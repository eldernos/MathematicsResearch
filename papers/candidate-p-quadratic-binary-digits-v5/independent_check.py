"""Finite exact checks for the Phase 56 and Phase 57 manuscript on algebraic digits.

Run with python3 -I -B or python3 -I -B -O. No project files or imports are
needed. The two full Fourier row replays have separate commands in VERIFICATION.md.
Phase 57 additions: family normalization and carry bounds, aligned block
inequalities, empty-run constants, base-four constants, ternary permutations,
dyadic orders and the square-root-of-five residue band. All are finite checks.
"""

import ast
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys


def require(predicate, message):
    if not predicate:
        raise ValueError(message)


def audit_source(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("assertion or true division")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "pow"}:
            raise ValueError("inexact or unchecked operation")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            if not (isinstance(exponent, ast.Constant) and type(exponent.value) is int
                    and exponent.value >= 0):
                raise ValueError("unbounded exponent")


def transfers():
    mass = Fraction(585561, 500000)
    earlier = Fraction(117107, 100000)
    digit_squared = 2 * mass
    require(mass > earlier > Fraction(23, 20), "order of certificates")
    require(digit_squared == Fraction(585561, 500 ** 2), "digit normalization")
    require(Fraction(1530439, 1000000) ** 2 < digit_squared
            < Fraction(1530440, 1000000) ** 2, "six-place bracket")
    require(digit_squared * Fraction(250000, 585561) == 1, "quadratic range")
    require(6 * Fraction(289, 250) * Fraction(125, 867) == 1, "cubic range")
    require(24 * earlier * Fraction(25000, 702642) == 1, "quartic range")
    require(2 * Fraction(23, 20) * Fraction(10, 23) == 1, "compact transfer")
    require(Fraction(227, 200) * Fraction(200, 227) == 1, "uniform multiplier")
    old_squared = Fraction(1118609, 500000)
    new_squared = Fraction(23, 10)
    require(old_squared < Fraction(1516575, 1000000) ** 2 < new_squared,
            "strict comparison of formal thresholds")
    require(Fraction(10, 23) < Fraction(435, 1000) < Fraction(500000, 1118609)
            < Fraction(4585, 10000), "formal range and Yu coefficient")


def overshoot_constants():
    # Machin's identity and alternating arctangent bounds give a lower bound on pi.
    pi_lower = 16 * (Fraction(1, 5) - Fraction(1, 3 * 125)) - Fraction(4, 239)
    require(pi_lower > Fraction(157, 50), "lower bracket for pi")
    require(40 ** 2 * 3 < 70 ** 2 and 70 ** 4 < 30 ** 5, "defect constant")
    require(2 ** 3 < Fraction(8, 5) ** 5 and 8 < Fraction(25, 9) * pi_lower,
            "doubling scale and Abel constant")
    require(30 * 6 * Fraction(5, 3) * Fraction(8, 5) == 480, "overshoot denominator")
    require(Fraction(109, 100) * Fraction(585561, 500000) * pi_lower > 4,
            "conditional deficient-column threshold")


def interval_charges(linear, limit):
    prefix = root_floor(1 << limit, linear, -1)
    positions = [i for i in range(1, limit + 1) if (prefix >> (limit - i)) & 1]
    counts = Counter(i + j for i in positions for j in positions if i + j <= limit)
    mass, deficit, variation = [0], [0], [0]
    carry, ones, intervals = 1, 0, 0
    for u in range(1, limit + 1):
        bit = (prefix >> (limit - u)) & 1
        ones += bit
        pairs = counts[u]
        carry = 2 * carry - pairs - linear * bit
        require(1 <= carry <= ones + linear + 2, "positive quadratic carry")
        mass.append(mass[-1] + pairs)
        deficit.append(deficit[-1] + max(0, 2 - pairs))
        variation.append(variation[-1] + abs(pairs - 2))
        allowance = (8 + 2 * linear) * ones + 2 * linear + 5
        for l in range(u):
            excess = mass[u] - mass[l] - 2 * (u - l)
            require(excess >= deficit[u] - deficit[l] - allowance, "signed interval charge")
            require(variation[u] - variation[l] <= 3 * excess + 2 * allowance,
                    "absolute interval charge")
            intervals += 1
    return intervals


