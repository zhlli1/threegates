"""Self-contained HTML report (the `report` extra).

Renders the same report skeleton as the Markdown/JSON formats — Audit
summary with the evidence-coverage matrix, Gates 1–3, Planning, Methods
— as a single HTML file with inline CSS, base64-embedded static charts
(the same matplotlib figures as the paper and the PNG export), and a
small inline script for table sorting: no external requests and no
JavaScript-dependent content, so the file renders identically in a
browser, an email client, a PDF conversion, or an archive. Interactive
(Plotly) rendering is deliberately left to the hosted v0.2 pages, where
a browser context makes dynamics usable. Requires
``pip install threegates[report]``.
"""
from __future__ import annotations

import json

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>threegates audit — {{ headline }}</title>
<style>
  body { font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
         margin: 2rem auto; max-width: 1080px; padding: 0 1rem; color: #1a1a1a; }
  h1 { font-size: 1.45rem; } h2 { font-size: 1.15rem; margin-top: 2rem; }
  .headline { font-size: 1.1rem; background: #eef3fa; border-left: 4px solid #2456a6;
              padding: .7rem 1rem; }
  .meta { color: #555; font-size: .9rem; }
  table { border-collapse: collapse; width: 100%; font-size: .88rem; margin: .6rem 0 1rem; }
  th, td { border: 1px solid #ddd; padding: .32rem .5rem; text-align: left; }
  th { background: #f5f6f8; cursor: pointer; user-select: none; }
  td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
  .chip { border-radius: .6rem; padding: .05rem .5rem; font-size: .8rem; white-space: nowrap; }
  .Supported { background: #e2f2e4; color: #14632a; }
  .Qualified { background: #fdf0d3; color: #7a5200; }
  .NotAssessable { background: #f6e0e0; color: #8a1f1f; }
  details { margin-top: 1rem; } pre { background: #f5f6f8; padding: 1rem; overflow-x: auto; }
  .note { color: #444; font-size: .92rem; }
  figure { margin: 1rem 0; } figure img { max-width: 100%; }
  figcaption { color: #555; font-size: .88rem; margin-top: .3rem; }
</style>
</head>
<body>
<h1>threegates audit report</h1>
<p class="headline"><strong>Headline: {{ headline }}.</strong></p>
<p class="meta">Audit status: <span class="chip {{ status_class }}">{{ status }}</span>
  &middot; tool {{ version }} &middot; contract {{ contract }} &middot; {{ created_at }}</p>

<h2>Audit summary — evidence coverage</h2>
<table>
  <tr><th>Evidence dimension</th><th>Status</th><th>How this report handles it</th></tr>
  {% for row in coverage %}
  <tr><td>{{ row.dimension }}</td>
      <td><span class="chip {{ row.status_class }}">{{ row.status }}</span></td>
      <td>{{ row.handling }}</td></tr>
  {% endfor %}
</table>
<p class="note">Coverage dimensions are evidence categories, not additive error
components; they are never merged into a single reliability score.</p>

<h2>Gate 1 — Reliability of the score</h2>
<p>Replication census: {{ g1.n_replicated }} of {{ g1.n_configs }} configurations
replicated. Median 95% interval width: {{ "%.3f" | format(g1.median_ci_width) }}.
Gate status: <span class="chip {{ g1.status_class }}">{{ g1.status }}</span>.</p>
<table class="sortable">
  <tr><th>Config</th><th class="num">Score</th><th>95% interval</th>
      <th class="num">Width</th><th class="num">Runs</th><th>Status</th></tr>
  {% for c in g1.configs %}
  <tr><td>{{ c.config }}</td><td class="num">{{ "%.3f" | format(c.score) }}</td>
      <td>[{{ "%.3f" | format(c.ci_lo) }}, {{ "%.3f" | format(c.ci_hi) }}]</td>
      <td class="num">{{ "%.3f" | format(c.ci_width) }}</td>
      <td class="num">{{ c.n_runs }}</td>
      <td><span class="chip {{ c.status_class }}">{{ c.status }}</span></td></tr>
  {% endfor %}
</table>

<h2>Gate 2 — Robustness of the ranking</h2>
<p>At &delta; = {{ g2.delta }}: {{ g2.n_adjacent_resolvable }} of {{ g2.n_adjacent }}
adjacent pairs design-resolvable ({{ g2.n_pairs_resolvable }} of {{ g2.n_pairs }} pairs
overall). Median MDE {{ "%.3f" | format(g2.median_mde) }}; median bootstrap rank interval
spans {{ "%.0f" | format(g2.median_rank_width) }} positions; median adjacent reversal
probability {{ "%.2f" | format(g2.median_reversal_probability) }} (tie handling: {{ g2.tie_handling }}{% if g2.tie_handling == 'stable' %} — most favorable to the displayed ordering{% endif %}). Statistical evidence and practical superiority (LCB95 &gt; &delta;) are judged separately.
Gate status: <span class="chip {{ g2.status_class }}">{{ g2.status }}</span>.</p>
{{ fig_rank_intervals | safe }}
{{ fig_gap_vs_mde | safe }}
<table class="sortable">
  <tr><th>Adjacent pair</th><th class="num">Diff</th><th>95% interval</th>
      <th class="num">P(A&gt;B) tasks</th><th class="num">&sigma;<sub>d</sub></th>
      <th class="num">Retrospective MDE</th><th>Resolvable</th><th>Licensed level</th><th class="num">Reversal p</th><th>Status</th></tr>
  {% for p in g2.adjacent_pairs %}
  <tr><td>{{ p.a }} vs {{ p.b }}</td>
    {% if p.mean_diff is not none %}
      <td class="num">{{ "%+.3f" | format(p.mean_diff) }}</td>
      <td>[{{ "%+.3f" | format(p.ci_lo) }}, {{ "%+.3f" | format(p.ci_hi) }}]</td>
      <td class="num">{{ "%.2f" | format(p.win_share) }}</td>
      <td class="num">{{ "%.3f" | format(p.sigma_d) }}</td>
      <td class="num">{{ "%.3f" | format(p.mde) }}</td>
      <td>{{ "yes" if p.resolvable else "no" }}</td><td>{{ p.licensed_level }}</td>
      <td class="num">{{ "%.2f" | format(p.reversal_probability) }}</td>
    {% else %}
      <td colspan="8">—</td>
    {% endif %}
      <td><span class="chip {{ p.status_class }}">{{ p.status }}</span></td></tr>
  {% endfor %}
</table>
<p class="note">Win shares are shares of shared tasks; the bootstrap share (in
audit.json) is the fraction of resamples in which the first configuration's mean
exceeds the second's — a bootstrap share, not a posterior probability.
Design-resolvability is a retrospective diagnostic at realized variance (&alpha; = 0.05, 80% power), a design-adequacy diagnostic only, not a practical-licensing condition — not prospective power analysis, not superiority evidence, not a guarantee about realized data. Anchor groups (audit.json) are descriptive, not equivalence classes.</p>

<h2>Gate 3 — Validity for the decision</h2>
{% if not g3.strata %}
<p>Gate status: <span class="chip {{ g3.status_class }}">{{ g3.status }}</span> —
no stratum columns were declared, so what the headline averages over cannot be
audited from this input.</p>
{% endif %}
{% for s in g3.strata %}
<p><strong>{{ s.column }}</strong> (status
<span class="chip {{ s.status_class }}">{{ s.status }}</span>): re-declaring the
estimand as the stratum-macro average reorders {{ s.n_reordered }} configurations
(max shift {{ s.max_shift }}; {{ s.n_discordant_pairs }} discordant pairs).
Leave-one-stratum-out moves the median configuration's score across a range of
{{ "%.3f" | format(s.loso_median_score_range) }} and reverses
{{ s.loso_adjacent_reversals }} adjacent pairs under some single exclusion.
No weighting is privileged as correct; the sensitivity is the finding.</p>
{% endfor %}

{% if planning %}
<h2>Planning — conditional pricing of resolution (scenario analysis)</h2>
{% if planning.tasks_required %}
<p>Resolving &delta; = {{ planning.delta }} at 80% power requires
&asymp;{{ planning.tasks_median_fmt }} tasks at the median
adjacent-pair &sigma;<sub>d</sub> ({{ "%.3f" | format(planning.sigma_d_quartiles[1]) }};
IQR {{ "%.3f" | format(planning.sigma_d_quartiles[0]) }}–{{ "%.3f" | format(planning.sigma_d_quartiles[2]) }}).</p>
{% endif %}
{% if planning.total_cost is not none %}
<p>At the declared unit cost: &asymp;${{ planning.total_cost_fmt }} total
(&asymp;${{ planning.incremental_cost_fmt }} incremental beyond the
current design). Conditional, retrospective estimate under the task-resampling estimand at realized variance and recorded costs — not a required budget.</p>
{% else %}
<p>Costs are <strong>Not Assessable</strong> from this input; task counts only,
no figure fabricated.</p>
{% endif %}
<p class="note">Assumptions: {{ planning.assumptions | join("; ") }}.
{{ planning.tasks_not_runs }}</p>
{% endif %}

<h2>Methods &amp; assumptions</h2>
<p class="note">Task-level cluster bootstrap (tasks resampled, all runs of a task
carried together), percentile intervals, seed and resample count recorded in the
manifest. Intervals concern the task universe; the released task set itself is a
census. Full statement: the package's statistical contract (v{{ contract }}) and
assumptions document. The manifest below records input hash, versions, parameters
and data summary — hashes and metadata only, no raw results.</p>
<details><summary>manifest.json</summary><pre>{{ manifest_json }}</pre></details>

<script>
// Minimal table sorting: click a header to sort its table by that column.
document.querySelectorAll("table.sortable").forEach(function (tbl) {
  var headers = tbl.querySelectorAll("tr:first-child th");
  headers.forEach(function (th, col) {
    th.addEventListener("click", function () {
      var rows = Array.prototype.slice.call(tbl.querySelectorAll("tr")).slice(1);
      var numeric = th.classList.contains("num");
      var dir = th.dataset.dir === "asc" ? -1 : 1;
      th.dataset.dir = dir === 1 ? "asc" : "desc";
      rows.sort(function (r1, r2) {
        var a = r1.children[col].innerText, b = r2.children[col].innerText;
        return (numeric ? parseFloat(a) - parseFloat(b) : a.localeCompare(b)) * dir;
      });
      rows.forEach(function (r) { tbl.appendChild(r); });
    });
  });
});
</script>
</body>
</html>
"""


def _status_class(status: str) -> str:
    return status.replace(" ", "")


def _with_classes(rows):
    out = []
    for row in rows:
        row = dict(row)
        row["status_class"] = _status_class(str(row["status"]))
        out.append(row)
    return out


def _figures_html(report) -> tuple[str, str]:
    """The report's static figures as base64-embedded PNGs.

    The charts summarize values that the tables state exactly, so
    interactivity would add convenience but no information — while
    costing ~10x the file size and failing silently wherever JavaScript
    does not run (email clients, PDF conversion, archives).
    """
    import base64
    import io as _io

    import matplotlib.pyplot as plt

    rendered: dict[str, str] = {}
    for stem, title, fig in report._matplotlib_figures():
        buf = _io.BytesIO()
        fig.savefig(buf, format="png", dpi=150)
        plt.close(fig)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        rendered[stem] = (
            f'<figure><img src="data:image/png;base64,{b64}" '
            f'alt="{title}"><figcaption>{title}</figcaption></figure>'
        )
    return (
        rendered.get("fig1_rank_intervals", ""),
        rendered.get("fig2_gap_vs_mde", ""),
    )


def render_html(report) -> str:
    """Render an AuditReport as one self-contained HTML document."""
    try:
        import jinja2
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "the HTML report needs the 'report' extra: "
            "pip install threegates[report]"
        ) from exc

    fig1, fig2 = _figures_html(report)
    d = report.to_dict()
    g1 = d["gate1"]
    g1["status_class"] = _status_class(g1["status"])
    g1["configs"] = _with_classes(g1["configs"])
    g2 = d["gate2"]
    g2["status_class"] = _status_class(g2["status"])
    g2["adjacent_pairs"] = _with_classes(g2["adjacent_pairs"])
    g2["n_pairs"] = len(report.gate2.pairs)
    g3 = d["gate3"]
    g3["status_class"] = _status_class(g3["status"])
    g3["strata"] = _with_classes(g3["strata"])
    planning = d["planning"]
    if planning is not None:
        # Jinja2's format filter is printf-style; thousands separators are
        # pre-formatted here instead.
        if planning.get("tasks_required"):
            planning["tasks_median_fmt"] = f"{planning['tasks_required']['median']:,.0f}"
        if planning.get("total_cost") is not None:
            planning["total_cost_fmt"] = f"{planning['total_cost']:,.0f}"
            planning["incremental_cost_fmt"] = f"{planning['incremental_cost']:,.0f}"
    env = jinja2.Environment(autoescape=True)
    template = env.from_string(TEMPLATE)
    return template.render(
        headline=d["headline"],
        status=d["status"],
        status_class=_status_class(d["status"]),
        version=report.manifest()["tool_version"],
        contract=report.manifest()["contract_version"],
        created_at=report.created_at,
        coverage=_with_classes(d["coverage"]),
        g1=g1, g2=g2, g3=g3, planning=planning,
        fig_rank_intervals=fig1,
        fig_gap_vs_mde=fig2,
        manifest_json=json.dumps(report.manifest(), indent=2),
    )
