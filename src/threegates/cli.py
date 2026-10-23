"""Command line: ``threegates audit`` and ``threegates plan``."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import audit as run_audit
from . import load_results, plan


def _parse_strata(value: str | None) -> list[str] | None:
    if not value:
        return None
    return [s.strip() for s in value.split(",") if s.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="threegates",
        description="Statistical auditing for AI agent evaluation.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="audit a long-table results CSV")
    p_audit.add_argument("input", help="results CSV (config, task, score, ...)")
    p_audit.add_argument("--delta", type=float, default=0.05)
    p_audit.add_argument("--strata", default=None,
                         help="comma-separated stratum columns")
    p_audit.add_argument("--cost-semantics", default=None,
                         help='declared meaning of the cost column, e.g. "per task-run"')
    p_audit.add_argument("--n-boot", type=int, default=10_000)
    p_audit.add_argument("--seed", type=int, default=20261020)
    p_audit.add_argument("--out", default="threegates-report",
                         help="output directory")
    p_audit.add_argument("--html", action="store_true",
                         help="also write a self-contained report.html "
                              "(requires the report extra)")

    p_plan = sub.add_parser("plan", help="price resolution of delta from a pilot CSV")
    p_plan.add_argument("input", help="pilot results CSV")
    p_plan.add_argument("--delta", type=float, default=0.05)
    p_plan.add_argument("--cost-semantics", default=None)

    args = parser.parse_args(argv)

    try:
        data = load_results(
            args.input,
            strata=_parse_strata(getattr(args, "strata", None)),
            cost_semantics=args.cost_semantics,
        )
    except (ValueError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.command == "audit":
        report = run_audit(
            data,
            delta=args.delta,
            strata=_parse_strata(args.strata),
            n_boot=args.n_boot,
            seed=args.seed,
            cost_semantics=args.cost_semantics,
        )
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        report.to_json(out / "audit.json")
        report.to_markdown(out / "report.md")
        report.pairs_frame().to_csv(out / "pairs.csv", index=False)
        (out / "manifest.json").write_text(
            json.dumps(report.manifest(), indent=2), encoding="utf-8"
        )
        figs = report.save_figures(out / "figures")
        wrote = f"{out}/report.md, audit.json, pairs.csv, manifest.json"
        if args.html:
            report.to_html(out / "report.html")
            wrote += ", report.html"
        print(f"Headline: {report.headline}.")
        print(f"Wrote {wrote}"
              + (f" and {len(figs)} figure(s)." if figs else "."))
        return 0

    if args.command == "plan":
        result = plan(data, delta=args.delta, cost_semantics=args.cost_semantics)
        print(json.dumps(result.to_dict(), indent=2))
        return 0

    return 1  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
