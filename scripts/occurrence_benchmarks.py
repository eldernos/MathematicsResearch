#!/usr/bin/env python3
"""Load, validate and summarize the occurrence benchmark registry.

    python3 scripts/occurrence_benchmarks.py check      # validate docs/benchmarks/occurrence-benchmarks.toml
    python3 scripts/occurrence_benchmarks.py summary    # counts by constant, evidence label and field status
    python3 scripts/occurrence_benchmarks.py markdown   # print a Markdown overview of the registry

The registry (``docs/benchmarks/occurrence-benchmarks.toml``, format in ``docs/benchmarks/OCCURRENCE-SCHEMA.md``)
records, for each triple (constant, radix, target digit or word), what is known about infinite occurrence, the count
of occurrences, positive lower frequency, an exact limiting frequency and gaps between occurrences. It is a companion
to the fixed benchmark: the 50-constant roster and the 27 arithmetic families are loaded read-only to resolve
identifiers, and are never edited here. ``scripts/portal.py check`` runs ``check_into``, and ``scripts/site.py`` renders
a summary of the registry on the public benchmark pages.

Nothing here is a claim about the mathematics. A status changes only when a registered result or a named published
theorem warrants it; a finite computation, a conditional theorem, a heuristic or a cross-model review does not.
Cross-provider AI review is not independent human peer review.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
import tomllib
from collections import Counter

import open_problems as op

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = "docs/benchmarks/occurrence-benchmarks.toml"
SCHEMA_FILE = "docs/benchmarks/OCCURRENCE-SCHEMA.md"
SCHEMA_VERSION = 1
ID_PREFIX = "OB"

TARGET_KINDS = ("digit", "word", "every_digit", "every_word")
OCCURRENCE = ("Proved", "Open", "Disproved")
LOWER_FREQUENCY = ("Proved", "Open", "Disproved")
EXACT_FREQUENCY = ("Proved", "Open", "Nonexistent")
ALIGNMENT = ("aligned", "overlapping", "individual-digit")
# How the strongest recorded claim of a row is sourced: elementary (irrationality alone), literature (a published
# theorem), repository (a registered result) or open (nothing is proved).
STRENGTH = ("elementary", "literature", "repository", "open")
EVIDENCE = op.EVIDENCE
PROOF_LEVEL = op.PROOF_EVIDENCE

FIELDS = (
    "id", "constant", "bc_ids", "bf_ids", "eop_ids", "registry_ids", "radix", "target_kind", "target",
    "known_infinite_occurrence", "strongest_lower_count", "positive_lower_frequency", "exact_limiting_frequency",
    "gap_bounds", "alignment_scope", "strength_class", "source", "evidence", "notes",
)
STRING_FIELDS = (
    "id", "constant", "target_kind", "target", "known_infinite_occurrence", "strongest_lower_count",
    "positive_lower_frequency", "exact_limiting_frequency", "gap_bounds", "alignment_scope", "strength_class",
    "source", "evidence", "notes",
)
LIST_FIELDS = ("bc_ids", "bf_ids", "eop_ids", "registry_ids")
REQUIRED_NONEMPTY = (
    "constant", "target", "strongest_lower_count", "gap_bounds", "source", "notes",
)
# The status fields: a row that proves, disproves or excludes nothing here is an Open row.
STATUS_FIELDS = (
    ("known_infinite_occurrence", "Open"),
    ("positive_lower_frequency", "Open"),
    ("exact_limiting_frequency", "Open"),
)
INLINE_ID_RE = re.compile(r"\b(?:BC|BF|BA|EOP|OB)-[0-9]{2,3}\b|\b(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-(?:[0-9]{2}|[1-9][0-9]{2,})\b")


def load(root: pathlib.Path = ROOT) -> dict:
    return tomllib.loads((root / FILE).read_text(encoding="utf-8"))


def _strings(e: dict):
    for k in FIELDS:
        v = e.get(k)
        if isinstance(v, str):
            yield k, v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str):
                    yield k, x


def load_context(root: pathlib.Path = ROOT, registry_status: dict | None = None, eop_ids: set | None = None) -> dict:
    """The identifier universes the registry may link to: the roster and the families (read only), the open-problems
    registry and the result registry."""
    ctx = op.load_context(root, registry_status)
    if eop_ids is None:
        eop_ids = set()
        path = root / op.FILE
        if path.is_file():
            eop_ids = {e["id"] for e in tomllib.loads(path.read_text(encoding="utf-8")).get("problem", [])
                       if isinstance(e, dict) and isinstance(e.get("id"), str)}
    ctx["eop"] = eop_ids
    return ctx


def validate(data: dict, ctx: dict | None = None) -> list[str]:
    """All mechanical checks of docs/benchmarks/OCCURRENCE-SCHEMA.md. Returns the list of error messages."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{FILE}: the registry is not a TOML table"]
    if ctx is None:
        ctx = load_context()
    meta = data.get("meta")
    if (set(data) != {"meta", "occurrence"} or not isinstance(meta, dict)
            or set(meta) != {"schema_version", "status_as_of", "id_prefix"}
            or meta.get("schema_version") != SCHEMA_VERSION or meta.get("id_prefix") != ID_PREFIX
            or not isinstance(meta.get("status_as_of"), str) or not meta["status_as_of"].strip()):
        errors.append(f"{FILE}: invalid [meta] or top-level keys")
    if isinstance(meta, dict):
        for k, v in meta.items():
            if isinstance(v, str):
                if op.BAD_CHAR_RE.search(v):
                    errors.append(f"{FILE}: forbidden character (backslash, dollar, asterisk, backtick or bar) in meta.{k}")
                for leak in op.private_leaks(v):
                    errors.append(f"{FILE}: private path, host or address {leak!r} in meta.{k}")
    rows = data.get("occurrence", [])
    if not isinstance(rows, list) or not rows:
        return errors + [f"{FILE}: no [[occurrence]] entries"]
    known_ids = {e["id"] for e in rows if isinstance(e, dict) and isinstance(e.get("id"), str)}
    seen_keys: set[tuple] = set()
    for i, e in enumerate(rows, 1):
        if not isinstance(e, dict):
            errors.append(f"{FILE}: row {i} is not a table")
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
        if not isinstance(e["radix"], int) or isinstance(e["radix"], bool) or e["radix"] < 2:
            errors.append(f"{where}: radix must be an integer at least 2")
            types_ok = False
        if not types_ok:
            continue
        # Plain Unicode text and no private material, as in docs/benchmarks/SCHEMA.md.
        for k, s in _strings(e):
            if op.BAD_CHAR_RE.search(s):
                errors.append(f"{where}: forbidden character (backslash, dollar, asterisk, backtick or bar) in {k}")
            for leak in op.private_leaks(s):
                errors.append(f"{where}: private path, host or address {leak!r} in {k}")
            for tok in INLINE_ID_RE.findall(s):
                if tok.startswith("BC-") and tok not in ctx["bc"]:
                    errors.append(f"{where}: unknown inline constant id {tok} in {k}")
                elif tok.startswith("BF-") and tok not in ctx["bf"]:
                    errors.append(f"{where}: unknown inline family id {tok} in {k}")
                elif tok.startswith("BA-") and tok not in ctx["barriers"]:
                    errors.append(f"{where}: unknown inline barrier id {tok} in {k}")
                elif tok.startswith("EOP-") and tok not in ctx["eop"]:
                    errors.append(f"{where}: unknown inline problem id {tok} in {k}")
                elif tok.startswith("OB-") and tok not in known_ids:
                    errors.append(f"{where}: unknown inline occurrence id {tok} in {k}")
                elif op.REGISTRY_ID_RE.fullmatch(tok) and tok not in ctx["registry"]:
                    errors.append(f"{where}: unknown inline registry id {tok} in {k}")
        for k in REQUIRED_NONEMPTY:
            if not e[k].strip():
                errors.append(f"{where}: empty {k}")
        if e["target_kind"] not in TARGET_KINDS:
            errors.append(f"{where}: invalid target_kind {e['target_kind']!r}")
        if e["known_infinite_occurrence"] not in OCCURRENCE:
            errors.append(f"{where}: invalid known_infinite_occurrence {e['known_infinite_occurrence']!r}")
        if e["positive_lower_frequency"] not in LOWER_FREQUENCY:
            errors.append(f"{where}: invalid positive_lower_frequency {e['positive_lower_frequency']!r}")
        if e["exact_limiting_frequency"] not in EXACT_FREQUENCY:
            errors.append(f"{where}: invalid exact_limiting_frequency {e['exact_limiting_frequency']!r}")
        if e["alignment_scope"] not in ALIGNMENT:
            errors.append(f"{where}: invalid alignment_scope {e['alignment_scope']!r}")
        if e["strength_class"] not in STRENGTH:
            errors.append(f"{where}: invalid strength_class {e['strength_class']!r}")
        if e["evidence"] not in EVIDENCE:
            errors.append(f"{where}: invalid evidence {e['evidence']!r}")
        # A single-digit target is an individual digit, a word target is counted over overlapping or aligned starts.
        if e["target_kind"] in ("digit", "every_digit") and e["alignment_scope"] != "individual-digit":
            errors.append(f"{where}: a digit target has alignment_scope individual-digit")
        if e["target_kind"] in ("word", "every_word") and e["alignment_scope"] == "individual-digit":
            errors.append(f"{where}: a word target has alignment_scope aligned or overlapping")
        if e["target_kind"] in ("digit", "word"):
            if not re.fullmatch(r"[0-9A-Za-z]+", e["target"]):
                errors.append(f"{where}: a prescribed digit or word target is a string of digits over the alphabet")
            elif e["radix"] > 36:
                errors.append(f"{where}: a prescribed digit or word needs a radix of at most 36 "
                              "(one character per digit); a larger radix uses an every_digit or every_word target")
            elif e["target_kind"] == "digit" and len(e["target"]) != 1:
                errors.append(f"{where}: a digit target is a single character")
            else:
                # Every encoded symbol of a digit or a word must be a digit below the radix.
                for ch in e["target"]:
                    if int(ch, 36) >= e["radix"]:
                        errors.append(f"{where}: the symbol {ch} of the target {e['target']} is not below the radix {e['radix']}")
                        break
        key = (e["constant"], e["radix"], e["target"])
        if key in seen_keys:
            errors.append(f"{where}: duplicate (constant, radix, target) {key}")
        seen_keys.add(key)
        # Cross-links must resolve.
        for rid in e["bc_ids"]:
            if rid not in ctx["bc"]:
                errors.append(f"{where}: unknown constant {rid}")
        for rid in e["bf_ids"]:
            if rid not in ctx["bf"]:
                errors.append(f"{where}: unknown family {rid}")
        for rid in e["eop_ids"]:
            if rid not in ctx["eop"]:
                errors.append(f"{where}: unknown external open problem {rid}")
        linked_status = []
        for rid in e["registry_ids"]:
            if rid not in ctx["registry"]:
                errors.append(f"{where}: unknown registry id {rid}")
            elif ctx["registry"][rid] in ("withdrawn", "pending"):
                errors.append(f"{where}: registry id {rid} has disallowed status {ctx['registry'][rid]}")
            else:
                linked_status.append(ctx["registry"][rid])
        for k in LIST_FIELDS:
            if len(set(e[k])) != len(e[k]):
                errors.append(f"{where}: duplicate entry in {k}")
        if (e["evidence"] not in EVIDENCE or e["strength_class"] not in STRENGTH
                or e["known_infinite_occurrence"] not in OCCURRENCE
                or e["positive_lower_frequency"] not in LOWER_FREQUENCY
                or e["exact_limiting_frequency"] not in EXACT_FREQUENCY):
            continue
        # Logical consistency of the status fields.
        occ, plf, elf = e["known_infinite_occurrence"], e["positive_lower_frequency"], e["exact_limiting_frequency"]
        if plf == "Proved" and occ != "Proved":
            errors.append(f"{where}: a proved positive lower frequency proves infinite occurrence")
        if occ == "Disproved" and plf != "Disproved":
            errors.append(f"{where}: disproved infinite occurrence disproves a positive lower frequency")
        if occ == "Disproved" and elf == "Nonexistent":
            errors.append(f"{where}: a limiting frequency of zero exists, so disproved occurrence is not Nonexistent")
        # Evidence label: Open exactly when nothing is decided; no label stronger than its source.
        decided = any(e[k] != default for k, default in STATUS_FIELDS)
        if decided == (e["evidence"] == "Open"):
            errors.append(f"{where}: evidence is Open exactly when no status field is decided")
        if e["evidence"] == "Open" and e["strength_class"] != "open":
            errors.append(f"{where}: an Open row has strength_class open")
        if e["strength_class"] == "open" and decided:
            errors.append(f"{where}: strength_class open requires every status field to be Open")
        if e["strength_class"] == "literature" and e["evidence"] != "External input":
            errors.append(f"{where}: a literature row carries the evidence label External input")
        if e["strength_class"] == "elementary" and e["evidence"] != "Paper proof":
            errors.append(f"{where}: an elementary row carries the evidence label Paper proof")
        if e["strength_class"] == "literature" and not op.YEAR_RE.search(e["source"]):
            errors.append(f"{where}: a literature source names a published work with a four-digit year")
        if e["strength_class"] == "repository" and not any(
                op.REGISTRY_ID_RE.fullmatch(t) and t in e["registry_ids"] for t in INLINE_ID_RE.findall(e["source"])):
            errors.append(f"{where}: a repository source names a linked registered result")
        if e["strength_class"] == "repository":
            if e["evidence"] not in PROOF_LEVEL + ("Finite certificate",):
                errors.append(f"{where}: a repository row carries a repository evidence label")
            if not e["registry_ids"]:
                errors.append(f"{where}: a repository row links at least one registered result")
            else:
                ranks = [op.EVIDENCE_RANK[op.REGISTRY_EVIDENCE[s]] for s in linked_status if s in op.REGISTRY_EVIDENCE]
                if not ranks or (e["evidence"] in op.EVIDENCE_RANK and op.EVIDENCE_RANK[e["evidence"]] < min(ranks)):
                    errors.append(f"{where}: evidence {e['evidence']!r} is stronger than every linked registered result")
                if e["evidence"] == "Finite certificate":
                    errors.append(f"{where}: a finite certificate never decides a status field of this registry")
        elif e["registry_ids"] and e["evidence"] in op.EVIDENCE_RANK and linked_status:
            ranks = [op.EVIDENCE_RANK[op.REGISTRY_EVIDENCE[s]] for s in linked_status if s in op.REGISTRY_EVIDENCE]
            if ranks and op.EVIDENCE_RANK[e["evidence"]] < min(ranks):
                errors.append(f"{where}: evidence {e['evidence']!r} is stronger than every linked registered result")
    return errors


