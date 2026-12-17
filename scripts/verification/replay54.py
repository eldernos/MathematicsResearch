#!/usr/bin/env python3
"""Portable replay entry point for the historical Phase 54-56 verification scripts.

Usage, from the repository root:

    python3 -I -B scripts/verification/replay54.py scripts/phase54_hail_q_worker.py

The single argument names one script under ``scripts/``.  Scripts that are
self-contained exact verifiers are executed unchanged with no arguments.  The
worker and utility scripts need a checkout, a manifest, a job directory or a
packet; for those this wrapper runs a short deterministic fixture (a bounded
one-stage job, a replay of an authentic packet shipped under
``notes/phase5[456]/manifests`` and a mutated copy that must be rejected) in a
temporary directory.  No pinned digest is weakened: every check is made by the
script under test itself, and a mutation that is accepted is a failure.

Only the standard library is used.  The wrapper re-runs each script with the
same interpreter flags (``-I -B`` and ``-O`` when given).  Set
``REPLAY54_FULL=1`` to replay complete packets instead of a two-stage prefix.

Exit status: 0 success, 1 a check failed, 2 usage error.
"""

import copy
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
FULL = os.environ.get("REPLAY54_FULL") == "1"
PREFIX = 2
TIMEOUT = 3600
M54, M55, M56 = ("notes/phase5%d/manifests" % n for n in (4, 5, 6))

DIRECT = frozenset("scripts/" + name for name in """
phase54_w1_e_astra.py phase54_w1_log_opus.py phase54_w1_pi_astra.py phase54_w1_q_sol.py
phase54_w1_w_neon.py phase54_w2_ex_e_sol.py phase54_w2_ex_log_opus.py phase54_w2_ex_q_astra.py
phase55_w1_e_sol.py phase55_w1_log_num_sol.py phase55_w1_log_rem_astra.py phase55_w1_pi_astra.py
phase55_w1_q_allbase_astra.py phase55_w1_w_neon.py phase55_w2_ex_e_astra.py phase55_w2_ex_log_sol.py
phase55_w2_ex_pi_astra.py phase55_w2_ex_q_astra.py phase56_w1_disc_astra.py phase56_w1_euler_astra.py
phase56_w1_log_pi_sol.py phase56_w1_quad_sol.py phase56_w1_ternary_q_astra.py phase56_w1_w_neon.py
phase56_w2_ex_disc_euler_sol.py phase56_w2_ex_log_pi_astra.py phase56_w2_ex_quad_astra.py
phase56_w2_ex_ternary_q_sol.py
""".split())


class Failure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Failure(message)


def note(message):
    print("replay54: " + message, flush=True)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def flags():
    return ["-I", "-B"] + ["-O"] * min(sys.flags.optimize, 2)


def run(script, *args, cwd, expect=0, capture=True, reject=None):
    """Run one script with the current interpreter flags and check its status."""
    command = [sys.executable, *flags(), str(ROOT / script), *map(str, args)]
    done = subprocess.run(command, cwd=cwd, stdin=subprocess.DEVNULL, timeout=TIMEOUT,
                          stdout=subprocess.PIPE if capture else None,
                          stderr=subprocess.PIPE if capture else None, text=True, encoding="utf-8")
    label = " ".join([PurePosixPath(script).name, *(Path(str(a)).name if str(a).startswith(("/", ".")) else str(a)
                                                  for a in args)])
    if expect == 0:
        require(done.returncode == 0, "%s exited %d: %s" % (label, done.returncode, (done.stderr or "")[-1500:]))
    else:
        require(done.returncode != 0, "%s accepted a corrupted input (exit 0)" % label)
        if reject:
            require(reject in (done.stderr or ""), "%s: expected rejection %r, got %s" % (
                label, reject, (done.stderr or "")[-600:]))
    return done.stdout or ""


def json_lines(text):
    return [json.loads(line) for line in text.splitlines() if line.strip().startswith(("{", "["))]


def load_json(path):
    return json.loads(Path(path).read_bytes())


def dump_json(path, value):
    Path(path).write_text(encode(value) + "\n", encoding="utf-8", newline="\n")


