"""Focused checks for the exact projection and read-only dashboard."""

from contextlib import closing
import json
from fractions import Fraction as F
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from arithmetic_engine.dashboard import Dashboard, JOINT, PublishedDashboard, project, segments
from arithmetic_engine.search import Domain
from arithmetic_engine.store import Store


def point(identity, x, y):
    return {"id": identity, "x": tuple(map(F, x)), "y": tuple(map(F, y))}


class ProjectionTests(unittest.TestCase):
    def test_only_provable_two_coordinate_dominance(self):
        points = [
            point("reference", ["1/2", "1/2"], [0, 0]),
            point("same", ["1/2", "1/2"], [0, 0]),
            point("dominated", ["1/2", "3/4"], ["1/10", "1/5"]),
            point("uncertain", ["2/5", "3/5"], [0, "1/5"]),
            point("tradeoff", ["1/10", "1/10"], ["3/5", "3/5"]),
        ]
        self.assertEqual(project(points), {"reference", "same", "uncertain", "tradeoff"})
        self.assertEqual(segments([points[0], points[4]]), [["tradeoff", "reference"]])
        self.assertEqual(segments([points[0], points[3]]), [])


class DashboardTests(unittest.TestCase):
    def test_snapshot_filters_comparison_scope_and_checks_membership(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "research.sqlite"
            src = {"checker_sha256": "test"}
            domain = Domain({"mode": "verify", "bounds": [{"adapter": "rational-log", "input": {}}] * 2})
            with Store(path) as store:
                job = store.add_job(domain, src, "test")
                certificate = {
                    "id": "1"*64, "adapter": "rational-log", "source_revision": src,
                    "input": dict(target={"2": "1"}, b=2, nodes=["-1/2"], coefficients=["-1"], slopes=["1"]),
                    "result": {"profiles": [{
                        "profile": JOINT, "normalization": "native test", "evidence": "Paper proof",
                        "objectives": {"off_radix_rate": {"bounds": ["1/2", "1/2"], "unit": "nats per bit", "direction": "min"},
                                       "radix_depth_rate": {"bounds": [0, 0], "unit": "bits per bit", "direction": "min"}},
                    }]},
                }
                store.publish(job, 0, [({"verified": 1}, [(certificate, None)])])
                unsupported = json.loads(json.dumps(certificate))
                unsupported["id"] = "2"*64
                unsupported["result"]["profiles"][0]["profile"] += "/upper bound"
                store.publish(job, 1, [({"verified": 1}, [(unsupported, None)])])

            dashboard = Dashboard(path, job)
            result = dashboard.snapshot()
            self.assertEqual(result["progress"]["unique"], 2)
            self.assertEqual(result["search_frontier"], 1)
            self.assertEqual(result["points"][0]["x"]["exact"], ["1/2", "1/2"])
            self.assertIsNone(dashboard.certificate("0"*64))
            self.assertEqual(json.loads(dashboard.certificate(certificate["id"]))["id"], certificate["id"])

            snapshot_path = Path(work) / "frontier.json"
            dashboard.publish(snapshot_path)
            viewer = PublishedDashboard(snapshot_path, job)
            with closing(sqlite3.connect(path)) as writer:
                writer.execute("BEGIN EXCLUSIVE")
                self.assertEqual(viewer.snapshot()["progress"]["cursor"], 2)
                self.assertEqual(json.loads(viewer.certificate(certificate["id"]))["id"], certificate["id"])

            with closing(dashboard.connection()) as db:
                with self.assertRaises(sqlite3.OperationalError):
                    db.execute("DELETE FROM candidates")


    def test_opt_in_recovers_after_writer_exits_during_a_transaction(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "research.sqlite"
            domain = Domain({"mode": "verify", "bounds": [{"adapter": "rational-log", "input": {}}]})
            with Store(path) as store:
                job = store.add_job(domain, {"checker_sha256": "test"}, "test")
                with store.db:
                    store.db.execute("CREATE TABLE spill (data BLOB)")
                    store.db.executemany("INSERT INTO spill VALUES (zeroblob(4096))", [()] * 64)

            # A small pager cache forces uncommitted pages out before the process exits.
            subprocess.run([sys.executable, "-B", "-c", """
import os
import sqlite3
import sys
db = sqlite3.connect(sys.argv[1])
db.execute("PRAGMA cache_size = 4")
db.execute("BEGIN IMMEDIATE")
db.execute("UPDATE spill SET data=randomblob(4096)")
os._exit(0)
""", str(path)], check=True, timeout=10)
            with self.assertRaises(sqlite3.OperationalError) as raised:
                Dashboard(path, job).snapshot()
            self.assertEqual(raised.exception.sqlite_errorcode, sqlite3.SQLITE_READONLY_ROLLBACK)

            dashboard = Dashboard(path, job, recover_journal=True)
            self.assertEqual(dashboard.snapshot()["progress"]["cursor"], 0)
            with closing(dashboard.connection()) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM spill WHERE data != zeroblob(4096)").fetchone()[0], 0)

if __name__ == "__main__":
    unittest.main()
