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
import textwrap
import time

HERE = Path("notes/phase105/OwnerReplay")
CONSUMER = HERE / "OwnerReplay.lean"
MANIFEST = HERE / "manifest.json"
STRICT = ["lake", "env", "lean", "-DwarningAsError=true"]
MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
TOOLCHAIN = "leanprover/lean4:v4.36.0"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
# Review locks cover the translations and holds as well as the independent formulas.
MANIFEST_SHA = "d1e844e33aa388984618223208648372189ddaa6862d26c44705666e2101e6bd"
CONSUMER_SHA = "cb2717f45bcfbba9d47d447a04946d915ba80bd99bf1e3ac65255102ba0f8d2b"
HEADLINE_IDS = [f"H-{i:02}" for i in range(1, 130)]
CONTROL_IDS = ["C-01", "X-01", "X-02", "X-03"]
PREMISES = {"H-108": "countHits", "H-112": "radixDiscrepancy", "H-113": "radixDiscrepancy",
            "H-104": "NoSuccessInput", "H-54": "LowerInput", "H-55": "LowerInput", "H-56": "LowerInput",
            "H-24": "steer", "H-25": "steer", "H-29": "steer", "X-01": "SchanuelStatement"}
STATEMENT = re.compile(r'^replay "([^"]+)" (\S+?)(?:\.\{uFlag(?:,uSample)?\})? :([^\n]*(?:\n[ \t]+[^\n]+)*)', re.M)
DEFINITION = re.compile(r'^compare_(definition|proof) "([^"]+)" :([^\n]*(?:\n[ \t]+[^\n]+)*)', re.M)
SCOPE = "Selected formal claims including the coefficient-13 law at tolerance 1/2"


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
                  "NormalityChecker", str(HERE), "scripts/owner_replay.sh",
                  "lakefile.*", "lean-toolchain", "lake-manifest.json")
    require(not ignored, f"ignored replay inputs\n{ignored[:500]}")
    require(Path("lean-toolchain").read_text().strip() == TOOLCHAIN, "wrong toolchain pin")
    packages = json.loads(Path("lake-manifest.json").read_bytes())["packages"]
    require([p["rev"] for p in packages if p["name"] == "mathlib"] == [MATHLIB],
            "wrong Mathlib pin")
    return git("rev-parse", "HEAD^{tree}")


def claims(doc):
    return doc["headlines"] + doc["controls"]


def validate_statements(doc, source):
    require(doc["schema"] == 2, "wrong replay manifest schema")
    require([row["id"] for row in doc["headlines"]] == HEADLINE_IDS and
            [row["id"] for row in doc["controls"]] == CONTROL_IDS, "replay ID roster mismatch")
    statements = STATEMENT.findall(source)
    pairs = [(row["id"], row["lean_declaration"]) for row in claims(doc)]
    require(pairs == [(id, target) for id, target, _ in statements],
            "replay ID or declaration target differs from consumer")
    require(len({target for _, target in pairs}) == len(pairs), "duplicate replay declaration")
    for row, (_, _, formula) in zip(claims(doc), statements, strict=True):
        id = row["id"]
        expected = "Conditional" if id in PREMISES else "Kernel-verified"
        require(row["epistemic_label"] == expected, f"conditional label mismatch for {id}")
        if id in PREMISES:
            require(re.search(rf"\b{PREMISES[id]}\b", formula), f"missing conditional premise for {id}")
        if id in ("H-55", "H-56"):
            require("UpperInput" in formula, f"missing upper premise for {id}")
        row["formula"] = textwrap.dedent(formula.strip("\n")).strip()
    doc["definition_checks"] = [
        {"id": id, "formula": textwrap.dedent(formula.strip("\n")).strip(), "status": "unchecked",
         "method": "definitional equality" if kind == "definition" else "checked proof"}
        for kind, id, formula in DEFINITION.findall(source)
    ]
    require(doc["definition_checks"], "missing shared definition comparisons")


def validate_article_claims(doc):
    article = doc["article_claims"]
    require(article["unique_declarations"] == len(claims(doc)) and
            article["same_proposition"] == {"H-37": "H-36"} and
            article["distinct_propositions"] == len(claims(doc)) - len(article["same_proposition"]) and
            article["headlines"] == len(doc["headlines"]) and
            article["explicit_controls"] == CONTROL_IDS, "article map totals or controls mismatch")
    topics = set()
    covered = set()
    for group in article["groups"]:
        topic, ids = group["topic"], group["replay_ids"]
        require(topic and topic not in topics, f"empty or repeated article topic {topic!r}")
        require(ids and len(ids) == len(set(ids)), f"empty or duplicate replay IDs in article topic {topic!r}")
        for id in ids:
            require(id in HEADLINE_IDS, f"article map references unknown headline replay ID {id!r}")
        topics.add(topic)
        covered.update(ids)
    require(covered == set(HEADLINE_IDS), "article map does not cover all headlines")


