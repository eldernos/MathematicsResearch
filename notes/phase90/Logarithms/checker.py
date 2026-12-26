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
                    num, rem = divmod(num, prev_pivot)
                    require(rem == 0, "inexact Bareiss pivot division")
                row_i[j] = num
        prev_pivot = piv_val
    return Q(sign * int_rows[size - 1][size - 1], scale_den)


def min_cost_bipartite_int(costs):
    rows = len(costs)
    require(rows > 0 and len(costs[0]) >= rows, "invalid bipartite dimensions")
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
    matched = [(p[j] - 1, j - 1) for j in range(1, cols + 1) if p[j] != 0]
    require(len(matched) == rows and {r for r, _ in matched} == set(range(rows)),
            "incomplete bipartite matching")
    primal_cost = sum(costs[r][c] for r, c in matched)
    require(primal_cost == -v[0], "Hungarian primal-dual mismatch")
    return primal_cost


def check_c1_operational(lo, hi, negative_mode):
    # Dual independent enclosures for ln 2 (BC-09) must overlap strictly.
    _, odd_lo, odd_hi = odd_ln2_enclosure(169)
    require(max(lo, odd_lo) < min(hi, odd_hi), "disjoint ln2 enclosures")

    # Target intervals satisfy [106/257, 151/257] strict subset of (1/4, 3/4):
    # x = 1/3 separates the interval tests, whereas x = 15/127 = 0.(0001111)_2
    # illustrates that orbitwise hit sets H_257(x) and H_chg(x) can coincide.
    for n in range(32):
        frac_third = Q((1 << n) % 3, 3)
        require(Q(1, 4) < frac_third < Q(3, 4), "1/3 transition interval check")
        require(not (Q(106, 257) <= frac_third <= Q(151, 257)), "1/3 misses 106/257")
    chg_127 = []
    tm_127 = []
    for n in range(14):
        frac_127 = Q((15 * (1 << n)) % 127, 127)
        if Q(1, 4) < frac_127 < Q(3, 4):
            chg_127.append(n)
        if Q(106, 257) <= frac_127 <= Q(151, 257):
            tm_127.append(n)
    require(len(chg_127) == 4 and chg_127 == tm_127,
            "run-3/4 word has coinciding transition and 106/257 hit sets")

    p_vals = []
    chg_hits = []
    tm_hits = []
    for n in range(165):
        p_n, e_lo, e_hi = certified_nearest(1, n, lo, hi)
        p_vals.append(p_n)
        dist_lo = e_lo if e_lo > 0 else -e_hi
        dist_hi = e_hi if e_lo > 0 else -e_lo
        require(not (dist_lo <= Q(1, 4) <= dist_hi), "ambiguous transition boundary")
        require(not (dist_lo <= Q(106, 257) <= dist_hi), "ambiguous 106/257 boundary")
        if n < 160:
            if dist_lo > Q(1, 4):
                chg_hits.append(n)
            if dist_lo >= Q(106, 257):
                tm_hits.append(n)
                require(dist_lo > Q(1, 4), "106/257 subset of transitions")
                require(3 * dist_lo - 1 >= Q(61, 257), "tripled 61/257 visit")

    carries = [p_vals[v + 1] - 2 * p_vals[v] for v in range(160)]
    require([v for v in range(160) if carries[v] != 0] == chg_hits,
            "nonzero carry equals transition hit")

    pos_hits = [n for n in chg_hits if n >= 1]
    n1 = pos_hits[0]
    # Test telescoping, incomplete-wait inversion, right-endpoint density minimum,
    # and the finite C1 excess-to-count implication (L=4, eta=1/2, C_1=C_0=0) on (n1, n_end].
    eta_half = Q(1, 2)
    l_cap = 4
    c1_implication_checks = 0
    for idx in range(len(pos_hits) - 1):
        n_cur = pos_hits[idx]
        n_next = pos_hits[idx + 1]
        j_count = idx + 1
        completed_gaps = [pos_hits[r + 1] - pos_hits[r] for r in range(idx)]
        full_gaps = completed_gaps + [n_next - n_cur]
        require(sum(full_gaps) == n_next - n1, "gap telescoping")
        excess_cur = sum(max(0, g - l_cap) for g in full_gaps)
        require(n_next - n1 <= l_cap * j_count + excess_cur, "C1 gap decomposition")
        require(excess_cur <= eta_half * n_next, "prefix excess meets eta=1/2 premise")
        densities = []
        for cutoff in range(n_cur + 1, n_next + 1):
            inc_wait = cutoff - n_cur
            require(1 <= inc_wait <= n_next - n_cur, "incomplete wait range")
            if negative_mode == "incomplete-wait" and n_next - n_cur >= 3 and cutoff == n_next:
                corrupted_clock = n1 + sum(completed_gaps)
                require(corrupted_clock == cutoff, "omitted incomplete wait")
            require(n1 + sum(completed_gaps) + inc_wait == cutoff, "incomplete wait inversion")
            require(Q(j_count) >= (1 - eta_half) * Q(cutoff, l_cap) - Q(n1, l_cap),
                    "C1 excess bound implies prefix count lower bound across incomplete wait")
            c1_implication_checks += 1
            densities.append(Q(j_count, cutoff))
        require(min(densities) == Q(j_count, n_next), "right-endpoint density minimum")

    j_total = len(pos_hits) - 1
    n_end = pos_hits[-1]
    gaps_all = [pos_hits[r + 1] - pos_hits[r] for r in range(j_total)]
    excess_l4 = sum(max(0, g - l_cap) for g in gaps_all)
    require(c1_implication_checks == n_end - n1, "all intervening cutoffs verified")
    return (
        f"c1_operational: chg_160={len(chg_hits)} tm257_160={len(tm_hits)} "
        f"pos_gaps={j_total} span={n1}..{n_end} excess_L4={excess_l4}"
    )


