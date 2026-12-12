"""SQLite checkpoints, candidate deduplication and interval Pareto screening."""

from collections import Counter
from contextlib import nullcontext
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import sqlite3
import sys
from time import time_ns

from .analysis import coverage, rankings
from .ingest import readonly
from .migration import SCHEMA_VERSION, migrate, schema_version
from .resources import MIB, resource_report, resume_command
from .runtime import SECOND, assess, heartbeat_expired, stale_reason
from .search import UNEVALUATED
from .sqlite_access import checkpoint, connect, snapshot
from .verifier import digest, encode

RESUMABLE = {"queued", "paused", "interrupted", "resource_limited", "stale", "domain_enumerated_unevaluated"}


class DiskBudget(ValueError):
    """An existing database cannot fit under the configured SQLite page ceiling."""


def frontier_objectives(record):
    return json.loads(record)["objectives"]


def incomplete_records(db, identity, *, unresolved=True, limit=-1):
    if schema_version(db) < 4:
        return []
    condition = "AND retry_status <> 'resolved'" if unresolved else ""
    rows = db.execute(f"""SELECT * FROM incomplete_evaluations WHERE job_id=? {condition}
        ORDER BY work_unit_index, length(sub_rank), sub_rank LIMIT ?""", (identity, limit)).fetchall()
    return [decode_receipt(row) for row in rows]


def decode_receipt(row):
    return dict(row, input_json=json.loads(row["input_json"]),
                required_resource_json=json.loads(row["required_resource_json"]))


def pending_receipts(db, identity):
    """Page exact inputs by their unique position, releasing each read before retrying."""
    last = (-1, "")
    while True:
        rows = db.execute("""SELECT * FROM incomplete_evaluations WHERE job_id=? AND retry_status <> 'resolved'
            AND (work_unit_index, COALESCE(sub_rank,'')) > (?,?)
            ORDER BY work_unit_index, COALESCE(sub_rank,'') LIMIT 32""", (identity, *last)).fetchall()
        if not rows:
            return
        last = rows[-1]["work_unit_index"], rows[-1]["sub_rank"] or ""
        yield from map(decode_receipt, rows)


def legacy_receipts(db, version, identity, *, limit=-1):
    if version < 3:
        return []
    omitted = """AND NOT EXISTS (SELECT 1 FROM incomplete_evaluations i WHERE i.job_id=d.job
                    AND i.work_unit_index=d.work_unit AND COALESCE(i.sub_rank,'')=d.rank)""" if version >= 4 else ""
    return [dict(work_unit_index=unit, sub_rank=rank, failure_reason=reason)
            for unit, rank, reason in db.execute(f"""SELECT work_unit,rank,outcome FROM deferred_evaluations d
                WHERE job=? {omitted} ORDER BY work_unit,rank LIMIT ?""", (identity, limit))]


def has_pending_evaluations(db, version, identity):
    return bool((version >= 4 and db.execute("""SELECT 1 FROM incomplete_evaluations
        WHERE job_id=? AND retry_status <> 'resolved' LIMIT 1""", (identity,)).fetchone())
        or (version >= 3 and db.execute(
            "SELECT 1 FROM deferred_evaluations WHERE job=? LIMIT 1", (identity,)).fetchone()))


def terminal_status(stats, *, pending=False):
    return "domain_enumerated_unevaluated" if pending or any(key.startswith(UNEVALUATED) and count
                                               for key, count in stats.items()) else "completed"


def runtime_identity(path, job, record):
    command = json.loads(record["process_command"] or "{}")
    return dict(kind="search", db=str(Path(path).resolve()), job=job, pid=record["coordinator_pid"],
                host=record["coordinator_host"], run_id=record["coordinator_run_id"],
                start=record["coordinator_started_at"], command=command.get("argv"), cwd=command.get("cwd"),
                managed=command.get("managed", False))


