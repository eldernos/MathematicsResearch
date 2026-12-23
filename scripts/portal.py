#!/usr/bin/env python3
"""Build and check the documentation portal.

    python3 scripts/portal.py build    # regenerate derived Markdown from the registry and manifest
    python3 scripts/portal.py check    # verify registry, links, anchors, IDs, figures and freshness
    python3 scripts/portal.py check --strict   # also fail on links into manuscript files not yet present
    python3 scripts/portal.py link ST-01 [--commit SHA]   # print permalinks for a result

Inputs
  docs/data/declarations.json  manifest written by scripts/readme_theorems.lean
  docs/data/topics.toml        topic of every Lean module
  docs/registry/*.toml         curated results (format: docs/registry/SCHEMA.md) and papers.toml
  assets/figures/figures.json  figure metadata written by scripts/figures/build.py

Derived outputs (never edit by hand)
  docs/results.md              curated result index
  docs/theorems.md             complete declaration directory by topic and module
  docs/figures.md              figure gallery
  docs/data/checkpoint.json    declaration lines at the pinned checkpoint, for exact-commit links
  README.md                    the blocks between <!-- BEGIN PAPERS --> and <!-- END PAPERS -->, and between
                               <!-- BEGIN FAMILIES --> and <!-- END FAMILIES -->
  docs/survey.md               figure blocks only (the survey text is hand-written)

Manuscript metadata
  docs/registry/papers.toml lists every manuscript, including the superseded v1.1 records. A manuscript
  directory may contain metadata.toml (keys in META_REQUIRED); when present it supplies the title,
  abstract, keywords and registry identifiers, and `check` validates it. scripts/site.py reads the
  same data to build the research landing site.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tomllib
import unicodedata
from collections import defaultdict
from urllib.parse import unquote

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_external_inputs as external  # noqa: E402  (register of preprint sources)
import lean_units  # noqa: E402  (build units of the Lean library)
import reader_schema  # noqa: E402  (plain-language `blurb` field of the result registry)
import reader_digest  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/eldernos/MathematicsResearch"
CHECKPOINT = "a09e011720bc74396a27f4cb3ce2d8a5b3ce5035"  # Checkpoint 11
CHECKPOINT_NAME = "Checkpoint 11"

FAMILIES = {
    "ST": ("Stoneham polynomial images and products", "I"),
    "LS": ("Localized logarithms and polylogarithms", "II"),
    "MW": ("Polynomial weights and masked supports", "II"),
    "CR": ("Cyclotomic resonance and finite combinations", "III"),
    "DS": ("Exact discrepancy and symbolic spectra", "III"),
    "AC": ("Rational-orbit certificates, coverage and rigidity", "IV"),
    "CC": ("Classical constant arithmetic", "V"),
    "SY": ("Synthetic expansions and translations", None),
    "OP": ("Arithmetic of discrepancy and unrestricted prime support", None),
    "GF": ("Arithmetic generating functions and transfer", None),
}
TOPICS = {
    "stoneham": "Stoneham polynomial images and products",
    "localized": "Localized logarithms and polylogarithms",
    "weights": "Polynomial weights and masked supports",
    "resonance": "Cyclotomic resonance and signed expansions",
    "discrepancy": "Exact discrepancy and symbolic spectra",
    "certificates": "Rational-orbit certificates",
    "coverage": "Complementary coverage and rigidity",
    "classical": "Classical constant arithmetic",
    "counterexamples": "Counterexamples and impossibility results",
}
STATUS = {
    "lean": "Lean",
    "lean+paper": "Lean + written deduction",
    "paper": "Written proof",
    "computation": "Exact computation",
    "pending": "Formalization in progress",
    "withdrawn": "Withdrawn",
}
STATUS_HELP = {
    "lean": "the stated conclusion is a kernel-checked Lean theorem",
    "lean+paper": "a kernel-checked core plus a short written deduction, possibly from a named published theorem",
    "paper": "a human-readable proof in the repository without a Lean counterpart",
    "computation": "an exact finite computation, which establishes only the finite statement given",
    "pending": "a formal proof is in progress",
}
PAPER_STATUS = ("planned", "draft", "internally reviewed", "external review", "published")
PAPER_LABEL = {"draft": "Preprint draft", "planned": "Planned", "internally reviewed": "Internally reviewed",
               "external review": "Under external review", "published": "Posted preprint (alphaXiv)"}
CANDIDATE_TAG = "manuscripts-v2.0.0"  # release candidate that carries the wave-2 manuscripts
RELEASED_TAG = "manuscripts-v1.1.0"   # release that carries the historical v1.1 manuscripts
WAVE2_LEAN_COMMIT = "e4809cf561573aef588e6ffc491a35cdb79fd9ec"  # research-checkpoint-18
META_REQUIRED = ("id", "title", "authors", "affiliation", "short_title", "version", "status", "abstract", "keywords", "msc_primary",
                 "msc_secondary", "supersedes", "lean_commit", "registry_ids")
META_STATUS = ("preprint draft", "research note")  # a research note is also a preprint draft
META_AUTHORS = ["Christopher Anderson"]  # owner decision of 2026-11-25; no other author, ORCID or email
META_AFFILIATION = "Independent Researcher"
MSC_RE = re.compile(r"^\d{2}[A-Z](\d{2}|xx)$")
WAVE2_FILES = ("paper.pdf", "paper.tex", "references.bib", "VERIFICATION.md", "LEDGER.md", "submission")
REQUIRED = ("id", "title", "topic", "status", "statement", "scope", "proof")
ID_RE = re.compile(r"\b(ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-([0-9]{2}|[1-9][0-9]{2,})\b")

FIGURE_PAGES = ("README.md", "docs/survey.md", "docs/framework.md", "docs/guide-newcomers.md",
                "docs/open-problems.md", "docs/research-directions.md")
GENERATED_NOTE = "<!-- Generated by scripts/portal.py from {src}. Do not edit by hand. -->\n"


# ---------------------------------------------------------------------------
# loading

def load_manifest():
    entries = json.loads((ROOT / "docs/data/declarations.json").read_text(encoding="utf-8"))
    return {e["name"]: e for e in entries}, entries


def load_registry():
    results, papers = [], []
    for path in sorted((ROOT / "docs/registry").glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        for r in data.get("result", []):
            r["_file"] = path.relative_to(ROOT).as_posix()
            results.append(r)
        papers.extend(data.get("paper", []))
    papers = enrich_papers(papers)
    order = list(FAMILIES)
    def sort_key(result):
        rid = result.get("id", "")
        match = ID_RE.fullmatch(rid)
        if match is None:
            return len(order), 0, rid
        return order.index(match[1]), int(match[2]), rid

    results.sort(key=sort_key)
    return results, papers


def read_metadata(directory: pathlib.Path):
    """Parsed metadata.toml of a manuscript directory, or None while the manuscript is not present."""
    path = directory / "metadata.toml"
    return tomllib.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def dir_name(value: str) -> str:
    """Last path component of a manuscript directory, ignoring a leading ``papers/`` and a trailing slash."""
    return pathlib.PurePosixPath(value.strip().rstrip("/")).name


def enrich_papers(papers, root=None):
    """Add derived fields to the ``[[paper]]`` tables.

    ``current``       no other entry supersedes this one;
    ``superseded_by`` directory of the entry that replaces it, or "";
    ``layout``        "wave2" for manuscripts of the candidate release, "released" for the v1.1 files;
    ``metadata``      parsed metadata.toml or None; when present it supplies title, abstract, keywords,
                      MSC codes and (as ``results``) the registry identifiers;
    ``keywords``, ``msc_primary``, ``msc_secondary``  from metadata.toml, else from the registry entry;
    ``abstract``      the manuscript abstract, else the registry abstract, else the one-line summary;
    ``provisional``   True when only a one-line summary is available.
    """
    root = pathlib.Path(root) if root else ROOT
    successor = {p["supersedes"]: p["dir"] for p in papers if p.get("supersedes")}
    for p in papers:
        p.setdefault("version", "1.1")
        p.setdefault("supersedes", "")
        p.setdefault("tags", [p.get("release", RELEASED_TAG)])
        p.setdefault("results", [])
        p["superseded_by"] = successor.get(p["dir"], "")
        p["current"] = not p["superseded_by"]
        p["layout"] = "released" if p.get("release", CANDIDATE_TAG) == RELEASED_TAG else "wave2"
        meta = read_metadata(root / p["dir"])
        p["metadata"] = meta
        if meta:
            p["title"] = " ".join(str(meta.get("title") or p["title"]).split())
            p["results"] = list(meta.get("registry_ids", []))
            p["abstract"] = str(meta.get("abstract") or "")
            p["provisional"] = not p["abstract"]
            for k in ("keywords", "msc_secondary"):
                p[k] = list(meta.get(k, []))
            p["msc_primary"] = str(meta.get("msc_primary", ""))
        else:
            p["keywords"] = list(p.get("keywords", []))
            p["msc_secondary"] = list(p.get("msc_secondary", []))
            p["msc_primary"] = str(p.get("msc_primary", ""))
            p["provisional"] = not p.get("abstract")
            p["abstract"] = p.get("abstract") or p.get("summary", "")
    return papers


def load_sources() -> dict[str, dict]:
    """The register docs/data/external-inputs.toml, keyed by source key."""
    return {s["key"]: s for s in external.load_register() if s.get("key")}


# An `inputs` text that names one of these is citing a source outside this repository that may not have been
# refereed, so the result must also list the source in `input_sources`.
PREPRINT_RE = re.compile(r"arXiv|preprint|Hexagon|alphaXiv|unrefereed|unpublished", re.I)


def provisional_sources(result, sources) -> list[dict]:
    """The registered sources of `result` that have not been published after refereeing."""
    return [sources[k] for k in result.get("input_sources", [])
            if k in sources and sources[k].get("review_status") in external.UNSETTLED]


def source_label(source) -> str:
    return f"{source['authors']}, {source['identifier']}"


def provisional_text(result, sources) -> str:
    """One sentence, or "", saying which unrefereed sources a result rests on."""
    pending = provisional_sources(result, sources)
    if not pending:
        return ""
    names = "; ".join(f"{source_label(s)} ({REVIEW_LABEL[s['review_status']]})" for s in pending)
    return (f"This result rests on {'a source' if len(pending) == 1 else 'sources'} not yet published after "
            f"refereeing: {names}. The mark is removed when a refereed publication of the source is recorded.")


# Editorial index fields of a result (docs/registry/SCHEMA.md). They describe and connect statements; they never
# change one, and no relation supplies a proof premise.
QUANTIFIERS = {
    "every-prefix": "every prefix",
    "eventually": "eventually",
    "infinitely-often": "infinitely often",
    "density-one": "density one",
    "moving-window": "moving window",
    "limit-law": "limit law",
    "almost-every": "almost every number",
    "finite-range": "finite range",
}
# field: (label on the result that carries the field, label on the result it names)
RELATIONS = {
    "improves": ("Improves", "Improved by"),
    "specializes": ("Special case of", "Has special case"),
    "formalizes": ("Formalizes", "Formalized by"),
    "depends_on": ("Uses", "Used by"),
}
ACYCLIC = ("improves", "specializes", "depends_on")


def load_groups() -> list[dict]:
    """The subject groups of docs/data/groups.toml in reading order."""
    data = tomllib.loads((ROOT / "docs/data/groups.toml").read_text(encoding="utf-8"))
    return sorted(data.get("group", []), key=lambda g: g.get("number", 0))


def load_phases() -> list[dict]:
    """The chronology records of docs/data/phases.toml in file order."""
    return tomllib.loads((ROOT / "docs/data/phases.toml").read_text(encoding="utf-8")).get("phase", [])


def inverse_relations(results) -> dict[str, dict[str, list[str]]]:
    """For each identifier, the results that name it in each typed relation field."""
    inv = defaultdict(lambda: defaultdict(list))
    for r in results:
        for field in RELATIONS:
            for other in r.get(field, []):
                inv[other][field].append(r["id"])
    return inv


def phase_of(phases) -> dict[str, dict]:
    return {rid: p for p in phases for rid in p.get("results", [])}


def load_topics():
    return tomllib.loads((ROOT / "docs/data/topics.toml").read_text(encoding="utf-8"))


def load_figures():
    path = ROOT / "assets/figures/figures.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def source_lookup(name: str):
    """Locate a declaration that is not in the manifest (for example a module not yet
    imported by the root file) by searching the Lean sources for its last component."""
    label = name.rsplit(".", 1)[-1]
    pattern = re.compile(rf"^\s*(?:@\[[^\]]*\]\s*)?(?:protected\s+)?(theorem|lemma)\s+{re.escape(label)}\b")
    for path in sorted((ROOT / "NormalityChecker").rglob("*.lean")):
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if pattern.match(line):
                return {"name": name, "label": label, "file": path.relative_to(ROOT).as_posix(), "line": i,
                        "module": path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "."),
                        "doc": "", "_unindexed": True}
    return None


def resolve(name, manifest):
    return manifest.get(name) or source_lookup(name)


# ---------------------------------------------------------------------------
# exact-commit links

def checkpoint_lines(results, manifest, refresh: bool):
    """Line numbers of registry declarations at the pinned checkpoint. Recomputed from
    git when the checkpoint is available locally; otherwise the committed file is used
    (shallow CI clones do not contain the checkpoint)."""
    path = ROOT / "docs/data/checkpoint.json"
    stored = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"commit": CHECKPOINT, "lines": {}}
    if not refresh:
        return stored
    have = subprocess.run(["git", "cat-file", "-e", f"{CHECKPOINT}^{{commit}}"], cwd=ROOT,
                          capture_output=True).returncode == 0
    if not have:
        return stored
    lines = {}
    cache = {}
    for r in results:
        for name in r.get("lean", []):
            e = resolve(name, manifest)
            if not e:
                continue
            f = e["file"]
            if f not in cache:
                out = subprocess.run(["git", "show", f"{CHECKPOINT}:{f}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
                cache[f] = out.stdout.splitlines() if out.returncode == 0 else None
            src = cache[f]
            if src is None:
                continue
            pat = re.compile(rf"^\s*(?:@\[[^\]]*\]\s*)?(?:protected\s+)?(theorem|lemma)\s+{re.escape(e['label'])}\b")
            hits = [i for i, l in enumerate(src, 1) if pat.match(l)]
            if len(hits) == 1:
                lines[name] = [f, hits[0]]
    return {"commit": CHECKPOINT, "lines": dict(sorted(lines.items()))}


# ---------------------------------------------------------------------------
# rendering helpers

def anchor(rid: str) -> str:
    return rid.lower()


def rel(target: str, frm: str) -> str:
    """Relative link from the directory of ``frm`` to repository path ``target``."""
    depth = frm.count("/")
    return "../" * depth + target


def decl_link(e, frm):
    return f"[`{e['label']}`]({rel(e['file'], frm)}#L{e['line']})"


def path_link(target, frm, label=None):
    file, _, frag = target.partition("#")
    name = label or nice_name(target)
    return f"[{name}]({rel(file, frm)}{'#' + frag if frag else ''})"


def nice_name(target):
    file, _, frag = target.partition("#")
    base = {
        "notes/phase69/README.md": "Lambert deductions",
        "notes/phase69/lambert/README.md": "Transfer and certificates",
        "notes/phase69/entropy/README.md": "Entropy and prediction",
    }.get(file, pathlib.PurePosixPath(file).name)
    if frag:
        return f"{base} § {frag.replace('-', ' ')}"
    return base


def first_sentence(doc: str, limit=160) -> str:
    doc = " ".join(doc.split())
    if not doc:
        return ""
    m = re.match(r"(.+?[.!?])(\s|$)", doc)
    s = m.group(1) if m else doc
    if len(s) > limit:
        s = s[: limit - 1].rsplit(" ", 1)[0] + "…"
    return s.replace("|", "\\|")


def paper_of(rid, papers):
    """The current manuscript that carries a result: an explicit listing wins over the family."""
    current = [p for p in papers if p.get("current", True)]
    for p in current:
        if rid in p.get("results", []):
            return p
    for p in current:
        if rid[:2] in p["families"] and ("family_last" not in p or int(rid[3:]) <= p["family_last"]):
            return p
    return None


def roman_value(numeral: str) -> int:
    values = {"I": 1, "V": 5, "X": 10}
    total = 0
    for a, b in zip(numeral, numeral[1:] + " "):
        total += -values[a] if values.get(b, 0) > values[a] else values[a]
    return total


def paper_key(p):
    return (roman_value(p["number"]), p["version"])


# ---------------------------------------------------------------------------
# docs/results.md

def build_results(results, papers, manifest, figures, ckpt, sources=None, groups=None, phases=None):
    frm = "docs/results.md"
    sources = load_sources() if sources is None else sources
    group_by_key = {g["key"]: g for g in (load_groups() if groups is None else groups)}
    phase_by_id = phase_of(load_phases() if phases is None else phases)
    inv = inverse_relations(results)
    fig_by_slug = {f["slug"]: f for f in figures}
    out = [GENERATED_NOTE.format(src="docs/registry/*.toml"),
           "# Curated result index\n",
           "[Read short summaries and follow the proof links](digest/README.md)\n",
           "Each result has a permanent identifier. Its entry gives the statement, the exact scope, the Lean "
           "declarations, a human-readable proof, the manuscript and the kind of evidence. Identifiers follow the "
           "mathematics, not the file layout: when a declaration moves, the identifier stays. Earlier, weaker "
           "declarations are listed under *Supersedes* so that the strongest theorem is easy to find. "
           "[Complete declaration directory](theorems.md) · [Manuscripts](../papers/README.md) · "
           "[Results by subject](groups.md) · [Figures](figures.md) · [External sources](external-inputs.md) · "
           "[Registry format](registry/SCHEMA.md)\n",
           "**Kinds of evidence.** " + " ".join(f"*{STATUS[k]}*: {v}." for k, v in STATUS_HELP.items()) +
           f" Lean links point to the current files. *{CHECKPOINT_NAME}* links point to the same declaration at "
           f"commit [`{CHECKPOINT[:7]}`]({REPO}/tree/{CHECKPOINT}), for citation in manuscripts. "
           "Historical priority of these results is still under investigation; see the "
           "[literature comparisons](../notes/reviewers.md).\n"]
    by_topic = defaultdict(list)
    for r in results:
        by_topic[r["topic"]].append(r)
    out.append("## Summary\n")
    out.append("| ID | Result | Evidence | Paper |\n| --- | --- | --- | --- |")
    for topic in TOPICS:
        for r in by_topic.get(topic, []):
            p = paper_of(r["id"], papers)
            star = " ★" if r.get("principal") else ""
            out.append(f"| [{r['id']}](#{anchor(r['id'])}){star} | {r['title']} | {STATUS[r['status']]} | "
                       f"{p['number'] if p else ''} |")
    out.append("\n★ marks the principal results presented in the [README](../README.md) and on the "
               "[principal results page](principal-results.md).\n")
    for topic, title in TOPICS.items():
        items = by_topic.get(topic, [])
        if not items:
            continue
        out.append(f"## {title}\n")
        for r in items:
            out.append(f'<a id="{anchor(r["id"])}"></a>\n')
            out.append(f"### {r['id']} · {r['title']}\n")
            p = paper_of(r["id"], papers)
            meta = [f"**Evidence:** {STATUS[r['status']]}"]
            if p:
                meta.append(f"**Paper:** [{p['number']}. {p['title']}]({rel(p['dir'], frm)}) ({'posted on alphaXiv' if p['status'] == 'published' else p['status']})")
            g = group_by_key.get(r.get("group"))
            if g:
                meta.append(f"**Subject:** [{g['title']}](groups.md#{g['key']})")
            out.append(" · ".join(meta) + "\n")
            out.append(r["statement"].strip() + "\n")
            out.append("**Scope.** " + " ".join(r["scope"].split()) + "\n")
            lines = []
            decls = [resolve(n, manifest) for n in r.get("lean", [])]
            if decls:
                cur = " · ".join(decl_link(e, frm) for e in decls if e)
                lines.append(f"- **Lean:** {cur}")
                pins = [n for n in r.get("lean", []) if n in ckpt["lines"]]
                if pins:
                    links = " · ".join(
                        f"[`{n.rsplit('.', 1)[-1]}`]({REPO}/blob/{ckpt['commit']}/{ckpt['lines'][n][0]}#L{ckpt['lines'][n][1]})"
                        for n in pins)
                    lines.append(f"- **{CHECKPOINT_NAME}:** {links}")
                fq = ", ".join(f"`{n}`" for n in r.get("lean", []))
                lines.append(f"- **Fully qualified:** {fq}")
            lines.append("- **Proof:** " + " · ".join(path_link(t, frm) for t in r["proof"]))
            if r.get("quantifiers"):
                lines.append("- **Asserts:** " + ", ".join(QUANTIFIERS[q] for q in r["quantifiers"]))
            ph = phase_by_id.get(r["id"])
            if ph:
                lines.append(f"- **Phase:** {ph['title']}")
            if r.get("inputs"):
                inputs = r["inputs"] if isinstance(r["inputs"], list) else [r["inputs"]]
                lines.append("- **External inputs:** " + " ".join(" ".join(x.split()) for x in inputs))
            if provisional_text(r, sources):
                lines.append(f"- **Provisional:** {provisional_text(r, sources)} "
                             f"[Source register](external-inputs.md)")
            if r.get("computation"):
                comp = r["computation"] if isinstance(r["computation"], list) else [r["computation"]]
                lines.append("- **Computation:** " + " · ".join(
                    path_link(c, frm) if (ROOT / c.partition("#")[0]).exists() else c for c in comp))
            if r.get("supersedes"):
                sup = []
                for s in r["supersedes"]:
                    if ID_RE.fullmatch(s):
                        sup.append(f"[{s}](#{anchor(s)})")
                    else:
                        e = resolve(s, manifest)
                        sup.append(decl_link(e, frm) if e else f"`{s}`")
                lines.append("- **Supersedes:** " + " · ".join(sup))
            for field, (label, back) in RELATIONS.items():
                if r.get(field):
                    lines.append(f"- **{label}:** " + " · ".join(f"[{x}](#{anchor(x)})" for x in r[field]))
                if inv[r["id"]].get(field):
                    lines.append(f"- **{back}:** " + " · ".join(f"[{x}](#{anchor(x)})" for x in inv[r["id"]][field]))
            if r.get("related"):
                lines.append("- **Related:** " + " · ".join(f"[{x}](#{anchor(x)})" for x in r["related"]))
            if r.get("figures"):
                lines.append("- **Figures:** " + " · ".join(
                    f"[{fig_by_slug[s]['title']}](figures.md#{s})" for s in r["figures"] if s in fig_by_slug))
            out.append("\n".join(lines) + "\n")
    out.append("## Manuscripts\n")
    out.append("Publication status is maintained in [papers/README.md](../papers/README.md). No manuscript has "
               "been peer reviewed or accepted. The current manuscripts are listed first. Each superseded "
               f"version is the historical record of release `{RELEASED_TAG}` and is never edited.\n")
    for p in sorted(papers, key=lambda q: (not q["current"], paper_key(q))):
        ids = " · ".join(f"[{x}](#{anchor(x)})" for x in p["principal"])
        old = ""
        if not p["current"]:
            old = f", superseded by [{dir_name(p['superseded_by'])}]({rel(p['superseded_by'], frm)})"
        out.append(f"### {p['number']}. {p['title']} (version {p['version']}{old})\n")
        out.append(f"**Status:** {p['status']} · **Results:** {ids} · [Directory]({rel(p['dir'], frm)})\n")
        out.append(" ".join(p["abstract"].split()) + "\n")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# docs/theorems.md

REVIEW_HEADINGS = {
    "preprint": "Preprints not yet published after refereeing",
    "unrefereed-claim": "Public claims without a paper",
    "withdrawn": "Withdrawn",
    "published": "Published after refereeing",
}
REVIEW_LABEL = {"preprint": "preprint", "unrefereed-claim": "unrefereed public claim", "withdrawn": "withdrawn"}


def build_groups(results, groups, sources=None):
    """docs/groups.md: every registered result under its subject group."""
    sources = load_sources() if sources is None else sources
    by_group = defaultdict(list)
    for r in results:
        by_group[r.get("group")].append(r)
    out = [GENERATED_NOTE.format(src="docs/data/groups.toml and docs/registry/*.toml"),
           "# Results by subject\n",
           "[Browse short summaries by subject](digest/README.md#subjects)\n",
           "Every registered result belongs to one of the subject groups below, chosen by what the result is about. "
           "The groups follow the portfolio of the [running review](../review/Review.html). A group is a reading aid "
           "and changes no statement; the [result index](results.md) gives each statement, its scope and its "
           "evidence.\n",
           "The column *Asserts* records the shape of the conclusion: *every prefix* (for every *N*), *eventually* "
           "(for all large *N*, including bounds on lim sup *D*<sub>*N*</sub> from above), *infinitely often* "
           "(including bounds on lim sup from below and recurrence), *density one*, *moving window*, *limit law* "
           "(normality, exact frequencies, limit measures), *almost every number* and *finite range*. "
           "★ marks a principal result; † marks a result resting on a source not yet published after refereeing "
           "([external sources](external-inputs.md)).\n",
           "| Subject | Results | Kernel-verified | Lean-supported | Paper | Finite computation |",
           "| --- | --- | --- | --- | --- | --- |"]
    for g in groups:
        items = by_group.get(g["key"], [])
        count = defaultdict(int)
        for r in items:
            count[r["status"]] += 1
        out.append(f"| [{g['number']:02d} · {g['title']}](#{g['key']}) | {len(items)} | {count['lean']} | "
                   f"{count['lean+paper']} | {count['paper']} | {count['computation']} |")
    out.append("")
    for g in groups:
        items = by_group.get(g["key"], [])
        out.append(f'<a id="{g["key"]}"></a>\n')
        out.append(f"## {g['number']:02d} · {g['title']}\n")
        out.append(" ".join(g["summary"].split()) + "\n")
        out.append("| ID | Result | Evidence | Asserts |\n| --- | --- | --- | --- |")
        for r in items:
            marks = (" ★" if r.get("principal") else "") + (" †" if provisional_sources(r, sources) else "")
            asserts = ", ".join(QUANTIFIERS[q] for q in r.get("quantifiers", []))
            out.append(f"| [{r['id']}](results.md#{anchor(r['id'])}){marks} | {r['title']} | "
                       f"{STATUS[r['status']]} | {asserts} |")
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# generated reference pages: chronology, phase cards, constants, barrier atlas

def md_cell(text) -> str:
    """One line of table-safe Markdown."""
    return " ".join(str(text).split()).replace("|", "\\|")


def id_links(ids, frm, by_id=None) -> str:
    return " · ".join(f"[{x}]({rel('docs/results.md', frm)}#{anchor(x)})" for x in ids)


def phase_facts(p, frm) -> list[str]:
    facts = []
    if p.get("start"):
        facts.append(p["start"].isoformat() if p["start"] == p["end"] else
                     f"{p['start'].isoformat()} to {p['end'].isoformat()}")
    if p.get("first_commit"):
        span = (f"[`{p['first_commit'][:8]}`]({REPO}/commit/{p['first_commit']})" if p["first_commit"] == p["last_commit"]
                else f"[`{p['first_commit'][:8]}`…`{p['last_commit'][:8]}`]"
                     f"({REPO}/compare/{p['first_commit']}~1...{p['last_commit']})")
        facts.append(f"{p['commits']} commit{'s' if p['commits'] != 1 else ''} {span}")
    if p.get("tag"):
        facts.append(f"tag [`{p['tag']}`]({REPO}/tree/{p['tag']})")
    return facts


def build_chronology(phases, results):
    frm = "docs/chronology.md"
    title = {r["id"]: r["title"] for r in results}
    out = [GENERATED_NOTE.format(src="docs/data/phases.toml"),
           "# Research chronology\n",
           "One entry for each checkpoint, phase and unnumbered interval, from [docs/data/phases.toml](data/phases.toml). "
           "The headline names the main advance; the [result index](results.md) and the notes hold the statements and "
           "their evidence. Dates and commits come from the [commit ledger](../review/commits.tsv) of the running "
           "review and are absent where it attributes no commit. Each registered result is listed once, at the "
           "phase whose notes hold its first proof. Mathematics is organized by subject in the "
           "[subject index](groups.md).\n",
           "| Record | Dates | Results | Lean modules |", "| --- | --- | ---: | ---: |"]
    for p in phases:
        dates = p["start"].isoformat() if p.get("start") else ""
        out.append(f"| [{p['title']}](#{p['key']}) | {dates} | {len(p['results'])} | {len(p['lean_modules'])} |")
    out.append("")
    for p in phases:
        out.append(f'<a id="{p["key"]}"></a>\n')
        out.append(f"## {p['title']}\n")
        out.append(" ".join(p["headline"].split()) + "\n")
        facts = phase_facts(p, frm)
        links = [path_link(f, frm, f) for f in p["folders"]] + [path_link(f, frm, "receipt " + f.rsplit("/", 1)[-1])
                                                                 for f in p["receipts"]]
        if facts or links:
            out.append(" · ".join(facts + links) + "\n")
        for t in p.get("track", []):
            out.append(f"- **{t['name']} track:** " + " · ".join(path_link(n, frm) for n in t["notes"]) +
                       f" · {path_link(t['receipt'], frm, 'receipt')}")
        if p.get("track"):
            out.append("")
        if p["results"]:
            out.append("**Results:** " + " · ".join(
                f"[{x}](results.md#{anchor(x)})" for x in p["results"]) + "\n")
        if p["lean_modules"]:
            out.append("**Lean modules first added:** " + " · ".join(
                f"[{m}](../NormalityChecker/{m.replace('.', '/')}.lean)" for m in p["lean_modules"]) + "\n")
    return "\n".join(out)


def card_folders(phases) -> dict[str, dict]:
    """notes/phaseNN folders that have no hand-written entry file, mapped to their chronology record."""
    out = {}
    for p in phases:
        for folder in p["folders"]:
            if not folder.startswith("notes/phase"):
                continue
            d = ROOT / folder
            readme = d / "README.md"
            handwritten = (d / "Results.md").exists() or (
                readme.exists() and not readme.read_text(encoding="utf-8").startswith("<!-- Generated by scripts/portal.py"))
            if not handwritten:
                out[folder] = p
    return out


def build_phase_card(folder, p, results):
    frm = f"{folder}/README.md"
    by_id = {r["id"]: r for r in results}
    groups = {g["key"]: g for g in load_groups()}
    out = [GENERATED_NOTE.format(src="docs/data/phases.toml"),
           f"# {p['title']}\n",
           " ".join(p["headline"].split()) + "\n",
           "This card is the entry file of the folder. It is generated from the "
           f"[chronology]({rel('docs/chronology.md', frm)}#{p['key']}) and lists the folder's files without changing "
           "them. The statements and their evidence are in the result index.\n"]
    facts = phase_facts(p, frm) + [path_link(f, frm, "receipt " + f.rsplit("/", 1)[-1]) for f in p["receipts"]]
    if facts:
        out.append(" · ".join(facts) + "\n")
    if p["results"]:
        out.append("## Registered results\n")
        out.append("| ID | Result | Evidence | Subject |\n| --- | --- | --- | --- |")
        for rid in p["results"]:
            r = by_id[rid]
            g = groups.get(r.get("group"), {})
            out.append(f"| [{rid}]({rel('docs/results.md', frm)}#{anchor(rid)}) | {md_cell(r['title'])} | "
                       f"{STATUS[r['status']]} | {md_cell(g.get('title', ''))} |")
        out.append("")
    if p["lean_modules"]:
        out.append("## Lean modules first added in this phase\n")
        out.append(" · ".join(f"[{m}]({rel('NormalityChecker/' + m.replace('.', '/') + '.lean', frm)})"
                              for m in p["lean_modules"]) + "\n")
    out.append("## Files in this folder\n")
    d = ROOT / folder
    for f in sorted(d.iterdir(), key=lambda x: x.name.lower()):
        if f.name == "README.md":
            continue
        out.append(f"- [{f.name}{'/' if f.is_dir() else ''}]({f.name})")
    return "\n".join(out) + "\n"


STATUS_RANK = {"lean": 0, "lean+paper": 1, "paper": 2, "computation": 3, "pending": 4, "withdrawn": 5}
LEADING = 4  # results shown with their statement for each subject of the state page


def lineage_order(items, results, leading=()):
    """Order the results of one subject so that each result that nothing improves comes first, followed by the
    results it improves (transitively), newest first. Roots listed in `leading` come first, in that order.
    Returns (result, depth) pairs."""
    ids = {r["id"] for r in items}
    by_id = {r["id"]: r for r in results}
    improved_by = defaultdict(list)
    for r in results:
        for x in r.get("improves", []):
            improved_by[x].append(r["id"])

    def num(rid):
        return int(rid.split("-")[1])

    def strength(r):
        return (not r.get("principal"), STATUS_RANK.get(r["status"], 9), -len(r.get("improves", [])), -num(r["id"]))

    rank = {rid: i for i, rid in enumerate(leading)}

    def root_key(r):
        return (rank.get(r["id"], len(rank)),) + strength(r)

    roots = sorted((r for r in items if not any(i in ids for i in improved_by[r["id"]])), key=root_key)
    seen, out = set(), []

    def walk(r, depth):
        seen.add(r["id"])
        out.append((r, depth))
        for x in sorted((x for x in r.get("improves", []) if x in ids), key=lambda x: -num(x)):
            if x not in seen:
                walk(by_id[x], depth + 1)

    for r in roots:
        if r["id"] not in seen:
            walk(r, 0)
    for r in sorted(items, key=root_key):  # only reached if `improves` had a cycle, which the check forbids
        if r["id"] not in seen:
            walk(r, 0)
    return out


def build_state(results, groups, phases, sources=None):
    """docs/state.md: what is proved, by subject, strongest first with the history beneath it."""
    sources = load_sources() if sources is None else sources
    phase_by_id = phase_of(phases)
    latest = [p for p in phases if p.get("kind") == "phase"][-1]
    by_group = defaultdict(list)
    for r in results:
        by_group[r.get("group")].append(r)
    out = [GENERATED_NOTE.format(src="docs/registry/*.toml, docs/data/groups.toml and docs/data/phases.toml"),
           "# State of the project\n",
           f"What is proved, by subject, through {latest['title']}. In each subject the results that no later result "
           "improves come first: those the [running review](../review/Review.html) cites for the subject, in its "
           "order, then principal results and kernel-verified statements. The results each one improves are listed "
           "beneath it, newest first, so the strongest statement is read before its history. "
           f"The first {LEADING} results of each subject are quoted with their statements; the "
           "[result index](results.md) gives every statement with its scope, Lean declarations and proofs, and the "
           "[subject index](groups.md) tabulates every result. Open questions and proposed tests are in "
           "[research directions](research-directions.md).\n",
           "Evidence labels follow the [verification guide](verification.md). A result marked † rests on a source not "
           "yet published after refereeing ([external sources](external-inputs.md)). Cross-model review is not "
           "independent human peer review.\n"]
    out.append("| Subject | Results | Leading statement |\n| --- | ---: | --- |")
    for g in groups:
        order = lineage_order(by_group.get(g["key"], []), results, g.get("leading", []))
        lead = order[0][0] if order else None
        out.append(f"| [{g['number']:02d} · {g['title']}](#{g['key']}) | {len(order)} | "
                   + (f"[{lead['id']}](results.md#{anchor(lead['id'])}) {md_cell(lead['title'])}" if lead else "")
                   + " |")
    out.append("")
    for g in groups:
        order = lineage_order(by_group.get(g["key"], []), results, g.get("leading", []))
        out.append(f'<a id="{g["key"]}"></a>\n')
        out.append(f"## {g['number']:02d} · {g['title']}\n")
        out.append(" ".join(g["summary"].split()) + "\n")
        quoted = 0
        rows = []
        for r, depth in order:
            mark = (" ★" if r.get("principal") else "") + (" †" if provisional_sources(r, sources) else "")
            ph = phase_by_id.get(r["id"])
            meta = f"{STATUS[r['status']]}" + (f" · {ph['title']}" if ph else "")
            link = f"[{r['id']}](results.md#{anchor(r['id'])})"
            if depth == 0 and quoted < LEADING:
                quoted += 1
                if rows:
                    out.append("\n".join(rows) + "\n")
                    rows = []
                out.append(f"### {r['id']} · {md_cell(r['title'])}{mark}\n")
                out.append(f"*{meta}* · [scope and proof](results.md#{anchor(r['id'])})\n")
                out.append(r["statement"].strip() + "\n")
                continue
            indent = "  " * depth
            prefix = "improves: " if depth else ""
            rows.append(f"{indent}- {prefix}{link} {md_cell(r['title'])}{mark} ({meta})")
        if rows:
            out.append("**Further results and their history**\n" if quoted else "")
            out.append("\n".join(rows) + "\n")
    return "\n".join(out)


CONSTANT_FIELDS = (("full_normality", "Normality"), ("simple_normality", "Simple normality"),
                   ("disjunctivity", "Disjunctivity"), ("discrepancy_status", "Discrepancy"),
                   ("digit_frequency_status", "Digit frequencies"), ("barrier_status", "Barriers"))


def constant_path(cid: str) -> str:
    return f"docs/constants/{cid.lower()}.md"


# Where a benchmark status comes from (docs/benchmarks/SCHEMA.md, Cohorts and Per-radix records). A status recorded
# in `control_provenance` was known before the program, together with what it implies; any other non-open status was
# established since, by a registered result of this project or by outside work, according to the evidence of that
# property. This labels where the recorded evidence comes from; it makes no claim of priority.
STATUS_FIELDS = ("full_normality", "simple_normality", "disjunctivity", "discrepancy_status")
IMPLIED_BY = {
    "proved_normal": {"full_normality": "proved_normal", "simple_normality": "proved_simply_normal",
                      "disjunctivity": "proved_disjunctive", "discrepancy_status": "zero_normal"},
    "proved_not_simply_normal": {"simple_normality": "proved_not_simply_normal", "full_normality": "proved_nonnormal"},
    "proved_nonnormal": {"full_normality": "proved_nonnormal"},
}
ORIGIN_MARK = {"project": "◆", "external": "◇"}


def _source_token(identifier):
    """The version-free core of a source identifier, e.g. 2612.01141 for "Hexagon 2612.01141v1"."""
    token = re.split(r"[\s:]", identifier.strip())[-1] if identifier else ""
    return re.sub(r"v[0-9]+$", "", token)


def status_origin(c, field, by_id, sources):
    """(origin, provisional) for one status of a benchmark constant. `origin` is None for an open status, "known"
    for one known before the program, "project" for one whose evidence is a registered result of this project and
    "external" for one resting on outside work. `provisional` is true when that evidence rests on a source not yet
    published after refereeing."""
    value = c.get(field, "open")
    if value == "open":
        return None, False
    prov = c.get("control_provenance") or {}
    if IMPLIED_BY.get(prov.get("status"), {}).get(field) == value:
        return "known", False
    record = next((r for r in c.get("radix_results", []) if isinstance(r, dict) and r.get("property") == field), None)
    evidence = record.get("evidence") if record else c.get("evidence")
    text = record.get("source", "") if record else ""
    cited = [by_id[m.group(0)] for m in ID_RE.finditer(text) if m.group(0) in by_id]
    # A status resting only on independent reconstructions of outside theorems is outside work.
    origin = "external" if evidence == "external" or (cited and all(r.get("reconstructs") for r in cited)) else "project"
    unsettled = [s for s in sources.values() if s.get("review_status") in external.UNSETTLED]
    provisional = (any(provisional_sources(by_id[m.group(0)], sources) for m in ID_RE.finditer(text)
                       if m.group(0) in by_id)
                   or any(_source_token(s.get("identifier", "")) and _source_token(s["identifier"]) in text
                          for s in unsettled))
    return origin, provisional


def build_constants(results):
    """docs/constants.md and one page per benchmark constant."""
    c_data, _ = load_benchmarks()
    if c_data is None:
        return {}
    by_id = {r["id"]: r for r in results}
    groups = {g["key"]: g for g in load_groups()}
    barriers = tomllib.loads((ROOT / "docs/atlas/barriers.toml").read_text(encoding="utf-8")).get("barrier", [])
    problems = tomllib.loads((ROOT / "docs/benchmarks/open-problems.toml").read_text(encoding="utf-8")).get("problem", [])
    as_of = c_data.get("meta", {}).get("status_as_of", "")
    files = {}
    index = [GENERATED_NOTE.format(src="docs/benchmarks/classical-constants.toml"),
             "# The 50 benchmark constants\n",
             f"The fixed roster of [docs/benchmarks/classical-constants.toml](benchmarks/classical-constants.toml), "
             f"statuses as of {as_of}. A status changes only when a registered result or a named published theorem "
             "establishes it ([format](benchmarks/SCHEMA.md)). Each page lists the registered results that name the "
             "constant, the barriers aimed at it and the open problems about it. The "
             "[progress page](benchmarks/progress.md) summarizes the statuses by objective. In the first four status "
             "columns, ◆ marks a status whose recorded evidence is a registered result of this project and that was not "
             "recorded as known before the program, ◇ one established since then by outside work, and † one whose "
             "evidence rests on a source not yet published after refereeing. The marks record where the evidence "
             "comes from, not priority.\n",
             "| ID | Constant | Category | " + " | ".join(label for _, label in CONSTANT_FIELDS) + " | Results |",
             "| --- | --- | --- | " + " | ".join("---" for _ in CONSTANT_FIELDS) + " | ---: |"]
    sources = load_sources()

    def marked(c, k):
        text = str(c.get(k, "")).replace("_", " ")
        if k not in STATUS_FIELDS:
            return text
        origin, provisional = status_origin(c, k, by_id, sources)
        return text + (f" {ORIGIN_MARK[origin]}" if origin in ORIGIN_MARK else "") + ("†" if provisional else "")

    for c in c_data["constant"]:
        cid = c["id"]
        frm = constant_path(cid)
        index.append(f"| [{cid}](constants/{cid.lower()}.md) | {md_cell(c['name'])} | {c['category'].replace('_', ' ')} | "
                     + " | ".join(marked(c, k) for k, _ in CONSTANT_FIELDS)
                     + f" | {len(c.get('registry_ids', []))} |")
        out = [GENERATED_NOTE.format(src="docs/benchmarks/classical-constants.toml"),
               f"# {cid} · {c['name']}\n",
               f"{c['formula']}. {c['arithmetic_nature'][:1].upper()}{c['arithmetic_nature'][1:]}; "
               f"category {c['category'].replace('_', ' ')}, {c['cohort']} cohort; radices: {c['radices_scope']}.\n",
               f"[All constants]({rel('docs/constants.md', frm)}) · "
               f"[Benchmark progress]({rel('docs/benchmarks/progress.md', frm)})\n",
               f"## Status as of {as_of}\n",
               "| Property | Status |\n| --- | --- |"]
        for k, label in CONSTANT_FIELDS:
            out.append(f"| {label} | {str(c.get(k, '')).replace('_', ' ')} |")
        out.append(f"| Evidence | {c.get('evidence', '')} |\n")
        if c.get("discrepancy_summary"):
            out.append("**Discrepancy.** " + " ".join(c["discrepancy_summary"].split()) + "\n")
        if c.get("notes"):
            out.append("**Notes.** " + " ".join(c["notes"].split()) + "\n")
        if c.get("radix_results"):
            out.append("**Per-radix results.** " + " · ".join(md_cell(x if isinstance(x, str) else
                       ", ".join(f"{k} {v}" for k, v in x.items())) for x in c["radix_results"]) + "\n")
        ids = [x for x in c.get("registry_ids", []) if x in by_id]
        if ids:
            out.append("## Registered results naming this constant\n")
            out.append("| ID | Result | Evidence | Subject |\n| --- | --- | --- | --- |")
            for rid in ids:
                r = by_id[rid]
                out.append(f"| [{rid}]({rel('docs/results.md', frm)}#{anchor(rid)}) | {md_cell(r['title'])} | "
                           f"{STATUS[r['status']]} | {md_cell(groups.get(r.get('group'), {}).get('title', ''))} |")
            out.append("")
        aimed = [b for b in barriers if cid in b.get("benchmarks", [])]
        if aimed:
            out.append("## Barriers aimed at this constant\n")
            for b in aimed:
                out.append(f"- [{b['id']}]({rel('docs/barriers.md', frm)}#{b['id'].lower()}) · {md_cell(b['name'])} "
                           f"({b['evidence_level']})")
            out.append("")
        open_ = [p for p in problems if cid in p.get("bc_ids", [])]
        if open_:
            out.append("## Open problems\n")
            for p in open_:
                out.append(f"- **{p['id']}** · {md_cell(p['title'])} ({p.get('project_status', '')}). "
                           + md_cell(p.get("open_part", "")))
            out.append("")
        if c.get("external_sources"):
            out.append("## Published results used\n")
            out.extend(f"- {md_cell(s)}" for s in c["external_sources"])
            out.append("")
        files[frm] = "\n".join(out)
    files["docs/constants.md"] = "\n".join(index) + "\n"
    return files


BARRIER_CATEGORIES = {
    "proof_mechanism_limitation": "Limitations of a proof mechanism",
    "information_limitation": "Limitations of the available information",
    "actual_restriction": "Restrictions on the actual numbers",
    "transfer_counterexample": "Counterexamples to a transfer",
    "equivalence_reformulation": "Equivalent reformulations",
}


def build_barriers(results):
    frm = "docs/barriers.md"
    data = tomllib.loads((ROOT / "docs/atlas/barriers.toml").read_text(encoding="utf-8"))
    barriers = data.get("barrier", [])
    known = {r["id"] for r in results}
    out = [GENERATED_NOTE.format(src="docs/atlas/barriers.toml"),
           "# Barrier atlas\n",
           f"The {len(barriers)} barriers of [docs/atlas/barriers.toml](atlas/barriers.toml) "
           f"(status as of {data.get('meta', {}).get('status_as_of', '')}; format in "
           "[BARRIERS_SCHEMA.md](atlas/BARRIERS_SCHEMA.md)). Each records a rigorous limitation: which method or "
           "transfer it blocks, for which target property, the witness or bound, and what a proof would need to "
           "bypass it. A barrier blocks a method; it does not settle the property. The atlas changes no benchmark "
           "status. Cross-model review is not independent human peer review.\n",
           "| Category | Barriers |\n| --- | ---: |"]
    for key, title in BARRIER_CATEGORIES.items():
        n = sum(1 for b in barriers if b["category"] == key)
        out.append(f"| [{title}](#{key.replace('_', '-')}) | {n} |")
    out.append("")
    for key, title in BARRIER_CATEGORIES.items():
        out.append(f'<a id="{key.replace("_", "-")}"></a>\n')
        out.append(f"## {title}\n")
        for b in (b for b in barriers if b["category"] == key):
            out.append(f'<a id="{b["id"].lower()}"></a>\n')
            out.append(f"### {b['id']} · {md_cell(b['name'])}\n")
            out.append(f"**Evidence:** {b['evidence_level']} · **Target:** {md_cell(b['target_property'])}\n")
            out.append(f"**Blocked mechanism.** {md_cell(b['blocked_mechanism'])}\n")
            out.append(f"**Statement.** {md_cell(b['statement'])}\n")
            out.append(f"**Witness or bound.** {md_cell(b['witness_or_bound'])}\n")
            out.append(f"**To bypass.** {md_cell(b['bypass_conditions'])}\n")
            refs = []
            if b.get("lean_scope"):
                refs.append(f"- **Lean scope:** {md_cell(b['lean_scope'])}")
            ids = [x for x in b.get("registry_ids", []) if x in known]
            if ids:
                refs.append("- **Results:** " + " · ".join(f"[{x}](results.md#{anchor(x)})" for x in ids))
            bench = b.get("benchmarks", [])
            if bench:
                refs.append("- **Benchmarks:** " + " · ".join(
                    f"[{x}](constants/{x.lower()}.md)" if x.startswith("BC-") else x for x in bench))
            if b.get("sources"):
                refs.append("- **Sources:** " + " · ".join(
                    path_link(s, frm) if (ROOT / s.partition("#")[0]).exists() else f"`{s}`" for s in b["sources"]))
            if refs:
                out.append("\n".join(refs) + "\n")
    return "\n".join(out)


def build_open_problems_block():
    """The tracked open problems, for the generated block of docs/research-directions.md."""
    frm = "docs/research-directions.md"
    data = tomllib.loads((ROOT / "docs/benchmarks/open-problems.toml").read_text(encoding="utf-8"))
    out = ["## Open problems tracked by the project\n",
           "Generated from [docs/benchmarks/open-problems.toml](benchmarks/open-problems.toml) "
           "([format](benchmarks/OP-SCHEMA.md)). *Project status* records what this repository has established; it "
           "never changes because of a finite computation, a conditional theorem or a cross-model review. Earlier "
           "discussion is kept in the [Phase 46 snapshot](open-problems.md).\n"]
    for p in data.get("problem", []):
        out.append(f"### {p['id']} · {md_cell(p['title'])}\n")
        facts = [f"**Project status:** {md_cell(p.get('project_status', ''))}"]
        if p.get("internal_evidence"):
            facts.append(f"**Evidence of internal progress:** {md_cell(p['internal_evidence'])}")
        if p.get("bc_ids"):
            facts.append("**Constants:** " + " · ".join(f"[{x}](constants/{x.lower()}.md)" for x in p["bc_ids"]))
        out.append(" · ".join(facts) + "\n")
        out.append(md_cell(p.get("statement", "")) + "\n")
        for key, label in (("resolved_part", "Resolved"), ("open_part", "Open"), ("internal_progress", "Progress here")):
            if p.get(key):
                out.append(f"- **{label}.** {md_cell(p[key])}")
        if p.get("registry_ids"):
            out.append("- **Results:** " + " · ".join(f"[{x}](results.md#{anchor(x)})" for x in p["registry_ids"]))
        if p.get("barrier_ids"):
            out.append("- **Barriers:** " + " · ".join(f"[{x}](barriers.md#{x.lower()})" for x in p["barrier_ids"]))
        out.append("")
    return "\n".join(out)


def build_external_inputs(results, sources):
    frm = "docs/external-inputs.md"
    users = defaultdict(list)
    for r in results:
        for k in r.get("input_sources", []):
            users[k].append(r["id"])
    out = [GENERATED_NOTE.format(src="docs/data/external-inputs.toml and docs/registry/*.toml"),
           "# External sources of registered results\n",
           "Some registered results combine a proof in this repository with a theorem from another author's paper. "
           "This page lists every such source whose refereeing status matters, and the results that rest on it. "
           "A result resting on a source that has not been published after refereeing is marked *Provisional* in the "
           "[result index](results.md) and on its site page. Its evidence label is unchanged: the label describes the "
           "repository's own part of the argument.\n",
           "**Policy.** A source counts as published when a refereed publication of the cited work has been "
           "identified, from the journal or from arXiv or Crossref metadata, and recorded with its reference or DOI. "
           "Where the published numbering has not been compared with the cited version, the entry says so. A new "
           "preprint version, a conference talk or a cross-model review does not count; cross-model review is not "
           "independent human peer review. `python3 scripts/check_external_inputs.py --online` asks arXiv for "
           "journal references, DOIs, new versions and withdrawals, and reports them; it never changes the register. "
           "When a publication is identified, the register entry is set to `review_status = \"published\"` with "
           "`published_ref` or `doi`, and the next `python3 scripts/portal.py build` removes the marks. "
           "Format: [registry schema](registry/SCHEMA.md#external-sources).\n"]
    counts = defaultdict(int)
    for src in sources.values():
        counts[src.get("review_status")] += 1
    out.append("| Status | Sources | Results resting on them |\n| --- | --- | --- |")
    for status, title in REVIEW_HEADINGS.items():
        n_res = len({rid for k, src in sources.items() if src.get("review_status") == status for rid in users[k]})
        out.append(f"| {title} | {counts[status]} | {n_res} |")
    out.append("")
    for status, title in REVIEW_HEADINGS.items():
        group = sorted((src for src in sources.values() if src.get("review_status") == status),
                       key=lambda src: src["key"])
        if not group:
            continue
        out.append(f"## {title}\n")
        for src in group:
            ident = f"[{src['identifier']}]({src['url']})" if src.get("url") else src["identifier"]
            out.append(f'<a id="{src["key"]}"></a>\n')
            out.append(f"### {src['authors']}, *{' '.join(src['title'].split())}*\n")
            facts = [f"**Source:** {ident}", f"**Last checked:** {src['checked']}"]
            if src.get("published_ref"):
                facts.append(f"**Published:** {' '.join(src['published_ref'].split())}")
            if src.get("doi"):
                facts.append(f"**DOI:** [{src['doi']}](https://doi.org/{src['doi']})")
            out.append(" · ".join(facts) + "\n")
            if src.get("notes"):
                out.append(" ".join(src["notes"].split()) + "\n")
            ids = sorted(users[src["key"]], key=lambda x: (x[:2], int(x[3:])))
            out.append("**Results resting on it:** " + (" · ".join(f"[{x}](results.md#{anchor(x)})" for x in ids)
                                                        if ids else "none at present") + "\n")
    return "\n".join(out).rstrip() + "\n"


def build_module_directory(entries):
    """docs/theorems-by-module.md: every named public theorem and lemma, by Lean module in source order.

    This is the list that `scripts/readme_theorems.lean` kept collapsed in the README until December 2026, with links
    rewritten relative to docs/."""
    rows = sorted(entries, key=lambda e: (e["file"], e["line"]))
    out = [GENERATED_NOTE.format(src="docs/data/declarations.json"),
           "# Declarations by Lean module\n",
           f"Every named public theorem and lemma of the Lean library, {len(rows)} in all, by module in alphabetical "
           "order and by source line within a module. Each name links to its source line. The same declarations are "
           "grouped by mathematical topic, with their docstrings and the results that cite them, in the "
           "[declaration directory](theorems.md). The modules form the build units of "
           "[docs/data/lean-units.toml](data/lean-units.toml) ([build units](verification.md#build-units)).\n"]
    line, previous = "", None
    for e in rows:
        if e["file"] != previous:
            if line:
                out.append(line)
            title = e["file"].removeprefix("NormalityChecker/").removesuffix(".lean")
            line, previous = f"- **{title}** · ", e["file"]
        else:
            line += " · "
        line += f"[{e['label']}](../{e['file']}#L{e['line']})"
    if line:
        out.append(line)
    return "\n".join(out) + "\n"


def status_facts(results, entries, phases):
    """The counts shown in the README status line and on the site's home page."""
    posted = tomllib.loads((ROOT / "papers/alphaxiv-records.toml").read_text(encoding="utf-8")).get("record", [])
    c_data, _ = load_benchmarks()
    return {"results": len(results), "declarations": len(entries), "preprints": len(posted),
            "latest": [p for p in phases if p.get("kind") == "phase"][-1],
            "as_of": c_data.get("meta", {}).get("status_as_of", "") if c_data else ""}


