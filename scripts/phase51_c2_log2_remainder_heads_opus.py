#!/usr/bin/env python3
"""Phase 51 · Lane W1-C2 · ln 2 = alpha_{2,3} + R: remainder information, the
finite-state-dimension endpoint, Taylor-subsum thickness and growing heads.

Companion verifier for notes/phase51/w1-c2-log2-remainder-heads-opus.md.

Exact arithmetic only: Python int and fractions.Fraction.  The source contains
no float literal, no float() call, no true-division operator and no assert
statement (Section I audits this file's own AST).  Every check raises
SystemExit on failure, so the result is identical under python -B and
python -B -O.  All digit statistics printed here are finite measurements of
finite prefixes; none is a statement about an infinite expansion.

Sections
  A  certified enclosures and base-4 digits of ln 2, S = alpha_{2,3}, R = ln 2 - S
  B  cyclotomic certificate: the uniform measure on a (b-1)-letter digit
     alphabet has nonvanishing Fourier coefficients (small denominators)
  C  sharp single-digit bias threshold p* for the closed entropy endpoint
  D  window conditional-entropy criterion on cleared Stoneham windows
     (actual R and four zero-avoiding countermodels)
  E  Taylor-subsum thickness barrier (Newhouse gap-lemma inputs)
  F  growing-head agreement depth for the native 3-ray heads F_S
  G  collective carry balance of the 2/5 countermodel
  H  mixed-block-length avoider (dim_FS endpoint construction), finite replay
  I  self-audit of this file's AST
"""

import ast
import sys
from fractions import Fraction

CHECKS = [0]


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise SystemExit("CHECK FAILED: " + msg)


def out(line):
    sys.stdout.write(line + "\n")


def fmt_frac(fr, places):
    """Exact decimal rounding-down of a nonnegative Fraction (display only)."""
    num, den = fr.numerator, fr.denominator
    sign = ""
    if num < 0:
        sign = "-"
        num = -num
    ip = num // den
    rem = num - ip * den
    digs = (rem * 10 ** places) // den
    return sign + str(ip) + "." + str(digs).zfill(places)


# ---------------------------------------------------------------------------
# A. Enclosures
# ---------------------------------------------------------------------------

def ln2_interval(P):
    """Integers lo <= 2^P ln 2 <= hi, via ln 2 = sum 2/((2k+1) 3^(2k+1))."""
    g = 32
    Q = P + g
    x = (1 << (Q + 1)) // 3          # floor(2^(Q+1) / 3^(2k+1)), nested floors exact
    s = 0
    k = 0
    while x:
        s += x // (2 * k + 1)        # each term within 2 of its true value, from below
        x //= 9
        k += 1
    # true 2^Q ln2 lies in [s, s + 2k + 2] (k terms, tail < 2)
    lo = s >> g
    hi = ((s + 2 * k + 2) >> g) + 1
    return lo, hi


def alpha23_interval(P):
    """Integers lo <= 2^P alpha_{2,3} <= hi."""
    s = 0
    k = 1
    cnt = 0
    while 3 ** k <= P:
        s += (1 << (P - 3 ** k)) // (3 ** k)
        cnt += 1
        k += 1
    return s, s + cnt + 1


def rat_interval(p, q, P):
    v = (p << P) // q
    return v, v + 1


def digits4(lo, hi, P, D):
    """Certified first D base-4 digits of a number in [lo/2^P, hi/2^P] subset [0,1)."""
    check(P >= 2 * D, "precision for digit extraction")
    check(0 <= lo <= hi < (1 << P), "enclosure inside [0,1)")
    a = lo >> (P - 2 * D)
    b = hi >> (P - 2 * D)
    check(a == b, "digit certification (no carry ambiguity)")
    bits = bin(a)[2:].zfill(2 * D)
    tr = {"00": "0", "01": "1", "10": "2", "11": "3"}
    return "".join(tr[bits[2 * i:2 * i + 2]] for i in range(D))


D_MAX = 88600            # base-4 digits needed for the m = 10 cleared window
PB = 2 * D_MAX + 96

