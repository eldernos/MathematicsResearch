"""Certified exact checks for Phase 81 Wave 3 Repaired Package G (Rates).

Covers:
  - G1: Feasible effective Lambert observable below 10^12 on x = E(2^1000) + 3^(-7)
        at binary word length n = 10, stride 1, target accuracy 1/100 for all N >= N_0;
        explicit five-source error ledger (quantization, missing offsets, discrete
        lattice-gap carry + series truncation, model truncation, incomplete remainders),
        three-regime separation (a) synthetic i.i.d.-block model onset N_0 = 5 * 10^10
        < 10^12 vs (b) conditional effective-equidistribution onset vs (c) unconditional
        Open status + parametric scale checks for Stefan Ringer, "The Erdos-Borwein
        constant and the digits of Lambert series" (Hexagon 2612.01141v1), plus raw
        depth-D cell-TV (1000 <= N <= 10^12) and CC-72 W_1 upper-bound obstructions
        and finite strided CC-71 transfer checks.
  - G2: Primary-source audit of Ding-Li-Zhang (arXiv:2612.11137v2, Yuchen Ding, Huixi Li,
        Zihan Zhang) and OpenAI (25 Sep 2026) for GF-596 section 4: outward rational
        brackets for 1/log 2 and c_DLZ, one-place-left-extended pure-span intervals
        [p_m + k_m - 1, p_m + 2*k_m - 1] and finite dyadic-shell prime-gap excess lemma,
        right-gap orientation and two-sided double-counting negative control, sieve
        support-budget comparison (tau = 1/8 vs tau = 1/16 against Bombieri-Vinogradov
        sigma < 1/2), Lemma 3.3 proof-supplied constant cap, discrepancy control
        (1/2)*delta_0 + (1/2)*lambda, and simple-normality vs full-binary-nonnormality
        separating witness.

Zero assert statements, zero float/complex literals or calls, zero ast.Div nodes;
strict outward decimal rounding (ROUND_FLOOR / ROUND_CEILING) verified back against
exact fractions.Fraction inequalities.
"""

import ast
import json
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def self_audit():
    """Verify statically that this file has zero Assert, Div, or float literals/calls."""
    src = Path(__file__).read_bytes()
    require(b"\r" not in src, "CRLF forbidden in check_rates.py")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Assert), "assert statement forbidden")
        require(not isinstance(node, ast.Div), "raw / operator forbidden; use Q(a, b)")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.Constant):
                require(
                    type(node.right.value) is int and node.right.value >= 0,
                    "negative or non-int constant exponent forbidden",
                )
        if isinstance(node, ast.Constant):
            require(
                type(node.value) in (str, int, bool, bytes, type(None)),
                f"non-exact constant literal: {node.value!r}",
            )
        if isinstance(node, ast.Name):
            require(
                node.id not in ("float", "complex", "eval", "exec"),
                f"forbidden identifier: {node.id}",
            )


def qdiv(a, b):
    """Exact rational quotient a / b for int or Fraction arguments."""
    qa = a if isinstance(a, Q) else Q(a)
    qb = b if isinstance(b, Q) else Q(b)
    require(qb != 0, "division by zero")
    return Q(qa.numerator * qb.denominator, qa.denominator * qb.numerator)


def ceil_div(a, b):
    require(b > 0, "positive denominator required")
    return -((-a) // b)


def ceil_frac(x):
    return ceil_div(x.numerator, x.denominator)


def floor_frac(x):
    return x.numerator // x.denominator


def isqrt_frac_bounds(x, scale_bits=60):
    """Certified exact rational bracket [lo, hi] for sqrt(x) with x >= 0."""
    require(x >= 0, "nonnegative argument required")
    if x == 0:
        return Q(0), Q(0)
    num = x.numerator << (2 * scale_bits)
    den = x.denominator
    q_lo = num // den
    q_hi = ceil_div(num, den)
    s_lo = isqrt(q_lo)
    s_hi = isqrt(q_hi)
    if s_hi * s_hi < q_hi:
        s_hi += 1
    lo = Q(s_lo, 1 << scale_bits)
    hi = Q(s_hi, 1 << scale_bits)
    require(lo * lo <= x <= hi * hi, "sqrt bracket failed")
    return lo, hi


def ln2_bounds(terms=40):
    """Exact rational bracket [lo, hi] for ln(2) via ln(2) = 2 * sum_{m>=0} 1/((2m+1)*3^(2m+1))."""
    s = Q(0)
    p3 = 3
    for m in range(terms):
        s += Q(2, (2 * m + 1) * p3)
        p3 *= 9
    # Tail geometric bound: 2 / ((2*terms + 1) * 3^(2*terms + 1)) * (1 / (1 - 1/9)) = 9/4 * first omitted.
    rem = Q(9, 4 * (2 * terms + 1) * p3)
    lo = s
    hi = s + rem
    require(Q(693147180559, 10**12) < lo < hi < Q(693147180561, 10**12), "ln2 sanity")
    return lo, hi


def ln10_bounds(terms=50):
    """Exact rational bracket for ln(10) = 3*ln(2) + ln(5/4), ln(5/4) = 2*atanh(1/9)."""
    l2_lo, l2_hi = ln2_bounds(terms)
    s = Q(0)
    p9 = 9
    for m in range(terms):
        s += Q(2, (2 * m + 1) * p9)
        p9 *= 81
    rem = Q(81, 40 * (2 * terms + 1) * p9)
    return 3 * l2_lo + s, 3 * l2_hi + s + rem


def exp_neg_bounds(h, odd_deg=25):
    """Exact alternating-series bracket [lo, hi] for exp(-h) when 0 < h <= 1."""
    require(0 < h <= 1 and odd_deg % 2 == 1, "exp_neg_bounds domain")
    s = Q(1)
    term = Q(1)
    for idx in range(1, odd_deg + 1):
        term = -qdiv(term * h, idx)
        s += term
    lo = s
    hi = s - term
    require(0 < lo < hi < 1, "exp_neg_bounds ordering")
    return lo, hi


def pow_frac_bounds(x, exp_n, scale_bits=80):
    """Certified outward dyadic bracket [lo, hi] for x**exp_n (x >= 0, exp_n >= 0)."""
    require(x >= 0 and exp_n >= 0, "pow_frac_bounds domain")
    s_den = 1 << scale_bits
    base_lo = (x.numerator << scale_bits) // x.denominator
    base_hi = ceil_div(x.numerator << scale_bits, x.denominator)
    res_lo = s_den
    res_hi = s_den
    n_rem = exp_n
    while n_rem > 0:
        if n_rem & 1:
            res_lo = (res_lo * base_lo) >> scale_bits
            res_hi = ceil_div(res_hi * base_hi, s_den)
        n_rem >>= 1
        if n_rem > 0:
            base_lo = (base_lo * base_lo) >> scale_bits
            base_hi = ceil_div(base_hi * base_hi, s_den)
    return Q(res_lo, s_den), Q(res_hi, s_den)


def exp_neg_large_upper(x):
    """Certified upper bound on exp(-x) for positive rational x via outward 10^-6 bracket on exp(-1)."""
    require(x > 0, "positive x required")
    _, e1_raw = exp_neg_bounds(Q(1), odd_deg=19)
    e1_hi = Q(ceil_div(e1_raw.numerator * (10**6), e1_raw.denominator), 10**6)
    require(e1_raw <= e1_hi < Q(367881, 10**6), "e1_hi sanity")
    n_whole = floor_frac(x)
    frac = x - Q(n_whole)
    if frac == 0:
        f_hi = Q(1)
    else:
        _, f_raw = exp_neg_bounds(frac, odd_deg=19)
        f_hi = Q(ceil_div(f_raw.numerator * (10**6), f_raw.denominator), 10**6)
        require(f_raw <= f_hi, "f_hi sanity")
    return (e1_hi**n_whole) * f_hi


def fmt_dec(x, digits, rounding):
    """Format exact Fraction x with strict outward decimal rounding."""
    require(rounding in (ROUND_FLOOR, ROUND_CEILING), "invalid rounding mode")
    scale = 10**digits
    num = x.numerator * scale
    den = x.denominator
    q = num // den if rounding == ROUND_FLOOR else ceil_div(num, den)
    with localcontext() as ctx:
        ctx.prec = max(80, len(str(abs(q))) + 12)
        d = Decimal(q).scaleb(-digits)
    if rounding == ROUND_FLOOR:
        require(Q(q, scale) <= x, "fmt_dec floor verification failed")
    else:
        require(Q(q, scale) >= x, "fmt_dec ceiling verification failed")
    return format(d, f".{digits}f")


def fmt_sci_out(x, sig_digits, rounding):
    """Format positive Fraction x in scientific notation with strict outward rounding."""
    require(x > 0 and rounding in (ROUND_FLOOR, ROUND_CEILING), "fmt_sci_out args")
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
    m = qdiv(x, 10**e) if e >= 0 else x * Q(10 ** (-e))
    require(1 <= m < 10, "mantissa range")
    scale = 10 ** (sig_digits - 1)
    num = m.numerator * scale
    den = m.denominator
    if rounding == ROUND_FLOOR:
        q = num // den
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10 ** (-e)))
        require(bound <= x, "fmt_sci_out floor check failed")
    else:
        q = ceil_div(num, den)
        if q == 10 * scale:
            q //= 10
            e += 1
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10 ** (-e)))
        require(bound >= x, "fmt_sci_out ceiling check failed")
    lead = q // scale
    frac = q % scale
    return f"{lead}.{frac:0{sig_digits - 1}d}e{e:+d}"


