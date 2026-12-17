#!/usr/bin/env python3
"""Phase 65 W1 Team E2 exact verifier for Appendix B (Opus draft, Astra audit).

Scope: the finite general-denominator interface (B1), variable-lag equal
blocks (B2) with the GF-469 linear 2-adic sharpening, and the constants,
boundary cases and counter-models for the uniform near-hit count (B3).

Arithmetic is exact: Python integers and fractions.Fraction only.  The
embedded audit rejects float and complex literals, names and attributes,
the true-division operator, assert statements, carriage returns, non-ASCII
bytes and every import outside ast, sys and fractions.  Each check raises
ArithmeticError on failure, so optimisation (-O) cannot remove a check.

Run from the repository root:
    python -I -B scripts/phase65_w1_e2_euler_lags_opus.py
    python -I -B -O scripts/phase65_w1_e2_euler_lags_opus.py
Both runs must exit 0 with empty stderr and byte-identical stdout.
Finite computations below are finite certificates or finite measurements
only; they prove nothing about indices beyond the stated ranges.
"""

import ast
import sys
from fractions import Fraction

OUT = []
CHECKS = 0
ALLOWED_IMPORTS = ("ast", "sys", "fractions")
BANNED_NAMES = ("float", "complex")


def emit(line=""):
    OUT.append(line)


def check(ok, message):
    global CHECKS
    if not ok:
        raise ArithmeticError(message)
    CHECKS += 1


def audit_source():
    with open(__file__, "rb") as handle:
        raw = handle.read()
    check(b"\r" not in raw, "source contains a carriage return")
    check(all(byte < 128 for byte in raw), "source is not ASCII")
    tree = ast.parse(raw.decode("ascii"))
    for node in ast.walk(tree):
        kind = type(node).__name__
        if kind == "Constant":
            check(type(node.value).__name__ not in BANNED_NAMES, "float or complex literal")
        elif kind == "Name":
            check(node.id not in BANNED_NAMES, "float or complex name")
        elif kind == "Attribute":
            check(node.attr not in BANNED_NAMES, "float or complex attribute")
        elif kind == "Div":
            raise ArithmeticError("true division operator")
        elif kind == "Assert":
            raise ArithmeticError("assert statement")
        elif kind == "Import":
            for alias in node.names:
                check(alias.name in ALLOWED_IMPORTS, "import " + alias.name)
        elif kind == "ImportFrom":
            check(node.module in ALLOWED_IMPORTS, "import from " + str(node.module))
    return raw


# ---------------------------------------------------------------- utilities

def vp(p, n):
    check(n != 0, "valuation of zero")
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def v2(n):
    check(n != 0, "valuation of zero")
    n = abs(n)
    return (n & -n).bit_length() - 1