def build_status_block(results, entries, phases):
    """The status line of the README, from the registry, the manifest, the chronology and the benchmarks."""
    facts = status_facts(results, entries, phases)
    latest, as_of = facts["latest"], facts["as_of"]
    parts = [f"{facts['results']} registered results ([by subject](docs/groups.md), [index](docs/results.md))",
             f"{facts['declarations']:,} Lean theorems and lemmas ([directory](docs/theorems.md))",
             f"{facts['preprints']} preprints in the archived alphaXiv ledger ([papers](#research-papers))",
             f"research through {latest['title']} ([chronology](docs/chronology.md))"]
    if as_of:
        parts.append(f"benchmark statuses as of {as_of} ([benchmarks](docs/benchmarks/progress.md))")
    badge = (f"[![Lean verification]({REPO}/actions/workflows/lean.yml/badge.svg)]"
             f"({REPO}/actions/workflows/lean.yml)")
    return "**Status.** " + " · ".join(parts) + ".\n\n" + badge


def build_theorems(entries, topics, results):
    frm = "docs/theorems.md"
    by_module = defaultdict(list)
    for e in entries:
        by_module[e["file"][len("NormalityChecker/"):-len(".lean")]].append(e)
    used_by = defaultdict(list)
    for r in results:
        for n in r.get("lean", []):
            used_by[n].append(r["id"])
    out = [GENERATED_NOTE.format(src="docs/data/declarations.json and docs/data/topics.toml"),
           "# Complete declaration directory\n",
           f"Every named public theorem and lemma of the Lean library, {len(entries)} in all, grouped by "
           "mathematical topic and then by module. Each name links to its source line. The summary is the first "
           "sentence of the docstring; the Lean statement is authoritative. Result identifiers mark declarations "
           "cited in the [curated index](results.md). The machine-readable manifest is "
           "[declarations.json](data/declarations.json). The same list ordered by Lean module is "
           "[theorems-by-module.md](theorems-by-module.md).\n",
           "Declaration counts describe the size of the library, not the mathematical significance of its results.\n"]
    toc = []
    for key, t in topics.items():
        n = sum(len(by_module.get(m, [])) for m in t["modules"])
        toc.append(f"- [{t['title']}](#{slug(t['title'])}) · {n} declarations")
    out.append("\n".join(toc) + "\n")
    for key, t in topics.items():
        out.append(f"## {t['title']}\n")
        for m in sorted(t["modules"], key=str.lower):
            items = by_module.get(m)
            if not items:
                continue
            out.append(f"### {m}\n")
            out.append(f"[`NormalityChecker/{m}.lean`]({rel(f'NormalityChecker/{m}.lean', frm)})\n")
            out.append("| Declaration | Summary |\n| --- | --- |")
            for e in items:
                ids = " ".join(f"[{i}](results.md#{anchor(i)})" for i in used_by.get(e["name"], []))
                tag = f" {ids}" if ids else ""
                out.append(f"| [`{e['name'].removeprefix('NormalityChecker.')}`]({rel(e['file'], frm)}#L{e['line']})"
                           f"{tag} | {first_sentence(e['doc'])} |")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# docs/figures.md

