"""Planning — conditional pricing of resolution (contract §6; paper §7).

Retrospective, conditional estimates under the task-resampling estimand
at realized variance and recorded costs: representative design
estimates, not required budgets or per-pair guarantees.

NOT an optimal-design oracle: outputs carry their assumptions, are gated
on them, and refuse deterministic cost conclusions the input cannot
support. Additional runs of the same tasks are not additional tasks.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .data import AuditData
from .stats import required_tasks
from .status import Note, Status

ASSUMPTIONS = [
    "conditional on realized sigma_d structure unchanged as tasks are added (task-resampling estimand)",
    "future tasks are comparable to the pilot's task population",
    "costs extrapolate at the declared unit price (order-of-magnitude only)",
    "task dependence is not severe enough to break the normal-approximation calculation",
]
TASKS_NOT_RUNS = (
    "additional runs of the same tasks are not additional tasks: re-running "
    "reduces only the run-to-run component and cannot cross the "
    "task-sampling floor (paper §7)"
)


@dataclass
class PlanningResult:
    delta: float
    sigma_d_quartiles: tuple[float, float, float] | None
    tasks_required: dict[str, float] | None  # by quartile label
    total_cost: float | None
    incremental_cost: float | None
    cost_status: Status
    status: Status
    assumptions: list[str] = field(default_factory=lambda: list(ASSUMPTIONS))
    notes: list[Note] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "status": str(self.status),
            "delta": self.delta,
            "sigma_d_quartiles": (
                list(self.sigma_d_quartiles) if self.sigma_d_quartiles else None
            ),
            "tasks_required": self.tasks_required,
            "total_cost": self.total_cost,
            "incremental_cost": self.incremental_cost,
            "cost_status": str(self.cost_status),
            "assumptions": self.assumptions,
            "tasks_not_runs": TASKS_NOT_RUNS,
            "notes": [n.to_dict() for n in self.notes],
        }


def adjacent_sigma_ds(data: AuditData) -> np.ndarray:
    """Paired-difference SDs (ddof=1) for adjacent pairs in the point ordering."""
    matrix = data.task_score_matrix()
    scores = matrix.mean(axis=1, skipna=True)
    appearance = data.order_index
    ordering = sorted(data.configs, key=lambda c: (-scores[c], appearance[c]))
    vals = matrix.to_numpy(dtype=float)
    col = {c: i for i, c in enumerate(data.configs)}
    out = []
    for k in range(len(ordering) - 1):
        a = vals[col[ordering[k]]]
        b = vals[col[ordering[k + 1]]]
        shared = ~np.isnan(a) & ~np.isnan(b)
        if shared.sum() > 1:
            d = a[shared] - b[shared]
            out.append(float(np.std(d, ddof=1)))
    return np.array(out)


def plan(
    data: AuditData,
    *,
    delta: float = 0.05,
    cost_semantics: str | None = None,
) -> PlanningResult:
    """Price resolution of ``delta`` from a pilot dataset."""
    notes: list[Note] = []
    sigmas = adjacent_sigma_ds(data)
    if len(sigmas) == 0:
        return PlanningResult(
            delta=delta, sigma_d_quartiles=None, tasks_required=None,
            total_cost=None, incremental_cost=None,
            cost_status=Status.NOT_ASSESSABLE, status=Status.NOT_ASSESSABLE,
            notes=[Note("error", "no adjacent pair has enough shared tasks "
                                 "to estimate sigma_d; planning is not possible")],
        )
    q1, q2, q3 = (float(x) for x in np.percentile(sigmas, [25, 50, 75]))
    tasks = {
        "q1": required_tasks(q1, delta),
        "median": required_tasks(q2, delta),
        "q3": required_tasks(q3, delta),
    }

    semantics = cost_semantics or data.cost_semantics
    unit_cost = data.median_cost_per_task()
    total = incremental = None
    if unit_cost is None or semantics is None:
        cost_status = Status.NOT_ASSESSABLE
        notes.append(Note(
            "warning",
            "cost not estimable from this input (missing cost column or "
            "undeclared cost semantics); task counts only — no cost figure "
            "is fabricated (contract §6 assumption gating)",
        ))
        status = Status.QUALIFIED
    else:
        n_req = tasks["median"]
        total = float(n_req * data.n_configs * unit_cost)
        current_tasks = float(np.median([
            data.frame.groupby("config")["task"].nunique()[c] for c in data.configs
        ]))
        current_cost = float(current_tasks * data.n_configs * unit_cost)
        incremental = total - current_cost
        cost_status = Status.SUPPORTED
        status = Status.SUPPORTED
    notes.append(Note("info", TASKS_NOT_RUNS))
    return PlanningResult(
        delta=delta,
        sigma_d_quartiles=(q1, q2, q3),
        tasks_required=tasks,
        total_cost=total,
        incremental_cost=incremental,
        cost_status=cost_status,
        status=status,
        notes=notes,
    )
