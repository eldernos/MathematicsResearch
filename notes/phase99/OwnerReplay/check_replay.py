"""Replay a reviewed set of types from a pinned, isolated Git snapshot (Linux)."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path("notes/phase99/OwnerReplay")
CONSUMER = HERE / "OwnerReplay.lean"
STRICT = ["lake", "env", "lean", "-DwarningAsError=true"]
MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
TOOLCHAIN = "leanprover/lean4:v4.36.0"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
# Review locks cover the translations and holds as well as the independent formulas.
MANIFEST_SHA = "abb828be0b9a4bf32a5efe244764e7cec3f56c1b158c8d30e600f93071862061"
CONSUMER_SHA = "acdf404cca54f04f9f4c297ebfd9faab11782b296ca47a5a0f2fd7cbe527e111"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def capture(args, cwd=None):
    proc = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8")
    require(proc.returncode == 0, f"{shlex.join(args)} failed\n{proc.stdout[-2000:]}")
    return proc.stdout.strip()


def git(*args, cwd=None):
    return capture(["git", *args], cwd)


def preflight(expected):
    require(Path(git("rev-parse", "--show-toplevel")).resolve() == Path.cwd() and
            Path(__file__).resolve() == Path.cwd() / HERE / "check_replay.py",
            "run from the root of this checkout")
    require(re.fullmatch("[0-9a-f]{40}", expected) and git("rev-parse", "HEAD") == expected,
            "revision mismatch")
    dirty = git("status", "--porcelain=v1", "--untracked-files=all", "--ignore-submodules=none")
    require(not dirty, f"dirty checkout\n{dirty[:500]}")
    ignored = git("ls-files", "--others", "--ignored", "--exclude-standard", "--",
                  "NormalityChecker", str(HERE), "lakefile.*", "lean-toolchain", "lake-manifest.json")
    require(not ignored, f"ignored replay inputs\n{ignored[:500]}")
    require(Path("lean-toolchain").read_text().strip() == TOOLCHAIN, "wrong toolchain pin")
    packages = json.loads(Path("lake-manifest.json").read_bytes())["packages"]
    require([p["rev"] for p in packages if p["name"] == "mathlib"] == [MATHLIB],
            "wrong Mathlib pin")
    return git("rev-parse", "HEAD^{tree}")


def manifest(path):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == MANIFEST_SHA, "manifest integrity mismatch")
    doc = json.loads(data)
    source = CONSUMER.read_bytes()
    require(hashlib.sha256(source).hexdigest() == CONSUMER_SHA, "consumer integrity mismatch")
    pairs = [(h["id"], h["lean_declaration"]) for h in doc["headlines"]]
    require(pairs == re.findall(r'^replay "([^"]+)" (\S+) :', source.decode(), re.M)
            and len(set(dict(pairs))) == len(pairs), "headline list differs from consumer")
    return doc


def record_output(report, output, work):
    rows = [json.loads(s[6:]) for s in output.splitlines() if s.startswith("CLAIM ")]
    modules = [s[7:] for s in output.splitlines() if s.startswith("MODULE ")]
    built = {p.relative_to(work / ".lake/build/lib/lean").with_suffix("").as_posix().replace("/", ".")
             for p in (work / ".lake/build/lib/lean/NormalityChecker").rglob("*.olean")}
    require(built and built == set(modules) and len(modules) == len(built),
            f"compiled/imported project closure mismatch {built.symmetric_difference(modules)}")
    for h, row in zip(report["headlines"], rows, strict=True):
        require(all(h[k] == row[k] for k in ("id", "lean_declaration")), "claim order or target mismatch")
        require(row["module"] in built and set(row["axioms"]) <= ALLOWED, "bad module or axioms")
        source = Path(*row["module"].split(".")).with_suffix(".lean")
        lines = (work / source).read_text().splitlines()
        require(1 <= row["line"] <= len(lines) and
                h["lean_declaration"].split(".")[-1] in lines[row["line"] - 1],
                "source location mismatch for " + h["id"])
        h.update(row, source=str(source), type_comparison="PASS (definitional equality)")
    return modules


def run_logged(args, work, log):
    start = time.monotonic()
    with log.open("w") as f:
        rc = subprocess.run(args, cwd=work, stdout=f, stderr=subprocess.STDOUT).returncode
    elapsed = round(time.monotonic() - start, 3)
    require(rc == 0, f"{shlex.join(args)} exited {rc}\n{log.read_text()[-1800:]}")
    return elapsed


def kernel(work, out, modules):
    def replay(m):
        log = out / (m + ".log")
        seconds = run_logged(["lake", "env", "leanchecker", "-v", m], work, log)
        require(f"replaying {m}" in log.read_text().splitlines(), "missing replay evidence for " + m)
        return m, seconds

    # A single module per process, even when independent processes overlap.
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(pool.map(replay, modules))


def negative(work, tmp, results):
    source = (work / CONSUMER).read_text()

    def reject(name, cmd, diagnostic):
        proc = subprocess.run(cmd, cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, encoding="utf-8")
        require(proc.returncode > 0 and diagnostic in proc.stdout,
                f"{name} did not fail as intended ({proc.returncode})\n{proc.stdout[-1200:]}")
        results[name] = {"exit": proc.returncode, "diagnostic": diagnostic}
        print(f"REJECTED {name} (exit {proc.returncode})", flush=True)

    def change(s, old, new):
        require(s.count(old) == 1, "fixture anchor changed: " + old)
        return s.replace(old, new)

    wrong_order = change(source, "    ∀ L : ℕ → ℕ,", "    full μ fun x => ∀ L : ℕ → ℕ,")
    wrong_order = change(wrong_order, "    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,\n      rate ε",
                         "    ∀ ε ∈ Set.Ioo (0 : ℝ) 1,\n      rate ε")
    variants = {
        "inequality": change(source, "1 / 2 < starDiscrepancy b x N", "1 / 2 ≤ starDiscrepancy b x N"),
        "hypothesis": change(source, "3 ≤ N → ∃ b", "∃ b"),
        "clock": change(source, "binaryRateA ε < C →", "C < binaryRateA ε →"),
        "quantifiers": wrong_order,
        "surrogate": change(source, "1 / 2 < radixDiscrepancy b x N", "AcceptsTwoGap N b x"),
        "axiom": source + """