def bump(value, prefer=()):
    """Return a copy of value with the first integer leaf (preferred keys first) increased by one."""
    value = copy.deepcopy(value)

    def walk(node, keys):
        if isinstance(node, dict):
            items = sorted(node.items(), key=lambda kv: (kv[0] not in keys, 0))
            for key, child in items:
                if type(child) is int:
                    node[key] = child + 1
                    return True
                if walk(child, keys):
                    return True
        elif isinstance(node, list):
            for index, child in enumerate(node):
                if type(child) is int:
                    node[index] = child + 1
                    return True
                if walk(child, keys):
                    return True
        return False

    require(walk(value, set(prefer)), "no integer leaf to corrupt")
    return value


def prefix_packet(packet, count):
    """Keep the first stages of a full stage-export packet and fix its cursor."""
    if FULL or count >= len(packet["stages"]):
        return packet
    packet = copy.deepcopy(packet)
    packet["stages"] = packet["stages"][:count]
    if "cursor" in packet.get("run", {}):
        packet["run"]["cursor"] = count
    return packet


def fake_checkout(tmp, replacements):
    """A checkout holding only the named file, each altered by one trailing comment byte run."""
    fake = Path(tmp) / "fake-checkout"
    for name in replacements:
        target = fake / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((ROOT / name).read_bytes() + b"\n#\n")
    return fake


def module_available(name):
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


# ---------------------------------------------------------------------------
# Self-contained verifiers: run unchanged.

def handle_direct(script, tmp):
    run(script, cwd=tmp, capture=False)


# ---------------------------------------------------------------------------
# Phase 54

def handle_q_diagnostics(script, tmp):
    expected = {"297/2000": -1302, "743/5000": -880, "149/1000": 808, "3/20": 5027}
    report = json.loads(run(script, ROOT, cwd=tmp))
    require({d: v["upper_millionths"] for d, v in report["thresholds"].items()} == expected,
            "calibration thresholds differ from the pinned values")
    note("calibration thresholds equal the pinned values")
    fake = fake_checkout(tmp, ["scripts/phase52_w2_ex_q_sol.py"])
    run(script, fake, cwd=tmp, expect=1, reject="unexpected checker SHA-256")
    note("altered Phase 52 checker rejected")


def legendre_cards(directory):
    """Write the eight base-4 ln 2 Legendre cards from the engine's own adapter."""
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        from arithmetic_engine.discovery import legendre_window
    finally:
        sys.path.remove(str(ROOT / "scripts"))
    for order in (8, 9, 10, 18, 26, 27, 28, 54):
        card = legendre_window({"target": "ln 2", "n": order, "base": 4})
        low, high = card["target_enclosure"]
        dump_json(Path(directory) / ("legendre-%d.json" % order), {
            "id": "legendre-ln2-base4-n%d" % order,
            "input": {"base": 4, "n": order, "target": "ln 2"},
            "result": {"approximation": str(Fraction(card["approximation"])),
                       "target_enclosure": [str(Fraction(low)), str(Fraction(high))]}})


def handle_legendre(script, tmp):
    cards = Path(tmp) / "cards"
    cards.mkdir()
    legendre_cards(cards)
    report = json.loads(run(script, ROOT, cards, cwd=tmp))
    require([level["q"] for level in report["levels"]] == [9, 27]
            and all(len(level["heads"]) == 5 for level in report["levels"]), "unexpected Legendre report shape")
    note("Legendre comparison on engine-generated cards matches the pinned gcd controls")
    mutated = Path(tmp) / "bad-cards"
    shutil.copytree(cards, mutated)
    card = load_json(mutated / "legendre-9.json")
    approximation = Fraction(card["result"]["approximation"]) + Fraction(1, 10**12)
    card["result"]["approximation"] = str(approximation)
    dump_json(mutated / "legendre-9.json", card)
    run(script, ROOT, mutated, cwd=tmp, expect=1)
    note("perturbed Legendre card rejected")
    fake = fake_checkout(tmp, ["scripts/phase53_l1_log2_engine_sol.py"])
    run(script, fake, cards, cwd=tmp, expect=1, reject="unexpected Phase 53 source")
    note("altered Phase 53 source rejected")


