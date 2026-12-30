#!/usr/bin/env python3
"""Build the static research landing site and the manuscript bibliography.

    python3 scripts/site.py build [--out site] [--strict] [--base-url URL]
    python3 scripts/site.py bib [--check]      # write (or verify) papers/BIBLIOGRAPHY.bib
    python3 scripts/site.py tools-doc [--check]  # write (or verify) docs/tools.md from docs/data/tools.toml
    python3 scripts/site.py glossary-doc [--check]  # write (or verify) docs/glossary.md from docs/data/glossary.toml

``build`` writes plain HTML and one stylesheet into ``site/`` (git-ignored build output): a research overview,
a result browser, a glossary and one page per current manuscript. The pages load no external fonts, scripts or
trackers. Local scripts enhance the spectrum, search, tools and static filters. The external open-problems registry
(``docs/benchmarks/open-problems.toml``) is validated on every build. ``docs/data/glossary.toml`` is validated on every build. Manuscript pages carry Highwire Press ``citation_*`` meta tags and schema.org
``ScholarlyArticle`` JSON-LD. The manuscript data come from
``docs/registry/papers.toml`` and from each manuscript's ``metadata.toml`` (see scripts/portal.py). With
``--strict`` a missing ``metadata.toml`` or ``paper.pdf`` is an error; without it the page is built from the
registry summary and marked as pending.

Each release manuscript page is deployed next to a byte-identical copy of its ``paper.pdf`` (checked against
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

import occurrence_benchmarks
import open_problems
import portal
from site_theme import (AI_STATEMENT, BASE_URL, DEFAULT_BRANCH, DESCRIPTION, EVIDENCE, RAW, REVIEW_STATEMENT,
                        SITE_TITLE, STYLE, esc, gl, inline, link, page, repo_link, result_link)
import site_families
import site_proofs
import site_frame
import site_glossary
import site_occurrence
import site_open_problems
import site_pages
import site_theme
import site_postings

ROOT = portal.ROOT
REPO = portal.REPO
MANUSCRIPT_COLLECTION_TITLE = "Normality and Discrepancy of Arithmetic Expansions"
CONVERGENCE_FIGURE = "classical-denominator-growth"
AUTHOR_GIVEN, AUTHOR_FAMILY, AFFILIATION = "Christopher", "Anderson", "Independent Researcher"
AUTHOR_NAME = f"{AUTHOR_GIVEN} {AUTHOR_FAMILY}"
AUTHOR_BIB = f"{AUTHOR_FAMILY}, {AUTHOR_GIVEN}"
AUTHOR_PROFILE = "https://www.alphaxiv.org/@christopher-anderson"  # owner-supplied alphaXiv profile
BIB_FILE = "papers/BIBLIOGRAPHY.bib"
CANDIDATE_YEAR = "2026"


# ---------------------------------------------------------------------------
# small helpers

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

def byline(p) -> str:
    if named_author(p):
        return (f'<p class="byline"><a href="{esc(AUTHOR_PROFILE)}">{esc(AUTHOR_NAME)}</a>'
                f' · {esc(AFFILIATION)}</p>')
    return (f'<p class="byline">{esc(AUTHOR_NAME)} · {esc(AFFILIATION)} (repository owner). '
            "The archived PDF of this version carries no author line.</p>")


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
    blob = f"{REPO}/blob/{p['release']}/{d}"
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
        download = "paper.pdf" if pdf_path(p).is_file() else pdf
        parts.append(f'<p><a href="{esc(record)}">Public preprint on alphaXiv</a> · {link(download,"PDF")} '
                     "(alphaXiv screens submissions; screening is not peer review).</p>")
    parts.append(f'<p class="notice">{esc(REVIEW_STATEMENT)}</p>')
    if record:
        _, ledger, platform = site_postings.records()
        for item in ledger:
            if item["alphaxiv"] == record and item["id"] in platform:
                info = platform[item["id"]]
                posted = next(v for v in item["versions"] if "papers/" + v["dir"] == d)
                pver = posted.get("platform_version", info["version"])
                latest = f' (latest on alphaXiv: {info["version"]})' if info["version"] != pver else ""
                parts.append(f'<p class="small">Posted {posted["published"]} · platform {esc(pver)}{esc(latest)} · '
                             f'{esc(info["license"])} on alphaXiv · project {esc(posted["version"])} · '
                             f'{link(REPO + "/tree/" + tag, "release source")}</p>')
    parts.append("<h2>Abstract</h2>")
    parts += [f"<p>{inline(x)}</p>" for x in paragraphs(abstract)]
    limits = {
        "I": "Check the parameter restrictions in this edition before using later polynomial extensions.",
        "II": "The support is finite. Passing to all primes would require a new argument.",
        "III": "The phase and sparsity hypotheses restrict the expansions to which this applies.",
        "IV": "The existence of a suitable rational block model is a hypothesis.",
        "V": "Denominator estimates alone do not give digit frequencies.",
        "VI": "Occurrence of every word need not imply uniform frequency. The K sequel is separate.",
        "VII": "These are constructed examples. The later draft does not replace this edition.",
        "VIII": "Check the prime and independence assumptions before applying a product theorem.",
        "IX": "Edition 1.0 shows what finite certificates cannot detect and leaves the binary normality question open at its date. Stefan Ringer’s later preprint (Hexagon 2612.01141v1, 10 December 2026) answers it. See <a href='../../results/cc-49/index.html'>the model</a>, <a href='../../results/cc-51/index.html'>the word law</a> and <a href='../../results/cc-52/index.html'>the bias</a>.",
        "X": "Realization gives a pair for each triple. An arbitrary sum need not have a discrepancy limit.",
    }
    if p["number"] in limits:
        parts.append(f'<h2>Scope</h2><p>{limits[p["number"]]}</p>')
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
        link(f"../../results/{x.lower()}/index.html", x) for x in ids) + ".</li>")
    ver.append(f'<li>Lean sources and axiom audit at the pinned commit: '
               f'{link(f"{REPO}/tree/{portal.WAVE2_LEAN_COMMIT}", portal.WAVE2_LEAN_COMMIT[:7])} · '
               f'{link(f"{REPO}/blob/{DEFAULT_BRANCH}/docs/verification.md", "how to reproduce the build")}.</li>')
    labels = ", ".join(gl(slug_, label, 2) for slug_, label in (
        ("kernel-verified", "Kernel-verified"), ("lean-supported-paper-proof", "Lean-supported paper proof"),
        ("paper-proof", "Paper proof"), ("finite-certificate", "Finite certificate"),
        ("conditional", "Conditional"), ("external-input", "External input")))
    ver.append(f"<li>Evidence labels used in the manuscripts (defined in the {gl('kernel-verified', 'glossary', 2)}): "
               f"{labels}.</li>")
    parts.append('<ul class="plain">' + "".join(ver) + "</ul>")
    parts.append("<h2>How to cite</h2>")
    author = AUTHOR_NAME + ". " if named_author(p) else ""
    parts.append(f'<p>{author}<cite>{esc(p["title"])}</cite>. Version {esc(p["version"])} ({esc(date)}). {esc(tag)}.</p>')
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
    parts.append('<div class="scroll" role="region" aria-label="Version history" tabindex="0"><table><caption class="byline">Earlier PDFs remain unchanged at their tags.'
                 "</caption><thead><tr><th scope=\"col\">Version</th><th scope=\"col\">Release tag</th>"
                 "<th scope=\"col\">Date</th><th scope=\"col\">File</th><th scope=\"col\">Note</th></tr></thead>"
                 "<tbody>" + "".join(rows) + "</tbody></table></div>")
    parts.append(f'<p><a href="../index.html">All manuscripts</a></p>')

    head = highwire(p, url, date, keywords, local_pdf) + [
        '<script type="application/ld+json">\n'
        f'{jsonld(p, url, date, keywords, " ".join(abstract.split()), local_pdf, record)}\n</script>']
    short = " ".join(abstract.split())
    toc = [("abstract", "Abstract"), ("download", "Download"), ("proofs", "Verification"),
           ("cite", "Citation"), ("history", "Version history")]
    body = "\n".join(parts)
    for key, heading in zip((key for key, _ in toc), ("Abstract", "Download", "Formal verification and reproducibility",
                                                      "How to cite", "Version history")):
        body = body.replace(f"<h2>{heading}</h2>", f'<h2 id="{key}">{heading}</h2>')
    return page(f"{p['title']} · {SITE_TITLE}", body, depth=2, toc=toc,
                description=short[:300], head_extra=head, canonical=url, current="papers")


def index_page(papers, base, results=None, figure=None):
    """The overview page (research-commit meta tag included)."""
    if results is None:
        results, _ = portal.load_registry()
    if figure is None:
        figure = next(f for f in portal.load_figures() if f["slug"] == CONVERGENCE_FIGURE)
    return site_pages.index_page(papers, base, results, figure, git("rev-parse", "HEAD"))


def additional_preprints(known):
    """Verified public records without a release-manifest mapping."""
    records = tomllib.loads((portal.ROOT / "docs/data/public-preprints.toml").read_text(encoding="utf-8"))
    seen = set(known)
    out = []
    for r in records["record"]:
        url = r["url"]
        if url in seen or not re.fullmatch(r"https://www[.]alphaxiv[.]org/abs/[0-9]{4}[.][a-z0-9-]+", url):
            raise ValueError("Invalid or duplicate public preprint URL")
        if not re.fullmatch(r"[0-9a-f]{64}", r["sha256"]) or not re.fullmatch(r"v[1-9][0-9]*", r["version"]):
            raise ValueError("Invalid preprint version or PDF digest")
        seen.add(url)
        pdf = url + r["version"] + ".pdf"
        date = datetime.date.fromisoformat(r["date"])
        out.append(f'<li><div class="name">{link(url, r["title"])}</div>'
                   f'<div class="what">{link(pdf, "Public PDF")} · {esc(r["version"])} · {date} · AI Track</div></li>')
    return "".join(out)


def papers_page(papers, base):
    """The manuscript index: current manuscripts, release records, candidates and how the work was done."""
    current = sorted((p for p in papers if p["current"]), key=portal.paper_key)
    s, ledger, platform = site_postings.records()
    rows, public, listed_ids = [], [], set()
    for p in current:
        ax = alphaxiv_record(p.get("metadata"))
        if ax:
            mid = str((p.get("metadata") or {}).get("id") or "")
            listed_ids.add(mid)
            extra = ""
            if mid in platform and any(r["id"] == mid and len(r["versions"]) > 1 for r in ledger):
                latest_v = next(r["versions"][-1] for r in ledger if r["id"] == mid)
                extra = f' (updated to {esc(latest_v["version"])} on alphaXiv)'
            public.append(f'<li><div class="name">{esc(p["number"])} · {link(slug(p)+"/index.html",p["title"])}</div>'
                          f'<div class="what">{link(ax,"alphaXiv")} · {link(slug(p)+"/paper.pdf","PDF")} · project {esc(p["version"])}{extra}</div></li>')
            continue
        rows.append(f'<tr><th scope="row">{esc(p["number"])}</th>'
                    f'<td class="name" data-label=""><a href="{esc(slug(p))}/index.html">{esc(p["title"])}</a></td>'
                    f'<td data-label="Version">{esc(p["version"])}</td>'
                    f'<td data-label="Status">{esc(portal.paper_label(p))}</td></tr>')
    for rec in ledger:
        rid = rec["id"]
        if rid in listed_ids:
            continue
        if rid == s["id"]:
            public.append(f'<li><div class="name">S · {link("s/index.html",s["title"])}</div>'
                          f'<div class="what">{link(s["alphaxiv"],"alphaXiv")} · {link(s["alphaxiv"]+".pdf","Public PDF")} · AI Track, {s["published"]}. No repository release.</div></li>')
        elif rid == "candidate-p-quadratic-binary-ones-short":
            ver = rec["versions"][-1]
            meta = portal.read_metadata(portal.ROOT / "papers" / ver["dir"]) or {}
            title = meta.get("title", rid)
            lic = platform.get(rid, {}).get("license", "")
            lic_note = f' · {esc(lic)}' if lic else ""
            public.append(f'<li><div class="name">P · {link("p/index.html",title)}</div>'
                          f'<div class="what">{link(rec["alphaxiv"],"alphaXiv")} · {link(rec["alphaxiv"]+".pdf","Public PDF")} · AI Track, {ver["published"]}{lic_note}.</div></li>')
        elif rec.get("title"):
            # Posted preprints without a release page: link the public record and the imported copy.
            ver = rec["versions"][-1]
            lic = platform.get(rid, {}).get("license", "")
            lic_note = f' · {esc(lic)}' if lic else ""
            public.append(f'<li><div class="name">{esc(rec["title"])}</div>'
                          f'<div class="what">{link(rec["alphaxiv"],"alphaXiv")} · {repo_link("papers/"+ver["dir"]+"/paper.pdf","Posted copy")} · '
                          f'version {esc(ver["version"])} · AI Track, {ver["published"]}{lic_note}.</div></li>')
    if s["id"] not in listed_ids and not s.get("incorporated"):
        public.append(f'<li><div class="name">S · {link("s/index.html",s["title"])}</div>'
                      f'<div class="what">{link(s["alphaxiv"],"alphaXiv")} · {link(s["alphaxiv"]+".pdf","Public PDF")} · AI Track, {s["published"]}. No repository release.</div></li>')
    body = f"""