axiom fake_ax : False
theorem tainted : False := fake_ax
run_cmd OwnerReplay.audit "fixture" `tainted
""",
    }
    for name, variant in variants.items():
        path = tmp / (name + ".lean")
        path.write_text(variant)
        reject(name, [*STRICT, str(path)], "Unauthorized axiom fake_ax" if name == "axiom"
               else "Type mismatch")
    for name in ["promotion", "omission", "swap"]:
        doc = json.loads((work / HERE / "manifest.json").read_bytes())
        rows = doc["headlines"]
        if name == "promotion":
            rows.append(dict(rows[0], id="paper", title="GF-697 bit complexity"))
        elif name == "omission":
            rows.pop(0)
        else:
            a, b = rows[:2]
            a["lean_declaration"], b["lean_declaration"] = b["lean_declaration"], a["lean_declaration"]
        path = tmp / (name + ".json")
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        reject(name, [sys.executable, "-I", "-B", "-c",
                      "import runpy,sys,pathlib; runpy.run_path(sys.argv[1])['manifest'](pathlib.Path(sys.argv[2]))",
                      str(HERE / "check_replay.py"), str(path)], "manifest integrity mismatch")
    reject("stale-pin", ["bash", "scripts/owner_replay.sh", "--expected-rev", "0" * 40],
           "revision mismatch")


def verify(report, out, tmp, fixtures):
    meta = report["metadata"]
    work = tmp / "checkout"
    times = report["seconds"]
    start = time.monotonic()
    capture(["git", "clone", "-q", "--shared", "--no-checkout", ".", str(work)])
    git("checkout", "-q", "--detach", meta["git_rev"], cwd=work)
    require(git("rev-parse", "HEAD^{tree}", cwd=work) == meta["git_tree"], "snapshot differs")
    require(not (work / ".lake").exists(), "snapshot contains Lake artifacts")
    times["checkout"] = round(time.monotonic() - start, 3)
    start = time.monotonic()
    cache = Path(".lake/packages")
    if (cache / "mathlib/.lake/build/lib/lean/Mathlib").is_dir():
        meta["dependencies"] = "private copy of cached packages"
        shutil.copytree(cache, work / cache, symlinks=True)
    else:
        meta["dependencies"] = "cold checkout, lake exe cache get"
        run_logged(["lake", "exe", "cache", "get"], work, out / "cache.log")
    mathlib = work / cache / "mathlib"
    require(git("rev-parse", "HEAD", cwd=mathlib) == MATHLIB and
            not git("status", "--porcelain", cwd=mathlib), "dirty or wrong Mathlib checkout")
    times["dependencies"] = round(time.monotonic() - start, 3)
    meta["lean"] = capture(["lake", "env", "lean", "--version"], work)
    require("Lean (version 4.36.0," in meta["lean"], "wrong active Lean")
    roots = re.findall(r"^import (NormalityChecker\.\w+)$", (work / CONSUMER).read_text(), re.M)
    require(roots and not (work / ".lake/build/lib/lean/NormalityChecker").exists(),
            "expected fresh project build")
    build = ["lake", "build", "--wfail", *roots]
    meta["build"] = shlex.join(build)
    print("Building fresh project modules using " + meta["dependencies"], flush=True)
    times["project_build"] = run_logged(build, work, out / "build.log")
    times["consumer"] = run_logged([*STRICT, str(CONSUMER)], work, out / "consumer.log")
    modules = record_output(report, (out / "consumer.log").read_text(), work)
    print(f"Replaying {len(modules)} project modules individually", flush=True)
    start = time.monotonic()
    report["kernel_seconds"] = kernel(work, out, modules)
    times["kernel"] = round(time.monotonic() - start, 3)
    for h in report["headlines"]:
        h["status"] = "PASS"
    if fixtures:
        start = time.monotonic()
        negative(work, tmp, report["negative_fixtures"])
        times["fixtures"] = round(time.monotonic() - start, 3)
    require(not git("status", "--porcelain", cwd=work), "scratch project inputs changed")
    preflight(meta["git_rev"])


def publish(report, out):
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    meta = report["metadata"]
    lines = ["Selected formal claims only — " + report["overall_status"],
             f"Commit {meta['git_rev']}  tree {meta['git_tree']}",
             "Trusted binaries and inputs — " + meta["trusted"],
             meta.get("dependencies", "Dependencies unchecked"),
             "Seconds " + json.dumps(report["seconds"]),
             f"Project modules replayed individually — {len(report.get('kernel_seconds', {}))}",
             report["notation"], "", "Unverified scope and holds", *report["unverified_scope"], ""]
    if "error" in report:
        lines.append(report["error"])
    for h in report["headlines"]:
        lines.extend([f"{h['status']} {h['id']} [{h['epistemic_label']}] {h['title']}",
                      h["lean_declaration"], f"{h.get('source', 'unresolved')}:{h.get('line', '?')}",
                      "Assumptions — " + h["assumptions"], "Boundary — " + h["proof_boundary"],
                      "Type — " + h["type_comparison"], "Axioms — " + str(h.get("axioms", "unchecked")),
                      h["test_command"], ""])
    lines.extend(f"Rejected {name} (exit {r['exit']})" for name, r in report["negative_fixtures"].items())
    text = "\n".join(lines) + "\n"
    (out / "report.txt").write_text(text)
    print(text, f"Reports in {out}", sep="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    pin = parser.add_mutually_exclusive_group(required=True)
    pin.add_argument("--expected-rev")
    pin.add_argument("--receipt-mode", type=Path, metavar="REPORT.json")
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--run-negative-fixtures", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    expected = args.expected_rev
    if args.receipt_mode:
        prior = json.loads(args.receipt_mode.read_bytes())
        require(prior["overall_status"] == "PASS", "receipt was not successful")
        expected = prior["metadata"]["git_rev"]
    tree = preflight(expected)
    if args.receipt_mode:
        require(prior["metadata"]["git_tree"] == tree, "receipt tree mismatch")
    report = manifest(HERE / "manifest.json")
    out = (args.out_dir or Path(f"/tmp/owner-replay-{expected[:10]}-{os.getpid()}")).resolve()
    for root in [Path.cwd(), Path(git("rev-parse", "--absolute-git-dir")).resolve(),
                 Path(git("rev-parse", "--git-common-dir")).resolve()]:
        require(not out.is_relative_to(root), "output must be outside the repository")
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    print(f"Logs in {out}", flush=True)
    report.update(overall_status="FAIL", seconds={}, negative_fixtures={}, metadata={
        "git_rev": expected, "git_tree": tree, "mathlib": MATHLIB, "toolchain": TOOLCHAIN,
        "trusted": "lean, lake, leanchecker, python3, git, bash, toolchain and dependency binaries"})
    for h in report["headlines"]:
        h.update(status="FAIL", type_comparison="unchecked", test_command=shlex.join([*STRICT, str(CONSUMER)]))
    try:
        with tempfile.TemporaryDirectory(dir=out, prefix="scratch-") as temp:
            verify(report, out, Path(temp), args.run_negative_fixtures)
        report["overall_status"] = "PASS"
    except Exception as error:
        report["error"] = str(error)
        raise
    finally:
        report["seconds"]["total"] = round(time.monotonic() - start, 3)
        publish(report, out)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Owner replay FAIL — {exc}")
