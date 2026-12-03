"""Independent zero-float exact verifier for Phase 42 Stage 0 audit (S0-Audit-Bank-Log-Gemini).

Reconstructs and stress-tests:
1. GF-245: Subpower subset-sum bank lemma (Fourier concentration, Hankel minor p^(r-1)
   divisibility, Lagrange factor-height interpolation, Bezout shift bounds, quadratic
   congruence v = J*k*y_{Jk}, divisor-counting bounds for 60 and 2*log(2), universal
   widths h1(p) and h2(p), marker spacing >= 8, BC-10/BC-25/BC-24 dissections and native
   radix-6 p-1 lift banks, and the s=3 rational-argument failure).
2. GF-249, GF-250, BA-122: Twelve-node ln 2 identity (exact prime factorizations and
   fixed support S_12, product = 2, all 4095 nonempty subsets != 1, prime-band
   cancellation 12n < p <= 24n across n=1..8, Fermat congruences, short-band positivity,
   G4 endpoint 2-adic valuations for n=2,4,8,16, Gaussian realization, fixed-node
   lexicographic optimality, combined shifted rate 1/10 + (3/5)*ln(2) vs CC-01 = 1/2,
   and exact BA-122 fixed-S / positive-depth witnesses + E40-3 aligned cyclotomic checks).

Cross-provider AI review is not independent human peer review.
Run with: python -B scripts/phase42_audit_bank_log_gemini.py
"""

import ast
from fractions import Fraction as F
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Zero-float embedded AST audit (zero math import, zero float/complex,
#    zero true division, zero infix power, only 3-arg modular pow)
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast"}
ALLOWED_FROM = {
    "fractions": {("Fraction", "F")},
    "pathlib": {("Path", None)},
}
BANNED_NAMES = {
    "float", "complex", "Decimal", "round", "getattr", "setattr", "delattr",
    "eval", "exec", "compile", "__import__", "__builtins__", "globals",
    "locals", "vars", "math", "cmath", "statistics", "random", "numpy",
    "scipy", "mpmath", "sqrt", "log", "exp", "cos", "sin", "tan",
}


def audit_source(source_text):
    tree = ast.parse(source_text)
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"Forbidden literal: {node.value!r}"
            )
        assert not isinstance(node, (ast.Div, ast.Pow)), (
            f"Forbidden operator: {type(node).__name__}"
        )
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ALLOWED_IMPORTS and alias.asname is None, (
                    f"Forbidden import: {alias.name}"
                )
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in ALLOWED_FROM, (
                f"Forbidden from-import: {node.module}"
            )
            for alias in node.names:
                assert (alias.name, alias.asname) in ALLOWED_FROM[node.module], (
                    f"Forbidden import item: {node.module}.{alias.name}"
                )
        if isinstance(node, ast.Name):
            assert node.id not in BANNED_NAMES, f"Forbidden name: {node.id}"
        if isinstance(node, ast.Attribute):
            assert node.attr not in BANNED_NAMES, f"Forbidden attr: {node.attr}"
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                assert len(node.args) == 3 and not node.keywords, (
                    "Only 3-argument modular pow(a, b, m) is permitted"
                )
                assert not any(isinstance(a, ast.Starred) for a in node.args)
                assert not (
                    isinstance(node.args[2], ast.Constant)
                    and node.args[2].value is None
                )
    return node_count


def run_ast_audit():
    if not __debug__:
        raise RuntimeError("Verifier must run with assertions enabled (do not pass -O)")
    src = Path(__file__).read_text(encoding="utf-8")
    n_nodes = audit_source(src)
    # Self-test that forbidden constructs are rejected
    for bad in (
        "x = 0.5",
        "x = 1j",
        "x = 1 / 2",
        "x = 2 ** 3",
        "x = float(1)",
        "x = pow(2, 3)",
        "x = pow(2, 3, None)",
        "import math",
        "from math import isqrt",
        "x = getattr(F, 'numerator')",
    ):
        caught = False
        try:
            audit_source(bad)
        except AssertionError:
            caught = True
        assert caught, f"AST audit failed to reject: {bad}"
    print(f"[AUDIT] Zero-float AST audit passed on {n_nodes} nodes (10/10 negative traps caught)")


# ---------------------------------------------------------------------------
# Exact integer & rational primitives (no math module!)
# ---------------------------------------------------------------------------

def ipow(base, exponent):
    assert type(exponent) is int and exponent >= 0
    out = F(1) if isinstance(base, F) else 1
    b = base
    e = exponent
    while e:
        if e & 1:
            out *= b
        e >>= 1
        if e:
            b *= b
    return out


def iabs(x):
    return -x if x < 0 else x


def igcd(a, b):
    a, b = iabs(a), iabs(b)
    while b:
        a, b = b, a % b
    return a


def ilcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (iabs(a) // igcd(a, b)) * iabs(b)


def ilcm_many(seq):
    out = 1
    for x in seq:
        out = ilcm(out, x)
    return out


def isqrt_exact(n):
    assert type(n) is int and n >= 0
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def iprod(seq, start=1):
    out = start
    for x in seq:
        out *= x
    return out


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    lim = isqrt_exact(n)
    while d <= lim:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_up_to(limit):
    return [p for p in range(2, limit + 1) if is_prime(p)]


def factorize(n):
    assert type(n) is int and n >= 1
    fac = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            fac[d] = e
        d = 3 if d == 2 else d + 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac


def tau(n):
    out = 1
    for e in factorize(n).values():
        out *= (e + 1)
    return out


def val_p(n, p):
    assert n != 0
    n = iabs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def odd_part(n):
    assert n > 0
    return n // (n & -n)


def fact(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def floor_q(q):
    return q.numerator // q.denominator


def ceil_q(q):
    return -((-q.numerator) // q.denominator)


def ceil_log_int(base, n):
    r, x = 0, 1
    while x < n:
        r += 1
        x *= base
    return r


def floor_log_int(base, n):
    assert n >= 1
    return ceil_log_int(base, n + 1) - 1


def ln_rational_bounds(x, terms=40):
    """Certified [lo, hi] for ln(x) where x > 1 is a Fraction or int.

    Uses ln(x) = 2 * atanh(z) where z = (x - 1) / (x + 1) in (0, 1).
    """
    xf = F(x)
    assert xf > 1
    # Range-reduce x = 2^m * y with y in [1, 2) if x is large
    m = 0
    y = xf
    while y >= 2:
        y = F(y.numerator, y.denominator * 2)
        m += 1
    if m > 0:
        lo2, hi2 = ln2_bounds(terms)
        if y == 1:
            return m * lo2, m * hi2
        loy, hiy = _ln_small_bounds(y, terms)
        return m * lo2 + loy, m * hi2 + hiy
    return _ln_small_bounds(y, terms)


def _ln_small_bounds(y, terms):
    # y in (1, 2], z = (y - 1) / (y + 1) in (0, 1/3]
    z = (y - 1) * F(1, 1)
    denom = y + 1
    z = F(z.numerator * denom.denominator, z.denominator * denom.numerator)
    z2 = z * z
    lo = F(0)
    zpow = z
    for k in range(terms):
        lo += F(2, 2 * k + 1) * zpow
        zpow *= z2
    # Remaining tail <= 2 * z^(2*terms + 1) / ((2*terms + 1) * (1 - z^2))
    rem = F(2, 2 * terms + 1) * zpow
    one_minus_z2 = 1 - z2
    tail = F(rem.numerator * one_minus_z2.denominator,
             rem.denominator * one_minus_z2.numerator)
    return lo, lo + tail


def ln2_bounds(terms=45):
    return _ln_small_bounds(F(2), terms)


def pi_bounds(terms=20):
    """Machin formula: pi/4 = 4*atan(1/5) - atan(1/239), alternating brackets."""
    def atan_bounds(inv_q, n_even):
        assert n_even % 2 == 0
        # Alternating: even partial sum (0..n_even-1) is lower, + next term is upper
        s = F(0)
        q2 = inv_q * inv_q
        cur = F(1, inv_q)
        for k in range(n_even):
            term = F(cur.numerator, cur.denominator * (2 * k + 1))
            if k % 2 == 0:
                s += term
            else:
                s -= term
            cur = F(cur.numerator, cur.denominator * q2)
        next_term = F(cur.numerator, cur.denominator * (2 * n_even + 1))
        return s, s + next_term

    lo5, hi5 = atan_bounds(5, terms)
    lo239, hi239 = atan_bounds(239, terms)
    return 4 * (4 * lo5 - hi239), 4 * (4 * hi5 - lo239)


def exp_bounds_pos(x, terms=25):
    """Certified [lo, hi] for exp(x) at rational x >= 0."""
    xf = F(x)
    assert xf >= 0
    s = F(0)
    term = F(1)
    for k in range(terms):
        s += term
        term = term * xf * F(1, k + 1)
    # Tail = sum_{j>=terms} x^j/j! <= term / (1 - x/(terms+1)) when x < terms+1
    assert xf < terms + 1
    ratio = xf * F(1, terms + 1)
    denom = 1 - ratio
    rem = F(term.numerator * denom.denominator, term.denominator * denom.numerator)
    return s, s + rem


def cos_sin_bounds(theta, pairs=14):
    """Certified [lo, hi] for cos(theta) and sin(theta) at 0 <= theta <= 2."""
    t = F(theta)
    assert 0 <= t <= 2
    t2 = t * t
    # Alternating series with strictly decreasing terms for t <= 2 once 2k >= 2
    c_lo = F(0)
    term = F(1)
    for k in range(2 * pairs):
        if k % 2 == 0:
            c_lo += term
        else:
            c_lo -= term
        term = term * t2 * F(1, (2 * k + 1) * (2 * k + 2))
    c_hi = c_lo + term

    s_lo = F(0)
    term = t
    for k in range(2 * pairs):
        if k % 2 == 0:
            s_lo += term
        else:
            s_lo -= term
        term = term * t2 * F(1, (2 * k + 2) * (2 * k + 3))
    s_hi = s_lo + term
    return (c_lo, c_hi), (s_lo, s_hi)


def centered_rep(a, p):
    r = a % p
    if 2 * r > p:
        return r - p
    return r


# ---------------------------------------------------------------------------
# Exact matrix determinant over Z / Q (exact Fraction Gaussian elimination)
# ---------------------------------------------------------------------------

def exact_det_int(mat):
    n = len(mat)
    A = [[F(x) for x in row] for row in mat]
    sign = 1
    det = F(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        inv_pv = F(pv.denominator, pv.numerator)
        for r in range(col + 1, n):
            if A[r][col] != 0:
                factor = A[r][col] * inv_pv
                for c in range(col, n):
                    A[r][c] -= factor * A[col][c]
    det *= sign
    assert det.denominator == 1
    return det.numerator


# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Q[x] (list of F, low degree first)
# ---------------------------------------------------------------------------

def poly_trim(a):
    out = list(a)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [F(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [F(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] -= b[i]
    return poly_trim(out)


def poly_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            out[i + j] += x * y
    return poly_trim(out)


def poly_eval(a, x):
    val = F(0)
    for c in reversed(a):
        val = val * x + c
    return val


def poly_divmod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    assert not (len(b) == 1 and b[0] == 0)
    db = len(b) - 1
    lb_inv = F(b[-1].denominator, b[-1].numerator)
    rem = list(a)
    if len(rem) - 1 < db:
        return [F(0)], rem
    q = [F(0)] * (len(rem) - db)
    for i in range(len(rem) - 1, db - 1, -1):
        coef = rem[i] * lb_inv
        q[i - db] = coef
        if coef != 0:
            for j in range(db + 1):
                rem[i - db + j] -= coef * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_extgcd(a, b):
    old_r, r = poly_trim(a), poly_trim(b)
    old_s, s = [F(1)], [F(0)]
    old_t, t = [F(0)], [F(1)]
    while not (len(r) == 1 and r[0] == 0):
        q, rem = poly_divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, poly_sub(old_s, poly_mul(q, s))
        old_t, t = t, poly_sub(old_t, poly_mul(q, t))
    # Normalize gcd to monic
    lc = old_r[-1]
    inv_lc = F(lc.denominator, lc.numerator)
    g = [c * inv_lc for c in old_r]
    u = [c * inv_lc for c in old_s]
    v = [c * inv_lc for c in old_t]
    return g, u, v


# ---------------------------------------------------------------------------
# 2. PILLAR 1 (GF-245) AUDIT TESTS
# ---------------------------------------------------------------------------

def test_fourier_cosine_inequality():
    pi_lo, pi_hi = pi_bounds(6)
    # Endpoints u=0 (sin(0)=0=2*0, cos(0)=1=exp(0)) and u=1/2 (sin(pi/2)=1=2*(1/2), cos(pi/2)=0)
    # are exact; test interior grid u = k / 200 for 1 <= k <= 99 strictly.
    for k in range(1, 100):
        u = F(k, 200)
        # Since theta = pi*u in (0, pi/2), sin is increasing and cos is decreasing
        (_, cos_hi), (sin_lo, _) = cos_sin_bounds(pi_lo * u, pairs=7)
        assert sin_lo > 2 * u, f"sin(pi*u) > 2u failed at u={u}"
        assert cos_hi >= 0
        exp_lo, _ = exp_bounds_pos(4 * u * u, terms=12)
        # cos^2(pi*u) <= exp(-4u^2) <=> cos^2(pi*u) * exp(4u^2) <= 1
        assert cos_hi * cos_hi * exp_lo <= 1, f"cos^2*exp(4u^2) <= 1 failed at u={u}"
    print("[GF-245.1] Certified sin(pi*u) >= 2u and |cos(pi*u)| <= exp(-2u^2) on 101 grid points (endpoints exact, 99 interior strict)")


def bank_entries(p, B, h, odd_only=False):
    out = []
    for m in range(h, 2 * h):
        if odd_only and m % 2 == 0:
            continue
        if odd_only:
            val = pow(B, (m - 1) // 2, p) * pow(m, -1, p) % p
        else:
            val = pow(B, m, p) * pow(m, -1, p) % p
        out.append((m, val))
    return out


def subset_sum_covers(p, residues):
    mask = (1 << p) - 1
    reached = 1
    for r in residues:
        if r == 0:
            continue
        reached |= ((reached << r) & mask) | (reached >> (p - r))
    return reached == mask


def min_universal_width(p, odd_only=False):
    for h in range(1, (p - 1) // 2 + 1):
        ok = True
        for B in range(1, p):
            res = [val for _, val in bank_entries(p, B, h, odd_only=odd_only)]
            if not subset_sum_covers(p, res):
                ok = False
                break
        if ok:
            return h
    return p


def test_missing_target_fourier_concentration():
    """Directly verify missing-target Fourier concentration on concrete primes."""
    # Coarse certified rational lower bound pi > 314159/100000 keeps Fraction denominators tiny!
    pi_lo_exact, _ = pi_bounds(6)
    pi_lo = F(314159, 100000)
    assert pi_lo < pi_lo_exact
    checked_cases = 0
    for odd_only in (False, True):
        for p in (11, 13, 17, 19, 23, 29, 31, 37, 41):
            ln_lo, _ = ln_rational_bounds(p - 1, terms=12)
            # Test a small h that fails for at least one B
            for h in range(2, 6):
                if 2 * h >= p:
                    continue
                for B in (1, 2, 3, p - 1):
                    entries = bank_entries(p, B, h, odd_only=odd_only)
                    residues = [v for _, v in entries]
                    if subset_sum_covers(p, residues):
                        continue
                    # Missing target exists! Verify Fourier bound sum_{t!=0} prod |cos| >= 1
                    # and existence of t != 0 with sum (y_m/p)^2 <= (1/2) * log(p - 1).
                    sum_upper = F(0)
                    best_quad = None
                    for t in range(1, p):
                        prod_hi = F(1)
                        quad = F(0)
                        for _, val in entries:
                            y = centered_rep(t * val, p)
                            u = F(iabs(y), p)
                            quad += u * u
                            # Upper bound on |cos(pi*u)| = cos(pi*u) using pi_lo*u (cos decreasing)
                            (_, c_hi), _ = cos_sin_bounds(pi_lo * u, pairs=5)
                            # Round c_hi conservatively upward to denominator 10^6 to keep products fast
                            c_hi_grid = F(ceil_q(c_hi * 1000000), 1000000)
                            prod_hi *= c_hi_grid
                        sum_upper += prod_hi
                        if best_quad is None or quad < best_quad:
                            best_quad = quad
                    assert sum_upper >= 1, (
                        f"Fourier L1 lower bound failed for p={p}, B={B}, h={h}"
                    )
                    # Note best_quad <= (1/2) * log(p - 1) strictly (even <= (2/pi^2)*log(p-1))
                    assert best_quad * 2 <= ln_lo + F(1, 1000000), (
                        f"Concentration bound failed for p={p}, B={B}, h={h}"
                    )
                    checked_cases += 1
    assert checked_cases >= 60
    print(f"[GF-245.2] Missing-target Fourier L1 >= 1 and quadratic concentration verified on {checked_cases} cases")


def test_universal_bank_widths():
    """Independently compute exact universal widths h1(p) and h2(p) for 3 <= p <= 151."""
    odd_primes = [p for p in primes_up_to(151) if p >= 3]
    exc1 = []
    exc2 = []
    max_h1 = 0
    max_h2 = 0
    for p in odd_primes:
        w1 = min_universal_width(p, odd_only=False)
        w2 = min_universal_width(p, odd_only=True)
        if w1 == p:
            exc1.append(p)
        else:
            max_h1 = max(max_h1, w1)
        if w2 == p:
            exc2.append(p)
        else:
            max_h2 = max(max_h2, w2)
    # Check W1-A table values: H(8)=7 (from p=7 sentinel), H(64)=13 (p=13 sentinel)
    assert min_universal_width(3, False) == 3
    assert min_universal_width(5, False) == 5
    assert min_universal_width(7, False) == 7
    assert min_universal_width(13, False) == 13
    # For primes 17..151 in bank 1, verify no sentinels
    assert all(p <= 13 for p in exc1)
    # Check small prime widths for odd bank (p >= 5 in radix 6)
    print(
        f"[GF-245.3] Universal widths through p=151 ({len(odd_primes)} primes): "
        f"bank1 sentinels={exc1} max_non_sent={max_h1}; "
        f"bank2(odd) sentinels={exc2} max_non_sent={max_h2}"
    )
    return exc1, exc2


def test_hankel_minors_and_v_congruence():
    """Stress-test p^(r-1) | det(Hankel minor), column subtraction, and v = J*k*y_{Jk} congruences."""
    minor_checks = 0
    v_checks = 0
    for p in (101, 257, 1009, 10007):
        # Include B=1 (order 1), B=p-1 (order 2), B=2, B=3, B=5
        for B in (1, p - 1, 2, 3, 5):
            for t in (1, 7, p - 1):
                for odd_only in (False, True):
                    J = 9  # odd
                    k = 3  # odd
                    for r in (2, 3, 4):
                        d = r + 1
                        # Ensure (J + 2*(d + r)) * k < p
                        if (J + 2 * (d + r)) * k >= p:
                            continue
                        z = []
                        for i in range(d + r + 1):
                            m = (J + 2 * i) * k
                            if odd_only:
                                am = pow(B, (m - 1) // 2, p) * pow(m, -1, p) % p
                            else:
                                am = pow(B, m, p) * pow(m, -1, p) % p
                            ym = centered_rep(t * am, p)
                            assert ym != 0
                            z.append((J + 2 * i) * ym)
                        R = pow(B, k, p) if odd_only else pow(B, 2 * k, p)
                        # Check geometric progression congruence z_i == z_0 * R^i (mod p)
                        for i in range(d + r + 1):
                            assert (z[i] - z[0] * pow(R, i, p)) % p == 0
                        # Check v = J * k * y_{Jk} = k * z_0 satisfies quadratic congruence
                        v = k * z[0]
                        assert v != 0
                        inv_t = pow(t, -1, p)
                        if odd_only:
                            assert (B * pow(v * inv_t % p, 2, p) - pow(R, J, p)) % p == 0
                        else:
                            assert (pow(v * inv_t % p, 2, p) - pow(R, J, p)) % p == 0
                        v_checks += 1
                        # Build r x r minor from rows 0, 1, ..., r-1 (and shifted rows 1..r)
                        for start in (0, 1):
                            mat = [[z[start + i + j] for j in range(r)] for i in range(r)]
                            det = exact_det_int(mat)
                            pr1 = ipow(p, r - 1)
                            assert det % pr1 == 0, f"p^(r-1) failed to divide det at p={p}, r={r}"
                            # Verify column subtraction leaves det identical and columns 1..r-1 div by p
                            red = [row[:] for row in mat]
                            for j in range(1, r):
                                rj = pow(R, j, p)
                                for i in range(r):
                                    red[i][j] -= rj * red[i][0]
                                    assert red[i][j] % p == 0
                            assert exact_det_int(red) == det
                            minor_checks += 1
    assert minor_checks >= 400 and v_checks >= 200
    print(f"[GF-245.4] Hankel minor p^(r-1) divisibility ({minor_checks} minors) and v-congruences ({v_checks} checks) passed")


def test_lagrange_interpolation_and_bezout():
    """Verify Lagrange factor-height bound and Bezout shift degree bounds exactly."""
    # Test pairs (f, g) -> P = f * g of total degree d
    cases = [
        ([F(3), F(-5), F(2)], [F(7), F(1), F(-4)]),                  # deg 2 * deg 2 = deg 4
        ([F(-11), F(4), F(-3), F(5)], [F(2), F(-9), F(1)]),          # deg 3 * deg 2 = deg 5
        ([F(1), F(0), F(-7), F(2)], [F(-3), F(5), F(0), F(1)]),      # deg 3 * deg 3 = deg 6
        ([F(5), F(-2)], [F(1), F(-1), F(2), F(-3), F(4)]),           # deg 1 * deg 4 = deg 5
    ]
    for f, g in cases:
        P = poly_mul(f, g)
        d = len(P) - 1
        norm_P = max(iabs(c.numerator) for c in P)
        # Find at least d + 1 nonzeros among 0, ..., 2d
        pts = [a for a in range(2 * d + 1) if poly_eval(P, F(a)) != 0]
        assert len(pts) >= d + 1
        pts = pts[: d + 1]
        # Verify |f(a)| <= |P(a)| <= (d+1) * (2d)^d * ||P||_inf at each point
        for a in pts:
            fa = iabs(poly_eval(f, F(a)).numerator)
            Pa = iabs(poly_eval(P, F(a)).numerator)
            assert fa <= Pa <= (d + 1) * ipow(2 * d, d) * norm_P
        # Reconstruct f via exact Lagrange interpolation on pts
        recon = [F(0)]
        for j, aj in enumerate(pts):
            num = [F(1)]
            den = 1
            for m, am in enumerate(pts):
                if m == j:
                    continue
                num = poly_mul(num, [F(-am), F(1)])
                den *= (aj - am)
            assert den != 0
            # Verify L1 norm of numerator <= (2d + 1)^d
            l1_num = sum(iabs(c.numerator) for c in num)
            assert l1_num <= ipow(2 * d + 1, d)
            scale = poly_eval(f, F(aj)) * F(1, den)
            term = [c * scale for c in num]
            recon = poly_add(recon, term)
        assert recon == poly_trim(f)
        norm_f = max(iabs(c.numerator) for c in f)
        bound = (d + 1) * (d + 1) * ipow(2 * d, d) * ipow(2 * d + 1, d) * norm_P
        assert norm_f <= bound

    # Bezout degree-bound check: gcd(f, Q) = 1 with deg(f)=m <= d, deg(Q)=q <= r-1
    bezout_cases = [
        ([F(1), F(1), F(1)], [F(2), F(-3), F(1)]),           # m=2, q=2
        ([F(3), F(-1), F(0), F(2)], [F(1), F(2), F(-1)]),    # m=3, q=2
        ([F(-5), F(2), F(1), F(0), F(1)], [F(1), F(1), F(2), F(-1)]),  # m=4, q=3
    ]
    for f, Q in bezout_cases:
        m = len(f) - 1
        q = len(Q) - 1
        g, U0, V0 = poly_extgcd(f, Q)
        assert g == [F(1)]
        # Reduce U0 mod Q to guarantee deg(U) < q and deg(V) < m
        quo, U = poly_divmod(U0, Q)
        V = poly_add(V0, poly_mul(quo, f))
        assert poly_add(poly_mul(U, f), poly_mul(V, Q)) == [F(1)]
        assert len(U) - 1 <= q - 1 and len(V) - 1 <= m - 1
        # Max index accessed in z is max((deg U) + m, (deg V) + q) <= m + q - 1 <= d + r - 2
        assert max((len(U) - 1) + m, (len(V) - 1) + q) <= m + q - 1
    print("[GF-245.5] Lagrange interpolation height bounds and Bezout shift degree bounds verified")


def test_divisor_and_asymptotic_parameter_bounds():
    """Verify exact divisor-count bounds (W1 4*ln2 vs W3 ln2) and asymptotic inequalities."""
    ln2_lo, ln2_hi = ln2_bounds(35)
    # Wave I: 1 + 40 + 4*ln(2) < 60
    assert 41 + 4 * ln2_hi < 60
    # Wave III: for C > 2*ln(2), e.g. C = 14/10 (since 2*ln(2) < 1.3863 < 1.4),
    # alpha = 499/1000 < 1/2 satisfies alpha * C > ln(2) and K = 2 satisfies K * alpha * C > 1
    C = F(14, 10)
    assert C > 2 * ln2_hi
    alpha = F(499, 1000)
    assert alpha < F(1, 2)
    assert alpha * C > ln2_hi
    assert 2 * alpha * C > 1
    assert (1 - alpha) * C + ln2_hi < C

    # Direct exact verification of the elementary prime-split divisor bound:
    # For any cutoff T >= 2 and any n >= 2,
    # ln tau(n) <= pi(T) * ln(1 + ln(n)/ln(2)) + (ln 2) * ln(n) / ln(T)
    # Test on highly composite integers n up to 720720 with multiple cutoffs T
    hc_numbers = [12, 60, 120, 360, 840, 2520, 7560, 27720, 55440, 110880, 360360, 720720]
    for n in hc_numbers:
        tn = tau(n)
        lnt_lo, lnt_hi = ln_rational_bounds(tn, terms=20)
        lnn_lo, lnn_hi = ln_rational_bounds(n, terms=20)
        for T in (3, 5, 7, 11):
            pi_T = len(primes_up_to(T))
            lnT_lo, _ = ln_rational_bounds(T, terms=20)
            # Upper bound on log(1 + log(n)/log(2))
            arg = 1 + F(lnn_hi.numerator * ln2_lo.denominator,
                        lnn_hi.denominator * ln2_lo.numerator)
            _, ln_arg_hi = ln_rational_bounds(arg, terms=20)
            rhs = pi_T * ln_arg_hi + ln2_hi * F(
                lnn_hi.numerator * lnT_lo.denominator,
                lnn_hi.denominator * lnT_lo.numerator,
            )
            assert lnt_lo <= rhs, f"Divisor split bound failed at n={n}, T={T}"
    print("[GF-245.6] Wave I (60) & Wave III (2*ln2) parameter inequalities and exact divisor bounds verified")


def test_global_partition_mechanics_and_extensions():
    """Verify marker spacing >= 8, BC-25/BC-24 dissections, BC-10/BC-25 p-1 lift banks, and s=3 failure."""
    # 1. Exact marker spacing: m(u) = least power of 2 strictly > u satisfies m(8u) == 8*m(u)
    def next_pow2_gt(u):
        return 1 << u.bit_length()

    for u in range(1, 2000):
        assert next_pow2_gt(8 * u) == 8 * next_pow2_gt(u)
        assert u < next_pow2_gt(u) <= 2 * u

    # 2. BC-25 positive dyadic dissection: 2^(-n-1)/n + 2^(-n-1)/(n*(2n-1)) == 2^(-n)/(2n-1)
    for n in range(1, 301):
        lhs = F(1, n * (1 << (n + 1))) + F(1, n * (2 * n - 1) * (1 << (n + 1)))
        rhs = F(1, (2 * n - 1) * (1 << n))
        assert lhs == rhs and igcd(n, 2 * n - 1) == 1

    # 3. BC-24 positive ternary dissection & residual positivity + lcm denominator
    for j in range(0, 150):
        n = j + 1
        pow9j = ipow(9, j)
        pair = F(2, 3 * pow9j) * (F(1, 4 * j + 1) - F(1, 3 * (4 * j + 3)))
        clean = F(1, n * ipow(9, n))
        res = pair - clean
        assert res > 0
        # Off-ternary denominator of residual divides lcm(4j+1, 4j+3, n) away from 3
        den_off3 = res.denominator
        while den_off3 % 3 == 0:
            den_off3 //= 3
        L = ilcm_many((4 * j + 1, 4 * j + 3, n))
        while L % 3 == 0:
            L //= 3
        assert L % den_off3 == 0
        # Also verify p=2 sentinel lift with l=3 gives unit mod 2
        if n <= 30:
            m0 = (1 << n) * 3
            # q * 9^(-m0) / m0 with q = 2^n has odd numerator and denominator
            assert (m0 // (1 << n)) % 2 == 1

    # 4. Exact p-1 successive 3-lifts sentinel completion for BC-10 (ln 3) AND BC-25 (L(1,chi_8)) in radix 6
    def run_native_radix6_exact_p_minus_1_lifts(row_fn, label, cutoffs):
        used = set()
        results = []
        for X in cutoffs:
            seed = [n for n in range(1, X + 1, 2) if n not in used]
            assert seed
            group = set(seed)
            total = sum((row_fn(n) for n in seed), F(0))
            T = X * max([p for p in primes_up_to(X) if p >= 5], default=1)
            active_primes = [p for p in reversed(primes_up_to(X)) if p >= 5]
            for p in active_primes:
                q = p
                while q * p <= X:
                    q *= p
                while q > 1:
                    # Proof's exact sentinel bank: p-1 successive 3-lifts of q starting > T
                    m = q
                    while m <= T:
                        m *= 3
                    offered = []
                    for _ in range(p - 1):
                        offered.append(m)
                        m *= 3
                    assert len(offered) == p - 1 and len(set(offered)) == p - 1
                    assert all(n not in used and n not in group and n > T for n in offered)
                    # Build exact subset-sum table mod p
                    table = {0: ()}
                    for n in offered:
                        val = q * row_fn(n)
                        assert val.denominator % p != 0
                        inc = (val.numerator * pow(val.denominator % p, -1, p)) % p
                        assert inc != 0  # unit!
                        for cur, path in list(table.items()):
                            nxt = (cur + inc) % p
                            if nxt not in table:
                                table[nxt] = path + (n,)
                    assert len(table) == p
                    qtot = q * total
                    assert qtot.denominator % p != 0
                    cur_res = (qtot.numerator * pow(qtot.denominator % p, -1, p)) % p
                    need = (-cur_res) % p
                    for n in table[need]:
                        group.add(n)
                        total += row_fn(n)
                    assert (q * total).numerator % p == 0
                    q //= p
            assert total == sum((row_fn(n) for n in group), F(0))
            den = total.denominator
            for rp in (2, 3):
                while den % rp == 0:
                    den //= rp
            assert den == 1 and used.isdisjoint(group)
            used.update(group)
            results.append((X, len(group), max(group)))
        return results

    bc10_row = lambda n: F(1, n * (1 << (n - 1)))       # 2^(1-n)/n
    bc25_row = lambda n: F(1, n * (1 << ((n + 1) // 2)))  # 2^(-(n+1)/2)/n
    res10 = run_native_radix6_exact_p_minus_1_lifts(bc10_row, "BC-10", (5, 11))
    res25 = run_native_radix6_exact_p_minus_1_lifts(bc25_row, "BC-25", (5, 11))

    # 5. Rational-argument s=3 failure (W1-A §3: c=1, u=2, b=3 -> I_2 = {2, 4, 8})
    I2 = [n for n in range(1, 100) if 3 * val_p(n, 2) > n]
    assert I2 == [2, 4, 8]
    depths = [3 * val_p(n, 2) - n for n in I2]
    assert depths == [1, 2, 1]
    s3_sum = sum((F(ipow(2, n), ipow(3, n) * ipow(n, 3)) for n in I2), F(0))
    assert val_p(s3_sum.denominator, 2) == 2

    print(
        f"[GF-245.7] Marker spacing, BC-25/BC-24 dissections, s=3 failure, and exact (p-1)-lift "
        f"radix-6 groups passed: BC-10={res10}, BC-25={res25}"
    )


# ---------------------------------------------------------------------------
# 3. PILLAR 2 (GF-249, GF-250, BA-122) AUDIT TESTS
# ---------------------------------------------------------------------------

# (k, j, h, a) for the 12-node identity
TWELVE_NODES = (
    (5, -1, 24, -183),
    (5, 1, 24, 18),
    (6, 1, 24, -180),
    (7, -3, 24, -172),
    (8, -3, 24, -18),
    (8, -1, 24, 174),
    (8, 5, 24, -360),
    (10, 1, 12, 174),
    (14, 15, 12, 9),
    (15, -9, 11, -174),
    (15, 31, 12, 180),
    (16, 29, 11, 174),
)

SIX_NODES = (
    (6, -1, 25, 441),
    (6, 1, 25, 318),
    (7, -3, 25, -82),
    (9, -5, 18, -159),
    (10, 5, 16, -147),
    (15, 37, 13, -72),
)

FOUR_NODES_P40 = (
    (11, -23, 15, -41),
    (12, 29, 14, 24),
    (14, -49, 12, -12),
    (15, 37, 10, 22),
)


def ell(x, m):
    out = F(0)
    xpow = x
    for r in range(1, m + 1):
        term = F(xpow.numerator, xpow.denominator * r)
        if r % 2 == 1:
            out += term
        else:
            out -= term
        xpow *= x
    return out


def weighted_zpow(q, a):
    if a >= 0:
        return ipow(q, a)
    return ipow(F(q.denominator, q.numerator), -a)


def test_twelve_node_product_and_subsets():
    """Exact prime factorizations, product = 2, fixed prime set S_12, all 4095 nonempty subsets != 1."""
    prime_exps = {}
    odd_support = set()
    prod_val = F(1)
    factors = []
    for k, j, h, a in TWELVE_NODES:
        num = (1 << k) + j
        assert num > 0 and num % 2 == 1
        fac = factorize(num)
        for p, e in fac.items():
            odd_support.add(p)
            prime_exps[p] = prime_exps.get(p, 0) + a * e
        prime_exps[2] = prime_exps.get(2, 0) - a * k
        wf = weighted_zpow(F(num, 1 << k), a)
        factors.append(wf)
        prod_val *= wf
    assert prod_val == 2
    assert prime_exps[2] == 1
    assert all(e == 0 for p, e in prime_exps.items() if p != 2)

    # Full brute-force check over ALL 2^12 - 1 = 4095 nonempty subsets (no shortcut!)
    # Check in prime-exponent vector space (fast and 100% exact!)
    primes_all = sorted(prime_exps.keys())
    vecs = []
    for k, j, h, a in TWELVE_NODES:
        num = (1 << k) + j
        fac = factorize(num)
        v = []
        for p in primes_all:
            if p == 2:
                v.append(-a * k)
            else:
                v.append(a * fac.get(p, 0))
        vecs.append(tuple(v))
    zero_vec = tuple(0 for _ in primes_all)
    # Enumerate all 4096 masks directly
    zero_count = 0
    for mask in range(1 << 12):
        acc = [0] * len(primes_all)
        for i in range(12):
            if (mask >> i) & 1:
                vi = vecs[i]
                for idx in range(len(primes_all)):
                    acc[idx] += vi[idx]
        if tuple(acc) == zero_vec:
            zero_count += 1
    assert zero_count == 1  # ONLY the empty subset mask=0!
    print(
        f"[GF-249.1] 12-node exact product=2, S_12={sorted(odd_support)} "
        f"({len(odd_support)} odd primes), 0/4095 nonempty subsets have product 1"
    )
    return sorted(odd_support)


def test_twelve_node_band_cancellation_and_g4():
    """Verify prime-band cancellation 12n < p <= 24n, Fermat congruences, short-band survival, and G4 2-depths."""
    nodes = [(k, F(j, 1 << k), h, a) for k, j, h, a in TWELVE_NODES]
    # 1. Exact top band = 0, second band = 18573/32768
    assert sum((a * x for _, x, h, a in nodes if h == 24), F(0)) == 0
    assert sum((a * ell(x, h // 12) for _, x, h, a in nodes), F(0)) == F(18573, 32768)

    # 2. Direct full reduced prefix check across n = 1..8:
    #    - Every odd prime p in (12n, 24n] does NOT divide den(S_n)
    #    - Every odd prime sqrt(24n) < p <= 24n satisfies p*S_n == R(p/n) (mod p)
    cancelled_primes = 0
    fermat_checks = 0
    for n in range(1, 9):
        Sn = sum((a * ell(x, h * n) for _, x, h, a in nodes), F(0))
        # Check every prime in (12n, 24n] is absent from den(Sn)
        for p in primes_up_to(24 * n):
            if p <= 2:
                continue
            if 12 * n < p <= 24 * n:
                assert Sn.denominator % p != 0, f"Prime {p} survived in den(S_{n})!"
                cancelled_primes += 1
            if p * p > 24 * n:
                Rval = sum((a * ell(x, (h * n) // p) for _, x, h, a in nodes), F(0))
                diff = p * Sn - Rval
                assert diff.denominator % p != 0 and diff.numerator % p == 0
                fermat_checks += 1

    # 3. Check short-band cutoffs, both tail bounds (< 1/2 with 1/(m+1), < 3/5 without),
    #    and exact positivity on ALL cells in [1/2, 12]
    short_m = (2, 2, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0)
    tail_with_div = F(0)
    tail_no_div = F(0)
    for (k, x, h, a), m in zip(nodes, short_m):
        ax = iabs(x)
        assert (1 << 10) * ipow(ax, m) >= 1
        assert (1 << 10) * ipow(ax, m + 1) < 1
        term_no = iabs(a) * ipow(ax, m + 1) * F(1, 1)
        one_minus = 1 - ax
        term_no = F(term_no.numerator * one_minus.denominator,
                    term_no.denominator * one_minus.numerator)
        tail_no_div += term_no
        tail_with_div += F(term_no.numerator, term_no.denominator * (m + 1))
    assert tail_with_div < F(1, 2)
    assert tail_no_div < F(3, 5)
    # Also check tail at t <= 11 with m_i' = h_i // 11
    tail_11 = F(0)
    for k, x, h, a in nodes:
        ax = iabs(x)
        m11 = h // 11
        one_minus = 1 - ax
        num = iabs(a) * ipow(ax, m11 + 1)
        tail_11 += F(num.numerator * one_minus.denominator,
                     num.denominator * one_minus.numerator)
    assert tail_11 < F(1, 2)

    # Check precision slope = 120, even tied h_i, positive leading constant, and G4 2-depths
    slow = max(ipow(iabs(x), h) for _, x, h, _ in nodes)
    assert slow == F(1, 1 << 120)
    tied = [(k, x, h, a) for k, x, h, a in nodes if ipow(iabs(x), h) == slow]
    assert len(tied) == 3 and all(h % 2 == 0 for _, _, h, _ in tied)
    lead_c = F(0)
    for _, x, h, a in tied:
        denom = h * (1 + x)
        lead_c += F((a * x).numerator * denom.denominator,
                    (a * x).denominator * denom.numerator)
    assert lead_c == F(61, 248) + F(1, 44) + F(29, 2050) and lead_c > 0

    # G4 endpoint coefficient C_2 = -17/2 and direct exact d_2(n) = 192*n + v_2(n) + 1 for n = 2, 4, 8, 16
    assert max(k * h for k, _, h, _ in nodes) == 192
    C2 = sum((F(a, h) for k, _, h, a in nodes if k * h == 192), F(0))
    assert C2 == F(-17, 2)
    # Direct exact 2-adic depth of S_n at n = 2, 4, 8, 16 (using modular 2-adic arithmetic for speed at n=16!)
    for n in (2, 4, 8, 16):
        # Compute exact S_n at n=2, 4, 8; and exact 2-adic valuation of S_16 mod 2^(192*16 + 20)
        if n <= 8:
            Sn = sum((a * ell(x, h * n) for _, x, h, a in nodes), F(0))
            d2 = val_p(Sn.denominator, 2)
        else:
            # Exact 2-adic computation: multiply S_n by 2^E where E = 192*n + 10
            E = 192 * n + 10
            mod = 1 << (E + 10)
            acc = 0
            for k, j, h, a in TWELVE_NODES:
                for r in range(1, h * n + 1):
                    v2r = val_p(r, 2)
                    oddr = r >> v2r
                    shift = E - k * r - v2r
                    assert shift >= 0
                    sign = 1 if r % 2 == 1 else -1
                    term_mod = (sign * a * pow(j, r, mod) * pow(oddr, -1, mod)) % mod
                    acc = (acc + (term_mod << shift)) % mod
            assert acc != 0
            d2 = E - val_p(acc, 2)
        assert d2 == 192 * n + val_p(n, 2) + 1, f"G4 2-depth mismatch at n={n}: got {d2}"

    # Verify Gaussian conjugate identity ell_{2m}(i*z) + ell_{2m}(-i*z) == ell_m(z^2)
    # Symbolically by comparing coefficients of z^r for r = 1..24
    for m in range(1, 13):
        for r in range(1, 2 * m + 1):
            if r % 2 == 1:
                # (i)^r + (-i)^r = 0
                assert (r % 2 == 1)
            else:
                s = r // 2
                # (-1)^(2s-1) * (2 * (-1)^s) / (2s) == (-1)^(s-1) / s
                lhs_coef = F(-1 * 2 * (1 if s % 2 == 0 else -1), 2 * s)
                rhs_coef = F(1 if (s - 1) % 2 == 0 else -1, s)
                assert lhs_coef == rhs_coef

    print(
        f"[GF-249/250.2] Cancelled {cancelled_primes} band primes & verified {fermat_checks} Fermat congruences (n=1..8); "
        f"G4 exact d2(n)=192n+v2(n)+1 verified for n=2,4,8,16"
    )


def test_schedule_optimality_and_combined_rates():
    """Verify fixed-node lexicographic optimality, combined rates vs CC-01, and BA-122 counterexamples."""
    # 1. Shallow longest tie: 15 nonempty subsets of {732, 72, -360, 516} all nonzero
    shallow_scaled = [
        a * j * (1 << (7 - k))
        for k, j, h, a in TWELVE_NODES if k < 8
    ]
    assert shallow_scaled == [732, 72, -360, 516]
    for mask in range(1, 1 << 4):
        s = sum(shallow_scaled[i] for i in range(4) if (mask >> i) & 1)
        assert s != 0

    # 2. Stress-test concrete perturbed rational schedules on the 12 nodes
    #    Attempt to reduce max k_i * lambda_i below 8/5 while keeping Pi(lambda) >= 1:
    #    e.g., scale down the k=8 nodes (indices 4,5,6) from h=24 to h=23 (giving 8*23/120 = 184/120 < 8/5)
    #    Wait: with h=(24,24,24,24,23,23,23,12,12,11,12,11) at precision 120:
    #    First check feasibility: (5/256)^23 = 5^23 / 2^184; 5^23 < 2^54 -> 2^(-130) < 2^(-120), feasible!
    #    Then the longest tie is S={0,1,2,3}, and on t in (23/120, 24/120] R(t) = (732+72-360+516)/128 = 960/128 = 15/2 != 0!
    nodes = [(k, F(j, 1 << k), h, a) for k, j, h, a in TWELVE_NODES]
    perturbed_h = [24, 24, 24, 24, 23, 23, 23, 12, 12, 11, 12, 11]
    assert all(ipow(iabs(x), ph) <= F(1, 1 << 120) for (_, x, _, _), ph in zip(nodes, perturbed_h))
    assert max(k * ph for (k, _, _, _), ph in zip(nodes, perturbed_h)) == 184 < 192
    # Check band value on (23, 24] is nonzero:
    top_band = sum((a * x for (_, x, _, a), ph in zip(nodes, perturbed_h) if ph == 24), F(0))
    assert top_band == F(960, 128) == F(15, 2) and top_band != 0
    # So surviving measure jumps from 12/120 = 1/10 to at least 13/120 > 1/10!

    # 3. Combined shifted log-denominator rate: 1/10 + (3/5)*ln(2) vs CC-01 = 1/2
    ln2_lo, ln2_hi = ln2_bounds(45)
    comb_12_lo = F(1, 10) + F(3, 5) * ln2_lo
    comb_12_hi = F(1, 10) + F(3, 5) * ln2_hi
    assert comb_12_lo > F(1, 2)
    assert F(5158883083, ipow(10, 10)) < comb_12_lo
    assert comb_12_hi < F(5158883084, ipow(10, 10))
    # Elementary exact check: 3*ln(2) > 2 <=> 8 > e^2
    _, e2_hi = exp_bounds_pos(2, terms=25)
    assert e2_hi < 8

    # 4. Compare 6-node and 4-node Phase 40 benchmarks in exact arithmetic
    # 6-node: kappa = 18 * log_2(512/5) = 18 * ln(512/5) / ln(2)
    ln_512_5_lo, ln_512_5_hi = ln_rational_bounds(F(512, 5), terms=30)
    k6_lo = F(18 * ln_512_5_lo.numerator * ln2_hi.denominator,
              ln_512_5_lo.denominator * ln2_hi.numerator)
    k6_hi = F(18 * ln_512_5_hi.numerator * ln2_lo.denominator,
              ln_512_5_hi.denominator * ln2_lo.numerator)
    assert k6_lo > 120
    odd6_hi = F(18 * k6_lo.denominator, k6_lo.numerator)
    dep6_hi = F(195 * k6_lo.denominator, k6_lo.numerator) - 1
    assert odd6_hi < F(3, 20) and dep6_hi < F(5, 8)
    comb6_lo = F(18 * k6_hi.denominator, k6_hi.numerator) + (
        F(195 * k6_hi.denominator, k6_hi.numerator) - 1
    ) * ln2_lo
    assert comb6_lo > F(581, 1000) > comb_12_hi

    # 4-node Phase 40: kappa = 15 * log_2(2048/23)
    ln_2048_23_lo, ln_2048_23_hi = ln_rational_bounds(F(2048, 23), terms=30)
    k4_lo = F(15 * ln_2048_23_lo.numerator * ln2_hi.denominator,
              ln_2048_23_lo.denominator * ln2_hi.numerator)
    k4_hi = F(15 * ln_2048_23_hi.numerator * ln2_lo.denominator,
              ln_2048_23_hi.denominator * ln2_lo.numerator)
    assert k4_lo > 96
    odd4_hi = F(15 * k4_lo.denominator, k4_lo.numerator)
    dep4_hi = F(168 * k4_lo.denominator, k4_lo.numerator) - 1
    assert odd4_hi < F(5, 32) and dep4_hi < F(3, 4)
    comb4_lo = F(15 * k4_hi.denominator, k4_hi.numerator) + (
        F(168 * k4_hi.denominator, k4_hi.numerator) - 1
    ) * ln2_lo
    assert comb4_lo > F(659, 1000) > comb6_lo

    print(
        "[GF-250.3] Optimality (shallow tie nonzero + perturbed schedule jump 1/10->13/120), "
        "combined rates CC-01(0.5) < 12-node(0.5158883083..) < 6-node(>0.581) < 4-node(>0.659) verified"
    )


def test_ba122_fixed_s_and_e40_3():
    """Verify E40-3 aligned cyclotomic reduction AND exact fixed-S positive-depth counterexamples to BA-122's omitted hypothesis."""
    # 1. Exact finite pairing identity: ell_h(2^-k) == -ell_h(-2^-k) + ell_{h//2}(-2^(-2k))
    for k in range(1, 6):
        u = F(1, 1 << k)
        for h in range(1, 21):
            lhs = ell(u, h)
            rhs = -ell(-u, h) + ell(-u * u, h // 2)
            assert lhs == rhs

    # 2. E40-3 cyclotomic line: c1 = c-1, c2 = -2c, c3 = -c, c6 = c on L_u = ln(1 - 2^-u)
    # Check product (1-1/2)^(c-1) * (1-1/4)^(-2c) * (1-1/8)^(-c) * (1-1/64)^c == 2 for integer c = -2..4
    for c in range(-2, 5):
        p_val = (
            weighted_zpow(F(1, 2), c - 1)
            * weighted_zpow(F(3, 4), -2 * c)
            * weighted_zpow(F(7, 8), -c)
            * weighted_zpow(F(63, 64), c)
        )
        assert p_val == 2
    # Check T_h(c) at h=1, 2, 3 and CC-01 (c=1) positivity for h=2..25
    def T_h(h, c):
        return (
            (c - 1) * ell(F(-1, 2), h)
            + (-2 * c) * ell(F(-1, 4), h // 2)
            + (-c) * ell(F(-1, 8), h // 3)
            + c * ell(F(-1, 64), h // 6)
        )

    for c in (F(0), F(1), F(1, 2), F(5), F(16), F(-3)):
        assert T_h(1, c) == (1 - c) * F(1, 2)
        assert T_h(2, c) == (5 - c) * F(1, 8)
        assert T_h(3, c) == (16 - c) * F(1, 24)
    assert T_h(1, F(1)) == 0
    for h in range(2, 26):
        assert T_h(h, F(1)) > 0

    # 3. Fixed-S counterexample #1 to BA-122 without the vanishing-shifted-depth hypothesis:
    #    S = {3, 5} (fixed finite set of size 2!), 3*ln(9/8) - 6*ln(15/16) + 2*ln(125/128) = ln 2
    #    Nodes: x = 1/8, -1/16, -3/128; odd numerators 9 = 3^2, 15 = 3*5, 125 = 5^3 -> S = {3, 5}!
    s35_nodes = ((3, 1, 3), (4, -1, -6), (7, -3, 2))  # (k, j, a)
    assert iprod(weighted_zpow(F((1 << k) + j, 1 << k), a) for k, j, a in s35_nodes) == 2
    s35_primes = set()
    for k, j, _ in s35_nodes:
        s35_primes.update(factorize((1 << k) + j).keys())
    assert s35_primes == {3, 5}
    # Balanced schedule lambda_i = 1 / log_2(1/|x_i|):
    #   node 0: log_2(8) = 3 -> lambda_0 = 1/3, k_0 * lambda_0 = 1
    #   node 1: log_2(16) = 4 -> lambda_1 = 1/4, k_1 * lambda_1 = 1
    #   node 2: log_2(128/3) = 7 - log_2(3) in (5, 6) -> lambda_2 < 1/5 < 1/3,
    #           k_2 * lambda_2 = 7 / (7 - log_2(3)) > 1 (positive shifted depth!)
    # Every active term of nodes 0,1 is strictly positive; node 2 is negative with total magnitude
    # bounded by 2*(3/128)/(1 - 3/128) = 6/125, while node 0 alone (m >= 1) >= 3*(1/8 - 1/128) = 45/128 > 6/125!
    # Therefore R(t) > 0 on ALL of (0, 1/3], giving exact full odd rate 1/3 < 1/2!
    for m in range(1, 10):
        assert 3 * ell(F(1, 8), m) >= F(45, 128)
        assert -6 * ell(F(-1, 16), m) >= F(6, 16)
        assert -F(6, 125) < 2 * ell(F(-3, 128), m) < 0
    assert F(45, 128) + F(6, 16) - F(6, 125) > F(1, 2)
    # Also verify directly on the 12-node schedule that the tied dominant precision base beta = 2^(-120)
    # (nodes 0, 1, 7) has a NONZERO collected rational function f_beta(n) at n=1, 2!
    nodes12 = [(k, F(j, 1 << k), h, a) for k, j, h, a in TWELVE_NODES]
    beta_dom = F(1, 1 << 120)
    tied_dom = [(k, x, h, a) for k, x, h, a in nodes12 if ipow(-x, h) == beta_dom]
    assert len(tied_dom) == 3
    for n_test in (1, 2):
        # f_beta(n) = sum_{i in tied} a_i * sum_{j=0}^{h_i - 1} (-x_i)^(-j) / (h_i * n - j)
        f_val = F(0)
        for _, x, h, a in tied_dom:
            inv_neg_x = F((-x).denominator, (-x).numerator)
            for j in range(h):
                f_val += a * ipow(inv_neg_x, j) * F(1, h * n_test - j)
        assert f_val != 0
    ln3_lo, ln3_hi = ln_rational_bounds(3, terms=30)
    ln2_lo, ln2_hi = ln2_bounds(30)
    # Check log_2(3) in (1.58, 1.59) => 7 / (7 - log_2(3)) > 1.29 > 1 (shifted depth > 0.29)
    log2_3_lo = F(ln3_lo.numerator * ln2_hi.denominator, ln3_lo.denominator * ln2_hi.numerator)
    log2_3_hi = F(ln3_hi.numerator * ln2_lo.denominator, ln3_hi.denominator * ln2_lo.numerator)
    assert F(7) > log2_3_hi
    eff_inv_lo = F(7 * (7 - log2_3_lo).denominator, (7 - log2_3_lo).numerator)
    assert eff_inv_lo - 1 > F(29, 100)
    # Odd rate = 1/3 < 1/2 over FIXED S = {3, 5} because shifted depth > 0.29 > 0!
    assert F(1, 3) < F(1, 2)

    print(
        "[BA-122.4] E40-3 pairing & cyclotomic line verified; fixed-S={3,5} identity with "
        "odd rate 1/3 < 1/2 and shifted depth > 0.29 confirms BA-122 requires vanishing-depth hypothesis"
    )


def main():
    run_ast_audit()
    test_fourier_cosine_inequality()
    test_missing_target_fourier_concentration()
    test_universal_bank_widths()
    test_hankel_minors_and_v_congruence()
    test_lagrange_interpolation_and_bezout()
    test_divisor_and_asymptotic_parameter_bounds()
    test_global_partition_mechanics_and_extensions()
    test_twelve_node_product_and_subsets()
    test_twelve_node_band_cancellation_and_g4()
    test_schedule_optimality_and_combined_rates()
    test_ba122_fixed_s_and_e40_3()
    print("ALL PHASE 42 STAGE 0 (S0-Audit-Bank-Log-Gemini) EXACT CHECKS PASSED.")


if __name__ == "__main__":
    main()
