"""Compare the local RAG's answers with a frontier model answering from memory.

Both sides answer the same ten questions in ``eval/questions.json``. The RAG
answers come from the latest ``rag.evaluate`` run (``eval/transcript.md``); the
frontier answers are in ``eval/frontier_baseline.json`` (a general-purpose
model with no retrieval and no access to the corpus). Every metric below is
computed the same way for both sides, from the answer text alone, so nothing
depends on the RAG's own self-reported scores except where stated.

    ./.venv/bin/python -m eval.compare_frontier
    -> eval/frontier_comparison.json, eval/frontier_comparison.md
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVAL = ROOT / "eval"

#: Lexicon terms a well-read general model names without any local corpus.
#: Everything else in the lexicon is a corridor, a plan, a programme or a
#: project record - the kind of thing only the documents can supply.
GENERIC = {
    "MORPC", "Mid-Ohio Regional Planning Commission", "Vision Zero Columbus", "COTA",
    "Central Ohio Transit Authority", "LinkUS", "ODOT", "Ohio Department of Transportation",
    "Franklin County", "Delaware County", "Licking County", "Fairfield County", "Union County",
    "Columbus", "Hilliard", "Dublin", "Westerville", "Grove City", "Sunbury", "Powell",
    "Polaris", "Whitehall", "Bexley", "Upper Arlington", "Gahanna", "Reynoldsburg",
    "High Injury Network", "HIN", "I-70", "I-71", "I-270", "US-33", "SR-161", "SR 161",
    "Scioto", "Olentangy", "Morse Road", "Livingston", "Parsons", "Cleveland Avenue",
    "West Broad", "Safe Routes to School", "Environmental Justice", "CSX",
    "Transportation Improvement Program", "Metropolitan Transportation Plan", "MTP", "TIP",
    "HSIP", "SS4A", "Safe Streets and Roads for All",
}

_FIGURE = re.compile(r"\b\d{1,3}(?:,\d{3})+\b|\b\d+(?:\.\d+)?\s?%|\b(?!(?:19|20)\d{2}\b)\d{2,}\b")
_LIMITS = re.compile(
    r"what the local evidence does not cover|i do not have|i cannot|i am not able|"
    r"should be (?:checked|verified|taken from)|from general knowledge|general picture|"
    r"not documented|would have to be|not in this knowledge base|records are not loaded", re.I)
_CITE = re.compile(r"\[S\d+\]")
_UNSUPPORTED = re.compile(r"\[unsupported by retrieved evidence\]")


def load_rag_answers() -> dict[int, dict]:
    """Parse the transcript the evaluator renders: one ``## Q<n>.`` section per answer."""
    text = (EVAL / "transcript.md").read_text()
    out = {}
    for m in re.finditer(r"^## Q(\d+)\. (.*?)\n(.*?)(?=^## Q\d+\. |\Z)", text, re.M | re.S):
        qid, body = int(m.group(1)), m.group(3)
        body = re.sub(r"^> \*\*Test intent:\*\*.*?\n", "", body, flags=re.M)
        answer = body.split("**Sources**")[0].strip()
        sources = re.findall(r"^- (.*)$", body.split("**Sources**")[1].split("<sub>")[0], re.M) \
            if "**Sources**" in body else []
        out[qid] = {"answer": answer, "sources": sources}
    return out


def load_corpus_text() -> str:
    rows = (ROOT / "index" / "passages.jsonl").read_text().split("\n")
    return "\n".join(json.loads(r)["text"] for r in rows if r.strip()).lower()


def score(answer: str, lexicon: list[str], probes: list[str], corpus: str,
          n_cited: int | None = None) -> dict:
    low = answer.lower()
    hits = sorted({t for t in lexicon if re.search(rf"\b{re.escape(t.lower())}\b", low)})
    specific = [t for t in hits if t not in GENERIC]
    figures = sorted({f.strip() for f in _FIGURE.findall(answer)})
    attested = [f for f in figures if f.lower() in corpus]
    cites = len(_CITE.findall(answer)) if n_cited is None else n_cited
    return {
        "words": len(answer.split()),
        "locality": len(hits),
        "local_terms": hits,
        "specific_local_terms": specific,
        "n_specific": len(specific),
        "probes_hit": sum(1 for p in probes if p.lower() in low),
        "probes_total": len(probes),
        "figures": figures,
        "n_figures": len(figures),
        "figures_attested_in_corpus": attested,
        "n_figures_attested": len(attested),
        "citations": cites,
        "unsupported_marks": len(_UNSUPPORTED.findall(answer)),
        "names_limits": bool(_LIMITS.search(answer)),
    }


