"""The audit report: coverage matrix, manifest, JSON / Markdown / figures.

Report skeleton (all formats): Audit summary (headline verdict + evidence
coverage matrix) / Gate 1 / Gate 2 / Gate 3 / Planning / Methods &
assumptions.
"""
from __future__ import annotations

import json
import platform
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import CONTRACT_VERSION, __version__
from .data import AuditData
from .gate1 import Gate1Result
from .gate2 import Gate2Result
from .gate3 import Gate3Result
from .planning import PlanningResult
from .status import Status, worst

REPRODUCIBILITY_LEVEL = (
    "same inputs + same versions + same seed -> outputs agreeing within "
    "floating-point tolerance; bit-for-bit identity across environments "
    "is not promised (contract §7)"
)


def _md_cell(text: str) -> str:
    """Escape a value for a Markdown table cell (config names may
    legitimately contain '|', e.g. 'Agent | model | args')."""
    return str(text).replace("|", "\\|")


def _clean(obj):
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v) for v in obj]
    if isinstance(obj, (np.floating,)):
        v = float(obj)
        return None if np.isnan(v) else v
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, float) and np.isnan(obj):
        return None
    if isinstance(obj, Status):
        return str(obj)
    return obj


@dataclass
class CoverageRow:
    dimension: str
    status: Status
    handling: str

    def to_dict(self) -> dict:
        return {
            "dimension": self.dimension,
            "status": str(self.status),
            "handling": self.handling,
        }


def coverage_matrix(data: AuditData, gate1: Gate1Result) -> list[CoverageRow]:
    """Evidence coverage, kept separate from analysis capability (§5)."""
    if gate1.n_replicated == 0:
        run_row = CoverageRow(
            "Run-to-run variability", Status.NOT_ASSESSABLE,
            "not measured — no replicated configuration in the input; "
            "never estimated as zero",
        )
    elif gate1.n_replicated == 1:
        run_row = CoverageRow(
            "Run-to-run variability", Status.QUALIFIED,
            "bounded by a single replicated configuration, not estimated "
            "across configurations",
        )
    else:
        run_row = CoverageRow(
            "Run-to-run variability", Status.SUPPORTED,
            f"estimated from {gate1.n_replicated} replicated configurations",
        )
    return [
        CoverageRow(
            "Task-level uncertainty", Status.SUPPORTED,
            "bootstrap intervals over the task universe; the released task "
            "set itself is a census (exact). Intervals are lower bounds "
            "under the stated task-population assumption",
        ),
        run_row,
        CoverageRow(
            "Representativeness for the target scenario", Status.QUALIFIED,
            "declared scope only; cannot be established from a results "
            "file and is not extrapolated automatically",
        ),
        CoverageRow(
            "Judge / prompt / protocol sensitivity", Status.NOT_ASSESSABLE,
            "not measured — a single-protocol results file contains no "
            "variant experiments",
        ),
    ]


