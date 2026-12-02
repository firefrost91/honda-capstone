"""Run the stakeholder evaluation set: Layer 1 per group, Layer 2 shared scenario.

``rag.evaluate`` runs the ten prototype questions - one general set, asked with
no perspective. This module runs the set the client cares about: three
questions per stakeholder group (Layer 1), and the shared "eight crashes to
two" scenario put to all eight groups (Layer 2), which is where the central
claim is actually tested - that the same evidence reads differently depending
on who is asking.

Scoring reuses ``rag.evaluate.score_answer``, so locality, grounding, sourcing
and gap-honesty mean the same thing in both sets. Three things are added that
only make sense per stakeholder:

* ``perspective_held``  - the requested profile survived the pipeline.
* ``n_tool_calls``      - which metric tools fired for this group.
* Layer-2 divergence    - how much the eight answers to the *identical*
  question differ from each other, and whether each answer leans on its own
  group's concerns more than on the other groups' (``own_lens_lift``).

Every case is checkpointed as it finishes, so an interrupted run resumes with
``--resume`` instead of starting over. ``--summary-only`` recomputes the
summary and the deck tables from stored results without touching the model.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .config import CONFIG, EVAL_DIR
from .tools import STAKEHOLDERS

# rag.pipeline pulls in the embedding stack; imported inside run() so that
# --dry-run and --summary-only work on a box with no model installed.

RESULTS_FILE = EVAL_DIR / "stakeholder_results.json"
TRANSCRIPT_FILE = EVAL_DIR / "stakeholder_transcript.md"
SLIDE_FILE = EVAL_DIR / "slide_summary.md"

#: Words carried by any answer in this domain; excluded from the Layer-2
#: divergence measure so overlap reflects reasoning, not shared vocabulary.
_STOP = {
    "about", "above", "after", "against", "along", "also", "among", "another",
    "because", "been", "before", "being", "below", "between", "both", "could",
    "does", "down", "during", "each", "either", "evidence", "from", "further",
    "have", "having", "here", "however", "into", "itself", "local", "more",
    "most", "much", "must", "only", "other", "over", "same", "should", "since",
    "some", "such", "than", "that", "their", "them", "then", "there", "these",
    "they", "this", "those", "through", "under", "until", "very", "what",
    "when", "where", "whether", "which", "while", "with", "within", "would",
    "columbus", "ohio", "central", "safety", "crash", "crashes", "data",
    "project", "projects", "would", "information", "available", "report",
}
_WORD = re.compile(r"[a-z][a-z-]{3,}")


@dataclass
class Case:
    """One question put to the system, with the perspective it is asked under."""
    case_id: str
    layer: int
    question: str
    stakeholder: str | None = None
    theme: str = ""
    note: str = ""


@dataclass
class CaseScore:
    case_id: str
    layer: int
    stakeholder: str | None
    theme: str
    question: str
    locality: int = 0
    local_terms: list[str] = field(default_factory=list)
    n_distinct_sources: int = 0
    n_cited: int = 0
    groundedness: float = 0.0
    confidence: float = 0.0
    has_gap_section: bool = False
    n_gap_bullets: int = 0
    hedges: int = 0
    words: int = 0
    elapsed_s: float = 0.0
    warnings: list[str] = field(default_factory=list)
    #: profile the pipeline actually framed the answer for
    stakeholder_resolved: str | None = None
    perspective_held: bool = True
    n_tool_calls: int = 0
    tools: list[str] = field(default_factory=list)
    concern_hits: int = 0
    concerns_total: int = 0
    verdict: str = "OK"


def build_cases(data: dict, addons: str = "per-stakeholder") -> list[Case]:
    """Expand the evaluation set into the individual cases to run.

    ``addons`` controls the two Layer-2 follow-up questions: ``per-stakeholder``
    asks each of them from every perspective, ``once`` asks each once with no
    perspective, ``skip`` leaves them out.
    """
    cases: list[Case] = []

    for row in data.get("layer_1", []):
        cases.append(Case(
            case_id=f"L1-{row['id']:02d}",
            layer=1,
            question=row["question"],
            stakeholder=row.get("stakeholder"),
            theme=row.get("theme", ""),
        ))

    l2 = data.get("layer_2") or {}
    if not l2:
        return cases

    scenario = l2.get("scenario", "").strip()
    template = l2.get("question", "")
    groups = [sid for sid in STAKEHOLDERS if l2.get("ask_every_stakeholder", True)]

    for sid in groups:
        label = STAKEHOLDERS[sid].name
        question = template.replace("[stakeholder]", label)
        cases.append(Case(
            case_id=f"L2-{sid}",
            layer=2,
            question=f"{scenario}\n\n{question}" if scenario else question,
            stakeholder=sid,
            theme="Shared scenario",
            note="Identical evidence, asked of every group; answers should diverge.",
        ))

    for add in l2.get("add_ons", []):
        if addons == "skip":
            break
        if addons == "once":
            cases.append(Case(
                case_id=f"L2-{add['id']}",
                layer=2,
                question=add["question"],
                theme=add.get("theme", ""),
            ))
            continue
        for sid in groups:
            cases.append(Case(
                case_id=f"L2-{sid}-{add['id']}",
                layer=2,
                question=add["question"],
                stakeholder=sid,
                theme=add.get("theme", ""),
            ))

    return cases


def _concern_hits(text: str, sid: str | None) -> tuple[int, int]:
    """How many of a group's stated concerns the answer actually engages with."""
    if not sid or sid not in STAKEHOLDERS:
        return 0, 0
    concerns = STAKEHOLDERS[sid].concerns
    lowered = text.lower()
    hits = sum(1 for c in concerns if c.lower() in lowered)
    return hits, len(concerns)


