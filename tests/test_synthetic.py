"""Layer 1 of the test strategy: synthetic data with known answers.

Each scenario is constructed so the correct output is known before the
tool runs: identical configurations, total separation, resolvable
separation at scale, too-few-tasks, partial coverage, run variance.
"""
import numpy as np
import pandas as pd
import pytest

import threegates as tg
from threegates.status import Status

FAST = dict(n_boot=400, seed=3)


def frame(rows):
    return pd.DataFrame(rows)


def test_identical_configurations_have_no_difference():
    rows = []
    outcomes = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1] * 2
    for cfg in ("A", "B"):
        for t, s in enumerate(outcomes):
            rows.append({"config": cfg, "task": f"t{t}", "score": s})
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    (pair,) = rep.gate2.pairs
    assert pair.mean_diff == 0.0
    assert pair.tie_share == 1.0
    assert pair.win_share == 0.0 and pair.loss_share == 0.0
    assert pair.ci_lo == 0.0 and pair.ci_hi == 0.0


def test_total_separation_is_resolvable():
    rows = []
    for t in range(40):
        rows.append({"config": "A", "task": f"t{t}", "score": 1})
        rows.append({"config": "B", "task": f"t{t}", "score": 0})
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    (pair,) = rep.gate2.pairs
    assert pair.mean_diff == 1.0
    assert pair.win_share == 1.0
    assert pair.ci_excludes_zero is True
    assert pair.resolvable is True
    assert rep.gate2.n_adjacent_resolvable == 1


def test_noisy_separation_resolvable_only_at_scale():
    # Means kept away from the [0, 1] boundary so clipping cannot
    # compress the constructed 0.25 advantage.
    rng = np.random.default_rng(11)
    rows = []
    for t in range(400):
        base = rng.normal(0.35, 0.05)
        rows.append({"config": "A", "task": f"t{t}",
                     "score": float(np.clip(base + 0.25 + rng.normal(0, 0.15), 0, 1))})
        rows.append({"config": "B", "task": f"t{t}",
                     "score": float(np.clip(base + rng.normal(0, 0.15), 0, 1))})
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    (pair,) = rep.gate2.pairs
    assert pair.mean_diff == pytest.approx(0.25, abs=0.04)
    assert pair.ci_excludes_zero is True
    assert pair.mde <= 0.05
    assert pair.resolvable is True


def test_too_few_shared_tasks_is_not_assessable():
    rows = []
    for t in range(6):
        rows.append({"config": "A", "task": f"t{t}", "score": 1})
        rows.append({"config": "B", "task": f"t{t}", "score": 0})
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    (pair,) = rep.gate2.pairs
    assert pair.status == Status.NOT_ASSESSABLE
    assert pair.resolvable is None and pair.mde is None
    assert rep.gate2.status == Status.QUALIFIED


def test_partial_coverage_uses_shared_tasks_and_warns():
    rows = []
    for t in range(40):
        rows.append({"config": "A", "task": f"t{t}", "score": t % 2})
    for t in range(25):
        rows.append({"config": "B", "task": f"t{t}", "score": (t + 1) % 2})
    data = tg.load_results(frame(rows))
    assert any("fewer tasks" in n.message for n in data.load_notes)
    rep = tg.audit(data, delta=0.05, **FAST)
    (pair,) = rep.gate2.pairs
    assert pair.n_shared == 25


def test_run_variance_is_reported_not_zeroed():
    rows = []
    for run, acc in (("r1", 0.9), ("r2", 0.3)):
        for t in range(20):
            rows.append({"config": "A", "task": f"t{t}", "run": run,
                         "score": int(t < acc * 20)})
    for t in range(20):
        rows.append({"config": "B", "task": f"t{t}", "run": "r1", "score": t % 2})
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    assert rep.gate1.n_replicated == 1
    a = next(c for c in rep.gate1.configs if c.config == "A")
    assert a.run_sd is not None and a.run_sd > 0.2
    assert rep.gate1.status == Status.QUALIFIED
    run_row = next(c for c in rep.coverage if "Run-to-run" in c.dimension)
    assert run_row.status == Status.QUALIFIED


def test_no_replication_marks_run_component_not_measured():
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    rep = tg.audit(tg.load_results(frame(rows)), delta=0.05, **FAST)
    run_row = next(c for c in rep.coverage if "Run-to-run" in c.dimension)
    assert run_row.status == Status.NOT_ASSESSABLE
    assert "not measured" in run_row.handling
