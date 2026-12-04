"""Phase 45 regression tests for the shared query and request interfaces."""

from contextlib import closing, contextmanager
from copy import deepcopy
from dataclasses import replace
from fractions import Fraction
from http.client import HTTPConnection
import json
from pathlib import Path
from shutil import copyfile
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest
from unittest.mock import patch
from urllib.parse import urlencode

from arithmetic_engine.api import ResearchAPI, create_server
from arithmetic_engine.catalogue import Catalogue, Conflict, exact, signature
from arithmetic_engine.config import Config, bind_address
from arithmetic_engine.dashboard import ThreadingHTTPServer, make_handler
from arithmetic_engine.migration import migrate
from arithmetic_engine.requests_queue import MAX_CANDIDATES, MAX_WALL_SECONDS, RequestQueue
from arithmetic_engine.verifier import ROOT, certify, digest, encode, fingerprint, replay

CLI = ROOT / "scripts/arithmetic_research_engine.py"
SPEC = {"target": "ln 2", "nodes": ["-1/2"], "coefficients": [-1], "slopes": [1], "N": 4}


class SharedResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = dict(revision="1" * 40, dirty_scripts=False, checker_sha256=fingerprint())
        cls.certificate = json.loads(encode(certify("rational-log", SPEC, cls.source)))

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.data = self.root / "research data"
        self.data.mkdir()
        self.config = Config.load(data_dir=self.data, state_dir=self.root / "state", environ={})
        self.catalogue = Catalogue(self.config)

    def create_database(self, name="prod.sqlite", version=4):
        path = self.data / name
        with closing(sqlite3.connect(path)) as db:
            if version == 1:
                schema = (ROOT / "scripts/arithmetic_engine/schema.sql").read_text(encoding="utf-8")
                db.executescript(schema.split("-- Operational state", 1)[0])
                db.execute("PRAGMA user_version=1")
            else:
                migrate(db)
        return path

    @staticmethod
    def add(db, certificate):
        db.execute("INSERT INTO candidates VALUES (?, ?, ?, ?)",
                   (certificate["id"], certificate["adapter"], encode(certificate), 0))

    def synthetic(self, margin, denominator=17, order=2, **extra):
        record = deepcopy(self.certificate)
        record["id"] = digest([margin, denominator, order, extra])
        record["result"].update(margin=margin, denominator=denominator, normality_order_lower=order,
                                theorem_ids=["GF-283"], open_problem_ids=["OP-11"], **extra)
        # Explicit arithmetic for the exact threshold tests rather than the real computed log margin.
        record["result"].pop("profiles", None)
        record["result"].pop("actual_precision_bits", None)
        record["result"].pop("finite_window", None)
        return record

    def store(self, path, *records):
        with closing(sqlite3.connect(path)) as db, db:
            for record in records:
                self.add(db, record)

    @contextmanager
    def listener(self, config=None, dashboard=False):
        config = config or self.config
        if dashboard:
            server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(None, ResearchAPI(config)))
        else:
            server = create_server(config, port=0)
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            yield server
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def http(self, server, path, method="GET", value=None, headers=None):
        if value is not None:
            headers = {"Content-Type": "application/json", **(headers or {})}
        body = json.dumps(value).encode() if value is not None else None
        with closing(HTTPConnection("127.0.0.1", server.server_port, timeout=8)) as conn:
            conn.request(method, path, body, headers or {})
            with conn.getresponse() as response:
                return response.status, json.load(response)

    def cli(self, *args, expected=0):
        result = subprocess.run([sys.executable, str(CLI), *map(str, args)], capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result.stdout if expected == 0 else result.stderr

    def test_config_precedence_and_path_protection(self):
        settings = self.root / "config.toml"
        settings.write_text('data_dir = "from-config"\nstate_dir = "other-state"\napi_url = "http://127.0.0.1:9000"\n',
                            encoding="utf-8")
        from_file = Config.load(config_file=settings, environ={})
        self.assertEqual(from_file.data_dir, self.root / "from-config")
        self.assertEqual(from_file.state_dir, self.root / "other-state")
        self.assertTrue(from_file.use_api)
        env = {"ARITHMETIC_ENGINE_DATA_DIR": str(self.data), "ARITHMETIC_ENGINE_API_URL": "https://example.invalid"}
        derived = Config.load(config_file=settings, environ=env)
        self.assertEqual(derived.data_dir, self.data)
        self.assertEqual(derived.api_url, "https://example.invalid")
        flags = Config.load(config_file=settings, environ=env, data_dir=self.root / "flag", api_url="http://127.0.0.1")
        self.assertEqual(flags.data_dir, self.root / "flag")
        self.assertEqual(flags.api_url, "http://127.0.0.1")
        self.assertEqual(Config.load(environ={}).api_url, "http://127.0.0.1:8764")
        with self.assertRaisesRegex(ValueError, "traversal"):
            Config.load(data_dir=self.data / ".." / "other", environ={})
        with self.assertRaisesRegex(ValueError, "outside"):
            Config.load(data_dir=self.data, state_dir=self.data / "state", environ={})
        for url in ("file:///etc/passwd", "http://user@localhost", "http://localhost/api", "http://localhost/?"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                Config.load(api_url=url, environ={})

    def test_loopback_read_only_and_dashboard_wiring(self):
        for host in ("0.0.0.0", "::", "192.0.2.1"):
            with self.subTest(host=host), self.assertRaisesRegex(ValueError, "non-loopback"):
                create_server(self.config, host, 0)
        self.assertEqual(str(bind_address("0.0.0.0", allow_non_loopback=True)), "0.0.0.0")
        with self.assertRaisesRegex(ValueError, "loopback"):
            create_server(replace(self.config, allow_requests=True), "0.0.0.0", 0, allow_non_loopback=True)
        for dashboard in (False, True):
            with self.subTest(dashboard=dashboard), self.listener(dashboard=dashboard) as server:
                self.assertEqual(server.server_address[0], "127.0.0.1")
                status, health = self.http(server, "/api/v1/health")
                self.assertEqual(status, 200)
                self.assertTrue(health["source_read_only"])
                self.assertFalse(health["requests_enabled"])
                for method in ("GET", "POST"):
                    status, _ = self.http(server, "/api/v1/requests", method)
                    self.assertEqual(status, 403)
                status, _ = self.http(server, "/api/v1/health", headers={"Host": "untrusted.invalid"})
                self.assertEqual(status, 400)
        self.assertFalse(self.config.state_dir.exists())

    def test_exact_thresholds_sorts_and_pagination(self):
        tiny = Fraction(1, 16) - Fraction(1, 10**80)
        self.assertEqual(exact(str(tiny)), tiny)
        self.assertEqual(exact("0.0625"), Fraction(1, 16))
        with self.assertRaises(ValueError):
            exact(0.0625)
        one, two = self.create_database("phase43.sqlite", 1), self.create_database("phase44.db")
        below = self.synthetic(str(tiny))
        equal = self.synthetic("1/16")
        above = self.synthetic("3/16", denominator=25, order=3)
        self.store(one, below, equal)
        self.store(two, above)
        params = dict(target_constant="ln 2", theorem_family="GF-283", open_problem="OP-11",
                      status="certified", min_margin="1/16", max_denom="25", normality_order="2", sort="-margin")
        query = self.catalogue.query(params)
        self.assertEqual([row["certificate_id"] for row in query["certificates"]], [above["id"], equal["id"]])
        self.assertEqual(self.catalogue.query(dict(params, max_denom="17"))["total"], 1)
        self.assertEqual(self.catalogue.query(dict(params, normality_order="3"))["total"], 1)
        first = self.catalogue.query(dict(params, limit=1))
        second = self.catalogue.query(dict(params, cursor=first["next_cursor"], limit=1))
        self.assertEqual(second["certificates"], query["certificates"][1:])
        self.assertEqual(self.catalogue.query(dict(params, offset=1))["certificates"], second["certificates"])
        self.store(two, self.synthetic("4/16", denominator=19))
        with self.assertRaisesRegex(Conflict, "restart"):
            self.catalogue.query(dict(params, cursor=first["next_cursor"]))

    def test_malformed_queries_and_selector_injection(self):
        path = self.create_database()
        self.store(path, self.certificate)
        with self.listener() as server:
            base = "/api/v1/certificates"
            for query in ("min_margin=1/0", "min_margin=NaN", "min_margin=0.1e0", "min_margin=1/2&min_margin=1/3",
                          "sort=%28SELECT+1%29", "max_denom=1.5", "offset=-1", "normality_order=%GG", "limit"):
                with self.subTest(query=query):
                    self.assertEqual(self.http(server, base + "?" + query)[0], 400)
            for suffix in ("/../databases", "/%2e%2e%2fdatabases", "/%2fetc%2fpasswd"):
                self.assertEqual(self.http(server, base + suffix)[0], 400)
            status, results = self.http(server, base + "?" + urlencode({"theorem_family": "' OR 1=1 --"}))
            self.assertEqual(status, 200)
            self.assertEqual(results["total"], 0)
            self.assertEqual(self.http(server, base + "?normality_order%3E=2")[0], 200)
        self.assertEqual(self.catalogue.query({})["total"], 1)

    def test_index_reuses_unchanged_databases_without_writes(self):
        first = self.create_database("older.sqlite", 1)
        second = self.create_database("newer.sqlite3")
        self.store(first, self.certificate)
        self.store(second, self.synthetic("1/3"))
        before = {path.name: signature(path) for path in (first, second)}
        counts = self.catalogue.databases()["databases"]
        self.assertEqual([item["schema_version"] for item in counts], [4, 1])
        self.assertEqual(self.catalogue.query({})["total"], 2)
        self.assertEqual({path.name: signature(path) for path in (first, second)}, before)
        self.assertEqual(sorted(path.name for path in self.data.iterdir()), ["newer.sqlite3", "older.sqlite"])
        with patch.object(Catalogue, "index_database", side_effect=AssertionError("unchanged database rescanned")):
            self.assertEqual(Catalogue(self.config).query({})["total"], 2)
        self.store(second, self.synthetic("7/9"))
        with patch.object(self.catalogue, "index_database", wraps=self.catalogue.index_database) as index:
            self.assertEqual(self.catalogue.query({})["total"], 3)
            self.assertEqual([call.args[0] for call in index.call_args_list], [second])
        first.unlink()
        self.assertEqual(self.catalogue.query({})["total"], 2)

    def test_missing_busy_and_unwritable_state(self):
        missing = Catalogue(replace(self.config, data_dir=self.root / "absent"))
        self.assertEqual(missing.databases(), {"data_root_status": "missing", "databases": []})
        path = self.create_database()
        with closing(sqlite3.connect(path)) as writer:
            writer.execute("BEGIN IMMEDIATE")
            self.add(writer, self.certificate)
            listing = self.catalogue.databases()["databases"][0]
            self.assertEqual(listing["status"], "unavailable")
            self.assertIn("journal", listing["reason"])
            writer.commit()
        self.config.state_dir.touch()
        self.assertEqual(self.catalogue.query({})["total"], 1)
        with patch.object(self.catalogue, "index_database", side_effect=AssertionError("in-memory index missed")):
            self.assertEqual(self.catalogue.query({})["total"], 1)

    def test_wal_capture_and_wal_free_mode_leave_source_untouched(self):
        path = self.create_database()
        with closing(sqlite3.connect(path)) as writer:
            writer.execute("PRAGMA journal_mode=WAL")
            self.add(writer, self.certificate)
            writer.commit()
            before = signature(path)
            self.assertIsNotNone(before[1])
            self.assertEqual(self.catalogue.query({})["total"], 1)
            self.assertEqual(signature(path), before)
            unshared = self.data / "wal-without-shm.sqlite"
            copyfile(path, unshared)
            copyfile(str(path) + "-wal", str(unshared) + "-wal")
            captured = signature(unshared)
            self.assertEqual(self.catalogue.query({})["total"], 2)
            self.assertEqual(signature(unshared), captured)
            self.assertIsNone(captured[3])
            with self.assertRaisesRegex(Conflict, "several databases"):
                self.catalogue.card(self.certificate["id"])
            Path(str(unshared) + "-wal").unlink()
            unshared.unlink()
        before = signature(path)
        self.assertEqual(before[1:], [None, None, None])
        self.assertEqual(self.catalogue.query({})["total"], 1)
        self.assertEqual(signature(path), before)

    def test_link_sources_and_operational_directories_are_rejected(self):
        path = self.create_database()
        self.store(path, self.certificate)
        destination = self.root / "linked"
        try:
            (self.data / "link.sqlite").symlink_to(path)
            self.config.state_dir.mkdir()
            destination.mkdir()
            (self.config.state_dir / "research-requests-v1").symlink_to(destination, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"symlinks unavailable: {error}")
        listing = {db["name"]: db for db in self.catalogue.databases()["databases"]}
        self.assertEqual(listing["link.sqlite"]["status"], "unavailable")
        self.assertEqual(self.catalogue.query({})["total"], 1)
        with self.assertRaisesRegex(ValueError, "free of links"):
            RequestQueue(replace(self.config, allow_requests=True)).submit(b"{}")
        self.assertEqual(list(destination.iterdir()), [])
        (self.data / "prod.sqlite-wal").symlink_to(path)
        self.assertEqual(self.catalogue.query({})["total"], 0)

    def test_versioned_export_card_and_independent_replay(self):
        path = self.create_database(version=1)
        self.store(path, self.certificate)
        query = self.catalogue.query({"target_constant": "BC-09"})
        identity = query["certificates"][0]["id"]
        output = self.root / "certificate.json"
        with self.listener() as server:
            url = f"http://127.0.0.1:{server.server_port}"
            prefix = f"/api/v1/certificates/{identity}"
            status, card = self.http(server, prefix)
            self.assertEqual(status, 200)
            self.assertEqual(card["source_revision"], self.source)
            self.assertEqual(card["formula"]["text"], "(-1) * log(1 + (-1/2))")
            self.assertEqual(card["replay"]["status"], "unverified")
            self.assertIn("verify CERTIFICATE.json", card["replay"]["command"])
            self.assertEqual(card["missing_hypotheses"], self.certificate["result"]["missing_hypotheses"])
            self.assertIn("## Missing hypotheses", self.cli("card", identity, "--api-url", url, "--format", "markdown"))
            status, bundle = self.http(server, prefix + "/export")
            self.assertEqual(status, 200)
            self.assertEqual(bundle, self.certificate)
            self.cli("export", identity, "--api-url", url, "--output", output)
            result = json.loads(self.cli("verify", output))
            self.assertEqual(result["status"], "verified")
            self.assertEqual(result["id"], self.certificate["id"])
        error = self.cli("export", identity, "--local", "--data-dir", self.data,
                         "--output", self.data / "export.json", expected=2)
        self.assertIn("outside the permanent data directory", error)
        bundle["result"]["status"] = "tampered"
        with self.assertRaisesRegex(ValueError, "differs"):
            replay(bundle)

    def test_provenance_unfinished_evaluations_and_compatible_frontier(self):
        path = self.create_database()
        first = self.synthetic("1/16", kind="first-model")
        second = self.synthetic("2/16", kind="second-model")
        for record, kind in ((first, "first-model"), (second, "second-model")):
            record["input"]["kind"] = kind
        with closing(sqlite3.connect(path)) as db, db:
            self.add(db, first)
            self.add(db, second)
            db.execute("INSERT INTO ingested_candidates VALUES (?,?,?,?,?)",
                       ("origin", "old-id", "original-hash", encode(self.source), first["id"]))
            db.execute("INSERT INTO jobs (id,config,source,priority,total,cursor,status) VALUES (?,?,?,?,?,?,?)",
                       ("job", "{}", encode(self.source), 0, 2, 2, "complete"))
            db.execute("INSERT INTO incomplete_evaluations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       ("job", 0, "1", "key", "rational-log", encode(SPEC), None, "period too long", "EvaluationLimit",
                        '{"max_half_period":200000}', 1, "pending", None))
            db.execute("INSERT INTO deferred_evaluations VALUES (?,?,?,?)", ("job", 1, "0", "legacy limit"))
        receipts = self.catalogue.query({"status": "incomplete"})
        self.assertEqual(receipts["total"], 1)
        card = self.catalogue.card(receipts["certificates"][0]["id"])
        self.assertEqual(card["incomplete_evaluation_reasons"], ["period too long"])
        self.assertIsNone(card["missing_hypotheses"])
        with self.assertRaisesRegex(Conflict, "replay schema"):
            self.catalogue.export(card["id"])
        job = self.catalogue.jobs({})["jobs"][0]
        self.assertTrue(job["domain_enumerated"])
        self.assertFalse(job["evaluation_completed"])
        self.assertEqual(job["legacy_deferred_evaluations"][0]["reason"], "legacy limit")
        recorded = self.catalogue.query({"replay_verified": "true"})["certificates"]
        self.assertEqual(len(recorded), 1)
        self.assertEqual(self.catalogue.card(recorded[0]["id"])["ingestion_origins"][0]["original_source"], self.source)
        front = self.catalogue.frontiers({"objective": "first_order_balance"})["proof_accessibility_frontier"]
        self.assertEqual(len(front), 2)
        self.assertEqual(len({row["comparison_group"] for row in front}), 2)
        self.assertEqual(self.catalogue.problems()["open_problem"][0]["id"], "OP-11")
        docs = self.root / "docs/benchmarks"
        docs.mkdir(parents=True)
        (docs / "open-problems.toml").write_text('[[problem]]\nid = "OP-99"\ntitle = "An open test problem"\n', encoding="utf-8")
        self.assertEqual(Catalogue(self.config, root=self.root).problems()["open_problem_registry"][0]["id"], "OP-99")

    def test_queue_bounds_deduplication_and_browser_rejection(self):
        enabled = replace(self.config, allow_requests=True)
        request = dict(adapter="rational-log", inputs=[SPEC], max_candidates=1, max_wall_seconds=30)
        with self.listener(enabled) as server:
            path = "/api/v1/requests"
            for invalid in (
                dict(request, max_candidates=MAX_CANDIDATES + 1), dict(request, max_wall_seconds=MAX_WALL_SECONDS + 1),
                dict(request, max_candidates=True), dict(request, command="unsafe"),
                dict(request, adapter="arbitrary"), dict(request, inputs=[SPEC, SPEC]), dict(request, inputs=[{"a": 0.5}]),
            ):
                self.assertEqual(self.http(server, path, "POST", invalid)[0], 400)
            self.assertEqual(self.http(server, path, "POST", request, {"Origin": "http://untrusted.invalid"})[0], 403)
            status, first = self.http(server, path, "POST", request)
            self.assertEqual(status, 201)
            self.assertFalse(first["duplicate"])
            status, duplicate = self.http(server, path, "POST", dict(reversed(list(request.items()))))
            self.assertEqual(status, 200)
            self.assertTrue(duplicate["duplicate"])
            self.assertEqual(first["id"], duplicate["id"])
            self.assertEqual(len(self.http(server, path)[1]["requests"]), 1)
        self.assertEqual(list(self.data.iterdir()), [])
        with self.assertRaises(PermissionError):
            RequestQueue(self.config).list()

    def test_repo_local_skill_discovery_files_are_identical(self):
        locations = [ROOT / path / "skills/arithmetic-research-engine/SKILL.md" for path in (".agents", ".claude")]
        for location in locations:
            self.assertTrue(location.is_file())
            self.assertFalse(location.is_symlink())
            body = location.read_text(encoding="utf-8")
            self.assertTrue(body.startswith("---\nname: arithmetic-research-engine\ndescription:"))
            for link in ("../../../docs/engine/agent-skill.md", "../../../docs/engine/query-api.md"):
                self.assertIn(link, body)
                self.assertTrue((location.parent / link).resolve().is_file())
        self.assertEqual(locations[0].read_bytes(), locations[1].read_bytes())


if __name__ == "__main__":
    unittest.main()
