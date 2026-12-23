"""Phase 83 Package F3: exact checker (bases, radical order four, 3-adic branch growth).

Parts
  A  GF-608 audit.  Leading constant C_orb = (1+beta) * prod K_i of the degree-d greedy-orbit
     separation.  The shortcut (1+beta)P(M)/(M-beta) equals it exactly when every other
     conjugate z satisfies |z|^2 >= 2M Re z and Re z <= M/2; Routh counts are only a sufficient
     test.  Controls: a cubic whose complex pair has Re z > 0 yet satisfies the criterion,
     golden^2 (criterion fails, real conjugate) and pentanacci (criterion fails on an exact
     disk).  The excluded set (terminating greedy orbits), the good-index statement (n or n+1
     for each nonzero digit) and its density-zero consequence on a lacunary golden proxy.
  B  One higher radical order.  Exact Pade landmark identities for x^r (leading constant
     r(r^2-1)/12), the quartic landmark of x^4 with its gcd, denominator, non-square and
     error constants, the integer inequalities and exact threshold j0 for c*k! positions,
     finite continued-fraction certificates on rational proxies (direct errors), the
     Farey-neighbour control (even n; 4|n for non-fourth-powers), and the refutation of the
     scale-by-scale Gap Lemma (exact counterexample, exhaustive convergent audit).
  C  GF-609 audit.  Exact 3-adic Hensel lifts of the partial-sum and coefficient rows of
     F(z)exp(-z), the digit-gap form of the least-representative criterion, the sparse
     (tower) growth of exceptional indices, what an all-depth bound would imply for the
     reduced denominator times the error, and separation of coefficient rows, partial sums
     and matched Pade data.

Stdlib only; integers, Fractions and exact Q(beta) arithmetic.  There is no assert statement
and no float: `python3 -I -B` and `python3 -I -B -O` print identical bytes.  Decimal is used
only for lines marked "display".  The footer counts successful `require` calls.  A finite
computation certifies the printed row and nothing else.  Inputs come from inputs.json.
"""
import json
import os
import sys
from decimal import Decimal, getcontext, ROUND_FLOOR
from fractions import Fraction as Fr
from itertools import accumulate
from math import comb, factorial, gcd, isqrt, lcm

sys.set_int_max_str_digits(0)
getcontext().prec = 60
OUT = []
NCHECK = [0]
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "inputs.json"), encoding="utf-8") as _fh:
    INP = json.load(_fh)


def say(*a):
    OUT.append(" ".join(str(t) for t in a))


def require(cond, msg="failed exact check"):
    NCHECK[0] += 1
    if not cond:
        raise ArithmeticError(msg)


