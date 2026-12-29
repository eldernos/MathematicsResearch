"""Figure 17: Same-point computational depth vs. equal-cap separation and conditional P vs. NP arrows."""

from __future__ import annotations

import math
import pathlib

import svg
from svg import Svg

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent

SLUG = "computational-depth-tradeoff"
META = {
    "number": 17,
    "title": "Same-point computational depth under equal caps and conditional P versus NP base-search arrows",
    "caption": (
        "Left: proved asymptotic normalized plain description rates lim *C*_*x*^(*t*)(*N*, 1/2; *B*)/*N* "
        "in bits per digit at *ε* = 1/2 (*a*(1/2) = *I*(1/2)/ln 2 ≈ 0.7680), separating computation time "
        "from output-cap changes without plotting uncomputable minima. On one computable absolutely normal "
        "witness (`GF-703`), all four discrepancy scans simultaneously attain rate *a*(1/2) under every "
        "adequate subexponential clock, exact intermediate rate 1/16 = 0.0625 at step budget 2^*N*, and "
        "bounded cost *O*(1) (rate 0) without a clock. Holding a linear output cap *B*(*N*) = ⌈*cN*⌉ "
        "(*c* > *a*(1/2)) fixed (`GF-704`), two primitive-recursive clocks (2^*N* + *B* + 2 vs. "
        "2^(*N*⁹) + *B* + 2) still separate rate *a*(1/2) from 0, while a deliberately underpowered clock "
        "renders a cap-eligible literal witness unavailable (cost ∞; kernel-verified in "
        "`Phase97DepthBounds`). Right: exact direction of the `GF-705` two-gap conditional arrows "
        "(precision *N*(*N* − 1) + 5, strict *D*_*N* > 3/8 surrogate separating true > 1/2 from ≤ 1/4 "
        "with zero Diophantine separation, *N* + 2 prefix queries, and `Phase97Complexity` finite core) "
        "contrasted with unsupported reverse arrows (`P ≠ NP` does not force hard base search, and "
        "`GF-708` defeats √2 and φ below 1/2 in polynomial time). Both `P` vs. `NP` and existence of a "
        "resistant polynomial-time approximable real remain Open."
    ),
    "alt": (
        "A two-panel scientific diagram. The left panel compares proved asymptotic description-cost rates "
        "at tolerance 1/2 in bits per digit on the same computable absolutely normal witness across three "
        "clocks (adequate subexponential clock at 0.768, clock 2^N at exact 1/16 = 0.0625, and unclocked at 0) "
        "and under one fixed linear output cap across two primitive-recursive clocks (0.768 versus 0) plus "
        "an underpowered-clock control where a cap-eligible literal output is unavailable (cost infinity). "
        "The right panel shows a directed logic diagram of the two-gap extreme-discrepancy search reduction "
        "at precision N(N-1)+5 and threshold 3/8: P = NP implies an (N+2)-query prefix search compiling into "
        "a fast reversible base order, while a polynomial-time real with infinitely many above-1/2 bases in "
        "[2, 2^N] and positive exponential resistance at 1/4 implies P != NP; a crossed dashed arrow marks "
        "that P != NP does not imply hard base search (quadratic irrationals are defeated in polynomial time) "
        "and that P vs. NP remains open."
    ),
    "provenance": "theorem",
    "results": ["GF-703", "GF-704", "GF-705", "GF-708"],
    "sources": [
        "notes/phase97/ThreeRates/README.md",
        "notes/phase97/Depth/README.md",
        "notes/phase97/Complexity/README.md",
        "NormalityChecker/Phase97Complexity.lean",
        "NormalityChecker/Phase97DepthBounds.lean",
    ],
}

I_HALF = 0.5322979088919995
A_HALF = I_HALF / math.log(2.0)  # 0.76794348... bits/digit

ROWS = [
    ("Same x* · fast clock", "subexp", A_HALF, "exact", "a(1/2) ≈ 0.768"),
    ("Same x* · clock 2^N", "exp", 1.0 / 16.0, "normal", "exact 1/16 = 0.0625"),
    ("Same x* · unclocked", "unclk", 0.0, "normal", "0  (O(1) bits)"),
    ("Fixed cap B · PR fast", "pr_fast", A_HALF, "resonance", "a(1/2) ≈ 0.768"),
    ("Fixed cap B · PR slow", "pr_slow", 0.0, "normal", "0  (same cap B)"),
    ("Underpowered clock", "unavail", None, "resonance", "∞  (literal unreachable)"),
]


