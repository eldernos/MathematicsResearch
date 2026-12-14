#!/usr/bin/env python3
"""Phase 68 F2 -- exact checks for the integral plateau residues of the
Stoneham product x = alpha(2,3) * alpha(2,5)   (BC-50, ST-35).

Integers only.  No floating point anywhere.  Every load-bearing comparison is
an explicit `if ...: fail(...)`, so the checks survive `python3 -O`.

Notation (see Stoneham.md).
  C_n  = sum over i,j >= 1 with 3^i + 5^j <= n of 3^-i 5^-j 2^-(3^i+5^j)
  R_n  = 2^n C_n ;  shell (K,L): P = 3^K, Q = 5^L largest powers <= n.
  U_K  = sum_{i=1..K} 3^(K-i) 2^(3^K-3^i)  (numerator of the K-th partial sum of alpha(2,3))
  W_L  = sum_{j=1..L} 5^(L-j) 2^(5^L-5^j)  (numerator of the L-th partial sum of alpha(2,5))

Parts
  A  brute force R_n for every n < NA, exact reduced denominators, and the
     unit-dropping congruence formulas E3, E5 compared with them.
  B  exact identities  U_K = (3^K-1)/2 mod 3^(K+1),  W_L = (5^L-1)/4 mod 5^(L+1),
     recurrences, and the primary criterion  U_K W_L = 1 mod 3^K 5^L.
  C  every plateau of every shell with K <= KC (all shapes, rectangles too):
     exact reduced denominator via E3/E5; integer plateaus counted.
  D  v_5(U_K + 4) for K <= KD and v_3(W_L + 2) for L <= LD, compared with the
     smallest L (resp. K) that can share a shell with K (resp. L).
"""
import sys
from bisect import bisect_right

NA = 3 ** 9          # brute-force range for Part A
KC = 120             # Part C: all shells with K <= KC
KD = 3_000_000       # Part D ranges
LD = 2_000_000
MD = 64              # Part D working precision 5^MD, 3^MD


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def v(p, x, cap):
    """p-adic valuation of integer x, capped at cap (x == 0 -> cap)."""
    if x == 0:
        return cap
    e = 0
    while e < cap and x % p == 0:
        x //= p
        e += 1
    return e


def ilog(b, n):
    """largest k with b^k <= n (n >= 1)."""
    k, t = 0, 1
    while t * b <= n:
        t *= b
        k += 1
    return k


# ---------------------------------------------------------------- shell data
def shell_tables(K, L):
    """c_j mod 3^K (j=1..L) prefix sums Gam, d_i mod 5^L (i=1..K) prefix sums Del.
    c_j = 5^(L-j) 2^(Q-5^j),  d_i = 3^(K-i) 2^(P-3^i).  Exponents reduced modulo the
    exact orders 2*3^(K-1) of 2 mod 3^K and 4*5^(L-1) of 2 mod 5^L."""
    m3, m5 = 3 ** K, 5 ** L
    o3, o5 = 2 * 3 ** (K - 1), 4 * 5 ** (L - 1)
    Q_o3 = pow(5, L, o3)
    P_o5 = pow(3, K, o5)
    Gam = [0] * (L + 1)
    for j in range(1, L + 1):
        e = (Q_o3 - pow(5, j, o3)) % o3
        Gam[j] = (Gam[j - 1] + pow(5, L - j, m3) * pow(2, e, m3)) % m3
    Del = [0] * (K + 1)
    for i in range(1, K + 1):
        e = (P_o5 - pow(3, i, o5)) % o5
        Del[i] = (Del[i - 1] + pow(3, K - i, m5) * pow(2, e, m5)) % m5
    return Gam, Del


def rows_cols(n, K, L, p3, p5):
    """J[i] = #{j in 1..L : 3^i + 5^j <= n},  I[j] = #{i in 1..K : 3^i + 5^j <= n}."""
    J = [0] * (K + 1)
    for i in range(1, K + 1):
        J[i] = max(0, min(L, bisect_right(p5, n - p3[i]) - 1))
    I = [0] * (L + 1)
    for j in range(1, L + 1):
        I[j] = max(0, min(K, bisect_right(p3, n - p5[j]) - 1))
    return J, I


def congruence_exponents(n, K, L, Gam, Del, p3, p5):
    """reduced exponents (r,s) of the denominator 3^r 5^s of R_n via E3, E5."""
    J, I = rows_cols(n, K, L, p3, p5)
    m3, m5 = 3 ** K, 5 ** L
    E3 = sum(pow(3, K - i, m3) * Gam[J[i]] for i in range(1, K + 1)) % m3
    E5 = sum(pow(5, L - j, m5) * Del[I[j]] for j in range(1, L + 1)) % m5
    return K - v(3, E3, K), L - v(5, E5, L)


