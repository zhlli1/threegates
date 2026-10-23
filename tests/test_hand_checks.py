"""Layer 2 of the test strategy: independent verification.

Expected values here are derived by hand / by an independent
implementation (the statistics module, brute-force enumeration) — never
by running the package's own code path and copying its output.
"""
import itertools
import statistics

import numpy as np
import pytest

from threegates.stats import Z_SUM, bootstrap_task_means, mde, required_tasks

Z = 1.959964 + 0.841621  # alpha=.05 two-sided, power=.80 (contract §3)


def test_mde_hand_computed():
    # diffs chosen so every step is hand-checkable:
    # mean = 0.1; squared deviations sum to 0.10; var(ddof=1) = 0.025.
    diffs = [0.2, -0.1, 0.3, 0.0, 0.1]
    sigma_d = statistics.stdev(diffs)  # independent implementation
    assert sigma_d == pytest.approx(np.sqrt(0.025))
    expected = Z * sigma_d / np.sqrt(5)
    assert mde(sigma_d, 5) == pytest.approx(expected)
    assert mde(sigma_d, 5) == pytest.approx(0.19817, abs=1e-4)


def test_required_tasks_hand_computed():
    # (Z * 0.5 / 0.05)^2 = (10 * Z)^2
    assert required_tasks(0.5, 0.05) == pytest.approx((10 * Z) ** 2)
    assert required_tasks(0.5, 0.05) == pytest.approx(784.89, abs=0.05)
    # Round trip: at the required n, the MDE equals delta.
    n = required_tasks(0.477, 0.05)
    assert mde(0.477, int(np.ceil(n))) <= 0.05


def _exact_quantile(values: np.ndarray, q: float) -> float:
    """Inverse-CDF quantile of an enumerated discrete distribution."""
    uniq, counts = np.unique(values, return_counts=True)
    cdf = np.cumsum(counts) / counts.sum()
    return float(uniq[np.searchsorted(cdf, q)])


def test_bootstrap_matches_brute_force_enumeration():
    # All 27 resamples of a 3-task vector, enumerated exactly. The exact
    # reference uses the inverse CDF of the discrete bootstrap
    # distribution; interpolating percentiles over only 27 points would
    # manufacture values the discrete distribution never takes (e.g. the
    # 2.5% point is exactly 0.2, since P(mean = 0.2) = 1/27 > 2.5%).
    scores = np.array([0.2, 0.5, 0.9])
    all_means = np.array([
        scores[list(idx)].mean()
        for idx in itertools.product(range(3), repeat=3)
    ])
    exact_lo = _exact_quantile(all_means, 0.025)
    exact_hi = _exact_quantile(all_means, 0.975)
    assert exact_lo == pytest.approx(0.2)
    assert exact_hi == pytest.approx(0.9)
    rng = np.random.default_rng(7)
    boots = bootstrap_task_means(scores, 200_000, rng)
    mc_lo, mc_hi = np.percentile(boots, [2.5, 97.5])
    assert mc_lo == pytest.approx(exact_lo, abs=0.03)
    assert mc_hi == pytest.approx(exact_hi, abs=0.03)
    assert boots.mean() == pytest.approx(all_means.mean(), abs=0.005)


def test_z_sum_matches_contract():
    assert Z_SUM == pytest.approx(2.801585, abs=1e-6)
