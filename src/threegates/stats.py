"""Shared statistical primitives (statistical contract §§2–3).

Defaults transcribe the paper: alpha = 0.05 (two-sided), power = 0.80,
10,000 bootstrap resamples, percentile intervals.
"""
from __future__ import annotations

import numpy as np

# z_{1-alpha/2} + z_{1-beta} for alpha = .05 two-sided, power = .80.
Z_SUM = 1.959964 + 0.841621

DEFAULT_N_BOOT = 10_000
DEFAULT_SEED = 20261020


def mde(sigma_d: float, n: int) -> float:
    """Minimum detectable effect for a paired mean difference."""
    if n <= 0:
        return float("nan")
    return Z_SUM * sigma_d / np.sqrt(n)


def required_tasks(sigma_d: float, delta: float) -> float:
    """Tasks required for MDE <= delta at the contract's alpha and power."""
    if delta <= 0:
        return float("nan")
    return (Z_SUM * sigma_d / delta) ** 2


def percentile_interval(samples: np.ndarray, level: float = 0.95) -> tuple[float, float]:
    lo_q = (1 - level) / 2 * 100
    hi_q = (1 + level) / 2 * 100
    lo, hi = np.percentile(samples, [lo_q, hi_q])
    return float(lo), float(hi)


def bootstrap_task_means(
    task_scores: np.ndarray, n_boot: int, rng: np.random.Generator
) -> np.ndarray:
    """Cluster-bootstrap means for one configuration.

    ``task_scores`` is the configuration's per-task score vector (runs
    already averaged per task). Tasks are resampled with replacement.
    Returns an array of ``n_boot`` bootstrap means.
    """
    n = len(task_scores)
    idx = rng.integers(0, n, size=(n_boot, n))
    return task_scores[idx].mean(axis=1)
