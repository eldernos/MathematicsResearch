#!/usr/bin/env python3
"""Build the static research landing site and the manuscript bibliography.

    python3 scripts/site.py build [--out site] [--strict] [--base-url URL]
    python3 scripts/site.py bib [--check]      # write (or verify) papers/BIBLIOGRAPHY.bib

``build`` writes plain HTML and one stylesheet into ``site/`` (git-ignored build output): a research overview,
a result browser and one page per current manuscript. The pages need no JavaScript, load no external fonts,
scripts or trackers. Manuscript pages carry Highwire Press ``citation_*`` meta tags and schema.org
``ScholarlyArticle`` JSON-LD. The manuscript data come from
``docs/registry/papers.toml`` and from each manuscript's ``metadata.toml`` (see scripts/portal.py). With
``--strict`` a missing ``metadata.toml`` or ``paper.pdf`` is an error; without it the page is built from the
registry summary and marked as pending.

Each manuscript page is deployed next to a byte-identical copy of its ``paper.pdf`` (checked against
``papers/SHA256SUMS`` in ``--strict`` mode), and ``citation_pdf_url`` points to that same-directory copy, which is
what Google Scholar's inclusion guidelines require. ``sitemap.xml`` and ``robots.txt`` are written beside the pages.

Nothing here submits anything to an index. The meta tags and structured data describe the pages; whether any
search service lists them is outside this repository's control.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import html
import json
import tomllib
import pathlib
import re
import shutil
import subprocess
import sys

import portal

ROOT = portal.ROOT
REPO = portal.REPO
RAW = "https://raw.githubusercontent.com/eldernos/MathematicsResearch"
BASE_URL = "https://eldernos.github.io/MathematicsResearch/"
DEFAULT_BRANCH = "main"
SITE_TITLE = "Arithmetic Digit Distributions"
MANUSCRIPT_COLLECTION_TITLE = "Normality and Discrepancy of Arithmetic Expansions"
DESCRIPTION = ("Research on normality, convergence dynamics and information in the radix expansions of "
               "explicit real numbers, with written proofs, Lean 4 formalization and exact computations.")
CONVERGENCE_FIGURE = "classical-denominator-growth"
AUTHOR_GIVEN, AUTHOR_FAMILY, AFFILIATION = "Christopher", "Anderson", "Independent Researcher"
AUTHOR_NAME = f"{AUTHOR_GIVEN} {AUTHOR_FAMILY}"
AUTHOR_BIB = f"{AUTHOR_FAMILY}, {AUTHOR_GIVEN}"
AUTHOR_PROFILE = "https://www.alphaxiv.org/@christopher-anderson"  # owner-supplied alphaXiv profile
BIB_FILE = "papers/BIBLIOGRAPHY.bib"
CANDIDATE_YEAR = "2026"
REVIEW_STATEMENT = ("Not peer reviewed. The written proofs, literature comparisons and priority statements have "
                    "been checked only by AI models from different providers; cross-model review is not "
                    "independent human peer review. The Lean kernel checks only the declarations listed in each "
                    "manuscript's verification map.")
AI_STATEMENT = ("The research was carried out with extensive AI assistance: mathematical exploration, proof "
                "development, Lean 4 formalization, computational verification, literature investigation and "
                "manuscript preparation were done largely by large language models from several providers, "
                "directed by the repository owner, who is responsible for its release.")

STYLE = """\
:root{--bg:#fbfbf8;--fg:#1c1f23;--muted:#4a525c;--line:#d5d8dc;--link:#0b5cad;--visited:#5b3d9a;--card:#f1f3f5;--warn:#7a3b00;--warnbg:#fff4e5}
@media (prefers-color-scheme:dark){:root{--bg:#14171a;--fg:#e8eaed;--muted:#aab2bb;--line:#363c43;--link:#7fb8f5;--visited:#b9a0f0;--card:#1d2226;--warn:#ffcf99;--warnbg:#2b2113}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:1.0625rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.wrap{max-width:48rem;margin:0 auto;padding:0 1rem 3rem}
a{color:var(--link);text-underline-offset:.16em}a:visited{color:var(--visited)}
:focus-visible{outline:3px solid var(--link);outline-offset:2px}
.skip{position:absolute;left:-999px;top:0;background:var(--card);padding:.5rem 1rem}.skip:focus{left:0;z-index:10}
header.site{border-bottom:1px solid var(--line);margin-bottom:1.5rem}
header.site .wrap{padding-top:.75rem;padding-bottom:.75rem;display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;align-items:baseline}
header.site strong{font-size:1rem}
nav ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.25rem 1rem}
h1,h2,h3{line-height:1.25;text-wrap:balance}
h1{font-size:1.75rem;margin:.5rem 0}h2{font-size:1.3rem;margin:2rem 0 .5rem}h3{font-size:1.1rem}
.research-title{font-family:Georgia,"Times New Roman",serif;font-size:2.75rem;letter-spacing:-.025em}
.subtitle{font-size:1.2rem;color:var(--muted);margin:.15rem 0 1.25rem}
.byline{color:var(--muted);margin:.25rem 0 1rem}
.notice{background:var(--warnbg);color:var(--warn);border:1px solid var(--line);padding:.6rem .9rem;border-radius:4px;margin:1rem 0}
.pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:0 .6rem;font-size:.9rem;background:var(--card);margin-right:.35rem}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:.97rem}
th,td{border-bottom:1px solid var(--line);padding:.4rem .5rem;text-align:left;vertical-align:top}
th{background:var(--card)}
pre{background:var(--card);border:1px solid var(--line);padding:.75rem;overflow-x:auto;font-size:.9rem;border-radius:4px}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em}
.math{font-family:"Cambria Math","STIX Two Math","Latin Modern Math",serif;font-style:italic}
.flagship{border-top:1px solid var(--line);padding-top:.85rem;margin:1.4rem 0}
.flagship h3{margin:0 0 .35rem}
.evidence{font-size:.9rem;color:var(--muted);font-weight:600;margin:.3rem 0}
.proof-links{font-size:.95rem;margin:.45rem 0}
.research-figure{margin:1.3rem 0;padding:.85rem 1rem;background:var(--card)}
.research-figure figcaption{font-size:.94rem;color:var(--muted);margin-top:.55rem}
.research-figure img{display:block;max-width:100%;height:auto}
.research-figure math{font-size:1.15rem}
.paths{columns:2;column-gap:2rem;padding-left:1.25rem}
.paths li{break-inside:avoid;margin-bottom:.25rem}
.terms dt{font-weight:650;margin-top:.65rem}.terms dd{margin:0}
ul.plain{padding-left:1.2rem}
footer{border-top:1px solid var(--line);margin-top:2.5rem;padding-top:1rem;color:var(--muted);font-size:.95rem}
@media (max-width:40em){h1{font-size:1.65rem}.research-title{font-size:2rem}body{font-size:1rem}.paths{columns:1}}
@media print{header.site nav,.skip{display:none}}
"""


# ---------------------------------------------------------------------------
# small helpers

def esc(s) -> str:
    return html.escape(str(s), quote=True)


def inline(text: str) -> str:
    """Escape text and render the *emphasis* and $tex$ spans that appear in abstracts."""
    out = esc(text)
    out = re.sub(r"\$([^$]+)\$", lambda m: f'<span class="math">{m.group(1)}</span>', out)
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", out)


def paragraphs(text: str):
    return [" ".join(chunk.split()) for chunk in re.split(r"\n\s*\n", text.strip()) if chunk.strip()]


def git(*args) -> str:
    try:
        out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    except OSError:
        return ""
    return out.stdout.strip() if out.returncode == 0 else ""


def tag_exists(tag: str) -> bool:
    return bool(git("rev-parse", "-q", "--verify", f"refs/tags/{tag}^{{commit}}"))


def commit_date_utc(*args) -> str:
    """UTC calendar date of the newest commit selected by ``git log -1 ARGS`` (the %cs date is in the committer's
    local zone, which put the 2026-11-26 01:08 UTC release on 2026-11-25)."""
    stamp = git("log", "-1", "--format=%cI", *args)
    if not stamp:
        return ""
    return datetime.datetime.fromisoformat(stamp).astimezone(datetime.timezone.utc).date().isoformat()


def tag_date(tag: str) -> str:
    return commit_date_utc(tag) if tag_exists(tag) else ""


def paper_date(p) -> str:
    """ISO date of the manuscript: metadata ``date``, else the last commit touching its directory."""
    meta = p.get("metadata") or {}
    if meta.get("date"):
        return str(meta["date"])
    return commit_date_utc("--", p["dir"]) or datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def slug(p) -> str:
    return portal.dir_name(p["dir"])


def named_author(p) -> bool:
    """The wave-2 manuscripts carry the author line; the archived v1.1 PDFs do not."""
    return p["layout"] == "wave2"


def pdf_urls(p, tag=None, directory=None):
    tag = tag or p["release"]
    d = directory or p["dir"]
    return f"{RAW}/{tag}/{d}/paper.pdf", f"{REPO}/blob/{DEFAULT_BRANCH}/{d}/paper.pdf"


def pdf_path(p) -> pathlib.Path:
    return ROOT / p["dir"] / "paper.pdf"


def sha256_file(path) -> str:
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def recorded_sha256() -> dict:
    """``papers/SHA256SUMS`` as {repository-relative path: hex digest}."""
    path = ROOT / "papers" / "SHA256SUMS"
    out = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.fullmatch(r"([0-9a-f]{64}) [ *](\S+)", line.strip())
            if m:
                out[m.group(2)] = m.group(1)
    return out


def tag_version(e, tag) -> str:
    if tag == "manuscripts-v1.0.0":
        return "1.0"
    if tag == portal.RELEASED_TAG and e["layout"] == "released":
        return "1.1"
    return e["version"] + (" (retained)" if e["layout"] == "released" else "")


def history(p, by_dir):
    """Rows (version, tag, directory) for the manuscript and the versions it supersedes, newest first."""
    rows, e = [], p
    while e:
        for tag in reversed(e["tags"]):
            rows.append((tag_version(e, tag), tag, e["dir"]))
        e = by_dir.get(e.get("supersedes"))
    return rows


# ---------------------------------------------------------------------------
# citation data

def bib_key(p) -> str:
    return "anderson-" + re.sub(r"^\d+-", "", slug(p))


def bib_note(p) -> str:
    if p["layout"] == "released":
        return (f"Version {p['version']}, release {portal.RELEASED_TAG}. Preprint draft; not peer reviewed. "
                "The archived PDF carries no author line.")
    note = (f"Version {p['version']}, preprint draft in release {portal.CANDIDATE_TAG}. "
            "Not peer reviewed. AI-assisted research; see the AI-use statement in the manuscript.")
    ax = alphaxiv_record(p.get("metadata"))
    if ax:
        note += f" Also posted on alphaXiv's AI Track (screening is not peer review): {ax}."
    return note


def bibtex(p, year=None, url=None) -> str:
    year = year or CANDIDATE_YEAR
    url = url or f"{REPO}/tree/{DEFAULT_BRANCH}/{p['dir']}"
    return (f"@unpublished{{{bib_key(p)},\n"
            f"  author = {{{AUTHOR_BIB}}},\n"
            f"  title  = {{{p['title']}}},\n"
            f"  year   = {{{year}}},\n"
            f"  note   = {{{bib_note(p)}}},\n"
            f"  url    = {{{url}}}\n}}")


def release_bibtex(tag, year, papers_list) -> str:
    key = "anderson-release-" + tag.removeprefix("manuscripts-")
    return (f"@misc{{{key},\n"
            f"  author       = {{{AUTHOR_BIB}}},\n"
            f"  title        = {{{MANUSCRIPT_COLLECTION_TITLE}: manuscript release {tag.removeprefix('manuscripts-')}}},\n"
            f"  year         = {{{year}}},\n"
            f"  howpublished = {{GitHub release {tag}}},\n"
            f"  note         = {{{papers_list}}},\n"
            f"  url          = {{{REPO}/releases/tag/{tag}}}\n}}")


def build_bibliography(papers) -> str:
    out = ["% Generated by scripts/site.py bib from docs/registry/papers.toml. Do not edit by hand.",
           "% Author: Christopher Anderson, Independent Researcher (no ORCID, email or other affiliation).",
           "% These are preprint drafts. None has been peer reviewed. The v1.0.0 and v1.1.0 archives carry no",
           "% author line; the author field records the repository owner who is responsible for the release.",
           ""]
    out.append("% Release manuscripts-v2.0.0: current manuscripts")
    for p in sorted((q for q in papers if q["current"]), key=portal.paper_key):
        out += [bibtex(p), ""]
    out.append("% Historical releases (kept unchanged at their tags)")
    for tag, what in (("manuscripts-v1.0.0", "First release of Papers I to V."),
                      ("manuscripts-v1.1.0", "Papers I to V, version 1.1. Superseded in part by manuscripts-v2.0.0.")):
        year = (tag_date(tag) or "2026")[:4]
        out += [release_bibtex(tag, year, what + " Preprint drafts; not peer reviewed."), ""]
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# structured data

def meta_tag(name, content) -> str:
    return f'<meta name="{esc(name)}" content="{esc(content)}">'


def highwire(p, url, date, keywords, local_pdf=None) -> list[str]:
    """``local_pdf`` is the deployed same-directory copy; without it the immutable release-tag URL is used."""
    pdf = local_pdf or pdf_urls(p)[0]
    tags = [meta_tag("citation_title", p["title"])]
    if named_author(p):
        tags.append(meta_tag("citation_author", AUTHOR_BIB))
        tags.append(meta_tag("citation_author_institution", AFFILIATION))
    tags += [meta_tag("citation_publication_date", date.replace("-", "/")),
             meta_tag("citation_pdf_url", pdf),
             meta_tag("citation_abstract_html_url", url),
             meta_tag("citation_language", "en")]
    if keywords:
        tags.append(meta_tag("citation_keywords", "; ".join(keywords)))
    if (p.get("metadata") or {}).get("license") == "CC-BY-4.0":
        tags.append(meta_tag("DC.rights", "https://creativecommons.org/licenses/by/4.0/"))
    return tags


def jsonld(p, url, date, keywords, abstract, local_pdf=None, record=None) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "@id": url,
        "url": url,
        "headline": p["title"],
        "name": p["title"],
        "abstract": abstract,
        "inLanguage": "en",
        "datePublished": date,
        "version": p["version"],
        "keywords": keywords,
        "isAccessibleForFree": True,
        "creativeWorkStatus": "Preprint draft, not peer reviewed",
        "encoding": [{"@type": "MediaObject", "contentUrl": u, "encodingFormat": "application/pdf"}
                     for u in ([local_pdf] if local_pdf else []) + [pdf_urls(p)[0]]],
        "isBasedOn": {"@type": "SoftwareSourceCode", "codeRepository": REPO, "name": SITE_TITLE},
    }
    if record:
        data["sameAs"] = [record]  # the alphaXiv preprint record; creativeWorkStatus keeps the review caveat
    if (p.get("metadata") or {}).get("license") == "CC-BY-4.0":
        data["license"] = "https://creativecommons.org/licenses/by/4.0/"
    if named_author(p):
        data["author"] = {"@type": "Person", "name": AUTHOR_NAME, "givenName": AUTHOR_GIVEN,
                          "familyName": AUTHOR_FAMILY,
                          "affiliation": {"@type": "Organization", "name": AFFILIATION},
                          "url": AUTHOR_PROFILE}
    return json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")


# ---------------------------------------------------------------------------
# HTML

def page(title, body, *, depth, description, head_extra=(), canonical=None) -> str:
    up = "../" * depth
    canon = f'<link rel="canonical" href="{esc(canonical)}">' if canonical else ""
    extra = "\n".join(head_extra)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{canon}
<link rel="stylesheet" href="{up}style.css">
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site"><div class="wrap">
<strong><a href="{up}index.html">{esc(SITE_TITLE)}</a></strong>
<nav aria-label="Site"><ul>
<li><a href="{up}index.html#headline-results">Theorems</a></li>
<li><a href="{up}results/index.html">Browse results</a></li>
<li><a href="{up}index.html#classical">Benchmarks</a></li>
<li><a href="{up}index.html#manuscripts">Manuscripts</a></li>
<li><a href="{REPO}">Repository</a></li>
</ul></nav>
</div></header>
<main id="main" class="wrap" tabindex="-1">
{body}
</main>
<footer><div class="wrap">
<p>{esc(REVIEW_STATEMENT)}</p>
<p>Corrections, missing references and questions: <a href="{REPO}/issues">GitHub issues</a>. This page uses no scripts, fonts or trackers.</p>
</div></footer>
</body>
</html>
"""