def shape(n, K, L, p3, p5):
    a = L - sum(1 for j in range(1, L + 1) if p3[K] + p5[j] <= n)
    d = K - sum(1 for i in range(1, K + 1) if p3[i] + p5[L] <= n)
    return a, d          # (0,0) = rectangle


TOP = 400
P3 = [3 ** k for k in range(TOP)]
P5 = [5 ** k for k in range(TOP)]

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


# ---------------------------------------------------------------- Part A
say("== Part A: brute force R_n, n <", NA)
cache = {}
nint_nontrivial = 0
trivial = []
checked = 0
for n in range(1, NA):
    K, L = ilog(3, n), ilog(5, n)
    terms = [(i, j) for i in range(1, K + 1) for j in range(1, L + 1) if P3[i] + P5[j] <= n]
    if K == 0 or L == 0 or not terms:
        trivial.append(n)
        continue
    A = sum(P3[K - i] * P5[L - j] << (n - P3[i] - P5[j]) for (i, j) in terms)
    r = K - v(3, A, K)
    s = L - v(5, A, L)
    if (K, L) not in cache:
        cache[(K, L)] = shell_tables(K, L)
    Gam, Del = cache[(K, L)]
    rc, sc = congruence_exponents(n, K, L, Gam, Del, P3, P5)
    if (r, s) != (rc, sc):
        fail("Part A mismatch at n=%d: brute (%d,%d) congruence (%d,%d)" % (n, r, s, rc, sc))
    if r == 0 and s == 0:
        nint_nontrivial += 1
    checked += 1
say("positions with empty prefix (R_n = 0):", trivial[0], "..", trivial[-1], "count", len(trivial))
say("nonempty prefixes checked:", checked, " E3/E5 exponents agree with brute force at all of them")
say("nonempty integer prefixes n <", NA, ":", nint_nontrivial)
if nint_nontrivial:
    fail("unexpected integer prefix in Part A")

# ---------------------------------------------------------------- Part B
say("== Part B: exact identities")
Uk = {}
for K in range(1, 12):
    Uk[K] = sum(P3[K - i] << (P3[K] - P3[i]) for i in range(1, K + 1))
Wl = {}
for L in range(1, 8):
    Wl[L] = sum(P5[L - j] << (P5[L] - P5[j]) for j in range(1, L + 1))