def check_into(errors: list[str], registry_status: dict | None = None, root: pathlib.Path = ROOT,
               data: dict | None = None, eop_ids: set | None = None) -> None:
    """Append every problem of the registry to ``errors`` (used by ``scripts/portal.py check``).

    The registry file is mandatory: a missing or malformed file is an error, never a silent skip.
    """
    if data is None:
        if not (root / FILE).is_file():
            errors.append(f"{FILE}: the occurrence benchmark registry is missing (it is required)")
            return
        try:
            data = load(root)
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            errors.append(f"{FILE}: cannot be read as TOML: {exc}")
            return
    try:
        ctx = load_context(root, registry_status, eop_ids)
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError, KeyError, TypeError) as exc:
        errors.append(f"{FILE}: cannot load the identifier universes: {exc!r}")
        return
    errors.extend(validate(data, ctx))


# ---------------------------------------------------------------------------
# summaries and rendering

def summary(data: dict) -> dict:
    """Counts of rows, constants and radices, by evidence label and by status field."""
    rows = data["occurrence"]
    by_evidence = Counter(e["evidence"] for e in rows)
    return {
        "total": len(rows),
        "constants": len({e["constant"] for e in rows}),
        "by_evidence": {s: by_evidence.get(s, 0) for s in EVIDENCE},
        "occurrence_proved": sum(e["known_infinite_occurrence"] == "Proved" for e in rows),
        "positive_lower_proved": sum(e["positive_lower_frequency"] == "Proved" for e in rows),
        "exact_frequency_proved": sum(e["exact_limiting_frequency"] == "Proved" for e in rows),
        "open_rows": sum(e["evidence"] == "Open" for e in rows),
    }