def manifest(path=MANIFEST):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == MANIFEST_SHA, "manifest integrity mismatch")
    source = CONSUMER.read_bytes()
    require(hashlib.sha256(source).hexdigest() == CONSUMER_SHA, "consumer integrity mismatch")
    doc = json.loads(data)
    validate_statements(doc, source.decode("utf-8"))
    validate_article_claims(doc)
    return doc


def record_output(report, output, work):
    rows = [json.loads(s[6:]) for s in output.splitlines() if s.startswith("CLAIM ")]
    modules = [s[7:] for s in output.splitlines() if s.startswith("MODULE ")]
    built = {p.relative_to(work / ".lake/build/lib/lean").with_suffix("").as_posix().replace("/", ".")
             for p in (work / ".lake/build/lib/lean/NormalityChecker").rglob("*.olean")}
    require(built and built == set(modules) and len(modules) == len(built),
            f"compiled/imported project closure mismatch {built.symmetric_difference(modules)}")
    definitions = [s[11:] for s in output.splitlines() if s.startswith("DEFINITION ")]
    require(definitions == [d["id"] for d in report["definition_checks"]] and
            len(definitions) == len(set(definitions)), "shared definition comparisons differ from consumer")
    for definition in report["definition_checks"]:
        definition["status"] = f"PASS ({definition['method']})"
    require(len(rows) == len(claims(report)), "missing or extra claim output")
    for h, row in zip(claims(report), rows, strict=True):
        require(all(h[k] == row[k] for k in ("id", "lean_declaration")), "claim order or target mismatch")
        require(row["module"] in built and set(row["axioms"]) <= ALLOWED, "bad module or axioms")
        if h["id"] in HEADLINE_IDS[48:53]:
            require(row["module"] == ("NormalityChecker.Phase101QuarticData" if h["id"] == "H-53" else "NormalityChecker.Phase101QuarticClosure"),
                    "unexpected Phase 101 source module for " + h["id"])
        source = Path(*row["module"].split(".")).with_suffix(".lean")
        lines = (work / source).read_text(encoding="utf-8").splitlines()
        require(1 <= row["line"] <= len(lines) and
                h["lean_declaration"].split(".")[-1] in lines[row["line"] - 1],
                "source location mismatch for " + h["id"])
        h.update(row, source=str(source), type_comparison="PASS (definitional equality)")
    return modules


def run_logged(args, work, log):
    start = time.monotonic()
    with log.open("w", encoding="utf-8") as f:
        rc = subprocess.run(args, cwd=work, stdout=f, stderr=subprocess.STDOUT).returncode
    elapsed = round(time.monotonic() - start, 3)
    require(rc == 0, f"{shlex.join(args)} exited {rc}\n{log.read_text(encoding='utf-8')[-1800:]}")
    return elapsed


def kernel(work, out, modules):
    def replay(m):
        log = out / (m + ".log")
        seconds = run_logged(["lake", "env", "leanchecker", "-v", m], work, log)
        require(f"replaying {m}" in log.read_text(encoding="utf-8").splitlines(),
                "missing replay evidence for " + m)
        return m, seconds

    # A single module per process, even when independent processes overlap.
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(pool.map(replay, modules))


