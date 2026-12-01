#!/usr/bin/env python3
"""Exact finite checks for the Phase 36 factorial and classical note."""

from fractions import Fraction
from math import ceil, comb, factorial, gcd, isqrt, log2, pi, prod, sin

from phase33_classical import in_ground
from phase33_factorial import digits, stages
from phase34_classical import apery_prefixes, bbp_row, native_stage, primes_through, residue
from phase34_factorial_coupling import block
from phase34_factorial_residues import check_packet, euler_path


def valuation(integer, prime):
    assert integer
    depth = 0
    while integer % prime == 0:
        depth += 1
        integer //= prime
    return depth


def euler_residues():
    path = euler_path(3 * 640)
    triples = [[path[j][1] for j in range(3 * k - 2, 3 * k + 1)] for k in range(1, 641)]
    for modulus in (3, 5, 7, 11, 13, 25, 49, 77, 121, 169):
        for row, following in zip(triples, triples[modulus:]):
            assert all((x + y) % modulus == 0 for x, y in zip(row, following))
    for modulus, period in ((2, 2), (8, 8), (16, 16), (32, 32), (64, 64),
                            (6, 6), (10, 10), (12, 12), (30, 30), (84, 84)):
        for row, following in zip(triples, triples[period:]):
            assert all((x - y) % modulus == 0 for x, y in zip(row, following))
    for prime, expected in (
        (7, ([2, 4], [5, 7], [6])),
        (11, ([4, 6], [9, 11], [10])),
        (13, ([4, 8], [11, 13], [2, 9, 12])),
    ):
        actual = tuple([k for k, row in enumerate(triples[:prime], 1) if row[j] % prime == 0]
                       for j in range(3))
        assert actual == expected
    reciprocals = [p for p, _ in path[1::3]]
    assert all(p % 2 for p in reciprocals)
    for prime in (5, 7, 11, 13):
        assert all(p % prime for p in reciprocals)
        assert all((p - q) % prime == 0 for p, q in zip(reciprocals, reciprocals[prime:]))

    rows = stages(2, 350)
    resets = 0
    for prime in (2, 3, 5, 7, 11, 13):
        for index in range(2 * prime, 200, prime):
            numerator, denominator, _ = rows[index]
            for p, q in path[3 * index - 2:3 * index + 1]:
                mixed = denominator * p - numerator * q
                assert mixed % prime == -q % prime
                depth = valuation(q, prime)
                if depth < valuation(denominator, prime):
                    assert valuation(mixed, prime) == depth
                    resets += 1
    products = [left[1] * right[1] for left, right in zip(path, path[1:])]
    guarded = {}
    for base in (2, 6, 7, 10, 11, 12, 13, 30):
        rows = stages(base, 161)
        scales = [base**k if k >= 0 else None for _, _, k in rows]
        survivors = []
        for start in range(48, 160):
            survives, _, _ = check_packet(rows, scales, path, products, start, start)
            if survives:
                survivors.append(start)
        guarded[base] = survivors
    print("Euler triples", len(triples), "signed valuation resets", resets,
          "guarded survivors at stages 48–159", guarded)


