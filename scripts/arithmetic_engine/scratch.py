"""Run an explicit, bounded occurrence manifest in a fresh private database."""

from contextlib import closing, contextmanager
from fractions import Fraction
import os
from pathlib import Path
import re
import sqlite3
import stat
import subprocess
import sys
from tempfile import mkdtemp

from representation_synthesis import fields, integer, rational

from .config import Config, inside, plain_file, state_subdirectory
from .phase46_occurrence import FINITE_OBJECTIVES, OBJECTIVES, PHASE46_ADAPTERS, require
from .requests_queue import MAX_REQUEST_BYTES, validate
from .verifier import ROOT, certify, decode, digest, encode, replay, source_record


MANIFEST_SCHEMA = 1
OUTPUT_FORMAT = "arithmetic-engine-certificate-v1"
MAX_OUTPUT_BYTES = 2 * 1024 * 1024
MAX_RUNS_PER_STATE = 1024
MAX_WORKER_INPUT_BYTES = MAX_REQUEST_BYTES * 6 + 4096
IDENTITY = re.compile(r"[0-9a-f]{64}")
FAILURE_STATUSES = {"certificate_budget_exceeded", "wall_budget_exceeded", "worker_failed"}
EVIDENCE = {"Finite certificate", "Paper proof", "Conditional"}
METRICS = {"count_lower", "lower_frequency", "conditional_lower_frequency", "finite_coverage", "finite_lower_frequency",
           "destination_order", "discrepancy_lower"}


def manifest_body(path):
    with path.open("rb") as handle:
        body = handle.read(MAX_REQUEST_BYTES + 1)
    if len(body) > MAX_REQUEST_BYTES:
        raise ValueError("scratch manifest exceeds 65536 bytes")
    return decode(body.decode("utf-8-sig"))


def validate_manifest(manifest, source):
    names = "schema objective search_domain resource_budget checker_revision acceptance_criteria output_format"
    fields(manifest, names, required=names, label="scratch manifest")
    integer(manifest["schema"], "manifest schema", MANIFEST_SCHEMA, MANIFEST_SCHEMA)
    objective = manifest["objective"]
    if not isinstance(objective, str) or objective not in OBJECTIVES:
        raise ValueError("scratch objective must be a Phase 46 research objective")
    if manifest["checker_revision"] != source["checker_sha256"]:
        raise ValueError("manifest checker_revision must equal the current checker SHA-256")
    if manifest["output_format"] != OUTPUT_FORMAT:
        raise ValueError(f"output_format must be {OUTPUT_FORMAT}")
    domain, budget, criteria = (manifest[key] for key in ("search_domain", "resource_budget", "acceptance_criteria"))
    fields(domain, "adapter inputs", required="adapter inputs", label="search_domain")
    fields(budget, "max_candidates max_wall_seconds max_certificate_bytes",
           required="max_candidates max_wall_seconds max_certificate_bytes", label="resource_budget")
    fields(criteria, "evidence minimum", required="evidence", label="acceptance_criteria")
    if not isinstance(criteria["evidence"], str) or criteria["evidence"] not in EVIDENCE:
        raise ValueError("acceptance_criteria.evidence must be a supported evidence label")
    if criteria["evidence"] == "Finite certificate" and objective not in FINITE_OBJECTIVES:
        raise ValueError("Finite certificate evidence requires a finite scratch objective")
    if "minimum" in criteria:
        minimum = criteria["minimum"]
        fields(minimum, "metric value", required="metric value", label="acceptance minimum")
        if not isinstance(minimum["metric"], str) or minimum["metric"] not in METRICS:
            raise ValueError("unknown acceptance metric")
        if rational(minimum["value"]) < 0:
            raise ValueError("acceptance minimum must be nonnegative")
    if not isinstance(domain["adapter"], str) or domain["adapter"] not in PHASE46_ADAPTERS:
        raise ValueError("scratch accepts only the five bounded Phase 46 adapters")
    integer(budget["max_certificate_bytes"], "max_certificate_bytes", 1024, MAX_OUTPUT_BYTES)
    validate(dict(domain, max_candidates=budget["max_candidates"], max_wall_seconds=budget["max_wall_seconds"]))
    identities = sorted(digest(candidate) for candidate in domain["inputs"])
    if len(set(identities)) != len(identities):
        raise ValueError("scratch search domain contains duplicate inputs")
    return digest([MANIFEST_SCHEMA, source["checker_sha256"], objective, domain["adapter"], identities, criteria])


