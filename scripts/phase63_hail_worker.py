"""Bounded Phase 63 finite certificates. Run on Hail with isolated Python."""

import argparse
import ast
from bisect import bisect_right
from collections import Counter
from contextlib import closing
import fcntl
from fractions import Fraction
from hashlib import sha256
import json
from math import isqrt, lcm
import os
from pathlib import Path
import resource
import sqlite3
import sys
from time import monotonic_ns


LABEL = "Finite certificate"
BASE_REVISION = "03e83e6d96c58511c3ecadd76b2fac546b3adad3"
CAPS = {
    "address_bytes": 1 << 29, "file_bytes": 32 << 20, "cpu_seconds": 75,
    "sqlite_pages": 4096, "sqlite_page_bytes": 4096, "affinity_cpus": 1,
    "nice": 10, "wall_seconds": 80, "kill_grace_seconds": 5,
}
STAGES = ("discovery", "holdout")
JOBS = {
    "p63-quad": {
        "cpu": 8, "discovery": [16384, 16512], "holdout": [32768, 32896],
        "test": "All even N=2X with 50*energy(X)>=87*X. For j>=0 count signed-zero "
                "weights with (2^j L)<B_R<=(2^(j+1) L), L=N^(1/10)/100. "
                "Test (8*n_j*4^j)^2<=121*N and (200*G_long)^5<=11^5*N^3. "
                "Check numeric gate against signed zero and -H<T_m<S(m).",
        "controls": "BA-285 M=4,5 finite supports with baseline Machin floors; "
                    "also replace their positions 1..8 by each planted prefix. "
                    "Count the numeric gate separately from signed-zero passing.",
    },
    "p63-ln2": {
        "cpu": 7, "discovery": 81, "holdout": 729,
        "test": "For q and 3q use internal half-up edges only. "
                "M_d=sum (z_n-d)^2, d=0,1,-1. Test min M_d>=4q. "
                "At each packet terminal test 0<R_i<1/(16(T+1)) for the absolute "
                "unadjusted atanh vs Taylor head; compare offsets 0 and 1/4. "
                "On edges compare centered numerator sign and raw v2/v3 for "
                "Taylor odd rays vs the corresponding atanh odd summands "
                "at odd parts 9,11,13,15,17,19,21,23.",
        "controls": "Fixed origin 1/3+4*S (S sums positive Taylor powers of 3), "
                    "shifted literal log(2)+1/4, and modal 1/3. Test whether the "
                    "literal moment strictly exceeds each control on both splits.",
    },
    "p63-e": {
        "cpu": 9, "discovery": [8, 16, 24, 32], "holdout": [64, 96, 128],
        "test": "For each base 2,3,4,6,8,9,12,10 find W_T=M+T*ell. "
                "Test W_T <= h + T*A_(T+h)*b^(-2h) for every h<T and its "
                "factor (1-b^(-(T-1-h)))/(b*(b-1)). For the minimizing arc "
                "when 2M<T-1 and (b^(M+1)+1)*b*ell<1, test A_s <= "
                "b^(2+M+h)*ell and A_s*(b^(t-s)-1) <= b^s*(b-1)*ell. "
                "Compare finite 2*(b-1)*A_p >= 5 for every T<=p<2T.",
        "controls": "Base 10 as a comparator only and exact near-fixed rational "
                    "x=b^(-2T-4-bitlength(T)) in every base to exercise the inverse gate "
                    "and attain upper equality for h=0.",
    },
    "p63-pi": {
        "cpu": 6, "discovery": [1, 192], "holdout": [193, 384],
        "test": "Guard 9E_n<=8(A_n mod 16E_n)<=11E_n implies digit 1, rounded "
                "increment 1 and no crossing at either endpoint. Test 8*min(O,V) "
                ">= row count and >=1 guarded even row per block. O,V are "
                "odd/even rounded quotients on even rows only.",
        "controls": "Finite BA-278 sparse 0/8 cylinder with spikes at 26,48,96,192,384,768; "
                    "round its lower-head surrogate on the same E_n lattice after "
                    "subtracting the literal BBP positive tail.",
    },
}
STOP = ("One discovery stage and one locked holdout stage. Rejection is recorded at "
        "its first witness. Finish the prescribed table, stop at the upper range, "
        "and do not extend digit records or tune thresholds after discovery.")