def score_case(case: Case, answer, lexicon: list[str]) -> CaseScore:
    from .evaluate import score_answer

    base = score_answer(
        {"id": 0, "question": case.question, "probes": []}, answer, lexicon)
    hits, total = _concern_hits(answer.text, case.stakeholder)

    held = True
    if case.stakeholder:
        held = answer.stakeholder == case.stakeholder

    score = CaseScore(
        case_id=case.case_id, layer=case.layer, stakeholder=case.stakeholder,
        theme=case.theme, question=case.question,
        locality=base.locality, local_terms=base.local_terms,
        n_distinct_sources=base.n_distinct_sources, n_cited=base.n_cited,
        groundedness=base.groundedness, confidence=base.confidence,
        has_gap_section=base.has_gap_section, n_gap_bullets=base.n_gap_bullets,
        hedges=base.hedges, words=base.words, elapsed_s=base.elapsed_s,
        warnings=list(base.warnings),
        stakeholder_resolved=answer.stakeholder, perspective_held=held,
        n_tool_calls=len(answer.tool_calls),
        tools=[t.get("tool", "") for t in answer.tool_calls],
        concern_hits=hits, concerns_total=total,
    )

    problems = [] if base.verdict() == "OK" else [base.verdict().removeprefix("CHECK: ")]
    if not held:
        problems.append(
            f"perspective drifted to {answer.stakeholder or 'none'}")
    score.verdict = "OK" if not problems else "CHECK: " + ", ".join(problems)
    return score


# ---- Layer-2 divergence ----------------------------------------------------

def _content_words(text: str) -> set[str]:
    return {w for w in _WORD.findall(text.lower()) if w not in _STOP}


def _layer2_divergence(rows: list[dict]) -> dict:
    """Do the eight answers to the one shared question actually differ?

    ``mean_pairwise_overlap`` is Jaccard over content words: 1.0 would mean the
    perspective changed nothing. ``own_lens_lift`` asks whether each answer
    engages its own group's concerns more than the average other group's - the
    difference of the two hit rates, so 0.0 means the framing did no work.
    """
    core = [r for r in rows
            if r["layer"] == 2 and r.get("stakeholder")
            and re.fullmatch(r"L2-[a-z_]+", r["case_id"])]
    if len(core) < 2:
        return {"n_compared": len(core)}

    texts = {r["stakeholder"]: r.get("answer", "") for r in core}
    words = {sid: _content_words(t) for sid, t in texts.items()}

    overlaps = []
    ids = sorted(words)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            union = words[a] | words[b]
            if union:
                overlaps.append(len(words[a] & words[b]) / len(union))

    lifts = []
    for sid, text in texts.items():
        own_hits, own_total = _concern_hits(text, sid)
        if not own_total:
            continue
        own_rate = own_hits / own_total
        other_rates = []
        for other in ids:
            if other == sid:
                continue
            hits, total = _concern_hits(text, other)
            if total:
                other_rates.append(hits / total)
        if other_rates:
            lifts.append(own_rate - sum(other_rates) / len(other_rates))

    return {
        "n_compared": len(core),
        "mean_pairwise_overlap": round(sum(overlaps) / len(overlaps), 3) if overlaps else None,
        "max_pairwise_overlap": round(max(overlaps), 3) if overlaps else None,
        "mean_own_lens_lift": round(sum(lifts) / len(lifts), 3) if lifts else None,
    }


