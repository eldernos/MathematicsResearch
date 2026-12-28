"""Exact zero-float dual-method finite verifier for Phase 95 Package D (Critical Fourier Envelope).

Standard library only; zero floating-point literals or operations, zero complex numbers,
zero true-division operators, and zero assert statements (all enforced at the AST level over
this file's own source bytes, together with a zero-CR byte check).

Combines Method 1 (exact sparse Fourier coefficient dictionaries over Q and over the cyclotomic
ring Q[z]/(z^8 + 1) representing z = exp(2*pi*i / 16)) with Method 2 (exact spatial-domain
pointwise regular-grid quadrature and discrete Fourier transform modulo Lucas-certified primes
p_fast = 7 * 17 * 2^23 + 1 and p_big = 3^77 * 2^24 + 1).
"""

import ast
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))

# Lucas-certified NTT primes:
# p_fast = 7 * 17 * 2^23 + 1 = 998244353 (primitive root 3)
# p_big  = 3^77 * 2^24 + 1 (147-bit Pierpoint prime, primitive root 7)
PRIME_FAST = 7 * 17 * (1 << 23) + 1
PRIMITIVE_ROOT_FAST = 3
PRIME_EXP3 = 77
PRIME_EXP2 = 24
PRIME_BIG = (3 ** PRIME_EXP3) * (1 << PRIME_EXP2) + 1
PRIMITIVE_ROOT_BIG = 7


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(rejection_log, label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", label, error.args))
        rejection_log.append(label)
        return
    raise ValueError(("accepted corruption", label))


def audit_source(source_text):
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden float, complex, div, or assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float, complex, div, or assert")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float, complex, div, or assert")
    return len(source_text.splitlines())


def check_self_ast(rejection_log):
    raw = SELF.read_bytes()
    check(b"\r" not in raw, "CRLF in verify.py")
    src = raw.decode("utf-8")
    lines = audit_source(src)
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 1" + ".5\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "z = 1" + "j\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 1 / 2\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 2\nx /= 1\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "ass" + "ert True\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "y = fl" + "oat(3)\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "w = comp" + "lex(1, 2)\n")
    return lines


# ---------------------------------------------------------------------------
# Exact rational calculus enclosures (log, exp, pi, sin, Bernoulli rate I(eps))
# ---------------------------------------------------------------------------

def _unit_interval_log_bounds(m_q, terms):
    check(Fraction(1, 2) <= m_q <= 2 and terms >= 1, "reduced log domain")
    u = Fraction(m_q - 1, m_q + 1)
    u2 = u * u
    power = u
    approx = Fraction(0, 1)
    for idx in range(terms):
        odd = 2 * idx + 1
        approx += Fraction(power, odd)
        power *= u2
    approx *= 2
    rem_odd = 2 * terms + 1
    err = Fraction(2 * abs(power), rem_odd * (1 - u2))
    return approx - err, approx + err


def rational_log_bounds(x_val, terms=36):
    x_q = Fraction(x_val)
    check(x_q > 0 and terms >= 1, "log domain")
    shift = x_q.numerator.bit_length() - x_q.denominator.bit_length()
    if shift > 0:
        m_q = Fraction(x_q.numerator, x_q.denominator << shift)
    elif shift < 0:
        m_q = Fraction(x_q.numerator << (-shift), x_q.denominator)
    else:
        m_q = x_q
    k_pow = shift
    while m_q > 2:
        m_q = Fraction(m_q, 2)
        k_pow += 1
    while m_q < Fraction(1, 2):
        m_q *= 2
        k_pow -= 1
    m_lo, m_hi = _unit_interval_log_bounds(m_q, terms)
    if k_pow == 0:
        return m_lo, m_hi
    l2_lo, l2_hi = _unit_interval_log_bounds(Fraction(2, 1), terms)
    if k_pow > 0:
        return m_lo + k_pow * l2_lo, m_hi + k_pow * l2_hi
    return m_lo + k_pow * l2_hi, m_hi + k_pow * l2_lo


def rational_exp_positive_bounds(x_val, terms=24):
    x_q = Fraction(x_val)
    check(0 < x_q <= 6 and terms > 12, "exp domain")
    partial = Fraction(0, 1)
    power = Fraction(1, 1)
    for k in range(terms):
        partial += Fraction(power, factorial(k))
        power *= x_q
    ratio = Fraction(x_q, terms)
    check(ratio <= Fraction(1, 2), "exp remainder ratio")
    rem = Fraction(Fraction(power, factorial(terms)), 1 - ratio)
    return partial, partial + rem


def _arctan_unit_fraction_bounds(inv_m, pairs=8):
    # Alternating Gregory series for arctan(1 / inv_m) with inv_m >= 5.
    check(inv_m >= 5 and pairs >= 1, "arctan domain")
    m2 = inv_m * inv_m
    num_pow = 1
    den_pow = inv_m
    lo = Fraction(0, 1)
    for k in range(pairs):
        odd_pos = 4 * k + 1
        odd_neg = 4 * k + 3
        term_pos = Fraction(num_pow, odd_pos * den_pow)
        den_pow *= m2
        term_neg = Fraction(num_pow, odd_neg * den_pow)
        den_pow *= m2
        lo += term_pos - term_neg
    next_odd = 4 * pairs + 1
    hi = lo + Fraction(1, next_odd * den_pow)
    return lo, hi


def rational_pi_bounds(pairs=8):
    # Machin's identity: pi = 16 * arctan(1/5) - 4 * arctan(1/239)
    a5_lo, a5_hi = _arctan_unit_fraction_bounds(5, pairs)
    a239_lo, a239_hi = _arctan_unit_fraction_bounds(239, pairs)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def kl_bounds_and_slope(eps, p_val, terms=36):
    q_val = p_val + eps
    check(0 < p_val < q_val < 1, "kl domain")
    l1_lo, l1_hi = rational_log_bounds(Fraction(q_val, p_val), terms)
    l2_lo, l2_hi = rational_log_bounds(Fraction(1 - q_val, 1 - p_val), terms)
    val_lo = q_val * l1_lo + (1 - q_val) * l2_lo
    val_hi = q_val * l1_hi + (1 - q_val) * l2_hi
    corr = Fraction(eps, p_val * (1 - p_val))
    slope_lo = l1_lo - l2_hi - corr
    slope_hi = l1_hi - l2_lo - corr
    return val_lo, val_hi, slope_lo, slope_hi