def job_record(db, path, identity, *, inspect=True, include_incomplete=True, incomplete_limit=-1):
    row = db.execute("SELECT * FROM jobs WHERE id=?", (identity,)).fetchone()
    if row is None:
        raise ValueError("unknown search job")
    job = dict(row, config=json.loads(row["config"]), source=json.loads(row["source"]), stats=json.loads(row["stats"]))
    version = schema_version(db)
    runtime = db.execute("SELECT * FROM job_runtime WHERE job=?", (identity,)).fetchone() if version >= 3 else None
    settings = {}
    job.update(sub_offset=0, sub_visits=0, stop_reason=None, coordinator_pid=None, coordinator_host=None,
               coordinator_run_id=None, coordinator_started_at=None, last_heartbeat_at=None, last_committed_at=None,
               processing_rate=dict(committed_units_per_second="0", rolling_units_per_second="0"),
               heartbeat_age_seconds=None)
    if runtime is None:
        if job["cursor"] == job["total"] and row["status"] == "complete":
            job["detail"] = None
        elif row["status"] == "incomplete_search":
            job.update(status="interrupted", stop_reason="legacy_checkpoint",
                       detail={"message": row["detail"] or "Legacy checkpoint has no execution record."})
    else:
        for key in ("status", "sub_visits", "stop_reason", "coordinator_pid", "coordinator_host",
                    "coordinator_run_id", "coordinator_started_at", "last_heartbeat_at", "last_committed_at"):
            job[key] = runtime[key]
        job["sub_offset"] = int(runtime["sub_offset"])
        job["detail"] = json.loads(runtime["detail"]) if runtime["detail"] else None
        settings = json.loads(runtime["resources"])
        heartbeat = job["last_heartbeat_at"]
        if heartbeat is not None:
            job["heartbeat_age_seconds"] = max(0, time_ns() - heartbeat) // SECOND
        if runtime["run_started_ns"] is not None:
            end = max(heartbeat or 0, job["last_committed_at"] or 0)
            elapsed = max(1, end - runtime["run_started_ns"])
            samples = json.loads(runtime["rate_samples"])
            rolling_start, rolling_cursor = samples[0] if samples else (end, job["cursor"])
            job["processing_rate"] = dict(
                committed_units_per_second=str(Fraction((job["cursor"] - runtime["run_started_cursor"]) * SECOND, elapsed)),
                rolling_units_per_second=str(Fraction((job["cursor"] - rolling_cursor) * SECOND,
                                                     max(1, end - rolling_start))))
        if inspect and job["status"] == "running":
            reason = stale_reason(runtime_identity(path, identity, runtime), heartbeat)
            if reason:
                job.update(status="stale", stop_reason="stale_execution", detail={"message": reason})
    job["domain_enumerated"] = job["cursor"] == job["total"] and not job["sub_offset"]
    evaluated_status = terminal_status(job["stats"], pending=job["domain_enumerated"]
                                       and has_pending_evaluations(db, version, identity))
    if runtime is None and row["status"] == "complete" and job["domain_enumerated"]:
        job["status"] = evaluated_status
    job["evaluation_completed"] = job["domain_enumerated"] and evaluated_status == "completed"
    if job["status"] == "domain_enumerated_unevaluated":
        failures = {key.removeprefix(UNEVALUATED).strip(): count for key, count in job["stats"].items()
                    if key.startswith(UNEVALUATED) and count}
        job.update(stop_reason="candidate_evaluation_limit",
                   detail=dict(job["detail"] or {"message": "Domain enumeration finished with unevaluated candidates."},
                               evaluation_limits_reached=failures))
    job["resources"] = resource_report(path, settings, job["config"])
    job["resources"]["journal_mode"] = db.execute("PRAGMA journal_mode").fetchone()[0]
    if include_incomplete:
        job.update(receipt_details(db, version, identity, limit=incomplete_limit))
    job["sub_offset_exact"] = str(job["sub_offset"])
    job["pruned_by_theorem"] = {key.split(":", 1)[1]: value for key, value in job["stats"].items()
                                if key.startswith("pruned_by_theorem:")}
    job["pruned_by_evidence"] = {key.split(":", 1)[1]: value for key, value in job["stats"].items()
                                 if key.startswith("pruned_evidence:")}
    job["suggested_resume_command"] = (
        resume_command(path, job, retry=job["status"] == "domain_enumerated_unevaluated")
        if job["status"] in RESUMABLE else None)
    return job