def picture(fig, frm, width=None):
    w = f' width="{width}"' if width else ""
    alt = fig["alt"].replace('"', "&quot;")
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{rel(fig["dark"], frm)}">\n'
            f'  <img src="{rel(fig["light"], frm)}" alt="{alt}"{w}>\n</picture>')


def build_figures(figures):
    frm = "docs/figures.md"
    prov = {"theorem": "Theorem consequence", "exact": "Exact finite computation",
            "illustration": "Numerical illustration, not evidence"}
    out = [GENERATED_NOTE.format(src="assets/figures/figures.json"),
           "# Figures\n",
           "Each figure is generated, together with its data, by a standard-library Python script. "
           "Run `python3 scripts/figures/build.py` to regenerate all of them and `--check` to verify the committed "
           "files. Every figure carries a provenance label: a *theorem consequence* shows values implied by a "
           "stated theorem, an *exact finite computation* uses rational arithmetic on a finite range, and a "
           "*numerical illustration* is a finite sample that is not evidence for any limit statement.\n",
           "**Colour convention.** Aqua marks normality and uniform distribution. Orange marks resonance, "
           "concentration and exact positive discrepancy. Violet marks an arithmetic barrier. Grey hatching marks "
           "unresolved conditions. Blue is used for neutral exact data. Pages switch between light and dark "
           "variants automatically. Light-theme PDFs for manuscripts are in [assets/figures/pdf](../assets/figures/pdf).\n"]
    out.append("\n".join(f"{f['number']}. [{f['title']}](#{f['slug']})" for f in figures) + "\n")
    for f in figures:
        out.append(f'<a id="{f["slug"]}"></a>\n')
        out.append(f"## Figure {f['number']}. {f['title']}\n")
        out.append(picture(f, frm) + "\n")
        out.append(f"**{prov[f['provenance']]}.** " + " ".join(f["caption"].split()) + "\n")
        res = " · ".join(f"[{r}](results.md#{anchor(r)})" for r in f["results"])
        files = [f"[light SVG]({rel(f['light'], frm)})", f"[dark SVG]({rel(f['dark'], frm)})",
                 f"[PDF]({rel(f['pdf'], frm)})", f"[generator]({rel(f['script'], frm)})"]
        files += [f"[{pathlib.PurePosixPath(d).name}]({rel(d, frm)})" for d in f["data"]]
        out.append(f"Results: {res} · Files: {' · '.join(files)}\n")
        out.append(f"<details>\n<summary>Text description</summary>\n\n{f['alt']}\n\n</details>\n")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# README papers block