def byline(p) -> str:
    if named_author(p):
        return (f'<p class="byline"><a href="{esc(AUTHOR_PROFILE)}">{esc(AUTHOR_NAME)}</a>'
                f' · {esc(AFFILIATION)}</p>')
    return (f'<p class="byline">{esc(AUTHOR_NAME)} · {esc(AFFILIATION)} (repository owner). '
            "The archived PDF of this version carries no author line.</p>")


def link(url, text) -> str:
    return f'<a href="{esc(url)}">{esc(text)}</a>'


def alphaxiv_record(meta):
    """The alphaXiv URL recorded for this manuscript's permanent id, if any (papers/alphaxiv-records.toml)."""
    path = ROOT / "papers" / "alphaxiv-records.toml"
    if not meta or not path.is_file():
        return None
    manuscript = str(meta.get("id", "")).strip()
    for record in tomllib.loads(path.read_text(encoding="utf-8")).get("record", []):
        url = str(record.get("alphaxiv", ""))
        if record.get("id") == manuscript and url.startswith("https://www.alphaxiv.org/"):
            return url
    return None


def manuscript_page(p, by_dir, base, strict):
    meta = p["metadata"]
    if meta is None and strict and p["layout"] == "wave2":
        raise SystemExit(f"error: {p['dir']}/metadata.toml is missing")
    if strict and not (ROOT / p["dir"] / "paper.pdf").exists():
        raise SystemExit(f"error: {p['dir']}/paper.pdf is missing")
    pending = meta is None and p["layout"] == "wave2"
    keywords, primary, secondary = p["keywords"], p["msc_primary"], p["msc_secondary"]
    date = paper_date(p)
    url = f"{base}papers/{slug(p)}/"
    abstract = p["abstract"]
    pdf, fallback = pdf_urls(p)
    d = p["dir"]
    blob = f"{REPO}/blob/{DEFAULT_BRANCH}/{d}"
    cand = p["layout"] == "wave2"
    tag = p["release"]

    parts = [f"<h1>{esc(p['title'])}</h1>", byline(p),
             f'<p><span class="pill">Version {esc(p["version"])}</span>'
             f'<span class="pill">{esc(portal.paper_label(p))}</span>'
             f'<span class="pill">{esc(tag)}{" (candidate)" if tag == portal.CANDIDATE_TAG and not tag_exists(tag) else ""}</span></p>']
    if pending:
        parts.append('<p class="notice">This manuscript’s metadata file is not yet available; the text below is a '
                     "provisional registry summary, not the manuscript’s abstract.</p>")
    record = alphaxiv_record(meta)
    if record:
        parts.append(f'<p>Published on alphaXiv: <a href="{esc(record)}">{esc(record)}</a> '
                     "(alphaXiv screens submissions; screening is not peer review).</p>")
    parts.append(f'<p class="notice">{esc(REVIEW_STATEMENT)}</p>')
    parts.append("<h2>Abstract</h2>")
    parts += [f"<p>{inline(x)}</p>" for x in paragraphs(abstract)]
    if keywords:
        parts.append("<h2>Keywords</h2>")
        parts.append("<p>" + ", ".join(esc(k) for k in keywords) + "</p>")
    if meta and meta.get("license") == "CC-BY-4.0":
        parts.append("<h2>Licence</h2>")
        parts.append('<p>&copy; 2026 Christopher Anderson. The manuscript is licensed under '
                     '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> '
                     f'(<a href="{REPO}/blob/{DEFAULT_BRANCH}/LICENSE-MANUSCRIPTS.md">scope</a>); code in the repository is MIT.</p>')
    if primary:
        codes = [primary] + secondary
        items = "".join(
            f'<li><a href="https://zbmath.org/classification/?q=cc%3A{esc(c)}"><code>{esc(c)}</code></a>'
            f'{" (primary)" if c == primary else ""}</li>' for c in codes)
        parts.append(f"<h2>MSC2020 classification</h2><ul class=\"plain\">{items}</ul>")
    has_pdf = pdf_path(p).is_file()
    local_pdf = f"{url}paper.pdf" if has_pdf else None
    parts.append("<h2>Download</h2>")
    dl = []
    if has_pdf:
        dl.append(f'<li>{link("paper.pdf", "PDF (copy served from this site)")}; SHA-256 '
                  f'<code>{esc(sha256_file(pdf_path(p)))}</code>, the digest recorded in '
                  f'{link(f"{REPO}/blob/{DEFAULT_BRANCH}/papers/SHA256SUMS", "papers/SHA256SUMS")}</li>')
    dl.append(f'<li>{link(pdf, "PDF at release tag " + tag + " (immutable)")}</li>')
    if record:
        dl.append(f'<li>{link(record + ".pdf", "PDF on alphaXiv")} (the alphaXiv record is not peer review)</li>')
    parts.append('<ul class="plain">' + "".join(dl) +
                 f'<li>{link(fallback, "PDF on the main branch (fallback if the release tag is not yet published)")}</li>'
                 f'<li>{link(blob + "/paper.tex", "LaTeX source")}</li>'
                 f'<li>{link(blob + "/references.bib", "References (BibTeX)")}</li></ul>')
    parts.append("<h2>Formal verification and reproducibility</h2>")
    ver = [f'<li>{link(blob + "/VERIFICATION.md", "Verification map")}: one row per theorem with its evidence label, '
           "Lean declarations, external inputs and reproduction command.</li>"] if cand else []
    if cand:
        ver.append(f'<li>{link(blob + "/LEDGER.md", "Claim-to-source ledger")} for priority and literature '
                   "comparisons.</li>")
        if p.get("supersedes"):
            ver.append(f'<li>{link(blob + "/CHANGES.md", "What changed")} relative to version '
                       f'{esc(by_dir[p["supersedes"]]["version"])}.</li>')
    else:
        ver.append(f'<li>{link(blob + "/REVIEW.md", "Reviewer guide")} and '
                   f'{link(blob + "/CORRESPONDENCE.md", "correspondence check")} for the archived version.</li>')
    ids = p.get("results") or p["principal"]
    ver.append("<li>Registry results: " + ", ".join(
        link(f"{REPO}/blob/{DEFAULT_BRANCH}/docs/results.md#{x.lower()}", x) for x in ids) + ".</li>")
    ver.append(f'<li>Lean sources and axiom audit at the pinned commit: '
               f'{link(f"{REPO}/tree/{portal.WAVE2_LEAN_COMMIT}", portal.WAVE2_LEAN_COMMIT[:7])} · '
               f'{link(f"{REPO}/blob/{DEFAULT_BRANCH}/docs/verification.md", "how to reproduce the build")}.</li>')
    ver.append("<li>Evidence labels used in the manuscripts: Kernel-verified, Lean-supported paper proof, Paper proof, "
               "Finite certificate, Conditional, External input.</li>")
    parts.append('<ul class="plain">' + "".join(ver) + "</ul>")
    parts.append("<h2>How to cite</h2>")
    parts.append("<p>The archived record is a preprint draft. Cite the version and the release tag.</p>")
    parts.append(f"<pre><code>{esc(bibtex(p, year=date[:4], url=url))}</code></pre>")
    parts.append("<h2>Version history</h2>")
    rows = []
    for version, t, directory in history(p, by_dir):
        raw, _ = pdf_urls(p, t, directory)
        when = tag_date(t) or ("not yet tagged" if t == portal.CANDIDATE_TAG else "")
        note = "release candidate" if t == portal.CANDIDATE_TAG and not tag_exists(t) else ""
        rows.append(f"<tr><td>{esc(version)}</td><td><a href=\"{esc(REPO)}/releases/tag/{esc(t)}\">{esc(t)}</a></td>"
                    f"<td>{esc(when)}</td><td>{link(raw, 'PDF')}</td><td>{esc(note)}</td></tr>")
    parts.append('<div class="scroll"><table><caption class="byline">Earlier PDFs remain unchanged at their tags.'
                 "</caption><thead><tr><th scope=\"col\">Version</th><th scope=\"col\">Release tag</th>"
                 "<th scope=\"col\">Date</th><th scope=\"col\">File</th><th scope=\"col\">Note</th></tr></thead>"
                 "<tbody>" + "".join(rows) + "</tbody></table></div>")
    parts.append(f'<p><a href="../../index.html#manuscripts">All manuscripts</a></p>')

    head = highwire(p, url, date, keywords, local_pdf) + [
        '<script type="application/ld+json">\n'
        f'{jsonld(p, url, date, keywords, " ".join(abstract.split()), local_pdf, record)}\n</script>']
    short = " ".join(abstract.split())
    return page(f"{p['title']} · {SITE_TITLE}", "\n".join(parts), depth=2,
                description=short[:300], head_extra=head, canonical=url)