<h1>Papers</h1>
<p class="page-sub">Public preprints, released manuscripts and manuscript candidates.</p>
<h2 id="preprints">Public preprints</h2>
<p>Posting, release and formal verification are separate. No independent human peer review is recorded.</p>
<ul class="rows two">{"".join(public)}</ul>
<h2 id="public-records">Additional public records</h2>
<p>These records are separate from the tagged archive. See the {repo_link("reviews/phase87/Publication.md", "version and PDF checks")}.</p>
<ul class="rows two">{additional_preprints([r["alphaxiv"] for r in ledger] + [s["alphaxiv"]])}</ul>
<h2>Other archived manuscripts</h2>
<p class="lede">The archive contains {len(current)} current manuscripts including the tagged preprints above.</p>
<p>Each archived manuscript has its own page with the abstract, a verification map that ties each theorem to its evidence label and Lean declarations, a claim-to-source ledger for priority, a citation, and a PDF whose SHA-256 digest is recorded in the repository. Earlier versions stay unchanged at their release tags.</p>
<p class="small">Unfamiliar term? The {gl("cross-provider-adversarial-review", "glossary entry on cross-provider review", 1)} explains what the AI-model review covers and what it is not.</p>
<p>{link(f"{REPO}/releases/tag/{portal.CANDIDATE_TAG}", "Archived manuscript release")} · {repo_link("papers/CANDIDATES.md", "Unreleased manuscript candidates")} · {repo_link("papers/RELEASES.md", "All manuscript versions")} · {repo_link("papers/ARCHIVING.md", "Archiving and citation")}</p>
<div class="scroll" role="region" aria-label="Manuscript table" tabindex="0">
<table class="records"><thead><tr><th scope="col">No.</th><th scope="col">Manuscript</th><th scope="col">Version</th><th scope="col">Status</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>


