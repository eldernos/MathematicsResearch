#!/usr/bin/env python3
"""Replay one Phase 57-60 verifier or search-worker script from the repository root.

Usage, from the repository root:

    python3 -I -B scripts/verification/replay57.py scripts/phase57_hail_worker.py

The single argument names a script ``scripts/phaseNN_*.py`` with NN in 57-60.
The historical full gate runs such scripts with no arguments.  Several of them
are bounded-search workers that require a job, an action and a packet path, or
helpers that only define a stage kernel.  This driver chooses the genuine check
for each script and runs it in a temporary working directory:

* a standalone verifier is executed directly, exactly as before;
* a search worker or stage kernel recomputes every stage of each of its jobs
  and compares the result with the shipped packet in ``notes/phaseNN/manifests``
  through the worker's own ``replay`` action, run from a scratch copy of the
  sources whose bytes hash to the source pins recorded in the packet (the LF
  repository bytes, or their CRLF presentation for the Phase 58 packets);
* the Phase 60 cross-check script is run on the three shipped packets and its
  output must equal the shipped cross-check receipt;
* before each packet replay, a copy of the packet with one pinned source hash
  altered must be rejected.

The command exits 0 only if all of these succeed.  It uses only the standard
library, runs the child interpreters with the same -I/-B/-O flags as itself, and
never writes inside the repository.  Passing a finite packet replay is a finite
certificate and says nothing about an unbounded statement.
"""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TIMEOUT = 3600
PATTERN = re.compile(r"scripts/phase(5[7-9]|60)_[a-z0-9_]+\.py")

#: job name -> packet file name, per phase
PACKETS = {
    "57": {"p57-ternary-conv": "p57-ternary-conv-results.json",
           "p57-log2-dyadic": "p57-log2-dyadic-results.json"},
    "58": {"p58-log-family-cancel": "p58-log-family-cancel-results.json",
           "p58-ternary-pell": "p58-ternary-pell-results.json",
           "p58-allradix-audit": "p58-allradix-audit-results.json"},
    "59": {"p59-ternary-multicut-div": "p59-ternary-multicut-div-v2-results.json",
           "p59-log-same-origin": "p59-log-same-origin-results.json",
           "p59-quad-nonmonic-audit": "p59-quad-nonmonic-audit-v3-results.json"},
    "60": {"p60-phi-paired-floors": "p60-phi-paired-floors-results.json",
           "p60-ln2-same-rows": "p60-ln2-same-rows-results.json",
           "p60-quad-opp-carry": "p60-quad-opp-carry-results.json"},
}
#: script base name -> jobs replayed (worker scripts replay all jobs of the phase)
KERNELS = {
    "phase57_hail_ternary": ["p57-ternary-conv"], "phase57_hail_log": ["p57-log2-dyadic"],
    "phase58_hail_log": ["p58-log-family-cancel"], "phase58_hail_pell": ["p58-ternary-pell"],
    "phase58_hail_radix": ["p58-allradix-audit"],
    "phase59_hail_ternary": ["p59-ternary-multicut-div"], "phase59_hail_log": ["p59-log-same-origin"],
    "phase59_hail_radix": ["p59-quad-nonmonic-audit"],
    "phase60_hail_phi": ["p60-phi-paired-floors"], "phase60_hail_log": ["p60-ln2-same-rows"],
    "phase60_hail_carry": ["p60-quad-opp-carry"],
}
WORKERS = {f"phase{n}_hail_worker": n for n in PACKETS}
#: scripts whose no-argument run is itself a source audit worth keeping
NO_ARGUMENT_AUDITS = {"phase59_hail_worker", "phase59_hail_log", "phase59_hail_ternary",
                      "phase59_hail_radix", "phase60_hail_worker"}


class Failure(Exception):
    pass


