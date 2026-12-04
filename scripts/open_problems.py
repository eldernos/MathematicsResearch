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
DOMAINS = {
    "classical_constants": "Classical constants",
    "stoneham": "Stoneham numbers",
    "lambert": "Lambert series and divisibility chains",
    "irrationality": "Irrationality and Ahmes series",
    "power_digits": "Digits of integer powers",
    "continued_fractions": "Continued fractions and bounded type",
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
GITHUB_PREFIXES = ("/google-deepmind/formal-conjectures", "/eldernos/MathematicsResearch")
FC_RE = re.compile(r"FormalConjectures/ErdosProblems/[0-9]+\.lean")
# The same hygiene as docs/benchmarks/SCHEMA.md: plain Unicode text, no TeX, Markdown or table markup.
BAD_CHAR_RE = re.compile(r"[\\$*`|]")
YEAR_RE = re.compile(r"\b(?:1[5-9]|20)[0-9]{2}\b")
# Nothing private may appear in the public registry or in the pages built from it.
PRIVATE_PATTERNS = (
    re.compile(r"/home/[A-Za-z0-9_.-]+", re.I),
    re.compile(r"NormalitySearch", re.I),
    re.compile(r"\.sqlite3?\b", re.I),
    re.compile(r"\.db\b(?!\w)", re.I),
    re.compile(r"\bhail\b", re.I),
    re.compile(r"\b(?:localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\])\b", re.I),
    re.compile(r"\b(?:ssh|scp)\s+\S+@", re.I),
    re.compile(r"[A-Za-z]:[\\/]Users[\\/]", re.I),
    re.compile(r"\bC:/", re.I),
    re.compile(r"MathematicsResearch-arithmetic-engine", re.I),
    re.compile(r"\bengine[-_ ]?dump\b", re.I),
)
INLINE_ID_RE = re.compile(r"\b(?:BC|BF|BA|EOP)-[0-9]{2,3}\b|\b(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-(?:[0-9]{2}|[1-9][0-9]{2,})\b")
REGISTRY_ID_RE = re.compile(r"(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-(?:[0-9]{2}|[1-9][0-9]{2,})")


def private_leaks(text: str) -> list[str]:
    """Substrings of ``text`` that look like a private path, host, database or loopback address."""
    return [m.group(0) for pat in PRIVATE_PATTERNS for m in pat.finditer(text)]


# ---------------------------------------------------------------------------
# loading

def load(root: pathlib.Path = ROOT) -> dict:
    return tomllib.loads((root / FILE).read_text(encoding="utf-8"))


def _toml(root, rel):
    path = root / rel
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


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
    }


# ---------------------------------------------------------------------------
# validation

