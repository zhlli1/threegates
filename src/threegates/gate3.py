"""Gate 3 — validity for the decision (contract §3, Gate 3).

Whether the headline number discloses what it averages over: stratum-macro
reweighting and leave-one-stratum-out sensitivity. No weighting is
privileged as correct; sensitivity is the finding.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .data import AuditData
from .io import THIN_STRATUM_TASKS
from .status import Note, Status


@dataclass
class StratumResult:
    column: str
    n_reordered: int
    max_shift: int
    n_discordant_pairs: int
    loso_median_score_range: float
    loso_adjacent_reversals: int
    status: Status
    notes: list[Note] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "column": self.column,
            "status": str(self.status),
            "n_reordered": self.n_reordered,
            "max_shift": self.max_shift,
            "n_discordant_pairs": self.n_discordant_pairs,
            "loso_median_score_range": self.loso_median_score_range,
            "loso_adjacent_reversals": self.loso_adjacent_reversals,
            "notes": [n.to_dict() for n in self.notes],
        }


@dataclass
class Gate3Result:
    strata: list[StratumResult]
    status: Status
    notes: list[Note] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "status": str(self.status),
            "strata": [s.to_dict() for s in self.strata],
            "notes": [n.to_dict() for n in self.notes],
        }


def _rank_map(scores: pd.Series, appearance: dict[str, int]) -> dict[str, int]:
    # Same ordering rule as Gate 2: score descending, ties by first
    # appearance in the input.
    ordered = sorted(scores.index, key=lambda c: (-scores[c], appearance[c]))
    return {c: i + 1 for i, c in enumerate(ordered)}


def _discordant(r1: dict[str, int], r2: dict[str, int], configs: list[str]) -> int:
    n = 0
    for i, a in enumerate(configs):
        for b in configs[i + 1 :]:
            if (r1[a] - r1[b]) * (r2[a] - r2[b]) < 0:
                n += 1
    return n


def audit_gate3(data: AuditData, *, strata: list[str] | None = None) -> Gate3Result:
    columns = strata if strata is not None else data.strata
    matrix = data.task_score_matrix()
    pooled = matrix.mean(axis=1, skipna=True)
    appearance = data.order_index
    pooled_ranks = _rank_map(pooled, appearance)
    configs = data.configs

    # Task -> stratum value, per column.
    task_stratum = {
        col: data.frame.groupby("task")[col].first().to_dict() for col in columns
    }

    results: list[StratumResult] = []
    gate_notes: list[Note] = []
    if not columns:
        gate_notes.append(Note(
            "warning",
            "no stratum columns declared: Gate 3 cannot be assessed from "
            "this input (the estimand the headline averages over is "
            "undisclosed by construction)",
        ))
        return Gate3Result(strata=[], status=Status.NOT_ASSESSABLE, notes=gate_notes)

    overall = Status.SUPPORTED
    for col in columns:
        notes: list[Note] = []
        mapping = task_stratum[col]
        strata_values = sorted(set(mapping.values()))
        if len(strata_values) < 2:
            results.append(StratumResult(
                column=col, n_reordered=0, max_shift=0, n_discordant_pairs=0,
                loso_median_score_range=float("nan"), loso_adjacent_reversals=0,
                status=Status.NOT_ASSESSABLE,
                notes=[Note("warning", f"stratum column {col} has a single value")],
            ))
            overall = Status.QUALIFIED
            continue

        sizes = {v: sum(1 for t in data.tasks if mapping.get(t) == v) for v in strata_values}
        thin = [v for v, s in sizes.items() if s < THIN_STRATUM_TASKS]
        status = Status.SUPPORTED
        if thin:
            status = Status.QUALIFIED
            notes.append(Note(
                "warning",
                f"thin strata (< {THIN_STRATUM_TASKS} tasks): {thin}; "
                "macro reweighting over them is Qualified",
            ))

        # Stratum-macro scores: mean of per-stratum means.
        macro = {}
        for cfg in configs:
            per_stratum = []
            for v in strata_values:
                cols = [t for t in data.tasks if mapping.get(t) == v]
                vals = matrix.loc[cfg, cols].dropna()
                if len(vals):
                    per_stratum.append(float(vals.mean()))
            macro[cfg] = float(np.mean(per_stratum)) if per_stratum else float("nan")
        macro_ranks = _rank_map(pd.Series(macro), appearance)
        shifts = {c: abs(macro_ranks[c] - pooled_ranks[c]) for c in configs}
        n_reordered = int(sum(1 for c in configs if macro_ranks[c] != pooled_ranks[c]))

        # Leave-one-stratum-out. Reversal is a strict score comparison:
        # for an adjacent pair (a above b in the pooled ordering), an
        # exclusion reverses the pair iff b's excluded score is strictly
        # greater than a's. Exactly equal excluded scores are not a
        # reversal (comparing derived ranks instead would manufacture
        # flips out of ties).
        ranges: dict[str, list[float]] = {c: [] for c in configs}
        adjacent_reversed: set[frozenset] = set()
        ordered = sorted(configs, key=lambda c: pooled_ranks[c])
        adjacent = [(ordered[k], ordered[k + 1]) for k in range(len(ordered) - 1)]
        for v in strata_values:
            # LOSO score = the stratum-macro score over the remaining
            # strata (the paper's definition: the same macro estimand
            # family, one stratum removed) — not the pooled mean over
            # the remaining tasks, which weights strata by size.
            sub = {}
            for cfg in configs:
                per_stratum = []
                for u in strata_values:
                    if u == v:
                        continue
                    cols = [t for t in data.tasks if mapping.get(t) == u]
                    vals = matrix.loc[cfg, cols].dropna()
                    if len(vals):
                        per_stratum.append(float(vals.mean()))
                sub[cfg] = float(np.mean(per_stratum)) if per_stratum else float("nan")
            for c in configs:
                ranges[c].append(sub[c])
            for a, b in adjacent:
                if sub[b] > sub[a]:
                    adjacent_reversed.add(frozenset((a, b)))
        score_ranges = [
            max(v) - min(v) for v in ranges.values() if len(v) == len(strata_values)
        ]
        results.append(StratumResult(
            column=col,
            n_reordered=n_reordered,
            max_shift=int(max(shifts.values())) if shifts else 0,
            n_discordant_pairs=_discordant(pooled_ranks, macro_ranks, configs),
            loso_median_score_range=float(np.median(score_ranges)) if score_ranges else float("nan"),
            loso_adjacent_reversals=len(adjacent_reversed),
            status=status,
            notes=notes,
        ))
        if status == Status.QUALIFIED:
            overall = Status.QUALIFIED

    return Gate3Result(strata=results, status=overall, notes=gate_notes)
