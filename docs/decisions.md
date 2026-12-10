# Decisions and gate overrides

Record every decision that changes the research design, and every time a gate in `thesis-workflow` is passed without meeting all its criteria (with the reason).

| Date | Phase | Decision or override | Reason | Who agreed |
|---|---|---|---|---|
| 2026-12-10 | 4. Experiments (decided in advance) | One run per configuration with seed 42. Overrides the gate condition "3–5 seeds per configuration, mean ± std". Seed variance is not measured for now. | Keep the experiment workload light at this stage. The paired example-level test (`thesis-significance`) still applies, and the thesis Limitations section must state that results come from a single seed. Revisit before the final results. | User |
