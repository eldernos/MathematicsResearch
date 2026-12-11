"""Exact finite checks for the Phase 58 ternary carry and Pell exchange."""

import ast
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def forbid_inexact(source):
    excluded_names = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if (isinstance(node, (ast.Div, ast.Assert))
                or type(getattr(node, "value", None)).__name__ in excluded_names
                or isinstance(node, ast.Name) and node.id in excluded_names
                or isinstance(node, ast.Attribute) and node.attr in excluded_names
                or isinstance(node, ast.arg) and node.arg in excluded_names
                or isinstance(node, ast.alias) and (node.name.split(".")[-1] in excluded_names
                                                     or node.asname in excluded_names)):
            raise ValueError("inexact or optimization-sensitive syntax")


def check_guard():
    forbid_inexact(Path(__file__).read_bytes())
    for fixture in ("1.0", "1j", "float(1)", "complex(1)", "x.float()", "1 / 2", "assert True",
                    "import math as float", "def f(complex): pass"):
        try:
            forbid_inexact(fixture)
        except ValueError:
            continue
        raise ValueError(f"AST guard accepted {fixture}")


ROOTS = (("sqrt5", 20, 0, 2, 4, 1), ("phi", 5, -1, 1, 1, 1),
         ("sqrt2", 8, 0, 1, 2, 1), ("sqrt8", 32, 0, 2, 4, 4))
SMALL = {5: F(1, 20000), 2: F(1, 350)}
WIDE = F(4, 81), F(1, 2)


def radical_prefix(discriminant, linear, places):
    h = 3**places
    return (isqrt(discriminant * h * h) - linear * h) // 2


def trits(value, length):
    out = [0] * length
    for index in range(length - 1, -1, -1):
        value, out[index] = divmod(value, 3)
    return out


def prefix_data(digits, width):
    """Integer head and scaled low part of the exact square at this cut."""
    h = 3**width
    p = 0
    for digit in digits[:width]:
        p = 3 * p + digit
    columns = [0] * (2 * width + 1)
    support = [(i, a) for i, a in enumerate(digits[:width], 1) if a]
    for i, a in support:
        for j, b in support:
            columns[i + j] += a * b
    head = sum(a * 3**(width - i) for i, a in enumerate(columns[:width + 1]))
    low = sum(a * 3**(2 * width - i) for i, a in enumerate(columns[width + 1:], width + 1))
    check(p * p == h * head + low, "prefix split from direct square")
    return h, p, head, low


def phase_rate(weight, phase):
    mod = 2 * weight
    return F((phase % mod or mod) + (3 * phase % mod or mod), weight)


