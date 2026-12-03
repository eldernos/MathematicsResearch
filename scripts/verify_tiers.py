#!/usr/bin/env python3
"""Plan and run dependency-aware development, integration, and release verification."""

from __future__ import annotations

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import sys
from time import perf_counter

if __package__:
    from .verification.cache import Fingerprints, ReceiptStore, write_json
    from .verification.graph import RepositoryGraph
    from .verification.planner import create_plan
    from .verification.runner import duration, execute_plan
else:
    from verification.cache import Fingerprints, ReceiptStore, write_json
    from verification.graph import RepositoryGraph
    from verification.planner import create_plan
    from verification.runner import duration, execute_plan


ROOT = Path(__file__).resolve().parent.parent


def _default_jobs() -> int:
    cpus = os.cpu_count() or 1
    try:
        # Linux includes reclaimable filesystem cache in MemAvailable.
        lines = Path("/proc/meminfo").read_text(encoding="ascii").splitlines()
        mem_kib = next(int(line.split()[1]) for line in lines if line.startswith("MemAvailable:"))
        mem_gib = mem_kib / 2**20
    except (OSError, ValueError, IndexError, StopIteration):
        try:
            mem_gib = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_AVPHYS_PAGES") / 2**30
        except (AttributeError, OSError, ValueError):
            mem_gib = 6  # Use one worker when the platform cannot report available memory.
    return max(1, min(4, cpus, max(1, int(mem_gib // 6))))


def positive_int(text: str) -> int:
    try:
        count = int(text)
    except ValueError:
        count = 0
    if count < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return count


def parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("plan", "run"):
        sub = commands.add_parser(name, help="show the DAG" if name == "plan" else "execute the DAG")
        sub.add_argument("--tier", choices=("dev", "integration", "full"), required=True)
        sub.add_argument("--base", help="commit or ref to use in place of the trusted baseline")
        sub.add_argument("--changed-files", nargs="+", metavar="PATH", help="supply repository-relative paths explicitly")
        sub.add_argument("--cache-dir", type=Path, default=ROOT / ".verification-cache")
        sub.add_argument("--json", action="store_true", help="emit a JSON report on stdout")
        sub.add_argument("--no-cache", action="store_true", help="execute selected checks even with valid receipts")
        sub.add_argument("--include-verifiers", action="store_true", help="include optional phase arithmetic verifiers")
        sub.add_argument("--require-external", action="store_true",
                         help="fail if a selected verifier lacks a required external package")
        sub.add_argument("--max-baseline-age-days", type=positive_int, metavar="N",
                         help="require a trusted integration baseline no older than N days")
        if name == "run":
            sub.add_argument("--dry-run", action="store_true", help="plan without running checks or writing receipts")
            sub.add_argument("--jobs", type=positive_int,
                             default=os.environ["VERIFY_JOBS"] if "VERIFY_JOBS" in os.environ else _default_jobs())
            sub.add_argument("--report-out", type=Path, help="write a JSON report, or Markdown for .md")
            sub.add_argument("--timing-out", type=Path, help="write JSON timings, or Markdown for .md")
    commands.add_parser("manifest", help="export the deterministic dependency manifest").add_argument("--out", type=Path)
    for name in ("cache-status", "cache-clear"):
        commands.add_parser(name).add_argument("--cache-dir", type=Path, default=ROOT / ".verification-cache")
    return cli


def _skipped_summary(items: list[dict]) -> list[str]:
    counts = Counter((item["check_id"].rpartition(":")[0], item["reason"]) for item in items)
    summary = []
    grouped = set()
    for item in items:
        check_id, reason = item["check_id"], item["reason"]
        group = check_id.rpartition(":")[0], reason
        count = counts[group]
        if not group[0] or count <= 10:
            summary.append(f"`{check_id}` — {reason}")
        elif group not in grouped:
            grouped.add(group)
            summary.append(f"`{group[0]}:*` ({count} checks) — {reason}")
    return summary


def markdown(report: dict) -> str:
    baseline = report["baseline"]
    source = baseline["source"]
    if source == "trusted" and not baseline["trusted"]:
        source = "rejected receipt"
    lines = [f"# Verification ({report['tier']})", "", f"Effective tier **{report['effective_tier']}**", "",
             f"Baseline `{baseline['commit_sha'] or 'none'}` ({source})", "",
             f"Eliminated duplicates **{report['eliminated_duplicates']}**", "",
             f"Fallback **{'yes' if report['fallback_triggered'] else 'no'}**"]
    if "jobs" in report:
        lines.extend(("", f"Worker limit **{report['jobs']}**"))
    if "status" in report:
        lines.extend(("", f"Result **{report['status']}**"))
    if report["effective_tier"] != "full" and not baseline["trusted"]:
        comparison = baseline.get("ref") or baseline["source"]
        lines.extend(("", "Advisory comparison without a trusted full-gate baseline receipt. "
                           f"Omitted checks assume no relevant changes since `{comparison}`."))
    if note := report.get("dev_scope_note"):
        lines.extend(("", note))
    if report["effective_tier"] == "full" and (excluded := report["optional_verifiers_excluded"]):
        lines.extend(("", f"{excluded} optional phase verifiers excluded. Use `--include-verifiers` to request them."))
    if note := report.get("baseline_note"):
        lines.extend(("", note))
    groups = (
        ("Fallback reasons", report["fallback_reasons"]),
        ("Changed files", [f"`{path}`" for path in report["changed_files"]]),
        ("Lean reverse closure", [f"`{module}`" for module in report["lean_reverse_closure"]]),
        ("Would execute", [f"`{item['check_id']}`" for item in report.get("would_execute", [])]),
        ("Executed", [f"`{item['check_id']}` {item['status']} ({item['seconds']:.3f}s)"
                      + (f" — {item['error']}" if "error" in item else "") for item in report["executed"]]),
        ("Reused receipts", [f"`{item['check_id']}` `{item['key_prefix']}` from "
                             f"`{item['baseline'] or 'none'}` at {item['timestamp_utc']}"
                             for item in report["reused_receipts"]]),
        ("Skipped", _skipped_summary(report["skipped"])),
        ("Errors", report.get("errors", [])),
    )
    for heading, group in groups:
        if group:
            count = len(report["skipped"]) if heading == "Skipped" else len(group)
            lines.extend(("", f"## {heading} ({count})", "", *(f"- {item}" for item in group)))
    lines.extend(("", timing_markdown(report["timing"])))
    return "\n".join(lines)


def timing_markdown(timing: dict) -> str:
    lines = ["## Timings", ""]
    for name, stage in timing.items():
        if "seconds" in stage:
            lines.append(f"- {name} {stage['seconds']:.3f}s ({stage['milliseconds']:.1f}ms)")
    for name, stage in timing.get("stages", {}).items():
        lines.append(f"- {name} ({stage['count']} checks) {stage['wall']['seconds']:.3f}s elapsed, "
                     f"{stage['total_check_time']['seconds']:.3f}s in checks")
    if timing.get("checks"):
        lines.extend(("", "### Per check", ""))
        for check in timing["checks"]:
            lines.append(f"- `{check['check_id']}` {check['seconds']:.3f}s ({check['milliseconds']:.1f}ms)")
    return "\n".join(lines) + "\n"


def write_report(path: Path | None, data: dict, render) -> None:
    if path is None:
        return
    if path.suffix.lower() in {".md", ".markdown"}:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(data), encoding="utf-8")
    else:
        write_json(path, data)


def progress(check_id, result):
    status = "FAIL" if result.error else "PASS"
    print(f"{status} {check_id} ({result.timing()['seconds']:.3f}s)", file=sys.stderr, flush=True)
    if result.error:
        print(result.error, result.output[-6000:], sep="\n", file=sys.stderr, flush=True)


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "manifest":
            manifest = RepositoryGraph(ROOT).manifest()
            if args.out:
                write_json(args.out, manifest)
                print(json.dumps({**manifest["summary"], "manifest_sha256": manifest["manifest_sha256"]}, indent=2))
            else:
                print(json.dumps(manifest, indent=2))
            return 0
        store = ReceiptStore(args.cache_dir.resolve())
        if args.command == "cache-status":
            print(json.dumps({"cache_dir": str(store.path), "receipt_files": sum(
                1 for _ in (store.path / "receipts").glob("*/*.json")), "baseline": store.baseline()}, indent=2))
            return 0
        if args.command == "cache-clear":
            store.clear()
            print(f"Cleared verification receipts and baselines in {store.path}")
            return 0

        started = perf_counter()
        graph = RepositoryGraph(ROOT)
        graph_time = perf_counter()
        fingerprints = Fingerprints(ROOT)
        fingerprint_time = perf_counter()
        plan = create_plan(graph, fingerprints, store, tier=args.tier, base=args.base, changed_files=args.changed_files,
                           no_cache=args.no_cache, include_verifiers=args.include_verifiers,
                           require_external=args.require_external, max_baseline_age_days=args.max_baseline_age_days)
        plan.timing = {"dependency_graph": duration(graph_time - started),
                       "fingerprints": duration(fingerprint_time - graph_time),
                       "planning": duration(perf_counter() - fingerprint_time)}
        if args.command == "plan" or args.dry_run:
            report = plan.report(dry_run=True)
        else:
            report = execute_plan(graph, fingerprints, store, plan, args.jobs, progress=progress)
        report["timing"]["total"] = duration(perf_counter() - started)
        write_report(getattr(args, "report_out", None), report, markdown)
        write_report(getattr(args, "timing_out", None), report["timing"], timing_markdown)
        print(json.dumps(report, indent=2) if args.json else markdown(report))
        return int(report.get("status") == "fail")
    except (OSError, ValueError, SyntaxError) as error:
        print(f"verification: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
