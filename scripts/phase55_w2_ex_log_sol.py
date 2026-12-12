"""Replay same-shift signed logarithm, remainder, and displacement certificates."""

import ast
import sys
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path


J6_OFFSET = Fraction(
    21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003,
    24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625,
) - Fraction(35, 32)
CARD_OFFSET = Fraction(440082329556020601, 687428691868783865) + 3
LEVELS = (3, 9, 27, 81, 243, 729)
LAGS = (1, 2, 5, 11)
THRESHOLD = Fraction(1, 8)
SWITCH_THRESHOLD = Fraction(31, 160)


def require(condition, description):
    if not condition:
        raise ValueError(description)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("forbidden arithmetic or removable check")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("forbidden literal")
        if isinstance(node, (ast.Name, ast.Attribute)) and (
            (node.id if isinstance(node, ast.Name) else node.attr) in ("float", "complex")
        ):
            raise ValueError("forbidden numeric type")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            if not (isinstance(exponent, ast.Constant) and type(exponent.value) is int and exponent.value >= 0):
                raise ValueError("use integer pow with a nonnegative exponent")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Pow):
            raise ValueError("use integer pow with a nonnegative exponent")


def audit_selftest():
    audit(Path(__file__).read_text(encoding="utf-8"))
    bad = ("z=0.0", "z=1j", "z=x/y", "x /= y", "assert z", "z=float(x)",
           "z=complex(x)", "z=x.float(y)", "z=x.complex(y)", "z=2**-1",
           "z=2**(1-2)", "z=2**k", "z **= -1")
    for source in bad:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST audit missed " + source)
    print("AST negative controls", len(bad))


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def residue(value, modulus):
    require(gcd(value.denominator, modulus) == 1, "local denominator must be a unit")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def nearest(value):
    phase = value % 1
    return min(phase, 1 - phase)


def scale(bounds, factor):
    return factor * bounds[0], factor * bounds[1]


def shift(bounds, offset):
    return bounds[0] + offset, bounds[1] + offset


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


def intersect(left, right):
    result = max(left[0], right[0]), min(left[1], right[1])
    require(result[0] < result[1], "strict interval intersection")
    return result


def possible_digits(bounds):
    left, right = scale(bounds, 4)
    start, end = floor(left), ceil(right)
    return frozenset(value % 4 for value in range(start, min(start + 4, end)))


def signed_word(bounds, start, bits):
    scaled = scale(bounds, 1 << (start + bits))
    left = floor(scaled[0])
    require(left == ceil(scaled[1]) - 1, "word is unresolved")
    return left % (1 << bits)


def split_digits(value, count):
    return tuple((value >> (2*j)) & 3 for j in range(count - 1, -1, -1))


