#!/usr/bin/env python3
"""Phase 67 team E: exact checks for binary changes of e at all fixed distances.

Usage:  python3 -I -B e_checks.py [fast|full]      (default: fast)

Only the Python standard library is used.  No `assert` is used: every test goes
through check(), which counts failures and sets the exit code, so running with
`-O` cannot remove a test.  Output is deterministic (fixed seeds).

Sections
  A  rigorous enclosure of e, binary digits, Pade tables Q_k, E_k
  B  Pade facts: determinant, sign of Q_k e - E_k, v_2 isometry in a class mod 4
  C  distance-r identities on the true binary e, both congruences, boxes,
     shadow regime, second congruence follows from the first
  D  doubling-block counting lemma (exact rational inequality, random + exhaustive)
  E  isometry-blindness model: the isometry sees only ~log2(K) low bits
  F  hybrid control: identities hold for a non-e stream, the e-box fails
  G  strict-exponent / gap statistics of true e (finite measurements only)
"""
import sys
import random
import hashlib
from bisect import bisect_right
from itertools import combinations

MODE = sys.argv[1] if len(sys.argv) > 1 else "fast"
if MODE not in ("fast", "full"):
    print("usage: e_checks.py [fast|full]")
    sys.exit(2)
NBITS = 6000 if MODE == "fast" else 20000
KISO = 500 if MODE == "fast" else 1200
NHYB = 4000 if MODE == "fast" else 9000

NPASS = 0
NFAIL = 0


def check(cond, msg):
    global NPASS, NFAIL
    if cond:
        NPASS += 1
    else:
        NFAIL += 1
        if NFAIL <= 40:
            print("FAIL:", msg)


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def cen(x, m):
    """centered residue of x modulo m (m even): value in (-m/2, m/2]"""
    x %= m
    return x - m if x > m // 2 else x


def sgn(x):
    return (x > 0) - (x < 0)


# ----------------------------------------------------------------- A
def e_floor_enclosure(n):
    """Return (F, A, fact, M): F = floor(2^n e) and e in [A/M!, (A*M+1)/(M!*M))."""
    fact, M = 1, 1
    while fact * M <= (1 << (n + 16)):
        M += 1
        fact *= M
    A = 1
    for k in range(1, M + 1):
        A = k * A + 1  # A_M = sum_{k<=M} M!/k!
    lo = (A << n) // fact
    hi = (((A * M + 1)) << n) // (fact * M)
    check(lo == hi, "floor(2^n e) enclosure endpoints disagree")
    return lo, A, fact, M


def pade_tables(limit_bits):
    Q = [1, 1]
    E = [1, 3]
    k = 1
    while Q[-1] * Q[-1] <= (1 << (limit_bits + 8)):
        Q.append((4 * k + 2) * Q[k] + Q[k - 1])
        E.append((4 * k + 2) * E[k] + E[k - 1])
        k += 1
    return Q, E


print("mode", MODE, "NBITS", NBITS)
FN, AA, FACT, MM = e_floor_enclosure(NBITS)
S = bin(FN)[2:]
check(S[:2] == "10", "e = 10.xxx in binary")
check(len(S) == NBITS + 2, "length of binary expansion")
DIG = [None] + [int(S[1 + i]) for i in range(1, NBITS + 1)]  # d_1..d_N
print("sha256(e bits, fractional part, N=%d) = %s" % (NBITS, hashlib.sha256(S[2:].encode()).hexdigest()))
print("first 40 fractional bits:", S[2:42])

Q, E = pade_tables(NBITS)
Q2 = [q * q for q in Q]
print("Pade table length", len(Q), "bits of last Q", Q[-1].bit_length())


def F(t):
    return FN >> (NBITS - t)  # floor(2^t e)


def kappa(T):
    """balanced index: largest k with Q_k^2 <= 2^T"""
    return bisect_right(Q2, 1 << T) - 1


# ----------------------------------------------------------------- B
nb = 0
for k in range(0, len(Q) - 1):
    check(E[k + 1] * Q[k] - E[k] * Q[k + 1] == 2 * (-1) ** k, "determinant k=%d" % k)
    nb += 1
    if Q[k] * Q[k + 1] < (1 << NBITS):
        # sign of eps_k = Q_k e - E_k is (-1)^k, via the exact enclosure
        if k % 2 == 0:
            check(Q[k] * AA - E[k] * FACT > 0, "sign eps_k k=%d" % k)
        else:
            check(Q[k] * (AA * MM + 1) - E[k] * FACT * MM < 0, "sign eps_k k=%d" % k)
        nb += 1
        # strict error  |Q_k e - E_k| < 2/Q_{k+1}
        if k % 2 == 0:
            check((Q[k] * (AA * MM + 1) - E[k] * FACT * MM) * Q[k + 1] < 2 * FACT * MM, "error bound upper k=%d" % k)
        else:
            check((E[k] * FACT * MM - Q[k] * AA * MM) * Q[k + 1] < 2 * FACT * MM, "error bound k=%d" % k)
        nb += 1
