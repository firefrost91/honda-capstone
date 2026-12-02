# Evaluation results - figures for the deck

Generated from `stakeholder_results.json`. Backend `mlx`, model `mlx-community/Qwen2.5-3B-Instruct-4bit`.

## Stakeholder evaluation set

| metric | value |
|---|---|
| cases run | 48 (Layer 1: 24, Layer 2: 24) |
| stakeholder groups covered | 8 |
| mean local proper nouns per answer | 4.23 |
| mean distinct documents cited | 4.85 |
| mean groundedness | 0.993 |
| answers with an evidence-gap section | 1.0 |
| requested perspective held | 1.0 |
| cases where a metric tool fired | 1.0 |
| mean latency | 99.5 s |
| cases flagged for review | 14 |

## Layer 2 - the same evidence, read by eight groups

- 8 answers to one identical question.
- Mean pairwise content overlap **0.271** (highest pair 0.329).
- Own-lens lift **0.433**: each answer engages its own group's stated concerns more than the average other group's.

## Prototype set (same ten questions) - mid-term vs now

| metric | mid-term | now |
|---|---|---|
| mean locality | 7.5 | 8.0 |
| mean distinct documents | 8.5 | 6.5 |
| mean groundedness | 1.0 | 1.0 |
| evidence-gap section rate | 1.0 | 1.0 |
| mean latency (s) | 70.0 | 122.1 |

Both columns are the same ten questions in `eval/questions.json`, so the comparison is like for like.

## Per stakeholder

| group | cases | locality | grounded | documents | tool calls |
|---|---|---|---|---|---|
| State / regional transportation agencies | 6 | 6.83 | 0.991 | 5.0 | 24 |
| Drivers / daily commuters | 6 | 3.5 | 1.0 | 5.5 | 21 |
| Emergency responders / healthcare providers | 6 | 4.0 | 0.993 | 4.83 | 22 |
| Freight / rail operators | 6 | 3.83 | 1.0 | 4.5 | 23 |
| Local government / public works | 6 | 3.67 | 0.993 | 4.0 | 24 |
| Nearby residents / local communities | 6 | 4.5 | 0.981 | 4.67 | 24 |
| Public transit / mobility providers | 6 | 3.0 | 0.987 | 5.17 | 22 |
| Pedestrians / cyclists / vulnerable road users | 6 | 4.5 | 1.0 | 5.17 | 24 |

## Cases to look at before quoting a number

L2-agency, L2-local_gov, L2-residents, L2-drivers, L2-emergency, L2-transit, L2-freight, L1-05, L1-07, L1-17, L2-transit-A1, L2-drivers-A2, L2-vru-A2, L2-transit-A2

---

_Every metric-tool value in these answers is a deterministic synthetic placeholder (`rag/tools/synthetic.py`), labelled as such in the passage, the prompt and the API. The GIS layers are catalogued, not loaded._