def repo_link(path, label):
    return link(f"{REPO}/blob/{DEFAULT_BRANCH}/{path}", label)


def result_link(rid, label=None):
    return repo_link(f"docs/results.md#{portal.anchor(rid)}", label or rid)


EVIDENCE = {
    "lean": "Kernel-verified",
    "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof",
    "computation": "Finite certificate",
    "pending": "Formalization in progress",
    "withdrawn": "Withdrawn",
}

FLAGSHIPS = (
    (("GF-116", "GF-117"), "A fixed binary digit deficit in a squarefree Lambert series", """
<p>Let <i>E</i><sup>∗</sup>(4) be the sum of 1/(4<sup><i>m</i></sup> − 1) over positive squarefree integers <i>m</i>.
There is a δ &gt; 0 such that every sufficiently long binary prefix has one-frequency at most ½ − δ.
For fixed integers <i>k</i> ≥ 1 and <i>r</i> ≥ 2, a positive proportion of the integers in every sufficiently late
interval (<i>X</i>/2, <i>X</i>] lie in disjoint groups of <i>r</i> with equal arrival <i>kn</i> − ω(<i>n</i>), where ω counts distinct primes.
The triple-collision case gives a ternary digit mean strictly below one for the sum of 3<sup>ω(<i>n</i>) − <i>n</i></sup> over positive <i>n</i>.</p>
<p>The argument bounds the total contribution of omitted primes and uses the resulting collisions in the infinite carry law.
It uses classical prime Mertens estimates. The earlier exact dyadic collision asymptotic retains a separate preprint input.</p>"""),
    (("GF-126", "GF-101", "GF-102"), "Joint discrepancy in a computable cap-two field", """
<p>There is a computably presented real closed field of countably infinite transcendence degree generated by a uniformly computable,
algebraically independent sequence of continued fractions with digits in {1, 2}. Every transcendental element is absolutely normal.
For any fixed <i>d</i>-tuple in the field linearly independent over ℚ modulo the real algebraic numbers, each integer radix <i>b</i> ≥ 2,
and each ε &gt; 0, the first <i>N</i> fractional-part vectors of successive powers of <i>b</i> times the tuple have rectangle discrepancy</p>
<math display="block"><mi>o</mi><mo>(</mo><msup><mi>N</mi><mrow><mo>−</mo><mn>1</mn><mo>/</mo><mn>2</mn></mrow></msup>
<msup><mrow><mi>log</mi><mo>(</mo><mn>2</mn><mi>N</mi><mo>)</mo></mrow><mrow><mi>d</mi><mo>+</mo><mn>3</mn><mo>/</mo><mn>2</mn><mo>+</mo><mi>ε</mi></mrow></msup><mo>)</mo></math>
<p>Discrepancy is the supremum, over axis-aligned boxes, of the absolute difference between the fraction of visits and box volume.
The proof uses effective selection and published Fourier estimates. The rate is pointwise in the selected field, tuple and radix.</p>"""),
    (("GF-127", "GF-128", "GF-118"), "Positive lower word frequencies and strict discrepancy", """
<p>Write <i>E</i>(<i>b</i>) for the sum of 1/(<i>b</i><sup><i>n</i></sup> − 1) over positive integers <i>n</i>.
Define signed <i>E</i><sub>+</sub>(<i>b</i>) by replacing −1 with +1 in the denominator.
Every fixed binary word has positive lower frequency in both ordinary <i>E</i>(2) and signed <i>E</i><sub>+</sub>(8).
Their upper discrepancy is strictly below one in each fixed power-of-two radix. For ordinary <i>E</i>(4), upper binary discrepancy is at most 0.9945.</p>
<p>Mira Cult established the ordinary <i>E</i>(2) word theorem in an unrefereed public argument. The project reconstructs it using published sieve inputs and extends the method to the signed value.
Binary simple normality remains open for all three values, and full normality remains open for ordinary <i>E</i>(2) and <i>E</i>(4).
Signed <i>E</i><sub>+</sub>(8) is nonnormal in each power-of-two radix and is simply nonnormal in base 256 by a kernel-verified theorem.</p>"""),
    (("GF-87", "GF-110", "GF-122"), "Carry laws transfer digit information", """
<p>Two individually insufficient innovation-frequency hypotheses can together determine exact digit frequencies under a calibrated convergence law.
In every integer radix, the actual rational factorial-block source of <i>e</i> and its canonical digits have equal lower and strong finite-state dimensions.
A common-mark transfer theorem gives a square-root bound on the change in collision norm from exceptional mass, with sharp exponent.
A positive information rate for the actual factorial source remains open.</p>"""),
)


