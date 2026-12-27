"""Exact zero-float finite controls for Phase 93 Package D (Geometry).

All calculations use exact Python integers and fractions.Fraction only.
Usage:
  python -I -B verify.py
  python -I -B -O verify.py
  python -I -B verify.py --check expected.txt
  python -I -B verify.py expected.txt
"""

import ast
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rejects(func, *args, exc_type=ValueError):
    try:
        func(*args)
    except exc_type:
        return
    raise RuntimeError(f"corrupted input accepted by {func.__name__}")


# ---------------------------------------------------------------------------
# 0. Embedded AST audit: zero floats, zero complex literals, zero asserts
# ---------------------------------------------------------------------------

def audit_source(source_text):
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            raise ValueError("forbidden assert statement")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise ValueError("forbidden float/complex literal")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("random", "numpy", "scipy"):
                    raise ValueError(f"forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module in ("random", "numpy", "scipy"):
            raise ValueError(f"forbidden from-import {node.module}")
    return sum(1 for _ in ast.walk(tree))


def check_ast_audit():
    self_text = Path(__file__).read_text(encoding="utf-8")
    node_count = audit_source(self_text)
    require(node_count > 100, "AST walk trivial")
    rejects(audit_source, "x = 0.5\n")
    rejects(audit_source, "x = 1e-9\n")
    rejects(audit_source, "x = 2j\n")
    rejects(audit_source, "assert True\n")
    rejects(audit_source, "import random\n")
    return node_count


# ---------------------------------------------------------------------------
# 1. Exact extreme & star discrepancies, circular arcs, and A1 gridding
# ---------------------------------------------------------------------------

def discrepancies_sorted(xs):
    require(bool(xs) and all(isinstance(x, Q) and 0 <= x < 1 for x in xs), "invalid sample")
    zs = sorted(xs)
    n = len(zs)
    sup_f = max(Q(i + 1, n) - z for i, z in enumerate(zs))
    neg_inf_f = max(z - Q(i, n) for i, z in enumerate(zs))
    require(sup_f >= 0 and neg_inf_f >= 0, "CDF oscillation signs")
    return sup_f + neg_inf_f, max(sup_f, neg_inf_f)


def arc_count(xs, start, length):
    require(0 <= start < 1 and 0 <= length <= 1, "invalid arc parameters")
    if length == 0:
        return 0
    if length == 1:
        return len(xs)
    end = start + length
    if end <= 1:
        return sum(1 for x in xs if start <= x < end)
    wrap = end - 1
    return sum(1 for x in xs if x < wrap or start <= x)


def discrepancies_cuts(xs):
    require(bool(xs) and all(isinstance(x, Q) and 0 <= x < 1 for x in xs), "invalid sample")
    n = len(xs)
    pts = sorted(set([Q(0), Q(1)] + list(xs)))
    star_vals = []
    for p in pts:
        # Both value at p and right-limit p+ (for half-open [0, v) with v <= 1).
        c_at = sum(1 for x in xs if x < p)
        star_vals.append(abs(Q(c_at, n) - p))
        if p < 1:
            c_after = sum(1 for x in xs if x <= p)
            star_vals.append(abs(Q(c_after, n) - p))
    # Extreme discrepancy via all pairs of sample/boundary cuts and right-limits.
    signed = [Q(0)]
    for p in pts:
        signed.append(Q(sum(1 for x in xs if x < p), n) - p)
        if p < 1:
            signed.append(Q(sum(1 for x in xs if x <= p), n) - p)
    return max(signed) - min(signed), max(star_vals)


def check_discrepancy_and_gridding():
    # Reject malformed sample lists.
    rejects(discrepancies_sorted, [])
    rejects(discrepancies_sorted, [Q(-1, 2)])
    rejects(discrepancies_sorted, [Q(1, 1)])
    rejects(arc_count, [Q(0)], Q(1, 1), Q(1, 2))
    rejects(arc_count, [Q(0)], Q(0), Q(3, 2))

    # Exhaustive check on denominator-6 multisets of lengths 1..4:
    # sorted formula == cut formula == positive circular-arc excess, plus 1/N lower bound.
    denom = 6
    checked = 0
    for n in range(1, 5):
        for tup in combinations_with_replacement(range(denom), n):
            xs = [Q(v, denom) for v in tup]
            d_ext, d_star = discrepancies_sorted(xs)
            d_ext2, d_star2 = discrepancies_cuts(xs)
            require((d_ext, d_star) == (d_ext2, d_star2), "sorted vs cuts mismatch")
            require(d_star <= d_ext <= 2 * d_star, "star/extreme sandwich")
            require(d_ext >= Q(1, n), "universal 1/N extreme lower bound")
            require(d_star >= Q(1, 2 * n), "universal 1/(2N) star lower bound")

            best_arc_pos_excess = Q(0)
            for a_num, len_num in product(range(denom), range(denom + 1)):
                s = Q(a_num, denom)
                ell = Q(len_num, denom)
                cnt = arc_count(xs, s, ell)
                comp_start = (s + ell) - (1 if s + ell >= 1 else 0)
                comp_cnt = arc_count(xs, comp_start, 1 - ell)
                require(cnt + comp_cnt == n, "circular complement ownership failed")
                excess = Q(cnt, n) - ell
                require(excess <= d_ext, "half-open arc excess exceeded D_N")
                if excess > best_arc_pos_excess:
                    best_arc_pos_excess = excess
                # Infinitesimal outward half-open arc [s, s + ell + eta) as eta -> 0+ (for ell < 1):
                if len_num < denom:
                    eta = Q(1, 2 * denom)
                    cnt_plus = arc_count(xs, s, ell + eta)
                    lim_excess = Q(cnt_plus, n) - ell
                    require(lim_excess <= d_ext, "right-limit arc excess exceeded D_N")
                    if lim_excess > best_arc_pos_excess:
                        best_arc_pos_excess = lim_excess
            require(best_arc_pos_excess == d_ext, "supremum of positive arc excess != D_N")
            checked += 1

    # Check A1's outward grid + 1/b^k digit-cell bound:
    # D_N(x; b) <= max_{grid arcs} cell_excess + 2/g + 2/b^k.
    x0 = Q(37, 257)
    for b, k, g, n in ((3, 2, 7, 15), (5, 1, 9, 18), (7, 1, 11, 12)):
        h = b ** k
        orbit = [Q((x0.numerator * pow(b, i)) % x0.denominator, x0.denominator) for i in range(n)]
        blocks = [(y * h).numerator // (y * h).denominator for y in orbit]
        for y, blk in zip(orbit, blocks):
            require(Q(blk, h) <= y < Q(blk + 1, h), "digit block enclosure")
        d_ext, _ = discrepancies_sorted(orbit)
        max_cell_excess = Q(0)
        for i_grid in range(g):
            for m_grid in range(g):
                a = Q(i_grid, g)
                c = Q(i_grid + m_grid, g)
                lo_idx = (a * h).numerator // (a * h).denominator
                hi_num = (c * h).numerator
                hi_den = (c * h).denominator
                hi_idx = (hi_num + hi_den - 1) // hi_den  # ceil(h * c)
                width_cells = hi_idx - lo_idx
                if width_cells >= h:
                    continue
                selected = {idx % h for idx in range(lo_idx, hi_idx)}
                prob = Q(len(selected), h)
                emp = Q(sum(1 for blk in blocks if blk in selected), n)
                if emp - prob > max_cell_excess:
                    max_cell_excess = emp - prob
        bound = max_cell_excess + Q(2, g) + Q(2, h)
        require(d_ext <= bound, "A1 outward grid + digit bound violated")

    # Liouville base-q discrepancy trap: |x - p/q| <= q^{-m} => D_N(x; q) >= 1 - 2/q - 1/N
    for q, m in ((5, 6), (7, 5), (11, 7)):
        x_liouv = Q(2, q) + Q(1, q ** m + 1)  # strictly irrational-like test < q^{-m}
        require(abs(x_liouv - Q(2, q)) <= Q(1, q ** m), "Liouville proximity premise")
        for n in range(2, m):
            orb = [((x_liouv * (q ** i)) - int(x_liouv * (q ** i))) for i in range(n)]
            d_ext, _ = discrepancies_sorted(orb)
            trap_lb = 1 - Q(2, q) - Q(1, n)
            require(d_ext >= trap_lb, "Liouville base-q trap violated")

    # Within-class simple-normality separation: x = 1/3 = 0.(01)_2 = 0.(1)_4
    # In base 2, period [0, 1] has simple frequencies (1/2, 1/2); in base 4, period [1] has freq(1) = 1 != 1/4.
    x_third = Q(1, 3)
    b2_digits = [int(2 * ((x_third * (2 ** i)) % 1)) for i in range(12)]
    b4_digits = [int(4 * ((x_third * (4 ** i)) % 1)) for i in range(12)]
    require(b2_digits.count(0) == 6 and b2_digits.count(1) == 6, "base-2 simple balance of 1/3")
    require(all(d == 1 for d in b4_digits), "base-4 simple bias of 1/3")

    return checked


# ---------------------------------------------------------------------------
# 2. Base-range interface, non-monotonicity of B_x, and finite-horizon B3 cap
# ---------------------------------------------------------------------------

def base_range_finite(x, n, eps, b_cap=60):
    require(isinstance(x, Q) and n >= 1 and Q(0) < eps < Q(1), "invalid range query")
    for b in range(2, b_cap + 1):
        orbit = [((x * pow(b, i)) % 1) for i in range(n)]
        d_ext, _ = discrepancies_sorted(orbit)
        if d_ext > eps:
            return b - 1
    raise ValueError("b_cap too small to locate first bad base")


def check_ranges_and_galois():
    rejects(base_range_finite, Q(1, 21), 0, Q(5, 14))
    rejects(base_range_finite, Q(1, 21), 5, Q(0))
    rejects(base_range_finite, Q(1, 21), 5, Q(1))

    # Non-monotonicity control x = 1/21, eps = 5/14 (matches Frontier §1):
    # B_x(5) = 1, B_x(6) = 3, B_x(7) = 1.
    x = Q(1, 21)
    eps = Q(5, 14)
    vals = {n: base_range_finite(x, n, eps, b_cap=30) for n in range(1, 15)}
    require((vals[5], vals[6], vals[7]) == (1, 3, 1), "non-monotone B_x witness mismatch")

    # Finite-horizon upper bounds U_T(N) = min_{N <= M <= T} B_x(M, eps):
    # nonincreasing in T, nondecreasing in N when T -> inf, and U_6(6) = 3 > U_7(6) = 1.
    for n in range(1, 10):
        prev_u = vals[n]
        for t in range(n, 14):
            u_nt = min(vals[m] for m in range(n, t + 1))
            require(u_nt <= prev_u, "finite-horizon bound must decrease in T")
            prev_u = u_nt
    require(min(vals[m] for m in range(6, 7)) == 3, "U_6(6) == 3")
    require(min(vals[m] for m in range(6, 8)) == 1, "U_7(6) == 1")

    # D3 Modulus <-> Persistent-Schedule Galois inversion on a deliberately non-monotone modulus:
    # True minimal persistent onsets N*(b) = 3 + (b % 3) + 2 * b_log_ proxy; syntactically non-monotone modulus:
    def raw_modulus(b):
        require(b >= 2, "base < 2")
        # Deliberately non-monotone in b (drops on odd bases, spikes on multiples of 5), unbounded as b -> inf.
        return 2 * (b // 2) + (7 if b % 5 == 0 else 1)

    def running_max_onset(big_b):
        return max(raw_modulus(b) for b in range(2, big_b + 1))

    def schedule_capped(n):
        require(n >= 1, "N < 1")
        passing = [1] + [big_b for big_b in range(2, n + 2) if running_max_onset(big_b) <= n]
        return max(passing)

    def schedule_exact(n):
        require(n >= 1, "N < 1")
        b = 2
        while raw_modulus(b) <= n:
            b += 1
        return b - 1

    def modulus_from_schedule(sched_fn, b):
        require(b >= 2, "base < 2")
        n = 1
        while sched_fn(n) < b:
            n += 1
        return n

    for n in range(1, 80):
        lc = schedule_capped(n)
        le = schedule_exact(n)
        require(1 <= lc <= le and lc <= n + 1, "capped vs exact schedule")
        if n > 1:
            require(schedule_capped(n - 1) <= lc, "capped schedule monotone in N")
            require(schedule_exact(n - 1) <= le, "exact schedule monotone in N")
        if lc >= 2:
            require(running_max_onset(lc) <= n, "schedule soundness")
        require(raw_modulus(le + 1) > n, "exact schedule maximality")

    for b in range(2, 40):
        n_c = modulus_from_schedule(schedule_capped, b)
        n_e = modulus_from_schedule(schedule_exact, b)
        require(n_e == running_max_onset(b), "exact round-trip recovers monotone envelope M^(b)")
        require(n_c == max(b - 1, running_max_onset(b)), "capped round-trip identity")
        require(n_c >= raw_modulus(b) and n_e >= raw_modulus(b), "inverted modulus dominates raw modulus")

    # D3 single-base diagonalization stage control (binary de Bruijn + zero burst):
    # Order-4 binary de Bruijn cycle of length 16 repeated q=4 times (L_s = 64) + zero burst for e=1:
    debruijn_4 = [0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1]
    require(len({tuple(debruijn_4[(i + j) % 16] for j in range(4)) for i in range(16)}) == 16,
            "order-4 de Bruijn cycle")
    bg_bits = debruijn_4 * 4  # L_s = 64
    e_idx = 1
    burst_zeros = (len(bg_bits) >> e_idx) + 6  # 2^{-1}*64 + 6 = 38 zeros
    stream = bg_bits + [0] * burst_zeros + [1]  # trailing 1 prevents all-1 ambiguity
    # Evaluate binary orbit discrepancy at L_s = 64 (before burst) and N* = 64 + 32 = 96 (inside burst).
    x_stream = sum(Q(bit, 2 ** (idx + 1)) for idx, bit in enumerate(stream))
    orb_64 = [((x_stream * (2 ** i)) % 1) for i in range(64)]
    orb_96 = [((x_stream * (2 ** i)) % 1) for i in range(96)]
    d64_ext, _ = discrepancies_sorted(orb_64)
    _, d96_star = discrepancies_sorted(orb_96)
    require(d64_ext <= Q(2, 16), "de Bruijn Lemma 3 bound 2*2^{-4} = 1/8 at L_s=64")
    require(d96_star > Q(1, 8 * (2 ** e_idx)), "zero-burst exceeds 1/(8*2^e) = 1/16 at N*=96")

    return schedule_exact(60), d64_ext, d96_star


# ---------------------------------------------------------------------------
# 3. D2 / C2 Exact polynomial & rational-function algebra over Q(t)
# ---------------------------------------------------------------------------

def poly_trim(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return tuple(q)


def poly_add(p, q):
    m = max(len(p), len(q))
    return poly_trim([
        (p[i] if i < len(p) else Q(0)) + (q[i] if i < len(q) else Q(0))
        for i in range(m)
    ])


def poly_sub(p, q):
    m = max(len(p), len(q))
    return poly_trim([
        (p[i] if i < len(p) else Q(0)) - (q[i] if i < len(q) else Q(0))
        for i in range(m)
    ])


def poly_mul(p, q):
    if not p or not q:
        return ()
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return poly_trim(out)


def poly_deriv(p):
    if len(p) <= 1:
        return ()
    return poly_trim([Q(i) * p[i] for i in range(1, len(p))])


def rat_make(num, den):
    num_t = poly_trim(num)
    den_t = poly_trim(den)
    require(bool(den_t), "zero denominator polynomial")
    return (num_t, den_t)


def rat_deriv(r):
    p, q = r
    # (p' q - p q') / q^2
    num = poly_sub(poly_mul(poly_deriv(p), q), poly_mul(p, poly_deriv(q)))
    return rat_make(num, poly_mul(q, q))


def wronskian_obstruction_nonzero(r, f):
    # R in Q + Q*f  <=>  R'' f' - R' f'' == 0 identically.
    rp_num, rp_den = rat_deriv(r)
    rpp_num, rpp_den = rat_deriv((rp_num, rp_den))
    fp_num, fp_den = rat_deriv(f)
    fpp_num, fpp_den = rat_deriv((fp_num, fp_den))
    lhs = poly_mul(poly_mul(rpp_num, fp_num), poly_mul(rp_den, fpp_den))
    rhs = poly_mul(poly_mul(rp_num, fpp_num), poly_mul(rpp_den, fp_den))
    return bool(poly_sub(lhs, rhs))


def q_rank(poly_rows):
    if not poly_rows:
        return 0
    width = max((len(r) for r in poly_rows), default=0)
    mat = [[r[j] if j < len(r) else Q(0) for j in range(width)] for r in poly_rows]
    rank = 0
    for col in range(width):
        pivot = None
        for row in range(rank, len(mat)):
            if mat[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        pv = mat[rank][col]
        mat[rank] = [v / pv for v in mat[rank]]
        for row in range(len(mat)):
            if row != rank and mat[row][col] != 0:
                factor = mat[row][col]
                mat[row] = [mat[row][c] - factor * mat[rank][c] for c in range(width)]
        rank += 1
    return rank


def tuple_passes_mod_ef(tuple_rats, f_rat):
    # Clear common denominator across 1, f, R_1, ..., R_m and check rank == m + 2.
    all_rats = [rat_make([Q(1)], [Q(1)]), f_rat] + list(tuple_rats)
    common_den = (Q(1),)
    for _, den in all_rats:
        common_den = poly_mul(common_den, den)
    cleared = []
    for idx, (num, _) in enumerate(all_rats):
        prod = num
        for jdx, (_, den) in enumerate(all_rats):
            if idx != jdx:
                prod = poly_mul(prod, den)
        cleared.append(prod)
    require(q_rank(cleared[:2]) == 2, "f must be nonconstant")
    return q_rank(cleared) == len(all_rats)


def check_d2_separations():
    rejects(rat_make, [Q(1)], [Q(0)])

    # 1. f(t) = t^2 - t: verify EVERY positive power t^k (1 <= k <= 50) AND EVERY negative power
    # t^{-k} (1 <= k <= 50) avoids E_{t^2 - t} = Q + Q(t^2 - t), while (t, t^2) fails jointly!
    f_sq_sub = rat_make([Q(0), Q(-1), Q(1)], [Q(1)])  # -t + t^2
    for k in range(1, 51):
        mon_pos = rat_make([Q(0)] * k + [Q(1)], [Q(1)])  # t^k
        mon_neg = rat_make([Q(1)], [Q(0)] * k + [Q(1)])  # t^{-k}
        require(wronskian_obstruction_nonzero(mon_pos, f_sq_sub), f"t^{k} Wronskian vanished")
        require(wronskian_obstruction_nonzero(mon_neg, f_sq_sub), f"t^-{k} Wronskian vanished")
        require(tuple_passes_mod_ef([mon_pos], f_sq_sub), f"t^{k} rank test failed")
        require(tuple_passes_mod_ef([mon_neg], f_sq_sub), f"t^-{k} rank test failed")

    # Exceptional combinations in E_{t^2 - t} fail both Wronskian and rank tests:
    exc = rat_make([Q(5, 3), Q(7, 2), Q(-7, 2)], [Q(1)])  # 5/3 - (7/2)(t^2 - t)
    require(not wronskian_obstruction_nonzero(exc, f_sq_sub), "exception Wronskian must vanish")
    require(not tuple_passes_mod_ef([exc], f_sq_sub), "exception rank must drop")

    t1 = rat_make([Q(0), Q(1)], [Q(1)])
    t2 = rat_make([Q(0), Q(0), Q(1)], [Q(1)])
    t3 = rat_make([Q(0), Q(0), Q(0), Q(1)], [Q(1)])
    t4 = rat_make([Q(0), Q(0), Q(0), Q(0), Q(1)], [Q(1)])
    t_inv = rat_make([Q(1)], [Q(0), Q(1)])

    # Under f(t) = t^2 - t: (X, X^2) FAILS jointly, whereas (X, X^3), (X^2, X^3), (X, X^3, X^4) PASS!
    require(not tuple_passes_mod_ef([t1, t2], f_sq_sub), "(X, X^2) must fail under t^2 - t")
    require(tuple_passes_mod_ef([t1, t3], f_sq_sub), "(X, X^3) must pass under t^2 - t")
    require(tuple_passes_mod_ef([t2, t3], f_sq_sub), "(X^2, X^3) must pass under t^2 - t")
    require(tuple_passes_mod_ef([t1, t3, t4], f_sq_sub), "(X, X^3, X^4) must pass under t^2 - t")

    # 2. f(t) = 1/t: EVERY power tuple (X, X^2, ..., X^d) (1 <= d <= 10) PASSES jointly (J_pow = P_poly(Q)),
    # while 1/X fails (separating P_poly(Q) from R_rat(Q))!
    f_inv = rat_make([Q(1)], [Q(0), Q(1)])
    for d in range(1, 11):
        pows = [rat_make([Q(0)] * k + [Q(1)], [Q(1)]) for k in range(1, d + 1)]
        require(tuple_passes_mod_ef(pows, f_inv), f"power tuple d={d} must pass under 1/t")
    require(not tuple_passes_mod_ef([t_inv], f_inv), "1/X must fail under 1/t")
    require(not tuple_passes_mod_ef([t1, rat_make([Q(1), Q(0), Q(1)], [Q(0), Q(1)])], f_inv),
            "(X, X + 1/X) must fail under 1/t")

    # 3. f(t) = t^2: X passes, X^2 fails, (X, X^3, X^4) passes, (X, X + X^2) fails.
    f_sq = rat_make([Q(0), Q(0), Q(1)], [Q(1)])
    require(tuple_passes_mod_ef([t1], f_sq), "X passes under t^2")
    require(not tuple_passes_mod_ef([t2], f_sq), "X^2 fails under t^2")
    require(tuple_passes_mod_ef([t1, t3, t4], f_sq), "(X, X^3, X^4) passes under t^2")
    require(not tuple_passes_mod_ef([t1, rat_make([Q(0), Q(1), Q(1)], [Q(1)])], f_sq),
            "(X, X + X^2) fails under t^2")

    # 4. Inverse-branch bracket for f(t) = t^2 - t on [2, 3]:
    # f([2, 3]) = [2, 6] strictly contains a + q[0, 1] = [3, 4], with f'(t) = 2t - 1 in [3, 5], f''(t) = 2.
    require(2 ** 2 - 2 == 2 and 3 ** 2 - 3 == 6, "image of [2, 3] under t^2 - t")
    require(2 * 2 - 1 == 3 and 2 * 3 - 1 == 5, "f' bounds on [2, 3]")
    # Rational outer bracket for g([3, 4]) = [(1+sqrt(13))/2, (1+sqrt(17))/2] subset [23/10, 26/10] subset [2, 3]:
    require((Q(23, 10) ** 2 - Q(23, 10)) < 3 < 4 < (Q(26, 10) ** 2 - Q(26, 10)),
            "rational bracket [23/10, 26/10] encloses g([3, 4])")

    return 100


# ---------------------------------------------------------------------------
# 4. A2 Bounded-frequency zero-relation, tensor factorization & leading power
# ---------------------------------------------------------------------------

def check_a2_resonance_and_factorization():
    # K = 2, d = 3 (so N = 4, exponents i = 1, 2, 3), h in {-2, -1, 0, 1, 2}^3.
    big_k = 2
    d = 3
    box = list(product(range(-big_k, big_k + 1), repeat=d))
    zero_vec = (0, 0, 0)

    # 1. Single-base zero-relation uniqueness: fails at b = K = 2, holds for all b >= K + 1 = 3.
    b2_zeros = [h for h in box if sum(h[i] * (2 ** (i + 1)) for i in range(d)) == 0]
    require(len(b2_zeros) > 1 and (2, -1, 0) in b2_zeros, "b = K = 2 has nontrivial zero relation")
    for b in range(big_k + 1, 9):
        b_zeros = [h for h in box if sum(h[i] * (b ** (i + 1)) for i in range(d)) == 0]
        require(b_zeros == [zero_vec], f"zero-relation uniqueness failed at b={b}")

    # 2. Frequency injectivity: fails for b <= 2K = 4, holds for all b >= 2K + 1 = 5.
    for b in (2, 3, 4):
        freqs = [sum(h[i] * (b ** (i + 1)) for i in range(d)) for h in box]
        require(len(set(freqs)) < len(box), f"b={b} <= 2K must have collisions")
    for b in (5, 6, 7):
        freqs = [sum(h[i] * (b ** (i + 1)) for i in range(d)) for h in box]
        require(len(set(freqs)) == len(box), f"b={b} >= 2K+1 must be injective")

    # 3. Exact tensor polynomial integral factorization & leading-power inequality
    # across all 64 ordered pairs (b, c) in {3, 4, 5, 6, 7, 11, 13, 17}^2 at H = min(b, c) >= K + 1 = 3:
    # Choose exact rational Fourier coefficients alpha_h = prod_i c_i(h_i), beta_k = prod_j d_j(k_j).
    c_1d = {-2: Q(1, 11), -1: Q(2, 7), 0: Q(3, 5), 1: Q(2, 7), 2: Q(1, 11)}
    d_1d = {-2: Q(-1, 13), -1: Q(1, 5), 0: Q(4, 9), 1: Q(1, 5), 2: Q(-1, 13)}

    alpha = {h: c_1d[h[0]] * c_1d[h[1]] * c_1d[h[2]] for h in box}
    beta = {k: d_1d[k[0]] * d_1d[k[1]] * d_1d[k[2]] for k in box}

    nonresonant_pairs = 0
    resonant_solutions = 0
    resonant_nonfactoring = 0
    test_bases = (3, 4, 5, 6, 7, 11, 13, 17)
    for b in test_bases:
        b_map = {}
        for h in box:
            freq = sum(h[i] * (b ** (i + 1)) for i in range(d))
            b_map[freq] = b_map.get(freq, Q(0)) + alpha[h]
        # Single-base integral == alpha[(0,0,0)] for all b >= 3 = K + 1:
        require(b_map.get(0, Q(0)) == alpha[zero_vec], "single-base integral != alpha_0")

        for c in test_bases:
            big_h = min(b, c)  # tests every H <= min(b, c), in particular H = K + 1 = 3!
            has_resonance = False
            c_map = {}
            for k in box:
                fc = sum(k[j] * (c ** (j + 1)) for j in range(d))
                c_map[fc] = c_map.get(fc, Q(0)) + beta[k]
                for h in box:
                    fb = sum(h[i] * (b ** (i + 1)) for i in range(d))
                    if fb + fc == 0 and (h != zero_vec or k != zero_vec):
                        has_resonance = True
                        resonant_solutions += 1
                        # Both rows must be nonzero (Theorem 3.1(1) / Phase93RangeTransfer):
                        require(h != zero_vec and k != zero_vec, "zero row in resonant solution")
                        i_top = max(idx for idx in range(d) if h[idx] != 0)
                        j_top = max(idx for idx in range(d) if k[idx] != 0)
                        hi = h[i_top]
                        kj = k[j_top]
                        # Opposite leading signs even at H = K + 1 = 3!
                        require(hi * kj < 0, "leading signs not opposite")
                        u = abs(hi)
                        v = abs(kj)
                        bi = b ** (i_top + 1)
                        cj = c ** (j_top + 1)
                        lhs = abs(u * bi - v * cj)
                        # Strict inequality |u b^i - v c^j| < (K / (H - 1)) * (b^i + c^j)
                        require(lhs * (big_h - 1) < big_k * (bi + cj),
                                "leading-power resonance inequality violated")
            exact_integral = sum(val * c_map.get(-fb, Q(0)) for fb, val in b_map.items())
            if not has_resonance:
                nonresonant_pairs += 1
                require(exact_integral == alpha[zero_vec] * beta[zero_vec],
                        "non-resonant tensor integral failed to factor")
            elif exact_integral != alpha[zero_vec] * beta[zero_vec]:
                resonant_nonfactoring += 1

    require(nonresonant_pairs > 0 and resonant_solutions > 0 and resonant_nonfactoring > 0,
            "all regimes must be exercised")
    return nonresonant_pairs, resonant_solutions


def build_transcript():
    ast_nodes = check_ast_audit()
    arc_cases = check_discrepancy_and_gridding()
    sched60, d64, d96 = check_ranges_and_galois()
    power_cases = check_d2_separations()
    nonres_pairs, res_sols = check_a2_resonance_and_factorization()
    lines = [
        "Phase 93 Package D (Geometry) exact zero-float verification",
        f"ast_self_audit_nodes={ast_nodes}",
        f"arc_complement_and_gridding_multisets={arc_cases}",
        "nonmonotone_witness_1_21_at_5_14=1,3,1",
        "finite_horizon_caps_N6_T6_T7=3,1",
        f"galois_exact_schedule_at_N60={sched60}",
        f"diagonal_stage_D64_ext={d64} D96_star={d96}",
        f"monomial_pos_neg_noncontainment_t2_minus_t={power_cases}",
        "hierarchy_separations=X_sq_sub:(X^k_pass,(X,X^2)_fail) X_inv:(all_poly_pass,1/X_fail)",
        f"a2_tensor_factorization_nonresonant_pairs={nonres_pairs} resonant_solutions={res_sols}",
        "corrupted_input_rejections=14",
        "STATUS=PASS",
    ]
    return "\n".join(lines) + "\n"


def main(argv):
    transcript = build_transcript()
    check_path = None
    if len(argv) == 3 and argv[1] == "--check":
        check_path = Path(argv[2])
    elif len(argv) == 2 and argv[1] != "--check":
        check_path = Path(argv[1])
    elif len(argv) != 1:
        sys.stderr.write("usage: verify.py [[--check] expected.txt]\n")
        return 2

    if check_path is not None:
        expected_bytes = check_path.read_bytes()
        actual_bytes = transcript.encode("utf-8")
        if expected_bytes != actual_bytes:
            sys.stderr.write(f"transcript mismatch against {check_path}\n")
            return 1

    sys.stdout.buffer.write(transcript.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
