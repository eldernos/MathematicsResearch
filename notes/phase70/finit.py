"""CC-58 finite range: sign of the odd/even zero-frequency difference for x_k = sum d_4(n) 2^(-kn).

For every k in [K1, K2] encloses Z_0 (cut parity 0 = ODD digit positions) and Z_1 (EVEN positions)
and checks  Z_0 > Z_1 for even k,  Z_0 < Z_1 for odd k.

Model (phase69 Fourth.md, Ringer Thm 3.6 external input): after a cut of parity s the fraction is
{sum_{i>=1} 2^-i S_i}, S_i compound Poisson, odd mark u at rate (2/k) pi_{(s+i) mod 2, u}.
First bit = (S_1 + C) mod 2, C = floor(sum_{i>=2} 2^(1-i) S_i) independent of S_1, so
    Z_s = (1 + e^{-2 lambda_a} (2 Pr(C even) - 1)) / 2,   a = (s+1) mod 2,  lambda_a = (2/k) Pr(A=a).
C is computed from n columns i = n+1..2 with zero distant carry (C'), lower masses throughout,
plus a coupling charge e >= Pr(C != C'):
    new:  e <= E T * 2^-n * E 2^{s2(A_n)} <= (4 EU / 3k) 2^-n exp(n EU / k)          (n even)
    old:  e <= E T * prod_{i=2}^{n+1} r_{(s+i) mod 2},  r_a = (1 + e^{-2 lambda_a}) / 2.
T = distant carry into the block, E T <= (2/3)(2/k) EU.  EU from eu.py (rigorous).
Arithmetic: gmpy2 integers, vectors packed in W-bit fields, floor-by-Q and pair-halving by bit masks.
"""
import os
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gmpy2  # noqa: E402
from gmpy2 import mpz  # noqa: E402
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'phase69'))
from fourth import product, expneg, ensure  # noqa: E402  (frozen phase69 checker)
from eu import eu_upper  # noqa: E402

QB = 88
Q = 1 << QB
W = 184                       # field width in bits (fourth.py: 23 bytes); products <= Q^2 < 2^W
FIELD = (1 << W) - 1
_masks = {}


def repunit(base_bits, m):
    return ((mpz(1) << (base_bits * m)) - 1) // ((mpz(1) << base_bits) - 1)


