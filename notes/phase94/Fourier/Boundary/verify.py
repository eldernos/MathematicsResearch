"""Exact zero-float dual-method finite verifier for Phase 94 Package A3 (Fourier decay boundary).

Standard library only; zero floating-point literals or operations, zero true-division operators,
and zero assert statements. Combines Method 1 (exact sparse Fourier coefficient dictionaries) with
Method 2 (exact pointwise regular-grid quadrature and discrete Fourier transform on Z/MZ lifted
injectively via Lucas-certified primes p_fast = 7 * 17 * 2^23 + 1 and p_big = 3^77 * 2^24 + 1,
cross-checked against direct cyclotomic polynomial quotient arithmetic in Q[z]/(z^(M/2) + 1)).
"""

import ast
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import factorial
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))

# Fast 30-bit NTT prime p_fast = 7 * 17 * 2^23 + 1 = 998244353 (primitive root 3),
# paired with 147-bit Pierpoint prime p_big = 3^77 * 2^24 + 1 (primitive root 7) for deep powers.
PRIME_FAST = 7 * 17 * (1 << 23) + 1
PRIMITIVE_ROOT_FAST = 3
PRIME_EXP3 = 77
PRIME_EXP2 = 24
PRIME_P = (3 ** PRIME_EXP3) * (1 << PRIME_EXP2) + 1
PRIMITIVE_ROOT_G = 7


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
            raise ValueError("forbidden float, div, or assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float, div, or assert")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float, div, or assert")
    return len(source_text.splitlines())


def check_self_ast(rejection_log):
    raw = SELF.read_bytes()
    check(b"\r" not in raw, "CRLF in verify.py")
    src = raw.decode("utf-8")
    lines = audit_source(src)
    reject(rejection_log, "forbidden float, div, or assert", audit_source, "x = 1" + ".5\n")
    reject(rejection_log, "forbidden float, div, or assert", audit_source, "x = 1 / 2\n")
    reject(rejection_log, "forbidden float, div, or assert", audit_source, "ass" + "ert True\n")
    reject(rejection_log, "forbidden float, div, or assert", audit_source, "y = fl" + "oat(3)\n")
    return lines


# ---------------------------------------------------------------------------
# Exact rational calculus enclosures (log, exp, Bernoulli KL rate I(eps))
# ---------------------------------------------------------------------------

def _unit_interval_log_bounds(m_q, terms):
    # Requires 1/2 <= m_q <= 2, so |u| = |(m_q - 1)/(m_q + 1)| <= 1/3.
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


def rational_log_bounds(x_val, terms=40):
    x_q = Fraction(x_val)
    check(x_q > 0 and terms >= 1, "log domain")
    m_q = x_q
    k_pow = 0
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
    check(0 < x_q <= 4 and terms > 8, "exp domain")
    partial = Fraction(0, 1)
    power = Fraction(1, 1)
    for k in range(terms):
        partial += Fraction(power, factorial(k))
        power *= x_q
    # Geometric remainder bound for k >= terms when x_q / terms <= 1/2:
    ratio = Fraction(x_q, terms)
    check(ratio <= Fraction(1, 2), "exp remainder ratio")
    rem = Fraction(Fraction(power, factorial(terms)), 1 - ratio)
    return partial, partial + rem


def kl_bounds_and_slope(eps, p_val, terms=40):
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


def exact_star_discrepancy(samples):
    n_len = len(samples)
    check(n_len >= 1 and all(0 <= y < 1 for y in samples), "sample domain")
    ys = sorted(samples)
    best = Fraction(0, 1)
    for idx, y_val in enumerate(ys):
        gap_lo = abs(Fraction(idx, n_len) - y_val)
        gap_hi = abs(Fraction(idx + 1, n_len) - y_val)
        if gap_lo > best:
            best = gap_lo
        if gap_hi > best:
            best = gap_hi
    return best


def certify_parameters_and_entropy(bad_rate_claim=False):
    eps = Fraction(1, 16)
    lam = Fraction(1, 256)
    pinsker_lb = 2 * eps * eps
    check(pinsker_lb == Fraction(1, 128) and pinsker_lb > lam, "pinsker 1/128 > 1/256")
    if bad_rate_claim:
        check(lam >= pinsker_lb, "false rate inequality")

    # Certify p_*(1/16) in (4791/10000, 4792/10000) and I(1/16) > 1/128 > 1/256:
    left = Fraction(4791, 10000)
    right = Fraction(4792, 10000)
    v_l_lo, v_l_hi, d_l_lo, d_l_hi = kl_bounds_and_slope(eps, left, 40)
    _, v_r_hi, d_r_lo, _ = kl_bounds_and_slope(eps, right, 40)
    check(d_l_hi < 0 < d_r_lo, "p_*(1/16) derivative bracket")
    i_lo = v_l_lo + d_l_lo * (right - left)
    i_hi = min(v_l_hi, v_r_hi)
    mid_p = Fraction(1 - eps, 2)
    mid_lo, _, _, mid_slope_hi = kl_bounds_and_slope(eps, mid_p, 40)
    check(mid_p == Fraction(15, 32) < left and mid_slope_hi < 0, "midpoint suboptimal at 1/16")
    check(lam < Fraction(1, 128) < i_lo < i_hi < mid_lo, "I(1/16) sandwich")
    scaled_lo = int(i_lo * (10 ** 7))
    scaled_hi = int(i_hi * (10 ** 7)) + 1
    check((scaled_lo, scaled_hi) == (78192, 78193), "10^7 I(1/16) digits")

    # Minimum N_1 multiple of 16 with H_1 = ceil(exp(N_1 / 256)) >= 8 is N_1 = 512,
    # plus Theorem 1.4(3)-(4) and Section 3.2 onset checks at N = 512, 9600, 22528:
    _, e_496_hi = rational_exp_positive_bounds(Fraction(496, 256), 24)
    e_512_lo, e_512_hi = rational_exp_positive_bounds(Fraction(512, 256), 24)
    check(e_496_hi < 7 < e_512_lo < e_512_hi < 8, "H_1>=8 onset at N_1=512")
    check(Fraction(512, 8) == 64 > Fraction(1, 2), "stage-1 N_1/H_1=64>1/2 requires separate 1/2 cap")
    log2_lo, log2_hi = rational_log_bounds(2, 30)
    check(849 * 849 > 720000 and Fraction(849, 1250) < log2_lo, "global 1/1250 stage-1 bound")
    _, log_9600_hi = rational_log_bounds(9600, 30)
    _, log_22528_hi = rational_log_bounds(22528, 30)
    check(log_9600_hi < Fraction(9600, 1024) == Fraction(75, 8), "N>=9600 onset log(N)<lam*N/4")
    check(log_22528_hi < Fraction(22528, 2048) == 11, "N>=22528 onset log(N)<lam*N/8 for 5/(128*sqrt(2))")
    check(Fraction(5, 128) ** 2 > Fraction(1, 32) ** 2, "strict threshold 5/(128*sqrt(2)) > 1/(32*sqrt(2))")

    # Exact cosine-to-discrepancy rational chain:
    late_frac = Fraction(15, 16)
    prefix_frac = Fraction(1, 16)
    late_thresh = Fraction(2, 5)
    full_cos_lb = late_frac * late_thresh - prefix_frac
    star_disc_lb = Fraction(full_cos_lb, 4)
    check(full_cos_lb == Fraction(5, 16), "full cosine threshold 5/16")
    check(star_disc_lb == Fraction(5, 64) and star_disc_lb > eps, "5/64 > 1/16")

    # Exact rational Koksma inequality |avg cos(2*pi*y)| <= 4 * D_N^* on rational-cosine nodes
    # (including ties and y = 0):
    node_cos = (
        (Fraction(0, 1), Fraction(1, 1)),
        (Fraction(1, 6), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(0, 1)),
        (Fraction(1, 3), Fraction(-1, 2)),
        (Fraction(1, 2), Fraction(-1, 1)),
        (Fraction(2, 3), Fraction(-1, 2)),
        (Fraction(3, 4), Fraction(0, 1)),
        (Fraction(5, 6), Fraction(1, 2)),
    )
    koksma_cases = 0
    for n_len in (1, 2, 3, 4):
        for combo in combinations_with_replacement(node_cos, n_len):
            pts = [item[0] for item in combo]
            avg_cos = Fraction(sum((item[1] for item in combo), Fraction(0, 1)), n_len)
            d_star = exact_star_discrepancy(pts)
            check(abs(avg_cos) <= 4 * d_star, "Koksma bound violated")
            koksma_cases += 1

    # Sub-exponential alpha in (0, 1/2) exponent inequalities + boundary initialization
    # alpha = 1/8, kappa = 1/5, N_1 = 32 (u_1 = 2 > log 7, H_1 = 8, s_1 = 2) + large continuation:
    for alpha in (Fraction(1, 8), Fraction(1, 4), Fraction(3, 8), Fraction(7, 16)):
        lo_k = Fraction(alpha, 1 - alpha)
        kappa = Fraction(lo_k + 1, 2)
        check(0 < lo_k < kappa < 1, "kappa range")
        check(Fraction(kappa, 1 + kappa) > alpha, "Fourier decay exponent > alpha")
        check(kappa < Fraction(1 + kappa, 2) < 1, "resonance window strictly below N_j")
    _, log7_hi = rational_log_bounds(7, 30)
    e3_lo, _ = rational_exp_positive_bounds(3, 24)
    _, log16_hi = rational_log_bounds(16, 30)
    check(log7_hi < 2 < 3 and 16 < e3_lo, "u_1=2>log(7) gives H_1=8 and 2*H_1<e^(u_1+1)")
    check(log2_hi + 32 * log16_hi < 2 * 32 * 2, "log(2*D_1) < 2*N_1^(1+kappa) at N_1=32,u_1=2")
    n2_cont, u2_cont = 32 * (10 ** 10), 200
    _, log_n2_hi = rational_log_bounds(n2_cont, 30)
    check((u2_cont ** 5) == n2_cont and log2_hi * 32 < Fraction(u2_cont, 4),
          "admissible large continuation past N_1=32")
    check(log_n2_hi < Fraction(u2_cont, 4) and log2_hi + n2_cont * (u2_cont + 1) < 2 * n2_cont * u2_cont,
          "large continuation decay and degree inequalities")

    return (f"params_entropy 10^7*I(1/16) in ({scaled_lo},{scaled_hi})>78125>39062 "
            f"onsets=512/9600/22528 subcrit_u1=2_ok cos_lb=5/16 D*_lb=5/64>1/16 koksma_cases={koksma_cases}")