FORBIDDEN = {
    "float", "complex", "eval", "exec", "compile", "pickle", "marshal",
    "subprocess", "__import__", "getattr", "setattr", "delattr", "__truediv__", "__float__",
}
NEGATIVES = (
    "1.0", "1j", "float(1)", "complex(1)", "x.float", "from x import complex",
    "from x import y as float", "1/2", "x /= 2", "assert x", "eval('0')",
    "exec('x=0')", "import pickle as decoder", "import marshal", "import subprocess",
    "from subprocess import run", "import other.marshal", "x['eval']", "getattr(x, 'f')",
    "__import__('os')", "compile('1', '<test>', 'eval')", "x.__truediv__(2)",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "forbidden operation")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in FORBIDDEN, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias, ast.ImportFrom)):
            fields = vars(node)
            for key in ("id", "attr", "name", "asname", "module"):
                require(not FORBIDDEN.intersection((fields.get(key) or "").split(".")),
                        "forbidden name")
        if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant):
            key = node.slice.value
            require(not isinstance(key, str) or key not in FORBIDDEN, "forbidden lookup")


def audited_source():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "LF source")
    audit(source)
    for fixture in NEGATIVES:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError("audit accepted " + fixture)
    return sha256(source).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def digest(data):
    return sha256(data).hexdigest()


def emit(value):
    sys.stdout.buffer.write(canonical(value))
    sys.stdout.buffer.flush()


def clamp(cpu):
    require(os.sched_getaffinity(0) == {cpu}, "wrong CPU affinity")
    require(os.getpriority(os.PRIO_PROCESS, 0) >= CAPS["nice"], "niceness must be at least 10")
    for limit, name in ((resource.RLIMIT_AS, "address_bytes"), (resource.RLIMIT_FSIZE, "file_bytes"),
                        (resource.RLIMIT_CPU, "cpu_seconds")):
        _, hard = resource.getrlimit(limit)
        cap = CAPS[name] if hard < 0 else min(hard, CAPS[name])
        resource.setrlimit(limit, (cap, cap))
    sys.set_int_max_str_digits(0)


def floor(x):
    return x.numerator // x.denominator


def nearest(x):
    return floor(x + Fraction(1, 2))


