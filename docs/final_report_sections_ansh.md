# Final report: sections 3.5, 4.1, 4.2 (Ansh)

## 3.5 Prototype Implementation and Capabilities

The prototype is a retrieval-augmented generation (RAG) assistant that answers transportation-safety questions about Columbus and Central Ohio from local evidence. It runs entirely on open-source models on a single laptop (Apple M1, 8 GB). No API keys are needed and no data leaves the machine. It can be used through a browser chat page (FastAPI server), a terminal client, or an HTTP API (`POST /ask` and a streaming `/ask/stream`).

**Knowledge base.** The corpus holds 2,372 indexed passages:

- 2,273 text chunks drawn from 55 local documents, including the MORPC Central Ohio Transportation Safety Plan (COTSP), the 2024–2050 Metropolitan Transportation Plan and its attachments, the SFY 2026–2029 TIP, both Vision Zero Columbus action plans, the 2025 Ohio SHSP, the Franklin County SS4A Safety Action Plan, and MORPC's State of Safety reports.
- 54 document "source cards" giving each document's publisher, scope and caveats.
- 38 "data cards" cataloguing regional GIS datasets, such as the ODOT crash layers, AADT, the Columbus High Injury Network, sidewalks and signals.
- 7 aggregate crash-count summaries computed from the ODOT and Columbus crash layers.

Before indexing, a hygiene pass (`rag/quality.py`) cleans the raw extracted text. It removes 178,026 characters of repeated headers and boilerplate, plus tables of contents, garbled extractions, and exact and near duplicates. That brings 2,580 raw chunks down to 2,273.

**Pipeline.** Each question passes through six stages:

1. *Query planning* splits a broad question into up to five facet sub-queries. "How have trends changed" otherwise retrieves none of its topics well.
2. *Hybrid retrieval* combines dense vectors (BAAI/bge-small-en-v1.5) with BM25 keyword search and fuses the two rankings by reciprocal rank fusion. Dense search alone misses exact identifiers such as route or project numbers.
3. *Selection* allows at most three passages per document, uses MMR for diversity, and keeps a floor of real document text so catalogue cards cannot fill every slot.
4. *Coverage diagnosis* tells the model how thin the evidence is.
5. *Generation* uses Qwen2.5-3B-Instruct (4-bit, via MLX). The answer is written in one pass and a "what the local evidence does not cover" section in a second.
6. *Verification* embeds each factual sentence and matches it against the passages it cites, then adds `[S#]` citations. Sentences with no support are flagged inline. Two further checks catch errors that similarity matching cannot:
   - a figure whose only citation is a GIS catalogue entry, whose records were never loaded
   - a figure from a national statistic presented as a Central Ohio one

**Stakeholder perspectives.** The assistant can answer from the viewpoint of eight stakeholder groups: state and regional agencies, local government and public works, residents, drivers, vulnerable road users, emergency responders, transit and freight/rail. The perspective is selected explicitly or detected from the question's wording. It adds a framing block to the prompt and selects metric tools for that group from a catalogue of about 150 metrics. Each metric is tied to a published standard, such as FHWA PM1/PM3, the Highway Safety Manual, MORPC's EPDO weights, NFPA 1710 or Level of Traffic Stress (`docs/stakeholder_metrics.md`). The fourteen metric tools currently return synthetic placeholder values, and every answer labels them as such. Replacing a stub with a live data service does not change the rest of the pipeline.

**Engineering safeguards.** Four safeguards keep the corpus from degrading as it grows:

- unit tests
- an embedding-health check that detects vector collapse and hubness
- a regression gate that fails if expected-source recall or passage counts fall below committed baselines
- a CI workflow that runs these on every change

**Capabilities and limits in practice.** The prototype answers analytical planning questions with cited, page-level local evidence and says what that evidence does not cover. It names specific corridors, intersections and plans, such as Renner Road & Hilliard Road, McKinley Avenue and the COTSP. It will not compute crash counts or rates from GIS records it has not loaded. Its weakest component is the 3B language model, which sometimes writes flat, list-like prose. A 7B model can be substituted by changing one configuration setting where memory allows.

## 4.1 Evaluation Dataset and Scoring Criteria

**Prototype question set.** The primary evaluation uses ten open-ended questions (`eval/questions.json`) written to match what a Central Ohio planner asks rather than single-fact lookups. Each covers a different category:

- current safety issues
- long-term community impacts of past infrastructure
- evidence gaps before recommending an improvement
- cost and schedule overruns
- prioritization for reducing serious crashes
- 5–10-year trends
- growth-driven future risk
- post-crash emergency response
- combining local data types
- trade-offs between road-user groups

Each question lists the local documents a good answer should draw on (`expected_sources`), plus terms it must or must not contain.

**Stakeholder question set.** A second set (`eval/stakeholder_questions.json`) reflects the eight stakeholder groups and has two layers. Layer 1 asks three questions per group (24 total), each on a different concern. Layer 2 puts one shared scenario to all eight groups to test whether the same evidence is read differently from each perspective: an intersection project cut crashes from 8 to 2 per year, but both remaining crashes were serious and pedestrian concerns remain. Layer 2 has 24 cases: the scenario asked of each group (8), plus two follow-up questions per group (16). With Layer 1, the set has 48 cases.

**Scoring criteria.** Answers are scored automatically:

