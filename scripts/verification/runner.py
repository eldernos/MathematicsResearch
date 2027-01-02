"""Execute a verification DAG and publish receipts only for successful checks."""

from __future__ import annotations

from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import nullcontext
from dataclasses import dataclass
import os
import re
import signal
import subprocess
import sys
import tempfile
from time import perf_counter

from .cache import git, git_commit
from .planner import BUILD, TEMP_OUTPUT, Check


ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
_FORBIDDEN = re.compile(r"\b(?:sorryAx|ofReduceBool|trustCompiler)\b")
_AXIOM_LIST = re.compile(r"^[^\r\n]*?(?P<prefix>depends on (?:unexpected )?axioms:? |: )"
                         r"\[(?P<names>[^\[\]]*)\][ \t]*$", re.MULTILINE)
_USE_PROCESS_GROUPS = os.name == "posix"


def validate_axiom_output(output: str, *, mode: str | None = None) -> None:
    if match := _FORBIDDEN.search(output):
        raise ValueError(f"forbidden axiom in Lean audit output: {match[0]}")
    messages = re.sub(r"^.*?:\d+:\d+: info: ", "", output, flags=re.MULTILINE)
    public = re.search(r"^Auditing (\d+) public declarations\.$", messages, re.MULTILINE)
    private = re.search(r"^Auditing (\d+) private or internal ArithmeticOptimization declarations\.$",
                        messages, re.MULTILINE)
    extra_private = re.findall(
        r"^[A-Za-z0-9_]+ has \d+ public declarations and (\d+) private or internal declarations\.$",
        messages,
        re.MULTILINE,
    )
    swept = 0
    parsed_dependencies = 0
    for match in _AXIOM_LIST.finditer(messages):
        if match["prefix"].startswith("depends on "):
            parsed_dependencies += 1
        names = {axiom.strip() for axiom in match["names"].split(",") if axiom.strip()}
        if unexpected := names - ALLOWED_AXIOMS:
            raise ValueError(f"unexpected axioms in Lean audit output: {', '.join(sorted(unexpected))}")
        if private and match.start() >= private.end() and match["prefix"] == ": ":
            swept += 1
    if parsed_dependencies != messages.count("depends on"):
        raise ValueError("unparsed 'depends on' line in Lean audit output")
    if mode == "axioms-full":
        integrated = re.findall(
            r"^Phases 73–105: (\d+) declarations including generated names\.$", messages, re.MULTILINE)
        modules = re.findall(
            r"^Checked (\d+) declarations in (NormalityChecker\.Phase(?:7[3-9]|8[0-9]|9[0-9]|10[012345])\w+)\.$",
            messages, re.MULTILINE)
        if (len(integrated) != 1 or len(modules) != 202 or
                len({name for _, name in modules}) != 202 or
                any(int(count) == 0 for count, _ in modules) or
                sum(int(count) for count, _ in modules) != int(integrated[0])):
            raise ValueError("incomplete Phase 73–105 module audit")
        expected = (
            int(public[1]) + int(private[1]) + sum(int(count) for count in extra_private)
            if public and private and int(public[1])
            else None
        )
        if swept != expected:
            raise ValueError(f"full axiom audit did not report a complete sweep (expected={expected}, found={swept})")
    if mode == "axioms-targeted":
        counts = re.findall(r"^Verification audited (\d+) of (\d+) declarations\.$", messages, re.MULTILINE)
        if len(counts) != 1 or not int(counts[0][0]) or int(counts[0][0]) != int(counts[0][1]):
            raise ValueError("targeted axiom audit did not report a complete, nonempty sweep")


def duration(seconds: float) -> dict:
    return {"seconds": round(seconds, 6), "milliseconds": round(seconds * 1000, 3)}


@dataclass
class Result:
    start: float
    finish: float
    error: str | None = None
    output: str = ""

    def timing(self):
        return duration(self.finish - self.start)


def _run_command(command, cwd, check):
    options = {"cwd": cwd, "env": {**os.environ, **dict(check.env)}, "encoding": "utf-8", "errors": "replace"}
    if not _USE_PROCESS_GROUPS:
        return subprocess.run(command, input=check.stdin, capture_output=True, timeout=check.timeout, **options)

    # Lake and the manuscript scripts can launch children of their own.
    with subprocess.Popen(command, stdin=subprocess.PIPE if check.stdin is not None else None,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
                          **options) as process:
        try:
            stdout, stderr = process.communicate(check.stdin, timeout=check.timeout)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            raise
    return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)


