"""Nine-shift literal logarithm cells and inherited-head controls."""

from collections import Counter
from fractions import Fraction as F
from hashlib import shake_256
from math import gcd, isqrt, lcm, prod


CONTRACT = {"packets": [27, 81, 243, 729, 2187], "shift_numerators": list(range(9)),
            "discovery": [27, 81, 243], "holdout": [729, 2187],
            "fair_sample": "one SHAKE-256 cylinder, seed Phase 61 fair Cantor v1, MSB first"}
ORIGINS = ("literal", "one-third", "fair-Cantor", "B2-coupled", "BA-268")
MULTIPLIERS = (1, 3)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cut(lo, hi):
    a, b = lo // 1, -((-hi) // 1) - 1
    require(lo < hi and a == b, "unresolved open interval floor")
    return a


def atanh(bits):
    unit = 1 << bits
    power, total, terms = 3, 0, 0
    while (2 * terms + 1) * power <= 2 * unit:
        total += 2 * unit // ((2 * terms + 1) * power)
        power *= 9
        terms += 1
    return F(total, unit), F(total + terms + 2, unit)


def stoneham(limit):
    k, indices, head = 3, [], F(0)
    while k <= limit:
        indices.append(k)
        head += F(1, k << k)
        k *= 3
    return indices, head, head + F(2, k << k)


