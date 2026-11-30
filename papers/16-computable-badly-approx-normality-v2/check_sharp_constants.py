#!/usr/bin/env python3
"""Independent finite checks of the sharp paired-shift Lagrange constants (Section 8).

Everything here is a finite computation with 120-digit decimal arithmetic or exact
rationals.  It supports, and does not prove, the written arguments.

    python3 -B check_sharp_constants.py

Exit status 0 means every assertion held.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product

getcontext().prec = 120
D = Decimal
S2, S5 = D(2).sqrt(), D(5).sqrt()
m = S2 - 1                      # [0; 2,2,2,...]
M = (S5 - 1) / 2                # [0; 1,1,1,...]
c0 = 2 / (4 + S5)               # claimed best universal constant for the paired shift
cinf = 2 / (1 + S5 + 2 * S2)    # claimed sharp constant for initial pair 11

# 1. Closed forms agree.
assert abs(c0 - 1 / (D(5) / 2 + M)) < D(10) ** -100
assert abs(cinf - 1 / (2 + m + M)) < D(10) ** -100
assert c0 < cinf
assert abs(m * (2 + m) - 1) < D(10) ** -100 and abs(M * (1 + M) - 1) < D(10) ** -100


def cf_value(digits, tail_digit):
    """[0; digits..., tail_digit repeated] truncated deep enough for 100-digit accuracy."""
    seq = list(digits) + [tail_digit] * 400
    x = D(0)
    for a in reversed(seq):
        x = 1 / (a + x)
    return x


def pair_digits(word):
    out = []
    for c in word:
        out += [c, c]
    return out


def min_product(x, qmax):
    """min over 1 <= q <= qmax of q * ||q x||, with the minimizing q."""
    best, arg = D(10), None
    for q in range(1, qmax + 1):
        t = q * x
        f = t - int(t)
        dist = min(f, 1 - f)
        v = q * dist
        if v < best:
            best, arg = v, q
    return best, arg


QMAX = 1500
worst_all, worst_11 = D(10), D(10)
for npairs in range(0, 8):
    for word in product((1, 2), repeat=npairs):
        for tail in (1, 2):
            digs = pair_digits(word) + [tail, tail]  # tail pairs are constant aa..., keep paired
            x = cf_value(digs, tail)
            v, q = min_product(x, QMAX)
            worst_all = min(worst_all, v)
            assert v >= c0 - D(10) ** -90, (word, tail, v)
            if len(word) >= 1 and word[0] == 1:
                worst_11 = min(worst_11, v)
                assert v > cinf, (word, tail, v)

# 2. The extremizer x = T_2(M) = [0; 2,2,1,1,1,...] attains c0 at q = 2.
x_star = cf_value([2, 2], 1)
v2 = 2 * min(abs(2 * x_star - 1), 1 - abs(2 * x_star - 1))
assert abs(v2 - c0) < D(10) ** -100, v2
b, qb = min_product(x_star, QMAX)
assert abs(b - c0) < D(10) ** -100 and qb == 2

# 3. Cylinders 1^{2k} 2^{2k}: the convergent product at the first digit of the first 22 pair
#    tends to cinf from above (initial pair 11, k pairs of 1 then k pairs of 2, then 11 ...).
prev = None
for k in range(1, 13):
    digs = pair_digits([1] * k + [2] * k + [1] * 3)
    x = cf_value(digs, 1)
    # convergents of x
    p0, q0, p1, q1 = 0, 1, 1, 0  # (p_{-1}, q_{-1}) placeholders, handled below
    pm1, qm1, p, q = 1, 0, 0, 1   # p_{-1}/q_{-1}, p_0/q_0
    n = 2 * k                     # pivot is a_{2k+1}: the convergent q_{2k}
    for a in digs[:n]:
        pm1, qm1, p, q = p, q, a * p + pm1, a * q + qm1
    prod_n = q * abs(q * x - p)
    assert prod_n > cinf
    prev = prod_n
gap = prev - cinf
assert gap < D("0.002"), gap

# 4. Exact rational spot check of the reciprocal formula 1/(q_n|q_n x - p_n|) = a_{n+1} + tail + reversed.
import random
random.seed(7)
for _ in range(50):
    n = random.randint(1, 12)
    digs = [random.choice((1, 2)) for _ in range(n + 30)]
    x = cf_value(digs, 1)
    pm1, qm1, p, q = 1, 0, 0, 1
    for a in digs[:n]:
        pm1, qm1, p, q = p, q, a * p + pm1, a * q + qm1
    lhs = 1 / (q * abs(q * x - p))
    tail = cf_value(digs[n + 1:], 1)
    rev = D(qm1) / D(q)
    rhs = digs[n] + tail + rev
    assert abs(lhs - rhs) < D(10) ** -60

print("c0   = 2/(4+sqrt5)         =", str(c0)[:22])
print("cinf = 2/(1+sqrt5+2sqrt2)  =", str(cinf)[:22])
print("minimum of q||qx|| over all paired prefixes of at most 7 pairs with constant tails (q<=%d):" % QMAX, str(worst_all)[:22])
print("minimum over words with initial pair 11:", str(worst_11)[:22])
print("k=12 transition product minus cinf: %.3e" % gap)
print("all assertions held")