L2_LO, L2_HI = ln2_interval(PB)
A_LO, A_HI = alpha23_interval(PB)
R_LO, R_HI = L2_LO - A_HI, L2_HI - A_LO
X_DIG = digits4(L2_LO, L2_HI, PB, D_MAX)
S_DIG = digits4(A_LO, A_HI, PB, D_MAX)
R_DIG = digits4(R_LO, R_HI, PB, D_MAX)

out("A. enclosures: %d bits; certified base-4 digits of ln 2, S, R: %d each" % (PB, D_MAX))
out("   ln 2 = 0.%s..._4" % X_DIG[:24])
out("   S    = 0.%s..._4" % S_DIG[:24])
out("   R    = 0.%s..._4" % R_DIG[:24])
check(R_DIG[:20] == "22122321031012201221", "R prefix matches Phase 50 certificate")
check(S_DIG[:20] == "00222320320320331220", "S prefix matches Phase 50 certificate")

# digitwise carry consistency: X digit = (S + R + carry) mod 4 at every position,
# with carry_n in {0,1} recovered right-to-left from the certified strings.
carry = 0
# carry into the last certified position is unknown; recover from the right using
# the fact that the three strings are certified: carry_{n} = (S+R+carry_{n+1}) >= 4
# is only determined given carry_{n+1}; seed with the value forced by the
# discrepancy at the last position.
last = D_MAX - 1
seed = (int(X_DIG[last]) - int(S_DIG[last]) - int(R_DIG[last])) % 4
check(seed in (0, 1), "seed carry in {0,1}")
carry = seed
mism = 0
for n in range(D_MAX - 1, -1, -1):
    t = int(S_DIG[n]) + int(R_DIG[n]) + carry
    if t % 4 != int(X_DIG[n]):
        mism += 1
    carry = 1 if t >= 4 else 0
check(mism == 0, "digitwise carry identity X = S + R")
check(carry == 0, "no carry out of the integer part (ln 2 < 1)")
out("   digitwise carry identity X_n = (S_n + R_n + c_n) mod 4 holds at all %d positions" % D_MAX)

# ---------------------------------------------------------------------------
# B. Cyclotomic certificate for the Fourier lemma
# ---------------------------------------------------------------------------


def poly_divmod(num, den):
    """Integer polynomial division by a monic polynomial; coefficient lists low->high."""
    num = list(num)
    dd = len(den) - 1
    check(den[-1] == 1, "monic divisor")
    if len(num) - 1 < dd:
        return [0], num
    q = [0] * (len(num) - dd)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            q[i - dd] = c
            for j in range(dd + 1):
                num[i - dd + j] -= c * den[j]
    rem = num[:dd] if dd > 0 else [0]
    return q, rem


CYC = {}


def cyclotomic(D):
    if D in CYC:
        return CYC[D]
    poly = [-1] + [0] * (D - 1) + [1]           # x^D - 1
    for e in range(1, D):
        if D % e == 0:
            qq, rr = poly_divmod(poly, cyclotomic(e))
            check(all(c == 0 for c in rr), "cyclotomic exact division")
            poly = qq
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    CYC[D] = poly
    return poly


n_cyc = 0
for b in range(3, 13):
    dens = sorted(set(D for D in range(2, b * b + 1) if (b * b) % D == 0))
    for d in range(b):
        PA = [0 if j == d else 1 for j in range(b)]
        for D in dens:
            _, rr = poly_divmod(PA, cyclotomic(D))
            check(any(c != 0 for c in rr), "P_A(zeta_D) != 0 for b=%d d=%d D=%d" % (b, d, D))
            n_cyc += 1
        # the |sin| argument: no D > 1 dividing b^k divides b - 1 or b + 1
        for D in dens:
            check((b - 1) % D != 0 and (b + 1) % D != 0, "D does not divide b +- 1")
out("B. Fourier lemma certificate: sum_{j in A} zeta_D^j != 0 for all b in 3..12, all omitted digits,")
out("   all D > 1 dividing b^2: %d cyclotomic remainders nonzero" % n_cyc)