def flagship_sections(results):
    by_id = {r["id"]: r for r in results}
    declarations, _ = portal.load_manifest()
    sections = []
    for ids, title, summary in FLAGSHIPS:
        sources = []
        linked_proofs = set()
        for rid in ids:
            result = by_id[rid]
            sources.append(result_link(rid, f'{rid} · {EVIDENCE[result["status"]]}'))
            proof = result["proof"][0]
            if proof not in linked_proofs:
                sources.append(repo_link(proof, f"{rid} proof"))
                linked_proofs.add(proof)
        lead = by_id[ids[0]]
        for declaration in lead.get("lean", [])[:1]:
            entry = declarations[declaration]
            sources.append(repo_link(f'{entry["file"]}#L{entry["line"]}', "Supporting Lean declaration"))
        for script in lead.get("computation", [])[:1]:
            sources.append(repo_link(script, "Exact reproduction"))
        sections.append(f'<section class="flagship"><h3>{title}</h3>{summary}'
                        f'<p class="proof-links">{" · ".join(sources)}</p></section>')
    return "\n".join(sections)


def framework_section():
    return f"""
<h2 id="framework">From arithmetic to intrinsic digits</h2>
<dl class="terms">
<dt>Arithmetic representations</dt><dd>Start with a series, product, continued fraction or rational approximation. Track its coefficients, denominators and prime divisors.</dd>
<dt>Convergence dynamics</dt><dd>Follow the frontier where approximations resolve digits. Scaled errors and integer-prefix corrections record exact carries. Finite innovation symbols and anchors make backward decoding possible on stated schedules.</dd>
<dt>Information and distributional transfer</dt><dd>Transfer word certificates, Shannon information, finite-state dimension or collision bounds from arithmetic states to canonical digits.</dd>
<dt>Constraint synthesis</dt><dd>Combine exact rational certificates and marked laws across expansions. Countermodels identify hypotheses that leave the digit distribution undetermined.</dd>
<dt>Intrinsic classification</dt><dd>Establish normality, nonnormality, quantitative frequencies and discrepancy, or a rigorous barrier to one of those conclusions.</dd>
</dl>
<p>The Lambert argument uses arithmetic collisions and the carry law. The cap-two field uses effective selection and Fourier decay. Both reach intrinsic digit distributions through different arithmetic mechanisms.</p>
<figure class="research-figure">
<math display="block">
<msup><mn>2</mn><mrow><mo>−</mo><mi>j</mi></mrow></msup><mo>+</mo>
<msup><mn>2</mn><mrow><mo>−</mo><mi>j</mi></mrow></msup><mo>=</mo>
<msup><mn>2</mn><mrow><mn>1</mn><mo>−</mo><mi>j</mi></mrow></msup>
</math>
<figcaption>Two sources arriving at the same binary place require one carry. The all-prefix result accounts for further carries and the infinite tail. {result_link("GF-116", "Collision and carry proof")}</figcaption>
</figure>
<p>{repo_link("docs/framework.md", "Proof framework")} ·
{repo_link("docs/atlas/convergence-frontiers.toml", "Convergence frontiers and observables")} ·
{repo_link("docs/atlas/expansions.toml", "Expansion atlas")} ·
{repo_link("docs/atlas/barriers.toml", "Barrier atlas")}</p>
<h2 id="distribution">What the conclusions distinguish</h2>
<ul class="plain">
<li><strong>Disjunctive and nonnormal.</strong> Every word occurs in signed <i>E</i><sub>+</sub>(8), which has a rigorous distributional bias. {result_link("GF-57")} · {result_link("GF-44")}</li>
<li><strong>Simply normal and nonnormal.</strong> The periodic binary word 0101… gives each digit frequency ½ and omits 00.</li>
<li><strong>Strict discrepancy below one and zero information rate.</strong> The same periodic example alternates between phases ⅓ and ⅔. Its limiting interval discrepancy is ⅔ and its finite-state dimension is zero. {result_link("CC-04")}</li>
<li><strong>Positive lower finite-state dimension and nonnormality.</strong> A binary sequence generic for independent bits with one-probability ⅓ has positive Shannon entropy rate and biased one-frequency. {result_link("GF-103", "Information-rate framework")}</li>
<li><strong>Positive lower frequency for every fixed word.</strong> The word-dependent bounds for signed <i>E</i><sub>+</sub>(8) coexist with nonnormality and leave binary simple normality open. {result_link("GF-128")}</li>
</ul>
"""