# ---- summary ---------------------------------------------------------------

def _mean(values: list[float], nd: int = 2):
    vals = [v for v in values if v is not None]
    return round(sum(vals) / len(vals), nd) if vals else None


def summarise(rows: list[dict], meta: dict) -> dict:
    scores = [r["score"] for r in rows]
    by_group: dict[str, dict] = {}
    for r in rows:
        sid = r.get("stakeholder")
        if not sid:
            continue
        s = r["score"]
        g = by_group.setdefault(sid, {"name": STAKEHOLDERS[sid].name if sid in STAKEHOLDERS else sid,
                                      "n": 0, "locality": [], "grounded": [],
                                      "sources": [], "latency": [], "tools": 0})
        g["n"] += 1
        g["locality"].append(s["locality"])
        g["grounded"].append(s["groundedness"])
        g["sources"].append(s["n_distinct_sources"])
        g["latency"].append(s["elapsed_s"])
        g["tools"] += s["n_tool_calls"]

    stakeholder_table = {
        sid: {"name": g["name"], "n_cases": g["n"],
              "mean_locality": _mean(g["locality"]),
              "mean_groundedness": _mean(g["grounded"], 3),
              "mean_sources": _mean(g["sources"]),
              "mean_latency_s": _mean(g["latency"], 1),
              "tool_calls": g["tools"]}
        for sid, g in sorted(by_group.items())
    }

    asked = [s for s in scores if s["stakeholder"]]
    return {
        **meta,
        "n_cases": len(scores),
        "n_layer_1": sum(1 for s in scores if s["layer"] == 1),
        "n_layer_2": sum(1 for s in scores if s["layer"] == 2),
        "n_stakeholder_groups": len(by_group),
        "mean_locality": _mean([s["locality"] for s in scores]),
        "mean_sources": _mean([s["n_distinct_sources"] for s in scores]),
        "mean_groundedness": _mean([s["groundedness"] for s in scores], 3),
        "gap_section_rate": _mean([float(s["has_gap_section"]) for s in scores]),
        "mean_latency_s": _mean([s["elapsed_s"] for s in scores], 1),
        "perspective_hold_rate": _mean([float(s["perspective_held"]) for s in asked]),
        "tool_call_rate": _mean([float(bool(s["n_tool_calls"])) for s in scores]),
        "mean_tool_calls": _mean([s["n_tool_calls"] for s in scores]),
        "layer_2_divergence": _layer2_divergence(rows),
        "needs_attention": [s["case_id"] for s in scores if s["verdict"] != "OK"],
        "stakeholder_table": stakeholder_table,
    }


def _load_existing() -> list[dict]:
    if not RESULTS_FILE.exists():
        return []
    try:
        return json.loads(RESULTS_FILE.read_text()).get("cases", [])
    except (json.JSONDecodeError, OSError):
        return []


def _write(rows: list[dict], meta: dict, partial: bool) -> dict:
    summary = summarise(rows, meta) if rows else {**meta, "n_cases": 0}
    summary["partial"] = partial
    EVAL_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_FILE.write_text(json.dumps({"summary": summary, "cases": rows}, indent=2))
    return summary