| Criterion | Definition |
|---|---|
| Locality | Distinct Columbus/Central Ohio terms (from a 70-term local lexicon) used in the answer. This is the headline metric, because a general-purpose model has no way to name local plans and projects. |
| Specific local terms | Locality minus the agencies, cities, counties and interstates a general model already knows. What remains is plans, projects and corridors only. |
| Verified citations | `[S#]` citations that survive sentence-level verification against the cited passage |
| Distinct documents | Number of different local documents behind the answer |
| Groundedness | Share of sentences whose embedding matches a cited passage (cosine ≥ 0.50) |
| Figures attested | Share of numbers in the answer (excluding years) that appear verbatim in the corpus |
| Names its limits | Whether the answer includes a section on what the evidence does not cover |
| Expected-source recall | Share of each question's `expected_sources` that reach the final context. This is deterministic and needs no LLM, so it is used as the regression gate. |
| Latency | Seconds from question to verified answer |

The stakeholder set adds three measures:

- whether the requested perspective was kept through the pipeline
- the average word overlap between the eight Layer 2 answers (1.0 would mean the perspective changed nothing)
- the "own-lens lift": how much more each answer addresses its own group's concerns than the other groups' concerns

**Frontier baseline.** To test whether local retrieval adds value over a strong general model, the same ten questions were put to Claude Fable 5.1 with no tools and no retrieval. Both sets of answers were scored with the same metrics (`eval/compare_frontier.py`). A deeper comparison on Question 1 also measured:

- how many sentences closely restate some local document (cosine ≥ 0.75)
- how much of the answer's phrasing appears word for word in the corpus

## 4.2 Evaluation Result and Analysis of the Result

All runs used Qwen2.5-3B-Instruct (4-bit) on an Apple Silicon laptop.

| Metric | Prototype set, mid-term | Prototype set, final | Stakeholder set (48 cases) | Claude Fable 5.1, no retrieval |
|---|---|---|---|---|
| Local terms per answer | 7.5 | 8.0 | 4.2 | 5.2 |
| Distinct local documents per answer | 8.5 | 6.5 | 4.9 | 0 |
| Groundedness | 100% | 100% | 99.3% | not checkable |
| Answers with an evidence-gap section | 10/10 | 10/10 | 48/48 | 9/10 name limits |
| Mean latency | 70 s | 122 s | 99.5 s | seconds |

The Claude column answered the same ten prototype questions as the mid-term run, from memory.

In the stakeholder set, the requested perspective was kept in all 48 cases, and every answer called at least one metric tool. The eight answers to the shared Layer 2 question had a mean word overlap of only 0.27, and each answer engaged its own group's concerns more than the other groups' concerns (own-lens lift 0.43).

**Analysis.**

*Local retrieval adds what a frontier model cannot.* Claude wrote fluent answers, but every local name it used was one a general model already knows (MORPC, COTA, I-70), and it cited nothing. Only the RAG answers named specific Central Ohio plans and locations, such as the COTSP, Renner Road & Hilliard Road and McKinley Avenue, each traced to a cited page. On prioritization, evidence-gap and data-synthesis questions, the RAG answers averaged 3–5 specific local terms per answer against Claude's 0. Claude scored higher where widely reported history fills the gap, such as the I-70/I-71 reconstruction and cost overruns. On those questions the RAG correctly said its corpus held no evidence, rather than filling the gap from memory.

*Perspective framing works.* The same evidence produced substantially different answers for each stakeholder group, which supports the project's central claim. Stakeholder answers were less local than prototype answers, though. The corpus is thin on role-specific topics such as EMS response, transit and freight. Fourteen of the 48 cases were flagged for thin local detail, including seven of the eight shared-scenario answers about a hypothetical intersection.

*The system improved, at a cost.* From mid-term to final, locality rose slightly and grounding held at 100%. Metric-tool passages took context slots, so answers drew on fewer documents, and latency nearly doubled.

**Caveats.**

- Groundedness is a similarity check, not entailment.
- The retrieval settings were tuned on the same ten questions they are scored on.
- All metric-tool values are synthetic placeholders.
- The Layer 2 scores measure word overlap, not correctness.

Overall, a small open-source model with local retrieval and verification produced answers that were more specific to Central Ohio, traceable to sources and explicit about their gaps than a much larger model answering from memory.

## References

- AASHTO. (2010). *Highway Safety Manual* (1st ed.). American Association of State Highway and Transportation Officials.
- City of Columbus. (2023). *Vision Zero Columbus Action Plan 2023–2028*.
- City of Columbus. (2025). *Vision Zero Columbus Annual Report 2024*.
- Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. *Proceedings of SIGIR 2009*, 758–759.
- Carbonell, J., & Goldstein, J. (1998). The use of MMR, diversity-based reranking for reordering documents and producing summaries. *Proceedings of SIGIR 1998*, 335–336.
- Federal Highway Administration. *Safety Performance Management Measures (PM1)*, 23 CFR 490 Subpart B.
- Franklin County Engineer's Office. (2026). *Franklin County SS4A Safety Action Plan*.
- Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems 33*.
- Mid-Ohio Regional Planning Commission. (2019). *Central Ohio Transportation Safety Plan*.
- Mid-Ohio Regional Planning Commission. (2024). *Metropolitan Transportation Plan 2024–2050*.
- Ohio Department of Transportation. (2025). *Ohio Strategic Highway Safety Plan*.
- Qwen Team. (2024). *Qwen2.5 Technical Report*. arXiv:2412.15115.
- Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333–389.
- Xiao, S., Liu, Z., Zhang, P., & Muennighoff, N. (2023). C-Pack: Packaged resources to advance general Chinese embedding (BGE). arXiv:2309.07597.