def ternary_companion(linear, constant, limit):
    scale = 1
    floor = root_floor(scale, linear, constant)
    twice = root_floor(2 * scale, linear, constant)
    initial = carry = twice - 2 * floor
    up = down = middle = 0
    for _ in range(limit):
        scale *= 3
        new_floor = root_floor(scale, linear, constant)
        new_twice = root_floor(2 * scale, linear, constant)
        bit, output = new_floor - 3 * floor, new_twice - 3 * twice
        next_carry = new_twice - 2 * new_floor
        require(next_carry in (0, 1) and output == 2 * bit + next_carry - 3 * carry,
                "ordinary ternary recurrence")
        if next_carry != carry:
            require(output == 1 and bit == 2 * carry, "trit at carry flip")
        up += next_carry > carry
        down += next_carry < carry
        middle += output == 1
        require(2 * up == middle + next_carry - initial
                and 2 * down == middle - next_carry + initial, "flip endpoint identities")
        floor, twice, carry = new_floor, new_twice, next_carry
    return middle


def suffix_minimum(linear, constant, arc, scale=10 ** 8):
    slope = root_floor(2 * scale, linear, constant)
    words = [0]
    for _ in range(8):
        words = [3 * w + trit for w in words for trit in (0, 2)]
    points = [(slope * (3 * w + 2)) % scale for w in words]
    trim = 9 * scale // 1000
    largest = 3 ** 9 - 1
    require(2 * Fraction(largest, 3 ** 14) + Fraction(largest, scale)
            < Fraction(9, 1000), "two-cut suffix perturbation")
    left, right = arc[0] * scale // 100 + trim, arc[1] * scale // 100 - trim
    changes = Counter()
    for point in points:
        changes[(left - point) % scale] += 1
        changes[(right - point) % scale] -= 1
    # The count at zero includes events there. Each remaining event starts a cell.
    count = sum(left <= point < right for point in points)
    minimum = count
    for start in sorted(changes):
        if start:
            count += changes[start]
            minimum = min(minimum, count)
    require(len(points) == 256 and sum(changes.values()) == 0, "closed sweep")
    return minimum


def discrepancy_blocks():
    cases = anchored_with_hits = 0
    for base in (2, 3, 6):
        for den in (31, 97):
            orbit = [1]
            for _ in range(27):
                orbit.append(base * orbit[-1] % den)
            residues = [((base - 1) * u) % den for u in orbit]
            distances = [min(r, den - r) for r in residues]
            scale = base
            for k in (1, 2, 3):
                scale *= base
                hits = []
                for t in range(k - 1, len(orbit) - 1):
                    if (base + 1) * distances[t] >= den and (not hits or t - hits[-1] >= k):
                        hits.append(t)
                for start in range(den):
                    # Every grid-aligned circular arc of integer width <= den * L_k.
                    largest = den // ((base + 1) * scale)
                    for width in range(largest + 1):
                        inside = [(u - start) % den < width for u in orbit]
                        if any(a and b for a, b in zip(inside, inside[1:])):
                            anchored_with_hits += bool(hits)
                            require(all(not inside[t - j] for t in hits for j in range(k)),
                                    "short-arc predecessor exclusion")
                        else:
                            require(2 * inside.count(False) >= len(orbit) - 1,
                                    "no adjacent pair in arc")
                        cases += 1
    require(anchored_with_hits > 0, "at least one anchored arc with hits")
    return cases, anchored_with_hits


def root_floor(scale, linear, constant, orientation=1):
    """floor(scale * y) for the chosen irrational root of y² + By + C."""
    discriminant = linear ** 2 - 4 * constant
    radical = isqrt(discriminant * scale ** 2)
    signed_floor = radical if orientation == 1 else -radical - 1
    value = (-linear * scale + signed_floor) // 2
    left = value ** 2 + linear * scale * value + constant * scale ** 2
    right = left + 2 * value + 1 + linear * scale
    require(orientation * left < 0 < orientation * right, "quadratic floor bracket")
    return value


