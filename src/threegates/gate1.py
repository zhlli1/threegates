"""Gate 1 — reliability of the score (contract §3, Gate 1).

Per configuration: point score and task-universe bootstrap interval.
Plus the replication census: run-to-run variance is reported only where
replicates exist; elsewhere it is *not measured*, never zero.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .data import AuditData
from .stats import DEFAULT_N_BOOT, DEFAULT_SEED, bootstrap_task_means, percentile_interval
from .status import Note, Status

MIN_TASKS_FULL_SUPPORT = 10


@dataclass
class ConfigScore:
    config: str
    n_tasks: int
    n_runs: int
    score: float
    ci_lo: float
    ci_hi: float
    status: Status
    run_sd: float | None = None  # SD of per-run accuracies (replicates only)

    @property
    def ci_width(self) -> float:
        return self.ci_hi - self.ci_lo

    def to_dict(self) -> dict:
        return {
            "config": self.config,
            "n_tasks": self.n_tasks,
            "n_runs": self.n_runs,
            "score": self.score,
            "ci_lo": self.ci_lo,
            "ci_hi": self.ci_hi,
            "ci_width": self.ci_width,
            "run_sd": self.run_sd,
            "status": str(self.status),
        }


@dataclass
class Gate1Result:
    configs: list[ConfigScore]
    n_configs: int
    n_replicated: int
    replicated_configs: list[str]
    median_ci_width: float
    status: Status
    notes: list[Note] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "status": str(self.status),
            "n_configs": self.n_configs,
            "n_replicated": self.n_replicated,
            "replicated_configs": self.replicated_configs,
            "median_ci_width": self.median_ci_width,
            "configs": [c.to_dict() for c in self.configs],
            "notes": [n.to_dict() for n in self.notes],
        }


def audit_gate1(
    data: AuditData,
    *,
    n_boot: int = DEFAULT_N_BOOT,
    seed: int = DEFAULT_SEED,
) -> Gate1Result:
    rng = np.random.default_rng(seed)
    matrix = data.task_score_matrix()
    runs_per = data.runs_per_config()
    per_run = data.per_run_accuracy()

    replicated = [c for c, k in runs_per.items() if k > 1]
    rows: list[ConfigScore] = []
    for cfg in data.configs:
        task_scores = matrix.loc[cfg].dropna().to_numpy(dtype=float)
        boots = bootstrap_task_means(task_scores, n_boot, rng)
        lo, hi = percentile_interval(boots)
        run_sd = None
        if cfg in per_run and len(per_run[cfg]) > 1:
            accs = np.array(list(per_run[cfg].values()), dtype=float)
            run_sd = float(np.std(accs, ddof=1))
        status = (
            Status.SUPPORTED
            if len(task_scores) >= MIN_TASKS_FULL_SUPPORT
            else Status.QUALIFIED
        )
        rows.append(
            ConfigScore(
                config=cfg,
                n_tasks=int(len(task_scores)),
                n_runs=int(runs_per.get(cfg, 1)),
                score=float(task_scores.mean()),
                ci_lo=lo,
                ci_hi=hi,
                status=status,
                run_sd=run_sd,
            )
        )

    notes: list[Note] = []
    if len(replicated) == 0:
        gate_status = Status.QUALIFIED
        notes.append(
            Note(
                "warning",
                "no configuration is replicated: run-to-run variance is "
                "not measured in this input, and every interval is a "
                "task-sampling interval only (a lower bound)",
            )
        )
    elif len(replicated) == 1:
        gate_status = Status.QUALIFIED
        notes.append(
            Note(
                "warning",
                f"exactly one replicated configuration ({replicated[0]}): "
                "run-to-run variance is bounded by that case, not estimated "
                "across configurations; intervals remain task-sampling "
                "lower bounds",
            )
        )
    else:
        gate_status = Status.SUPPORTED
    widths = [r.ci_width for r in rows]
    return Gate1Result(
        configs=rows,
        n_configs=len(rows),
        n_replicated=len(replicated),
        replicated_configs=replicated,
        median_ci_width=float(np.median(widths)) if widths else float("nan"),
        status=gate_status,
        notes=notes,
    )
