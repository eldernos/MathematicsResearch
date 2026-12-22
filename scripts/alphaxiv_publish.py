#!/usr/bin/env python3
"""Prepare, and on explicit request publish, one manuscript on alphaXiv's AI Track.

    python3 -B scripts/alphaxiv_publish.py papers/06-multiplicative-lambert                 # dry run
    python3 -B scripts/alphaxiv_publish.py --root /path/to/snapshot \\
        papers/sequel-log2-rational-subsums                                                # snapshot dry run
    python3 -B scripts/alphaxiv_publish.py --root /path/to/snapshot \\
        papers/sequel-log2-rational-subsums --publish --release preprint-v1.0.0 \\
        --control-ref refs/heads/control --result /path/to/result.json                     # needs ALPHAXIV_API_KEY

Two kinds of input are kept apart:

* **Release content** (the PDF, its checksum and the manuscript metadata: title, abstract, authors) comes from
  the checked-out tree (either the repository root or `--root`). For publication that tree must be exactly
  the approved release tag (`manuscripts-vX.Y.Z` or `preprint-vX.Y.Z` matching `papers/manifest.toml`).
* **Submission state** (the owner's confirmation and AI disclosure in submission/alphaxiv.toml, and the alphaXiv
  records in papers/alphaxiv-records.toml) is mutable after a release. For publication it is read from the
  control ref, by default `refs/remotes/origin/main`. A confirmation or record committed to the control ref
  after the tag therefore takes effect, and a recorded version is never resubmitted.

Dry run (the default) never contacts alphaXiv. It prints the exact `publish_paper` arguments, including disclosure
metadata that is not yet confirmed (with a warning). It works on any branch or clean local snapshot, and no tag
is needed.

Publishing is refused unless the owner has confirmed the disclosure (literal boolean `true` on the control ref),
--release names the approved release (papers/manifest.toml), HEAD is exactly that tag with a clean tree (and no
untracked files under papers/), the PDF matches papers/SHA256SUMS at the tag, and that manuscript version is not
already recorded.

alphaXiv documents an MCP server at https://api.alphaxiv.org/mcp/v1 (Streamable HTTP, JSON-RPC, stateless). It
accepts a personal API key as a Bearer token. `get_upload_instructions` returns an upload command answering with
a `pdfId`; `publish_paper` then submits. Credentials are sent only to https hosts under alphaxiv.org on the
default port. Redirects are refused on both MCP and upload requests, server-supplied commands are parsed and never
executed, and requests carry an explicit User-Agent, which alphaXiv's front end requires. Licence and subject
category are not API parameters; set them in the alphaXiv web form. Records are keyed by the permanent manuscript
identifier (metadata `id`: Roman numeral `[IVX]+` or validated lowercase hyphenated slug up to 120 characters), so
a revision is posted with `new_version_of` and keeps one alphaXiv URL. Ambiguous responses (missing status,
non-dict JSON, unexpected status, or `published` without a verified https alphaxiv.org URL) still write `--result`
when requested and exit via `Refusal`; an `in_review` response is preserved as `published: false`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://api.alphaxiv.org/mcp/v1"
TRUSTED_SUFFIX = "alphaxiv.org"
USER_AGENT = "MathematicsResearch-alphaxiv-publish/1.3 (+https://github.com/eldernos/MathematicsResearch)"
PROTOCOL = "2025-06-18"
STAGES = ("idea", "literature", "experiments", "analysis", "writing")
RATINGS = {"ai", "mixed", "human"}
RECORDS_PATH = "papers/alphaxiv-records.toml"
DEFAULT_CONTROL_REF = "refs/remotes/origin/main"
# Headers from the server's upload instructions that may be forwarded. Authorization is never taken from them.
FORWARDED_HEADER = re.compile(r"(content-type|x-[a-z0-9-]+)", re.I)
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
MANUSCRIPT_ID = re.compile(r"(?:[IVX]+|[a-z0-9]+(?:-[a-z0-9]+)*)")
PAPER_DIR_NAME = re.compile(r"(?:\d\d-[a-z0-9.-]+|[a-z0-9][a-z0-9.-]*)")
RELEASE_TAG = re.compile(r"(?:manuscripts|preprint)-v\d+\.\d+\.\d+")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class Refusal(SystemExit):
    pass


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse every redirect, so a request carrying the API key can never be forwarded to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if fp is not None:
            fp.close()
        raise Refusal(f"refusing redirect {code} from {req.full_url} to {newurl}")

    http_error_308 = urllib.request.HTTPRedirectHandler.http_error_302


OPENER = urllib.request.build_opener(_NoRedirect)


def _git(root: Path | None, *args: str, check: bool = True) -> str:
    if root is None:
        return git(*args, check=check)
    return git(*args, check=check, root=root)


def git(*args: str, check: bool = True, root: Path | None = None) -> str:
    cwd = root if root is not None else ROOT
    if root is not None and not (cwd / ".git").exists():
        raise Refusal(f"{cwd} is not a git repository root")
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if result.returncode and check:
        raise Refusal(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout if not result.returncode else ""


def read_text(path: str, ref: str | None, *, root: Path | None = None) -> str:
    """File text from the working tree, or from `ref` when given ('' if absent)."""
    if ref:
        return _git(root, "show", f"{ref}:{path}", check=False)
    file = (root if root is not None else ROOT) / path
    return file.read_text(encoding="utf-8") if file.is_file() else ""


def read_toml(path: str, ref: str | None = None, *, root: Path | None = None) -> dict:
    text = read_text(path, ref, root=root)
    if not text:
        return {}
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError as err:
        location = f"{path} at {ref}" if ref else path
        raise Refusal(f"invalid TOML in {location}: {err}") from None


def trusted_host(url: str) -> bool:
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != "https" or parts.username or parts.password:
        return False
    try:
        if parts.port not in (None, 443):
            return False
    except ValueError:
        return False
    host = (parts.hostname or "").lower()
    if host.endswith("."):
        host = host[:-1]
    labels = host.split(".")
    if not all(LABEL.fullmatch(label) for label in labels):
        return False  # rejects empty labels, underscores and non-ASCII (IDN) hosts
    return host == TRUSTED_SUFFIX or host.endswith("." + TRUSTED_SUFFIX)


def valid_manuscript_id(manuscript_id: str) -> bool:
    return bool(manuscript_id) and len(manuscript_id) <= 120 and bool(MANUSCRIPT_ID.fullmatch(manuscript_id))


def valid_public_url(url: object) -> bool:
    if not isinstance(url, str) or not url or len(url) > 2048 or any(ch.isspace() for ch in url):
        return False
    if not trusted_host(url):
        return False
    parts = urllib.parse.urlsplit(url)
    return bool(parts.path and parts.path != "/")


def resolve_paper_dir(paper: Path | str, *, root: Path | None = None) -> Path:
    """Resolve and validate a direct manuscript directory under `<root>/papers/`."""
    base = (root if root is not None else ROOT).resolve()
    raw_str = os.fspath(paper)
    raw_parts = re.split(r"[\\/]", raw_str)
    if any(part in (".", "..") for part in raw_parts if part):
        raise Refusal(f"{paper} is not a manuscript directory under papers/")
    paper_path = Path(raw_str)
    if ".." in paper_path.parts:
        raise Refusal(f"{paper} is not a manuscript directory under papers/")
    candidate = paper_path if paper_path.is_absolute() else base / paper_path
    if candidate.is_symlink():
        raise Refusal(f"{paper} must not be a symlink")
    papers_root = (base / "papers").resolve()
    paper_dir = candidate.resolve()
    if (
        paper_dir.parent != papers_root
        or not paper_dir.is_dir()
        or len(paper_dir.name) > 120
        or ".." in paper_dir.name
        or paper_dir.name.endswith(".")
        or not PAPER_DIR_NAME.fullmatch(paper_dir.name)
        or not PAPER_DIR_NAME.fullmatch(candidate.name)
    ):
        raise Refusal(f"{paper} is not a manuscript directory under papers/")
    return paper_dir


def find_record(manuscript_id: str, control_ref: str | None, *, root: Path | None = None) -> dict | None:
    records = read_toml(RECORDS_PATH, control_ref, root=root).get("record", [])
    if not isinstance(records, list):
        raise Refusal(f"{RECORDS_PATH} must define [[record]] tables")
    matches = [record for record in records if isinstance(record, dict) and record.get("id") == manuscript_id]
    if len(matches) > 1:
        raise Refusal(f"duplicate records for {manuscript_id!r} in {RECORDS_PATH}")
    return matches[0] if matches else None


def load_inputs(paper_dir: Path, control_ref: str | None, *, root: Path | None = None) -> tuple[dict, dict]:
    base = (root if root is not None else ROOT).resolve()
    rel = paper_dir.resolve().relative_to(base).as_posix()
    meta = read_toml(f"{rel}/metadata.toml", root=root)
    if not meta:
        raise Refusal(f"{rel}/metadata.toml is missing")
    sub = read_toml(f"{rel}/submission/alphaxiv.toml", control_ref, root=root)
    if not sub:
        raise Refusal(f"{rel}/submission/alphaxiv.toml is missing{' at ' + control_ref if control_ref else ''}")
    raw_id = meta.get("id")
    if not isinstance(raw_id, str):
        raise Refusal(f"{rel}/metadata.toml: id {raw_id!r} is not a permanent manuscript identifier")
    manuscript_id = raw_id.strip()
    if not valid_manuscript_id(manuscript_id):
        raise Refusal(f"{rel}/metadata.toml: id {manuscript_id!r} is not a permanent manuscript identifier")
    meta["id"] = manuscript_id
    raw_version = meta.get("version")
    if not isinstance(raw_version, str) or not raw_version.strip():
        raise Refusal(f"{rel}/metadata.toml: version must be a non-empty string")
    meta["version"] = raw_version.strip()
    return meta, sub


def build_request(meta: dict, sub: dict, control_ref: str | None, *, root: Path | None = None) -> tuple[dict, bool]:
    """Return the validated publish arguments (without pdf_id) and whether the owner has confirmed them."""
    disclosure = sub.get("ai_disclosure", {})
    if not isinstance(disclosure, dict):
        raise Refusal("ai_disclosure must be a TOML table")
    stages = disclosure.get("stages", {})
    if not isinstance(stages, dict) or set(stages) != set(STAGES) or not set(stages.values()) <= RATINGS:
        raise Refusal(f"ai_disclosure.stages must rate exactly {STAGES} as ai, mixed or human")
    tools = disclosure.get("tools", [])
    if not isinstance(tools, list) or len(tools) > 10 or (not tools and set(stages.values()) != {"human"}):
        raise Refusal("ai_disclosure.tools must list 1-10 tools unless every stage is human")
    for tool_item in tools:
        if (
            not isinstance(tool_item, dict)
            or set(tool_item) - {"model", "harness", "contribution"}
            or not isinstance(tool_item.get("model"), str)
            or not tool_item["model"].strip()
            or not isinstance(tool_item.get("contribution"), str)
            or not tool_item["contribution"].strip()
            or (tool_item.get("harness") is not None and not isinstance(tool_item.get("harness"), str))
        ):
            raise Refusal(f"invalid tool record: {tool_item}")
    title = meta.get("title")
    abstract = meta.get("abstract")
    authors = meta.get("authors", [])
    if not isinstance(title, str) or not title.strip():
        raise Refusal("metadata.toml: title must be a non-empty string")
    if not isinstance(abstract, str) or not abstract.strip():
        raise Refusal("metadata.toml: abstract must be a non-empty string")
    if not isinstance(authors, list) or not authors or not all(isinstance(a, str) and a.strip() for a in authors):
        raise Refusal("metadata.toml: authors must be a non-empty list of strings")
    args = {
        "title": title,
        "abstract": " ".join(abstract.split()),
        "authors": list(authors),
        "ai_disclosure": {
            "stages": stages,
            "tools": [
                {"model": t["model"], "harness": t.get("harness"), "contribution": t["contribution"]}
                for t in tools
            ],
        },
    }
    record = find_record(meta["id"], control_ref) if root is None else find_record(meta["id"], control_ref, root=root)
    if record:
        target = str(record.get("alphaxiv", ""))
        if not valid_public_url(target):
            raise Refusal(f"record for {meta['id']} has no valid https alphaxiv.org URL: {target!r}")
        args["new_version_of"] = target
    elif sub.get("url_slug"):
        slug = sub["url_slug"]
        if not isinstance(slug, str) or len(slug) > 120 or not SLUG.fullmatch(slug):
            raise Refusal(f"invalid url_slug {slug!r} (lowercase words joined by hyphens, at most 120 characters)")
        args["url_slug"] = slug
    if len(args["title"]) > 500 or len(args["abstract"]) > 10000 or len(args["authors"]) > 100:
        raise Refusal("title, abstract or author list exceeds alphaXiv's documented limits")
    return args, sub.get("owner_confirmed") is True


def check_pdf(paper_dir: Path, revision: str | None, *, root: Path | None = None) -> Path:
    """The PDF must match papers/SHA256SUMS in the working tree, or at `revision` when given."""
    base = (root if root is not None else ROOT).resolve()
    pdf = paper_dir / "paper.pdf"
    if pdf.is_symlink() or not pdf.is_file():
        raise Refusal(f"{pdf} is missing or not a regular file")
    data = pdf.read_bytes()
    if not data.startswith(b"%PDF-") or len(data) > 50 * 1024 * 1024:
        raise Refusal(f"{pdf} is not a PDF under 50 MB")
    rel_pdf = pdf.resolve().relative_to(base).as_posix()
    line = f"{hashlib.sha256(data).hexdigest()}  {rel_pdf}"
    if line not in read_text("papers/SHA256SUMS", revision, root=root).splitlines():
        raise Refusal(f"{pdf} does not match papers/SHA256SUMS{' at ' + revision if revision else ''}")
    return pdf


def check_release(meta: dict, release: str, control_ref: str, *, root: Path | None = None) -> None:
    approved = read_toml("papers/manifest.toml", root=root).get("release")
    if not isinstance(release, str) or release != approved or not RELEASE_TAG.fullmatch(release):
        raise Refusal(f"{release!r} is not the approved release ({approved!r})")
    tagged = _git(root, "rev-parse", "--verify", "--quiet", f"refs/tags/{release}^{{commit}}", check=False).strip()
    if not tagged:
        raise Refusal(f"the release tag {release} does not exist in this clone")
    head = _git(root, "rev-parse", "HEAD").strip()
    if tagged != head:
        raise Refusal(f"the checkout ({head[:12]}) is not the commit tagged {release} ({tagged[:12]})")
    if _git(root, "status", "--porcelain", "--untracked-files=no").strip():
        raise Refusal("the working tree has uncommitted changes")
    if _git(root, "status", "--porcelain", "--untracked-files=all", "--", "papers").strip():
        raise Refusal("papers/ has untracked or uncommitted files")
    if not _git(root, "rev-parse", "--verify", "--quiet", control_ref, check=False).strip():
        raise Refusal(f"the control ref {control_ref} is not available; fetch the default branch first")
    record = find_record(meta["id"], control_ref) if root is None else find_record(meta["id"], control_ref, root=root)
    if record and any(str(v.get("version")) == str(meta["version"]) for v in record.get("versions", [])):
        raise Refusal(f"manuscript {meta['id']} version {meta['version']} is already recorded on alphaXiv")


def post_json(url: str, payload: dict, key: str) -> dict:
    if not trusted_host(url):
        raise Refusal(f"refusing to send credentials to {url}")
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST", headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": USER_AGENT,
        "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": PROTOCOL})
    try:
        with OPENER.open(request, timeout=300) as response:
            text = response.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        raise Refusal(f"HTTP {err.code} from {url}: {err.read()[:300]!r}") from None
    except UnicodeDecodeError as err:
        raise Refusal(f"non-UTF-8 response from {url}: {err}") from None
    if text.lstrip().startswith("{"):
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as err:
            raise Refusal(f"malformed JSON-RPC response from {url}: {err}") from None
        if not isinstance(parsed, dict):
            raise Refusal(f"unexpected non-object JSON-RPC response from {url}")
        return parsed
    messages = []
    for block in re.split(r"\r?\n\r?\n", text):  # one server-sent event per block
        data = "\n".join(line[5:].lstrip() for line in block.splitlines() if line.startswith("data:"))
        if data:
            try:
                parsed = json.loads(data)
            except json.JSONDecodeError:
                continue
            if isinstance(parsed, dict):
                messages.append(parsed)
    for message in reversed(messages):
        if message.get("id") == payload.get("id") and ("result" in message or "error" in message):
            return message
    raise Refusal(f"no JSON-RPC response for request {payload.get('id')} from {url}")


def tool(name: str, arguments: dict, key: str) -> str:
    request_id = str(uuid.uuid4())
    message = post_json(ENDPOINT, {"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                                   "params": {"name": name, "arguments": arguments}}, key)
    if not isinstance(message, dict):
        raise Refusal(f"alphaXiv {name} returned non-object JSON-RPC reply")
    if "error" in message:
        raise Refusal(f"alphaXiv {name} error: {message['error']}")
    result = message.get("result")
    if not isinstance(result, dict):
        raise Refusal(f"alphaXiv {name} returned no result object: {message}")
    if result.get("isError"):
        raise Refusal(f"alphaXiv {name} failed: {result}")
    content = result.get("content", [])
    if not isinstance(content, list):
        raise Refusal(f"alphaXiv {name} returned malformed content: {result}")
    return "\n".join(part.get("text", "") for part in content if isinstance(part, dict))


def parse_upload_command(instructions: str) -> tuple[str, dict, dict, str]:
    """From the server's text, return (url, headers, plain form fields, file field). Nothing is executed."""
    text = re.sub(r"```[a-zA-Z]*", "\n", instructions)
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if re.match(r"\s*curl\s", l)), None)
    if start is None:
        raise Refusal(f"no upload command in the instructions:\n{instructions}")
    command = []
    for line in lines[start:]:
        command.append(line.rstrip().removesuffix("\\"))
        if not line.rstrip().endswith("\\"):
            break
    try:
        argv = shlex.split(" ".join(command))
    except ValueError as err:
        raise Refusal(f"cannot parse the upload command ({err}): {' '.join(command)[:300]}") from None
    urls = [a for a in argv if re.match(r"https?://", a, re.I)]
    if len(urls) != 1:
        raise Refusal(f"expected one upload URL, found {urls}")
    url = urls[0]
    parts = urllib.parse.urlsplit(url)
    try:
        _ = parts.port
    except ValueError:
        raise Refusal(f"refusing upload URL with invalid port: {url}") from None
    if parts.scheme.lower() != "https" or not parts.hostname or parts.username or parts.password:
        raise Refusal(f"refusing a non-https or unsafe upload URL: {url}")
    headers: dict[str, str] = {}
    fields: dict[str, str] = {}
    file_field = ""
    for i, arg in enumerate(argv[:-1]):
        value = argv[i + 1]
        if arg in ("-H", "--header"):
            name, _, header_value = value.partition(":")
            name = name.strip()
            if FORWARDED_HEADER.fullmatch(name) and "\r" not in header_value and "\n" not in header_value:
                headers[name.lower()] = header_value.strip()
        elif arg in ("-F", "--form"):
            name, _, field_value = value.partition("=")
            if not re.fullmatch(r"[A-Za-z0-9_.\-\[\]]+", name):
                raise Refusal(f"unsafe form field name {name!r}")
            if field_value.startswith("@"):
                file_field = name
            else:
                fields[name] = field_value
    return url, headers, fields, file_field or "file"


