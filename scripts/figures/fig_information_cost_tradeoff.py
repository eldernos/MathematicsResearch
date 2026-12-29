"""Figure 16: Plain description-cost regimes at eps = 1/2 and exact N = 8 native-source search diagnostics."""

from __future__ import annotations

import math
import pathlib

import svg
from svg import Svg

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
NATIVE_TXT = ROOT / "notes" / "phase96" / "NativeSources" / "expected.txt"

SLUG = "information-cost-tradeoff"
META = {
    "number": 16,
    "title": "Plain description-cost regimes at ε = 1/2 and exact N = 8 native-source search certificates",
    "caption": (
        "Left: proved asymptotic normalized plain description cost lim *C*_*x*^(*t*)(*N*, 1/2)/*N* "
        "in bits per digit at *ε* = 1/2 (*a*(1/2) = *I*(1/2)/ln 2 ≈ 0.7680 bits/digit) across "
        "five regimes: typical Lebesgue and universal √(log *H*) Fourier-decay points (`GF-694`), "
        "a single computable transcendental witness under every primitive-recursive clock versus "
        "an unbounded clock (`GF-695`), a computable absolutely normal witness attaining the "
        "strictly intermediate rate 1/16 = 0.0625 at clock 2^*N* across all four scans (`GF-696`), "
        "and both computable reals and a continuum of noncomputable absolutely normal points at "
        "bounded unbounded-clock cost *O*_*x*(1) (`GF-694`, `GF-696`). Right: exact certified "
        "*N* = 8, *ε* = 1/2 stage-3 dual-enclosure search diagnostics for five classical constants "
        "(√2, φ, π, ln 2, *e*) from `notes/phase96/NativeSources/expected.txt` (`GF-698`), "
        "comparing exact failing base *b* against guided candidate count and denominator bit length. "
        "Finite certificates establish only the stated *N* = 8 searches and prove no fixed-base "
        "normality or asymptotic limit."
    ),
    "alt": (
        "A two-panel scientific diagram. The left panel compares proved asymptotic plain description-cost "
        "rates in bits per digit at tolerance 1/2 across five regimes: typical Lebesgue and universal "
        "Fourier-decay points at 0.7680 bits per digit, a computable witness under every primitive-recursive "
        "clock with lower limit at least 0.7680 versus 0 without a clock, a computable absolutely normal "
        "witness at exact intermediate rate 1/16 (0.0625) under clock 2^N, any computable real without a "
        "clock at 0, and a continuum of noncomputable absolutely normal points without a clock at 0. "
        "The right panel plots exact certified N = 8, tolerance 1/2 search results for sqrt(2), phi, pi, "
        "ln 2, and e on a logarithmic axis, contrasting guided candidate counts (712 to 2754) with exact "
        "failing bases (1075 to 4764) and reporting certified star-discrepancy lower bounds (0.550 to 0.734) "
        "and enclosure denominator bit lengths (99 to 902 bits)."
    ),
    "provenance": "exact",
    "results": ["GF-694", "GF-695", "GF-696", "GF-698"],
    "sources": [
        "notes/phase96/Description/README.md",
        "notes/phase96/Resources/README.md",
        "notes/phase96/NativeSources/expected.txt",
    ],
}

# Exact I(1/2) from Saturation/expected.txt: I(1/2)*10^15 in (532297908891999, 532297908892000)
I_HALF = 0.5322979088919995
A_HALF = I_HALF / math.log(2.0)  # 0.76794348... bits/digit

KEY_LABELS = {
    "BC-01": "√2",
    "BC-04": "φ",
    "BC-08": "π",
    "BC-09": "ln 2",
    "BC-16": "e",
}

REGIMES = [
    ("Typical (Leb. / Fourier)", A_HALF, "exact", "a(1/2) ≈ 0.768"),
    ("Computable · PR clocks", A_HALF, "resonance", "≥ 0.768 (0 unclk)"),
    ("Normal · clock 2^N", 1.0 / 16.0, "normal", "exact 1/16 = 0.0625"),
    ("Computable · unclocked", 0.0, "normal", "0  (O_x(1) bits)"),
    ("Noncomp. normal · unclk", 0.0, "normal", "0  (continuum)"),
]