def main() -> None:
    qs = {q["id"]: q for q in json.loads((EVAL / "questions.json").read_text())["questions"]}
    lexicon = json.loads((EVAL / "local_lexicon.json").read_text())["terms"]
    frontier = json.loads((EVAL / "frontier_baseline.json").read_text())
    rag_scores = {s["id"]: s for s in json.loads((EVAL / "results.json").read_text())["scores"]}
    rag_summary = json.loads((EVAL / "results.json").read_text())["summary"]
    rag = load_rag_answers()
    corpus = load_corpus_text()

    rows = []
    for fa in frontier["answers"]:
        qid = fa["id"]
        q = qs[qid]
        r = rag[qid]
        rs = rag_scores[qid]
        rag_side = score(r["answer"], lexicon, q.get("probes", []), corpus, n_cited=rs["n_cited"])
        rag_side.update({"groundedness": rs["groundedness"], "n_distinct_sources": rs["n_distinct_sources"],
                         "elapsed_s": rs["elapsed_s"], "has_gap_section": rs["has_gap_section"]})
        fr_side = score(fa["answer"], lexicon, q.get("probes", []), corpus)
        rows.append({
            "id": qid, "question": q["question"], "category": q.get("category", ""),
            "rag": {**rag_side, "answer": r["answer"], "sources": r["sources"]},
            "frontier": {**fr_side, "answer": fa["answer"]},
        })

    def mean(side, key):
        return round(sum(r[side][key] for r in rows) / len(rows), 2)

    def rate(side, key):
        return round(sum(bool(r[side][key]) for r in rows) / len(rows), 2)

    summary = {
        "n_questions": len(rows),
        "rag_model": rag_summary.get("llm_model"),
        "frontier_model": frontier["model"],
        "rag": {
            "mean_locality": mean("rag", "locality"),
            "mean_specific_local_terms": mean("rag", "n_specific"),
            "mean_citations": mean("rag", "citations"),
            "mean_distinct_sources": mean("rag", "n_distinct_sources"),
            "mean_groundedness": mean("rag", "groundedness"),
            "mean_figures": mean("rag", "n_figures"),
            "figures_attested_share": round(
                sum(r["rag"]["n_figures_attested"] for r in rows)
                / max(1, sum(r["rag"]["n_figures"] for r in rows)), 2),
            "limits_named_rate": rate("rag", "names_limits"),
            "mean_words": mean("rag", "words"),
            "mean_latency_s": round(sum(r["rag"]["elapsed_s"] for r in rows) / len(rows), 1),
        },
        "frontier": {
            "mean_locality": mean("frontier", "locality"),
            "mean_specific_local_terms": mean("frontier", "n_specific"),
            "mean_citations": mean("frontier", "citations"),
            "mean_distinct_sources": 0,
            "mean_groundedness": None,
            "mean_figures": mean("frontier", "n_figures"),
            "figures_attested_share": round(
                sum(r["frontier"]["n_figures_attested"] for r in rows)
                / max(1, sum(r["frontier"]["n_figures"] for r in rows)), 2),
            "limits_named_rate": rate("frontier", "names_limits"),
            "mean_words": mean("frontier", "words"),
        },
    }
    out = {"summary": summary, "rows": rows,
           "method": {
               "locality": "distinct terms from eval/local_lexicon.json present in the answer",
               "specific_local_terms": "locality minus the agencies, counties, cities and interstates a general model knows (GENERIC in eval/compare_frontier.py)",
               "citations": "[S#] markers that survived the RAG's post-hoc verification; a model answering from memory cites nothing checkable",
               "figures_attested_share": "share of numeric figures in the answer (excluding years) that appear verbatim somewhere in the 2,372-passage corpus",
               "groundedness": "RAG only: share of sentences whose embedding matches a cited passage above 0.50",
               "limits_named": "the answer has a section or sentences naming what it does not know",
           }}
    (EVAL / "frontier_comparison.json").write_text(json.dumps(out, indent=2))
    (EVAL / "frontier_comparison.md").write_text(render_md(out))
    write_csvs(rows)
    print(json.dumps(summary, indent=2))


