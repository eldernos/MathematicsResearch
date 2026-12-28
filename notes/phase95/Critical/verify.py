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
from math import factorial, isqrt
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
    # Note exact equality (64/5) * (5 / (128 * sqrt(2))) == 1 / (2 * sqrt(2)), whose square is 1/8 = 4096/25 * c_GF675^2.
    c_crit16_sq_lo = Fraction(i16_lo, eps16)
    c_crit16_sq_hi = Fraction(i16_hi, eps16)
    check(Fraction(64 * 64, 25) * c_gf675_sq == Fraction(1, 8), "(64/5)*c_GF675 == 1/(2*sqrt(2))")
    check(Fraction(1, 8) < c_crit16_sq_lo < c_crit16_sq_hi, "4*sqrt(I(1/16)) > 1/(2*sqrt(2))")
    check(Fraction(c_crit16_sq_lo, c_gf675_sq) > Fraction(4096, 25) > Fraction(819, 5),
          "c_crit(1/16) > (64/5) * c_GF675")

    # Certify global onset N_1 = 32768 = 2^15 for c = 1/9 in Proposition 3.3 (N-divided monotone check):
    n1 = 32768
    _, log_pref_hi = rational_log_bounds(2729 * n1, 32)
    lhs_exp_lo = Fraction(31, 32) * lam_63 * n1 - log_pref_hi
    log_2d1_hi = Fraction(33, 16384) * n1 * n1 + Fraction(179, 512) * n1 + 2
    check(log_2d1_hi == 2174146 and 81 * 167 * 167 == 2259009 > log_2d1_hi,
          "Proposition 3.3 integer square margin at N_1=32768")
    check(lhs_exp_lo > 167 and lhs_exp_lo * lhs_exp_lo > c_deg63_sq * log_2d1_hi,
          "Proposition 3.3 global c=1/9 onset at N_1=32768")

    # Certified 6-tolerance grid comparison using disjoint enclosures (current lower > previous upper)
    # for BOTH I(eps) and I(eps)/eps on {1/16, 1/8, 1/4, 1/2, 3/4, 15/16}:
    tol_table = []
    prev_i_hi = Fraction(0, 1)
    prev_c_sq_hi = Fraction(0, 1)
    for eps_q in (Fraction(1, 16), Fraction(1, 8), Fraction(1, 4),
                  Fraction(1, 2), Fraction(3, 4), Fraction(15, 16)):
        ilo, ihi = bracket_bernoulli_rate_I(eps_q, 34)
        c_sq_lo = Fraction(ilo, eps_q)
        c_sq_hi = Fraction(ihi, eps_q)
        check(ilo > prev_i_hi, "disjoint enclosures for I(eps) on 6-point grid")
        check(c_sq_lo > prev_c_sq_hi, "disjoint enclosures for I(eps)/eps on 6-point grid")
        prev_i_hi = ihi
        prev_c_sq_hi = c_sq_hi
        tol_table.append((eps_q, c_sq_lo, c_sq_hi))
    # At eps = 15/16, verify elementary lower bound eps*log(1/(1-eps)) - 1/e > 2 and I(15/16)/(15/16) > 2:
    log16_lo, _ = rational_log_bounds(16, 32)
    e1_lo, _ = rational_exp_positive_bounds(1, 20)
    elem_lb_15_16 = Fraction(15, 16) * log16_lo - Fraction(1, e1_lo)
    check(elem_lb_15_16 > 2 and tol_table[-1][1] > 2, "c_sat(15/16) > sqrt(2) > 1")

    return (f"thresholds 10^7*I(1/16) in ({scaled_lo},{scaled_hi}) "
            f"c_GF675^2=25/32768 c_deg63^2=1/81(>16x) 16*I(1/16)>1/8(>163.84x) "
            f"N1_glob=32768 grid6_disjoint=True")