def negative_flags(source, work, tmp, out, results):
    # Each block is an independent command with its own line interval. Share the
    # expensive imports, but require one intended Lean error in EACH interval.
    cases = [
        ("orbit-sign", "orbit-frequencies", "h j * (b j", "|h j| * (b j"),
        ("early-power", "H-80", "orbitFreq b (fun i => t i + 1)", "orbitFreq b t"),
        ("independent-orbits", "H-80", "∫ x, ∏ i, Phase94Fourier.trigPoly K (a i) ((b i : ℝ) ^ (t i + 1) * x) ∂μ", "∏ i, ∫ x, Phase94Fourier.trigPoly K (a i) ((b i : ℝ) ^ (t i + 1) * x) ∂μ"),
        ("diagonal", "H-81", "(1 + 2 * (1 + 32", "(0 + 2 * (1 + 32"),
        ("product-exceptions", "H-81", "(B.card : ℝ) * a)", "(B.card : ℝ))"),
        ("neighbor-weight", "refinement-scalars", "2*x.val + 1 then 1/2", "2*x.val + 1 then 1"),
        ("child-weight", "child-probabilities", "2*x.val + 1 then 1/4", "2*x.val + 1 then 0"),
        ("frozen-branch", "frozen-scalar", "then 1 else 0", "then 1 else 1"),
        ("frozen-integral", "leaf-step", "else I i", "else hatIntegral θ (y i)"),
        ("terminal-flag", "terminal-leaf", "x I = 0", "x I = ∏ i, I i"),
        ("strict-overload", "stopping-step", "D l < (pending", "D l ≤ (pending"),
        ("uniform-normalization", "uniform-row", "radius l ^ n", "radius l ^ (n+1)"),
        ("ratio-denominator", "integral-ratio", " / hatIntegral θ x", ""),
        ("extra-terminal-level", "integrated-flags", " - a)", " - a + 1)"),
        ("endpoint-shift", "arc-cut", "(v - θ)", "(v + θ)"),
        ("arc-right-closed", "rotated-arc", "Set.Ico", "Set.Icc"),
        ("forcing-rounding", "forcing-threshold", "⌊((n : ℝ) + 2) * (p + 1/2)⌋₊ + 1",
         "⌈((n : ℝ) + 2) * (p + 1/2)⌉₊"),
        ("cover-loss", "covering-threshold", " - 4⌉₊", " - 2⌉₊"),
        ("binomial-endpoint", "binomial-tail", "Icc h n", "Ico h n"),
        ("forcing-relative", "H-64", "10 * binMass n (forcing n p) p", "10"),
        ("cover-translation", "H-65", "represents (n+2) v θ ∧", ""),
        ("terminal-recenter", "fixed-terminal-threshold", "≤ binMass n (forcing n p) q",
         "≤ binMass n (forcing n q) q"),
        ("layer-relative", "H-70", " * ∏ i, ‖a i 0‖", ""),
        ("layer-margin", "H-70", " + δ ≤ c", " ≤ c"),
    ]
    negative_section("Flags", cases, source, work, tmp, out, results)


def negative_brackets(source, work, tmp, out, results):
    cases = [
        ("replace-frozen-hat", "retained-sites", "else s i", "else ⟨l+1, y i⟩"),
        ("exclude-prefix-end", "inclusive-prefix", "i.val + 1 ≤ d", "i.val + 1 < d"),
        ("shift-original-count", "H-83", "countHits v z then 1 else 0) ∧",
         "countHits v (z+u) then 1 else 0) ∧"),
        ("wrong-tail-threshold", "H-86", "binMass n h (pPlus", "binMass n (h+1) (pPlus"),
        ("unnormalized-noise", "normalized-density", " / noiseZ N", ""),
        ("wrong-bandwidth", "noise-bandwidth", "noiseM N - 1", "noiseM N"),
        ("noise-frequency-sign", "noise-frequency", " - (w i).2.val", " + (w i).2.val"),
        ("single-tail-leakage", "H-91", " v)^2 /", " v) /"),
        ("drop-hat-zero-mode", "H-95", " * ‖filteredCoeff N θ w 0‖", ""),
        ("leakage-per-leaf", "H-96", "(filtered (n+2) θ z) + leak (n+2)",
         "(fun s => filtered (n+2) θ z s + leak (n+2))"),
        ("one-row-leakage", "H-97", "2*leak", "1*leak"),
        ("wrong-pair-shift", "pair-separation", "(fun i => pairTime i + 1)", "pairTime"),
        ("decay-without-prefactor", "decay-at-thirteen", "C * Real.exp", "Real.exp"),
        ("independent-tree-samples", "H-99",
         "(∫ x, tree n 5 h 25 v θ .upper (boxValue θ b x) *\n"
         "      tree n 5 h 25 v θ .upper (boxValue θ c x) ∂μ)",
         "((∫ x, tree n 5 h 25 v θ .upper (boxValue θ b x) ∂μ) *\n"
         "      (∫ y, tree n 5 h 25 v θ .upper (boxValue θ c y) ∂μ))"),
        ("retained-horizon", "forcing-event", "forcing n p", "forcing (n-2) p"),
        ("event-equality", "H-101", "1/2 < starDiscrepancy", "1/2 ≤ starDiscrepancy"),
        ("pair-relative-scale", "H-103", "a^2 * (1 + 1/N^8)", "a^2 + 1/N^8"),
        ("wrong-prefix-input", "H-105", "UpperInput μ L", "LowerInput μ L"),
    ]
    negative_section("Brackets", cases, source, work, tmp, out, results)