def classical_section(figure):
    c_data, f_data = portal.load_benchmarks()
    constants, families = c_data["constant"], f_data["family"]
    rows = "".join(f"<li>{len(ctrl) + len(unres)} with {esc(label.partition('(')[2].removesuffix(')'))}</li>"
                   for label, ctrl, unres, _, _ in portal.bench_cohort_counts(constants))
    return f"""
<h2 id="classical">Classical constants and benchmark progress</h2>
<p>The permanent roster tracks {len(constants)} classical constants and {len(families)} arithmetic families.
The classical counts overlap.</p>
<ul class="paths">{rows}</ul>
<p>Ordinary <i>E</i>(2) gained positive lower word frequencies and strict discrepancy in the classical roster. {result_link("GF-127")}</p>
<dl class="terms">
<dt>ln 2</dt><dd>Exact Taylor reset laws constrain growing neutral windows. A rational comparison law gives an exact collision statistic. The fixed-width intrinsic gap remains open. {result_link("GF-120")}</dd>
<dt>π</dt><dd>Three certified decimal-7 crossings exhibit a finite BBP–Machin disagreement mechanism. The asymptotic crossing frequency remains open. {result_link("GF-130")}</dd>
<dt><i>e</i></dt><dd>The factorial stages give logarithmic lower counts in the actual rational source, and carry transfer preserves finite-state dimensions. A common-lift countermodel identifies a limitation of reduced denominator data. {result_link("GF-110")} · {result_link("GF-121")}</dd>
<dt>Quadratic irrationals</dt><dd>Pell orbit identities and consecutive-ground-return congruences restrict the rational dynamics. The positive-density distribution input for radix digit laws remains open. {result_link("GF-129")}</dd>
</dl>
<p>Normality, simple normality and positive lower digit frequencies for π, <i>e</i> and ln 2 remain open in the scopes investigated here.</p>
<p>{repo_link("docs/benchmarks/progress.md", "Benchmark progress by objective and radix")} ·
{repo_link("docs/open-problems.md", "Open problems and limitations")}</p>
<figure class="research-figure">
<picture><source media="(prefers-color-scheme: dark)" srcset="{esc(figure['dark'])}">
<img src="{esc(figure['light'])}" alt="{esc(figure['alt'])}" loading="lazy"></picture>
<figcaption>Exact reduced denominators on selected binary logarithm frontiers. The plot compares finite values of the natural log of each denominator divided by the digit position with reference rates from the proofs.
{repo_link(f"docs/figures.md#{CONVERGENCE_FIGURE}", "Figure data and generator")}</figcaption>
</figure>
"""


