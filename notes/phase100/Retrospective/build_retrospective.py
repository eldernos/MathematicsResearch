#!/usr/bin/env python3
"""Deterministic builder and verifier for the Phase 100 centennial retrospective.

Generates and checks:
  - Phase 1-100 navigation index inside docs/retrospective/retrospective-100.md
  - Self-contained accessible HTML5 at docs/retrospective/index.html
  - Print-quality PDF with outline bookmarks and freshness stamp at
    docs/retrospective/retrospective-100.pdf (headless Chrome/Edge + stdlib PDF update)

Stdlib only, zero floating-point arithmetic, runnable under `python3 -I -B` and
`python3 -I -B -O`.
"""
from __future__ import annotations

import argparse
import ast
import collections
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
import zlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
MD_PATH = ROOT / "docs" / "retrospective" / "retrospective-100.md"
HTML_PATH = ROOT / "docs" / "retrospective" / "index.html"
PDF_PATH = ROOT / "docs" / "retrospective" / "retrospective-100.pdf"
README_PATH = ROOT / "notes" / "phase100" / "Retrospective" / "README.md"
GITATTR_NOTES = ROOT / "notes" / "phase100" / "Retrospective" / ".gitattributes"
GITATTR_DOCS = ROOT / "docs" / "retrospective" / ".gitattributes"

# Frozen Phase 99 closing / Phase 100 opening inventory baseline.
BASELINE_PIN_SHA = "e974bf7a27416ba63e4e3ad98462f9352af0c045"
# Dated Phase 100 wiring, replay manifest, and audit decisions.
PHASE100_SNAPSHOT_SHA = "0bcb55957aae69603ea3903680ade8a6c4da7f21"
# Reachable pre-lock snapshot containing the repaired editions and their source evidence.
LINK_PIN_SHA = "cce0a6d6a00d392f29cc264eb0d5658a99b93be9"
REPO_URL = "https://github.com/eldernos/MathematicsResearch"
WEIGHT_LIMIT = 512 * 1024

BEGIN_PHASE_INDEX = "<!-- BEGIN PHASE INDEX -->"
END_PHASE_INDEX = "<!-- END PHASE INDEX -->"

# Constructed from fragments so this script itself never embeds literal private paths/names.
FORBIDDEN_PATTERN_PARTS = (
    ("Research", "-", "Dispatch", "-", "100"),
    ("phase99", "-", "publication", "-", "prep"),
    ("phase100", "-", "publication", "-", "prep"),
    ("POST", "-", "100", "-", "PUBLICATION", "-", "DISPATCH"),
    ("START", "-", "HERE", ".html"),
    ("E3", "-", "architecture"),
    ("C:", "\\", "Users", "\\"),
    ("C:", "/", "Users", "/"),
    ("/home", "/"),
    ("file:", "//", "/"),
)
FORBIDDEN_PATTERNS = tuple("".join(parts) for parts in FORBIDDEN_PATTERN_PARTS)

