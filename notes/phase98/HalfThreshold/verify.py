"""Exact zero-float verifier for Phase 98 Package D (strict > 1/2 star discrepancy).

Verifies:
1. D1 quantitative steering inequalities (irrationality constant C, triangular tent
   Fourier tail, and van der Corput / Cauchy differencing recursion for d = 2, 4).
2. D2 strict > 1/2 star discrepancy for real quadratic irrationals (N >= 3):
   - All 18 one-sided finite examples on sqrt(2), sqrt(3), and -sqrt(3)/2.
   - Short horizons N = 3, 4 and general quadratic irrationals (non-monic sqrt(2)/2,
     -sqrt(2)/2, nonzero-trace phi, bar(phi), and (1 - sqrt(3))/2).
   - Direct orbit floor and full N-point outward-bracketed star discrepancy D_N*
     WITHOUT relying on the trace expansion, plus independent trace-identity cross-checks.
3. Direct comparison with the D0 multi-frequency norm-+1 trace construction on all 6
   reference equations/horizons (both roots, 12 orbits total).
4. GF-697 §4 stateless permutation schedule check on the D2 singleton list for sqrt(2).
5. Exact N = 100 height-capped (b <= 2^N) GF-708 surrogate checks on sqrt(2) and phi,
   contrasting true D_100 and D_100* against the uncapped > 1/2 construction.
6. Six deliberate fail-closed negative controls (wrong sign, insufficient k, missing A
   factor, wrong interval side, untuned q = 1, and horizon N = 2).

Uses stdlib exact integer and rational arithmetic only (zero floating-point operations).
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, isqrt
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        require(exc.args == (reason,), f"wrong rejection: expected {reason!r}, got {exc.args!r}")
        return
    raise ValueError(f"accepted corruption: {reason}")


def ceil_div(num, den):
    require(den > 0, "ceil_div_den")
    return -((-num) // den)


def ceil_frac(z):
    return ceil_div(z.numerator, z.denominator)


def is_square(n):
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


@dataclass(frozen=True)
class QuadIrrational:
    """Real quadratic irrational x = (-B + s * sqrt(Delta)) / (2 * A).

    Satisfies A * x^2 + B * x + C = 0 with A >= 1, Delta = B^2 - 4*A*C > 0 non-square,
    conjugate x_bar = (-B - s * sqrt(Delta)) / (2 * A), so sign(x - x_bar) = s in {+1, -1}.
    Note: A * x satisfies (A*x)^2 + B*(A*x) + A*C = 0, so A * x is an algebraic integer.
    Also carries a fixed norm-+1 unit trace T1 = u + u^{-1} >= 3 in O_K^x.
    For special cases where A_int < A already makes A_int * x an algebraic integer
    (e.g. x = +-sqrt(D)/A_int, where A_int * x = +-sqrt(D) solves Y^2 - D = 0),
    `scale_A` records the positive integer clearing denominator into O_K.
    """

    label: str
    A_poly: int
    B_poly: int
    C_poly: int
    s: int
    T1: int
    scale_A: int

    @property
    def delta(self):
        return self.B_poly * self.B_poly - 4 * self.A_poly * self.C_poly

    def validate(self):
        require(self.A_poly >= 1, "poly_A")
        require(self.s in (1, -1), "poly_s")
        require(self.T1 >= 3, "unit_T1")
        require(self.scale_A >= 1, "scale_A")
        d = self.delta
        require(d > 0 and not is_square(d), "delta_nonsquare")
        # Check that scale_A * x is an algebraic integer:
        # its trace is -scale_A * B_poly / A_poly and norm is scale_A^2 * C_poly / A_poly.
        require((self.scale_A * self.B_poly) % self.A_poly == 0, "alg_int_trace")
        require((self.scale_A * self.scale_A * self.C_poly) % self.A_poly == 0, "alg_int_norm")
        # Check T1^2 - 4 is a positive integer multiple of the squarefree core of delta
        # (equivalently (T1^2 - 4) * delta is a nonzero square).
        require(is_square((self.T1 * self.T1 - 4) * d), "unit_field_match")


def quad_mul_int(x: QuadIrrational, m: int):
    """Exact representation (P, sigma, D0, Q) of m * x = (P + sigma * sqrt(D0)) / Q.

    For m != 0: Q = 2 * A_poly > 0, P = -m * B_poly, sigma = s * sign(m), D0 = m^2 * delta.
    """
    require(m != 0, "zero_multiplier")
    Q = 2 * x.A_poly
    P = -m * x.B_poly
    sigma = x.s if m > 0 else -x.s
    D0 = m * m * x.delta
    return P, sigma, D0, Q


def quad_floor_from_rep(P, sigma, D0, Q):
    """Exact integer floor of (P + sigma * sqrt(D0)) / Q for non-square D0 > 0, Q >= 1."""
    S = isqrt(D0)
    require(S * S < D0, "radicand_square")
    num = (P + S) if sigma == 1 else (P - S - 1)
    return num // Q


def quad_frac_lt_inv(P, sigma, D0, Q, W):
    """Exact test of 0 < {(P + sigma * sqrt(D0)) / Q} < 1 / W (W >= 1 integer)."""
    require(W >= 1, "width_pos")
    k = quad_floor_from_rep(P, sigma, D0, Q)
    # beta - k < 1 / W  <=>  sigma * W * sqrt(D0) < Q * (W * k + 1) - W * P = R
    R = Q * (W * k + 1) - W * P
    if sigma == 1:
        return R > 0 and W * W * D0 < R * R
    return R >= 0 or W * W * D0 > R * R


def quad_frac_gt_one_minus_inv(P, sigma, D0, Q, W):
    """Exact test of 1 - 1 / W < {(P + sigma * sqrt(D0)) / Q} < 1 (W >= 1 integer)."""
    require(W >= 1, "width_pos")
    k = quad_floor_from_rep(P, sigma, D0, Q)
    # beta - k > 1 - 1 / W  <=>  sigma * W * sqrt(D0) > Q * (W * (k + 1) - 1) - W * P = Rp
    Rp = Q * (W * (k + 1) - 1) - W * P
    if sigma == 1:
        return Rp <= 0 or W * W * D0 > Rp * Rp
    return Rp < 0 and W * W * D0 < Rp * Rp


def quad_frac_interval(P, sigma, D0, Q, prec_bits=64):
    """Certified outward Fraction bracket [lo, hi] subset [0, 1] for {(P + sigma*sqrt(D0))/Q}.

    Width hi - lo <= 1 / 2^prec_bits. Uses integer square root only.
    """
    k = quad_floor_from_rep(P, sigma, D0, Q)
    scale = 1 << prec_bits
    # Multiply (beta - k) by scale:
    # scale * (beta - k) = (scale * (P - Q * k) + sigma * sqrt(scale^2 * D0)) / Q
    D_scaled = (scale * scale) * D0
    S = isqrt(D_scaled)
    require(S * S < D_scaled, "scaled_radicand_square")
    shift = scale * (P - Q * k)
    if sigma == 1:
        lo_num = (shift + S) // Q
        hi_num = ceil_div(shift + S + 1, Q)
    else:
        lo_num = (shift - S - 1) // Q
        hi_num = ceil_div(shift - S, Q)
    lo = F(max(0, lo_num), scale)
    hi = F(min(scale, hi_num), scale)
    require(F(0) <= lo <= hi <= F(1), "interval_bounds")
    require(hi - lo <= F(2, scale), "interval_width")
    return lo, hi


def star_discrepancy_brackets(intervals):
    """Certified [D*_lo, D*_hi] for star discrepancy from outward sample brackets [L_i, U_i]."""
    N = len(intervals)
    require(N >= 1, "empty_orbit")
    lows = sorted(iv[0] for iv in intervals)
    highs = sorted(iv[1] for iv in intervals)
    d_lo = F(0)
    d_hi = F(0)
    for idx in range(N):
        k = idx + 1
        lo_k = max(F(k, N) - highs[idx], lows[idx] - F(k - 1, N))
        hi_k = max(F(k, N) - lows[idx], highs[idx] - F(k - 1, N))
        if lo_k > d_lo:
            d_lo = lo_k
        if hi_k > d_hi:
            d_hi = hi_k
    require(d_lo <= d_hi, "star_bracket_order")
    return d_lo, d_hi


def extreme_discrepancy_brackets(intervals):
    """Certified [D_lo, D_hi] for extreme discrepancy from outward sample brackets [L_i, U_i]."""
    N = len(intervals)
    require(N >= 1, "empty_orbit")
    lows = sorted(iv[0] for iv in intervals)
    highs = sorted(iv[1] for iv in intervals)
    plus_lo = max(F(idx + 1, N) - highs[idx] for idx in range(N))
    plus_hi = max(F(idx + 1, N) - lows[idx] for idx in range(N))
    minus_lo = max(lows[idx] - F(idx, N) for idx in range(N))
    minus_hi = max(highs[idx] - F(idx, N) for idx in range(N))
    d_lo = plus_lo + minus_lo
    d_hi = plus_hi + minus_hi
    require(d_lo <= d_hi, "extreme_bracket_order")
    return d_lo, d_hi


def lucas_trace_sequence_until(T1, min_value):
    """Iterate T_0 = 2, T_1 = T1, T_{k+1} = T1 * T_k - T_{k-1} until T_k >= min_value."""
    require(T1 >= 3, "T1_ge_3")
    old, cur, k = 2, T1, 1
    while cur < min_value:
        old, cur = cur, T1 * cur - old
        k += 1
    return k, cur


def lucas_trace_at(T1, k):
    """Compute T_k exactly for k >= 0."""
    require(k >= 0, "k_nonneg")
    if k == 0:
        return 2
    old, cur = 2, T1
    for _ in range(1, k):
        old, cur = cur, T1 * cur - old
    return cur


# ---------------------------------------------------------------------------
# Section 1: D1 quantitative steering inequalities (exact rational/integer)
# ---------------------------------------------------------------------------

def verify_d1_inequalities():
    """Verify every constant and inequality in Lemma D1 for d = 2 and d = 4."""
    # 1a. Elementary quadratic irrationality constant C = a2 + isqrt(Delta) + 1
    # Test across four representative quadratic irrationals (monic and non-monic) on 1 <= m <= 200.
    test_alphas = [
        # (label, a2, a1, a0, s) for a2*alpha^2 + a1*alpha + a0 = 0
        ("2*sqrt(2)", 1, 0, -8, 1),
        ("2*phi", 1, -2, -4, 1),
        ("-2*sqrt(3)", 1, 0, -12, -1),
        ("(1+sqrt(5))/3", 9, -6, -4, 1),
        ("sqrt(2)/2", 2, 0, -1, 1),
    ]
    checked_pairs = 0
    for label, a2, a1, a0, s in test_alphas:
        delta = a1 * a1 - 4 * a2 * a0
        require(delta > 0 and not is_square(delta), f"d1_delta_{label}")
        C = a2 + isqrt(delta) + 1
        # Verify C > a2/2 + sqrt(delta), i.e., (2*C - a2)^2 > 4 * delta
        require((2 * C - a2) ** 2 > 4 * delta, f"d1_C_bound_{label}")
        # Directly check ||m * alpha|| > 1 / (C * m) for 1 <= m <= 200
        Q = 2 * a2
        for m in range(1, 201):
            P = -m * a1
            D0 = m * m * delta
            W = C * m
            # Distance to integer must be >= 1 / W (strictly > 1 / W):
            require(not quad_frac_lt_inv(P, s, D0, Q, W), f"d1_irrat_lo_{label}_{m}")
            require(not quad_frac_gt_one_minus_inv(P, s, D0, Q, W), f"d1_irrat_hi_{label}_{m}")
            checked_pairs += 1

    # 1b. Triangular tent Fourier tail and Cauchy differencing recursion for d in (2, 4)
    # Using exact rational lower bound pi > 3 (so pi^2 > 9) and exact parameter formulas.
    pi_sq_lo = F(9)
    d1_rows = []
    for d, c in ((2, 16), (4, 32)):
        for N in (3, 5, 16, 100):
            w = F(1, c * N)
            r = w / 2
            K = ceil_frac(F(8) / (r * r))
            # Check Fourier tail bound: 2 / (pi^2 * r * K) < 2 / (9 * r * K) < r / 4
            tail_ub = F(2) / (pi_sq_lo * r * K)
            require(tail_ub < r / 4, f"d1_tail_{d}_{N}")
            # Check total tent average lower margin: r - r/4 - tail_ub > r/2 > 0
            require(r - r / 4 - tail_ub > r / 2, f"d1_tent_pos_{d}_{N}")

            # Build downward recursion v_d, H_j, v_{j-1}
            v = {d: r / 4}
            H = {}
            for j in range(d, 1, -1):
                H[j] = ceil_frac(F(4) / (v[j] * v[j]))
                v[j - 1] = (v[j] * v[j]) / 8
                # Verify Cauchy upward step: 2 / H_j + 4 * v_{j-1} <= v_j^2
                lhs = F(2, H[j]) + 4 * v[j - 1]
                require(lhs <= v[j] * v[j], f"d1_cauchy_{d}_{N}_{j}")
                # Verify sharper van der Corput constant 2 also holds strictly
                require(F(2, H[j]) + 2 * v[j - 1] < v[j] * v[j], f"d1_vdc_{d}_{N}_{j}")

            # Compute M / C for C = 1 symbolic check
            prod_H = 1
            for j in range(2, d + 1):
                prod_H *= H[j]
            fact_d = 2 if d == 2 else 24
            M_over_C = ceil_frac(F(fact_d * K * prod_H) / v[1])
            require(M_over_C >= max(H.values()), f"d1_M_ge_H_{d}_{N}")
            # Verify exact closed form:
            if d == 2:
                expected_M = (1 << 23) * (c ** 6) * (N ** 6)
            else:
                expected_M = 3 * (1 << 125) * (c ** 24) * (N ** 24)
            require(M_over_C == expected_M, f"d1_closed_form_{d}_{N}")
            if N == 16:
                d1_rows.append((d, c, N, K, M_over_C.bit_length()))
    return checked_pairs, d1_rows


# ---------------------------------------------------------------------------
# Section 2: D2 construction and independent orbit verification
# ---------------------------------------------------------------------------

def steer_q_d2(x: QuadIrrational, N: int, sign_override=None, max_q=500000):
    """Find least q >= 1 with 0 < {2 * s * scale_A^2 * q^2 * x} < 1 / (16 * N)."""
    require(N >= 3, "horizon_ge_3")
    sgn = x.s if sign_override is None else sign_override
    W = 16 * N
    coeff = 2 * sgn * x.scale_A * x.scale_A
    for q in range(1, max_q + 1):
        P, sigma, D0, Q = quad_mul_int(x, coeff * q * q)
        if quad_frac_lt_inv(P, sigma, D0, Q, W):
            return q
    raise ValueError("q_search_exhausted")


def choose_k_d2(x: QuadIrrational, N: int, q: int, mode="exact"):
    """Choose k >= 1 and T_k so |x - x_bar| * (2 * scale_A * q)^N / u^k < 1 / (16 * N).

    mode == 'candidate_sqrt': uses bound = 128 * N * D * (2 * A * q)^N (matching the 18
      reference rows on x = +-sqrt(D) / A where delta = 4 * A^2 * D / A^2? Wait: for
      A^2 x^2 - D = 0, delta = 4 * A^2 * D and D = delta // (4 * A^2)).
    mode == 'exact': least k >= 1 with (2 * A_poly * (T_k - 1))^2 > delta * (32 * N * (2 * scale_A * q)^N)^2,
      which is exact for |x - x_bar| = sqrt(delta) / A_poly < (T_k - 1) / (16 * N * (2 * scale_A * q)^N).
    """
    A = x.scale_A
    pow_term = (2 * A * q) ** N
    if mode == "candidate_sqrt":
        D = x.delta // (4 * x.A_poly)
        require(4 * x.A_poly * D == x.delta and x.B_poly == 0, "candidate_sqrt_form")
        bound = 128 * N * D * pow_term
        # Candidate loop: while z <= bound + 1: step
        return lucas_trace_sequence_until(x.T1, bound + 2)
    if mode == "exact":
        # Need |x - x_bar| * pow_term / (T_k - 1) < 1 / (16 * N)
        # |x - x_bar| = sqrt(delta) / A_poly
        # <=> A_poly * (T_k - 1) > 16 * N * pow_term * sqrt(delta)
        rhs_sq = x.delta * (16 * N * pow_term) ** 2
        min_tk_minus_1 = isqrt(rhs_sq) // x.A_poly + 1
        return lucas_trace_sequence_until(x.T1, min_tk_minus_1 + 1)
    raise ValueError("unknown_k_mode")


def verify_orbit_d2(x: QuadIrrational, N: int, b: int, expected_side=None, check_trace=False, q=None, k=None):
    """Independently verify all designated hits and full N-point star discrepancy D_N*(x; b) > 1/2.

    Does NOT use the trace formula to compute orbit points: every {b^i x} is computed
    directly from b^i * x via exact integer square root.
    """
    require(N >= 3, "horizon_ge_3")
    require(b >= 2, "base_ge_2")
    side = x.s if expected_side is None else expected_side
    W = 8 * N
    designated = [2] + list(range(1, N, 2))
    expected_hits = N // 2 + 1
    require(len(designated) == expected_hits, "designated_count")

    # 1. Exact direct check of every designated index (no trace formula, no floats!)
    pow_b = 1
    intervals = []
    hits = 0
    for i in range(N):
        P, sigma, D0, Q = quad_mul_int(x, pow_b)
        iv = quad_frac_interval(P, sigma, D0, Q, prec_bits=64)
        intervals.append(iv)
        if i in designated:
            if side == 1:
                ok = quad_frac_lt_inv(P, sigma, D0, Q, W)
                # Cross-check against negation
                ok_neg = quad_frac_gt_one_minus_inv(-P, -sigma, D0, Q, W)
                require(ok == ok_neg, "negation_consistency")
                require(ok, "left_window_miss")
            else:
                ok = quad_frac_gt_one_minus_inv(P, sigma, D0, Q, W)
                ok_neg = quad_frac_lt_inv(-P, -sigma, D0, Q, W)
                require(ok == ok_neg, "negation_consistency")
                require(ok, "right_window_miss")
            hits += 1
        pow_b *= b

    require(hits == expected_hits, "hits_count")
    # Check theoretical lower bound strictly exceeds 1/2
    theo_lb = F(expected_hits, N) - F(1, 8 * N)
    require(theo_lb > F(1, 2), "theo_lb_gt_half")
    # Verify exact parity margin formula
    if N % 2 == 1:
        require(theo_lb == F(1, 2) + F(3, 8 * N), "odd_margin")
    else:
        require(theo_lb == F(1, 2) + F(7, 8 * N), "even_margin")

    # 2. Compute certified full N-point star discrepancy D_N*(x; b) directly from intervals
    dstar_lo, dstar_hi = star_discrepancy_brackets(intervals)
    require(dstar_lo >= theo_lb, "star_below_theo_lb")
    require(dstar_lo > F(1, 2), "star_not_gt_half")

    # 3. Optional independent trace-pairing algebra check (for small horizons)
    if check_trace:
        require(q is not None and k is not None, "trace_args")
        # For each odd i < N, verify that sum_{r=0}^{(i-1)//2} comb(i, r) * M_{i, i-2r}
        # equals floor(b^i x) when s = +1 and floor(b^i x) + 1 when s = -1.
        # Compute Tr(scale_A * x * u^n) directly via linear recurrence:
        # Let y = scale_A * x, with y^2 + B1 * y + C1 = 0:
        B1 = (x.scale_A * x.B_poly) // x.A_poly
        # Tr(y * u^0) = 2 * Tr(y)/2 = -B1 (wait: Tr(y) = -B1!)
        # Wait: u = (T1 + V1 * sqrt(delta)) / 2 where V1 = isqrt((T1^2 - 4) // delta_sq_removed)?
        # Better: check directly in Q(sqrt(delta))!
        # u = (T1 + sqrt(T1^2 - 4)) / 2, and sqrt(T1^2 - 4) * sqrt(delta) = R_u is an integer!
        R_u = isqrt((x.T1 * x.T1 - 4) * x.delta)
        require(R_u * R_u == (x.T1 * x.T1 - 4) * x.delta, "Ru_square")
        # y = scale_A * (-B_poly + s * sqrt(delta)) / (2 * A_poly)
        # u = (T1 + R_u / sqrt(delta)) / 2? No: (T1^2 - 4) = R_u^2 / delta => sqrt(T1^2 - 4) = R_u / sqrt(delta)
        # Wait: y * u = scale_A * (-B_poly * T1 + s * R_u) / (4 * A_poly) + (...) * sqrt(delta)
        # So Tr(y * u) = scale_A * (-B_poly * T1 + s * R_u) / (2 * A_poly)
        num_tr1 = x.scale_A * (-x.B_poly * x.T1 + x.s * R_u)
        require(num_tr1 % (2 * x.A_poly) == 0, "tr1_int")
        tr0 = -B1
        tr1 = num_tr1 // (2 * x.A_poly)
        # Recurrence: Tr(y * u^{n+1}) = T1 * Tr(y * u^n) - Tr(y * u^{n-1})
        max_n = (N - 1) * k
        tr_seq = [tr0, tr1]
        for _ in range(2, max_n + 1):
            tr_seq.append(x.T1 * tr_seq[-1] - tr_seq[-2])
        # Verify odd i trace integer equals exact floor (s=+1) or ceil (s=-1)
        A = x.scale_A
        for i in range(1, N, 2):
            M_i = 0
            for r in range((i + 1) // 2):
                m_freq = i - 2 * r
                M_im = (A ** (i - 1)) * (q ** i) * tr_seq[k * m_freq]
                M_i += comb(i, r) * M_im
            P, sigma, D0, Q = quad_mul_int(x, b ** i)
            fl = quad_floor_from_rep(P, sigma, D0, Q)
            expected_fl = M_i if x.s == 1 else M_i - 1
            require(fl == expected_fl, f"trace_floor_mismatch_{i}")
        # Verify i = 2 trace integer M_{2, 2} + m_2 matches floor/ceil of b^2 x
        M_22 = A * (q ** 2) * tr_seq[2 * k]
        P2, sig2, D2, Q2 = quad_mul_int(x, 2 * A * A * q * q)
        fl_mid = quad_floor_from_rep(P2, sig2, D2, Q2)
        m_2 = fl_mid if x.s == 1 else fl_mid + 1
        Pb2, sigb2, Db2, Qb2 = quad_mul_int(x, b * b)
        fl_b2 = quad_floor_from_rep(Pb2, sigb2, Db2, Qb2)
        expected_fl_b2 = (M_22 + m_2) if x.s == 1 else (M_22 + m_2 - 1)
        require(fl_b2 == expected_fl_b2, "trace_i2_mismatch")

    return hits, theo_lb, dstar_lo, dstar_hi


# ---------------------------------------------------------------------------
# Section 3: D0-blind.md multi-frequency norm-+1 trace construction
# ---------------------------------------------------------------------------

def verify_d0_blind_examples():
    """Independently reproduce and verify all 6 equations/horizons (12 roots) from D0-blind.md."""
    # (label, A, B, C, t, v, N, expected_m, expected_k, expected_bits)
    specs = [
        ("x^2-2", 1, 0, -2, 3, 1, 15, 2, 43, 1862),
        ("x^2-2", 1, 0, -2, 3, 1, 16, 2, 46, 1992),
        ("x^2-x-1", 1, -1, -1, 9, 4, 15, 2, 36, 1656),
        ("x^2-x-1", 1, -1, -1, 9, 4, 16, 2, 39, 1794),
        ("3x^2-2", 3, 0, -2, 5, 1, 15, 3, 64, 10380),
        ("3x^2-2", 3, 0, -2, 5, 1, 16, 3, 68, 11029),
    ]
    rows = []
    for label, A, B, C, t, v, N, exp_m, exp_k, exp_bits in specs:
        delta = B * B - 4 * A * C
        require(t * t - delta * v * v == 1, f"d0_pell_{label}")
        # Least m >= 1 with U_{2m} = 2*(a^2 + delta*c^2) >= 8 * N * delta * A^2 + 1
        a, c, m = 1, 0, 0
        thr_m = 8 * N * delta * A * A + 1
        while True:
            a, c = t * a + delta * v * c, v * a + t * c
            m += 1
            U_2m = 2 * (a * a + delta * c * c)
            if U_2m >= thr_m:
                break
        require(m == exp_m, f"d0_m_{label}_{N}")
        H = 2 * A * (a + delta * c)
        thr_k = 8 * N * delta * (H ** (N - 1)) + 1
        T1 = 2 * t
        k, _ = lucas_trace_sequence_until(T1, thr_k)
        require(k == exp_k, f"d0_k_{label}_{N}")
        # Compute U_j through (2 * delta + 1) * k
        top_idx = (2 * delta + 1) * k
        U = [2, T1]
        for _ in range(2, top_idx + 1):
            U.append(T1 * U[-1] - U[-2])
        b = A * (a * U[k] + c * sum(U[(2 * h + 1) * k] for h in range(1, delta + 1)))
        require(b.bit_length() == exp_bits, f"d0_bits_{label}_{N}")
        # Verify BOTH roots directly (independent of Laurent expansion) for window 1 / (4*N)
        designated = [2] + list(range(1, N, 2))
        W = 4 * N
        for s in (1, -1):
            x = QuadIrrational(f"{label}[s={s:+d}]", A, B, C, s, T1, A)
            x.validate()
            pow_b = 1
            intervals = []
            for i in range(N):
                P, sigma, D0, Q = quad_mul_int(x, pow_b)
                intervals.append(quad_frac_interval(P, sigma, D0, Q, prec_bits=48))
                if i in designated:
                    if s == 1:
                        require(quad_frac_lt_inv(P, sigma, D0, Q, W), f"d0_left_{label}_{N}_{i}")
                    else:
                        require(quad_frac_gt_one_minus_inv(P, sigma, D0, Q, W), f"d0_right_{label}_{N}_{i}")
                pow_b *= b
            dstar_lo, _ = star_discrepancy_brackets(intervals)
            theo_lb = F(N // 2 + 1, N) - F(1, 4 * N)
            require(dstar_lo >= theo_lb > F(1, 2), f"d0_star_{label}_{N}_{s}")
        rows.append((label, N, m, k, b.bit_length(), len(designated)))
    return rows


# ---------------------------------------------------------------------------
# Section 4: GF-697 §4 permutation schedule check on D2 bases
# ---------------------------------------------------------------------------

def verify_gf697_schedule(sqrt2_bases):
    """Verify the GF-697 §4 stateless list-to-permutation map on the D2 sqrt(2) schedule.

    sqrt2_bases maps N in {3, ..., 8} -> b_N.
    """
    # Build requests u = 1, 2, ... for N = 3..8 with slot s_u = 2 * u * 2^ceil(sqrt(N))
    requests = []
    u = 0
    for N in sorted(sqrt2_bases.keys()):
        require(N >= 3, "sched_N")
        u += 1
        cs = isqrt(N)
        if cs * cs < N:
            cs += 1
        s_u = 2 * u * (1 << cs)
        require(s_u >= 4 * u and s_u % 2 == 0, "slot_bounds")
        t_u = sqrt2_bases[N] - 1
        requests.append((N, u, s_u, t_u))

    # Activate pairs with 2 * t_u > s_u and first occurrence of t_u
    active_s_to_t = {}
    active_t_to_s = {}
    seen_t = set()
    for N, u_idx, s_u, t_u in requests:
        if t_u not in seen_t and 2 * t_u > s_u:
            active_s_to_t[s_u] = t_u
            active_t_to_s[t_u] = s_u
        seen_t.add(t_u)
    # Check all D2 requests N = 3..8 activated (since b_N is huge relative to s_u)
    require(len(active_s_to_t) == len(requests), "all_d2_active")

    S_sorted = sorted(active_s_to_t.keys())
    T_sorted = sorted(active_t_to_s.keys())

    def free_rank(A_sorted, v):
        cnt = 0
        for a in A_sorted:
            if a <= v:
                cnt += 1
            else:
                break
        return v - cnt

    def free_select(A_sorted, k):
        # Least v >= 1 with free_rank(A_sorted, v) >= k
        lo, hi = k, 2 * k
        while free_rank(A_sorted, hi) < k:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if free_rank(A_sorted, mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def perm_fwd(j):
        if j in active_s_to_t:
            return active_s_to_t[j] + 1
        return free_select(T_sorted, free_rank(S_sorted, j)) + 1

    def perm_inv(b):
        t = b - 1
        if t in active_t_to_s:
            return active_t_to_s[t]
        return free_select(S_sorted, free_rank(T_sorted, t))

    # Check bijection on j = 1..512 and inverse bound pi^{-1}(b) <= 2*(b - 1)
    images = set()
    for j in range(1, 513):
        b = perm_fwd(j)
        require(b >= 2, "perm_base")
        require(b not in images, "perm_injective")
        images.add(b)
        require(perm_inv(b) == j, "perm_inv_fwd")
        require(j <= 2 * (b - 1), "perm_inv_bound")
    # Check every requested base appears by its slot s_u and satisfies inverse round-trip
    max_slot = 0
    for N, u_idx, s_u, t_u in requests:
        b = t_u + 1
        require(perm_fwd(s_u) == b, "sched_slot_hit")
        require(perm_inv(b) == s_u, "sched_inv_hit")
        require(s_u <= 2 * (b - 1), "sched_inv_bound")
        if s_u > max_slot:
            max_slot = s_u
    return len(requests), max_slot


# ---------------------------------------------------------------------------
# Section 5: N = 100 height-capped GF-708 surrogate checks
# ---------------------------------------------------------------------------

def verify_gf708_n100_surrogates():
    """Independently verify the two N = 100 height-capped (b <= 2^100) GF-708 controls."""
    N = 100
    p = N * (N - 1) + 5  # 9905 bits
    den = 1 << p
    cap = 1 << N
    results = []
    specs = [
        ("sqrt2", 6, QuadIrrational("sqrt(2)", 1, 0, -2, 1, 6, 1), 718626877583933638536009393798, 49931112),
        ("phi", 3, QuadIrrational("phi", 1, -1, -1, 1, 3, 1), 1242282009792667284144565908482, 49684819),
    ]
    for name, T1, x, exp_b, exp_scaled in specs:
        x.validate()
        # Compute b = max{u_k : u_k <= 2^N}
        a, b_next = 2, T1
        while b_next <= cap:
            a, b_next = b_next, T1 * b_next - a
        b = a
        require(b == exp_b and 2 <= b <= cap, f"gf708_b_{name}")

        # Exact p-bit floor approximation u / 2^p
        if name == "sqrt2":
            u = isqrt(2 << (2 * p))
        else:
            u = ((1 << p) + isqrt(5 << (2 * p))) // 2

        # Exact rational extreme statistic D_hat_N on {b^i * u / 2^p}
        ys = sorted((pow(b, i, den) * u) % den for i in range(N))
        plus_num = max((i + 1) * den - N * v for i, v in enumerate(ys))
        minus_num = max(N * v - i * den for i, v in enumerate(ys))
        g_num = plus_num + minus_num
        # Surrogate acceptance: g_num / (N * den) > 3/8
        require(8 * g_num > 3 * N * den, f"gf708_sur_{name}")
        scaled = (g_num * (10 ** 8)) // (N * den)
        require(scaled == exp_scaled, f"gf708_scaled_{name}")

        # Also certify true D_100 and D_100* using p + 64 bit outward brackets:
        # Since b <= 2^100, b^99 <= 2^9900; at precision p_hi = 9964 bits, error <= 2^-64 per sample!
        p_hi = 9964
        den_hi = 1 << p_hi
        if name == "sqrt2":
            u_hi = isqrt(2 << (2 * p_hi))
            lo_x_num, hi_x_num = u_hi, u_hi + 1
        else:
            r5 = isqrt(5 << (2 * p_hi))
            # (1 + sqrt(5))/2 in ((den_hi + r5) / (2*den_hi), (den_hi + r5 + 1) / (2*den_hi))
            # Multiply by 2*den_hi instead:
            den_hi = 2 << p_hi
            lo_x_num, hi_x_num = (1 << p_hi) + r5, (1 << p_hi) + r5 + 1

        # Build certified outward intervals for {b^i x}, 0 <= i < 100
        # Using exact modular reduction when floor(b^i * lo) == floor(b^i * hi)
        intervals = []
        pow_b = 1
        for i in range(N):
            lo_prod = pow_b * lo_x_num
            hi_prod = pow_b * hi_x_num
            fl_lo = lo_prod // den_hi
            fl_hi = hi_prod // den_hi
            require(fl_lo == fl_hi, f"gf708_wrap_{name}_{i}")
            intervals.append((F(lo_prod - fl_lo * den_hi, den_hi), F(hi_prod - fl_hi * den_hi, den_hi)))
            pow_b *= b
        d_lo, d_hi = extreme_discrepancy_brackets(intervals)
        ds_lo, ds_hi = star_discrepancy_brackets(intervals)
        # Confirm true extreme > 3/8 (indeed ~0.4993 / 0.4968) AND strictly < 1/2!
        require(F(3, 8) < d_lo <= d_hi < F(1, 2), f"gf708_true_extreme_{name}")
        require(F(3, 8) < ds_lo <= ds_hi < F(1, 2), f"gf708_true_star_{name}")
        d_ppm_lo = (d_lo.numerator * 10 ** 6) // d_lo.denominator
        d_ppm_hi = ceil_div(d_hi.numerator * 10 ** 6, d_hi.denominator)
        ds_ppm_lo = (ds_lo.numerator * 10 ** 6) // ds_lo.denominator
        ds_ppm_hi = ceil_div(ds_hi.numerator * 10 ** 6, ds_hi.denominator)
        results.append((name, b, scaled, d_ppm_lo, d_ppm_hi, ds_ppm_lo, ds_ppm_hi))
    return results


# ---------------------------------------------------------------------------
# Section 6: Deliberate fail-closed negative controls
# ---------------------------------------------------------------------------

def verify_negative_controls():
    """Six deliberate corruptions that must fail closed with exact error tags."""
    # Control 1: Wrong sign (-s instead of +s) on negative root x = -sqrt(3)/2 at N = 5
    neg_sqrt3_half = QuadIrrational("-sqrt(3)/2", 4, 0, -3, -1, 4, 2)
    neg_sqrt3_half.validate()
    # Steering with +s = +1 instead of -1 aligns 2*A^2*q^2*x to 0^+ while odd terms hit 1^-
    q_wrong = steer_q_d2(neg_sqrt3_half, 5, sign_override=1)
    _, Tk_wrong = choose_k_d2(neg_sqrt3_half, 5, q_wrong, mode="exact")
    b_wrong_sign = neg_sqrt3_half.scale_A * q_wrong * Tk_wrong
    reject("right_window_miss", lambda: verify_orbit_d2(neg_sqrt3_half, 5, b_wrong_sign))

    # Control 2: Insufficient k on sqrt(2) at N = 8 (take k = 1 instead of required k)
    sqrt2 = QuadIrrational("sqrt(2)", 1, 0, -2, 1, 6, 1)
    sqrt2.validate()
    q_s2 = steer_q_d2(sqrt2, 8)
    b_small_k = sqrt2.scale_A * q_s2 * lucas_trace_at(sqrt2.T1, 1)
    reject("left_window_miss", lambda: verify_orbit_d2(sqrt2, 8, b_small_k))

    # Control 3: Missing scale_A factor on non-monic x = sqrt(2)/2 (2*x^2 - 1 = 0, scale_A = 2)
    sqrt2_half = QuadIrrational("sqrt(2)/2", 2, 0, -1, 1, 6, 2)
    sqrt2_half.validate()
    q_nm = steer_q_d2(sqrt2_half, 5)
    # Odd q_nm with omitted factor A = 2 makes b = q * T_k even, wait: T_k is always even (6, 34, 198, ...)!
    # Better: use non-monic x = sqrt(2)/3 (9*x^2 - 2 = 0, scale_A = 3), where 3 does not divide T_k!
    # Check 3 | T_k for T_1 = 6: 3 divides 6, 34 is 1 mod 3! So at even k, 3 does not divide T_k!
    # Even cleaner: x = phi / 2 = (1 + sqrt(5))/4 (4*x^2 - 2*x - 1 = 0, scale_A = 2, T_1 = 3):
    # T_1 = 3, T_2 = 7, T_3 = 18, T_4 = 47, T_5 = 123 ... at odd or even k not 0 mod 3, T_k is odd!
    phi_half = QuadIrrational("phi/2", 4, -2, -1, 1, 3, 2)
    phi_half.validate()
    q_ph = steer_q_d2(phi_half, 5)
    k_ph, Tk_ph = choose_k_d2(phi_half, 5, q_ph, mode="exact")
    # Pick k_bad >= k_ph with T_{k_bad} odd (if Tk_ph is even, k_ph + 1 gives odd T_{k+1} = 3*even - odd = odd)
    if Tk_ph % 2 == 0:
        k_ph += 1
        Tk_ph = lucas_trace_at(phi_half.T1, k_ph)
    require(Tk_ph % 2 == 1, "control3_odd_Tk")
    # Ensure q_bad is odd so q_bad * T_k is odd (not divisible by scale_A = 2)
    q_bad = q_ph if q_ph % 2 == 1 else q_ph + 1
    b_no_A = q_bad * Tk_ph  # Missing factor scale_A = 2!
    reject("left_window_miss", lambda: verify_orbit_d2(phi_half, 5, b_no_A))

    # Control 4: Wrong interval side (testing left-edge [0, 1/(8N)) on negative root -sqrt(3)/2)
    q_neg = steer_q_d2(neg_sqrt3_half, 5)
    _, Tk_neg = choose_k_d2(neg_sqrt3_half, 5, q_neg, mode="exact")
    b_neg = neg_sqrt3_half.scale_A * q_neg * Tk_neg
    reject("left_window_miss", lambda: verify_orbit_d2(neg_sqrt3_half, 5, b_neg, expected_side=1))

    # Control 5: Untuned q = 1 on sqrt(2) at N = 5 (2*sqrt(2) mod 1 ~ 0.8284 misses (0, 1/40))
    _, Tk_untuned = choose_k_d2(sqrt2, 5, 1, mode="exact")
    b_untuned = sqrt2.scale_A * 1 * Tk_untuned
    reject("left_window_miss", lambda: verify_orbit_d2(sqrt2, 5, b_untuned))

    # Control 6: Short horizon N = 2 rejected by onset guard N >= 3
    reject("horizon_ge_3", lambda: steer_q_d2(sqrt2, 2))
    reject("horizon_ge_3", lambda: verify_orbit_d2(sqrt2, 2, 6))

    # Control 7: Tighter wrong interval endpoint (1/64 instead of 1/24 on sqrt(2) at N = 3)
    # Here q = 8 gives {2 * 8^2 * sqrt(2)} = {128 * sqrt(2)} ~ 0.019336 in (1/64, 1/24).
    q_n3 = steer_q_d2(sqrt2, 3)
    _, Tk_n3 = choose_k_d2(sqrt2, 3, q_n3, mode="exact")
    b_n3 = sqrt2.scale_A * q_n3 * Tk_n3
    P2, sig2, D2, Q2 = quad_mul_int(sqrt2, b_n3 * b_n3)
    require(quad_frac_lt_inv(P2, sig2, D2, Q2, 24), "control7_valid_endpoint")
    require(not quad_frac_lt_inv(P2, sig2, D2, Q2, 64), "control7_tight_endpoint_reject")

    return 7


# ---------------------------------------------------------------------------
# Main driver
# ---------------------------------------------------------------------------

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print("PHASE98_HALFTHRESHOLD_VERIFIER v1")

    # [1] D1 quantitative steering inequalities
    checked_pairs, d1_rows = verify_d1_inequalities()
    print(f"[1] D1_INEQUALITIES irrat_checks={checked_pairs} status=PASS")
    for d, c, N, K, m_bits in d1_rows:
        print(f"D1 d={d} c={c} N={N} K={K} M_over_C_bits={m_bits}")

    # [2] All 18 one-sided finite examples (matching candidate parameters + full D_N* certification)
    candidate_18 = [
        (QuadIrrational("sqrt(2)", 1, 0, -2, 1, 6, 1), 2, 1, 1, [
            (5, 13, 40, 3),
            (8, 13, 55, 5),
            (9, 13, 60, 5),
            (16, 121, 147, 9),
            (25, 121, 218, 13),
            (32, 121, 274, 17),
        ]),
        (QuadIrrational("sqrt(3)", 1, 0, -3, 1, 4, 1), 3, 1, 1, [
            (5, 31, 47, 3),
            (8, 31, 66, 5),
            (9, 31, 72, 5),
            (16, 31, 114, 9),
            (25, 31, 169, 13),
            (32, 31, 211, 17),
        ]),
        (QuadIrrational("-sqrt(3)/2", 4, 0, -3, -1, 4, 2), 3, 2, -1, [
            (5, 31, 54, 3),
            (8, 31, 75, 5),
            (9, 31, 82, 5),
            (16, 31, 132, 9),
            (25, 44, 208, 13),
            (32, 44, 260, 17),
        ]),
    ]
    print("[2] D2_CANDIDATE_18")
    for x, D_tag, A_tag, sgn_tag, rows in candidate_18:
        x.validate()
        for N, exp_q, exp_bits, exp_hits in rows:
            q = steer_q_d2(x, N)
            require(q == exp_q, f"cand18_q_{D_tag}_{A_tag}_{sgn_tag}_{N}")
            k, Tk = choose_k_d2(x, N, q, mode="candidate_sqrt")
            b = x.scale_A * q * Tk
            require(b.bit_length() == exp_bits, f"cand18_bits_{D_tag}_{A_tag}_{sgn_tag}_{N}")
            hits, theo_lb, ds_lo, ds_hi = verify_orbit_d2(
                x, N, b, check_trace=(N <= 9), q=q, k=k
            )
            require(hits == exp_hits, f"cand18_hits_{D_tag}_{A_tag}_{sgn_tag}_{N}")
            ppm_lo = (ds_lo.numerator * 10 ** 6) // ds_lo.denominator
            ppm_hi = ceil_div(ds_hi.numerator * 10 ** 6, ds_hi.denominator)
            print(
                f"HALF D={D_tag} A={A_tag} s={sgn_tag:+d} N={N} q={q} k={k} "
                f"bits={b.bit_length()} hits={hits} theo={theo_lb} "
                f"Dstar_ppm={ppm_lo}..{ppm_hi}"
            )

    # [3] Short horizons (N = 3, 4) and general real quadratic irrationals (exact k threshold)
    general_quads = [
        QuadIrrational("sqrt(2)", 1, 0, -2, 1, 6, 1),
        QuadIrrational("-sqrt(2)", 1, 0, -2, -1, 6, 1),
        QuadIrrational("sqrt(2)/2", 2, 0, -1, 1, 6, 2),
        QuadIrrational("-sqrt(2)/2", 2, 0, -1, -1, 6, 2),
        QuadIrrational("phi", 1, -1, -1, 1, 3, 1),
        QuadIrrational("bar(phi)", 1, -1, -1, -1, 3, 1),
        QuadIrrational("(1-sqrt(3))/2", 2, -2, -1, -1, 4, 2),
    ]
    print("[3] D2_GENERAL_SHORT_HORIZONS")
    sqrt2_sched = {}
    for x in general_quads:
        x.validate()
        for N in (3, 4):
            q = steer_q_d2(x, N)
            k, Tk = choose_k_d2(x, N, q, mode="exact")
            b = x.scale_A * q * Tk
            hits, theo_lb, ds_lo, ds_hi = verify_orbit_d2(
                x, N, b, check_trace=True, q=q, k=k
            )
            ppm_lo = (ds_lo.numerator * 10 ** 6) // ds_lo.denominator
            ppm_hi = ceil_div(ds_hi.numerator * 10 ** 6, ds_hi.denominator)
            print(
                f"GEN x={x.label} N={N} q={q} k={k} bits={b.bit_length()} "
                f"hits={hits} theo={theo_lb} Dstar_ppm={ppm_lo}..{ppm_hi}"
            )
            if x.label == "sqrt(2)":
                sqrt2_sched[N] = b

    # Complete N = 5..8 schedule for sqrt(2) GF-697 §4 check
    sqrt2 = general_quads[0]
    for N in (5, 6, 7, 8):
        q = steer_q_d2(sqrt2, N)
        k, Tk = choose_k_d2(sqrt2, N, q, mode="exact")
        b = sqrt2.scale_A * q * Tk
        verify_orbit_d2(sqrt2, N, b, check_trace=(N <= 6), q=q, k=k)
        sqrt2_sched[N] = b

    # [4] D0 blind multi-frequency norm-+1 trace cross-check (all 6 rows, both roots)
    print("[4] D0_BLIND_COMPARISON")
    for label, N, m, k, bits, hits in verify_d0_blind_examples():
        print(f"D0 eq={label} N={N} m={m} k={k} bits={bits} hits_per_root={hits}")

    # [5] GF-697 §4 permutation schedule check
    n_req, max_slot = verify_gf697_schedule(sqrt2_sched)
    print(f"[5] GF697_SCHEDULE requests={n_req} max_slot={max_slot} window=512 status=PASS")

    # [6] N = 100 GF-708 height-capped surrogate checks
    print("[6] GF708_N100_SURROGATES")
    for name, b, scaled, d_lo, d_hi, ds_lo, ds_hi in verify_gf708_n100_surrogates():
        print(
            f"GF708 name={name} N=100 b={b} sur_1e8={scaled} "
            f"true_D_ppm={d_lo}..{d_hi} true_Dstar_ppm={ds_lo}..{ds_hi}"
        )

    # [7] Fail-closed negative controls
    n_ctrl = verify_negative_controls()
    print(f"[7] NEGATIVE_CONTROLS count={n_ctrl} status=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