def run(cases: list[Case], resume: bool = False) -> dict:
    from .pipeline import RAGPipeline

    lexicon = json.loads((EVAL_DIR / "local_lexicon.json").read_text())["terms"]
    rows = _load_existing() if resume else []
    done = {r["case_id"] for r in rows}
    todo = [c for c in cases if c.case_id not in done]

    if resume and done:
        print(f"resuming: {len(done)} case(s) already stored, {len(todo)} to run\n")
    if not todo:
        print("nothing to run; use --summary-only to rebuild the reports")
        return _write(rows, {"backend": "", "embed_model": "", "llm_model": CONFIG.llm_model}, False)

    pipeline = RAGPipeline()
    meta = {"backend": pipeline.llm.name,
            "embed_model": pipeline.index.embed_model,
            "llm_model": CONFIG.llm_model}
    print(f"backend={meta['backend']}  embed={meta['embed_model']}  "
          f"passages={len(pipeline.index.passages)}  cases={len(todo)}\n")

    t0 = time.time()
    for i, case in enumerate(todo, 1):
        label = case.stakeholder or "-"
        print(f"[{i:2d}/{len(todo)}] {case.case_id:16s} {label:10s} "
              f"{case.question[:60].replace(chr(10), ' ')}...", flush=True)
        answer = pipeline.answer(case.question, stakeholder=case.stakeholder)
        score = score_case(case, answer, lexicon)
        rows.append({
            "case_id": case.case_id, "layer": case.layer,
            "stakeholder": case.stakeholder, "theme": case.theme,
            "question": case.question, "note": case.note,
            "answer": answer.text,
            "sources": [s.format() for s in (answer.cited_sources() or answer.sources)],
            "subqueries": answer.subqueries,
            "tool_calls": answer.tool_calls,
            "score": asdict(score),
        })
        _write(rows, meta, partial=True)   # checkpoint after every case
        print(f"        locality={score.locality:2d}  sources={score.n_distinct_sources:2d}  "
              f"grounded={score.groundedness:.0%}  tools={score.n_tool_calls}  "
              f"{score.elapsed_s:5.1f}s  {score.verdict}")

    return _write(rows, {**meta, "total_s": round(time.time() - t0, 1)}, partial=False)


# ---- reports ---------------------------------------------------------------

def render_transcript(summary: dict, rows: list[dict]) -> str:
    out = ["# Stakeholder evaluation - transcript", "",
           "Layer 1: three questions per group. Layer 2: one shared scenario, "
           "asked of every group.", "",
           "| metric | value |", "|---|---|"]
    for k, v in summary.items():
        if k in {"stakeholder_table", "layer_2_divergence", "needs_attention"}:
            continue
        out.append(f"| {k} | {v} |")

    div = summary.get("layer_2_divergence", {})
    if div.get("mean_pairwise_overlap") is not None:
        out += ["", "## Layer 2 - do the perspectives diverge?", "",
                f"- answers compared: {div['n_compared']}",
                f"- mean pairwise content overlap: {div['mean_pairwise_overlap']}"
                " (1.0 would mean the perspective changed nothing)",
                f"- highest overlap between any two groups: {div['max_pairwise_overlap']}",
                f"- own-lens lift: {div['mean_own_lens_lift']}"
                " (each answer's engagement with its own group's concerns, minus the average other group's)"]

    table = summary.get("stakeholder_table", {})
    if table:
        out += ["", "## Per stakeholder", "",
                "| group | cases | locality | grounded | documents | tool calls | mean s |",
                "|---|---|---|---|---|---|---|"]
        for sid, g in table.items():
            out.append(f"| {g['name']} | {g['n_cases']} | {g['mean_locality']} | "
                       f"{g['mean_groundedness']} | {g['mean_sources']} | "
                       f"{g['tool_calls']} | {g['mean_latency_s']} |")

    for r in sorted(rows, key=lambda r: (r["layer"], r["case_id"])):
        s = r["score"]
        head = f"## {r['case_id']} - {r['theme'] or 'Layer ' + str(r['layer'])}"
        if r.get("stakeholder"):
            head += f" ({STAKEHOLDERS[r['stakeholder']].name})" \
                if r["stakeholder"] in STAKEHOLDERS else f" ({r['stakeholder']})"
        out += ["", "---", "", head, "", f"**Q.** {r['question']}", ""]
        if r.get("note"):
            out += [f"> **Test intent:** {r['note']}", ""]
        out += [r["answer"], "", "**Sources**", ""]
        out += [f"- {src}" for src in r["sources"]]
        if r.get("tool_calls"):
            tools = ", ".join(f"{t.get('tool')} ({t.get('location')}, {t.get('year')})"
                              for t in r["tool_calls"])
            out += ["", f"**Metric tools:** {tools}"]
        out += ["", f"<sub>locality {s['locality']} · {s['n_distinct_sources']} documents · "
                    f"grounded {s['groundedness']:.0%} · confidence {s['confidence']:.2f} · "
                    f"{s['elapsed_s']}s · {s['verdict']}</sub>"]
    return "\n".join(out)