def check(condition, message):
    if not condition:
        raise Failure(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def find_root():
    root = Path.cwd().resolve()
    check(root.joinpath("scripts").is_dir() and root.joinpath("notes", "phase57", "manifests").is_dir(),
          "run from the repository root")
    return root


def interpreter():
    return [sys.executable, "-I", "-B", *["-O"] * sys.flags.optimize]


def child(root, work, args, expect_ok=True):
    done = subprocess.run([*interpreter(), *args], cwd=work, capture_output=True, timeout=TIMEOUT)
    if expect_ok:
        check(done.returncode == 0, f"{Path(args[0]).name} exited {done.returncode}: "
              + done.stderr.decode("utf-8", "replace")[-400:])
        check(done.stdout.strip(), f"{Path(args[0]).name} printed nothing")
    return done


def packet_pins(packet):
    """The mapping of pinned source hashes inside a packet."""
    holder = packet.get("meta", packet.get("config"))
    check(isinstance(holder, dict), "packet has no meta/config block")
    pins = holder.get("sources", holder.get("source_sha256"))
    check(isinstance(pins, dict) and pins, "packet has no source pins")
    return pins


def stage_sources(root, stage, pins):
    """Copy the worker sources into ``stage`` in the byte form that each pin names.

    A pin is the SHA-256 of the exact file bytes that produced the packet.  The
    repository stores LF bytes; some packets (Phase 58) were sealed from a
    CRLF working copy of the same text.  A pin is accepted only if the LF bytes
    or their mechanical CRLF presentation hash to it; anything else fails.
    Returns the sorted names that needed the CRLF presentation.
    """
    stage.mkdir()
    for path in root.joinpath("scripts").glob("phase5[7-9]_*.py"):
        stage.joinpath(path.name).write_bytes(path.read_bytes())
    for path in root.joinpath("scripts").glob("phase60_*.py"):
        stage.joinpath(path.name).write_bytes(path.read_bytes())
    crlf = []
    for name, digest in sorted(pins.items()):
        source = root / "scripts" / name
        check(PATTERN.fullmatch("scripts/" + name) and source.is_file()
              and not source.is_symlink() and source.resolve().parent == root / "scripts",
              "invalid source pin path")
        raw = source.read_bytes()
        if sha(raw) == digest:
            continue
        check(b"\r" not in raw, f"source pin differs for {name}")
        presented = raw.replace(b"\n", b"\r\n")
        check(sha(presented) == digest, f"source pin differs for {name}")
        stage.joinpath(name).write_bytes(presented)
        crlf.append(name)
    return crlf


def replay_job(root, work, phase, job):
    packet_path = root / "notes" / f"phase{phase}" / "manifests" / PACKETS[phase][job]
    raw = packet_path.read_bytes()
    packet = json.loads(raw)
    pins = packet_pins(packet)
    stage = work / f"stage-{job}"
    crlf = stage_sources(root, stage, pins)  # preserves every source pin
    worker = stage / f"phase{phase}_hail_worker.py"
    # Fail closed: a packet with one altered source pin must be rejected.
    name = sorted(pins)[0]
    pins[name] = ("0" if pins[name][0] != "0" else "1") + pins[name][1:]
    bad = work / f"tampered-{job}.json"
    bad.write_text(json.dumps(packet))
    rejected = child(root, work, [str(worker), job, "replay", str(bad)], expect_ok=False)
    check(rejected.returncode != 0, f"tampered packet accepted for {job}")
    done = child(root, work, [str(worker), job, "replay", str(packet_path)])
    return {"job": job, "packet_sha256": sha(raw), "source_pins": len(pins), "crlf_presented": crlf,
            "tamper_rejected": True, "replay_stdout_sha256": sha(done.stdout)}


def crosscheck(root, work):
    manifests = root / "notes" / "phase60" / "manifests"
    script = root / "scripts" / "phase60_hail_crosscheck.py"
    done = child(root, work, [str(script), str(manifests)])
    shipped = json.loads(manifests.joinpath("w1-hail-crosscheck.json").read_bytes())
    check(json.loads(done.stdout) == shipped, "cross-check output differs from the shipped receipt")
    # Tamper with one residue label of the log packet: the independent clock must object.
    mutated = work / "mutated"
    mutated.mkdir()
    for name in PACKETS["60"].values():
        mutated.joinpath(name).write_bytes(manifests.joinpath(name).read_bytes())
    path = mutated / PACKETS["60"]["p60-ln2-same-rows"]
    data = json.loads(path.read_bytes())
    row = data["stages"][0]["result"]["rows"][0]
    row["L"] = (row["L"] + 1) % 4
    path.write_text(json.dumps(data))
    bad = child(root, work, [str(script), str(mutated)], expect_ok=False)
    check(bad.returncode != 0, "mutated cross-check input accepted")
    return {"crosscheck_stdout_sha256": sha(done.stdout), "matches_shipped_receipt": True,
            "mutation_rejected": True}


def main(argv):
    check(len(argv) == 2 and PATTERN.fullmatch(argv[1]), "usage: replay57.py scripts/phase<57-60>_<name>.py")
    root = find_root()
    script = root / argv[1]
    check(script.is_file() and not script.is_symlink() and script.resolve().parent == root / "scripts",
          f"{argv[1]} is not a regular repository script")
    base = script.stem
    phase = base[5:7]
    report = {"script": argv[1], "script_sha256": sha(script.read_bytes()), "replays": []}
    with tempfile.TemporaryDirectory(prefix="replay57-") as scratch:
        work = Path(scratch)
        if base in WORKERS or base in KERNELS:
            jobs = list(PACKETS[phase]) if base in WORKERS else KERNELS[base]
            if base in NO_ARGUMENT_AUDITS:
                report["no_argument_stdout_sha256"] = sha(child(root, work, [str(script)]).stdout)
            for job in jobs:
                report["replays"].append(replay_job(root, work, phase, job))
        elif base == "phase60_hail_crosscheck":
            report.update(crosscheck(root, work))
        else:  # a standalone verifier: the historical no-argument command is the genuine check
            report["stdout_sha256"] = sha(child(root, work, [str(script)]).stdout)
        if base == "phase60_hail_worker":
            report.update(crosscheck(root, work))
    report["status"] = "verified"
    print(json.dumps(report, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except (Failure, subprocess.TimeoutExpired, OSError, ValueError, KeyError, IndexError) as error:
        print(f"replay57: FAIL {type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)
