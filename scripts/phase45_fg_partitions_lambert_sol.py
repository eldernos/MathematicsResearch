#!/usr/bin/env python3
"""Exact finite replay for Phase 45, Tracks F and G. No third-party imports."""

import ast
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from pathlib import Path


def require(condition, message="Exact replay check failed."):
    if not condition:
        raise AssertionError(message)


def floor(value):
    return value.numerator // value.denominator


def v_p(n, p):
    require(n > 0 and p > 1)
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def primes(limit):
    found = []
    for n in range(2, limit + 1):
        if all(n % p for p in found if p * p <= n):
            found.append(n)
    return found


def subset_witnesses(values, p):
    witnesses = {0: ()}
    for index, value in enumerate(values):
        for total, used in tuple(witnesses.items()):
            witnesses.setdefault((total + value) % p, (*used, index))
        if len(witnesses) == p:
            break
    return witnesses


def check_bank():
    require(16 * 17**16 < 2**8 * 15**16)
    require(2**36 * 9 * 16 < 2**50)
    require(2 * 3 * 4**3 * 2**50 < 2**59)
    require(4 * 20 * 2**10 < 2**18)
    require(F(2, 3) * (2**20 - 2) - (2**10 + 1) > 2**19)
    exceptional_cutoff = 1 << 255
    require((exceptional_cutoff - 1).bit_length() == 255)
    require(exceptional_cutoff.bit_length() == 256)
    # R=2**exceptional_cutoff. Compare exponents without constructing R.
    first_deadline_bits = exceptional_cutoff + 1  # bitlen(R*1)
    ordinary_factor = 2**59 * first_deadline_bits**6 * first_deadline_bits.bit_length()**4
    require(ordinary_factor.bit_length() <= exceptional_cutoff)  # R dominates at N=1.
    # Check the monotone bounds blockwise in bit length, without forming 2**b.
    for s in range(9, 257):
        require(57 + 9 * s <= 16 * s)
        require(58 + 10 * s <= (1 << (s - 1)) - 2)
        for b in (1 << (s - 1), (1 << s) - 1):
            r = 2 * b + 2
            for colors in (1, 2 + r.bit_length()):
                x = (1 << 50) * b**5 * colors**3 * s
                require(x >= max(2**20, 512 * b * colors))
                require(x > 32 * r and (r * x).bit_length() < b)
                require(x >= 2**36 * b**3 * colors**3 * r**2 * x.bit_length())
                delta = F(1, 1024 * b * colors)
                mean_energy = F(8 * colors * r**2 * b * x.bit_length(), x)
                require(mean_energy <= delta**2 * F(1, 8192))
                divisor_count = (2 * x * delta + 1) * 4 * b
                require(divisor_count <= F(x, 64 * colors))
                require(r < 1 << (2 + r.bit_length()))

    # Replay the collision map and trimmed congruence on small fields.
    for p in (3, 5, 7, 11):
        r = 2 * p.bit_length() + 2
        delta = F(1, 4)
        z = [F(0)] + [F(j, 1024 * r**2) for j in range(1, r + 1)]
        require(sum(value**2 for value in z) <= delta**2 * F(1, 4096))
        for ratio in range(1, p):
            powers = [pow(ratio, j, p) for j in range(r + 1)]
            seen = {}
            good = 0
            witness = None
            for signs in product((-1, 1), repeat=r + 1):
                padded = [sum(signs[i] * z[i - u] for i in range(u, r + 1))
                          for u in range(r + 1)]
                buckets = tuple(floor(4 * v + F(1, 2)) for v in padded)
                if 16 * sum(map(abs, buckets)) > r + 1:
                    continue
                good += 1
                key = (sum(e * v for e, v in zip(signs, powers)) % p, buckets)
                if key in seen and witness is None:
                    difference = tuple((a - b) // 2 for a, b in zip(signs, seen[key]))
                    shift = next(i for i, coefficient in enumerate(difference) if coefficient)
                    witness = difference[shift:]
                    require(abs(sum(c * value for c, value in zip(witness, z))) < delta * F(1, 2))
                seen[key] = signs
            require(2 * good >= 1 << (r + 1))
            require(witness is not None)
            require(sum(c * y for c, y in zip(witness, powers)) % p == 0)
            k, t = p + 1, p - 1
            normalized = [t * pow(k, -1, p) * y % p for y in powers]
            extrapolate = -witness[0] * sum(c * y for c, y in zip(witness[1:], normalized[1:]))
            require(k * extrapolate % p == t)

    require([floor(x + F(1, 2)) for x in (F(-3, 2), F(-1, 2), F(1, 2), F(3, 2))] == [-1, 0, 1, 2])
    # Illustrative finite banks at smaller parameters than the sufficient theorem.
    for p in (101, 127, 211):
        entries = [k * j for k in (7, 11, 13) for j in range(1, 7)]
        require(len(entries) == len(set(entries)) and max(entries) < p)
        for twist in range(1, p):
            values = [pow(twist, m, p) * pow(m, -1, p) % p for m in entries]
            witnesses = subset_witnesses(values, p)
            require(len(witnesses) == p)
            require(all(sum(values[i] for i in mask) % p == target
                       for target, mask in witnesses.items()))
    print("Bank constants, trimmed relations, and finite coverage passed.")


def scaled_residue(indices, p, depth, modulus):
    residue = 0
    for n in indices:
        valuation = v_p(n, p)
        require(valuation <= depth)
        unit = (n // p**valuation) * pow(2, n, modulus) % modulus
        residue += p**(depth - valuation) * pow(unit, -1, modulus)
    return residue % modulus


def check_deadline():
    p_cutoff = 1 << 255
    require(len(subset_witnesses([pow(2, j, 127) for j in range(7)], 127)) == 127)
    for p in (3, 5, 7, 31, 127, p_cutoff - 1):
        # Check disjoint lift ranges in the exponent, with no materialization of R.
        for first_lift in (1, 2, 9):
            require(first_lift + p - 2 < first_lift + p_cutoff)
        b = p.bit_length()
        require(p <= 1 << b and 1 << (b - 1) < p)

    # Check the ordinary-label uniqueness with distinct primes and colored stages.
    cofactors = primes(89)[8:]
    helper_indices = set()
    p, depth, r, colors = 211, 2, 8, 6
    for stage in range(24):
        for k in cofactors[stage % colors::colors]:
            for j in range(1, r + 1):
                # Quotient labels suffice for this collision check.
                helper = p**depth * (1 << (stage + 1)) * k * j
                require(helper not in helper_indices)
                helper_indices.add(helper)

    # Replay descent using small cutoffs and enough extra lifts to separate banks.
    # The full-scale deadline is checked symbolically above and in check_bank.
    used = set()
    offered = set()
    next_lift = Counter()
    closing = {}
    sample_primes = primes(64)[1:]
    for cutoff in (1, 4, 16, 64):
        stage = set(range(1, cutoff + 1)) - used
        for p in reversed(sample_primes):
            depths = []
            q = p
            while q <= cutoff:
                depths.append(q)
                q *= p
            for q in reversed(depths):
                depth = v_p(q, p)
                common_depth = max(depth, max((v_p(n, p) for n in stage), default=0))
                scale = p**(common_depth - depth)
                field_value = scaled_residue(stage, p, common_depth, p * scale)
                require(field_value % scale == 0)
                lift = max((cutoff // q).bit_length(), next_lift[p, q])
                next_lift[p, q] = lift + p - 1
                helpers = [q << e for e in range(lift, lift + p - 1)]
                require(min(helpers) > cutoff and not offered.intersection(helpers))
                require(max(helpers) <= (2 * cutoff) << (lift + p - 2))
                offered.update(helpers)
                values = [scaled_residue([n], p, depth, p) for n in helpers]
                witnesses = subset_witnesses(values, p)
                require(len(witnesses) == p)
                target = -(field_value // scale) % p
                stage.update(helpers[i] for i in witnesses[target])
                require(scaled_residue(stage, p, common_depth, p * scale) == 0)
        for p in sample_primes:
            depth = max((v_p(n, p) for n in stage), default=0)
            if depth:
                require(scaled_residue(stage, p, depth, p**depth) == 0)
        require(not used.intersection(stage))
        used.update(stage)
        closing.update({n: max(stage) for n in stage})
        require(all(n in used for n in range(1, cutoff + 1)))
    require(max(closing[n] for n in range(1, 65)) == max(used))
    print("Disjoint banks and prime-power deadline descent passed through 64.")


def digits_of(n, base, width):
    digits = []
    for _ in range(width):
        n, digit = divmod(n, base)
        digits.append(digit)
    require(n == 0)
    return tuple(reversed(digits))


def prefix_value(x, scale):
    return floor(x * scale)


def polynomial_value(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def extend_factorial_diagonal(prefix_index, prefix_sum, coefficients):
    lipschitz = sum(j * abs(a) * 2**(j - 1) for j, a in enumerate(coefficients) if j)
    for end in range(prefix_index + 1, prefix_index + 20):
        for signs in product((-1, 1), repeat=end - prefix_index):
            extension = sum(F(1, factorial(n) + sign)
                            for n, sign in enumerate(signs, prefix_index + 1))
            total = prefix_sum + extension
            radius = F(2, end * factorial(end))
            if abs(polynomial_value(coefficients, total)) > lipschitz * radius:
                return end, total
    raise AssertionError("Sample diagonal stage did not close within its finite budget.")


def check_factorials():
    for base in (2, 3, 7):
        numerator = 1
        partial = F(1, base**6 - 1)
        for n in range(3, 7):
            t, t_next = factorial(n), factorial(n + 1)
            scale = base**t
            require(partial == F(numerator, scale - 1) < F(1, 16))
            require(numerator + 1 < scale - 1)
            repeated = tuple(digits_of(numerator, base, t)) * (n + 1)
            geometric = (base**t_next - 1) // (scale - 1)
            new_numerator = 1 + numerator * geometric
            updated = digits_of(new_numerator, base, t_next)
            changed = [i for i, (a, b) in enumerate(zip(repeated, updated)) if a != b]
            trailing = v_p(numerator + 1, base)
            require(changed == list(range(t_next - trailing - 1, t_next)))
            if n >= 4:
                require(trailing + 1 <= factorial(n - 1))
            if base == 2:
                require(updated.count(1) - repeated.count(1) == 1 - trailing)
            # Check the stable rational prefix and strict Liouville tail estimate.
            new_term = F(1, base**t_next - 1)
            require(0 < new_term < F(4, base**t_next))
            require(prefix_value(partial, scale) == prefix_value(partial + new_term, scale))
            partial += new_term
            numerator = new_numerator

    limiting_partial = F(1, 6) + sum(F(1 - v_p(n - 1, 2), factorial(n + 1))
                                     for n in range(3, 64))
    tail = F(10, factorial(65)) + F(1, 2048)
    require(F(173, 1000) < limiting_partial - tail)
    require(limiting_partial + tail < F(175, 1000))
    for n in range(4, 100):
        require(F(factorial(n - 1), factorial(n + 1)) == F(1, n) - F(1, n + 1))

    # The first full shifted cluster and a small exact absorption instance.
    first = tuple(factorial(n) - 1 for n in range(3, 7))
    require(first == (5, 23, 119, 719))
    cluster_product = 5 * 23 * 119 * 719
    first_absorption = 6 + cluster_product
    next_cluster = 9 * first_absorption
    require(all(cluster_product % d == 0 for d in first))
    require(cluster_product <= first_absorption < next_cluster)
    partial = F(0)
    previous = None
    for n in range(2, 33):
        partial += F(1, factorial(n) - int(n in (3, 4)))
        if n >= 23:
            scale = factorial(n)
            scaled = scale * partial
            require(scaled.denominator == 1)
            tail = scale * sum(F(1, factorial(m)) for m in range(n + 1, n + 12))
            require(0 < tail < F(2, n) < 1)
            if previous is not None:
                require(scaled - n * previous == 1)
            previous = scaled
    require([n for n in range(2, 5) if (factorial(n) - 1) % 5 == 0] == [3])
    for p in primes(61)[2:]:
        require((factorial(p - 2) - 1) % p == 0)
    for n in range(2, 100):
        difference = F(1, factorial(n) - 1) - F(1, factorial(n) + 1)
        next_difference = F(2, factorial(n + 1)**2 - 1)
        require(difference == F(2, factorial(n)**2 - 1))
        require(next_difference <= difference * F(1, (n + 1)**2) <= difference * F(1, 9))
    prefix_index, prefix_sum = 1, F(0)
    for coefficients in ((-1, 1), (-1, 0, 2), (0, 1), (-5, 6), (1, -3, 1)):
        prefix_index, prefix_sum = extend_factorial_diagonal(prefix_index, prefix_sum, coefficients)
    require(0 < prefix_sum < 2)
    print("Factorial period, binary frequency and shifted factorial certificates passed.")


def arithmetic_tables(limit):
    prime_list = primes(limit)
    divisors = [0] * (limit + 1)
    omega = [0] * (limit + 1)
    squarefree = [True] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            divisors[n] += 1
    for p in prime_list:
        for n in range(p, limit + 1, p):
            omega[n] += 1
        for n in range(p * p, limit + 1, p * p):
            squarefree[n] = False
    return divisors, omega, squarefree


def lambert_coefficients(divisors, omega, squarefree, signed, starred):
    limit = len(divisors) - 1
    convolution = [0] * (limit + 1)
    for d in range(1, limit + 1):
        if starred and not squarefree[d]:
            continue
        for n in range(d, limit + 1, d):
            convolution[n] += -1 if signed and (n // d) % 2 == 0 else 1
    for n in range(1, limit + 1):
        a = v_p(n, 2)
        odd = n >> a
        if signed and starred:
            expected = (1 << omega[odd]) if a == 0 else (0 if a == 1 else -(2 << omega[odd]))
        elif signed:
            expected = (1 - a) * divisors[odd]
        elif starred:
            expected = 1 << omega[n]
        else:
            expected = divisors[n]
        require(convolution[n] == expected and abs(expected) <= n)
    return convolution


def direct_bracket(stretch, parity, starred, squarefree, cutoff):
    # Round the original denominator terms outward once, on one common grid.
    q = 1 << stretch
    grid = 1 << (cutoff * stretch + 16)
    denominators = [q**n + parity for n in range(1, cutoff + 1)
                    if not starred or squarefree[n]]
    lower = sum(grid // d for d in denominators)
    tail_factor = 2 if parity == -1 else 1
    return (F(lower, grid),
            F(lower + len(denominators), grid) + F(tail_factor, q**cutoff * (q - 1)))


def convolution_bracket(stretch, coefficients, cutoff, signed):
    q = 1 << stretch
    packed = 0
    for coefficient in coefficients[1:cutoff + 1]:
        packed = q * packed + coefficient
    center = F(packed, q**cutoff)
    tail = F(cutoff + 1, q**cutoff * (q - 1)) + F(1, q**cutoff * (q - 1)**2)
    return center - tail if signed else center, center + tail


def floor_at_cut(bracket, cut):
    lower, upper = (prefix_value(endpoint, 1 << cut) for endpoint in bracket)
    require(lower == upper, (("ambiguous cut", cut)))
    return lower


def finite_tail(values, j, w):
    packed = 0
    for h in range(1, w + 1):
        packed = 2 * packed + values[j + h]
    return F(packed, 1 << w)


def check_actual_flux(divisors, omega, squarefree):
    limit = len(divisors) - 1
    for stretch, starred in ((1, True), (2, False)):
        coefficients = lambert_coefficients(divisors, omega, squarefree, False, starred)
        size = stretch * limit + 1
        arrivals, nominal, flux, delta = ([0] * size for _ in range(4))
        units = []
        for m, value in enumerate(coefficients[1:], 1):
            for i in range(value.bit_length()):
                if value >> i & 1:
                    true = stretch * m - i
                    source = stretch * m
                    arrivals[true] += 1
                    nominal[source] += 1
                    delta[true] += 1
                    delta[source] -= 1
                    units.append((true, source))
        for j in range(1, size):
            flux[j] = flux[j - 1] + delta[j]
            require(arrivals[j] == nominal[j] + flux[j] - flux[j - 1])
        interval = direct_bracket(stretch, -1, starred, squarefree, 640)
        carries = {}
        for cut in range(257):
            require(flux[cut] == sum(a <= cut < u for a, u in units))
            if starred:
                require(flux[cut] == sum(m - omega[m] <= cut for m in
                                        range(cut + 1, min(limit, 2 * cut + 2) + 1)))
                require(flux[cut] <= (2 * cut + 2).bit_length())
            else:
                baseline = F(1, 3) if cut % 2 == 0 else F(2, 3)
                steady = [int(j % 2 == 0) for j in range(cut + 13)]
                require(finite_tail(steady, cut, 12) + baseline * F(1, 2**12) == baseline)
            for width in (1, 7, 24):
                flux_term = finite_tail(flux, cut, width) - flux[cut]
                terminal = F(flux[cut + width], 1 << width)
                require(finite_tail(arrivals, cut, width) == (
                    finite_tail(nominal, cut, width) + F(1, 2) * (flux_term + terminal)
                ))
                if starred:
                    bound = (2 * (cut + width) + 2).bit_length()
                    omitted = finite_tail(flux, cut + width, size - cut - width - 1)
                    require(0 <= omitted <= bound + 2)
            finite_integer = sum(1 << (cut - a) for a, _ in units if a <= cut)
            carries[cut] = floor_at_cut(interval, cut) - finite_integer
            y = finite_tail(arrivals, cut, size - cut - 1)
            # All omitted sources are right of the cut. Bound their scaled tail.
            tail = F(1 << cut) * (
                F(limit + 1, 1 << (stretch * limit)) * F(1, (1 << stretch) - 1)
                + F(1, (1 << (stretch * limit)) * ((1 << stretch) - 1)**2)
            )
            require(floor(y) <= carries[cut] <= floor(y + tail))
            if cut:
                digit = floor_at_cut(interval, cut) & 1
                require(digit == arrivals[cut] + carries[cut] - 2 * carries[cut - 1])
        require(sum(carries[j] for j in range(256)) == (
            sum(arrivals[1:257]) + carries[256] - carries[0]
            - (floor_at_cut(interval, 256) % (1 << 256)).bit_count()
        ))
    print("Genuine E*(2) and E(4) flux, carry and digit folds passed through cut 256.")


@lru_cache(maxsize=None)
def minimum_signed_weight(integer):
    if integer <= 1:
        return integer
    quotient, parity = divmod(integer, 2)
    if parity == 0:
        return minimum_signed_weight(quotient)
    return 1 + min(minimum_signed_weight(quotient), minimum_signed_weight(quotient + 1))


def check_signed_stretches(divisors, omega, squarefree):
    counts = []
    for stretch in (14, 15, 16):
        for starred in (False, True):
            coefficients = lambert_coefficients(divisors, omega, squarefree, True, starred)
            direct = direct_bracket(stretch, 1, starred, squarefree, 64)
            convolution = convolution_bracket(stretch, coefficients, 64, True)
            low = max(direct[0], convolution[0])
            high = min(direct[1], convolution[1])
            require(low <= high)
            for width in (64, 128, 384, 512):
                digits = []
                phase_low = []
                phase_high = []
                for j in range(width + 1):
                    left = floor_at_cut(direct, j)
                    require(left == floor_at_cut(convolution, j))
                    phase_low.append((1 << j) * low - left)
                    phase_high.append((1 << j) * high - left)
                    require(0 <= phase_low[-1] <= phase_high[-1] < 1)
                    if j:
                        digits.append(left & 1)
                        require(digits[-1] == 2 * phase_low[-2] - phase_low[-1])
                        require(digits[-1] == 2 * phase_high[-2] - phase_high[-1])
                for phase in (phase_low, phase_high):
                    require(sum(digits) == sum(phase[:-1]) + phase[0] - phase[-1])
                require(max(b - a for a, b in zip(phase_low, phase_high)) < F(1, 1 << 64))
            counts.append((stretch, "squarefree" if starred else "ordinary", sum(digits)))
    require([count for _, _, count in counts] == [139, 132, 132, 126, 139, 133])
    require([((1 << j) % 7) for j in range(3)] == [1, 2, 4])
    require(F(sum((1 << j) % 7 for j in range(3)), 21) == F(1, 3))
    require(F(sum((6 << j) % 7 for j in range(3)), 21) == F(2, 3))
    require(F(1, 4 * 14 * 4) < F(6904887, 10**9))
    require(F(1, 4 * 15 * 7) < F(2541799, 10**9) < F(1, 4 * 15 * 6))
    for length in range(65):
        units = [1] + [4 * 8**i for i in range(length)] + [4 * 8**length] * 3
        require(len(units) == length + 4 and sum(units).bit_count() == length + 3)
        require(minimum_signed_weight(sum(units)) == length + 3)
        require((units[-1] + units[-2]).bit_count() == 1)
        groups = (tuple(units), (1, 1, 16), (2, 2))
        total_carries = 0
        individual_carries = 0
        for exponent in range(max(units).bit_length() + 3):
            tails = [sum(n for n in group if n < 1 << exponent) for group in groups]
            total_carries += sum(tails) // (1 << exponent)
            individual_carries += sum(t // (1 << exponent) for t in tails)
        credit = sum(len(group) - sum(group).bit_count() for group in groups)
        require(total_carries >= individual_carries == credit)
    print("Signed binary phase certificates at 512 digits (finite counts):", counts)


def check_ordinary_bound():
    occupancy = F(930136115537, 10**12)
    mass = F(1339114424099, 2 * 10**12)
    strict_credit = F(195778464, 10**21)
    immediate_credit = F(4369287, 10**18)
    slope = (occupancy - mass + strict_credit) * F(1, 11)
    require(F(23688991226154, 10**15) <= slope)
    require(mass - immediate_credit <= F(669557212045131, 10**15))
    thresholds = []
    for r in range(1, 9):
        for h in range(2, 65):
            threshold = (1 - F(1, 1 << (h - 1))) * F(1, 1 << (r + 1))
            no_chain = F(1, h)
            if r > 1:
                no_chain = max(no_chain, min(F(1, 5), F(r, h + r - 1)))
                require(threshold * F(16, 15) < F(1, 1 << r))
            thresholds.append((threshold, no_chain, r + 1))
    thresholds.append((F(9, 32), F(1, 5), 1))

    def minimum_gap(rate):
        tests = {}
        for threshold, no_chain, radial_factor in thresholds:
            exclusion = min(no_chain, radial_factor * rate)
            tests[threshold] = max(tests.get(threshold, 0), exclusion)
        # Sweep expirations in descending order. A test expiring at that edge is absent.
        higher = F(0)
        gap = F(1)
        for threshold in sorted(tests, reverse=True):
            gap = min(gap, threshold + higher)
            higher = max(higher, tests[threshold])
        return min(gap, higher)

    gap = minimum_gap(slope)
    require(gap == F(2**38 - 1, 2**43) + 4 * slope)
    uncredited_gap = minimum_gap((occupancy - mass) * F(1, 11))
    require(gap - uncredited_gap == strict_credit * F(4, 11))
    exact_bound = F(40323763451149019791161558151, 46137344000000000000000000000)
    require(1 - gap == exact_bound)
    require(exact_bound <= F(8739940350954971, 10**16) < 1 - uncredited_gap)
    print("Ordinary E(4) rational first-order and discrepancy bounds passed.")


def periodic_words(values, width):
    return Counter(tuple(values[(j + h) % len(values)] for h in range(width))
                   for j in range(len(values)))


def periodic_carry(flux, cut):
    period = len(flux)
    packed = 0
    for h in range(1, period + 1):
        packed = 2 * packed + flux[(cut + h) % period]
    return 1 + floor(F(1, 2) * (F(packed, (1 << period) - 1) - flux[cut]))


def check_flux_barrier():
    for width in range(1, 13):
        a = width + 2
        b = 13 * a + 12
        laws = []
        increment_laws = []
        for left, right in ((a, b), (b, a)):
            flux = (0,) + (1,) * left + (0,) + (1,) * a
            flux += (2,) + (1,) * right + (2,) + (1,) * a
            period = len(flux)
            displacement = [1] * period
            for j, level in enumerate(flux):
                if level == 0:
                    displacement[(j + 1) % period] = 0
                elif level == 2:
                    displacement[(j + 2) % period] = 2
            arrivals = Counter((m - d) % period for m, d in enumerate(displacement))
            raw = [1 + flux[j] - flux[j - 1] for j in range(period)]
            require(raw == [arrivals[j] for j in range(period)])
            require(sum(periodic_carry(flux, j) for j in range(period)) == right + a + 2)
            laws.append(periodic_words(tuple(zip(displacement, flux, raw)), width))
            increment_laws.append([
                Counter(flux[(j + h) % period] - flux[j] for j in range(period))
                for h in range(period)
            ])
        require(laws[0] == laws[1])
        require(increment_laws[0] == increment_laws[1])
    print("Opposite carry signs with matching joint flux and block-sum data passed.")


def de_bruijn(order):
    modulus = (1 << (order - 1)) - 1
    exits = Counter()
    stack = [(0, 0)]
    circuit = []
    while stack:
        node, incoming = stack[-1]
        if exits[node] < 2:
            bit = exits[node]
            exits[node] += 1
            stack.append(((2 * node + bit) & modulus, bit))
        else:
            circuit.append(incoming)
            stack.pop()
    return tuple(reversed(circuit[:-1]))


def packed_residues(flux):
    raw = digit = 0
    for a, b in zip(flux, flux[1:]):
        raw = 2 * raw + 1 + b - a
        digit = 2 * digit + a
    modulus = 1 << (len(flux) - 1)
    require(digit == (raw + 1 - flux[-1]) % modulus)
    return raw % modulus, digit


def collision(counts):
    return F(sum(n * n for n in counts.values()), sum(counts.values())**2)


def check_polynomial_flux():
    for p in (5, 7):
        for degree in range(1, 4):
            number_of_sites = degree + 1
            sites = tuple(i + 2 * p * (1 if i % 2 == 0 else -1)
                          for i in range(number_of_sites))
            predicted = 1
            for j in range(number_of_sites):
                for i in range(j):
                    predicted *= sites[j] - sites[i]
            determinant = 0
            for assignment in permutations(range(number_of_sites)):
                term = 1
                for j, exponent in enumerate(assignment):
                    term *= sites[j]**exponent
                inversions = sum(assignment[i] > assignment[j] for j in range(number_of_sites)
                                 for i in range(j))
                determinant += -term if inversions % 2 else term
            require(determinant == predicted and determinant % p != 0)
            coefficients = tuple(product(range(p), repeat=number_of_sites))
            evaluations = Counter(tuple(polynomial_value(c, x) % p for x in sites)
                                  for c in coefficients)
            require(len(evaluations) == p**number_of_sites and set(evaluations.values()) == {1})
            shifted = {tuple(polynomial_value(c, x + 1) % p for x in sites) for c in coefficients}
            require(shifted == set(evaluations))


def check_collision_barrier():
    check_polynomial_flux()
    for width in range(1, 8):
        order = width + 2
        cycle = de_bruijn(order)
        require(len(cycle) == 1 << order)
        require(periodic_words(cycle, order) == Counter(product((0, 1), repeat=order)))
        for w in (width, order, order + 3):
            for samples in (periodic_words(cycle, w + 1), Counter(product((0, 1), repeat=w + 1))):
                residues = Counter()
                digits = Counter()
                for flux, count in samples.items():
                    residue, digit = packed_residues(flux)
                    residues[residue] += count
                    digits[digit] += count
                jr, jd = collision(residues), collision(digits)
                require(jr <= 2 * jd and jd <= 2 * jr)
                if sum(samples.values()) == 1 << (w + 1) and len(samples) == 1 << (w + 1):
                    require(jr == jd == F(1, 1 << w))
                else:
                    require(jd >= F(1, 1 << order))
    print("Polynomial flux evaluations and de Bruijn and fair-bit collision slices passed.")


def audit_arithmetic():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Div), "True division is forbidden.")
        if isinstance(node, ast.Constant):
            require(isinstance(node.value, (int, str, type(None))), "Inexact literal.")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec"}, "Inexact operation.")


def main():
    audit_arithmetic()
    check_bank()
    check_deadline()
    check_factorials()
    divisors, omega, squarefree = arithmetic_tables(720)
    check_actual_flux(divisors, omega, squarefree)
    check_flux_barrier()
    check_ordinary_bound()
    check_signed_stretches(divisors, omega, squarefree)
    check_collision_barrier()
    print("Phase 45 F/G exact replay passed.")


if __name__ == "__main__":
    main()
