"""The three-state status model as a data model (contract §4):
statuses are machine-readable, propagate by worst-of, and the manifest
records provenance without embedding raw results."""
import re

import pandas as pd

import threegates as tg
from threegates.status import Status, worst

FAST = dict(n_boot=200, seed=5)


def _simple_rep(tmp_path=None, source=None):
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    data = tg.load_results(source if source is not None else pd.DataFrame(rows))
    return tg.audit(data, delta=0.05, **FAST)


def test_worst_status_ordering():
    assert worst(Status.SUPPORTED, Status.QUALIFIED) == Status.QUALIFIED
    assert worst(Status.QUALIFIED, Status.NOT_ASSESSABLE) == Status.NOT_ASSESSABLE
    assert worst(Status.SUPPORTED) == Status.SUPPORTED


def test_statuses_are_machine_readable_in_json():
    rep = _simple_rep()
    d = rep.to_dict()
    assert d["status"] in {"Supported", "Qualified", "Not Assessable"}
    assert d["gate1"]["status"] in {"Supported", "Qualified", "Not Assessable"}
    assert len(d["coverage"]) == 4
    assert all(row["status"] in {"Supported", "Qualified", "Not Assessable"}
               for row in d["coverage"])
    pair = d["gate2"]["adjacent_pairs"][0]
    assert pair["status"] == "Supported"


def test_manifest_has_hash_and_versions_but_no_raw_results(tmp_path):
    csv = tmp_path / "results.csv"
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    pd.DataFrame(rows).to_csv(csv, index=False)
    rep = _simple_rep(source=str(csv))
    m = rep.manifest()
    assert re.fullmatch(r"[0-9a-f]{64}", m["input_sha256"])
    assert m["contract_version"] == "1.0"
    assert m["tool_version"] == tg.__version__
    assert m["parameters"]["seed"] == 5
    # Hashes and metadata only: no frame, no per-row scores.
    assert "frame" not in m and "scores" not in m
    assert m["data_summary"]["rows"] == 40


def test_audit_status_is_worst_of_gates():
    rep = _simple_rep()
    expected = worst(rep.gate1.status, rep.gate2.status, rep.gate3.status)
    assert rep.status == expected
    # This fixture has no replicates and no strata, so the audit cannot
    # come out cleaner than Qualified.
    assert rep.status == Status.NOT_ASSESSABLE  # gate 3 has no strata