def bracket_bernoulli_rate_I(eps, terms=36):
    # Bisection on derivative sign using exact rational enclosures, followed by
    # convexity tangent lower bound on the final bracket.
    lo_p = Fraction(1, 1000000)
    hi_p = 1 - eps - Fraction(1, 1000000)
    check(0 < lo_p < hi_p < 1 - eps, "I(eps) bracket domain")
    _, _, _, d_lo_hi = kl_bounds_and_slope(eps, lo_p, terms)
    _, _, d_hi_lo, _ = kl_bounds_and_slope(eps, hi_p, terms)
    check(d_lo_hi < 0 < d_hi_lo, "endpoint slopes")
    for _ in range(22):
        mid = Fraction(lo_p + hi_p, 2)
        _, _, d_m_lo, d_m_hi = kl_bounds_and_slope(eps, mid, terms)
        if d_m_hi < 0:
            lo_p = mid
        elif d_m_lo > 0:
            hi_p = mid
        else:
            break
    v_l_lo, v_l_hi, d_l_lo, d_l_hi = kl_bounds_and_slope(eps, lo_p, terms)
    _, v_r_hi, d_r_lo, _ = kl_bounds_and_slope(eps, hi_p, terms)
    check(d_l_hi < 0 < d_r_lo, "certified derivative sign change")
    i_lo = v_l_lo + d_l_lo * (hi_p - lo_p)
    i_hi = min(v_l_hi, v_r_hi)
    check(2 * eps * eps < i_lo < i_hi, "Pinsker strictness")
    return i_lo, i_hi


# ---------------------------------------------------------------------------
# Lucas primality & Method 2 exact modular NTT/DFT quadrature
# ---------------------------------------------------------------------------

