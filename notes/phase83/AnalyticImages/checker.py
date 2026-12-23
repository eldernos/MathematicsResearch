"""Exact finite controls for the analytic images note. All fixtures are inline."""

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def check(condition, label):
    if not condition:
        raise ValueError(label)


def polynomial_jet(coeff, x):
    """Value and first two derivatives, in ascending coefficient order."""
    a = b = c = F(0)
    for v in reversed(coeff):
        a, b, c = x*a + v, x*b + a, x*c + 2*b
    return a, b, c


def reciprocal_jet(x):
    return 1/x, -1/x**2, 2/x**3


def hermite():
    # Patch on [-a,a]. Derivatives scale as a^(-1-j).
    poly = (0, 3, 0, -3, 0, 1)
    for a in (F(1, 7), F(1), F(3, 2)):
        for i in range(-16, 17):
            t = F(i, 16)
            jet = tuple(v/a**(j+1) for j, v in enumerate(polynomial_jet(poly, t)))
            if abs(t) == 1:
                check(jet == reciprocal_jet(a*t), "Hermite mismatch")
            if not t:
                check(jet == (0, 3/a**2, 0), "completion at pole")
            check(abs(jet[1]) <= 17/a**2 and abs(jet[2]) <= 38/a**3,
                  "Hermite bounds")
    print("Hermite: 3 radii, 99 jets, 6 reciprocal endpoint matches")


def step(t):
    if t < 0:
        return F(0), F(0), F(0)
    if t > 1:
        return F(1), F(0), F(0)
    return polynomial_jet((0, 0, 0, 10, -15, 6), t)


def multiply(left, right):
    a, b, c = left
    u, v, w = right
    return a*u, b*u + a*v, c*u + 2*b*v + a*w


def bump(x):
    # Outer (0, 4), support [1/2, 7/2], plateau [3/2, 5/2].
    left = step(x - F(1, 2))
    a, b, c = step(F(7, 2) - x)
    return multiply(left, (a, -b, c))


def localized(x):
    # Guard reciprocal evaluation, including the completion x=0.
    if not 0 < x < 4:
        return F(0), F(0), F(0)
    return multiply(bump(x), reciprocal_jet(x))


def tensor(u, v):
    # value, dx, dy, dxx, dxy, dyy
    a, b, c = u
    p, q, r = v
    return a*p, b*p, a*q, c*p, b*q, a*r


def cutoff():
    check(step(F(0)) == (0, 0, 0) and step(F(1)) == (1, 0, 0), "glue")
    grid = [F(i, 8) for i in range(-4, 37)]
    inner = [x for x in grid if F(7, 4) <= x <= F(9, 4)]
    for x in grid:
        a, b, c = bump(x)
        # On either disjoint ramp, s'=30t²(1-t)², s''=60t(1-t)(1-2t).
        check(0 <= a <= 1 and abs(b) <= F(15, 8) and abs(c) <= 15, "ramp")
        if x in inner:
            check((a, b, c) == (1, 0, 0), "inner plateau")
        if x <= F(1, 2) or x >= F(7, 2):
            check((a, b, c) == (0, 0, 0), "support")
        # On support |1/x| <= 2, |(1/x)'| <= 4 and |(1/x)''| <= 16.
        u, v, w = localized(x)
        check(abs(u) <= 2 and abs(v) <= 8 and abs(w) <= 61, "cutoff jets")
    for x, y in product(grid, repeat=2):
        jet = tensor(localized(x), bump(y))
        if x in inner and y in inner:
            check(jet == tensor(reciprocal_jet(x), (1, 0, 0)), "inner jet")
        if not (0 < x < 4 and 0 < y < 4):
            check(jet == (0,)*6, "exterior completion")
        check(all(abs(v) <= bound for v, bound in zip(jet, (2, 8, 4, 61, 15, 30))),
              "product jet bounds")
    # Use scalar G=8, T=61 even across the two glue interfaces and pole.
    nodes = grid[::2]
    jets = {x: localized(x) for x in nodes}
    for r, low, high in product(nodes, repeat=3):
        inc = high - low
        err = jets[high][0] - jets[low][0] - jets[r][1]*inc
        check(abs(err) <= 61*(abs(low-r) + abs(inc)/2)*abs(inc), "frozen slope")
        check(abs(jets[high][1]-jets[r][1]) <= 61*abs(high-r), "gap transfer")
        check(abs(jets[high][0]-jets[low][0]) <= 8*abs(inc), "tail transfer")
    check(jets[F(2)][0] != jets[F(0)][0], "wrong intercept undetected")
    print(f"Cutoff: {len(grid)**2} box points, {len(inner)**2} inner, "
          f"{len(nodes)**3} Taylor triples")