def compute():
    text = NATIVE_TXT.read_text(encoding="utf-8")
    stage3 = {}
    stars = {}
    in_star = False
    for line in text.splitlines():
        if line.startswith("key starLower"):
            in_star = True
            continue
        if line.startswith("rejected per key:"):
            in_star = False
            continue
        parts = line.split()
        if not in_star and len(parts) >= 14 and parts[0] == "3" and parts[1] in KEY_LABELS:
            stage3[parts[1]] = {
                "key": parts[1],
                "label": KEY_LABELS[parts[1]],
                "b": int(parts[2]),
                "h": int(parts[4]),
                "P": int(parts[5]),
                "denBits": int(parts[7]),
                "scanned": int(parts[8]),
                "listed": int(parts[11]),
            }
        elif in_star and len(parts) >= 2 and parts[0] in KEY_LABELS:
            stars[parts[0]] = int(parts[1])

    rows = []
    for k in ("BC-01", "BC-04", "BC-08", "BC-09", "BC-16"):
        row = dict(stage3[k])
        row["starLowerMilli"] = stars[k]
        rows.append(row)
    return {
        "i_half": I_HALF,
        "a_half": A_HALF,
        "regimes": REGIMES,
        "native": rows,
    }


def data_files(data):
    lines = ["constant,b,guided_candidates,scanned,den_bits,star_lower_milli"]
    for r in data["native"]:
        lines.append(
            f"{r['label']},{r['b']},{r['listed']},{r['scanned']},{r['denBits']},{r['starLowerMilli']}"
        )
    return {"information-cost-tradeoff.csv": "\n".join(lines) + "\n"}


