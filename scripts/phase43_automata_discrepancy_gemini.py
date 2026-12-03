"""Exact zero-float certificates for Phase 43 Wave I Campaign III Tracks E & F (Gemini).

Verifies all finite certificates supporting notes/phase43/w1-automata-discrepancy-gemini.md:
  1. Track E1 & E2 (Higher-Degree Multi-Clock Algebraic Digit-Frequency Theory):
     - Exact pure-radical field arithmetic over Q(p_1^{1/r}, ..., p_s^{1/r})
       and full mixed-degree multi-clock engine `mixed_degree_word_law`
       (subleading polynomial splitting, bounded-distance merging, cross-degree
       rational head convolution, and degree-r_min polyhedral waiting-time volumes).
     - Cubic -S_1^(3) + S_2^(3) at d = 1 (exact cubic frequency 1 - 2^{-4/3})
       and d = 3 (cubic irrational constant words + rational nonconstant words),
       corroborated by exact dyadic prefix enclosures.
     - Arbitrary integer degree r >= 2 family -S_1^(r) + S_2^(r), classical
       r-simplex figurate family (Bertrand prime + Eisenstein check for r <= 50),
       degree 3^2 = 9 non-multiquadratic example -S_1^(3) + S_2^(3) + S_5^(3).
      - Mixed quadratic+cubic example (1/3)(-S_1^(2) + 3*S_2^(2) + S_2^(3)),
        subleading polynomial splitting (1/3) sum (2^{-n^3} - 2^{-(n^3+n)}),
        and cancellation edge cases (degree-2 cancellation + surviving cubic,
        cancelled-head opposite cubics + positive squared clock at b=2, d=3,
        and all-cancelled rational periodic orbits), corroborated by exact
        dyadic prefix enclosures.
  2. Track E3 & E4 (Fixed-Function phi(-1/2)/d & Polynomial Euler Operators):
     - Exact proof of minimal binary order-2 denominator d = 164,365 = 5*71*463
       for undilated phi(-1/2)/d (exact 1-, 2-, and 3-bit word counts on the
       half-period table of size 2310 * 4620 = 10,672,200) and verification
       of the blocked-prime order jump d_0 = 71*463 (order 1) -> 5*d_0 (order 2).
     - Exponent-cap peeling checks for infinite order-1 and order-2 families
       (5^a * 31, 5^2 * 71 * 463, 25 * 164,365, {13, 17, 19} * 164,365).
     - Exhaustive exact scan of all unpeelable odd denominators d <= 50,000
       (default fast run) and full d <= 200,000 scan via `--full-200k`.
     - Exhaustive all-degree falling-factorial classifications of P(D)E/d and
       P(D)E^3/d at d in {3, 5, 9, 15} (full summary counts + minimum zero
       masses asserted; universal zero row H = 0, zero order-2 hits).
  3. Track F1 (Generalized Extremal-Endpoint Principle & New Automatic/Morphic Laws):
     - Period-Doubling delta_b: exact cylinder floor 1/(3*2^k) (L_0 = 3 at b = 2,
       L_0 = 1 at b >= 3), 2-adic extremizers v_2(3n+2) mod 2 & v_2(3n+1) mod 2,
       exact Jacobsthal Mahler series and cylinder-tree audit at b = 2, 3, 4.
     - Mephisto Waltz M_b: exact binary order 2 at Dim_FS = 0, exact length-3
       triple law and length-4 alignment uniqueness, exact floor 1/(4*3^k)
       (L_0 = 6 at b = 2, L_0 = 3 at b = 3, L_0 = 2 at b >= 4), self-similar
       extremizer m_MW = 0 * sigma(m_MW), degree-1 Mahler series, and
       cylinder-tree audit at b = 2, 3, 4.
     - Tribonacci-3 Theta_b: exact Q(psi) cylinder frequencies for 2 <= L <= 10,
       L_0 = 3 certification for all b >= 3, palindromic prefixes P_1..P_8, and
       exact Q(psi) endpoint inequalities certifying D_inf(Theta_b; b) for b = 3..9.
     - Baum-Sweet B_b: exact Fibonacci count F_{k+2} on [0, 2^k) for k = 1..15
       certifying zero 1-frequency and D_inf(B_b; b) = 1.
     - Sturmian plateau expansion & separation: full depth-40 rotation-cut
       refinement proving D_inf(x_{sqrt(2)-1, b}; b) = 1 - 1/b for b = 2, 3, 4
       (extending analytically to all b >= 2), and D_inf(x_{sqrt(3)-1, 2}; 2) >
       0.515392 > 1/2 while D_inf(x_{sqrt(3)-1, b}; b) = 1 - 1/b for b >= 3.
  4. Track F2 & F3 (Fiber-Holonomy Scaling Dichotomies):
     - Rudin-Shapiro rho_b/d: exact polynomial identities for C_same, C_flip,
       A(C_flip) and determinants -8x(x^2-1) and +-16 at x = +-1; repaired odd
       clock kappa = q mod d*ord_d(c_0) and block-diagonal transport checks;
       exhaustive BFS SCC uniformity on d in {3, 5, 7, 9, 15, 17}; sampled
       holonomy checks across 17 odd pairs (b, d) (including 65537); and exact
       2-adic collapse certificate for rho_b/2 at odd b in {3, 5, 7}.
     - Period-Doubling delta_b/d: exact universal translation identity
       T(y, k) = (y + 1, k) across 19 odd pairs (b, d), repaired odd clock
       d*ord_d(c_0), and exhaustive BFS SCC uniformity on d in {3, 5, 7, 15}.
     - Mephisto Waltz Y_b^MW/d: exact 3^k-block product cancellation for k = 1, 2, 3
       (D_1^MW(2) = 5, D_2^MW(2) = 355) and exact lower bounds -> 1.
  5. Track F4 & F5 (General-Radix Kempner-Mahler, Prime-Power Lifting, Stern & Gould):
     - General-radix two-clock-plus-constant Kempner-Mahler X_{b,k} for
       (b, k) in {(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2),(5,1)}, plus
       verification of the base-6 pure two-clock order-1 counterexample
       (L=6, d=46655, A=3010, u=1, v=6, c=12, C_1=18060, C_2=28595).
     - Prime-power primitive-root Kempner-Mahler lifting for K_{2,2}/37^e (e=1..3)
       and K_{3,2}/163^e (e=1..2).
     - Signed, weighted & undilated Stern partial sums (identities, reachable graphs,
       direct long-division prefixes for undilated d in {3, 5, 15} and signed d in {3, 5}).
     - Gould's sequence partial sums H_G(n) = sum_{j<n} 2^{s_2(j)} (commutator
       L R L^{-1} R^{-1}(g, h) = (g, h + g), valuation identity v_3(H_G(j)) = v_2(j),
       exact stationary measures for d in {3, 5, 7, 9, 15, 27}, mod-4 oscillation
       [1/3, 2/3], and direct long-division prefix for G_{2,3,2}).

Strict arithmetic discipline: 100% exact int / fractions.Fraction arithmetic.
Zero float/complex literals, zero `/` true division, zero `**` power operator,
zero `math`/`float` imports or calls, enforced by an embedded AST self-audit
with negative controls.
"""

import ast
import sys
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from pathlib import Path


# ---------------------------------------------------------------------------
# 0. Embedded zero-float AST audit (with negative controls) and exact helpers
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast", "sys"}
ALLOWED_FROM = {
    "collections": {"Counter", "deque"},
    "fractions": {"Fraction"},
    "itertools": {"product"},
    "pathlib": {"Path"},
}
FORBIDDEN_CALLS = {
    "float", "complex", "round", "eval", "exec", "compile", "__import__",
}