# Operational files that discuss held private work must not be linked from public deliverables.
PUBLIC_DISALLOWED_TARGETS = (
    "docs/phase100-dispatch.md",
    "notes/phase100/Results.md",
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
        r"b^i \sqrt{2} = M_i + 2 \sqrt{2} \sum_{r=0}^{(i-1)/2} "
        r"\binom{i}{r} v^{-k(i - 2r)}, \qquad M_i \in \mathbb{Z},"
    ): (
        "b^i √2 = M_i + 2 √2 ∑_{r = 0}^{(i − 1)/2} C(i, r) v^{−k(i − 2r)}, with M_i ∈ ℤ",
        '<i>b</i><sup><i>i</i></sup>√2 = <i>M</i><sub><i>i</i></sub> + 2√2 '
        '∑<sub><i>r</i>=0</sub><sup>(<i>i</i>−1)/2</sup> '
        '<span class="paren">(</span><span class="binom">'
        '<span class="top"><i>i</i></span><span class="bot"><i>r</i></span>'
        '</span><span class="paren">)</span> '
        '<i>v</i><sup>−<i>k</i>(<i>i</i> − 2<i>r</i>)</sup>, &emsp; <i>M</i><sub><i>i</i></sub> ∈ ℤ,',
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
        if ch.isascii() and ch.isalnum():
            out.append(ch)
        elif ch in (" ", "-", "–", "—", "·"):
            out.append("-")
    slug = re.sub(r"-+", "-", "".join(out)).strip("-")
    return slug


def load_pinned_toml(rev: str, rel: str) -> dict:
    return tomllib.loads(git_read_blob(rev, rel).decode("utf-8"))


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
    phases = load_pinned_toml(BASELINE_PIN_SHA, "docs/data/phases.toml")["phase"]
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
            if git_blob_exists(BASELINE_PIN_SHA, f"{first_folder}/README.md"):
                links.append(f"[notes](../../{first_folder}/README.md)")
            elif git_blob_exists(BASELINE_PIN_SHA, f"{first_folder}/Results.md"):
                links.append(f"[results](../../{first_folder}/Results.md)")
            else:
                links.append(f"`{first_folder}`")
        # The Phase 46 review and notes provide public chronology references.
        if receipts and num != 46:
            links.append(f"[receipt](../../{receipts[0]})")
        link_str = " · ".join(links) if links else "—"
        summary = shorten_headline(p.get("headline", ""))
        if num == 99:
            summary = shorten_headline(p["headline"].replace("Lean 4 theorems", "indexed Lean declarations"))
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

    # Append Phase 100 public snapshot entry pointing strictly to public accounts.
    lines.append(
        f"| 100 | **100** *(Freeze phase; snapshot `{PHASE100_SNAPSHOT_SHA[:8]}`, 30 December 2026)* "
        "| VIII · Formal closure & freeze | 2 | — | "
        "[SteeringClosure](../../notes/phase100/SteeringClosure/README.md) · "
        "[QuadraticSize](../../notes/phase100/QuadraticSize/README.md) · "
        "[Replay coverage](../../notes/phase100/OwnerReplay/manifest.json) · "
        "[Evidence audit](../../notes/phase100/Coverage/README.md) — "
        "Two new Lean modules close changing-base steering and base-size estimates. The replay selects "
        "48 headlines and four controls. All 97 historical evidence audit decisions are recorded. |"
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
    url = f"{REPO_URL}/blob/{LINK_PIN_SHA}/{rel}"
    if sep:
        url = f"{url}#{frag}"
    return url


def namespace_svg(svg_text: str, prefix: str) -> str:
    ids = re.findall(r'\bid="([^"]+)"', svg_text)
    out = svg_text.strip()
    for old_id in dict.fromkeys(ids):
        new_id = f"{prefix}-{old_id}"
        out = out.replace(f'id="{old_id}"', f'id="{new_id}"')
        out = out.replace(f"url(#{old_id})", f"url(#{new_id})")
        out = out.replace(f'href="#{old_id}"', f'href="#{new_id}"')

    def repl_aria(m: re.Match) -> str:
        tokens = m.group(1).split()
        mapped = " ".join(f"{prefix}-{tok}" if tok in ids else tok for tok in tokens)
        return f'aria-labelledby="{mapped}"'

    out = re.sub(r'aria-labelledby="([^"]+)"', repl_aria, out)
    out = re.sub(r"<svg\b([^>]*?)>", lambda m: clean_svg_tag(m.group(1)), out, count=1)
    return out


def clean_svg_tag(attrs: str) -> str:
    cleaned = re.sub(r'\s+(?:width|height)="[^"]*"', "", attrs)
    return f'<svg{cleaned} class="retro-svg">'


def render_inline(text: str) -> str:
    tokens: list[str] = []

    def stash(html_piece: str) -> str:
        idx = len(tokens)
        tokens.append(html_piece)
        return f"\x00T{idx}\x00"

    def repl_code(m: re.Match) -> str:
        return stash(f"<code>{html.escape(m.group(1))}</code>")

    s = re.sub(r"`([^`]+)`", repl_code, text)

    def repl_link(m: re.Match) -> str:
        label_html = render_inline(m.group(1))
        href = resolve_md_href(m.group(2))
        extra = ""
        if href.startswith("https://"):
            extra = ' rel="noopener noreferrer"'
        return stash(f'<a href="{html.escape(href, quote=True)}"{extra}>{label_html}</a>')

    s = re.sub(r"\[([^\[\]]+)\]\(([^)]+)\)", repl_link, s)

    for tag in ("sub", "sup"):
        s = re.sub(rf"<{tag}>", lambda _m, t=tag: stash(f"<{t}>"), s)
        s = re.sub(rf"</{tag}>", lambda _m, t=tag: stash(f"</{t}>"), s)

    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*(?!\*)", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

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


def table_region_label(headers: list[str], current_h2: str, current_h3: str, used: set[str]) -> str:
    first = headers[0] if headers else ""
    if first.startswith("Inventory Dimension"):
        base = "One-Page Baseline Inventory Scorecard"
    elif first.startswith("Key & Constant"):
        base = "Named-Constant Benchmark Roster Table (BC-01–BC-50)"
    elif first.startswith("Class / Witness"):
        base = "Constructed-Witness and Metric-Results Table"
    elif first == "Build Unit":
        base = "Seven-Unit Lean 4 Proof Architecture Table"
    elif first == "Slot":
        base = "Complete Phase 1–100 Navigation Index Table"
    else:
        heading = current_h3 or current_h2 or "Summary"
        base = f"{heading} table"
    label = base
    suffix = 2
    while label in used:
        label = f"{base} ({suffix})"
        suffix += 1
    used.add(label)
    return label


def convert_markdown_to_html_body(
    md_text: str,
) -> tuple[str, list[tuple[str, str]], list[tuple[str, str]]]:
    lines = md_text.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    fig_toc: list[tuple[str, str]] = []
    used_table_labels: set[str] = set()
    i = 0
    n = len(lines)
    fig_counter = 0
    in_section = False
    current_h2 = ""
    current_h3 = ""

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
            plain_title = re.sub(r"<[^>]+>", "", title_html)
            if level == 1:
                i += 1
                continue
            if level == 2:
                close_section()
                current_h2 = plain_title
                current_h3 = ""
                toc.append((hid, plain_title))
                out.append(f'<section id="{hid}" aria-labelledby="{hid}-h">')
                out.append(f'<h2 id="{hid}-h">{title_html}</h2>')
                in_section = True
            else:
                if level == 3:
                    current_h3 = plain_title
                    if plain_title.startswith("Figure "):
                        fig_toc.append((hid, plain_title))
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

        # Embedded figure ![alt](path) — pull immediate Ordinary-language caption into <figcaption>
        # so the figure and its explanatory prose stay together on the same print page.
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
            i += 1

            # Check whether the next non-blank line is the Ordinary-language caption bullet.
            j = i
            while j < n and not lines[j].strip():
                j += 1
            inline_caption_html = ""
            if j < n and lines[j].strip().startswith("- **Ordinary-language caption:**"):
                cap_raw = lines[j].strip()[len("- **Ordinary-language caption:**") :].strip()
                j += 1
                cap_parts = [cap_raw]
                while j < n and lines[j].startswith("  ") and lines[j].strip() and not lines[j].strip().startswith("- "):
                    cap_parts.append(lines[j].strip())
                    j += 1
                inline_caption_html = render_inline(" ".join(cap_parts))
                i = j

            out.append('<figure class="retro-figure">')
            out.append(f'<div class="svg-frame">{svg_inlined}</div>')
            cap_prefix = (
                f"<strong>{html.escape(alt_text)}</strong> "
                f'(<a href="{REPO_URL}/blob/{LINK_PIN_SHA}/{rel_svg}" rel="noopener noreferrer">SVG source</a>)'
            )
            if inline_caption_html:
                out.append(f"<figcaption><p class=\"fig-title\">{cap_prefix}</p><p class=\"fig-explain\">{inline_caption_html}</p></figcaption>")
            else:
                out.append(f"<figcaption>{cap_prefix}</figcaption>")
            out.append("</figure>")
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
            region_label = table_region_label(headers, current_h2, current_h3, used_table_labels)
            out.append(
                f'<div class="table-wrap" role="region" tabindex="0" '
                f'aria-label="{html.escape(region_label, quote=True)}">'
            )
            out.append(f"<table{t_cls}><thead><tr>")
            for idx, hcell in enumerate(headers):
                al = aligns[idx] if idx < len(aligns) else "left"
                cls = ' class="num"' if al == "right" else ""
                out.append(f'<th scope="col"{cls}>{render_inline(hcell)}</th>')
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>")
                for idx, cell in enumerate(r):
                    al = aligns[idx] if idx < len(aligns) else "left"
                    cls = ' class="num"' if al == "right" else ""
                    out.append(f"<td{cls}>{render_inline(cell)}</td>")
                out.append("</tr>")
            out.append("</tbody></table></div>")
            continue

        # Unordered list (may contain indented math blocks)
        if re.match(r"^-\s+", stripped):
            is_fig_meta = stripped.startswith("- **Conventions & provenance:**")
            ul_cls = ' class="figure-meta"' if is_fig_meta else ""
            out.append(f"<ul{ul_cls}>")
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
        if len(out) == 0 and para.startswith("*A curated standalone retrospective"):
            continue
        if para.startswith("*End of curated standalone retrospective"):
            continue
        out.append(f"<p>{render_inline(para)}</p>")

    close_section()
    return "\n".join(out), toc, fig_toc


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
.skip {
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
.skip:focus {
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
  margin: 0 0 8px;
  color: var(--muted);
  font-size: 16px;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
}
.editions {
  margin: 0;
  color: var(--muted);
  font-size: 14px;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
}
.subtitle code, .editions code { font-size: 14px; }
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
nav.print-toc {
  display: none;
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
.frac, .binom {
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
.binom .top, .binom .bot {
  padding: 0 2px;
  font-size: 15px;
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
  margin: 20px 0 12px;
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
  font: 14px/1.48 system-ui, -apple-system, "Segoe UI", sans-serif;
  color: var(--muted);
}
figure.retro-figure figcaption p.fig-title {
  margin: 0 0 6px;
  color: var(--ink);
}
figure.retro-figure figcaption p.fig-explain {
  margin: 0;
  color: var(--ink);
}
ul.figure-meta {
  font-size: 15px;
  color: var(--muted);
  margin-top: 8px;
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
  .frac .num, .frac .den, .binom .top, .binom .bot { font-size: 13px; }
  figure.retro-figure { padding: 6px; }
  table.data-table { font-size: 12px; }
  table.data-table th, table.data-table td { padding: 6px 6px; }
  footer.site-footer { padding: 16px 12px; }
}
@page {
  size: letter;
  margin: 15mm 14mm 18mm 14mm;
  @bottom-left {
    content: "One Hundred Phases in the Arithmetic of Normality · 30 December 2026";
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    font-size: 7.5pt;
    color: #3d515c;
  }
  @bottom-right {
    content: "Page " counter(page) " of " counter(pages);
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    font-size: 7.5pt;
    color: #3d515c;
  }
}
@page :first {
  @bottom-left { content: none; }
}
@media print {
  .screen-editions { display: none; }
  body {
    background: #ffffff;
    font-family: Cambria, Georgia, serif;
    font-size: 10pt;
    line-height: 1.4;
  }
  .skip, nav.top-nav { display: none; }
  nav.print-toc {
    display: block;
    margin: 10px 0 14px;
    padding: 8px 12px;
    background: #f4f8f7;
    border: 1px solid #b8cac6;
    border-left: 3px solid #0f4c48;
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    font-size: 8.5pt;
    line-height: 1.38;
    break-inside: avoid;
    page-break-inside: avoid;
  }
  nav.print-toc h2 {
    border: 0;
    padding: 0;
    margin: 0 0 5px;
    font-size: 9.5pt;
    color: #0f4c48;
  }
  nav.print-toc ul {
    list-style: none;
    margin: 0;
    padding: 0;
    columns: 2;
    column-gap: 16px;
  }
  nav.print-toc li {
    margin: 0 0 2px;
    break-inside: avoid;
  }
  nav.print-toc .toc-figs {
    margin-top: 6px;
    padding-top: 5px;
    border-top: 1px solid #b8cac6;
    font-size: 7.5pt;
  }
  header.hero {
    background: #ffffff;
    padding: 0 0 10px;
    border-bottom: 2px solid var(--accent-strong);
  }
  h1 { font-size: 21pt; }
  h2 { font-size: 13.5pt; margin-top: 14px; padding-top: 8px; break-after: avoid; page-break-after: avoid; }
  h3 { font-size: 10.5pt; margin-top: 10px; break-after: avoid; page-break-after: avoid; }
  main { max-width: none; padding: 8px 0 0; }
  p, li { widows: 3; orphans: 3; }
  p { margin-bottom: 11px; }
  li { margin-bottom: 6px; }
  blockquote.callout, .math-block, figure.retro-figure, pre {
    break-inside: avoid;
    page-break-inside: avoid;
  }
  .table-wrap { overflow: visible; border: 0; }
  table.data-table { font-size: 8pt; line-height: 1.3; }
  table.phase-table { font-size: 7pt; line-height: 1.25; }
  table.data-table tr { break-inside: avoid; page-break-inside: avoid; }
  table.data-table thead { display: table-header-group; }
  figure.retro-figure { padding: 6px 8px; margin: 8px 0 8px; }
  svg.retro-svg { max-height: 105mm; width: auto; max-width: 100%; margin: 0 auto; }
  figure.retro-figure figcaption { margin-top: 6px; font-size: 8.5pt; line-height: 1.34; }
  figure.retro-figure figcaption p.fig-title { margin: 0 0 3px; }
  ul.figure-meta { font-size: 8pt; line-height: 1.3; margin: 4px 0 10px; }
  a { color: var(--accent-strong); text-decoration: none; }
  footer.site-footer { display: none; }
}
""".strip()


def build_html_document(
    md_text: str,
) -> tuple[str, list[tuple[str, str]], list[tuple[str, str]]]:
    body_html, toc, fig_toc = convert_markdown_to_html_body(md_text)
    nav_items = "\n".join(
        f'      <li><a href="#{hid}">{html.escape(label)}</a></li>'
        for hid, label in toc
    )
    print_sec_items = "\n".join(
        f'        <li><a href="#{hid}">{html.escape(label)}</a></li>'
        for hid, label in toc
    )
    print_fig_links = " · ".join(
        f'<a href="#{hid}">{html.escape(label.split(":", 1)[0])}</a>'
        for hid, label in fig_toc
    )
    base_short = BASELINE_PIN_SHA[:8]
    link_short = LINK_PIN_SHA[:8]
    md_sha_short = hashlib.sha256(md_text.encode("utf-8")).hexdigest()[:12]
    doc = (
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
        '  <a class="skip" href="#main-content">Skip to main content</a>\n'
        '  <header class="hero">\n'
        '    <div class="wrap">\n'
        '      <p class="kicker">Arithmetic Digit Distributions · Centennial Retrospective</p>\n'
        "      <h1>One Hundred Phases in the Arithmetic of Normality</h1>\n"
        '      <p class="subtitle">Curated standalone public retrospective · Dated 30 December 2026 · '
        f'Opening inventory baseline <code>{base_short}</code> (through Phase 99, prior to final integrated Phase 100 registration) · '
        f'Linked public source snapshot <code>{link_short}</code> (including unconditional Phase 100 Lean closures '
        f'<a href="{REPO_URL}/blob/{LINK_PIN_SHA}/notes/phase100/SteeringClosure/README.md" rel="noopener noreferrer">SteeringClosure</a> and '
        f'<a href="{REPO_URL}/blob/{LINK_PIN_SHA}/notes/phase100/QuadraticSize/README.md" rel="noopener noreferrer">QuadraticSize</a>).</p>\n'
        '      <p class="editions"><span class="screen-editions">'
        '<a href="retrospective-100.md">Markdown source</a> · '
        '<a href="retrospective-100.pdf">Print PDF</a> · </span>'
        f'<a href="{REPO_URL}/tree/{LINK_PIN_SHA}/docs/retrospective" rel="noopener noreferrer">Edition archive on GitHub</a> · '
        f'<a href="{REPO_URL}/blob/{LINK_PIN_SHA}/notes/phase100/Retrospective/README.md" rel="noopener noreferrer">Build &amp; verification guide</a>.</p>\n'
        "    </div>\n"
        "  </header>\n"
        '  <nav class="top-nav" aria-label="Retrospective sections">\n'
        "    <ul>\n"
        f"{nav_items}\n"
        "    </ul>\n"
        "  </nav>\n"
        '  <main id="main-content">\n'
        '    <nav class="print-toc" aria-label="Print contents">\n'
        "      <h2>Contents &amp; Print Navigation</h2>\n"
        "      <ul>\n"
        f"{print_sec_items}\n"
        "      </ul>\n"
        f'      <p class="toc-figs"><strong>Selected Figures:</strong> {print_fig_links}</p>\n'
        "    </nav>\n"
        f"{body_html}\n"
        "  </main>\n"
        '  <footer class="site-footer">\n'
        '    <div class="wrap">\n'
        "      <p><strong>One Hundred Phases in the Arithmetic of Normality</strong> · "
        '<span class="screen-editions"><a href="retrospective-100.md">Markdown source</a> · '
        '<a href="retrospective-100.pdf">Print PDF</a> · </span>'
        f'Opening baseline: <code>{BASELINE_PIN_SHA}</code> · Source snapshot: <code>{LINK_PIN_SHA}</code> · '
        f'Source SHA-256 prefix: <code>{md_sha_short}</code> · Dated 30 December 2026.</p>\n'
        "      <p>Standing disclaimers: finite checks cover tested inputs only; Lean 4 kernel checking and cross-model review are not independent human peer review; AI Track screening is not peer review.</p>\n"
        "    </div>\n"
        "  </footer>\n"
        "</body>\n"
        "</html>\n"
    )
    return doc, toc, fig_toc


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
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", pdf_bytes))


def pdf_escape_string(text: str) -> bytes:
    # Encode as UTF-16BE with BOM when non-ASCII characters are present, else ASCII literal.
    if all(32 <= ord(ch) <= 126 for ch in text):
        escaped = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        return b"(" + escaped.encode("ascii") + b")"
    raw = b"\xfe\xff" + text.encode("utf-16-be")
    return b"<" + raw.hex().upper().encode("ascii") + b">"


def find_pdf_object_body(pdf_bytes: bytes, obj_num: int) -> bytes:
    pat = re.compile(rf"(?:^|[\r\n]){obj_num}\s+0\s+obj\b(.*?)\bendobj\b".encode("ascii"), re.DOTALL)
    matches = list(pat.finditer(pdf_bytes))
    if not matches:
        raise ValueError(f"Could not locate PDF object {obj_num} 0 obj")
    return matches[-1].group(1)


def parse_pdf_dests(pdf_bytes: bytes, root_body: bytes) -> dict[str, bytes]:
    m = re.search(rb"/Dests\s+(\d+)\s+0\s+R", root_body)
    if not m:
        return {}
    dests_body = find_pdf_object_body(pdf_bytes, int(m.group(1)))
    dests: dict[str, bytes] = {}
    for dm in re.finditer(rb"/([A-Za-z0-9._\-]+)\s*(\[[^\]]+\])", dests_body):
        dests[dm.group(1).decode("ascii")] = dm.group(2)
    return dests


def enrich_pdf_with_outlines_and_stamp(
    pdf_bytes: bytes,
    toc: list[tuple[str, str]],
    fig_toc: list[tuple[str, str]],
    md_sha256: str,
    html_sha256: str,
) -> bytes:
    # Locate the final PDF-1.4 trailer and startxref.
    sx_matches = list(re.finditer(rb"startxref\s+(\d+)\s+%%EOF", pdf_bytes))
    tr_matches = list(re.finditer(rb"trailer\s*<<(.*?)>>", pdf_bytes, re.DOTALL))
    if not sx_matches or not tr_matches:
        raise ValueError("Cannot attach PDF outline: unexpected trailer/startxref layout.")
    prev_xref = int(sx_matches[-1].group(1))
    trailer_dict = tr_matches[-1].group(1)

    m_size = re.search(rb"/Size\s+(\d+)", trailer_dict)
    m_root = re.search(rb"/Root\s+(\d+)\s+0\s+R", trailer_dict)
    m_info = re.search(rb"/Info\s+(\d+)\s+0\s+R", trailer_dict)
    if not (m_size and m_root and m_info):
        raise ValueError("Cannot attach PDF outline: missing /Size, /Root, or /Info in trailer.")

    orig_size = int(m_size.group(1))
    root_num = int(m_root.group(1))
    info_num = int(m_info.group(1))

    root_body = find_pdf_object_body(pdf_bytes, root_num)
    dests = parse_pdf_dests(pdf_bytes, root_body)
    sec_entries = [(hid, label, dests[hid]) for hid, label in toc if hid in dests]
    fig_entries = [(hid, label, dests[hid]) for hid, label in fig_toc if hid in dests]
    if len(sec_entries) != len(toc):
        missing = [hid for hid, _ in toc if hid not in dests]
        raise ValueError(f"Missing section destinations in Chrome PDF /Dests: {missing}")
    if len(fig_entries) != len(fig_toc):
        missing = [hid for hid, _ in fig_toc if hid not in dests]
        raise ValueError(f"Missing figure destinations in Chrome PDF /Dests: {missing}")

    next_id = orig_size
    outlines_id = next_id
    next_id += 1
    sec_ids = [next_id + idx for idx in range(len(sec_entries))]
    next_id += len(sec_entries)
    fig_ids = [next_id + idx for idx in range(len(fig_entries))]
    next_id += len(fig_entries)

    fig_parent_idx = -1
    for idx, (hid, _label, _dest) in enumerate(sec_entries):
        if hid.startswith("7-"):
            fig_parent_idx = idx
            break

    new_objects: list[tuple[int, bytes]] = []

    # 1. /Outlines root
    total_visible = len(sec_entries) + (len(fig_entries) if fig_parent_idx >= 0 else 0)
    outlines_body = (
        f"<</Type /Outlines /First {sec_ids[0]} 0 R /Last {sec_ids[-1]} 0 R "
        f"/Count {total_visible}>>"
    ).encode("ascii")
    new_objects.append((outlines_id, outlines_body))

    # 2. Top-level section outline items
    for idx, (_hid, label, dest_arr) in enumerate(sec_entries):
        oid = sec_ids[idx]
        parts = [b"<<", b"/Title ", pdf_escape_string(label), f" /Parent {outlines_id} 0 R".encode("ascii")]
        if idx > 0:
            parts.append(f" /Prev {sec_ids[idx - 1]} 0 R".encode("ascii"))
        if idx + 1 < len(sec_entries):
            parts.append(f" /Next {sec_ids[idx + 1]} 0 R".encode("ascii"))
        if idx == fig_parent_idx and fig_ids:
            parts.append(
                f" /First {fig_ids[0]} 0 R /Last {fig_ids[-1]} 0 R /Count {len(fig_ids)}".encode("ascii")
            )
        parts.extend([b" /Dest ", dest_arr, b">>"])
        new_objects.append((oid, b"".join(parts)))

    # 3. Child figure outline items under Section 7
    if fig_parent_idx >= 0 and fig_ids:
        parent_oid = sec_ids[fig_parent_idx]
        for idx, (_hid, label, dest_arr) in enumerate(fig_entries):
            oid = fig_ids[idx]
            parts = [b"<<", b"/Title ", pdf_escape_string(label), f" /Parent {parent_oid} 0 R".encode("ascii")]
            if idx > 0:
                parts.append(f" /Prev {fig_ids[idx - 1]} 0 R".encode("ascii"))
            if idx + 1 < len(fig_entries):
                parts.append(f" /Next {fig_ids[idx + 1]} 0 R".encode("ascii"))
            parts.extend([b" /Dest ", dest_arr, b">>"])
            new_objects.append((oid, b"".join(parts)))

    # 4. Updated /Root catalog (preserving all Chrome keys + adding /Outlines and /PageMode)
    root_inner = re.sub(rb"/Outlines\s+\d+\s+0\s+R", b"", root_body)
    root_inner = re.sub(rb"/PageMode\s+/[A-Za-z]+", b"", root_inner)
    close_idx = root_inner.rfind(b">>")
    if close_idx < 0:
        raise ValueError("Malformed /Root dictionary in PDF.")
    root_updated = (
        root_inner[:close_idx].strip()
        + f"\n/Outlines {outlines_id} 0 R\n/PageMode /UseOutlines\n>>".encode("ascii")
    )
    new_objects.append((root_num, root_updated))

    # 5. Updated /Info dictionary binding PDF cryptographically to MD & HTML SHA-256
    keywords = (
        f"retrospective-md-sha256={md_sha256}; "
        f"retrospective-html-sha256={html_sha256}; "
        f"baseline-pin={BASELINE_PIN_SHA}; "
        f"link-pin={LINK_PIN_SHA}"
    )
    info_updated = (
        b"<</Title "
        + pdf_escape_string("One Hundred Phases in the Arithmetic of Normality")
        + b"\n/Subject "
        + pdf_escape_string("Curated standalone public retrospective (Phases 1-100, 30 December 2026)")
        + b"\n/Keywords "
        + pdf_escape_string(keywords)
        + b"\n/Creator "
        + pdf_escape_string("notes/phase100/Retrospective/build_retrospective.py")
        + b">>"
    )
    new_objects.append((info_num, info_updated))

    # Append incremental update with sorted xref subsections.
    buf = bytearray(pdf_bytes)
    if not buf.endswith(b"\n"):
        buf.extend(b"\n")
    offsets: dict[int, int] = {}
    for oid, body in new_objects:
        offsets[oid] = len(buf)
        buf.extend(f"{oid} 0 obj\n".encode("ascii"))
        buf.extend(body)
        buf.extend(b"\nendobj\n")

    xref_pos = len(buf)
    buf.extend(b"xref\n")
    sorted_ids = sorted(offsets)
    idx = 0
    while idx < len(sorted_ids):
        run_start = sorted_ids[idx]
        run_end = run_start
        while idx + 1 < len(sorted_ids) and sorted_ids[idx + 1] == run_end + 1:
            idx += 1
            run_end = sorted_ids[idx]
        count = run_end - run_start + 1
        buf.extend(f"{run_start} {count}\n".encode("ascii"))
        for oid in range(run_start, run_end + 1):
            buf.extend(f"{offsets[oid]:010d} 00000 n \n".encode("ascii"))
        idx += 1

    buf.extend(
        (
            f"trailer\n<</Size {next_id}\n/Root {root_num} 0 R\n"
            f"/Info {info_num} 0 R\n/Prev {prev_xref}>>\n"
            f"startxref\n{xref_pos}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(buf)


def render_pdf(
    html_text: str,
    toc: list[tuple[str, str]],
    fig_toc: list[tuple[str, str]],
    md_sha256: str,
) -> bytes:
    exe = find_browser_exe()
    html_sha256 = hashlib.sha256(html_text.encode("utf-8")).hexdigest()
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
        raw_data = out_pdf.read_bytes()
    if not raw_data.startswith(b"%PDF-"):
        raise ValueError("Generated file is not a valid PDF.")
    enriched = enrich_pdf_with_outlines_and_stamp(raw_data, toc, fig_toc, md_sha256, html_sha256)
    if b"file:" in enriched.lower():
        raise ValueError("Generated PDF contains forbidden local file: links.")
    return enriched


_GIT_TREE_CACHE: dict[str, set[str]] = {}


def git_blob_exists(rev: str, rel_path: str) -> bool:
    if rev not in _GIT_TREE_CACHE:
        proc = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", rev],
            cwd=ROOT,
            capture_output=True,
        )
        if proc.returncode != 0:
            _GIT_TREE_CACHE[rev] = set()
        else:
            _GIT_TREE_CACHE[rev] = set(proc.stdout.decode("utf-8", errors="replace").splitlines())
    return rel_path in _GIT_TREE_CACHE[rev]


def git_read_blob(rev: str, rel_path: str) -> bytes:
    proc = subprocess.run(
        ["git", "show", f"{rev}:{rel_path}"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    return proc.stdout


def compute_opening_stats() -> dict:
    rev = BASELINE_PIN_SHA
    git_blob_exists(rev, "docs/data/phases.toml")
    registry_files = sorted(
        rel for rel in _GIT_TREE_CACHE[rev]
        if re.fullmatch(r"docs/registry/[A-Z]{2}\.toml", rel)
    )
    status = collections.Counter(
        row["status"] for rel in registry_files
        for row in load_pinned_toml(rev, rel)["result"]
    )
    barriers = load_pinned_toml(rev, "docs/atlas/barriers.toml")["barrier"]
    declarations = json.loads(git_read_blob(rev, "docs/data/declarations.json"))
    units = load_pinned_toml(rev, "docs/data/lean-units.toml")["unit"]
    benchmarks = {
        key: load_pinned_toml(rev, f"docs/benchmarks/{filename}.toml")[key]
        for key, filename in (
            ("constant", "classical-constants"),
            ("family", "arithmetic-families"),
            ("problem", "open-problems"),
            ("occurrence", "occurrence-benchmarks"),
        )
    }
    replay = json.loads(git_read_blob(rev, "notes/phase99/OwnerReplay/manifest.json"))["headlines"]
    headlines = sum(row["id"].startswith("H-") for row in replay)
    return {
        "status": status,
        "barrier_cats": collections.Counter(b["category"] for b in barriers),
        "barrier_ev": collections.Counter(b["evidence_level"] for b in barriers),
        "decl_kinds": collections.Counter(d["kind"] for d in declarations),
        "units": len(units),
        "modules": sum(len(u["modules"]) for u in units),
        "benchmarks": benchmarks,
        "replay_headlines": headlines,
        "replay_controls": len(replay) - headlines,
    }


def extract_scorecard_table_rows(md_text: str) -> list[list[str]]:
    lines = md_text.splitlines()
    for idx, line in enumerate(lines):
        if line.strip().startswith("| Inventory Dimension") and idx + 1 < len(lines):
            rows: list[list[str]] = []
            j = idx + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(split_md_row(lines[j]))
                j += 1
            return rows
    return []


def check_scorecard(md_text: str) -> list[str]:
    stats = compute_opening_stats()
    status = stats["status"]
    categories = stats["barrier_cats"]
    evidence = stats["barrier_ev"]
    kinds = stats["decl_kinds"]
    benchmarks = stats["benchmarks"]
    headlines = stats["replay_headlines"]
    controls = stats["replay_controls"]
    bc = benchmarks["constant"]
    full_normality = collections.Counter(row["full_normality"] for row in bc)
    fields = ("full_normality", "simple_normality", "disjunctivity",
              "discrepancy_status", "digit_frequency_status")
    all_open = sum(all(row[field] == "open" for field in fields) for row in bc)
    proved_barriers = sum(row["barrier_status"] == "barrier_proved" for row in bc)
    controls_bc = sum(row["cohort"] == "control" for row in bc)
    bf = collections.Counter(row["full_normality"] for row in benchmarks["family"])
    expected = {
        "Registered statements": (
            f"**{status.total():,}**",
            tuple(f"`{status[key]}` `{label}`" for key, label in (
                ("lean", "Kernel-verified"), ("lean+paper", "Lean-supported paper proof"),
                ("paper", "Paper proof"), ("computation", "Finite certificate"),
            )),
        ),
        "Catalogued method barriers": (
            f"**{categories.total()}**",
            tuple(f"`{name}` (`{count}`)" for name, count in categories.items())
            + tuple(f"`{count}` `{label}`" for label, count in evidence.items()),
        ),
        "Indexed public Lean 4 declarations": (
            f"**{kinds.total():,}**",
            (f"`{kinds['theorem']:,}` `theorem` and `{kinds['lemma']}` `lemma`",
             f"**{stats['modules']}** Lean modules", f"**{stats['units']}** acyclic build units"),
        ),
        "Permanent classical constants": (
            f"**{len(bc)}** (`BC-01`–`BC-50`)",
            (f"**{controls_bc}** pre-program controls", f"**{len(bc) - controls_bc}** initially unresolved",
             f"**{full_normality['proved_normal']}** proved normal",
             f"**{full_normality['proved_nonnormal']}** proved nonnormal",
             f"**{full_normality['open']}** full normality open",
             f"**{all_open}** all five distributional fields open",
             f"**{proved_barriers}** with proved method barriers"),
        ),
        "Structured arithmetic families": (
            f"**{len(benchmarks['family'])}** (`BF-01`–`BF-27`)",
            tuple(f"`{bf[key]}` {label}" for key, label in (
                ("proved_normal", "proved normal"), ("proved_nonnormal", "proved nonnormal"),
                ("classified", "classified"), ("partial", "partial"), ("open", "open"),
            )),
        ),
        "Companion rosters": (
            f"**{len(benchmarks['problem'])}** EOP · **{len(benchmarks['occurrence'])}** OB",
            (f"`{len(benchmarks['problem'])}` external open problems",
             f"`{len(benchmarks['occurrence'])}` digit/word occurrence benchmarks"),
        ),
        "Phase 99 owner replay": (
            f"**{headlines + controls}** propositions · **122** modules",
            (f"`{headlines}` headline propositions", "`122` individual", "`10` fail-closed negative fixtures"),
        ),
    }
    rows = extract_scorecard_table_rows(md_text)
    labels = [row[0].split(" ([", 1)[0] for row in rows if len(row) == 3]
    if len(rows) != len(expected) or labels != list(expected):
        return ["Scorecard row labels, order or columns differ from the opening inventory."]
    problems = []
    for label, (_, count, breakdown) in zip(labels, rows):
        expected_count, expected_breakdown = expected[label]
        if count != expected_count:
            problems.append(f"Scorecard '{label}' count must be {expected_count}.")
        problems.extend(
            f"Scorecard '{label}' breakdown is missing {snippet}."
            for snippet in expected_breakdown if snippet not in breakdown
        )
    return problems


def check_phase100_snapshot(md_text: str) -> list[str]:
    files = "docs/data/"
    declarations = json.loads(git_read_blob(PHASE100_SNAPSHOT_SHA, files + "declarations.json"))
    units = load_pinned_toml(PHASE100_SNAPSHOT_SHA, files + "lean-units.toml")["unit"]
    kinds = collections.Counter(row["kind"] for row in declarations)
    modules = sum(len(unit["modules"]) for unit in units)
    manifest = json.loads(git_read_blob(PHASE100_SNAPSHOT_SHA, "notes/phase100/OwnerReplay/manifest.json"))
    headlines = len(manifest["headlines"])
    controls = len(manifest["controls"])
    coverage = git_read_blob(PHASE100_SNAPSHOT_SHA, "notes/phase100/Coverage/README.md").decode("utf-8")
    outcomes = {
        name: int(count) for name, count in re.findall(
            r"(?m)^\| `(retain|retain_with_wording_repair|downgrade_to_paper|downgrade_with_wording_repair|unassessed)`"
            r" \| (?:\*\*)?`(\d+)`", coverage
        )
    }
    receipt = git_read_blob(PHASE100_SNAPSHOT_SHA, "notes/phase100/Coverage/expected.txt").decode("utf-8")
    retained_match = re.search(r"RETAINED_24_DRIFT_AUDIT=PASS \(rows=(\d+),", receipt)
    if len(outcomes) != 5 or not retained_match:
        return ["Phase 100 audit snapshot is missing disposition counts or the prior-retention receipt."]
    expected = (
        f"**{len(declarations):,} indexed Lean declarations across {modules} modules**",
        f"**{modules} Lean modules** and **{len(declarations):,} indexed public declarations** "
        f"({kinds['theorem']:,} theorems and {kinds['lemma']} lemmas)",
        f"**{headlines + controls} distinct Lean declarations ({headlines} headlines and {controls} controls)**",
        f"**{outcomes['retain']} retained**, **{outcomes['retain_with_wording_repair']} retained with wording repair**, "
        f"**{outcomes['downgrade_to_paper']} moved to paper**, and "
        f"**{outcomes['downgrade_with_wording_repair']} moved to paper with wording repair**",
        f"**{retained_match[1]}** previously retained records passed drift review and "
        f"**{outcomes['unassessed']}** audit decisions are pending",
    )
    return [f"Phase 100 snapshot is missing {snippet}." for snippet in expected if snippet not in md_text]


def check_pinned_editions(md_bytes: bytes) -> list[str]:
    paths = ("retrospective-100.md", "index.html", "retrospective-100.pdf")
    targets = [f"docs/retrospective/{name}" for name in paths]
    missing = [path for path in targets if not git_blob_exists(LINK_PIN_SHA, path)]
    if missing:
        return [f"Pinned edition is missing at {LINK_PIN_SHA[:8]}:{path}" for path in missing]
    pinned_md, pinned_html, pinned_pdf = (git_read_blob(LINK_PIN_SHA, path) for path in targets)
    if pinned_md != md_bytes:
        return ["Pinned Markdown differs from the current retrospective source."]
    for suffix, data in (("md", pinned_md), ("html", pinned_html)):
        digest = hashlib.sha256(data).hexdigest()
        if f"retrospective-{suffix}-sha256={digest}".encode("ascii") not in pinned_pdf:
            return [f"Pinned PDF freshness stamp does not match the pinned {suffix} edition."]
    return []


def extract_pdf_streams_and_uris(pdf_bytes: bytes) -> tuple[list[bytes], list[str]]:
    streams: list[bytes] = []
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", pdf_bytes, re.DOTALL):
        chunk = m.group(1)
        try:
            streams.append(zlib.decompress(chunk))
        except zlib.error:
            streams.append(chunk)
    uris: list[str] = []
    scan_blobs = [pdf_bytes] + streams
    for blob in scan_blobs:
        for um in re.finditer(rb"/URI\s*\(([^)]*)\)", blob):
            uris.append(um.group(1).decode("latin-1", errors="replace"))
    return streams, uris


def check_no_floats_in_script(script_path: pathlib.Path) -> list[str]:
    problems: list[str] = []
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            problems.append(f"Float/complex literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            problems.append(f"{node.func.id}() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            if isinstance(node.left, ast.Constant) and isinstance(node.left.value, int):
                problems.append(f"True-division / on integer at line {node.lineno}")
    return problems


def run_checks() -> list[str]:
    problems: list[str] = []

    # 1. No floats in builder script itself.
    script_path = pathlib.Path(__file__).resolve()
    problems.extend(check_no_floats_in_script(script_path))

    # 2. Verify owned text files exist, are valid UTF-8, have zero CR bytes, and zero forbidden strings.
    text_files = [MD_PATH, HTML_PATH, README_PATH, GITATTR_NOTES, GITATTR_DOCS, script_path]
    for tf in text_files:
        if not tf.is_file():
            problems.append(f"Missing expected file: {tf.relative_to(ROOT).as_posix()}")
            continue
        raw = tf.read_bytes()
        if b"\r" in raw:
            problems.append(f"CR byte found in {tf.relative_to(ROOT).as_posix()}")
        txt = raw.decode("utf-8")
        for pat in FORBIDDEN_PATTERNS:
            if pat in txt:
                problems.append(f"Forbidden pattern {pat!r} found in {tf.relative_to(ROOT).as_posix()}")
        if tf in (MD_PATH, HTML_PATH):
            for bad_rel in PUBLIC_DISALLOWED_TARGETS:
                if bad_rel in txt or pathlib.Path(bad_rel).name in txt and "phase100" in txt and bad_rel.split("/")[-1] in txt:
                    if bad_rel in txt or ("phase100-dispatch.md" in txt) or ("phase100/Results.md" in txt):
                        problems.append(
                            f"Public deliverable links operational file {bad_rel!r}: {tf.relative_to(ROOT).as_posix()}"
                        )

    if not MD_PATH.is_file():
        return problems

    md_bytes = MD_PATH.read_bytes()
    md_text = md_bytes.decode("utf-8")
    md_sha256 = hashlib.sha256(md_bytes).hexdigest()

    # 3. Check the displayed inventories against their dated Git objects.
    problems.extend(check_scorecard(md_text))
    problems.extend(check_phase100_snapshot(md_text))
    problems.extend(check_pinned_editions(md_bytes))

    # 4. Verify programmatic phase index matches docs/data/phases.toml + Phase 100.
    if BEGIN_PHASE_INDEX not in md_text or END_PHASE_INDEX not in md_text:
        problems.append("Missing phase index markers in retrospective-100.md")
    else:
        actual_index = md_text.split(BEGIN_PHASE_INDEX, 1)[1].split(END_PHASE_INDEX, 1)[0].strip()
        expected_index = build_phase_index_markdown().strip()
        if actual_index != expected_index:
            problems.append("Phase index in retrospective-100.md is stale; run --sync-index")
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
    for m in re.finditer(r"(!?)\[([^\[\]]+)\]\(([^)]+)\)", md_text):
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

    # 6. Verify HTML matches freshly built deterministic output byte-for-byte + accessibility + Git targets.
    expected_html, _toc, _fig_toc = build_html_document(md_text)
    expected_html_bytes = expected_html.encode("utf-8")
    html_sha256 = hashlib.sha256(expected_html_bytes).hexdigest()
    if not HTML_PATH.is_file():
        problems.append("Missing docs/retrospective/index.html")
    else:
        actual_html_bytes = HTML_PATH.read_bytes()
        if actual_html_bytes != expected_html_bytes:
            problems.append("docs/retrospective/index.html is stale (byte mismatch); re-run build_retrospective.py")
        if len(actual_html_bytes) > WEIGHT_LIMIT:
            problems.append(
                f"index.html exceeds WEIGHT_LIMIT ({len(actual_html_bytes)} > {WEIGHT_LIMIT})"
            )
        actual_html = actual_html_bytes.decode("utf-8")
        for req in (
            "<!doctype html>",
            '<html lang="en">',
            '<meta name="viewport"',
            'href="#main-content"',
            "<header",
            "<nav ",
            '<main id="main-content">',
            "<footer",
            'class="print-toc"',
        ):
            if req not in actual_html:
                problems.append(f"index.html missing required accessibility/navigation element: {req}")
        if "<script" in actual_html.lower():
            problems.append("index.html must not contain <script> tags (must work with JS off)")
        if re.search(r'<link\b[^>]*href="https?://', actual_html):
            problems.append("index.html contains external stylesheet/CDN link")

        # Verify subject-named table regions (zero generic "Data table", all unique).
        table_labels = re.findall(r'<div class="table-wrap"[^>]*aria-label="([^"]+)"', actual_html)
        if len(table_labels) < 5:
            problems.append(f"Expected at least 5 scrollable table regions, found {len(table_labels)}")
        if "Data table" in table_labels:
            problems.append('Generic aria-label="Data table" found on scrollable table region')
        if len(set(table_labels)) != len(table_labels):
            problems.append(f"Duplicate table region aria-labels: {table_labels}")

        # Verify unique HTML IDs.
        ids = re.findall(r'\bid="([^"]+)"', actual_html)
        seen: set[str] = set()
        dups: list[str] = []
        for ident in ids:
            if ident in seen and ident not in dups:
                dups.append(ident)
            seen.add(ident)
        if dups:
            problems.append(f"Duplicate HTML ids in index.html: {dups[:10]}")

        # Verify every generated GitHub blob URL targets a real Git object at its pinned SHA.
        blob_pat = re.compile(re.escape(REPO_URL) + r"/blob/([0-9a-f]{40})/([^\"#<>]+)")
        checked_targets: set[tuple[str, str]] = set()
        for bm in blob_pat.finditer(actual_html):
            sha, rel = bm.group(1), bm.group(2)
            if (sha, rel) in checked_targets:
                continue
            checked_targets.add((sha, rel))
            if rel in PUBLIC_DISALLOWED_TARGETS:
                problems.append(f"HTML links disallowed operational file: {rel}")
            if not git_blob_exists(sha, rel):
                problems.append(f"Dead GitHub blob target in HTML: {sha[:8]}:{rel}")

        # Verify zero raw TeX commands outside <code>/<pre>/<style>.
        stripped_code = re.sub(r"<(?:code|pre|style)\b[^>]*>.*?</(?:code|pre|style)>", "", actual_html, flags=re.DOTALL)
        for bad_tex in (r"\frac", r"\sum", r"\sup", r"\inf", r"\left", r"\right", r"\mathbb", r"\varepsilon", r"\binom", "$$"):
            if bad_tex in stripped_code:
                problems.append(f"Raw TeX marker {bad_tex!r} leaked into visible HTML")
        if "```math" in actual_html or "math \\lim_" in actual_html:
            problems.append("Unrendered fenced math block leaked into index.html")

        # Verify Markdown table column consistency.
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

    # 7. Verify PDF structure, decompressed streams, URI targets, outline, and freshness binding.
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
        if b"/Type /Outlines" not in pdf_bytes or b"/PageMode /UseOutlines" not in pdf_bytes:
            problems.append("retrospective-100.pdf missing PDF /Outlines bookmark tree or /PageMode /UseOutlines")
        elif b"/Count 18>>" not in pdf_bytes:
            problems.append("retrospective-100.pdf /Outlines expected 18 entries (10 sections + 8 figures)")

        # Freshness stamp must match current MD and HTML SHA-256 digests verbatim.
        expected_md_stamp = f"retrospective-md-sha256={md_sha256}".encode("ascii")
        expected_html_stamp = f"retrospective-html-sha256={html_sha256}".encode("ascii")
        if expected_md_stamp not in pdf_bytes or expected_html_stamp not in pdf_bytes:
            problems.append("retrospective-100.pdf is stale (SHA-256 freshness stamp does not match current MD/HTML); re-run --pdf")

        streams, uris = extract_pdf_streams_and_uris(pdf_bytes)
        for blob_idx, blob in enumerate([pdf_bytes] + streams):
            low = blob.lower()
            if b"file:" in low:
                problems.append(f"retrospective-100.pdf contains forbidden file: text in blob {blob_idx}")
            for pat in FORBIDDEN_PATTERNS:
                if pat.encode("utf-8") in blob:
                    problems.append(f"Forbidden pattern {pat!r} found in retrospective-100.pdf blob {blob_idx}")
            for bad_rel in PUBLIC_DISALLOWED_TARGETS:
                if bad_rel.encode("utf-8") in blob:
                    problems.append(f"Disallowed operational target {bad_rel!r} found in retrospective-100.pdf")

        pdf_blob_pat = re.compile(re.escape(REPO_URL) + r"/blob/([0-9a-f]{40})/([^#)\s]+)")
        checked_pdf_targets: set[tuple[str, str]] = set()
        for uri in uris:
            if uri.lower().startswith("file:"):
                problems.append(f"Forbidden file: URI annotation in PDF: {uri}")
            um = pdf_blob_pat.search(uri)
            if um:
                sha, rel = um.group(1), um.group(2)
                if (sha, rel) not in checked_pdf_targets:
                    checked_pdf_targets.add((sha, rel))
                    if rel in PUBLIC_DISALLOWED_TARGETS:
                        problems.append(f"PDF URI links disallowed operational file: {rel}")
                    if not git_blob_exists(sha, rel):
                        problems.append(f"Dead GitHub blob URI in PDF: {sha[:8]}:{rel}")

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
            f"PASS: retrospective verified (baseline={BASELINE_PIN_SHA[:8]}, links={LINK_PIN_SHA[:8]}, "
            f"html={html_size} B, pdf_pages={pdf_pages}, md_sha256={sha256_file(MD_PATH)[:12]}, "
            f"html_sha256={sha256_file(HTML_PATH)[:12]}, pdf_sha256={sha256_file(PDF_PATH)[:12]})"
        )
        return 0

    if args.sync_index:
        changed = sync_phase_index_in_markdown()
        print(f"phase index {'updated' if changed else 'unchanged'} in {MD_PATH.relative_to(ROOT).as_posix()}")

    md_bytes = MD_PATH.read_bytes()
    md_text = md_bytes.decode("utf-8")
    md_sha256 = hashlib.sha256(md_bytes).hexdigest()
    html_text, toc, fig_toc = build_html_document(md_text)
    HTML_PATH.write_text(html_text, encoding="utf-8", newline="\n")
    print(f"wrote {HTML_PATH.relative_to(ROOT).as_posix()} ({len(html_text.encode('utf-8'))} bytes)")

    if args.pdf:
        pdf_bytes = render_pdf(html_text, toc, fig_toc, md_sha256)
        PDF_PATH.write_bytes(pdf_bytes)
        pages = count_pdf_pages(pdf_bytes)
        print(f"wrote {PDF_PATH.relative_to(ROOT).as_posix()} ({len(pdf_bytes)} bytes, {pages} pages)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
