#!/usr/bin/env python3
"""Phase 51 Wave I lane W1-W1 (Protected Wildcard #1, Opus).

Pisot-base gap absorption and the golden-/silver-ratio digits of the
Fibonacci, Lucas and Pell theta-Lambert constants.

Exact integer / fractions.Fraction arithmetic only (no floats, no assert).
Output is deterministic and identical under `python -B` and `python -B -O`.

Notation: alpha = alpha_P is the root > 1 of x^2 - P x - 1 (P >= 1), so
alpha_1 = phi and alpha_2 = 1 + sqrt 2.  An element a + b*alpha of Z[alpha]
is stored as the integer pair (a, b).  Real comparisons are decided exactly
(sign of (2a + bP) + b sqrt(D), D = P^2 + 4, by comparing integer squares).

Sections
  S1  exact Z[alpha] arithmetic sanity, R* = alpha + 1, norm identity
  S2  absorbing set F_P = {0, 1/alpha, 1 - 1/alpha}, T^2(F_P) = 0  (P <= 300)
  S3  Lucas-sequence identities 1/U_{2n-1}, 1/V_{2n}, 1/(alpha^n + alpha^-n)
  S4  theta-Lambert coefficient identities, Jacobi r_2, nonnegativity,
      support characterisation, partial-sum bound C(N) <= N, odd-S gap lemma
  S5  certified greedy alpha-expansions of the theta-Lambert constants
      (interval enclosures), Lemma 1, per-gap bound, good-gap digits,
      admissibility, value cross-check against the direct reciprocal sums
  S6  contrast: reciprocal Fibonacci constant psi in base phi (finite only)
  S7  sharpness: signed counterexample, Jensen log-factor examples,
      base phi^2 absorbing fixed point (method barrier)
"""

import hashlib
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import isqrt

OUT = []
NCHECK = [0]


def emit(line=""):
    OUT.append(line)
    sys.stdout.write(line + "\n")


def need(cond, msg):
    NCHECK[0] += 1
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)


# ----------------------------------------------------------------------------
# Exact arithmetic in Z[x], x^2 = p x + q (q = +1 or -1)
# ----------------------------------------------------------------------------


def qmul(u, v, p, q):
    a, b = u
    c, d = v
    return (a * c + q * b * d, a * d + b * c + p * b * d)


def qadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def qsub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def qconj(u, p):
    # x' = p - x
    a, b = u
    return (a + b * p, -b)


def qnorm(u, p, q):
    a, b = u
    return a * a + p * a * b - q * b * b


def isq(n):
    r = isqrt(n)
    return r * r == n


def qsign(u, p, q):
    a, b = u
    D = p * p + 4 * q
    s = 2 * a + b * p
    if b == 0:
        return (s > 0) - (s < 0)
    sb = 1 if b > 0 else -1
    if s == 0 or (s > 0) == (b > 0):
        return sb
    if s * s > b * b * D:
        return 1 if s > 0 else -1
    return sb


def qlt(u, v, p, q):
    return qsign(qsub(u, v), p, q) < 0


def qfloor(u, p, q):
    a, b = u
    D = p * p + 4 * q
    if b == 0:
        return a
    if b > 0:
        f = isqrt(b * b * D)
    else:
        f = -isqrt(b * b * D) - 1
    return (2 * a + b * p + f) // 2


def qpow(u, n, p, q):
    r = (1, 0)
    for _ in range(n):
        r = qmul(r, u, p, q)
    return r


def qinv_x(p, q):
    # 1/x = (x - p)/q
    return (-p * q, q)


def qnegpow(n, p, q):
    return qpow(qinv_x(p, q), n, p, q)


def qT(z, p, q):
    w = qmul((0, 1), z, p, q)
    d = qfloor(w, p, q)
    return (w[0] - d, w[1]), d


def exact_greedy(y, nsteps, p, q):
    """Greedy beta-digits of an exact element y in Z[x] with 0 <= y < 1."""
    need(qsign(y, p, q) >= 0 and qlt(y, (1, 0), p, q), "exact greedy start in [0,1)")
    digs = []
    z = y
    for _ in range(nsteps):
        z, d = qT(z, p, q)
        digs.append(d)
    return digs, z