def upload(pdf: Path, key: str) -> str:
    url, extra, fields, file_field = parse_upload_command(tool("get_upload_instructions", {}, key))
    headers = {"user-agent": USER_AGENT, **{k: v for k, v in extra.items() if k != "content-type"}}
    if trusted_host(url):
        headers["authorization"] = f"Bearer {key}"  # the key goes only to alphaxiv.org hosts
    boundary = uuid.uuid4().hex
    body = b"".join(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
                    for k, v in fields.items())
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; filename=\"{pdf.name}\"\r\n"
             "Content-Type: application/pdf\r\n\r\n").encode() + pdf.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    headers["content-type"] = f"multipart/form-data; boundary={boundary}"
    try:
        with OPENER.open(urllib.request.Request(url, data=body, method="POST", headers=headers), timeout=300) as r:
            reply = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        raise Refusal(f"upload failed with HTTP {err.code}: {err.read()[:300]!r}") from None
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        raise Refusal(f"upload returned malformed reply from {url}: {err}") from None
    pdf_id = reply.get("pdfId") if isinstance(reply, dict) else None
    if not isinstance(pdf_id, str) or not re.fullmatch(r"[0-9a-fA-F-]{8,64}", pdf_id):
        raise Refusal(f"unexpected upload reply: {reply}")
    return pdf_id