def certify_window_and_tail_scope(claim_window_characterizes_overlap=False):
    # Test Theorem 3.3(2): on BOTH the critical rescaled scale T_j = sqrt(lam)*N_j = N_j/16
    # and the subcritical scale T_j = N_j^((1+kappa)/2), c_1 = 1/(8*sqrt(r)) and C_2 = 3/sqrt(d*r)
    # define sufficient gap intervals A_j(r,d), NOT an equivalence for [L_N, U_N] meeting S_j.
    # At r = 1, d = 1/16, K = 16: c_1 = 1/8, C_2 = 12, asymptotic overlap is (1/4, 4), while
    # t_1 = 3/16 in (1/8, 1/4) misses S_j below and t_2 = 8 in (4, 12) misses S_j above.
    r_val = Fraction(1, 1)
    d_val = Fraction(1, 16)
    k_deg = 16
    c1 = Fraction(1, 8)
    c2 = Fraction(12, 1)
    t1 = Fraction(3, 16)
    t_mid = Fraction(1, 1)
    t2 = Fraction(8, 1)
    check(c1 < t1 < Fraction(1, 4) < t_mid < 4 < t2 < c2, "t1 and t2 strictly inside (c1, C2)")
    check(r_val * t1 * t1 == Fraction(9, 256) < Fraction(1, 16), "t1 envelope limit < 1/16")
    check(d_val * r_val * t2 * t2 == 4 > 1, "t2 lower-edge limit > 1")

    log2_lo, log2_hi = rational_log_bounds(2, 30)
    _, log32_hi = rational_log_bounds(2 * k_deg, 30)

    # Check concrete stage with T_j = 4096 on BOTH mu (N_j = 65536, s_j = 4096, lam*N_j = 256)
    # and mu^(alpha) (kappa = 1/3, N_j = 64^3 = 262144, s_j = 16384, N_j^kappa = 64):
    stage_models = (
        ("critical", 65536, 4096, 256, 4096),
        ("subcritical", 262144, 16384, 64, 4096),
    )
    for tag, n_j, s_j, exp_j, t_j in stage_models:
        if tag == "critical":
            check(16 * t_j == n_j and 16 * s_j == n_j and 256 * exp_j == n_j, "critical T_j=N_j/16")
        else:
            check((exp_j ** 3) == n_j and (exp_j ** 2) == t_j and 16 * s_j == n_j, "subcritical T_j=N_j^(2/3)")
        # Shell S_j = [H_j^{s_j}/2, 2*D_j] log bounds using exp_j <= log(H_j) < exp_j + 1/7:
        shell_lo_lb = s_j * exp_j - log2_hi
        shell_hi_ub = log2_hi + n_j * (exp_j + 1)
        shell_hi_lb = log2_lo + n_j * (exp_j + log2_lo)

        left_gap_end = int(c1 * t_j)   # 512
        right_gap_beg = int(c2 * t_j)  # 49152
        n_below = int(t1 * t_j)        # 768
        n_overlap = int(t_mid * t_j)   # 4096
        n_above = int(t2 * t_j)        # 32768
        check(left_gap_end < n_below < n_overlap < n_above < right_gap_beg, "concrete lengths in B_j")

        # 1) Gap endpoint N = floor(c_1 * T_j) = 512 lies strictly below S_j:
        u_gap_ub = log32_hi + left_gap_end * (left_gap_end + 1)
        check(u_gap_ub < shell_lo_lb, "rescaled floor(c1*T_j) envelope below S_j")

        # 2) On critical mu, unrescaled floor(c_1 * N_j) = 8192 FAILS gap inclusion:
        if tag == "critical":
            n_unrescaled = int(c1 * n_j)
            u_unrescaled_lb = n_unrescaled * n_unrescaled
            check(u_unrescaled_lb > shell_lo_lb, "unrescaled c1*N_j enters/passes S_j on critical mu")

        # 3) Interior witness N = floor(t_1 * T_j) = 768 misses S_j completely below (U_N < H_j^{s_j}/2):
        u_below_ub = log32_hi + n_below * (n_below + 1)
        check(u_below_ub < shell_lo_lb, "interior t1 witness completely below S_j")

        # 4) Interior witness N = floor(t_2 * T_j) = 32768 misses S_j completely above (L_N > 2*D_j):
        s_above = int(d_val * n_above)
        l_above_lb = (s_above - 1) * n_above
        check(l_above_lb > shell_hi_ub, "interior t2 witness completely above S_j")

        # 5) Midpoint N = T_j = 4096 genuinely intersects S_j (BOTH U_N >= H_j^{s_j}/2 AND L_N <= 2*D_j):
        s_ov = int(d_val * n_overlap)
        u_ov_lb = n_overlap * n_overlap
        l_ov_ub = (s_ov - 1) * (n_overlap + 1)
        check(u_ov_lb > shell_lo_lb and l_ov_ub < shell_hi_lb, "midpoint witness genuinely intersects S_j")

    if claim_window_characterizes_overlap:
        # Asserting every N in (c_1*T_j, C_2*T_j) intersects S_j fails on both t_1 and t_2:
        check(False, "interior of (c1*T_j, C2*T_j) misses shell S_j")

    # Pinsker proof that on critical mu (T_j = N_j/16), every squeezing rate r in (I(1/16), 9/1024]
    # forces tau - p < 1/15, sigma_0 < 1/480, d < 1/30, and 1/(16*sqrt(d*r)) > 3 > 1 (so C_2*T_j > N_j):
    r_squeeze_cap = Fraction(9, 1024)
    _, i_16_hi, _, _ = kl_bounds_and_slope(Fraction(1, 16), Fraction(4791, 10000), 30)
    check(i_16_hi < r_squeeze_cap, "I(1/16) < 9/1024")
    check(Fraction(r_squeeze_cap, 2) < Fraction(1, 15) ** 2, "Pinsker tau-p < 1/15 on (I(1/16), 9/1024]")
    sigma_ub = Fraction(Fraction(1, 15) - Fraction(1, 16), 2)
    d_ub = Fraction(sigma_ub, Fraction(1, 16))
    check(sigma_ub == Fraction(1, 480) and d_ub == Fraction(1, 30), "sigma_0 < 1/480 and d < 1/30")
    check(256 * d_ub * r_squeeze_cap == Fraction(3, 40) < Fraction(1, 9),
          "actual intersection edge T_j/sqrt(d*r) > 3*N_j > N_j on critical mu near I(1/16)")

    # M2 binomial constant comparison at r = 1, p = 1/2, tau -> 9/16:
    # D_KL(9/16 || 1/2) < 1/100 < 1/64 = 4*lam, so at N = N_j/4 inside B_j on critical mu, H_j^{-1}/a_N -> 0:
    _, kl_half_hi, _, _ = kl_bounds_and_slope(Fraction(1, 16), Fraction(1, 2), 30)
    check(kl_half_hi < Fraction(1, 100) < Fraction(1, 64),
          "D_KL(9/16||1/2) < 1/100 < 4*lam shows H_j^{-1}/a_N -> 0 at N=N_j/4 on critical mu")

    return "window_scope T_crit=N_j/16 t1_below=ok t2_above=ok mid_hit=ok crit_squeeze>3*N_j kl_half<1/100"