def validate(data: dict, ctx: dict | None = None) -> list[str]:
    """All mechanical checks of docs/benchmarks/OP-SCHEMA.md. Returns the list of error messages."""
    errors: list[str] = []
    if ctx is None:
        ctx = load_context()
    root = ctx["root"]
    meta = data.get("meta")
    if (set(data) != {"meta", "problem"} or not isinstance(meta, dict)
            or set(meta) != {"schema_version", "status_as_of", "id_prefix"}
            or meta.get("schema_version") != SCHEMA_VERSION or meta.get("id_prefix") != ID_PREFIX
            or not isinstance(meta.get("status_as_of"), str) or not meta["status_as_of"].strip()):
        errors.append(f"{FILE}: invalid [meta] or top-level keys")
    problems = data.get("problem", [])
    if not isinstance(problems, list) or not problems:
        return errors + [f"{FILE}: no [[problem]] entries"]
    seen_titles: set[str] = set()
    known_ids = {e.get("id") for e in problems if isinstance(e, dict)}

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
        for lk in e["links"]:
            if set(lk) != set(LINK_KEYS) or not all(isinstance(lk[k], str) and lk[k].strip() for k in LINK_KEYS):
                errors.append(f"{where}: each link needs the string keys label and url")
                continue
            u = urlparse(lk["url"])
            if u.scheme != "https" or u.hostname not in LINK_HOSTS or u.username or u.port:
                errors.append(f"{where}: link {lk['url']} is not an https link to a permitted public host")
            elif u.hostname == "github.com" and not u.path.startswith(GITHUB_PREFIXES):
                errors.append(f"{where}: github link {lk['url']} is outside the permitted repositories")
        # Source hierarchy: a primary published source with a year, then an external tracker where one exists.
        if not e["sources"]:
            errors.append(f"{where}: sources must name at least one primary published source")
        for s in e["sources"]:
            if not YEAR_RE.search(s):
                errors.append(f"{where}: source without a four-digit year: {s[:50]}")
        if not all(isinstance(t, str) and t.strip() for t in e["tracker_ids"]):
            errors.append(f"{where}: empty tracker id")
        erdos = [t for t in e["tracker_ids"] if t.startswith("Erdős Problems #")]
        for t in erdos:
            number = t.rsplit("#", 1)[1]
            if not number.isdigit() or not any(lk.get("url", "").rstrip("/").endswith("/" + number)
                                               and "erdosproblems.com" in lk.get("url", "") for lk in e["links"]):
                errors.append(f"{where}: tracker id {t!r} needs a matching erdosproblems.com link")
        if e["formal_conjectures"] and not erdos:
            errors.append(f"{where}: formal_conjectures names an Erdős problems file but tracker_ids lists none")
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
            if not (root / "papers" / name).is_dir():
                errors.append(f"{where}: manuscript directory papers/{name} does not exist")
            elif name not in ctx["manifest_dirs"] and f"{name}/" not in ctx["candidates_text"]:
                errors.append(f"{where}: manuscript {name} is in neither {MANIFEST_FILE} nor {CANDIDATES_FILE}")
        for path in e["notes"]:
            if path.startswith("/") or ".." in path.split("/") or not (root / path).is_file():
                errors.append(f"{where}: note {path} does not exist")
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
            if not YEAR_RE.search(e["status_basis"]) and not e["registry_ids"]:
                errors.append(f"{where}: Partially resolved requires a status_basis with a year or a registry id")
        if status == "Conditional":
            if "if " not in e["status_basis"].lower() and "assum" not in e["status_basis"].lower() \
                    and "hypothes" not in e["status_basis"].lower():
                errors.append(f"{where}: Conditional requires a status_basis that states the hypothesis")
            if evidence not in ("Conditional", "External input"):
                errors.append(f"{where}: Conditional problems carry internal_evidence Conditional or External input")
        if status == "Internal analogue only":
            if evidence in ("Open", "External input") or not e["registry_ids"]:
                errors.append(f"{where}: Internal analogue only requires registry_ids and an internal_evidence "
                              "that is a repository evidence label")
            if e["resolved_part"].strip():
                errors.append(f"{where}: Internal analogue only has an empty resolved_part")
        if status == "Open" and e["resolved_part"].strip():
            errors.append(f"{where}: Open has an empty resolved_part")
        if status.startswith("Resolved"):
            if not (YEAR_RE.search(e["status_basis"]) or e["registry_ids"]):
                errors.append(f"{where}: {status} requires a status_basis naming a published source or a registry id")
            if e["open_part"].strip():
                errors.append(f"{where}: {status} has an empty open_part")
            allowed = ("Kernel-verified", "External input") if status == "Resolved with formal proof" else \
                ("Kernel-verified", "Lean-supported paper proof", "Paper proof", "External input")
            if evidence not in allowed:
                errors.append(f"{where}: {status} requires internal_evidence in {', '.join(allowed)}")
    return errors


def check_into(errors: list[str], registry_status: dict | None = None, root: pathlib.Path = ROOT,
               data: dict | None = None) -> None:
    """Append every problem of the registry to ``errors`` (used by ``scripts/portal.py check``)."""
    if data is None:
        if not (root / FILE).is_file():
            return
        data = load(root)
    errors.extend(validate(data, load_context(root, registry_status)))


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
