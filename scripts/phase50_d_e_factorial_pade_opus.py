#!/usr/bin/env python3
"""Phase 50 lane D: binary transitions of e, factorial and Pade sections.

Exact integer / fractions.Fraction arithmetic only (no floats, no assert).
Output is deterministic and identical under `python -B` and `python -B -O`.

Sections
  S1  Euler continued fraction = odd-denominator Pade (counted once)
  S2  rigorous enclosure of e and Pade error bounds
  S3  GF-183 dyadic bound, exceptional windows, explicit floor(log2 N) count
  S4  Theorem A (run exponent lambda) on the certified digits of e
  S5  Theorem B (matched Pade residue reduction), all N <= NMAX
  S6  guarded ranges: factorial versus Pade centres
  S7  barriers: R (alternating Kempner), Kempner family K, base-4 avoidance
  S8  Phase 46 countermodel replay
"""

import hashlib
import sys
from fractions import Fraction
from math import factorial, gcd

OUT = []


def emit(line=""):
    OUT.append(line)
    sys.stdout.write(line + "\n")


def need(cond, msg):
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)


def ilog2_floor(n):
    need(n >= 1, "ilog2 of nonpositive")
    return n.bit_length() - 1


NMAX = 3000          # range of N for the e checks
MFACT = 1100         # factorial truncation for the enclosure of e
KPADE = 340          # Pade indices computed

# ----------------------------------------------------------------------------
# S1  Euler continued fraction and Pade sections
# ----------------------------------------------------------------------------
emit("== S1 Euler continued fraction and odd-denominator Pade ==")


def euler_pq(nterms):
    a = [2]
    k = 1
    while len(a) < nterms:
        a += [1, 2 * k, 1]
        k += 1
    a = a[:nterms]
    p = [1, a[0]]          # p_{-1}, p_0
    q = [0, 1]
    for x in a[1:]:
        p.append(x * p[-1] + p[-2])
        q.append(x * q[-1] + q[-2])
    return a, p[1:], q[1:]


JCF = 3 * KPADE + 3
A_CF, P_CF, Q_CF = euler_pq(JCF)


def pade_explicit(n, t):
    return sum(factorial(2 * n - j) * (-t) ** j // (factorial(n - j) * factorial(j))
               for j in range(n + 1))


D = [1, 1]
E = [1, 3]
for n in range(1, KPADE):
    D.append((4 * n + 2) * D[n] + D[n - 1])
    E.append((4 * n + 2) * E[n] + E[n - 1])

for n in range(0, 41):
    need(pade_explicit(n, 1) == D[n], "explicit D_n(1) at n=%d" % n)
    need(pade_explicit(n, -1) == E[n], "explicit D_n(-1) at n=%d" % n)
emit("explicit Pade sums equal recurrence columns for 0<=n<=40: ok")

for k in range(1, KPADE):
    need(P_CF[3 * k - 2] == E[k] and Q_CF[3 * k - 2] == D[k],
         "Euler convergent 3k-2 = (E_k, D_k) at k=%d" % k)
need(2 * P_CF[0] - P_CF[1] == E[0] and 2 * Q_CF[0] - Q_CF[1] == D[0], "k=0 row")
emit("Euler convergents j=3k-2 equal (E_k,D_k) for 1<=k<%d; (E_0,D_0)=2V_0-V_1: ok" % KPADE)

for k in range(KPADE):
    need(D[k] % 2 == 1 and E[k] % 2 == 1, "D_k, E_k odd at k=%d" % k)
for k in range(KPADE - 1):
    det = E[k + 1] * D[k] - E[k] * D[k + 1]
    need(det == 2 * (-1) ** k, "determinant 2(-1)^k at k=%d" % k)
    need(gcd(E[k], D[k]) == 1, "coprime at k=%d" % k)
emit("D_k,E_k odd; E_{k+1}D_k - E_k D_{k+1} = 2(-1)^k; gcd=1 for k<%d: ok" % (KPADE - 1))

