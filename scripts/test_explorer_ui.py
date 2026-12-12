"""Loopback Explorer acceptance checks with isolated, synthetic research databases."""
from contextlib import closing, contextmanager
from copy import deepcopy
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPConnection
import json
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import time
import unittest
from unittest.mock import patch
from urllib.parse import urlencode

from arithmetic_engine.analysis import OBJECTIVES
from arithmetic_engine.api import ResearchAPI
from arithmetic_engine.config import Config, bind_address
from arithmetic_engine.dashboard import ASSETS, CSP, MultiDashboard, ThreadingHTTPServer, make_handler
from arithmetic_engine.explorer.projection import ExplorerData, frontier_axes
from arithmetic_engine.migration import migrate, rollback
from arithmetic_engine.verifier import ROOT, certify, digest, encode, fingerprint

HERE = ROOT / "scripts/arithmetic_engine"
CLI = ROOT / "scripts/arithmetic_research_engine.py"
EXTRA = "/api/v1/explorer"
LOG = {"target": "ln 2", "nodes": ["-1/2"], "coefficients": [-1], "slopes": [1], "N": 4}
CANARY = '<img src=x onerror=globalThis.canary=1><svg onload=globalThis.canary=1>"><script>globalThis.canary=1</script>'
LOG_JOB, THETA_JOB, LEGACY_JOB = "a" * 64, "b" * 64, "c" * 64


class Shell(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.routes = set()
        self.resources = set()
        self.ids = set()
        self.feed(source)

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if tag == "script" and "src" in attrs:
            self.resources.add(attrs["src"])
        if tag == "link" and "href" in attrs:
            self.resources.add(attrs["href"])
        if tag == "a" and attrs.get("href", "").startswith("#/"):
            self.routes.add(attrs["href"])
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if "style" in attrs or any(key.startswith("on") for key in attrs):
            raise AssertionError("Inline executable HTML attribute")


def log_row(template, index, window, bounds, model="a", scope="asymptotic_limsup"):
    cert = deepcopy(template)
    cert["id"] = digest(["explorer log fixture", index])
    cert["source_revision"]["checker_sha256"] = str(index % 2 + 1) * 64
    cert["input"].update(b=2, model=model, label=CANARY if index == 1 else "Fixture")
    result = cert["result"]
    result.update(theorem_ids=["GF-265"] if index < 8 else ["GF-235"],
                  open_problem_ids=["EOP-900"] if index <= 3 else [],
                  missing_hypotheses=["distributional theorem", CANARY] if index == 1 else [],
                  formula=CANARY if index == 1 else "(-1) * log(1 + (-1/2))")
    result.pop("usable_post_clearing_window", None)
    if window is not None:
        result["usable_post_clearing_window"] = window
    profile = "asymptotic/binary-joint/total=limsup enclosure/depth=limsup enclosure/odd=limit enclosure"
    if scope == "finite_measurement":
        profile = "finite/synthetic"
    result["profiles"] = [dict(profile=profile, evidence="Paper proof" if scope != "finite_measurement" else "Finite certificate",
                               objectives={
                                   "total_denominator_rate": dict(unit="nats per bit, limsup enclosure", direction="min", bounds=bounds),
                                   "off_radix_rate": dict(unit="nats per bit", direction="min", bounds=bounds),
                                   "radix_depth_rate": dict(unit="binary digits per bit", direction="min", bounds=["1/4", "1/3"]),
                               })]
    return cert


def insert_candidate(db, cert, job=None):
    raw = encode(cert)
    db.execute("INSERT INTO candidates VALUES (?, ?, ?, 0)", (cert["id"], cert["adapter"], raw))
    if job:
        db.execute("INSERT INTO job_candidates VALUES (?, ?, ?)", (job, cert["id"], cert["input"].get("label")))
    return raw


def insert_job(db, identity, checker, total, adapter):
    config = {"mode": "verify", "bounds": [{"adapter": adapter, "input": {}}] * total}
    db.execute("INSERT INTO jobs VALUES (?, ?, ?, 0, ?, ?, '{}', 'complete', NULL)",
               (identity, encode(config), encode(checker), total, total))


def make_fixtures(root):
    data = root / "data"
    data.mkdir()
    config = Config.load(data_dir=data, state_dir=root / "state", environ={})
    source = dict(revision="1" * 40, dirty_scripts=False, checker_sha256=fingerprint())
    authentic = json.loads(encode(certify("rational-log", LOG, source)))
    baseline_bounds = [("1/4", "1/3"), ("467512/1000000", "467513/1000000"), ("1/2", "2/3")]
    original = data / "log.sqlite"
    with closing(sqlite3.connect(original)) as db:
        migrate(db)
        with db:
            insert_job(db, LOG_JOB, source, 14, "rational-log")
            original_bytes = insert_candidate(db, authentic, LOG_JOB)
            windows = [0, 1, 2, None] * 3
            logs = [log_row(authentic, i, window, baseline_bounds[i % 3],
                            model="b" if i in {3, 6} else "a",
                            scope="finite_measurement" if i == 7 else "asymptotic_limsup")
                    for i, window in enumerate(windows)]
            for cert in logs:
                insert_candidate(db, cert, LOG_JOB)
            db.execute("UPDATE jobs SET source=? WHERE id=?", (encode(source), LOG_JOB))

    laws = []
    with closing(sqlite3.connect(data / "laws.sqlite")) as db:
        migrate(db)
        with db:
            for order, base in ((0, 2), (1, 3), (2, 2), (3, 2), (2, 10), (None, 2)):
                width = (order if order is not None else 2) + 1
                # Perturb opposite children of each prefix. Shorter marginals
                # stay uniform while width order + 1 is nonuniform.
                frequencies = {k: [str(Fraction(1, base**k))] * base**k for k in range(1, width + 1)}
                if order is not None:
                    step = Fraction(1, 2 * base**width)
                    frequencies[width][0] = str(Fraction(1, base**width) + step)
                    frequencies[width][1] = str(Fraction(1, base**width) - step)
                adapter = "order-extension-synthesis" if base in {3, 10} or order is None else "quadratic-digit-law"
                result = {"status": "certified", "evidence": "Paper proof", "theorem_ids": ["GF-255"],
                          "barrier_ids": ["BA-74"], "missing_hypotheses": [], "normality_order_lower": order if order is not None else 2,
                          "witness": {"frequencies": frequencies}, "limiting_discrepancy": "1/8"}
                if order is not None:
                    result["exact_normality_order"] = order
                cert = dict(authentic, id=digest(["laws fixture", order, base]), input={"base": base, "target": "Fixture law"},
                            result=result, adapter=adapter)
                laws.append(cert)
                insert_candidate(db, cert)

    theta = data / "theta.sqlite"
    with closing(sqlite3.connect(theta)) as db:
        migrate(db)
        with db:
            insert_job(db, THETA_JOB, source, 47, "theta")
            for i in range(45):
                spec = {"d": 101 + i, "label": CANARY if i == 1 else "Pending", "max_half_period": 16}
                db.execute("INSERT INTO incomplete_evaluations VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                           (THETA_JOB, i, "0", digest(spec), "theta", encode(spec), None, CANARY if i == 1 else "Bound reached",
                            "SearchLimit", encode({"max_half_period": 17 + i}), i, "pending", None))
            db.execute("INSERT INTO deferred_evaluations VALUES (?, 45, '0', 'Fixture legacy receipt')", (THETA_JOB,))

    legacy = data / "legacy.sqlite"
    with closing(sqlite3.connect(legacy)) as db:
        migrate(db)
        rollback(db, target=2)
        with db:
            insert_job(db, LEGACY_JOB, source, 1, "rational-log")
            legacy_cert = dict(authentic, id=digest("legacy fixture"), source_revision={})
            insert_candidate(db, legacy_cert, LEGACY_JOB)

    with closing(sqlite3.connect(data / "locked.sqlite")) as db:
        migrate(db)
    registry = root / "registry/docs/benchmarks"
    registry.mkdir(parents=True)
    (registry / "open-problems.toml").write_text("""
[[problem]]
id = "EOP-900"
title = "Synthetic problem for Explorer tests"
statement = "Fixture statement."
tracker_status = "Fixture tracker status"
project_status = "Fixture project status"
historical_priority = "Fixture priority"
human_review_status = "Fixture review status"
open_part = "Fixture remaining obligation."
internal_progress = "Fixture strongest result."
bc_ids = ["BC-09"]
bf_ids = ["BF-23"]

[[problem]]
id = "EOP-901"
title = "Fixture with missing optional fields"
""", encoding="utf-8")
    shutil.copyfile(ROOT / "docs/benchmarks/arithmetic-families.toml", registry / "arithmetic-families.toml")
    return config, dict(logs=logs, authentic=authentic, authentic_bytes=original_bytes.encode(), laws=laws,
                        legacy=legacy_cert, legacy_path=legacy, theta=theta, root=root / "registry")


