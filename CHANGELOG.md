# Changelog

All notable changes to threegates are recorded here. Bootstrap
implementation changes are always noted (they can move intervals at the
third decimal even with a fixed seed).

## [Unreleased]

- Self-contained interactive HTML report (`threegates[report]`,
  `report.to_html()`, CLI `--html`): the same report skeleton as the
  Markdown/JSON formats, one file with inline CSS/JS, embedded Plotly
  rank-interval and gap-vs-MDE charts, and click-to-sort tables — no
  external requests. Pulled forward from v0.2 (the paper proposes a
  reporting standard; the released artifact should demonstrate it at
  full strength). v0.2 now comprises hosted examples and the docs site.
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
