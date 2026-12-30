"""Claim licensing, practical superiority, anchor groups, tie handling."""
from types import SimpleNamespace

import numpy as np
import pytest

import threegates as tg
from threegates.gate2 import _ranks_for, anchor_groups, RankResult, PairResult
from threegates.licensing import license_pair


def pair(lo, hi, mde=0.02, diff=0.05):
    return SimpleNamespace(a="A", b="B", mean_diff=diff, ci_lo=lo, ci_hi=hi, mde=mde)


def test_levels_and_crossing_delta():
    assert license_pair(pair(-0.01, 0.06), delta=0.05).level == "Observed"
    c = license_pair(pair(0.02, 0.08), delta=0.05)  # excludes 0, crosses delta
    assert c.level == "Statistical" and c.statistical_evidence
    assert not c.practical_superiority
    assert "Design-conditional nonzero" in c.fallback
    c = license_pair(pair(0.01, 0.03), delta=0.05)  # entirely below delta
    assert c.level == "Statistical"
    c = license_pair(pair(0.06, 0.10, mde=0.09), delta=0.05)  # MDE fails
    # interval decides practical licensing; MDE is design adequacy only
    assert c.level == "Practical" and c.practical_superiority
    assert c.design_adequacy is False
    assert c.to_dict()["design_adequacy_mde_le_delta"] is False
    c = license_pair(pair(0.06, 0.10), delta=0.05)
    assert c.level == "Practical" and "sensitivity" in c.missing_for_next_level
    c = license_pair(pair(0.06, 0.10), delta=0.05, sensitivity_robust=True)
    assert c.level == "Generalizable"
    assert "target estimand" in c.missing_for_next_level
    c = license_pair(pair(0.06, 0.10), delta=0.05, sensitivity_robust=True,
                     target_estimand="deployment tasks",
                     external_validation=True, failure_costs=True)
    assert c.level == "Decision-relevant" and c.missing_for_next_level is None
    c = license_pair(pair(0.06, 0.10), delta=0.05, sensitivity_robust=False)
    assert c.level == "Practical"


def test_tie_conventions():
    scores = np.array([0.5, 0.5, 0.4])
    appearance = np.array([0, 1, 2])
    rng = np.random.default_rng(0)
    assert list(_ranks_for(scores, appearance, "stable", rng)) == [1, 2, 3]
    assert list(_ranks_for(scores, appearance, "midrank", rng)) == [1.5, 1.5, 3]
    r = _ranks_for(scores, appearance, "random", rng)
    assert sorted(r) == [1, 2, 3] and r[2] == 3


def test_anchor_groups_rule():
    ranks = [RankResult(c, i + 1, lo, hi) for i, (c, lo, hi) in enumerate(
        [("A", 1, 3), ("B", 1, 4), ("C", 5, 6), ("D", 5, 7)])]
    def pr(a, b, lo, hi):
        return PairResult(a=a, b=b, n_shared=20, mean_diff=0.0, ci_lo=lo,
                          ci_hi=hi, ci_excludes_zero=False, win_share=0.5,
                          tie_share=0.0, loss_share=0.5,
                          bootstrap_share_a_gt_b=0.5, sigma_d=0.4, mde=0.2,
                          resolvable=False)
    pairs = [pr("A", "B", -0.1, 0.1), pr("A", "C", 0.01, 0.2),
             pr("A", "D", 0.01, 0.2), pr("B", "C", -0.1, 0.1),
             pr("B", "D", -0.1, 0.1), pr("C", "D", -0.1, 0.1)]
    assert anchor_groups(["A", "B", "C", "D"], ranks, pairs) == [["A", "B"], ["C", "D"]]
    assert [r.group for r in ranks] == [1, 1, 2, 2]


@pytest.mark.parametrize("csv,strata,expected", [
    ("examples/corebench_hard_results.csv", ["answer_type"],
     [2, 2, 22, 20, 17, 2]),
    ("examples/gaia_results.csv", None, [2, 5, 8, 3, 12, 4, 2]),
])
def test_paper_anchor_group_sizes(csv, strata, expected):
    data = tg.load_results(csv, strata=strata)
    report = tg.audit(data, delta=0.05, strata=strata, n_boot=2000)
    assert [len(g) for g in report.gate2.groups] == expected
    assert all(p.licensed_level in tg.LEVELS for p in report.gate2.pairs)
    assert all(p.fallback for p in report.gate2.pairs)