def fl_dec(f, pl=4):
    """Floor of a Fraction to pl decimals, as text (exact, truncated)."""
    k = 10 ** pl
    q = (f.numerator * k) // f.denominator
    s = "-" if q < 0 else ""
    q = abs(q)
    return "%s%d.%0*d" % (s, q // k, pl, q % k)


def ce_dec(f, pl=4):
    k = 10 ** pl
    q = -((-f.numerator * k) // f.denominator)
    s = "-" if q < 0 else ""
    q = abs(q)
    return "%s%d.%0*d" % (s, q // k, pl, q % k)


def sci_floor(f, digits=4):
    """Truncated scientific notation of a positive Fraction (exact truncation)."""
    if f == 0:
        return "0"
    e = len(str(f.numerator)) - len(str(f.denominator))
    if f < Fr(10) ** e:
        e -= 1
    if f >= Fr(10) ** (e + 1):
        e += 1
    scaled = f / Fr(10) ** (e - digits + 1)
    m = scaled.numerator // scaled.denominator
    s = str(m)
    return "%s.%se%+d" % (s[0], s[1:], e)


def ln_dec(n):
    """Display only: natural logarithm of a positive integer."""
    return Decimal(n).ln()


def ceil_div(a, b):
    return -((-a) // b)


def iroot(n, r):
    """Exact floor of the r-th root of a nonnegative integer."""
    if n < 2:
        return n
    lo, hi = 0, 1 << (n.bit_length() // r + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** r <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def is_power(n, r):
    return iroot(n, r) ** r == n


def vp(n, p):
    """p-adic valuation of a nonzero integer."""
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vpq(x, p):
    """p-adic valuation of a nonzero Fraction."""
    return vp(x.numerator, p) - vp(x.denominator, p)


# ==========================================================================
# PART A.  GF-608 audit: orbit constant, excluded points, good indices
# ==========================================================================
def poly_coeffs(c):
    d = len(c)
    a = [0] * (d + 1)
    a[d] = 1
    for i, ci in enumerate(c, 1):
        a[d - i] = -ci
    return a


def pev(a, x):
    r = 0
    for k in range(len(a) - 1, -1, -1):
        r = r * x + a[k]
    return r


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def beta_enclosure(c, bits):
    a = poly_coeffs(c)
    lo, hi = Fr(1), Fr(1 + sum(abs(t) for t in c))
    require(pev(a, lo) < 0 < pev(a, hi), "no sign change for beta")
    eps = Fr(1, 2 ** bits)
    while hi - lo > eps:
        mid = (lo + hi) / 2
        if pev(a, mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def routh_rhp(a):
    """Roots in the open right half-plane of an integer polynomial (lowest degree first),
    by the exact Routh array; None if the array is singular."""
    p = [Fr(t) for t in reversed(a)]
    n = len(p) - 1
    r0, r1 = p[0::2], p[1::2]
    w = len(r0) + 1
    r0 = r0 + [Fr(0)] * (w - len(r0))
    r1 = r1 + [Fr(0)] * (w - len(r1))
    rows = [r0, r1]
    for _ in range(n - 1):
        u, v = rows[-2], rows[-1]
        if v[0] == 0:
            return None
        rows.append([(v[0] * u[k + 1] - u[0] * v[k + 1]) / v[0] for k in range(w - 1)] + [Fr(0)])
    col = [rw[0] for rw in rows[: n + 1]]
    if any(t == 0 for t in col):
        return None
    return sum(1 for i in range(n) if col[i] * col[i + 1] < 0)


def shift_poly(a, h):
    """Coefficients (lowest first) of P(x + h) for P given lowest first."""
    r = [Fr(0)]
    for coeff in reversed(a):
        nr = [Fr(0)] * (len(r) + 1)
        for i, t in enumerate(r):
            nr[i + 1] += t
            nr[i] += h * t
        nr[0] += coeff
        r = nr
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def rhp_count(a):
    """Number of roots of P with Re > 0.  When the Routh array is singular the count is taken for
    P(x - 1/64), whose roots are z + 1/64; it counts the roots of P with Re z > -1/64.  Shifting
    to the right can only enlarge the count, so this is at least the number of roots with
    Re z >= 0; a value of 1 (beta alone) therefore certifies Re z <= -1/64 for every other root.
    The count is a sufficient test for the orbit criterion, not an equivalence."""
    r = routh_rhp(a)
    if r is None:
        r = routh_rhp(shift_poly(a, Fr(-1, 64)))
        require(r is not None, "singular Routh array even after a shift")
    return r


def poly_text(c):
    d = len(c)
    out = "x^%d" % d
    for i, ci in enumerate(c, 1):
        if ci:
            k = d - i
            mon = "x^%d" % k if k > 1 else ("x" if k == 1 else "1")
            out += " %s %s" % ("-" if ci > 0 else "+", mon if abs(ci) == 1 and k else "%d%s" % (abs(ci), "" if k == 0 else " " + mon))
    return out


def part_a_constants():
    say("=== PART A. GF-608 audit: leading constant of the degree-d orbit separation ===")
    say("[A1] C_orb = (1+beta) K_2...K_d, K_i = max(M,|beta_i|,|M-beta_i|), M = floor(beta)+1.")
    say("[A1] K_i = |M-beta_i| iff |beta_i|^2 >= 2M Re beta_i and Re beta_i <= M/2 (squaring |M-z| >= M and |M-z| >= |z|).")
    say("[A1] The shortcut (1+beta)P(M)/(M-beta) equals C_orb exactly when every other conjugate satisfies both inequalities; Re <= 0 (Routh count 1 after the shift when singular) is sufficient, not necessary.")
    bits = INP["orbit_enclosure_bits"]
    rows = []
    for base in INP["bases_lhp"]:
        c = base["c"]
        a = poly_coeffs(c)
        d = len(c)
        lo, hi = beta_enclosure(c, bits)
        M = lo.numerator // lo.denominator + 1
        require(hi.numerator // hi.denominator + 1 == M, "M undecided")
        PM = pev(a, M)
        require(PM > 0, "P(M) > 0")
        require(rhp_count(a) == 1, "shortcut hypothesis (Routh) fails for " + base["name"])
        f = lambda b: (1 + b) * PM / (M - b)
        c_lo, c_hi = f(lo), f(hi)
        cint = ceil_div(c_hi.numerator, c_hi.denominator)
        require(ceil_div(c_lo.numerator, c_lo.denominator) == cint, "ceiling undecided")
        require(c_lo.numerator > (cint - 1) * c_lo.denominator, "constant not tight")
        require(cint == base["orbit_constant"], "orbit constant mismatch " + base["name"])
        rows.append((base["name"], d, M, PM, cint))
        say("  %-44s d=%d P=%-26s M=%d P(M)=%-2d C_orb in [%s, %s] -> C = %d  (sufficient test: Routh count of Re > 0 roots is 1)"
            % (base["name"], d, poly_text(c), M, PM, fl_dec(c_lo), ce_dec(c_hi, 4), cint))
    # closed form for the equal-modulus case sqrt2: C_orb = (1+sqrt2)(2+sqrt2) = 4 + 3 sqrt2
    r_lo = Fr(isqrt(2 * 10 ** 120), 10 ** 60)
    r_hi = r_lo + Fr(1, 10 ** 60)
    require(r_lo * r_lo < 2 < r_hi * r_hi, "sqrt 2 bracket")
    cl, ch = (1 + r_lo) * (2 + r_lo), (1 + r_hi) * (2 + r_hi)
    require(cl == 2 + 3 * r_lo + r_lo * r_lo and ch == 2 + 3 * r_hi + r_hi * r_hi, "expansion")
    require(cl < 4 + 3 * r_hi and ch > 4 + 3 * r_lo, "4 + 3 sqrt2 enclosed")
    s2 = [r for r in rows if r[0].startswith("sqrt2")][0]
    require(ceil_div(ch.numerator, ch.denominator) == s2[4], "closed form agrees with the Routh route")
    say("[A1] sqrt2: C_orb = (1+sqrt2)(2+sqrt2) = 4+3 sqrt2 in [%s, %s] (conjugate -sqrt2 has equal modulus; same constant as the Routh route)"
        % (fl_dec(cl), ce_dec(ch, 4)))
    # bases with a conjugate in the open right half-plane: the shortcut is invalid
    for base in INP["bases_real2"]:
        c = base["c"]
        a = poly_coeffs(c)
        lo, hi = beta_enclosure(c, bits)
        c1 = c[0]
        M = lo.numerator // lo.denominator + 1
        require(hi.numerator // hi.denominator + 1 == M, "M undecided (real2)")
        PM = pev(a, M)
        b2_lo, b2_hi = c1 - hi, c1 - lo
        require(0 < b2_lo and b2_hi < 1, "conjugate in (0,1)")
        require(rhp_count(a) == 2, "two RHP roots for the real-conjugate control")
        # K_2 = max(M, beta_2, M - beta_2) = M because 0 < beta_2 < 1 <= M - beta_2 ... and M - beta_2 < M
        require(M >= b2_hi and M >= M - b2_lo, "K_2 = M")
        true_lo, true_hi = (1 + lo) * M, (1 + hi) * M
        short_lo, short_hi = (1 + lo) * PM / (M - lo), (1 + hi) * PM / (M - hi)
        require(short_hi < true_lo, "shortcut underestimates")
        t_int = ceil_div(true_hi.numerator, true_hi.denominator)
        s_int = ceil_div(short_hi.numerator, short_hi.denominator)
        require(ceil_div(true_lo.numerator, true_lo.denominator) == t_int, "true ceiling undecided")
        require(t_int == base["orbit_constant"] and s_int == base["shortcut_constant"], "real2 constants")
        say("  %-44s d=2 P=%-26s M=%d P(M)=%-2d K_2=M: true C_orb in [%s, %s] -> C = %d; shortcut (1+beta)P(M)/(M-beta) in [%s, %s] -> %d"
            % (base["name"], poly_text(c), M, PM, fl_dec(true_lo), ce_dec(true_hi, 4), t_int,
               fl_dec(short_lo), ce_dec(short_hi, 4), s_int))
    for base in INP["bases_criterion"]:
        c = base["c"]
        a = poly_coeffs(c)
        require(len(c) == 3, "the control is a cubic")
        lo, hi = beta_enclosure(c, bits)
        M = lo.numerator // lo.denominator + 1
        require(hi.numerator // hi.denominator + 1 == M, "M undecided (criterion control)")
        require(Fr(7, 4) < lo and hi < 2 and M == 2, "beta in (7/4, 2), M = 2")
        require(all(pev(a, Fr(q)) != 0 for q in (-1, 1)), "no rational root among +-1 (constant term -1)")
        PM = pev(a, M)
        require(PM > 0, "P(M) > 0")
        # the other two roots are the roots of X^2 - s X + p with s = c1 - beta and p = c3/beta (product of all roots = c3)
        s_lo, s_hi = c[0] - hi, c[0] - lo
        p_lo, p_hi = Fr(c[2]) / hi, Fr(c[2]) / lo
        require(0 < s_lo and s_hi < Fr(1, 4) and Fr(1, 2) < p_lo, "0 < s < 1/4 and p > 1/2")
        require(s_hi * s_hi < 4 * p_lo, "the other two roots are a complex pair")
        require(p_lo > M * s_hi, "|z|^2 = p > M s = 2M Re z")
        require(s_hi <= M, "Re z = s/2 <= M/2")
        require(rhp_count(a) == 3, "Routh count of Re > 0 roots is 3 (beta and the pair), so the Re <= 0 test does not apply")
        true_lo = (1 + lo) * (M * M - M * c[0] + M * lo + Fr(c[2]) / hi)
        true_hi = (1 + hi) * (M * M - M * c[0] + M * hi + Fr(c[2]) / lo)
        short_lo, short_hi = (1 + lo) * PM / (M - lo), (1 + hi) * PM / (M - hi)
        t_int = ceil_div(true_hi.numerator, true_hi.denominator)
        s_int = ceil_div(short_hi.numerator, short_hi.denominator)
        require(ceil_div(true_lo.numerator, true_lo.denominator) == t_int and ceil_div(short_lo.numerator, short_lo.denominator) == s_int,
                "criterion-control ceilings decided")
        require(max(true_lo, short_lo) < min(true_hi, short_hi), "the two enclosures overlap (the shortcut is exact here)")
        require(true_lo.numerator > (t_int - 1) * true_lo.denominator, "criterion-control constant not tight")
        require(t_int == s_int == base["orbit_constant"], "criterion-control constant")
        say("  %-44s d=3 P=%-26s M=%d P(M)=%-2d s=2-beta in (%s, %s), p=1/beta > %s: Re z = s/2 > 0 yet |z|^2 > 2M Re z and Re z <= M/2; true C_orb in [%s, %s], shortcut in [%s, %s], both -> %d"
            % (base["name"], poly_text(c), M, PM, fl_dec(s_lo, 4), ce_dec(s_hi, 4), fl_dec(p_lo, 4), fl_dec(true_lo), ce_dec(true_hi, 4),
               fl_dec(short_lo), ce_dec(short_hi, 4), t_int))
    for base in INP["bases_complex_disk"]:
        c = base["c"]
        a = poly_coeffs(c)
        lo, hi = beta_enclosure(c, bits)
        M = lo.numerator // lo.denominator + 1
        require(hi.numerator // hi.denominator + 1 == M and M == 2 and lo > 1, "pentanacci-type: beta in (1, 2), M = 2")
        require(sum(1 for i in range(len(a) - 1) if a[i] * a[i + 1] < 0) == 1, "Descartes: one sign change, one positive root")
        require(polymul(a, [-1, 1]) == [1, 0, 0, 0, 0, -2, 1], "(X-1)P = X^6 - 2 X^5 + 1")
        rr = Fr(101, 100)
        require(2 * rr ** 5 > rr ** 6 + 1, "2 r^5 > r^6 + 1 at r = 101/100 (Rouche: five roots of X^6-2X^5+1 in |z| < r)")
        require(pev(a, Fr(1)) == -4, "1 is not a root of P")
        require(rhp_count(a) == 3, "corroboration: Routh count of Re > 0 roots is 3")
        x0, y0 = Fr(base["center"][0]), Fr(base["center"][1])
        ra = Fr(base["radius"])
        require((abs(x0) + ra) ** 2 + (abs(y0) + ra) ** 2 < 1, "the closed disk lies in |z| < 1")
        bnd = {k: sum(abs(a[j]) * comb(j, k) for j in range(k, len(a))) for k in range(2, len(a))}
        require([bnd[k] for k in (2, 3, 4, 5)] == [20, 15, 6, 1], "Taylor bounds 20 a^2 + 15 a^3 + 6 a^4 + a^5 on |z| < 1")

        def cmul(u, v):
            return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

        def cpoly(coef, z):
            res = (Fr(0), Fr(0))
            for t in reversed(coef):
                res = cmul(res, z)
                res = (res[0] + t, res[1])
            return res

        z0 = (x0, y0)
        Pz = cpoly(a, z0)
        dPz = cpoly([k * a[k] for k in range(1, len(a))], z0)
        lhs = abs(Pz[0]) + abs(Pz[1]) + sum(bnd[k] * ra ** k for k in range(2, len(a)))
        rhs = ra * max(abs(dPz[0]), abs(dPz[1]))
        require(lhs < rhs, "linear term dominates on |h| = a: P has a root in the open disk")
        require(x0 - ra > 0, "the disk lies in the open right half-plane")
        require((abs(x0) + ra) ** 2 + (abs(y0) + ra) ** 2 < 4 * (x0 - ra), "|z|^2 < 4 Re z = 2M Re z on the disk, so |M - z| < M")
        require(x0 + ra < 1 < lo, "the disk root is not beta")
        say("  %-44s d=%d P=%-26s exact disk centre %s + %s i, radius %s: |P(z0)|_1 + 20 a^2 + 15 a^3 + 6 a^4 + a^5 = %s < a max|P'(z0)| = %s; every z in the disk has |z|^2 < 4 Re z = 2M Re z, so |M-z| < M, the criterion fails and the closed form is NOT available"
            % (base["name"], len(c), poly_text(c), base["center"][0], base["center"][1], base["radius"], fl_dec(lhs, 6), fl_dec(rhs, 6)))
    say("[A1] Verdict: C_orb is exact only through K_i.  The closed form (1+beta)P(M)/(M-beta) is exact precisely under the two-inequality criterion; Re <= 0 and Routh counts are sufficient tests, and the cubic shows Re > 0 can still satisfy it.")
    say("[A1] For golden^2 the closed form gives C = 10 although the proof needs 11 (Theorem B itself is unaffected: it uses K_i).  The constant is that of this estimate; optimality for the orbit inequality is not claimed.")


class Quad:
    """Exact arithmetic in Q(beta), beta^2 = c1 beta + c2; elements are pairs (a,b) = a + b beta."""

    def __init__(self, c1, c2):
        self.c1, self.c2 = c1, c2
        self.disc = c1 * c1 + 4 * c2

    def sgn(self, a, b):
        """Sign of a + b beta, exactly."""
        x = 2 * a + b * self.c1
        y = b
        den = x.denominator * y.denominator
        X = x.numerator * (den // x.denominator)
        Y = y.numerator * (den // y.denominator)
        if X == 0 and Y == 0:
            return 0
        if X >= 0 and Y >= 0:
            return 1
        if X <= 0 and Y <= 0:
            return -1
        lhs, rhs = X * X, Y * Y * self.disc
        if lhs == rhs:
            return 0
        if X > 0:
            return 1 if lhs > rhs else -1
        return 1 if rhs > lhs else -1

    def floor(self, a, b):
        x = 2 * a + b * self.c1
        y = b
        den = x.denominator * y.denominator
        X = x.numerator * (den // x.denominator)
        Y = y.numerator * (den // y.denominator)
        if Y >= 0:
            t = isqrt(Y * Y * self.disc)
        else:
            ya = -Y
            r = isqrt(ya * ya * self.disc)
            t = -(r if r * r == ya * ya * self.disc else r + 1)
        return (X + t) // (2 * den)

    def mulb(self, a, b):
        return (b * self.c2, a + b * self.c1)

    def greedy(self, a, b):
        a2, b2 = self.mulb(a, b)
        k = self.floor(a2, b2)
        return (a2 - k, b2), k

    def nearest_dist(self, a, b, q):
        A, B = a * q, b * q
        k = self.floor(A, B)
        k2 = self.floor(2 * A, 2 * B)
        if k2 == 2 * k + 1:
            return (1 - (A - k), -B)
        return (A - k, B)


def part_a_orbits():
    say("=== PART A (continued). excluded points and the meaning of the good index ===")
    G = Quad(1, 1)
    L = INP["lacunary_golden"]
    # terminating orbits: x = beta^(-p) has digit 1 at n = p-1 and T^p x = 0
    for p in (1, 2, 5, 11):
        x = (Fr(1), Fr(0))
        for _ in range(p):
            x = (x[1] - x[0], x[0])  # (a + b beta)(beta - 1) = (b - a) + a beta, beta - 1 = 1/beta
        digits = []
        z = x
        for n in range(p + 3):
            z, k = G.greedy(*z)
            digits.append(k)
        require(digits[:p - 1] == [0] * (p - 1) and digits[p - 1] == 1 and all(t == 0 for t in digits[p:]),
                "beta^-p expansion")
        require(z == (Fr(0), Fr(0)), "terminating orbit reaches 0")
    say("[A2] The greedy expansion terminates iff some iterate T^n x is 0 (if all later digits vanish, T multiplies the state by beta each step, and boundedness forces the state to be 0).")
    say("[A2] excluded set of Theorem B: x = beta^-p has a single nonzero digit (index p-1), T^n x = 0 for n >= p, so ||q T^n x|| = 0 for all n >= p and all q: the hypothesis 'infinitely many nonzero digits' cannot be dropped (checked p = 1, 2, 5, 11).")
    # a finite digit sum need not be a greedy expansion: beta = sqrt 2, x = beta^-2 + beta^-4 = 3/4
    SQ = Quad(0, 2)
    ex = INP["sqrt2_example"]
    x2 = (Fr(ex["x"]), Fr(0))
    z = x2
    first = None
    for step in range(ex["steps"]):
        z, k = SQ.greedy(*z)
        if first is None:
            first = k
        require(z != (Fr(0), Fr(0)), "the greedy orbit of 3/4 for beta = sqrt 2 has not reached 0")
    require(Fr(1, 2) + Fr(1, 4) == x2[0] and first == 1, "3/4 = beta^-2 + beta^-4 has greedy digit 1 at index 0")
    say("[A2] A finite digit sum is terminating only when its digits are the greedy ones: for beta = sqrt 2, x = beta^-2 + beta^-4 = 3/4 has greedy digit 1 at index 0 and its greedy orbit is nonzero for all %d steps checked; it never terminates, since a finite expansion with first digit 1 has sqrt 2-coefficient >= 1/2 > 0 after grouping odd and even positions, while 3/4 has coefficient 0." % ex["steps"])
    pos = L["positions"]
    # x = sum phi^-p over positions (gaps >= 2, Zeckendorf), exact in Q(phi)
    x = (Fr(0), Fr(0))
    for p in pos:
        t = (Fr(1), Fr(0))
        for _ in range(p):
            t = (t[1] - t[0], t[0])
        x = (x[0] + t[0], x[1] + t[1])
    require(G.sgn(*x) > 0 and G.sgn(x[0] - 1, x[1]) < 0, "0 < x < 1")
    digits = []
    orbit = []
    z = x
    for n in range(pos[-1] + 1):
        orbit.append(z)
        z, k = G.greedy(*z)
        digits.append(k)
    nz = [n + 1 for n, k in enumerate(digits) if k]
    nzidx = [n for n, k in enumerate(digits) if k]
    require(nz == pos, "greedy digits of x are exactly its Zeckendorf positions")
    require(orbit[-1] == (Fr(0), Fr(0)) and z == (Fr(0), Fr(0)), "x terminates after its last digit (finite proxy of an infinite x)")
    say("[A2] control (finite proxy, not an infinite x): x = sum phi^-p, p in %s (all gaps >= 2): greedy digits are 1 exactly at n = p-1 and x terminates." % pos)
    for Q in L["Qs"]:
        delta = Fr(1, 7 * Q ** 3)
        good = []
        for n, z in enumerate(orbit):
            ok = True
            for q in range(1, Q + 1):
                d = G.nearest_dist(z[0], z[1], q)
                if G.sgn(d[0] - delta, d[1]) < 0:
                    ok = False
                    break
            if ok:
                good.append(n)
        goodset = set(good)
        # least L with beta^-L < delta, i.e. beta^L > 1/delta = 7 Q^3, exactly in Q(phi)
        pw = (Fr(1), Fr(0))
        Lq = 0
        while G.sgn(pw[0] - 7 * Q ** 3, pw[1]) <= 0:
            pw = G.mulb(*pw)
            Lq += 1
        for n in good:
            require(any(n <= m <= n + Lq - 1 for m in nzidx),
                    "a good index has a nonzero digit among the next L digits (else the state is < beta^-L < delta)")
        require(all(any(n in goodset for n in range(m - Lq + 1, m + 1)) for m in nzidx), "each nonzero digit has a good index within L steps")
        require(all(m in goodset or m + 1 in goodset for m in nzidx), "for each nonzero digit at index m, at least one of m, m+1 is good")
        say("[A3] Q=%d, delta=1/(7 Q^3), L=%d (beta^-L < delta): %d good indices among the %d states n in [0,%d] (golden orbit form), each with a nonzero digit among the next L digits (all within %d steps before one of the %d nonzero digits); for every nonzero digit index m one of m, m+1 is good; the other %d states are bad"
            % (Q, Lq, len(good), len(orbit), pos[-1], Lq - 1, len(pos), len(orbit) - len(good)))
    say("[A3] Reading: Theorem B yields at least one good index in {n, n+1} for each nonzero digit n; a good index needs a nonzero digit among the next L, so good indices lie in L shifts of the nonzero-digit support and have density 0 when that support has density 0.  The counts above are a finite measurement on a proxy, not a statement about an infinite x.")


# ==========================================================================
# PART B.  One higher radical order: x^4 for lacunary x = 1 + sum b^(-n_k)
# ==========================================================================
def Ufn(b, ns, j):
    """U_j = b^(n_j) x_j for x_j = 1 + sum_{k<=j} b^(-n_k); j is 1-based."""
    n = ns[j - 1]
    return b ** n + sum(b ** (n - ns[k]) for k in range(j))


def emin(b, rhs):
    """Least e >= 0 with b^e >= rhs."""
    e, p = 0, 1
    while p < rhs:
        p *= b
        e += 1
    return e


def pade_error_poly(r):
    """R(u) = (1+u)^r (1-(r-1)u/2) - (1+(r+1)u/2), lowest degree first."""
    binom = [Fr(comb(r, i)) for i in range(r + 1)]
    Rp = polymul(binom, [Fr(1), -Fr(r - 1, 2)])
    Rp[0] -= 1
    Rp[1] -= Fr(r + 1, 2)
    return Rp


def part_b_pade():
    say("=== PART B. one higher radical order: x^4 (r = 4) against the proved r = 2, 3 ===")
    R = INP["radical"]
    for r in R["pade_orders"]:
        Rp = pade_error_poly(r)
        kappa = Fr(r * (r * r - 1), 12)
        require(Rp[0] == 0 and Rp[1] == 0 and Rp[2] == 0, "[1/1] Pade matches through u^2")
        require(Rp[3] == -kappa and Rp[r + 1] == -Fr(r - 1, 2), "leading constant r(r^2-1)/12")
        # m = 2w - r + 3 gives (2w+r+1)(2w-r+1)^(r-1) = (m+2r-2)(m-2)^(r-1) = m^r - 2r(r-1) m^(r-2) + O(m^(r-3))
        mp = [Fr(2 * r - 2), Fr(1)]
        for _ in range(r - 1):
            mp = polymul(mp, [Fr(-2), Fr(1)])
        require(mp[r] == 1 and mp[r - 1] == 0 and mp[r - 2] == -2 * r * (r - 1), "m-expansion m^r - 2r(r-1) m^(r-2)")
        for w in range(1, 30):
            require((2 * w + r + 1) * (2 * w - r + 1) ** (r - 1) == sum(cf_ * (2 * w - r + 3) ** i for i, cf_ in enumerate(mp)),
                    "m-substitution identity")
    say("[B1] The [1/1] Pade approximant of (1+u)^r is (1+(r+1)u/2)/(1-(r-1)u/2) = (2w+r+1)/(2w-r+1) at u = 1/w, and (1+u)^r - Pade = R(u)/Q(u) with R(u) = -kappa_r u^3 + ...")
    say("[B1] kappa_r = r(r^2-1)/12, checked exactly for r = %s: %s"
        % (",".join(str(r) for r in R["pade_orders"]), ", ".join("%d:%s" % (r, Fr(r * (r * r - 1), 12)) for r in R["pade_orders"])))
    say("[B1] hence rho_r - x_{j+1}^r = kappa_r x_j^(r-3) t^3 (1+O(1/w)), t = b^(-n_{j+1}): r = 2 gives 1/(2 x_j), r = 3 gives 2, r = 4 gives 5 x_j.")
    say("[B1] With m = 2w-r+3: (2w+r+1)(2w-r+1)^(r-1) = (m+2r-2)(m-2)^(r-1) = m^r - 2r(r-1) m^(r-2) + O_r(m^(r-3)) (coefficients checked exactly for r = %s); for fixed r and large w this lies strictly between (m-1)^r and m^r." % ",".join(str(r) for r in R["pade_orders"]))
    b, ns, j = 2, [2, 6, 24, 120], 2
    n, s = ns[j - 1], ns[j]
    U = Ufn(b, ns, j)
    w = U * b ** (s - n)
    t = Fr(1, b ** s)
    xj = Fr(U, b ** n)
    require(xj == Fr(w) * t, "x_j = w t")
    u = Fr(1, w)
    for r in range(2, 7):
        rho = xj ** r * Fr(2 * w + r + 1, 2 * w - r + 1)
        Rp = pade_error_poly(r)
        Rv = sum(c * u ** i for i, c in enumerate(Rp))
        Qv = 1 - Fr(r - 1, 2) * u
        require(rho - (xj + t) ** r == xj ** r * (-Rv) / Qv, "landmark identity r=%d" % r)
        N = (2 * w + r + 1) * (2 * w - r + 1) ** (r - 1)
        k = iroot(N, r)
        require(k ** r < N < (k + 1) ** r, "landmark is not an r-th power, r=%d" % r)
    say("[B1] exact identity rho_r - x_{j+1}^r = x_j^r (-R(u))/Q(u) (verified for r = 2..6) and sandwich k^r < (2w+r+1)(2w-r+1)^(r-1) < (k+1)^r (so rho_r is not a rational r-th power; clear the Pade denominator by an r-th power) verified at the single landmark b=2, (n_j, n_{j+1}) = (6, 24), r = 2..6; the sandwich is claimed only for sufficiently large w when r is general.")


def part_b_quartic_local():
    R = INP["radical"]
    gset, cases = set(), 0
    for b in R["sweep_bases"]:
        for ns in R["sweep_positions"]:
            for j in range(1, len(ns) - 1):
                n, s, v = ns[j - 1], ns[j], ns[j + 1]
                if not (n >= 2 and s - n >= 2):
                    continue
                U = Ufn(b, ns, j)
                w = U * b ** (s - n)
                require(w > 16, "w > 16 (u < 1/16) under n >= 2, s-n >= 2: w >= (b^2+1) b^2 >= 20")
                t = Fr(1, b ** s)
                xj = Fr(U, b ** n)
                u = Fr(1, w)
                rho = xj ** 4 * Fr(2 * w + 5, 2 * w - 3)
                diff = rho - (xj + t) ** 4
                require(diff == xj * t ** 3 * (10 + 10 * u + 3 * u * u) / (2 - 3 * u), "quartic landmark identity")
                require(5 * t ** 3 < diff < Fr(25, 2) * t ** 3, "5 t^3 < rho - x_{j+1}^4 < 12.5 t^3")
                fu = (10 + 10 * u + 3 * u * u) / (2 - 3 * u)
                require(5 < fu < Fr(25, 4) and (10 + 10 * Fr(1, 16) + 3 * Fr(1, 256)) / (2 - Fr(3, 16)) < Fr(25, 4), "5 < (10+10u+3u^2)/(2-3u) < 25/4 for 0 < u < 1/16")
                require(gcd(U, b) == 1 and U % b == 1, "U = 1 mod b")
                require(gcd(2 * w + 5, 2 * w - 3) == 1, "the two odd linear factors are coprime (difference 8)")
                num, den = U ** 4 * (2 * w + 5), b ** (4 * n) * (2 * w - 3)
                g = gcd(num, den)
                require(405 % g == 0, "gcd divides 405 = 3^4 * 5")
                require(g % gcd(U ** 4, 2 * w - 3) == 0 and g % gcd(2 * w + 5, b ** (4 * n)) == 0, "gcd is the product of the two cross gcds")
                require(gcd(U ** 4, 2 * w - 3) in (1, 3, 9, 27, 81) and gcd(2 * w + 5, b ** (4 * n)) in (1, 5), "cross gcds")
                D = den // g
                require(D == rho.denominator, "reduced denominator")
                require(b ** s < w < 2 * b ** s and b ** s > 3, "b^s < w < 2 b^s and b^s > 3")
                require(b ** (s + 4 * n) < 405 * D and D < 4 * b ** (s + 4 * n), "D in (b^(s+4n)/405, 4 b^(s+4n))")
                N2 = (2 * w + 5) * (2 * w - 3)
                a2 = isqrt(N2)
                require(N2 == (2 * w + 1) ** 2 - 16 and a2 * a2 < N2 < (a2 + 1) ** 2 and 4 * w + 1 > 16, "landmark is not a square")
                if v >= 3 * s + 6:
                    require(64 * Fr(1, b ** v) <= t ** 3, "tail 64 b^-v <= b^-3s when v >= 3s+6")
                gset.add(g)
                cases += 1
    require(cases > 20, "enough cases")
    say("[B2] r = 4 local facts on %d cases (b in %s, n >= 2, s-n >= 2): identity rho - x_{j+1}^4 = x_j t^3 (10+10u+3u^2)/(2-3u) in (5 t^3, 12.5 t^3); (2w+5)(2w-3) = (2w+1)^2 - 16 is strictly between consecutive squares (rho is a non-square, hence a non-fourth-power); gcd(U^4(2w+5), b^(4n)(2w-3)) divides 405; observed gcd values %s; D in (b^(s+4n)/405, 4 b^(s+4n))."
        % (cases, R["sweep_bases"], sorted(gset)))
    bad = None
    for b in R["bad_spacing_search_bases"]:
        for n in range(1, 7):
            for ns in ([n, n + 1, n + 9], [n, n + 1, 2 * n + 7]):
                U = Ufn(b, ns, 1)
                w = U * b
                g = gcd(U ** 4 * (2 * w + 5), b ** (4 * n) * (2 * w - 3))
                if 405 % g and bad is None:
                    bad = (b, n, g)
    require(bad is not None, "a counterexample to g | 405 when s-n = 1 exists in the search box")
    say("[B2] without s-n >= 2 the gcd bound fails: b=%d, n=%d, s=n+1 gives gcd %d, which does not divide 405 (the spacing hypothesis is used)." % bad)


def part_b_thresholds():
    R = INP["radical"]
    rows = []
    for b in R["factorial_bases"]:
        for c in R["factorial_multipliers"]:
            e_I, e_II = emin(b, 128), emin(b, 2 ** 17)
            e_III, e_IV = emin(b, 10 ** 4 + 1), emin(b, ceil_div(405 ** 3, 4))
            valid = []
            for j in range(1, R["factorial_scan_to"] + 1):
                n, s, v = c * factorial(j), c * factorial(j + 1), c * factorial(j + 2)
                E = n >= 2 and s - n >= 2 and v >= 3 * s + 6
                I = s - 6 * n >= e_I
                II = s - 12 * n >= e_II
                III = s - 8 * n >= e_III
                IV = 12 * n >= e_IV
                if E and I and II and III and IV:
                    valid.append(j)
                if j == 11:
                    require((not II) and I and III and E and IV, "at j=11 exactly (II) fails: s-12n = 0")
                if j == 12:
                    require(E and I and II and III and IV, "j=12 satisfies every condition")
            j0 = valid[0]
            require(valid == list(range(j0, R["factorial_scan_to"] + 1)), "valid set is an interval to the scan end")
            rows.append((b, c, j0))
    require(all(j0 == 12 for _, _, j0 in rows), "j0 = 12 for every base and multiplier")
    # all b >= 2, all c >= 1, all j >= 12: every left side is at least c j! >= 12!, and emin(b, X) <= emin(2, X)
    ethr = max(emin(2, 128), emin(2, 2 ** 17), emin(2, 10 ** 4 + 1), emin(2, ceil_div(405 ** 3, 4)))
    require(factorial(12) >= ethr and all(emin(bb, X) <= emin(2, X) for bb in range(2, 40) for X in (128, 2 ** 17, 10 ** 4 + 1, ceil_div(405 ** 3, 4))),
            "12! exceeds every threshold and base 2 has the largest thresholds")
    for j in range(12, R["factorial_scan_to"] + 1):
        require(min((j - 5), (j - 11), (j - 7), 12) >= 1 and (j * j - 1) * factorial(j) >= 6 + 1, "factors (j-11), (j-7), (j-5), 12 are >= 1 and v-3s-6 = c j!(j^2-1) - 6 > 0")
    say("[B3] quartic conditions: (E) n>=2, s-n>=2, v>=3s+6; (I) b^(s-6n)>=128; (II) b^(s-12n)>=2^17; (III) b^(s-8n)>10^4; (IV) 4 b^(12n)>=405^3.")
    say("[B3] positions n_k = c k! (c in %s, b in %s, j <= %d): the first j with every condition is j0 = 12 in all %d families and the valid set is exactly {12,...,%d}; at j=11 only (II) fails (s-12n = 0 < 17 for b=2, 0 < 11 for b=3)."
        % (R["factorial_multipliers"], R["factorial_bases"], R["factorial_scan_to"], len(rows), R["factorial_scan_to"]))
    say("[B3] Scope: s-12n = (j-11) c j!, s-8n = (j-7) c j!, s-6n = (j-5) c j!, 12n = 12 c j! and v-3s-6 = c j!(j^2-1)-6.  For j >= 12 each of the four is >= c j! >= 12! = %d > %d, the largest threshold (b = 2; thresholds decrease with b), so (E), (I)-(IV) hold for every b >= 2, every integer c >= 1 and every j >= 12 (not only the scanned families); for j <= 11 (II) fails, so 12 is the exact first scale of this list of sufficient inequalities (a stronger argument could start earlier)." % (factorial(12), ethr))
    say("[B3] comparison: the proved cubic family has onset j >= 9 (GF-608 section 2.3) from s-9n; the quartic conditions use s-12n because the Range II bound q^2 > V^2 >= 2 D* needs b^(s-12n) >= 2^17.")


def cf_prefix(num, den, qmax):
    out = []
    h2, h1, k2, k1 = 0, 1, 1, 0
    while den:
        a = num // den
        num, den = den, num - a * den
        h, k = a * h1 + h2, a * k1 + k2
        out.append((h, k))
        h2, h1, k2, k1 = h1, h, k1, k
        if k > qmax:
            break
    return out


def exceeds(q, q1, num, den):
    """log q1 / log q > num/den  (q > 1)."""
    return q1 ** den > q ** num


def part_b_certificates():
    R = INP["radical"]
    # exponent mu = a/b is exceeded at q when the error is < q^-mu, i.e. err^b q^a < 1 (direct comparison)
    thresholds = [(21, 10), (9, 4), (5, 2), (3, 1), (11, 3)]
    for spec in R["cf_certificates"]:
        b, ns, T = spec["b"], spec["positions"], spec["tail_position"]
        U4 = Ufn(b, ns, 4)
        num, den = U4 ** 4, b ** (4 * ns[3])
        proxy = Fr(num, den)
        qtop = b ** (2 * ns[2])
        require(b ** T > 64 * (b * qtop) ** 4, "tail margin b^T > 64 (b q_max)^4 (no transfer of continued-fraction prefixes is claimed)")
        cv = cf_prefix(num, den, b * qtop)
        require(cv[-1][1] > qtop, "continued fraction runs past the last gap")
        say("[B4] certificate b=%d, positions %s, next position >= %d: proxy x_4^4 = U^4/b^%d, %d convergents until q > b^(2 n_3)."
            % (b, ns, T, 4 * ns[3], len(cv)))
        for level in (1, 2, 3):
            n, s = ns[level - 1], ns[level]
            U = Ufn(b, ns, level)
            Sp, Sq = U ** 4, b ** (4 * n)
            if level <= 2:
                v = ns[level + 1]
                require(n >= 2 and s - n >= 2 and v >= 3 * s + 6, "(E) at level %d" % level)
                require(s - 6 * n >= emin(b, 128) and s - 12 * n >= emin(b, 2 ** 17) and s - 8 * n >= emin(b, 10 ** 4 + 1)
                        and 12 * n >= emin(b, ceil_div(405 ** 3, 4)), "(I)-(IV) at level %d" % level)
                w = U * b ** (s - n)
                rho = Fr(U ** 4, b ** (4 * n)) * Fr(2 * w + 5, 2 * w - 3)
                t = Fr(1, b ** s)
                err = rho - proxy
                require(4 * t ** 3 < err < Fr(25, 2) * t ** 3, "4 t^3 < rho - y < (25/2) t^3 for the proxy y")
                Dd = rho.denominator
                Dstar = 4 * b ** (s + 4 * n)
                Vv = Fr(b ** (s - 4 * n), 128)
                require(b ** (2 * n) <= Vv < Dd < Dstar and Dstar * Dstar < b ** (3 * s), "b^(2n) <= V < D < D* < b^(3s/2)")
                require(2 * Dd * Dd * Fr(25, 2) * t ** 3 < 1 and 400 * b ** (8 * n) < b ** s, "Legendre: 2 D^2 |rho - y| < 400 b^(8n-s) < 1")
                require(Vv * Vv >= 2 * Dstar, "Range II: V^2 >= 2 D*")
                inwin, excluded = 0, []
                landmark_next = None
                for i in range(len(cv) - 1):
                    p, q = cv[i]
                    q1 = cv[i + 1][1]
                    if q >= b ** (2 * n) and q * q < b ** (3 * s):
                        inwin += 1
                        if is_power(p, 4) and is_power(q, 4):
                            excluded.append((p, q))
                        else:
                            require(q + q1 <= 2 * q * q, "|y-p/q| > 1/(q(q+q+)) >= 1/(2 q^3) in the window")
                        if (p, q) == (rho.numerator, rho.denominator):
                            landmark_next = q1
                require(excluded == [(Sp, Sq)], "the only fourth-power convergent in the window is x_j^4")
                require(landmark_next is not None and landmark_next * landmark_next > b ** (3 * s),
                        "the landmark is a convergent whose successor exceeds b^(3s/2)")
                require(b ** (s + 4 * n) < 405 * Dd and Dd < 4 * b ** (s + 4 * n) and landmark_next < Dd * Dd,
                        "landmark denominator range and q+ < D^2 (so its exponent is below 3)")
                require(landmark_next > Fr(b ** (3 * s)) / (Fr(25, 2) * Dd) - Dd, "successor: D+ > b^(3s)/((25/2) D) - D")
                dlow = Fr(b ** (2 * s - 4 * n), 50) - Dstar
                require(Fr(b ** (3 * s)) / (Fr(25, 2) * Dd) - Dd > dlow and dlow > Fr(b ** (2 * s - 4 * n), 100) and Fr(b ** (2 * s - 4 * n), 100) ** 2 > b ** (3 * s),
                        "successor chain: D+ > b^(2s-4n)/50 - 4 b^(s+4n) > b^(2s-4n)/100 > b^(3s/2)")
                require(Dd ** 3 * 4 > b ** (3 * s) and err * Dd ** 3 > 1, "(IV): D^3 > b^(3s)/4 and the landmark's own error exceeds D^-3")
                say("  window W_%d = [b^%d, b^(3*%d/2)): %d convergents; the only fourth power among them is x_j^4 (denominator b^%d); every other satisfies q + q+ <= 2q^2 (error > 1/(2q^3)); rho_j is a convergent, successor exceeds b^(3s/2) and q+ < D^2; Legendre 2 D^2 |rho - y| < 1, V^2 >= 2 D*, D+ > b^(3s)/((25/2)D) - D and D^3 |rho - y| > 1 hold exactly"
                    % (level, 2 * n, s, inwin, 4 * n))
            if level >= 2:
                ingap, counts, nonpower = 0, [0] * len(thresholds), 0
                for i in range(len(cv) - 1):
                    p, q = cv[i]
                    q1 = cv[i + 1][1]
                    if q > 1 and q * q >= b ** (3 * n) and q < b ** (2 * n):
                        ingap += 1
                        if is_power(p, 4) and is_power(q, 4):
                            continue
                        nonpower += 1
                        require(q1 < 2 * b ** (4 * n), "lattice consequence q+ < 2 b^(4n) in the gap")
                        e = abs(proxy - Fr(p, q))
                        require(e > 0, "a gap convergent differs from the proxy")
                        for ti, (a_, b_) in enumerate(thresholds):
                            if e ** b_ * q ** a_ < 1:
                                counts[ti] += 1
                require(counts[0] == 0 and counts[3] == 0 and counts[4] == 0, "no gap convergent has error below q^(-21/10) (hence none below q^-3, q^(-11/3))")
                say("  gap G_%d = [b^(3*%d/2), b^%d): %d convergents, %d not fourth powers; direct proxy error |y - p/q| < q^-mu for mu = 2.1: %d, 9/4: %d, 5/2: %d, 3: %d, 11/3: %d; all satisfy q+ < 2 b^(4n)"
                    % (level, n, 2 * n, ingap, nonpower, counts[0], counts[1], counts[2], counts[3], counts[4]))
    say("[B4] These rows are exact for the rational proxy x_4^4 only (|y - proxy| < 64 b^-T); they compare the proxy errors directly with q^-mu and certify finite rows.  No transfer of continued-fraction prefixes to y is claimed (it would need distances to the endpoints of the relevant cylinders or another explicit argument), and nothing is said about the limit j -> infinity.")


def part_b_farey():
    R = INP["radical"]
    say("[B5] Farey-neighbour control (even n): for every q0 coprime to b there is P with a reduced p0/q0 at distance exactly 1/(q0 b^(rn)) from the proxy S = P/b^(rn); its exponent against S is 1+ln(b^(rn))/ln q0, which exceeds 3 iff q0^2 < b^(rn).")
    for r in R["farey_orders"]:
        flags = []
        for b in R["farey_bases"]:
            for m in R["farey_half_n"]:
                n = 2 * m
                B = b ** (r * n)
                q0 = b ** (3 * m) + 1
                P = pow(q0, -1, B)
                p0, rem = divmod(q0 * P - 1, B)
                require(rem == 0 and gcd(p0, q0) == 1 and gcd(P, B) == 1, "Farey neighbour exists")
                require(Fr(P, B) - Fr(p0, q0) == Fr(1, q0 * B), "distance is exactly 1/(q0 B)")
                critical = q0 * q0 < B
                if r == 4:
                    require(critical, "r=4: exponent > 3")
                else:
                    require(not critical, "r<=3: exponent < 3")
                if r == 3:
                    require(q0 * q0 - B == 2 * b ** (3 * m) + 1 and B == (q0 - 1) ** 2 and Fr(1, q0 * B) > Fr(1, q0 ** 3),
                            "r=3: B = (q0-1)^2, q0^2 - B = 2 b^(3m) + 1 and the distance exceeds q0^-3")
                if r == 4 and n % 4 == 0:
                    sq = isqrt(q0)
                    require(sq * sq < q0 < (sq + 1) ** 2 and sq == b ** (3 * m // 2) and gcd(p0, q0) == 1,
                            "r=4, 4 | n: q0 = (b^(3n/4))^2 + 1 is not a square, so the reduced neighbour is not a fourth power")
                flags.append(critical)
        b, m = R["farey_bases"][0], R["farey_half_n"][-1]
        n = 2 * m
        e_lo = 1 + ln_dec(b) * r * n / ln_dec(b ** (3 * m) + 1)
        say("  r=%d: q0 = b^(3n/2)+1, b in %s, even n in %s: exponent > 3 in %s of %d cases; at b=%d, n=%d the exponent is %s (display), the limit along even n is 1+2r/3 = %s"
            % (r, R["farey_bases"], [2 * m_ for m_ in R["farey_half_n"]], "all" if all(flags) else "none", len(flags), b, n,
               str(e_lo.quantize(Decimal("0.0001"), rounding=ROUND_FLOOR)), fl_dec(1 + Fr(2 * r, 3), 4)))
    say("[B5] So at the bottom b^(3n/2) of the gap the lattice bound |S - p/q| >= 1/(q b^(rn)) is attained by a suitable proxy numerator P: for r = 3 the distance is 1/(q0 (q0-1)^2), just above q0^-3 (exponent below 3), for r = 4 it is asymptotic to q0^(-11/3).  For 4 | n, q0 is one more than a square, hence a non-square, so the neighbour is a non-fourth-power (checked for every tested n divisible by 4).")
    say("[B5] Scope: this obstructs any gap bound that uses only the proxy denominator b^(4n) with an arbitrary numerator.  It gives no near-neighbour for the actual numerator U^4, so a proof of mu_4 = 3 needs input beyond the denominator, for instance the arithmetic of U^4 modulo b^(4n).")


def part_b_exponents():
    R = INP["radical"]
    say("[B6] lower-bound exponents of the quartic landmark for n_k = k! (display; (3s ln b - ln 12.5)/((s+4n) ln b + ln 4); converge to 3 only as j -> infinity):")
    for b in R["exponent_table_bases"]:
        parts = []
        lnb = ln_dec(b)
        for j in R["exponent_table_j"]:
            n, s = factorial(j), factorial(j + 1)
            val = (3 * s * lnb - Decimal(25).ln() + Decimal(2).ln()) / ((s + 4 * n) * lnb + Decimal(4).ln())
            parts.append("j=%d: %s" % (j, str(val.quantize(Decimal("0.0001"), rounding=ROUND_FLOOR))))
        say("  b=%d: %s" % (b, "; ".join(parts)))
    say("[B6] Verdict: 3 <= mu_4(x^4) <= 11/3 for positions with n_{k+1}/n_k -> infinity (Paper proof, new).  The scale-by-scale Gap Lemma is refuted below; the eventual gap estimate and mu_4 = 3 remain Open.")


def gap_violators(b, n, U):
    """All reduced non-fourth-power p/q with b^(3n/2) <= q < b^(2n) and |U^4/b^(4n) - p/q| < q^-3.
    Such a p/q has error < q^-3 <= 1/(2q^2) (q >= 2), hence is a convergent of U^4/b^(4n) (Legendre), so the
    list of convergents is exhaustive."""
    num, den = U ** 4, b ** (4 * n)
    qhi = b ** (2 * n)
    out = []
    for p, q in cf_prefix(num, den, qhi):
        if q >= 2 and q * q >= b ** (3 * n) and q < qhi and gcd(p, q) == 1:
            if is_power(p, 4) and is_power(q, 4):
                continue
            if abs(num * q - p * den) * q * q < den:
                out.append((p, q))
    return out


def part_b_gap():
    R = INP["radical"]
    G = R["gap_counterexample"]
    b, ns, lev = G["b"], G["positions"], G["level"]
    n, s, v = ns[lev - 1], ns[lev], ns[lev + 1]
    U = Ufn(b, ns, lev)
    p, q = G["p"], G["q"]
    num, den = U ** 4, b ** (4 * n)
    require(n >= 2 and s - n >= 2 and v >= 3 * s + 6, "(E) at the counterexample scale")
    require(s - 6 * n >= emin(b, 128) and s - 12 * n >= emin(b, 2 ** 17) and s - 8 * n >= emin(b, 10 ** 4 + 1) and 12 * n >= emin(b, ceil_div(405 ** 3, 4)),
            "(I)-(IV) at the counterexample scale")
    require(U == 11 and p * den - q * num == 1, "168*4096 - 47*14641 = 1")
    require(gcd(p, q) == 1 and not (is_power(p, 4) and is_power(q, 4)), "168/47 is reduced and not a fourth power")
    require(b ** (3 * n) <= q * q and q < b ** (2 * n), "47 lies in [2^(9/2), 2^6)")
    require(Fr(1, q * den) < Fr(1, q ** 3) and q * q < den, "|168/47 - S| = 1/(47 * 4096) < 47^-3")
    viol = gap_violators(b, n, U)
    require(viol == [(p, q)], "exhaustive convergent audit: 168/47 is the only violator at this scale")
    say("[B7] Refutation of the all-scale Gap Lemma: b=%d, positions beginning %s (continue with ratios tending to infinity), scale n=%d, s=%d, v=%d, U=%d, S = U^4/b^(4n) = %d/%d.  (E) and (I)-(IV) hold at this scale, and %d*%d - %d*%d = 1, so |%d/%d - S| = 1/(%d*%d) < %d^-3; q = %d satisfies q^2 = %d >= b^(3n) = %d and q < b^(2n) = %d, and %d/%d is reduced and not a fourth power."
        % (b, ns, n, s, v, U, num, den, p, den, q, num, p, q, q, den, q, q, q * q, b ** (3 * n), b ** (2 * n), p, q))
    say("[B7] Exhaustiveness: a violator has error < q^-3 <= 1/(2q^2), hence is a convergent of S; the convergents of S in the gap are checked one by one and 168/47 is the only violator at this scale.")
    A = R["gap_audit"]
    rows = []
    total = bad = 0
    badlist = []
    for bb in A["bases"]:
        for n1 in range(A["n1_min"], A["n1_max"] + 1):
            for n2 in range(n1 + 1, A["n2_max"] + 1):
                total += 1
                vi = gap_violators(bb, n2, Ufn(bb, [n1, n2], 2))
                if vi:
                    bad += 1
                    badlist.append((bb, n1, n2, vi))
    require(badlist == [(2, 2, 3, [(168, 47)])], "exactly one failing two-term prefix in the audit box")
    single = 0
    for bb in A["bases"]:
        for nn in range(2, A["single_n_max"] + 1):
            require(not gap_violators(bb, nn, bb ** nn + 1), "no violator at single-term scales")
            single += 1
    fam = 0
    for bb in A["factorial_bases"]:
        for c in A["factorial_multipliers"]:
            fns = [c * factorial(k) for k in range(1, A["factorial_max_j"] + 3)]
            for j in range(1, A["factorial_max_j"] + 1):
                if fns[j - 1] >= 2:
                    require(not gap_violators(bb, fns[j - 1], Ufn(bb, fns, j)), "no violator at factorial scales j <= 5")
                    fam += 1
    say("[B7] Finite audit of the gap statement GS(b,n,U) (no non-fourth-power p/q in the gap with |S - p/q| < q^-3), exhaustive per scale: %d two-term prefixes (b in %s, %d <= n1 < n2 <= %d, scale j=2) have exactly %d failure, (b, n1, n2) = (2, 2, 3) with violator 168/47; no failure at the %d single-term scales (n = 2..%d); no failure at the %d scales j <= %d of n_k = c k! (b in %s, c in %s; these small scales do not satisfy (E), (I)-(IV))."
        % (total, A["bases"], A["n1_min"], A["n2_max"], bad, single, A["single_n_max"], fam, A["factorial_max_j"], A["factorial_bases"], A["factorial_multipliers"]))
    say("[B7] Corrected statement (Open): for a given lacunary sequence there is J such that for every j >= J no reduced non-fourth-power p/q with b^(3n/2) <= q < b^(2n) has |U^4/b^(4n) - p/q| < q^-3 (n = n_j, U = U_j).  Equivalently there is no (q,k) with b^(3n/2) <= q < b^(2n), 1 <= |k| < b^(4n)/q^2 and q U^4 + k = 0 mod b^(4n) such that p = (q U^4 + k)/b^(4n) is coprime to q and p/q is not a fourth power; the recursion U_j = 1 + b^(n_j - n_(j-1)) U_(j-1) is exact.  Whether it holds for every lacunary sequence, or only for particular families such as n_k = c k!, is not decided; the counterexample shows only that it cannot be derived scale by scale from (E), (I)-(IV).  With it, |y - S| < b^(-6n)/2 <= q^-3/2 in the gap by (I) would close the exponent at 3; neither is proved.")


# ==========================================================================
# PART C.  GF-609 audit: 3-adic branches of F(z) exp(-z), a_n = n!/(2n+1)!!
# ==========================================================================
EPS = {"c": {0: 0, 1: -1, 2: 0}, "S": {0: 0, 1: -1, 2: -1}}
KIND_NAME = {"c": "coefficient row h_n = [z^n] e^-z F", "S": "partial sum U_n = sum_{j<=n} h_j"}


def evaluate(coefficients, argument, modulus):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * argument + coefficient) % modulus
    return result


def rational_mod(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def interpolation(prime, rho, scale, digits, source):
    """Coefficients (mod prime^digits) of p^-scale G_{p,rho}(x) = sum_j (-1)^j p^-scale D_j prod_{i<j}(rho + p x - i)."""
    modulus = prime ** digits
    blocks = digits + 12
    stop = prime * blocks
    tail = 2 * prime * (blocks + 1) - 1
    require(prime ** (blocks - digits - scale + 1) > tail and prime * tail >= tail + 2 * prime, "tail precision")
    scaled = [(-1) ** j * Fr(prime) ** (-scale) * source[j] for j in range(stop)]
    guard = max(0, -min(vpq(t, prime) if t else 10 ** 9 for t in scaled))
    gp = prime ** guard
    wm = modulus * gp
    coefficients = [0] * stop
    falling = [1]
    for j, value in enumerate(scaled):
        weight = rational_mod(gp * value, wm)
        for i, coefficient in enumerate(falling):
            coefficients[i] = (coefficients[i] + weight * coefficient) % wm
        falling = [((rho - j) * x + prime * y) % wm for x, y in zip(falling + [0], [0] + falling)]
    require(all(x % gp == 0 for x in coefficients), "integral normalization")
    return [x // gp for x in coefficients]


def hensel_lifts(coefficients, prime, digits, first):
    derivative = [i * x for i, x in enumerate(coefficients) if i]
    require(evaluate(derivative, first, prime) != 0, "simple root")
    history = [first]
    modulus = prime
    for _ in range(1, digits):
        root = history[-1]
        nm = modulus * prime
        residue = evaluate(coefficients, root, nm)
        require(residue % modulus == 0, "previous lift")
        slope = evaluate(derivative, root, prime)
        digit = (-(residue // modulus) * pow(slope, -1, prime)) % prime
        lifted = root + digit * modulus
        direct = [root + j * modulus for j in range(prime) if evaluate(coefficients, root + j * modulus, nm) == 0]
        require(direct == [lifted], "unique next lift (no Hensel branching)")
        history.append(lifted)
        modulus = nm
    return history


def ilog3(x):
    k = 0
    while 3 ** (k + 1) <= x:
        k += 1
    return k


def series_data(lim, stop, chk):
    wallis = [Fr(1)]
    for n in range(1, stop + 1):
        wallis.append(wallis[-1] * Fr(n, 2 * n + 1))
        require(wallis[-1] == Fr(2 ** n, (2 * n + 1) * comb(2 * n, n)), "Wallis coefficient")
    for m in range(0, chk + 1):
        require(vpq(wallis[m], 3) >= -ilog3(2 * m + 1) and vpq(wallis[m], 3) <= 0, "v_3(a_m) >= -floor(log_3(2m+1))")
        require(vpq(wallis[m], 2) == vp(factorial(m), 2), "v_2(a_m) = v_2(m!)")
    cum = list(accumulate(wallis))
    exp = [Fr((-1) ** n, factorial(n)) for n in range(lim + 1)]
    h = []
    for n in range(lim + 1):
        rhs = exp[n] + ((n - 2) * h[n - 1] if n >= 1 else 0) + (h[n - 2] if n >= 2 else 0)
        h.append(rhs / (2 * n + 1))
        require(h[n] == sum(exp[j] * wallis[n - j] for j in range(n + 1)) and h[n] != 0, "h_n recurrence and convolution")
    sums = list(accumulate(h))
    for n in range(lim + 1):
        require(sums[n] > 0 and sums[n] == sum(exp[j] * cum[n - j] for j in range(n + 1)), "U_n convolution, positivity")
    return wallis, cum, exp, h, sums


def build_branches(A, wallis, cum):
    L = A["digits_in_m"]
    sources = {"c": wallis, "S": cum}
    branches = []
    for kind in ("c", "S"):
        for rho in (0, 1, 2):
            eps = EPS[kind][rho]
            co = interpolation(3, rho, eps, L, sources[kind])
            require(any(x % 3 for x in co), "content valuation is exactly eps")
            roots = []
            for first in range(3):
                if evaluate(co, first, 3) == 0:
                    path = hensel_lifts(co, 3, L, first)
                    roots.append(path[-1])
            pub = A["gf604_published"][kind].get(str(rho), [])
            M28 = 3 ** A["published_digits"]
            require(sorted(x % M28 for x in roots) == sorted(pub), "roots reproduce the published GF-604 residues")
            for xi in roots:
                alpha = rho + 3 * xi
                branches.append({"kind": kind, "rho": rho, "eps": eps, "xi": xi, "alpha": alpha, "coef": co, "digits": L})
    return branches


def digits3(x, count):
    out = []
    for _ in range(count):
        out.append(x % 3)
        x //= 3
    return out


def v3_direct(x):
    return vpq(x, 3)


def part_c_branches(A, h, sums, branches):
    say("=== PART C. GF-609 audit: 3-adic branches, growth of the least representatives, and what they imply ===")
    L = A["digits_in_m"]
    lim = A["direct_limit"]
    say("[C1] Exact Hensel lifts through 3^%d in m (3^%d in n) of the four partial-sum and the three coefficient-row branches; every lift is unique (unit derivative, no branching); the residues modulo 3^%d in the m-variable reproduce the seven published GF-604 values at p = 3 (the other three of the ten published residues are at p = 2)."
        % (L, L + 1, A["published_digits"]))
    byrow = {}
    for br in branches:
        byrow.setdefault((br["kind"], br["rho"]), []).append(br)
    for kind, X in (("c", h), ("S", sums)):
        classes = set()
        for n in range(1, lim + 1):
            rho = n % 3
            m = (n - rho) // 3
            pred = EPS[kind][rho]
            for br in byrow.get((kind, rho), []):
                if (br["xi"] - m) % 3 == 0:
                    require(m != br["xi"], "m is not a root")
                    pred = EPS[kind][rho] + vp(abs(m - br["xi"]), 3)
                    classes.add(n % 9)
            real = v3_direct(factorial(n) * X[n])
            require(real == pred, "direct 3-adic valuation of n! X_n equals the branch prediction")
        say("  %s: branch classes n mod 9 = %s; v_3(n! X_n) from the lifted roots equals the direct exact valuation for every 1 <= n <= %d"
            % (KIND_NAME[kind], sorted(classes), lim))
    sbr = [b for b in branches if b["kind"] == "S"]
    cbr = [b for b in branches if b["kind"] == "c"]
    require(sorted(b["alpha"] % 9 for b in sbr) == [3, 6, 7, 8] and sorted(b["alpha"] % 9 for b in cbr) == [2, 5, 7], "branch classes")
    return sbr, cbr


def plateau_table(br, L):
    """r_k, nonzero digit positions, and exact critical slopes sigma_k = (k+theta)/r_k, theta = eps-1."""
    alpha = br["alpha"] % 3 ** (L + 1)
    dg = digits3(alpha, L + 1)
    theta = br["eps"] - 1
    r = {k: alpha % 3 ** k for k in range(2, L + 2)}
    nz = [i for i, d in enumerate(dg) if d]
    lam = {}
    for k in range(2, L + 2):
        prior = [i for i in nz if i < k]
        lam[k] = prior[-1]
        require(r[k] >= 3 ** lam[k] and r[k] < 3 ** (lam[k] + 1), "3^lambda(k) <= r_k < 3^(lambda(k)+1)")
        require(k == 2 or r[k] >= r[k - 1], "r_k is nondecreasing")
    sig = {k: Fr(k + theta, r[k]) for k in r}
    return dg, r, nz, lam, sig, theta


def part_c_growth(A, branches, sbr):
    L = A["digits_in_m"]
    say("[C2] Digit-gap criterion (Paper proof, Section 4 of README): with nonzero ternary digits of alpha at positions l_0 < l_1 < ..., r_k = rho_i on the plateau (l_i, l_{i+1}], 3^(l_i) <= rho_i < 3^(l_i + 1), and a slope-c hit exists at depth k iff c r_k <= k + eps - 1; testing the last k of a plateau gives the exact plateau criterion l_(i+1) >= c rho_i - (eps - 1).")
    names = {3: "n=3 mod 9", 6: "n=6 mod 9", 7: "n=7 mod 9", 8: "n=8 mod 9"}
    for br in sbr:
        dg, r, nz, lam, sig, theta = plateau_table(br, L)
        best = max(sig.items(), key=lambda kv: kv[1])
        tails = []
        for K in (2, 4, 8, 16, 32, 64):
            tails.append("%d:%s" % (K, fl_dec(max(v for k, v in sig.items() if k >= K), 4)))
        kappas = []
        for K in (4, 8, 16, 32, 64):
            kappas.append("%d:%s" % (K, fl_dec(min(Fr(r[k], k) for k in range(K, L + 2)), 2)))
        runs = [nz[i + 1] - nz[i] - 1 for i in range(len(nz) - 1)]
        say("  %s (eps=%d): nonzero digits %d of %d, longest zero run %d; best critical slope max_k (k+eps-1)/r_k = %s at k=%d; sup_{k>=K} for K in {%s}; min_{K<=k<=%d} r_k/k for K in {%s}"
            % (names[br["alpha"] % 9], br["eps"], len(nz), L + 1, max(runs), fl_dec(best[1], 4), best[0], ", ".join(tails), L + 1, ", ".join(kappas)))
        require(max(runs) <= 6, "longest zero run is short on the lifted prefix")
        # a tail of one more digit cannot hold a hit for K >= 4: sup_{k>=4} sigma_k < 1/4 on this branch
        require(max(v for k, v in sig.items() if k >= 4) < Fr(1, 4), "critical slopes below 1/4 beyond depth 4 on the lifted prefix")
    R = min(br["alpha"] % 3 ** (L + 1) for br in sbr)
    say("[C2] least final representative R = min over the four partial-sum branches of r_%d = alpha mod 3^%d (n-variable): %s (F2 value R = 2833509226200330599497523396283205338268453918561028500097495)" % (L + 1, L + 1, R))
    require(R == 2833509226200330599497523396283205338268453918561028500097495, "R agrees with the Phase 82 value")


def part_c_tower(A, sbr):
    L = A["digits_in_m"]
    say("[C3] Sparse exceptional indices (Paper proof): for positive slope-c hits n < n' on one branch, put k = ceil(c n) - (eps-1); then n and n' are both congruent to the branch root modulo 3^k, so n' >= n + 3^k >= 3^k (a tower), with no finite exception.  Finite data (all hits below R: a hit n < R has exact depth < %d, since depth >= %d forces n >= r_%d >= R):" % (A["digits_in_m"] + 1, A["digits_in_m"] + 1, A["digits_in_m"] + 1))
    for sl in A["slopes"]:
        c = Fr(sl)
        row = []
        for br in sbr:
            dg, r, nz, lam, sig, theta = plateau_table(br, L)
            hits = set()
            for k in range(2, L + 2):
                cutoff = (Fr(k + theta) / c)
                cutoff = cutoff.numerator // cutoff.denominator
                n = r[k]
                while n <= cutoff:
                    hits.add(n)
                    n += 3 ** k
            hs = sorted(hits)
            for a_, b_ in zip(hs, hs[1:]):
                # a_ and b_ are plateau-end hits of the form r_k when k is large; check the tower inequality
                ca = c * a_
                exponent = -((-ca.numerator) // ca.denominator) - theta
                require(b_ >= 3 ** exponent, "tower inequality n' >= 3^(ceil(c n)-theta) on the lifted range")
            if len(hs) <= 6:
                row.append("%d:%s" % (br["alpha"] % 9, hs if hs else "[]"))
            else:
                row.append("%d:%d hits, largest %d" % (br["alpha"] % 9, len(hs), hs[-1]))
        say("  slope %s: hits n < R by branch (n mod 9 : hits) -> %s" % (sl, "; ".join(row)))
    say("[C3] Every pair of consecutive hits on a branch satisfies the tower inequality (the proof of the inequality needs no finite exception, and consecutive pairs give all pairs); the four ordered hit sets may be finite or infinite; for slopes 1/2 and 1/4 the only hit below R is n = 3 and for slope 1/10 the hits are n = 3 and 6; beyond n = R the finite lift does not exclude the hits of the next paragraph.")


def part_c_finite_lift(A, branches, sbr):
    L = A["digits_in_m"]
    say("[C4] A finite lift cannot settle the eventual claim, but it excludes explicit candidates (Paper proof + exact controls).  For a prefix r_K: a hit of depth k >= K is an index n >= r_k >= r_K with c n <= k + eps - 1, so no continuation gives a hit of depth k with K < k < c r_K - (eps - 1), and an index not congruent to r_K modulo 3^K is not a hit of depth >= K:")
    for br in sbr:
        dg, r, nz, lam, sig, theta = plateau_table(br, L)
        rl = r[L + 1]
        parts = []
        for sl in A["slopes"][:3]:
            c = Fr(sl)
            need = c * rl
            b1 = -((-need.numerator) // need.denominator) - theta
            parts.append("c=%s: every hit of depth > %d has n >= r_%d (%d digits) and depth >= %d, so the digits %d..%d of alpha vanish (a zero run of length >= %s) and every depth strictly between %d and %d is excluded for every continuation"
                         % (sl, L + 1, L + 1, len(str(rl)), b1, L + 1, b1 - 1, "10^%d" % (len(str(b1 - L - 1)) - 1), L + 1, b1))
        say("  branch n=%d mod 9: %s" % (br["alpha"] % 9, "; ".join(parts)))
    # materialised control with the real prefix of depth K
    K = A["control_prefix_depth"]
    c = Fr(A["control_slope"])
    for br in sbr:
        theta = br["eps"] - 1
        rK = br["alpha"] % 3 ** K
        b1 = max(K, -((-(c * rK).numerator) // (c * rK).denominator) - theta)
        n1 = rK
        n2 = rK + 3 ** b1
        b2 = max(b1 + 1, -((-(c * n2).numerator) // (c * n2).denominator) - theta)
        a_trunc = rK + 3 ** b1 + 3 ** b2
        require(a_trunc % 3 ** K == br["alpha"] % 3 ** K, "control agrees with the true branch modulo 3^K")
        v1, v2 = b1, b2
        for nn, bb in ((n1, b1), (n2, b2)):
            diff = a_trunc - nn
            pw = 3 ** bb
            require(diff % pw == 0 and (diff // pw) % 3 != 0, "exact 3-adic depth of n - alpha+")
        require(c * n1 <= v1 + theta and c * n2 <= v2 + theta, "both are slope-c hits")
        dgs = digits3(a_trunc, 3)
        say("  control (branch n=%d mod 9, K=%d, c=%s): alpha+ = r_K + 3^%d + 3^%d + ... agrees with the true alpha modulo 3^%d; hits n1=%d (depth %d) and n2=r_K+3^%d (depth %d, %d digits), both with c n <= v_3(n-alpha+)+eps-1; the pattern continues with b_(i+1) >= ceil(c n_i)-eps+1"
            % (br["alpha"] % 9, K, A["control_slope"], b1, b2, K, n1, v1, b1, v2, len(str(n2))))
        alpha_minus = rK + sum(3 ** i for i in range(K, 60))
        for k in range(K + 1, 60):
            rk = alpha_minus % 3 ** k
            require(Fr(rk) * c > Fr(k + theta), "alpha- (all later digits 1): strict inequality c r_k > k+eps-1 for K < k < 60")
            require(rk == rK + (3 ** k - 3 ** K) // 2, "r_k = r_K + (3^k - 3^K)/2 for alpha-")
        # induction for every k > K: the base case and c 3^k >= 1 (each step raises c r_k by at least the 1 that k + theta gains)
        require(c * (rK + 3 ** K) > K + 1 + theta and c * 3 ** (K + 1) >= 1, "alpha-: base case k = K+1 and increments c 3^k >= 1 for k >= K+1")
        require(alpha_minus % 3 ** K == br["alpha"] % 3 ** K, "alpha- agrees with the true prefix")
    say("[C4] Same finite prefix, two continuations: alpha- (digits 1 after K) has r_k = r_K + (3^k - 3^K)/2 and no slope-c hit at depth > K (base case plus increments c 3^k >= 1); alpha+ (e_1 >= max(K, ceil(c r_K) - theta), e_(i+1) >= max(e_i + 1, ceil(c n_i) - theta), n_i = r_K + sum_(j<=i) 3^(e_j)) has infinitely many hits n_i, whose exact distance valuation is e_(i+1), growing as a tower.  Both are compatible with the prefix, so a lift to 3^%d does not decide the eventual behaviour of the actual root, which is fixed by its interpolation."
        % (L + 1))
    # Haar measure (Borel-Cantelli)
    Nt = A["borel_cantelli_terms"]
    res = []
    for sl in A["slopes"][:3]:
        c = Fr(sl)
        part = sum(Fr(min(3 ** k, max(0, (Fr(k - 1) / c).numerator // (Fr(k - 1) / c).denominator + 1)), 3 ** k) for k in range(2, Nt + 1))
        closed = Fr(1, 4) / c + Fr(1, 6)
        require(part < closed, "partial sum below the closed-form bound sum_(k>=2) ((k-1)/c + 1)/3^k = 1/(4c) + 1/6")
        res.append("c=%s: sum_{k=2..%d} min(3^k, max(0, floor((k-1)/c)+1))/3^k = %s < 1/(4c) + 1/6 = %s" % (sl, Nt, fl_dec(part, 4), closed))
    say("[C4] Haar control: the set {alpha : r_k <= (k+theta)/c} has measure min(3^k, max(0, floor((k+theta)/c)+1))/3^k, which has summable tail (theta <= -1, so the partial sums above, taken at theta = -1, bound every branch: %s); by Borel-Cantelli almost every alpha has only finitely many slope-c hits, and a countable sequence of positive slopes tending to zero gives the conclusion for all positive slopes almost everywhere: the claim is expected, and false only on a null set of Liouville-type 3-adic numbers." % "; ".join(res))
    say("[C4] Algebraic alpha in Z_3 outside the nonnegative integers: for its integer minimal polynomial P, P(n) = (n - alpha) Q(n, alpha) with Q integral (divided difference), so v_3(n - alpha) <= v_3(P(n)) <= log_3|P(n)| = O(log n) (P(n) is a nonzero integer of size O(n^deg P)); every rational alpha = a/b likewise has v_3(n - a/b) <= v_3(bn - a) <= log_3(b n + |a|).  Hence for every c > 0 only finitely many slope-c hits.  A violation needs |n - alpha|_3 <= 3^(-c n), far stronger than any polynomial Liouville condition.  None of this classifies the four actual roots.")


def part_c_hensel(A, sbr):
    L = A["digits_in_m"]
    say("[C5] Where the obstruction sits (exact on the lifted prefixes), for the normalized interpolation H = 3^(-eps) G with unit derivative at the simple root xi in the m-variable: with m_i = [xi]_i = xi mod 3^i, v_3(H(m_i)) = v_3(m_i - xi), so v_3(H(m_i)) - i is exactly the number of initial zero digits of xi starting at digit i, and the lifted digit xi_i = -(H(m_i)/3^i)/H'(xi) mod 3 is unique (no carries, no branching).  Deciding that many digits vanish needs an estimate of H at the integer m_i, a valuation of the same kind as the original problem.")
    total = 0
    for br in sbr:
        co, xi = br["coef"], br["xi"]
        modulus = 3 ** L
        for i in range(1, L - 8):
            mi = xi % 3 ** i
            val = evaluate(co, mi, modulus)
            first_nz = next(j for j in range(i, L) if (xi // 3 ** j) % 3)
            require(val != 0 and vp(val, 3) == first_nz, "v_3(H(m_i)) = position of the next nonzero digit of xi")
            total += 1
    say("[C5] verified v_3(H(m_i)) = first nonzero digit position >= i (so v_3(H(m_i)) - i is the zero run from digit i) for %d (branch, i) pairs with the normalized series, i < %d.  The proven bound on the 3-adic size of the index-j summand of the Tate series is floor(j/3) - floor(log_3(2j+1)) before subtracting eps (v_3(j!) >= floor(j/3) and v_3(a_j) >= -floor(log_3(2j+1)))." % (total, L - 8))


def alt_bounds(terms):
    total, last = sum(terms), terms[-1]
    return tuple(sorted((total, total - last)))


def arctan_bounds(den, count):
    return alt_bounds([Fr((-1) ** j, (2 * j + 1) * den ** (2 * j + 1)) for j in range(count)])


def target_enclosure(A, cum):
    """Rational enclosure of pi/(2e): Machin + alternating Taylor series, cross-checked by Wallis."""
    t = Fr(1, 5)
    for _ in range(2):
        t = 2 * t / (1 - t * t)
    require((t - Fr(1, 239)) / (1 + t / 239) == 1, "Machin tangent identity: tan(4 atan(1/5) - atan(1/239)) = 1")
    first, second = A["machin_terms"]
    a_lo, a_hi = arctan_bounds(5, first)
    b_lo, b_hi = arctan_bounds(239, second)
    pi_lo, pi_hi = 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo
    e_lo, e_hi = alt_bounds([Fr((-1) ** j, factorial(j)) for j in range(A["exp_terms"][0])])
    require(0 < pi_lo < pi_hi and 0 < e_lo < e_hi, "positive enclosures")
    lo, hi = pi_lo * e_lo / 2, pi_hi * e_hi / 2
    D = 400
    w_lo, w_hi = e_lo * cum[D], e_hi * (cum[D] + Fr(1, 2 ** D))
    require(max(lo, w_lo) < min(hi, w_hi), "Machin and Wallis enclosures overlap")
    require(hi - lo < Fr(1, 10 ** 100), "enclosure narrower than 1e-100")
    return lo, hi


def digit_sum(n, base):
    t = 0
    while n:
        t += n % base
        n //= base
    return t


def sci_ceil(f, digits=4):
    """Rounded-up scientific notation of a positive Fraction (a valid strict upper bound for printing)."""
    if f == 0:
        return "0"
    e = len(str(f.numerator)) - len(str(f.denominator))
    if f < Fr(10) ** e:
        e -= 1
    if f >= Fr(10) ** (e + 1):
        e += 1
    scaled = f / Fr(10) ** (e - digits + 1)
    m = -((-scaled.numerator) // scaled.denominator)
    if m >= 10 ** digits:
        m //= 10
        e += 1
    t = str(m)
    return "%s.%se%+d" % (t[0], t[1:], e)


def part_c_implication(A, sums, lo, hi):
    lim = A["direct_limit"]
    say("[C6] What an all-depth bound on r_k implies (Conditional, Section 5 of README) and what is unconditional.")
    cvals = {}
    for n in range(1, lim + 1):
        U = sums[n]
        q = U.denominator
        v3n = vp(factorial(n), 3)
        v3U = v3_direct(factorial(n) * U)
        require(vp(q, 2) == vp(factorial(n), 2), "v_2(q_n) = v_2(n!)")
        require(vp(q, 3) == max(0, v3n - v3U), "v_3(q_n) = max(0, v_3(n!) - v_3(n! U_n))")
        require(vp(factorial(n), 2) == n - digit_sum(n, 2) and 2 * v3n == n - digit_sum(n, 3), "Legendre: v_2(n!) = n - s_2(n), v_3(n!) = (n - s_3(n))/2")
        require(2 ** digit_sum(n, 2) <= n + 1 and 3 ** digit_sum(n, 3) <= 9 * n * n, "2^s_2(n) <= n+1 and 3^(s_3(n)/2) <= 3n")
        cvals[n] = Fr(v3U, n)
    parts = []
    for N0 in (1, 4, 8, 17, 40):
        parts.append("n>=%d: %s" % (N0, fl_dec(max(cvals[n] for n in range(N0, lim + 1)), 4)))
    say("  exact over 1 <= n <= %d: v_2(q_n) = v_2(n!) and v_3(q_n) = max(0, v_3(n!) - v_3(n! U_n)); realised slope max v_3(n! U_n)/n: %s"
        % (lim, "; ".join(parts)))
    # Theorem C on the actual undeformed sums with c = 1/4, off the hit set {n : v_3(n! U_n) >= c n}
    off = 0
    for n in range(1, lim + 1):
        U = sums[n]
        q = U.denominator
        v3U = v3_direct(factorial(n) * U)
        if 4 * v3U >= n:
            continue
        off += 1
        require(vp(q, 2) == n - digit_sum(n, 2), "v_2(q_n) = n - s_2(n) off the hit set")
        require(4 * vp(q, 3) > 2 * (n - digit_sum(n, 3)) - n, "v_3(q_n) > (n - s_3(n))/2 - c n for c = 1/4 off the hit set")
        require((q * 3 * n * (n + 1)) ** 4 >= 2 ** (4 * n) * 3 ** n, "q_n >= 2^n 3^((1/2-c)n)/(3n(n+1)) for c = 1/4 off the hit set")
    hits_c = [n for n in range(1, lim + 1) if 4 * v3_direct(factorial(n) * sums[n]) >= n]
    say("  Theorem C items 2 and 3 checked on the actual partial sums (T = 0, c = 1/4) for the %d indices 1 <= n <= %d off the hit set (the hits n with v_3(n! U_n) >= n/4 in this range are %s)." % (off, lim, hits_c))
    rows = []
    scan_min = None
    for n in range(1, lim + 1):
        U = sums[n]
        q = U.denominator
        e1, e2 = lo - U, hi - U
        require(e1 * e2 > 0, "error has a decided sign")
        err_lo, err_hi = sorted((abs(e1), abs(e2)))
        L1 = q * err_lo
        if n >= 5:
            require(L1 > 1, "q_n |alpha - U_n| > 1 for 5 <= n <= %d" % lim)
            scan_min = L1 if scan_min is None else min(scan_min, L1)
        else:
            require(n < 4 or q * err_hi < 1, "n = 4 is below 1")
    for n in A["error_table_n"]:
        U = sums[n]
        q = U.denominator
        e1, e2 = lo - U, hi - U
        sign = "+" if e1 > 0 else "-"
        err_lo, err_hi = sorted((abs(e1), abs(e2)))
        L1, L1h = q * err_lo, q * err_hi
        L2 = q * L1
        require(L1 > 1 or L1h < 1, "q_n |alpha - U_n| is decisively above or below 1")
        require(L1 > 1 or n < 5, "q_n |alpha - U_n| > 1 for n >= 5")
        if L1 > 1:
            rows.append("n=%d: sign(alpha-U_n)=%s, %d-digit q_n, q_n|alpha-U_n| > %s, q_n|q_n alpha-p_n| = q_n^2|alpha-U_n| > %s" % (n, sign, len(str(q)), sci_floor(L1), sci_floor(L2)))
        else:
            rows.append("n=%d: sign(alpha-U_n)=%s, %d-digit q_n, q_n|alpha-U_n| < %s (below 1, strict upper bound rounded up)" % (n, sign, len(str(q)), sci_ceil(L1h)))
    say("  certified (alpha = pi/(2e) enclosed to 1e-100; listed indices only): " + "; ".join(rows))
    up4 = sums[4].denominator * max(abs(lo - sums[4]), abs(hi - sums[4]))
    say("  exact scan 5 <= n <= %d: q_n|alpha-U_n| > 1 for every n, with smallest lower endpoint %s; the n = 4 value is below 1 (strict upper bound %s)." % (lim, sci_floor(scan_min), sci_ceil(up4)))
    rows = []
    for n in A["error_table_n"]:
        N = abs((factorial(n) * sums[n]).numerator)
        v3U = v3_direct(factorial(n) * sums[n])
        ratio = (ln_dec(N) / ln_dec(3)) / (Decimal(n) / 2)
        rows.append("n=%d: v_3(n!U_n)=%d, log_3|num|/(n/2) = %s" % (n, v3U, str(ratio.quantize(Decimal("0.01"), rounding=ROUND_FLOOR))))
    say("[C6] Measurements (display) of log_3 of the reduced numerator of n! U_n divided by n/2 at the seven indices n = %s: %s.  They are not measured valuations of polynomial truncations; they show that the trivial archimedean bound v_3 <= log_3|numerator| overshoots a slope-1/2 target by factors of about 3.3 to 9.5 at these indices." % (A["error_table_n"], "; ".join(rows)))
    say("[C6] Theorem C (README), hypotheses: T a fixed polynomial with rational coefficients, d a common denominator of its coefficients, B(z) = exp(-z) + (z-1)T(z), S_n = p_n/q_n the reduced partial sum of B F at z = 1 (S_n = U_n - [z^n] T F, S_n = U_n for T = 0; B(1) = exp(-1), so the limit is alpha = pi/(2e)), J the first nonzero derivative order of B at 2 and kappa_T > 0 the constant of the GF-604 error asymptotic |alpha - S_n| >= kappa_T 2^-n n^(-J-1/2) for large n.  Conclusion, for one fixed 0 < c < 1/2 and every n outside the four slope-c hit sets {n : v_3(n! U_n) >= c n}, or for every large n if r_k > floor((k+eps-1)/c) for all k >= K_0 on all four branches: v_3(n! S_n) < c n, v_3(q_n) > (n - s_3(n))/2 - c n, v_2(q_n) = n - s_2(n), q_n >= 2^n 3^((1/2-c)n)/(3n(n+1)), q_n |alpha - S_n| >= kappa_T 3^((1/2-c)n)/(3(n+1) n^(J+3/2)) -> infinity (the weaker exponent J+5/2 also holds), q_n |q_n alpha - p_n| = q_n (q_n |alpha - S_n|) -> infinity faster; all absolute values of alpha - S_n are real.")
    say("[C6] The deformation: n! [z^n] T F has 3-adic valuation >= v_3(n!) - v_3(d) - floor(log_3(2n+1)) = n/2 - O(log n) since v_3(a_m) >= -floor(log_3(2m+1)) (checked for all m <= %d in the series data), which exceeds c n eventually for c < 1/2, and 2-adic valuation >= v_2(n!) - v_2(d) > 0 eventually since v_2(a_m) = v_2(m!)." % (A["series_check_to"]))
    say("[C6] A bare linear bound r_k >= kappa k supplies the requisite c (1/kappa < c < 1/2) only when kappa > 2.  Unconditionally (no premise on r_k), the conclusions hold for sufficiently large n off the four slope-c hit sets, which lie on at most four tower sequences (C3).")


def pade_value(series, m):
    mat = [[series[n - j] for j in range(1, m + 1)] + [-series[n]] for n in range(m + 1, 2 * m + 1)]
    for col in range(m):
        piv = next((r for r in range(col, m) if mat[r][col]), None)
        require(piv is not None, "full-rank Pade equations")
        mat[col], mat[piv] = mat[piv], mat[col]
        lead = mat[col][col]
        mat[col] = [x / lead for x in mat[col]]
        for r in range(m):
            if r != col and mat[r][col]:
                mult = mat[r][col]
                mat[r] = [x - mult * y for x, y in zip(mat[r], mat[col])]
    den = [Fr(1)] + [row[-1] for row in mat]
    prod = [sum(den[j] * series[n - j] for j in range(min(n, m) + 1)) for n in range(2 * m + 2)]
    num = prod[:m + 1]
    require(not any(prod[m + 1:2 * m + 1]), "exact matching of Taylor coefficients through degree 2m")
    require(prod[-1] and num[-1] and den[-1] and sum(den) != 0, "exact degrees, nonzero residual, no endpoint pole")
    return sum(num) / sum(den)


def part_c_objects(A, h, sums, sbr, cbr, lo, hi):
    lim = A["direct_limit"]
    L = A["digits_in_m"]
    say("[C7] Three different objects (Paper proof + exact data): (i) coefficient rows h_n, (ii) partial sums U_n = sum_{j<=n} h_j = value at z = 1 of the Taylor polynomial of f = F exp(-z), (iii) the [m/m] Pade value at z = 1, matched to f through degree 2m.")
    ac = [b for b in cbr if b["alpha"] % 9 == 7][0]
    as_ = [b for b in sbr if b["alpha"] % 9 == 7][0]
    dc, ds = digits3(ac["alpha"], L + 1), digits3(as_["alpha"], L + 1)
    first = next(i for i in range(L + 1) if dc[i] != ds[i])
    require(ac["alpha"] != as_["alpha"], "roots differ")
    require(first == 3 and (ac["alpha"] - as_["alpha"]) % 27 == 0 and (ac["alpha"] - as_["alpha"]) % 81 != 0, "the two class-7 roots are congruent modulo 27 and distinct modulo 81")
    say("  (i) vs (ii): branch classes n mod 9: rows {2,5,7} (roots: one for n=7, two for 2 and 5), partial sums {3,6,7,8}; the common class n = 7 mod 9 has two different roots: the ternary digits agree for %d places and first differ at position %d (row %d vs sum %d), so the roots are congruent modulo 27 and distinct modulo 81; an integer of depth >= 4 against either root has depth exactly 3 against the other, so the partial-sum growth bound supplies no corresponding deep-root bound for the coefficient rows."
        % (first, first, dc[first], ds[first]))
    odd_loss = [n for n in range(3, lim + 1, 2) if vp(h[n].denominator, 2) < vp(factorial(n), 2)]
    require(odd_loss == list(range(3, lim + 1, 2)), "every odd coefficient h_n (n >= 3) loses 2-adic denominator")
    require(all(vp(sums[n].denominator, 2) == vp(factorial(n), 2) for n in range(0, lim + 1)), "partial sums keep v_2(den) = v_2(n!)")
    say("  2-adic denominators: v_2(den U_n) = v_2(n!) for all 0 <= n <= %d, but v_2(den h_n) < v_2(n!) for every odd n in [3,%d] (%d indices)." % (lim, lim, len(odd_loss)))
    rows = []
    maxv2 = maxv3 = 0
    for m in A["pade_orders"]:
        val = pade_value(h, m)
        q = val.denominator
        v2, v3 = vp(q, 2), vp(q, 3)
        maxv2, maxv3 = max(maxv2, v2), max(maxv3, v3)
        require(val != sums[2 * m], "Pade value differs from the matched partial sum")
        require(val != sums[0] and val != sums[1] and all(val != sums[n] for n in range(0, 2 * m + 5)), "Pade value differs from U_0, U_1 and the tested partial sums")
        require(q % 2 == 1 and all(sums[n].denominator % 2 == 0 for n in range(2, lim + 1)), "odd Pade denominator versus even denominators of U_n, n >= 2")
        w2, w3 = vp(sums[2 * m].denominator, 2), vp(sums[2 * m].denominator, 3)
        require(v2 < w2, "Pade has a smaller 2-adic denominator than the matched partial sum")
        if m in A["pade_display_orders"]:
            e1, e2 = lo - val, hi - val
            require(e1 * e2 > 0, "Pade error sign decided")
            err_lo = min(abs(e1), abs(e2))
            require(q * err_lo > 1, "q_m |alpha - P_m/Q_m| > 1")
            rows.append("m=%d: v_2,v_3(q_m)=%d,%d vs v_2,v_3(den U_%d)=%d,%d, q_m|alpha-P_m/Q_m| > %s" % (m, v2, v3, 2 * m, w2, w3, sci_floor(q * err_lo)))
    require(maxv2 == 0, "all Pade denominators are odd for the tested orders")
    say("  (iii) Pade [m/m] at z=1, tested orders m = %d..%d only (denominator from the Taylor coefficients at degrees m+1..2m with Q_m(0) = 1; rank, exact degrees, nonzero residual and no endpoint pole verified for each): reduced denominators are odd (max v_2 = %d) and have max v_3 = %d; the value differs from U_0 and U_1 by direct comparison and from every U_n (n >= 2, whose denominator is even by GF-604, checked through n = %d) by parity; rows: %s"
        % (A["pade_orders"][0], A["pade_orders"][-1], maxv2, maxv3, A["direct_limit"], "; ".join(rows)))
    say("[C7] Consequence (tested orders only): reducing an endpoint value is a different computation from reducing a coefficient or a sum.  The factor 2^n (all of v_2) and the 3-adic factor of the denominator that drive Theorem C belong to the partial sums; for the Pade values with m <= %d the {2,3}-part of q_m is bounded (v_2 = 0, v_3 <= %d), so the finite data give no Pade transfer of the partial-sum denominator theorem.  A transfer would need an additional relation or a separate denominator theorem, which is open." % (A["pade_orders"][-1], maxv3))


def main():
    part_a_constants()
    part_a_orbits()
    part_b_pade()
    part_b_quartic_local()
    part_b_thresholds()
    part_b_certificates()
    part_b_farey()
    part_b_exponents()
    part_b_gap()
    A = INP["adic"]
    lim = A["direct_limit"]
    stop = max(401, 3 * (A["digits_in_m"] + 12) + 3, lim + 3)
    wallis, cum, exp, h, sums = series_data(lim, stop, A["series_check_to"])
    branches = build_branches(A, wallis, cum)
    sbr, cbr = part_c_branches(A, h, sums, branches)
    part_c_growth(A, branches, sbr)
    part_c_tower(A, sbr)
    part_c_finite_lift(A, branches, sbr)
    part_c_hensel(A, sbr)
    lo, hi = target_enclosure(A, cum)
    part_c_implication(A, sums, lo, hi)
    part_c_objects(A, h, sums, sbr, cbr, lo, hi)
    say("=== done: %d require checks passed (exact and display-level; zero assertion statements, zero float literals) ===" % (NCHECK[0] + 1))
    require(True)
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