<h2 id="candidates">Drafts and earlier candidates</h2>
<p>Directory names identify internal versions only. Use the public records above for citations.</p>
{site_postings.candidates()}
<h2 id="process">How the work was done</h2>
<p>{esc(AI_STATEMENT)}</p>
<p>{repo_link("docs/attribution.md", "Attribution and what verification covers")} · {repo_link("docs/guide-formal-review.md", "Guide for Lean reviewers")} · <a href="../history/index.html">Research history</a></p>
<p class="small">The author of the current manuscripts is {link(AUTHOR_PROFILE, AUTHOR_NAME)}, {esc(AFFILIATION)}. The archived v1.1 PDFs carry no author line.</p>
"""
    return page(f"Papers · {SITE_TITLE}", body, depth=1,
                description="The ten current manuscripts, release records and unreleased candidates, with "
                            "verification maps and citations.",
                canonical=f"{base}papers/", current="papers")


NOT_FOUND = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><base href="__ROOT__"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · {SITE_TITLE}</title><meta name="robots" content="noindex"><link rel="stylesheet" href="style.css"></head>
<body><main class="wrap"><div class="layout"><div class="content"><h1>Page not found</h1>
<p><a href="index.html">Back to the overview</a> · <a href="search/index.html">Search</a> · <a href="learn/index.html">Learn</a> · <a href="results/index.html">Results</a> · <a href="tools/index.html">Tools</a> · <a href="progress/index.html">Progress</a> · <a href="glossary/index.html">Glossary</a></p>
</div></div></main></body></html>
"""