def execute_check(graph, check: Check) -> Result:
    start = perf_counter()
    output = ""
    try:
        if check.kind == "coverage":
            if graph.stray:
                raise ValueError("Lean modules are not imported by NormalityChecker.lean: "
                                 + ", ".join(sorted(graph.stray)))
        else:
            command = [sys.executable if index == 0 and item == "python" else item
                       for index, item in enumerate(check.command)]
            context = tempfile.TemporaryDirectory(prefix="verification-site-") if TEMP_OUTPUT in command else nullcontext()
            with context as temporary:
                command = [temporary if item == TEMP_OUTPUT else item for item in command]
                result = _run_command(command, graph.root / check.cwd, check)
                output = result.stdout + result.stderr
                if result.returncode:
                    raise ValueError(f"command exited with status {result.returncode}")
                if check.kind.startswith("axioms-"):
                    validate_axiom_output(output, mode=check.kind)
    except subprocess.TimeoutExpired as error:
        output = "".join(part.decode("utf-8", errors="replace") if isinstance(part, bytes) else part
                         for part in (error.stdout, error.stderr) if part)
        return Result(start, perf_counter(), f"command timed out after {check.timeout}s", output)
    except (OSError, ValueError) as error:
        return Result(start, perf_counter(), str(error), output)
    return Result(start, perf_counter(), output=output)


def execute_plan(graph, fingerprints, store, plan, jobs: int, *, progress=None) -> dict:
    start = perf_counter()
    report = plan.report(dry_run=False)
    report["baselines_written"] = False
    report["jobs"] = jobs
    report["errors"] = [f"{item['check_id']}: {item['reason']}" for item in plan.skipped if item.get("required")]
    initial_head = git_commit(graph.root, "HEAD")
    initial_status = git(graph.root, "status", "--porcelain=v1", "-z", "--untracked-files=all") if initial_head else None
    passed = {check_id for check_id, entry in plan.entries.items() if entry.receipt}
    failed = set()
    results = {}
    pending = {check_id: entry for check_id, entry in plan.entries.items() if check_id not in passed}
    running = {}

    def priority(check_id):
        check = pending[check_id].check
        return ((0 if check.exclusive or check_id == BUILD else 1 if check.kind in {"coverage", "unittest"}
                 else 3 if check.kind == "replay" else 2), check_id)

    with ThreadPoolExecutor(max_workers=jobs) as executor:
        while pending or running:
            remaining = len(pending)
            exclusive_running = any(plan.entries[check_id].check.exclusive for check_id in running.values())
            candidates = [] if exclusive_running else sorted(pending, key=priority)
            for check_id in candidates:
                entry = pending[check_id]
                requires = set(entry.check.requires)
                if blocked := requires & failed:
                    failed.add(check_id)
                    del pending[check_id]
                    report["skipped"].append({"check_id": check_id, "reason": "failed prerequisite: "
                                              + ", ".join(sorted(blocked))})
                elif requires <= passed and len(running) < jobs:
                    if entry.check.exclusive and running:
                        break  # Drain other work before starting an exclusive check.
                    del pending[check_id]
                    running[executor.submit(execute_check, graph, entry.check)] = check_id
                    if entry.check.exclusive:
                        break
            if not running and pending and len(pending) == remaining:
                raise ValueError("verification plan has a cycle or a missing prerequisite")
            if not running:
                continue
            done, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in done:
                check_id = running.pop(future)
                result = future.result()
                results[check_id] = result
                (failed if result.error else passed).add(check_id)
                if progress:
                    progress(check_id, result)

    receipt_start = perf_counter()
    try:
        inputs_stable = not results or (fingerprints.unchanged() and graph.same_inventory())
    except (OSError, SyntaxError, ValueError):
        inputs_stable = False
    if not inputs_stable:
        report["errors"].append("Verification inputs changed during execution. No receipts were written.")
    elif results:
        baseline_commit = plan.baseline["commit_sha"]
        for check_id, result in results.items():
            if not result.error:
                entry = plan.entries[check_id]
                store.put(check_id, entry.key, entry.payload, baseline_commit, result.timing())
        if not failed and not report["errors"] and plan.tier == "full":
            if (initial_head and initial_status == "" and git_commit(graph.root, "HEAD") == initial_head
                    and git(graph.root, "status", "--porcelain=v1", "-z", "--untracked-files=all") == ""):
                tree = git(graph.root, "rev-parse", f"{initial_head}^{{tree}}").strip()
                report["baseline_written"] = store.put_baseline(initial_head, tree, fingerprints,
                                                               {key: entry.key for key, entry in plan.entries.items()})
                report["baselines_written"] = True
            else:
                report["baseline_note"] = "A trusted baseline requires an unchanged, clean Git worktree."

    stages = {}
    for check_id, result in sorted(results.items()):
        entry = plan.entries[check_id]
        stage = stages.setdefault(entry.check.kind, [])
        stage.append(result)
        record = {"check_id": check_id, "kind": entry.check.kind, "cache_key": entry.key,
                  "status": "fail" if result.error else "pass", **result.timing()}
        if result.error:
            record["error"] = result.error
            record["output_tail"] = result.output[-6000:]
        report["executed"].append(record)
    report["status"] = "fail" if failed or report["errors"] else "pass"
    report["timing"].update({"execution": duration(receipt_start - start), "receipts": duration(perf_counter() - receipt_start),
                             "stages": {kind: {"count": len(checks),
                                               "wall": duration(max(c.finish for c in checks) - min(c.start for c in checks)),
                                               "total_check_time": duration(sum(c.finish - c.start for c in checks))}
                                        for kind, checks in sorted(stages.items())},
                             "checks": report["executed"]})
    return report