def negative_law(source, work, tmp, out, results):
    cases = [
        ("cover-without-leak", "H-106", " + leak (n+2)", ""),
        ("rotate-sample", "H-108", "((R : ℝ) * x) - o", "((R : ℝ) * (x - o))"),
        ("cover-power-one", "H-108", "i.val + 2", "i.val + 1"),
        ("large-base-exponent", "H-109", "6/25", "1/2"),
        ("zero-multiplier", "H-109", "0 < R", "0 ≤ R"),
        ("progression-without-start", "H-110", "((b : ℝ)^r * x)", "x"),
        ("reverse-minimum-length", "H-111", "M ≤ k", "k ≤ M"),
        ("lower-ceiling", "H-114", "⌊Real.exp ((q : ℝ) * N)⌋₊", "⌈Real.exp ((q : ℝ) * N)⌉₊"),
        ("drop-injectivity", "H-115", "    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →\n", ""),
        ("allow-base-one", "H-115", "2 ≤ L j", "1 ≤ L j"),
        ("assume-lower", "H-115", "∀ᵐ x ∂μ,", "LowerInput μ L → ∀ᵐ x ∂μ,"),
        ("family-before-ae", "H-116", "∀ᵐ x ∂μ, ∀ a,", "∀ a, ∀ᵐ x ∂μ,"),
        ("decay-coefficient", "H-116", "-13 * Real.sqrt", "-12 * Real.sqrt"),
        ("drop-countability", "H-116", "[Countable ι] ", ""),
        ("instant-for-persistent", "persistent-star-trial-index", "persistentTrialIndex", "trialIndex"),
        ("first-bad-for-endpoint", "extreme-base-range", "baseRange", "firstBadBase"),
    ]
    negative_section("Law", cases, source, work, tmp, out, results)


def negative_section(section, cases, source, work, tmp, out, results):
    stem = section.lower()
    prefix, body = source.split(f"section {section}\n")
    body, _ = body.split(f"\nend {section}")
    header, *commands = body.split("\n\n")
    blocks = {match[1]: block for block in commands
              if (match := re.search(r'^(?:compare_definition|compare_proof|replay) "([^"]+)"', block, re.M))}
    # Keep the original imports, macros, open namespaces and section options.
    fixture = prefix.split('/-! These comparisons')[0] + f"section {section}\n" + header + "\n"
    spans = {}
    for name, target, old, new in cases:
        block = blocks[target]
        require(block.count(old) == 1, f"{stem} fixture anchor changed: " + name)
        start = fixture.count("\n") + 1
        fixture += block.replace(old, new) + "\n"
        spans[name] = (start, fixture.count("\n"))
    path = tmp / f"{section}.lean"
    path.write_text(fixture + f"end {section}\nend OwnerReplay\n", encoding="utf-8")
    shutil.copyfile(path, out / f"negative-{stem}.lean")
    proc = subprocess.run([*STRICT, "--json", str(path)], cwd=work, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, encoding="utf-8")
    log = f"negative-{stem}.log"
    (out / log).write_text(proc.stdout, encoding="utf-8")
    messages = [json.loads(line) for line in proc.stdout.splitlines() if line.startswith("{")]
    errors = [msg for msg in messages if msg.get("severity") == "error"]
    require(proc.returncode > 0 and len(errors) == len(cases),
            f"unexpected {stem} diagnostics ({proc.returncode}, {len(errors)} errors), see {log}")
    for name, (lo, hi) in spans.items():
        matches = [msg for msg in errors if lo <= msg["pos"]["line"] <= hi]
        require(len(matches) == 1, f"{name} needs exactly one error in lines {lo}–{hi}")
        msg = matches[0]
        if name == "terminal-recenter":
            expected = "Type mismatch\n  binMass_terminal_comparison n (forcing n p)"
        elif name in {"frozen-integral", "terminal-flag", "strict-overload"}:
            expected = "Tactic `rfl` failed"
        else:
            expected = "Type mismatch\n  rfl"
        require(msg["data"].startswith(expected), f"{name} failed for the wrong reason: {msg['data'][:200]}")
        require(name not in results, "duplicate fixture name: " + name)
        results[name] = {"exit": proc.returncode, "diagnostic": expected.replace("\n  ", " for "),
                         "log": log, "line": msg["pos"]["line"]}
        print(f"REJECTED {name}", flush=True)


