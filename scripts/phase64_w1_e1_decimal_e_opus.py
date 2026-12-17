#!/usr/bin/env python3
"""Phase 64 W1-E1 (Opus): independent exact replay of Appendix A1-A4 for q_n = 9*10^n.

Second implementation, written from scratch. Exact integers and Fractions only:
no floating point, no `assert` (all checks raise RuntimeError, so `python -O`
cannot disable them). Standard library only.

Evidence scope: every check below is a *finite certificate* or a finite
measurement. The infinite statements (lattice lemma, 2-adic hand cases,
reciprocity) are proved on paper or in Lean; this script only checks the finite
assertions they rely on and recomputes the sieve independently.

Run:  python -I -B scripts/phase64_w1_e1_decimal_e_opus.py
      python -I -B -O scripts/phase64_w1_e1_decimal_e_opus.py   (identical stdout)
"""

from fractions import Fraction
from math import factorial, gcd
import sys


def check(cond, msg):
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)


def v2(x):
    check(x != 0, "v2 of zero")
    x = abs(x)
    return (x & -x).bit_length() - 1


def jacobi(a, n):
    check(n > 0 and n % 2 == 1, "jacobi modulus")
    a %= n
    res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


OUT = []


def neg1(k):
    """(-1)^k as an exact int for every integer k (Python's ** gives a float for k<0)."""
    return 1 if k % 2 == 0 else -1