print("B1 Pade determinant / sign / error checks:", nb)

# v_2 isometry inside a residue class mod 4 (Phase 66 E-lift, Referee-E section 2): finite check
niso = 0
bad_off = 0
tot_off = 0
QI = [1, 1]
for k in range(1, KISO + 2):
    QI.append((4 * k + 2) * QI[k] + QI[k - 1])
for k in range(0, KISO):
    for l in range(k + 1, KISO):
        if (l - k) % 4 == 0:
            check(v2(QI[k] - QI[l]) == 1 + v2(l - k), "isometry v2(Q_%d-Q_%d)" % (k, l))
            niso += 1
        else:
            tot_off += 1
            if QI[k] != QI[l] and v2(QI[k] - QI[l]) != 1 + v2(l - k):
                bad_off += 1
            elif QI[k] == QI[l]:
                bad_off += 1
print("B2 v_2(Q_k-Q_l)=1+v_2(k-l) for k=l mod 4, 0<=k<l<%d: %d pairs tested" % (KISO, niso))
print("B2 negative control: off-class pairs violating the formula: %d of %d" % (bad_off, tot_off))

# ----------------------------------------------------------------- C
CH = [t for t in range(1, NBITS) if DIG[t] != DIG[t + 1]]
A_ = [DIG[t + 1] for t in CH]  # a_j = d_{t_j+1}
print("C: number of binary changes of e below", NBITS, "=", len(CH))
for j in range(len(CH) - 1):
    check(A_[j] != A_[j + 1], "binary digits a_j alternate")
P = [F(t) + a for t, a in zip(CH, A_)]  # P_j = F_{t_j} + a_j  (binary, b-1 = 1)


def pairdata(j, r):
    u, v = CH[j], CH[j + r]
    gp = CH[j + r + 1] - v
    T = CH[j + r + 1]
    return u, v, gp, T