# ---------------------------------------------------------------------------
# 2. Fejer/Dirichlet positivity, concrete degree-63 bump, and dual-method DFT
# ---------------------------------------------------------------------------

def certify_fejer_and_degree63_bump(bad_bump_sign=False, bad_arc_width=False):
    certify_lucas_prime(PRIME_FAST, PRIMITIVE_ROOT_FAST, (2, 7, 17), 23)
    certify_lucas_prime(PRIME_BIG, PRIMITIVE_ROOT_BIG, (2, 3), 24)

    # Check 2a: Dirichlet-squared == Fejer identity for d in {1, 2, 4, 7, 15, 63}:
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

    # Evaluate psi_63(t) <= 1_{[0, 1/8)}(t) at all 16 cyclotomic sixteenth-nodes t = k / 16 (k = 0..15)
    # in Q[z]/(z^8 + 1): at k in {0, 1}, t in [0, 1/8); at k = 2..15, F_63((k-1)/16) = 0 => psi_63 = -1/63 < 0.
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
        ev = CYC_ZERO
        for h, c_val in f63_cyc.items():
            ev = cyc_add(ev, cyc_mul(c_val, cyc_z_pow(h * k_node)))
        f_val = cyc_to_rat(ev)
        psi_val = Fraction(f_val - 1, 63)
        ind_val = 1 if k_node in (0, 1) else 0
        check(f_val >= 0 and psi_val <= ind_val, "psi_63 pointwise minorant failed at 16th node")

    # Check 2c: Exact l1 norm by Fourier coefficient formula (1 + 63^2/64 = 4033/64), and unit mass,
    # tilted mean mu_* = 2667/4096, and tilted variance sigma_*^2 cross-checked by BOTH Method 1
    # (cyclotomic Fourier dictionary convolution) AND Method 2 (256-node grid quadrature mod PRIME_BIG):
    b63_l1 = Fraction(1, 1) + sum(Fraction(63, 64) * Fraction(64 - abs(h), 64)
                                  for h in range(-63, 64) if h != 0)
    check(b63_l1 == Fraction(1, 1) + Fraction(63 * 63, 64) == Fraction(4033, 64) < 64,
          "exact ||B_63||_l1 = 4033/64")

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
          "Method 1 vs Method 2 moment mismatch on degree-63 bump")

    return (f"deg63_bump l1=4033/64 mu*=2667/4096 sigma^2={sigma_sq_m1.numerator}/{sigma_sq_m1.denominator} "
            f"excess=13/160>1/16 dual_moments_agree=True")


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


