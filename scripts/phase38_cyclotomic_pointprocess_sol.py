#!/usr/bin/env python3
"""Exact finite certificates for the Phase 38 Track I note."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from math import factorial, isqrt, lcm


def valuation(n, prime):
    result = 0
    while n % prime == 0:
        result += 1
        n //= prime
    return result


def period_digits(base, order):
    """Return a de Bruijn cycle by traversing its directed overlap graph."""
    vertices = base ** (order - 1)
    next_digit = [0] * vertices
    stack = [(0, None)]
    word = []
    while stack:
        vertex, incoming = stack[-1]
        digit = next_digit[vertex]
        if digit < base:
            next_digit[vertex] += 1
            stack.append(((base * vertex + digit) % vertices, digit))
        else:
            stack.pop()
            if incoming is not None:
                word.append(incoming)
    return word[::-1]


def cyclic_block(word, start, length):
    return tuple(word[(start + i) % len(word)] for i in range(length))


def check_square_packets():
    for base in (2, 3):
        for order in range(1, 5):
            cycle = period_digits(base, order)
            assert len(cycle) == base**order
            assert len({cyclic_block(cycle, i, order) for i in range(len(cycle))}) == base**order
            packet = cycle * factorial(order) + [0]
            period = len(packet)
            for length in range(1, order + 1):
                ordinary = Counter(cyclic_block(packet, i, length) for i in range(period))
                aligned = Counter(cyclic_block(packet, length * i, length) for i in range(period))
                assert ordinary == aligned
                uniform = Fraction(period, base**length)
                assert sum(abs(count - uniform) for count in ordinary.values()) <= 2 * length

    end = 4000
    for target in ("rational", "square root"):
        active_total = 0
        for j in range(1, end + 1):
            length = 2 * j + 1
            if target == "rational":
                active = 2 * length // 5
                assert 0 <= 2 * length - 5 * active < 5
            else:
                active = isqrt(length**2 // 2)
                assert 2 * active**2 <= length**2 < 2 * (active + 1)**2
            active_total += active
        total = (end + 1) ** 2 - 1
        if target == "rational":
            assert 0 <= Fraction(2 * total, 5) - active_total < end
        else:
            assert 2 * active_total**2 <= total**2 < 2 * (active_total + end)**2

    orbit = [Fraction(i, 5) for i in (1, 2, 4, 3)]
    assert len({int(4 * point) for point in orbit}) == 4
    ordered = sorted(orbit)
    discrepancy = max(
        Fraction(j - i + 1, 4) - (ordered[j] - ordered[i])
        for i in range(4) for j in range(i, 4)
    )
    assert discrepancy == Fraction(2, 5)
    print("I1 square packets: rational and quadratic-irrational selectors, aligned cycles, D(1/5)=2/5")


def outward_grid(value, scale, period, prime, left):
    cells = value * scale / (period * prime)
    index = cells.numerator // cells.denominator
    if not left:
        index += 1
    elif cells == index:
        index -= 1
    while index % prime == 0:
        index += -1 if left else 1
    return index * period


def check_cyclotomic():
    prime, base = 3, 2
    # The right endpoint approximates sqrt(5) from outside.
    blocks = []
    for level in (5, 8, 11):
        scale = prime**level
        radix = scale**2
        root = Fraction(isqrt(5 * radix**2) + 1, radix)
        left = outward_grid(Fraction(4, 3), scale, 2, prime, True)
        right = outward_grid(root, scale, 2, prime, False)
        assert scale < prime * left < prime * right < prime * scale
        assert Fraction(prime * left, scale) < Fraction(4, 3)
        assert Fraction(prime * right, scale) ** 2 > 5
        blocks.append((level, left, right))
    for (s, u, v), (s_next, u_next, v_next) in zip(blocks, blocks[1:]):
        assert Fraction(u, prime**s) < Fraction(u_next, prime**s_next)
        assert Fraction(v_next, prime**s_next) < Fraction(v, prime**s)
    for level, left, right in blocks:
        start = Fraction(prime * left, prime**level)
        end = Fraction(prime * right, prime**level)
        least = (end - start) / ((prime - 1) * start)
        most = prime * (end - start) / ((prime - 1) * end)
        assert 0 < least < most < 1
        assert most * (1 - least) == prime * least * (1 - most)

    exponents = [m for _, left, right in blocks for m in (left, right)]
    assert len(set(exponents)) == len(exponents)
    assert all(m % prime and m % 2 == 0 for m in exponents)
    # Include every activation and every cell edge on the sampled scales.
    cuts = {1}
    horizon = prime**13
    for m in exponents + [1]:
        event = m
        while event < horizon:
            cuts.update(n for n in (event - 1, event, event + 1) if n > 0)
            event *= prime
    for n in sorted(cuts):
        scale = 1
        level = 0
        while scale * prime <= n:
            scale *= prime
            level += 1
        actual = Fraction()
        model = Fraction()
        for start, left, right in blocks:
            for m, coefficient in ((left, 3), (right, -1)):
                event, denominator = m, 1
                while event <= n:
                    actual += Fraction((prime - 1) * coefficient * pow(base, n - event, denominator),
                                       denominator)
                    last_denominator = denominator
                    event *= prime
                    denominator *= prime
                if m <= n:
                    model -= Fraction(coefficient * pow(base, n, last_denominator), last_denominator)
        assert (actual - model).denominator == 1
        # A nonresonant first stage at depth zero is p-integral.
        predicted_depth = 0
        for start, left, right in blocks:
            if start > level:
                continue
            depth = level - start
            if n < left * prime ** (depth + 1):
                predicted_depth = depth
                break
            if n >= right * prime ** (depth + 1):
                predicted_depth = depth + 1
                break
        assert actual.denominator == prime**predicted_depth
    print(f"I1 cyclotomic: {len(cuts)} exact prefix cuts across three persistent blocks")


def check_mixed_orbit():
    # Complete period for base 2 at the mixed modulus 3^4 * 7^3.
    p, q = 3**4, 7**3

    def residues(modulus):
        value = 2 % modulus
        orbit = [1]
        while value != 1:
            orbit.append(value)
            value = 2 * value % modulus
        return orbit

    left, right, joint = residues(p), residues(q), residues(p * q)
    assert len(joint) == lcm(len(left), len(right))
    assert all(a % p == left[i % len(left)] and a % q == right[i % len(right)]
               for i, a in enumerate(joint))
    # Fibres over the missing top prime-place digit are full.
    fibres = Counter(a % (p * q // 3) for a in joint)
    assert all(count == 3 for count in fibres.values())
    print(f"I1 mixed primes: synchronized orbit of period {len(joint)} with full top-digit fibres")


def shell_digit(n):
    index = isqrt(n)
    j, k = valuation(index, 2), valuation(index, 3)
    return 1 + (n % (2 * j + 3) == 0) + (n % (k + 2) == 0)


def check_weighted_remainder():
    width, end = 30, 30000
    types = Counter()
    blocks = Counter()
    discarded = 0
    for n in range(1, end + 1):
        index = isqrt(n)
        j, k = valuation(index, 2), valuation(index, 3)
        if isqrt(n + width - 1) != index:
            discarded += 1
            continue
        types[j, k] += 1
        block = tuple(shell_digit(n + offset) for offset in range(width))
        expected = tuple(1 + (i % (2 * j + 3) == 0) + (i % (k + 2) == 0)
                         for i in range(n, n + width))
        assert block == expected and min(block) >= 1 and max(block) <= 3
        blocks[j, k, block] += 1
    assert discarded <= width * (isqrt(end) + 1)
    for (j, k), count in types.items():
        assert count * 2**j * 3**k <= 3 * end
        assert sum((a, b) == (j, k) for a, b, _ in blocks) <= lcm(2 * j + 3, k + 2)

    for j in range(9):
        period = 2 * (2 * j + 3)
        digits = [1 + (n % (2 * j + 3) == 0) + (n % 2 == 0)
                  for n in range(period)]
        assert [n for n, digit in enumerate(digits) if digit == 3] == [0]

    base = 4
    principal = sum(Fraction(2, 3**j * base ** (3**j)) for j in range(7))
    for start in (100, 225, 400, 625):
        index = isqrt(start)
        j, k = valuation(index, 2), valuation(index, 3)
        period = lcm(2 * j + 3, k + 2)
        value = 0
        for n in range(start, start + period):
            value = base * value + 1 + (n % (2 * j + 3) == 0) + (n % (k + 2) == 0)
        representative = Fraction(value, base**period - 1)
        assert isqrt(start + 11) == index
        remainder = sum(Fraction(shell_digit(n), base**n) for n in range(1, start + 24))
        for offset in range(6):
            n = start + offset - 1
            actual = base**n * (principal + remainder) % 1
            modeled = (base**n * principal + base**offset * representative) % 1
            gap = abs(actual - modeled)
            assert min(gap, 1 - gap) <= Fraction(1, base**6)
    print(f"I2 dense remainder: {len(types)} valuation types and {len(blocks)} typed words")


def eisenstein_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def eisenstein_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0] - a[1] * b[1])


def check_cubic_shells():
    roots = [(1, 0), (0, 1), (-1, -1)]
    size = 1800
    for modulus, generator in ((7, 3), (9, 2)):
        chi = {pow(generator, i, modulus): roots[i % 3] for i in range(6)}
        coefficient = [(0, 0)] * (size + 1)
        cubefree = [(1, 0)] * (size + 1)
        squarefree_cubes = [(1, 0)] * (size + 1)
        shell_mobius = [0] * size
        shell_mobius[1] = 1
        for divisor in range(1, size + 1):
            value = chi.get(divisor % modulus, (0, 0))
            for n in range(divisor, size + 1, divisor):
                coefficient[n] = eisenstein_add(coefficient[n], value)
        for prime in range(2, size + 1):
            if any(prime % d == 0 for d in range(2, isqrt(prime) + 1)):
                continue
            value = chi.get(prime % modulus, (0, 0))
            for n in range(prime, size + 1, prime):
                power = valuation(n, prime)
                if value == (1, 0):
                    local = power + 1, 0
                elif value == (0, 0) or power % 3 == 0:
                    local = 1, 0
                elif power % 3 == 2:
                    local = 0, 0
                else:
                    conjugate = eisenstein_mul(value, value)
                    local = -conjugate[0], -conjugate[1]
                cubefree[n] = eisenstein_mul(cubefree[n], local)
                if value in roots[1:] and power >= 3:
                    squarefree_cubes[n] = (0, 0)
        for n in range(2, len(shell_mobius)):
            for p in range(2, isqrt(n) + 1):
                if n % p == 0:
                    exponent = valuation(n, p)
                    if exponent == 1 and chi.get(p % modulus) in roots[1:]:
                        shell_mobius[n] = -shell_mobius[n // p]
                    break
            else:
                shell_mobius[n] = -int(chi.get(n % modulus) in roots[1:])
        for n in range(1, size + 1):
            assert coefficient[n] == cubefree[n]
            recovered = (0, 0)
            d = 1
            while d**3 <= n:
                if n % d**3 == 0:
                    x, y = coefficient[n // d**3]
                    recovered = eisenstein_add(recovered, (shell_mobius[d] * x, shell_mobius[d] * y))
                d += 1
            assert recovered == eisenstein_mul(coefficient[n], squarefree_cubes[n])
        pair, single = (3 * 17, 23) if modulus == 7 else (2 * 11, 13)
        assert pair % modulus == single % modulus
        assert coefficient[pair] == (0, 1) and coefficient[single] == (0, -1)
    print(f"I3 cubic shells: {2 * size} divisor coefficients and Mobius inversions")


def check_cap_and_euler():
    # For every start and extension, the two longer signed counts differ by the seed count.
    word = period_digits(2, 5) * 4
    cut = next(i for i in range(32) if cyclic_block(word, i, 5) == (0,) * 5)
    prefix = [0]
    for digit in word:
        prefix.append(prefix[-1] + (1 if digit == 0 else -1))
    for size in range(1, len(word) - cut - 5):
        long_count = prefix[cut + 5 + size] - prefix[cut]
        short_count = prefix[cut + 5 + size] - prefix[cut + 5]
        assert long_count - short_count == 5
        assert max(abs(long_count), abs(short_count)) * 2 >= 5

    end = 16000
    terms = [(0, 1)]
    j = 1
    while j * (3 * j - 1) // 2 <= end:
        terms.extend((j * (3 * j + s) // 2, (-1)**j) for s in (-1, 1))
        j += 1
    coefficients = [0] * (end + 1)
    for a, x in terms:
        for b, y in terms:
            if a + b <= end:
                coefficients[a + b] += x * y
    gaps = {}
    last = 0
    for m in range(1, end + 1):
        if coefficients[m]:
            gaps[m] = m - last
            last = m
    for m, gap in gaps.items():
        child = 13 * m + 1
        if child <= end:
            assert coefficients[m] * coefficients[child] < 0
            assert gaps[child] <= 13 * gap
    support = [0, *gaps]
    density = Fraction(len(gaps), end)
    for u in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2)):
        counts = Counter()
        window = u / density
        for i, (m, gap) in enumerate(gaps.items(), 1):
            sign = 1 if coefficients[m] > 0 else -1
            predecessors = i - bisect_left(support, m - int(window), 0, i)
            counts[sign, "void"] += int(gap > window)
            counts[sign, "identity"] += 1 - predecessors + max(predecessors - 1, 0)
        assert all(counts[s, "void"] == counts[s, "identity"] for s in (-1, 1))
    print("I4 cap-two extension and Euler signed gap identities")


def check_stoneham():
    t, numerator = 3, 1
    for _ in range(1, 6):
        t, numerator = 3 * t, 3 * (1 << (2 * t)) * numerator + 1
        base = 1 << t
        q = 3 * base**2 * numerator + 1
        modulus = numerator**3
        a = (t // 9) * ((q - 1)**2 - (q - 1) + 1)
        assert q * a == 3 * t * base**6 * modulus + t // 9
        quadratic = Fraction(t * base**4, numerator) - Fraction(t * base**2, 3 * numerator**2)
        correction = Fraction(t, 9 * modulus)
        assert Fraction(a, modulus) == quadratic + correction
        assert ((1 << (3 * t)) - 1) * correction < Fraction(1536, t * t)
        # Certify the full real-lift estimate at the next Stoneham truncation.
        following = Fraction(q, 3 * t * base**3) + Fraction(1, 9 * t * base**9)
        assert 0 < Fraction(a, modulus) - base**3 / following < Fraction(1024, t * base**6)
    print("I4 Stoneham: exact full inverse and early-half real error at five levels")


def check_lag_resolvent():
    length = 59
    lags = []
    current = 1
    for j in range(1, 5):
        lags.append((current, 3 ** (current - j)))
        current = 3 * current + 1

    def inverse(lag_list):
        coefficients = [1]
        for r in range(1, length + 1):
            coefficients.append(-sum(weight * coefficients[r - lag]
                                     for lag, weight in lag_list if lag <= r))
        return coefficients

    def poly_product(a, b, degree):
        return sum(a[i] * b[degree - i] for i in range(degree + 1))

    for j, (lag, weight) in enumerate(lags):
        old, new = inverse(lags[:j]), inverse(lags[:j + 1])
        for index in range(length + 1):
            expected = weight * poly_product(old, new, index - lag) if index >= lag else 0
            assert old[index] - new[index] == expected
        if j == 0:
            continue
        z = Fraction(1, 4)
        A = 1 + sum(Fraction(coefficient) * (z / 3) ** d for d, coefficient in lags[:j])
        first = Fraction(weight) * (z / 3)**lag
        total = A + sum(Fraction(coefficient) * (z / 3) ** d for d, coefficient in lags[j:])
        leading = first / A**2
        difference = 1 / A - 1 / total
        assert leading - Fraction(9, 4) * first**2 <= difference <= leading + first * z**(2 * lag + 1) / 2
    print("I4 Lambert: exact integer lag resolvent and one-site real bounds")


def check_weighted_cubes():
    cut, gap = 22_770_965, 150
    through = cut + gap + 38
    n = 1
    while n**3 + 2 <= through:
        n += 1
    cubes = [i**3 for i in range(1, n)]
    vals = [valuation(i, 3) for i in range(1, n)]
    power = 3 * max(vals)
    modulus = 3**power
    weight = [3**(power - v) for v in range(power + 1)]
    powers = [pow(4, -cube, modulus) for cube in cubes]
    residue = 0
    tail = Counter()
    has_cut = False
    for i, x in enumerate(cubes):
        for j in range(i, len(cubes)):
            y = cubes[j]
            end = bisect_right(cubes, through - x - y)
            if end <= j:
                break
            pair = powers[i] * powers[j] % modulus
            depth = vals[i] + vals[j]
            for k in range(j, end):
                total = x + y + cubes[k]
                mult = 1 if i == k else (3 if i == j or j == k else 6)
                v = depth + vals[k]
                if total <= cut:
                    has_cut |= total == cut
                    if v:
                        residue += mult * weight[v] * pair * powers[k]
                else:
                    tail[total] += mult * weight[v]
    assert has_cut and min(tail) == cut + gap
    # Independent ordered-pair sweep over the short gap.
    cube_set = set(cubes)
    for target in range(cut + 1, cut + gap + 1):
        found = any(target - x - y in cube_set for x in cubes for y in cubes
                    if x <= y and x + y + y <= target and target - x - y >= y)
        assert found == (target == cut + gap)
    residue = residue * pow(4, cut, modulus) % modulus
    denominator = Fraction(residue, modulus).denominator
    assert denominator == 3**12
    start = through + 1
    upper = sum(Fraction(coefficient, modulus * 4**(m - cut)) for m, coefficient in tail.items())
    upper += Fraction(12 * start + 4, 9 * 4**(start - cut))
    bound = 1 // (denominator * upper)
    assert bound == 638840428299185940415582106972432955424631737702190169290807771013145605191328753969
    print(f"I4 weighted cube: gap {gap} at {cut}, depth denominator {denominator}, exclusion through {bound}")


def main():
    check_square_packets()
    check_cyclotomic()
    check_mixed_orbit()
    check_weighted_remainder()
    check_cubic_shells()
    check_cap_and_euler()
    check_stoneham()
    check_lag_resolvent()
    check_weighted_cubes()
    print("All Phase 38 Track I exact checks passed (zero floats).")


if __name__ == "__main__":
    main()