def least_prime(q):
    return next(p for p in range(q + 1, (4*q + 2) // 3)
                if all(p % d for d in range(2, isqrt(p) + 1)))


def legendre_heads(orders):
    heads = {0: (1, Fraction(0)), 1: (3, Fraction(2))}
    d0, d1, n0, n1 = 1, 3, Fraction(0), Fraction(2)
    for order in range(1, max(orders)):
        weight = 3 * (2*order + 1)
        d2, remainder = divmod(weight*d1 - order*d0, order + 1)
        require(remainder == 0, "Delannoy recurrence")
        n2 = (weight*n1 - order*n0) * Fraction(1, order + 1)
        if order + 1 in orders:
            require(d1*n2 - d2*n1 == Fraction(2, order + 1), "adjacent determinant")
            heads[order + 1] = d2, n2
        d0, d1, n0, n1 = d1, d2, n1, n2
    return heads


def logarithmic_heads():
    result = {}
    value = Fraction(0)
    for j in range(1, max(LEVELS) + 1):
        alternating_weight = 4 if j % 2 else -4
        value += Fraction((1 << (j + 1)) + (1 + alternating_weight)*pow(3, j), j*pow(27, j))
        if j in LEVELS:
            require(residue(j*pow(27, j)*value, 3) != 0, "L_q 3-unit")
            result[j] = value
    return result


def core_head(q):
    return sum((Fraction(1, r*(1 << r)) for r in LEVELS if r <= q), Fraction(0))


def make_packets():
    orders = {r for q in LEVELS for r in (q - 1, q, q + 1, 2*q)}
    heads = legendre_heads(orders)
    logs = logarithmic_heads()
    packets = {}
    for q in LEVELS:
        d0, n0 = heads[q - 1]
        d1, n1 = heads[q]
        d2, n2 = heads[q + 1]
        de, ne = heads[2*q]
        require(d0 % 3 == de % 3 == 1 and residue(n0, 9) == residue(ne, 9) == 0,
                "absolute even numerator anchors")
        require(residue(Fraction(d1, 3*q), 3) == 1, "absolute central denominator")
        require(residue(q*n1 - Fraction(2, d0), 27*q*q) == 0, "absolute central numerator")
        expected = Fraction(2*(2*q + 1), (q + 1)*d0)
        require(residue(Fraction(q, 3)*n2 - expected, 3*q*q) == 0, "absolute right numerator")
        s = n2 * Fraction(1, d2)
        cap = Fraction(1, 7*(q + 1)*d1*d2)
        require(n0*Fraction(1, d0) < s < logs[q], "literal absolute heads are ordered")
        packets[q] = (s, min(logs[q], s + cap))
    return heads, logs, packets


def crt_remainder(value, multiplier, primes):
    denominator = value.denominator
    pending = denominator
    blocks = []
    for p in primes:
        block = 1
        while pending % p == 0:
            block *= p
            pending //= p
        if block > 1:
            blocks.append(block)
    if pending > 1:
        blocks.append(pending)
    result = 0
    for block in blocks:
        cofactor = denominator // block
        result += (multiplier * value.numerator * pow(cofactor, -1, block) % block) * cofactor
    return result % denominator


def taylor_rows(limit):
    h, g, denominator = Fraction(0), Fraction(0), 1
    for n in range(limit):
        i = 2*n
        # At i+2 the next Stoneham term, if present, has weight 2.
        next_g = 4*g + (Fraction(2, i + 1) if i + 1 in LEVELS else 0)
        fourth = floor(3*next_g) % 4
        predicts = tuple((ceil(Fraction((1 << (i + 2))*j, 3) - next_g) - 1) % 4
                         for j in range(3))
        require(set(predicts) | {fourth} == set(range(4)), "four labels partition the digits")
        v = ((h-g)*denominator).numerator % denominator
        require(((h-g)*denominator).denominator == 1, "Taylor numerator integrality")
        raw = (4*v) // denominator
        yield h, g, raw, predicts, fourth
        h = 4*h + Fraction(2, i + 1) + Fraction(1, i + 2)
        g = next_g
        denominator = lcm(denominator, i + 1, i + 2)


def log_enclosure(bits):
    # Independent fixed-point atanh series. Each downward rounding costs one unit.
    unit = 1 << bits
    power, odd, lower = 3, 1, 0
    while power <= 4*unit:
        lower += (2*unit) // (odd*power)
        power *= 9
        odd += 2
    return Fraction(lower, unit), Fraction(lower + (odd - 1)//2 + 1, unit)


def stoneham_enclosure():
    q = 2187
    return core_head(729) + Fraction(1, q*(1 << q)), core_head(729) + Fraction(2, q*(1 << q))


def check_taylor_residue(i, q, h, g):
    # For m >= 2 only multiples of q/3 contribute to q(H_i-G_i) modulo 9.
    lattice = q // 3
    expected = sum((Fraction(3*(1 << (i - a*lattice)), a)
                    for a in range(1, i//lattice + 1) if a not in (1, 3)), Fraction(0))
    require(residue(q*(h-g) - expected, 9) == 0, "same-index Taylor mod-nine step")


def minimum_distance(bounds):
    lo, hi = bounds
    if ceil(lo) <= hi:
        return Fraction(0)
    return min(nearest(lo), nearest(hi))


def lag_counts(phases, baseline, word=None):
    counts = []
    switches = 0
    for h in LAGS:
        hits = 0
        power = 1 << (2*h)
        for n in range(len(phases) - h):
            tube = intersect(scale(phases[n], power - 1),
                             scale(phases[n+h], Fraction(power - 1, power)))
            distance = minimum_distance(tube)
            actual = scale(baseline[n], power - 1)
            require(distance <= minimum_distance(actual), "signed lag is sound")
            hits += distance >= THRESHOLD
            if h == 1 and word is not None and distance >= SWITCH_THRESHOLD:
                require(word[n] != word[n+1], "strong signed lag certifies a digit switch")
                switches += 1
        counts.append(hits)
    return tuple(counts), switches


def metrics(remainders, rows):
    hits, candidates = 0, [0, 0, 0]
    for bounds, (_, _, _, predicts, fourth) in zip(remainders, rows, strict=True):
        digits = possible_digits(bounds)
        hits += digits == {fourth}
        for j, label in enumerate(predicts):
            candidates[j] += label not in digits
    return hits, tuple(candidates)


def phase_data(rows, packets, precise, core):
    total, true_total, remainder = [], [], []
    for n, (h, g, _, _, _) in enumerate(rows):
        unit = 1 << (2*n)
        limit = Fraction(1, 2*n+1)
        t = (h, h + limit)
        r = (h-g, h-g + limit)
        s = (g, g + limit)
        if n >= 2:
            q = next(q for q in LEVELS if (q+1)//2 <= n < (3*q+1)//2)
            e = Fraction(2, 3*q*(1 << (3*q)))
            s = scale((core_head(q), core_head(q) + e), unit)
            require(s[0] == g, "core and Taylor use the same cutoff")
            t = intersect(scale(packets[q], unit), t)
            if q >= 9:
                check_taylor_residue(2*n, q, h, g)
        certified = intersect(subtract(t, s), r)
        actual_t = scale(precise, unit)
        actual_r = scale(subtract(precise, core), unit)
        require(t[0] <= actual_t[0] < actual_t[1] <= t[1], "atanh cross-check of total")
        require(certified[0] <= actual_r[0] < actual_r[1] <= certified[1],
                "independent remainder lies inside signed enclosure")
        require(possible_digits(actual_r) <= possible_digits(certified), "sound digit mask")
        total.append(t)
        true_total.append(actual_t)
        remainder.append(certified)
    require(sum(upper-lower for lower, upper in total[1:]) < Fraction(1, 2),
            "total signed width budget after shift zero")
    return total, true_total, remainder


def control_metrics(name, precise, core, offset, start, count, rows):
    target = shift(precise, offset)
    primary = split_digits(signed_word(target, 2*start, 2*count), count)
    companion = split_digits(signed_word(scale(target, 9), 2*start, 2*count), count)
    translated = [scale(target, 1 << (2*n)) for n in range(start, start + count)]
    restored = [scale(subtract(target, core), 1 << (2*n)) for n in range(start, start + count)]
    fourth, mismatches = metrics(restored, rows[start:start+count])
    counts, switches = lag_counts(translated, translated, primary)
    raw_fourth = sum(floor(4*(h-g + offset*(1 << (2*n)))) % 4 == label
                     for n, (h, g, _, _, label) in enumerate(rows[start:start+count], start))
    require(raw_fourth > 0 and fourth > 0 and min(mismatches) > 0 and switches > 0,
            "finite discrepancy payload also passes on translated control")
    for n, (point, (h, _, _, _, _)) in enumerate(zip(translated, rows[start:start+count], strict=True), start):
        require(point[1] <= h or point[0] >= h + Fraction(1, 2*n+1),
                "literal Taylor origin excludes translated control")
    print(name, "digits", tuple(primary.count(j) for j in range(4)),
          "9x", tuple(companion.count(j) for j in range(4)),
          "raw/true fourth", (raw_fourth, fourth), "mismatch", mismatches,
          "lags", counts, "certified switches", switches)
    return primary, companion


def protected_count(target, core, start, count, multiplier):
    remainder = subtract(target, core)
    hits = 0
    for n in range(start, start + count - 1):
        left = signed_word(scale(core, multiplier), 2*n, 4)
        right = signed_word(scale(remainder, multiplier), 2*n, 4)
        total = signed_word(scale(target, multiplier), 2*n, 4)
        residue_sum = (left + right) % 16
        require(total in (residue_sum, (residue_sum + 1) % 16), "two-clock carry")
        hits += residue_sum <= 3
    return hits


def controls(heads, logs, packets, rows, precise, core):
    d, n = heads[242]
    s = n * Fraction(1, d)
    require((s + J6_OFFSET).denominator == s.denominator
            and (logs[243] + J6_OFFSET).denominator == logs[243].denominator
            and residue(n + J6_OFFSET*d, 9) == 0, "adjusted j=6 preserves denominators and mod nine")
    require(residue(73*J6_OFFSET, 73) != 0, "adjusted j=6 rejects the 73 anchor")
    large_anchors = [p for p in range(16, 244) if gcd(s.denominator, logs[243].denominator) % p == 0
                     and all(p % d for d in range(2, isqrt(p) + 1))]
    require(len(large_anchors) == 46
            and sum(residue(p*J6_OFFSET, p) != 0 for p in large_anchors) == 45, "absolute L_243 anchors")
    require(signed_word(shift(packets[243], J6_OFFSET), 252, 252)
            == signed_word(shift(precise, J6_OFFSET), 252, 252), "translated signed bracket still resolves")
    first, second = control_metrics("j=6", precise, core, J6_OFFSET, 126, 126, rows)
    require(tuple(first.count(j) for j in range(4)) == (0, 46, 58, 22)
            and tuple(second.count(j) for j in range(4)) == (0, 54, 49, 23), "zero-free control")
    for multiplier, expected in ((1, 29), (9, 32)):
        require(protected_count(precise, core, 126, 126, multiplier) == expected, "literal protected count")
        require(protected_count(shift(precise, J6_OFFSET), core, 126, 126, multiplier) == 0,
                "j=6 protected count")
    active = J6_OFFSET.denominator // gcd(J6_OFFSET.denominator, 4**126)
    require(all((pow(4, h, active) - 1) % active for h in range(1, 126)),
            "no positive common-window lag erases the j=6 origin")
    denominator = lcm(*range(1, 252))
    for shift_index in range(126, 252):
        require((denominator*(J6_OFFSET * (1 << (2*shift_index)))).denominator == 1,
                "translated Taylor rows retain the common-denominator lattice")
        require(residue(243*J6_OFFSET*(1 << (2*shift_index)), 9) == 0, "translated Taylor 3-primary row")

    d, n = heads[18]
    s = n * Fraction(1, d)
    require((s + CARD_OFFSET).denominator == s.denominator and residue(n + CARD_OFFSET*d, 9) == 0,
            "adjusted card preserves denominator and mod nine")
    require((logs[9] + CARD_OFFSET).denominator != logs[9].denominator, "card is not a common L9 translation")
    unchanged = {signed_word(precise, bit, 61) for bit in range(3, 31)}
    moved = {signed_word(shift(precise, CARD_OFFSET), bit, 61) for bit in range(3, 31)}
    require(len(unchanged) == len(moved) == 28 and unchanged.isdisjoint(moved), "disjoint card words")
    first, second = control_metrics("ab002c1f", precise, core, CARD_OFFSET, 1, 45, rows)
    require(set(first) == {1, 2} and set(second) == set(range(4)), "card digit alphabets")


def sparse_control(precise, core, rows, packets):
    # A dyadic cylinder of admissible prefixes for the Wave I Fibonacci construction.
    limit = len(rows)
    bits = 5*limit + 256
    unit = 1 << bits
    cell = signed_word(precise, 0, bits)
    cylinder = (Fraction(cell, unit), Fraction(cell + 1, unit))
    for n, (h, g, _, _, _) in enumerate(rows):
        multiplier = 1 << (2*n)
        t = scale(cylinder, multiplier)
        require(h < t[0] < t[1] < h + Fraction(1, 2*n+1), "sparse mimic of literal finite Taylor constraints")
        r = scale(subtract(cylinder, core), multiplier)
        require(h-g < r[0] < r[1] < h-g + Fraction(1, 2*n+1), "sparse mimic of finite remainder constraints")
        if n >= 2:
            q = next(q for q in LEVELS if (q+1)//2 <= n < (3*q+1)//2)
            require(packets[q][0] < cylinder[0] < cylinder[1] < packets[q][1],
                    "sparse mimic of literal finite paired constraints")
    # Start the Fibonacci blocks only after this test prefix and extra zero gap.
    prefix = bits // 2
    gap_endpoint = 8*prefix
    require(prefix + 4 < gap_endpoint, "sparse prefix zero gap")
    print("mu control: shared cylinder bits", bits, "all literal finite brackets",
          limit, "zero-fill through digit", 2*gap_endpoint, "test prefix", gap_endpoint)


def main():
    audit_selftest()
    require(possible_digits((Fraction(-1, 4), Fraction(0))) == {3}
            and possible_digits((Fraction(-1, 8), Fraction(1, 8))) == {0, 3}
            and minimum_distance((Fraction(5, 8), Fraction(7, 8))) == THRESHOLD
            and minimum_distance((Fraction(-1, 8), Fraction(1, 8))) == 0, "endpoint conventions")
    heads, logs, packets = make_packets()
    precise, core = log_enclosure(5000), stoneham_enclosure()
    limit = least_prime(LEVELS[-1]) + 1
    rows = list(taylor_rows(limit))
    total, true_total, remainders = phase_data(rows, packets, precise, core)
    for q in LEVELS[1:]:
        p = least_prime(q)
        start, end = (p+1)//2, p+1
        a = packets[q][0]
        s = heads[q-1][1] * Fraction(1, heads[q-1][0])
        primes = [3, 5, 7, 73]
        for value in (a, s, logs[q]):
            require(crt_remainder(value, 1 << (2*end), primes)
                    == (value.numerator << (2*end)) % value.denominator, "exact CRT reassembly")
        whole = signed_word(packets[q], 2*start, 2*(end-start))
        require(whole == signed_word((s, logs[q]), 2*start, 2*(end-start))
                == signed_word(precise, 2*start, 2*(end-start)), "strict signed full window")
        word = split_digits(whole, end-start)
        window_counts, switches = lag_counts(total[start:end], true_total[start:end], word)
        prefix_word = split_digits(signed_word(precise, 0, 2*end), end)
        prefix_counts, prefix_switches = lag_counts(total[:end], true_total[:end], prefix_word)
        fourth, mismatches = metrics(remainders[start:end], rows[start:end])
        prefix_fourth, prefix_mismatches = metrics(remainders[:end], rows[:end])
        raw_hits = sum(raw == fourth_label for _, _, raw, _, fourth_label in rows[start:end])
        prefix_raw_hits = sum(raw == fourth_label for _, _, raw, _, fourth_label in rows[:end])
        print(f"q={q} p={p} n=[{start},{end}) digits={tuple(word.count(j) for j in range(4))}",
              "window", (raw_hits, fourth, mismatches, window_counts, switches),
              "prefix", (prefix_raw_hits, prefix_fourth, prefix_mismatches, prefix_counts, prefix_switches))
    controls(heads, logs, packets, rows, precise, core)
    sparse_control(precise, core, rows, packets)
    print("All exact checks passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