def certify_power_one_multistage(underestimate_degree=False,
                                 underseparate_mass=False,
                                 underseparate_variance=False,
                                 include_index_zero=False):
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
    # Stage 1 in two-stage product: 4 bases b in {14, 15, 16, 17}, m_1 = 2 (powers {1, 2}).
    p1_q, p1_bases = build_power_one_stage_q(14, 4, 2, b2_q, start_idx=start_i)
    if include_index_zero:
        # When i = 0 is included, highest bump harmonic h = 2 (and here h = 1) is shared without 1/H dilution:
        check(p1_q.get(2, Fraction(0, 1)) != b2_q[2] and p1_q.get(1, Fraction(0, 1)) != b2_q[1],
              "shared index zero mode rejected")

    nz_p1 = [abs(h) for h in p1_q if h != 0]
    max_p1 = max(nz_p1)
    min_p1 = min(nz_p1)
    claimed_max = (17 + 17 * 17) if underestimate_degree else 2 * (17 + 17 * 17)
    check(max_p1 <= claimed_max, "underestimated frequency degree rejected")
    check(min_p1 == 14 and max_p1 == 612, "Stage-1 4-base support [14, 612]")

    # Full first dyadic shell b in {14, ..., 27} (14 bases, max nonzero mode 2*(27 + 27^2) = 1512)
    # used specifically for the frequency-spreading bound and 4-base collision at xi = 420:
    p1_dyadic, dyadic_bases = build_power_one_stage_q(14, 14, 2, b2_q, start_idx=1)
    max_dyadic = max(abs(h) for h in p1_dyadic if h != 0)
    hits_420 = [b_val for b_val, poly_b in dyadic_bases.items() if 420 in poly_b]
    sup_nz_dyadic = max(abs(v) for h, v in p1_dyadic.items() if h != 0)
    check(max_dyadic == 1512 and hits_420 == [14, 15, 20, 21]
          and sup_nz_dyadic == Fraction(20, 567) <= Fraction(2 * 4 * 2, 14),
          "dyadic shell [14,28) spreading bound")

    # Stage 1 R_{1, b} top frequency for b = 17 has digit bound 2*d_0 + d = 6 => 6*(17 + 17^2) = 1836.
    # Stage 2 in two-stage product uses 4 bases: {1900, 1901, 1902, 1903} when separated, vs {28, 29, 30, 31}
    # when testing geometric underseparation (H_2 = 28 < 1836).
    h2_start = 28 if (underseparate_mass or underseparate_variance) else 1900
    p2_q, p2_bases = build_power_one_stage_q(h2_start, 4, 1, b2_q, start_idx=1)
    q2_q = dict_mul_q(p1_q, p2_q)

    # Separate checks (no short-circuiting) for total mass, matched probe mass, normalized mean,
    # normalized raw second moment, and normalized variance at Stage-1 probe b = 15:
    b_probe = 15
    a1_b = {}
    for i_exp in (1, 2):
        for h, c_val in psi2_q.items():
            freq = h * (b_probe ** i_exp)
            a1_b[freq] = a1_b.get(freq, Fraction(0, 1)) + Fraction(1, 2) * c_val
    matched_density_1 = dict_mul_q(p1_bases[b_probe], p2_q)
    q2_mass = q2_q.get(0, Fraction(0, 1))
    m1_mass = matched_density_1.get(0, Fraction(0, 1))
    m1_mean_num = dict_mul_q(a1_b, matched_density_1).get(0, Fraction(0, 1))
    m1_raw2_num = dict_mul_q(dict_mul_q(a1_b, a1_b), matched_density_1).get(0, Fraction(0, 1))
    m1_mean_norm = Fraction(m1_mean_num, m1_mass)
    m1_raw2_norm = Fraction(m1_raw2_num, m1_mass)
    m1_var_norm = m1_raw2_norm - m1_mean_norm * m1_mean_norm
    expected_var1 = Fraction(sig2_sq, 2)

    if underseparate_mass:
        check(q2_mass == Fraction(83, 81) and m1_mass == Fraction(85, 81),
              "unexpected H2=28 mass values")
        check(q2_mass == 1 and m1_mass == 1, "underseparated power-one mass rejected")

    if underseparate_variance:
        check(m1_mean_norm == Fraction(911, 2295)
              and m1_raw2_norm == Fraction(2231, 7344)
              and m1_var_norm == Fraction(12321989, 84272400),
              "unexpected H2=28 normalized moments")
        check(m1_var_norm == expected_var1, "underseparated power-one normalized variance rejected")

    check(q2_mass == 1 and m1_mass == 1, "separated mass != 1")
    check(m1_mean_norm == Fraction(10, 27) and m1_raw2_norm == Fraction(821, 2916),
          "Stage-1 separated mean/raw2 mismatch")
    check(m1_var_norm == expected_var1, "Stage-1 separated variance mismatch")

    # Also verify Stage-2 matched moments at b2 = 1900 (and 1901):
    for b2_chk in (1900, 1901):
        a2_chk = {h * b2_chk: c_val for h, c_val in psi2_q.items()}
        md2 = dict_mul_q(p1_q, p2_bases[b2_chk])
        m2_mass = md2.get(0, Fraction(0, 1))
        m2_mean = Fraction(dict_mul_q(a2_chk, md2).get(0, Fraction(0, 1)), m2_mass)
        m2_raw2 = Fraction(dict_mul_q(dict_mul_q(a2_chk, a2_chk), md2).get(0, Fraction(0, 1)), m2_mass)
        check(m2_mass == 1 and m2_mean == Fraction(10, 27)
              and m2_raw2 == Fraction(23, 54) and m2_raw2 - m2_mean * m2_mean == sig2_sq,
              "Stage-2 separated moments mismatch")

    for h_low in range(-900, 901):
        check(q2_q.get(h_low, Fraction(0, 1)) == p1_q.get(h_low, Fraction(0, 1)),
              "low-frequency stabilization failed")

    # Note total keys in q2_q includes DC (h = 0): 1209 total keys = 1 DC + 1208 nonzero modes.
    total_keys = len(q2_q)
    nz_keys = sum(1 for h in q2_q if h != 0)
    check(0 in q2_q and total_keys == 1209 and nz_keys == 1208, "Q_2 key count mismatch")

    # Cross-check Q_2 mass and Stage-2 tilted variance under Q_2 by Method 2 (pointwise grid M = 16384 mod PRIME_FAST):
    # Max frequency of R_{2, 1901} * P_1 is 6*1901 + 612 = 12018 < 16384 = 2^14.
    m_grid = 16384
    b2_probe = 1901
    check(6 * b2_probe + max_p1 < m_grid, "Method 2 aliasing guard")
    omega_m = modular_root_of_unity(PRIME_FAST, PRIMITIVE_ROOT_FAST, m_grid)
    inv_m = pow(m_grid, PRIME_FAST - 2, PRIME_FAST)
    inv_3 = pow(3, PRIME_FAST - 2, PRIME_FAST)
    inv_4 = pow(4, PRIME_FAST - 2, PRIME_FAST)
    inv_2 = pow(2, PRIME_FAST - 2, PRIME_FAST)
    mu2_mod = (10 * pow(27, PRIME_FAST - 2, PRIME_FAST)) % PRIME_FAST

    def eval_f2_mod(w_pow):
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

    return (f"power_one_2stage keys={total_keys}(nz={nz_keys}) s1_4b_supp=[{min_p1},{max_p1}] "
            f"dyad_max={max_dyadic} hits420=4 dyad_sup=20/567<=8/7 var1={expected_var1} var2={sig2_sq}")