def check_c2_rejections(lo, hi):
    # Synthetic small-grid check (q_grid=16) illustrating periodic-background central-flip invariance
    # for zero background (GF-632) and period-8 de Bruijn background 00010111 (GF-633/634).
    v0, q_grid, seg_len, mult = 65536, 16, 16384, 5
    b_pow = 1 << ((seg_len // (8 * q_grid)).bit_length() - 1)
    width = b_pow * q_grid
    j_idx = b_pow
    while j_idx * q_grid <= width:
        j_idx += 4 * b_pow
    c_left, c_right = v0 + j_idx * q_grid, v0 + (j_idx + b_pow) * q_grid
    ell = (mult - 1).bit_length() + 2
    bg_cycle = (0, 0, 0, 1, 0, 1, 1, 1)
    require(q_grid % len(bg_cycle) == 0, "background period must divide q_grid")
    bg_diffs = None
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
        bg_diffs = diffs

    # Eventual vs first-cut Taylor failure:
    # 1. Exact bit-93 counterexample to first-cut failure: any x in [b93 - 2^-110, b93 - 2^-111]
    #    (within GF-633's 2^16 free initial bits) matches bits 1..92 of ln 2 and differs at bit 93,
    #    YET still passes cut s=93 before failing eventually (already by cut s=112).
    b93 = Q(6864597183463434168892683891, 1 << 93)
    x93_lo = b93 - Q(1, 1 << 110)
    x93_hi = b93 - Q(1, 1 << 111)
    ln2_92 = int(((1 << 92) * lo) // 1)
    require(ln2_92 == int(((1 << 92) * hi) // 1), "certified 92-bit prefix of ln 2")
    require(int(((1 << 92) * x93_lo) // 1) == int(((1 << 92) * x93_hi) // 1) == ln2_92,
            "bit-93 example agrees with ln 2 on bits 1..92")
    ln2_93 = int(((1 << 93) * lo) // 1)
    require(ln2_93 == int(((1 << 93) * hi) // 1), "certified 93-bit prefix of ln 2")
    x93_p93 = int(((1 << 93) * x93_lo) // 1)
    require(x93_p93 == int(((1 << 93) * x93_hi) // 1) and x93_p93 != ln2_93,
            "bit-93 example differs from ln 2 at bit 93")
    _, h93_lo, h93_hi = dyadic_ln2_enclosure(93)
    bit93_cut93_pass = (h93_lo < x93_lo < x93_hi < h93_hi)
    require(bit93_cut93_pass, "bit-93 example still passes s=93 Taylor enclosure")
    _, h112_lo, h112_hi = dyadic_ln2_enclosure(112)
    bit93_cut112_fail = (x93_hi < h112_lo or x93_lo > h112_hi)
    require(bit93_cut112_fail, "bit-93 example fails Taylor enclosure by s=112")

    # 2. Specific 48-bit rational splice x_splice fails exact s=52 Taylor enclosure (no slack).
    p48_floor = int(((1 << 48) * lo) // 1)
    require(p48_floor == int(((1 << 48) * hi) // 1), "certified 48-bit prefix of ln 2")
    x_splice = Q(p48_floor, 1 << 48) + Q(1, 1 << 80)
    _, h52_lo, h52_hi = dyadic_ln2_enclosure(52)
    require(h52_lo < lo and hi < h52_hi, "ln 2 satisfies exact s=52 Taylor enclosure")
    s52_splice_fail = not (h52_lo < x_splice < h52_hi)
    require(s52_splice_fail, "48-bit rational splice fails s=52 Taylor enclosure")

    # (c) Rationally displaced history x_lam = ln 2 + 7/2^64:
    # Keeps carries C_{v,w} for w > v >= 64 and Taylor cross-differences, fails H^(lam)(0) = 0;
    # and arbitrary shift +1/2 at s=1 alters reduced denominator of H_2(1) = 1/2 -> 1.
    h2_1, _, _ = dyadic_ln2_enclosure(1)
    require(h2_1.denominator == 2 and (h2_1 + Q(1, 2)).denominator == 1,
            "unselected shift at cut s=1 changes reduced denominator")
    lam = Q(7, 1 << 64)
    h2_32, _, _ = dyadic_ln2_enclosure(32)
    h3_21, _, _ = odd_ln2_enclosure(21)
    disp_init_fail = (Q(0) + lam != 0)
    require(disp_init_fail, "displaced initialization fails at s=0")
    for v in (64, 72, 80):
        p_true, e_true_lo, _ = certified_nearest(1, v, lo, hi)
        p_disp, e_disp_lo, _ = certified_nearest(1, v, lo + lam, hi + lam)
        require(p_disp == p_true + 7 * (1 << (v - 64)), "displaced numerator shift")
        require(e_disp_lo == e_true_lo, "displaced signed error invariance for v>=64")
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
    # computed by exact Laurent expansion of (3 - t - 2/t)^n / t for n = 1..6.
    poly = {0: Q(1)}
    step_laurent = {0: Q(3), 1: Q(-1), -1: Q(-2)}
    u3_tag = ""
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
        require(a_int >= 3 ** deg and c_int < 0, "Pade A_n >= 3^n and C_n < 0")
        u_lo = a_int * lo + c_int
        u_hi = a_int * hi + c_int
        require(Q(0) < u_lo < u_hi < lcm_deg * Q(1, 5 ** deg) and u_hi < Q(3, 5) ** deg,
                "positive Pade decay on ln 2")
        u_gf632_hi = a_int * Q(1, 1 << 65536) + c_int
        require(u_gf632_hi < 0, "zero-prefix GF-632 fails Pade sign already from n>=1")
        if deg == 3:
            require((a_int, c_int) == (378, -262) and u_gf632_hi < -261,
                    "exact n=3 Pade form 378*ln2 - 262 and GF-632 < -261")
            u3_tag = f"{a_int}*ln2{c_int}>0"
    return (
        f"c2_rejections: bg_flip={bg_diffs} "
        f"bit93_cut93={'PASS' if bit93_cut93_pass else 'FAIL'} "
        f"bit93_cut112={'FAIL' if bit93_cut112_fail else 'PASS'} "
        f"s52_splice={'FAIL' if s52_splice_fail else 'PASS'} "
        f"disp_init={'FAIL' if disp_init_fail else 'PASS'} "
        f"pade_U3={u3_tag}"
    )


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
        rows.append([Q(1), z1, y_val, y_val * z2, y_val * y_val, y_val * y_val * z3])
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
    require(e1_hi < 0 and e2_hi < 0 and abs(e2_lo) < Q(1, 200), "genuine v=21 approximant")
    c_12 = p2 - (1 << (v2 - v1)) * p1
    c_23 = p3 - (1 << (v3 - v2)) * p2
    require(c_12 != 0 and c_23 != 0, "distinct consecutive rational approximants")

    # 1. Sample 4x4 ECT minor and exact scope checks:
    #    - At v=(9, 21) on ln 2, cleared4 = 41660974 > 0 is quadratic in P_1.
    #    - At D=1, v=(0, 1) on ln 2, P_0 = P_1 = 1 gives cleared4 = 2 - 2 = 0 (not universally nonzero).
    #    - On 2x2 off-diagonal columns (X_1, X_2) at j=1, beta=0, s=0,1, det = -C_{1,2}/q_2 eliminates P_1 linearly.
    det4 = det_fraction(build_ect_4x4(Q(p1, q1), Q(p2, q2)))
    cleared4 = q1 * q2 * det4
    require(cleared4 == q1 * q2 - 2 * p1 * p2, "exact cleared 4x4 minor")
    require(cleared4 == (1 << (v1 + v2)) - (1 << (v2 - v1 + 1)) * (p1 * p1) - 2 * p1 * c_12,
            "translated carry form retains quadratic P_1^2 on M_4")
    require(det4 > 0, "4x4 minor positive at v=(9, 21)")
    p0_ln2, _, _ = certified_nearest(1, 0, lo, hi)
    p1_ln2, _, _ = certified_nearest(1, 1, lo, hi)
    require((p0_ln2, p1_ln2) == (1, 1)
            and det_fraction(build_ect_4x4(Q(p0_ln2, 1), Q(p1_ln2, 2))) == 0,
            "4x4 minor vanishes at D=1, v=(0, 1)")
    det2_offdiag = det_fraction([[Q(p1, q1), Q(p2, q2)], [Q(1), Q(1)]])
    require(det2_offdiag == Q(-c_12, q2), "2x2 off-diagonal minor eliminates P_1 linearly")

    # Monotone enclosure of unperturbed 1 - 2*(ln 2)^2 > 0 on [lo, hi], plus 6x6 sample at v=(9,21,35)
    # and rational evaluations at lo, hi (interior positivity comes from the paper ECT Wronskian proof).
    unpert4_lo = 1 - 2 * hi * hi
    unpert4_hi = 1 - 2 * lo * lo
    require(Q(39, 1000) < unpert4_lo < unpert4_hi < Q(40, 1000),
            "unperturbed 4x4 ECT determinant enclosure")
    det6 = det_fraction(build_ect_6x6(Q(p1, q1), Q(p2, q2), Q(p3, q3)))
    cleared6 = q1 * q2 * q3 * det6
    require(cleared6.denominator == 1 and cleared6 != 0, "6x6 cleared integer minor nonzero")
    det6_unpert_lo = det_fraction(build_ect_6x6(lo, lo, lo))
    det6_unpert_hi = det_fraction(build_ect_6x6(hi, hi, hi))
    require(det6 > 0 and det6_unpert_lo > 0 and det6_unpert_hi > 0,
            "6x6 sample and endpoint evaluations positive at centers 1, 2, 4")

    # Displayed configuration comparisons: ln 3 center y1=3 vs y1=2, and repeated fibre y1=1
    # with a supplied nonzero rational additive coordinate (illustrating fibre collapse, not enclosing pi).
    _, ln3_lo, ln3_hi = odd_ln3_enclosure(259)
    p1_ln3, _, _ = certified_nearest(1, v1, ln3_lo, ln3_hi)
    p2_ln3, _, _ = certified_nearest(1, v2, ln3_lo, ln3_hi)
    det4_ln3_true = det_fraction(build_ect_4x4(Q(p1_ln3, q1), Q(p2_ln3, q2), y1=Q(3)))
    det4_ln3_wrong = det_fraction(build_ect_4x4(Q(p1_ln3, q1), Q(p2_ln3, q2), y1=Q(2)))
    ln3_pi_ok = (
        det4_ln3_true > 0
        and det4_ln3_wrong < 0
        and det_fraction([[Q(1), Q(1)], [Q(1), Q(1)]]) == 0
        and det_fraction([[Q(1), Q(0)], [Q(1), Q(1608, 512)]]) == Q(1608, 512)
    )
    require(ln3_pi_ok, "ln 3 center and repeated-fibre configuration checks")

    # 2. Mandatory Control (i): Shifted initial phase (coarse +1/2 and fine 48-bit rational splice).
    p1_half, _, _ = certified_nearest(1, v1, lo + Q(1, 2), hi + Q(1, 2))
    p2_half, _, _ = certified_nearest(1, v2, lo + Q(1, 2), hi + Q(1, 2))
    det4_half = det_fraction(build_ect_4x4(Q(p1_half, q1), Q(p2_half, q2)))
    if negative_mode == "shifted-center":
        require(det4_half > 0, "shifted phase lost ECT positivity")
    require(det4_half < -Q(9, 5), "coarse shift x+1/2 flips ECT sign and loses cancellation")

    p48_floor = int(((1 << 48) * lo) // 1)
    x_bg = Q(p48_floor, 1 << 48) + Q(1, 1 << 80)
    p1_bg, _, _ = certified_nearest(1, v1, x_bg, x_bg)
    p2_bg, _, _ = certified_nearest(1, v2, x_bg, x_bg)
    p3_bg, _, _ = certified_nearest(1, v3, x_bg, x_bg)
    require((p1_bg, p2_bg, p3_bg) == (p1, p2, p3),
            "48-bit rational splice has identical numerators at v=9,21,35")
    det6_bg_inside = det_fraction(build_ect_6x6(Q(p1_bg, q1), Q(p2_bg, q2), Q(p3_bg, q3)))
    bg_inside_eq = (det6_bg_inside == det6)
    require(bg_inside_eq, "6x6 true-center minor is identical where rounding margins hold")
    v_late = 60
    q_late = 1 << v_late
    p_late_ln2, _, _ = certified_nearest(1, v_late, lo, hi)
    p_late_bg, _, _ = certified_nearest(1, v_late, x_bg, x_bg)
    require(p_late_bg != p_late_ln2 and abs(Q(p_late_bg, q_late) - lo) > Q(1, 1 << 52),
            "for this fixed splice, post-prefix approximant error approaches its displacement")

    # 3. Mandatory Control (ii): Exact 4-reset parity identity on M_4, finite 8-reset evaluation on M_6
    # around rational reference z0 = 693147/1000000 at (2^-11, 2^-24, 2^-38), and equal-weight tie
    # eps1*eps3 - eps2^2 == 0 at (t, t^2, t^3) showing geometric separation does NOT prevent ties.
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
            require(val == poly_val, "exact 4x4 monomial identity")
            sum_sq_4 += val * val
    hadamard_rhs = c00 * c00 + (c10 * eps1) ** 2 + (c01 * eps2) ** 2 + (c11 * eps1 * eps2) ** 2
    require(sum_sq_4 / 4 == hadamard_rhs, "exact 4-reset parity L2 identity on 4x4")

    t_tie = Q(1, 1 << 12)
    tie_e1, tie_e2, tie_e3 = t_tie, t_tie * t_tie, t_tie * t_tie * t_tie
    require(tie_e1 > 1000 * tie_e2 and tie_e2 > 1000 * tie_e3 and tie_e1 * tie_e3 - tie_e2 * tie_e2 == 0,
            "geometrically separated magnitudes still admit equal-weight tie cancellation")

    base6 = det_fraction(build_ect_6x6(z0, z0, z0))
    pert_mags = []
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            for s3 in (-1, 1):
                val6 = det_fraction(build_ect_6x6(z0 + s1 * eps1, z0 + s2 * eps2, z0 + s3 * eps3))
                pert_mags.append(abs(val6 - base6))
    min_p, max_p = min(pert_mags), max(pert_mags)
    if negative_mode == "sign-reset":
        require(min_p < max_p / 2, "sign-reset failed to cancel leading monomial")
    require(min_p * Q(1001, 1000) > max_p, "finite 8-reset sample spread check at z0=693147/1000000")
    floored_ratio = int(max_p * 10000 // min_p)

    # 4. Exact integer-cost bipartite matching for RELAXED row-label incidence (b >= beta, w.b <= H)
    # at H=6 (testing Theorem 3.1(1-2)'s relaxed matching functional only, NOT surviving determinants),
    # plus finite witnesses that History D2 remains open (P^0 cancellation on (X, X^2) and D=3 parity).
    H_grid = 6
    nu_int, lam_int = 2500, 693
    denom_scale = 2000 * H_grid
    case_diffs = []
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
        for b1 in range(H_grid + 1):
            for b2 in range(H_grid - b1 + 1):
                wb = b1 + b2
                for l_pow in range(m_cnt):
                    all_orth.append(nu_int * wb + lam_int * l_pow)
        for wb_hi in range(H_grid + 1, 2 * H_grid + 1):
            for mult_b in range(wb_hi + 1):
                for l_pow in range(m_cnt):
                    all_orth.append(nu_int * wb_hi + lam_int * l_pow)
        all_orth.sort()
        rel_sum = sum(all_orth[:m_cnt])

        # Provably complete candidate pool: at each (b1, b2) in {b1 + b2 <= H_grid}, at most
        # dom_cnt rows satisfy (r1 <= b1, r2 <= b2), and smaller l_pow strictly dominates larger l_pow.
        cand = []
        for b1 in range(H_grid + 1):
            for b2 in range(H_grid - b1 + 1):
                dom_cnt = sum(1 for (_, _, r1, r2) in rows if r1 <= b1 and r2 <= b2)
                wb = b1 + b2
                for l_pow in range(dom_cnt):
                    cand.append((b1, b2, l_pow, nu_int * wb + lam_int * l_pow))
        big_cost = 10 ** 12
        cost_matrix = []
        for (_, _, r1, r2) in rows:
            cost_matrix.append([
                sc if (b1 >= r1 and b2 >= r2) else big_cost
                for (b1, b2, _, sc) in cand
            ])
        inc_sum = min_cost_bipartite_int(cost_matrix)
        require(inc_sum >= rel_sum and inc_sum < big_cost, "valid relaxed incidence matching")
        if k_cent == 2:
            beta_sum = sum(nu_int * (r1 + r2) for (_, _, r1, r2) in rows)
            net_num = Q(-2, 4) + Q(inc_sum - beta_sum, m_cnt * denom_scale)
            require(net_num < 0, "y0 < theta relaxed net margin is strictly negative")
        case_diffs.append(Q(inc_sum - rel_sum, m_cnt * denom_scale))

    require(case_diffs[0] > Q(4, 100) and case_diffs[1] == Q(0),
            "relaxed matching separates y0<theta boundary from y0>=theta coincidence")

    # History D2 openness witnesses:
    # (i) On columns (X, X^2) at j=1,2, equal s=2 < T, beta=0, each row individually permits top degree
    #     ([t^2]G^2 = 1 != 0), yet det([[g, 2c*g + g2], [g, 4c*g + g2]]) = 2*c*g^2 has zero c^0 term.
    g_s2, g2_s2 = Q(-1, 2), Q(1)
    for c_test in (Q(0), Q(355, 512)):
        d_xx2 = det_fraction([[g_s2, 2 * c_test * g_s2 + g2_s2], [g_s2, 4 * c_test * g_s2 + g2_s2]])
        require(d_xx2 == 2 * c_test * g_s2 * g_s2, "numerator-free term vanishes on (X, X^2) minor")
    # (ii) At v=2 for ln 2, unit numerator P_2^(1)=3 is odd, whereas D=3 gives P_2^(3)=8, gcd(8, 12)=4.
    p2_d1, _, _ = certified_nearest(1, 2, lo, hi)
    p2_d3, _, _ = certified_nearest(3, 2, lo, hi)
    require(p2_d1 == 3 and p2_d3 == 8 and math.gcd(p2_d3, 3 * (1 << 2)) == 4,
            "run of x alone does not force odd P_v^(D) for D>1")

    return (
        f"c3_attempt1: cleared4={cleared4} cleared6_nz={cleared6 != 0} "
        f"ln3_pi_disc={'PASS' if ln3_pi_ok else 'FAIL'} "
        f"bg48_inside={'IDENTICAL' if bg_inside_eq else 'DIFF'} "
        f"sign_reset_floor_ratio={floored_ratio}/10000 "
        f"relaxed_inc_gap_A={case_diffs[0]} relaxed_inc_gap_B={case_diffs[1]}"
    )


def floor_k_over_phi(k):
    # Exact integer floor(k / phi) for k >= 0 using m < k / phi <=> 2*k > m and 5*m^2 < (2*k - m)^2.
    if k == 0:
        return 0
    lo_m, hi_m = 0, k
    while lo_m < hi_m:
        mid = (lo_m + hi_m + 1) // 2
        if 2 * k > mid and 5 * mid * mid < (2 * k - mid) * (2 * k - mid):
            lo_m = mid
        else:
            hi_m = mid - 1
    return lo_m


def check_c3_attempt2(lo, hi, negative_mode):
    # 1. Universal carry sign-alternation, admissible word cap <= 2^(w+1)-1,
    # and exact combinatorial identity C_{0^w}(n_1, n_{J+1}) = sum_{j=1}^J (g_j - w)_+
    # across D in {1, 3, 5, 131070}. Compute 173 shifts so v+w stays strictly inside ks.
    carry_alt_ok = True
    for mult in (1, 3, 5, 131070):
        ps = [certified_nearest(mult, v, lo, hi)[0] for v in range(173)]
        ks = [ps[v + 1] - 2 * ps[v] for v in range(172)]
        ks_164 = ks[:164]
        require(all(k in (-1, 0, 1) for k in ks), "carry alphabet {-1,0,1}")
        nz = [k for k in ks_164 if k != 0]
        if not all(nz[i] == -nz[i + 1] for i in range(len(nz) - 1)):
            carry_alt_ok = False
        require(carry_alt_ok, "universal carry sign alternation")
        for u_start in range(0, 120, 17):
            for u_end in range(u_start + 1, 160, 19):
                require(abs(sum(ks_164[u_start:u_end])) <= 1, "bounded unweighted carry sum")
        for w in range(1, 7):
            seen_words = {tuple(ks_164[v:v + w]) for v in range(164 - w + 1)}
            require(len(seen_words) <= (1 << (w + 1)) - 1, "admissible carry word cap")
        hits = [v for v in range(1, 164) if ks_164[v] != 0]
        gaps = [hits[j + 1] - hits[j] for j in range(len(hits) - 1)]
        n1, n_last = hits[0], hits[-1]
        for w in (1, 2, 3, 4, 5, 8):
            require(n_last + w <= len(ks), "lookahead window within certified carry array")
            zero_word_cnt = sum(
                1 for v in range(n1, n_last) if all(ks[v + t] == 0 for t in range(w))
            )
            gap_excess = sum(max(0, g - w) for g in gaps)
            require(zero_word_cnt == gap_excess, "exact C_{0^w} == sum (g_j - w)_+ identity")

    # 2. Fibonacci Sturmian all-quality control xi_Fib = sum_{n>=1} 2^{-floor(n*phi^2)}:
    # Fixed point w_Fib = 01001010... of 0 -> 01, 1 -> 0 is the exact bitwise complement of the
    # Beatty word b_k = floor((k+1)/phi) - floor(k/phi) = 10110101... (1 - xi_Fib = sum 2^{-floor(n*phi)}).
    fib = "0"
    while len(fib) < 1100:
        fib = "".join("01" if ch == "0" else "0" for ch in fib)
    fib_pre = fib[:700]
    beatty_pre = "".join(
        str(floor_k_over_phi(k + 1) - floor_k_over_phi(k)) for k in range(1, 701)
    )
    fib_comp_ok = (beatty_pre == "".join("0" if ch == "1" else "1" for ch in fib_pre))
    require(fib_comp_ok and fib_pre.startswith("01001010") and beatty_pre.startswith("10110101"),
            "Beatty sum word is exact bitwise complement of Fibonacci morphism word")
    require("11" not in fib_pre and "000" not in fib_pre, "Sturmian forbidden short words")
    fib_560 = fib_pre[:560]
    for k in range(1, 41):
        require(len({fib_560[i:i + k] for i in range(560 - k + 1)}) == k + 1,
                "Fibonacci Sturmian p(k) = k + 1 across all starts in 560-bit prefix")
    for period in range(1, 100):
        for start in range(560 - 4 * period + 1):
            blk = fib_560[start:start + period]
            require(fib_560[start:start + 4 * period] != blk * 4, "Fibonacci 4th-power-free")

    # Verify [36/64, 37/64) cylinder for factor 100100 at offset 6 and periodic convergent determinants.
    require(fib_pre[6:12] == "100100" and Q(106, 257) < Q(36, 64) < Q(37, 64) < Q(151, 257),
            "factor 100100 cylinder lies strictly inside [106/257, 151/257]")
    w_prev, w_cur = "0", "01"
    for k_idx in range(3, 12):
        a_prev = int(w_prev, 2)
        q_prev = (1 << len(w_prev)) - 1
        a_cur = int(w_cur, 2)
        q_cur = (1 << len(w_cur)) - 1
        cross_det = q_prev * a_cur - q_cur * a_prev
        expected_sign = 1 if (k_idx - 1) % 2 == 0 else -1
        require(cross_det == expected_sign, "Fibonacci periodic convergent cross determinant +-1")
        w_prev, w_cur = w_cur, w_cur + w_prev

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
        require(not (f_lo <= Q(1, 4) <= f_hi) and not (f_lo <= Q(3, 4) <= f_hi),
                "unambiguous Fibonacci transition test")
        require(not (f_lo <= Q(106, 257) <= f_hi) and not (f_lo <= Q(151, 257) <= f_hi),
                "unambiguous Fibonacci 106/257 test")
        if Q(1, 4) < f_lo and f_hi < Q(3, 4):
            fib_chg += 1
        if Q(106, 257) <= f_lo and f_hi <= Q(151, 257):
            fib_tm += 1
    require(fib_chg >= 70 and fib_tm >= 25, "certified Fibonacci hit counts on shifts 0..199")

    if negative_mode == "sturmian-onset":
        # Below the 20*d*(1+log2 D) onset, small shifts DO admit exceptions (e.g. d=2, D=6, v=2).
        d_bad, mult_bad, v_bad = 2, 6, 2
        s_lo = mult_bad * (1 << v_bad) * xi_lo
        s_hi = mult_bad * (1 << v_bad) * xi_hi
        near = nearest_floor(s_lo)
        dist_hi = max(abs(s_lo - near), abs(s_hi - near))
        require(dist_hi > Q(1, 1 << (v_bad // d_bad)), "unconditional pre-onset Sturmian claim")

    # Test ALL triples in d in {2,3,4}, D in {1..8}, v < 240 satisfying the EXACT unrounded onset
    # v >= 20*d*(1 + log2 D) <=> 2^(v - 20*d) >= D^(20*d) (including D=3, d=4, v=207).
    checked_pairs = 0
    saw_rounding_edge = False
    for d in (2, 3, 4):
        for mult in range(1, 9):
            rhs_pow = mult ** (20 * d)
            for v in range(20 * d, 240):
                if (1 << (v - 20 * d)) >= rhs_pow:
                    if (d, mult, v) == (4, 3, 207):
                        saw_rounding_edge = True
                    s_lo = mult * (1 << v) * xi_lo
                    s_hi = mult * (1 << v) * xi_hi
                    near = nearest_floor(s_lo)
                    require(near == nearest_floor(s_hi), "Sturmian nearest integer")
                    err_lo = s_lo - near
                    err_hi = s_hi - near
                    dist_lo = err_lo if err_lo > 0 else -err_hi
                    require(dist_lo > Q(1, 1 << (v // d)), "Sturmian floored-exponent exclusion")
                    require(((dist_lo.numerator ** d) << v) > (dist_lo.denominator ** d),
                            "Sturmian exact-exponent exclusion")
                    checked_pairs += 1
    require(saw_rounding_edge, "exact onset sweep includes D=3, d=4, v=207 rounding-gap triple")

    # 3. Paired cross-base eliminant Delta_{2,3}(m) = 3^n P_{2,m} - 2^m P_{3,n} != 0 for m=2..80,
    # corrected weighted bound |e_3| + (r/q)|e_2| >= 1/q, and individual j=1 Bezout overlap witness.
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
        for x_end in (lo, hi):
            e2_x = q * x_end - p2
            e3_x = r * x_end - p3
            require(abs(e3_x) + Q(r, q) * abs(e2_x) >= Q(1, q),
                    "corrected cross-base weighted inequality |e_3| + (r/q)|e_2| >= 1/q")
        if min_abs_delta is None or abs(delta_23) < min_abs_delta:
            min_abs_delta = abs(delta_23)

    # Individual j=1 Bezout witness at paired scale (m=12, n=7: r=2187 <= q=4096 < 6561):
    # At exact anchor x_anc = a_sync/q12, |e_3| + (r/q)|e_2| = 1/q12 >= 1/q12 holds,
    # whereas the reversed weight |e_2| + (r/q)|e_3| = r7/q12^2 < 1/q12 fails.
    q12, r7 = 1 << 12, 3 ** 7
    a_sync = pow(r7, -1, q12)
    c_sync = (r7 * a_sync - 1) // q12
    x_anc = Q(a_sync, q12)
    e2_anc = q12 * x_anc - a_sync
    e3_anc = r7 * x_anc - c_sync
    require(e2_anc == 0 and e3_anc == Q(1, q12), "Bezout anchor errors")
    require(abs(e3_anc) + Q(r7, q12) * abs(e2_anc) == Q(1, q12)
            and abs(e2_anc) + Q(r7, q12) * abs(e3_anc) == Q(r7, q12 * q12) < Q(1, q12),
            "anchor verifies corrected weight and refutes reversed weight")
    x_sync = x_anc + Q(1, (1 << 16) * r7)
    require(Q(0) < x_sync - Q(a_sync, q12) < Q(1, 1 << 15), "synchronized binary zero block")
    require(Q(0) < x_sync - Q(c_sync, r7) < Q(1, 3 ** 9), "synchronized ternary zero block")
    bezout_delta = r7 * a_sync - q12 * c_sync
    require(bezout_delta == 1, "j=1 Bezout overlap witness satisfies Delta_{2,3} = 1")

    return (
        f"c3_attempt2: carry_alt={'PASS' if carry_alt_ok else 'FAIL'} "
        f"fib_comp={'PASS' if fib_comp_ok else 'FAIL'} "
        f"fib_chg200={fib_chg} fib_tm200={fib_tm} "
        f"fib_pairs={checked_pairs} crossbase_min_delta={min_abs_delta} bezout_j1_delta={bezout_delta}"
    )


def slow_omega(v):
    # Exact integer omega(v) = floor(log2(log2(v + 4))) + 2 for v >= 0 (with the +4 shift).
    require(v >= 0, "negative shift in slow_omega")
    m_val = v + 4
    lg1 = m_val.bit_length() - 1
    lg2 = lg1.bit_length() - 1
    require((1 << (1 << lg2)) <= m_val < (1 << (1 << (lg2 + 1))), "exact double-log floor")
    return lg2 + 2


def check_stop_obstruction():
    # Explicit slow-gap binary sequence x_slow = sum_{j>=1} 2^{-s_j} with isolated ones at
    # s_1 = 2, s_{j+1} = s_j + omega(s_j) + 1, where omega(v) = floor(log2(log2(v + 4))) + 2.
    one_positions = [2]
    while one_positions[-1] < 1100:
        s_cur = one_positions[-1]
        one_positions.append(s_cur + slow_omega(s_cur) + 1)
    one_set = set(one_positions)

    # Enclosure [slow_lo, slow_hi] from first 1024 fractional bits.
    slow_num = 0
    for pos in range(1, 1025):
        slow_num = (slow_num << 1) + (1 if pos in one_set else 0)
    slow_lo = Q(slow_num, 1 << 1024)
    slow_hi = Q(slow_num + 1, 1 << 1024)

    # 1. Distinguish one-position gaps (omega(s_j) + 1) from transition gaps on H_chg,
    #    which alternate strictly between 1 and omega(s_j).
    chg_slow = []
    for v in range(520):
        _, e_lo, e_hi = certified_nearest(1, v, slow_lo, slow_hi)
        dist_lo = e_lo if e_lo > 0 else -e_hi
        dist_hi = e_hi if e_lo > 0 else -e_lo
        require(not (dist_lo <= Q(1, 4) <= dist_hi), "unambiguous slow-gap transition boundary")
        if dist_lo > Q(1, 4):
            chg_slow.append(v)
        # Loose universal distance lower bound ||2^v x_slow|| > 2^{-omega(v) - 3}.
        require(dist_lo > Q(1, 1 << (slow_omega(v) + 3)), "slow-gap universal distance bound")

    pos_chg = [v for v in chg_slow if v >= 1]
    slow_gaps = [pos_chg[i + 1] - pos_chg[i] for i in range(len(pos_chg) - 1)]
    # s_1 = 2 gives transitions at n=0 ('01') and n=1 ('10'), so positive transitions start at n_1 = 1
    # with gaps alternating: omega(s_1), 1, omega(s_2), 1, ...
    alt_gaps_ok = all(
        (slow_gaps[idx] == 1 if idx % 2 == 1 else slow_gaps[idx] == slow_omega(one_positions[idx // 2]))
        for idx in range(len(slow_gaps))
    )
    require(alt_gaps_ok and len(slow_gaps) >= 160, "transition gaps alternate between omega(s_j) and 1")
    slow_span = pos_chg[-1] - pos_chg[0]
    slow_excess_l2 = sum(max(0, g - 2) for g in slow_gaps)

    # 2. Verify certified post-onset exclusion ||2^v x_slow|| > 2^{-v/d} above the SUPERLINEAR onset
    #    V_0(d, 1) = 8 * d * (log2(log2(d)) + 2) for exact dyadic-tower qualities d in {2, 4, 16}
    #    both on the constructed prefix (v < 520) and on dyadic-tower shells v = 2^(2^k) (k = 2..8).
    prefix_checked = 0
    for r_exp, d_val in ((0, 2), (1, 4), (2, 16)):
        onset_super = 8 * d_val * (r_exp + 2)
        for v in range(onset_super, 520):
            require(Q(v, d_val) > slow_omega(v) + 3, "superlinear onset beats omega(v) + 3")
            _, e_lo, e_hi = certified_nearest(1, v, slow_lo, slow_hi)
            dist_lo = e_lo if e_lo > 0 else -e_hi
            require(((dist_lo.numerator ** d_val) << v) > (dist_lo.denominator ** d_val),
                    "certified post-onset slow-gap exclusion")
            prefix_checked += 1

    shell_checked = 0
    for r_exp, d_val in ((0, 2), (1, 4), (2, 16), (3, 256)):
        onset_super = 8 * d_val * (r_exp + 2)
        for k in range(2, 9):
            v = 1 << (1 << k)
            om_v = slow_omega(v)
            require(om_v == k + 2, "omega(2^(2^k) + 4) == k + 2 for k >= 2")
            if v >= onset_super:
                require(Q(v, d_val) > om_v + 3, "superlinear-onset shell inequality")
                shell_checked += 1

    # Also verify that a fixed linear onset v >= 2*d fails at large shell (k=5: v/d = 2 < omega(v) = 7).
    v_lin = 1 << (1 << 5)
    d_lin = v_lin // 2
    require(Q(v_lin, d_lin) < slow_omega(v_lin), "constant linear onset fails for unbounded omega")

    return (
        f"stop_decision: slow_alt_gaps={'PASS' if alt_gaps_ok else 'FAIL'} "
        f"slow_prefix_post_onset={prefix_checked} slow_shell_post_onset={shell_checked} "
        f"slow_excess_L2={slow_excess_l2}/{slow_span}"
    )


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(newline="\n")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(newline="\n")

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