def checked_root(path, production):
    absolute = path.expanduser().absolute()
    if ".." in absolute.parts or any(inside(absolute.resolve(), root) for root in production):
        raise ValueError("scratch storage must be outside the permanent data directory")
    for component in (*reversed(absolute.parents), absolute):
        try:
            info = component.lstat()
        except FileNotFoundError:
            continue
        if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError("scratch storage requires a directory path free of links")
    return absolute


@contextmanager
def exclusive_slot(path):
    # The OS releases the slot if a client exits.
    try:
        if plain_file(path).st_nlink != 1:
            raise ValueError("scratch slot must be an unlinked regular file")
    except FileNotFoundError:
        pass
    with path.open("a+b") as slot:
        slot.seek(0)
        try:
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(slot.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(slot, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise ValueError("a scratch search is already running for this operational state") from error
        yield


def control_directory():
    config = Config.load()
    production = {config.data_dir, (Path.home() / "NormalitySearch").resolve()}
    return checked_root(state_subdirectory(config, "phase46-scratch-v1"), production), production


def claim_status(claim, production):
    checked_root(claim, production)
    if not claim.exists():
        return None
    completed = False
    for marker in claim.iterdir():
        require(marker.name in {"location", "completed"} and plain_file(marker).st_nlink == 1,
                "unexpected entry in scratch claim")
        completed |= marker.name == "completed"
    return "completed" if completed else "unfinished"


def scratch_claims(action):
    require(action in {"list", "prune-failed", "clear-scratch-claims"}, "unknown scratch claim action")
    control, production = control_directory()
    report = dict(claims=[], removed=[], skipped=[])
    if not control.exists():
        return report
    with exclusive_slot(control / "run.lock"):
        claims = checked_root(control / "claims", production)
        if not claims.exists():
            return report
        for claim in sorted(claims.iterdir()):
            try:
                require(IDENTITY.fullmatch(claim.name), "unexpected scratch claim name")
                status = claim_status(claim, production)
            except ValueError:
                report["skipped"].append(claim.name)
                continue
            if action == "clear-scratch-claims" or action == "prune-failed" and status == "unfinished":
                for marker in claim.iterdir():
                    marker.unlink()
                claim.rmdir()
                report["removed"].append(claim.name)
            else:
                report["claims"].append(dict(id=claim.name, status=status))
    return report


def rejection_reason(certificate, manifest):
    result = certificate["result"]
    criteria = manifest["acceptance_criteria"]
    if (result["mathematical_evidence"] != criteria["evidence"]
            or manifest["objective"] not in result["occurrence"]["objectives"]):
        return "declared objective or evidence did not match"
    minimum = criteria.get("minimum")
    if minimum is not None:
        metric = result["witness"].get(minimum["metric"])
        if metric is None or Fraction(metric) < rational(minimum["value"]):
            return "certificate did not meet the exact minimum"
    return None


def evaluate(manifest, source):
    domain = manifest["search_domain"]
    cap = manifest["resource_budget"]["max_certificate_bytes"]
    certificates, rejected = [], []
    used = 0
    for index, spec in enumerate(domain["inputs"]):
        try:
            certificate = certify(domain["adapter"], spec, source)
            reason = rejection_reason(certificate, manifest)
            if reason is not None:
                rejected.append(dict(index=index, reason=reason))
                continue
            size = len(encode(certificate).encode("utf-8"))
            if used + size > cap:
                return dict(status="certificate_budget_exceeded", certificates=[], rejected=rejected, evaluated=index + 1)
        except (ValueError, TypeError, RuntimeError) as error:
            rejected.append(dict(index=index, reason=str(error)[:256]))
        else:
            certificates.append(certificate)
            used += size
    return dict(status="completed", certificates=certificates, rejected=rejected, evaluated=len(domain["inputs"]))


def run_worker(manifest, source):
    body = encode([manifest, source]).encode("ascii")
    require(len(body) <= MAX_WORKER_INPUT_BYTES, "canonical scratch worker input exceeds its byte limit")
    command = [sys.executable, *(["-O"] * sys.flags.optimize), "-m", "arithmetic_engine.scratch"]
    try:
        completed = subprocess.run(command, cwd=ROOT / "scripts", input=body,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
                                   timeout=manifest["resource_budget"]["max_wall_seconds"])
    except subprocess.TimeoutExpired:
        return dict(status="wall_budget_exceeded", certificates=[], rejected=[], evaluated=None)
    if completed.returncode:
        return dict(status="worker_failed", certificates=[], rejected=[], evaluated=None,
                    message=completed.stderr.decode("utf-8", errors="replace")[-2048:])
    return decode(completed.stdout)


def verified_output(worker, manifest, source):
    names = "status certificates rejected evaluated"
    fields(worker, names + " message", required=names, label="scratch worker receipt")
    status, certificates, rejected = (worker[key] for key in ("status", "certificates", "rejected"))
    require(isinstance(status, str) and status in FAILURE_STATUSES | {"completed"}
            and isinstance(certificates, list) and isinstance(rejected, list), "invalid worker result")
    if status != "completed":
        require(not certificates, "unfinished worker result included certificates")
        return []
    domain = manifest["search_domain"]
    candidates = {digest(candidate): index for index, candidate in enumerate(domain["inputs"])}
    size = len(candidates)
    integer(worker["evaluated"], "completed candidate count", size, size)
    pending = set(range(size))
    for entry in rejected:
        fields(entry, "index reason", required="index reason", label="worker rejection")
        index = integer(entry["index"], "rejected candidate index", 0, size - 1)
        require(index in pending and isinstance(entry["reason"], str), "invalid worker rejection")
        pending.remove(index)
    used = 0
    verified = []
    for certificate in certificates:
        key = certificate.get("id") if isinstance(certificate, dict) else None
        require(isinstance(key, str) and IDENTITY.fullmatch(key), "invalid worker certificate id")
        require(certificate.get("source_revision") == source and certificate.get("adapter") == domain["adapter"],
                "worker certificate differs from the manifest checker or adapter")
        index = candidates.get(digest(certificate.get("input")))
        require(index in pending, "worker certificate duplicates a candidate or falls outside the manifest")
        pending.remove(index)
        data = encode(certificate)
        used += len(data)
        require(used <= manifest["resource_budget"]["max_certificate_bytes"], "worker certificates exceed the byte limit")
        replay(certificate)
        require(rejection_reason(certificate, manifest) is None, "worker certificate failed the acceptance criteria")
        verified.append((key, data))
    require(not pending, "worker result omitted candidates")
    return verified


def scratch_run(manifest, scratch_dir=None):
    control, production = control_directory()
    destination = checked_root(scratch_dir if scratch_dir is not None else control / "runs", production)
    require(not inside(destination, control / "claims"), "scratch runs must be outside the claim registry")
    source = source_record()
    identity = validate_manifest(manifest, source)
    control.mkdir(mode=0o700, parents=True, exist_ok=True)
    with exclusive_slot(control / "run.lock"):
        claims = checked_root(control / "claims", production)
        claims.mkdir(mode=0o700, exist_ok=True)
        claim = claims / identity
        status = claim_status(claim, production)
        if status == "completed":
            raise ValueError("duplicate scratch submission")
        if status is None and sum(1 for _ in claims.iterdir()) >= MAX_RUNS_PER_STATE:
            raise ValueError("scratch submission registry has reached capacity")
        destination.mkdir(mode=0o700, parents=True, exist_ok=True)
        claim.mkdir(mode=0o700, exist_ok=True)
        directory = Path(mkdtemp(prefix="run-", dir=destination))
        database = directory / "scratch.sqlite"
        with closing(sqlite3.connect(database, timeout=0)) as db:
            with db:
                db.execute("CREATE TABLE run (id TEXT PRIMARY KEY, manifest TEXT NOT NULL, receipt TEXT NOT NULL)")
                db.execute("CREATE TABLE certificates (id TEXT PRIMARY KEY, certificate TEXT NOT NULL)")
                db.execute("INSERT INTO run VALUES (?, ?, ?)", (identity, encode(manifest), '{"status":"started"}'))
            try:
                worker = run_worker(manifest, source)
                certificates = verified_output(worker, manifest, source)
            except (ValueError, TypeError, RuntimeError) as error:
                worker = dict(status="worker_failed", rejected=[], evaluated=None, message=str(error)[:2048])
                certificates = []
            paths = []
            with db:
                for key, data in certificates:
                    path = directory / f"{key}.json"
                    path.write_text(data, encoding="utf-8")
                    paths.append(str(path))
                    db.execute("INSERT INTO certificates VALUES (?, ?)", (key, data))
                receipt = dict(worker, id=identity, database=str(database), certificates=paths, source_revision=source)
                db.execute("UPDATE run SET receipt = ? WHERE id = ?", (encode(receipt), identity))
        if receipt["status"] == "completed":
            (claim / "completed").touch(mode=0o600, exist_ok=False)
        return receipt


if __name__ == "__main__":
    body = sys.stdin.buffer.read(MAX_WORKER_INPUT_BYTES + 1)
    require(len(body) <= MAX_WORKER_INPUT_BYTES, "canonical scratch worker input exceeds its byte limit")
    submitted, checker = decode(body)
    validate_manifest(submitted, checker)
    print(encode(evaluate(submitted, checker)), flush=True)
