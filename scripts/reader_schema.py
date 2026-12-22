#!/usr/bin/env python3
"""Plain-language `blurb` field of the result registry: validation, coverage and keyed import.

Every `[[result]]` of docs/registry/*.toml may carry one `blurb`: a plain string of at most 280 Unicode
characters, written for a first reader, on one TOML line immediately after the `title` line. The contract is
documented in docs/registry/SCHEMA.md (section "Plain-language blurb"); this module enforces it.

    python3 scripts/reader_schema.py check [--strict] [--ledger PATH]    validate every blurb present
                                                                         (--strict: every result needs one)
    python3 scripts/reader_schema.py import PATCH.json [--replace] [--write] [--report FILE]
    python3 scripts/reader_schema.py export [--out FILE]                 current blurbs, keyed by ID
    python3 scripts/reader_schema.py merge A.json B.json ... --out ALL.json   disjoint patches only
    python3 scripts/reader_schema.py missing                            results without a blurb, as ranges
    python3 scripts/reader_schema.py fingerprint --write|--check FILE [--allow ID ...]

`check` is also run by `python3 scripts/portal.py check`. A result needs a blurb when it lies in a range of
docs/data/blurb-coverage.toml, when that ledger says `complete = true`, or when `--require-blurbs` is given; any
blurb present is always validated.
`import` is a dry run unless `--write` is given. It only inserts (or, with `--replace`, rewrites) the single
`blurb = "..."` line of the named records and proves that removing those lines restores the original bytes of
every touched file, including its line endings. Nothing here reads a network, a credential or a Git object.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import tomllib
import unicodedata
from contextlib import ExitStack, contextmanager
from pathlib import Path

if sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_DIR = "docs/registry"
LEDGER_PATH = "docs/data/blurb-coverage.toml"
EXTERNAL_PATH = "docs/data/external-inputs.toml"

MAX_CHARS = 280
MIN_CHARS = 40
FAMILIES = ("ST", "LS", "MW", "CR", "DS", "AC", "CC", "SY", "OP", "GF")
ID_RE = re.compile(r"(ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-([0-9]{2}|[1-9][0-9]{2,})")
# Same meaning as check_external_inputs.UNSETTLED; test_reader_schema.py asserts that they agree.
UNSETTLED = ("preprint", "unrefereed-claim", "withdrawn")

# Characters that would be read as Markdown, HTML, TeX or table syntax in some generated view.
MARKUP_CHARS = frozenset("`*_[]<>{}\\^~$|#@&")
# A blurb is checked as plain text, never as Markdown; `"` is the only character the TOML line escapes.
CODE_RE = re.compile(
    r"\b[A-Z]{1,4}-\d{1,4}\b"            # LS-44, BA-337, BC-09, GF-545
    r"|\b[A-Z]{1,2}\d{2,3}\b"            # Q79, BA337
    r"|\b(?:Phase|Stage|Wave|Checkpoint)\s*\d"
    r"|\b[A-Z][a-z]+(?:[A-Z][a-z0-9]+)+\b"  # CamelCase Lean module or declaration names
    r"|§")
URL_RE = re.compile(r"https?://|www\.|\bdoi:|\barXiv:", re.I)
INFLATION_RE = re.compile(
    r"\b(?:breakthrough|groundbreaking|revolutionar\w*|novel|unprecedented|landmark|remarkabl\w*|stunning|"
    r"striking|finally|solves|solved|resolves|settles|first[- ]ever|first proof|"
    r"first known|the first time|state[- ]of[- ]the[- ]art)\b", re.I)
AI_WORDS_RE = re.compile(r"\b(?:AI|LLMs?|GPT\S*)\b")
AI_PHRASES_RE = re.compile(
    r"\b(?:ChatGPT|Claude|Opus|Sonnet|Haiku|Gemini|OpenAI|Anthropic|Astra|Codex|language models?|"
    r"artificial intelligence|machine[- ]generated|model[- ]generated)\b", re.I)
PEER_RE = re.compile(r"\bpeer[- ]review\w*", re.I)
FILLER_RE = re.compile(
    r"\b(?:this|the) (?:result|theorem|note|entry|paper|section|proposition|lemma|statement) "
    r"(?:shows|proves|establishes|gives|studies|presents|discusses|addresses|considers)\b|\bet cetera\b|\betc\b",
    re.I)
FORMAL_RE = re.compile(
    r"\bkernel\b|\bmachine[- ]checked\b|\bformally (?:verified|proved|proven)\b|\b(?:verified|checked|proved|"
    r"proven) in lean\b|\blean[- ]verified\b", re.I)
PROVISIONAL_CUE_RE = re.compile(
    r"\b(?:depends?|depending|relies|rely|rests?|resting|assum\w+|conditional\w*|preprints?|unrefereed|"
    r"unpublished|not yet (?:published|refereed)|if|provided|given)\b", re.I)
UNCONDITIONAL_RE = re.compile(r"\bunconditional\w*\b", re.I)
STATUS_CUES = {
    "withdrawn": (re.compile(r"\bwithdrawn\b", re.I), "state that the result is withdrawn"),
    "pending": (re.compile(r"\b(?:pending|not yet|in progress|unproved|unverified)\b", re.I),
                "state that the proof is pending or not yet complete"),
    "computation": (re.compile(
        r"\b(?:finite|computation|computed|computes|certified|certificate|enclosures?|exact arithmetic|"
        r"exhaustive)\b", re.I), "say that the evidence is a finite computation"),
}
NON_FORMAL_STATUSES = ("paper", "computation", "pending", "withdrawn")
# A negated clause ("not yet checked in Lean") is not a claim of verification.
NEGATED_RE = re.compile(r"\b(?:not|never|no|without|neither|nor)\b[^.;:,]*", re.I)
NUMBER_RE = re.compile(r"\d+(?:[./]\d+)*")


class SchemaError(Exception):
    """A fatal problem with input to import, merge or fingerprint; nothing was written."""


# ---------------------------------------------------------------------------------------------------------
# the blurb itself

def canonical_line(blurb: str) -> str:
    """The one accepted spelling of a blurb on its TOML line (a basic string, `"` escaped, nothing else)."""
    return 'blurb = "' + blurb.replace('"', '\\"') + '"'


def _nfkd(text: str) -> str:
    return unicodedata.normalize("NFKD", text).replace("\u2044", "/")


def _flat(text: str) -> str:
    text = re.sub(r"[*`]", "", text)
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip().casefold()


def blurb_problems(value, *, status: str | None = None, provisional: bool = False, title: str | None = None,
                   statement: str | None = None, scope: str | None = None) -> list[tuple[str, str]]:
    """Every rule the blurb `value` breaks, as (code, message). An empty list means it is accepted."""
    if not isinstance(value, str):
        return [("type", f"blurb must be a string, not {type(value).__name__}")]
    out: list[tuple[str, str]] = []
    text = value
    # Share the site's decoded marker rules, including its public glossary exceptions.
    from site_glossary import public_leaks
    if public_leaks(text):
        out.append(("private", "blurb contains a private host, path or address"))
    if not text.strip():
        return [("empty", "blurb is empty")]
    if unicodedata.normalize("NFC", text) != text:
        out.append(("unicode-normalization", "blurb is not in Unicode normalization form NFC"))
    n = len(text)
    if n > MAX_CHARS:
        out.append(("length", f"blurb has {n} characters; the limit is {MAX_CHARS}"))
    if n < MIN_CHARS:
        out.append(("short", f"blurb has {n} characters; at least {MIN_CHARS} are needed to state a conclusion"))
    if text != text.strip():
        out.append(("whitespace", "blurb has leading or trailing space"))
    if "  " in text:
        out.append(("whitespace", "blurb has a double space"))
    bad_markup, bad_other, bad_astral = set(), set(), set()
    for ch in text:
        if ch == " ":
            continue
        cat = unicodedata.category(ch)
        if ch in MARKUP_CHARS:
            bad_markup.add(ch)
        elif ord(ch) > 0xFFFF:
            bad_astral.add(ch)
        elif cat[0] in "CZ" or ch == "\ufffd" or cat[0] not in "LMNPS":
            bad_other.add(ch)
    if bad_markup:
        out.append(("markup", "blurb contains markup or table characters " + " ".join(sorted(bad_markup))))
    if bad_other:
        names = ", ".join(f"U+{ord(c):04X}" for c in sorted(bad_other))
        out.append(("character", f"blurb contains a control, format, separator or unassigned character ({names})"))
    if bad_astral:
        out.append(("character", "blurb contains a character outside the Basic Multilingual Plane, whose length "
                                 "differs between UTF-16 and code points"))
    if unicodedata.category(text.lstrip()[0])[0] == "M":
        out.append(("character", "blurb starts with a combining mark"))
    if URL_RE.search(text):
        out.append(("url", "blurb contains a link or identifier; links are generated beside the blurb"))
    if CODE_RE.search(text):
        out.append(("project-code", "blurb contains a project code, phase label, Lean name or section mark: "
                    + ", ".join(sorted({m.group(0).strip() for m in CODE_RE.finditer(text)}))))
    if INFLATION_RE.search(text):
        out.append(("inflation", "blurb uses inflating or priority language: "
                    + ", ".join(sorted({m.group(0).lower() for m in INFLATION_RE.finditer(text)}))))
    if AI_WORDS_RE.search(text) or AI_PHRASES_RE.search(text):
        out.append(("model-claim", "blurb names an AI system or says a model produced the result"))
    if PEER_RE.search(text):
        out.append(("peer-review", "blurb mentions peer review; cross-model review is not peer review"))
    if FILLER_RE.search(text):
        out.append(("filler", "blurb talks about the entry instead of stating the mathematical conclusion"))
    if "..." in text or "\u2026" in text:
        out.append(("truncated", "blurb contains an ellipsis"))
    if "!" in text or "?" in text:
        out.append(("tone", "blurb is a statement; it has no question or exclamation mark"))
    first = text.lstrip()[0]
    if first.islower() or not (first.isalnum() or first in "(\u201c\""):
        out.append(("truncated", "blurb does not start like the beginning of a sentence"))
    if not text.rstrip().endswith(".") or text.rstrip().endswith(".."):
        out.append(("truncated", "blurb must end with one full stop"))
    sentences = [s for s in re.split(r"(?<=\.)\s+(?=[A-Z0-9\u0391-\u03a9\u201c\"])", text.strip()) if s]
    if len(sentences) > 2:
        out.append(("sentences", f"blurb has {len(sentences)} sentences; one or two are allowed"))
    # status-dependent rules
    if status in STATUS_CUES and not STATUS_CUES[status][0].search(text):
        out.append(("status", f"status is {status!r}, so the blurb must {STATUS_CUES[status][1]}"))
    if status in NON_FORMAL_STATUSES and FORMAL_RE.search(NEGATED_RE.sub(" ", text)):
        out.append(("status", f"status is {status!r}, so the blurb must not claim kernel or machine verification"))
    if provisional:
        if not PROVISIONAL_CUE_RE.search(text):
            out.append(("provisional", "the result rests on an unrefereed source; the blurb must say in words "
                        "what the conclusion depends on"))
        if UNCONDITIONAL_RE.search(text):
            out.append(("provisional", "a result resting on an unrefereed source is not unconditional"))
    # fidelity to the registered record
    if title is not None and _flat(text).rstrip(".") == _flat(title).rstrip("."):
        out.append(("copy", "blurb repeats the title"))
    if statement is not None:
        stem = _flat(text).rstrip(".")
        if len(stem) >= 60 and _flat(statement).startswith(stem):
            out.append(("copy", "blurb is a truncated copy of the first sentence of the statement"))
    if statement is not None or scope is not None or title is not None:
        source = _nfkd(" ".join(x for x in (title, statement, scope) if x))
        stray = []
        for tok in NUMBER_RE.findall(_nfkd(text)):
            if not re.search(r"(?<![0-9])" + re.escape(tok) + r"(?![0-9])", source):
                stray.append(tok)
        if stray:
            out.append(("number", "number not found in the title, statement or scope: " + ", ".join(stray)))
    return out


# ---------------------------------------------------------------------------------------------------------
# registry files, byte-exact

class RegistryFile:
    """One docs/registry/*.toml file with its line ending, its records and the position of each record."""

    def __init__(self, path: Path, data: bytes):
        self.path = path
        self.data = data
        self.problems: list[str] = []
        if data.startswith(b"\xef\xbb\xbf"):
            self.problems.append("file starts with a byte order mark")
        try:
            self.text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.text = ""
            self.problems.append(f"file is not UTF-8 ({exc.reason})")
        crlf = data.count(b"\r\n")
        lone_cr = data.count(b"\r") - crlf
        lone_lf = data.count(b"\n") - crlf
        if lone_cr or (crlf and lone_lf):
            self.problems.append("file mixes line endings")
        self.eol = "\r\n" if crlf and not lone_lf else "\n"
        self.lines = self.text.split(self.eol)
        self.records: list[dict] = []
        try:
            self.records = tomllib.loads(self.text).get("result", [])
        except tomllib.TOMLDecodeError as exc:
            self.problems.append(f"file is not valid TOML ({exc})")
        self.headers = [i for i, line in enumerate(self.lines) if line == "[[result]]"]
        # index of the header line of each record, matched to the parsed records by position
        if len(self.headers) != len(self.records):
            self.problems.append(f"{len(self.headers)} `[[result]]` lines but {len(self.records)} records")

    def span(self, k: int) -> tuple[int, int]:
        end = self.headers[k + 1] if k + 1 < len(self.headers) else len(self.lines)
        return self.headers[k], end

    def layout_problems(self, k: int) -> list[str]:
        """Problems with the id, title and blurb lines of the k-th record."""
        out = []
        if k >= len(self.records) or k >= len(self.headers):
            return out
        rec = self.records[k]
        start, end = self.span(k)
        body = self.lines[start:end]
        rid = rec.get("id", "?")
        if len(body) < 3 or body[1] != f'id = "{rid}"':
            out.append(f"{rid}: the `id` line does not directly follow `[[result]]`")
        try:
            one_line = len(body) >= 3 and tomllib.loads(body[2]).get("title") == rec.get("title")
        except tomllib.TOMLDecodeError:
            one_line = False
        if not one_line:
            out.append(f"{rid}: the `title` line is not a single line directly after `id`")
        keyed = [j for j, line in enumerate(body) if re.match(r"\s*blurb\s*=", line)]
        if "blurb" in rec:
            if keyed != [3]:
                out.append(f"{rid}: `blurb` must be one line directly after `title`")
            elif isinstance(rec["blurb"], str) and body[3] != canonical_line(rec["blurb"]):
                out.append(f"{rid}: `blurb` line is not the canonical one-line basic string")
        elif keyed:
            out.append(f"{rid}: a line starts with `blurb` but the record has no such key")
        return out

    def stripped(self) -> str:
        """The text with every blurb line directly after a title line removed."""
        lines = list(self.lines)
        for start in reversed(self.headers):
            if start + 3 < len(lines) and lines[start + 3].startswith("blurb = ") and lines[start + 2].startswith("title = "):
                del lines[start + 3]
        return self.eol.join(lines)


def read_registry(root: Path) -> list[RegistryFile]:
    directory = Path(root) / REGISTRY_DIR
    return [RegistryFile(p, p.read_bytes()) for p in sorted(directory.glob("*.toml"))]


def all_records(files: list[RegistryFile]) -> list[tuple[RegistryFile, int, dict]]:
    return [(f, k, rec) for f in files for k, rec in enumerate(f.records)]


def provisional_ids(root: Path, records) -> set[str]:
    """Identifiers of results with an input source that is not yet published after refereeing."""
    path = Path(root) / EXTERNAL_PATH
    status = {}
    if path.exists():
        for src in tomllib.loads(path.read_text(encoding="utf-8")).get("source", []):
            status[src.get("key")] = src.get("review_status")
    out = set()
    for _f, _k, rec in records:
        keys = rec.get("input_sources", [])
        if isinstance(keys, list) and any(status.get(key) in UNSETTLED for key in keys if isinstance(key, str)):
            out.add(rec.get("id"))
    return out


def id_sort_key(rid: str):
    m = ID_RE.fullmatch(rid)
    return (FAMILIES.index(m[1]), int(m[2])) if m else (len(FAMILIES), 0)


def id_ranges(ids) -> str:
    """Compact text for a set of identifiers, such as 'LS 44-50, GF 3 5-9'."""
    by: dict[str, list[int]] = {}
    for rid in ids:
        m = ID_RE.fullmatch(rid)
        if m:
            by.setdefault(m[1], []).append(int(m[2]))
    parts = []
    for fam in FAMILIES:
        nums = sorted(by.get(fam, []))
        runs, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            runs.append(str(nums[i]) if i == j else f"{nums[i]}-{nums[j]}")
            i = j + 1
        if runs:
            parts.append(f"{fam} " + " ".join(runs))
    return ", ".join(parts)


# ---------------------------------------------------------------------------------------------------------
# coverage ledger

def load_ledger(root: Path, path: Path | None, known_ids: set[str]) -> tuple[set[str] | None, list[str]]:
    """The identifiers the ledger requires, or None when there is no ledger, and its problems."""
    ledger = Path(path) if path else Path(root) / LEDGER_PATH
    if not ledger.exists():
        return None, []
    errors = []
    try:
        data = tomllib.loads(ledger.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        return set(), [f"{ledger.name}: unreadable ({exc})"]
    for key in data:
        if key not in ("range", "complete"):
            errors.append(f"{ledger.name}: unknown top-level key {key!r}")
    complete = data.get("complete", False)
    if type(complete) is not bool:
        errors.append(f"{ledger.name}: `complete` must be true or false")
        complete = False
    required: set[str] = set(known_ids) if complete else set()
    covered: set[str] = set()
    for entry in data.get("range", []):
        extra = set(entry) - {"family", "first", "last"}
        fam, first, last = entry.get("family"), entry.get("first"), entry.get("last")
        if extra or fam not in FAMILIES or type(first) is not int or type(last) is not int or not 1 <= first <= last:
            errors.append(f"{ledger.name}: malformed range {entry!r} (need family, first <= last)")
            continue
        for number in range(first, last + 1):
            rid = f"{fam}-{number:02d}"
            if rid not in known_ids:
                errors.append(f"{ledger.name}: {rid} is not a registered identifier")
            elif rid in covered:
                errors.append(f"{ledger.name}: {rid} is covered by two ranges")
            covered.add(rid)
            required.add(rid)
    return required, errors


# ---------------------------------------------------------------------------------------------------------
# the check run by portal.py

def check_root(root: Path = ROOT, *, strict: bool = False, ledger: Path | None = None
               ) -> tuple[list[str], list[str], dict]:
    """(errors, warnings, statistics) for every blurb under `root`; the checks of docs/registry/SCHEMA.md."""
    files = read_registry(root)
    errors: list[str] = []
    warnings: list[str] = []
    for f in files:
        errors.extend(f"{f.path.name}: {p}" for p in f.problems)
    records = all_records(files)
    prov = provisional_ids(root, records)
    seen: dict[str, str] = {}
    texts: dict[str, str] = {}
    for f, k, rec in records:
        rid = rec.get("id", "")
        if not isinstance(rid, str) or not ID_RE.fullmatch(rid):
            errors.append(f"{f.path.name}: malformed identifier {rid!r}")
            continue
        if rid in seen:
            errors.append(f"{rid}: duplicate identifier in {seen[rid]} and {f.path.name}")
        seen[rid] = f.path.name
        errors.extend(f.layout_problems(k))
        if "blurb" in rec:
            for code, message in blurb_problems(
                    rec["blurb"], status=rec.get("status"), provisional=rid in prov, title=rec.get("title"),
                    statement=rec.get("statement"), scope=rec.get("scope")):
                errors.append(f"{rid}: blurb [{code}] {message}")
            if isinstance(rec["blurb"], str):
                key = _flat(rec["blurb"])
                if key in texts and texts[key] != rid:
                    errors.append(f"{rid}: blurb [duplicate] identical to the blurb of {texts[key]}")
                texts.setdefault(key, rid)
    required, ledger_errors = load_ledger(root, ledger, set(seen))
    errors.extend(ledger_errors)
    if strict:
        required = set(seen)
    elif required is None:
        required = set()
        if any("blurb" in rec for _f, _k, rec in records):
            warnings.append("no coverage ledger: blurbs present are validated, none is required "
                            f"(create {LEDGER_PATH} to require ranges)")
    has = {rec.get("id"): "blurb" in rec for _f, _k, rec in records}
    missing = sorted((rid for rid in required if not has.get(rid)), key=id_sort_key)
    if missing:
        errors.append(f"blurb missing for {len(missing)} required results: {id_ranges(missing)}")
    have = sum(1 for _f, _k, rec in records if "blurb" in rec)
    stats = {"results": len(seen), "blurbs": have, "required": len(required), "missing_required": len(missing)}
    return errors, warnings, stats


# ---------------------------------------------------------------------------------------------------------
# keyed JSON patches

def _no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise SchemaError(f"patch has the key {key!r} twice")
        out[key] = value
    return out


def parse_patch(raw: bytes | str) -> dict[str, str]:
    """A patch is one JSON object whose keys are result identifiers and whose values are blurbs."""
    try:
        text = raw.decode("utf-8") if isinstance(raw, bytes) else raw
    except UnicodeDecodeError as exc:
        raise SchemaError(f"patch is not UTF-8 ({exc.reason})") from None
    if text.startswith("\ufeff"):
        raise SchemaError("patch starts with a byte order mark")

    def reject(constant):
        raise SchemaError(f"patch contains the non-JSON constant {constant}")
    try:
        data = json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=reject)
    except json.JSONDecodeError as exc:
        raise SchemaError(f"patch is not valid JSON ({exc})") from None
    if not isinstance(data, dict) or not data:
        raise SchemaError("patch must be a non-empty JSON object keyed by result identifier")
    for key, value in data.items():
        if not ID_RE.fullmatch(key):
            raise SchemaError(f"patch key {key!r} is not a result identifier")
        if not isinstance(value, str):
            raise SchemaError(f"{key}: blurb must be a string, not {type(value).__name__}")
    return data


def dump_patch(patch: dict[str, str]) -> str:
    """Canonical JSON of a patch: identifiers in registry order, one entry per line, UTF-8 left unescaped."""
    keys = sorted(patch, key=id_sort_key)
    body = ",\n".join(f"  {json.dumps(k)}: {json.dumps(patch[k], ensure_ascii=False)}" for k in keys)
    return "{\n" + body + "\n}\n"


def merge_patches(patches: list[dict[str, str]]) -> dict[str, str]:
    merged: dict[str, str] = {}
    for i, patch in enumerate(patches, 1):
        for rid, blurb in patch.items():
            if rid in merged:
                raise SchemaError(f"{rid} appears in patch {i} and in an earlier patch; ranges must be disjoint")
            merged[rid] = blurb
    return merged


class Plan:
    """The outcome of a validated import: new bytes for each touched file and one action per identifier."""

    def __init__(self, directory, files):
        self.directory = directory
        self.originals = {f.path: f.data for f in files}
        self.actions: dict[str, str] = {}
        self.new_bytes: dict[Path, bytes] = {}
        self.before: dict[Path, str] = {}

    def counts(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for action in self.actions.values():
            out[action] = out.get(action, 0) + 1
        return out


def plan_import(root: Path, patch: dict[str, str], *, replace: bool = False) -> Plan:
    """Validate `patch` against the registry under `root` and compute the new files. Writes nothing.

    Every identifier must be registered exactly once. Every blurb must pass `blurb_problems` with the status,
    provisional state, title, statement and scope of its record. An existing, different blurb is an error
    unless `replace`. The result is verified: every touched file parses, differs from the original only in
    the blurb lines of the named records, and has the original bytes once its blurb lines are removed."""
    files = read_registry(root)
    for f in files:
        if f.problems:
            raise SchemaError(f"{f.path.name}: {f.problems[0]}")
    records = all_records(files)
    where: dict[str, tuple[RegistryFile, int]] = {}
    for f, k, rec in records:
        rid = rec.get("id")
        if rid in where:
            raise SchemaError(f"{rid}: duplicate identifier in the registry")
        where[rid] = (f, k)
    unknown = sorted(set(patch) - set(where), key=id_sort_key)
    if unknown:
        raise SchemaError("unknown identifiers: " + ", ".join(unknown))
    prov = provisional_ids(root, records)
    problems = []
    for rid in sorted(patch, key=id_sort_key):
        f, k = where[rid]
        rec = f.records[k]
        for code, message in blurb_problems(patch[rid], status=rec.get("status"), provisional=rid in prov,
                                            title=rec.get("title"), statement=rec.get("statement"),
                                            scope=rec.get("scope")):
            problems.append(f"{rid}: [{code}] {message}")
    norm: dict[str, str] = {}
    for rid in sorted(patch, key=id_sort_key):
        key = _flat(patch[rid])
        if key in norm:
            problems.append(f"{rid}: [duplicate] identical to the blurb of {norm[key]}")
        norm.setdefault(key, rid)
    existing = {_flat(rec["blurb"]): rec["id"] for _f, _k, rec in records if isinstance(rec.get("blurb"), str)}
    for rid in sorted(patch, key=id_sort_key):
        other = existing.get(_flat(patch[rid]))
        if other and other != rid and other not in patch:
            problems.append(f"{rid}: [duplicate] identical to the existing blurb of {other}")
    if problems:
        raise SchemaError("patch rejected, nothing written:\n  " + "\n  ".join(problems))

    plan = Plan(Path(root) / REGISTRY_DIR, files)
    by_file: dict[RegistryFile, dict[int, str]] = {}
    for rid, blurb in patch.items():
        f, k = where[rid]
        by_file.setdefault(f, {})[k] = blurb
        old = f.records[k].get("blurb")
        if old is None:
            plan.actions[rid] = "inserted"
        elif old == blurb:
            plan.actions[rid] = "unchanged"
        elif replace:
            plan.actions[rid] = "replaced"
        else:
            raise SchemaError(f"{rid}: already has a different blurb (use --replace to rewrite it); nothing written")
    for f, edits in by_file.items():
        lines = list(f.lines)
        # bottom-up so earlier header positions stay valid
        for k in sorted(edits, reverse=True):
            rid = f.records[k]["id"]
            if plan.actions[rid] == "unchanged":
                continue
            start, _end = f.span(k)
            if f.layout_problems(k):
                raise SchemaError("; ".join(f.layout_problems(k)))
            line = canonical_line(edits[k])
            if plan.actions[rid] == "inserted":
                lines.insert(start + 3, line)
            else:
                lines[start + 3] = line
        text = f.eol.join(lines)
        data = text.encode("utf-8")
        if data == f.data:
            continue
        new = RegistryFile(f.path, data)
        if new.problems:
            raise SchemaError(f"{f.path.name}: result of the import is invalid ({new.problems[0]})")
        if new.stripped() != f.stripped():
            raise SchemaError(f"{f.path.name}: the import would change more than blurb lines")
        if len(new.records) != len(f.records):
            raise SchemaError(f"{f.path.name}: the import changed the number of records")
        for k, (a, b) in enumerate(zip(f.records, new.records)):
            if {x: y for x, y in a.items() if x != "blurb"} != {x: y for x, y in b.items() if x != "blurb"}:
                raise SchemaError(f"{f.path.name}: record {a.get('id')} changed outside its blurb")
            if new.layout_problems(k):
                raise SchemaError("; ".join(new.layout_problems(k)))
            want = patch.get(a["id"], a.get("blurb"))
            if b.get("blurb") != want:
                raise SchemaError(f"{a['id']}: blurb did not round-trip through TOML")
        plan.new_bytes[f.path] = data
        plan.before[f.path] = hashlib.sha256(f.data).hexdigest()
    return plan


def _stage(stack, path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".reader-", delete=False) as fh:
        tmp = Path(fh.name)
        stack.callback(tmp.unlink, missing_ok=True)
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    return tmp


def _require_bytes(path, expected):
    if path.is_symlink() or path.read_bytes() != expected:
        raise SchemaError(f"{path}: stale plan or concurrent change")


@contextmanager
def _batch(plan):
    """Require an exclusive checkout. Keep rollback copies through the caller's checks."""
    with ExitStack() as stack, ExitStack() as recovery:
        staged, backups = {}, {}
        for path, data in plan.new_bytes.items():
            original = plan.originals[path]
            if hashlib.sha256(original).hexdigest() != plan.before[path]:
                raise SchemaError(f"{path}: inconsistent before hash")
            staged[path] = _stage(stack, path, data)
            backups[path] = _stage(recovery, path, original)
            mode = path.stat().st_mode & 0o777
            staged[path].chmod(mode)
            backups[path].chmod(mode)

        if set(plan.directory.glob("*.toml")) != plan.originals.keys():
            raise SchemaError("stale plan: registry file list changed")
        for path, original in plan.originals.items():
            _require_bytes(path, original)
        written = []
        try:
            for path, tmp in staged.items():
                _require_bytes(path, plan.originals[path])
                # An interrupt can arrive just after the rename.
                written.append(path)
                os.replace(tmp, path)
            yield
        except BaseException as cause:
            # If rollback is itself interrupted, keep all unused backup files.
            # In particular the outer context must not unlink them on unwinding.
            retained = recovery.pop_all()
            failures = []
            for path in reversed(written):
                try:
                    if not path.is_symlink() and path.read_bytes() == plan.originals[path]:
                        continue
                    _require_bytes(path, plan.new_bytes[path])
                    os.replace(backups[path], path)
                    _require_bytes(path, plan.originals[path])
                except (OSError, SchemaError) as exc:
                    failures.append(f"{path}: {exc}")
            if failures:
                kept = ", ".join(str(p) for p in backups.values() if p.exists())
                raise SchemaError("rollback incomplete, recover from snapshot: " + ", ".join(failures)
                                  + "; retained backups: " + (kept or "none")) from cause
            retained.close()
            raise


def write_plan(plan: Plan) -> None:
    with _batch(plan):
        pass


@contextmanager
def _output(root, name, text):
    """Yield a create-only publisher. Stage before mutation so a failed publish can roll back."""
    if name is None:
        yield lambda: None
        return
    path = Path(name)
    path = path.parent.resolve(strict=True) / path.name
    if (path.is_relative_to((root / REGISTRY_DIR).resolve())
            or path in {(root / LEDGER_PATH).resolve(), (root / EXTERNAL_PATH).resolve()}
            or os.path.lexists(path) or (os.name == "nt" and ":" in path.name)):
        raise SchemaError(f"{path}: choose a new output file outside the registry and its inputs")
    with ExitStack() as stack:
        tmp = _stage(stack, path, text.encode("utf-8"))
        yield lambda: os.link(tmp, path)


def export_blurbs(root: Path = ROOT) -> dict[str, str]:
    return {rec["id"]: rec["blurb"] for _f, _k, rec in all_records(read_registry(root))
            if isinstance(rec.get("blurb"), str)}


# ---------------------------------------------------------------------------------------------------------
# unchanged identifiers and records

def record_digest(rec: dict) -> str:
    body = {k: v for k, v in rec.items() if k not in ("blurb", "_file")}
    return hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                          .encode("utf-8")).hexdigest()


def fingerprint_rows(root: Path = ROOT) -> list[tuple[str, str, str]]:
    """(id, status, digest of every field except `blurb`) in registry file order."""
    return [(rec["id"], rec.get("status", ""), record_digest(rec)) for _f, _k, rec in all_records(read_registry(root))]


def fingerprint_text(rows) -> str:
    return "# id\tstatus\tsha256 of the record without its blurb\n" + "".join(f"{a}\t{b}\t{c}\n" for a, b, c in rows)


def fingerprint_check(root: Path, baseline: str, allow: set[str] = frozenset()) -> list[str]:
    """Problems relative to a baseline: a lost, reordered, restatused or (unless allowed) changed record."""
    base = [line.split("\t") for line in baseline.splitlines() if line and not line.startswith("#")]
    if not base or any(len(r) != 3 for r in base):
        return ["baseline is empty or malformed"]
    now = fingerprint_rows(root)
    now_by = {r[0]: r for r in now}
    errors = []
    order = [r[0] for r in now]
    last = -1
    for rid, status, digest in base:
        if rid not in now_by:
            errors.append(f"{rid}: identifier is missing")
            continue
        position = order.index(rid)
        if position < last:
            errors.append(f"{rid}: moved before an earlier baseline identifier")
        last = max(last, position)
        _rid, status_now, digest_now = now_by[rid]
        if status_now != status:
            errors.append(f"{rid}: status changed from {status!r} to {status_now!r}")
        elif digest_now != digest and rid not in allow:
            errors.append(f"{rid}: record changed outside its blurb")
    dup = len(order) - len(set(order))
    if dup:
        errors.append(f"{dup} duplicate identifiers")
    return errors


# ---------------------------------------------------------------------------------------------------------
# command line

def _emit(text: str = "") -> None:
    sys.stdout.write(text + "\n")


def cmd_check(args) -> int:
    errors, warnings, stats = check_root(Path(args.root), strict=args.strict, ledger=args.ledger)
    for w in warnings:
        _emit(f"warning: {w}")
    for e in errors:
        _emit(f"error: {e}")
    _emit(f"blurbs: {stats['blurbs']} of {stats['results']} results, {stats['required']} required, "
          f"{stats['missing_required']} required missing, {len(errors)} errors")
    return 1 if errors else 0


def cmd_import(args) -> int:
    patch = parse_patch(Path(args.patch).read_bytes())
    plan = plan_import(Path(args.root), patch, replace=args.replace)
    counts = plan.counts()
    report = {"patch_entries": len(patch), "actions": counts, "files": {},
              "mode": "write" if args.write else "dry run"}
    for path, data in sorted(plan.new_bytes.items()):
        report["files"][path.name] = {"sha256_before": plan.before[path], "sha256_after": hashlib.sha256(data).hexdigest()}
    text = json.dumps(report, indent=1)
    root = Path(args.root)
    with _output(root, args.report, text + "\n") as publish:
        if args.write:
            with _batch(plan):
                errors, _warnings, _stats = check_root(root)
                if errors:
                    raise SchemaError("registry check fails after the import:\n  " + "\n  ".join(errors[:20]))
                publish()
        else:
            publish()
    _emit(text)
    return 0


def cmd_export(args) -> int:
    blurbs = export_blurbs(Path(args.root))
    text = dump_patch(blurbs) if blurbs else "{}\n"
    if args.out:
        with _output(Path(args.root), args.out, text) as publish:
            publish()
    else:
        sys.stdout.write(text)
    return 0


def cmd_merge(args) -> int:
    merged = merge_patches([parse_patch(Path(p).read_bytes()) for p in args.patches])
    with _output(Path(args.root), args.out, dump_patch(merged)) as publish:
        publish()
    _emit(f"merged {len(args.patches)} patches, {len(merged)} identifiers: {id_ranges(merged)}")
    return 0


def cmd_missing(args) -> int:
    records = all_records(read_registry(Path(args.root)))
    missing = [rec["id"] for _f, _k, rec in records if "blurb" not in rec]
    _emit(f"{len(missing)} of {len(records)} results have no blurb")
    if missing:
        _emit(id_ranges(missing))
    return 0


def cmd_fingerprint(args) -> int:
    root = Path(args.root)
    if args.write:
        rows = fingerprint_rows(root)
        with _output(root, args.write, fingerprint_text(rows)) as publish:
            publish()
        _emit(f"wrote {len(rows)} rows")
        return 0
    errors = fingerprint_check(root, Path(args.check).read_text(encoding="utf-8"), set(args.allow))
    for e in errors:
        _emit(f"error: {e}")
    _emit(f"fingerprint: {len(errors)} problems")
    return 1 if errors else 0


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(ROOT), help="repository root (default: this checkout)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--strict", action="store_true", help="every result must have a blurb")
    c.add_argument("--ledger", type=Path)
    i = sub.add_parser("import")
    i.add_argument("patch")
    i.add_argument("--replace", action="store_true", help="rewrite an existing, different blurb")
    i.add_argument("--write", action="store_true", help="write the files (default: dry run)")
    i.add_argument("--report")
    e = sub.add_parser("export")
    e.add_argument("--out")
    m = sub.add_parser("merge")
    m.add_argument("patches", nargs="+")
    m.add_argument("--out", required=True)
    sub.add_parser("missing")
    f = sub.add_parser("fingerprint")
    g = f.add_mutually_exclusive_group(required=True)
    g.add_argument("--write")
    g.add_argument("--check")
    f.add_argument("--allow", nargs="*", default=[], help="identifiers whose record may differ from the baseline")
    args = ap.parse_args(argv)
    try:
        return {"check": cmd_check, "import": cmd_import, "export": cmd_export, "merge": cmd_merge,
                "missing": cmd_missing, "fingerprint": cmd_fingerprint}[args.cmd](args)
    except (SchemaError, OSError) as exc:
        _emit(f"error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
