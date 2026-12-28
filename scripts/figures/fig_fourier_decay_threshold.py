"""Figure 14: Sharp Fourier-decay threshold and exact finite first-failure data.

Left panel: Theorem phase diagram for circle probability measures with integer
Fourier tail T(H) <= exp(-A (log H)^beta) across beta in (0, 1], showing the
proved exact two-sided base-range law I(eps) (GF-674: all beta > 1/2 including
polynomial decay beta = 1, plus beta = 1/2 with universal forall A > 0), the
open fixed-tolerance threshold constant A_*(eps) along beta = 1/2 (GF-675:
lower-rate failure proved at A <= 5/(128 sqrt(2)) and positive lower rate
forced for every A > 0), and the proved zero-lower-rate persistent separation
regime liminf = 0 < limsup = I(1/16) for all beta < 1/2 (GF-675).

Right panel: Exact zero-float certified first-failing bases F <= 96 vs.
right-censored searches (> 96) at N = 8, 12 and eps = 1/2 from
notes/phase94/FirstFailure/expected.txt (GF-678: 54 searches, 3,258 base
comparisons, 27 hits, 27 censored, 0 unresolved), contrasting extreme, star,
and fixed-interval [0, 1/4) tests across grid0-3, curve, sqrt(2), pi, ln 2, e.
"""

from __future__ import annotations

import pathlib
import re

from svg import Svg, lin_scale, log_scale

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC_TXT = ROOT / "notes" / "phase94" / "FirstFailure" / "expected.txt"

SLUG = "fourier-decay-phase-diagram"
META = {
    "number": 14,
    "summary": (
        "Two-panel summary of Phase 94 base-range results: the sharp Fourier-decay "
        "threshold at exponent beta = 1/2 (GF-674, GF-675) alongside exact certified "
        "finite first-failing bases and right-censored searches at cap 96 (GF-678)."
    ),
    "title": "Fourier-decay threshold for the base-range law and exact finite first-failure data",
    "caption": (
        "Left: sharp phase diagram for *T*(*H*) ≤ exp(−*A*(log *H*)^{*β*}) on ℝ/ℤ: "
        "all *β* > 1/2 (including polynomial decay *β* = 1) and universal ∀*A* > 0 "
        "at *β* = 1/2 force the exact two-sided base-range rate *I*(*ε*) across all "
        "four ranges (`GF-674`, aqua); every *β* < 1/2 admits singular a.s. absolutely "
        "normal measures with exact persistent separation liminf = 0 < limsup = *I*(1/16) "
        "(`GF-675`, orange); along *β* = 1/2, existential decay fails by *A* ≤ 5/(128√2) "
        "while every fixed *A* > 0 forces a positive lower rate, leaving the sharp "
        "fixed-tolerance constant *A*_*(ε) open (hatched). Right: exact certified "
        "instantaneous first-failing bases *F* ≤ 96 (filled) vs. right-censored > 96 "
        "(hollow arrows) at *N* = 8, *ε* = 1/2 from `notes/phase94/FirstFailure/expected.txt` "
        "(`GF-678`, 54 total searches, 0 unresolved), illustrating extreme ≤ star ≤ "
        "fixed-interval ordering (*−log N* < 0 < +½ log *N* asymptotically). Finite "
        "measurements neither predict nor prove any asymptotic limit for classical constants."
    ),
    "alt": (
        "A two-panel scientific diagram. The left panel maps Fourier-decay exponent beta "
        "from 0 to 1 horizontally and constant A vertically: beta below 1/2 is shaded orange "
        "for proved zero lower rate with persistent limsup I(1/16); beta above 1/2 and universal "
        "forall A > 0 at beta = 1/2 are shaded aqua for the proved exact base-range law I(eps); a hatched "
        "vertical band along beta = 1/2 marks the open fixed-tolerance threshold constant "
        "between proved failure at 5/(128 sqrt(2)) and universal forall A > 0. The right panel "
        "plots exact N = 8, eps = 1/2 first-failing bases F up to cap 96 on a log axis for "
        "nine inputs (grid0 through grid3, curve, sqrt(2), pi, ln 2, e) across extreme, star, "
        "and fixed-interval tests, distinguishing exact hits from right-censored entries above 96."
    ),
    "provenance": "exact",
    "results": ["GF-674", "GF-675", "GF-678"],
    "sources": [
        "notes/phase94/Fourier/Lower/README.md",
        "notes/phase94/Fourier/Upper/README.md",
        "notes/phase94/Fourier/Boundary/README.md",
        "notes/phase94/FirstFailure/README.md",
        "notes/phase94/FirstFailure/expected.txt",
    ],
}

