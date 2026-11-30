#!/usr/bin/env python3
"""Exact checks for the Phase 34 reciprocal, Lambert, and depth statements.

Integer and Fraction arithmetic only. Run from the repository root:
  python -B scripts/phase34_reciprocal_modular.py
"""

from fractions import Fraction


def v_p(n, p):
    n = abs(n)
    c = 0
    while n and n % p == 0:
        n //= p
        c += 1
    return c


def stoneham_numerators(k_max):
    nums = [1]
    for j in range(1, k_max):
        t = 3 ** j
        nums.append(3 * (1 << (2 * t)) * nums[-1] + 1)
    return nums


def partial_alpha(terms):
    total = Fraction(0)
    for i in range(1, terms + 1):
        total += Fraction(1, (3 ** i) * (1 << (3 ** i)))
    return total


def alpha_bounds(known_terms):
    """True alpha lies strictly between the partial sum and that sum plus twice the next term."""
    low = partial_alpha(known_terms)
    nxt = Fraction(1, (3 ** (known_terms + 1)) * (1 << (3 ** (known_terms + 1))))
    return low, low + 2 * nxt


def recip_coeff(limit):
    """Integer sequence h_n for c=3, through index limit, from the lag recurrence."""
    h = [0] * (limit + 1)
    h[0] = 1
    lags = []
    j = 1
    while True:
        d = (3 ** j - 1) // 2
        if d > limit:
            break
        lags.append((d, 3 ** (d - j)))
        j += 1
    for n in range(1, limit + 1):
        s = 0
        for d, weight in lags:
            if d > n:
                break
            s += weight * h[n - d]
        h[n] = -s
    return h


def cubic_coefficients(max_m):
    """Ordered-triple coefficients of C_1(3)^3 through degree max_m, times 3**12."""
    scale_pow = 12
    scale = 3 ** scale_pow
    coeff = {}
    # 30^3 = 27000 > 972*27, and every larger cube is past every degree used here.
    for x in range(1, 31):
        x3 = x * x * x
        if x3 > max_m:
            break
        vx = v_p(x, 3)
        for y in range(1, 31):
            y3 = y * y * y
            if x3 + y3 > max_m:
                break
            vy = v_p(y, 3)
            for z in range(1, 31):
                m = x3 + y3 + z * z * z
                if m > max_m:
                    break
                val = vx + vy + v_p(z, 3)
                if val > scale_pow:
                    raise SystemExit("3-adic scale too small")
                coeff[m] = coeff.get(m, 0) + scale // (3 ** val)
    return coeff, scale


def denominator_exponent(max_m):
    coeff, scale = cubic_coefficients(max_m)
    acc = Fraction(0)
    out = []
    for m in range(1, max_m + 1):
        acc = 4 * acc + Fraction(coeff.get(m, 0), scale)
        out.append(v_p(acc.denominator, 3))
    return out


def pentagonal_square(limit):
    coeff = [0] * (limit + 1)
    coeff[0] = 1
    terms = [(0, 1)]
    k = 1
    while True:
        w1 = k * (3 * k - 1) // 2
        if w1 > limit:
            break
        sign = -1 if k % 2 else 1
        terms.append((w1, sign))
        w2 = k * (3 * k + 1) // 2
        if w2 <= limit:
            terms.append((w2, sign))
        k += 1
    terms.sort()
    out = [0] * (limit + 1)
    for wi, si in terms:
        for wj, sj in terms:
            m = wi + wj
            if m > limit:
                break
            out[m] += si * sj
    return out


def signed_gap_masses(coeff):
    prev = 0
    positive = negative = 0
    for m, a in enumerate(coeff):
        if m == 0 or a == 0:
            continue
        gap = m - prev
        if a > 0:
            positive += gap
        else:
            negative += gap
        prev = m
    return positive, negative, prev