def factorial_alignments():
    first, stop = 400, 530
    for b, r, s in ((2, 2, 3), (2, 2, 5), (2, 3, 4), (2, 3, 2), (3, 2, 3)):
        fine = stages(b**r, stop)
        coarse = stages(b**s, stop)
        base_rows = stages(b, stop)
        target = sum(Fraction(1, b**(r * fine[i][2])) for i in range(first - 1, stop))
        num, den, _ = fine[-1]
        translation = target - Fraction(num, den)
        tail_cap = Fraction(stop + 2, (stop + 1)**2 * den)
        leading = 0
        checked = 0
        endpoint_order = set()
        for i in range(first + 1, stop - 2):
            assert not any(block(b**r, fine, i, translation))
            t = base_rows[i - 1][2] + 1
            left_offset = s + t % s - r - t % r
            assert left_offset == r * fine[i - 1][2] - s * coarse[i - 1][2]
            right_offset = s * coarse[i][2] - r * fine[i][2]
            left, right = s * coarse[i - 1][2], s * coarse[i][2]
            if not r * fine[i - 2][2] <= left < r * fine[i][2]:
                continue
            if r * fine[i + 1][2] <= right:
                continue
            left_groups = ceil(Fraction(max(0, left_offset), s))
            right_groups = ceil(Fraction(max(0, right_offset), s))
            if (right - left) // s <= left_groups + right_groups:
                continue
            if right_offset >= 0:
                scale = b**right
                num_i, den_i, _ = coarse[i]
                # Verify the finite guard from a lower bound for the positive factorial tail.
                phase = (scale * target) % 1
                if phase + scale * tail_cap >= scale * (Fraction(num, den) - Fraction(num_i, den_i)):
                    continue
            checked += 1
            endpoint_order.add((right_offset > 0) - (right_offset < 0))
            actual = block(b**s, coarse, i, translation)
            expected = []
            if left_offset > 0:
                expected.append((b**(-left_offset % s), 0))
                leading += 1
            assert [(x, y) for x, y in zip(actual, actual[1:]) if x and not y] == expected
        assert checked and (r > s or leading)
        print("Translated factorial exponents", (b, r, s), "checked stages", checked,
              "leading pairs", leading, "right endpoint orders", sorted(endpoint_order))

    # Actual e replay for F2 non-dividing pairs (4, 32) and (9, 243), stages 100..400 (R3 M2)
    for b, r, s in ((2, 2, 5), (3, 2, 5)):
        stop_e = 400
        g = gcd(r, s)
        beta = b**g
        fine = stages(b**r, stop_e)
        coarse = stages(b**s, stop_e)
        base_rows = stages(beta, stop_e)
        unmarked_syms = {}
        internal_r = 0
        internal_s = 0
        covered_unmarked = 0
        for i in range(100, stop_e - 1):
            br = block(b**r, fine, i)
            bs = block(b**s, coarse, i)
            ir = sum(x != y for x, y in zip(br, br[1:]))
            is_ = sum(x != y for x, y in zip(bs, bs[1:]))
            internal_r += ir
            internal_s += is_
            hr = (r // g) * fine[i][2]
            hs = (s // g) * coarse[i][2]
            fine_left = (r // g) * fine[i - 1][2]
            assert hr > hs
            if hs - fine_left < r // g + s // g - 1:
                continue
            if ir == 0 and is_ == 0:
                covered_unmarked += 1
                num, den, _ = base_rows[i]
                left_h = (s // g) * coarse[i - 1][2]
                union_digits = digits((num * beta**hr) // den, beta, hr - left_h)
                # L1: union reads a single constant beta-digit
                assert len(set(union_digits)) == 1
                unmarked_syms[i] = union_digits[0]
                if (i - 1) in unmarked_syms:
                    # L2: only allowed transition is (beta - 1) -> 0
                    prev_d, cur_d = unmarked_syms[i - 1], unmarked_syms[i]
                    assert cur_d == prev_d or (prev_d == beta - 1 and cur_d == 0)
        # L3: no three consecutive unmarked zero stages
        for i in unmarked_syms:
            if unmarked_syms[i] == 0 and unmarked_syms.get(i + 1) == 0:
                assert unmarked_syms.get(i + 2) != 0
        end_pos = r * fine[stop_e - 2][2]
        assert internal_r + internal_s >= log2(end_pos)
        print("Actual e F2 check", (b**r, b**s), "stages 100..398:",
              "internal transitions", internal_r, "+", internal_s,
              "covered unmarked", covered_unmarked, "end pos", end_pos)


def crossing_lifts(window, scale, bank, multiplier):
    modulus = prod(bank)
    inverse = pow(scale * multiplier, -1, modulus)
    phase = (scale * window[0]) % 1
    for target in range(len(window)):
        if target < len(window) - 1:
            low = 1 - scale * (window[target + 1] - window[0])
            high = 1 - scale * (window[target] - window[0])
        else:
            low, high = Fraction(0), Fraction(1, 2)
        for step in range(ceil((low - phase) * modulus), ceil((high - phase) * modulus)):
            lift = Fraction(multiplier * ((step * inverse) % modulus), modulus)
            if (window[0] + lift).denominator == window[0].denominator:
                break
        else:
            raise AssertionError(("missing crossing model", target))
        shifted = [prefix + lift for prefix in window]
        assert [prefix.denominator for prefix in shifted] == [prefix.denominator for prefix in window]
        floors = [(scale * prefix) // 1 for prefix in shifted]
        actual = [j for j, (left, right) in enumerate(zip(floors, floors[1:])) if left < right]
        assert actual == ([target] if target < len(window) - 1 else [])
        yield lift, shifted


def bbp_controls():
    stage = 256
    shift = next(n for n in range(stage, stage + 20) if native_stage(n, stage - 1) == stage)
    rows = [Fraction(0)]
    for j in range(stage + stage // 16 + 1):
        rows.append(rows[-1] + bbp_row(j) / 16**j)
    window = rows[stage:]
    bank = [p for p in primes_through(7 * stage) if 6 * stage < p < 7 * stage and p % 4 == 1]
    assert all(valuation(prefix.denominator, p) == 1 for prefix in window for p in bank)
    for lift, shifted in crossing_lifts(window, 16**shift, bank, 2**384 * 3**20 * 7**12):
        assert all(valuation(lift.numerator, p) >= depth
                   for p, depth in ((2, 384), (3, 20), (7, 12)))
        for j, (before, after) in enumerate(zip(window, shifted), stage):
            normalized = 16**(j - 1) * after
            assert valuation(normalized.numerator, 2) == valuation(j, 2)
            assert residue(normalized, 2**(4 * (j - 1) + 384)) == residue(
                16**(j - 1) * before, 2**(4 * (j - 1) + 384))
    print("BBP crossing placements including none", len(window), "native shift", shift,
          "erased primes", len(bank))


def apery_term_data(j):
    depth = 1 + 3 * valuation(j, 2) + j.bit_count()
    return depth, Fraction(5 * (-1)**(j - 1), (2 * j**3 * comb(2 * j, j)) >> depth)


def apery_controls():
    rows = apery_prefixes(1024)
    shell_checks = 0
    for bits in range(1, 13):
        first = (bits + 1) // 2
        seed = 1 << first
        stable = [residue(rows[index] * 2**(3 * first + 2), 2**bits)
                  for index in range(seed, 2 * seed)]
        if bits in (6, 8):
            expected = {6: [49, 17, 45, 29], 8: [49, 49, 145, 17, 109, 237, 29, 221]}[bits]
            assert stable == [item for item in expected for _ in range(len(stable) // len(expected))]
        for k in range(first, 10):
            for index in range(1 << k, 1 << (k + 1)):
                actual = residue(rows[index] * 2**(3 * k + 2), 2**bits)
                assert actual == stable[(index >> (k - first)) - seed]
                shell_checks += 1
    terms = [None] + [apery_term_data(j) for j in range(1, 129)]
    differences = 0
    for start in range(0, 96, 3):
        for stop in range(start + 1, 129, 5):
            j0 = max(range(start + 1, stop + 1), key=lambda j: valuation(j, 2))
            depth, _ = terms[j0]
            for bits in (4, 8, 12):
                keep = valuation(j0, 2) - (bits - 1) // 2
                expected = 0
                for j in range(start + 1, stop + 1):
                    if valuation(j, 2) >= keep:
                        term_depth, unit = terms[j]
                        expected += 2**(depth - term_depth) * residue(unit, 2**bits)
                assert residue((rows[stop] - rows[start]) * 2**depth, 2**bits) == expected % 2**bits
                differences += 1

    stage = 256
    final = stage + 2 * (stage // 32) + 2
    shift = ((rows[stage + 1] - rows[stage]).denominator // 10).bit_length()
    # Find a shift that serves this even stage using the exact prescribed cap.
    while abs(rows[stage + 1] - rows[stage]) * 2**(shift + 1) > 1:
        shift -= 1
    while abs(rows[stage + 1] - rows[stage]) * 2**(shift + 2) <= 1:
        shift += 1
    assert abs(rows[stage - 1] - rows[stage - 2]) * 2**(shift + 1) > 1
    window = rows[stage:final + 1:2]
    bank = [p for p in primes_through(stage) if 3 * stage < 4 * p and p < stage]
    for lift, shifted in crossing_lifts(window, 2**shift, bank, 2**160 * 3**15):
        assert valuation(lift.numerator, 2) >= 160
        assert valuation(lift.numerator, 3) >= 15
        for j, before in enumerate(rows[stage:final + 1], stage):
            after = before + lift
            assert before.denominator == after.denominator
            if j % 2 == 0:
                assert after == shifted[(j - stage) // 2]
            for prime in bank:
                assert valuation(before.denominator, prime) == 3
                assert residue(prime**3 * before, prime**2) == residue(prime**3 * after, prime**2)
    print("Apéry shell residues", shell_checks, "difference residues", differences,
          "crossing placements including none", len(window), "erased primes", len(bank))


def quadratic_controls():
    cutoff, precision = 4096, 4104
    for c, restricted_sign, next_cap in ((8, 1, 2), (12, -1, 2), (5, -1, 4)):
        fixed_root = isqrt(c << (2 * precision))
        visits = []
        for n in range(1, cutoff + 1):
            root = fixed_root >> (precision - n)
            if in_ground(c, n, root):
                odd = 2 * (root // 2) + 1
                visits.append((n, odd, odd**2 - (c << (2 * n))))
        gap_checks = blocks = 0
        for index, (n, odd, defect) in enumerate(visits[:-1]):
            following, next_odd, _ = visits[index + 1]
            gap = following - n
            sign = 1 if defect < 0 else -1
            assert next_odd == (odd << gap) + sign
            if sign == restricted_sign and (c == 8 or gap >= 2) and index + 2 < len(visits):
                assert visits[index + 2][0] - following <= next_cap
                gap_checks += 1
            for intermediate in range(n + 1, following - 1):
                distance_to_return = following - intermediate
                phase_scale = 1 << (precision - intermediate + 1)
                low = fixed_root % phase_scale
                high = low + 1
                assert min(high, phase_scale - low) < phase_scale >> distance_to_return
            for end, end_odd, end_defect in visits[index + 1:index + 8]:
                span = end - n
                if span < 2:
                    continue
                signed_block = end_odd - (odd << span)
                correction, remainder = divmod(end_defect - signed_block**2, 2**(span + 1))
                assert remainder == 0 and correction % 2
                assert (correction - signed_block * odd) % 2**(span - 1) == 0
                blocks += 1
        print("Quadratic c", c, "ground visits", len(visits),
              "sign-dependent gaps", gap_checks, "signed blocks", blocks)


def exp_two_controls():
    numerator = denominator = 1
    rows = [Fraction(1)]
    for i in range(1, 181):
        numerator = i * numerator + 2**i
        denominator *= i
        rows.append(Fraction(numerator, denominator))
    lower = rows[-1]
    upper = lower + Fraction(2**181 * 182, factorial(181) * 180)
    for j in range(1, 48):
        coeffs = [comb(j, k) * 2**(j - k) * (factorial(j + k) // factorial(j))
                  for k in range(j + 1)]
        a = sum((-1)**k * value for k, value in enumerate(coeffs))
        b = (-1)**j * sum(coeffs)
        low, high = sorted((a * lower - b, a * upper - b))
        assert 0 < low <= high < Fraction(18, factorial(j))

    endpoint_pairs = 0
    for radix in (2, 4, 32):
        endpoint, power = -1, 1
        for i in range(1, 150):
            proxy = Fraction(2**(i + 1) * (i + 2), factorial(i + 1) * i)
            while radix * power * proxy <= 1:
                endpoint += 1
                power *= radix
            if i >= 48:
                scale = radix**endpoint
                assert Fraction(1, radix**3) < scale * (lower - rows[i])
                assert scale * (upper - rows[i]) < Fraction(1, radix)
                assert (scale * lower) // 1 == (scale * upper) // 1
                assert (scale * lower) // 1 - (scale * rows[i]) // 1 in (0, 1)
                endpoint_pairs += 1
    print("e² integer linear forms", 47, "factorial endpoints", endpoint_pairs)


def cahen_controls():
    sylvester, prefixes = [2], [Fraction(1)]
    for k in range(1, 13):
        previous = sylvester[-1]
        sylvester.append(previous * (previous - 1) + 1)
        prefixes.append(prefixes[-1] + Fraction((-1)**k, sylvester[-1] - 1))
    denominators = [prefix.denominator for prefix in prefixes]
    for k, denominator in enumerate(denominators):
        assert denominator == prod(sylvester[i] for i in range(k - 1, -1, -2))
    for k in range(len(denominators) - 1):
        assert denominators[k] * denominators[k + 1] == sylvester[k + 1] - 1
        assert denominators[k + 1] < 6 * denominators[k]**2
    lower, upper = sorted(prefixes[-2:])
    checks = 0
    for radix in (2, 3, 6, 7, 10, 12, 30, 43):
        primes = [p for p in primes_through(radix) if radix % p == 0]
        support = prod(p**valuation(s, p) for p in primes for s in sylvester if s % p == 0)
        for places in range(16, 129, 8):
            power = radix**places
            for multiplier in {1, radix - 1, power // 2, power - 1, power}:
                scale = power * multiplier
                k = next(j for j in range(len(denominators) - 1)
                         if denominators[j + 1] > 8 * support**2 * scale)
                assert denominators[k] <= 8 * support**2 * scale
                foreign = denominators[k] // gcd(denominators[k], support)
                assert gcd(foreign, radix) == 1 and foreign > multiplier
                anchor = (lower * scale) // 1
                gap = Fraction(1, 16 * support**2 * scale)
                assert anchor + gap < lower * scale < upper * scale < anchor + 1 - gap
                checks += 1
    print("Cahen reduced denominators", len(denominators), "restricted comparisons", checks)


def quadratic_product_identity_check():
    """Verify the shifted G3 product identity residual stays O_c(1) (R3 M1)."""
    N_max = 400
    guard = 80
    prec = N_max + guard
    for c in (8, 12, 5):
        # Integer square root of c * 4^prec gives 2^prec * sqrt(c) to within 1
        root_int = isqrt(c << (2 * prec))
        # y_n = {2^n * sqrt(c)} for n = 0..N_max (extract top 53 fractional bits accurately)
        mask = (1 << prec) - 1
        ys = [(((root_int << n) & mask) >> (prec - 53)) / (1 << 53) for n in range(N_max + 1)]
        lhs = 0.0
        sum_W = 0.0
        resids = []
        for n in range(1, N_max + 1):
            # v_n = nearest odd integer to 2^n * sqrt(c) = 2 * floor(2^{n-1} * sqrt(c)) + 1
            fl = root_int >> (prec - (n - 1))
            v_n = 2 * fl + 1
            J_n = abs(v_n * v_n - (c << (2 * n)))
            lhs += log2(J_n) - n
            d_prev = abs(2.0 * ys[n - 1] - 1.0)
            W_prev = log2(pi / 2.0) if d_prev < 1e-12 else log2(sin(pi * d_prev / 2.0) / d_prev)
            sum_W += W_prev
            rhs = n * 0.5 * log2(c) - sum_W + log2(abs(sin(pi * ys[n])))
            resids.append(lhs - rhs)
        span = max(resids) - min(resids)
        assert span < 0.25, f"G3 shifted product residual span too large for c={c}: {span}"
        print(f"G3 shifted product identity c={c}: N=1..{N_max} residual span = {span:.4f}")


def main():
    euler_residues()
    factorial_alignments()
    bbp_controls()
    apery_controls()
    quadratic_controls()
    quadratic_product_identity_check()
    exp_two_controls()
    cahen_controls()


if __name__ == "__main__":
    main()