def render_slide_summary(summary: dict, baseline: dict | None,
                         prototype: dict | None) -> str:
    """Deck-ready numbers. Same-set comparisons only; everything else is labelled."""
    out = ["# Evaluation results - figures for the deck", "",
           f"Generated from `{RESULTS_FILE.name}`. Backend `{summary.get('backend')}`, "
           f"model `{summary.get('llm_model')}`.", ""]

    out += ["## Stakeholder evaluation set", "",
            "| metric | value |", "|---|---|",
            f"| cases run | {summary.get('n_cases')} "
            f"(Layer 1: {summary.get('n_layer_1')}, Layer 2: {summary.get('n_layer_2')}) |",
            f"| stakeholder groups covered | {summary.get('n_stakeholder_groups')} |",
            f"| mean local proper nouns per answer | {summary.get('mean_locality')} |",
            f"| mean distinct documents cited | {summary.get('mean_sources')} |",
            f"| mean groundedness | {summary.get('mean_groundedness')} |",
            f"| answers with an evidence-gap section | {summary.get('gap_section_rate')} |",
            f"| requested perspective held | {summary.get('perspective_hold_rate')} |",
            f"| cases where a metric tool fired | {summary.get('tool_call_rate')} |",
            f"| mean latency | {summary.get('mean_latency_s')} s |",
            f"| cases flagged for review | {len(summary.get('needs_attention') or [])} |"]

    div = summary.get("layer_2_divergence") or {}
    if div.get("mean_pairwise_overlap") is not None:
        out += ["", "## Layer 2 - the same evidence, read by eight groups", "",
                f"- {div['n_compared']} answers to one identical question.",
                f"- Mean pairwise content overlap **{div['mean_pairwise_overlap']}** "
                f"(highest pair {div['max_pairwise_overlap']}).",
                f"- Own-lens lift **{div['mean_own_lens_lift']}**: each answer engages its own "
                "group's stated concerns more than the average other group's."]

    if prototype and baseline:
        out += ["", "## Prototype set (same ten questions) - mid-term vs now", "",
                "| metric | mid-term | now |", "|---|---|---|"]
        for key, label in [("mean_locality", "mean locality"),
                           ("mean_sources", "mean distinct documents"),
                           ("mean_groundedness", "mean groundedness"),
                           ("gap_section_rate", "evidence-gap section rate"),
                           ("mean_latency_s", "mean latency (s)")]:
            out.append(f"| {label} | {baseline.get(key)} | {prototype.get(key)} |")
        out += ["", "Both columns are the same ten questions in `eval/questions.json`, "
                "so the comparison is like for like."]
    elif prototype:
        out += ["", "## Prototype set (ten questions), current run", "",
                "| metric | value |", "|---|---|"]
        for key, label in [("mean_locality", "mean locality"),
                           ("mean_sources", "mean distinct documents"),
                           ("mean_groundedness", "mean groundedness"),
                           ("gap_section_rate", "evidence-gap section rate"),
                           ("mean_latency_s", "mean latency (s)")]:
            out.append(f"| {label} | {prototype.get(key)} |")
        out += ["", "_No mid-term baseline stored, so no before/after is claimed here. "
                "Save one with `cp eval/results.json eval/results_midterm.json` before "
                "the next change._"]

    table = summary.get("stakeholder_table") or {}
    if table:
        out += ["", "## Per stakeholder", "",
                "| group | cases | locality | grounded | documents | tool calls |",
                "|---|---|---|---|---|---|"]
        for sid, g in table.items():
            out.append(f"| {g['name']} | {g['n_cases']} | {g['mean_locality']} | "
                       f"{g['mean_groundedness']} | {g['mean_sources']} | {g['tool_calls']} |")

    if summary.get("needs_attention"):
        out += ["", "## Cases to look at before quoting a number", "",
                ", ".join(summary["needs_attention"])]

    out += ["", "---", "",
            "_Every metric-tool value in these answers is a deterministic synthetic "
            "placeholder (`rag/tools/synthetic.py`), labelled as such in the passage, "
            "the prompt and the API. The GIS layers are catalogued, not loaded._"]
    return "\n".join(out)