def dec(fr):
    """Exact truncation of a nonnegative Fraction to three decimals."""
    t = (fr * 1000).numerator // (fr * 1000).denominator
    return "%d.%03d" % (t // 1000, t % 1000)


def out(s=""):
    OUT.append(s)


# ---------------------------------------------------------------- Pade columns
KMAX = 400
D = {0: 1, 1: 1}
E = {0: 1, 1: 3}
for i in range(1, KMAX + 3):
    D[i + 1] = (4 * i + 2) * D[i] + D[i - 1]
    E[i + 1] = (4 * i + 2) * E[i] + E[i - 1]
# backwards recurrence D_{i-1} = D_{i+1} - (4i+2) D_i
for i in range(0, -KMAX - 2, -1):
    D[i - 1] = D[i + 1] - (4 * i + 2) * D[i]
check(D[-1] == -1, "D_{-1} = -1")
for j in range(0, KMAX):
    check(D[-j - 1] == -D[j], "reflection D_{-j-1} = -D_j at j=%d" % j)

for k in range(0, KMAX):
    check(E[k + 1] * D[k] - E[k] * D[k + 1] == 2 * neg1(k), "determinant")
    check(D[k] % 2 == 1 and D[k] % 3 != 0 and D[k] % 5 != 0, "D_k unit mod 2,3,5")
    check(gcd(D[k], E[k]) == 1, "gcd(D,E)=1")
check([D[k] % 3 for k in range(6)] == [1, 1, 1, 2, 2, 2], "mod-3 block")
check([D[k] % 5 for k in range(10)] == [1, 1, 2, 1, 1, 4, 4, 3, 4, 4], "mod-5 block")
out("[A1] D_k, E_k through k=%d; det = 2(-1)^k; D_k odd, units mod 3 and 5; blocks ok" % KMAX)


# interpolation identity (-1)^k D_k = sum_l (-1)^l / l! prod_{j=-l+1}^{l} (k+j)
def interp(k):
    tot = Fraction(0)
    for l in range(abs(k) + 3):
        prod = 1
        for j in range(-l + 1, l + 1):
            prod *= k + j
        check(prod % factorial(l) == 0, "l! divides product")
        tot += Fraction(neg1(l) * prod, factorial(l))
    return tot


for k in range(-60, 121):
    check(interp(k) == neg1(k) * D[k], "interpolation identity at k=%d" % k)
cong = 0
for k in range(-80, 200):
    for h in range(1, 160):
        check((D[k + h] - neg1(h) * D[k]) % h == 0, "D_{k+h} = (-1)^h D_k mod h")
        cong += 1
out("[A3] interpolation identity exact for -60<=k<=120 (incl. reflection k=-1); "
    "congruence D_(k+h) = (-1)^h D_k mod h on %d instances" % cong)

# ------------------------------------------------- exact enclosure of e
NT = 320
S = sum(Fraction(1, factorial(i)) for i in range(NT + 1))
E_LO, E_HI = S, S + Fraction(2, factorial(NT + 1))

for k in range(0, 40):
    lo = abs(D[k] * E_LO - E[k])
    hi = abs(D[k] * E_HI - E[k])
    check(max(lo, hi) < Fraction(2, D[k + 1]), "|D_k e - E_k| < 2/D_(k+1) at %d" % k)
    sgn_lo = D[k] * E_LO - E[k]
    sgn_hi = D[k] * E_HI - E[k]
    check((sgn_lo > 0) == (sgn_hi > 0) and ((sgn_lo > 0) == (k % 2 == 0)), "error sign (-1)^k")
out("[A1] Pade error |D_k e - E_k| < 2/D_(k+1) and sign (-1)^k certified for k<40")


def nearest(q):
    lo, hi = q * E_LO, q * E_HI
    p = (2 * lo.numerator + lo.denominator) // (2 * lo.denominator)  # round lo
    check(abs(lo - p) < Fraction(1, 2) and abs(hi - p) < Fraction(1, 2), "nearest unique")
    return p


# --------------------------------------------- A1 lattice replay on actual q
NMAX = 60
min_q = None
lattice_rows = []
for n in range(1, NMAX + 1):
    q = 9 * 10 ** n
    p = nearest(q)
    # Y = q(qe - p) enclosure
    ylo, yhi = q * (q * E_LO - p), q * (q * E_HI - p)
    absY_lo = min(abs(ylo), abs(yhi)) if (ylo > 0) == (yhi > 0) else Fraction(0)
    if min_q is None or absY_lo < min_q[0]:
        min_q = (absY_lo, n)
    # nonvanishing hnz for i >= 2: coincidence would force D_i | q
    for i in range(2, 60):
        check(E[i] * q - D[i] * p != 0, "hnz")
    # Lean index kL with D(kL+1)/4 <= q <= 4U D(kL+1); here k = kL+1
    U = abs(yhi) + 1
    for kL in range(1, 60):
        a = -neg1(kL) * (E[kL] * q - D[kL] * p)
        b = neg1(kL) * (E[kL + 1] * q - D[kL + 1] * p)
        check(2 * q == a * D[kL + 1] + b * D[kL], "2q = a D_(k) + h D_(k-1) identity")
        check((a - b) % 2 == 0, "equal parity of coordinates")
        if Fraction(D[kL + 1], 4) <= q <= 4 * U * D[kL + 1]:
            lattice_rows.append((n, kL + 1, a, b))
out("[A1] coordinate identity 2q = a D_k + h D_(k-1) and equal parity hold for all"
    " 1<=n<=%d and all Lean indices 1..59 (algebraic, from det = 2(-1)^k)" % NMAX)
out("[finite measurement] min_{1<=n<=%d} q_n||q_n e|| >= %s (at n=%d); "
    "this says nothing about the liminf" % (NMAX, dec(min_q[0]), min_q[1]))

# ---------------------------------------------------------- A2 hand cases (finite part)
HK = 3000
Dm = [1, 1]
MOD = 1 << 128
for i in range(1, HK + 2):
    Dm.append(((4 * i + 2) * Dm[i] + Dm[i - 1]) % MOD)


def vform(a, h, k):
    x = (a * Dm[k] + h * Dm[k - 1]) % MOD
    if x == 0:
        return None
    return v2(x)


for k in range(2, HK):
    for s in (1, -1):
        vv = vform(1, s, k)
        check(vv is not None and 2 ** vv <= 8 * k * k, "2^v2(D_k +- D_(k-1)) <= 8k^2 at k=%d" % k)
    if k % 2 == 0:
        if k != 2:
            check(vform(1, -7, k) == 2 + v2(k - 2), "v2(D_k-7D_(k-1)) = 2+v2(k-2)")
        check(vform(7, -1, k) == 2 + v2(k + 2), "v2(7D_k-D_(k-1)) = 2+v2(k+2)")
        check(vform(1, 7, k) == 1 and vform(7, 1, k) == 1, "even k plus-7 forms v2 = 1")
    else:
        check(vform(1, 7, k) == 3 and vform(7, 1, k) == 3, "odd k plus-7 forms v2 = 3")
        check(vform(1, -7, k) == 1 and vform(7, -1, k) == 1, "odd k minus-7 forms v2 = 1")
        # ratio R = D_k/D_(k-1) = 1 mod 16 on odd k  <=>  D_k = D_(k-1) mod 16
        check((Dm[k] - Dm[k - 1]) % 16 == 0, "odd-k ratio = 1 mod 16")
    if k % 2 == 0:
        check((Dm[k] + Dm[k - 1]) % 8 == 0, "even-k ratio = -1 mod 8")
check(D[2] - 7 * D[1] == 0, "exact root k=2")
out("[A2] hand-case valuations replayed for 2<=k<%d (finite check of the Lean-proved formulas):"
    " 2^v2(D_k+-D_(k-1)) <= 8k^2; even k: v2(D_k-7D_(k-1))=2+v2(k-2), v2(7D_k-D_(k-1))=2+v2(k+2),"
    " plus forms v2=1; odd k: plus forms v2=3, minus forms v2=1; D_2-7D_1=0 only at k=2" % HK)


# ---------------------------------------------------------------- A2 the sieve
def period_check(m):
    x0, x1 = 1, 1  # D_0, D_1 mod m
    seq = [1 % m, 1 % m]
    for i in range(1, 2 * m + 1):
        x0, x1 = x1, ((4 * i + 2) * x1 + x0) % m
        seq.append(x1)
    # seq[j] = D_j mod m for j = 0..2m+1
    check(seq[2 * m] == 1 % m and seq[2 * m + 1] == 1 % m, "period 2m closes for m=%d" % m)
    check(((4 * (2 * m + 1) + 2) - (4 * 1 + 2)) % m == 0, "coefficient period")
    for j in range(2 * m + 2):
        check(seq[j] == D[j] % m if j in D else True, "mod-m table vs exact D")
    return seq[: 2 * m + 1]  # indices 0..2m; index -1 handled via 2m-1


def form_values(seq, m, a, h, par):
    """{a D_k + h D_(k-1) mod m : k = par mod 2}, one full period k in [1, 2m]."""
    vals = set()
    for k in range(1, 2 * m + 1):
        if k % 2 == par:
            vals.add((a * seq[k % (2 * m)] + h * seq[(k - 1) % (2 * m)]) % m)
    return vals


def form_classes(seq, m, a, h, par, targets):
    return sorted(k for k in range(2 * m) if k % 2 == par and
                  (a * seq[k] + h * seq[(k - 1) % (2 * m)]) % m in targets)


pairs = [(a, s * hh) for a in range(1, 257) for hh in range(1, 257 // a + 1)
         if a * hh <= 256 for s in (1, -1)]
check(len(set(pairs)) == len(pairs), "pairs distinct")
hand = set()
for g in range(1, 17):
    for s in (1, -1):
        if g * g <= 256:
            hand.add((g, s * g))
        if 7 * g * g <= 256:
            hand.add((g, s * 7 * g))
            hand.add((7 * g, s * g))
hand &= set(pairs)
mixed = sum(1 for (a, h) in pairs if (a - h) % 2)
out("[A2] signed pairs a>0, h!=0, |ah|<=256: %d (mixed parity %d, equal parity %d)"
    % (len(pairs), mixed, len(pairs) - mixed))
out("[A2] pairs covered by the two hand cases (primitive |a'h'| in {1,7}): %d" % len(hand))

LOCAL = {27: {18}, 25: {0}, 256: {0}}
SEQ = {m: period_check(m) for m in LOCAL}
rows = []
rows_with_hand = 0
for (a, h) in pairs:
    for par in (0, 1):
        ok = all(form_values(SEQ[m], m, a, h, par) & tg for m, tg in LOCAL.items())
        if ok:
            if (a, h) in hand:
                rows_with_hand += 1
            else:
                rows.append((a, h, par))
out("[A2] local tests mod 27 (target 18), 25 (target 0), 256 (target 0), both parities:"
    " %d non-hand rows survive (%d further hand-case rows also survive locally)"
    % (len(rows), rows_with_hand))

L = 55440
check(L == 2 ** 4 * 3 ** 2 * 5 * 7 * 11, "55440 factorisation")
primes = [p for p in range(7, 1801) if is_prime(p) and L % (p - 1) == 0]
for p in primes:
    check(pow(10, L, p) == 1, "ord_p(10) | 55440")
    SEQ[p] = period_check(p)
out("[A2] primes 7<=p<=1800 with (p-1)|55440: %d -> %s" % (len(primes), primes))

survivors = []
depth = []
for (a, h, par) in rows:
    alive = list(range(L))
    used = 0
    for p in primes:
        vals = form_values(SEQ[p], p, a, h, par)
        allowed = {e for e in range(p - 1) if (18 * pow(10, e, p)) % p in vals}
        alive = [n for n in alive if n % (p - 1) in allowed]
        used += 1
        if not alive:
            break
    if alive:
        survivors.append((a, h, par, alive))
    else:
        depth.append(used)
out("[A2] after the %d prime tests: %d surviving rows; killed rows need the first %d..%d primes"
    " in increasing order" % (len(primes), len(survivors), min(depth), max(depth)))

EXPECTED = {(1, 17): [0, 27720], (17, 1): [0, 27720], (2, -46): [1, 18481], (46, -2): [1, 18481]}
got = {(a, h): al for (a, h, par, al) in survivors}
check(got == EXPECTED, "survivor set equals Appendix A2 table: %r" % (got,))
check(all(par == 0 for (_, _, par, _) in survivors), "all survivors have even k")

# index classes per surviving row
CLASS = {}
for (a, h, par, alive) in survivors:
    g = 2 if a % 2 == 0 else 1
    A, H = a // g, h // g
    two_mod = 256 // g
    t27 = 18 // g  # 18 or 9 mod 27
    seq256 = period_check(two_mod) if two_mod not in SEQ else SEQ[two_mod]
    k2 = form_classes(seq256, two_mod, A, H, 0, {0})
    k27 = form_classes(SEQ[27], 27, A, H, 0, {t27 % 27})
    k25 = form_classes(SEQ[25], 25, A, H, 0, {0})
    n_par = {n % 2 for n in alive}
    k11 = form_classes(SEQ[11], 11, A, H, 0, {(18 // g) * pow(10, n, 11) % 11 for n in alive})
    c32 = sorted({k % 32 for k in k2})
    c27 = sorted({k % 27 for k in k27})
    c5 = sorted({k % 5 for k in k25})
    c11 = sorted({k % 11 for k in k11})
    CLASS[(a, h)] = (A, H, c32, c27, c5, c11, n_par)
    out("[A2] row (%d,%d) -> (%d,%d)*%d: n mod 55440 in %s; k mod 32 %s, k mod 27 %s, k mod 5 %s,"
        " k mod 11 %s; n parity %s" % (a, h, A, H, g, alive, c32, c27, c5, c11, sorted(n_par)))
check(CLASS[(1, 17)][2:5] == ([12], [10, 26], [3]), "row (1,17) classes")
check(CLASS[(17, 1)][2:5] == ([20], [19, 26], [2]), "row (17,1) classes")
check(CLASS[(2, -46)][2:5] == ([22], [3], [3]), "row (2,-46) classes")
check(CLASS[(46, -2)][2:5] == ([10], [24], [2]), "row (46,-2) classes")
check(CLASS[(2, -46)][6] == {1} and CLASS[(46, -2)][6] == {1}, "last rows force odd n")
check(CLASS[(46, -2)][5] == [0, 3, 8], "row (46,-2) k mod 11 in {0,3,8}")
check(CLASS[(1, 17)][6] == {0} and CLASS[(17, 1)][6] == {0}, "first rows force even n")

# ------------------------------------------------------- A3 Jacobi exclusions
# (row, anchor r, s) : F(k) = s*10^n with F the (divided) form
JROWS = [((1, 17), 1, 18), ((17, 1), 0, 18), ((2, -46), 2, 9), ((46, -2), 1, 9)]


def strip30(x):
    for p in (2, 3, 5):
        while x % p == 0:
            x //= p
    return x


for (key, r, s) in JROWS:
    A, H, c32, c27, c5, c11, n_par = CLASS[key]
    F = lambda k: A * D[k] + H * D[k - 1]
    G0 = F(r)
    # interpolation for this form, all k up to 300
    for k in range(r + 1, 300):
        check((F(k) - neg1(k - r) * G0) % (k - r) == 0, "form interpolation")
    # finite sweep over k in the forced classes (also mod 11 for the last row)
    cnt = 0
    wres = set()
    use11 = key == (46, -2)
    for k in range(r + 1, 2 * 10 ** 5):
        if k % 2 or k % 32 not in c32 or k % 27 not in c27 or k % 5 not in c5:
            continue
        if use11 and k % 11 not in c11:
            continue
        G = neg1(k - r) * G0
        w = strip30(k - r)
        check(w > 1 and gcd(G, w) == 1, "w > 1 and coprime to G")
        left = jacobi(G, w)
        for npar in n_par:
            right = jacobi(s, w) * jacobi(10, w) ** npar
            check(left != right, "Jacobi contradiction at k=%d, row %r" % (k, key))
        wres.add((w % 8, w % 5, w % 11 if use11 else None))
        cnt += 1
    out("[A3] row %r: anchor r=%d, F(r)=%d, G=(-1)^(k-r)F(r); %d indices k<2e5 in forced classes, all"
        " give (G/w) != (s 10^n/w); w residues (mod 8, mod 5%s) = %s"
        % (key, r, G0, cnt, ", mod 11" if use11 else "", sorted(wres)))

# symbolic residue-class proof: Jacobi values as functions of w mod 8, 5, 11
def sym2(w):
    return 1 if w % 8 in (1, 7) else -1


def symm1(w):
    return 1 if w % 4 == 1 else -1


def leg(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)


for w8 in (1, 3, 5, 7):
    for w5 in (1, 2, 3, 4):
        for w11 in range(1, 11):
            # reciprocity: (5/w)=(w/5); (11/w)=(w/11)*(-1)^((w-1)/2)
            s5 = leg(w5, 5)
            s11 = leg(w11, 11) * (1 if w8 % 4 == 1 else -1)
            s10 = sym2(w8) * s5
            if w8 == 3 and w5 in (2, 3):  # row (1,17)
                check(s10 == 1 and symm1(w8) == -1, "row1 symbolic")
            if w8 == 5 and w5 == 3:  # row (17,1): (16/w)=1 vs (18/w)(10/w)^n
                check(sym2(w8) == -1 and s10 == 1, "row2 symbolic")
            if w8 == 5 and w5 == 4:  # row (1,-23): (-16/w)=(-1/w)=1, n odd
                check(symm1(w8) == 1 and s10 == -1, "row3 symbolic")
            if w8 == 1 and w5 == 1 and w11 in (10, 2, 7):  # row (23,-1)
                check(symm1(w8) * sym2(w8) * s11 == -1 and s10 == 1, "row4 symbolic")
# cross-check the reciprocity shortcuts against the direct algorithm
for w in range(3, 20001, 2):
    if gcd(w, 330) == 1:
        check(jacobi(5, w) == leg(w, 5), "(5/w)=(w/5)")
        check(jacobi(11, w) == leg(w, 11) * symm1(w), "(11/w) reciprocity")
        check(jacobi(2, w) == sym2(w) and jacobi(-1, w) == symm1(w), "supplements")
out("[A3] residue-class proof of all four rows checked symbolically over w mod 8*5*11,"
    " and reciprocity shortcuts cross-checked against direct Jacobi on odd w<=20000")

# ----------------------------------------------------- translation and A4
LN2_LO = 2 * sum(Fraction(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(30))
LN125_LO = 2 * sum(Fraction(1, (2 * j + 1) * 9 ** (2 * j + 1)) for j in range(20))
LN10_LO = 3 * LN2_LO + LN125_LO
ARG_LO = Fraction(257) * E_LO * LN10_LO / 810
check(ARG_LO > Fraction(1985, 1000), "257 e ln10/810 > 1.985 (so the window constant is positive)")
check(Fraction(257, 18) > 9 and Fraction(17, 18) > Fraction(9, 10), "run thresholds")
out("[A1->window] scaledDist 10 e p = 10^p ||9*10^p e|| = q_p||q_p e||/9; floor 257/18;"
    " rigorous lower bound 257 e ln10/810 > 1.985")

# digit runs: the algebraic bound, then a finite measurement
DIG = 420
P10 = 10 ** DIG
lo_int = (E_LO * P10).numerator // (E_LO * P10).denominator
hi_int = (E_HI * P10).numerator // (E_HI * P10).denominator
check(lo_int == hi_int, "digits of e certified")
digits = str(lo_int)[1:]  # decimal places 1..DIG
const_windows = [n for n in range(1, DIG // 2 + 1) if len(set(digits[n:2 * n])) == 1]
min_scaled = None
for n in range(1, 200):
    q = 9 * 10 ** n
    p = nearest(q)
    x = 10 ** n * min(abs(q * E_LO - p), abs(q * E_HI - p))
    if min_scaled is None or x < min_scaled[0]:
        min_scaled = (x, n)
    # algebraic run bound: if places n+1..2n are all d, then 10^n||9 10^n e|| < 9
    if len(set(digits[n:2 * n])) == 1:
        d = int(digits[n])
        check(10 ** n * abs((10 ** n * E_LO) % 1 - Fraction(d, 9)) < 1, "run bound")
out("[finite measurement] decimal windows [n+1,2n] of e constant only at n in %s (n<=%d);"
    " min_{n<200} 10^n||9*10^n e|| >= %s at n=%d"
    % (const_windows, DIG // 2, dec(min_scaled[0]), min_scaled[1]))

# A4: primitive product classes and the 3-adic argument
prims = sorted({abs(a * h) for a in range(1, 40) for h in range(-40, 41)
                if h and gcd(a, abs(h)) == 1 and a % 2 == 1 and h % 2 == 1
                and (a * h) % 8 in (1, 7) and abs(a * h) < 17})
check(prims == [1, 7, 9, 15], "primitive odd products = +-1 mod 8 below 17")
for a in range(1, 40):
    for h in range(-40, 41):
        if h and gcd(a, abs(h)) == 1 and abs(a * h) in (9, 15):
            check((a % 3 == 0) != (h % 3 == 0), "exactly one member divisible by 3")
            for k in range(1, 30):
                check((a * D[k] + h * D[k - 1]) % 3 != 0, "form not divisible by 3")
# Q||Qe|| >= 1/(8(4i+3)) with D_i <= 4Q < D_(i+1)
for Q in list(range(1, 3000)) + [10 ** j for j in range(4, 40)]:
    i = max(j for j in range(0, 60) if D[j] <= 4 * Q)
    p = nearest(Q)
    val = Q * min(abs(Q * E_LO - p), abs(Q * E_HI - p))
    check(val > Fraction(1, 8 * (4 * i + 3)), "Q||Qe|| >= 1/(8(4i+3))")
out("[A4] primitive odd products = +-1 mod 8 below 17 are {1,7,9,15}; 9 and 15 forms never"
    " divisible by 3; Q||Qe|| > 1/(8(4i+3)) checked for Q<3000 and Q=10^j, j<40")

out("RESULT: sieve reproduces Appendix A2 exactly; four Jacobi rows confirmed; finite certificate only")
sys.stdout.write("\n".join(OUT) + "\n")