# ---------------------------------------------------------------------------
# Method 1: Exact sparse Fourier coefficient dictionaries {freq: Fraction}
# ---------------------------------------------------------------------------

def poly_const(c_val):
    q_val = Fraction(c_val)
    return {0: q_val} if q_val != 0 else {}


def poly_add(poly_a, poly_b):
    out = dict(poly_a)
    for freq, coeff in poly_b.items():
        new_val = out.get(freq, Fraction(0, 1)) + coeff
        if new_val == 0:
            out.pop(freq, None)
        else:
            out[freq] = new_val
    return out


def poly_scale(poly_a, scalar):
    s_q = Fraction(scalar)
    if s_q == 0:
        return {}
    return {freq: coeff * s_q for freq, coeff in poly_a.items()}


def poly_mul(poly_a, poly_b):
    out = {}
    for f_a, c_a in poly_a.items():
        for f_b, c_b in poly_b.items():
            freq = f_a + f_b
            new_val = out.get(freq, Fraction(0, 1)) + c_a * c_b
            if new_val == 0:
                out.pop(freq, None)
            else:
                out[freq] = new_val
    return out


def poly_pow(poly_a, exp_m):
    check(exp_m >= 0, "negative power")
    res = poly_const(1)
    base = poly_a
    rem = exp_m
    while rem > 0:
        if rem & 1:
            res = poly_mul(res, base)
        rem >>= 1
        if rem > 0:
            base = poly_mul(base, base)
    return res


def poly_cos(freq_m):
    check(freq_m > 0, "cosine frequency must be positive")
    half = Fraction(1, 2)
    return {-freq_m: half, freq_m: half}


def build_p_jb_fourier(base_b, s_idx, n_idx):
    res = poly_const(1)
    for i_idx in range(s_idx, n_idx):
        factor = poly_add(poly_const(1), poly_cos(base_b ** i_idx))
        res = poly_mul(res, factor)
    return res


def build_p_j_fourier(h_val, s_idx, n_idx):
    acc = {}
    for base_b in range(h_val, 2 * h_val):
        acc = poly_add(acc, build_p_jb_fourier(base_b, s_idx, n_idx))
    return poly_scale(acc, Fraction(1, h_val))


def build_c_jb_fourier(base_b, s_idx, n_idx):
    l_len = n_idx - s_idx
    check(l_len >= 1, "empty late block")
    acc = {}
    for i_idx in range(s_idx, n_idx):
        acc = poly_add(acc, poly_cos(base_b ** i_idx))
    return poly_scale(acc, Fraction(1, l_len))


def poly_integral(poly_a):
    return poly_a.get(0, Fraction(0, 1))


def poly_l1_norm(poly_a):
    return sum((abs(c) for c in poly_a.values()), Fraction(0, 1))


def poly_l2_sq(poly_a):
    return sum((c * c for c in poly_a.values()), Fraction(0, 1))


def poly_sup_nonzero(poly_a):
    vals = [abs(c) for f, c in poly_a.items() if f != 0]
    return max(vals) if vals else Fraction(0, 1)


def poly_degree(poly_a):
    return max((abs(f) for f in poly_a), default=0)


# ---------------------------------------------------------------------------
# Method 2: Exact pointwise regular-grid quadrature / DFT on Z/MZ
# ---------------------------------------------------------------------------

