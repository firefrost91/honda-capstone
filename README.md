# Central Ohio Transportation Safety — Local RAG

A retrieval-augmented chatbot over Columbus / Central Ohio transportation-safety
sources, running entirely on open-source models on your own machine. No API keys,
no data leaves the box.

It is built to answer the analytical questions a planner actually asks — *how have
trends changed*, *what should we prioritise*, *what do we still not know* — rather
than single-fact lookups, and to be explicit about the limits of its evidence.

---

## What it knows

| Layer | Count | What it is |
|---|---|---|
| Document chunks | 2,299 retained / 2,603 raw | Planning documents, historical reports, checked demographic tables, project evidence and dated transit material |
| Source cards | 56 eligible / 59 catalogued | Unavailable, map-only and mismatched originals stay excluded; replacements have separate provenance |
| GIS data cards | 29 eligible / 40 catalogued | Audited services, references and explicitly scoped local snapshots; 11 unresolved/mismatched entries remain excluded |
| Computed summaries | 139 | Regional aggregates, 127 local crash-site summaries, recovered HIN coverage and four local infrastructure summaries |

Loaded records include 7,167 dated West Columbus crash records, 509 features from the
catalogued HIN webmap, and local traffic-volume, speed-zone, road-inventory and crosswalk
subsets around Hilliard Rome/Renner. **Other GIS coverage remains catalogue-only.**
Counts are supported within the snapshots' boundaries; exposure-adjusted rates and causal
before/after claims are not established.

See the [current Option A/B handoff](docs/OPTION_AB_HANDOFF.md),
[source recovery review](docs/OPTION_A_SOURCE_REVIEW.md), and
[Hilliard Rome/Renner demonstration](data/cases/hilliard_rome_renner/README.md).

---

## Quick start

```bash
cd ~/Documents/columbus-safety-rag
python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt
./.venv/bin/python -m rag.index          # build the index (~1 min)
./.venv/bin/python -m app.server         # then open http://127.0.0.1:8000
```

Terminal chat instead of the browser:

```bash
./.venv/bin/python -m app.cli
```

One-shot question:

```bash
./.venv/bin/python -m app.cli -q "What should Columbus prioritise to reduce serious crashes?"
```

---

## How it works

```
question
   │
   ├─ query planning ........ rule-based facets + LLM-generated sub-queries
   │                          capped at 5 probes total (see Chunk floor below)
   │
   ├─ hybrid retrieval ...... BGE-small dense vectors ∥ BM25 (domain tokeniser)
   │                          fused with reciprocal rank fusion
   │
   ├─ selection ............. cap 3 passages/document · MMR for diversity
   │                          · floor on real document text vs catalogue cards
   │
   ├─ coverage diagnosis .... tells the model how thin its evidence actually is
   │
   ├─ generation ............ Qwen2.5-3B-Instruct-4bit via MLX (Apple Silicon)
   │                          answer pass, then a separate evidence-gap pass
   │
   └─ verification .......... template-echo removal · acronym repair ·
                              sentence-level attribution + groundedness ·
                              catalogue-figure check · geographic scope check
```

Each stage exists because a simpler version failed on these questions. The
reasoning is written up in the module docstrings; the short version:

**Query planning.** A broad question like "how have trends changed" embeds to the
centroid of several topics and retrieves none of them well. Splitting it into
facets and fusing the results reaches all of them.

**Hybrid retrieval.** Dense search misses exact identifiers (`SR-161`, PID
numbers); BM25 misses paraphrase. RRF combines them without needing the two score
scales to be comparable.

**Per-document caps.** The MORPC TIP is the largest single source in the corpus
(47% before the ingest sources were added, 27% after). Uncapped, it wins most
queries on surface area alone and every answer cites one document.

**Chunk floor.** Catalogue cards are short and keyword-dense (median 124 words
against 214 for document text), so on any question phrased around "data" they
sweep every slot — leaving an answer that inventories where evidence might live
without containing any. `min_chunk_fraction` reserves slots against that, but it
is a floor, not a cap: whatever it leaves over goes to whichever passages win
fusion, which is reliably the cards.

**Sub-query ceiling.** RRF scores breadth over depth. One ranking at rank 0
contributes `1/(rrf_k+1)` = 0.016; eight rankings at rank 25 contribute 0.093 —
5.7× more. So past a handful of probes, the passage that actually answers the
question loses to one that places mediocrely on every facet, and the cards are
built for exactly that. Measured on the 2,615-passage corpus, expected-source
recall by ceiling: 13 → 0.500, 6 → 0.600, 5 → 0.700. With the chunk floor at
0.7 as well, 0.750.

