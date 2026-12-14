# Topic memo (Đề tài luận văn)

Copy to `docs/topic-memo.md` once a candidate is chosen. 1–2 pages. Every claim about prior work cites an entry in `refs/refs.bib`.

- Working title:
- Student / advisor:
- Date, version:

## 1. Problem (Vấn đề)

What does not work today, for whom, and how we know (cite).

## 2. Motivation (Động lực)

Why it matters: users, cost, language (e.g. Vietnamese), or a gap the literature names itself.

## 3. Research question and objectives (Câu hỏi nghiên cứu)

- RQ1: one question that an experiment can answer.
- Objectives: what the thesis will build or measure.
- Out of scope:

## 4. Prior work and position (Định vị)

The 3–5 closest works and how this thesis differs. Link the novelty searches: `lit/search-log.md` rows <dates>, `docs/topic-candidates.md` §3.

Novelty statement: "Searches X, Y, Z on <dates> did not find work that <does exactly this>." Do not write "this is the first" (`research-integrity:research-integrity`).

## 5. Feasibility (Tính khả thi)

- Data: source, size, licence, language, access confirmed?
- Compute: what runs where (Kaggle / other GPU), rough GPU-hours.
- Pilot: run folder(s) in `exp/runs/` and what they showed, or why no pilot was possible.
- Timeline: milestones up to the proposal.
- Main risks and the fallback for each.

## 6. Evaluation sketch (Đánh giá dự kiến)

Metrics, baselines, and datasets planned. The binding version comes in the proposal (phase 3).

## 7. Advisor feedback (Ý kiến GVHD)

Date, what was agreed, what must change. Also add a row to `docs/decisions.md`.
