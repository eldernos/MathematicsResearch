"""Phase 79, Package B (Q79): exact checker for notes/phase79/Selection/README.md.

Standard library only.  Every quantity that bears on a claim is an integer or a
fractions.Fraction; no floating point is used.  Every check is an explicit call
to check(), never `assert`, so `python3 -O` performs the same checks.

Sections
  A  tower T_j, the count L(X) and the comparison used for empty intervals
  B  B1: tail, admissible-restriction counts, entropy bound, injectivity,
         the asymmetry certificate (no binary subsum representation),
         and the slow-tail negative controls (coefficients 1/m^2: singletons,
         and the separation step for the full image at r = 2)
  C  B2 at the initial scale N = 16 (A = 1280, B = 4096): corrections,
         ratios, box-dimension tail, all 64 admissible restrictions, named
         sign cases and the selected-index-in-the-gap negative control
  D  B2 at later scales by exponent and modular arithmetic, the digit
         mass of the B2 coefficients (negative control for Theorem B3'),
         the nonterminating variant (failure of the repeated witness and the
         exact grid property of the single-encoding witness at N = 16), and
         the reduced denominator of U({5,7,9})
  E  B3 and Theorem B3' (digit mass): square windows, tail bound, the
         averaged-tail identity, hostile masses with long tails and carries
  F  cost comparison: forced count j along N_j versus L(N_j)
Finite computations certify only their finite statements.
"""

import sys
from fractions import Fraction as Fr
from math import comb, isqrt

CHECKS = 0
FAILS = 0


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL " + label)


def out(s):
    sys.stdout.write(s + "\n")


# ---------------------------------------------------------------- basics
T = [1, 2, 4, 16, 65536, 2 ** 65536]


def L(x):
    """Least j with x <= T_j, for an integer or Fraction x >= 1 (x <= T_5)."""
    for i, t in enumerate(T):
        if x <= t:
            return i
    raise ValueError("argument beyond T_5")


def a(m):
    return Fr(2, m * 3 ** m)


def odd_upto(n):
    return list(range(1, n + 1, 2))


def three_free(m):
    e = 0
    while m % 3 == 0:
        m //= 3
        e += 1
    return e, m