def binary_support(linear, constant, orientation):
    bits = 256
    prefix = root_floor(1 << bits, linear, constant, orientation)
    support = [i for i in range(1, bits + 1) if (prefix >> (bits - i)) & 1]
    occupied = set(support)
    carry = [-constant]
    for n in range(1, 181):
        pairs = sum(n - i in occupied for i in support if i < n)
        carry.append(2 * carry[-1] - pairs - linear * (n in occupied))

    holes = 0
    for m in range(1, 91):
        d = 1 << m
        full = prefix >> (bits - 2 * m)
        old, new = divmod(full, d)
        fibers = [0] * (m + 1)
        mixed_integer = 0
        for i in support:
            if i > m:
                break
            for k in support:
                if m < k <= 2 * m:
                    h = i + k - 2 * m
                    if h > 0:
                        fibers[h] += 1
                    else:
                        mixed_integer += 1 << (-h)
        weighted = sum(fibers[h] << (m - h) for h in range(1, m + 1))
        require(old * new == d * mixed_integer + weighted, "reflected product")

        # Multiply the signed identity by d and reduce y² modulo y²+By+C.
        # The coefficient of y and the remaining integer are checked separately.
        slope = linear * d + 2 * old
        require(-linear * d ** 3 - 2 * old * d ** 2 + slope * d ** 2 == 0,
                "linear term of signed identity")
        rhs = -constant * d ** 3 + d * old ** 2 - slope * full
        require(d * carry[2 * m] - 2 * weighted == rhs, "signed two-cut identity")

        if linear > 0 and carry[2 * m] == 2:
            gap1 = next(i - m for i in support if i > m)
            gap2 = next(i - 2 * m for i in support if i > 2 * m)
            window = min(2 * gap1 + 2, gap2 + 2)
            if window <= m:
                require(0 in fibers[1:window + 1], "occupied every reflected fiber")
                holes += 1
    return holes


