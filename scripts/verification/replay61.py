#!/usr/bin/env python3
"""Replay driver for the argument-requiring Phase 61-63 finite-certificate workers.

Run from the repository root with exactly one argument, the worker to exercise:

    python3 -I -B scripts/verification/replay61.py scripts/phase61_hail_worker.py
    python3 -I -B scripts/verification/replay61.py scripts/phase62_hail_worker.py
    python3 -I -B scripts/verification/replay61.py scripts/phase63_hail_worker.py
    python3 -I -B scripts/verification/replay61.py scripts/phase61_hail_checks.py

Each target is run through its real command-line interface, in a fresh temporary
directory that also serves as the process home directory, with the interpreter
flags (-I -B and any -O) of this driver.  Nothing outside that directory is read
or written, and no network, credentials or private ledgers are involved.

What is exercised (finite exact arithmetic only; each result is a finite
certificate and says nothing about an infinite statement):

* phase61_hail_worker.py: for each of its four jobs, the stages are recomputed and
  their hashes compared with the committed packet in notes/phase61/manifests; where
  the whole job is cheap it is sealed, exported byte for byte against the committed
  packet and replayed.  The 2187 stage of p61-ln2-cells (about 130 CPU seconds) is
  not recomputed here; it is reached only by the opt-in mode of phase61_hail_checks.py.
* phase62_hail_worker.py: the same cycle for its four jobs against the committed
  Phase 62 packets, with the single-CPU, nice and sealed-snapshot constraints the
  worker itself enforces.
* phase63_hail_worker.py: manifest, resumable run, seal, export and an independent
  replay of each of its four jobs.  No committed packet exists for Phase 63; the
  replay recomputes both stages from scratch and compares bytes with the export.
* phase61_hail_checks.py: the Phase 61 quadratic job is run and sealed, and the
  checker's own carry comparison is applied to it against the published Phase 60
  carry packet (identified by its SHA-256), with an altered packet rejected.  The
  logarithm anchor half of the checker needs the 2187 stage of p61-ln2-cells, which
  uses essentially the worker's whole 145 CPU-second cap; it runs only when the
  environment variable REPLAY61_HEAVY=1 is set, through the checker's command line.

At most two pipelines run at once.  Standard output is deterministic: it carries no
timings, paths or process identifiers (timings go to standard error).

Negative controls are included: altered packets, a stale manifest, a repeated seal
and a writable snapshot must each be rejected by the worker.
"""

import concurrent.futures
import hashlib
import json
import multiprocessing
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from runpy import run_path

try:
    import fcntl  # noqa: F401  (the workers need POSIX file locking)
    import resource  # noqa: F401
except ImportError:  # pragma: no cover
    sys.exit("replay61: a POSIX system is required (the workers use fcntl and resource)")

TARGETS = ("phase61_hail_worker.py", "phase61_hail_checks.py",
           "phase62_hail_worker.py", "phase63_hail_worker.py")
STEP_TIMEOUT = 400
MAX_PARALLEL = 2
HEAVY = os.environ.get("REPLAY61_HEAVY") == "1"
OLD_CARRY = "notes/phase60/manifests/p60-quad-opp-carry-results.json"
OLD_CARRY_SHA256 = "670125b0bfdd0617ef5fe72822150a8b5a44718ae573391946745dcd158318bf"
P61_JOBS = ("p61-pi-machin-bbp", "p61-quad-mod-charge", "p61-phi-exits", "p61-ln2-cells")
P62_JOBS = ("p62-ternary-shallow", "p62-ln2-pairs", "p62-quad-gate", "p62-multibase")
P63_CPUS = {"p63-quad": 8, "p63-ln2": 7, "p63-e": 9, "p63-pi": 6}
CHEAP_61 = ("p61-pi-machin-bbp", "p61-quad-mod-charge")
# Stages of p61-ln2-cells run here; the 2187 stage is left to phase61_hail_checks.py.
LN2_BOUNDED = 4


class ReplayError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ReplayError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def log(message):
    print(message, file=sys.stderr, flush=True)


