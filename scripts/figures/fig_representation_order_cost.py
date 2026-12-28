"""Figure 15: Representation order, trial index vs. base magnitude, and hidden triple dependence."""

from __future__ import annotations

import math
import pathlib
import re

import svg
from svg import Svg, lin_scale

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC_TXT = ROOT / "notes" / "phase95" / "Fluctuations" / "expected.txt"

SLUG = "representation-order-cost"
META = {
    "number": 15,
    "title": "Representation order, trial index vs. base magnitude, and hidden triple dependence",
    "caption": (
        "Left: exact certified *N* = 8, *ε* = 1/2 instantaneous extreme-discrepancy first failures "
        "from `notes/phase95/Fluctuations/expected.txt` (`GF-690`) across four predetermined orders "
        "(natural, primes, powers, mixed; 219 total searches, 0 unresolved), comparing trial rank "
        "*J* against actual failing base *b*_*J* and peak power bit-length — illustrating that "
        "universal index growth obeys *I*(*ε*) while numerical base magnitude and bit cost vary "
        "sharply with order (`GF-684`, `GF-685`, `GF-686`). Right: hidden higher-order dependence "
        "for *V* = {1, 2, 3} with minimal exclusion *f*(*t*) = *t* + *t*² + *t*³ (`GF-687`, `GF-688`): "
        "every singleton and every pair achieves exact box rate *I*(*ε*) (aqua), while the triple "
        "omits a base-3 cube of volume 1/729 (star discrepancy ≥ 1/1458 at every length, orange). "
        "Finite measurements neither predict nor prove any asymptotic limit for classical constants."
    ),
    "alt": (
        "A two-panel scientific diagram. The left panel plots exact N = 8, eps = 1/2 extreme first "
        "failures on a logarithmic horizontal axis for five inputs (grid0, grid1, sqrt(2), pi, ln 2) "
        "comparing trial rank J (filled circles) against actual failing base b_J (hollow squares) across "
        "natural, primes, powers, and mixed orders, with right-hand bit-cost labels for the peak power tried. "
        "The right panel shows the subset lattice of exponents {1, 2, 3} for f(t) = t + t^2 + t^3: all three "
        "singletons and all three pairs are shaded aqua for exact box rate I(eps), while the top triple "
        "{1, 2, 3} is shaded orange for the omitted base-3 box of volume 1/729 and star discrepancy at least 1/1458."
    ),
    "provenance": "exact",
    "results": ["GF-684", "GF-685", "GF-687", "GF-688", "GF-690"],
    "sources": [
        "notes/phase95/Index/README.md",
        "notes/phase95/Order/README.md",
        "notes/phase95/Hidden/README.md",
        "notes/phase95/Hidden/Extensions/README.md",
        "notes/phase95/Fluctuations/expected.txt",
    ],
}

SELECTED = [
    ("grid0", "natural", "grid0 · nat"),
    ("grid0", "powers", "grid0 · pow"),
    ("grid0", "mixed", "grid0 · mix"),
    ("grid1", "primes", "grid1 · pri"),
    ("grid1", "mixed", "grid1 · mix"),
    ("sqrt2", "natural", "√2 · nat"),
    ("sqrt2", "mixed", "√2 · mix"),
    ("ln2", "natural", "ln 2 · nat"),
    ("ln2", "mixed", "ln 2 · mix"),
]


def compute():
    text = SRC_TXT.read_text(encoding="utf-8")
    all_rows = []
    cur = None
    pat = re.compile(
        r"^\s+(natural|primes|powers|mixed)\s+(\d+)\s+(extreme|star|positive)\s+"
        r"(FAIL|CENSORED)\s+J=(\d+|-)\s+b_J=(\d+|-)\s+passed=(\d+)\s+stop=\S+\s+"
        r"prev_max=(\d+|-)\s+.*?bits=(\d+)/(\d+)/(\d+)"
    )
    for line in text.splitlines():
        if " numerator=" in line:
            cur = line.split(" numerator=", 1)[0].strip()
            continue
        m = pat.match(line)
        if m and cur is not None:
            all_rows.append({
                "input": cur,
                "order": m.group(1),
                "N": int(m.group(2)),
                "test": m.group(3),
                "status": m.group(4),
                "J": None if m.group(5) == "-" else int(m.group(5)),
                "b_J": None if m.group(6) == "-" else int(m.group(6)),
                "passed": int(m.group(7)),
                "prev_max": None if m.group(8) == "-" else int(m.group(8)),
                "bits_stop": int(m.group(9)),
                "bits_pow": int(m.group(10)),
                "bits_max_pow": int(m.group(11)),
            })
    by_key = {(r["input"], r["order"], r["N"], r["test"]): r for r in all_rows}
    featured = []
    for inp, order, label in SELECTED:
        r = by_key[(inp, order, 8, "extreme")]
        featured.append({**r, "label": label})
    return {"all_rows": all_rows, "featured": featured}


