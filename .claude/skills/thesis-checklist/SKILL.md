---
name: thesis-checklist
description: Reporting and rigor checklists for the NLP/LLM/RAG thesis — ACL Responsible NLP checklist (sections A–E, especially C1–C4 on compute, hyperparameters, statistics and packages), the NeurIPS paper checklist, REFORMS for ML-based science, and the AI-use disclosure. Use this at every phase gate, before freezing the evaluation, before reporting results, before handing a chapter to the advisor, and whenever the user asks whether experiments or a chapter are "đủ chuẩn", reproducible, or ready for a committee or an ACL-style venue.
license: MIT
---

# Thesis checklist

The checklists turn "is this rigorous enough?" into concrete questions a committee or a reviewer will ask. Use them as the definition of "done" at each gate in `thesis-workflow`.

The item wording below is a **paraphrase**, kept short for working use. Before quoting an item in the thesis, or answering a venue's form, open the official version for that venue and year (links in `references/checklists.md`), because forms change between cycles.

## How to run a check

1. Pick the checklist that fits the moment (table below).
2. For each item, answer **yes / no / not applicable**. Give the evidence: a file path, a section of the thesis, or a run ID.
3. A "no" is acceptable when it is stated and justified. The goal is honesty, not a full row of yeses. Put each unresolved "no" in the gate report as an open item.
4. Save the result as `docs/checklists/<phase>-<date>.md`, so the next gate can see what changed.

| Moment | Use |
|---|---|
| Proposal gate (before freezing eval) | ACL section C as a plan, plus B for datasets you will use; NeurIPS items 4–8 as a plan |
| Experiment gate (before reporting) | ACL C1–C4 against actual runs; NeurIPS 4–8; REFORMS modules on leakage and on metrics and uncertainty |
| Chapter handed to advisor | ACL A (limitations, risks), B (artifact citations and licenses), E (AI use) |
| Before defence or submission | everything, plus the AI-use statement |

## ACL Responsible NLP checklist (paraphrased)

**A. Every paper**
- A1: Limitations are discussed.
- A2: Potential risks are discussed.

**B. Scientific artifacts** (datasets, models, code) used or created
- B1: Their creators are cited.
- B2: Their licenses or terms of use are stated.
- B3: Your use matches their intended use; any artifact you release states its intended use.
- B4: The steps taken against personal information or offensive content are described.
- B5: Their documentation is given: domains, languages, demographics.
- B6: Statistics are reported, such as split sizes.

**C. Computational experiments** (the core of an empirical thesis)
- C1: Model parameter counts, total compute budget (e.g. GPU hours) and infrastructure.
- C2: The experimental setup, including the hyperparameter search and the best values found.
- C3: Descriptive statistics: error bars, and whether a reported number is a max, a mean or a single run.
- C4: Packages used for preprocessing, normalization and evaluation, with versions and settings.

**D. Human annotators or participants**
- D1: The full instructions given to them.
- D2: How they were recruited and paid.
- D3: How consent was obtained.
- D4: Ethics review or approval.
- D5: Their demographic or geographic characteristics.

**E. AI assistants**
- E1: How AI assistants were used in the research and writing. Build this from `docs/ai-use-log.md`.

## NeurIPS paper checklist (paraphrased item names)

1. Claims match the results.
2. Limitations.
3. Theory assumptions and proofs.
4. Reproducibility of experimental results.
5. Open access to data and code.
6. Experimental setting and details.
7. Statistical significance: error bars, correctly defined.
8. Compute resources.
9. Code of ethics.
10. Broader impacts.
11. Safeguards.
12. Licenses for existing assets.
13. New assets documented.
14. Crowdsourcing and human subjects.
15. IRB approvals.
16. Declaration of LLM usage.

NeurIPS reviewer guidance says a "no" on some items is not by itself a reason to reject. For a thesis, still treat each item as a quality criterion: these are exactly the questions a committee asks.

## REFORMS (ML-based science)

Use REFORMS mainly for its modules on **data leakage** and on **metrics and uncertainty**. Its other modules are study goals, computational reproducibility, data quality, preprocessing, modeling, and generalizability and limitations. The full list is in `references/checklists.md`.

## RAG/LLM additions specific to this thesis

These come from the evaluation literature and the experiment audit. They are not on any official form, but committees for RAG work raise them.

- **Retrieval and generation separately.** Report retrieval metrics (Recall@k, MRR, nDCG) apart from generation metrics (EM/F1, faithfulness), so an improvement can be attributed to one or the other.
- **LLM-as-judge.** Validate the judge against human labels and report agreement (`thesis-evals-validate-evaluator`). Give the judge model's name and version, and the prompt.
- **Same budget for baselines.** Tune baselines with the same budget as the proposed method. If a reproduced baseline differs from its paper, explain the gap.
- **Contamination.** Can the LLM have seen the test set during pre-training? Say what was checked.
- **Vietnamese data.** State the Unicode normalization and word segmentation used (`thesis-vi-nlp`), because they change the scores.
- **Cost and latency.** Report them where they matter for the claim, e.g. "cheaper RAG".

## Output format for a gate check

```markdown
# Checklist — <phase> — <date>
| Item | Answer | Evidence | Note |
|---|---|---|---|
| ACL C1 | yes | exp/runs/2027-01-10-bm25/config.json; thesis/ch4.tex §4.2 | 2×T4, 6 GPU-h |
...
## Open items (blocking the gate)
## Accepted "no" answers (with reason)
```