@dataclass
class AuditReport:
    data: AuditData
    gate1: Gate1Result
    gate2: Gate2Result
    gate3: Gate3Result
    planning: PlanningResult | None
    coverage: list[CoverageRow]
    params: dict
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    # -- aggregate views ---------------------------------------------------
    @property
    def status(self) -> Status:
        return worst(self.gate1.status, self.gate2.status, self.gate3.status)

    @property
    def headline(self) -> str:
        g2 = self.gate2
        return (
            f"{g2.n_adjacent_resolvable} of {g2.n_adjacent} adjacent-rank "
            f"pairs are design-resolvable at delta = {g2.delta} "
            f"(retrospective design-adequacy diagnostic; MDE vs delta does "
            f"not decide practical licensing -- the interval does)"
        )

    def manifest(self) -> dict:
        return {
            "tool": "threegates",
            "tool_version": __version__,
            "contract_version": CONTRACT_VERSION,
            "created_at": self.created_at,
            "input_sha256": self.data.input_sha256,
            "input_source": self.data.source_path,
            "python_version": platform.python_version(),
            "platform": sys.platform,
            "dependencies": {
                "numpy": np.__version__,
                "pandas": pd.__version__,
            },
            "parameters": self.params,
            "data_summary": self.data.missingness_summary(),
            "modules": {
                "gate1": True,
                "gate2": True,
                "gate3": bool(self.data.strata),
                "planning": self.planning is not None,
            },
            "data_license": None,
            "reproducibility_level": REPRODUCIBILITY_LEVEL,
        }

    # -- serialization ------------------------------------------------------
    def to_dict(self) -> dict:
        return _clean({
            "headline": self.headline,
            "status": str(self.status),
            "coverage": [c.to_dict() for c in self.coverage],
            "gate1": self.gate1.to_dict(),
            "gate2": self.gate2.to_dict(),
            "gate3": self.gate3.to_dict(),
            "planning": self.planning.to_dict() if self.planning else None,
            "manifest": self.manifest(),
        })

    def to_json(self, path: str | Path | None = None) -> str:
        text = json.dumps(self.to_dict(), indent=2, ensure_ascii=False)
        if path is not None:
            Path(path).write_text(text, encoding="utf-8")
        return text

    def pairs_frame(self) -> pd.DataFrame:
        return self.gate2.pairs_frame()

    def to_html(self, path: str | Path | None = None) -> str:
        """Self-contained interactive HTML report (needs the report extra)."""
        from .html_report import render_html

        text = render_html(self)
        if path is not None:
            Path(path).write_text(text, encoding="utf-8")
        return text

    # -- markdown -------------------------------------------------------------
    def to_markdown(self, path: str | Path | None = None) -> str:
        g1, g2, g3 = self.gate1, self.gate2, self.gate3
        lines: list[str] = []
        lines.append("# threegates audit report")
        lines.append("")
        lines.append(f"**Headline: {self.headline}.**")
        lines.append("")
        lines.append(f"Audit status: **{self.status}** · "
                     f"tool {__version__} · contract {CONTRACT_VERSION} · "
                     f"{self.created_at}")
        lines.append("")
        lines.append("## Audit summary — evidence coverage")
        lines.append("")
        lines.append("| Evidence dimension | Status | How this report handles it |")
        lines.append("|---|---|---|")
        for row in self.coverage:
            lines.append(f"| {row.dimension} | {row.status} | {row.handling} |")
        lines.append("")
        lines.append("Coverage dimensions are evidence categories, not additive "
                     "error components; they are never merged into a single "
                     "reliability score.")
        lines.append("")
        lines.append("## Gate 1 — Reliability of the score")
        lines.append("")
        lines.append(f"Replication census: {g1.n_replicated} of {g1.n_configs} "
                     f"configurations replicated. Median 95% interval width: "
                     f"{g1.median_ci_width:.3f}. Gate status: **{g1.status}**.")
        lines.append("")
        lines.append("| Config | Score | 95% interval | Width | Runs | Status |")
        lines.append("|---|---|---|---|---|---|")
        for c in g1.configs:
            lines.append(
                f"| {_md_cell(c.config)} | {c.score:.3f} | [{c.ci_lo:.3f}, {c.ci_hi:.3f}] "
                f"| {c.ci_width:.3f} | {c.n_runs} | {c.status} |"
            )
        lines.append("")
        lines.append("## Gate 2 — Robustness of the ranking")
        lines.append("")
        lines.append(
            f"At δ = {g2.delta}: {g2.n_adjacent_resolvable} of {g2.n_adjacent} "
            f"adjacent pairs design-resolvable ({g2.n_pairs_resolvable} of "
            f"{len(g2.pairs)} pairs overall). Median MDE {g2.median_mde:.3f}; "
            f"median bootstrap rank interval spans {g2.median_rank_width:.0f} "
            f"positions; median adjacent reversal probability "
            f"{g2.median_reversal_probability:.2f}. Gate status: **{g2.status}**."
        )
        lines.append("")
        lines.append("| Adjacent pair | Diff | 95% interval | Statistical | Practical | Licensed level | σ_d | Retrospective MDE | Resolvable | Reversal p |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|")
        for p in g2.adjacent_pairs():
            pair_name = f"{_md_cell(p.a)} vs {_md_cell(p.b)}"
            if p.mean_diff is None:
                lines.append(f"| {pair_name} | — | — | — | — | — | — | — | {p.status} |")
            else:
                lines.append(
                    f"| {pair_name} | {p.mean_diff:+.3f} | "
                    f"[{p.ci_lo:+.3f}, {p.ci_hi:+.3f}] | "
                    f"{'yes' if p.statistical_evidence else 'no'} | "
                    f"{'yes' if p.practical_superiority else 'no'} | "
                    f"{p.licensed_level} | "
                    f"{p.sigma_d:.3f} | {p.mde:.3f} | "
                    f"{'yes' if p.resolvable else 'no'} | "
                    f"{p.reversal_probability:.2f} |"
                )
        lines.append("")
        if g2.groups:
            lines.append("Descriptive anchor groups (paper §7; not equivalence "
                         "classes, not simultaneous confidence sets; a boundary "
                         "does not establish that every cross-group pair differs): "
                         + "; ".join(f"group {i}: {', '.join(g)}"
                                     for i, g in enumerate(g2.groups, 1)) + ".")
            lines.append("")
        adj_fb = [p for p in g2.adjacent_pairs() if p.fallback]
        if adj_fb:
            lines.append("Licensed fallback (first adjacent pair; all pairs in "
                         "pairs.csv/audit.json): " + adj_fb[0].fallback)
            lines.append("")
        lines.append("Statistical evidence (interval excludes zero) and practical "
                     "superiority (LCB95 > δ) are judged separately; an interval "
                     "excluding zero with LCB95 ≤ δ — entirely below δ or crossing "
                     "it — licenses only a design-conditional nonzero difference. "
                     "Win shares are shares of shared tasks; the bootstrap "
                     "share (in audit.json) is the fraction of resamples in "
                     "which the first configuration's mean exceeds the "
                     "second's — a bootstrap share, not a posterior "
                     "probability. Design-resolvability is a property of "
                     "the design at α = 0.05 and 80% power (retrospective "
                     "design-resolvability diagnostic at realized variance, "
                     "not prospective power analysis), not a guarantee "
                     "about the realized data.")
        lines.append("")
        lines.append("## Gate 3 — Validity for the decision")
        lines.append("")
        if not g3.strata:
            lines.append(f"Gate status: **{g3.status}** — no stratum columns "
                         "were declared, so what the headline averages over "
                         "cannot be audited from this input.")
        for s in g3.strata:
            lines.append(
                f"**{s.column}** (status {s.status}): re-declaring the estimand "
                f"as the stratum-macro average reorders {s.n_reordered} "
                f"configurations (max shift {s.max_shift}; "
                f"{s.n_discordant_pairs} discordant pairs). Leave-one-stratum-out "
                f"moves the median configuration's score across a range of "
                f"{s.loso_median_score_range:.3f} and reverses "
                f"{s.loso_adjacent_reversals} adjacent pairs under some single "
                "exclusion. No weighting is privileged as correct; the "
                "sensitivity is the finding."
            )
            lines.append("")
        if self.planning is not None:
            pl = self.planning
            lines.append("## Planning — conditional pricing of resolution (scenario analysis)")
            lines.append("")
            if pl.tasks_required:
                lines.append(
                    f"Resolving δ = {pl.delta} at 80% power requires ≈"
                    f"{pl.tasks_required['median']:,.0f} tasks at the median "
                    f"adjacent-pair σ_d ({pl.sigma_d_quartiles[1]:.3f}; IQR "
                    f"{pl.sigma_d_quartiles[0]:.3f}–{pl.sigma_d_quartiles[2]:.3f})."
                )
            if pl.total_cost is not None:
                lines.append(
                    f"At the declared unit cost: ≈${pl.total_cost:,.0f} total "
                    f"(≈${pl.incremental_cost:,.0f} incremental beyond the "
                    "current design). Conditional, retrospective estimate "
                    "under the task-resampling estimand at realized variance "
                    "and recorded costs — a representative design estimate, "
                    "not a required budget or per-pair guarantee."
                )
            else:
                lines.append("Costs are **Not Assessable** from this input "
                             "(see planning notes in audit.json); task counts "
                             "only, no figure fabricated.")
            lines.append("")
            lines.append("Assumptions: " + "; ".join(pl.assumptions) + ".")
            lines.append("")
        lines.append("## Methods & assumptions")
        lines.append("")
        lines.append(
            "Task-level cluster bootstrap (tasks resampled, all runs of a "
            "task carried together), percentile intervals, seed and resample "
            "count recorded in manifest.json. Intervals concern the task "
            "universe; the released task set itself is a census. Full "
            "statement: docs/statistical-contract.md and "
            "docs/assumptions.md. This report's manifest (audit.json) "
            "records input hash, versions, parameters and data summary — "
            "hashes and metadata only, no raw results."
        )
        lines.append("")
        text = "\n".join(lines)
        if path is not None:
            Path(path).write_text(text, encoding="utf-8")
        return text

    # -- figures -----------------------------------------------------------
    def _matplotlib_figures(self):
        """The report's static figures, shared by save_figures (PNG files)
        and the HTML report (base64-embedded PNGs): one visual language
        for the paper, the files, and the web page."""
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        figures = []
        ranks = self.gate2.ranks

        # Fig 1: rank intervals. Drawn as segments, not error bars: a
        # bootstrap percentile interval need not contain the point rank
        # (it can sit entirely on one side under heavy ties), which
        # errorbar() rejects as a negative extent.
        fig, ax = plt.subplots(figsize=(7, max(3.0, 0.22 * len(ranks))))
        ys = np.arange(len(ranks))[::-1]
        ax.hlines(
            ys, [r.rank_lo for r in ranks], [r.rank_hi for r in ranks],
            colors="#2456a6", lw=1.2,
        )
        ax.plot([r.point_rank for r in ranks], ys, "o", ms=3.5, color="#c0392b")
        ax.set_yticks(ys)
        ax.set_yticklabels([r.config for r in ranks], fontsize=6)
        ax.set_xlabel("Bootstrap rank (95% interval)")
        ax.set_title("Figure 1. Rank intervals")
        fig.tight_layout()
        figures.append(("fig1_rank_intervals", "Figure 1. Rank intervals", fig))

        # Fig 2: adjacent gaps vs MDE.
        adj = [p for p in self.gate2.adjacent_pairs() if p.mean_diff is not None]
        if adj:
            fig, ax = plt.subplots(figsize=(8, 3.5))
            x = np.arange(len(adj))
            ax.bar(x, [abs(p.mean_diff) for p in adj], label="|displayed gap|")
            ax.plot(x, [p.mde for p in adj], "r.-", label="MDE")
            ax.axhline(self.gate2.delta, ls="--", c="grey", label="δ")
            ax.set_xlabel("Adjacent pair (in published order)")
            ax.set_ylabel("Difference")
            ax.legend()
            ax.set_title("Figure 2. Displayed gaps vs minimum detectable effects")
            fig.tight_layout()
            figures.append(("fig2_gap_vs_mde", "Figure 2. Displayed gaps vs minimum detectable effects", fig))
        return figures

    def save_figures(self, outdir: str | Path) -> list[Path]:
        import matplotlib.pyplot as plt

        out = Path(outdir)
        out.mkdir(parents=True, exist_ok=True)
        written: list[Path] = []
        for stem, _title, fig in self._matplotlib_figures():
            p = out / f"{stem}.png"
            fig.savefig(p, dpi=150)
            plt.close(fig)
            written.append(p)
        return written
