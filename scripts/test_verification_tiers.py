"""Regression tests for verification planning and adversarial receipt handling."""

from dataclasses import replace
import json
from pathlib import Path
import tempfile
from time import perf_counter
import unittest
from unittest.mock import patch

if __package__:
    from .verification import cache, graph, planner, runner
else:
    from verification import cache, graph, planner, runner


LEAF = "NormalityChecker/Leaf.lean"
MODULE = "NormalityChecker.Leaf"
REPLAY = f"lean:replay:{MODULE}"
SHA = "1" * 40
TREE = "2" * 40


class VerificationTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.store = cache.ReceiptStore(self.root / ".verification-cache")
        for path, source in {
            LEAF: "def leaf := 0\n",
            "NormalityChecker/Left.lean": "public import NormalityChecker.Leaf\n",
            "NormalityChecker/Right.lean": "meta import NormalityChecker.Leaf\n",
            "NormalityChecker/Top.lean": "private import NormalityChecker.Left\nimport NormalityChecker.Right\n",
            "NormalityChecker.lean": "public import NormalityChecker.Top\n",
            "Audit.lean": "import NormalityChecker\n",
            "scripts/readme_theorems.lean": "import NormalityChecker\n",
            "scripts/test_localized_joint.lean": "import NormalityChecker.Leaf\n",
            "scripts/arithmetic_engine/__init__.py": "",
            "scripts/arithmetic_engine/helper.py": "VALUE = 1\n",
            "scripts/arithmetic_engine/cert.py": "from .helper import VALUE\n",
            "scripts/phase01_check.py": "from arithmetic_engine import cert\nif __name__ == '__main__':\n    pass\n",
            "scripts/test_math.py": "from phase01_check import cert\n",
            "scripts/test_unrelated.py": "import unittest\n",
            "papers/01-example/Check.lean": "import NormalityChecker.Leaf\n",
            "papers/01-example/check.sh": "#!/bin/bash\n",
            "papers/01-example/independent_check.py": "import phase01_check\n",
            "docs/registry/example.toml": "result = []\n",
            "lean-toolchain": "leanprover/lean4:v4.36.0\n",
            "lake-manifest.json": '{"packages":[{"name":"mathlib","rev":"test"}]}',
            "lakefile.toml": 'name = "example"\n',
            "scripts/verification/cache.py": "# implementation\n",
        }.items():
            self.write(path, source)
        for target, return_value in (("planner.git_commit", SHA), ("planner.git", TREE + "\n"),
                                     ("runner.git_commit", SHA),
                                     ("cache.Fingerprints.history", {"head": SHA})):
            mock = patch(f"{__name__}.{target}", return_value=return_value)
            mock.start()
            self.addCleanup(mock.stop)
        git = patch.object(runner, "git", side_effect=lambda _root, command, *_: TREE + "\n" if command == "rev-parse" else "")
        git.start()
        self.addCleanup(git.stop)

    def write(self, path, contents):
        destination = self.root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(contents, encoding="utf-8")

    def plan(self, tier, changed=(), *, lean="Lean test version A", python=(3, 11, 1), **options):
        repo = graph.RepositoryGraph(self.root)
        fingerprints = cache.Fingerprints(self.root, lean=lean, python=python)
        plan = planner.create_plan(repo, fingerprints, self.store, tier=tier, changed_files=changed, **options)
        return repo, fingerprints, plan

    def save(self, entry):
        self.store.put(entry.check.id, entry.key, entry.payload, SHA, runner.duration(0.01))

    def test_lean_header_and_transitive_diamond(self):
        self.assertEqual(graph.lean_imports('''/- import Bogus /- import Nested -/ -/
module -- import Ignored
prelude
public /- comment -/ meta import A.B
private import C
import all papers.«01-example».Statements
import
  D
def literal := "import Invisible"
'''), {"A.B", "C", "papers.01-example.Statements", "D"})
        repo, _, _ = self.plan("dev")
        self.assertEqual(repo.lean_imports_of({"NormalityChecker.Top"}), {
            MODULE, "NormalityChecker.Left", "NormalityChecker.Right"})
        self.assertEqual(repo.lean_dependents({MODULE}), {
            MODULE, "NormalityChecker.Left", "NormalityChecker.Right", "NormalityChecker.Top",
            "NormalityChecker", "Audit", "scripts.readme_theorems", "scripts.test_localized_joint", "papers.01-example.Check"})
        self.write("NormalityChecker/Stray.lean", "-- no incoming imports\n")
        repo, _, plan = self.plan("full")
        self.assertEqual(repo.stray, {"NormalityChecker.Stray"})
        self.assertIn("Stray", runner.execute_check(repo, plan.entries[planner.STRAY].check).error)

    def test_manifest_and_transitive_python_dependents(self):
        repo, _, plan = self.plan("dev", ["scripts/arithmetic_engine/helper.py"])
        manifest = repo.manifest()
        digest = manifest.pop("manifest_sha256")
        self.assertEqual(digest, cache.digest_json(manifest))
        self.assertEqual(digest, graph.RepositoryGraph(self.root).manifest()["manifest_sha256"])
        users = manifest["python_scripts"]["scripts/arithmetic_engine/helper.py"]["transitive_reverse_dependents"]
        self.assertIn("scripts/test_math.py", users)
        self.assertIn("scripts/phase01_check.py", users)
        self.assertIn("papers/01-example/independent_check.py", users)
        self.assertEqual(plan.entries["python:unittest"].check.sources, ("scripts/test_math.py",))
        self.assertIn("python:verifier:scripts/phase01_check.py", plan.entries)
        self.assertIn("papers:python:papers/01-example/independent_check.py", plan.entries)

    def test_dev_integration_and_full_plan(self):
        _, _, dev = self.plan("dev", [LEAF])
        self.assertEqual(dev.entries[planner.BUILD].check.command, ("lake", "build", MODULE))
        self.assertIn(f"lean:axioms:{MODULE}", dev.entries)
        self.assertNotIn("lean:replay:NormalityChecker.Right", dev.entries)
        _, _, audit = self.plan("dev", ["Audit.lean"])
        self.assertEqual(audit.effective_tier, "dev")
        self.assertIn(planner.AUDIT, audit.entries)
        _, _, integration = self.plan("integration", [LEAF], base="HEAD")
        self.assertEqual(integration.effective_tier, "integration")
        self.assertIn("NormalityChecker.Top", integration.lean_reverse_closure)
        self.assertIn("lean:replay:NormalityChecker.Right", integration.entries)
        self.assertIn(planner.AUDIT, integration.entries)
        self.assertIn(planner.INDEX, integration.entries)
        self.assertIn("papers:lean:papers/01-example", integration.entries)
        self.assertFalse(integration.entries[REPLAY].cache_read)
        _, _, full = self.plan("full", include_verifiers=True)
        self.assertEqual(full.entries["python:unittest"].check.command[-4:], ("-s", "scripts", "-p", "test_*.py"))
        for check_id in (planner.BUILD, planner.AUDIT, planner.INDEX, "docs:portal", "docs:site", "papers:release",
                         "lean:replay:NormalityChecker", "python:verifier:scripts/phase01_check.py"):
            self.assertIn(check_id, full.entries)
        self.assertEqual(full.entries["papers:lean:papers/01-example"].check.command,
                         ("bash", "papers/01-example/check.sh"))
        self.assertEqual(full.eliminated_duplicates, sum(len(entry.check.requires) for entry in full.entries.values()))
        self.assertLess(list(full.entries).index(planner.BUILD), list(full.entries).index(REPLAY))

    def test_explicit_dry_run_reporting_and_warm_full(self):
        _, _, dev = self.plan("dev", [LEAF])
        for entry in dev.entries.values():
            self.save(entry)
        _, _, warm = self.plan("dev", [LEAF])
        report = warm.report(dry_run=True)
        self.assertEqual(report["would_execute"], [])
        self.assertEqual(report["executed"], [])
        self.assertEqual(report["baseline"]["commit_sha"], SHA)
        self.assertTrue(all(item["reason"] for item in report["skipped"]))
        self.assertEqual(len(report["reused_receipts"]), len(dev.entries))
        self.assertTrue(all(item["key_prefix"] and item["timestamp_utc"] for item in report["reused_receipts"]))
        self.assertGreater(report["eliminated_duplicates"], 0)
        _, _, cold = self.plan("dev", [LEAF], no_cache=True)
        self.assertTrue(all(not entry.receipt for entry in cold.entries.values()))
        _, _, full = self.plan("full")
        for entry in full.entries.values():
            self.save(entry)
        _, _, full_again = self.plan("full")
        self.assertTrue(all(not entry.cache_read and not entry.receipt for entry in full_again.entries.values()))

    def test_integration_fallbacks(self):
        for path, reason in [("lean-toolchain", "Global"), ("misc/unknown.toml", "Unmapped"),
                             ("Proof.lean", "Unmapped"), ("scripts/verification/cache.py", "Global")]:
            with self.subTest(path=path):
                _, _, plan = self.plan("integration", [path], base="HEAD")
                self.assertTrue(plan.report(dry_run=True)["fallback_triggered"])
                self.assertEqual(plan.effective_tier, "full")
                self.assertIn(reason, " ".join(plan.fallback_reasons))
        _, fingerprints, missing = self.plan("integration", [LEAF])
        self.assertIn("No trusted", missing.fallback_reasons[0])
        self.store.put_baseline(SHA, TREE, fingerprints, {REPLAY: "3" * 64})
        _, _, valid = self.plan("integration", [LEAF])
        self.assertEqual(valid.baseline["source"], "trusted")
        self.assertEqual(valid.effective_tier, "integration")
        _, _, version = self.plan("integration", [LEAF], lean="Lean test version B")
        self.assertIn("toolchain fingerprint", " ".join(version.fallback_reasons))
        self.write("scripts/verification/cache.py", "# verifier changed\n")
        _, _, implementation = self.plan("integration", [LEAF])
        self.assertIn("verifier fingerprint", " ".join(implementation.fallback_reasons))
        with patch.object(planner, "git_commit", return_value=None):
            _, _, invalid = self.plan("integration", [LEAF], base="missing-ref")
        self.assertIn("cannot be resolved", invalid.fallback_reasons[0])

    def test_receipts_invalidate_for_direct_and_transitive_changes(self):
        _, _, original = self.plan("dev", ["NormalityChecker/Top.lean"])
        check_id = "lean:replay:NormalityChecker.Top"
        self.save(original.entries[check_id])
        self.assertIsNotNone(self.plan("dev", ["NormalityChecker/Top.lean"])[2].entries[check_id].receipt)
        for path in ("NormalityChecker/Top.lean", LEAF, "lean-toolchain", "lake-manifest.json", "lakefile.toml",
                     "Audit.lean", "scripts/readme_theorems.lean", "scripts/verification/cache.py"):
            with self.subTest(path=path):
                original_bytes = (self.root / path).read_bytes()
                self.write(path, (self.root / path).read_text(encoding="utf-8") + "\n")
                new = self.plan("dev", ["NormalityChecker/Top.lean"])[2].entries[check_id]
                self.assertNotEqual(new.key, original.entries[check_id].key)
                self.assertIsNone(new.receipt)
                (self.root / path).write_bytes(original_bytes)
        for versions in ({"lean": "Lean test version B"}, {"python": (3, 12, 0)}, {"lean": "lean-unavailable"}):
            self.assertIsNone(self.plan("dev", ["NormalityChecker/Top.lean"], **versions)[2].entries[check_id].receipt)
        self.write("NormalityChecker/Left.lean", "import NormalityChecker.NewDependency\n")
        self.write("NormalityChecker/NewDependency.lean", "import NormalityChecker.Leaf\n")
        new = self.plan("dev", ["NormalityChecker/Top.lean"])[2].entries[check_id]
        self.assertIn("NormalityChecker/NewDependency.lean", dict(new.payload["transitive_dependencies"]))
        self.assertIsNone(new.receipt)

    def test_python_certificate_and_data_invalidation(self):
        changed = ["scripts/arithmetic_engine/helper.py"]
        check_id = "python:verifier:scripts/phase01_check.py"
        _, _, original = self.plan("dev", changed)
        self.save(original.entries[check_id])
        for path, contents in [("scripts/arithmetic_engine/helper.py", "VALUE = 2\n"),
                               ("scripts/arithmetic_engine/cert.py", "from .helper import VALUE\n# edit\n"),
                               ("docs/registry/example.toml", "result = [1]\n")]:
            with self.subTest(path=path):
                old = (self.root / path).read_bytes()
                self.write(path, contents)
                self.assertIsNone(self.plan("dev", changed)[2].entries[check_id].receipt)
                (self.root / path).write_bytes(old)

    def test_artifacts_and_adversarial_receipts_never_skip_execution(self):
        self.write(".lake/build/lib/lean/NormalityChecker/Leaf.olean", "a stale compiler artifact")
        _, _, original = self.plan("dev", [LEAF])
        self.assertIsNone(original.entries[REPLAY].receipt)
        entry = original.entries[REPLAY]
        self.save(entry)
        path = self.store.receipt_path(REPLAY, entry.key)
        receipt = json.loads(path.read_text(encoding="utf-8"))
        for changes in ({"status": "fail"}, {"cache_key": "0" * 64}, {"payload_sha256": "0" * 64},
                        {"payload": {**entry.payload, "direct_sources": []}}, {"schema_version": True}):
            with self.subTest(changes=changes.keys()):
                modified = {**receipt, **changes}
                modified.pop("receipt_sha256")
                modified["receipt_sha256"] = cache.digest_json(modified)
                cache.write_json(path, modified)
                plan = self.plan("dev", [LEAF])[2]
                self.assertIn(REPLAY, {item["check_id"] for item in plan.report(dry_run=True)["would_execute"]})
        path.write_text(json.dumps({**receipt, "timestamp_utc": "forged"}), encoding="utf-8")
        self.assertIsNone(self.plan("dev", [LEAF])[2].entries[REPLAY].receipt)
        path.write_text("{half-written", encoding="utf-8")
        self.assertIsNone(self.plan("dev", [LEAF])[2].entries[REPLAY].receipt)

    def test_axiom_validator_fails_closed(self):
        full = ("Auditing 1 public declarations.\nAuditing 0 private or internal ArithmeticOptimization declarations.\n"
                "Audit.lean:10:0: info: theorem_name: [propext,\n Classical.choice,\n Quot.sound]\n")
        runner.validate_axiom_output(full, mode="axioms-full")
        runner.validate_axiom_output("Verification audited 10 declarations.", mode="axioms-targeted")
        for axiom in ("sorryAx", "Lean.ofReduceBool", "trustCompiler", "Unapproved.axiom"):
            with self.subTest(axiom=axiom), self.assertRaises(ValueError):
                runner.validate_axiom_output(full.replace("Quot.sound", axiom), mode="axioms-full")
        for incomplete in ("", full.splitlines()[0], full.replace("theorem_name:", "unrecognized output")):
            with self.assertRaises(ValueError):
                runner.validate_axiom_output(incomplete, mode="axioms-full")

    def test_execution_orders_prerequisites_and_only_full_publishes_baseline(self):
        repo, fingerprints, plan = self.plan("full")
        completed = set()

        def success(_, check):
            self.assertLessEqual(set(check.requires), completed)
            completed.add(check.id)
            return runner.Result(perf_counter(), perf_counter())

        with patch.object(runner, "execute_check", side_effect=success):
            report = runner.execute_plan(repo, fingerprints, self.store, replace(plan, tier="integration"), 2)
            self.assertEqual(report["status"], "pass")
            self.assertIsNone(self.store.baseline())
            completed.clear()
            report = runner.execute_plan(repo, fingerprints, self.store, plan, 2)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(self.store.baseline()["check_count"], len(plan.entries))
        self.assertEqual(len(report["timing"]["checks"]), len(plan.entries))
        self.assertIn("milliseconds", report["timing"]["execution"])


if __name__ == "__main__":
    unittest.main()
