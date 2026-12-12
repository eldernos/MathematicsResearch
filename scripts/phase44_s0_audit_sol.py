"""Independent integer and rational controls for the Phase 44 Stage 0 audit."""

import argparse
import ast
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path


def radix_power(base, exponent):
    return Q(base**exponent) if exponent >= 0 else Q(1, base**(-exponent))


def guarded_prefix(events, divisor, digits, base=2, head=0):
    """Return the exact prefix floor given a signed bound on the omitted tail."""
    total, radius = Q(head), Q(0)
    for terms, next_exponent, coefficient_bound in events:
        total += sum((a * radix_power(base, -e) for e, a in terms), Q(0))
        # After the next exponent, polynomial coefficients in these fixtures
        # are bounded by coefficient_bound * (j+1)^2 at distance j.
        radius += Q(12 * coefficient_bound, base**next_exponent)
    scale = Q(base**digits, divisor)
    low, high = (total - radius) * scale, (total + radius) * scale
    assert low // 1 == high // 1
    return low // 1 % base**digits


def clocks():
    # The cubic group cancels after n=1, including the shifted exponent pair.
    # The remaining quadratic head alternates 2,0 before adding the head 2.
    nmax, digits = 22, 432
    square = [(n * n, 1) for n in range(1, nmax + 1)]
    cube = [(n**3, 1) for n in range(1, nmax + 1)]
    delayed = [(n**3 + 1, -2) for n in range(2, nmax + 1)]
    fixtures = [(square, (nmax + 1)**2, 1), (cube, (nmax + 1)**3, 1),
                (delayed, (nmax + 1)**3 + 1, 2)]
    exact = guarded_prefix(fixtures, 3, digits)
    collapsed = guarded_prefix(fixtures[:1], 3, digits, head=Q(1, 2))
    assert exact == collapsed
    assert guarded_prefix(fixtures[:1], 3, digits) != exact
    periodic = guarded_prefix(fixtures[1:], 3, digits)
    assert periodic == (2**digits - 1) // 6
    assert {((2 * pow(2, t, 3)) % 3) * 4 // 3 for t in range(25, 50, 2)} == {1}
    # The constant-sign streams remain active even when every modular
    # increment is zero. Compare with an exactly terminating head.
    for sign in (-1, 1):
        terms = [(n**2, 3*sign) for n in range(1, 401)]
        precision = 399**2 - 1
        bits = guarded_prefix([(terms, 401**2, 3)], 3, precision)
        for h in range(7):
            assert (bits >> h) & 1 == int(sign < 0)

    # Depression of n^3 and (2n+1)^3 aligns odd phases. Constant offsets
    # merge exactly, while n^3+n remains an independent subleading row.
    heads = []
    level = 0
    for m in range(1, 13):
        if m % 2:
            n = (m - 1) // 2
            assert (2*n + 1)**3 + 1 == m**3 + 1
            assert 2 * 1 - 2 == 0
        assert m**3 < m**3 + m < (m+1)**3
        level = (level + pow(2, -m**3, 3) - pow(2, -(m**3 + m), 3)) % 3
        heads.append(level)
    assert heads == [1, 1, 2, 2, 0, 0] * 2
    for n in range(4, 12):
        # Eventual negative sign despite vanishing modulo 3 on every phase.
        first = -3 * (n - 1)**2 * radix_power(2, -n**3)
        second = 3 * (n+1)**2 * radix_power(2, -(n**3+n))
        assert first + second < 0

    # In Q(sqrt[r](2), sqrt[r](3)), store monomials by exponent pair.
    # Deliberately include primes dividing r. Rational relation candidates
    # group into basis slots, and the inverse of the first prime carries 1/2.
    for r in (2, 3, 4, 6, 12):
        def multiply(left, right):
            result = Counter()
            for (i, j), a in left.items():
                for (k, ell), b in right.items():
                    u, x = divmod(i + k, r)
                    v, y = divmod(j + ell, r)
                    result[x, y] += a * b * 2**u * 3**v
            return {monomial: value for monomial, value in result.items() if value}

        unit, inverse = {(0, 0): Q(1)}, {(r-1, 0): Q(1, 2)}
        other = {(0, r-1): Q(1, 3)}
        assert multiply(inverse, {(1, 0): Q(1)}) == unit
        assert len({(0, 0), next(iter(inverse)), next(iter(other)),
                    next(iter(multiply(inverse, other)))}) == 4
        power = unit
        for _ in range(r):
            power = multiply(power, inverse)
        assert power == {(0, 0): Q(1, 2)}
        # 1 - f = inverse / 2, so 2^(r+1)(1-f)^r = 1.
        assert power[0, 0] * Q(1, 2)**r * 2**(r+1) == 1

    # One low-degree sign table and two higher-degree head tables. A clock
    # can be invisible mod d and still win the endpoint race.
    low = Counter({0: 1, 2: 1})
    cube_heads = Counter({0: 1, 1: 1, 2: 1})
    assert Counter((a+b) % 3 for a in low for b in cube_heads) == {0: 2, 1: 2, 2: 2}
    assert (4 * 2 // 3, 4 * 1 // 3) == (2, 1)
    print("clocks: cancellation, phase splitting, radical coordinates and finite heads passed", flush=True)


def factors(n, smallest):
    while n > 1:
        p = smallest[n]
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        yield p, power


def theta_rows(d, order):
    step = (d + 1) // 2
    exponent_weight, weight_ratio = 1, step
    head, rows = -1, []
    for _ in range(order // 2):
        head = (head + 2 * exponent_weight) % d
        rows.append(head)
        exponent_weight = -exponent_weight * weight_ratio % d
        weight_ratio = weight_ratio * step * step % d
    return rows


def theta_counts(d, order, rows, width):
    counts = [0] * (1 << width)
    remaining = Counter(rows)
    remaining.pop(0, None)
    for n, h in enumerate(rows):
        if not h:
            counts[-1 if n % 2 == 0 else 0] += order
    while remaining:
        start = next(iter(remaining))
        residue, length, multiplicity = start, 0, 0
        bins = [0] * len(counts)
        while True:
            multiplicity += remaining.pop(residue, 0)
            bins[(residue << width) // d] += 1
            length += 1
            residue = (residue << 1) % d
            if residue == start:
                break
        for i, count in enumerate(bins):
            counts[i] += count * multiplicity * (order // length)
    return counts


def theta_scan(limit):
    smallest = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if smallest[p] == p:
            for j in range(p*p, limit + 1, p):
                if smallest[j] == j:
                    smallest[j] = p
    prime_orders, closed, candidates, hits = {}, 0, 0, []
    for d in range(3, limit + 1, 2):
        if smallest[d] == d:
            continue
        orders = {}
        for p, power in factors(d, smallest):
            if p not in prime_orders:
                order = p - 1
                for q, _ in factors(order, smallest):
                    while order % q == 0 and pow(2, order // q, p) == 1:
                        order //= q
                prime_orders[p] = order
            order = prime_orders[p] * (power // p)
            while order % p == 0 and pow(2, order // p, power) == 1:
                order //= p
            orders[p] = order
        order = lcm(*orders.values())
        if order % 4 or all(o % 2 == 0 for o in orders.values()):
            continue
        if any(p >= 5 and o % 2 == 0 and all(v % p for q, v in orders.items() if p != q)
               for p, o in orders.items()):
            continue
        candidates += 1
        rows = theta_rows(d, order)
        if rows[-1] != d - 1:
            continue
        closed += 1
        assert rows == [(-h) % d for h in reversed(rows)]
        counts = theta_counts(d, order, rows, 2)
        if len(set(counts)) == 1:
            hits.append(d)
            assert d == 164365 and order == 4620
            assert counts == [2668050] * 4
            a, b = 1334385, 1333665
            assert theta_counts(d, order, rows, 3) == [a, b, a, b, b, a, b, a]
    assert hits == [164365]
    if limit == 1_000_000:
        assert (candidates, closed) == (5876, 4362)
    print(f"theta through {limit}: {candidates} candidates, {closed} closed, hits {hits}", flush=True)


def euler():
    mod, period = 5, 40
    for cube in (False, True):
        increment_rows = []
        for n in range(1, period + 1):
            exponents = (n*(n+1)//2,) if cube else (n*(3*n-1)//2, n*(3*n+1)//2)
            increment_rows.extend((e % mod, (-1)**n * (2*n+1 if cube else 1) * pow(2, -e, mod))
                                  for e in exponents)
        for coeff in product(range(mod), repeat=3):
            # Only three exponent classes occur. Arbitrary values on them
            # include every restriction of every integer polynomial.
            residues = sorted({r for r, _ in increment_rows} | {0})
            values = dict(zip(residues, coeff, strict=True))
            head = values[0]
            for residue, weight in increment_rows[:-1]:
                head = (head + values[residue] * weight) % mod
            assert head == 0
            residue, weight = increment_rows[-1]
            assert (head + values[residue] * weight) % mod == values[0]
        assert sum(5 <= 4*x < 10 for x in (1, 2, 4, 3)) == 1
    print("Euler d=5: zero row for every polynomial restriction passed", flush=True)


def valuation(n, c):
    assert n > 0
    result = 0
    while n % c == 0:
        n //= c
        result += 1
    return result


def graph(seed, alphabet, transition):
    states, queue, incoming = {seed}, deque([seed]), Counter()
    while queue:
        state = queue.popleft()
        for a in range(alphabet):
            child = transition(state, a)
            incoming[child] += 1
            if child not in states:
                states.add(child)
                queue.append(child)
    assert transition(seed, 0) == seed
    assert all(incoming[s] == alphabet for s in states)
    return states


def uniform_projection(states, modulus, project):
    by_base = {}
    for state in states:
        base, value = project(state)
        by_base.setdefault(base, Counter())[value] += 1
    assert all(len(v) == modulus and len(set(v.values())) == 1 for v in by_base.values())


def holonomy():
    for d in (3, 5, 9, 15, 35):
        def mw(state, digit):
            parity, sign, carry = state
            return ((parity + digit) % 2, sign * (-1 if digit == 2 else 1),
                    (-carry + (sign * (-1)**parity if digit == 1 else 0)) % d)

        states = graph((0, 1, 0), 3, mw)
        assert len(states) == 4*d and mw(mw((0, 1, 0), 1), 1) == (0, 1, (-2) % d)
        uniform_projection(states, d, lambda s: (s[:2], s[2]))
        signs = [1] * 243
        for n in range(1, len(signs)):
            signs[n] = signs[n//3] * (-1 if n % 3 == 2 else 1)
        prefixes = [0]
        for i, s in enumerate(signs):
            prefixes.append((prefixes[-1] + s*(-1)**i) % d)
        for block in (3, 9, 27):
            for q in range(len(signs)//block):
                for j in range(block):
                    intra = sum(signs[i] * (-1)**i for i in range(j))
                    expected = ((-1)**valuation(block, 3) * prefixes[q] + signs[q]*(-1)**q*intra) % d
                    assert prefixes[block*q+j] == expected

    for d, cycle in ((9, (4, 7)), (15, (4,)), (7, (2, 4))):
        size = len(cycle)
        period = d * lcm(*(next(i for i in range(1, d) if pow(x, i, d) == 1) for x in cycle))

        def pd(state, digit):
            phase, *y = state
            return ((2*phase + digit) % period, *(
                pow(x, digit, d) * (sum(pow(x, 2*i, d) for i in range(phase)) - y[(j+1)%size]) % d
                for j, x in enumerate(cycle)))

        states = graph((0,) * (size+1), 2, pd)
        uniform_projection(states, d, lambda s: (s[0], s[1]))

    for d, cycle in ((3, (1,)), (7, (4, 2))):
        size = len(cycle)
        period = d * lcm(*(next(i for i in range(1, d) if pow(x, i, d) == 1) for x in cycle))

        def rs(state, digit):
            phase, last, sign, *rows = state
            child = [(2*phase + digit) % period, digit, sign*(-1)**(last*digit)]
            for j, x in enumerate(cycle):
                p, q = rows[2*((j+1)%size):][:2]
                child.extend(((x**digit*(x*p + q) + digit*sign) % d,
                              (x**digit*(x*p - q) + digit*sign) % d))
            return tuple(child)

        seed = (0, 0, 1, *(0,)*(2*size))
        states = graph(seed, 2, rs)
        uniform_projection(states, d*d, lambda s: (s[:3], s[3:5]))
        signs = [1] * 128
        for n in range(1, len(signs)):
            signs[n] = (-1)**((n & (n >> 1)).bit_count())
        for n in range(len(signs)):
            state = seed
            for digit in bin(n)[2:]:
                state = rs(state, int(digit))
            for j, x in enumerate(cycle):
                p = sum(signs[i]*pow(x, n-1-i, d) for i in range(n)) % d
                q = sum((-1)**i*signs[i]*pow(x, n-1-i, d) for i in range(n)) % d
                assert (p, q) == state[3+2*j:5+2*j]
    print("holonomy: Mephisto, Period-Doubling and Rudin–Shapiro fibers passed", flush=True)


def fermat():
    w, block = 1, 4
    for k in range(1, 13):
        length = 1 << k
        r = sum((Q(1, 2**(2**j)-1) for j in range(1, k+2)), Q(0))
        f = sum((Q(1, 2**(2**j)+1) for j in range(k+1)), Q(0))
        assert f + r == 1 - Q(1, 2**(2**(k+1))-1)
        assert (r*block)//1 == w and (f*block)//1 == block-1-w
        assert w == sum(valuation(n, 2) << (length-n) for n in range(1, length+1))
        for width in range(1, min(k, 5)+1):
            mask = (1 << width)-1
            rc = Counter(w >> shift & mask for shift in range(length-width+1))
            fc = Counter((block-1-w) >> shift & mask for shift in range(length-width+1))
            assert fc == {mask ^ word: count for word, count in rc.items()}
        w, block = (block+1)*w+1, block*block

    # r=1 can overflow already on eight aligned length-two blocks.
    raw = [1 + valuation(n, 2) for n in range(1, 9)]
    carry, carries, digits = 0, [], []
    for a in reversed(raw):
        carry, digit = divmod(a + carry, 4)
        carries.append(carry)
        digits.append(digit)
    assert carry == 0 and sum(carries) > 0
    assert sum(carries) <= sum(valuation(n, 2) for n in range(1, 9))
    assert sum(d << (2*i) for i, d in enumerate(digits)) == 26472
    partial = Q(1)
    # When computing w_k modulo 2^96, the multiplicative factor is 1 after k=6.
    modulus = 1 << 96
    w = 1
    for k in range(1, 81):
        trailing = valuation(w+1, 2)
        assert trailing <= k
        partial -= Q(trailing, 1 << (k+1))
        bump = pow(2, 1 << k, modulus)
        w = ((1+bump)*w+1) % modulus
    error = Q(82, 1 << 81)
    assert Q(53701074643456627, 10**17) < partial-error < partial < Q(53701074643456628, 10**17)
    assert Q(46298925356543372, 10**17) < 1-partial < 1-partial+error < Q(46298925356543373, 10**17)

    for b, c, d, cycle in ((2, 2, 3, (1,)), (2, 2, 7, (4, 2)), (4, 4, 27, (7, 25, 16))):
        assert all(pow(z, c, d) == cycle[(i+1) % len(cycle)] for i, z in enumerate(cycle))
        order = next(i for i in range(1, d) if pow(cycle[0], i, d) == 1)
        modulus = d*order
        geometric = [[0]*modulus for _ in cycle]
        for i, z in enumerate(cycle):
            for n in range(1, modulus):
                geometric[i][n] = (geometric[i][n-1] + pow(z, n, d)) % d

        def ruler(state, digit):
            q, *v = state
            return ((c*q+digit) % modulus, *(
                (v[j] + geometric[j][q]) % d for j in ((i+1) % len(cycle) for i in range(len(cycle)))))

        seed = (0,) * (len(cycle)+1)
        states = graph(seed, c, ruler)
        for i in range(1, len(seed)):
            uniform_projection(states, d, lambda s: (s[0], s[i]))
        h = 1
        while c**h <= modulus:
            h += 1
        n = modulus*c**h
        for z in cycle:
            diff = sum((valuation(c*n-j, c)-valuation(n-j, c))*pow(z, n-j, d)
                       for j in range(modulus))
            assert diff % d == 1
        # Fixed-phase raw tails can be >1. Adding a known phase rotation and
        # reflecting still give exactly the d equal lifts of the reduced site.
        for tail in (Q(132, 101), Q(-37, 41)):
            phase = 2 % modulus
            fiber = [s[1] for s in states if s[0] == phase]
            for sign in (-1, 1):
                got = Counter(((sign*(u+tail)+pow(b, phase, d))*Q(1, d)) % 1 for u in fiber)
                want = Counter(((sign*tail % 1 + j)*Q(1, d)) for j in range(d))
                assert got == {site: m*(len(fiber)//d) for site, m in want.items()}
    print("Fermat: direct prefixes, rational bias brackets and quotient fibers passed", flush=True)


def main():
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        assert not (isinstance(node, ast.Constant) and type(node.value) in (float, complex))
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex"}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theta-limit", type=int, choices=(164365, 1_000_000), default=164365)
    args = parser.parse_args()
    clocks()
    euler()
    holonomy()
    fermat()
    theta_scan(args.theta_limit)
    print("All Stage 0 exact controls passed")


if __name__ == "__main__":
    main()