def parse_outcome(response: str) -> dict:
    if not isinstance(response, str):
        return {"raw": response}
    try:
        value = json.loads(response)
        return value if isinstance(value, dict) else {"raw": response}
    except json.JSONDecodeError:
        pass
    fenced = re.findall(r"```(?:json)?\s*(.*?)\s*```", response, re.S)
    if fenced:
        parsed_dicts = []
        for block in fenced:
            try:
                value = json.loads(block)
            except json.JSONDecodeError:
                continue
            if isinstance(value, dict):
                parsed_dicts.append(value)
        if len(parsed_dicts) == 1:
            return parsed_dicts[0]
        return {"raw": response}
    match = re.search(r"\{.*\}", response, re.S)
    if match and "[" not in response[:match.start()]:
        try:
            value = json.loads(match.group(0))
            if isinstance(value, dict):
                return value
        except json.JSONDecodeError:
            pass
    return {"raw": response}


def build_result_record(meta: dict, paper_dir: Path, release: str, outcome: dict) -> dict:
    status = outcome.get("status") if isinstance(outcome, dict) else None
    raw_url = outcome.get("url") if isinstance(outcome, dict) else None
    verified_url = raw_url if valid_public_url(raw_url) else None
    return {
        "id": meta["id"],
        "dir": paper_dir.name,
        "version": meta["version"],
        "release": release,
        "status": status,
        "published": status == "published" and verified_url is not None,
        "url": verified_url,
        "response": outcome,
    }


