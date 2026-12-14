"""Phase 68 C: exact checks for signed quadratic lifts (sqrt2, sqrt8=2sqrt2, phi, 2phi).

Everything is integer / Fraction arithmetic. Sine magnitudes are certified
enclosures (alternating Taylor series with directed rounding, Machin pi).
No assert statements: every check increments FAIL and the exit code is 1
if any check fails. Finite digit statistics printed here are measurements only.
Run:  python3 -I -B quadratic.py   and   python3 -I -B -O quadratic.py
"""
import sys
from fractions import Fraction as Fr
from math import isqrt

FAIL = 0
def check(ok, label):
    global FAIL
    if not ok:
        FAIL += 1
        print("FAIL", label)
    return ok

# y = (a + sqrt(D))/2, minimal polynomial t^2 - a t - c, c = (D - a^2)/4
ROOTS = [("sqrt2", 0, 8), ("sqrt8", 0, 32), ("phi", 1, 5), ("2phi", 2, 20)]
J = 1200          # orbit length for exact lift checks
Q = 224           # fixed-point bits for certified sine enclosures

def floor_k3jy(a, D, k, j):
    """floor(k * 3^j * y) exactly."""
    t = 3 ** j
    return (k * a * t + isqrt(k * k * D * t * t)) // 2

def cmp_u(a, D, j, Nj, p, q):
    """sign(u_j - p/q), u_j = 3^j y - N_j, exact (q > 0)."""
    t = 3 ** j
    R = 2 * (q * Nj + p) - q * a * t          # compare sqrt(q^2 D 9^j) with R
    if R < 0:
        return 1
    L2 = q * q * D * t * t
    return (L2 > R * R) - (L2 < R * R)

# ---------------- pi enclosure (Machin, integer, directed) ----------------
def atan_inv_bounds(x, S):
    lo = hi = 0
    k = 0
    while True:
        den = (2 * k + 1) * x ** (2 * k + 1)
        tl, th = S // den, -(-S // den)
        if tl == 0:      # this and all later terms are < 1 ulp; alternating remainder < 1 ulp
            break
        if k % 2 == 0:
            lo += tl; hi += th
        else:
            lo -= th; hi -= tl
        k += 1
    # remainder bounded by next term (< 1 ulp): widen by 1
    return lo - 1, hi + 1

SC = 1 << (Q + 8)
a5 = atan_inv_bounds(5, SC); a239 = atan_inv_bounds(239, SC)
PI_LO = 16 * a5[0] - 4 * a239[1]
PI_HI = 16 * a5[1] - 4 * a239[0]
PI50 = 314159265358979323846264338327950288419716939937510
check(PI_LO * 10 ** 50 <= (PI50 + 1) * SC and PI50 * SC <= PI_HI * 10 ** 50,
      "Machin pi enclosure agrees with 50 decimal digits")

