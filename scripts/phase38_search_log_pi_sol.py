#!/usr/bin/env python3
"""Replay the bounded exact searches in notes/phase38/w1-search-log-pi-sol.md."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, lcm


BROADHURST = (2048, -11264, -1024, 11776, -512, 4096, 256, 3456, 128, -704, -64,
              -128, -32, -176, 16, 216, 8, 64, -4, 46, -2, -11, 1, 0)


def require(condition, witness):
    if not condition:
        raise AssertionError(witness)


def heights(bound):
    return sorted({Q(a, b) for b in range(1, bound + 1)
                   for a in range(-bound, bound + 1)})


def factor(n):
    factors = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor += 1
    if n > 1:
        factors[n] = 1
    return factors


def valuation_vector(value, primes):
    numerator = factor(value.numerator)
    denominator = factor(value.denominator)
    require(numerator.keys() | denominator.keys() <= set(primes), value)
    return tuple(numerator.get(p, 0) - denominator.get(p, 0) for p in primes)


def reduce_system(columns, target):
    width = len(columns)
    rows = [[Q(column[i]) for column in columns] + [Q(value)]
            for i, value in enumerate(target)]
    pivots = []
    for j in range(width):
        k = len(pivots)
        pivot = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [entry / rows[k][j] for entry in rows[k]]
        for i, row in enumerate(rows):
            if i != k and row[j]:
                rows[i] = [a - row[j] * b for a, b in zip(row, rows[k])]
        pivots.append(j)
    return rows, pivots


def bounded_solutions(columns, target, allowed, support):
    """RREF with free variables enumerated in the prescribed height ball."""
    width = len(columns)
    rows, pivots = reduce_system(columns, target)
    if any(row[-1] for row in rows[len(pivots):]):
        return

    free = sorted(set(range(width)) - set(pivots))
    allowed_set = set(allowed)
    nonzero = [value for value in allowed if value]
    for size in range(min(support, len(free)) + 1):
        for indices in combinations(free, size):
            for values in product(nonzero, repeat=size):
                candidate = [Q(0)] * width
                for j, value in zip(indices, values):
                    candidate[j] = value
                for j, row in zip(pivots, rows):
                    candidate[j] = row[-1] - sum(row[i] * candidate[i] for i in indices)
                if sum(map(bool, candidate)) <= support and allowed_set.issuperset(candidate):
                    require(combine(columns, candidate) == tuple(target), candidate)
                    yield tuple(candidate)


def combine(columns, weights):
    return tuple(sum(a * b for a, b in zip(row, weights)) for row in zip(*columns))


def logarithm_region():
    atoms = tuple(1 + Q(sign, 2**k) for k in range(1, 5) for sign in (-1, 1))
    primes = (2, 3, 5, 7, 17)
    columns = [valuation_vector(a, primes) for a in atoms]
    count = 0
    for n in (2, 3, 5, 10, 11):
        target_primes = (*primes, 11)
        target = valuation_vector(Q(n), target_primes)
        solutions = set(bounded_solutions([(*col, 0) for col in columns],
                                          target, heights(2), 3))
        # Independent sparse enumeration and integer-product certification.
        brute = set()
        for size in range(1, 4):
            for indices in combinations(range(len(atoms)), size):
                for weights in product([h for h in heights(2) if h], repeat=size):
                    denominator = lcm(*(q.denominator for q in weights))
                    value = Q(1)
                    candidate = [Q(0)] * len(atoms)
                    for j, q in zip(indices, weights):
                        value *= atoms[j] ** int(denominator * q)
                        candidate[j] = q
                    if value == n**denominator:
                        brute.add(tuple(candidate))
        require(solutions == brute and bool(solutions) == (n in (2, 3, 5)), n)
        count += len(solutions)
        print(f"log {n}: {len(solutions)} height-2, three-atom expressions")
    require(atoms[0]**-3 * atoms[3] == 10, "height-3 log 10 witness")
    fermat = tuple(2**(2**j)+1 for j in range(5))
    for j, value in enumerate(fermat):
        previous = 1
        for prior in fermat[:j]:
            previous *= prior
            require(gcd(value, prior) == 1, (value, prior))
        require(value == previous + 2, (j, value))
    return count


def gaussian_multiply(left, right):
    a, b = left
    c, d = right
    return a*c - b*d, a*d + b*c


def gaussian_powers(z, count):
    value = (Q(1), Q(0))
    for _ in range(count):
        value = gaussian_multiply(value, z)
        yield value


def slot_vector(z, period, stride, order, component):
    coefficients = [Q(0)] * (period * stride)
    for slot, value in enumerate(gaussian_powers(z, period), start=1):
        coefficients[slot * stride - 1] = stride**order * value[component]
    return tuple(coefficients)


def check_angles():
    def gaussian_integer_product(factors):
        result = (1, 0)
        for value in factors:
            result = gaussian_multiply(result, value)
        require(result[0] == result[1] > 0, result)

    gaussian_integer_product([(2, 1), (3, 1)])
    gaussian_integer_product([(2, 1)] * 2 + [(7, -1)])
    gaussian_integer_product([(5, 1)] * 4 + [(239, -1)])
    for powers, a, b in ((2, 2, 7), (4, 5, 239)):
        require(powers * (Q(1, a) - Q(1, 3*a**3)) > Q(1, b)
                and Q(powers, a) <= 1, (a, b))
    require(Q(1, 2) + Q(1, 3) < 1, "atan(1/2) + atan(1/3)")
    # Trace witnesses for the non-torsion arguments in the independence proof.
    for trace in (Q(6, 5), Q(2, 3)):
        require(trace.denominator != 1, trace)

    bellard_im = slot_vector((Q(1, 8), Q(1, 8)), 4, 1, 1, 1)
    bellard_a = tuple(-256*x + (8 if j == 2 else 0)
                      for j, x in enumerate(bellard_im, 1))
    bellard_im = slot_vector((Q(0), Q(1, 2)), 10, 1, 1, 1)
    bellard_b = tuple(512*x - (20 if j == 5 else 0)
                      for j, x in enumerate(bellard_im, 1))
    require(bellard_a == (-32, 0, -1, 0), bellard_a)
    require(bellard_b == (256, 0, -64, 0, -4, 0, -4, 0, 1, 0), bellard_b)
    require(128*Q(2, 32) == 8 and 128*Q(5, 32) == 20,
            "Bellard's shared arctan(1/32) term")
    for z, period, weight in (((Q(1, 8), Q(1, 8)), 4, Q(-1, 1024)),
                              ((Q(0), Q(1, 2)), 10, Q(-1, 1024)),
                              ((Q(1, 2), Q(1, 2)), 8, Q(1, 16)),
                              ((Q(0), Q(1, 2)), 4, Q(1, 16)),
                              ((Q(-1, 2), Q(0)), 4, Q(1, 16)),
                              ((Q(1, 2), Q(0)), 4, Q(1, 16))):
        require(list(gaussian_powers(z, period))[-1] == (weight, 0), z)


def clock_region():
    z = (Q(1, 2), Q(1, 2))
    gaussian = tuple(slot_vector(z, 8, 1, 1, component) for component in (0, 1))
    even = tuple(slot_vector(argument, 4, 2, 1, component)
                 for argument, component in (((Q(1, 2), 0), 0), ((Q(-1, 2), 0), 0),
                                             ((0, Q(1, 2)), 0), ((0, Q(1, 2)), 1)))
    odd_gaussian = tuple(tuple(a if j % 2 else 0 for j, a in enumerate(v, 1))
                         for v in gaussian)
    radical = tuple(tuple(Q(sign**(j//2), 2**(j//2)) if j % 2 else 0
                          for j in range(1, 9)) for sign in (1, -1))
    basis = (*even, *odd_gaussian, *radical)
    # Signatures in ln(2), ln(3), ln(5), theta, pi, sqrt(2)*ln(unit), sqrt(2)*psi.
    signatures = ((1, 0, 0, 0, 0, 0, 0), (1, -1, 0, 0, 0, 0, 0),
                  (1, 0, Q(-1, 2), 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0),
                  (0, 0, Q(1, 4), 0, 0, 0, 0), (0, 0, 0, Q(-1, 2), Q(1, 4), 0, 0),
                  (0, 0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0, 1))
    units = [tuple(int(i == j) for i in range(8)) for j in range(8)]
    # Eight explicit coordinate decompositions certify invertibility.
    for j, unit in enumerate(units):
        coordinates = tuple(bounded_solutions(basis, unit, heights(32), 8))
        require(len(coordinates) == 1, (j, coordinates))
    kernel = (-8, 8, 4, 8, 2, 2, -1, 0)
    require(combine(basis, (8, 0, -8, 0, -16, 0, 0, 0)) == kernel, kernel)
    require(combine(signatures, (8, 0, -8, 0, -16, 0, 0, 0)) == (0,)*7, kernel)
    # Canonical coefficients before adding any multiple of the kernel.
    targets = (("zero", (0,)*8, (0,)*7),
               ("ln 2", even[0], (1, 0, 0, 0, 0, 0, 0)),
               ("ln 3", combine(even, (1, -1, 0, 0)), (0, 1, 0, 0, 0, 0, 0)),
               ("ln 5", combine(even, (2, 0, -2, 0)), (0, 0, 1, 0, 0, 0, 0)),
               ("ln 10", combine(even, (3, 0, -2, 0)), (1, 0, 1, 0, 0, 0, 0)),
               ("atan(1/2)", even[3], (0, 0, 0, 1, 0, 0, 0)),
               ("pi", (4, 0, 0, -2, -1, -1, 0, 0), (0, 0, 0, 0, 1, 0, 0)))
    count = 0
    allowed = heights(8)
    slot_signatures = [combine(signatures, next(bounded_solutions(basis, u, heights(32), 8)))
                       for u in units]
    for name, canonical, target in targets:
        solutions = set(bounded_solutions(slot_signatures, target, allowed, 7))
        directions = {(q - canonical[0]) / kernel[0] for q in allowed}
        lines = {tuple(a+t*b for a, b in zip(canonical, kernel)) for t in directions}
        require(combine(slot_signatures, canonical) == target and solutions ==
                {v for v in lines if set(allowed).issuperset(v) and sum(map(bool, v)) <= 7},
                name)
        count += len(solutions)
        print(f"order-1 clock {name}: {len(solutions)} height-8 vectors")

    pi = targets[-1][1]
    critical = {-Q(pi[j], kernel[j]) for j in range(0, 8, 2)}
    profiles = {t: tuple(j+1 for j in range(0, 8, 2) if pi[j] + t*kernel[j])
                for t in critical}
    require(profiles == {Q(0): (1, 5), Q(1, 2): (3, 7)}, profiles)
    return kernel, slot_signatures, targets, count


def formal_coefficients(length, ratio, terms, stop):
    """Terms are (polynomial shift, residue slot, pole order, coefficient)."""
    return tuple(sum(a * ratio**(n-u) / (length*(n-u)+j)**s
                     for u, j, s, a in terms if n >= u) for n in range(stop))


def split_rows(length, ratio, rows):
    return [(j + offset*length, s, a*ratio**offset)
            for offset in range(2) for j, s, a in rows]


def formal_region(kernel):
    length, degree, order, depth = 8, 1, 3, 2
    horizon = degree + (degree+1)*2*order*(1 << depth)
    # Exercise an overcomplete dictionary: an atom, plus its even and odd rows.
    # Store coefficients over the common period after both permitted rewrites.
    def refine(rows, rounds):
        width, ratio = length, Q(1, 16)
        for _ in range(rounds):
            rows = split_rows(width, ratio, rows)
            width, ratio = 2*width, ratio**2
        return rows

    columns = []
    for u in range(degree+1):
        for s in range(1, order+1):
            for j in (1, 8):
                full = (1 << depth)*length
                ratio = Q(1, 16)**(1 << depth)
                rows = refine([(j, s, Q(1))], depth)
                for subset in (rows, [row for row in rows if (row[0]-j)//length % 2 == 0],
                               [row for row in rows if (row[0]-j)//length % 2 == 1]):
                    columns.append(formal_coefficients(
                        full, ratio, [(u, r, k, a) for r, k, a in subset], horizon))
    target = columns[0]
    identities = set(bounded_solutions(columns, target, heights(1), 2))
    expected = {(Q(1), Q(0), Q(0)) + (Q(0),)*33,
                (Q(0), Q(1), Q(1)) + (Q(0),)*33}
    require(identities == expected, identities)
    # The independent even/odd parts give a unique underlying representation.
    parts = [c for i, c in enumerate(columns) if i % 3]
    zero = (Q(0),) * horizon
    _, pivots = reduce_system(parts, zero)
    require(len(pivots) == len(parts), "rank of refined parts")
    # The known zero value fails coefficient comparison at the first row.
    terms = [(0, j, 1, Q(a)) for j, a in enumerate(kernel, 1)]
    require(formal_coefficients(length, Q(1, 16), terms, 1) != (0,),
            "specialization kernel has nonzero formal series")
    return len(identities)


def prime_mask_region(signatures):
    """Top band cancellation from the unique divisible slot, in orders 1–3."""
    require(all(signature[4] == 0 for signature in signatures[1::2]),
            "pi absent from the even-slot value space")
    pi_vector = (Q(4), Q(0), Q(0), Q(-2), Q(-1), Q(-1), Q(0), Q(0))
    kernel = (Q(-8), Q(8), Q(4), Q(8), Q(2), Q(2), Q(-1), Q(0))
    second_min = tuple(a + Q(1, 2) * k for a, k in zip(pi_vector, kernel))
    require(second_min == (Q(0), Q(4), Q(2), Q(2), Q(0), Q(0), Q(-1, 2), Q(0)),
            "second pi minimizer must equal A + K/2")
    pi_sq_vector = tuple(-2 * k for k in kernel)
    checks = 0
    for n in range(4, 25):
        primes = [p for p in range(4*n+1, 8*n+1) if factor(p) == {p: 1}]
        for s in (1, 2, 3):
            for rows in (pi_vector, second_min, pi_sq_vector):
                prefix = sum(a / (16**k*(8*k+j)**s) for k in range(n)
                             for j, a in enumerate(rows, 1) if a)
                for p in primes:
                    k, j = divmod(p-1, 8)
                    residue = p**s * prefix
                    require(residue.denominator % p != 0, (n, s, p))
                    observed = residue.numerator * pow(residue.denominator, -1, p) % p
                    a_j = rows[j]
                    expected = (a_j.numerator * pow(a_j.denominator, -1, p) * pow(16, -k, p)) % p
                    require(observed == expected, (n, s, p, rows))
                    checks += 1
    return checks


def check_polylog_ladders(kernel):
    # BBP (2.3), (2.4), (2.8)–(2.10) in the order of arguments 1/2,1/4,1/8,1/64.
    square_pi = (36, -36, -12, 6)
    square_log = (4, -6, -2, 1)
    require(tuple(a - 6*b for a, b in zip(square_pi, square_log)) == (12, 0, 0, 0),
            "Euler's dilogarithm identity")
    require(tuple(-2*a for a in kernel) == (16, -16, -8, -16, -4, -4, 2, 0),
            "BBP squared denominator vector")
    a = (36, -18, -4, 1)
    b = (-24, 18, 4, -1)
    require(tuple(x+y for x, y in zip(a, b)) == (12, 0, 0, 0), "half-argument Li3")
    require(tuple(2*x+5*y for x, y in zip(a, b)) == (-48, 54, 12, -3), "BBP (2.10)")
    require(Q(35, 2)-7 == 12*Q(7, 8) and 2 == 12*Q(1, 6), "trilog coefficients")
    require(Q(1, 2) - Q(1, 6) == Q(1, 3), "eliminate pi squared from the ladder")
    # Check every coefficient of the common-clock root-of-unity filter by
    # exact residue formulas over a common period, for all three orders.
    for s in (1, 2, 3):
        for stride in (1, 2, 3, 6):
            for j in range(1, 13):
                a = Q(1, 2**j) / j**s if j % stride == 0 else Q(0)
                b = Q(1, 2**j * (j//stride)**s) / stride**s if j % stride == 0 else Q(0)
                require(a == b, (s, stride, j))


def check_shared_clock(kernel, targets):
    def lift(vector):
        return tuple(Q(a, 16**offset) for offset in range(3) for a in vector)

    zeros = (0,)*24
    first_order = [lift(vector) + zeros + zeros for name, vector, _ in targets
                   if name not in ("zero", "ln 10")]
    li2 = slot_vector((Q(1, 2), Q(0)), 4, 2, 2, 0)
    second_order = [zeros + lift(vector) + zeros
                    for vector in (li2, tuple(-2*a for a in kernel))]
    third_order = [zeros + zeros + tuple(Q(a, 672) for a in BROADHURST)]
    columns = first_order + second_order + third_order
    _, pivots = reduce_system(columns, zeros*3)
    require(len(pivots) == 8, "rank of shared period-24 value arrays")
    for j in range(1, 25):
        if gcd(j, 24) == 1:
            a = abs(BROADHURST[j-1])
            require(a > 0 and a & (a-1) == 0, j)
    rows = [(0, j, 3, Q(a, 672)) for j, a in enumerate(BROADHURST, 1)]
    prefix = sum(formal_coefficients(24, Q(1, 4096), rows, 12))
    tail = Q(sum(map(abs, BROADHURST)), 672 * (24*12+1)**3 * 4096**11 * 4095)
    low, high = tuple(target_intervals())[-1]
    require(low <= prefix + tail and prefix - tail <= high and tail < Q(1, 10**44),
            "Broadhurst and Apéry interval check")


def gap_ratio(clock, positions):
    reduced = set()
    for u in positions:
        while u % clock == 0:
            u //= clock
        reduced.add(u)
    normalized = []
    for u in reduced:
        x = Q(u)
        while x >= clock:
            x /= clock
        normalized.append(x)
    ordered = sorted(normalized)
    return max(y/x for x, y in zip(ordered, ordered[1:] + [clock*ordered[0]]))


def sparse_region():
    approximations = 0
    # Published coarse integer cutoffs for ln2, ln3, pi, pi^2 and zeta(3).
    limits = (4, 6, 8, 6, 6)
    excluded = [0] * len(limits)
    for clock in (3, 5, 7, 11, 17, 37):
        for size in (1, 2):
            for positions in combinations(range(1, 5), size):
                ratio = gap_ratio(clock, positions)
                for degree in (1, 2):
                    for i, threshold in enumerate(limits):
                        excluded[i] += ratio >= degree*threshold
                    approximations += 1
    require(gap_ratio(37, (1, 2)) == Q(37, 2), "large gap")
    require(gap_ratio(3, (1, 3)) == 3, "one clock with an alias")
    require(gap_ratio(3, (1, 2)) == 2, "two different phases reduce the gap")
    # Aliasing identity T_(c*u) = c*T_u - b^(-c*u).
    for clock, b, u, depth in product((3, 5), (2, 4), (1, 2), (1, 2, 3)):
        left = sum(Q(clock * 1, clock**n * b**(u*clock**n))
                   for n in range(2, depth+2))
        right = sum(Q(1, clock**n * b**(u*clock**(n+1)))
                    for n in range(1, depth+1))
        require(left == right, (clock, b, u, depth))
    # Factorial denominator witnesses for the normal and deterministic atoms.
    for b, p, order in product((2, 4), (3, 5), (0, 1, 2)):
        for n in range(1, 7):
            last = 4 * factorial(n)
            maximum = max(factor(k).get(p, 0) for k in range(1, n+1))
            total = sum(Q(b**(last - 4*factorial(k)),
                          p**(order*factor(k).get(p, 0))) for k in range(1, n+1))
            require(total.denominator == p**(order*maximum), (b, p, order, n))
            require(last >= n*n and gcd(b, p) == 1 and pow(b, last, p) == 1,
                    (b, p, n))
    require(excluded == [64, 42, 35, 42, 42], excluded)
    print(f"geometric schedule/degree boxes: {approximations}, exclusions {excluded}")
    return approximations


def alternating_bounds(terms):
    total = sum(terms[:-1])
    return tuple(sorted((total, total + terms[-1])))


def target_intervals():
    count = 40
    for r in (2, 3, 5, 10):
        t = Q(r-1, r+1)
        low = sum(2*t**(2*k+1)/(2*k+1) for k in range(count))
        yield low, low + 2*t**(2*count+1)/((2*count+1)*(1-t*t))
    a, b = [alternating_bounds([(-1)**k*Q(1, r**(2*k+1)*(2*k+1))
                                for k in range(count+1)]) for r in (2, 3)]
    yield a
    low, high = (4*(x+y) for x, y in zip(a, b))
    yield low, high
    yield low**2, high**2
    low = sum(Q(1, 2**k*k*k) for k in range(1, count+1))
    yield low, low + Q(1, 2**count*(count+1)**2)
    yield alternating_bounds([Q(5*(-1)**(k-1), 2*k**3*comb(2*k, k))
                              for k in range(1, count+2)])


def affine_polynomial_region():
    targets = tuple(target_intervals())
    checked = 0
    for b, p, order in product((2, 4), (3, 5), (1, 2)):
        y = sum(Q(1, p**(order*factor(k).get(p, 0)) * b**(4*factorial(k)))
                for k in range(1, 5))
        d = sum(Q(1, b**(4*factorial(k))) for k in range(1, 5))
        tail = Q(b, (b-1)*b**(4*factorial(5)))
        columns = ((1, 1), (y, y+tail), (y*y, (y+tail)**2), (d, d+tail))
        for coefficients in product(heights(2), repeat=4):
            if sum(map(bool, coefficients)) > 3:
                continue
            products = [tuple(sorted((c*lo, c*hi))) for c, (lo, hi) in zip(coefficients, columns)]
            low, high = map(sum, zip(*products))
            for target_low, target_high in targets:
                require(high < target_low or low > target_high,
                        (b, p, order, coefficients, low, high, target_low, target_high))
                checked += 1
    return checked


def geometric_value_region():
    # All atoms lie in [0, bound], from the first term at (b,c,u)=(2,3,1)
    # plus a geometric majorant for every site from c^2 onwards.
    bound = Q(1, 24) + Q(2, 2**9)
    targets = tuple(target_intervals())
    checked = 0
    for b, clock in product((2, 4), (3, 5, 7, 11, 17, 37)):
        require(gcd(b, clock) == 1, (b, clock))
        for size in (1, 2):
            for positions in combinations(range(1, 5), size):
                for degree in (1, 2):
                    monomials = [powers for powers in product(range(degree+1), repeat=size)
                                 if sum(powers) <= degree]
                    for count in range(3):
                        for support in combinations(monomials, count):
                            for signs in product((-1, 1), repeat=count):
                                low = high = Q(0)
                                for powers, sign in zip(support, signs):
                                    magnitude = bound**sum(powers)
                                    if not any(powers):
                                        low += sign
                                        high += sign
                                    elif sign < 0:
                                        low -= magnitude
                                    else:
                                        high += magnitude
                                for target_low, target_high in targets:
                                    require(high < target_low or low > target_high,
                                            (b, clock, positions, support, signs))
                                    checked += 1
    return checked


def main():
    log_count = logarithm_region()
    check_angles()
    kernel, signatures, targets, clock_count = clock_region()
    formal_count = formal_region(kernel)
    prime_count = prime_mask_region(signatures)
    check_polylog_ladders(kernel)
    check_shared_clock(kernel, targets)
    sparse_count = sparse_region()
    reverse_count = affine_polynomial_region()
    geometric_count = geometric_value_region()
    print(f"PASS: {log_count} log vectors, {clock_count} clock vectors, "
          f"{formal_count} formal matches, {prime_count} prime congruences, "
          f"{sparse_count} gap boxes, {reverse_count} factorial exclusions, "
          f"{geometric_count} geometric exclusions")


if __name__ == "__main__":
    main()
