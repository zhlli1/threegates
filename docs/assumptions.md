# Assumptions — the short version

The full, normative statement of every assumption is the
[statistical contract](statistical-contract.md) (§§2–7). This page is the
reader-facing summary that reports link to.

1. **Intervals are about a task universe, not the fixed task set.** A score
   on the released tasks is exact (a census). Bootstrap intervals quantify
   how scores and ranks would move under a comparable redraw of the task
   set, assuming the released tasks are one draw from the target task
   population. Released tasks are curated, not randomly sampled, so
   intervals are **lower bounds** on generalization uncertainty.
2. **Uncertainty components are reported separately, never merged.**
   Task-sampling, run-to-run, distribution-shift and judge/protocol
   components have different evidence requirements. A component the input
   does not measure is reported as **not measured** — a narrow task-level
   interval never implies the others are small.
3. **δ is a decision threshold, not an equivalence margin.** It is the
   smallest difference that would change the decision the comparison
   feeds. Design-resolvability (MDE ≤ δ) is a statement about a design's
   operating characteristics at α = 0.05 and 80% power, not a guarantee
   about realized data; the MDEs are diagnostics at the *observed*
   paired-difference variance.
4. **Win shares are task shares and bootstrap shares.** P(A>B) is the share
   of shared tasks A wins; the bootstrap share is the fraction of
   resamples in which A's mean exceeds B's. Neither is a posterior
   probability.
5. **Planning numbers are scenario analysis.** Required-task and cost
   figures assume the pilot's σ_d carries to future tasks, costs
   extrapolate at the declared unit price, and task dependence is not
   severe. They are order-of-magnitude planning aids. More runs of the
   same tasks are **not** a substitute for more tasks.
6. **Missing data is described, not explained.** Validation detects
   coverage differences and missingness patterns; it does not identify
   why data are missing, and no result depends on an unstated
   missingness assumption.
7. **Reproducibility level.** Same inputs + same versions + same seed →
   agreement within floating-point tolerance. Bit-for-bit identity across
   environments is not promised; `manifest.json` records everything
   needed to check.
