---
name: thesis-significance
description: Statistical rigor for comparing NLP/LLM/RAG systems in the thesis — seeds and mean ± std, paired significance tests (approximate randomization, paired bootstrap) on per-example metrics such as EM, F1, Recall@k, MRR or nDCG, confidence intervals, and Holm correction for many comparisons. Use this whenever results of two or more systems, baselines or ablations are compared, whenever someone says one method "beats", "improves on" or "outperforms" another, before writing any results table, and when planning how many runs an experiment needs.
license: MIT
---

# Significance testing for system comparisons

A difference between two systems on one test set can come from noise: the particular test examples, or the random seed. A committee will ask whether a gain is real. This skill answers with a paired test on per-example scores, a confidence interval, and variance across seeds.

## What to report for every main comparison

1. **Mean ± std over 3–5 seeds** for each system. *Current project setting: one run with seed 42 per system (decision of 2026-12-10 in `docs/decisions.md`). Skip this item, state the single-seed limitation in the write-up, and keep items 2 and 3.* The seeds should cover everything random: initialisation, data order, sampling temperature, and LLM sampling. Say what was varied.
2. **The mean difference with a 95% bootstrap CI.**
3. **A two-sided paired test p-value,** with the method named.
4. **When there are several comparisons** (many baselines, many ablations), correct the p-values with Holm-Bonferroni and say so.

Write the result in words that match the evidence. "B improves F1 over A by 2.1 points (95% CI 0.8–3.4, approximate randomization p = 0.004, Holm-corrected over 4 comparisons)" is supported. "B is better" with no test is not.

## Why paired, and which test

Both systems answer the same examples, so compare them example by example. This removes the variance due to example difficulty, which an unpaired test would mix in.

- **Approximate randomization** (default, `--method permutation`): under H0 the two systems are exchangeable on each example. Randomly swap their scores per example, many times, and see how often the shuffled difference is at least as large as the observed one. It makes no distribution assumption and works for any per-example metric.
- **Paired bootstrap** (`--method bootstrap`): resample examples with replacement and test the shifted sample. It is common in MT and QA. The two tests usually agree. Report one, chosen before seeing results.
- **Corpus-level metrics** (BLEU-like, or nDCG computed over the whole set): resample whole examples and recompute the metric on each resample. The script works on per-example values; for a corpus-level metric, write per-example contributions or adapt the resampling.
- **Seeds versus examples.** The test above covers example sampling. Seed variance is reported separately, as mean ± std. When several seeds exist, the paired sample has to be built from them; see `aggregate_seeds()` in the script, and choose deliberately.

## Using the script

Per-example scores go in JSONL, one line per example and one file per seed:

```json
{"id": "q17", "em": 1.0, "f1": 0.83, "recall@5": 1.0}
```

```bash
python3 .claude/skills/thesis-significance/scripts/paired_test.py \
  --a exp/runs/bm25-s1/pred_scores.jsonl --b exp/runs/hybrid-s1/pred_scores.jsonl \
  --metric f1 --method permutation --n 10000
# several p-values from one family of comparisons:
python3 .claude/skills/thesis-significance/scripts/paired_test.py holm 0.004 0.03 0.20 0.01
```

The script prints JSON:
- the means and the difference (B − A)
- the 95% CI
- the p-value
- the number of examples and seeds
- the RNG seed

Save that JSON next to the runs, e.g. `exp/runs/compare-bm25-vs-hybrid-f1.json`. The results table can then cite it, and the auditor can re-check it.

## Planning: how many examples and seeds

- With small test sets (a few hundred questions), differences of 1–2 points are often not significant. Say so honestly; do not drop the test.
- Do not add seeds or examples after seeing a p-value just to cross 0.05. Decide the number of seeds in the proposal (`thesis-workflow`, phase 3).
- If there is no time for 3 seeds on the expensive LLM runs, report that limitation, and use at least the paired example-level test.

## Before citing the method in the thesis

These are background references for the tests. Verify each one through a lookup and add it to `refs/refs.bib` before citing; do not cite from this file.
- Dror et al., ACL 2018: guide to significance testing in NLP.
- Berg-Kirkpatrick et al., EMNLP 2012: empirical study of significance in NLP.
- Koehn, EMNLP 2004: bootstrap resampling for MT evaluation.