class Sandbox:
    """A resolved temporary directory used as HOME and scratch space for one pipeline."""

    def __init__(self, root, label):
        self.root = root
        self.dir = Path(os.path.realpath(tempfile.mkdtemp(prefix="replay61-" + label + "-")))
        self.home = self.dir / "home"
        self.home.mkdir()
        self.cpu = None

    def close(self):
        size = sum(f.stat().st_size for f in self.dir.rglob("*") if f.is_file())
        log("scratch %s: %.1f MiB" % (self.dir.name.split("-")[1], size / 1048576))
        shutil.rmtree(self.dir, ignore_errors=True)

    def env(self):
        return {"HOME": str(self.home), "TMPDIR": str(self.dir), "LC_ALL": "C", "PATH": os.defpath}

    def interpreter(self):
        return [sys.executable, "-I", "-B"] + ["-O"] * sys.flags.optimize

    def single_cpu(self):
        if self.cpu is None:
            return None
        cpu = self.cpu

        def prepare():
            os.sched_setaffinity(0, {cpu})
            current = os.getpriority(os.PRIO_PROCESS, 0)
            if current < 10:
                os.nice(10 - current)
        return prepare

    def run(self, script, *args, expect_ok=True, stdin_free=True):
        command = self.interpreter() + [str(self.root / "scripts" / script)] + [str(a) for a in args]
        try:
            done = subprocess.run(command, cwd=str(self.root), env=self.env(), capture_output=True,
                                  stdin=subprocess.DEVNULL, timeout=STEP_TIMEOUT,
                                  preexec_fn=self.single_cpu())
        except subprocess.TimeoutExpired:
            raise ReplayError("timed out after %d s: %s %s" % (STEP_TIMEOUT, script, " ".join(map(str, args))))
        if expect_ok:
            require(done.returncode == 0, "%s %s failed (exit %d): %s" % (
                script, " ".join(map(str, args[:2])), done.returncode,
                done.stderr.decode("utf-8", "replace")[-600:]))
        else:
            require(done.returncode != 0, "%s %s unexpectedly accepted altered input" % (
                script, " ".join(map(str, args[:2]))))
        return done

    def reject(self, script, message, *args):
        """Run an altered input that the worker must refuse, naming its refusal."""
        done = self.run(script, *args, expect_ok=False)
        text = done.stderr.decode("utf-8", "replace")
        require(message in text, "refused for a different reason than %r: %s" % (message, text[-400:]))


def json_lines(data):
    return [json.loads(line) for line in data.decode().splitlines() if line.startswith("{")]


def read_committed(root, relative):
    data = (root / relative).read_bytes()
    return data, json.loads(data)


def assign_cpus(count):
    available = sorted(os.sched_getaffinity(0))
    require(len(available) >= 1, "no usable CPU")
    return [available[index % len(available)] for index in range(count)]


# ---------------------------------------------------------------- Phase 61 / 62


