"""threegates — an evidence-to-claim framework for trustworthy AI agent evaluation.

Determine which evaluation claims the evidence licenses, what limitations
remain, and what to report when evidence is insufficient (claim licensing,
paper §2.4) — not a new uncertainty-quantification method.

Public API: ``load_results`` (load + validate), ``audit`` (the three
gates + planning), ``plan`` (scenario analysis from a pilot dataset).
"""
from __future__ import annotations

__version__ = "0.1.0"
CONTRACT_VERSION = "1.0"

from .data import AuditData
from .gate1 import audit_gate1
from .gate2 import audit_gate2
from .gate3 import audit_gate3
from .io import load_results
from .licensing import LEVELS, LicensedClaim, license_pair
from .planning import PlanningResult, plan
from .report import AuditReport, coverage_matrix
from .stats import DEFAULT_N_BOOT, DEFAULT_SEED

__all__ = [
    "AuditData",
    "AuditReport",
    "PlanningResult",
    "audit",
    "license_pair",
    "LicensedClaim",
    "LEVELS",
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
    tie_handling: str = "stable",
    sensitivity_robust: bool | None = None,
    target_estimand: str | None = None,
    external_validation: bool | None = None,
    failure_costs: bool | None = None,
) -> AuditReport:
    """Run the full Three Gates audit on validated data.

    ``delta`` is the decision-anchored importance threshold (contract
    §3, Gate 2): the smallest difference that would change the decision
    the comparison feeds. ``tie_handling`` is "stable" (default; most
    favorable to the displayed ordering), "midrank", or "random".
    Claim licensing (paper §2.4): Generalizable requires sensitivity
    evidence — computed here from stratum-macro re-declaration when
    strata are declared, else the caller's ``sensitivity_robust``
    declaration; Decision-relevant additionally requires
    ``target_estimand``, ``external_validation`` and ``failure_costs``.
    Absent inputs stop the claim and name what is missing.
    """
    g1 = audit_gate1(data, n_boot=n_boot, seed=seed)
    g2 = audit_gate2(data, delta=delta, n_boot=n_boot, seed=seed,
                     tie_handling=tie_handling)
    g3 = audit_gate3(data, strata=strata)
    # Re-license with sensitivity + validity inputs.
    macro_sign = _macro_signs(data, strata)
    for pair in g2.pairs:
        robust = sensitivity_robust
        key = frozenset((pair.a, pair.b))
        if key in macro_sign:
            robust = macro_sign[key] and sensitivity_robust is not False
        lic = license_pair(
            pair, delta=delta, sensitivity_robust=robust,
            target_estimand=target_estimand,
            external_validation=external_validation,
            failure_costs=failure_costs)
        pair.statistical_evidence = lic.statistical_evidence
        pair.practical_superiority = lic.practical_superiority
        pair.design_adequacy = lic.design_adequacy
        pair.licensed_level = lic.level
        pair.winner = lic.winner
        pair.fallback = lic.fallback
        pair.missing_for_next_level = lic.missing_for_next_level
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
        "tie_handling": tie_handling,
        "sensitivity_robust": sensitivity_robust,
        "target_estimand": target_estimand,
        "external_validation": external_validation,
        "failure_costs": failure_costs,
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


def _macro_signs(data, strata):
    """Per pair: does stratum-macro re-declaration preserve the pooled
    ordering sign for every declared stratum column? {} if no strata."""
    columns = strata if strata is not None else data.strata
    if not columns:
        return {}
    import numpy as np

    matrix = data.task_score_matrix()
    pooled = matrix.mean(axis=1, skipna=True)
    robust = {}
    for col in columns:
        mapping = data.frame.groupby("task")[col].first().to_dict()
        values = sorted(set(mapping.values()))
        macro = {}
        for cfg in data.configs:
            per = []
            for v in values:
                cols = [t for t in data.tasks if mapping.get(t) == v]
                vals = matrix.loc[cfg, cols].dropna()
                if len(vals):
                    per.append(float(vals.mean()))
            macro[cfg] = float(np.mean(per)) if per else float("nan")
        for i, a in enumerate(data.configs):
            for b in data.configs[i + 1:]:
                key = frozenset((a, b))
                pooled_sign = np.sign(pooled[a] - pooled[b])
                macro_sign = np.sign(macro[a] - macro[b])
                ok = bool(pooled_sign == 0 or macro_sign == pooled_sign)
                robust[key] = robust.get(key, True) and ok
    return robust
