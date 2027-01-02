"""Regression tests for verification planning and adversarial receipt handling."""

from concurrent.futures import Future
from dataclasses import replace
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from time import perf_counter
import unittest
from unittest.mock import patch

if __package__:
    from . import verify_tiers
    from .verification import cache, graph, planner, runner
else:
    import verify_tiers
    from verification import cache, graph, planner, runner


LEAF = "NormalityChecker/Leaf.lean"
MODULE = "NormalityChecker.Leaf"
REPLAY = f"lean:replay:{MODULE}"
SHA = "1" * 40
TREE = "2" * 40
ROOT = Path(__file__).resolve().parent.parent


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
        dev_report = dev.report(dry_run=True)
        self.assertIn("Reverse-closure dependents are not built, replayed, or audited", dev_report["dev_scope_note"])
        self.assertIn(dev_report["dev_scope_note"], verify_tiers.markdown(dev_report))
        self.assertFalse(dev_report["baseline"]["trusted"])
        self.assertIn("Advisory", verify_tiers.markdown(dev_report))
        self.assertNotIn("lean:replay:NormalityChecker.Right", dev.entries)
        _, _, audit = self.plan("dev", ["Audit.lean"])
        self.assertEqual(audit.effective_tier, "dev")
        self.assertIn(planner.AUDIT, audit.entries)
        _, _, integration = self.plan("integration", [LEAF], base="HEAD")
        self.assertEqual(integration.effective_tier, "integration")
        integration_report = integration.report(dry_run=True)
        self.assertFalse(integration_report["baseline"]["trusted"])
        self.assertIn("since `HEAD`", verify_tiers.markdown(integration_report))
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
        self.assertTrue(valid.baseline["trusted"])
        self.assertNotIn("Advisory", verify_tiers.markdown(valid.report(dry_run=True)))
        self.assertEqual(valid.effective_tier, "integration")
        _, _, version = self.plan("integration", [LEAF], lean="Lean test version B")
        self.assertIn("toolchain fingerprint", " ".join(version.fallback_reasons))
        self.assertFalse(version.baseline["trusted"])
        self.write("scripts/verification/cache.py", "# verifier changed\n")
        _, _, implementation = self.plan("integration", [LEAF])
        self.assertIn("verifier fingerprint", " ".join(implementation.fallback_reasons))
        with patch.object(planner, "git_commit", return_value=None):
            _, _, invalid = self.plan("integration", [LEAF], base="missing-ref")
        self.assertIn("cannot be resolved", invalid.fallback_reasons[0])

    def test_integration_baseline_age_limit(self):
        _, fingerprints, _ = self.plan("full")
        stale = (datetime.now(timezone.utc) - timedelta(days=8)).isoformat()
        with patch.object(cache, "now", return_value=stale):
            self.store.put_baseline(SHA, TREE, fingerprints, {REPLAY: "3" * 64})
        self.assertEqual(self.plan("integration", [LEAF])[2].effective_tier, "integration")
        self.assertEqual(self.plan("integration", [LEAF], max_baseline_age_days=9)[2].effective_tier, "integration")
        _, _, expired = self.plan("integration", [LEAF], max_baseline_age_days=7)
        self.assertEqual(expired.effective_tier, "full")
        self.assertFalse(expired.baseline["trusted"])
        self.assertIn("(rejected receipt)", verify_tiers.markdown(expired.report(dry_run=True)))
        self.assertIn("older than 7 day(s)", " ".join(expired.fallback_reasons))
        _, _, explicit = self.plan("integration", [LEAF], base="HEAD", max_baseline_age_days=7)
        self.assertEqual(explicit.effective_tier, "full")

    def test_workflows_and_deleted_library_module_force_fallback(self):
        (self.root / LEAF).unlink()
        for path in (".github/workflows/pages.yml", ".github/workflows/manuscripts.yml", LEAF):
            with self.subTest(path=path):
                if path.startswith(".github/"):
                    self.write(path, "name: test\n")
                _, _, plan = self.plan("dev", [path])
                self.assertEqual(plan.effective_tier, "full")
                reason = "Global verification input changed" if path != LEAF else "Unmapped changed input"
                self.assertTrue(any(reason in item for item in plan.fallback_reasons))

    def test_contributing_selects_and_invalidates_portal(self):
        path = "CONTRIBUTING.md"
        self.write(path, "# Contributing\n")
        check_id = "docs:portal"
        _, _, old = self.plan("dev", [path])
        self.assertIn(path, dict(old.entries[check_id].payload["transitive_dependencies"]))
        self.save(old.entries[check_id])
        self.assertIsNotNone(self.plan("dev", [path])[2].entries[check_id].receipt)
        self.write(path, "# Contributing changes\n")
        new = self.plan("dev", [path])[2].entries[check_id]
        self.assertNotEqual(new.key, old.entries[check_id].key)
        self.assertIsNone(new.receipt)

    def test_optional_external_dependency_skip_and_version_invalidation(self):
        path = "scripts/phase18_review_algebra.py"
        check_id = f"python:verifier:{path}"
        self.write(path, "import numpy\n")
        with patch.object(cache.util, "find_spec", return_value=None):
            for required in (False, True):
                with self.subTest(required=required):
                    repo, fingerprints, plan = self.plan("full", include_verifiers=True, require_external=required)
                    self.assertNotIn(check_id, plan.entries)
                    skip = next(item for item in plan.report(dry_run=True)["skipped"] if item["check_id"] == check_id)
                    self.assertEqual(skip["status"], "skipped")
                    self.assertEqual(skip["reason"], "missing optional external dependency: numpy")
                    with patch.object(runner, "execute_check", return_value=runner.Result(0, 1)) as execute:
                        report = runner.execute_plan(repo, fingerprints, self.store, plan, 2)
                    self.assertEqual(report["status"], "fail" if required else "pass")
                    self.assertEqual(report["baselines_written"], not required)
                    self.assertNotIn(check_id, {call.args[1].id for call in execute.call_args_list})
                    self.assertFalse(list(self.store.receipt_path(check_id, "unused").parent.glob("*.json")))
        with patch.object(cache.util, "find_spec", return_value=object()), patch.object(cache.metadata, "version") as version:
            version.return_value = "1.26.4"
            _, fingerprints, present = self.plan("dev", [path], include_verifiers=True)
            entry = present.entries[check_id]
            self.assertEqual(entry.payload["check_spec"]["external_versions"], {"numpy": "1.26.4"})
            self.save(entry)
            self.assertIsNotNone(self.plan("dev", [path])[2].entries[check_id].receipt)
            version.return_value = "2.4.1"
            new = self.plan("dev", [path])[2].entries[check_id]
            self.assertNotEqual(new.key, entry.key)
            self.assertIsNone(new.receipt)
            self.assertFalse(fingerprints.unchanged())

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
        with self.assertRaisesRegex(ValueError, "incomplete Phase"):
            runner.validate_axiom_output(full, mode="axioms-full")
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase73Test{i}.\n" for i in range(138))
        full += "Checked 1 declarations in NormalityChecker.Phase100Test0.\n"
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase101Test{i}.\n" for i in range(6))
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase102Test{i}.\n" for i in range(5))
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase103Test{i}.\n" for i in range(15))
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase104Test{i}.\n" for i in range(32))
        full += "".join(f"Checked 1 declarations in NormalityChecker.Phase105Test{i}.\n" for i in range(5))
        full += "Phases 73–105: 202 declarations including generated names.\n"
        for invalid in (full.replace("Phase103Test14", "Phase103Test13"),
                        full.replace("Phase102Test4", "Phase102Test3"),
                        full.replace("Test15.", "Test14."), full.replace("105: 202", "105: 203"),
                        full.replace("Phase105Test4", "Phase105Test3"),
                        full.replace("Phase104Test31", "Phase104Test30"),
                        full.replace("Phase101Test5", "Phase101Test4"),
                        full.replace("Checked 1 declarations in NormalityChecker.Phase101Test0.\n", "")):
            with self.assertRaisesRegex(ValueError, "incomplete Phase"):
                runner.validate_axiom_output(invalid, mode="axioms-full")
        runner.validate_axiom_output(full, mode="axioms-full")
        runner.validate_axiom_output("Verification audited 10 of 10 declarations.", mode="axioms-targeted")
        runner.validate_axiom_output("'example' depends on axioms: [propext]\n" + full, mode="axioms-full")
        for axiom in ("sorryAx", "Lean.ofReduceBool", "trustCompiler", "Unapproved.axiom"):
            with self.subTest(axiom=axiom), self.assertRaises(ValueError):
                runner.validate_axiom_output(full.replace("Quot.sound", axiom), mode="axioms-full")
        for incomplete in ("", full.splitlines()[0], full.replace("theorem_name:", "unrecognized output"),
                           "'example' depends on axioms: [custom[bad]]\n" + full,
                           "'example' depends on axioms: [propext] depends on something\n" + full):
            with self.assertRaises(ValueError):
                runner.validate_axiom_output(incomplete, mode="axioms-full")

    def test_execute_check_rejects_empty_or_incomplete_targeted_probe(self):
        repo, _, dev = self.plan("dev", [LEAF])
        check = dev.entries[f"lean:axioms:{MODULE}"].check
        for output in ("Verification audited 0 declarations.", "Verification audited 0 of 5 declarations.",
                       "Verification audited 0 of 0 declarations.", "Verification audited 4 of 5 declarations."):
            with self.subTest(output=output), patch.object(runner, "_run_command") as run:
                run.return_value = subprocess.CompletedProcess(check.command, 0, output, "")
                self.assertIn("complete, nonempty sweep", runner.execute_check(repo, check).error)

    def test_per_check_timeouts_are_failures_with_partial_output(self):
        repo, _, full = self.plan("full")
        single_python = next(k for k, entry in full.entries.items() if entry.check.kind == "python")
        for check_id, seconds in ((planner.AUDIT, 3600), ("python:unittest", 1800), (single_python, 900)):
            with (self.subTest(check=check_id), patch.object(runner, "_USE_PROCESS_GROUPS", False),
                  patch.object(runner.subprocess, "run") as run):
                check = full.entries[check_id].check
                run.side_effect = subprocess.TimeoutExpired(check.command, seconds, output=b"before timeout\n")
                result = runner.execute_check(repo, check)
                self.assertEqual(run.call_args.kwargs["timeout"], seconds)
                self.assertEqual(result.error, f"command timed out after {seconds}s")
                self.assertEqual(result.output, "before timeout\n")
        check = full.entries[planner.AUDIT].check
        with (patch.object(runner, "_USE_PROCESS_GROUPS", True), patch.object(runner.subprocess, "Popen") as popen,
              patch.object(runner.os, "killpg", create=True) as kill,
              patch.object(runner.signal, "SIGKILL", 9, create=True)):
            process = popen.return_value.__enter__.return_value
            process.pid = 6789
            process.communicate.side_effect = subprocess.TimeoutExpired(check.command, check.timeout)
            result = runner.execute_check(repo, check)
            self.assertTrue(popen.call_args.kwargs["start_new_session"])
            process.communicate.assert_called_once_with(check.stdin, timeout=check.timeout)
            kill.assert_called_once_with(process.pid, 9)
            self.assertEqual(result.error, "command timed out after 3600s")

    def test_failed_prerequisite_blocks_dependents(self):
        repo, fingerprints, plan = self.plan("full")

        def fail_build(_, check):
            return runner.Result(0, 1, "test failure" if check.id == planner.BUILD else None)

        with patch.object(runner, "execute_check", side_effect=fail_build) as execute:
            report = runner.execute_plan(repo, fingerprints, self.store, plan, 3)
        self.assertEqual(report["status"], "fail")
        self.assertIn({"check_id": REPLAY, "reason": "failed prerequisite: lean:build"}, report["skipped"])
        self.assertNotIn(REPLAY, {call.args[1].id for call in execute.call_args_list})
        self.assertIsNone(self.store.baseline())

    def test_unstable_inputs_suppress_receipts_and_baseline(self):
        repo, fingerprints, plan = self.plan("full")
        with (patch.object(runner, "execute_check", return_value=runner.Result(0, 1)),
              patch.object(fingerprints, "unchanged", return_value=False),
              patch.object(self.store, "put") as put):
            report = runner.execute_plan(repo, fingerprints, self.store, plan, 2)
        self.assertEqual(report["status"], "fail")
        put.assert_not_called()
        self.assertIsNone(self.store.baseline())

    def test_dirty_worktree_with_stable_inputs_writes_receipts_without_baseline(self):
        repo, fingerprints, plan = self.plan("full")
        with (patch.object(runner, "execute_check", return_value=runner.Result(0, 1)),
              patch.object(runner, "git", return_value=" M tracked.txt\0")):
            report = runner.execute_plan(repo, fingerprints, self.store, plan, 2)
        self.assertEqual(report["status"], "pass")
        self.assertIn("clean Git worktree", report["baseline_note"])
        self.assertIsNone(self.store.baseline())
        entry = plan.entries[REPLAY]
        self.assertIsNotNone(self.store.get(REPLAY, entry.key, entry.payload))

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

    def test_audit_and_root_replay_run_exclusively(self):
        repo, fingerprints, plan = self.plan("full")
        exclusive = {planner.AUDIT, "lean:replay:NormalityChecker", "python:unittest"}
        self.assertEqual({key for key, entry in plan.entries.items() if entry.check.exclusive}, exclusive)
        active = set()

        class Scheduler:
            def __init__(self, max_workers):
                self.max_workers = max_workers

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                pass

            def submit(self, execute, repo, check):
                self_test.assertLess(len(active), self.max_workers)
                self_test.assertFalse(active & exclusive)
                if check.exclusive:
                    self_test.assertFalse(active)
                active.add(check.id)
                return Future()

        def complete(running, *, return_when):
            future = next(iter(running))
            active.remove(running[future])
            future.set_result(runner.Result(0, 1))
            return [future], None

        self_test = self
        with patch.object(runner, "ThreadPoolExecutor", Scheduler), patch.object(runner, "wait", side_effect=complete):
            report = runner.execute_plan(repo, fingerprints, self.store, plan, 4)
        self.assertEqual(report["status"], "pass")
        self.assertFalse(active)


class VerificationRepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = graph.RepositoryGraph(ROOT)
        cls.fingerprints = cache.Fingerprints(ROOT, lean="Lean test version")
        workspace = tempfile.TemporaryDirectory()
        cls.addClassCleanup(workspace.cleanup)
        cls.store = cache.ReceiptStore(Path(workspace.name))

    def plan(self, tier, changed=()):
        return planner.create_plan(self.graph, self.fingerprints, self.store, tier=tier, changed_files=changed)

    def test_historical_workers_receive_their_replay_inputs(self):
        checks = {c.target: c for c in planner._fixed_checks(self.graph)
                  if c.id.startswith("python:verifier:")}
        self.assertEqual(set(checks), self.graph.phase_verifiers - graph.CORE_VERIFIERS)
        self.assertEqual(len(planner.REPLAY_DRIVERS), 17)
        for path, driver in planner.REPLAY_DRIVERS.items():
            with self.subTest(path=path):
                check = checks[path]
                self.assertEqual(check.command, ("python", "-I", "-B", driver, path))
                self.assertEqual(check.sources, (path, driver))
                self.assertIn(driver, self.graph.python)
                self.assertTrue(check.git_sensitive)
        compare = "scripts/phase61_lean_compositions/check_replay.py"
        self.assertEqual(checks[compare].command[3:5], ("definitions", "."))
        self.assertIn(checks[compare].command[-1], checks[compare].inputs)
        for script in ("check_axioms.py", "closure_makefile.py"):
            path = "scripts/phase64_lean_compositions/abc_composition/" + script
            self.assertIn("scripts/verification/phase64_abc.json", checks[path].inputs)
            self.assertEqual(checks[path].command[-1], path)
        direct = "scripts/phase38_classical_scan_sonnet.py"
        self.assertEqual(checks[direct].command, ("python", "-B", direct))

    def test_full_plan_preserves_legacy_gate_commands(self):
        plan = self.plan("full")
        expected = {
            "python:unittest": ("python", "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"),
            "lean:build": ("lake", "build"),
            "lean:audit": ("lake", "env", "lean", "Audit.lean"),
            "lean:localized-joint": ("lake", "env", "lean", "scripts/test_localized_joint.lean"),
            "lean:theorem-index": ("lake", "env", "lean", "scripts/readme_theorems.lean"),
            "docs:portal": ("python", "-B", "scripts/portal.py", "check", "--strict"),
            "docs:citation": ("python", "-B", "scripts/check_citation.py"),
            "docs:bib": ("python", "-B", "scripts/site.py", "bib", "--check"),
            "docs:site": ("python", "-B", "scripts/site.py", "build", "--strict", "--out", planner.TEMP_OUTPUT),
        }
        for folder, entry in (
                ("01-stoneham-polynomials-v2", "check.lean"), ("01-stoneham-polynomials", "check.lean"),
                ("02-localized-normality-v2", "check.sh"), ("02-localized-normality", "check.sh"),
                ("03-signed-resonance-v1.2", "check.lean"), ("03-signed-resonance", "check.lean"),
                ("04-arithmetic-certificates-v2", "Check.lean"), ("04-arithmetic-certificates", "Check.lean")):
            prefix = ("bash",) if entry == "check.sh" else ("lake", "env", "lean")
            expected[f"papers:lean:papers/{folder}"] = (*prefix, f"papers/{folder}/{entry}")
        for check_id, command in expected.items():
            with self.subTest(check_id=check_id):
                self.assertEqual(plan.entries[check_id].check.command, command)
        self.assertEqual(dict(plan.entries["lean:theorem-index"].check.env), {"NORMALITY_UPDATE_THEOREM_INDEX": "0"})
        modules = {"NormalityChecker"} | {
            ".".join(source.relative_to(ROOT).with_suffix("").parts)
            for source in (ROOT / "NormalityChecker").rglob("*.lean")}
        self.assertEqual({entry.check.target for entry in plan.entries.values() if entry.check.kind == "replay"}, modules)
        for module in modules:
            check = plan.entries[f"lean:replay:{module}"].check
            self.assertEqual(check.command, ("lake", "env", "lean", "--stdin"))
            self.assertEqual(check.stdin, f"import LeanChecker\n#eval replayFromImports `{module}\n")
        self.assertTrue(all(not entry.cache_read for entry in plan.entries.values()))
        report = plan.report(dry_run=True)
        excluded = len(self.graph.phase_verifiers - graph.CORE_VERIFIERS)
        self.assertEqual(report["optional_verifiers_excluded"], excluded)
        self.assertIn(f"{excluded} optional phase verifiers excluded", verify_tiers.markdown(report))

    def test_data_and_manuscript_edits_select_all_tests(self):
        correction_tests = {f"scripts/test_phase{phase}_corrections.py" for phase in (21, 22, 23, 24, 26, 27, 28, 29)}
        for path in ("docs/registry/GF.toml", "docs/benchmarks/classical-constants.toml",
                     "papers/11-generating-functions-digits/paper.tex", "notes/phase28/publication-ledger.md"):
            with self.subTest(path=path):
                plan = self.plan("dev", [path])
                self.assertEqual(plan.effective_tier, "dev")
                selected = set(plan.entries["python:unittest"].check.sources)
                self.assertEqual(selected, self.graph.tests)
                self.assertLessEqual(correction_tests, selected)

    def test_dynamic_import_and_module_source_edges_in_real_graph(self):
        imported = "scripts/phase16_adaptive_log.py"
        consumer = "scripts/phase17_classical_approximants.py"
        self.assertIn(imported, self.graph.python[consumer])
        self.assertLessEqual({"scripts/phase43_intrinsic_transfer_sol.py", "scripts/phase43_wildcard_sonnet.py"},
                             self.graph.python["scripts/test_arithmetic_integration.py"])
        plan = self.plan("dev", [imported])
        self.assertIn(imported, dict(plan.entries[f"python:verifier:{consumer}"].payload["transitive_dependencies"]))

    def test_text_collapses_skipped_replays_but_json_keeps_each_check(self):
        report = self.plan("dev").report(dry_run=True)
        replays = [item["check_id"] for item in report["skipped"] if item["check_id"].startswith("lean:replay:")]
        self.assertEqual(len(replays), len(self.graph.library) + 1)
        rendered = verify_tiers.markdown(report)
        self.assertIn(f"`lean:replay:*` ({len(replays)} checks)", rendered)
        self.assertNotIn(f"`{replays[0]}`", rendered)


