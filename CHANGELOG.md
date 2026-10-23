# Changelog

All notable changes to threegates are recorded here. Bootstrap
implementation changes are always noted (they can move intervals at the
third decimal even with a fixed seed).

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
