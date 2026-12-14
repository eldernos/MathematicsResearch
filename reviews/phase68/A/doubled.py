#!/usr/bin/env python3
"""Phase 68 workstream A, doubled scale s = 2 (y = 2e).

Exact checks only: Python ints and fractions.Fraction. No float is created.
Every check goes through check(), which stays active under python -O.
Run:  python3 -I -B doubled.py ; python3 -I -B -O doubled.py ; compare stdout.
"""
import sys
from fractions import Fraction as F
from math import factorial, gcd

NCHECK = 0


def check(cond, msg):
    global NCHECK
    NCHECK += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def rows(K):
    """P_k (project E_k) and Q_k for 0 <= k <= K."""
    P, Q = [1, 3], [1, 1]
    for k in range(1, K):
        P.append((4 * k + 2) * P[k] + P[k - 1])
        Q.append((4 * k + 2) * Q[k] + Q[k - 1])
    return P, Q


def cf(num, den):
    out = []
    while den:
        a, r = divmod(num, den)
        out.append(a)
        num, den = den, r
    return out


def e_bounds(N=400):
    """Strict enclosure lo < e < hi: tail of sum 1/n! after N is < 1/(N*N!)."""
    s = F(0)
    for n in range(N + 1):
        s += F(1, factorial(n))
    return s, s + F(1, N * factorial(N))


KMAX = 160
P, Q = rows(KMAX + 2)
ELO, EHI = e_bounds()