def sin_bounds(Zlo, Zhi, S):
    """Enclosure of sin(z), z in [Zlo/S, Zhi/S], 0 <= z <= pi/2. Returns (lo, hi) ints at scale S."""
    def chain(Z, rnd_up):
        terms = [Z]
        T = Z
        k = 1
        while T > 1:
            num = T * Z * Z
            den = S * S * (2 * k) * (2 * k + 1)
            T = -(-num // den) if rnd_up else num // den
            terms.append(T)
            k += 1
        return terms
    lowT = chain(Zlo, False); highT = chain(Zhi, True)
    n = max(len(lowT), len(highT)) + 2
    lowT += [0] * (n - len(lowT)); highT += [0] * (n - len(highT))
    # lower: end on a subtracted term (odd K); upper: end on an added term (even K)
    Klo = n - 1 if (n - 1) % 2 == 1 else n - 2
    Khi = n - 1 if (n - 1) % 2 == 0 else n - 2
    lo = sum(lowT[k] if k % 2 == 0 else -highT[k] for k in range(Klo + 1))
    hi = sum(highT[k] if k % 2 == 0 else -lowT[k] for k in range(Khi + 1))
    # one extra ulp of slack per term for the remainder of the last chain step
    return lo - n, hi + n

print("== Phase 68 C quadratic.py ==")
print("J =", J, " Q =", Q)

# ---------------- 1. lift identities, trit criterion, 3-adic run law ----------------
results = {}
for name, a, D in ROOTS:
    c = (D - a * a) // 4
    fl = [floor_k3jy(a, D, 1, j) for j in range(J + 1)]
    dig = [None] + [fl[j] - 3 * fl[j - 1] for j in range(1, J + 1)]   # dig[j] = d_j, j>=1
    N = [(floor_k3jy(a, D, 2, j) + 1) // 2 for j in range(J + 1)]
    w = [None] + [N[j] - 3 * N[j - 1] for j in range(1, J + 1)]
    F = [N[j] ** 2 - a * 3 ** j * N[j] - c * 9 ** j for j in range(J + 1)]
    bad = {"rec": 0, "sign": 0, "trit1": 0, "mod3": 0, "run": 0, "wrange": 0, "s1": 0,
           "low_high": 0, "corr": 0, "omitwin": 0}
    for j in range(J):
        if F[j + 1] != 9 * F[j] + 6 * w[j + 1] * N[j] + w[j + 1] ** 2 - a * 3 ** (j + 1) * w[j + 1]:
            bad["rec"] += 1
    for j in range(J + 1):
        su = cmp_u(a, D, j, N[j], 0, 1)
        if su == 0 or (F[j] > 0) != (su < 0):
            bad["sign"] += 1
    for j in range(1, J + 1):
        if w[j] not in (-1, 0, 1):
            bad["wrange"] += 1
        if (dig[j] == 1) != (w[j] * F[j] < 0):
            bad["trit1"] += 1
        if F[j] % 3 != (w[j] * w[j]) % 3:
            bad["mod3"] += 1
        if w[j] == 0 and F[j] != 9 * F[j - 1]:
            bad["run"] += 1
        # S1: sine sign flip between j-1 and j iff trit d_j = 1
        if ((fl[j] - fl[j - 1]) % 2 == 1) != (dig[j] == 1):
            bad["s1"] += 1
    # S2 pairing: w_{j+1}!=0 iff |u_j|>1/6 ; low (1/6<|u_j|<1/4) => |u_{j+1}|>1/4
    absu_cmp = lambda j, p, q: (cmp_u(a, D, j, N[j], p, q) if cmp_u(a, D, j, N[j], 0, 1) > 0
                               else -cmp_u(a, D, j, N[j], -p, q))
    cls = []
    for j in range(J):
        g6 = absu_cmp(j, 1, 6); g4 = absu_cmp(j, 1, 4)
        cls.append("H" if g4 >= 0 else ("L" if g6 > 0 else "Z"))
        if (g6 > 0) != (w[j + 1] != 0):
            bad["corr"] += 1
    for j in range(J - 1):
        if cls[j] == "L" and cls[j + 1] != "H":
            bad["low_high"] += 1
    # consecutive nonzero corrections j<k: w_k = -w_j  iff  d_j != 1  (exact, every pair)
    last = None
    for j in range(1, J + 1):
        if w[j] != 0:
            if last is not None and ((w[j] == -w[last]) != (dig[last] != 1)):
                bad["omitwin"] += 1
            last = j
    for k, v in bad.items():
        check(v == 0, "%s %s count=%d" % (name, k, v))
    results[name] = dict(a=a, D=D, c=c, fl=fl, dig=dig, N=N, w=w, F=F, cls=cls)
    ones = [j for j in range(1, J + 1) if dig[j] == 1]
    gaps = [ones[0]] + [ones[i + 1] - ones[i] for i in range(len(ones) - 1)]
    mg = max(gaps); at = ones[gaps.index(mg)]
    nlow = cls.count("L")
    print("%-5s first 8 trits %s | ones<=%d: %d | max gap between ones %d (ending at %d) | low classes %d | all lift checks %s"
          % (name, "".join(str(dig[j]) for j in range(1, 9)), J, len(ones), mg, at, nlow,
             "ok" if all(v == 0 for v in bad.values()) else "FAIL"))

# ---------------- 2. C2: change counts and doubling windows ----------------
def changes_upto(dig, N):   # T(N) = #{1<=i<N: d_i != d_{i+1}}
    return sum(1 for i in range(1, N) if dig[i] != dig[i + 1])

for name in ("sqrt2", "phi"):
    dig = results[name]["dig"]
    viol_rep = [Nn for Nn in range(4, J + 1) if changes_upto(dig, Nn) < 3 + (Nn - 3).bit_length() - 1]
    viol_old = [Nn for Nn in range(3, J + 1) if changes_upto(dig, Nn) < 2 + (Nn - 2).bit_length() - 1]
    check(not viol_rep, name + " repaired T(N) >= 3+floor(log2(N-3)), 4<=N<=J")
    check(not viol_old, name + " inherited T(N) >= 2+floor(log2(N-2)), 3<=N<=J")
    # window theorem: n+1..2n-1 not constant for n>=3
    wf = [n for n in range(3, J // 2) if len(set(dig[n + 1:2 * n])) == 1]
    check(not wf, name + " windows n+1..2n-1 nonconstant 3<=n<J/2")
    # counting of full windows: n = 2+2^k, left-index range [3+2^k, 2+2^(k+1)]
    tight = sum(1 for Nn in range(4, J + 1) if changes_upto(dig, Nn) == 3 + (Nn - 3).bit_length() - 1)
    print("%-5s first4=%s  repaired bound attained at %d of %d cuts N<=%d"
          % (name, "".join(map(str, dig[1:5])), tight, J - 3, J))

# inherited explanation: windows n=2^k+1 with k>=1 have left indices [2^k+2, 2^(k+1)+1]
# a window is counted for T(N) only if 2^(k+1)+1 <= N-1.  Count with k>=1 vs k>=0.
mis = 0
for Nn in range(4, 4097):
    k1 = sum(1 for k in range(1, 40) if 2 ** (k + 1) + 1 <= Nn - 1)
    k0 = sum(1 for k in range(0, 40) if 2 ** (k + 1) + 1 <= Nn - 1)
    if 2 + k0 != 2 + (Nn - 2).bit_length() - 1:
        mis += 1
    if 2 + k1 == 2 + (Nn - 2).bit_length() - 1:
        mis += 1
check(mis == 0, "inherited count: k must start at 0 (n=2), not k=1")
print("inherited Doubling count: correct total 2+floor(log2(N-2)) needs windows k=0..floor(log2(N-2))-1; "
      "the stated range 1<=k<=floor(log2(N-2)) contains one window not inside the first N trits and omits n=2")

# s = 2 doubling windows: positions n+1..2n of sqrt8 and of 2phi (frac(2phi)=frac(sqrt5))
for name, n0 in (("sqrt8", 3), ("2phi", 2)):
    dig = results[name]["dig"]
    bad_n = [n for n in range(1, J // 2) if len(set(dig[n + 1:2 * n + 1])) == 1]
    check(all(n < n0 for n in bad_n), name + " windows n+1..2n nonconstant for n>=%d" % n0)
    bad2 = [n for n in range(1, J // 2) if n >= 2 and len(set(dig[n + 1:2 * n])) == 1]
    print("%-5s constant windows n+1..2n at n in %s ; constant n+1..2n-1 (n>=2) at %s"
          % (name, bad_n, bad2[:10]))

# balanced-support byproduct for all four roots: W_*(N) = sum_{i=1}^N |w_i| >= floor(log2 N), 2<=N<=J
for name, a, D in ROOTS:
    w = results[name]["w"]
    Ws = 0
    badW = 0
    for Nn in range(1, J + 1):
        Ws += abs(w[Nn])
        if Nn >= 2 and Ws < Nn.bit_length() - 1:
            badW += 1
    check(badW == 0 and w[1] != 0, name + " W_*(N) >= floor(log2 N) for 2<=N<=J and w_1 != 0")

# the exceptional Pell solution behind sqrt8 at n=2: 51^2 - 32*81 = 9 ; 17^2 - 32*9 = 1
check(51 ** 2 - 32 * 81 == 9 and 17 ** 2 - 32 * 9 == 1, "sqrt8 n=1,2 exceptional norms")
# Fibonacci powers of 3: 3 | F_k iff 4|k ; 9 | F_k iff 12|k ; F_12 = 144 even
fib = [0, 1]
for _ in range(200):
    fib.append(fib[-1] + fib[-2])
def is_pow3(n):
    while n % 3 == 0:
        n //= 3
    return n == 1
p3 = [k for k in range(1, 200) if fib[k] > 1 and is_pow3(fib[k])]
check(p3 == [4], "only Fibonacci power of 3 above 1 (k<200) is F_4 = 3: got %s" % p3)
check(all((fib[k] % 9 == 0) == (k % 12 == 0) for k in range(1, 200)) and fib[12] == 144,
      "9 | F_k iff 12 | k (k<200), F_12 = 144")

# ---------------- 3. Support.md constants, independent exact recomputation ----------------
def cbrt_bracket(n, den_bits=60):
    # bracket of n^(1/3) with denominator 2^den_bits
    S = 1 << den_bits
    lo, hi = 0, (n + 1) * S
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** 3 <= n * S ** 3:
            lo = mid
        else:
            hi = mid
    return Fr(lo, S), Fr(hi, S)

c4, c16, c25 = cbrt_bracket(4), cbrt_bracket(16), cbrt_bracket(25)   # 2^p, 4^p, 5^p with p=2/3
C_lo = (c25[0] + c16[0]) / (c16[1] + c4[1]); C_hi = (c25[1] + c16[1]) / (c16[0] + c4[0])
a_lo, a_hi = 1 / cbrt_bracket(4)[1], 1 / cbrt_bracket(4)[0]          # a = 2^(-2/3)
check(Fr(1325429, 10 ** 6) < C_lo and C_hi < Fr(1325430, 10 ** 6), "C in (1.325429,1.325430)")
check(Fr(62996, 10 ** 5) < a_lo, "a > 0.62996")
check(C_lo - a_hi > Fr(69, 100), "C - a > 0.69")
check(C_lo ** 3 > Fr(9, 4), "C^3 > 9/4")
check((Fr(2, 3)) ** 3 * Fr(3, 4) < Fr(63, 100) ** 3, "(2/3)(3/4)^(1/3) < 0.63")
check(C_lo - Fr(63, 100) > Fr(69, 100), "C - 0.63 > 0.69")
r = Fr(16, 25)
check(sum((r * r - Fr(k, 10 ** 4) ** 2) ** 0 for k in range(1)) == 1 and
      (r ** 5 - Fr(2, 3) * r ** 5 + r ** 5 / 5) == Fr(8, 15) * r ** 5, "int_0^r (r^2-u^2)^2 du = 8r^5/15")

def support_contradiction(L):
    """True iff the Support.md chain is contradictory at ell <= L (rigorous directed bounds)."""
    m0 = (Fr(2, 3) - 4 / L ** 3) / a_lo
    if not (0 < m0 < 1):
        return False
    slope = C_hi - 2 * r * r * (C_lo - 1) * a_lo
    if slope <= Fr(69, 100):
        return False
    const = (C_hi - 1) * a_hi * (r ** 4 - Fr(8, 15) * r ** 5)
    br = slope * m0 + const - Fr(23, 100) * m0 ** 3
    return br > 0 and L ** 3 * br < Fr(12, 5)

check(support_contradiction(Fr(19862, 10 ** 4)), "Support.md contradiction at L=1.9862")
lo, hi = Fr(19862, 10 ** 4), Fr(2)
for _ in range(40):
    mid = (lo + hi) / 2
    if support_contradiction(mid):
        lo = mid
    else:
        hi = mid
print("Support chain (r=16/25, 0.69 & 0.23 losses) closes up to L =", lo, "(directed bounds)")
best = (Fr(0), None)
for num in range(50, 76):
    rr = Fr(num, 100)
    def sc(L, rr=rr):
        m0 = (Fr(2, 3) - 4 / L ** 3) / a_lo
        slope = C_hi - 2 * rr * rr * (C_lo - 1) * a_lo
        const = (C_hi - 1) * a_hi * (rr ** 4 - Fr(8, 15) * rr ** 5)
        if not (0 < m0 < 1) or slope <= Fr(69, 100):
            return False
        br = slope * m0 + const - Fr(23, 100) * m0 ** 3
        return br > 0 and L ** 3 * br < Fr(12, 5)
    lo2, hi2 = Fr(19), Fr(21)
    lo2, hi2 = lo2 / 10, hi2 / 10
    if not sc(lo2):
        continue
    for _ in range(30):
        mid = (lo2 + hi2) / 2
        if sc(mid):
            lo2 = mid
        else:
            hi2 = mid
    if lo2 > best[0]:
        best = (lo2, rr)
print("best r in {0.50..0.75}: r =", best[1], " closes up to L =", best[0])
# Phase 65 constant
p65 = 6 + Fr(6, 5) * (cbrt_bracket(2)[0] / cbrt_bracket(3)[1] + 1 / cbrt_bracket(6)[1])
check(p65 > Fr(1975422, 10 ** 6) ** 3, "Phase65 [6+(6/5)((2/3)^(1/3)+(1/6)^(1/3))]^(1/3) > 1.975422")

# ---------------- 4. certified signed sine sums ----------------
S2Q = 1 << Q
sq2_lo = Fr(isqrt(2 * S2Q * S2Q), S2Q); sq2_hi = sq2_lo + Fr(1, S2Q)
thr = Fr(19862, 10 ** 4) / sq2_hi      # lower bound for 1.9862/sqrt2
print("C1 target threshold 1.9862/sqrt2 >", thr)
for name, a, D in ROOTS:
    R = results[name]; N = R["N"]; fl = R["fl"]; w = R["w"]
    Jm = 900
    S_lo = S_hi = V_lo = V_hi = B_lo = 0
    Wc = 0
    bad_s2v = bad_s2b = 0
    below = []
    minratio = None
    for j in range(Jm):
        t = 3 ** j
        M = a * t * (S2Q << 1) + isqrt(D * t * t * (S2Q << 1) ** 2)   # floor(2^(Q+1) * 2 * 3^j y)
        U = M - 2 * N[j] * (S2Q << 1)                                  # 2^(Q+1)*2*u_j in [U, U+1)
        if U >= 0:
            ulo, uhi = U, U + 1
        else:
            ulo, uhi = -(U + 1), -U
        # |u| in [ulo, uhi] / 2^(Q+2); z = pi |u| at scale 2^Q
        Zlo = (PI_LO * ulo) // (SC * 4); Zhi = -(-(PI_HI * uhi) // (SC * 4))
        slo, shi = sin_bounds(Zlo, Zhi, S2Q)
        slo = max(slo, 0)
        sg = -1 if fl[j] % 2 else 1
        if sg > 0:
            S_lo += slo; S_hi += shi
        else:
            S_lo -= shi; S_hi -= slo
        V_lo += slo; V_hi += shi
        B_lo += slo * slo
        Wc += abs(w[j + 1])
        n = j + 1
        # S2 checks:  V >= W/sqrt2 - (1/sqrt2 - 1/2),  B >= W/2 - 1/4
        rhsV = (Fr(Wc - 1) / sq2_lo + Fr(1, 2)) if Wc > 0 else Fr(0)
        if Fr(V_lo, S2Q) < rhsV:
            bad_s2v += 1
        if Fr(B_lo, S2Q * S2Q) < Fr(Wc, 2) - Fr(1, 4):
            bad_s2b += 1
        if name == "sqrt2" and n >= 8:
            absS_hi = max(abs(S_lo), abs(S_hi))
            if Fr(absS_hi, S2Q) ** 3 < thr ** 3 * n:
                below.append(n)
    check(bad_s2v == 0, name + " S2 V inequality on all prefixes N<=%d" % Jm)
    check(bad_s2b == 0, name + " S2 B inequality on all prefixes N<=%d" % Jm)
    print(name,Jm,"scale",S2Q,"S interval",S_lo,S_hi,"V lower",V_lo,"W",Wc,"excess lower",V_lo-max(abs(S_lo),abs(S_hi)))
    if name == "sqrt2":
        print("sqrt2: cuts 8<=N<=%d with certified |S_{0,N}| < (1.9862/sqrt2) N^(1/3): %d ; last 5: %s"
              % (Jm, len(below), below[-5:]))

# alternating 02 orbit (y = 1/4): S2 equality and signed criterion sharpness
# r_j = 1/4 always, every correction nonzero, sin(pi/4)=1/sqrt2: V = N/sqrt2 = W/sqrt2, B = N/2 = W/2,
# and the sine sign never changes (no trit 1), so W/sqrt2 - |S| = 0 exactly.
y = Fr(1, 4)
ok = True
for j in range(60):
    v = (3 ** j) * y
    fr = v - (v.numerator // v.denominator)
    ok &= fr in (Fr(1, 4), Fr(3, 4))
    ok &= (v.numerator // v.denominator) % 2 == 0
check(ok, "alternating 02 orbit: ||3^j/4||=1/4 and floor(3^j/4) even (constant sine sign)")

print("FAILURES", FAIL)
print("RESULT", "PASS" if FAIL == 0 else "FAIL")
sys.exit(1 if FAIL else 0)