def worker_pipeline(root, worker, job, family, cpu, bounded_stages):
    """Recompute one job of the Phase 61 or Phase 62 worker and compare with the packet."""
    sandbox = Sandbox(root, job)
    sandbox.cpu = cpu
    notes = []
    try:
        committed_bytes, committed = read_committed(
            root, "notes/%s/manifests/%s-results.json" % (family, job))
        names = [stage["name"] for stage in committed["stages"]]
        if family == "phase62":
            base = sandbox.home / "NormalityRuns" / "phase62"
            workdir, snapshots = base / "jobs" / job, base / "snapshots"
            snapshots.mkdir(parents=True)
            workdir.parent.mkdir(parents=True, exist_ok=True)
        else:
            workdir, snapshots = sandbox.dir / "jobs" / job, sandbox.dir / "snapshots"
            snapshots.mkdir()
        snapshot = snapshots / (job + ".sqlite")

        def check_stages(output, expected):
            lines = [line for line in json_lines(output) if "stage" in line]
            require([line["stage"] for line in lines] == [s["name"] for s in expected],
                    "unexpected stage sequence for " + job)
            for line, stage in zip(lines, expected):
                require(line["sha256"] == stage["sha256"], "stage %s of %s differs from the committed hash"
                        % (stage["name"], job))

        if bounded_stages is not None:
            # Resume across two invocations, then compare the recomputed stage hashes.
            half = bounded_stages // 2
            first = sandbox.run(worker, job, "run", workdir, "--stages", half)
            second = sandbox.run(worker, job, "run", workdir, "--stages", bounded_stages - half)
            check_stages(first.stdout, committed["stages"][:half])
            check_stages(second.stdout, committed["stages"][half:bounded_stages])
            sandbox.reject(worker, "incomplete", job, "seal", workdir, "--snapshot", snapshot)
            notes.append("%s: %d of %d stages recomputed, resumed and matched" % (job, bounded_stages, len(names)))
            return notes

        run = sandbox.run(worker, job, "run", workdir)
        check_stages(run.stdout, committed["stages"])
        sealed = sandbox.run(worker, job, "seal", workdir, "--snapshot", snapshot)
        require(oct(snapshot.stat().st_mode & 0o777) == "0o444", "snapshot is not read-only")
        require(json_lines(sealed.stdout)[0]["sha256"] == sha256(snapshot.read_bytes()), "seal digest")
        exported = sandbox.run(worker, job, "export", snapshot)
        require(exported.stdout == committed_bytes, "export differs from the committed packet for " + job)
        first_stage = sandbox.run(worker, job, "detail", snapshot, "--name", names[0])
        require(len(first_stage.stdout) > 0 and json.loads(first_stage.stdout) is not None, "empty detail")
        sandbox.reject(worker, "snapshot already exists", job, "seal", workdir, "--snapshot", snapshot)
        writable = snapshots / "writable.sqlite"
        shutil.copyfile(str(snapshot), str(writable))
        os.chmod(str(writable), 0o644)
        sandbox.reject(worker, "snapshot permissions", job, "export", writable)
        if job in CHEAP_61 or family == "phase62":
            receipt = sandbox.dir / "receipt.json"
            receipt.write_bytes(exported.stdout)
            verified = json_lines(sandbox.run(worker, job, "replay", receipt).stdout)[-1]
            require(verified["verified"] is True and verified["packet_sha256"] == sha256(committed_bytes),
                    "replay did not verify the committed packet")
            notes.append("%s: sealed, exported byte for byte, replayed" % job)
            if job in ("p61-pi-machin-bbp", "p62-ternary-shallow"):
                altered = bytearray(committed_bytes)
                altered[len(altered) // 2] ^= 1
                receipt.write_bytes(bytes(altered))
                sandbox.reject(worker, "replayed packet differs", job, "replay", receipt)
                notes.append("%s: one-bit alteration of the packet rejected" % job)
        else:
            notes.append("%s: recomputed, sealed and exported byte for byte" % job)
        return notes
    finally:
        sandbox.close()


def phase61_worker(root):
    pool = []
    for job in P61_JOBS:
        pool.append((job, LN2_BOUNDED if job == "p61-ln2-cells" else None))
    return [(worker_pipeline, (root, "phase61_hail_worker.py", job, "phase61", None, bounded))
            for job, bounded in pool]


def phase62_worker(root):
    cpus = assign_cpus(len(P62_JOBS))
    return [(worker_pipeline, (root, "phase62_hail_worker.py", job, "phase62", cpu, None))
            for job, cpu in zip(P62_JOBS, cpus)]


# ---------------------------------------------------------------- Phase 63


def phase63_pipeline(root, job, cpu, with_negatives):
    sandbox = Sandbox(root, job)
    sandbox.cpu = cpu
    worker = "phase63_hail_worker.py"
    try:
        base = sandbox.home / "NormalityRuns" / "phase63"
        for name in ("manifests", "jobs", "snapshots", "receipts"):
            (base / name).mkdir(parents=True)
        manifest = sandbox.run(worker, job, "manifest").stdout
        require(json.loads(manifest)["job"] == job, "manifest names another job")
        (base / "manifests" / (job + ".json")).write_bytes(manifest)
        workdir, snapshot = base / "jobs" / job, base / "snapshots" / (job + ".sqlite")
        if with_negatives:
            stale = base / "manifests" / (job + ".json")
            stale.write_bytes(manifest.replace(b'"stages"', b'"stagez"', 1))
            sandbox.reject(worker, "preregistration mismatch", job, "run", workdir)
            stale.write_bytes(manifest)
        first = json_lines(sandbox.run(worker, job, "run", workdir, "--stages", 1).stdout)
        second = json_lines(sandbox.run(worker, job, "run", workdir, "--stages", 1).stdout)
        require(len(first[0]["retained"]) == 0 and len(second[0]["retained"]) == 1,
                "the run did not resume from its checkpoint")
        sealed = json_lines(sandbox.run(worker, job, "seal", workdir, "--snapshot", snapshot).stdout)[-1]
        require(sealed["integrity_check"] == "ok" and sealed["mode"] == "0444", "seal report")
        exported = sandbox.run(worker, job, "export", snapshot).stdout
        receipt = base / "receipts" / (job + ".json")
        receipt.write_bytes(exported)
        verified = json_lines(sandbox.run(worker, job, "replay", receipt).stdout)[-1]
        require(verified["verified"] is True and verified["packet_sha256"] == sha256(exported),
                "independent replay did not reproduce the export")
        notes = ["%s: manifest, resumed run, seal, export and independent replay agree" % job]
        if with_negatives:
            sandbox.reject(worker, "snapshot already exists", job, "seal", workdir, "--snapshot", snapshot)
            altered = bytearray(exported)
            altered[len(altered) // 2] ^= 1
            receipt.write_bytes(bytes(altered))
            sandbox.reject(worker, "replay differs", job, "replay", receipt)
            notes.append("%s: repeated seal and a one-bit altered receipt rejected" % job)
        return notes
    finally:
        sandbox.close()


def phase63_worker(root):
    available = os.sched_getaffinity(0)
    missing = sorted(cpu for cpu in P63_CPUS.values() if cpu not in available)
    require(not missing, "phase63_hail_worker.py pins each job to a fixed logical CPU (6-9); "
            "CPU(s) %s are not available to this process" % missing)
    return [(phase63_pipeline, (root, job, cpu, job == "p63-pi")) for job, cpu in P63_CPUS.items()]


# ---------------------------------------------------------------- Phase 61 checker


def checks_pipeline(root):
    sandbox = Sandbox(root, "checks")
    worker, checker = "phase61_hail_worker.py", "phase61_hail_checks.py"
    try:
        old = root / OLD_CARRY
        require(sha256(old.read_bytes()) == OLD_CARRY_SHA256, "committed Phase 60 packet has changed")
        altered = bytearray(old.read_bytes())
        altered[len(altered) // 2] ^= 1
        bad = sandbox.dir / "altered-carry.json"
        bad.write_bytes(bytes(altered))
        base = sandbox.dir / "base"
        (base / "snapshots").mkdir(parents=True)
        jobs = ("p61-quad-mod-charge", "p61-ln2-cells") if HEAVY else ("p61-quad-mod-charge",)
        for job in jobs:
            workdir = sandbox.dir / "jobs" / job
            if job == "p61-ln2-cells":
                # Resume at the last packet. Each invocation enforces the original CPU cap.
                sandbox.run(worker, job, "run", workdir, "--stages", 4)
                sandbox.run(worker, job, "run", workdir, "--stages", 1)
            else:
                sandbox.run(worker, job, "run", workdir)
            sandbox.run(worker, job, "seal", workdir, "--snapshot", base / "snapshots" / (job + ".sqlite"))
        if HEAVY:
            result = json.loads(sandbox.run(checker, base, old).stdout)
            require(result["evidence"] == "Finite certificate", "evidence label")
            require(result["phase60_carry_packet_sha256"] == OLD_CARRY_SHA256, "carry packet pin")
            carries = result["carry_overlap"]
            require([row["q"] for row in result["absolute_log_anchor"]] == [27, 81, 243, 729, 2187],
                    "logarithm anchor rows")
            sandbox.reject(checker, "published Phase 60 carry packet hash", base, bad)
            note = "full command line: logarithm anchor verified for q = 27..2187; altered packet rejected"
        else:
            # The checker's own comparison function, applied to the sealed quadratic snapshot.
            module = run_path(str(root / "scripts" / checker))
            carries = module["compare_carries"](base, old)
            try:
                module["compare_carries"](base, bad)
            except ValueError as error:
                require("hash" in str(error), "unexpected refusal: %s" % error)
            else:
                raise ReplayError("altered Phase 60 packet was accepted")
            note = "logarithm anchor not run (set REPLAY61_HEAVY=1); altered packet rejected"
        for name in ("sqrt2", "phi"):
            require(carries[name]["equal_carries"] == 32768 and carries[name]["equal_binary_digits"] == 32768,
                    "carry overlap length")
        return ["phase61_hail_checks: Phase 60 and Phase 61 carry columns agree on 32768 columns for "
                "sqrt2 and phi; " + note]
    finally:
        sandbox.close()


# ---------------------------------------------------------------- main


def run_job(item):
    function, args = item
    begin = time.monotonic()
    try:
        return function(*args)
    finally:
        log("pipeline %s %s: %.0f s" % (function.__name__, args[1] if len(args) > 1 else "", time.monotonic() - begin))


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: replay61.py scripts/<worker>.py   (one of: %s)" % ", ".join(
            "scripts/" + name for name in TARGETS))
    root = Path.cwd()
    target = argv[1].replace("\\", "/")
    name = target[len("scripts/"):] if target.startswith("scripts/") else None
    if name not in TARGETS or not (root / target).is_file():
        sys.exit("replay61: unsupported target %r; run from the repository root with one of: %s" % (
            argv[1], ", ".join("scripts/" + t for t in TARGETS)))
    start = time.monotonic()
    plans = {"phase61_hail_worker.py": phase61_worker, "phase62_hail_worker.py": phase62_worker,
             "phase63_hail_worker.py": phase63_worker}
    try:
        jobs = [(checks_pipeline, (root,))] if name == "phase61_hail_checks.py" else plans[name](root)
        context = multiprocessing.get_context("fork")
        with concurrent.futures.ProcessPoolExecutor(max_workers=MAX_PARALLEL, mp_context=context) as pool:
            futures = [pool.submit(run_job, job) for job in jobs]
            errors, notes = [], []
            for future in futures:
                try:
                    notes.extend(future.result())
                except ReplayError as error:
                    errors.append(str(error))
    except ReplayError as error:
        errors, notes = [str(error)], []
    for note in notes:
        print("ok  " + note)
    for error in errors:
        print("FAIL " + error, file=sys.stderr)
    status = "FAILED" if errors else "passed"
    print("replay61 %s: %s, %d checks, %d failures" % (status, target, len(notes), len(errors)))
    log("elapsed %.0f s" % (time.monotonic() - start))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
