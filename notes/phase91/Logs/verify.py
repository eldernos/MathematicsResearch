from fractions import Fraction as Q
from itertools import combinations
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


def certified_nearest(multiplier, shift, lo, hi):
    scale = multiplier * (1 << shift)
    p_lo = nearest_floor(scale * lo)
    p_hi = nearest_floor(scale * hi)
    require(p_lo == p_hi, "dyadic cylinder boundary")
    err_lo = scale * lo - p_lo
    err_hi = scale * hi - p_lo
    require(Q(-1, 2) < err_lo <= err_hi < Q(1, 2), "signed remainder range")
    require(err_hi < 0 or err_lo > 0, "tie or zero straddle")
    return p_lo, err_lo, err_hi


def det_fraction(matrix):
    size = len(matrix)
    if size == 0:
        return Q(1)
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


def rank_fraction(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows = [list(r) for r in matrix]
    nrows, ncols = len(rows), len(rows[0])
    rk = 0
    for c in range(ncols):
        piv = None
        for i in range(rk, nrows):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        for i in range(rk + 1, nrows):
            if rows[i][c] != 0:
                fac = rows[i][c] / pv
                for j in range(c, ncols):
                    rows[i][j] -= fac * rows[rk][j]
        rk += 1
        if rk == nrows:
            break
    return rk


def min_cost_bipartite_int(costs):
    nrows = len(costs)
    require(nrows > 0 and len(costs[0]) >= nrows, "invalid bipartite dimensions")
    ncols = len(costs[0])
    inf = 10 ** 18
    u = [0] * (nrows + 1)
    v = [0] * (ncols + 1)
    p = [0] * (ncols + 1)
    way = [0] * (ncols + 1)
    for i in range(1, nrows + 1):
        p[0] = i
        j0 = 0
        minv = [inf] * (ncols + 1)
        used = [False] * (ncols + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf
            j1 = 0
            cur_row = costs[i0 - 1]
            for j in range(1, ncols + 1):
                if not used[j]:
                    cur = cur_row[j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(ncols + 1):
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
    matched = [(p[j] - 1, j - 1) for j in range(1, ncols + 1) if p[j] != 0]
    require(len(matched) == nrows and {r for r, _ in matched} == set(range(nrows)),
            "incomplete bipartite matching")
    primal_cost = sum(costs[r][c] for r, c in matched)
    require(primal_cost == -v[0], "Hungarian primal-dual mismatch")
    return primal_cost


def check_target_cc98(lo, hi, negative_mode):
    # Dual enclosures of BC-09 (ln 2) must overlap strictly.
    _, odd_lo, odd_hi = odd_ln2_enclosure(169)
    require(max(lo, odd_lo) < min(hi, odd_hi), "disjoint ln 2 enclosures")

    # Certified nearest numerators P_v, signed errors e_v, and carries k_v on shifts 0..172.
    ps = [certified_nearest(1, v, lo, hi)[0] for v in range(173)]
    ks = [ps[v + 1] - 2 * ps[v] for v in range(172)]
    require(all(k in (-1, 0, 1) for k in ks), "carry alphabet {-1,0,1}")
    nz_160 = [k for k in ks[:160] if k != 0]
    require(all(nz_160[i] == -nz_160[i + 1] for i in range(len(nz_160) - 1)),
            "strict carry sign alternation")

    pos_hits = [v for v in range(1, 160) if ks[v] != 0]
    n1, n_end = pos_hits[0], pos_hits[-1]
    gaps = [pos_hits[j + 1] - pos_hits[j] for j in range(len(pos_hits) - 1)]
    j_total = len(gaps)
    require(sum(gaps) == n_end - n1, "exact gap telescoping")

    # Exact CC-98 equivalence C_{0^w}(n1, n_{J+1}) = sum_{j=1}^J (g_j - w)_+ and incomplete-wait inversion.
    excess_w4 = 0
    for w in (1, 2, 3, 4, 6):
        c_zero = sum(1 for v in range(n1, n_end) if all(ks[v + t] == 0 for t in range(w)))
        g_exc = sum(max(0, g - w) for g in gaps)
        require(c_zero == g_exc, "CC-98 zero-carry window identity")
        if w == 4:
            excess_w4 = c_zero

    for idx in range(j_total):
        n_cur, n_next = pos_hits[idx], pos_hits[idx + 1]
        j_cnt = idx + 1
        completed = gaps[:idx]
        dens = []
        for cutoff in range(n_cur + 1, n_next + 1):
            inc_wait = cutoff - n_cur
            if negative_mode == "incomplete-wait" and n_next - n_cur >= 3 and cutoff == n_next:
                require(n1 + sum(completed) == cutoff, "omitted incomplete wait")
            require(n1 + sum(completed) + inc_wait == cutoff, "incomplete-wait clock identity")
            dens.append(Q(j_cnt, cutoff))
        require(min(dens) == Q(j_cnt, n_next), "right-endpoint density minimum")

    return (
        f"target_cc98: ln2_dual=PASS hits_160={len(nz_160)} pos_gaps={j_total} "
        f"span={n1}..{n_end} C_0000={excess_w4}"
    )


def log1p_power_coeff(r, s):
    # Exact [t^s] (log(1+t))^r for r, s >= 0 via polynomial multiplication truncated at s.
    if r == 0:
        return Q(1) if s == 0 else Q(0)
    if s < r:
        return Q(0)
    # Represent log(1+t) mod t^(s+1)
    log_ser = [Q(0)] + [Q((-1) ** (k - 1), k) for k in range(1, s + 1)]
    cur = [Q(0)] * (s + 1)
    cur[0] = Q(1)
    for _ in range(r):
        nxt = [Q(0)] * (s + 1)
        for i in range(s + 1):
            if cur[i] == 0:
                continue
            for j in range(1, s + 1 - i):
                nxt[i + j] += cur[i] * log_ser[j]
        cur = nxt
    return cur[s]


def U_entry(row, lab):
    j, r, beta = row
    b, l = lab
    if l < r or any(bi < betai for bi, betai in zip(b, beta)):
        return Q(0)
    d = sum(b) - sum(beta) + (l - r)
    if j == 0 and d > 0:
        return Q(0)
    val = Q(math.comb(l, r)) * (Q(j) ** d)
    for bi, betai in zip(b, beta):
        val *= math.comb(bi, betai)
    return val


def A_u_entry(row, lab, eps, x_val):
    j, r, beta = row
    b, l = lab
    u_val = U_entry(row, lab)
    if u_val == 0:
        return Q(0)
    val = u_val * (x_val ** (l - r))
    for bi, betai, ei in zip(b, beta, eps):
        val *= ei ** (bi - betai)
    return val


def A_t_entry(row, lab, eps, x_val):
    # Original t-basis entry: C(b, beta) * eps^{b-beta} * j^{|b|-|beta|} * [t^s] (j*x + log(1+t))^l
    j, s, beta = row
    b, l = lab
    if any(bi < betai for bi, betai in zip(b, beta)):
        return Q(0)
    db = sum(b) - sum(beta)
    if j == 0 and db > 0:
        return Q(0)
    pref = Q(j) ** db
    for bi, betai, ei in zip(b, beta, eps):
        pref *= math.comb(bi, betai) * (ei ** (bi - betai))
    if pref == 0:
        return Q(0)
    # [t^s] sum_{r=0}^{min(l, s)} C(l, r) * (j*x)^{l-r} * (log(1+t))^r
    tot = Q(0)
    for r in range(0, min(l, s) + 1):
        if j == 0 and l - r > 0:
            continue
        term = Q(math.comb(l, r)) * ((Q(j) * x_val) ** (l - r)) * log1p_power_coeff(r, s)
        tot += term
    return pref * tot


def B_entry(lab, col):
    b, l = lab
    h, alpha = col
    if any(bi > ai for bi, ai in zip(b, alpha)):
        return Q(0)
    diff = sum(alpha) - sum(b)
    if l < diff:
        return Q(0)
    p = l - diff
    if h == 0 and p > 0:
        return Q(0)
    val = Q(h ** p, math.factorial(p))
    for bi, ai in zip(b, alpha):
        val *= math.comb(ai, bi)
    return val


def gen_simplex_tuples(ws, cap, strict=False):
    m = len(ws)
    res = []

    def rec(idx, cur_w, acc):
        if idx == m:
            res.append(acc)
            return
        v = 0
        while (cur_w + ws[idx] * v < cap) if strict else (cur_w + ws[idx] * v <= cap):
            rec(idx + 1, cur_w + ws[idx] * v, acc + (v,))
            v += 1

    rec(0, Q(0), ())
    return res


def check_g1_mixed_minors(lo, hi, negative_mode):
    # 1. Exact unimodular u = log(1+t) reduction & diagonal rescaling (Theorem 2.1)
    #    tested on genuine ln 2 approximants at v=(9, 21): P_9 = 355, P_21 = 1453635.
    p9, _, _ = certified_nearest(1, 9, lo, hi)
    p21, _, _ = certified_nearest(1, 21, lo, hi)
    require((p9, p21) == (355, 1453635), "genuine ln 2 numerators at v=9, 21")
    x_ref = (lo + hi) / 2
    eps_ln2 = (Q(p9, 1 << 9) - x_ref, Q(p21, 1 << 21) - x_ref)
    require(eps_ln2[0] != 0 and eps_ln2[1] != 0, "nonzero ln 2 approximation errors")

    # 8-row simplex: K=2, v0=2, ws=(2, 3), theta=1/2, H=6 => R(6) has 8 rows
    rows_8 = []
    for beta in gen_simplex_tuples((Q(2), Q(3)), Q(3), strict=True):
        wb = 2 * beta[0] + 3 * beta[1]
        r = 0
        while 2 * r + 2 * wb < 6:
            for j in range(2):
                rows_8.append((j, r, beta))
            r += 1
    require(len(rows_8) == 8, "8-row test simplex")
    # Choose an 8-label set S_8 with det(U) != 0
    S_8 = [
        ((0, 0), 0), ((0, 0), 1), ((0, 0), 2),
        ((1, 0), 0), ((1, 0), 1),
        ((0, 0), 3), ((0, 0), 4), ((0, 0), 5),
    ]
    det_t = det_fraction([[A_t_entry(row, lab, eps_ln2, x_ref) for lab in S_8] for row in rows_8])
    det_u = det_fraction([[A_u_entry(row, lab, eps_ln2, x_ref) for lab in S_8] for row in rows_8])
    det_U = det_fraction([[U_entry(row, lab) for lab in S_8] for row in rows_8])
    diag_scale = Q(1)
    for (_, r, beta) in rows_8:
        diag_scale /= (eps_ln2[0] ** beta[0]) * (eps_ln2[1] ** beta[1]) * (x_ref ** r)
    for (b, l) in S_8:
        diag_scale *= (eps_ln2[0] ** b[0]) * (eps_ln2[1] ** b[1]) * (x_ref ** l)
    require(log1p_power_coeff(1, 2) == Q(-1, 2),
            "u-basis row change is rational unitriangular with C_{2,1} = -1/2")
    require(det_U != 0 and det_t == det_u and det_u == diag_scale * det_U,
            "exact rational unitriangular u-basis and diagonal rescaling identity")

    # Verify rank invariance under sign flips and swapped qualities
    eps_flip = (-eps_ln2[1], eps_ln2[0])
    det_u_flip = det_fraction([[A_u_entry(row, lab, eps_flip, x_ref) for lab in S_8] for row in rows_8])
    require(det_u_flip != 0, "algebraic rank invariant under sign flip and coordinate swap")

    # Exact certified bracket for lambda = (ln 2) / 2
    lam_lo, lam_hi = lo / 2, hi / 2

    # 2. Exact Four-Layer Separation:
    # Layer 1 vs Layer 2 (Distinct labels vs Combinatorial matching):
    # H=6, K=2, v0=2, w=(1,1), theta=3/4 (M=48), homogeneous nu=21/20, lam=347/1000.
    rows_48 = []
    for beta in gen_simplex_tuples((Q(1), Q(1)), Q(9, 2), strict=True):
        wb = beta[0] + beta[1]
        r = 0
        while 6 * r + 4 * wb < 18:
            for j in range(2):
                rows_48.append((j, r, beta))
            r += 1
    require(len(rows_48) == 48 and (0, 0, (4, 0)) in rows_48,
            "48-row Layer 1->2 separation simplex includes forced j=0 degree-4 row")
    nu_1, lam_1 = Q(21, 20), Q(347, 1000)
    labs_48 = sorted(
        (nu_1 * (b[0] + b[1]) + lam_1 * l, b, l)
        for b in gen_simplex_tuples((Q(1), Q(1)), Q(6), strict=False)
        for l in range(25)
    )
    sc_low_48 = sum(x[0] for x in labs_48[:48])
    cut_48 = labs_48[47][0]
    tied_48 = [x for x in labs_48 if x[0] <= cut_48]
    require(max(b[0] + b[1] for (_, b, _) in tied_48) == 3,
            "cheapest 48 labels (even including cutoff ties) have max total b-degree 3")
    forced_deg4 = [beta for (j, r, beta) in rows_48 if j == 0 and r == 0 and beta[0] + beta[1] == 4]
    require(len(forced_deg4) == 5, "five forced j=0 rows require total b-degree 4")
    # Exhaustive box check and unconditional global lower bound over all of N_0^2 x N_0:
    pool_48 = labs_48[:120]
    require(nu_1 * 7 > pool_48[-1][0] and lam_1 * 25 > pool_48[-1][0],
            "48-row search box exhausts all lattice labels up to top-120 cutoff")
    lb_match3_48 = sum(x[0] for x in labs_48[:43]) + 5 * (nu_1 * 4)
    BIG = 10 ** 12
    costs_48 = []
    for (j, r, beta) in rows_48:
        row_c = []
        for (sc, b, l) in pool_48:
            ok = (b[0] >= beta[0] and b[1] >= beta[1] and l >= r
                  and (j != 0 or (b == beta and l == r)))
            row_c.append(int(sc * 1000) if ok else BIG)
        costs_48.append(row_c)
    sc_match3_48 = Q(min_cost_bipartite_int(costs_48), 1000)
    require(sc_match3_48 > lb_match3_48 > sc_low_48,
            "Layer 1->2: incidence matching strictly exceeds distinct-label score")

    # Layer 2 vs Layer 3a (Combinatorial matching vs Algebraic rank of A):
    # (a) Collinear degree collision: m=1, K=3, beta=0, r=0, S_col = {((0,),0), ((1,),0), ((0,),1)}.
    rows_col = [(0, 0, (0,)), (1, 0, (0,)), (2, 0, (0,))]
    S_col = [((0,), 0), ((1,), 0), ((0,), 1)]
    # Perfect combinatorial matching exists under b>=beta, l>=r, j=0=>(b=beta,l=r):
    # (0,0,(0,))->((0,),0), (1,0,(0,))->((1,),0), (2,0,(0,))->((0,),1)
    for row, lab in zip(rows_col, S_col):
        require(U_entry(row, lab) != 0, "collinear witness admits exact incidence matching")
    mat_col = [[U_entry(row, lab) for lab in S_col] for row in rows_col]
    rk_col = rank_fraction(mat_col)
    if negative_mode == "g1-collinear-rank":
        require(rk_col == 3, "collinear degree collision has rank 2 not 3")
    require(rk_col == 2 and det_fraction(mat_col) == 0,
            "collinear degree collision separates matching from algebraic rank")

    # (b) Off-diagonal (U - V)^3 kernel obstruction (w1 < y0*v0):
    #     m=1, K=4, v0=2, w1=1, theta=2/5, H=6 (M=24), nu=21/20, lam=347/1000.
    rows_off = []
    for beta in gen_simplex_tuples((Q(1),), Q(12, 5), strict=True):
        r = 0
        while 2 * r + Q(5, 2) * beta[0] < 6:
            for j in range(4):
                rows_off.append((j, r, beta))
            r += 1
    require(len(rows_off) == 24, "24-row off-diagonal kernel test")
    # Verify exact kernel polynomial (U - V)^3 = U^3 - 3*U^2*V + 3*U*V^2 - V^3 annihilates all 24 rows!
    kern_monoms = [(((3,), 0), Q(1)), (((2,), 1), Q(-3)), (((1,), 2), Q(3)), (((0,), 3), Q(-1))]
    for row in rows_off:
        val = sum(c * U_entry(row, lab) for (lab, c) in kern_monoms)
        require(val == 0, "(U - V)^3 lies in exact kernel of R(6)")
    # Compare exact lowM, match3, and algebraic rankA on R(6)!
    labs_off = []
    for b in range(7):
        for l in range(25):
            labs_off.append((nu_1 * b + lam_1 * l, (b,), l))
    labs_off.sort()
    sc_low_off = sum(x[0] for x in labs_off[:24])
    # Exact matching under (b>=beta, l>=r, j=0=>(b=beta,l=r)) on top 40 labels
    pool_off = labs_off[:40]
    costs_off = []
    for (j, r, beta) in rows_off:
        row_c = []
        for (sc, b, l) in pool_off:
            ok = (b[0] >= beta[0] and l >= r and (j != 0 or (b == beta and l == r)))
            row_c.append(int(sc * 1000) if ok else BIG)
        costs_off.append(row_c)
    sc_match3_off = Q(min_cost_bipartite_int(costs_off), 1000)
    # Exact greedy matroid basis for algebraic rank of U on pool_off
    basis_off, pivs_off, chosen_off, skipped_off = [], [], [], []
    for idx, (sc, b, l) in enumerate(pool_off):
        vec = [U_entry(row, (b, l)) for row in rows_off]
        for brow, pc in zip(basis_off, pivs_off):
            if vec[pc] != 0:
                fac = vec[pc] / brow[pc]
                for i in range(24):
                    vec[i] -= fac * brow[i]
        pc_new = next((i for i in range(24) if vec[i] != 0), None)
        if pc_new is not None:
            basis_off.append(vec)
            pivs_off.append(pc_new)
            chosen_off.append((sc, b, l))
            if len(chosen_off) == 24:
                break
        elif idx < 24:
            skipped_off.append((b[0], l))
    require(len(chosen_off) == 24 and len(basis_off) == 24,
            "greedy matroid basis must select 24 independent columns")
    sc_rankA_off = sum(x[0] for x in chosen_off)
    require(sc_low_off == sc_match3_off and sc_rankA_off > sc_match3_off and skipped_off == [(3, 0)],
            "off-diagonal (U-V)^3 strictly separates match3 from rankA")

    # (c) Pairwise difference kernel (U1 - U2)^3 on equal-weight box (m=2, K=4, s=4, d=(2,2)):
    rows_eq = [(j, r, (b1, b2)) for j in range(4) for r in range(4) for b1 in range(2) for b2 in range(2)]
    diff_kern = [(((3, 0), 0), Q(1)), (((2, 1), 0), Q(-3)), (((1, 2), 0), Q(3)), (((0, 3), 0), Q(-1))]
    for row in rows_eq:
        require(sum(c * U_entry(row, lab) for (lab, c) in diff_kern) == 0,
                "(U1 - U2)^3 annihilates equal-weight box")

    # (d) Finite product-ideal relation U(U - 1) at H=25 (and failure at H=26):
    #     m=1, K=2, v0=1/2, w1=5, theta=1/5, H=25 => w1*beta < 5 forces beta=0 ONLY, r in 0..49 (M=100).
    #     At H=26, row (0, 0, (1,)) enters and evaluates d/dU (U^2 - U)|_{U=0} = -1 != 0.
    rows_prod = [(j, r, (0,)) for r in range(50) for j in range(2)]
    prod_kern = [(((2,), 0), Q(1)), (((1,), 0), Q(-1))]
    for row in rows_prod:
        require(sum(c * U_entry(row, lab) for (lab, c) in prod_kern) == 0,
                "U(U-1) lies in exact product-ideal kernel at H=25")
    val_h26 = sum(c * U_entry((0, 0, (1,)), lab) for (lab, c) in prod_kern)
    require(val_h26 == Q(-1), "U(U-1) ceases to lie in J_H once H > 25")
    labs_prod = sorted((nu_1 * 5 * b + lam_1 * l, (b,), l) for b in range(6) for l in range(80))
    bmax_low_prod = max(b[0] for (_, b, _) in labs_prod[:100])
    require(bmax_low_prod >= 2, "S_low(25) uses b >= 2 creating linear dependence modulo U(U-1)")

    # 2b. Blocker 1 checks: corrected mixed-quality normalization y_0^{m+1} = lam*K*theta^m/(v_0*g)
    #     (i) Referee m=10 counterexample to erroneous g^m normalization:
    #         m=10, homogeneous nu=3/2, theta=9/10, K=40, v0=1, w0=1/100.
    m_c1, nu_c1, th_c1, K_c1, v0_c1, w0_c1 = 10, Q(3, 2), Q(9, 10), 40, Q(1), Q(1, 100)
    rho_c1 = K_c1 * w0_c1 * (th_c1 ** m_c1) / v0_c1
    require(rho_c1 < 1, "m=10 normalization counterexample satisfies rho < 1")
    require(lam_hi * K_c1 / v0_c1 < th_c1 * (nu_c1 ** m_c1),
            "old g^m formula falsely places y0 < theta at m=10")
    margin_a0 = -1 + lam_lo * K_c1 / ((m_c1 + 2) * v0_c1)
    if negative_mode == "g1-wrong-gnorm":
        require(margin_a0 < 0, "old g^m normalization fails at m=10")
    require(margin_a0 > 0 and lam_lo * K_c1 / v0_c1 > nu_c1 * th_c1,
            "corrected normalization certifies y0 > theta and positive a*=0 margin at m=10")

    #     (ii) Phase 88 §3 + History D2 balanced mixed-quality cutoff failure:
    #          theta*nu_max > z = g*y_0 > nu_min, verified via exact 2(m+1)-th powers!
    for (d_p88, m_p88) in ((10, 1000), (20, 2000)):
        t_p = Q(1, 100 * d_p88)
        nu_min_p, nu_max_p = 1 + 95 * t_p, 1 + 105 * t_p
        th_p = (1 - t_p + 2 * t_p * t_p) ** 2 + t_p * t_p
        P_p = 1 - t_p + t_p * t_p
        # z^{2(m+1)} = (nu_min*nu_max)^m * (lam/2)^2 * P^{2m}
        z_hi_pow = ((nu_min_p * nu_max_p) ** m_p88) * ((lam_hi / 2) ** 2) * (P_p ** (2 * m_p88))
        z_lo_pow = ((nu_min_p * nu_max_p) ** m_p88) * ((lam_lo / 2) ** 2) * (P_p ** (2 * m_p88))
        require(z_hi_pow < (th_p * nu_max_p) ** (2 * (m_p88 + 1)),
                "Phase 88 + History D2 has theta*nu_max > z (misses forced heavy-quality j=0 labels)")
        require(z_lo_pow > nu_min_p ** (2 * (m_p88 + 1)),
                "Phase 88 + History D2 has z > nu_min (includes light-quality zero-B-row labels)")

    # Layer 3a vs 3b (Algebraic rank of A vs Simultaneous rank of A and B):
    # On rows_8 (M=8) with w0=1, ws=(2, 3), H=6, N_col=23:
    # Every column (h, alpha) with alpha_1 >= 2 has 2*2 + h <= 6 => only 3 columns (h=0,1,2, alpha=(2,0))
    # plus 1 column (h=0, alpha=(3,0)) => total 4 columns with alpha_1 >= 2!
    # Put 5 labels with b=(2, 0), l=0..4 in a full-A-rank set? Wait: at j=0, rows_8 forces 4 labels
    # ((0,0),0),((0,0),1),((0,0),2),((1,0),0). The remaining 4 rows (j=1) can take 4 labels with b=(2,0), l=0..3
    # or even better: b=(3, 0) has ONLY ONE column (h=0, alpha=(3,0)) in C(6)!
    # Taking 2 labels ((3,0), 0) and ((3,0), 1) with j=1 rows gives det(U) != 0 yet B-rank <= 7 < 8!
    cols_6 = []
    for alpha in gen_simplex_tuples((Q(2), Q(3)), Q(6), strict=False):
        wa = 2 * alpha[0] + 3 * alpha[1]
        h = 0
        while h + wa <= 6:
            cols_6.append((h, alpha))
            h += 1
    S_AB_sep = [
        ((0, 0), 0), ((0, 0), 1), ((0, 0), 2), ((1, 0), 0),
        ((3, 0), 0), ((3, 0), 1), ((3, 0), 2), ((1, 0), 1),
    ]
    det_U_sep = det_fraction([[U_entry(row, lab) for lab in S_AB_sep] for row in rows_8])
    rk_B_sep = rank_fraction([[B_entry(lab, col) for col in cols_6] for lab in S_AB_sep])
    require(det_U_sep != 0 and rk_B_sep < 8,
            "algebraic rank of A does not imply simultaneous rank of B")

    # Layer 3b vs 4 (Simultaneous rank of A, B vs Signed determinant noncancellation):
    # 2x2 minor R = {(1,0,(0,0)), (1,1,(0,0))}, C' = {(1,(1,0)), (1,(0,1))} at E = (1, 1).
    R_l4 = [(1, 0, (0, 0)), (1, 1, (0, 0))]
    C_l4 = [(1, (1, 0)), (1, (0, 1))]
    labs_l4 = [((0, 1), l) for l in range(6)] + [((1, 0), l) for l in range(6)]
    nz_l4 = 0
    sum_l4 = Q(0)
    for S_pair in combinations(labs_l4, 2):
        if (S_pair[0][0][0] + S_pair[1][0][0], S_pair[0][0][1] + S_pair[1][0][1]) != (1, 1):
            continue
        dA = det_fraction([[A_u_entry(row, lab, eps_ln2, x_ref) for lab in S_pair] for row in R_l4])
        dB = det_fraction([[B_entry(lab, col) for col in C_l4] for lab in S_pair])
        if dA != 0 and dB != 0:
            nz_l4 += 1
            sum_l4 += dA * dB
    require(nz_l4 == 30 and sum_l4 == 0,
            "30 simultaneous full-rank label pairs cancel identically in C(1,1)")

    # 3. Exact Full-Rank Counterfamilies & Finite Mixed-Quality Check:
    # (a) Confluent Hermite-Vandermonde basis S_1(H) for m=2, K=3, v0=2, ws=(2, 3), theta=1/2, H=6:
    #     Verify block LOWER-triangular form when both beta and b are ordered by decreasing total degree.
    rows_hv = []
    beta_smax = {}
    for beta in gen_simplex_tuples((Q(2), Q(3)), Q(3), strict=True):
        wb = 2 * beta[0] + 3 * beta[1]
        r = 0
        while 2 * r + 2 * wb < 6:
            for j in range(3):
                rows_hv.append((j, r, beta))
            r += 1
        beta_smax[beta] = r
    betas_desc = sorted(beta_smax.keys(), key=lambda b: (-sum(b), b))
    rows_hv_ord = [row for beta in betas_desc for row in rows_hv if row[2] == beta]
    S_hv = [(beta, l) for beta in betas_desc for l in range(3 * beta_smax[beta])]
    # Check block lower-triangularity: for block_idx(row) < block_idx(col), U_entry == 0.
    block_of_beta = {beta: idx for idx, beta in enumerate(betas_desc)}
    for row in rows_hv_ord:
        for lab in S_hv:
            if block_of_beta[row[2]] < block_of_beta[lab[0]]:
                require(U_entry(row, lab) == 0,
                        "decreasing total degree yields block lower-triangular U on S_1(H)")
    det_hv = abs(det_fraction([[U_entry(row, lab) for lab in S_hv] for row in rows_hv_ord]))
    # Exact Vandermonde-Hermite formula: prod_beta (prod_{0<=j1<j2<3} (j2-j1))^(smax^2) = prod_beta 2^(smax^2)
    expected_hv = 1
    for sm in beta_smax.values():
        expected_hv *= 2 ** (sm * sm)
    require(det_hv == expected_hv, "exact confluent Hermite-Vandermonde determinant formula")

    # (b) Shifted order-ideal theorem (K=2, m=2, downward-closed simplex R_0(6)): det == 1 for any shift!
    R0_6 = [(r, beta) for beta in gen_simplex_tuples((Q(2), Q(3)), Q(3), strict=True)
            for r in range(3) if 2 * r + 2 * (2 * beta[0] + 3 * beta[1]) < 6]
    for delta_b, delta_r in (((1, 0), 0), ((2, 1), 3), ((0, 2), 1)):
        mat_sh = [
            [
                Q(math.comb(r2 + delta_r, r1)
                  * math.comb(b2[0] + delta_b[0], b1[0])
                  * math.comb(b2[1] + delta_b[1], b1[1]))
                for (r2, b2) in R0_6
            ]
            for (r1, b1) in R0_6
        ]
        require(det_fraction(mat_sh) == 1, "shifted order-ideal binomial determinant equals 1")

    # (c) Finite mixed-quality simultaneous full-rank certificate on S_low(9) (w2/w1 = 2):
    #     m=2, K=4, v0=1, w0=1/2, ws=(2, 4), theta=1/2, H=9 => rho=1/2, M=64, N_col=79.
    #     Certified over the exact enclosure [lam_lo, lam_hi] of (ln 2)/2 and all of N_0^2 x N_0!
    rows_mix = []
    for beta in gen_simplex_tuples((Q(2), Q(4)), Q(9, 2), strict=True):
        wb = 2 * beta[0] + 4 * beta[1]
        r = 0
        while r + 2 * wb < 9:
            for j in range(4):
                rows_mix.append((j, r, beta))
            r += 1
    cols_mix = []
    for alpha in gen_simplex_tuples((Q(2), Q(4)), Q(9), strict=False):
        wa = 2 * alpha[0] + 4 * alpha[1]
        h = 0
        while Q(h, 2) + wa <= 9:
            cols_mix.append((h, alpha))
            h += 1
    require(len(rows_mix) == 64 and len(cols_mix) == 79, "mixed-quality finite certificate dimensions")
    require(any(beta[0] > 0 for (_, _, beta) in rows_mix)
            and any(beta[1] > 0 for (_, _, beta) in rows_mix),
            "both coordinates active in rows_mix")
    bs_mix = gen_simplex_tuples((Q(2), Q(4)), Q(9), strict=False)
    for nu_pair in ((Q(1095, 1000), Q(1105, 1000)), (Q(105, 100), Q(140, 100))):
        labs_lo = sorted(
            (nu_pair[0] * 2 * b[0] + nu_pair[1] * 4 * b[1] + lam_lo * l, b, l)
            for b in bs_mix for l in range(25)
        )
        labs_hi = sorted(
            (nu_pair[0] * 2 * b[0] + nu_pair[1] * 4 * b[1] + lam_hi * l, b, l)
            for b in bs_mix for l in range(25)
        )
        S_lo_set = {(b, l) for (_, b, l) in labs_lo[:64]}
        S_hi_set = {(b, l) for (_, b, l) in labs_hi[:64]}
        require(S_lo_set == S_hi_set and len(S_lo_set) == 64,
                "top-64 mixed-quality set agrees at both endpoints of (ln 2)/2 enclosure")
        # Since scores are affine and nondecreasing in lam, max_{x in S} sc(x; lam_hi) < min_{y not in S} sc(y; lam_lo)
        # certifies S_low(9) identically for true lambda = (ln 2)/2!
        tau_64_hi = max(sc for (sc, b, l) in labs_hi if (b, l) in S_lo_set)
        next_65_lo = min(sc for (sc, b, l) in labs_lo if (b, l) not in S_lo_set)
        require(tau_64_hi < next_65_lo,
                "strict cutoff separation certifies S_low(9) across true (ln 2)/2 enclosure")
        # Box exhaustiveness over all of N_0^2 x N_0: any b with 2*b1+4*b2 > 9 has 2*b1+4*b2 >= 10,
        # and any l >= 25 costs >= 25*lam_lo; both strictly exceed tau_64_hi (< 8).
        require(tau_64_hi < 8 and min(nu_pair) * 10 > tau_64_hi and 25 * lam_lo > tau_64_hi,
                "finite search box exhausts all labels of N_0^2 x N_0 for true S_low(9)")
        S_low_mix = [(b, l) for (_, b, l) in labs_lo[:64]]
        above_th = sum(1 for (b, _) in S_low_mix if 2 * b[0] + 4 * b[1] >= Q(9, 2))
        require(above_th >= 6, "S_low_mix uses genuinely dilated labels above theta*H")
        rk_U_mix = rank_fraction([[U_entry(row, lab) for lab in S_low_mix] for row in rows_mix])
        rk_B_mix = rank_fraction([[B_entry(lab, col) for col in cols_mix] for lab in S_low_mix])
        require(rk_U_mix == 64 and rk_B_mix == 64,
                "finite H=9 mixed-quality S_low achieves simultaneous full rank in A and B")

    # (d) Major 2 check: exact integer-side incidence failure of continuum dilation (b,l)=(gamma*beta, gamma^{-m}*s)
    #     on persistent region (1 - gamma^{-m})*s < (gamma - 1)*|beta| (including all s=0, beta!=0).
    gamma_test = Q(3, 2)
    m_test = 2
    for (s_int, beta_sum) in ((0, 1), (1, 2)):
        require((1 - gamma_test ** (-m_test)) * s_int < (gamma_test - 1) * beta_sum,
                "continuum dilation violates l + |b| - |beta| <= s on persistent cone")

    return (
        f"g1_mixed_minors: u_basis_rescaling=PASS l12_48row={sc_low_48}<{sc_match3_48} "
        f"collinear_rk={rk_col}/3 offdiag_skip={skipped_off} AB_sep_rkB={rk_B_sep}/8 "
        f"l4_cancel={nz_l4}->0 p88_mix_fail=PASS hv_det={det_hv} shifted_det=1 "
        f"fin_H9_rkAB=64/64"
    )


def n_of_m(m):
    q = 1 << m
    n, r = 0, 1
    while 3 * r <= q:
        r *= 3
        n += 1
    return n, r


def beta_cdf_exact(p, t, u):
    # Exact P(Beta(p, t+2) <= u) = sum_{j=p}^{p+t+1} C(p+t+1, j) u^j (1-u)^{p+t+1-j}
    m = p + t
    return sum(Q(math.comb(m + 1, j)) * (u ** j) * ((1 - u) ** (m + 1 - j)) for j in range(p, m + 2))


def beta_trunc_mean_exact(p, t, u):
    # Exact E[U | U <= u] for U ~ Beta(p, t+2)
    m = p + t
    cdf_p = beta_cdf_exact(p, t, u)
    cdf_p1 = beta_cdf_exact(p + 1, t, u)
    # Also verify exact one-line binomial identity:
    # P(Beta(p+1, t+2) <= u) == P(Beta(p, t+2) <= u) - C(m+1, p) * u^p * (1-u)^{t+2}
    term = Q(math.comb(m + 1, p)) * (u ** p) * ((1 - u) ** (t + 2))
    require(cdf_p1 == cdf_p - term, "exact Beta truncated-mean identity")
    return Q(p, m + 2) * cdf_p1 / cdf_p, cdf_p


def check_g2_crossbase(lo, hi, negative_mode):
    # 1. Exact signed Bezout relation Delta_{2,3}(m) = r*P_{2,m} - q*P_{3,n(m)} != 0
    #    and true scale-weighted bound |e_{3,n}| + (r/q)|e_{2,m}| >= |Delta|/q >= 1/q on ln 2 (2<=m<=120).
    p2_map, p3_map, d_map = {}, {}, {}
    min_abs_delta = None
    for m in range(2, 121):
        q = 1 << m
        n, r = n_of_m(m)
        p2, _, _ = certified_nearest(1, m, lo, hi)
        p3_lo = nearest_floor(r * lo)
        p3_hi = nearest_floor(r * hi)
        require(p3_lo == p3_hi, "ternary nearest integer boundary")
        p3 = p3_lo
        delta = r * p2 - q * p3
        require(delta != 0, "nonzero Bezout eliminant on ln 2")
        for x_end in (lo, hi):
            e2 = q * x_end - p2
            e3 = r * x_end - p3
            require(q * e3 - r * e2 == delta, "exact signed Bezout identity")
            require(abs(e3) + Q(r, q) * abs(e2) >= Q(abs(delta), q) >= Q(1, q),
                    "true scale-weighted Bezout lower bound")
        p2_map[m], p3_map[m], d_map[m] = p2, p3, delta
        if min_abs_delta is None or abs(delta) < min_abs_delta:
            min_abs_delta = abs(delta)

    # Exact refutation of reversed weight on j=1 Bezout anchor at (m=12, n=7)
    q12, r7 = 1 << 12, 3 ** 7
    a_anc = pow(r7, -1, q12)
    c_anc = (r7 * a_anc - 1) // q12
    x_anc = Q(a_anc, q12)
    e2_anc, e3_anc = q12 * x_anc - a_anc, r7 * x_anc - c_anc
    if negative_mode == "g2-reversed-weight":
        require(abs(e2_anc) + Q(r7, q12) * abs(e3_anc) >= Q(1, q12),
                "reversed Bezout weight fails on j=1 anchor")
    require(abs(e3_anc) + Q(r7, q12) * abs(e2_anc) == Q(1, q12)
            and abs(e2_anc) + Q(r7, q12) * abs(e3_anc) < Q(1, q12),
            "anchor certifies true weight and refutes reversed weight")

    # 2. Exact multi-window coupling identity across comparable scales on ln 2:
    #    Delta(m2) == 2^(m2-m1)*3^(n2-n1)*Delta(m1) + r2*C2(m1,m2) - q2*C3(n1,n2)
    scales_chk = (10, 20, 35, 50, 80, 120)
    coupling_checks = 0
    for i in range(len(scales_chk)):
        for k in range(i + 1, len(scales_chk)):
            m1, m2 = scales_chk[i], scales_chk[k]
            n1, r1 = n_of_m(m1)
            n2, r2 = n_of_m(m2)
            q2 = 1 << m2
            c2 = p2_map[m2] - (1 << (m2 - m1)) * p2_map[m1]
            c3 = p3_map[m2] - (3 ** (n2 - n1)) * p3_map[m1]
            lhs = d_map[m2]
            rhs = (1 << (m2 - m1)) * (3 ** (n2 - n1)) * d_map[m1] + r2 * c2 - q2 * c3
            require(lhs == rhs, "exact multi-window Bezout coupling identity")
            coupling_checks += 1

    # Zero-carry residue-dependent run cap check on exact anchor perturbation x_cap:
    # At m1=12, n1=7, j1=1, e2_12 ~ 0 and e3_7 ~ 1/4096.
    # At m2=21 (n2=13, delta_n=6): 3^6 = 729 < 2048 = q12/2, so BOTH carries stay 0 and Delta = 2^9 * 3^6!
    # At m2=23 (n2=14, delta_n=7): 3^7 = 2187 > 2048 = q12/2, forcing a nonzero ternary carry!
    x_cap = x_anc + Q(1, (1 << 25) * r7)
    p2_12 = nearest_floor(q12 * x_cap)
    p3_7 = nearest_floor(r7 * x_cap)
    require(r7 * p2_12 - q12 * p3_7 == 1, "j1=1 at m1=12")
    n21, r21 = n_of_m(21)
    p2_21, p3_21 = nearest_floor((1 << 21) * x_cap), nearest_floor(r21 * x_cap)
    c2_cap = p2_21 - (1 << 9) * p2_12
    c3_cap = p3_21 - (3 ** (n21 - 7)) * p3_7
    require(c2_cap == 0 and c3_cap == 0 and (r21 * p2_21 - (1 << 21) * p3_21) == (1 << 9) * (3 ** 6),
            "zero-carry exponential residue growth 2^9 * 3^6")
    n23, r23 = n_of_m(23)
    p2_23, p3_23 = nearest_floor((1 << 23) * x_cap), nearest_floor(r23 * x_cap)
    c2_cap2 = p2_23 - (1 << 11) * p2_12
    c3_cap2 = p3_23 - (3 ** (n23 - 7)) * p3_7
    require(c2_cap2 != 0 or c3_cap2 != 0, "residue-dependent zero-carry run cap forces nonzero carry")

    # 3. Explicit 4-Stage Comparable Multi-Scale Overlap Chain inside the 12-bit prefix cell of ln 2!
    fl12 = int(((1 << 12) * lo) // 1)
    require(fl12 == int(((1 << 12) * hi) // 1), "certified 12-bit prefix of ln 2")
    cur_lo, cur_hi = Q(fl12, 1 << 12), Q(fl12 + 1, 1 << 12)
    chain_spec = (
        (15, -332),
        (24, -76685),
        (37, 15687634),
        (59, -5546175608002),
    )
    chain_records = []
    m_prev = None
    for m, j_res in chain_spec:
        q = 1 << m
        n, r = n_of_m(m)
        L2, L3 = m // 4, n // 4
        inv_r = pow(r, -1, q)
        a = (j_res * inv_r) % q
        c = (r * a - j_res) // q
        require(r * a - q * c == j_res, "exact Bezout residue in 4-stage chain")
        ov_lo = max(Q(a, q), Q(c, r))
        ov_hi = min(Q(a, q) + Q(1, 1 << (m + L2)), Q(c, r) + Q(1, 3 ** (n + L3)))
        require(cur_lo < ov_lo < ov_hi < cur_hi, "strict nesting of 4-stage overlap intervals")
        if m_prev is not None:
            require(5 * m <= 8 * m_prev, "consecutive scale ratio <= 8/5 < 5/3")
        cur_lo, cur_hi = ov_lo, ov_hi
        m_prev = m
        chain_records.append((m, n, L2, L3, j_res, a, c))

    # Certify one explicit rational witness x_wit in the innermost interval I_4 realizing all 4 runs!
    x_wit = (cur_lo + cur_hi) / 2
    require(int(((1 << 12) * x_wit) // 1) == fl12, "witness matches first 12 bits of ln 2")
    for (m, n, L2, L3, j_res, a, c) in chain_records:
        q = 1 << m
        _, r = n_of_m(m)
        e2 = q * x_wit - a
        e3 = r * x_wit - c
        require(Q(0) < e2 < Q(1, 1 << L2) and Q(0) < e3 < Q(1, 3 ** L3),
                "x_wit realizes all 4 synchronized binary and ternary zero runs")
        require(q * e3 - r * e2 == j_res, "x_wit realizes exact varying signed residue j_i")

    # 4. Exact integer verification of Theorem 3.1 (p-fold boxcar convolution on restricted sub-boxes
    #    B'_{m_i} = [0, 1/8 * 2^{-L2}), T'_{m_i} = [1/2 * 3^{-L3}, 3^{-L3})) at (alpha=1/5, k=3) and (alpha=1/10, k=6):
    #    Verify: (i) (1+alpha)^k < 2 and p = 4*k*m_k >= 4, (ii) exact integral cutoffs U2 = 8*p*2^{L2}, U3 = 2*p*3^{L3}
    #    with binary/ternary non-overlap, (iii) exact 2-adic/3-adic elimination 2^{m_1}*3^{n_1} > sum_i U2_i*2^{m_i},
    #    (iv) high-frequency tail (k/2)*16^k*3^{-p} < (1/2)*(4*p)^{-2k}*prod(2^{-L2}*3^{-L3}),
    #    (v) positive & strictly increasing Bezout residues 1 <= (1/4)*q_i^{1-a} < Delta_i < 9*q_i^{1-a}!
    fourier_ok = 0
    for (a_num, a_den, scales) in (
        (1, 5, (300, 380, 476)),
        (1, 10, (800, 900, 1010, 1131, 1265, 1412)),
    ):
        k_cnt = len(scales)
        require((a_den + a_num) ** k_cnt < 2 * (a_den ** k_cnt), "(1+alpha)^k < 2")
        mk = scales[-1]
        p_ord = 4 * k_cnt * mk
        require(p_ord >= 4, "boxcar convolution order p >= 4")
        L2s = [(a_num * m) // a_den for m in scales]
        ns_rs = [n_of_m(m) for m in scales]
        L3s = [(a_num * n) // a_den for (n, _) in ns_rs]
        U2s = [8 * p_ord * (1 << L2) for L2 in L2s]
        U3s = [2 * p_ord * (3 ** L3) for L3 in L3s]
        # Strict non-overlap: sum_{i<=j} U2_i * 2^{m_i} < 2^{m_{j+1} - 1}
        for j_idx in range(k_cnt - 1):
            lhs2 = sum(U2s[i] << scales[i] for i in range(j_idx + 1))
            rhs2 = 1 << (scales[j_idx + 1] - 1)
            require(lhs2 < rhs2, "binary Fourier non-overlap on restricted sub-boxes")
            lhs3 = sum(U3s[i] * ns_rs[i][1] for i in range(j_idx + 1))
            rhs3 = ns_rs[j_idx + 1][1] // 3
            require(lhs3 < rhs3, "ternary Fourier non-overlap on restricted sub-boxes")
        # Exact 2-adic/3-adic elimination: 2^{m_1} * 3^{n_1} > sum_{i} U2_i * 2^{m_i}
        max_A = sum(U2s[i] << scales[i] for i in range(k_cnt))
        div_prod = (1 << scales[0]) * ns_rs[0][1]
        require(div_prod > max_A, "exact 2-adic/3-adic zero cross-term elimination")
        # High-frequency tail bound: (k/2)*16^k*3^{-p} < (1/2)*(4*p)^{-2k}*prod 2^{-L2}*3^{-L3}
        # Cross-multiply exact integers: k * 16^k * (4*p)^{2k} * prod(2^{L2} * 3^{L3}) < 3^p
        prod_eps_inv = 1
        for L2, L3 in zip(L2s, L3s):
            prod_eps_inv *= (1 << L2) * (3 ** L3)
        lhs_tail = k_cnt * (16 ** k_cnt) * ((4 * p_ord) ** (2 * k_cnt)) * prod_eps_inv
        rhs_tail = 3 ** p_ord
        require(lhs_tail < rhs_tail, "exact p-fold convolution tail strictly below half main term")
        # Positive & strictly increasing Bezout residues: (1/4)*q_1^{1-a} >= 1 and (1/4)*q_{i+1}^{1-a} > 9*q_i^{1-a}
        require((1 << ((a_den - a_num) * scales[0])) >= (4 ** a_den),
                "restricted sub-boxes force positive Bezout residue >= 1")
        for i_idx in range(k_cnt - 1):
            require((1 << ((a_den - a_num) * (scales[i_idx + 1] - scales[i_idx]))) > (36 ** a_den),
                    "restricted sub-boxes force strictly increasing Bezout residues")
        fourier_ok += 1

    # 5. Exact Beta-Slice Truncated-Mean Identity, Balanced Loss, Counterexamples & Cost-Inclusive Proof (Theorem 3.2):
    # (a) Exact half-point CDF identity P(Beta(k, k+2) <= 1/2) == 1/2 + C(2k+1, k) * 2^{-(2k+1)} (Minor 1)
    for k_half in range(1, 11):
        cdf_half = beta_cdf_exact(k_half, k_half, Q(1, 2))
        expected_half = Q(1, 2) + Q(math.comb(2 * k_half + 1, k_half), 1 << (2 * k_half + 1))
        require(cdf_half == expected_half, "exact half-point Beta CDF symmetry identity")
    require(beta_cdf_exact(1, 1, Q(1, 2)) == Q(7, 8), "k=1 half-point Beta(1,3) CDF equals 7/8")

    beta_checked = 0
    for m in (2, 4, 6, 8, 10, 12, 20):
        p = m // 2
        t = m - p
        # Verify exact binomial truncated-mean identity at exact rational points
        for u_pt in (Q(1, 4), Q(1, 3), Q(2, 5), Q(1, 2)):
            beta_trunc_mean_exact(p, t, u_pt)
        # Bracket exact median u_{2,*}(1/2) of Beta(m/2, m/2+2) in exact Fractions via 30 bisection steps
        u_lo, u_hi = Q(0), Q(1, 2)
        require(beta_cdf_exact(p, t, u_hi) > Q(1, 2), "Beta(m/2, m/2+2) median strictly below 1/2")
        for _ in range(30):
            u_mid = (u_lo + u_hi) / 2
            if beta_cdf_exact(p, t, u_mid) < Q(1, 2):
                u_lo = u_mid
            else:
                u_hi = u_mid
        # Upper bound on a_{2,*}(1/2): since a_{2,*}(u) is increasing in u, a_{2,*}(u_{2,*}) <= a_{2,*}(u_hi)
        a2_hi, _ = beta_trunc_mean_exact(p, t, u_hi)
        deficit_lo = 1 - 2 * a2_hi
        if negative_mode == "g2-beta-no-loss" and m == 10:
            require(deficit_lo * deficit_lo * 100 * m <= 1, "Beta slice loses more than 1/(10*sqrt(m))")
        require(deficit_lo > 0 and deficit_lo * deficit_lo * 100 * m > 1,
                "uniform 1/(10*sqrt(m)) mixed-radix Beta-slice valuation loss")
        # Compare strictly against one-radix a_*(1/2) on Beta(m, 2): P(Beta(m,2) <= u) = u^m*(m+1 - m*u)
        v_lo, v_hi = Q(0), Q(1)
        for _ in range(30):
            v_mid = (v_lo + v_hi) / 2
            if (v_mid ** m) * (m + 1 - m * v_mid) < Q(1, 2):
                v_lo = v_mid
            else:
                v_hi = v_mid
        a1_lo = Q(m, m + 2) * ((v_lo ** (m + 1)) * (m + 2 - (m + 1) * v_lo)) / ((v_lo ** m) * (m + 1 - m * v_lo))
        require(1 - 2 * a2_hi > 1 - a1_lo, "balanced mixed-radix loss strictly exceeds one-radix loss")
        beta_checked += 1

    # (b) Major 4 referee counterexample: unbalanced m=4, p=1, t=3, q*=10^{-12}
    #     P(Beta(3,3) <= 10^{-5}) < 10^{-12} => u_{3,*} > 10^{-5},
    #     whereas balanced bound 1 - sqrt(1 - sqrt(6)*10^{-6}) < 3*10^{-6}.
    q_unb = Q(1, 10 ** 12)
    cdf_unb = beta_cdf_exact(3, 1, Q(1, 10 ** 5))
    if negative_mode == "g2-unbalanced-beta":
        require(cdf_unb >= q_unb, "unbalanced Beta(3,3) exceeds balanced bound")
    require(cdf_unb < q_unb and (Q(6, 10 ** 6) - Q(9, 10 ** 12)) ** 2 > Q(6, 10 ** 12),
            "Major 4: unbalanced Beta(3,3) refutes applying balanced Part 3 without p=t")

    # (c) Blocker 2 referee counterexample to cost-free dimension inference:
    #     m=d even, K=w0=2, rho=theta=1/2, v0=8*2^{-m}, nu=1+1/d, q*=1/4 => cost-free LHS > 0 (tends to 1/2).
    lam_lo = lo / 2
    for m_cf in (20, 30):
        k_cf = m_cf // 2
        nu_cf = Q(m_cf + 1, m_cf)
        K_cf, w0_cf, rho_cf, th_cf = 2, 2, Q(1, 2), Q(1, 2)
        v0_cf = Q(8, 1 << m_cf)
        require(K_cf * w0_cf * (th_cf ** m_cf) / v0_cf == rho_cf and rho_cf / K_cf == Q(1, 4),
                "Blocker 2 cost-free counterexample satisfies volume relation and q*=1/4")
        u_lo, u_hi = Q(0), Q(1, 2)
        for _ in range(30):
            u_mid = (u_lo + u_hi) / 2
            if beta_cdf_exact(k_cf, k_cf, u_mid) < Q(1, 4):
                u_lo = u_mid
            else:
                u_hi = u_mid
        a2_cf_lo, _ = beta_trunc_mean_exact(k_cf, k_cf, u_lo)
        y0_cf_lo = Q(85, 100)
        require(y0_cf_lo ** (m_cf + 1) < lam_lo * rho_cf / (nu_cf * w0_cf),
                "certified rational lower bound on y0 in cost-free counterexample")
        lhs_cf_lo = 2 * a2_cf_lo + nu_cf * y0_cf_lo - 1 - nu_cf * th_cf * Q(m_cf, m_cf + 2)
        require(lhs_cf_lo > 0, "Blocker 2: cost-free mixed inequality passes at m=d")

    # (d) Exact sum-of-squares and integer step in cost-inclusive Theorem 3.2 Part 4:
    #     9*x^3 - 9*x^2 + x + 1 == 9*x*(x - 2/3)^2 + 3*(x - 1/2)^2 + 1/4 > 0, and 2*53^2 < 75^2 (1/sqrt(2)-2/3 > 1/25).
    for num_x in range(0, 21):
        xv = Q(num_x, 20)
        poly_lhs = 9 * (xv ** 3) - 9 * (xv ** 2) + xv + 1
        poly_sos = 9 * xv * ((xv - Q(2, 3)) ** 2) + 3 * ((xv - Q(1, 2)) ** 2) + Q(1, 4)
        require(poly_lhs == poly_sos and poly_lhs > 0,
                "sum-of-squares identity certifies x*(1-x) < (1/3)*sqrt(1-x^2)")
    require(2 * (53 ** 2) < 75 ** 2, "integer check 1/sqrt(2) - 2/3 > 1/25")

    return (
        f"g2_crossbase: ln2_bezout_120_min={min_abs_delta} coupling={coupling_checks} "
        f"chain4_m={[r[0] for r in chain_records]} fourier_exact={fourier_ok} "
        f"beta_obstruction={beta_checked}/7 unb_refute=PASS cf_refute=PASS"
    )


def floor_k_over_phi(k):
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


def check_adversarial_controls(lo, hi, negative_mode):
    # 1. GF-648 (exception-free linear onset v >= 20*d*(1+log2 D)):
    #    At D=1, d = floor(v/20), every v >= 400 has v/d < 21 => ||2^v x|| > 2^{-21},
    #    excluding any 21-bit constant run (and hence preventing normality!).
    for v in range(400, 501):
        d = v // 20
        require(d >= 20 and v >= 20 * d, "linear onset satisfied at d=floor(v/20)")
        require(v < 21 * d, "v/d < 21 forces ||2^v x|| > 2^{-21}, excluding 21-bit constant runs")
    if negative_mode == "control-linear-onset":
        # A 21-bit all-zero fractional prefix of {2^400 x} gives ||2^400 x|| <= 2^{-21},
        # contradicting ||2^400 x|| > 2^{-400/20} = 2^{-20} > 2^{-21}!
        v_t, d_t = 400, 20
        require(Q(1, 1 << 21) > Q(1, 1 << (v_t // d_t)), "linear onset excludes 21-bit constant runs")

    # Verify Fibonacci Sturmian word has p(k) = k + 1, exact Beatty complement, and avoids 000, 11
    fib = "0"
    while len(fib) < 300:
        fib = "".join("01" if ch == "0" else "0" for ch in fib)
    fib_250 = fib[:250]
    beatty_250 = "".join(
        str(floor_k_over_phi(k + 1) - floor_k_over_phi(k)) for k in range(1, 251)
    )
    require(beatty_250 == "".join("0" if ch == "1" else "1" for ch in fib_250),
            "GF-648 Beatty complement identity")
    require("000" not in fib_250 and "11" not in fib_250, "GF-648 Fibonacci bounded runs")
    for k in range(1, 21):
        require(len({fib_250[i:i + k] for i in range(250 - k + 1)}) == k + 1, "GF-648 p(k)=k+1")

    # 2. BA-351 (superlinear onset V_0(d, 1) = 8*d*(log2 log2 d + 2) permits zero transition density):
    #    Build slow-gap word x_slow with omega(v) = floor(log2 log2(v + 4)) + 2, s_1 = 2, s_{j+1} = s_j + omega(s_j) + 1.
    def omega(v):
        # exact floor(log2(floor(log2(v + 4)))) + 2
        lg1 = (v + 4).bit_length() - 1
        lg2 = lg1.bit_length() - 1
        return lg2 + 2

    ones = [2]
    while ones[-1] < 600:
        ones.append(ones[-1] + omega(ones[-1]) + 1)
    # Check alternating gaps (omega(s_j) and 1) on transitions
    trans = []
    for s in ones:
        trans.append(s - 2)
        trans.append(s - 1)
    slow_gaps = [trans[i + 1] - trans[i] for i in range(len(trans) - 1)]
    for idx in range(len(ones) - 1):
        require(slow_gaps[2 * idx] == 1 and slow_gaps[2 * idx + 1] == omega(ones[idx]),
                "BA-351 slow-gap alternating transition gaps")
    # Check superlinear onset bound for d=2..8: v >= 8*d*(ceil(log2 log2 d)+2) => omega(v)+3 < v/d
    for d in (2, 4, 8):
        lg_d = d.bit_length() - 1
        lg_lg_d = (lg_d.bit_length() - 1) if lg_d >= 1 else 0
        v_on = 8 * d * (lg_lg_d + 2)
        for v in range(v_on, v_on + 40):
            require((omega(v) + 3) * d < v, "BA-351 superlinear onset inequality")

    # 3. GF-632/634 periodic-background flip invariance (zero density vs universal laws)
    v0, q_grid, b_pow = 65536, 16, 16
    width = b_pow * q_grid
    c_left, c_right = v0 + 5 * width, v0 + 6 * width
    bg_cycle = (0, 0, 0, 1, 0, 1, 1, 1)
    for use_bg in (False, True):
        diffs = []
        for off in range(-4, width):
            bits = []
            for center in (c_left, c_right):
                pos = center + off
                bg_bit = bg_cycle[(pos - v0 - 1) % 8] if use_bg else 0
                g_idx, rem = divmod(pos - v0, q_grid)
                flip = 1 if (rem == 0 and g_idx >= 1 and ((g_idx & -g_idx).bit_length() - 1) % 2 == 0) else 0
                bits.append(bg_bit ^ flip)
            if bits[0] != bits[1]:
                diffs.append(off)
        require(diffs == [0], "GF-632/634 central flip invariance")

    # 4. Rational displacement control x_lam = ln 2 + 7/2^64 (lost initialization, preserved carries)
    lam = Q(7, 1 << 64)
    p64_t, e64_t, _ = certified_nearest(1, 64, lo, hi)
    p72_t, _, _ = certified_nearest(1, 72, lo, hi)
    p64_d, e64_d, _ = certified_nearest(1, 64, lo + lam, hi + lam)
    p72_d, _, _ = certified_nearest(1, 72, lo + lam, hi + lam)
    require(e64_d == e64_t and (p72_d - (1 << 8) * p64_d) == (p72_t - (1 << 8) * p64_t),
            "dyadic rational displacement preserves carries for v >= 64")
    require(Q(0) + lam != 0, "rational displacement fails literal initialization H(0) = 0")

    return (
        f"controls: gf648_lin_excl21=PASS ba351_slow_ones={len(ones)} "
        f"gf632_634_flip=PASS disp_carry_inv=PASS"
    )


def main(argv):
    sys.stdout.reconfigure(newline="\n")
    sys.stderr.reconfigure(newline="\n")
    negative_mode = None
    if len(argv) == 3 and argv[1] == "--negative":
        negative_mode = argv[2]
        allowed = {
            "incomplete-wait",
            "g1-collinear-rank",
            "g1-wrong-gnorm",
            "g2-reversed-weight",
            "g2-beta-no-loss",
            "g2-unbalanced-beta",
            "control-linear-onset",
        }
        if negative_mode not in allowed:
            sys.stderr.write(f"REJECT unknown negative mode {negative_mode}\n")
            return 1
    elif len(argv) != 1:
        sys.stderr.write("REJECT invalid arguments\n")
        return 1

    try:
        _, lo, hi = dyadic_ln2_enclosure(256)
        lines = [
            "phase91_logs_verify: OK",
            check_target_cc98(lo, hi, negative_mode),
            check_g1_mixed_minors(lo, hi, negative_mode),
            check_g2_crossbase(lo, hi, negative_mode),
            check_adversarial_controls(lo, hi, negative_mode),
        ]
        if negative_mode is not None:
            sys.stderr.write(f"REJECT negative mode {negative_mode} unexpectedly passed\n")
            return 1
        sys.stdout.write("\n".join(lines) + "\n")
        return 0
    except CertificateRejection as exc:
        sys.stderr.write(f"REJECT {exc}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