def receipt_details(db, version, identity, *, limit=-1):
    exact = incomplete_records(db, identity, limit=limit)
    details = {"incomplete_evaluations": exact, "legacy_deferred_evaluations": []}
    if version >= 3:
        legacy_limit = max(0, limit - len(exact)) if limit >= 0 else -1
        details["legacy_deferred_evaluations"] = legacy_receipts(db, version, identity, limit=legacy_limit)
    return details


def dominates(left, right):
    """Require separation in every coordinate and strict separation in one."""
    if left.keys() != right.keys():
        raise ValueError("incompatible objective definitions")
    strict = False
    for key, a in left.items():
        b = right[key]
        if (a["unit"], a["direction"]) != (b["unit"], b["direction"]):
            raise ValueError("incompatible objective units or directions")
        if "members" in a or "members" in b:
            if "members" not in a or "members" not in b or a["direction"] != "max":
                raise ValueError("incompatible set objectives")
            a_members, b_members = set(a["members"]), set(b["members"])
            if not a_members >= b_members:
                return False
            strict |= a_members > b_members
            continue
        if "order_key" in a and "order_key" in b:
            a0 = a1 = Fraction(a["order_key"])
            b0 = b1 = Fraction(b["order_key"])
        else:
            a0, a1 = map(Fraction, a["bounds"])
            b0, b1 = map(Fraction, b["bounds"])
        if a["direction"] == "max":
            a1, b0 = -a0, -b1
        if a1 > b0:
            return False
        strict |= a1 < b0
    return strict