def main():
    nums = stoneham_numerators(6)
    for k, u in enumerate(nums, start=1):
        assert u % 6 == 1
        if k >= 2:
            assert v_p(u - 1, 2) == 2 * 3 ** (k - 1)

    # Fixed-frequency error against the moving numerator, for every packet k=1..4
    # and every tested shift. Bounds: 53 * 2^(n-9t) / t < delta < 2^(n+7-9t) / t.
    for k in range(1, 5):
        t = 3 ** k
        low, high = alpha_bounds(k + 4)
        prefix = partial_alpha(k + 1)
        assert low < high
        assert prefix < low
        for n in (0, t, 3 * t, 6 * t, 9 * t - 8 - t.bit_length()):
            if n < 0:
                continue
            # low < alpha < high, and prefix < low, so the true positive gap
            # 2^n/prefix - 2^n/alpha lies strictly between these two comparisons.
            smaller = (1 << n) * ((1 / prefix) - (1 / low))
            larger = (1 << n) * ((1 / prefix) - (1 / high))
            assert 0 < smaller < larger
            unit = Fraction(1 << n, (1 << (9 * t)) * t)
            assert larger < (1 << 7) * unit
            assert smaller > 53 * unit
        # Exact consecutive-prefix identity.
        nxt = partial_alpha(k + 2)
        identity = (1 / prefix) - (1 / nxt)
        assert identity == Fraction(1, (9 * t) * (1 << (9 * t)) * prefix * nxt)
        # Growing-harmonic residual 3t * 2^(3t+n) * R / alpha, with R the tail after alpha_{k+1}.
        tail = Fraction(1, (9 * t) * (1 << (9 * t)))
        for n in (0, t, 3 * t):
            scale = 3 * t * (1 << (3 * t + n))
            residual_low = scale * tail / high
            residual_high = scale * (2 * tail) / low
            assert residual_low > 7 * Fraction(1 << n, 1 << (6 * t))
            assert residual_high < Fraction(2) ** (n - 6 * t + 4)

    # Degree-two Taylor phase equals the next raw numerator orbit plus one explicit term.
    for k in range(2, 5):
        t = 3 ** k
        u = nums[k - 1]
        nxt = nums[k]
        v = 3 * (1 << (2 * t)) * u
        assert nxt == v + 1
        s2 = v * v - v + 1
        assert (v + 1) * s2 == v ** 3 + 1
        doubled = Fraction(3 ** (k - 2) * s2, u ** 3)
        raw = Fraction(3 ** (k + 1) * (1 << (6 * t)), nxt)
        extra = Fraction(3 ** (k - 2), nxt * (u ** 3))
        assert doubled == raw + extra
        assert extra < Fraction(1, 1 << (3 * t))
        assert extra / (1 << (3 * t)) < Fraction(1, 1 << (6 * t))

    # Orders at the first two odd numerators exceed the 9t digit window.
    assert multiplicative_order(2, nums[1]) == 96
    assert multiplicative_order(2, nums[2]) == 4193360
    assert 96 > 9 * 3 and 4193360 > 9 * 9

    h = recip_coeff(27)
    for n in range(28):
        assert h[n] % 3 == (-1) ** n % 3
    # At pure powers of three the Lambert coefficient equals -h_r.
    witnesses = {}
    for r, expected_value, expected_count in ((9, 190, 162), (27, 9019845586, 3188646)):
        modulus = 3 ** (1 + (r - 1) // 2)
        value = -h[r]
        assert value == expected_value
        assert abs(value) <= 3 ** r
        residue = value % modulus
        bound = 3 ** r
        first = -((bound + residue) // modulus)
        last = (bound - residue) // modulus
        companions = last - first + 1
        assert companions == expected_count == 2 * 3 ** (r // 2)
        witnesses[r] = (value, modulus, companions)

    # a=1 reproduces GF-109 and makes both "at most 3a-2" intervals exact.
    e1 = denominator_exponent(972)
    assert all(e1[m - 1] == 2 for m in range(783, 820))
    assert all(e1[m - 1] == 1 for m in range(820, 881))
    assert all(e1[m - 1] == 2 for m in range(881, 953))
    assert all(e1[m - 1] == 1 for m in range(953, 972))
    assert e1[971] == 3

    # a=2: inside [820D, 881D) depth one precedes the first tested depth zero.
    d2 = 27
    e2 = denominator_exponent(972 * d2)
    assert all(e2[m - 1] == 5 for m in range(783 * d2, 820 * d2))
    assert all(e2[m - 1] == 5 for m in range(881 * d2, 953 * d2))
    assert e2[972 * d2 - 1] == 6
    assert e2[23210 - 1] == 0
    assert 820 * d2 < 23210 < 881 * d2
    assert all(e2[m - 1] == 1 for m in range(23185, 23210))

    positive, negative, covered = signed_gap_masses(pentagonal_square(20000))
    assert positive + negative == covered == 19998
    assert abs(positive - negative) == 6

    # Certified sieve constant: K >= 217722061862/10^11, so 1 - 2/K is at least this fraction.
    k_num, k_den = 217722061862, 10 ** 11
    margin_num = k_num - 2 * k_den
    margin_den = k_num
    assert margin_num * 1000 > 81 * margin_den  # margin > 0.081
    assert abs(positive - negative) * margin_den < margin_num * 20000

    print("phase34 reciprocal modular checks passed")
    print("power-of-three witnesses", witnesses)
    print("signed gap masses at 20000", positive, negative)
    print("imbalance threshold (1-2/K) as a fraction", margin_num, "/", margin_den)


def multiplicative_order(base, modulus):
    if modulus <= 1:
        raise ValueError(modulus)
    x = 1
    for r in range(1, modulus):
        x = (x * base) % modulus
        if x == 1:
            return r
    raise AssertionError("no order")


if __name__ == "__main__":
    main()