class VerificationCLITests(unittest.TestCase):
    def test_default_jobs_budget_and_overrides(self):
        for cpus, gib, expected in ((4, 16, 2), (16, 30, 4), (1, 30, 1), (8, 5, 1)):
            with (self.subTest(cpus=cpus, gib=gib), patch.object(os, "cpu_count", return_value=cpus),
                  patch.object(Path, "read_text", return_value=f"MemAvailable: {gib * 2**20} kB\n")):
                self.assertEqual(verify_tiers._default_jobs(), expected)
        with (patch.object(os, "cpu_count", return_value=4), patch.object(Path, "read_text", side_effect=OSError),
              patch.object(os, "sysconf", side_effect=[4096, 16 * 2**18], create=True)):
            self.assertEqual(verify_tiers._default_jobs(), 2)
        with (patch.object(Path, "read_text", side_effect=OSError),
              patch.object(os, "sysconf", side_effect=AttributeError, create=True)):
            self.assertEqual(verify_tiers._default_jobs(), 1)
        with patch.dict(os.environ, {"VERIFY_JOBS": "8"}):
            cli = verify_tiers.parser()
            self.assertEqual(cli.parse_args(["run", "--tier", "full"]).jobs, 8)
            self.assertEqual(cli.parse_args(["run", "--tier", "full", "--jobs", "3"]).jobs, 3)

    def test_verify_sh_defaults_and_argument_forwarding(self):
        if os.name == "nt":
            git = shutil.which("git")
            bash = Path(git).parent.parent / "bin/bash.exe" if git else None
            if not bash or not bash.is_file():
                self.skipTest("Git Bash is unavailable")
        else:
            bash = shutil.which("bash")
            if not bash:
                self.skipTest("Bash is unavailable")
        env = {key: value for key, value in os.environ.items()
               if key not in {"GITHUB_ACTIONS", "VERIFY_JOBS", "VERIFY_TIMING_OUT"}}
        invocation = [str(bash), "-c", 'export PATH="$PWD/mock-bin:$PATH"; exec "$BASH" scripts/verify.sh "$@"',
                      "verify-smoke"]
        with tempfile.TemporaryDirectory() as directory:
            # Avoid changing the real checkout and exercise the wrapper's own cd.
            fixture = Path(directory) / "scripts"
            fixture.mkdir()
            shutil.copy(ROOT / "scripts/verify.sh", fixture)
            stub = Path(directory) / "mock-bin" / "python3"
            stub.parent.mkdir()
            stub.write_text('#!/usr/bin/env bash\nprintf "%s\\n" "${VERIFY_JOBS-unset}" "$@"\n',
                            encoding="ascii", newline="\n")
            stub.chmod(0o755)
            default = subprocess.check_output(invocation, cwd=directory, env=env, text=True).splitlines()
            flags = ["--tier", "integration", "--base", "HEAD", "--jobs", "3", "--json"]
            forwarded = subprocess.check_output([*invocation, *flags], cwd=directory, text=True,
                                                env={**env, "VERIFY_JOBS": "8",
                                                     "VERIFY_TIMING_OUT": "timing report.json"}).splitlines()
        self.assertEqual(default, ["unset", "-B", "scripts/verify_tiers.py", "run", "--tier", "full", "--no-cache"])
        self.assertEqual(forwarded, ["8", "-B", "scripts/verify_tiers.py", "run",
                                     "--timing-out", "timing report.json", *flags])


if __name__ == "__main__":
    unittest.main()
