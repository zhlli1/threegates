# threegates statistical contract

**Version 1.0 — frozen 2026-10-22.** This document is the normative
specification of what threegates computes and what its outputs mean. It
transcribes the methodology of the paper *Three Gates, Applied* (cited as
"the paper", § numbers refer to it). Where the paper is silent and the tool
must still decide, the decision is marked **[tool rule]** and is part of
this contract, not of the paper. If code and this contract disagree, the
contract wins and the code has a bug.

## 1. Input contract

A long-table CSV, one row per configuration × task (× run):

```
config, task, score, [run], [stratum columns ...], [cost]
```

- Required: `config`, `task`, `score`. Scores are numeric; binary (0/1) or
  graded in a declared range (default [0, 1]).
- Optional: `run` (replicate identifier), one or more stratum columns
  (categorical, used by Gate 3), `cost` (cost of that row's evaluation;
  its unit semantics — per task-run, per run, per configuration — must be
  declared by the caller, because a results file alone cannot establish
  them).

### 1.1 Loading is validation

`load_results()` loads, validates and normalizes; `audit()` only ever sees
validated data. Five checks run at load:

1. Duplicate `config × task` records without a `run` column to give them
   replicate semantics → **error** (loading is blocked).
2. Task-coverage differences across configurations and missingness patterns
   across observable strata → **warning + risk note**. The loader detects
   and reports missingness *patterns*; it does **not** claim to identify
   the missingness *mechanism*, which a results file generally cannot
   establish. Any downstream handling proceeds only under assumptions
   stated in the report.
3. Scores outside the declared range, or mixed scales detected within a
   file → **error**.
4. Strata with very few tasks, or empty strata → **warning**; Gate 3 marks
   the affected analysis `Qualified` (see §4).
5. `cost` semantics undeclared → planning cost outputs are
   `Not Assessable` (task counts are still reported).

Invalid input (missing required columns, out-of-range scores, unresolvable
duplicates) blocks loading with an explicit error. Valid data with
insufficient evidence never blocks anything: it downgrades statuses (§4).

## 2. Estimands and inference modes

Two inference targets are kept distinct throughout (paper §3.3):

- **Fixed-set description.** A configuration's mean score on the released
  task set is a census quantity: exact, with no sampling interval. If the
  input has no replicates, run-to-run variability is *not estimable* and
  is reported as not measured — never as zero.
- **Task-universe generalization.** Intervals, rank distributions and
  reversal probabilities concern performance over the benchmark's task
  universe, treating the released tasks as one realized draw. Released
  tasks are curated, not randomly sampled, and tasks within a benchmark
  are related; where such correlation is positive the intervals are
  optimistic. **Every interval threegates reports is therefore a lower
  bound on the relevant generalization uncertainty**, and every interval
  is labeled with this inference mode and its assumption.

### 2.1 Resampling unit

The resampling unit is the **task**. In the bootstrap, tasks are resampled
with replacement and *all runs of a resampled task are carried together*
(task-level cluster bootstrap, paper §3.3). Rows are never treated as
independent observations. Defaults: 10,000 resamples, percentile
intervals, seed fixed and recorded in the manifest.

### 2.2 Per-configuration task scores

A configuration's score on a task is the mean of its runs on that task
(paper §§3–5). Pairwise comparisons use only tasks both configurations
attempted (paired at the task level).

## 3. The three gates, as computed

### Gate 1 — reliability of the score

Per configuration: point score, task-universe 95% interval (§2), interval
width. Replication census: how many configurations have more than one run;
run-to-run SD where replicates exist. If no configuration is replicated,
run-to-run variance is reported as **not measured** (coverage matrix, §5).

### Gate 2 — robustness of the ranking

Five quantities are defined separately and reported separately (paper
§§2.2, 3.4). No single "verdict" compresses them away; the resolvability
flag below is an additional, explicitly defined rule, not a summary of the
others.

1. **Estimated difference** Δ̂: mean paired per-task difference on shared
   tasks.
2. **Difference interval**: task-level bootstrap percentile interval for Δ̂.
3. **Win shares**: P(A>B), P(tie), P(A<B) as the shares of shared tasks on
   which A's task score is higher / equal / lower. Presented alongside it,
   the **bootstrap share** — the fraction of bootstrap resamples in which
   A's mean exceeds B's — is always labeled as a bootstrap share, never as
   a posterior probability.
4. **δ, the importance threshold**: a *decision-anchored* practical
   importance threshold — the smallest difference that would change the
   decision the comparison feeds (paper §3.2). δ is **not** an equivalence
   margin, and threegates does not perform equivalence (TOST) verdicts; the
   position of the difference interval relative to 0 and to ±δ is presented
   descriptively. Changing this rule is a methods change to the paper
   first, and to this contract second.
5. **Design-resolvability**: with σ_d the SD of the paired per-task
   differences (ddof = 1) over n shared tasks,

   MDE = (z_{1−α/2} + z_{1−β}) · σ_d / √n,  α = 0.05 (two-sided), power 1−β = 0.80.

   A pair is **design-resolvable at δ** iff MDE ≤ δ. This is a statement
   about the design's operating characteristics at the stated α and power,
   not a guarantee about the realized data (paper §2.2). Because σ_d is
   estimated from the observed paired differences, the MDEs are
   design-resolution *diagnostics at the realized variance*, not
   prospective guarantees fixed before data collection (paper §3.4).

**Ordering rule.** The published ordering is by point score, descending.
Exact ties are broken by first appearance in the input — for an input
that follows a published leaderboard, this preserves the published order
within ties. Adjacent pairs, and every summary statistic over pairs
(median MDE, the σ_d quartiles of §6), are taken over this ordering.