@contextmanager
def listener(config, root=None, port=0, dashboard=None):
    service = ResearchAPI(config)
    dashboard = dashboard or MultiDashboard(config.data_dir)
    with patch("arithmetic_engine.dashboard.ExplorerData", side_effect=lambda catalogue: ExplorerData(catalogue, root)):
        handler = make_handler(dashboard, service)
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            yield server
        finally:
            server.shutdown()
            thread.join()


class ExplorerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = TemporaryDirectory()
        cls.addClassCleanup(temporary.cleanup)
        cls.config, cls.fixtures = make_fixtures(Path(temporary.name).resolve())
        context = listener(cls.config, cls.fixtures["root"])
        cls.server = context.__enter__()
        cls.addClassCleanup(context.__exit__, None, None, None)

    def fetch(self, path, opts=None, *, http_status=200, headers=None, method="GET", body=None, server=None):
        if opts:
            path += "?" + urlencode(opts)
        with closing(HTTPConnection("127.0.0.1", (server or self.server).server_port, timeout=15)) as http:
            http.request(method, path, body=body, headers=headers or {})
            with http.getresponse() as response:
                content = response.read()
                self.assertEqual(response.status, http_status, content[:300])
                return dict(response.getheaders()), content

    def api(self, path, opts=None, **kwargs):
        return json.loads(self.fetch(path, opts, **kwargs)[1])

    def query(self, **params):
        return self.api(EXTRA + "/certificates", dict(params, facets=1))

    def test_shell_assets_and_security_headers(self):
        headers, body = self.fetch("/")
        self.assertEqual(headers["Content-Security-Policy"], CSP)
        self.assertEqual(headers["Cross-Origin-Resource-Policy"], "same-origin")
        self.assertEqual(headers["Referrer-Policy"], "no-referrer")
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(self.server.server_address[0], "127.0.0.1")
        with self.assertRaises(ValueError):
            bind_address("0.0.0.0")
        shell = Shell(body.decode())
        self.assertEqual(shell.routes, {"#/overview", "#/jobs", "#/certificates", "#/frontiers", "#/laws", "#/problems"})
        self.assertTrue({"main", "sections", "drawer", "sheet", "status", "theme"} <= shell.ids)
        self.assertTrue(all("/" + resource in dict((row[0], row[1]) for row in ASSETS) for resource in shell.resources))
        for route, relative, content_type in ASSETS:
            with self.subTest(route=route):
                headers, data = self.fetch(route)
                self.assertIn(content_type, headers["Content-Type"])
                self.assertEqual(data, (HERE / relative).read_bytes())
                source = data.decode().replace("http://www.w3.org/2000/svg", "")
                self.assertNotRegex(source, r"(?i)https?://|\b(?:innerHTML|outerHTML|insertAdjacentHTML|eval|document\.write)\b|"
                                            r"\b(?:javascript|data):(?=[^\s])|new\s+Function|setTimeout\s*\(\s*['\"]")
                if relative.endswith(".js") and shutil.which("node"):
                    subprocess.run(["node", "--input-type=module", "--check"], input=data, check=True, capture_output=True)
        self.fetch("/", http_status=400, headers={"Host": "attacker.invalid"})
        self.fetch("/dashboard.css", http_status=400, headers={"Host": "127.0.0.1:1"})
        self.fetch("/explorer/projection.py", http_status=404)
        self.fetch("/explorer/%2e%2e/dashboard.py", http_status=404)
        self.fetch("/api/v1/health", http_status=400, headers={"Host": "attacker.invalid"})
        self.assertTrue(self.api("/api/v1/health")["source_read_only"])
        self.assertGreater(len(self.api("/api/v1/databases")["databases"]), 1)
        self.assertEqual(self.api("/api/explorer-mode"), {"mode": "multi", "published": False})

    def test_01_positive_usable_window_and_facets(self):
        fixture = self.fixtures["logs"] + [self.fixtures[key] for key in ("authentic", "legacy")]
        for threshold in (0, 1):
            with self.subTest(threshold=threshold):
                data = self.query(target="BC-09", window_gt=threshold, sort="window:desc")
                expected = {row["id"] for row in fixture if Fraction(row["result"].get("usable_post_clearing_window", 0)) > threshold}
                rows = data["page"]["rows"]
                self.assertEqual({row["certificate_id"] for row in rows}, expected)
                self.assertEqual(data["page"]["total"], len(rows))
                self.assertEqual(data["no_window"], 3)
                for row in rows:
                    self.assertGreater(Fraction(row["window"]["bounds"][0]), threshold)
                    self.assertEqual(row["window"]["scope"], "finite_measurement")
                    self.assertEqual(row["window"]["evidence"], "Finite certificate")
                self.assertEqual(dict(data["facets"]["adapter"])["rational-log"], len(rows))

    def test_02_reference_and_passport_guardrail(self):
        data = self.api(EXTRA + "/frontiers", {"target": "BC-09", "references": 1})
        baseline = (Fraction("467512/1000000"), Fraction("467513/1000000"))
        selectors = [
            entry for entry in data["passports"]
            if entry["passport"]["x"]["name"] == "total_denominator_rate"
        ]
        self.assertGreaterEqual(len(selectors), 3)
        by_model = {}
        outcomes = set()
        for entry in selectors:
            group = self.api(EXTRA + "/frontiers", {"passport": entry["id"], "references": 1})["panels"][0]
            passport = group["passport"]
            self.assertEqual({point["passport_id"] for point in group["points"]}, {entry["id"]})
            if passport["scope"] == "finite_measurement":
                self.assertIsNone(group["reference"])
                self.assertEqual({p["comparison"] for p in group["points"]}, {"different quantity or normalization"})
                continue
            if "model" not in passport["model"]:
                continue
            self.assertEqual(tuple(map(Fraction, group["reference"]["bounds"])), baseline)
            by_model[passport["model"]["model"]] = group["id"]
            for point in group["points"]:
                lo, hi = map(Fraction, point["x"])
                phrase = "below baseline" if hi < baseline[0] else "above baseline" if lo > baseline[1] else "overlaps baseline"
                self.assertEqual(point["comparison"], phrase)
                outcomes.add(phrase)
        self.assertEqual(len(set(by_model.values())), 2)
        self.assertEqual(len(outcomes), 3)

    def test_frontier_metric_collisions(self):
        metric = dict(name="total_denominator_rate", objective=OBJECTIVES[2], unit="nats",
                      evidence="Paper proof", definition="shared", scope="asymptotic_limsup",
                      direction="min", bounds=["1/3", "1/2"])
        distinct = dict(metric, unit="bits")
        collision = dict(metric, bounds=["1/2", "2/3"])
        off_radix = dict(metric, name="off_radix_rate")
        depth = dict(metric, name="radix_depth_rate")
        finite_off, finite_depth = (dict(axis, scope="finite_measurement", evidence="Finite certificate")
                                    for axis in (off_radix, depth))
        axes, ambiguous = frontier_axes([metric, dict(metric), distinct, off_radix, depth, finite_off, finite_depth])
        self.assertFalse(ambiguous)
        self.assertCountEqual(axes, [("interval", metric, None), ("interval", distinct, None),
                                     ("pareto", off_radix, depth), ("pareto", finite_off, finite_depth)])
        axes, ambiguous = frontier_axes([metric, collision, distinct, off_radix, depth,
                                         dict(off_radix, bounds=collision["bounds"])])
        self.assertTrue(ambiguous)
        self.assertEqual(axes, [("interval", distinct, None)])

    def test_03_exact_order_and_law_oracle(self):
        exact = self.query(tab="exact", exact_order_ge=2)["page"]["rows"]
        expected = {row["id"] for row in self.fixtures["laws"] if row["result"].get("exact_normality_order", -1) >= 2}
        self.assertEqual({row["certificate_id"] for row in exact}, expected)
        self.assertEqual(self.query(tab="lower", order_lower_ge=2)["page"]["total"], 1)
        for row in exact:
            depth, base = int(row["exact_order"]), row["radix"]
            self.assertEqual(int(row["first_nonuniform_width"]), depth + 1)
            for width in range(1, depth + 2):
                path = EXTRA + "/cards/" + row["id"] + "/laws"
                data = self.api(path, {"width": width, "limit": 200})
                values = [Fraction(entry["frequency"]) for entry in data["page"]["rows"]]
                if data["page"]["next_cursor"]:
                    page = self.api(path, {"width": width, "limit": 200, "cursor": data["page"]["next_cursor"]})
                    while True:
                        values.extend(Fraction(entry["frequency"]) for entry in page["page"]["rows"])
                        if not page["page"]["next_cursor"]:
                            break
                        page = self.api(path, {"width": width, "limit": 200, "cursor": page["page"]["next_cursor"]})
                self.assertEqual(sum(values), 1)
                self.assertEqual(all(value == Fraction(1, base**width) for value in values), width <= depth)

    def test_04_incomplete_exact_inputs_paginate(self):
        directory = self.api(EXTRA + "/jobs", {"adapter": "theta", "incomplete": "1"})
        self.assertEqual(directory["page"]["total"], 1)
        job = directory["page"]["rows"][0]
        self.assertEqual(job["status"], "domain_enumerated_unevaluated")
        self.assertEqual(job["incomplete_count"], 46)
        base = EXTRA + "/jobs/" + job["database"] + "/" + THETA_JOB
        first = self.api(base, {"tab": "unresolved", "limit": 32})["job"]["receipts"]
        second = self.api(base, {"tab": "unresolved", "limit": 32, "cursor": first["next_cursor"],
                                 "snapshot": first["snapshot"]})["job"]["receipts"]
        self.assertEqual(len(second["rows"]), 14)
        self.assertTrue(second["rows"][-1]["legacy"])
        with closing(sqlite3.connect(self.fixtures["theta"])) as db:
            expected = db.execute("SELECT input_json, required_resource_json FROM incomplete_evaluations ORDER BY work_unit_index").fetchall()
        self.assertEqual([(row["input_exact"], row["resource_exact"]) for row in first["rows"] + second["rows"][:-1]], expected)
        malicious = first["rows"][1]
        self.assertEqual(malicious["failure_reason"], CANARY)
        receipt = self.api("/api/v1/certificates/" + malicious["card_id"])
        self.assertEqual(receipt["parameters"]["label"], CANARY)
        self.assertIn(CANARY, receipt["incomplete_evaluation_reasons"])

    def test_05_theorem_unfiltered_route_and_card(self):
        expected = {row["id"] for row in self.fixtures["logs"] if "GF-265" in row["result"]["theorem_ids"]}
        old = self.api("/api/v1/certificates", {"theorem_family": "GF-265"})
        modern = self.query(gf="GF-265")
        self.assertEqual({row["certificate_id"] for row in old["certificates"]}, expected)
        self.assertEqual({row["certificate_id"] for row in modern["page"]["rows"]}, expected)
        self.assertEqual(dict(modern["facets"]["gf"])["GF-265"], len(expected))
        card = self.api("/api/v1/certificates/" + self.fixtures["logs"][1]["id"])
        self.assertEqual(card["formula"]["text"], CANARY)
        self.assertIn("GF-265", [x["id"] for x in card["links"]["theorems"]])

    def test_06_eop_problem_registry_and_benchmark_ids(self):
        raw = self.api("/api/v1/problems")
        self.assertIn("EOP-900", {row["id"] for row in raw["open_problem"]})
        data = self.api(EXTRA + "/problems")
        entry, optional = data["problems"]
        self.assertEqual(entry["id"], "EOP-900")
        self.assertEqual([entry[key] for key in ("tracker_status", "project_status", "historical_priority", "human_review_status")],
                         ["Fixture tracker status", "Fixture project status", "Fixture priority", "Fixture review status"])
        self.assertNotIn("historical_priority", optional)
        total = self.query(op=entry["id"])["page"]["total"]
        self.assertEqual(sum(entry["counts"].values()), total)
        self.assertEqual(len(data["constants"]), 50)
        self.assertGreater(len(data["families"]), 0)

    def test_07_byte_identical_export_and_cli_replay(self):
        cert = self.fixtures["authentic"]
        path = "/api/v1/certificates/" + cert["id"]
        card = self.api(path)
        details = self.api(EXTRA + "/cards/" + cert["id"])
        self.assertEqual(self.api(path + "/export"), cert)
        headers, body = self.fetch(path + "/export", headers={"Accept": "application/octet-stream"})
        name = cert["id"][:12] + ".json"
        self.assertEqual(headers["Content-Disposition"], 'attachment; filename="' + name + '"')
        self.assertEqual(body, self.fixtures["authentic_bytes"])
        self.assertEqual(details["sha256"], sha256(body).hexdigest())
        with TemporaryDirectory() as directory:
            exported = Path(directory) / name
            exported.write_bytes(body)
            args = card["replay"]["command"].split()[1:]
            args[-1] = str(exported)
            command = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(command.returncode, 0, command.stderr)
            self.assertIn("verified", command.stdout.lower())

    def test_08_queue_permissions_limits_and_deduplication(self):
        fixture = json.dumps({"adapter": "rational-log", "inputs": [LOG], "max_candidates": 1, "max_wall_seconds": 30})
        headers = {"Content-Type": "application/json"}
        self.fetch("/api/v1/requests", method="POST", headers=headers, body=fixture, http_status=403)
        with listener(replace(self.config, allow_requests=True)) as enabled:
            browser = dict(headers, Origin="http://127.0.0.1:" + str(enabled.server_port))
            self.fetch("/api/v1/requests", method="POST", headers=browser, body=fixture, http_status=403, server=enabled)
            receipt = self.api("/api/v1/requests", method="POST", headers=headers, body=fixture, http_status=201, server=enabled)
            duplicate = self.api("/api/v1/requests", method="POST", headers=headers, body=fixture, server=enabled)
            self.assertEqual(receipt["id"], duplicate["id"])
            self.assertTrue(duplicate["duplicate"])
            self.assertEqual(self.api("/api/v1/requests", server=enabled)["requests"][0]["status"], "queued")
            over_limit = fixture.replace('"max_candidates": 1', '"max_candidates": 257')
            self.fetch("/api/v1/requests", method="POST", headers=headers, body=over_limit, http_status=400, server=enabled)

    def test_09_exclusive_lock_and_recovery(self):
        db = self.config.data_dir / "locked.sqlite"
        locked = digest(db.name)
        self.assertEqual(next(row for row in self.api(EXTRA + "/overview")["sources"] if row["id"] == locked)["status"], "available")
        with closing(sqlite3.connect(db)) as conn:
            conn.execute("BEGIN EXCLUSIVE")
            try:
                overview = self.api(EXTRA + "/overview")
                self.assertEqual(next(row for row in overview["sources"] if row["id"] == locked)["status"], "locked")
                self.assertTrue(any(row["status"] == "available" and row["id"] != locked for row in overview["sources"]))
                headers, _ = self.fetch(EXTRA + "/jobs/" + locked + "/" + "0" * 64, http_status=503)
                self.assertEqual(headers["Retry-After"], "2")
            finally:
                conn.rollback()
        self.assertEqual(next(row for row in self.api(EXTRA + "/overview")["sources"] if row["id"] == locked)["status"], "available")

    def test_10_legacy_read_only_receipt(self):
        path = self.fixtures["legacy_path"]
        before = sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns, sorted(path.parent.iterdir())
        data = self.api(EXTRA + "/jobs", {"db": digest(path.name)})
        job = data["page"]["rows"][0]
        self.assertEqual(job["schema"], 2)
        self.assertTrue(next(row for row in data["sources"] if row["id"] == job["database"])["legacy"])
        self.api(EXTRA + "/jobs/" + job["database"] + "/" + job["id"])
        identity = self.fixtures["legacy"]["id"]
        card = self.api("/api/v1/certificates/" + identity)
        details = self.api(EXTRA + "/cards/" + identity)
        self.assertEqual(card["source_revision"], {})
        self.assertTrue(details["legacy"])
        self.fetch("/api/v1/certificates/" + identity + "/export", headers={"Accept": "application/octet-stream"})
        self.api(EXTRA + "/frontiers", {"db": job["database"]})
        self.assertEqual(before, (sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns, sorted(path.parent.iterdir())))

    def test_large_paging_snapshot_and_exact_threshold(self):
        with TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            data = root / "data"
            data.mkdir()
            config = Config.load(data_dir=data, state_dir=root / "state", environ={})
            database = data / "large.sqlite"
            with closing(sqlite3.connect(database)) as db:
                migrate(db)
                with db:
                    for i in range(20_000):
                        item = {"id": digest(["large fixture", i]), "adapter": "rational-log", "schema": 1,
                                "input": {"target": "BC-09", "b": 2},
                                "result": {"status": "certified", "margin": str(Fraction(i, 4000))}}
                        insert_candidate(db, item)
            with listener(config) as server:
                opts = {"margin_ge": "4999/1000", "limit": 2}
                first = self.api(EXTRA + "/certificates", opts, server=server)["page"]
                self.assertEqual(first["total"], 4)
                elapsed = []
                for _ in range(5):
                    start = time.monotonic()
                    self.api(EXTRA + "/certificates", opts, server=server)
                    elapsed.append(time.monotonic() - start)
                self.assertLess(max(elapsed), 3)
                second = self.api(EXTRA + "/certificates", dict(opts, cursor=first["next_cursor"]), server=server)["page"]
                ids = {row["id"] for row in first["rows"] + second["rows"]}
                self.assertEqual(len(ids), 4)
                self.fetch(EXTRA + "/certificates", dict(opts, cursor=first["next_cursor"], margin_ge="0"),
                           http_status=409, server=server)

    def test_theme_contrast(self):
        source = (HERE / "dashboard.css").read_text(encoding="utf-8")
        dark = source.split(':root[data-theme="dark"] {', 1)[1].split("}", 1)[0]
        light = source.split("}", 1)[0]

        def luminance(code):
            channels = [int(code[start:start + 2], 16) / 255 for start in (0, 2, 4)]
            r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055)**2.4 for x in channels]
            return 0.2126*r + 0.7152*g + 0.0722*b

        tests = [(fg, bg, 4.5) for fg in ("fg", "muted", "accent") for bg in ("bg", "surface", "sunken", "accent-bg")]
        tests += [(key, key + "-bg", 4.5) for key in ("ok", "warn", "bad")]
        tests += [(key, bg, 3) for key in ("rule", "accent", "ref", "s3", "s4") for bg in ("bg", "surface", "sunken")]
        for theme in (light, dark):
            colors = {key: luminance(value) for key, value in re.findall(r"--([\w-]+): #([0-9a-f]{6})\b", theme)}
            for fg, bg, minimum in tests:
                with self.subTest(fg=fg, bg=bg, theme=theme[:45]):
                    lo, hi = sorted([colors[fg], colors[bg]])
                    self.assertGreaterEqual((hi + 0.05) / (lo + 0.05), minimum)

    @unittest.skipUnless(shutil.which("node"), "Node is unavailable")
    def test_hostile_data_in_real_renderers_and_dashboard_retry(self):
        identity = self.fixtures["logs"][1]["id"]
        databases = self.api(EXTRA + "/jobs", {"adapter": "theta"})
        theta = databases["page"]["rows"][0]
        job_route = f"/jobs/{theta['database']}/{theta['id']}"
        card = self.api("/api/v1/certificates/" + identity)
        card.update(self.api(EXTRA + "/cards/" + identity), verification="not_replayed",
                    identifiers=[*card["theorem_ids"], CANARY])
        overview = self.api(EXTRA + "/overview")
        locked_db = self.config.data_dir / "locked.sqlite"
        with closing(sqlite3.connect(locked_db)) as conn:
            conn.execute("BEGIN EXCLUSIVE")
            locked = self.api(EXTRA + "/overview")
        fixture = dict(canary=CANARY, card=card, overview=overview, locked=locked, job_route=job_route,
                       jobs=databases, job=self.api(EXTRA + job_route, {"tab": "unresolved"}),
                       certificates=self.query(gf="GF-265"), laws=self.query(tab="exact", exact_order_ge=2),
                       frontiers=self.api(EXTRA + "/frontiers", {"target": "BC-09"}),
                       problems=self.api(EXTRA + "/problems"))
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "package.json").write_text('{"type":"module"}', encoding="utf-8")
            (root / "fixture.json").write_text(json.dumps(fixture), encoding="utf-8")
            shutil.copytree(HERE / "explorer", root / "explorer", ignore=shutil.ignore_patterns("*.py", "__pycache__"))
            shutil.copyfile(HERE / "dashboard.js", root / "dashboard.js")
            test = root / "test.mjs"
            test.write_text(r"""
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {route} from "./explorer/router.js";
import {retryDelay} from "./explorer/api.js";
import {node} from "./explorer/format.js";
import * as charts from "./explorer/charts.js";
import * as views from "./explorer/views.js";

const fixture = JSON.parse(readFileSync(new URL("fixture.json", import.meta.url), "utf8"));
const hostile = fixture.canary;
const requests = [];
function network(kind, value) {
  requests.push([kind, value]);
  throw new Error("Unexpected network access");
}
globalThis.fetch = url => network("fetch", url);
for (const name of ["XMLHttpRequest", "WebSocket", "EventSource", "Image"]) {
  globalThis[name] = class { constructor(url) { network(name, url); } };
}
Object.defineProperty(globalThis, "navigator", {value: {sendBeacon: url => network("beacon", url)}});
globalThis.canary = 0;

// Model text nodes and attributes separately. Reject parsing sinks and any
// attempt to construct executable markup or resource-loading elements.
class DOMNode extends EventTarget {
  constructor(name, text = "") {
    super();
    assert.doesNotMatch(name, /^(?:script|img|image|iframe|object|embed|link|style|foreignObject)$/i);
    this.localName = name;
    this.text = text;
    this.children = [];
    this.attrs = new Map();
    this.dataset = {};
  }
  append(...children) { this.children.push(...children.map(child => child instanceof DOMNode ? child : new DOMNode("#text", child))); }
  replaceChildren(...children) { this.children = []; this.text = ""; this.append(...children); }
  insertBefore(child, before) { this.children.splice(this.children.indexOf(before), 0, child); }
  setAttribute(key, value) {
    assert.doesNotMatch(key, /^(?:on|src|xlink:href)/i);
    this.attrs.set(key, String(value));
  }
  getAttribute(key) { return this.attrs.get(key); }
  get id() { return this.getAttribute("id"); }
  get textContent() { return this.text + this.children.map(child => child.textContent).join(""); }
  set textContent(value) { this.replaceChildren(String(value)); }
  set href(value) { assert.doesNotMatch(value, /^javascript:/i); this.setAttribute("href", value); }
  set src(value) { network("resource", value); }
  set innerHTML(value) { assert.fail("HTML sink used: " + value); }
  set outerHTML(value) { assert.fail("HTML sink used: " + value); }
  insertAdjacentHTML() { assert.fail("HTML sink used"); }
  *walk() { yield this; for (const child of this.children) yield* child.walk(); }
  querySelectorAll(selector) {
    const attribute = /^\[([\w-]+)="([^"]+)"\]$/.exec(selector);
    return [...this.walk()].slice(1).filter(item => attribute ? item.getAttribute(attribute[1]) === attribute[2] :
      selector.startsWith("#") ? item.id === selector.slice(1) : item.localName === selector);
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0]; }
  closest(selector) { return this.id === selector.slice(1) ? this : null; }
  focus() { document.activeElement = this; }
}
globalThis.Node = DOMNode;
globalThis.SVGElement = class extends DOMNode {};
globalThis.document = Object.assign(new EventTarget(), {
  createElement: tag => new DOMNode(tag), createElementNS: (_, tag) => new SVGElement(tag),
  createTextNode: text => new DOMNode("#text", text), write() { assert.fail("HTML sink used"); },
});
globalThis.location = new URL("http://127.0.0.1/#/overview");

const routeFor = path => route("#" + path);
fixture.certificates.sources[0].name = hostile;
fixture.certificates.sources[0].reason = hostile;
fixture.certificates.sources[0].status = "unavailable";
fixture.card.database_name = hostile;
fixture.card.result.theorem_ids.push(hostile);
fixture.job.database_name = "proof's " + hostile;
const input = {label: hostile, value: "1e-3"};
const bars = charts.bars(hostile, [input, {label: "Known zero", value: "0"}]);
const [discrepancy] = charts.discrepancy([{title: hostile, rows: [{label: hostile, bounds: ["0", "1e-3"]}]}]);
const stacked = charts.stacked(hostile, [{label: hostile, values: ["1e-3", "9"]},
  {label: hostile, values: ["12345678901234", "123456789012345"]}], ["Recorded", "Remaining"]);
assert.equal(bars.querySelectorAll("rect").length, 1);
assert.equal(discrepancy.querySelectorAll("circle").length, 0);
assert.equal(stacked.querySelectorAll("rect").length, 2);
for (const chart of [bars, discrepancy, stacked]) {
  assert.match(chart.querySelector("svg").textContent, /…/);
  assert.match(chart.querySelector("svg").textContent, /See data table/);
  assert.match(chart.querySelector("table").textContent, /1e-3/);
}
assert(stacked.querySelectorAll("text").some(item => item.textContent === "123456789012…"));
bars.querySelector("g").dispatchEvent(new Event("pointerenter"));
assert(bars.querySelector('[role="tooltip"]').textContent.includes(hostile));

const list = node("div", views.certificateView(routeFor("/certificates"), fixture.certificates));
const job = node("div", views.jobView(routeFor(fixture.job_route + "?tab=unresolved"), fixture.job));
const card = node("div", views.cardView(routeFor("/certificates"), {...fixture.card, row: fixture.card}, null));
for (const view of [list, job, card, bars, discrepancy, stacked]) {
  const literal = [...view.walk()].filter(item => item.localName === "#text");
  for (const fragment of ["<img src=x onerror=", '"><script>globalThis.canary=1</script>']) {
    assert(literal.some(item => item.textContent.includes(fragment)), fragment);
  }
}
assert(job.querySelectorAll("pre").some(item => item.textContent.includes("proof'\\''s")));
assert(job.querySelectorAll("pre").some(item => item.textContent.includes("proof''s")));
fixture.problems.problems.find(row => row.id === "EOP-900").links = [
  {label: hostile, url: "javascript:globalThis.canary=1"},
];
const problem = node("div", views.problemsView(routeFor("/problems/EOP-900"), fixture.problems));
assert.equal([...problem.walk()].find(item => item.textContent === hostile && item.localName === "span").getAttribute("href"), undefined);
const rendered = node("div", [list, card, job, bars, discrepancy, stacked,
  views.overviewView(routeFor("/overview"), {data: fixture.overview}),
  views.jobsView(routeFor("/jobs"), fixture.jobs, false),
  views.certificateView(routeFor("/laws"), fixture.laws),
  views.frontiersView(routeFor("/frontiers"), fixture.frontiers),
  problem]);
assert.doesNotMatch(rendered.textContent, /\b(?:score|percent proved|almost|close to proof)\b/i);
assert.equal(globalThis.canary, 0);
assert.deepEqual(requests, []);

// Use the production dashboard with a fake clock and recorded loopback
// responses. The locked response is captured from a real SQLite lock.
const shell = node("div", ["main", "workspace", "connection", "mode", "drawer", "sheet", "help-dialog", "help",
  "theme", "skip", "status"].map(id => node("div", null, {id})));
document.getElementById = id => shell.querySelector("#" + id);
document.querySelectorAll = () => [];
document.documentElement = node("html");
globalThis.window = new EventTarget();
globalThis.history = {};
globalThis.matchMedia = () => Object.assign(new EventTarget(), {matches: false});
let now = 0, serial = 0, payload = fixture.locked;
const pending = new Map(), attempts = [];
globalThis.performance = {now: () => now};
globalThis.setTimeout = (fn, delay) => { pending.set(++serial, [now + delay, fn]); return serial; };
globalThis.clearTimeout = id => { pending.delete(id); };
globalThis.fetch = async path => {
  switch (path) {
    case "/api/explorer-mode": return Response.json({mode: "multi"});
    case "/api/v1/health": return Response.json({requests_enabled: false});
    case "/api/v1/frontiers": return Response.json({});
    case "/api/v1/explorer/overview": attempts.push(now); return Response.json(payload);
    default: return network("fetch", path);
  }
};
const settle = () => new Promise(resolve => setImmediate(resolve));
async function advance(target) {
  for (;;) {
    const next = [...pending].sort((a, b) => a[1][0] - b[1][0])[0];
    if (!next || next[1][0] > target) break;
    const [id, [at, run]] = next;
    pending.delete(id);
    now = at;
    run();
    await settle();
  }
  now = target;
}
const epoch = Date.UTC(2026, 0, 1);
assert.equal(retryDelay("2", 3, epoch), 2000);
assert.equal(retryDelay(new Date(epoch + 5000).toUTCString(), 0, epoch), 5000);
assert.equal(retryDelay("invalid date", 2, epoch), 6000);
await import("./dashboard.js");
await settle();
const main = document.getElementById("main");
const countdown = () => main.querySelector('[role="timer"]')?.textContent;
assert.match(main.textContent, /locked\.sqlite.*locked/i);
assert.match(main.textContent, /Latest committed certificates/);
assert.equal(countdown(), "Retrying in 2 s.");
await advance(500);
assert.equal(countdown(), "Retrying in 1 s.");
await advance(4500);
assert.deepEqual(attempts, [0, 1500, 4500]);
assert.equal(countdown(), "Retrying in 6 s.");
payload = fixture.overview;
await advance(10500);
assert.deepEqual(attempts, [0, 1500, 4500, 10500]);
assert.equal(document.getElementById("connection").textContent, "Live");
assert.equal(countdown(), undefined);
assert.equal(document.getElementById("status").textContent, "Reconnected");
assert.deepEqual(requests, []);
""", encoding="utf-8")
            result = subprocess.run(["node", str(test)], capture_output=True, text=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)

    @unittest.skipUnless(shutil.which("node"), "Node is unavailable")
    def test_pure_javascript_modules(self):
        modules = ("router", "exact", "svg", "format", "charts", "api")
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name in modules:
                code = (HERE / "explorer" / (name + ".js")).read_text(encoding="utf-8")
                (root / (name + ".mjs")).write_text(code.replace('.js"', '.mjs"'), encoding="utf-8")
            test = root / "test.mjs"
            test.write_text("""
import assert from "node:assert/strict";
import {rational, compare, outward, parseExactJSON, plotNumber} from "./exact.mjs";
import {route, address, change, filterNames, identity} from "./router.mjs";
import {svg} from "./svg.mjs";
import {compatiblePoints} from "./charts.mjs";
import {short, human} from "./format.mjs";
import {card} from "./api.mjs";
const id = "1".repeat(64);
assert(identity(id));
assert(!identity(id.toUpperCase() + "F"));
assert.equal(route("#/certificates/" + id).tail[0], id);
assert.equal(route("", "?db=" + id + "&job=" + id).legacy, true);
for (const path of ["#/jobs/" + id + "/bad", "#/certificates/%3c", "#/laws?db=bad",
   "#/problems/%2e", "#/frontiers?passport=spoof", "#/overview?theme=dark",
   "#/certificates?window_gt=1/0"]) assert.equal(route(path), null);
const samples = { db: id, job: id, bc: "BC-09", bf: "BF-23", op: "EOP-01", gf: "GF-265", ba: "BA-74",
  checker: id, revision: id, radix: "2", incomplete: "1", has_missing: "0", single_missing: "1" };
for (const key of filterNames) {
  const value = samples[key] ?? (key.includes("order") ? "2" : /(?:_ge|_gt|_le|_eq)$/.test(key) ? "1/2" : "fixture");
  assert.equal(route(address("certificates", [], {[key]: value})).params.get(key), value);
}
const combined = route(address("certificates", [], [["gf", "GF-265"], ["gf", "GF-235"]]));
assert.deepEqual(combined.params.getAll("gf"), ["GF-265", "GF-235"]);
assert.equal(route(change(combined, {open: id})).params.get("open"), id);
const paged = route("#/laws?cursor=" + id + ".50&snapshot=" + id + "&open=" + id);
assert.equal(route(change(paged, {width: 3})).params.get("cursor"), id + ".50");
assert.equal(compare(rational("1/3"), rational("333333/1000000")), 1);
assert.equal(outward("-1/3", false), "-0.333334");
assert.equal(outward("-1/3", true), "-0.333333");
assert.equal(outward("2/3", false), "0.666666");
assert.equal(outward("2/3", true), "0.666667");
assert.equal(plotNumber("1" + "0".repeat(400) + "/1" + "0".repeat(400)), 1);
assert.equal(parseExactJSON('{"id":9007199254740994,"label":"9007199254740994"}').id, "9007199254740994");
assert.equal(short(id), "111111111111…");
assert.equal(human("asymptotic_limit"), "asymptotic limit");
globalThis.document = {createElementNS: () => ({setAttribute() {}})};
assert.throws(() => svg("foreignObject"), TypeError);
assert.throws(() => svg("g", {onload: "bad"}), TypeError);
assert.throws(() => svg("g", {href: "bad"}), TypeError);
assert.throws(() => svg("circle", {r: Infinity}), TypeError);
assert.throws(() => svg("g", {class: 'a" b="c'}), TypeError);
assert.equal(compatiblePoints({id: "one", points: [{passport_id: "one"}, {passport_id: "two"}]}).length, 0);
assert.equal(compatiblePoints({id: "one", points: [{passport_id: "one"}]}).length, 1);
globalThis.fetch = async path => new Response(JSON.stringify(path.includes("/explorer/") ?
  {catalogue_id:id, schema:4, job_ids:[], laws:[]} :
  {id, certificate_id:id, replay_verified:false, target_constants:["BC-09"], theorem_ids:["GF-265"],
   open_problem_ids:["EOP-900"], replay:{command:"python verify CERTIFICATE.json"}}));
const record = await card(id);
assert.equal(record.row.id, id);
assert.deepEqual(record.identifiers, ["BC-09", "GF-265", "EOP-900"]);
assert.equal(record.replay.file, "111111111111.json");
""", encoding="utf-8")
            result = subprocess.run(["node", str(test)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