def compute():
    return {
        "i_half": I_HALF,
        "a_half": A_HALF,
        "rows": ROWS,
    }


def data_files(data):
    lines = ["regime,clock_key,rate_bits_per_digit,availability,note"]
    for label, key, val, _tone, annot in data["rows"]:
        rate_s = "inf" if val is None else f"{val:.6f}"
        avail = "unavailable" if val is None else "available"
        lines.append(f'"{label}",{key},{rate_s},{avail},"{annot}"')
    return {"computational-depth-tradeoff.csv": "\n".join(lines) + "\n"}


def _arrow(s, x1, y1, x2, y2, color, sw=1.6, dash=None):
    s.line(x1, y1, x2, y2, color, sw=sw, dash=dash)
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 6.5
    lx = x2 - size * math.cos(ang - 0.45)
    ly = y2 - size * math.sin(ang - 0.45)
    rx = x2 - size * math.cos(ang + 0.45)
    ry = y2 - size * math.sin(ang + 0.45)
    s.line(x2, y2, lx, ly, color, sw=sw)
    s.line(x2, y2, rx, ry, color, sw=sw)


def render(data, t):
    W, H = 740, 476
    s = Svg(W, H, t, META["title"], META["alt"])
    s.heading(
        "Computational depth on one point and P versus NP base-search arrows",
        "Left: proved rates at ε = 1/2 separating clocks from caps · Right: conditional reduction vs. non-implications",
    )
    s.badge("theorem", y=64)

    # Legend strip (3 hues only: exact, resonance, normal)
    ly = 108
    s.rect(24, ly - 10, 12, 10, fill=t.exact, opacity=0.85, rx=2)
    s.text(42, ly - 1, "full rate a(1/2) / proved arrow", size=11.0, fill=t.ink2)
    s.rect(236, ly - 10, 12, 10, fill=t.normal, opacity=0.85, rx=2)
    s.text(254, ly - 1, "intermediate or zero rate", size=11.0, fill=t.ink2)
    s.rect(424, ly - 10, 12, 10, fill=t.resonance, opacity=0.85, rx=2)
    s.text(442, ly - 1, "cap-fixed / unavailable / blocked arrow", size=11.0, fill=t.ink2)

    # ---------------- Left panel: Same-point & Equal-cap rates ----------------
    lx0, lx1 = 24, 384
    ly0, ly1 = 152, 412
    s.rect(lx0, ly0 - 24, lx1 - lx0, ly1 - ly0 + 54, fill=t.panel, stroke=t.grid, rx=6)
    s.text(lx0 + 12, ly0 - 7, "Same-point & equal-cap rates (ε = 1/2)", size=12.8, weight="600")

    bx0, bx1 = 172, 368

    def xrate(val):
        return bx0 + (val / 0.88) * (bx1 - bx0)

    for tick, lbl in ((0.0, "0"), (0.25, "0.25"), (0.5, "0.50"), (A_HALF, "a(1/2)")):
        tx = xrate(tick)
        s.line(tx, ly0 + 6, tx, ly1 - 12, t.grid, sw=0.8, dash="3,3" if tick == A_HALF else None)
        s.text(tx, ly1 + 6, lbl, size=10.2, fill=t.muted, anchor="middle")
    s.line(bx0, ly1 - 12, bx1, ly1 - 12, t.rule, sw=1.2)
    s.text((bx0 + bx1) / 2, ly1 + 22, "Proved asymptotic bits / digit", size=10.2, fill=t.ink2, anchor="middle")

    # Separator line between same-point group (rows 0..2) and equal-cap group (rows 3..5)
    y_positions = [174, 212, 250, 300, 338, 376]
    s.line(lx0 + 10, 274, lx1 - 10, 274, t.grid, sw=0.9, dash="4,3")
    s.text(lx0 + 12, 286, "Fixed linear cap B(N) = ⌈cN⌉ (cap held constant):", size=9.6, fill=t.muted)

    for idx, (label, _key, val, tone, annot) in enumerate(data["rows"]):
        ry = y_positions[idx]
        col = getattr(t, tone)
        s.text(bx0 - 8, ry + 4, label, size=10.0, fill=t.ink, anchor="end")
        if val is None:
            # Unavailable literal output marker (open crossed circle + label)
            cx = bx0 + 8
            s.circle(cx, ry, 5.0, t.surface, stroke=col, sw=1.8)
            s.line(cx - 3.5, ry - 3.5, cx + 3.5, ry + 3.5, col, sw=1.4)
            s.line(cx - 3.5, ry + 3.5, cx + 3.5, ry - 3.5, col, sw=1.4)
            s.text(cx + 11, ry + 4, annot, size=9.8, fill=col, weight="600")
        elif val > 0:
            bw = xrate(val) - bx0
            s.rect(bx0, ry - 8, bw, 16, fill=col, opacity=0.22, stroke=col, sw=1.4, rx=3)
            if val > 0.35:
                s.text(bx0 + 6, ry + 4, annot, size=9.8, fill=t.ink)
            else:
                s.text(bx0 + bw + 6, ry + 4, annot, size=9.8, fill=t.ink)
        else:
            s.circle(bx0 + 3, ry, 4.0, col)
            s.text(bx0 + 12, ry + 4, annot, size=9.8, fill=t.ink2)

    # ---------------- Right panel: Conditional P vs NP arrows ----------------
    rx0, rx1 = 398, 716
    ry0, ry1 = 152, 412
    s.rect(rx0, ry0 - 24, rx1 - rx0, ry1 - ry0 + 54, fill=t.panel, stroke=t.grid, rx=6)
    s.text(rx0 + 12, ry0 - 7, "Two-gap P vs. NP arrows (GF-705)", size=12.8, weight="600")

    # Box 1: Two-gap NP verifier
    bx = rx0 + 14
    bw = (rx1 - rx0) - 28
    s.rect(bx, 162, bw, 56, fill=t.surface, stroke=t.exact, sw=1.4, rx=5)
    s.text(bx + 10, 178, "Two-gap verifier on unary 1^N (in NP)", size=10.5, weight="600", fill=t.ink)
    s.text(bx + 10, 194, "p = N(N-1)+5 bits → D_N > 3/8 check", size=9.6, fill=t.ink2)
    s.text(bx + 10, 209, "accepts > 1/2; certifies > 1/4 (no grid gap)", size=9.4, fill=t.muted)

    # Arrow 1: Forward (IF P = NP)
    _arrow(s, bx + 68, 218, bx + 68, 250, t.exact, sw=1.7)
    s.text(bx + 76, 232, "If P = NP:", size=9.8, weight="600", fill=t.exact)
    s.text(bx + 76, 245, "N+2 prefix queries → fast perm.", size=9.3, fill=t.ink2)

    # Box 2: Fast reversible order outcome
    s.rect(bx, 252, bw, 46, fill=t.surface, stroke=t.normal, sw=1.4, rx=5)
    s.text(bx + 10, 268, "Stateless poly-time reversible order", size=10.3, weight="600", fill=t.ink)
    s.text(bx + 10, 284, "hits > 1/4 in ≤ 2^⌈√N⌉ N^O(1) trials", size=9.5, fill=t.ink2)

    # Contrapositive box (Assumptions -> P != NP)
    s.rect(bx, 316, bw, 56, fill=t.surface, stroke=t.exact, sw=1.4, rx=5)
    s.text(bx + 10, 332, "Contrapositive (proved paper arrow):", size=10.2, weight="600", fill=t.exact)
    s.text(bx + 10, 347, "poly-time x + i.o. >1/2 + liminf ln J/N > 0", size=9.3, fill=t.ink)
    s.text(bx + 10, 362, "⇒  P ≠ NP   (eventual ⇒ TFNP ≠ FP)", size=9.8, weight="600", fill=t.ink)

    # Blocked reverse arrow box
    s.rect(bx, 384, bw, 50, fill=t.surface, stroke=t.resonance, sw=1.5, rx=5)
    s.text(bx + 10, 400, "NO reverse arrow: P ≠ NP  ⇏  hard search", size=10.0, weight="600", fill=t.resonance)
    s.text(bx + 10, 415, "√2, φ defeated in poly-time (GF-708);", size=9.3, fill=t.ink2)
    s.text(bx + 10, 428, "advice, BPP, fixed-base normality separate", size=9.2, fill=t.muted)

    # Footer
    s.text(
        24, H - 14,
        "Left: proved limits on one computable normal x* and fixed cap B (Phase97DepthBounds). Right: conditional arrows; P vs. NP remains Open.",
        size=10.0, fill=t.muted,
    )
    return s.done()
