"""The validated data container passed from load to audit."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from .status import Note

STANDARD_COLUMNS = {"config", "task", "score", "run", "cost"}


@dataclass
class AuditData:
    """Normalized, validated long-table evaluation results.

    ``frame`` has one row per config x task x run with columns
    ``config``, ``task``, ``score`` and optionally ``run``, ``cost`` and
    stratum columns named in ``strata``.
    """

    frame: pd.DataFrame
    source_path: str | None = None
    input_sha256: str | None = None
    strata: list[str] = field(default_factory=list)
    cost_semantics: str | None = None
    load_notes: list[Note] = field(default_factory=list)

    # -- basic dimensions -------------------------------------------------
    @property
    def has_run(self) -> bool:
        return "run" in self.frame.columns

    @property
    def has_cost(self) -> bool:
        return "cost" in self.frame.columns

    @property
    def n_rows(self) -> int:
        return int(len(self.frame))

    @property
    def n_tasks(self) -> int:
        return int(self.frame["task"].nunique())

    @property
    def n_configs(self) -> int:
        return int(self.frame["config"].nunique())

    @property
    def configs(self) -> list[str]:
        return sorted(self.frame["config"].unique().tolist())

    @property
    def config_order(self) -> list[str]:
        """Configurations in order of first appearance in the input.

        For an input that follows a published leaderboard, this is the
        published order; the audit uses it to break exact score ties
        (contract §3, Gate 2 ordering rule).
        """
        seen: list[str] = []
        for c in self.frame["config"]:
            if c not in seen:
                seen.append(c)
        return seen

    @property
    def order_index(self) -> dict[str, int]:
        return {c: i for i, c in enumerate(self.config_order)}

    @property
    def tasks(self) -> list[str]:
        return sorted(self.frame["task"].unique().tolist())

    # -- derived views ----------------------------------------------------
    def task_score_matrix(self) -> pd.DataFrame:
        """Config x task matrix of per-task scores (runs averaged)."""
        return (
            self.frame.groupby(["config", "task"])["score"]
            .mean()
            .unstack("task")
            .reindex(index=self.configs, columns=self.tasks)
        )

    def runs_per_config(self) -> dict[str, int]:
        if not self.has_run:
            return {c: 1 for c in self.configs}
        return (
            self.frame.groupby("config")["run"].nunique().astype(int).to_dict()
        )

    def per_run_accuracy(self) -> dict[str, dict[str, float]]:
        """config -> run -> mean score (Gate 1 replication material)."""
        if not self.has_run:
            return {}
        out: dict[str, dict[str, float]] = {}
        grouped = self.frame.groupby(["config", "run"])["score"].mean()
        for (cfg, run), acc in grouped.items():
            out.setdefault(str(cfg), {})[str(run)] = float(acc)
        return out

    def median_cost_per_task(self) -> float | None:
        """Median unit cost of one task evaluation.

        Computed as the median over evaluation units (config x run, or
        config when no run column exists) of each unit's mean per-row
        cost — each run contributes one unit-cost value, matching how
        the paper prices the current design.
        """
        if not self.has_cost:
            return None
        df = self.frame.dropna(subset=["cost"])
        if len(df) == 0:
            return None
        keys = ["config", "run"] if self.has_run else ["config"]
        unit_costs = df.groupby(keys)["cost"].mean()
        return float(unit_costs.median())

    def missingness_summary(self) -> dict:
        per_config = self.frame.groupby("config")["task"].nunique()
        return {
            "rows": self.n_rows,
            "tasks": self.n_tasks,
            "configs": self.n_configs,
            "min_tasks_per_config": int(per_config.min()),
            "max_tasks_per_config": int(per_config.max()),
            "configs_below_full_coverage": int(
                (per_config < self.n_tasks).sum()
            ),
        }


def sha256_of_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def as_float(x) -> float:
    """JSON-friendly float (NaN -> None handled by callers as needed)."""
    v = float(x)
    return v
