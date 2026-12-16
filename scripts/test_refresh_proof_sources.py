"""Regressions for the proof-index source lock refresh, on disposable Git repositories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refresh_proof_sources as rf  # noqa: E402

OLD = "0123456789abcdef0123456789abcdef01234567"
ALLOW = ["a" * 64, "b" * 64]
ENV = dict(os.environ, GIT_AUTHOR_NAME="test", GIT_AUTHOR_EMAIL="test@example.invalid",
           GIT_COMMITTER_NAME="test", GIT_COMMITTER_EMAIL="test@example.invalid",
           GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)


def toml_rows(kind, n, prefix):
    return "".join('[[%s]]\nid = "%s-%d"\ntitle = "t"\n\n' % (kind, prefix, i) for i in range(n))


class Repo:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(parents=True)
        self.git("init", "-q", "-b", "main")

    def git(self, *args):
        out = subprocess.run(["git", "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false",
                              "-C", str(self.root), *args], capture_output=True, env=ENV, check=True)
        return out.stdout.decode().strip()

    def write(self, path, text):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")


def seed(repo):
    """A miniature project whose lock is consistent with a fictitious old pin."""
    repo.write("docs/benchmarks/classical-constants.toml", toml_rows("constant", 50, "BC"))
    repo.write("docs/benchmarks/arithmetic-families.toml", toml_rows("family", 27, "AF"))
    repo.write("docs/benchmarks/occurrence-benchmarks.toml", toml_rows("occurrence", 28, "OB"))
    repo.write("docs/benchmarks/open-problems.toml", toml_rows("problem", 15, "OPR"))
    repo.write("docs/registry/GF.toml", toml_rows("result", 3, "GF"))
    repo.write("docs/registry/papers.toml", "[[paper]]\nid = \"P-1\"\n")
    repo.write("docs/atlas/barriers.toml", toml_rows("barrier", 2, "BA"))
    repo.write("X.lean", "-- fixture\\n")
    repo.write("docs/data/declarations.json", json.dumps([{"name": "A.b", "file": "X.lean"}]))
    repo.write("notes/a.md", "# A\n\n## one\n")
    repo.write("notes/sub/b.md", "# B\n")
    files = ["docs/benchmarks/classical-constants.toml", "docs/benchmarks/arithmetic-families.toml",
             "docs/benchmarks/occurrence-benchmarks.toml", "docs/benchmarks/open-problems.toml",
             "docs/registry/GF.toml", "docs/atlas/barriers.toml", "docs/data/declarations.json"]
    rules = {"format": "proof-rules-v1", "pin": OLD, "rules": [
        {"id": "rule:x", "private": False, "statement": "s\u2264t", "requires": {}}]}
    rules_raw = rf.rules_bytes(rules)
    lock = {"counts": {k: 0 for k in rf.COUNT_KEYS},
            "files": {f: rf.lf_sha((repo.root / f).read_bytes()) for f in files},
            "notes_hash": "0" * 64, "pin": OLD, "private_extensions": ALLOW[1:],
            "private_manifest": ALLOW[0], "public_manifest": rf.lf_sha(rules_raw)}
    repo.write(rf.LOCK, rf.lock_bytes(lock))
    repo.write(rf.RULES, rules_raw)
    repo.write(rf.ENGINE, 'import x\n\nPIN = "%s"\nAPP = 1\n' % OLD)
    repo.write(rf.README, "The index is built from a source digest manifest at %s. It reads.\n" % OLD)
    repo.write(rf.TEST, '        for kind, count in (("result",1),("barrier",1),("declaration",1),\n'
               '                            ("constant",50),("family",27),("problem",15),("occurrence",28)):\n'
               '            pass\n')
    return repo.commit("seed")


class RefreshTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Repo(Path(self.temp.name) / "repo")
        self.base = seed(self.repo)
        self.repo.write("docs/registry/GF.toml", toml_rows("result", 5, "GF"))
        self.repo.write("notes/new.md", "# New\n")
        self.snap = self.repo.commit("snapshot S")
        self.assertEqual(rf.main(["apply", str(self.repo.root), self.snap, "--write"]), 0)
        self.lock = self.repo.commit("lock for S")

    def tearDown(self):
        self.temp.cleanup()

    def rejects(self, pattern, **kw):
        with self.assertRaisesRegex(rf.Reject, pattern):
            rf.check(self.repo.root, **kw)

    def test_refreshed_lock_verifies(self):
        out = rf.check(self.repo.root, self.snap, self.base, True)
        self.assertEqual(out["pin"], self.snap)
        self.assertEqual(out["counts"]["result"], 5)
        self.assertEqual(out["counts"]["note"], 3)
        self.assertEqual(out["counts"]["declaration"], 1)
        self.assertEqual(sorted(out["changed_since_snapshot"]), sorted(rf.LOCK_FILES))
        lock = json.loads((self.repo.root / rf.LOCK).read_text())
        self.assertEqual([lock["private_manifest"], *lock["private_extensions"]], ALLOW)
        rules = json.loads((self.repo.root / rf.RULES).read_text("utf-8"))
        self.assertEqual(rules["pin"], self.snap)
        self.assertIn("s\u2264t", (self.repo.root / rf.RULES).read_text("utf-8"))
        self.assertIn('("result",5)', (self.repo.root / rf.TEST).read_text())

    def test_notes_digest_matches_engine_definition(self):
        notes = {p: rf.lf_sha((self.repo.root / p).read_bytes())
                 for p in ("notes/a.md", "notes/new.md", "notes/sub/b.md")}
        body = json.dumps(notes, sort_keys=True, separators=(",", ":")).encode()
        import hashlib
        lock = json.loads((self.repo.root / rf.LOCK).read_text())
        self.assertEqual(lock["notes_hash"], hashlib.sha256(body).hexdigest())

    def test_plan_lists_changes_against_previous_pin(self):
        self.repo.write("notes/a.md", "# A\n\n## two\n")
        self.repo.write("notes/c.md", "# C\n")
        (self.repo.root / "notes/new.md").unlink()
        s2 = self.repo.commit("S2")
        report = rf.refresh(self.repo.root, s2)[3]
        self.assertEqual(report["notes"], {"added": ["notes/c.md"], "removed": ["notes/new.md"],
                                           "changed": ["notes/a.md"]})
        self.assertEqual(report["old_pin"], self.snap)
        self.assertEqual(report["files"], {})
        self.assertNotIn("result", report["counts"])

    def test_linked_lean_mutation(self):
        self.repo.write("X.lean", "-- changed")
        self.rejects("linked source pin mismatch")

    def test_one_byte_source_mutation(self):
        p = self.repo.root / "docs/registry/GF.toml"
        p.write_bytes(p.read_bytes().replace(b'"t"', b'"u"', 1))
        self.rejects("source pin mismatch: docs/registry/GF.toml")

    def test_crlf_checkout_is_equivalent(self):
        p = self.repo.root / "docs/registry/GF.toml"
        p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))
        q = self.repo.root / "notes/a.md"
        q.write_bytes(q.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(rf.check(self.repo.root)["pin"], self.snap)

    def test_unlisted_changed_and_missing_notes(self):
        self.repo.write("notes/deep/extra.md", "# Extra\n")
        self.rejects("unlisted notes in checkout: notes/deep/extra.md")
        (self.repo.root / "notes/deep/extra.md").unlink()
        self.repo.write("notes/a.md", "# A\n\n## one!\n")
        self.rejects("notes changed since snapshot: notes/a.md")
        (self.repo.root / "notes/a.md").unlink()
        self.rejects("notes missing from checkout: notes/a.md")

    def test_rulebook_engine_readme_and_test_drift(self):
        cases = [(rf.RULES, b"s\\u2264t", b"s<t", "changed public rulebook"),
                 (rf.ENGINE, b"PIN = \"", b"PIN = \"f", "engine PIN"),
                 (rf.README, b"manifest at ", b"manifest at 0", "README pin"),
                 (rf.TEST, b'("result",5)', b'("result",6)', "inventory test")]
        for path, old, new, msg in cases:
            p = self.repo.root / path
            raw = p.read_bytes()
            changed = raw.replace(old.decode("unicode_escape").encode("utf-8"), new, 1)
            self.assertNotEqual(raw, changed, path)
            p.write_bytes(changed)
            self.rejects(msg)
            p.write_bytes(raw)
        rf.check(self.repo.root)

    def test_private_allowlist_is_preserved(self):
        p = self.repo.root / rf.LOCK
        raw = p.read_bytes()
        lock = json.loads(raw)
        lock["private_extensions"].append("c" * 64)
        p.write_bytes(rf.lock_bytes(lock))
        self.assertEqual(rf.check(self.repo.root)["pin"], self.snap)
        self.rejects("private allowlist differs", baseline=self.base)
        p.write_bytes(raw)

    def test_snapshot_identity_and_lock_only_diff(self):
        self.rejects("not the named snapshot", rev=self.base)
        self.rejects("failed", rev="no-such-revision")
        self.repo.write("docs/registry/papers.toml", "[[paper]]\nid = \"P-2\"\n")
        self.rejects("files other than the lock changed", only_lock_diff=True)
        rf.check(self.repo.root, rev=self.snap)

    def test_new_family_file_requires_review(self):
        self.repo.write("docs/registry/ZZ.toml", toml_rows("result", 1, "ZZ"))
        s2 = self.repo.commit("new family")
        with self.assertRaisesRegex(rf.Reject, "registry family files outside the lock"):
            rf.refresh(self.repo.root, s2)
        new = rf.refresh(self.repo.root, s2, add=["docs/registry/ZZ.toml"])[1]
        self.assertEqual(new["counts"]["result"], 6)
        self.assertIn("docs/registry/ZZ.toml", new["files"])

    def test_permanent_membership_and_collisions(self):
        self.repo.write("docs/benchmarks/classical-constants.toml", toml_rows("constant", 49, "BC"))
        s2 = self.repo.commit("drop a constant")
        with self.assertRaisesRegex(rf.Reject, "permanent constant membership"):
            rf.refresh(self.repo.root, s2)
        self.repo.write("docs/benchmarks/classical-constants.toml", toml_rows("constant", 50, "BC"))
        self.repo.write("docs/atlas/barriers.toml", toml_rows("barrier", 1, "GF"))
        s3 = self.repo.commit("collide")
        with self.assertRaisesRegex(rf.Reject, "ID collision"):
            rf.refresh(self.repo.root, s3)

    def test_snapshot_not_worktree_is_source_of_truth(self):
        self.repo.write("docs/registry/GF.toml", toml_rows("result", 9, "GF"))
        report = rf.refresh(self.repo.root, self.snap)[3]
        self.assertEqual(report["counts"], {})
        self.assertEqual(report["files"], {})

    def test_apply_out_and_refusals(self):
        out = Path(self.temp.name) / "out"
        self.repo.write("notes/z.md", "# Z\n")
        s2 = self.repo.commit("S2")
        self.assertEqual(rf.main(["apply", str(self.repo.root), s2, "--out", str(out)]), 0)
        patch = (out / "lock.patch").read_text("utf-8")
        self.assertIn("+PIN = \"%s\"" % s2, patch)
        self.assertEqual(json.loads((out / "report.json").read_text())["notes"]["added"], ["notes/z.md"])
        self.assertEqual(rf.main(["apply", str(self.repo.root), s2, "--out", str(out)]), 1)
        inside = self.repo.root / "tmp-out"
        self.assertEqual(rf.main(["apply", str(self.repo.root), s2, "--out", str(inside)]), 1)
        self.assertFalse(inside.exists())
        before = (self.repo.root / rf.LOCK).read_bytes()
        self.assertEqual(rf.main(["plan", str(self.repo.root), s2]), 0)
        self.assertEqual(before, (self.repo.root / rf.LOCK).read_bytes())


if __name__ == "__main__":
    unittest.main()
