#!/usr/bin/env python3
"""Replay finite Phase 46 transfer checks using exact arithmetic."""

from collections import Counter
from fractions import Fraction
from math import gcd


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def ceil_log(base, target):
    exponent, power = 0, 1
    while power < target:
        exponent += 1
        power *= base
    return exponent


def stoneham_prefix(b, c, k):
    numerator, denominator = 0, 1
    for j in range(1, k + 1):
        next_denominator = c**j * b ** (c**j)
        numerator = (next_denominator // denominator) * numerator + 1
        denominator = next_denominator
    return numerator, denominator


def word_at(num, den, base, shift, length):
    modulus = base**length
    residue = num * pow(base, shift, den) % den
    return modulus * residue // den


def check_gap(b, c, p, r, k):
    base, m, q = b**p * r, c**k, c**k
    a = (m + p - 1) // p
    num, den = stoneham_prefix(b, c, k)
    next_num, next_den = stoneham_prefix(b, c, k + 1)
    future_den = c ** (k + 2) * b ** (c ** (k + 2))
    prev_num, prev_den = stoneham_prefix(b, c, k - 1)
    require(Fraction(num, den) == sum((Fraction(1, c**j * b ** (c**j))
                                       for j in range(1, k + 1)), Fraction(0)), "prefix")
    start = ceil_log(base, den)
    length = 2
    # The discarded tail is below every scaled grid step used here.
    require(2 * base ** (a + length) * q < next_den, "gap tail guard")
    count = Counter()
    phase_sum = Fraction(0)
    first, last = None, None
    for shift in range(start, a + 1):
        clearing = b ** min(m, p * shift)
        supported = b ** max(m - p * shift, 0)
        reduced_num = num * r**shift * (b ** max(p * shift - m, 0))
        composite = supported * q
        residue = reduced_num % composite
        require(den // gcd(den, base**shift) == composite, "denominator")
        require(gcd(reduced_num, composite) == 1, "unit numerator")
        require(den == clearing * composite, "clearance factor")
        z = reduced_num * pow(supported, -1, q) % q
        t = reduced_num * pow(q, -1, supported) % supported
        phase = Fraction(residue, composite)
        require((Fraction(z, q) + Fraction(t, supported)) % 1 == phase, "CRT")
        previous = Fraction(prev_num * pow(base, shift, prev_den) % prev_den, prev_den)
        require((previous + Fraction(base**shift, den)) % 1 == phase, "one-layer phase")
        if shift == start:
            first = phase
        if shift == a:
            last = phase
            break
        next_grid = next_den // gcd(next_den, base ** (shift + length))
        require(2 * base ** (shift + length) * next_grid < future_den, "lookahead guard")
        pair = word_at(num, den, base, shift, length)
        require(pair == word_at(next_num, next_den, base, shift, length), "gap word")
        digit = pair // base
        require(word_at(-num, den, base, shift, 1) == base - 1 - digit, "reflection")
        count[digit] += 1
        phase_sum += phase
    weighted = sum(digit * hits for digit, hits in count.items())
    require(sum(count.values()) == a - start, "gap accounting")
    require(weighted == (base - 1) * phase_sum + first - last, "digit mass")
    return start, a, tuple(count[d] for d in range(base))


def orbit(base, modulus):
    residues = [1]
    current = base % modulus
    while current != 1:
        residues.append(current)
        current = current * base % modulus
    return residues


def check_orbits():
    for base, prime, depth, period_factor, classes in (
        (20, 3, 7, 2, (1, 2)),
        (40, 3, 7, 1, (1,)),
        (6, 5, 5, 1, (1,)),
    ):
        for k in range(1, depth + 1):
            q = prime**k
            residues = orbit(base, q)
            require(len(residues) == period_factor * prime ** (k - 1), "period")
            require(set(residues) == {j for j in range(q) if j % prime in classes}, "grid")
    # A fixed nontrivial stride and an exceptional CRT factor.
    q, stride = 3**5, 6
    residues = orbit(pow(20, stride, q), q)
    require(set(residues) == set(range(1, q, 9)), "stride kernel")
    exceptional, structured = 7, 3**4
    modulus = exceptional * structured
    period = len(orbit(20, exceptional))
    for start in range(period):
        for step in range(20):
            residue = pow(20, start + period * step, modulus)
            shift = Fraction(pow(20, start, exceptional) * pow(structured, -1, exceptional), exceptional)
            grid = Fraction(pow(20, start + period * step, structured) * pow(exceptional, -1, structured), structured)
            require((shift + grid) % 1 == Fraction(residue, modulus), "exceptional CRT")


def check_joint_completion():
    for k in range(4, 10):
        q = 3**k
        j = (k + 1) // 2
        h = 2 * 3**j
        t = 3 ** (k - j - 1)
        u, v = ((pow(base, h, q) - 1) // (3 ** (j + 1)) for base in (20, 40))
        require(u % 3 and v % 3, "joint derivative units")
        for i in range(h):
            a, b = pow(20, i, q), pow(40, i, q)
            linear = a * u + b * v
            for ell in (0, 1, t - 1):
                actual = (pow(20, i + h * ell, q) + pow(40, i + h * ell, q)) % q
                expected = (a + b + ell * 3 ** (j + 1) * linear) % q
                require(actual == expected, "joint linearization")
        if t > 1:
            zero = [i for i in range(h) if (u + v * pow(2, i, t)) % t == 0]
            require(len(zero) == h // len(orbit(2, t)), "joint critical proportion")


def check_joint_window():
    level = 8
    q = 3**level
    start = (q + 1) // 2
    stop = start + 256
    num, _ = stoneham_prefix(2, 3, level)
    next_num, next_den = stoneham_prefix(2, 3, level + 1)
    bases = (20, 40)
    require(all(2 * q * base**stop < next_den for base in bases), "joint window tail guard")

    model = Counter()
    # Once the dyadic factor clears, the only remaining denominator is q.
    cleared_num = num * pow(2, -q, q) % q
    residues = [cleared_num * pow(base, start, q) % q for base in bases]
    for _ in range(start, stop):
        model[tuple(base * residue // q for base, residue in zip(bases, residues))] += 1
        residues = [base * residue % q for base, residue in zip(bases, residues)]
    direct = Counter(tuple(word_at(next_num, next_den, base, shift, 1) for base in bases)
                     for shift in range(start, stop))
    require(model == direct, "joint window histogram from two exact digit extractions")
    require(Counter(model.values()) == {1: 194, 2: 28, 3: 2}, "joint window occupancies")
    print(f"Bases 20 and 40, k={level}, joint shifts [{start}, {stop}): "
          "194 cells hit once, 28 twice, 2 three times")


def check_ternary():
    peak = 0
    for k in range(2, 8):
        num, den = stoneham_prefix(2, 3, k)
        next_num, next_den = stoneham_prefix(2, 3, k + 1)
        _, future_den = stoneham_prefix(2, 3, k + 2)
        start, stop = ceil_log(3, den) - 1, ceil_log(3, next_den) - 1
        q = 2 ** (3**k)
        require(num % 8 == 1, "ternary numerator class")
        actual_floor = next_num * 3**stop // next_den
        old_floor = num * 3**stop // den
        require(2 * 3**stop * 2 ** (3 ** (k + 1)) < future_den, "ternary floor guard")
        carry = actual_floor - old_floor
        require(carry in (0, 1), "one terminal carry")
        require(carry == (Fraction(pow(3, stop - k, q) * num % q, q) + Fraction(3**stop, next_den) >= 1),
                "ternary carry formula")
        changed = sum((old_floor // 3**s - actual_floor // 3**s) % 3 != 0
                      for s in range(stop - start))
        trailing = 0
        value = old_floor + 1
        while value % 3 == 0:
            trailing += 1
            value //= 3
        require(changed == min(stop - start, carry * (trailing + 1)), "carry length")
        peak = max(peak, changed)
    return peak


def check_classical_sections():
    denominators, numerators = [1, 1], [1, 3]
    for n in range(2, 32):
        denominators.append((4 * n - 2) * denominators[-1] + denominators[-2])
        numerators.append((4 * n - 2) * numerators[-1] + numerators[-2])
        d, a = denominators[-1], numerators[-1]
        require(d % 2 and a % 2 and gcd(d, a) == 1, "reduced Pade section")
        require(a * denominators[-2] - d * numerators[-2] == 2 * (-1) ** (n - 1),
                "Pade determinant")

    bbp = Fraction(0)
    for j in range(32):
        row = (Fraction(4, 8 * j + 1) - Fraction(2, 8 * j + 4)
               - Fraction(1, 8 * j + 5) - Fraction(1, 8 * j + 6))
        require(row > 0 and row.denominator % 2 and row.numerator % 2 == (j + 1) % 2,
                "BBP row parity and positivity")
        bbp += row / 16**j
        if j % 2 == 0:
            require(gcd(bbp.denominator, 2 ** (4 * j + 1)) == 16**j, "BBP clearance")

    def machin_at(n):
        return sum((Fraction((-1)**j, 2 * j + 1)
                    * (Fraction(16, 5 ** (2 * j + 1)) - Fraction(4, 239 ** (2 * j + 1)))
                    for j in range(n)), Fraction(0))

    for p, n in ((11, 8), (17, 10), (31, 20), (43, 25)):
        section = machin_at(n)
        scaled = p * section
        leading = (-1) ** ((p - 1) // 2) * (Fraction(16, 5) - Fraction(4, 239))
        require(section.denominator % p == 0 and scaled.denominator % p != 0
                and (scaled - leading).numerator % p == 0, "Machin protected prime")


def check_transfer():
    actual, model = "01021102022", "01020102012"
    windows = ((0, 3), (3, 7), (9, 11))
    word = "02"
    for cutoff in range(len(actual) - 1):
        starts = set(range(cutoff))
        interior = {s for lo, hi in windows for s in range(lo, hi - len(word) + 1)} & starts
        exterior = starts - interior
        gain = sum(actual[s:s + 2] == word and model[s:s + 2] != word for s in interior)
        loss = sum(actual[s:s + 2] != word and model[s:s + 2] == word for s in interior)
        actual_count = sum(actual[s:s + 2] == word for s in starts)
        require(actual_count == sum(model[s:s + 2] == word for s in interior) + gain - loss
                + sum(actual[s:s + 2] == word for s in exterior), "seam identity")
        require(len(interior) == sum(max(0, min(cutoff, hi - len(word) + 1) - lo)
                                     for lo, hi in windows), "clipped interior count")
    # Literal hypotheses for the window and gap estimates in the paper.
    require(40 < 2**6 and 20 < 2**6 and 6 < 3**5, "positive window lengths")
    require(2**3 < 20 and 2**3 < 40 and 3 < 6, "positive gap lengths")
    require(5 < 2**4 and 5 < 2**6 and 2 < 3**4, "gap guard slopes")
    for base, b, c, p in ((20, 2, 3, 2), (40, 2, 3, 3), (6, 3, 5, 1)):
        require(base < b ** (c * p), "clearance before next onset")
    # Signed sparse addition with no recent support preserves a guarded word.
    head, radix, shift = Fraction(3, 7), 2, 9
    sparse = Fraction(1, 2**3) - Fraction(1, 2**16) + Fraction(1, 2**23)
    shifted_tail = (sparse - Fraction(1, 2**3)) * radix**shift
    require(abs(shifted_tail) < Fraction(1, 2**6), "signed sparse tail")
    full = head + sparse
    require(word_at(full.numerator, full.denominator, radix, shift, 2)
            == word_at(head.numerator, head.denominator, radix, shift, 2), "guarded sparse word")


def main():
    check_transfer()
    check_orbits()
    check_joint_completion()
    check_joint_window()
    check_classical_sections()
    peak = check_ternary()
    for b, c, p, r, last, expected_gap in (
        (2, 3, 2, 5, 8, (1522, 3281)),
        (2, 3, 3, 5, 8, (1236, 2187)),
        (3, 5, 1, 2, 5, (1921, 3125)),
    ):
        for k in range(3, last + 1):
            row = check_gap(b, c, p, r, k)
        require(row[:2] == expected_gap, "printed pre-clearing gap endpoints")
        print(f"B={b**p * r}, k={last}, gap [{row[0]}, {row[1]}), one-digit counts={row[2]}")
    print(f"GF-364 finite carry replay on levels 2..7, maximum changed digits={peak}")
    print("Phase 46 transfer finite certificates verified.")


if __name__ == "__main__":
    main()
