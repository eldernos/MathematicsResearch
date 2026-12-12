"""Exact short hits, Stoneham lookahead, Fourier sums and literal log words."""

from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


STAGES = ("9", "27", "81", "243", "729", "2187")
PARAMETERS = {"packets": list(map(int, STAGES)), "filter": [5, 7],
              "independent_taylor_terminal_padding": 96, "atanh_guard_bits": 96}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def floor(x):
    return x.numerator // x.denominator


def strict_floor(lo, hi):
    a, b = floor(lo), -floor(-hi)-1
    check(lo < hi and a == b, "uncertified floor")
    return a


def powers_of_three(limit):
    k = 3
    while k <= limit:
        yield k
        k *= 3


def oddpart(k):
    return k//(k & -k)


def atanh_third(bits):
    unit = 1 << bits
    p, s, j = 3, 0, 0
    while (2*j+1)*p <= 2*unit:
        s += 2*unit//((2*j+1)*p)
        j += 1
        p *= 9
    # Each directed term loses less than one unit and the geometric tail less than two.
    return F(s, unit), F(s+j+2, unit)


def coprime_head_interval(mask, t, log_lo, log_hi, s, s_err, scale):
    width = F(1, 1 << t)
    offsets = (-s-s_err, -s+width)
    brackets = [(scale*(log_lo-width+offset), scale*(log_hi+offset)) for offset in offsets]
    if all(floor(lo) == -floor(-hi)-1 for lo, hi in brackets):
        return tuple(strict_floor(lo, hi) for lo, hi in brackets), "atanh inclusion"

    # Direct directed evaluation of the specified rational head if its inclusion crosses.
    v = (1 << (t+3))*mask
    den = 3*v+1
    terms = 2*((t+7)//4)
    unit = 1 << (t+PARAMETERS["atanh_guard_bits"])
    power_lo, rem = divmod(unit*v, den)
    power_hi = power_lo+bool(rem)
    lo_sum = hi_sum = 0
    for j in range(terms):
        lo_sum += 2*power_lo//(2*j+1)
        hi_sum += -((-2*power_hi)//(2*j+1))
        power_lo = power_lo*v*v//(den*den)
        power_hi = -((-power_hi*v*v)//(den*den))
    return tuple(strict_floor(scale*(F(lo_sum, unit)+o), scale*(F(hi_sum, unit)+o))
                 for o in offsets), "direct directed coprime head"


def taylor_terminals(end, depth, core):
    denom = lcm(*range(1, depth+1))
    noncore = filtered = 0
    for k in range(1, depth+1):
        if k in core:
            continue
        term = (denom//k) << (depth-k)
        noncore += term
        if oddpart(k) not in (5, 7):
            filtered += term
    width = F(1, (depth+1) << depth)
    scale = 4 << end
    result = []
    for value in (noncore, filtered):
        x = F(value, denom << depth)
        result.append(strict_floor(scale*x, scale*(x+width)))
    return result


def ray_head(d, i):
    return sum((F(1 << (i-(d << j)), d << j)
                for j in range((i//d).bit_length())), F())


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def translate(q, start, end, log_lo, log_hi, full=False):
    grid = oddpart(lcm(*range(1, start+1)))
    for p in (3, 5, 7):
        while grid % p == 0:
            grid //= p
    anchors = 9*prod(p for p in range(start+1, 3*q+1) if prime(p))
    grid_start = grid
    if full:
        extension = next(p for p in range(11, 3*q+30) if prime(p) and anchors % p)
        while grid <= (200*q) << (end-start):
            grid *= extension
    if grid == 1:
        return {"grid": grid, "status": "original grid has no nonzero class"}, None
    near = strict_floor((grid << start)*log_lo+F(1, 2), (grid << start)*log_hi+F(1, 2))
    seed = -near % grid
    check(gcd(grid, anchors) == 1, "coprime fresh-anchor modulus")
    if not seed:
        return {"grid": grid, "status": "nearest class is zero"}, None
    lift = anchors*(seed*pow(anchors, -1, grid) % grid)
    phase = F(lift, grid << start)
    check(gcd(phase.denominator, anchors) == 1 and phase.numerator % anchors == 0,
          "translated origin preserves fresh and ternary divisibility")
    center = F(near, grid << start)
    limit = F(1, 200*q)
    offset = max(abs(log_lo-center), abs(log_hi-center))
    certified = start-2
    for i in range(start, end+1, 2):
        if (offset*(1 << i)) >= limit:
            break
        certified = i
    return {"grid": grid, "original_grid": grid_start, "same_grid": grid == grid_start,
            "lift": lift, "fresh_anchor_multiplier": anchors, "clearance_through": certified,
            "status": "projected Phase 58 grid" if not full else "enlarged-grid full-span stress test"}, phase


def stats(rows):
    diffs = Counter((r["short"]-r["label"]) % 4 for r in rows)
    s1 = [diffs[0]-diffs[2], diffs[1]-diffs[3]]
    s2 = diffs[0]+diffs[2]-diffs[1]-diffs[3]
    hits = [r["i"] for r in rows if r["short"] == r["label"]]
    check(4*len(hits) == len(rows)+2*s1[0]+s2, "exact four-character inversion")
    return {"L": len(rows), "M": len(hits), "M_starts": hits,
            "eligible": [r["i"] for r in rows if r["eligible"]],
            "eligible_inside_packet": [r["i"] for r in rows if r["eligible_inside_packet"]],
            "H": sum(r["true"] == r["label"] for r in rows),
            "short_to_true_disagreements": [r["i"] for r in rows if r["short"] != r["true"]],
            "two_word_disagreements": [r["i"] for r in rows if r["lower"] != r["upper"]],
            "filtered_hits": sum(r["filtered"] == r["label"] for r in rows),
            "filter_disagreements": [r["i"] for r in rows if r["filtered"] != r["true"]],
            "joint_integer_filter_rows": [r["i"] for r in rows if r["integer_heads"]],
            "S1_Re_Im": s1, "S2": s2, "difference_counts": [diffs[k] for k in range(4)]}


def compute(stage):
    q = int(stage)
    start, end = q+1, 3*q-1
    window_end = 5*q//4
    h = (q.bit_length()-1)//2-1
    core = set(powers_of_three(end+96))
    mask = oddpart(lcm(*range(1, end+1)))
    t = 3*q+(mask-1).bit_length()+2
    log_lo, log_hi = atanh_third(t+PARAMETERS["atanh_guard_bits"])
    s = sum(F(1, k << k) for k in sorted(core) if k <= q)
    s_err = F(2, (3*q) << (3*q))
    scale = 4 << end
    words, eval_method = coprime_head_interval(mask, t, log_lo, log_hi, s, s_err, scale)
    check(words[1]-words[0] in (0, 1), "two adjacent whole packet words")
    depth = end+PARAMETERS["independent_taylor_terminal_padding"]
    literal, filtered = taylor_terminals(end, depth, core)
    extended_core = sum(F(1, k << k) for k in sorted(core))
    next_core = 3*max(core)
    core_tail = F(2, next_core << next_core)
    independent = strict_floor(scale*(log_lo-extended_core-core_tail),
                               scale*(log_hi-extended_core))
    check(literal == independent and literal in words, "independent literal word")
    control, shift = translate(q, start, end, log_lo, log_hi)
    full_control, full_shift = translate(q, start, end, log_lo, log_hi, full=True)
    labels = {}
    for i in range(start, end+2*h+1, 2):
        label = strict_floor((12 << i)*extended_core, (12 << i)*(extended_core+core_tail)) % 4
        labels[i] = label
    records = []
    e, numerator = 1, 0
    for i in range(1, end+1):
        new_e = lcm(e, i)
        numerator = (2*numerator*(new_e//e)+(new_e//i if i not in core else 0)) % new_e
        e = new_e
        if i < start or i % 2:
            continue
        at = end-i
        b = labels[i]
        pace = (12*floor(q*(1 << i)*s)) % (4*q)//q
        check(pace == b, "Stoneham label from the finite core grid")
        short = 4*numerator//e
        true = (literal >> at) % 4
        filtered_digit = (filtered >> at) % 4
        integer = all(ray_head(d, i).denominator == 1 for d in (5, 7))
        next_labels = [labels[i+2*j] for j in range(1, h+1)]
        eligible = short == b and 0 in next_labels
        internal = eligible and any(i+2*j <= end and labels[i+2*j] == 0 for j in range(1, h+1))
        if short != true:
            check(true == (short+1) % 4, "positive short Taylor carry")
            for j in range(1, h+1):
                if i+2*j <= end:
                    check((literal >> (at-2*j)) % 4 == 0, "forward-zero guard")
        for description, delta in ((control, shift), (full_control, full_shift)):
            if delta is None or i > description["clearance_through"]:
                continue
            translated = strict_floor((4 << i)*(log_lo+delta-extended_core-core_tail),
                                      (4 << i)*(log_hi+delta-extended_core)) % 4
            check(translated == 3-floor((4 << i)*s) % 4 and translated != b,
                  "BA-268 projected same-origin off-diagonal pair")
            description.setdefault("tested_starts", []).append(i)
            description.setdefault("pairs", Counter())[f"{b},{translated}"] += 1
        records.append({"i": i, "label": b, "short": short, "true": true,
                        "filtered": filtered_digit, "integer_heads": integer,
                        "lower": (words[0] >> at) % 4, "upper": (words[1] >> at) % 4,
                        "eligible": eligible, "eligible_inside_packet": internal,
                        "next_labels": next_labels})
    window = stats([r for r in records if r["i"] <= window_end])
    packet = stats(records)
    if q in (9, 27, 81, 243, 2187):
        check(packet["H"] == {9: 2, 27: 12, 81: 24, 243: 56, 2187: 558}[q],
              "previously published literal packet count")
    for description in (control, full_control):
        checked = description.get("tested_starts", [])
        description["tested_window_rows"] = sum(i <= window_end for i in checked)
        description["tested_packet_rows"] = len(checked)
        description["true_hits"] = 0 if checked else None
    check(full_control["tested_packet_rows"] == q, "full-span enlarged-grid stress coverage")
    strips = [j for j in range(q.bit_length()) if j % 12 == 5 and
              36*(1 << j) < 5*q < 37*(1 << j)]
    if q == 243:
        check(not strips and len(packet["joint_integer_filter_rows"]) == 38, "q243 fixture scope")
    return {"q": q, "h": h, "t": t, "candidate_terminals": list(words),
            "candidate_evaluation": eval_method, "literal_terminal": literal,
            "filter": {"strip_exponents": strips, "whole_window_integer_heads":
                       len(window["joint_integer_filter_rows"]) == window["L"],
                       "scope": "q243 fixture outside strip" if q == 243 else
                       ("asymptotic strip" if strips else "outside asymptotic strip")},
            "W_q": window, "B_q": packet, "BA-268_projected_control": control,
            "BA-268_extended_grid_control": full_control, "rows": records}


if __name__ == "__main__":
    worker = run_path(str(Path(__file__).with_name("phase59_hail_worker.py")))
    print(worker["canon"](worker["audit_only"](Path(__file__))))
