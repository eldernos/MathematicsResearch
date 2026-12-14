"""Phase 68 Workstream E1-E2: Exact zero-float verification of transfer obstructions,
joint multi-window carry entropy, shared-hidden-variable countermodels, and
representation search for ln 2, pi, and E_2^4.

Portable standalone script (relative paths only, Python stdlib only, exact int/Fraction).
Run with:
    python3 -I -B transfer.py
    python3 -I -B -O transfer.py
"""

import ast
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def emit(*items):
    sys.stdout.buffer.write((" ".join(map(str, items)) + "\n").encode("ascii"))


def audit_source(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("forbidden literal")
        if getattr(node, "id", None) in forbidden or getattr(node, "attr", None) in forbidden:
            raise ValueError("forbidden name")
        if isinstance(node, ast.alias) and node.name.split(".")[-1] in forbidden:
            raise ValueError("forbidden import")


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("negative fixture accepted")


def fpow(frac, exp):
    check(exp >= 0, "negative exponent")
    return Fraction(pow(frac.numerator, exp), pow(frac.denominator, exp))


def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def factorize(n):
    check(n >= 1, "factorize input")
    res = {}
    while n % 2 == 0:
        res[2] = res.get(2, 0) + 1
        n //= 2
    p = 3
    while p * p <= n:
        while n % p == 0:
            res[p] = res.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def v_p(n, p):
    check(n != 0 and p >= 2, "valuation input")
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def tau_n(n):
    prod_val = 1
    for e in factorize(n).values():
        prod_val *= (e + 1)
    return prod_val


# ---------------------------------------------------------------------------
# 1. Exact Carry-Set Cardinality Theorem: Interior vs Outer Digits (Thm 1.2)
# ---------------------------------------------------------------------------
def verify_carry_set_cardinalities():
    checks = 0
    for b, max_ell in ((3, 6), (4, 4), (5, 3)):
        for d_star in range(b):
            allowed = tuple(d for d in range(b) if d != d_star)
            is_outer = (d_star == 0 or d_star == b - 1)
            for ell in range(1, max_ell + 1):
                mod = pow(b, ell)
                # Build A^ell exactly
                words = [0]
                for _ in range(ell):
                    words = [w * b + d for w in words for d in allowed]
                a_set = set(words)
                check(len(a_set) == pow(b - 1, ell), "A^ell cardinality")

                # k = 2 (standard 2-summand carry c in {0, 1})
                v2 = a_set | {(w - 1) % mod for w in a_set}
                if is_outer:
                    expected = b * pow(b - 1, ell - 1)
                else:
                    expected = (pow(b - 1, ell + 1) - 1) // (b - 2)
                check(len(v2) == expected, f"V_ell mismatch b={b} d={d_star} ell={ell}")
                checks += 1

                # Record k = 1..4 protected counts for base 3 middle trit
                if b == 3 and d_star == 1 and ell == 2:
                    prot = []
                    for k in range(1, 5):
                        vk = set()
                        for c in range(k):
                            vk |= {(w - c) % mod for w in a_set}
                        prot.append(mod - len(vk))
                    check(prot == [5, 2, 1, 0], "base-3 middle trit ell=2 protected counts")
                    checks += 1
    emit("carry_sets", "checks=", checks, "outer=b*(b-1)^(L-1)", "interior=((b-1)^(L+1)-1)/(b-2)")
    return checks


# ---------------------------------------------------------------------------
# 2. Exact Joint Multi-Window Carry Entropy & Shared-Hidden-Variable Models
# ---------------------------------------------------------------------------
def prod_c_pow_c(counter):
    res = 1
    for c in counter.values():
        res *= pow(c, c)
    return res


def exact_stoneham_3_5_trits(num_trits):
    """Certified ternary digits of S = 2 * alpha(3, 5) = sum_{j>=1} 2 / (5^j * 3^{5^j})."""
    check(num_trits >= 1, "num_trits")
    # Include all terms with 5^j <= num_trits + 20
    low = Fraction(0)
    j = 1
    while pow(5, j) <= num_trits + 20:
        m = pow(5, j)
        low += Fraction(2, m * pow(3, m))
        j += 1
    # Tail bound: sum_{i >= j} 2 / (5^i * 3^{5^i}) < 2 / (5^j * 3^{5^j}) * 2 = 4 / (5^j * 3^{5^j})
    m_tail = pow(5, j)
    high = low + Fraction(4, m_tail * pow(3, m_tail))
    scale = pow(3, num_trits)
    q_low = (low * scale).numerator // (low * scale).denominator
    q_high = (high * scale).numerator // (high * scale).denominator
    check(q_low == q_high, "Stoneham ternary certification boundary")
    trits = []
    val = q_low
    for _ in range(num_trits):
        trits.append(val % 3)
        val //= 3
    check(val == 0, "Stoneham integer part zero")
    trits.reverse()
    return trits, low, high


def verify_joint_entropy_and_countermodels():
    checks = 0
    # (A) Certified first 160 trits of S = 2 * alpha(3, 5)
    trits_s, s_low, s_high = exact_stoneham_3_5_trits(160)
    check(len(trits_s) == 160, "trit length")
    check(trits_s.count(1) > 0, "Stoneham core contains trit 1")
    checks += 2

    # Deterministic zero-carry avoider R_zc: r_j = 1 if s_j == 1 else 0
    trits_r = [1 if s == 1 else 0 for s in trits_s]
    trits_x = [s + r for s, r in zip(trits_s, trits_r)]
    check(all(x in (0, 2) for x in trits_x), "zero-carry sum omits trit 1")
    # Verify exact rational sum S_160 + R_160 == X_160 with ZERO carries
    val_s = sum(d * pow(3, 159 - i) for i, d in enumerate(trits_s))
    val_r = sum(d * pow(3, 159 - i) for i, d in enumerate(trits_r))
    val_x = sum(d * pow(3, 159 - i) for i, d in enumerate(trits_x))
    check(val_s + val_r == val_x, "exact carry-free addition")
    checks += 2

    # Multi-window exact Shannon conservation identity on M=2 dilated windows (ell=2)
    # Sample n in {0, ..., N-1} with M=2 windows at positions n and n+3, length ell=2
    ell = 2
    mod = pow(3, ell)
    n_samples = 120
    c_s, c_r, c_x, c_rc, c_src, c_xrc = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    for n in range(n_samples):
        s1 = trits_s[n] * 3 + trits_s[n + 1]
        s2 = trits_s[n + 3] * 3 + trits_s[n + 4]
        r1 = trits_r[n] * 3 + trits_r[n + 1]
        r2 = trits_r[n + 3] * 3 + trits_r[n + 4]
        x1 = (s1 + r1) % mod
        x2 = (s2 + r2) % mod
        c1, c2 = 0, 0
        check(x1 == trits_x[n] * 3 + trits_x[n + 1], "x1 match")
        check(x2 == trits_x[n + 3] * 3 + trits_x[n + 4], "x2 match")
        sv, rv, xv, cv = (s1, s2), (r1, r2), (x1, x2), (c1, c2)
        c_s[sv] += 1
        c_r[rv] += 1
        c_x[xv] += 1
        c_rc[(rv, cv)] += 1
        c_src[(sv, rv, cv)] += 1
        c_xrc[(xv, rv, cv)] += 1
    # Exact exponentiated conservation: Pi(S, R, C) == Pi(X, R, C)
    pi_s = prod_c_pow_c(c_s)
    pi_x = prod_c_pow_c(c_x)
    pi_rc = prod_c_pow_c(c_rc)
    pi_src = prod_c_pow_c(c_src)
    pi_xrc = prod_c_pow_c(c_xrc)
    check(pi_src == pi_xrc, "exact joint entropy conservation identity")
    # Exact subadditivity inequality: H(X) + H(R,C) >= H(S) <=> N^N * Pi(S) >= Pi(X) * Pi(R,C)
    n_pow_n = pow(n_samples, n_samples)
    check(n_pow_n * pi_s >= pi_x * pi_rc, "exact multi-window entropy inequality")
    # Since X avoids trit 1 everywhere: H(X) <= M*ell = 4 bits <=> N^N <= 2^(N*4) * Pi(X)
    check(n_pow_n <= pow(2, n_samples * 4) * pi_x, "avoiding X respects 1-bit/trit ceiling")
    checks += 3

    # (B) Exact capacity-achieving shared-hidden-variable countermodel in base 4, A={0,2}, M=2, ell=1
    # Uniform S=(s1,s2) on (Z/4Z)^2 (16 states, H(S)=4 bits).
    # Single hidden variable W = (s1 mod 2, s2 mod 2) in {0,1}^2 (4 states, H(W)=2 bits = M*ell*log2(4/2)).
    # Set R = (s1 mod 2, s2 mod 2), carry C = (0, 0). Then X = S + R mod 4 lies in {0,2}^2!
    # Check: H(X) = 2 bits (uniform on {0,2}^2), H(R,C) = 2 bits, I(X; R,C) = 0, exact equality H(X) = H(S) - H(R,C)!
    b4_s, b4_x, b4_rc, b4_xrc = Counter(), Counter(), Counter(), Counter()
    for s1 in range(4):
        for s2 in range(4):
            w1, w2 = s1 % 2, s2 % 2
            r1, r2 = w1, w2
            x1, x2 = (s1 + r1) % 4, (s2 + r2) % 4
            check(x1 in (0, 2) and x2 in (0, 2), "base-4 countermodel avoids {1,3}")
            b4_s[(s1, s2)] += 1
            b4_x[(x1, x2)] += 1
            b4_rc[((r1, r2), (0, 0))] += 1
            b4_xrc[((x1, x2), (r1, r2), (0, 0))] += 1
    n16 = 16
    check(pow(n16, n16) * prod_c_pow_c(b4_s) == prod_c_pow_c(b4_x) * prod_c_pow_c(b4_rc),
          "exact attainment of multi-window entropy floor H(R,C)=H(S)-H(X)")
    check(prod_c_pow_c(b4_xrc) * pow(n16, n16) == prod_c_pow_c(b4_x) * prod_c_pow_c(b4_rc),
          "exact independence I(X; R,C)=0 in capacity-achieving countermodel")
    checks += 2

    # (C) Subsum cancellation countermodel in base 3, M=2, ell=1:
    # Two independent uniform base-3 cores S1, S2 on (Z/3Z)^2 (81 states); S1+S2 mod 3 is uniform on (Z/3Z)^2.
    # Add shared remainder R = f(S1+S2) with zero carry: X = S1 + S2 + R mod 3 in {0,2}^2!
    sub_s1, sub_s2, sub_sum, sub_x = Counter(), Counter(), Counter(), Counter()
    for a1 in range(3):
        for a2 in range(3):
            for b1 in range(3):
                for b2 in range(3):
                    u1, u2 = (a1 + b1) % 3, (a2 + b2) % 3
                    r1 = 1 if u1 == 1 else 0
                    r2 = 1 if u2 == 1 else 0
                    x1, x2 = (u1 + r1) % 3, (u2 + r2) % 3
                    check(x1 in (0, 2) and x2 in (0, 2), "subsum cancellation avoids trit 1")
                    sub_s1[(a1, a2)] += 1
                    sub_s2[(b1, b2)] += 1
                    sub_sum[(u1, u2)] += 1
                    sub_x[(x1, x2)] += 1
    check(len(sub_s1) == 9 and set(sub_s1.values()) == {9}, "S1 uniform")
    check(len(sub_s2) == 9 and set(sub_s2.values()) == {9}, "S2 uniform")
    check(len(sub_sum) == 9 and set(sub_sum.values()) == {9}, "S1+S2 uniform")
    check(len(sub_x) == 4, "final sum X supported strictly on {0,2}^2")
    checks += 4

    emit("joint_entropy", "checks=", checks, "stoneham_1s=", trits_s.count(1), "exact_conservation=OK")
    return checks


# ---------------------------------------------------------------------------
# 3. E1 Second Non-Lambert Candidate: BC-31 Euler's Fourth Power E_2^4
# ---------------------------------------------------------------------------
def compute_e2_fourth_coeffs(max_n):
    """Exact coefficients a_4(n) = [q^n] prod_{k>=1} (1 - q^k)^4 for 0 <= n <= max_n."""
    poly = [0] * (max_n + 1)
    poly[0] = 1
    # Multiply by (1 - q^k)^4 = 1 - 4q^k + 6q^{2k} - 4q^{3k} + q^{4k}
    for k in range(1, max_n + 1):
        for n in range(max_n, k - 1, -1):
            v = poly[n] - 4 * poly[n - k]
            if n >= 2 * k:
                v += 6 * poly[n - 2 * k]
            if n >= 3 * k:
                v -= 4 * poly[n - 3 * k]
            if n >= 4 * k:
                v += poly[n - 4 * k]
            poly[n] = v
    return poly


def cm_prime_coeff(p):
    """Exact Hecke eigenvalue c(p) of eta(6*tau)^4 for prime p >= 5."""
    if p % 3 == 2:
        return 0
    # Find unique a^2 + 3*b^2 = p with a = 1 (mod 3), b > 0
    found = None
    b = 1
    while 3 * b * b < p:
        rem = p - 3 * b * b
        a0 = isqrt(rem)
        if a0 * a0 == rem:
            for a in (a0, -a0):
                if a % 3 == 1:
                    check(found is None, "unique CM representation")
                    found = 2 * a
        b += 1
    check(found is not None, f"CM representation missing for p={p}")
    return found


def verify_e2_fourth():
    checks = 0
    max_n = 500
    a4 = compute_e2_fourth_coeffs(max_n)
    # Map c(6n+1) = a4[n]
    c_map = {6 * n + 1: a4[n] for n in range(max_n + 1)}
    check(c_map[1] == 1 and c_map[7] == -4 and c_map[13] == 2 and c_map[19] == 8 and c_map[25] == -5,
          "initial E_2^4 coefficients")
    checks += 1

    # Verify prime formula for all primes p = 6n+1 <= 3001 and p^2 for p = 2 (mod 3)
    distinct_prime_vals = set()
    max_abs_cp = 0
    for m, val in c_map.items():
        if m == 1:
            continue
        if is_prime(m):
            expected = cm_prime_coeff(m)
            check(val == expected, f"CM prime formula at p={m}")
            distinct_prime_vals.add(val)
            if abs(val) > max_abs_cp:
                max_abs_cp = abs(val)
            checks += 1
        # Verify exact Deligne/CM bound: c(m)^2 <= tau(m)^2 * m
        t_m = tau_n(m)
        check(val * val <= t_m * t_m * m, f"CM magnitude bound at m={m}")
        checks += 1

    # Verify Hecke multiplicativity c(m1*m2) = c(m1)*c(m2) for coprime m1, m2 = 1 (mod 6)
    m_keys = sorted(c_map.keys())
    mult_checks = 0
    for m1 in m_keys:
        if m1 == 1:
            continue
        for m2 in m_keys:
            if m2 < m1:
                continue
            prod_m = m1 * m2
            if prod_m > 6 * max_n + 1:
                break
            if gcd(m1, m2) == 1:
                check(c_map[prod_m] == c_map[m1] * c_map[m2], f"multiplicativity {m1}*{m2}")
                mult_checks += 1
    checks += mult_checks

    # Verify p^2 recurrence c(p^2) = c(p)^2 - p for all primes p >= 5 with p^2 <= 3001
    p2_checks = 0
    for p in range(5, isqrt(6 * max_n + 1) + 1):
        if is_prime(p):
            cp = cm_prime_coeff(p)
            check(c_map[p * p] == cp * cp - p, f"p^2 recurrence at p={p}")
            p2_checks += 1
    checks += p2_checks

    # Verify exact vanishing criterion: every m = 6n+1 with odd v_p(m) for some p = 2 (mod 3) has c(m) == 0
    zero_from_p2mod3 = 0
    for n in range(1, max_n + 1):
        m = 6 * n + 1
        fac = factorize(m)
        if any(p % 3 == 2 and e % 2 == 1 for p, e in fac.items()):
            check(a4[n] == 0, f"expected zero from p=2 mod 3 at m={m}")
            zero_from_p2mod3 += 1
    checks += zero_from_p2mod3

    # Measure exact support sparsity vs binary burst overlap on 0 <= n <= 500
    nonzero_n = [n for n in range(max_n + 1) if a4[n] != 0]
    # Each nonzero a4[n] * 2^{-n} spans bit columns [n - (bit_length - 1), n]
    coverage = Counter()
    for n in nonzero_n:
        bl = abs(a4[n]).bit_length()
        for col in range(max(0, n - bl + 1), n + 1):
            coverage[col] += 1
    # Check overlap on interior band [50, 450]
    band_cov = [coverage[col] for col in range(50, 451)]
    min_cov = min(band_cov)
    max_cov = max(band_cov)
    sum_cov = sum(band_cov)
    check(zero_from_p2mod3 > 150, "substantial zeros forced by p = 2 mod 3")
    check(min_cov >= 1 and sum_cov > 2 * len(band_cov), "overlapping bursts average > 2 per bit")
    check(len(distinct_prime_vals) >= 30, "unbounded distinct active prime values")
    checks += 3

    emit("e2_fourth", "checks=", checks, "nonzero_501=", len(nonzero_n),
         "zeros_p2mod3=", zero_from_p2mod3,
         "distinct_c_p=", len(distinct_prime_vals), "max_abs_cp=", max_abs_cp,
         "overlap_band_min_max=", f"{min_cov}/{max_cov}", "sum_cov=", sum_cov)
    return checks


# ---------------------------------------------------------------------------
# 4. E2 Representation Search, Universal alpha > 0, Carry Invariance & s-Cut Obstruction
# ---------------------------------------------------------------------------
PHASE42_WITNESS = (
    (11, -15, 2, -2798), (10, -7, 2, -2927), (11, -11, 2, 765), (8, -1, 2, 693),
    (11, -1, 2, -1335),  (10, 1, 2, -2100),  (9, 1, 2, 2798),   (11, 7, 2, -1335),
    (11, 9, 2, 724),     (10, 5, 2, -2093),  (11, 11, 2, -2927),(7, 1, 2, -1335),
    (16, -3, 1, 1448),   (21, -59, 1, -683), (22, -37, 1, -1448),(19, -3, 1, -765),
    (18, 1, 1, -1448),   (22, 21, 1, -1417), (19, 11, 1, 1335), (17, 3, 1, 3481),
    (17, 5, 1, 2100),    (20, 41, 1, 1448),  (21, 117, 1, 1448),(14, 1, 1, 2927),
)


def verify_phase42_and_representations():
    checks = 0
    # (A) Verify 2-node signed identity: ln 2 = -2*ln(1 - 1/4) + ln(1 + 1/8)
    # Equivalent to (1 - 1/4)^{-2} * (1 + 1/8)^1 == 2
    lhs_2node = fpow(Fraction(4, 3), 2) * Fraction(9, 8)
    check(lhs_2node == Fraction(2, 1), "2-node exact identity")
    checks += 1

    # (B) Verify Phase 42 24-node searched witness by prime valuation vector
    val_sum = Counter()
    first_moment_h2 = Fraction(0)
    c2_endpoint = Fraction(0)
    l1_weights = 0
    max_abs_x = Fraction(0)
    m1_bound = Fraction(0)
    for k, j, h, a in PHASE42_WITNESS:
        x = Fraction(j, pow(2, k))
        r = Fraction(1) + x
        check(r > 0 and abs(x) < 1, "valid log node")
        for p, e in factorize(r.numerator).items():
            val_sum[p] += a * e
        for p, e in factorize(r.denominator).items():
            val_sum[p] -= a * e
        if h == 2:
            first_moment_h2 += a * x
        if k * h == 22:
            c2_endpoint += Fraction(a, h)
        l1_weights += abs(a)
        if abs(x) > max_abs_x:
            max_abs_x = abs(x)
        m1_bound += Fraction(abs(a), 1) * Fraction(1, Fraction(1) - abs(x))
    for p, total_e in val_sum.items():
        if p == 2:
            check(total_e == 1, "2-adic valuation of 24-node product == 1")
        else:
            check(total_e == 0, f"odd prime {p} valuation == 0")
    check(first_moment_h2 == 0, "Phase 42 top-group first moment vanishes")
    check(c2_endpoint == Fraction(-6318, 1), "Phase 42 binary depth endpoint C_2 == -6318")
    check(l1_weights == 41778, "Phase 42 L1 weight norm == 41778")
    checks += 4

    # (C) Verify Universal Positive Odd-Denominator Bound (Theorem 2A):
    # For Phase 42 witness, verify explicit t_0 = 1/3 gives |R(t) - ln 2| < 1/3 < (ln 2)/2
    # At t <= 1/3, floor(h_i / t) >= 3 * h_i, so tail <= sum |a_i| * |x_i|^{3*h_i+1} / ((3*h_i+1)*(1-|x_i|))
    tail_at_third = Fraction(0)
    for k, j, h, a in PHASE42_WITNESS:
        x = Fraction(j, pow(2, k))
        m_cut = 3 * h
        term = Fraction(abs(a), m_cut + 1) * fpow(abs(x), m_cut + 1) * Fraction(1, Fraction(1) - abs(x))
        tail_at_third += term
    # Note ln 2 > 2/3, so (ln 2)/2 > 1/3
    check(tail_at_third < Fraction(1, 3), "Phase 42 universal lower band t_0=1/3 certified")
    # Even at t = 1, check Phase 42's tighter bound:
    tail_at_one = Fraction(0)
    for k, j, h, a in PHASE42_WITNESS:
        x = Fraction(j, pow(2, k))
        term = Fraction(abs(a), h + 1) * fpow(abs(x), h + 1) * Fraction(1, Fraction(1) - abs(x))
        tail_at_one += term
    check(tail_at_one < Fraction(1, 3), "Phase 42 tail at t=1 < 1/3 < (ln 2)/2")
    checks += 2

    emit("representations", "checks=", checks, "p42_L1=", l1_weights,
         "p42_C2=", c2_endpoint, "tail_t1_lt_1_3=OK")
    return checks


def ln2_enclosure(terms_atanh):
    """Exact rational enclosure [L, U] for ln 2 = sum_{k>=0} 2 / ((2k+1)*3^{2k+1})."""
    s = Fraction(0)
    for k in range(terms_atanh):
        m = 2 * k + 1
        s += Fraction(2, m * pow(3, m))
    m_next = 2 * terms_atanh + 1
    low = s + Fraction(2, m_next * pow(3, m_next))
    high = s + Fraction(9, 4 * m_next * pow(3, m_next))
    return low, high


def pi_bbp_term(k):
    t = 8 * k
    return (Fraction(4, t + 1) - Fraction(2, t + 4)
            - Fraction(1, t + 5) - Fraction(1, t + 6))


def pi_bbp_enclosure(terms):
    s = Fraction(0)
    for k in range(terms):
        s += pi_bbp_term(k) * Fraction(1, pow(16, k))
    # Tail: sum_{u>=0} 16^{-(terms+u)} c_{terms+u} < 16^{-terms} * 1 / ((8*terms+1)*(8*terms+4)) * 16/15?
    # Simpler exact positive bound: c_k = 6/((8k+1)(8k+4)) + 4/((8k+1)(8k+5)) + 5/((8k+1)(8k+6))
    # < 15 / ((8k+1)(8k+4)), sum_{u>=0} 16^{-u} = 16/15, so tail < 16 / (16^terms * (8*terms+1)*(8*terms+4)).
    low = s + pi_bbp_term(terms) * Fraction(1, pow(16, terms))
    high = s + Fraction(16, pow(16, terms) * (8 * terms + 1) * (8 * terms + 4))
    return low, high


def verify_carry_invariant_positions():
    checks = 0
    # (A) Ternary ln 2 = 2*atanh(1/3) at odd cuts N = 2m + 1, m = 1..50
    ln2_l, ln2_u = ln2_enclosure(80)
    sign_inv = 0
    trit1_inv = 0
    trit2_inv = 0
    trit1_hits = 0
    h_n = Fraction(0)
    for m in range(51):
        n_cut = 2 * m + 1
        # Update H_{2m+1} from H_{2m-1}: multiply by 9 and add 2/(2m+1)
        if m == 0:
            h_n = Fraction(2, 1)
        else:
            h_n = h_n * 9 + Fraction(2, n_cut)
        if m == 0:
            continue
        tau_l = Fraction(2, 9 * (n_cut + 2))
        tau_u = Fraction(1, 4 * (n_cut + 2))
        # Verify exact enclosure against independent 80-term ln 2 enclosure
        true_l = pow(3, n_cut) * ln2_l
        true_u = pow(3, n_cut) * ln2_u
        check(h_n + tau_l < true_l and true_u < h_n + tau_u, f"ternary tail enclosure at N={n_cut}")
        checks += 1

        # Check carry-invariant sign (floor equality) and 1-trit / 2-trit stability
        fl_l = (h_n + tau_l).numerator // (h_n + tau_l).denominator
        fl_u = (h_n + tau_u).numerator // (h_n + tau_u).denominator
        if fl_l == fl_u:
            sign_inv += 1
        t1_l = (3 * (h_n + tau_l)).numerator // (3 * (h_n + tau_l)).denominator
        t1_u = (3 * (h_n + tau_u)).numerator // (3 * (h_n + tau_u)).denominator
        if t1_l == t1_u:
            trit1_inv += 1
            if t1_l % 3 == 1:
                trit1_hits += 1
        t2_l = (9 * (h_n + tau_l)).numerator // (9 * (h_n + tau_l)).denominator
        t2_u = (9 * (h_n + tau_u)).numerator // (9 * (h_n + tau_u)).denominator
        if t2_l == t2_u:
            trit2_inv += 1

    # (B) BBP pi at cuts N = 1..30
    pi_l, pi_u = pi_bbp_enclosure(50)
    bbp_hex_inv = 0
    h_pi = Fraction(0)
    for n_cut in range(31):
        if n_cut == 0:
            h_pi = pi_bbp_term(0)
            continue
        h_pi = h_pi * 16 + pi_bbp_term(n_cut)
        # Positive decomposition lower and upper bounds for tau_n = sum_{u>=1} 16^{-u} c_{n+u}
        tau_l = Fraction(1, 16) * pi_bbp_term(n_cut + 1)
        tau_u = Fraction(1, (8 * n_cut + 9) * (8 * n_cut + 12))
        true_l = pow(16, n_cut) * pi_l
        true_u = pow(16, n_cut) * pi_u
        check(h_pi + tau_l < true_l and true_u < h_pi + tau_u, f"BBP tail enclosure at N={n_cut}")
        checks += 1
        d_l = (16 * (h_pi + tau_l)).numerator // (16 * (h_pi + tau_l)).denominator
        d_u = (16 * (h_pi + tau_u)).numerator // (16 * (h_pi + tau_u)).denominator
        if d_l == d_u:
            bbp_hex_inv += 1

    check(sign_inv >= 48 and trit1_inv >= 45 and bbp_hex_inv >= 28, "high carry-invariance rate")
    checks += 1
    emit("carry_invariant", "checks=", checks,
         "ln2_tern_50_sign_t1_t2=", f"{sign_inv}/{trit1_inv}/{trit2_inv}",
         "ln2_cert_trit1_hits=", trit1_hits, "pi_bbp_30_hex=", bbp_hex_inv)
    return checks


def bin_ln2_head(n):
    s = Fraction(0)
    for k in range(1, n + 1):
        s += Fraction(pow(2, n - k), k)
    return s


def tern_ln2_head(n_odd):
    check(n_odd % 2 == 1, "odd cut")
    s = Fraction(0)
    for m in range(1, n_odd + 1, 2):
        s += Fraction(2 * pow(3, n_odd - m), m)
    return s


def bbp_pi_head(n):
    s = Fraction(0)
    for k in range(n + 1):
        s += pi_bbp_term(k) * pow(16, n - k)
    return s


def verify_scut_prime_retention():
    """Verify Theorem 2C: s-cut linear-combination prime retention for ln 2 (b=2,3) and pi (b=16)."""
    checks = 0
    # 1. Exact trivial cancellation M = 0: 2*H_n - 3*H_{n+1} + H_{n+2} = -1/((n+1)(n+2))
    for n in (10, 25, 40):
        comb = 2 * bin_ln2_head(n) - 3 * bin_ln2_head(n + 1) + bin_ln2_head(n + 2)
        check(comb == Fraction(-1, (n + 1) * (n + 2)), f"M=0 trivial cancellation at n={n}")
        checks += 1

    # 2. Binary ln 2: 3-cut (1,-2,1) at (n, n+1, n+2) -> M = 1 - 4 + 4 = 1 != 0
    #    and 4-cut (1,-1,-1,1) at (n, n+1, n+3, n+4) -> M = 1 - 2 - 8 + 16 = 7 != 0
    for cuts, coeffs, m_val in (
        ((30, 31, 32), (1, -2, 1), 1),
        ((30, 31, 33, 34), (1, -1, -1, 1), 7),
        ((20, 40), (-1, 1), pow(2, 20) - 1),  # sparse grid: disjoint top band (20, 40]
    ):
        n1, ns = cuts[0], cuts[-1]
        check(sum(c * pow(2, n - n1) for c, n in zip(coeffs, cuts)) == m_val, "M check bin")
        comb = sum(c * bin_ln2_head(n) for c, n in zip(coeffs, cuts))
        if ns < 2 * n1:
            for p in range(ns // 2 + 1, n1 + 1):
                if is_prime(p) and p != 2 and m_val % p != 0:
                    check(v_p(comb.denominator, p) == 1, f"bin prime retention p={p}")
                    checks += 1
        else:
            # Sparse grid: every prime in (n1, ns] survives in H_{ns} alone
            for p in range(n1 + 1, ns + 1):
                if is_prime(p) and p != 2 and coeffs[-1] % p != 0:
                    check(v_p(comb.denominator, p) == 1, f"sparse prime retention p={p}")
                    checks += 1

    # 3. Ternary ln 2 = 2*atanh(1/3): 3-cut (1,-2,1) at (25, 27, 29) -> M = 1 - 18 + 81 = 64
    cuts_t = (25, 27, 29)
    coeffs_t = (1, -2, 1)
    m_t = sum(c * pow(3, n - cuts_t[0]) for c, n in zip(coeffs_t, cuts_t))
    check(m_t == 64, "M check tern")
    comb_t = sum(c * tern_ln2_head(n) for c, n in zip(coeffs_t, cuts_t))
    # Top band odd primes p in (ns/3, n1] (Wait: 3p > ns ensures p appears only once in odd multiples!)
    for p in range(cuts_t[-1] // 3 + 1, cuts_t[0] + 1):
        if is_prime(p) and p not in (2, 3) and m_t % p != 0:
            check(v_p(comb_t.denominator, p) == 1, f"tern prime retention p={p}")
            checks += 1

    # 4. BBP pi (base 16): 3-cut (1, -2, 1) at (12, 13, 14) -> M = 1 - 32 + 256 = 225 = 9 * 25
    cuts_p = (12, 13, 14)
    coeffs_p = (1, -2, 1)
    m_p = sum(c * pow(16, n - cuts_p[0]) for c, n in zip(coeffs_p, cuts_p))
    check(m_p == 225, "M check BBP")
    comb_p = sum(c * bbp_pi_head(n) for c, n in zip(coeffs_p, cuts_p))
    # Every prime p = 1 (mod 8) in (4*n_s + 3, 8*n_1 + 1] with p not dividing 2*M survives!
    bbp_retained = 0
    for p in range(4 * cuts_p[-1] + 4, 8 * cuts_p[0] + 2):
        if is_prime(p) and p % 8 == 1 and m_p % p != 0:
            check(v_p(comb_p.denominator, p) == 1, f"BBP prime retention p={p}")
            bbp_retained += 1
            checks += 1
    check(bbp_retained >= 3, "BBP top band non-empty")
    checks += 1

    emit("scut_retention", "checks=", checks, "bbp_top_primes_retained=", bbp_retained)
    return checks


def self_check():
    raw = Path(__file__).read_bytes()
    audit_source(raw.decode("utf-8"))
    fixtures = (
        "1.0", "2j", "float(3)", "complex(1)", "a / b", "a /= 2",
        "assert True", "eval('1')", "exec('x=1')", "x ** 2",
        "from builtins import eval as e",
    )
    for sample in fixtures:
        reject(audit_source, sample)
    reject(check, False, "live guard")
    reject(fpow, Fraction(1, 2), -1)
    reject(factorize, 0)
    reject(tern_ln2_head, 4)
    emit("self_audit", "fixtures=", len(fixtures), "live_guards=4", "zero_float=OK")
    return len(fixtures) + 4


def main():
    total = 0
    total += self_check()
    total += verify_carry_set_cardinalities()
    total += verify_joint_entropy_and_countermodels()
    total += verify_e2_fourth()
    total += verify_phase42_and_representations()
    total += verify_carry_invariant_positions()
    total += verify_scut_prime_retention()
    emit("TOTAL_EXACT_CHECKS", total, "EXIT_OK")


if __name__ == "__main__":
    main()