def handle_q_worker(script, tmp):
    job = Path(tmp) / "job"
    manifest = ROOT / M54 / "q-sector-opt.json"
    first = None
    # Stage 1 is stdlib-only; later stages call SciPy's linprog, so resume past it only when SciPy exists.
    for expected_cursor in (1, 2) if module_available("scipy") else (1,):
        lines = json_lines(run(script, "run", ROOT, manifest, job, "--batches", 1, cwd=tmp))
        stages = [line for line in lines if "verification" in line]
        require(len(stages) == 1 and stages[0]["cursor"] == expected_cursor
                and stages[0]["verification"]["accepted"], "one-stage run did not accept stage %d" % expected_cursor)
        first = first or stages[0]["verification"]
    status = json.loads(run(script, "status", job, cwd=tmp))
    require(status["cursor"] == expected_cursor, "job cursor differs from the committed stages")
    note("one-stage run committed and status agrees" + ("" if expected_cursor == 2 else
         " (stage 2 NOT RUN: it imports SciPy, an external dependency absent here)"))
    target = "%s@%d" % (first["d"], first["sectors"])
    witness = Path(tmp) / "witness.json"
    witness.write_text(run(script, "export", job, target, cwd=tmp), encoding="utf-8")
    run(script, "replay", ROOT, witness, cwd=tmp)
    note("exported witness replays")
    bad = Path(tmp) / "bad-witness.json"
    dump_json(bad, bump(load_json(witness), prefer=("rows",)))
    run(script, "replay", ROOT, bad, cwd=tmp, expect=1)
    note("corrupted witness rejected")
    changed = Path(tmp) / "changed-manifest.json"
    changed.write_bytes(manifest.read_bytes() + b"\n")
    run(script, "run", ROOT, changed, job, "--batches", 1, cwd=tmp, expect=1, reject="resume requires the same manifest")
    note("resume with a different manifest rejected")
    for path in sorted((ROOT / M54).glob("q-*@*.json")):
        run(script, "replay", ROOT, path, cwd=tmp)
    note("all authentic Phase 54 sector witnesses replay")


def handle_jensen_worker(script, tmp):
    for name in ("q-jensen-compact-283_2000.json", "q-jensen-11631_10000.json"):
        run(script, "replay", ROOT, ROOT / M54 / name, cwd=tmp)
    note("authentic Jensen witnesses replay")
    bad = Path(tmp) / "bad-jensen.json"
    dump_json(bad, bump(load_json(ROOT / M54 / "q-jensen-compact-283_2000.json"), prefer=("rows",)))
    run(script, "replay", ROOT, bad, cwd=tmp, expect=1)
    note("corrupted Jensen witness rejected")
    if module_available("scipy"):
        job = Path(tmp) / "job"
        run(script, "run", ROOT, ROOT / M54 / "q-jensen-compact.json", job, "--batches", 1, cwd=tmp)
        status = json.loads(run(script, "status", job, cwd=tmp))
        require(status["cursor"] == 1, "Jensen one-stage job did not commit")
        note("one-stage Jensen search committed")
    else:
        note("NOT RUN: the 'run' subcommand imports SciPy (an external dependency absent here)")