for K in range(1, 12):
    if (Uk[K] - (P3[K] - 1) // 2) % P3[K + 1]:
        fail("U_K congruence K=%d" % K)
    if K > 1 and Uk[K] != 3 * (Uk[K - 1] << (2 * P3[K - 1])) + 1:
        fail("U recurrence K=%d" % K)
for L in range(1, 8):
    if (Wl[L] - (P5[L] - 1) // 4) % P5[L + 1]:
        fail("W_L congruence L=%d" % L)
    if L > 1 and Wl[L] != 5 * (Wl[L - 1] << (4 * P5[L - 1])) + 1:
        fail("W recurrence L=%d" % L)
say("U_K = (3^K-1)/2 mod 3^(K+1) and U_(K+1) = 3*2^(2*3^K)*U_K + 1 : exact for K <= 11")
say("W_L = (5^L-1)/4 mod 5^(L+1) and W_(L+1) = 5*2^(4*5^L)*W_L + 1 : exact for L <= 7")
# modular version of the congruences to larger K, L (pow with exact moduli)
for K in range(1, 120):
    m = P3[K + 1]
    o = 2 * P3[K]          # order of 2 mod 3^(K+1)
    Ui = sum(P3[K - i] * pow(2, (P3[K] - P3[i]) % o, m) for i in range(1, K + 1)) % m
    if (Ui - (P3[K] - 1) // 2) % m:
        fail("modular U_K congruence K=%d" % K)
for L in range(1, 120):
    m = P5[L + 1]
    o = 4 * P5[L]
    Wi = sum(P5[L - j] * pow(2, (P5[L] - P5[j]) % o, m) for j in range(1, L + 1)) % m
    if (Wi - (P5[L] - 1) // 4) % m:
        fail("modular W_L congruence L=%d" % L)
say("same congruences checked modulo 3^(K+1), 5^(L+1) for K, L < 120")
# primary criterion: shape (1,1) plateau integer  <=>  U_K W_L = 1 mod 3^K 5^L
#                                                <=>  3^K | W_L + 2  and  5^L | U_K + 4
agree = 0
for K in range(1, 12):
    for L in range(1, 8):
        M = P3[K] * P5[L]
        lhs = (Uk[K] * Wl[L] - 1) % M == 0
        rhs = (Wl[L] + 2) % P3[K] == 0 and (Uk[K] + 4) % P5[L] == 0
        if lhs != rhs:
            fail("primary criterion K=%d L=%d" % (K, L))
        agree += 1
say("primary criterion equivalence checked on", agree, "pairs (K<=11, L<=7)")
# direct: on a primary plateau, R_n * 3^K 5^L * 2^(P+Q-n) = U_K W_L - 1
cnt = 0
for n in range(8, NA):
    K, L = ilog(3, n), ilog(5, n)
    if shape(n, K, L, P3, P5) != (1, 1):
        continue
    terms = [(i, j) for i in range(1, K + 1) for j in range(1, L + 1) if P3[i] + P5[j] <= n]
    A = sum(P3[K - i] * P5[L - j] << (P3[K] + P5[L] - P3[i] - P5[j]) for (i, j) in terms)
    if A != Uk[K] * Wl[L] - 1:
        fail("primary numerator identity n=%d" % n)
    cnt += 1
say("numerator identity A = U_K W_L - 1 verified at all", cnt, "primary positions n <", NA)

# ---------------------------------------------------------------- Part C
say("== Part C: every plateau of every shell with K <=", KC)
events = sorted(set([("3", k, P3[k]) for k in range(1, KC + 2)] +
                    [("5", l, P5[l]) for l in range(1, ilog(5, P3[KC + 1]) + 2)]),
                key=lambda t: t[2])
shells = 0
plateaus = 0
integer_plateaus = []
best = []          # (r+s, K, L, a, d, r, s)
prim = []          # primary-shape plateaus: (K, L, r, s)
K = L = 0
for idx in range(len(events) - 1):
    typ, k, val = events[idx]
    if typ == "3":
        K = k
    else:
        L = k
    lo, hi = val, events[idx + 1][2]
    if K == 0 or L == 0 or K > KC:
        continue
    if lo == hi:
        continue
    shells += 1
    Gam, Del = shell_tables(K, L)
    bps = {lo, hi}
    for j in range(1, L + 1):
        bps.add(P3[K] + P5[j])
    for i in range(1, K + 1):
        bps.add(P3[i] + P5[L])
    bps.add(P3[K] + P5[L])
    bps = sorted(b for b in bps if lo <= b <= hi)
    for u, w in zip(bps, bps[1:]):
        if u >= w:
            continue
        if u < 8:          # 3 + 5 > n: empty prefix, R_n = 0 (trivial, as in Part A)
            say("  trivial empty-prefix plateau [%d,%d) in shell (%d,%d)" % (u, w, K, L))
            continue
        plateaus += 1
        r, s = congruence_exponents(u, K, L, Gam, Del, P3, P5)
        a, d = shape(u, K, L, P3, P5)
        if (r, s) == (0, 0):
            integer_plateaus.append((K, L, a, d, u, w))
        if (a, d) != (0, 0):
            best.append((r + s, K, L, a, d, r, s))
        if (a, d) == (1, 1):
            prim.append((K, L, r, s))
best.sort()
say("shells:", shells, " nonempty plateaus:", plateaus)
say("integer plateaus (reduced denominator 1) with K <= %d: %d" % (KC, len(integer_plateaus)))
if integer_plateaus:
    for t in integer_plateaus:
        say("  INTEGER", t)
    fail("integer plateau found in Part C")
say("smallest reduced denominators among nonrectangular plateaus (r+s, K, L, a, d, r, s):")
for t in best[:8]:
    say("  ", t)
say("smallest 3^r 5^s on primary-shape plateaus, by deficit K-r (3-adic depth) and L-s:")
pd3 = max(prim, key=lambda t: (t[0] - t[2], -t[0]))
pd5 = max(prim, key=lambda t: (t[1] - t[3], -t[1]))
say("  max 3-adic depth K-r =", pd3[0] - pd3[2], "at (K,L) =", pd3[:2],
    "; max 5-adic depth L-s =", pd5[1] - pd5[3], "at (K,L) =", pd5[:2])
say("  primary plateaus:", len(prim))

# ---------------------------------------------------------------- Part D
say("== Part D: v_5(U_K+4) for K <=", KD, "and v_3(W_L+2) for L <=", LD, "(precision", MD, ")")
# exact rational bounds 0.6826 < log 3/log 5 and 1.4649 < log 5/log 3
if not (5 ** 6826 < 3 ** 10000):
    fail("log_5 3 > 0.6826")
if not (3 ** 14649 < 5 ** 10000):
    fail("log_3 5 > 1.4649")
say("certified: 5^6826 < 3^10000 and 3^14649 < 5^10000")
# a shell (K,L) exists only if 5^L < 3^(K+1) and 3^K < 5^(L+1); hence
# L >= floor(0.6826 K) and K >= floor(1.4649 L).
from array import array
KE, LE, E5MAX, E3MAX = 800_001, 600_001, 7, 10
R5, R3 = 5 ** 12, 3 ** 16
Ustore = array("q", [0]) * (KE + 1)
Wstore = array("q", [0]) * (LE + 1)
M5 = 5 ** MD
t = 64 % M5        # t_K = 2^(2*3^K) mod 5^MD, K = 1
U = 1
hist5 = {}
worst5 = (-1, 0)
for Kk in range(1, KD + 1):
    e = v(5, (U + 4) % M5, MD)
    hist5[e] = hist5.get(e, 0) + 1
    need = (6826 * Kk) // 10000
    if e >= MD:
        fail("precision exhausted at K=%d" % Kk)
    if e >= need and Kk > KC:
        fail("Part D 5-adic side admits K=%d (v=%d, need %d)" % (Kk, e, need))
    if e > worst5[0]:
        worst5 = (e, Kk)
    if Kk <= 11 and (U - Uk[Kk]) % M5:
        fail("U recursion mod 5^MD K=%d" % Kk)
    if Kk <= KE:
        Ustore[Kk] = U % R5
    U = (3 * t * U + 1) % M5
    t = t * t % M5 * t % M5
M3 = 3 ** MD
s_ = pow(2, 20, M3)   # s_L = 2^(4*5^L) mod 3^MD, L = 1
W = 1
hist3 = {}
worst3 = (-1, 0)
for Ll in range(1, LD + 1):
    e = v(3, (W + 2) % M3, MD)
    hist3[e] = hist3.get(e, 0) + 1
    need = (14649 * Ll) // 10000
    if e >= MD:
        fail("precision exhausted at L=%d" % Ll)
    if e >= need and Ll > ilog(5, P3[KC + 1]) - 1:
        fail("Part D 3-adic side admits L=%d (v=%d, need %d)" % (Ll, e, need))
    if e > worst3[0]:
        worst3 = (e, Ll)
    if Ll <= 7 and (W - Wl[Ll]) % M3:
        fail("W recursion mod 3^MD L=%d" % Ll)
    if Ll <= LE:
        Wstore[Ll] = W % R3
    W = (5 * s_ * W + 1) % M3
    s2 = s_ * s_ % M3
    s_ = s2 * s2 % M3 * s_ % M3
say("max v_5(U_K+4), K <= %d: %d (first at K = %d)" % (KD, worst5[0], worst5[1]))
say("max v_3(W_L+2), L <= %d: %d (first at L = %d)" % (LD, worst3[0], worst3[1]))
say("histogram v_5(U_K+4):", sorted(hist5.items()))
say("histogram v_3(W_L+2):", sorted(hist3.items()))
say("no primary integer plateau with K <=", KD, "(5-adic side) or with L <=", LD, "(3-adic side)")

# ---------------------------------------------------------------- Part E
say("== Part E: isometry tests on the torsion sheets K = 1 mod 4, L = 1 mod 2")
# claim tested: v_5(U_(K+4c) - U_K) = 1 + v_5(c) and v_3(W_(L+2c) - W_L) = 1 + v_3(c)
n5 = 0
for K in range(1, KE + 1, 4):
    for e in range(E5MAX + 1):
        for j in range(1, 5):
            K2 = K + 4 * j * 5 ** e
            if K2 > KE:
                break
            if v(5, (Ustore[K2] - Ustore[K]) % R5, 12) != e + 1:
                fail("5-adic isometry K=%d e=%d j=%d" % (K, e, j))
            n5 += 1
n3 = 0
for L in range(1, LE + 1, 2):
    for e in range(E3MAX + 1):
        for j in range(1, 3):
            L2 = L + 2 * j * 3 ** e
            if L2 > LE:
                break
            if v(3, (Wstore[L2] - Wstore[L]) % R3, 16) != e + 1:
                fail("3-adic isometry L=%d e=%d j=%d" % (L, e, j))
            n3 += 1
say("5-adic sheet: %d difference valuations equal 1 + v_5(c) (K <= %d, 5^e, e <= %d)" % (n5, KE, E5MAX))
say("3-adic sheet: %d difference valuations equal 1 + v_3(c) (L <= %d, 3^e, e <= %d)" % (n3, LE, E3MAX))
# residues of the roots read off from the records
k0 = (worst5[1] - 1) // 4
z0 = (worst3[1] - 1) // 2
if worst5[1] % 4 != 1 or worst3[1] % 2 != 1:
    fail("record off the torsion sheet")
say("k0 = %d mod 5^%d  (K = 1 + 4k);  base-5 digits, low first: %s" %
    (k0, worst5[0] - 1, [(k0 // 5 ** i) % 5 for i in range(worst5[0] - 1)]))
say("z0 = %d mod 3^%d  (L = 1 + 2z);  base-3 digits, low first: %s" %
    (z0, worst3[0] - 1, [(z0 // 3 ** i) % 3 for i in range(worst3[0] - 1)]))
say("ALL CHECKS PASSED")
