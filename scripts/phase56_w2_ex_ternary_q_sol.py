"""Exact finite replay of the Phase 56 ternary exchange."""
import ast
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path


SCALE = 100_000_000
DEPTH = 4096
ROWS = (
    ("phi", 1, -1, 123606797, (52, 73)),
    ("sqrt2", 0, -2, 282842712, (39, 67)),
    ("sqrt5", 0, -5, 447213595, (5, 45)),
    ("sqrt8", 0, -8, 565685424, (1, 11)),
)
LIFTS = (((50, 54), (96, 99)), ((65, 85), (104, 124)))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    banned = {"float", "complex", "__truediv__", "__rtruediv__", "__itruediv__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden arithmetic syntax")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in banned:
            raise ValueError("inexact type name")
        if isinstance(node, ast.Attribute) and node.attr in banned:
            raise ValueError("forbidden arithmetic attribute")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            require(
                isinstance(exponent, ast.Constant)
                and type(exponent.value) is int
                and exponent.value >= 0,
                "potentially negative power",
            )


def syntax_checks():
    audit(Path(__file__).read_bytes())
    mutations = (
        "x = 1.0", "x = 1j", "x = float(1)", "x = complex(1)", "x = 1 / 2",
        "x /= 2", "assert True", "x = 3 ** -1", "x = a.__truediv__(b)",
    )
    for mutation in mutations:
        try:
            audit(mutation)
        except ValueError:
            continue
        raise ValueError("accepted syntax mutation")
    print(f"AST rejected {len(mutations)} mutations")


def powers(limit):
    result = [1]
    for _ in range(limit):
        result.append(3 * result[-1])
    return result


def base_three(word):
    number = 0
    for digit in word:
        number = 3 * number + digit
    return number


def digits(prefix):
    return [None] + [current - 3 * previous for previous, current in zip(prefix, prefix[1:])]


def norm(a, h, b, c):
    return a * a + b * h * a + c * h * h


def in_arc(residue, period, arc):
    lower, upper = arc
    return lower * period <= 100 * residue <= upper * period


def residue_minimum(zs, slope, period, intervals):
    """Minimum over all translates, using half-open trimmed arcs."""
    points = [(slope * z) % period for z in zs]
    events = Counter()
    at_zero = 0
    for point in points:
        for lo, hi in intervals:
            events[(lo - point) % period] += 1
            events[(hi - point) % period] -= 1
            at_zero += lo <= point < hi
    total = answer = at_zero
    for endpoint, change in sorted(events.items()):
        if endpoint:
            total += change
            answer = min(answer, total)
    # An independent midpoint census on the same boundary partition.
    boundaries = sorted({0, period, *events})
    probe_minimum = min(
        sum(
            2 * lo <= (2 * point + left + right) % (2 * period) < 2 * hi
            for point in points for lo, hi in intervals
        )
        for left, right in zip(boundaries, boundaries[1:])
    )
    require(answer == probe_minimum, "translated interval census")
    return answer


def trim(intervals, error):
    return [(lo + error, hi - error) for lo, hi in intervals if hi - lo > 2 * error]