def handle_euler_worker(script, tmp):
    manifest = ROOT / M54 / "euler-moving-mod-batch.json"
    packet = load_json(ROOT / M54 / "euler-hail-wave2.json")
    part = Path(tmp) / "euler-prefix.json"
    dump_json(part, prefix_packet(packet, PREFIX))
    out = json.loads(run(script, "replay", ROOT, manifest, part, cwd=tmp).strip().splitlines()[-1])
    require(out["verified_stages"] == len(load_json(part)["stages"]), "unexpected replay stage count")
    note("authentic Euler packet replays (%d stages)" % out["verified_stages"])
    bad = Path(tmp) / "bad-euler.json"
    broken = prefix_packet(packet, 1)
    broken = copy.deepcopy(broken)
    broken["stages"][0] = bump(broken["stages"][0])
    dump_json(bad, broken)
    run(script, "replay", ROOT, manifest, bad, cwd=tmp, expect=1)
    note("corrupted Euler stage rejected")
    run(script, "replay", ROOT, ROOT / M54 / "euler-w2-hail-batch.json", part, cwd=tmp, expect=1,
        reject="unexpected Euler batch manifest digest")
    note("wrong manifest rejected")
    job = Path(tmp) / "job"
    run(script, "run", ROOT, manifest, job, "--batches", 1, cwd=tmp)
    require(json.loads(run(script, "status", job, cwd=tmp))["cursor"] == 1, "Euler one-stage job did not commit")
    exported = json.loads(run(script, "export", job, cwd=tmp))
    require(encode(exported["stages"][0]) == encode(packet["stages"][0]),
            "fresh first stage differs from the authentic packet")
    snapshot = Path(tmp) / "snapshot.sqlite"
    run(script, "snapshot", job, snapshot, cwd=tmp)
    require(snapshot.exists(), "snapshot not written")
    note("fresh one-stage job, status, export and snapshot agree with the authentic packet")


# ---------------------------------------------------------------------------
# Phase 55

def job_commands(script, tmp, plan, packet_path, prefer, extra=()):
    """Shared one-stage job, snapshot, export and authentic-prefix replay for the Phase 55 workers."""
    job = Path(tmp) / "job"
    run(script, "run", job, plan, "--batches", 1, *extra, cwd=tmp)
    status = json.loads(run(script, "status", job, cwd=tmp))
    require(status.get("cursor") == 1, "one-stage job did not commit")
    snapshot = Path(tmp) / "snapshot.sqlite"
    run(script, "snapshot", job, snapshot, cwd=tmp)
    exported = json.loads(run(script, "export", snapshot, cwd=tmp))
    packet = load_json(packet_path)
    require(encode(exported["stages"][0]) == encode(packet["stages"][0]),
            "fresh first stage differs from the authentic packet")
    note("fresh one-stage job exports the authentic first stage")
    return packet


def handle_p55_common(script, tmp):
    spec = importlib.util.spec_from_file_location("phase55_hail_common_under_test", ROOT / script)
    common = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(common)
    good = Path(tmp) / "integers.json"
    good.write_text('{"a": [1, 2, {"b": -3}]}', encoding="utf-8")
    require(common.read_json(good) == {"a": [1, 2, {"b": -3}]}, "integer JSON not read")
    for text in ('{"a": 1.5}', '{"a": NaN}', '{"a": 1e3}'):
        bad = Path(tmp) / "bad.json"
        bad.write_text(text, encoding="utf-8")
        try:
            common.read_json(bad)
        except ValueError:
            continue
        raise Failure("noninteger JSON accepted: " + text)
    note("integer-only JSON reader accepts integers and rejects floats and NaN")
    checker = common.checker(ROOT, "phase54_w2_ex_e_sol.py")
    require(callable(getattr(checker, "audit", None)), "checker did not load")
    note("pinned checker loads and passes its own source audit")
    fake = fake_checkout(tmp, ["scripts/phase54_w2_ex_e_sol.py"])
    # The source audit parses the AST: an appended comment passes, an inexact literal must not.
    (fake / "scripts/phase54_w2_ex_e_sol.py").write_bytes(
        (ROOT / "scripts/phase54_w2_ex_e_sol.py").read_bytes() + b"\nX = 1.5\n")
    try:
        common.checker(fake, "phase54_w2_ex_e_sol.py")
    except (ValueError, SystemExit, AssertionError, TypeError, RuntimeError, ArithmeticError):
        note("checker with an inexact literal rejected by the source audit")
    else:
        raise Failure("checker with an inexact literal was accepted")


def handle_p55_q_worker(script, tmp):
    packet = job_commands(script, tmp, ROOT / M55 / "q-jensen-shell-plan.json", ROOT / M55 / "q-jensen-shell-final.json", ())
    part = Path(tmp) / "q-prefix.json"
    dump_json(part, prefix_packet(packet, PREFIX))
    run(script, "replay", part, cwd=tmp)
    note("authentic quadratic shell packet replays (%d stages)" % len(load_json(part)["stages"]))
    bad = Path(tmp) / "bad-q.json"
    broken = prefix_packet(packet, 2)
    broken = copy.deepcopy(broken)
    broken["stages"] = [broken["stages"][1]]
    broken["stages"][0] = bump(broken["stages"][0], prefer=("rows", "exact"))
    dump_json(bad, broken)
    run(script, "replay", bad, cwd=tmp, expect=1)
    note("corrupted quadratic record rejected")