def validate_outcome(outcome: dict) -> str:
    """Return 'published' or 'in_review', or raise Refusal on ambiguous or rejected outcomes."""
    if not isinstance(outcome, dict):
        raise Refusal(
            f"ambiguous alphaXiv response (expected JSON object; do not resubmit blindly; "
            f"check the account): {outcome!r}"
        )
    status = outcome.get("status")
    if not isinstance(status, str) or not status:
        raise Refusal(
            f"ambiguous alphaXiv response (missing or non-string status; do not resubmit blindly; "
            f"check the account): {outcome}"
        )
    if status == "published":
        if not valid_public_url(outcome.get("url")):
            raise Refusal(
                f"ambiguous alphaXiv response (status='published' without a valid https alphaxiv.org URL; "
                f"do not treat as published; check the account): {outcome}"
            )
        return "published"
    if status == "in_review":
        return "in_review"
    raise Refusal(f"alphaXiv did not accept the submission (status={status!r}): {outcome}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paper", help="manuscript directory, for example papers/06-multiplicative-lambert")
    parser.add_argument("--root", type=Path,
                        help="repository or clean local release snapshot root (default: repository root)")
    parser.add_argument("--publish", action="store_true", help="upload and submit (default: dry run)")
    parser.add_argument("--release", help="approved release tag; required with --publish")
    parser.add_argument("--control-ref", help=f"ref holding the submission state (publish default {DEFAULT_CONTROL_REF})")
    parser.add_argument("--result", type=Path, help="write the alphaXiv response as JSON here")
    args = parser.parse_args(argv)
    root: Path | None = None
    if args.root is not None:
        root = args.root.resolve()
        if not root.is_dir():
            raise Refusal(f"--root {args.root} is not a directory")
    base = root if root is not None else ROOT.resolve()
    paper_dir = resolve_paper_dir(args.paper, root=root)
    control_ref = args.control_ref or (DEFAULT_CONTROL_REF if args.publish else None)
    meta, sub = load_inputs(paper_dir, control_ref, root=root)
    request, confirmed = build_request(meta, sub, control_ref, root=root)
    if args.publish:
        if not confirmed:
            raise Refusal(f"the owner has not confirmed this disclosure on {control_ref} "
                          "(set owner_confirmed = true after review and commit it to the control ref)")
        if not args.release:
            raise Refusal("--publish requires --release <approved tag>")
        check_release(meta, args.release, control_ref, root=root)
        pdf = check_pdf(paper_dir, f"refs/tags/{args.release}", root=root)
    else:
        pdf = check_pdf(paper_dir, None, root=root)
    summary = {
        "manuscript": meta["id"],
        "version": meta["version"],
        "pdf": pdf.resolve().relative_to(base).as_posix(),
        "submission_state": control_ref or "working tree",
        "owner_confirmed": confirmed,
        "publish_paper": request,
    }
    if root is not None:
        summary["root"] = str(base)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if not args.publish:
        if not confirmed:
            print("Warning: the owner has not confirmed this disclosure; publishing would be refused.", file=sys.stderr)
        print("Dry run: nothing was sent to alphaXiv.", file=sys.stderr)
        return
    key = os.environ.get("ALPHAXIV_API_KEY", "")
    if not key:
        raise Refusal("ALPHAXIV_API_KEY is not set")
    request["pdf_id"] = upload(pdf, key)
    outcome = parse_outcome(tool("publish_paper", request, key))
    record = build_result_record(meta, paper_dir, args.release, outcome)
    print(json.dumps(record, indent=2, ensure_ascii=False))
    if args.result:
        args.result.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    final_status = validate_outcome(outcome)
    if final_status == "in_review":
        print(
            "Note: alphaXiv placed the submission in_review (not published); "
            "check the account before taking further action.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
