"""Exercise the two Phase 64 helper programs without any external checkout.

The fixture contains the declaration/axiom pairs reported by the pinned external
build. Checking this output is distinct from running that build again. See
scripts/phase64_lean_compositions/abc_composition/README.md for the latter.
"""
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
DIRECTORY = ROOT / "scripts/phase64_lean_compositions/abc_composition"
FIXTURE = Path(__file__).with_name("phase64_abc.json")


def invoke(work, name, *args, reject=None):
    result = subprocess.run([sys.executable, "-I", "-B", *(["-O"] if sys.flags.optimize else []),
                             DIRECTORY / name, *args], cwd=work, capture_output=True, text=True,
                            timeout=60)
    if reject:
        if result.returncode == 0 or reject not in result.stdout + result.stderr:
            raise ValueError(f"missing rejection of {reject}")
    elif result.returncode or result.stderr:
        raise ValueError(f"{name} failed: {result.stderr[:300]}")
    return result.stdout


def audit(work):
    records = json.loads(FIXTURE.read_text("utf-8"))
    driver = (DIRECTORY / "Phase64AbcComposition.lean").read_text("utf-8")
    names = re.findall(r"^#print axioms (\S+)", driver, re.MULTILINE)
    if len(names) != 28 or names != [row[0] for row in records]:
        raise ValueError("declaration order differs from the pinned driver")
    lines = [f"'{n}' depends on axioms: [{', '.join(ax)}]\n" for n, ax in records]
    report = work / "report.txt"
    report.write_text("".join(lines), encoding="utf-8")
    print(invoke(work, "check_axioms.py", report).strip())
    for wrong, reason in ((lines[:-1], "MISSING DECLARATIONS"),
                          (lines + lines[:1], "DUPLICATE DECLARATIONS"),
                          ([lines[0].replace("]", ", bogus]")] + lines[1:], "UNEXPECTED AXIOM")):
        report.write_text("".join(wrong), encoding="utf-8")
        invoke(work, "check_axioms.py", report, reject=reason)


def closure(work):
    # Use relative roots so Make syntax does not depend on the user's directory.
    # The test exercises a real nontrivial import closure from this repository.
    src = work / "src" / "NormalityChecker"
    src.mkdir(parents=True)
    for module in (ROOT / "NormalityChecker").rglob("*.lean"):
        target = src / module.relative_to(ROOT / "NormalityChecker")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(module.read_bytes())
    entry = "NormalityChecker.Phase77Original"
    invoke(work, "closure_makefile.py", "src", entry, "out")
    lines = (work / "out/Makefile").read_text("utf-8").splitlines()
    prefix = "out/NormalityChecker/"
    targets = [prefix + name + ".olean" for name in ("Phase77Score", "Phase77Tag", "Phase75Normal")]
    top = prefix + "Phase77Original.olean"
    if lines[0] != "all: " + top:
        raise ValueError("incorrect closure target")
    rule = next(line for line in lines if line.startswith(top + ":"))
    if not set(targets) <= set(rule.split()) or not any(
            line.startswith(prefix + "Phase75Gram.olean:") for line in lines):
        raise ValueError("closure missing direct or transitive inputs")
    invoke(work, "closure_makefile.py", "src", entry, "bad path", reject="unsupported")
    print("Phase 64 closure generator checked on the integrated logarithm dependency graph.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("expected one helper path")
    helper = (ROOT / sys.argv[1]).resolve()
    action = {DIRECTORY / "check_axioms.py": audit,
              DIRECTORY / "closure_makefile.py": closure}[helper]
    with tempfile.TemporaryDirectory() as tmp:
        action(Path(tmp))
