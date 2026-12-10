# Demo script: local RAG + Fable comparison (about 4 minutes)

**Before you start**
- Chat UI open at http://localhost:8010 (model already warmed up).
- Dashboard open in a second tab at http://localhost:8031.
- One live question only. An answer takes about 2 minutes (the warm-up took 134 s), so the script talks over it. If it hasn't landed by 2:00, carry on with the "Why local" section until it does.

Bold lines are actions. Everything else is spoken, roughly 530 words at a relaxed pace.

---

### 0:00 Open (15 s)

> This is our Central Ohio transportation safety assistant. It runs entirely on this laptop: a 3-billion-parameter open model, plus the local documents the region actually publishes. Let me ask it something a planner would ask.

**Click the "Data sources" card.**

### 0:15 While it works: what's happening (60 s)

> It's working through a pipeline we built because a small model can't do this alone.
>
> First, it splits a broad question into a few focused searches. One search for a broad question lands in the middle of several topics and finds none of them well.
>
> Second, it searches two ways at once: by meaning, and by exact keywords. Meaning-based search misses identifiers like "SR-161". Keyword search misses paraphrase. We fuse the two rankings.
>
> Third, it balances the evidence. No single document can take over, and near-duplicate pages are filtered out.
>
> Then the model writes the answer, and in a separate pass writes what the evidence does *not* cover. When we asked for both at once, the small model kept dropping one.

### 1:15 Why local (35 s)

> Why not just use a frontier model? Three reasons. Cost: this runs for zero dollars per question. Privacy: no query ever leaves the device. And, as I'll show in a moment, on local questions the right context matters more than model size.
>
> One last step happens after the answer is written: every sentence is checked against the passages it cites. A citation here is verified, not just generated.

### ~2:00 Answer lands: walk the result (40 s)

**Scroll slowly through the answer.**

> Look at what it names: ODOT's crash and traffic-volume data, MORPC's regional safety plan, Franklin County's safety action plan, and specific Columbus intersections. Not generic national advice.

*(Say only names you can see on screen. Each run's wording differs. In the warm-up, those four were all present.)*

**Hover or click a source link.**

> Every claim links to the source document and page.

**Scroll to "What the local evidence does not cover".**

> And it tells you where its evidence runs out. For a planner, that's often the most useful part.

### 2:40 Switch to the dashboard (70 s)

**Switch to the dashboard tab.**

> We put the same ten evaluation questions to Claude Fable 5.1, a frontier model, answering from its own knowledge, and scored both sides the same way.

**Point at the left two cards.**

> On one side, a 3-billion-parameter model, 1.7 gigabytes, on a laptop, free to run. On the other, a frontier model in the cloud, billed per token.

**Point at the hero numbers.**

> With the right context, the small model wins on local evidence. Nine verified citations per answer against zero. Six and a half local documents per answer against zero. Eight local places and agencies named against about five.

**Point at the "Corridors, plans & projects" row.**

> This row is the one I'd point to. Specific corridors, plans and projects: things that exist only in local documents. The frontier model named none.

**Scroll to the six harness cards.**

> And these are the six decisions that make it work. None of them is a bigger model. The improvement comes from retrieval, evidence selection, and verifying the answer afterwards.

### 3:50 Close (10 s)

> A small open model, the right local context, and a verification layer: that combination beats a frontier model on local, cited, checkable answers, and it runs on a laptop.

---

## If you're asked

| Question | Answer |
|---|---|
| Is it more *accurate* than Fable? | We measured grounding and local specificity, not accuracy against an answer key. Scoring against the master evaluation set's expected answers is the next step. |
| Why is it slow? | About 2 minutes an answer: several model passes on a laptop, including the separate gap pass and verification. |
| What are the "synthetic" figures? | Metric tools return labelled placeholder values. The GIS layers are catalogued but not loaded yet, and every answer says so at the top. |
| Is Fable better at anything? | Its answers are shorter, and all of its figures appear in our corpus, against 92% for ours. Overall it's broader; locally it has nothing to cite. |
| What did each model cost? | Ours: $0 per query. Fable 5.1 list price: $10 per million input tokens and $50 per million output tokens. We didn't log tokens for the Fable run, so there's no per-answer figure. |

**Backup questions** (if the live one goes wrong): "Growth & risk" and "Current issues", the other two cards. Don't read out its Engineer's Office name ("Central Ohio Engineer's Office" should be Franklin County), or the "Current issues" claim that COTA runs Safe Routes to School.

*Numbers: `eval/frontier_comparison.json` (final run, 2 Dec 2026, questions GEN-01 to GEN-10). Model size: Qwen2.5-3B-Instruct 4-bit weights, 1,736,293,090 bytes.*
