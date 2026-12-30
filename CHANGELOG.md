# Changelog

All notable changes to threegates are recorded here. Bootstrap
implementation changes are always noted (they can move intervals at the
third decimal even with a fixed seed).

## [0.1.0] — 2026-12-28

- Aligned with the revised paper (evidence-to-claim positioning):
  claim-licensing five-level output per pair (Observed / Statistical /
  Practical / Generalizable / Decision-relevant) with mechanical
  demotion and fallback sentences; statistical evidence judged
  separately from practical superiority (LCB95 > δ; crossing-δ demotes
  to design-conditional nonzero difference); descriptive anchor groups
  (paper §7 rule; CORE 6 groups, GAIA 7); tie-handling options
  (stable default — most favorable to the displayed ordering — /
  midrank / random), changing the bootstrap rank convention from the
  previous silent midrank to the paper's stable-sort ordinal default;
  retrospective design-resolvability and conditional-pricing wording
  throughout. Core statistical definitions unchanged (contract v1.0).
- CITATION.cff added; version 0.1.0.

## [Unreleased]

- Self-contained HTML report (`threegates[report]`,
  `report.to_html()`, CLI `--html`): the same report skeleton as the
  Markdown/JSON formats, one file with inline CSS, the report's static
  matplotlib figures embedded as PNG data URIs, and click-to-sort
  tables — no external requests, no JavaScript-dependent content.
  Pulled forward from v0.2 (the paper proposes a reporting standard;
  the released artifact should demonstrate it at full strength).
  v0.2 now comprises hosted examples and the docs site.
  Static rather than interactive (Plotly) figures, by decision: the
  charts summarize values the tables state exactly, so dynamics would
  add convenience but no information, at ~10x the file size (a full
  report is ~0.7 MB static vs ~4.9 MB with inlined plotly.js) and with
  silent failure wherever JavaScript does not run (email clients, PDF
  conversion, archives). Plotly rendering is reserved for the hosted
  v0.2 pages. The `report` extra is jinja2 only.
- Rank-interval figures are drawn as segments rather than error bars
  (a bootstrap percentile interval can exclude the point rank under
  heavy ties, which error-bar extents cannot represent).
- Second bundled case: GAIA (`examples/gaia_results.csv`,
  difficulty-tercile strata), reproducing the paper's GAIA audit
  (0/35 adjacent pairs resolvable at δ = 0.05; Gate 3 tercile: 7
  reordered, 25 LOSO reversals). Pulled forward from v0.2 — a second
  corpus validates the engine, not the presentation.
- Gate 3 LOSO definition aligned exactly to the paper: the
  leave-one-out score is the stratum-macro over the remaining strata,
  not the size-weighted pooled mean over the remaining tasks (the two
  coincide for two-stratum analyses; contract §3 updated). CORE
  numbers unchanged.
- The paper's Table 2 was corrected on the strength of this package's
  CORE case (quartile-method standardization; stale median run cost);
  see `tests/test_paper_numbers.py`.

## [0.1.0.dev0] — 2026-10-22

- Initial build of the v0.1 research release per the statistical
  contract v1.0 (`docs/statistical-contract.md`): load/validate, Gates
  1–3, planning with assumption gating, Markdown/JSON reports,
  manifest.json, two core figures.
- Bootstrap: task-level cluster bootstrap, percentile intervals,
  B = 10,000, `numpy.random.default_rng(seed)`, default seed 20261020.
- Bundled case `examples/corebench_hard_results.csv` (CORE-Bench Hard,
  HAL release): reproduces the paper's headline numbers exactly
  (0/64 adjacent pairs resolvable at δ = 0.05; Gate 3: 58 reordered,
  max shift 17, 170 discordant pairs, 37 LOSO reversals).

## [Unreleased] — 2026-12-29 final-revision alignment

- Practical licensing is decided by the interval alone
  (LCB95 > δ); MDE vs δ is reported separately as
  `design_adequacy` / `design_adequacy_mde_le_delta`, a retrospective
  design-adequacy diagnostic, not a licensing condition. Generalizable
  wording scoped to the pre-specified, defensible design variations
  examined (covered strata/estimands only).
