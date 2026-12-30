# threegates — An evidence-to-claim framework for trustworthy AI agent evaluation

Determine which evaluation claims the evidence licenses, what limitations
remain, and what to report when evidence is insufficient. Not a new
uncertainty-quantification method: a claim-licensing decision procedure
(paper §2.4) over established statistical machinery.

Given the per-task results behind any leaderboard or internal evaluation,
threegates produces a claim-by-claim audit in the sense of the Three Gates
reporting standard (Li, *Three Gates, Applied*): per-configuration score
intervals (Gate 1 — reliability), per-pair difference intervals, win shares,
retrospective minimum detectable effects and design-resolvability verdicts
against a decision threshold δ (Gate 2 — robustness; MDE ≤ δ is a design
condition, never superiority evidence), statistical evidence judged
separately from practical superiority (LCB95 > δ), a licensed claim level
per pair (Observed → Statistical → Practical → Generalizable →
Decision-relevant) with its fallback sentence, descriptive anchor groups,
rank sensitivity when the estimand is re-declared over task strata
(Gate 3 — validity), and conditional pricing of resolution (retrospective
estimates under the task-resampling estimand at realized variance and
recorded costs — not required budgets).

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
# tie_handling="stable" (default, most favorable to the displayed ordering)
# | "midrank" | "random"; Decision-relevant additionally needs
# target_estimand=..., external_validation=True, failure_costs=True —
# absent inputs stop the claim and name what is missing.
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
δ = 0.05; every adjacent claim licenses at Observed level with an
inconclusive fallback; descriptive anchor groups: 6.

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

> Li, Z. *Three Gates, Applied: An Evidence-to-Claim Audit of a Public Agent
> Leaderboard.* 2027. Software: threegates, https://github.com/zhlli1/threegates

## License

MIT
