#!/usr/bin/env python3
"""Phase 50 lane A2: exact replay for the decomposition ln 2 = S + R.

S = alpha_{2,3} = sum_{j>=1} 1/(3^j 2^(3^j)) and R = ln 2 - S.

Companion to notes/phase50/w1-a2-log2-decomp-opus.md.  Only int and
fractions.Fraction are used.  There are no floats and no assert statements;
every check raises RuntimeError on failure.  The output is deterministic and
identical under `python -B` and `python -B -O`.

All digit statements below are Finite certificates about certified prefixes.
None of them is a statement about the infinite expansion of ln 2.
"""

from fractions import Fraction

CHECKS = [0]


def check(cond, msg):
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)
    CHECKS[0] += 1


def out(line):
    print(line)


# ---------------------------------------------------------------------------
# 0. Certified enclosures of ln 2, S and R at a common binary scale 2^PB.
# ---------------------------------------------------------------------------

M_MAX = 8                                   # Stoneham windows m = 2..M_MAX
N4 = (3 ** (M_MAX + 1) - 1) // 2 + 8        # base-4 digits required
PB = 2 * N4 + 96                            # working binary precision


def ln2_enclosure(pb):
    """Integers lo < hi with lo <= 2^pb ln 2 <= hi (Taylor series at 1/2)."""
    lo = 0
    for k in range(1, pb + 1):
        lo += (1 << (pb - k)) // k
    # each floor loses < 1 (pb terms); the tail sum_{k>pb} 2^(pb-k)/k < 1
    return lo, lo + pb + 1


def stoneham_enclosure(pb):
    """Integers lo < hi with lo <= 2^pb S <= hi."""
    lo = 0
    nterms = 0
    j = 1
    while 3 ** j <= pb:
        lo += (1 << (pb - 3 ** j)) // (3 ** j)
        nterms += 1
        j += 1
    # omitted terms: 2^(pb-3^j)/3^j with 3^j > pb, total < 1
    return lo, lo + nterms + 1


def rational_enclosure(fr, pb):
    lo = (fr.numerator << pb) // fr.denominator
    return lo, lo + 1


def certified_bits(lo, hi, pb):
    """Longest common prefix of the pb-bit strings of lo and hi."""
    if not (0 <= lo <= hi < (1 << pb)):
        raise RuntimeError("enclosure outside [0,1)")
    bl = format(lo, "0{}b".format(pb))
    bh = format(hi, "0{}b".format(pb))
    c = 0
    while c < pb and bl[c] == bh[c]:
        c += 1
    return bl[:c]


def base4_digits(lo, hi, pb, n):
    bits = certified_bits(lo, hi, pb)
    check(len(bits) >= 2 * n, "certified precision for {} base-4 digits".format(n))
    return [int(bits[2 * i:2 * i + 2], 2) for i in range(n)]


L2_LO, L2_HI = ln2_enclosure(PB)
S_LO, S_HI = stoneham_enclosure(PB)
R_LO, R_HI = L2_LO - S_HI, L2_HI - S_LO

DX = base4_digits(L2_LO, L2_HI, PB, N4)      # ln 2
DS = base4_digits(S_LO, S_HI, PB, N4)        # S = alpha_{2,3}
DR = base4_digits(R_LO, R_HI, PB, N4)        # R = ln 2 - S

out("Phase 50 A2 decomposition replay (exact int/Fraction arithmetic)")
out("precision: {} bits; certified base-4 digits per number: {}".format(PB, N4))
out("ln 2 = 0.{}..._4".format("".join(str(d) for d in DX[:32])))
out("S    = 0.{}..._4".format("".join(str(d) for d in DS[:32])))
out("R    = 0.{}..._4".format("".join(str(d) for d in DR[:32])))
check(DX[:8] == [2, 3, 0, 1, 1, 3, 0, 2], "ln 2 leading base-4 digits (binary 0.1011000101110010...)")


def block(digs, n, L):
    """Integer value of digits n+1..n+L (zero-based list index n..n+L-1)."""
    v = 0
    for i in range(n, n + L):
        v = 4 * v + digs[i]
    return v


# ---------------------------------------------------------------------------
# 1. Cleared Stoneham windows (Lemma W).
# ---------------------------------------------------------------------------

def A(m):
    return sum(3 ** (m - i) * 2 ** (3 ** m - 3 ** i) for i in range(1, m + 1))