def render(data, t):
    W, H = 720, 446
    s = Svg(W, H, t, META["title"], META["alt"])
    s.heading(
        "Description cost across clocks and exact N = 8 search diagnostics",
        "Left: proved asymptotic rates at ε = 1/2 (bits per digit) · Right: exact certified N = 8, ε = 1/2 searches",
    )
    s.badge("exact", y=64)

    # Legend strip (3 hues only: exact, resonance, normal)
    ly = 110
    s.rect(24, ly - 10, 12, 10, fill=t.exact, opacity=0.85, rx=2)
    s.text(42, ly - 1, "typical rate a(1/2) ≈ 0.768", size=11.5, fill=t.ink2)
    s.rect(200, ly - 10, 12, 10, fill=t.resonance, opacity=0.85, rx=2)
    s.text(218, ly - 1, "clock-forced ≥ a(1/2) / base b", size=11.5, fill=t.ink2)
    s.rect(406, ly - 10, 12, 10, fill=t.normal, opacity=0.85, rx=2)
    s.text(424, ly - 1, "reduced or zero rate", size=11.5, fill=t.ink2)
    s.circle(566, ly - 5, 4.5, t.exact)
    s.text(576, ly - 1, "guided candidates", size=11.5, fill=t.ink2)

    # ---------------- Left panel: Asymptotic rate regimes ----------------
    lx0, lx1 = 36, 356
    ly0, ly1 = 158, 378
    s.rect(24, ly0 - 24, 344, ly1 - ly0 + 60, fill=t.panel, stroke=t.grid, rx=6)
    s.text(36, ly0 - 7, "Asymptotic rate lim C_x^t(N, 1/2) / N", size=13, weight="600")

    bx0, bx1 = 174, 354

    def xrate(val):
        return bx0 + (val / 0.85) * (bx1 - bx0)

    for tick, lbl in ((0.0, "0"), (0.25, "0.25"), (0.5, "0.50"), (0.768, "a(1/2)")):
        tx = xrate(tick)
        s.line(tx, ly0 + 6, tx, ly1 - 6, t.grid, sw=0.8, dash="3,3" if tick == 0.768 else None)
        s.text(tx, ly1 + 12, lbl, size=10.5, fill=t.muted, anchor="middle")
    s.line(bx0, ly1 - 6, bx1, ly1 - 6, t.rule, sw=1.2)
    s.text((bx0 + bx1) / 2, ly1 + 28, "Bits per digit at ε = 1/2", size=10.5, fill=t.ink2, anchor="middle")

    regimes = data["regimes"]
    step = (ly1 - ly0 - 34) / max(1, len(regimes) - 1)
    for idx, (label, val, tone, annot) in enumerate(regimes):
        ry = ly0 + 22 + idx * step
        col = getattr(t, tone)
        s.text(bx0 - 8, ry + 4, label, size=10.4, fill=t.ink, anchor="end")
        if val > 0:
            bw = xrate(val) - bx0
            s.rect(bx0, ry - 8, bw, 16, fill=col, opacity=0.22, stroke=col, sw=1.4, rx=3)
            if val > 0.35:
                s.text(bx0 + 6, ry + 4, annot, size=10.0, fill=t.ink)
            else:
                s.text(bx0 + bw + 6, ry + 4, annot, size=10.0, fill=t.ink)
        else:
            s.circle(bx0 + 3, ry, 4.0, col)
            s.text(bx0 + 12, ry + 4, annot, size=10.0, fill=t.ink2)

    # ---------------- Right panel: Exact N=8, eps=1/2 native sources ----------------
    rx0, rx1 = 382, 696
    ry0, ry1 = 158, 378
    s.rect(rx0, ry0 - 24, rx1 - rx0, ry1 - ry0 + 60, fill=t.panel, stroke=t.grid, rx=6)
    s.text(rx0 + 12, ry0 - 7, "Exact N = 8, ε = 1/2 searches (finite)", size=13, weight="600")
    s.text(rx1 - 10, ry0 - 7, "D* lb · bits", size=10.2, fill=t.muted, anchor="end")

    px0, px1 = 434, 608

    def xlog(v):
        lo, hi = math.log10(500.0), math.log10(6000.0)
        return px0 + ((math.log10(v) - lo) / (hi - lo)) * (px1 - px0)

    for tick in (500, 1000, 2000, 5000):
        tx = xlog(tick)
        s.line(tx, ry0 + 6, tx, ry1 - 6, t.grid, sw=0.8)
        s.text(tx, ry1 + 12, str(tick), size=10.5, fill=t.muted, anchor="middle")
    s.line(px0, ry1 - 6, px1, ry1 - 6, t.rule, sw=1.2)
    s.text((px0 + px1) / 2, ry1 + 28, "Guided candidates (●) vs. base b (□)", size=10.5, fill=t.ink2, anchor="middle")

    native = data["native"]
    rstep = (ry1 - ry0 - 34) / max(1, len(native) - 1)
    for idx, r in enumerate(native):
        ry = ry0 + 22 + idx * rstep
        s.line(px0, ry, px1, ry, t.grid, sw=0.5, dash="2,3")
        s.text(px0 - 8, ry + 4, r["label"], size=11.5, weight="600", fill=t.ink, anchor="end")
        xl = xlog(r["listed"])
        xb = xlog(r["b"])
        s.line(xl, ry, xb, ry, t.muted, sw=1.5)
        s.circle(xl, ry, 4.5, t.exact)
        s.rect(xb - 4.2, ry - 4.2, 8.4, 8.4, fill=t.surface, stroke=t.resonance, sw=1.8)
        star_s = f"{r['starLowerMilli'] / 1000:.3f}"
        s.text(rx1 - 10, ry + 4, f"≥{star_s} · {r['denBits']}b", size=10.2, fill=t.ink2, anchor="end")

    s.text(
        24, H - 14,
        "Left: proved asymptotic limits at ε = 1/2 (a(1/2) = I(1/2)/ln 2 ≈ 0.768). Right: finite N = 8 certificates only; no asymptotic implication.",
        size=10.5, fill=t.muted,
    )
    return s.done()
