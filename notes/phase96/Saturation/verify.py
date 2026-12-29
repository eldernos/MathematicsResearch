"""Exact zero-float dual-method finite verifier for Phase 96 Package D (Finite Fourier Saturation at eps = 1/2).

Standard library only; zero floating-point literals or operations, zero complex numbers,
zero true-division operators, and zero assert statements (all enforced at the AST level over
this file's own source bytes, together with a zero-CR byte check).

Combines Method 1 (exact sparse Fourier coefficient dictionaries over Q and over the cyclotomic
ring Q[z]/(z^8 + 1) representing z = exp(2*pi*i / 16)) with Method 2 (exact spatial-domain
pointwise regular-grid quadrature modulo Lucas-certified primes p_fast = 7 * 17 * 2^23 + 1 and
p_big = 3^137 * 2^24 + 1).
"""

import ast
from fractions import Fraction
from itertools import product
from math import comb, factorial, lcm
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))

# Lucas-certified NTT primes:
# p_fast = 7 * 17 * 2^23 + 1 = 998244353 (primitive root 3)
# p_big  = 3^137 * 2^24 + 1 (242-bit Pierpont prime, primitive root 7)
PRIME_FAST = 7 * 17 * (1 << 23) + 1
PRIMITIVE_ROOT_FAST = 3
PRIME_EXP3 = 137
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
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 0" + ".5\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "z = 2" + "j\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 1 / 2\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 3\nx /= 2\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "ass" + "ert True\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "y = fl" + "oat(1)\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "w = comp" + "lex(1, 0)\n")
    return lines


# ---------------------------------------------------------------------------
# Exact rational calculus enclosures (log, exp, pi, Bernoulli rate I(eps))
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


def rational_log_bounds(x_val, terms=48):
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


def rational_exp_positive_bounds(x_val, terms=30):
    x_q = Fraction(x_val)
    check(0 < x_q <= 8 and terms > 16, "exp domain")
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
    check(inv_m >= 5 and pairs >= 1, "arctan domain")
    m2 = inv_m * inv_m
    den_pow = inv_m
    lo = Fraction(0, 1)
    for k in range(pairs):
        odd_pos = 4 * k + 1
        odd_neg = 4 * k + 3
        term_pos = Fraction(1, odd_pos * den_pow)
        den_pow *= m2
        term_neg = Fraction(1, odd_neg * den_pow)
        den_pow *= m2
        lo += term_pos - term_neg
    next_odd = 4 * pairs + 1
    hi = lo + Fraction(1, next_odd * den_pow)
    return lo, hi


def rational_pi_bounds(pairs=8):
    a5_lo, a5_hi = _arctan_unit_fraction_bounds(5, pairs)
    a239_lo, a239_hi = _arctan_unit_fraction_bounds(239, pairs)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def kl_bounds_slope_curv(eps, p_val, terms=48):
    q_val = p_val + eps
    check(0 < p_val < q_val < 1, "kl domain")
    l1_lo, l1_hi = rational_log_bounds(Fraction(q_val, p_val), terms)
    l2_lo, l2_hi = rational_log_bounds(Fraction(1 - q_val, 1 - p_val), terms)
    val_lo = q_val * l1_lo + (1 - q_val) * l2_lo
    val_hi = q_val * l1_hi + (1 - q_val) * l2_hi
    corr = Fraction(eps, p_val * (1 - p_val))
    slope_lo = l1_lo - l2_hi - corr
    slope_hi = l1_hi - l2_lo - corr
    curv_exact = (Fraction(eps * eps, p_val * p_val * q_val)
                  + Fraction(eps * eps, (1 - p_val) * (1 - p_val) * (1 - q_val)))
    return val_lo, val_hi, slope_lo, slope_hi, curv_exact


def bracket_minimizer_and_rate(eps, steps=54, terms=52):
    lo_p = Fraction(1, 1000000)
    hi_p = 1 - eps - Fraction(1, 1000000)
    check(0 < lo_p < hi_p < 1 - eps, "I(eps) bracket domain")
    _, _, _, d_lo_hi, c_lo = kl_bounds_slope_curv(eps, lo_p, terms)
    _, _, d_hi_lo, _, c_hi = kl_bounds_slope_curv(eps, hi_p, terms)
    check(d_lo_hi < 0 < d_hi_lo and c_lo > 0 and c_hi > 0, "endpoint slopes and convexity")
    for _ in range(steps):
        mid = Fraction(lo_p + hi_p, 2)
        _, _, d_m_lo, d_m_hi, c_m = kl_bounds_slope_curv(eps, mid, terms)
        check(c_m > 0, "interior strict convexity")
        if d_m_hi < 0:
            lo_p = mid
        elif d_m_lo > 0:
            hi_p = mid
        else:
            break
    v_l_lo, v_l_hi, d_l_lo, d_l_hi, _ = kl_bounds_slope_curv(eps, lo_p, terms)
    _, v_r_hi, d_r_lo, _, _ = kl_bounds_slope_curv(eps, hi_p, terms)
    check(d_l_hi < 0 < d_r_lo, "certified derivative sign change")
    i_lo = v_l_lo + d_l_lo * (hi_p - lo_p)
    i_hi = min(v_l_hi, v_r_hi)
    check(2 * eps * eps < i_lo < i_hi, "Pinsker strictness")
    return lo_p, hi_p, i_lo, i_hi


# ---------------------------------------------------------------------------
# Lucas primality, modular NTT/DFT quadrature, and cyclotomic Q[z]/(z^8 + 1)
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
    check(q_den >= 1 and 2 * q_den * norm_bound + 1 < p_mod, "insufficient prime modulus for exact lift")
    scaled = (res_mod * q_den) % p_mod
    if 2 * scaled > p_mod:
        scaled -= p_mod
    check(abs(scaled) <= q_den * norm_bound, "lifted numerator exceeds certified bound")
    return Fraction(scaled, q_den)


CYC_ZERO = tuple(Fraction(0, 1) for _ in range(8))


def cyc_rat(q_val):
    return (Fraction(q_val),) + tuple(Fraction(0, 1) for _ in range(7))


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


def cyc_conj(val):
    # Conjugation in Q[z]/(z^8 + 1) maps z^k (1 <= k <= 7) to z^(-k) = -z^(8 - k).
    return (val[0],) + tuple(-val[8 - idx] for idx in range(1, 8))


def cyc_mod_sq(val):
    # conj(val) * val lies in the real subring Q[z + z^(-1)] of Q[z]/(z^8 + 1).
    # In the power basis {1, z, ..., z^7}, component 0 need not equal the real value |val|^2
    # when non-constant components survive (e.g. |1 + z|^2 = 2 + z - z^7); component 0 equals
    # |val|^2 whenever components 1..7 all vanish (such as pure monomial phases r * z^m or Q[i] = Q[z^4]).
    prod_val = cyc_mul(cyc_conj(val), val)
    return prod_val


def cyc_is_zero(val):
    return all(c_val == 0 for c_val in val)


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
            cur = cyc_add(out.get(freq, CYC_ZERO), cyc_mul(v_a, v_b))
            if cyc_is_zero(cur):
                out.pop(freq, None)
            else:
                out[freq] = cur
    return out


def fejer_dict_q(deg_d):
    check(deg_d >= 1, "Fejer degree")
    return {h: Fraction(deg_d + 1 - abs(h), deg_d + 1) for h in range(-deg_d, deg_d + 1)}


def exact_star_and_extreme_discrepancy(points_q):
    # Exact rational star and extreme discrepancy on [0, 1) under half-open intervals [u, v).
    n_len = len(points_q)
    check(n_len >= 1 and all(0 <= pt < 1 for pt in points_q), "sample points out of [0, 1)")
    pts = sorted(points_q)
    # Star discrepancy: sup_{0 <= v <= 1} |#{y_i < v}/N - v|
    # Achieved at sample values (right limit after last tie vs value at first tie).
    star_d = Fraction(0, 1)
    idx = 0
    while idx < n_len:
        val = pts[idx]
        first_idx = idx
        while idx + 1 < n_len and pts[idx + 1] == val:
            idx += 1
        last_idx = idx
        deficit = val - Fraction(first_idx, n_len)
        excess = Fraction(last_idx + 1, n_len) - val
        star_d = max(star_d, abs(deficit), abs(excess))
        idx += 1
    # Extreme discrepancy sup_{0 <= u <= v <= 1} |E([u, v))| equals sup_v E([0, v)) - inf_u E([0, u)),
    # where E([0, v)) = #{y_i < v}/N - v takes supremum max(0, max_i ((last_i+1)/N - y_i))
    # and infimum min(0, min_i (first_i/N - y_i)).
    sup_e = Fraction(0, 1)
    inf_e = Fraction(0, 1)
    idx = 0
    while idx < n_len:
        val = pts[idx]
        first_idx = idx
        while idx + 1 < n_len and pts[idx + 1] == val:
            idx += 1
        last_idx = idx
        sup_e = max(sup_e, Fraction(last_idx + 1, n_len) - val)
        inf_e = min(inf_e, Fraction(first_idx, n_len) - val)
        idx += 1
    ext_d = sup_e - inf_e
    check(star_d <= ext_d <= 2 * star_d, "star vs extreme discrepancy bounds")
    return star_d, ext_d