def data_files(data):
    lines = ["input,order,N,test,status,J,b_J,prev_max,bits_stop,bits_pow,bits_max_pow"]
    for r in data["featured"]:
        j_s = "" if r["J"] is None else str(r["J"])
        b_s = "" if r["b_J"] is None else str(r["b_J"])
        pm_s = "" if r["prev_max"] is None else str(r["prev_max"])
        lines.append(
            f"{r['input']},{r['order']},{r['N']},{r['test']},{r['status']},"
            f"{j_s},{b_s},{pm_s},{r['bits_stop']},{r['bits_pow']},{r['bits_max_pow']}"
        )
    return {"representation-order-cost.csv": "\n".join(lines) + "\n"}


def render(data, t):
    W, H = 720, 486
    s = Svg(W, H, t, META["title"], META["alt"])
    s.heading(
        "Trial index vs. base magnitude & hidden triple dependence",
        "Left: exact N = 8, ε = 1/2 extreme failures across orders · Right: V = {1,2,3} with f = t + t² + t³",
    )
    s.badge("exact", y=64)

    # Legend strip
    ly = 112
    s.circle(32, ly - 5, 4.5, t.exact)
    s.text(42, ly - 1, "trial rank J", size=12, fill=t.ink2)
    s.rect(126, ly - 9, 8, 8, fill=t.surface, stroke=t.resonance, sw=1.8)
    s.text(140, ly - 1, "failing base b_J", size=12, fill=t.ink2)
    s.rect(252, ly - 10, 14, 10, fill=t.normal, opacity=0.25, stroke=t.normal, sw=1.2)
    s.text(272, ly - 1, "exact box rate I(ε) (allowed)", size=12, fill=t.ink2)
    s.rect(456, ly - 10, 14, 10, fill=t.resonance, opacity=0.25, stroke=t.resonance, sw=1.2)
    s.text(476, ly - 1, "omits 1/729 cube (excluded)", size=12, fill=t.ink2)

    # ---------------- Left panel: J vs b_J across orders ----------------
    lx0, lx1 = 104, 338
    ly0, ly1 = 160, 412
    s.rect(24, ly0 - 22, 376, ly1 - ly0 + 68, fill=t.panel, stroke=t.grid, rx=6)
    s.text(36, ly0 - 6, "Exact N = 8, ε = 1/2 extreme hits (J vs. b_J)", size=13, weight="600")

    def xlog(v):
        return lx0 + (math.log2(v) / math.log2(1024.0)) * (lx1 - lx0)

    # Vertical grid lines
    for tick in (1, 4, 16, 64, 256, 1024):
        tx = xlog(tick)
        s.line(tx, ly0, tx, ly1, t.grid, sw=0.8)
        s.text(tx, ly1 + 16, str(tick), size=11, fill=t.muted, anchor="middle")
    s.line(lx0, ly1, lx1, ly1, t.rule, sw=1.2)
    s.text((lx0 + lx1) / 2, ly1 + 36, "Index J or base b_J (log₂ scale; finite only)", size=11, fill=t.ink2, anchor="middle")
    s.text(392, ly0 - 6, "max bits", size=10.5, fill=t.muted, anchor="end")

    featured = data["featured"]
    row_step = (ly1 - ly0 - 20) / max(1, len(featured) - 1)
    for idx, r in enumerate(featured):
        ry = ly0 + 12 + idx * row_step
        s.line(lx0, ry, lx1, ry, t.grid, sw=0.5, dash="2,3")
        s.text(lx0 - 8, ry + 4, r["label"], size=11, fill=t.ink, anchor="end")
        if r["status"] == "FAIL" and r["J"] is not None and r["b_J"] is not None:
            xj = xlog(r["J"])
            xb = xlog(r["b_J"])
            s.line(xj, ry, xb, ry, t.muted, sw=1.4)
            s.circle(xj, ry, 4.5, t.exact)
            s.rect(xb - 4, ry - 4, 8, 8, fill=t.surface, stroke=t.resonance, sw=1.8)
        else:
            xc = xlog(96)
            s.circle(xc, ry, 4.5, t.surface, stroke=t.exact, sw=1.6)
        s.text(392, ry + 4, f"{r['bits_max_pow']}b", size=10.5, fill=t.muted, anchor="end")

    # ---------------- Right panel: C1/C2 subset lattice for V={1,2,3} ----------------
    rx0, rx1 = 414, 696
    ry0, ry1 = 160, 412
    s.rect(rx0, ry0 - 22, rx1 - rx0, ry1 - ry0 + 68, fill=t.panel, stroke=t.grid, rx=6)
    s.text(rx0 + 12, ry0 - 6, "Hidden triple dependence (f = t + t² + t³)", size=13, weight="600")

    cx = (rx0 + rx1) / 2
    # Lattice node positions
    nodes = {
        "123": (cx, ry0 + 38, "{1, 2, 3}", "fails base 3 · vol 1/729", False),
        "12": (cx - 88, ry0 + 114, "{1, 2}", "rate I(ε)", True),
        "13": (cx, ry0 + 114, "{1, 3}", "rate I(ε)", True),
        "23": (cx + 88, ry0 + 114, "{2, 3}", "rate I(ε)", True),
        "1": (cx - 88, ry0 + 188, "{1}", "rate I(ε)", True),
        "2": (cx, ry0 + 188, "{2}", "rate I(ε)", True),
        "3": (cx + 88, ry0 + 188, "{3}", "rate I(ε)", True),
    }
    edges = [
        ("123", "12"), ("123", "13"), ("123", "23"),
        ("12", "1"), ("12", "2"),
        ("13", "1"), ("13", "3"),
        ("23", "2"), ("23", "3"),
    ]
    for a, b in edges:
        x1, y1 = nodes[a][0], nodes[a][1]
        x2, y2 = nodes[b][0], nodes[b][1]
        s.line(x1, y1 + 18, x2, y2 - 18, t.muted, sw=1.1)

    for key, (nx, ny, title, sub, ok) in nodes.items():
        bw = 148 if key == "123" else 74
        bh = 38 if key == "123" else 34
        col = t.normal if ok else t.resonance
        s.rect(nx - bw / 2, ny - bh / 2, bw, bh, fill=t.surface, stroke=col, sw=1.6, rx=5)
        s.rect(nx - bw / 2, ny - bh / 2, bw, bh, fill=col, opacity=0.14, rx=5)
        s.text(nx, ny - 2, title, size=11.5, weight="600", fill=t.ink, anchor="middle")
        s.text(nx, ny + 12, sub, size=9.8, fill=t.ink2, anchor="middle")

    # Summary strip inside right panel bottom
    s.line(rx0 + 14, ry1 - 24, rx1 - 14, ry1 - 24, t.grid, sw=1.0)
    s.text(cx, ry1 - 6, "Asymptotic rates: index = I(ε) · cap Cjᵈ ≥ I(ε)/d", size=10.5, fill=t.ink2, anchor="middle")
    s.text(cx, ry1 + 12, "B1 computable order: O(log N) · B3 PR orders: I(ε)", size=10.5, fill=t.muted, anchor="middle")
    s.text(cx, ry1 + 30, "r-power sum: omitted box (3r)⁻ʳ, D* ≥ (3r)⁻ʳ/2", size=10.5, fill=t.muted, anchor="middle")

    s.text(
        24, H - 14,
        "Sources: GF-684, GF-685, GF-687, GF-688, GF-690 · 9 exact N = 8 rows from representation-order-cost.csv",
        size=11, fill=t.muted,
    )
    return s.done()