def paper_label(p) -> str:
    """Status shown to readers: the registry status, with a research note marked as such."""
    label = PAPER_LABEL[p["status"]]
    if (p.get("metadata") or {}).get("status") == "research note":
        return f"Research note, {label[0].lower()}{label[1:]}"
    return label


def load_alphaxiv_records() -> dict[str, str]:
    """Map permanent manuscript id -> verified alphaXiv URL from papers/alphaxiv-records.toml."""
    path = ROOT / "papers" / "alphaxiv-records.toml"
    if not path.is_file():
        return {}
    out = {}
    for rec in tomllib.loads(path.read_text(encoding="utf-8")).get("record", []):
        rid = str(rec.get("id", "")).strip()
        url = str(rec.get("alphaxiv", "")).strip()
        if rid and url.startswith("https://www.alphaxiv.org/"):
            out[rid] = url
    return out


def paper_files(p, frm="README.md", alphaxiv_map=None):
    d = rel(p["dir"], frm)
    if p["layout"] == "released":
        parts = [("PDF", "paper.pdf"), ("LaTeX", "paper.tex"), ("References", "references.bib"),
                 ("Reviewer guide", "REVIEW.md")]
    else:
        parts = [("PDF", "paper.pdf"), ("LaTeX", "paper.tex"), ("Verification map", "VERIFICATION.md"),
                 ("Ledger", "LEDGER.md")]
    links = [f"[{name}]({d}/{f})" for name, f in parts]
    if alphaxiv_map and p.get("current"):
        mid = str((p.get("metadata") or {}).get("id") or p.get("number", "")).strip()
        if mid in alphaxiv_map:
            links.append(f"[alphaXiv]({alphaxiv_map[mid]})")
    return " · ".join(links)


def build_papers_block(papers):
    frm = "README.md"
    alphaxiv_map = load_alphaxiv_records()
    current = sorted((p for p in papers if p["current"]), key=paper_key)
    old = sorted((p for p in papers if not p["current"]), key=paper_key)
    rows = ["| | Manuscript | Version | Results | Status | Files |", "| --- | --- | --- | --- | --- | --- |"]
    for p in current:
        ids = " ".join(f"[{x}](docs/results.md#{anchor(x)})" for x in p["principal"])
        retained = f" (retained in `{CANDIDATE_TAG}`)" if p["layout"] == "released" else ""
        rows.append(f"| {p['number']} | **{p['title']}** | {p['version']}{retained} | {ids} | "
                    f"{paper_label(p)} | {paper_files(p, alphaxiv_map=alphaxiv_map)} |")
    out = ["\n".join(rows)]
    if old:
        hist = ["| | Superseded manuscript | Version | Replaced by | Files |", "| --- | --- | --- | --- | --- |"]
        for p in old:
            new = dir_name(p["superseded_by"])
            hist.append(f"| {p['number']} | {p['title']} | {p['version']} | [{new}]({p['superseded_by']}) | "
                        f"{paper_files(p)} |")
        out.append(f"Superseded versions stay unchanged at release tags [`manuscripts-v1.0.0`]({REPO}/releases/tag/"
                   f"manuscripts-v1.0.0) and [`{RELEASED_TAG}`]({REPO}/releases/tag/{RELEASED_TAG}).\n\n"
                   + "\n".join(hist))
    return "\n\n".join(out)


EVIDENCE_LABEL = {"lean": "Kernel-verified", "lean+paper": "Lean-supported paper proof", "paper": "Paper proof",
                  "computation": "Finite certificate"}
# Section of docs/survey.md that surveys each family.
FAMILY_SURVEY = {
    "ST": "stoneham-polynomial-images-and-products", "LS": "localized-logarithms-and-polylogarithms",
    "MW": "polynomial-weights-and-masked-supports", "CR": "cyclotomic-resonance-and-signed-expansions",
    "DS": "exact-discrepancy-and-symbolic-spectra", "AC": "rational-orbit-certificates",
    "CC": "classical-constant-arithmetic", "SY": "iv-designing-the-distribution-through-rational-insertions",
    "OP": "v-arithmetic-operations-and-all-prime-support",
    "GF": "vi-arithmetic-generating-functions-and-coefficient-transfer",
}


def build_families_block(results, papers):
    """Evidence counts per result family, straight from the registry."""
    cols = list(EVIDENCE_LABEL.values())
    rows = ["| Family | Registered results | " + " | ".join(cols) + " | Manuscripts | Survey |",
            "| --- | ---: | " + " | ".join("---:" for _ in cols) + " | --- | --- |"]
    for fam, (name, _) in FAMILIES.items():
        mine = [r for r in results if r["id"][:2] == fam]
        count = {k: sum(1 for r in mine if r["status"] == k) for k in EVIDENCE_LABEL}
        owners = {paper_of(r["id"], papers)["number"] for r in mine if paper_of(r["id"], papers)}
        nums = ", ".join(sorted(owners, key=roman_value)) or "none yet"
        ids = f"{mine[0]['id']} to {mine[-1]['id']}"
        rows.append(f"| **{name}** | [{len(mine)}](docs/results.md#{anchor(mine[0]['id'])}) ({ids}) | "
                    + " | ".join(str(count[k]) for k in EVIDENCE_LABEL)
                    + f" | {nums} | [survey](docs/survey.md#{FAMILY_SURVEY[fam]}) |")
    return "\n".join(rows)


def embedded_figure(f, frm):
    short = f.get("summary") or first_sentence(f["caption"], limit=400).replace("\\|", "|")
    return (f'<p align="center">\n{picture(f, frm, width=640)}\n</p>\n\n'
            f'<sub>Figure {f["number"]}. {short} [Caption, data and generator]({rel("docs/figures.md", frm)}#{f["slug"]})</sub>')


def replace_block(text, name, body):
    pattern = re.compile(rf"(<!-- BEGIN {re.escape(name)} -->\n)(.*?)(\n?<!-- END {re.escape(name)} -->)", re.S)
    m = pattern.search(text)
    if not m:
        return text
    return text[: m.start()] + m.group(1) + body + "\n" + f"<!-- END {name} -->" + text[m.end():]


# ---------------------------------------------------------------------------
# docs/benchmarks/progress.md and benchmark checks

BENCH_SCHEMA_VERSION = 2
BENCH_CATS = (
    ("algebraic", "Algebraic irrationals"),
    ("logarithmic_and_pi", "Logarithms, π and Gelfond–Schneider values"),
    ("exponential_and_bessel", "Exponential, Gamma and Bessel values"),
    ("zeta_and_l_values", "Zeta and Dirichlet L-values"),
    ("q_series_and_modular", "q-series, theta and modular values"),
    ("lambert_and_divisor", "Lambert and divisor series"),
    ("continued_fraction_and_mahler", "Continued-fraction and Mahler-type numbers"),
    ("synthetic_classical", "Classical normal-number constructions"),
)
BENCH_CAT_MAP = dict(BENCH_CATS)
BENCH_EVIDENCE_LABEL = {
    "lean": "Kernel-verified",
    "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof",
    "external": "External input",
    "open": "Open",
}
BENCH_REPOSITORY_EVIDENCE = ("lean", "lean+paper", "paper")
BENCH_DISPLAY = {
    "proved_normal": "normal",
    "proved_nonnormal": "nonnormal",
    "proved_simply_normal": "simply normal",
    "proved_not_simply_normal": "not simply normal",
    "radix_dependent": "depends on radix",
    "proved_disjunctive": "disjunctive",
    "proved_non_disjunctive": "not disjunctive",
    "zero_normal": "*D*<sub>*N*</sub> → 0",
    "exact_positive": "exact *D*<sub>∞</sub> ∈ (0, 1)",
    "strict_upper_bound": "*D*⁺ < 1",
    "maximal_K_b": "*D*<sub>*N*</sub> → 1 (in *K*<sub>*b*</sub>)",
    "exact_law": "exact law",
    "nontrivial_bound": "nontrivial bound",
    "classified": "classified",
    "partial": "partial",
    "open": "open",
    "resolved": "resolved",
    "barrier_proved": "barrier proved",
    "no_barrier_recorded": "none recorded",
}
BENCH_PROPERTY_LABEL = {
    "full_normality": "normality",
    "simple_normality": "simple normality",
    "disjunctivity": "disjunctivity",
    "discrepancy_status": "discrepancy",
    "digit_frequency_status": "digit frequencies",
}
BENCH_COHORT_LABEL = {
    "control": "Control/reference constants",
    "unresolved": "Initially unresolved targets",
}
# The cohort of every constant is fixed (SCHEMA.md, "Cohorts"); these sets are the
# control cohort and must agree with the `cohort` field of classical-constants.toml.
# Basis (a): a named theorem published before the research program decides the
# scope-radix normality question.
BENCH_CONTROL_THEOREM = frozenset({"BC-34", "BC-40", "BC-47", "BC-48", "BC-49"})
# Basis (b): the defining series is an explicit lacunary 0–1 expansion in the scope
# radix, so nonnormality is read directly off the digits.
BENCH_CONTROL_EXPLICIT = frozenset({"BC-33", "BC-45", "BC-46"})
BENCH_CONTROL_IDS = BENCH_CONTROL_THEOREM | BENCH_CONTROL_EXPLICIT
BENCH_PROGRAM_START_YEAR = 2026
# `control_provenance` records the pre-program classification of a control constant,
# separately from `radix_results`, which records current per-property evidence only.
BENCH_CP_FIELDS = ("basis", "property", "status", "source")
BENCH_CP_BASIS = {
    "published_theorem": ("Published theorem before the program", BENCH_CONTROL_THEOREM),
    "explicit_digits": ("Explicit lacunary 0–1 digits", BENCH_CONTROL_EXPLICIT),
}

BENCH_C_ENUM = {
    "cohort": set(BENCH_COHORT_LABEL),
    "full_normality": {"proved_normal", "proved_nonnormal", "open"},
    "simple_normality": {"proved_simply_normal", "proved_not_simply_normal", "radix_dependent", "open"},
    "disjunctivity": {"proved_disjunctive", "proved_non_disjunctive", "open"},
    "discrepancy_status": {"zero_normal", "exact_positive", "strict_upper_bound", "maximal_K_b", "open"},
    "digit_frequency_status": {"exact_law", "nontrivial_bound", "open"},
    "barrier_status": {"resolved", "barrier_proved", "no_barrier_recorded"},
    "evidence": set(BENCH_EVIDENCE_LABEL),
}
BENCH_STATUS_FIELDS = ("full_normality", "simple_normality", "disjunctivity", "discrepancy_status")
BENCH_F_ENUM = {
    k: (v | {"classified", "partial"}) if k in BENCH_STATUS_FIELDS or k == "digit_frequency_status" else v
    for k, v in BENCH_C_ENUM.items() if k != "cohort"
}
BENCH_C_FIELDS = (
    "id", "name", "formula", "category", "cohort", "arithmetic_nature", "radices_scope",
    "full_normality", "simple_normality", "disjunctivity", "discrepancy_status",
    "digit_frequency_status", "barrier_status", "evidence", "discrepancy_summary",
    "registry_ids", "external_sources", "control_provenance", "radix_results", "notes",
)
BENCH_F_FIELDS = (
    "id", "name", "definition", "radices_scope", "full_normality",
    "simple_normality", "disjunctivity", "discrepancy_status", "digit_frequency_status",
    "barrier_status", "evidence", "registry_ids", "external_sources", "summary", "open_frontier",
)
BENCH_RR_FIELDS = ("radix", "property", "status", "evidence", "source")
BENCH_RR_PROPERTIES = BENCH_STATUS_FIELDS + ("digit_frequency_status",)
BENCH_RR_STATUS = {p: BENCH_C_ENUM[p] - {"open", "radix_dependent"} for p in BENCH_RR_PROPERTIES}
BENCH_RR_EVIDENCE = ("lean", "lean+paper", "paper", "external")
# Strongest first; used to compare a per-property label with the entry-level label.
BENCH_EVIDENCE_RANK = {ev: i for i, ev in enumerate(BENCH_RR_EVIDENCE)}
BENCH_BASE_RE = re.compile(r"base (?:[2-9]|[1-9]\d+)")
BENCH_ALL_BASES = "all integer bases b ≥ 2"
BENCH_C_SCOPES = (BENCH_BASE_RE.pattern, BENCH_ALL_BASES)
BENCH_F_SCOPES = (BENCH_BASE_RE.pattern, BENCH_ALL_BASES, r"construction radix b")
BENCH_BAD_CHAR_RE = re.compile(r"[\\$*`|]")
BENCH_YEAR_RE = re.compile(r"\b(?:1[5-9]|20)\d{2}\b")
BENCH_ID_RE = re.compile(r"\b(?:BC|BF)-\d{2,}\b")
BENCH_C_FILE = "docs/benchmarks/classical-constants.toml"
BENCH_F_FILE = "docs/benchmarks/arithmetic-families.toml"


def load_benchmarks():
    c_path = ROOT / BENCH_C_FILE
    f_path = ROOT / BENCH_F_FILE
    if not (c_path.exists() and f_path.exists()):
        return None, None
    return (
        tomllib.loads(c_path.read_text(encoding="utf-8")),
        tomllib.loads(f_path.read_text(encoding="utf-8")),
    )


def bench_years(text: str) -> list[int]:
    return [int(m.group(0)) for m in BENCH_YEAR_RE.finditer(text)]


def bench_is_pre_program(text: str) -> bool:
    """True when `text` carries a four-digit year and every such year precedes the program.

    Requiring every year (not just one) to be early keeps a 2026 citation from passing on
    an incidental four-digit number such as 1729 inside it.
    """
    years = bench_years(text)
    return bool(years) and all(y < BENCH_PROGRAM_START_YEAR for y in years)


