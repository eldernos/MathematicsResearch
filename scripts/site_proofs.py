"""Proof cards: one site page per Markdown note cited as a proof by the registry.

A card does not re-render the note. It gives the note's title, its opening paragraph, an outline of its sections
with deep links into GitHub's rendering of the note at the build revision, and the results that cite it. GitHub
renders the note itself, mathematics included; the card keeps the site navigable without a second, lossy copy."""

from __future__ import annotations

import re
from collections import defaultdict

from catalogue_math import inline_math, plain_math, render_formula, tex_source
import portal
import site_catalogue as cat
import site_glossary
from site_theme import REPO, SOURCE_REF, esc, ev, page, repo_link

OUTLINE_LIMIT = 60
LOCAL_PATH = re.compile(r"(?:[A-Za-z]:[\\/]Users[\\/]|/home/|/Users/)[^\s`)\]]*")


def github_slug(text, seen):
    """The anchor GitHub gives a Markdown heading: lower case, punctuation dropped, spaces to hyphens, with a
    numeric suffix for repeats."""
    words = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    words = re.sub(r"[`*]", "", words).strip().lower()
    slug = re.sub(r"[^\w\- ]", "", words).replace(" ", "-")
    n = seen.get(slug, 0)
    seen[slug] = n + 1
    return slug if n == 0 else f"{slug}-{n}"