def cantor(core, digits, coupled):
    if coupled:
        prefix = cut(*(3 * (4**digits) * endpoint for endpoint in core))
        word = [1 + ((prefix >> (2 * offset)) & 3 >= 2)
                for offset in range(digits - 1, -1, -1)]
    else:
        seed = shake_256(b"Phase 61 fair Cantor v1").digest((digits + 7) // 8)
        word = [1 + ((seed[k // 8] >> (7 - k % 8)) & 1) for k in range(digits)]
    prefix = 0
    for digit in word:
        prefix = 4 * prefix + digit
    return F(3 * prefix + 1, 3 * 4**digits), F(3 * prefix + 2, 3 * 4**digits)


def translate(q, log):
    i = q + 1
    grid = lcm(*(k for k in range(1, (i + 2) // 3 + 1) if gcd(k, 210) == 1))
    if grid == 1:
        return 0, grid, F(0)
    fresh = 9 * prod(p for p in range(i + 1, 3 * q) if
                     all(p % d for d in range(2, isqrt(p) + 1)))
    near = cut(*(x * (grid << i) + F(1, 2) for x in log))
    near += int(near % grid == 0)
    lift = fresh * (-near * pow(fresh, -1, grid) % grid)
    require(lift % grid != 0 and (lift + near) % grid == 0, "published CRT grid")
    return lift, grid, F(lift, grid << i)


def recover(end, den, log, core):
    """Independent absolute terminal rounding from atanh minus the positive Taylor tail."""
    bits = den.bit_length() + 64
    unit = 1 << bits
    total = count = 0
    for r in range(1, bits + 2):
        term = unit // ((end + r) << r)
        if not term:
            break
        total += term
        count += 1
    a = den * ((log[0] - core) * (1 << end) - F(total + count + 2, unit))
    b = den * ((log[1] - core) * (1 << end) - F(total, unit))
    return cut(a + F(1, 2), b + F(1, 2)), (str(a), str(b))


def inherited_round(head, den, shift, delta, multiplier, half_up):
    # Integer arithmetic on a shared dyadic enclosure for the origin displacement.
    lo, hi, scale = delta
    unit = scale >> shift
    base = (2 * multiplier * head + half_up * den) * unit
    divisor = 2 * den * unit
    a = (base + 2 * multiplier * den * lo) // divisor
    b = (base + 2 * multiplier * den * hi - 1) // divisor
    require(a == b, "ambiguous inherited half-up rounding")
    return a


def ratio_cells(matrix):
    size = sum(map(sum, matrix))
    matches = sum(matrix[j][j] for j in range(4))
    tv = F(sum(abs(12 * matrix[l][c] - size * (l != c))
               for l in range(4) for c in range(4)), 24 * size)
    joint = F(sum(cell * cell for row in matrix for cell in row), size * size)
    conditional = sum(F(sum(cell * cell for cell in row), size * sum(row)) for row in matrix if sum(row))
    return {"L_by_C": matrix, "matches": matches, "TV_U_off": str(tv),
            "joint_collision": str(joint), "conditional_collision": str(conditional)}


def census(rows, labels):
    size = len(rows)
    shifts = []
    for j in range(9):
        table = [[0] * 4 for _ in range(4)]
        hists = {str(b): {name: Counter() for name in
                         ("quarter_carry", "half_up_carry", "raw_signed_lag", "true_signed_lag",
                          "restored_signed_lag")} for b in MULTIPLIERS}
        for labels_row, row in zip(labels, rows):
            table[labels_row[j]][row[j][0]] += 1
            for b, fields in zip(MULTIPLIERS, row[j][1:]):
                for hist, field in zip(hists[str(b)].values(), fields):
                    if field is not None:
                        hist[field] += 1
        shifts.append({**ratio_cells(table), "transports": {
            b: {k: sorted(v.items()) for k, v in h.items()} for b, h in hists.items()}})
    return {"rows": size, "shifts": shifts}


def compute(stage):
    q = int(stage)
    first, end, window = q + 1, 3 * q - 1, 2 * (5 * q // 8)
    precision = end + lcm(*range(1, end + 1)).bit_length() + 96
    log = atanh(precision)
    indices, core_lo, core_hi = stoneham(precision)
    core = (core_lo, core_hi)
    support = set(indices)
    sq = sum(F(1, k << k) for k in indices if k <= q)
    digits = end // 2 + 48
    fair, coupled = (cantor(core, digits, choice) for choice in (False, True))
    lift, grid, translate_by = translate(q, log)
    remainder = {
        "literal": (log[0] - core_hi, log[1] - core_lo),
        "one-third": tuple(3*x + F(1, 3) for x in core),
        "fair-Cantor": tuple(3*x + y for x, y in zip(core, fair)),
        "B2-coupled": tuple(3*x + y for x, y in zip(core, coupled)),
        "BA-268": (log[0] - core_hi + translate_by, log[1] - core_lo + translate_by),
    }
    totals = {name: (lo + core_lo, hi + core_hi) for name, (lo, hi) in remainder.items()}
    totals["literal"] = log
    totals["BA-268"] = tuple(x + translate_by for x in log)
    scale = 1 << precision
    # The inherited head is the native Taylor head plus the total displacement.
    shifts = {name: [[((lo - log[1] - F(j, 9)) * scale) // 1,
                      -((-(hi - log[0] - F(j, 9)) * scale) // 1), scale] for j in range(9)]
              for name, (lo, hi) in totals.items()}
    label_words = [cut(*((3*x + F(j, 3)) * (4 << end) for x in core)) for j in range(9)]
    words = {name: [[cut(*((x - F(j, 9)) * (4*b << end) for x in box)),
                     cut(*((x - F(j, 9)) * (b << (end+1)) for x in box))]
                    for j in range(9) for b in MULTIPLIERS] for name, box in remainder.items()}
    restore_words = {name: [cut(*(x * (b << (end+1)) for x in box)) for b in MULTIPLIERS]
                     for name, box in totals.items()}
    numerators, labels = [], []
    series = {name: [] for name in ORIGINS}
    previous = {}
    head, den, restored = 0, 1, F(0)
    for i in range(1, end + 1):
        head *= 2
        if i not in support:
            new_den = lcm(den, i)
            head = head * (new_den // den) + new_den // i
            den = new_den
        if i < first or i % 2:
            continue
        numerators.append([i, hex(den), hex(head)])
        labels.append([(word >> (end - i)) % 4 for word in label_words])
        restored = F(head, den) + (1 << i) * sq
        for name in ORIGINS:
            row = []
            for j in range(9):
                digit = (words[name][2*j][0] >> (end-i)) % 4
                fields = [digit]
                for slot, b in enumerate(MULTIPLIERS):
                    num = 9 * head - (den << i) * j
                    if name == "BA-268":
                        num += 9 * (den << i) * translate_by
                    if name in ("literal", "BA-268"):
                        raw = (b * num + F(9 * den, 2)) // (9 * den)
                        quarter = (4 * b * num) // (9 * den)
                    else:
                        delta = shifts[name][j]
                        raw = inherited_round(head, den, i, delta, b, 1)
                        quarter = inherited_round(head, den, i, delta, 4*b, 0)
                    quarter_word, twice_word = words[name][2*j+slot]
                    twice = twice_word >> (end-i)
                    truth = (twice + 1) // 2
                    true_quarter = quarter_word >> (end-i)
                    half_carry, quarter_carry = truth - raw, true_quarter - quarter
                    require(half_carry in (0, 1) and quarter_carry in (0, 1),
                            f"Taylor carry range q={q}, i={i}, {name}, j={j}, b={b}")
                    whole = ((restore_words[name][slot] >> (end-i)) + 1) // 2
                    key = name, j, b
                    lag = (None, None, None)
                    if key in previous:
                        a, c, d = previous[key]
                        lag = raw - 4*a, truth - 4*c, whole - 4*d
                    previous[key] = raw, truth, whole
                    fields.append([quarter_carry, half_carry, *lag])
                row.append(fields)
            series[name].append(row)
    recovered, bracket = recover(end, den, log, sq)
    require(recovered == head and restored > 0, "independent atanh terminal numerator")
    for i, d, j in reversed(numerators):
        require(recovered * int(d, 16) == int(j, 16) * den, "backward absolute numerator")
        if i > first:
            old_den = int(numerators[(i-first)//2-1][1], 16)
            value = F(recovered, den) - F(2, i-1) - F(1, i)
            recovered, den = (value * F(old_den, 4)).numerator, old_den
            require((value * F(old_den, 4)).denominator == 1, "integer backward Taylor head")
    w = (window - first) // 2 + 1
    summary = {"q": q, "i_first": first, "i_last": end, "i_window_last": window, "BA268_grid": grid,
               "W_q": {name: census(series[name][:w], labels[:w]) for name in ORIGINS},
               "B_q": {name: census(series[name], labels) for name in ORIGINS}}
    require(summary["B_q"]["literal"]["shifts"][0]["matches"] ==
            {27: 12, 81: 24, 243: 56, 729: 192, 2187: 558}[q], "Phase 60 native match fixture")
    return summary, {"columns": ["C", "per multiplier: quarter carry, half-up carry, raw lag, true lag, restored lag"],
                     "numerators_i_E_J_hex": numerators, "atanh_terminal_bracket": bracket,
                     "L_by_row": labels, "by_origin": series, "BA268_lift": lift}


def statistics(region, origin):
    data = region[origin]
    result = {}
    for j, item in enumerate(data["shifts"]):
        result[f"j{j}.diagonal"] = F(item["matches"], data["rows"])
        for b, hists in item["transports"].items():
            for key, hist in hists.items():
                size = sum(n for _, n in hist)
                for event, predicate in (("positive", lambda x: x > 0), ("nonzero", bool)):
                    result[f"j{j}.b{b}.{key}.{event}"] = F(sum(n for x, n in hist if predicate(x)), size)
    return result


def summarize(stages):
    def contrasts(region):
        values = {origin: statistics(region, origin) for origin in ORIGINS}
        return {key: [v - values[control][key] for control in ORIGINS[1:]]
                for key, v in values["literal"].items()}
    comparison = {}
    for region in ("W_q", "B_q"):
        discovery = [contrasts(stage[region]) for stage in stages[1:3]]
        held = [contrasts(stage[region]) for stage in stages[3:]]
        stable = []
        for key in discovery[0]:
            signs = [(x > 0) - (x < 0) for x in discovery[0][key]]
            if all(sign * x > 0 for sample in discovery for sign, x in zip(signs, sample[key])):
                stable.append({"statistic": key, "sign_literal_minus_controls": signs,
                               "heldout_pass": [all(sign * x > 0 for sign, x in zip(signs, sample[key]))
                                                for sample in held],
                               "literal_minus_control_heldout": [[str(v) for v in sample[key]] for sample in held]})
        comparison[region] = stable
    return {"control_order": ORIGINS[1:], "q27": "BA-268 grid 1; identical origin, identity fixture",
            "candidate_screen_q": [81, 243], "heldout_q": [729, 2187], "candidates": comparison}