def bench_evidence_covers(e, prop):
    """Whether the entry-level `evidence` of a constant or family covers `prop`.

    The four status fields are always covered. `digit_frequency_status` is covered for
    families and for constants with scope "all integer bases b ≥ 2" (no single-radix record
    can carry an all-bases bound), and for `exact_law`, which is proved together with the
    simple normality value it decides. A single-base `nontrivial_bound` carries its evidence
    in a scope-radix `radix_results` record instead.
    """
    if prop in BENCH_STATUS_FIELDS:
        return True
    if prop != "digit_frequency_status":
        return False
    if "radix_results" not in e or not BENCH_BASE_RE.fullmatch(e["radices_scope"]):
        return True
    return e.get(prop) == "exact_law"


def bench_property_evidence(e, prop):
    """Evidence label for one property of a constant (or family) in its scope.

    A `radix_results` record for the property in the scope radix gives the label of that
    property alone. Otherwise the entry-level `evidence` (the weakest label) is used when it
    covers the property, and "open" when no evidence is recorded for it. The pre-program
    classification of a control constant is kept in `control_provenance`, never here.
    """
    if e.get(prop) == "open":
        return "open"
    for r in e.get("radix_results", []):
        if r["radix"] == e["radices_scope"] and r["property"] == prop:
            return r["evidence"]
    return e["evidence"] if bench_evidence_covers(e, prop) else "open"


def bench_radix_consistency(props):
    """Implications between decided values recorded for one radix (missing = undecided)."""
    errs = []
    fn = props.get("full_normality")
    sn = props.get("simple_normality")
    dj = props.get("disjunctivity")
    ds = props.get("discrepancy_status")
    df = props.get("digit_frequency_status")
    if fn == "proved_normal":
        for k, want in (("simple_normality", "proved_simply_normal"), ("disjunctivity", "proved_disjunctive"),
                        ("discrepancy_status", "zero_normal"), ("digit_frequency_status", "exact_law")):
            if props.get(k) not in (None, want):
                errs.append(f"full_normality=proved_normal conflicts with {k}={props[k]}")
    if ds == "zero_normal" and fn != "proved_normal":
        errs.append("discrepancy_status=zero_normal requires full_normality=proved_normal in the same radix")
    if (sn == "proved_not_simply_normal" or dj == "proved_non_disjunctive"
            or ds in ("exact_positive", "maximal_K_b")) and fn != "proved_nonnormal":
        errs.append("a negative simple normality, disjunctivity or discrepancy value requires "
                    "full_normality=proved_nonnormal in the same radix")
    if sn == "proved_simply_normal" and df not in (None, "exact_law"):
        errs.append("simple_normality=proved_simply_normal requires digit_frequency_status=exact_law")
    if df == "exact_law" and sn is None:
        errs.append("digit_frequency_status=exact_law requires a simple_normality record in the same radix")
    return errs


def bench_cohort_counts(constants):
    """Per-objective counts for the two cohorts (used by the generated progress table)."""
    def obj1(e):
        return [p for p, v in (("full_normality", "proved_normal"), ("simple_normality", "proved_simply_normal"))
                if e[p] == v]

    def obj2(e):
        hits = []
        if e["full_normality"] == "proved_nonnormal":
            hits.append("full_normality")
        if e["simple_normality"] == "proved_not_simply_normal":
            hits.append("simple_normality")
        if e["disjunctivity"] == "proved_non_disjunctive":
            hits.append("disjunctivity")
        if e["discrepancy_status"] == "maximal_K_b":
            hits.append("discrepancy_status")
        return hits

    def obj3(e):
        return ["discrepancy_status"] if e["discrepancy_status"] != "open" else []

    def obj3f(e):
        return ["digit_frequency_status"] if e["digit_frequency_status"] != "open" else []

    rows = []
    for label, fn in (
        ("Objective 1 (normality / simple normality)", obj1),
        ("Objective 2 (nonnormality)", obj2),
        ("Objective 3 (discrepancy)", obj3),
        ("Objective 3 (digit-frequency law or bound)", obj3f),
    ):
        ctrl = [e for e in constants if e["cohort"] == "control" and fn(e)]
        unres = [e for e in constants if e["cohort"] == "unresolved" and fn(e)]
        repo, ext = [], []
        for e in unres:
            labels = {p: bench_property_evidence(e, p) for p in fn(e)}
            if any(v in BENCH_REPOSITORY_EVIDENCE for v in labels.values()):
                repo.append(e)
            elif all(v == "external" for v in labels.values()):
                ext.append(e)
            else:
                # Never credit a property without recorded evidence to external input.
                missing = sorted(p for p, v in labels.items() if v not in BENCH_RR_EVIDENCE)
                raise ValueError(f"{e['id']}: no evidence recorded for {', '.join(missing)} ({label})")
        rows.append((label, ctrl, unres, repo, ext))
    ctrl = [e for e in constants if e["cohort"] == "control" and e["barrier_status"] == "barrier_proved"]
    unres = [e for e in constants if e["cohort"] == "unresolved" and e["barrier_status"] == "barrier_proved"]
    rows.append(("Objective 4 (rigorous limitations)", ctrl, unres, list(unres), []))
    return rows