def write_reports(baseline_path: Path | None = None) -> dict:
    payload = json.loads(RESULTS_FILE.read_text())
    summary, rows = payload["summary"], payload["cases"]

    prototype = None
    proto_path = EVAL_DIR / "results.json"
    if proto_path.exists():
        prototype = json.loads(proto_path.read_text()).get("summary")

    baseline = None
    if baseline_path and baseline_path.exists():
        baseline = json.loads(baseline_path.read_text()).get("summary")

    TRANSCRIPT_FILE.write_text(render_transcript(summary, rows))
    SLIDE_FILE.write_text(render_slide_summary(summary, baseline, prototype))
    print(f"  wrote {TRANSCRIPT_FILE}")
    print(f"  wrote {SLIDE_FILE}")
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Run the stakeholder evaluation set (Layer 1 + Layer 2).")
    ap.add_argument("--layer", type=int, choices=(1, 2),
                    help="run only Layer 1 or only Layer 2")
    ap.add_argument("--stakeholder", nargs="*", metavar="ID",
                    help=f"limit to these groups ({', '.join(STAKEHOLDERS)})")
    ap.add_argument("--only", nargs="*", metavar="CASE_ID",
                    help="run only these case ids, e.g. L1-03 L2-vru")
    ap.add_argument("--limit", type=int, help="stop after this many cases")
    ap.add_argument("--addons", choices=("per-stakeholder", "once", "skip"),
                    default="per-stakeholder",
                    help="how to ask the two Layer-2 follow-ups (default: per-stakeholder)")
    ap.add_argument("--resume", action="store_true",
                    help="keep cases already in stakeholder_results.json and run the rest")
    ap.add_argument("--summary-only", action="store_true",
                    help="rebuild the transcript and deck tables from stored results")
    ap.add_argument("--baseline", type=Path, default=EVAL_DIR / "results_midterm.json",
                    help="prototype-set results to use as the mid-term column")
    ap.add_argument("--dry-run", action="store_true",
                    help="list the cases that would run and exit")
    args = ap.parse_args()

    if args.summary_only:
        if not RESULTS_FILE.exists():
            raise SystemExit(f"no {RESULTS_FILE} yet - run without --summary-only first")
        summary = write_reports(args.baseline)
        print(f"\n  {summary.get('n_cases')} case(s) summarised")
        return

    data = json.loads((EVAL_DIR / "stakeholder_questions.json").read_text())
    cases = build_cases(data, addons=args.addons)

    if args.layer:
        cases = [c for c in cases if c.layer == args.layer]
    if args.stakeholder:
        wanted = set(args.stakeholder)
        unknown = wanted - set(STAKEHOLDERS)
        if unknown:
            raise SystemExit(f"unknown stakeholder id(s): {', '.join(sorted(unknown))}")
        cases = [c for c in cases if c.stakeholder in wanted]
    if args.only:
        wanted = set(args.only)
        cases = [c for c in cases if c.case_id in wanted]
    if args.limit:
        cases = cases[:args.limit]

    if not cases:
        raise SystemExit("no cases matched those filters")

    if args.dry_run:
        print(f"{len(cases)} case(s):\n")
        for c in cases:
            print(f"  {c.case_id:16s} L{c.layer}  {c.stakeholder or '-':10s} "
                  f"{c.question[:70].replace(chr(10), ' ')}")
        est = len(cases) * 70 / 60
        print(f"\n  rough estimate at 70 s/answer: {est:.0f} min")
        return

    summary = run(cases, resume=args.resume)
    print("\n" + "=" * 78)
    for k, v in summary.items():
        if k in {"stakeholder_table", "layer_2_divergence"}:
            continue
        print(f"  {k:24s} {v}")
    div = summary.get("layer_2_divergence") or {}
    if div.get("mean_pairwise_overlap") is not None:
        print(f"  {'layer2 overlap':24s} {div['mean_pairwise_overlap']} "
              f"(own-lens lift {div['mean_own_lens_lift']})")
    print()
    write_reports(args.baseline)


if __name__ == "__main__":
    main()
