"""Phase 80, Package B (selection costs): exact checker for notes/phase80/Costs/README.md.

Standard library only.  Every quantity that bears on a claim is an integer or a
fractions.Fraction.  Natural logarithms enter only through certified brackets
lo < ln(k) < hi obtained from decimal.Decimal.ln (correctly rounded at 60
significant digits) widened by 10^-50.  Printed inequality bounds are rounded
outward (ROUND_FLOOR for lower bounds, ROUND_CEILING for upper bounds).  Every
check is an explicit call to check(), never `assert`, so `python3 -O` performs
the same checks.

Sections
  A  B1 sources: hypotheses of Korobov (1990, Thm 1) and Bailey-Crandall
     (Thm 4.8 / Cor 4.9(v)) for the constructed exponents; exact series identity
  B  B1 construction: exponents f(i) for test budgets, all-prefix counts
     (exact at every jump and by brute force on integers X <= 10^6)
  C  B1 negative controls: bounded budgets give finite D, rational U(D),
     eventually periodic expansions with a missing word
  D  B2(i): the terminating rapid-decay set C_gamma of LS-23 at precision
     3^(-4N): two-sided net entropy, the A1 envelope, the A-route count
  E  B2(ii): the actual LS-22 grouped image Psi below 2^256: exact group
     count, two-sided net entropy, the A1 ratio at floor K = 3, the
     asymptotic bound and a schedule of order sqrt(log*)
  F  B3: dictionary identity, separation of binary class sums, carry-over
     grouping (thinness, full late groups), regrouping after removing a
     residual element, and the positive-dimension enclosure
Finite computations certify only their finite statements.
"""

import sys
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr
from math import isqrt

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


# ---------------------------------------------------------------- utilities
T = [1, 2, 4, 16, 65536, 2 ** 65536]          # T_0..T_5


def L(x):
    """Least j with x <= T_j, for integer or Fraction x >= 1 with x <= T_5."""
    for i, t in enumerate(T):
        if x <= t:
            return i
    raise ValueError("argument beyond T_5")


def a(m):
    return Fr(2, m * 3 ** m)


_LN = {}


def ln_int(k):
    """Certified bracket (lo, hi) with lo < ln k < hi, k a positive integer."""
    if k not in _LN:
        with localcontext() as c:
            c.prec = 60
            v = Fr(Decimal(k).ln())
        eps = Fr(1, 10 ** 50)
        _LN[k] = (v - eps, v + eps)
    return _LN[k]


def dec_floor(fr, places):
    with localcontext() as c:
        c.prec = 200
        c.rounding = ROUND_FLOOR
        q = Decimal(fr.numerator) / Decimal(fr.denominator)
        return format(q.quantize(Decimal(1).scaleb(-places), rounding=ROUND_FLOOR), "f")


def dec_ceil(fr, places):
    with localcontext() as c:
        c.prec = 200
        c.rounding = ROUND_CEILING
        q = Decimal(fr.numerator) / Decimal(fr.denominator)
        return format(q.quantize(Decimal(1).scaleb(-places), rounding=ROUND_CEILING), "f")


LN2 = ln_int(2)
LN3 = ln_int(3)
check(Fr(6931, 10000) < LN2[0] and LN2[1] < Fr(6932, 10000), "ln 2 bracket")
check(Fr(10986, 10000) < LN3[0] and LN3[1] < Fr(10987, 10000), "ln 3 bracket")

# log2(5) bracket from ln 5 / ln 2
LN5 = ln_int(5)
LOG2_5 = (LN5[0] / LN2[1], LN5[1] / LN2[0])

# ===================================================================== A / B
out("== A. B1 sources: hypotheses for the constructed exponents ==")

# L(5^e) exactly.  5^e is odd and > 1, never a power of two, so
# 5^e <= 2^M  iff  bitlength(5^e) <= M.
E_STAR = None
e = 28000
while (5 ** e).bit_length() <= 65536:
    e += 1
while (5 ** (e - 1)).bit_length() > 65536:
    e -= 1
