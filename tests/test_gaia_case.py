"""Second end-to-end case: GAIA (paper §5/§6), asserted against the
paper's published values.

The GAIA Gate 3 stratum bundled here is the difficulty tercile (cut
points at the 1/3 and 2/3 quantiles of per-task mean success, ties
lumped — the paper's construction). The paper's level-macro comparison
was made at run level because official per-task levels are gated; it is
not expressible in the tool's per-task input contract and is not
asserted here.
"""
from pathlib import Path

import pytest

import threegates as tg

EXAMPLE = Path(__file__).parent.parent / "examples" / "gaia_results.csv"


@pytest.fixture(scope="module")
def report():
    data = tg.load_results(
        EXAMPLE, strata=["difficulty"], cost_semantics="per task-run"
    )
    return tg.audit(data, delta=0.05)


def test_gaia_dimensions(report):
    assert report.data.n_rows == 6104
    assert report.data.n_configs == 36
    assert report.data.n_tasks == 165


def test_gaia_gate1(report):
    assert report.gate1.n_replicated == 1
    assert report.gate1.median_ci_width == pytest.approx(0.145, abs=0.01)


def test_gaia_gate2(report):
    g2 = report.gate2
    assert g2.n_adjacent == 35
    assert g2.n_adjacent_resolvable == 0
    assert g2.median_mde == pytest.approx(0.123, abs=0.004)
    assert g2.median_reversal_probability == pytest.approx(0.37, abs=0.03)
    assert g2.median_rank_width == pytest.approx(10, abs=3)
    assert sum(1 for p in g2.adjacent_pairs() if p.ci_excludes_zero) == 0


def test_gaia_gate3_tercile(report):
    (s,) = report.gate3.strata
    assert s.column == "difficulty"
    assert s.n_reordered == 7
    assert s.max_shift == 2
    assert s.loso_median_score_range == pytest.approx(0.3009, abs=0.006)
    assert s.loso_adjacent_reversals == 25