def certified_cell(box, scale=1, offset=0):
    lo, hi = (scale * x + offset for x in box)
    left = floor(lo)
    require(left == (hi.numerator - 1) // hi.denominator, "unresolved floor interval")
    return left


def atan_box(base, terms):
    total = sum((Fraction((-1)**k, (2*k+1)*base**(2*k+1)) for k in range(terms)), Fraction())
    adjacent = total + Fraction((-1)**terms, (2*terms+1)*base**(2*terms+1))
    return min(total, adjacent), max(total, adjacent)


def machin_box(terms5, terms239):
    a, b = atan_box(5, terms5)
    c, d = atan_box(239, terms239)
    return 16*a - 4*d, 16*b - 4*c


def root_support(name, end):
    scale = 1 << end
    if name == "sqrt2":
        head = 2*scale - isqrt(2*scale*scale) - 1
    else:
        head = (3*scale - isqrt(5*scale*scale) - 1) // 2
    return [i for i, bit in enumerate(f"{head:0{end}b}", 1) if bit == "1"]


def ordered_columns(points, end):
    # The packing digit base exceeds every possible ordered column count.
    width = max(1, (len(points).bit_length() + 7) // 8)
    packed = bytearray(width*(end+1))
    for p in points:
        packed[width*p] = 1
    word = int.from_bytes(packed, "little")
    square = (word*word).to_bytes(2*len(packed), "little")
    return [int.from_bytes(square[i:i+width], "little")
            for i in range(0, len(packed), width)]


def ba285_support(modulus, end):
    lo, hi = (x * Fraction(1, 8) for x in machin_box(28, 12))
    cut = (4*modulus)**4
    threshold = 3*isqrt(cut)//4 + 4*modulus
    points = []
    for j in range(2, 2*isqrt(end)):
        p = certified_cell((lo, hi), j*j)
        if p > end:
            break
        if threshold < p <= cut:
            p -= (p - (modulus+j%modulus)) % (4*modulus)
        require(not points or points[-1] < p, "non-increasing BA-285 points")
        points.append(p)
    return points


def quad_profile(points, end, last, h, c):
    bits = set(points)
    columns = ordered_columns(points, end)
    tail = bisect_right(points, last)
    require(0 < tail < len(points), "missing true successor")
    limit = max(last, points[tail]-3)
    latest = [0]
    for m in range(1, limit+1):
        latest.append(m if columns[m] else latest[-1])
    carry, support, exit_row = [-c], 0, None
    for m in range(1, limit+1):
        digit = int(m in bits)
        require(columns[m] <= support, "ordered column exceeds available support")
        support += digit
        t = 2*carry[-1] - columns[m] + h*digit
        carry.append(t)
        if t <= -h or (t >= support and t > 0):
            exit_row = [m, t, support]
            break
        require(t < support, "strict prefix upper bound")
    gaps = []
    for k, (p, r) in enumerate(zip(points[:tail], points[1:tail+1]), 1):
        if r-p < 3:
            continue
        depth = (k-1).bit_length()
        require(r+depth <= end, "coarse gate lookahead")
        score = columns[r] + 2*columns[r-1] + 4*columns[r-2]
        for s in range(r+1, r+depth+1):
            fresh = sum((1 if s-a >= r else 2) for a in range(r, s)
                        if a in bits and s-a in bits)
            old = columns[s] - fresh
            require(0 <= old <= k, "old-pair range")
            score = 2*score + old
        numeric = (1 << depth) < score < (7 << depth)
        signed = r-3 < len(carry) and carry[r-3] == 0
        gaps.append((p, r, max(p, latest[r-3]), numeric, signed))
    return columns, gaps, exit_row, len(carry)-1


def quad_cut(n, energy, gaps):
    x = n//2
    bins, ungated_bins = Counter(), Counter()
    long, signed_sum, numeric_sum, numeric_long, differences = 0, 0, 0, 0, 0
    for p, r, left, numeric, signed in gaps:
        if p > n:
            break
        weight = max(0, min(n, r-3)-left+1)
        signed_sum += weight*signed
        numeric_sum += weight*numeric
        differences += numeric != signed
        ten_power = (100*weight)**10
        if ten_power > n:
            j = 0
            while ten_power > n << (10*(j+1)):
                j += 1
            ungated_bins[j] += 1
            if signed:
                bins[j] += 1
                long += weight
            if numeric:
                numeric_long += weight
    failures = [j for j, count in sorted(bins.items()) if (8*count*4**j)**2 > 121*n]
    row = {"N": n, "energy": energy, "qualifies": 50*energy >= 87*x, "bins": sorted(bins.items()),
           "ungated_bins": sorted(ungated_bins.items()), "G": signed_sum, "G_long": long,
           "numeric_G": numeric_sum, "numeric_G_long": numeric_long,
           "gate_disagreements": differences, "failed_bins": failures,
           "budget_pass": (200*long)**5 <= 11**5*n**3,
           "numeric_budget_pass": (200*numeric_long)**5 <= 11**5*n**3}
    return row


def quad(stage, limits, heartbeat):
    lo, hi = limits
    summary, detail = {}, {}
    for name, h, c, prefix in (("sqrt2", 4, 2, [1, 4, 6, 8]), ("phi", 3, 1, [2, 3, 7, 8])):
        heartbeat(name)
        end = hi+256
        cols, gaps, exit_row, checked = quad_profile(root_support(name, end), end, hi, h, c)
        require(exit_row is None and all(a == b for _, _, _, a, b in gaps), "genuine carry test")
        energy, rows = 0, []
        for x in range(1, hi//2+1):
            energy += (cols[x]-2)**2
            if 2*x >= lo:
                rows.append(quad_cut(2*x, energy, gaps))
        qualifying = [row for row in rows if row["qualifies"]]
        require(qualifying, "empty energy cut")
        summary[name] = {
            "qualifying": len(qualifying), "cuts": len(rows), "highest_G": max(r["G"] for r in qualifying),
            "highest_long_weight": max(r["G_long"] for r in qualifying),
            "budget_failures": sum(not r["budget_pass"] for r in qualifying),
            "bin_failures": sum(bool(r["failed_bins"]) for r in qualifying),
            "prefix_checked_to": checked, "max_ungated_bin": max(
                (cnt for row in qualifying for _, cnt in row["ungated_bins"]), default=0),
        }
        detail[name] = rows
        modulus = 4 if stage == "discovery" else 5
        cut = (4*modulus)**4
        end = cut+16*isqrt(cut)+128
        control = ba285_support(modulus, end)
        for control_name, points in (("ba285", control),
                                     ("prefix-splice", prefix + [p for p in control if p > 8])):
            cols, gaps, exit_row, _ = quad_profile(points, end, cut, h, c)
            require(exit_row is not None, "control carry never escaped")
            row = quad_cut(cut, sum((v-2)**2 for v in cols[1:cut//2+1]), gaps)
            summary[name][control_name] = {**row, "exit": exit_row}
    return summary, detail

ODD_PARTS = (9, 11, 13, 15, 17, 19, 21, 23)
MODES = (0, 1, -1)


def rounded_prefix(terms, precision, summands):
    unit = 1 << precision
    truncated = sum(unit*num//den for num, den in summands)
    return Fraction(truncated, unit), Fraction(truncated+terms, unit)


def log_prefixes(i):
    core_slots = set()
    slot = 3
    while slot <= i:
        core_slots.add(slot)
        slot *= 3
    e = lcm(*(m for m in range(1, i+1) if m not in core_slots))
    truncation = max(2*i+128, i+e.bit_length()+4)
    terms = (truncation+3)//3
    power = 3
    summands = []
    for k in range(terms):
        summands.append((2, (2*k+1)*power))
        power *= 9
    f = rounded_prefix(terms, truncation+96, summands)
    true_atanh = f[0], f[1]+Fraction(9, 4*(2*terms+1)*power)
    c = sum((Fraction(1, m << m) for m in range(1, truncation+1)), Fraction())
    u = Fraction(1, (truncation+1) << truncation)
    require(c < f[0] < f[1] < true_atanh[1] < c+u, "Taylor/atanh enclosure")
    r = tuple(e*(1 << i)*(x-c) for x in f)
    require(0 < r[0] < r[1] < Fraction(1, 16*(truncation+1)), "absolute head clearance")
    while slot <= truncation:
        core_slots.add(slot)
        slot *= 3
    core = sum((Fraction(1, m << m) for m in sorted(core_slots)), Fraction())
    core_box = core, core+Fraction(2, slot << slot)
    return f, true_atanh, (c, c+u), core_box, r, e, truncation


def valuation(value, prime):
    if value == 0:
        return None
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def raw_diagnostics(num, den):
    rounded = (2*num+den)//(2*den)
    residual = num-rounded*den
    return [int(residual > 0)-int(residual < 0),
            valuation(residual, 2), valuation(den, 2),
            valuation(residual, 3), valuation(den, 3)]


def odd_diagnostics(n, d):
    # Scale both positive truncated expressions by 4^(n+1), then take
    # the signed numerator around their own nearest integers on raw lattices.
    i = 2*n+2
    m, v = d, 0
    slots = []
    while m <= i:
        slots.append((m, v))
        m, v = m*2, v+1
    require(slots, "no Taylor term in selected ray")
    top = slots[-1][1]
    num = sum(1 << (i-m+top-k) for m, k in slots)
    tay = raw_diagnostics(num, d << top)
    atanh = raw_diagnostics(2 << i, d*3**d)
    return tay, atanh


def moments(values):
    return [sum((v-d)**2 for v in values) for d in MODES]


def log_packet(q, heartbeat):
    heartbeat("packet-" + str(q))
    start, last = (q+1)//2, (3*q-1)//2
    i = 2*last
    f, a, t, core, r, e, truncation = log_prefixes(i)
    lift = Fraction(1, 4)
    origins = {
        "literal": a, "dyadic-shift": tuple(x+lift for x in a),
        "fixed-core": tuple(4*x+Fraction(1, 3) for x in core),
        "one-third": (Fraction(1, 3),)*2,
    }
    largest = 1 << i
    half = Fraction(1, 2)
    last_round = {key: floor(box[0]*largest+half) if box[0] == box[1]
                  else certified_cell(box, largest, half) for key, box in origins.items()}
    require(last_round["literal"] == certified_cell(t, largest, half) ==
            certified_cell(f, largest, half), "terminal half-up agreement")
    # Every half-up boundary through the terminal row is a point of this grid.
    words = {key: (floor(box[0]*(largest << 1)) if box[0] == box[1]
                   else certified_cell(box, largest << 1))
             for key, box in {"atanh-head": f, "taylor": t, **origins}.items()}
    rounded = {key: [((word >> (2*(last-n)))+1)//2 for n in range(start, last+1)]
               for key, word in words.items()}
    require(all(rounded[key][-1] == last_round[key] for key in origins), "terminal round")
    require(rounded["taylor"] == rounded["atanh-head"] == rounded["literal"],
            "unadjusted head half-up mismatch")
    edges = {key: [b-4*a for a, b in zip(rounded[key], rounded[key][1:])] for key in origins}
    require(all(-2 <= z <= 2 for values in edges.values() for z in values), "rounded edge range")

    # Translate only the proposed Taylor head. The atanh anchor stays fixed.
    shifted = tuple(x-e*(1 << i)*lift for x in r)
    require(shifted[1] < 0, "absolute head failed to reject shifted origin")
    odd_rows, diagnostics = [], {}
    for d in ODD_PARTS:
        signs, tally = Counter(), Counter()
        for n in range(start, last):
            tay, atanh = odd_diagnostics(n, d)
            signs[f"{tay[0]}:{atanh[0]}"] += 1
            tally["sign_agrees"] += tay[0] == atanh[0]
            tally["v2_numerator_agrees"] += tay[1] == atanh[1]
            tally["v3_numerator_agrees"] += tay[3] == atanh[3]
            tally["tay_even_raw_den"] += bool(tay[2])
            tally["atanh_three_raw_den"] += bool(atanh[4])
            odd_rows.append([n, d, tay, atanh])
        diagnostics[str(d)] = {"sign_pairs": signs, **tally}
    summary = {
        "q": q, "edge_count": q-1, "range": [start, last], "T": truncation, "E_bits": e.bit_length(),
        "head_signs": [1, -1], "moments": {key: moments(values) for key, values in edges.items()},
        "exception_counts": {key: [sum(v != d for v in values) for d in MODES]
                             for key, values in edges.items()},
        "odd_raw_diagnostics": diagnostics,
    }
    return summary, edges, odd_rows


def ln2(stage, q, heartbeat):
    left, le, lr = log_packet(q, heartbeat)
    right, re, rr = log_packet(3*q, heartbeat)
    combined = {key: moments(le[key]+re[key]) for key in le}
    minimum = min(combined["literal"])
    return {
        "q": q, "mode_order": MODES, "tested_edges": 4*q-2, "packets": [left, right],
        "common_moments": combined, "four_q_bound": minimum >= 4*q,
        "strict_control_separation": {key: minimum > min(value)
                                      for key, value in combined.items() if key != "literal"},
    }, {"packet_edges": [le, re], "odd_rows": [lr, rr]}


def bbp_coeff(n):
    k = 8*n
    return Fraction(4, k+1) - Fraction(2, k+4) - Fraction(1, k+5) - Fraction(1, k+6)


def atan_partials(base, parity, last):
    term, power, prefix = 0, base, Fraction()
    for n in range(last+1):
        threshold = (1 << (14+4*n))*(n+1)**3
        while power < threshold or term % 2 != parity:
            prefix += Fraction((-1)**term, (2*term+1)*power)
            term, power = term+1, power*base*base
        yield prefix


def pi_scan(stage, limits, heartbeat):
    lo, hi = limits
    coefficients = [bbp_coeff(n) for n in range(hi+1)]
    last_den = lcm(*(c.denominator for c in coefficients))
    precision = 4*hi+last_den.bit_length()+128
    pi_box = machin_box(precision//4+8, precision//14+8)
    require((pi_box[1]-pi_box[0])*last_den*(1 << (4*hi+128)) < 1,
            "insufficient Machin precision for the control lattice")
    at5 = atan_partials(5, 0, hi)
    at239 = atan_partials(239, 1, hi)
    spikes = (26, 48, 96, 192, 384, 768)
    control = 3 + sum((Fraction(8, 16**s) for s in spikes), Fraction())
    head, den, prev, prev_model = Fraction(), 1, None, None
    rows = []
    for n, m5, m239 in zip(range(hi+1), at5, at239):
        if n % 48 == 0:
            heartbeat("row-" + str(n))
        coef = coefficients[n]
        head, den = 16*head+coef, lcm(den, coef.denominator)
        require(den % 2 == 1, "BBP lattice not odd")
        scaled = tuple(x*(1 << (4*n)) for x in pi_box)
        beta = Fraction(1, 64*(n+1)**2)
        require(0 < scaled[0]-head < scaled[1]-head < beta, "BBP tail enclosure")
        machin = (16*m5-4*m239)*(1 << (4*n))
        require(machin <= scaled[1] and scaled[1]-machin < Fraction(1, 512*(n+1)**3),
                "unadjusted Machin tail enclosure")
        digit = certified_cell(scaled) % 16
        exact = certified_cell(scaled, offset=Fraction(1, 2))
        rounded = nearest(head)
        crossing = exact-rounded
        require(crossing in (0, 1), "BBP rounding crossing")
        num = int(den*head)
        require(num == den*head, "BBP numerator lattice")
        residue = num % (16*den)
        guard = 9*den <= 8*residue <= 11*den
        odd = den <= 2*(num % (2*den)) < 3*den
        require(odd == bool(rounded % 2), "rounded parity class")

        # The cylinder is evaluated at the fixed truncation past both ranges.
        # Subtract the literal tail and choose the lower lattice point.
        model_scaled = control*(1 << (4*n))
        model_num = certified_cell(tuple(model_scaled+head-x for x in reversed(scaled)), den)
        model_head = Fraction(model_num, den)
        model_m = nearest(model_scaled)
        model_r = nearest(model_head)
        model_cross = model_m-model_r
        model_guard = 9*den <= 8*(model_num % (16*den)) <= 11*den
        if n >= lo:
            increment = rounded-16*prev[0]
            true_increment = exact-16*prev[1]
            if guard:
                require((digit, increment, true_increment, prev[2], crossing) ==
                        (1, 1, 1, 0, 0), "guard implication")
            rows.append({
                "n": n, "guard": guard, "odd": odd, "crossing_here": crossing,
                "crossing_either": bool(crossing or prev[2]),
                "machin_rounding_crossing": exact-nearest(machin),
                "digit": digit, "signed_increment": true_increment,
                "model_guard": model_guard, "model_odd": bool(model_r % 2),
                "model_crossing_either": bool(model_cross or prev_model),
                "model_unadjusted_machin_clears": 0 <= model_scaled-machin
                                                 < Fraction(1, 512*(n+1)**3),
            })
        prev = (rounded, exact, crossing)
        prev_model = model_cross
    even = [row for row in rows if row["n"] % 2 == 0]
    odd_count = sum(row["odd"] for row in even)
    model_odd = sum(row["model_odd"] for row in even)
    guarded = [row["n"] for row in even if row["guard"]]
    summary = {
        "range": limits, "even_rows": len(even), "odd_quotients": odd_count,
        "even_quotients": len(even)-odd_count, "guarded_even": guarded,
        "guarded_all": [row["n"] for row in rows if row["guard"]],
        "crossing_rows": [row["n"] for row in rows if row["crossing_here"]],
        "machin_crossing_rows": [row["n"] for row in rows if row["machin_rounding_crossing"]],
        "even_pairs_crossing": sum(row["crossing_either"] for row in even),
        "parity_bound": 8*min(odd_count, len(even)-odd_count) >= len(rows),
        "control_parity_bound": 8*min(model_odd, len(even)-model_odd) >= len(rows),
        "control_odd_quotients": model_odd,
        "control_guarded_even": [row["n"] for row in even if row["model_guard"]],
        "control_even_pairs_crossing": sum(row["model_crossing_either"] for row in even),
        "control_machin_clears": sum(row["model_unadjusted_machin_clears"] for row in rows),
    }
    return summary, rows

BASES = (2, 3, 4, 6, 8, 9, 12, 10)


def point_numerators(base, t, low, high, den):
    points = []
    for n in range(t, 2*t):
        power = base**n
        q, a = divmod(power*low, den)
        other_q, b = divmod(power*high, den)
        require(q == other_q, "unresolved orbit point")
        points.append((a, b, n))
    points.sort()
    require(all(a[1] <= b[1] for a, b in zip(points, points[1:])), "unresolved orbit order")
    return points


def minimum_arc(points, den):
    size = len(points)
    extended = points + [(a+den, b+den, n) for a, b, n in points]
    best = None
    right_min = size*den
    for i, (a, b, _) in enumerate(points):
        for j in range(i, i+size):
            a2, b2, _ = extended[j]
            k = size-(j-i+1)
            left, right = size*(a2-a)+k*den, size*(b2-b)+k*den
            candidate = (left, right, i, j, k, a2-a, b2-b)
            if best is None or candidate < best:
                best = candidate
            right_min = min(right_min, right)
    require(best[1] == right_min, "no common minimizing arc at both endpoints")
    _, _, i, j, missing, ell_lo, ell_hi = best
    hit = [p[2] for p in extended[i:j+1]]
    return (best[0], best[1]), missing, (ell_lo, ell_hi), min(hit), max(hit)


def scaled_distances(base, n, low, high, den):
    # Return A_n at the two endpoints. Certify a single linear piece.
    power = base**n
    a, b = (base-1)*power*low, (base-1)*power*high
    m = (2*a+den)//(2*den)
    require(m == (2*b+den)//(2*den), "unresolved nearest integer")
    a, b = a-m*den, b-m*den
    require(a*b >= 0, "distance changes sign across enclosure")
    return power*abs(a), power*abs(b)


def window(base, t, low, high, den):
    points = point_numerators(base, t, low, high, den)
    w, missing, ell, s, last = minimum_arc(points, den)
    left_h = s-t
    inverse_scale = (base**(missing+1)+1)*base
    tested_inverse = 2*missing < t-1 and inverse_scale*max(ell) < den
    require(tested_inverse == (2*missing < t-1 and inverse_scale*min(ell) < den),
            "unresolved inverse gate")
    distances = {p: scaled_distances(base, p, low, high, den) for p in range(t, 2*t)}
    sharp_equal_at_zero = False
    for h in range(t):
        power = base**(2*h)
        span = base**(t-1-h)
        sharp_scale = power*span*base*(base-1)
        for k in (0, 1):
            delta = w[k]-h*den
            an = distances[t+h][k]
            require(delta*power <= t*an, "forward window test")
            require(delta*sharp_scale <= t*an*(span-1), "sharp forward window test")
        if h == 0:
            sharp_equal_at_zero = all(w[k]*sharp_scale == t*distances[t][k]*(span-1)
                                      for k in (0, 1))
    if tested_inverse:
        for k in (0, 1):
            require(distances[s][k] <= base**(2+missing+left_h)*ell[k], "inverse window test")
            require(distances[s][k]*(base**(last-s)-1) <=
                    base**s*(base-1)*ell[k], "sharp inverse window test")
    under_floor = [p for p, pair in distances.items() if 2*(base-1)*max(pair) < 5*den]
    require(all(2*(base-1)*min(pair) >= 5*den for p, pair in distances.items()
                if p not in under_floor), "unresolved scaled floor comparison")
    return {
        "b": base, "T": t, "W_bounds": [str(Fraction(v, den)) for v in w],
        "M": missing, "first_hit": s, "last_hit": last, "inverse_tested": tested_inverse,
        "forward_checks": t, "sharp_equal_at_zero": sharp_equal_at_zero, "below_floor_at": under_floor,
    }


def e_windows(stage, limits, heartbeat):
    num, den = 1, 1
    for m in range(1, 241):
        num, den = m*num+1, m*den
    detail, summary = [], {}
    for base in BASES:
        heartbeat("base-" + str(base))
        result, control = [], []
        for t in limits:
            result.append(window(base, t, num, num+1, den))
            rational = window(base, t, 1, 1, base**(2*t+4+t.bit_length()))
            require(rational["inverse_tested"] and rational["sharp_equal_at_zero"],
                    "sharp rational fixture")
            control.append(rational)
        detail.extend([result, control])
        summary[str(base)] = {
            "T": limits, "inverse_tests": sum(row["inverse_tested"] for row in result),
            "rational_inverse_tests": len(control),
            "forward_checks": sum(row["forward_checks"] for row in result),
            "below_floor_at": sorted({p for row in result for p in row["below_floor_at"]}),
            "min_M": min(row["M"] for row in result),
            "max_M": max(row["M"] for row in result),
            "W_bounds_at_last_T": result[-1]["W_bounds"],
        }
    return summary, detail


COMPUTE = {"p63-quad": quad, "p63-ln2": ln2, "p63-pi": pi_scan, "p63-e": e_windows}


def phase_root():
    return Path.home().joinpath("NormalityRuns", "phase63")


def within(path, directory):
    allowed = phase_root().joinpath(directory)
    require(allowed.resolve() == allowed and path.resolve().is_relative_to(allowed),
            "path must stay under phase63/" + directory)


def metadata(job):
    return {"base_revision": BASE_REVISION, "evidence": LABEL, "job": job, "stages": STAGES,
            "limits": JOBS[job], "caps": CAPS, "stop": STOP, "worker_sha256": audited_source(),
            "negative_fixtures_rejected": len(NEGATIVES)}


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)


def configure_db(db):
    db.execute("PRAGMA page_size=4096")
    require(db.execute("PRAGMA page_size").fetchone() == (CAPS["sqlite_page_bytes"],), "SQLite page size")
    require(db.execute("PRAGMA max_page_count=4096").fetchone() == (CAPS["sqlite_pages"],), "SQLite page cap")
    db.execute("PRAGMA journal_mode=DELETE")
    db.execute("PRAGMA synchronous=FULL")


def setup(db, meta):
    configure_db(db)
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS metadata (id INTEGER PRIMARY KEY CHECK(id=1), body BLOB)")
        db.execute("CREATE TABLE IF NOT EXISTS stage "
                   "(idx INTEGER PRIMARY KEY, name TEXT UNIQUE, summary BLOB, detail BLOB, "
                   "sha256 TEXT, elapsed_ns INTEGER)")
        db.execute("INSERT OR IGNORE INTO metadata VALUES (1, ?)", (canonical(meta),))


def read_rows(db, meta):
    require(db.execute("SELECT body FROM metadata WHERE id=1").fetchone() == (canonical(meta),),
            "checkpoint manifest mismatch")
    rows = db.execute("SELECT idx,name,summary,detail,sha256,elapsed_ns FROM stage ORDER BY idx").fetchall()
    require(len(rows) <= len(STAGES), "unexpected checkpoint rows")
    for expected, (index, name, summary, detail, sha, _) in enumerate(rows):
        require(index == expected and name == STAGES[expected], "checkpoint order mismatch")
        require(digest(summary+detail) == sha, "checkpoint payload mismatch")
    return rows


def checkpoint_ids(rows):
    return [[row[1], row[4], row[5]] for row in rows]


def packet(meta, rows):
    require(len(rows) == len(STAGES), "incomplete packet")
    return {"metadata": meta, "stages": [
        {"name": row[1], "summary": json.loads(row[2]), "detail_sha256": digest(row[3]),
         "sha256": row[4]} for row in rows]}


def compute_row(meta, index, heartbeat):
    name = STAGES[index]
    start = monotonic_ns()
    summary, detail = COMPUTE[meta["job"]](name, meta["limits"][name], heartbeat)
    summary, detail = canonical(summary), canonical(detail)
    return index, name, summary, detail, digest(summary+detail), monotonic_ns()-start


def integrity(db):
    require(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite integrity check")
    require(db.execute("PRAGMA page_count").fetchone()[0] <= CAPS["sqlite_pages"], "SQLite cap")


def seal(db, destination):
    integrity(db)
    require(not destination.exists(), "snapshot already exists")
    tmp = destination.with_name(f"{destination.name}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with closing(sqlite3.connect(tmp)) as target:
            configure_db(target)
            db.backup(target)
        with closing(readonly(tmp)) as copy:
            integrity(copy)
        os.chmod(tmp, 0o444)
        os.link(tmp, destination)
    finally:
        tmp.unlink(missing_ok=True)


def beat(workdir, stage, progress):
    path = workdir.joinpath("heartbeat.json")
    tmp = workdir.joinpath("heartbeat.tmp")
    with os.fdopen(os.open(tmp, os.O_CREAT | os.O_WRONLY | os.O_TRUNC | os.O_NOFOLLOW, 0o600),
                   "wb") as fp:
        fp.write(canonical({"pid": os.getpid(), "monotonic_ns": monotonic_ns(),
                            "stage": stage, "progress": progress}))
    tmp.replace(path)


def run_or_seal(args, meta):
    path = args.path
    within(path, "jobs")
    require(path != phase_root().joinpath("jobs"), "job requires its own directory")
    path.mkdir(exist_ok=True)
    checkpoint = path.joinpath("checkpoint.sqlite")
    require(not checkpoint.is_symlink(), "checkpoint path is a symlink")
    lock = path.joinpath("writer.lock")
    with os.fdopen(os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600), "a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(args.action == "run" or checkpoint.is_file(), "checkpoint required")
        with closing(sqlite3.connect(checkpoint)) as db:
            setup(db, meta)
            rows = read_rows(db, meta)
            if args.action == "seal":
                require(args.snapshot is not None, "snapshot path required")
                within(args.snapshot, "snapshots")
                require(len(rows) == len(STAGES), "cannot seal incomplete checkpoint")
                seal(db, args.snapshot)
                emit({"snapshot": args.snapshot.name, "integrity_check": "ok", "mode": "0444",
                      "bytes": args.snapshot.stat().st_size,
                      "sha256": digest(args.snapshot.read_bytes()), "stages": checkpoint_ids(rows)})
                return
            emit({"event": "opened", "pid": os.getpid(), "retained": checkpoint_ids(rows)})
            limit = min(len(STAGES), len(rows)+args.stages)
            for index in range(len(rows), limit):
                stage = STAGES[index]
                beat(path, stage, "started")
                row = compute_row(meta, index, lambda progress: beat(path, stage, progress))
                with db:
                    db.execute("INSERT INTO stage VALUES (?,?,?,?,?,?)", row)
                beat(path, stage, "committed")
                emit({"event": "committed", "checkpoint": checkpoint_ids([row])[0]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=JOBS)
    parser.add_argument("action", choices=("manifest", "run", "seal", "export", "replay"))
    parser.add_argument("path", type=Path, nargs="?")
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--stages", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    clamp(JOBS[args.job]["cpu"])
    meta = metadata(args.job)
    if args.action == "manifest":
        emit(meta)
        return
    manifest = phase_root().joinpath("manifests", args.job + ".json")
    within(manifest, "manifests")
    require(manifest.read_bytes() == canonical(meta), "preregistration mismatch")
    require(args.path is not None, "input path required")
    if args.action == "export":
        within(args.path, "snapshots")
        require(args.path.stat().st_mode & 0o777 == 0o444, "snapshot is not sealed")
        with closing(readonly(args.path)) as db:
            integrity(db)
            emit(packet(meta, read_rows(db, meta)))
    elif args.action == "replay":
        within(args.path, "receipts")
        rows = [compute_row(meta, index, lambda _: None) for index in range(len(STAGES))]
        result = canonical(packet(meta, rows))
        require(result == args.path.read_bytes(), "replay differs")
        emit({"evidence": LABEL, "job": args.job, "verified": True, "stages": STAGES,
              "negative_fixtures_rejected": len(NEGATIVES), "packet_sha256": digest(result)})
    else:
        run_or_seal(args, meta)


if __name__ == "__main__":
    main()