def negative(work, tmp, out, results):
    source = (work / CONSUMER).read_text(encoding="utf-8")
    negative_flags(source, work, tmp, out, results)
    negative_brackets(source, work, tmp, out, results)
    negative_law(source, work, tmp, out, results)
    negative_section("Dependence", [
        ('internal-horizon', 'H-118', '(N-1) : ℝ) / 4', 'N : ℝ) / 4'),
        ('unfinished-run', 'H-118', '+ 1', '+ 0'),
        ('joint-union', 'H-119', '∃ j,', '∀ j,'),
        ('strict-cell-edge', 'H-121', '< 7/8', '≤ 7/8'),
        ('family-before-offset', 'H-122', '∃ D : ℕ, ∀ K : ℕ,', '∀ K : ℕ, ∃ D : ℕ,'),
        ('zero-total', 'H-123', '(Real.log 2)', '(0 : ℝ)'),
        ('omit-gram-cost', 'H-124', '* δ', '* 0'),
        ('joint-closed-boundary', 'reflected-joint-cell', 'c ∈ Set.Icc (1/32', 'c ∈ Set.Ico (1/32'),
        ('five-bit-width', 'admissible-triple', '3/32', '2/32'),
        ('drop-initial-term', 'initial-taylor-ray', 'r * p^j', 'r * p^(j+1)'),
        ('wrong-ray-denominator', 'initial-taylor-ray', '(p : ℝ)^j', '(r : ℝ)^j'),
        ('erase-diagonal', 'H-125', ' = Phase105.bias N (h*x)', ' = 0'),
        ('signed-remainder', 'reflected-joint-cell', 'x - u - v', 'x - u + v'),
        ('signed-lower-product', 'H-126', '∏ j ∈ s.erase i, U j', '∏ j ∈ s.erase i, (U j - Δ j)'),
        ('missing-mark', 'H-127', '1 ≤ Q i', '0 ≤ Q i'),
        ('unrestricted-weight', 'H-128', 'lo * (∫ x in G,', 'lo * (∫ x,'),
        ('pair-residue-sign', 'H-129', 'w^5 ≠ -', 'w^5 = -'),
    ], source, work, tmp, out, results)

    def reject(name, cmd, diagnostic, *, check=None):
        proc = subprocess.run(cmd, cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, encoding="utf-8")
        log = f"negative-{check or name}.log"
        (out / log).write_text(proc.stdout, encoding="utf-8")
        require(proc.returncode > 0 and diagnostic in proc.stdout,
                f"{name} did not fail as intended ({proc.returncode})\n{proc.stdout[-1200:]}")
        record = {"exit": proc.returncode, "diagnostic": diagnostic, "log": log}
        if check:
            results.setdefault(name, {})[check] = record
        else:
            results[name] = record

    def change(s, old, new):
        require(s.count(old) == 1, "fixture anchor changed: " + old)
        return s.replace(old, new)

    def in_claim(id, old, new):
        block = next(match for match in STATEMENT.finditer(source) if match[1] == id)
        return source[:block.start()] + change(block[0], old, new) + source[block.end():]

    def reject_lean(name, variant, diagnostic="Type mismatch", *, check=None):
        path = tmp / ((check or name) + ".lean")
        path.write_text(variant, encoding="utf-8")
        reject(name, [*STRICT, str(path)], diagnostic, check=check)

    reject_lean("digit-order", change(source, "7 * (7 * i + s) + r", "7 * (7 * i + r) + s"),
                "unsolved goals")
    print("REJECTED digit-order", flush=True)

    wrong_order = in_claim(
        "H-04", "∀ L : ℕ → ℕ,", "full μ fun x => ∀ L : ℕ → ℕ,")
    wrong_order = change(wrong_order,
                         "    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,\n      rate ε",
                         "    ∀ ε ∈ Set.Ioo (0 : ℝ) 1,\n      rate ε")
    exponent101 = "K * N ^ 2 * (1 + Nat.clog 2 (N + 1))"
    variants = {
        "liminf-to-limit": in_claim("H-54", "fourTrials lowerHalf", "fourTrials (rate (1 / 2))"),
        "drop-upper": in_claim("H-55", "UpperInput μ L → ", ""),
        "drop-lower": in_claim("H-56", "LowerInput μ naturalBaseList → ", ""),
        "prefix-equality": change(source, "1 / 2 < radixDiscrepancy (L i)", "1 / 2 ≤ radixDiscrepancy (L i)"),
        "time-one": change(source, "shiftedRadixFreq 2 (d - 1) b u", "shiftedRadixFreq 1 (d - 1) b u"),
        "unordered-count": in_claim("H-57", "2 * (1 + 32 * K)", "(1 + 32 * K)"),
        "omit-parity": in_claim("H-58", "Odd n → ", ""),
        "nonnegative-residue": in_claim("H-59", "(r : ℤ)", "(r : ℕ)"),
        "inflated-budget": in_claim("H-62", "33/5 * Real.sqrt", "34/5 * Real.sqrt"),
        "last-time": in_claim("H-63", "d < t i →", "d ≤ t i →"),
        "extra-level": in_claim("H-60", "10 * (d : ℝ)", "11 * (d : ℝ)"),
        "absolute-error": in_claim("H-61", " * ∏ i, ‖a i 0‖", ""),
        "unit-prefactor": in_claim("H-61", "C * Real.exp (-100", "Real.exp (-100"),
        "missing-irrationality": in_claim("H-53", "Irrational x →", ""),
        "split-witness": in_claim("H-49", "∃ b : ℕ, 2 ≤ b ∧\n    bitLen b ≤ " + exponent101,
                                  "(∃ a : ℕ, 2 ≤ a ∧ bitLen a ≤ " + exponent101 + ") ∧ ∃ b : ℕ, 2 ≤ b"),
        "late-constant": in_claim("H-50", "∃ K : ℕ, ∀ N : ℕ, 5 ≤ N →", "∀ N : ℕ, 5 ≤ N → ∃ K : ℕ,"),
        "weak-discrepancy": in_claim("H-49", "< radixDiscrepancy", "≤ radixDiscrepancy"),
        "missing-horizon": in_claim("H-50", "5 ≤ N → ", ""),
        "uncapped-return": in_claim("H-51", "∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧",
                                    "∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧"),
        "exponential-bits": in_claim("H-50", "bitLen b ≤ " + exponent101, "bitLen b ≤ 2 ^ (" + exponent101 + ")"),
        "steering-sign": in_claim("H-52", "0 < Int.fract (-12 * Phase98Quadratic.phi * (q : ℝ) ^ 4) ∧\n"
                                  "    Int.fract (-12 *", "0 < Int.fract (12 * Phase98Quadratic.phi * (q : ℝ) ^ 4) ∧\n"
                                  "    Int.fract (12 *"),
        "bounded-star": in_claim("H-49", "radixDiscrepancy", "starDiscrepancy"),
        "inequality": change(source, "2 ≤ b ∧ 1 / 2 < starDiscrepancy b x N ∧",
                             "2 ≤ b ∧ 1 / 2 ≤ starDiscrepancy b x N ∧"),
        "hypothesis": change(source, "def half (x : ℝ) : Prop :=\n  ∀ N : ℕ, 3 ≤ N →",
                             "def half (x : ℝ) : Prop :=\n  ∀ N : ℕ,"),
        "clock": change(source, "binaryRateA ε < C →", "C < binaryRateA ε →"),
        "quantifiers": wrong_order,
        "surrogate": change(source, "1 / 2 < radixDiscrepancy b x N", "AcceptsTwoGap N b x"),
        "axiom": source + """
axiom fake_ax : False
theorem tainted : False := fake_ax
run_cmd OwnerReplay.audit "fixture" `tainted
""",
        "steering-horizon": in_claim("H-38", "5 ≤ N → ", ""),
        "norm-sign": in_claim("H-39", "= -(d ^ 2)", "= d ^ 2"),
        "one-sided-vs-circular": in_claim("H-36", "radixDiscrepancy", "starDiscrepancy"),
    }
    for name, variant in variants.items():
        reject_lean(name, variant, "Unauthorized axiom fake_ax" if name == "axiom" else "Type mismatch")
        print(f"REJECTED {name}", flush=True)

    name = "num-vs-bit-cap"
    exponent = "24 * N * (Nat.clog 2 (N + 1) + 1)"
    cap = f"b ≤ 2 ^ ({exponent})"
    reject_lean(name, in_claim("H-44", cap, f"bitLen b ≤ {exponent}"), check="bit-length")
    reject_lean(name, in_claim("H-44", cap, f"b ≤ {exponent}"), check="exponent-as-base")
    print(f"REJECTED {name}", flush=True)

    def read_manifest():
        return json.loads((work / MANIFEST).read_bytes())

    def reject_manifest(name, doc, invocation, diagnostic, *, check=None):
        path = tmp / ((check or name) + ".json")
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        code = ("import json, pathlib, runpy, sys; "
                "namespace = runpy.run_path(sys.argv[1]); path = pathlib.Path(sys.argv[2]); "
                "doc = json.loads(path.read_bytes()); " + invocation)
        reject(name, [sys.executable, "-I", "-B", "-c", code, str(HERE / "check_replay.py"),
                      str(path)], diagnostic, check=check)

    for name in ["promotion", "omission", "swap"]:
        doc = read_manifest()
        rows = doc["headlines"]
        if name == "promotion":
            rows.append(dict(rows[0], id="paper", title="GF-697 bit complexity"))
        elif name == "omission":
            rows.pop(0)
        else:
            a, b = rows[:2]
            a["lean_declaration"], b["lean_declaration"] = b["lean_declaration"], a["lean_declaration"]
        reject_manifest(name, doc, "namespace['manifest'](path)", "manifest integrity mismatch")
        print(f"REJECTED {name}", flush=True)
    reject("stale-pin", ["bash", "scripts/owner_replay.sh", "--expected-rev", "0" * 40],
           "revision mismatch")
    print("REJECTED stale-pin", flush=True)

    # Exercise both the proposition comparator and the metadata check beneath the digest gate.
    def validate_consumer():
        return "namespace['validate_statements'](doc, namespace['CONSUMER'].read_text(encoding='utf-8'))"

    name = "stale-conditional-summary"
    reject_lean(name, in_claim("X-01", "Phase65JointDigits.SchanuelStatement → ", ""),
                check="remove-Schanuel-premise")
    reject_lean(name, in_claim("H-29", "steer (12 * Real.sqrt 3) N q → ", ""),
                check="remove-steering-premise")
    doc = read_manifest()
    doc["controls"][1]["epistemic_label"] = "Kernel-verified"
    reject_manifest(name, doc, validate_consumer(), "conditional label mismatch for X-01",
                    check="unconditional-label")
    print(f"REJECTED {name}", flush=True)

    name = "broken-article-map"
    doc = read_manifest()
    doc["article_claims"]["groups"][0]["replay_ids"][0] = "H-000"
    reject_manifest(name, doc, "namespace['validate_article_claims'](doc)",
                    "article map references unknown headline replay ID 'H-000'", check="unknown-replay-id")
    doc = read_manifest()
    doc["headlines"][0]["lean_declaration"] = doc["headlines"][0]["lean_declaration"][:-1]
    reject_manifest(name, doc, validate_consumer(),
                    "replay ID or declaration target differs from consumer", check="truncated-target")
    print(f"REJECTED {name}", flush=True)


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
        meta["dependencies"] = "Copy of cached dependency sources and build products"
        shutil.copytree(cache, work / cache, symlinks=True)
    else:
        meta["dependencies"] = "Cold dependencies prepared with lake exe cache get"
        run_logged(["lake", "exe", "cache", "get"], work, out / "cache.log")
        # A cache tool may create root build artifacts. Keep only dependency products.
        build_dir = work / ".lake/build"
        if build_dir.exists():
            build_dir.rename(tmp / "cache-build")
    packages = json.loads((work / "lake-manifest.json").read_bytes())["packages"]
    meta["packages"] = {}
    for package in packages:
        name, revision = package["name"], package["rev"]
        checkout = work / cache / name
        require(checkout.is_dir() and
                Path(git("rev-parse", "--show-toplevel", cwd=checkout)).resolve() == checkout.resolve() and
                git("rev-parse", "HEAD", cwd=checkout) == revision and
                not git("status", "--porcelain=v1", "--untracked-files=all", cwd=checkout),
                f"dirty or wrong dependency checkout for {name}")
        meta["packages"][name] = revision
    times["dependencies"] = round(time.monotonic() - start, 3)
    meta["lean"] = capture(["lake", "env", "lean", "--version"], work)
    require("Lean (version 4.36.0," in meta["lean"], "wrong active Lean")
    roots = re.findall(r"^import (NormalityChecker\.\w+)$", (work / CONSUMER).read_text(), re.M)
    require(roots and not (work / ".lake/build").exists(),
            "expected fresh project build")
    build = ["lake", "build", "--wfail", *roots]
    meta["build"] = shlex.join(build)
    print("Building fresh project modules using " + meta["dependencies"], flush=True)
    times["project_build"] = run_logged(build, work, out / "build.log")
    report["build_status"] = "PASS"
    times["consumer"] = run_logged([*STRICT, str(CONSUMER)], work, out / "consumer.log")
    modules = record_output(report, (out / "consumer.log").read_text(encoding="utf-8"), work)
    report["axiom_audit"] = {"status": "PASS", "allowed": sorted(ALLOWED), "unauthorized": 0}
    print(f"Replaying {len(modules)} project modules individually", flush=True)
    start = time.monotonic()
    report["kernel_seconds"] = kernel(work, out, modules)
    times["kernel"] = round(time.monotonic() - start, 3)
    for h in claims(report):
        h.update(status="PASS", kernel_replay="PASS", kernel_log=h["module"] + ".log")
    if fixtures:
        start = time.monotonic()
        negative(work, tmp, out, report["negative_fixtures"])
        times["fixtures"] = round(time.monotonic() - start, 3)
    require(not git("status", "--porcelain", cwd=work), "scratch project inputs changed")
    preflight(meta["git_rev"])


