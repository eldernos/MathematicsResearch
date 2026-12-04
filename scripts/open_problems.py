#!/usr/bin/env python3
"""Load, validate and summarize the external open-problems registry.

    python3 scripts/open_problems.py check          # validate docs/benchmarks/open-problems.toml
    python3 scripts/open_problems.py summary        # counts by project status and domain
    python3 scripts/open_problems.py markdown       # print a Markdown overview of the registry

The registry (``docs/benchmarks/open-problems.toml``, format in ``docs/benchmarks/OP-SCHEMA.md``) records problems that
are documented outside this repository, with the project status of each one kept apart from what the repository has
proved. ``scripts/portal.py check`` runs ``check_into`` so that the registry is validated with the benchmark roster, the
result registry and the barrier atlas. ``scripts/site.py`` renders the registry at ``/open-problems/``.

The module reads only repository files that are public. It never reads the roster files for editing: the 50-constant
roster and the 27 arithmetic families are loaded read-only to resolve identifiers.

Nothing here is a claim about the mathematics. A status changes only when a registered result or a named published
theorem warrants it; a finite computation, a conditional theorem, a heuristic or a cross-model review does not.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys
import tomllib
from collections import Counter
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = "docs/benchmarks/open-problems.toml"
SCHEMA_FILE = "docs/benchmarks/OP-SCHEMA.md"
BC_FILE = "docs/benchmarks/classical-constants.toml"
BF_FILE = "docs/benchmarks/arithmetic-families.toml"
BARRIER_FILE = "docs/atlas/barriers.toml"
MANIFEST_FILE = "papers/manifest.toml"
CANDIDATES_FILE = "papers/CANDIDATES.md"
REGISTRY_DIR = "docs/registry"

SCHEMA_VERSION = 1
ID_PREFIX = "EOP"
ID_RE = re.compile(r"EOP-[0-9]{2,}")

# The permanent status vocabulary, weakest claim first.
STATUS = (
    "Open",
    "Partially resolved",
    "Conditional",
    "Internal analogue only",
    "Resolved with formal proof",
    "Resolved in written proof",
)
STATUS_HELP = {
    "Open": "Neither a published theorem nor a registered result decides the problem as stated.",
    "Partially resolved": "A named published theorem or registered result decides a proper part, and the remaining part is stated.",
    "Conditional": "The problem is decided only under a stated hypothesis that is itself unproved.",
    "Internal analogue only": "The problem as stated is undecided; the repository proves only an analogue, a variant or a weaker property.",
    "Resolved with formal proof": "A kernel-checked or otherwise formally verified proof of the exact statement exists.",
    "Resolved in written proof": "A complete written proof of the exact statement exists, without formal verification.",
}
STATUS_SLUG = {s: s.lower().replace(" ", "-") for s in STATUS}
# Evidence labels of the repository, strongest first (docs/benchmarks/SCHEMA.md and portal.py).
EVIDENCE = (
    "Kernel-verified",
    "Lean-supported paper proof",
    "Paper proof",
    "Finite certificate",
    "Conditional",
    "External input",
    "Open",
)
# Registry status -> evidence label of that registry entry.
REGISTRY_EVIDENCE = {
    "lean": "Kernel-verified",
    "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof",
    "computation": "Finite certificate",
}
EVIDENCE_RANK = {label: i for i, label in enumerate(REGISTRY_EVIDENCE.values())}
# Registry statuses and evidence labels that count as a proof of a decided part (a finite computation does not).
REGISTRY_PROOF = ("lean", "lean+paper", "paper")
PROOF_EVIDENCE = ("Kernel-verified", "Lean-supported paper proof", "Paper proof")
DOMAINS = {
    "classical_constants": "Classical constants",
    "stoneham": "Stoneham numbers",
    "lambert": "Lambert series and divisibility chains",
    "irrationality": "Irrationality and Ahmes series",
    "power_digits": "Digits of integer powers",
    "continued_fractions": "Continued fractions and bounded type",
    "digit_occurrence": "Digit occurrence and Cantor sets",
}
FIELDS = (
    "id", "title", "domain", "statement", "tracker_status", "project_status", "status_basis", "resolved_part",
    "open_part", "internal_progress", "internal_evidence", "sources", "links", "tracker_ids", "formal_conjectures",
    "status_checked", "bc_ids", "bf_ids", "registry_ids", "barrier_ids", "manuscripts", "notes",
)
STRING_FIELDS = (
    "id", "title", "domain", "statement", "tracker_status", "project_status", "status_basis", "resolved_part",
    "open_part", "internal_progress", "internal_evidence", "formal_conjectures", "status_checked",
)
LIST_FIELDS = ("sources", "tracker_ids", "bc_ids", "bf_ids", "registry_ids", "barrier_ids", "manuscripts", "notes")
REQUIRED_NONEMPTY = ("title", "statement", "tracker_status", "status_basis", "internal_progress", "status_checked")
LINK_KEYS = ("label", "url")
# Public hosts only. A link target is a published paper, a tracker, a formal-statement library or this repository.
LINK_HOSTS = {"arxiv.org", "www.erdosproblems.com", "erdosproblems.com", "doi.org", "github.com"}
TRACKER_HOSTS = {"www.erdosproblems.com", "erdosproblems.com"}
# GitHub links are checked on whole path segments: owner and repository must match exactly.
GITHUB_REPOS = {("google-deepmind", "formal-conjectures"), ("eldernos", "MathematicsResearch")}
FORMAL_CONJECTURES_REPO = ("google-deepmind", "formal-conjectures")
# Explicit pinned allowlist of third-party GitHub pages that a card cites as provenance: the exact path, nothing else.
GITHUB_PINNED_PATHS = frozenset({
    # Sude, reciprocal Fermat constant: the v1.0.0 release (8 September 2026) and its pinned source commit (W1-HJ Section 4).
    "/CaptainSude/reciprocal-Fermat-constant-Nonnormal/releases/tag/v1.0.0",
    "/CaptainSude/reciprocal-Fermat-constant-Nonnormal/tree/334679abee4f13d0b9e3761e221fc0df60b3fd62",
})
# Notes must be public proof or audit material: tracked repository files under these directories.
NOTE_DIRS = ("notes/", "docs/", "papers/")
NOTE_SUFFIXES = (".md", ".tex", ".toml", ".txt")
FC_RE = re.compile(r"FormalConjectures/ErdosProblems/[0-9]+\.lean")
# The same hygiene as docs/benchmarks/SCHEMA.md: plain Unicode text, no TeX, Markdown or table markup.
BAD_CHAR_RE = re.compile(r"[\\$*`|]")
YEAR_RE = re.compile(r"\b(?:1[5-9]|20)[0-9]{2}\b")
# Nothing private may appear in the public registry or in the pages built from it.
PRIVATE_PATTERNS = (
    re.compile(r"(?<![\w.~%-])/home/", re.I),
    re.compile(r"NormalitySearch", re.I),
    re.compile(r"\.sqlite3?\b", re.I),
    re.compile(r"\.db\b(?!\w)", re.I),
    re.compile(r"\bhail\b", re.I),
    re.compile(r"\b(?:localhost|127\.0\.0\.1|0\.0\.0\.0)\b", re.I),
    re.compile(r"\[::1\]"),
    re.compile(r"(?<![\w.])8764(?!\w|\.\d)"),
    re.compile(r"\b(?:ssh|scp)\s+\S+@", re.I),
    re.compile(r"[A-Za-z]:[\\/]Users[\\/]", re.I),
    re.compile(r"\bC:/", re.I),
    re.compile(r"MathematicsResearch-arithmetic-engine", re.I),
    re.compile(r"\bengine[-_ ]?dump\b", re.I),
    # A synthetic JSON engine run record: quoted run, job, certificate or worker keys, raw or HTML-escaped.
    re.compile(r"(?:\"|&quot;|&#34;|&#x22;)(?:run_id|job_id|certificate_id|worker_id|engine_run|run_report|db_path|sqlite_path)"
               r"(?:\"|&quot;|&#34;|&#x22;)\s*:", re.I),
    re.compile(r"\{\s*(?:\"|&quot;|&#34;|&#x22;)engine(?:\"|&quot;|&#34;|&#x22;)\s*:", re.I),
)
INLINE_ID_RE = re.compile(r"\b(?:BC|BF|BA|EOP)-[0-9]{2,3}\b|\b(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-(?:[0-9]{2}|[1-9][0-9]{2,})\b")
REGISTRY_ID_RE = re.compile(r"(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-(?:[0-9]{2}|[1-9][0-9]{2,})")


def private_leaks(text: str) -> list[str]:
    """Substrings of ``text`` that look like a private path, host, database or loopback address."""
    return [m.group(0) for pat in PRIVATE_PATTERNS for m in pat.finditer(text)]


# Attribution: a decided part must name a published source of the entry, by an author and the year of that source.
_INITIALS_RE = re.compile(r"(?:[A-ZÀ-Ž]\.)+(?:-[A-ZÀ-Ž]\.)*")
_NAME_PARTICLES = {"and", "de", "van", "von", "der"}


def source_keys(sources: list[str]) -> list[tuple[set[str], set[str]]]:
    """For each source, the author surnames (text before the first comma, initials dropped) and its years."""
    keys = []
    for s in sources:
        authors = s.split(",", 1)[0]
        names = {w for w in authors.split() if not _INITIALS_RE.fullmatch(w) and w.lower() not in _NAME_PARTICLES}
        keys.append((names, set(YEAR_RE.findall(s))))
    return keys


def attributes_source(text: str, sources: list[str]) -> bool:
    """True when ``text`` names an author and the year of one source listed in ``sources``."""
    return any(names and years and any(n in text for n in names) and any(y in text for y in years)
               for names, years in source_keys(sources))


def parse_url(url):
    """``urlparse`` and the port, or ``None`` for a malformed URL (a bad port raises ValueError)."""
    try:
        u = urlparse(url)
        u.port  # noqa: B018 - raises ValueError on a malformed port
        return u
    except (ValueError, AttributeError, TypeError):
        return None


def tracker_numbers(tracker_ids: list[str]) -> set[str]:
    return {t.rsplit("#", 1)[1] for t in tracker_ids if t.startswith("Erdős Problems #") and t.rsplit("#", 1)[1].isdigit()}


def link_problem(url: str, numbers: set[str]) -> str | None:
    """The reason a provenance link is not acceptable, or ``None``. ``numbers`` are the entry's Erdős tracker numbers."""
    u = parse_url(url)
    if u is None:
        return "is not a well-formed URL"
    if u.scheme != "https" or u.hostname not in LINK_HOSTS or u.username or u.password or u.port or u.query:
        return "is not an https link to a permitted public host without credentials, port or query"
    segs = u.path.split("/")[1:]
    if segs and segs[-1] == "":
        segs = segs[:-1]
    if not segs or any(s in ("", ".", "..") for s in segs):
        return "has an empty or relative path segment"
    if u.hostname == "github.com":
        if "/" + "/".join(segs) in GITHUB_PINNED_PATHS:
            return None
        if len(segs) < 2 or (segs[0], segs[1]) not in GITHUB_REPOS:
            return "is outside the permitted repositories and the pinned allowlist"
        if (segs[0], segs[1]) == FORMAL_CONJECTURES_REPO and "ErdosProblems" in segs:
            m = re.fullmatch(r"([0-9]+)\.lean", segs[-1])
            if segs[-2] != "ErdosProblems" or not m or m.group(1) not in numbers:
                return "names a Formal Conjectures Erdős file that does not match the entry's tracker identifiers"
    elif u.hostname in TRACKER_HOSTS:
        if len(segs) != 1 or not segs[0].isdigit() or segs[0] not in numbers:
            return "is not the tracker page of a problem listed in tracker_ids"
    elif u.hostname == "doi.org":
        if not segs[0].startswith("10."):
            return "is not a DOI path"
    elif u.hostname == "arxiv.org":
        if len(segs) < 2 or segs[0] not in ("abs", "pdf"):
            return "is not an arXiv abstract or PDF path"
    return None