def index_page(papers, base, results=None, figure=None):
    if results is None:
        results, _ = portal.load_registry()
    if figure is None:
        figure = next(f for f in portal.load_figures() if f["slug"] == CONVERGENCE_FIGURE)
    current = sorted((p for p in papers if p["current"]), key=portal.paper_key)
    rows = []
    for p in current:
        ax = alphaxiv_record(p.get("metadata"))
        rows.append(f'<tr><th scope="row">{esc(p["number"])}</th>'
                    f'<td><a href="papers/{esc(slug(p))}/index.html">{esc(p["title"])}</a></td>'
                    f'<td>{esc(p["version"])}</td><td>{esc(portal.paper_label(p))}</td>'
                    f'<td>{link(ax, "alphaXiv") if ax else ""}</td></tr>')
    parts = [f'<h1 class="research-title">{esc(SITE_TITLE)}</h1>',
             '<p class="subtitle">Normality, convergence dynamics and information</p>',
             f'<p class="byline">{esc(AUTHOR_NAME)} · {esc(AFFILIATION)}</p>',
             f"<p>{esc(DESCRIPTION)}</p>",
             '<h2 id="headline-results">Principal theorems</h2>', flagship_sections(results),
             framework_section(), classical_section(figure),
             '<h2 id="manuscripts">Manuscripts</h2>',
             f'<p>{link(f"{REPO}/releases/tag/{portal.CANDIDATE_TAG}", "Archived manuscript release")} · '
             f'{repo_link("papers/CANDIDATES.md", "Unreleased manuscript candidates")} · '
             f'{repo_link("papers/RELEASES.md", "All manuscript versions")}</p>',
             '<div class="scroll" role="region" aria-label="Manuscript table" tabindex="0">'
             '<table><thead><tr><th scope="col">No.</th><th scope="col">Manuscript</th>'
             '<th scope="col">Version</th><th scope="col">Status</th>'
             '<th scope="col">Preprint server</th></tr></thead><tbody>' + "".join(rows) +
             "</tbody></table></div>",
             "<p>An alphaXiv link marks a manuscript that the owner posted there; alphaXiv screens submissions, "
             "and screening is not peer review. Each manuscript page also serves a copy of the PDF whose SHA-256 "
             "digest is recorded in the repository.</p>",
             '<h2 id="process">How the work was done</h2>',
             f"<p>{esc(AI_STATEMENT)}</p>",
             f'<p>{repo_link("docs/attribution.md", "Attribution")} · '
             f'{repo_link("docs/guide-formal-review.md", "Guide for Lean reviewers")} · '
             f'{repo_link("notes/consolidation-phase33/README.md", "Verification and reproduction")} · '
             f'{repo_link("docs/history.md", "Research history")}</p>',
             "<h2>Corrections and collaboration</h2>",
             f'<p>Corrections, prior-art references and questions about a specific result are welcome as '
             f'<a href="{REPO}/issues">GitHub issues</a>; quoting the result identifier helps. The issue tracker is '
             "the only contact route.</p>"]
    revision = git("rev-parse", "HEAD")
    head = [meta_tag("research-commit", revision)] if revision else []
    return page(SITE_TITLE, "\n".join(parts), depth=0, description=DESCRIPTION, canonical=base, head_extra=head)