SECTION_PAGES = ("start/", "results/", "constants/", "progress/", "tools/", "framework/", "glossary/", "papers/",
                 "verification/", "open/", "open-problems/", "about/",
                 "groups/", "families/", "proofs/", "barriers/", "history/", "retrospective/")


def sitemap_xml(papers, base, extra=()) -> str:
    """Sitemap 0.9: the overview, the section pages, manuscript pages and PDFs."""
    urls = [base] + [f"{base}{section}" for section in SECTION_PAGES]
    for p in sorted((q for q in papers if q["current"]), key=portal.paper_key):
        urls.append(f"{base}papers/{slug(p)}/")
        if pdf_path(p).is_file():
            urls.append(f"{base}papers/{slug(p)}/paper.pdf")
    urls.extend(sorted({base + path for path in extra} - set(urls)))
    body = "".join(f"  <url><loc>{esc(u)}</loc></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")


def robots_txt(base) -> str:
    """Only authoritative at a host root; on a project site such as this one it is advisory (see docs/site.md)."""
    return f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n"


GLOSSARY_HREF_RE = re.compile(r'href="((?:\.\./)*)glossary/index\.html#term-([a-z0-9-]+)"')


def check_glossary_output(out: pathlib.Path, written, base, glossary) -> list:
    """Integrity of the built glossary: sitemap entry, one anchor per term, and every first-use link from the other
    pages (``glossary/index.html#term-<slug>``) resolving to an existing entry."""
    problems = []
    slugs = {t["slug"] for t in glossary["term"]}
    page_html = (out / "glossary/index.html").read_text(encoding="utf-8")
    ids = re.findall(r'\bid="(term-[a-z0-9-]+)"', page_html)
    if len(ids) != len(set(ids)):
        problems.append("glossary page: duplicate term anchors")
    if set(ids) != {f"term-{s}" for s in slugs}:
        problems.append("glossary page: term anchors differ from the glossary source")
    if f"<loc>{base}glossary/</loc>" not in (out / "sitemap.xml").read_text(encoding="utf-8"):
        problems.append("sitemap.xml has no glossary entry")
    if 'src="../glossary.js"' not in page_html or "glossary.js" not in written:
        problems.append("glossary page does not load glossary.js")
    for rel in written:
        if not rel.endswith(".html"):
            continue
        for m in GLOSSARY_HREF_RE.finditer((out / rel).read_text(encoding="utf-8")):
            depth = rel.count("/")
            if m.group(1).count("../") != depth:
                problems.append(f"{rel}: glossary link has the wrong relative prefix ({m.group(0)})")
            if m.group(2) not in slugs:
                problems.append(f"{rel}: link to unknown glossary term {m.group(2)}")
    return problems