Both settings were tuned against the same ten eval questions they are measured
on, so 0.750 is in-sample. The mechanism is established independently (every
miss is a selection failure, not a ranking one — the expected source reaches the
candidate pool and is then dropped); the specific values are not validated, and
want a held-out split once the remaining 27 questions exist.

**Post-hoc attribution.** A 3B model will not reliably place `[S#]` markers, so
citation is treated as verification, not generation: every factual sentence is
embedded and matched against the passages it is supposed to rest on. Sentences
nothing supports are flagged inline as `[unsupported by retrieved evidence]`.
This is what catches fluent inventions — an early run expanded "HIN" to *High
Impact Neighborhood* instead of *High Injury Network*.

**Catalogue-claim check.** Similarity attribution has one blind spot it cannot
close: a sentence that quotes a crash count and cites only a GIS *catalogue*
entry is topically perfect and still fabricated, because those records were
never loaded. Any figure whose every citation is a data card is flagged
separately.

**Geographic scope check.** The highest-risk error for a regional RAG is not an
invented number but a real one attached to the wrong geography — these documents
constantly set a national statistic beside a regional one ("177,409 people across
the U.S. … Central Ohio has seen similarly concerning trends"). Similarity
attribution is blind to it, because the number really is in the cited passage. So
every figure is traced back to the sentence that governs it in the source, and a
national→local flip is reported.

**Split generation.** Asking one small model for the answer *and* the evidence-gap
section in a single shot makes it trade them off: it either leads with the gap
section and never writes an answer, or writes a good answer and forgets the
section. So the two are requested separately — a body retry if the answer is
missing, and a focused second pass for the gaps, which also produces much
sharper ones (naming Renner Road, McKinley Avenue and the COTSP rather than
"more data is needed"). A deterministic section derived from retrieval is the
last-resort fallback.

---

## Stakeholder perspectives and metric tools

Eight stakeholder groups will use this tool, and each reads the same evidence
through different numbers: a regional agency asks whether the five-year KSI
average is on its 2 %/yr target, a trauma surgeon asks how long the two serious
crashes took to reach a Level I centre, a resident asks what the 85th-percentile
speed is outside the school. `rag/tools` carries that:

* **`rag/tools/stakeholders.py`** - the eight profiles (agency, local_gov,
  residents, drivers, vru, emergency, transit, freight), their concerns, and the
  vocabulary that routes a bare question to one of them. The profile becomes a
  *perspective block* in the prompt, so the answer is framed for that group and a
  literal `[stakeholder]` in the question (the shared-scenario wording) is filled in.
* **`rag/tools/metrics.py`** - the catalogue of ~150 metrics with unit,
  definition and the standard each comes from (FHWA PM1 / PM3, Highway Safety
  Manual, MORPC's EPDO weights, NFPA 1710, Level of Traffic Stress, FRA crossing
  exposure, FHWA noise criteria ...). This is the contract a live tool must honour.
  The research behind it, with sources, is in `docs/stakeholder_metrics.md`.
* **`rag/tools/synthetic.py`** - fourteen stub tools (`crash_profile`,
  `safety_targets`, `network_screening`, `traffic_operations`, `speed_profile`,
  `vulnerable_user_profile`, `emergency_response_profile`,
  `transit_access_profile`, `freight_rail_profile`, `infrastructure_condition`,
  `community_impact_profile`, `growth_outlook`, `project_outcome_evaluation`, plus
  a `countermeasure_reference` table of published FHWA reduction factors). **Every
  value is synthetic**: deterministic for a location and year, internally
  consistent, scaled to the Columbus / MORPC aggregates - and labelled as a
  placeholder in the passage, the prompt, the warnings and the API.
* **`rag/tools/registry.py`** - picks tools for a question (the stakeholder's
  tools, led by any the question itself triggers; a "from 8 to 2" scenario calls
  the before/after evaluator first), reads the location and year out of the
  question, and renders each result as a `tool_metric` passage. Tool passages are
  embedded with the corpus model and go through the same sentence-level
  attribution as document text, so a figure the model quotes from one is verified
  like any other citation.

```bash
./.venv/bin/python -m app.cli -s emergency -q "Based on this information, how would you evaluate ..."
curl -s localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question":"...","stakeholder":"residents"}' | jq '.stakeholder, .tool_calls'
curl -s localhost:8000/stakeholders | jq     # profiles and their tools
curl -s localhost:8000/tools | jq            # tools and the metric catalogue
```

In the chat page the *Perspective* selector beside the composer does the same;
left on auto-detect, the stakeholder is inferred from the question's wording.
Synthetic metric tools are **off by default**. `CBRAG_TOOLS_ENABLED=1` enables demo placeholders; `CBRAG_MAX_TOOL_PASSAGES` caps how
many tool passages join the context (default 4). The stakeholder evaluation set
itself - three questions per group and the shared scenario - is in
`eval/stakeholder_questions.json`.

Replacing a stub with a live service means registering a function of the same
name in `rag/tools/synthetic.py` (or a new module) that returns `MetricValue`
rows with catalogue ids and setting `synthetic=False` on its `Tool` entry;
nothing downstream changes.

---

## Data quality, sources, embedding health and regression

The workflow for growing the corpus without making answers worse:

```bash
make install-dev
make ingest          # fetch + chunk the sources in data/source_registry.json
make ingest-gis      # aggregate crash counts from the ArcGIS crash layers
make quality         # what the hygiene pass kept and dropped
make index           # re-embed; also records embedding health in index/manifest.json
make collapse        # embedding-collapse diagnostics (fails on alarm or drift)
make regress         # corpus + retrieval gate against the committed baselines
make baseline        # once you're happy: accept the new state, then commit eval/baseline_*.json
```

**Corpus hygiene** (`rag/quality.py`, applied at load time — the raw chunk file is never
rewritten). Running headers and template lines that recur in ≥25% of a document's chunks are
stripped (the MORPC TIP's `PID: Project Name: …` block alone appeared ~300 times; 149k
characters removed in total), tables of contents and dot-leader pages are dropped, exact and
near duplicates are removed, `index_eligible` / `indexed_page_range` from the catalogue are
finally respected, and a short page-head split from its page is folded into the next chunk
instead of being lost. Short-but-substantive pages ("In 2019, 54 deaths occurred in 49 fatal
crashes") are kept. `make quality` writes the per-source table to `eval/data_quality.json`.

**More sources** (`rag/ingest/`). `data/source_registry.json` lists candidate documents found
by targeted search for the known coverage gaps — MORPC's COTSP and State of Safety reports
(trends), the 2025 Ohio SHSP, the Franklin County SS4A plan, the Vision Zero 2024 annual
report, the Ohio trauma registry and QuickClear (post-crash care), FHWA's Columbus
I-70/I-71 reconnection case study (King-Lincoln Bronzeville), plus retries of the two handoff
downloads that failed. Each entry names the question/gap it targets. `make ingest` downloads,
extracts (pdfplumber / HTML main-text), chunks into the existing schema and merges
idempotently; a failed retry never overwrites a good source. URLs are search results, not yet
downloaded — check `eval/ingest_report.json` after the first run.

**GIS aggregates** (`rag/ingest/gis_aggregates.py`). Field names are read from each layer's
metadata (never assumed; pin them in `data/gis_field_map.json` if matching fails), severity
codes are decoded only from the layer's own coded-value domains, and counts are grouped
server-side. Every passage states the layer, grouping and date that produced it; statewide
totals are labelled *NOT a Central Ohio figure*. A cross-year trend passage per county is
built from the per-year layers. Figures cited to these `data_summary` passages are allowed;
figures cited only to a catalogue `data_card` are still flagged.

**Embedding collapse** (`rag/embed_health.py`). Checks the stored vectors for anisotropy
(mean pairwise cosine), low effective rank / one dominant direction, near-duplicate rate,
hubness (k-occurrence skew + the top hub passages by id), per-source collapse (documents whose
passages are indistinguishable), and the query-side symptom — different eval questions
retrieving the same passages. Absolute thresholds are in `Thresholds` (override with
`CBRAG_HEALTH_<NAME>`), drift tolerances against `eval/embed_health_baseline.json` in
`DRIFT_TOLERANCE`. Every `make index` records the summary in the manifest.

**Regression gate** (`rag/regress.py`). Three tiers:

| tier | needs | checks |
|---|---|---|
| `corpus` | nothing | every eligible document still has passages; passage count hasn't dropped >5%; every `expected_sources` id exists |
| `retrieval` (default) | index + embedder | per question: recall of `expected_sources` in the final context, distinct documents, evidence share — deterministic (rule-based planning, no LLM) |
| `all` | + LLM | locality, groundedness ≥ 85%, gap section, `must_mention_any`, `forbidden` strings |

Questions live in `eval/questions.json`; the `schema` block there documents each field.
**To add the remaining questions, append entries** — only `id` and `question` are required.
A question with no baseline entry is held to the absolute checks and reported as *new* until
`make baseline` is run. `aspirational_sources` names registry documents that *should* surface
once ingested; they are reported, not gated.

## Evaluation

```bash
./.venv/bin/python -m rag.evaluate            # all prototype questions
./.venv/bin/python -m rag.evaluate --only 3 7 # a subset
```

Writes `eval/results.json` and a readable `eval/transcript.md`.

Current run on an M1 / 8 GB Mac, all ten questions passing:

| metric | value |
|---|---|
| mean locality (local proper nouns per answer) | 7.5 |
| mean distinct documents cited | 8.5 |
| mean groundedness | 100% |
| answers with an evidence-gap section | 10 / 10 |
| mean latency | 70 s |

Locality moves by a point or two between runs — generation is sampled, not
greedy. Latency is roughly half that with `CBRAG_GAP_SECOND_PASS=0`, at the cost
of vaguer gap sections.

The headline metric is **locality**: how many Columbus/Central Ohio proper nouns
and programme names the answer uses (`Renner Road`, `COTSP`, `SFY 2026–2029 TIP`,
`High Injury Network`). A general-purpose LLM answering the same questions from
memory scores near zero by construction — it has no way to name them. Alongside
it: groundedness, distinct documents cited, retrieval confidence, and whether the
answer produced its *what the evidence does not cover* section.

### The stakeholder set (Layer 1 + Layer 2)

`rag.evaluate_stakeholder_layers` produced the final-report numbers below (48 cases, `eval/stakeholder_results.json`, `eval/slide_summary.md`). `rag.evaluate_stakeholders` is the separate 34-question evaluator with LLM-judge and no-retrieval baseline options; it writes to `eval/reports/stakeholder/`.

The prototype set above asks ten questions with no perspective. The stakeholder
set in `eval/stakeholder_questions.json` is the one the client reviews: three
questions per group (Layer 1) and one shared scenario put to all eight groups
(Layer 2).

```bash
./.venv/bin/python -m rag.evaluate_stakeholder_layers --dry-run        # list cases, no model
./.venv/bin/python -m rag.evaluate_stakeholder_layers                  # all 48
./.venv/bin/python -m rag.evaluate_stakeholder_layers --layer 2 --addons skip   # the 8 shared-scenario answers
./.venv/bin/python -m rag.evaluate_stakeholder_layers --stakeholder vru freight
./.venv/bin/python -m rag.evaluate_stakeholder_layers --resume         # continue an interrupted run
./.venv/bin/python -m rag.evaluate_stakeholder_layers --summary-only   # rebuild reports, no model
```

Writes `eval/stakeholder_results.json`, `eval/stakeholder_transcript.md` and
`eval/slide_summary.md` (the tables and figures in presentation form). Each case
is checkpointed as it finishes, so a run killed at case 30 of 48 resumes at 31.

Scored on the same properties as the prototype set, plus three that only mean
something per stakeholder:

| metric | what it catches |
|---|---|
| `perspective_held` | the requested profile survived the pipeline instead of being re-detected as another group |
| `n_tool_calls` | which metric tools fired for this group |
| Layer-2 `mean_pairwise_overlap` | Jaccard over content words between the eight answers to the *identical* question. 1.0 would mean the perspective changed nothing |
| Layer-2 `mean_own_lens_lift` | how much more each answer engages its own group's stated concerns than the average other group's. 0.0 means the framing did no work |

The two Layer-2 metrics are the direct test of the central claim — that the same
evidence reads differently depending on who is asking — so they are the numbers
worth quoting.

For a mid-term vs final comparison on the prototype set, freeze the old run
before changing anything:

```bash
make eval-midterm-snapshot     # cp eval/results.json eval/results_midterm.json
make eval                      # re-run the same ten questions
make eval-summary              # before/after table in eval/slide_summary.md
```

Without that snapshot the report deliberately prints a single column and says
no before/after is claimed: the prototype and stakeholder sets are different
questions, and comparing their means would not be like for like.

---

## Configuration

Every setting in `rag/config.py` can be overridden with a `CBRAG_` env var:

```bash
CBRAG_FINAL_K=20 CBRAG_MAX_PER_SOURCE=2 ./.venv/bin/python -m app.cli
```

Useful ones: `FINAL_K`, `MAX_PER_SOURCE`, `MMR_LAMBDA`, `MIN_CHUNK_FRACTION`,
`LLM_BACKEND`, `LLM_MODEL`, `TEMPERATURE`, `CONTEXT_CHAR_BUDGET`.

### Swapping the model

The default is Qwen2.5-3B-4bit via MLX, chosen to fit comfortably on an 8 GB
Apple Silicon machine. Backends are auto-detected in order `mlx → ollama →
llamacpp → transformers`.

```bash
# larger model, if you have the RAM (~4.3 GB resident)
CBRAG_LLM_MODEL=mlx-community/Qwen2.5-7B-Instruct-4bit ./.venv/bin/python -m app.cli

# Ollama instead
ollama serve && ollama pull qwen2.5:7b-instruct
CBRAG_LLM_BACKEND=ollama ./.venv/bin/python -m app.cli

# GGUF via llama.cpp (Linux / Windows / CPU)
pip install llama-cpp-python
CBRAG_LLM_BACKEND=llamacpp CBRAG_GGUF_PATH=/path/model.gguf ./.venv/bin/python -m app.cli
```

With `CBRAG_LLM_BACKEND=none` retrieval still runs and answers become extractive —
useful for testing retrieval changes without generation cost.

---

## HTTP API

```bash
curl -s localhost:8000/health

curl -s localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question":"What data exists for pedestrian safety analysis?"}' | jq
```

`POST /ask/stream` is the same thing as server-sent events: `{"type":"token"}`
deltas followed by a final `{"type":"done"}` carrying the verified answer,
sources, groundedness and warnings.

---

## Known limits

- **Coverage is uneven.** Historical Long Street Bridge evidence, state-level emergency guidance,
  transit-access planning and a dated COTA reroute snapshot are available. Project-level causal
  before/after studies, local dispatch times and measured construction impacts remain gaps.
- **GIS coverage is selective.** Regional aggregates plus a dated West Columbus snapshot support
  counts and 127 exploratory hotspot summaries. Most other GIS datasets remain metadata only.
  No matched exposure denominators are available for rates. Eleven unresolved/mismatched GIS
  entries are excluded from retrieval.
- **Audited data and handoff:** see [the data repair report](docs/DATA_REPAIR_REPORT.md), including
  scope, validation, remaining collection tasks and index rebuild instructions.
- **PDF extraction is imperfect.** Tables and figure-heavy pages come through
  ragged; some numbers live only in images and are invisible to retrieval.
- **A 3B model is the weak link**, not retrieval. It occasionally writes flat,
  list-like prose. Moving to 7B noticeably improves synthesis if RAM allows.
- **Groundedness is a similarity check**, not entailment. It reliably catches
  topical invention, and the scope and catalogue checks close the two specific
  blind spots that mattered most here — but it will not catch a correctly-themed
  sentence that reverses a document's meaning.
- **Warnings are part of the answer.** A response can be 100% "grounded" and still
  carry a scope-mismatch or catalogue-figure warning. Read them.

## Layout

```
rag/          corpus · quality · lexical · index · embed_health · retrieve · llm ·
              prompts · postprocess · attribute · pipeline · evaluate · regress
rag/ingest/   fetch · extract · chunk · gis_aggregates · __main__ (CLI)
rag/tools/    stakeholders · metrics · synthetic (stub tools) · registry
docs/         stakeholder_metrics.md - the metrics per stakeholder, with sources
app/          cli.py · server.py · static/index.html
data/         documents.json · document_chunks.jsonl · gis_sources.json ·
              source_registry.json · derived/ (GIS aggregates)
eval/         questions.json · stakeholder_questions.json · local_lexicon.json ·
              results.json · transcript.md · data_quality.json · baseline_*.json ·
              embed_health_baseline.json
tests/        test_rag · test_tools · test_quality · test_ingest · test_embed_health ·
              test_regression
.github/      workflows/ci.yml — unit tests, index build, collapse check, retrieval gate
```