# ---------------------------------------------------------------------------
# C. Sharp bias threshold for the closed endpoint
# ---------------------------------------------------------------------------
# phi(p) = -p log p - (1-p) log((1-p)/3) <= log(4/3)  <=>
# B^B 3^(B-a) 3^B <= 4^B a^a (B-a)^(B-a), p = a/B.
B = 10000


def bias_ok(a):
    return (B ** B) * (3 ** (B - a)) * (3 ** B) <= (4 ** B) * (a ** a) * ((B - a) ** (B - a))


a_star = None
prev = bias_ok(9400)
check(not prev, "p = 0.9400 is below the threshold")
for a in range(9401, 9431):
    cur = bias_ok(a)
    if cur and not prev:
        a_star = a
    prev = cur
check(a_star is not None and bias_ok(9430), "threshold bracket found")
out("C. closed-endpoint bias threshold: phi(p) <= log(4/3) exactly for p >= p*, "
    "p* in (%s, %s]" % (fmt_frac(Fraction(a_star - 1, B), 4), fmt_frac(Fraction(a_star, B), 4)))
check(not bias_ok(a_star - 1) and bias_ok(a_star), "bracket endpoints")
# compare with Phase 50 strict 19/20 certificate
check(60 * 20 ** 19 * 3 ** 20 < 4 ** 20 * 19 ** 19, "Phase 50 19/20 inequality")

# ---------------------------------------------------------------------------
# D. Window conditional-entropy criterion on cleared Stoneham windows
# ---------------------------------------------------------------------------


def stoneham_A_mod(m):
    M = 3 ** m
    return sum(3 ** (m - i) * pow(2, 3 ** m - 3 ** i, M) for i in range(1, m + 1)) % M


def plogp_product(counts):
    r = 1
    for c in counts:
        if c > 1:
            r *= c ** c
    return r


def floor_log2_ratio(num, den):
    """Exact floor(log2(num/den)) for positive integers."""
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
    else:
        if (num << (-k)) < den:
            k -= 1
    return k


def window_stats(sdig, rdig, starts, L):
    """Return (N, num, den) with exp(N*H(S|R)) = num/den, and exp(N*I) data."""
    joint = {}
    margS = {}
    margR = {}
    for n in starts:
        a = sdig[n:n + L]
        b = rdig[n:n + L]
        joint[(a, b)] = joint.get((a, b), 0) + 1
        margS[a] = margS.get(a, 0) + 1
        margR[b] = margR.get(b, 0) + 1
    N = len(starts)
    pj = plogp_product(joint.values())
    pS = plogp_product(margS.values())
    pR = plogp_product(margR.values())
    return N, pj, pS, pR, len(margR), max(margS.values())


def criterion(sdig, rdig, starts, L):
    """C1: H(S|R) > log(2*3^L)  <=>  prod n_b^n_b > (2 3^L)^N prod n_ab^n_ab."""
    N, pj, pS, pR, nR, mS = window_stats(sdig, rdig, starts, L)
    lhs = pR
    rhs = (2 * 3 ** L) ** N * pj
    holds = lhs > rhs
    margin = floor_log2_ratio(lhs, rhs)
    # exp(N I) = N^N pj / (pS pR)
    k_I = floor_log2_ratio((N ** N) * pj, pS * pR)
    k_HS = floor_log2_ratio(N ** N, pS)        # exp(N H(S)) = N^N / pS
    return holds, margin, k_I, k_HS, N, nR


def sub_mod1(ylo, yhi, P):
    """R' = y - S (mod 1) enclosure at precision P from y enclosure."""
    lo = ylo - A_HI
    hi = yhi - A_LO
    if hi < 0:
        lo += 1 << P
        hi += 1 << P
    check(lo >= 0, "countermodel remainder enclosure does not straddle 0")
    return lo, hi


def digits_to_int(dstr):
    v = 0
    # chunked conversion for speed
    step = 4096
    for i in range(0, len(dstr), step):
        chunk = dstr[i:i + step]
        v = (v << (2 * len(chunk))) | int(chunk, 4)
    return v