def outline(text):
    """(level, heading, GitHub anchor) for the headings of a note, outside code fences."""
    fence, seen, out = False, {}, []
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        m = None if fence else re.match(r"(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if m:
            out.append((len(m[1]), m[2], github_slug(m[2], seen)))
    return out


def opening(text):
    """The first prose paragraph after the title, with local paths replaced."""
    text = re.sub(r"(?ms)^\s*```.*?^\s*```[^\n]*$", "", text)
    text = re.sub(r"(?s)<!--.*?-->", "", text)
    for block in re.split(r"\n\s*\n", text):
        stripped = block.strip()
        if not stripped or stripped[0] in "#|>-*<!" or re.match(r"\d+\.\s", stripped) or stripped.startswith("$$"):
            continue
        para = LOCAL_PATH.sub("a local path", " ".join(stripped.split()))
        para = re.sub(r"\\\((.+?)\\\)", r"$\1$", para)  # \(…\) is inline math too
        display = [i for i in (para.find("$$"), para.find("\\[")) if i >= 0]
        if display:
            # Displayed equations do not belong in a one-paragraph opening; stop before the first.
            para = para[:min(display)].rstrip()
            para = para + " …" if len(para) >= 40 else ""
        if len(para) < 40:
            continue
        if len(para) > 1200:
            cut = para.rfind(". ", 0, 1200)
            para = para[:cut + 1] + " …" if cut > 200 else ""
        if any(para.count(f"<{t}>") != para.count(f"</{t}>") for t in ("sub", "sup", "em", "strong", "code")):
            return ""
        return para
    return ""


def cited_notes(results):
    cites = defaultdict(list)
    for r in results:
        for path in r.get("proof", []):
            local, _, section = path.partition("#")
            if cat.proof_card_path(local):
                cites[local].append((r, section))
    return cites


def proof_pages(results, base) -> dict:
    known = {r["id"] for r in results}
    cites = cited_notes(results)
    pages, folders = {}, defaultdict(list)
    for local, refs in sorted(cites.items()):
        text = (portal.ROOT / local).read_text(encoding="utf-8")
        title = cat.note_title(local)
        path = cat.proof_card_path(local)
        up = "../" * path.count("/")
        heads = outline(text)
        lead = opening(text)
        if lead and not all(render_formula(m[1], display=False).startswith("<math")
                            for m in re.finditer(r"(?<![\\$])\$([^$\n]+)\$", lead)):
            lead = ""  # a formula the converter cannot render would show as source; GitHub shows the note itself
        lead_html = cat.prose(lead, depth=path.count("/"), known_ids=known) if lead else ""
        if lead_html and (site_glossary.public_leaks(lead_html) or tex_source(lead_html)):
            lead_html = ""  # never show an infrastructure name or TeX source; the note itself is one click away
        words = len(re.findall(r"\w+", text))
        parts = [f"<h1>{inline_math(title)}</h1>",
                 f'<p class="page-sub">Proof note · {words:,} words · <code>{esc(local)}</code></p>',
                 f'<p class="notice">{repo_link(local, "Read the note on GitHub")}, which renders its mathematics. '
                 "This card lists its sections and the results that cite it.</p>"]
        if lead_html:
            parts.append('<h2 id="opening">Opening</h2>' + lead_html)
        seen_ids = []
        rows = []
        for r, section in refs:
            if r["id"] in seen_ids and not section:
                continue
            seen_ids.append(r["id"])
            where = (" · " + repo_link(f"{local}#{section}", "cited section")) if section else ""
            rows.append(f'<li><a href="{up}results/{r["id"].lower()}/index.html">{esc(r["id"])}</a> '
                        f'{esc(cat.plain(r["title"]))} {ev(r["status"])}{where}</li>')
        parts.append(f'<h2 id="cited-by">Cited as proof by ({len(set(seen_ids))})</h2><ul class="plain">{"".join(rows)}</ul>')
        body_heads = [h for h in heads if h[0] > 1]
        if body_heads:
            shown = body_heads[:OUTLINE_LIMIT]
            def target(anchor):
                # An anchor that spells an infrastructure name opens the note at the top instead.
                return f"{REPO}/blob/{SOURCE_REF.get()}/{local}" + ("" if site_glossary.public_leaks(anchor) else f"#{anchor}")

            items = "".join(
                f'<li class="d{min(level - 2, 3)}"><a href="{esc(target(anchor))}">'
                f'{inline_math(cat.plain(LOCAL_PATH.sub("…", head)))}</a></li>'
                for level, head, anchor in shown)
            more = (f'<p class="small">{len(body_heads) - OUTLINE_LIMIT} further sections are in the note.</p>'
                    if len(body_heads) > OUTLINE_LIMIT else "")
            parts.append(f'<h2 id="sections">Sections ({len(body_heads)})</h2>'
                         f'<ul class="lineage">{items}</ul>{more}'
                         '<p class="small">Each section opens in GitHub’s rendering of the note at this build’s revision.</p>')
        folder = local.rsplit("/", 1)[0] if "/" in local else "."
        folders[folder].append((local, title, len(set(seen_ids))))
        text_title = plain_math(title)
        crumbs = [("Results", up + "results/index.html"), ("Proofs", up + "proofs/index.html"),
                  (text_title if len(text_title) <= 60 else text_title[:59] + "…", None)]
        pages[path] = page(f"{text_title} · Proof note", "\n".join(parts), depth=path.count("/"), current="proofs",
                           description=f"Proof note {local}: sections and the results it proves.",
                           canonical=base + path.removesuffix("index.html"), crumbs=crumbs)
    phases = {p["key"]: p for p in portal.load_phases()}
    blocks = []
    def order(folder):
        m = re.match(r"notes/phase(\d+)(.*)", folder)
        return (0, -int(m[1]), m[2]) if m else (1, 0, folder)

    for folder in sorted(folders, key=order):
        key = folder.split("/")[1] if folder.startswith("notes/phase") else None
        label = esc(folder) + (f' <span class="small">· <a href="../history/index.html#{key.replace("phase", "phase-")}">history</a></span>'
                               if key and key.replace("phase", "phase-") in phases else "")
        blocks.append(f'<h2 id="{esc(folder.replace("/", "-"))}">{label}</h2><ul class="plain">' + "".join(
            f'<li><a href="{cat.proof_card_path(local).removeprefix("proofs/")}">{inline_math(title)}</a> '
            f'<span class="small">cited by {n}</span></li>' for local, title, n in sorted(folders[folder][:])) + "</ul>")
    body = (f'<h1>Proofs</h1><p class="page-sub">The {len(cites)} Markdown notes the registry cites as proofs, by '
            "folder, newest first. Each card links to the note on GitHub and to the results it proves.</p>"
            + "".join(blocks))
    pages["proofs/index.html"] = page("Proofs", body, depth=1, current="proofs",
                                      description="Every proof note cited by the registry.", canonical=base + "proofs/",
                                      crumbs=[("Results", "../results/index.html"), ("Proofs", None)])
    return pages