OBJECTIVES = (
    ("Establish normality", ("ST-01", "ST-05", "LS-01", "GF-101", "GF-126")),
    ("Establish nonnormality", ("GF-44", "GF-66", "GF-116", "GF-117")),
    ("Quantify digit distribution", ("GF-87", "GF-110", "GF-118", "GF-122", "GF-127", "GF-128")),
    ("Establish rigorous limitations", ("AC-11", "GF-80", "GF-92", "GF-123", "GF-130")),
)


def results_page(results, base):
    by_id = {r["id"]: r for r in results}

    def entries(group):
        return '<ul class="plain">' + "".join(
            f'<li>{result_link(r["id"], "{} · {}".format(r["id"], r["title"]))} '
            f'<span class="evidence">({esc(EVIDENCE[r["status"]])})</span></li>'
            for r in group) + "</ul>"

    objectives = "\n".join(f"<h3>{esc(label)}</h3>{entries(by_id[rid] for rid in ids)}"
                           for label, ids in OBJECTIVES)
    family_links = "".join(f'<li><a href="#{key.lower()}">{esc(label)}</a></li>'
                           for key, (label, _) in portal.FAMILIES.items())
    families = "\n".join(f'<h3 id="{key.lower()}">{esc(label)}</h3>'
                         f'{entries(r for r in results if r["id"].startswith(key + "-"))}'
                         for key, (label, _) in portal.FAMILIES.items())
    _, declarations = portal.load_manifest()
    module_count = sum(1 for _ in (portal.ROOT / "NormalityChecker").rglob("*.lean"))
    body = f"""
<h1>Browse the research results</h1>
<p>{len(results):,} registered results, {len(declarations):,} named Lean declarations and {module_count:,} Lean source modules.
Each registry entry links its proof and, where available, formal statements and exact reproduction scripts.</p>
<p>{repo_link("docs/results.md", "Complete result registry")} · {repo_link("docs/theorems.md", "Lean declaration directory")} ·
{repo_link("docs/survey.md", "Detailed mathematical survey")} · {repo_link("docs/research-objectives.md", "Standing objectives")}</p>
<h2 id="evidence">Evidence labels</h2>
<dl class="terms">
<dt>Kernel-verified</dt><dd>Lean checks the stated conclusion.</dd>
<dt>Lean-supported paper proof</dt><dd>A written deduction uses a designated formal statement. Its arithmetic inputs retain their own evidence scope.</dd>
<dt>Paper proof</dt><dd>A complete written argument, with any external assumptions identified.</dd>
<dt>Published external input / Unrefereed external input</dt><dd>A named theorem from a published source or a separately identified preprint.</dd>
<dt>Conditional</dt><dd>The conclusion requires the stated hypothesis.</dd>
<dt>Finite certificate / Finite measurement</dt><dd>An exact check on a stated finite range or an observed statistic with a recorded precision and sample.</dd>
<dt>Open</dt><dd>The stated conclusion is unresolved.</dd>
</dl>
<h2 id="objectives">By research objective</h2>
{objectives}
<h2 id="families">By mathematical family</h2>
<ul class="paths">{family_links}</ul>
{families}
"""
    return page(f"Browse results · {SITE_TITLE}", body, depth=1,
                description="Browse the mathematical results by research objective, family and evidence.",
                canonical=f"{base}results/")


