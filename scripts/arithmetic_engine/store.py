"""SQLite checkpoints, candidate deduplication and interval Pareto screening."""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sqlite3

from .migration import migrate
from .verifier import digest, encode

MIB = 1 << 20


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
    def __init__(self, path, disk_mib=None):
        self.path = Path(path)
        self.db = sqlite3.connect(self.path)
        self.db.row_factory = sqlite3.Row
        try:
            self.db.execute("PRAGMA foreign_keys = ON")
            if disk_mib is not None:
                page = self.db.execute("PRAGMA page_size").fetchone()[0]
                # Reserve space for the rollback journal and SQLite's per-page journal headers.
                budget = disk_mib * MIB // (3 * page)
                if self.db.execute("PRAGMA page_count").fetchone()[0] > budget:
                    raise ValueError("existing SQLite database exceeds this disk budget")
                self.db.execute(f"PRAGMA max_page_count = {budget}")
            self.db.execute("PRAGMA temp_store = MEMORY")
            mode = self.db.execute("PRAGMA journal_mode").fetchone()[0]
            if mode != "delete":
                raise ValueError("engine database must use SQLite DELETE journal mode")
            migrate(self.db)
        except BaseException:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    @staticmethod
    def job_id(domain, source, execution_hash):
        return digest([domain.spec, source["checker_sha256"], execution_hash])

    def add_job(self, domain, source, execution_hash):
        identity = self.job_id(domain, source, execution_hash)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO jobs(id,config,source,priority,total) VALUES(?,?,?,?,?)",
                            (identity, encode(domain.spec), encode(source), domain.priority, domain.count))
        return identity

    def job(self, identity):
        row = self.db.execute("SELECT * FROM jobs WHERE id=?", (identity,)).fetchone()
        if row is None:
            raise ValueError("unknown search job")
        return dict(row, config=json.loads(row["config"]), source=json.loads(row["source"]),
                    stats=json.loads(row["stats"]))

    def jobs(self, pending=False):
        return [dict(row) for row in self.db.execute("""
            SELECT id,priority,total,cursor,status,detail FROM jobs
            WHERE (? = 0 OR status <> 'complete') ORDER BY priority DESC,rowid
            """, (pending,))]

    def set_incomplete(self, identity, detail):
        with self.db:
            self.db.execute("UPDATE jobs SET status='incomplete_search', detail=? WHERE id=? AND cursor < total",
                            (detail, identity))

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
                other = json.loads(record)["objectives"]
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
        quality = max([result.get("exact_normality_order", 0), result.get("word_uniformity_order_lower", 0),
                       *(row["order"] for row in result.get("marginals", ()))])
        new = self.db.execute("INSERT OR IGNORE INTO candidates VALUES(?,?,?,?)",
                              (certificate["id"], certificate["adapter"], encode(certificate), quality))
        if new.rowcount:
            entered, evicted = self.update_frontier(certificate)
            return True, entered, evicted
        return False, 0, 0

    def publish(self, identity, start, batches):
        self.db.execute("BEGIN IMMEDIATE")
        with self.db:
            job = self.job(identity)
            if job["cursor"] != start:
                return False
            stats = Counter(job["stats"])
            for counts, results in batches:
                stats.update(counts)
                for certificate, label in results:
                    key = certificate["id"]
                    _, entered, evicted = self.add_candidate(certificate)
                    if entered:
                        stats["frontier memberships added"] += entered
                    if evicted:
                        stats["frontier memberships displaced"] += evicted
                    self.db.execute("INSERT OR IGNORE INTO job_candidates VALUES(?,?,?)", (identity, key, label))
            end = start + len(batches)
            status = "complete" if end == job["total"] else "incomplete_search"
            self.db.execute("UPDATE jobs SET cursor=?, stats=?, status=?, detail=NULL WHERE id=?",
                            (end, encode(stats), status, identity))
        return True

    def export(self, identity):
        record = self.db.execute("SELECT certificate FROM candidates WHERE id=?", (identity,)).fetchone()
        if record is None:
            raise ValueError("unknown candidate")
        return json.loads(record[0])

    def report(self, identity, limit, *, include_config=False):
        job = self.job(identity)
        if not include_config:
            del job["config"]
        if job["cursor"] < job["total"]:
            coverage = "incomplete search"
        elif any(key.startswith("incomplete candidate evaluation:") for key in job["stats"]):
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
                                   theorem_ids=result["theorem_ids"], missing_hypotheses=result["missing_hypotheses"],
                                   **{key: result[key] for key in ("precision_bits", "finite_window", "rho",
                                                                   "limiting_discrepancy", "off_exceptional_rate_nats_per_native_index",
                                                                   "exact_normality_order", "exact_word_uniformity_order",
                                                                   "word_uniformity_order_lower", "usable_post_clearing_window")
                                      if key in result}))
        return dict(**job, evaluation_coverage=coverage, unique_results=count, highlights=highlights,
                    ranking="frontier memberships, maximum certified scalar order, then candidate ID")
