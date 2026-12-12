#!/usr/bin/env python3
"""Phase 53 Wave I Lane W1-W (Section VI: Protected Independent Wildcard) Exact Verifier.

Zero-float, zero-true-division, zero-assert, standard-library-only exact verifier
for Theorems 1-4 of notes/phase53/w1-w-wildcard-neon.md:
  - Audit 0: Embedded AST self-audit (zero float/complex literals, zero ast.Div,
    zero ast.Assert, zero forbidden calls, nonnegative integer powers).
  - Audit 1 (Theorem 1): Exact sharp universal all-base pair discrepancy constant
    sup_x min(D^-(x; b), D^-(x + 1/(b+1); b)) = b/(b+1) for every base b >= 2,
    sharpening GF-478's 1 - 1/b^2 with exact single-stream transition-discrepancy
    bounds, 3-step/2-step exit verifications, exact zero-slack thresholds N_0(b),
    and the universal period-2 sharpness witness x = 1/(b^2 - 1).
  - Audit 2 (Theorem 2): Universal coprime-m Weyl-Parseval-LeVeque cubic
    discrepancy average bound, exact primitive-root formula Phi_b(p) = (p+2)/p^2,
    exact sharp minimum binary odd prime p = 11 for D^- < 1/2 (with lower
    counterexamples at p = 3, 5, 7), full-alphabet/word prime thresholds across
    bases 2, 3, 4, 10, zero-float Tent-Kernel O(T^{-1/2}) thresholds, and
    constructive finite-prefix certificate for the all-rational D^+ = 1
    countermodel x*.
  - Audit 3 (Theorem 3): Exact 6-state 1-indicator coboundary for the triple
    binary digit contrast |A_1(x)| + |A_1(x+1/3)| + |A_1(x+2/3)| <= 1 + 2/N,
    exact 40-state (A_1) and 80-state (A_2) Bellman-Ford integer coboundaries
    across all 32 sign patterns at m = 5 proving
      3|A_1(x)| + sum_{k=1}^4 |A_1(x+k/5)| <= 3 + 6/N,
      2|A_2(x)| + sum_{k=1}^4 |A_2(x+k/5)| <= 2 + 8/N,
    the sharp constant sup_x min_k liminf |A_2(N; x+k/5)| = 1/3 attained
    simultaneously in all 5 coordinates at x = 1/105, exact order-3 exclusion
    for 000/111, and certified prefix checks on Theta_3(1/2), K_{2,2}, E(2^k)
    thresholds, and sqrt(2), phi, ln 2, pi, e.
  - Audit 4 (Theorem 4): Exact all-base run-to-zero and zero-run-to-top
    inequalities R_{b-1}(N; x) <= C_0^{(b)}(N+1; x + 1/(b-1)) and
    R_0(N; x) <= C_{b-1}^{(b)}(N+1; x - 1/(b-1)), carry-automaton verification
    for inverse digit-avoidance cascades, and base-4/base-2 OB-12 structural
    coupling checks.
"""

import ast
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import sys


def sign_patterns_5():
    """All 32 sign vectors in {-1, +1}^5 without importing itertools."""
    out = []
    for mask in range(32):
        out.append(tuple(1 if ((mask >> k) & 1) == 0 else -1 for k in range(5)))
    return out


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + str(msg))