# ---------------------------------------------------------------- C1 rows
for k in range(0, 61):
    fp = sum(factorial(2 * k - i) // (factorial(i) * factorial(k - i)) for i in range(k + 1))
    fq = sum((-1) ** i * (factorial(2 * k - i) // (factorial(i) * factorial(k - i))) for i in range(k + 1))
    check(fp == P[k] and fq == Q[k], "factorial sums k=%d" % k)
for k in range(0, 61):
    odd = sum(factorial(2 * k - i) // (factorial(i) * factorial(k - i)) for i in range(1, k + 1, 2))
    check(2 * odd == P[k] - Q[k], "(P_k-Q_k)/2 = odd-index factorial sum k=%d" % k)
print("C1 factorial sums equal recurrence rows, and (P_k-Q_k)/2 = sum over odd i, for 0<=k<=60")

# ---------------------------------------------------------------- C2 determinant, parity
for k in range(1, KMAX + 1):
    check(P[k] * Q[k - 1] - P[k - 1] * Q[k] == 2 * (-1) ** (k + 1), "det k=%d" % k)
    check(P[k] % 2 == 1 and Q[k] % 2 == 1, "odd k=%d" % k)
    check(gcd(P[k], Q[k]) == 1 and gcd(Q[k], Q[k - 1]) == 1, "coprime k=%d" % k)
    check(Q[k] % 3 == [1, 1, 1, 2, 2, 2][k % 6], "Q mod 3 k=%d" % k)
print("C2 det P_kQ_{k-1}-P_{k-1}Q_k = 2(-1)^{k+1}, rows odd, coprime, Q mod 3 period 6, 1<=k<=%d" % KMAX)

# ---------------------------------------------------------------- C3 the A1 inverse in closed form
a = [(P[k] - Q[k]) // 2 for k in range(KMAX + 2)]
check(a[0] == 0 and a[1] == 1, "a0 a1")
for k in range(2, KMAX + 1):
    inv = pow(Q[k - 1], -1, Q[k])
    ak_brief = ((-1) ** (k + 1) * inv) % Q[k]  # brief's definition, least nonneg rep
    check(ak_brief == a[k], "a_k = (P_k-Q_k)/2 k=%d" % k)
    check(2 * a[k] > Q[k] > a[k] > 0, "Q/2 < a_k < Q k=%d" % k)
    ell, rem = divmod(P[k] - 2 * a[k], Q[k])
    check(rem == 0 and ell == 1, "P_k = 2a_k + 1*Q_k k=%d" % k)
for k in range(1, KMAX + 1):
    check(a[k + 1] == (4 * k + 2) * a[k] + a[k - 1], "a recurrence k=%d" % k)
    # reciprocity / signed phase recurrence: exact, zero wrap
    check(a[k + 1] * Q[k] - a[k] * Q[k + 1] == (-1) ** k, "phase det k=%d" % k)
print("C3 a_k = (-1)^{k+1} Q_{k-1}^{-1} mod Q_k = (P_k-Q_k)/2 exactly, ell_k = 1, "
      "a_{k+1}Q_k - a_kQ_{k+1} = (-1)^k with zero wrap, 1<=k<=%d" % KMAX)

# ---------------------------------------------------------------- C4 continued fraction of theta = (e-1)/2
TLO, THI = (ELO - 1) / 2, (EHI - 1) / 2
for k in range(2, KMAX + 1):
    check(cf(a[k], Q[k]) == [0, 1] + [4 * t + 2 for t in range(1, k)], "cf a_k/Q_k k=%d" % k)
for k in range(1, 121):
    lo, hi = sorted((F(a[k], Q[k]), F(a[k + 1], Q[k + 1])))
    check(lo < TLO and THI < hi, "theta strictly between convergents k=%d" % k)
print("C4 a_k/Q_k = [0;1,6,10,...,4k-2] for 2<=k<=%d; theta=(e-1)/2 strictly between "
      "consecutive ones for 1<=k<=120 (certified e enclosure)" % KMAX)

# ---------------------------------------------------------------- C5 sign identity u_j(z_k) = (-1)^s sin(2 pi s 3^j a_k/Q_k)
# sign(sin(pi w)) = (-1)^floor(w); sign(sin(2 pi x)) = (-1)^floor(2x)  (x not a half-integer)
def mk(k, s):
    m, N = 0, Q[k] * Q[k + 1]
    check(2 * s <= N, "m_k exists k=%d" % k)
    while 2 * s * 3 ** (m + 1) <= N:
        m += 1
    return m


cnt = 0
for s in (1, 2):
    for k in range(2, 61):
        for j in range(0, mk(k, s) + 3):
            lhs = (3 ** j * s * P[k]) // Q[k] % 2
            for t in (-2, -1, 0, 1, 2):  # representative independence
                rhs = (s + (2 * s * 3 ** j * (a[k] + t * Q[k])) // Q[k]) % 2
                check(lhs == rhs, "sign identity s=%d k=%d j=%d t=%d" % (s, k, j, t))
            check((2 * s * 3 ** j * a[k]) % Q[k] != 0, "no zero of sine")
            cnt += 1
print("C5 parity form of u_j(z_k)=(-1)^s sin(2 pi s 3^j a_k/Q_k): %d (s,k,j) cases, "
      "5 representatives each, j<=m_k+2, 2<=k<=60" % cnt)

# ---------------------------------------------------------------- C6 nesting (overlap is automatic)
for s in (1, 2):
    for k in range(1, KMAX - 1):
        z0, z1, z2 = (F(s * P[i], Q[i]) for i in (k, k + 1, k + 2))
        check(min(z0, z1) < z2 < max(z0, z1), "z_{k+2} between s=%d k=%d" % (s, k))
        check(abs(z1 - z0) == F(2 * s, Q[k] * Q[k + 1]), "interval length s=%d k=%d" % (s, k))
    for k in range(1, 121):
        lo, hi = sorted((F(s * P[k], Q[k]), F(s * P[k + 1], Q[k + 1])))
        check(lo < s * ELO and s * EHI < hi, "y strictly inside J_k s=%d k=%d" % (s, k))
print("C6 J_{k+1} strictly inside J_k with |J_k| = 2s/(Q_kQ_{k+1}) (k<%d); y=se inside J_k (k<=120)"
      % (KMAX - 1))

# ---------------------------------------------------------------- C7 certified trits of 2e
NT = 1500
X_lo, X_hi = (3 ** NT * 2 * ELO).__floor__(), (3 ** NT * 2 * EHI).__floor__()
check(X_lo == X_hi, "2e floor stable at depth NT")
# independent Pade bracketing
K = 1
while Q[K] * Q[K + 1] <= 4 * 3 ** (NT + 2):
    K += 1
zA, zB = F(2 * P[K], Q[K]), F(2 * P[K + 1], Q[K + 1])
check((3 ** NT * zA).__floor__() == (3 ** NT * zB).__floor__() == X_lo, "Pade bracketing agrees")
X = X_lo
digs = []
for _ in range(NT):
    X, d = divmod(X, 3)
    digs.append(d)
check(X == 5, "integer part of 2e is 5")
digs.reverse()  # digs[p-1] = place p
ones = [p for p in range(1, NT + 1) if digs[p - 1] == 1]
gap, run, best_at = 0, 0, 0
for p in range(1, NT + 1):
    run = 0 if digs[p - 1] == 1 else run + 1
    if run > gap:
        gap, best_at = run, p - run + 1
# parity <-> flip equivalence on the true orbit (S1 coding, exact)
Y = (3 ** NT * 2 * ELO).__floor__()
for j in range(0, NT):
    fj = (Y // 3 ** (NT - j)) % 2
    fj1 = (Y // 3 ** (NT - j - 1)) % 2
    check((fj != fj1) == (digs[j] == 1), "flip iff trit 1 at place %d" % (j + 1))
print("C7 2e = 5.%s... (first 40 trits)" % "".join(map(str, digs[:40])))
print("   finite measurement, places 1..%d: trits (0,1,2) = (%d,%d,%d); longest 1-free run %d "
      "starting at place %d; Pade check row K=%d" % (NT, digs.count(0), len(ones), digs.count(2),
                                                    gap, best_at, K))

# ---------------------------------------------------------------- C8 losslessness of the single-row test
# For each true 1 at place p=j+1 <= 400, find least k whose admissible rational band certifies it:
# frac(3^j z_k) in (1/3 + 3^{j-M}, 2/3 - 3^{j-M}) with M = m_k (2s3^M <= Q_kQ_{k+1}).
s = 2
need = []
for p in ones:
    if p > 400:
        break
    j = p - 1
    k = 2
    while True:
        M = mk(k, s)
        if j < M:
            c = (3 ** j * 2 * P[k]) % Q[k]
            fr, err = F(c, Q[k]), F(1, 3 ** (M - j))
            if F(1, 3) + err < fr < F(2, 3) - err:
                break
        k += 1
        check(k < KMAX, "certification row exists p=%d" % p)
    # the rational digit equals the true digit
    check((3 * c) // Q[k] == 1, "rational digit 1")
    need.append((p, k, mk(k, s) - j))
ks = [t[1] for t in need]
pad = [t[2] for t in need]
print("C8 every true 1 at place <=400 (%d of them) is certified by one admissible row: "
      "k from %d to %d, unused top places m_k-j from %d to %d" % (len(need), min(ks), max(ks),
                                                                   min(pad), max(pad)))

# ---------------------------------------------------------------- C9 first scale where rows k, k+1 disagree
diffs = []
for k in range(2, 81):
    M = mk(k, 2)
    A, B = F(2 * P[k], Q[k]), F(2 * P[k + 1], Q[k + 1])
    j = 0
    while (3 ** (j + 1) * A).__floor__() == (3 ** (j + 1) * B).__floor__():
        j += 1
    diffs.append(j + 1 - M)  # first differing place minus m_k
print("C9 first place where trits of z_k and z_{k+1} differ, minus m_k, 2<=k<=80: min %d max %d"
      % (min(diffs), max(diffs)))

# ---------------------------------------------------------------- C10 polynomial identities (exact)
def pmul(x, y):
    out = [F(0)] * (len(x) + len(y) - 1)
    for i, u in enumerate(x):
        for k, v in enumerate(y):
            out[i + k] += u * v
    return out


def padd(*ps):
    n = max(len(p) for p in ps)
    out = [F(0)] * n
    for p in ps:
        for i, u in enumerate(p):
            out[i] += u
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def sc(c, p):
    return [c * u for u in p]


one, c1 = [F(1)], [F(0), F(1)]
cos2 = [F(-1), F(0), F(2)]
cos3 = [F(0), F(-3), F(0), F(4)]
G = padd(one, sc(-4, c1), sc(3, cos2))
check(G == padd(pmul([F(2), F(6)], [F(-1), F(1)])), "G = 2(3c+1)(c-1)")
g = padd(one, sc(-3, c1), sc(3, cos2), sc(-1, cos3))
check(g == pmul([F(-2), F(-4)], pmul([F(1), F(-1)], [F(1), F(-1)])), "g = 4(-c-1/2)(1-c)^2")
check(padd(g, sc(-1, G)) == padd(c1, sc(-1, cos3)), "g = G + cos(2pi t) - cos(6pi t)")


def ev(p, x):
    return sum(u * x ** i for i, u in enumerate(p))


check(ev(G, F(-1)) == 8 and ev(G, F(-1, 2)) == F(3, 2) and ev(G, F(1, 3)) == F(-8, 3), "G values")
check(ev(g, F(-1)) == 8 and ev(g, F(-1, 2)) == 0, "g values")
# alternating 02 orbit: t in {1/4,3/4}, c = 0
check(ev(G, F(0)) == -2 and ev(g, F(0)) == -2, "alternating orbit values")

# S1.3 two-harmonic identity in Q(sqrt2)[v]; numbers are pairs (a,b) = a + b sqrt2
def qm(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qpm(x, y):
    out = [(F(0), F(0))] * (len(x) + len(y) - 1)
    for i, u in enumerate(x):
        for k, v in enumerate(y):
            w = qm(u, v)
            out[i + k] = (out[i + k][0] + w[0], out[i + k][1] + w[1])
    return out


def qpadd(*ps):
    n = max(len(p) for p in ps)
    out = [(F(0), F(0))] * n
    for p in ps:
        for i, u in enumerate(p):
            out[i] = (out[i][0] + u[0], out[i][1] + u[1])
    while len(out) > 1 and out[-1] == (0, 0):
        out.pop()
    return out


Z, O = F(0), F(1)
v = [(Z, Z), (O, Z)]
lhs = qpadd([(Z, Z), (-O, Z), (Z, O)])  # sqrt2 v^2 - v
vm = [(Z, -F(1, 2)), (O, Z)]  # v - 1/sqrt2
v_next = [(Z, Z), (F(3), Z), (Z, Z), (F(-4), Z)]  # 3v - 4v^3
rhs = qpadd(qpm([(Z, Z), (-O, Z)], qpm(vm, vm)),
            qpm([(F(1, 4), Z)], qpadd(v, qpm([(-O, Z)], v_next))))
check(lhs == rhs, "S1.3 identity")
# padding sum: sum_{a<=j<m} 3^{j-m-h} < 3^{-h}/2
for L in range(1, 60):
    check(sum(F(1, 3 ** i) for i in range(1, L + 1)) < F(1, 2), "padding sum L=%d" % L)
print("C10 G=2(3c+1)(c-1), g=G+c(t)-c(3t)=4(-c-1/2)(1-c)^2, S1.3 identity, padding sum: exact")

# ---------------------------------------------------------------- C11 T2 witness in CF language
k = 10
q, re_ = Q[k], Q[k - 1]
d = 2 * (-1) ** (k + 1)
check(cf(re_, q) == [0] + [4 * t + 2 for t in range(k - 1, 1, -1)] + [7], "true r_e/q CF")
for r, p in ((10622818205, 1082998058577), (10622797655, 1093747065933)):
    check((r * p - d) % q == 0 and p % 2 == 1 and r != re_, "T2 witness congruence")
    cr = cf(r, q)
    check(cr[:3] == [0, 38, 34] and cr != cf(re_, q), "witness reversed CF keeps Hurwitz block 38,34")
    alpha = (p - q) // 2
    ca = cf(alpha % q, q)
    check(ca[-2:] == [34, 38] or ca[-3:-1] == [34, 38], "witness theta' CF ends in block")
    print("C11 T2 witness r=%d: r/q = %s ; alpha'/q mod 1 = %s" % (r, cr, ca))
print("    true      r_e/q = %s ; a_k/Q_k = %s" % (cf(re_, q), cf(a[k], q)))

print("ALL %d CHECKS PASSED" % NCHECK)