def frac_part(z):
    """Fractional part of a Fraction (also for negative z)."""
    return z - (z.numerator // z.denominator)


def digits(z, first, last):
    """Ternary digits of {z} at places first..last (place 1 = 3^-1), as a list.
    Uses the expansion ending in zeros at terminating points."""
    f = frac_part(z)
    p, q = f.numerator, f.denominator
    # advance to place first-1
    p = (p * pow(3, first - 1, q)) % q if first > 1 else p
    res = []
    for _ in range(first, last + 1):
        p *= 3
        d, p = divmod(p, q)
        res.append(d)
    return res


def nearest(w):
    """Integer r nearest to the Fraction w (ties never occur below)."""
    r = w.numerator // w.denominator
    if w - r > Fr(1, 2):
        r += 1
    return r


# ============================================================ Section A
out("== A. Tower and log-star ==")
small = {1: 0, 2: 1, 3: 2, 4: 2, 5: 3, 16: 3, 17: 4, 65536: 4, 65537: 5}
for x, v in small.items():
    check(L(x) == v, "L(%d)" % x)
for i in range(6):
    check(T[i] >= 2 ** i, "T_i >= 2^i")
for e in range(1, 401):
    check(L(2 ** e) == 1 + L(e), "L(2^e) = 1 + L(e), e=%d" % e)
# N_j = 16^(3^(j-1)) = 2^(4*3^(j-1)); L(N_{j+1}) = 1 + L(4*3^j)
check(L(4096) == 1 + L(12) and L(2 ** 36) == 1 + L(36), "L(N_2), L(N_3) direct")
worst = 0
for j in range(1, 61):
    LN = 1 + L(4 * 3 ** j)
    check(LN <= 3 + L(j + 1), "L(N_{j+1}) <= 3 + L(j+1), j=%d" % j)
    check(L(j + 1) <= j.bit_length(), "L(j+1) <= ceil(log2(j+1))")
    worst = max(worst, LN)
out("L(N_{j+1}) <= 3 + L(j+1) <= 3 + ceil(log2(j+1)) for 1 <= j <= 60; max L(N_{j+1}) there = %d" % worst)
out("L(N_j) for j=1..10: " + " ".join(str(1 + L(4 * 3 ** (j - 1))) for j in range(1, 11)))

# ============================================================ Section B
out("== B. B1: the image of all admissible selectors ==")
# B.1 tail: sum_{odd m > N} a_m <= 3^-N (via a_m <= 2*3^-m and a geometric tail)
for N in range(0, 81):
    S = sum((a(m) for m in range(N + 1, N + 121) if m % 2 == 1), Fr(0))
    check(S + Fr(1, 3 ** (N + 120)) <= Fr(1, 3 ** N), "tail N=%d" % N)
out("tail: sum_{odd m>N} a_m <= 3^-N checked for 0 <= N <= 80 (proof: a_m <= 2*3^-m)")


def admissible_count(N):
    """Number of admissible restrictions F = D cap [1,N] (DP over odd m <= N).
    For all X: d(X) <= L(X)  iff  each m in D has d_D(m) <= L(m)."""
    ways = {0: 1}
    for m in odd_upto(N):
        nw = dict(ways)
        for c, w in ways.items():
            if c + 1 <= L(m):
                nw[c + 1] = nw.get(c + 1, 0) + w
        ways = nw
    return sum(ways.values())


for N in range(1, 201):
    R = admissible_count(N)
    Lb = L(N)
    s1 = sum(comb((N + 1) // 2, i) for i in range(Lb + 1))
    s2 = sum(comb(N, i) for i in range(Lb + 1))
    check(R <= s1 <= s2 <= (N + 1) ** Lb, "cover count N=%d" % N)
out("admissible restrictions: R(16)=%d R(40)=%d R(200)=%d; R(N) <= sum_{i<=L(N)} C(N,i) <= (N+1)^L(N) for N <= 200"
    % (admissible_count(16), admissible_count(40), admissible_count(200)))

# B.3 entropy: sum_{i<=k} C(N,i) <= (N/k)^k (1+k/N)^N  (x^-k (1+x)^N at x=k/N)
for N in (10, 20, 50, 100, 200, 400):
    for k in sorted({1, 2, 3, 5, max(1, N // 10), N // 4, N // 2}):
        lhs = sum(comb(N, i) for i in range(k + 1))
        rhs = Fr(N, k) ** k * (1 + Fr(k, N)) ** N
        check(lhs <= rhs, "entropy N=%d k=%d" % (N, k))
out("entropy: sum_{i<=k} C(N,i) <= (N/k)^k (1+k/N)^N checked exactly on a grid of (N,k); "
    "the further step to (eN/k)^k uses 1+x <= e^x and is not checked")

# B.4 injectivity of U on all subsets: 9 a_{m+2} <= a_m, so later terms total <= a_m/8 < a_m
for m in range(1, 200, 2):
    check(9 * a(m + 2) <= a(m), "9 a_{m+2} <= a_m, m=%d" % m)
out("injectivity: 9 a_{m+2} <= a_m for odd m < 200 (all m: (m+2) 3^{m+2} >= 9 m 3^m)")

# B.5 asymmetry certificate: C = U(admissible) is not a full binary image C_gamma
a1, a3, a5, a7, a9 = a(1), a(3), a(5), a(7), a(9)
s = a3 + a5 + a7
restr16 = []
cand = [3, 5, 7, 9, 11, 13, 15]
for mask in range(1 << 7):
    F = [cand[i] for i in range(7) if mask >> i & 1]
    if len(F) <= 3:
        restr16.append(F)
check(len(restr16) == 64 == admissible_count(16), "64 admissible restrictions at 16")
check(max(sum((a(m) for m in F), Fr(0)) for F in restr16) == s, "max over restrictions = a3+a5+a7")
eps16 = Fr(1, 3 ** 16)        # tail of any D beyond 16
v_lo, v_hi = s - a9, s - a9 + eps16  # max C - a_9 lies in [v_lo, v_hi]
check(L(9) >= 1, "{9} admissible")
check(a1 > v_hi, "case 1 in E")
check(Fr(9, 8) * a5 < v_lo, "case 3 not in E")
check(a3 + Fr(9, 8) * a7 < v_lo, "case 3 in E, 5 not")
check(a3 + a5 + Fr(9, 8) * a9 < v_lo, "case 3,5 in E, 7 not")
check(s > v_hi, "case 3,5,7 in E")
out("asymmetry: max C - a_9 lies in [s - a_9, s - a_9 + 3^-16] (s = a_3+a_5+a_7) and is not U(E) for any E; "
    "a_9 = U({9}) is in C, so C is not symmetric and is no C_gamma")

# B.6 negative control: coefficients 1/m^2 (slow tail), single-element selectors
M = 1001
pts = [Fr(1, m * m) for m in range(3, M + 1, 2)]
eps = Fr(1, M * M) - Fr(1, (M + 2) ** 2)
gaps_ok = all(pts[i] - pts[i + 1] >= eps for i in range(len(pts) - 1))
check(gaps_ok, "1/m^2 points eps-separated")
Ncount = len(pts)
check(Ncount ** 4 >= 1 / eps, "covering number >= eps^(-1/4) at this scale")
out("slow-tail control (singletons only): %d points 1/m^2 (odd 3<=m<=%d) pairwise >= eps apart, "
    "eps = 1/%d^2 - 1/%d^2; N(eps)^4 >= 1/eps at this one scale" % (Ncount, M, M, M + 2))

# B.7 full admissible image for 1/m^2: one odd index in [M_i, 2M_i] for i = 1, 2,
# M_1 = 17 (L(17) = 4 >= 2), M_2 = ceil(10 M_1^{3/2}); all sums > 1/(4 M_2^3) apart
M1 = 17
M2 = isqrt(100 * M1 ** 3 - 1) + 1           # ceil(sqrt(100 M1^3)) = ceil(10 M1^{3/2})
check(M2 == 701 and (M2 - 1) ** 2 < 100 * M1 ** 3 <= M2 ** 2, "M_2 = ceil(10 M_1^{3/2})")
lev1 = [m for m in range(M1, 2 * M1 + 1) if m % 2 == 1]
lev2 = [m for m in range(M2, 2 * M2 + 1) if m % 2 == 1]
check(L(M1) >= 2 and all(L(m) >= 2 for m in lev2), "two-level choices admissible")
sums = sorted(Fr(1, m1 * m1) + Fr(1, m2 * m2) for m1 in lev1 for m2 in lev2)
sep = Fr(1, 4 * M2 ** 3)
check(all(sums[i + 1] - sums[i] > sep for i in range(len(sums) - 1)), "two-level sums separated")
out("slow-tail full image, r=2: %d admissible two-element sums (M_1=%d, M_2=%d) pairwise > 1/(4 M_2^3) apart; "
    "upper box dimension 1 of the full image is the paper limit r -> infinity, not checked" % (len(sums), M1, M2))

# ============================================================ Section C
out("== C. B2 at the initial scale N = 16 ==")
N, A, B = 16, 5 * 16 ** 2, 16 ** 3
h = 0
while 3 ** h <= N + 2:
    h += 1
check((N, A, B, h) == (16, 1280, 4096, 3), "scale parameters")
check(3 ** (h - 1) <= N + 2 < 3 ** h, "h least with 3^h > N+2")
P = B - h
dnum = {}   # delta_{N,m} = dnum[m] / 3^B
enum_ = {}  # e_{N,m} = enum_[m] / 3^B, a Fraction in [0,1)
for m in odd_upto(N - 1):
    fl_A = (2 * 3 ** A) // (m * 3 ** m)          # floor(3^A a_m)
    fl_B = (2 * 3 ** B) // (m * 3 ** m)          # floor(3^B a_m)
    d = fl_B - 3 ** (B - A) * fl_A               # floor(3^{B-A} {3^A a_m})
    check(0 <= d < 3 ** (B - A), "0 <= delta < 3^-A, m=%d" % m)
    e = a(m) * 3 ** B - fl_B
    check(0 <= e < 1, "0 <= e < 3^-B, m=%d" % m)
    check(a(m) == Fr(fl_A, 3 ** A) + Fr(d, 3 ** B) + e / 3 ** B, "decomposition m=%d" % m)
    dnum[m], enum_[m] = d, e
out("slots k = 15 + m: m, delta=0?, e=0?: " +
    " ".join("%d:%s%s" % (m, "z" if dnum[m] == 0 else "d", "z" if enum_[m] == 0 else "e") for m in odd_upto(15)))
check(dnum[1] == 0 and dnum[3] == 0 and dnum[9] == 0 and enum_[9] == 0, "terminating a_1, a_3, a_9")
check(all(dnum[m] > 0 and enum_[m] > 0 for m in (5, 7, 11, 13, 15)), "nonzero corrections and roundings")


def gamma(k):
    """gamma_k at scale 1 (exact), valid for k < 4096."""
    if N <= k <= 2 * N - 1 and (k - N) % 2 == 0:
        m = k - N + 1
        return Fr(3 ** (B - k * k) + dnum[m], 3 ** B)
    return Fr(1, 3 ** (k * k))


for k in range(1, 71):
    g, g1 = gamma(k), gamma(k + 1)
    check(0 < g1 and g1 * 3 ** (2 * k) <= g, "ratio k=%d" % k)
    check(g * 3 ** (k * k) - 1 < Fr(3 ** (k * k), 3 ** A), "gamma_k / 3^-k^2 - 1 < 3^{k^2-A}, k=%d" % k)
    if N <= k <= 2 * N - 1:
        check(A - k * k >= N * N, "A - k^2 >= N^2 on the group")
out("ratios: 0 < gamma_{k+1} <= 3^{-2k} gamma_k for 1 <= k <= 70; on the group gamma_k 3^{k^2} - 1 < 3^{-N^2}")

for n in range(1, 301):
    K = isqrt(n - 1) + 1          # ceil(sqrt(n))
    tail = sum((Fr(2, 3 ** (k * k)) for k in range(K + 1, K + 31)), Fr(0)) + Fr(1, 3 ** ((K + 31) ** 2 - 1))
    check(tail <= Fr(1, 3 ** n), "box tail n=%d" % n)
out("box dimension: 2*sum_{k>ceil(sqrt n)} 3^{-k^2} <= 3^-n for n <= 300, so N(3^-n) <= 2^ceil(sqrt n)")


def scale1_case(Dset):
    """Exact part of z = y_D - U(D) at scale 1 for a finite D:
    returns z0' = sum_{m in D, m<=16} gamma_{15+m} - U(D) (all elements of D),
    and the bound on the omitted future encodings F_fut in (0, 3*3^{-k0^2}]."""
    y = sum((gamma(N + m - 1) for m in Dset if m <= N), Fr(0))
    u = sum((a(m) for m in Dset), Fr(0))
    k0 = (4096 + min(Dset) - 1) if Dset else None
    return y - u, k0


# all 64 admissible restrictions (D cap (16, 4096] empty, arbitrary beyond 4096)
stats = {"eta=0": 0, "eta<0": 0, "eta>0": 0}
ones_max = 0
bound_extra = Fr(1, 3 ** (B - A))   # |3^A (F_fut - E)| <= 3^{A-B} for every tail beyond B
for F in restr16:
    y = sum((gamma(N + m - 1) for m in F), Fr(0))
    z0 = y - sum((a(m) for m in F), Fr(0))
    w0 = z0 * 3 ** A
    r = nearest(w0)
    eta0 = w0 - r
    check(abs(eta0) <= len(F) * Fr(1, 3 ** (B - A)), "rounding count F=%s" % F)
    check(abs(eta0) + bound_extra < Fr(1, 3 ** (B - A - h)), "grid distance F=%s" % F)
    dg = digits(z0, 1, P)
    run = dg[A:P]                      # places A+1 .. B-h
    want = 0 if eta0 >= 0 else 2
    check(all(x == want for x in run), "run of %d at places A+1..B-h, F=%s" % (want, F))
    ones_max = max(ones_max, sum(1 for x in dg if x == 1))
    stats["eta=0" if eta0 == 0 else ("eta<0" if eta0 < 0 else "eta>0")] += 1
check(ones_max <= A, "ones through B-h at most A")
check(stats == {"eta=0": 4, "eta<0": 60, "eta>0": 0}, "exact-part sign split 4/60/0")
out("64 admissible restrictions at N=16: exact part eta0 = 0 in %d, < 0 in %d, > 0 in %d; "
    "|eta0| + 3^{A-B} < 3^{-(B-A-h)} = 3^-%d in all (any tail beyond B, bounded, not computed); "
    "places %d..%d of the exact part constant; max ones in places 1..%d = %d <= A = %d"
    % (stats["eta=0"], stats["eta<0"], stats["eta>0"], B - A - h, A + 1, P, P, ones_max, A))
out("fraction of ones through B-h at most A/(B-h) = %s" % Fr(A, P))

# named finite selectors with exact signs
named = [("empty", []), ("{3}", [3]), ("{3,4099}", [3, 4099]), ("{5}", [5]),
         ("{9}", [9]), ("{5,7,11}", [5, 7, 11]), ("gap {5,21}", [5, 21])]
rvals = {}
signs = {}
want_sign = {"empty": 0, "{3}": 1, "{3,4099}": -1, "{5}": -1, "{9}": 1, "{5,7,11}": -1}
for name, Dset in named:
    for m in Dset:
        check(sum(1 for x in Dset if x <= m) <= L(m), "admissible %s" % name)
    z0, k0 = scale1_case(Dset)
    w0 = z0 * 3 ** A
    r = nearest(w0)
    eta0 = w0 - r
    rvals[name] = r
    f = frac_part(z0)
    if k0 is not None:
        # F_fut in (0, 3*3^{-k0^2}]; it cannot move digits 1..B-h if q * 3^{P+1} < 3^{k0^2}
        check(f.denominator.bit_length() + 2 * (P + 1) < k0 * k0, "margin %s" % name)
        sign = (eta0 > 0) - (eta0 < 0) if eta0 != 0 else 1
    else:
        sign = 0
    dg = digits(z0, 1, P)
    run = dg[A:P]
    if name.startswith("gap"):
        ones_run = sum(1 for x in run if x == 1)
        check(ones_run > 0 and len(set(run)) == 3, "gap control is not a constant run")
        out("  %-10s selected 21 in (16,4096]: places A+1..B-h contain %d zeros, %d ones, %d twos (claim not applicable)"
            % (name, run.count(0), ones_run, run.count(2)))
        continue
    signs[name] = sign
    check(sign == want_sign[name], "expected sign %s" % name)
    want = 0 if sign >= 0 else 2
    check(all(x == want for x in run), "named run %s" % name)
    window = "".join(map(str, dg[A - 4:A])) + "|" + "".join(map(str, dg[A:A + 6]))
    out("  %-10s sign(eta)=%+d  places A-3..A | A+1..A+6: %s" % (name, sign, window))
check(rvals["{3}"] == rvals["{3,4099}"], "same grid point r for {3} and {3,4099}")
check(signs["{3}"] == 1 and signs["{3,4099}"] == -1, "opposite sides of the grid point")
out("  signs asserted (+1 from eta0 = 0 and future encodings F > 0); {3} and {3,4099} share r_N and lie "
    "on opposite sides of the grid point (borrow changes places <= A)")

# ============================================================ Section D
out("== D. B2 at later scales (exponent and modular arithmetic) ==")
for j in range(1, 8):
    eN = 4 * 3 ** (j - 1)
    Nj = 2 ** eN
    Aj, Bj = 5 * Nj * Nj, Nj ** 3
    hj = 0
    while 3 ** hj <= Nj + 2:
        hj += 1
    check((2 * Nj - 2) ** 2 < 4 * Nj * Nj < Aj < Bj, "group places j=%d" % j)
    check(Bj == 2 ** (4 * 3 ** j), "B_j = N_{j+1}")
    if j >= 2:
        Np = 2 ** (4 * 3 ** (j - 2))
        check(Np ** 3 == Nj and 4 * Np * Np <= Nj, "earlier groups terminate by N <= A, j=%d" % j)
    check(Nj // 2 + 2 < 3 ** hj, "rounding terms N/2+2 < 3^h, j=%d" % j)
    check(6 * (Bj - hj) >= 5 * Bj, "A/(B-h) <= 6/N, j=%d" % j)
    # digit mass of delta_{N,5}: digits 1..B-A of r/5 (period 4, digit sum 4)
    r5 = (2 * pow(3, Aj - 5, 5)) % 5
    check(r5 != 0, "delta_{N,5} nonzero j=%d" % j)
    massB = 4 * ((Bj - Aj) // 4)
    check(2 * massB >= Bj, "M(B_j) >= B_j/2, j=%d" % j)
    # upper bound for M(A_{j+1}): leading digits + all corrections at scales <= j
    Aj1 = 5 * Bj * Bj
    # current group: N/2 slots, at most B-A digits each, digits <= 2; earlier scales: < N^2
    upper = isqrt(Aj1) + 1 + Nj * (Bj - Aj) + Nj * Nj
    if j <= 6:
        check(1000 * upper < Aj1, "M(A_{j+1}) < A_{j+1}/1000, j=%d" % j)
out("j=1..7: (2N-2)^2 < 4N^2 < A < B = N_{j+1}; earlier groups end by N; N/2+2 < 3^h; A/(B-h) <= 6/N")
out("digit mass: M(B_j) >= 4 floor((B_j-A_j)/4) >= B_j/2 (j<=7) and M(A_{j+1}) < A_{j+1}/1000 (j<=6)")
# period of r/5 in base 3
for r in range(1, 5):
    per = digits(Fr(r, 5), 1, 4)
    check(sum(per) == 4 and digits(Fr(r, 5), 5, 8) == per, "period of %d/5" % r)
out("periods of r/5: " + " ".join("%d/5=0.(%s)" % (r, "".join(map(str, digits(Fr(r, 5), 1, 4)))) for r in range(1, 5)))
# scale 1 explicitly: digits of 3^A delta_{16,5} equal the first B-A digits of r/5
r5 = (2 * pow(3, A - 5, 5)) % 5
dd = digits(Fr(dnum[5], 3 ** (B - A)), 1, B - A)
check(dd == digits(Fr(r5, 5), 1, B - A), "scale-1 delta_{16,5} digits are those of r/5")
lead = isqrt(B)          # k with k^2 <= B, each contributes one digit 1
M_B1 = lead + sum(sum(digits(Fr(dnum[m], 3 ** (B - A)), 1, B - A)) for m in odd_upto(15))
check(2 * M_B1 >= B, "exact M(B_1) >= B_1/2")
out("scale 1: exact coefficientwise digit mass M(4096) = %d (ratio %s >= 1/2)" % (M_B1, Fr(M_B1, B)))
# modular corrections at scale 2 (N = 4096) and samples at scale 3
N2 = 4096
A2, B2 = 5 * N2 * N2, N2 ** 3
nz_d = nz_e = 0
for m in odd_upto(N2 - 1):
    e, mp = three_free(m)
    rm = (2 * pow(3, A2 - m - e, mp)) % mp if mp > 1 else 0
    if rm:
        nz_d += 1
        if (pow(3, B2 - A2, mp) * rm) % mp:
            nz_e += 1
check(nz_d == 2048 - 8 and nz_e == nz_d, "scale 2 corrections")
out("scale 2 (N=4096, A=%d, B=%d): nonzero delta in %d of 2048 slots, nonzero rounding e in %d (zero exactly at powers of 3)"
    % (A2, B2, nz_d, nz_e))
N3 = 2 ** 36
A3, B3 = 5 * N3 * N3, N3 ** 3
samp = []
for m in (5, 7, 11, 25, 27, 35):
    e, mp = three_free(m)
    rm = (2 * pow(3, A3 - m - e, mp)) % mp if mp > 1 else 0
    em = (pow(3, B3 - A3, mp) * rm) % mp if mp > 1 else 0
    samp.append("%d:%d/%d,%d/%d" % (m, rm, mp, em, mp))
    check((rm == 0) == (mp == 1) and (em == 0) == (mp == 1), "scale 3 sample m=%d" % m)
out("scale 3 (N=2^36) samples m:{3^A a_m}, 3^B e: " + " ".join(samp))
# nonterminating variant delta'_{N,m} = 3^-A {3^A a_m}
# (1) repeated witness fails: at D = {5}, j = 2 the old scale-1 correction scaled by 3^{A_2}
r1 = (2 * pow(3, A - 5, 5)) % 5                      # {3^{A_1} a_5} = r1/5
old = (pow(3, A2 - A, 5) * r1) % 5                   # {3^{A_2} delta'_{16,5}} = old/5
check(A2 % 4 == 0 and old == 4 and (2 * pow(3, A2 - 5, 5)) % 5 == 4, "old residue 4/5 at j=2")
# (2) single encoding at N = 16: matched differences lie on 3^-A Z exactly
ok_grid = True
for m in odd_upto(N - 1):
    dprime = frac_part(a(m) * 3 ** A) / 3 ** A
    diff = Fr(1, 3 ** ((N + m - 1) ** 2)) + dprime - a(m)
    if (diff * 3 ** A).denominator != 1:
        ok_grid = False
check(ok_grid, "single-encoding matched differences on 3^-A Z")
ok64 = True
for F in restr16:
    z = sum((Fr(1, 3 ** ((N + m - 1) ** 2)) + frac_part(a(m) * 3 ** A) / 3 ** A - a(m) for m in F), Fr(0))
    if (z * 3 ** A).denominator != 1:
        ok64 = False
check(ok64, "single encoding: all 64 restrictions exactly on 3^-A Z")
# control: with the truncated corrections the matched difference keeps the rounding e_{N,m}
check(all(((Fr(1, 3 ** ((N + m - 1) ** 2)) + Fr(dnum[m], 3 ** B) - a(m)) * 3 ** A).denominator != 1
          for m in (5, 7, 11, 13, 15)), "truncated corrections leave an off-grid rounding")
out("nonterminating variant: repeated witness fails at D={5}, j=2 ({3^{A_2} delta'_{16,5}} = %d/5); "
    "single encoding puts every matched difference for odd m<=15 and all 64 restrictions exactly on 3^-A Z "
    "(tails beyond B bounded in the proof, not computed); control: truncated corrections stay off that grid "
    "for m = 5, 7, 11, 13, 15" % old)
# reduced denominator of U({5,7,9}) after removing threes (LS-22 residual image, Section 5.3)
q579 = (a(5) + a(7) + a(9)).denominator
check(three_free(q579)[1] == 35, "U({5,7,9}) three-free denominator 35")
out("U({5,7,9}): three-free part of the reduced denominator = %d" % three_free(q579)[1])

# ============================================================ Section E
out("== E. B3 and the digit-mass criterion ==")
bad_ok = True
for hh in range(1, 7):
    sq = set(k * k for k in range(1, isqrt(2010) + 2))
    cnt = 0
    for n in range(0, 2000):
        if any((n + i) in sq for i in range(1, hh + 1)):
            cnt += 1
        Nn = n + 1
        if cnt > hh * isqrt(Nn + hh):
            bad_ok = False
check(bad_ok, "bad starts <= h*sqrt(N+h)")
out("squares: #{n < N: a square in (n, n+h]} <= h*isqrt(N+h) for N <= 2000, h <= 6")
for n in range(0, 300):
    for hh in range(1, 7):
        k0 = isqrt(n + hh) + 1
        S = sum((Fr(1, 3 ** (k * k - n)) for k in range(k0, k0 + 6)), Fr(0))
        S += Fr(3, 2) * Fr(1, 3 ** ((k0 + 6) ** 2 - n))
        check(S < Fr(1, 3 ** hh), "square tail n=%d h=%d" % (n, hh))
out("square tail: sum_{k^2 > n+h} 3^{n-k^2} < 3^-h for n < 300, h <= 6")


def mass_test(name, mu, X, Ptop, hthr=3):
    """mu: dict position -> multiplicity, complete on [1, Ptop].
    R_n = sum_{p>n} mu(p) 3^{n-p}.  Checks the identity bound
    sum_{n<X} R_n <= M(X)/2 + sum_{p>X} mu(p) 3^{X-p}/2 and Markov."""
    S = [0] * (X + 1)   # S[n] = sum_{n<p<=Ptop} mu(p) 3^{Ptop-p}
    acc = sum(mu.get(p, 0) * 3 ** (Ptop - p) for p in range(X + 1, Ptop + 1))
    for n in range(X, -1, -1):
        S[n] = acc
        acc += mu.get(n, 0) * 3 ** (Ptop - n) if n >= 1 else 0
    tot = Fr(sum(S[n] * 3 ** n for n in range(X)), 3 ** Ptop)   # sum R_n without p > Ptop
    MX = sum(mu.get(p, 0) for p in range(1, X + 1))
    rhs = Fr(MX, 2) + Fr(sum(mu.get(p, 0) * 3 ** (Ptop - p) for p in range(X + 1, Ptop + 1)) * 3 ** X, 2 * 3 ** Ptop)
    check(tot <= rhs, "averaged tail %s" % name)
    big = sum(1 for n in range(X) if S[n] * 3 ** (n + hthr) >= 3 ** Ptop)
    check(big <= 3 ** hthr * tot, "Markov %s" % name)
    out("  %-9s X=%d: M(X)=%d, sum R_n <= %s (bound %s), #{n<X: R_n >= 3^-%d} = %d"
        % (name, X, MX, tot.numerator // tot.denominator + 1, rhs.numerator // rhs.denominator + 1, hthr, big))
    return MX


X, Ptop = 1500, 2600
mu_sq = {k * k: 1 for k in range(1, isqrt(Ptop) + 1)}
mu_h1 = dict(mu_sq)
for k in range(1, isqrt(Ptop) + 1):
    p = k * k + 2 ** k
    if p <= Ptop:
        mu_h1[p] = mu_h1.get(p, 0) + 1
mu_h2 = dict(mu_sq)
for k in range(1, isqrt(Ptop) + 1):
    q = 4
    while q < 4 * k * k:
        q *= 4
    if q <= Ptop:
        mu_h2[q] = mu_h2.get(q, 0) + 2
for name, mu in (("squares", mu_sq), ("tails", mu_h1), ("carries", mu_h2)):
    MX = mass_test(name, mu, X, Ptop)
    check(MX <= 3 * isqrt(X) + 3, "M(X) <= 3 sqrt X for %s" % name)
check(max(mu_h2.values()) >= 16, "carries: large multiplicity at one position")
out("hostile masses: tails = 3^-k^2 + 3^-(k^2+2^k) (last place unbounded); "
    "carries = 3^-k^2 + 2*3^-q(k), q(k) the least power of 4 >= 4k^2 (max multiplicity %d)" % max(mu_h2.values()))
check(digits(Fr(1, 2), 1, 50) == [1] * 50, "1/2 = 0.111..._3")
out("control: places 1..50 of y = 1/2 are all 1 (digit mass density 1); normality of x + 1/2 is Phase 75 "
    "Lemma 2 (rational translation), not tested here")

# ============================================================ Section F
out("== F. Cost along the B2 scales ==")
rows = []
for j in range(1, 11):
    Lj = 1 + L(4 * 3 ** (j - 1))
    rows.append("%d:%d" % (j, Lj))
    if j >= 6:
        check(j > Lj, "forced j exceeds L(N_j), j=%d" % j)
    check(Lj <= 3 + L(j), "L(N_j) <= 3 + L(j)" if j >= 2 else "trivial")


def Jcount(Xv):
    j = 0
    while 2 ** (4 * 3 ** j) <= Xv:   # N_{j+1} <= X
        j += 1
    return j


check(Jcount(16) == 1 and Jcount(4095) == 1 and Jcount(4096) == 2 and Jcount(2 ** 36 - 1) == 2, "J(X) small values")
out("j:L(N_j) = " + " ".join(rows) + "; J(X) = #{j: N_j <= X} = 1 + floor(log3(log2(X)/4))")

out("checks: %d, failures: %d" % (CHECKS, FAILS))
if FAILS:
    out("SOME CHECKS FAILED")
    sys.exit(1)
out("ALL CHECKS PASSED")