def publish(report, out):
    meta = report["metadata"]
    article = report["article_claims"]
    modules = report.get("kernel_seconds", {})
    audited = report.get("axiom_audit")
    passed = [h["id"] for h in claims(report) if h["status"] == "PASS"]
    propositions = {article["same_proposition"].get(id, id) for id in passed}
    mutations = sum(1 if "exit" in record else len(record) for record in report["negative_fixtures"].values())
    negatives = (f"{mutations} rejected mutations in {len(report['negative_fixtures'])} negative control groups"
                 if meta["run_negative_fixtures"] else "negative controls skipped")
    report["summary"] = {
        "scope": SCOPE,
        "passed_declarations": len(passed),
        "passed_propositions": len(propositions),
        "project_modules_replayed": len(modules),
        "passed_explicit_controls": len(set(passed) & set(CONTROL_IDS)),
        "negative_mutations_rejected": mutations,
        "negative_controls_rejected": len(report["negative_fixtures"]),
        "negative_controls_requested": meta["run_negative_fixtures"],
    }
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [f"{SCOPE} — Phase 105 owner replay, report schema {report['schema']} — {report['overall_status']}",
             f"Commit {meta['git_rev']}  tree {meta['git_tree']}",
             f"Lean toolchain {meta['toolchain']}  Mathlib {meta['mathlib']}",
             meta.get("lean", "Lean version unchecked"),
             f"Manifest SHA-256 {meta['manifest_sha256']}  Consumer SHA-256 {meta['consumer_sha256']}",
             "Trusted binaries and inputs — " + meta["trusted"],
             meta.get("dependencies", "Dependencies unchecked"),
             f"Project build {report['build_status']} — {meta.get('build', 'unchecked')}",
             f"Project modules replayed individually — {len(modules)}",
             ("Unauthorized axioms — 0" if audited else "Axiom audit unchecked"),
             "Seconds " + json.dumps(report["seconds"]), report["notation"], "",
             f"Unique declarations passed — {len(passed)}/{article['unique_declarations']}",
             f"Distinct propositions passed — {len(propositions)}/{article['distinct_propositions']} "
             "(H-36 and H-37 prove the same proposition)",
             f"Headlines — {article['headlines']}",
             f"Explicit controls — {len(article['explicit_controls'])} ({', '.join(article['explicit_controls'])})",
             f"Grouped public claims — {len(article['groups'])} topics"]
    lines.extend(f"{group['topic']} — {', '.join(group['replay_ids'])}" for group in article["groups"])
    lines.extend(["", "Unverified scope and holds", *report["unverified_scope"], ""])
    if "error" in report:
        lines.append(report["error"])
    lines.append(f"Shared definition comparisons — {len(report['definition_checks'])}")
    for definition in report["definition_checks"]:
        lines.extend([f"{definition['status']} {definition['id']}", definition["formula"]])
    for section in ("headlines", "controls"):
        lines.extend(["", section.capitalize()])
        for h in report[section]:
            lines.extend([f"{h['status']} {h['id']} [{h['epistemic_label']}] {h['title']}",
                          h["lean_declaration"], f"{h.get('source', 'unresolved')}:{h.get('line', '?')}",
                          "Assumptions — " + h["assumptions"], "Boundary — " + h["proof_boundary"],
                          "Type — " + h["type_comparison"], h["formula"],
                          "Axioms — " + str(h.get("axioms", "unchecked")),
                          "Kernel replay — " + h["kernel_replay"], h["test_command"], ""])
    lines.append(negatives)
    for name, receipt in report["negative_fixtures"].items():
        checks = {name: receipt} if "exit" in receipt else receipt
        for check, r in checks.items():
            lines.append(f"Rejected {name} [{check}] (exit {r['exit']}) — {r['diagnostic']}")
    text = "\n".join(lines) + "\n"
    (out / "report.txt").write_text(text, encoding="utf-8")
    print(f"{SCOPE} — {report['overall_status']} — {len(passed)}/{article['unique_declarations']} declarations, "
          f"{len(propositions)}/{article['distinct_propositions']} distinct propositions, "
          f"{len(modules)} project modules, {negatives}")
    print(f"Reports in {out}")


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
        require(prior["schema"] == 2 and prior["metadata"]["manifest_sha256"] == MANIFEST_SHA and
                prior["metadata"]["consumer_sha256"] == CONSUMER_SHA, "receipt replay inputs mismatch")
    report = manifest()
    out = (args.out_dir or Path(f"/tmp/owner-replay-{expected[:10]}-{os.getpid()}")).resolve()
    for root in [Path.cwd(), Path(git("rev-parse", "--absolute-git-dir")).resolve(),
                 Path(git("rev-parse", "--git-common-dir")).resolve()]:
        require(not out.is_relative_to(root), "output must be outside the repository")
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    print(f"Logs in {out}", flush=True)
    report.update(overall_status="FAIL", build_status="unchecked", seconds={}, negative_fixtures={}, metadata={
        "git_rev": expected, "git_tree": tree, "mathlib": MATHLIB, "toolchain": TOOLCHAIN,
        "manifest_sha256": MANIFEST_SHA, "consumer_sha256": CONSUMER_SHA,
        "run_negative_fixtures": args.run_negative_fixtures,
        "trusted": "lean, lake, leanchecker, python3, git, bash, toolchain and dependency binaries"})
    for h in claims(report):
        h.update(status="FAIL", type_comparison="unchecked", kernel_replay="unchecked",
                 test_command=shlex.join([*STRICT, str(CONSUMER)]))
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