def handle_p55_q_w2(script, tmp):
    run(script, "calibrate", cwd=tmp)
    note("seed calibration replays")
    witness = ROOT / M55 / "w2-q-best.json"
    run(script, "replay", witness, cwd=tmp)
    note("authentic Wave II witness replays")
    bad = Path(tmp) / "bad-w2-q.json"
    dump_json(bad, bump(load_json(witness), prefer=("rows",)))
    run(script, "replay", bad, cwd=tmp, expect=1)
    note("corrupted Wave II witness rejected")


def handle_p55_e_worker(script, tmp):
    run(script, "controls", cwd=tmp)
    packet = job_commands(script, tmp, ROOT / M55 / "euler-open-branches-plan.json", ROOT / M55 / "euler-open-branches-final.json", ())
    part = Path(tmp) / "e-prefix.json"
    dump_json(part, prefix_packet(packet, PREFIX))
    run(script, "replay", part, cwd=tmp)
    note("authentic Euler open-branch packet replays (%d stages)" % len(load_json(part)["stages"]))
    bad = Path(tmp) / "bad-e.json"
    broken = prefix_packet(packet, 1)
    broken = copy.deepcopy(broken)
    broken["stages"][0] = bump(broken["stages"][0])
    dump_json(bad, broken)
    run(script, "replay", bad, cwd=tmp, expect=1)
    note("corrupted Euler record rejected")


def handle_p55_e_w2(script, tmp):
    run(script, "controls", cwd=tmp)
    packet = job_commands(script, tmp, ROOT / M55 / "w2-euler-plan.json", ROOT / M55 / "w2-euler-results.json", ())
    run(script, "replay", ROOT / M55 / "w2-euler-results.json", cwd=tmp)
    note("authentic Wave II Euler packet replays completely")
    bad = Path(tmp) / "bad-e2.json"
    broken = copy.deepcopy(packet)
    broken["stages"][-1] = bump(broken["stages"][-1])
    dump_json(bad, broken)
    run(script, "replay", bad, cwd=tmp, expect=1)
    note("corrupted Euler record rejected")


# ---------------------------------------------------------------------------
# Phase 56