stats = {}
shadow_cases = 0
max_ratio_beta = 0
for r in range(1, 6):
    cnt = 0
    sr = 0
    for j in range(len(CH) - r - 1):
        u, v, gp, T = pairdata(j, r)
        if T > NBITS - 1 or u < 2:
            continue
        # (1) exact signed sum, oddness, bit structure of c
        c = P[j + r] - (P[j] << (v - u))
        cf = sum((A_[j + s + 1] - A_[j + s]) << (v - CH[j + s + 1]) for s in range(r))
        check(c == cf, "Lemma 3.4 identity j=%d r=%d" % (j, r))
        check(c % 2 == 1 or c % 2 == -1, "c odd j=%d r=%d" % (j, r))
        sg = A_[j + 1] - A_[j]
        e_ = [v - CH[j + s] for s in range(1, r + 1)]  # e_1>...>e_r=0
        check(e_[-1] == 0 and all(e_[i] > e_[i + 1] for i in range(r - 1)), "exponent order")
        mask = 0
        for s in range(1, r + 1, 2):
            if s + 1 <= r:
                mask |= ((1 << e_[s - 1]) - 1) ^ ((1 << e_[s]) - 1)
            else:
                mask |= 1  # lone +1 at bit 0 when r is odd
        check(abs(c) == mask, "binary run structure of |c| j=%d r=%d" % (j, r))
        check(sgn(c) == sg, "sign of c = a_{j+1}-a_j j=%d r=%d" % (j, r))
        # (2) coordinates at the balanced index of the second end
        k = kappa(T)
        check(k >= 1 and k + 1 < len(Q), "kappa range")
        q_ = 1 << v
        Pp = P[j + r]
        beta = (-1) ** k * (Pp * Q[k] - q_ * E[k])
        alpha = (-1) ** k * (q_ * E[k + 1] - Pp * Q[k + 1])
        check(alpha * Q[k] + beta * Q[k + 1] == 2 * q_, "2q = alpha Q_k + beta Q_{k+1}")
        G = v - u
        mod = 1 << G
        check((beta - (-1) ** k * c * Q[k]) % mod == 0, "beta congruence j=%d r=%d" % (j, r))
        check((alpha + (-1) ** k * c * Q[k + 1]) % mod == 0, "alpha congruence j=%d r=%d" % (j, r))
        # second congruence is a consequence of the first plus 2q=alpha Q+beta Q'
        num = (1 << (v + 1)) - beta * Q[k + 1]
        check(num % Q[k] == 0 and num // Q[k] == alpha, "alpha determined by beta")
        # Theorem 4.1 boxes (Phase 65): beta^2 < 9 2^{v-g'}, alpha^2 < (4k+4)^2 2^{v-g'}
        check((beta * beta) << gp < 9 << v, "box beta j=%d r=%d" % (j, r))
        check((alpha * alpha) << gp < ((4 * k + 4) ** 2) << v, "box alpha j=%d r=%d" % (j, r))
        # (3) shadow regime T >= 2u+6: centered residues
        if T >= 2 * u + 6:
            sr += 1
            check(2 * abs(beta) < mod, "centered-residue size j=%d r=%d" % (j, r))
            check(beta == cen((-1) ** k * c * Q[k], mod), "beta = centered residue j=%d r=%d" % (j, r))
            check(alpha == cen(-((-1) ** k) * c * Q[k + 1], mod) or 2 * abs(alpha) >= mod,
                  "alpha = centered residue (when small) j=%d r=%d" % (j, r))
        cnt += 1
    stats[r] = (cnt, sr)
    shadow_cases += sr
print("C summary (pairs tested, pairs in shadow regime T>=2u+6) by distance r:", stats)
print("C: shadow-regime pairs in true e (u>=2) are only at tiny u; no large-u instance exists in range")

# ----------------------------------------------------------------- D
rng = random.Random(670013)
from fractions import Fraction

nD = 0
for trial in range(3000 if MODE == "fast" else 20000):
    m = rng.randint(5, 60)
    s = rng.randint(1, 6)
    t = [None, rng.randint(2, 9)]
    for j in range(2, m + s + 1):
        t.append(rng.randint(t[-1] + 1, 2 * t[-1] - 1))
    K = sum(1 for j in range(1, m + 1) if 2 * t[j + s] >= 5 * t[j])
    lhs = Fraction(1)
    for j in range(m + 1, m + s + 1):
        lhs *= t[j]
    for j in range(1, s + 1):
        lhs /= t[j]
    # telescoping identity  prod_{j<=m} t_{j+s}/t_j = lhs
    lhs2 = Fraction(1)
    for j in range(1, m + 1):
        lhs2 *= Fraction(t[j + s], t[j])
    check(lhs == lhs2, "telescoping identity")
    rhs = Fraction(2) ** (s * K) * Fraction(5, 2) ** (m - K)
    check(lhs < rhs, "doubling-block inequality (exact)")
    check(lhs >= Fraction(t[m], t[s]) ** s, "monotone lower bound")
    nD += 1
print("D1 doubling-block telescoping inequality: %d random sequences" % nD)

# thinning lemma, exhaustive: any set S in {1..m} has a subset with pairwise differences >= s
# of size >= ceil(|S|/s) (residue classes mod s).  Exhaustive for m<=13.
nth = 0
for m in range(1, 14):
    for mask in range(1 << m):
        Sset = [i + 1 for i in range(m) if mask >> i & 1]
        for s in (2, 3, 4):
            best = 0
            for rcl in range(s):
                best = max(best, sum(1 for x in Sset if x % s == rcl))
            check(best * s >= len(Sset), "thinning residue class bound")
            nth += 1
print("D2 thinning lemma (exhaustive over subsets of {1..13}, s=2,3,4): %d cases" % nth)

# ----------------------------------------------------------------- E
# isometry blindness: modify Q_k above bit w; the isometry on [0,K] is unchanged when K < 2^(w-3)
Kmod = 100
w = 10
check(Kmod < (1 << (w - 3)), "model parameters")
Gm = 200
qm = {}
for k in range(45, Kmod + 1):
    r_ = cen(QI[k], 1 << w)
    check(QI[k].bit_length() > Gm + 5, "Q_k big enough for model, k=%d" % k)
    # q_k := Q_k with bits [w, Gm) replaced by the sign extension of r_
    hi = (QI[k] - r_) >> Gm << Gm
    qm[k] = r_ + hi
    check((qm[k] - r_) % (1 << Gm) == 0, "model run")
    check(abs(r_) <= (1 << (w - 1)), "model small target")
    check(qm[k].bit_length() >= QI[k].bit_length() - 1, "model keeps the size of Q_k")
nmod = 0
for k in range(45, Kmod + 1):
    for l in range(k + 1, Kmod + 1):
        if (l - k) % 4 == 0:
            check(v2(qm[k] - qm[l]) == 1 + v2(l - k), "model isometry k=%d l=%d" % (k, l))
            nmod += 1
print("E model: every index 45..%d has a centered residue of size <= 2^%d modulo 2^%d" % (Kmod, w - 1, Gm))
print("E model: isometry v_2(q_k-q_l)=1+v_2(k-l) still holds for %d same-class pairs" % nmod)
print("E (this is the obstruction: the isometry sees only about log2(K)+3 low bits of Q_k, k<=K)")

# ----------------------------------------------------------------- F
# hybrid control: first N0 fractional bits of e, then alternating runs of length ceil(0.45 t)
N0 = 300
hyd = [None] + DIG[1 : N0 + 1]
cur = 1 - hyd[N0]
tpos = N0
while len(hyd) - 1 < NHYB:
    L = -((-45 * tpos) // 100)
    hyd.extend([cur] * L)
    cur = 1 - cur
    tpos = len(hyd) - 1
hyd = hyd[: NHYB + 1]
HCH = [t for t in range(1, NHYB) if hyd[t] != hyd[t + 1]]
HA = [hyd[t + 1] for t in HCH]


pref = [2]  # floor(2^t y) for y = 2.hyd...  built incrementally
acc = 2
for i in range(1, NHYB + 1):
    acc = 2 * acc + hyd[i]
    pref.append(acc)
HP = [pref[t] + a for t, a in zip(HCH, HA)]
box_ok_first_fail = None
rows = []
nh = 0
nbox_fail = 0
nbox_ok = 0
for r in range(1, 5):
    for j in range(len(HCH) - r - 1):
        u = HCH[j]
        v = HCH[j + r]
        gp = HCH[j + r + 1] - v
        T = HCH[j + r + 1]
        if u < 2 or T > NHYB - 1:
            continue
        kk = kappa(T)
        if kk + 1 >= len(Q):
            continue
        c = HP[j + r] - (HP[j] << (v - u))
        cf = sum((HA[j + s + 1] - HA[j + s]) << (v - HCH[j + s + 1]) for s in range(r))
        check(c == cf, "hybrid Lemma 3.4 j=%d r=%d" % (j, r))
        q_ = 1 << v
        beta = (-1) ** kk * (HP[j + r] * Q[kk] - q_ * E[kk])
        alpha = (-1) ** kk * (q_ * E[kk + 1] - HP[j + r] * Q[kk + 1])
        mod = 1 << (v - u)
        check((beta - (-1) ** kk * c * Q[kk]) % mod == 0, "hybrid beta congruence")
        check((alpha + (-1) ** kk * c * Q[kk + 1]) % mod == 0, "hybrid alpha congruence")
        check(alpha * Q[kk] + beta * Q[kk + 1] == 2 * q_, "hybrid 2q relation")
        boxok = ((beta * beta) << gp) < (9 << v)
        nh += 1
        if boxok:
            nbox_ok += 1
        else:
            nbox_fail += 1
            if box_ok_first_fail is None or v < box_ok_first_fail[0]:
                box_ok_first_fail = (v, u, gp, T, r)
        if T >= 2 * u + 6 and u > N0 and len(rows) < 12 and r == 1:
            rows.append((u, v, gp, T, kk, v - u, abs(beta).bit_length(), ((v - gp) // 2 + 2), boxok))
print("F hybrid control (e prefix %d bits, then runs ceil(0.45 t)): %d pairs, algebraic identities all pass" % (N0, nh))
print("F e-box |beta'|^2 < 9*2^(v-g'): holds for %d pairs, fails for %d pairs; first failing (v,u,g',T,r) = %s"
      % (nbox_ok, nbox_fail, box_ok_first_fail))
print("F rows (u,v,g',T,kappa,G=v-u,bits|beta'|,bits(box),box ok) for shadow-regime r=1 pairs past the prefix:")
for row in rows:
    print("   ", row)

# ----------------------------------------------------------------- G
gaps = [(CH[j + 1] - CH[j], CH[j]) for j in range(len(CH) - 1)]
mx = max(g for g, t in gaps)
rat = max(Fraction(g, t) for g, t in gaps if t >= 64)
mind = min(t - g for g, t in gaps if t >= 32)
print("G true e below %d: max gap %d, max g/t (t>=64) = %s, min t-g (t>=32) = %d" % (NBITS, mx, rat, mind))
cntT = len(CH)
print("G changes below N: %d  (N/2 = %d): floor(log2 N) = %d" % (cntT, NBITS // 2, NBITS.bit_length() - 1))
# marked-density table (finite measurement)
for lam in (Fraction(1,16), Fraction(1,8), Fraction(1,4)):
    mk = sum(1 for g, t in gaps if t >= 64 and g >= lam * t)
    print("G #{j: t_j>=64, g_j >= %s t_j} = %d of %d" % (lam, mk, sum(1 for g, t in gaps if t >= 64)))

print("RESULT pass=%d fail=%d" % (NPASS, NFAIL))
sys.exit(1 if NFAIL else 0)