NOT_FOUND = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · {SITE_TITLE}</title><meta name="robots" content="noindex"><link rel="stylesheet" href="style.css"></head>
<body><main class="wrap"><h1>Page not found</h1><p><a href="index.html">Back to the research overview</a></p></main></body></html>
"""


def sitemap_xml(papers, base) -> str:
    """Sitemap 0.9: the overview, result browser, manuscript pages and PDFs."""
    urls = [base, f"{base}results/"]
    for p in sorted((q for q in papers if q["current"]), key=portal.paper_key):
        urls.append(f"{base}papers/{slug(p)}/")
        if pdf_path(p).is_file():
            urls.append(f"{base}papers/{slug(p)}/paper.pdf")
    body = "".join(f"  <url><loc>{esc(u)}</loc></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")


def robots_txt(base) -> str:
    """Only authoritative at a host root; on a project site such as this one it is advisory (see docs/site.md)."""
    return f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n"


def build_site(papers, out: pathlib.Path, base: str = BASE_URL, strict: bool = False, results=None):
    if results is None:
        results, _ = portal.load_registry()
    base = base if base.endswith("/") else base + "/"
    by_dir = {p["dir"]: p for p in papers}
    out.mkdir(parents=True, exist_ok=True)
    written = []

    def write(rel, text):
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        written.append(rel)

    def copy(rel, src):
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, path)
        written.append(rel)

    sums = recorded_sha256()
    write("style.css", STYLE)
    write(".nojekyll", "")
    write("404.html", NOT_FOUND)
    figure = next(f for f in portal.load_figures() if f["slug"] == CONVERGENCE_FIGURE)
    for mode in ("light", "dark"):
        copy(figure[mode], portal.ROOT / figure[mode])
    write("index.html", index_page(papers, base, results, figure))
    write("results/index.html", results_page(results, base))
    for p in (q for q in papers if q["current"]):
        write(f"papers/{slug(p)}/index.html", manuscript_page(p, by_dir, base, strict))
        if pdf_path(p).is_file():
            key = f"{p['dir']}/paper.pdf"
            if strict and sums.get(key) != sha256_file(pdf_path(p)):
                raise SystemExit(f"error: {key} does not match its digest in papers/SHA256SUMS")
            copy(f"papers/{slug(p)}/paper.pdf", pdf_path(p))
    write("sitemap.xml", sitemap_xml(papers, base))
    write("robots.txt", robots_txt(base))
    return written


# ---------------------------------------------------------------------------

def cmd_build(args):
    results, papers = portal.load_registry()
    out = pathlib.Path(args.out)
    written = build_site(papers, out, args.base_url, args.strict, results)
    pending = [portal.dir_name(p["dir"]) for p in papers if p["current"] and p["metadata"] is None
               and p["layout"] == "wave2"]
    print(f"Wrote {len(written)} files to {out}")
    if pending:
        print(f"warning: no metadata.toml yet for: {', '.join(pending)}")
    return 0


def cmd_bib(args):
    _, papers = portal.load_registry()
    text = build_bibliography(papers)
    path = ROOT / BIB_FILE
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            print(f"{BIB_FILE} is stale. Run python3 scripts/site.py bib")
            return 1
        print(f"{BIB_FILE} is current")
        return 0
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {BIB_FILE}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--out", default=str(ROOT / "site"))
    b.add_argument("--strict", action="store_true", help="fail when a manuscript has no metadata.toml or PDF")
    b.add_argument("--base-url", default=BASE_URL)
    c = sub.add_parser("bib")
    c.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    return {"build": cmd_build, "bib": cmd_bib}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