def note_problem(path: str, root: pathlib.Path, tracked: set[str] | None) -> str | None:
    """The reason a ``notes`` entry is not public proof or audit material, or ``None``."""
    parts = path.split("/")
    if (not path.startswith(NOTE_DIRS) or "\\" in path or any(p in ("", ".", "..") or p.startswith(".") for p in parts)
            or not path.endswith(NOTE_SUFFIXES)):
        return f"note {path} is not a public path under {', '.join(NOTE_DIRS)} with a Markdown, TeX, TOML or text suffix"
    if not (root / path).is_file():
        return f"note {path} does not exist"
    if tracked is not None and path not in tracked:
        return f"note {path} is not tracked by git"
    return None


# ---------------------------------------------------------------------------
# loading

def load(root: pathlib.Path = ROOT) -> dict:
    return tomllib.loads((root / FILE).read_text(encoding="utf-8"))


def _toml(root, rel):
    path = root / rel
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def tracked_files(root: pathlib.Path) -> set[str] | None:
    """The git-tracked files below ``root`` (posix paths), or ``None`` when git or the repository is unavailable."""
    try:
        run = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if run.returncode != 0:
        return None
    return {p for p in run.stdout.decode("utf-8", "replace").split("\0") if p}


def load_context(root: pathlib.Path = ROOT, registry_status: dict | None = None) -> dict:
    """The identifier universes that the registry may link to.

    ``registry_status`` maps a registered result identifier to its status; ``scripts/portal.py`` passes the one it
    has already loaded. Otherwise the registry files are read here. The roster files are only read.
    """
    if registry_status is None:
        registry_status = {}
        for path in sorted((root / REGISTRY_DIR).glob("*.toml")):
            for r in tomllib.loads(path.read_text(encoding="utf-8")).get("result", []):
                registry_status[r["id"]] = r["status"]
    manifest = _toml(root, MANIFEST_FILE)
    candidates = (root / CANDIDATES_FILE).read_text(encoding="utf-8") if (root / CANDIDATES_FILE).is_file() else ""
    return {
        "root": root,
        "bc": {e["id"] for e in _toml(root, BC_FILE).get("constant", [])},
        "bf": {e["id"] for e in _toml(root, BF_FILE).get("family", [])},
        "barriers": {e["id"] for e in _toml(root, BARRIER_FILE).get("barrier", [])},
        "registry": dict(registry_status),
        "manifest_dirs": {p["dir"] for p in manifest.get("paper", [])},
        "candidates_text": candidates,
        "tracked": tracked_files(root),
    }