def label(e: dict) -> str:
    """A short readable name of a row: constant, radix and target."""
    target = e["target"]
    if e["target_kind"] == "digit":
        target = f"digit {target}"
    elif e["target_kind"] == "word":
        target = f"word {target}"
    return f"{e['constant']}, base {e['radix']}, {target}"


def markdown(data: dict) -> str:
    """A plain Markdown overview of the registry: one table with the statuses of each row."""
    s = summary(data)
    lines = [f"# Occurrence benchmark registry ({s['total']} rows)", "",
             "Each row is a constant, a radix and a target. Status is what published theorems and registered results "
             "establish. Cross-provider AI review is not independent human peer review.", "",
             "| ID | Constant, radix, target | Occurs infinitely often | Positive lower frequency | Exact frequency | Evidence |",
             "| --- | --- | --- | --- | --- | --- |"]
    for e in data["occurrence"]:
        lines.append(f"| {e['id']} | {label(e)} | {e['known_infinite_occurrence']} | {e['positive_lower_frequency']} "
                     f"| {e['exact_limiting_frequency']} | {e['evidence']} |")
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
        print(f"{FILE}: {len(data['occurrence'])} rows verified.")
        return 0
    if args.cmd == "summary":
        s = summary(data)
        print(f"{s['total']} rows over {s['constants']} constants")
        for k, v in s["by_evidence"].items():
            print(f"  {k}: {v}")
        return 0
    sys.stdout.reconfigure(encoding="utf-8")
    print(markdown(data), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