E_STAR = e                      # least e with 5^e > T_5
check((5 ** (E_STAR - 1)).bit_length() <= 65536 < (5 ** E_STAR).bit_length(),
      "least e with 5^e > 2^65536")


def L_pow5(e):
    """L(5^e) for 1 <= e < 2^65536 / log2(5) (then 5^e <= T_6)."""
    if e == 1:
        return 3                # 4 < 5 <= 16
    if e <= 6:
        return 4                # 16 < 25 .. 15625 <= 65536 < 78125
    if e < E_STAR:
        return 5
    return 6                    # valid for every e used below (e < 10^7)


for e in range(1, 9):
    check(L_pow5(e) == L(5 ** e), "L(5^e) table e=%d" % e)
check(5 ** 42 < 10 ** 30 < 5 ** 43, "5^42 < 10^30 < 5^43")
check(L_pow5(E_STAR - 1) == 5 and L_pow5(E_STAR) == 6, "L(5^e) at T_5")


def floor_log2(e):
    """floor(log2(5^e)) = bitlength(5^e) - 1, certified via the log2(5) bracket."""
    lo, hi = e * LOG2_5[0], e * LOG2_5[1]
    f_lo, f_hi = lo.numerator // lo.denominator, hi.numerator // hi.denominator
    if f_lo != f_hi:
        raise ValueError("ambiguous floor")
    return f_lo


for e in (1, 2, 3, 10, 100, 1000, 28224, 28225):
    check(floor_log2(e) == (5 ** e).bit_length() - 1, "floor log2 5^e at e=%d" % e)


def floorloglog_int(X):
    """max(0, floor(log2 log2 X)) for integer X >= 1."""
    if X < 4:
        return 0
    j = 0
    while X >= 2 ** (2 ** (j + 1)):
        j += 1
    return j


def floorloglog_pow5(e):
    # log2 log2 5^e >= j  iff  5^e >= 2^(2^j)  iff  floor(log2 5^e) >= 2^j
    fl = floor_log2(e)
    j = 0
    while fl >= 2 ** (j + 1):
        j += 1
    return j


# Budgets: (name, beta on integers X >= 1, beta at X = 5^e, bounded?)
DELAY = 10 ** 30
BUDGETS = [
    ("log*", lambda X: L(X), lambda e: L_pow5(e), False),
    ("log* o log*", lambda X: L(L(X)), lambda e: L(L_pow5(e)), False),
    ("log* o log* o log*", lambda X: L(L(L(X))), lambda e: L(L(L_pow5(e))), False),
    ("floor log2 log2", floorloglog_int, floorloglog_pow5, False),
    ("delayed log*", lambda X: 0 if X < DELAY else max(0, L(X) - 4),
     lambda e: 0 if e <= 42 else max(0, L_pow5(e) - 4), False),
    ("linear X", lambda X: X, lambda e: 5 ** e, False),
    ("bounded min(log*,4)", lambda X: min(L(X), 4), lambda e: min(L_pow5(e), 4), True),
    ("bounded 2", lambda X: 2, lambda e: 2, True),
]
EMAX = 200000
BRUTE = 200000


def make_f(beta_e, imax, emax=EMAX):
    """f(0)=0; f(i) = max(f(i-1) + max(1, f(i-1)-f(i-2)), e_i), e_i least e>=1 with beta(5^e) >= i."""
    f = [0]
    delta = 1
    e_lo = 1
    for i in range(1, imax + 1):
        # beta nondecreasing: search upward from the previous e_i
        e = e_lo
        while e <= emax and beta_e(e) < i:
            # jump quickly through long constant stretches
            if e < E_STAR - 1 and beta_e(E_STAR - 1) < i:
                e = E_STAR
                continue
            e += 1
        if e > emax:
            return f[1:], i          # e_i not reached within the finite range
        e_lo = e
        fi = max(f[-1] + delta, e)
        delta = fi - f[-1]
        f.append(fi)
    return f[1:], None


