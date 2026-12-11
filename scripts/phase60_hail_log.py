"""Phase 60 logarithm packets on the Phase 59 base-4 row grid."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path


STAGES = ("9", "27", "81", "243", "729", "2187")
PARAMETERS = {"shift_numerators": list(range(9)), "shift_denominator": 9,
              "separation_thresholds": ["1/5", "4/17"], "entropy_bits": 64,
              "independent_terminal_padding": 96, "cantor_digits": "1 + parity(popcount(index-1))"}
OLD = run_path(str(Path(__file__).with_name("phase59_hail_log.py")))
floor, strict_floor = OLD["floor"], OLD["strict_floor"]
check = OLD["check"]


def digit(lo, hi, shift):
    return strict_floor(lo * (4 << shift), hi * (4 << shift))


def dyadic_log(y):
    """Enclose ln(y) for 1 <= y <= 2 by a positive atanh sum."""
    z = F(y - 1, y + 1)
    terms = 48
    power = z
    subtotal = F()
    for j in range(terms):
        subtotal += 2 * power * F(1, 2 * j + 1)
        power *= z * z
    tail = 2 * power * F(1, (2 * terms + 1) * (1 - z * z))
    return subtotal, subtotal + tail


@cache
def log2(x):
    unit = 1 << PARAMETERS["entropy_bits"]
    if x == 1:
        return F(), F()
    k = x.bit_length() - 1
    a, b = dyadic_log(F(x, 1 << k))
    c, d = dyadic_log(F(2))
    return k + F(floor(unit * a * F(1, d)), unit), k - F(floor(-unit * b * F(1, c)), unit)


def joint(rows, c_key, l_key):
    pairs = Counter((row[c_key], row[l_key]) for row in rows if row[c_key] is not None)
    table = [[pairs[c, l] for l in range(4)] for c in range(4)]
    size = sum(pairs.values())
    result = {"rows": size, "table_C_by_L": table, "matches": sum(pairs[d, d] for d in range(4))}
    if not size:
        return result
    lo = hi = F()
    for l in range(4):
        total = sum(pairs[c, l] for c in range(4))
        if not total:
            continue
        lower, upper = log2(total)
        lo += total * lower
        hi += total * upper
        for c in range(4):
            count = pairs[c, l]
            if count:
                lower, upper = log2(count)
                lo -= count * upper
                hi -= count * lower
    lo, hi = lo * F(1, size), hi * F(1, size)
    ref_lo, ref_hi = log2(3)
    uniform_three = all(
        not pairs[l, l] and len({pairs[c, l] for c in range(4) if c != l}) == 1
        for l in range(4))
    comparison = ("equal" if uniform_three else "below" if hi < ref_lo
                  else "above" if lo > ref_hi else "overlap")
    result.update({"H_C_given_L_bits": [str(lo), str(hi)], "log2_3_bits": [str(ref_lo), str(ref_hi)],
                   "comparison_to_log2_3": comparison})
    return result


def census(rows, h):
    masks = [row["match_mask"] for row in rows]
    raw = {}
    for multiplier in ("1", "3"):
        counts = Counter(row["rounded"][multiplier] for row in rows)
        raw[multiplier] = {"counts_residue_0_to_3": [counts[d] for d in range(4)],
                           "frequency_minus_one_quarter": [
                               str(F(counts[d], len(rows)) - F(1, 4)) for d in range(4)]}
    return {"size": len(rows),
            "genuine_counts_j0_to_8": [sum(mask >> j & 1 for mask in masks) for j in range(9)],
            "match_masks_in_row_order": masks,
            "short_matches": [row["i"] for row in rows if row["short"] == row["L"]],
            "eligible_short_matches": [row["i"] for row in rows
                                       if row["short"] == row["L"] and 0 in row["next_labels"][:h]],
            "false_short_matches": [row["i"] for row in rows
                                    if row["short"] == row["L"] and not row["match_mask"] & 1],
            "clock_3h_0": [row["i"] for row in rows if row["clock_3h_0"]],
            "clock_3h_minus3_00": [row["i"] for row in rows if row["clock_3h_minus3_00"]],
            "joint_integer_ray_heads": [row["i"] for row in rows if row["integer_ray_heads"]],
            "raw_rounded_head": raw,
            "separated_counts": [sum(row["separated"][k] for row in rows) for k in range(2)],
            "cover_miss_counts": [sum(row["separated"][k] and not row["match_mask"] for row in rows)
                                  for k in range(2)],
            "joint": {name: joint(rows, key, "L") for name, key in (
                ("native", "C"), ("BA268_original", "BA268_original"),
                ("BA268_original_clearance", "BA268_original_clearance"),
                ("BA268_enlarged", "BA268_enlarged"), ("one_third", "one_third"), ("Cantor", "Cantor"))},
            }


def ternary_distance_test(log_lo, log_hi, i, threshold):
    a, b = 3 * (1 << i) * log_lo, 3 * (1 << i) * log_hi
    f = strict_floor(a, b)
    a, b = a - f, b - f
    if a >= threshold and b <= 1 - threshold:
        return True
    check(b <= threshold or a >= 1 - threshold, "separation boundary could not be decided")
    return False


def published_translate(q, start, end, log_lo, log_hi):
    grid = lcm(*(k for k in range(1, (start + 2) // 3 + 1) if gcd(k, 210) == 1))
    if grid == 1:
        return {"grid": grid, "status": "published grid has no nonzero class"}, None
    fresh = 9 * prod(p for p in range(start + 1, 3 * q) if OLD["prime"](p))
    near = strict_floor((grid << start) * log_lo + F(1, 2),
                        (grid << start) * log_hi + F(1, 2))
    if near % grid == 0:
        near += 1
    lift = fresh * ((-near * pow(fresh, -1, grid)) % grid)
    delta = F(lift, grid << start)
    check(lift % grid and delta.numerator % fresh == 0, "BA-268 nonzero CRT lift")
    offset = max(abs(log_lo - F(near, grid << start)), abs(log_hi - F(near, grid << start)))
    last = start - 2
    for i in range(start, end + 1, 2):
        if offset * (1 << i) >= F(1, 200 * q):
            break
        last = i
    return {"grid": grid, "lift": lift, "fresh_anchor_multiplier": fresh,
            "clearance_through": last, "status": "Phase 59 Wave II published CRT grid"}, delta


def compute(stage):
    q = int(stage)
    start, end, w_end = q + 1, 3 * q - 1, 5 * q // 4
    h = (q.bit_length() - 1) // 2 - 1
    depth = end + PARAMETERS["independent_terminal_padding"]
    core = set(OLD["powers_of_three"](depth))
    core_head = sum(F(1, k << k) for k in sorted(core))
    next_core = 3 * max(core)
    core_tail = F(2, next_core << next_core)
    # Include adequate precision for both the original and enlarged BA-268 grids.
    mask = OLD["oddpart"](lcm(*range(1, end + 1)))
    log_lo, log_hi = OLD["atanh_third"](3 * q + mask.bit_length() + 98)
    rem_lo, rem_hi = log_lo - core_head - core_tail, log_hi - core_head
    c_term = [digit(rem_lo - F(j, 9), rem_hi - F(j, 9), end) for j in range(9)]
    l_term = [digit(3 * core_head + F(j, 3), 3 * (core_head + core_tail) + F(j, 3),
                    end + 2 * h) for j in range(9)]
    literal, _ = OLD["taylor_terminals"](end, depth, core)
    check(c_term[0] == literal, "independent literal terminal from the positive Taylor remainder")

    translations = {}
    for name, extended in (("BA268_original", False), ("BA268_enlarged", True)):
        if extended:
            detail, shift = OLD["translate"](q, start, end, log_lo, log_hi, full=True)
        else:
            detail, shift = published_translate(q, start, end, log_lo, log_hi)
        last = detail.get("clearance_through", start - 2)
        term = None if shift is None else digit(rem_lo + shift, rem_hi + shift, end)
        translations[name] = (detail, last, term)

    cantor_depth = end // 2 + 24
    cantor = 0
    for index in range(cantor_depth):
        cantor = 4 * cantor + 1 + (index.bit_count() % 2)
    cantor_lo = F(3 * cantor + 1, 3 << (2 * cantor_depth))
    cantor_hi = F(3 * cantor + 2, 3 << (2 * cantor_depth))
    controls = {
        "one_third": digit(3 * core_head + F(1, 3), 3 * (core_head + core_tail) + F(1, 3), end),
        "Cantor": digit(3 * core_head + cantor_lo, 3 * (core_head + core_tail) + cantor_hi, end),
    }

    rows = []
    denominator, raw_head, remainder_head = 1, 0, 0
    for i in range(1, end + 1):
        next_den = lcm(i, denominator)
        growth, term = next_den // denominator, next_den // i
        raw_head = (2 * growth * raw_head + term) % (4 * next_den)
        remainder_head = (2 * growth * remainder_head + (0 if i in core else term)) % next_den
        denominator = next_den
        if i < start or i % 2:
            continue
        c = [(term >> (end - i)) % 4 for term in c_term]
        l = [(term >> (end + 2 * h - i)) % 4 for term in l_term]
        ahead = [(l_term[0] >> (end + 2 * h - i - 2 * k)) % 4 for k in range(1, h + 1)]
        word = [l[0]] + ahead
        mask = sum((c[j] == l[j]) << j for j in range(9))
        separated = [ternary_distance_test(log_lo, log_hi, i, F(a, b)) for a, b in ((1, 5), (4, 17))]
        check(mask or not any(separated), f"nine-shift separation failed at q={q}, i={i}")
        rounded = {str(m): (2 * m * raw_head + denominator) // (2 * denominator) % 4 for m in (1, 3)}
        row = {"i": i, "n": i // 2, "C": c[0], "L": l[0], "C_shifts": c, "L_shifts": l,
               "match_mask": mask, "short": 4 * remainder_head // denominator,
               "rounded": rounded, "separated": separated, "next_labels": ahead,
               "integer_ray_heads": all(OLD["ray_head"](d, i).denominator == 1 for d in (5, 7)),
               "clock_3h_0": h >= 1 and word == [3] * h + [0],
               "clock_3h_minus3_00": h >= 4 and word[:h - 1] == [3] * (h - 3) + [0, 0]}
        for name, (_, last, term) in translations.items():
            row[name] = None if term is None else (term >> (end - i)) % 4
            if i <= last:
                check(row[name] != l[0], "BA-268 clearance")
            if name == "BA268_original":
                row["BA268_original_clearance"] = row[name] if i <= last else None
        for name, term in controls.items():
            row[name] = (term >> (end - i)) % 4
        check(all(row[key] != l[0] for key in (*controls, "BA268_enlarged")), "matched no-match control")
        rows.append(row)

    window_rows = [row for row in rows if row["i"] <= w_end]
    window, packet = census(window_rows, h), census(rows, h)
    for key, count in (("clock_3h_0", h + 1), ("clock_3h_minus3_00", h - 1)):
        window[key + "_entirely_inside"] = [i for i in window[key] if i + 2 * (count - 1) <= w_end]
        packet[key + "_entirely_inside"] = [i for i in packet[key] if i + 2 * (count - 1) <= end]
    check(packet["genuine_counts_j0_to_8"][0] == {9: 2, 27: 12, 81: 24, 243: 56, 729: 192, 2187: 558}[q],
          "native Phase 59 packet count")
    if q == 243:
        check(len(window["joint_integer_ray_heads"]) == 30 and len(packet["joint_integer_ray_heads"]) == 38
              and packet["joint"]["BA268_original"]["matches"] == 52, "q243 published ray and BA-268 fixture")
    if q == 2187:
        check(packet["false_short_matches"] == [5168] and
              next(r for r in rows if r["i"] == 5168)["next_labels"] == [2, 1, 2, 2],
              "known false short hit")
    return {"q": q, "h": h, "B_q": packet, "W_q": window, "rows": rows,
            "BA268_translations": {name: item[0] for name, item in translations.items()}}
