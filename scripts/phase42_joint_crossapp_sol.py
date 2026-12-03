"""Exact finite certificates for Phase 42 Tracks G and H."""

import ast
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from pathlib import Path


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    banned_names = {"float", "complex", "math", "cmath", "eval", "exec"}
    allowed_imports = {"ast", "fractions", "functools", "itertools", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Name):
            assert node.id not in banned_names
        if isinstance(node, ast.Attribute):
            assert node.attr not in banned_names
        if isinstance(node, ast.Import):
            assert all(alias.name in allowed_imports for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in allowed_imports
    print("AST audit: zero floating-point or complex literals, true divisions, or forbidden calls")


def valuation(value, prime):
    assert value
    if prime == 2:
        return (value & -value).bit_length() - 1
    depth = 0
    while value % prime == 0:
        value //= prime
        depth += 1
    return depth


def binomial(n, k):
    value = 1
    for j in range(1, min(k, n - k) + 1):
        value = value * (n - j + 1) // j
    return value


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def matrix_rank(rows):
    basis = {}
    for row in rows:
        row = list(map(Fraction, row))
        for pivot, coefficient in enumerate(row):
            if not coefficient:
                continue
            if pivot not in basis:
                basis[pivot] = [entry * Fraction(1, coefficient) for entry in row]
                break
            row = [entry - coefficient * old for entry, old in zip(row, basis[pivot])]
    return len(basis)


def last_event(seed, prime, cut):
    while seed * prime <= cut:
        seed *= prime
    return seed


def prime_five_moment(cut):
    return Fraction(28, last_event(28, 5, cut)) - Fraction(32, last_event(32, 5, cut))


def check_joint_mask_flow():
    first_exponent, last_exponent = 8, 25
    first_cut, stop = 32, 5 ** (last_exponent + 1)
    events = {first_cut, stop}
    for seed in (28, 32):
        event = seed
        while event < stop:
            if event >= first_cut:
                events.add(event)
            event *= 5
    cuts = sorted(events)
    intervals = [(left, right) for left, right in zip(cuts, cuts[1:])
                 if prime_five_moment(left)]
    assert intervals == [(28 * 5 ** j, 32 * 5 ** j) for j in range(1, last_exponent - 1)]

    # Restore the geometric past of the first complete shell [125, 625).
    shell_mass = sum(right - left for left, right in intervals if 125 <= left < 625)
    earlier_mass = Fraction(shell_mass, 5 - 1)
    for exponent in range(first_exponent, last_exponent + 1):
        start, end = 5 ** exponent, 5 ** (exponent + 1)
        # Between these cuts the prefix mass is affine, so its ratio to the
        # cutoff is monotone (or constant).
        vertices = [start, *(cut for cut in cuts if start < cut < end), end]
        finite, periodic = [], []
        for cut in vertices:
            mass = sum(max(0, min(cut, right) - left) for left, right in intervals)
            finite.append(Fraction(mass, cut))
            periodic.append((mass + earlier_mass) * Fraction(1, cut))
        scale = 5 ** (exponent - 2)
        assert (min(finite), max(finite)) == (
            Fraction(scale - 5, 28 * scale), Fraction(5 * scale - 5, 32 * scale))
        assert (min(periodic), max(periodic)) == (Fraction(1, 28), Fraction(5, 32))
    shells = last_exponent - first_exponent + 1
    print(f"Joint mask flow: {shells} shells, exact limiting endpoints 1/28 and 5/32")


def check_joint_cells():
    cases = 0
    for u, v in product(range(2, 6), range(32, 160)):
        c1, c2 = (last_event(m, 3, u) for m in (1, 2))
        extra = prime_five_moment(v)
        first, second = Fraction(-1, c1), Fraction(1, c2)
        rows = ((first, second, first + second, 0),
                (0, 0, 0, Fraction(-1, c1)),
                (0, 0, 0, Fraction(-1, c1 ** 2)),
                (extra, extra, extra, 0))
        for size in range(4):
            for subset in combinations(range(3), size):
                for fourth in ((), (3,)):
                    columns = subset + fourth
                    projected = [[row[i] for i in columns] for row in rows]
                    assert matrix_rank(projected) == bool(subset) + bool(fourth) + (
                        bool(extra) * (len(subset) >= 2))
                    cases += 1
    print(f"Joint cells: {cases} projected rank checks")
    check_joint_mask_flow()


def reciprocal_quadruple(n):
    u, v, w, z = (12 * n + j for j in (1, 7, 13, 25))
    q = u * v * w * z
    divisors = (u * u * w * z, v * v * w * z, u * v * w * w, u * v * z * z)
    return tuple((q + d) // 2 for d in divisors)


def check_resets():
    for n in range(1, 31):
        seeds = reciprocal_quadruple(n)
        assert len(set(seeds)) == 4 and all(m % 3 == 1 for m in seeds)
        assert tuple(m % 2 for m in seeds) == (0, 0, 1, 1)
        terms = [Fraction((-1) ** m, m) for m in seeds]
        assert sum(terms) == 0
        assert all(sum(subset) for size in range(1, len(terms))
                   for subset in combinations(terms, size))
        common = 1
        for m in seeds:
            common = common * m // gcd(common, m)
        for depth in range(5):
            power = 3 ** depth
            modulus = 3 * power
            prefix_layer = sum(common // m * pow(2, (max(seeds) - m) * power, modulus)
                               for m in seeds)
            assert prefix_layer % modulus == 0
    print("Positive resets: 30 unweighted reciprocal quadruples, five scales each")


def odd_row(nodes, n):
    j = (n - 1) // 2
    return sum(Fraction(weight, n) * ratio ** j for weight, ratio in nodes)


def fraction_mod(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def is_prime(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return n >= 2


def primes_below(limit):
    return (n for n in range(2, limit) if is_prime(n))


def check_quadratic_rows():
    cases = 0
    rows = (
        (-1, ((-17, Fraction(-1, 4)), (12, Fraction(-1, 9)), (5, Fraction(-1, 49)))),
        (3, ((Fraction(22, 3), Fraction(1, 3)), (-4, Fraction(3, 25)),
             (Fraction(-10, 3), Fraction(1, 12)))),
    )
    for radicand, nodes in rows:
        assert odd_row(nodes, 1) == 0
        for cut in range(3, 200, 2):
            assert sum(odd_row(nodes, n) for n in range(1, cut + 1, 2)) > 0
        for p in primes_below(100):
            if p in (2, 3, 5, 7):
                continue
            symbol = pow(radicand, (p - 1) // 2, p)
            for h in range(1, min(p, 15), 2):
                native = sum(p * odd_row(nodes, p * n) for n in range(1, h + 1, 2))
                small = sum(odd_row(nodes, n) for n in range(1, h + 1, 2))
                assert fraction_mod(native, p) == symbol * fraction_mod(small, p) % p
                cases += 1
    first, second = (nodes for _, nodes in rows)
    cut = 42 ** 2 + 1
    prefix = sum(odd_row(first, n) for n in range(1, cut + 1, 2))
    assert tuple(valuation(prefix.denominator, p) for p in (2, 3, 7)) == (
        cut - 1, cut - 2, cut - 1)
    j = 30 ** 2
    prefix = sum(odd_row(second, n) for n in range(1, 2 * j + 2, 2))
    assert tuple(valuation(prefix.denominator, p) for p in (2, 3, 5)) == (
        2 * j - 1, j, 2 * j)
    print(f"Quadratic rows: {cases} polar residues and six full-height checks")


def pade_denominator(n, x):
    previous, current = 1, 2 - x
    if n == 0:
        return previous
    for j in range(1, n):
        previous, current = current, 2 * (2 * j + 1) * current + x * x * previous
    return current


def check_pade():
    orbit = tuple((pade_denominator(n, 2) >> n) % 4 for n in range(14))
    assert orbit == (1, 0, 1, 1, 0, 1, 3, 0, 3, 3, 0, 3, 1, 0)
    cases = 0
    for n in range(2, 72):
        for x in (-1, 1, 2):
            denominator = Fraction(pade_denominator(n, -x), pade_denominator(n, x)).denominator
            assert (denominator % 2 != 0) == (x != 2 or n % 3 != 1)
            for p in primes_below(40):
                if p == 2:
                    continue
                r = n % p
                s = min(r, p - 1 - r)
                assert (denominator % p != 0) == (pade_denominator(s, x) % p != 0)
                cases += 1
    print(f"Padé: {cases} odd-prime coprimality checks and the binary mod-12 orbit")


@cache
def local_term(p, q, j, precision):
    modulus = p ** precision
    phi = modulus - modulus // p
    return pow(q, -j, modulus) * pow(2, -pow(q, j, phi), modulus) % modulus


@cache
def block_differences(p, q, stride, precision):
    modulus = p ** precision
    values = [sum(local_term(p, q, stride * z + j, precision)
                  for j in range(1, stride + 1)) % modulus for z in range(precision - 1)]
    coefficients = []
    while values:
        coefficients.append(values[0])
        assert values[0] % p ** len(coefficients) == 0
        values = [(v - u) % modulus for u, v in zip(values, values[1:])]
    return coefficients


def local_loss(p, q, stride, a, d, z, precision):
    index = a + stride * z
    initial = sum(c * binomial(z, j) for j, c in
                  enumerate(block_differences(p, q, stride, precision), 1) if j <= z)
    middle = sum(local_term(p, q, j, precision) for j in range(index - a + 1, index))
    return (initial + p * middle + p ** d * local_term(p, q, index, precision)) % p ** precision


def local_root(p, q, stride, a, d, depth):
    z = 0
    for precision in range(2, depth + 1):
        place = p ** (precision - 2)
        roots = [z + j * place for j in range(p)
                 if local_loss(p, q, stride, a, d, z + j * place, precision) == 0]
        assert len(roots) == 1
        z = roots[0]
    return a + stride * z


def power_floor(n, base):
    exponent = 0
    while n >= base:
        n //= base
        exponent += 1
    return exponent


def check_comparable_shells():
    eta, delta = Fraction(1, 10 ** 45), Fraction(1, 10 ** 46)
    a_max = power_floor(eta.denominator, 5) + 1
    d_max = power_floor(eta.denominator, 3) + 1
    offset3 = power_floor(delta.denominator, 5) + 2
    offset5 = power_floor(delta.denominator, 3) + 2
    h, k = 23, 19
    mod3, mod5 = 2 * 3 ** (h - 1), 4 * 5 ** (k - 1)
    assert mod3 > 2 * offset3 and mod5 > 2 * offset5
    roots = sorted((local_root(3, 5, 2, a, d, h) % mod3,
                    local_root(5, 3, 4, d, a, k) % mod5)
                   for a in range(1, a_max + 1) for d in range(1, d_max + 1))
    count = len(roots)
    extended = roots + [(x + mod3, y) for x, y in roots]
    close = 0
    for i, (x, y) in enumerate(roots):
        for j in range(i + 1, i + count):
            u, v = extended[j]
            if u - x > offset3:
                break
            close += 1
            gap = (y - v) % mod5
            assert min(gap, mod5 - gap) > offset5, (i, j, x, y, u, v)
    slack = Fraction(11, 4) * eta + delta
    assert slack == Fraction(285, 10 ** 47)
    print(f"Mixed shells: {a_max} x {d_max} shapes, offsets {offset3}/{offset5}, "
          f"depths {h}/{k}, {close} near ternary pairs; slack {slack}")


def check_reciprocal_prefixes():
    for k in range(1, 5):
        t = 3 ** k
        b = 1 << t
        old = sum(Fraction(1, 3 ** j * (1 << (3 ** j))) for j in range(1, k + 1))
        u = old * t * b
        assert u.denominator == 1
        v = 3 * u.numerator * b ** 2 + 1
        prefix = old + Fraction(1, 3 * t * b ** 3)
        reciprocal = Fraction(3 * t * b ** 3, v)
        assert prefix * reciprocal == 1 and gcd(v, 6) == 1
        start = reciprocal * b ** 3
        assert start - start.numerator // start.denominator == Fraction(3 * t * b ** 6 % v, v)
        tail_bound = Fraction(2, 9 * t * b ** 9)
        error = reciprocal - Fraction(1, prefix + tail_bound)
        total_shift_error = (b ** 9 - b ** 3) * error
        assert 0 < total_shift_error < Fraction(128, t)
    print("Reciprocal: four exact full-packet starts and shift error enclosures")


def check_cube():
    unit_minima = dict.fromkeys(range(9), 4)
    for residues in product(range(3), repeat=3):
        m = sum(r ** 3 for r in residues) % 9
        unit_minima[m] = min(unit_minima[m], sum(r != 0 for r in residues))
    assert tuple(unit_minima.values()) == (0, 1, 2, 3, 4, 4, 3, 2, 1)
    print("Cube: nine residue floors")


def integer_sqrt(value):
    """Floor square root by integer Newton iteration."""
    upper = 1 << ((value.bit_length() + 1) // 2)
    while upper:
        root = (upper + value // upper) // 2
        if root >= upper:
            return upper
        upper = root
    return 0


def dyadic_weight_bounds(base, numerator, exponent_bits, unit):
    """Enclose unit * base ** (numerator / 2 ** exponent_bits) by integers."""
    lower = base.numerator * unit // base.denominator
    upper = lower + 1
    lo, hi = unit, unit
    for bit in range(exponent_bits - 1, -1, -1):
        lower = integer_sqrt(lower * unit)
        upper = integer_sqrt(upper * unit) + 1
        if numerator & (1 << bit):
            lo = lo * lower // unit
            hi = (hi * upper + unit - 1) // unit
    return lo, hi


def check_cap_dimensions():
    """Use the signs of transfer pressure to certify nested dimension gaps."""
    # One invariant interval works for every alphabet contained in {1, ..., 6}.
    max_cap, grid_size, exponent_bits = 6, 128, 8
    unit, exponent_denominator = 1 << 48, 1 << exponent_bits
    left, right = Fraction(1, max_cap + 1), Fraction(max_cap + 1, max_cap + 2)
    step = (right - left) * Fraction(1, grid_size)
    digits = range(1, max_cap + 1)
    branches = {}
    for a in digits:
        branches[a] = []
        for j in range(grid_size + 1):
            x = left + j * step
            image = Fraction(1, a + x)
            position = (image - left) * Fraction(1, step)
            assert 0 <= position <= grid_size
            floor = position.numerator // position.denominator
            ceiling = -(-position.numerator // position.denominator)
            branches[a].append((floor, ceiling, image ** 2))

    @cache
    def transfer_weights(exponent, a):
        return [(i, j, *dyadic_weight_bounds(base, exponent, exponent_bits, unit))
                for i, j, base in branches[a]]

    def dimension_bracket(alphabet):
        if len(alphabet) == 1:
            return Fraction(0), Fraction(0)

        @cache
        def pressure_sign(exponent):
            rows = list(zip(*(transfer_weights(exponent, a) for a in alphabet)))
            lower = upper = [unit] * (grid_size + 1)
            for _ in range(96):
                # Exact iterates are decreasing in x: every word contributes
                # (c*x+d)^(-2s) with c,d positive. Use the right image grid
                # point for a lower bound and the left point for an upper one.
                lower = [sum(lo * lower[j] for _, j, lo, _ in row) // unit
                         for row in rows]
                upper = [(sum(hi * upper[i] for i, _, _, hi in row) + unit - 1) // unit
                         for row in rows]
                if lower[-1] > unit:
                    return 1
                if upper[0] < unit:
                    return -1
            return 0

        bounds = []
        for sign, known, other in ((1, 0, exponent_denominator), (-1, exponent_denominator, 0)):
            while abs(known - other) > 1:
                middle = (known + other) // 2
                if pressure_sign(middle) == sign:
                    known = middle
                else:
                    other = middle
            bounds.append(Fraction(known, exponent_denominator))
        return tuple(bounds)

    brackets = {alphabet: dimension_bracket(alphabet)
                for size in digits for alphabet in combinations(digits, size)}
    cases = 0
    for b, (lower_b, _) in brackets.items():
        for size in range(1, len(b)):
            for a in combinations(b, size):
                gap = lower_b - brackets[a][1]
                assert gap > 0, (a, b, brackets[a], brackets[b])
                for cap in range(max(b), max_cap + 1):
                    factor = 1 + Fraction(len(b) - size, 4 * size * (cap + 1) ** 2)
                    # Compare the published logarithmic bound by exponentiating
                    # both sides and clearing the rational gap's denominator.
                    assert (cap + 1) ** (2 * gap.numerator) >= factor ** gap.denominator
                    cases += 1
    assert cases == 846
    print(f"Cap alphabets: {cases} dimension gaps certified with rational transfer bounds")


def dyadic_mass_functions(degree, modulus):
    """The two digit maps and the terminal evaluation of each live state."""
    binomials = [[1]]
    for _ in range(degree):
        previous = binomials[-1]
        binomials.append([1] + [x + y for x, y in zip(previous, previous[1:])] + [1])

    @cache
    def transition(a, n, digit):
        live, constant = [], 0
        for m in range(n + 1):
            k, j = a - m, 2 * (n - m) + digit
            weight = binomials[a][m] << k
            if j >= k:
                constant += weight * (-1) ** k
            else:
                live.append((k, j, weight))
        return live, constant

    @cache
    def integer_mass(a, n):
        if n == 0:
            return 0
        if n >= a:
            return (-1) ** a
        live, constant = transition(a, n, 0)
        return (constant + sum(w * integer_mass(k, j) for k, j, w in live)) % modulus

    return transition, integer_mass


def mass_partition(degree, precision):
    modulus = 1 << precision
    transition, integer_mass = dyadic_mass_functions(degree, modulus)

    @cache
    def variation_bound(a, n):
        # Phase 17 A1.2, applied to the first power of two at least n+1.
        exponent = n.bit_length()
        orbit_bound = (a - a.bit_count()
                       + sum(max(0, k.bit_length() - exponent) for k in range(1, a + 1))
                       - sum(min(a >> k, (1 << (exponent - k)) - 1)
                             for k in range(1, exponent)))
        return max(a - n, orbit_bound)

    leaves = []
    stack = [({(degree, 1): 1}, 0, 0, 0, 0)]
    while stack:
        row, constant, numerator, depth, ones = stack.pop()
        value = (constant + sum(c * integer_mass(*state) for state, c in row.items())) % modulus
        order = valuation(value, 2) if value else precision
        variation = min((valuation(c, 2) + variation_bound(a, n)
                         for (a, n), c in row.items()),
                        default=precision)
        if order < variation or variation >= precision or ones == degree - 1:
            leaves.append((Fraction(numerator, 1 << depth), depth, order))
            continue
        for digit in (1, 0):
            next_row, next_constant = {}, constant
            for (a, n), coefficient in row.items():
                live, absorbed = transition(a, n, digit)
                next_constant += coefficient * absorbed
                coefficient_order = valuation(coefficient, 2)
                for k, j, weight in live:
                    if k + coefficient_order + variation_bound(k, j) >= precision:
                        continue
                    next_row[k, j] = next_row.get((k, j), 0) + coefficient * weight
            next_row = {state: c % modulus for state, c in next_row.items() if c % modulus}
            stack.append((next_row, next_constant % modulus, 2 * numerator + digit,
                          depth + 1, ones + digit))
    endpoint = Fraction(0)
    for start, depth, _ in leaves:
        assert start == endpoint
        endpoint += Fraction(1, 1 << depth)
    assert endpoint == 1
    return leaves


def check_dyadic_mass():
    degree, precision = 130, 921
    leaves = mass_partition(degree, precision)
    orders = [order for _, _, order in leaves]
    maximum = max(orders)
    first = next(1 + start for start, _, order in leaves if order == maximum)
    assert (len(leaves), min(orders), maximum, first) == (331, 791, 920, Fraction(259, 256))
    print(f"Degree {degree}: {len(leaves)} leaves, losses {min(orders)}..{maximum}, first maximum at {first}")


def check_cyclic_descent():
    degree, p = 4, 178481
    assert is_prime(p)
    states = [(a, n) for a in range(1, degree + 1) for n in range(a)]
    indices = {state: j for j, state in enumerate(states)}
    transition, integer_mass = dyadic_mass_functions(degree, p)
    values = [integer_mass(*state) for state in states] + [1]
    start = tuple(int(state == (degree, 1)) for state in states) + (0,)
    seen, pending = {start}, [start]
    for row in pending:
        assert sum(c * value for c, value in zip(row, values)) % p
        for digit in (0, 1):
            child = [0] * len(states) + [row[-1]]
            for coefficient, (a, n) in zip(row, states):
                if coefficient:
                    live, constant = transition(a, n, digit)
                    child[-1] += coefficient * constant
                    for k, j, weight in live:
                        child[indices[k, j]] += coefficient * weight
            reduced = tuple(coefficient % p for coefficient in child)
            if reduced not in seen:
                seen.add(reduced)
                pending.append(reduced)
    assert len(seen) == 27100
    print(f"Cyclic descent: degree {degree}, prime {p}, {len(seen)} nonzero reachable rows")


if __name__ == "__main__":
    audit_source()
    check_joint_cells()
    check_resets()
    check_quadratic_rows()
    check_pade()
    check_cube()
    check_cap_dimensions()
    check_reciprocal_prefixes()
    check_comparable_shells()
    check_dyadic_mass()
    check_cyclic_descent()
