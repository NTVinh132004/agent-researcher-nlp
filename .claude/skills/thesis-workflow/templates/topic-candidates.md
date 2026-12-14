# Topic candidates

The working file for phase 1. Copy to `docs/topic-candidates.md`. Keep every candidate here, including the ones dropped, with the reason: dropped ideas can recombine later, and the list shows the committee how the topic was chosen.

Updated: YYYY-MM-DD

## 1. Landscape (khảo sát bối cảnh)

Area: <the broad area the user gave, e.g. "RAG cho văn bản pháp luật tiếng Việt">

Searches: see `lit/search-log.md`, rows dated <dates>. Every paper named below comes from those searches; no paper from memory.

- Sub-directions and main approaches, each with 1–3 papers (bibkey or arXiv/ACL ID):
- Open problems and recurring limitations the papers state themselves:
- Datasets and benchmarks available, with licence and language:
- What failed to load or was blocked:

Checkpoint: the user confirmed or narrowed the scope on YYYY-MM-DD: <what they said>.

## 2. Candidates

| ID | Research question (one sentence) | Mode (problem-first / solution-first) | Data | Compute | Closest prior work found | Status |
|---|---|---|---|---|---|---|
| C01 | | | | | | open |

Status values: open · shortlisted · piloted · chosen · dropped (<reason>).

## 3. Novelty check for the shortlist

For each shortlisted candidate: the queries run (rows in `lit/search-log.md`), the closest work found, and how the candidate differs. A search that found nothing is reported as "not found by these searches", never as "novel" (`research-integrity:research-integrity`).

## 4. Critique

Output of `research-desk:llm-council` on the top 3, summarised: strongest case, named risks, the cheapest experiment that could kill each idea.

## 5. Pilots

| Candidate | Run folder in `exp/runs/` | What it tested | Signal | Decision |
|---|---|---|---|---|

A candidate without a pilot gets a one-line reason. Rank by pilot signal, not by how good the idea sounds.

## 6. Choice

Output of `research-desk:decision-matrix` with the user's criteria and weights, the chosen candidate, and the backup. The advisor's agreement goes in `docs/decisions.md`; the chosen topic goes in `docs/topic-memo.md`.