def ternary_support(linear, constant):
    scales = [1]
    for _ in range(512):
        scales.append(scales[-1] * 3)
    floors = [root_floor(s, linear, constant) for s in scales]
    nearest = [(root_floor(2 * s, linear, constant) + 1) // 2 for s in scales]
    ordinary = [0] + [v - 3 * u for u, v in zip(floors, floors[1:])]
    balanced = [0] + [v - 3 * u for u, v in zip(nearest, nearest[1:])]
    require(set(balanced) <= {-1, 0, 1}, "balanced alphabet")
    require(all(e != 1 for e, t in zip(ordinary[1:], balanced[1:]) if t == 0),
            "zero balanced digit")
    nonzero = [i for i, value in enumerate(balanced) if value]
    for i, j in zip(nonzero, nonzero[1:]):
        require((ordinary[i] == 1) == (balanced[i] == balanced[j]), "sign equivalence")

    high = low = 0
    charged = set()
    delta = linear ** 2 - 4 * constant
    for i, j, k, last in zip(nonzero, nonzero[1:], nonzero[2:], nonzero[3:]):
        scale, value = scales[i], nearest[i]
        norm = value ** 2 + linear * scale * value + constant * scale ** 2
        magnitude = scales[j - i] * abs(norm)
        if (2 * magnitude) ** 2 >= (2 * scale + 1) ** 2 * delta:
            require(balanced[j] == balanced[k] and ordinary[j] == 1, "high norm band")
            charged.add(j)
            high += 1
        if (6 * magnitude) ** 2 <= (4 * scale - 3) ** 2 * delta:
            require(k == j + 1 and balanced[j] == -balanced[k] == -balanced[last]
                    and ordinary[k] == 1, "low norm band")
            charged.add(k)
            low += 1
    require(2 * len(charged) >= high + low, "two-to-one charging")
    return len(nonzero) - 3, high, low, len(charged)


def power(base, exponent):
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def pi_bracket():
    lower = 16 * (Fraction(1, 5) - Fraction(1, 3 * 125)) - Fraction(4, 239)
    require(lower > Fraction(157, 50) > Fraction(25, 8), "lower bracket for pi")
    return lower, Fraction(355, 113)


def empty_run_constants():
    """Constants K_{k,L}, the base-four and base-eight coefficients, base nine."""
    def from_sum(k, level):
        weight = sum((1 << (j - 1)) * (2 * k + j - 2) for j in range(1, level + 1))
        return Fraction(k * (2 << level), k * k + weight)

    def closed(k, level):
        return Fraction(2 * k * (1 << level),
                        (2 * k + level - 3) * (1 << level) + k * k - 2 * k + 3)

    for k in range(2, 65):
        for level in range(1, 17):
            require(from_sum(k, level) == closed(k, level), "closed form of K")
    require(from_sum(2, 1) == Fraction(8, 7) and from_sum(3, 2) == Fraction(12, 13),
            "base four and base eight constants")
    for k in range(2, 501):
        require(from_sum(k, 2) == Fraction(8 * k, k * k + 6 * k - 1), "K_{k,2}")
        require(k * from_sum(k, 2) > 2 and 6 * k * k - 12 * k + 2 > 0, "K_{k,2} > 2/k")
    pi_low, pi_high = pi_bracket()
    # 4K/pi compared with the square of each printed decimal, pi < 355/113.
    require(Fraction(32, 7) * Fraction(113, 355) > Fraction(12062, 10000) ** 2,
            "2 sqrt(8/(7 pi)) > 1.2062")
    require(Fraction(48, 13) * Fraction(113, 355) > Fraction(10841, 10000) ** 2,
            "2 sqrt(12/(13 pi)) > 1.0841")
    # c = sqrt(8/pi): 9/4 < c^2 < 64/25 and 1.5957 < c.
    require(Fraction(9, 4) < 8 * Fraction(113, 355) and 8 < Fraction(64, 25) * pi_low,
            "bracket for c")
    require(Fraction(15957, 10000) ** 2 < 8 * Fraction(113, 355), "c > 1.5957")
    require(Fraction(1069, 1000) ** 2 < Fraction(8, 7), "sqrt(8/7) > 1.069")
    require(Fraction(3, 2) * Fraction(69, 1000) > Fraction(17, 200),
            "c (sqrt(8/7) - 1) > 17/200")
    require((Fraction(15957, 10000) + Fraction(17, 200)) ** 2
            > 2 * Fraction(11884, 10000) ** 2, "Lean base-four constant > 1.1884")
    for d in (Fraction(1, 12), Fraction(17, 200)):
        require(7 * Fraction(8, 5) * d + 3 * d * d < 1, "parity contradiction 7cd+3d^2<1")
    require(2 * (Fraction(8, 7) - 1) > 2 * Fraction(1, 12) * Fraction(8, 5)
            + Fraction(1, 144), "paper base-four margin")
    for p, level, expected in ((1, 3, Fraction(27, 34)), (4, 1, Fraction(6, 5))):
        weight = sum(power(3, j - 1) * (2 + j) for j in range(1, level + 1))
        require(weight * 4 == (2 * level + 3) * power(3, level) - 3, "base-nine weight")
        require(Fraction(4 * p * power(3, level), 16 + 2 * p * weight) == expected,
                "base-nine coefficient")
    return (64, 16, 500)


def family_digits(exponent, trace, constant, count):
    """floor(2^n x), floor(2^n x') for the roots of 2^e X^2 - sX + p."""
    delta = trace * trace - (constant << (exponent + 2))
    require(delta > 0 and isqrt(delta) ** 2 != delta, "irrational real roots")
    divisor = 1 << (exponent + 1)
    larger, smaller = [], []
    for n in range(count + 1):
        radical = isqrt(delta << (2 * n))
        larger.append(((trace << n) + radical) // divisor)
        smaller.append(((trace << n) - radical - 1) // divisor)
    return larger, smaller


def bits_of(floors):
    return [0] + [floors[n] - 2 * floors[n - 1] for n in range(1, len(floors))]


def carry_table(bits, linear, constant):
    limit = len(bits) - 1
    carry, ones, table = constant, 0, [constant]
    for n in range(1, limit + 1):
        pairs = sum(bits[i] * bits[n - i] for i in range(1, n))
        ones += bits[n]
        carry = 2 * carry - pairs - linear * bits[n]
        require(1 <= carry <= ones + linear + 2, "family positive carry bounds")
        table.append(carry)
    return table


def aligned_blocks(bits, width, blocks):
    limit = width * blocks
    pairs = [0] * (limit + 1)
    for i in range(1, limit + 1):
        if bits[i]:
            for j in range(1, limit - i + 1):
                pairs[i + j] += bits[j]
    occupied = [any(bits[width * (b - 1) + 1: width * b + 1]) for b in range(1, blocks + 1)]
    ordered = sum(1 for b in range(1, blocks + 1) for d in range(1, blocks + 2 - b)
                  if occupied[b - 1] and occupied[d - 1])
    diagonal = sum(1 for b in range(1, blocks + 1) if occupied[b - 1] and 2 * b <= blocks + 1)
    unordered = (ordered + diagonal) // 2
    nonzero = sum(occupied)
    require(2 * unordered <= ordered + nonzero, "2U <= P + A")
    require(sum(pairs[1:]) <= width * width * ordered, "pair mass <= k^2 P")
    return pairs, nonzero


def quadratic_family():
    roots = ((0, 0, -2), (0, 1, -1), (0, 0, -3), (0, 0, -5), (0, 0, -8), (0, 0, -12),
             (0, -11, 29), (0, 3, 1), (0, -4, 1), (0, 5, 3), (0, 2, -7), (0, 0, -18))
    checked = 0
    for _, trace, constant in roots:
        larger, smaller = family_digits(0, trace, constant, 160)
        big, small = bits_of(larger), bits_of(smaller)
        require(all(u + v == 1 for u, v in zip(big[1:], small[1:])), "complement digits")
        require(set(big) <= {0, 1}, "binary digits")
        base = larger[0]
        linear, c0 = 2 * base - trace, -(base * base - trace * base + constant)
        require(linear >= 1 and c0 >= 1 and c0 <= linear, "normalized family coefficients")
        table = carry_table(big, linear, c0)
        ones = sum(big)
        require(sum(1 for n in range(len(table)) if table[n] == 1) <= 1 + 2 * ones,
                "odd carry count")
        for blocks in (10, 20, 30, 40, 53):
            aligned_blocks(big, 3, blocks)
            limit = 2 * blocks
            pairs, nonzero = aligned_blocks(big, 2, blocks)
            singles = sum(1 for b in range(1, blocks + 1)
                          if big[2 * b - 1] + big[2 * b] == 1)
            triples = sum(1 for b in range(1, blocks + 1) if big[2 * b - 1] and big[2 * b])
            ones_through = sum(big[1:limit + 1])
            require(ones_through == singles + 2 * triples and nonzero == singles + triples,
                    "base-four digit accounting")
            defect = sum(abs(pairs[n] - 2) for n in range(1, limit + 1))
            require(2 * defect >= 2 * limit - 4 * triples - 2 * singles * ones_through
                    + singles * singles, "base-four parity defect inequality")
            checked += 1
    dyadic = ((1, 0, -1), (2, 1, -1), (3, 1, -1), (1, 3, -1), (2, -5, -1))
    for exponent, trace, constant in dyadic:
        larger, smaller = family_digits(exponent, trace, constant, 120)
        monic_l, monic_s = family_digits(0, trace, constant << exponent, 120)
        big, small = bits_of(larger), bits_of(smaller)
        mbig, msmall = bits_of(monic_l), bits_of(monic_s)
        require(all(big[n + exponent] == mbig[n] and small[n + exponent] == msmall[n]
                    and mbig[n] + msmall[n] == 1 for n in range(1, 120 - exponent)),
                "dyadic shift and complement")
        checked += 1
    return len(roots), len(dyadic), checked


def ternary_phase57():
    triples = 0
    for digits in range(27):
        word = (digits // 9, digits // 3 % 3, digits % 3)
        for carry_out in (0, 1):
            # e_j = 2 a_j + c_j - 3 c_{j-1}, with c_j the carry out of position j.
            outputs, carry = [], carry_out
            for place in (2, 1, 0):
                value = 2 * word[place] + carry
                previous = value // 3
                outputs.append(value - 3 * previous)
                carry = previous
            require(carry in (0, 1) and all(0 <= e < 3 for e in outputs), "carry range")
            result = tuple(reversed(outputs))
            if result == (1, 0, 2):
                require(word in ((0, 1, 2), (2, 0, 1)), "102 pulls back to 012 or 201")
                triples += 1
            if result == (1, 2, 0):
                require(word in ((0, 2, 1), (2, 1, 0)), "120 pulls back to 021 or 210")
                triples += 1
    require(triples == 4, "each trigger has two preimages")
    for k in range(3, 15):
        modulus, value, order = 1 << (k + 1), 3, 1
        while value != 1:
            value, order = value * 3 % modulus, order + 1
        require(order == 1 << (k - 1), "order of 3 modulo 2^(k+1)")
    for k in range(3, 7):
        modulus = 1 << (k + 1)
        for a in range(1, modulus, 2):
            orbit, value = set(), a
            for _ in range(1 << (k - 1)):
                orbit.add(value)
                value = value * 3 % modulus
            require(all((b in orbit) == (a % 8 // 4 == b % 8 // 4)
                        for b in range(1, modulus, 2)), "dyadic cosets")
    count = 0
    scales = [1]
    for _ in range(420):
        scales.append(scales[-1] * 3)
    floors = [isqrt(5 * scale * scale) for scale in scales]
    digit = [floors[n + 1] - 3 * floors[n] for n in range(len(floors) - 1)]
    hits = 0
    for m in range(4, 400):
        residue = floors[m] * floors[m] % scales[m]
        if 81 * residue >= 4 * scales[m] and 2 * residue <= scales[m]:
            require(digit[m] == 1 or digit[m + 1] == 1, "sqrt(5) residue band")
            hits += 1
        count += 1
    require(hits > 50 and floors[8] == 14670, "band is not vacuous")
    require(floors[8] * floors[8] % scales[8] == 1539 and scales[8] == 6561
            and digit[8] == 2 and digit[9] == 1, "cut 8 witness")
    # 56/81 has no trit 1 but 8 * 56/81 begins with 11; 8 * (1/16) = 1/2 = 0.111..._3.
    expansion, value = [], Fraction(56, 81)
    for _ in range(12):
        value *= 3
        expansion.append(value.numerator // value.denominator)
        value -= expansion[-1]
    require(expansion[:4] == [2, 0, 0, 2] and 1 not in expansion, "56/81 expansion")
    value, prefix = Fraction(448, 81) - 5, []
    for _ in range(4):
        value *= 3
        prefix.append(value.numerator // value.denominator)
        value -= prefix[-1]
    require(prefix[:2] == [1, 1], "8 * 56/81 begins with 11")
    value, prefix = Fraction(1, 2), []
    for _ in range(4):
        value *= 3
        prefix.append(value.numerator // value.denominator)
        value -= prefix[-1]
    require(prefix == [1, 1, 1, 1], "8 * (1/16) is 0.1111 in base three")
    return hits, count


def main():
    sys.stdout.reconfigure(newline="\n")
    audit_source(Path(__file__).read_text(encoding="utf-8"))
    for invalid in ("v = 1/2", "v /= 2", "assert True", "v = 0.5", "v = 1j",
                    "v = 2 ** -1", "v = 2 ** e", "v = float(1)"):
        try:
            audit_source(invalid)
        except ValueError:
            continue
        raise ValueError("source guard missed a negative control")
    transfers()
    overshoot_constants()
    intervals = [interval_charges(b, 128) for b in (2, 1)]
    require(intervals == [8256, 8256], "interval coverage")
    flips = [ternary_companion(b, c, 256) for b, c in ((1, -1), (0, -2))]
    minima = [suffix_minimum(b, c, arc) for b, c, arc in (
        (1, -1, (52, 73)), (0, -2, (39, 67)), (0, -5, (5, 45)), (0, -8, (1, 11)))]
    require(minima == [38, 63, 80, 15], "four-root translated suffix minima")
    arcs = discrepancy_blocks()
    roots = ((2, -1, 1), (1, -1, 1), (-4, 2, -1), (-3, 1, -1))
    holes = [binary_support(*root) for root in roots]
    require(holes == [2, 0, 0, 0], "positive-orientation hole counts")
    ternary = [ternary_support(0, -2), ternary_support(-1, -1)]
    require(ternary == [(338, 160, 61, 160), (353, 189, 55, 189)], "norm flag counts")
    print("Exact transfers: quadratic, cubic, quartic, uniform, compact.")
    print("Two-cut identity: 4 orientations x 90 cuts; positive hole witnesses:", holes[:2])
    print("Ternary windows (completed, high, low, distinct) for sqrt(2), phi:", ternary)
    print("One-count interval charges through 128 for sqrt(2), phi:", intervals)
    print("Overshoot > 1/480; certified mass and 9/100 density imply strict Abel excess.")
    print("Ternary flips through 256 for phi, sqrt(2):", flips, "four-root minima:", minima)
    print("Discrepancy arcs (total, anchored with hits):", arcs)
    constants = empty_run_constants()
    family = quadratic_family()
    ternary57 = ternary_phase57()
    print("Empty-run constants K_{k,L}: 8/7, 12/13, K_{k,2} > 2/k; (k, L, k_2) maxima:", constants)
    print("Family (monic roots, dyadic roots, aligned/parity checks):", family)
    print("Sqrt(5) residue-band hits and cuts through 400:", ternary57)


if __name__ == "__main__":
    main()