def masks(m):
    """Masks for a product truncated to 2m fields that is halved to m fields."""
    if m in _masks:
        return _masks[m]
    low2m = (mpz(1) << (W * 2 * m)) - 1
    floor2m = ((mpz(1) << (W - QB)) - 1) * repunit(W, 2 * m)
    even2m = mpz(FIELD) * repunit(2 * W, m)
    stages = []
    s = 1
    while (1 << (s - 1)) < m:
        blk = 1 << (s + 1)
        nblk = -(-2 * m // blk)
        keep = ((mpz(1) << (W * (1 << s))) - 1) * repunit(W * blk, nblk)
        stages.append((W * (1 << (s - 1)), keep))
        s += 1
    lowm = (mpz(1) << (W * m)) - 1
    floorm = ((mpz(1) << (W - QB)) - 1) * repunit(W, m)
    _masks[m] = (low2m, floor2m, even2m, stages, lowm, floorm)
    return _masks[m]


def pack(v):
    return mpz(int.from_bytes(b''.join(int(a).to_bytes(W // 8, 'little') for a in v), 'little'))


def unpack(x, m):
    b = int(x).to_bytes(m * W // 8, 'little')
    return [int.from_bytes(b[j:j + W // 8], 'little') for j in range(0, len(b), W // 8)]


def mulq(x, y, m):
    """Fields j < m of floor((x*y)_j / Q), as a packed integer."""
    _, _, _, _, lowm, floorm = masks(m)
    return ((x * y) & lowm) >> QB & floorm


def step(v, c, m):
    """Carry law v (m fields) -> floor((carry + S)/2) law, S ~ column c; lower masses, floored."""
    low2m, floor2m, even2m, stages, _, _ = masks(m)
    t = ((v * c) & low2m) >> QB & floor2m
    x = (t & even2m) + ((t >> W) & even2m)
    for sh, keep in stages:
        x = (x | (x >> sh)) & keep
    return x & masks(m)[4]


def step_ref(v, c, m):
    """Unpacked reference (fourth.py arithmetic)."""
    t = [sum(v[i] * c[j - i] for i in range(max(0, j - m + 1), min(j, m - 1) + 1)) // Q for j in range(2 * m)]
    return [t[2 * j] + t[2 * j + 1] for j in range(m)]


def column(u, other, k):
    """Packed lower pmf of S (compound Poisson, odd marks), plus upper bound r on max parity mass."""
    m = len(u)
    low = F(2 * sum(u), k * Q)
    hi = F(2, k) - F(2 * sum(other), k * Q)
    ensure(0 < low <= hi <= 2, 'rates')
    vec = pack([int(Q * expneg(hi, 33))] + [0] * (m - 1))
    acc = vec
    for n in range(1, 24):
        g = pack([2 * x // (k * n) for x in u])
        vec = mulq(vec, g, m)
        acc = acc + vec
    s = sum(unpack(acc, m))
    ensure(s <= Q, 'column')
    return acc, (1 + expneg(2 * low, 36)) / 2, Q - s


def exp_up(y, mexp=30, bits=200):
    """Rational upper bound for exp(y), y >= 0: (1 - y/2^m)^(-2^m), squared with upward rounding."""
    D = 1 << bits
    z = 1 / (1 - F(y) / (1 << mexp))
    ensure(z > 0, 'exp')
    a = -(-z.numerator * D // z.denominator)
    for _ in range(mexp):
        a = -(-a * a // D)
    return F(a, D)


def ceilq(x, D=1 << 160):
    return F(-(-x.numerator * D // x.denominator), D)


def coupling(k, n, s, r, EU):
    ET = F(4, 3) * EU / k
    new = ET * F(1, 1 << n) * exp_up(n * EU / k)
    old = ET
    for i in range(2, n + 1 + 1):
        old = ceilq(old * r[(s + i) % 2])
    return min(new, old), new, old


def enclose(v, m, k, umass, a, e):
    """Interval for Z_s from carry law v (packed lower masses), first-bit class a, coupling e."""
    w = unpack(v, m)
    ev_m, od_m = sum(w[::2]), sum(w[1::2])
    rlo = 2 * F(umass[a], k * Q)
    rhi = F(2, k) - 2 * F(umass[1 - a], k * Q)
    kmin = expneg(2 * rhi, 37)
    kmax = expneg(2 * rlo, 36)
    ensure(0 < kmin <= kmax <= 1, 'exp enclosure')
    ev = 2 * (F(ev_m, Q) - e) - 1          # lower bound of 2 Pr(C even) - 1
    od = 1 - 2 * (F(od_m, Q) - e)          # upper bound of 2 Pr(C even) - 1
    lo = (1 + ev * (kmin if ev > 0 else kmax)) / 2
    hi = (1 + od * (kmax if od > 0 else kmin)) / 2
    return lo, hi, Q - ev_m - od_m


def choose_n(k, r, EU, nbig, target):
    if k >= 32:
        return nbig
    n = 2
    while True:
        e = min(coupling(k, n, s, r, EU)[0] for s in (0, 1))
        if e <= target:
            return n
        n += 2


def run_k(k, table, EU, nbig, target, flip=False):
    L = len(table[0])
    umass = [sum(table[0]), sum(table[1])]
    cols, r, defs = zip(*(column(table[a], table[1 - a], k) for a in (0, 1)))
    n = choose_n(k, r, EU, nbig, target)
    out = {}
    for s in (0, 1):
        v = pack([Q] + [0] * (L - 1))
        for i in range(n + 1, 1, -1):
            cls = (s + i + int(flip)) % 2
            v = step(v, cols[cls], L)
        e, new, old = coupling(k, n, s, r, EU)
        a = (s + 1 + int(flip)) % 2
        out[s] = enclose(v, L, k, umass, a, e) + (e,)
    return n, out, defs


def fmt(x):
    return x.numerator * 10 ** 10 // x.denominator


def fmtup(x):
    return -(-x.numerator * 10 ** 10 // x.denominator)


def tables(P, L):
    t = {}
    for par in (0, 1):
        t0 = time.time()
        t[par] = product(P, L, 2 - par)      # k=2 -> even table, k=1 -> odd table
        print('table parity', par, 'P', P, 'L', L, 'mass', sum(t[par][0]) + sum(t[par][1]), 'of', Q,
              file=sys.stderr, flush=True)
        print('  seconds', round(time.time() - t0, 1), file=sys.stderr, flush=True)
    return t


def selftest():
    import random
    from math import exp, factorial as fact
    rnd = random.Random(70)
    for m in (1, 2, 3, 5, 8, 13, 64, 129):
        for _ in range(3):
            v = [rnd.randrange(Q // m) for _ in range(m)]
            c = [rnd.randrange(Q // m) for _ in range(m)]
            ensure(unpack(step(pack(v), pack(c), m), m) == step_ref(v, c, m), 'packed step')
            got = unpack(mulq(pack(v), pack(c), m), m)
            ref = [sum(v[i] * c[j - i] for i in range(j + 1)) // Q for j in range(m)]
            ensure(got == ref, 'packed mul')
    for y in (F(0), F(1, 3), F(7), F(40)):
        e = exp_up(y)
        ensure(e >= sum(y ** j / F(fact(j)) for j in range(60)), 'exp_up lower')
        ensure(float(e) <= exp(float(y)) * (1 + 1e-6), 'exp_up tight')
    print('selftest packed step/mul vs direct, exp_up: ok')


def main():
    K1, K2 = int(sys.argv[1]), int(sys.argv[2])
    P = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    LS = int(sys.argv[4]) if len(sys.argv) > 4 else 16000      # marks/carries for k < 32
    LB = int(sys.argv[5]) if len(sys.argv) > 5 else 1024       # marks/carries for k >= 32
    nbig = int(sys.argv[6]) if len(sys.argv) > 6 else 40
    mode = sys.argv[7] if len(sys.argv) > 7 else 'check'       # check | flip | no2adic
    target = F(1, 10 ** 6)
    ensure(nbig % 2 == 0 and nbig >= 30, 'nbig even >= 30')
    selftest()
    EU, _ = eu_upper(20000)
    ensure(EU < 12, 'EU')
    print('EU <=', float(EU), 'mode', mode, 'P', P, 'LS', LS, 'LB', LB, 'nbig', nbig, flush=True)
    tab = tables(P, LS)
    if mode == 'no2adic':               # negative control: odd k uses the table without the 2-adic sign
        tab[1] = tab[0]
    fails = []
    for k in range(K1, K2 + 1):
        Lk = LS if k < 32 else LB
        table = [tab[k % 2][0][:Lk], tab[k % 2][1][:Lk]]
        n, out, defs = run_k(k, table, EU, nbig, target, flip=(mode == 'flip'))
        (lo0, hi0, miss0, e0), (lo1, hi1, miss1, e1) = out[0], out[1]
        ensure(0 <= lo0 <= hi0 <= 1 and 0 <= lo1 <= hi1 <= 1, 'order')
        ok = (lo0 > hi1) if k % 2 == 0 else (hi0 < lo1)
        gap = (lo0 - hi1) if k % 2 == 0 else (lo1 - hi0)
        dlo, dhi = lo0 - hi1, hi0 - lo1                   # Delta_k = Z_0 - Z_1
        print(k, n, Lk, 'e', float(max(e0, e1)), 'miss', float(F(max(miss0, miss1), Q)),
              'Zodd', fmt(lo0), fmtup(hi0), 'Zeven', fmt(lo1), fmtup(hi1),
              'kDelta/2', round(float(k * dlo / 2), 5), round(float(k * dhi / 2), 5),
              'gap', float(gap), 'OK' if ok else 'FAIL', flush=True)
        if not ok:
            fails.append(k)
    print('range', K1, K2, 'failures', len(fails), fails[:40])
    if mode == 'check':
        ensure(not fails, 'sign check failed')
        print('PASS')
    else:
        ensure(fails, 'negative control survived')
        print('NEGATIVE CONTROL REJECTED as expected')


if __name__ == '__main__':
    main()