AM = {m: A(m) for m in range(1, M_MAX + 1)}
for m in range(1, M_MAX + 1):
    check(AM[m] % 2 == 1, "A_m odd")
    check(AM[m] % 3 == 1, "A_m = 1 mod 3")
    order = 3 ** (m - 1)
    check(pow(4, order, 3 ** m) == 1, "4^(3^(m-1)) = 1 mod 3^m")
    if m >= 2:
        check(pow(4, order // 3, 3 ** m) != 1, "order of 4 mod 3^m exactly 3^(m-1)")

# exact head identity H^S_k = 2^(k-3^m) A_m / 3^m for 3^m <= k < 3^(m+1)
for m in range(1, 5):
    for k in (3 ** m, 3 ** m + 1, 2 * 3 ** m, 3 ** (m + 1) - 1):
        direct = sum(Fraction(2 ** (k - 3 ** i), 3 ** i) for i in range(1, m + 1))
        check(direct == Fraction(2 ** (k - 3 ** m) * AM[m], 3 ** m), "split S head identity")

out("")
out("[1] Cleared Stoneham windows: S_n = sigma_n + tau_n, sigma_n = {2^(2n-3^m) A_m / 3^m}")
win_rows = []
for m in range(2, M_MAX + 1):
    q = 3 ** m
    P = 3 ** (m - 1)
    n_lo = (q + 1) // 2
    n_end = (3 ** (m + 1) - 1) // 2          # need n + L <= n_end
    # full-period grid property on the first period
    cs = [(pow(2, 2 * n - q, q) * AM[m]) % q for n in range(n_lo, n_lo + P)]
    check(sorted(cs) == list(range(2, q, 3)), "full period of sigma = grid (3j+2)/3^m")
    # S's certified L-blocks equal sigma's blocks throughout the cleared window
    Lmax = 0
    while 4 ** (Lmax + 1) <= P:
        Lmax += 1
    tested = 0
    for L in range(1, max(Lmax, 1) + 3):
        for n in range(n_lo, n_end - L + 1):
            c = (pow(2, 2 * n - q, q) * AM[m]) % q
            check(block(DS, n, L) == (4 ** L * c) // q, "S block = sigma block")
            tested += 1
    win_rows.append((m, P, n_lo, n_end, Lmax, tested))
    out("  m={}: P=3^(m-1)={}, cleared n in [{}, {}], Lmax={}, block identities checked={}".format(
        m, P, n_lo, n_end, Lmax, tested))


# ---------------------------------------------------------------------------
# 2. Theorem D (window counting transfer) on the actual decomposition.
# ---------------------------------------------------------------------------

def window_stats(DXX, DRR, m, L, n0=None):
    q = 3 ** m
    P = 3 ** (m - 1)
    if n0 is None:
        n0 = (q + 1) // 2
    J = range(n0, n0 + P)
    bS = [block(DS, n, L) for n in J]
    bX = [block(DXX, n, L) for n in J]
    bR = [block(DRR, n, L) for n in J]
    for i in range(P):
        delta = (bX[i] - bR[i] - bS[i]) % (4 ** L)
        check(delta in (0, 1), "borrow identity S = X - R - beta")
    return bS, bX, bR


def thresh(L):
    """least integer >= 4^L / (2*3^L)"""
    return -((-(4 ** L)) // (2 * 3 ** L))


out("")
out("[2] Theorem D on the actual R = ln 2 - S over the first full period J of each window")
out("    (threshold: R needs < 4^L/(2*3^L) distinct L-blocks on J to force a zero)")
for m in range(3, M_MAX + 1):
    P = 3 ** (m - 1)
    Lmax = 0
    while 4 ** (Lmax + 1) <= P:
        Lmax += 1
    parts = []
    for L in range(1, Lmax + 1):
        bS, bX, bR = window_stats(DX, DR, m, L)
        cS, cX, cR = len(set(bS)), len(set(bX)), len(set(bR))
        check(cS == 4 ** L, "S has all 4^L blocks on a full period")
        counts = [0] * (4 ** L)
        for v in bS:
            counts[v] += 1
        check(min(counts) >= P // 4 ** L and max(counts) <= -((-P) // 4 ** L),
              "S block counts are floor/ceil of P/4^L")
        check(4 ** L <= 2 * cX * cR, "4^L <= 2 |B_L(X)| |B_L(R)|")
        check(cR >= thresh(L), "finite measurement: R not below threshold")
        parts.append("L={}: |B(R)|={} |B(ln2)|={} thr={}".format(L, cR, cX, thresh(L)))
    n0 = (3 ** m + 1) // 2
    zeros = sum(1 for n in range(n0, n0 + P) if DX[n] == 0)
    out("  m={} P={}: {}; ln2 zeros on J: {}".format(m, P, "; ".join(parts), zeros))

# longest constant base-4 run of R inside each cleared window versus P_m + 2
out("  longest constant run of R in the cleared window vs required P+2:")
for m in range(3, M_MAX + 1):
    n_lo = (3 ** m + 1) // 2
    n_end = (3 ** (m + 1) - 1) // 2
    best = 1
    cur = 1
    for i in range(n_lo + 1, n_end + 1):
        if DR[i] == DR[i - 1]:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 1
    check(best < 3 ** (m - 1) + 2, "finite measurement: no window-length run in R")
    out("    m={}: longest run {} < {}".format(m, best, 3 ** (m - 1) + 2))


# ---------------------------------------------------------------------------
# 3. Two-component countermodels R' = y - S with base-4 zero-avoiding y.
# ---------------------------------------------------------------------------

out("")
out("[3] Countermodels y = S + R' with y avoiding base-4 digit 0")
J0 = 20
B0 = L2_LO >> (PB - 2 * J0)
check(B0 == (L2_HI >> (PB - 2 * J0)), "prefix of ln 2 certified")
Y_RATIONAL = [
    ("2/5=0.(12)", Fraction(2, 5)),
    ("3/7=0.(123)", Fraction(3, 7)),
    ("13/15=0.(31)", Fraction(13, 15)),
    ("y_J=(floor(4^20 ln2)+2/5)/4^20", (Fraction(B0) + Fraction(2, 5)) / 4 ** J0),
]
for name, y in Y_RATIONAL:
    y_lo, y_hi = rational_enclosure(y, PB)
    Dy = base4_digits(y_lo, y_hi, PB, N4)
    start = J0 if name.startswith("y_J") else 0
    if name.startswith("y_J"):
        check(Dy[:J0] == DX[:J0], "y_J agrees with ln 2 on the first 20 digits")
    check(all(d != 0 for d in Dy[start:]), "y avoids digit 0")
    Rp_lo, Rp_hi = y_lo - S_HI, y_hi - S_LO
    DRp = base4_digits(Rp_lo, Rp_hi, PB, N4)
    rows = []
    for m in range(3, M_MAX + 1):
        P = 3 ** (m - 1)
        L = 0
        while 4 ** (L + 1) <= P:
            L += 1
        if (3 ** m + 1) // 2 < start:
            continue                      # window meets the copied prefix of ln 2
        bS, bY, bRp = window_stats(Dy, DRp, m, L)
        cY, cRp = len(set(bY)), len(set(bRp))
        check(4 ** L <= 2 * cY * cRp, "counting inequality on countermodel")
        check(cY <= 3 ** L, "avoider has at most 3^L blocks")
        check(cRp >= thresh(L), "Theorem D forces many R' blocks")
        rows.append("m{}:L{}:{}".format(m, L, cRp))
    # base-4 digit frequencies of R' on the certified prefix (finite measurement)
    freq = [sum(1 for d in DRp[J0:] if d == e) for e in range(4)]
    out("  {}: |B_L(R')| on J = {}; digit counts of R' (n>={}) = {}".format(
        name, ", ".join(rows), J0, freq))


# ---------------------------------------------------------------------------
# 4. Theorem C (sharpness of log(4/3)): block-coded avoiders.
# ---------------------------------------------------------------------------

out("")
out("[4] Block-coded avoiders: covering sets D_L with Y_L - D_L = [0,4^L)")
LN4_UP = Fraction(2 * L2_HI, 1 << PB)       # rational upper bound for ln 4
COVERS = {}
for L in range(1, 6):
    Y = []
    for v in range(4 ** L):
        w, ok = v, True
        for _ in range(L):
            if w % 4 == 0:
                ok = False
                break
            w //= 4
        if ok:
            Y.append(v)
    check(len(Y) == 3 ** L, "|Y_L| = 3^L")
    Yset = set(Y)
    uncovered = set(range(4 ** L))
    D = []
    cands = sorted(range(-(4 ** L) + 1, 4 ** L), key=lambda d: (abs(d), d))
    while uncovered:
        best_d, best_c = None, -1
        for d in cands:
            c = 0
            for yv in Y:
                if (yv - d) in uncovered:
                    c += 1
            if c > best_c:
                best_d, best_c = d, c
        D.append(best_d)
        for yv in Y:
            uncovered.discard(yv - best_d)
    # verify covering and the counting bounds
    for s in range(4 ** L):
        check(any((s + d) in Yset for d in D), "D_L covers")
    check(len(D) * 3 ** L >= 4 ** L, "|D_L| >= (4/3)^L")
    bound = (2 * L * LN4_UP * Fraction(4 ** L, 3 ** L)).numerator // \
        (2 * L * LN4_UP * Fraction(4 ** L, 3 ** L)).denominator + 1
    check(len(D) <= bound, "greedy |D_L| <= 2 L ln4 (4/3)^L + 1")
    COVERS[L] = (Y, Yset, sorted(D))
    out("  L={}: |D_L|={} (lower bound (4/3)^L = {}/{}, probabilistic bound {})".format(
        L, len(D), 4 ** L, 3 ** L, bound))

# build the L = 3 block-coded avoider from S's certified digits and test it
L = 3
Y, Yset, D = COVERS[L]
nb = (N4 - 64) // L
ydig = []
dvals = []
for b in range(nb):
    s = block(DS, L * b, L)
    d = next(dd for dd in D if (s + dd) in Yset)
    v = s + d
    dvals.append(d)
    ydig.extend([(v // 4 ** (L - 1 - i)) % 4 for i in range(L)])
check(all(d in (1, 2, 3) for d in ydig), "block-coded y avoids 0")
check(set(dvals) <= set(D), "aligned symbols of R' lie in D_L")
ny = len(ydig)
yprefix = 0
for dgt in ydig:
    yprefix = 4 * yprefix + dgt
# y in [yprefix + 4^-ny/3, yprefix + 4^-ny] * 4^-ny  (later digits in {1,2,3})
sh = PB - 2 * ny
yc_lo = (yprefix << sh) + ((1 << sh) // 3)
yc_hi = (yprefix << sh) + (1 << sh)
DRc = base4_digits(yc_lo - S_HI, yc_hi - S_LO, PB, ny - 8)
# finite identity: y - S = sum_b d_b 4^(-L(b+1)) on the prefix
lhs = yprefix - block(DS, 0, ny)
rhs = 0
for d in dvals:
    rhs = 4 ** L * rhs + d
check(lhs == rhs, "y - S = sum d_b 4^(-L(b+1)) on the prefix")
for m in range(3, M_MAX):
    P = 3 ** (m - 1)
    LL = 0
    while 4 ** (LL + 1) <= P:
        LL += 1
    if (3 ** m + 1) // 2 + P + LL > ny - 8:
        continue
    bS, bY, bRc = window_stats(ydig, DRc, m, LL)
    check(len(set(bRc)) >= thresh(LL), "Theorem D on block-coded countermodel")
out("  L=3 block-coded avoider: {} digits, no zero; aligned R' symbols used: {} of |D_3|={}".format(
    ny, len(set(dvals)), len(D)))


# ---------------------------------------------------------------------------
# 5. Degree-4 single-digit Fourier minorant (Proposition F), Sturm certificate.
# ---------------------------------------------------------------------------

def pdiv(a, b):
    a = a[:]
    qd = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(x != 0 for x in a):
        coef = a[-1] / b[-1]
        k = len(a) - len(b)
        qd[k] = coef
        for i in range(len(b)):
            a[i + k] -= coef * b[i]
        while a and a[-1] == 0:
            a.pop()
    return qd, a


def peval(p, x):
    v = Fraction(0)
    for c in reversed(p):
        v = v * x + c
    return v


def sturm_roots(p, lo, hi):
    """number of distinct real roots of p in (lo, hi]"""
    seq = [p[:], [i * p[i] for i in range(1, len(p))]]
    while len(seq[-1]) > 1 or (len(seq[-1]) == 1 and seq[-1][0] != 0):
        _, r = pdiv(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])

    def changes(x):
        vals = [peval(s, x) for s in seq]
        vals = [v for v in vals if v != 0]
        return sum(1 for i in range(len(vals) - 1) if (vals[i] > 0) != (vals[i + 1] > 0))
    return changes(lo) - changes(hi)


out("")
out("[5] Degree-4 cosine minorant of the base-4 digit-0 indicator")
cpoly = [Fraction(-3297, 40000), Fraction(-432011, 10 ** 6), Fraction(-174787, 500000),
         Fraction(932011, 10 ** 6), Fraction(931989, 10 ** 6)]
acut = Fraction(7072, 10000)
check(acut * acut > Fraction(1, 2), "a > sqrt(2)/2")
check(peval(cpoly, Fraction(-1)) < 0 and peval(cpoly, acut) < 0, "p < 0 at -1 and a")
check(sturm_roots(cpoly, Fraction(-1), acut) == 0, "p has no root in (-1, a]")
pm1 = cpoly[:]
pm1[0] -= 1
check(peval(pm1, acut) < 0 and peval(pm1, Fraction(1)) < 0, "p - 1 < 0 at a and 1")
check(sturm_roots(pm1, acut, Fraction(1)) == 0, "p - 1 has no root in (a, 1]")
c0 = cpoly[0] + cpoly[2] / 2 + Fraction(3, 8) * cpoly[4]
a1 = cpoly[1] + Fraction(3, 4) * cpoly[3]
a2 = cpoly[2] / 2 + cpoly[4] / 2
a3 = cpoly[3] / 4
a4 = cpoly[4] / 8
# Chebyshev identity p(u) = c0 + a1 T1 + a2 T2 + a3 T3 + a4 T4
T = [[1], [0, 1], [-1, 0, 2], [0, -3, 0, 4], [1, 0, -8, 0, 8]]
recon = [Fraction(0)] * 5
for coef, Tk in zip([c0, a1, a2, a3, a4], T):
    for i, t in enumerate(Tk):
        recon[i] += coef * t
check(recon == cpoly, "Chebyshev expansion of p")
Bsum = abs(a1) + abs(a2) + abs(a3) + abs(a4)
check(c0 == Fraction(738271, 8000000), "mean c0")
out("  p(u) coefficients (u^0..u^4): {}".format(", ".join(str(c) for c in cpoly)))
out("  mean c0 = {} ; a_1..a_4 = {}, {}, {}, {}".format(c0, a1, a2, a3, a4))
out("  sum |a_h| = {} ; threshold c0/sum|a_h| = {} (> 1/10: {})".format(
    Bsum, c0 / Bsum, c0 / Bsum > Fraction(1, 10)))
check(c0 / Bsum > Fraction(1, 10), "Fourier threshold exceeds 1/10")
# refined h = 1,4 merge: |a1 e(-1/8) - a4|^2 = a1^2 + a4^2 - sqrt2 a1 a4 <= with sqrt2 >= 14142/10000
merge_sq_up = a1 * a1 + a4 * a4 - Fraction(14142, 10000) * a1 * a4
check(merge_sq_up < Fraction(41, 1000), "|a1 e(-1/8) - a4|^2 < 0.041")
Bref = Fraction(2025, 10000) + abs(a2) + abs(a3)
check(Fraction(2025, 10000) ** 2 > merge_sq_up, "merged coefficient < 0.2025")
out("  merged h=1,4 coefficient < 0.2025; refined threshold c0/(0.2025+|a2|+|a3|) = {} (> 1/8: {})".format(
    c0 / Bref, c0 / Bref > Fraction(1, 8)))
check(c0 / Bref > Fraction(1, 8), "refined Fourier threshold exceeds 1/8")


# ---------------------------------------------------------------------------
# 6. Irrationality status of R: finite denominator certificate and the
#    restricted-exponent obstruction.
# ---------------------------------------------------------------------------

def simplest_in(l, h):
    terms = []
    while True:
        c = -((-l.numerator) // l.denominator)
        if c <= h:
            terms.append(c)
            break
        a = l.numerator // l.denominator
        terms.append(a)
        l, h = 1 / (h - a), 1 / (l - a)
    val = Fraction(terms[-1])
    for a in reversed(terms[:-1]):
        val = a + 1 / val
    return val


out("")
out("[6] Irrationality status of R = ln 2 - alpha_{2,3}")
CB = 4000
r_lo = Fraction(R_LO >> (PB - CB), 1 << CB)
r_hi = Fraction((R_HI >> (PB - CB)) + 1, 1 << CB)
best = simplest_in(r_lo, r_hi)
check(r_lo <= best <= r_hi, "simplest fraction lies in the enclosure")
qbits = best.denominator.bit_length()
check(qbits >= 1990, "R is not a/b with b < 2^1989")
out("  least-denominator rational in a width-2^-{} enclosure of R has a {}-bit denominator".format(
    CB - 1, qbits))
out("  => R != a/b for every b < 2^{} (Finite certificate)".format(qbits - 1))
# exact size of frac(3^j 2^(3^j) S) = sum_{i>j} 3^(j-i) 2^(3^j-3^i)
for j in range(1, 5):
    n = 3 ** j
    head = sum(Fraction(2 ** n, 3 ** (i - j) * 2 ** (3 ** i)) for i in range(j + 1, j + 3))
    tail_up = Fraction(2 ** n, 3 ** 2 * 2 ** (3 ** (j + 2))) * 2
    low = Fraction(1, 3 * 2 ** (2 * n))
    check(head > low, "frac(3^j 2^(3^j) S) > 2^(-2n)/3")
    check(head + tail_up < low * (1 + Fraction(1, 2 ** (4 * n))), "frac < (1+2^-4n) 2^(-2n)/3")
out("  checked: 2^(-2n)/3 < ||3^j 2^n S|| < (1+2^(-4n)) 2^(-2n)/3 for n = 3^j, j = 1..4")


# ---------------------------------------------------------------------------
# 7. Split residue form of the open target and R-head arithmetic.
# ---------------------------------------------------------------------------

out("")
out("[7] Split Taylor residue r_n = {H^R_2n + 2^(2n-3^m) A_m / 3^m}")
is3pow = set(3 ** i for i in range(1, 12))
HR = [Fraction(0)]
HT = [Fraction(0)]
for k in range(1, 251):
    HR.append(2 * HR[-1] + (Fraction(0) if k in is3pow else Fraction(1, k)))
    HT.append(2 * HT[-1] + Fraction(1, k))


def lcm_list(ks):
    v = 1
    for k in ks:
        g = v
        a, b = v, k
        while b:
            a, b = b, a % b
        v = v * k // a
    return v


for k in range(1, 251):
    Dp = lcm_list([j for j in range(1, k + 1) if j not in is3pow])
    check((HR[k] * Dp).denominator == 1, "H^R_k in D'_k^-1 Z")
    if k >= 7:
        check(3 * Dp >= 2 ** k, "D'_k >= 2^k/3 (k>=7)")
hits = 0
for n in range(6, 121):
    k = 2 * n
    m = 0
    while 3 ** (m + 1) <= k:
        m += 1
    split = HR[k] + Fraction(2 ** (k - 3 ** m) * AM[m], 3 ** m)
    check(split == HT[k], "R_2n = H^R_2n + H^S_2n")
    fr = split - (split.numerator // split.denominator)
    if Fraction(1, 32) <= fr < Fraction(1, 4):
        hits += 1
        # Phase 47: r_n <= 1/4 at n >= 6 gives 0 < y_n < 1/3, i.e. a zero within
        # the next few base-4 digits of ln 2 (finite lookahead check)
        check(any(DX[i] == 0 for i in range(n, n + 6)), "residue hit has nearby zero")
out("  6 <= n <= 120: split residue in [1/32,1/4) at {} values of n (each followed by a zero)".format(hits))


# ---------------------------------------------------------------------------
# 8. Box versus strip on the certified prefix; bias criterion inequality.
# ---------------------------------------------------------------------------

out("")
out("[8] Box {S_n in [1/16,3/16], ||R_n||<1/32} versus base-4 digit 0 of ln 2")
box = 0
zeros = 0
for n in range(N4 - 8):
    cS = block(DS, n, 4)              # 8-bit cell of S_n
    cR = block(DR, n, 4)
    inbox = (16 <= cS <= 47) and (cR <= 7 or cR >= 248)
    if DX[n] == 0:
        zeros += 1
    if inbox:
        box += 1
        check(DX[n] == 0, "box visit forces digit 0")
out("  n < {}: digit-0 positions of ln 2 = {}, box visits = {} (all are zeros)".format(N4 - 8, zeros, box))
# eta = 1/20: H2(eta) + eta ln 3 < ln(4/3)  <=>  60 * 20^19 * 3^20 < 4^20 * 19^19
check(60 * 20 ** 19 * 3 ** 20 < 4 ** 20 * 19 ** 19, "bias threshold at eta = 1/20")
out("  bias criterion: a limit frequency >= 19/20 for R-digit 1 or 2 gives entropy < log(4/3) (checked)")

out("")
out("ALL CHECKS PASSED: {} checks".format(CHECKS[0]))