INPUT_ORDER = [
    ("grid0", "grid0"),
    ("grid1", "grid1"),
    ("grid2", "grid2"),
    ("grid3", "grid3"),
    ("curve", "curve"),
    ("sqrt2", "√2"),
    ("pi", "π"),
    ("ln2", "ln 2"),
    ("e", "e"),
]


def compute():
    text = SRC_TXT.read_text(encoding="utf-8")
    rows = []
    cur = None
    pat = re.compile(
        r"^\s+(\d+)\s+(extreme|star|positive)\s+(FAIL|CENSORED)\s+through=(\d+)\s+.*?\s+F=(\d+|-)"
    )
    for line in text.splitlines():
        if " numerator=" in line:
            cur = line.split(" numerator=", 1)[0].strip()
            continue
        m = pat.match(line)
        if m and cur is not None:
            n_val = int(m.group(1))
            kind = m.group(2)
            status = m.group(3)
            through = int(m.group(4))
            f_raw = m.group(5)
            f_val = None if f_raw == "-" else int(f_raw)
            rows.append({
                "input": cur,
                "N": n_val,
                "kind": kind,
                "status": status,
                "through": through,
                "F": f_val,
            })
    if len(rows) != 54:
        raise ValueError(f"expected 54 certified rows in expected.txt, found {len(rows)}")
    hits = sum(1 for r in rows if r["status"] == "FAIL")
    censored = sum(1 for r in rows if r["status"] == "CENSORED")
    if hits != 27 or censored != 27:
        raise ValueError(f"unexpected hit/censored split: {hits}/{censored}")
    return {"rows": rows, "cap": 96, "hits": hits, "censored": censored}


def data_files(data):
    lines = ["input,N,test,status,through,first_failing_base"]
    for r in data["rows"]:
        f_str = "" if r["F"] is None else str(r["F"])
        lines.append(f"{r['input']},{r['N']},{r['kind']},{r['status']},{r['through']},{f_str}")
    return {"fourier-decay-phase-diagram.csv": "\n".join(lines) + "\n"}