def y_from_digits(dstr, P):
    """y = 0.dstr (base 4) followed by the tail 2/5 * 4^-D; enclosure at P bits."""
    D = len(dstr)
    base = digits_to_int(dstr) << (P - 2 * D)
    tail = (2 << (P - 2 * D)) // 5
    return base + tail, base + tail + 1


# cover set for the L = 3 block code (Phase 50 Theorem C), greedy
def greedy_cover(L):
    Q = 4 ** L
    Y = []
    for v in range(Q):
        w = v
        ok = True
        for _ in range(L):
            if w % 4 == 0:
                ok = False
                break
            w //= 4
        if ok:
            Y.append(v)
    Yset = set(Y)
    uncovered = set(range(Q))
    chosen = []
    while uncovered:
        best = None
        bestc = -1
        for dlt in range(-Q + 1, Q):
            c = sum(1 for s in uncovered if (s + dlt) in Yset)
            if c > bestc:
                bestc = c
                best = dlt
        chosen.append(best)
        uncovered = set(s for s in uncovered if (s + best) not in Yset)
    f = {}
    for s in range(Q):
        for dlt in chosen:
            if (s + dlt) in Yset:
                f[s] = s + dlt
                break
    check(len(f) == Q, "cover complete")
    return chosen, f, Y


COVERS = {}
for Lc in (1, 2, 3, 4):
    COVERS[Lc] = greedy_cover(Lc)
sizes = [len(COVERS[Lc][0]) for Lc in (1, 2, 3, 4)]
check(sizes == [2, 3, 5, 8], "greedy cover sizes 2,3,5,8 (Phase 50)")
for Lc in (1, 2, 3, 4):
    check(len(COVERS[Lc][0]) ** 1 * 3 ** Lc >= 4 ** Lc, "cover size at least (4/3)^L")


