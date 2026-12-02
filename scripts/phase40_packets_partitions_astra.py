"""Exact finite witnesses for Phase 40, Wave I, tracks G and I."""

import ast
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm
from pathlib import Path


def audit_source():
    """Check the arithmetic and call sites of this source, including the auditor."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    names = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    names.update(("Fraction Path abs all any comb combinations dict enumerate gcd int "
                  "isinstance isqrt lcm len list max min pow print product range reversed "
                  "set sorted sum tuple zip AssertionError").split())
    methods = set("add append bit_count bit_length get items parse read_text split update walk".split())
    imports = {"fractions": {"Fraction"}, "itertools": {"combinations", "product"},
               "math": {"comb", "gcd", "isqrt", "lcm"}, "pathlib": {"Path"}}
    if not __debug__:
        raise AssertionError("Run without optimization to enable all certificate checks")
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.Lambda, ast.AsyncFunctionDef))
        if isinstance(node, ast.Constant):
            assert node.value is None or isinstance(node.value, (int, str))
        if isinstance(node, ast.Import):
            assert all(item.name == "ast" and item.asname is None for item in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in imports
            assert all(item.name in imports[node.module] and item.asname is None for item in node.names)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id in names, node.func.id
            else:
                assert isinstance(node.func, ast.Attribute) and node.func.attr in methods


def primes_through(n):
    return [p for p in range(3, n + 1, 2) if all(p % j for j in range(3, isqrt(p) + 1, 2))]


def modq(x, q):
    return x.numerator * pow(x.denominator, -1, q) % q


def taylor(n):
    return Fraction(1, n << n)


def subset(candidates, weights, p, target):
    """Reconstruct the first path to the target after its earliest reachable prefix."""
    previous = {0: None}
    for n, weight in zip(candidates, weights):
        assert weight % p
        if target in previous:
            break
        for old in tuple(previous):
            new = (old + weight) % p
            if new not in previous:
                previous[new] = old, n
    chosen = []
    while target:
        target, n = previous[target]
        chosen.append(n)
    return chosen


def powers(p, limit):
    values = []
    q = p
    while q <= limit:
        values.append(q)
        q *= p
    return reversed(values)


def check_partition():
    used = set()
    groups = []
    for level in range(7):
        limit = 1 << level
        group = set(range(1, limit + 1)) - used
        if not group:
            continue
        total = sum(taylor(n) for n in group)
        offered = set()
        for p in reversed(primes_through(limit)):
            for q in powers(p, limit):
                candidates = []
                for k in range(1, p, 2):
                    m = q * k
                    while m <= limit**2:
                        m *= 2
                    candidates += [m, 2 * m]
                assert len(set(candidates)) == p - 1
                assert not set(candidates) & (used | group | offered)
                assert all(limit**2 < m <= 4 * limit**2 for m in candidates)
                offered.update(candidates)
                weights = [modq(q * taylor(m), p) for m in candidates]
                chosen = subset(candidates, weights, p, modq(-q * total, p))
                total += sum(taylor(m) for m in chosen)
                group.update(chosen)
                assert modq(q * total, p) == 0
        assert group and not used & group
        assert total == sum(taylor(n) for n in group)
        assert total.denominator.bit_count() == 1 and total > 0
        used.update(group)
        groups.append(group)
        assert set(range(1, limit + 1)) <= used
    for n in range(1, 65):
        stage = 1 << (n - 1).bit_length()
        assert max(max(g) for g in groups if min(g) <= n) <= 4 * stage**2 < 16 * n**2
    print("Partition (size, closing index)", [(len(g), max(g)) for g in groups])


def check_ray():
    for k in range(2, 11):
        d = (1 << k) - 1
        residues = [pow(2, -(d << i) - i, d) for i in range(k + 2)]
        for size in range(1, k):
            assert all(sum(s) % d for s in combinations(residues, size))
    modulus = 15
    # ord_15(2)=4, and the odd multiples of 15 run through two classes mod 60.
    for cutoff in (127, 1000, 4096):
        counts = [0] * modulus
        predicted = [0] * modulus
        for d in range(15, cutoff + 1, 30):
            state = 1
            m = d
            while 2 * m <= cutoff:
                state = (pow(2, m + 1, d) * state + 1) % d
                m *= 2
            counts[state % modulus] += 1
        for j in range(cutoff.bit_length()):
            for a in (15, 45):
                state = 1
                for i in range(j):
                    state = (pow(2, (a << i) + 1, modulus) * state + 1) % modulus
                upper, lower = cutoff >> j, cutoff >> (j + 1)
                predicted[state] += (upper - a) // 60 - (lower - a) // 60
        assert counts == predicted
    print("Ray projection mod 15 at 4096", counts)


def check_heights():
    for h in range(1, 11):
        den = lcm(*(j << j for j in range(1, h + 1)))
        target = sum(den // (j << j) for j in range(1, h + 1))
        for p in primes_through(400):
            if p <= h:
                continue
            scaled = sum(p * taylor(j * p) for j in range(1, h + 1))
            assert modq(den * scaled, p) == target % p
    solutions = [(u, v) for u, v in product(range(-13, 14), repeat=2) if 8*u + 3*v == 131]
    assert solutions == [(13, 9)]
    assert all(661 % gcd(x, y) for x, y in combinations((40, 15, 6), 2))
    assert 40*13 + 15*7 + 6*6 == 661
    assert all(40*u + 15*v + 6*w != 661 for u,v,w in product(range(-12,13), repeat=3))
    for n in (1400, 2132):
        band = [p for p in primes_through(n) if 4*p <= n < 5*p]
        prefix = sum(taylor(j) for j in range(1, n + 1))
        residual = prefix - sum(13*taylor(3*p) + 9*taylor(4*p) for p in band)
        for p in band:
            assert residual.denominator % p and p > 263
            assert all((8*u + 3*v - 131) % p for u,v in product(range(-12,13), repeat=2))
        for p in primes_through(n):
            if p in band:
                continue
            q = max(powers(p, n))
            m = n - n % q
            # A multiple of the other odd part has zero projection at its primes.
            cofactor = m // q
            cofactor //= cofactor & -cofactor
            u = cofactor * modq(q * residual, q) * pow(modq(cofactor*q*taylor(m), q), -1, q)
            residual -= (u % (q * cofactor)) * taylor(m)
        assert residual.denominator.bit_count() == 1
    print("CRT optimal pair", solutions, "global cutoffs", [1400, 2132])


NODES = [(44, Fraction(-1, 64)), (-2, Fraction(-1, 16)), (2, Fraction(3, 32)),
         (-46, Fraction(-1, 8)), (-43, Fraction(1, 8))]


def moment_row(n):
    return Fraction((-1)**(n-1) * sum(a*x**n for a,x in NODES), n)


def check_protection():
    used = set()
    markers = []
    for anchor in (14, 22, 26):
        if anchor in used:
            continue
        group = {anchor}
        total = moment_row(anchor)
        for p in reversed(primes_through(anchor)):
            if p <= 5:
                continue
            for q in powers(p, anchor):
                target = modq(-q * total, p)
                if not target:
                    continue
                candidates = []
                m = q * (p-1)
                while len(candidates) < p-1:
                    if m not in used | group and m > anchor:
                        candidates.append(m)
                    m *= 2
                weights = [modq(q*moment_row(m), p) for m in candidates]
                chosen = subset(candidates, weights, p, target)
                total += sum(moment_row(n) for n in chosen)
                group.update(chosen)
        assert len(group) > 1
        marker, depth = 2, 0
        while marker <= max(used | group) or any(n % (3**depth) == 0 or n % (5**depth) == 0 for n in group):
            marker *= 15
            depth += 1
        total += moment_row(marker)
        group.add(marker)
        assert not used & group and total > 0
        odd = total.denominator // (total.denominator & -total.denominator)
        assert odd == 15**depth
        used.update(group)
        markers.append(depth)
    print("Protected depths", markers)


def binomial_row(alpha, stop):
    row = [Fraction(1)]
    for j in range(1, stop + 1):
        row.append(Fraction(row[-1] * (alpha + j - 1), j))
    return row


def digit_sum(n, b):
    total = 0
    while n:
        total += n % b
        n //= b
    return total


def check_lambert_carries():
    cases = 0
    for b, omitted, first in product((2, 3, 5), (0, 2, 5), (1, 2)):
        squares = [j*j for j in range(omitted + 1, 13)]
        rows = sum(Fraction(1, b**((first-1)*d) * (b**d-1)) for d in squares)
        for n in range(10, 101, 10):
            columns = [sum(m % d == 0 and m >= first*d for d in squares) for m in range(1,n+1)]
            prefix = sum(t * b**(n-m) for m,t in enumerate(columns, 1))
            scaled = int(rows * b**n)
            carry = scaled - prefix
            assert 0 <= carry <= n+2
            assert digit_sum(scaled, b) <= sum(columns) + digit_sum(carry, b)
            assert sum(columns) <= sum(Fraction(n,d) for d in squares)
            cases += 1
    print("Square-index Lambert carry cases", cases)


def check_packets():
    left = binomial_row(Fraction(1, 3), 64)
    for beta in (Fraction(2, 3), Fraction(1, 6)):
        right = binomial_row(beta, 64)
        for n in range(65):
            coeff = sum(left[j] * right[n-j] for j in range(n + 1))
            expected = 1 if beta == Fraction(2, 3) else Fraction(comb(2*n,n), 4**n)
            assert coeff == expected and left[n].denominator % (3**n) == 0
            assert (coeff * 4**n).denominator == 1
    # A nonzero boundary phase on either side of the circle seam.
    for b in (2, 3, 5):
        for length in range(1, 12):
            for sign in (-1, 1):
                eps = Fraction(sign, b**(length + 4) + 1)
                phase = eps % 1
                local = Fraction(0)
                for j in range(1, length + 1):
                    coeff = Fraction((-1)**j, 7)
                    phase = (b * phase + coeff) % 1
                    local = (b * local + coeff) % 1
                    assert (phase - local) % 1 == (b**j * eps) % 1
                    assert min((phase-local)%1, (local-phase)%1) <= Fraction(1, b**4)
        assert (b**10 * Fraction(1, b**11)) % 1 == Fraction(1, b)
    lam = [0, 1]
    for n in range(2, 257):
        p = min(j for j in range(2,n+1) if n % j == 0)
        lam.append(-lam[n//p])
    for n in range(1,257):
        assert sum(lam[d] for d in range(1,n+1) if n % d == 0) == int(isqrt(n)**2 == n)
        for p in (2,3,5):
            multiple = sum(lam[d] for d in range(p,n+1,p) if n % d == 0)
            assert multiple == -int(n % p == 0 and isqrt(n//p)**2 == n//p)
    print("Binomial diagonals 130, guarded phase steps 396, Lambert columns 256")


def main():
    audit_source()
    print("AST exact-arithmetic and call-site audit passed")
    check_partition()
    check_ray()
    check_heights()
    check_protection()
    check_packets()
    check_lambert_carries()


if __name__ == "__main__":
    main()