# ---------------------------------------------------------------------------
# 1. Exact eps = 1/2 variational constants, false-value exclusions, and bounds
# ---------------------------------------------------------------------------

def certify_half_tolerance_constants(claim_ln2=False,
                                     claim_half_ln3=False,
                                     claim_star_forces_extreme=False):
    eps = Fraction(1, 2)
    p_lo, p_hi, i_lo, i_hi = bracket_minimizer_and_rate(eps, steps=60, terms=60)

    p_15_lo = int(p_lo * (10 ** 15))
    p_15_hi = int(p_hi * (10 ** 15)) + 1
    i_15_lo = int(i_lo * (10 ** 15))
    i_15_hi = int(i_hi * (10 ** 15)) + 1
    check((p_15_lo, p_15_hi) == (324619762202819, 324619762202820), "10^15 * p_*(1/2) enclosure")
    check((i_15_lo, i_15_hi) == (532297908891999, 532297908892000), "10^15 * I(1/2) enclosure")
    check(Fraction(1, 4) < p_lo < p_hi < Fraction(1, 3), "p_*(1/2) in (1/4, 1/3)")

    # Stationarity-simplified formula check:
    # At f'(p_*) = 0, I(1/2) = (2*p_* + 1)/(4*p_*(1 - p_*)) - ln(2*(1 - p_*)/(1 - 2*p_*)).
    # Verify interval overlap between stationarity expression on [p_lo, p_hi] and [i_lo, i_hi]:
    rat_term_lo = Fraction(2 * p_lo + 1, 4 * p_hi * (1 - p_hi))
    rat_term_hi = Fraction(2 * p_hi + 1, 4 * p_lo * (1 - p_lo))
    # 2*(1 - p)/(1 - 2*p) = 1 + 1/(1 - 2*p) is strictly increasing on (0, 1/2):
    arg_lo = Fraction(2 * (1 - p_lo), 1 - 2 * p_lo)
    arg_hi = Fraction(2 * (1 - p_hi), 1 - 2 * p_hi)
    log_a_lo, _ = rational_log_bounds(arg_lo, 48)
    _, log_a_hi = rational_log_bounds(arg_hi, 48)
    stat_i_lo = rat_term_lo - log_a_hi
    stat_i_hi = rat_term_hi - log_a_lo
    check(max(i_lo, stat_i_lo) < min(i_hi, stat_i_hi), "stationarity formula mismatch for I(1/2)")

    # Exclude BOTH false candidates for I(1/2):
    # (a) Right-boundary limit p -> (1/2)- gives ln 2 ~ 0.69314718 > I(1/2):
    ln2_lo, ln2_hi = rational_log_bounds(2, 48)
    if claim_ln2:
        check(i_lo <= ln2_lo <= i_hi, "false I(1/2)=ln(2) rejected")
    # (b) Symmetric midpoint p = 1/4 gives D_KL(3/4 || 1/4) = (1/2) ln 3 ~ 0.54930614 > I(1/2),
    # with negative derivative f'(1/4) = 2 ln 3 - 8/3 < -469/1000 < 0:
    mid_lo, mid_hi, slope_quarter_lo, slope_quarter_hi, curv_quarter = kl_bounds_slope_curv(
        eps, Fraction(1, 4), 48
    )
    ln3_lo, ln3_hi = rational_log_bounds(3, 48)
    check(mid_lo <= Fraction(1, 2) * ln3_hi and Fraction(1, 2) * ln3_lo <= mid_hi,
          "D_KL(3/4||1/4) != (1/2)*ln(3)")
    check(slope_quarter_hi < Fraction(-469, 1000) < 0 and curv_quarter == Fraction(64, 9),
          "midpoint slope/curvature at p=1/4")
    if claim_half_ln3:
        check(i_hi >= Fraction(1, 2) * ln3_lo, "false I(1/2)=(1/2)*ln(3) rejected")

    # KL reflection asymmetry check at p = 1/8 vs 1/2 - 1/8 = 3/8:
    # f(1/8) = D_KL(5/8 || 1/8), f(3/8) = D_KL(7/8 || 3/8) = D_KL(1/8 || 5/8) != f(1/8):
    v_1_8_lo, _, _, _, _ = kl_bounds_slope_curv(eps, Fraction(1, 8), 40)
    _, v_3_8_hi, _, _, _ = kl_bounds_slope_curv(eps, Fraction(3, 8), 40)
    check(v_1_8_lo > v_3_8_hi, "KL reflection asymmetry f(1/8) > f(3/8)")

    check(Fraction(1, 2) < i_lo < i_hi < Fraction(1, 2) * ln3_lo < ln2_lo,
          "strict chain 1/2 < I(1/2) < (1/2)ln(3) < ln(2)")

    # Saturation floor sqrt(I(1/2) / (1/2)) = sqrt(2 * I(1/2)) certified via exact squares:
    two_i_lo = 2 * i_lo
    two_i_hi = 2 * i_hi
    c_floor_lo = Fraction(1031792526520714, 10 ** 15)
    c_floor_hi = Fraction(1031792526520715, 10 ** 15)
    check(1 < c_floor_lo * c_floor_lo < two_i_lo < two_i_hi < c_floor_hi * c_floor_hi,
          "10^15 * sqrt(2*I(1/2)) square enclosure")

    # Optimal tilt M'(1/2) = 1 / (2 * p_*(1/2) * (1 - p_*(1/2))):
    m_prime_lo = Fraction(1, 2 * p_hi * (1 - p_hi))
    m_prime_hi = Fraction(1, 2 * p_lo * (1 - p_lo))
    check(Fraction(2280587294132, 10 ** 12) < m_prime_lo < m_prime_hi < Fraction(2280587294133, 10 ** 12),
          "10^12 * M'(1/2) enclosure")

    # Star-vs-extreme discrepancy separation witness at eps = 1/2:
    # 16 symmetric centered points x_k = 5/16 + 3*(2*k+1)/256 in (5/16, 11/16) satisfy x_k + x_{15-k} = 1,
    # giving exact D_16^* = 83/256 <= 1/2 < 83/128 = 2 * D_16^* = D_16:
    centered_pts = [Fraction(5, 16) + Fraction(3 * (2 * k_idx + 1), 256) for k_idx in range(16)]
    d_star_16, d_ext_16 = exact_star_and_extreme_discrepancy(centered_pts)
    check(d_star_16 == Fraction(83, 256) <= eps and d_ext_16 == Fraction(83, 128) == 2 * d_star_16 > eps,
          "centered 16-point star-vs-extreme separation at eps=1/2")
    if claim_star_forces_extreme:
        check(d_ext_16 <= eps, "false star-forces-extreme at eps=1/2 rejected")

    # Explicit all-c lower bound Lambda_low(c, 1/2) trials + c=1 admissibility lam_0(1/2) = 10^-7
    # + explicit large-c doubly-exponential gap constants (C_0 = 6000000, b_1 = 1/10000, c_1 = 140000):
    pi_lo, pi_hi = rational_pi_bounds(8)
    e_lo, e_hi = rational_exp_positive_bounds(1, 24)

    def theorem_2_1_constants_half(kap_prime):
        check(0 < kap_prime < eps, "kappa' domain at eps=1/2")
        diff = eps - kap_prime
        nu = Fraction(diff, 2)
        inv_eta_sq = Fraction(144, diff * diff)
        k_deg = int(inv_eta_sq) + (0 if inv_eta_sq.denominator == 1 else 1)
        _, log_k_hi = rational_log_bounds(k_deg, 28)
        l_bound = Fraction(2, pi_lo) * (1 + log_k_hi)
        a_const = Fraction(8 * e_hi * l_bound * l_bound, nu * nu)
        b_const = max(Fraction(1, 1), Fraction(l_bound, nu))
        a_star = Fraction(8 * a_const, 1 - kap_prime)
        _, log_b_hi = rational_log_bounds(b_const, 28)
        return k_deg, a_star, log_b_hi

    # Small-c trial and strict upward perturbation at eps = 1/2, c = 2^-3000:
    kap_near = Fraction(96, 100) * eps
    _, a_star_near, log_b_near = theorem_2_1_constants_half(kap_near)
    c_small = Fraction(1, 1 << 3000)
    lam_trial = Fraction(95, 100) * c_small * c_small * kap_near
    ell_t_lo, _ = rational_log_bounds(Fraction(1, a_star_near * lam_trial), 28)
    beta_t_hi = Fraction(6 * log_b_near, ell_t_lo)
    lam_pert = Fraction(951, 1000) * c_small * c_small * kap_near
    ell_p_lo, _ = rational_log_bounds(Fraction(1, a_star_near * lam_pert), 28)
    beta_p_hi = Fraction(6 * log_b_near, ell_p_lo)
    check(ell_t_lo >= 1 and Fraction(100, 95) > (1 + beta_t_hi) * (1 + beta_t_hi),
          "small-c trial failed at eps=1/2")
    check(ell_p_lo >= 1 and Fraction(1000, 951) > (1 + beta_p_hi) * (1 + beta_p_hi),
          "small-c upward perturbation failed at eps=1/2")

    # Admissible small-base rate lam_0(1/2) = 10^-7 at c = 1, kappa' = 1/4:
    k_deg_q, a_star_q, log_b_q = theorem_2_1_constants_half(Fraction(1, 4))
    lam_0 = Fraction(1, 10 ** 7)
    ell_0_lo, _ = rational_log_bounds(Fraction(1, a_star_q * lam_0), 28)
    beta_0_hi = Fraction(6 * log_b_q, ell_0_lo)
    rho_0_sq = Fraction(Fraction(1, 4), lam_0)
    check(k_deg_q == 2304 and ell_0_lo > 3 and rho_0_sq > (1 + beta_0_hi) * (1 + beta_0_hi),
          "lam_0(1/2)=10^-7 admissibility at c=1")

    # Uniform analytic supremum cap on Theorem 2.1(2) over all kappa' in (0, 1/2):
    # diff < 1/2 => nu < 1/4, K >= ceil(144 / (1/4)) + 1 = 577, 1 - kappa' < 1.
    log_577_lo, _ = rational_log_bounds(577, 28)
    l_min_lo = Fraction(2, pi_hi) * (1 + log_577_lo)
    a_star_unif_lo = 8 * Fraction(8 * e_lo * l_min_lo * l_min_lo, Fraction(1, 16))
    check(lam_0 <= Fraction(1, e_lo * a_star_unif_lo) < i_lo,
          "uniform analytic cap on Lambda_low(1, 1/2)")

    # Certify boundary-capped majorant margins and c_1(1/2) = 140000 for b_1(1/2) = 1/10000:
    # e^{-I(1/2)} = 1 / e^{I(1/2)}:
    _, exp_i_hi = rational_exp_positive_bounds(i_hi, 24)
    e_neg_i_lo = Fraction(1, exp_i_hi)
    # Left cap t_1 = 7, p_min = 1/4000, d > 31/64: m(p, d, 7) < e^{-217/64} * (1 + (e^7 - 1)/4000)
    exp_217_64_lo, _ = rational_exp_positive_bounds(Fraction(217, 64), 28)
    _, exp_7_hi = rational_exp_positive_bounds(7, 30)
    m_left_hi = Fraction(1 + Fraction(exp_7_hi - 1, 4000), exp_217_64_lo)
    # Right cap t_2 = 4, q_min = 1/200, d > 31/64: m(p, d, 4) <= (31/64)*e^{-199/50} + (33/64)*e^{1/50}
    exp_199_50_lo, _ = rational_exp_positive_bounds(Fraction(199, 50), 28)
    _, exp_1_50_hi = rational_exp_positive_bounds(Fraction(1, 50), 24)
    m_right_hi = Fraction(31, 64 * exp_199_50_lo) + Fraction(33, 64) * exp_1_50_hi
    eta_0 = Fraction(1, 8)
    check(e_neg_i_lo - m_left_hi > Fraction(1, 16) * eta_0
          and e_neg_i_lo - m_right_hi > Fraction(1, 16) * eta_0
          and e_neg_i_lo * Fraction(1, 8) > Fraction(1, 16),
          "uniform pre-smoothing margin > eta/16 across all three arc regimes")

    w_max = 800000
    a_1_deg = 1024 * w_max * w_max
    _, log_2a1_hi = rational_log_bounds(2 * a_1_deg, 28)
    # For eta in (0, 1/8], ln(e^2/eta) = 2 + ln(1/eta) >= 2 + 3*ln(2) > 4:
    c_0_cap = 6000000
    factor_log = 2 + Fraction(log_2a1_hi - 3, 4)
    check(1 + Fraction(2 * w_max, pi_lo) * factor_log < c_0_cap,
          "C_0(1/2) = 6000000 majorant l1 bound")

    # Verify sqrt(lam_0 / 2) > 1 / 4473 (since 2 * 10^7 < 4473^2 = 20007729), b_1 = 1/10000, c_1 = 140000:
    check(2 * (10 ** 7) < 4473 * 4473, "1/4473 < sqrt(lam_0(1/2)/2)")
    b_1 = Fraction(1, 10000)
    c_1 = 140000
    _, log_c0_hi = rational_log_bounds(c_0_cap, 28)
    check(Fraction(c_1, 4473) > i_hi + log_c0_hi + b_1 * c_1 and b_1 * c_1 == 14,
          "c_1(1/2) = 140000 large-c gap onset")

    return (f"eps_half p*10^15 in ({p_15_lo},{p_15_hi}) I*10^15 in ({i_15_lo},{i_15_hi}) "
            f"c_floor*10^15 in (1031792526520714,1031792526520715) lam0=10^-7 b1=1/10000 c1=140000")