SCANNED_SUFFIXES = (".html", ".js", ".css", ".xml", ".txt", ".json", ".webmanifest", ".svg")
STRICT_PAGES = ("open-problems/index.html", "open-problems.js")


def public_site_leaks(out: pathlib.Path, written) -> list:
    """Private markers in every generated text surface of the site, found by the scanner of the open-problems registry.

    The problem registry page and script never name the build host. The glossary page may name it only in the entry of the
    Hail verification gate, and every other surface may use only the public name of that term. The scanner recognizes a
    fixed set of patterns: it is a safety net and not a guarantee about arbitrary private hostnames, ports or paths."""
    leaks = []
    for rel in written:
        if not rel.endswith(SCANNED_SUFFIXES):
            continue
        text = (out / rel).read_text(encoding="utf-8")
        if rel in STRICT_PAGES:
            found = open_problems.private_leaks(text)
        elif rel == "glossary/index.html":
            found = site_glossary.rendered_page_leaks(text)
        else:
            found = site_glossary.public_leaks(text)
        leaks += [f"{rel}: {m}" for m in found]
    return leaks


def load_occurrence(results):
    """The validated occurrence benchmark registry. An invalid or missing registry stops the build."""
    try:
        data = occurrence_benchmarks.load(portal.ROOT)
    except (OSError, UnicodeDecodeError, ValueError) as exc:  # missing file or malformed TOML
        raise SystemExit(f"error: {occurrence_benchmarks.FILE}: cannot be read ({exc})")
    problems = occurrence_benchmarks.validate(data, occurrence_benchmarks.load_context(
        portal.ROOT, {r["id"]: r["status"] for r in results}))
    if problems:
        raise SystemExit("error: invalid occurrence benchmark registry:\n  " + "\n  ".join(problems))
    return data


