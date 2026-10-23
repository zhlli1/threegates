"""The HTML report: same skeleton as the other formats, one
self-contained file (no external requests), interactive elements
present. Requires the report extra (jinja2 + plotly)."""
import pandas as pd
import pytest

pytest.importorskip("jinja2")
pytest.importorskip("plotly")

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
    # No external resource loads in the document markup. (The inlined
    # plotly.js bundle contains inert URL strings in its source — e.g.
    # map attribution templates for chart types this report never uses;
    # those are library data, not fetches. So script bodies are stripped
    # before scanning for external references.)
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


def test_html_has_interactive_figures_and_sortable_tables(html):
    assert "plotly" in html.lower()
    assert 'class="sortable"' in html
    assert "Figure 1. Rank intervals" in html


def test_html_writes_to_file(tmp_path):
    rows = [{"config": c, "task": f"t{t}", "score": (t + i) % 2}
            for i, c in enumerate(("A", "B")) for t in range(20)]
    rep = tg.audit(tg.load_results(pd.DataFrame(rows)), delta=0.05, **FAST)
    out = tmp_path / "report.html"
    rep.to_html(out)
    assert out.exists() and out.stat().st_size > 100_000  # plotly.js is inlined
