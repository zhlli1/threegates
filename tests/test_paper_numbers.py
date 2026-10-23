"""Layer 3 of the test strategy: the end-to-end case must reproduce the
paper's headline numbers (paper §8 / Tables 1–2), asserted against the
values published in the paper — not against the package's own output.

Tolerances exist only where a documented definitional difference makes
bit-exact agreement impossible:
- bootstrap quantities vary by Monte Carlo stream (same seed/B as the
  paper's scripts, different consumption order);
- median rank width: the tool assigns average ranks under ties, the
  paper's scripts used argsort positions (24.5 vs 23);
- planning Q3 / total cost: the paper's Table 2 used a rounded unit cost
  (≈$1.15) and a Q3 sigma_d (0.538) that differs from its own pair table
  (0.527, reproduced exactly here); the tool prices from the data under
  the contract's documented definition (median unit cost $1.21).
"""
from pathlib import Path

import numpy as np
import pytest

import threegates as tg

EXAMPLE = Path(__file__).parent.parent / "examples" / "corebench_hard_results.csv"


@pytest.fixture(scope="module")
def report():
    data = tg.load_results(
        EXAMPLE, strata=["answer_type"], cost_semantics="per task-run"
    )
    return tg.audit(data, delta=0.05)


def test_case_dimensions(report):
    assert report.data.n_rows == 2970
    assert report.data.n_configs == 65
    assert report.data.n_tasks == 45


def test_gate1_headline(report):
    assert report.gate1.n_replicated == 1
    assert report.gate1.median_ci_width == pytest.approx(0.244, abs=0.01)


def test_gate2_headline(report):
    g2 = report.gate2
    assert g2.n_adjacent == 64
    assert g2.n_adjacent_resolvable == 0  # the paper's headline: 0/64
    assert g2.median_mde == pytest.approx(0.199, abs=0.004)
    assert g2.median_reversal_probability == pytest.approx(0.42, abs=0.03)
    assert g2.median_rank_width == pytest.approx(23, abs=3)
    adjacent = g2.adjacent_pairs()
    assert sum(1 for p in adjacent if p.ci_excludes_zero) == 0
    assert sum(1 for p in g2.pairs if p.resolvable) == 0


def test_gate3_headline(report):
    (s,) = report.gate3.strata
    assert s.column == "answer_type"
    assert s.n_reordered == 58
    assert s.max_shift == 17
    assert s.n_discordant_pairs == 170
    assert s.loso_median_score_range == pytest.approx(0.086, abs=0.004)
    assert s.loso_adjacent_reversals == 37


def test_planning_headline(report):
    pl = report.planning
    q1, med, q3 = pl.sigma_d_quartiles
    assert (round(q1, 3), round(med, 3), round(q3, 3)) == (0.398, 0.477, 0.527)
    tasks = pl.tasks_required
    assert tasks["q1"] == pytest.approx(498, abs=10)
    assert tasks["median"] == pytest.approx(713, abs=15)
    assert tasks["q3"] == pytest.approx(908, abs=45)  # see module docstring
    assert pl.total_cost == pytest.approx(53_000, abs=4_000)
    assert pl.incremental_cost == pytest.approx(50_000, abs=4_000)


def test_planning_relative_delta(report):
    # The paper's relative-gap row: delta_rel = 0.011 -> ~14,741 tasks.
    pl = tg.plan(report.data, delta=0.011, cost_semantics="per task-run")
    assert pl.tasks_required["median"] == pytest.approx(14_741, abs=300)