def build_site(papers, out: pathlib.Path, base: str = BASE_URL, strict: bool = False, results=None):
    if results is None:
        results, _ = portal.load_registry()
    base = base if base.endswith("/") else base + "/"
    # Keep loopback addresses out of all source data and the public build. Only
    # substitute the exact preview origin into generated metadata after validation.
    preview = base if re.fullmatch(r"http://127\.0\.0\.1:[0-9]{1,5}/MathematicsResearch/", base) else None
    if preview:
        base = "https://preview.invalid/MathematicsResearch/"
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
    write("404.html", NOT_FOUND.replace("__ROOT__", esc(base)))
    figure = next(f for f in portal.load_figures() if f["slug"] == CONVERGENCE_FIGURE)
    for mode in ("light", "dark"):
        copy(figure[mode], portal.ROOT / figure[mode])
    write("index.html", index_page(papers, base, results, figure))
    write("results/index.html", site_pages.results_page(results, base))
    write("start/index.html", site_frame.start_page(results, base))
    write("about/index.html", site_frame.about_page(results, base))
    for name in ("index.html", "retrospective-100.md", "retrospective-100.pdf"):
        route = f"retrospective/{name}"
        copy(route, portal.ROOT / "docs" / route)
    write("constants/index.html", site_frame.constants_page(results, base))
    for rel, text in site_families.all_pages(results, base).items():
        write(rel, text)
    for rel, text in site_proofs.proof_pages(results, base).items():
        write(rel, text)
    occurrence = load_occurrence(results)
    write("progress/index.html", site_pages.progress_page(results, base, occurrence))
    write("tools/index.html", site_pages.tools_page(results, base))
    for name in ("copy.js", "spectrum.js"):
        copy("assets/" + name, portal.ROOT / "scripts" / name)
    write("framework/index.html", site_pages.framework_page(results, base, figure))
    glossary = site_glossary.load_glossary()
    problems = site_glossary.validate_glossary(glossary, results)
    if problems:
        raise SystemExit("error: invalid glossary:\n  " + "\n  ".join(problems))
    write("glossary/index.html", site_glossary.glossary_page(glossary, base))
    write("glossary.js", site_glossary.GLOSSARY_JS)
    write("verification/index.html", site_pages.verification_page(results, base))
    write("open/index.html", site_pages.open_page(results, base))
    op_errors: list[str] = []
    op_data = None
    try:
        op_data = open_problems.load(portal.ROOT)
    except (OSError, UnicodeDecodeError, ValueError) as exc:  # missing file or malformed TOML (TOMLDecodeError is a ValueError)
        op_errors.append(f"{open_problems.FILE}: cannot be read ({exc})")
    problems = op_errors or open_problems.validate(op_data, open_problems.load_context(
        portal.ROOT, {r["id"]: r["status"] for r in results}))
    if problems:
        raise SystemExit("error: invalid open-problems registry:\n  " + "\n  ".join(problems))
    op_html = site_open_problems.open_problems_page(base, op_data, papers, occurrence)
    leaks = open_problems.private_leaks(op_html) + open_problems.private_leaks(site_open_problems.OPEN_PROBLEMS_JS)
    leaks += open_problems.private_leaks(site_occurrence.section_html(occurrence))
    if leaks:
        raise SystemExit(f"error: private path, host or address in the open-problems page: {leaks}")
    write("open-problems/index.html", op_html)
    write("open-problems.js", site_open_problems.OPEN_PROBLEMS_JS)
    write("papers/index.html", papers_page(papers, base))
    for p in (q for q in papers if q["current"]):
        write(f"papers/{slug(p)}/index.html", manuscript_page(p, by_dir, base, strict))
        if pdf_path(p).is_file():
            key = f"{p['dir']}/paper.pdf"
            if strict and sums.get(key) != sha256_file(pdf_path(p)):
                raise SystemExit(f"error: {key} does not match its digest in papers/SHA256SUMS")
            copy(f"papers/{slug(p)}/paper.pdf", pdf_path(p))
    from site_catalogue import catalogue_pages
    from site_features import FEATURES, targets
    from site_learn import learn_page
    if missing := FEATURES.keys() - {r["id"] for r in results}:
        raise ValueError(f"Unregistered featured results: {missing}")
    record, ledger, platform = site_postings.records()
    registered_ids = {str((p.get("metadata") or {}).get("id") or "") for p in papers if p["current"]}
    if record["id"] not in registered_ids:
        write("papers/s/index.html", site_postings.paper_s(base, record))
    for rec in ledger:
        rid = rec["id"]
        if rid == "candidate-p-quadratic-binary-ones-short" and rid not in registered_ids:
            meta = portal.read_metadata(portal.ROOT / "papers" / rec["versions"][-1]["dir"])
            if meta:
                write("papers/p/index.html", site_postings.paper_p(base, rec, meta, platform.get(rid, {"version": "v1", "license": "CC BY 4.0"})))
    write("learn/index.html", learn_page(base))
    for group in (targets(base), catalogue_pages(results, papers, base, glossary, site_pages.load_tools(), op_data, FEATURES)):
        for path, content in group.items():
            if path in written:
                raise ValueError(f"Duplicate generated route {path}")
            write(path, content)
    write("sitemap.xml", sitemap_xml(papers, base, [r[:-10] for r in written if r.endswith("/index.html")]))
    write("robots.txt", robots_txt(base))
    leaks = public_site_leaks(out, written)
    if leaks:
        raise SystemExit(f"error: private path, host or address in the generated public site: {leaks}")
    problems = check_glossary_output(out, written, base, glossary)
    if problems and strict:
        raise SystemExit("error: glossary integrity check failed:\n  " + "\n  ".join(problems))
    if preview:
        for rel in written:
            if rel.endswith((".html", ".xml", ".txt")):
                path = out / rel
                text = path.read_text(encoding="utf-8")
                if base in text:
                    path.write_text(text.replace(base, preview), encoding="utf-8", newline="\n")
    return written