def replay(word, weight, linear, constant, modulus_on_tail=0):
    """Replay the integral recurrence for a polynomial with leading weight."""
    support = [(i, a) for i, a in enumerate(word, 1) if a]
    columns = [0] * (2 * len(word) + 1)
    for i, a in support:
        for j, b in support:
            columns[i + j] += a * b
    carry = constant
    binary = all(a <= 1 for a in word)
    h, prefix = 1, 0
    carries, norms, phases = [carry], [constant], [constant % (2 * weight)]
    for j, digit in enumerate(word, 1):
        carry = 3 * carry - weight * columns[j] - linear * digit
        h, prefix = 3 * h, 3 * prefix + digit
        norm = constant * h * h - linear * prefix * h - weight * prefix * prefix
        carries.append(carry)
        norms.append(norm)
        phases.append(h * carry % (2 * weight))
        if modulus_on_tail and j > 2 * modulus_on_tail:
            check(columns[j] % 4 == 0, "ordered early/late contribution or late diagonal")
            check((carry - 3 * carries[-2] + linear * digit) % 4 == 0, "outer mod-four law")
            check((carry - carries[-2]) % 2 == 0, "outer mod-two law")
        if binary and not digit and (j % 2 or not word[j // 2 - 1]):
            check(phases[-1] == phases[-2], "regular edge preserves phase")
    return carries, norms, phases, columns


def check_intervals(bits, weight, linear, carries, phases, columns):
    n = len(bits)
    support = sum(bits)
    for m, value in enumerate(carries):
        cap = weight * (F(sum(bits[:m]), 2) + F(3, 4)) + F(linear, 2)
        check(0 < value <= cap, "positive bounded carry")
    column_sum = [0]
    premium_sum = [F(0)]
    for m in range(1, n + 1):
        column_sum.append(column_sum[-1] + columns[m])
        premium_sum.append(premium_sum[-1] + phase_rate(weight, phases[m]))
    error = (6 + F(2 * linear, weight)) * (support + 1)
    for u in range(n + 1):
        for v in range(u, n + 1):
            check(column_sum[v] - column_sum[u] >= premium_sum[v] - premium_sum[u] - error,
                  "all-interval phase inequality")
    return (n + 1) * (n + 2) // 2


def check_carry_models():
    expected = {1: [4, 2], 4: [4, 1, 2, 1, 2, 3, 2, 3]}
    for weight, rates in expected.items():
        mod = 2 * weight
        for g, rate in enumerate(rates):
            a, b = g or mod, (3 * g) % mod or mod
            check(phase_rate(weight, g) == rate, "least positive residue average")
            r, s = 3 * a - b, 3 * b - a
            check(min(r, s) >= 0 and r % mod == s % mod == 0, "legal minimum two-cycle")
            check(F(r + s, 2 * weight) == rate, "two-cycle cost equals bound")

    cases = 0
    for length in (2, 8, 32, 100):
        bits = [0] * (8 * length)
        for pos in (*range(2, 2 * length + 1, 2), 6 * length):
            bits[pos - 1] = 1
        outer = [2 * a for a in bits]
        u = 6 * length
        h, p, head, low = prefix_data(outer, u)
        linear = ((-1 - head) * pow(p, -1, h)) % h or h
        constant, remainder = divmod(1 + linear * p + head, h)
        check(remainder == 0 and linear > 0 and 1 <= constant <= linear, "constructed polynomial")
        check(F(low, h) == 1 - F(1, 3**(2 * length)) + F(4, h), "finite tile square tail")
        disc = linear * linear + 4 * constant
        for m in (u, 8 * length):
            check(radical_prefix(disc, linear, m) == p * 3**(m - u), "genuine floor of tile root")
        carry, norms, phases, columns = replay(bits, 4, 2 * linear, constant)
        check(carry[u:8 * length + 1] == [1, 3] * length + [1], "tile realizes the low cycle")
        check(sum(columns[u + 1:8 * length + 1]) == 2 * length, "tile pair count")
        check(sum(phase_rate(4, g) for g in phases[u + 1:8 * length + 1]) == 2 * length,
              "tile phase count")
        check(0 < norms[u] < h * h, "tile norm has the genuine sign and small size")
        # Check the numerical upper bound on this finite prefix independently.
        cases += check_intervals(bits, 4, 2 * linear, carry, phases, columns)
    return cases


def check_omission_prefixes():
    cases = 0
    for omitted, offset, multiplier in ((0, 1, 1), (1, 0, 2), (2, 0, 1)):
        for seed in ("10010100", "11000101", "00110000", "11110101"):
            bits = list(map(int, 3 * seed))
            n = len(bits)
            h = 3**n
            word = [offset + multiplier * bit for bit in bits]
            p = sum(a * 3**(n - i) for i, a in enumerate(word, 1))
            # Force the final phase into (3/4, 7/8), or (1/4, 3/8) for omit-2.
            phase = F(1, 4) if omitted == 2 else F(3, 4)
            beta = 16 * h
            point = (p + phase) * F(1, h)
            lower_value = point * (point + beta)
            constant = 1 + lower_value.numerator // lower_value.denominator
            upper_point = point + F(1, 8 * h)
            check(lower_value < constant < upper_point * (upper_point + beta), "genuine phase interval")
            check(radical_prefix(beta**2 + 4 * constant, beta, n) == p, "genuine avoiding prefix")
            translated = ((4, 4 * (beta + 1), 4 * constant - 2 * beta - 1) if omitted == 0 else
                          (4, 2 * beta, constant) if omitted == 1 else (1, beta, constant))
            weight, linear, rhs = translated
            carries, norms, phases, columns = replay(bits, weight, linear, rhs)
            if omitted == 0:
                check(all(g % 2 for g in phases), "omit-zero odd phase")
            if omitted == 1:
                check(all(g % 4 == constant % 4 for g in phases), "omit-one norm class")
            z_prefix = sum(bit * 3**(n - i) for i, bit in enumerate(bits, 1))
            check(0 < norms[-1] < 2 * weight * z_prefix + linear * h + weight,
                  "positive transformed-prefix norm")
            cases += check_intervals(bits, weight, linear, carries, phases, columns)
    return cases


def valuation_3(q):
    e = 0
    while q % 3 == 0:
        e += 1
        q //= 3
    return e


def lock_prefix(p, q, m, sign):
    h = 3**m
    g = min(valuation_3(q), m)
    power, reduced = 3**(m - g), q // 3**g
    prefix, k = divmod(power * p, reduced)
    distance_numerator = reduced - k if sign == 1 else k
    margin = F(distance_numerator, reduced * h)
    locked = power * power < 2 * power * p * distance_numerator + sign * distance_numerator**2
    return locked, prefix, margin


def residue(p, m):
    h = 3**m
    return F(p * p % h, h)


def band_accepts(d, name, rho):
    if name == "wide":
        return WIDE[0] <= rho <= WIDE[1]
    if name == "narrow":
        return 0 <= rho <= SMALL[d]
    threshold = F(356482, 3**13) if d == 5 else F(257, 729)
    return 0 <= rho < 1 and (1 - rho)**2 >= 4 * d * threshold**2


def check_band_sections():
    for d, threshold in ((5, F(356482, 3**13)), (2, F(257, 729))):
        check(band_accepts(d, "sharp", SMALL[d]), "published rational radius is contained")
        scale = 10**15
        dl = F(isqrt(4 * d * scale * scale), scale)
        du = dl + F(1, scale)
        horizons = ((1, 0, 1, 6), (1, 0, 2, 13), (1, 1, 2, 13)) if d == 5 else (
            (1, 0, 1, 6), (2, 0, 1, 3))
        for branch in range(1, isqrt(4 * d) + 1):
            low = threshold + F(branch - 1, 1) * F(1, du)
            high = (branch + F(1, 3**12)) * F(1, dl)
            for a, b, c, length in horizons:
                first, last = ((a * u + b) * 3**length // c for u in (low, high))
                for word in range(first, last + 1):
                    check(set(trits(word, length)) == {0, 1, 2}, "full-alphabet inverse branches")
    check(not band_accepts(5, "sharp", WIDE[0]), "even the sharp narrow band misses wide")
    h = 3**6
    ds = trits(isqrt(5 * (27 * h)**2), 9)
    carries, norms, _, _ = replay(ds, 1, 4, 1)
    p = isqrt(5 * h * h)
    check(carries[6] == 1 and residue(p, 6) == F(424, 729), "low carry with high residue")
    check(ds[6:] == [0, 0, 2] and 0 < norms[6] < 2 * p + 1, "word and genuine floor at cut 6")


def joint_core_words():
    width, delta = 3**7, F(1, 100000)
    words = []
    for index in range(1, width - 1):
        low = F(index, width) - delta
        high = F(index + 1, width) + delta
        for branch in (1, 2):
            lower_target = branch - SMALL[2] + low**2 * F(1, 3**12)
            if 8 * low**2 > lower_target**2 and 8 * high**2 < branch**2:
                words.append(index)
    check(words == [772, 1545], "joint square residue core cells")
    return words


def check_direct_grid():
    count = 0
    for d in (5, 2):
        a = isqrt(d)
        p, q = 1, 0
        for s in range(1, 30):
            p, q = a * p + d * q, p + a * q
            sign = 1 if s % 2 else -1
            for m in range(0, s, 2):
                grid = 3**(m + 13) if d == 5 else 2 * 3**(m + 6)
                t, k = divmod(grid * p, q)
                b = q - k if sign == 1 else k
                hit = grid**2 < 2 * grid * p * b + sign * b * b
                check(hit == (isqrt(d * grid**2) == t), "refined rational grid threshold")
                count += 1
    return count


def check_pell():
    witnesses = {5: {128: ((41, "wide"), (128, "wide")), 1286: ((1286, "wide"),),
                     16500: ((32414, "wide"), (32415, "narrow"), (32416, "wide")),
                     27000: ((52432, "narrow"),), 34000: ((66087, "narrow"),)},
                 2: {128: ((128, "narrow"),), 1286: ((1286, "narrow"),)}}
    windows, hit_log = 0, []
    for d in (5, 2):
        a = isqrt(d)
        p, q = 1, 0
        for s in range(1, max(witnesses[d]) + 1):
            p, q = a * p + d * q, p + a * q
            sign = 1 if s % 2 else -1
            if s <= 96:
                check(p * p - d * q * q == -sign, "Pell norm")
                expected = valuation_3(s) + (2 if d == 5 else 1) if s % 4 == 0 else 0
                check(valuation_3(q) == expected, "exact saturation index")
                h, m = 1, 0
                while h <= 9 * q * q:
                    locked, candidate, margin = lock_prefix(p, q, m, sign)
                    direct = isqrt(d * h * h)
                    check(candidate == h * p // q and locked == (candidate == direct), "exact floor lock")
                    endpoint = F(p, q) + sign * margin
                    check(endpoint * h == candidate + (1 if sign == 1 else 0), "sharp rational lock radius")
                    check(locked == (sign * (endpoint**2 - d) > 0), "independent rational endpoint")
                    windows += 1
                    h, m = 3 * h, m + 1
            for m, name in witnesses[d].get(s, ()):
                h = 3**m
                check(h * h <= q**3 and m >= valuation_3(q), "witness in early saturated window")
                locked, candidate, _ = lock_prefix(p, q, m, sign)
                check(locked and candidate == isqrt(d * h * h), "exact witness prefix")
                check(band_accepts(d, name, residue(candidate, m)), "exact witness band")
                if name == "narrow":
                    members = ((20, 0, 6), (5, -1, 13)) if d == 5 else ((8, 0, 6), (32, 0, 3))
                    for disc, linear, length in members:
                        word = radical_prefix(disc, linear, m + length) % 3**length
                        check(set(trits(word, length)) == {0, 1, 2}, "joint witness words")
                else:
                    check(1 in trits(isqrt(d * (9 * h)**2) % 9, 2), "wide witness word")
                hit_log.append(f"{d}:{s}/{m}:{name}")
    return windows, ", ".join(hit_log)


# First 160 trits from the Phase 57 BA-262 control generator at anchor 20,
# using the same 32-round setup as the Hail run. The integers are graft values.
GRAFTS = {
    "sqrt5": (1, "2200200020222200022222220002200222000002002000002000220022220002022000002220220000022000200002022200220002222002220000222000000222022200222000000022022020200222"),
    "phi": (1, "0020200200200202220020222002020022020200220222202220022222022200202002200220222220220020222002222002202022200200202002202222200222200220022220022020022022002020"),
    "sqrt2": (0, "2002020202002020222200202020200222002220022022222002020200202020020202002220200220020022200222002020220200220220200220222202002022020022002202202220220220222022"),
    "sqrt8": (0, "0222002200022220222020200000200200020022022020020202222000022000200002020020020002002000020202022022000200202220000000222200022202000020020002002200200020222202"),
}


def check_avoiders():
    wide_outer = 0
    for name, disc, b, integer, linear, constant in ROOTS:
        anchor = 20
        graft, suffix = GRAFTS[name]
        start = anchor + 4
        ds = trits(radical_prefix(disc, b, anchor) * 81 + graft, start) + list(map(int, suffix))
        carries, norms, _, _ = replay(ds, 1, linear, constant, modulus_on_tail=start)
        old_arcs = {"sqrt5": (5, 45), "phi": (52, 73), "sqrt2": (39, 67), "sqrt8": (1, 11)}
        for m in range(start, len(ds)):
            h, p, _, low = prefix_data(ds, m)
            check(carries[m] * h == norms[m] + low, "same-cut norm/carry identity on graft")
            if ds[m] == 0:
                lo, hi = old_arcs[name]
                raw = residue(p, m)
                check(not F(lo, 100) <= raw <= F(hi, 100), "BA-262 avoids its old zero-start band")
            outside_floor = not 0 < norms[m] < linear * h + 2 * p + 1
            check(outside_floor, "BA-262 fails genuine norm bracket on replayed cuts")
            if name == "sqrt5" and m + 2 <= len(ds):
                wide_outer += band_accepts(5, "wide", residue(p, m))

        bits = [a == 2 for a in ds]
        _, _, _, cols = replay(bits, 1, 0, 0)
        prefix = [0]
        for k in range(1, len(ds) + 1):
            prefix.append(prefix[-1] + cols[k])
        occupied = [start, *(i for i in range(start + 1, len(ds) + 1) if bits[i - 1]), len(ds) + 1]
        gap = max(y - x for x, y in zip(occupied, occupied[1:]))
        check(gap <= 12 and set(ds[start:]) == {0, 2}, "BA-262 bounded-gap outer suffix")
        for u in range(len(ds) + 1):
            for v in range(u, len(ds) + 1):
                span = 2 * (start + 1) + 4 * gap
                pairs = prefix[v] - prefix[u]
                check(pairs >= F(max(0, v - u - span), 2 * gap)**2, "dense pair control")
                for rate in (1, 2, 3, 4):
                    check(pairs >= rate * (v - u - span) - rate * rate * gap * gap,
                          "bounded gaps pass every tested coefficient")

        ds = [0] * 1792
        for k in range(7):
            ds[28 * 2**k - 1] = 2
        cs, ns, _, cols = replay(ds, 1, linear, constant, modulus_on_tail=1)
        check(sum(cols[:len(ds) + 1]) < len(ds) // 10, "BA-258 fails positive linear pair count")
        for m in (28, 56, 112, 224, 448, 896, 1792):
            h, p, _, low = prefix_data(ds, m)
            check(cs[m] * h == ns[m] + low, "same-cut identity on sparse control")
            check(not 0 < ns[m] < linear * h + 2 * p + 1, "BA-258 fails floor bracket")
            check(cs[m] > 2 * ds[:m].count(2) + 3 + linear, "BA-258 fails bounded carry")
            check(0 < residue(p, m) < SMALL[5], "BA-258 can meet narrow residue while omitting one")
        check(radical_prefix(disc, b, 0) == integer, "control integer part")
    check(wide_outer > 0, "BA-262 can meet broad residue while omitting one")
    return wide_outer


def check_early_terms():
    cases = 0
    for early in range(3**3):
        for late in range(2**5):
            ds = trits(early, 3) + [2 * (late >> j & 1) for j in range(5)]
            for linear, constant in ((4, 1), (1, 1), (2, 1), (4, 4)):
                carries, _, _, columns = replay(ds, 1, linear, constant, modulus_on_tail=3)
                for m in (7, 8):
                    check((carries[m] + carries[m - 1]) % 4 == (-linear * ds[m - 1]) % 4,
                          "all early/late cases have exact mod-four transport")
                    expected = sum(ds[i - 1] * ds[m - i - 1] for i in range(1, m))
                    check(columns[m] == expected, "independent ordered column")
                    cases += 1
    return cases


def main():
    check_guard()
    early = check_early_terms()
    intervals = check_carry_models()
    other_intervals = check_omission_prefixes()
    wide_outer = check_avoiders()
    check_band_sections()
    core = joint_core_words()
    direct = check_direct_grid()
    windows, hits = check_pell()
    lines = [
        "phase58_w2_ex_ternary_ac exact replay",
        f"AST: 9 rejected fixtures; early/late transports: {early}",
        "minimum carry-cycle rates (mod 8): 4,1,2,1,2,3,2,3; (mod 2): 4,2",
        f"genuine varying-quadratic tiles: 4; interval checks: {intervals}",
        f"genuine prefixes in all three omission alphabets: 12; interval checks: {other_intervals}",
        f"BA-258: 4 sparse controls; BA-262: 4 grafts; sqrt5 wide outer cuts: {wide_outer}",
        f"sqrt2 joint narrow seven-trit cells: {core}; refined-grid lock comparisons: {direct}",
        f"Pell exact lock/bracket comparisons: {windows}; witnesses: {hits}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