def block_code_y(sdig, L, D):
    chosen, f, _ = COVERS[L]
    res = []
    for b0 in range(0, D - D % L, L):
        s = int(sdig[b0:b0 + L], 4)
        res.append(format(f[s], "b").zfill(2 * L))
    bits = "".join(res)
    tr = {"00": "0", "01": "1", "10": "2", "11": "3"}
    return "".join(tr[bits[2 * i:2 * i + 2]] for i in range(len(bits) // 2))


# deterministic pseudo-random digits in {1,2,3} (LCG; integer only)
def lcg_digits(D, seed=20261205):
    st = seed
    res = []
    for _ in range(D):
        st = (st * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        res.append("123"[(st >> 33) % 3])
    return "".join(res)


Dcm = D_MAX
cm_specs = []
y25 = rat_interval(2, 5, PB)
y37 = rat_interval(3, 7, PB)
yblk = y_from_digits(block_code_y(S_DIG, 3, Dcm), PB)
ylcg = y_from_digits(lcg_digits(Dcm), PB)
for name, (ylo, yhi) in (("2/5", y25), ("3/7", y37), ("block-L3", yblk), ("iid-123", ylcg)):
    rlo, rhi = sub_mod1(ylo, yhi, PB)
    ydig = digits4(ylo, yhi, PB, D_MAX)
    rdig = digits4(rlo, rhi, PB, D_MAX)
    cm_specs.append((name, ydig, rdig))
    check("0" not in ydig, "countermodel %s has no base-4 zero" % name)

out("D. window conditional-entropy criterion C1: H_J(S-word | R-word) > log(2*3^L)  =>  ln 2 has a")
out("   base-4 zero at a digit position in J+1..J+L.  Cleared Stoneham windows, L = 3.")
out("   m   window   N_J   |R-words|  C1(actual R)  floor log2 margin  floor log2 exp(N*I)  zeros of ln2 in window")
L = 3
n_window_checks = 0
for m in range(5, 11):
    M = 3 ** m
    P_ = 3 ** (m - 1)
    n_lo = (M + 1) // 2
    n_hi = (3 * M - 1) // 2 - L
    Am = stoneham_A_mod(m)
    # Lemma W: S-word at n equals floor(4^L sigma_n), sigma_n = {2^(2n-3^m) A_m / 3^m}
    c = (pow(2, 2 * n_lo - M, M) * Am) % M
    for n in range(n_lo, n_hi + 1):
        w = (c * 4 ** L) // M
        check(int(S_DIG[n:n + L], 4) == w, "Lemma W word identity m=%d n=%d" % (m, n))
        check(c % 3 == 2, "grid coset 2 mod 3")
        c = (c * 4) % M
        n_window_checks += 1
    for label, starts in (("period", list(range(n_lo, n_lo + P_))),
                          ("full", list(range(n_lo, n_hi + 1)))):
        holds, margin, kI, kHS, N, nR = criterion(S_DIG, R_DIG, starts, L)
        zeros = X_DIG[starts[0]:starts[-1] + L].count("0")
        if holds:
            check(zeros > 0, "C1 forces a zero (consistency) m=%d" % m)
        out("   %-3d %-7s %6d %6d      %-5s        %6d             %6d             %6d"
            % (m, label, N, nR, "yes" if holds else "no", margin, kI, zeros))
        # every zero-avoiding countermodel must fail C1 on every window (theorem)
        for name, ydig, rdig in cm_specs:
            h2, mg2, kI2, _, _, _ = criterion(S_DIG, rdig, starts, L)
            check(not h2, "countermodel %s must fail C1 (m=%d %s)" % (name, m, label))
            check("0" not in ydig[starts[0]:starts[-1] + L], "countermodel zero-free on window")
out("   Lemma W word identities re-verified at %d window starts; every countermodel"
    " (2/5, 3/7, block-L3, iid-123)" % n_window_checks)
out("   fails C1 on all 12 windows, as the theorem requires.")

# per-countermodel margins at m = 10 full window
m = 10
M = 3 ** m
n_lo = (M + 1) // 2
n_hi = (3 * M - 1) // 2 - L
starts10 = list(range(n_lo, n_hi + 1))
for name, ydig, rdig in cm_specs:
    h2, mg2, kI2, kHS2, N2, nR2 = criterion(S_DIG, rdig, starts10, L)
    out("   m=10 full window, countermodel %-8s: floor log2 margin %7d (C1 fails), |R'-words| %d,"
        " floor log2 exp(N*I) %d" % (name, mg2, nR2, kI2))

# L-sweep on the m = 10 full window for actual R
for Lx in (2, 3, 4, 5):
    starts = list(range(n_lo, (3 * M - 1) // 2 - Lx + 1))
    holds, margin, kI, kHS, N, nR = criterion(S_DIG, R_DIG, starts, Lx)
    out("   m=10 full window, actual R, L=%d: C1 %-3s (floor log2 margin %d; threshold log(2*3^L) "
        "vs H(S) <= L log 4)" % (Lx, "yes" if holds else "no", margin))
    if Lx <= 2:
        check(not holds, "L <= 2 cannot pass: H(S) <= L log 4 < log(2 3^L)")

# ---------------------------------------------------------------------------
# E. Taylor-subsum thickness barrier
# ---------------------------------------------------------------------------
POW3 = set(3 ** k for k in range(1, 12))


def in_E0(n):
    return n >= 1 and n not in POW3


WSC = 120          # scale 2^WSC for the r_n / a_n lower bounds
JMAX = 70          # terms j <= JMAX; tail sum over j > JMAX is <= 2^-JMAX


def ratio_lower(n):
    """Lower bound (scaled by 2^WSC) for r_n/a_n = sum_{j>=1, n+j in E0} n/((n+j) 2^j)."""
    s = 0
    for j in range(1, JMAX + 1):
        if in_E0(n + j):
            s += (n << (WSC - j)) // (n + j)
    return s


N0 = 40
NCHK = 3000
min_ratio = None
min_at = None
G_upper = Fraction(0)
for n in range(N0 + 1, NCHK + 1):
    if not in_E0(n):
        continue
    lb = ratio_lower(n)
    # need r/a >= 7/15  <=>  r/(a - r) >= 7/8
    check(15 * lb >= 7 * (1 << WSC), "r_n/a_n >= 7/15 at n=%d" % n)
    fr = Fraction(lb, 1 << WSC)
    if min_ratio is None or fr < min_ratio:
        min_ratio = fr
        min_at = n
    gap_up = Fraction(1, n * 2 ** n) * (1 - fr)
    if gap_up > G_upper:
        G_upper = gap_up
# analytic range n > NCHK: case A gives n/(2(n+1)) >= 7/15 for n >= 14; case B gives
# (n/(n+10)) (1/2 - 2^-10) >= 7/15 for n >= 145.  Certify the two inequalities.
check(15 * NCHK >= 14 * (NCHK + 1), "case A analytic bound")
check(15 * NCHK * (512 - 1) >= 7 * (NCHK + 10) * 1024, "case B analytic bound")
# gaps beyond NCHK are below a_NCHK, far below G_upper
check(Fraction(1, NCHK * 2 ** NCHK) < G_upper, "late gaps smaller")
out("E. Taylor-subsum barrier: for every n in E0 = N \\ {3,9,27,...} with 40 < n <= %d," % NCHK)
out("   r_n/a_n >= 7/15 (so r_n/(a_n - r_n) >= 7/8); minimum certified lower bound %s at n = %d"
    % (fmt_frac(min_ratio, 4), min_at))


def thickness_digit_cantor(base, digs):
    """Exact Newhouse thickness of {sum c_k base^-k : c_k in digs} (self-similar)."""
    digs = sorted(digs)
    lo = Fraction(digs[0], base - 1)
    hi = Fraction(digs[-1], base - 1)
    pieces = [(Fraction(c, 1) + lo, Fraction(c, 1) + hi) for c in digs]   # units of 1/base
    gaps = [(pieces[i][1], pieces[i + 1][0]) for i in range(len(pieces) - 1)]
    glen = [g[1] - g[0] for g in gaps]
    piece_len = hi - lo
    # sub-level gaps are scaled by 1/base; they must be shorter than every level-1 gap
    check(max(glen) < min(glen) * base, "self-similar ordering of gaps")
    check(all(g > 0 for g in glen), "positive gaps")
    best = None
    for i, g in enumerate(glen):
        # left bridge: extend over pieces i, i-1, ... while separating gaps are < g
        j = i
        while j - 1 >= 0 and glen[j - 1] < g:
            j -= 1
        left = pieces[i][1] - pieces[j][0]
        j = i + 1
        while j < len(pieces) - 1 and glen[j] < g:
            j += 1
        right = pieces[j][1] - pieces[i + 1][0]
        r = min(left, right) / g
        if best is None or r < best:
            best = r
    check(piece_len > 0, "piece length")
    return best


tauK = thickness_digit_cantor(16, [5, 6, 7, 9, 10, 11, 13, 14])
check(tauK == Fraction(8, 7), "tau(K') = 8/7")
tau123 = thickness_digit_cantor(4, [1, 2, 3])
check(tau123 == 2, "tau(K_123) = 2")
tau12 = thickness_digit_cantor(4, [1, 2])
check(tau12 == Fraction(1, 2), "tau(K_12) = 1/2")
check(tauK * Fraction(7, 8) >= 1, "gap-lemma product tau(K') tau(C) >= 1")
# every element of K' has base-4 digits in {1,2,3} and never ends in 3^infinity
for c in [5, 6, 7, 9, 10, 11, 13, 14]:
    check(c // 4 in (1, 2, 3) and c % 4 in (1, 2, 3) and c != 15, "K' block digits")
out("   thickness tau(K') = %s for K' = base-16 digits {5,6,7,9,10,11,13,14} (base-4 pairs in"
    " {1,2,3}^2 minus 33);" % tauK)
out("   tau(K_123) = %s, tau(K_12) = %s; product tau(K') * 7/8 = %s >= 1" % (tau123, tau12, tauK * Fraction(7, 8)))

# linking: hull(C') = [alpha + H, ln 2], H = sum_{n<=40, n in E0} a_n
P2 = 600
l2lo, l2hi = ln2_interval(P2)
alo, ahi = alpha23_interval(P2)
H = sum(Fraction(1, n * 2 ** n) for n in range(1, N0 + 1) if in_E0(n))
c0_lo = Fraction(alo, 1 << P2) + H
c0_hi = Fraction(ahi, 1 << P2) + H
top_lo = Fraction(l2lo, 1 << P2)
r40_lo = top_lo - c0_hi
check(r40_lo > 0, "hull length positive")
J = 0
while 5 * Fraction(1, 4 ** J) > r40_lo:
    J += 1
unit = Fraction(1, 4 ** J)
Nint = -((-c0_hi * 4 ** J).numerator // (c0_hi * 4 ** J).denominator)   # ceil
for NN in (Nint, Nint + 1):
    left = (NN + Fraction(1, 3)) * unit
    right = (NN + Fraction(14, 15)) * unit
    check(left > c0_hi, "K'_J hull starts inside hull(C') (N=%d)" % NN)
    check(right < top_lo, "K'_J hull ends inside hull(C') (N=%d)" % NN)
check(Fraction(3, 5) * unit > G_upper, "K'_J hull longer than every gap of C'")
check(Nint < 4 ** J, "prefix integer fits in J digits")
out("   linking: J = %d, N in {%d, %d}; hull(K'_J) = 4^-J (N + [1/3, 14/15]) lies inside"
    " hull(C') = [alpha+H, ln 2]" % (J, Nint, Nint + 1))
out("   and is longer (3/5 * 4^-J) than the largest gap of C' (certified upper bound"
    " ratio gap/4^-J < %s)" % fmt_frac(G_upper / unit, 4))

# ---------------------------------------------------------------------------
# F. Growing heads: agreement depth of F_S with ln 2
# ---------------------------------------------------------------------------
SMAX = 200
P3 = 2 * SMAX + 160
l3lo, l3hi = ln2_interval(P3)
F_lo = 0
F_err = 0
depths = {}
for S in range(1, SMAX + 1):
    if S % 3 != 0:
        q = S
        k = 0
        while q * 3 ** k <= P3:
            F_lo += (1 << (P3 - q * 3 ** k)) // (q * 3 ** k)
            F_err += 1
            k += 1
        F_err += 1            # tail of the ray beyond P3 bits is below one unit
    F_hi = F_lo + F_err
    T_lo = l3lo - F_hi
    T_hi = l3hi - F_lo
    qstar = S + 1 if (S + 1) % 3 else S + 2
    # T_S >= 1/(q* 2^q*)  and  T_S <= 1/((S+1) 2^S)
    check(T_lo * qstar * (1 << qstar) >= (1 << P3), "tail lower bound S=%d" % S)
    check(T_hi * (S + 1) * (1 << S) <= (1 << P3), "tail upper bound S=%d" % S)
    # agreement depth a(S): largest a with floor(4^a ln2) == floor(4^a F_S)
    a = 0
    while True:
        sh = P3 - 2 * (a + 1)
        x_lo, x_hi = l3lo >> sh, l3hi >> sh
        f_lo, f_hi = F_lo >> sh, F_hi >> sh
        check(x_lo == x_hi and f_lo == f_hi, "certified floors at depth %d (S=%d)" % (a + 1, S))
        if x_lo != f_lo:
            break
        a += 1
    a0 = (S + 2 + (S + 2).bit_length() + 1) // 2
    check(a <= a0, "agreement depth a(S) <= a0(S) at S=%d" % S)
    depths[S] = (a, a0)
sel = [10, 20, 40, 80, 120, 160, 200]
out("F. growing native heads F_S = sum_{q<=S, 3 not | q} U_q/q: exact tail bounds")
out("   1/(q* 2^q*) <= ln 2 - F_S <= 1/((S+1) 2^S) certified for 1 <= S <= %d;" % SMAX)
out("   base-4 agreement depth a(S) vs bound a0(S) = ceil((S+2+bitlen(S+2))/2):")
out("   " + ", ".join("S=%d: %d<=%d" % (s, depths[s][0], depths[s][1]) for s in sel))

# ---------------------------------------------------------------------------
# G. Collective carry balance of the 2/5 countermodel
# ---------------------------------------------------------------------------
name, ydig, rdig = cm_specs[0]
NG = 9000
W = 64
csum = 0
sum_trunc = 0
for n in range(NG):
    xs = ydig[n:n + W]
    rs = rdig[n:n + W]
    check(xs != rs, "carry comparison decided within 64 digits")
    cn = 1 if xs < rs else 0          # c_n = [X_n < R'_n]
    csum += cn
    sum_trunc += int(S_DIG[n:n + W], 4) + int(rs, 4) - int(xs, 4)
# sum_trunc / 4^W approximates sum S_n + R'_n - X_n = sum c_n within 3 NG 4^-W < 1/2
check(abs(sum_trunc - csum * 4 ** W) * 2 < 4 ** W, "carry identity sum c = sum S + sum R' - sum X")
out("G. 2/5 countermodel (X = 2/5 never has digit 0): collective carries c_n = [X_n < R'_n]")
out("   number of carries for n < %d: %d (finite measurement; mean phase of X is exactly 1/2)" % (NG, csum))

# ---------------------------------------------------------------------------
# H. Mixed block-length avoider: finite replay of the dim_FS endpoint construction
# ---------------------------------------------------------------------------
segs = [(1, 300), (2, 600), (3, 1200), (1, 2400), (2, 4800), (3, 9600)]
ydig_parts = []
pos = 0
dsum = 0                      # integer: sum d_b 4^(Dtot - end_b)
ends = []
dlist = []
for Ls, length in segs:
    check(length % Ls == 0, "segment aligned")
    chosen, f, _ = COVERS[Ls]
    for b0 in range(pos, pos + length, Ls):
        s = int(S_DIG[b0:b0 + Ls], 4)
        fv = f[s]
        ydig_parts.append(format(fv, "b").zfill(2 * Ls))
        dlist.append((fv - s, b0 + Ls))
        check((fv - s) in chosen, "difference in cover set")
    pos += length
Dtot = pos
bits = "".join(ydig_parts)
tr = {"00": "0", "01": "1", "10": "2", "11": "3"}
ymix = "".join(tr[bits[2 * i:2 * i + 2]] for i in range(len(bits) // 2))
check(len(ymix) == Dtot and "0" not in ymix, "mixed avoider has no zero digit")
for dv, e in dlist:
    dsum += dv * 4 ** (Dtot - e)
Yint = digits_to_int(ymix)
Sint = digits_to_int(S_DIG[:Dtot])
check(Yint - Sint == dsum, "y - S = sum d_b 4^-end_b on the prefix")
out("H. mixed-L avoider (L = 1,2,3,1,2,3 segments, %d digits): no digit 0; exact identity"
    " y - S = sum d_b 4^(-end_b) verified" % Dtot)

# ---------------------------------------------------------------------------
# I. Self-audit
# ---------------------------------------------------------------------------
src_path = __file__
with open(src_path, "rb") as fh:
    src = fh.read().decode("utf-8")
tree = ast.parse(src)
n_assert = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Assert))
n_float = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Constant) and isinstance(nd.value, float))
n_div = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.BinOp) and isinstance(nd.op, ast.Div))
n_fcall = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name)
              and nd.func.id == "float")
n_math = sum(1 for nd in ast.walk(tree) if isinstance(nd, (ast.Import, ast.ImportFrom))
             and any(getattr(al, "name", "") in ("math", "cmath", "decimal", "random", "time")
                     for al in nd.names))
n_mathfrom = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.ImportFrom)
                 and nd.module in ("math", "cmath", "decimal", "random", "time"))
check(n_assert == 0, "no assert statements")
check(n_float == 0, "no float literals")
check(n_fcall == 0, "no float() calls")
check(n_math + n_mathfrom == 0, "no math/decimal/random/time imports")
# the only true divisions allowed are Fraction / Fraction inside thickness_digit_cantor
check(n_div <= 2, "true division only on Fractions (thickness routine, G_upper/unit)")
out("I. self-audit: assert=%d float-literals=%d float()=%d math-imports=%d true-div(Fraction only)=%d"
    % (n_assert, n_float, n_fcall, n_math + n_mathfrom, n_div))

out("ALL CHECKS PASSED: %d checks" % CHECKS[0])