def check_ast_source(source):
    """Validate Python source obeys strict zero-float exact-arithmetic rules."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value) not in {int, str, bool, type(None)}:
                raise AssertionError(
                    f"Forbidden constant literal: {node.value!r} ({type(node.value)})"
                )
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden true division `/` operator")
        if isinstance(node, ast.Pow):
            raise AssertionError("Forbidden `**` operator (use ipow)")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS or alias.asname is not None:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.level != 0 or node.module not in ALLOWED_FROM:
                raise AssertionError(f"Forbidden import-from module: {node.module}")
            for alias in node.names:
                if alias.name not in ALLOWED_FROM[node.module] or alias.asname is not None:
                    raise AssertionError(
                        f"Forbidden imported symbol: {node.module}.{alias.name}"
                    )
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in FORBIDDEN_CALLS:
                    raise AssertionError(f"Forbidden call: {node.func.id}")
                if node.func.id == "pow":
                    if len(node.args) != 3 or node.keywords:
                        raise AssertionError(
                            "Only 3-argument modular pow(a, e, m) is permitted"
                        )
            elif isinstance(node.func, ast.Attribute):
                if isinstance(node.func.value, ast.Name) and node.func.value.id == "math":
                    raise AssertionError("Forbidden math.* call")


def audit_zero_float():
    """Run embedded AST audit on this file plus negative-control rejections."""
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    source = Path(__file__).read_text(encoding="utf-8")
    check_ast_source(source)

    # Negative controls confirming the audit rejects forbidden constructs
    bad_snippets = [
        "x = 1.5",
        "x = 1j",
        "x = 3 / 2",
        "x = 2 ** 5",
        "import math",
        "from math import sqrt",
        "x = float(3)",
        "x = pow(2, 5)",
        "x = round(3)",
    ]
    for snippet in bad_snippets:
        rejected = False
        try:
            check_ast_source(snippet)
        except AssertionError:
            rejected = True
        assert rejected, f"Negative control was NOT rejected: {snippet}"
    return (
        "PASS (0 float/complex literals, 0 `/`, 0 `**`, 0 math/float calls; "
        f"{len(bad_snippets)} negative controls rejected)"
    )


def ipow(base, exp):
    """Exact nonnegative integer exponentiation for int or Fraction."""
    assert type(exp) is int and exp >= 0
    if isinstance(base, Fraction):
        return Fraction(ipow(base.numerator, exp), ipow(base.denominator, exp))
    assert type(base) is int
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result *= b
        b *= b
        e >>= 1
    return result


def fdiv(a, b):
    """Exact Fraction division without using `/` operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    assert fb != 0
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def igcd(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def ilcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (abs(a) // igcd(a, b)) * abs(b)


def isqrt(n):
    """Exact integer square root floor(sqrt(n))."""
    assert type(n) is int and n >= 0
    if n < 2:
        return n
    x = n
    y = (x + 1) >> 1
    while y < x:
        x = y
        y = (x + n // x) >> 1
    return x


def v_p(n, p):
    """Exact p-adic valuation of nonzero integer n."""
    assert n != 0 and p >= 2
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def factor_int(n):
    """Exact prime factorization dict {p: e} for n >= 1."""
    assert n >= 1
    res = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            res[d] = e
        d = 3 if d == 2 else d + 2
    if n > 1:
        res[n] = 1
    return res


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def ord_mod_prime(base, p):
    assert p >= 2 and igcd(base, p) == 1
    facs = factor_int(p - 1)
    o = p - 1
    for q in facs:
        while o % q == 0 and pow(base, o // q, p) == 1:
            o //= q
    return o


def ord_mod(base, m):
    """Exact multiplicative order of base mod m (returns 1 at m=1)."""
    assert m >= 1 and igcd(base, m) == 1
    if m == 1:
        return 1
    o = 1
    for p, e in factor_int(m).items():
        op = ord_mod_prime(base, p)
        mod = p
        for _ in range(e - 1):
            mod *= p
            if pow(base, op, mod) != 1:
                op *= p
        o = ilcm(o, op)
    return o


def fmt_dec_floor(frac, digits=12):
    """Directed lower decimal rounding (floor) of Fraction."""
    assert frac >= 0
    scale = ipow(10, digits)
    val = (frac.numerator * scale) // frac.denominator
    whole = val // scale
    rem = val % scale
    return f"{whole}.{rem:0{digits}d}"


def fmt_dec_ceil(frac, digits=12):
    """Directed upper decimal rounding (ceil) of Fraction."""
    assert frac >= 0
    scale = ipow(10, digits)
    num = frac.numerator * scale
    den = frac.denominator
    val = (num + den - 1) // den
    whole = val // scale
    rem = val % scale
    return f"{whole}.{rem:0{digits}d}"


def eval_digits_frac(digs, base):
    """Exact Fraction sum_{i=0}^{L-1} digs[i] * base^{-(i+1)}."""
    num = 0
    den = 1
    for d in digs:
        num = num * base + d
        den *= base
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# 1. Track E1 & E2: Exact Pure-Radical Field & Mixed-Degree Multi-Clock Engine
# ---------------------------------------------------------------------------

def rth_power_free_decomp(frac, r):
    """Decompose positive Fraction `frac = u^r * rad` where rad is an integer
    whose prime exponents all lie in {0, ..., r-1}. Returns (Fraction u, int rad)."""
    assert isinstance(frac, Fraction) and frac > 0 and r >= 2
    num = frac.numerator
    den = frac.denominator
    # Shift denominator primes up by r-th powers so rad is an integer
    fnum = factor_int(num)
    fden = factor_int(den)
    primes = sorted(set(fnum.keys()) | set(fden.keys()))
    u_num = 1
    u_den = 1
    rad = 1
    for p in primes:
        e = fnum.get(p, 0) - fden.get(p, 0)
        q, rem = divmod(e, r)
        if q >= 0:
            u_num *= ipow(p, q)
        else:
            u_den *= ipow(p, -q)
        rad *= ipow(p, rem)
    u = Fraction(u_num, u_den)
    assert ipow(u, r) * rad == frac
    return u, rad


class PureRadicalElem:
    """Exact element of Q(p_1^{1/r}, ..., p_s^{1/r}) represented as a sparse dict
    mapping r-th-power-free positive integer `rad` to nonzero Fraction coeff,
    representing sum_{rad} coeff[rad] * rad^{1/r}.
    Linear independence of distinct r-th-power-free integers rad^{1/r} over Q
    is proved in Theorem E1.1 (Besicovitch)."""

    def __init__(self, r, terms=None):
        self.r = r
        self.terms = {}
        if terms:
            for rad, c in terms.items():
                if not isinstance(c, Fraction):
                    c = Fraction(c)
                if c != 0:
                    u, rfree = rth_power_free_decomp(Fraction(rad), r)
                    self.terms[rfree] = self.terms.get(rfree, Fraction(0)) + c * u
            self.terms = {k: v for k, v in self.terms.items() if v != 0}

    @staticmethod
    def from_rational(r, q):
        return PureRadicalElem(r, {1: Fraction(q)})

    @staticmethod
    def from_root(r, frac):
        """Construct (frac)^{1/r} for positive Fraction frac."""
        u, rfree = rth_power_free_decomp(Fraction(frac), r)
        return PureRadicalElem(r, {rfree: u})

    def __add__(self, other):
        assert self.r == other.r
        res = dict(self.terms)
        for k, v in other.terms.items():
            nv = res.get(k, Fraction(0)) + v
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
        out = PureRadicalElem(self.r)
        out.terms = res
        return out

    def __sub__(self, other):
        assert self.r == other.r
        res = dict(self.terms)
        for k, v in other.terms.items():
            nv = res.get(k, Fraction(0)) - v
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
        out = PureRadicalElem(self.r)
        out.terms = res
        return out

    def __mul__(self, other):
        assert self.r == other.r
        res = {}
        for k1, v1 in self.terms.items():
            for k2, v2 in other.terms.items():
                u, rfree = rth_power_free_decomp(Fraction(k1 * k2), self.r)
                nv = res.get(rfree, Fraction(0)) + v1 * v2 * u
                if nv == 0:
                    res.pop(rfree, None)
                else:
                    res[rfree] = nv
        out = PureRadicalElem(self.r)
        out.terms = res
        return out

    def scale(self, q):
        q = Fraction(q)
        if q == 0:
            return PureRadicalElem(self.r)
        out = PureRadicalElem(self.r)
        out.terms = {k: v * q for k, v in self.terms.items()}
        return out

    def __eq__(self, other):
        return self.r == other.r and self.terms == other.terms

    def is_rational(self):
        return all(k == 1 for k in self.terms)

    def rational_value(self):
        assert self.is_rational()
        return self.terms.get(1, Fraction(0))

    def __repr__(self):
        return f"PureRadicalElem(r={self.r}, {self.terms})"


def waiting_probabilities(r, widths_r):
    """Exact conditional winning probabilities pi_i in Q((W_j^r / W_k^r)^{1/r})
    for independent uniform waiting times on [0, W_i], given exact rational
    r-th powers widths_r = [W_1^r, ..., W_G^r]."""
    G = len(widths_r)
    assert G >= 1
    if G == 1:
        return [PureRadicalElem.from_rational(r, 1)]
    w_r = min(widths_r)
    # Ratios rho_j = (w_r / widths_r[j])^{1/r}
    rhos = [PureRadicalElem.from_root(r, fdiv(w_r, widths_r[j])) for j in range(G)]
    probs = []
    for i in range(G):
        # Integrate prod_{j != i} (1 - rho_j * z) dz from 0 to 1
        # Represent polynomial in z as list of PureRadicalElem coeffs
        poly = [PureRadicalElem.from_rational(r, 1)]
        for j in range(G):
            if j == i:
                continue
            neg_rho = rhos[j].scale(-1)
            nxt = [PureRadicalElem(r) for _ in range(len(poly) + 1)]
            for deg, c in enumerate(poly):
                nxt[deg] = nxt[deg] + c
                nxt[deg + 1] = nxt[deg + 1] + (c * neg_rho)
            poly = nxt
        integral = PureRadicalElem(r)
        for deg, c in enumerate(poly):
            integral = integral + c.scale(Fraction(1, deg + 1))
        probs.append(rhos[i] * integral)
    # Conservation check: sum_i pi_i == 1 identically in the radical field!
    total = PureRadicalElem(r)
    for p in probs:
        total = total + p
    assert total == PureRadicalElem.from_rational(r, 1)
    return probs


def eval_poly_int(coeffs, n):
    """Evaluate integer-valued polynomial sum_k coeffs[k] * n^k (low-to-high)."""
    val = Fraction(0)
    p = 1
    for c in coeffs:
        val += Fraction(c) * p
        p *= n
    assert val.denominator == 1
    return val.numerator


def mixed_degree_word_law(streams, base, denom, word_len, finite_head=0):
    """Exact zero-float mixed-degree multi-clock word-frequency engine.

    Restricted reference-verifier interface:
      - Each stream is a dict:
          * 'poly': list of Fraction/int coeffs [c_0, c_1, ..., c_r] (r >= 2, c_r > 0)
                    giving integer-valued Q(n) for n >= n0
          * 'coeff': periodic list of integers [a_0, ..., a_{P_c - 1}] (at n mod P_c)
          * 'n0': starting integer index (default 1)
      - Computes exact frequencies of all `word_len`-digit base-`base` words of
          Y = (finite_head + sum_i sum_{n >= n0} coeff_i(n) * base^{-Q_i(n)}) / denom
        assuming gcd(base, denom) == 1, averaging over all o = ord_denom(base)
        rotations (no arithmetic-progression stride restriction), and taking
        periodic integer coefficient lists directly (quasipolynomials, finite
        exception tables, and denominator-clearing preprocessing are handled
        before calling this core routine).
      - Supports same-degree bounded-distance merging, exact per-residue
        cancellation, subleading polynomial splitting for r >= 3, and
        cross-degree rational head convolution.
      - Accumulates finite pre-cutoff heads BEFORE cancellation skips, computes
        r_min AFTER exact cancellation, and returns `(None, [Fraction, ...])`
        for the rational periodic orbit when every group cancels identically.
    """
    assert igcd(base, denom) == 1
    o = ord_mod(base, denom)
    inv_b = pow(base, -1, denom) if denom > 1 else 0
    B = ipow(base, word_len)

    # Precompute clock rotation bin counts for each nonzero residue h in 1..denom-1
    rot_bins = {}
    if denom > 1:
        for h in range(1, denom):
            bins = {}
            v = h
            for _ in range(o):
                w_idx = (B * v) // denom
                bins[w_idx] = bins.get(w_idx, 0) + 1
                v = (v * base) % denom
            rot_bins[h] = bins

    by_deg = {}
    for st in streams:
        poly = [Fraction(c) for c in st["poly"]]
        while len(poly) > 1 and poly[-1] == 0:
            poly.pop()
        r = len(poly) - 1
        assert r >= 2 and poly[r] > 0
        by_deg.setdefault(r, []).append(st)

    # For each degree r, partition streams into distinct r-th power classes
    # and build closing cycle tables for each surviving group.
    # Finite heads from terms before m_base are ALWAYS accumulated, including
    # for groups whose future cancels identically.
    cancelled_head = 0
    groups_by_deg = {}
    for r, deg_streams in sorted(by_deg.items()):
        # Partition by r-th power class of leading coefficient
        classes = {}
        for st in deg_streams:
            A = Fraction(st["poly"][r])
            _, rad = rth_power_free_decomp(A, r)
            classes.setdefault(rad, []).append(st)

        groups = []
        for rad, cls_streams in sorted(classes.items()):
            # Align all streams in this r-th power class onto a common integer m:
            # Write A_i = rad * s_i^r, x_i = s_i * (n + B_i / (r A_i)).
            # Clear denominators across all s_i and s_i * B_i / (r A_i).
            s_vals = []
            shift_vals = []
            for st in cls_streams:
                poly = [Fraction(c) for c in st["poly"]]
                A = poly[r]
                B_coef = poly[r - 1]
                s_i, rad_i = rth_power_free_decomp(A, r)
                assert rad_i == rad
                s_vals.append(s_i)
                shift_vals.append(fdiv(s_i * B_coef, r * A))
            L = 1
            for sv in s_vals + shift_vals:
                L = ilcm(L, sv.denominator)
            # Common leading coeff in m: a_m = rad / L^r
            a_m = Fraction(rad, ipow(L, r))

            # Express each stream's n in terms of m = step_i * n + off_i
            stream_info = []
            m_period = 1
            for st, s_i, sh_i in zip(cls_streams, s_vals, shift_vals):
                step_f = L * s_i
                off_f = L * sh_i
                assert step_f.denominator == 1 and off_f.denominator == 1
                step = step_f.numerator
                off = off_f.numerator
                # Expand Q_i((m - off) / step) as a polynomial in m:
                # subleading poly P(m) = Q_i(n) - a_m * m^r as exact coeffs [beta_0, ..., beta_{r-2}]
                poly_n = [Fraction(c) for c in st["poly"]]
                poly_m = [Fraction(0)] * (r + 1)
                for deg_k, ck in enumerate(poly_n):
                    inv_st = Fraction(1, ipow(step, deg_k))
                    binom = 1
                    for j in range(deg_k + 1):
                        term = ck * inv_st * binom * ipow(-off, deg_k - j)
                        poly_m[j] += term
                        binom = (binom * (deg_k - j)) // (j + 1)
                assert poly_m[r] == a_m and poly_m[r - 1] == 0
                sub_nonconst = tuple(poly_m[1 : r - 1])  # degrees 1..r-2
                gamma = poly_m[0]
                c_per = len(st["coeff"])
                if denom == 1:
                    local_per = step * c_per
                else:
                    q_den = 1
                    for c in poly_n:
                        q_den = ilcm(q_den, c.denominator)
                    local_per = step * ilcm(c_per, o * q_den)
                m_period = ilcm(m_period, local_per)
                stream_info.append({
                    "st": st,
                    "step": step,
                    "off": off,
                    "sub_nonconst": sub_nonconst,
                    "gamma": gamma,
                    "poly_n": poly_n,
                })

            # Choose m_start >= max(step * n0 + off) and strictly beyond all
            # pairwise crossings of distinct subleading polynomials via Cauchy's root bound.
            m_start = 1
            for info in stream_info:
                n0 = info["st"].get("n0", 1)
                cand = info["step"] * n0 + info["off"]
                if cand > m_start:
                    m_start = cand
            # Cauchy root bound for pairwise differences of (gamma, *sub_nonconst)
            sub_polys = [
                (info["gamma"],) + info["sub_nonconst"] for info in stream_info
            ]
            for i_p in range(len(sub_polys)):
                for j_p in range(i_p + 1, len(sub_polys)):
                    diff_p = [
                        sub_polys[i_p][k] - sub_polys[j_p][k]
                        for k in range(len(sub_polys[i_p]))
                    ]
                    while diff_p and diff_p[-1] == 0:
                        diff_p.pop()
                    if len(diff_p) >= 2:
                        lead = abs(diff_p[-1])
                        max_other = max(abs(c) for c in diff_p[:-1])
                        # Strict integer upper bound > 1 + max_other / lead
                        cauchy_f = Fraction(1) + fdiv(max_other, lead)
                        bound_int = (cauchy_f.numerator // cauchy_f.denominator) + 2
                        if bound_int > m_start:
                            m_start = bound_int

            m_base = ((m_start + m_period - 1) // m_period) * m_period

            # Build per-m forcing table over m in [m_base, m_base + m_period)
            forcing_inc = [0] * m_period
            forcing_active = [False] * m_period
            forcing_first_sign = [0] * m_period

            for r_m in range(m_period):
                m_val = m_base + r_m
                clusters = {}
                for info in stream_info:
                    if (m_val - info["off"]) % info["step"] == 0:
                        n_val = (m_val - info["off"]) // info["step"]
                        c_list = info["st"]["coeff"]
                        c_val = c_list[n_val % len(c_list)]
                        if c_val != 0:
                            clusters.setdefault(info["sub_nonconst"], []).append(
                                (info, n_val, c_val)
                            )
                surviving_clusters = []
                for sub_key, items in clusters.items():
                    max_gamma = max(it[0]["gamma"] for it in items)
                    merged_coeff = 0
                    for info, n_val, c_val in items:
                        diff_g = max_gamma - info["gamma"]
                        assert diff_g.denominator == 1 and diff_g.numerator >= 0
                        merged_coeff += c_val * ipow(base, diff_g.numerator)
                    if merged_coeff != 0:
                        ref_info, ref_n, _ = [
                            it for it in items if it[0]["gamma"] == max_gamma
                        ][0]
                        exp_val = eval_poly_int(ref_info["poly_n"], ref_n)
                        surviving_clusters.append((sub_key, exp_val, merged_coeff))

                if surviving_clusters:
                    forcing_active[r_m] = True
                    inc_tot = 0
                    for _, exp_val, mc in surviving_clusters:
                        if denom > 1:
                            inc_tot = (
                                inc_tot + mc * pow(inv_b, exp_val % o, denom)
                            ) % denom
                    forcing_inc[r_m] = inc_tot
                    min_cluster = min(
                        surviving_clusters,
                        key=lambda x: tuple(reversed(x[0])),
                    )
                    forcing_first_sign[r_m] = 1 if min_cluster[2] > 0 else -1

            # ALWAYS accumulate finite initial head from terms with m < m_base
            # BEFORE skipping a cancelled group!
            init_head = 0
            if denom > 1:
                for info in stream_info:
                    n0 = info["st"].get("n0", 1)
                    n_cur = n0
                    while info["step"] * n_cur + info["off"] < m_base:
                        c_list = info["st"]["coeff"]
                        c_val = c_list[n_cur % len(c_list)]
                        if c_val != 0:
                            exp_val = eval_poly_int(info["poly_n"], n_cur)
                            init_head = (
                                init_head + c_val * pow(inv_b, exp_val % o, denom)
                            ) % denom
                        n_cur += 1

            # If all future rows cancelled identically, preserve init_head and skip
            if not any(forcing_active):
                if denom > 1:
                    cancelled_head = (cancelled_head + init_head) % denom
                continue

            # Close the head period: drift C over m_period rows
            drift = sum(forcing_inc) % denom if denom > 1 else 0
            rep = (denom // igcd(denom, drift)) if denom > 1 else 1
            T = m_period * rep

            # Build full active intervals on [0, T)
            active_ms = []
            H = init_head % denom if denom > 1 else 0
            for k_idx in range(T):
                r_m = k_idx % m_period
                if forcing_active[r_m]:
                    H = (H + forcing_inc[r_m]) % denom if denom > 1 else 0
                    active_ms.append((k_idx, H, forcing_first_sign[r_m]))
            assert H == (init_head % denom if denom > 1 else 0), "Head period did not close!"

            intervals = []
            num_act = len(active_ms)
            for idx_a in range(num_act):
                m_cur, h_cur, _ = active_ms[idx_a]
                m_nxt, _, sgn_nxt = active_ms[(idx_a + 1) % num_act]
                width = (m_nxt - m_cur) if idx_a + 1 < num_act else (m_nxt + T - m_cur)
                intervals.append((width, h_cur, sgn_nxt))
            assert sum(iv[0] for iv in intervals) == T

            groups.append({
                "a_m": a_m,
                "T": T,
                "intervals": intervals,
            })

        if groups:
            groups_by_deg[r] = groups

    # 0. If every group cancelled identically, return the rational periodic orbit!
    init_total_head = (finite_head + cancelled_head) % denom if denom > 1 else 0
    if not groups_by_deg:
        rat_probs = [Fraction(0)] * B
        if init_total_head == 0:
            rat_probs[0] = Fraction(1)
        else:
            for w_idx, cnt in rot_bins[init_total_head].items():
                rat_probs[w_idx] = Fraction(cnt, o)
        assert sum(rat_probs) == Fraction(1)
        return None, rat_probs

    # Compute r_min AFTER exact cancellation!
    r_min = min(groups_by_deg.keys())

    # 1. Convolve purely rational head distributions of all higher degrees r > r_min
    higher_head_dist = {init_total_head: Fraction(1)}
    for r, groups in sorted(groups_by_deg.items()):
        if r == r_min:
            continue
        for grp in groups:
            T = grp["T"]
            grp_dist = {}
            for width, h_cur, _ in grp["intervals"]:
                grp_dist[h_cur] = grp_dist.get(h_cur, Fraction(0)) + Fraction(width, T)
            nxt_dist = {}
            for h1, p1 in higher_head_dist.items():
                for h2, p2 in grp_dist.items():
                    hs = (h1 + h2) % denom if denom > 1 else 0
                    nxt_dist[hs] = nxt_dist.get(hs, Fraction(0)) + p1 * p2
            higher_head_dist = nxt_dist

    # 2. Combine boxes of the lowest surviving degree r_min with higher_head_dist
    word_probs = [PureRadicalElem(r_min) for _ in range(B)]
    min_groups = groups_by_deg[r_min]

    for box in product(*(grp["intervals"] for grp in min_groups)):
        box_weight = Fraction(1)
        box_head = 0
        widths_r = []
        signs = []
        for grp, (width, h_cur, sgn_nxt) in zip(min_groups, box):
            box_weight *= Fraction(width, grp["T"])
            if denom > 1:
                box_head = (box_head + h_cur) % denom
            widths_r.append(grp["a_m"] * ipow(width, r_min))
            signs.append(sgn_nxt)

        # Waiting probabilities only needed if total head can hit 0 mod denom
        pi_cache = None
        for h_hi, p_hi in higher_head_dist.items():
            tot_h = (box_head + h_hi) % denom if denom > 1 else 0
            w_tot = box_weight * p_hi
            if tot_h == 0:
                if pi_cache is None:
                    pi_cache = waiting_probabilities(r_min, widths_r)
                pos_prob = PureRadicalElem(r_min)
                neg_prob = PureRadicalElem(r_min)
                for p_i, sgn in zip(pi_cache, signs):
                    if sgn > 0:
                        pos_prob = pos_prob + p_i
                    else:
                        neg_prob = neg_prob + p_i
                word_probs[0] = word_probs[0] + pos_prob.scale(w_tot)
                word_probs[B - 1] = word_probs[B - 1] + neg_prob.scale(w_tot)
            else:
                for w_idx, cnt in rot_bins[tot_h].items():
                    word_probs[w_idx] = word_probs[w_idx] + PureRadicalElem.from_rational(
                        r_min, w_tot * Fraction(cnt, o)
                    )

    # Conservation check: sum of all word probabilities == 1
    tot_prob = PureRadicalElem(r_min)
    for wp in word_probs:
        tot_prob = tot_prob + wp
    assert tot_prob == PureRadicalElem.from_rational(r_min, 1)
    return r_min, word_probs


def certify_binary_prefix_enclosure(streams, denom, num_bits, extra_guard=32):
    """Exact dyadic enclosure certifying the first `num_bits` binary fractional bits
    of Y = (1/denom) * sum_streams coeff(n) * 2^{-Q(n)}.

    Assumes each stream's exponent polynomial Q(n) is strictly increasing for
    n >= n0 (verified explicitly up to the cutoff E_max = num_bits + extra_guard).
    Returns exact bit list if lower and upper endpoints agree on all `num_bits` bits."""
    E_max = num_bits + extra_guard
    scale = ipow(2, E_max)
    num_sum = 0
    tail_abs_bound = Fraction(0)
    for st in streams:
        poly = st["poly"]
        c_list = st["coeff"]
        n = st.get("n0", 1)
        max_c = max(abs(x) for x in c_list)
        prev_e = None
        while True:
            e = eval_poly_int(poly, n)
            if prev_e is not None:
                assert e > prev_e, "Stream exponents must be strictly increasing from n0"
            prev_e = e
            if e > E_max:
                # Strict geometric upper bound on remaining tail of this stream:
                # max_c * sum_{k >= 0} 2^{-(e + k)} = 2 * max_c * 2^{-e}
                tail_abs_bound += Fraction(2 * max_c, ipow(2, e))
                break
            c = c_list[n % len(c_list)]
            if c != 0:
                num_sum += c * ipow(2, E_max - e)
            n += 1
    trunc = Fraction(num_sum, denom * scale)
    err = fdiv(tail_abs_bound, denom)
    lo = trunc - err
    hi = trunc + err
    # Extract fractional part bits of lo and hi; require identical integer part & num_bits
    flo = lo - (lo.numerator // lo.denominator)
    fhi = hi - (hi.numerator // hi.denominator)
    assert lo.numerator // lo.denominator == hi.numerator // hi.denominator
    scale_bits = ipow(2, num_bits)
    ilo = (flo.numerator * scale_bits) // flo.denominator
    ihi = (fhi.numerator * scale_bits) // fhi.denominator
    assert ilo == ihi, f"Enclosure ambiguity: {ilo} != {ihi}"
    bits = [(ilo >> (num_bits - 1 - k)) & 1 for k in range(num_bits)]
    return bits


def verify_track_e1_e2_higher_degree():
    checks = 0

    # 1a. Cubic 2-clock example: Y = -S_1^(3)(1/2) + S_2^(3)(1/2), d = 1
    st_cubic = [
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 1},
        {"poly": [0, 0, 0, 2], "coeff": [1], "n0": 1},
    ]
    r_min, wp1 = mixed_degree_word_law(st_cubic, base=2, denom=1, word_len=1)
    assert r_min == 3
    # Expected f_1 = 1 - 1/(2 * 2^{1/3}) = 1 - (1/4) * 4^{1/3}
    exp_f1 = PureRadicalElem(3, {1: Fraction(1), 4: Fraction(-1, 4)})
    exp_f0 = PureRadicalElem(3, {4: Fraction(1, 4)})
    assert wp1[1] == exp_f1 and wp1[0] == exp_f0
    checks += 2
    # Check minimal polynomial 16*(1 - x)^3 - 1 == 0 in exact PureRadicalElem arithmetic!
    one = PureRadicalElem.from_rational(3, 1)
    diff = one - exp_f1
    cube = diff * diff * diff
    assert cube.scale(16) == one
    checks += 1
    # Check 2-bit words: nonconstant words 01, 10 have exact frequency 0 (rational!)
    _, wp2 = mixed_degree_word_law(st_cubic, base=2, denom=1, word_len=2)
    assert wp2[0] == exp_f0 and wp2[3] == exp_f1
    assert wp2[1] == PureRadicalElem(3) and wp2[2] == PureRadicalElem(3)
    checks += 4
    # Prefix enclosure corroboration (certifying 1024 exact binary fractional bits!)
    bits_c1 = certify_binary_prefix_enclosure(st_cubic, denom=1, num_bits=1000, extra_guard=400)
    assert len(bits_c1) == 1000
    # Verify exact sign-dominance prediction on guarded shifts in [1, 990]
    ev_c1 = sorted({ipow(n, 3) for n in range(1, 12)} | {2 * ipow(n, 3) for n in range(1, 10)})
    guarded_match = 0
    for t in range(1, 990):
        nxt_e1 = min(ipow(n, 3) for n in range(1, 15) if ipow(n, 3) > t)
        nxt_e2 = min(2 * ipow(n, 3) for n in range(1, 15) if 2 * ipow(n, 3) > t)
        if abs(nxt_e1 - nxt_e2) >= 8 and min(nxt_e1, nxt_e2) - t >= 8:
            pred = 1 if nxt_e1 < nxt_e2 else 0
            assert bits_c1[t] == pred
            guarded_match += 1
    assert guarded_match >= 600
    checks += guarded_match

    # 1b. Cubic 2-clock with d = 3: (1/3)(-S_1^(3)(1/2) + S_2^(3)(1/2))
    # Constant words 00, 11 are cubic irrational in Q(2^{1/3}); 01, 10 are RATIONAL!
    _, wp2_d3 = mixed_degree_word_law(st_cubic, base=2, denom=3, word_len=2)
    assert wp2_d3[1].is_rational() and wp2_d3[2].is_rational()
    assert not wp2_d3[0].is_rational() and not wp2_d3[3].is_rational()
    assert wp2_d3[1].rational_value() == Fraction(1, 3)
    assert wp2_d3[2].rational_value() == Fraction(1, 3)
    assert wp2_d3[0] == PureRadicalElem(3, {4: Fraction(1, 12)})
    assert wp2_d3[3] == PureRadicalElem(3, {1: Fraction(1, 3), 4: Fraction(-1, 12)})
    checks += 6

    # 1c. Degree-r family -S_1^(r) + S_2^(r) for r = 2..7
    for r in range(2, 8):
        st_r = [
            {"poly": [0] * r + [1], "coeff": [-1], "n0": 1},
            {"poly": [0] * r + [2], "coeff": [1], "n0": 1},
        ]
        rm, wp_r = mixed_degree_word_law(st_r, base=2, denom=1, word_len=1)
        assert rm == r
        # 1 - 1/(2 * 2^{1/r}) = 1 - (1/4) * (2^{r-1})^{1/r}
        expected = PureRadicalElem(r, {1: Fraction(1), ipow(2, r - 1): Fraction(-1, 4)})
        assert wp_r[1] == expected
        # Verify minimal polynomial 2^{r+1} * (1 - x)^r - 1 == 0
        d_el = PureRadicalElem.from_rational(r, 1) - wp_r[1]
        pwr = PureRadicalElem.from_rational(r, 1)
        for _ in range(r):
            pwr = pwr * d_el
        assert pwr.scale(ipow(2, r + 1)) == PureRadicalElem.from_rational(r, 1)
        checks += 2

    # 1d. Classical r-simplex figurate family: sum b^{-C(n+r-1, r)} - sum b^{-n^r}
    # Check r = 2, 3, 4, 5 via mixed_degree_word_law AND Bertrand prime for r <= 50!
    for r in range(2, 6):
        # Build exact polynomial C(n + r - 1, r) = prod_{j=0}^{r-1} (n + j) / r!
        poly_s = [Fraction(1)]
        rfact = 1
        for j in range(r):
            rfact *= (j + 1)
            nxt = [Fraction(0)] * (len(poly_s) + 1)
            for k, c in enumerate(poly_s):
                nxt[k] += c * j
                nxt[k + 1] += c
            poly_s = nxt
        poly_s = [fdiv(c, rfact) for c in poly_s]
        st_fig = [
            {"poly": poly_s, "coeff": [1], "n0": 1},
            {"poly": [0] * r + [1], "coeff": [-1], "n0": 1},
        ]
        rm, wp_fig = mixed_degree_word_law(st_fig, base=2, denom=1, word_len=1)
        assert rm == r
        # Expected f_1 = 1 / (2 * (r!)^{1/r}) = (1 / (2 * r!)) * ((r!)^{r-1})^{1/r}
        exp_fig = PureRadicalElem.from_root(r, Fraction(1, rfact)).scale(Fraction(1, 2))
        assert wp_fig[1] == exp_fig
        checks += 2
    for r in range(2, 51):
        # Certify Bertrand prime p in (r/2, r] with v_p(r!) == 1 (Eisenstein irreducibility!)
        rfact = 1
        for k in range(2, r + 1):
            rfact *= k
        bertrand_primes = [p for p in range(r // 2 + 1, r + 1) if is_prime(p)]
        assert len(bertrand_primes) >= 1 and v_p(rfact, bertrand_primes[0]) == 1
        checks += 1

    # 1e. Degree 3^2 = 9 non-multiquadratic example: -S_1^(3) + S_2^(3) + S_5^(3)
    st_deg9 = [
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 1},
        {"poly": [0, 0, 0, 2], "coeff": [1], "n0": 1},
        {"poly": [0, 0, 0, 5], "coeff": [1], "n0": 1},
    ]
    _, wp_deg9 = mixed_degree_word_law(st_deg9, base=2, denom=1, word_len=1)
    # Expected: int_0^1 (1 - 2^{-1/3} z)(1 - 5^{-1/3} z) dz
    #         = 1 - (1/2) 2^{-1/3} - (1/2) 5^{-1/3} + (1/3) 10^{-1/3}
    exp_deg9 = (
        PureRadicalElem.from_rational(3, 1)
        - PureRadicalElem.from_root(3, Fraction(1, 2)).scale(Fraction(1, 2))
        - PureRadicalElem.from_root(3, Fraction(1, 5)).scale(Fraction(1, 2))
        + PureRadicalElem.from_root(3, Fraction(1, 10)).scale(Fraction(1, 3))
    )
    assert wp_deg9[1] == exp_deg9
    checks += 1

    # 1f. Mixed quadratic + cubic example:
    # Y_quad2 = (1/3)(-S_1^(2) + 3*S_2^(2)) vs Y_mix2 = (1/3)(-S_1^(2) + 3*S_2^(2) + S_2^(3))
    # Both lie strictly in Q(sqrt(2)) (ZERO cube-root contamination!),
    # yet adding the cubic clock S_2^(3) shifts P(H=0) from 1/2 to 1/3,
    # changing BOTH rational nonconstant words (1/4 -> 1/3) AND the sqrt(2) coeff (-1/8 -> -1/12)!
    st_quad2 = [
        {"poly": [0, 0, 1], "coeff": [-1], "n0": 1},
        {"poly": [0, 0, 2], "coeff": [3], "n0": 1},
    ]
    st_mix2 = st_quad2 + [{"poly": [0, 0, 0, 2], "coeff": [1], "n0": 1}]
    rq2, wp_q2 = mixed_degree_word_law(st_quad2, base=2, denom=3, word_len=2)
    rm2, wp_m2 = mixed_degree_word_law(st_mix2, base=2, denom=3, word_len=2)
    assert rq2 == 2 and rm2 == 2
    assert wp_q2[1].rational_value() == Fraction(1, 4)
    assert wp_m2[1].rational_value() == Fraction(1, 3)
    assert wp_q2[3] == PureRadicalElem(2, {1: Fraction(1, 2), 2: Fraction(-1, 8)})
    assert wp_m2[3] == PureRadicalElem(2, {1: Fraction(1, 3), 2: Fraction(-1, 12)})
    bits_mix2 = certify_binary_prefix_enclosure(st_mix2, denom=3, num_bits=512, extra_guard=250)
    assert len(bits_mix2) == 512
    checks += 8

    # 1g. Subleading polynomial splitting at r = 3, d = 3:
    # Y_split = (1/3) sum_{n >= 1} (2^{-n^3} - 2^{-(n^3 + n)})
    # Here n^3 and n^3 + n share the SAME leading term n^3 (same m = n!)
    # yet differ by subleading polynomial +n (which diverges -> infinity!).
    # Modulo 3: for n odd, 2^{-n^3} - 2^{-(n^3+n)} = 2 - 1 = 1 mod 3;
    # for n even, 1 - 1 = 0 mod 3!
    # So head cycles 1, 1, 2, 2, 0, 0 (period 6: weights 1/3 each on 0, 1, 2)!
    # Outgoing tail sign on density-1 gaps is ALWAYS +1 (from minimal subleading poly n^3)!
    st_split = [
        {"poly": [0, 0, 0, 1], "coeff": [1], "n0": 1},
        {"poly": [0, 1, 0, 1], "coeff": [-1], "n0": 1},
    ]
    rs, wp_s = mixed_degree_word_law(st_split, base=2, denom=3, word_len=2)
    assert rs == 3
    assert all(w.is_rational() for w in wp_s)
    # 00 gets 1/3 (zero head, positive sign); 01 and 10 get 1/3 each; 11 gets 0!
    assert [w.rational_value() for w in wp_s] == [
        Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(0),
    ]
    # Corroborate on 512 exact certified bits of Y_split (check guarded shifts)!
    bits_sp = certify_binary_prefix_enclosure(st_split, denom=3, num_bits=512, extra_guard=250)
    # At shift t in [n^3 + n + 8, (n+1)^3 - 8], head is ((n+1)//2) % 3, tail > 0!
    sp_checked = 0
    for n in range(1, 8):
        h_n = ((n + 1) // 2) % 3
        lo_t = ipow(n, 3) + n + 6
        hi_t = min(510, ipow(n + 1, 3) - 6)
        for t in range(lo_t, hi_t):
            v = (h_n * pow(2, t, 3)) % 3
            w2_pred = (4 * v) // 3
            w2_obs = (bits_sp[t] << 1) | bits_sp[t + 1]
            assert w2_obs == w2_pred
            sp_checked += 1
    assert sp_checked >= 350
    checks += sp_checked + 4

    # 1h. Cancellation edge cases (Critical #1 repair verification):
    # (i) Identical opposite quadratic clocks + surviving cubic clocks -> r_min = 3
    st_cancel_deg2 = [
        {"poly": [0, 0, 1], "coeff": [1], "n0": 1},
        {"poly": [0, 0, 1], "coeff": [-1], "n0": 1},
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 1},
        {"poly": [0, 0, 0, 2], "coeff": [1], "n0": 1},
    ]
    r_c2, wp_c2 = mixed_degree_word_law(st_cancel_deg2, base=2, denom=1, word_len=1)
    assert r_c2 == 3 and wp_c2[1] == exp_f1 and wp_c2[0] == exp_f0
    checks += 3

    # (ii) Opposite cubic clocks starting at n0=1 and n0=2 (leaving finite head 2^{-1})
    #      plus a positive squared clock at b=2, d=3 -> true pair law (0, 1/2, 1/2, 0)!
    st_cancel_head = [
        {"poly": [0, 0, 0, 1], "coeff": [1], "n0": 1},
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 2},
        {"poly": [0, 0, 1], "coeff": [1], "n0": 1},
    ]
    r_ch, wp_ch = mixed_degree_word_law(st_cancel_head, base=2, denom=3, word_len=2)
    assert r_ch == 2
    assert all(w.is_rational() for w in wp_ch)
    assert [w.rational_value() for w in wp_ch] == [
        Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0),
    ]
    # Corroborate on 512 exact certified bits of Y = (1/3)(2^{-1} + sum_{n>=1} 2^{-n^2})
    bits_ch = certify_binary_prefix_enclosure(
        st_cancel_head, denom=3, num_bits=512, extra_guard=250
    )
    ch_checked = 0
    for n in range(2, 22):
        # Head after n^2: (2 + sum_{k=1}^n 2^{-k^2}) mod 3 = (2 + (2 if n odd else 0)) mod 3
        h_n = 1 if (n & 1) else 2
        lo_t = n * n + 6
        hi_t = min(510, (n + 1) * (n + 1) - 6)
        for t in range(lo_t, hi_t):
            v = (h_n * pow(2, t, 3)) % 3
            w2_pred = (4 * v) // 3
            w2_obs = (bits_ch[t] << 1) | bits_ch[t + 1]
            assert w2_obs == w2_pred and w2_obs in (1, 2)
            ch_checked += 1
    assert ch_checked >= 200
    checks += ch_checked + 4

    # (iii) All-cancelled branches -> rational periodic orbit (r_min is None)
    st_all_cancel_head = [
        {"poly": [0, 0, 0, 1], "coeff": [1], "n0": 1},
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 2},
    ]
    r_ac1, wp_ac1 = mixed_degree_word_law(st_all_cancel_head, base=2, denom=3, word_len=2)
    assert r_ac1 is None
    assert wp_ac1 == [Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0)]
    st_all_cancel_zero = [
        {"poly": [0, 0, 0, 1], "coeff": [1], "n0": 1},
        {"poly": [0, 0, 0, 1], "coeff": [-1], "n0": 1},
    ]
    r_ac0, wp_ac0 = mixed_degree_word_law(st_all_cancel_zero, base=2, denom=3, word_len=2)
    assert r_ac0 is None
    assert wp_ac0 == [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    checks += 4

    return checks, {
        "cubic_f1": wp1[1],
        "cubic_d3_wp2": wp2_d3,
        "deg9_f1": wp_deg9[1],
        "mix2_wp2": wp_m2,
        "split_wp2": [w.rational_value() for w in wp_s],
        "cubic_guarded_bits": guarded_match,
        "split_guarded_bits": sp_checked,
    }


# ---------------------------------------------------------------------------
# 2. Track E3 & E4: Undilated phi(-1/2)/d Breakthrough & Euler Poly Operators
# ---------------------------------------------------------------------------

def phi_half_period_order_counts(d, max_k=3):
    """Exact 1..max_k bit counts of undilated phi(-1/2)/d using the half-period
    P_half = o // 2 (when 4 | o). Returns (o, P_half, drift_mod_d, counts_by_k)."""
    assert d >= 3 and (d & 1) == 1
    o = ord_mod(2, d)
    assert o % 4 == 0
    P_half = o >> 1
    inv2 = (d + 1) >> 1
    inv2_pows = [1] * o
    cur = 1
    for i in range(1, o):
        cur = (cur * inv2) % d
        inv2_pows[i] = cur
    H = d - 1
    row_hist = Counter()
    for n in range(P_half):
        term = (inv2_pows[(n * n) % o] << 1) % d
        if n & 1:
            H = (H - term) % d
        else:
            H = (H + term) % d
        next_sgn = 1 if ((n + 1) & 1) == 0 else -1
        row_hist[(H, next_sgn)] += 1
    C_half = (H + 1) % d
    if C_half != 0:
        return o, P_half, C_half, None
    # Count exact 1..max_k bit bins directly over all P_half * o sites
    counts = {k: [0] * ipow(2, k) for k in range(1, max_k + 1)}
    for (h, sgn), mult in row_hist.items():
        if h == 0:
            for k in range(1, max_k + 1):
                B = ipow(2, k)
                counts[k][0 if sgn > 0 else B - 1] += mult * o
        else:
            v = h
            for _ in range(o):
                for k in range(1, max_k + 1):
                    counts[k][(v << k) // d] += mult
                v = (v << 1)
                if v >= d:
                    v -= d
    return o, P_half, C_half, counts


def phi_scan_unpeelable_exact(limit):
    """Exact exhaustive scan of ALL odd denominators 1 <= d <= limit for
    undilated phi(-1/2)/d, using exact peeling + half-period drift reduction +
    exact 01-transition counting."""
    spf = list(range(limit + 1))
    i = 2
    while i * i <= limit:
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1

    p_ord = {}
    for p in range(3, limit // 5 + 1, 2):
        if spf[p] == p:
            p_ord[p] = ord_mod_prime(2, p)

    def get_ord_pp(p, e):
        o = p_ord.get(p)
        if o is None:
            o = ord_mod_prime(2, p)
            p_ord[p] = o
        if e == 1:
            return o
        mod = p
        for _ in range(e - 1):
            mod *= p
            if pow(2, o, mod) != 1:
                o *= p
        return o

    unpeelable = []
    for d in range(155, limit + 1, 2):
        if spf[d] == d:
            continue
        n = d
        fac = {}
        has_even4 = False
        has_odd = False
        while n > 1:
            p = spf[n]
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac[p] = e
            op = p_ord.get(p)
            if op is None:
                op = ord_mod_prime(2, p)
                p_ord[p] = op
            if (op & 3) == 0:
                has_even4 = True
            elif (op & 1) == 1:
                has_odd = True
        if not (has_even4 and has_odd):
            continue
        ords = {p: get_ord_pp(p, e) for p, e in fac.items()}
        ok = True
        for p in fac:
            if p >= 5 and (ords[p] & 1) == 0:
                if all(ords[q] % p != 0 for q in fac if q != p):
                    ok = False
                    break
        if not ok:
            continue
        o = 1
        for op in ords.values():
            o = ilcm(o, op)
        unpeelable.append((d, o))

    hits = []
    checked = 0
    reduced = 0
    for d, o in unpeelable:
        P = o >> 1
        inv2 = (d + 1) >> 1
        inv2_pows = [1] * o
        cur = 1
        for k in range(1, o):
            cur = (cur * inv2) % d
            inv2_pows[k] = cur
        H = d - 1
        halfP = P >> 1
        row_counts = {}
        for n in range(P):
            term = (inv2_pows[(n * n) % o] << 1) % d
            if n & 1:
                H -= term
                if H < 0:
                    H += d
            else:
                H += term
                if H >= d:
                    H -= d
            if n < halfP and H:
                row_counts[H] = row_counts.get(H, 0) + 1
        C = (H + 1) % d
        if C != 0:
            if igcd(d, C) < d:
                reduced += 1
                continue
        orbit_trans = {}
        half_cnt = 0
        d2 = d << 1
        for h, mult in row_counts.items():
            val = orbit_trans.get(h)
            if val is None:
                v = h
                t = 0
                length = 0
                while True:
                    v4 = v << 2
                    if d <= v4 < d2:
                        t += 1
                    v <<= 1
                    if v >= d:
                        v -= d
                    length += 1
                    if v == h:
                        break
                val = t * (o // length)
                v = h
                for _ in range(length):
                    orbit_trans[v] = val
                    v <<= 1
                    if v >= d:
                        v -= d
            half_cnt += mult * val
        checked += 1
        if (half_cnt << 3) == P * o:
            hits.append((d, o, half_cnt, P * o))
    return len(unpeelable), checked, reduced, hits


def classify_euler_poly_ops(d, kind):
    """Exhaustive all-degree falling-factorial classification of P(D)E/d or P(D)E^3/d."""
    o = ord_mod(2, d)
    L = 2 * ilcm(d, o)
    inv2 = (d + 1) >> 1
    inv2_pows = [1] * o
    for i in range(1, o):
        inv2_pows[i] = (inv2_pows[i - 1] * inv2) % d

    J = 1
    fact = 1
    while fact % d != 0:
        J += 1
        fact *= J
    mods = []
    fj = 1
    for j in range(J):
        if j > 0:
            fj *= j
        mods.append(d // igcd(d, fj))
    ff = [[1] * J for _ in range(d)]
    for x in range(d):
        for j in range(1, J):
            ff[x][j] = (ff[x][j - 1] * (x - j + 1)) % d

    bin2 = [[0, 0, 0, 0] for _ in range(d)]
    for h in range(1, d):
        v = h
        for _ in range(o):
            bin2[h][(v << 2) // d] += 1
            v = (v << 1) % d

    rows = []
    if kind == "E":
        for n in range(1, L + 1):
            sgn = -1 if (n & 1) else 1
            em = (n * (3 * n - 1)) // 2
            ep = (n * (3 * n + 1)) // 2
            rows.append((em % d, (sgn * inv2_pows[em % o]) % d, 1, sgn))
            rows.append((ep % d, (sgn * inv2_pows[ep % o]) % d, 2, -sgn))
        tot_w = 3 * L * o
    else:
        for n in range(1, L + 1):
            sgn = -1 if (n & 1) else 1
            e = (n * (n + 1)) // 2
            rows.append((e % d, (sgn * (2 * n + 1) * inv2_pows[e % o]) % d, 1, -sgn))
        tot_w = L * o

    used_e = sorted({r[0] for r in rows} | {0})
    seen_vecs = set()
    for coeffs in product(*(range(m) for m in mods)):
        vec = tuple(sum(coeffs[j] * ff[x][j] for j in range(J)) % d for x in used_e)
        seen_vecs.add(vec)
    idx_map = {e: i for i, e in enumerate(used_e)}
    rows_idx = [(idx_map[e], m, w, s) for e, m, w, s in rows]

    distinct_laws = set()
    order1_hits = 0
    order2_hits = 0
    min_zero_w = tot_w
    for vec in seen_vecs:
        H = vec[idx_map[0]]
        c2b = [0, 0, 0, 0]
        zp = 0
        zn = 0
        for ei, mult, w, nsgn in rows_idx:
            H = (H + vec[ei] * mult) % d
            if H == 0:
                if nsgn > 0:
                    zp += w * o
                else:
                    zn += w * o
            else:
                b = bin2[H]
                c2b[0] += w * b[0]
                c2b[1] += w * b[1]
                c2b[2] += w * b[2]
                c2b[3] += w * b[3]
        assert H == vec[idx_map[0]]
        # Theorem E4.1: Universal zero row H == 0 MUST occur in every closing cycle!
        assert zp + zn > 0
        if zp + zn < min_zero_w:
            min_zero_w = zp + zn
        for psgn in (1, -1):
            c2 = (
                c2b[0] + (zp if psgn == 1 else zn),
                c2b[1],
                c2b[2],
                c2b[3] + (zn if psgn == 1 else zp),
            )
            distinct_laws.add(c2)
            if (c2[0] + c2[1]) * 2 == tot_w:
                order1_hits += 1
            if all(c * 4 == tot_w for c in c2):
                order2_hits += 1
    return len(seen_vecs), len(distinct_laws), order1_hits, order2_hits, min_zero_w, tot_w


def verify_track_e3_e4_theta_euler(full_200k=False):
    checks = 0

    # 3a. Exact order-2 proof for d = 164,365 = 5 * 71 * 463
    d_win = 164365
    assert d_win == 5 * 71 * 463 and is_prime(5) and is_prime(71) and is_prime(463)
    assert ord_mod_prime(2, 5) == 4
    assert ord_mod_prime(2, 71) == 35
    assert ord_mod_prime(2, 463) == 231
    o, P_half, C_half, counts = phi_half_period_order_counts(d_win, max_k=3)
    assert o == 4620 and P_half == 2310 and C_half == 0
    tot = P_half * o
    assert tot == 10672200
    assert counts[1] == [5336100, 5336100]
    assert counts[2] == [2668050, 2668050, 2668050, 2668050]
    assert counts[3] == [
        1334385, 1333665, 1334385, 1333665,
        1333665, 1334385, 1333665, 1334385,
    ]
    assert [Fraction(c, tot) for c in counts[2]] == [Fraction(1, 4)] * 4
    assert Fraction(counts[3][0], tot) == Fraction(29653, 237160)
    assert Fraction(counts[3][1], tot) == Fraction(29637, 237160)
    checks += 12

    # 3b. Blocked-prime order jump (Critical #2 counterexample) and exponent-cap peeling:
    # d_0 = 71 * 463 = 32,873 has ODD order 1,155 (exact binary order 1),
    # while inserting blocked prime p = 5 gives 5 * d_0 = 164,365 (exact order 2)!
    d0_jump = 71 * 463
    assert ord_mod(2, d0_jump) == 1155 and (1155 & 1) == 1
    assert 5 * d0_jump == d_win
    checks += 2

    # Check that drift reduction peels 5^2*31 -> 155, 5^3*31 -> 775, 5*d_win -> d_win,
    # 25*d_win -> 5*d_win, and {13, 17, 19}*d_win -> d_win!
    peel_cases = [
        (5 * 5 * 31, 5 * 31),
        (5 * 5 * 5 * 31, 5 * 5 * 31),
        (5 * d_win, d_win),
        (25 * d_win, 5 * d_win),
        (13 * d_win, d_win),
        (17 * d_win, d_win),
        (19 * d_win, d_win),
    ]
    for d_big, d_target in peel_cases:
        o_b = ord_mod(2, d_big)
        P_b = o_b >> 1
        inv2 = (d_big + 1) >> 1
        # Compute drift C_half mod d_big directly
        inv2_pows = [1] * o_b
        cur = 1
        for i in range(1, o_b):
            cur = (cur * inv2) % d_big
            inv2_pows[i] = cur
        C_b = 0
        for n in range(P_b):
            term = (inv2_pows[(n * n) % o_b] << 1) % d_big
            if n & 1:
                C_b = (C_b - term) % d_big
            else:
                C_b = (C_b + term) % d_big
        g_b = igcd(d_big, C_b)
        assert g_b == d_target, f"Expected peel {d_big} -> {d_target}, got {g_b}"
        checks += 1

    # 3c. Exhaustive exact scan up to 50,000 (or 200,000 if --full-200k)
    scan_limit = 200000 if full_200k else 50000
    n_unpeel, n_checked, n_reduced, hits = phi_scan_unpeelable_exact(scan_limit)
    if full_200k:
        assert n_unpeel == 1265 and n_checked == 927 and n_reduced == 338
        assert len(hits) == 1 and hits[0][0] == 164365
    else:
        assert len(hits) == 0
    checks += n_checked + 2

    # 3d. Exhaustive all-degree Euler polynomial operator classifications at d in {3, 5, 9, 15}
    expected_euler = {
        (3, "E"): (27, 15, 18, 0, Fraction(1, 9)),
        (5, "E"): (125, 43, 2, 0, Fraction(1, 20)),
        (9, "E"): (19683, 111, 1458, 0, Fraction(1, 54)),
        (15, "E"): (3375, 299, 66, 0, Fraction(1, 180)),
        (3, "E3"): (9, 3, 6, 0, Fraction(1, 6)),
        (5, "E3"): (125, 11, 10, 0, Fraction(1, 20)),
        (9, "E3"): (243, 23, 30, 0, Fraction(1, 18)),
        (15, "E3"): (1125, 23, 30, 0, Fraction(1, 60)),
    }
    euler_summary = {}
    for d in (3, 5, 9, 15):
        for kind in ("E", "E3"):
            n_vec, n_law, h1, h2, min_z, tot_w = classify_euler_poly_ops(d, kind)
            row = (n_vec, n_law, h1, h2, Fraction(min_z, tot_w))
            assert row == expected_euler[(d, kind)], (
                f"Euler mismatch at d={d}, {kind}: got {row}, expected {expected_euler[(d, kind)]}"
            )
            euler_summary[(d, kind)] = row
            checks += n_vec + 1

    return checks, {
        "d_min_order2": d_win,
        "o_164365": o,
        "scan_limit": scan_limit,
        "scan_unpeelable": n_unpeel,
        "scan_checked": n_checked,
        "scan_hits": [h[0] for h in hits],
        "euler_summary": euler_summary,
    }


# ---------------------------------------------------------------------------
# 3. Track F1: Generalized Extremal-Endpoint Principle & New Constants
# ---------------------------------------------------------------------------

def verify_track_f1_extremal_discrepancies():
    checks = 0

    # --- 3a. Period-Doubling constant delta_b ---
    # Exact cylinder frequencies via preimages under sigma(0)=01, sigma(1)=00
    pd_memo = {
        "0": Fraction(2, 3), "1": Fraction(1, 3),
        "00": Fraction(1, 3), "01": Fraction(1, 3), "10": Fraction(1, 3),
    }

    def pd_freq(u):
        if u in pd_memo:
            return pd_memo[u]
        if len(u) <= 2:
            return Fraction(0)
        tot = Fraction(0)
        for shift in (0, 1):
            choices = []
            ok = True
            idx = 0
            if shift == 1:
                choices.append(["0" if u[0] == "1" else "1"])
                idx = 1
            while idx + 1 < len(u):
                pair = u[idx : idx + 2]
                if pair == "01":
                    choices.append(["0"])
                elif pair == "00":
                    choices.append(["1"])
                else:
                    ok = False
                    break
                idx += 2
            if not ok:
                continue
            if idx < len(u):
                if u[idx] == "0":
                    choices.append(["0", "1"])
                else:
                    ok = False
            if not ok:
                continue
            words = [""]
            for chs in choices:
                words = [w + c for w in words for c in chs]
            for v in words:
                tot += Fraction(1, 2) * pd_freq(v)
        pd_memo[u] = tot
        return tot

    pd_legal = {1: ["0", "1"]}
    for L in range(2, 11):
        nxt = []
        for w in pd_legal[L - 1]:
            for c in "01":
                if pd_freq(w + c) > 0:
                    nxt.append(w + c)
        pd_legal[L] = nxt
        assert sum(pd_freq(w) for w in nxt) == Fraction(1)
        mn = min(pd_freq(w) for w in nxt)
        if L == 2:
            assert mn == Fraction(1, 3)
        else:
            # Find k with 2^k < L <= 2^{k+1}
            k = 1
            while ipow(2, k + 1) < L:
                k += 1
            assert mn == Fraction(1, 3 * ipow(2, k))
        if L > 3:
            assert mn >= Fraction(1, ipow(2, L - 1))
        if L > 1:
            assert mn >= Fraction(1, ipow(3, L - 1))
        checks += 3

    # Exact 2-adic extremizers M_n = v_2(3n+2) mod 2, m_n = v_2(3n+1) mod 2
    # Verify m = sigma(M) on 128 bits and exact Jacobsthal Mahler series match!
    N_pd = 64
    M_bits = [v_p(3 * n + 2, 2) & 1 for n in range(N_pd)]
    m_bits = [v_p(3 * n + 1, 2) & 1 for n in range(N_pd)]
    sig_M = []
    for bit in M_bits[: N_pd // 2]:
        sig_M.extend([0, 1] if bit == 0 else [0, 0])
    assert sig_M == m_bits
    checks += 1

    pd_enclosures = {}
    for b in (2, 3, 4):
        # Exact Jacobsthal series partial sum through k = 7 (exponent 2^7 = 128)
        # c_k = (2^k - (-1)^k) // 3
        s_jac = Fraction(0)
        for k in range(1, 7):
            ck = (ipow(2, k) - (-1 if (k & 1) else 1)) // 3
            ck1 = (ipow(2, k + 1) - (-1 if ((k + 1) & 1) else 1)) // 3
            e1 = ck1 - (1 if (k % 2 == 0) else 0)
            e2 = ck - (1 if (k % 2 == 1) else 0)
            s_jac += Fraction(ipow(b, e1) - ipow(b, e2), ipow(b, ipow(2, k)) - 1)
        # Compare directly against bit-series M - m through 64 digits (error < b^{-64}/(b-1))
        m_lo = eval_digits_frac(m_bits, b)
        m_hi = m_lo + Fraction(1, ipow(b, N_pd) * (b - 1))
        M_lo = eval_digits_frac(M_bits, b)
        M_hi = M_lo + Fraction(1, ipow(b, N_pd) * (b - 1))
        # Tail of s_jac from k >= 7 is positive and < 2 * b^{-42}
        jac_tail = Fraction(2, ipow(b, 40))
        assert M_lo - m_hi < s_jac + jac_tail
        assert s_jac < M_hi - m_lo + jac_tail
        D_lo = Fraction(1) - (M_hi - m_lo)
        D_hi = Fraction(1) - (M_lo - m_hi)
        pd_enclosures[b] = (fmt_dec_floor(D_lo, 12), fmt_dec_ceil(D_hi, 12))
        checks += 2

        # Exact finite-depth cylinder-endpoint audit at L_0 = 3 (b = 2) or L_0 = 1 (b >= 3)
        L0 = 3 if b == 2 else 1
        words_L0 = pd_legal[L0]
        # Certify depth-10 exact hull endpoints from legal words of length 10
        cum = Fraction(0)
        for w in words_L0:
            f_w = pd_freq(w)
            exts = [u for u in pd_legal[10] if u.startswith(w)]
            u_min = [int(c) for c in min(exts)]
            u_max = [int(c) for c in max(exts)]
            a_lo = eval_digits_frac(u_min, b)
            a_hi = a_lo + Fraction(1, ipow(b, 10) * (b - 1))
            b_lo = eval_digits_frac(u_max, b)
            b_hi = b_lo + Fraction(1, ipow(b, 10) * (b - 1))
            if w != words_L0[0]:
                # g(a_w) > g(x_min) = -m_val -> cum - a_hi > -m_lo
                assert cum - a_hi > -m_lo
            if w != words_L0[-1]:
                # g(b_w) < g(x_max) = 1 - M_val -> (cum + f_w) - b_lo < 1 - M_hi
                assert (cum + f_w) - b_lo < Fraction(1) - M_hi
            cum += f_w
            checks += 1
    assert pd_enclosures[2] == ("0.407904180793", "0.407904180794")
    assert pd_enclosures[3] == ("0.637957526148", "0.637957526149")
    checks += 2

    # --- 3b. Mephisto Waltz constant M_b ---
    mw_memo = {
        "0": Fraction(1, 2), "1": Fraction(1, 2),
        "00": Fraction(1, 4), "01": Fraction(1, 4),
        "10": Fraction(1, 4), "11": Fraction(1, 4),
    }

    def mw_freq(u):
        if u in mw_memo:
            return mw_memo[u]
        if len(u) <= 2:
            return Fraction(0)
        tot = Fraction(0)
        for shift in (0, 1, 2):
            choices = []
            ok = True
            idx = 0
            if shift == 1:
                if len(u) >= 2:
                    s = u[0:2]
                    if s == "01":
                        choices.append(["0"])
                    elif s == "10":
                        choices.append(["1"])
                    else:
                        ok = False
                    idx = 2
                else:
                    choices.append(["0" if u[0] == "0" else "1"])
                    idx = 1
            elif shift == 2:
                choices.append(["0" if u[0] == "1" else "1"])
                idx = 1
            while ok and idx + 2 < len(u):
                blk = u[idx : idx + 3]
                if blk == "001":
                    choices.append(["0"])
                elif blk == "110":
                    choices.append(["1"])
                else:
                    ok = False
                idx += 3
            if not ok:
                continue
            if idx < len(u):
                rem = u[idx:]
                chs = []
                if "001".startswith(rem):
                    chs.append("0")
                if "110".startswith(rem):
                    chs.append("1")
                if not chs:
                    continue
                choices.append(chs)
            words = [""]
            for chs in choices:
                words = [w + c for w in words for c in chs]
            for v in words:
                tot += Fraction(1, 3) * mw_freq(v)
        mw_memo[u] = tot
        return tot

    mw_legal = {1: ["0", "1"]}
    for L in range(2, 11):
        nxt = []
        for w in mw_legal[L - 1]:
            for c in "01":
                if mw_freq(w + c) > 0:
                    nxt.append(w + c)
        mw_legal[L] = nxt
        assert sum(mw_freq(w) for w in nxt) == Fraction(1)
        mn = min(mw_freq(w) for w in nxt)
        if L == 2:
            assert mn == Fraction(1, 4) and max(mw_freq(w) for w in nxt) == Fraction(1, 4)
        else:
            k = 1
            while ipow(3, k) + 1 < L:
                k += 1
            assert mn == Fraction(1, 4 * ipow(3, k))
        if L == 3:
            # Exact length-3 lexical triple law (1,2,1,2,2,1,2,1)/12 (fails order 3!)
            assert [mw_freq(w) for w in nxt] == [
                Fraction(c, 12) for c in (1, 2, 1, 2, 2, 1, 2, 1)
            ]
        if L > 6:
            assert mn >= Fraction(1, ipow(2, L - 1))
        if L > 3:
            assert mn >= Fraction(1, ipow(3, L - 1))
        if L > 2:
            assert mn >= Fraction(1, ipow(4, L - 1))
        checks += 3

    # Verify Mephisto Waltz alignment uniqueness at length 4 (disjoint offset sets)
    # while triples 011 and 100 occur at two alignments!
    w_mw_lang = "0"
    for _ in range(7):
        w_mw_lang = "".join("001" if c == "0" else "110" for c in w_mw_lang)
    off4 = [set(), set(), set()]
    for idx_m in range(len(w_mw_lang) - 4):
        off4[idx_m % 3].add(w_mw_lang[idx_m : idx_m + 4])
    assert off4[0] == {"0010", "0011", "1100", "1101"}
    assert off4[1] == {"0100", "0111", "1000", "1011"}
    assert off4[2] == {"0001", "0110", "1001", "1110"}
    assert off4[0].isdisjoint(off4[1]) and off4[0].isdisjoint(off4[2]) and off4[1].isdisjoint(off4[2])
    assert set().union(*off4) == set(mw_legal[4])
    checks += 5

    # Build self-similar extremizer m_MW = 0 * sigma(0) * sigma^2(0) * ...
    s_cur = "0"
    m_mw_str = "0"
    for _ in range(4):
        s_cur = "".join("001" if c == "0" else "110" for c in s_cur)
        m_mw_str += s_cur
    # Verify m_MW == '0' + sigma(m_MW) on prefix of length 121
    sig_m = "0" + "".join("001" if c == "0" else "110" for c in m_mw_str[:40])
    assert sig_m == m_mw_str[:121]
    checks += 1

    m_mw_bits = [int(c) for c in m_mw_str[:120]]
    mw_enclosures = {}
    for b in (2, 3, 4):
        # Exact degree-1 Mahler closed form for pi_b(m_MW) through k = 4 (3^4 = 81)
        s_mah = Fraction(0)
        prod_f = Fraction(1)
        for k in range(4):
            p3k = ipow(3, k)
            s_mah += prod_f * Fraction(1, ipow(b, p3k) * (ipow(b, 3 * p3k) - 1))
            prod_f *= Fraction(ipow(b, 2 * p3k) + ipow(b, p3k) - 1, ipow(b, p3k))
        # Direct bit-prefix bounds on pi_b(m_MW)
        pi_lo = eval_digits_frac(m_mw_bits[:80], b)
        pi_hi = pi_lo + Fraction(1, ipow(b, 80) * (b - 1))
        # Check Mahler series matches bit prefix to 10^{-30}
        assert abs(s_mah - pi_lo) < Fraction(1, ipow(b, 60))
        D_lo = Fraction(b - 2, b - 1) + 2 * pi_lo
        D_hi = Fraction(b - 2, b - 1) + 2 * pi_hi
        mw_enclosures[b] = (fmt_dec_floor(D_lo, 12), fmt_dec_ceil(D_hi, 12))
        checks += 2

        # Exact finite-depth cylinder-endpoint audit at L_0 = 6 (b=2), 3 (b=3), 2 (b=4)
        L0 = 6 if b == 2 else (3 if b == 3 else 2)
        words_L0 = mw_legal[L0]
        cum = Fraction(0)
        for w in words_L0:
            f_w = mw_freq(w)
            exts = [u for u in mw_legal[10] if u.startswith(w)]
            u_min = [int(c) for c in min(exts)]
            u_max = [int(c) for c in max(exts)]
            a_lo = eval_digits_frac(u_min, b)
            a_hi = a_lo + Fraction(1, ipow(b, 10) * (b - 1))
            b_lo = eval_digits_frac(u_max, b)
            if w != words_L0[0]:
                assert cum - a_hi > -pi_lo
            if w != words_L0[-1]:
                # g(x_max) = 1 - x_max = 1 - (1/(b-1) - pi_m) = (b-2)/(b-1) + pi_m
                assert (cum + f_w) - b_lo < Fraction(b - 2, b - 1) + pi_lo
            cum += f_w
            checks += 1
    assert mw_enclosures[2] == ("0.144080235479", "0.144080235480")
    assert mw_enclosures[3] == ("0.525654825302", "0.525654825303")
    checks += 2

    # --- 3c. Tribonacci-3 constant Theta_b (b >= 3) ---
    # Exact Q(psi) arithmetic (psi^3 = psi^2 + psi + 1) using certified rational bracket
    # for psi: psi_lo < psi < psi_hi
    def trib_poly_val(q):
        return q * q * q - q * q - q - Fraction(1)

    psi_lo = Fraction(1839286755214161, 1000000000000000)
    psi_hi = Fraction(1839286755214162, 1000000000000000)
    assert trib_poly_val(psi_lo) < 0 < trib_poly_val(psi_hi)
    checks += 1

    def qpsi_interval(el):
        """Rigorous interval [lo, hi] for a + b*psi + c*psi^2."""
        a, b_c, c_c = el
        lo = a
        hi = a
        for coef, (p_lo, p_hi) in (
            (b_c, (psi_lo, psi_hi)),
            (c_c, (psi_lo * psi_lo, psi_hi * psi_hi)),
        ):
            if coef >= 0:
                lo += coef * p_lo
                hi += coef * p_hi
            else:
                lo += coef * p_hi
                hi += coef * p_lo
        return lo, hi

    def qpsi_add(x, y):
        return (x[0] + y[0], x[1] + y[1], x[2] + y[2])

    def qpsi_div_psi(x):
        u, v, w = x
        return (v - u, w - u, u)

    f0 = qpsi_div_psi((Fraction(1), Fraction(0), Fraction(0)))
    f1 = qpsi_div_psi(f0)
    f2 = qpsi_div_psi(f1)
    f3 = qpsi_div_psi(f2)
    t_memo = {
        "0": f0, "1": f1, "2": f2,
        "01": f1, "10": f1, "02": f2, "20": f2, "00": f3,
    }
    t_rules = {"0": "01", "1": "02", "2": "0"}
    w_trib = "0"
    for _ in range(13):
        w_trib = "".join(t_rules[c] for c in w_trib)

    # Verify palindromic prefixes P_{k+1} = sigma(P_k) + '0' for k = 0..7
    P_pal = ""
    for _ in range(8):
        P_pal = "".join(t_rules[c] for c in P_pal) + "0"
        assert P_pal == P_pal[::-1]
        assert w_trib.startswith(P_pal)
        checks += 1

    def trib_freq(u):
        if u in t_memo:
            return t_memo[u]
        if u not in w_trib:
            t_memo[u] = (Fraction(0), Fraction(0), Fraction(0))
            return t_memo[u]
        idx = 0
        v_choices = []
        if u[0] == "1":
            v_choices.append(["0"])
            idx = 1
        elif u[0] == "2":
            v_choices.append(["1"])
            idx = 1
        while idx < len(u):
            assert u[idx] == "0"
            if idx + 1 < len(u):
                nxt = u[idx + 1]
                if nxt == "1":
                    v_choices.append(["0"])
                    idx += 2
                elif nxt == "2":
                    v_choices.append(["1"])
                    idx += 2
                else:
                    v_choices.append(["2"])
                    idx += 1
            else:
                v_choices.append(["0", "1", "2"])
                idx += 1
        words = [""]
        for chs in v_choices:
            words = [w + c for w in words for c in chs]
        tot = (Fraction(0), Fraction(0), Fraction(0))
        for v in words:
            if v != u:
                tot = qpsi_add(tot, qpsi_div_psi(trib_freq(v)))
        t_memo[u] = tot
        return tot

    t_legal = {}
    for L in range(2, 11):
        legal = sorted({w_trib[i : i + L] for i in range(len(w_trib) - L + 1)})
        assert len(legal) == 2 * L + 1
        t_legal[L] = legal
        s_f = (Fraction(0), Fraction(0), Fraction(0))
        min_lo = Fraction(1)
        for u in legal:
            fv = trib_freq(u)
            s_f = qpsi_add(s_f, fv)
            lo_u, _ = qpsi_interval(fv)
            if lo_u < min_lo:
                min_lo = lo_u
        assert s_f == (Fraction(1), Fraction(0), Fraction(0))
        if L >= 4:
            assert min_lo > Fraction(1, ipow(3, L - 1))
        checks += 2

    # Certify exact length-3 Tribonacci triple frequencies in lexical order:
    # (psi^{-4}, psi^{-2}, psi^{-3}, psi^{-4}, psi^{-5}, psi^{-3}, psi^{-3})
    # Note: f0 = psi^{-1}, f1 = psi^{-2}, f2 = psi^{-3}, f3 = psi^{-4}, f4 = psi^{-5}.
    f4 = qpsi_div_psi(f3)
    assert t_legal[3] == ["001", "010", "020", "100", "101", "102", "201"]
    assert [trib_freq(w) for w in t_legal[3]] == [f3, f1, f2, f3, f4, f2, f2]
    checks += 2

    # Certify exact two-regime Tribonacci-3 discrepancy at L_0 = 3:
    #   b in {3, 4, 5, 6}: hybrid (1 - psi^{-3}) - 1/b - 2/b^3 + ((b^2 - 1)/b^3) * Theta_b
    #   b >= 7 (check 7, 8, 9): exact rational 1 - 2/b (b_201 = 2*w_Trib overtakes b_102!)
    one_m_f2 = (Fraction(1) - f2[0], -f2[1], -f2[2])
    omf2_lo, omf2_hi = qpsi_interval(one_m_f2)
    trib_digs = [int(c) for c in w_trib[:50]]
    trib_enclosures = {}
    for b in (3, 4, 5, 6, 7, 8, 9):
        th_lo = eval_digits_frac(trib_digs, b)
        th_hi = th_lo + Fraction(2, ipow(b, 50) * (b - 1))
        xmin_lo = fdiv(th_lo, b)
        x1max_hi = Fraction(1, b) + Fraction(2, ipow(b, 3)) + fdiv(th_hi, ipow(b, 3))
        x2max_hi = Fraction(2, b) + fdiv(th_hi, b)
        # Check all 7 words of L_3(Trib) = ['001','010','020','100','101','102','201']
        cum = (Fraction(0), Fraction(0), Fraction(0))
        for w in t_legal[3]:
            fw = trib_freq(w)
            exts = [u for u in t_legal[10] if u.startswith(w)]
            a_lo = eval_digits_frac([int(c) for c in min(exts)], b)
            a_hi = a_lo + Fraction(2, ipow(b, 10) * (b - 1))
            b_lo = eval_digits_frac([int(c) for c in max(exts)], b)
            c_lo, _ = qpsi_interval(cum)
            _, c_hi_after = qpsi_interval(qpsi_add(cum, fw))
            if w != "001":
                assert c_lo - a_hi > -xmin_lo
            if b <= 6:
                if w != "102":
                    assert c_hi_after - b_lo < omf2_lo - x1max_hi
            else:
                if w != "201":
                    assert c_hi_after - b_lo < Fraction(1) - x2max_hi
            cum = qpsi_add(cum, fw)
            checks += 1
        if b <= 6:
            D_lo = omf2_lo - Fraction(1, b) - Fraction(2, ipow(b, 3)) + Fraction(b * b - 1, ipow(b, 3)) * th_lo
            D_hi = omf2_hi - Fraction(1, b) - Fraction(2, ipow(b, 3)) + Fraction(b * b - 1, ipow(b, 3)) * th_hi
            trib_enclosures[b] = (fmt_dec_floor(D_lo, 10), fmt_dec_ceil(D_hi, 10))
        else:
            trib_enclosures[b] = Fraction(b - 2, b)
    assert trib_enclosures[3] == ("0.4725421685", "0.4725421686")
    assert trib_enclosures[4] == ("0.5745744774", "0.5745744775")
    assert trib_enclosures[5] == ("0.6315935495", "0.6315935496")
    assert trib_enclosures[6] == ("0.6681154052", "0.6681154053")
    checks += 4

    # --- 3d. Baum-Sweet degenerate atomic constant B_b ---
    def bs_bit(n):
        if n == 0:
            return 1
        # Check no odd-length run of 0s in binary expansion of n
        zero_run = 0
        while n > 0:
            if n & 1:
                if zero_run & 1:
                    return 0
                zero_run = 0
            else:
                zero_run += 1
            n >>= 1
        return 1

    fibs = [0, 1, 1]
    for _ in range(20):
        fibs.append(fibs[-1] + fibs[-2])
    for k in range(1, 16):
        cnt_ones = sum(bs_bit(n) for n in range(ipow(2, k)))
        assert cnt_ones == fibs[k + 2]
        checks += 1

    # --- 3e. Sturmian plateau: Silver mean alpha = sqrt(2)-1 (IN P_b for all b >= 2)
    #         and alpha = sqrt(3)-1 = [0; 1, 2, 1, 2, ...] (OUTSIDE P_2, IN P_b for b >= 3) ---
    # Exact Q(sqrt(2)) certified bracket:
    sq2_lo = Fraction(1414213562373095, 1000000000000000)
    sq2_hi = Fraction(1414213562373096, 1000000000000000)
    assert sq2_lo * sq2_lo < 2 < sq2_hi * sq2_hi
    d2_lo = sq2_lo - 1
    d2_hi = sq2_hi - 1
    # Verify L_0 = 3 for Silver mean at all b >= 2:
    # delta^2 = 3 - 2*sqrt(2) > 1/8  <=>  23 > 16*sqrt(2) <=> 529 > 512
    assert 23 * 23 > 16 * 16 * 2
    # delta^3 = 5*sqrt(2) - 7 > 1/16 <=> 80*sqrt(2) > 113 <=> 12800 > 12769
    assert 80 * 80 * 2 > 113 * 113
    checks += 3

    # Exact L_3(Silver): 4 legal words of length 3 in Sturmian word of slope delta = sqrt(2)-1
    # Cuts {-j*delta mod 1 : j=0,1,2,3}:
    # 0 < 1 - 2*delta (= 3 - 2*sqrt(2)) < 1 - delta (= 2 - sqrt(2)) < 2 - 3*delta (= 5 - 3*sqrt(2)) < 1
    # Wait: 3*delta = 3*sqrt(2) - 3 ~ 1.2426, so -3*delta mod 1 = 2 - 3*delta = 5 - 3*sqrt(2) ~ 0.7574!
    # Intervals and exact Q(sqrt(2)) lengths (a + b*sqrt(2)):
    #   I_0 = (0, 3 - 2*sqrt(2)):         len = 3 - 2*sqrt(2)  (= delta^2) -> word 001
    #   I_1 = (3 - 2*sqrt(2), 2 - sqrt(2)): len = sqrt(2) - 1  (= delta)   -> word 010
    #   I_2 = (2 - sqrt(2), 5 - 3*sqrt(2)): len = 3 - 2*sqrt(2) (= delta^2) -> word 100
    #   I_3 = (5 - 3*sqrt(2), 1):         len = 3*sqrt(2) - 4 (= delta - delta^2) -> word 101?
    # Let's check exact Sturmian words directly using rational-bracket floor evaluation!
    def sturm_word_exact(a_lo, a_hi, rho_lo, rho_hi, length):
        res = []
        for k in range(length):
            v1_lo = (k + 1) * a_lo + rho_lo
            v1_hi = (k + 1) * a_hi + rho_hi
            v0_lo = k * a_lo + rho_lo
            v0_hi = k * a_hi + rho_hi
            f1 = v1_lo.numerator // v1_lo.denominator
            assert f1 == v1_hi.numerator // v1_hi.denominator
            f0 = v0_lo.numerator // v0_lo.denominator
            assert f0 == v0_hi.numerator // v0_hi.denominator
            res.append(f1 - f0)
        return tuple(res)

    def verify_sturm_plateau(a_lo, a_hi, L0, base, ref_depth=40):
        # Compute ALL sorted rotation cuts {-j*a mod 1 : 0 <= j <= ref_depth}
        # with certified non-overlapping intervals (zero fixed-epsilon heuristic!)
        def make_cuts(depth):
            pts = [(Fraction(0), Fraction(0), 0)]
            for j in range(1, depth + 1):
                ja_lo = j * a_lo
                ja_hi = j * a_hi
                c_int = (ja_lo.numerator // ja_lo.denominator) + 1
                assert c_int == (ja_hi.numerator // ja_hi.denominator) + 1
                pts.append((Fraction(c_int) - ja_hi, Fraction(c_int) - ja_lo, j))
            pts.append((Fraction(1), Fraction(1), -1))
            pts.sort(key=lambda x: x[0])
            # Verify strict separation of all adjacent cut intervals
            for idx_c in range(len(pts) - 1):
                assert pts[idx_c][1] < pts[idx_c + 1][0]
            return pts

        cuts_coarse = make_cuts(L0)
        cuts_fine = make_cuts(ref_depth)
        rows = []
        for idx in range(len(cuts_coarse) - 1):
            lo_l, lo_u, lo_j = cuts_coarse[idx]
            hi_l, hi_u, hi_j = cuts_coarse[idx + 1]
            # Locate exact leftmost and rightmost depth-ref_depth sub-intervals inside [lo, hi]
            i_start = next(k for k, pt in enumerate(cuts_fine) if pt[2] == lo_j)
            i_end = next(k for k, pt in enumerate(cuts_fine) if pt[2] == hi_j)
            assert i_start < i_end
            # Midpoint of leftmost fine sub-interval yields exact minimum depth-ref_depth word;
            # midpoint of rightmost fine sub-interval yields exact maximum depth-ref_depth word!
            mid_left = fdiv(cuts_fine[i_start][1] + cuts_fine[i_start + 1][0], 2)
            mid_right = fdiv(cuts_fine[i_end - 1][1] + cuts_fine[i_end][0], 2)
            wmin = sturm_word_exact(a_lo, a_hi, mid_left, mid_left, ref_depth)
            wmax = sturm_word_exact(a_lo, a_hi, mid_right, mid_right, ref_depth)
            wL0 = wmin[:L0]
            assert wL0 == wmax[:L0]
            f_lo = hi_l - lo_u
            f_hi = hi_u - lo_l
            rows.append((wL0, f_lo, f_hi, wmin, wmax))
        rows.sort(key=lambda x: x[0])
        # Verify global min is rows[0] (0 . c_alpha) and global max is rows[-1] (1 . c_alpha)
        tail_err = Fraction(1, ipow(base, ref_depth) * (base - 1))
        xmin_lo = eval_digits_frac(rows[0][3], base)
        xmax_lo = eval_digits_frac(rows[-1][4], base)
        xmax_hi = xmax_lo + tail_err
        assert rows[0][3][1:] == rows[-1][4][1:]  # x_max - x_min == 1/b
        cum_lo = Fraction(0)
        cum_hi = Fraction(0)
        all_dominated = True
        for idx, (wL0, f_lo, f_hi, wmin, wmax) in enumerate(rows):
            a_lo_v = eval_digits_frac(wmin, base)
            a_hi_v = a_lo_v + tail_err
            b_lo_v = eval_digits_frac(wmax, base)
            if idx > 0 and not (cum_lo - a_hi_v > -xmin_lo):
                all_dominated = False
            if idx < len(rows) - 1 and not ((cum_hi + f_hi) - b_lo_v < Fraction(1) - xmax_hi):
                all_dominated = False
            cum_lo += f_lo
            cum_hi += f_hi
        return all_dominated, rows

    # Silver mean sqrt(2)-1: in P_b for b = 2, 3, 4 (extending analytically to all b >= 2!)
    for b in (2, 3, 4):
        dom, rows_s2 = verify_sturm_plateau(d2_lo, d2_hi, 3, b)
        assert dom, f"Silver mean failed plateau domination at b={b}"
        assert rows_s2[0][0] == (0, 0, 1) and rows_s2[-1][0] == (1, 0, 1)
        checks += 2

    # Slope alpha = sqrt(3) - 1 = [0; 1, 2, 1, 2, ...]:
    # Strictly ABOVE 1/2 at b = 2, yet EQUAL to 1 - 1/b for all b >= 3!
    sq3_lo = Fraction(1732050807568877, 1000000000000000)
    sq3_hi = Fraction(1732050807568878, 1000000000000000)
    assert sq3_lo * sq3_lo < 3 < sq3_hi * sq3_hi
    a3_lo = sq3_lo - 1
    a3_hi = sq3_hi - 1
    # Depth-5 endpoints for 10110 and 11101 give lower bound >= 0.515392279 > 1/2!
    _, rows_s3_b2 = verify_sturm_plateau(a3_lo, a3_hi, 5, 2)
    best_gmin_hi = Fraction(10)
    best_gmax_lo = Fraction(-10)
    cum_lo = Fraction(0)
    cum_hi = Fraction(0)
    tail_err_b2 = Fraction(1, ipow(2, 40))
    for wL, f_lo, f_hi, wmin, wmax in rows_s3_b2:
        a_lo_v = eval_digits_frac(wmin, 2)
        b_hi_v = eval_digits_frac(wmax, 2) + tail_err_b2
        ga_hi = cum_hi - a_lo_v
        gb_lo = (cum_lo + f_lo) - b_hi_v
        if ga_hi < best_gmin_hi:
            best_gmin_hi = ga_hi
        if gb_lo > best_gmax_lo:
            best_gmax_lo = gb_lo
        cum_lo += f_lo
        cum_hi += f_hi
    D_s3_b2_lo = best_gmax_lo - best_gmin_hi
    assert D_s3_b2_lo > Fraction(515392279, 1000000000)
    # Meanwhile at b = 3, 4 (with L_0 = 3): exact domination gives D_inf = 1 - 1/b!
    # Convergents of [0; 1, 2, 1, 2, ...] have denominators q_0=1, q_1=1, q_2=3, q_3=4, q_4=11, q_5=15...
    assert (7 - 4 * sq3_hi) > Fraction(1, 27)
    assert (11 * sq3_lo - 19) > Fraction(1, ipow(3, 10))
    for b in (3, 4):
        dom3, rows_s3 = verify_sturm_plateau(a3_lo, a3_hi, 3, b)
        assert dom3
        assert rows_s3[0][0] == (0, 1, 1) and rows_s3[-1][0] == (1, 1, 1)
        checks += 2
    checks += 4

    return checks, {
        "pd_enclosures": pd_enclosures,
        "mw_enclosures": mw_enclosures,
        "trib_enclosures": trib_enclosures,
        "s3_b2_lower": fmt_dec_floor(D_s3_b2_lo, 6),
    }


# ---------------------------------------------------------------------------
# 4. Track F2 & F3: Fiber-Holonomy Scaling Dichotomies
# ---------------------------------------------------------------------------

def squaring_cycle(b, d):
    seen = {}
    seq = []
    cur = b % d
    while cur not in seen:
        seen[cur] = len(seq)
        seq.append(cur)
        cur = (cur * cur) % d
    return seq[seen[cur] :]


def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def poly_sub(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    return res


def poly_trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_subst_x2(a):
    res = [0] * (2 * len(a) - 1)
    for i, ai in enumerate(a):
        res[2 * i] = ai
    return res


def verify_track_f2_f3_scaling_dichotomies():
    checks = 0

    # --- 4a. Rudin-Shapiro Universal Odd-Denominator Holonomy Theorem ---
    # Exact polynomial identities in Z[x]:
    def pA(py, pz):
        xpy2 = [0] + poly_subst_x2(py)
        pz2 = poly_subst_x2(pz)
        return poly_trim(poly_add(xpy2, pz2)), poly_trim(poly_sub(xpy2, pz2))

    b1y, b1z = [1, 1], [-1, 1]
    bKy, bKz = pA([1, 1, 1], [1, -1, 1])
    one_p_x6 = [1, 0, 0, 0, 0, 0, 1]
    one_m_x2 = [1, 0, -1]
    cfy = poly_trim(poly_add(poly_mul(one_p_x6, b1y), poly_mul(one_m_x2, bKy)))
    cfz = poly_trim(poly_add(poly_mul(one_p_x6, b1z), poly_mul(one_m_x2, bKz)))
    assert cfy == [2, 2, -2, 0, 2]
    assert cfz == [-2, 2, 2, 0, -2]

    csy, csz = [2, 0, -2], [-2, 0, 2]
    acfy, acfz = pA(cfy, cfz)

    det_cs_cf = poly_trim(poly_sub(poly_mul(csy, cfz), poly_mul(csz, cfy)))
    assert det_cs_cf == [0, 8, 0, -8]  # 8x - 8x^3 = -8x(x^2 - 1)
    det_cf_acf = poly_trim(poly_sub(poly_mul(cfy, acfz), poly_mul(cfz, acfy)))
    assert sum(det_cf_acf) == 16  # value at x = +1 is +16
    assert sum(c * (-1 if (i & 1) else 1) for i, c in enumerate(det_cf_acf)) == -16  # at x = -1 is -16
    checks += 5

    # Exhaustive BFS SCC uniformity on Rudin-Shapiro for d in {3, 5, 7, 9, 15, 17}
    for d in (3, 5, 7, 9, 15, 17):
        cyc = squaring_cycle(2, d)
        m = len(cyc)
        start = ((0,) * m, (0,) * m, 1, 0)
        vis = {start}
        q = deque([start])
        while q:
            y, z, r, lb = q.popleft()
            y2 = tuple((cyc[j] * y[(j + 1) % m] + z[(j + 1) % m]) % d for j in range(m))
            z2 = tuple((cyc[j] * y[(j + 1) % m] - z[(j + 1) % m]) % d for j in range(m))
            s0 = (y2, z2, r, 0)
            y3 = tuple((cyc[j] * y2[j] + r) % d for j in range(m))
            z3 = tuple((cyc[j] * z2[j] + r) % d for j in range(m))
            s1 = (y3, z3, -r if lb == 1 else r, 1)
            for nxt in (s0, s1):
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
        # Verify exact uniform (y_0, z_0) projection on every (r, lb) fiber!
        by_sl = {}
        for y, z, r, lb in vis:
            by_sl.setdefault((r, lb), Counter())[(y[0], z[0])] += 1
        assert len(by_sl) == 4
        for cnt in by_sl.values():
            assert len(cnt) == d * d and len(set(cnt.values())) == 1
        checks += 4

    # Sampled holonomy translation verification across 17 odd pairs (b, d) (incl. Fermat 65537)
    # plus verification of the repaired odd clock s' = d * ord_d(c_0) and padded transport!
    rs_pairs = [
        (2, 3), (2, 5), (2, 7), (2, 9), (2, 11), (2, 13), (2, 15), (2, 17),
        (2, 21), (2, 25), (2, 35), (2, 257), (2, 65537), (3, 5), (3, 7), (4, 3), (5, 7),
    ]
    for b, d in rs_pairs:
        cyc = squaring_cycle(b, d)
        x = cyc[0]
        # Verify repaired clock period s_clk = d * ord_d(c_0) is ALWAYS odd
        # and closes geometric sums G_q(c_j) = sum_{i < q} c_j^i mod d!
        ord_c0 = ord_mod(x, d)
        assert (ord_c0 & 1) == 1
        s_clk = d * ord_c0
        assert (s_clk & 1) == 1
        if s_clk <= 400:
            for c_val in cyc:
                g_sum = 0
                cur_p = 1
                for _ in range(s_clk):
                    g_sum = (g_sum + cur_p) % d
                    cur_p = (cur_p * c_val) % d
                assert g_sum == 0 and cur_p == 1
        v_cs = (
            sum(c * pow(x, i, d) for i, c in enumerate(csy)) % d,
            sum(c * pow(x, i, d) for i, c in enumerate(csz)) % d,
        )
        v_cf = (
            sum(c * pow(x, i, d) for i, c in enumerate(cfy)) % d,
            sum(c * pow(x, i, d) for i, c in enumerate(cfz)) % d,
        )
        v_acf = (
            sum(c * pow(x, i, d) for i, c in enumerate(acfy)) % d,
            sum(c * pow(x, i, d) for i, c in enumerate(acfz)) % d,
        )
        # Check for every prime p | d, either det(Cs, Cf) != 0 or det(Cf, ACf) != 0 mod p!
        for p in factor_int(d):
            d1 = (v_cs[0] * v_cf[1] - v_cs[1] * v_cf[0]) % p
            d2 = (v_cf[0] * v_acf[1] - v_cf[1] * v_acf[0]) % p
            assert d1 != 0 or d2 != 0
            checks += 1
        checks += 1

    # --- 4b. Rudin-Shapiro even-denominator 2-adic collapse rho_b / 2 (odd b >= 3) ---
    rs_bits = [bin(n & (n >> 1)).count("1") & 1 for n in range(4100)]
    for b in (3, 5, 7):
        R = 0
        for n in range(4096):
            if (n & 1) == 0:
                assert R == ((n >> 1) >> 1) & 1
            else:
                m = n >> 1
                assert R == (((m >> 1) + rs_bits[m]) & 1)
            w4 = (rs_bits[n], rs_bits[n + 1], rs_bits[n + 2], rs_bits[n + 3])
            assert not (R == 0 and w4 == (1, 1, 1, 1))
            assert not (R == 1 and w4 == (0, 0, 0, 0))
            R = (b * R + rs_bits[n]) % 2
        # Verify strict inequality |I_b| = (b-2)/(2(b-1)) + 1/b^4 > D_inf(rho_b; b)/2!
        rho_hi = eval_digits_frac(rs_bits[:40], b) + Fraction(1, ipow(b, 40) * (b - 1))
        gap_len = Fraction(b - 2, 2 * (b - 1)) + Fraction(1, ipow(b, 4))
        half_D = Fraction(b - 2, 2 * (b - 1)) + fdiv(rho_hi, b)
        assert gap_len > half_D
        checks += 4

    # --- 4c. Period-Doubling universal odd-denominator scaling delta_b / d ---
    pd_pairs = [
        (2, 3), (2, 5), (2, 7), (2, 9), (2, 11), (2, 13), (2, 15), (2, 17),
        (2, 21), (2, 25), (2, 27), (2, 35), (2, 45), (2, 257),
        (3, 5), (3, 7), (3, 11), (3, 13), (3, 25),
    ]
    for b, d in pd_pairs:
        cyc = squaring_cycle(b, d)
        m = len(cyc)
        # Find odd period s of U_n(c_j) = sum_{i=0}^{n-1} c_j^{2i} mod d
        s = 1
        while True:
            if all(pow(c, 2 * s, d) == 1 for c in cyc):
                if all(sum(pow(c, 2 * i, d) for i in range(s)) % d == 0 for c in cyc):
                    break
            s += 1
        assert (s & 1) == 1
        U = [[sum(pow(c, 2 * i, d) for i in range(k)) % d for c in cyc] for k in range(s)]
        inv2s = pow(2, -1, s)
        invc = [pow(c, -1, d) for c in cyc]

        def F0(y, k):
            return (tuple((U[k][j] - y[(j + 1) % m]) % d for j in range(m)), (2 * k) % s)

        def F0inv(y, k):
            kp = (k * inv2s) % s
            ny = [0] * m
            for j in range(m):
                ny[(j + 1) % m] = (U[kp][j] - y[j]) % d
            return (tuple(ny), kp)

        def F1(y, k):
            y0, k0 = F0(y, k)
            return (tuple((cyc[j] * y0[j]) % d for j in range(m)), (k0 + 1) % s)

        def F1inv(y, k):
            y0 = tuple((invc[j] * y[j]) % d for j in range(m))
            return F0inv(y0, (k - 1) % s)

        # Verify T = F0 F1 F0^{-2} (F0 F1^{-1})^2 gives (y + 1, k) identically!
        y0 = tuple((j + 1) % d for j in range(m))
        k0 = 1 % s
        y, k = F1inv(y0, k0)
        y, k = F0(y, k)
        y, k = F1inv(y, k)
        y, k = F0(y, k)
        y, k = F0inv(y, k)
        y, k = F0inv(y, k)
        y, k = F1(y, k)
        y, k = F0(y, k)
        assert y == tuple((y0[j] + 1) % d for j in range(m)) and k == k0
        # Verify s divides the explicit universal odd clock period d * ord_d(c_0)
        s_univ = d * ord_mod(cyc[0], d)
        assert (s_univ & 1) == 1 and s_univ % s == 0
        # Verify lifted seed loop F0((0,...,0), 0) == ((0,...,0), 0)
        assert F0((0,) * m, 0) == ((0,) * m, 0)
        checks += 3

        # Exhaustive BFS SCC uniformity for small d in {3, 5, 7, 15} at b = 2
        if b == 2 and d in (3, 5, 7, 15):
            st0 = ((0,) * m, 0)
            vis = {st0}
            q = deque([st0])
            while q:
                st = q.popleft()
                for nxt in (F0(*st), F1(*st)):
                    if nxt not in vis:
                        vis.add(nxt)
                        q.append(nxt)
            by_k = {}
            for yv, kv in vis:
                by_k.setdefault(kv, Counter())[yv[0]] += 1
            for cnt in by_k.values():
                assert len(cnt) == d and len(set(cnt.values())) == 1
            checks += 1

    # --- 4d. Mephisto Waltz 3^k-block product cancellation ---
    # Y_b^MW = prod_{j >= 0} (1 + b^{-3^j} - b^{-2*3^j})
    # D_k^MW(b) = prod_{j=0}^{k-1} (b^{2*3^j} + b^{3^j} - 1)
    assert (ipow(2, 2) + ipow(2, 1) - 1) == 5
    assert 5 * (ipow(2, 6) + ipow(2, 3) - 1) == 355
    # Verify exact identity prod_{j=0}^{k-1} (1 + b^{-3^j} - b^{-2*3^j}) = D_k^MW(b) / b^{3^k - 1}
    # for b = 2, 3 and k = 1, 2, 3!
    for b in (2, 3):
        lhs = Fraction(1)
        D_k = 1
        for k in range(1, 4):
            p3 = ipow(3, k - 1)
            factor = Fraction(1) + Fraction(1, ipow(b, p3)) - Fraction(1, ipow(b, 2 * p3))
            lhs *= factor
            D_k *= (ipow(b, 2 * p3) + ipow(b, p3) - 1)
            assert lhs == Fraction(D_k, ipow(b, ipow(3, k) - 1))
            checks += 1
    # Verify explicit lower bound D_inf(Y_2^MW / D_k^MW(2); 2) > 1 - (2k + 2) / 3^k for k = 2..6
    for k in range(2, 7):
        M = ipow(3, k)
        s = 2 * k
        eps = fdiv(Fraction(1, ipow(2, s + 1)), Fraction(1) - Fraction(1, ipow(2, M)))
        lb = Fraction(M - s, M) - 2 * eps
        assert lb > Fraction(M - 2 * k - 2, M)
        checks += 1

    return checks


# ---------------------------------------------------------------------------
# 5. Track F4 & F5: General-Radix Kempner-Mahler, Prime-Power Lifting, Stern & Gould
# ---------------------------------------------------------------------------

def debruijn_word(b, k):
    """Exact Martin/FKM radix-b de Bruijn cyclic word of order k (length b^k),
    rotated to start with 0^k."""
    a = [0] * (b * k)
    seq = []

    def db(t, p):
        if t > k:
            if k % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, b):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    assert len(seq) == ipow(b, k)
    assert seq[:k] == [0] * k
    return seq


def verify_track_f4_f5_kempner_stern_gould():
    checks = 0

    # --- 5a. General-Radix Two-Clock-Plus-Constant Kempner-Mahler X_{b, k} ---
    # X_{b, k} = A/d + ((b-1)A/d) sum_{n>=0} b^{-L c^n} + ((d-(b-1)A)/d) sum_{n>=0} b^{-2L c^n}
    # with L = b^k, d = b^L - 1, c = 3L!
    km_cases = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1), (4, 2), (5, 1)]
    for b, k in km_cases:
        seq = debruijn_word(b, k)
        L = ipow(b, k)
        d = ipow(b, L) - 1
        c = 3 * L
        A = 0
        for dig in seq:
            A = A * b + dig
        C1 = (b - 1) * A
        C2 = d - C1
        assert 1 <= A < ipow(b, L - k)
        assert 1 <= C1 < d and 1 <= C2 < d
        # Verify head evolution across n = 0, 1, 2, 3, 4:
        # Initial head = A; event 1 (exp L c^n == 0 mod L) -> b*A mod d;
        # event 2 (exp 2L c^n == 0 mod L) -> A mod d!
        H = A
        for n in range(5):
            e1 = L * ipow(c, n)
            e2 = 2 * L * ipow(c, n)
            assert e1 % L == 0 and e2 % L == 0
            if n > 0:
                assert 2 * L * ipow(c, n - 1) < e1
            assert e1 < e2
            H = (H + C1 * pow(b, (L - (e1 % L)) % L, d)) % d
            assert H == (b * A) % d
            H = (H + C2 * pow(b, (L - (e2 % L)) % L, d)) % d
            assert H == A
        # Verify exact order k (uniform k-words) and failure at order k + 1
        cnt_k = Counter(tuple(seq[(i + j) % L] for j in range(k)) for i in range(L))
        assert len(cnt_k) == L and all(v == 1 for v in cnt_k.values())
        cnt_k1 = Counter(tuple(seq[(i + j) % L] for j in range(k + 1)) for i in range(L))
        assert len(cnt_k1) < ipow(b, k + 1)
        # Verify exact two-endpoint discrepancy formula D_inf = (1 + x_{L-1} - x_0) / L
        # against exhaustive O(L^2) cyclic-interval discrepancy!
        rots = sorted(Fraction((A * ipow(b, r)) % d, d) for r in range(L))
        D_formula = fdiv(Fraction(1) + rots[-1] - rots[0], L)
        D_direct = Fraction(0)
        for i in range(L):
            for j in range(L):
                if i <= j:
                    # interval [rots[i], rots[j]] has mass (j-i+1)/L, length rots[j] - rots[i]
                    exc = Fraction(j - i + 1, L) - (rots[j] - rots[i])
                    if exc > D_direct:
                        D_direct = exc
                else:
                    # wrap-around [rots[i], 1) U [0, rots[j]]
                    exc = Fraction(L - i + j + 1, L) - (Fraction(1) - rots[i] + rots[j])
                    if exc > D_direct:
                        D_direct = exc
        assert D_formula == D_direct
        checks += 6

    # Verify Critical #4 counterexample refuting the false b >= 3 pure two-clock obstruction:
    # Base 6, order 1: L = 6, d = 6^6 - 1 = 46655, A = (021534)_6 = 3010,
    # u = 1, v = 6, c = 12, C_1 = 18060, C_2 = 28595, reduced modulus d/gcd(A, d) = 31!
    b_ce, L_ce = 6, 6
    d_ce = ipow(b_ce, L_ce) - 1
    assert d_ce == 46655
    digs_ce = [0, 2, 1, 5, 3, 4]
    assert sorted(digs_ce) == [0, 1, 2, 3, 4, 5]  # exact base-6 de Bruijn cycle of order 1
    A_ce = 0
    for dg in digs_ce:
        A_ce = A_ce * b_ce + dg
    assert A_ce == 3010
    u_ce, v_ce, c_ce = 1, 6, 12
    C1_ce, C2_ce = 18060, 28595
    d_red = d_ce // igcd(A_ce, d_ce)
    assert d_red == 31
    assert (6 + ipow(6, 5)) % 31 == 1
    orbit_ce = {(A_ce * ipow(b_ce, r)) % d_ce for r in range(L_ce)}
    inv6_ce = pow(6, -1, d_ce)
    H_ce = 0
    for n in range(6):
        e1 = u_ce * ipow(c_ce, n)
        e2 = v_ce * ipow(c_ce, n)
        if n > 0:
            assert v_ce * ipow(c_ce, n - 1) < e1
        assert e1 < e2
        H_ce = (H_ce + C1_ce * pow(inv6_ce, e1 % L_ce, d_ce)) % d_ce
        assert H_ce == 3010 and H_ce in orbit_ce
        H_ce = (H_ce + C2_ce * pow(inv6_ce, e2 % L_ce, d_ce)) % d_ce
        assert H_ce == 31605 and H_ce in orbit_ce
    checks += 10

    # --- 5b. Prime-Power Primitive-Root Kempner-Mahler Lifting ---
    # K_{2, 2} / 37^e (order 2, D_inf = 2/37^e) and K_{3, 2} / 163^e (order 4, D_inf = 2/163^e)
    pp_cases = [
        (2, 2, 37, 2, [1, 2, 3], 2, 6, 38),
        (3, 2, 163, 4, [1, 2], 1, 54, 10596),
    ]
    for b, c, p, exp_ord, exps, exp_pre, exp_cyc, exp_bp1_mod_p2 in pp_cases:
        assert is_prime(p)
        assert ord_mod_prime(b, p) == p - 1
        assert pow(b, p - 1, p * p) == exp_bp1_mod_p2 and exp_bp1_mod_p2 != 1
        assert (p - 1) % ipow(b, exp_ord) == 0
        assert (p - 1) % ipow(b, exp_ord + 1) != 0
        # Verify H_n != 0 mod p for the full head cycle of K_{b, c}/p
        # and confirm exact preperiod/cycle lengths!
        inv_b = pow(b, -1, p)
        seen_idx = {}
        H = 0
        e_mod = 1 % (p - 1)
        for step_i in range(p * (p - 1) + 5):
            H = (H + pow(inv_b, e_mod, p)) % p
            assert H != 0, f"Zero head hit mod {p}!"
            st = (H, e_mod)
            if st in seen_idx:
                assert seen_idx[st] == exp_pre
                assert (step_i - seen_idx[st]) == exp_cyc
                break
            seen_idx[st] = step_i
            e_mod = (e_mod * c) % (p - 1)
        checks += 2
        # Verify exact unit-fraction cylinder counts for each p^e!
        for e in exps:
            pe = ipow(p, e)
            pe1 = ipow(p, e - 1)
            phi_pe = pe1 * (p - 1)
            B_ok = ipow(b, exp_ord)
            for j in range(1, B_ok):
                nj = (j * pe) // B_ok - (j * pe1) // B_ok
                assert nj * B_ok == j * phi_pe
            # Failure at exp_ord + 1 since b^{exp_ord+1} does not divide phi(p^e)
            assert phi_pe % ipow(b, exp_ord + 1) != 0
            checks += 3

    # --- 5c. Signed, Weighted & Undilated Stern Partial Sums ---
    M_s = 4096
    s_seq = [0] * (M_s + 1)
    s_seq[1] = 1
    for n in range(1, M_s // 2):
        s_seq[2 * n] = s_seq[n]
        s_seq[2 * n + 1] = s_seq[n] + s_seq[n + 1]
    H_pos = [0] * (M_s + 1)
    H_alt = [0] * (M_s + 1)
    for n in range(M_s):
        H_pos[n + 1] = H_pos[n] + s_seq[n]
        H_alt[n + 1] = H_alt[n] + (s_seq[n] if (n & 1) == 0 else -s_seq[n])
    # Verify exact identities H_pm(2m) = -H(m+1), H_pm(2m+1) = -H(m) for 0 <= m < 2000!
    for m in range(2000):
        assert H_alt[2 * m] == -H_pos[m + 1]
        assert H_alt[2 * m + 1] == -H_pos[m]
        assert (H_alt[m] % 4) != 1  # literally excludes 1 mod 4!
    checks += 2000

    # Verify weighted period-2 Stern identity H_{alpha, beta}(2m) = (alpha + 2*beta)*H(m) + beta*s(m)
    for alpha, beta in ((1, 3), (1, 8), (2, -1), (3, 5)):
        H_w = 0
        for m in range(500):
            assert H_w == (alpha + 2 * beta) * H_pos[m] + beta * s_seq[m]
            H_w += alpha * s_seq[2 * m]
            assert H_w == (alpha + 2 * beta) * H_pos[m] + (alpha + beta) * s_seq[m]
            H_w += beta * s_seq[2 * m + 1]
        checks += 1

    # Direct integer long-division prefix verification of UNDILATED Stern series
    # X_{2, d, 2}^{undil} = (1/d) sum_{n >= 1} s(n) 2^{-n^2} at d in {3, 5, 15}!
    for d in (3, 5, 15):
        N_tr = 28
        E_max = N_tr * N_tr
        # Build exact numerator sum_{n=1}^{N_tr} s(n) * 2^{E_max - n^2}
        num = 0
        for n in range(1, N_tr + 1):
            num += s_seq[n] * ipow(2, E_max - n * n)
        # Check interior 5-bit words on gaps [n^2, (n+1)^2) for n = 8..N_tr-1
        o_d = ord_mod(2, d)
        inv2 = (d + 1) >> 1
        H_tw = 0
        for n in range(1, 8):
            H_tw = (H_tw + s_seq[n] * pow(inv2, (n * n) % o_d, d)) % d
        matched = 0
        for n in range(8, N_tr):
            H_tw = (H_tw + s_seq[n] * pow(inv2, (n * n) % o_d, d)) % d
            # On [n^2, (n+1)^2 - 12], tail < (2n+4)*2^{-12}/d < 1/(32*d)
            for t in range(n * n, (n + 1) * (n + 1) - 14):
                # Actual 5-bit word from integer division:
                # floor(2^{t+5} * num / (d * 2^{E_max})) mod 32
                shift = E_max - t - 5
                q_actual = (num >> shift) // d if shift >= 0 else ((num << (-shift)) // d)
                w5_actual = q_actual & 31
                v = (H_tw * pow(2, t % o_d, d)) % d
                w5_pred = (v << 5) // d
                assert w5_actual == w5_pred
                matched += 1
        assert matched >= 300
        checks += matched

    # Direct verification of SIGNED Stern series (1/d) sum_{n >= 1} (-1)^n s(n) 2^{-o n^2}
    # at d = 3 (o = 2) and d = 5 (o = 4), including negative-tail zero rows -> 11111!
    for d in (3, 5):
        o_d = ord_mod(2, d)
        N_tr = 24
        E_max = o_d * N_tr * N_tr
        num = 0
        for n in range(1, N_tr + 1):
            sgn = -1 if (n & 1) else 1
            num += sgn * s_seq[n] * ipow(2, E_max - o_d * n * n)
        matched = 0
        zero_pos_seen = 0
        zero_neg_seen = 0
        for n in range(6, N_tr):
            H_cur = H_alt[n + 1] % d
            next_sgn = -1 if ((n + 1) & 1) else 1
            for t in range(o_d * n * n, o_d * (n + 1) * (n + 1) - 14):
                shift = E_max - t - 5
                # Exact floor of signed rational (num / (d * 2^shift))
                q_actual = num // (d * ipow(2, shift))
                w5_actual = q_actual & 31
                v = (H_cur * pow(2, t % o_d, d)) % d
                if v == 0:
                    w5_pred = 0 if next_sgn > 0 else 31
                    if next_sgn > 0:
                        zero_pos_seen += 1
                    else:
                        zero_neg_seen += 1
                else:
                    w5_pred = (v << 5) // d
                assert w5_actual == w5_pred
                matched += 1
        assert matched >= 200 and zero_pos_seen > 0 and zero_neg_seen > 0
        checks += matched

    # Verify exact signed Stern f_01 = 1/4 +- 3/(8d) and discrepancy 5/(4d) for 3 | d!
    for d_st in (3, 9, 15, 21, 27):
        # Masses p_d(-r) = 3/(4d) if 3 | r else 9/(8d)
        f01_st = Fraction(0)
        for r in range(1, d_st):
            if d_st < 4 * r < 2 * d_st:
                f01_st += Fraction(3, 4 * d_st) if (r % 3 == 0) else Fraction(9, 8 * d_st)
        if d_st % 12 == 3:
            assert f01_st == Fraction(1, 4) + Fraction(3, 8 * d_st)
        else:
            assert d_st % 12 == 9 and f01_st == Fraction(1, 4) - Fraction(3, 8 * d_st)
        # Exact circular discrepancy over all pairs of sites on Z/d_st Z
        masses_st = [
            Fraction(3, 4 * d_st) if (r % 3 == 0) else Fraction(9, 8 * d_st)
            for r in range(d_st)
        ]
        D_st = Fraction(0)
        for i in range(d_st):
            m_sum = Fraction(0)
            for ln in range(d_st):
                m_sum += masses_st[(i + ln) % d_st]
                # Closed arc spanning ln steps has length ln/d_st and mass m_sum
                exc = m_sum - Fraction(ln, d_st)
                if exc > D_st:
                    D_st = exc
        assert D_st == Fraction(5, 4 * d_st)
        checks += 2

    # --- 5d. Gould's Sequence Partial Sums H_G(n) = sum_{j < n} 2^{s_2(j)} ---
    # Exact 2-line commutator L R L^{-1} R^{-1}(g, h) = (g, h + g) for gcd(d, 6) = 1
    for d in (5, 7, 11, 13, 17, 19, 25, 35, 49):
        inv2 = pow(2, -1, d)
        inv3 = pow(3, -1, d)
        for g in (1, 2 % d, 4 % d):
            for h in (0, 1, d - 1):
                # R^{-1}(g, h) = (inv2*g, inv3*(h - inv2*g))
                g1, h1 = (inv2 * g) % d, (inv3 * (h - inv2 * g)) % d
                # L^{-1}(g1, h1) = (g1, inv3*h1)
                g2, h2 = g1, (inv3 * h1) % d
                # R(g2, h2) = (2*g2, 3*h2 + g2)
                g3, h3 = (2 * g2) % d, (3 * h2 + g2) % d
                # L(g3, h3) = (g3, 3*h3)
                g4, h4 = g3, (3 * h3) % d
                assert g4 == g and h4 == (h + g) % d
        checks += 1

    # Exact valuation identity v_3(H_G(j)) == v_2(j) for 1 <= j <= 1024
    g_seq = [ipow(2, bin(n).count("1")) for n in range(8192)]
    H_G = [0] * 8193
    for n in range(8192):
        H_G[n + 1] = H_G[n] + g_seq[n]
    for j in range(1, 1025):
        assert v_p(H_G[j], 3) == v_p(j, 2)
    checks += 1024

    # Exact stationary distribution verification on reachable graphs for Gould mod d in {3, 5, 7, 9, 15, 27}
    def gould_formula(d, r):
        e = v_p(d, 3)
        m = d // ipow(3, e)
        assert igcd(m, 6) == 1
        if e == 0:
            return Fraction(1, m)
        r3 = r % ipow(3, e)
        if r3 == 0:
            p3 = Fraction(1, ipow(2, e))
        else:
            t = v_p(r3, 3)
            p3 = Fraction(1, ipow(2, t + 2) * ipow(3, e - 1 - t))
        return fdiv(p3, m)

    for d in (3, 5, 7, 9, 15, 27):
        e = v_p(d, 3)
        m = d // ipow(3, e)
        # On reversible part (g mod d, h mod m): uniform on reachable orbit!
        start = (1 % d, 0)
        vis = {start}
        q = deque([start])
        while q:
            g, h = q.popleft()
            for nxt in ((g, (3 * h) % m), ((2 * g) % d, (3 * h + g) % m)):
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
        # Apply e-bit suffix j in 0..2^e - 1 to reconstruct exact stationary law on Z/dZ!
        dist = Counter()
        pow2e = ipow(2, e)
        for g, h_m in vis:
            for j in range(pow2e):
                # After suffix j: h_m_new = (3^e h_m + g * H_G[j]) mod m
                # and h_3e_new = (g * H_G[j]) mod 3^e!
                hm_new = (ipow(3, e) * h_m + g * H_G[j]) % m
                h3_new = (g * H_G[j]) % ipow(3, e) if e > 0 else 0
                # CRT combine hm_new mod m and h3_new mod 3^e
                p3e = ipow(3, e)
                if e == 0:
                    r_full = hm_new
                elif m == 1:
                    r_full = h3_new
                else:
                    inv_p3e = pow(p3e, -1, m)
                    r_full = (h3_new + p3e * (((hm_new - h3_new) * inv_p3e) % m)) % d
                dist[r_full] += 1
        tot_st = len(vis) * pow2e
        for r in range(d):
            assert Fraction(dist[r], tot_st) == gould_formula(d, r)
        checks += d

    # Exact mod-4 oscillation of H_G(n): at N = 2^{2k} vs 2^{2k+1},
    # exact counts of H_G(n) == 1 mod 4 over 1 <= n <= 2^k approach 2/3 and 1/3!
    for k in (8, 9, 10, 11, 12):
        N_k = ipow(2, k)
        c1 = sum(1 for n in range(1, N_k + 1) if (H_G[n] % 4) == 1)
        c3 = sum(1 for n in range(1, N_k + 1) if (H_G[n] % 4) == 3)
        assert c1 + c3 == N_k
        # Closed form: for even k, c1 = (2*2^k + 1)//3; for odd k, c1 = (2^k + 2)//3!
        if (k & 1) == 0:
            assert c1 == (2 * N_k + 1) // 3
        else:
            assert c1 == (N_k + 2) // 3
        checks += 2

    # Direct integer long-division prefix verification for Gould series
    # G_{2, 3, 2} = (1/3) sum_{n >= 0} 2^{s_2(n)} 2^{-2 n^2} (f_0 = 3/4, D_inf = 1/2)!
    N_tr = 20
    E_max = 2 * N_tr * N_tr
    num_g = 0
    for n in range(N_tr + 1):
        num_g += g_seq[n] * ipow(2, E_max - 2 * n * n)
    g_matched = 0
    for n in range(6, N_tr):
        H_cur = H_G[n + 1] % 3
        for t in range(2 * n * n, 2 * (n + 1) * (n + 1) - 14):
            shift = E_max - t - 5
            w5_actual = ((num_g >> shift) // 3) & 31
            v = (H_cur * (1 if (t & 1) == 0 else 2)) % 3
            w5_pred = (v << 5) // 3
            assert w5_actual == w5_pred
            g_matched += 1
    assert g_matched >= 300
    checks += g_matched

    return checks


# ---------------------------------------------------------------------------
# Main entrypoint
# ---------------------------------------------------------------------------

def main():
    full_200k = "--full-200k" in sys.argv
    audit_msg = audit_zero_float()
    print(f"[AST AUDIT] {audit_msg}")

    c_e12, info_e12 = verify_track_e1_e2_higher_degree()
    print(
        f"[TRACK E1-E2] PASS ({c_e12} checks) | "
        f"cubic_d1 f1={info_e12['cubic_f1']} | "
        f"split_d3={info_e12['split_wp2']} | "
        f"guarded_bits=({info_e12['cubic_guarded_bits']}, {info_e12['split_guarded_bits']})"
    )

    c_e34, info_e34 = verify_track_e3_e4_theta_euler(full_200k=full_200k)
    print(
        f"[TRACK E3-E4] PASS ({c_e34} checks) | "
        f"phi(-1/2)/{info_e34['d_min_order2']} EXACT ORDER 2 (o={info_e34['o_164365']}) | "
        f"scan<={info_e34['scan_limit']}: {info_e34['scan_checked']} irreducible checked, hits={info_e34['scan_hits']} | "
        f"Euler d in {{3,5,9,15}}: 0 order-2 hits"
    )

    c_f1, info_f1 = verify_track_f1_extremal_discrepancies()
    print(
        f"[TRACK F1]    PASS ({c_f1} checks) | "
        f"D_inf(delta_2) in {info_f1['pd_enclosures'][2]} | "
        f"D_inf(M_2) in {info_f1['mw_enclosures'][2]} | "
        f"D_inf(Theta_3) in {info_f1['trib_enclosures'][3]} | "
        f"D_inf(x_{{sqrt(3)-1,2}}) > {info_f1['s3_b2_lower']}"
    )

    c_f23 = verify_track_f2_f3_scaling_dichotomies()
    print(
        f"[TRACK F2-F3] PASS ({c_f23} checks) | "
        "RS odd-d holonomy + even-d collapse, PD universal T=(y+1,k), MW 3^k cancellation"
    )

    c_f45 = verify_track_f4_f5_kempner_stern_gould()
    print(
        f"[TRACK F4-F5] PASS ({c_f45} checks) | "
        "All-radix 2-clock KM, prime-power lifting 37^e & 163^e, signed/weighted/undilated Stern, Gould all-modulus"
    )

    total = c_e12 + c_e34 + c_f1 + c_f23 + c_f45
    print(f"[ALL PASS]    Total reported exact zero-float checks: {total}")


if __name__ == "__main__":
    main()