def verify_dictionaries(powers3):
    broad = 900000
    fine = 30000
    zmax = powers3[9] - 1
    for depth, error in ((14, broad), (18, fine)):
        bound = Fraction(2 * zmax, powers3[depth]) + Fraction(zmax, SCALE)
        require(bound < Fraction(error, SCALE), "square perturbation")
    words = [word + (2,) for word in product((0, 2), repeat=8)]
    zs = [base_three(word) for word in words]
    run_words = [
        [base_three(word) for word in words if word[0] == start
         and all(len(set(word[i:i + 3])) > 1 for i in range(7))]
        for start in (0, 2)
    ]
    require(list(map(len, run_words)) == [28, 27] and len(set(zs)) == 256, "dictionary size")
    unit = SCALE // 100
    expected = ((38, 43, 3, 3, 54), (63, 67, 5, 4, 11),
                (80, 83, 8, 7, 2), (15, 20, 0, 0, 44))
    for i, (name, b, c, slope, (a, z)) in enumerate(ROWS):
        delta = b * b - 4 * c
        low = slope + b * SCALE
        require(low * low < delta * SCALE * SCALE < (low + 1) * (low + 1), "slope bracket")
        bracket_lo = Fraction(low, SCALE)
        bracket_hi = Fraction(low + 1, SCALE)
        # Enclose w(v) on both regions where the second digit is not one.
        w_small = bracket_hi * Fraction(1, 9)
        w_large_lo = bracket_lo * Fraction(2, 9) - Fraction(1, 9 * powers3[4])
        w_large_hi = bracket_hi * Fraction(1, 3)
        w_arc_lo = 1 - Fraction(z, 100)
        w_arc_hi = 1 - Fraction(a, 100)
        require(w_small < w_arc_lo <= w_arc_hi < w_large_lo, "arc excludes outer second digit")
        require(w_large_hi < w_arc_lo + 1, "wrapped arc excludes large tails")
        require(3 * w_arc_hi < bracket_lo * (Fraction(2, 3) - Fraction(1, 2 * powers3[4])),
                "low flag margin")
        require(9 * w_arc_lo > bracket_hi * (1 + Fraction(1, 2 * powers3[4])),
                "high flag margin")
        raw = [(a * unit, z * unit)]
        base = trim(raw, broad)
        counts = [residue_minimum(zs, slope, SCALE, base),
                  residue_minimum(zs, slope, SCALE, trim(raw, fine))]
        counts.extend(residue_minimum(group, slope, SCALE, base) for group in run_words)
        if i < 2:
            lo, hi = ROWS[i + 2][-1]
            extra = []
            for lift in range(4):
                left = (100 * lift + lo) * (SCALE // 400)
                right = (100 * lift + hi) * (SCALE // 400)
                extra.extend((max(left, u), min(right, v)) for u, v in ((0, a * unit), (z * unit, SCALE)))
            counts.append(residue_minimum(zs, slope, SCALE, trim(extra, fine)))
        else:
            extra = []
            for lo, hi in LIFTS[i - 2]:
                require(w_small < Fraction(lo, 100) < Fraction(hi, 100) < w_large_lo,
                        "lifted arc bounds")
                for lift in range(2):
                    require(hi < 100 * lift + 100 - z or lo > 100 * lift + 100 - a,
                            "lifted arc disjointness")
                extra.append(((200 - hi) * unit, (200 - lo) * unit))
            counts.append(residue_minimum(zs, slope, 2 * SCALE, trim(extra, fine)))
        require(tuple(counts) == expected[i], "uniform dictionary census")
        print(f"{name} minima broad fine run0 run2 extra: {' '.join(map(str, counts))}")


def root_data(row, powers3):
    _, b, c, _, _ = row
    delta = b * b - 4 * c
    h = powers3[-1]
    discriminant = isqrt(delta * h * h)
    p_last = (discriminant - b * h) // 2
    s_last = discriminant - b * h
    prefix = [p_last // (h // q) for q in powers3]
    doubled = [s_last // (h // q) for q in powers3]
    carries = [s - 2 * p for p, s in zip(prefix, doubled)]
    require(all(carry in (0, 1) for carry in carries), "binary carries")
    nearest = [p + carry for p, carry in zip(prefix, carries)]
    ordinary, doubled_digits, balanced = map(digits, (prefix, doubled, nearest))
    for q, p, a in zip(powers3, prefix, nearest):
        require(norm(p, q, b, c) < 0 < norm(p + 1, q, b, c), "ordinary root bracket")
        lo, hi = 2 * a - 1, 2 * a + 1
        require(norm(lo, 2 * q, b, c) < 0 < norm(hi, 2 * q, b, c), "nearest root bracket")
    for n in range(1, len(powers3)):
        require(0 <= ordinary[n] <= 2 and -1 <= balanced[n] <= 1, "digit range")
        require(doubled_digits[n] == 2 * ordinary[n] + carries[n] - 3 * carries[n - 1], "carry")
        require((doubled_digits[n] == 1) == (carries[n] != carries[n - 1]), "flip")
    return prefix, carries, nearest, ordinary, balanced


def check_arithmetic(row, data, powers3):
    name, b, c, _, arc = row
    prefix, _, nearest, ordinary, balanced = data
    delta = b * b - 4 * c
    hits = set()
    measured = Counter()
    # Independent rational enclosure, then evaluate the full mixed term.
    precision = powers3[-1] * powers3[64]
    denominator = 2 * precision
    scaled = isqrt(delta * precision * precision) - b * precision
    for n in range(1, (len(powers3) - 2) // 2 + 1):
        m = 2 * n
        q, h = powers3[n], powers3[m]
        p, big = prefix[n], prefix[m]
        v_prefix = big - q * p
        require(0 <= v_prefix < q, "nested floor")
        require((big * big - 2 * q * p * v_prefix - v_prefix * v_prefix) % h == 0,
                "generic modular decomposition")
        low = Fraction(q * scaled, denominator) - p
        high = Fraction(q * (scaled + 1), denominator) - p
        require(0 <= low < high <= 1, "fractional enclosure")
        floor_mix = -b * big - c * h - p * p - (b == 1)
        mix_lo = 2 * p * low + low * low
        mix_hi = 2 * p * high + high * high
        if b == 0:
            # The root equation makes the mixed term integral in these rows.
            require(floor_mix - 1 < mix_lo < floor_mix < mix_hi < floor_mix + 1,
                    "quadratic mixed-term integer")
        else:
            require(floor_mix <= mix_lo < mix_hi <= floor_mix + 1, "quadratic mixed-term floor")
        if ordinary[m:m + 2] != [2, 0]:
            continue
        residue = big * big % h
        if in_arc(residue, h, arc):
            require(ordinary[m + 2] == 1, "actual square arc charges one")
            hits.add(m)
            measured["arc"] += 1
        if name in ("sqrt5", "sqrt8"):
            intervals = LIFTS[0 if name == "sqrt5" else 1]
            raw = norm(big, h, b, c)
            require(-2 * h < raw < 0, "unwrapped ordinary norm")
            for lo, hi in intervals:
                if in_arc(raw % (2 * h), h, (200 - hi, 200 - lo)):
                    require(ordinary[m + 2] == 1 and not in_arc(residue, h, arc),
                            "disjoint lifted arc charges one")
                    measured["lift"] += 1
    positions = [n for n, digit in enumerate(balanced) if n and digit != 0]
    flags = set()
    for i, j, k, _ in zip(positions, positions[1:], positions[2:], positions[3:]):
        h = powers3[i]
        g = powers3[j - i]
        q_norm = norm(nearest[i], h, b, c)
        scaled_norm = g * abs(q_norm)
        high_flag = 4 * scaled_norm * scaled_norm >= (2 * h + 1) ** 2 * delta
        low_flag = 36 * scaled_norm * scaled_norm <= (4 * h - 3) ** 2 * delta
        if high_flag:
            require(ordinary[j] == 1, "high flag at next balanced endpoint")
            flags.add(j)
            measured["high"] += 1
        elif ordinary[j] == 1:
            measured["miss"] += 1
        if low_flag:
            require(ordinary[k] == 1, "low flag at second balanced endpoint")
            measured["low"] += 1
        if i in hits:
            require((high_flag and j == i + 2) or (low_flag and k == i + 2), "square arc flag")
            hits.remove(i)
    require(not hits, "every tested arc hit has a complete flag window")
    print(f"{name} actual arcs lift high low miss: "
          f"{measured['arc']} {measured['lift']} {measured['high']} {measured['low']} {measured['miss']}")
    return flags


def verify_pair(data_x, data_y, row_x, row_y, flags_x, flags_y, powers3, k):
    _, b, c, _, _ = row_x
    _, by, cy, _, arc_y = row_y
    px, carry, ax, dx, bx = data_x
    py, _, ay, dy, _ = data_y
    require(not flags_x & flags_y, "disjoint high-flag endpoints")
    counter = Counter()
    for n, h in enumerate(powers3):
        dn = ay[n] - 2 * ax[n] - k * h
        cn = carry[n]
        require(dn in (-1, 0, 1), "nearest coupling carry")
        require(py[n] == 2 * px[n] + cn + k * h, "same-cut floor carry")
        left = norm(ay[n], h, by, cy)
        right = norm(ax[n], h, b, c)
        require(left == 4 * right + dn * (4 * ax[n] + 2 * b * h) + dn * dn, "nearest norm coupling")
        left = norm(py[n], h, by, cy)
        right = norm(px[n], h, b, c)
        require(left == 4 * right + cn * (4 * px[n] + 2 * b * h) + cn, "ordinary norm coupling")
        require(left % 2 == cn, "unwrapped norm parity")
        if n:
            flips = dy[n] == 1
            require(flips == (cn != carry[n - 1]), "companion flip")
            require((bx[n] != 0) == (dx[n] == 1 or flips), "balanced support partition")
            require(not (dx[n] == 1 and flips), "disjoint ones")
            if flips:
                counter["up" if cn else "down"] += 1
                require(dx[n] == (0 if cn else 2), "oriented flip")
            counter[f"digit{dx[n]}"] += 1
            up, down = counter["up"], counter["down"]
            require(up - down == cn - carry[0], "endpoint carry count")
            require(min(counter["digit0"], counter["digit2"]) >= (up + down) // 2, "count bound")
        if 4 <= n <= len(powers3) - 4 and dx[n:n + 3] == [2, 0, 0]:
            require(dy[n + 1] == 0, "companion zero after 200")
            if in_arc(py[n] * py[n] % h, h, arc_y):
                require(dy[n + 2] == 1 and dx[n + 3] in (1, 2), "companion arc rejects 2000")
                counter["coupled"] += 1
    print(f"{row_x[0]} pair flips up down coupled: {counter['up']} {counter['down']} {counter['coupled']}")


def check_congruences(nearest, powers3, rows):
    balanced = digits(nearest)
    positions = [n for n, digit in enumerate(balanced) if n and digit != 0]
    for i, j in zip(positions, positions[1:]):
        require(balanced[i] == -balanced[j], "control alternates")
        g = powers3[j - i]
        for _, b, c, _, _ in rows:
            require((norm(nearest[j], powers3[j], b, c) - 1) % (3 * g) == g,
                    "control opposite-sign congruence")
    return len(positions) - 1


def old_control(powers3):
    position, step = 0, 0
    nearest = [1]
    denominator = 1
    while position <= DEPTH:
        gap = 1 + (step.bit_count() % 2)
        for _ in range(gap - 1):
            nearest.append(3 * nearest[-1])
        nearest.append(3 * nearest[-1] + (1 if step % 2 == 0 else -1))
        position += gap
        denominator *= powers3[gap]
        step += 1
    # The first nonzero beyond the prefix fixes the sign of every relevant tail.
    prefix = [nearest[-1] // (denominator // h) for h in powers3]
    ordinary = digits(prefix)
    require(all(d in (0, 2) for d in ordinary[1:]), "Thue-Morse control alphabet")
    pairs = check_congruences(nearest[:len(powers3)], powers3, ROWS)
    print(f"Thue-Morse control opposite pairs: {pairs}")
    for name, _, _, _, arc in ROWS:
        rejected = []
        for n in range(14, 2048):
            m = 2 * n
            h = powers3[m]
            r = prefix[m] * prefix[m] % h
            if ordinary[m:m + 2] == [2, 0] and in_arc(r, h, arc):
                require(ordinary[m + 2] != 1, "control violates quadratic implication")
                rejected.append((n, r, h))
        require(rejected, "control rejected by every root")
        n, r, h = rejected[0]
        if name == "phi":
            require((len(rejected), n, r, h) == (140, 24, 45904072658062646954908, 79766443076872509863361),
                    "Wave I golden control receipt")
        print(f"{name} Thue-Morse rejected first residue: {len(rejected)} {n} {r}/{h}")


def sparse_control(powers3):
    positions = []
    n = 28
    while n < len(powers3) - 3:
        positions.append(n)
        n *= 2
    require(64 * 100 < powers3[28], "sparse analytic bound")
    word = [None] + [2 if i in positions else 0 for i in range(1, len(powers3))]
    prefix = [0]
    for digit in word[1:]:
        prefix.append(3 * prefix[-1] + digit)
    nearest = [p + (word[i + 1] == 2) for i, p in enumerate(prefix[:-1])]
    pairs = check_congruences(nearest, powers3, ROWS)
    eligible = [m for m in range(28, DEPTH - 1) if word[m:m + 2] == [2, 0]]
    require(eligible == positions and all(m % 2 == 0 for m in positions), "nonvacuous sparse cuts")
    for m in eligible:
        h = powers3[m]
        r = (prefix[m] * prefix[m]) % h
        previous = prefix[m - 1]
        require(r == 12 * previous + 4 and 400 * r < h, "sparse exact square residue")
        require(all(not in_arc(r, h, row[-1]) for row in ROWS), "sparse passes primary arcs")
        require(all(not in_arc(4 * r, h, row[-1]) for row in ROWS[2:]), "sparse passes coupled arcs")
    print(f"sparse control opposite pairs eligible cuts: {pairs} {len(eligible)}")


def main():
    sys.stdout.reconfigure(newline="\n")
    syntax_checks()
    powers3 = powers(DEPTH)
    verify_dictionaries(powers3)
    data = [root_data(row, powers3) for row in ROWS]
    flags = [check_arithmetic(row, entry, powers3) for row, entry in zip(ROWS, data)]
    for i, k in enumerate((1, 0)):
        verify_pair(data[i], data[i + 2], ROWS[i], ROWS[i + 2], flags[i], flags[i + 2], powers3, k)
    old_control(powers3)
    sparse_control(powers3)


if __name__ == "__main__":
    main()
