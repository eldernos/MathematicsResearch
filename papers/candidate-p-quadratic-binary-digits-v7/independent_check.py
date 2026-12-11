"""Finite exact checks for the Phase 56 through 59 manuscript on algebraic digits.

Run with python3 -I -B or python3 -I -B -O. No project files or imports are
needed. The two full Fourier row replays have separate commands in VERIFICATION.md.
Phase 57 additions: family normalization and carry bounds, aligned block
inequalities, empty-run constants, base-four constants, ternary permutations,
dyadic orders and the square-root-of-five residue band. All are finite checks.
Phase 58 additions: the all-radix constants K_b^+ and their decimals, a digit
replay of the all-radix interval inequality, the opposite-orientation zero-carry
control, the multiplier window, the saturation-endpoint margins, and the ternary
forcing bands, narrow-residue windows, nonvanishing residues, Pell valuations and
omission coefficients. Phase 59 checks signed multiplier prefixes and carries,
the binary minimum-weight witnesses, and the published coefficient comparisons.
Nothing here is a limiting statement.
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


def clog(base, value):
    """Least s >= 0 with value <= base^s."""
    level, size = 0, 1
    while size < value:
        level, size = level + 1, size * base
    return level


def radix_parameters(base):
    """Depth L, base factor h and post-run charge D of the all-radix window argument."""
    factor = 2 if base % 2 == 0 else 1
    level = 1 if base % 2 == 0 else 2
    bump = min(factor * (base - 1) * power(base, level),
               factor * (power(base, level + 1) - 1) - 2 * (base - 1) ** 2)
    return factor, level, max(bump, 0)


def window_charge(base, factor, level):
    return factor * (base - 1) * sum(j * power(base, j - 1) for j in range(1, level + 1))


def radix_k_window(base, level=None, bump=None, factor=None):
    """K(b, L, D) = 2 (h b^L + D) / (2 (b - 1) + Gamma + D L)."""
    default = radix_parameters(base)
    factor = default[0] if factor is None else factor
    level = default[1] if level is None else level
    bump = default[2] if bump is None else bump
    gamma = window_charge(base, factor, level)
    return Fraction(2 * (factor * power(base, level) + bump),
                    2 * (base - 1) + gamma + bump * level)


def radix_k_closed(base):
    if base % 2 == 0:
        return Fraction(3 * base - 2, 2 * (base - 1))
    bump = base ** 3 - 2 * (base - 1) ** 2 - 1
    return Fraction(2 * (base * base + bump), (base - 1) * (2 * base + 3) + 2 * bump)


def radix_k_baseline(base):
    if base % 2 == 0:
        return Fraction(base, base - 1)
    return Fraction(2 * base * base, (base - 1) * (2 * base + 3))


def radix_pair_error(base, factor, level, bump, linear):
    k = base - 1
    g = factor * power(base, level) + bump
    q = window_charge(base, factor, level) + bump * level
    v = base * (k + base + linear) + linear * k
    return k * (q + 6 * g * (level + 2)) + 2 * v


def all_radix_constants():
    """Closed forms of K_b^+, the explicit values, the limits and the printed decimals."""
    for base in range(2, 401):
        factor, level, bump = radix_parameters(base)
        k_plus = radix_k_window(base)
        require(k_plus == radix_k_closed(base), "closed form of K_b^+")
        require(radix_k_baseline(base) <= k_plus, "K_b <= K_b^+")
        require((base >= 4) == (radix_k_baseline(base) < k_plus), "K_b^+ > K_b exactly from b = 4")
        if base % 2 == 0:
            require((factor, level, bump) == (2, 1, 4 * (base - 1)), "even parameters")
            require(k_plus - Fraction(3, 2) == Fraction(1, 2 * (base - 1)), "even limit 3/2")
        else:
            require((factor, level) == (1, 2) and bump == base ** 3 - 2 * (base - 1) ** 2 - 1,
                    "odd parameters")
            require(0 <= 1 - k_plus < Fraction(1, base * base), "odd limit 1")
            if base >= 5:
                require(1 - k_plus < Fraction(1, 2 * base * (base - 2)), "odd gap to 1")
        require(k_plus >= Fraction(117, 118), "K_b^+ >= 117/118 for every checked b")
        require(Fraction(995, 1000) ** 2 < k_plus, "sqrt(K_b^+) > 0.995")
    # The depth is optimal among the nested windows without the post-run charge (D = 0).
    for base in range(2, 41):
        factor, chosen_level, _ = radix_parameters(base)
        best = radix_k_window(base, chosen_level, 0, factor)
        for level in range(0, 13):
            require(radix_k_window(base, level, 0, factor) <= best, "depth optimality of the nested window")
    for base in range(2, 41):
        for level in range(0, 13):
            require((base - 1) ** 2 * sum(j * power(base, j - 1) for j in range(1, level + 1))
                    == power(base, level) * ((base - 1) * level - 1) + 1, "window sum identity")
    explicit = {2: Fraction(2), 3: Fraction(1), 4: Fraction(5, 3), 5: Fraction(117, 118),
                8: Fraction(11, 7), 9: Fraction(227, 228), 10: Fraction(14, 9)}
    for base, value in explicit.items():
        require(radix_k_closed(base) == value, "explicit K_b^+")
    require(radix_k_baseline(8) == Fraction(8, 7) and radix_k_baseline(5) == Fraction(25, 26),
            "baseline constants")
    require(power(3, 3) - 2 * 4 - 1 == 18 and 125 - 2 * 16 - 1 == 92 and 729 - 2 * 64 - 1 == 600,
            "odd bump D_3, D_5, D_9")
    # Kernel-verified normalized thresholds: |  square roots compared by rational squares.
    pi_upper = Fraction(355, 113)
    certificate = Fraction(585561, 500000)
    table = (
        (2, "1.41421", "1.516575", "1.530439", "1.59576"),
        (3, "1.00000", "1.07238", "1.08218", "1.12837"),
        (4, "1.29099", "1.38443", "1.39709", "1.45673"),
        (5, "0.99575", "1.06782", "1.07758", "1.12358"),
        (8, "1.25356", "1.34430", "1.35658", "1.41449"),
        (9, "0.99780", "1.07002", "1.07980", "1.12590"),
        (10, "1.24721", "1.33749", "1.34972", "1.40733"),
    )
    for base, elementary, lean, mass, frequent in table:
        k_plus = explicit[base]
        require(Fraction(elementary) ** 2 <= k_plus, "elementary liminf decimal")
        require(Fraction(lean) ** 2 < Fraction(23, 20) * k_plus, "23/20 decimal")
        require(Fraction(mass) ** 2 < certificate * k_plus, "435-leaf decimal")
        require(Fraction(frequent) ** 2 * pi_upper < 4 * k_plus, "limsup decimal")
        require(k_plus < Fraction(23, 20) * k_plus < certificate * k_plus, "order of thresholds")
        require(Fraction(1, base - 1) ** 2 < k_plus, "above the Bugeaud-Ridout constant")
    # Binary: the new constants reproduce sqrt(2), sqrt(23/10), sqrt(585561)/500 and sqrt(8/pi).
    require(Fraction(23, 20) * 2 == Fraction(23, 10) and certificate * 2 == Fraction(585561, 250000),
            "binary reduction")
    require(Fraction("1.530439") ** 2 < Fraction(585561, 250000) < Fraction("1.530440") ** 2,
            "binary decimal bracket: 1.530439 < sqrt(585561)/500 < 1.530440")
    require(Fraction("1.530440") ** 2 > Fraction(585561, 250000), "1.53044 is not a lower bound")
    require(Fraction("1.35659") ** 2 > certificate * Fraction(11, 7),
            "1.35659 is not a lower bound for base eight")
    require(Fraction("1.3375") ** 2 > Fraction(23, 20) * Fraction(14, 9),
            "1.3375 is not a lower bound for base ten at 23/20")
    # Limits along even and odd bases and their decimals (pi < 355/113).
    require(Fraction("1.38197") ** 2 * pi_upper < 4 * Fraction(3, 2), "sqrt(6/pi) > 1.38197")
    require(Fraction("1.12837") ** 2 * pi_upper < 4, "2/sqrt(pi) > 1.12837")
    # K_{k,L} (Phase 57) is dominated by 3/2 < K^+_{2^k}: Theorem G supersedes Theorem F(iv).
    for k in range(2, 65):
        for level in range(1, 17):
            k_kl = Fraction(2 * k * (1 << level),
                            (2 * k + level - 3) * (1 << level) + k * k - 2 * k + 3)
            require(k_kl < Fraction(3, 2) < radix_k_closed(1 << k), "supersession of K_{k,L}")
    require(radix_k_closed(4) > Fraction(8, 7) and radix_k_closed(8) > Fraction(12, 13),
            "base four and eight supersession")
    require(Fraction("1.45673") ** 2 * pi_upper < 4 * Fraction(5, 3), "2 sqrt(5/(3 pi)) > 1.45673")
    require(Fraction("1.45673") > Fraction("1.20629") > Fraction("1.18848"), "ordering of base-four constants")
    # Carry-window factor for non-monic leading coefficients (Lean w = clog_b a + 1).
    require(clog(3, 2) == 1 and Fraction(1, 4) == radix_k_closed(3) * Fraction(1, 4),
            "2X^2 - 1 in base three: K/4")
    require(clog(4, 2) == 1 and 2 ** 1 == 2 and 4 % 2 == 0 and radix_k_closed(4) == Fraction(5, 3),
            "2 divides 4: zero loss in base four")
    for base in (3, 4, 10):
        for a in range(1, base * base + 1):
            require(a <= power(base, clog(base, a)), "clog bound")
    return len(explicit), 400


def root_digits(base, count, trace, constant, orientation):
    """floor(base^n x) for the larger (1) or smaller (-1) root of X^2 - trace X + constant."""
    delta = trace * trace - 4 * constant
    require(delta > 0 and isqrt(delta) ** 2 != delta, "irrational real roots")
    floors, scale = [], 1
    for _ in range(count + 1):
        radical = isqrt(delta * scale * scale)
        if orientation == 1:
            floors.append((trace * scale + radical) // 2)
        else:
            floors.append((trace * scale - radical - 1) // 2)
        scale *= base
    return floors


def radix_replay(base, trace, constant, count):
    """Normalization, carries, parity and the interval inequality of Theorem G on a prefix."""
    larger = root_digits(base, count, trace, constant, 1)
    smaller = root_digits(base, count, trace, constant, -1)
    floor_part = larger[0]
    linear = 2 * floor_part - trace
    c0 = -(floor_part * floor_part - trace * floor_part + constant)
    require(linear >= 1 and 1 <= c0 <= linear, "normalized coefficients 1 <= C <= B")
    digits = [0] + [larger[n] - base * larger[n - 1] for n in range(1, count + 1)]
    others = [0] + [smaller[n] - base * smaller[n - 1] for n in range(1, count + 1)]
    require(all(0 <= digits[n] < base for n in range(1, count + 1)), "base-b digits")
    require(all(digits[n] + others[n] == base - 1 for n in range(1, count + 1)),
            "digit complement of the smaller root")
    nonzero = [0] * (count + 1)
    for n in range(1, count + 1):
        nonzero[n] = nonzero[n - 1] + (digits[n] != 0)
    require(nonzero == [0] + [sum(1 for e in others[1:n + 1] if e != base - 1) for n in range(1, count + 1)],
            "nonmaximal digits of the smaller root equal nonzero digits of the larger")
    carries = [c0]
    weighted = [0] * (count + 1)
    unit_pairs = [0] * (count + 1)
    for m in range(1, count + 1):
        weighted[m] = sum(digits[i] * digits[m - i] for i in range(1, m))
        unit_pairs[m] = sum(1 for i in range(1, m) if digits[i] and digits[m - i])
        carries.append(base * carries[-1] - weighted[m] - linear * digits[m])
        require(1 <= carries[m] <= (base - 1) * nonzero[m] + base + linear, "carry bounds 1 <= T <= (b-1)A+b+B")
        if base % 2 == 0 and digits[m] == 0 and (m % 2 == 1 or digits[m // 2] % 2 == 0):
            require(carries[m] % 2 == 0 and carries[m] >= 2, "even carry at a regular cut")
        require(weighted[m] <= (base - 1) ** 2 * unit_pairs[m], "weighted pair mass <= (b-1)^2 pairs")
    if base % 2 == 0:
        ones = sum(1 for m in range(count + 1) if carries[m] == 1)
        require(ones <= 1 + nonzero[count] + nonzero[count // 2], "carries equal to 1 are few")
    factor, level, bump = radix_parameters(base)
    numerator = 2 * (base - 1) * (factor * power(base, level) + bump)
    denominator = (base - 1) * (2 * (base - 1) + window_charge(base, factor, level) + bump * level)
    error = radix_pair_error(base, factor, level, bump, linear)
    prefix = [0] * (count + 1)
    for m in range(1, count + 1):
        prefix[m] = prefix[m - 1] + unit_pairs[m]
    checked = 0
    for u in range(count + 1):
        for v in range(u, count + 1):
            pairs = prefix[v] - prefix[u]
            require(numerator * (v - u) <= denominator * pairs + error * (nonzero[count] + 1),
                    "all-radix interval inequality")
            unordered = sum((unit_pairs[m] + (1 if m % 2 == 0 and digits[m // 2] else 0)) // 2
                            for m in range(u + 1, v + 1))
            require(2 * unordered <= pairs + nonzero[count // 2], "ordered-to-unordered conversion")
            checked += 1
    return checked


def all_radix_replay():
    roots = ((0, -2), (0, -3), (0, -5), (0, -8), (0, -12), (1, -1), (-11, 29), (3, 1), (4, -3))
    total = 0
    for base in (2, 3, 4, 5, 8, 9, 10):
        count = 40 if base <= 4 else 28
        for trace, constant in roots:
            total += radix_replay(base, trace, constant, count)
    return total


def zero_carry_control():
    """Smaller root of X^2 - b^m X + 1 has zero signed carries on m..2m-1 (opposite orientation)."""
    controls = 0
    for base in (2, 3, 4, 10):
        for m in range(2, 7):
            q = power(base, m)
            floors = root_digits(base, 2 * m, q, 1, -1)
            digits = [0] + [floors[n] - base * floors[n - 1] for n in range(1, 2 * m + 1)]
            require(all(digits[n] == (1 if n == m else 0) for n in range(1, 2 * m)),
                    "only digit one at position m")
            carry = -1
            for n in range(1, 2 * m):
                square = sum(digits[i] * digits[n - i] for i in range(1, n))
                carry = base * carry - square + q * digits[n]
                if n >= m:
                    require(carry == 0, "zero signed carry")
            controls += 1
    return controls


def scaled_digits(base, numer_shift, radicand, divisor, count):
    """Greedy digit prefix of (numer_shift + sqrt(radicand)) / divisor, via exact floors."""
    floors, scale = [], 1
    for _ in range(count + 1):
        floors.append((numer_shift * scale + isqrt(radicand * scale * scale)) // divisor)
        scale *= base
    return [0] + [floors[n] - base * floors[n - 1] for n in range(1, count + 1)]


def multiplier_window():
    """nonzeroCount(b, a x, N) <= (s + 1) nonzeroCount(b, x, N + s) when a <= b^s."""
    shifts = 0
    for base in (3, 4, 10):
        for a in list(range(1, 2 * base + 1)) + [base * base, base * base - 1]:
            s = clog(base, a)
            for shift, radicand, divisor in ((0, 8, 2), (1, 5, 2), (0, 12, 2), (0, 5, 1)):
                limit = 36
                scaled = scaled_digits(base, a * shift, a * a * radicand, divisor, limit + s)
                direct = scaled_digits(base, shift, radicand, divisor, limit + s)
                for n in range(0, limit + 1):
                    left = sum(1 for e in scaled[1:n + 1] if e)
                    right = sum(1 for e in direct[1:n + s + 1] if e)
                    require(left <= (s + 1) * right, "multiplier window inequality")
                shifts += 1
    # Divisibility a | b^t: digit n + t of x equals digit n of b^t x (zero loss).
    for base, a, t in ((4, 2, 1), (10, 5, 1), (10, 4, 2), (3, 9, 2), (2, 8, 3)):
        require(power(base, t) % a == 0, "a divides a radix power")
        x_digits = scaled_digits(base, 0, 2, 1, 60)
        scaled = scaled_digits(base, 0, power(base, 2 * t) * 2, 1, 60 - t)
        require(all(x_digits[n + t] == scaled[n] for n in range(1, 60 - t + 1)), "shift removes t digits")
    return shifts


def saturation_arithmetic():
    """Margins used by the finite packing step of the unconditional endpoint (Lean receipt)."""
    require(Fraction(19, 10) - Fraction(7, 4) == Fraction(3, 20), "energy minus heavy columns")
    # m Lambda >= 3N/20 with m = 5 sqrt(D sqrt N), D = 3 sqrt(Lambda) gives
    # Lambda^(5/4) >= (sqrt 3 / 100) N^(3/4); (sqrt 3 / 100) >= 1 / (36 sqrt 3) since 108 >= 100.
    require(3 * 36 >= 100 and 3 * 40 > 100 and 36 < 40, "36 sqrt(3) closes, with slack under 40 sqrt(3)")
    return 36, 40


def ternary_digits_of(value, length):
    word = []
    for _ in range(length):
        word.append(value % 3)
        value //= 3
    return "".join(str(t) for t in reversed(word))


def sqrt_bracket(integer, places):
    scale = power(10, places)
    low = isqrt(integer * scale * scale)
    return Fraction(low, scale), Fraction(low + 1, scale)


def ternary_phase58():
    """Phase 58 ternary additions: forcing bands, nonvanishing residues, dual-constant windows."""
    d_low, d_high = sqrt_bracket(20, 15)
    # Band (1): forces a trit 1 in two places; contains [4/81, 1/2] from cut 4.
    for m in range(4, 61):
        h = power(3, m)
        left = (Fraction(9, 2) - d_low) * Fraction(8, 9) + Fraction(64, 81 * h)
        require(left < Fraction(4, 81) and Fraction(9, 2) > d_high, "two-trit band endpoints")
    # Band (2): six trits, from cut 12.  Right endpoint 1 - 163 d/729 + (163/729)^2/h > 1/20000.
    require(163 * 163 * 20 < 729 * 729 and 326 * 326 * 5 == 531380 < 531441 == 729 * 729,
            "163 d < 729")
    right_lower = 1 - Fraction(163, 729) * d_high
    require(right_lower > Fraction(1, 20000), "six-trit band contains [0, 1/20000]")
    words = []
    for j in range(1, 5):
        s, t = Fraction(163 * j, 729), Fraction(163 * j + 1, 729)
        require(d_high * s < j, "f(s_j) < j for every h")
        require(d_low * t - Fraction(t.numerator ** 2, t.denominator ** 2 * power(3, 12)) > j,
                "j < f(t_j) from h = 3^12")
        words.append(ternary_digits_of(163 * j, 6))
    require(words == ["020001", "110002", "200010", "220011"], "six-trit cylinder words")
    require(ternary_digits_of(162, 6) == "020000", "predecessor cylinder")
    # Dual-constant narrow residues.
    t5, t2 = Fraction(356482, power(3, 13)), Fraction(257, 729)
    require(20 * t5 * t5 < Fraction(19999, 20000) ** 2, "Delta_5 > 1/20000")
    require(8 * t2 * t2 < Fraction(349, 350) ** 2, "Delta_2 > 1/350")
    require(20 * t5 * t5 > Fraction(19998, 20000) ** 2 and 8 * t2 * t2 > Fraction(348, 350) ** 2,
            "radii are not far below the printed bounds")
    forced = 0
    # (radicand of D^2, tail constant, [(a, b, c), window length]) for the two members of each pair.
    cases = ((20, t5, (((1, 0, 1), 6), ((1, 0, 2), 13), ((1, 1, 2), 13))),
             (8, t2, (((1, 0, 1), 6), ((2, 0, 1), 3))))
    for radicand, tail, maps in cases:
        lo_root, hi_root = sqrt_bracket(radicand, 15)
        for j in range(1, isqrt(radicand) + 1):
            left = tail + Fraction(j - 1) * Fraction(hi_root.denominator, hi_root.numerator)
            right = (j + Fraction(1, power(3, 12))) * Fraction(lo_root.denominator, lo_root.numerator)
            for (a, b, c), length in maps:
                low, high = a * left + b, a * right + b
                piece = low.numerator // low.denominator
                require(high.numerator // high.denominator == piece, "no wrap inside the branch")
                v_low, v_high = (low - piece) * Fraction(1, c), (high - piece) * Fraction(1, c)
                first = (power(3, length) * v_low.numerator) // v_low.denominator
                last = (power(3, length) * v_high.numerator) // v_high.denominator
                for n in range(first, last + 1):
                    require(set(ternary_digits_of(n, length)) == {"0", "1", "2"}, "full alphabet in window")
                    forced += 1
    require(ternary_digits_of(178240, 13) == "0100001111111" and "2" not in "0100001111111",
            "13-trit counterexample word lacks 2")
    require(ternary_digits_of(256, 6) == "100111" and "2" not in "100111",
            "six-trit counterexample word lacks 2")
    # Nonvanishing raw residues and the reflected residue.
    scales = [1]
    for _ in range(3002):
        scales.append(scales[-1] * 3)
    zero_raw, zero_reflected = [], []
    for m in range(1, 2001):
        h = scales[m]
        floor_m = isqrt(5 * h * h)
        if floor_m * floor_m % h == 0:
            zero_raw.append(m)
        reflected = 3 * h - floor_m - 1
        if reflected * reflected % h == 0:
            zero_reflected.append(m)
    require(zero_raw == [1] and zero_reflected == [2], "residue zeros: raw only m = 1, reflected only m = 2")
    # The raw band (1) and its Lean ancestor [4/81, 1/2] on genuine cuts.
    band_hits = 0
    for m in range(4, 400):
        h = scales[m]
        floor_m = isqrt(5 * h * h)
        residue = floor_m * floor_m % h
        if 81 * residue >= 4 * h and 2 * residue <= h:
            digit = isqrt(5 * scales[m + 2] * scales[m + 2]) - 9 * floor_m
            require(digit in range(9) and (digit // 3 == 1 or digit % 3 == 1), "next two trits contain 1")
            band_hits += 1
    # First hit of [0, 1/20000] among cuts 12..3000 is not found; the cut 32415 is a hit.
    for m in range(12, 3001):
        h = scales[m]
        floor_m = isqrt(5 * h * h)
        require(20000 * (floor_m * floor_m % h) > h, "no narrow hit before cut 3000")
    m = 32415
    h = power(3, m)
    floor_m = isqrt(5 * h * h)
    require(20000 * (floor_m * floor_m % h) <= h and floor_m * floor_m % h > 0, "narrow hit at 32415")
    word = isqrt(5 * power(3, 2 * (m + 6))) - 729 * floor_m
    require(ternary_digits_of(word, 6) == "110002", "word after cut 32415")
    return forced, band_hits, len(zero_raw) + len(zero_reflected)


def pell_valuations():
    checked = 0
    for radicand, a in ((5, 2), (2, 1)):
        p, q = a, 1
        for n in range(1, 257):
            require(p * p - radicand * q * q == (1 if n % 2 == 0 else -1), "Pell norm")
            expected = 0
            if n % 4 == 0:
                multiple, e = n, 0
                while multiple % 3 == 0:
                    multiple, e = multiple // 3, e + 1
                expected = e + (2 if radicand == 5 else 1)
            actual, value = 0, q
            while value % 3 == 0:
                value, actual = value // 3, actual + 1
            require(actual == expected, "valuation of 3 in the Pell denominator")
            p, q = a * p + radicand * q, p + a * q
            checked += 1
    return checked


def omission_coefficients():
    def least_positive(g, modulus):
        r = g % modulus
        return modulus if r == 0 else r

    def kappa(g, w):
        return Fraction(least_positive(g, 2 * w) + least_positive(3 * g, 2 * w), w)

    require([kappa(g, 4) for g in range(8)] == [4, 1, 2, 1, 2, 3, 2, 3], "omission of 1 coefficients")
    require(min(kappa(g, 4) for g in (0, 2, 4, 6)) == 2, "even norm class: coefficient 2")
    require(min(kappa(g, 4) for g in (1, 3, 5, 7)) == 1, "odd norm class: coefficient 1")
    require([kappa(g, 1) for g in range(2)] == [4, 2], "omission of 2 coefficients")
    require(min(kappa(g, 1) for g in range(2)) == 2, "omission of 2: uniform coefficient 2")
    low, high, w = 1, 3, 4
    require((3 * low - high) % w == 0 and (3 * high - low) % w == 0, "low cycle is legal")
    require((3 * low - high) // w == 0 and (3 * high - low) // w == 2, "ordered column counts 0, 2")
    require(least_positive(3 * 1, 8) == 3 and least_positive(3 * 3, 8) == 1, "low trajectory 1, 3, 1, 3")
    return 8


def integer_weight(base, value):
    weight = 0
    while value:
        value, digit = divmod(value, base)
        weight += digit != 0
    return weight


def multiplication_weight(base, multiplier):
    return max(integer_weight(base, multiplier * digit) for digit in range(1, base))


def nonmonic_prefixes():
    """Check the same-cut inequality and its carry term on signed rational inputs."""
    checks = 0
    for base in (2, 3, 4, 5, 8, 10):
        for multiplier in (1, 2, 3, 5, 7, 11, 13, 28, 33, 65):
            weight = multiplication_weight(base, multiplier)
            allowance = max(integer_weight(base, j) for j in range(multiplier))
            require(weight <= clog(base, multiplier) + 1, "weight vs. lookahead")
            require(multiplication_weight(base, base * multiplier) == weight, "radix shift")
            if multiplier == 1:
                require((weight, allowance) == (1, 0), "localized divisor")

            for cut in range(8):
                scale = power(base, cut)
                for denominator in (1, base, base * base + 1, 17):
                    for numerator in range(-9, 10):
                        floor, remainder = divmod(numerator * scale, denominator)
                        carry = (multiplier * remainder) // denominator
                        scaled = (multiplier * numerator * scale) // denominator
                        require(scaled == multiplier * floor + carry, "integer floor split")
                        before = integer_weight(base, floor % scale)
                        after = integer_weight(base, scaled % scale)
                        require(after <= weight * before + integer_weight(base, carry)
                                <= weight * before + allowance, "same-cut multiplier inequality")
                        checks += 1

            # For each possible carry, use theta = 1/2 and an empty input prefix.
            cut = clog(base, multiplier)
            scale = power(base, cut)
            for carry in range(multiplier):
                numerator = 2 * carry + 1
                denominator = 2 * multiplier * scale
                before = (scale * numerator // denominator) % scale
                after = (multiplier * scale * numerator // denominator) % scale
                require(before == 0 and after == carry, "carry allowance witness")
    return checks


def reflected_binary_zero_carries():
    """Replay exact quadratic floors and signed pair recurrences through cut 4096."""
    limit = 4096
    scale = 1 << limit
    zeros = []
    for linear, constant, expected in ((-4, 2, [1, 4, 6, 9, 10]),
                                        (-3, 1, [5, 12, 21])):
        prefix = root_floor(scale, linear, constant, -1)
        bits = [0] + [(prefix >> (limit - cut)) & 1 for cut in range(1, limit + 1)]
        carry = -constant
        found = []
        for cut in range(1, limit + 1):
            pairs = sum(bits[i] * bits[cut - i] for i in range(1, cut))
            carry = 2 * carry - pairs - linear * bits[cut]
            if carry == 0:
                found.append(cut)
        require(found == expected, "fixed reflected binary zero cuts")
        zeros.append(found)
    return zeros


def primary_source_comparisons():
    """Compare squared positive coefficients and check the source indexing."""
    pi_lower, pi_upper = pi_bracket()
    eventual = Fraction(23, 10)
    certified = Fraction(585561, 250000)
    binary_limsup_floor = Fraction(8) * Fraction(pi_upper.denominator, pi_upper.numerator)
    binary_limsup_ceiling = Fraction(8) * Fraction(pi_lower.denominator, pi_lower.numerator)

    table = ((3, 2, 3, 2), (5, 2, 5, 2), (7, 3, 7, 3), (9, 2, 9, 2),
             (11, 3, 33, 2), (13, 3, 65, 2), (15, 4, 15, 4), (17, 2, 17, 2),
             (19, 3, 513, 2), (37, 3, 262145, 2))
    winners = []
    for lead, r, multiplier, w in table:
        require(multiplier % lead == 0 and (lead.bit_count(), multiplier.bit_count()) == (r, w),
                "Rivoal comparison table weights")
        # After removing the lowest bit, every candidate starts with residue 1.
        # Distinct exponents can realize repeated residues by adding periods.
        residues = {1}
        residue = 2 % lead
        while residue != 1:
            residues.add(residue)
            residue = (2 * residue) % lead
        partial = {1}
        for weight in range(1, w):
            require(0 not in partial, "no lighter multiple")
            partial = {(value + step) % lead for value in partial for step in residues}
        require(0 in partial, "minimum reachable in the residue group")
        rivoal_squared = Fraction(1, r)
        if lead in (7, 15):
            require(rivoal_squared * w * w > binary_limsup_ceiling,
                    "Rivoal guaranteed liminf beats D1 guaranteed limsup")
            winners.append(lead)
        else:
            require(r >= 2 and eventual > Fraction(4, r), "D1 eventual beats class S")
        require(eventual < certified < binary_limsup_floor, "ordering of D1 coefficients")
    require((33).bit_count() == 2 < (11).bit_count(), "strict optimization at 11")
    require(Fraction(23, 40) > Fraction(1, 2) and eventual > 1, "two-bit and localized cases")
    # Any positive irrational with these same prefix bits gives the same violation.
    # The rational representative 55/64 has fractional prefix 110111.
    prefix, length = 55, 6
    multiplier, cut = 4, 4
    before = (prefix >> (length - cut)).bit_count()
    after = (multiplier * prefix >> (length - cut)).bit_count()
    weight = multiplier.bit_count()
    require(after == before + 2 > weight * before + weight,
            "binary shift can expose two bits with multiplier weight one")
    require(binary_limsup_floor * Fraction(1, 4) > Fraction("0.79788") ** 2,
            "two-bit transfer leading coefficient; the excess is K0/2")
    require(Fraction(1, 480) * Fraction(1, 2) == Fraction(1, 960),
            "two-bit transfer lower bound on the excess coefficient")

    bases = (2, 3, 4, 8, 10)
    ratio_squares = (8, 16, 60, 308, 504)
    for base, expected in zip(bases, ratio_squares):
        # d=2 and A_d=1 give C^2=(1-epsilon)/(4(b-1)^2).
        af_boundary_squared = Fraction(1, 4 * (base - 1) ** 2)
        require(expected * af_boundary_squared == radix_k_closed(base),
                "Adamczewski-Faverjon monic comparison")
    for squared, rounded in ((8, Fraction('2.83')), (504, Fraction('22.45'))):
        half_step = Fraction(1, 200)
        require((rounded - half_step) ** 2 < squared < (rounded + half_step) ** 2,
                "nearest hundredth, descriptive ratio")

    # Dubickas's eq. (4) has K(1)=4/pi. At sigma >= K_2^+=2
    # the squared lower guarantee is >= 8/pi. The eventual (5) term has
    # leading coefficient sqrt(2), below the eventual 23/20 threshold.
    require(4 * radix_k_closed(2) == 8, "Dubickas coefficient normalization")
    require(radix_k_closed(2) < eventual < certified < binary_limsup_floor,
            "Dubickas and manuscript threshold comparison")
    for radicand in (2, 3, 5, 6, 17, 31, 257):
        integer_part = isqrt(radicand)
        integer_width = integer_part.bit_length()
        for cut in range(33):
            prefix = isqrt(radicand << (2 * cut))
            require(prefix.bit_length() == cut + integer_width, "leading bit index d_0")
            fractional_count = (prefix % (1 << cut)).bit_count()
            require(prefix.bit_count() == integer_part.bit_count() + fractional_count,
                    "Dubickas integer-part count translation")
    return winners, ratio_squares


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
    nonmonic = nonmonic_prefixes()
    fixed_zeros = reflected_binary_zero_carries()
    comparisons = primary_source_comparisons()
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
    radix = all_radix_constants()
    replay = all_radix_replay()
    control = zero_carry_control()
    window = multiplier_window()
    margins = saturation_arithmetic()
    ternary58 = ternary_phase58()
    valuations = pell_valuations()
    omission = omission_coefficients()
    print("Phase 58 all-radix K_b^+ (explicit bases, bases checked):", radix)
    print("All-radix interval replays (7 bases x 9 roots), intervals checked:", replay)
    print("Opposite-orientation zero-carry controls:", control, "multiplier windows:", window)
    print("Saturation packing margins (36, 40):", margins)
    print("Ternary 58 (window words, band hits, residue zeros):", ternary58, "Pell valuations:", valuations)
    print("Omission coefficient tables:", omission)
    print("Phase 59 signed multiplier prefixes:", nonmonic)
    print("Fixed reflected binary zero carries through 4096:", fixed_zeros)
    print("Rivoal crossover leads and Adamczewski-Faverjon squared ratios:", comparisons)
    print("Dubickas ordered-pair coefficient and leading-bit indexing checked.")


if __name__ == "__main__":
    main()