def render(data, t):
    W, H = 720, 486
    s = Svg(W, H, t, META["title"], META["alt"])
    s.heading(
        "Fourier-decay threshold (β = 1/2) & exact finite first failures",
        "Left: proved regimes for T(H) ≤ exp(−A (log H)^β) · Right: N = 8, ε = 1/2 hits vs. > 96 censoring",
    )
    s.badge("exact", y=64)

    # Legend strip (3 hues: normal, resonance, exact + neutral hatched unresolved)
    ly = 112
    s.rect(24, ly - 10, 14, 10, fill=t.normal, opacity=0.28, stroke=t.normal, sw=1.2)
    s.text(44, ly - 1, "exact rate I(ε) proved", size=12, fill=t.ink2)
    s.rect(182, ly - 10, 14, 10, fill=t.resonance, opacity=0.28, stroke=t.resonance, sw=1.2)
    s.text(202, ly - 1, "slower / rate 0 proved", size=12, fill=t.ink2)
    s.hatch_rect(344, ly - 10, 14, 10)
    s.rect(344, ly - 10, 14, 10, fill="none", stroke=t.muted, sw=1)
    s.text(364, ly - 1, "open constant A*(ε)", size=12, fill=t.ink2)
    s.circle(506, ly - 5, 4, t.exact)
    s.text(516, ly - 1, "exact hit F ≤ 96", size=12, fill=t.ink2)
    s.circle(614, ly - 5, 4, t.surface, stroke=t.exact, sw=1.6)
    s.text(624, ly - 1, "censored > 96", size=12, fill=t.ink2)

    # ---------------- Left panel: Fourier-decay phase diagram ----------------
    lx0, lx1 = 56, 332
    ly0, ly1 = 158, 412
    s.rect(lx0 - 32, ly0 - 22, lx1 - lx0 + 44, ly1 - ly0 + 68, fill=t.panel, stroke=t.grid, rx=6)
    s.text(lx0 - 20, ly0 - 6, "Fourier decay T(H) ≤ exp(−A (log H)^β)", size=13, weight="600")

    bx = lin_scale(0.0, 1.0, lx0, lx1)
    ay = lin_scale(0.0, 1.0, ly1, ly0)  # normalized vertical gauge [0, 1] -> A in (0, ∞)
    x_half = bx(0.5)

    # Regions
    # beta in (0, 1/2): zero lower rate (orange)
    s.rect(lx0, ly0, x_half - lx0, ly1 - ly0, fill=t.resonance, opacity=0.18)
    # beta in (1/2, 1]: exact rate I(eps) (aqua)
    s.rect(x_half, ly0, lx1 - x_half, ly1 - ly0, fill=t.normal, opacity=0.18)
    # beta = 1/2 critical band: open A_*(eps) hatched strip around x_half
    band_w = 18
    s.hatch_rect(x_half - band_w / 2, ay(0.84), band_w, ay(0.22) - ay(0.84), rx=2)
    s.rect(x_half - band_w / 2, ay(0.84), band_w, ay(0.22) - ay(0.84), fill="none", stroke=t.muted, sw=1, rx=2)
    # proved failure bar at bottom of beta = 1/2
    s.rect(x_half - 5, ay(0.22), 10, ly1 - ay(0.22), fill=t.resonance, opacity=0.85)
    # proved universal forall A > 0 cap at top of beta = 1/2
    s.rect(x_half - 5, ly0, 10, ay(0.84) - ly0, fill=t.normal, opacity=0.85)

    # Axes & ticks
    s.line(lx0, ly1, lx1, ly1, t.rule, sw=1.2)
    s.line(lx0, ly0, lx0, ly1, t.rule, sw=1.2)
    s.line(x_half, ly0, x_half, ly1, t.ink2, sw=1.3, dash="4 3")
    for val, lbl in ((0.0, "0"), (0.25, "1/4"), (0.5, "1/2"), (0.75, "3/4"), (1.0, "1 (poly)")):
        xp = bx(val)
        s.line(xp, ly1, xp, ly1 + 4, t.rule)
        s.text(xp, ly1 + 17, lbl, size=11.5, fill=t.ink2, anchor="middle")
    s.text((lx0 + lx1) / 2, ly1 + 35, "Log-frequency exponent β", size=12, fill=t.ink2, anchor="middle")
    s.text(lx0 - 14, (ly0 + ly1) / 2, "Decay constant A", size=12, fill=t.ink2, anchor="middle", rotate=-90)

    # Direct region labels (kept well inside margins, no overlap)
    s.text((lx0 + x_half - band_w / 2) / 2, ly0 + 42, "β < 1/2", size=13, weight="600", anchor="middle")
    s.text((lx0 + x_half - band_w / 2) / 2, ly0 + 60, "liminf = 0", size=12, fill=t.ink2, anchor="middle")
    s.text((lx0 + x_half - band_w / 2) / 2, ly0 + 76, "limsup = I(1/16)", size=11.5, fill=t.ink2, anchor="middle")
    s.text((lx0 + x_half - band_w / 2) / 2, ly0 + 94, "(GF-675)", size=11, fill=t.muted, anchor="middle")

    s.text((x_half + band_w / 2 + lx1) / 2, ly0 + 42, "β > 1/2", size=13, weight="600", anchor="middle")
    s.text((x_half + band_w / 2 + lx1) / 2, ly0 + 60, "lim = I(ε)", size=12, fill=t.ink2, anchor="middle")
    s.text((x_half + band_w / 2 + lx1) / 2, ly0 + 76, "all 4 ranges", size=11.5, fill=t.ink2, anchor="middle")
    s.text((x_half + band_w / 2 + lx1) / 2, ly0 + 94, "(GF-674)", size=11, fill=t.muted, anchor="middle")

    s.text(x_half + 14, ly0 + 18, "∀A > 0: exact I(ε)", size=11, fill=t.ink)
    s.text(x_half + 14, ay(0.52), "A*(ε) open", size=11, fill=t.ink2)
    s.text(x_half - 14, ay(0.11), "A ≤ 5/(128√2)", size=10.5, fill=t.ink, anchor="end")

    # ---------------- Right panel: Certified N = 8, eps = 1/2 first failures ----------------
    rx0, rx1 = 414, 686
    ry0, ry1 = 158, 412
    s.rect(rx0 - 52, ry0 - 22, rx1 - rx0 + 64, ry1 - ry0 + 68, fill=t.panel, stroke=t.grid, rx=6)
    s.text(rx0 - 40, ry0 - 6, "Certified first failure F (N = 8, ε = 1/2, cap 96)", size=13, weight="600")

    fx = log_scale(2, 115, rx0, rx1)
    # Cap 96 dashed vertical line
    x_cap = fx(96)
    s.line(x_cap, ry0, x_cap, ry1, t.muted, sw=1.2, dash="4 3")
    s.text(x_cap, ry0 + 11, "cap 96", size=10.5, fill=t.muted, anchor="end")

    # Vertical grid & x ticks
    for b in (2, 4, 8, 16, 32, 64, 96):
        xp = fx(b)
        s.line(xp, ry0, xp, ry1, t.grid, sw=1)
        s.line(xp, ry1, xp, ry1 + 4, t.rule)
        s.text(xp, ry1 + 17, str(b), size=11.5, fill=t.ink2, anchor="middle")
    s.line(rx0, ry1, rx1, ry1, t.rule, sw=1.2)
    s.text((rx0 + rx1) / 2, ry1 + 35, "First failing base F (log scale; finite only)", size=12, fill=t.ink2, anchor="middle")

    # Index N = 8 rows
    by_in_kind = {}
    for r in data["rows"]:
        if r["N"] == 8:
            by_in_kind[(r["input"], r["kind"])] = r

    # Colored marker legend inside top of right panel
    s.circle(rx0 + 5, ry0 + 7, 3.0, t.resonance)
    s.text(rx0 + 12, ry0 + 11, "extreme", size=10.5, fill=t.ink2)
    s.rect(rx0 + 62, ry0 + 4, 5.5, 5.5, fill=t.exact)
    s.text(rx0 + 71, ry0 + 11, "star", size=10.5, fill=t.ink2)
    s.path(f"M{rx0 + 100:.1f} {ry0 + 4:.1f} L{rx0 + 103.5:.1f} {ry0 + 10:.1f} L{rx0 + 96.5:.1f} {ry0 + 10:.1f} Z", fill=t.normal)
    s.text(rx0 + 108, ry0 + 11, "[0,1/4)", size=10.5, fill=t.ink2)

    n_rows = len(INPUT_ORDER)
    row_top = ry0 + 30
    row_bot = ry1 - 12
    for idx, (key, label) in enumerate(INPUT_ORDER):
        yc = row_top + idx * (row_bot - row_top) / (n_rows - 1)
        s.line(rx0, yc, rx1, yc, t.grid, sw=0.8)
        s.text(rx0 - 8, yc + 4, label, size=12, fill=t.ink, anchor="end")
        # Draw extreme (orange circle), star (blue square), positive (aqua triangle)
        specs = (
            ("extreme", t.resonance, -4.5, "circle"),
            ("star", t.exact, 0.0, "square"),
            ("positive", t.normal, 4.5, "tri"),
        )
        for kind, col, dy, shape in specs:
            rec = by_in_kind[(key, kind)]
            y_pt = yc + dy
            if rec["F"] is not None:
                xp = fx(rec["F"])
                if shape == "circle":
                    s.circle(xp, y_pt, 3.3, col)
                elif shape == "square":
                    s.rect(xp - 3, y_pt - 3, 6, 6, fill=col)
                else:
                    s.path(
                        f"M{xp:.1f} {y_pt - 3.5:.1f} L{xp + 3.5:.1f} {y_pt + 3:.1f} L{xp - 3.5:.1f} {y_pt + 3:.1f} Z",
                        fill=col,
                    )
            else:
                # Right-censored > 96 marker at x = fx(107)
                xp = fx(107)
                if shape == "circle":
                    s.circle(xp, y_pt, 3.2, t.surface, stroke=col, sw=1.4)
                elif shape == "square":
                    s.rect(xp - 2.8, y_pt - 2.8, 5.6, 5.6, fill=t.surface, stroke=col, sw=1.4)
                else:
                    s.path(
                        f"M{xp:.1f} {y_pt - 3.3:.1f} L{xp + 3.3:.1f} {y_pt + 2.8:.1f} L{xp - 3.3:.1f} {y_pt + 2.8:.1f} Z",
                        fill=t.surface,
                        stroke=col,
                        sw=1.3,
                    )

    s.footer("Sources: GF-674, GF-675, GF-678 · N = 8, 12 data (54 searches, 0 unresolved) in fourier-decay-phase-diagram.csv")
    return s.done()