class Store:
    def __init__(self, path, disk_mib=None, *, read_only=False, journal_mode=None, announce_upgrade=False):
        self.path = Path(path).resolve()
        self.db = readonly(self.path) if read_only else connect(self.path)
        self.db.row_factory = sqlite3.Row
        self.read_only = read_only
        self.wal_ceiling = None
        self.frontier_objectives = lru_cache(maxsize=256)(frontier_objectives)
        try:
            if read_only:
                if not 1 <= schema_version(self.db) <= SCHEMA_VERSION:
                    raise ValueError("unsupported database schema")
                return
            self.db.execute("PRAGMA foreign_keys = ON")
            self.journal_mode = self.db.execute("PRAGMA journal_mode").fetchone()[0]
            if journal_mode is not None:
                if journal_mode not in {"delete", "wal"}:
                    raise ValueError("journal mode requires delete or wal")
                if journal_mode != self.journal_mode:
                    if self.db.execute(f"PRAGMA journal_mode = {journal_mode}").fetchone()[0] != journal_mode:
                        raise ValueError(f"SQLite could not switch to {journal_mode} journal mode")
                    self.journal_mode = journal_mode
            if disk_mib is not None:
                self.configure_disk(disk_mib)
            self.db.execute("PRAGMA temp_store = MEMORY")
            if self.journal_mode == "wal":
                self.db.execute("PRAGMA cache_spill = OFF")
            upgraded_from = migrate(self.db)
            if announce_upgrade and upgraded_from:
                print(f"Migrated {self.path} from SQLite schema {upgraded_from} to {SCHEMA_VERSION}.",
                      file=sys.stderr, flush=True)
        except BaseException:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    def checkpoint(self):
        return checkpoint(self.db)

    def scan_snapshot(self):
        """Keep a common read snapshot for WAL reports. DELETE uses bounded pages."""
        return snapshot(self.db) if self.db.execute("PRAGMA journal_mode").fetchone()[0] == "wal" else nullcontext()

    def configure_disk(self, disk_mib, reserve=0):
        page = self.db.execute("PRAGMA page_size").fetchone()[0]
        # Reserve room for SQLite's rollback journal, headers and stop records.
        pages = disk_mib * MIB // (3 * page) - reserve
        used = self.db.execute("PRAGMA page_count").fetchone()[0]
        if used > pages:
            minimum = ((used + reserve + 1) * 3 * page + MIB - 1) // MIB
            raise DiskBudget("Existing SQLite pages exceed this invocation's disk allowance.", minimum)
        self.db.execute(f"PRAGMA max_page_count = {pages}")
        if self.journal_mode == "wal":
            # One transaction can add at most one frame per page with spill disabled.
            frame_bytes = pages * (page + 24) + 32
            # The WAL index grows in 32 KiB blocks covering roughly 4,000 frames.
            shm_bytes = (2 + disk_mib * MIB // ((page + 24) * 4_000)) * 32 * 1024
            stop_bytes = (reserve + 2) * (page + 24)
            self.wal_ceiling = (disk_mib, disk_mib * MIB - pages * page - frame_bytes - shm_bytes - stop_bytes)
            self.db.execute(f"PRAGMA journal_size_limit = {max(0, self.wal_ceiling[1])}")

    def begin_publish(self):
        self.db.execute("BEGIN IMMEDIATE")
        if self.wal_ceiling is not None:
            budget, ceiling = self.wal_ceiling
            wal = Path(str(self.path) + "-wal")
            if wal.exists() and wal.stat().st_size > ceiling:
                self.db.rollback()
                self.checkpoint()
                self.db.execute("BEGIN IMMEDIATE")
                if wal.exists() and wal.stat().st_size > ceiling:
                    self.db.rollback()
                    raise DiskBudget("WAL frames are pinned by another connection; retry after it releases its snapshot.",
                                     budget + 1)

    @staticmethod
    def job_id(domain, source, execution_hash):
        return digest([domain.spec, source["checker_sha256"], execution_hash])

    def add_job(self, domain, source, execution_hash):
        identity = self.job_id(domain, source, execution_hash)
        self.begin_publish()
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO jobs(id,config,source,priority,total) VALUES(?,?,?,?,?)",
                            (identity, encode(domain.spec), encode(source), domain.priority, domain.count))
        return identity

    def job(self, identity, *, inspect=True):
        if not inspect:
            return job_record(self.db, self.path, identity, inspect=False, include_incomplete=False)
        with snapshot(self.db):
            return job_record(self.db, self.path, identity)

    def jobs(self, pending=False):
        with snapshot(self.db):
            jobs = [job_record(self.db, self.path, row[0], include_incomplete=False)
                    for row in self.db.execute("SELECT id FROM jobs ORDER BY priority DESC,rowid")]
        return [{key: value for key, value in job.items() if key not in {"config", "source", "stats"}}
                for job in jobs if not pending or job["status"] in RESUMABLE]

    def coordinator(self, identity):
        if schema_version(self.db) >= 3:
            row = self.db.execute("SELECT * FROM job_runtime WHERE job=?", (identity,)).fetchone()
            if row and row["coordinator_run_id"]:
                return runtime_identity(self.path, identity, row)
        return None

    def claim(self, identity, record, settings):
        now = time_ns()
        self.db.execute("BEGIN IMMEDIATE")
        with self.db:
            job = self.job(identity, inspect=False)
            previous = self.db.execute("SELECT * FROM job_runtime WHERE job=?", (identity,)).fetchone()
            if previous and previous["status"] == "running":
                lease = runtime_identity(self.path, identity, previous)
                verification = assess(lease)
                if verification == "verified" or (verification == "unavailable"
                                                   and not heartbeat_expired(previous["last_heartbeat_at"])):
                    raise ValueError("search already has an active coordinator")
            self.db.execute("INSERT OR IGNORE INTO job_runtime(job) VALUES(?)", (identity,))
            self.db.execute("""UPDATE job_runtime SET status='running', stop_reason=NULL, detail=NULL, resources=?,
                coordinator_pid=?, coordinator_host=?, coordinator_run_id=?, coordinator_started_at=?, process_command=?,
                run_started_ns=?, run_started_cursor=?, last_heartbeat_at=?, rate_samples=? WHERE job=?""",
                (encode(settings), record["pid"], record["host"], record["run_id"], record["start"],
                 encode({"argv": record["command"], "cwd": record["cwd"], "managed": record["managed"]}),
                 now, job["cursor"], now, encode([[now, job["cursor"]]]), identity))
        return job

    def reconcile(self, identity, run_id):
        """Persist a stale observation while fencing out a replacement coordinator."""
        with self.db:
            row = self.db.execute("SELECT * FROM job_runtime WHERE job=?", (identity,)).fetchone()
            if not row or row["status"] != "running" or row["coordinator_run_id"] != run_id:
                return
            lease = runtime_identity(self.path, identity, row)
            verification = assess(lease)
            if verification == "verified" or (verification == "unavailable"
                                               and not heartbeat_expired(row["last_heartbeat_at"])):
                return
            reason = stale_reason(lease, row["last_heartbeat_at"], verification)
            if reason:
                self.db.execute("""UPDATE job_runtime SET status='stale', stop_reason='stale_execution', detail=?
                    WHERE job=? AND coordinator_run_id=? AND last_heartbeat_at IS ? AND status='running'""",
                    (encode({"message": reason}), identity, run_id, row["last_heartbeat_at"]))

    def heartbeat(self, identity, run_id, settings):
        self.begin_publish()
        with self.db:
            changed = self.db.execute("""UPDATE job_runtime SET last_heartbeat_at=?, resources=?
                WHERE job=? AND coordinator_run_id=? AND status='running'""",
                (time_ns(), encode(settings), identity, run_id)).rowcount
        if not changed:
            raise ValueError("coordinator no longer owns this job")

    def stop(self, identity, run_id, status, reason, detail, *, failure=None):
        self.db.execute("BEGIN IMMEDIATE")
        with self.db:
            changed = self.db.execute("""UPDATE job_runtime SET status=?, stop_reason=?, detail=?, last_heartbeat_at=?
                WHERE job=? AND coordinator_run_id=? AND status='running'""",
                (status, reason, encode(detail) if detail else None, time_ns(), identity, run_id)).rowcount
            if changed and status in {"completed", "domain_enumerated_unevaluated"}:
                self.db.execute("UPDATE jobs SET status='complete', detail=NULL WHERE id=? AND cursor=total", (identity,))
            if changed and failure is not None:
                unit, candidate = failure
                self.record_failure(identity, unit, candidate)

    def record_failure(self, identity, unit, candidate, status="pending"):
        rank = str(candidate["rank"]) if candidate["rank"] is not None else None
        adapter, spec = candidate["adapter"], candidate["input_json"]
        self.db.execute("""INSERT INTO incomplete_evaluations VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT DO UPDATE SET failure_reason=excluded.failure_reason,
            error_type=excluded.error_type, required_resource_json=excluded.required_resource_json,
            retry_status=excluded.retry_status, stats_key=excluded.stats_key""",
            (identity, unit, rank, digest([adapter, spec]), adapter, encode(spec), candidate["label"],
             candidate["failure_reason"], candidate["error_type"], encode(candidate["required_resource_json"]),
             time_ns(), status, candidate["stats_key"]))

    def update_frontier(self, certificate):
        identity, adapter = certificate["id"], certificate["adapter"]
        target = certificate["input"].get("target")
        if adapter == "log-identity":
            target = certificate["result"].get("canonical_target", target)
        entered = 0
        evicted = 0
        for profile in certificate["result"].get("profiles", ()):
            scope = digest([adapter, target, profile["profile"], profile["evidence"], profile["normalization"],
                            certificate["source_revision"]["checker_sha256"]])
            objectives = profile["objectives"]
            existing = self.db.execute("SELECT candidate,profile FROM frontier WHERE scope=?", (scope,))
            evict = []
            for candidate, record in existing:
                other = self.frontier_objectives(record)
                if dominates(other, objectives):
                    break
                if dominates(objectives, other):
                    evict.append((scope, candidate))
            else:
                self.db.executemany("DELETE FROM frontier WHERE scope=? AND candidate=?", evict)
                self.db.execute("INSERT INTO frontier VALUES(?,?,?)", (scope, identity, encode(profile)))
                entered += 1
                evicted += len(evict)
        return entered, evicted

    def add_candidate(self, certificate):
        result = certificate["result"]
        quality = max([result.get("exact_normality_order") or 0, result.get("word_uniformity_order_lower", 0),
                       result.get("normality_order_lower", 0),
                       *(row["order"] for row in result.get("marginals", ()))])
        new = self.db.execute("INSERT OR IGNORE INTO candidates VALUES(?,?,?,?)",
                              (certificate["id"], certificate["adapter"], encode(certificate), quality))
        if new.rowcount:
            entered, evicted = self.update_frontier(certificate)
            return True, entered, evicted
        return False, 0, 0

    def add_job_results(self, identity, stats, results):
        for certificate, label in results:
            key = certificate["id"]
            _, entered, evicted = self.add_candidate(certificate)
            if entered:
                stats["frontier memberships added"] += entered
            if evicted:
                stats["frontier memberships displaced"] += evicted
            self.db.execute("INSERT OR IGNORE INTO job_candidates VALUES(?,?,?)", (identity, key, label))

    def publish(self, identity, start, batches, *, run_id=None, previous_offset=0, next_offset=0, next_visits=0,
                settings=None, deferred=()):
        self.begin_publish()
        with self.db:
            job = self.job(identity, inspect=False)
            if (job["cursor"] != start or job["sub_offset"] != previous_offset
                    or (job["status"] == "running" or run_id is not None)
                    and (job["coordinator_run_id"] != run_id or job["status"] != "running")):
                return False
            stats = Counter(job["stats"])
            for counts, results in batches:
                stats.update(counts)
                self.add_job_results(identity, stats, results)
            end = start + len(batches) - bool(next_offset)
            self.db.execute("""UPDATE incomplete_evaluations SET retry_status='resolved'
                WHERE job_id=? AND stats_key IS NULL AND retry_status <> 'resolved'
                AND (work_unit_index < ? OR (work_unit_index = ? AND
                    (length(sub_rank),sub_rank) <= (?,?)))""",
                (identity, end, end, len(str(next_offset)), str(next_offset)))
            for unit, candidate in deferred:
                self.record_failure(identity, unit, candidate)
                self.db.execute("INSERT INTO deferred_evaluations VALUES(?,?,?,?)",
                                (identity, unit, str(candidate["rank"]), candidate["stats_key"]))
            status = "complete" if end == job["total"] else "incomplete_search"
            self.db.execute("UPDATE jobs SET cursor=?, stats=?, status=?, detail=NULL WHERE id=?",
                            (end, encode(stats), status, identity))
            now = time_ns()
            live_status = terminal_status(stats) if end == job["total"] else "running" if run_id else "paused"
            reason = "candidate_evaluation_limit" if live_status == "domain_enumerated_unevaluated" else None
            detail = None
            if live_status == "paused":
                reason, detail = "checkpoint", encode({"message": "Work stopped at a committed checkpoint."})
            previous = self.db.execute("SELECT rate_samples FROM job_runtime WHERE job=?", (identity,)).fetchone()
            samples = json.loads(previous[0]) if previous else []
            while len(samples) > 1 and samples[1][0] <= now - 30*SECOND:
                samples.pop(0)
            if not samples or now - samples[-1][0] >= SECOND:
                samples.append([now, end])
            self.db.execute("INSERT OR IGNORE INTO job_runtime(job) VALUES(?)", (identity,))
            self.db.execute("""UPDATE job_runtime SET status=?, sub_offset=?, sub_visits=?, stop_reason=?, detail=?,
                last_heartbeat_at=?, last_committed_at=?, rate_samples=?, resources=COALESCE(?,resources) WHERE job=?""",
                (live_status, str(next_offset), next_visits, reason, detail, now, now, encode(samples),
                 encode(settings) if settings is not None else None, identity))
        return True

    def deferred(self, identity, *, legacy_only=False):
        # Keyset pagination allows each receipt to commit with a bounded working set.
        last = (-1, "")
        omitted = """AND NOT EXISTS (SELECT 1 FROM incomplete_evaluations i WHERE i.job_id=d.job
            AND i.work_unit_index=d.work_unit AND COALESCE(i.sub_rank,'')=d.rank)""" if legacy_only else ""
        while True:
            row = self.db.execute(f"""SELECT work_unit,rank,outcome FROM deferred_evaluations d
                WHERE job=? AND (work_unit,rank) > (?,?) {omitted} ORDER BY work_unit,rank LIMIT 1""",
                (identity, *last)).fetchone()
            if row is None:
                return
            last = row[0], row[1]
            yield row[0], int(row[1]), row[2]

    def publish_retry(self, identity, run_id, unit, rank, old_outcome, counts, results, deferred):
        self.begin_publish()
        with self.db:
            job = self.job(identity, inspect=False)
            if job["coordinator_run_id"] != run_id or job["status"] != "running":
                raise ValueError("coordinator no longer owns this job")
            if deferred:
                failure = deferred[0]
                self.record_failure(identity, unit, failure, "failed")
                outcome = failure["stats_key"]
                if outcome != old_outcome:
                    self.db.execute("UPDATE deferred_evaluations SET outcome=? WHERE job=? AND work_unit=? AND rank=?",
                                    (outcome, identity, unit, str(rank)))
            else:
                self.db.execute("DELETE FROM deferred_evaluations WHERE job=? AND work_unit=? AND rank=?",
                                (identity, unit, str(rank)))
                self.db.execute("""UPDATE incomplete_evaluations SET retry_status='resolved' WHERE job_id=?
                    AND work_unit_index=? AND sub_rank IS ?""", (identity, unit, str(rank) if rank is not None else None))
            stats = Counter(job["stats"])
            if old_outcome is not None:
                stats[old_outcome] -= 1
                if not stats[old_outcome]:
                    del stats[old_outcome]
                stats.update({key: value for key, value in counts.items()
                              if key in {"verified", "candidates with missing hypotheses"} or
                              key.startswith((UNEVALUATED, "mathematical rejection:", "unsupported operation:", "invalid "))})
            self.add_job_results(identity, stats, results)
            self.db.execute("UPDATE jobs SET stats=? WHERE id=?", (encode(stats), identity))
            now = time_ns()
            self.db.execute("UPDATE job_runtime SET last_committed_at=?,last_heartbeat_at=? WHERE job=?",
                            (now, now, identity))

    def export(self, identity):
        record = self.db.execute("SELECT certificate FROM candidates WHERE id=?", (identity,)).fetchone()
        if record is None:
            raise ValueError("unknown candidate")
        return json.loads(record[0])

    def query(self, limit, *, identity=None):
        if identity is None:
            table, source, key, rowid = "candidates", "FROM candidates c", "c.rowid", "c.rowid"
            where, params = "", ()
            initial = 0
        else:
            table, source = "job_candidates", "FROM job_candidates j JOIN candidates c ON c.id=j.candidate"
            key, rowid = "j.candidate", "j.rowid"
            where, params = "WHERE job=?", (identity,)
            initial = ""
        with self.scan_snapshot():
            with snapshot(self.db):
                jobs = self.db.execute(f"SELECT id,config,cursor,total FROM jobs {'WHERE id=?' if params else 'ORDER BY id'}",
                                       params).fetchall()
                if identity is not None and not jobs:
                    raise ValueError("unknown search job")
                # Memberships and certificates are append-only during coordination.
                bound = self.db.execute(f"SELECT COALESCE(MAX(rowid),0) FROM {table}").fetchone()[0]
            sql = (f"SELECT {key},c.certificate {source} {where} {'AND' if where else 'WHERE'}"
                   f" {key}>? AND {rowid}<=? ORDER BY {key} LIMIT 512")
            analysis = rankings(self.certificate_pages(sql, params, initial, bound), limit)
            analysis["coverage"] = {key: coverage(json.loads(config), cursor, total) for key, config, cursor, total in jobs}
            return analysis

    def certificate_pages(self, sql, params, last, bound):
        while True:
            rows = self.db.execute(sql, (*params, last, bound)).fetchall()
            if not rows:
                return
            last = rows[-1][0]
            yield from ((certificate,) for _, certificate in rows)

    def report(self, identity, limit, *, include_config=False, include_frontier=False, include_analysis=True):
        with self.scan_snapshot():
            with snapshot(self.db):
                report = self.snapshot_report(identity, limit, include_config)
            report.update(receipt_details(self.db, schema_version(self.db), identity))
            if include_frontier:
                rows = self.db.execute("""SELECT f.scope,f.candidate,f.profile
                    FROM frontier f JOIN job_candidates j ON f.candidate=j.candidate
                    WHERE j.job=? ORDER BY f.scope,f.candidate""", (identity,)).fetchall()
                report["pareto_frontier"] = [dict(scope=scope, candidate=candidate, profile=json.loads(profile))
                                             for scope, candidate, profile in rows]
            if include_analysis:
                report["analysis"] = self.query(limit, identity=identity)
                report["proof_accessibility_frontier"] = report["analysis"]["proof_accessibility_frontier"]
                report["proof_accessibility_frontier_counts"] = report["analysis"]["proof_accessibility_frontier_counts"]
        return report

    def snapshot_report(self, identity, limit, include_config):
        job = job_record(self.db, self.path, identity, include_incomplete=False)
        if not include_config:
            del job["config"]
        if not job["domain_enumerated"]:
            coverage = "incomplete search"
        elif not job["evaluation_completed"]:
            coverage = "domain covered with unevaluated candidates"
        else:
            coverage = "domain covered"
        count = self.db.execute("SELECT COUNT(*) FROM job_candidates WHERE job=?", (identity,)).fetchone()[0]
        results = self.db.execute("""
            SELECT c.certificate, jc.label, (SELECT COUNT(*) FROM frontier f WHERE f.candidate=c.id) AS frontiers
            FROM job_candidates jc JOIN candidates c ON c.id=jc.candidate
            WHERE jc.job=? ORDER BY frontiers DESC, c.quality DESC, c.id LIMIT ?
            """, (identity, limit))
        highlights = []
        for data, label, frontiers in results:
            certificate = json.loads(data)
            result = certificate["result"]
            highlights.append(dict(id=certificate["id"], label=label, adapter=certificate["adapter"],
                                   target=certificate["input"].get("target"), status=result["status"],
                                   frontiers=frontiers, orders=[row["order"] for row in result.get("marginals", ())],
                                   theorem_ids=result.get("theorem_ids", []), missing_hypotheses=result.get("missing_hypotheses", []),
                                   **{key: result[key] for key in ("precision_bits", "finite_window", "rho",
                                                                   "limiting_discrepancy", "off_exceptional_rate_nats_per_native_index",
                                                                   "exact_normality_order", "exact_word_uniformity_order",
                                                                   "word_uniformity_order_lower", "normality_order_lower",
                                                                   "usable_post_clearing_window")
                                      if key in result}))
        return dict(**job, evaluation_coverage=coverage, unique_results=count, highlights=highlights,
                    ranking="Descriptive highlights without proof ranking. Sorted by frontier memberships, recorded scalar order and candidate ID.")
