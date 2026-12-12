"""Validate the replay inputs and Lean's axiom reports."""

import json
from pathlib import Path
import re
import subprocess
import sys


def package_paths(root, mathlib_pin):
    manifest = json.loads((root / "lake-manifest.json").read_text(encoding="utf-8"))
    packages = manifest["packages"]
    mathlib = next(package for package in packages if package["name"] == "mathlib")
    if mathlib["rev"] != mathlib_pin:
        sys.exit(f"Wrong Mathlib pin in {root / 'lake-manifest.json'}")

    build_paths = [root / ".lake/build/lib/lean"]
    for package in packages:
        if package["type"] == "path":
            checkout = root / package["dir"]
        else:
            checkout = root / manifest["packagesDir"] / package["name"]
            head = subprocess.check_output(
                ["git", "-C", checkout, "rev-parse", "HEAD"], text=True
            ).strip()
            if head != package["rev"]:
                sys.exit(f"Wrong dependency revision in {checkout}")
            if subprocess.run(["git", "-C", checkout, "diff", "--quiet", "HEAD", "--"]).returncode:
                sys.exit(f"Tracked dependency changes in {checkout}")
        lib = checkout / ".lake/build/lib/lean"
        if lib.is_dir():
            build_paths.append(lib)

    return build_paths, packages


def paths(root, mathlib_pin, normality=None):
    build_paths, packages = package_paths(root, mathlib_pin)
    if normality:
        normality_paths, normality_packages = package_paths(normality, mathlib_pin)
        # Both 4.36.0 roots share one set of compiled Mathlib dependencies.
        if {p["name"]: p["rev"] for p in packages} != {
            p["name"]: p["rev"] for p in normality_packages
        }:
            sys.exit("Yu and NormalityChecker resolve different dependency revisions")
        build_paths.insert(1, normality_paths[0])

    for path in build_paths:
        if not path.is_dir():
            sys.exit(f"Missing build output in {path}")
        if ":" in str(path):
            sys.exit(f"Lean search paths cannot contain colons: {path}")
    print(":".join(map(str, build_paths)))


def definition(source, name):
    match = re.search(rf"^(?:noncomputable )?def {name}\b[^\n]*(?:\n[^\n]+)*",
                      source, re.MULTILINE)
    if match is None:
        sys.exit(f"Missing definition: {name}")
    return match[0]


def compare_definitions(normality, driver):
    source = driver.read_text(encoding="utf-8")
    for file, names in (
        ("Basic.lean", ("shift", "frequency")),
        ("BinaryDiscrepancy.lean", ("radixDiscrepancy",)),
        ("SimpleNormalityKernel.lean", ("distInt",)),
        ("Phase56ClassicalRecurrence.lean", ("RadixHitWait",)),
        ("Phase60AllRadixDiscrepancy.lean", ("LogSmoothBound", "Base4LagHits")),
    ):
        original = (normality / "NormalityChecker" / file).read_text(encoding="utf-8")
        for name in names:
            if definition(original, name) != definition(source, name):
                sys.exit(f"Definition differs from {file}: {name}")
            print(f"Identical definition: {file} / {name}")


def check_axioms(driver, transcript):
    source = driver.read_text(encoding="utf-8")
    banned = r"\b(?:sorry|admit|axiom|native_decide|ofReduceBool|sorryAx)\b"
    if re.search(banned, source):
        sys.exit(f"Unexpected proof token in {driver}")
    expected = re.findall(r"^#print axioms (\S+)$", source, re.MULTILINE)
    reported = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]",
                          transcript.read_text(encoding="utf-8"))
    allowed = ["propext", "Classical.choice", "Quot.sound"]
    if not expected or len(reported) != len(expected):
        sys.exit(f"Missing or unexpected axiom report in {transcript}")
    for target, (name, dependencies) in zip(expected, reported):
        if name != target and not name.endswith("." + target):
            sys.exit(f"Expected the axiom report for {target}, got {name}")
        if [axiom.strip() for axiom in dependencies.split(",")] != allowed:
            sys.exit(f"Unexpected axioms for {name}: {dependencies}")


action, *args = sys.argv[1:]
if action == "paths":
    root, pin, *normality = args
    paths(Path(root), pin, Path(normality[0]) if normality else None)
elif action == "definitions":
    compare_definitions(*map(Path, args))
elif action == "axioms":
    check_axioms(*map(Path, args))
else:
    sys.exit(f"Unknown action: {action}")