def fceil(x):
    x = Fraction(x)
    return -((-x.numerator) // x.denominator)


def ffloor(x):
    x = Fraction(x)
    return x.numerator // x.denominator


def dec(x, places=6):
    """Decimal string of floor(x * 10^places) * 10^-places (rounded down)."""
    x = Fraction(x)
    scale = 10 ** places
    n = (x.numerator * scale) // x.denominator
    sign = ""
    if n < 0:
        sign = "-"
        n = -n
    whole, part = divmod(n, scale)
    return sign + str(whole) + "." + str(part).zfill(places)


def fr(x):
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return str(x.numerator) + "/" + str(x.denominator)


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[0] = False
    sieve[1] = False
    p = 2
    while p * p <= n:
        if sieve[p]:
            for m in range(p * p, n + 1, p):
                sieve[m] = False
        p += 1
    return [i for i in range(n + 1) if sieve[i]]


# ------------------------------------------------------------ Pade tables

K_STORE = 2600
D = [1, 1]
E = [1, 3]
for _k in range(1, K_STORE):
    D.append((4 * _k + 2) * D[_k] + D[_k - 1])
    E.append((4 * _k + 2) * E[_k] + E[_k - 1])


def euler_even(j):
    if j % 2 == 1:
        return (D[j + 1] + D[j]) >> 1
    return (D[j + 1] - D[j]) >> 1


def e_enclosure(m):
    """Return (A, F) with A/F < e < (A+1)/F, F = m!, A = sum_{n<=m} m!/n!."""
    a = 1
    f = 1
    for k in range(1, m + 1):
        a = k * a + 1
        f = k * f
    return a, f


ENC_BIG = e_enclosure(4000)
ENC_SMALL = e_enclosure(400)


def c_bounds(q, enc):
    """Exact enclosure of C(q) = q*||q e||: returns (lo, hi, F) with lo/F < C(q) < hi/F."""
    a, f = enc
    lo_num = q * a
    hi_num = lo_num + q
    p = (2 * lo_num + f) // (2 * f)
    check(p == (2 * hi_num + f) // (2 * f), "nearest integer undetermined")
    x = lo_num - p * f
    y = hi_num - p * f
    if x >= 0:
        dlo, dhi = x, y
    else:
        check(y <= 0, "enclosure straddles an integer")
        dlo, dhi = -y, -x
    return q * dlo, q * dhi, f


def c_lt(q, bound, enc):
    lo, hi, f = c_bounds(q, enc)
    bound = Fraction(bound)
    return hi * bound.denominator < bound.numerator * f


def c_ge(q, bound, enc):
    lo, hi, f = c_bounds(q, enc)
    bound = Fraction(bound)
    return lo * bound.denominator >= bound.numerator * f


def c_floor(q, places, scale=1):
    """Certify each printed decimal using both endpoints of the enclosure."""
    lo, hi, f = c_bounds(q, ENC_BIG)
    mul = scale * 10 ** places
    check((lo * mul) // f == (hi * mul - 1) // f, "decimal interval crosses grid")
    return dec(Fraction(scale * lo, f), places)


def check_nearest(q, p, enc):
    a, f = enc
    for x in (a, a + 1):
        check(2 * abs(q * x - p * f) < f, "nearest numerator")


def check_coordinate(q, enc, u):
    """Independently construct both signed coordinates, with k shifted up by one."""
    lo, hi, f = c_bounds(q, enc)
    check(hi <= u * f, "hit threshold")
    p = (2 * q * enc[0] + f) // (2 * f)
    check_nearest(q, p, enc)
    j = max_index_le(q) + 1
    k = j if q <= 4 * u * D[j] else j + 1
    s = (-1) ** (k - 1)
    a = -s * (E[k - 1] * q - D[k - 1] * p)
    h = s * (E[k] * q - D[k] * p)
    check(a * h != 0 and (a - h) % 2 == 0, "nonzero equal-parity coordinates")
    check(a * D[k] + h * D[k - 1] == 2 * q, "denominator coordinate")
    check(a * E[k] + h * E[k - 1] == 2 * p, "numerator coordinate")
    check(D[k] <= 4 * q and q <= 4 * u * D[k], "scale")
    for x in (enc[0], enc[0] + 1):
        err = abs(2 * q * (q * x - p * f) - s * a * h * f)
        check(k * err < 128 * u * u * f, "signed half-integer error")
    if k >= 64 * u:
        check(abs(a * h) < 4 * u, "coordinate product")
    return k, a, h


def max_index_le(q):
    """Largest J with D[J+1] <= q (requires D[1] <= q and q < D[K_STORE])."""
    check(D[1] <= q < D[K_STORE], "max_index_le range")
    lo, hi = 1, K_STORE
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        if D[mid] <= q:
            lo = mid
        else:
            hi = mid
    return lo - 1


def hpow(q):
    """Least H with 4q <= 2^(H-1), i.e. H = ceil(log2(4q)) + 1."""
    return (4 * q - 1).bit_length() + 1


# ------------------------------------------------------------- section A

def section_pade():
    emit("[A] Pade denominators and the e enclosure")
    check(D[:9] == [1, 1, 7, 71, 1001, 18089, 398959, 10391023, 312129649], "D table")
    check(E[:4] == [1, 3, 19, 193], "E table")
    check(D[2] == 7 and D[4] == 7 * 11 * 13, "7 | D_2 and 1001 = 7*11*13 = D_4")
    emit("D_0..D_8 = " + ",".join(str(D[k]) for k in range(9)) + "; D_4 = 1001 = 7*11*13")
    for k in range(K_STORE):
        check(E[k + 1] * D[k] - E[k] * D[k + 1] == 2 * (-1) ** k, "determinant")
    emit("determinant E_{k+1}D_k - E_kD_{k+1} = 2(-1)^k for 0<=k<" + str(K_STORE) + ": ok")
    prod = 1
    for k in range(2, K_STORE + 1):
        check(D[k] % 2 == 1, "D odd")
        check((4 * k - 2) * D[k - 1] < D[k] <= (4 * k - 1) * D[k - 1], "ratio window")
        prod *= 4 * (k - 1) + 3
        check(D[k] <= prod, "D_k <= prod_{1<=i<k}(4i+3)")
        if k <= 700:
            check(prod < (4 * k) ** (k - 1), "prod < (4k)^(k-1)")
    for k in range(K_STORE + 1):
        check(D[k] % 3 != 0 and D[k] % 5 != 0 and D[k] % 2 == 1, "(D_k,30)=1")
    emit("D_k odd, (D_k,30)=1, 4k-2 < D_k/D_{k-1} <= 4k-1, D_k <= prod_{1<=i<k}(4i+3) < (4k)^(k-1): ok (ranges 2600/700)")
    for u in range(1, 65):
        for k in range(0, 601):
            check((D[k + u] - (-1) ** u * D[k]) % u == 0, "shift congruence")
    emit("shift congruence D_{k+u} = (-1)^u D_k mod u for 1<=u<=64, 0<=k<=600: ok")
    for k in range(1, K_STORE + 1):
        n = max(0, (D[k] - 1).bit_length() - 2)
        check(D[k] <= 4 * 2 ** n and (n == 0 or D[k] > 4 * 2 ** (n - 1)), "least n with D_k <= 4*2^n")
        check(k <= n + 3, "index bound D_k <= 4*2^n => k <= n+3")
    emit("index bound (pade_index_bound) D_k <= 4*2^n => k <= n+3 for k<=2600: ok")
    a, f = ENC_BIG
    for k in range(1, 401):
        lo = D[k] * a - E[k] * f
        hi = D[k] * (a + 1) - E[k] * f
        check((lo > 0) == (hi > 0) and lo != 0 and hi != 0, "sign determined")
        sign = 1 if lo > 0 else -1
        check(sign == (-1) ** k, "alternating signed error")
        small = min(abs(lo), abs(hi))
        large = max(abs(lo), abs(hi))
        check(D[k + 1] * small >= f, "lowerError D_{k+1}|D_k e - E_k| >= 1")
        check(D[k + 1] * large < 2 * f, "|D_k e - E_k| < 2/D_{k+1}")
    emit("e in (A/4000!, (A+1)/4000!); sign(D_k e - E_k) = (-1)^k and 1 <= D_{k+1}|D_k e - E_k| < 2 for 1<=k<=400: ok")
    emit()


# ------------------------------------------------------------- section B

def hand(a, h, p):
    return h == a or h == -a or (p == 0 and (h == -7 * a or a == -7 * h))


def reachable(a, h, p, m):
    for k in range(3, 3 + 4 * m):
        if k % 2 == p and (a * D[k] + h * D[k - 1]) % m == 0:
            return True
    return False


def section_sweep():
    emit("[B] B1 coordinate step: residue sweep for B in {9,17} (recomputes Lean small9/small17 rows over k>=3)")
    for m in (3, 8, 256):
        for k in range(0, 1001):
            check((D[k + 2 * m] - D[k]) % m == 0, "period 2m of D mod m")
    emit("D mod m has period dividing 2m for m in {3,8,256} (checked k<=1000); scan k in [3,3+4m)")
    for big_b in (9, 17):
        triples = 0
        hands = 0
        k8 = 0
        k3 = 0
        k256 = 0
        live = []
        survivors = []
        for a in range(1, big_b):
            for habs in range(1, big_b):
                if a * habs >= big_b:
                    continue
                for h in (habs, -habs):
                    for p in (0, 1):
                        triples += 1
                        if hand(a, h, p):
                            hands += 1
                            if reachable(a, h, p, 256) and (big_b == 9 or reachable(a, h, p, 3)):
                                live.append((a, h, p))
                            continue
                        if not reachable(a, h, p, 8):
                            k8 += 1
                            continue
                        if big_b == 17 and not reachable(a, h, p, 3):
                            k3 += 1
                            continue
                        if not reachable(a, h, p, 256):
                            k256 += 1
                            continue
                        survivors.append((a, h, p))
        check(not survivors, "non-hand survivor in sweep")
        emit("B=" + str(big_b) + ": rows=" + str(triples) + " hand=" + str(hands) + " killed mod8=" + str(k8)
             + " mod3=" + str(k3) + " mod256=" + str(k256) + " non-hand survivors=0")
        check((triples, hands, k8, k3, k256) == ((80, 10, 68, 0, 2) if big_b == 9 else (200, 18, 164, 16, 2)), "sweep totals")
        emit("  hand rows reaching 0 mod 256 (also mod 3 separately for B=17): " + " ".join("(" + str(a) + "," + str(h) + ",p" + str(p) + ")" for a, h, p in live))
    emit()


# ------------------------------------------------------------- section C

def section_gf469():
    emit("[C] GF-469 exact 2-adic valuations and the linear hand bound")
    eq_set = []
    for j in range(1, K_STORE):
        ee = euler_even(j)
        check((D[j + 1] + D[j]) % 2 == 0, "parity")
        if j % 2 == 1:
            check(v2(ee) == 1 + v2(j + 1), "valuation odd")
            check(v2(D[j + 1] - D[j]) == 1, "complement odd")
        else:
            check(v2(ee) == 2 + v2(j * (j + 2)), "valuation even")
            check(v2(D[j + 1] + D[j]) == 1, "complement even")
        t = 2 ** v2(ee)
        check(t <= 8 * (j + 2), "linear bound 8(j+2)")
        check(t <= 4 * (j + 1) ** 2, "Lean quadratic bound")
        if t == 8 * (j + 2):
            eq_set.append(j)
        for s in (1, -1):
            check(2 ** v2(D[j + 1] + s * D[j]) <= 16 * (j + 2), "adjacent linear 16(j+2)")
    expect = [2 ** m - 2 for m in range(2, 12) if 2 ** m - 2 < K_STORE]
    check(eq_set == expect, "equality set 2^m-2")
    emit("eulerEven valuations (odd: 1+v2(j+1); even: 2+v2(j(j+2))) and complements v2=1, 1<=j<2600: ok")
    emit("2^v2(eulerEven j) <= 8(j+2) with equality exactly at j = " + ",".join(str(x) for x in eq_set))
    emit("2^v2(D_{j+1} +- D_j) <= 16(j+2) for both signs: ok (replaces Lean 8(j+1)^2)")
    for k in range(2, K_STORE + 1, 2):
        if k >= 4:
            check(v2(D[k] - 7 * D[k - 1]) == 2 + v2(k - 2), "minus seven")
        check(v2(7 * D[k] - D[k - 1]) == 2 + v2(k + 2), "seven minus")
    check(D[2] - 7 * D[1] == 0, "D_2 - 7D_1 = 0")
    emit("v2(D_k - 7D_{k-1}) = 2+v2(k-2) (even k>=4; zero at k=2), v2(7D_k - D_{k-1}) = 2+v2(k+2) (even k): ok")
    best = Fraction(0)
    arg = []
    for k in range(3, K_STORE + 1):
        cores = [D[k] + D[k - 1], D[k] - D[k - 1]]
        if k % 2 == 0:
            cores.append(D[k] - 7 * D[k - 1])
            cores.append(7 * D[k] - D[k - 1])
        for z in cores:
            ratio = Fraction(2 ** v2(z), k + 1)
            check(2 ** v2(z) <= 16 * (k + 1), "hand core linear bound")
            if ratio > best:
                best = ratio
                arg = [k]
            elif ratio == best:
                arg.append(k)
    check(best == 16, "max core ratio 16")
    emit("hand cores: max 2^v2(core)/(k+1) over 3<=k<=2600 = " + fr(best) + " attained at k = " + ",".join(str(x) for x in arg))
    for big_b, cap in ((9, 16), (17, 32)):
        pairs = []
        for g in (1, 2, 3, 4):
            if g * g < big_b:
                pairs.append((g, g))
                pairs.append((g, -g))
        pairs.append((1, -7))
        pairs.append((7, -1))
        best = Fraction(0)
        arg = []
        for k in range(5, K_STORE + 1):
            for a, h in pairs:
                if not hand(a, h, k % 2):
                    continue
                form = a * D[k] + h * D[k - 1]
                if form % 2:
                    continue
                q = form >> 1
                ratio = Fraction(2 ** v2(q), k + 1)
                check(2 ** v2(q) <= cap * (k + 1), "sharp hand bound 2^v <= cap(k+1)")
                if ratio > best:
                    best = ratio
                    arg = [(a, h, k)]
                elif ratio == best:
                    arg.append((a, h, k))
        check(best == cap, "sharp ratio attained")
        emit("sharp form B=" + str(big_b) + " (hand pairs with a|h|<B, 2q = aD_k+hD_{k-1}): max 2^v2(q)/(k+1) = " + fr(best)
             + " at " + " ".join("(" + str(a) + "," + str(h) + ",k=" + str(k) + ")" for a, h, k in arg[:5]) + " ...")
    emit()


# ------------------------------------------------------------- section D

def section_b1():
    emit("[D] B1 constants, noncoincidence data and a falsification sweep")
    for big_b in (9, 17):
        half = Fraction(big_b, 2)
        for label, u in (("U=129", Fraction(129)), ("U=18", Fraction(18)), ("U=10", Fraction(10)), ("U=B/2", half)):
            if u < half:
                continue
            num = 64 * u * u
            jmin = ffloor(num * Fraction(half.denominator, half.numerator))
            at260 = half - num * Fraction(1, 261)
            emit("B=" + str(big_b) + " " + label + ": delta = " + fr(num) + "/(J+1); floor > 0 iff J >= "
                 + str(jmin) + "; floor at J=260 is " + dec(at260, 4))
            check(half - num * Fraction(1, jmin + 1) > 0 and half - num * Fraction(1, jmin) <= 0, "positivity threshold")
    emit("C(D_i) >= 1/(4i+3) (noncoincidence input) and 2i*C(D_i):")
    for i in range(1, 301):
        check(c_ge(D[i], Fraction(1, 4 * i + 3), ENC_BIG), "C(D_i) >= 1/(4i+3)")
    line = []
    for i in (5, 10, 20, 40):
        line.append("i=" + str(i) + ":" + c_floor(D[i], 4, 2 * i))
    emit("  1<=i<=300 ok; 2i*C(D_i) (floors) " + " ".join(line))
    for i in (5, 10, 20, 40):
        for g in (2, 4, 8, 16):
            check(c_ge(g * D[i], Fraction(g * g, 4 * i + 3), ENC_BIG), "C(g D_i) >= g^2/(4i+3)")
    emit("  coincidence scaling C(g D_i) >= g^2/(4i+3) for g in {2,4,8,16}, i in {5,10,20,40}: ok")
    emit("q = eulerEven(2^m-2), v2 = m+3 and 2^v = 8(K+1), C < 1/2 (decimals rounded down):")
    rows = []
    for m in range(2, 11):
        j = 2 ** m - 2
        q = euler_even(j)
        v = v2(q)
        check(v == m + 3, "v2 = m+3")
        h = hpow(q)
        check(not (32 * (h + 1) < 2 ** v), "sharp hypothesis must fail at a near hit")
        check(2 ** v == 8 * (k_of(q, j + 1) + 1), "2^v = 8(K+1)")
        check(c_lt(q, Fraction(1, 2), ENC_BIG), "C < 1/2")
        check(check_coordinate(q, ENC_BIG, 1) == (j + 1, 1, -1), "even convergent row")
        rows.append("m=" + str(m) + ":C=" + c_floor(q, 4))
    emit("  " + " ".join(rows))
    check(euler_even(2) == 32 and 2 ** 6 - 2 ** 5 == 32, "32 = eulerEven(2) = 2^6 - 2^5")
    emit("  q = 32 = eulerEven(2) = 2^6 - 2^5, C(32) = " + c_floor(32, 6) + " (floor)")
    pairs = []
    for a in range(1, 41):
        for habs in range(1, 41):
            if a * habs <= 40:
                pairs.append((a, habs))
                pairs.append((a, -habs))
    tested = 0
    best9 = (Fraction(0), None)
    best17 = (Fraction(0), None)
    best_rest = (Fraction(0), None)
    for k in range(5, K_STORE - 1):
        dk = D[k]
        dk1 = D[k - 1]
        for a, h in pairs:
            form = a * dk + h * dk1
            if form <= 0 or form % 2:
                continue
            q = form >> 1
            tested += 1
            t = 2 ** v2(q)
            kk = k_of(q, k)
            ratio = Fraction(t, kk + 1)
            prod = a * abs(h)
            if prod < 9:
                check(t <= 16 * (kk + 1), "B=9 pair with 2^v > 16(K+1)")
                if ratio > best9[0]:
                    best9 = (ratio, (a, h, k))
            elif prod < 17 and q % 3 == 0:
                check(t <= 32 * (kk + 1), "B=17 pair with 3|q and 2^v > 32(K+1)")
                if ratio > best17[0]:
                    best17 = (ratio, (a, h, k))
            elif ratio > best_rest[0]:
                best_rest = (ratio, (a, h, k))
    check(best9[0] == 16 and best17[0] == 32, "K-form constants attained")
    check(tested == 415004, "number of positive even forms")
    emit("K-form sweep (K = max{k: D_k <= 4q}), forms 2q = aD_k + hD_{k-1}, a>0, 1<=a|h|<=40, 5<=k<2599, " + str(tested) + " rows:")
    emit("  a|h|<9: max 2^v2(q)/(K+1) = " + fr(best9[0]) + " at " + str(best9[1]) + " (never > 16)")
    emit("  9<=a|h|<17 with 3|q: max = " + fr(best17[0]) + " at " + str(best17[1]) + " (never > 32)")
    emit("  all other forms (a|h|>=17, or 9<=a|h|<17 with 3 not | q): max = " + fr(best_rest[0]) + " at " + str(best_rest[1]))
    emit("optimality families k = 2^m-1: q9 = D_k - D_{k-1} [(a,h)=(2,-2)], q17 = 2 q9 [(4,-4)]; K(q) = k:")
    rows = []
    for m in range(3, 11):
        k = 2 ** m - 1
        q9 = D[k] - D[k - 1]
        q17 = 2 * q9
        check(k_of(q9, k) == k and k_of(q17, k) == k, "K = k")
        check(2 ** v2(q9) == 16 * (k + 1) and 2 ** v2(q17) == 32 * (k + 1), "2^v = 16(K+1), 32(K+1)")
        check((q17 % 3 == 0) == (m % 2 == 1), "3 | q17 iff m odd")
        check(c_lt(q9, 2, ENC_BIG) and c_lt(q17, 8, ENC_BIG), "C(q9) < 2, C(q17) < 8")
        check(check_coordinate(q9, ENC_BIG, 2) == (k, 2, -2), "B=9 equality row")
        check(check_coordinate(q17, ENC_BIG, 8) == (k, 4, -4), "B=17 equality row")
        rows.append("m=" + str(m) + ":" + c_floor(q9, 5) + "/" + c_floor(q17, 5))
    emit("  C(q9) and C(q17), rounded down: " + " ".join(rows) + "; 3|q17 iff m odd")
    k = 1023
    q9 = D[k] - D[k - 1]
    jstar = max_index_le(q9)
    floor9 = Fraction(9, 2) - Fraction(1296, jstar + 1)
    check(jstar == 1021 and c_lt(q9, floor9, ENC_BIG), "explicit witness against any constant < 16 for B=9")
    emit("  witness (B=9): q = D_1023 - D_1022 has 2^v2(q) = 16(K+1), J* = " + str(jstar) + ", C(q) < 2 < 9/2 - 1296/1022 (floor "
         + dec(floor9, 4) + "); so no constant below 16 can replace 16(K+1) < 2^v")
    for j, big_b, jj in ((4001, 9, 370), (6400, 17, 616)):
        q = 2 ** j - 2 ** 100
        v = v2(q)
        h = hpow(q)
        kk = k_of(q, jj)
        check(q >= 7 and v == 100 and 4 * q <= 2 ** (h - 1), "B1 example inputs")
        check(129 * (4 * h + 3) < 2 ** v and 8 * h * h < 2 ** (v - 8), "B1 growth")
        check(jj >= 260 and D[jj + 1] <= q and jj < kk <= h, "B1 indices")
        check((q % 3 == 0) == (big_b == 17), "B1 mod 3")
        check(32 * (kk + 1) < 2 ** v, "B1 linear test")
        bound = Fraction(big_b, 2) - Fraction(16 * big_b ** 2, jj + 1)
        check(bound >= 1 and c_ge(q, bound, ENC_BIG), "nontrivial B1 sharpened floor")
        emit("  q=2^" + str(j) + "-2^100: B=" + str(big_b) + " J=" + str(jj) + " K=" + str(kk) + " C(q)>=" + fr(bound))
    emit()


def k_of(q, hint):
    """K(q) = max{k : D_k <= 4q} using a starting hint."""
    four = 4 * q
    kk = max(1, min(hint, K_STORE - 1))
    while kk + 1 <= K_STORE and D[kk + 1] <= four:
        kk += 1
    while D[kk] > four:
        kk -= 1
    check(kk < K_STORE, "K(q) beyond table")
    return kk


# ------------------------------------------------------------- section E

def three_divides_rule(b):
    r3 = b % 3
    if r3 == 1:
        return "always"
    if r3 == 0:
        return "iff i>=1"
    return "iff r even"


def section_b2_constants():
    emit("[E] B2 constants: 3|q rules, margins, cutoffs J, j0, exceptional strips")
    for b in range(2, 17, 2):
        for j in range(1, 31):
            for i in range(0, j):
                q = b ** j - b ** i
                check(v2(q) == i * v2(b), "v2(b^j-b^i) = i v2(b)")
                rule = three_divides_rule(b)
                if rule == "always":
                    expect = True
                elif rule == "iff i>=1":
                    expect = i >= 1
                else:
                    expect = (j - i) % 2 == 0
                check((q % 3 == 0) == expect, "3 | q rule")
    emit("v2(b^j-b^i) = i*v2(b) and 3|q rules (b=1 mod 3: always; b=0 mod 3: iff i>=1; b=2 mod 3: iff r even) for even b<=16, j<=30: ok")
    cases = []
    for b in (2, 4, 6, 8, 10, 12, 14, 16):
        rule = three_divides_rule(b)
        opts = []
        if rule == "iff r even":
            opts.append((9, "r odd"))
            opts.append((17, "r even"))
        else:
            opts.append((17, "3|q " + rule))
        for big_b, why in opts:
            c = 0
            while 2 * b ** c < big_b:
                margin = Fraction(big_b, 2) - b ** c
                cases.append((b, big_b, c, margin, why))
                c += 1
    needed = {}
    for b, big_b, c, margin, why in cases:
        jh = max(4, fceil(Fraction(16 * big_b * big_b) * Fraction(margin.denominator, margin.numerator)) - 1)
        jl = max(260, fceil(Fraction(64 * 129 * 129) * Fraction(margin.denominator, margin.numerator)) - 1)
        needed[jh + 1] = None
        needed[jl + 1] = None
    return cases, needed


def big_pass(needed_exact, needed_bound, u_max, k_targets):
    """One pass of the recurrence; records exact D at needed_exact, the block-
    product upper bound S(K) >= log2 D_K at needed_bound, the B3 step-2 bit
    lengths bitlen(4U D_{64U-1}) for U <= u_max, and K(T) = max{k : D_k < T}."""
    top_exact = max(max(needed_exact), 64 * u_max)
    exact = {}
    step2 = {}
    kres = {}
    pending = sorted(set(k_targets))
    d_prev, d_cur = 1, 1
    k = 1
    while k <= top_exact or pending:
        if k in needed_exact:
            exact[k] = d_cur
        if (k + 1) % 64 == 0:
            u = (k + 1) >> 6
            if u <= u_max:
                step2[u] = (4 * u * d_cur).bit_length()
        still = []
        for target in pending:
            if d_cur < target:
                kres[target] = k
                still.append(target)
        pending = still
        d_prev, d_cur = d_cur, (4 * k + 2) * d_cur + d_prev
        k += 1
    targets = sorted(needed_bound)
    bound = {}
    s = 0
    block = 1
    count = 0
    ti = 0
    kmax = targets[-1]
    # S(K) = sum of bit lengths of block products of (4i+3), 1 <= i <= K-1
    i = 1
    while ti < len(targets):
        while ti < len(targets) and targets[ti] == i:
            bound[targets[ti]] = s + (block.bit_length() if count else 0)
            ti += 1
        if i > kmax:
            break
        block *= 4 * i + 3
        count += 1
        if count == 64:
            s += block.bit_length()
            block = 1
            count = 0
        i += 1
    return exact, bound, step2, kres


def j0_exact(b, dval):
    lo, hi = 1, dval.bit_length() + 2
    check(b ** (hi - 1) >= dval, "j0 bracket")
    while hi - lo > 0:
        mid = (lo + hi) >> 1
        if b ** (mid - 1) >= dval:
            hi = mid
        else:
            lo = mid + 1
    return lo


def j0_upper(b, s_bound):
    lam = Fraction((b ** 1024).bit_length() - 1, 1024)
    return 1 + fceil(Fraction(s_bound) * Fraction(lam.denominator, lam.numerator))


def strip_v(beta, j):
    h = beta * j + 3
    vq = max(8, (129 * (4 * h + 3)).bit_length(), 8 + (8 * h * h).bit_length())
    vl = 12 + (h + 1).bit_length()
    vs = 5 + (h + 1).bit_length()
    check(2 ** vq > 129 * (4 * h + 3) and 2 ** (vq - 8) > 8 * h * h, "quadratic threshold")
    check(2 ** vl > 4096 * (h + 1) and 2 ** (vl - 1) <= 4096 * (h + 1), "linear threshold")
    check(2 ** vs > 32 * (h + 1) and 2 ** (vs - 1) <= 32 * (h + 1), "sharp threshold")
    check(9 * (4 * h + 3) < 4 ** vs and 9 * (4 * h + 3) < 2 ** vl and vs >= 8, "auxiliary thresholds")
    return vq, vl, vs


def section_b2_tables(cases, exact, bound, kres, ktab):
    emit("cases (b, B, c, margin=B/2-b^c): J_half = max(4, ceil(16B^2/margin)-1) [U=B/2, sharp paper form],")
    emit("  J_lean = max(260, ceil(64*129^2/margin)-1) [U=129, Lean constants]; j0 = least j with b^(j-1) >= D_{J+1}")
    for b, big_b, c, margin, why in cases:
        jh = max(4, fceil(Fraction(16 * big_b * big_b) * Fraction(margin.denominator, margin.numerator)) - 1)
        jl = max(260, fceil(Fraction(64 * 129 * 129) * Fraction(margin.denominator, margin.numerator)) - 1)
        dval = exact[jh + 1]
        j0h = j0_exact(b, dval)
        check(j0h >= 2 and b ** (j0h - 1) >= dval and b ** (j0h - 2) < dval, "j0 minimal")
        j0l = j0_upper(b, bound[jl + 1])
        emit("  b=" + str(b) + " B=" + str(big_b) + " (" + why + ") c=" + str(c) + " margin=" + fr(margin)
             + ": J_half=" + str(jh) + " j0=" + str(j0h) + " | J_lean=" + str(jl) + " j0<=" + str(j0l))
    emit("sufficient strip test (size threshold separate): i*v2(b) >= v_min(j); K_b(j) = max{k : D_k < 4b^j}, H = beta*j+3, beta = bitlen(b-1)")
    emit("  K-form sharp (16(K+1)<2^v for B=9, 32(K+1)<2^v for B=17), exact K_b(j):")
    for b in (2, 4, 6, 10):
        w = v2(b)
        parts = []
        for e10 in (3, 4, 5):
            kk = kres[ktab[(b, e10)]]
            v9 = 4 + (kk + 1).bit_length()
            v17 = 5 + (kk + 1).bit_length()
            check(2 ** v9 > 16 * (kk + 1) and 2 ** (v9 - 1) <= 16 * (kk + 1), "K-form B=9 threshold")
            check(2 ** v17 > 32 * (kk + 1) and 2 ** (v17 - 1) <= 32 * (kk + 1), "K-form B=17 threshold")
            parts.append("j=1e" + str(e10) + ":K=" + str(kk) + ",i_min=" + str(fceil(Fraction(v9, w))) + "/" + str(fceil(Fraction(v17, w))))
        emit("    b=" + str(b) + ": " + " ".join(parts) + " (B=9/B=17)")
    parts = []
    for e10 in (3, 4, 5):
        kk = kres[ktab[(10, e10)]]
        i5 = 0
        while 5 ** i5 <= kk + 2:
            i5 += 1
        parts.append("j=1e" + str(e10) + ":i_min=" + str(max(7, i5)))
    emit("  Five-adic hand cutoff (see paper proof, b=10, B=17): i>=7 and 5^i > K+2: " + " ".join(parts))
    emit("  Target-specific bound for c=0, J=127, |ah|<=2 so only (1,+-1). Minimum i by any of 2,3,5 dividing b:")
    for b in (2, 4, 6, 10):
        j0 = j0_exact(b, D[128])
        check(b ** (j0 - 2) < D[128] <= b ** (j0 - 1), "j0 for c=0")
        parts = []
        for e10 in (3, 4, 5):
            kk = kres[ktab[(b, e10)]]
            cuts = []
            for p in (2, 3, 5):
                if b % p:
                    continue
                cap = (8 if p == 2 else 1) * (kk + 1)
                i = 1
                while p ** (vp(p, b) * i) <= cap:
                    i += 1
                check(p ** (vp(p, b) * (i - 1)) <= cap < p ** (vp(p, b) * i), "prime strip")
                cuts.append(i)
            parts.append("j=1e" + str(e10) + ":i_min=" + str(min(cuts)))
        emit("    b=" + str(b) + " j0=" + str(j0) + ": " + " ".join(parts))
    emit("  H-form i_min: quadratic (brief/Lean: 129(4H+3)<2^v, 8H^2<2^(v-8)) / linear Lean-faithful (4096(H+1)<2^v) / sharp (32(H+1)<2^v)")
    for b in (2, 4, 6, 10):
        beta = (b - 1).bit_length()
        parts = []
        for e10 in (3, 6, 9, 12, 18):
            j = 10 ** e10
            vq, vl, vs = strip_v(beta, j)
            w = v2(b)
            parts.append("j=1e" + str(e10) + ":" + str(fceil(Fraction(vq, w))) + "/" + str(fceil(Fraction(vl, w))) + "/" + str(fceil(Fraction(vs, w))))
        emit("  b=" + str(b) + " (v2(b)=" + str(v2(b)) + ", beta=" + str(beta) + ") i_min q/l/s: " + " ".join(parts))
    for t in range(4, 61):
        j = 2 ** t
        vq, vl, vs = strip_v(1, j)
        check(vs == t + 6, "binary sharp strip is log2 j + O(1)")
        check(vq >= 2 * t + 11, "quadratic strip is 2 log2 j + O(1)")
    emit("  b=2: sharp v_min(2^t) = t+6 and quadratic v_min(2^t) >= 2t+11 for 4<=t<=60 (coefficient 1 versus 2)")
    emit()


# ------------------------------------------------------------- section F

def digits_e(b, n):
    a, f = ENC_BIG
    bn = b ** n
    lo = (a * bn) // f
    hi = ((a + 1) * bn) // f
    check(lo == hi, "digit enclosure")
    x = lo - 2 * bn
    out = []
    for _ in range(n):
        x, d = divmod(x, b)
        out.append(d)
    check(x == 0, "digit extraction")
    out.reverse()
    return [None] + out


def fibonacci_word(n):
    s_prev = [0]
    s_cur = [0, 1]
    while len(s_cur) < n:
        s_prev, s_cur = s_cur, s_cur + s_prev
    return [None] + s_cur[:n]


def lag_stats(ds, n, x, b, keep, kb):
    """Per-lag backward scan of L(i, i+r) for i + r <= x."""
    w = v2(b) if b % 2 == 0 else 0
    beta = (b - 1).bit_length()
    st = {"max_excess": None, "i0": None, "r1": None, "exc": [[0, 0, -1, None, 0] for _ in range(4)],
          "c0list": [], "store": {}, "b3": {}}
    for xx in (300, 600, 1200):
        for d in (0, 2):
            st["b3"][(xx, d)] = 0
    for r in range(1, x + 1):
        top = n - r
        run = [0] * (top + 2)
        cur = 0
        for t in range(top, 0, -1):
            if ds[t] == ds[t + r]:
                cur += 1
            else:
                cur = 0
            run[t] = cur
        for i in range(0, x - r + 1):
            j = i + r
            ell = run[i + 1]
            check(ell < top - i, "censored run")
            ex = ell - j
            if st["max_excess"] is None or ex > st["max_excess"][0]:
                st["max_excess"] = (ex, i, j)
            if i == 0 and (st["i0"] is None or ex > st["i0"][0]):
                st["i0"] = (ex, i, j)
            if r == 1 and (st["r1"] is None or ex > st["r1"][0]):
                st["r1"] = (ex, i, j)
            if j <= keep:
                st["store"][(i, j)] = ell
            if kb is not None:
                if b % 3 == 1:
                    three = True
                elif b % 3 == 0:
                    three = i >= 1
                else:
                    three = r % 2 == 0
                vs = (5 if three else 4) + (kb[j] + 1).bit_length()
            else:
                vs = 0
            for c in range(4):
                if ell >= j - c:
                    row = st["exc"][c]
                    row[0] += 1
                    if i >= 1:
                        row[1] += 1
                        if i > row[2]:
                            row[2] = i
                            row[3] = (i, j, ell)
                    if kb is not None and i * w >= vs:
                        row[4] += 1
            if ell >= j and i >= 1 and len(st["c0list"]) < 14:
                st["c0list"].append((i, j, ell))
            if i * i >= j:
                for xx in (300, 600, 1200):
                    if j <= xx:
                        for d in (0, 2):
                            if ell >= j - d:
                                st["b3"][(xx, d)] += 1
    return st


def section_b2_data():
    emit("[F] B2 finite data (finite measurements only, independent of asymptotic thresholds)")
    x = 1200
    n = 2 * x + 120
    results = {}
    for b in (2, 4, 6, 10):
        ds = digits_e(b, n)
        kb = [0] * (x + 1)
        kk = 1
        for j in range(1, x + 1):
            target = 4 * b ** j
            while D[kk + 1] < target:
                kk += 1
            kb[j] = kk
        st = lag_stats(ds, n, x, b, 80, kb)
        results[b] = (ds, st)
        emit("b=" + str(b) + " X=" + str(x) + " N=" + str(n) + " pairs=" + str(x * (x + 1) >> 1) + " (no censored run)")
        me = st["max_excess"]
        emit("  max L-j = " + str(me[0]) + " at (i,j)=(" + str(me[1]) + "," + str(me[2]) + "); i=0 row max L-j = "
             + str(st["i0"][0]) + " at j=" + str(st["i0"][2]) + "; r=1 row max L-j = " + str(st["r1"][0]) + " at j=" + str(st["r1"][2]))
        for c in range(4):
            row = st["exc"][c]
            emit("  c=" + str(c) + ": #{L>=j-c}=" + str(row[0]) + ", with i>=1: " + str(row[1]) + ", max-i (i,j,L) "
                 + (str(row[3]) if row[3] else "-") + ", outside K-form strip: " + str(row[4]))
        if st["c0list"]:
            emit("  L>=j with i>=1 (i,j,L): " + " ".join(str(t) for t in st["c0list"]))
    ds2 = results[2][0]
    check(ds2[1:13] == [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0], "binary digits of e")
    check(results[2][1]["store"][(5, 6)] == 5, "L_e(5,6) = 5 in base 2")
    emit("base 2: d1..d12 = 101101111110, L_e(5,6) = 5 = j-1 (six 1s at d6..d11), q = 2^6-2^5 = 32")
    checked = 0
    for b in (2, 4, 6, 10):
        ds, st = results[b]
        for (i, j), ell in st["store"].items():
            if j <= 60:
                q = b ** j - b ** i
                check(c_lt(q, Fraction(b) ** (j - ell), ENC_SMALL), "C(q) < b^(j-L)")
                checked += 1
            if j <= 80:
                r = j - i
                for c in range(min(j, 2) + 1):
                    block = ds[i + 1: 2 * i + 2 * r - c + 1] if 2 * i + 2 * r - c >= i + 1 else []
                    periodic = all(block[t] == block[t + r] for t in range(len(block) - r))
                    check(periodic == (ell >= j - c), "period-r translation")
    emit("exact C(b^j-b^i) < b^(j-L) for all " + str(checked) + " pairs with j<=60 (b=2,4,6,10): ok")
    emit("period translation: L(i,i+r) >= j-c iff d_{i+1}..d_{2i+2r-c} has period r, all pairs j<=80, 0<=c<=min(j,2): ok")
    emit()
    return results


# ------------------------------------------------------------- section G

def b_j(l, j):
    fact_v = 0
    pw = l
    while pw <= j:
        fact_v += j // pw
        pw *= l
    return (2 * j) // l + (2 * j) // (l * l) - fact_v


def polymul_lin(poly, c0, c1):
    out = [0] * (len(poly) + 1)
    for idx, coef in enumerate(poly):
        out[idx] += coef * c0
        out[idx + 1] += coef * c1
    return out


def section_b3(results, step2):
    emit("[G] B3 constants and checks")
    for q, p in ((7, 19), (14, 38), (49, 133)):
        check_nearest(q, p, ENC_SMALL)
        check(c_lt(q, 10, ENC_SMALL) and p * D[2] == q * E[2], "repeat example")
        check((p % 7 != 0) == (q != 49), "prime-to-7 numerator")
    emit("19/7 = 38/14 = 133/49: nearest numerators and C<10 certified")
    seed = 0
    fac = 1
    for n in range(5):
        if n:
            fac *= n
        seed += fac
    check(seed % 5 == 4, "five-adic seed sum")
    z = 2 * seed % 5
    residues = []
    ratios = []
    for j in range(5):
        residues.append(z)
        prev = D[j - 1] if j else -1
        ratios.append(D[j] * pow(prev, -1, 5) % 5)
        z = (4 * D[j] ** 2 - z) % 5
    check(residues == [3, 1, 3, 3, 1] and z == residues[0], "normalized determinant cycle")
    check(ratios == [4, 1, 2, 3, 1], "five-adic ratio classes")
    emit("mod 5: seed sum=4, cross determinant cycle=" + str(residues) + ", ratio cycle=" + str(ratios))
    for prime, modulus in ((2, 4), (3, 3), (5, 5)):
        count = 0
        for k in range(1, 201):
            for t in range(k + modulus, 201, modulus):
                cross = D[k] * D[t - 1] - D[t] * D[k - 1]
                offset = (2 if k % 2 == 0 else 4) if prime == 2 else 0
                check(vp(prime, cross) == vp(prime, t - k) + offset, "pairwise cross distance")
                count += 1
        emit("pairwise distance l=" + str(prime) + " modulo " + str(modulus)
             + ", 1<=k<t<=200: " + str(count) + " pairs")
    unit = []
    nonunit = []
    for l in primes_upto(400):
        if l == 2:
            unit.append(2)
            continue
        for k in range(0, l):
            check((D[l - 1 - k] - D[k]) % l == 0, "palindrome")
        for k in range(0, l + 1):
            check((D[k + l] + D[k]) % l == 0, "antiperiod")
        half = any(D[k] % l == 0 for k in range(0, (l - 1) // 2 + 1))
        full = any(D[k] % l == 0 for k in range(0, 2 * l))
        check(half == full, "unit criterion")
        if half:
            nonunit.append(l)
        else:
            unit.append(l)
    emit("palindrome D_{l-1-k} = D_k and antiperiod D_{k+l} = -D_k mod l for odd primes l<=400: ok")
    emit("Pade-unit primes <= 400 (l never divides D_k): " + str(len(unit)) + ": " + ",".join(str(p) for p in unit))
    emit("non-unit primes <= 400: " + str(len(nonunit)) + "; first: " + ",".join(str(p) for p in nonunit[:12]))
    check(unit[:3] == [2, 3, 5] and 7 in nonunit and 11 in nonunit and 13 in nonunit, "unit primes 2,3,5; 7,11,13 not")
    ml = {}
    for l in (2, 3, 5, 7, 11, 13, 17, 19):
        l2 = l * l
        mx = 0
        for r in range(1, l2 + 1):
            det = D[r] * D[r + l2 - 1] - D[r + l2] * D[r - 1]
            check(det < 0, "determinant negative")
            mx = max(mx, vp(l, det))
        ml[l] = mx
    emit("M_l = max_r v_l(D_r D_{r+l^2-1} - D_{r+l^2} D_{r-1}) (all dets < 0): " + " ".join("l=" + str(l) + ":" + str(ml[l]) for l in ml))
    check(ml[2] == 6 and ml[3] == 2 and ml[5] == 2 and ml[7] == 2 and ml[11] == 2, "GF-550 M_l table")
    dl = {}
    for l in (2, 3, 5, 7, 11, 13, 17, 19):
        sig = Fraction(l * l - 2, l * l * (l - 1))
        for j in range(0, 5001):
            bj = b_j(l, j)
            check(bj >= 0 and bj >= sig * j - 2, "B_j >= sigma j - 2")
        jcut = ffloor((ml[l] + 2) * Fraction(sig.denominator, sig.numerator))
        for j in range(jcut + 1, 5001):
            check(b_j(l, j) > ml[l], "B_j > M_l beyond jcut")
        exact = max(2 * j for j in range(0, jcut + 1) if b_j(l, j) <= ml[l])
        dl[l] = (sig, jcut, 2 * jcut, exact)
    emit("sigma_l, jcut = floor((M_l+2)/sigma_l), d_l = 2*jcut (formula) and exact max{2j: B_j <= M_l}:")
    emit("  " + " ".join("l=" + str(l) + ":" + fr(dl[l][0]) + "," + str(dl[l][1]) + "," + str(dl[l][2]) + "," + str(dl[l][3]) for l in dl))
    for z in range(0, 41):
        total = 0
        fz = 1
        for t in range(1, z + 1):
            fz *= t
        jf = 1
        for j in range(0, z + 1):
            if j > 0:
                jf *= j
            prod = 1
            for d in range(1 - j, j + 1):
                prod *= z + d
            total += (-1) ** j * (fz // jf) * prod
        check(total == (-1) ** z * D[z] * fz, "S(z) = (-1)^z D_z")
    emit("signed sum S(z) = sum_j (-1)^j/j! prod_{d=1-j}^{j}(z+d) = (-1)^z D_z for 0<=z<=40: ok")
    pair_list = [(1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1), (1, 3), (3, 1), (1, -7), (7, -1), (3, -4), (4, -3)]
    for l in (2, 3, 5):
        l2 = l * l
        jcut = dl[l][1]
        fct = 1
        for t in range(1, jcut + 1):
            fct *= t
        vf = vp(l, fct)
        worst_m = 0
        worst_d = 0
        hist = {}
        for r in range(1, l2 + 1):
            terms_a = []
            terms_b = []
            pa = [1]
            pb = [1]
            for j in range(0, jcut + 1):
                if j > 0:
                    pa = polymul_lin(polymul_lin(pa, r + 1 - j, l2), r + j, l2)
                    pb = polymul_lin(polymul_lin(pb, r - j, l2), r - 1 + j, l2)
                terms_a.append(pa)
                terms_b.append(pb)
            for j in range(1, jcut + 1):
                fj = 1
                for t in range(1, j + 1):
                    fj *= t
                for coef in terms_a[j] + terms_b[j]:
                    if coef:
                        check(vp(l, coef) - vp(l, fj) >= b_j(l, j), "coefficient valuation >= B_j")
            for a, h in pair_list:
                if a % l == 0 and h % l == 0:
                    continue
                tot = [0] * (2 * jcut + 1)
                jf = 1
                for j in range(0, jcut + 1):
                    if j > 0:
                        jf *= j
                    wgt = (-1) ** j * (fct // jf)
                    ta = terms_a[j]
                    tb = terms_b[j]
                    for idx in range(len(ta)):
                        tot[idx] += wgt * (a * ta[idx] - h * tb[idx])
                vals = [(vp(l, cf) - vf, idx) for idx, cf in enumerate(tot) if cf != 0]
                m = min(vv for vv, _ in vals)
                check(m <= ml[l], "minimum valuation <= M_l (adjugate bound)")
                d = max(idx for vv, idx in vals if vv == m)
                check(d <= dl[l][2], "last minimal degree <= d_l")
                worst_m = max(worst_m, m)
                worst_d = max(worst_d, d)
                hist[d] = hist.get(d, 0) + 1
        emit("l=" + str(l) + ": coefficient decay v >= B_j checked (both columns through jcut, all classes); normalized series for 12 pairs x "
             + str(l2) + " classes: max m=" + str(worst_m) + " (M_l=" + str(ml[l]) + "), max d=" + str(worst_d)
             + " (d_l=" + str(dl[l][2]) + "), d histogram " + str(sorted(hist.items())))
    nodes = [Fraction(t) for t in (0, 1, 3, 7, 12)]
    deg = len(nodes) - 1
    for big_n in range(0, 13):
        dd = Fraction(0)
        for i, ti in enumerate(nodes):
            den = Fraction(1)
            for jx, tj in enumerate(nodes):
                if jx != i:
                    den *= ti - tj
            dd += ti ** big_n * Fraction(den.denominator, den.numerator)
        m = big_n - deg
        if m < 0:
            check(dd == 0, "divided difference vanishes below degree d")
        else:
            hcur = [Fraction(1)] + [Fraction(0)] * m
            for tv in nodes:
                new = [Fraction(0)] * (m + 1)
                for kk in range(m + 1):
                    acc = Fraction(0)
                    for ee in range(kk + 1):
                        acc += tv ** ee * hcur[kk - ee]
                    new[kk] = acc
                hcur = new
            check(dd == hcur[m], "divided difference of t^N is h_{N-d}")
    emit("divided difference of t^N on nodes 0,1,3,7,12 equals h_{N-4} (0 for N<4), N<=12: ok")
    worst = Fraction(0)
    arg = None
    for u in sorted(step2):
        bl = step2[u]
        rhs = 578 * u * u.bit_length()
        check(bl <= rhs, "step-2 cutoff 578 U floor(log2 2U)")
        ratio = Fraction(bl, u * u.bit_length())
        if ratio > worst:
            worst = ratio
            arg = u
    emit("step 2: bitlen(4U D_{64U-1}) <= 578 U floor(log2 2U) for 1<=U<=" + str(max(step2)) + "; max ratio "
         + dec(worst, 2) + " at U=" + str(arg) + " (so k<64U forces h(q) < 578 U log2(2U))")
    for u in range(1, 1025):
        nn = 4 * u
        cnt = 4 * sum(nn // a for a in range(1, nn + 1))
        check(cnt <= 16 * u * (1 + nn.bit_length()), "signed pair count")
    emit("signed pairs #{(a,h): ah != 0, |ah| <= 4U} = 4 sum_{a<=4U} floor(4U/a) <= 16U(1+bitlen(4U)) for U<=1024: ok")
    first = None
    for t in range(2, 61, 2):
        holds = 2 ** (t >> 1) >= 16 * (t + 3)
        if holds and first is None:
            first = t
        if first is not None:
            check(holds, "tower threshold monotone")
    check(first == 18, "tower threshold example")
    emit("tower example c=1/8, alpha=1/2: c*alpha*H^alpha >= log2(H/c) at H=2^t holds for even t>=18, fails at t=16")
    emit("near-hit valuations max_{64<=k<=2600} v_l(aD_k + hD_{k-1}) (argmax k):")
    forms = [(1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (1, -2), (1, -7), (7, -1)]
    for l in (2, 3, 5):
        parts = []
        for a, h in forms:
            best = -1
            bk = None
            for k in range(64, K_STORE + 1):
                if (a, h) in ((1, -7), (7, -1)) and k % 2:
                    continue
                val = vp(l, a * D[k] + h * D[k - 1])
                if val > best:
                    best = val
                    bk = k
            parts.append("(" + str(a) + "," + str(h) + "):" + str(best) + "@" + str(bk))
        emit("  l=" + str(l) + ": " + " ".join(parts))
    for k in range(2, K_STORE + 1):
        check(vp(3, D[k] + D[k - 1]) == vp(3, k), "3-adic add")
        check(vp(3, D[k] - D[k - 1]) == vp(3, k * k - 1), "3-adic sub")
        check(vp(5, D[k] + D[k - 1]) == vp(5, k), "5-adic add")
        check(vp(5, D[k] - D[k - 1]) == vp(5, k * k - 1), "5-adic sub")
        if k % 2 == 0 and k >= 4:
            check(vp(5, D[k] - 7 * D[k - 1]) == vp(5, k - 2), "5-adic minus seven")
        if k % 2 == 0:
            check(vp(5, 7 * D[k] - D[k - 1]) == vp(5, k + 2), "5-adic seven minus")
    emit("3-adic v3(D_k+D_{k-1}) = v3(k), v3(D_k-D_{k-1}) = v3(k^2-1) (kernel-verified in repo) re-checked 2<=k<=2600: ok")
    emit("5-adic analogues v5(D_k+D_{k-1}) = v5(k), v5(D_k-D_{k-1}) = v5(k^2-1), v5(D_k-7D_{k-1}) = v5(k-2), v5(7D_k-D_{k-1}) = v5(k+2)")
    emit("  checked for 2<=k<=2600 (even k for last two, k=2 zero excluded for minus seven); general proof in note")
    best = {}
    for name, fn in (("D_k-7D_{k-1}", lambda k: D[k] - 7 * D[k - 1]), ("7D_k-D_{k-1}", lambda k: 7 * D[k] - D[k - 1])):
        bv = -1
        bk = None
        for k in range(4, K_STORE + 1, 2):
            val = vp(3, fn(k))
            if val > bv:
                bv = val
                bk = k
        best[name] = (bv, bk)
    check(vp(3, 7 * D[14] - D[13]) == 7, "v3(7D_14 - D_13) = 7")
    emit("3-adic +-7 forms: max v3 over even 4<=k<=2600: " + " ".join(n + ":" + str(b[0]) + "@" + str(b[1]) for n, b in best.items())
         + "; v3(7D_14-D_13) = 7")
    emit("B3 payoff comparison: #{(i,j): j<=X, i^2>=j, L(i,j)>=j-d}")
    fib_n = 4 * 1200 + 200
    fw = fibonacci_word(fib_n)
    prev, cur = [0], [0, 1]
    for n in range(1, 16):
        lhs, rhs = cur + prev, prev + cur
        check(lhs[:-2] == rhs[:-2] and lhs[-2:] != rhs[-2:], "Fibonacci prefix swap")
        check(fw[1:1 + len(lhs)] == lhs, "Fibonacci first block")
        check(fw[1 + len(cur):1 + len(cur) + len(rhs)] == rhs, "Fibonacci second block")
        prev, cur = cur, lhs
    emit("Fibonacci prefix swap and both actual occurrences: 1<=n<=15")
    fst = lag_stats(fw, fib_n, 1200, 3, 0, None)
    est = results[2][1]
    check(fst["b3"][(300, 0)] < fst["b3"][(600, 0)] < fst["b3"][(1200, 0)], "Fibonacci counts increase")
    check(est["b3"][(1200, 0)] == 0, "no e base-2 pair with i^2>=j and L>=j up to 1200")
    for d in (0, 2):
        emit("  d=" + str(d) + ": e base 2 " + " ".join("X=" + str(xx) + ":" + str(est["b3"][(xx, d)]) for xx in (300, 600, 1200))
             + " | Fibonacci word " + " ".join("X=" + str(xx) + ":" + str(fst["b3"][(xx, d)]) for xx in (300, 600, 1200)))
    emit()


# ------------------------------------------------------------------ main

def main():
    raw = audit_source()
    audit_checks = CHECKS
    emit("PHASE 65 W1 E2 VERIFIER (exact int/Fraction; variable lags, general denominators)")
    emit("source_bytes=" + str(len(raw)) + " audit=ok (ASCII, LF only, no float/complex, no true division, no assert, imports ast/sys/fractions)")
    emit()
    section_pade()
    section_sweep()
    section_gf469()
    section_b1()
    cases, needed = section_b2_constants()
    exact_needed = {}
    bound_needed = {}
    for key in needed:
        if key <= 20000:
            exact_needed[key] = None
        bound_needed[key] = None
    ktab = {}
    for b in (2, 4, 6, 10):
        for e10 in (3, 4, 5):
            ktab[(b, e10)] = 4 * b ** (10 ** e10)
    exact, bound, step2, kres = big_pass(exact_needed, bound_needed, 256, list(ktab.values()))
    for key, val in exact.items():
        if key in bound:
            check(val.bit_length() <= bound[key], "block-product bound dominates bitlen D")
    section_b2_tables(cases, exact, bound, kres, ktab)
    results = section_b2_data()
    section_b3(results, step2)
    emit("ALL CHECKS PASSED: " + str(CHECKS - audit_checks) + " post-audit check calls")
    data = ("\n".join(OUT) + "\n").encode("ascii")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


main()