def build_benchmarks_progress(c_data, f_data):
    frm = "docs/benchmarks/progress.md"
    constants = c_data.get("constant", [])
    families = f_data.get("family", [])
    status_as_of = c_data.get("meta", {}).get("status_as_of", "")
    results_md = rel("docs/results.md", frm)

    def reg_links(rids):
        if not rids:
            return "—"
        return " ".join(f"[{rid}]({results_md}#{anchor(rid)})" for rid in rids)

    def link_ids(text):
        return ID_RE.sub(lambda m: f"[{m.group(0)}]({results_md}#{anchor(m.group(0))})", text)

    def ids_of(entries):
        return ", ".join(e["id"] for e in entries) if entries else "—"

    obj1 = sum(1 for e in constants if e["full_normality"] == "proved_normal" or e["simple_normality"] == "proved_simply_normal")
    obj2 = sum(1 for e in constants if e["full_normality"] == "proved_nonnormal"
               or e["simple_normality"] == "proved_not_simply_normal"
               or e["disjunctivity"] == "proved_non_disjunctive"
               or e["discrepancy_status"] == "maximal_K_b")
    obj3 = sum(1 for e in constants if e["discrepancy_status"] != "open")
    obj3f = sum(1 for e in constants if e["digit_frequency_status"] != "open")
    obj4 = sum(1 for e in constants if e["barrier_status"] == "barrier_proved")
    all_open = sum(1 for e in constants if all(e[k] == "open" for k in BENCH_RR_PROPERTIES))
    control = [e for e in constants if e["cohort"] == "control"]
    unresolved = [e for e in constants if e["cohort"] == "unresolved"]

    out = [
        GENERATED_NOTE.format(src="docs/benchmarks/classical-constants.toml and docs/benchmarks/arithmetic-families.toml"),
        "# Benchmark progress\n",
        f"**Status as of:** {status_as_of}. Generated from [classical-constants.toml](classical-constants.toml) "
        f"({len(constants)} fixed irrational constants) and [arithmetic-families.toml](arithmetic-families.toml) "
        f"({len(families)} arithmetic families). See [research-objectives.md](../research-objectives.md) and "
        "[SCHEMA.md](SCHEMA.md).\n",
        "**Evidence legend.** " + " · ".join(f"`{k}` = {v}" for k, v in BENCH_EVIDENCE_LABEL.items()) + ".\n",
        "**Contents.** [Summary by objective](#summary-by-objective-50-fixed-constants) · "
        "[Controls and unresolved targets](#control-constants-and-initially-unresolved-targets) · "
        "[Counts by category](#counts-by-category) · [The 50 constants](#classical-constants-bc-01--bc-50) · "
        "[Per-radix results](#per-radix-and-per-property-results) · [Arithmetic families](#arithmetic-families-bf-01-) · "
        "[The same record on the research site](https://eldernos.github.io/MathematicsResearch/progress/)\n",
        "## Summary by objective (50 fixed constants)\n",
        "Objective counts overlap (for example, *E*<sub>2</sub> is simply normal, proved nonnormal, and in *K*<sub>2</sub>) and do not sum to 50.\n",
        "| Objective | Count / 50 | Criterion |\n| --- | ---: | --- |",
        f"| Objective 1 (Establish normality / simple normality) | {obj1} | `full_normality = proved_normal` or `simple_normality = proved_simply_normal` |",
        f"| Objective 2 (Establish nonnormality) | {obj2} | `proved_nonnormal`, `proved_not_simply_normal`, `proved_non_disjunctive`, or `maximal_K_b` |",
        f"| Objective 3 (Quantify digit distribution) | {obj3} | `discrepancy_status` other than `open` |",
        f"| Objective 3 (Digit-frequency law or bound) | {obj3f} | `digit_frequency_status` other than `open` |",
        f"| Objective 4 (Rigorous mathematical limitations) | {obj4} | `barrier_status = barrier_proved` |",
        f"| All five distributional fields open | {all_open} | `full_normality`, `simple_normality`, `disjunctivity`, `discrepancy_status`, `digit_frequency_status` all `open` |\n",
        "## Control constants and initially unresolved targets\n",
        f"The roster has two fixed cohorts (see [SCHEMA.md](SCHEMA.md#cohorts)). The {len(control)} "
        "**control/reference constants** had their normality or nonnormality in the scope radix settled in the "
        "published literature before this research program; they test the methods and do not measure progress "
        f"on open questions. The {len(unresolved)} **initially unresolved targets** were open in the scope radix "
        "when the roster was fixed; counts there measure progress. For a target, a count is credited to a "
        "repository registry result when some qualifying property has evidence `lean`, `lean+paper` or `paper` "
        "(per-property labels from `radix_results` where recorded), and to external input when every qualifying "
        "property rests on a named external theorem (`external`). A property without recorded evidence is never "
        "counted; the schema check rejects it.\n",
        f"| Objective | Control/reference / {len(control)} | Initially unresolved / {len(unresolved)} | "
        "Unresolved: repository registry result | Unresolved: external input |\n"
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for label, ctrl, unres, repo, ext in bench_cohort_counts(constants):
        out.append(f"| {label} | {len(ctrl)} | {len(unres)} | {len(repo)} | {len(ext)} |")
    out.append("")
    reproved = [e for e in control
                if bench_property_evidence(e, "full_normality") in BENCH_REPOSITORY_EVIDENCE]
    out.append("| Cohort | Constants | Classification source |\n| --- | --- | --- |")
    out.append(f"| Control: published theorem before the program | {ids_of([e for e in control if e['id'] in BENCH_CONTROL_THEOREM])} "
               "| External input dated before 2026 (named in `external_sources` and in `control_provenance`) |")
    out.append(f"| Control: explicit lacunary 0–1 digits | {ids_of([e for e in control if e['id'] in BENCH_CONTROL_EXPLICIT])} "
               "| Read off the defining series in the scope radix (`control_provenance`) |")
    out.append(f"| Control: also proved in the repository | {ids_of(reproved)} "
               "| Registry entries: normality has evidence `lean`, `lean+paper` or `paper` |")
    unres_decided = [e for e in unresolved if e["full_normality"] != "open"]
    unres_repo = [e for e in unres_decided
                  if bench_property_evidence(e, "full_normality") in BENCH_REPOSITORY_EVIDENCE]
    unres_ext = [e for e in unres_decided if e not in unres_repo]
    out.append(f"| Unresolved: normality now decided in the scope radix by the repository | {ids_of(unres_repo)} "
               "| Registry entries (see the constant table) |")
    if unres_ext:
        out.append(f"| Unresolved: normality now decided in the scope radix by external input | {ids_of(unres_ext)} "
                   "| External theorems named in `external_sources` |")
    out.append("")
    out.append("**Lambert credit.** Stefan Ringer’s [preprint](https://hexagonmath.org/2612.01141v1) gives "
               "the ordinary result (BC-37) and the signed word law and nonnormality (BC-39). "
               "The repository adds the odd-index specialization (BC-38) and the strict one-bit comparisons "
               "for BC-38 and BC-39. The preprint is unrefereed, so the BC-37, BC-38 and BC-39 statuses that rest on it "
               "are provisional and will be revisited if it is revised or does not survive review. "
               "Objective 2 counts BC-39 under repository deductions because of that "
               "additional simple-normality result. The full-normality row above credits the external theorem. "
               "All three discrepancy entries are bounds.\n")
    out.append("### Pre-program classification of the control constants\n")
    out.append("The classification that places each control constant in its cohort, from `control_provenance`. "
               "It records history, not current evidence: the last column gives the evidence label of the same "
               "property in the repository, as shown in the constant and per-radix tables.\n")
    out.append("| ID | Constant | Basis | Property | Status | Pre-program source | Repository evidence for this property |\n"
               "| --- | --- | --- | --- | --- | --- | --- |")
    for e in control:
        cp = e["control_provenance"]
        repo_ev = bench_property_evidence(e, cp["property"])
        repo_label = (BENCH_EVIDENCE_LABEL[repo_ev] if repo_ev in BENCH_REPOSITORY_EVIDENCE
                      else "— (not proved in the repository)")
        basis_label = BENCH_CP_BASIS[cp["basis"]][0]
        if cp["basis"] == "published_theorem":
            basis_label += " (External input)"
        out.append(f"| {e['id']} | {e['name']} | {basis_label} | {BENCH_PROPERTY_LABEL[cp['property']]} | "
                   f"{BENCH_DISPLAY[cp['status']]} | {cp['source']} | {repo_label} |")
    out.append("")
    out.append("## Counts by category\n")
    out.append("| Category | Total | Control | Normal | Nonnormal | In *K*<sub>*b*</sub> | Digit law or bound | Barrier proved | All five fields open |\n"
               "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for key, label in BENCH_CATS:
        mine = [e for e in constants if e["category"] == key]
        n_ctrl = sum(1 for e in mine if e["cohort"] == "control")
        n_norm = sum(1 for e in mine if e["full_normality"] == "proved_normal")
        n_non = sum(1 for e in mine if e["full_normality"] == "proved_nonnormal")
        n_kb = sum(1 for e in mine if e["discrepancy_status"] == "maximal_K_b")
        n_df = sum(1 for e in mine if e["digit_frequency_status"] != "open")
        n_bar = sum(1 for e in mine if e["barrier_status"] == "barrier_proved")
        n_open = sum(1 for e in mine if all(e[k] == "open" for k in BENCH_RR_PROPERTIES))
        out.append(f"| {label} | {len(mine)} | {n_ctrl} | {n_norm} | {n_non} | {n_kb} | {n_df} | {n_bar} | {n_open} |")
    out.append("")
    out.append("## Classical constants (`BC-01` … `BC-50`)\n")
    out.append("| ID | Constant | Cohort | Scope | Normality | Simple normality | Disjunctivity | Discrepancy | Digit frequencies | Barrier | Evidence | Registry |\n"
               "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for e in constants:
        out.append(
            f"| {e['id']} | {e['name']} | {e['cohort']} | {e['radices_scope']} | {BENCH_DISPLAY[e['full_normality']]} | "
            f"{BENCH_DISPLAY[e['simple_normality']]} | {BENCH_DISPLAY[e['disjunctivity']]} | "
            f"{BENCH_DISPLAY[e['discrepancy_status']]} | {BENCH_DISPLAY[e['digit_frequency_status']]} | "
            f"{BENCH_DISPLAY[e['barrier_status']]} | {BENCH_EVIDENCE_LABEL[e['evidence']]} | {reg_links(e['registry_ids'])} |"
        )
    out.append("")
    out.append("## Per-radix and per-property results\n")
    out.append("Each row is one `radix_results` record: a property settled in a single radix, with the current evidence "
               "label of that property alone. Records in the scope radix repeat the status shown above and give its own "
               "evidence, never weaker than the entry-level label for a covered property; records in another radix do "
               "not change the scope-level status. Pre-program control classifications are listed separately above.\n")
    out.append("| ID | Constant | Radix | Property | Status | Evidence | Source |\n| --- | --- | --- | --- | --- | --- | --- |")
    n_records = 0
    for e in constants:
        for r in e["radix_results"]:
            n_records += 1
            out.append(f"| {e['id']} | {e['name']} | {r['radix']} | {BENCH_PROPERTY_LABEL[r['property']]} | "
                       f"{BENCH_DISPLAY[r['status']]} | {BENCH_EVIDENCE_LABEL[r['evidence']]} | {link_ids(r['source'])} |")
    if not n_records:
        out.append("| — | — | — | — | — | — | — |")
    out.append("")
    out.append("## Arithmetic families (`BF-01` …)\n")
    out.append("| ID | Family | Scope | Normality | Simple normality | Disjunctivity | Discrepancy | Digit frequencies | Barrier | Evidence | Registry | Open frontier |\n"
               "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for e in families:
        out.append(
            f"| {e['id']} | {e['name']} | {e['radices_scope']} | {BENCH_DISPLAY[e['full_normality']]} | "
            f"{BENCH_DISPLAY[e['simple_normality']]} | {BENCH_DISPLAY[e['disjunctivity']]} | "
            f"{BENCH_DISPLAY[e['discrepancy_status']]} | {BENCH_DISPLAY[e['digit_frequency_status']]} | "
            f"{BENCH_DISPLAY[e['barrier_status']]} | {BENCH_EVIDENCE_LABEL[e['evidence']]} | "
            f"{reg_links(e['registry_ids'])} | {e['open_frontier']} |"
        )
    return "\n".join(out).rstrip() + "\n"


def check_benchmarks(ids, errors, c_data=None, f_data=None):
    """Mechanical checks of docs/benchmarks/SCHEMA.md. Data may be passed in for tests."""
    if c_data is None or f_data is None:
        c_data, f_data = load_benchmarks()
    if c_data is None:
        return
    reg = {rid: r["status"] for rid, r in ids.items()}
    c_meta = c_data.get("meta")
    f_meta = f_data.get("meta")
    if (set(c_data) != {"meta", "constant"} or not isinstance(c_meta, dict)
            or set(c_meta) != {"schema_version", "status_as_of", "roster_size"}
            or c_meta.get("schema_version") != BENCH_SCHEMA_VERSION or c_meta.get("roster_size") != 50
            or not isinstance(c_meta.get("status_as_of"), str)):
        errors.append(f"{BENCH_C_FILE}: invalid [meta] or top-level keys")
    if (set(f_data) != {"meta", "family"} or not isinstance(f_meta, dict)
            or set(f_meta) != {"schema_version", "status_as_of"}
            or f_meta.get("schema_version") != BENCH_SCHEMA_VERSION
            or not isinstance(f_meta.get("status_as_of"), str)):
        errors.append(f"{BENCH_F_FILE}: invalid [meta] or top-level keys")
    constants = c_data.get("constant", [])
    families = f_data.get("family", [])
    if len(constants) != 50:
        errors.append(f"{BENCH_C_FILE}: expected 50 constants, found {len(constants)}")
    bench_ids = ({e.get("id") for e in constants if isinstance(e, dict)}
                 | {e.get("id") for e in families if isinstance(e, dict)})

    def check_strings(where, k, strs):
        for s in strs:
            if BENCH_BAD_CHAR_RE.search(s):
                errors.append(f"{where}: forbidden character in {k}")
            for tok in ID_RE.findall(s):
                rid = f"{tok[0]}-{tok[1]}"
                if rid not in reg:
                    errors.append(f"{where}: unknown inline registry id {rid} in {k}")
            for bid in BENCH_ID_RE.findall(s):
                if bid not in bench_ids:
                    errors.append(f"{where}: unknown inline benchmark id {bid} in {k}")

    def check_radix_results(where, e):
        """Validate the `radix_results` records of a constant; returns False on a type error."""
        records = e["radix_results"]
        if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
            errors.append(f"{where}: radix_results must be a list of inline tables")
            return False
        ok = True
        seen = set()
        scope = e["radices_scope"]
        by_radix = defaultdict(dict)
        for j, r in enumerate(records, 1):
            rw = f"{where}: radix_results[{j}]"
            if set(r) != set(BENCH_RR_FIELDS):
                errors.append(f"{rw}: field mismatch {sorted(set(r) ^ set(BENCH_RR_FIELDS))}")
                ok = False
                continue
            if not all(isinstance(r[k], str) for k in BENCH_RR_FIELDS):
                errors.append(f"{rw}: every field must be a string")
                ok = False
                continue
            check_strings(rw, "source", [r["source"]])
            if not BENCH_BASE_RE.fullmatch(r["radix"]):
                errors.append(f"{rw}: radix must be 'base B' for one integer B ≥ 2, got {r['radix']!r}")
                continue
            prop, status, ev, src = r["property"], r["status"], r["evidence"], r["source"]
            if prop not in BENCH_RR_PROPERTIES:
                errors.append(f"{rw}: invalid property {prop!r}")
                continue
            if status not in BENCH_RR_STATUS[prop]:
                errors.append(f"{rw}: invalid status {status!r} for {prop} (open and radix_dependent are not recorded)")
                continue
            if ev not in BENCH_RR_EVIDENCE:
                errors.append(f"{rw}: invalid evidence {ev!r}")
                continue
            if not src.strip():
                errors.append(f"{rw}: empty source")
            if (r["radix"], prop) in seen:
                errors.append(f"{rw}: duplicate record for {prop} in {r['radix']}")
            seen.add((r["radix"], prop))
            by_radix[r["radix"]][prop] = status
            named = [f"{a}-{b}" for a, b in ID_RE.findall(src)]
            for rid in named:
                if rid not in e["registry_ids"]:
                    errors.append(f"{rw}: source names {rid}, which is not in registry_ids")
                elif reg.get(rid) in ("withdrawn", "computation"):
                    errors.append(f"{rw}: source names {rid} of disallowed status {reg.get(rid)}")
            named_status = {reg.get(rid) for rid in named}
            if ev in BENCH_REPOSITORY_EVIDENCE and not named:
                errors.append(f"{rw}: evidence={ev} requires a registry identifier in source")
            if ev == "lean" and named_status != {"lean"}:
                errors.append(f"{rw}: evidence=lean requires every named registry entry to have status lean")
            if ev == "lean+paper" and (not named_status <= {"lean", "lean+paper"} or "lean+paper" not in named_status):
                errors.append(f"{rw}: evidence=lean+paper requires named entries of status lean or lean+paper, "
                              "at least one lean+paper")
            if ev == "external" and not BENCH_YEAR_RE.search(src):
                errors.append(f"{rw}: evidence=external requires a four-digit year in source")
            if r["radix"] == scope and status != e[prop]:
                errors.append(f"{rw}: status {status!r} in the scope radix differs from {prop}={e[prop]!r}")
            if (r["radix"] == scope and e["evidence"] in BENCH_EVIDENCE_RANK and bench_evidence_covers(e, prop)
                    and BENCH_EVIDENCE_RANK[ev] > BENCH_EVIDENCE_RANK[e["evidence"]]):
                errors.append(f"{rw}: evidence={ev} for {prop} in the scope radix is weaker than the entry-level "
                              f"evidence={e['evidence']}, which is the weakest needed label (a pre-program control "
                              "classification belongs in control_provenance)")
            if scope == BENCH_ALL_BASES and e[prop] not in ("open", "radix_dependent") and status != e[prop]:
                errors.append(f"{rw}: status {status!r} contradicts the all-bases value {prop}={e[prop]!r}")
        for radix, props in by_radix.items():
            if radix == scope:
                continue
            for msg in bench_radix_consistency(props):
                errors.append(f"{where}: radix_results in {radix}: {msg}")
        return ok

    def check_control_provenance(where, e):
        """Rule 12: the pre-program classification of a control constant (`control_provenance`)."""
        cp = e["control_provenance"]
        if not isinstance(cp, dict):
            errors.append(f"{where}: control_provenance must be an inline table")
            return
        if e["cohort"] != "control":
            if cp:
                errors.append(f"{where}: control_provenance must be {{}} for an unresolved constant")
            return
        if set(cp) != set(BENCH_CP_FIELDS) or not all(isinstance(cp[k], str) for k in BENCH_CP_FIELDS):
            errors.append(f"{where}: control_provenance needs exactly the string keys {', '.join(BENCH_CP_FIELDS)}")
            return
        cpw = f"{where}: control_provenance"
        check_strings(cpw, "source", [cp["source"]])
        basis, prop, status, src = cp["basis"], cp["property"], cp["status"], cp["source"]
        if basis not in BENCH_CP_BASIS:
            errors.append(f"{cpw}: invalid basis {basis!r}")
            return
        if e["id"] not in BENCH_CP_BASIS[basis][1]:
            errors.append(f"{cpw}: basis {basis!r} differs from the fixed basis of {e['id']}")
        # Only a decision of full normality, or a negative decision of simple normality,
        # settles the normality question; positive simple normality does not.
        if not (prop == "full_normality" and status in ("proved_normal", "proved_nonnormal")
                or prop == "simple_normality" and status == "proved_not_simply_normal"):
            errors.append(f"{cpw}: must decide full_normality or record "
                          f"simple_normality=proved_not_simply_normal, got {prop}={status!r}")
        elif e[prop] != status:
            errors.append(f"{cpw}: status {status!r} differs from {prop}={e[prop]!r}")
        if not src.strip():
            errors.append(f"{cpw}: empty source")
        if basis == "published_theorem":
            if ID_RE.search(src):
                errors.append(f"{cpw}: a published-theorem source names no registry entry")
            if not bench_is_pre_program(src):
                errors.append(f"{cpw}: source needs a four-digit year, and every year in it must precede "
                              f"{BENCH_PROGRAM_START_YEAR}")
            cited = {y for x in e["external_sources"] if bench_is_pre_program(x) for y in bench_years(x)}
            if not set(bench_years(src)) <= cited:
                errors.append(f"{cpw}: every cited year must belong to a pre-{BENCH_PROGRAM_START_YEAR} "
                              "entry of external_sources")

    def validate_list(entries, fields, enum, prefix, scopes, is_const, fname):
        seen_names = set()
        for i, e in enumerate(entries, 1):
            eid = e.get("id", "?")
            where = f"{fname}:{eid}"
            if eid != f"{prefix}-{i:02d}":
                errors.append(f"{where}: expected id {prefix}-{i:02d}")
            name = e.get("name")
            if name in seen_names:
                errors.append(f"{where}: duplicate name {name!r}")
            seen_names.add(name)
            if set(e) != set(fields):
                errors.append(f"{where}: field mismatch {sorted(set(e) ^ set(fields))}")
                continue
            types_ok = True
            for k, v in e.items():
                if k in ("radix_results", "control_provenance"):
                    continue
                if k in ("registry_ids", "external_sources"):
                    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                        errors.append(f"{where}: {k} must be a list of strings")
                        types_ok = False
                        continue
                    strs = v
                else:
                    if not isinstance(v, str):
                        errors.append(f"{where}: {k} must be a string")
                        types_ok = False
                        continue
                    strs = [v]
                check_strings(where, k, strs)
            if not types_ok:
                continue
            enum_ok = True
            for k, allowed in enum.items():
                if e[k] not in allowed:
                    errors.append(f"{where}: invalid {k}={e[k]!r}")
                    enum_ok = False
            if not enum_ok:
                continue
            if is_const and e["category"] not in BENCH_CAT_MAP:
                errors.append(f"{where}: unknown category {e['category']!r}")
            if not any(re.fullmatch(p, e["radices_scope"]) for p in scopes):
                errors.append(f"{where}: invalid radices_scope {e['radices_scope']!r}")
                continue
            for rid in e["registry_ids"]:
                if rid not in reg:
                    errors.append(f"{where}: unknown registry id {rid}")
                elif reg[rid] in ("withdrawn", "computation"):
                    errors.append(f"{where}: registry id {rid} has disallowed status {reg[rid]}")
            fn, sn, dj, ds = (e[k] for k in BENCH_STATUS_FIELDS)
            df = e["digit_frequency_status"]
            bs, ev = e["barrier_status"], e["evidence"]
            # Rule 6: implications between status values.
            if (fn == "proved_normal") != (ds == "zero_normal"):
                errors.append(f"{where}: proved_normal <-> zero_normal violated")
            if fn == "proved_normal" and (sn != "proved_simply_normal" or dj != "proved_disjunctive"):
                errors.append(f"{where}: proved_normal implies proved_simply_normal and proved_disjunctive")
            if ds in ("exact_positive", "maximal_K_b") and fn != "proved_nonnormal":
                errors.append(f"{where}: discrepancy_status={ds} implies proved_nonnormal")
            if (sn == "proved_not_simply_normal" or dj == "proved_non_disjunctive") and fn != "proved_nonnormal":
                errors.append(f"{where}: negative simple_normality/disjunctivity implies proved_nonnormal")
            if is_const and sn == "radix_dependent" and e["radices_scope"] != BENCH_ALL_BASES:
                errors.append(f"{where}: radix_dependent requires all integer bases scope")
            if bs == "resolved" and (fn not in ("proved_normal", "proved_nonnormal", "classified") or ds in ("open", "partial")):
                errors.append(f"{where}: resolved requires decided normality and non-open/non-partial discrepancy")
            # Rule 7: digit-frequency consistency.
            if sn == "proved_simply_normal" and df != "exact_law":
                errors.append(f"{where}: proved_simply_normal requires digit_frequency_status=exact_law")
            if sn == "proved_not_simply_normal" and df not in ("exact_law", "nontrivial_bound", "classified"):
                errors.append(f"{where}: proved_not_simply_normal requires digit_frequency_status "
                              "exact_law or nontrivial_bound")
            if sn in ("radix_dependent", "classified") and df in ("open", "partial"):
                errors.append(f"{where}: simple_normality={sn} requires digit_frequency_status "
                              "exact_law, nontrivial_bound or classified")
            if sn == "partial" and df == "open":
                errors.append(f"{where}: simple_normality=partial requires digit_frequency_status other than open")
            if df == "exact_law" and sn in ("open", "partial"):
                errors.append(f"{where}: digit_frequency_status=exact_law requires decided simple_normality")
            # Rule 8: evidence consistency. The entry-level evidence covers digit_frequency_status
            # for families and all-bases constants; a single-base nontrivial_bound carries its
            # evidence in a scope-radix record instead (rule 11).
            covered = tuple(k for k in BENCH_RR_PROPERTIES if bench_evidence_covers(e, k) or e[k] == "open")
            if (ev == "open") != all(e[k] == "open" for k in covered):
                if len(covered) == len(BENCH_RR_PROPERTIES):
                    errors.append(f"{where}: evidence=open iff all five distributional fields "
                                  "(including digit_frequency_status) are open")
                else:
                    errors.append(f"{where}: evidence=open iff all four status fields are open")
            reg_statuses = {reg.get(rid) for rid in e["registry_ids"]}
            if ev in BENCH_REPOSITORY_EVIDENCE and not e["registry_ids"]:
                errors.append(f"{where}: evidence={ev} requires nonempty registry_ids")
            if ev == "lean" and "lean" not in reg_statuses:
                errors.append(f"{where}: evidence=lean requires a listed lean registry entry")
            if ev == "lean+paper" and "lean+paper" not in reg_statuses:
                errors.append(f"{where}: evidence=lean+paper requires a listed lean+paper registry entry")
            if ev == "external" and not e["external_sources"]:
                errors.append(f"{where}: evidence=external requires nonempty external_sources")
            if bs == "barrier_proved" and not e["registry_ids"]:
                errors.append(f"{where}: barrier_proved requires nonempty registry_ids")
            # Rule 9: sources.
            if is_const and not e["external_sources"]:
                errors.append(f"{where}: constant requires nonempty external_sources")
            for src in e["external_sources"]:
                if not BENCH_YEAR_RE.search(src):
                    errors.append(f"{where}: external_sources entry missing 4-digit year: {src[:50]}")
            if not is_const:
                continue
            # Rule 11: per-radix records.
            if not check_radix_results(where, e):
                continue
            recs = {(r["radix"], r["property"]): r for r in e["radix_results"]}
            single = BENCH_BASE_RE.fullmatch(e["radices_scope"]) is not None
            if single and df == "nontrivial_bound" and (e["radices_scope"], "digit_frequency_status") not in recs:
                errors.append(f"{where}: digit_frequency_status=nontrivial_bound requires a radix_results record "
                              "for digit_frequency_status in the scope radix")
            if sn == "radix_dependent":
                vals = {r["status"] for r in e["radix_results"] if r["property"] == "simple_normality"}
                if not {"proved_simply_normal", "proved_not_simply_normal"} <= vals:
                    errors.append(f"{where}: radix_dependent requires radix_results records proving and "
                                  "disproving simple normality in two bases")
            # Rule 12: cohorts.
            if (e["cohort"] == "control") != (eid in BENCH_CONTROL_IDS):
                errors.append(f"{where}: cohort={e['cohort']!r} differs from the fixed control cohort "
                              f"{', '.join(sorted(BENCH_CONTROL_IDS))}")
            if e["cohort"] == "control":
                if fn not in ("proved_normal", "proved_nonnormal"):
                    errors.append(f"{where}: a control constant has full_normality decided")
                if not single:
                    errors.append(f"{where}: a control constant has a single-base radices_scope")
            check_control_provenance(where, e)

    validate_list(constants, BENCH_C_FIELDS, BENCH_C_ENUM, "BC", BENCH_C_SCOPES, True, BENCH_C_FILE)
    validate_list(families, BENCH_F_FIELDS, BENCH_F_ENUM, "BF", BENCH_F_SCOPES, False, BENCH_F_FILE)


def check_open_problems(ids, errors):
    """Validate docs/benchmarks/open-problems.toml (the external open-problems registry) against the roster,
    the result registry, the barrier atlas and the manuscript index. Format: docs/benchmarks/OP-SCHEMA.md."""
    import open_problems  # imported here: scripts/open_problems.py reads only repository files and never imports portal

    open_problems.check_into(errors, {rid: r["status"] for rid, r in ids.items()}, ROOT)


def check_occurrence_benchmarks(ids, errors):
    """Validate docs/benchmarks/occurrence-benchmarks.toml (the occurrence benchmark registry) against the roster, the
    families, the open-problems registry and the result registry. Format: docs/benchmarks/OCCURRENCE-SCHEMA.md."""
    import occurrence_benchmarks  # imported here: it reads only repository files and never imports portal

    occurrence_benchmarks.check_into(errors, {rid: r["status"] for rid, r in ids.items()}, ROOT)


# ---------------------------------------------------------------------------
# build

ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI",
         "XVII", "XVIII", "XIX", "XX"]


def tex_title(path):
    """The \\title (or else the hyperref pdftitle) of a LaTeX file, with simple markup removed."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    m = re.search(r"\\title(?:\[[^\]]*\])?\{", text) or re.search(r"pdftitle=\{", text)
    if not m:
        return ""
    depth, i = 1, m.end()
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    title = text[m.end():i - 1]
    title = re.sub(r"\\thanks\{[^}]*\}|\\\\|\\newline", " ", title)
    title = re.sub(r"\\[a-zA-Z]+\*?\s*", "", title)
    for ch in "{}$":
        title = title.replace(ch, "")
    return " ".join(title.replace("~", " ").split())


def manuscript_dirs(root=ROOT):
    """Every manuscript directory under papers/ with its label, title, version and the directory it supersedes."""
    manifest = root / "papers/manifest.toml"
    released = {p["dir"]: p for p in tomllib.loads(manifest.read_text(encoding="utf-8")).get("paper", [])} \
        if manifest.exists() else {}
    out = {}
    for d in sorted((root / "papers").iterdir()):
        if not d.is_dir() or not (d / "paper.tex").exists():
            continue
        meta = {}
        if (d / "metadata.toml").exists():
            meta = tomllib.loads((d / "metadata.toml").read_text(encoding="utf-8"))
        named = re.search(r"-v([0-9.]+)$", d.name)
        out[d.name] = {"dir": d.name, "title": meta.get("title") or tex_title(d / "paper.tex"),
                       "version": str(meta.get("version") or released.get(d.name, {}).get("version")
                                      or (named[1] if named else "—")),
                       "supersedes": str(meta.get("supersedes", "")).removeprefix("papers/")}
    names = set(out)
    for name, m in out.items():
        sup = m["supersedes"]
        if sup and sup not in names and f"{sup}-v1" in names:
            sup = f"{sup}-v1"
        if not sup:  # a directory without metadata follows the -vN naming of its series
            named = re.match(r"(.*)-v([0-9]+)$", name)
            if named:
                base, n = named[1], int(named[2])
                for cand in ([f"{base}-v{n - 1}"] if n > 2 else [f"{base}-v1", base] if n == 2 else []):
                    if cand in names:
                        sup = cand
                        break
        m["supersedes"] = sup if sup in names else ""
        num = re.match(r"([0-9]{2})-", name)
        letter = re.match(r"candidate-([a-z])-", name)
        m["label"] = (ROMAN[int(num[1])] if num and int(num[1]) < len(ROMAN) else
                      f"Candidate {letter[1].upper()}" if letter else "—")
    return out


def build_manuscript_directories(root=ROOT):
    """papers/DIRECTORIES.md: every manuscript directory, grouped by manuscript, newest version first."""
    dirs = manuscript_dirs(root)
    superseded = {m["supersedes"] for m in dirs.values() if m["supersedes"]}
    newest = [name for name in dirs if name not in superseded]

    def chain(name):
        out = [name]
        while dirs[out[-1]]["supersedes"] and dirs[out[-1]]["supersedes"] not in out:
            out.append(dirs[out[-1]]["supersedes"])
        return out

    def order(name):
        num = re.match(r"([0-9]{2})-", name)
        return (0, int(num[1]), name) if num else (1, 0, name)

    out = [GENERATED_NOTE.format(src="papers/*/metadata.toml and the titles of papers/*/paper.tex"),
           "# Manuscript directories\n",
           "Every manuscript directory under `papers/`, grouped by manuscript. The first directory of each row holds "
           "the newest version. The earlier ones are kept unchanged, so that links into them, including links from "
           "posted preprints and closed phase notes, stay valid; released directories are also preserved at their "
           "release tags ([releases](RELEASES.md)). Publication status is in the [manuscripts overview](README.md), "
           "which also gives the [crosswalk between the lettering schemes](README.md#letters-and-numbers). A newer "
           "directory is a revision: its `CHANGES.md` says what changed.\n",
           f"{len(newest)} manuscripts in {len(dirs)} directories.\n",
           "| Label | Title | Newest directory | Version | Earlier directories |",
           "| --- | --- | --- | ---: | --- |"]
    for name in sorted(newest, key=order):
        c = chain(name)
        m = dirs[name]
        earlier = ", ".join(f"[{x}]({x}) ({dirs[x]['version']})" for x in c[1:]) or "—"
        out.append(f"| {m['label']} | {md_cell(m['title'])} | [{name}]({name}) | {m['version']} | {earlier} |")
    out.append("\nPosted copies are under [public-2612](public-2612/README.md). Candidate letters follow the directory "
               "names; the Phase 43 publication batch used letters of its own, given in the crosswalk.\n")
    out.append('<a id="cleanup"></a>\n\n## Superseded directories and their eventual removal\n')
    out.append("Each earlier directory carries a generated notice at the top of its `README.md` that names the newest "
               "version. GitHub cannot redirect a path, so the notice stands in for a redirect. Every earlier "
               "directory is also preserved in a release tag. Remove one only after the links into it are updated: "
               "the posted-version records in [alphaxiv-records.toml](alphaxiv-records.toml) and any public "
               "preprint whose text links it (a new posted version is the only way to change those), "
               "[manifest.toml](manifest.toml) and the release checks, and the closed phase notes, which are "
               "immutable and so must instead be served by a tag permalink. Until then the directories stay, "
               "unchanged apart from the notice.\n")
    return "\n".join(out)


SCRIPT_KINDS = (
    ("Documentation and site generators",
     ("portal.py", "site.py", "site_", "github_render.py", "readme_theorems.lean", "lean_units.py", "figures/",
      "catalogue_math.py", "open_problems.py", "copy.js", "search.js", "spectrum.js", "reference.css")),
    ("Verification and checks",
     ("verify.sh", "verify_tiers.py", "verification/", "check_citation.py", "check_external_inputs.py",
      "check_live.py", "refresh_proof_sources.py")),
    ("Research engines and libraries",
     ("arithmetic_engine/", "arithmetic_research_engine.py", "benchmark_arithmetic_engine.py", "research_tools.py",
      "representation_synthesis.py")),
    ("Publishing", ("alphaxiv_publish.py",)),
)


SCRIPT_NOTES = {  # files whose first lines do not describe them
    "copy.js": "Copy buttons for the code blocks of the research site.",
    "search.js": "Client-side search and filters for the result catalogue of the research site.",
    "spectrum.js": "Exact interactive drawing of the addition spectrum on the research site.",
    "verify.sh": "Run the verification tiers of scripts/verify_tiers.py; with no arguments, the full check.",
}


def script_summary(path):
    """First sentence of a script's docstring or leading comment."""
    if path.name in SCRIPT_NOTES:
        return SCRIPT_NOTES[path.name]
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    line = ""
    lean_doc = re.search(r"/-!\s*(.*?)-/", text, re.S) if path.suffix == ".lean" else None
    if lean_doc:
        line = lean_doc[1].strip()
    elif path.suffix == ".py":
        m = re.match(r'(?:\s*#[^\n]*\n)*\s*(?:[rRuU]?)("""|\'\'\')(.*?)\1', text, re.S)
        if m:
            line = m[2].strip()
    else:
        for raw in text.splitlines()[:12]:
            raw = raw.strip()
            if raw.startswith("#!") or not raw:
                continue
            if raw.startswith(("#", "//", "--", "/*", "/-")):
                line = raw.lstrip("#/-* ").removesuffix("*/").strip()
                if line:
                    break
            else:
                break
    line = " ".join(line.split("\n\n")[0].split())
    m = re.match(r"(.+?[.!?])(\s|$)", line)
    line = m[1] if m else line
    return line if len(line) <= 160 else line[:157].rstrip() + "…"


def build_scripts_index(root=ROOT):
    """scripts/README.md: the shared tools first, then the per-phase verifiers grouped by phase."""
    base = root / "scripts"
    entries = sorted(p for p in base.iterdir() if p.name != "__pycache__" and p.name != "README.md"
                     and not p.name.startswith("."))
    names = [p.name + ("/" if p.is_dir() else "") for p in entries]
    tests = [n for n in names if n.startswith("test_")]
    phased = defaultdict(list)
    for n in names:
        m = re.match(r"phase_?([0-9]+)", n)
        if m and not n.startswith("test_"):
            phased[int(m[1])].append(n)
    placed = set(tests) | {n for v in phased.values() for n in v}
    kinds = []
    for title, keys in SCRIPT_KINDS:
        rows = [n for n in names if n not in placed and any(n == k or (k.endswith("_") and n.startswith(k))
                                                             or (k.endswith("/") and n == k) for k in keys)]
        placed |= set(rows)
        kinds.append((title, rows))
    kinds.append(("Standalone research computations", [n for n in names if n not in placed]))

    def row(n):
        path = base / n.rstrip("/")
        if path.is_dir():
            inner = sorted(path.glob("__init__.py")) or sorted(path.glob("*.py"))
            summary = script_summary(inner[0]) if inner else ""
        else:
            summary = script_summary(path)
        return f"| [{n}]({n}) | {md_cell(summary)} |"

    out = [GENERATED_NOTE.format(src="the files in scripts/ and their docstrings"),
           "# Scripts\n",
           "Exact-arithmetic checks, generators and the verification harness. The shared tools come first; the "
           f"{sum(len(v) for v in phased.values())} per-phase scripts of Phases {min(phased)}–{max(phased)} follow, grouped by phase "
           "([chronology](../docs/chronology.md)); from Phase 66 on, a phase keeps its scripts beside its notes. Paths are cited from the registry, the manuscripts and the "
           "notes, so files stay where they are. Run any of them from the repository "
           "root; [verification](../docs/verification.md) describes the full check and `verify.sh` runs it.\n"]
    for title, rows in kinds:
        if not rows:
            continue
        out.append(f"## {title}\n")
        out.append("| Path | Purpose |\n| --- | --- |")
        out.extend(row(n) for n in rows)
        out.append("")
    out.append("## Tests\n")
    out.append(f"{len(tests)} unit-test modules, run together by "
               "`python3 -B -m unittest discover -s scripts -p \"test_*.py\"`: "
               + ", ".join(f"[{n}]({n})" for n in tests) + ".\n")
    out.append("## Per-phase scripts\n")
    out.append("| Phase | Scripts |\n| ---: | --- |")
    for k in sorted(phased):
        out.append(f"| {k} | " + ", ".join(f"[{n}]({n})" for n in phased[k]) + " |")
    return "\n".join(out) + "\n"


def newest_versions(dirs):
    """Map each superseded manuscript directory to the newest directory of its manuscript."""
    successor = {m["supersedes"]: name for name, m in dirs.items() if m["supersedes"]}
    newest = {}
    for name in successor:
        top, seen = name, {name}
        while top in successor and successor[top] not in seen:
            top = successor[top]
            seen.add(top)
        newest[name] = top
    return newest


def superseded_notice(name, dirs, newest):
    top = newest[name]
    return ("> **Superseded.** This directory keeps version " + dirs[name]["version"] + " of *"
            + md_cell(dirs[name]["title"]) + "*, unchanged apart from this notice, so that links into it from "
            "posted-version records, preprints and closed phase notes stay valid. The newest version is in [" + top + "](../" + top + ") "
            "(version " + dirs[top]["version"] + "). All versions are listed in the "
            "[manuscript directories](../DIRECTORIES.md).")


def build_superseded_notices(root=ROOT):
    """A notice at the top of every superseded manuscript directory: a generated README.md where the directory has
    none, otherwise a SUPERSEDED block at the top of its own README.md."""
    dirs = manuscript_dirs(root)
    newest = newest_versions(dirs)
    files = {}
    for name in sorted(newest):
        path = root / "papers" / name / "README.md"
        notice = superseded_notice(name, dirs, newest)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if not text or text.startswith("<!-- Generated by scripts/portal.py"):
            files[f"papers/{name}/README.md"] = (
                GENERATED_NOTE.format(src="papers/*/metadata.toml") + f"\n# {dirs[name]['title']}\n\n{notice}\n")
        else:
            block = f"<!-- BEGIN SUPERSEDED -->\n{notice}\n<!-- END SUPERSEDED -->\n\n"
            if "<!-- BEGIN SUPERSEDED -->" in text:
                files[f"papers/{name}/README.md"] = replace_block(text, "SUPERSEDED", notice)
            else:
                files[f"papers/{name}/README.md"] = block + text
    return files


def derived(refresh_checkpoint: bool):
    manifest, entries = load_manifest()
    results, papers = load_registry()
    topics = load_topics()
    figures = load_figures()
    ckpt = checkpoint_lines(results, manifest, refresh_checkpoint)
    sources = load_sources()
    groups = load_groups()
    phases = load_phases()
    files = {
        "docs/results.md": build_results(results, papers, manifest, figures, ckpt, sources, groups, phases),
        "docs/groups.md": build_groups(results, groups, sources),
        "docs/external-inputs.md": build_external_inputs(results, sources),
        "docs/theorems.md": build_theorems(entries, topics, results),
        "docs/theorems-by-module.md": build_module_directory(entries),
        "docs/chronology.md": build_chronology(phases, results),
        "docs/barriers.md": build_barriers(results),
        "docs/state.md": build_state(results, groups, phases, sources),
        "docs/figures.md": build_figures(figures),
        "papers/DIRECTORIES.md": build_manuscript_directories(),
        "scripts/README.md": build_scripts_index(),
        "docs/data/checkpoint.json": json.dumps(ckpt, indent=1) + "\n",
    }
    files.update(build_constants(results))
    files.update(build_digest_pages(results, papers, manifest, sources, groups, phases))
    files.update(build_superseded_notices())
    for folder, p in card_folders(phases).items():
        files[f"{folder}/README.md"] = build_phase_card(folder, p, results)
    c_data, f_data = load_benchmarks()
    if c_data is not None:
        files["docs/benchmarks/progress.md"] = build_benchmarks_progress(c_data, f_data)
    for page in FIGURE_PAGES:
        path = ROOT / page
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if page == "docs/research-directions.md":
            text = replace_block(text, "OPEN PROBLEMS", build_open_problems_block())
        if page == "README.md":
            text = replace_block(text, "PAPERS", build_papers_block(papers))
            text = replace_block(text, "FAMILIES", build_families_block(results, papers))
            text = replace_block(text, "STATUS", build_status_block(results, entries, phases))
        for f in figures:
            text = replace_block(text, f"FIGURE {f['slug']}", embedded_figure(f, page))
        files[page] = text
    return files


def build_digest_pages(results, papers, manifest, sources, groups, phases):
    """Build the short reading routes from the same records as the full index."""
    return reader_digest.build_digest(
        results, groups, phases,
        resolve=lambda name: resolve(name, manifest),
        provisional=lambda r: provisional_text(r, sources),
        paper_of=lambda rid: paper_of(rid, papers),
        benchmarks=reader_digest.benchmark_records(*load_benchmarks()))


def cmd_build(_args):
    files = derived(True)
    for path in reader_digest.remove_stale(files, ROOT):
        print(f"removed {path}")
    for path, text in files.items():
        p = ROOT / path
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            print(f"wrote {path}")
    return 0


# ---------------------------------------------------------------------------
# checks

def slug(heading: str) -> str:
    """GitHub's heading anchor: strip markup, lowercase, keep letters, digits, spaces,
    hyphens and underscores, and turn spaces into hyphens."""
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # links -> text
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("`", "").replace("*", "").replace("$", "")
    h = h.strip().lower()
    out = []
    for ch in h:
        cat = unicodedata.category(ch)
        if ch in " -_" or cat[0] in "LN" or cat == "Mn":
            out.append("-" if ch == " " else ch)
    return "".join(out)


def anchors_of(path: pathlib.Path, cache={}):
    if path in cache:
        return cache[path]
    text = path.read_text(encoding="utf-8")
    found, counts = set(), defaultdict(int)
    in_code = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(2))
            n = counts[s]
            counts[s] += 1
            found.add(s if n == 0 else f"{s}-{n}")
    for m in re.finditer(r'<a\s+(?:id|name)="([^"]+)"', text):
        found.add(m.group(1).lower())
    cache[path] = found
    return found


LINK_RE = re.compile(r"(?<!\!)\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|(?:src|srcset|href)=\"([^\"]+)\"")


def markdown_files():
    files = [ROOT / "README.md", ROOT / "CONTRIBUTING.md"]
    files += sorted((ROOT / "docs").rglob("*.md"))
    files += sorted((ROOT / "notes").glob("*.md"))
    for phase in ("phase18", "phase19", "phase34"):
        files += sorted((ROOT / "notes" / phase).rglob("*.md"))
    files += sorted((ROOT / "papers").rglob("*.md")) if (ROOT / "papers").exists() else []
    files += sorted((ROOT / ".github").rglob("*.md")) if (ROOT / ".github").exists() else []
    return [f for f in files if f.exists()]


def check_links(errors, warnings, strict):
    for md in markdown_files():
        text = md.read_text(encoding="utf-8")
        # ignore fenced code blocks
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in LINK_RE.finditer(text):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", target) or target.startswith("//"):
                continue
            where = md.relative_to(ROOT).as_posix()
            file, _, frag = target.partition("#")
            file = unquote(file)
            dest = (md.parent / file).resolve() if file else md
            try:
                dest.relative_to(ROOT)
            except ValueError:
                errors.append(f"{where}: link leaves the repository: {target}")
                continue
            if not dest.exists():
                msg = f"{where}: missing target {target}"
                inside_papers = dest.relative_to(ROOT).parts[:1] == ("papers",)
                (errors if strict or not inside_papers else warnings).append(msg)
                continue
            if not frag:
                continue
            if re.fullmatch(r"L\d+(-L\d+)?", frag):
                n = len(dest.read_text(encoding="utf-8").splitlines())
                lines = [int(x) for x in re.findall(r"\d+", frag)]
                if max(lines) > n:
                    errors.append(f"{where}: line anchor beyond end of file: {target}")
                continue
            if dest.suffix == ".md" and frag.lower() not in anchors_of(dest):
                errors.append(f"{where}: missing anchor #{frag} in {dest.relative_to(ROOT)}")


def check_registry(errors, warnings):
    manifest, entries = load_manifest()
    results, papers = load_registry()
    figures = {f["slug"] for f in load_figures()}
    sources = load_sources()
    errors.extend(external.validate(external.load_register()))
    ids = {}
    for r in results:
        where = f"{r.get('_file')}:{r.get('id', '?')}"
        for k in REQUIRED:
            if not r.get(k):
                errors.append(f"{where}: missing field {k}")
        rid = r.get("id", "")
        if not ID_RE.fullmatch(rid):
            errors.append(f"{where}: malformed identifier")
            continue
        if pathlib.Path(r["_file"]).stem != rid[:2]:
            errors.append(f"{where}: identifier prefix does not match file")
        if rid in ids:
            errors.append(f"{where}: duplicate identifier")
        ids[rid] = r
        if r.get("topic") not in TOPICS:
            errors.append(f"{where}: unknown topic {r.get('topic')!r}")
        if r.get("status") not in STATUS:
            errors.append(f"{where}: unknown status {r.get('status')!r}")
        if r.get("status") in ("lean", "lean+paper") and not r.get("lean"):
            errors.append(f"{where}: status {r['status']} requires Lean declarations")
        keys = r.get("input_sources", [])
        if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
            errors.append(f"{where}: input_sources must be a list of source keys")
            keys = []
        for k in keys:
            if k not in sources:
                errors.append(f"{where}: unknown input source {k!r} (register: docs/data/external-inputs.toml)")
        if len(set(keys)) != len(keys):
            errors.append(f"{where}: duplicate input source")
        if keys and not r.get("inputs"):
            errors.append(f"{where}: input_sources needs an `inputs` text saying what is used")
        rebuilt = r.get("reconstructs", [])
        if not isinstance(rebuilt, list) or any(k not in keys for k in rebuilt):
            errors.append(f"{where}: reconstructs must list keys that are also in input_sources")
        input_text = " ".join(r["inputs"] if isinstance(r.get("inputs"), list) else [r.get("inputs", "")])
        if PREPRINT_RE.search(input_text) and "input_sources" not in r:
            errors.append(f"{where}: `inputs` mentions a preprint or unrefereed source but has no input_sources "
                          "(use [] when the mention is not an input)")
        if r.get("status") == "lean+paper" and not (r.get("inputs") or "deduction" in r.get("scope", "").lower()):
            warnings.append(f"{where}: lean+paper without `inputs`")
        for n in r.get("lean", []):
            e = resolve(n, manifest)
            if not e:
                errors.append(f"{where}: unknown Lean declaration {n}")
            elif e.get("_unindexed"):
                warnings.append(f"{where}: {n} found at {e['file']}:{e['line']} but not in the manifest "
                                "(module not imported by NormalityChecker.lean?)")
        for s in r.get("supersedes", []):
            if not ID_RE.fullmatch(s) and not resolve(s, manifest):
                errors.append(f"{where}: unknown superseded declaration {s}")
        for t in r.get("proof", []) + ([r["computation"]] if isinstance(r.get("computation"), str) else r.get("computation", [])):
            f = t.partition("#")[0]
            if f and "/" in f and not (ROOT / f).exists():
                errors.append(f"{where}: missing file {t}")
        for s in r.get("figures", []):
            if s not in figures:
                errors.append(f"{where}: unknown figure {s}")
        for text_field in ("statement", "scope"):
            bad = re.findall(r"\\(?:operatorname|substack|text|mathrm\{[^}]*\}\s*\\|begin|newcommand|def)\b",
                             r.get(text_field, ""))
            if bad:
                errors.append(f"{where}: {text_field} uses discouraged TeX {sorted(set(bad))}")
    for r in results:
        typed = [x for field in RELATIONS for x in r.get(field, [])]
        for x in r.get("related", []) + typed + [s for s in r.get("supersedes", []) if ID_RE.fullmatch(s)]:
            if x not in ids:
                errors.append(f"{r['_file']}:{r['id']}: refers to unknown identifier {x}")
    # principal results must be covered by an axiom audit (Audit.lean or a paper check file)
    audited = (ROOT / "Audit.lean").read_text(encoding="utf-8")
    for chk in list((ROOT / "papers").glob("*/[Cc]heck.lean")) if (ROOT / "papers").exists() else []:
        audited += chk.read_text(encoding="utf-8")
    for r in results:
        if r.get("principal") and r.get("lean"):
            label = r["lean"][0].rsplit(".", 1)[-1]
            if not re.search(rf"\b{re.escape(label)}\b", audited):
                warnings.append(f"{r['_file']}:{r['id']}: main declaration {r['lean'][0]} is not in Audit.lean "
                                "or a paper check file")
    # consecutive numbering per family
    fam = defaultdict(list)
    for rid in ids:
        fam[rid[:2]].append(int(rid[3:]))
    for f, nums in fam.items():
        if sorted(nums) != list(range(1, len(nums) + 1)):
            warnings.append(f"{f}: identifiers are not consecutive: {sorted(nums)}")
    for p in papers:
        if "family_last" in p and (type(p["family_last"]) is not int or p["family_last"] < 1):
            errors.append(f"papers.toml: {p['number']}: family_last must be a positive integer")
        if p.get("status") not in PAPER_STATUS:
            errors.append(f"papers.toml: {p.get('number')}: status must be one of {PAPER_STATUS}")
        for x in p.get("principal", []):
            if x not in ids:
                errors.append(f"papers.toml: {p['number']}: unknown identifier {x}")
        for word in ("peer reviewed", "peer-reviewed", "accepted"):
            if word in p.get("abstract", "").lower():
                errors.append(f"papers.toml: {p['number']}: abstract claims '{word}'")
    return ids


def validate_metadata(meta: dict, p: dict, ids) -> list:
    """Problems in a manuscript's metadata.toml relative to its registry entry ``p``."""
    errs = [f"missing key {k}" for k in META_REQUIRED if k not in meta]
    if errs:
        return errs
    if meta["status"] not in META_STATUS:
        errs.append(f"status must be one of {META_STATUS}, not {meta['status']!r}")
    if str(meta["version"]) != str(p["version"]):
        errs.append(f"version {meta['version']} differs from papers.toml ({p['version']})")
    if meta["lean_commit"] != WAVE2_LEAN_COMMIT:
        errs.append(f"lean_commit must be {WAVE2_LEAN_COMMIT}")
    if meta["authors"] != META_AUTHORS:
        errs.append(f"authors must be {META_AUTHORS}")
    if meta["affiliation"] != META_AFFILIATION:
        errs.append(f"affiliation must be {META_AFFILIATION!r}")
    errs += [f"field {k} is not approved by the owner" for k in ("orcid", "email") if k in meta]
    if dir_name(str(meta["supersedes"])) != dir_name(p.get("supersedes", "")):
        errs.append(f"supersedes {meta['supersedes']!r} differs from papers.toml ({p.get('supersedes', '')!r})")
    for k in ("id", "title", "short_title", "abstract"):
        if not str(meta[k]).strip():
            errs.append(f"empty {k}")
    if not isinstance(meta["keywords"], list) or not meta["keywords"]:
        errs.append("keywords must be a nonempty list")
    if not isinstance(meta["msc_secondary"], list):
        errs.append("msc_secondary must be a list")
    else:
        for c in [meta["msc_primary"]] + list(meta["msc_secondary"]):
            if not MSC_RE.match(str(c)):
                errs.append(f"malformed MSC2020 code {c!r}")
    if not isinstance(meta["registry_ids"], list):
        errs.append("registry_ids must be a list")
    else:
        errs += [f"unknown registry identifier {x}" for x in meta["registry_ids"] if x not in ids]
    low = str(meta["abstract"]).lower()
    errs += [f"abstract claims {w!r}" for w in ("peer reviewed", "peer-reviewed", "accepted") if w in low]
    return errs


def check_papers(ids, errors, warnings, strict):
    _, papers = load_registry()
    dirs = {p["dir"] for p in papers}
    seen_ids = {}
    for p in papers:
        where = f"papers.toml: {p['number']} v{p['version']} ({dir_name(p['dir'])})"
        for k in ("number", "dir", "title", "status", "version", "release", "principal"):
            if not p.get(k):
                errors.append(f"{where}: missing field {k}")
        if p.get("supersedes"):
            if p["supersedes"] not in dirs:
                errors.append(f"{where}: supersedes {p['supersedes']}, which has no entry")
            elif not (ROOT / p["supersedes"]).exists():
                errors.append(f"{where}: superseded directory {p['supersedes']} does not exist")
        if p["layout"] == "released" and not (ROOT / p["dir"]).exists():
            errors.append(f"{where}: directory {p['dir']} does not exist")
        meta = p["metadata"]
        if meta is None:
            if p["layout"] == "wave2" and (ROOT / p["dir"]).exists():
                errors.append(f"{where}: manuscript directory has no metadata.toml")
            if not p["abstract"]:
                errors.append(f"{where}: neither an abstract nor a summary")
            continue
        for e in validate_metadata(meta, p, ids):
            errors.append(f"{p['dir']}/metadata.toml: {e}")
        mid = meta.get("id")
        if mid in seen_ids:
            errors.append(f"{p['dir']}/metadata.toml: id {mid!r} also used by {seen_ids[mid]}")
        seen_ids[mid] = p["dir"]
        missing = [f for f in WAVE2_FILES if not (ROOT / p["dir"] / f).exists()]
        if missing and p["layout"] == "wave2":
            (errors if strict else warnings).append(
                f"missing target {p['dir']}/{{{', '.join(missing)}}} (listed by metadata.toml)")


def check_id_mentions(ids, errors):
    for md in markdown_files():
        if md.is_relative_to(ROOT / "docs/registry"):
            continue
        for m in ID_RE.finditer(md.read_text(encoding="utf-8")):
            if m.group(0) not in ids:
                errors.append(f"{md.relative_to(ROOT)}: mentions unknown result {m.group(0)}")


def check_topics(errors):
    _, entries = load_manifest()
    topics = load_topics()
    assigned = defaultdict(list)
    for key, t in topics.items():
        for m in t["modules"]:
            assigned[m].append(key)
    modules = {e["file"][len("NormalityChecker/"):-len(".lean")] for e in entries}
    for m in sorted(modules):
        if len(assigned.get(m, [])) != 1:
            errors.append(f"docs/data/topics.toml: module {m} has topics {assigned.get(m, [])}")
    for m in sorted(set(assigned) - modules):
        if not (ROOT / f"NormalityChecker/{m}.lean").exists():
            errors.append(f"docs/data/topics.toml: no such module {m}")


def check_figures(errors):
    out = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/figures/build.py"), "--check"],
                         capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        errors.extend("figures: " + l for l in out.stdout.strip().splitlines() if l and "current" not in l)


def check_figure_sources(errors):
    manifest, _ = load_manifest()
    for f in load_figures():
        for src in f.get("sources", []):
            if src.startswith("NormalityChecker."):
                if src in manifest or source_lookup(src):
                    continue
                label = src.rsplit(".", 1)[-1]
                pat = re.compile(rf"^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?(?:def|abbrev|structure)\s+{re.escape(label)}\b", re.M)
                if not any(pat.search(p.read_text(encoding="utf-8")) for p in (ROOT / "NormalityChecker").rglob("*.lean")):
                    errors.append(f"figures: {f['slug']} cites unknown declaration {src}")
            elif not (ROOT / src.partition("#")[0]).exists():
                errors.append(f"figures: {f['slug']} cites missing file {src}")
        for rid in f.get("results", []):
            if not ID_RE.fullmatch(rid):
                errors.append(f"figures: {f['slug']} has malformed result {rid}")


def check_readme_figures(errors):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for m in re.finditer(r'<img src="([^"]+)"([^>]*)>', readme):
        if 'alt="' not in m.group(2) or 'alt=""' in m.group(2):
            errors.append(f"README.md: image without alternative text: {m.group(1)}")


def check_group_leading(results, errors, groups=None):
    """The `leading` list of each subject group names registered results of that group, once each."""
    group_of = {r.get("id"): r.get("group") for r in results}
    for g in load_groups() if groups is None else groups:
        lead = g.get("leading", [])
        if len(set(lead)) != len(lead):
            errors.append(f"docs/data/groups.toml: duplicate identifier in leading of {g['key']}")
        for rid in lead:
            if group_of.get(rid) != g["key"]:
                errors.append(f"docs/data/groups.toml: leading result {rid} of {g['key']} is "
                              + ("not a registered result" if rid not in group_of else f"in group {group_of[rid]}"))


def check_index_fields(results, errors):
    """Subject group, quantifier tags and typed relations of every result (docs/registry/SCHEMA.md)."""
    groups = {g["key"] for g in load_groups()}
    numbers = [g.get("number") for g in load_groups()]
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append("docs/data/groups.toml: group numbers must run 1, 2, … in order")
    used = set()
    typed_pairs = {}
    for r in results:
        where = f"{r.get('_file')}:{r.get('id', '?')}"
        rid = r.get("id")
        if r.get("group") not in groups:
            errors.append(f"{where}: group {r.get('group')!r} is not a key of docs/data/groups.toml")
        used.add(r.get("group"))
        q = r.get("quantifiers")
        if not isinstance(q, list):
            errors.append(f"{where}: missing quantifiers (use [] when the statement has none)")
        else:
            if not set(q) <= set(QUANTIFIERS) or len(set(q)) != len(q):
                errors.append(f"{where}: quantifiers {q} must be distinct tags from {', '.join(QUANTIFIERS)}")
            elif q != [t for t in QUANTIFIERS if t in q]:
                errors.append(f"{where}: list quantifiers in the order {', '.join(QUANTIFIERS)}")
        for field in list(RELATIONS) + ["related"]:
            vals = r.get(field, [])
            if not isinstance(vals, list):
                errors.append(f"{where}: {field} must be a list")
                continue
            if rid in vals:
                errors.append(f"{where}: {field} names the result itself")
            if len(set(vals)) != len(vals):
                errors.append(f"{where}: duplicate identifier in {field}")
        for field in RELATIONS:
            for other in r.get(field, []):
                pair = frozenset((rid, other))
                if pair in typed_pairs:
                    errors.append(f"{where}: the pair {rid}, {other} is typed twice "
                                  f"({typed_pairs[pair]} and {field}); give one relation per pair")
                typed_pairs[pair] = field
    by_id = {r.get("id"): r for r in results}
    for r in results:
        for other in r.get("related", []):
            if frozenset((r.get("id"), other)) in typed_pairs:
                errors.append(f"{r.get('_file')}:{r.get('id')}: {other} is listed under related and also has a "
                              f"typed relation ({typed_pairs[frozenset((r.get('id'), other))]})")
    for g in sorted(groups - used):
        errors.append(f"docs/data/groups.toml: group {g} has no results")
    for field in ACYCLIC:
        graph = {rid: [x for x in r.get(field, []) if x in by_id] for rid, r in by_id.items()}
        state = {}
        for start in graph:
            if state.get(start):
                continue
            stack = [(start, iter(graph[start]))]
            state[start] = 1
            while stack:
                node, it = stack[-1]
                nxt = next(it, None)
                if nxt is None:
                    state[node] = 2
                    stack.pop()
                elif state.get(nxt) == 1:
                    cycle = [n for n, _ in stack][[n for n, _ in stack].index(nxt):] + [nxt]
                    errors.append(f"registry: {field} relations form a cycle: {' → '.join(cycle)}")
                    state[nxt] = 2
                elif not state.get(nxt):
                    state[nxt] = 1
                    stack.append((nxt, iter(graph[nxt])))


PHASE_KINDS = ("checkpoint", "interval", "phase")
PHASE_FIELDS = ("key", "kind", "number", "title", "headline", "review", "folders", "receipts", "lean_modules",
                "results")


def check_phases(ids, errors):
    """docs/data/phases.toml: paths exist, modules and results are known, and each result has one phase."""
    where = "docs/data/phases.toml"
    try:
        phases = load_phases()
    except (OSError, tomllib.TOMLDecodeError) as exc:
        errors.append(f"{where}: {exc}")
        return
    modules = {m for u in lean_units.load_units() for m in u["modules"]}
    keys, seen = set(), {}
    shallow = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--is-shallow-repository"],
                             capture_output=True, text=True).stdout.strip() != "false"
    for p in phases:
        at = f"{where}:{p.get('key', '?')}"
        for f in PHASE_FIELDS:
            if f not in p:
                errors.append(f"{at}: missing field {f}")
        if p.get("key") in keys:
            errors.append(f"{at}: duplicate key")
        keys.add(p.get("key"))
        if p.get("kind") not in PHASE_KINDS:
            errors.append(f"{at}: kind must be one of {', '.join(PHASE_KINDS)}")
        paths = [p.get("review", "")] + p.get("folders", []) + p.get("receipts", [])
        for t in p.get("track", []):
            paths += t.get("notes", []) + [t.get("receipt", "")]
            if not t.get("name"):
                errors.append(f"{at}: track without a name")
        for path in paths:
            if not path or not (ROOT / path).exists():
                errors.append(f"{at}: missing path {path!r}")
        for m in p.get("lean_modules", []):
            if m not in modules:
                errors.append(f"{at}: {m} is not a module of docs/data/lean-units.toml")
        for rid in p.get("results", []):
            if rid not in ids:
                errors.append(f"{at}: unknown result {rid}")
            elif rid in seen:
                errors.append(f"{at}: {rid} is already listed under {seen[rid]}")
            seen[rid] = p.get("key")
        if ("start" in p) != ("end" in p) or ("start" in p and p["start"] > p["end"]):
            errors.append(f"{at}: start and end must both be present, with start ≤ end")
        for c in ("first_commit", "last_commit"):
            if c in p:
                if not re.fullmatch(r"[0-9a-f]{40}", p[c]):
                    errors.append(f"{at}: {c} must be a full commit hash")
                elif not shallow and subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", p[c] + "^{commit}"],
                                                    capture_output=True).returncode:
                    errors.append(f"{at}: {c} {p[c]} is not a commit of this repository")
    for rid in sorted(set(ids) - set(seen)):
        errors.append(f"{where}: result {rid} is not listed under any phase")
    listed = {m for p in phases for m in p.get("lean_modules", [])}
    for m in sorted(modules - listed):
        errors.append(f"{where}: Lean module {m} is not listed under any phase")


