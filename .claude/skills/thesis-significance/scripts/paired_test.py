#!/usr/bin/env python3
"""Paired significance test for two systems scored on the same test examples.

Each system is given as one or more JSONL files, one file per seed. Every line
holds an example id and per-example metric values, for example:
    {"id": "q17", "em": 1.0, "f1": 0.83, "recall@5": 1.0}

Examples:
    python3 paired_test.py --a exp/runs/bm25/seed*.jsonl --b exp/runs/hybrid/seed*.jsonl --metric f1
    python3 paired_test.py --a A.jsonl --b B.jsonl --metric em --method bootstrap --n 20000
    python3 paired_test.py holm 0.003 0.04 0.02

Methods (two-sided):
    permutation  approximate randomization: randomly swap A/B per example (sign flip)
    bootstrap    paired bootstrap: resample examples with replacement, shifted to H0
The 95% CI of the mean difference always comes from a percentile bootstrap.
"""
import argparse
import json
import sys

import numpy as np


def load_scores(path, metric):
    scores = {}
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            if metric not in row:
                sys.exit(f"{path}:{line_no}: metric '{metric}' missing")
            if row["id"] in scores:
                sys.exit(f"{path}:{line_no}: duplicate id {row['id']!r}")
            scores[row["id"]] = float(row[metric])
    return scores


def aggregate_seeds(scores_by_seed):
    """Combine per-seed scores into one score per example.

    scores_by_seed: list of dicts {example_id: score}, one dict per seed, all
    with the same ids. Returns one dict {example_id: score}.

    With a single seed there is nothing to combine.
    """
    if len(scores_by_seed) == 1:
        return scores_by_seed[0]
    # Current project decision (docs/decisions.md, 2026-12-10): one run per system,
    # seed 42, so this branch is not used yet. If multi-seed runs are added later:
    # TODO(user): decide how several seeds become one paired sample.
    # Options and trade-offs:
    #  (a) mean over seeds per example: one row per example, seeds treated as noise
    #      around the system's true score. n stays = number of examples, so the
    #      p-value is not inflated. This is the common choice.
    #  (b) pool seed x example pairs as separate rows: n grows by the number of
    #      seeds, so p-values become overconfident, since the rows are not independent.
    #  (c) refuse to combine and run one test per seed, then report all of them.
    # Implement your choice in 5-10 lines and return {example_id: score}.
    raise NotImplementedError(
        "Several seed files given, but the project runs one seed (42) per system "
        "(docs/decisions.md). Pass one file per system, or implement aggregate_seeds() first."
    )


def paired_arrays(a, b):
    if set(a) != set(b):
        only_a, only_b = sorted(set(a) - set(b))[:5], sorted(set(b) - set(a))[:5]
        sys.exit(f"Systems are scored on different examples. Only in A: {only_a} Only in B: {only_b}")
    ids = sorted(a)
    return np.array([a[i] for i in ids]), np.array([b[i] for i in ids])


def _batches(n, size, cells=2_000_000):
    """Split n resamples into batches so one batch holds at most ~cells values (~16 MB)."""
    step = max(1, cells // max(1, size))
    for start in range(0, n, step):
        yield min(step, n - start)


def permutation_means(diff, n, rng):
    """Means of diff under random per-example sign flips (A/B swapped)."""
    return np.concatenate([(rng.choice([-1.0, 1.0], size=(k, diff.size)) * diff).mean(axis=1)
                           for k in _batches(n, diff.size)])


def bootstrap_means(diff, n, rng):
    """Means of diff over examples resampled with replacement."""
    return np.concatenate([diff[rng.integers(0, diff.size, size=(k, diff.size))].mean(axis=1)
                           for k in _batches(n, diff.size)])


def permutation_pvalue(diff, n, rng):
    null = np.abs(permutation_means(diff, n, rng))
    return (np.sum(null >= abs(diff.mean()) - 1e-12) + 1) / (n + 1)


def bootstrap_pvalue(diff, n, rng):
    centered = diff - diff.mean()  # shift the sample so that H0 (mean diff = 0) holds
    null = np.abs(bootstrap_means(centered, n, rng))
    return (np.sum(null >= abs(diff.mean()) - 1e-12) + 1) / (n + 1)


def bootstrap_ci(diff, n, rng, level=0.95):
    means = bootstrap_means(diff, n, rng)
    lo, hi = np.percentile(means, [(1 - level) / 2 * 100, (1 + level) / 2 * 100])
    return float(lo), float(hi)


def holm(pvalues, alpha=0.05):
    """Holm-Bonferroni step-down. Returns (adjusted p, reject) in input order."""
    order = sorted(range(len(pvalues)), key=lambda i: pvalues[i])
    m, adjusted, running = len(pvalues), [0.0] * len(pvalues), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted, [p <= alpha for p in adjusted]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "holm":
        ps = [float(x) for x in argv[1:]]
        adj, rej = holm(ps)
        print(json.dumps([{"p": p, "p_holm": round(a, 6), "reject_at_0.05": r} for p, a, r in zip(ps, adj, rej)], indent=2))
        return 0

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", nargs="+", required=True, help="JSONL file(s) for system A, one per seed")
    ap.add_argument("--b", nargs="+", required=True, help="JSONL file(s) for system B, one per seed")
    ap.add_argument("--metric", required=True)
    ap.add_argument("--method", choices=["permutation", "bootstrap"], default="permutation")
    ap.add_argument("--n", type=int, default=10000, help="number of resamples")
    ap.add_argument("--seed", type=int, default=42, help="RNG seed, for a reproducible p-value")
    args = ap.parse_args(argv)

    a = aggregate_seeds([load_scores(p, args.metric) for p in args.a])
    b = aggregate_seeds([load_scores(p, args.metric) for p in args.b])
    xa, xb = paired_arrays(a, b)
    diff = xb - xa
    rng = np.random.default_rng(args.seed)
    test = permutation_pvalue if args.method == "permutation" else bootstrap_pvalue
    p = test(diff, args.n, rng)
    lo, hi = bootstrap_ci(diff, args.n, rng)
    print(json.dumps({
        "metric": args.metric, "n_examples": int(diff.size),
        "seeds_a": len(args.a), "seeds_b": len(args.b),
        "mean_a": round(float(xa.mean()), 6), "mean_b": round(float(xb.mean()), 6),
        "mean_diff_b_minus_a": round(float(diff.mean()), 6),
        "ci95_diff": [round(lo, 6), round(hi, 6)],
        "method": args.method, "resamples": args.n, "p_value": round(float(p), 6),
        "rng_seed": args.seed,
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