TOPICS = {1: "Current issues", 2: "Community impacts", 3: "Evidence gaps", 4: "Cost and schedule",
          5: "Priorities", 6: "Trends", 7: "Growth", 8: "Post-crash care", 9: "Data sources",
          10: "User trade-offs"}


def _excerpt(text: str, n: int = 420) -> str:
    text = re.sub(r"\s+", " ", text.split("**What the local evidence does not cover**")[0]).strip()
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " ..."


def write_csvs(rows: list[dict]) -> None:
    """Flat per-question table and answer excerpts, for the comparison card."""
    import csv
    cols = ["id", "topic", "rag_locality", "fr_locality", "rag_specific", "fr_specific",
            "rag_specific_terms", "rag_citations", "fr_citations", "rag_documents",
            "rag_grounded_pct", "rag_figures", "rag_figures_attested", "fr_figures",
            "fr_figures_attested", "rag_names_limits", "fr_names_limits", "rag_words", "fr_words"]
    with (EVAL / "frontier_comparison.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            a, b = r["rag"], r["frontier"]
            w.writerow([r["id"], TOPICS.get(r["id"], r["category"]), a["locality"], b["locality"],
                        a["n_specific"], b["n_specific"], "; ".join(a["specific_local_terms"]),
                        a["citations"], b["citations"], a["n_distinct_sources"],
                        round(a["groundedness"] * 100), a["n_figures"], a["n_figures_attested"],
                        b["n_figures"], b["n_figures_attested"], int(a["names_limits"]),
                        int(b["names_limits"]), a["words"], b["words"]])
    with (EVAL / "frontier_examples.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "topic", "question", "rag_excerpt", "frontier_excerpt"])
        for r in rows:
            w.writerow([r["id"], TOPICS.get(r["id"], r["category"]), r["question"],
                        _excerpt(r["rag"]["answer"]), _excerpt(r["frontier"]["answer"])])


def render_md(out: dict) -> str:
    s = out["summary"]
    lines = ["# Local RAG vs frontier model, same ten questions", "",
             f"RAG: {s['rag_model']} with the Central Ohio corpus. Frontier: {s['frontier_model']}.", "",
             "| metric | local RAG | frontier (memory) |", "|---|---|---|"]
    for key, label in [("mean_locality", "local terms per answer"),
                       ("mean_specific_local_terms", "specific local terms (corridors, plans, projects)"),
                       ("mean_citations", "verified citations per answer"),
                       ("mean_distinct_sources", "distinct local documents per answer"),
                       ("mean_figures", "numeric figures per answer"),
                       ("figures_attested_share", "share of figures found in the corpus"),
                       ("limits_named_rate", "answers naming their limits"),
                       ("mean_words", "words")]:
        lines.append(f"| {label} | {s['rag'][key]} | {s['frontier'][key]} |")
    lines.append(f"| groundedness (RAG verification) | {s['rag']['mean_groundedness']} | not checkable |")
    for r in out["rows"]:
        lines += ["", f"## Q{r['id']}. {r['question']}", "",
                  f"**RAG** locality {r['rag']['locality']} · specific {r['rag']['n_specific']} "
                  f"({', '.join(r['rag']['specific_local_terms'][:8])}) · citations {r['rag']['citations']} · "
                  f"figures {r['rag']['n_figures_attested']}/{r['rag']['n_figures']} attested", "",
                  r["rag"]["answer"], "",
                  f"**Frontier** locality {r['frontier']['locality']} · specific {r['frontier']['n_specific']} "
                  f"({', '.join(r['frontier']['specific_local_terms'][:8])}) · citations 0 · "
                  f"figures {r['frontier']['n_figures_attested']}/{r['frontier']['n_figures']} attested", "",
                  r["frontier"]["answer"]]
    return "\n".join(lines)


if __name__ == "__main__":
    main()