def gamma_ratio_ok(d):
    # (5^d - 1)^3 >= 5^(2d): then 5^(d/3)(1 - 5^-d) >= 1 (B-C condition (ii), gamma = 2/3)
    return (5 ** d - 1) ** 3 >= 5 ** (2 * d)


check(all(gamma_ratio_ok(d) for d in range(1, 201)), "B-C (ii) cube inequality, 1<=delta<=200")

# Exact series identity on small exponents: U(D) = 2 * sum 1/(5^f 3^(5^f))
for fl in ([1], [1, 2], [1, 2, 3], [1, 3, 4]):
    U = sum(a(5 ** e) for e in fl)
    alpha = sum(Fr(1, 5 ** e * 3 ** (5 ** e)) for e in fl)
    check(U == 2 * alpha, "U(D) = 2 alpha for f = %s" % fl)
    check(5 ** fl[0] % 2 == 1 and 5 ** fl[0] != 1, "D odd, excludes 1")
out("A.1 exact identity U(D) = 2*sum 1/(5^f 3^(5^f)) on 4 exponent lists; 5^f odd > 1")
out("A.2 Korobov Thm 1 with p=5, q=3 (coprime), lambda_v = f(v+1), mu_v = 5^lambda_v >= p^lambda_v")
out("A.3 Bailey-Crandall Thm 4.8 (i) increments nondecreasing from n_0 = 0; (ii) gamma = 2/3:")
out("    (5^d - 1)^3 >= 5^(2d) checked for 1 <= d <= 200; paper proof for all d >= 1")
out("A.4 least e with 5^e > 2^65536 is %d; L(5^e) tabulated exactly" % E_STAR)

out("== B. B1 construction and all-prefix counts ==")
for name, b_int, b_e, bounded in BUDGETS:
    imax = 40
    f, stop = make_f(b_e, imax)
    # hypotheses
    incr = [f[0]] + [f[i] - f[i - 1] for i in range(1, len(f))]
    check(all(x >= 1 for x in incr), name + ": f strictly increasing, positive")
    check(all(incr[i] >= incr[i - 1] for i in range(1, len(incr))),
          name + ": increments nondecreasing from n_0 = 0")
    check(all(f[i] >= i + 1 for i in range(len(f))), name + ": f(i) >= i")
    check(all(gamma_ratio_ok(d) for d in incr), name + ": B-C (ii) at every increment")
    # exact count at each jump X = 5^f(j): d_D = j <= beta
    check(all(b_e(f[j - 1]) >= j for j in range(1, len(f) + 1)),
          name + ": j <= beta(5^f(j)) at every jump")
    # brute force on integers 1..BRUTE (d_D(X) for real X equals d_D(floor X), beta nondecreasing)
    Dset = sorted(5 ** e for e in f if 5 ** e <= BRUTE)
    ok = True
    cnt = 0
    k = 0
    prev_beta = None
    for X in range(1, BRUTE + 1):
        if k < len(Dset) and Dset[k] == X:
            cnt += 1
            k += 1
        bx = b_int(X)
        if cnt > bx or (prev_beta is not None and bx < prev_beta):
            ok = False
            break
        prev_beta = bx
    check(ok, name + ": d_D(X) <= beta(X), beta nondecreasing, all integers X <= BRUTE")
    if bounded:
        check(stop is not None, name + ": construction stops (bounded budget)")
    shown = ", ".join(str(x) for x in f[:7]) + (", ..." if len(f) > 7 else "")
    note = ("stops at i=%d (e_i > %d)" % (stop, EMAX)) if stop else ("i <= %d" % imax)
    out("B  %-22s f = %s  [%s]" % (name, shown, note))

# per-budget finite reach recorded explicitly
fL, sL = make_f(BUDGETS[0][2], 40)
check(fL == [1, 2, 3, 4, 7, E_STAR] and sL == 7, "log*: f = 1,2,3,4,7,28225; e_7 beyond range")
fLL, sLL = make_f(BUDGETS[1][2], 40)
check(fLL == [1, 2, 7] and sLL == 4, "log* o log*: f = 1,2,7")
out("B.1 all-prefix bound d_D(X) <= beta(X): exact at every jump; brute force X <= %d" % BRUTE)

