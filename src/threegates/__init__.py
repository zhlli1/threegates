"""threegates — Statistical auditing for AI agent evaluation.

Quantify uncertainty, test ranking robustness, and assess whether
benchmark results support the decisions they are used to justify.

Public API: ``load_results`` (load + validate), ``audit`` (the three
gates + planning), ``plan`` (scenario analysis from a pilot dataset).
"""
from __future__ import annotations

__version__ = "0.1.0.dev0"
CONTRACT_VERSION = "1.0"

from .data import AuditData
from .gate1 import audit_gate1
from .gate2 import audit_gate2
from .gate3 import audit_gate3
from .io import load_results
from .planning import PlanningResult, plan
from .report import AuditReport, coverage_matrix
from .stats import DEFAULT_N_BOOT, DEFAULT_SEED

__all__ = [
    "AuditData",
    "AuditReport",
    "PlanningResult",
    "audit",
    "load_results",
    "plan",
    "__version__",
    "CONTRACT_VERSION",
]


def audit(
    data: AuditData,
    *,
    delta: float = 0.05,
    strata: list[str] | None = None,
    n_boot: int = DEFAULT_N_BOOT,
    seed: int = DEFAULT_SEED,
    with_planning: bool = True,
    cost_semantics: str | None = None,
) -> AuditReport:
    """Run the full Three Gates audit on validated data.

    ``delta`` is the decision-anchored importance threshold (contract
    §3, Gate 2): the smallest difference that would change the decision
    the comparison feeds.
    """
    g1 = audit_gate1(data, n_boot=n_boot, seed=seed)
    g2 = audit_gate2(data, delta=delta, n_boot=n_boot, seed=seed)
    g3 = audit_gate3(data, strata=strata)
    planning = (
        plan(data, delta=delta, cost_semantics=cost_semantics)
        if with_planning
        else None
    )
    params = {
        "delta": delta,
        "n_boot": n_boot,
        "seed": seed,
        "strata": strata if strata is not None else data.strata,
        "cost_semantics": cost_semantics or data.cost_semantics,
    }
    return AuditReport(
        data=data,
        gate1=g1,
        gate2=g2,
        gate3=g3,
        planning=planning,
        coverage=coverage_matrix(data, g1),
        params=params,
    )