def fdiv(a, b):
    """Exact rational division without using ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    require(fb != 0, "Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def frac_part(q):
    """Exact fractional part {q} in [0, 1) for a Fraction q."""
    r = q.numerator % q.denominator
    return Fraction(r, q.denominator)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def prime_factors(n):
    res = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            res.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        res.append(n)
    return res


def mult_order(b, m):
    if m == 1:
        return 1
    require(math.gcd(b, m) == 1, "mult_order requires gcd(b, m) == 1")
    t = 1
    cur = b % m
    while cur != 1:
        cur = (cur * b) % m
        t += 1
    return t


def exact_discrepancy_rat(pts):
    """Exact periodic discrepancy D_N = sup_{0<=a<c<=1} |mu_N([a,c)) - (c-a)|."""
    N = len(pts)
    require(N >= 1, "Empty point list")
    s = sorted(pts)
    hi = None
    lo = None
    for i, u in enumerate(s):
        v_hi = Fraction(i + 1, N) - u
        v_lo = Fraction(i, N) - u
        if hi is None or v_hi > hi:
            hi = v_hi
        if lo is None or v_lo < lo:
            lo = v_lo
    return hi - lo


def orbit_periodic_disc(p, q, b):
    """Exact discrepancy of the pure periodic orbit of p/q mod 1 in base b (gcd(q, b) == 1)."""
    require(math.gcd(q, b) == 1, "orbit_periodic_disc requires gcd(q, b) == 1")
    seen = []
    seen_set = set()
    cur = p % q
    while cur not in seen_set:
        seen_set.add(cur)
        seen.append(cur)
        cur = (cur * b) % q
    pts = sorted(seen)
    m = len(pts)
    hi = max((i + 1) * q - pts[i] * m for i in range(m))
    lo = min(i * q - pts[i] * m for i in range(m))
    return Fraction(hi - lo, m * q)


def base_digits_rat(x, N, b):
    """First N canonical base-b fractional digits of Fraction x."""
    u = frac_part(x)
    ds = []
    for _ in range(N):
        bu = b * u
        d = bu.numerator // bu.denominator
        ds.append(d)
        u = bu - d
    return ds


# ---------------------------------------------------------------------------
# Audit 0: Embedded AST self-audit
# ---------------------------------------------------------------------------
def audit_self_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "hashlib", "math", "pathlib", "sys"}
    forbidden_names = {"float", "complex"}
    nodes_checked = 0
    for node in ast.walk(tree):
        nodes_checked += 1
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in forbidden_names:
                raise RuntimeError("Float/complex literal found: " + repr(node.value))
        elif isinstance(node, ast.Assert):
            raise RuntimeError("Assert statement found")
        elif isinstance(node, ast.Div):
            raise RuntimeError("True division (ast.Div) found")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                require(alias.name in allowed_imports, "Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            require(node.module in allowed_imports, "Disallowed import-from: " + str(node.module))
        elif isinstance(node, ast.Name):
            require(node.id not in forbidden_names, "Forbidden identifier: " + node.id)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.Constant):
                require(
                    isinstance(node.right.value, int) and node.right.value >= 0,
                    "Negative or non-integer constant exponent",
                )
    script_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    return nodes_checked, script_sha


# ---------------------------------------------------------------------------
# Certified exact rational brackets for classical constants (zero floats)
# ---------------------------------------------------------------------------
def sqrt_bracket(n, prec_bits):
    scale = 1 << prec_bits
    k = math.isqrt(n * scale * scale)
    lo = Fraction(k, scale)
    hi = Fraction(k + 1, scale)
    require(lo * lo < n and hi * hi > n, "sqrt bracket invalid")
    return lo, hi


def ln2_bracket(terms):
    # ln 2 = sum_{k>=1} 1/(k * 2^k)
    s = Fraction(0, 1)
    pow2 = 1
    for k in range(1, terms + 1):
        pow2 <<= 1
        s += Fraction(1, k * pow2)
    # Tail <= sum_{k>terms} 1/((terms+1)*2^k) = 1/((terms+1)*2^terms)
    tail = Fraction(1, (terms + 1) * (1 << terms))
    return s, s + tail


def e_bracket(terms):
    s = Fraction(0, 1)
    fact = 1
    for k in range(terms + 1):
        if k > 0:
            fact *= k
        s += Fraction(1, fact)
    # Tail < 2 / (terms+1)!
    tail = Fraction(2, fact * (terms + 1))
    return s, s + tail


def pi_bracket_machin(terms):
    # pi/4 = 4*arctan(1/5) - arctan(1/239) via alternating Leibniz series
    def atan_inv_bracket(m, n_terms):
        # Returns (lo, hi) for arctan(1/m)
        s = Fraction(0, 1)
        m2 = m * m
        denom_pow = m
        for j in range(n_terms):
            term = Fraction(1, (2 * j + 1) * denom_pow)
            if j % 2 == 0:
                s += term
            else:
                s -= term
            denom_pow *= m2
        rem = Fraction(1, (2 * n_terms + 1) * denom_pow)
        if n_terms % 2 == 0:
            return s, s + rem
        return s - rem, s

    lo5, hi5 = atan_inv_bracket(5, terms)
    lo239, hi239 = atan_inv_bracket(239, terms)
    lo = 4 * (4 * lo5 - hi239)
    hi = 4 * (4 * hi5 - lo239)
    require(lo < hi, "pi bracket invalid")
    return lo, hi


def certified_base_digits(lo, hi, b, N):
    """Extract N base-b fractional digits certified to agree across [lo, hi]."""
    fl_lo = lo.numerator // lo.denominator
    fl_hi = hi.numerator // hi.denominator
    require(fl_lo == fl_hi, "Bracket crosses integer")
    u_lo = lo - fl_lo
    u_hi = hi - fl_hi
    scale = b ** N
    k_lo = (u_lo * scale).numerator // (u_lo * scale).denominator
    k_hi = (u_hi * scale).numerator // (u_hi * scale).denominator
    require(k_lo == k_hi, "Bracket crosses b^-N grid point")
    digs = []
    cur = k_lo
    for _ in range(N):
        digs.append(cur % b)
        cur //= b
    digs.reverse()
    return digs


def build_classical_constants():
    s2_lo, s2_hi = sqrt_bracket(2, 260)
    s5_lo, s5_hi = sqrt_bracket(5, 260)
    phi_lo = Fraction(1, 2) + fdiv(s5_lo, 2)
    phi_hi = Fraction(1, 2) + fdiv(s5_hi, 2)
    l2_lo, l2_hi = ln2_bracket(260)
    e_lo, e_hi = e_bracket(80)
    pi_lo, pi_hi = pi_bracket_machin(60)
    return [
        ("sqrt(2)", s2_lo, s2_hi),
        ("phi", phi_lo, phi_hi),
        ("ln(2)", l2_lo, l2_hi),
        ("pi", pi_lo, pi_hi),
        ("e", e_lo, e_hi),
    ]


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Sharp Universal All-Base Pair Discrepancy Constant b/(b+1)
# ---------------------------------------------------------------------------
def audit_theorem_1():
    checks = 0

    # 1a. Base-2 sharp single-stream bound for ALL N >= 1 (including N = 1)
    # D_N(y; 2) <= max(2/3 + 2/(3N), 1 - t, 5/6 - t/2 + 1/(2N))
    for q in range(1, 31):
        for p in range(q):
            x = Fraction(p, q)
            u = x
            pts = []
            t_count = 0
            for N in range(1, 13):
                pts.append(u)
                if Fraction(1, 4) <= u < Fraction(3, 4):
                    t_count += 1
                u = frac_part(2 * u)
                D = exact_discrepancy_rat(pts)
                t = Fraction(t_count, N)
                bound = max(
                    Fraction(2, 3) + Fraction(2, 3 * N),
                    Fraction(1, 1) - t,
                    Fraction(5, 6) - fdiv(t, 2) + Fraction(1, 2 * N),
                )
                require(D <= bound, f"Base-2 single-stream failed at {p}/{q}, N={N}")
                checks += 1

    # 1b. Verify 3-step exit lemma on (1/12, 5/12), (1/6, 7/12), (7/12, 11/12),
    # (5/12, 5/6), and subintervals of [1/4, 3/4) with length < 1/3 on a fine grid.
    # For (1/6, 7/12) and (5/12, 5/6): no u has u, {2u}, {4u} all inside.
    for den in (48, 72, 96):
        for num in range(den):
            u = Fraction(num, den)
            u1 = frac_part(2 * u)
            u2 = frac_part(4 * u)
            if Fraction(1, 6) < u < Fraction(7, 12):
                require(
                    not (Fraction(1, 6) < u1 < Fraction(7, 12) and Fraction(1, 6) < u2 < Fraction(7, 12)),
                    f"3-step exit failed on (1/6, 7/12) at {u}",
                )
                checks += 1
            if Fraction(5, 12) < u < Fraction(5, 6):
                require(
                    not (Fraction(5, 12) < u1 < Fraction(5, 6) and Fraction(5, 12) < u2 < Fraction(5, 6)),
                    f"3-step exit failed on (5/12, 5/6) at {u}",
                )
                checks += 1

    # Test [a, c) subset [1/4, 3/4) with c - a < 1/3 on 24-grid
    for ai in range(6, 18):
        for ci in range(ai + 1, 19):
            if ci - ai >= 8:
                continue
            a = Fraction(ai, 24)
            c = Fraction(ci, 24)
            for num in range(96):
                u = Fraction(num, 96)
                if a <= u < c:
                    u1 = frac_part(2 * u)
                    u2 = frac_part(4 * u)
                    require(
                        not (a <= u1 < c and a <= u2 < c),
                        f"3-step exit failed on [{a},{c}) at {u}",
                    )
                    checks += 1

    # 1c. Base b >= 3 single-stream bound + fixed-point neighborhood separation
    for b in range(3, 26):
        # Exact separation: 1/(b-1) - 2/(b^2-1) == 1/(b+1)
        gap = Fraction(1, b - 1) - Fraction(2, b * b - 1)
        require(gap == Fraction(1, b + 1), f"Fixed-point neighborhood gap wrong at b={b}")
        # Check E_b subset union U_d and exit of U_d \ E_b
        rad = Fraction(1, b * b - 1)
        # d = 0: E_{b,0} = [0, 1/b^2), E_{b,b-1} = [1 - 1/b^2, 1)
        require(Fraction(1, b * b) < rad, "E_{b,0} not inside U_0")
        # Image of [1/b^2, 1/(b^2-1)) under *b is [1/b, b/(b^2-1))
        require(Fraction(1, b) > rad and Fraction(b, b * b - 1) < Fraction(1, 1) - rad, "U_0 exit failed")
        for d in range(1, b - 1):
            fd = Fraction(d, b - 1)
            left_e = Fraction(d * (b + 1), b * b)
            right_e = Fraction(d * (b + 1) + 1, b * b)
            d_left = fd - left_e
            d_right = right_e - fd
            min_sep = Fraction(1, b * b * (b - 1))
            require(d_left >= min_sep and d_right >= min_sep, "E_{b,d} min_sep failed")
            require(d_left < rad and d_right < rad, "E_{b,d} not inside U_d")
            # b * min_sep = 1/(b(b-1)) > 1/(b^2-1) and b * rad < 1 - rad
            require(b * min_sep > rad and b * rad < Fraction(1, 1) - rad, "U_d exit failed")
            checks += 1
        # Check exact inequality 5/6 - 1/b^2 < b/(b+1) for all b >= 3
        require(Fraction(5, 6) - Fraction(1, b * b) < Fraction(b, b + 1), "5/6 - 1/b^2 >= b/(b+1)")
        checks += 1

    # Single-stream base-b prefix checks for b in {3, 4, 5, 6, 10}
    for b in (3, 4, 5, 6, 10):
        for q in range(1, 16):
            for p in range(q):
                x = Fraction(p, q)
                u = x
                pts = []
                t_count = 0
                for N in range(1, 10):
                    pts.append(u)
                    bu = b * u
                    d1 = bu.numerator // bu.denominator
                    u2 = bu - d1
                    bu2 = b * u2
                    d2 = bu2.numerator // bu2.denominator
                    if d1 != d2:
                        t_count += 1
                    u = u2
                    D = exact_discrepancy_rat(pts)
                    t = Fraction(t_count, N)
                    bound = max(
                        Fraction(b, b + 1),
                        Fraction(1, 1) - fdiv(t, 2) + Fraction(1, 2 * N),
                        Fraction(1, 1) - fdiv(t, 3) - Fraction(1, b * b) + Fraction(2, 3 * N),
                    )
                    require(D <= bound, f"Base-{b} single-stream failed at {p}/{q}, N={N}")
                    checks += 1

    # 1d. Sharpness witness x = 1/(b^2 - 1) and zero-slack threshold N_0(b)
    zero_slack_table = {}
    for b in range(2, 21):
        x = Fraction(1, b * b - 1)
        y = frac_part(x + Fraction(1, b + 1))
        require(y == Fraction(b, b * b - 1), "Sharp witness shift mismatch")
        require(frac_part(b * x) == y and frac_part(b * y) == x, "Sharp witness not period 2")
        dx = orbit_periodic_disc(1, b * b - 1, b)
        dy = orbit_periodic_disc(b, b * b - 1, b)
        require(dx == Fraction(b, b + 1) and dy == Fraction(b, b + 1), f"Sharp witness disc wrong at b={b}")
        checks += 1
        if b >= 4:
            # Exact closed-form N_0(b) = ceil(4*b^2*(b+1) / (b^3 - 5*b^2 + 6*b + 6))
            num = 4 * b * b * (b + 1)
            den = b * b * b - 5 * b * b + 6 * b + 6
            n0 = (num + den - 1) // den
            require(
                Fraction(3, 4) + Fraction(1, 2 * n0) <= Fraction(b, b + 1),
                f"N0(b) failed 3/4 term at b={b}",
            )
            require(
                Fraction(5, 6) - Fraction(1, b * b) + Fraction(2, 3 * n0) <= Fraction(b, b + 1),
                f"N0(b) failed 5/6 term at b={b}",
            )
            require(
                Fraction(5, 6) - Fraction(1, b * b) + Fraction(2, 3 * (n0 - 1)) > Fraction(b, b + 1),
                f"N0(b) not minimal at b={b}",
            )
            require(n0 <= 23, "N0(b) exceeded 23")
            zero_slack_table[b] = n0
            checks += 1

    # 1e. Direct pair discrepancy checks across b in {2, 3, 4, 5, 10}
    for b in (2, 3, 4, 5, 10):
        sh = Fraction(1, b + 1)
        for q in (1, 3, 4, 5, 7, 8, 9, 11, 15):
            for p in range(min(q, 4)):
                ux = Fraction(p, q)
                uy = frac_part(ux + sh)
                ox, oy = [], []
                for N in range(1, 25):
                    ox.append(ux)
                    oy.append(uy)
                    ux = frac_part(b * ux)
                    uy = frac_part(b * uy)
                    if N in (1, 2, 4, 8, 12, 24):
                        dx = exact_discrepancy_rat(ox)
                        dy = exact_discrepancy_rat(oy)
                        mn = dx if dx <= dy else dy
                        bound = Fraction(b, b + 1) + Fraction(2, 3 * N)
                        require(mn <= bound, f"Pair disc failed at b={b}, {p}/{q}, N={N}")
                        if b >= 4 and N == 24:
                            require(mn <= Fraction(b, b + 1), f"Zero-slack failed at b={b}, N=24")
                        checks += 1

    return checks, zero_slack_table


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Weyl-Parseval-LeVeque, p=11 Sharpness, Tent Kernel, x*
# ---------------------------------------------------------------------------
def phi_leveque(b, m):
    """Exact Phi_b(m) = sum_{d|m} (1/d^2) * prod_{q|(m/d)} (1 - 1/q^2) * (1 / ord_{m/d}(b))."""
    total = Fraction(0, 1)
    weight_sum = Fraction(0, 1)
    for d in range(1, m + 1):
        if m % d == 0:
            md = m // d
            prod = Fraction(1, 1)
            for q in prime_factors(md):
                prod *= Fraction(q * q - 1, q * q)
            w_d = Fraction(1, d * d) * prod
            weight_sum += w_d
            total += w_d * Fraction(1, mult_order(b, md))
    require(weight_sum == Fraction(1, 1), f"LeVeque weight normalization failed at m={m}")
    return total


def audit_theorem_2():
    checks = 0

    # 2a. Exact identity sum_{r=0}^{T-1} N_r^2 / N^2 == 1/T + s*(T-s)/(T*N^2)
    for T in range(1, 26):
        for N in range(1, 51):
            q = N // T
            s = N % T
            lhs = Fraction(s * (q + 1) * (q + 1) + (T - s) * q * q, N * N)
            rhs = Fraction(1, T) + Fraction(s * (T - s), T * N * N)
            require(lhs == rhs, f"Residue-class sum identity failed at T={T}, N={N}")
            require(rhs <= Fraction(1, T) + Fraction(T, 4 * N * N), "Quarter bound failed")
            checks += 1

    # 2b. Exact Kronecker-delta pair-count identity for coprime (b, m) and 1 <= h <= 2m:
    # #{(n, n') in [0, N)^2 : m | h*(b^n - b^{n'})} == sum_{r=0}^{T_{m'}-1} N_r^2
    for b, m in ((2, 3), (2, 5), (2, 7), (2, 9), (2, 11), (2, 15), (3, 4), (3, 5), (3, 7), (4, 5)):
        for h in range(1, 2 * m + 1):
            g = math.gcd(h, m)
            mp = m // g
            Tmp = mult_order(b, mp)
            for N in (Tmp, Tmp + 3, 2 * Tmp):
                # Direct pair count
                rem_b = [pow(b, n, m) for n in range(N)]
                pair_cnt = 0
                for n1 in range(N):
                    r1 = rem_b[n1]
                    for n2 in range(N):
                        if (h * (r1 - rem_b[n2])) % m == 0:
                            pair_cnt += 1
                q_n = N // Tmp
                s_n = N % Tmp
                expected = s_n * (q_n + 1) * (q_n + 1) + (Tmp - s_n) * q_n * q_n
                require(pair_cnt == expected, f"Kronecker pair count failed b={b}, m={m}, h={h}, N={N}")
                checks += 1

    # 2c. Exact composite Phi_b(m) & primitive-root identity Phi_b(p) == (p+2)/p^2
    # Plus direct cubic discrepancy average checks (1/m) sum D_N(x + k/m; b)^3 <= Phi_b(m)
    for b, primes in (
        (2, (3, 5, 7, 11, 13, 17, 19, 29, 37, 67)),
        (3, (2, 5, 7, 11, 13, 17, 19, 23, 29)),
        (4, (3, 5, 7, 11, 13, 101, 131)),
        (10, (3, 7, 11, 13, 17, 19, 367, 1019)),
    ):
        for p in primes:
            require(is_prime(p) and math.gcd(b, p) == 1, f"Bad prime {p} for base {b}")
            T = mult_order(b, p)
            val = phi_leveque(b, p)
            formula = Fraction(1, T) + Fraction(T - 1, T * p * p)
            require(val == formula, f"Prime Phi formula mismatch b={b}, p={p}")
            if T == p - 1:
                require(val == Fraction(p + 2, p * p), f"Primitive root cancellation failed b={b}, p={p}")
            checks += 1

    # Direct cubic discrepancy average verification on rational orbits at N = ord_m(b) and 2*ord_m(b)
    for b, m in ((2, 3), (2, 5), (2, 7), (2, 9), (2, 11), (3, 4), (3, 5), (3, 7)):
        Tm = mult_order(b, m)
        phi_val = phi_leveque(b, m)
        for q in (1, 3, 5, 7, 9, 15):
            if math.gcd(q, b) != 1:
                continue
            for p_num in (0, 1, 2):
                if p_num >= q:
                    continue
                x = Fraction(p_num, q)
                for mult in (1, 2):
                    N = mult * Tm
                    cub_sum = Fraction(0, 1)
                    for k in range(m):
                        u = frac_part(x + Fraction(k, m))
                        pts = []
                        for _ in range(N):
                            pts.append(u)
                            u = frac_part(b * u)
                        D = exact_discrepancy_rat(pts)
                        cub_sum += D * D * D
                    avg_cub = fdiv(cub_sum, m)
                    require(avg_cub <= phi_val, f"Cubic avg exceeded Phi at b={b}, m={m}, x={x}, N={N}")
                    checks += 1

    # 2d. Exact sharp minimum binary odd prime p = 11 for D^- < 1/2
    # Lower counterexamples at p = 3, 5, 7:
    d_p3 = min(orbit_periodic_disc(k, 3, 2) for k in range(3))
    require(d_p3 == Fraction(2, 3) and d_p3 > Fraction(1, 2), "p=3 counterexample failed")
    d_p5 = min(orbit_periodic_disc(1 + 3 * k, 15, 2) for k in range(5))
    require(d_p5 == Fraction(11, 20) and d_p5 > Fraction(1, 2), "p=5 (x=1/15) counterexample failed")
    d_p7 = min(orbit_periodic_disc(k, 7, 2) for k in range(7))
    require(d_p7 == Fraction(4, 7) and d_p7 > Fraction(1, 2), "p=7 counterexample failed")
    checks += 3

    # Exact upper LeVeque thresholds (zero floats, exact rational comparisons):
    leveque_thresholds = [
        (2, 11, 10, Fraction(13, 121), Fraction(1, 8)),          # D^- < 1/2
        (2, 67, 66, Fraction(69, 4489), Fraction(1, 64)),        # D^- < 1/4 (all 2-bit words)
        (3, 29, 28, Fraction(31, 841), Fraction(1, 27)),         # D^- < 1/3 (all ternary digits)
        (4, 131, 65, Fraction(265, 17161), Fraction(1, 64)),     # D^- < 1/4 (all base-4 digits)
        (10, 1019, 1018, Fraction(1021, 1038361), Fraction(1, 1000)),  # D^- < 1/10 (all decimal digits)
    ]
    for b, p, exp_T, exp_phi, target_cub in leveque_thresholds:
        require(is_prime(p) and mult_order(b, p) == exp_T, f"Order mismatch b={b}, p={p}")
        val = phi_leveque(b, p)
        require(val == exp_phi and val < target_cub, f"LeVeque threshold failed b={b}, p={p}")
        checks += 1

    # Exact Tent-Kernel O(T^{-1/2}) single-digit thresholds:
    # (1 - 1/(2b)) / sqrt(T) + 2b / (3*p^2) < 1/(2b)
    # <=> (1 - 1/(2b))^2 < T * (1/(2b) - 2b/(3*p^2))^2 with RHS bracket > 0
    tent_thresholds = [
        (2, 11, 10),
        (3, 29, 28),
        (4, 101, 50),
        (10, 367, 366),
    ]
    for b, p, exp_T in tent_thresholds:
        require(is_prime(p) and mult_order(b, p) == exp_T, f"Tent order mismatch b={b}, p={p}")
        lhs_term = Fraction(2 * b - 1, 2 * b)
        margin = Fraction(1, 2 * b) - Fraction(2 * b, 3 * p * p)
        require(margin > 0 and lhs_term * lhs_term < exp_T * margin * margin, f"Tent threshold failed b={b}, p={p}")
        checks += 1

    # 2e. Constructive finite-prefix certificate for the all-rational D^+ = 1 countermodel x* in base 2
    # Target 6 rationals (0, 1/3, 1/2, 2/3, 1/5, 1/7) on growing blocks
    targets = [
        Fraction(0, 1),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(1, 5),
        Fraction(1, 7),
    ]
    block_lens = [10, 30, 80, 200, 480, 1100]
    bits = []
    prefix_val = Fraction(0, 1)
    checkpoints = []
    cur_len = 0
    for idx_m, (r_m, L_m) in enumerate(zip(targets, block_lens), start=1):
        # z_m = {2^{cur_len} * (prefix_val + r_m)}, delta_m = {1 - z_m}
        z_m = frac_part((1 << cur_len) * (prefix_val + r_m))
        delta_m = frac_part(Fraction(1, 1) - z_m)
        blk_bits = base_digits_rat(delta_m, L_m, 2)
        bits.extend(blk_bits)
        # Update exact prefix_val
        blk_int = 0
        for bit in blk_bits:
            blk_int = (blk_int << 1) | bit
        cur_len += L_m
        prefix_val += Fraction(blk_int, 1 << cur_len)
        checkpoints.append((idx_m, r_m, cur_len, L_m))
    # Now evaluate x_star = prefix_val (any future tail adds <= 2^{-cur_len})
    # Check at each checkpoint N_m that D_{N_m}(x_star + r_m; 2) exceeds 1 - 2^{-m} - (N_{m-1}+m)/N_m
    # Specifically check empirical mass in [2^{-4}, 1 - 2^{-4}) is tiny!
    x_star = prefix_val
    countermodel_stats = []
    prev_N = 0
    for idx_m, r_m, N_m, L_m in checkpoints:
        u = frac_part(x_star + r_m)
        # Count hits in [2^{-idx_m}, 1 - 2^{-idx_m}) over 0 <= n < N_m
        eps = Fraction(1, 1 << idx_m)
        hits_mid = 0
        for _ in range(N_m):
            if eps <= u < Fraction(1, 1) - eps:
                hits_mid += 1
            u = frac_part(2 * u)
        disc_lb = (Fraction(1, 1) - 2 * eps) - Fraction(hits_mid, N_m)
        theory_lb = (Fraction(1, 1) - 2 * eps) - Fraction(prev_N + idx_m, N_m)
        require(disc_lb >= theory_lb, f"Countermodel x* lower bound failed at block {idx_m}")
        countermodel_stats.append((idx_m, r_m, N_m, disc_lb))
        prev_N = N_m
        checks += 1
    require(countermodel_stats[-1][3] > Fraction(1, 2), "Final countermodel checkpoint too small")
    checks += 1

    return checks, countermodel_stats


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Exact Signed A_1, A_2 Multi-Shift Coboundaries & Order-2 Transfer
# ---------------------------------------------------------------------------
def build_binary_auto(m, order):
    """Build exact doubling automaton for m translates x + k/m.
    order=1: 2m bins (s_n = (-1)^{d_n}), states = 2m * ord_m(2).
    order=2: 4m bins (sigma_n = (-1)^{d_n + d_{n+1}}), states = 4m * ord_m(2).
    """
    T = mult_order(2, m)
    B = (2 if order == 1 else 4) * m
    step_mult = 2 if order == 1 else 4
    pows = [pow(2, p, m) for p in range(T)]
    states = [(j, p) for j in range(B) for p in range(T)]
    idx = {s: i for i, s in enumerate(states)}
    adj = []
    sigs = []
    for j, p in states:
        np = (p + 1) % T
        adj.append((idx[((2 * j) % B, np)], idx[((2 * j + 1) % B, np)]))
        sv = []
        for k in range(m):
            shift = ((pows[p] * k) % m) * step_mult
            b = (j + shift) % B
            if order == 1:
                sv.append(1 if b < m else -1)
            else:
                sv.append(1 if (b < m or b >= 3 * m) else -1)
        sigs.append(tuple(sv))
    return states, adj, sigs, T


def solve_verify_coboundary(adj, w, bound_num, bound_den):
    """Bellman-Ford integer coboundary phi >= 0 verifying:
    bound_den * w[u] - bound_num <= phi[u] - phi[v] on every directed edge u -> v.
    """
    n = len(adj)
    phi = [0] * n
    for _ in range(n):
        changed = False
        for u in range(n):
            c = bound_num - bound_den * w[u]
            pu = phi[u]
            for v in adj[u]:
                if pu + c < phi[v]:
                    phi[v] = pu + c
                    changed = True
        if not changed:
            break
    mn = min(phi)
    phi = [val - mn for val in phi]
    edges_verified = 0
    for u in range(n):
        c = bound_num - bound_den * w[u]
        for v in adj[u]:
            require(phi[v] - phi[u] <= c, f"Coboundary edge violation {u} -> {v}")
            edges_verified += 1
    return phi, max(phi), edges_verified


def audit_theorem_3(constants):
    checks = 0

    # 3a. Exact 6-state 1-indicator coboundaries for A_1 at m = 3:
    # phi_+(j) = 2 if j in {4, 5} else 0; phi_-(j) = 2 if j in {0, 1} else 0.
    # For u in I_j = [j/6, (j+1)/6):
    # w_+(j) = s(u+1/3) + s(u+2/3) - s(u), w_-(j) = -w_+(j).
    def s_bin6(b):
        return 1 if (b % 6) < 3 else -1

    for j in range(6):
        w_plus = s_bin6(j + 2) + s_bin6(j + 4) - s_bin6(j)
        w_minus = -w_plus
        phi_p = 2 if j in (4, 5) else 0
        phi_m = 2 if j in (0, 1) else 0
        for nxt in ((2 * j) % 6, (2 * j + 1) % 6):
            phi_p_nxt = 2 if nxt in (4, 5) else 0
            phi_m_nxt = 2 if nxt in (0, 1) else 0
            require(w_plus - 1 <= phi_p - phi_p_nxt, f"m=3 A1 phi_+ failed at {j}->{nxt}")
            require(w_minus - 1 <= phi_m - phi_m_nxt, f"m=3 A1 phi_- failed at {j}->{nxt}")
            checks += 2

    # Verify |A_1(N; x)| + |A_1(N; x+1/3)| + |A_1(N; x+2/3)| <= 1 + 2/N on rationals & sharpness at x = 0
    for q in range(1, 25):
        for p in range(q):
            x = Fraction(p, q)
            N = 20
            tot = Fraction(0, 1)
            for k in range(3):
                digs = base_digits_rat(x + Fraction(k, 3), N, 2)
                a1 = Fraction(sum(1 if d == 0 else -1 for d in digs), N)
                tot += abs(a1)
            require(tot <= Fraction(1, 1) + Fraction(2, N), f"m=3 A1 bound failed at {p}/{q}")
            if p == 0 and q == 1:
                require(tot == Fraction(1, 1), "x=0 sharpness failed for m=3 A1")
            checks += 1

    # 3b. Exact 40-state (A_1) and 80-state (A_2) Bellman-Ford integer coboundaries at m = 5
    states1, adj1, sigs1, T1 = build_binary_auto(5, 1)
    require(len(states1) == 40 and T1 == 4, "A1 m=5 automaton size wrong")
    max_span_a1 = 0
    a1_edge_checks = 0
    for eps in sign_patterns_5():
        w = [3 * eps[0] * s[0] + sum(eps[k] * s[k] for k in range(1, 5)) for s in sigs1]
        _, span, ec = solve_verify_coboundary(adj1, w, 3, 1)
        if span > max_span_a1:
            max_span_a1 = span
        a1_edge_checks += ec
    require(max_span_a1 == 6, f"Expected A1 m=5 span 6, got {max_span_a1}")
    checks += a1_edge_checks

    states2, adj2, sigs2, T2 = build_binary_auto(5, 2)
    require(len(states2) == 80 and T2 == 4, "A2 m=5 automaton size wrong")
    max_span_a2 = 0
    a2_edge_checks = 0
    for eps in sign_patterns_5():
        w = [2 * eps[0] * s[0] + sum(eps[k] * s[k] for k in range(1, 5)) for s in sigs2]
        _, span, ec = solve_verify_coboundary(adj2, w, 2, 1)
        if span > max_span_a2:
            max_span_a2 = span
        a2_edge_checks += ec
    require(max_span_a2 == 8, f"Expected A2 m=5 span 8, got {max_span_a2}")
    checks += a2_edge_checks

    # Verify sharp witness x = 1/105 where all 5 translates simultaneously have |A_2| = 1/3
    expected_a2_105 = [
        Fraction(1, 3),
        Fraction(-1, 3),
        Fraction(-1, 3),
        Fraction(1, 3),
        Fraction(1, 3),
    ]
    for k in range(5):
        x_k = Fraction(1 + 21 * k, 105)
        # Exact period divides 12
        digs = base_digits_rat(x_k, 13, 2)
        require(digs[0] == digs[12], "x=1/105 period check failed")
        a2_val = Fraction(sum(1 if digs[n] == digs[n + 1] else -1 for n in range(12)), 12)
        require(a2_val == expected_a2_105[k], f"x=1/105 k={k} A2 mismatch")
        checks += 1

    # 3c. Order-3 exclusion exact interval check:
    # u in [0, 1/16) => u + r/5 in [1/5, 69/80) subset [1/8, 7/8)
    # u in [15/16, 1) => {u + r/5} in [11/80, 4/5) subset [1/8, 7/8)
    for r in (1, 2, 3, 4):
        lo_0 = Fraction(r, 5)
        hi_0 = Fraction(r, 5) + Fraction(1, 16)
        require(Fraction(1, 8) <= lo_0 and hi_0 <= Fraction(7, 8), "Order-3 0000 exclusion failed")
        lo_1 = Fraction(r, 5) - Fraction(1, 16)
        hi_1 = Fraction(r, 5)
        require(Fraction(1, 8) <= lo_1 and hi_1 <= Fraction(7, 8), "Order-3 1111 exclusion failed")
        checks += 2

    # Check all Theorem 3 bounds on certified prefixes of classical constants + Theta_3(1/2) & K_{2,2}
    # Build exact 160-bit prefixes of Theta_3(1/2) - 2 = sum_{n>=2} 2^{-(n^2 - 1)} and K_{2,2} = sum_{k>=0} 2^{-2^k}
    N_cls = 160
    theta_num = 0
    n_sq = 2
    while n_sq * n_sq - 1 <= N_cls:
        theta_num += 1 << (N_cls - (n_sq * n_sq - 1))
        n_sq += 1
    theta_lo = Fraction(theta_num, 1 << N_cls)
    theta_hi = Fraction(theta_num + 1, 1 << N_cls)

    kemp_num = 0
    pw = 1
    while pw <= N_cls:
        kemp_num += 1 << (N_cls - pw)
        pw <<= 1
    kemp_lo = Fraction(kemp_num, 1 << N_cls)
    kemp_hi = Fraction(kemp_num + 1, 1 << N_cls)

    all_targets = list(constants) + [("Theta_3(1/2)", theta_lo, theta_hi), ("K_{2,2}", kemp_lo, kemp_hi)]
    classical_summary = []
    for name, lo, hi in all_targets:
        N = 100
        d0 = certified_base_digits(lo, hi, 2, N + 3)
        c1_x = sum(d0[:N])
        c0_x = N - c1_x
        eta_x = Fraction(min(c0_x, c1_x), N)

        # m = 3 triple A_1 bound
        sum_a1_m3 = Fraction(0, 1)
        for k in range(3):
            dk = certified_base_digits(lo + Fraction(k, 3), hi + Fraction(k, 3), 2, N)
            a1_k = Fraction(sum(1 if b == 0 else -1 for b in dk), N)
            sum_a1_m3 += abs(a1_k)
        require(sum_a1_m3 <= Fraction(1, 1) + Fraction(2, N), f"Classical m=3 A1 failed on {name}")

        # m = 5 weighted A_1, weighted A_2, 2-bit word transfer, and order-3 exclusion
        a1_vals = []
        a2_vals = []
        w2_devs = {w: Fraction(0, 1) for w in (0, 1, 2, 3)}
        c1_n3 = sum(d0[: N + 3])
        c0_n3 = (N + 3) - c1_n3
        min_c01_n3 = min(c0_n3, c1_n3)
        for k in range(5):
            dk = certified_base_digits(lo + Fraction(k, 5), hi + Fraction(k, 5), 2, N + 2)
            a1_k = Fraction(sum(1 if dk[i] == 0 else -1 for i in range(N)), N)
            a2_k = Fraction(sum(1 if dk[i] == dk[i + 1] else -1 for i in range(N)), N)
            a1_vals.append(a1_k)
            a2_vals.append(a2_k)
            if k >= 1:
                for w in (0, 1, 2, 3):
                    cw = sum(1 for i in range(N) if (dk[i] * 2 + dk[i + 1]) == w)
                    w2_devs[w] += abs(Fraction(cw, N) - Fraction(1, 4))
                c000_111 = sum(1 for i in range(N) if dk[i] == dk[i + 1] == dk[i + 2])
                require(c000_111 <= 4 * min_c01_n3, f"Order-3 exclusion failed on {name} k={k}")
        require(
            3 * abs(a1_vals[0]) + sum(abs(v) for v in a1_vals[1:]) <= Fraction(3, 1) + Fraction(6, N),
            f"Classical m=5 A1 failed on {name}",
        )
        require(
            2 * abs(a2_vals[0]) + sum(abs(v) for v in a2_vals[1:]) <= Fraction(2, 1) + Fraction(8, N),
            f"Classical m=5 A2 failed on {name}",
        )
        require(
            fdiv(sum(abs(v) for v in a2_vals), 5) <= Fraction(1, 3) + Fraction(4, 3 * N),
            f"Classical m=5 avg A2 failed on {name}",
        )
        for w in (0, 1, 2, 3):
            require(w2_devs[w] <= 5 * eta_x + Fraction(9, N), f"2-bit word transfer failed on {name} w={w}")
        classical_summary.append((name, sum_a1_m3, fdiv(sum(abs(v) for v in a2_vals), 5)))
        checks += 10

    # Verify E(2^k) exact integer thresholds from GF-36's f_1 <= 29/(20k):
    # E(2^k) + 1/3 order-2 nonnormal: 29/(5k) < 1/2 <=> k >= 12
    require(Fraction(29, 5 * 11) > Fraction(1, 2) and Fraction(29, 5 * 12) < Fraction(1, 2), "E(2^k)+1/3 k=12 failed")
    # E(2^k) + j/5 order-3 nonnormal: 29/(5k) < 1/4 <=> k >= 24
    require(Fraction(29, 5 * 23) > Fraction(1, 4) and Fraction(29, 5 * 24) < Fraction(1, 4), "E(2^k)+j/5 k=24 failed")
    checks += 2

    return checks, max_span_a1, max_span_a2, classical_summary


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 — Exact All-Base Run-to-Zero Law & Inverse Digit Avoidance
# ---------------------------------------------------------------------------
def audit_theorem_4(constants):
    checks = 0

    # 4a. Exact interval-disjointness algebra for b = 2..20
    for b in range(2, 21):
        split = Fraction(1, b * (b - 1))
        # Upper run-to-zero: Case A lands in [split, 1/b), Case B lands in [0, split)
        require(Fraction(0, 1) < split and split <= Fraction(1, b), f"Run-to-zero split wrong at b={b}")
        # Check boundary endpoints: (b-1)/b + 1/(b-1) - 1 == split
        require(Fraction(b - 1, b) + Fraction(1, b - 1) - Fraction(1, 1) == split, "Case A lower endpoint wrong")
        # Check Case A upper: (b-1)/b + (b-2)/(b*(b-1)) + 1/(b-1) - 1 == 1/b
        require(
            Fraction(b - 1, b) + Fraction(b - 2, b * (b - 1)) + Fraction(1, b - 1) - Fraction(1, 1) == Fraction(1, b),
            "Case A upper endpoint wrong",
        )
        # Zero-run-to-top: Case A lands in [(b-1)/b, 1 - split), Case B lands in [1 - split, 1)
        require(Fraction(b - 1, b) <= Fraction(1, 1) - split and Fraction(1, 1) - split < Fraction(1, 1), "Zero-run split wrong")
        checks += 4

    # 4b. Exhaustive rational-orbit verification of BOTH inequalities across bases 2, 3, 4, 5, 10
    tight_top = 0
    tight_zero = 0
    for b in (2, 3, 4, 5, 10):
        sh = Fraction(1, b - 1)
        for q in range(1, 25):
            for p in range(q):
                x = Fraction(p, q)
                N = 20
                dx = base_digits_rat(x, N + 1, b)
                dy_plus = base_digits_rat(x + sh, N + 1, b)
                dy_minus = base_digits_rat(x - sh, N + 1, b)
                R_top = sum(1 for n in range(N) if dx[n] == b - 1 and dx[n + 1] != b - 1)
                C0_plus = sum(1 for n in range(N + 1) if dy_plus[n] == 0)
                require(R_top <= C0_plus, f"R_{{b-1}} <= C_0 failed b={b}, {p}/{q}")
                if R_top == C0_plus and R_top > 0:
                    tight_top += 1

                R_zero = sum(1 for n in range(N) if dx[n] == 0 and dx[n + 1] != 0)
                Ctop_minus = sum(1 for n in range(N + 1) if dy_minus[n] == b - 1)
                require(R_zero <= Ctop_minus, f"R_0 <= C_{{b-1}} failed b={b}, {p}/{q}")
                if R_zero == Ctop_minus and R_zero > 0:
                    tight_zero += 1
                checks += 2

    # Verify on certified prefixes of classical constants in bases 3, 4, 10
    for name, lo, hi in constants:
        for b in (3, 4, 10):
            N = 45
            sh = Fraction(1, b - 1)
            dx = certified_base_digits(lo, hi, b, N + 1)
            dy_p = certified_base_digits(lo + sh, hi + sh, b, N + 1)
            dy_m = certified_base_digits(lo - sh, hi - sh, b, N + 1)
            R_top = sum(1 for n in range(N) if dx[n] == b - 1 and dx[n + 1] != b - 1)
            C0_p = sum(1 for n in range(N + 1) if dy_p[n] == 0)
            R_zero = sum(1 for n in range(N) if dx[n] == 0 and dx[n + 1] != 0)
            Ctop_m = sum(1 for n in range(N + 1) if dy_m[n] == b - 1)
            require(R_top <= C0_p and R_zero <= Ctop_m, f"Classical run-to-zero failed {name} b={b}")
            checks += 2

    # 4c. Carry-automaton verification of inverse digit-avoidance cascade for b = 3..10:
    # Over a_n in {1, ..., b-1}, incoming carry c_in in {0, 1}:
    # Adding 1/(b-1) = 0.111..._b gives digit (a_n + 1 + c_in) mod b, carry_out = (a_n + 1 + c_in) // b.
    # Verify that the ONLY non-zero-output transition producing carry_out == 1 is (c_in=1, a_n=b-1).
    for b in range(3, 11):
        carry1_nonzero_edges = []
        for c_in in (0, 1):
            for a_n in range(1, b):
                s = a_n + 1 + c_in
                c_out = s // b
                d_out = s % b
                if d_out != 0 and c_out == 1:
                    carry1_nonzero_edges.append((c_in, a_n, d_out))
        require(carry1_nonzero_edges == [(1, b - 1, 1)], f"Carry-1 uniqueness failed at b={b}")
        checks += 1

    # 4d. Base-4 / base-2 OB-12 structural coupling check on exact finite witnesses:
    # Witness 1: periodic base-4 string over {1, 2, 3} -> period 6 word (1, 2, 3, 2, 1, 3)
    w_q = 4 ** 6 - 1
    w_num = 0
    w_pat = (1, 2, 3, 2, 1, 3)
    for d in w_pat:
        w_num = w_num * 4 + d
    x_zf = Fraction(w_num, w_q)
    N4 = 60
    d4_x = base_digits_rat(x_zf, N4 + 1, 4)
    d4_2x = base_digits_rat(2 * x_zf, N4, 4)
    d4_xm = base_digits_rat(x_zf - Fraction(1, 3), N4, 4)
    d2_x = base_digits_rat(x_zf, 2 * N4, 2)
    d2_xm = base_digits_rat(x_zf - Fraction(1, 3), 2 * N4, 2)
    require(0 not in d4_x, "Witness 1 not base-4 zero-free")
    require(3 not in d4_xm, "x_zf - 1/3 should omit base-4 digit 3")
    # No overlapping binary 000 in x_zf and no overlapping binary 111 in x_zf - 1/3
    require(all(not (d2_x[i] == d2_x[i + 1] == d2_x[i + 2] == 0) for i in range(2 * N4 - 2)), "000 found in x_zf")
    require(all(not (d2_xm[i] == d2_xm[i + 1] == d2_xm[i + 2] == 1) for i in range(2 * N4 - 2)), "111 found in x_zf-1/3")
    # Exact 2x zero-count identity: d_n^{(4)}(2x) == 0 iff (d_n(x), d_{n+1}(x)) == (2, 1)
    for i in range(N4):
        require((d4_2x[i] == 0) == (d4_x[i] == 2 and d4_x[i + 1] == 1), f"2x zero identity failed at {i}")
        checks += 1

    # Witness 2: periodic base-4 string over {1, 2} (both x and x+1/3 omit 0) -> (1, 2, 1, 1, 2, 2)
    w2_num = 0
    for d in (1, 2, 1, 1, 2, 2):
        w2_num = w2_num * 4 + d
    x_zf2 = Fraction(w2_num, w_q)
    d4_a = base_digits_rat(x_zf2, N4, 4)
    d4_b = base_digits_rat(x_zf2 + Fraction(1, 3), N4, 4)
    d4_c = base_digits_rat(x_zf2 + Fraction(2, 3), N4, 4)
    for i in range(N4):
        require(d4_b[i] == d4_a[i] + 1 and d4_c[i] == d4_a[i] - 1, f"Carry-free cascade failed at {i}")
        checks += 1

    return checks, tight_top, tight_zero


def main():
    ast_nodes, script_sha = audit_self_ast()
    constants = build_classical_constants()

    c1, zero_slack = audit_theorem_1()
    c2, cm_stats = audit_theorem_2()
    c3, span_a1, span_a2, cls_sum = audit_theorem_3(constants)
    c4, tight_top, tight_zero = audit_theorem_4(constants)
    total = c1 + c2 + c3 + c4

    print("Phase 53 Lane W1-W (Protected Wildcard) Exact Zero-Float Verifier")
    print(f"Audit 0 (Self-AST): PASS ({ast_nodes} AST nodes; zero floats, zero ast.Div, zero assert)")
    print(f"Script SHA-256: {script_sha}")
    print(f"Audit 1 (Theorem 1 - Sharp Universal Pair Discrepancy b/(b+1)): PASS ({c1} checks)")
    print(
        f"  Zero-slack thresholds N_0(b): b=4->{zero_slack[4]}, b=5->{zero_slack[5]}, "
        f"b=10->{zero_slack[10]}, max_{{b>=4}}={max(zero_slack.values())}"
    )
    print(f"Audit 2 (Theorem 2 - Weyl-Parseval-LeVeque, p=11 Sharpness, Tent Kernel, x*): PASS ({c2} checks)")
    print("  Base-2 sharp prime p=11: p=3->2/3, p=5->11/20 (at 1/15), p=7->4/7; p=11->Phi=13/121 < 1/8")
    print("  Full-alphabet LeVeque primes: b=2->11 (2-bit->67), b=3->29, b=4->131, b=10->1019")
    print("  Tent-Kernel O(T^{-1/2}) primes: b=2->11, b=3->29, b=4->101, b=10->367")
    print(
        "  All-rational D^+=1 prefix checkpoints: "
        + ", ".join(f"m={m}(r={r},N={N}):D>={lb}" for m, r, N, lb in cm_stats)
    )
    print(f"Audit 3 (Theorem 3 - Signed A_1/A_2 Coboundaries & Order-2 Transfer): PASS ({c3} checks)")
    print(f"  m=5 Bellman-Ford coboundary spans (all 32 sign patterns): A_1(40st)->{span_a1}, A_2(80st)->{span_a2}")
    print("  Sharp A_2 constant 1/3 attained simultaneously across all 5 translates at x=1/105")
    print(
        "  Classical N=100 prefix checks: "
        + "; ".join(f"{nm}:sum|A1|_3={s1},avg|A2|_5={s2}" for nm, s1, s2 in cls_sum)
    )
    print(f"Audit 4 (Theorem 4 - All-Base Run-to-Zero & Inverse Digit Avoidance): PASS ({c4} checks)")
    print(f"  Rational tightness counts (R==C>0): top-run={tight_top}, zero-run={tight_zero}")
    print(f"TOTAL EXACT CHECKS PASSED: {total}")


if __name__ == "__main__":
    main()