def certify_lucas_primes():
    # Lucas primality certificate for PRIME_FAST = 7 * 17 * 2^23 + 1:
    check(PRIME_FAST == 998244353 and PRIME_FAST == 7 * 17 * (1 << 23) + 1, "fast prime definition")
    check(pow(PRIMITIVE_ROOT_FAST, PRIME_FAST - 1, PRIME_FAST) == 1, "fast Fermat test")
    for q_fac in (2, 7, 17):
        check(pow(PRIMITIVE_ROOT_FAST, (PRIME_FAST - 1) // q_fac, PRIME_FAST) != 1, "fast prime order")
    # Lucas primality certificate for PRIME_P = 3^77 * 2^24 + 1 (147 bits):
    check(PRIME_P == (3 ** PRIME_EXP3) * (1 << PRIME_EXP2) + 1, "prime definition")
    check(PRIME_P.bit_length() == 147, "prime bit length")
    check(pow(PRIMITIVE_ROOT_G, PRIME_P - 1, PRIME_P) == 1, "Fermat test")
    check(pow(PRIMITIVE_ROOT_G, (PRIME_P - 1) // 2, PRIME_P) == PRIME_P - 1, "order factor 2")
    check(pow(PRIMITIVE_ROOT_G, (PRIME_P - 1) // 3, PRIME_P) != 1, "order factor 3")


class ExactDyadicGrid:
    """Pointwise evaluator on x_k = k / M (M = 2^r) via primitive M-th root in F_p."""

    def __init__(self, log2_m, use_big_prime=False):
        if use_big_prime:
            max_exp2, mod_p, gen_g = PRIME_EXP2, PRIME_P, PRIMITIVE_ROOT_G
        else:
            max_exp2, mod_p, gen_g = 23, PRIME_FAST, PRIMITIVE_ROOT_FAST
        check(1 <= log2_m <= max_exp2, "grid exponent out of range")
        self.log2_m = log2_m
        self.mod_p = mod_p
        self.size_m = 1 << log2_m
        self.mask = self.size_m - 1
        omega = pow(gen_g, (mod_p - 1) // self.size_m, mod_p)
        check(pow(omega, self.size_m // 2, mod_p) == mod_p - 1, "omega exact order M")
        inv2 = (mod_p + 1) // 2
        self.inv_m = pow(self.size_m, mod_p - 2, mod_p)
        w_pow = [1] * self.size_m
        cur = 1
        for k in range(1, self.size_m):
            cur = (cur * omega) % mod_p
            w_pow[k] = cur
        self.w_pow = w_pow
        self.cos_tab = [((w_pow[k] + w_pow[(-k) & self.mask]) * inv2) % mod_p
                        for k in range(self.size_m)]

    def eval_p_jb(self, base_b, s_idx, n_idx):
        m_len = self.size_m
        mask = self.mask
        mod_p = self.mod_p
        cos_tab = self.cos_tab
        check(s_idx < n_idx, "empty product range")
        first_freq = (base_b ** s_idx) & mask
        vals = [(1 + cos_tab[(first_freq * k) & mask]) % mod_p for k in range(m_len)]
        for i_idx in range(s_idx + 1, n_idx):
            freq = (base_b ** i_idx) & mask
            for k in range(m_len):
                vals[k] = (vals[k] * (1 + cos_tab[(freq * k) & mask])) % mod_p
        return vals

    def eval_p_j(self, h_val, s_idx, n_idx):
        m_len = self.size_m
        mod_p = self.mod_p
        acc = [0] * m_len
        for base_b in range(h_val, 2 * h_val):
            p_b = self.eval_p_jb(base_b, s_idx, n_idx)
            for k in range(m_len):
                acc[k] = (acc[k] + p_b[k]) % mod_p
        inv_h = pow(h_val, mod_p - 2, mod_p)
        return [(v * inv_h) % mod_p for v in acc]

    def eval_c_jb(self, base_b, s_idx, n_idx):
        m_len = self.size_m
        mask = self.mask
        mod_p = self.mod_p
        cos_tab = self.cos_tab
        l_len = n_idx - s_idx
        inv_l = pow(l_len, mod_p - 2, mod_p)
        acc = [0] * m_len
        for i_idx in range(s_idx, n_idx):
            freq = (base_b ** i_idx) & mask
            for k in range(m_len):
                acc[k] = (acc[k] + cos_tab[(freq * k) & mask]) % mod_p
        return [(v * inv_l) % mod_p for v in acc]

    def mul_vals(self, vals_a, vals_b):
        mod_p = self.mod_p
        return [(a * b) % mod_p for a, b in zip(vals_a, vals_b)]

    def pow_vals(self, vals_a, exp_m):
        mod_p = self.mod_p
        return [pow(a, exp_m, mod_p) for a in vals_a]

    def sub_half_sq(self, vals_c):
        mod_p = self.mod_p
        inv2 = (mod_p + 1) // 2
        out = [0] * self.size_m
        for k, c_val in enumerate(vals_c):
            diff = (c_val - inv2) % mod_p
            out[k] = (diff * diff) % mod_p
        return out

    def lift_dft_coeff(self, vals, freq_h, max_deg, q_denom, l1_bound):
        mod_p = self.mod_p
        # Zero-aliasing guard + injective balanced modular lift guard:
        check(max_deg + abs(freq_h) < self.size_m, "aliasing grid too small")
        check(q_denom >= 1 and l1_bound >= 0, "invalid lift bounds")
        check(2 * q_denom * l1_bound + 1 < mod_p, "prime modulus too small for injective lift")
        mask = self.mask
        w_pow = self.w_pow
        step = (-freq_h) & mask
        if step == 0:
            total = sum(vals) % mod_p
        else:
            total = 0
            for k, v_k in enumerate(vals):
                total = (total + v_k * w_pow[(step * k) & mask]) % mod_p
        avg_mod = (total * self.inv_m) % mod_p
        num_mod = (avg_mod * q_denom) % mod_p
        if num_mod > mod_p // 2:
            num_int = num_mod - mod_p
        else:
            num_int = num_mod
        check(abs(num_int) <= q_denom * l1_bound, "lifted numerator exceeded L1 bound")
        return Fraction(num_int, q_denom)

    def integral(self, vals, max_deg, q_denom, l1_bound):
        return self.lift_dft_coeff(vals, 0, max_deg, q_denom, l1_bound)


def cyclotomic_quotient_dft_spectrum(base_b, s_idx, n_idx, log2_m):
    """Direct polynomial arithmetic in Q[z]/(z^(M/2) + 1) (zero modular arithmetic) for cross-check."""
    size_m = 1 << log2_m
    half_m = size_m // 2

    def cyc_mul(a_vec, b_vec):
        out = [Fraction(0, 1)] * half_m
        for i, a_val in enumerate(a_vec):
            if a_val == 0:
                continue
            for j, b_val in enumerate(b_vec):
                if b_val == 0:
                    continue
                idx = i + j
                if idx < half_m:
                    out[idx] += a_val * b_val
                else:
                    out[idx - half_m] -= a_val * b_val
        return out

    def z_power(exp_e):
        rem = exp_e % size_m
        vec = [Fraction(0, 1)] * half_m
        if rem < half_m:
            vec[rem] = Fraction(1, 1)
        else:
            vec[rem - half_m] = Fraction(-1, 1)
        return vec

    # Evaluate P_{j,b}(z^k) and (C_{j,b}(z^k) - 1/2)^2 P_{j,b}(z^k) at z_k = z^k in Q[z]/(z^(M/2)+1):
    l_len = n_idx - s_idx
    samples_r = []
    for k in range(size_m):
        p_vec = [Fraction(0, 1)] * half_m
        p_vec[0] = Fraction(1, 1)
        c_vec = [Fraction(0, 1)] * half_m
        for i_idx in range(s_idx, n_idx):
            m_freq = (base_b ** i_idx) * k
            zp = z_power(m_freq)
            zm = z_power(-m_freq)
            cos_vec = [Fraction(a + b, 2) for a, b in zip(zp, zm)]
            for d in range(half_m):
                c_vec[d] += Fraction(cos_vec[d], l_len)
            one_plus = list(cos_vec)
            one_plus[0] += 1
            p_vec = cyc_mul(p_vec, one_plus)
        c_shift = list(c_vec)
        c_shift[0] -= Fraction(1, 2)
        r_vec = cyc_mul(cyc_mul(c_shift, c_shift), p_vec)
        samples_r.append(r_vec)

    spectrum = {}
    for h_freq in range(-(half_m - 1), half_m):
        acc = [Fraction(0, 1)] * half_m
        for k in range(size_m):
            weight = cyc_mul(samples_r[k], z_power(-h_freq * k))
            for d in range(half_m):
                acc[d] += weight[d]
        check(all(acc[d] == 0 for d in range(1, half_m)), "non-scalar DFT coefficient in Q[z]/(z^(M/2)+1)")
        coeff = Fraction(acc[0], size_m)
        if coeff != 0:
            spectrum[h_freq] = coeff
    return spectrum


def certify_dual_method_engine(aliased_log2_m=None):
    certify_lucas_primes()
    # Three-way cross-check on (C - 1/2)^2 P for b = 8, s = 0, N = 2
    # (exact degree 25 < coarse upper bound 3*(1+8) = 27 < 64):
    p_dict = build_p_jb_fourier(8, 0, 2)
    c_dict = build_c_jb_fourier(8, 0, 2)
    diff_dict = poly_add(c_dict, poly_const(Fraction(-1, 2)))
    r_dict = poly_mul(poly_mul(diff_dict, diff_dict), p_dict)
    deg_r = poly_degree(r_dict)
    check(deg_r == 25 < 3 * (1 + 8), "degree of (C-1/2)^2 P at b=8,s=0,N=2")

    if aliased_log2_m is not None:
        bad_grid = ExactDyadicGrid(aliased_log2_m)
        vals = bad_grid.mul_vals(bad_grid.sub_half_sq(bad_grid.eval_c_jb(8, 0, 2)),
                                 bad_grid.eval_p_jb(8, 0, 2))
        bad_grid.integral(vals, deg_r, 1024, 9)
        return ""

    cyc_spec = cyclotomic_quotient_dft_spectrum(8, 0, 2, 6)
    check(cyc_spec == r_dict, "cyclotomic Q[z]/(z^32+1) vs Fourier dict mismatch")

    grid7 = ExactDyadicGrid(7)  # M = 128 > 25 + 30
    vals_r = grid7.mul_vals(grid7.sub_half_sq(grid7.eval_c_jb(8, 0, 2)),
                            grid7.eval_p_jb(8, 0, 2))
    grid_spec = {}
    for h_freq in range(-30, 31):
        coeff = grid7.lift_dft_coeff(vals_r, h_freq, deg_r, 4 * 4 * 4, 9)
        if coeff != 0:
            grid_spec[h_freq] = coeff
    check(grid_spec == r_dict, "F_p grid DFT vs Fourier dict mismatch")
    return f"dual_engine prime_bits={PRIME_P.bit_length()} three_way_modes={len(r_dict)} deg={deg_r}=ok"


# ---------------------------------------------------------------------------
# Multi-stage moments, spectral stabilization, and frequency spreading
# ---------------------------------------------------------------------------

def certify_multistage_and_spreading():
    # 1. Dual-method 2-stage separated product:
    # Stage 1: H_1 = 8, s_1 = 0, N_1 = 2, L_1 = 2 (support in [1, 16], D_1 = 16^2 = 256)
    # Stage 2: H_2 = 8, s_2 = 3, N_2 = 5, L_2 = 2 (H_2^s_2 = 512 > 10*(1 + 16) = 170)
    h1, s1, n1, l1 = 8, 0, 2, 2
    h2, s2, n2, l2 = 8, 3, 5, 2
    p1_f = build_p_j_fourier(h1, s1, n1)
    p2_f = build_p_j_fourier(h2, s2, n2)
    q2_f = poly_mul(p1_f, p2_f)

    check(poly_integral(p1_f) == 1 and poly_integral(p2_f) == 1 and poly_integral(q2_f) == 1, "mass 1")
    check(poly_l1_norm(p1_f) == (1 << l1) < (1 << n2) and poly_l1_norm(p2_f) == (1 << l2) < (1 << n2),
          "exact L1 norm 2^L_j")
    check(poly_l1_norm(q2_f) == (1 << (l1 + l2)), "2-stage L1 norm 2^(L1+L2)")

    # Exact support and stabilization checks:
    nz1 = [abs(f) for f in p1_f if f != 0]
    nz2 = [abs(f) for f in p2_f if f != 0]
    check(min(nz1) == h1 ** s1 and max(nz1) == 16 <= (2 * h1) ** n1, "P1 support")
    check(min(nz2) == h2 ** s2 == 512 and max(nz2) == 54000 < (2 * h2) ** n2, "P2 support")
    check(h2 ** s2 > 10 * (1 + max(nz1)), "separation condition")
    for h_freq in range(-(h2 ** s2) // 2, (h2 ** s2) // 2 + 1):
        check(q2_f.get(h_freq, Fraction(0, 1)) == p1_f.get(h_freq, Fraction(0, 1)),
              "Fourier stabilization failed")
    # Verify bottom-shell and top-place single-digit bounds >= 1/(2*H_j)
    # (at toy s_1 = 0 all bases share b^0 = 1 so q2_f[1] = 1/2 > 1/16; at s_2 = 3 >= 2 with
    # H_2^(s_2-1) = 64 > 16 = deg(P_1), equality q2_f[H_2^s_2] == 1/(2*H_2) holds):
    check(q2_f[h1 ** s1] == Fraction(1, 2) > Fraction(1, 2 * h1)
          and q2_f[h2 ** s2] == Fraction(1, 2 * h2),
          "bottom-shell mode 1/(2*H_j)")
    check(q2_f[(2 * h2 - 1) ** (n2 - 1)] == Fraction(1, 2 * h2),
          "top-place mode 1/(2*H_j)")

    # Method 2 grid verification:
    # M = 2^16 = 65536 handles P1, P2, Q2, all Stage 1 coupled moments, and Stage 2 b2 <= 12;
    # M = 2^18 = 262144 handles Stage 2 b2 in {13, 14, 15} (max degree 16 + 15^3 + 3*15^4 = 155266 < 262144).
    grid16 = ExactDyadicGrid(16)
    p1_g16 = grid16.eval_p_j(h1, s1, n1)
    p2_g16 = grid16.eval_p_j(h2, s2, n2)
    q2_g16 = grid16.mul_vals(p1_g16, p2_g16)
    q_denom_2stage = (h1 * (1 << l1)) * (h2 * (1 << l2)) * 16 * 16

    check(grid16.integral(p1_g16, 16, q_denom_2stage, 4) == 1, "grid P1 mass")
    check(grid16.integral(p2_g16, 54000, q_denom_2stage, 4) == 1, "grid P2 mass")
    check(grid16.integral(q2_g16, 54016, q_denom_2stage, 16) == 1, "grid Q2 mass")
    for probe_h in (0, 1, 8, 15, 16, 100, 256, 512, 4096):
        c_f = q2_f.get(probe_h, Fraction(0, 1))
        c_g = grid16.lift_dft_coeff(q2_g16, probe_h, 54016, q_denom_2stage, 16)
        check(c_f == c_g, "2-stage DFT mode mismatch")

    # Check ALL 8 bases at Stage 1 and ALL 8 bases at Stage 2 (both single-stage and coupled 2-stage)
    # by BOTH Method 1 and Method 2:
    for b1 in range(h1, 2 * h1):
        p1b_f = build_p_jb_fourier(b1, s1, n1)
        c1b_f = build_c_jb_fourier(b1, s1, n1)
        d1b_f = poly_add(c1b_f, poly_const(Fraction(-1, 2)))
        r1b_f = poly_mul(poly_mul(d1b_f, d1b_f), p1b_f)
        check(poly_integral(poly_mul(c1b_f, p1b_f)) == Fraction(1, 2), "stage1 single mean")
        check(poly_integral(r1b_f) == Fraction(1, 4 * l1), "stage1 single var")
        check(poly_integral(poly_mul(poly_mul(c1b_f, p1b_f), p2_f)) == Fraction(1, 2), "stage1 coupled mean")
        check(poly_integral(poly_mul(r1b_f, p2_f)) == Fraction(1, 4 * l1), "stage1 coupled var")

        p1b_g = grid16.eval_p_jb(b1, s1, n1)
        c1b_g = grid16.eval_c_jb(b1, s1, n1)
        mean1_g = grid16.integral(grid16.mul_vals(grid16.mul_vals(c1b_g, p1b_g), p2_g16),
                                  54032, q_denom_2stage, 16)
        var1_g = grid16.integral(grid16.mul_vals(grid16.mul_vals(grid16.sub_half_sq(c1b_g), p1b_g), p2_g16),
                                 54046, q_denom_2stage, 36)
        check(mean1_g == Fraction(1, 2) and var1_g == Fraction(1, 4 * l1), "grid stage1 coupled moments")

    grid18 = ExactDyadicGrid(18)
    p1_g18 = grid18.eval_p_j(h1, s1, n1)
    for b2 in range(h2, 2 * h2):
        p2b_f = build_p_jb_fourier(b2, s2, n2)
        c2b_f = build_c_jb_fourier(b2, s2, n2)
        d2b_f = poly_add(c2b_f, poly_const(Fraction(-1, 2)))
        r2b_f = poly_mul(poly_mul(d2b_f, d2b_f), p2b_f)
        check(poly_integral(poly_mul(c2b_f, p2b_f)) == Fraction(1, 2), "stage2 single mean")
        check(poly_integral(r2b_f) == Fraction(1, 4 * l2), "stage2 single var")
        check(poly_integral(poly_mul(p1_f, poly_mul(c2b_f, p2b_f))) == Fraction(1, 2), "stage2 coupled mean")
        check(poly_integral(poly_mul(p1_f, r2b_f)) == Fraction(1, 4 * l2), "stage2 coupled var")

        deg_m2 = 16 + (b2 ** 3) + 2 * (b2 ** 4)
        deg_v2 = 16 + (b2 ** 3) + 3 * (b2 ** 4)
        cur_grid, cur_p1 = (grid16, p1_g16) if deg_v2 < grid16.size_m else (grid18, p1_g18)
        p2b_g = cur_grid.eval_p_jb(b2, s2, n2)
        c2b_g = cur_grid.eval_c_jb(b2, s2, n2)
        mean2_g = cur_grid.integral(cur_grid.mul_vals(cur_p1, cur_grid.mul_vals(c2b_g, p2b_g)),
                                    deg_m2, q_denom_2stage, 16)
        var2_g = cur_grid.integral(cur_grid.mul_vals(cur_p1, cur_grid.mul_vals(cur_grid.sub_half_sq(c2b_g), p2b_g)),
                                   deg_v2, q_denom_2stage, 36)
        check(mean2_g == Fraction(1, 2) and var2_g == Fraction(1, 4 * l2), "grid stage2 coupled moments")

    # 2. Full D_k = (2 H_k)^{N_k} 3-stage sparse Fourier verification (sampling 3 bases per stage):
    stages3 = ((8, 2, 4), (8, 7, 9), (8, 14, 16))
    d_caps = []
    p_list = []
    for idx_j, (hj, sj, nj) in enumerate(stages3):
        check(hj >= 8 and (hj ** sj) > 10 * (1 + sum(d_caps)), "3-stage full D_k separation")
        d_caps.append((2 * hj) ** nj)
        p_list.append(build_p_j_fourier(hj, sj, nj))
    q1_3 = p_list[0]
    q2_3 = poly_mul(q1_3, p_list[1])
    q3_3 = poly_mul(q2_3, p_list[2])
    check(poly_integral(q3_3) == 1 and poly_l1_norm(q3_3) == 64, "3-stage mass and L1 norm")
    for hj, sj, nj in stages3:
        check(q3_3[hj ** sj] == Fraction(1, 2 * hj)
              and q3_3[(2 * hj - 1) ** (nj - 1)] == Fraction(1, 2 * hj),
              "3-stage exact 1/(2*H_j) edge modes")
    # Disjoint shells [H_j^{s_j}/2, 2 D_j] and convolution bound on every nonzero mode of Q_3:
    shells3 = [((hj ** sj) // 2, 2 * ((2 * hj) ** nj)) for hj, sj, nj in stages3]
    check(shells3[0][1] < shells3[1][0] and shells3[1][1] < shells3[2][0], "3-stage disjoint shells")
    sup_p = [poly_sup_nonzero(p_item) for p_item in p_list]
    for freq_h, coeff_val in q3_3.items():
        if freq_h == 0:
            continue
        abs_h = abs(freq_h)
        hits = [idx_j for idx_j, (lo_s, hi_s) in enumerate(shells3) if lo_s <= abs_h <= hi_s]
        check(len(hits) == 1, "nonzero Q_3 mode must fall in unique stage shell")
        top_j = hits[0]
        earlier_l1 = 1 << (2 * top_j)
        check(coeff_val <= earlier_l1 * sup_p[top_j], "convolution shell bound")
    for idx_j, (hj, sj, nj) in enumerate(stages3):
        other = poly_const(1)
        for k_idx, pk in enumerate(p_list):
            if k_idx != idx_j:
                other = poly_mul(other, pk)
        for bj in (hj, hj + 3, 2 * hj - 1):
            pjb = build_p_jb_fourier(bj, sj, nj)
            cjb = build_c_jb_fourier(bj, sj, nj)
            djb = poly_add(cjb, poly_const(Fraction(-1, 2)))
            rjb = poly_mul(poly_mul(djb, djb), pjb)
            check(poly_integral(poly_mul(rjb, other)) == Fraction(1, 8), "3-stage tilted variance")

    # 3. Exhaustive frequency-spreading audit on H = 8, s = 1, N = 5
    # (L = 4: 8 * 81 = 648 digit vectors visited, 8 zero vectors skipped, 640 nonzero placements tested):
    h_sp, s_sp, n_sp = 8, 1, 5
    per_hi_bases = {}
    nonzero_placements = 0
    saw_plus = False
    saw_minus = False
    for b_sp in range(h_sp, 2 * h_sp):
        for eps_vec in product((-1, 0, 1), repeat=n_sp - s_sp):
            if all(e == 0 for e in eps_vec):
                continue
            nonzero_placements += 1
            freq_h = sum(e * (b_sp ** (s_sp + off)) for off, e in enumerate(eps_vec))
            top_off = max(off for off, e in enumerate(eps_vec) if e != 0)
            top_i = s_sp + top_off
            top_sign = eps_vec[top_off]
            if top_sign == 1:
                saw_plus = True
            else:
                saw_minus = True
            bi = b_sp ** top_i
            exact_tail = (bi - (b_sp ** s_sp)) // (b_sp - 1)
            check(abs(abs(freq_h) - bi) <= exact_tail < Fraction(bi, b_sp - 1) <= Fraction(bi, h_sp - 1),
                  "frequency spreading tail inequality")
            per_hi_bases.setdefault((freq_h, top_i), set()).add(b_sp)
    check(nonzero_placements == 640 and saw_plus and saw_minus, "640 nonzero placements and both top signs tested")
    max_bases_per_hi = max(len(bs) for bs in per_hi_bases.values())
    max_bases_i_ge_3 = max(len(bs) for (_, top_i), bs in per_hi_bases.items() if top_i >= 3)
    max_bases_i_eq_s = max(len(bs) for (_, top_i), bs in per_hi_bases.items() if top_i == s_sp)
    # Sharpness witness: 8^2 + 8 = 72 = 9^2 - 9 at i = 2!
    check(max_bases_per_hi == 2 and per_hi_bases[(72, 2)] == {8, 9}, "sharp 2-base collision at h=72,i=2")
    check(max_bases_i_eq_s == 1 and max_bases_i_ge_3 == 1, "at most 1 base for i=s and i>=3")
    p_sp = build_p_j_fourier(h_sp, s_sp, n_sp)
    sup_sp = poly_sup_nonzero(p_sp)
    check(sup_sp == Fraction(1, 16) and sup_sp <= Fraction(n_sp - s_sp, h_sp) < Fraction(n_sp, h_sp),
          "sup |P_hat(h)| <= L/H < N/H")

    return (f"multistage_spreading dual_2stage_modes={len(q2_f)} three_stage_modes={len(q3_3)} "
            f"placements={nonzero_placements} max_bases_per_hi={max_bases_per_hi}(h=72:{sorted(per_hi_bases[(72, 2)])}) "
            f"sup_P={sup_sp}")


# ---------------------------------------------------------------------------
# All 5 mandatory decisive controls (verified by BOTH Method 1 and Method 2)
# ---------------------------------------------------------------------------

def certify_control_1_unaveraged_base(claim_unaveraged_decays=False):
    # H = 8, s = 1, N = 4, L = 3: max degree 15 + 225 + 3375 = 3615 < 8192 = 2^13.
    # Method 1 scans full dictionary spectra; Method 2 checks unit mass and lifts extremizer modes.
    h_val, s_idx, n_idx = 8, 1, 4
    grid13 = ExactDyadicGrid(13)
    q_denom = h_val * (1 << (n_idx - s_idx))
    for base_b in range(h_val, 2 * h_val):
        pb_f = build_p_jb_fourier(base_b, s_idx, n_idx)
        sup_b = poly_sup_nonzero(pb_f)
        pb_g = grid13.eval_p_jb(base_b, s_idx, n_idx)
        mass_b_g = grid13.integral(pb_g, 3615, q_denom, 8)
        mode_b1 = grid13.lift_dft_coeff(pb_g, base_b ** s_idx, 3615, q_denom, 8)
        check(mass_b_g == 1 and sup_b == Fraction(1, 2) and mode_b1 == Fraction(1, 2), "unaveraged sup == 1/2")
    p_avg_f = build_p_j_fourier(h_val, s_idx, n_idx)
    p_avg_g = grid13.eval_p_j(h_val, s_idx, n_idx)
    sup_avg = poly_sup_nonzero(p_avg_f)
    mass_avg_g = grid13.integral(p_avg_g, 3615, q_denom, 8)
    mode_72_g = grid13.lift_dft_coeff(p_avg_g, 72, 3615, q_denom, 8)
    check(mass_avg_g == 1 and sup_avg == Fraction(1, 16) and mode_72_g == Fraction(1, 16),
          "averaged sup == 1/(2H) == 1/16")
    if claim_unaveraged_decays:
        check(poly_sup_nonzero(build_p_jb_fourier(8, s_idx, n_idx)) < Fraction(1, 2),
              "unaveraged base loses 1/H decay")
    return f"ctrl1_unaveraged single_sup=1/2 averaged_sup={sup_avg}"


def certify_control_2_insufficient_separation(claim_unseparated_valid=False):
    # Stage 1: H_1 = 8, s_1 = 1, N_1 = 3, L_1 = 2 (support [8, 240])
    # Under-separated Stage 2: H_2 = 9, s_2 = 1, N_2 = 3, L_2 = 2 (H_2^{s_2} = 9 <= 240)
    # Compute BOTH MSE about 1/2 and true centered variance around the perturbed renormalized mean,
    # checking all masses and raw/centered moments by BOTH Method 1 and Method 2!
    p1_f = build_p_j_fourier(8, 1, 3)
    p2_bad_f = build_p_j_fourier(9, 1, 3)
    prod_bad_f = poly_mul(p1_f, p2_bad_f)
    mass_bad_f = poly_integral(prod_bad_f)

    p1_9_f = build_p_jb_fourier(9, 1, 3)
    c1_9_f = build_c_jb_fourier(9, 1, 3)
    d1_9_f = poly_add(c1_9_f, poly_const(Fraction(-1, 2)))
    r1_9_f = poly_mul(poly_mul(d1_9_f, d1_9_f), p1_9_f)
    mass_9_f = poly_integral(poly_mul(p1_9_f, p2_bad_f))
    mean_unnorm_f = poly_integral(poly_mul(poly_mul(c1_9_f, p1_9_f), p2_bad_f))
    mse_unnorm_f = poly_integral(poly_mul(r1_9_f, p2_bad_f))
    mean_norm_f = Fraction(mean_unnorm_f, mass_9_f)
    mse_norm_f = Fraction(mse_unnorm_f, mass_9_f)
    var_norm_f = mse_norm_f - (mean_norm_f - Fraction(1, 2)) ** 2

    # Method 2 grid check on M = 2^11 = 2048 > 3*(9 + 81) + (17 + 289) = 576:
    grid11 = ExactDyadicGrid(11)
    q_denom = 8 * 9 * 4 * 4 * 16
    p1_g = grid11.eval_p_j(8, 1, 3)
    p2_bad_g = grid11.eval_p_j(9, 1, 3)
    mass_bad_g = grid11.integral(grid11.mul_vals(p1_g, p2_bad_g), 546, q_denom, 16)
    p1_9_g = grid11.eval_p_jb(9, 1, 3)
    c1_9_g = grid11.eval_c_jb(9, 1, 3)
    mass_9_g = grid11.integral(grid11.mul_vals(p1_9_g, p2_bad_g), 396, q_denom, 16)
    mean_unnorm_g = grid11.integral(
        grid11.mul_vals(grid11.mul_vals(c1_9_g, p1_9_g), p2_bad_g),
        486,
        q_denom,
        16,
    )
    mse_unnorm_g = grid11.integral(
        grid11.mul_vals(grid11.mul_vals(grid11.sub_half_sq(c1_9_g), p1_9_g), p2_bad_g),
        576,
        q_denom,
        36,
    )
    mean_norm_g = Fraction(mean_unnorm_g, mass_9_g)
    mse_norm_g = Fraction(mse_unnorm_g, mass_9_g)
    var_norm_g = mse_norm_g - (mean_norm_g - Fraction(1, 2)) ** 2
    mode9_prod_g = grid11.lift_dft_coeff(grid11.mul_vals(p1_g, p2_bad_g), 9, 546, q_denom, 16)

    check(mass_bad_f == mass_bad_g == Fraction(55, 48) > 1, "under-separated averaged mass == 55/48")
    check(mass_9_f == mass_9_g == Fraction(83, 72) != mass_bad_f, "under-separated b=9 tilt mass == 83/72")
    check(mean_norm_f == mean_norm_g == Fraction(45, 83) != Fraction(1, 2), "under-separated norm mean == 45/83")
    check(mse_unnorm_f == mse_unnorm_g == Fraction(9, 64) != Fraction(1, 8), "under-separated unnorm mse == 9/64")
    check(mse_norm_f == mse_norm_g == Fraction(81, 664) != Fraction(1, 8), "under-separated norm mse == 81/664")
    check(var_norm_f == var_norm_g == Fraction(6625, 55112) != Fraction(1, 8),
          "under-separated centered variance == 6625/55112")
    check(mode9_prod_g == prod_bad_f[9] and prod_bad_f[9] > p1_f[9], "stabilization broken at h=9")
    if claim_unseparated_valid:
        check(mass_bad_f == 1 and mse_unnorm_f == Fraction(1, 8),
              "insufficient separation perturbs mass and moment")
    return (f"ctrl2_undersep mass={mass_bad_f}!=1 tilt9_mass={mass_9_f} mean_norm={mean_norm_f} "
            f"mse_unnorm={mse_unnorm_f} mse_norm={mse_norm_f} var_norm={var_norm_f}")


def certify_control_3_small_bases(claim_small_base_ok=None):
    # Audit every base b in 2..8 at s = 1, N = 3 (L = 2) by BOTH Method 1 and Method 2 + digit map [-3..3]^2,
    # distinguishing fixed-center MSE about 1/2 from true centered variance around mean_f:
    s_idx, n_idx, l_len = 1, 3, 2
    grid10 = ExactDyadicGrid(10)  # max degree at b = 8 is 3*(8 + 64) = 216, L^2 degree 432 < 1024
    q_denom = 1 << 14

    results = {}
    for base_b in range(2, 9):
        digit_freqs = {d0 * (base_b ** 1) + d1 * (base_b ** 2)
                       for d0, d1 in product(range(-3, 4), repeat=2)}
        pb_f = build_p_jb_fourier(base_b, s_idx, n_idx)
        cb_f = build_c_jb_fourier(base_b, s_idx, n_idx)
        db_f = poly_add(cb_f, poly_const(Fraction(-1, 2)))
        rb_f = poly_mul(poly_mul(db_f, db_f), pb_f)

        mass_f = poly_integral(pb_f)
        mean_f = poly_integral(poly_mul(cb_f, pb_f))
        mse_f = poly_integral(rb_f)
        var_f = mse_f - (mean_f - Fraction(1, 2)) ** 2
        l2_r_f = poly_l2_sq(rb_f)

        pb_g = grid10.eval_p_jb(base_b, s_idx, n_idx)
        cb_g = grid10.eval_c_jb(base_b, s_idx, n_idx)
        rb_g = grid10.mul_vals(grid10.sub_half_sq(cb_g), pb_g)
        mean_g = grid10.integral(grid10.mul_vals(cb_g, pb_g), 160, q_denom, 4)
        mse_g = grid10.integral(rb_g, 240, q_denom, 9)
        var_g = mse_g - (mean_g - Fraction(1, 2)) ** 2
        check(grid10.integral(pb_g, 80, q_denom, 4) == mass_f, "grid small-base mass")
        check(mean_g == mean_f and mse_g == mse_f and var_g == var_f, "grid small-base mean/mse/var")
        check(grid10.integral(grid10.mul_vals(rb_g, rb_g), 480, q_denom, 81) == l2_r_f, "grid small-base L2")

        results[base_b] = (len(digit_freqs), len(rb_f), mass_f, mean_f, mse_f, var_f, l2_r_f)

    # Exact threshold classifications:
    # b = 2: mean perturbed (5/8 != 1/2), MSE about 1/2 is 3/16 != 1/8, AND true variance is 11/64 != 1/8!
    check(results[2][2] == 1 and results[2][3] == Fraction(5, 8) != Fraction(1, 2)
          and results[2][4] == Fraction(3, 16) != Fraction(1, 8)
          and results[2][5] == Fraction(11, 64) != Fraction(1, 8), "b=2 mean, mse, and var perturbed")
    # b = 3: mean == 1/2, so MSE about 1/2 equals true centered variance 5/32 = 1/(4L) + (L-1)/(8L^2) != 1/8!
    expected_b3_var = Fraction(1, 4 * l_len) + Fraction(l_len - 1, 8 * l_len * l_len)
    check(results[3][2] == 1 and results[3][3] == Fraction(1, 2)
          and results[3][4] == results[3][5] == expected_b3_var == Fraction(5, 32) != Fraction(1, 8),
          "b=3 tilted variance perturbation 5/32")
    # b in {4, 5, 6}: zero-isolation holds (mean == 1/2, mse == var == 1/8),
    # but [-3..3]^2 injectivity (< 49) and mode count (< 33) fail!
    clean_modes, clean_l2 = results[7][1], results[7][6]
    check(results[7][:6] == (49, 33, Fraction(1, 1), Fraction(1, 2), Fraction(1, 8), Fraction(1, 8)),
          "b=7 full uniqueness")
    check(results[8] == results[7], "b=8 matches collision-free b=7")
    for base_b in (4, 5, 6):
        check(results[base_b][0] < 49 and results[base_b][1] < clean_modes
              and results[base_b][3] == Fraction(1, 2)
              and results[base_b][4] == results[base_b][5] == Fraction(1, 8)
              and results[base_b][6] > clean_l2,
              "b in {4,5,6} nonzero mode collision")

    if claim_small_base_ok == 3:
        check(results[3][5] == Fraction(1, 8), "b<=6 collision breaks magnitude-3 analysis")
    if claim_small_base_ok == 6:
        check(results[6][0] == 49 and results[6][1] == clean_modes,
              "b<=6 collision breaks magnitude-3 analysis")

    return (f"ctrl3_small_bases b2:(mean={results[2][3]},mse={results[2][4]},var={results[2][5]}) "
            f"b3:(mean=1/2,var={results[3][5]}!=1/8) "
            f"b4..6_modes={[results[b][1] for b in (4, 5, 6)]}<33 b7_8:(freqs=49/49,modes=33,var=1/8)")


def certify_control_4_tilted_vs_averaged(claim_fixed_base_works_under_average=False):
    # H = 8, s = 1, N = 3, L = 2: compare fixed C_{1,8} under P_{1,8} dx vs under averaged P_1 dx
    # by BOTH Method 1 and Method 2 (including mismatched bases 10..15 and termwise-opened shell sum):
    h_val, s_idx, n_idx, l_len = 8, 1, 3, 2
    c8_f = build_c_jb_fourier(8, s_idx, n_idx)
    d8_f = poly_add(c8_f, poly_const(Fraction(-1, 2)))
    d8_sq_f = poly_mul(d8_f, d8_f)
    p8_f = build_p_jb_fourier(8, s_idx, n_idx)
    p_avg_f = build_p_j_fourier(h_val, s_idx, n_idx)

    mean_tilted_f = poly_integral(poly_mul(c8_f, p8_f))
    mse_tilted_f = poly_integral(poly_mul(d8_sq_f, p8_f))
    mean_avg_f = poly_integral(poly_mul(c8_f, p_avg_f))
    mse_avg_f = poly_integral(poly_mul(d8_sq_f, p_avg_f))

    # Method 2 grid check on M = 2^10 = 1024 > 3*(15 + 225) = 720:
    grid10 = ExactDyadicGrid(10)
    q_denom = h_val * (1 << (l_len + 6))
    c8_g = grid10.eval_c_jb(8, s_idx, n_idx)
    d8_sq_g = grid10.sub_half_sq(c8_g)
    p8_g = grid10.eval_p_jb(8, s_idx, n_idx)
    p_avg_g = grid10.eval_p_j(h_val, s_idx, n_idx)

    check(grid10.integral(grid10.mul_vals(c8_g, p8_g), 144, q_denom, 4) == mean_tilted_f == Fraction(1, 2),
          "tilted mean 1/2")
    check(grid10.integral(grid10.mul_vals(d8_sq_g, p8_g), 216, q_denom, 9) == mse_tilted_f == Fraction(1, 8),
          "tilted mse 1/8")
    check(grid10.integral(grid10.mul_vals(c8_g, p_avg_g), 312, q_denom, 4) == mean_avg_f == Fraction(1, 16),
          "averaged fixed-base mean 1/(2H)")
    check(grid10.integral(grid10.mul_vals(d8_sq_g, p_avg_g), 384, q_denom, 9) == mse_avg_f == Fraction(59, 128),
          "averaged fixed-base mse 59/128")

    # Cross-base coupling check: b = 9 couples to (C_{1,8}-1/2)^2 at h = +-72 (8^2+8 = 9^2-9),
    # giving mse 9/16 != 1/2, while b in 10..15 have zero coupling (mean 0, mse 1/2):
    p9_f = build_p_jb_fourier(9, s_idx, n_idx)
    p9_g = grid10.eval_p_jb(9, s_idx, n_idx)
    mean_9_g = grid10.integral(grid10.mul_vals(c8_g, p9_g), 162, q_denom, 4)
    mse_9_f = poly_integral(poly_mul(d8_sq_f, p9_f))
    mse_9_g = grid10.integral(grid10.mul_vals(d8_sq_g, p9_g), 234, q_denom, 9)
    check(poly_integral(poly_mul(c8_f, p9_f)) == mean_9_g == 0 and mse_9_f == mse_9_g == Fraction(9, 16),
          "cross-base h=72 coupling at b=9")
    for other_b in range(10, 16):
        pb_f = build_p_jb_fourier(other_b, s_idx, n_idx)
        pb_g = grid10.eval_p_jb(other_b, s_idx, n_idx)
        deg_pb = other_b + (other_b ** 2)
        check(poly_integral(poly_mul(c8_f, pb_f))
              == grid10.integral(grid10.mul_vals(c8_g, pb_g), 72 + deg_pb, q_denom, 4) == 0,
              "uncoupled mismatched base mean")
        check(poly_integral(poly_mul(d8_sq_f, pb_f))
              == grid10.integral(grid10.mul_vals(d8_sq_g, pb_g), 144 + deg_pb, q_denom, 9) == Fraction(1, 2),
              "uncoupled mismatched base mse")

    # Termwise-opened shell average bypasses cross-base coupling and equals 1/(4L) = 1/8 in BOTH methods:
    shell_opened_f = Fraction(0, 1)
    shell_opened_g = Fraction(0, 1)
    for b_val in range(8, 16):
        cb_f = build_c_jb_fourier(b_val, s_idx, n_idx)
        db_f = poly_add(cb_f, poly_const(Fraction(-1, 2)))
        pb_f = build_p_jb_fourier(b_val, s_idx, n_idx)
        shell_opened_f += poly_integral(poly_mul(poly_mul(db_f, db_f), pb_f))

        cb_g = grid10.eval_c_jb(b_val, s_idx, n_idx)
        pb_g = grid10.eval_p_jb(b_val, s_idx, n_idx)
        deg_rb = 3 * (b_val + (b_val ** 2))
        shell_opened_g += grid10.integral(grid10.mul_vals(grid10.sub_half_sq(cb_g), pb_g), deg_rb, q_denom, 9)
    shell_opened_f = Fraction(shell_opened_f, h_val)
    shell_opened_g = Fraction(shell_opened_g, h_val)
    check(shell_opened_f == shell_opened_g == Fraction(1, 8) < mse_avg_f, "termwise-opened shell bound 1/8")

    # Pointwise check of F_1 = (1/2 - max_b c_b)_+^2 <= (c_b - 1/2)^2 at x = 0, x = 1/2,
    # and on a sub-threshold vector where max_b c_b < 1/2 (so F_1 > 0 strictly):
    c_at_zero = [Fraction(1, 1) for _ in range(8, 16)]
    c_at_half = [Fraction((-1) ** (b_val ** 1) + (-1) ** (b_val ** 2), 2) for b_val in range(8, 16)]
    c_sub_thresh = [Fraction(-1, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 4)]
    for c_vec in (c_at_zero, c_at_half, c_sub_thresh):
        f_pen = max(Fraction(0, 1), Fraction(1, 2) - max(c_vec)) ** 2
        for c_item in c_vec:
            check(f_pen <= (c_item - Fraction(1, 2)) ** 2, "pointwise penalty dominance")
    check(max(Fraction(0, 1), Fraction(1, 2) - max(c_sub_thresh)) ** 2 == Fraction(1, 16) > 0,
          "strictly positive sub-threshold penalty branch tested")

    if claim_fixed_base_works_under_average:
        check(mse_avg_f == Fraction(1, 4 * l_len), "fixed base fails under averaged P_j")

    return (f"ctrl4_tilt_vs_avg tilted:(mean={mean_tilted_f},mse={mse_tilted_f}) "
            f"b9_coupled_mse={mse_9_f} avg_fixed:(mean={mean_avg_f},mse={mse_avg_f}) opened_shell={shell_opened_f}")


def certify_control_5_cross_stage_dependence(claim_stages_independent=False):
    # Separated stages: Stage 1 (H_1=8, s_1=0, N_1=2, max freq 16), Stage 2 (H_2=14, s_2=2, N_2=4,
    # H_2^{s_2} = 196 > 170 = 10*(1 + 16), max freq 27^2 + 27^3 = 20412).
    # Although E[P_1 P_2] = 1 = E[P_1] E[P_2], P_1 and P_2 are NOT independent under Lebesgue measure:
    # at power m = 13 (13 * 16 = 208 >= 196), Cov(P_1^13, P_2) > 0 strictly in BOTH methods!
    p1_f = build_p_j_fourier(8, 0, 2)
    p2_f = build_p_j_fourier(14, 2, 4)
    check(14 ** 2 > 10 * (1 + poly_degree(p1_f)), "control 5 separation")
    e_p1_f = poly_integral(p1_f)
    e_p2_f = poly_integral(p2_f)
    e_prod_f = poly_integral(poly_mul(p1_f, p2_f))
    check(e_p1_f == 1 and e_p2_f == 1 and e_prod_f == 1, "degree-1 factorization under gap")

    p1_pow13_f = poly_pow(p1_f, 13)
    e_p1_13_f = poly_integral(p1_pow13_f)
    e_joint_f = poly_integral(poly_mul(p1_pow13_f, p2_f))
    cov_13_f = e_joint_f - e_p1_13_f * e_p2_f

    # Method 2 grid check on M = 2^15 = 32768 > 208 + 20412 = 20620 (using 147-bit Pierpoint prime):
    grid15 = ExactDyadicGrid(15, use_big_prime=True)
    q_denom = (8 ** 13) * (4 ** 13) * 14 * 4
    l1_cap = (4 ** 13) * 4
    p1_g = grid15.eval_p_j(8, 0, 2)
    p2_g = grid15.eval_p_j(14, 2, 4)
    e_p1_g = grid15.integral(p1_g, 16, q_denom, l1_cap)
    e_p2_g = grid15.integral(p2_g, 20412, q_denom, l1_cap)
    e_prod_g = grid15.integral(grid15.mul_vals(p1_g, p2_g), 20428, q_denom, l1_cap)
    p1_13_g = grid15.pow_vals(p1_g, 13)
    e_p1_13_g = grid15.integral(p1_13_g, 208, q_denom, l1_cap)
    e_joint_g = grid15.integral(grid15.mul_vals(p1_13_g, p2_g), 20620, q_denom, l1_cap)
    cov_13_g = e_joint_g - e_p1_13_g * e_p2_g
    check(e_p1_g == 1 and e_p2_g == 1 and e_prod_g == 1, "grid degree-1 factorization under gap")
    check(e_p1_13_g == e_p1_13_f and e_joint_g == e_joint_f and cov_13_g == cov_13_f > 0,
          "positive higher-moment covariance across separated stages")

    if claim_stages_independent:
        check(cov_13_f == 0, "separated stages are not independent random variables")

    return f"ctrl5_nonindep E[P1*P2]=1 Cov(P1^13,P2)>0(num_bits={cov_13_f.numerator.bit_length()})"


def build_transcript():
    rejection_log = []
    ast_lines = check_self_ast(rejection_log)
    lines = [
        "Phase 94 A3 boundary certificate",
        certify_parameters_and_entropy(),
        certify_window_and_tail_scope(),
        certify_dual_method_engine(),
        certify_multistage_and_spreading(),
        certify_control_1_unaveraged_base(),
        certify_control_2_insufficient_separation(),
        certify_control_3_small_bases(),
        certify_control_4_tilted_vs_averaged(),
        certify_control_5_cross_stage_dependence(),
    ]

    # Live negative-control / corruption rejections (4 AST + 9 mathematical + 1 CLI = 14 total):
    reject(rejection_log, "false rate inequality", certify_parameters_and_entropy, True)
    reject(rejection_log, "interior of (c1*T_j, C2*T_j) misses shell S_j", certify_window_and_tail_scope, True)
    reject(rejection_log, "aliasing grid too small", certify_dual_method_engine, 4)
    reject(rejection_log, "unaveraged base loses 1/H decay", certify_control_1_unaveraged_base, True)
    reject(rejection_log, "insufficient separation perturbs mass and moment",
           certify_control_2_insufficient_separation, True)
    reject(rejection_log, "b<=6 collision breaks magnitude-3 analysis", certify_control_3_small_bases, 3)
    reject(rejection_log, "b<=6 collision breaks magnitude-3 analysis", certify_control_3_small_bases, 6)
    reject(rejection_log, "fixed base fails under averaged P_j", certify_control_4_tilted_vs_averaged, True)
    reject(rejection_log, "separated stages are not independent random variables",
           certify_control_5_cross_stage_dependence, True)
    reject(rejection_log, "unexpected CLI arguments", validate_cli_args, ["extra"])
    check(len(rejection_log) == 14, "expected 14 live corruption rejections")

    digest16 = sha256(SELF.read_bytes()).hexdigest()[:16]
    lines.append(f"self_audit ast_lines={ast_lines} zero_float_div=ok zero_assert=ok "
                 f"corruptions_rejected={len(rejection_log)} verify_sha256_16={digest16}")
    return ("\n".join(lines) + "\n").encode("ascii")


def validate_cli_args(argv):
    if len(argv) == 0:
        return None
    if len(argv) == 2 and argv[0] == "--check":
        return Path(argv[1])
    raise ValueError("unexpected CLI arguments")


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    check_path = validate_cli_args(args)
    output = build_transcript()
    if check_path is not None:
        check(check_path.read_bytes() == output, "transcript mismatch")
    sys.stdout.buffer.write(output)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
