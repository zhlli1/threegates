"""The HTML report: same skeleton as the other formats, one
self-contained file (no external requests), static figures embedded
as PNG data URIs, tables sortable via a small inline script.
Requires the report extra (jinja2)."""
import pandas as pd
import pytest

pytest.importorskip("jinja2")

import threegates as tg

FAST = dict(n_boot=300, seed=3)


@pytest.fixture(scope="module")
def html():
    rows = []
    for cfg, p in (("A", 0.8), ("B", 0.6), ("C", 0.55)):
        for t in range(40):
            rows.append({"config": cfg, "task": f"t{t}",
                         "score": int((t * 7 + len(cfg)) % 10 < p * 10),
                         "answer_type": "vision" if t % 3 == 0 else "written"})
    data = tg.load_results(pd.DataFrame(rows), strata=["answer_type"])
    return tg.audit(data, delta=0.05, **FAST).to_html()


def test_html_is_a_single_document(html):
    assert html.startswith("<!DOCTYPE html>")
    assert html.count("</html>") == 1


def test_html_is_self_contained(html):
    # No external resource loads: figures are data URIs, CSS/JS inline.
    import re

    assert "<script src=" not in html
    assert "<link" not in html
    markup = re.sub(r"<script>.*?</script>", "", html, flags=re.DOTALL)
    assert "src=\"http" not in markup and "href=\"http" not in markup


def test_html_carries_the_report_skeleton(html):
    for marker in ("evidence coverage", "Gate 1", "Gate 2", "Gate 3",
                   "Planning", "Methods", "manifest.json",
                   "Not Assessable", "Run-to-run variability"):
        assert marker in html


def test_html_has_static_figures_and_sortable_tables(html):
    assert "plotly" not in html.lower()
    assert 'src="data:image/png;base64' in html
    assert 'class="sortable"' in html
    assert "Figure 1. Rank intervals" in html


def test_html_writes_to_file(tmp_path):
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    rep = tg.audit(tg.load_results(pd.DataFrame(rows)), delta=0.05, **FAST)
    out = tmp_path / "report.html"
    rep.to_html(out)
    # Static figures keep the portable file small (the Plotly build was
    # ~4.9 MB for a full report; this fixture must stay well under 1 MB).
    assert out.exists() and 10_000 < out.stat().st_size < 1_000_000