# ---------------------------------------------------------------------------

def cmd_build(args):
    results, papers = portal.load_registry()
    out = pathlib.Path(args.out)
    if args.source_ref and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,199}", args.source_ref):
        raise SystemExit("error: --source-ref must be a Git branch, tag or commit")
    revision = git("rev-parse", "HEAD")
    site_theme.BUILD.set(revision)
    token = site_theme.SOURCE_REF.set(args.source_ref or revision or DEFAULT_BRANCH)
    try:
        written = build_site(papers, out, args.base_url, args.strict, results)
    finally:
        site_theme.SOURCE_REF.reset(token)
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


def cmd_tools_doc(args):
    """Write or verify docs/tools.md, rendered from docs/data/tools.toml."""
    results, _ = portal.load_registry()
    errors = site_pages.validate_tools(site_pages.load_tools(), results)
    for e in errors:
        print(f"error: {e}")
    if errors:
        return 1
    text = site_pages.tools_markdown(results)
    path = ROOT / site_pages.TOOLS_MD
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            print(f"{site_pages.TOOLS_MD} is stale. Run python3 scripts/site.py tools-doc")
            return 1
        print(f"{site_pages.TOOLS_MD} is current")
        return 0
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {site_pages.TOOLS_MD}")
    return 0


def cmd_glossary_doc(args):
    """Write or verify docs/glossary.md, rendered from docs/data/glossary.toml."""
    results, _ = portal.load_registry()
    data = site_glossary.load_glossary()
    errors = site_glossary.validate_glossary(data, results)
    for e in errors:
        print(f"error: {e}")
    if errors:
        return 1
    text = site_glossary.glossary_markdown(data)
    leaks = site_glossary.markdown_leaks(text)
    if leaks:
        print(f"error: private path, host or address in the generated glossary: {leaks}")
        return 1
    path = ROOT / site_glossary.GLOSSARY_MD
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            print(f"{site_glossary.GLOSSARY_MD} is stale. Run python3 scripts/site.py glossary-doc")
            return 1
        print(f"{site_glossary.GLOSSARY_MD} is current")
        return 0
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {site_glossary.GLOSSARY_MD}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--out", default=str(ROOT / "site"))
    b.add_argument("--strict", action="store_true", help="fail when a manuscript has no metadata.toml or PDF")
    b.add_argument("--base-url", default=BASE_URL)
    b.add_argument("--source-ref", default=None, help="Git ref used for proof and source links")
    c = sub.add_parser("bib")
    c.add_argument("--check", action="store_true")
    t = sub.add_parser("tools-doc")
    t.add_argument("--check", action="store_true")
    g = sub.add_parser("glossary-doc")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    return {"build": cmd_build, "bib": cmd_bib, "tools-doc": cmd_tools_doc,
            "glossary-doc": cmd_glossary_doc}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