def shell_test():
    # Early shell r=3 with K=12, w=4. Previous shells use the same width.
    # At b=3, n=57, B_n=54, [low,high]=[30,66]. Vary the block 35..41.
    # The estimates below do not require the eventual 9^K <= sqrt(N).
    N, K, B, scale = 27, 12, 3, 3**57
    columns = (3, 0, -1, 1)
    for perm in permutations(range(4)):
        total = F(0)
        cuts = {}
        for m in range(1, 81, 2):
            start = 1 if m == 1 else 3 if m < 9 else 9 if m < 27 else 27
            label = ((m-start)//2) % 4
            if 35 <= m <= 41:
                label = perm[label]
            total += columns[label]*F(2, m*3**m)
            if m+1 in (26, 30, 66):
                cuts[m+1] = total
        r, low, high = cuts[26], cuts[30], cuts[66]
        check(all(F(7, 4) < x < F(9, 4) for x in (r, low, high, total)), "plateau")
        inc = high-low
        slope = localized(r)[1]
        err = localized(high)[0] - localized(low)[0] - slope*inc
        check(abs(low-r)+abs(inc) <= F(3*B, N*3**N), "shell tail")
        check(scale*abs(inc) <= 9*B*9**K, "scaled increment")
        check(scale*abs(err) <= F(27*61*B**2*9**K, N*3**N), "scaled Taylor")
        check(scale*abs(localized(total)[0]-localized(high)[0]) <= F(9*8*B, 3**K),
              "scaled finite tail")
        check(scale*abs(localized(low)[0]-localized(r)[0]) > 1, "lost intercept")
    print("Shell: 24 permutations, retained cuts 30/66, scaled errors bounded")


def directional(poly, direction):
    out = {}
    for powers, value in poly.items():
        for j, (k, scale) in enumerate(zip(powers, direction)):
            if k and scale:
                key = list(powers)
                key[j] -= 1
                key = tuple(key)
                out[key] = out.get(key, 0) + k*scale*value
    return {k: v for k, v in out.items() if v}


def tangent():
    # Centered increments on z=x+y. Ambient normal terms vanish on the slice.
    origin = (0, 0, 0)
    normal = {(0, 0, 1): 1, (1, 0, 0): -1, (0, 1, 0): -1}
    poly = {**normal, (2, 1, 0): 1}
    u, v, w = (2, 0, 2), (0, 3, 3), (2, 3, 5)
    check(all(not directional(normal, d) for d in (u, v, w)), "normal leak")
    check(directional(normal, (0, 0, 1)) == {origin: 1}, "ambient control")
    for basis in ((u, v), (w, v)):
        # Both bases are actual column differences from the zero column.
        (a, b, _), (c, d, _) = basis
        det = a*d - b*c
        check(det != 0, "basis")
        for i, j in product(range(-3, 4), repeat=2):
            x, y = a*i+c*j, b*i+d*j
            check((F(d*x-c*y, det), F(a*y-b*x, det)) == (i, j), "left inverse")
        # Coefficients of (a s+c t)^2 (b s+d t), indexed by t degree.
        coeff = (a*a*b, a*a*d + 2*a*c*b, 2*a*c*d + c*c*b, c*c*d)
        first = None
        for order in range(5):
            for word in product(range(2), repeat=order):
                p = poly
                for idx in word:
                    predecessor, p = p, directional(p, basis[idx])
                j = sum(word)
                expected = factorial(3-j)*factorial(j)*coeff[j] if order == 3 else 0
                check(p.get(origin, 0) == expected, "chain rule")
                if expected and first is None:
                    first = order
                    check(predecessor.get(origin, 0) == 0, "predecessor")
                    check(directional(predecessor, basis[word[-1]])[origin] == expected,
                          "regular predecessor")
        check(first == 3, "least positive order")
        if basis == (u, v):
            check(coeff == (0, 12, 0, 0), "pure directions must miss mixed term")
    print("Tangent: 2 bases, 98 inverse tests, 62 words, mixed derivative 24")


ORDER = 12


def convolution(a, b):
    return [sum(a[k]*b[n-k] for k in range(n+1)) for n in range(ORDER+1)]


def descent(series, expected):
    # Taylor coefficients at the center. Ignore the constant term.
    order = next((i for i, c in enumerate(series) if i and c), None)
    check(order == expected, "least order")
    if order is None:
        return
    pred = series
    for _ in range(order-1):
        pred = [i*c for i, c in enumerate(pred) if i]
    if order > 1:
        check(pred[0] == 0, "predecessor value")
    check(pred[1] == factorial(order)*series[order] != 0, "regularity")


def series_tests():
    n = range(ORDER+1)
    one = [F(i == 0) for i in n]
    t = [F(i == 1) for i in n]
    exp = [F(1, factorial(i)) for i in n]
    sine = [F((-1)**(i//2)*(i % 2), factorial(i)) for i in n]
    cosine = [F((-1)**(i//2)*(1-i % 2), factorial(i)) for i in n]
    log = [F(0)] + [F((-1)**(i+1), i) for i in range(1, ORDER+1)]
    root = [F(1)]
    for i in range(1, ORDER+1):
        root.append(root[-1]*(F(3, 2)-i)/i)
    check(convolution(root, root) == [a+b for a, b in zip(one, t)], "sqrt(1+t)")
    inv = [F((-1)**i) for i in n]
    check(convolution(inv, [a+b for a, b in zip(one, t)]) == one, "reciprocal")
    check([i*log[i] for i in n if i] == inv[:-1], "log derivative")
    for s in (exp, sine, log, root):
        descent(s, 1)
    descent(cosine, 2)
    descent([x-y for x, y in zip(sine, t)], 3)
    descent([x if i >= 7 else F(0) for i, x in enumerate(exp)], 7)
    descent(convolution(convolution(t, t), inv), 2)
    sin2, cos2 = convolution(sine, sine), convolution(cosine, cosine)
    descent(sin2, 2)
    descent(cos2, 2)
    total = [a+b for a, b in zip(sin2, cos2)]
    check(total == one, "trigonometric identity")
    descent(total, None)
    # First three positive-order derivatives of t, exp(t), sin(t) at 0.
    rows = [[factorial(i)*s[i] for s in (t, exp, sine)] for i in (1, 2, 3)]
    (a, b, c), (d, e, f), (g, h, k) = rows
    check(a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g) == -1, "character rank")
    print("Series: degree 12, regular order 1, descent 2/3/7, "
          "sin^2+cos^2=1 through cutoff, determinant -1")


def negative_controls():
    # rho(s) = exp(-1/s) for s>0. P_n(1/s) rho(s) is the nth derivative.
    # In u=1/s the recurrence is P_(n+1)=u^2(P_n-P_n').
    p = [1]
    older = last = 0
    for n in range(ORDER+1):
        check(len(p) == 2*n+1 and p[-1] == 1, "flat recurrence degree")
        # Independent spot check with the product rule on s² rho'=rho.
        if n:
            check(sum(p) == (1-2*(n-1))*last - (n-1)*(n-2)*older, "flat jet at 1")
        older, last = last, sum(p)
        dp = [i*p[i] for i in range(1, len(p))] + [0]
        p = [0, 0] + [a-b for a, b in zip(p, dp)]

    def disconnected(x):
        if -2 < x < -1:
            return x, 1
        if 0 < x < 1:
            return F(0), 0
        raise ValueError("outside domain")

    check(disconnected(F(-3, 2))[1] == 1, "nonconstant component")
    for i in range(1, 16):
        z = F(i, 16)
        check(disconnected(z) == (0, 0), "constant component")
        check(z-1 < 0, "rho(z-1) must use zero branch")
        check(polynomial_jet((-z, 1), z) == (0, 1, 0), "adaptive test")
        check((z+1)**2 != z**2+1, "input and output translation")
    for x in (-2, -1, 0, 1):
        try:
            disconnected(x)
        except ValueError:
            continue
        raise ValueError("boundary accepted")
    print("Controls: flat recurrence 0..12, 15 zero-branch and adaptive tests, "
          "4 excluded endpoints")


if __name__ == "__main__":
    hermite()
    cutoff()
    shell_test()
    tangent()
    series_tests()
    negative_controls()
    print("PASS (finite instances only)")
