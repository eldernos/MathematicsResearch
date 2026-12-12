"""Odd-part head cycles, signed tail replay and translated controls for log 2."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd, isqrt, lcm


PACKETS = (243, 729, 2187)
GROUPS = ((5, 7), (5, 7, 11), (5, 7, 13), (5, 7, 17), (5, 7, 19),
          (5, 7, 23), (5, 7, 25), (5, 7, 35), (5, 7, 49), (5, 7, 11, 13),
          (5, 7, 11, 13, 17), (5, 7, 11, 13, 17, 19))
STAGES = ("cycles",) + tuple(str(q) for q in PACKETS)
PARAMETERS = {"odd_parts": [5, 101], "excluded": "powers of 3",
              "packets": list(PACKETS), "groups": [list(g) for g in GROUPS],
              "reference": {"packet": 243, "even_starts": [244, 288], "truncation": 450},
              "dyadic_boundary_control": [224, 225, 226, 227, 228, 229],
              "extra_shifted_fixture_parts": [343, 355], "shifted_window_alpha": [5, 4],
              "other_tail_lookahead": 32, "translate_atanh_bits": 6800}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def pair(x):
    return [x.numerator, x.denominator]


def power_three(d):
    while d % 3 == 0:
        d //= 3
    return d == 1


PARTS = tuple(d for d in range(5, 102, 2) if not power_three(d))


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def zero_period(modulus, residues):
    if not residues:
        return 1
    r = set(residues)
    anchor = min(r)
    return next(k for k in sorted({modulus, *(x - anchor for x in r if x > anchor)})
                if modulus % k == 0 and all((x + k) % modulus in r for x in r))


def cycle(d):
    order = next(k for k in range(1, d) if pow(2, k, d) == 1)
    inverse = pow(2, -1, d)
    seen, values = {}, []
    x = 1 % order
    j = 0
    while (x, j % order) not in seen:
        seen[x, j % order] = j
        values.append(pow(inverse, (d * x + j) % order, d))
        x, j = 2 * x % order, j + 1
    state_mu = seen[x, j % order]
    block = values[state_mu:]
    period = next(k for k in divisors(len(block))
                  if all(v == block[i % k] for i, v in enumerate(block)))
    mu = state_mu
    while mu and values[mu - 1] == block[(mu - 1 - state_mu) % period]:
        mu -= 1
    prefix = []
    s = 0
    for j in range(mu + period):
        s = (s + (values[j] if j < mu else block[(j - state_mu) % period])) % d
        prefix.append(s)
    drift = sum(block[:period]) % d
    multiplier = d // gcd(d, drift)
    head_period = period * multiplier
    zeros = []
    g = gcd(d, drift)
    for j in range(mu, mu + period):
        if prefix[j] % g == 0:
            lift = (-prefix[j] // g) * pow(drift // g, -1, multiplier) % multiplier
            zeros.append((j + period * lift) % head_period)
    transient = [j for j in range(mu) if prefix[j] == 0]
    # Independent jump using the unreduced exponent and a direct prefix sum.
    for j in range(min(mu + 2 * period + 1, 150)):
        v = pow(inverse, (d << j) + j, d)
        check(v == (values[j] if j < mu else block[(j - state_mu) % period]), "term cycle")
        if j == 0:
            t = 0
        t = (t + v) % d
        check((t == 0) == (j in transient if j < mu else j % head_period in zeros),
              "zero residues")
    return {"term_preperiod": mu, "term_period": period, "head_period": head_period,
            "term_order": order, "cycle_drift": drift,
            "zero_minimal_period": zero_period(head_period, zeros),
            "zero_transient_J": transient, "zero_residues_J": sorted(zeros)}


def common(records, group, offsets=None):
    offsets = (0,) * len(group) if offsets is None else offsets
    modulus, residues = 1, [0]
    for d, offset in zip(group, offsets):
        record = records[d]
        p = record["head_period"]
        g = gcd(modulus, p)
        combined = lcm(modulus, p)
        inverse = pow(modulus // g, -1, p // g)
        residues = sorted({(x + modulus * ((y - offset - x) // g * inverse % (p // g))) % combined
                           for x in residues for y in record["zero_residues_J"]
                           if (y - offset - x) % g == 0})
        modulus = combined
    mu = max(records[d]["term_preperiod"] - offset for d, offset in zip(group, offsets))
    transient = [j for j in range(mu) if all(
        (j + offset in records[d]["zero_transient_J"] if j + offset < records[d]["term_preperiod"] else
         (j + offset) % records[d]["head_period"] in records[d]["zero_residues_J"])
                 for d, offset in zip(group, offsets))]
    return {"group": list(group), "from_J": mu, "common_period": modulus,
            "zero_minimal_period": zero_period(modulus, residues),
            "residues": residues, "transient_J": transient}


def shifted_windows(records):
    alpha = F(*PARAMETERS["shifted_window_alpha"])
    records = {**records, **{d: cycle(d) for d in PARAMETERS["extra_shifted_fixture_parts"]}}
    geometries = []
    for ds in ((5, 7), *((5, 7, d) for d in PARTS if d not in (5, 7)), (5, 7, 343, 355)):
        # Relative to 5, every coefficient must be in (5 alpha/2, 10/alpha).
        # For d at most 355, the next offsets outside [-10,10] already miss this strip.
        options = [tuple((k, F(d << max(k, 0), 1 << max(-k, 0))) for k in range(-10, 11)
                         if 5 * alpha * (1 << max(-k, 0)) < 2 * (d << max(k, 0))
                         and alpha * (d << max(k, 0)) < 10 * (1 << max(-k, 0))) for d in ds[1:]]
        for choices in product(*options):
            offsets = (0, *(k for k, _ in choices))
            coefficients = [F(5), *(coefficient for _, coefficient in choices)]
            lo, hi = max(coefficients), F(2 * min(coefficients), alpha)
            if lo >= hi:
                continue
            result = common(records, ds, offsets)
            result.update({"offsets": list(offsets), "open_q_over_2J_interval": [pair(lo), pair(hi)]})
            geometries.append(result)
    checks = [([5, 7, 23], [0, 0, -2], 221), ([5, 7, 343, 355], [0, 0, -6, -6], 5)]
    for ds, offsets, j in checks:
        check(any(r["group"] == ds and r["offsets"] == offsets
                  and j % r["common_period"] in r["residues"] for r in geometries),
              "shifted positive geometry and CRT class")
    check(not any(r["group"] in ([5, 7, 11], [5, 7, 13], [5, 7, 17]) and r["residues"]
                  for r in geometries), "shifted incompatible controls")
    return geometries


def head_index(d, i):
    return (i // d).bit_length() - 1


def raw_head(d, i):
    return sum((F(1 << (i - (d << j)), d << j) for j in range(head_index(d, i) + 1)), F())


def signed_cell(lo, hi):
    a = (4 * lo.numerator) // lo.denominator
    b = -((-4 * hi.numerator) // hi.denominator) - 1
    check(lo < hi and a == b, "ambiguous signed quarter cell")
    return a


def rounded_log(q, i):
    # log 2 = 2 atanh(1/3); all round-down errors and the omitted tail are enclosed.
    bits = PARAMETERS["translate_atanh_bits"]
    unit = 1 << bits
    s, k, power = 0, 0, 3
    while (2 * k + 1) * power <= 2 * unit:
        s += 2 * unit // ((2 * k + 1) * power)
        power *= 9
        k += 1
    scale = 1 << (bits - i)
    lo = (2 * q * s + scale) // (2 * scale)
    hi = (2 * q * (s + k + 2) + scale - 1) // (2 * scale)
    check(lo == hi, "rounding the BA-260 origin")
    return lo


def compute_packet(q):
    start, stop = q + 1, 3 * q - 1
    cores = set()
    k = 3
    while k <= stop + 34:
        cores.add(k)
        k *= 3
    records = {d: cycle(d) for d in PARTS}
    groups = GROUPS + tuple(combinations(PARTS[:8], 3))
    distinct_groups = tuple(dict.fromkeys(groups))
    overlaps = {"-".join(map(str, ds)): [0, None, None, 0, 0] for ds in distinct_groups}
    overlap_i = {key: [] for key in overlaps}
    # Width is number of even starts, not the span between endpoints of a disjoint union.
    for i in range(start, stop + 1, 2):
        js = {d: head_index(d, i) for d in PARTS}
        z = {d for d, j in js.items() if j >= 0 and
             (j in records[d]["zero_transient_J"] if j < records[d]["term_preperiod"] else
              j % records[d]["head_period"] in records[d]["zero_residues_J"])}
        for ds, row in zip(distinct_groups, overlaps.values()):
            if all(d in z for d in ds):
                overlap_i["-".join(map(str, ds))].append(i)
                row[0] += 1
                row[1] = i if row[1] is None else row[1]
                row[2] = i
                row[3] += len({js[d] for d in ds}) == 1
                row[4] += all(i >= (d << js[d]) + js[d] for d in ds)
    for key, row in overlaps.items():
        runs = []
        for i in overlap_i[key]:
            if runs and i == runs[-1][-1] + 2:
                runs[-1][1] = i
            else:
                runs.append([i, i])
        row.append(runs)
    e, r, z = 1, 0, 0
    g = 0
    counts = Counter()
    fixture = []
    composite = {}
    stream = sha256()
    translate_last = start + 2 * (start // 4)
    for i in range(1, stop + 1):
        new_e = lcm(e, i)
        d = i // (i & -i)
        active = i not in cores
        filtered = active and d not in (5, 7)
        r = (2 * r * (new_e // e) + (new_e // i if active else 0)) % new_e
        z = (2 * z * (new_e // e) + (new_e // i if filtered else 0)) % new_e
        g = 2 * g * (3 if not active else 1) + (not active)
        e = new_e
        if i < start or i % 2:
            continue
        if i == start:
            modulus = e
            for p in (2, 3, 5, 7):
                while modulus % p == 0:
                    modulus //= p
            origin = -rounded_log(modulus, i) % modulus
            anchors = 9
            for p in range(i - 1, translate_last + 2, 2):
                if all(p % j for j in range(3, isqrt(p) + 1, 2)):
                    anchors *= p
            representative = anchors * (origin * pow(anchors, -1, modulus) % modulus)
            check(representative % anchors == 0 and representative % modulus == origin
                  and gcd(anchors, modulus) == 1 and origin != 0, "BA-260 anchors")
            check(20 * q * (1 << (translate_last - start)) < 2 * modulus,
                  "BA-260 exponential clearance")
        n = 450 if q == 243 and i <= 288 else i + 32
        tail_r, tail_z = F(), F()
        for k in range(i + 1, n + 1):
            if k not in cores:
                term = F(1, (k << (k - i)))
                tail_r += term
                if k // (k & -k) not in (5, 7):
                    tail_z += term
        error = F(1, (n + 1) << (n - i))
        lo_r, lo_z = F(r, e) + tail_r, F(z, e) + tail_z
        cell_r, cell_z = signed_cell(lo_r, lo_r + error), signed_cell(lo_z, lo_z + error)
        gi, qi = g * 4, q
        if i + 2 in cores:
            gi, qi = 3 * gi + 1, 3 * q
        label = (3 * gi // qi) % 4
        counts["rows"] += 1
        counts["literal_hits"] += cell_r % 4 == label
        counts["filtered_hits"] += cell_z % 4 == label
        counts["digit_changes"] += (cell_r - cell_z) % 4 != 0
        f5, f7 = raw_head(5, i), raw_head(7, i)
        check((F(r - z, e) - f5 - f7).denominator == 1, "odd part decomposition")
        simultaneous = f5.denominator == f7.denominator == 1
        check(simultaneous == (i in overlap_i["5-7"] and all(
            i >= (d << head_index(d, i)) + head_index(d, i) for d in (5, 7))),
            "actual head cancellation")
        translated = None
        if i <= translate_last:
            shift = F((origin << (i - start)) % modulus, modulus)
            cr = signed_cell(lo_r + shift, lo_r + shift + error)
            cz = signed_cell(lo_z + shift, lo_z + shift + error)
            counts["translated_rows"] += 1
            counts["translated_literal_hits"] += cr % 4 == label
            counts["translated_filtered_hits"] += cz % 4 == label
            counts["literal_hits_in_translate_window"] += cell_r % 4 == label
            counts["filtered_hits_in_translate_window"] += cell_z % 4 == label
            translated = [cr, cz]
        if q == 243 and i <= 288:
            direct_r = sum((F(1 << i, k << k) for k in range(1, 451) if k not in cores), F())
            direct_z = sum((F(1 << i, k << k) for k in range(1, 451) if k not in cores
                            and k // (k & -k) not in (5, 7)), F())
            check(simultaneous and (direct_r - lo_r).denominator == 1
                  and (direct_z - lo_z).denominator == 1, "independent truncation 450")
            if i == start:
                for d in (15, 21, 25, 35, 45, 49, 63, 75, 77, 91, 95, 99):
                    head = raw_head(d, i)
                    composite[str(d)] = pair(head % 1)
                check(any(n != 0 for n, _ in composite.values()), "composite multiple survives")
            fixture.append([i, cell_r, cell_z, label, translated,
                            pair(lo_r), pair(lo_z), pair(error),
                            pair(tail_r - tail_z), pair(tail_r - tail_z + error)])
        if simultaneous:
            counts["joint_head_zero_rows"] += 1
            counts["joint_zero_literal_hits"] += cell_r % 4 == label
            counts["joint_zero_filtered_hits"] += cell_z % 4 == label
            counts["joint_zero_digit_changes"] += (cell_r - cell_z) % 4 != 0
        stream.update((json.dumps([i, pair(lo_r), pair(lo_z), pair(error), cell_r, cell_z,
                                   label, simultaneous, translated]) + "\n").encode())
    check(counts["translated_literal_hits"] == 0, "published BA-260 failure")
    check(counts["joint_head_zero_rows"] == overlaps["5-7"][4], "integer overlap count")
    return {"counts": dict(counts), "joint_even_start_overlaps": overlaps,
            "overlap_columns": ["modular_count", "first", "last", "same_J_count",
                                "integer_head_count", "modular_runs"],
            "q243_rows": fixture, "q243_composite_subheads_mod1": composite,
            "translate": {"window": [start, translate_last], "modulus": modulus,
                          "numerator": representative, "anchor_multiplier": anchors},
            "row_stream_sha256": stream.hexdigest()}


def compute(stage, dependency):
    if stage != "cycles":
        return compute_packet(int(stage))
    records = {d: cycle(d) for d in PARTS}
    groups = GROUPS + tuple(combinations(PARTS[:8], 3))
    jointly = [common(records, ds) for ds in dict.fromkeys(groups)]
    first = jointly[0]
    check(first["common_period"] % 12 == 0 and all(
        j % first["common_period"] in first["residues"]
        for j in range(5, 5 + first["common_period"], 12)), "5,7 base fixture")
    check(4 % first["common_period"] not in first["residues"], "adjacent adverse J")
    boundary = [[i, pair(raw_head(5, i) % 1), pair(raw_head(7, i) % 1)]
                for i in PARAMETERS["dyadic_boundary_control"]]
    check(all(f5 == [0, 1] and f7[1] == (1 << (229 - i))
              for i, f5, f7 in boundary), "modular-zero but noninteger dyadic boundary")
    return {"odd_parts": {str(d): result for d, result in records.items()},
            "joint_same_J": jointly, "dyadic_boundary": boundary,
            "shifted_windows_alpha_5_4": shifted_windows(records)}
