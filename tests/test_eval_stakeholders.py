"""The stakeholder evaluation runner: case expansion, scoring, divergence, reports.

Everything here runs without a model or an index - the pipeline is replaced by
a stub Answer, so the harness itself can be checked in a second.

Run:  ./.venv/bin/python -m pytest tests/test_eval_stakeholders.py -q
"""
from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.evaluate_stakeholder_layers import (Case, build_cases, render_slide_summary,
                                       render_transcript, score_case, summarise,
                                       _layer2_divergence)
from rag.tools import STAKEHOLDERS

EVAL_SET = json.loads((Path(__file__).resolve().parent.parent / "eval"
                       / "stakeholder_questions.json").read_text())


class _Source:
    def __init__(self, n: int):
        self.n = n

    def format(self) -> str:
        return f"[S{self.n}] A document"


class _Answer:
    """Stands in for rag.pipeline.Answer."""

    def __init__(self, text="", stakeholder=None, n_sources=5, tool_calls=None):
        self.question = "q"
        self.text = text
        self.sources = [_Source(i) for i in range(1, n_sources + 1)]
        self.subqueries = []
        self.confidence = 0.7
        self.groundedness = 1.0
        self.n_sources = n_sources
        self.elapsed_s = 42.0
        self.warnings = []
        self.stakeholder = stakeholder
        self.tool_calls = tool_calls or []

    def cited_sources(self):
        return self.sources


# ---- case expansion --------------------------------------------------------

def test_every_layer_1_question_becomes_one_case():
    cases = build_cases(EVAL_SET, addons="skip")
    layer_1 = [c for c in cases if c.layer == 1]
    assert len(layer_1) == len(EVAL_SET["layer_1"])
    assert all(c.stakeholder in STAKEHOLDERS for c in layer_1)
    assert len({c.case_id for c in cases}) == len(cases)


def test_layer_2_asks_every_group_and_substitutes_the_label():
    cases = build_cases(EVAL_SET, addons="skip")
    core = [c for c in cases if c.layer == 2]
    assert {c.stakeholder for c in core} == set(STAKEHOLDERS)
    for c in core:
        assert "[stakeholder]" not in c.question
        assert STAKEHOLDERS[c.stakeholder].name in c.question
        # the shared scenario travels with the question
        assert "from 8 to 2" in c.question


def test_addons_mode_changes_the_case_count():
    n_groups = len(STAKEHOLDERS)
    n_addons = len(EVAL_SET["layer_2"]["add_ons"])
    skip = build_cases(EVAL_SET, addons="skip")
    once = build_cases(EVAL_SET, addons="once")
    per = build_cases(EVAL_SET, addons="per-stakeholder")
    assert len(once) == len(skip) + n_addons
    assert len(per) == len(skip) + n_addons * n_groups


# ---- scoring ---------------------------------------------------------------

def test_perspective_drift_is_flagged():
    case = Case("L2-vru", 2, "a question", stakeholder="vru")
    held = score_case(case, _Answer("text", stakeholder="vru"), [])
    drifted = score_case(case, _Answer("text", stakeholder="drivers"), [])
    assert held.perspective_held
    assert not drifted.perspective_held
    assert "perspective drifted to drivers" in drifted.verdict


def test_concerns_are_counted_against_the_right_group():
    concern = STAKEHOLDERS["freight"].concerns[0]
    case = Case("L1-22", 1, "a question", stakeholder="freight")
    score = score_case(case, _Answer(f"The answer discusses {concern}.",
                                     stakeholder="freight"), [])
    assert score.concern_hits == 1
    assert score.concerns_total == len(STAKEHOLDERS["freight"].concerns)


def test_tool_calls_are_recorded():
    case = Case("L1-01", 1, "a question", stakeholder="agency")
    score = score_case(case, _Answer("text", stakeholder="agency", tool_calls=[
        {"tool": "crash_profile", "location": "Columbus", "year": 2024}]), [])
    assert score.n_tool_calls == 1
    assert score.tools == ["crash_profile"]


# ---- Layer-2 divergence ----------------------------------------------------

def _row(sid: str, answer: str) -> dict:
    case = Case(f"L2-{sid}", 2, "q", stakeholder=sid)
    return {"case_id": case.case_id, "layer": 2, "stakeholder": sid,
            "theme": "Shared scenario", "question": "q", "note": "",
            "answer": answer, "sources": [], "subqueries": [], "tool_calls": [],
            "score": asdict(score_case(case, _Answer(answer, stakeholder=sid), []))}


def test_identical_answers_score_as_undifferentiated():
    rows = [_row(sid, "The same sentence about queue length everywhere.")
            for sid in ("agency", "drivers", "vru")]
    div = _layer2_divergence(rows)
    assert div["mean_pairwise_overlap"] == 1.0


def test_different_answers_score_as_differentiated():
    rows = [_row("agency", "Network screening ranks the corridor against adopted targets."),
            _row("vru", "Pedestrian crossing exposure and sidewalk gaps remain unresolved."),
            _row("freight", "Truck turning radii and rail crossing delay dominate here.")]
    div = _layer2_divergence(rows)
    assert div["mean_pairwise_overlap"] < 0.2
    assert div["n_compared"] == 3


def test_divergence_ignores_the_addon_cases():
    rows = [_row("agency", "one"), _row("vru", "two")]
    addon = _row("agency", "three")
    addon["case_id"] = "L2-agency-A1"
    div = _layer2_divergence(rows + [addon])
    assert div["n_compared"] == 2


# ---- reports ---------------------------------------------------------------

def test_summary_and_reports_render():
    rows = [_row("agency", "Network screening ranks the corridor."),
            _row("vru", "Pedestrian exposure remains unresolved.")]
    summary = summarise(rows, {"backend": "mlx", "embed_model": "bge", "llm_model": "qwen"})
    assert summary["n_cases"] == 2
    assert summary["n_stakeholder_groups"] == 2
    assert summary["perspective_hold_rate"] == 1.0

    transcript = render_transcript(summary, rows)
    assert "Layer 2 - do the perspectives diverge?" in transcript
    assert "State / regional transportation agencies" in transcript

    slide = render_slide_summary(summary, None, None)
    assert "Stakeholder evaluation set" in slide
    assert "synthetic placeholder" in slide


def test_slide_summary_only_claims_a_before_after_with_a_baseline():
    rows = [_row("agency", "Network screening ranks the corridor.")]
    summary = summarise(rows, {"backend": "mlx", "embed_model": "bge", "llm_model": "qwen"})
    proto = {"mean_locality": 9.0, "mean_sources": 8.0, "mean_groundedness": 1.0,
             "gap_section_rate": 1.0, "mean_latency_s": 60.0}
    base = {"mean_locality": 7.5, "mean_sources": 8.5, "mean_groundedness": 1.0,
            "gap_section_rate": 1.0, "mean_latency_s": 70.0}

    without = render_slide_summary(summary, None, proto)
    assert "No mid-term baseline stored" in without
    assert "mid-term vs now" not in without

    with_base = render_slide_summary(summary, base, proto)
    assert "mid-term vs now" in with_base
    assert "| mean locality | 7.5 | 9.0 |" in with_base
