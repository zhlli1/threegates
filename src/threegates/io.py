"""Loading is validation (statistical contract §1.1).

``load_results`` loads, validates and normalizes a long-table CSV.
``audit`` only ever sees the validated :class:`AuditData` produced here.
Invalid input raises ``ValueError``; valid-but-limited data loads with
warnings attached as notes.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .data import STANDARD_COLUMNS, AuditData, sha256_of_file
from .status import Note

THIN_STRATUM_TASKS = 5


def load_results(
    source: str | Path | pd.DataFrame,
    *,
    score_range: tuple[float, float] = (0.0, 1.0),
    strata: list[str] | None = None,
    cost_semantics: str | None = None,
) -> AuditData:
    """Load and validate a long-table results CSV.

    Parameters
    ----------
    source:
        Path to a CSV file, or an already-loaded DataFrame.
    score_range:
        Declared valid range for ``score`` (contract §1 check 3).
    strata:
        Stratum columns for Gate 3. If omitted, every non-standard column
        is treated as a stratum column.
    cost_semantics:
        Declared meaning of the ``cost`` column (e.g. ``"per task-run"``).
        Without it, planning cost outputs are Not Assessable (check 5).
    """
    notes: list[Note] = []
    if isinstance(source, pd.DataFrame):
        frame = source.copy()
        source_path, digest = None, None
    else:
        path = Path(source)
        frame = pd.read_csv(path)
        source_path, digest = str(path), sha256_of_file(path)

    # -- required structure (invalid input blocks loading) ----------------
    missing = {"config", "task", "score"} - set(frame.columns)
    if missing:
        raise ValueError(
            f"missing required column(s): {sorted(missing)}; "
            "the input contract requires config, task, score"
        )
    frame["score"] = pd.to_numeric(frame["score"], errors="coerce")
    if frame["score"].isna().any():
        raise ValueError("score column contains non-numeric values")
    lo, hi = score_range
    out_of_range = int(((frame["score"] < lo) | (frame["score"] > hi)).sum())
    if out_of_range:
        raise ValueError(
            f"{out_of_range} score(s) outside the declared range [{lo}, {hi}]"
        )

    # -- duplicates (check 1) ---------------------------------------------
    if "run" in frame.columns:
        dup = int(frame.duplicated(subset=["config", "task", "run"]).sum())
        if dup:
            raise ValueError(
                f"{dup} duplicate config x task x run row(s); "
                "duplicates are only meaningful with distinct run ids"
            )
    else:
        dup = int(frame.duplicated(subset=["config", "task"]).sum())
        if dup:
            raise ValueError(
                f"{dup} duplicate config x task row(s) and no run column "
                "to give them replicate semantics"
            )

    # -- strata ------------------------------------------------------------
    if strata is None:
        strata = [c for c in frame.columns if c not in STANDARD_COLUMNS]
    for col in strata:
        if col not in frame.columns:
            raise ValueError(f"declared stratum column not present: {col}")
    for col in strata:
        sizes = frame.groupby(col)["task"].nunique()
        thin = sizes[sizes < THIN_STRATUM_TASKS]
        for name, size in thin.items():
            notes.append(
                Note(
                    "warning",
                    f"stratum {col}={name!r} has only {int(size)} task(s) "
                    f"(< {THIN_STRATUM_TASKS}); Gate 3 results for it are Qualified",
                )
            )

    # -- coverage / missingness patterns (check 2) -------------------------
    per_config = frame.groupby("config")["task"].nunique()
    full = int(per_config.max())
    below = per_config[per_config < full]
    if len(below):
        notes.append(
            Note(
                "warning",
                f"{len(below)} configuration(s) cover fewer tasks than the "
                f"fullest configuration ({full}); pairwise comparisons use "
                "shared tasks only. Missingness patterns are reported, but "
                "their mechanism cannot be identified from a results file.",
            )
        )

    # -- cost semantics (check 5) ------------------------------------------
    if "cost" in frame.columns:
        frame["cost"] = pd.to_numeric(frame["cost"], errors="coerce")
        if cost_semantics is None:
            notes.append(
                Note(
                    "warning",
                    "cost column present but its semantics are undeclared; "
                    "planning cost outputs will be Not Assessable "
                    "(task counts are still reported)",
                )
            )

    return AuditData(
        frame=frame,
        source_path=source_path,
        input_sha256=digest,
        strata=list(strata),
        cost_semantics=cost_semantics,
        load_notes=notes,
    )
