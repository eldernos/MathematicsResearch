"""Finite controls for the period note. No network, input files or floating point."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digits(x, b, n):
    # Long division, taking the Euclidean remainder even at negative inputs.
    r = x.numerator % x.denominator
    result = []
    for _ in range(n):
        a, r = divmod(b * r, x.denominator)
        result.append(a)
    return result


def pair_rule(b, residual, pair):
    check(abs(residual) < 1, "residual")
    check(pair == ((b - 1, b - 1) if residual < 0 else (0, 0)), "borrow")


def distance(x, y, z, b, n):
    a, c, d = (digits(t, b, n) for t in (x, y, z))
    errors = [u != v for u, v in zip(a, c)]
    changes = 0
    for i in range(n - 1):
        change = d[i] != d[i + 1]
        check(not change or errors[i] or errors[i + 1], "uncovered change")
        changes += change
    check(changes <= 2 * sum(errors), "edge count")
    return sum(errors), changes


def grid():
    # All adjacent words, three relative tail orders, both signs, and exact cuts.
    matches = cases = 0
    for b in (2, 3, 4, 5, 10):
        for u, v in product(range(b*b), repeat=2):
            for r, s in product((0, 1, 6), repeat=2):
                # Vary integer parts independently. One tail can be nonterminating.
                x = Q(7*u + r, 7*b*b) - (s % 2)
                y = Q(7*v + s, 7*b*b) - (r % 2)
                d = tuple(digits(x-y, b, 2))
                check(b*d[0]+d[1] == ((7*(u-v)+r-s)//7) % (b*b), "floor")
                if u == v:
                    pair_rule(b, Q(r-s, 7), d)
                    matches += 1
                else:
                    check(sum(a != c for a, c in zip(divmod(u, b), divmod(v, b))) >=
                          (d[0] != d[1]), "two digits")
                cases += 1

    totals = [0, 0]
    for b in (2, 3, 7, 10, 31):
        cuts = {Q(k, b**4) for k in (-b**4, -b-1, -1, 0, 1, b-1, b, b**4-1)}
        values = {j + cut + eps for cut in cuts for j in (-1, 0, 1)
                  for eps in (0, Q(-1, 11*b**6), Q(1, 11*b**6))}
        for x, y in product(sorted(values), repeat=2):
            h, c = distance(x, y, x-y, b, 8)
            totals[0] += h
            totals[1] += c
        # Exactly one error pays for two changes. A final error touches one edge.
        check(distance(Q(1, b*b), Q(0), Q(1, b*b), b, 3) == (1, 2), "sharp")
        check(distance(-Q(1, b**4), -Q(2, b**4), Q(1, b**4), b, 4) == (1, 1),
              "last pair")
        check(distance(Q(-1, b), Q(-1, b), Q(0), b, 1) == (0, 0), "singleton")
    return f"pair grid {cases}, matches {matches}, boundary totals H,C {totals}"


def det(a):
    if not a:
        return Q(1)
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def height_controls():
    def form(x, y):
        return (3*x[0]*y[0] + x[0]*y[1] + x[1]*y[0] + 5*x[1]*y[1]) / Q(7)

    def h(x):
        return form(x, x)

    def add(x, y):
        return tuple(a+b for a, b in zip(x, y))

    points = list(product(range(-3, 4), repeat=2))
    t = (4, -2)
    for x, y in product(points, repeat=2):
        delta = h(add(add(t, x), y))-h(add(t, x))-h(add(t, y))+h(t)
        check(delta == h(add(x, y))-h(x)-h(y) == 2*form(x, y), "polarization")
        for m in (2, 5):
            q = tuple(m*a for a in x)
            check(h(add(q, q))-h(q) == 3*m*m*h(x), "height difference")
            check(h(add(q, q))-4*h(q) == 0, "duplication")
    # Check the rank-one denominator and scaling of the determinant.
    w = Q(5, 3)
    a = [[Q(3, 7), Q(1, 7)], [Q(1, 7), Q(5, 7)]]
    check(det([]) == 1 and det(a) == Q(2, 7), "regulator")
    for m, n in product((2, 3, 5), repeat=2):
        scale = (m, n)
        gram = [[scale[i]*scale[j]*a[i][j] for j in range(2)] for i in range(2)]
        check(det(gram) == (m*n)**2*det(a), "sublattice index")
        check(det([[x/2 for x in row] for row in gram])*4 == det(gram), "half height")
        z = [Q(m, 11), Q(n, 13)]
        for eta in (Q(-3), Q(0), Q(8, 3)):
            d = [[gram[i][j]-eta*z[i]*z[j]/w for j in range(2)] for i in range(2)]
            block = [[w]+z] + [[-eta*z[i]]+d[i] for i in range(2)]
            check(det(block) == w*det(gram), "bordered determinant")
    return f"quadratic model {len(points)**2} pairs, 27 bordered determinants"


def point_count(p):
    return 1 + sum((y*y+y-x**3+x*x+10*x+20) % p == 0
                   for x in range(p) for y in range(p))


def bsd_quotient(torsion, tamagawa, sha, components, reg):
    check((torsion, tamagawa, sha, components, reg) == (5, 5, 1, 1, 1),
          "11a1 data")
    q = Q(sha*tamagawa, torsion**2)
    check(q*components*reg == Q(1, 5), "modular symbol")
    return q


def curve():
    # y^2+y=x^3-x^2-10x-20. The two tangent computations prove order 5.
    b2, b4, b6 = -4, -20, 1-80
    b8 = (b2*b6-b4*b4)//4
    c4 = b2*b2-24*b4
    c6 = -b2**3+36*b2*b4-216*b6
    disc = -b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    check(disc == -11**5 and c4**3-c6*c6 == 1728*disc, "discriminant")
    check(c4 % 11 and any((a*a+c6) % 11 == 0 for a in range(1, 11)), "split I5")
    check((point_count(3), point_count(5)) == (5, 5), "torsion bound")
    for x, y, u, v in ((5, 5, 16, -61), (16, -61, 5, -6)):
        check(y*y+y == x**3-x*x-10*x-20, "point")
        slope = Q(3*x*x-2*x-10, 2*y+1)
        check(u == slope*slope+1-2*x and v == -1-y-slope*(u-x), "tangent")
    # The rank, exact modular symbol and applicability of Miller are paper inputs.
    sha = Q(1, 5)*5**2/5
    return bsd_quotient(5, 5, sha, 1, det([]))


def outward(lo, hi, scale=10**18):
    check(lo <= hi, "reversed bounds")
    return Q((scale*lo)//1, scale), -Q((-scale*hi)//1, scale)


def central_value():
    # Machin's formula, then z = exp(-2*pi/sqrt(11)).
    def atan(n, m):
        return sum(Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(m))

    lo, hi = outward(16*atan(5, 16)-4*atan(239, 17),
                     16*atan(5, 17)-4*atan(239, 16))
    unit = 10**18
    root = isqrt(11*unit**2)
    a, b = outward(2*lo*unit/(root+1), 2*hi*unit/root)
    check(1 < a < b < 2, "exponent")

    def expneg(x, degree):
        return sum((-x)**k/factorial(k) for k in range(degree+1))

    l, u = outward(expneg(b, 27), expneg(a, 28))
    check(0 < l < u < Q(1, 6), "nome")
    coeff = {1: 1}
    for n in range(2, 25):
        p = next(i for i in range(2, n+1) if n % i == 0)
        if n == p:
            coeff[n] = 1 if p == 11 else p+1-point_count(p)
        else:
            coeff[n] = coeff[p]*coeff[n//p]
            if n % (p*p) == 0 and p != 11:
                coeff[n] -= p*coeff[n//(p*p)]
    check([coeff[k] for k in range(1, 8)] == [1, -2, -1, 2, 1, 2, -2], "Hecke")
    low = high = Q(0)
    for n, an in coeff.items():
        ends = [Q(2*an, n)*z**n for z in (l, u)]
        low += min(ends)
        high += max(ends)
    tail = 4*u**25/(1-u)
    return outward(low-tail, high+tail)


def log_bounds(x):
    check(x > 0, "log domain")
    t = (x-1)/(x+1)
    m = 240 if abs(t) > Q(4, 5) else 60
    partial = 2*sum(t**(2*k+1)/(2*k+1) for k in range(m))
    error = 2*abs(t)**(2*m+1)/((2*m+1)*(1-t*t))
    return outward(partial-error, partial+error)


def prefix(interval, b, n):
    lo, hi = interval
    check(lo <= hi and (lo*b**n)//1 == (hi*b**n)//1, "uncertified prefix")
    return lo


def logs(q):
    l, u = central_value()
    check(Q(25384186085591, 10**14) < l < u < Q(25384186085592, 10**14), "L")
    x = (log_bounds(l)[0], log_bounds(u)[1])
    y = (log_bounds(l/q)[0], log_bounds(u/q)[1])
    z = log_bounds(q)
    check(x[1] < 0 < y[0] and x[0]-y[1] <= z[1] and z[0] <= x[1]-y[0], "sign")
    rows = []
    for b in (2, 3, 10, 16):
        # The three certified prefixes suffice even when their lower endpoints
        # themselves do not satisfy the exact logarithmic relation.
        a, c, d = (prefix(interval, b, 10) for interval in (x, y, z))
        h, changes = distance(a, c, d, b, 10)
        inv = prefix(log_bounds(1/q), b, 10)
        check(distance(c, a, inv, b, 10) == (h, changes), "reciprocal")
        check(distance(a, a, prefix(log_bounds(Q(1)), b, 10), b, 10) == (0, 0),
              "unit quotient")
        # Both logs negative, both positive, and one exactly zero.
        for arg in (Q(1, 5), Q(1), Q(5), Q(10)):
            left, right = (prefix(log_bounds(v), b, 10) for v in (q*arg, arg))
            distance(left, right, d, b, 10)
            distance(right, left, inv, b, 10)
        rows.append(f"b={b} H={h} changes={changes}")
    return rows


def rejection():
    tests = [(pair_rule, (10, Q(-1, 2), (0, 0))),
             (pair_rule, (3, Q(0), (2, 2))),
             (pair_rule, (2, Q(1), (0, 0))),
             (prefix, ((Q(-1, 100), Q(0)), 10, 2)),
             (distance, (Q(0), Q(0), Q(1, 4), 2, 2))]
    for i in range(5):
        bad = [5, 5, 1, 1, 1]
        bad[i] *= 2
        tests.append((bsd_quotient, bad))
    for fn, args in tests:
        try:
            fn(*args)
        except ValueError:
            continue
        raise RuntimeError(f"corruption accepted by {fn.__name__}")
    return f"{len(tests)} corruptions rejected"


def main():
    q = curve()
    rows = [grid(), height_controls(),
            f"11a1 Delta=-161051 split I5 torsion=5 Sha=1 Reg=1 q={q}",
            "11a1 0.25384186085591 < L(E,1) < 0.25384186085592",
            "ten certified fractional log digits, q=1/5 and 5, q=1 control H=0",
            *logs(q), rejection()]
    sys.stdout.buffer.write(("\n".join(rows)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
