"""Zero-float exact arithmetic verifier for Phase 99 Track C (Opposite Norms & Norm -2).

Uses Python standard library exact integer, Fraction, and integer-square-root arithmetic only.
Independently checks:
  [1] Four-tier norm hierarchy and quadratic integer arithmetic (D = 2, 34, 3, 219, 7)
  [2] Formal conjugate-Laurent identities, C0 search-free quartic identity, and C1 autocorrelation
  [3] All 30 original steered examples (15 for D = 34, 15 for D = 3, N = 5..32) by Lucas trace
      recurrences and direct dyadic isqrt orbit bracketing (measuring both D_N and D_N^*)
  [4] C0-blind reconciliation: minimal denominator d = 3, search-free quartic steering (N = 5..9),
      unsteered q = 1 concentration, and negative non-monic -sqrt(34)/2
  [5] C1-blind star-discrepancy challenge (-S_r vs +S_r) on horizons 5,6,7,8,9,12,16,24,32,
      negative non-monic Q(sqrt(3)) sources, rational norm-(-2) denominator witness Q(sqrt(219))
      (d = 25), and GF-697 s4 slot bijection with four synthetic requests at N = 5..8
  [6] Seven fail-closed negative controls (time-4 sign with |12| and opposite side, time-4 scale,
      unmatched norms, odd-parity guard r_must_be_odd, inadequate frequency m, conjugating without
      reversing Y, reversing Y without conjugating). Stdout is UTF-8 with LF line endings.
"""

import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from math import comb, gcd, isqrt
from pathlib import Path
import sys


