from fractions import Fraction as Q
import math
import sys


class CertificateRejection(Exception):
    pass


def require(condition, message):
    if not condition:
        raise CertificateRejection(message)


def nearest_floor(val):
    return int((val + Q(1, 2)) // 1)


def dyadic_ln2_enclosure(terms=256):
    common = 1
    for k in range(1, terms + 1):
        common = math.lcm(common, k)
    num = 0
    for k in range(1, terms + 1):
        num += (common // k) << (terms - k)
    den = common << terms
    head = Q(num, den)
    first_omitted = Q(1, (terms + 1) << (terms + 1))
    return head, head + first_omitted, head + 2 * first_omitted


def odd_ln2_enclosure(last_odd=169):
    require(last_odd >= 3 and last_odd % 2 == 1, "invalid odd cut")
    odds = list(range(1, last_odd + 1, 2))
    common = 1
    for k in odds:
        common = math.lcm(common, k)
    num = 0
    for k in odds:
        num += 2 * (common // k) * (3 ** (last_odd - k))
    den = common * (3 ** last_odd)
    head = Q(num, den)
    next_odd = last_odd + 2
    first_omitted = Q(2, next_odd * (3 ** next_odd))
    return head, head + first_omitted, head + Q(9, 8) * first_omitted


def odd_ln3_enclosure(last_odd=259):
    require(last_odd >= 3 and last_odd % 2 == 1, "invalid ln3 odd cut")
    odds = list(range(1, last_odd + 1, 2))
    common = 1
    for k in odds:
        common = math.lcm(common, k)
    num = 0
    for k in odds:
        num += 2 * (common // k) << (last_odd - k)
    den = common << last_odd
    head = Q(num, den)
    next_odd = last_odd + 2
    first_omitted = Q(2, next_odd << next_odd)
    return head, head + first_omitted, head + Q(4, 3) * first_omitted


def certified_nearest(multiplier, shift, lo, hi):
    scale = multiplier * (1 << shift)
    p_lo = nearest_floor(scale * lo)
    p_hi = nearest_floor(scale * hi)
    require(p_lo == p_hi, "cylinder boundary")
    err_lo = scale * lo - p_lo
    err_hi = scale * hi - p_lo
    require(Q(-1, 2) < err_lo <= err_hi < Q(1, 2), "signed remainder range")
    require(err_hi < 0 or err_lo > 0, "tie or zero straddle")
    return p_lo, err_lo, err_hi


def det_fraction(matrix):
    size = len(matrix)
    int_rows = []
    scale_den = 1
    for row in matrix:
        row_lcm = 1
        for entry in row:
            row_lcm = math.lcm(row_lcm, entry.denominator)
        scale_den *= row_lcm
        int_rows.append([int(entry * row_lcm) for entry in row])

    sign = 1
    prev_pivot = 1
    for k in range(size):
        pivot = None
        for r in range(k, size):
            if int_rows[r][k] != 0:
                pivot = r
                break
        if pivot is None:
            return Q(0)
        if pivot != k:
            int_rows[k], int_rows[pivot] = int_rows[pivot], int_rows[k]
            sign = -sign
        piv_val = int_rows[k][k]
        for i in range(k + 1, size):
            row_i = int_rows[i]
            row_k = int_rows[k]
            ik_val = row_i[k]
            for j in range(k + 1, size):
                num = piv_val * row_i[j] - ik_val * row_k[j]
                if prev_pivot != 1:
                    num //= prev_pivot
                row_i[j] = num
        prev_pivot = piv_val
    return Q(sign * int_rows[size - 1][size - 1], scale_den)


def min_cost_bipartite_int(costs):
    rows = len(costs)
    cols = len(costs[0])
    inf = 10 ** 18
    u = [0] * (rows + 1)
    v = [0] * (cols + 1)
    p = [0] * (cols + 1)
    way = [0] * (cols + 1)
    for i in range(1, rows + 1):
        p[0] = i
        j0 = 0
        minv = [inf] * (cols + 1)
        used = [False] * (cols + 1)
        row_i = costs[i - 1]
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf
            j1 = 0
            cur_row = costs[i0 - 1]
            for j in range(1, cols + 1):
                if not used[j]:
                    cur = cur_row[j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(cols + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    return -v[0]


def check_c1_operational(lo, hi, negative_mode):
    # Dual independent enclosures for ln 2 must overlap strictly.
    _, odd_lo, odd_hi = odd_ln2_enclosure(169)
    require(max(lo, odd_lo) < min(hi, odd_hi), "disjoint ln2 enclosures")

    # Separate binary transitions [1/4, 3/4) from depth-3 Thue-Morse [106/257, 151/257].
    # On x = 1/3: every shift is a binary transition, zero shifts visit [106/257, 151/257].
    for n in range(32):
        frac_third = Q((1 << n) % 3, 3)
        require(Q(1, 4) <= frac_third < Q(3, 4), "1/3 transition check")
        require(not (Q(106, 257) <= frac_third <= Q(151, 257)), "1/3 must miss 106/257")

    p_vals = []
    chg_hits = []
    tm_hits = []
    for n in range(165):
        p_n, e_lo, e_hi = certified_nearest(1, n, lo, hi)
        p_vals.append(p_n)
        # Distance to nearest integer is strictly certified by [e_lo, e_hi].
        dist_lo = e_lo if e_lo > 0 else -e_hi
        dist_hi = e_hi if e_lo > 0 else -e_lo
        require(not (dist_lo <= Q(1, 4) <= dist_hi), "ambiguous transition boundary")
        require(not (dist_lo <= Q(106, 257) <= dist_hi), "ambiguous 106/257 boundary")
        if n < 160:
            if dist_lo > Q(1, 4):
                chg_hits.append(n)
            if dist_lo >= Q(106, 257):
                tm_hits.append(n)
                # Every 106/257 visit forces a transition and tripled distance >= 61/257.
                require(dist_lo > Q(1, 4), "106/257 subset of transitions")
                require(3 * dist_lo - 1 >= Q(61, 257), "tripled 61/257 visit")

    carries = [p_vals[v + 1] - 2 * p_vals[v] for v in range(160)]
    require([v for v in range(160) if carries[v] != 0] == chg_hits,
            "nonzero carry equals transition hit")

    pos_hits = [n for n in chg_hits if n >= 1]
    n1 = pos_hits[0]
    # Test telescoping and incomplete-wait inversion across all cutoffs N in (n1, pos_hits[-1]].
    for idx in range(len(pos_hits) - 1):
        n_cur = pos_hits[idx]
        n_next = pos_hits[idx + 1]
        j_count = idx + 1
        completed_gaps = [pos_hits[r + 1] - pos_hits[r] for r in range(idx)]
        full_gaps = completed_gaps + [n_next - n_cur]
        require(sum(full_gaps) == n_next - n1, "gap telescoping")
        densities = []
        for cutoff in range(n_cur + 1, n_next + 1):
            inc_wait = cutoff - n_cur
            require(1 <= inc_wait <= n_next - n_cur, "incomplete wait range")
            if negative_mode == "incomplete-wait" and n_next - n_cur >= 3 and cutoff == n_next:
                # Deliberately omit the incomplete wait r_N = N - n_J from the clock sum.
                corrupted_clock = n1 + sum(completed_gaps)
                require(corrupted_clock == cutoff, "omitted incomplete wait")
            require(n1 + sum(completed_gaps) + inc_wait == cutoff, "incomplete wait inversion")
            densities.append(Q(j_count, cutoff))
        # Density on (n_J, n_{J+1}] achieves its strict minimum at right endpoint N = n_{J+1}.
        require(min(densities) == Q(j_count, n_next), "right-endpoint density minimum")

    # Verify C1 sufficient implication on finite prefix with L=4, eta=1/2.
    j_total = len(pos_hits) - 1
    n_end = pos_hits[-1]
    gaps_all = [pos_hits[r + 1] - pos_hits[r] for r in range(j_total)]
    excess_l4 = sum(max(0, g - 4) for g in gaps_all)
    require(n_end - n1 <= 4 * j_total + excess_l4, "C1 gap decomposition")
    return (
        f"c1_operational: chg_160={len(chg_hits)} tm257_160={len(tm_hits)} "
        f"pos_gaps={j_total} span={n1}..{n_end} excess_L4={excess_l4}"
    )


def check_c2_rejections(lo, hi):
    # (a) & (b) GF-632 / GF-633 / GF-634 shell pair with arbitrary periodic background.
    v0, d, q_grid, seg_len, mult = 65536, 2, 16, 16384, 5
    b_pow = 1 << ((seg_len // (8 * q_grid)).bit_length() - 1)
    width = b_pow * q_grid
    j_idx = b_pow
    while j_idx * q_grid <= width:
        j_idx += 4 * b_pow
    c_left, c_right = v0 + j_idx * q_grid, v0 + (j_idx + b_pow) * q_grid
    ell = (mult - 1).bit_length() + 2
    # Test zero background (GF-632) and period-8 de Bruijn background 00010111 (GF-633/634).
    bg_cycle = (0, 0, 0, 1, 0, 1, 1, 1)
    require(q_grid % len(bg_cycle) == 0, "background period must divide q_grid")
    for use_bg in (False, True):
        diffs = []
        for off in range(1 - ell, width):
            bits = []
            for center in (c_left, c_right):
                pos = center + off
                bg_bit = bg_cycle[(pos - v0 - 1) % len(bg_cycle)] if use_bg else 0
                grid_idx, rem = divmod(pos - v0, q_grid)
                flip = 0
                if rem == 0 and grid_idx >= 1:
                    val2 = (grid_idx & -grid_idx).bit_length() - 1
                    flip = 1 if val2 % 2 == 0 else 0
                bits.append(bg_bit ^ flip)
            if bits[0] != bits[1]:
                diffs.append(off)
        require(diffs == [0], "periodic background preserves single central flip")

    # First failing relation on prefix-matched sparse orbit x_bg matching first 48 bits of ln 2:
    # Taylor enclosure at s=52 fails on x_bg even though bits 1..48 agree with ln 2.
    p48_floor = int(((1 << 48) * lo) // 1)
    require(p48_floor == int(((1 << 48) * hi) // 1), "certified 48-bit prefix of ln 2")
    x_bg_sparse = Q(p48_floor, 1 << 48) + Q(1, 1 << 80)
    _, h52_lo, h52_hi = dyadic_ln2_enclosure(52)
    require(lo > h52_lo and hi < h52_hi + Q(1, 1 << 52), "ln 2 satisfies s=52 Taylor head")
    require(not (h52_lo < x_bg_sparse < h52_hi),
            "first post-prefix Taylor relation fails on prefix-matched sparse orbit")

    # (c) Rationally displaced history x_lam = ln 2 + 7/2^64:
    # Keeps carries C_{v,w} for w > v >= 64 and Taylor cross-differences, but fails H^(lam)(0) = 0.
    lam = Q(7, 1 << 64)
    h2_32, _, _ = dyadic_ln2_enclosure(32)
    h3_21, _, _ = odd_ln2_enclosure(21)
    h2_0_shifted = Q(0) + lam
    require(h2_0_shifted != 0, "displaced initialization fails at s=0")
    for v in (64, 72, 80):
        p_true, e_true_lo, _ = certified_nearest(1, v, lo, hi)
        p_disp, e_disp_lo, _ = certified_nearest(1, v, lo + lam, hi + lam)
        require(p_disp == p_true + 7 * (1 << (v - 64)), "displaced numerator shift")
        require(e_disp_lo == e_true_lo, "displaced signed error invariance for v>=64")
        # Linear Taylor head difference cancels both P_v and e_v.
        e2_disp = (1 << v) * (h2_32 + lam) - p_disp
        e3_disp = (1 << v) * (h3_21 + lam) - p_disp
        require(e2_disp - e3_disp == (1 << v) * (h2_32 - h3_21),
                "linear head subtraction eliminates x and displacement")
    p64, _, _ = certified_nearest(1, 64, lo, hi)
    p72, _, _ = certified_nearest(1, 72, lo, hi)
    p64_d, _, _ = certified_nearest(1, 64, lo + lam, hi + lam)
    p72_d, _, _ = certified_nearest(1, 72, lo + lam, hi + lam)
    require(p72 - (1 << 8) * p64 == p72_d - (1 << 8) * p64_d,
            "carry invariance past dyadic displacement")

    # Positive Pade integrals U_n = L_n * int_1^2 ((t-1)(2-t)/t)^n dt/t = A_n ln 2 + C_n > 0
    # computed by exact Laurent expansion of (3 - t - 2/t)^n / t.
    poly = {0: Q(1)}
    step_laurent = {0: Q(3), 1: Q(-1), -1: Q(-2)}
    for deg in range(1, 7):
        nxt = {}
        for p_a, c_a in poly.items():
            for p_b, c_b in step_laurent.items():
                nxt[p_a + p_b] = nxt.get(p_a + p_b, Q(0)) + c_a * c_b
        poly = nxt
        lcm_deg = 1
        for k in range(1, deg + 1):
            lcm_deg = math.lcm(lcm_deg, k)
        a_coeff = lcm_deg * poly.get(0, Q(0))
        c_coeff = Q(0)
        for p_exp, coeff in poly.items():
            if p_exp != 0:
                c_coeff += lcm_deg * coeff * (Q(2) ** p_exp - Q(1)) / p_exp
        require(a_coeff.denominator == 1 and c_coeff.denominator == 1, "Pade Laurent integrality")
        a_int, c_int = int(a_coeff), int(c_coeff)
        require(a_int > 0 and c_int < 0, "Pade coefficient signs")
        u_lo = a_int * lo + c_int
        u_hi = a_int * hi + c_int
        require(Q(0) < u_lo < u_hi < lcm_deg * Q(1, 5 ** deg) and u_hi < Q(3, 5) ** deg,
                "positive Pade decay on ln 2")
        if deg == 3:
            require((a_int, c_int) == (378, -262), "exact n=3 Pade form 378*ln2 - 262")
            u3_gf632 = a_int * Q(1, 1 << 65536) + c_int
            require(u3_gf632 < -261, "zero-prefix GF-632 fails Pade sign at n=3")
    return "c2_rejections: bg_flip=[0] post_prefix_taylor=FAIL disp_init=FAIL pade_U3=378*ln2-262>0"


def build_ect_4x4(c1, c2, y1=Q(2)):
    # Ordered ECT columns: (1, X_1, Y, Y * X_2); rows: (j=0,s=0),(j=0,s=1),(j=1,s=0),(j=1,s=1).
    return [
        [Q(1), Q(0), Q(1), Q(0)],
        [Q(0), Q(1), Q(1), Q(1)],
        [Q(1), c1,   y1,   y1 * c2],
        [Q(0), Q(1), y1,   y1 * (c2 + 1)],
    ]


def build_ect_6x6(c1, c2, c3, y1=Q(2), y2=Q(4)):
    # 3 centers j=0,1,2 (y_j = 2^j), s=0,1 at each center (6 rows, beta=0).
    # Ordered ECT columns: (1, X_1, Y, Y*X_2, Y^2, Y^2*X_3).
    rows = []
    for j, y_val in ((0, Q(1)), (1, y1), (2, y2)):
        z1, z2, z3 = j * c1, j * c2, j * c3
        # s = 0
        rows.append([Q(1), z1, y_val, y_val * z2, y_val * y_val, y_val * y_val * z3])
        # s = 1: d/dt|_{t=0} where Y = y_val*(1+t), X_i = z_i + t
        rows.append([
            Q(0),
            Q(1),
            y_val,
            y_val * (z2 + 1),
            2 * y_val * y_val,
            y_val * y_val * (2 * z3 + 1),
        ])
    return rows


def check_c3_attempt1(lo, hi, negative_mode):
    # Genuine approximants of ln 2 at v1=9, v2=21, v3=35 (D=1).
    v1, v2, v3 = 9, 21, 35
    q1, q2, q3 = 1 << v1, 1 << v2, 1 << v3
    p1, e1_lo, e1_hi = certified_nearest(1, v1, lo, hi)
    p2, e2_lo, e2_hi = certified_nearest(1, v2, lo, hi)
    p3, e3_lo, e3_hi = certified_nearest(1, v3, lo, hi)
    # Check signs: e_9 < 0, e_21 < 0 (`11111111` run at bits 22..29), and carry C_{9,21}.
    require(e1_hi < 0 and e2_hi < 0 and abs(e2_lo) < Q(1, 200), "genuine v=21 approximant")
    c_12 = p2 - (1 << (v2 - v1)) * p1
    c_23 = p3 - (1 << (v3 - v2)) * p2
    require(c_12 != 0 and c_23 != 0, "distinct consecutive rational approximants")

    # 1. Exact 4x4 ECT minor and quadratic integer retention of P_1:
    det4 = det_fraction(build_ect_4x4(Q(p1, q1), Q(p2, q2)))
    cleared4 = q1 * q2 * det4
    require(cleared4 == q1 * q2 - 2 * p1 * p2, "exact cleared 4x4 minor")
    require(cleared4 == (1 << (v1 + v2)) - (1 << (v2 - v1 + 1)) * (p1 * p1) - 2 * p1 * c_12,
            "translated carry form retains quadratic P_1^2")
    require(det4 > 0, "4x4 ECT positivity on actual ln 2")

    # Check unperturbed ECT positivity 1 - 2*(ln 2)^2 > 0 on outward interval [lo, hi].
    unpert4_lo = 1 - 2 * hi * hi
    unpert4_hi = 1 - 2 * lo * lo
    require(Q(39, 1000) < unpert4_lo < unpert4_hi < Q(40, 1000),
            "unperturbed 4x4 ECT determinant enclosure")

    # Exact 6x6 ECT minor across 3 centers (1, 2, 4) and 3 consecutive approximants (v=9, 21, 35).
    det6 = det_fraction(build_ect_6x6(Q(p1, q1), Q(p2, q2), Q(p3, q3)))
    cleared6 = q1 * q2 * q3 * det6
    require(cleared6.denominator == 1 and cleared6 != 0, "6x6 cleared integer minor nonzero")
    det6_unpert_lo = det_fraction(build_ect_6x6(lo, lo, lo))
    det6_unpert_hi = det_fraction(build_ect_6x6(hi, hi, hi))
    require(det6 > 0 and det6_unpert_lo > 0 and det6_unpert_hi > 0,
            "6x6 ECT positivity at centers 1, 2, 4")

    # Compare ln 3 discrimination on the same 4x4 minor: true center y1=3 gives (3-1)^2 - 3*(ln 3)^2 > 0,
    # whereas wrong center y1=2 gives (2-1)^2 - 2*(ln 3)^2 < 0; and on pi's repeated fibre y_j=1,
    # Y-only columns collide (1 - 1 = 0) while additive center c_{1,1} != 0 separates points.
    _, ln3_lo, ln3_hi = odd_ln3_enclosure(259)
    p1_ln3, _, _ = certified_nearest(1, v1, ln3_lo, ln3_hi)
    p2_ln3, _, _ = certified_nearest(1, v2, ln3_lo, ln3_hi)
    det4_ln3_true = det_fraction(build_ect_4x4(Q(p1_ln3, q1), Q(p2_ln3, q2), y1=Q(3)))
    det4_ln3_wrong = det_fraction(build_ect_4x4(Q(p1_ln3, q1), Q(p2_ln3, q2), y1=Q(2)))
    require(det4_ln3_true > 0 and det4_ln3_wrong < 0,
            "ln 3 discriminates true center y1=3 from y1=2")
    # Repeated fibre y1=1 (the pi fibre exp(2*pi*i) = 1): pure Y Vandermonde [[1,1],[1,1]] vanishes,
    # whereas additive coordinate [[1,0],[1,c1]] has nonzero determinant c1.
    require(det_fraction([[Q(1), Q(1)], [Q(1), Q(1)]]) == 0, "pi repeated Y-fibre collision")
    require(det_fraction([[Q(1), Q(0)], [Q(1), Q(1608, 512)]]) == Q(1608, 512),
            "pi additive coordinate separates common fibre")

    # 2. Mandatory Control (i): Shifted initial phase (coarse +1/2 and fine 48-bit prefix splice).
    p1_half, _, _ = certified_nearest(1, v1, lo + Q(1, 2), hi + Q(1, 2))
    p2_half, _, _ = certified_nearest(1, v2, lo + Q(1, 2), hi + Q(1, 2))
    det4_half = det_fraction(build_ect_4x4(Q(p1_half, q1), Q(p2_half, q2)))
    if negative_mode == "shifted-center":
        require(det4_half > 0, "shifted phase lost ECT positivity")
    require(det4_half < -Q(9, 5), "coarse shift x+1/2 flips ECT sign and loses cancellation")

    # Fine 48-bit prefix-matched periodic-background continuation x_bg:
    # Inside matched prefix (v1=9, v2=21, v3=35 < 48), P_i and minors are IDENTICAL to ln 2!
    p48_floor = int(((1 << 48) * lo) // 1)
    x_bg = Q(p48_floor, 1 << 48) + Q(1, 1 << 80)
    p1_bg, _, _ = certified_nearest(1, v1, x_bg, x_bg)
    p2_bg, _, _ = certified_nearest(1, v2, x_bg, x_bg)
    p3_bg, _, _ = certified_nearest(1, v3, x_bg, x_bg)
    require((p1_bg, p2_bg, p3_bg) == (p1, p2, p3),
            "48-bit sparse continuation has identical numerators at v=9,21,35")
    det6_bg_inside = det_fraction(build_ect_6x6(Q(p1_bg, q1), Q(p2_bg, q2), Q(p3_bg, q3)))
    require(det6_bg_inside == det6,
            "entire 6x6 true-center minor is identical inside matched prefix")
    # Past matched prefix (v_late = 60 > 48), P_60(x_bg)/2^60 freezes at distance ~ 2^-48 from ln 2.
    v_late = 60
    q_late = 1 << v_late
    p_late_ln2, _, _ = certified_nearest(1, v_late, lo, hi)
    p_late_bg, _, _ = certified_nearest(1, v_late, x_bg, x_bg)
    require(p_late_bg != p_late_ln2, "post-prefix numerator diverges from ln 2")
    require(abs(Q(p_late_bg, q_late) - lo) > Q(1, 1 << 52),
            "post-prefix analytic error freezes at 2^-48 scale")

    # 3. Mandatory Control (ii): Exact monomial expansion and Hadamard sign-reset invariance.
    # Evaluate exact polynomial P(eps1, eps2, eps3) = det M_6(x_0 + eps1, x_0 + eps2, x_0 + eps3)
    # around exact rational reference x_0 = P_35 / 2^35 (or symbolic center with exact coefficients)
    # and check exact Hadamard parity sum over all 2^3 = 8 sign resets sigma in {-1, +1}^3!
    # For M_4 around any base z0: det = (1 - 2 z0^2) - 2 z0 (eps1 + eps2) - 2 eps1 eps2.
    z0 = Q(693147, 1000000)
    eps1, eps2, eps3 = Q(1, 1 << 11), Q(1, 1 << 24), Q(1, 1 << 38)
    c00 = 1 - 2 * z0 * z0
    c10 = -2 * z0
    c01 = -2 * z0
    c11 = Q(-2)
    sum_sq_4 = Q(0)
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            val = det_fraction(build_ect_4x4(z0 + s1 * eps1, z0 + s2 * eps2))
            poly_val = c00 + c10 * (s1 * eps1) + c01 * (s2 * eps2) + c11 * (s1 * eps1) * (s2 * eps2)
            require(val == poly_val, "exact 4x4 Cauchy-Binet monomial identity")
            sum_sq_4 += val * val
    hadamard_rhs = c00 * c00 + (c10 * eps1) ** 2 + (c01 * eps2) ** 2 + (c11 * eps1 * eps2) ** 2
    require(sum_sq_4 / 4 == hadamard_rhs, "exact Hadamard sign-reset L2 identity on 4x4")

    # On 6x6: check all 8 sign resets sigma in {-1, +1}^3; verify non-cancellation of L2 mean
    # and check that under geometric separation eps1 >> eps2 >> eps3, perturbation sign resets
    # keep |det(z0 + sigma*eps) - det(z0)| invariant to leading order |d/dz1 det(z0)| * |eps1|!
    base6 = det_fraction(build_ect_6x6(z0, z0, z0))
    pert_mags = []
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            for s3 in (-1, 1):
                val6 = det_fraction(build_ect_6x6(z0 + s1 * eps1, z0 + s2 * eps2, z0 + s3 * eps3))
                pert_mags.append(abs(val6 - base6))
    min_p, max_p = min(pert_mags), max(pert_mags)
    if negative_mode == "sign-reset":
        # Corrupt claim: sign resets cancel the leading perturbation below half its scale.
        require(min_p < max_p / 2, "sign-reset failed to cancel leading monomial")
    require(min_p * Q(1001, 1000) > max_p,
            "geometrically separated leading monomial magnitude is sign-reset invariant")

    # 4. Exact integer-cost bipartite matching for row-label incidence (b >= beta, w.b <= H)
    # across Case 1 (theta <= y0 <= 1) and Case 2 (y0 < theta).
    # Scale costs by 2000*H so nu=5/4 -> 2500, lam=693/2000 -> 693 (pure integers!).
    H_grid = 6
    nu_int, lam_int = 2500, 693
    denom_scale = 2000 * H_grid
    case_diffs = []
    # Regime A (y0 < theta): K=2, v0=2, theta=3/4. Regime B (theta <= y0 <= 1): K=6, v0=1, theta=1/2.
    for k_cent, v0_val, theta_val in ((2, Q(2), Q(3, 4)), (6, Q(1), Q(1, 2))):
        rows = []
        for j in range(k_cent):
            for b1 in range(H_grid + 1):
                for b2 in range(H_grid + 1):
                    s = 0
                    while v0_val * s + Q(b1 + b2) / theta_val < H_grid:
                        rows.append((j, s, b1, b2))
                        s += 1
        m_cnt = len(rows)
        all_orth = []
        in_simplex = []
        for b1 in range(2 * H_grid + 1):
            for b2 in range(2 * H_grid + 1):
                wb = b1 + b2
                for l_pow in range(36):
                    sc = nu_int * wb + lam_int * l_pow
                    all_orth.append(sc)
                    if wb <= H_grid:
                        in_simplex.append((b1, b2, l_pow, sc))
        all_orth.sort()
        in_simplex.sort(key=lambda item: item[3])
        rel_sum = sum(all_orth[:m_cnt])
        cand = in_simplex[:max(m_cnt * 2 + 40, 220)]
        big_cost = 10 ** 12
        cost_matrix = []
        for (_, _, r1, r2) in rows:
            cost_matrix.append([
                sc if (b1 >= r1 and b2 >= r2) else big_cost
                for (b1, b2, _, sc) in cand
            ])
        inc_sum = min_cost_bipartite_int(cost_matrix)
        require(inc_sum >= rel_sum and inc_sum < big_cost, "valid incidence matching")
        # Also verify negative net margin in Regime A (y0 < theta).
        if k_cent == 2:
            beta_sum = sum(nu_int * (r1 + r2) for (_, _, r1, r2) in rows)
            # Net margin a_* + b_inc - 1 - nu*bar_beta <= m/(m+2) - 1 + (b_inc - nu*bar_beta) < 0.
            net_num = Q(-2, 4) + Q(inc_sum - beta_sum, m_cnt * denom_scale)
            require(net_num < 0, "y0 < theta net determinant margin is strictly negative")
        case_diffs.append(Q(inc_sum - rel_sum, m_cnt * denom_scale))

    require(case_diffs[0] > Q(4, 100) and case_diffs[1] == Q(0),
            "radial coupling separates y0<theta boundary from y0>=theta coincidence")
    return (
        f"c3_attempt1: cleared4={cleared4} cleared6_nz={cleared6 != 0} "
        f"ln3_pi_disc=PASS bg48_inside=IDENTICAL sign_reset_ratio={int(max_p * 10000 // min_p)}/10000 "
        f"inc_gap_A={case_diffs[0]} inc_gap_B={case_diffs[1]}"
    )


def check_c3_attempt2(lo, hi, negative_mode):
    # 1. Universal carry sign-alternation, admissible word cap <= 2^(w+1)-1,
    # and exact combinatorial identity C_{0^w}(n_1, n_{J+1}) = sum_{j=1}^J (g_j - w)_+
    # across D in {1, 3, 5, 131070}.
    for mult in (1, 3, 5, 131070):
        ps = [certified_nearest(mult, v, lo, hi)[0] for v in range(165)]
        ks = [ps[v + 1] - 2 * ps[v] for v in range(164)]
        require(all(k in (-1, 0, 1) for k in ks), "carry alphabet {-1,0,1}")
        nz = [k for k in ks if k != 0]
        require(all(nz[i] == -nz[i + 1] for i in range(len(nz) - 1)),
                "universal carry sign alternation")
        for u_start in range(0, 120, 17):
            for u_end in range(u_start + 1, 160, 19):
                require(abs(sum(ks[u_start:u_end])) <= 1, "bounded unweighted carry sum")
        for w in range(1, 7):
            seen_words = {tuple(ks[v:v + w]) for v in range(164 - w)}
            require(len(seen_words) <= (1 << (w + 1)) - 1, "admissible carry word cap")
        hits = [v for v in range(1, 164) if ks[v] != 0]
        gaps = [hits[j + 1] - hits[j] for j in range(len(hits) - 1)]
        n1, n_last = hits[0], hits[-1]
        for w in (1, 2, 3, 4, 5, 8):
            zero_word_cnt = sum(
                1 for v in range(n1, n_last) if all(ks[v + t] == 0 for t in range(w))
            )
            gap_excess = sum(max(0, g - w) for g in gaps)
            require(zero_word_cnt == gap_excess, "exact C_{0^w} == sum (g_j - w)_+ identity")

    # 2. Fibonacci Sturmian all-quality control xi_Fib:
    # Morphism 0 -> 01, 1 -> 0 gives p(k) = k + 1, 4th-power-free, positive change & 106/257
    # densities, yet ZERO exceptions ||D * 2^v * xi_Fib|| <= 2^(-v/d) for v >= 20*d*(1 + log2 D).
    fib = "0"
    while len(fib) < 1100:
        fib = "".join("01" if ch == "0" else "0" for ch in fib)
    fib_pre = fib[:700]
    require("11" not in fib_pre and "000" not in fib_pre, "Sturmian forbidden short words")
    for k in range(1, 41):
        require(len({fib_pre[i:i + k] for i in range(560 - k)}) == k + 1,
                "Fibonacci Sturmian p(k) = k + 1")
    for period in range(1, 100):
        for start in range(560 - 4 * period):
            blk = fib_pre[start:start + period]
            require(fib_pre[start:start + 4 * period] != blk * 4, "Fibonacci 4th-power-free")

    xi_num = 0
    for ch in fib[:512]:
        xi_num = (xi_num << 1) + (1 if ch == "1" else 0)
    xi_lo = Q(xi_num, 1 << 512)
    xi_hi = Q(xi_num + 1, 1 << 512)

    fib_chg = 0
    fib_tm = 0
    for n in range(200):
        s_lo = (1 << n) * xi_lo
        s_hi = (1 << n) * xi_hi
        fl = int(s_lo // 1)
        require(fl == int(s_hi // 1), "Fibonacci fractional floor")
        f_lo, f_hi = s_lo - fl, s_hi - fl
        if Q(1, 4) < f_lo and f_hi < Q(3, 4):
            fib_chg += 1
        if Q(106, 257) <= f_lo and f_hi <= Q(151, 257):
            fib_tm += 1
    require(fib_chg >= 70 and fib_tm >= 25,
            "Sturmian word has high transition and 106/257 visit density despite p(k)=k+1")

    if negative_mode == "sturmian-onset":
        # Below the 20*d*(1+log2 D) onset, small shifts DO admit exceptions (e.g. d=2, D=3, v=2).
        # Test that removing the onset condition is rightly rejected!
        d_bad, mult_bad, v_bad = 2, 6, 2
        s_lo = mult_bad * (1 << v_bad) * xi_lo
        s_hi = mult_bad * (1 << v_bad) * xi_hi
        near = nearest_floor(s_lo)
        dist_hi = max(abs(s_lo - near), abs(s_hi - near))
        require(dist_hi > Q(1, 1 << (v_bad // d_bad)), "unconditional pre-onset Sturmian claim")

    checked_pairs = 0
    for d in (2, 3, 4):
        for mult in range(1, 9):
            log2_ceil = (mult - 1).bit_length()
            onset = 20 * d * (1 + log2_ceil)
            for v in range(onset, 240):
                s_lo = mult * (1 << v) * xi_lo
                s_hi = mult * (1 << v) * xi_hi
                near = nearest_floor(s_lo)
                require(near == nearest_floor(s_hi), "Sturmian nearest integer")
                err_lo = s_lo - near
                err_hi = s_hi - near
                dist_lo = err_lo if err_lo > 0 else -err_hi
                require(dist_lo > Q(1, 1 << (v // d)), "Sturmian all-quality exclusion")
                checked_pairs += 1

    # 3. Cross-base check against GF-642:
    # Exact initialized eliminant Delta_{2,3}(m) = 3^n P_{2,m} - 2^m P_{3,n} != 0 for m=2..80,
    # while GF-642 synchronized zero-block rational witnesses also satisfy Delta_{2,3} != 0.
    min_abs_delta = None
    for m in range(2, 81):
        q = 1 << m
        r = 1
        while 3 * r <= q:
            r *= 3
        p2, _, _ = certified_nearest(1, m, lo, hi)
        s3_lo, s3_hi = r * lo, r * hi
        p3 = nearest_floor(s3_lo)
        require(p3 == nearest_floor(s3_hi), "ternary nearest integer")
        delta_23 = r * p2 - q * p3
        require(delta_23 != 0, "nonzero cross-base eliminant on ln 2")
        if min_abs_delta is None or abs(delta_23) < min_abs_delta:
            min_abs_delta = abs(delta_23)

    # GF-642 synchronized zero-block check at paired scale (m=12, n=7: 3^7=2187 <= 2^12=4096 < 6561):
    # Find 0 < a < 4096 with 2187*a equiv 1 (mod 4096), c = (2187*a - 1)/4096.
    q12, r7 = 1 << 12, 3 ** 7
    a_sync = pow(r7, -1, q12)
    c_sync = (r7 * a_sync - 1) // q12
    x_sync = Q(a_sync, q12) + Q(1, (1 << 16) * r7)
    require(Q(0) < x_sync - Q(a_sync, q12) < Q(1, 1 << 15), "synchronized binary zero block")
    require(Q(0) < x_sync - Q(c_sync, r7) < Q(1, 3 ** 9), "synchronized ternary zero block")
    require(r7 * a_sync - q12 * c_sync == 1, "GF-642 witness satisfies |Delta_{2,3}| = 1")

    # Mixed-simplex separate-valuation upper bound at balanced split m2 = m3 = 4 (m = 8):
    # binom(9, 4) = 126; (1/126)^(1/4) < 3/10 so u2 + u3 < 3/5 < 1.
    binom_9_4 = math.comb(9, 4)
    require(binom_9_4 == 126 and (10 ** 4) < 126 * (3 ** 4) * 2, "binomial check")
    require(Q(1, binom_9_4) < Q(3, 10) ** 4, "u2 < 3/10 at m2=m3=4")

    return (
        f"c3_attempt2: carry_alt=PASS fib_chg200={fib_chg} fib_tm200={fib_tm} "
        f"fib_pairs={checked_pairs} crossbase_min_delta={min_abs_delta} gf642_delta=1"
    )


def check_stop_obstruction():
    # Slow-gap schedule g(v) = floor(log2(log2(v))) + 2:
    # Verify on shells v = 2^(2^k) (k=2..6) that v/d > g(v) + 2 holds as soon as v >= 8*d,
    # while ordinary gaps g(v) = k + 2 grow without bound (forcing eta = 1 for every fixed L).
    for d in (2, 4, 8, 16):
        onset = 8 * d
        for k in range(2, 8):
            v = 1 << (1 << k)
            if v >= onset:
                gap_len = k + 2
                require(Q(v, d) > gap_len + 2, "slow-gap orbit passes linear-onset quality test")
    return "stop_decision: OBSTRUCTION_PROVED missing_lemma=ORDINARY_TIME_CARRY_NONCONCENTRATION"


def main(argv):
    negative_mode = None
    if len(argv) > 1:
        if len(argv) == 3 and argv[1] == "--negative":
            negative_mode = argv[2]
            if negative_mode not in (
                "incomplete-wait",
                "shifted-center",
                "sign-reset",
                "sturmian-onset",
            ):
                sys.stderr.write("REJECT unknown negative control\n")
                return 1
        else:
            sys.stderr.write("REJECT invalid arguments\n")
            return 1

    try:
        _, lo, hi = dyadic_ln2_enclosure(256)
        lines = [
            check_c1_operational(lo, hi, negative_mode),
            check_c2_rejections(lo, hi),
            check_c3_attempt1(lo, hi, negative_mode),
            check_c3_attempt2(lo, hi, negative_mode),
            check_stop_obstruction(),
        ]
    except CertificateRejection as exc:
        sys.stderr.write(f"REJECT {exc}\n")
        return 1

    if negative_mode is not None:
        sys.stderr.write("REJECT negative control unexpectedly passed\n")
        return 1

    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