def check_drift(results, errors):
    """Stale totals in hand-written pages, benchmark lists missing a result that names the benchmark, and posted
    preprints missing from the paper manifest (scripts/drift_checks.py)."""
    import drift_checks
    c_data, f_data = load_benchmarks()
    facts = {"registered results": len(results), "Lean declarations": len(load_manifest()[1]),
             "library modules": sum(len(u["modules"]) for u in lean_units.load_units()),
             "barriers": len(tomllib.loads((ROOT / "docs/atlas/barriers.toml").read_text(encoding="utf-8")).get("barrier", [])),
             "posted preprints": len(tomllib.loads((ROOT / "papers/alphaxiv-records.toml").read_text(encoding="utf-8")).get("record", [])),
             "benchmark constants": len(c_data.get("constant", [])), "arithmetic families": len(f_data.get("family", []))}
    errors.extend(drift_checks.stale_counts(ROOT, facts))
    errors.extend(drift_checks.benchmark_mentions(results, c_data, f_data))
    errors.extend(drift_checks.posted_preprints(ROOT))


def cmd_check(args):
    errors, warnings = [], []
    files = derived(False)
    for path, text in files.items():
        p = ROOT / path
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            errors.append(f"{path} is stale. Run python3 scripts/portal.py build")
    ids = check_registry(errors, warnings)
    blurb_errors, blurb_warnings, _ = reader_schema.check_root(ROOT, strict=args.require_blurbs)
    errors.extend(f"blurb: {e}" for e in blurb_errors)
    warnings.extend(f"blurb: {w}" for w in blurb_warnings)
    registered = load_registry()[0]
    errors.extend(reader_digest.check_digest(
        {p: t for p, t in files.items() if p.startswith(reader_digest.DIGEST_DIR + "/")},
        registered, load_groups(), load_phases(), root=ROOT, strict=args.require_blurbs))
    errors.extend(f"{path}: stale generated page. Run python3 scripts/portal.py build"
                  for path in reader_digest.stale_files(files, ROOT))
    check_index_fields(registered, errors)
    check_group_leading(registered, errors)
    check_phases(ids, errors)
    check_benchmarks(ids, errors)
    check_open_problems(ids, errors)
    check_occurrence_benchmarks(ids, errors)
    check_id_mentions(ids, errors)
    check_topics(errors)
    check_papers(ids, errors, warnings, args.strict)
    check_links(errors, warnings, args.strict)
    check_readme_figures(errors)
    check_figure_sources(errors)
    errors.extend(lean_units.check() + lean_units.check_generated())
    check_drift(registered, errors)
    if not args.skip_figures:
        check_figures(errors)
    pending = sorted({w.split("missing target ", 1)[1].lstrip("./") for w in warnings if "missing target" in w})
    for w in warnings:
        if "missing target" not in w:
            print(f"warning: {w}")
    if pending:
        print(f"warning: {len(pending)} manuscript paths are linked but not yet present "
              f"(--strict makes this an error): {', '.join(pending)}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        return 1
    print(f"Portal verified: {len(ids)} registered results, {len(markdown_files())} Markdown files, "
          f"links, anchors, identifiers, topics and figures.")
    return 0


def cmd_link(args):
    manifest, _ = load_manifest()
    results, _ = load_registry()
    r = next((x for x in results if x["id"] == args.id), None)
    if not r:
        print(f"unknown identifier {args.id}")
        return 1
    commit = args.commit or subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                           text=True).stdout.strip()
    print(f"{r['id']} · {r['title']}")
    for n in r.get("lean", []):
        e = resolve(n, manifest)
        print(f"  {n}\n    {REPO}/blob/{commit}/{e['file']}#L{e['line']}")
    print(f"  registry: {REPO}/blob/{commit}/docs/results.md#{anchor(r['id'])}")
    print("  (line numbers are taken from the current checkout; pass the commit that contains them)")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    c = sub.add_parser("check")
    c.add_argument("--strict", action="store_true", help="fail on missing manuscript files")
    c.add_argument("--skip-figures", action="store_true")
    c.add_argument("--require-blurbs", "--strict-blurbs", action="store_true",
                   help="every result needs a plain-language blurb, whatever docs/data/blurb-coverage.toml says")
    l = sub.add_parser("link")
    l.add_argument("id")
    l.add_argument("--commit")
    args = ap.parse_args(argv)
    return {"build": cmd_build, "check": cmd_check, "link": cmd_link}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