# ===================================================================== C
out("== C. B1 negative controls: bounded budget -> finite D -> rational ==")


def ternary_digits(u, count):
    """First `count` ternary digits of u in [0,1) (terminating convention)."""
    num, den = u.numerator, u.denominator
    ds = []
    for _ in range(count):
        num *= 3
        d, num = divmod(num, den)
        ds.append(d)
    return ds


def mult_order(b, q):
    if q == 1:
        return 1
    k, x = 1, b % q
    while x != 1:
        x = x * b % q
        k += 1
    return k


for Dl in ([5], [5, 25], [3, 5, 7], [5, 25, 125, 625]):
    for sign in (1, -1):
        U = sum(a(m) for m in Dl)
        u = (sign * U) % 1
        den = u.denominator
        v = 0
        while den % 3 == 0:
            den //= 3
            v += 1
        P = mult_order(3, den)
        r = 1
        while 3 ** r <= P:
            r += 1
        ds = ternary_digits(u, v + 2 * P + r + 2)
        periodic = all(ds[i + P] == ds[i] for i in range(v, v + P + r))
        words = set(tuple(ds[i:i + r]) for i in range(v, v + P))
        missing = None
        for w in range(3 ** r):
            t = tuple((w // 3 ** (r - 1 - j)) % 3 for j in range(r))
            if t not in words:
                missing = t
                break
        check(periodic, "eventual period %s sign %d" % (Dl, sign))
        check(missing is not None, "missing word %s sign %d" % (Dl, sign))
        if sign == 1:
            out("C  D=%-16s preperiod %3d  period %3d  missing word of length %d: %s"
                % (Dl, v, P, r, "".join(map(str, missing))))
out("C.1 each missing word has frequency 0, so U(D) and -U(D) mod 1 are not normal (also by sign -1)")

# ===================================================================== D
out("== D. B2(i): terminating rapid-decay set C_gamma at precision 3^(-4N), N = 3^r ==")
# C_gamma: 3^(k^2) gamma_k in [1, 1 + 3^(-k^2/4)] (LS-23), ratio gamma_{k+1} <= 3^(-2k) gamma_k.
# Upper: K = ceil(sqrt(n)) bits, tail <= 3^(1-(K+1)^2) <= 3^(-n).  Lower: K' = isqrt(n-1),
# points first differing at k <= K' are > 2*3^(-n) apart.
rows = []
for r in range(1, 61):
    N = 3 ** r
    n = 4 * N
    K = isqrt(n)
    if K * K < n:
        K += 1
    Kp = isqrt(n - 1)
    check((K + 1) ** 2 >= n + 1, "C_gamma tail exponent r=%d" % r)
    check(Kp >= 1 and Kp * Kp <= n - 1 and (Kp + 1) ** 2 - n <= 2 * Kp,
          "C_gamma separation exponent r=%d" % r)
    check(Kp <= K <= Kp + 2, "C_gamma bracket width r=%d" % r)
    rows.append((r, Kp, K))
for r, Kp, K in rows:
    if r in (1, 2, 5, 10, 20, 40, 60):
        out("D  r=%2d  %d*ln2 <= H_r <= %d*ln2" % (r, Kp, K))

# A1 envelope: sqrt(3^s/(H_s+s+1)) >= s/4  iff  16*3^s >= s^2 (H_s+s+1); use H_s <= (7/10) K_s.
first_ok = None
for s in range(1, 401):
    Ks = isqrt(4 * 3 ** s)
    if Ks * Ks < 4 * 3 ** s:
        Ks += 1
    lhs = 16 * 3 ** s
    rhs = s * s * (Fr(7, 10) * Ks + s + 1)
    ok = lhs >= rhs
    if ok and first_ok is None:
        first_ok = s
    if not ok:
        first_ok = None
check(first_ok is not None and first_ok <= 12, "envelope term is s/4 for 12 <= s <= 400")
out("D.1 A1 envelope: sqrt(3^s/(H_s+s+1)) >= s/4 for %d <= s <= 400 (paper: all s >= 10)" % first_ok)
check(first_ok == 1, "envelope inequality from s = 1")
out("    so the proposed schedule is K_r = max(3, floor(r/4)), and K_r <= r/4 for r >= 12")

# A1 ratio with K_r = max(3, r//4) using H_r <= (6932/10000) K, ln N <= 1.0987 r
worst = Fr(0)
for r in range(12, 401):
    N = 3 ** r
    K = isqrt(4 * N)
    if K * K < 4 * N:
        K += 1
    Kr = max(3, r // 4)
    ratio = Kr * (LN2[1] * K + LN3[1] * r + 1) / N
    if r == 12:
        r12 = ratio
    if r == 40:
        r40 = ratio
    worst = max(worst, ratio) if r >= 40 else worst
check(r12 < Fr(1, 100) and r40 < Fr(1, 10 ** 6), "A1 ratio small for C_gamma")
out("D.2 K_r(H_r+ln N+1)/N <= %s at r=12 and <= %s at r=40"
    % (dec_ceil(r12, 5), dec_ceil(r40, 12)))


def p_bracket(K):
    lo, hi = ln_int(K)
    return lo / K, hi / K


# Count: shell t (3^t <= m < 3^(t+1)) has exactly 3^t odd m, all >= 3 for t >= 1.
check(all((3 ** (t + 1) - 1) // 2 - (3 ** t - 1) // 2 == 3 ** t for t in range(0, 61)),
      "odd count per ternary shell")


def Kgam(t):
    return max(3, t // 4)


# envelope E(s) = (3/2) 3^s ln(y)/y + (ln3/3) 3^ceil(s/2) / 2, y = s/8 - 1 (s >= 40)
maxc = Fr(0)
minc = None
SU = {}
acc = Fr(0)
for t in range(1, 301):
    acc += 3 ** t * p_bracket(Kgam(t))[1]
    SU[t] = acc
for s in range(40, 301):
    y_num = s - 8                                 # y = (s-8)/8
    lny_hi = ln_int(y_num)[1] - ln_int(8)[0]
    E = Fr(3, 2) * 3 ** s * lny_hi * 8 / y_num + (LN3[1] / 3) * 3 ** ((s + 1) // 2) / 2
    Su = SU[s]
    check(Su <= E, "C_gamma shell-sum envelope s=%d" % s)
    # normalize: 2*E(s) against X lnlnX/lnX at X = 3^s (minimum over the shell for s >= 40)
    lnX_hi = s * LN3[1]
    lnX_lo = s * LN3[0]
    # lnln X >= ln(floor(lnX_lo)) ; ln X <= lnX_hi
    lnlnX_lo = ln_int(lnX_lo.numerator // lnX_lo.denominator)[0]
    c_up = 2 * E / (3 ** s * lnlnX_lo / lnX_hi)
    maxc = max(maxc, c_up)
    # lower: count >= mu_{s-1}/2 at X < 3^(s+1)
    mu_lo = 3 ** (s - 1) * p_bracket(Kgam(s - 1))[0]
    lnX1_lo = (s + 1) * LN3[0]
    lnX1_hi = (s + 1) * LN3[1]
    lnlnX1_hi = ln_int(lnX1_hi.numerator // lnX1_hi.denominator + 1)[1]
    c_lo = (mu_lo / 2) / (3 ** (s + 1) * lnlnX1_hi / lnX1_lo)
    minc = c_lo if minc is None else min(minc, c_lo)
out("D.3 shell sums: sum_{t<=s} 3^t p_t <= (3/2)3^s ln(y)/y + (ln3/6)3^ceil(s/2), y = s/8-1, 40 <= s <= 300")
out("D.4 a.s. bounds for X in [3^s, 3^(s+1)), s in [40,300] (after the random index s_0):")
out("    2*envelope / (X lnlnX/lnX) <= %s ;  (mu_{s-1}/2) / (X lnlnX/lnX) >= %s"
    % (dec_ceil(maxc, 3), dec_floor(minc, 4)))
check(maxc < 40 and minc > Fr(1, 100), "C_gamma A-route cost is Theta(X lnlnX/lnX) on the range")

# ===================================================================== E
out("== E. B2(ii): the actual LS-22 grouped image Psi ==")
# Marks of stage s satisfy m >= 2^(8 R_s) >= 2^256 (Phase 78 Remark 6.3), so below 2^256
# the residual set is every odd integer.


def range_of(m):
    return 0 if m == 1 else L(m)


def simulate_groups(Xmax, removed=frozenset(), carry=False):
    """Group starts and groups of the residual odd integers <= Xmax (no marks)."""
    groups = []
    cur = []
    k = 0
    cur_range = None
    for m in range(1, Xmax + 1, 2):
        if m in removed:
            continue
        rho = range_of(m)
        if not carry and cur and rho != cur_range:
            groups.append(cur)          # close early at the end of a range
            k += 1
            cur = []
        cur.append(m)
        cur_range = rho
        cap = min(max(1, rho), k + 1)
        if len(cur) >= cap:
            groups.append(cur)
            k += 1
            cur = []
    if cur:
        groups.append(cur)              # last (possibly unfinished) group
    return groups


XS = 400001
G = simulate_groups(XS)
starts = [g[0] for g in G]
check(G[0] == [1] and G[1] == [3] and G[2] == [5, 7, 9] and G[3] == [11, 13, 15],
      "first LS-22 groups {1},{3},{5,7,9},{11,13,15}")
check(sum(1 for g in G if 17 <= g[0] <= 65535) == 8190
      and all(len(g) == 4 for g in G if 17 <= g[0] <= 65535), "range 4: 8190 groups of 4")
check(all(len(g) == 5 for g in G[:-1] if g[0] > 65536), "range 5: groups of 5")


def Kpsi(X):
    """Number of LS-22 groups with first element <= X, for 1 <= X < 2^256."""
    if X < 1:
        return 0
    if X < 3:
        return 1
    if X < 5:
        return 2
    if X < 11:
        return 3
    if X < 17:
        return 4
    if X <= 65536:
        return 4 + (X - 17) // 8 + 1
    if X < 65537:
        return 8194
    return 8194 + (X - 65537) // 10 + 1


idx = 0
ok = True
for X in range(1, XS + 1):
    while idx < len(starts) and starts[idx] <= X:
        idx += 1
    if idx != Kpsi(X):
        ok = False
        break
check(ok, "K(X) formula equals simulation for every integer X <= 400001")
out("E.1 group-start count K(X) of the actual Psi: exact formula checked for all X <= 400001")

check(4 * 3 ** 160 < 2 ** 256 < 4 * 3 ** 161, "r <= 160 keeps 4N < 2^256")
rat_lo = None
rat_hi = None
fail_floor = True
for r in range(9, 161):
    N = 3 ** r
    X = 4 * N
    # X' : largest X' with 7*3^(X-X') > 8*X'  (so (7/8) a_m > 2*3^(-X) for group starts m <= X')
    c = 1
    while not (7 * 3 ** c > 8 * (X - c)):
        c += 1
    Xp = X - c
    check(7 * 3 ** (X - Xp) > 8 * Xp and not (7 * 3 ** (c - 1) > 8 * (X - c + 1)),
          "separation cutoff r=%d" % r)
    # tail beyond group starts <= X: all members > X, total <= (9/8) a_{X+1} < 3^-X
    # (9/8) a_{X+1} < 3^-X  iff  18 * 3^X < 8 (X+1) 3^(X+1)  iff  18 < 24 (X+1)
    check(18 < 24 * (X + 1), "tail beyond X r=%d" % r)
    Hlo = Kpsi(Xp) * LN2[0]
    Hhi = Kpsi(X) * LN2[1]
    lo, hi = Hlo / N, Hhi / N
    rat_lo = lo if rat_lo is None else min(rat_lo, lo)
    rat_hi = hi if rat_hi is None else max(rat_hi, hi)
    # A1 ratio at the floor K = 3 is at least 3*H_r/N
    if 3 * lo <= Fr(4, 5):
        fail_floor = False
    if r in (9, 10, 20, 50, 100, 160):
        out("E  r=%3d  %s <= H_r/N <= %s   (X - X' = %d)" % (r, dec_floor(lo, 6), dec_ceil(hi, 6), c))
check(fail_floor, "A1 ratio with K_r >= 3 exceeds 4/5 for every 9 <= r <= 160")
out("E.2 for 9 <= r <= 160: %s <= H_r/N <= %s, so K_r(H_r+ln N+1)/N > 4/5 whenever K_r >= 3"
    % (dec_floor(rat_lo, 6), dec_ceil(rat_hi, 6)))
out("    the A1 condition holds only in the tower limit; A's envelope equals its floor 3 there")

# Asymptotic two-sided bound (paper): for L = L(4N) >= 3,
#   ((4N-c)/2 - L^2)/L * ln2 <= H_r <= ln2 ((4N+1)/(2(L-1)) + log2(4N) + L + 2)
# Check the upper bound formula against the exact count on the computable range (L = 5).
ok = True
for X in (65537, 100001, 400001, 4 * 3 ** 20, 4 * 3 ** 100, 4 * 3 ** 160):
    Lx = L(X)
    ub = Fr(X + 1, 2 * (Lx - 1)) + (X.bit_length()) + Lx + 2
    lb = (Fr(X - 1, 2) - Lx * Lx) / Lx
    if not (lb <= Kpsi(X) <= ub):
        ok = False
check(ok, "Phase 78 group-count bounds bracket the exact K(X) at six X")
out("E.3 Phase 78 bounds (X/2 - L^2)/L <= K(X) <= (X+1)/(2(L-1)) + log2 X + L + 2 bracket the exact count")

# Schedule K_r = max(3, floor(sqrt(L))) with L = L(4*3^r): leading A1 term 2 ln2 sqrt(L)/(L-1)
tab = []
for Lv in (16, 100, 10 ** 4, 10 ** 6):
    Kr = max(3, isqrt(Lv))
    lead = 2 * LN2[1] * Kr / (Lv - 1)
    tab.append((Lv, Kr, lead))
check(all(tab[i][2] > tab[i + 1][2] for i in range(len(tab) - 1)) and tab[-1][2] < Fr(2, 1000),
      "leading A1 term decreases to 0 along L")
out("E.4 schedule K_r = max(3, isqrt(L(4*3^r))): leading A1 term 2 ln2 K_r/(L-1) <= "
    + ", ".join("%s (L=%d)" % (dec_ceil(t[2], 4), t[0]) for t in tab))
out("    A-route cost for Psi: Theta(X ln K/K) with K ~ sqrt(log* X); never below X ln log*X / log*X")

# ===================================================================== F
out("== F. B3 controls ==")
# F.1 complement identity on a finite truncation: U(E_S) for S containing i0 equals
#     U(all) - Phi(1 - s).
classes = [[1, 9, 17], [3, 11], [5, 13, 19], [7, 15, 21], [23, 25]]
allU = sum(a(m) for c in classes for m in c)
ok = True
for mask in range(1 << 4):
    s = [(mask >> i) & 1 for i in range(4)]
    phi = sum(a(m) for i in range(4) if s[i] for m in classes[i + 1])
    phic = sum(a(m) for i in range(4) if not s[i] for m in classes[i + 1])
    lhs = sum(a(m) for m in classes[0]) + phi
    if lhs != allU - phic:
        ok = False
check(ok, "complement identity on a truncated partition")
out("F.1 U(D_i0) + Phi(s) = U(all) - Phi(1-s) on a truncated 5-class partition (16 patterns)")

# F.2 separation of binary class sums: patterns first differing at a class born at m are
#     at least (7/8) a_m apart.  Exact over all 2^8 unions of the first 8 LS-22 groups.
g8 = G[:8]
births = [g[0] for g in g8]
vals = []
for mask in range(1 << 8):
    vals.append((mask, sum(a(m) for i in range(8) if (mask >> i) & 1 for m in g8[i])))
ok = True
for i in range(len(vals)):
    for j in range(i + 1, len(vals)):
        x = vals[i][0] ^ vals[j][0]
        first = (x & -x).bit_length() - 1
        if abs(vals[i][1] - vals[j][1]) < Fr(7, 8) * a(births[first]):
            ok = False
check(ok, "(7/8) a_m separation for all pairs of unions of the first 8 groups")
out("F.2 (7/8)a_m separation for all 32640 pairs of unions of the first 8 LS-22 groups")

# F.3 carry-over grouping: thinness through every X, late groups full of size L(last element)
GC = simulate_groups(XS, carry=True)
check(GC[0] == [1] and GC[1] == [3, 5] and GC[2] == [7, 9, 11] and GC[3] == [13, 15, 17, 19],
      "carry-over first groups {1},{3,5},{7,9,11},{13,15,17,19}")
ok_thin = True
for k, g in enumerate(GC[:-1]):
    for c, m in enumerate(g, start=1):
        # elements of g_k up to X = m number c; need c <= min(max(1, L(m)), k+1)
        if c > min(max(1, range_of(m)), k + 1):
            ok_thin = False
check(ok_thin, "carry-over group counts <= min(max(1,L(X)), k+1) at every element")
late = [g for k, g in enumerate(GC[:-1]) if k + 1 >= range_of(g[-1]) and g[-1] > 4]
check(all(len(g) == range_of(g[-1]) for g in late), "carry-over late groups have size L(last)")
two_late_bad = all(len(late[i]) + len(late[i + 1]) > L(late[i + 1][-1]) for i in range(len(late) - 1))
check(two_late_bad, "two late groups in one set exceed log* at the later group's end")
cross = [g for g in GC if range_of(g[0]) != range_of(g[-1])]
out("F.3 carry-over rule: thin at every element through %d; %d late groups all of size L(last);"
    % (XS, len(late)))
out("    any two late groups give count > L(X); %d groups straddle a range boundary" % len(cross))

# F.4 regrouping after removing one residual element (5).
#   LS-22 rule: the change is confined to the tower range of the removed element.
#   Carry-over rule: every later group changes.
G5 = simulate_groups(20001, removed=frozenset([5]))
Gb = simulate_groups(20001)
diff = [k for k in range(min(len(G5), len(Gb)) - 1) if G5[k] != Gb[k]]
check(G5[2] == [7, 9, 11] and G5[3] == [13, 15] and diff == [2, 3] and len(G5) == len(Gb),
      "LS-22 rule: removing 5 changes only the range-3 groups")
C5 = simulate_groups(20001, removed=frozenset([5]), carry=True)
Cb = simulate_groups(20001, carry=True)
same = sum(1 for k in range(1, min(len(C5), len(Cb)) - 1) if C5[k] == Cb[k])
check(same == 0, "carry-over rule: removing 5 changes every later group")
out("F.4 removing 5: LS-22 rule changes only groups 2,3 (range 3); carry-over changes all %d later groups"
    % (min(len(C5), len(Cb)) - 2))

# F.5 enclosure: subsets F of the odd integers in [3, n'] give points > 2*3^-n apart
ok = True
for n in range(20, 2001):
    c = 1
    while not (7 * 3 ** c > 8 * (n - c)):
        c += 1
    npr = n - c
    if not (7 * 3 ** (n - npr) > 8 * npr):
        ok = False
check(ok, "separation cutoff for the enclosure, 20 <= n <= 2000")
out("F.5 enclosure {U(Res) - U(F)}: 2^#(odd in [3,n-c_n]) points > 2*3^-n apart, c_n = O(log n);")
out("    upper box dimension >= ln2/(2 ln3) = %s" % dec_floor(LN2[0] / (2 * LN3[1]), 4))

out("")
out("checks: %d  failures: %d" % (CHECKS, FAILS))
if FAILS:
    out("SOME CHECKS FAILED")
    sys.exit(1)
out("ALL CHECKS PASSED")