for n in range(1, KPADE):
    t0 = factorial(2 * n) // factorial(n)
    need(t0 <= 2 * D[n] and D[n] <= t0, "t0/2 <= D_n <= t0 at n=%d" % n)
emit("(2n)!/(2 n!) <= D_n <= (2n)!/n! for 1<=n<%d: ok" % KPADE)

even_idx = [j for j in range(JCF) if Q_CF[j] % 2 == 0]
for j in even_idx:
    need(j % 3 != 1 and A_CF[j + 1] == 1 if j + 1 < JCF else j % 3 != 1,
         "even convergent denominator only at j%%3!=1 with a_{j+1}=1, j=%d" % j)
emit("every even q_j (j<%d) has j%%3!=1 and a_{j+1}=1: ok (%d even)"
     % (JCF, len(even_idx)))
pow2 = [(j, Q_CF[j]) for j in range(JCF) if Q_CF[j] & (Q_CF[j] - 1) == 0]
emit("convergent denominators that are powers of 2 (j<%d): %s" % (JCF, pow2))

# ----------------------------------------------------------------------------
# S2  enclosure of e and Pade error bounds
# ----------------------------------------------------------------------------
emit("")
emit("== S2 enclosure of e and Pade error ==")
MF = factorial(MFACT)
A_M = sum(MF // factorial(j) for j in range(MFACT + 1))
E_DEN = MFACT * MF
E_LO = A_M * MFACT            # S_M
E_HI = A_M * MFACT + 1        # S_M + 1/(M M!)  > e
emit("enclosure S_M < e < S_M + 1/(M*M!), M=%d, width 2^-%d"
     % (MFACT, E_DEN.bit_length() - 1))
e_lo = Fraction(E_LO, E_DEN)
e_hi = Fraction(E_HI, E_DEN)
need(Fraction(2718281828, 10 ** 9) < e_lo and e_hi < Fraction(2718281829, 10 ** 9),
     "e decimal sanity")

for k in range(0, 61):
    lo = D[k] * e_lo - E[k]
    hi = D[k] * e_hi - E[k]
    base = Fraction(factorial(k), factorial(2 * k + 1))
    if k % 2 == 0:   # D e - E > 0
        need(lo > base and hi < e_lo * base, "Pade error band k=%d" % k)
    else:            # E - D e > 0, lies in [-hi, -lo]
        need(-hi > base and -lo < e_lo * base, "Pade error band k=%d" % k)
emit("k!/(2k+1)! < |D_k e - E_k| < e k!/(2k+1)!, sign (-1)^k, 0<=k<=60: ok")

# ----------------------------------------------------------------------------
# S3  binary digits of e, GF-183, windows, explicit count
# ----------------------------------------------------------------------------
emit("")
emit("== S3 GF-183 dyadic bound and explicit transition count ==")
LDIG = 2 * NMAX + 8
fl_lo = (E_LO << LDIG) // E_DEN
fl_hi = (E_HI << LDIG) // E_DEN
need(fl_lo == fl_hi, "digit certification at depth %d" % LDIG)
FRAC_BITS = fl_lo - (2 << LDIG)       # integer part of e is 2
need(0 < FRAC_BITS < (1 << LDIG), "fractional bits range")
bits = [0] + [(FRAC_BITS >> (LDIG - i)) & 1 for i in range(1, LDIG + 1)]   # bits[1..]
emit("first 64 fractional binary digits of e: " + "".join(str(b) for b in bits[1:65]))


def frac_dist_interval(N):
    """certified interval [lo, hi] for ||2^N e|| (exact Fractions)."""
    a = Fraction(E_LO << N, E_DEN)
    b = Fraction(E_HI << N, E_DEN)
    fa = a - (a.numerator // a.denominator)
    fb = b - (a.numerator // a.denominator)
    need(fb < 1, "no integer crossing at N=%d" % N)
    half = Fraction(1, 2)
    need((fa < half and fb < half) or (fa > half and fb > half), "half side N=%d" % N)
    if fa < half:
        return fa, fb
    return 1 - fb, 1 - fa


min_kappa = None
exc_half = []
lo0, hi0 = frac_dist_interval(0)
need(Fraction(1, 4) < lo0 and hi0 < Fraction(1, 3), "N=0: 1/4 < ||e|| = 3-e < 1/3")
emit("N=0 is special: 1/4 < ||e|| = 3-e < 1/3")
for N in range(1, NMAX + 1):
    lo, hi = frac_dist_interval(N)
    kap_lo = lo * (1 << N)
    need(3 * kap_lo > 1, "GF-183 ||2^N e|| > 2^-N/3 at N=%d" % N)
    if hi * (1 << N) * 2 < 1:
        exc_half.append(N)
    if N >= 8 and (min_kappa is None or kap_lo < min_kappa):
        min_kappa = kap_lo
emit("||2^N e|| > 2^-N/3 for 1<=N<=%d: ok" % NMAX)
emit("N with ||2^N e|| < 2^-N/2 (needs 2^N = even intermediate q_j): %s" % exc_half)
need(exc_half == [5], "exceptional list is [5]")
emit("min over 8<=N<=%d of 2^N ||2^N e|| exceeds 16: %s" % (NMAX, min_kappa > 16))


def run_len(bseq, start):
    h = 1
    while bseq[start + h] == bseq[start]:
        h += 1
    return h


win_bad_2N2 = [N for N in range(0, NMAX + 1) if run_len(bits, N + 1) >= N + 2]
win_bad_2N1 = [N for N in range(0, NMAX + 1) if run_len(bits, N + 1) >= N + 1]
emit("N<=%d with digits N+1..2N+2 constant: %s" % (NMAX, win_bad_2N2))
emit("N<=%d with digits N+1..2N+1 constant: %s" % (NMAX, win_bad_2N1))
need(win_bad_2N2 == [], "window [N+1,2N+2] nonconstant")
need(win_bad_2N1 == [0, 5], "window [N+1,2N+1] exceptions {0,5}")

trans = [t for t in range(1, LDIG) if bits[t] != bits[t + 1]]


def T_count(tlist, N):
    return sum(1 for t in tlist if t <= N - 1)


for N in range(1, 2 * NMAX + 1):
    need(T_count(trans, N) >= ilog2_floor(N), "T_e(N) >= floor(log2 N) at N=%d" % N)
emit("T_e(N) >= floor(log2 N) for 1<=N<=%d: ok" % (2 * NMAX))
emit("finite measurement T_e(N) at N=1000,2000,4000,6000: %s"
     % [T_count(trans, N) for N in (1000, 2000, 4000, 6000)])

# ----------------------------------------------------------------------------
# S4  Theorem A on certified digits
# ----------------------------------------------------------------------------
emit("")
emit("== S4 Theorem A: run length versus ||2^N e|| ==")
maxratio = Fraction(0)
arg = None
for N in range(0, NMAX + 1):
    H = run_len(bits, N + 1)
    lo, hi = frac_dist_interval(N)
    need(Fraction(1, 1 << (H + 1)) <= lo and hi <= Fraction(1, 1 << H),
         "2^-(H+1) <= ||2^N e|| <= 2^-H at N=%d" % N)
    if N >= 100 and Fraction(H, N) > maxratio:
        maxratio = Fraction(H, N)
        arg = N
for j in range(len(trans) - 1):
    if trans[j + 1] <= NMAX:
        need(run_len(bits, trans[j] + 1) == trans[j + 1] - trans[j],
             "H_{n_j} = n_{j+1}-n_j")
emit("2^-(H_N+1) <= ||2^N e|| <= 2^-H_N and H_{n_j}=n_{j+1}-n_j for N<=%d: ok" % NMAX)
emit("finite measurement max_{100<=N<=%d} H_N/N = %s at N=%d" % (NMAX, maxratio, arg))

# ----------------------------------------------------------------------------
# S5  Theorem B: matched Pade residue reduction
# ----------------------------------------------------------------------------
emit("")
emit("== S5 Theorem B: matched Pade residues ==")


def B_ok(k, N):
    # 3 k! 2^(2N+3) <= (2k+1)! D_k
    return 3 * factorial(k) * (1 << (2 * N + 3)) <= factorial(2 * k + 1) * D[k]


for k in range(KPADE - 1):
    # B_{k+1} <= B_k / 6 where B_k = 3 k!/((2k+1)! D_k)
    lhs = 6 * factorial(k + 1) * factorial(2 * k + 1) * D[k]
    rhs = factorial(k) * factorial(2 * k + 3) * D[k + 1]
    need(lhs <= rhs, "B_{k+1} <= B_k/6 at k=%d" % k)
emit("B_{k+1} <= B_k/6 for k<%d: ok" % (KPADE - 1))

kN = []
k = 0
for N in range(0, NMAX + 1):
    while not B_ok(k, N):
        k += 1
        need(k < KPADE, "KPADE too small")
    if k > 0:
        need(not B_ok(k - 1, N), "minimality")
    kN.append(k)
for N in range(NMAX):
    need(kN[N + 1] - kN[N] in (0, 1), "k(N+1)-k(N) in {0,1}")
emit("k(N) nondecreasing with steps in {0,1}; k(0)=%d, k(1000)=%d, k(%d)=%d"
     % (kN[0], kN[1000], NMAX, kN[NMAX]))

worst_lo = None
worst_hi = None
min_rho_ratio = None
for N in range(1, NMAX + 1):
    k = kN[N]
    Dk = D[k]
    # size bounds: D_k^2 (2k+1) >= 12 * 4^N ; D_k^2 (2k-1) < (4k-1)^2 * 24 * 4^N
    need(Dk * Dk * (2 * k + 1) >= 12 * (1 << (2 * N)), "lower size N=%d" % N)
    need(k >= 1 and Dk * Dk * (2 * k - 1) < (4 * k - 1) ** 2 * 24 * (1 << (2 * N)),
         "upper size N=%d" % N)
    r = ((E[k] << N) % Dk)
    rho = r if 2 * r <= Dk else r - Dk
    need(rho != 0, "rho nonzero")
    need((rho * D[k - 1] - (-1) ** (k - 1) * (1 << (N + 1))) % Dk == 0,
         "rho_N D_{k-1} = (-1)^(k-1) 2^(N+1) mod D_k at N=%d" % N)
    H = run_len(bits, N + 1)
    ar = abs(rho)
    # 2^(H-1) < D/|rho| < 2^(H+2)
    need(ar * (1 << (H + 2)) > Dk, "upper residue bracket N=%d" % N)
    need(H >= 1 and (ar << (H - 1)) < Dk, "lower residue bracket N=%d" % N)
    # sharper: 5/8 ||2^N e|| < |rho|/D < 11/8 ||2^N e||
    lo, hi = frac_dist_interval(N)
    q = Fraction(ar, Dk)
    need(Fraction(5, 8) * hi < q and q < Fraction(11, 8) * lo, "5/8..11/8 bracket N=%d" % N)
    if N >= 1000:
        rr = Fraction(ar.bit_length(), N)
        if min_rho_ratio is None or rr < min_rho_ratio:
            min_rho_ratio = rr
emit("for 1<=N<=%d: 12*4^N <= (2k+1)D_k^2, (2k-1)D_k^2 < 24(4k-1)^2 4^N, k=k(N): ok" % NMAX)
emit("for 1<=N<=%d: 5/8||2^N e|| < |rho_N|/D_k(N) < 11/8||2^N e||, rho_N=2^N E_k mod+- D_k: ok"
     % NMAX)
emit("for 1<=N<=%d: 2^(H_N-1) < D_k(N)/|rho_N| < 2^(H_N+2): ok" % NMAX)
emit("for 1<=N<=%d: rho_N * D_{k-1} = (-1)^(k-1) 2^(N+1) (mod D_k), k=k(N): ok" % NMAX)
emit("finite measurement min_{1000<=N<=%d} bitlen(|rho_N|)/N = %s" % (NMAX, min_rho_ratio))

# ----------------------------------------------------------------------------
# S6  guarded ranges
# ----------------------------------------------------------------------------
emit("")
emit("== S6 guarded ranges: factorial S_m versus Pade E_k/D_k ==")


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def certified_depth(lo, hi):
    """largest J with floor(2^J lo) == floor(2^J hi) (lo<hi Fractions)."""
    J = 0
    while True:
        a = (lo.numerator << (J + 1)) // lo.denominator
        b = (hi.numerator << (J + 1)) // hi.denominator
        if a != b:
            return J
        J += 1


def grid_guard(center, eps):
    """largest J such that the reduced-grid guard certifies depth J."""
    den = center.denominator
    a = v2(den)
    qodd = den >> a
    J = a
    if qodd * (1 << J) * eps >= 1:
        return None
    while qodd * (1 << (J + 1)) * eps < 1:
        J += 1
    return J


emit("  m  log2(m!)  a=v2(den)  grid-guard G  box-certified C")
for m in (10, 20, 40, 80, 160, 320):
    Sm = Fraction(sum(factorial(m) // factorial(j) for j in range(m + 1)), factorial(m))
    eps = Fraction(1, m * factorial(m))
    G = grid_guard(Sm, eps)
    C = certified_depth(Sm, Sm + eps)
    a = v2(Sm.denominator)
    lm = ilog2_floor(factorial(m))
    need(G is not None and G <= a + ilog2_floor(m * (factorial(m) // Sm.denominator)) + 2,
         "factorial guard bound m=%d" % m)
    emit("%4d %8d %9d %12d %15d" % (m, lm, a, G, C))
emit("  k  log2 D_k  grid-guard G  box-certified C  (eps = 3k!/((2k+1)!D_k))")
for k in (10, 20, 40, 80, 160):
    c = Fraction(E[k], D[k])
    eps = Fraction(3 * factorial(k), factorial(2 * k + 1) * D[k])
    G = grid_guard(c, eps)
    C = certified_depth(c - eps, c + eps)
    emit("%4d %8d %12d %15d" % (k, ilog2_floor(D[k]), G, C))
# matched-scale residue moduli: factorial centre needs m! >= 4^N
emit("matched-scale residue moduli (N, Pade log2 D_k(N), factorial log2 odd-den of S_m(N)):")
for N in (250, 500, 1000):
    m = 1
    while factorial(m + 1) * m < (1 << (2 * N + 3)):
        m += 1
    m += 1
    Sm = Fraction(sum(factorial(m) // factorial(j) for j in range(m + 1)), factorial(m))
    oden = Sm.denominator >> v2(Sm.denominator)
    emit("  N=%d  k=%d log2D=%d   m=%d log2(odd den)=%d"
         % (N, kN[N], ilog2_floor(D[kN[N]]), m, ilog2_floor(oden)))

# ----------------------------------------------------------------------------
# S7  barriers
# ----------------------------------------------------------------------------
emit("")
emit("== S7 barriers ==")
LB = 1 << 13
# R: b_n = floor(log2 n) mod 2
Rb = [0] + [ilog2_floor(n) % 2 for n in range(1, LB + 2)]
Rtrans = [t for t in range(1, LB + 1) if Rb[t] != Rb[t + 1]]
for N in range(1, LB + 1):
    need(T_count(Rtrans, N) == ilog2_floor(N), "T_R(N)=floor(log2 N) N=%d" % N)
for N in range(0, LB // 2):
    need(run_len(Rb, N + 1) <= N + 1, "R run <= N+1")
emit("R: T_R(N) = floor(log2 N) exactly and H_N <= N+1, for N<=%d: ok" % LB)
# R equals 2*sum_{j>=1} (-1)^(j+1) 2^(-2^j): compare first 2^12 bits
JR = 12
Rval = 2 * sum(Fraction((-1) ** (j + 1), 1 << (1 << j)) for j in range(1, JR + 1))
Rint = (Rval.numerator << (1 << JR)) // Rval.denominator
Rbits_formula = [(Rint >> ((1 << JR) - i)) & 1 for i in range(1, (1 << JR) - 1)]
need(Rbits_formula == Rb[1:(1 << JR) - 1], "R closed form")
emit("R = 2*sum_{j>=1} (-1)^(j+1) 2^(-2^j) (first %d bits): ok" % ((1 << JR) - 2))


def base4(bitseq, npairs):
    return [2 * bitseq[2 * i - 1] + bitseq[2 * i] for i in range(1, npairs + 1)]


Kb = [0] + [1 if (n & (n - 1)) == 0 else 0 for n in range(1, LB + 2)]
K2b = [0, 0] + Kb[1:LB + 1]                    # K/2
Kc = [0] + [1 - b for b in Kb[1:]]             # 1-K
K2c = [0] + [1 - b for b in K2b[1:]]           # 1-K/2
fam = [("K", Kb), ("K/2", K2b), ("1-K", Kc), ("1-K/2", K2c)]
npairs = LB // 2 - 1
for name, bs in fam:
    d4 = base4(bs, npairs)
    seen_all = sorted(set(d4))
    seen_tail = sorted(set(d4[2:]))
    emit("  %-6s base-4 digits used: all=%s, from 3rd digit on=%s" % (name, seen_all, seen_tail))
need(3 not in base4(K2b, npairs) and 2 not in base4(Kb, npairs)
     and 1 not in base4(Kc, npairs) and 0 not in base4(K2c, npairs),
     "each base-4 digit avoided by one of K, K/2, 1-K, 1-K/2")
emit("digit 0 avoided by 1-K/2, 1 by 1-K, 2 by K, 3 by K/2 (first %d digits): ok" % npairs)
Ktrans = [t for t in range(1, LB + 1) if Kb[t] != Kb[t + 1]]
for N in range(4, LB + 1):
    need(T_count(Ktrans, N) in (2 * ilog2_floor(N) - 2, 2 * ilog2_floor(N) - 1,
                                2 * ilog2_floor(N)), "T_K(N)")
emit("T_K(N) = 2 floor(log2 N) + O(1) for N<=%d: ok" % LB)


def cf_certified(lo, hi, maxterms):
    out = []
    while len(out) < maxterms:
        a = lo.numerator // lo.denominator
        b = hi.numerator // hi.denominator
        if a != b:
            break
        out.append(a)
        lo, hi = lo - a, hi - a
        if lo == 0 or hi == 0:
            break
        lo, hi = 1 / hi, 1 / lo
    return out


JK = 13
Klo = sum(Fraction(1, 1 << (1 << k)) for k in range(0, JK + 1))
Khi = Klo + Fraction(2, 1 << (1 << (JK + 1)))
cfK = cf_certified(Klo, Khi, 4000)
emit("Kempner K: %d certified partial quotients, values used %s, first 16 %s"
     % (len(cfK), sorted(set(cfK[1:])), cfK[:16]))
need(max(cfK[1:]) <= 6 and len(cfK) > 1000, "K partial quotients <= 6 (finite)")
Rlo = 2 * sum(Fraction((-1) ** (j + 1), 1 << (1 << j)) for j in range(1, JK + 1))
Rw = Fraction(4, 1 << (1 << (JK + 1)))
cfR = cf_certified(Rlo - Rw, Rlo + Rw, 4000)
emit("R: %d certified partial quotients, max %d, values used %s"
     % (len(cfR), max(cfR[1:]), sorted(set(cfR[1:]))))


def cf_exact(x):
    out = []
    while True:
        a = x.numerator // x.denominator
        out.append(a)
        x = x - a
        if x == 0:
            return out
        x = 1 / x


def cf_value(a0, word):
    x = Fraction(word[-1])
    for a in reversed(word[:-1]):
        x = a + 1 / x
    return a0 + 1 / x


# folding induction for R_n = 2 sum_{j=1}^n (-1)^(j+1) 2^(-2^j)
#   R_{n+1} = R_n + (-1)^n / (2 q_n^2),  q_n = 2^(2^n - 1) = reduced denominator of R_n
#   w_{n+1} = w_n, 1, 1, 1, a_{L-1}, ..., a_1          if L = n (mod 2)
#   w_{n+1} = a_1..a_{L-1}, 1, 1, 1, 2, a_{L-1}, ..., a_1   otherwise
w = None
for n in range(1, 13):
    Rn = 2 * sum(Fraction((-1) ** (j + 1), 1 << (1 << j)) for j in range(1, n + 1))
    need(Rn.denominator == 1 << ((1 << n) - 1), "reduced denominator of R_n")
    c = cf_exact(Rn)
    need(c[0] == 0, "a_0 = 0")
    word = c[1:]
    if n == 3:
        w = word
    if n > 3:
        L = len(w)
        if L % 2 == (n - 1) % 2:
            pred = w + [1, 1, 1] + list(reversed(w[:-1]))
        else:
            pred = w[:-1] + [1, 1, 1, 2] + list(reversed(w[:-1]))
        need(pred == word, "folding recursion at n=%d" % n)
        need(cf_value(0, pred) == Rn, "folding value at n=%d" % n)
        w = word
    if n >= 3:
        need(set(word) <= {1, 2} and word[0] == 2 and word[-1] == 2 and len(word) % 2 == 0,
             "R_n word invariant at n=%d" % n)
        # folding identity check: R_{n+1} - R_n = (-1)^n/(2 q_n^2)
        Rn1 = Rn + Fraction((-1) ** n, 2 * Rn.denominator ** 2)
        need(Rn1 == 2 * sum(Fraction((-1) ** (j + 1), 1 << (1 << j)) for j in range(1, n + 2)),
             "increment identity n=%d" % n)
emit("R_n CF words: invariant {entries in {1,2}, first=last=2, even length} and folding")
emit("  recursion verified exactly for 3<=n<=12 (inductive proof in note, Barrier D-I)")
# 2R : base-4 digits only {0,3}
R2b = [0] + Rb[2:LB + 2]
d4 = base4(R2b, LB // 2 - 1)
need(set(d4) <= {0, 3}, "2R base-4 digits in {0,3}")
R2trans = [t for t in range(1, LB - 1) if R2b[t] != R2b[t + 1]]
for N in range(1, LB - 2):
    need(T_count(R2trans, N) == ilog2_floor(N + 1) - 1, "T_2R(N) = floor(log2(N+1))-1")
emit("2R: base-4 digits all in {0,3} and T_2R(N) = floor(log2(N+1))-1 for N<%d: ok" % (LB - 2))

# ----------------------------------------------------------------------------
# S8  Phase 46 countermodel replay
# ----------------------------------------------------------------------------
emit("")
emit("== S8 Phase 46 Barrier 12 replay ==")
for r in (15, 31, 63):
    x = Fraction(1, (1 << r) - 1)
    L = 8 * r
    xb = [0] + [((x.numerator << i) // x.denominator) & 1 for i in range(1, L + 2)]
    tc = sum(1 for t in range(1, L) if xb[t] != xb[t + 1])
    need(tc <= 2 * 8 + 2, "few transitions r=%d" % r)
    emit("  1/(2^%d-1): odd denominator, first %d digits have %d transitions" % (r, L, tc))

digest = hashlib.sha256("\n".join(OUT).encode("ascii")).hexdigest()
sys.stdout.write("RECEIPT sha256(stdout-before-receipt)=%s lines=%d\n" % (digest, len(OUT)))
