#!/usr/bin/env python3
"""Deterministic builder and verifier for the Phase 100 centennial retrospective.

Generates and checks:
  - Phase 1-100 navigation index inside docs/retrospective/retrospective-100.md
  - Self-contained accessible HTML5 at docs/retrospective/index.html
  - Print-quality PDF at docs/retrospective/retrospective-100.pdf (headless Chrome/Edge)

Stdlib only, zero floating-point arithmetic, runnable under `python3 -I -B` and
`python3 -I -B -O`.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[3]
MD_PATH = ROOT / "docs" / "retrospective" / "retrospective-100.md"
HTML_PATH = ROOT / "docs" / "retrospective" / "index.html"
PDF_PATH = ROOT / "docs" / "retrospective" / "retrospective-100.pdf"
README_PATH = ROOT / "notes" / "phase100" / "Retrospective" / "README.md"
GITATTR_NOTES = ROOT / "notes" / "phase100" / "Retrospective" / ".gitattributes"
GITATTR_DOCS = ROOT / "docs" / "retrospective" / ".gitattributes"

PIN_SHA = "e974bf7a27416ba63e4e3ad98462f9352af0c045"
REPO_URL = "https://github.com/eldernos/MathematicsResearch"
WEIGHT_LIMIT = 512 * 1024

BEGIN_PHASE_INDEX = "<!-- BEGIN PHASE INDEX -->"
END_PHASE_INDEX = "<!-- END PHASE INDEX -->"

FORBIDDEN_PATTERNS = (
    "Research-Dispatch-100",
    "phase99-publication-prep",
    "phase100-publication-prep",
    "POST-100-PUBLICATION-DISPATCH",
    "START-HERE.html",
    "E3-architecture",
    "C:\\Users\\",
    "C:/Users/",
    "/home/",
    "file:///",
)

ERA_LABELS = (
    (1, 12, "I · Radix reduction & Stoneham"),
    (13, 21, "II · Sparse carries, Euler & modular"),
    (22, 45, "III · Lambert, carries & partitions"),
    (46, 72, "IV · Digit bounds & dense Lambert"),
    (73, 92, "V · Normal fields & Champernowne"),
    (93, 95, "VI · Base ranges & Fourier threshold"),
    (96, 97, "VII · Information cost & depth"),
    (98, 100, "VIII · Formal closure & freeze"),
)

# Exact mathematical display replacements for fenced `math` blocks -> accessible HTML.
MATH_HTML_MAP = {
    (
        r"D_N(x; b) = \sup_{0 \le u < v \le 1} \left| "
        r"\frac{\#\{0 \le i < N : \{b^i x\} \in [u, v)\}}{N} - (v - u) \right|,"
    ): (
        "D_N(x; b) = sup_{0 ≤ u < v ≤ 1} | #{0 ≤ i < N : {b^i x} ∈ [u, v)} / N − (v − u) |",
        '<i>D</i><sub><i>N</i></sub>(<i>x</i>; <i>b</i>) = '
        'sup<sub>0 ≤ <i>u</i> &lt; <i>v</i> ≤ 1</sub> '
        '<span class="abs">|</span>'
        '<span class="frac"><span class="num">#{0 ≤ <i>i</i> &lt; <i>N</i> : '
        '{<i>b</i><sup><i>i</i></sup><i>x</i>} ∈ [<i>u</i>, <i>v</i>)}</span>'
        '<span class="den"><i>N</i></span></span>'
        ' − (<i>v</i> − <i>u</i>)<span class="abs">|</span>,',
    ),
    (
        r"D_N^\star(x; b) = \sup_{0 < t \le 1} \left| "
        r"\frac{\#\{0 \le i < N : \{b^i x\} \in [0, t)\}}{N} - t \right|."
    ): (
        "D_N^*(x; b) = sup_{0 < t ≤ 1} | #{0 ≤ i < N : {b^i x} ∈ [0, t)} / N − t |",
        '<i>D</i><sub><i>N</i></sub><sup>⋆</sup>(<i>x</i>; <i>b</i>) = '
        'sup<sub>0 &lt; <i>t</i> ≤ 1</sub> '
        '<span class="abs">|</span>'
        '<span class="frac"><span class="num">#{0 ≤ <i>i</i> &lt; <i>N</i> : '
        '{<i>b</i><sup><i>i</i></sup><i>x</i>} ∈ [0, <i>t</i>)}</span>'
        '<span class="den"><i>N</i></span></span>'
        ' − <i>t</i><span class="abs">|</span>.',
    ),
    (
        r"I(\varepsilon) = \inf_{0 < p < 1 - \varepsilon} \left( "
        r"(p + \varepsilon) \ln \frac{p + \varepsilon}{p} + "
        r"(1 - p - \varepsilon) \ln \frac{1 - p - \varepsilon}{1 - p} \right), "
        r"\qquad a(\varepsilon) = \frac{I(\varepsilon)}{\ln 2}."
    ): (
        "I(ε) = inf_{0 < p < 1 − ε} ((p + ε) ln((p + ε)/p) + (1 − p − ε) ln((1 − p − ε)/(1 − p))), a(ε) = I(ε) / ln 2",
        '<i>I</i>(<i>ε</i>) = inf<sub>0 &lt; <i>p</i> &lt; 1 − <i>ε</i></sub> '
        '<span class="paren">(</span>(<i>p</i> + <i>ε</i>) ln '
        '<span class="frac"><span class="num"><i>p</i> + <i>ε</i></span>'
        '<span class="den"><i>p</i></span></span> + '
        '(1 − <i>p</i> − <i>ε</i>) ln '
        '<span class="frac"><span class="num">1 − <i>p</i> − <i>ε</i></span>'
        '<span class="den">1 − <i>p</i></span></span><span class="paren">)</span>, '
        '&emsp; <i>a</i>(<i>ε</i>) = '
        '<span class="frac"><span class="num"><i>I</i>(<i>ε</i>)</span>'
        '<span class="den">ln 2</span></span>.',
    ),
    (
        r"b^i \sqrt{2} = M_i + 2 \sqrt{2} \sum_{j > 0} p_{i,j} u^{-kj}, "
        r"\qquad M_i \in \mathbb{Z},"
    ): (
        "b^i √2 = M_i + 2 √2 ∑_{j > 0} p_{i,j} u^{−kj}, with M_i ∈ ℤ",
        '<i>b</i><sup><i>i</i></sup>√2 = <i>M</i><sub><i>i</i></sub> + 2√2 '
        '∑<sub><i>j</i> &gt; 0</sub> <i>p</i><sub><i>i</i>,<i>j</i></sub> '
        '<i>u</i><sup>−<i>kj</i></sup>, &emsp; <i>M</i><sub><i>i</i></sub> ∈ ℤ,',
    ),
    (
        r"\forall N \ge 5,\ \exists b = b(N) \ge 2,\quad "
        r"D_N(\sqrt{2}; b) > \frac{3}{4} + \frac{1}{8N}."
    ): (
        "For all N ≥ 5, there exists b = b(N) ≥ 2 with D_N(√2; b) > 3/4 + 1/(8N)",
        '∀ <i>N</i> ≥ 5, &ensp; ∃ <i>b</i> = <i>b</i>(<i>N</i>) ≥ 2, &emsp; '
        '<i>D</i><sub><i>N</i></sub>(√2; <i>b</i>) &gt; '
        '<span class="frac"><span class="num">3</span><span class="den">4</span></span>'
        ' + <span class="frac"><span class="num">1</span>'
        '<span class="den">8<i>N</i></span></span>.',
    ),
    r"\lim_{N \to \infty} \frac{\ln J_{L_m, x}(N, \varepsilon)}{N} = I(\varepsilon).": (
        "lim_{N → ∞} (ln J_{L_m, x}(N, ε)) / N = I(ε)",
        'lim<sub><i>N</i> → ∞</sub> '
        '<span class="frac"><span class="num">ln <i>J</i><sub><i>L</i><sub><i>m</i></sub>, <i>x</i></sub>(<i>N</i>, <i>ε</i>)</span>'
        '<span class="den"><i>N</i></span></span> = <i>I</i>(<i>ε</i>).',
    ),
}


def era_for_number(num: int) -> str:
    for lo, hi, label in ERA_LABELS:
        if lo <= num <= hi:
            return label
    return "Other"


def slugify_heading(text: str) -> str:
    plain = re.sub(r"<[^>]+>", "", text)
    plain = re.sub(r"`([^`]+)`", r"\1", plain)
    plain = re.sub(r"\*([^*]+)\*", r"\1", plain)
    plain = plain.lower()
    out = []
    for ch in plain:
        if ch.isalnum():
            out.append(ch)
        elif ch in (" ", "-", "–", "—", "·"):
            out.append("-")
    slug = re.sub(r"-+", "-", "".join(out)).strip("-")
    return slug


def load_toml(rel: str) -> dict:
    return tomllib.loads((ROOT / rel).read_text(encoding="utf-8"))


def shorten_headline(text: str, limit: int = 165) -> str:
    clean = " ".join(text.split())
    clean = clean.replace("|", "\\|")
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" ,;:") + "…"


def build_phase_index_markdown() -> str:
    phases = load_toml("docs/data/phases.toml")["phase"]
    lines = [
        "| Slot | Entry & Kind | Era | Modules | Results | Primary Record & Summary |",
        "| ---: | --- | --- | ---: | ---: | --- |",
    ]
    kind_label = {
        "checkpoint": "Checkpoint",
        "interval": "Interval",
        "phase": "Phase",
    }
    for p in phases:
        num = int(p["number"])
        kind = kind_label.get(p["kind"], p["kind"])
        key = p["key"]
        mods = len(p.get("lean_modules", []))
        res = len(p.get("results", []))
        era = era_for_number(num)
        review_rel = p.get("review", "")
        folders = p.get("folders", [])
        receipts = p.get("receipts", [])
        links = []
        if review_rel:
            links.append(f"[review](../../{review_rel})")
        if folders:
            first_folder = folders[0]
            readme_cand = ROOT / first_folder / "README.md"
            results_cand = ROOT / first_folder / "Results.md"
            if readme_cand.is_file():
                links.append(f"[notes](../../{first_folder}/README.md)")
            elif results_cand.is_file():
                links.append(f"[results](../../{first_folder}/Results.md)")
            else:
                links.append(f"`{first_folder}`")
        if receipts:
            links.append(f"[receipt](../../{receipts[0]})")
        link_str = " · ".join(links) if links else "—"
        summary = shorten_headline(p.get("headline", ""))
        if key == "publication-interval":
            entry = "**12** *(Unnumbered publication interval)*"
            note = f"{link_str} — {summary}"
        elif key == "after-phase-77":
            entry = "**77+** *(Post-77 consolidation interval)*"
            note = f"{link_str} — {summary}"
        elif p["kind"] == "checkpoint":
            entry = f"**{num}** *(Checkpoint {num}; no `notes/phase` dir)*"
            note = f"{link_str} — {summary}"
        elif num in (66, 67, 68):
            entry = f"**{num}** *(Phase {num}; review/receipt only)*"
            note = f"{link_str} — {summary}"
        else:
            entry = f"**{num}** *({kind})*"
            note = f"{link_str} — {summary}"
        lines.append(f"| {num} | {entry} | {era} | {mods} | {res} | {note} |")

    # Append Phase 100 freeze entry honestly pointing to dispatch & Results.md.
    lines.append(
        "| 100 | **100** *(Freeze phase)* | VIII · Formal closure & freeze | — | — | "
        "[dispatch](../phase100-dispatch.md) · [Results.md](../../notes/phase100/Results.md) — "
        "Verified arithmetic representation and programme consolidation freeze: unconditional steering closures, "
        "remaining 97 historical statement audits, verified-core private assemblies, owner replay, and this centennial retrospective. |"
    )
    return "\n".join(lines)


def sync_phase_index_in_markdown() -> bool:
    src = MD_PATH.read_text(encoding="utf-8")
    if BEGIN_PHASE_INDEX not in src or END_PHASE_INDEX not in src:
        raise ValueError("Missing phase index markers in retrospective-100.md")
    pre, rest = src.split(BEGIN_PHASE_INDEX, 1)
    _, post = rest.split(END_PHASE_INDEX, 1)
    table = build_phase_index_markdown()
    updated = f"{pre}{BEGIN_PHASE_INDEX}\n{table}\n{END_PHASE_INDEX}{post}"
    updated = updated.replace("\r\n", "\n").replace("\r", "\n")
    changed = updated != src
    if changed:
        MD_PATH.write_text(updated, encoding="utf-8", newline="\n")
    return changed


def resolve_md_href(href: str) -> str:
    if href.startswith("#") or href.startswith("http://") or href.startswith("https://"):
        return href
    path_part, sep, frag = href.partition("#")
    resolved = (MD_PATH.parent / path_part).resolve()
    rel = resolved.relative_to(ROOT).as_posix()
    url = f"{REPO_URL}/blob/{PIN_SHA}/{rel}"
    if sep:
        url = f"{url}#{frag}"
    return url


def namespace_svg(svg_text: str, prefix: str) -> str:
    # Ensure every SVG id and internal reference is unique across the HTML document.
    ids = re.findall(r'\bid="([^"]+)"', svg_text)
    out = svg_text.strip()
    for old_id in dict.fromkeys(ids):
        new_id = f"{prefix}-{old_id}"
        out = out.replace(f'id="{old_id}"', f'id="{new_id}"')
        out = out.replace(f"url(#{old_id})", f"url(#{new_id})")
        out = out.replace(f'href="#{old_id}"', f'href="#{new_id}"')
    # Update space-separated aria-labelledby references.
    def repl_aria(m: re.Match) -> str:
        tokens = m.group(1).split()
        mapped = " ".join(f"{prefix}-{tok}" if tok in ids else tok for tok in tokens)
        return f'aria-labelledby="{mapped}"'

    out = re.sub(r'aria-labelledby="([^"]+)"', repl_aria, out)
    # Remove fixed width/height so CSS scales responsively from 320px upward while preserving viewBox.
    out = re.sub(r'<svg\b([^>]*?)>', lambda m: clean_svg_tag(m.group(1)), out, count=1)
    return out


def clean_svg_tag(attrs: str) -> str:
    cleaned = re.sub(r'\s+(?:width|height)="[^"]*"', "", attrs)
    return f'<svg{cleaned} class="retro-svg">'


def render_inline(text: str) -> str:
    # Preserve inline HTML sub/sup tags cleanly while escaping everything else.
    tokens: list[str] = []

    def stash(html_piece: str) -> str:
        idx = len(tokens)
        tokens.append(html_piece)
        return f"\x00T{idx}\x00"

    # Inline code first (no further formatting inside code).
    def repl_code(m: re.Match) -> str:
        return stash(f"<code>{html.escape(m.group(1))}</code>")

    s = re.sub(r"`([^`]+)`", repl_code, text)

    # Inline links [label](href)
    def repl_link(m: re.Match) -> str:
        label_html = render_inline(m.group(1))
        href = resolve_md_href(m.group(2))
        extra = ""
        if href.startswith("https://"):
            extra = ' rel="noopener noreferrer"'
        return stash(f'<a href="{html.escape(href, quote=True)}"{extra}>{label_html}</a>')

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)

    # Preserve <sub> and <sup> tags from Markdown source.
    for tag in ("sub", "sup"):
        s = re.sub(rf"<{tag}>", lambda _m, t=tag: stash(f"<{t}>"), s)
        s = re.sub(rf"</{tag}>", lambda _m, t=tag: stash(f"</{t}>"), s)

    # Escape raw HTML characters in remaining prose.
    s = html.escape(s, quote=False)

    # Bold **...** (allowing nested *italic*) and italic *...*
    s = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

    # Restore stashed tokens (handle nested tokens in two passes).
    for _ in range(3):
        def restore(m: re.Match) -> str:
            return tokens[int(m.group(1))]
        s = re.sub(r"\x00T(\d+)\x00", restore, s)
    return s


def render_math_block(expr: str) -> str:
    key = " ".join(expr.strip().split())
    if key not in MATH_HTML_MAP:
        raise ValueError(f"Unmapped math block expression (add to MATH_HTML_MAP): {key}")
    aria_label, body_html = MATH_HTML_MAP[key]
    return (
        f'<div class="math-block" role="math" aria-label="{html.escape(aria_label, quote=True)}">'
        f"{body_html}</div>"
    )


def split_md_row(line: str) -> list[str]:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    cells: list[str] = []
    buf: list[str] = []
    i = 0
    while i < len(inner):
        if inner[i] == "\\" and i + 1 < len(inner) and inner[i + 1] == "|":
            buf.append("|")
            i += 2
        elif inner[i] == "|":
            cells.append("".join(buf).strip())
            buf = []
            i += 1
        else:
            buf.append(inner[i])
            i += 1
    cells.append("".join(buf).strip())
    return cells


def parse_alignments(sep_line: str) -> list[str]:
    aligns = []
    for cell in split_md_row(sep_line):
        c = cell.strip()
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def convert_markdown_to_html_body(md_text: str) -> tuple[str, list[tuple[str, str]]]:
    lines = md_text.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    i = 0
    n = len(lines)
    fig_counter = 0
    in_section = False

    def close_section() -> None:
        nonlocal in_section
        if in_section:
            out.append("</section>")
            in_section = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped or stripped.startswith("<!--"):
            i += 1
            continue

        if stripped == "---":
            if not in_section:
                out.append('<hr class="section-rule">')
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.*)$", line)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            hid = slugify_heading(raw_title)
            title_html = render_inline(raw_title)
            if level == 1:
                # Handled in <header>; skip duplicate inside <main>
                i += 1
                continue
            if level == 2:
                close_section()
                toc.append((hid, re.sub(r"<[^>]+>", "", title_html)))
                out.append(f'<section id="{hid}" aria-labelledby="{hid}-h">')
                out.append(f'<h2 id="{hid}-h">{title_html}</h2>')
                in_section = True
            else:
                out.append(f'<h{level} id="{hid}">{title_html}</h{level}>')
            i += 1
            continue

        # Fenced blocks (math or code)
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            block_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                block_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            block = "\n".join(block_lines)
            if lang == "math":
                out.append(render_math_block(block))
            else:
                cls = f' class="lang-{html.escape(lang, quote=True)}"' if lang else ""
                out.append(f"<pre><code{cls}>{html.escape(block)}</code></pre>")
            continue

        # Blockquote
        if stripped.startswith("> "):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            out.append(f'<blockquote class="callout"><p>{render_inline(" ".join(q_lines))}</p></blockquote>')
            continue

        # Embedded figure ![alt](path)
        im = re.match(r"^!\[([^\]]+)\]\(([^)]+)\)$", stripped)
        if im:
            alt_text = im.group(1).strip()
            img_href = im.group(2).strip()
            svg_path = (MD_PATH.parent / img_href).resolve()
            if not svg_path.is_file():
                raise FileNotFoundError(f"Missing embedded figure SVG: {svg_path}")
            fig_counter += 1
            svg_raw = svg_path.read_text(encoding="utf-8")
            svg_inlined = namespace_svg(svg_raw, f"fig{fig_counter:02d}")
            rel_svg = svg_path.relative_to(ROOT).as_posix()
            out.append('<figure class="retro-figure">')
            out.append(f'<div class="svg-frame">{svg_inlined}</div>')
            out.append(
                f"<figcaption><strong>{html.escape(alt_text)}</strong> "
                f'(<a href="{REPO_URL}/blob/{PIN_SHA}/{rel_svg}" rel="noopener noreferrer">SVG source</a>)'
                "</figcaption>"
            )
            out.append("</figure>")
            i += 1
            continue

        # Pipe table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            headers = split_md_row(lines[i])
            aligns = parse_alignments(lines[i + 1])
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_md_row(lines[i]))
                i += 1
            is_phase_table = len(headers) == 6 and headers[0] == "Slot"
            t_cls = ' class="data-table phase-table"' if is_phase_table else ' class="data-table"'
            out.append('<div class="table-wrap" role="region" tabindex="0" aria-label="Data table">')
            out.append(f"<table{t_cls}><thead><tr>")
            for idx, hcell in enumerate(headers):
                al = aligns[idx] if idx < len(aligns) else "left"
                cls = f' class="num"' if al == "right" else ""
                out.append(f'<th scope="col"{cls}>{render_inline(hcell)}</th>')
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>")
                for idx, cell in enumerate(r):
                    al = aligns[idx] if idx < len(aligns) else "left"
                    cls = f' class="num"' if al == "right" else ""
                    out.append(f"<td{cls}>{render_inline(cell)}</td>")
                out.append("</tr>")
            out.append("</tbody></table></div>")
            continue

        # Unordered list (may contain indented math blocks)
        if re.match(r"^-\s+", stripped):
            out.append("<ul>")
            while i < n and re.match(r"^-\s+", lines[i].strip()):
                first = re.sub(r"^-\s+", "", lines[i].strip())
                i += 1
                li_parts = [render_inline(first)]
                while i < n:
                    cur = lines[i]
                    if cur.startswith("  ") and cur.strip().startswith("```math"):
                        i += 1
                        mb = []
                        while i < n and not lines[i].strip().startswith("```"):
                            mb.append(lines[i])
                            i += 1
                        if i < n:
                            i += 1
                        li_parts.append(render_math_block("\n".join(mb)))
                    elif cur.startswith("  ") and cur.strip() and not cur.strip().startswith("- "):
                        li_parts.append(" " + render_inline(cur.strip()))
                        i += 1
                    else:
                        break
                out.append(f"<li>{''.join(li_parts)}</li>")
            out.append("</ul>")
            continue

        # Ordered list (may contain indented math blocks)
        if re.match(r"^\d+\.\s+", stripped):
            out.append("<ol>")
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                first = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                i += 1
                li_parts = [render_inline(first)]
                while i < n:
                    cur = lines[i]
                    if cur.startswith("  ") and cur.strip().startswith("```math"):
                        i += 1
                        mb = []
                        while i < n and not lines[i].strip().startswith("```"):
                            mb.append(lines[i])
                            i += 1
                        if i < n:
                            i += 1
                        li_parts.append(render_math_block("\n".join(mb)))
                    elif cur.startswith("  ") and cur.strip() and not re.match(r"^\d+\.\s+", cur.strip()):
                        li_parts.append(" " + render_inline(cur.strip()))
                        i += 1
                    else:
                        break
                out.append(f"<li>{''.join(li_parts)}</li>")
            out.append("</ol>")
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith("```")
                or nxt.startswith("> ")
                or nxt.startswith("|")
                or nxt.startswith("![")
                or nxt.startswith("<!--")
                or re.match(r"^-\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            p_lines.append(nxt)
            i += 1
        para = " ".join(p_lines)
        # Skip the leading italic subtitle line (placed in <header>).
        if len(out) == 0 and para.startswith("*A curated standalone retrospective"):
            continue
        if para.startswith("*End of curated standalone retrospective"):
            continue
        out.append(f"<p>{render_inline(para)}</p>")

    close_section()
    return "\n".join(out), toc


CSS = """
:root {
  --bg: #fffefa;
  --surface: #f4f8f7;
  --ink: #14232e;
  --muted: #3d515c;
  --accent: #00574f;
  --accent-strong: #0f4c48;
  --border: #b8cac6;
  --callout-bg: #fcf3e8;
  --callout-border: #a54e24;
  --callout-ink: #6a2f12;
  --code-bg: #edf3f2;
}
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  color: var(--ink);
  background: var(--bg);
  font-family: Georgia, "Cambria", "Times New Roman", serif;
  font-size: 18px;
  line-height: 1.62;
}
.skip-link {
  position: absolute;
  left: -9999px;
  top: 0;
  background: var(--accent-strong);
  color: #ffffff;
  padding: 10px 16px;
  font: 600 15px system-ui, -apple-system, "Segoe UI", sans-serif;
  text-decoration: none;
  z-index: 1000;
}
.skip-link:focus {
  left: 12px;
  top: 12px;
  outline: 3px solid #d97706;
}
header.hero {
  background: var(--surface);
  border-bottom: 3px solid var(--accent-strong);
  padding: 36px 24px 28px;
}
.wrap {
  max-width: 960px;
  margin: 0 auto;
}
.kicker {
  font: 700 13px/1.3 system-ui, -apple-system, "Segoe UI", sans-serif;
  letter-spacing: 1px;
  text-transform: uppercase;
  color: var(--accent);
  margin: 0 0 8px;
}
h1 {
  font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
  font-size: 40px;
  line-height: 1.14;
  letter-spacing: -1px;
  margin: 0 0 12px;
  color: var(--ink);
}
.subtitle {
  margin: 0;
  color: var(--muted);
  font-size: 16px;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
}
.subtitle code { font-size: 14px; }
nav.top-nav {
  background: #ffffff;
  border-bottom: 1px solid var(--border);
  padding: 12px 24px;
  position: sticky;
  top: 0;
  z-index: 10;
}
nav.top-nav ul {
  list-style: none;
  margin: 0 auto;
  padding: 0;
  max-width: 960px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  font: 600 14px/1.4 system-ui, -apple-system, "Segoe UI", sans-serif;
}
nav.top-nav a {
  color: var(--accent);
  text-decoration: none;
  padding: 2px 0;
  border-bottom: 2px solid transparent;
}
nav.top-nav a:hover, nav.top-nav a:focus {
  border-bottom-color: var(--accent);
  outline: none;
}
main {
  max-width: 960px;
  margin: 0 auto;
  padding: 24px 24px 56px;
}
section {
  margin-top: 36px;
  scroll-margin-top: 72px;
}
h2 {
  font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
  font-size: 28px;
  line-height: 1.22;
  color: var(--ink);
  border-top: 3px solid var(--accent-strong);
  padding-top: 14px;
  margin: 0 0 16px;
}
h3 {
  font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
  font-size: 21px;
  line-height: 1.28;
  color: var(--accent-strong);
  margin: 28px 0 10px;
  scroll-margin-top: 72px;
}
p, li {
  overflow-wrap: anywhere;
}
p { margin: 0 0 14px; }
ul, ol { margin: 0 0 16px; padding-left: 24px; }
li { margin-bottom: 8px; }
a {
  color: var(--accent);
  text-decoration: underline;
  text-underline-offset: 3px;
  overflow-wrap: anywhere;
}
a:focus {
  outline: 2px solid var(--accent-strong);
  outline-offset: 2px;
}
code {
  font-family: Consolas, "SFMono-Regular", Menlo, monospace;
  font-size: 88%;
  background: var(--code-bg);
  color: #102a27;
  padding: 1px 4px;
  border-radius: 3px;
}
table.data-table th code {
  background: #1a6660;
  color: #ffffff;
}
h4 {
  font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif;
  font-size: 17px;
  line-height: 1.3;
  color: var(--ink);
  margin: 18px 0 8px;
}
pre {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-left: 4px solid var(--accent-strong);
  padding: 14px 16px;
  overflow-x: auto;
  margin: 14px 0 18px;
  border-radius: 4px;
}
pre code {
  background: transparent;
  padding: 0;
  font-size: 14px;
}
blockquote.callout {
  margin: 18px 0;
  padding: 12px 16px;
  background: var(--callout-bg);
  border-left: 4px solid var(--callout-border);
  color: var(--callout-ink);
  font-size: 16px;
}
blockquote.callout p:last-child { margin-bottom: 0; }
.math-block {
  margin: 16px 0;
  padding: 14px 18px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 4px;
  text-align: center;
  font-size: 19px;
  line-height: 1.8;
  overflow-x: auto;
}
.frac {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  margin: 0 3px;
  line-height: 1.2;
}
.frac .num {
  border-bottom: 1px solid var(--ink);
  padding: 0 4px 2px;
  font-size: 16px;
}
.frac .den {
  padding: 2px 4px 0;
  font-size: 16px;
}
.abs, .paren {
  font-size: 22px;
  vertical-align: middle;
  padding: 0 2px;
}
.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 16px 0 22px;
  border: 1px solid var(--border);
  border-radius: 4px;
  background: #ffffff;
}
table.data-table {
  border-collapse: collapse;
  width: 100%;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  font-size: 14px;
  line-height: 1.45;
}
table.data-table th {
  background: var(--accent-strong);
  color: #ffffff;
  text-align: left;
  padding: 10px 10px;
  font-weight: 600;
  border-bottom: 2px solid #093532;
}
table.data-table td {
  padding: 9px 10px;
  border-bottom: 1px solid var(--border);
  vertical-align: top;
}
table.data-table tbody tr:nth-child(even) {
  background: #f7faf9;
}
table.data-table th.num, table.data-table td.num {
  text-align: right;
  white-space: nowrap;
}
table.phase-table {
  font-size: 13px;
}
figure.retro-figure {
  margin: 20px 0 14px;
  padding: 12px;
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: 6px;
}
.svg-frame {
  width: 100%;
  overflow: hidden;
}
svg.retro-svg {
  display: block;
  width: 100%;
  max-width: 100%;
  height: auto;
}
figure.retro-figure figcaption {
  margin-top: 10px;
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif;
  color: var(--muted);
}
hr.section-rule {
  border: 0;
  border-top: 1px solid var(--border);
  margin: 24px 0;
}
footer.site-footer {
  background: var(--surface);
  border-top: 2px solid var(--accent-strong);
  padding: 24px;
  font: 14px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
  color: var(--muted);
}
@media (max-width: 640px) {
  body { font-size: 16px; line-height: 1.56; }
  header.hero { padding: 20px 12px 16px; }
  h1 { font-size: 26px; letter-spacing: 0; }
  h2 { font-size: 21px; }
  h3 { font-size: 18px; }
  nav.top-nav { position: static; padding: 10px 12px; }
  nav.top-nav ul { gap: 6px 12px; font-size: 13px; }
  main { padding: 14px 12px 36px; }
  .math-block { font-size: 15px; padding: 10px 8px; }
  .frac .num, .frac .den { font-size: 13px; }
  figure.retro-figure { padding: 6px; }
  table.data-table { font-size: 12px; }
  table.data-table th, table.data-table td { padding: 6px 6px; }
  footer.site-footer { padding: 16px 12px; }
}
@page {
  size: letter;
  margin: 15mm 14mm 17mm 14mm;
}
@media print {
  body {
    background: #ffffff;
    font-family: Cambria, Georgia, serif;
    font-size: 10pt;
    line-height: 1.4;
  }
  .skip-link, nav.top-nav { display: none; }
  header.hero {
    background: #ffffff;
    padding: 0 0 12px;
    border-bottom: 2px solid var(--accent-strong);
  }
  h1 { font-size: 22pt; }
  h2 { font-size: 14pt; margin-top: 16px; padding-top: 8px; break-after: avoid; page-break-after: avoid; }
  h3 { font-size: 11pt; margin-top: 12px; break-after: avoid; page-break-after: avoid; }
  main { max-width: none; padding: 10px 0 0; }
  p, li { widows: 3; orphans: 3; }
  blockquote.callout, .math-block, figure.retro-figure, pre {
    break-inside: avoid;
    page-break-inside: avoid;
  }
  .table-wrap { overflow: visible; border: 0; }
  table.data-table { font-size: 8pt; line-height: 1.3; }
  table.phase-table { font-size: 7pt; line-height: 1.25; }
  table.data-table tr { break-inside: avoid; page-break-inside: avoid; }
  table.data-table thead { display: table-header-group; }
  figure.retro-figure { padding: 6px; }
  svg.retro-svg { max-height: 135mm; width: auto; margin: 0 auto; }
  a { color: var(--accent-strong); text-decoration: none; }
  footer.site-footer { background: #ffffff; padding: 12px 0 0; font-size: 8pt; }
}
""".strip()


def build_html_document(md_text: str) -> str:
    body_html, toc = convert_markdown_to_html_body(md_text)
    nav_items = "\n".join(
        f'      <li><a href="#{hid}">{html.escape(label)}</a></li>'
        for hid, label in toc
    )
    pin_short = PIN_SHA[:8]
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "  <title>One Hundred Phases in the Arithmetic of Normality</title>\n"
        '  <meta name="description" content="Curated standalone public retrospective of Phases 1 through 100 of the Arithmetic Digit Distributions programme, dated 30 December 2026.">\n'
        f"  <style>\n{CSS}\n  </style>\n"
        "</head>\n"
        "<body>\n"
        '  <a class="skip-link" href="#main-content">Skip to main content</a>\n'
        '  <header class="hero">\n'
        '    <div class="wrap">\n'
        '      <p class="kicker">Arithmetic Digit Distributions · Centennial Retrospective</p>\n'
        "      <h1>One Hundred Phases in the Arithmetic of Normality</h1>\n"
        '      <p class="subtitle">Curated standalone public retrospective · Dated 30 December 2026 · '
        f'Pinned baseline commit <code>{pin_short}</code> (through Phase 99; Phase 100 final freeze counts live in '
        f'<a href="{REPO_URL}/blob/{PIN_SHA}/notes/phase100/Results.md" rel="noopener noreferrer">notes/phase100/Results.md</a>).</p>\n'
        "    </div>\n"
        "  </header>\n"
        '  <nav class="top-nav" aria-label="Retrospective sections">\n'
        "    <ul>\n"
        f"{nav_items}\n"
        "    </ul>\n"
        "  </nav>\n"
        '  <main id="main-content">\n'
        f"{body_html}\n"
        "  </main>\n"
        '  <footer class="site-footer">\n'
        '    <div class="wrap">\n'
        "      <p><strong>One Hundred Phases in the Arithmetic of Normality</strong> · "
        f'Source: <a href="{REPO_URL}/blob/{PIN_SHA}/docs/retrospective/retrospective-100.md" rel="noopener noreferrer">docs/retrospective/retrospective-100.md</a> · '
        f'Baseline pin: <code>{PIN_SHA}</code> · Dated 30 December 2026.</p>\n'
        "      <p>Standing disclaimers: finite checks cover tested inputs only; Lean 4 kernel checking and cross-model review are not independent human peer review; AI Track screening is not peer review.</p>\n"
        "    </div>\n"
        "  </footer>\n"
        "</body>\n"
        "</html>\n"
    )


def find_browser_exe() -> str:
    candidates = [
        "chrome",
        "google-chrome",
        "chromium",
        "chromium-browser",
        "msedge",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for cand in candidates:
        found = shutil.which(cand)
        if found:
            return found
        if pathlib.Path(cand).is_file():
            return cand
    raise RuntimeError("No headless Chrome/Chromium/Edge binary found for PDF rendering.")


def count_pdf_pages(pdf_bytes: bytes) -> int:
    # Count PDF page objects (/Type /Page not followed by 's' for /Pages).
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", pdf_bytes))


def render_pdf(html_text: str) -> bytes:
    exe = find_browser_exe()
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = pathlib.Path(tmpdir)
        in_html = tmp / "retrospective.html"
        out_pdf = tmp / "retrospective-100.pdf"
        in_html.write_text(html_text, encoding="utf-8", newline="\n")
        cmd = [
            exe,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={out_pdf}",
            in_html.as_uri(),
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        data = out_pdf.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise ValueError("Generated file is not a valid PDF.")
    if b"file:" in data.lower():
        raise ValueError("Generated PDF contains forbidden local file: links.")
    return data


def compute_live_stats() -> dict[str, int]:
    status_counts: dict[str, int] = {}
    total_reg = 0
    for path in sorted((ROOT / "docs" / "registry").glob("[A-Z][A-Z].toml")):
        for row in tomllib.loads(path.read_text(encoding="utf-8")).get("result", []):
            total_reg += 1
            st = row["status"]
            status_counts[st] = status_counts.get(st, 0) + 1
    barriers = load_toml("docs/atlas/barriers.toml")["barrier"]
    decls = json.loads((ROOT / "docs" / "data" / "declarations.json").read_text(encoding="utf-8"))
    units = load_toml("docs/data/lean-units.toml")["unit"]
    bc = load_toml("docs/benchmarks/classical-constants.toml")["constant"]
    bf = load_toml("docs/benchmarks/arithmetic-families.toml")["family"]
    eop = load_toml("docs/benchmarks/open-problems.toml")["problem"]
    ob = load_toml("docs/benchmarks/occurrence-benchmarks.toml")["occurrence"]
    return {
        "total_reg": total_reg,
        "lean": status_counts.get("lean", 0),
        "lean_paper": status_counts.get("lean+paper", 0),
        "paper": status_counts.get("paper", 0),
        "computation": status_counts.get("computation", 0),
        "barriers": len(barriers),
        "decls": len(decls),
        "units": len(units),
        "modules": sum(len(u["modules"]) for u in units),
        "bc": len(bc),
        "bf": len(bf),
        "eop": len(eop),
        "ob": len(ob),
    }


def check_no_floats_in_script(script_path: pathlib.Path) -> list[str]:
    problems: list[str] = []
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            problems.append(f"Float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            problems.append(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            # Allow pathlib Path / str division; flag numeric literal division.
            if isinstance(node.left, ast.Constant) and isinstance(node.left.value, int):
                problems.append(f"True-division / on integer at line {node.lineno}")
    return problems


def run_checks() -> list[str]:
    problems: list[str] = []

    # 1. No floats in builder script itself.
    problems.extend(check_no_floats_in_script(pathlib.Path(__file__).resolve()))

    # 2. Verify owned text files exist and contain zero CR bytes.
    text_files = [MD_PATH, HTML_PATH, README_PATH, GITATTR_NOTES, GITATTR_DOCS, pathlib.Path(__file__).resolve()]
    for tf in text_files:
        if not tf.is_file():
            problems.append(f"Missing expected file: {tf.relative_to(ROOT).as_posix()}")
            continue
        raw = tf.read_bytes()
        if b"\r" in raw:
            problems.append(f"CR byte found in {tf.relative_to(ROOT).as_posix()}")
        txt = raw.decode("utf-8")
        if tf != pathlib.Path(__file__).resolve():
            for pat in FORBIDDEN_PATTERNS:
                if pat in txt:
                    problems.append(f"Forbidden pattern {pat!r} found in {tf.relative_to(ROOT).as_posix()}")

    if not MD_PATH.is_file():
        return problems

    md_text = MD_PATH.read_text(encoding="utf-8")

    # 3. Verify live repository counts match scorecard statements in Markdown.
    stats = compute_live_stats()
    expected_snippets = [
        f"**{stats['total_reg']:,}**",
        f"`{stats['lean']}` `Kernel-verified`",
        f"`{stats['lean_paper']}` `Lean-supported paper proof`",
        f"`{stats['paper']}` `Paper proof`",
        f"`{stats['computation']}` `Finite certificate`",
        f"**{stats['barriers']}**",
        f"**{stats['decls']:,}**",
        f"**{stats['modules']}** Lean modules",
        f"**{stats['units']}** acyclic build units",
        f"**{stats['bc']}** (`BC-01`–`BC-50`)",
        f"**{stats['bf']}** (`BF-01`–`BF-27`)",
        f"**{stats['eop']}** EOP · **{stats['ob']}** OB",
        "30 December 2026",
        PIN_SHA,
    ]
    for snip in expected_snippets:
        if snip not in md_text:
            problems.append(f"Scorecard missing verified count snippet: {snip}")

    # 4. Verify programmatic phase index matches docs/data/phases.toml + Phase 100.
    if BEGIN_PHASE_INDEX not in md_text or END_PHASE_INDEX not in md_text:
        problems.append("Missing phase index markers in retrospective-100.md")
    else:
        actual_index = md_text.split(BEGIN_PHASE_INDEX, 1)[1].split(END_PHASE_INDEX, 1)[0].strip()
        expected_index = build_phase_index_markdown().strip()
        if actual_index != expected_index:
            problems.append("Phase index in retrospective-100.md is stale; run --sync-index")
        # Confirm every slot 1..100 appears.
        for num in range(1, 101):
            if f"| {num} |" not in actual_index:
                problems.append(f"Phase index missing numbered slot {num}")

    # 5. Verify all Markdown links (internal anchors + relative files) and embedded figures.
    heading_ids = {
        slugify_heading(m.group(2).strip())
        for m in re.finditer(r"^(#{1,4})\s+(.*)$", md_text, re.MULTILINE)
    }
    figures_meta = {
        item["slug"]: item
        for item in json.loads((ROOT / "assets" / "figures" / "figures.json").read_text(encoding="utf-8"))
    }
    for m in re.finditer(r"(!?)\[([^\]]+)\]\(([^)]+)\)", md_text):
        is_img, _label, href = m.group(1), m.group(2), m.group(3)
        if href.startswith("#"):
            if href[1:] not in heading_ids:
                problems.append(f"Broken internal anchor link: {href}")
        elif not href.startswith(("http://", "https://")):
            path_part = href.partition("#")[0]
            target = (MD_PATH.parent / path_part).resolve()
            if not target.is_file():
                problems.append(f"Broken relative file link in Markdown: {href}")
            if is_img == "!":
                slug = target.name.removesuffix("-light.svg")
                if slug not in figures_meta:
                    problems.append(f"Embedded figure not listed in assets/figures/figures.json: {slug}")

    # 6. Verify HTML matches freshly built deterministic output byte-for-byte + accessibility checks.
    expected_html = build_html_document(md_text)
    if not HTML_PATH.is_file():
        problems.append("Missing docs/retrospective/index.html")
    else:
        actual_html = HTML_PATH.read_text(encoding="utf-8")
        if actual_html != expected_html:
            problems.append("docs/retrospective/index.html is stale; re-run build_retrospective.py")
        if len(actual_html.encode("utf-8")) > WEIGHT_LIMIT:
            problems.append(
                f"index.html exceeds WEIGHT_LIMIT ({len(actual_html.encode('utf-8'))} > {WEIGHT_LIMIT})"
            )
        for req in (
            "<!doctype html>",
            '<html lang="en">',
            '<meta name="viewport"',
            'href="#main-content"',
            "<header",
            "<nav ",
            '<main id="main-content">',
            "<footer",
        ):
            if req not in actual_html:
                problems.append(f"index.html missing required accessibility element: {req}")
        if "<script" in actual_html.lower():
            problems.append("index.html must not contain <script> tags (must work with JS off)")
        # Check zero external CDN dependencies (no external link/script/img/font src).
        if re.search(r'<link\b[^>]*href="https?://', actual_html):
            problems.append("index.html contains external stylesheet/CDN link")
        # Check unique HTML IDs.
        ids = re.findall(r'\bid="([^"]+)"', actual_html)
        seen: set[str] = set()
        dups: list[str] = []
        for ident in ids:
            if ident in seen and ident not in dups:
                dups.append(ident)
            seen.add(ident)
        if dups:
            problems.append(f"Duplicate HTML ids in index.html: {dups[:10]}")
        # Check zero raw TeX commands outside <code>/<pre>, and zero leaked ```math inside <code>.
        stripped_code = re.sub(r"<(?:code|pre|style)\b[^>]*>.*?</(?:code|pre|style)>", "", actual_html, flags=re.DOTALL)
        for bad_tex in (r"\frac", r"\sum", r"\sup", r"\inf", r"\left", r"\right", r"\mathbb", r"\varepsilon", "$$"):
            if bad_tex in stripped_code:
                problems.append(f"Raw TeX marker {bad_tex!r} leaked into visible HTML")
        if "```math" in actual_html or "math \\lim_" in actual_html:
            problems.append("Unrendered fenced math block leaked into index.html")
        # Check every Markdown table has consistent column counts across all rows.
        md_lines = md_text.splitlines()
        ti = 0
        while ti < len(md_lines):
            if md_lines[ti].strip().startswith("|") and ti + 1 < len(md_lines) and re.match(r"^\|[\s:\-|]+\|$", md_lines[ti + 1].strip()):
                ncols = len(split_md_row(md_lines[ti]))
                ti += 2
                while ti < len(md_lines) and md_lines[ti].strip().startswith("|"):
                    rc = len(split_md_row(md_lines[ti]))
                    if rc != ncols:
                        problems.append(f"Markdown table column mismatch at line {ti + 1}: got {rc}, expected {ncols}")
                    ti += 1
            else:
                ti += 1

    # 7. Verify PDF exists, is valid, has positive page count, and zero local/private leaks.
    if not PDF_PATH.is_file():
        problems.append("Missing docs/retrospective/retrospective-100.pdf")
    else:
        pdf_bytes = PDF_PATH.read_bytes()
        if not pdf_bytes.startswith(b"%PDF-"):
            problems.append("retrospective-100.pdf does not start with %PDF-")
        if b"%%EOF" not in pdf_bytes[-1024:]:
            problems.append("retrospective-100.pdf missing %%EOF trailer")
        pages = count_pdf_pages(pdf_bytes)
        if pages < 1:
            problems.append("retrospective-100.pdf has zero detected pages")
        lower_pdf = pdf_bytes.lower()
        if b"file:" in lower_pdf:
            problems.append("retrospective-100.pdf contains forbidden file: link")
        for pat in FORBIDDEN_PATTERNS:
            if pat.encode("utf-8") in pdf_bytes:
                problems.append(f"Forbidden pattern {pat!r} found in retrospective-100.pdf")

    return problems


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sync-index", action="store_true", help="Refresh the Phase 1-100 index in retrospective-100.md")
    ap.add_argument("--pdf", action="store_true", help="Render docs/retrospective/retrospective-100.pdf via headless Chrome/Edge")
    ap.add_argument("--check", action="store_true", help="Run all strict verification checks")
    args = ap.parse_args()

    if args.check:
        problems = run_checks()
        if problems:
            for item in problems:
                print(f"FAIL: {item}", file=sys.stderr)
            return 1
        pdf_pages = count_pdf_pages(PDF_PATH.read_bytes())
        html_size = len(HTML_PATH.read_bytes())
        print(
            f"PASS: retrospective verified (pin={PIN_SHA[:8]}, html={html_size} B, "
            f"pdf_pages={pdf_pages}, md_sha256={sha256_file(MD_PATH)[:12]}, "
            f"html_sha256={sha256_file(HTML_PATH)[:12]}, pdf_sha256={sha256_file(PDF_PATH)[:12]})"
        )
        return 0

    if args.sync_index:
        changed = sync_phase_index_in_markdown()
        print(f"phase index {'updated' if changed else 'unchanged'} in {MD_PATH.relative_to(ROOT).as_posix()}")

    md_text = MD_PATH.read_text(encoding="utf-8")
    html_text = build_html_document(md_text)
    HTML_PATH.write_text(html_text, encoding="utf-8", newline="\n")
    print(f"wrote {HTML_PATH.relative_to(ROOT).as_posix()} ({len(html_text.encode('utf-8'))} bytes)")

    if args.pdf:
        pdf_bytes = render_pdf(html_text)
        PDF_PATH.write_bytes(pdf_bytes)
        pages = count_pdf_pages(pdf_bytes)
        print(f"wrote {PDF_PATH.relative_to(ROOT).as_posix()} ({len(pdf_bytes)} bytes, {pages} pages)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