# ---------------------------------------------------------------------------
# validation

def validate(data: dict, ctx: dict | None = None) -> list[str]:
    """All mechanical checks of docs/benchmarks/OP-SCHEMA.md. Returns the list of error messages."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{FILE}: the registry is not a TOML table"]
    if ctx is None:
        ctx = load_context()
    root = ctx["root"]
    meta = data.get("meta")
    if (set(data) != {"meta", "problem"} or not isinstance(meta, dict)
            or set(meta) != {"schema_version", "status_as_of", "id_prefix"}
            or meta.get("schema_version") != SCHEMA_VERSION or meta.get("id_prefix") != ID_PREFIX
            or not isinstance(meta.get("status_as_of"), str) or not meta["status_as_of"].strip()):
        errors.append(f"{FILE}: invalid [meta] or top-level keys")
    if isinstance(meta, dict):
        # The metadata is public too: it is rendered on the page, so it gets the same text and privacy scan.
        for k, v in meta.items():
            if isinstance(v, str):
                if BAD_CHAR_RE.search(v):
                    errors.append(f"{FILE}: forbidden character (backslash, dollar, asterisk, backtick or bar) in meta.{k}")
                for leak in private_leaks(v):
                    errors.append(f"{FILE}: private path, host or address {leak!r} in meta.{k}")
    problems = data.get("problem", [])
    if not isinstance(problems, list) or not problems:
        return errors + [f"{FILE}: no [[problem]] entries"]
    seen_titles: set[str] = set()
    known_ids = {e["id"] for e in problems if isinstance(e, dict) and isinstance(e.get("id"), str)}

    def strings_of(e):
        for k in FIELDS:
            v = e.get(k)
            if isinstance(v, str):
                yield k, v
            elif isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        yield k, x
                    elif isinstance(x, dict):
                        for kk, vv in x.items():
                            if isinstance(vv, str):
                                yield f"{k}.{kk}", vv

    for i, e in enumerate(problems, 1):
        if not isinstance(e, dict):
            errors.append(f"{FILE}: problem {i} is not a table")
            continue
        eid = e.get("id", "?")
        where = f"{FILE}:{eid}"
        if eid != f"{ID_PREFIX}-{i:02d}":
            errors.append(f"{where}: expected id {ID_PREFIX}-{i:02d} (identifiers are permanent and consecutive)")
        if set(e) != set(FIELDS):
            errors.append(f"{where}: field mismatch {sorted(set(e) ^ set(FIELDS))}")
            continue
        types_ok = True
        for k in STRING_FIELDS:
            if not isinstance(e[k], str):
                errors.append(f"{where}: {k} must be a string")
                types_ok = False
        for k in LIST_FIELDS:
            if not isinstance(e[k], list) or not all(isinstance(x, str) for x in e[k]):
                errors.append(f"{where}: {k} must be a list of strings")
                types_ok = False
        if not isinstance(e["links"], list) or not all(isinstance(x, dict) for x in e["links"]):
            errors.append(f"{where}: links must be a list of inline tables")
            types_ok = False
        if not types_ok:
            continue
        for k, s in strings_of(e):
            if BAD_CHAR_RE.search(s):
                errors.append(f"{where}: forbidden character (backslash, dollar, asterisk, backtick or bar) in {k}")
            for leak in private_leaks(s):
                errors.append(f"{where}: private path, host or address {leak!r} in {k}")
            for tok in INLINE_ID_RE.findall(s):
                if tok.startswith("BC-") and tok not in ctx["bc"]:
                    errors.append(f"{where}: unknown inline constant id {tok} in {k}")
                elif tok.startswith("BF-") and tok not in ctx["bf"]:
                    errors.append(f"{where}: unknown inline family id {tok} in {k}")
                elif tok.startswith("BA-") and tok not in ctx["barriers"]:
                    errors.append(f"{where}: unknown inline barrier id {tok} in {k}")
                elif tok.startswith("EOP-") and tok not in known_ids:
                    errors.append(f"{where}: unknown inline problem id {tok} in {k}")
                elif REGISTRY_ID_RE.fullmatch(tok) and tok not in ctx["registry"]:
                    errors.append(f"{where}: unknown inline registry id {tok} in {k}")
        for k in REQUIRED_NONEMPTY:
            if not e[k].strip():
                errors.append(f"{where}: empty {k}")
        if e["title"] in seen_titles:
            errors.append(f"{where}: duplicate title {e['title']!r}")
        seen_titles.add(e["title"])
        status, evidence = e["project_status"], e["internal_evidence"]
        if e["domain"] not in DOMAINS:
            errors.append(f"{where}: unknown domain {e['domain']!r}")
        if status not in STATUS:
            errors.append(f"{where}: invalid project_status {status!r}")
        if evidence not in EVIDENCE:
            errors.append(f"{where}: invalid internal_evidence {evidence!r}")
        if e["formal_conjectures"] and not FC_RE.fullmatch(e["formal_conjectures"]):
            errors.append(f"{where}: formal_conjectures must be empty or FormalConjectures/ErdosProblems/N.lean")
        if not all(t.strip() for t in e["tracker_ids"]):
            errors.append(f"{where}: empty tracker id")
        erdos = [t for t in e["tracker_ids"] if t.startswith("Erdős Problems #")]
        numbers = tracker_numbers(e["tracker_ids"])
        valid_links = []
        for lk in e["links"]:
            if set(lk) != set(LINK_KEYS) or not all(isinstance(lk[k], str) and lk[k].strip() for k in LINK_KEYS):
                errors.append(f"{where}: each link needs the string keys label and url")
                continue
            valid_links.append(lk)
            problem = link_problem(lk["url"], numbers)
            if problem:
                errors.append(f"{where}: link {lk['url']} {problem}")
        # Source hierarchy: a primary published source with a year, then an external tracker where one exists.
        if not e["sources"]:
            errors.append(f"{where}: sources must name at least one primary published source")
        for s in e["sources"]:
            if not YEAR_RE.search(s):
                errors.append(f"{where}: source without a four-digit year: {s[:50]}")
        for t in erdos:
            number = t.rsplit("#", 1)[1]
            found = False
            for lk in valid_links:
                u = parse_url(lk["url"])
                if (u is not None and u.scheme == "https" and u.hostname in TRACKER_HOSTS
                        and u.path.rstrip("/") == "/" + number):
                    found = True
            if not number.isdigit() or not found:
                errors.append(f"{where}: tracker id {t!r} needs a matching erdosproblems.com link")
        if e["formal_conjectures"] and not erdos:
            errors.append(f"{where}: formal_conjectures names an Erdős problems file but tracker_ids lists none")
        elif e["formal_conjectures"] and FC_RE.fullmatch(e["formal_conjectures"]):
            fc_number = e["formal_conjectures"].rsplit("/", 1)[1][:-len(".lean")]
            if fc_number not in numbers:
                errors.append(f"{where}: formal_conjectures problem number {fc_number} does not match tracker_ids")
        # Cross-links must resolve.
        for rid in e["bc_ids"]:
            if rid not in ctx["bc"]:
                errors.append(f"{where}: unknown constant {rid}")
        for rid in e["bf_ids"]:
            if rid not in ctx["bf"]:
                errors.append(f"{where}: unknown family {rid}")
        linked_status = []
        for rid in e["registry_ids"]:
            if rid not in ctx["registry"]:
                errors.append(f"{where}: unknown registry id {rid}")
            elif ctx["registry"][rid] in ("withdrawn", "pending"):
                errors.append(f"{where}: registry id {rid} has disallowed status {ctx['registry'][rid]}")
            else:
                linked_status.append(ctx["registry"][rid])
        for rid in e["barrier_ids"]:
            if rid not in ctx["barriers"]:
                errors.append(f"{where}: unknown barrier {rid}")
        for name in e["manuscripts"]:
            if "/" in name or "\\" in name or name.startswith(".") or not (root / "papers" / name).is_dir():
                errors.append(f"{where}: manuscript directory papers/{name} does not exist")
            elif name not in ctx["manifest_dirs"] and f"{name}/" not in ctx["candidates_text"]:
                errors.append(f"{where}: manuscript {name} is in neither {MANIFEST_FILE} nor {CANDIDATES_FILE}")
        for path in e["notes"]:
            problem = note_problem(path, root, ctx.get("tracked"))
            if problem:
                errors.append(f"{where}: {problem}")
        for k in LIST_FIELDS:
            if len(set(e[k])) != len(e[k]):
                errors.append(f"{where}: duplicate entry in {k}")
        # Status rules. An analogue is never promoted to a resolution.
        if status not in STATUS or evidence not in EVIDENCE:
            continue
        if linked_status:
            ranks = [EVIDENCE_RANK[REGISTRY_EVIDENCE[s]] for s in linked_status if s in REGISTRY_EVIDENCE]
            strongest = min(ranks) if ranks else None
        else:
            strongest = None
        if evidence in EVIDENCE_RANK:
            if strongest is None or EVIDENCE_RANK[evidence] < strongest:
                errors.append(f"{where}: internal_evidence {evidence!r} is stronger than every linked registry entry")
        if status in ("Partially resolved", "Conditional", "Internal analogue only", "Open") and not e["open_part"].strip():
            errors.append(f"{where}: project_status {status!r} requires a nonempty open_part")
        if status == "Partially resolved":
            if not e["resolved_part"].strip():
                errors.append(f"{where}: Partially resolved requires a nonempty resolved_part")
        if status == "Conditional":
            if "if " not in e["status_basis"].lower() and "assum" not in e["status_basis"].lower() \
                    and "hypothes" not in e["status_basis"].lower():
                errors.append(f"{where}: Conditional requires a status_basis that states the hypothesis")
            if evidence not in ("Conditional", "External input"):
                errors.append(f"{where}: Conditional problems carry internal_evidence Conditional or External input")
            if e["resolved_part"].strip():
                errors.append(f"{where}: Conditional has an empty resolved_part (a conditional theorem decides nothing)")
        if status == "Internal analogue only":
            if evidence in ("Open", "External input") or not e["registry_ids"]:
                errors.append(f"{where}: Internal analogue only requires registry_ids and an internal_evidence "
                              "that is a repository evidence label")
            if e["resolved_part"].strip():
                errors.append(f"{where}: Internal analogue only has an empty resolved_part")
        if status == "Open" and e["resolved_part"].strip():
            errors.append(f"{where}: Open has an empty resolved_part")
        if status == "Partially resolved" or status.startswith("Resolved"):
            # A decided part needs a named, scoped source: a registered proof-level result that the decided part cites,
            # carried by a proof-level evidence label, or a published source of this entry named by author and year.
            # A bare year or a finite certificate never suffices. Whether the cited result proves the claim is a
            # mathematical review, which no mechanical check replaces.
            decided = e["resolved_part"]
            if not decided.strip():
                if status.startswith("Resolved"):
                    errors.append(f"{where}: {status} requires a nonempty resolved_part stating the exact decided claim")
            cited = [rid for rid in e["registry_ids"] if rid in decided and ctx["registry"].get(rid) in REGISTRY_PROOF]
            cited_lean = [rid for rid in cited if ctx["registry"][rid] == "lean"]
            registry_ok = evidence in PROOF_EVIDENCE and bool(cited)
            external_ok = attributes_source(decided, e["sources"])
            if status == "Resolved with formal proof":
                if not (evidence == "Kernel-verified" and cited_lean):
                    errors.append(f"{where}: {status} requires Kernel-verified internal_evidence and a linked lean registry "
                                  "result cited in resolved_part; External input alone does not establish it")
            elif not (registry_ok or external_ok):
                errors.append(f"{where}: the decided part of a {status} entry must cite a linked registry result at a "
                              "proof level with a proof-level internal_evidence, or name a source of this entry by author "
                              "and year in resolved_part; a bare year or a finite certificate does not suffice")
        if status.startswith("Resolved"):
            if e["open_part"].strip():
                errors.append(f"{where}: {status} has an empty open_part")
            allowed = ("Kernel-verified",) if status == "Resolved with formal proof" else \
                ("Kernel-verified", "Lean-supported paper proof", "Paper proof", "External input")
            if evidence not in allowed:
                errors.append(f"{where}: {status} requires internal_evidence in {', '.join(allowed)}")
    return errors


def check_into(errors: list[str], registry_status: dict | None = None, root: pathlib.Path = ROOT,
               data: dict | None = None) -> None:
    """Append every problem of the registry to ``errors`` (used by ``scripts/portal.py check``).

    The registry file is mandatory: a missing or malformed file is an error, never a silent skip.
    """
    if data is None:
        if not (root / FILE).is_file():
            errors.append(f"{FILE}: the external open-problems registry is missing (it is required)")
            return
        try:
            data = load(root)
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            errors.append(f"{FILE}: cannot be read as TOML: {exc}")
            return
    try:
        ctx = load_context(root, registry_status)
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError, KeyError, TypeError) as exc:
        errors.append(f"{FILE}: cannot load the identifier universes: {exc!r}")
        return
    errors.extend(validate(data, ctx))


# ---------------------------------------------------------------------------
# summaries and rendering

def summary(data: dict) -> dict:
    """Counts by project status (in vocabulary order) and by domain."""
    problems = data["problem"]
    by_status = Counter(e["project_status"] for e in problems)
    by_domain = Counter(e["domain"] for e in problems)
    return {
        "total": len(problems),
        "by_status": {s: by_status.get(s, 0) for s in STATUS},
        "by_domain": {d: by_domain.get(d, 0) for d in DOMAINS},
    }


def markdown(data: dict) -> str:
    """A plain Markdown overview of the registry: one table, then one paragraph per problem."""
    s = summary(data)
    lines = [f"# External open problems registry ({s['total']} problems)", "",
             "Status is the project status: what published theorems and registered results establish. "
             "Cross-provider AI review is not independent human peer review.", "",
             "| ID | Problem | Status | Domain |", "| --- | --- | --- | --- |"]
    for e in data["problem"]:
        lines.append(f"| {e['id']} | {e['title']} | {e['project_status']} | {DOMAINS[e['domain']]} |")
    for e in data["problem"]:
        lines += ["", f"## {e['id']} {e['title']}", "", e["statement"], "",
                  f"- Project status: {e['project_status']}. {e['status_basis']}",
                  f"- Tracker or source status: {e['tracker_status']}",
                  f"- Repository progress ({e['internal_evidence']}): {e['internal_progress']}"]
        if e["open_part"]:
            lines.append(f"- Remaining open: {e['open_part']}")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("check", "summary", "markdown"))
    args = ap.parse_args(argv)
    data = load()
    if args.cmd == "check":
        errors = validate(data)
        for e in errors:
            print(f"error: {e}")
        if errors:
            return 1
        print(f"{FILE}: {len(data['problem'])} problems verified.")
        return 0
    if args.cmd == "summary":
        s = summary(data)
        print(f"{s['total']} problems")
        for k, v in s["by_status"].items():
            print(f"  {k}: {v}")
        for k, v in s["by_domain"].items():
            print(f"  [{k}] {v}")
        return 0
    sys.stdout.reconfigure(encoding="utf-8")
    print(markdown(data), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
