"""Exact zero-float finite verifier for Phase 93 Packages A2 and A3 (resonance upper bound).

Standard library only; zero floating-point literals or operations and zero assert statements.
"""

import ast
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, factorial, gcd
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))


def emit(line):
    sys.stdout.buffer.write((line + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def validate_cli_args(argv):
    check(isinstance(argv, (list, tuple)) and len(argv) == 0, "unexpected CLI arguments")


def reject(label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", error))
        return
    raise ValueError(("accepted corruption", label))


def audit_source(source_text):
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            raise ValueError("forbidden float or assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float or assert")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float or assert")
    return len(source_text.splitlines())


def check_self_ast():
    raw = SELF.read_bytes()
    check(b"\r" not in raw, "CRLF in verify.py")
    src = raw.decode("utf-8")
    lines = audit_source(src)
    reject("forbidden float or assert", audit_source, "x = 1" + ".5\n")
    reject("forbidden float or assert", audit_source, "ass" + "ert True\n")
    reject("forbidden float or assert", audit_source, "y = fl" + "oat(3)\n")
    return lines


def rational_atan_bracket(inv_q, pairs):
    """Alternating Taylor bracket for arctan(1/inv_q) using 2*pairs terms (even/odd partial sums)."""
    check(inv_q >= 2 and pairs >= 1, "atan domain")
    q2 = inv_q * inv_q
    power = inv_q
    low = Fraction(0, 1)
    for m in range(pairs):
        k_pos = 4 * m + 1
        term_pos = Fraction(1, k_pos * power)
        power *= q2
        k_neg = 4 * m + 3
        term_neg = Fraction(1, k_neg * power)
        power *= q2
        low += term_pos - term_neg
    high = low + Fraction(1, (4 * pairs + 1) * power)
    check(0 < low < high, "atan bracket order")
    return low, high


def certify_pi_brackets():
    # Machin: pi = 16 * arctan(1/5) - 4 * arctan(1/239)
    a5_lo, a5_hi = rational_atan_bracket(5, 6)
    a239_lo, a239_hi = rational_atan_bracket(239, 2)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    check(Fraction(3141592, 1000000) < pi_lo < pi_hi < Fraction(3141593, 1000000), "pi bracket")
    return pi_lo, pi_hi, pi_lo * pi_lo, pi_hi * pi_hi


def certify_sqrt3_bracket():
    """Exact Heron enclosure s3_lo < sqrt(3) < s3_hi."""
    s3_hi = Fraction(2, 1)
    for _ in range(5):
        s3_hi = (s3_hi + Fraction(3, 1) / s3_hi) / 2
    s3_lo = Fraction(3, 1) / s3_hi
    check(0 < s3_lo < s3_hi and s3_lo * s3_lo < 3 < s3_hi * s3_hi, "sqrt3 bracket")
    return s3_lo, s3_hi


def log_ratio_bracket(u, terms=14):
    """Exact rational bracket for log((1+u)/(1-u)) with |u| < 1 via geometric tail bound."""
    u = Fraction(u)
    check(abs(u) < 1 and terms >= 2, "log_ratio domain")
    u2 = u * u
    power = u
    partial = Fraction(0, 1)
    for j in range(terms):
        partial += power / (2 * j + 1)
        power *= u2
    rem = abs(power) / ((2 * terms + 1) * (1 - u2))
    center = 2 * partial
    return center - 2 * rem, center + 2 * rem


LN2_LO, LN2_HI = log_ratio_bracket(Fraction(1, 3), 16)


def rational_log_bracket(x, terms=14):
    """Exact rational [lo, hi] enclosing log(x) for positive rational x."""
    val = Fraction(x)
    check(val > 0, "log domain")
    if val == 1:
        return Fraction(0, 1), Fraction(0, 1)
    shifts = 0
    while val >= Fraction(3, 2):
        val /= 2
        shifts += 1
    while val < Fraction(3, 4):
        val *= 2
        shifts -= 1
    u = (val - 1) / (val + 1)
    lo, hi = log_ratio_bracket(u, terms)
    if shifts >= 0:
        return lo + shifts * LN2_LO, hi + shifts * LN2_HI
    return lo + shifts * LN2_HI, hi + shifts * LN2_LO


def rational_exp_bracket(z, terms=18):
    """Exact rational [lo, hi] enclosing exp(z) for rational z via halving + Taylor remainder."""
    val = Fraction(z)
    check(terms >= 4, "exp terms")
    if val == 0:
        return Fraction(1, 1), Fraction(1, 1)
    neg = val < 0
    w = -val if neg else val
    shifts = 0
    while w > Fraction(1, 2):
        w /= 2
        shifts += 1
    term = Fraction(1, 1)
    partial = Fraction(1, 1)
    for j in range(1, terms):
        term = term * w / j
        partial += term
    next_term = term * w / terms
    lo = partial
    hi = partial + 2 * next_term
    for _ in range(shifts):
        lo = lo * lo
        hi = hi * hi
    check(0 < lo < hi, "exp bracket order")
    if neg:
        return Fraction(1, 1) / hi, Fraction(1, 1) / lo
    return lo, hi


def certify_rate_minimizer():
    # 1. Exact integer proof that p_mid = (1 - eps)/2 is strictly suboptimal:
    # At eps = 1/2, p_mid = 1/4 vs p = 3/10: exp(10 * Phi_{1/2}(3/10)) < exp(10 * Phi_{1/2}(1/4))
    lhs_half = 1 << 26
    rhs_half = (3 ** 13) * (7 ** 2)
    check(lhs_half == 67108864 and rhs_half == 78121827 and lhs_half < rhs_half,
          "midpoint suboptimality eps=1/2")

    # At eps = 1/5, p_mid = 2/5 vs first-order true optimizer p = 1/2 - 1/15 = 13/30:
    lhs_fifth = (2 ** 6) * (19 ** 19) * (11 ** 11)
    rhs_fifth = (3 ** 6) * (13 ** 19) * (17 ** 11)
    check(lhs_fifth < rhs_fifth, "midpoint suboptimality eps=1/5")

    # 2. Exact quartic Taylor polynomial identity and minimizer c_* = -1/3 vs c_mid = -1/2
    for a_num in range(-4, 5):
        for b_num in range(-4, 5):
            a = Fraction(a_num, 3)
            b = Fraction(b_num, 3)
            poly_lhs = b ** 4 - 4 * (a ** 3) * b + 3 * (a ** 4)
            poly_rhs = ((b - a) ** 2) * (b ** 2 + 2 * a * b + 3 * (a ** 2))
            check(poly_lhs == poly_rhs, "quartic polynomial factorization")

    def quartic_coeff(c):
        return Fraction(4, 3) * (6 * c * c + 4 * c + 1)

    c_star = Fraction(-1, 3)
    c_mid = Fraction(-1, 2)
    check(quartic_coeff(c_star) == Fraction(4, 9), "true quartic coefficient 4/9")
    check(quartic_coeff(c_mid) == Fraction(2, 3), "midpoint quartic coefficient 2/3")
    for step in range(-12, 13):
        c_val = c_star + Fraction(step, 17)
        diff = quartic_coeff(c_val) - quartic_coeff(c_star)
        check(diff == 8 * ((c_val - c_star) ** 2), "strict quadratic convexity in c")
        if step != 0:
            check(diff > 0, "unique quartic minimizer")

    # 3. Analytic t-parametrization series check for Proposition 1.1(4):
    # P(t) * ((exp(t) - 1) / t) == 1 - P(t) * ... => (1 - t*P(t)) == t / (exp(t) - 1)
    # Verify (exp(t) - 1)/t * (1 - t * P(t)) == 1 mod t^5 for P(t) = 1/2 - t/12 + t^3/720
    p_series = {0: Fraction(1, 2), 1: Fraction(-1, 12), 2: Fraction(0, 1), 3: Fraction(1, 720)}
    expm1_over_t = {deg: Fraction(1, factorial(deg + 1)) for deg in range(5)}
    one_minus_tp = {0: Fraction(1, 1)}
    for deg in range(1, 5):
        one_minus_tp[deg] = -p_series[deg - 1]
    for deg in range(5):
        conv = sum(expm1_over_t[i] * one_minus_tp[deg - i] for i in range(deg + 1))
        check(conv == (Fraction(1, 1) if deg == 0 else Fraction(0, 1)), "Bernoulli P(t) series")

    # E(t) = t * P(t) * (1 - P(t)) mod t^5 => t/4 - t^3/144, inverse T(e) = 4*e + 16/9 * e^3
    e_1 = p_series[0] * (1 - p_series[0])
    e_3 = -p_series[1] * p_series[1]
    check(e_1 == Fraction(1, 4) and e_3 == Fraction(-1, 144), "E(t) cubic series")
    t_1 = Fraction(1, 1) / e_1
    t_3 = -(e_3 * (t_1 ** 3)) / e_1
    check(t_1 == Fraction(4, 1) and t_3 == Fraction(16, 9), "T(eps) = 4*eps + 16/9*eps^3")
    p_star_1 = p_series[1] * t_1
    p_star_3 = p_series[1] * t_3 + p_series[3] * (t_1 ** 3)
    i_2 = t_1 / 2
    i_4 = t_3 / 4
    check(p_star_1 == Fraction(-1, 3) and p_star_3 == Fraction(-8, 135), "p_star cubic series")
    check(i_2 == Fraction(2, 1) and i_4 == Fraction(4, 9), "I(eps) quartic series")

    emit(f"rate_minimizer eps=1/2:{lhs_half}<{rhs_half} eps=1/5:ok "
         f"p_star=1/2-1/3*e-8/135*e^3 I=2*e^2+4/9*e^4<2/3*e^4")


def cos_2pi_twelfth(twelfths):
    """Exact rational cos(2*pi * m / 12) for m in {0, 2, 3, 4, 6, 8, 9, 10} mod 12."""
    r = twelfths % 12
    table = {
        0: Fraction(1, 1),
        2: Fraction(1, 2),
        3: Fraction(0, 1),
        4: Fraction(-1, 2),
        6: Fraction(-1, 1),
        8: Fraction(-1, 2),
        9: Fraction(0, 1),
        10: Fraction(1, 2),
    }
    check(r in table, "irrational cosine node")
    return table[r]


def sin_sq_pi_twelfth(twelfths):
    """Exact rational sin^2(pi * m / 12) = (1 - cos(2*pi * m / 12)) / 2."""
    return (Fraction(1, 1) - cos_2pi_twelfth(twelfths)) / 2


def sin_2pi_twelfth_bracket(twelfths, s3_lo, s3_hi):
    """Exact rational enclosure for sin(2*pi * m / 12) for every integer m."""
    r = twelfths % 12
    if r in (0, 6):
        return Fraction(0, 1), Fraction(0, 1)
    if r in (1, 5):
        return Fraction(1, 2), Fraction(1, 2)
    if r in (7, 11):
        return Fraction(-1, 2), Fraction(-1, 2)
    if r == 3:
        return Fraction(1, 1), Fraction(1, 1)
    if r == 9:
        return Fraction(-1, 1), Fraction(-1, 1)
    if r in (2, 4):
        return s3_lo / 2, s3_hi / 2
    return -s3_hi / 2, -s3_lo / 2


def certify_fejer_and_taper(leakage_cap_override=None):
    pi_lo, pi_hi, pi2_lo, pi2_hi = certify_pi_brackets()
    s3_lo, s3_hi = certify_sqrt3_bracket()

    # 1. Exact Fejer kernel identity and 1/(4(K+1)u^2) envelope at u in {1/6, 1/4, 1/3, 1/2}
    nodes = ((2, Fraction(1, 6)), (3, Fraction(1, 4)), (4, Fraction(1, 3)), (6, Fraction(1, 2)))
    fejer_checks = 0
    for deg_k in range(1, 25):
        for tw, u in nodes:
            fourier_sum = Fraction(1, 1) + 2 * sum(
                Fraction(deg_k + 1 - h, deg_k + 1) * cos_2pi_twelfth(h * tw)
                for h in range(1, deg_k + 1)
            )
            closed_sq = sin_sq_pi_twelfth((deg_k + 1) * tw) / ((deg_k + 1) * sin_sq_pi_twelfth(tw))
            envelope = Fraction(1, 4 * (deg_k + 1)) / (u * u)
            check(fourier_sum == closed_sq, "Fejer closed-form mismatch")
            check(0 <= fourier_sum <= envelope, "Fejer envelope violated")
            fejer_checks += 1

    # Exact 6-node periodic quadrature of F_K on (1/6)*Z for K = 1..5 (deg < 6):
    # verifies mean(F_K) == 1 and half-period symmetry directly from closed_sq values!
    for deg_k in range(1, 6):
        q_vals = [Fraction(deg_k + 1, 1)] + [
            sin_sq_pi_twelfth((deg_k + 1) * (2 * m)) / ((deg_k + 1) * sin_sq_pi_twelfth(2 * m))
            for m in range(1, 6)
        ]
        check(sum(q_vals) == 6, "Fejer discrete quadrature mean 1")
        half_integral = (Fraction(1, 2) * q_vals[0] + q_vals[1] + q_vals[2] + Fraction(1, 2) * q_vals[3]) / 6
        check(half_integral == Fraction(1, 2), "Fejer half-period quadrature 1/2")

    # 2. Genuine Fourier-series evaluation of untapered convolution (1_{[0, p)} * F_K)(t):
    # (1_{[0, p)} * F_K)(t) = p + (1/pi) * sum_{h=1}^K (1 - h/(K+1)) * (sin(2*pi*h*t) - sin(2*pi*h*(t - p))) / h
    def untapered_enclosure(deg_k, p_tw, t_tw):
        p_val = Fraction(p_tw, 12)
        sum_lo = Fraction(0, 1)
        sum_hi = Fraction(0, 1)
        for h in range(1, deg_k + 1):
            weight = Fraction(deg_k + 1 - h, (deg_k + 1) * h)
            a_lo, a_hi = sin_2pi_twelfth_bracket(h * t_tw, s3_lo, s3_hi)
            b_lo, b_hi = sin_2pi_twelfth_bracket(h * (t_tw - p_tw), s3_lo, s3_hi)
            sum_lo += weight * (a_lo - b_hi)
            sum_hi += weight * (a_hi - b_lo)
        lo = p_val + (sum_lo / pi_hi if sum_lo >= 0 else sum_lo / pi_lo)
        hi = p_val + (sum_hi / pi_lo if sum_hi >= 0 else sum_hi / pi_hi)
        return lo, hi

    for deg_k in (2, 4, 8, 16, 24, 36):
        # p = 1/4 < 1/2: endpoint value at t = 1/4 and t = 0 is 1/2 - Theta(1/K) in (3/8, 1/2)
        u25_p_lo, u25_p_hi = untapered_enclosure(deg_k, 3, 3)
        u25_0_lo, u25_0_hi = untapered_enclosure(deg_k, 3, 0)
        check(u25_p_lo == u25_0_lo and u25_p_hi == u25_0_hi, "untapered endpoint symmetry p=1/4")
        check(Fraction(3, 8) < u25_p_lo <= u25_p_hi < Fraction(1, 2), "untapered p<1/2 below 1/2")

        # p = 1/2: endpoint value at t = 1/2 and t = 0 is 1/2 identically
        u50_p_lo, u50_p_hi = untapered_enclosure(deg_k, 6, 6)
        u50_0_lo, u50_0_hi = untapered_enclosure(deg_k, 6, 0)
        check(u50_p_lo == u50_p_hi == u50_0_lo == u50_0_hi == Fraction(1, 2), "untapered p=1/2 exact 1/2")

        # p = 5/6 > 1/2 (same J = [0, 5/6) as inner taper below): endpoint value is 1/2 + Theta(1/K) > 1/2!
        u83_p_lo, u83_p_hi = untapered_enclosure(deg_k, 10, 10)
        u83_0_lo, u83_0_hi = untapered_enclosure(deg_k, 10, 0)
        check(u83_p_lo == u83_0_lo and u83_p_hi == u83_0_hi, "untapered endpoint symmetry p=5/6")
        check(Fraction(1, 2) < u83_p_lo <= u83_p_hi < Fraction(2, 3), "untapered p>1/2 above 1/2")

        if leakage_cap_override is not None:
            check(
                u25_p_lo <= leakage_cap_override
                and u50_p_lo <= leakage_cap_override
                and u83_p_lo <= leakage_cap_override,
                "untapered Gibbs leakage",
            )

    # Nonzero-mode sanity check on untapered p = 1/2 away from endpoints (t = 1/4 inside, t = 3/4 outside):
    in24_lo, _ = untapered_enclosure(24, 6, 3)
    _, out24_hi = untapered_enclosure(24, 6, 9)
    check(in24_lo > Fraction(9, 10) and out24_hi < Fraction(1, 10), "untapered interior/exterior modes")

    # 3. Inner-tapered Fejer polynomial f_K = g * F_K for J = [0, 5/6), delta = 1/3, mean p_tilde = 1/3
    delta = Fraction(1, 3)
    p_tilde = Fraction(5, 6) - Fraction(3, 2) * delta
    check(p_tilde == Fraction(1, 3), "taper mean")

    def r_coeff(deg_k, t_tw):
        total = Fraction(0, 1)
        for h in range(1, deg_k + 1):
            weight = Fraction(3, h * h) * Fraction(deg_k + 1 - h, deg_k + 1)
            trig = (
                cos_2pi_twelfth(h * (t_tw - 4))
                - cos_2pi_twelfth(h * (t_tw - 2))
                + cos_2pi_twelfth(h * (t_tw - 6))
                - cos_2pi_twelfth(h * (t_tw - 8))
            )
            total += weight * trig
        return total

    def f_enclosure(deg_k, t_tw):
        rk = r_coeff(deg_k, t_tw)
        if rk >= 0:
            return p_tilde + rk / pi2_hi, p_tilde + rk / pi2_lo
        return p_tilde + rk / pi2_lo, p_tilde + rk / pi2_hi

    for deg_k in (1, 2, 4, 8, 16, 24, 36):
        leak_bound = Fraction(1, (deg_k + 1) * delta)
        for t_tw in (0, 10):
            lo, hi = f_enclosure(deg_k, t_tw)
            check(0 <= lo <= hi < leak_bound, "inner taper leakage bound")
        for t_tw in (4, 6):
            lo_in, hi_in = f_enclosure(deg_k, t_tw)
            check(0 <= lo_in <= hi_in <= 1, "range [0, 1]")
            if deg_k >= 16:
                check(lo_in > Fraction(7, 10), "interior concentration")

    _, hi_36 = f_enclosure(36, 10)
    u83_36_lo, _ = untapered_enclosure(36, 10, 10)
    check(hi_36 < Fraction(3, 37) and u83_36_lo > Fraction(1, 2), "K=36 tapered vs untapered separation")
    emit(f"fejer_taper checks={fejer_checks} untapered(1/4<1/2<5/6)=ok "
         f"taper_mean={p_tilde} K36_edge_hi<{Fraction(3, 37)}")


def poly_f2_coeffs():
    """Degree-2 polynomial f(t) = 1/2 + 1/4 cos(2*pi*t) + 1/4 cos(4*pi*t) in [7/32, 1]."""
    coeffs = {
        -2: Fraction(1, 8),
        -1: Fraction(1, 8),
        0: Fraction(1, 2),
        1: Fraction(1, 8),
        2: Fraction(1, 8),
    }
    l1_nonconst = sum(abs(v) for k, v in coeffs.items() if k != 0)
    check(l1_nonconst <= min(coeffs[0], 1 - coeffs[0]), "f2 range [0, 1] triangle certificate")
    return coeffs


def poly_f3_coeffs():
    """Degree-3 polynomial f(t) = 1/2 + 1/4 cos(4*pi*t) + 1/4 cos(6*pi*t) in [0, 1]."""
    coeffs = {
        -3: Fraction(1, 8),
        -2: Fraction(1, 8),
        -1: Fraction(0, 1),
        0: Fraction(1, 2),
        1: Fraction(0, 1),
        2: Fraction(1, 8),
        3: Fraction(1, 8),
    }
    l1_nonconst = sum(abs(v) for k, v in coeffs.items() if k != 0)
    check(l1_nonconst <= min(coeffs[0], 1 - coeffs[0]), "f3 range [0, 1] triangle certificate")
    return coeffs


def poly_convolve(spec_a, spec_b):
    out = {}
    for ha, va in spec_a.items():
        for hb, vb in spec_b.items():
            out[ha + hb] = out.get(ha + hb, Fraction(0, 1)) + va * vb
    return out


def poly_power(spec, exponent):
    res = {0: Fraction(1, 1)}
    for _ in range(exponent):
        res = poly_convolve(res, spec)
    return res


def build_wb_spectrum(f_hat, indices, threshold):
    """Exact tensor spectrum alpha_h for W_b(x)."""
    deg_k = max(abs(h) for h in f_hat)
    f_tilde = {h: (1 - f_hat[0] if h == 0 else -f_hat[h]) for h in range(-deg_k, deg_k + 1)}
    dim = len(indices)
    alpha = {}
    for h_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
        total = Fraction(0, 1)
        for mask in range(1 << dim):
            if mask.bit_count() < threshold:
                continue
            term = Fraction(1, 1)
            for pos, h_val in enumerate(h_vec):
                term *= f_hat[h_val] if ((mask >> pos) & 1) else f_tilde[h_val]
            total += term
        alpha[h_vec] = total
    return alpha


def eval_moments_from_tensor(alpha, indices, base_b, base_c=None):
    """Exact Lebesgue expectation E[W_b] and E[W_b W_c] via integer character orthogonality."""
    freq_b = {}
    for h_vec, coeff in alpha.items():
        m = sum(h_val * (base_b ** idx) for h_val, idx in zip(h_vec, indices))
        freq_b[m] = freq_b.get(m, Fraction(0, 1)) + coeff
    mean_b = freq_b.get(0, Fraction(0, 1))
    if base_c is None:
        second = sum(v * v for v in freq_b.values())
        return mean_b, second, len(freq_b)
    freq_c = {}
    for k_vec, coeff in alpha.items():
        m = sum(k_val * (base_c ** idx) for k_val, idx in zip(k_vec, indices))
        freq_c[m] = freq_c.get(m, Fraction(0, 1)) + coeff
    mean_c = freq_c.get(0, Fraction(0, 1))
    mixed = sum(val_b * freq_c.get(-m, Fraction(0, 1)) for m, val_b in freq_b.items())
    return mean_b, mean_c, mixed


def certify_base_collision_thresholds(claim_base_expectation=None):
    f2 = poly_f2_coeffs()
    # N = 3 (retained indices {1, 2}), m_3 = 2 => W_b(x) = f(b x) f(b^2 x)
    alpha = build_wb_spectrum(f2, (1, 2), 2)
    binom_tail = alpha[(0, 0)]
    parseval_indep = sum(v * v for v in alpha.values())
    check(binom_tail == Fraction(1, 4), "alpha_0 == Bin(2, 1/2) >= 2")
    check(parseval_indep == Fraction(25, 256), "tensor Parseval sum 25/256")

    if claim_base_expectation is not None:
        b_bad, claimed = claim_base_expectation
        actual_mean, _, _ = eval_moments_from_tensor(alpha, (1, 2), b_bad)
        check(actual_mean == claimed, "false small-base expectation claim")
        return

    # N = 2 boundary check (Lemma 2.3(1)-(2)): single retained index {1} is injective for EVERY b >= 2
    alpha_n2 = build_wb_spectrum(f2, (1,), 1)
    mean_n2_b2, sq_n2_b2, freqs_n2_b2 = eval_moments_from_tensor(alpha_n2, (1,), 2)
    check(
        mean_n2_b2 == Fraction(1, 2)
        and sq_n2_b2 == sum(v * v for v in alpha_n2.values())
        and freqs_n2_b2 == 5,
        "N=2 universal injectivity",
    )

    results = {}
    for b in range(2, 8):
        mean_b, sq_b, distinct_freqs = eval_moments_from_tensor(alpha, (1, 2), b)
        results[b] = (mean_b, sq_b, distinct_freqs)

    check(results[2][0] == Fraction(9, 32) and results[2][0] != binom_tail, "b=2 expectation shift")
    check(results[3] == (Fraction(1, 4), Fraction(55, 512), 17), "b=3 collision moment")
    check(results[4] == (Fraction(1, 4), Fraction(105, 1024), 21), "b=4 collision moment")
    for b in (5, 6, 7):
        check(results[b] == (Fraction(1, 4), Fraction(25, 256), 25), "b>=2K+1 exact independence")

    # Lemma 2.3(3) higher-moment check on harmonic-cancellation polynomial f_cancel (K = 2, b = 2):
    # E[f(2x)^2 f(4x)] == E[f(2x)^2] E[f(4x)], yet E[f(2x)^4 f(4x)] != E[f(2x)^4] E[f(4x)]!
    f_cancel = {
        -2: Fraction(-10, 999),
        -1: Fraction(100, 999),
        0: Fraction(1, 2),
        1: Fraction(100, 999),
        2: Fraction(-10, 999),
    }
    fc_sq = poly_power(f_cancel, 2)
    fc_fourth = poly_power(f_cancel, 4)
    mix_m2 = sum(val * f_cancel.get(-h // 2, Fraction(0, 1)) for h, val in fc_sq.items() if h % 2 == 0)
    mix_m4 = sum(val * f_cancel.get(-h // 2, Fraction(0, 1)) for h, val in fc_fourth.items() if h % 2 == 0)
    check(mix_m2 == fc_sq[0] * f_cancel[0], "m=2 top-harmonic cancellation witness")
    check(mix_m4 != fc_fourth[0] * f_cancel[0], "m=4 concentration non-independence")

    emit("collision_thresholds K=2 N=3 "
         f"E[W2]={results[2][0]}!=1/4 "
         f"E[W3^2]={results[3][1]} E[W4^2]={results[4][1]} "
         f"b>=5:E={results[5][0]},E2={results[5][1]},freqs={results[5][2]}/25 N2_inj=ok")


def certify_binomial_thresholds(false_asymptotic_ratio=None):
    pi_lo, pi_hi, _, _ = certify_pi_brackets()
    e_third_lo, e_third_hi = rational_exp_bracket(Fraction(1, 3))
    check(Fraction(139, 100) < e_third_lo < e_third_hi < Fraction(140, 100), "exp(1/3) bracket")

    # 1. Lemma 2.4 exact controls on p_tilde = 3/10, tau = 7/10, lambda' = 2/5, lambda = 1/2
    p_tilde = Fraction(3, 10)
    tau = Fraction(7, 10)
    lam_prime = Fraction(2, 5)
    lam = Fraction(1, 2)
    l1_lo, l1_hi = rational_log_bracket(tau / p_tilde)
    l2_lo, l2_hi = rational_log_bracket((1 - tau) / (1 - p_tilde))
    lam0_lo = tau * l1_lo + (1 - tau) * l2_lo
    lam0_hi = tau * l1_hi + (1 - tau) * l2_hi
    check(Fraction(3389, 10000) < lam0_lo < lam0_hi < Fraction(3390, 10000) < lam_prime < lam,
          "lambda_0 bracket")

    exp_neg_c = ((1 - tau) * p_tilde) / ((1 + tau) * (1 - p_tilde))
    n_min = 1 + ((2 * tau.denominator + (tau.denominator - tau.numerator) - 1)
                 // (tau.denominator - tau.numerator))
    check(n_min == 8, "Lemma 2.4 onset N >= 8")

    for cap_n in (10, 25, 60):
        n = cap_n - 1
        m_n = (tau.numerator * n + tau.denominator - 1) // tau.denominator
        tau_n = Fraction(m_n, n)
        check(tau <= tau_n < (1 + tau) / 2, "tau_n window")

        terms_q = [comb(n, k) * (tau_n ** k) * ((1 - tau_n) ** (n - k)) for k in range(n + 1)]
        modal_q = terms_q[m_n]
        check(sum(terms_q) == 1 and all(modal_q > terms_q[k] for k in range(n + 1) if k != m_n),
              "unique modal index m_N")
        check(modal_q >= Fraction(1, cap_n), "elementary modal bound 1/N")
        check(modal_q * modal_q >= Fraction(2, 1) / (pi_lo * cap_n * e_third_lo),
              "Robbins-Stirling modal bound")

        mu_n = sum(comb(n, m) * (p_tilde ** m) * ((1 - p_tilde) ** (n - m)) for m in range(m_n, n + 1))
        _, exp_lam0_hi = rational_exp_bracket(-lam0_lo * cap_n)
        sanov_rhs_upper = (exp_neg_c / cap_n) * exp_lam0_hi
        check(mu_n >= sanov_rhs_upper, "Lemma 2.4 Sanov lower bound")
        robbins_sq_upper = (
            (exp_neg_c * exp_neg_c) * (exp_lam0_hi * exp_lam0_hi)
            / (2 * pi_lo * cap_n * e_third_lo)
        )
        check(mu_n * mu_n >= robbins_sq_upper, "Lemma 2.4 Robbins-Stirling lower bound")

        if cap_n == 60:
            # Standalone test exponent lam_prime = 2/5 > lam0_hi (not tied to lam = 1/2 via Delta/3)
            exp_lamp_lo, exp_lamp_hi = rational_exp_bracket(-lam_prime * cap_n)
            _, pass_hi = rational_exp_bracket(2 * lam - 2 * lam * cap_n)
            check(
                mu_n >= exp_lamp_hi and 2 * pass_hi <= exp_lamp_lo and 2 * pass_hi <= mu_n,
                "Theorem 4.1 onset inequalities",
            )

    # 2. Algebraic & exact numerical verification of P(Bin(N-1, p_t) = m_N - 1) / E[W_tilde_b]
    #    -> (tau - p_t) / (p_t * (1 - p_t))
    for p_num in range(1, 6):
        for t_num in range(p_num + 1, 7):
            p_g = Fraction(p_num, 7)
            t_g = Fraction(t_num, 7)
            rho = ((1 - t_g) * p_g) / (t_g * (1 - p_g))
            asymp_inv = p_g + rho / (1 - rho)
            check(Fraction(1, 1) / asymp_inv == (t_g - p_g) / (p_g * (1 - p_g)),
                  "boundary-to-tail algebraic identity")

    def exact_boundary_to_tail_ratio(cap_n, p_val, tau_val):
        n = cap_n - 1
        m_n = (tau_val.numerator * n + tau_val.denominator - 1) // tau_val.denominator
        odds = p_val / (1 - p_val)
        step_prod = Fraction(1, 1)
        rel_tail = p_val
        for k in range(m_n - 1, n):
            step_prod *= Fraction(n - k, k + 1) * odds
            rel_tail += step_prod
        return Fraction(1, 1) / rel_tail

    for small_n in (11, 41):
        n_s = small_n - 1
        m_s = (7 * n_s + 9) // 10
        direct_num = comb(n_s, m_s - 1) * (p_tilde ** (m_s - 1)) * ((1 - p_tilde) ** (n_s - m_s + 1))
        direct_den = sum(
            comb(small_n, m) * (p_tilde ** m) * ((1 - p_tilde) ** (small_n - m))
            for m in range(m_s, small_n + 1)
        )
        check(exact_boundary_to_tail_ratio(small_n, p_tilde, tau) == direct_num / direct_den,
              "factored vs direct binomial ratio")

    true_limit = (tau - p_tilde) / (p_tilde * (1 - p_tilde))
    wrong_limit = (tau - p_tilde) / (tau * (1 - p_tilde))
    check(true_limit == Fraction(40, 21) and wrong_limit == Fraction(40, 49), "limit constants 40/21 vs 40/49")
    r_101 = exact_boundary_to_tail_ratio(101, p_tilde, tau)
    r_401 = exact_boundary_to_tail_ratio(401, p_tilde, tau)
    r_1601 = exact_boundary_to_tail_ratio(1601, p_tilde, tau)
    target = true_limit if false_asymptotic_ratio is None else false_asymptotic_ratio
    check(abs(r_1601 - target) < Fraction(1, 500), "false n=0 boundary ratio")
    check(r_101 < r_401 < r_1601 < true_limit and abs(r_1601 - wrong_limit) > 1,
          "monotone convergence to 40/21")

    emit("binomial_thresholds p=3/10,tau=7/10 N=10,25,60:Sanov+Robbins=ok "
         f"ratio_N1601->40/21(err<1/500,wrong=40/49)")


def exact_resonance_data(deg_k, cap_n, shell_h):
    """Exhaustive enumeration of ALL nontrivial relations for resonant pairs in [H, 2H)."""
    bases = tuple(range(shell_h, 2 * shell_h))
    dim = cap_n - 1
    val_to_entries = {}
    for b in bases:
        for h_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
            if all(v == 0 for v in h_vec):
                continue
            val = sum(h_vec[idx] * (b ** (idx + 1)) for idx in range(dim))
            check(val != 0, "unexpected single-base zero relation")
            top_i = max(idx + 1 for idx in range(dim) if h_vec[idx] != 0)
            val_to_entries.setdefault(val, []).append((b, top_i, h_vec[top_i - 1], h_vec))

    exact_partners = {b: set() for b in bases}
    deg_pairs = {}
    rel_pairs = {}
    relation_count = 0
    for val, pos_entries in val_to_entries.items():
        neg_entries = val_to_entries.get(-val)
        if not neg_entries:
            continue
        for b, top_i, hi, h_vec in pos_entries:
            bi = b ** top_i
            tail_b = Fraction(deg_k * (bi - b), b - 1)
            for c, top_j, kj, k_vec in neg_entries:
                check(hi * kj < 0, "same-sign top coefficients")
                u = abs(hi)
                v = abs(kj)
                d = gcd(u, v)
                u0 = u // d
                v0 = v // d
                cj = c ** top_j
                tail_c = Fraction(deg_k * (cj - c), c - 1)
                check(
                    d * abs(u0 * bi - v0 * cj) <= tail_b + tail_c
                    < Fraction(deg_k, shell_h - 1) * (bi + cj),
                    "Theorem 3.1(2) leading-power inequality",
                )
                exact_partners[b].add(c)
                deg_pairs.setdefault((b, c), set()).add((top_i, top_j))
                if len(bases) <= 20:
                    rel_pairs.setdefault((b, c), set()).add((h_vec, k_vec))
                relation_count += 1
    return exact_partners, deg_pairs, rel_pairs, relation_count


def leading_power_candidates_bruteforce(deg_k, cap_n, shell_h):
    """Direct O(H^2) rational leading-power filter from Theorem 3.1(2) for small shells."""
    check(shell_h >= 2 * deg_k + 2, "H below 2K+2")
    bases = tuple(range(shell_h, 2 * shell_h))
    coprime_uv = tuple(
        (u, v) for u in range(1, deg_k + 1) for v in range(1, deg_k + 1) if gcd(u, v) == 1
    )
    lp_partners = {b: set() for b in bases}
    for b in bases:
        for c in bases:
            hit = False
            for i in range(1, cap_n):
                bi = b ** i
                tail_b = Fraction(deg_k * (bi - b), b - 1)
                for j in range(1, cap_n):
                    cj = c ** j
                    tail_c = Fraction(deg_k * (cj - c), c - 1)
                    strict_bound = Fraction(deg_k, shell_h - 1) * (bi + cj)
                    check(tail_b + tail_c < strict_bound, "geometric tail bound")
                    for u0, v0 in coprime_uv:
                        if abs(u0 * bi - v0 * cj) <= tail_b + tail_c:
                            hit = True
                            break
                    if hit:
                        break
                if hit:
                    break
            if hit:
                lp_partners[b].add(c)
    return lp_partners


def leading_power_candidates_interval(deg_k, cap_n, shell_h):
    """Monotone binary-search LP filter testing Theorem 3.1(4)'s per-(i,j,u0,v0) M-bound at large H."""
    check(shell_h >= 2 * deg_k + 2, "H below 2K+2")
    bases = range(shell_h, 2 * shell_h)
    coprime_uv = tuple(
        (u, v) for u in range(1, deg_k + 1) for v in range(1, deg_k + 1) if gcd(u, v) == 1
    )
    lp_partners = {b: set() for b in bases}
    for b in bases:
        for i in range(1, cap_n):
            bi = b ** i
            tail_b = Fraction(deg_k * (bi - b), b - 1)
            for j in range(1, cap_n):
                for u0, v0 in coprime_uv:
                    w = min(u0, v0)
                    m_bound = 1 + (128 * deg_k) // (9 * j * w)
                    lo, hi = shell_h, 2 * shell_h
                    while lo < hi:
                        mid = (lo + hi) // 2
                        mid_j = mid ** j
                        tail_c = Fraction(deg_k * (mid_j - mid), mid - 1)
                        if v0 * mid_j + tail_c >= u0 * bi - tail_b:
                            hi = mid
                        else:
                            lo = mid + 1
                    c_start = lo
                    lo, hi = c_start, 2 * shell_h
                    while lo < hi:
                        mid = (lo + hi) // 2
                        mid_j = mid ** j
                        tail_c = Fraction(deg_k * (mid_j - mid), mid - 1)
                        if v0 * mid_j - tail_c > u0 * bi + tail_b:
                            hi = mid
                        else:
                            lo = mid + 1
                    c_stop = lo
                    check(c_stop - c_start <= m_bound, "exceeded per-(i,j,u,v) interval M-bound")
                    for c in range(c_start, c_stop):
                        lp_partners[b].add(c)
    return lp_partners


def ck_star_n2_lower_bound(deg_k, cap_n):
    """Certified rational lower bound <= C_K^* N^2 = K^2 (31 + 30 log K) N^2."""
    log_k_lo, _ = rational_log_bracket(deg_k)
    return (deg_k ** 2) * (31 + 30 * log_k_lo) * (cap_n ** 2)


def certify_resonance_counting(tampered_subset=None):
    # Pure power coincidence exclusion check: b^i != c^j for all distinct b, c in [H, 2H), H in 2..40, i,j in 1..6
    for shell_h in range(2, 41):
        seen_powers = {}
        for b in range(shell_h, 2 * shell_h):
            for i in range(1, 7):
                val = b ** i
                if val in seen_powers:
                    check(seen_powers[val][0] == b, "pure power coincidence in [H, 2H)")
                else:
                    seen_powers[val] = (b, i)

    if tampered_subset is not None:
        exact_p, _, _, _ = exact_resonance_data(2, 3, 6)
        check(exact_p[6] <= tampered_subset, "missing resonant partner")
        return

    small_configs = (
        (1, 4, (4, 6, 9)),
        (2, 3, (6, 8, 11)),
        (3, 3, (8, 10)),
        (3, 4, (10,)),
    )
    total_small_shells = 0
    total_relations = 0
    max_exact_deg = 0
    max_lp_deg = 0
    saw_pell_6_8 = False
    saw_linear_8_12 = False
    saw_asym_10_18 = False

    for deg_k, cap_n, shells in small_configs:
        ck_lower = ck_star_n2_lower_bound(deg_k, cap_n)
        for shell_h in shells:
            total_small_shells += 1
            exact_p, deg_pairs, rel_pairs, rel_cnt = exact_resonance_data(deg_k, cap_n, shell_h)
            total_relations += rel_cnt
            lp_p = leading_power_candidates_bruteforce(deg_k, cap_n, shell_h)
            lp_fast = leading_power_candidates_interval(deg_k, cap_n, shell_h)
            check(lp_p == lp_fast, "interval vs bruteforce LP mismatch")
            for b in range(shell_h, 2 * shell_h):
                check(b in exact_p[b], "diagonal self-resonance")
                check(exact_p[b] <= lp_p[b], "LP containment failed")
                check(len(lp_p[b]) <= ck_lower, "exceeded C_K^* N^2 bound")
                if len(exact_p[b]) > max_exact_deg:
                    max_exact_deg = len(exact_p[b])
                if len(lp_p[b]) > max_lp_deg:
                    max_lp_deg = len(lp_p[b])
            if (deg_k, cap_n, shell_h) == (2, 3, 6) and 8 in exact_p[6]:
                check((2, 2) in deg_pairs[(6, 8)], "Pell (6,8) degree pair")
                saw_pell_6_8 = True
            if (deg_k, cap_n, shell_h) == (3, 3, 8) and 12 in exact_p[8]:
                check((1, 1) in deg_pairs[(8, 12)], "linear (8,12) degree pair")
                saw_linear_8_12 = True
            if (deg_k, cap_n, shell_h) == (3, 4, 10) and 18 in exact_p[10]:
                check(
                    (3, 2) in deg_pairs[(10, 18)]
                    and ((-1, 0, 1), (-1, -3, 0)) in rel_pairs[(10, 18)],
                    "asymmetric (10,18) witness",
                )
                saw_asym_10_18 = True

    check(saw_pell_6_8 and saw_linear_8_12 and saw_asym_10_18, "missing resonance archetypes")

    # Non-vacuous large-H shells where H > C_K^* N^2 (including K = 2 with log(2) > 0):
    large_configs = ((1, 3, 400), (2, 2, 1200))
    max_large_lp = 0
    for deg_k, cap_n, shell_h in large_configs:
        ck_lower = ck_star_n2_lower_bound(deg_k, cap_n)
        _, log_k_hi = rational_log_bracket(deg_k)
        ck_upper = (deg_k ** 2) * (31 + 30 * log_k_hi) * (cap_n ** 2)
        check(ck_lower <= ck_upper < shell_h, "large-H shell must exceed C_K^* N^2")
        exact_large, _, _, rel_cnt = exact_resonance_data(deg_k, cap_n, shell_h)
        total_relations += rel_cnt
        lp_large = leading_power_candidates_interval(deg_k, cap_n, shell_h)
        for b in range(shell_h, 2 * shell_h):
            check(b in exact_large[b] and exact_large[b] <= lp_large[b], "large-H LP containment")
            check(len(lp_large[b]) <= ck_lower, "large-H exceeded C_K^* N^2")
            if len(lp_large[b]) > max_large_lp:
                max_large_lp = len(lp_large[b])

    check(18 in range(18, 36) and 27 in range(18, 36) and (18 ** 3) == 8 * (27 ** 2),
          "weighted coincidence 18^3 = 8*27^2")
    emit(f"resonance_pairs small_shells={total_small_shells} large_shells={len(large_configs)} "
         f"relations={total_relations} max_small_lp={max_lp_deg} max_large_lp={max_large_lp} "
         "archetypes=(6,8),(8,12),(10,18),(18,27)=ok")


def star_discrepancy_rational(x_val, base_b, cap_n):
    pts = sorted((x_val * (base_b ** n)) % 1 for n in range(cap_n))
    best = Fraction(0, 1)
    for idx, pt in enumerate(pts):
        left_gap = abs(Fraction(idx, cap_n) - pt)
        right_gap = abs(Fraction(idx + 1, cap_n) - pt)
        if left_gap > best:
            best = left_gap
        if right_gap > best:
            best = right_gap
    return best


def exact_star_pass_measure(base_b, cap_n, eps):
    """Exact Lebesgue measure of {x in [0, 1) : D_N^*(x; b) <= eps} for N = 2 via piecewise-linear cells."""
    check(cap_n == 2, "analytic cell integrator specialized to N=2")
    cuts = {Fraction(0, 1), Fraction(1, 1)}
    for j in range(base_b):
        cuts.add(Fraction(j, base_b))
        cuts.add(Fraction(j + 1, base_b))
        split = Fraction(j, base_b - 1)
        if 0 <= split <= 1:
            cuts.add(split)
        for level in (eps, Fraction(1, 2) - eps, Fraction(1, 2) + eps, 1 - eps):
            if 0 <= level <= 1:
                cuts.add(level)
            cand = Fraction(j, base_b) + level / base_b
            if 0 <= cand <= 1:
                cuts.add(cand)
    ordered = sorted(cuts)
    passing_intervals = []
    for left, right in zip(ordered, ordered[1:]):
        mid = (left + right) / 2
        if star_discrepancy_rational(mid, base_b, 2) <= eps:
            passing_intervals.append((left, right))
    return passing_intervals


def interval_intersection_measure(list_a, list_b):
    total = Fraction(0, 1)
    for a0, a1 in list_a:
        for b0, b1 in list_b:
            lo = max(a0, b0)
            hi = min(a1, b1)
            if hi > lo:
                total += hi - lo
    return total


def min_nonzero_mixed_gap(deg_k, cap_n, base_b, base_c):
    """Returns (is_resonant_for_n_ge_1, min_positive_abs_sum) over nonzero (h, k)."""
    dim = cap_n - 1
    saw_zero = False
    best = None
    for h_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
        sb = sum(h_vec[idx] * (base_b ** (idx + 1)) for idx in range(dim))
        for k_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
            if all(v == 0 for v in h_vec) and all(v == 0 for v in k_vec):
                continue
            val = abs(sb + sum(k_vec[idx] * (base_c ** (idx + 1)) for idx in range(dim)))
            if val == 0:
                saw_zero = True
            elif best is None or val < best:
                best = val
    return saw_zero, best


def certify_omission_and_false_independence(
    claim_zero_cov_with_n0=False,
    claim_unqualified_n0_formula=False,
    claim_indep=False,
):
    # 1. Exact n = 0 covariance boundary condition:
    #    Cov(W_tilde_b, W_tilde_c) == Var(f) * [P(Bin(N-1, p_tilde) = m_N - 1)]^2
    #    holds when sum h_i b^i + sum k_j c^j not in [-2K, 2K] for all (h, k) != (0, 0),
    #    and CAN FAIL when a nonzero relation hits [-2K, 2K] \ {0}!
    f1_half = {-1: Fraction(1, 4), 0: Fraction(1, 2), 1: Fraction(1, 4)}
    var_f1_half = Fraction(1, 4) ** 2 + Fraction(1, 4) ** 2
    check(var_f1_half == Fraction(1, 8), "Var(f1_half) == 1/8")

    f1_third = {-1: Fraction(1, 6), 0: Fraction(1, 3), 1: Fraction(1, 6)}
    var_f1_third = Fraction(1, 6) ** 2 + Fraction(1, 6) ** 2
    check(var_f1_third == Fraction(1, 18), "Var(f1_third) == 1/18")

    # (a) Strongly separated pair (8, 11) at K = 1: avoids [-2, 2] across N in {2, 3, 4} (min gap 3 > 2).
    # Verify BOTH omitted-n=0 zero covariance and retained-n=0 exact formula across ALL 6 (N, m_N, p) cases:
    # (N, m_N) in {(2, 1), (3, 2), (4, 2)} and p in {1/2, 1/3}.
    for cap_n in (2, 3, 4):
        check(min_nonzero_mixed_gap(1, cap_n, 8, 11) == (False, 3), "(8,11) strong 2K separation")

    cases_8_11 = (
        (2, 1, (1,), (0, 1), f1_half, var_f1_half, Fraction(1, 2), Fraction(1, 32)),
        (2, 1, (1,), (0, 1), f1_third, var_f1_third, Fraction(1, 3), Fraction(2, 81)),
        (3, 2, (1, 2), (0, 1, 2), f1_half, var_f1_half, Fraction(1, 2), Fraction(1, 32)),
        (3, 2, (1, 2), (0, 1, 2), f1_third, var_f1_third, Fraction(1, 3), Fraction(8, 729)),
        (4, 2, (1, 2, 3), (0, 1, 2, 3), f1_half, var_f1_half, Fraction(1, 2), Fraction(9, 512)),
        (4, 2, (1, 2, 3), (0, 1, 2, 3), f1_third, var_f1_third, Fraction(1, 3), Fraction(8, 729)),
    )
    cov_omit_8_11 = None
    cov_keep_8_11 = None
    for cap_n, m_n, omit_pows, keep_pows, f_dict, var_f, p_val, expected_cov in cases_8_11:
        n = cap_n - 1
        alpha_o = build_wb_spectrum(f_dict, omit_pows, m_n)
        mb_o, mc_o, mix_o = eval_moments_from_tensor(alpha_o, omit_pows, 8, 11)
        cov_o = mix_o - mb_o * mc_o
        check(cov_o == 0, f"omitted n=0 exact zero covariance (8,11) N={cap_n}")

        alpha_k = build_wb_spectrum(f_dict, keep_pows, m_n)
        mb_k, mc_k, mix_k = eval_moments_from_tensor(alpha_k, keep_pows, 8, 11)
        cov_k = mix_k - mb_k * mc_k
        pred = var_f * ((comb(n, m_n - 1) * (p_val ** (m_n - 1)) * ((1 - p_val) ** (n - m_n + 1))) ** 2)
        if claim_zero_cov_with_n0 and cap_n == 3 and p_val == Fraction(1, 2):
            check(cov_k == 0, "kept n=0 has nonzero covariance off [-2K, 2K]")
            return
        check(cov_k == pred == expected_cov, f"kept n=0 exact covariance (8,11) N={cap_n}")
        if cap_n == 3 and p_val == Fraction(1, 2):
            cov_omit_8_11 = cov_o
            cov_keep_8_11 = cov_k

    # Asymmetric p_tilde = 1/3 at N = 3, m_3 = 2: (5, 7) deviates (65/5832 != 8/729)
    alpha_keep_3_third = build_wb_spectrum(f1_third, (0, 1, 2), 2)
    mb_5t, mc_7t, mix_5_7_t = eval_moments_from_tensor(alpha_keep_3_third, (0, 1, 2), 5, 7)
    check(mix_5_7_t - mb_5t * mc_7t == Fraction(65, 5832) != Fraction(8, 729),
          "kept n=0 (5,7) deviation at p=1/3")

    # (b) Edge-case pairs hitting [-2K, 2K] \ {0} despite being non-resonant for n >= 1:
    # At K = 1, N = 2, m_2 = 1: (7, 8) has 1 + 7 - 8 = 0 => Cov(W_tilde_7, W_tilde_8) = 0 != 1/32;
    # (5, 7) has 2 + 5 - 7 = 0 => Cov(W_tilde_5, W_tilde_7) = 5/128 != 1/32.
    check(min_nonzero_mixed_gap(1, 2, 7, 8) == (False, 1), "(7,8) gap 1 in [-2,2]")
    check(min_nonzero_mixed_gap(1, 2, 5, 7) == (False, 2), "(5,7) gap 2 in [-2,2]")
    alpha_omit_2 = build_wb_spectrum(f1_half, (1,), 1)
    alpha_keep_2 = build_wb_spectrum(f1_half, (0, 1), 1)
    pred_2_half = var_f1_half * ((comb(1, 0) * Fraction(1, 2)) ** 2)
    check(pred_2_half == Fraction(1, 32), "N=2 formula value 1/32")

    m7_o, m8_o, mix_78_o = eval_moments_from_tensor(alpha_omit_2, (1,), 7, 8)
    m7_k, m8_k, mix_78_k = eval_moments_from_tensor(alpha_keep_2, (0, 1), 7, 8)
    cov_keep_7_8 = mix_78_k - m7_k * m8_k
    if claim_unqualified_n0_formula:
        check(cov_keep_7_8 == pred_2_half, "nonzero [-2K, 2K] relation breaks n=0 formula")
        return
    check(mix_78_o - m7_o * m8_o == 0 and cov_keep_7_8 == 0 != pred_2_half,
          "(7,8) N=2 exact cancellation Cov=0")

    m5_o, m7_o2, mix_57_o = eval_moments_from_tensor(alpha_omit_2, (1,), 5, 7)
    m5_k, m7_k2, mix_57_k = eval_moments_from_tensor(alpha_keep_2, (0, 1), 5, 7)
    check(mix_57_o - m5_o * m7_o2 == 0 and mix_57_k - m5_k * m7_k2 == Fraction(5, 128) != pred_2_half,
          "(5,7) N=2 edge-case Cov=5/128")

    # At K = 1, N = 4, m_4 = 2: (7, 9) hits gap 2 (Cov = 37/2048 != 9/512), whereas (8, 11) gives 9/512
    check(min_nonzero_mixed_gap(1, 4, 7, 9) == (False, 2), "(7,9) N=4 gap 2")
    alpha_keep_4 = build_wb_spectrum(f1_half, (0, 1, 2, 3), 2)
    pred_4_half = var_f1_half * ((comb(3, 1) * (Fraction(1, 2) ** 3)) ** 2)
    m7_4, m9_4, mix_79_4 = eval_moments_from_tensor(alpha_keep_4, (0, 1, 2, 3), 7, 9)
    m8_4, m11_4, mix_811_4 = eval_moments_from_tensor(alpha_keep_4, (0, 1, 2, 3), 8, 11)
    check(
        pred_4_half == Fraction(9, 512)
        and mix_79_4 - m7_4 * m9_4 == Fraction(37, 2048) != pred_4_half
        and mix_811_4 - m8_4 * m11_4 == pred_4_half,
        "N=4 (7,9) vs (8,11) n=0 covariance contrast",
    )

    # 2. False-independence counterexample A: dyadic shell [8, 16) with H = 8 > 2K + 1 = 7 (K = 3, n = 0 omitted)
    f3 = poly_f3_coeffs()
    alpha_f3 = build_wb_spectrum(f3, (1,), 1)
    m8, m12, mix_8_12 = eval_moments_from_tensor(alpha_f3, (1,), 8, 12)
    if claim_indep:
        check(mix_8_12 == m8 * m12, "cross-base independence fails in [H, 2H)")
        return
    check(m8 == Fraction(1, 2) and m12 == Fraction(1, 2) and mix_8_12 == Fraction(9, 32),
          "dyadic shell (8,12) resonance 9/32 != 1/4")

    # 3. False-independence counterexample B: exact star-discrepancy pass sets at N = 2, eps = 2/5
    eps_star = Fraction(2, 5)
    pass_2 = exact_star_pass_measure(2, 2, eps_star)
    pass_3 = exact_star_pass_measure(3, 2, eps_star)
    pass_4 = exact_star_pass_measure(4, 2, eps_star)
    meas_2 = sum(hi - lo for lo, hi in pass_2)
    meas_3 = sum(hi - lo for lo, hi in pass_3)
    meas_4 = sum(hi - lo for lo, hi in pass_4)
    meas_23 = interval_intersection_measure(pass_2, pass_3)
    meas_34 = interval_intersection_measure(pass_3, pass_4)
    check(meas_2 == Fraction(1, 5) and meas_3 == Fraction(1, 5) and meas_4 == Fraction(3, 20),
          "star N=2 marginal measures")
    check(meas_23 == 0 and meas_23 < meas_2 * meas_3, "negative correlation (2,3)")
    check(meas_34 == Fraction(1, 20) and meas_34 > meas_3 * meas_4, "positive correlation (3,4)")

    # 4. Exact base-2 autocorrelation on [0, 1/3) (sigma_2^2 = 14/27 > 1/4)
    p_third = Fraction(1, 3)
    for lag_m in range(1, 9):
        denom = 3 * (1 << lag_m)
        hits = sum(1 for j in range(1 << lag_m) if ((j << lag_m) % denom) < (1 << lag_m))
        joint_meas = Fraction(hits, denom)
        cov_m = joint_meas - p_third * p_third
        expected_cov = Fraction(2, 9 * (4 ** ((lag_m + 1) // 2)))
        check(cov_m == expected_cov, "base-2 [0,1/3) lag covariance")
    sigma2_sq = Fraction(2, 9) + 2 * Fraction(4, 9) * Fraction(Fraction(1, 4), 1 - Fraction(1, 4))
    check(sigma2_sq == Fraction(14, 27) and sigma2_sq > Fraction(1, 4), "sigma_2^2 == 14/27 > 1/4")

    # 5. Proposition 5.4(2) dyadic-prefix star discrepancy control:
    #    [0, 2^{-N}) does NOT force D_N^* >= 1 - 1/N (counterexample x = 99/100 * 2^{-10}),
    #    whereas [0, 2^{-(N+k)}) with 2^{-k} < 1 - eps guarantees D_N^* >= 1 - 2^{-k} > eps!
    x_unshifted = Fraction(99, 100) * Fraction(1, 1 << 10)
    d_unshifted = star_discrepancy_rational(x_unshifted, 2, 10)
    check(d_unshifted < Fraction(9, 10), "unshifted [0, 2^{-N}) counterexample")
    x_shifted = Fraction(99, 100) * Fraction(1, 1 << (10 + 3))
    d_shifted = star_discrepancy_rational(x_shifted, 2, 10)
    check(d_shifted >= Fraction(7, 8) > Fraction(4, 5), "shifted [0, 2^{-(N+k)}) lower bound")

    emit(f"omission_and_dep (8,11):omit={cov_omit_8_11},keep={cov_keep_8_11} "
         f"(7,8)N2_keep={cov_keep_7_8} (5,7)N2_keep={Fraction(5, 128)} "
         f"shell_8_12={mix_8_12}!={m8 * m12} "
         f"star_N2:P23={meas_23}<{meas_2 * meas_3},P34={meas_34}>{meas_3 * meas_4} "
         f"sigma2_1_3={sigma2_sq}")


def certify_corruptions(ast_lines):
    reject("untapered Gibbs leakage", certify_fejer_and_taper, Fraction(1, 4))
    reject("false small-base expectation claim", certify_base_collision_thresholds, (2, Fraction(1, 4)))
    reject("false n=0 boundary ratio", certify_binomial_thresholds, Fraction(40, 49))
    reject("missing resonant partner", certify_resonance_counting, {6})
    reject("kept n=0 has nonzero covariance off [-2K, 2K]",
           certify_omission_and_false_independence, True, False, False)
    reject("nonzero [-2K, 2K] relation breaks n=0 formula",
           certify_omission_and_false_independence, False, True, False)
    reject("cross-base independence fails in [H, 2H)",
           certify_omission_and_false_independence, False, False, True)
    reject("unexpected CLI arguments", main, ["extra"])
    digest = sha256(SELF.read_bytes()).hexdigest()[:16]
    emit(f"self_audit ast_lines={ast_lines} zero_float=ok zero_assert=ok "
         f"corruptions_rejected=11 verify_sha256_16={digest}")


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    validate_cli_args(args)
    ast_lines = check_self_ast()
    certify_rate_minimizer()
    certify_fejer_and_taper()
    certify_base_collision_thresholds()
    certify_binomial_thresholds()
    certify_resonance_counting()
    certify_omission_and_false_independence()
    certify_corruptions(ast_lines)


if __name__ == "__main__":
    main()