Rank robustness: per-configuration bootstrap rank distributions and 95%
rank intervals; for each adjacent pair in the published (point-score)
ordering, the reversal probability — the bootstrap share of resamples in
which the ordering of the pair is inverted.

**[tool rule]** A pair sharing fewer than 10 tasks is `Not Assessable`
(§4): no interval, MDE or resolvability flag is reported for it.

**Multiplicity stance.** threegates performs exploratory pairwise auditing
and descriptive reporting with uncertainty (paper §§2.4, 3.2, 8). It does
not provide family-wise error guarantees; formal inference across all
pairs would additionally require multiplicity control, which widens
intervals and therefore cannot create adjacent separations the unadjusted
intervals lack.

### Gate 3 — validity for the decision

Gate 3 asks whether the headline number discloses what it averages over.
For each caller-declared stratum column (paper §6):

- **Stratum-macro reweighting**: recompute scores weighting each stratum
  equally instead of by task count; report how many configurations change
  rank, the maximum rank shift, and the number of discordant pairs between
  the two orderings.
- **Leave-one-stratum-out (LOSO)**: recompute the stratum-macro score
  with each stratum removed in turn (the macro over the remaining
  strata — the same estimand family, not the size-weighted pooled mean
  over the remaining tasks); report the per-configuration score range
  and how many adjacent pairs reverse under some single exclusion.

No weighting is privileged as correct; sensitivity *is* the finding.
Strata with fewer than 5 tasks mark the affected analysis `Qualified`
**[tool rule]**.

## 4. The three-state status model

Every gate result, every pairwise comparison, and the audit as a whole
carries a machine-readable status (an enum in `audit.json`, not prose):

- **Supported** — data and assumptions meet the analysis's requirements;
  estimates and their uncertainty may be reported.
- **Qualified** — computable in part, under stated limits (e.g., thin
  strata, replication present for only one configuration, an unmeasured
  sensitivity).
- **Not Assessable** — the input cannot support the requested judgment
  (e.g., a pair with too few shared tasks; costs without declared
  semantics).

## 5. Evidence coverage matrix

"Analysis capability" and "evidence coverage" are reported separately.
Every report's Audit summary contains this matrix, each row carrying a
§4 status:

| Evidence dimension | Support condition | If unsupported |
|---|---|---|
| Task-level uncertainty | Task design + inference mode of §2 | Report estimate, interval, assumptions |
| Run-to-run variability | Replicated runs exist | Mark **not measured** — never estimate as zero |
| Representativeness for the target scenario | Declared scope; cannot be established from a results file | State the scope; do not extrapolate automatically (at best `Qualified`) |
| Judge / prompt / protocol sensitivity | Variant or repeated-protocol experiments in the input | Mark **not measured** |

These dimensions are evidence-coverage categories, **not** additive error
components; threegates never merges them into a single "total reliability"
score.

## 6. Planning (scenario analysis)

`threegates plan` and the report's planning block answer: *at the pilot's
observed paired-difference variability, how many tasks would resolving a
difference of δ require, and what would that cost?* Required tasks
n(δ) = ((z_{1−α/2} + z_{1−β}) · σ_d / δ)², reported over the distribution
(quartiles) of adjacent-pair σ_d, with total and incremental cost at the
declared per-task cost where available (paper §7).

This is **planning / scenario analysis under stated assumptions**, not an
optimal-design oracle. Its outputs carry their assumptions with them:
σ_d estimable from the pilot; future tasks comparable to the pilot's;
costs extrapolable at the declared unit price; task dependence not severe
enough to break the calculation. **Assumption gating**: if the input lacks
paired differences (no σ_d) or cost information, the corresponding outputs
are `Not Assessable` rather than numerically fabricated. Every planning
output also carries the paper's §7 warning: additional runs of the same
tasks are not equivalent to additional tasks — re-running cannot cross
the task-sampling floor.

## 7. Reproducibility boundary

Each run emits `manifest.json` recording: input SHA-256, normalized
analysis parameters, threegates / Python / key dependency versions, seed
and resampling settings, this contract's version, row / task /
configuration counts and a missingness summary, which analysis modules ran,
and data source / license / citation where applicable. The manifest stores
hashes and metadata only — never raw results (snapshot export is an
explicit opt-in). The promised reproducibility level is: *same inputs +
same versions + same seed → outputs agreeing within floating-point
tolerance*. Fixed seeds do not guarantee bit-for-bit identity across
dependency or numerical-library versions.


## 8. Claim-licensing layer (paper §2.4, added 2026-12-28)

The licensing layer changes no statistic above; it maps computed
quantities to permitted claims. Levels Observed → Statistical →
Practical → Generalizable → Decision-relevant, each licensed only if
every necessary condition at that level and below holds; failure demotes
mechanically to the strongest licensed level, whose fallback sentence
the report states. Statistical evidence (interval excludes zero) and
practical superiority (LCB95(Δ) > δ) are separate judgments; an
interval excluding zero with LCB95 ≤ δ licenses only a
design-conditional nonzero difference. MDE vs δ is reported separately as a retrospective
design-adequacy diagnostic: never superiority evidence and not a
necessary condition for Practical (the interval decides). Generalizable requires
sensitivity evidence (stratum-macro re-declaration computed by the tool
when strata are declared, else an explicit caller declaration);
Decision-relevant additionally requires caller-declared target
estimand, external validation, and failure-cost statement. Anchor
groups follow the paper §7 rule and are descriptive only. Rank
intervals use a declared tie convention: stable (default; most
favorable to the displayed ordering), midrank, or random.
