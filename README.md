# threegates — Statistical auditing for AI agent evaluation

Quantify uncertainty, test ranking robustness, and assess whether benchmark
results support the decisions they are used to justify.

Given the per-task results behind any leaderboard or internal evaluation,
threegates produces a claim-by-claim audit in the sense of the Three Gates
reporting standard (Li, *Three Gates, Applied*): per-configuration score
intervals (Gate 1 — reliability), per-pair difference intervals, win shares,
minimum detectable effects and design-resolvability verdicts against a
decision threshold δ (Gate 2 — robustness), and rank sensitivity when the
estimand is re-declared over task strata (Gate 3 — validity), together with a
planning module that prices what adequate resolution would cost.

The tool obeys its own standard: every result carries a machine-readable
status (`Supported` / `Qualified` / `Not Assessable`), every report includes
an evidence-coverage matrix stating which uncertainty components the input
data can and cannot measure, and quantities the data cannot support are
reported as *not measured* rather than as zero.

## Quick start

```bash
pip install threegates
threegates audit results.csv --delta 0.05 --strata answer_type --out report/
pip install "threegates[report]"   # adds the self-contained HTML report
threegates audit results.csv --delta 0.05 --strata answer_type --html --out report/
```

```python
import threegates as tg

data = tg.load_results("results.csv")          # load + validate + normalize
report = tg.audit(data, delta=0.05, strata=["answer_type"])
report.to_markdown("report.md")
report.to_json("audit.json")
print(report.manifest()["input_sha256"])
```

Input is a long-table CSV: one row per configuration × task (× run), with
required columns `config`, `task`, `score` and optional `run`, stratum
columns, and `cost`. See `docs/statistical-contract.md` for the exact
statistical contract — estimands, resampling units, the meaning of δ, the
three-state status model, and the limits of what validation can detect.

## Bundled example

`examples/corebench_hard_results.csv` contains the released per-task results
of the Holistic Agent Leaderboard's CORE-Bench Hard corpus (66 runs, 65
configurations, 45 tasks), as audited in the paper:

```bash
threegates audit examples/corebench_hard_results.csv --delta 0.05 --strata answer_type --out core-audit/
```

Headline result: 0 of 64 adjacent-rank pairs are design-resolvable at
δ = 0.05.

A second bundled case, `examples/gaia_results.csv` (GAIA: 37 runs, 36
configurations, 165 tasks, difficulty-tercile stratum), reproduces the
paper's GAIA audit the same way — headline: 0 of 35 adjacent pairs
design-resolvable at δ = 0.05.

## Roadmap

- **v0.1 (research release)** — CSV core: load/validate/audit, Gates 1–3,
  planning, Markdown/JSON reports, manifest, end-to-end cases for both
  of the paper's corpora, and the self-contained HTML report (the
  `report` extra; static figures — the charts summarize values the
  tables state exactly, so the portable file carries no
  JavaScript-dependent content). The HTML renderer was pulled forward
  from v0.2: the paper proposes a *reporting* standard, so the artifact
  reviewers open should demonstrate the standard at full strength.
- **v0.2 (shareable release)** — hosted example reports (GitHub Pages)
  and a documentation site, built on the public v0.1 release and its
  first round of reader feedback.
- **v0.3 (ecosystem release)** — Inspect AI / lm-evaluation-harness adapters,
  two-version comparison reports, GitHub Action.

The HAL trace adapter (downloading and decrypting the raw leaderboard
archives) is intentionally a separate, non-blocking module; the core engine
works on long-table CSVs from any source.

## Citation

If you use threegates in research, please cite the paper and the software
version you used (each report's `manifest.json` records it):

> Li, Z. *Three Gates, Applied: An Empirical Audit of a Public Agent
> Leaderboard.* 2027. Software: threegates, https://github.com/OWNER/threegates

## License

MIT
