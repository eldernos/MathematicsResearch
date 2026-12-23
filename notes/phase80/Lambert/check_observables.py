"""Certified exact checks for Phase 80 Package F (Effective Lambert observables).

Zero floating-point arithmetic, zero assert statements, strict outward decimal
rounding (ROUND_FLOOR / ROUND_CEILING) for every printed inequality bound.
"""

import ast
from collections import Counter
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, isqrt
from pathlib import Path

# CC-68 parameters: unshifted ordinary Lambert series at k = 1000, shift 1 / 3^100.
K = 1000
Q_MOD = 3**100
M_MOD = 3**99
P_ORD = 2 * M_MOD
D_RES = P_ORD // gcd(P_ORD, K)

# Outward-rounded CC-68 limiting TV enclosures (units of 10^-8) from notes/phase72/Crossing.md.
CC68_ENCLOSURES_E8 = {
    154: (1011218, 1025342),
    155: (2808774, 2824267),
    156: (4083110, 4101414),
    157: (4720285, 4740865),
    158: (16691751, 16728649),
    159: (44991976, 45052095),
    160: (64792517, 64882934),
    161: (74695927, 74820482),
    162: (79642700, 79840387),
    163: (82042313, 82348108),
}

CC68_CROSSINGS = [
    (10, 158),
    (25, 159),
    (50, 160),
    (70, 161),
    (80, 163),
]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def self_audit():
    """Verify statically that this module uses no assert, float, or bare /."""
    src = Path(__file__).read_bytes()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Assert), "assert statement forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            # Allow Fraction division only via explicit Q(...) constructor or Q variables;
            # forbid literal int / int by ensuring no Constant int is direct child of Div.
            left_int = isinstance(node.left, ast.Constant) and type(node.left.value) is int
            right_int = isinstance(node.right, ast.Constant) and type(node.right.value) is int
            require(not (left_int and right_int), "raw int / int division forbidden")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (str, int, bool, type(None)), f"non-exact literal: {node.value!r}")
        if isinstance(node, ast.Name):
            require(node.id not in ("float", "complex", "eval", "exec"), f"forbidden name: {node.id}")


def ceil_div(a, b):
    require(b > 0, "positive denominator")
    return -((-a) // b)


def ceil_frac(x):
    return ceil_div(x.numerator, x.denominator)


def fmt_dec(x, digits, rounding):
    """Format exact Fraction x with strict outward decimal rounding."""
    require(rounding in (ROUND_FLOOR, ROUND_CEILING), "invalid rounding mode")
    scale = 10**digits
    num = x.numerator * scale
    den = x.denominator
    if rounding == ROUND_FLOOR:
        q = num // den
    else:
        q = ceil_div(num, den)
    with localcontext() as ctx:
        ctx.prec = max(60, len(str(abs(q))) + 10)
        d = Decimal(q).scaleb(-digits)
    if rounding == ROUND_FLOOR:
        require(Q(q, scale) <= x, "floor check failed")
    else:
        require(Q(q, scale) >= x, "ceiling check failed")
    return format(d, f".{digits}f")


def fmt_sci_out(x, sig_digits, rounding):
    """Format positive Fraction x in scientific notation rounded strictly outward."""
    require(x > 0, "positive x required")
    require(rounding in (ROUND_FLOOR, ROUND_CEILING), "invalid rounding mode")
    # Find integer e such that 10^e <= x < 10^(e+1).
    # Work with exact integer comparisons.
    e = 0
    if x >= 1:
        p = 1
        while x >= p * 10:
            p *= 10
            e += 1
    else:
        p = 1
        while x * p < 1:
            p *= 10
            e -= 1
    # Scaled value m = x * 10^(-e) in [1, 10).
    if e >= 0:
        m = x / Q(10**e)
    else:
        m = x * Q(10**(-e))
    require(1 <= m < 10, "mantissa range")
    scale = 10**(sig_digits - 1)
    num = m.numerator * scale
    den = m.denominator
    if rounding == ROUND_FLOOR:
        q = num // den
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10**(-e)))
        require(bound <= x, "sci floor check failed")
    else:
        q = ceil_div(num, den)
        if q == 10 * scale:
            q //= 10
            e += 1
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10**(-e)))
        require(bound >= x, "sci ceil check failed")
    lead = q // scale
    frac = q % scale
    return f"{lead}.{frac:0{sig_digits - 1}d}e{e:+d}"


def exp_neg_bounds(h, odd_deg=15):
    """Exact alternating-series bracket [lo, hi] for exp(-h) with 0 < h <= 1."""
    require(0 < h <= 1 and odd_deg % 2 == 1, "alternating range")
    s = Q(1)
    term = Q(1)
    for j in range(1, odd_deg + 1):
        term *= -h / Q(j)
        s += term
    # At odd degree, s <= exp(-h) <= s - term (the previous even partial sum).
    lo = s
    hi = s - term
    require(0 < lo < hi < 1, "exp bracket sanity")
    return lo, hi