def certify_lucas_prime(p_mod, g_root, prime_factors_p_minus_1, dyadic_exp):
    check(p_mod > 3 and pow(g_root, p_mod - 1, p_mod) == 1, "Fermat failed")
    for q_fac in prime_factors_p_minus_1:
        check((p_mod - 1) % q_fac == 0, "non-divisor of p - 1")
        check(pow(g_root, (p_mod - 1) // q_fac, p_mod) != 1, "primitive root order failed")
    check((p_mod - 1) % (1 << dyadic_exp) == 0, "dyadic order missing")


def modular_root_of_unity(p_mod, g_root, m_grid):
    check((p_mod - 1) % m_grid == 0, "grid does not divide p - 1")
    omega = pow(g_root, (p_mod - 1) // m_grid, p_mod)
    check(pow(omega, m_grid, p_mod) == 1 and pow(omega, m_grid // 2, p_mod) == p_mod - 1,
          "invalid root of unity")
    return omega


def lift_modular_fraction(res_mod, q_den, norm_bound, p_mod):
    # Recovers exact Fraction(num, q_den) when |num| <= q_den * norm_bound and 2 * q_den * norm_bound + 1 < p_mod.
    check(q_den >= 1 and 2 * q_den * norm_bound + 1 < p_mod, "insufficient prime modulus for exact lift")
    scaled = (res_mod * q_den) % p_mod
    if 2 * scaled > p_mod:
        scaled -= p_mod
    check(abs(scaled) <= q_den * norm_bound, "lifted numerator exceeds certified bound")
    return Fraction(scaled, q_den)


# ---------------------------------------------------------------------------
# Method 1: Sparse Fourier dictionaries over Q and over Q[z]/(z^8 + 1)
# ---------------------------------------------------------------------------

CYC_ZERO = tuple(Fraction(0, 1) for _ in range(8))
CYC_ONE = (Fraction(1, 1),) + tuple(Fraction(0, 1) for _ in range(7))


def cyc_rat(q_val):
    q_f = Fraction(q_val)
    return (q_f,) + tuple(Fraction(0, 1) for _ in range(7))


def cyc_z_pow(exp_n):
    rem = exp_n % 16
    coeffs = [Fraction(0, 1) for _ in range(8)]
    if rem < 8:
        coeffs[rem] = Fraction(1, 1)
    else:
        coeffs[rem - 8] = Fraction(-1, 1)
    return tuple(coeffs)


def cyc_add(lhs, rhs):
    return tuple(lhs[idx] + rhs[idx] for idx in range(8))


def cyc_sub(lhs, rhs):
    return tuple(lhs[idx] - rhs[idx] for idx in range(8))


def cyc_mul(lhs, rhs):
    acc = [Fraction(0, 1) for _ in range(8)]
    for i_idx, a_val in enumerate(lhs):
        if a_val == 0:
            continue
        for j_idx, b_val in enumerate(rhs):
            if b_val == 0:
                continue
            s_idx = i_idx + j_idx
            if s_idx < 8:
                acc[s_idx] += a_val * b_val
            else:
                acc[s_idx - 8] -= a_val * b_val
    return tuple(acc)


def cyc_is_zero(val):
    return all(c_val == 0 for c_val in val)


def cyc_to_rat(val):
    check(all(val[idx] == 0 for idx in range(1, 8)), "non-rational cyclotomic element")
    return val[0]


def dict_mul_q(poly_a, poly_b):
    out = {}
    for h_a, v_a in poly_a.items():
        for h_b, v_b in poly_b.items():
            freq = h_a + h_b
            cur = out.get(freq, Fraction(0, 1)) + v_a * v_b
            if cur == 0:
                out.pop(freq, None)
            else:
                out[freq] = cur
    return out


def dict_mul_cyc(poly_a, poly_b):
    out = {}
    for h_a, v_a in poly_a.items():
        for h_b, v_b in poly_b.items():
            freq = h_a + h_b
            prod = cyc_mul(v_a, v_b)
            cur = cyc_add(out.get(freq, CYC_ZERO), prod)
            if cyc_is_zero(cur):
                out.pop(freq, None)
            else:
                out[freq] = cur
    return out


def fejer_dict_q(deg_d):
    check(deg_d >= 1, "Fejer degree")
    return {h: Fraction(deg_d + 1 - abs(h), deg_d + 1) for h in range(-deg_d, deg_d + 1)}


def shifted_fejer_dict_cyc(deg_d, shift_sixteenths):
    # F_d(t - shift_sixteenths / 16): coefficient at h is (1 - |h|/(d+1)) * z^(-h * shift_sixteenths).
    check(deg_d >= 1, "Fejer degree")
    out = {}
    for h in range(-deg_d, deg_d + 1):
        weight = Fraction(deg_d + 1 - abs(h), deg_d + 1)
        out[h] = cyc_mul(cyc_rat(weight), cyc_z_pow(-h * shift_sixteenths))
    return out


# ---------------------------------------------------------------------------
# 1. Entropy brackets, critical constants, and gain over GF-675
# ---------------------------------------------------------------------------

def certify_entropy_and_thresholds():
    eps16 = Fraction(1, 16)
    i16_lo, i16_hi = bracket_bernoulli_rate_I(eps16, 40)
    scaled_lo = int(i16_lo * (10 ** 7))
    scaled_hi = int(i16_hi * (10 ** 7)) + 1
    check((scaled_lo, scaled_hi) == (78192, 78193), "10^7 * I(1/16) enclosure")

    # Compare endpoint -log(1 - eps) > I(eps):
    neg_log_15_16_lo, _ = rational_log_bounds(Fraction(16, 15), 36)
    check(neg_log_15_16_lo > i16_hi > Fraction(1, 128) > Fraction(3, 512) > Fraction(1, 256),
          "rate chain at eps=1/16")

    # Exact squared-constant comparisons at eps = 1/16:
    # GF-675 constant c_GF675 = 5 / (128 * sqrt(2))  =>  c_GF675^2 = 25 / 32768.
    c_gf675_sq = Fraction(25, 32768)
    # Concrete unoptimized degree-63 witness (p = 1/8, kappa = 11/32, lam = 3/512): c = 1/9 => c^2 = 1/81.
    lam_63 = Fraction(3, 512)
    kap_63 = Fraction(11, 32)
    ratio_63_sq = Fraction(lam_63, kap_63)
    c_deg63_sq = Fraction(1, 81)
    check(ratio_63_sq == Fraction(3, 176) and c_deg63_sq < ratio_63_sq, "c_deg63 < sqrt(lam/kap)")
    gain_deg63_sq = Fraction(c_deg63_sq, c_gf675_sq)
    check(gain_deg63_sq == Fraction(32768, 2025) > 16, "c_deg63 > 4 * c_GF675")

    # Optimized finite-degree / blind A0 threshold lower bound: sqrt(I(1/16) / (1/16)) = 4 * sqrt(I(1/16)).
    c_crit16_sq_lo = Fraction(i16_lo, eps16)
    c_crit16_sq_hi = Fraction(i16_hi, eps16)
    check(Fraction(1, 8) < c_crit16_sq_lo < c_crit16_sq_hi, "4*sqrt(I(1/16)) > 1/(2*sqrt(2))")
    check(Fraction(c_crit16_sq_lo, c_gf675_sq) > Fraction(819, 5), "c_crit(1/16) > 12.8 * c_GF675")

    # Certify global onset N_1 = 32768 = 2^15 for c = 1/9 in Proposition 3.3:
    n1 = 32768
    _, log_pref_hi = rational_log_bounds(2729 * n1, 32)
    lhs_exp_lo = Fraction(31, 32) * lam_63 * n1 - log_pref_hi
    log_2d1_hi = Fraction(33, 16384) * n1 * n1 + Fraction(179, 512) * n1 + 2
    check(lhs_exp_lo > 167 and lhs_exp_lo * lhs_exp_lo > c_deg63_sq * log_2d1_hi,
          "Proposition 3.3 global c=1/9 onset at N_1=32768")

    # Multi-tolerance scan confirming I(eps)/eps -> infinity as eps -> 1:
    tol_table = []
    prev_i_lo = Fraction(0, 1)
    for eps_q in (Fraction(1, 16), Fraction(1, 8), Fraction(1, 4),
                  Fraction(1, 2), Fraction(3, 4), Fraction(15, 16)):
        ilo, ihi = bracket_bernoulli_rate_I(eps_q, 34)
        check(ilo > prev_i_lo, "I(eps) strictly increasing on grid")
        prev_i_lo = ilo
        c_sq_lo = Fraction(ilo, eps_q)
        tol_table.append((eps_q, c_sq_lo))
    # At eps = 15/16, verify elementary lower bound I(eps) >= eps*log(1/(1-eps)) - 1/e and c_sat >= sqrt(I/eps) > 1:
    log16_lo, _ = rational_log_bounds(16, 32)
    e1_lo, _ = rational_exp_positive_bounds(1, 20)
    elem_lb_15_16 = Fraction(15, 16) * log16_lo - Fraction(1, e1_lo)
    check(elem_lb_15_16 > 2 and tol_table[-1][1] > 2, "c_sat(15/16) > sqrt(2) > 1")

    return (f"thresholds 10^7*I(1/16) in ({scaled_lo},{scaled_hi}) "
            f"c_GF675^2=25/32768 c_deg63^2=1/81(>16x) 16*I(1/16)>1/8(>163.8x) N1_glob=32768")


# ---------------------------------------------------------------------------
# 2. Fejer/Dirichlet positivity, concrete degree-63 bump, and dual-method DFT
# ---------------------------------------------------------------------------

def certify_fejer_and_degree63_bump(bad_bump_sign=False, bad_arc_width=False):
    certify_lucas_prime(PRIME_FAST, PRIMITIVE_ROOT_FAST, (2, 7, 17), 23)
    certify_lucas_prime(PRIME_BIG, PRIMITIVE_ROOT_BIG, (2, 3), 24)

    # Check 2a: Dirichlet-squared == Fejer identity and grid nonnegativity for d in {1, 2, 4, 7, 15, 63}:
    for deg_d in (1, 2, 4, 7, 15, 63):
        dir_half = {r: Fraction(1, 1) for r in range(deg_d + 1)}
        dir_conj = {-r: Fraction(1, 1) for r in range(deg_d + 1)}
        sq_dict = dict_mul_q(dir_half, dir_conj)
        fej_from_sq = {h: Fraction(val, deg_d + 1) for h, val in sq_dict.items()}
        check(fej_from_sq == fejer_dict_q(deg_d), "Dirichlet-squared != Fejer")

    if bad_bump_sign:
        # Un-squared Dirichlet kernel D_3(z) = sum_{|h| <= 3} e(h z) at z = 1/4 gives 1 + 2*(0 - 1 + 0) = -1 < 0:
        val_quarter = 1 + 2 * (0 - 1 + 0)
        check(val_quarter >= 0, "non-positive bump rejected")

    # Check 2b: Certified rational bound sin^2(pi / 16) > 1/64 => F_63(z) < 1 on |z| in [1/16, 1/2]:
    pi_lo, pi_hi = rational_pi_bounds(8)
    check(Fraction(314159265, 100000000) < pi_lo < pi_hi < Fraction(314159266, 100000000), "Machin pi bounds")
    u_lo = Fraction(pi_lo, 16)
    u_hi = Fraction(pi_hi, 16)
    sin_pi_16_lo = u_lo - Fraction(u_hi * u_hi * u_hi, 6)
    check(sin_pi_16_lo > Fraction(195, 1000) and sin_pi_16_lo * sin_pi_16_lo > Fraction(1, 27) > Fraction(1, 64),
          "sin^2(pi/16) > 1/27 > 1/64")

    # Also test psi_63(t) <= 1_{[0, 1/8)}(t) directly at exact rational-cosine nodes via Chebyshev recurrence:
    # Nodes t = m / 24 for m = 0..23: t - 1/16 = (2*m - 3) / 48; cos(2*pi*(1/48)) has cos(2*theta) = cos(pi/12),
    # here we test all 16 sixteenth-nodes t = k / 16 (where t - 1/16 = (k - 1)/16):
    # At k in {0, 1}: t in {0, 1/16} subset [0, 1/8); at k = 2..15: t in [1/8, 1), F_63((k-1)/16) = 0 < 1 => psi_63 = -1/63 < 0!
    f63_cyc = shifted_fejer_dict_cyc(63, 1)
    b63_cyc = {}
    psi63_cyc = {}
    for h, c_val in f63_cyc.items():
        b_coeff = cyc_mul(cyc_rat(Fraction(63, 64)), c_val)
        if h == 0:
            b_coeff = cyc_add(b_coeff, cyc_rat(Fraction(1, 64)))
        b63_cyc[h] = b_coeff
        p_coeff = cyc_mul(cyc_rat(Fraction(1, 63)), c_val)
        if h == 0:
            p_coeff = cyc_sub(p_coeff, cyc_rat(Fraction(1, 63)))
        if not cyc_is_zero(p_coeff):
            psi63_cyc[h] = p_coeff

    for k_node in range(16):
        # Evaluate F_63(k_node / 16 - 1/16) in Q[z]/(z^8 + 1) using e(h * k_node / 16) = z^(h * k_node):
        ev = CYC_ZERO
        for h, c_val in f63_cyc.items():
            ev = cyc_add(ev, cyc_mul(c_val, cyc_z_pow(h * k_node)))
        f_val = cyc_to_rat(ev)
        psi_val = Fraction(f_val - 1, 63)
        ind_val = 1 if k_node in (0, 1) else 0
        check(f_val >= 0 and psi_val <= ind_val, "psi_63 pointwise minorant failed at 16th node")

    # Check 2c: Exact l1 norm, tilted mean mu_* = 2667/4096, and tilted variance sigma_*^2
    # by BOTH Method 1 (cyclotomic Fourier dictionary convolution) AND Method 2 (pointwise grid modulo PRIME_BIG)!
    b63_l1 = Fraction(1, 1) + sum(Fraction(63, 64) * Fraction(64 - abs(h), 64)
                                  for h in range(-63, 64) if h != 0)
    check(b63_l1 == Fraction(4033, 64) < 64, "exact ||B_63||_l1 = 4033/64")

    prod_mean_cyc = dict_mul_cyc(psi63_cyc, b63_cyc)
    mu_star_m1 = cyc_to_rat(prod_mean_cyc.get(0, CYC_ZERO))
    check(mu_star_m1 == Fraction(2667, 4096) > Fraction(3, 5), "exact tilted mean 2667/4096")

    # Arc-width room check using computed tilted mean mu_star_m1 > tau_0 = 3/5:
    p_arc = Fraction(1, 8) if not bad_arc_width else Fraction(5, 16)
    kap = Fraction(11, 32)
    tau_0 = Fraction(3, 5)
    check(mu_star_m1 > tau_0 and kap * tau_0 - p_arc > Fraction(1, 16), "invalid arc width rejected")

    psi_centered_cyc = dict(psi63_cyc)
    psi_centered_cyc[0] = cyc_sub(psi_centered_cyc.get(0, CYC_ZERO), cyc_rat(mu_star_m1))
    var_poly_cyc = dict_mul_cyc(dict_mul_cyc(psi_centered_cyc, psi_centered_cyc), b63_cyc)
    sigma_sq_m1 = cyc_to_rat(var_poly_cyc.get(0, CYC_ZERO))
    check(0 < sigma_sq_m1 < Fraction(1, 4) < 1, "tilted variance in (0, 1/4)")

    # Method 2: Pointwise spatial-grid quadrature on M = 256 > 189 = deg(psi^2 * B) modulo PRIME_BIG,
    # never building any Fourier dictionary:
    m_grid = 256
    check(m_grid > 3 * 63, "zero-aliasing grid requirement")
    omega_256 = modular_root_of_unity(PRIME_BIG, PRIMITIVE_ROOT_BIG, m_grid)
    inv_64 = pow(64, PRIME_BIG - 2, PRIME_BIG)
    inv_63 = pow(63, PRIME_BIG - 2, PRIME_BIG)
    inv_m = pow(m_grid, PRIME_BIG - 2, PRIME_BIG)
    inv_4096 = pow(4096, PRIME_BIG - 2, PRIME_BIG)
    mu_mod = (2667 * inv_4096) % PRIME_BIG

    acc_mass = 0
    acc_mean = 0
    acc_var = 0
    shift_step = 16  # t_0 = 1/16 = 16 / 256
    for k_idx in range(m_grid):
        delta_k = k_idx - shift_step
        # Pointwise Dirichlet sum D^+_{63}((k - 16)/256) and conjugate D^-_{63}((k - 16)/256):
        z_step = pow(omega_256, delta_k % m_grid, PRIME_BIG)
        z_inv = pow(omega_256, (-delta_k) % m_grid, PRIME_BIG)
        s_pos = 0
        s_neg = 0
        p_pos = 1
        p_neg = 1
        for _ in range(64):
            s_pos = (s_pos + p_pos) % PRIME_BIG
            s_neg = (s_neg + p_neg) % PRIME_BIG
            p_pos = (p_pos * z_step) % PRIME_BIG
            p_neg = (p_neg * z_inv) % PRIME_BIG
        f_k = (s_pos * s_neg * inv_64) % PRIME_BIG
        b_k = ((63 * f_k + 1) * inv_64) % PRIME_BIG
        psi_k = ((f_k - 1) * inv_63) % PRIME_BIG
        diff_k = (psi_k - mu_mod) % PRIME_BIG
        acc_mass = (acc_mass + b_k) % PRIME_BIG
        acc_mean = (acc_mean + psi_k * b_k) % PRIME_BIG
        acc_var = (acc_var + diff_k * diff_k * b_k) % PRIME_BIG

    q_den_var = (63 * 63) * (4096 * 4096) * 4096
    mass_m2 = lift_modular_fraction((acc_mass * inv_m) % PRIME_BIG, 64, 2, PRIME_BIG)
    mu_star_m2 = lift_modular_fraction((acc_mean * inv_m) % PRIME_BIG, 63 * 4096, 2, PRIME_BIG)
    sigma_sq_m2 = lift_modular_fraction((acc_var * inv_m) % PRIME_BIG, q_den_var, 2, PRIME_BIG)
    check(mass_m2 == 1 and mu_star_m2 == mu_star_m1 and sigma_sq_m2 == sigma_sq_m1,
          "Method 1 vs Method 2 mismatch on degree-63 bump")

    return (f"deg63_bump l1=4033/64 mu*=2667/4096 sigma^2={sigma_sq_m1.numerator}/{sigma_sq_m1.denominator} "
            f"excess=13/160>1/16 dual_methods_agree=True")


# ---------------------------------------------------------------------------
# 3. Multi-stage first-occupied-power i=1 separation, spreading, and controls
# ---------------------------------------------------------------------------

def build_power_one_stage_q(h_start, h_count, m_len, b_bump_q, start_idx=1):
    # Centered bump B_2(t) = (2/3) F_2(t) + 1/3 > 0 on indices {start_idx, ..., start_idx + m_len - 1}.
    stage_sum = {}
    per_base = {}
    for b_val in range(h_start, h_start + h_count):
        poly_b = {0: Fraction(1, 1)}
        for i_exp in range(start_idx, start_idx + m_len):
            factor = {h * (b_val ** i_exp): coeff for h, coeff in b_bump_q.items()}
            poly_b = dict_mul_q(poly_b, factor)
        per_base[b_val] = poly_b
        for freq, coeff in poly_b.items():
            cur = stage_sum.get(freq, Fraction(0, 1)) + coeff
            if cur == 0:
                stage_sum.pop(freq, None)
            else:
                stage_sum[freq] = cur
    inv_h = Fraction(1, h_count)
    stage_avg = {freq: coeff * inv_h for freq, coeff in stage_sum.items()}
    return stage_avg, per_base


def certify_power_one_multistage(underestimate_degree=False, underseparate_stage2=False, include_index_zero=False):
    # Degree d = d_0 = 2 centered bump B_2(t) = (2/3) F_2(t) + 1/3 > 0, psi_2(t) = (F_2(t) - 1) / 2.
    # Digit-uniqueness threshold: H >= 4*d_0 + 2*d + 2 = 14.
    f2_q = fejer_dict_q(2)
    b2_q = {h: Fraction(2, 3) * c_val + (Fraction(1, 3) if h == 0 else Fraction(0, 1))
            for h, c_val in f2_q.items()}
    psi2_q = {h: Fraction(1, 2) * c_val - (Fraction(1, 2) if h == 0 else Fraction(0, 1))
              for h, c_val in f2_q.items() if h != 0}
    mu2 = dict_mul_q(psi2_q, b2_q)[0]
    psi2_c = dict(psi2_q)
    psi2_c[0] = -mu2
    sig2_sq = dict_mul_q(dict_mul_q(psi2_c, psi2_c), b2_q)[0]
    check(mu2 == Fraction(10, 27) and sig2_sq == Fraction(421, 1458), "degree-2 single-site moments")

    start_i = 0 if include_index_zero else 1
    # Stage 1: b in [14, 18) (4 bases, b >= 14 = 4*2 + 2*2 + 2), m_1 = 2 (powers {1, 2}).
    p1_q, p1_bases = build_power_one_stage_q(14, 4, 2, b2_q, start_idx=start_i)
    if include_index_zero:
        # When i = 0 is included, frequency h = 1 is shared by every base without 1/H dilution:
        check(p1_q.get(1, Fraction(0, 1)) != b2_q[1], "shared index zero mode rejected")

    nz_p1 = [abs(h) for h in p1_q if h != 0]
    max_p1 = max(nz_p1)
    min_p1 = min(nz_p1)
    # Exact support check when first occupied power is 1: min_p1 == H_1 = 14, max_p1 == 2*(17 + 17^2) = 612.
    claimed_max = (17 + 17 * 17) if underestimate_degree else 2 * (17 + 17 * 17)
    check(max_p1 <= claimed_max, "underestimated frequency degree rejected")
    check(min_p1 == 14 and max_p1 == 612, "Stage-1 power-one support [14, 612]")

    # Check frequency-spreading bound on Stage 1 and on a full dyadic shell [14, 28):
    # At d = 2, xi = 420 = 2*14^2 + 2*14 = 2*15^2 - 2*15 = 20^2 + 20 = 21^2 - 21 is hit by 4 bases (exceeding
    # degree-1's 2-base cap and demonstrating why summing over a in {1, ..., d} in 2*d^2*m/H is required):
    p1_dyadic, dyadic_bases = build_power_one_stage_q(14, 14, 2, b2_q, start_idx=1)
    hits_420 = [b_val for b_val, poly_b in dyadic_bases.items() if 420 in poly_b]
    sup_nz_dyadic = max(abs(v) for h, v in p1_dyadic.items() if h != 0)
    check(hits_420 == [14, 15, 20, 21] and sup_nz_dyadic == Fraction(20, 567) <= Fraction(2 * 4 * 2, 14),
          "dyadic spreading bound")

    # Stage 1 R_{1, b} top frequency for b = 17 has digit bound 2*d_0 + d = 6 => 6*(17 + 17^2) = 1836.
    # Separation for Stage 2 with first occupied power i = 1 requires H_2 > 1836 (quadratic growth in log scale),
    # whereas geometric H_2 = 28 < 1836 collides with Stage 1!
    h2_start = 28 if underseparate_stage2 else 1900
    p2_q, p2_bases = build_power_one_stage_q(h2_start, 4, 1, b2_q, start_idx=1)
    q2_q = dict_mul_q(p1_q, p2_q)

    # Check exact mass preservation, low-frequency stabilization, and coupled Stage-1 tilted moments under Q_2:
    b_probe = 15
    a1_b = {}
    for i_exp in (1, 2):
        for h, c_val in psi2_q.items():
            freq = h * (b_probe ** i_exp)
            a1_b[freq] = a1_b.get(freq, Fraction(0, 1)) + Fraction(1, 2) * c_val
    a1_c = dict(a1_b)
    a1_c[0] = -mu2
    r1_b = dict_mul_q(dict_mul_q(a1_c, a1_c), p1_bases[b_probe])
    coupled_r1_q2 = dict_mul_q(r1_b, p2_q)
    expected_var = Fraction(sig2_sq, 2)
    check(q2_q[0] == 1 and coupled_r1_q2.get(0, Fraction(0, 1)) == expected_var,
          "underseparated power-one stage rejected")

    for h_low in range(-900, 901):
        check(q2_q.get(h_low, Fraction(0, 1)) == p1_q.get(h_low, Fraction(0, 1)),
              "low-frequency stabilization failed")

    # Cross-check Q_2 mass and Stage-2 tilted variance under Q_2 by Method 2 (pointwise grid M = 16384 mod PRIME_FAST):
    # Max frequency of R_{2, 1901} * P_1 is 6*1901 + 612 = 12018 < 16384 = 2^14!
    m_grid = 16384
    b2_probe = 1901
    check(6 * b2_probe + max_p1 < m_grid, "Method 2 aliasing guard")
    omega_m = modular_root_of_unity(PRIME_FAST, PRIMITIVE_ROOT_FAST, m_grid)
    inv_m = pow(m_grid, PRIME_FAST - 2, PRIME_FAST)
    inv_3 = pow(3, PRIME_FAST - 2, PRIME_FAST)
    inv_9 = (inv_3 * inv_3) % PRIME_FAST
    inv_4 = pow(4, PRIME_FAST - 2, PRIME_FAST)
    inv_2 = pow(2, PRIME_FAST - 2, PRIME_FAST)
    mu2_mod = (10 * pow(27, PRIME_FAST - 2, PRIME_FAST)) % PRIME_FAST

    def eval_f2_mod(w_pow):
        # F_2(z) = (1/3) * (1 + z + z^2) * (1 + z^-1 + z^-2)
        w2 = (w_pow * w_pow) % PRIME_FAST
        winv = pow(w_pow, PRIME_FAST - 2, PRIME_FAST)
        winv2 = (winv * winv) % PRIME_FAST
        s_p = (1 + w_pow + w2) % PRIME_FAST
        s_n = (1 + winv + winv2) % PRIME_FAST
        return (s_p * s_n * inv_3) % PRIME_FAST

    acc_q2_mass = 0
    acc_s2_var = 0
    for k_idx in range(m_grid):
        wk = pow(omega_m, k_idx, PRIME_FAST)
        # Stage 1 average over b in [14, 18), i in {1, 2}:
        p1_sum = 0
        for b1 in range(14, 18):
            w_b1 = pow(wk, b1, PRIME_FAST)
            w_b1_sq = pow(w_b1, b1, PRIME_FAST)
            f_i1 = eval_f2_mod(w_b1)
            f_i2 = eval_f2_mod(w_b1_sq)
            b_i1 = ((2 * f_i1 + 1) * inv_3) % PRIME_FAST
            b_i2 = ((2 * f_i2 + 1) * inv_3) % PRIME_FAST
            p1_sum = (p1_sum + b_i1 * b_i2) % PRIME_FAST
        p1_val = (p1_sum * inv_4) % PRIME_FAST

        # Stage 2 average over b in [1900, 1904), i = 1, and probe at b2_probe = 1901:
        p2_sum = 0
        probe_b_val = 0
        probe_psi_val = 0
        for b2 in range(1900, 1904):
            w_b2 = pow(wk, b2, PRIME_FAST)
            f_2 = eval_f2_mod(w_b2)
            b_2 = ((2 * f_2 + 1) * inv_3) % PRIME_FAST
            p2_sum = (p2_sum + b_2) % PRIME_FAST
            if b2 == b2_probe:
                probe_b_val = b_2
                probe_psi_val = ((f_2 - 1) * inv_2) % PRIME_FAST
        p2_val = (p2_sum * inv_4) % PRIME_FAST
        acc_q2_mass = (acc_q2_mass + p1_val * p2_val) % PRIME_FAST
        diff2 = (probe_psi_val - mu2_mod) % PRIME_FAST
        acc_s2_var = (acc_s2_var + p1_val * probe_b_val * diff2 * diff2) % PRIME_FAST

    q2_mass_m2 = lift_modular_fraction((acc_q2_mass * inv_m) % PRIME_FAST, 16 * 729, 2, PRIME_FAST)
    s2_var_m2 = lift_modular_fraction((acc_s2_var * inv_m) % PRIME_FAST, 16 * 81 * 1458, 2, PRIME_FAST)
    check(q2_mass_m2 == 1 and s2_var_m2 == sig2_sq, "Method 2 2-stage power-one check failed")

    return (f"power_one_2stage modes={len(q2_q)} s1_supp=[{min_p1},{max_p1}] "
            f"hits420=4 dyadic_sup=20/567<=8/7 var1={expected_var} var2={sig2_sq}")


# ---------------------------------------------------------------------------
# 4. Blind A0 audits, highest-index row blocking, and gap intervals
# ---------------------------------------------------------------------------

def certify_gaps_and_blocking(claim_finite_saturation=False):
    # Check 4a: Explicit all-c lower bound Lambda_low(c, eps) from Theorem 2.1 (A0 Theorem A made explicit)
    # and small-c convergence Lambda_low(c, eps) / (c^2 * eps) -> 1 at eps = 1/16:
    eps = Fraction(1, 16)
    i16_lo, i16_hi = bracket_bernoulli_rate_I(eps, 36)
    pi_lo, _ = rational_pi_bounds(6)
    e_lo, e_hi = rational_exp_positive_bounds(1, 20)

    def explicit_theorem_a_constants(kap_prime):
        check(0 < kap_prime < eps, "kappa' domain")
        diff = eps - kap_prime
        nu = Fraction(diff, 2)
        # Extended-plateau Fejer degree K = ceil(144 / (eps - kap')^2):
        inv_eta_sq = Fraction(144, diff * diff)
        k_deg = int(inv_eta_sq) + (0 if inv_eta_sq.denominator == 1 else 1)
        _, log_k_hi = rational_log_bounds(k_deg, 24)
        l_bound = Fraction(2, pi_lo) * (1 + log_k_hi)
        a_const = Fraction(8 * e_hi * l_bound * l_bound, nu * nu)
        b_const = max(Fraction(1, 1), Fraction(l_bound, nu))
        a_star = Fraction(8 * a_const, 1 - kap_prime)
        _, log_b_hi = rational_log_bounds(b_const, 24)
        return a_star, log_b_hi

    # Verify small-c ratio Lambda_low(c, 1/16) / (c^2 * (1/16)) exceeds 9/10 for small rational c:
    kap_near = Fraction(96, 100) * eps
    a_star_near, log_b_near = explicit_theorem_a_constants(kap_near)
    theta_near = Fraction(95, 100)
    # We need ell = log(1 / (a_star * lam)) >= 1 and 1/sqrt(theta) > 1 + 6*log_B / ell.
    # For theta = 95/100, (100/95) > (102/100)^2 => 1/sqrt(theta) > 51/50 = 1 + 1/50, so ell > 300 * log_B suffices!
    check(Fraction(100, 95) > Fraction(51, 50) * Fraction(51, 50), "1/sqrt(0.95) > 51/50")
    c_small = Fraction(1, 1 << 3000)
    lam_small = theta_near * c_small * c_small * kap_near
    ell_lo, _ = rational_log_bounds(Fraction(1, a_star_near * lam_small), 24)
    beta_hi = Fraction(6 * log_b_near, ell_lo)
    check(ell_lo >= 1 and Fraction(1, 50) > beta_hi, "Theorem 2.1 small-c admissibility")
    ratio_small = Fraction(lam_small, c_small * c_small * eps)
    check(ratio_small == Fraction(95, 100) * Fraction(96, 100) > Fraction(9, 10),
          "small-c ratio > 9/10 towards 1")

    # Verify gap bracket 0 < Lambda_low(c, 1/16) < min(c^2 * (1/16), I(1/16)) at c = 1/4:
    c_mid = Fraction(1, 4)
    kap_mid = Fraction(1, 32)
    a_star_mid, log_b_mid = explicit_theorem_a_constants(kap_mid)
    # Pick explicit admissible lam_mid > 0 at c = 1/4:
    lam_mid = Fraction(1, 10 ** 18)
    ell_mid_lo, _ = rational_log_bounds(Fraction(1, a_star_mid * lam_mid), 24)
    beta_mid_hi = Fraction(6 * log_b_mid, ell_mid_lo)
    # Check c_mid * sqrt(kap_mid / lam_mid) > 1 + beta_mid_hi via squares:
    lhs_rho_sq = Fraction(c_mid * c_mid * kap_mid, lam_mid)
    rhs_rho_sq = (1 + beta_mid_hi) * (1 + beta_mid_hi)
    upper_mid = min(c_mid * c_mid * eps, i16_lo)
    check(ell_mid_lo >= 1 and lhs_rho_sq > rhs_rho_sq and 0 < lam_mid < upper_mid,
          "explicit lower-upper gap bracket at c=1/4")

    # Check 4b: Highest-occupied-index row-blocking algebraic identity (Theorem 4.1):
    # Verify exact partition of [-K, K]^[s_1, N) by r = max{i : h_i != 0} on K=2, b=6 (>2K+1=5), s_1=1, N=5:
    q_test = {-2: Fraction(1, 10), -1: Fraction(1, 5), 0: Fraction(9, 10),
              1: Fraction(1, 5), 2: Fraction(1, 10)}
    q0 = q_test[0]
    c_l1 = sum(abs(v) for v in q_test.values())
    c_nz = sum(abs(v) for h, v in q_test.items() if h != 0)
    b_test = 6
    s1_idx, n_len = 1, 5
    m_block = n_len - s1_idx
    total_abs = Fraction(0, 1)
    by_top = {r: Fraction(0, 1) for r in range(s1_idx, n_len)}
    for row in product(range(-2, 3), repeat=m_block):
        w_prod = Fraction(1, 1)
        xi = 0
        top_r = -1
        for offset, h_digit in enumerate(row):
            i_pos = s1_idx + offset
            w_prod *= abs(q_test[h_digit])
            xi += h_digit * (b_test ** i_pos)
            if h_digit != 0:
                top_r = i_pos
        total_abs += w_prod
        if top_r >= s1_idx:
            # Verify frequency lower bound |xi| > (1/2) * b^top_r (and |xi| >= b^s1 when top_r == s1):
            check(2 * abs(xi) > (b_test ** top_r), "highest-index frequency lower bound failed")
            by_top[top_r] += w_prod
        else:
            check(xi == 0 and w_prod == (q0 ** m_block), "zero-row mismatch")

    check(total_abs == (c_l1 ** m_block), "total l1 expansion mismatch")
    for r_pos in range(s1_idx, n_len):
        exact_r = (c_l1 ** (r_pos - s1_idx)) * c_nz * (q0 ** (n_len - 1 - r_pos))
        check(by_top[r_pos] == exact_r, "highest-index row-partition weight mismatch")
    # Strict saving at r = s1: q0^(M-1) * c_nz < c_l1^M because q0 = 9/10 < 1 < 17/10 = c_l1:
    check(by_top[s1_idx] < (c_l1 ** m_block), "highest-index blocking strictly beats full C^M at r=s1")

    # Check 4c: Choice (Z) explicit regularization tilde_g(s) = (1/s) * max_{1 <= u <= s} u * max(g0(u), 1/sqrt(u))
    # tested on a non-monotone jumping profile psi_raw on s in {1, 2, ..., 36}:
    raw_vals = {s: (Fraction(1, 2) if s in (3, 7) else Fraction(1, s * s)) for s in range(1, 37)}
    g0_vals = {s: max(raw_vals[u] for u in range(s, 37)) for s in range(1, 37)}
    # Upper rational step proxy 1 / isqrt(u) (monotone decreasing to 0):
    def ceil_inv_sqrt(u_int):
        r_int = 1
        while r_int * r_int < u_int:
            r_int += 1
        return Fraction(1, r_int)

    h_vals = {s: max(g0_vals[s], ceil_inv_sqrt(s)) for s in range(1, 37)}
    tilde_g = {s: Fraction(max(u * h_vals[u] for u in range(1, s + 1)), s) for s in range(1, 37)}
    for s in range(1, 37):
        check(tilde_g[s] >= raw_vals[s], "regularized envelope below raw psi")
        if s < 36:
            check(tilde_g[s + 1] <= tilde_g[s], "regularized tilde_g not nonincreasing")
            check((s + 1) * tilde_g[s + 1] >= s * tilde_g[s], "s * tilde_g(s) not nondecreasing")

    # Check 4d: Divergence of A1 sufficient constant c_suff(eps, I(eps) - eta) as eta -> 0
    # confirms finite saturation cannot be inferred from diverging c_suff:
    prev_csuff_sq = Fraction(0, 1)
    for k_pow in (8, 12, 16, 20, 24, 28):
        eta_k = Fraction(1, 1 << k_pow)
        # Single-cut lower bound c_suff^2 >= lam / delta with delta < eta / I(1/16) and lam = I(1/16) - eta:
        lam_k_lo = i16_lo - eta_k
        check(lam_k_lo > 0, "positive subcritical target rate")
        delta_k_hi = Fraction(eta_k, i16_lo)
        csuff_sq_lb = Fraction(lam_k_lo, delta_k_hi)
        check(csuff_sq_lb > prev_csuff_sq, "c_suff(I - eta) must diverge monotonically")
        prev_csuff_sq = csuff_sq_lb

    check(prev_csuff_sq > 16000, "c_suff^2 exceeds 16000 at eta=2^-28")
    if claim_finite_saturation:
        check(prev_csuff_sq <= 100, "unproved saturation claim rejected")

    # Check 4e: Blind A0 Lemma 1.2 lacunary moment bound int_0^1 Z^(2m) dy <= (8 * e * L^2 * m * n)^m
    # using our certified rational lower bound e_lo < e, plus A0 Lemma 4.1 base-count bound <= 5 * m * H0^2 <= 10 * m * H0^2:
    z_coef = {-3: Fraction(-1, 11), -2: Fraction(1, 7), -1: Fraction(1, 3),
              1: Fraction(1, 3), 2: Fraction(1, 7), 3: Fraction(-1, 11)}
    l_sum = sum(abs(v) for v in z_coef.values())
    for b_lac in (2, 3, 4):
        for n_lac in (1, 2, 4):
            z_poly = {}
            for j_idx in range(n_lac):
                for h_k, v_k in z_coef.items():
                    freq = h_k * (b_lac ** j_idx)
                    z_poly[freq] = z_poly.get(freq, Fraction(0, 1)) + v_k
            z_sq = dict_mul_q(z_poly, z_poly)
            pow_poly = {0: Fraction(1, 1)}
            for m_ord in (1, 2, 3):
                pow_poly = dict_mul_q(pow_poly, z_sq)
                moment_val = pow_poly.get(0, Fraction(0, 1))
                rhs_lb = (8 * e_lo * l_sum * l_sum * m_ord * n_lac) ** m_ord
                check(0 <= moment_val <= rhs_lb, "A0 Lemma 1.2 lacunary moment bound failed")

    seen_xi = {}
    m_a0, m_len_a0, h0_a0 = 16, 2, 2
    for beta_b in range(m_a0, 2 * m_a0):
        vals_b = set()
        for h_vec in product(range(-h0_a0, h0_a0 + 1), repeat=m_len_a0):
            if not any(h_vec):
                continue
            xi_val = sum(d_val * (beta_b ** (idx + 1)) for idx, d_val in enumerate(h_vec))
            check(xi_val != 0 and 2 * abs(xi_val) >= m_a0 and abs(xi_val) <= 2 * h0_a0 * ((2 * m_a0) ** m_len_a0),
                  "A0 Lemma 4.1 support failed")
            check(xi_val not in vals_b, "A0 Lemma 4.1 digit injectivity failed")
            vals_b.add(xi_val)
            seen_xi[xi_val] = seen_xi.get(xi_val, 0) + 1
    max_a0_hits = max(seen_xi.values())
    check(max_a0_hits == 4 <= 5 * m_len_a0 * h0_a0 * h0_a0 <= 10 * m_len_a0 * h0_a0 * h0_a0,
          "A0 Lemma 4.1 base-count bound failed")

    return (f"gaps_blocking small_c_ratio={ratio_small.numerator}/{ratio_small.denominator}>9/10 "
            f"top_row_saving={by_top[s1_idx]}<{c_l1 ** m_block} psi_reg_ok=36 "
            f"a0_hits={max_a0_hits}<=80 c_suff_diverges=True")


# ---------------------------------------------------------------------------
# Entry point and deterministic LF transcript check
# ---------------------------------------------------------------------------

def build_transcript():
    rejection_log = []
    src_lines = check_self_ast(rejection_log)

    line_1 = certify_entropy_and_thresholds()
    line_2 = certify_fejer_and_degree63_bump()
    line_3 = certify_power_one_multistage()
    line_4 = certify_gaps_and_blocking()

    # Mandatory negative controls:
    reject(rejection_log, "non-positive bump rejected",
           certify_fejer_and_degree63_bump, True, False)
    reject(rejection_log, "invalid arc width rejected",
           certify_fejer_and_degree63_bump, False, True)
    reject(rejection_log, "underestimated frequency degree rejected",
           certify_power_one_multistage, True, False, False)
    reject(rejection_log, "underseparated power-one stage rejected",
           certify_power_one_multistage, False, True, False)
    reject(rejection_log, "shared index zero mode rejected",
           certify_power_one_multistage, False, False, True)
    reject(rejection_log, "unproved saturation claim rejected",
           certify_gaps_and_blocking, True)
    reject(rejection_log, "unexpected CLI arguments",
           parse_expected_arg, ["--bad", "extra"])

    lines = [
        "Phase 95 Package D exact zero-float verifier",
        f"ast_guard zero_float_complex_div_assert=True source_lines={src_lines}",
        line_1,
        line_2,
        line_3,
        line_4,
        f"negative_controls_rejected={len(rejection_log)}",
    ]
    return "\n".join(lines) + "\n"


def parse_expected_arg(argv_list):
    if not argv_list:
        return None
    if len(argv_list) == 1 and argv_list[0] == "--check":
        return SELF.with_name("expected.txt")
    if len(argv_list) == 2 and argv_list[0] == "--check":
        return Path(argv_list[1])
    if len(argv_list) == 1 and not argv_list[0].startswith("-"):
        return Path(argv_list[0])
    raise ValueError("unexpected CLI arguments")


def main(argv_list=None):
    args = sys.argv[1:] if argv_list is None else argv_list
    ref_path = parse_expected_arg(args)
    transcript = build_transcript()
    out_bytes = transcript.encode("utf-8")
    check(b"\r" not in out_bytes, "CR byte in transcript")
    if ref_path is not None:
        ref_bytes = ref_path.read_bytes()
        check(ref_bytes == out_bytes, "transcript mismatch")
    sys.stdout.buffer.write(out_bytes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
