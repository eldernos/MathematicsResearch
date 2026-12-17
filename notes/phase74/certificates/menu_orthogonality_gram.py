"""Numerical check of the Gram/Bessel lemma (Lemma 5.3 of notes/phase74/Results.md).

Setting: offered levels s_1 < ... < s_i with menus E_s (subsets of
{0, q_{s,0}, ..., q_{s,3}}), a window W = [P, P+M) with P > 27*5^{s_i}+3 and
M a multiple of L_{s_i} = 4*5^(s_i - 1).  For every pair of choice tuples
r != r' the Gram entry G = (1/M) sum_{j in W} e(h 3^j (r - r')) is predicted
to equal c_{5^t}(h)/phi(5^t), t = top level where r, r' differ, which is 0
when t >= v_5(h)+2.  Consequently sum_r |D_r|^2 <= max row sum of |G|
<= prod_{s <= v_5(h)+1} m_s for every real x, where
D_r = (1/M) sum_{j in W} e(h 3^j (x - r)).

Exact rational arithmetic is used for every fractional part; complex floats
only for the final exponentials.  Tolerances are 1e-9.  Failures raise
SystemExit(1).
"""
import cmath
import random
from fractions import Fraction
from itertools import product

TAU = 2 * cmath.pi


def fail(msg):
    print("FAIL:", msg)
    raise SystemExit(1)


def pos(s, a):
    return 3 ** a * 5 ** s + a


def frac_level(s, a, j):
    """frac(3^j * q_{s,a}) for j > n_{s,a}, exact; a=None means 0."""
    if a is None:
        return Fraction(0)
    mod = 5 ** s
    return Fraction((2 * pow(3, j - pos(s, a), mod)) % mod, mod)


def ramanujan_ratio(t, h):
    v = 0
    hh = h
    while hh % 5 == 0:
        hh //= 5
        v += 1
    if v >= t:
        return 1.0
    if v == t - 1:
        return -5 ** (t - 1) / (4 * 5 ** (t - 1))
    return 0.0


def v5(h):
    v = 0
    while h % 5 == 0:
        h //= 5
        v += 1
    return v


def run_case(levels, menus, hs, xs, rng):
    smax = levels[-1]
    P = 27 * 5 ** smax + 4
    M = 4 * 5 ** (smax - 1)
    W = range(P, P + M)
    tuples = list(product(*menus))
    # fractional parts of 3^j r for each tuple
    fr = []
    for tup in tuples:
        row = []
        for j in W:
            f = sum((frac_level(s, a, j) for s, a in zip(levels, tup)),
                    Fraction(0)) % 1
            row.append(f)
        fr.append(row)
    report = []
    for h in hs:
        vec = [[cmath.exp(TAU * 1j * float((h * f) % 1)) for f in row]
               for row in fr]
        n = len(tuples)
        maxrow = 0.0
        for p in range(n):
            rs = 0.0
            for q in range(n):
                g = sum(vec[p][k] * vec[q][k].conjugate()
                        for k in range(M)) / M
                if p == q:
                    if abs(g - 1) > 1e-9:
                        fail("diag")
                    rs += 1
                    continue
                # top differing level
                t = max(s for s, a, b in zip(levels, tuples[p], tuples[q])
                        if a != b)
                pred = ramanujan_ratio(t, h)
                if abs(g - pred) > 1e-9:
                    fail("Gram entry levels=%s h=%d got %s pred %s"
                         % (levels, h, g, pred))
                rs += abs(g)
            maxrow = max(maxrow, rs)
        bound = 1
        for s, men in zip(levels, menus):
            if s <= v5(h) + 1:
                bound *= len(men)
        if maxrow > bound + 1e-9:
            fail("row sum %f exceeds bound %d" % (maxrow, bound))
        for name, xfrac in xs:
            tot = 0.0
            for p in range(n):
                d = sum(cmath.exp(TAU * 1j * float((h * (xfrac(j) - fr[p][k])) % 1))
                        for k, j in enumerate(W)) / M
                tot += abs(d) ** 2
            if tot > maxrow + 1e-9:
                fail("Bessel violated %s h=%d: %f > %f" % (name, h, tot, maxrow))
            report.append((tuple(levels), h, name, round(tot, 6),
                           round(maxrow, 6), bound))
    return report, P, M


def make_x(P, M, rng, levels, menus):
    E = P + M + 80
    A = rng.randrange(3 ** E)
    rand = lambda j: Fraction(A % 3 ** (E - j), 3 ** (E - j))
    # log 2 = sum_{m odd} 2/(m 3^m): floor(3^E log 2) up to error < E
    acc = 0
    m = 1
    while m <= E + 5:
        acc += (2 * 3 ** (E - m)) // m if m <= E else 0
        m += 2
    log2 = lambda j: Fraction(acc % 3 ** (E - j), 3 ** (E - j))
    # adversarial: x equal to one of the r (the first tuple of the menus)
    tup = tuple(men[-1] for men in menus)
    adv = lambda j: sum((frac_level(s, a, j) for s, a in zip(levels, tup)),
                        Fraction(0)) % 1
    return [("random", rand), ("log2_trunc", log2), ("adversarial", adv)]


def main():
    rng = random.Random(20261215)
    full = [None, 0, 1, 2, 3]
    cases = [
        ([1, 2], [full, full]),
        ([1, 3], [full, full]),
        ([2, 3], [full, [None, 2]]),
        ([1, 2, 3], [full, [None, 0, 3], full]),
    ]
    allrep = []
    for levels, menus in cases:
        smax = levels[-1]
        P = 27 * 5 ** smax + 4
        M = 4 * 5 ** (smax - 1)
        xs = make_x(P, M, rng, levels, menus)
        rep, P, M = run_case(levels, menus, [1, 2, 5, 7, 25], xs, rng)
        allrep.extend(rep)
        print("case levels=%s menus=%s window=[%d,%d) tuples=%d ok"
              % (levels, [len(m) for m in menus], P, P + M,
                 len(list(product(*menus)))))
    for r in allrep:
        print("levels=%s h=%d x=%s sum|D|^2=%s maxrow=%s bound=%d" % r)
    print("gram_check: all Gram entries match Ramanujan prediction; "
          "Bessel bound holds in %d (case,h,x) instances" % len(allrep))


if __name__ == "__main__":
    main()