def verify_order_2_mod_3_pow(j):
    """Verify ord_{3^j}(2) = 2 * 3^(j-1) exactly by modular exponentiation."""
    mod = 3**j
    order = 2 * 3**(j - 1)
    require(pow(2, order, mod) == 1, "order full power")
    require(pow(2, order // 2, mod) != 1, "order half power")
    if j >= 2:
        require(pow(2, order // 3, mod) != 1, "order third power")


def section_baseline():
    """Recompute BA-314 support lower bound and all five CC-68 margins."""
    verify_order_2_mod_3_pow(100)
    require(D_RES == M_MOD == 3**99, "block residue modulus")
    require(pow(2, K, 3) == 1 and (pow(2, K, 9) - 1) % 3 == 0 and (pow(2, K, 9) - 1) % 9 != 0,
            "LTE v_3(2^1000 - 1) = 1")

    # BA-314 residue support floor for TV <= 1/1000.
    eps = Q(1, 1000)
    m_min_ba314 = ceil_frac((1 - eps) * D_RES)
    n_min_ba314 = K * m_min_ba314
    require(Q(1) - Q(m_min_ba314 - 1, D_RES) > eps, "m_min-1 violates TV")
    require(Q(1) - Q(m_min_ba314, D_RES) <= eps, "m_min attains TV")

    # Five crossing margins from CC-68 outward enclosures.
    margins = []
    for pct, n_cross in CC68_CROSSINGS:
        thr = pct * 10**6
        pred_hi = CC68_ENCLOSURES_E8[n_cross - 1][1]
        curr_lo = CC68_ENCLOSURES_E8[n_cross][0]
        gap_below = thr - pred_hi
        gap_above = curr_lo - thr
        require(gap_below > 0 and gap_above > 0, (pct, n_cross))
        margins.append((pct, n_cross, gap_below, gap_above, min(gap_below, gap_above)))

    min_margin_e8 = min(row[4] for row in margins)
    require(min_margin_e8 == 159613, min_margin_e8)
    delta_star = Q(min_margin_e8, 10**8)

    print("SECTION 0: BASELINE (BA-314 & CC-68)")
    print(f"  ord_(3^100)(2) = 2*3^99, block modulus d = 3^99 = {D_RES}")
    print(f"  BA-314 support floor (TV<=1/1000): M >= {m_min_ba314} (>={fmt_sci_out(Q(m_min_ba314), 6, ROUND_FLOOR)}), "
          f"N = 1000*M >= {fmt_sci_out(Q(n_min_ba314), 6, ROUND_FLOOR)}")
    for pct, n_cross, gb, ga, gm in margins:
        print(f"  CC-68 {pct}% at n={n_cross}: pred_gap={fmt_dec(Q(gb, 10**8), 8, ROUND_FLOOR)}, "
              f"cross_gap={fmt_dec(Q(ga, 10**8), 8, ROUND_FLOOR)}, margin={fmt_dec(Q(gm, 10**8), 8, ROUND_FLOOR)}")
    print(f"  binding margin Delta_* = {min_margin_e8}/10^8 = {fmt_dec(delta_star, 8, ROUND_FLOOR)} (n=162 < 80%)")
    return delta_star


def section_f1_ledger(delta_star):
    """F1: Complete 7-source error ledgers for Observable A (aligned smoothed/BL) and Observable B (direct W1)."""
    # Parity bound: exp(1/500) >= 501/500 => q = (1 - exp(-1/500))/2 >= 1/1002 => 1 - q <= 1001/1002.
    e_lo, e_hi = exp_neg_bounds(Q(1, 500), odd_deg=15)
    q_lo = (Q(1) - e_hi) / Q(2)
    require(q_lo > Q(1, 1002), "1/1002 parity floor")
    one_minus_q_hi = Q(1001, 1002)

    # Observable A: aligned-block smoothed/BL observable at d_0 = 3^99, D = 11000 (L_carry = 11), eta = 2^-11000.
    D_A = 11000
    n_max = 163
    res_depth = D_A - (K - 1) - n_max
    require(res_depth == 9838, res_depth)
    cell_hi = one_minus_q_hi ** res_depth

    eps_obs_A = Q(1, 1000)
    # Repaired full-residue averaged combined collar: fixing offset r and conditioning on any raw y,
    # as j ranges uniformly over Z/dZ (d = 3^99), 2^(r+n) * c_j ranges over one evenly spaced coset
    # of spacing 1/d. The combined raw-model closed 2*eta collar has rotated length 4 * 2^(-m) with
    # m = D - r - n >= 9838, so its residue-averaged mass is at most 4 * 2^(-9838) + 1/d for EVERY
    # background measure mu (atomless or atomic), covering (a) smoothing, (c) endpoints/mesh, and
    # (e) depth-D carry simultaneously (while L=2 covers binary read-ahead exactly: 999+163<=2000).
    collar_A_full = Q(4, 1 << res_depth) + Q(1, D_RES)
    require(collar_A_full < Q(2, D_RES), "full-residue collar < 2/d")
    # Unaveraged per-fiber conservative bound: a rotated arc of length 4 * 2^(-m) can meet at most
    # 5 depth-m dyadic cells (even for atomless mu), giving <= 5 * (1001/1002)^9838.
    collar_A_5cell = Q(5) * cell_hi
    e_b_alias = Q(0)                       # (b) full modulus d_0 = 3^99 retained
    e_d_offsets = Q(0)                     # (d) all k = 1000 offsets included
    N_onset_floor = 4_000_000
    e_f_rem = Q(K - 1, N_onset_floor)      # (f) incomplete last block <= 999 / N

    total_A_full = eps_obs_A + collar_A_full + e_b_alias + e_d_offsets + e_f_rem
    total_A_5cell = eps_obs_A + collar_A_5cell + e_b_alias + e_d_offsets + e_f_rem
    require(total_A_full < total_A_5cell < delta_star, "Observable A ledger exceeds Delta_*")

    # Compare with Phase 79 joint TV at D = 10000:
    cell_p79 = one_minus_q_hi ** (10000 - (K - 1) - n_max)
    require(cell_p79 < Q(1, 4000), "Phase 79 cell bound")
    total_p79 = Q(1, 1000) + cell_p79 + Q(K - 1, N_onset_floor)
    require(total_p79 < Q(3, 2000) < delta_star, "Phase 79 budget")

    # Observable A standard d_BL Lipschitz penalty factor 1 + 2^D:
    # Check what eps_obs_A / (1 + 2^11000) is (order of magnitude):
    lip_factor_A = Q(1) + Q(2**D_A)
    d_bl_req_A = eps_obs_A / lip_factor_A

    # Observable B: direct shifted-circle W1 / BL on {2^i x}_{0 <= i < N} vs lambda = mu * nu_Q.
    # For any n and eta in (0, 2^{-(n+1)}):
    #   TV(p_hat_{n,N}, p_n) <= (1/eta) * W1 + 2^{n+1} * eta + 2 / 3^100.
    # Choose explicit rational eta_B = 1 / (1500 * 2^{n+1}) at n = 162 (also works for all n <= 163 if n=163 used):
    n_bind = 162
    e_c_B = Q(2, Q_MOD)
    # Use n_max = 163 uniformly so one eta covers all five crossings (n <= 163):
    eta_B_163 = Q(1, 1500 * (1 << (n_max + 1)))
    e_a_B_collar = Q(1 << (n_max + 1)) * eta_B_163
    require(e_a_B_collar == Q(1, 1500), "collar")
    W1_req_B_163 = eta_B_163 / Q(1500)
    e_a_B_lip = W1_req_B_163 / eta_B_163
    require(e_a_B_lip == Q(1, 1500), "lip term")
    total_B_163 = e_a_B_lip + e_a_B_collar + e_c_B
    require(total_B_163 < delta_star, "Observable B ledger exceeds Delta_*")

    # Optimal W1 threshold at binding length n = 162 alone: 2^{(n+3)/2} sqrt(W1) + 2/3^100 < Delta_*
    # i.e. W1 < (Delta_* - 2/3^100)^2 / 2^{n+3}.
    W1_opt_162 = (delta_star - e_c_B) ** 2 / Q(1 << (n_bind + 3))
    require(Q(5447, 1000 * 10**56) < W1_opt_162 < Q(5448, 1000 * 10**56), "W1_opt strict bracket")
    # Verify with eta = sqrt(W1_opt_162 / 2^{163}) that error equals Delta_*:
    # Also compute explicit CC-68 model-truncation interval widths (item (g)):
    width_162 = Q(CC68_ENCLOSURES_E8[162][1] - CC68_ENCLOSURES_E8[162][0], 10**8)
    guard_tail_g5 = Q(4, K * (1 << 5))
    mesh_err = Q(1, 2 * M_MOD)
    require(guard_tail_g5 == Q(1, 8000), "guard tail")

    # Quantify omitted-offset bias (item (d)) on CC-68 at n = 162:
    # Pure grid norm G(u) = 1 - 2u (all offsets, two atoms 1/3, 2/3) vs 1 - u (even offsets only, one atom 1/3).
    u_162 = Q(M_MOD, 1 << 162)
    require(0 < u_162 < Q(1, 3), "u_162 < 1/3")
    G_two_atoms = Q(1) - Q(2) * u_162
    G_one_atom = Q(1) - u_162
    omit_odd_jump = G_one_atom - G_two_atoms
    require(omit_odd_jump == u_162 and omit_odd_jump > Q(18) * delta_star, "even-only jump > 18*Delta_*")

    print("SECTION 1: F1 COMPLETE ERROR LEDGERS (a)-(g)")
    print(f"  Phase 79 joint TV (D=10000): cell_hi <= {fmt_dec(cell_p79, 8, ROUND_CEILING)}, "
          f"total <= {fmt_dec(total_p79, 8, ROUND_CEILING)} < {fmt_dec(delta_star, 8, ROUND_FLOOR)}")
    print(f"  Observable A (aligned smoothed/BL, d0=3^99, D=11000, N>=4e6):")
    print(f"    input eps_obs          = {fmt_dec(eps_obs_A, 8, ROUND_CEILING)}")
    print(f"    (a,c,e) combined collar<= {fmt_sci_out(collar_A_full, 4, ROUND_CEILING)} "
          f"(full-res avg 4*2^-9838+1/3^99, any mu; L=2 bits exact)")
    print(f"    (a,c,e) 5-cell fiber   <= {fmt_dec(collar_A_5cell, 8, ROUND_CEILING)} (unaveraged 5*(1001/1002)^9838)")
    print(f"    (b) modulus aliasing   = 0.00000000 (d0=3^99; see F2 for d0=3^s, s<=98)")
    print(f"    (d) phase offsets      = 0 (all 1000 offsets; pure-grid even-only jump >={fmt_dec(omit_odd_jump, 8, ROUND_FLOOR)})")
    print(f"    (f) incomplete block   <= {fmt_dec(e_f_rem, 8, ROUND_CEILING)}")
    print(f"    (g) CC-68 model width  = {fmt_dec(width_162, 8, ROUND_CEILING)} (guard 4/(k*2^5)={fmt_dec(guard_tail_g5, 8, ROUND_CEILING)}, "
          f"mesh 1/(2*3^99)<={fmt_sci_out(mesh_err, 4, ROUND_CEILING)}; pre-charged in Delta_*)")
    print(f"    TOTAL A (full-res avg) <= {fmt_dec(total_A_full, 8, ROUND_CEILING)} < {fmt_dec(delta_star, 8, ROUND_FLOOR)}")
    print(f"    TOTAL A (5-cell fiber) <= {fmt_dec(total_A_5cell, 8, ROUND_CEILING)} < {fmt_dec(delta_star, 8, ROUND_FLOOR)}")
    print(f"    standard d_BL req (A)  <= {fmt_sci_out(d_bl_req_A, 4, ROUND_FLOOR)} (sufficient; <= 10^-3/(1+2^11000))")
    print(f"  Observable B (direct shifted-circle W1, uniform n<=163, eta=1/(1500*2^164)):")
    print(f"    W1_req (n<=163)        <= {fmt_sci_out(W1_req_B_163, 4, ROUND_FLOOR)} (sufficient)")
    print(f"    W1_opt (n=162 alone)   in ({fmt_sci_out(W1_opt_162, 4, ROUND_FLOOR)}, {fmt_sci_out(W1_opt_162, 4, ROUND_CEILING)})")
    print(f"    (a) lip + collar       <= {fmt_dec(e_a_B_lip + e_a_B_collar, 8, ROUND_CEILING)}")
    print(f"    (c) endpoint/mesh      <= {fmt_sci_out(e_c_B, 4, ROUND_CEILING)}")
    print(f"    (b,d,e,f)              = 0")
    print(f"    TOTAL B (n<=163)       <= {fmt_dec(total_B_163, 8, ROUND_CEILING)} < {fmt_dec(delta_star, 8, ROUND_FLOOR)}")
    return W1_opt_162


def section_f2_obstructions(delta_star, W1_opt_162):
    """F2: Support lower bounds, explicit measure-separation witnesses, and feasible finite inequality."""
    print("SECTION 2: F2 SUPPORT FLOORS, MEASURE SEPARATION & FEASIBLE INEQUALITY")

    # 2.1 Universal empirical word-TV lower bound: TV(p_hat_{n,N}, U_{2^n}) >= 1 - N / 2^n.
    # For predecessor threshold alpha at length n_pred = n_cross - 1, certifying TV < alpha requires N > (1 - alpha) * 2^n_pred.
    print("  2.1 Universal empirical word-TV support floors (TV(p_hat_{n,N}, U_{2^n}) < alpha => N > (1-alpha)*2^n):")
    for pct, n_cross in CC68_CROSSINGS:
        n_pred = n_cross - 1
        alpha = Q(pct, 100)
        n_req = (1 - alpha) * (1 << n_pred)
        # Strict inequality N > (1 - alpha) * 2^n_pred => N >= floor(n_req) + 1.
        n_min_int = (n_req.numerator // n_req.denominator) + 1
        require(Q(1) - Q(n_min_int - 1, 1 << n_pred) >= alpha, "pred floor check")
        require(Q(1) - Q(n_min_int, 1 << n_pred) < alpha, "pred tight check")
        print(f"    {pct}% pred (n={n_pred}): N >= {fmt_sci_out(Q(n_min_int), 6, ROUND_FLOOR)} "
              f"(ratio to 3^99 >= {fmt_dec(Q(n_min_int, M_MOD), 4, ROUND_FLOOR)})")

    # 2.2 Limiting-law word-TV support floor: for n >= 159, u = 3^99 / 2^n < 1/3 => max_w p_n(w) <= 1 / (2 * 3^99).
    require(Q(M_MOD, 1 << 159) < Q(1, 3), "u_159 < 1/3")
    n_lim_162 = ceil_frac((1 - delta_star) * P_ORD)
    require(Q(1) - Q(n_lim_162 - 1, P_ORD) > delta_star, "lim TV floor")
    print(f"  2.2 Limiting-law TV floor (n>=159, max_w p_n(w) <= 1/(2*3^99)): "
          f"TV(p_hat, p_162) <= Delta_* => N >= {fmt_sci_out(Q(n_lim_162), 6, ROUND_FLOOR)}")

    # 2.3 W1 quantization lower bound: W1(lambda_hat_N, lambda) >= (1 - 2N / 3^100)^2 / (8N) for 1 <= N < 3^100 / 2.
    # Find certified lower bound on N needed for (1 - 2N/Q)^2 / (8N) <= W1_opt_162.
    # For N_test = floor(Q_MOD * 999 / 2000), check (1 - 2*N_test/Q)^2 / (8*N_test) > W1_opt_162!
    N_q_test = (Q_MOD * 999) // 2000
    require(2 * N_q_test < Q_MOD, "quantization domain")
    w1_lb_at_test = (Q(1) - Q(2 * N_q_test, Q_MOD)) ** 2 / Q(8 * N_q_test)
    w1_opt_ceil_rat = Q(5448, 1000 * 10**56)
    require(W1_opt_162 < w1_opt_ceil_rat < w1_lb_at_test, "W1 quantization check")
    require(fmt_sci_out(W1_opt_162, 4, ROUND_CEILING) == "5.448e-56", "W1_opt ceiling label")
    print(f"  2.3 W1 quantization floor: at N = floor(0.4995*3^100) >= {fmt_sci_out(Q(N_q_test), 6, ROUND_FLOOR)}, "
          f"W1 >= {fmt_sci_out(w1_lb_at_test, 4, ROUND_FLOOR)} > {fmt_sci_out(W1_opt_162, 4, ROUND_CEILING)} >= W1_opt(162)")

    # 2.4 Lipschitz blindness of shifted law lambda vs unshifted law mu:
    # W1(lambda, U_T) <= 5 / (12 * 3^100); unshifted W1(mu, U_T) >= (1 - 2*pi*4/1000) / (2*pi).
    # Use elementary Archimedes upper bound pi < 22/7 (integral_0^1 x^4(1-x)^4/(1+x^2) dx = 22/7 - pi > 0):
    pi_hi = Q(22, 7)
    w1_shifted_hi = Q(5, 12 * Q_MOD)
    cos_unshifted_lo = Q(1) - Q(2) * pi_hi * Q(4, K)
    w1_unshifted_lo = cos_unshifted_lo / (Q(2) * pi_hi)
    require(cos_unshifted_lo > Q(974, 1000), "cos unshifted")
    require(w1_unshifted_lo > Q(155, 1000), "W1 unshifted")
    print(f"  2.4 Shifted vs unshifted W1: W1(lambda, U_T) <= {fmt_sci_out(w1_shifted_hi, 4, ROUND_CEILING)}, "
          f"while W1(mu, U_T) >= {fmt_dec(w1_unshifted_lo, 6, ROUND_FLOOR)}")

    # 2.5 Explicit Measure-Separation Witness 1: Coarser modulus d_0 = 3^s (0 <= s <= 98).
    # Lift Pi_1^(s) matches U_{3^s} x mu identically on (Z/3^s Z) x T, yet restricts total exponent
    # 2*m(j_0) + r to [0, 2*3^s + 997], giving |S_s| <= 2*3^s + 998 and |A_s| <= 4*3^s + 1996.
    # Verify bijection property of 500 mod 3^99 first:
    require(gcd(500, M_MOD) == 1, "500 coprime to 3^99")
    # Small exact finite sanity check of the lift at Q_small = 3^4, d_small = 3^3, s_small = 2, k_small = 10:
    d_sm, s_sm, k_sm = 27, 9, 10
    u_sm = pow(k_sm // 2, -1, d_sm)
    exps_sm = set()
    coarse_seen = Counter()
    for j0 in range(s_sm):
        m_val = ((k_sm // 2) * j0) % s_sm
        j_star = (u_sm * m_val) % d_sm
        require(j_star % s_sm == j0, "small lift residue")
        require(((k_sm // 2) * j_star) % d_sm == m_val, "small lift target")
        coarse_seen[j_star % s_sm] += 1
        for r in range(k_sm):
            exps_sm.add((k_sm * j_star + r) % (2 * d_sm))
    require(len(coarse_seen) == s_sm and len(exps_sm) <= 2 * s_sm + k_sm - 2, "small lift support")

    # Exact lower bounds for Pi_1^(s) at every claimed broken crossing (with guard g = 1):
    # Pr(E_{n,g}) >= exp(-(n+g)/1000) * (1 - 4 / (1000 * 2^g)).
    print("  2.5 Coarser-modulus measure-separation witnesses Pi_1^(s) (distance 0 on (Z/3^s Z) x T):")
    witness_cases = [
        (98, 162, 80),
        (97, 160, 70),
        (97, 162, 80),
        (96, 159, 50),
        (96, 160, 70),
        (96, 162, 80),
        (95, 158, 25),
        (95, 159, 50),
        (95, 160, 70),
        (95, 162, 80),
        (94, 157, 10),
    ]
    g_w = 1
    for s, n_test, pct_broken in witness_cases:
        e_lo, _ = exp_neg_bounds(Q(n_test + g_w, K), odd_deg=15)
        prob_lo = e_lo * (Q(1) - Q(4, K * (1 << g_w)))
        card_hi = Q(4 * (3**s) + 2 * (K - 2), 1 << n_test)
        tv_lb = prob_lo - card_hi
        true_hi = Q(CC68_ENCLOSURES_E8[n_test][1], 10**8)
        thr = Q(pct_broken, 100)
        sep_lo = tv_lb - true_hi
        require(tv_lb > thr and true_hi < thr, (s, n_test, pct_broken))
        if s == 94 and n_test == 157:
            require(tv_lb > Q(80, 100), "s=94 n=157 breaks all five crossings by n-monotonicity")
        print(f"    s={s} (d0=3^{s}), n={n_test}: TV(p_{n_test}(Pi_0),U)<={fmt_dec(true_hi, 8, ROUND_CEILING)} < {pct_broken}% "
              f"< {fmt_dec(tv_lb, 6, ROUND_FLOOR)} <= TV(p_{n_test}(Pi_1^({s})),U), sep >= {fmt_dec(sep_lo, 6, ROUND_FLOOR)}")

    # 2.6 Explicit Measure-Separation Witness 2: c-bit collapse (lambda_0, lambda_1) for W1 / d_BL.
    # Collapse every block of 2^c consecutive n-bit cells to its first cell:
    # W1(lambda_0, lambda_1) <= (2^c - 1) / 2^n, yet TV(p_n(lambda_1), U_{2^n}) >= 1 - 2^(-c).
    w1_c3_162 = Q(7, 1 << 162)
    tv_c3 = Q(7, 8)
    w1_c1_157 = Q(1, 1 << 157)
    tv_c1 = Q(1, 2)
    require(tv_c3 > Q(80, 100) and tv_c1 > Q(10, 100), "collapse thresholds")
    print(f"  2.6 W1/BL collapse witnesses:")
    print(f"    n=162, c=3: W1(lambda_0,lambda_1) <= {fmt_sci_out(w1_c3_162, 4, ROUND_CEILING)}, "
          f"TV(p_162(lambda_0),U)<=0.79840387 < 0.80 < 0.875000 <= TV(p_162(lambda_1),U)")
    print(f"    n=157, c=1: W1(lambda_0,lambda_1) <= {fmt_sci_out(w1_c1_157, 4, ROUND_CEILING)}, "
          f"TV(p_157(lambda_0),U)<=0.04740865 < 0.10 < 0.500000 <= TV(p_157(lambda_1),U)")

    # 2.7 Feasible named observable inequality: n = 10 short-word TV transfer from W1.
    # For n = 10: V_10(p_10) <= 3*2^10 / (8*3^100) + 1 / (2*3^99) = 385.5 / Q (CC-66 Thm A.1).
    # Taking eta = 1 / (200 * 2^11) and W1 <= 1 / (40000 * 2^11) = 1 / 81920000:
    # |V_10(p_hat) - V_10(p_10)| <= 1/200 + 1/200 + 2/3^100 = 1/100 + 2/3^100,
    # and adding the exact unrounded V_10(p_10) bound before rounding gives
    # V_10(p_hat) <= 1/100 + 775 / (2 * 3^100) < 0.010001.
    n_feas = 10
    v10_lim_hi = Q(3 * (1 << n_feas), 8 * Q_MOD) + Q(1, 2 * M_MOD)
    eta_10 = Q(1, 200 * (1 << (n_feas + 1)))
    w1_req_10 = eta_10 / Q(200)
    require(w1_req_10 == Q(1, 81_920_000), "exact n=10 W1 threshold")
    err_10_hi = w1_req_10 / eta_10 + Q(1 << (n_feas + 1)) * eta_10 + Q(2, Q_MOD)
    v10_abs_hi = err_10_hi + v10_lim_hi
    require(v10_abs_hi == Q(1, 100) + Q(775, 2 * Q_MOD), "exact unrounded absolute V_10 bound")
    require(err_10_hi < v10_abs_hi < Q(10001, 1000000), "feasible n=10 error & absolute bound")

    def w1_quant_lb(N):
        return (Q(1) - Q(2 * N, Q_MOD)) ** 2 / Q(8 * N)

    # Exact quantization floor for exact threshold 1/81920000: crosses between 10239999 and 10240000.
    n_q_exact = 10_240_000
    require(w1_quant_lb(n_q_exact - 1) > w1_req_10 >= w1_quant_lb(n_q_exact), "exact quantization floor at n=10")
    # Exact quantization floor for printed downward-rounded sufficient input 1.220e-8: crosses between 10245901 and 10245902.
    w1_req_10_printed = Q(122, 10**10)
    require(w1_req_10_printed < w1_req_10, "printed n=10 W1 is strictly sufficient")
    require(fmt_sci_out(w1_req_10, 4, ROUND_FLOOR) == "1.220e-8", "printed n=10 W1 label")
    n_q_printed = 10_245_902
    require(w1_quant_lb(n_q_printed - 1) > w1_req_10_printed >= w1_quant_lb(n_q_printed),
            "printed-input quantization floor at n=10")
    print(f"  2.7 Feasible named observable (n=10 short-word TV from W1):")
    print(f"    limiting V_10(p_10) <= {fmt_sci_out(v10_lim_hi, 4, ROUND_CEILING)}")
    print(f"    W1 <= 1/81920000 (sufficient: {fmt_sci_out(w1_req_10, 4, ROUND_FLOOR)}) => "
          f"|V_10(p_hat) - V_10(p_10)| <= {fmt_dec(err_10_hi, 6, ROUND_CEILING)}, "
          f"V_10(p_hat) <= {fmt_dec(v10_abs_hi, 6, ROUND_CEILING)}")
    print(f"    quantization floors: N >= {n_q_exact} (exact 1/81920000), N >= {n_q_printed} (printed 1.220e-8)")


def section_f3_controls():
    """F3: Effective onset formulas and all four negative controls (incl. W1/BL delay and active mutations)."""
    print("SECTION 3: F3 EFFECTIVE ONSET & NEGATIVE CONTROLS")

    # 3.1 Explicit computable onset check for unshifted finite CC-71 TV transfer:
    # TV(p_hat_{n,N}, Push(p)) <= TV(q_hat_{L, floor(N/k)}, p) + (N mod k) / N.
    # Test finite identity & bound on small parameters (k=3, n=2, L=2) with exact arithmetic:
    k_t, n_t, L_t = 3, 2, 2
    width_t = k_t * L_t
    require(k_t - 1 + n_t <= width_t, "read-ahead")
    # Build an explicit 18-bit periodic sequence and check exact complete_blocks + TV contraction:
    bits_18 = [0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0]
    M_t = 5  # 15 complete starts + 2 remainder starts = 17 starts (reads up to bit 17)
    N_t = k_t * M_t + 2
    # Empirical n-word frequencies for kM and N starts:
    def word_val(seq, start, length):
        val = 0
        for off in range(length):
            val = (val << 1) | seq[(start + off) % len(seq)]
        return val

    p_kM = Counter(word_val(bits_18, i, n_t) for i in range(k_t * M_t))
    p_N = Counter(word_val(bits_18, i, n_t) for i in range(N_t))
    q_M = Counter(word_val(bits_18, k_t * j, width_t) for j in range(M_t))
    # Verify exact complete-block pushforward identity:
    for v in range(1 << n_t):
        lhs = Q(p_kM[v], k_t * M_t)
        rhs = Q(0)
        for w, cnt in q_M.items():
            hits = sum(1 for r in range(k_t) if ((w >> (width_t - r - n_t)) & ((1 << n_t) - 1)) == v)
            rhs += Q(cnt, M_t) * Q(hits, k_t)
        require(lhs == rhs, ("complete_blocks", v))
    # Verify TV remainder bound TV(p_N, p_kM) <= R / N:
    tv_rem = Q(1, 2) * sum(abs(Q(p_N[v], N_t) - Q(p_kM[v], k_t * M_t)) for v in range(1 << n_t))
    require(tv_rem <= Q(N_t % k_t, N_t), "TV remainder bound")
    # Verify onset formula N_0 = max(k*M_0, ceil((k-1)/eps_2)):
    N0_example = max(K * 1, ceil_frac(Q(K - 1) / Q(1, 4000)))
    require(N0_example == 3_996_000 and Q(K - 1, N0_example) <= Q(1, 4000), "N0 onset check")
    print(f"  3.1 Finite TV transfer verified (k=3,n=2,L=2, TV_rem={tv_rem} <= {Q(N_t%k_t, N_t)}); "
          f"k=1000 remainder onset N0(1/4000) = {N0_example}")

    # 3.2 Control 1: Omitted offset (periodic 01 at k=2).
    cycle_01 = [Q(pow(2, r, 3), 3) for r in range(2)]
    zeros_01 = [1 if y < Q(1, 2) else 0 for y in cycle_01]
    require(Q(sum(zeros_01), 2) == Q(1, 2) and Q(zeros_01[0], 1) == Q(1), "omitted offset")

    # 3.3 Control 2: Unsupported progression (shift 1/3 on stride 2, and shift 1/3^100 on strides 2 and 3).
    s1_mod3 = {pow(2, i, 3) for i in range(6)}
    s2_mod3 = {pow(2, 2 * i, 3) for i in range(6)}
    require(s1_mod3 == {1, 2} and s2_mod3 == {1}, "stride 2 mod 3")
    # Stride 3 on 3^100: 2^{3i} has order (2*3^99)/3 = 2*3^98 (index 3 subgroup).
    require(pow(2, 3 * (2 * 3**98), Q_MOD) == 1 and pow(2, 3 * (2 * 3**97), Q_MOD) != 1, "stride 3 mod 3^100")

    # 3.4 Control 3: Delayed convergence defeats TV, W1, and d_BL simultaneously!
    # x_H = 2^{-H} / 3 has limiting law nu = (delta_{1/3} + delta_{2/3})/2 (zero model error),
    # yet for N = H, all H iterates lie in (0, 1/6].
    # Unclipped d_T(y, [0, 1/6]) attains global maximum 5/12 at y = 7/12; clipping to 1/3 gives
    # f(y) = min(1/3, d_T(y, [0, 1/6])), which is 1-Lipschitz, 0 on [0, 1/6], and satisfies
    # ||f||_inf = 1/3, f(1/3) = 1/6, f(2/3) = 1/3, yielding:
    #   zero-bit error = 1/2,  W1(lambda_hat_H, nu) >= 1/4,  d_BL(lambda_hat_H, nu) >= 3/16.
    def dist_T(a, b):
        d = (a - b) % Q(1)
        return min(d, Q(1) - d)

    def dist_to_arc_0_sixth(y):
        y = y % Q(1)
        if Q(0) <= y <= Q(1, 6):
            return Q(0)
        return min(dist_T(y, Q(0)), dist_T(y, Q(1, 6)))

    def f_clipped(y):
        return min(Q(1, 3), dist_to_arc_0_sixth(y))

    # Verify global maximum of unclipped distance at 7/12 is 5/12, and clipped f has ||f||_inf = 1/3
    # and is 1-Lipschitz on all piecewise-linear vertices (multiples of 1/12):
    require(dist_to_arc_0_sixth(Q(7, 12)) == Q(5, 12), "unclipped max at 7/12 is 5/12")
    require(f_clipped(Q(7, 12)) == Q(1, 3), "clipped value at 7/12 is 1/3")
    grid_12 = [Q(j, 12) for j in range(12)]
    require(max(f_clipped(y) for y in grid_12) == Q(1, 3), "clipped global sup on vertices")
    for a in grid_12:
        require(Q(0) <= f_clipped(a) <= Q(1, 3), ("clipped range", a))
        for b in grid_12:
            require(abs(f_clipped(a) - f_clipped(b)) <= dist_T(a, b), ("1-Lip", a, b))

    for H in (2, 10, 100):
        pts = [Q(1 << i, 3 * (1 << H)) for i in range(H)]
        require(all(Q(0) < y <= Q(1, 6) and f_clipped(y) == Q(0) for y in pts), ("delay range", H))
        f_at_1_3 = f_clipped(Q(1, 3))
        f_at_2_3 = f_clipped(Q(2, 3))
        require(f_at_1_3 == Q(1, 6) and f_at_2_3 == Q(1, 3), "delay f values")
        w1_delay_lb = (f_at_1_3 + f_at_2_3) / Q(2)
        bl_delay_lb = w1_delay_lb / (Q(1) + Q(1, 3))
        require(w1_delay_lb == Q(1, 4) and bl_delay_lb == Q(3, 16), "delay bounds")
    print("  3.2-3.4 Controls OK: omitted offset (1 vs 1/2), stride 2 ({1} vs {1,2} mod 3) & stride 3 (index 3 mod 3^100), "
          "delayed x_H=2^-H/3 via clipped f=min(1/3,d_T(.,[0,1/6])) (unclipped max 5/12 at 7/12; bit_err=1/2, W1>=1/4, d_BL>=3/16)")


def factors(n):
    p = 2
    while p * p <= n:
        v = 0
        while n % p == 0:
            v += 1
            n //= p
        if v:
            yield p, v
        p += 1
    if n > 1:
        yield n, 1


def section_f4_sixth_family():
    """F4: Sixth signed family (CC-69) audit, active mutation tests, and (00011110)^inf counterexample."""
    print("SECTION 4: F4 SIXTH SIGNED FAMILY (CC-69) & STRIDED CC-71 AUDIT")

    # 4.1 Direct coefficient expansion vs closed form g(n) = (-1)^{[2|n]} 2^{omega(q)} and minus-denominator rewrite.
    limit = 4096
    sf = [True] * (limit + 1)
    for a in range(2, isqrt(limit) + 1):
        for m in range(a * a, limit + 1, a * a):
            sf[m] = False

    direct_plus = [0] * (limit + 1)
    direct_minus = [0] * (limit + 1)
    mutated_minus_neg1 = [0] * (limit + 1)
    mutated_plus_pos = [0] * (limit + 1)
    for d in range(1, limit + 1):
        if not sf[d]:
            continue
        for r in range(1, limit // d + 1):
            n = d * r
            if d % 2 == 1:
                direct_plus[n] += 1 if r % 2 == 1 else -1
                direct_minus[n] += 1
                mutated_minus_neg1[n] += 1
                mutated_plus_pos[n] += 1
            else:
                direct_minus[n] -= 2
                mutated_minus_neg1[n] -= 1

    closed = [0] * (limit + 1)
    for n in range(1, limit + 1):
        fac = dict(factors(n))
        v2 = fac.pop(2, 0)
        omega_odd = len(fac)
        closed[n] = (1 if v2 == 0 else -1) * (1 << omega_odd)
        # Check Ringer Definition 3.1 bounds: |H_2(v)| = 1 <= 2^v, G_p(v) = 2 <= 2^v (v>=1).
        require(abs(1 if v2 == 0 else -1) <= (1 << v2), ("H2 bound", n))
        for p, vp in fac.items():
            require(2 <= (1 << vp), ("Gp bound", p, vp))

    require(direct_plus == direct_minus == closed, "CC-69 coefficient identity")
    require(all(closed[n] != 0 for n in range(1, limit + 1)), "CC-69 zero-free (delta=1)")

    # Active mutation rejection checks:
    first_bad_minus = next(n for n in range(1, limit + 1) if mutated_minus_neg1[n] != closed[n])
    first_bad_sign = next(n for n in range(1, limit + 1) if mutated_plus_pos[n] != closed[n])
    require(first_bad_minus == 2 and first_bad_sign == 2, (first_bad_minus, first_bad_sign))
    require(closed[9] == 2 and not sf[9], "exponent-vs-divisor filter at 9")

    # 4.2 Strict positivity 0 < X_k < 1/2 for all k >= 1 (so X_k = |X_k| = Int.fract X_k, no reflection):
    # At k = 1: X_1 < 1/3 + sum_{j>=1} 1/2^{2j+1} = 1/3 + 1/6 = 1/2; exact prefix lower bound > 1/3.
    x1_upper = Q(1, 3) + Q(1, 8) / (Q(1) - Q(1, 4))
    require(x1_upper == Q(1, 2), "X_1 < 1/2 bound")
    # Check partial sum of odd squarefree d <= 15 at k=1:
    odd_sf_15 = [d for d in range(1, 16, 2) if sf[d]]
    x1_lo = sum(Q(1, (1 << d) + 1) for d in odd_sf_15)
    require(Q(47, 100) < x1_lo < Q(1, 2), "X_1 bracket")

    # 4.3 Read-ahead minimum L for n = 1, 2:
    for k in range(1, 11):
        L_n1 = ceil_div(k - 1 + 1, k)
        L_n2 = ceil_div(k - 1 + 2, k)
        require(L_n1 == 1 and L_n2 == 2, (k, L_n1, L_n2))

    # 4.4 Explicit counterexample (00011110)^inf showing overlapping CC-69 pair bias
    # does NOT imply non-simple-normality in base 4 (stride 2 progression premise is strictly necessary!):
    cyc = [0, 0, 0, 1, 1, 1, 1, 0]
    P_cyc = len(cyc)
    bit_counts = Counter(cyc)
    require(bit_counts[0] == 4 and bit_counts[1] == 4, "fair bits")
    ov_pairs = Counter((cyc[i], cyc[(i + 1) % P_cyc]) for i in range(P_cyc))
    require(ov_pairs[(0, 0)] == 3 and ov_pairs[(0, 1)] == 1
            and ov_pairs[(1, 0)] == 1 and ov_pairs[(1, 1)] == 3, ov_pairs)
    # Aligned base-4 digits (even starts 0, 2, 4, 6):
    aligned_b4 = Counter((cyc[2 * j], cyc[2 * j + 1]) for j in range(P_cyc // 2))
    require(aligned_b4 == Counter({(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): 1}), aligned_b4)

    # 4.5 Exact finite check of the strided CC-71 complete-block identity for arbitrary (k, d, a):
    # For stride d, residue 0 <= a < d, g = gcd(k, d), m = d/g, s = k/g, super-block width km = ds:
    # Check across all (k, d) in {1..4}^2, a < d, n in {1, 2} on an explicit 24-bit periodic word!
    seq24 = [0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0]
    strided_cases = 0
    for k, d in product(range(1, 5), range(1, 5)):
        g = gcd(k, d)
        m = d // g
        s = k // g
        km = k * m
        require(km == d * s, "lcm identity")
        for a in range(d):
            for n in (1, 2):
                L_prime = ceil_div(d * (s - 1) + a + n, km)
                W = km * L_prime
                U = 6  # check U complete super-blocks (s*U progression starts)
                # Direct progression word frequency:
                prog_counts = Counter()
                for t in range(s * U):
                    st = d * t + a
                    val = 0
                    for off in range(n):
                        val = (val << 1) | seq24[(st + off) % len(seq24)]
                    prog_counts[val] += 1
                # Super-block (base 2^{km}) length L_prime aligned frequency:
                sb_counts = Counter()
                for u in range(U):
                    st = km * u
                    w = 0
                    for off in range(W):
                        w = (w << 1) | seq24[(st + off) % len(seq24)]
                    sb_counts[w] += 1
                for v in range(1 << n):
                    lhs = Q(prog_counts[v], s * U)
                    rhs = Q(0)
                    for w, cnt in sb_counts.items():
                        hits = sum(
                            1 for q in range(s)
                            if ((w >> (W - (d * q + a) - n)) & ((1 << n) - 1)) == v
                        )
                        rhs += Q(cnt, U) * Q(hits, s)
                    require(lhs == rhs, ("strided_complete_blocks", k, d, a, n, v))
                strided_cases += 1

    # 4.6 Analytic CC-69 pair bias lower bound p_k >= (1 + exp(-3/k)*(1 - 2/(3k))) / 4 > 1/4 for k = 1..10:
    # For k = 1, 2, 3, 4: h = 3/k can exceed 1 for k=1,2; evaluate exp(-3/k) via (exp(-1/k))^3!
    bias_samples = []
    for k in (1, 2, 3, 4, 10):
        e1_lo, _ = exp_neg_bounds(Q(1, k), odd_deg=15)
        e3_lo = e1_lo ** 3
        p_lb = (Q(1) + e3_lo * (Q(1) - Q(2, 3 * k))) / Q(4)
        require(p_lb > Q(1, 4), ("p_k > 1/4", k))
        bias_samples.append((k, p_lb))

    print(f"  4.1 Coefficients 1..{limit}: plus=minus=closed, zero-free (delta=1); mutations rejected at n={first_bad_minus}")
    print(f"  4.2 Positivity: {fmt_dec(x1_lo, 6, ROUND_FLOOR)} < X_1 < 0.500000 (so 0 < X_k < 1/2 for all k>=1)")
    print("  4.3 Minimal read-ahead L: L=1 for n=1, L=2 for n=2 (all k>=1)")
    print("  4.4 Control (00011110)^inf: bits (1/2,1/2), overlapping pairs (3/8,1/8,1/8,3/8), base-4 aligned (1/4,1/4,1/4,1/4)")
    print(f"  4.5 Strided CC-71 identity verified across all {strided_cases} cases (k,d in 1..4, a<d, n in 1..2)")
    print("  4.6 Analytic pair-bias lower bounds p_k > 1/4: " +
          ", ".join(f"k={k}: >={fmt_dec(lb, 6, ROUND_FLOOR)}" for k, lb in bias_samples))


def main():
    self_audit()
    delta_star = section_baseline()
    W1_opt_162 = section_f1_ledger(delta_star)
    section_f2_obstructions(delta_star, W1_opt_162)
    section_f3_controls()
    section_f4_sixth_family()
    print("ALL CERTIFIED CHECKS PASSED")


if __name__ == "__main__":
    main()