# ---------------------------------------------------------------------------
# 2. Concrete zero-leakage Jackson witness in M_1^glob (c = 1) at eps = 1/2
# ---------------------------------------------------------------------------

def jackson_tetrahedral_dict(m_par):
    # G_m(z) = (sin(m*pi*z)/sin(pi*z))^4 = (sum_{|r|<m} (m - |r|) e(r z))^2, degree 2m - 2.
    # Exact Fourier coefficient at h (|h| <= 2m - 2):
    # comb(2m - |h| + 1, 3) - 4 * comb(max(0, m - |h| + 1), 3).
    check(m_par >= 2, "Jackson parameter m >= 2")
    out = {}
    deg = 2 * m_par - 2
    for h in range(-deg, deg + 1):
        k_abs = abs(h)
        rem_inner = m_par - k_abs + 1
        inner_c = comb(rem_inner, 3) if rem_inner >= 3 else 0
        val = comb(2 * m_par - k_abs + 1, 3) - 4 * inner_c
        check(val > 0, "Jackson coefficient positivity")
        out[h] = Fraction(val, 1)
    return out


def certify_unit_c_jackson_witness(use_single_fejer=False, under_onset_n1=False):
    certify_lucas_prime(PRIME_FAST, PRIMITIVE_ROOT_FAST, (2, 7, 17), 23)
    certify_lucas_prime(PRIME_BIG, PRIMITIVE_ROOT_BIG, (2, 3), 24)

    # Check 2a: Tetrahedral binomial identity == direct Fejer-squared convolution for m in {2, 3, 5, 8, 16}:
    for m_chk in (2, 3, 5, 8, 16):
        tri = {r: Fraction(m_chk - abs(r), 1) for r in range(-(m_chk - 1), m_chk)}
        check(dict_mul_q(tri, tri) == jackson_tetrahedral_dict(m_chk),
              "Jackson tetrahedral identity mismatch")

    _, _, i_half_lo, _ = bracket_minimizer_and_rate(Fraction(1, 2), steps=44, terms=44)

    if use_single_fejer:
        # Single-order Fejer pair (psi_d, B_d) has tilted mean mu_* = d*(2d+1)/(3*(d+1)^2) < 2/3,
        # so for every kappa <= lambda < I(1/2) < 3/4, kappa * mu_* < (3/4)*(2/3) = 1/2:
        deg_f = 255
        mu_fejer = Fraction(deg_f * (2 * deg_f + 1), 3 * (deg_f + 1) * (deg_f + 1))
        kap_try = Fraction(527, 1000)
        check(mu_fejer < Fraction(2, 3) and kap_try * mu_fejer - Fraction(1, 128) > Fraction(1, 2),
              "single-Fejer c=1 witness at eps=1/2 rejected")

    # Check 2b: Certify 1 / sin^4(pi / 256) < 44096486 < 128^4 = 268435456:
    pi_lo, pi_hi = rational_pi_bounds(8)
    u_lo = Fraction(pi_lo, 256)
    u_hi = Fraction(pi_hi, 256)
    sin_lo = u_lo - Fraction(u_hi * u_hi * u_hi, 6)
    cap_256 = 44096486
    peak_128 = 128 ** 4
    check(sin_lo > 0 and Fraction(1, sin_lo ** 4) < cap_256 < peak_128 == 268435456,
          "sin^4(pi/256) zero-leakage cap failed")

    # Build unshifted Fourier dictionaries of psi_J (m1 = 128, deg 254) and B_J (m2 = 512, deg 1022);
    # common translation by t_0 = 1/256 multiplies hat(f)(h) by e(-h/256), leaving all zero-frequency
    # product integrals and l1 norms strictly invariant (independently cross-checked with explicit
    # shift t_0 = 1/256 = 8/2048 in Method 2 spatial quadrature below!).
    g128 = jackson_tetrahedral_dict(128)
    g512 = jackson_tetrahedral_dict(512)
    g512_0 = g512[0]
    eta_0 = Fraction(1, 512)
    den_psi = Fraction(peak_128 - cap_256, 1)

    psi_q = {}
    for h, val in g128.items():
        num = val - (cap_256 if h == 0 else 0)
        if num != 0:
            psi_q[h] = Fraction(num, den_psi)

    b_q = {}
    for h, val in g512.items():
        coeff = (1 - eta_0) * Fraction(val, g512_0) + (eta_0 if h == 0 else Fraction(0, 1))
        b_q[h] = coeff

    b_l1 = sum(abs(v) for v in b_q.values())
    check(g512_0 == 89478656 and b_l1 == Fraction(68585433771, 89478656) < 767 < 1024,
          "exact ||B_J||_l1 bound")

    # Method 1 exact tilted mean mu_* and tilted variance sigma_*^2:
    mu_star_m1 = sum(psi_q[h] * b_q.get(-h, Fraction(0, 1)) for h in psi_q)
    tau_0 = Fraction(241, 250)
    kap = Fraction(527, 1000)
    lam = Fraction(133, 250)
    p_arc = Fraction(1, 128)
    excess_lb = kap * tau_0 - p_arc
    check(mu_star_m1 > tau_0 and excess_lb == Fraction(1000431, 2000000) > Fraction(1, 2),
          "Jackson witness tilted mean and discrepancy excess > 1/2")
    check(kap < lam < i_half_lo and Fraction(lam, kap) == Fraction(532, 527) > 1,
          "Jackson witness rate below I(1/2) with lam/kap > 1")

    psi_c = dict(psi_q)
    psi_c[0] = psi_c.get(0, Fraction(0, 1)) - mu_star_m1
    psi_c_sq = dict_mul_q(psi_c, psi_c)
    sigma_sq_m1 = sum(psi_c_sq[h] * b_q.get(-h, Fraction(0, 1)) for h in psi_c_sq)
    check(0 < sigma_sq_m1 < Fraction(1, 50), "Jackson witness tilted variance bound")

    # Method 2: 2048-node spatial-domain quadrature modulo PRIME_BIG with explicit shift
    # t_0 = 1/256 = 8/2048 (zero aliasing: 2*254 + 1022 = 1530 < 2048).
    # Note F_{PRIME_BIG} has no real order: this loop checks peak placement k = 8 in {0, ..., 15},
    # shifted even-256th-node zeros of G_128, and independently reproduces mass 1 and mean mu_*,
    # using mu_star_m1 (reduced mod PRIME_BIG) to center the variance quadrature.
    m_grid = 2048
    check(2 * 254 + 1022 < m_grid, "Method 2 Jackson aliasing guard")
    omega = modular_root_of_unity(PRIME_BIG, PRIMITIVE_ROOT_BIG, m_grid)
    inv_m = pow(m_grid, PRIME_BIG - 2, PRIME_BIG)
    inv_512 = pow(512, PRIME_BIG - 2, PRIME_BIG)
    inv_g512_0 = pow(int(g512_0), PRIME_BIG - 2, PRIME_BIG)
    inv_den_psi = pow(int(den_psi), PRIME_BIG - 2, PRIME_BIG)
    mu_mod = (mu_star_m1.numerator * pow(mu_star_m1.denominator, PRIME_BIG - 2, PRIME_BIG)) % PRIME_BIG

    acc_mass = 0
    acc_mean = 0
    acc_var = 0
    shift_step = 8  # t_0 = 1/256 = 8 / 2048 inside [0, 1/128) <-> k in {0, ..., 15}
    for k_idx in range(m_grid):
        delta = k_idx - shift_step
        if delta == 0:
            g128_k = peak_128 % PRIME_BIG
            g512_k = (512 ** 4) % PRIME_BIG
            if k_idx >= 16:
                raise ValueError("peak outside [0, 1/128)")
        else:
            z_p = pow(omega, delta % m_grid, PRIME_BIG)
            z_n = pow(omega, (-delta) % m_grid, PRIME_BIG)
            # Geometric sum 1 + z + ... + z^(m-1) = (z^m - 1) * (z - 1)^(-1):
            inv_zp_m1 = pow((z_p - 1) % PRIME_BIG, PRIME_BIG - 2, PRIME_BIG)
            inv_zn_m1 = pow((z_n - 1) % PRIME_BIG, PRIME_BIG - 2, PRIME_BIG)
            s128_p = ((pow(z_p, 128, PRIME_BIG) - 1) * inv_zp_m1) % PRIME_BIG
            s128_n = ((pow(z_n, 128, PRIME_BIG) - 1) * inv_zn_m1) % PRIME_BIG
            d128 = (s128_p * s128_n) % PRIME_BIG
            g128_k = (d128 * d128) % PRIME_BIG

            s512_p = ((pow(z_p, 512, PRIME_BIG) - 1) * inv_zp_m1) % PRIME_BIG
            s512_n = ((pow(z_n, 512, PRIME_BIG) - 1) * inv_zn_m1) % PRIME_BIG
            d512 = (s512_p * s512_n) % PRIME_BIG
            g512_k = (d512 * d512) % PRIME_BIG

            # At even 256th shifts delta = 16*m != 0 (mod 2048), sin(128*pi*(2m/256)) = sin(m*pi) = 0:
            if delta % 8 == 0 and (delta // 8) % 2 == 0:
                check(g128_k == 0, "G_128 zero at even 256th shift failed")

        b_k = ((511 * g512_k * inv_g512_0 + 1) * inv_512) % PRIME_BIG
        psi_k = ((g128_k - cap_256) * inv_den_psi) % PRIME_BIG
        diff_k = (psi_k - mu_mod) % PRIME_BIG
        acc_mass = (acc_mass + b_k) % PRIME_BIG
        acc_mean = (acc_mean + psi_k * b_k) % PRIME_BIG
        acc_var = (acc_var + diff_k * diff_k * b_k) % PRIME_BIG

    q_b_den = 512 * int(g512_0)
    q_mean_den = int(den_psi) * q_b_den
    q_diff_den = lcm(int(den_psi), mu_star_m1.denominator)
    q_var_den = q_diff_den * q_diff_den * q_b_den
    mass_m2 = lift_modular_fraction((acc_mass * inv_m) % PRIME_BIG, q_b_den, 2, PRIME_BIG)
    mu_star_m2 = lift_modular_fraction((acc_mean * inv_m) % PRIME_BIG, q_mean_den, 2, PRIME_BIG)
    sigma_sq_m2 = lift_modular_fraction((acc_var * inv_m) % PRIME_BIG, q_var_den, 2, PRIME_BIG)
    check(mass_m2 == 1 and mu_star_m2 == mu_star_m1 and sigma_sq_m2 == sigma_sq_m1,
          "Method 1 vs Method 2 mismatch on c=1 Jackson witness")

    # Check 2c: Global unit-prefactor c = 1 onset at N_1 = 16000 (1000 | N_j, pre-stage budget (1/1000)*lam*N_j):
    n1 = 8000 if under_onset_n1 else 16000
    pref_coeff = 2 * (1022 ** 2) * kap * n1
    check(pref_coeff.denominator == 1, "integer prefactor at N_1")
    _, log_pref_hi = rational_log_bounds(pref_coeff, 32)
    lhs_lo = Fraction(999, 1000) * lam * n1 - log_pref_hi
    log_2d1_hi = kap * lam * n1 * n1 + (kap + lam) * n1 + 2
    check(lhs_lo > 0 and lhs_lo * lhs_lo > log_2d1_hi, "under-onset N1=8000 for c=1 rejected")
    check(log_2d1_hi == 71790130 and lhs_lo > 8479 and 8479 * 8479 == 71893441 > log_2d1_hi,
          "integer-square c=1 onset margin at N1=16000")

    return (f"unit_c_jackson deg=(254,1022) l1_B<767 mu*={mu_star_m1.numerator}/{mu_star_m1.denominator}>241/250 "
            f"var_lt_1_50={sigma_sq_m1 < Fraction(1, 50)} excess=1000431/2000000>1/2 N1_glob=16000 dual_agree=True")


# ---------------------------------------------------------------------------
# 3. Positive-side nonlinear mechanisms and BA-370 audit
# ---------------------------------------------------------------------------

def certify_positive_side_mechanisms(drop_alternating_signs=False,
                                     omit_cs_row_support=False,
                                     use_lagrange_floor_step=False):
    # Check 3a (P1): Exact M-dimensional threshold / multilinear Fourier finite-difference identity
    # across all 3^4 = 81 frequencies h in {-1, 0, 1}^4 for M = 4, k_0 in {2, 3}, f(t) = (1/3) F_1(t):
    f1 = {h: Fraction(1, 3) * val for h, val in fejer_dict_q(1).items()}
    p_mean = f1[0]
    f0 = {-1: -f1[-1], 0: 1 - p_mean, 1: -f1[1]}
    m_dim = 4
    for k_thr in (2, 3):
        # Direct expansion of W(z_1..z_M) = sum_{w in {0,1}^M, sum w >= k_thr} prod_{i=1}^M f_{w_i}(z_i):
        direct_coeffs = {}
        for w_vec in product((0, 1), repeat=m_dim):
            if sum(w_vec) < k_thr:
                continue
            factors = [f1 if bit == 1 else f0 for bit in w_vec]
            for h_vec in product((-1, 0, 1), repeat=m_dim):
                prod_c = Fraction(1, 1)
                for idx in range(m_dim):
                    prod_c *= factors[idx][h_vec[idx]]
                if prod_c != 0:
                    direct_coeffs[h_vec] = direct_coeffs.get(h_vec, Fraction(0, 1)) + prod_c

        # Compare against closed-form s-th forward finite-difference formula at every h_vec:
        for h_vec in product((-1, 0, 1), repeat=m_dim):
            supp = [idx for idx, h_i in enumerate(h_vec) if h_i != 0]
            s_cnt = len(supp)
            got = direct_coeffs.get(h_vec, Fraction(0, 1))
            if s_cnt == 0:
                formula = sum(comb(m_dim, r_ones) * (p_mean ** r_ones) * ((1 - p_mean) ** (m_dim - r_ones))
                              for r_ones in range(k_thr, m_dim + 1))
            else:
                rem_n = m_dim - s_cnt
                fd_sum = Fraction(0, 1)
                for j_idx in range(s_cnt):
                    target = k_thr - 1 - j_idx
                    if 0 <= target <= rem_n:
                        b_prob = (comb(rem_n, target)
                                  * (p_mean ** target)
                                  * ((1 - p_mean) ** (rem_n - target)))
                    else:
                        b_prob = Fraction(0, 1)
                    sign = 1 if (drop_alternating_signs or ((s_cnt - 1 - j_idx) % 2 == 0)) else -1
                    fd_sum += sign * comb(s_cnt - 1, j_idx) * b_prob
                prod_f = Fraction(1, 1)
                for idx in supp:
                    prod_f *= f1[h_vec[idx]]
                formula = prod_f * fd_sum
            check(got == formula, "multilinear finite-difference Fourier identity mismatch")

        # Confirm top-layer (s = M) non-vanishing binomial weight |A(M, k_thr, p; M)| = comb(M - 1, k_thr - 1):
        top_h = (1, 1, 1, 1)
        check(abs(direct_coeffs[top_h]) == comb(m_dim - 1, k_thr - 1) * (f1[1] ** m_dim),
              "top-layer s=M coefficient mismatch")

    # Check 3b (P1b + P2): Smoothed half-arc indicator phi_K = 1_{[0, 1/2)} * F_K across K in {8, 16, 32, 64}
    # (note ||hat(F_K)||_l1 = K + 1; phi_K is a smoothed indicator rather than a pointwise majorant,
    # while Proposition 3.2(1)'s arbitrary-majorant bound is proved analytically on paper).
    # Pairing phi_K with the conjugate Dirichlet kernel tilde_D_K(z) = 2 * sum_{m=1}^K sin(2*pi*m*z)
    # gives (2/pi) * sum_{1 <= h <= K, h odd} (1 - h/(K+1)) / h, growing with K while ||hat(phi_K)||_l2^2 < 1/2.
    pi_lo, pi_hi = rational_pi_bounds(8)
    prev_dual_lb = Fraction(0, 1)
    prev_l1_lb = Fraction(0, 1)
    for k_deg in (8, 16, 32, 64):
        odd_fejer_harmonic = sum(Fraction(k_deg + 1 - h_odd, (k_deg + 1) * h_odd)
                                 for h_odd in range(1, k_deg + 1, 2))
        dual_lb_q = Fraction(2 * odd_fejer_harmonic, pi_hi)
        l1_exact_lo = Fraction(1, 2) + Fraction(2 * odd_fejer_harmonic, pi_hi)
        l1_exact_hi = Fraction(1, 2) + Fraction(2 * odd_fejer_harmonic, pi_lo)
        # Exact Parseval l^2 norm squared ||hat(phi_K)||_l2^2 = 1/4 + (2 / pi^2) * sum_{odd} ((1 - h/(K+1))/h)^2:
        odd_sq_sum = sum(Fraction((k_deg + 1 - h_odd) ** 2, ((k_deg + 1) ** 2) * (h_odd ** 2))
                         for h_odd in range(1, k_deg + 1, 2))
        l2_sq_hi = Fraction(1, 4) + Fraction(2 * odd_sq_sum, pi_lo * pi_lo)

        check(dual_lb_q > prev_dual_lb and l1_exact_lo > prev_l1_lb,
              "conjugate-Dirichlet Wiener lower bound not strictly growing")
        check(dual_lb_q <= l1_exact_hi and l2_sq_hi < Fraction(1, 2),
              "Parseval l^2 boundedness vs l^1 divergence check failed")

        # Full two-coordinate box [-K, K]^2 comparison at M = 2 (sqrt((2K + 1)^2) = 2K + 1):
        l2_sq_lo = Fraction(1, 4) + Fraction(2 * odd_sq_sum, pi_hi * pi_hi)
        cs_m2_factor = l2_sq_lo * (2 * k_deg + 1) if not omit_cs_row_support else l2_sq_lo
        check(cs_m2_factor > l1_exact_hi * l1_exact_hi,
              "Cauchy-Schwarz row-support factor omission rejected")

        prev_dual_lb = dual_lb_q
        prev_l1_lb = l1_exact_lo

    # Check 3c (P1c): Exact Lagrange interpolation amplification on [0, 1] forcing degree D = Omega(M),
    # plus M3 ceiling-step vs floor-step verification at D = 20, M = 760, delta_1 = 1/20:
    nodes = [Fraction(1, 4) + Fraction(j_idx, 32) for j_idx in range(5)]
    q_pt = Fraction(3, 4)
    lebesgue_lagrange = Fraction(0, 1)
    for j_idx in range(5):
        basis = Fraction(1, 1)
        for l_idx in range(5):
            if l_idx != j_idx:
                basis *= abs(Fraction(q_pt - nodes[l_idx], nodes[j_idx] - nodes[l_idx]))
        lebesgue_lagrange += basis
    check(lebesgue_lagrange == Fraction(25089, 1) and Fraction(lebesgue_lagrange, 10 ** 6) < 1,
          "Lagrange Remez amplification bound failed")

    # M3 resolution test: D = 20, M = 760, delta_1 = 1/20, p_+ = 1/2, q = 99/100, rho = 3/250, P(u) = (u/q)^20.
    # Floor step floor(delta_1 * M / D) = 1 loses 2^D and violates (2*e/delta_1)^D = (40*e)^20;
    # ceiling step ceil(delta_1 * M / D) = 2 from k_start = ceil(M*(p_+ - delta_1)) = 342 reaches 382 <= 418 = M*(p_+ + delta_1)
    # and satisfies (h^20 * (10!)^2)^(-1) = 380^20 / (10!)^2 < (40*e)^20:
    d_m3 = 20
    m_m3 = 760
    e_lo_m3, e_hi_m3 = rational_exp_positive_bounds(1, 24)
    _, exp_half_rho_m_hi = rational_exp_positive_bounds(Fraction(3 * m_m3, 500), 28)
    exp_rho_m_hi = exp_half_rho_m_hi * exp_half_rho_m_hi
    binom_num_p = sum(comb(m_m3, k_b) * ((100 * k_b) ** d_m3) for k_b in range(m_m3 + 1))
    binom_den_p = (1 << m_m3) * ((99 * m_m3) ** d_m3)
    check(binom_num_p * 10000 < binom_den_p and exp_rho_m_hi < 10000,
          "M3 feasible binomial expectation < 10^-4 < exp(-rho*M)")
    k_start_m3 = 342
    step_m3 = 1 if use_lagrange_floor_step else 2
    check(k_start_m3 + d_m3 * step_m3 <= 418, "M3 ceiling-step span exceeded M*(p_+ + delta_1)")
    f10_sq = factorial(10) ** 2
    inv_h_m3 = m_m3 // step_m3
    cap_bound_m3 = ((40 * (e_hi_m3 if use_lagrange_floor_step else e_lo_m3)) ** d_m3) * f10_sq
    check((inv_h_m3 ** d_m3) < cap_bound_m3, "Lagrange floor-step factor-of-two loss rejected")

    # Check 3d (P3): Shift-invariance of single-character modulus squared |(1/8) sum_{k=0}^7 e(y_k)|^2
    # across all 16 cyclotomic shifts m/16 (distinct from the discrete-grid sum of squares in Prop. 3.4,
    # where phase independence applies to the final modulus bound). Here z = exp(2*pi*i/16) gives
    # |(1/2)(z^m + z^(m+1))|^2 = (1/2) + (1/4)(z + z^(-1)) = (2 + sqrt(2 + sqrt(2)))/4:
    ref_mod_sq = None
    for m_shift in range(16):
        pts_m = [Fraction(m_shift, 16)] * 4 + [Fraction((m_shift + 1) % 16, 16)] * 4
        _, ext_m = exact_star_and_extreme_discrepancy(pts_m)
        check(ext_m >= Fraction(13, 16) > Fraction(1, 2), "shifted cluster extreme discrepancy")
        avg_e = cyc_mul(cyc_rat(Fraction(1, 2)),
                        cyc_add(cyc_z_pow(m_shift), cyc_z_pow(m_shift + 1)))
        msq_e = cyc_mod_sq(avg_e)
        if ref_mod_sq is None:
            ref_mod_sq = msq_e
        check(msq_e == ref_mod_sq and msq_e[0] == Fraction(1, 2), "shift-invariance of 2-sparse quadratic")

    two_sparse_freqs = set()
    for i1 in range(2, 5):
        for i2 in range(2, 5):
            for sgn in (-1, 1):
                xi = (8 ** i1) + sgn * (8 ** i2)
                if xi != 0:
                    two_sparse_freqs.add(abs(xi))
                    check(abs(xi) >= (8 ** 2), "2-sparse late frequency below b^s_1")
    check(len(two_sparse_freqs) == 9, "2-sparse frequency set count")

    return (f"positive_mechanisms multilinear_fd=162 wiener_dual_K64>{prev_dual_lb.numerator // prev_dual_lb.denominator} "
            f"l2_sq_hi<1/2 lagrange_D4=25089 m3_ceil_D20=True two_sparse_nz=9")


# ---------------------------------------------------------------------------
# 4. Negative-side correlated multi-base and phased-transfer barriers
# ---------------------------------------------------------------------------

def certify_negative_side_mechanisms(claim_subset_prod_unit_mass=False,
                                     claim_full_h_dilution_for_k_subset=False,
                                     claim_phase_rand_kills_pairs=False,
                                     claim_signed_mode1_inflates_mass=False,
                                     claim_adaptive_base_obeys_single_kl=False):
    # Check 4a (N1): Binomial subset-product multi-base mixture Pi(x) = prod_{b=8}^{11} ((1-theta) + theta P_b(x))
    # at theta = 1/2, i = 1, B(t) = 1 + cos(2*pi*t), cross-checked by Method 1 (dictionary) and Method 2 (DFT):
    theta = Fraction(1, 2)
    pi_dict = {0: Fraction(1, 1)}
    for b_val in (8, 9, 10, 11):
        # (1 - theta) + theta * (1 + (1/2)e(b x) + (1/2)e(-b x)) = 1 + (theta/2)(e(b x) + e(-b x)):
        fac = {-b_val: Fraction(theta, 2), 0: Fraction(1, 1), b_val: Fraction(theta, 2)}
        pi_dict = dict_mul_q(pi_dict, fac)

    mass_pi = pi_dict[0]
    mode1_pi = pi_dict[1]
    # Note 8 + 11 - 9 - 10 = 0 (and permutations) inflate DC mass above 1, while (9 - 8), (10 - 9), (11 - 10)
    # populate low frequency |xi| = 1!
    check(mass_pi == Fraction(129, 128) > 1 and mode1_pi == Fraction(3, 16) > 0,
          "subset-product mass inflation and |xi|=1 low-frequency leakage")
    if claim_subset_prod_unit_mass:
        check(mass_pi == 1, "subset-product false unit-mass claim rejected")

    # Cross-check mass_pi and mode1_pi by Method 2 (64-node spatial grid mod PRIME_FAST, max deg 38 < 64):
    m_grid = 64
    omega = modular_root_of_unity(PRIME_FAST, PRIMITIVE_ROOT_FAST, m_grid)
    inv_m = pow(m_grid, PRIME_FAST - 2, PRIME_FAST)
    inv_4 = pow(4, PRIME_FAST - 2, PRIME_FAST)
    acc0 = 0
    acc1 = 0
    for k_idx in range(m_grid):
        wk = pow(omega, k_idx, PRIME_FAST)
        winv = pow(omega, (-k_idx) % m_grid, PRIME_FAST)
        prod_v = 1
        for b_val in (8, 9, 10, 11):
            term = (1 + inv_4 * (pow(wk, b_val, PRIME_FAST) + pow(winv, b_val, PRIME_FAST))) % PRIME_FAST
            prod_v = (prod_v * term) % PRIME_FAST
        acc0 = (acc0 + prod_v) % PRIME_FAST
        acc1 = (acc1 + prod_v * winv) % PRIME_FAST
    check(lift_modular_fraction((acc0 * inv_m) % PRIME_FAST, 256, 4, PRIME_FAST) == mass_pi
          and lift_modular_fraction((acc1 * inv_m) % PRIME_FAST, 256, 4, PRIME_FAST) == mode1_pi,
          "Method 2 subset-product DFT mismatch")

    # B2 test: Both signs of the second harmonic on the full shell 8 <= b < 16 at theta = 1/2,
    # B_-(t) = 1 + (1/4)cos(2*pi*t) - (1/4)cos(4*pi*t) >= 1/2 (hat(B_-)(1) = 1/8 > 0, hat(B_-)(2) = -1/8 < 0)
    # vs B_+(t) = 1 + (1/4)cos(2*pi*t) + (1/4)cos(4*pi*t) >= 23/32 (nonnegative spectrum), cross-checked mod PRIME_BIG:
    m_grid_b2 = 256  # max degree 2 * sum_{b=8}^{15} b = 184 < 256; 16^8 = 2^32 lifted mod PRIME_BIG
    omega_b2 = modular_root_of_unity(PRIME_BIG, PRIMITIVE_ROOT_BIG, m_grid_b2)
    inv_m_b2 = pow(m_grid_b2, PRIME_BIG - 2, PRIME_BIG)
    inv_16 = pow(16, PRIME_BIG - 2, PRIME_BIG)
    shell_b2_res = {}
    for sgn2 in (-1, 1):
        u_dict = {0: Fraction(1, 1)}
        for b_val in range(8, 16):
            fac_b2 = {
                -2 * b_val: Fraction(sgn2, 16),
                -b_val: Fraction(1, 16),
                0: Fraction(1, 1),
                b_val: Fraction(1, 16),
                2 * b_val: Fraction(sgn2, 16),
            }
            u_dict = dict_mul_q(u_dict, fac_b2)
        acc0_b2 = 0
        acc1_b2 = 0
        for k_idx in range(m_grid_b2):
            wk = pow(omega_b2, k_idx, PRIME_BIG)
            winv = pow(omega_b2, (-k_idx) % m_grid_b2, PRIME_BIG)
            prod_b2 = 1
            for b_val in range(8, 16):
                c1 = (pow(wk, b_val, PRIME_BIG) + pow(winv, b_val, PRIME_BIG)) % PRIME_BIG
                c2 = (pow(wk, 2 * b_val, PRIME_BIG) + pow(winv, 2 * b_val, PRIME_BIG)) % PRIME_BIG
                term_b2 = (1 + inv_16 * (c1 + sgn2 * c2)) % PRIME_BIG
                prod_b2 = (prod_b2 * term_b2) % PRIME_BIG
            acc0_b2 = (acc0_b2 + prod_b2) % PRIME_BIG
            acc1_b2 = (acc1_b2 + prod_b2 * winv) % PRIME_BIG
        mass_b2_m2 = lift_modular_fraction((acc0_b2 * inv_m_b2) % PRIME_BIG, 1 << 32, 4, PRIME_BIG)
        mode1_b2_m2 = lift_modular_fraction((acc1_b2 * inv_m_b2) % PRIME_BIG, 1 << 32, 4, PRIME_BIG)
        check(mass_b2_m2 == u_dict[0] and mode1_b2_m2 == u_dict.get(1, Fraction(0, 1)),
              "Method 2 B2 shell DFT mismatch")
        shell_b2_res[sgn2] = (u_dict[0], u_dict.get(1, Fraction(0, 1)))

    check(shell_b2_res[-1][0] == Fraction(2146304045, 2147483648) < 1,
          "B2 signed second-harmonic mass deflation mismatch")
    check(shell_b2_res[1][0] == Fraction(2177393845, 2147483648) > 1
          and shell_b2_res[1][1] == Fraction(90841371, 2147483648) > 0,
          "B2 positive second-harmonic mass inflation mismatch")
    if claim_signed_mode1_inflates_mass:
        check(shell_b2_res[-1][0] >= 1, "false positive-mode1 implies mass inflation claim rejected")

    # Exact (s + 1)-th forward finite-difference zero relation sum_{r=0}^{s+1} (-1)^(s+1-r)*comb(s+1,r)*(b+r)^s == 0:
    for s_pow in (1, 2, 3, 4):
        for b_start in range(8, 21):
            fd_zero = sum((1 if (s_pow + 1 - r_idx) % 2 == 0 else -1)
                          * comb(s_pow + 1, r_idx)
                          * ((b_start + r_idx) ** s_pow)
                          for r_idx in range(s_pow + 2))
            check(fd_zero == 0, "forward-difference radix power zero relation failed")

    # Fixed-size K-subset mixture dilution loss K/H vs 1/H on H = 6 bases {14..19} at power i = 10:
    # Two-term comparison 19^10 > 18^10 + 17^10 isolates xi = 19^10 within every triple containing 19,
    # while direct enumeration of all comb(6, 3) = 20 triples (needed since 19^10 - 18^10 - 17^10 - 16^10
    # = -554906497048 < 0) confirms none of the 10 triples in {14..18} hits 19^10, giving (K/H)*(1/2) = 1/4:
    check((19 ** 10) > (18 ** 10) + (17 ** 10)
          and (19 ** 10) - (18 ** 10) - (17 ** 10) - (16 ** 10) == -554906497048,
          "top base two-term isolation at i=10")
    bases_6 = (14, 15, 16, 17, 18, 19)
    subsets_k3 = [
        (bases_6[i], bases_6[j], bases_6[l])
        for i in range(6) for j in range(i + 1, 6) for l in range(j + 1, 6)
    ]
    check(len(subsets_k3) == comb(6, 3) == 20, "subset count comb(6,3)")
    xi_top = 19 ** 10
    avg_top_coeff = Fraction(0, 1)
    total_dc = Fraction(0, 1)
    for sub in subsets_k3:
        poly_s = {0: Fraction(1, 1)}
        for b_s in sub:
            b10 = b_s ** 10
            poly_s = dict_mul_q(poly_s, {-b10: Fraction(1, 2), 0: Fraction(1, 1), b10: Fraction(1, 2)})
        check(poly_s[0] == 1, "isolated power-10 subset mass")
        total_dc += poly_s[0]
        avg_top_coeff += poly_s.get(xi_top, Fraction(0, 1))
    avg_top_coeff = Fraction(avg_top_coeff, len(subsets_k3))
    # Single-base amplitude is 1/2; K/H = 3/6 = 1/2 gives (K/H)*(1/2) = 1/4, strictly 3x larger than (1/H)*(1/2) = 1/12!
    check(total_dc == 20 and avg_top_coeff == Fraction(3, 6) * Fraction(1, 2) == Fraction(1, 4) > Fraction(1, 12),
          "K-subset product dilution equals (K/H)*(1/2)")
    if claim_full_h_dilution_for_k_subset:
        check(avg_top_coeff <= Fraction(1, 12), "false 1/H dilution for K-subset product rejected")

    # Early-prefix + late-deviation KL strict convexity gap at p = 8/25 (~ 0.32, near p_*(1/2)), q_0 = 8/25 + 1/2 = 41/50:
    p_kl = Fraction(8, 25)
    q_0 = p_kl + Fraction(1, 2)
    _, d_full_hi, _, _, _ = kl_bounds_slope_curv(Fraction(1, 2), p_kl, 36)
    for delta_q, q_early in ((Fraction(1, 10), Fraction(24, 25)),
                             (Fraction(1, 20), Fraction(9, 10)),
                             (Fraction(1, 5), Fraction(19, 25))):
        q_late = Fraction(q_0 - delta_q * q_early, 1 - delta_q)
        check(0 < p_kl < q_early < 1 and 0 < p_kl < q_late < 1 and q_early != q_0, "split domain")
        d_e_lo, _, _, _, _ = kl_bounds_slope_curv(q_early - p_kl, p_kl, 36)
        d_l_lo, _, _, _, _ = kl_bounds_slope_curv(q_late - p_kl, p_kl, 36)
        check(delta_q * d_e_lo + (1 - delta_q) * d_l_lo > d_full_hi,
              "early/late KL convexity strict excess failed")

    # B1 adaptive base-selection stress test: P_j = 1, N = 5, delta = 2/5, H = 10, p = 149/500, q_early = 2/3
    # => m = 2, n = 2, q_late = 199/200, p + 1/H = 199/500. Selecting S(x) = {10} if S_10^late = 2 else {11}
    # satisfies |S(x)| = 1 everywhere yet succeeds on the union {S_10^late = 2} U {S_11^late = 2}, whose exact
    # merged interval measure is 13646940111 / 73205000000 > 186/1000 > 17/100 > exp(-2*D_KL(199/200 || 199/500)):
    den_b1 = 500 * (10 ** 4) * (11 ** 4)
    check(den_b1 == 73205000000, "B1 common interval denominator")
    intervals_b1 = []
    for b_sel, scale_other in ((10, 11 ** 4), (11, 10 ** 4)):
        k_lim = (149 * b_sel) // 500
        for i_cyl in range(b_sel ** 3):
            base_500 = 500 * b_sel * i_cyl
            for k_dig in range(k_lim + 1):
                rem_num = 149 * b_sel - 500 * k_dig
                if rem_num <= 0:
                    continue
                len_500 = 149 if 149 <= rem_num else rem_num
                lo_num = (base_500 + 500 * k_dig) * scale_other
                hi_num = lo_num + len_500 * scale_other
                intervals_b1.append((lo_num, hi_num))
    intervals_b1.sort()
    merged_num_b1 = 0
    cur_lo_b1, cur_hi_b1 = intervals_b1[0]
    for lo_num, hi_num in intervals_b1[1:]:
        if lo_num <= cur_hi_b1:
            if hi_num > cur_hi_b1:
                cur_hi_b1 = hi_num
        else:
            merged_num_b1 += cur_hi_b1 - cur_lo_b1
            cur_lo_b1, cur_hi_b1 = lo_num, hi_num
    merged_num_b1 += cur_hi_b1 - cur_lo_b1
    prob_b1 = Fraction(merged_num_b1, den_b1)
    # Exact 100th power of exp(-2 * D_KL(199/200 || 199/500)) equals (2/5)^199 * (602/5) = 602 * 2^199 / 5^200:
    kl_single_pow100 = Fraction(602 * (1 << 199), 5 ** 200)
    check(prob_b1 == Fraction(13646940111, 73205000000)
          and prob_b1 > Fraction(186, 1000) > Fraction(17, 100)
          and (Fraction(17, 100) ** 100) > kl_single_pow100,
          "B1 adaptive base-selection stress test mismatch")
    if claim_adaptive_base_obeys_single_kl:
        check((prob_b1 ** 100) <= kl_single_pow100,
              "false unconditional adaptive-base KL union bound rejected")

    # Check 4b (N2): Phase-randomized single-base density P_b^corr(x) = int_T prod_{i=1}^3 B_2(b^i x - theta) d_theta
    # at b = 8, B_2(t) = (2/3) F_2(t) + 1/3: kills all single-site modes h*b^i, leaves b^3 - b = 504 at (4/9)^2 = 16/81!
    b2 = {h: Fraction(2, 3) * val + (Fraction(1, 3) if h == 0 else Fraction(0, 1))
          for h, val in fejer_dict_q(2).items()}
    p_corr = {}
    b_rad = 8
    for h_tup in product(range(-2, 3), repeat=3):
        if sum(h_tup) != 0:
            continue
        xi_c = h_tup[0] * b_rad + h_tup[1] * (b_rad ** 2) + h_tup[2] * (b_rad ** 3)
        w_c = b2[h_tup[0]] * b2[h_tup[1]] * b2[h_tup[2]]
        p_corr[xi_c] = p_corr.get(xi_c, Fraction(0, 1)) + w_c

    check(p_corr[0] == 1, "phase-randomized mass != 1")
    for i_pos in (1, 2, 3):
        for h_s in (-2, -1, 1, 2):
            check(p_corr.get(h_s * (b_rad ** i_pos), Fraction(0, 1)) == 0,
                  "phase-randomized single-site mode failed to vanish")
    pair_diff_mode = (b_rad ** 3) - b_rad
    check(pair_diff_mode == 504 and p_corr[pair_diff_mode] == Fraction(16, 81) == b2[1] * b2[-1],
          "phase-randomized pair-difference mode survival mismatch")
    if claim_phase_rand_kills_pairs:
        check(p_corr[pair_diff_mode] == 0, "false phase-randomization pair decay claim rejected")

    # Check 4c (N3): Shifted/phased degree-2 lower-triangular transfer matrix M^(1)_{b, b'} = hat(P_{b'})(b^2)
    # on shell b in {18, ..., 35} (H = 18, i_* = 2; note 35^2 = 1225 = 2*25^2 - 25 creates a genuine nonzero
    # Pell off-diagonal entry at (b, b') = (35, 25)!) in Q[z]/(z^8 + 1) for B(t) = (2/3) F_2(t - 1/16) + 1/3:
    b2_cyc = {}
    for h_k, v_q in b2.items():
        b2_cyc[h_k] = cyc_mul(cyc_rat(v_q), cyc_z_pow(-h_k))

    shell_bases = list(range(18, 36))
    per_base_cyc = {}
    for b_s in shell_bases:
        poly_c = {0: cyc_rat(1)}
        for i_exp in (1, 2):
            fac_c = {h_k * (b_s ** i_exp): c_v for h_k, c_v in b2_cyc.items()}
            poly_c = dict_mul_cyc(poly_c, fac_c)
        per_base_cyc[b_s] = poly_c

    # Audit every entry M^(1)_{b, b'} = per_base_cyc[b'].get(b^2, 0):
    off_diag_count = 0
    col_off_mod_sum = {b_p: Fraction(0, 1) for b_p in shell_bases}
    for b_row in shell_bases:
        xi_probe = b_row ** 2
        for b_col in shell_bases:
            entry = per_base_cyc[b_col].get(xi_probe, CYC_ZERO)
            if b_col > b_row:
                check(cyc_is_zero(entry), "lower triangularity violated")
            elif b_col == b_row:
                # Diagonal entry is b2_cyc[1] = (4/9) * z^(-1), whose exact modulus squared is (4/9)^2 = 16/81:
                msq = cyc_mod_sq(entry)
                check(msq[0] == Fraction(16, 81) and all(msq[idx] == 0 for idx in range(1, 8)),
                      "diagonal modulus in phased transfer matrix")
            else:
                if not cyc_is_zero(entry):
                    off_diag_count += 1
                    msq = cyc_mod_sq(entry)
                    check(all(msq[idx] == 0 for idx in range(1, 8)), "non-monomial phase entry")
                    check(msq[0] <= Fraction(64, 6561), "off-diagonal modulus > 8/81")
                    col_off_mod_sum[b_col] += Fraction(8, 81)

    check(off_diag_count >= 1 and not cyc_is_zero(per_base_cyc[25].get(35 ** 2, CYC_ZERO)),
          "expected Pell off-diagonal collision (35, 25) missing")
    for b_col in shell_bases:
        check(col_off_mod_sum[b_col] <= Fraction(16, 81) < Fraction(4, 9),
              "column strict diagonal dominance failed")

    # Exact Q[i] (t_0 = 1/4, i.e. z^4 = i) check across four geometric-phase weight vectors (step_q in {0,4,8,12}),
    # where |u|^2 == (conj(u)*u)[0] = c_0^2 + c_4^2 identically, testing the 20 / (81 * 18) lower bound at eta_0 = 1/3:
    b2_qi = {h_k: cyc_mul(cyc_rat(v_q), cyc_z_pow(-4 * h_k)) for h_k, v_q in b2.items()}
    per_base_qi = {}
    for b_s in shell_bases:
        poly_qi = {0: cyc_rat(1)}
        for i_exp in (1, 2):
            fac_qi = {h_k * (b_s ** i_exp): c_v for h_k, c_v in b2_qi.items()}
            poly_qi = dict_mul_cyc(poly_qi, fac_qi)
        per_base_qi[b_s] = poly_qi

    h_cnt = len(shell_bases)
    lb_sq = Fraction(20, 81 * h_cnt) ** 2
    for step_q in (0, 4, 8, 12):
        theta_qi = {
            b_s: cyc_mul(cyc_rat(Fraction(1, h_cnt)), cyc_z_pow(idx * step_q))
            for idx, b_s in enumerate(shell_bases)
        }
        max_qi_sq = Fraction(0, 1)
        for b_row in shell_bases:
            xi_probe = b_row ** 2
            acc_qi = CYC_ZERO
            for b_col in shell_bases:
                ent_qi = per_base_qi[b_col].get(xi_probe, CYC_ZERO)
                if not cyc_is_zero(ent_qi):
                    acc_qi = cyc_add(acc_qi, cyc_mul(ent_qi, theta_qi[b_col]))
            check(all(acc_qi[k_c] == 0 for k_c in (1, 2, 3, 5, 6, 7)), "non-Q[i] component")
            mod_sq_exact = acc_qi[0] * acc_qi[0] + acc_qi[4] * acc_qi[4]
            max_qi_sq = max(max_qi_sq, mod_sq_exact)
        check(max_qi_sq >= lb_sq, "Q[i] phased transfer lower bound 20/(81*H) failed")

    return (f"negative_mechanisms subset_mass=129/128 mode1=3/16 b2_neg=2146304045/2147483648<1 "
            f"b1_union=13646940111/73205000000 k3_top=1/4>1/12 phase_rand_504=16/81 "
            f"tri18_offdiag={off_diag_count} qi4_lb_ok=True")


# ---------------------------------------------------------------------------
# Entry point and deterministic LF transcript check
# ---------------------------------------------------------------------------

def build_transcript():
    rejection_log = []
    src_lines = check_self_ast(rejection_log)

    line_1 = certify_half_tolerance_constants()
    line_2 = certify_unit_c_jackson_witness()
    line_3 = certify_positive_side_mechanisms()
    line_4 = certify_negative_side_mechanisms()

    # Deliberate negative / corruption controls:
    reject(rejection_log, "false I(1/2)=ln(2) rejected",
           certify_half_tolerance_constants, True, False, False)
    reject(rejection_log, "false I(1/2)=(1/2)*ln(3) rejected",
           certify_half_tolerance_constants, False, True, False)
    reject(rejection_log, "false star-forces-extreme at eps=1/2 rejected",
           certify_half_tolerance_constants, False, False, True)
    reject(rejection_log, "single-Fejer c=1 witness at eps=1/2 rejected",
           certify_unit_c_jackson_witness, True, False)
    reject(rejection_log, "under-onset N1=8000 for c=1 rejected",
           certify_unit_c_jackson_witness, False, True)
    reject(rejection_log, "multilinear finite-difference Fourier identity mismatch",
           certify_positive_side_mechanisms, True, False, False)
    reject(rejection_log, "Cauchy-Schwarz row-support factor omission rejected",
           certify_positive_side_mechanisms, False, True, False)
    reject(rejection_log, "Lagrange floor-step factor-of-two loss rejected",
           certify_positive_side_mechanisms, False, False, True)
    reject(rejection_log, "subset-product false unit-mass claim rejected",
           certify_negative_side_mechanisms, True, False, False, False, False)
    reject(rejection_log, "false 1/H dilution for K-subset product rejected",
           certify_negative_side_mechanisms, False, True, False, False, False)
    reject(rejection_log, "false phase-randomization pair decay claim rejected",
           certify_negative_side_mechanisms, False, False, True, False, False)
    reject(rejection_log, "false positive-mode1 implies mass inflation claim rejected",
           certify_negative_side_mechanisms, False, False, False, True, False)
    reject(rejection_log, "false unconditional adaptive-base KL union bound rejected",
           certify_negative_side_mechanisms, False, False, False, False, True)
    reject(rejection_log, "unexpected CLI arguments",
           parse_expected_arg, ["--bad", "extra"])

    lines = [
        "Phase 96 Package D exact zero-float verifier (eps = 1/2 saturation pass)",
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