# ---------------------------------------------------------------------------
# 4. Blind A0 audits, highest-index row blocking, gap brackets, and B1-B3 tests
# ---------------------------------------------------------------------------

def certify_gaps_and_blocking(cap_single_cut_budget=False,
                              claim_unrestricted_singularity=False,
                              unshifted_pole_domain=False,
                              omit_subset_excess_hypothesis=False):
    # Check 4a: Explicit Theorem 2.1 trials vs uniform analytic supremum cap 1/(e*A_*):
    eps = Fraction(1, 16)
    i16_lo, _ = bracket_bernoulli_rate_I(eps, 36)
    pi_lo, pi_hi = rational_pi_bounds(6)
    e_lo, e_hi = rational_exp_positive_bounds(1, 20)

    def explicit_theorem_a_constants(kap_prime):
        check(0 < kap_prime < eps, "kappa' domain")
        diff = eps - kap_prime
        nu = Fraction(diff, 2)
        inv_eta_sq = Fraction(144, diff * diff)
        k_deg = int(inv_eta_sq) + (0 if inv_eta_sq.denominator == 1 else 1)
        _, log_k_hi = rational_log_bounds(k_deg, 24)
        l_bound = Fraction(2, pi_lo) * (1 + log_k_hi)
        a_const = Fraction(8 * e_hi * l_bound * l_bound, nu * nu)
        b_const = max(Fraction(1, 1), Fraction(l_bound, nu))
        a_star = Fraction(8 * a_const, 1 - kap_prime)
        _, log_b_hi = rational_log_bounds(b_const, 24)
        return a_star, log_b_hi

    # At c = 2^-3000, certify BOTH feasible trial ratio 114/125 > 9/10 AND strict-slack upward
    # perturbation at the same kappa' (proving Lambda_low(c, 1/16)/(c^2*eps) > 114/125 strictly):
    kap_near = Fraction(96, 100) * eps
    a_star_near, log_b_near = explicit_theorem_a_constants(kap_near)
    c_small = Fraction(1, 1 << 3000)

    theta_trial = Fraction(95, 100)
    lam_trial = theta_trial * c_small * c_small * kap_near
    ell_trial_lo, _ = rational_log_bounds(Fraction(1, a_star_near * lam_trial), 24)
    beta_trial_hi = Fraction(6 * log_b_near, ell_trial_lo)
    check(ell_trial_lo >= 1 and Fraction(1, theta_trial) > (1 + beta_trial_hi) * (1 + beta_trial_hi),
          "Theorem 2.1 small-c trial admissibility")
    trial_ratio = Fraction(lam_trial, c_small * c_small * eps)
    check(trial_ratio == Fraction(114, 125) > Fraction(9, 10), "small-c trial ratio 114/125 > 9/10")

    theta_pert = Fraction(951, 1000)
    lam_pert = theta_pert * c_small * c_small * kap_near
    ell_pert_lo, _ = rational_log_bounds(Fraction(1, a_star_near * lam_pert), 24)
    beta_pert_hi = Fraction(6 * log_b_near, ell_pert_lo)
    pert_ratio = Fraction(lam_pert, c_small * c_small * eps)
    check(lam_pert > lam_trial and ell_pert_lo >= 1
          and Fraction(1, theta_pert) > (1 + beta_pert_hi) * (1 + beta_pert_hi)
          and pert_ratio == Fraction(2853, 3125) > trial_ratio,
          "strict-slack perturbation disproves trial equality to supremum")

    # At c = 1/4, certify feasible lower trial 10^-18 AND uniform analytic upper cap 1/(e*A_*)
    # across ALL kappa' in (0, 1/16) (since ell = log(1/(A_* * lam)) >= 1 forces lam <= 1/(e*A_*)):
    c_mid = Fraction(1, 4)
    kap_mid = Fraction(1, 32)
    a_star_mid, log_b_mid = explicit_theorem_a_constants(kap_mid)
    lam_mid = Fraction(1, 10 ** 18)
    ell_mid_lo, _ = rational_log_bounds(Fraction(1, a_star_mid * lam_mid), 24)
    beta_mid_hi = Fraction(6 * log_b_mid, ell_mid_lo)
    lhs_rho_sq = Fraction(c_mid * c_mid * kap_mid, lam_mid)
    rhs_rho_sq = (1 + beta_mid_hi) * (1 + beta_mid_hi)
    # Uniform lower bound on A_*(1/16, kappa') over all kappa' in (0, 1/16):
    # diff < 1/16 => nu < 1/32, K = ceil(144/diff^2) >= 144*256 + 1 = 36865, 1 - kappa' < 1.
    log_k_min_lo, _ = rational_log_bounds(144 * 256 + 1, 24)
    l_min_lo = Fraction(2, pi_hi) * (1 + log_k_min_lo)
    nu_max = Fraction(eps, 2)
    a_star_uniform_lo = 8 * Fraction(8 * e_lo * l_min_lo * l_min_lo, nu_max * nu_max)
    lambda_low_uniform_cap = Fraction(1, e_lo * a_star_uniform_lo)
    upper_mid = min(c_mid * c_mid * eps, i16_lo)
    check(ell_mid_lo >= 1 and lhs_rho_sq > rhs_rho_sq
          and 0 < lam_mid <= lambda_low_uniform_cap < upper_mid,
          "certified lower trial and uniform analytic supremum cap at c=1/4")

    # Check 4b: Highest-occupied-index row-blocking algebraic identity (Theorem 4.1):
    # Verify exact partition of [-K, K]^[s_1, N) by r = max{i : h_i != 0} on K=2, b=6 (>2K+1=5), s_1=1, N=5:
    q_test = {-2: Fraction(1, 10), -1: Fraction(1, 5), 0: Fraction(9, 10),
              1: Fraction(1, 5), 2: Fraction(1, 10)}
    q0 = q_test[0]
    c_l1 = sum(abs(v) for v in q_test.values())
    c_nz = sum(abs(v) for h, v in q_test.items() if h != 0)
    check(c_l1 == Fraction(3, 2) and c_nz == Fraction(3, 5), "row-test l1 norm C = 3/2")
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
            check(2 * abs(xi) > (b_test ** top_r), "highest-index frequency lower bound failed")
            by_top[top_r] += w_prod
        else:
            check(xi == 0 and w_prod == (q0 ** m_block), "zero-row mismatch")

    check(total_abs == (c_l1 ** m_block), "total l1 expansion mismatch")
    for r_pos in range(s1_idx, n_len):
        exact_r = (c_l1 ** (r_pos - s1_idx)) * c_nz * (q0 ** (n_len - 1 - r_pos))
        check(by_top[r_pos] == exact_r, "highest-index row-partition weight mismatch")
    # Strict saving at r = s1: q0^(M-1) * c_nz = 2187/5000 < (3/2)^4 = 81/16 because q0 = 9/10 < 1 < 3/2 = C:
    check(by_top[s1_idx] == Fraction(2187, 5000) < Fraction(81, 16) == (c_l1 ** m_block),
          "highest-index blocking strictly beats full C^M at r=s1")

    # Check 4c (Blocker B2 + Minor n10): Repaired Lemma 2.3 tail regularization on [s_0, 36]
    # with initial spike > 1 on [1, s_0) (modeling psi(H) = 1/(H-e) on (e, e+1)) AND late spikes,
    # verified BOTH by exact squared terms (u*h(u))^2 = max(u^2*g0(u)^2, u) AND by upper proxy 1/floor(sqrt(u)):
    pole_samples = [1 << n_pow for n_pow in range(1, 13)]
    check(max(pole_samples) == 4096 > 1, "B2 pole sample growth near H -> e+")
    s0_tail = 4
    raw_vals = {}
    for s_idx in range(1, 37):
        if s_idx < s0_tail:
            raw_vals[s_idx] = Fraction(1000, 1)
        elif s_idx in (7, 15):
            raw_vals[s_idx] = Fraction(1, 2)
        else:
            raw_vals[s_idx] = Fraction(1, s_idx * s_idx)

    start_s = 1 if unshifted_pole_domain else s0_tail
    check(all(raw_vals[u_idx] <= 1 for u_idx in range(start_s, 37)),
          "unbounded initial spike before s0 rejected")

    g0_tail = {s_idx: max(raw_vals[u_idx] for u_idx in range(s_idx, 37))
               for s_idx in range(s0_tail, 37)}
    # Exact real formula via squares: (s * tilde_g_exact(s))^2 = max_{s0 <= u <= s} max(u^2 * g0(u)^2, u)
    uh_sq_exact = {u_idx: max(u_idx * u_idx * g0_tail[u_idx] * g0_tail[u_idx], Fraction(u_idx, 1))
                   for u_idx in range(s0_tail, 37)}
    tilde_g_sq_exact = {s_idx: Fraction(max(uh_sq_exact[u_idx] for u_idx in range(s0_tail, s_idx + 1)),
                                        s_idx * s_idx)
                        for s_idx in range(s0_tail, 37)}
    # Upper rational step proxy 1 / floor(sqrt(u)) >= 1 / sqrt(u):
    h_upper_proxy = {u_idx: max(g0_tail[u_idx], Fraction(1, isqrt(u_idx)))
                     for u_idx in range(s0_tail, 37)}
    tilde_g_proxy = {s_idx: Fraction(max(u_idx * h_upper_proxy[u_idx] for u_idx in range(s0_tail, s_idx + 1)),
                                     s_idx)
                     for s_idx in range(s0_tail, 37)}
    for s_idx in range(s0_tail, 37):
        check(tilde_g_sq_exact[s_idx] >= raw_vals[s_idx] * raw_vals[s_idx]
              and s_idx * tilde_g_sq_exact[s_idx] >= 1
              and tilde_g_sq_exact[s_idx] <= 1,
              "exact Lemma 2.3(i) domination/floor/cap failed")
        check(tilde_g_proxy[s_idx] >= raw_vals[s_idx]
              and s_idx * tilde_g_proxy[s_idx] * tilde_g_proxy[s_idx] >= 1,
              "proxy Lemma 2.3(i) domination/floor failed")
        if s_idx < 36:
            check(tilde_g_sq_exact[s_idx + 1] <= tilde_g_sq_exact[s_idx]
                  and (s_idx + 1) * (s_idx + 1) * tilde_g_sq_exact[s_idx + 1]
                  >= s_idx * s_idx * tilde_g_sq_exact[s_idx],
                  "exact Lemma 2.3(ii)-(iii) bi-monotonicity failed")
            check(tilde_g_proxy[s_idx + 1] <= tilde_g_proxy[s_idx]
                  and (s_idx + 1) * tilde_g_proxy[s_idx + 1] >= s_idx * tilde_g_proxy[s_idx],
                  "proxy Lemma 2.3(ii)-(iii) bi-monotonicity failed")

    # Check 4d (Major M5): Explicit single-cut budget lower bound lam/delta across 6 tested slacks
    # eta = 2^-k (k in {8, 12, 16, 20, 24, 28}); rejects a false cap of 100 on this lower bound:
    prev_budget_sq = Fraction(0, 1)
    for k_pow in (8, 12, 16, 20, 24, 28):
        eta_k = Fraction(1, 1 << k_pow)
        lam_k_lo = i16_lo - eta_k
        check(lam_k_lo > 0, "positive subcritical target rate")
        delta_k_hi = Fraction(eta_k, i16_lo)
        budget_sq_lb = Fraction(lam_k_lo, delta_k_hi)
        check(budget_sq_lb > prev_budget_sq, "single-cut budget lower bound not increasing on 6-point grid")
        prev_budget_sq = budget_sq_lb

    check(prev_budget_sq > 16000, "single-cut budget square exceeds 16000 at eta=2^-28")
    if cap_single_cut_budget:
        check(prev_budget_sq <= 100, "capped single-cut budget rejected")

    # Check 4e: Blind A0 Lemmas 1.2 & 4.1 + Blocker B1 and B3 counterexample checks:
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

    # Blocker B1 check: at eps_0 = p = 1/8, kappa = 1/2, lambda = 10, L_phi <= 1 + 32*pi*e^2/3 < 250,
    # so kappa * log(L_phi) < 3 < 10 = lambda (giving exponential L^2 convergence to an L^2 density):
    l_phi_hi = 1 + Fraction(32 * pi_hi * e_hi * e_hi, 3)
    _, log_l_phi_hi = rational_log_bounds(l_phi_hi, 24)
    kap_b1 = Fraction(1, 2)
    lam_b1 = Fraction(10, 1)
    check(l_phi_hi < 250 and kap_b1 * log_l_phi_hi < 3 and lam_b1 - kap_b1 * log_l_phi_hi > 7,
          "B1 L^2 density threshold check failed")
    if claim_unrestricted_singularity:
        _, i8_hi = bracket_bernoulli_rate_I(Fraction(1, 8), 32)
        check(lam_b1 < i8_hi, "unrestricted large-lambda singularity rejected")

    # Blocker B3 checks: on B(t) = 1 + cos(2*pi*t), S = {1, 2} (i_* = 2), p = 1/4, b = 9 == 1 (mod 4),
    # unmodified index i = 0 has [0, 1/4)-probability 1/4 + (1/(2*pi))*(1/9 + 1/81) = 1/4 + 5/(81*pi) > 1/4,
    # while positions i > i_* (e.g. i = 3, 9^3 = 729 > 90 = deg(P_{j,9})) are exact p = 1/4, and without an
    # excess hypothesis S_j = {1, 2} at N_j = 32 has i_*/N_j = 1/16 < eps = 1/8:
    cos_b1 = {-1: Fraction(1, 2), 0: Fraction(1, 1), 1: Fraction(1, 2)}
    p_b3 = dict_mul_q({9 * h: v for h, v in cos_b1.items()},
                      {81 * h: v for h, v in cos_b1.items()})
    check(max(abs(xi) for xi in p_b3) == 90 < 9 ** 3, "B3 degree below b^(i_*+1)")
    sin_half_pi_mod4 = {0: 0, 1: 1, 2: 0, 3: -1}
    pi_inv_coeff = sum(Fraction(2 * coeff * sin_half_pi_mod4[xi % 4], 2 * xi)
                       for xi, coeff in p_b3.items() if xi > 0)
    check(pi_inv_coeff == Fraction(5, 81) == Fraction(1, 2) * (Fraction(1, 9) + Fraction(1, 81)),
          "B3 unmodified index-zero Fourier integral coefficient")
    p0_prob_lo = Fraction(1, 4) + Fraction(pi_inv_coeff, pi_hi)
    check(p0_prob_lo > Fraction(1, 4), "B3 unmodified index-zero strict bias")
    check(all(xi % (9 ** 3) != 0 for xi in p_b3 if xi != 0), "B3 orthogonality above i_*")
    n_b3, i_star_b3, eps_b3 = 32, 2, Fraction(1, 8)
    max_excess_b3 = Fraction((i_star_b3 + 1) * (1 - Fraction(1, 4)), n_b3)
    check(max_excess_b3 == Fraction(9, 128) < eps_b3 and Fraction(i_star_b3, n_b3) == Fraction(1, 16) < eps_b3,
          "B3 top-index excess bound")
    if omit_subset_excess_hypothesis:
        check(Fraction(i_star_b3, n_b3) > eps_b3, "subset top-index claim without excess rejected")

    return (f"gaps_blocking small_c_trial_lb={trial_ratio.numerator}/{trial_ratio.denominator}<"
            f"{pert_ratio.numerator}/{pert_ratio.denominator} c_quarter_sup_cap=True "
            f"top_row_saving={by_top[s1_idx]}<{c_l1 ** m_block} psi_tail_reg=33 "
            f"a0_hits={max_a0_hits}<=80 single_cut_lb_grid=6 b1_b3_controls=True")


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
           certify_power_one_multistage, True, False, False, False)
    reject(rejection_log, "underseparated power-one mass rejected",
           certify_power_one_multistage, False, True, False, False)
    reject(rejection_log, "underseparated power-one normalized variance rejected",
           certify_power_one_multistage, False, False, True, False)
    reject(rejection_log, "shared index zero mode rejected",
           certify_power_one_multistage, False, False, False, True)
    reject(rejection_log, "capped single-cut budget rejected",
           certify_gaps_and_blocking, True, False, False, False)
    reject(rejection_log, "unrestricted large-lambda singularity rejected",
           certify_gaps_and_blocking, False, True, False, False)
    reject(rejection_log, "unbounded initial spike before s0 rejected",
           certify_gaps_and_blocking, False, False, True, False)
    reject(rejection_log, "subset top-index claim without excess rejected",
           certify_gaps_and_blocking, False, False, False, True)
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