def build_retained_marks(cut, q_grid):
    """Exact Phase 72 / CC-68 lower-rounded odd mark distribution."""
    weights = {1: q_grid}
    for p in range(2, cut + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        factor = {}
        power = 1
        for a in range(1, 42):
            power *= p
            if power > p * q_grid:
                break
            odd = a // (a & -a)
            factor[odd] = factor.get(odd, 0) + (q_grid * (p - 1)) // power
        nxt = {}
        for x_val, wx in weights.items():
            for y_val, wy in factor.items():
                if x_val * y_val <= 127:
                    nxt[x_val * y_val] = nxt.get(x_val * y_val, 0) + (wx * wy) // q_grid
        weights = nxt
    weights = {x_val: (v * (cut - 1)) // cut for x_val, v in weights.items() if v >= 10**5}
    require(9995 * q_grid < 10000 * sum(weights.values()) <= 10000 * q_grid, "mark mass")
    require(weights[1] * 100 > q_grid * 67 and weights[3] * 100 > q_grid * 14, "mark 1 and 3")
    return weights


def sweep_one_jump(k_stretch, m_mod, n_len, guard, weights, q_grid):
    """Exact integer event-sweep quadrature for ||f_nu||_*, ||f_{nu*P0}||_*, ||f_nu + h f_{nu*P0}||_*."""
    t = n_len + guard
    d_circle = 3 << t
    w_box = (3 * m_mod) << guard
    b_mass = sum(weights.values())
    events = {0: [0, 0], d_circle: [0, 0]}

    def add(lane, right, weight):
        whole, rem = divmod(w_box, d_circle)
        end = right % d_circle
        start = (end - rem) % d_circle
        events[0][lane] += (whole + int(start > end)) * weight
        events.setdefault(start, [0, 0])[lane] += weight
        events.setdefault(end, [0, 0])[lane] -= weight

    for root in (1 << t, 2 << t):
        add(0, root, 1)
        for col in range(1, t + 1):
            for mark_a, count in weights.items():
                add(1, root + ((3 * m_mod * mark_a) << (t - col)), count)

    h0 = h1 = x_pos = check0 = check1 = pure = single = pair = 0
    for y_pos, (c0, c1) in sorted(events.items()):
        length = y_pos - x_pos
        v0 = d_circle * h0 - 2 * w_box
        v1 = d_circle * h1 - 2 * w_box * b_mass * t
        pure += length * max(0, v0)
        single += length * max(0, v1)
        pair += length * max(0, k_stretch * q_grid * v0 + v1)
        check0 += length * v0
        check1 += length * v1
        h0 += c0
        h1 += c1
        x_pos = y_pos
    require(check0 == 0 and check1 == 0, "zero signed area check failed")
    base = 2 * w_box * d_circle
    g_norm = Q(pure, base)
    r_rem = min(w_box % d_circle, (-w_box) % d_circle)
    require(
        g_norm == Q(r_rem * (max(0, d_circle - 3 * r_rem) + max(0, 2 * d_circle - 3 * r_rem)), 3 * d_circle * w_box),
        "closed-form pure-grid norm mismatch",
    )
    require(single <= b_mass * t * pure, "mixture contraction failed")
    return g_norm, Q(single, base * t * q_grid), Q(pair, base * k_stretch * q_grid)


def enclose_word_tv(k_stretch, m_mod, n_len, guard, weights, q_grid):
    """Certified outward enclosure [lo, hi] for limiting n-bit word TV V_n."""
    h = Q(n_len + guard, k_stretch)
    theta_lo, theta_hi = exp_neg_bounds(h, odd_deg=15)
    g_norm, one_norm, center_norm = sweep_one_jump(k_stretch, m_mod, n_len, guard, weights, q_grid)
    deficit = Q(q_grid - sum(weights.values()), q_grid)
    two_plus = Q(1) - theta_lo * (Q(1) + h)
    require(0 <= two_plus <= 1, "two_plus range")
    err = theta_hi * h * deficit * g_norm + two_plus * (one_norm + deficit * g_norm) + Q(1, 2 * m_mod)
    lo = max(Q(0), theta_lo * center_norm - err - Q(4, k_stretch << guard))
    hi = min(Q(1), theta_hi * center_norm + err)
    require(0 <= lo <= hi <= 1, "V_n enclosure order")
    return lo, hi, g_norm


def section_g1_spec_and_enclosures(cfg):
    """Section 1: Verify low-modulus observable x = E(2^1000) + 3^(-7) and crossing margins."""
    k = cfg["stretch_k"]
    j = cfg["shift_three_exp_j"]
    q_mod = 3**j
    m_mod = 3 ** (j - 1)
    p_ord = 2 * m_mod
    d_res = p_ord // gcd(p_ord, k)

    require(q_mod == 2187 and m_mod == 729 and p_ord == 1458 and d_res == 729, "j=7 constants")
    require(pow(2, p_ord, q_mod) == 1, "ord full")
    require(pow(2, p_ord // 2, q_mod) != 1 and pow(2, p_ord // 3, q_mod) != 1, "ord minimal")
    require(pow(2, k, 3) == 1 and (pow(2, k, 9) - 1) % 3 == 0 and (pow(2, k, 9) - 1) % 9 != 0, "v_3(2^1000-1)=1")

    q_grid = cfg["sweep_grid_Q"]
    cut = cfg["sweep_prime_cut"]
    guard = cfg["sweep_guard"]
    weights = build_retained_marks(cut, q_grid)

    enclosures = {}
    for n_len in cfg["sweep_lengths"]:
        lo, hi, g_norm = enclose_word_tv(k, m_mod, n_len, guard, weights, q_grid)
        enclosures[n_len] = (lo, hi, g_norm)

    for n_len in range(8, 14):
        require(enclosures[n_len][1] < enclosures[n_len + 1][0], f"strict step at n={n_len}")

    crossings = [(10, 10), (25, 11), (50, 12), (70, 13), (80, 13)]
    crossing_margins = {}
    for pct, n_cross in crossings:
        alpha = Q(pct, 100)
        pred_hi = enclosures[n_cross - 1][1]
        curr_lo = enclosures[n_cross][0]
        require(pred_hi < alpha < curr_lo, f"crossing {pct}% at n={n_cross} failed")
        crossing_margins[(pct, n_cross)] = (alpha - pred_hi, curr_lo - alpha, min(alpha - pred_hi, curr_lo - alpha))

    eps_target = Q(cfg["target_accuracy_num"], cfg["target_accuracy_den"])
    n_obs = cfg["word_len_n"]
    require(n_obs == 10 and eps_target == Q(1, 100), "target observable spec")
    margin_10pct = crossing_margins[(10, 10)][2]
    require(eps_target < margin_10pct, "eps_target must certify 10% crossing at n=10")
    model_width_10 = enclosures[10][1] - enclosures[10][0]

    print("SECTION 1: G1 OBSERVABLE SPECIFICATION & LIMITING ENCLOSURES")
    print(f"  series: x = E(2^{k}) + 1/3^{j}, Q = 3^{j} = {q_mod}, ord_Q(2) = {p_ord}, block modulus d = {d_res}")
    print(f"  observable: V_{n_obs}(p_hat_{{{n_obs},N}}) on stride {cfg['stride']} (offset {cfg['stride_offset']}), "
          f"target TV(p_hat_{{{n_obs},N}}, p_{n_obs}) <= {fmt_dec(eps_target, 4, ROUND_FLOOR)} for ALL N >= N_0")
    for n_len in cfg["sweep_lengths"]:
        lo, hi, _ = enclosures[n_len]
        print(f"  n={n_len:2d}: V_n in [{fmt_dec(lo, 8, ROUND_FLOOR)}, {fmt_dec(hi, 8, ROUND_CEILING)}] "
              f"(width <= {fmt_dec(hi - lo, 8, ROUND_CEILING)})")
    for (pct, n_cross), (g_below, g_above, g_min) in crossing_margins.items():
        print(f"  crossing {pct:2d}% at n={n_cross:2d}: pred_gap >= {fmt_dec(g_below, 8, ROUND_FLOOR)}, "
              f"cross_gap >= {fmt_dec(g_above, 8, ROUND_FLOOR)}, margin >= {fmt_dec(g_min, 8, ROUND_FLOOR)}")
    print(f"  n=10 10%-crossing margin Delta_10% >= {fmt_dec(margin_10pct, 8, ROUND_FLOOR)} > 0.0100 "
          f"(model enclosure width <= {fmt_dec(model_width_10, 8, ROUND_CEILING)})")
    return weights, q_grid, enclosures, margin_10pct


def section_g1_error_ledger(cfg, enclosures):
    """Section 2: Charge all 5 error sources explicitly + verify strided / missing-offset controls."""
    k = cfg["stretch_k"]
    j = cfg["shift_three_exp_j"]
    q_mod = 3**j
    m_mod = 3 ** (j - 1)
    p_ord = 2 * m_mod
    d_res = 729
    n_obs = cfg["word_len_n"]
    depth_d = cfg["quant_depth_D"]
    eps_target = Q(cfg["target_accuracy_num"], cfg["target_accuracy_den"])

    # 1. Quantization / discrete support lower bounds at j=7, n=10 attached to exact criteria:
    #    - mod-729 aligned-phase TV <= 0.01: M >= ceil(0.99 * 729) = 722 blocks (N >= 722,000);
    #    - predecessor 9-bit empirical uniformity TV < 0.10: N > 0.90 * 2^9 => N >= 461 starts;
    #    - TV approximation (<= 0.01) of n >= 12 limiting law (atoms <= 1/1458): N >= ceil(0.99 * 1458) = 1444 starts.
    m_ba314_j7 = ceil_frac((Q(1) - eps_target) * d_res)
    n_ba314_j7 = k * m_ba314_j7
    require(m_ba314_j7 == 722 and n_ba314_j7 == 722000, "j=7 phase-TV floor")
    n_word_pred9 = floor_frac(Q(90, 100) * (1 << 9)) + 1
    require(n_word_pred9 == 461, "n=9 uniformity support floor")
    n_lim_n12 = ceil_frac((Q(1) - eps_target) * p_ord)
    require(n_lim_n12 == 1444, "n>=12 limiting-law support floor")

    # 2. Discrete lattice-gap directed-carry & finite-series truncation check:
    # Read-ahead requires k - 1 + n = 1009 <= D = 1025 => residual depth m_res = 16.
    m_res = depth_d - (k - 1 + n_obs)
    require(m_res == 16, "residual carry depth")
    # Let d = 2^(-D) = 2^(-1025) and Q = 2187 (odd).
    # Lifting y_hat_u by floor loss in [0, d) plus scaled series tail in (0, 2^(-2000)) < d/Q:
    two_k = 1 << k
    require(two_k < (two_k - 1) ** 2, "series geometric prefactor < 1")
    require((1 << depth_d) * q_mod < (1 << (2 * k)), "scaled series tail < 2^(-2000) < d / Q = 2^(-1025) / 2187")
    require(q_mod % 2 == 1, "Q = 2187 odd")
    # Verify across all 729 aligned phases a in H_aligned that (2^D * a) mod Q != 0, so the positive gap
    # from y_hat + a/Q to any depth-D mesh boundary is an integer multiple of d/Q that is NEVER an integer
    # multiple of d; hence gap >= d forces gap >= d + d/Q > floor_loss + series_tail, even across wrap at 1.
    h_aligned = [a for a in range(1, q_mod) if a % 3 == 1]
    require(len(h_aligned) == d_res, "|H_aligned| = 729")
    two_d_mod_q = pow(2, depth_d, q_mod)
    require(all((two_d_mod_q * a) % q_mod != 0 for a in h_aligned), "lattice gap non-multiple of d on H_aligned")
    carry_emp_mean = Q(3, 1 << m_res) + Q(1, d_res)
    carry_mod_bias = Q(1, 1 << m_res) + Q(1, d_res)
    carry_double_collar = carry_emp_mean + carry_mod_bias
    require(carry_double_collar == Q(1, 1 << 14) + Q(2, 729), "double collar exact identity")
    carry_bl_collar = Q(8, 1 << m_res) + Q(1, d_res)

    # 3. Missing-offsets error & pure-grid unsupported-stride negative controls:
    # Full set S_off = {0,...,999} gives identical tables (E_off = 0); proper nonempty S_off gives
    # convex mixture with weight |S_off|/1000 and E_off(S_off) <= 1 - |S_off|/1000.
    # Pure-grid control: direct binning of 1458 unit phases vs 729 even-start phases (stride 2) at n=10:
    u_10 = Q(m_mod, 1 << n_obs)  # 729 / 1024
    g_full_10 = enclosures[10][2]
    require(g_full_10 == Q(64015, 373248), "exact full pure-grid TV at n=10")
    g_even_10 = Q(1) - u_10  # 295 / 1024
    require(g_even_10 == Q(295, 1024), "exact stride-2 pure-grid TV at n=10")
    stride2_jump = g_even_10 - g_full_10
    require(stride2_jump == Q(87025, 746496) and stride2_jump > Q(11, 100), "pure-grid stride-2 jump > 0.11")
    ord_stride3 = p_ord // gcd(p_ord, 3)
    require(ord_stride3 == 486 and p_ord // ord_stride3 == 3, "stride-3 subgroup index 3")

    # 4. Incomplete-block and incomplete-phase-cycle errors at M0 = 5 * 10^7 (N0 = 5 * 10^10):
    m0 = cfg["model_onset_M0"]
    n0 = k * m0
    require(m0 == 50_000_000 and n0 == 50_000_000_000 < cfg["budget_cap_N"], "N0 < 10^12")
    err_inc_block = Q(k - 1, n0)
    err_phase_cycle = Q(d_res - 1, m0)

    # 5. Model truncation error (already pre-charged in V_10^lo, V_10^hi):
    err_model_trunc = enclosures[10][1] - enclosures[10][0]

    print("SECTION 2: G1 FIVE-SOURCE ERROR LEDGER & STRIDE / OFFSET CONTROLS")
    print(f"  [1] support floors at j=7: phase-TV M >= {m_ba314_j7} (N >= {n_ba314_j7}), "
          f"9-bit uniformity N >= {n_word_pred9}, n>=12 law-TV N >= {n_lim_n12} (all << 10^12)")
    print(f"  [2] missing-offsets bound: E_off(S_off) = 0 for S_off={{0..999}} and <= 1 - |S_off|/{k} for proper nonempty S_off; "
          f"pure-grid stride-2 control at n=10 jumps from {fmt_dec(g_full_10, 8, ROUND_CEILING)} "
          f"to {fmt_dec(g_even_10, 8, ROUND_FLOOR)} (exact jump 87025/746496 >= {fmt_dec(stride2_jump, 8, ROUND_FLOOR)}); "
          f"stride-3 phase order = {ord_stride3} (index 3 in {p_ord})")
    print(f"  [3] discrete lattice-gap carry + series truncation (D={depth_d}, m_res={m_res}, R_ser=M+2, tail<d/2187): "
          f"quantized-table collar <= {carry_double_collar.numerator}/{carry_double_collar.denominator} "
          f"<= {fmt_dec(carry_double_collar, 8, ROUND_CEILING)} "
          f"(eta-BL single collar <= {fmt_dec(carry_bl_collar, 8, ROUND_CEILING)})")
    print(f"  [4] model truncation width at n=10: V_10^hi - V_10^lo <= {fmt_dec(err_model_trunc, 8, ROUND_CEILING)} "
          f"(pre-charged in Delta_10%)")
    print(f"  [5] incomplete remainders at N_0={n0}: binary block <= 999/N_0 <= {fmt_dec(err_inc_block, 8, ROUND_CEILING)}, "
          f"mod-729 phase cycle <= 728/M_0 <= {fmt_dec(err_phase_cycle, 8, ROUND_CEILING)}")
    return carry_double_collar, err_inc_block, err_phase_cycle


def verify_cell_tv_obstruction(k, d_res, depth_d, m_samples, weights, q_grid):
    """Certified lower bound on probability-TV (M >= 1) via conditional Bernoulli injectivity mod 2^D.

    Let E = {1 <= i <= D : S_i in {0, 1}}. Conditional on (E, (S_i)_{i notin E}, c),
    (S_i)_{i in E} are i.i.d. Bernoulli(q_tilde) and floor(2^D * {Y + c}) mod 2^D maps {0,1}^E
    injectively into Z / 2^D Z (for either independent shift c on the 729-phase aligned coset
    or the 1458-phase unit mixture). Hence on {|E| >= e_min and R_1 >= r}, every realizing support
    element has conditional probability <= (1 / d_res) * q_tilde^r * (1 - q_tilde)^(e_min - r).
    """
    require(m_samples >= 1, "probability-TV floor requires M >= 1 (M=0 gives half-l1 = 1/2)")
    e_lo, e_hi = exp_neg_bounds(Q(1, k), odd_deg=15)
    p_u1_lo = Q(weights[1], q_grid)
    p_s0_lo = e_lo
    p_s0_hi = e_hi
    p_s1_lo = qdiv(p_u1_lo * e_lo, k)
    p_u1_hi = Q(1) - Q(weights[3], q_grid)
    p_s1_hi = qdiv(p_u1_hi * e_hi, k)

    p_bad_hi = Q(1) - p_s0_lo - p_s1_lo
    require(0 < p_bad_hi < Q(1, 2500), "p_bad_hi sanity")

    q_tilde_lo = qdiv(p_s1_lo, p_s0_hi + p_s1_hi)
    q_tilde_hi = qdiv(p_s1_hi, p_s0_lo + p_s1_lo)
    require(0 < q_tilde_lo < q_tilde_hi < Q(1, 2), "q_tilde in (0, 1/2)")

    b_max = max(12, depth_d // 500)
    e_min = depth_d - b_max
    one_m_bad = Q(1) - p_bad_hi
    cdf_bad_lo = Q(0)
    for j_bad in range(b_max + 1):
        p_j_lo, _ = pow_frac_bounds(p_bad_hi, j_bad)
        q_j_lo, _ = pow_frac_bounds(one_m_bad, depth_d - j_bad)
        cdf_bad_lo += Q(comb(depth_d, j_bad)) * p_j_lo * q_j_lo
    prob_too_many_bad = Q(1) - cdf_bad_lo

    best_lb = Q(0)
    best_r = 0
    one_m_p = Q(1) - p_s1_lo
    cdf_hi = Q(0)
    for r in range(1, min(20, e_min + 1)):
        _, p_t_hi = pow_frac_bounds(p_s1_lo, r - 1)
        _, q_t_hi = pow_frac_bounds(one_m_p, depth_d - (r - 1))
        term_prev_hi = Q(comb(depth_d, r - 1)) * p_t_hi * q_t_hi
        cdf_hi += term_prev_hi
        tail_r_lo = Q(1) - cdf_hi
        event_prob_lo = tail_r_lo - prob_too_many_bad
        if event_prob_lo > 0:
            _, qt_r_hi = pow_frac_bounds(q_tilde_hi, r)
            _, one_m_qt_hi = pow_frac_bounds(Q(1) - q_tilde_lo, e_min - r)
            atom_hi = qdiv(qt_r_hi * one_m_qt_hi, d_res)
            tv_lb = event_prob_lo - Q(m_samples) * atom_hi
            if tv_lb > best_lb:
                best_lb = tv_lb
                best_r = r
    return best_lb, best_r


def section_g1_regimes_and_ringer(cfg, ringer_meta, weights, q_grid, carry_double_collar, err_inc_block, err_phase_cycle):
    """Section 3: Separate (a) model rate, (b) conditional premise, (c) unconditional Open + Ringer audit."""
    k = cfg["stretch_k"]
    j = cfg["shift_three_exp_j"]
    q_mod = 3**j
    n_obs = cfg["word_len_n"]
    eps_target = Q(cfg["target_accuracy_num"], cfg["target_accuracy_den"])
    m0 = cfg["model_onset_M0"]
    n0 = k * m0

    ringer_title = ringer_meta["title"]
    require(
        ringer_title == "The Erd\u0151s\u2013Borwein constant and the digits of Lambert series",
        "Ringer primary title mismatch",
    )

    # --- Regime (a): Synthetic i.i.d.-block model experiment (M_0 = 5*10^7, N_0 = 5*10^10 < 10^12) ---
    # Synthetic score table reads 1000 local offsets per independent draw Y_u ~ mu and allows up to 999
    # remainder starts arbitrary scores (distinct from one shared-column doubling orbit or deterministic x).
    sqrt_m0_lo, _ = isqrt_frac_bounds(Q(m0), scale_bits=60)
    exp_tv_hi = qdiv(16, sqrt_m0_lo)
    t_mc = Q(cfg["mcdiarmid_t_num"], cfg["mcdiarmid_t_den"])
    t_amb = Q(cfg["amb_t_num"], cfg["amb_t_den"])

    total_model_err = carry_double_collar + 2 * err_phase_cycle + exp_tv_hi + t_mc + t_amb + err_inc_block
    require(total_model_err < eps_target, "Model (a) total all-prefix error must be < 0.01")

    def tail_sum_upper(m_start, t_val):
        u = 2 * t_val * t_val
        require(0 < u < Q(1, 100), "small exponent step")
        denom_lo = u * (Q(1) - qdiv(u, 2))
        num_hi = exp_neg_large_upper(Q(m_start) * u)
        return qdiv(num_hi, denom_lo)

    fail_prob_hi = tail_sum_upper(m0, t_mc) + tail_sum_upper(m0, t_amb)
    require(fail_prob_hi < Q(1, 10**160), "all-prefix failure probability tiny")

    # --- Hidden Obstruction 1: Raw depth-D cell-TV fails for EVERY 1000 <= N <= 10^12 (1 <= M <= 10^9) ---
    m_cap = cfg["budget_cap_N"] // k  # 10^9 aligned blocks for 1000 <= N <= 10^12
    unphased_l2_lb, unphased_l2_r = verify_cell_tv_obstruction(k, 1, 2 * k, m_cap, weights, q_grid)
    require(unphased_l2_lb > eps_target, "unphased L=2 super-block cell TV must exceed 0.01 for 1000<=N<=10^12")
    cell_tv_floors = {}
    for d_test in cfg["cell_tv_test_depths"]:
        lb, r_witness = verify_cell_tv_obstruction(k, 729, d_test, m_cap, weights, q_grid)
        require(lb > eps_target, f"raw cell TV at D={d_test} must exceed 0.01 for 1000<=N<=10^12")
        cell_tv_floors[d_test] = (lb, r_witness)

    # --- Hidden Obstruction 2: CC-72 Prop 2.1 optimized W_1 UPPER-BOUND threshold at j=7, n=10 ---
    # Threshold for CC-72 upper bound 2^((n+3)/2) * sqrt(W_1) + 2/Q <= 0.01 is W_1 <= (0.01 - 2/2187)^2 / 8192.
    # Under assumed fluctuation calibration W_1 = 1/(4*sqrt(N)) (not claiming optimality or an actual orbital W_1 lower bound),
    # that upper-bound threshold requires N >= 615,550,329,780,259 > 10^12.
    rem_w1 = eps_target - Q(2, q_mod)
    require(rem_w1 > 0, "positive W_1 slack at j=7")
    w1_req = qdiv(rem_w1 * rem_w1, 1 << (n_obs + 3))
    n_w1_model = ceil_frac(qdiv(1, 16 * w1_req * w1_req))
    require(n_w1_model == 615550329780259 and n_w1_model > cfg["budget_cap_N"], "calibrated W_1 bound > 10^12")

    # --- Regime (b): Conditional EffPush(M_0^push, eps_eq, eps_amb) with eps_eq + eps_amb <= 0.006 ---
    eps_eq_cond = Q(6, 1000)
    eps_inc_cond = Q(1, 1000)
    n_rem_cond = ceil_frac(qdiv(k - 1, eps_inc_cond))
    require(n_rem_cond == 999000, "remainder threshold")
    total_cond_err = carry_double_collar + eps_eq_cond + eps_inc_cond
    require(total_cond_err < eps_target, "Conditional (b) budget < 0.01")

    checked_strided = verify_finite_strided_identities()
    require(checked_strided == 126, "expected 126 finite strided checks")

    # --- Regime (c): Unconditional Open status, Ringer 2612.01141v1 scale check & delayed control ---
    # 1. Ringer Theorem E.1 / Prop. E.2 (two_point_estimate.tex lines 119-123, 439):
    #    Requires L large with A_0 >= 1000, W >= 10, tau = 1/(1200*W) <= 1/12000, L^(A_0) <= (log X)/3.
    #    For X <= 10^12: (log X)/3 <= (12*ln 10)/3 < 10 < 2^1000, so no large L applies; formally forcing
    #    1 <= L < 2 gives J = floor(log L / (1200*W)) = 0 blocks.
    ln10_lo, ln10_hi = ln10_bounds(30)
    log_x_lo = 12 * ln10_lo
    log_x_cap_hi = 12 * ln10_hi
    require(qdiv(log_x_cap_hi, 3) < Q(10), "(log 10^12)/3 < 10")
    tau_ringer_max = Q(1, 1200 * cfg["ringer_W_graph"])
    l2_lo, l2_hi = ln2_bounds(30)
    require(floor_frac(tau_ringer_max * l2_hi) == 0, "Ringer J=0 for 1 <= L < 2")

    # 2. Low-frequency cap ratio w / L_0 in proof of Prop. 3.4 (sections/correlation.tex lines 115-123):
    #    At X = 10^12, rigorously prove 3 < log(log(10^12)) < 4 by comparing an UPPER bound on e^3 to
    #    log_x_lo and a LOWER bound on e^4 to log_x_cap_hi!
    e_lo_1, e_hi_1 = exp_neg_bounds(Q(1), odd_deg=19)
    exp1_lo = qdiv(1, e_hi_1)
    exp1_hi = qdiv(1, e_lo_1)
    require(exp1_hi**3 < log_x_lo < log_x_cap_hi < exp1_lo**4, "e^3 < log(10^12) < e^4 => 3 < log log(10^12) < 4")
    # Wherever 3 <= lambda = log log X < 4 (in particular at X = 10^12), L_0 = lambda^(1/4) < sqrt(2),
    # while e < 3 => log(3) > 1 => nu = log(lambda) > 1 => w = ceil(nu^2) >= 2 => w / L_0 > sqrt(2) > 1.4142.
    require(exp1_hi < Q(3), "e < 3 => log(3) > 1 => w >= 2 on 3 <= log log X < 4")
    _, sqrt2_hi = isqrt_frac_bounds(Q(2), scale_bits=40)
    w_over_l0_lo = qdiv(2, sqrt2_hi)
    require(w_over_l0_lo > Q(14142, 10000), "w / L_0 > 1.4142 at X = 10^12")
    # Contrast smaller scale X = exp(exp(2)) (lambda = 2): nu = ln(2) in (0, 1) => w = ceil((ln 2)^2) = 1
    # and L_0 = 2^(1/4), so (w / L_0)^4 = 1/2 < 1 (hence no blanket claim w/L_0 > 1 holds for all X <= 10^12).
    require(ceil_frac(l2_lo * l2_lo) == 1 and ceil_frac(l2_hi * l2_hi) == 1, "at X=exp(exp(2)), w=1 and w/L_0=2^(-1/4)<1")

    # 3. Delayed-convergence control at H = 10^12: x_H = 2^(-H) / 3
    h_delay = cfg["delay_H"]
    require(h_delay == 10**12, "H = 10^12 control")

    def d_torus_arc(y):
        y_mod = y - Q(floor_frac(y))
        if Q(0) <= y_mod <= Q(1, 6):
            return Q(0)
        return min(y_mod - Q(1, 6), Q(1) - y_mod)

    sup_grid = max(min(Q(1, 3), d_torus_arc(Q(m, 12))) for m in range(13))
    require(d_torus_arc(Q(7, 12)) == Q(5, 12) and sup_grid == Q(1, 3), "clipped sup = 1/3")
    f_13 = min(Q(1, 3), d_torus_arc(Q(1, 3)))
    f_23 = min(Q(1, 3), d_torus_arc(Q(2, 3)))
    w1_delay = qdiv(f_13 + f_23, 2)
    dbl_delay = qdiv(w1_delay, Q(1) + Q(1, 3))
    require(w1_delay == Q(1, 4) and dbl_delay == Q(3, 16), "delay W1 and dBL bounds")

    print("SECTION 3: G1 THREE-REGIME SEPARATION, HIDDEN OBSTRUCTIONS & RINGER AUDIT")
    print(f"  (a) Synthetic i.i.d.-block model rate (1000 offsets/draw + mod-729 cycle): M_0 = {m0}, N_0 = {n0} < 10^12; "
          f"all-prefix total error <= {fmt_dec(total_model_err, 8, ROUND_CEILING)} < 0.0100, "
          f"tail union failure prob <= {fmt_sci_out(fail_prob_hi, 4, ROUND_CEILING)}")
    print(f"  [Obstruction 1a] unphased L=2 (D=2000) finite_cc71_tv_transfer RHS at ANY x, ANY 1000<=N<=10^12: "
          f"TV >= {fmt_dec(unphased_l2_lb, 6, ROUND_FLOOR)} > 0.01 (witness r={unphased_l2_r} unit marks)")
    for d_test, (lb, r_wit) in cell_tv_floors.items():
        print(f"  [Obstruction 1b] phased depth-D={d_test} joint cell TV at ANY 1000<=N<=10^12: "
              f"TV >= {fmt_dec(lb, 6, ROUND_FLOOR)} > 0.01 (witness r={r_wit} unit marks)")
    print(f"  [Obstruction 2] CC-72 optimized W_1 upper bound at j=7, n=10 needs W_1 <= {fmt_sci_out(w1_req, 5, ROUND_FLOOR)}; "
          f"assumed W_1=1/(4*sqrt(N)) calibration gives N >= {n_w1_model} (> 10^12)")
    print(f"  (b) Conditional EffPush(M_0^push, eps_eq, eps_amb): eps_eq + eps_amb <= 0.0060 & N_rem = {n_rem_cond} "
          f"gives total <= {fmt_dec(total_cond_err, 8, ROUND_CEILING)} < 0.0100 for all N >= N_0 "
          f"(verified finite strided/pushed transfer across {checked_strided} exact cases)")
    print(f"  (c) Unconditional status: OPEN. Recorded source audit (Ringer 2612.01141v1, Thm F.19/3.6/E.1, preprint v1): "
          f"Theorem E.1 has no large L at X<=10^12 (forcing 1<=L<2 gives J=0), and at X=10^12 Prop. 3.4 cap "
          f"(correlation.tex) has w/L_0 >= {fmt_dec(w_over_l0_lo, 4, ROUND_FLOOR)} > 1 (vs w=1, w/L_0=2^(-1/4)<1 at X=exp(exp(2))); "
          f"delayed x_H at H=10^12 forces W_1>={w1_delay}, d_BL>={dbl_delay}")


def verify_finite_strided_identities():
    """Verify exact finite pushed CC-71 TV, missing-offset bound (including S = range s_off), and strided transfer."""
    bits_pat = [0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1]
    period = len(bits_pat)

    def bit_at(idx):
        return bits_pat[idx % period]

    def word_at_bin(n_len, start):
        val = 0
        for off in range(n_len):
            val = (val << 1) | bit_at(start + off)
        return val

    count = 0
    for k in (2, 3, 4):
        for d_str in (1, 2, 3, 4):
            g = gcd(k, d_str)
            m_sup = d_str // g
            s_off = k // g
            k_sup = k * m_sup
            for a_off in range(min(d_str, 2)):
                for n_len in (1, 2, 3):
                    max_need = d_str * (s_off - 1) + a_off + n_len
                    l_sup = ceil_div(max_need, k_sup)
                    require(max_need <= k_sup * l_sup, "super-block read-ahead")
                    for t_total in (s_off + 1, 3 * s_off + 2):
                        u_blocks = t_total // s_off
                        rem_t = t_total % s_off
                        require(u_blocks >= 1, "at least one super-block")

                        q_hat = {}
                        for u_idx in range(u_blocks):
                            w_code = word_at_bin(k_sup * l_sup, k_sup * u_idx)
                            q_hat[w_code] = q_hat.get(w_code, Q(0)) + Q(1, u_blocks)

                        p_ref = {}
                        for u_idx in range(period):
                            w_code = word_at_bin(k_sup * l_sup, k_sup * u_idx)
                            p_ref[w_code] = p_ref.get(w_code, Q(0)) + Q(1, period)

                        emp_T = [Q(0)] * (1 << n_len)
                        emp_complete = [Q(0)] * (1 << n_len)
                        for t_idx in range(t_total):
                            v_code = word_at_bin(n_len, d_str * t_idx + a_off)
                            emp_T[v_code] += Q(1, t_total)
                            if t_idx < s_off * u_blocks:
                                emp_complete[v_code] += Q(1, s_off * u_blocks)

                        def push_table(tab, kept_q):
                            out = [Q(0)] * (1 << n_len)
                            n_kept = len(kept_q)
                            for w_code, prob in tab.items():
                                for q_idx in kept_q:
                                    shift = k_sup * l_sup - (d_str * q_idx + a_off + n_len)
                                    v_code = (w_code >> shift) & ((1 << n_len) - 1)
                                    out[v_code] += qdiv(prob, n_kept)
                            return out

                        all_q = list(range(s_off))
                        pushed_emp = push_table(q_hat, all_q)
                        pushed_ref = push_table(p_ref, all_q)
                        require(emp_complete == pushed_emp, "strided_complete_blocks exact identity failed")

                        tv_emp_ref = qdiv(sum(abs(emp_T[v] - pushed_ref[v]) for v in range(1 << n_len)), 2)
                        tv_pushed_core = qdiv(sum(abs(pushed_emp[v] - pushed_ref[v]) for v in range(1 << n_len)), 2)
                        tv_raw_cells = qdiv(
                            sum(abs(q_hat.get(w, Q(0)) - p_ref.get(w, Q(0))) for w in set(q_hat) | set(p_ref)),
                            2,
                        )
                        rem_bound = Q(rem_t, t_total)
                        require(tv_pushed_core <= tv_raw_cells, "pushed TV <= raw cell TV")
                        require(tv_emp_ref <= tv_pushed_core + rem_bound, "finite strided pushed TV bound failed")

                        # Full-set edge case S = range s_off (complement empty; charge 0):
                        tv_full = qdiv(sum(abs(pushed_emp[v] - push_table(q_hat, all_q)[v]) for v in range(1 << n_len)), 2)
                        require(tv_full == Q(0) == Q(1) - Q(len(all_q), s_off), "full-offset edge case failed")

                        # Proper nonempty subset case when s_off >= 2:
                        if s_off >= 2:
                            sub_q = list(range(s_off - 1))
                            pushed_sub = push_table(q_hat, sub_q)
                            tv_miss = qdiv(sum(abs(pushed_emp[v] - pushed_sub[v]) for v in range(1 << n_len)), 2)
                            require(tv_miss <= Q(1) - Q(len(sub_q), s_off), "missing-offset TV bound failed")
                        count += 1
    return count


def sieve_primes_upto(limit):
    is_p = bytearray([1]) * (limit + 1)
    is_p[0] = is_p[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if is_p[p]:
            is_p[p * p : limit + 1 : p] = bytearray(len(range(p * p, limit + 1, p)))
    return [i for i, flag in enumerate(is_p) if flag]


def block_len_b2(n):
    require(n >= 1, "positive n")
    return n.bit_length()


def section_g2_audit(cfg):
    """Section 4: G2 primary-source audit, GF-596 extended intervals, dyadic gap-sum lemma, sieve budgets & controls."""
    dlz_authors = cfg["primary_sources"]["ding_li_zhang_2026"]["authors_primary_tex"]
    require(dlz_authors == "Yuchen Ding; Huixi Li; Zihan Zhang", "DLZ v2 verified author list")

    l2_lo, l2_hi = ln2_bounds(40)
    lam_bin_lo = qdiv(1, l2_hi)
    lam_bin_hi = qdiv(1, l2_lo)

    c_val = Q(cfg["dlz_C"])
    require(c_val == Q(2), "DLZ C=2 specialization")
    mult_lo = c_val - lam_bin_hi  # lower bound on 2 - 1/log 2
    mult_hi = c_val - lam_bin_lo  # upper bound on 2 - 1/log 2
    require(Q(557304959110, 10**12) < mult_lo < mult_hi < Q(557304959113, 10**12), "2 - 1/log 2 bracket")

    # 1. Single-shell GF-596 multiplier (1/2)*(2 - 1/log 2) vs multi-shell dyadic sum (1 - 2^(-R))*(2 - 1/log 2):
    shell_table = []
    for r_shells in cfg["dyadic_shells_tested"]:
        weight = Q((1 << r_shells) - 1, 1 << r_shells)
        shell_table.append((r_shells, weight, weight * mult_lo, weight * mult_hi))
    require(shell_table[0][1] == Q(1, 2) and shell_table[-1][1] == Q(63, 64), "dyadic weights")

    # 2. Verify GF-596 one-place-left-extended pure-span intervals [p_m + k_m - 1, p_m + 2*k_m - 1]
    #    and finite dyadic-shell gap-excess lemma on primes up to diagnostic X = 10^5:
    primes = sieve_primes_upto(cfg["diagnostic_prime_cutoff_X"] + 200)
    x_diag = cfg["diagnostic_prime_cutoff_X"]
    m_cnt = sum(1 for p in primes if p <= x_diag)
    total_pure_excess = 0
    for idx in range(m_cnt):
        gap = primes[idx + 1] - primes[idx]
        k2 = block_len_b2(primes[idx])
        total_pure_excess += max(0, gap - (k2 + 1))

    # Exact GF-596 eq. (4.1) uncovered count in [1, X] against [lo_m, hi_m] = [p_m + k_m - 1, p_m + 2*k_m - 1]:
    active_m = sum(1 for p in primes if p + block_len_b2(p) - 1 <= x_diag)
    lo_0 = primes[0] + block_len_b2(primes[0]) - 1
    hi_last = primes[active_m - 1] + 2 * block_len_b2(primes[active_m - 1]) - 1
    interior_ext_excess = 0
    interior_pure_active = 0
    for idx in range(active_m - 1):
        g_m = primes[idx + 1] - primes[idx]
        km = block_len_b2(primes[idx])
        km1 = block_len_b2(primes[idx + 1])
        lo_next = primes[idx + 1] + km1 - 1
        hi_curr = primes[idx] + 2 * km - 1
        ext_ex = max(0, lo_next - 1 - hi_curr)
        require(ext_ex == max(0, g_m - (km + 1) + (km1 - km)), "GF-596 interior excess formula mismatch")
        interior_ext_excess += ext_ex
        interior_pure_active += max(0, g_m - (km + 1))
    uncovered_x_diag = (lo_0 - 1) + interior_ext_excess + max(0, x_diag - hi_last)
    len_jump_delta = interior_ext_excess - interior_pure_active
    require(
        uncovered_x_diag == 12769 and total_pure_excess == 12760 and 0 <= len_jump_delta == 7 <= block_len_b2(x_diag) - 1,
        "GF-596 (4.1)-(4.2) check at X=100000 failed",
    )

    disjoint_indices = set()
    lemma_rhs = 0
    shell_hits = []
    for r in range(1, 6):
        lo_x = x_diag >> r
        hi_x = x_diag >> (r - 1)
        g_r = 4
        q_r = [
            idx
            for idx in range(m_cnt)
            if lo_x < primes[idx] <= hi_x and (primes[idx + 1] - primes[idx]) - (block_len_b2(primes[idx]) + 1) >= g_r
        ]
        require(disjoint_indices.isdisjoint(q_r), "dyadic left-endpoint index shells must be disjoint")
        disjoint_indices.update(q_r)
        lemma_rhs += len(q_r) * g_r
        shell_hits.append((r, len(q_r), len(q_r) * g_r))
    require(total_pure_excess >= lemma_rhs > 0, "finite dyadic-shell gap-excess lemma failed")

    # 3. Orientation & double-counting negative control on consecutive prime quadruple:
    chain_witness = None
    for a in range(m_cnt - 3):
        p0, p1, p2, p3 = primes[a], primes[a + 1], primes[a + 2], primes[a + 3]
        g01, g12, g23 = p1 - p0, p2 - p1, p3 - p2
        if min(g01, g12, g23) >= 22:
            true_three_gap_excess = (
                max(0, g01 - (block_len_b2(p0) + 1))
                + max(0, g12 - (block_len_b2(p1) + 1))
                + max(0, g23 - (block_len_b2(p2) + 1))
            )
            naive_two_sided = (
                max(0, g01 - (block_len_b2(p1) + 1))
                + max(0, g12 - (block_len_b2(p1) + 1))
                + max(0, g12 - (block_len_b2(p2) + 1))
                + max(0, g23 - (block_len_b2(p2) + 1))
            )
            right_only_q = max(0, g12 - (block_len_b2(p1) + 1)) + max(0, g23 - (block_len_b2(p2) + 1))
            if naive_two_sided > true_three_gap_excess:
                chain_witness = (p0, p1, p2, p3, true_three_gap_excess, right_only_q, naive_two_sided)
                break
    require(chain_witness is not None, "expected 4-prime two-sided double-count witness")
    require(chain_witness[5] <= chain_witness[4] < chain_witness[6], "right-only valid vs two-sided overcount")

    # 4. Sieve divisor-support budget comparison (OpenAI tau=1/8 vs Ding-Li-Zhang tau=1/16):
    #    DLZ Cor 5.1 evaluates E[theta(n) Z^2], E[theta(n) U] (with U = sum_a D_G(n,a)^2 Z_a(n)^2), and
    #    E[theta(n) Z^4] sharing the central theta(n), so tau=1/16 suffices to keep 4*tau = 1/4 < 1/2.
    tau_oai = Q(cfg["tau_openai"][0], cfg["tau_openai"][1])
    tau_dlz = Q(cfg["tau_dlz"][0], cfg["tau_dlz"][1])
    require(tau_oai == Q(1, 8) and tau_dlz == Q(1, 16), "tau values")
    bv_limit = Q(1, 2)
    unmarked_limit = Q(1)
    require(2 * tau_oai < bv_limit and 4 * tau_oai < unmarked_limit and 6 * tau_oai < unmarked_limit, "OAI budgets")
    require(not (4 * tau_oai < bv_limit), "tau=1/8 does not satisfy strict BV < 1/2 for 4-factor marked moments")
    require(2 * tau_dlz < bv_limit and 4 * tau_dlz < bv_limit, "DLZ tau=1/16 suffices for BV < 1/2 on 4 factors")

    # 5. Proof-supplied constant cap from Lemma 3.3 / section 7.3 (c(2) <= 1/4 for that choice, NOT a population ceiling):
    c2_proof_ceiling = Q(1, 4)
    c_dlz_ceiling = qdiv(c2_proof_ceiling, 2) * mult_hi
    two_c_dlz_ceiling = c2_proof_ceiling * mult_hi
    require(c_dlz_ceiling < two_c_dlz_ceiling < Q(14, 100) < Q(1, 2), "proof-supplied 2*c_DLZ << 1/2")

    # 6. Discrepancy control nu_ctrl = (1/2)*delta_0 + (1/2)*lambda_T (shows D^- >= uncov > 0, NOT D^- = 1)
    #    and simple-normality separating witness w_sep = (000010111011)^infty:
    for length_l in range(1, 9):
        zero_cyl_mass = Q(1, 2) + Q(1, 1 << (length_l + 1))
        zero_cyl_excess = zero_cyl_mass - Q(1, 1 << length_l)
        require(zero_cyl_mass > Q(1, 2) and zero_cyl_excess <= Q(1, 2), "1/2*delta_0 + 1/2*lambda discrepancy <= 1/2 < 1")

    w_sep = cfg["separating_periodic_word"]
    per = len(w_sep)
    zeros_1 = sum(1 for ch in w_sep if ch == "0")
    ones_1 = sum(1 for ch in w_sep if ch == "1")
    require(per == 12 and Q(zeros_1, per) == Q(1, 2) and Q(ones_1, per) == Q(1, 2), "fair single bits")
    runs_0000 = sum(1 for i in range(per) if all(w_sep[(i + r) % per] == "0" for r in range(4)))
    freq_0000 = Q(runs_0000, per)
    disc_lb = freq_0000 - Q(1, 16)
    require(freq_0000 == Q(1, 12) > Q(1, 16) and disc_lb == Q(1, 48) > 0, "0000 excess > 0")

    print("SECTION 4: G2 PRIMARY-SOURCE AUDIT (DING-LI-ZHANG v2 & OPENAI 2026) AND CONTROLS")
    print(f"  lambda_bin = 1/log(2) in [{fmt_dec(lam_bin_lo, 12, ROUND_FLOOR)}, {fmt_dec(lam_bin_hi, 12, ROUND_CEILING)}]")
    print(f"  C=2 excess factor (2 - 1/log 2) in [{fmt_dec(mult_lo, 12, ROUND_FLOOR)}, {fmt_dec(mult_hi, 12, ROUND_CEILING)}]")
    print(f"  dyadic shell multipliers (1 - 2^-R)*(2 - 1/log 2): "
          f"R=1 (GF-596) >= {fmt_dec(shell_table[0][2], 9, ROUND_FLOOR)}, "
          f"R=6 >= {fmt_dec(shell_table[-1][2], 9, ROUND_FLOOR)}, "
          f"limit R->inf >= {fmt_dec(mult_lo, 9, ROUND_FLOOR)}")
    print(f"  GF-596 extended intervals [p_m+k_m-1, p_m+2*k_m-1] & dyadic-shell check (diagnostic X={x_diag}): "
          f"|G_X(2)|={uncovered_x_diag}, pure excess={total_pure_excess} (len-jump={len_jump_delta}) >= "
          f"5-shell disjoint lower bound {lemma_rhs} (shells={shell_hits})")
    p0, p1, p2, p3, true_ex, right_ex, naive_ex = chain_witness
    print(f"  orientation / double-count control on primes ({p0},{p1},{p2},{p3}): "
          f"right-only sum={right_ex} <= true 3-gap excess={true_ex} < naive two-sided sum={naive_ex} (OVERCOUNT)")
    print(f"  sieve support budgets vs BV < 1/2: OpenAI tau=1/8 gives (2*tau={2*tau_oai}, 4*tau={4*tau_oai} [not < 1/2], "
          f"6*tau={6*tau_oai} unmarked); DLZ tau=1/16 suffices for central-theta(n) U & Z^4 (2*tau={2*tau_dlz}, 4*tau={4*tau_dlz} < 1/2)")
    print(f"  Lemma 3.3 proof-supplied cap: c(2) <= 1/4 => c_DLZ <= {fmt_dec(c_dlz_ceiling, 6, ROUND_CEILING)} "
          f"(2*c_DLZ <= {fmt_dec(two_c_dlz_ceiling, 6, ROUND_CEILING)}) << 1/2; 1/2*delta_0+1/2*lambda has D^-=1/2<1; "
          f"periodic ({w_sep})^inf has bit freq (1/2, 1/2) yet f(0000) = {freq_0000} > 1/16 (D^- >= {disc_lb})")


def main():
    self_audit()
    here = Path(__file__).resolve().parent
    inputs_bytes = here.joinpath("inputs.json").read_bytes()
    require(b"\r" not in inputs_bytes, "CRLF forbidden in inputs.json")
    cfg = json.loads(inputs_bytes.decode("utf-8"))

    weights, q_grid, enclosures, _ = section_g1_spec_and_enclosures(cfg["g1_observable"])
    carry_collar, err_inc, err_phase = section_g1_error_ledger(cfg["g1_observable"], enclosures)
    section_g1_regimes_and_ringer(
        cfg["g1_observable"],
        cfg["g2_audit"]["primary_sources"]["ringer_2026"],
        weights,
        q_grid,
        carry_collar,
        err_inc,
        err_phase,
    )
    section_g2_audit(cfg["g2_audit"])
    print("ALL PACKAGE G CHECKS PASSED (ZERO ASSERTS, ZERO FLOATS, ZERO RAW DIVISIONS).")


if __name__ == "__main__":
    main()