def frac_dec(fr, nd):
    """Exact decimal string of a nonnegative Fraction truncated to nd places."""
    n, d = fr.numerator, fr.denominator
    ip = n // d
    r = n - ip * d
    s = []
    for _ in range(nd):
        r *= 10
        s.append(str(r // d))
        r %= d
    return str(ip) + "." + "".join(s)


# ----------------------------------------------------------------------------
# S1  arithmetic sanity
# ----------------------------------------------------------------------------
emit("== S1 exact Z[alpha] arithmetic, alpha^2 = P alpha + 1 ==")
for P in range(1, 301):
    D = P * P + 4
    need(not isq(D), "D nonsquare P=%d" % P)
    al = (0, 1)
    ai = qinv_x(P, 1)
    need(qmul(al, ai, P, 1) == (1, 0), "alpha * alpha^-1 = 1, P=%d" % P)
    # R* = P alpha/(alpha - 1) = alpha + 1  <=>  P alpha = (alpha+1)(alpha-1)
    need(qmul((1, 1), (-1, 1), P, 1) == (0, P), "R* = alpha + 1, P=%d" % P)
    # alpha' = -1/alpha
    need(qconj(al, P) == qsub((0, 0), ai), "alpha' = -1/alpha, P=%d" % P)
    need(qnorm(al, P, 1) == -1, "N(alpha) = -1, P=%d" % P)
    # alpha in (P, P+1)
    need(qlt((P, 0), al, P, 1) and qlt(al, (P + 1, 0), P, 1), "P < alpha < P+1, P=%d" % P)
    # sqrt(D) = alpha + 1/alpha  (so (alpha + 1/alpha)^2 = D)
    sd = qadd(al, ai)
    need(qmul(sd, sd, P, 1) == (D, 0), "(alpha+1/alpha)^2 = D, P=%d" % P)
    # norm multiplicativity spot check
    u, v = (3, -2), (-5, 7)
    need(qnorm(qmul(u, v, P, 1), P, 1) == qnorm(u, P, 1) * qnorm(v, P, 1), "norm mult P=%d" % P)
emit("P = 1..300: D nonsquare, 1/alpha = alpha - P, R* = P alpha/(alpha-1) = alpha + 1,")
emit("  alpha' = -1/alpha, N(alpha) = -1, P < alpha < P+1, sqrt(D) = alpha + 1/alpha: ok")

# ----------------------------------------------------------------------------
# S2  absorbing set
# ----------------------------------------------------------------------------
emit("")
emit("== S2 absorbing set F_P = {z in Z[alpha] : 0 <= z < 1, |z'| <= R*+1 = alpha+2} ==")
for P in range(1, 301):
    al = (0, 1)
    ai = qinv_x(P, 1)
    R1 = (2, 1)  # alpha + 2
    D = P * P + 4
    # |b| sqrt(D) = |z - z'| < 1 + alpha + 2 and alpha + 3 < 5 sqrt(D): enumerate |b| <= 6
    need(25 * D > (P + 4) * (P + 4), "alpha + 3 < P + 4 < 5 sqrt(D), P=%d" % P)
    found = []
    for b in range(-6, 7):
        lo = min(-b * P, -b * (P + 1)) - 3
        hi = max(-b * P, -b * (P + 1)) + 4
        for a in range(lo, hi + 1):
            z = (a, b)
            if qsign(z, P, 1) < 0 or not qlt(z, (1, 0), P, 1):
                continue
            zc = qconj(z, P)
            if qlt(R1, zc, P, 1) or qlt(zc, (-R1[0], -R1[1]), P, 1):
                continue
            found.append(z)
    one_minus = qsub((1, 0), ai)
    need(sorted(found) == sorted([(0, 0), ai, one_minus]), "F_P = {0,1/a,1-1/a} P=%d got %r" % (P, found))
    # T(1/alpha) = 0 with digit 1; T(1 - 1/alpha) = 1/alpha with digit P-1
    t1, d1 = qT(ai, P, 1)
    t2, d2 = qT(one_minus, P, 1)
    need(t1 == (0, 0) and d1 == 1, "T(1/alpha)=0 P=%d" % P)
    need(t2 == ai and d2 == P - 1, "T(1-1/alpha)=1/alpha P=%d" % P)
    # invariance: |T(z)'| <= |z'|/alpha + P <= alpha + 2 (P + 1 + 2/alpha <= alpha + 2)
    need(not qlt(R1, qadd((P + 1, 0), qmul((2, 0), ai, P, 1)), P, 1), "invariance P=%d" % P)
    if P <= 3:
        emit("  P=%d: F_P = {0, 1/alpha, 1-1/alpha}; T(1/alpha)=0 (digit 1), T(1-1/alpha)=1/alpha (digit %d)"
             % (P, P - 1))
emit("P = 1..300: F_P = {0, 1/alpha, 1 - 1/alpha} and T^2(F_P) = {0}: ok  (L_P = 2)")

# ----------------------------------------------------------------------------
# S3  Lucas-sequence identities
# ----------------------------------------------------------------------------
emit("")
emit("== S3 Lucas-sequence identities in Z[alpha] ==")
for P in range(1, 11):
    ai = qinv_x(P, 1)
    U = [0, 1]
    V = [2, P]
    for n in range(2, 80):
        U.append(P * U[-1] + U[-2])
        V.append(P * V[-1] + V[-2])
    sd = qadd((0, 1), ai)
    for j in range(1, 70):
        apj = qpow((0, 1), j, P, 1)
        amj = qpow(ai, j, P, 1)
        if j % 2 == 1:
            # alpha^j + alpha^-j = sqrt(D) U_j  (j odd)
            need(qadd(apj, amj) == qmul((U[j], 0), sd, P, 1), "odd U identity P=%d j=%d" % (P, j))
        else:
            need(qadd(apj, amj) == (V[j], 0), "even V identity P=%d j=%d" % (P, j))
emit("P = 1..10, j < 70: alpha^j + alpha^-j = sqrt(D) U_j (j odd), = V_j (j even): ok")
emit("  hence 1/U_{2n-1} = sqrt(D) sum_k (-1)^k alpha^{-(2n-1)(2k+1)},")
emit("        1/V_{2n}   = sum_k (-1)^k alpha^{-2n(2k+1)},  1/(alpha^n+alpha^-n) = sum_k (-1)^k alpha^{-n(2k+1)}")

# ----------------------------------------------------------------------------
# S4  coefficient identities
# ----------------------------------------------------------------------------
emit("")
emit("== S4 theta-Lambert coefficients c(m) = sum_{d|m} chi_4(d) ==")
NC = 9000


def chi4(d):
    return 1 if d % 4 == 1 else (-1 if d % 4 == 3 else 0)


cc = [0] * (NC + 1)
for d in range(1, NC + 1):
    ch = chi4(d)
    if ch:
        for m in range(d, NC + 1, d):
            cc[m] += ch
tau = [0] * (NC + 1)
for d in range(1, NC + 1):
    for m in range(d, NC + 1, d):
        tau[m] += 1


def oddpart(m):
    while m % 2 == 0:
        m //= 2
    return m


NI = 3000
# double-series coefficients
cU = [0] * (NI + 1)
cV = [0] * (NI + 1)
cPsi = [0] * (NI + 1)
for n in range(1, NI + 1):
    k = 0
    while n * (2 * k + 1) <= NI:
        m = n * (2 * k + 1)
        cV[m] += (-1) ** k
        cPsi[m] += (-1) ** (n * k)
        if n % 2 == 1:
            cU[m] += (-1) ** k
        k += 1
for m in range(1, NI + 1):
    if m % 2 == 1:
        need(cU[m] == cc[m], "U-series coefficient m=%d" % m)
        need(cPsi[m] == cc[m], "psi odd coefficient m=%d" % m)
    else:
        need(cU[m] == 0, "U-series even m=%d" % m)
        need(cPsi[m] == tau[oddpart(m)], "psi even coefficient m=%d" % m)
    need(cV[m] == cc[m], "V/W-series coefficient m=%d" % m)
emit("m <= %d: [alpha^-m] sum_{n,k} (-1)^k alpha^{-(2n-1)(2k+1)} = c(m) (m odd), 0 (m even);" % NI)
emit("         [q^m] sum_{n,k} (-1)^k q^{n(2k+1)} = c(m);  psi/sqrt5 coefficient = c(m) (m odd), tau(odd part) (m even): ok")
# Jacobi r_2
r2 = [0] * (NI + 1)
for x in range(-60, 61):
    for y in range(-60, 61):
        s = x * x + y * y
        if 1 <= s <= NI:
            r2[s] += 1
for m in range(1, NI + 1):
    need(r2[m] == 4 * cc[m], "Jacobi r_2 = 4c m=%d" % m)
emit("m <= %d: r_2(m) = 4 c(m) (Jacobi, finite check): ok" % NI)


def in_S(m):
    k = m
    p = 2
    while p * p <= k:
        if k % p == 0:
            e = 0
            while k % p == 0:
                k //= p
                e += 1
            if p % 4 == 3 and e % 2 == 1:
                return False
        p += 1
    if k > 1 and k % 4 == 3:
        return False
    return True


Csum = 0
for m in range(1, NC + 1):
    need(cc[m] >= 0, "c(m) >= 0 m=%d" % m)
    if m <= NI:
        need((cc[m] > 0) == in_S(m), "support = S m=%d" % m)
    Csum += cc[m]
    need(Csum <= m, "C(N) <= N at N=%d" % m)
emit("m <= %d: c(m) >= 0, sum_{m<=N} c(m) <= N; m <= %d: c(m) > 0 iff m in S (primes 3 mod 4 to even power): ok" % (NC, NI))
# odd-S gap lemma: next odd element of S after a lies within 4 sqrt2 (a+1)^(1/4) + 5
odds = [m for m in range(1, NC + 1, 2) if cc[m] > 0]
worst = Fraction(0)
for i in range(len(odds) - 1):
    a, b = odds[i], odds[i + 1]
    g = b - a - 5
    if g > 0:
        need(g ** 4 <= 1024 * (a + 1), "odd-S gap lemma a=%d b=%d" % (a, b))
        r = Fraction(g ** 4, a + 1)
        if r > worst:
            worst = r
need(all(m % 4 == 1 for m in odds), "odd elements of S are 1 mod 4")
emit("odd S up to %d: consecutive gaps b - a <= 4 sqrt(2) (a+1)^(1/4) + 5 (max (g-5)^4/(a+1) = %s <= 1024): ok"
     % (NC, frac_dec(worst, 3)))

# ----------------------------------------------------------------------------
# S5  certified greedy alpha-expansions
# ----------------------------------------------------------------------------
emit("")
emit("== S5 certified greedy alpha-expansions (interval enclosures, scale 2^W) ==")
W = 360


class Base(object):
    def __init__(self, P):
        self.P = P
        D = P * P + 4
        s = isqrt(D << (2 * W))
        self.alo = ((P << W) + s) >> 1
        self.ahi = ((P << W) + s + 2) >> 1
        need(self.alo < self.ahi, "alpha enclosure")
        il = self.alo - (P << W)
        ih = self.ahi - (P << W)
        self.plo = [1 << W, il]
        self.phi = [1 << W, ih]
        H = 1
        while self.phi[-1] > (1 << (W - 300)):
            self.plo.append((self.plo[-1] * il) >> W)
            self.phi.append(-((-self.phi[-1] * ih) >> W))
            H += 1
        self.H = H

    def val(self, z):
        a, b = z
        if b >= 0:
            return (a << W) + b * self.alo, (a << W) + b * self.ahi
        return (a << W) + b * self.ahi, (a << W) + b * self.alo

    def ceillog(self, xhi):
        # smallest j >= 0 with alpha_lo^j >= xhi (scaled)  (an upper estimate of ceil(log_alpha X))
        p = 1 << W
        j = 0
        while p < xhi:
            p = (p * self.alo) >> W
            j += 1
        return j


def tail_hi(B, u):
    # sum_{j>H} c_{u+j} alpha^{-j} with c_N <= 2N:  <= 2 alpha^{-H} (2(u+H) + 5)
    return B.phi[B.H] * 2 * (2 * (u + B.H) + 5) + 1


def run_family(name, P, coef, M, direct, checkpoints):
    B = Base(P)
    H = B.H
    supp = [N for N in range(1, len(coef)) if coef[N] > 0]
    need(len(coef) > M + H + 2, "coefficient range %s" % name)
    for N in range(1, len(coef)):
        need(0 <= coef[N] <= 2 * N, "c_N <= 2N %s N=%d" % (name, N))

    def eps(u):
        i = bisect_right(supp, u)
        j = bisect_right(supp, u + H)
        lo = 0
        hi = 0
        for N in supp[i:j]:
            lo += coef[N] * B.plo[N - u]
            hi += coef[N] * B.phi[N - u]
        return lo, hi + tail_hi(B, u)

    def sminus(u):
        i = bisect_left(supp, u - H)
        j = bisect_right(supp, u)
        lo = 0
        hi = 0
        for N in supp[i:j]:
            lo += coef[N] * B.plo[u - N]
            hi += coef[N] * B.phi[u - N]
        if u - H > 1:
            hi += B.phi[H] * 2 * (2 * u + 5) + 1
        return lo, hi

    def splus(u):
        i = bisect_left(supp, u)
        j = bisect_right(supp, u + H)
        lo = 0
        hi = 0
        for N in supp[i:j]:
            lo += coef[N] * B.plo[N - u]
            hi += coef[N] * B.phi[N - u]
        return lo, hi + tail_hi(B, u)

    # value of y = sum c_N alpha^-N  and cross-check with the direct reciprocal sum
    e0lo, e0hi = eps(0)
    need(e0hi < (1 << W), "y < 1 for %s" % name)
    K = direct[1]
    vlo, vhi = e0lo, e0hi
    for _ in range(K):
        vlo = (vlo * B.alo) >> W
        vhi = -((-vhi * B.ahi) >> W)
    dlo, dhi = direct[0]
    need(dlo <= vhi and vlo <= dhi, "value cross-check %s" % name)
    agree = min(vhi, dhi) - max(vlo, dlo)
    width = max(vhi, dhi) - min(vlo, dlo)
    need(width < (1 << (W - 240)), "value enclosure width %s" % name)
    emit("%s (P=%d): alpha^-%d * constant = sum c_N alpha^-N; direct sum and alpha-series agree to < 2^-240,"
         % (name, P, K))
    emit("    constant = %s..." % frac_dec(Fraction(vlo, 1 << W), 30))

    z = (0, 0)
    digits = [None]
    zstates = [z]
    lem1_ok = 0
    for u in range(0, M):
        elo, ehi = eps(u)
        zlo, zhi = B.val(z)
        need(zlo + elo >= 0 and zhi + ehi < (1 << W), "T^u y in [0,1) %s u=%d" % (name, u))
        # Lemma 1: |z'_u| <= alpha + 1 + S^-(u)
        zc = qconj(z, P)
        clo, chi_ = B.val(zc)
        mag = max(chi_, -clo)
        smlo, _smhi = sminus(u)
        need(mag <= B.alo + (1 << W) + smlo, "Lemma 1 %s u=%d" % (name, u))
        lem1_ok += 1
        w = qmul((0, 1), z, P, 1)
        wlo, whi = B.val(w)
        L = wlo + ((B.alo * elo) >> W)
        Uv = whi + (-((-B.ahi * ehi) >> W))
        d = L >> W
        need((Uv >> W) == d, "digit unambiguous %s u=%d" % (name, u))
        need(0 <= d <= P, "digit range %s" % name)
        digits.append(d)
        z = (w[0] + coef[u + 1] - d, w[1])
        zstates.append(z)
    # admissibility: digit P is followed by 0
    for k in range(1, M):
        if digits[k] == P:
            need(digits[k + 1] == 0, "admissible %s k=%d" % (name, k))
    # per-gap bound and good-gap digits
    sup_in = [N for N in supp if N <= M]
    gaps = [(0, sup_in[0])] + [(sup_in[i], sup_in[i + 1]) for i in range(len(sup_in) - 1)]
    PA_hi = P * B.ahi
    worst_slack = None
    ngood = 0
    sumB = 0
    for (N0, N1) in gaps:
        nz = sum(1 for k in range(N0 + 1, N1 + 1) if digits[k] != 0)
        if N0 == 0:
            j0 = 0
            A_hi = B.ahi + (1 << W)
        else:
            _l, smh = sminus(N0)
            j0 = B.ceillog(smh)
            A_hi = B.ahi + (1 << W) + smh
        _l, sph = splus(N1)
        Lam = B.ceillog(((sph * (PA_hi + A_hi)) >> W) + 1)
        bound = j0 + 3 + Lam
        sumB += bound
        need(nz <= bound, "per-gap bound %s gap=(%d,%d) nz=%d bound=%d" % (name, N0, N1, nz, bound))
        slack = bound - nz
        if worst_slack is None or slack < worst_slack:
            worst_slack = slack
        if N1 - N0 > j0 + 2 + Lam:
            ngood += 1
            need(nz >= 1, "good gap has a nonzero digit %s gap=(%d,%d)" % (name, N0, N1))
            # and the zero state is reached: z = 0 at N0 + j0 + 2
            need(zstates[N0 + j0 + 2] == (0, 0), "zero state reached %s gap=(%d,%d)" % (name, N0, N1))
    emit("    H=%d, %d digits certified; Lemma 1 |z'_u| <= alpha+1+S^-(u) at %d positions; admissible" % (H, M, lem1_ok))
    emit("    %d gaps: nz <= j0 + 3 + ceil log_alpha(S^+(N1)(P alpha + A)) everywhere (min slack %d);"
         % (len(gaps), worst_slack))
    emit("    %d good gaps (N1 - N0 > j0 + 2 + Lambda): each reaches z = 0 and contains a nonzero digit" % ngood)
    rows = []
    for Mc in checkpoints:
        Z = sum(1 for k in range(1, Mc + 1) if digits[k] != 0)
        s = sum(1 for N in supp if N <= Mc)
        rows.append((Mc, Z, s))
        emit("    M=%5d: Z(M)=%5d nonzero digits, s(M)=%5d support points, Z/M=%s, Z/s=%s"
             % (Mc, Z, s, frac_dec(Fraction(Z, Mc), 4), frac_dec(Fraction(Z, s), 3)))
    return digits, rows


def direct_enclosure(terms_lo, terms_hi, tail_frac):
    lo = sum(terms_lo, Fraction(0))
    hi = sum(terms_hi, Fraction(0)) + tail_frac
    return (lo.numerator << W) // lo.denominator, -((-(hi.numerator << W)) // hi.denominator)


def lucas(P, n):
    U = [0, 1]
    V = [2, P]
    while len(U) <= n:
        U.append(P * U[-1] + U[-2])
        V.append(P * V[-1] + V[-2])
    return U, V


def sqrtD_bounds(P):
    D = P * P + 4
    s = isqrt(D << (2 * W))
    return Fraction(s, 1 << W), Fraction(s + 1, 1 << W)


MAXPOS = 6600


def fam_U(P, K):
    # Lambda_P = sum 1/U_{2n-1} = sum_{m odd} c(m)(alpha^{1-m} + alpha^{-1-m}); y = alpha^-K Lambda_P
    co = [0] * (MAXPOS + 1)
    for m in range(1, NC + 1, 2):
        for N in (m - 1 + K, m + 1 + K):
            if 1 <= N <= MAXPOS:
                co[N] += cc[m]
    U, V = lucas(P, 900)
    tl = [Fraction(1, U[2 * n - 1]) for n in range(1, 400)]
    dirr = direct_enclosure(tl, tl, Fraction(4, U[799]))
    return co, (dirr, K)


def fam_V(P):
    co = [0] * (MAXPOS + 1)
    for N in range(1, NC + 1):
        if 2 * N <= MAXPOS:
            co[2 * N] += cc[N]
    U, V = lucas(P, 900)
    tl = [Fraction(1, V[2 * n]) for n in range(1, 400)]
    dirr = direct_enclosure(tl, tl, Fraction(4, V[800]))
    return co, (dirr, 0)


def fam_W(P, K):
    # W_P = sum 1/(alpha^n + alpha^-n) = sum_N c(N) alpha^-N
    co = [0] * (MAXPOS + 1)
    for N in range(1, NC + 1):
        if 1 <= N + K <= MAXPOS:
            co[N + K] += cc[N]
    U, V = lucas(P, 900)
    slo, shi = sqrtD_bounds(P)
    tlo, thi = [], []
    for n in range(1, 700):
        if n % 2 == 0:
            tlo.append(Fraction(1, V[n]))
            thi.append(Fraction(1, V[n]))
        else:
            tlo.append(1 / (shi * U[n]))
            thi.append(1 / (slo * U[n]))
    dirr = direct_enclosure(tlo, thi, Fraction(4, U[700]))
    return co, (dirr, K)


CKS = [500, 1000, 2000, 4000, 6000]
emit("Families (alpha = alpha_P, c(m) = sum_{d|m} chi_4(d) = r_2(m)/4):")
emit("  W_P = sum_{n>=1} 1/(alpha^n + alpha^-n) = sum_N c(N) alpha^-N            (support S)")
emit("  V*_P = sum_{n>=1} 1/V_{2n}(P)          = sum_N c(N) alpha^-2N           (support 2S)")
emit("  U_P = sum_{n>=1} 1/U_{2n-1}(P)        = (alpha + 1/alpha) sum_{m odd} c(m) alpha^-m  (support S_odd +- 1)")
res = {}
co, dr = fam_W(1, 1)
res["W_1"] = run_family("W_1 = sum 1/(phi^n+phi^-n) [= sum_{n even} 1/L_n + sum_{n odd} 1/(sqrt5 F_n)]", 1, co, 6000, dr, CKS)
co, dr = fam_V(1)
res["V_1"] = run_family("V*_1 = sum 1/L_{2n} (Landau)", 1, co, 6000, dr, CKS)
co, dr = fam_U(1, 2)
res["U_1"] = run_family("U_1 = sum 1/F_{2n-1} (Landau)", 1, co, 6000, dr, CKS)
co, dr = fam_U(2, 1)
res["U_2"] = run_family("U_2 = sum 1/P_{2n-1} (Pell)", 2, co, 6000, dr, CKS)
co, dr = fam_W(2, 1)
res["W_2"] = run_family("W_2 = sum 1/((1+sqrt2)^n + (1+sqrt2)^-n)", 2, co, 6000, dr, CKS)
emit("(Z(M), s(M) are finite measurements only; the asymptotic order is the paper theorem.)")

# ----------------------------------------------------------------------------
# S6  contrast: psi in base phi
# ----------------------------------------------------------------------------
emit("")
emit("== S6 contrast: reciprocal Fibonacci constant psi = sum 1/F_n in base phi (finite measurement) ==")
Kpsi = 3
co = [0] * (MAXPOS + 1)
for m in range(1, NC + 1):
    cm = cc[m] if m % 2 == 1 else tau[oddpart(m)]
    for N in (m - 1 + Kpsi, m + 1 + Kpsi):
        if 1 <= N <= MAXPOS:
            co[N] += cm
Ufib, _V = lucas(1, 900)
tl = [Fraction(1, Ufib[n]) for n in range(1, 700)]
drp = (direct_enclosure(tl, tl, Fraction(4, Ufib[700])), Kpsi)
res["psi"] = run_family("psi = (phi + 1/phi) sum_m c*(m) phi^-m  (BC-42)", 1, co, 3000, drp, [500, 1000, 2000, 3000])
emit("psi: the even-position coefficients tau(odd part of m) >= 1 have full density, so (H3) fails and")
emit("     Theorem A says nothing.  At this finite scale Z/M does NOT visibly separate psi from W_1, U_1:")
emit("     the proved decay for W_1, V*_1, U_1 is only of order (log log M)/sqrt(log M).  No claim about psi.")

# ----------------------------------------------------------------------------
# S7  sharpness and barriers
# ----------------------------------------------------------------------------
emit("")
emit("== S7 sharpness and method barriers ==")
P1 = 1
ai1 = qinv_x(1, 1)
# (a) 1 - phi^{-2b} = sum_{j=1}^b phi^{-(2j-1)}
for b in range(1, 201):
    lhs = qsub((1, 0), qnegpow(2 * b, 1, 1))
    rhs = (0, 0)
    for j in range(1, b + 1):
        rhs = qadd(rhs, qnegpow(2 * j - 1, 1, 1))
    need(lhs == rhs, "1 - phi^-2b identity b=%d" % b)
emit("(a) 1 - phi^{-2b} = sum_{j<=b} phi^{-(2j-1)} exactly for b <= 200")
# signed counterexample x = sum_k (phi^{-k^2} - phi^{-(k^2+2k)})
Ksig = 22
y = (0, 0)
for k in range(1, Ksig + 1):
    y = qadd(y, qsub(qnegpow(k * k, 1, 1), qnegpow(k * k + 2 * k, 1, 1)))
nlen = Ksig * Ksig + 2 * Ksig + 4
digs, zend = exact_greedy(y, nlen, 1, 1)
pred = [0] * nlen
for k in range(1, Ksig + 1):
    for j in range(1, k + 1):
        pred[k * k + 2 * j - 2] = 1  # position k^2 + 2j - 1 (1-indexed)
need(digs == pred and zend == (0, 0), "signed counterexample digits")
ones = sum(digs)
need(ones == Ksig * (Ksig + 1) // 2, "signed counterexample ones")
need(all(not (digs[i] == 1 and digs[i + 1] == 1) for i in range(nlen - 1)), "no 11")
emit("(b) signed sparse counterexample, truncation k <= %d: exact greedy phi-digits = predicted (10)^k blocks;" % Ksig)
emit("    %d ones among the first %d digits from %d signed coefficients (+-1)  [ones/positions = %s]"
     % (ones, Ksig * Ksig + 2 * Ksig, 2 * Ksig, frac_dec(Fraction(ones, Ksig * Ksig + 2 * Ksig), 4)))
# (c) Jensen log-factor examples: c = sum_{i<=t} L_{4i}, x = sum_j c phi^{-jg}
Uf, Lf = lucas(1, 400)
for i in range(1, 60):
    need(qadd(qpow((0, 1), 4 * i, 1, 1), qnegpow(4 * i, 1, 1)) == (Lf[4 * i], 0), "L_4i identity i=%d" % i)
for (g, t, J) in [(12, 1, 30), (20, 2, 25), (40, 4, 15), (66, 8, 8), (130, 16, 5)]:
    c = sum(Lf[4 * i] for i in range(1, t + 1))
    y = (0, 0)
    for j in range(1, J + 1):
        y = qadd(y, qmul((c, 0), qnegpow(j * g, 1, 1), 1, 1))
    nlen = J * g + 4 * t + 3
    digs, zend = exact_greedy(y, nlen, 1, 1)
    pred = [0] * nlen
    for j in range(1, J + 1):
        for i in range(1, t + 1):
            pred[j * g - 4 * i - 1] = 1
            pred[j * g + 4 * i - 1] = 1
    need(digs == pred and zend == (0, 0), "L_4i block digits g=%d t=%d" % (g, t))
    emit("(c) g=%3d t=%2d: c = sum_{i<=t} L_{4i} = %d; exact greedy digits of sum_{j<=%d} c phi^{-jg} are the"
         % (g, t, c, J))
    emit("    predicted ones at jg +- 4i: %d ones per support point (c <= phi^{4t}/(1 - phi^-4) + 1)" % (2 * t))
# (d) base phi^2 barrier: beta^2 = 3 beta - 1, z* = beta - 2 = 1/phi
pb, qb = 3, -1
zs = (-2, 1)
tz, dz = qT(zs, pb, qb)
need(tz == zs and dz == 1, "T_beta fixes beta - 2")
need(qsign(zs, pb, qb) > 0 and qlt(zs, (1, 0), pb, qb), "beta - 2 in (0,1)")
# R*_beta = 2 beta/(beta - 1) = 2 phi = 2 beta - 2 ; |z*'| = phi < R*_beta
zc = qconj(zs, pb)
need(qmul((2, 0), qsub((0, 1), (1, 0)), pb, qb) == (-2, 2), "2 phi = 2 beta - 2")
need(qmul(qsub((0, 1), (1, 0)), qsub((0, 1), (1, 0)), pb, qb) == (0, 1), "(beta-1)^2 = beta, so phi = beta - 1")
# z*' = beta' - 2 = 1/beta - 2 = 1 - beta = -phi: check (z*')^2 = phi^2 = beta and z*' < 0
need(qmul(zc, zc, pb, qb) == (0, 1) and qsign(zc, pb, qb) < 0, "z*' = -phi")
# enumerate F_beta and its non-absorbed points
Fb = []
for b in range(-8, 9):
    for a in range(-30, 31):
        z = (a, b)
        if qsign(z, pb, qb) < 0 or not qlt(z, (1, 0), pb, qb):
            continue
        zc = qconj(z, pb)
        # |z'| <= R*_beta + 1 = 2 phi + 1 = 2 beta - 1  (phi = beta - 1 in Z[beta])
        mz = zc if qsign(zc, pb, qb) >= 0 else (-zc[0], -zc[1])
        if qlt((-1, 2), mz, pb, qb):
            continue
        Fb.append(z)
nonabs = []
for z in Fb:
    w = z
    for _ in range(60):
        w, _d = qT(w, pb, qb)
    if w != (0, 0):
        nonabs.append(z)
need(zs in nonabs, "1/phi not absorbed in base phi^2")
emit("(d) base beta = phi^2 (x^2 - 3x + 1, positive conjugate): T_beta(1/phi) = 1/phi with digit 1, |(1/phi)'| = phi")
emit("    < R*_beta = 2 phi; F_beta has %d points, %d never reach 0 under T_beta (e.g. 1/phi = (0.111...)_beta):"
     % (len(Fb), len(nonabs)))
emit("    the 3-point absorption of Lemma 3 fails, so Theorem A does not transfer verbatim to base phi^2.")

emit("")
emit("TOTAL exact checks passed: %d" % NCHECK[0])
digest = hashlib.sha256("\n".join(OUT).encode("ascii")).hexdigest()
sys.stdout.write("RECEIPT sha256(stdout-before-receipt)=%s lines=%d\n" % (digest, len(OUT)))
