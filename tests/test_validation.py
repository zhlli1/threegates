"""Loading-is-validation tests (contract §1.1) and assumption gating.

Two failure classes are kept distinct: invalid input blocks loading with
an error; valid data with insufficient evidence loads, audits, and
downgrades statuses instead of raising.
"""
import pandas as pd
import pytest

import threegates as tg
from threegates.status import Status

FAST = dict(n_boot=200, seed=5)


def test_missing_required_column_blocks_loading():
    with pytest.raises(ValueError, match="missing required column"):
        tg.load_results(pd.DataFrame([{"config": "A", "task": "t0"}]))


def test_out_of_range_score_blocks_loading():
    rows = [{"config": "A", "task": f"t{t}", "score": 1.5} for t in range(3)]
    with pytest.raises(ValueError, match="outside the declared range"):
        tg.load_results(pd.DataFrame(rows))


def test_duplicate_without_run_semantics_blocks_loading():
    rows = [{"config": "A", "task": "t0", "score": 1},
            {"config": "A", "task": "t0", "score": 0}]
    with pytest.raises(ValueError, match="no run column"):
        tg.load_results(pd.DataFrame(rows))


def test_duplicates_with_distinct_runs_load():
    rows = [{"config": "A", "task": "t0", "run": r, "score": s}
            for r, s in (("r1", 1), ("r2", 0))]
    data = tg.load_results(pd.DataFrame(rows))
    assert data.n_rows == 2


def test_thin_stratum_warns_and_qualifies_gate3():
    rows = []
    for t in range(30):
        kind = "rare" if t < 3 else "common"
        for cfg in ("A", "B"):
            rows.append({"config": cfg, "task": f"t{t}", "score": (t % 2),
                         "kind": kind})
    data = tg.load_results(pd.DataFrame(rows), strata=["kind"])
    assert any("only 3 task" in n.message for n in data.load_notes)
    rep = tg.audit(data, delta=0.05, **FAST)
    assert rep.gate3.strata[0].status == Status.QUALIFIED


def test_no_strata_makes_gate3_not_assessable_not_a_crash():
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    rep = tg.audit(tg.load_results(pd.DataFrame(rows)), delta=0.05, **FAST)
    assert rep.gate3.status == Status.NOT_ASSESSABLE
    assert "Gate 3" in rep.to_markdown()


def test_undeclared_cost_semantics_gates_costs_not_tasks():
    rows = []
    for t in range(30):
        for cfg in ("A", "B"):
            rows.append({"config": cfg, "task": f"t{t}", "score": (t % 3 == 0),
                         "cost": 2.0})
    data = tg.load_results(pd.DataFrame(rows))  # semantics not declared
    rep = tg.audit(data, delta=0.05, **FAST)
    assert rep.planning.tasks_required is not None
    assert rep.planning.total_cost is None
    assert rep.planning.cost_status == Status.NOT_ASSESSABLE


def test_declared_cost_semantics_produces_cost_scenario():
    rows = []
    for t in range(30):
        for cfg in ("A", "B"):
            rows.append({"config": cfg, "task": f"t{t}", "score": (t % 3 == 0),
                         "cost": 2.0})
    data = tg.load_results(pd.DataFrame(rows), cost_semantics="per task-run")
    rep = tg.audit(data, delta=0.05, **FAST)
    assert rep.planning.total_cost is not None
    assert rep.planning.incremental_cost is not None
    assert "not additional tasks" in rep.planning.to_dict()["tasks_not_runs"]