def pinned_overlay(tmp, run_record):
    """Rebuild inputs whose current bytes drifted from the packet's pins from the recorded revision."""
    pins = run_record["pinned_input_sha256"]
    revision = run_record["revision"]
    require(len(revision) == 40 and all(c in "0123456789abcdef" for c in revision), "bad revision")
    for name in pins:
        path = PurePosixPath(name)
        require(path.as_posix() == name and path.parts and path.parts[0] in ("notes", "scripts")
                and ".." not in path.parts and ":" not in name and chr(92) not in name
                and (ROOT / path).resolve().is_relative_to(ROOT), "bad packet input path")
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        digest = importlib.import_module("arithmetic_engine.phase54_checkpoints").digest
    finally:
        sys.path.remove(str(ROOT / "scripts"))
    drifted = sorted(path for path, pin in pins.items() if digest(ROOT / path) != pin)
    if not drifted:
        return ROOT, []
    require((ROOT / ".git").exists() and shutil.which("git"),
            "pinned inputs differ from the packet (%s) and git history is unavailable" % ", ".join(drifted))
    overlay = Path(tmp) / "pinned-checkout"
    for folder in ("scripts", M54, M55, M56):
        shutil.copytree(ROOT / folder, overlay / folder, ignore=shutil.ignore_patterns("__pycache__"))
    for path in drifted:
        done = subprocess.run(["git", "-C", str(ROOT), "show", "%s:%s" % (run_record["revision"], path)],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        require(done.returncode == 0, "cannot recover pinned %s at %s" % (path, run_record["revision"]))
        target = overlay / path
        target.write_bytes(done.stdout)
        require(digest(target) == pins[path], "recovered %s does not match its pin" % path)
    return overlay, drifted


def p56_profile(script, tmp, profile):
    worker = "scripts/phase56_hail_worker.py"
    plan = ROOT / M56 / ("w1-hail-%s-plan.json" % profile)
    packet_path = ROOT / M56 / ("w1-hail-%s-results.json" % profile)
    packet = load_json(packet_path)
    checkout, drifted = pinned_overlay(tmp, packet["run"])
    if drifted:
        note("%s: pinned inputs recovered from revision %s and digest-checked: %s"
             % (profile, packet["run"]["revision"][:12], ", ".join(drifted)))
    work = Path(tmp) / profile
    work.mkdir()
    job = work / "job"
    run(worker, "--checkout", checkout, profile, "run", job, plan, "--batches", 1, cwd=work)
    snapshot = work / "snapshot.sqlite"
    run(worker, "--checkout", checkout, profile, "snapshot", job, snapshot, cwd=work)
    exported = json.loads(run(worker, "--checkout", checkout, profile, "export", snapshot, cwd=work))
    require(encode(exported["stages"][0]) == encode(packet["stages"][0]),
            "%s: fresh first stage differs from the authentic packet" % profile)
    note("%s: one-stage job exports the authentic first stage" % profile)
    run(worker, "--checkout", checkout, profile, "replay", plan, packet_path, cwd=work)
    note("%s: authentic packet replays completely" % profile)
    broken = copy.deepcopy(packet)
    broken["stages"][-1] = bump(broken["stages"][-1])
    bad = work / "bad.json"
    dump_json(bad, broken)
    run(worker, "--checkout", checkout, profile, "replay", plan, bad, cwd=work, expect=1)
    note("%s: corrupted packet rejected" % profile)


def handle_p56_worker(script, tmp):
    p56_profile(script, tmp, "euler")
    p56_profile(script, tmp, "log")


def handle_p56_euler(script, tmp):
    p56_profile(script, tmp, "euler")


def handle_p56_log(script, tmp):
    p56_profile(script, tmp, "log")


HANDLERS = {
    "scripts/phase54_hail_q_diagnostics.py": handle_q_diagnostics,
    "scripts/phase54_hail_legendre.py": handle_legendre,
    "scripts/phase54_hail_q_worker.py": handle_q_worker,
    "scripts/phase54_hail_q_jensen_worker.py": handle_jensen_worker,
    "scripts/phase54_hail_euler_worker.py": handle_euler_worker,
    "scripts/phase55_hail_common.py": handle_p55_common,
    "scripts/phase55_hail_q_worker.py": handle_p55_q_worker,
    "scripts/phase55_hail_q_w2.py": handle_p55_q_w2,
    "scripts/phase55_hail_e_worker.py": handle_p55_e_worker,
    "scripts/phase55_hail_e_w2.py": handle_p55_e_w2,
    "scripts/phase56_hail_worker.py": handle_p56_worker,
    "scripts/phase56_hail_euler.py": handle_p56_euler,
    "scripts/phase56_hail_log.py": handle_p56_log,
}
HANDLERS.update({name: handle_direct for name in DIRECT})


def main(argv):
    if len(argv) != 2:
        print(__doc__.split("Usage")[0].strip() + "\n\nusage: replay54.py scripts/phaseNN_name.py", file=sys.stderr)
        return 2
    script = argv[1].replace("\\", "/")
    if script not in HANDLERS:
        print("replay54: unsupported script %r; handled: %d scripts" % (argv[1], len(HANDLERS)), file=sys.stderr)
        return 2
    require_file = ROOT / script
    if not require_file.is_file():
        print("replay54: missing %s" % script, file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="replay54-") as tmp:
        try:
            HANDLERS[script](script, tmp)
        except (Failure, subprocess.TimeoutExpired, OSError, KeyError, IndexError, ValueError, TypeError) as error:
            print("replay54: FAILED %s: %s: %s" % (script, type(error).__name__, error), file=sys.stderr)
            return 1
    note("ok " + script)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