def emit(line=""):
    sys.stdout.buffer.write((str(line) + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


class Failure(Exception):
    pass


def require(condition, label):
    if not condition:
        raise Failure(label)


def reject(label, fn, *args):
    try:
        fn(*args)
    except Failure as exc:
        require(exc.args == (label,), f"unexpected_rejection:{exc.args}!={(label,)}")
        return
    raise Failure(f"accepted_bad_input:{label}")


def audit_zero_float_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename="verify.py")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise Failure("float_literal_forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise Failure("float_call_forbidden")


# Quadratic ring Z[sqrt(D)] arithmetic: elements are pairs (a, b) representing a + b*sqrt(D).
def q_conj(x):
    return (x[0], -x[1])


def q_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q_mul(D, x, y):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q_norm(D, x):
    return x[0] * x[0] - D * x[1] * x[1]


def q_trace(x):
    return 2 * x[0]


def q_pow(D, x, k):
    require(k >= 0, "neg_exp")
    acc, cur = (1, 0), x
    while k:
        if k & 1:
            acc = q_mul(D, acc, cur)
        cur = q_mul(D, cur, cur)
        k >>= 1
    return acc


# Linear second-order Lucas trace recurrence W_{n+2} = t1 * W_{n+1} - W_n by matrix doubling.
def pair_seq(t1, s0, s1, n):
    require(n >= 0, "neg_index")
    if n == 0:
        return s0
    # Advance companion matrix [[t1, -1], [1, 0]]^n applied to [s1, s0]^T (or iterative doubling).
    m00, m01, m10, m11 = 1, 0, 0, 1
    a00, a01, a10, a11 = t1, -1, 1, 0
    k = n - 1
    while k:
        if k & 1:
            m00, m01, m10, m11 = (
                m00 * a00 + m01 * a10,
                m00 * a01 + m01 * a11,
                m10 * a00 + m11 * a10,
                m10 * a01 + m11 * a11,
            )
        a00, a01, a10, a11 = (
            a00 * a00 + a01 * a10,
            a00 * a01 + a01 * a11,
            a10 * a00 + a11 * a10,
            a10 * a01 + a11 * a11,
        )
        k >>= 1
    return m00 * s1 + m01 * s0


def trace_elem_unit_pow(D, elem, unit, n):
    """Compute Tr(elem * unit^n) via second-order integer recurrence only."""
    require(q_norm(D, unit) == 1, "unit_norm_not_one")
    t1 = q_trace(unit)
    s0 = q_trace(elem)
    s1 = q_trace(q_mul(D, elem, unit))
    return pair_seq(t1, s0, s1, n)


# Exact floor of t * (p0 + s * sqrt(D)) / den using integer square roots only.
def floor_scaled_quad(p0, s, D, den, t):
    require(den > 0 and t != 0 and s in (-1, 1), "bad_quad_spec")
    require(isqrt(D) ** 2 < D, "square_radicand")
    rad = isqrt(D * t * t)
    signed_rad = rad if (s * t > 0) else (-rad - 1)
    return (p0 * t + signed_rad) // den


def fract_in_edge(p0, s, D, den, mult, width, side):
    """Exact zero-float test for {mult * x} in (0, 1/width) ('init'), (1 - 1/width, 1) ('term'),
    or either ('both'), where x = (p0 + s*sqrt(D))/den is irrational."""
    require(mult != 0 and width >= 2, "bad_edge_params")
    cell = floor_scaled_quad(p0, s, D, den, mult * width) % width
    if side == "init":
        return cell == 0
    if side == "term":
        return cell == width - 1
    if side == "both":
        return cell == 0 or cell == width - 1
    raise Failure("bad_side")


def steer_quartic(p0, s, D, den, coeff4, width, side, cap=200000):
    for q in range(1, cap + 1):
        if fract_in_edge(p0, s, D, den, coeff4 * (q ** 4), width, side):
            return q
    raise Failure("steer_cap_exhausted")


def orbit_enclosure(p0, s, D, den, b, n, digest=None):
    """Propagate open dyadic brackets (lo/2^P, hi/2^P) for b^i * x across 0 <= i < n,
    asserting unambiguous integer floors and computing outward-rounded D_N and D_N^*."""
    require(b >= 2 and n >= 1, "orbit_domain")
    prec = (n + 1) * b.bit_length() + 96
    scale = 1 << prec
    lower = floor_scaled_quad(p0, s, D, den, scale)
    whole, rem, width = 0, lower, 1
    rows = []
    for i in range(n):
        carry, rem = divmod(rem, scale)
        whole += carry
        require(rem + width <= scale, "ambiguous_orbit_floor")
        if i < 3 or whole.bit_length() < 512:
            require(whole == floor_scaled_quad(p0, s, D, den, b ** i), "direct_floor_mismatch")
        if digest is not None:
            raw = whole.to_bytes(whole.bit_length() // 8 + 1, "big", signed=True)
            digest.update(len(raw).to_bytes(4, "big") + raw)
        rows.append((rem, rem + width))
        if i + 1 < n:
            whole *= b
            rem *= b
            width *= b
    lows = sorted(r[0] for r in rows)
    highs = sorted(r[1] for r in rows)
    plus_lo = max(j * scale - n * x for j, x in enumerate(highs, 1))
    plus_hi = max(j * scale - n * x for j, x in enumerate(lows, 1))
    minus_lo = max(n * x - j * scale for j, x in enumerate(lows))
    minus_hi = max(n * x - j * scale for j, x in enumerate(highs))
    ext_num = (plus_lo + minus_lo, plus_hi + minus_hi)
    star_num = (max(plus_lo, minus_lo), max(plus_hi, minus_hi))
    return rows, scale, ext_num, star_num


def ppm_str(num_pair, denom):
    lo, hi = num_pair
    lo_ppm = (lo * 1_000_000) // denom
    hi_ppm = -((-hi * 1_000_000) // denom)
    return f"{lo_ppm}..{hi_ppm}"


def classify_arc(row, scale, inv_radius):
    lo, hi = row
    if hi * inv_radius <= scale:
        return "+"
    if (scale - lo) * inv_radius <= scale:
        return "-"
    require(lo * inv_radius >= scale and (scale - hi) * inv_radius >= scale, "uncertain_arc_edge")
    return "."


# Sparse Laurent arithmetic over Z[sqrt(D)].
def laurent_mul(D, p, q):
    out = defaultdict(lambda: (0, 0))
    for j, cj in p.items():
        for k, ck in q.items():
            out[j + k] = q_add(out[j + k], q_mul(D, cj, ck))
    return {e: c for e, c in out.items() if c != (0, 0)}


def laurent_conj_rev(p):
    return {-e: q_conj(c) for e, c in p.items()}


def laurent_conj_no_rev(p):
    return {e: q_conj(c) for e, c in p.items()}


def laurent_rev_no_conj(p):
    return {-e: c for e, c in p.items()}


def check_conjugate_reflection(p):
    for e, c in p.items():
        require(p.get(-e, (0, 0)) == q_conj(c), "reflection_violation")


# Stage [1]: Four-tier norm hierarchy and field arithmetic.
def stage1_norm_hierarchy():
    # Tier 1: Non-maximal order Z[2*sqrt(2)] vs maximal O_K = Z[sqrt(2)].
    require(q_norm(2, (1, 1)) == -1, "sqrt2_unit_norm_minus1")
    require(all((a * a) % 8 != 7 for a in range(8)), "order_Z_2sqrt2_no_norm_minus1")

    # Tier 2: Q(sqrt(34)) has O_K = Z[sqrt(34)], no norm -1 unit, but rational norm -1 elements.
    require(34 % 4 == 2, "34_mod_4")
    u34 = (35, 6)
    require(q_norm(34, u34) == 1, "u34_norm_1")
    for b in range(1, 6):
        require(isqrt(34 * b * b + 1) ** 2 != 34 * b * b + 1, "u34_not_minimal_plus")
        require(isqrt(34 * b * b - 1) ** 2 != 34 * b * b - 1, "u34_neg_pell_small")
    require(isqrt(34 * 36 - 1) ** 2 != 34 * 36 - 1, "u34_neg_pell_6")
    require(isqrt(17) ** 2 != 17, "sqrt17_irrational")
    # d = 2 excluded mod 4; d = 3 minimal (5 + sqrt(34)), d = 5 second (3 + sqrt(34)).
    require(q_norm(34, (5, 1)) == -9 and q_norm(34, (3, 1)) == -25, "sqrt34_denom_norms")
    require(
        all((a * a - 34 * b * b) % 8 != 4 or ((a % 2 == 0) and (b % 2 == 0))
            for a in range(8) for b in range(8)),
        "d2_reduces_to_d1_sqrt34",
    )

    # Tier 3a: Q(sqrt(3)) has no rational norm -1 element, integral norm -2 element 1 + sqrt(3).
    require(all((a * a + c * c) % 3 != 0 or (a % 3 == 0 and c % 3 == 0)
                for a in range(3) for c in range(3)), "sqrt3_no_rational_norm_minus1")
    u3, t3 = (2, 1), (1, 1)
    require(q_norm(3, u3) == 1 and q_norm(3, t3) == -2, "sqrt3_unit_and_norm_minus2")
    require(q_mul(3, t3, t3) == (4, 2), "pi3_sq_eq_2u")

    # Tier 3b: Q(sqrt(219)) has no rational norm -1 and no integral norm -1 or +-2.
    # Norm +1 occurs: 1 and 74 + 5*sqrt(219) both satisfy  a^2 - 219 b^2 = 1.
    # The rational witness t = (13 + sqrt(219))/5 has field norm -2 (d = 25 clears 1, t, h).
    require(219 % 4 == 3 and 219 % 3 == 0, "219_mod_12")
    u219 = (74, 5)
    require(q_norm(219, (1, 0)) == 1, "one_norm_1")
    require(q_norm(219, u219) == 1, "u219_norm_1")
    require(74 * 74 - 219 * 5 * 5 == 1, "u219_norm_explicit")
    for b in range(1, 5):
        for delta in (-2, -1, 1, 2):
            val = 219 * b * b + delta
            require(val < 0 or isqrt(val) ** 2 != val, "u219_small_norm_witness")
    for delta in (-2, -1, 2):
        val = 219 * 25 + delta
        require(isqrt(val) ** 2 != val, "u219_b5_norm_witness")
    # Rational norm -2: (13 + sqrt(219))/5 -> d=25, d*t = 65 + 5*sqrt(219), d*h = 194 + 13*sqrt(219).
    t219_rat = (Fraction(13, 5), Fraction(1, 5))
    require(t219_rat[0] ** 2 - 219 * (t219_rat[1] ** 2) == Fraction(-2, 1), "sqrt219_rational_norm_minus2")
    require(gcd(194, gcd(13, 25)) == 1 and q_norm(219, (194, 13)) == 25 * 25, "sqrt219_h_norm_1")

    # Tier 4: Q(sqrt(7)) has neither rational norm -1 nor rational norm -2 (mod 7 descent).
    for a in range(7):
        for r in range(7):
            require((a * a + r * r) % 7 != 0 or (a == 0 and r == 0), "sqrt7_no_norm_minus1")
            require((a * a + 2 * r * r) % 7 != 0 or (a == 0 and r == 0), "sqrt7_no_norm_minus2")

    emit("[1] NORM_HIERARCHY_OK tiers=4 D_checked=2,34,3,219,7 u34=35+6s34 u3=2+s3 u219=74+5s219")


# Stage [2]: Formal Laurent constant terms, search-free quartic R(X), and C1 autocorrelation.
def c0_poly(alpha, d_int, m):
    return {1: alpha, -1: q_conj(alpha), m: (d_int, 0), -m: (d_int, 0)}


def c1_g_scaled(d_int, dt, dh):
    return {0: (d_int, 0), 1: dt, 2: dh}


def c1_poly(d_int, dt, dh, m):
    return {
        1: (d_int, 0),
        m + 1: dt,
        2 * m + 1: dh,
        -1: (d_int, 0),
        -(m + 1): q_conj(dt),
        -(2 * m + 1): q_conj(dh),
    }


def expected_c0_central(d_int, i):
    if i % 4 != 0:
        return 0
    s = i // 2
    r = s // 2
    return (d_int ** i) * comb(i, s) * ((-1) ** r) * comb(s, r)


def expected_c1_central(d_int, i):
    if i % 4 != 0:
        return 0
    s = i // 2
    r = s // 2
    return (d_int ** i) * comb(i, s) * comb(s, r)


def expected_c1_lead_neg(d_int, i):
    """Exact leading negative-power coefficient (e_star, d_{-e_star}) of P(Z)^i for 1 <= i < m."""
    if i % 2 == 1:
        b = (i - 1) // 2
        return 1, (d_int ** i) * comb(i, b + 1) * comb(b, b // 2)
    b = (i - 2) // 2
    if b % 2 == 0:
        q = b // 2
        return 2, (d_int ** i) * comb(i, b + 2) * comb(2 * q + 1, q)
    q = (b - 1) // 2
    return 2, 4 * (d_int ** i) * comb(i, b + 2) * comb(2 * q + 1, q)


def stage2_formal_identities():
    # 2a. C0 on D = 34 for both (3+sqrt(34), 5) and (5+sqrt(34), 3), m = 10.
    for alpha, d_int, exp4 in (((3, 1), 5, -7500), ((5, 1), 3, -972)):
        p = c0_poly(alpha, d_int, 10)
        cur = {0: (1, 0)}
        for i in range(10):
            check_conjugate_reflection(cur)
            c0 = cur.get(0, (0, 0))
            require(c0 == (expected_c0_central(d_int, i), 0), f"c0_central_mismatch:{d_int}:{i}")
            if i == 4:
                require(c0 == (exp4, 0), "c0_time4_exact")
            cur = laurent_mul(34, cur, p)

    # 2b. C0-blind search-free quartic polynomial P_sf(X) = c(1 + X - X^2) + a X^5, R = P^2 \bar P^2.
    for a_el, c_el in (((5, 1), (3, 0)), ((3, 1), (5, 0))):
        p_sf = {0: c_el, 1: c_el, 2: (-c_el[0], -c_el[1]), 5: a_el}
        p_sf_sq = laurent_mul(34, p_sf, p_sf)
        r_sf = laurent_mul(34, p_sf_sq, laurent_conj_rev(p_sf_sq))
        check_conjugate_reflection(r_sf)
        require(0 not in r_sf, "search_free_R0_nonzero")

    # 2c. C1 autocorrelation g(Y) \bar g(Y^-1) = h Y^2 + \bar h Y^-2 and outer P(Z)^i
    # for BOTH D = 3 (d = 1) and D = 219 (d = 25).
    c1_cases = (
        (3, 1, (1, 1), (2, 1), 12),
        (219, 25, (65, 5), (194, 13), 12 * (25 ** 4)),
    )
    for D, d_int, dt, dh, exp4 in c1_cases:
        g_sc = c1_g_scaled(d_int, dt, dh)
        auto = laurent_mul(D, g_sc, laurent_conj_rev(g_sc))
        expected_auto = {2: (d_int * dh[0], d_int * dh[1]), -2: (d_int * dh[0], -d_int * dh[1])}
        require(auto == expected_auto, f"c1_autocorrelation_mismatch:{D}")

        p = c1_poly(d_int, dt, dh, 10)
        cur = {0: (1, 0)}
        for i in range(10):
            check_conjugate_reflection(cur)
            c0 = cur.get(0, (0, 0))
            require(c0 == (expected_c1_central(d_int, i), 0), f"c1_central_mismatch:{D}:{i}")
            if i == 4:
                require(c0 == (exp4, 0), f"c1_time4_exact:{D}")
            if i >= 1:
                e_star, lead_val = expected_c1_lead_neg(d_int, i)
                for earlier in range(1, e_star):
                    require(cur.get(-earlier, (0, 0)) == (0, 0), "c1_lead_earlier_nonzero")
                require(cur.get(-e_star, (0, 0)) == (lead_val, 0) and lead_val > 0, "c1_lead_sign")
            cur = laurent_mul(D, cur, p)

    # 2d. C1-blind graded Laurent \tilde{f}_m(Z)^i over Z[sqrt(2)] for m = 29, 1 <= i <= 20.
    m_b = 29
    f_blind = {
        m_b + 1: (1, 0), -(m_b + 1): (1, 0),
        m_b - 1: (1, 0), -(m_b - 1): (1, 0),
        1: (0, -1), -1: (0, 1),
    }
    cur_b = {0: (1, 0)}
    for i in range(1, 21):
        cur_b = laurent_mul(2, cur_b, f_blind)
        c0 = cur_b.get(0, (0, 0))
        require(c0 == (expected_c1_central(1, i), 0), f"c1_blind_central:{i}")
        pos_exps = sorted(e for e in cur_b if e > 0)
        e_min = pos_exps[0]
        c_lead = cur_b[e_min]
        q_idx, rem = divmod(i, 4)
        if rem == 1:
            require(e_min == 1 and c_lead == (0, -comb(4 * q_idx + 1, 2 * q_idx) * comb(2 * q_idx, q_idx)), "c1b_r1")
        elif rem == 2:
            require(e_min == 2 and c_lead == (comb(4 * q_idx + 2, 2 * q_idx + 1) * comb(2 * q_idx + 2, q_idx + 1), 0), "c1b_r2")
        elif rem == 3:
            require(e_min == 3 and c_lead == (0, -comb(4 * q_idx + 4, 2 * q_idx + 3) * comb(2 * q_idx + 2, q_idx + 1)), "c1b_r3")
        else:
            require(e_min == 2 and c_lead == (comb(4 * q_idx, 2 * q_idx + 1) * comb(2 * q_idx, q_idx), 0), "c1b_r0")

    emit("[2] FORMAL_IDENTITIES_OK c0_time4=-7500,-972 search_free_R0=0 c1_time4=+12,+4687500 c1_lead_pos=True")


# Stage [3]: Recompute all 30 original examples by Lucas recurrences & direct dyadic orbit bracketing.
ORIGINAL_HORIZONS = (5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 21, 24, 25, 32)


def stage3_recompute_30():
    digest = sha256()
    emit("[3] RECOMPUTED_30_ORIGINAL_EXAMPLES")
    emit("D N q k bits hits D_N_ppm D_N_star_ppm")

    # 15 examples for D = 34: alpha = 3 + sqrt(34), d = 5, u = 35 + 6*sqrt(34).
    u34, alpha34 = (35, 6), (3, 1)
    for n in ORIGINAL_HORIZONS:
        # Steer -7500 * q^4 * sqrt(34) into (0, 1/(32n)), i.e. +7500 * q^4 * sqrt(34) in (1 - 1/(32n), 1).
        q = steer_quartic(0, 1, 34, 1, 7500, 32 * n, "term")
        bound = 2 * (32 * n * 12 * ((22 * q) ** n))
        k = 1
        while pair_seq(70, 2, 70, k) <= bound:
            k += 1
        # Evaluate b via second-order integer Lucas trace recurrences, cross-checked against Z[sqrt(34)].
        tr_alpha_uk = trace_elem_unit_pow(34, alpha34, u34, k)
        tr_ukn = pair_seq(70, 2, 70, k * n)
        b = q * (tr_alpha_uk + 5 * tr_ukn)
        b_ring = q * (q_trace(q_mul(34, alpha34, q_pow(34, u34, k))) + 5 * q_trace(q_pow(34, u34, k * n)))
        require(b == b_ring and b >= 2, "d34_base_cross_check")

        rows, sc, ext_num, star_num = orbit_enclosure(0, 1, 34, 1, b, n, digest=digest)
        hits = 0
        for i in range(n):
            if i % 4 != 0 or i == 4:
                mark = classify_arc(rows[i], sc, 16 * n if i == 4 else 32 * n)
                require(mark in ("+", "-"), f"d34_miss:{n}:{i}")
                hits += 1
        require(hits == n - ((n + 3) // 4) + 1 and 4 * hits >= 3 * n + 1, "d34_hit_count")
        # Strict D_N > 3/4 + 1/(8N), while two-sided split keeps star D_N^* < 3/4 (and < 1/2 at N=8).
        require(ext_num[0] * 8 * n > (6 * n + 1) * n * sc, f"d34_ext_bound:{n}")
        require(star_num[1] * 4 < 3 * n * sc, f"d34_star_below_three_quarters:{n}")
        if n == 8:
            require(star_num[1] * 2 < n * sc, "d34_N8_star_below_half")
        emit(f"34 {n} {q} {k} {b.bit_length()} {hits} {ppm_str(ext_num, n * sc)} {ppm_str(star_num, n * sc)}")

    # 15 examples for D = 3: t = 1 + sqrt(3), h = u = 2 + sqrt(3), d = 1.
    u3, t3 = (2, 1), (1, 1)
    for n in ORIGINAL_HORIZONS:
        # Steer +12 * q^4 * sqrt(3) into (0, 1/(32n)).
        q = steer_quartic(0, 1, 3, 1, 12, 32 * n, "init")
        bound = 2 * (32 * n * 12 * ((22 * q) ** n))
        k = 1
        while pair_seq(4, 2, 4, k) <= bound:
            k += 1
        # Evaluate b via Lucas trace recurrences through true top index (2n + 1)k + 1.
        tr_uk = pair_seq(4, 2, 4, k)
        tr_t_ukn1 = trace_elem_unit_pow(3, t3, u3, k * (n + 1))
        tr_h_uk2n1 = pair_seq(4, 2, 4, k * (2 * n + 1) + 1)
        b = q * (tr_uk + tr_t_ukn1 + tr_h_uk2n1)
        b_ring = q * (
            q_trace(q_pow(3, u3, k))
            + q_trace(q_mul(3, t3, q_pow(3, u3, k * (n + 1))))
            + q_trace(q_mul(3, u3, q_pow(3, u3, k * (2 * n + 1))))
        )
        require(b == b_ring and b >= 2, "d3_base_cross_check")

        rows, sc, ext_num, star_num = orbit_enclosure(0, 1, 3, 1, b, n, digest=digest)
        hits = 0
        for i in range(n):
            if i % 4 != 0 or i == 4:
                mark = classify_arc(rows[i], sc, 16 * n if i == 4 else 32 * n)
                # All designated hits on D=3 land strictly on the ONE-SIDED '+' initial arc!
                require(mark == "+", f"d3_not_initial_arc:{n}:{i}")
                hits += 1
        require(hits == n - ((n + 3) // 4) + 1 and 4 * hits >= 3 * n + 1, "d3_hit_count")
        # Both D_N and D_N^* strictly exceed 3/4 + 3/(16N) > 3/4 + 1/(8N)!
        require(star_num[0] * 16 * n > (12 * n + 3) * n * sc, f"d3_star_bound:{n}")
        require(ext_num[0] >= star_num[0], f"d3_ext_ge_star:{n}")
        # Opposite conjugate x = -sqrt(3): same |12| steering lands on the terminal arc.
        rows_neg, sc_neg, ext_neg, star_neg = orbit_enclosure(0, -1, 3, 1, b, n)
        for i in range(n):
            if i % 4 != 0 or i == 4:
                require(classify_arc(rows_neg[i], sc_neg, 16 * n if i == 4 else 32 * n) == "-", f"d3_neg_not_terminal_arc:{n}:{i}")
        require(star_neg[0] * 16 * n > (12 * n + 3) * n * sc_neg, f"d3_neg_star_bound:{n}")
        require(ext_neg[0] >= star_neg[0], f"d3_neg_ext_ge_star:{n}")
        emit(f"3 {n} {q} {k} {b.bit_length()} {hits} {ppm_str(ext_num, n * sc)} {ppm_str(star_num, n * sc)}")

    # M1 size guard on the retained sqrt(3) certificate: H = 22, B = 12, A = 1, q = 47, N = 5.
    # k = 10 exceeds 10^5 but fails the guard and misses the star threshold; k = 33 is retained.
    n_m1, q_m1, H_m1, B_m1 = 5, 47, 22, 12
    guard_m1 = 32 * n_m1 * B_m1 * ((q_m1 * H_m1) ** n_m1)
    require(pair_seq(4, 2, 4, 10) - 1 <= guard_m1, "m1_k10_fails_size_guard")
    require(pair_seq(4, 2, 4, 33) - 1 > guard_m1, "m1_k33_meets_size_guard")
    b_k10 = 47 * (
        pair_seq(4, 2, 4, 10)
        + trace_elem_unit_pow(3, (1, 1), (2, 1), 10 * (n_m1 + 1))
        + pair_seq(4, 2, 4, 10 * (2 * n_m1 + 1) + 1)
    )
    _, sc_k10, _, star_k10 = orbit_enclosure(0, 1, 3, 1, b_k10, n_m1)
    require(star_k10[1] * 16 * n_m1 <= (12 * n_m1 + 3) * n_m1 * sc_k10, "m1_k10_star_miss")

    emit(f"[3] DIGEST_30_FLOORS sha256={digest.hexdigest()}")


# Stage [4]: C0-blind reconciliation (minimal d=3, search-free quartic steering, unsteered q=1, non-monic).
def stage4_c0_blind_reconciliation():
    u34 = (35, 6)
    a3, c3 = (5, 1), (3, 0)

    # 4a. Minimal denominator d = 3 (a = 5 + sqrt(34), c = 3, time-4 constant = -972).
    d3_summaries = []
    for n in (5, 6, 7, 8, 9, 17):
        q = steer_quartic(0, 1, 34, 1, 972, 32 * n, "term")
        require(q == 91, "c0_blind_q91")
        m_even = n if (n % 2 == 0) else (n + 1)
        k = (32 * n * 12 * ((91 * 18) ** n)).bit_length()
        b = q * (trace_elem_unit_pow(34, a3, u34, k) + 3 * pair_seq(70, 2, 70, k * m_even))
        _, sc, ext_num, star_num = orbit_enclosure(0, 1, 34, 1, b, n)
        require(ext_num[0] * 8 * n > (6 * n + 1) * n * sc, f"c0_d3_ext:{n}")
        if n == 8:
            require(star_num[1] * 2 < n * sc, "c0_d3_N8_star_lt_half")
        d3_summaries.append(f"N{n}:b{b.bit_length()}:{ppm_str(ext_num, n * sc)}")

    # 4b. Search-free quartic steering: P(X) = 3(1 + X - X^2) + (5 + sqrt(34)) X^5, q = 1, m = N.
    sf_summaries = []
    expected_sf_bits = {5: 32734, 6: 46543, 7: 62809, 8: 81613, 9: 102917}
    for n in (5, 6, 7, 8, 9):
        J, B, H = 20, 12, 18
        r = (32 * n * 12 * 81 * B * (J ** 4)).bit_length()
        require(r == 39, "c0_sf_r39")
        Y = q_pow(34, u34, r)
        Y2 = q_mul(34, Y, Y)
        Y5 = q_pow(34, Y, 5)
        p_val = q_add(q_mul(34, c3, (1 + Y[0] - Y2[0], Y[1] - Y2[1])), q_mul(34, a3, Y5))
        S_norm = q_norm(34, p_val)
        require(S_norm > 0 and S_norm.bit_length() == 1201, "c0_sf_S_bits")
        ap = q_mul(34, a3, p_val)
        cp = q_mul(34, c3, p_val)
        k = 5 * r * n + (32 * n * B * ((H * J) ** n)).bit_length()
        b = trace_elem_unit_pow(34, ap, u34, k) + trace_elem_unit_pow(34, cp, u34, k * n)
        require(b.bit_length() == expected_sf_bits[n], f"c0_sf_bits:{n}")
        rows, sc, ext_num, _ = orbit_enclosure(0, 1, 34, 1, b, n)
        for i in range(1, n):
            if i % 4 != 0 or i == 4:
                mark = classify_arc(rows[i], sc, 16 * n if i == 4 else 32 * n)
                require(mark in ("+", "-"), f"c0_sf_arc:{n}:{i}")
        require(rows[4][1] * 32 * n <= sc, f"c0_sf_time4_cell0:{n}")
        require(ext_num[0] * 8 * n > (6 * n + 1) * n * sc, f"c0_sf_ext:{n}")
        sf_summaries.append(f"N{n}:k{k}:b{b.bit_length()}:{ppm_str(ext_num, n * sc)}")

    # 4c. Unsteered q = 1 concentration D_N > 3/4 - 13/(16N) for N in (2, 3, 4, 5, 8, 16),
    # plus non-monic negative x = -sqrt(34)/2 (A = 2, A^4 = 16).
    for n in (2, 3, 4, 5, 8, 16):
        k = (32 * n * 12 * (18 ** n)).bit_length()
        b = trace_elem_unit_pow(34, a3, u34, k) + 3 * pair_seq(70, 2, 70, k * n)
        _, sc, ext_num, _ = orbit_enclosure(0, 1, 34, 1, b, n)
        require(ext_num[0] * 16 * n > (12 * n - 13) * n * sc, f"c0_unsteered:{n}")

    # Non-monic x = -sqrt(34)/2: A = 2, central factor = -12 * 3^4 * 2^4 * (-sqrt(34)/2) = +7776 * sqrt(34).
    for n in (5, 8):
        q_nm = steer_quartic(0, -1, 34, 2, -12 * 81 * 16, 32 * n, "init")
        k_nm = (32 * n * 6 * ((2 * q_nm * 18) ** n)).bit_length()
        b_nm = 2 * q_nm * (trace_elem_unit_pow(34, a3, u34, k_nm) + 3 * pair_seq(70, 2, 70, k_nm * n))
        _, sc, ext_num, _ = orbit_enclosure(0, -1, 34, 2, b_nm, n)
        require(ext_num[0] * 8 * n > (6 * n + 1) * n * sc, f"c0_nonmonic:{n}")

    emit("[4] C0_BLIND_D3_OK " + " ".join(d3_summaries))
    emit("[4] C0_SEARCH_FREE_OK " + " ".join(sf_summaries))


# Stage [5]: C1-blind star-discrepancy challenge, rational norm -2 (D=219), and GF-697 s4 schedule.
def s_odd_sqrt3(r):
    require(r >= 1 and r % 2 == 1, "r_must_be_odd")
    return pair_seq(4, 2, 10, (r - 1) // 2)


def stage5_c1_blind_and_extensions():
    # 5a. C1-blind coupled -S_r star-discrepancy verification on the checked horizons
    # N in {5, 6, 7, 8, 9, 12, 16, 24, 32}, plus +S_r contrast at N = 16.
    c1b_summaries = []
    for n in (5, 6, 7, 8, 9, 12, 16, 24, 32):
        q = steer_quartic(0, 1, 3, 1, 12, 32 * n, "init")
        require(q == 47, "c1b_q47")
        m_n = 2 * ((n + 1) // 2) + 3
        thresh = 96 * n * ((7 * q) ** (n - 1))
        r = 1
        while s_odd_sqrt3(r) < thresh:
            r += 2
        b_minus = q * (pair_seq(4, 2, 4, r * (m_n + 1) // 2) + pair_seq(4, 2, 4, r * (m_n - 1) // 2) - s_odd_sqrt3(r))
        rows, sc, ext_num, star_num = orbit_enclosure(0, 1, 3, 1, b_minus, n)
        for i in range(1, n):
            if i % 4 != 0 or i == 4:
                require(classify_arc(rows[i], sc, 16 * n) == "+", f"c1b_init_arc:{n}:{i}")
        require(star_num[0] * 16 * n > (12 * n + 3) * n * sc, f"c1b_star_bound:{n}")
        if n in (5, 8, 9, 16, 32):
            c1b_summaries.append(f"N{n}:b{b_minus.bit_length()}:S{ppm_str(star_num, n * sc)}")
        if n == 16:
            b_plus = q * (pair_seq(4, 2, 4, r * (m_n + 1) // 2) + pair_seq(4, 2, 4, r * (m_n - 1) // 2) + s_odd_sqrt3(r))
            _, sc_p, ext_p, star_p = orbit_enclosure(0, 1, 3, 1, b_plus, n)
            require(ext_p[0] * 8 * n > (6 * n + 1) * n * sc_p, "c1b_plus_ext_ok")
            require(star_p[1] * 2 <= n * sc_p, "c1b_plus_star_drops_to_half")

    # 5b. Negative and non-monic Q(sqrt(3)) sources (A = 2, s = -1): x = -sqrt(3)/2 and (1 - sqrt(3))/2.
    for p0_nm in (0, 1):
        for n in (5, 8):
            # Steer 12 * s * A^4 * q^4 * x = -192 * q^4 * x into (0, 1/(32n)), i.e. +192 * q^4 * x in (1 - 1/(32n), 1).
            q_nm = steer_quartic(p0_nm, -1, 3, 2, 12 * 16, 32 * n, "term")
            m_n = 2 * ((n + 1) // 2) + 3
            thresh = 32 * n * 3 * ((14 * q_nm) ** (n - 1))
            r = 1
            while s_odd_sqrt3(r) < thresh:
                r += 2
            b_nm = 2 * q_nm * (pair_seq(4, 2, 4, r * (m_n + 1) // 2) + pair_seq(4, 2, 4, r * (m_n - 1) // 2) - s_odd_sqrt3(r))
            rows, sc, _, star_num = orbit_enclosure(p0_nm, -1, 3, 2, b_nm, n)
            for i in range(1, n):
                if i % 4 != 0 or i == 4:
                    require(classify_arc(rows[i], sc, 16 * n) == "-", f"c1b_neg_arc:{p0_nm}:{n}:{i}")
            require(star_num[0] * 16 * n > (12 * n + 3) * n * sc, f"c1b_neg_star:{p0_nm}:{n}")

    # 5c. Unsteered q = 1 on rational norm-(-2) denominator witness Q(sqrt(219)) (d = 25, u = 74 + 5*sqrt(219)).
    # Here O_K = Z[sqrt(219)] has neither norm -1 nor integral norm +-2, yet C1 with d = 25 works!
    u219, dt219, dh219 = (74, 5), (65, 5), (194, 13)
    # ||P||_1 < 25*(2 + 6 + 1 + 16 + 1) = 650; |x - \bar x| = 2*sqrt(219) < 30.
    for n in (4, 5):
        bound219 = 2 * (32 * n * 30 * (650 ** n))
        k219 = 1
        while pair_seq(148, 2, 148, k219) <= bound219:
            k219 += 1
        b219 = (
            25 * pair_seq(148, 2, 148, k219)
            + trace_elem_unit_pow(219, dt219, u219, k219 * (n + 1))
            + trace_elem_unit_pow(219, dh219, u219, k219 * (2 * n + 1))
        )
        rows219, sc219, ext219, star219 = orbit_enclosure(0, 1, 219, 1, b219, n)
        for i in range(1, n):
            if i % 4 != 0:
                require(classify_arc(rows219[i], sc219, 32 * n) == "+", f"d219_init_arc:{n}:{i}")
        require(ext219[0] * 16 * n > (12 * n - 13) * n * sc219, f"d219_ext:{n}")
        require(star219[0] * 32 * n > (32 * (n - (n + 3) // 4) - 1) * n * sc219, f"d219_star:{n}")

    # 5d. Finite GF-697 s4 stateless permutation schedule check for N = 5..8 active requests.
    requests = []
    for n in range(5, 9):
        u_req = n - 4
        ceil_sqrt = isqrt(n - 1) + 1
        slot = 2 * u_req * (1 << ceil_sqrt)
        require(slot >= 4 * u_req and slot % 2 == 0, "gf697_slot_rule")
        # Four synthetic slot requests for N = 5,6,7,8: artificial targets t_N = 2^(20+N) - 1,
        # not the emitted discrepancy bases b_N.
        t_target = (1 << (20 + n)) - 1
        require(2 * t_target > slot, "gf697_active_condition")
        requests.append((slot, t_target))
    active_s = dict(requests)
    active_t = {t: s for s, t in requests}

    def r_free(rem_set, v):
        return v - sum(1 for x in rem_set if 1 <= x <= v)

    def q_sel(rem_set, k_rank):
        lo, hi = 1, 2 * k_rank + len(rem_set) + 4
        while lo < hi:
            mid = (lo + hi) // 2
            if r_free(rem_set, mid) >= k_rank:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def pi_fwd(j):
        t = active_s[j] if j in active_s else q_sel(active_t, r_free(active_s, j))
        return t + 1

    def pi_inv(b):
        t = b - 1
        return active_t[t] if t in active_t else q_sel(active_s, r_free(active_t, t))

    seen = set()
    for j in range(1, 257):
        b_out = pi_fwd(j)
        require(b_out >= 2 and b_out not in seen, "gf697_injective")
        seen.add(b_out)
        require(pi_inv(b_out) == j, "gf697_roundtrip_fwd")
        if j not in active_s:
            require(b_out <= 2 * j, "gf697_ordinary_bound")
    for s_slot, t_targ in requests:
        require(pi_fwd(s_slot) == t_targ + 1 and pi_inv(t_targ + 1) == s_slot, "gf697_active_hit")
        require(pi_inv(t_targ + 1) <= 2 * t_targ, "gf697_linear_inv_bound")

    emit("[5] C1_BLIND_STAR_OK " + " ".join(c1b_summaries))
    emit("[5] EXTENSIONS_OK neg_nonmonic=4 D219_denom25=ok gf697_slots=5..8_checked_256")


# Stage [6]: Seven explicit fail-closed negative controls.
def stage6_negative_controls():
    u34, u3 = (35, 6), (2, 1)

    # Control 1: Wrong time-4 sign. Keep magnitude |12| and the same C1 base formula on sqrt(3);
    # switch only the steering side. Terminal steering yields q = 75 and fails the one-sided
    # initial-arc test, while q = 47 on the initial arc passes.
    def c1_sqrt3_base(q, n):
        bound = 2 * (32 * n * 12 * ((22 * q) ** n))
        k = 1
        while pair_seq(4, 2, 4, k) <= bound:
            k += 1
        return q * (
            pair_seq(4, 2, 4, k)
            + trace_elem_unit_pow(3, (1, 1), u3, k * (n + 1))
            + pair_seq(4, 2, 4, k * (2 * n + 1) + 1)
        )

    def time4_initial_mark(q, n):
        b = c1_sqrt3_base(q, n)
        rows, sc, _, _ = orbit_enclosure(0, 1, 3, 1, b, n)
        return classify_arc(rows[4], sc, 16 * n)

    def bad_time4_sign():
        n = 5
        q_init = steer_quartic(0, 1, 3, 1, 12, 32 * n, "init")
        q_term = steer_quartic(0, 1, 3, 1, 12, 32 * n, "term")
        require(q_init == 47, "time4_init_q47")
        require(q_term == 75, "time4_term_q75")
        require(time4_initial_mark(q_init, n) == "+", "time4_init_passes")
        require(time4_initial_mark(q_term, n) == "+", "wrong_time4_sign")

    reject("wrong_time4_sign", bad_time4_sign)

    # Control 2: Wrong time-4 scale (steering -12 * q^4 * sqrt(34) without d^4 = 5^4 = 625 at N = 5).
    def bad_time4_scale():
        n = 5
        q_bad = steer_quartic(0, 1, 34, 1, 12, 32 * n, "term")
        k = 12
        b = q_bad * (trace_elem_unit_pow(34, (3, 1), u34, k) + 5 * pair_seq(70, 2, 70, k * n))
        rows, sc, _, _ = orbit_enclosure(0, 1, 34, 1, b, n)
        mark4 = classify_arc(rows[4], sc, 16 * n)
        require(mark4 in ("+", "-"), "wrong_time4_scale")

    reject("wrong_time4_scale", bad_time4_scale)

    # Control 3: Unmatched norms (alpha = 3 + sqrt(34) of norm -25 paired with d = 4 of norm +16).
    def bad_unmatched_norms():
        n, k = 6, 14
        p_bad = c0_poly((3, 1), 4, n)
        p_sq = laurent_mul(34, p_bad, p_bad)
        require(p_sq.get(0, (0, 0)) == (-18, 0), "unexpected_sq")
        b = trace_elem_unit_pow(34, (3, 1), u34, k) + 4 * pair_seq(70, 2, 70, k * n)
        rows, sc, _, _ = orbit_enclosure(0, 1, 34, 1, b, n)
        mark2 = classify_arc(rows[2], sc, 32 * n)
        require(mark2 in ("+", "-"), "unmatched_norms")

    reject("unmatched_norms", bad_unmatched_norms)

    # Control 4: Wrong parity. The odd-mode evaluator must reject even r.
    # Removing the parity guard lets s_odd_sqrt3(2) return, so Stage 6 then accepts bad input.
    def bad_wrong_parity():
        require(s_odd_sqrt3(1) == 2, "odd_neighbor_1")
        require(s_odd_sqrt3(3) == 10, "odd_neighbor_3")
        s_odd_sqrt3(2)

    reject("r_must_be_odd", bad_wrong_parity)

    # Separately labelled even-power symmetric surrogate (BA-381); not the parity-guard control.
    n_sym, m_sym = 6, 9
    b_sym = pair_seq(4, 2, 4, (m_sym + 1)) + pair_seq(4, 2, 4, (m_sym - 1)) + 2 * pair_seq(4, 2, 4, 10)
    rows_sym, sc_sym, _, _ = orbit_enclosure(0, 1, 3, 1, b_sym, n_sym)
    require(classify_arc(rows_sym[2], sc_sym, 32 * n_sym) not in ("+", "-"), "symmetric_even_power_example")

    # Control 5: Inadequate frequency m < N (m = 6 at N = 8 in C0 aliases at i = 7 and misses arc).
    def bad_inadequate_frequency():
        n, m_small, k = 8, 6, 20
        p_alias = c0_poly((5, 1), 3, m_small)
        cur = {0: (1, 0)}
        for _ in range(7):
            cur = laurent_mul(34, cur, p_alias)
        # At i = 7, m = 6: two resonant arrangements with seven placements each and factor d = 3
        # contribute 21(a^6 + \bar a^6). For a = 5 + sqrt(34) this equals 33901518.
        alias_c0 = cur.get(0, (0, 0))
        require(alias_c0 != (0, 0), "expected_alias_nonzero")
        a6 = q_pow(34, (5, 1), 6)
        require(alias_c0 == (21 * 2 * a6[0], 0) and 21 * 2 * a6[0] == 33901518, "alias_resonant_coefficient")
        b = trace_elem_unit_pow(34, (5, 1), u34, k) + 3 * pair_seq(70, 2, 70, k * m_small)
        rows, sc, _, _ = orbit_enclosure(0, 1, 34, 1, b, n)
        mark7 = classify_arc(rows[7], sc, 32 * n)
        require(mark7 in ("+", "-"), "inadequate_frequency")

    reject("inadequate_frequency", bad_inadequate_frequency)

    # Control 6: Conjugating g without reversing Y: g(Y) \bar g(Y) != h Y^2 + \bar h Y^-2.
    def bad_conjugate_without_reverse():
        g = c1_g_scaled(1, (1, 1), (2, 1))
        prod = laurent_mul(3, g, laurent_conj_no_rev(g))
        # Constant term is 1 != 0.
        require(prod.get(0, (0, 0)) == (0, 0), "conjugate_without_reverse")

    reject("conjugate_without_reverse", bad_conjugate_without_reverse)

    # Control 7: Reversing Y without conjugating g: g(Y) g(Y^-1) != h Y^2 + \bar h Y^-2.
    def bad_reverse_without_conjugate():
        g = c1_g_scaled(1, (1, 1), (2, 1))
        prod = laurent_mul(3, g, laurent_rev_no_conj(g))
        # Constant term is 1 + t^2 + h^2 = 12 + 6*sqrt(3) != 0.
        require(prod.get(0, (0, 0)) == (0, 0), "reverse_without_conjugate")

    reject("reverse_without_conjugate", bad_reverse_without_conjugate)

    emit("[6] NEGATIVE_CONTROLS_OK rejected=7/7 (sign,scale,norm_mismatch,parity,m_lt_N,conj_no_rev,rev_no_conj)")


def main():
    require(len(sys.argv) == 1, "no_cli_args_permitted")
    audit_zero_float_ast()
    stage1_norm_hierarchy()
    stage2_formal_identities()
    stage3_recompute_30()
    stage4_c0_blind_reconciliation()
    stage5_c1_blind_and_extensions()
    stage6_negative_controls()
    emit("ALL_PHASE99_OPPOSITE_NORMS_CHECKS_PASSED")


if __name__ == "__main__":
    main()
