"""Exact replay of the Phase 58 ternary residue and control results."""

import ast
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


SMALL = (Fraction(0), Fraction(1, 20000))
LARGE = (Fraction(4, 81), Fraction(1, 2))
D_SCALE = 10**14
D_NUM = isqrt(20 * D_SCALE**2)
D_LOW = Fraction(D_NUM, D_SCALE)
D_HIGH = Fraction(D_NUM + 1, D_SCALE)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_exact_source(source):
    for node in ast.walk(ast.parse(source)):
        forbidden = (
            isinstance(node, (ast.Assert, ast.Div))
            or isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}
            or isinstance(node, ast.Name) and node.id in {"float", "complex"}
            or isinstance(node, ast.Attribute) and node.attr in {"float", "complex"}
        )
        if forbidden:
            raise ValueError("Inexact arithmetic or optimization-sensitive assertion")


def audit_source():
    check_exact_source(Path(__file__).read_bytes())
    for rejected in ("0.5", "2j", "1 / 2", "float(1)", "x.complex(1)", "assert True"):
        try:
            check_exact_source(rejected)
        except ValueError:
            continue
        raise RuntimeError("AST guard accepted a forbidden operation")


def fraction_part(value):
    return value % 1


def word_digits(value, length):
    return [value // 3**offset % 3 for offset in range(length - 1, -1, -1)]


def check_forcing_endpoints():
    cap = 3**12
    bridged_low = D_LOW - Fraction(2, 3**20)
    require(D_LOW**2 < 20 < D_HIGH**2, "Derivative bracket")
    for j in range(1, 5):
        left = Fraction(163 * j, 729)
        right = left + Fraction(1, 729)
        require(D_HIGH * left < j, "Left endpoint")
        require(bridged_low * right - right**2 * Fraction(1, cap) > j, "Right endpoint")
        require(1 in word_digits(163 * j, 6), "Middle digit in six-digit cylinder")
    require(1 - D_HIGH * Fraction(163, 729) > SMALL[1], "Improved small gap")
    require(4 - bridged_low * Fraction(8, 9) + Fraction(64, 81 * 81) < LARGE[0],
            "Improved large gap left endpoint")
    require(1 - D_HIGH * Fraction(1, 9) > LARGE[1], "Improved large gap right endpoint")
    require(4 - bridged_low * Fraction(8, 9) + Fraction(64, 81 * cap) < Fraction(25, 1000)
            and 1 - D_HIGH * Fraction(1, 9) > Fraction(503, 1000), "Phase 57 exchange band")
    require(Fraction(9, 2) - D_LOW + Fraction(1, cap) < Fraction(7, 250), "High-side cut bound")
    require(word_digits(162, 6) == [0, 2, 0, 0, 0, 0], "Small-gap sharp neighbor")
    print("Forcing endpoints: four six-digit cylinders and sharp two-digit margins")


def check_limit_cycle():
    grid = 1000
    cells = []
    for u, digit, lift in ((Fraction(1, 4), 0, 2), (Fraction(3, 4), 2, 4)):
        successor = 3*u - digit
        require(successor == 1-u, "Cyclic tail transition")
        require(3*(-D_LOW*u) + D_LOW*digit == -D_LOW*successor, "Cyclic phase transition")
        lo, hi = lift-D_HIGH*u, lift-D_LOW*u
        require(Fraction(503, 1000) < lo < hi < 1, "Raw bands at limiting cycle")
        normalized_lo = lo + 8-lift
        normalized_hi = hi + 8-lift
        cell = (grid*normalized_lo).__floor__()
        require(cell == (grid*normalized_hi).__floor__(), "Unambiguous lifted cell")
        phase_mod_two = (normalized_lo % 2, normalized_hi % 2)
        require(phase_mod_two[0] > Fraction(1, 2), "Lifted band")
        if digit == 0:
            require(phase_mod_two[0] > Fraction(509, 1000)
                    and phase_mod_two[1] < Fraction(1007, 1000), "Own zero-start bands")
        v = (u + 1) * Fraction(1, 2)
        next_v = (successor + 1) * Fraction(1, 2)
        require(3*v-next_v == (digit+2)*Fraction(1, 2), "Companion carry one")
        require(4*(-D_LOW*v*Fraction(1, 2)) + D_LOW == -D_LOW*u, "Companion norm at limit")
        cells.append(cell)
    print(f"Limit cycle: lifted cells {cells[0]} and {cells[1]} on the 1/{grid} grid")


def pell_grid(modulus, lower_bound):
    a, b = 1, 0
    while b < lower_bound:
        a, b = 9 * a + 20 * b, 4 * a + 9 * b
    q = modulus * b // 2
    require(a*a - 5*b*b == 1 and gcd(a, q) == 1, "Pell grid")
    return a, b, q


def trial_bridge(anchor, word, modulus):
    """An exact rational trial and a nearby level with the prescribed suffix."""
    span = 3**len(word)
    z = 0
    for digit in word:
        z = 3*z + digit
    tail = Fraction(4*z + 1, 4*span)
    a, b, q = pell_grid(modulus, 8 * modulus * span)
    inverse = pow(a, -1, q)
    anchor_prefix = isqrt(5 * 3**(2*anchor))
    h = 3**anchor
    depth = anchor
    while True:
        h *= 3
        depth += 1
        if h <= 16 * span * (q + 3)**2:
            continue
        root_prefix = isqrt(5*h*h)
        start = root_prefix - q - 2
        if start // 3**(depth - anchor) == anchor_prefix:
            break
    initial = Fraction(start + tail, h)
    phase = h * (initial**2 - 5)
    nearest_grid = round(-phase * Fraction(q, modulus))
    prefix = start + (inverse * nearest_grid % q)
    trial = Fraction(prefix + tail, h)
    phase = h * (trial**2 - 5)
    level = round(phase * Fraction(1, modulus)) * modulus

    require(abs(phase - level) < Fraction(1, 2*span), "Close lifted level")
    require(level < 0 and trial**2 < 5, "Separate the two roots")
    left = Fraction(prefix*span + z, h*span)
    right = left + Fraction(1, h*span)
    require(left**2 < 5 + Fraction(level, h) < right**2, "Exact endpoint witness")
    return depth, h, prefix, trial, level


def ordered_mass(digits, cut):
    support = [(i, a) for i, a in enumerate(digits[:cut], 1) if a]
    columns = Counter()
    for i, a in support:
        for j, b in support:
            if i + j > cut:
                columns[i + j] += a*b
    mass = sum(Fraction(c, 3**(k-cut)) for k, c in columns.items())
    return columns, mass


def check_bridge(anchor, word, modulus):
    a, h0, p0, trial, level = trial_bridge(anchor, word, modulus)
    target_square = 5 + Fraction(level, h0)
    previous = None
    p = p0
    h = h0
    companion = (trial - 1) * Fraction(1, 2)
    digit_history = word_digits(p0 % h0, a)
    for offset in range(len(word) + 1):
        cut = a + offset
        tail = h*trial - p
        norm = 5*h*h - p*p
        residue = Fraction(p*p % h, h)
        columns, mass = ordered_mass(digit_history, cut)
        require(all(k > cut for k in columns), "Truncated columns")
        require(fraction_part(mass) == residue, "All exact square columns")
        head = mass + Fraction(norm, h)
        require(head.denominator == 1, "Integral carry")
        q = (h*companion).__floor__()
        c = p - 2*q - h
        small_norm = q*q + h*q - h*h
        require(0 <= tail < 1 and c in (0, 1), "Tail and companion carry")
        require(-norm == 4*small_norm + c*(4*q + 2*h + 1), "Same-cut norm transport")
        require(p*p < h*h*target_square < (p+1)**2, "Common branch cylinder")
        require((2*q+h)**2 < h*h*target_square < (2*q+h+2)**2, "Common companion branch")
        require(h * (target_square - 5) == level * 3**offset, "Exact period lift")
        require(level * 3**offset % modulus == 0, "Common lifted phase")
        if offset:
            old_h, old_p, old_norm, old_head = previous
            digit = word[offset - 1]
            require((h, p) == (3*old_h, 3*old_p + digit), "Prefix recurrence")
            require(norm == 9*old_norm - 6*old_p*digit - digit*digit, "Exact norm recurrence")
            coefficient = 4*digit + sum(digit_history[i-1] * digit_history[cut-i-1]
                                         for i in range(1, cut))
            require(head == 3*old_head - coefficient, "Polynomial-head carry recurrence")
        if offset + 6 <= len(word):
            require(residue > SMALL[1], "Small raw band avoidance")
        if offset + 2 <= len(word):
            require(not LARGE[0] <= residue <= LARGE[1], "Large raw band avoidance")
            require(not Fraction(25, 1000) <= residue <= Fraction(503, 1000), "Stronger raw band")
            lift = Fraction((-norm) % (2*h), h)
            require(not Fraction(52, 1000) <= lift <= Fraction(1, 2), "Two-trit lifted band")
        require(norm > 2*p+1, "The omitted Archimedean hypothesis separates the control")
        if offset < len(word):
            previous = (h, p, norm, head)
            p = 3*p + word[offset]
            h *= 3
            digit_history.append(word[offset])
    require(tail == Fraction(1, 4), "Control suffix alternates indefinitely")
    return a


def sparse_support(n):
    even = n & sum(1 << k for k in range(0, n.bit_length(), 2))
    return even in (0, n)


def check_sparse_control():
    end = 512
    support = {i for i in range(4, end+1) if sparse_support(i-4)}
    for cut in range(7, end):
        n = cut - 7
        even_mask = sum(1 << k for k in range(0, n.bit_length(), 2))
        i, j = 4 + (n & even_mask), 4 + (n & ~even_mask)
        require(i in support and j in support and i + j == cut + 1, "Thin basis representation")
        require(max(i, j) <= cut and min(i, j) >= 4, "Both endpoints in prefix")
        require(Fraction(4, 3) > LARGE[1], "Uniform unreduced mass")
    require(all(i not in support for i in range(7, end+1, 4)), "Dense complement progression")
    print("Thin basis: 505 distinct cut representations, with a dense complementary progression")


def factor_integer(n):
    factors = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = 1
    return factors


def possible_denominators(period):
    divisors = [1]
    for p, exponent in factor_integer(2*(3**period - 1)).items():
        divisors = [d*p**k for d in divisors for k in range(exponent//2 + 1)]
    return divisors


def check_rational_periods():
    survivors = []
    scanned = 0
    for period in range(1, 25):
        for q in possible_denominators(period):
            if q == 1:
                continue
            if any(pow(3, t, q) == 1 for t in range(1, period)):
                continue
            for numerator in range(1, q):
                if gcd(numerator, q) != 1:
                    continue
                scanned += 1
                tail = numerator
                for _ in range(period):
                    digit, tail = divmod(3*tail, q)
                    if digit == 1:
                        break
                else:
                    require(tail == numerator, "Exact rational period")
                    survivors.append((period, q, numerator))
    require(sorted(survivors) == [(2, 4, 1), (2, 4, 3)], "Rational survivor list")
    require(Fraction(11, 5) - Fraction(17, 8) > LARGE[0]
            and Fraction(19, 8) - Fraction(9, 4) > LARGE[0], "Denominator four separation")
    print(f"Rational periods 1..24: {scanned} reduced fractions tested; only 1/4 and 3/4 before separation")


def check_genuine_cuts():
    end = 100000
    h, p, norm = 1, 2, 1
    states = []
    digits = []
    for m in range(end + 7):
        require(0 < norm < 2*p+1, "Genuine floor normalization")
        if m % 4096 == 0:
            require(p == isqrt(5*h*h) and norm == 5*h*h - p*p, "Independent floor audit")
        residue = p*p % h if m < 12 else (-norm) % h
        if m >= 2:
            require(residue > 0, "Genuine nonvanishing")
        if m >= 3:
            require((-norm + 2*p+1) % h != 0, "Reflected nonvanishing")
        if 12 <= m <= end:
            small = 20000*residue <= h
            large = 81*residue >= 4*h and 2*residue <= h
            states.append((small, large))
            if small:
                require(p == isqrt(5*h*h) and residue == p*p % h, "Independent small-hit audit")
        step_norm = 9*norm
        digit = 0
        if step_norm > 6*p + 1:
            digit = 1
        if step_norm > 12*p + 4:
            digit = 2
        digits.append(digit)
        norm = step_norm - 6*p*digit - digit*digit
        h, p = 3*h, 3*p + digit
    small_hits = []
    large_hits = 0
    for m, (small, large) in enumerate(states, 12):
        if small:
            require(1 in digits[m:m+6], "Small forcing replay")
            small_hits.append(m)
        if large:
            require(1 in digits[m:m+2], "Large forcing replay")
            large_hits += 1
    witnesses = ["".join(map(str, digits[m:m+6])) for m in small_hits]
    print(f"Genuine cuts 12..{end}: small {len(small_hits)}, large {large_hits}")
    print(f"Small hits and their six-trit words: {list(zip(small_hits, witnesses))}")


def main():
    audit_source()
    check_forcing_endpoints()
    check_limit_cycle()
    controls = (
        (20, [0, 2]*6, 8),
        (56, [2, 0]*10, 16),
        (90, [0]*8 + [2]*8 + [0, 2, 2, 0, 2, 0, 0, 2], 32),
    )
    for anchor, word, modulus in controls:
        depth = check_bridge(anchor, word, modulus)
        print(f"Exact bridge: anchor {anchor}, graft {depth}, outer horizon {len(word)}, modulus {modulus}")
    check_sparse_control()
    check_rational_periods()
    check_genuine_cuts()


if __name__ == "__main__":
    main()

