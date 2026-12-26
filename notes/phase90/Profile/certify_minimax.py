#!/usr/bin/env python3
"""Exact integer and rational minimax verifier for the binary Champernowne profile.

Phase 90 Package A1 (strictly blind reconstruction).
Uses only exact Python integers and fractions.Fraction, with zero floating-point
operations and zero assert statements (identical behavior under -O).
"""

import ast
import bisect
import copy
from fractions import Fraction
import hashlib
import heapq
import pathlib
import sys


class CertificateError(ValueError):
    """Raised when a minimax enclosure certificate or invariant check fails."""


class VerificationFailure(RuntimeError):
    """Raised when a positive or negative verification control fails."""


def require(condition, message):
    if not condition:
        raise VerificationFailure(message)


def require_cert(condition, message):
    if not condition:
        raise CertificateError(message)


# ---------------------------------------------------------------------------
# 1. AST self-audit (rejects float/complex literals & calls, math, and assert)
# ---------------------------------------------------------------------------


def audit_own_ast(source_path):
    source_bytes = source_path.read_bytes()
    require(b"\r" not in source_bytes, "AST audit failed: CR byte found in source")
    tree = ast.parse(source_bytes.decode("utf-8"), filename=str(source_path))
    forbidden_imports = {"math", "cmath", "decimal", "random", "numpy", "scipy"}
    forbidden_calls = {"float", "complex", "eval", "exec"}
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Assert):
            raise VerificationFailure("AST audit failed: ast.Assert is forbidden")
        if isinstance(node, ast.Div):
            raise VerificationFailure(
                "AST audit failed: ast.Div (/) is forbidden; use Fraction(num, den)"
            )
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise VerificationFailure("AST audit failed: float/complex literal found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top in forbidden_imports:
                    raise VerificationFailure(f"AST audit failed: forbidden import {top}")
        if isinstance(node, ast.ImportFrom) and node.module:
            top = node.module.split(".")[0]
            if top in forbidden_imports:
                raise VerificationFailure(f"AST audit failed: forbidden import {top}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise VerificationFailure(f"AST audit failed: forbidden call {node.func.id}")
    sha256_hex = hashlib.sha256(source_bytes).hexdigest()
    return node_count, len(source_bytes), sha256_hex


# ---------------------------------------------------------------------------
# 2. Exact rational elementary kernels and periodic infinite-series evaluators
# ---------------------------------------------------------------------------


def fract_q(x):
    return x - x.__floor__()


def dist_int_q(y):
    fy = fract_q(y)
    return fy if 2 * fy <= 1 else 1 - fy


def B_kernel_q(t, y):
    pos = 2 * y - 1 if 2 * y > 1 else Fraction(0)
    m = t if t < pos else pos
    return m - t * y


def c_kernel_q(t, y):
    pos = 2 * y - 1 if 2 * y > 1 else Fraction(0)
    m = t if t < pos else pos
    return dist_int_q(y) - m + t * y


def K_kernel_q(u, z):
    m = u if u < z else z
    return m - u * z


def doubling_orbit_q(x):
    seen = {}
    orbit = []
    cur = fract_q(x)
    while cur not in seen:
        seen[cur] = len(orbit)
        orbit.append(cur)
        cur = fract_q(2 * cur)
    p0 = seen[cur]
    per = len(orbit) - p0
    return orbit, p0, per


def sum_doubling_series_q(values, p0, per):
    total = Fraction(0)
    for i in range(p0):
        total += Fraction(values[i], 1 << i)
    cyc = Fraction(0)
    for j in range(per):
        cyc += Fraction(values[p0 + j], 1 << j)
    if cyc != 0:
        factor = Fraction(1 << per, (1 << p0) * ((1 << per) - 1))
        total += cyc * factor
    return total


def takagi_q(z):
    orbit, p0, per = doubling_orbit_q(z)
    return sum_doubling_series_q([dist_int_q(y) for y in orbit], p0, per)


def F_gf639_q(t, z):
    z_orb, z_p0, z_per = doubling_orbit_q(z)
    t_orb, t_p0, t_per = doubling_orbit_q(t)
    t_val = sum_doubling_series_q([dist_int_q(y) for y in z_orb], z_p0, z_per)
    b_val = sum_doubling_series_q([B_kernel_q(t, y) for y in z_orb], z_p0, z_per)
    k_val = sum_doubling_series_q([K_kernel_q(u, z) for u in t_orb], t_p0, t_per)
    return -t_val + b_val + k_val


def C_series_q(t, z):
    z_orb, z_p0, z_per = doubling_orbit_q(z)
    return sum_doubling_series_q([c_kernel_q(t, y) for y in z_orb], z_p0, z_per)


def S_series_q(t, z):
    t_orb, t_p0, t_per = doubling_orbit_q(t)
    return sum_doubling_series_q([K_kernel_q(u, z) for u in t_orb], t_p0, t_per)


def A_series_q(t, z):
    return C_series_q(t, z) - S_series_q(t, z)


def H_profile_q(t, z):
    return Fraction(A_series_q(t, z), 1 + t)


def A_partial_q(n, t, z):
    total = Fraction(0)
    cur_z = fract_q(z)
    cur_t = fract_q(t)
    for i in range(n):
        total += Fraction(c_kernel_q(t, cur_z) - K_kernel_q(cur_t, z), 1 << i)
        cur_z = fract_q(2 * cur_z)
        cur_t = fract_q(2 * cur_t)
    return total


def format_decimal_floor(q, digits):
    require(q >= 0, "format_decimal_floor expects nonnegative rational")
    scaled = (q.numerator * (10 ** digits)) // q.denominator
    s = str(scaled).zfill(digits + 1)
    return s[:-digits] + "." + s[-digits:]


def format_decimal_ceil(q, digits):
    require(q >= 0, "format_decimal_ceil expects nonnegative rational")
    num = q.numerator * (10 ** digits)
    scaled = (num + q.denominator - 1) // q.denominator
    s = str(scaled).zfill(digits + 1)
    return s[:-digits] + "." + s[-digits:]


def binary_periodic_rational(prefix_bits, period_bits):
    p_len = len(prefix_bits)
    p_val = int(prefix_bits, 2) if p_len > 0 else 0
    c_len = len(period_bits)
    c_val = int(period_bits, 2)
    return Fraction(p_val, 1 << p_len) + Fraction(c_val, (1 << p_len) * ((1 << c_len) - 1))


# ---------------------------------------------------------------------------
# 3. Fast exact bit-shifted dyadic solver (discovery engine)
# ---------------------------------------------------------------------------

Q_BITS = 68
HALF_Q = 1 << (Q_BITS - 1)
FULL_Q = 1 << Q_BITS
MASK_Q = FULL_Q - 1


def prep_dyadic_t_scaled(a, k):
    t_q = a << (Q_BITS - k)
    terms = []
    for i in range(k):
        u_q = (t_q << i) & MASK_Q
        if u_q != 0:
            terms.append((Q_BITS - i, u_q))
    return t_q, terms


def eval_A_3Q_scaled(t_q, t_terms, m, d):
    if m == 0 or m == (1 << d):
        return 0
    z_q = m << (Q_BITS - d)
    c_sum = 0
    for i in range(d):
        y_q = (z_q << i) & MASK_Q
        if y_q == 0:
            continue
        if y_q <= HALF_Q:
            ct_2q = (FULL_Q + t_q) * y_q
        else:
            pos_q = (y_q << 1) - FULL_Q
            min_q = t_q if t_q < pos_q else pos_q
            ct_2q = ((FULL_Q - y_q - min_q) << Q_BITS) + t_q * y_q
        c_sum += ct_2q << (Q_BITS - i)
    s_sum = 0
    for sh, u_q in t_terms:
        min_q = u_q if u_q < z_q else z_q
        s_sum += ((min_q << Q_BITS) - u_q * z_q) << sh
    return c_sum - s_sum


def maximize_z_dyadic(a, k, tol_shift=58, max_pops=6000, return_cover=False):
    t_q, t_terms = prep_dyadic_t_scaled(a, k)
    num_base = 2 * (FULL_Q + t_q)
    a1 = eval_A_3Q_scaled(t_q, t_terms, 1, 1)
    best_lb = a1 if a1 > 0 else 0
    best_z = (1, 1) if a1 > 0 else (0, 0)
    tail1 = ((num_base << (2 * Q_BITS - 1)) + 2) // 3
    heap = [
        (-(best_lb + tail1), 1, 1, 0, 0, a1),
        (-(best_lb + tail1), 2, 1, 1, a1, 0),
    ]
    heapq.heapify(heap)
    uid = 2
    tol_3q = (FULL_Q + t_q) << (2 * Q_BITS - tol_shift)
    pruned_leaves = []
    pops = 0
    while heap and pops < max_pops:
        neg_ub, _, d, m, a_l, a_r = heapq.heappop(heap)
        ub = -neg_ub
        if ub - best_lb <= tol_3q or d >= Q_BITS - 2:
            heapq.heappush(heap, (neg_ub, 0, d, m, a_l, a_r))
            break
        pops += 1
        a_m = eval_A_3Q_scaled(t_q, t_terms, 2 * m + 1, d + 1)
        if a_m > best_lb:
            best_lb = a_m
            best_z = (2 * m + 1, d + 1)
        tail = ((num_base << (2 * Q_BITS - d - 1)) + 2) // 3
        for cm, c_l, c_r in ((2 * m, a_l, a_m), (2 * m + 1, a_m, a_r)):
            cub = (c_l if c_l >= c_r else c_r) + tail
            if cub > best_lb:
                uid += 1
                heapq.heappush(heap, (-cub, uid, d + 1, cm, c_l, c_r))
            elif return_cover:
                pruned_leaves.append((d + 1, cm))
    ub_rem = max((-heap[0][0] if heap else best_lb), best_lb)
    t_frac = Fraction(a, 1 << k)
    lb_frac = Fraction(Fraction(best_lb, 1 << (3 * Q_BITS)), 1 + t_frac)
    ub_frac = Fraction(Fraction(ub_rem, 1 << (3 * Q_BITS)), 1 + t_frac)
    if not return_cover:
        return lb_frac, ub_frac, best_z
    cover = pruned_leaves + [(item[2], item[3]) for item in heap]
    cover.sort(key=lambda dm: Fraction(dm[1], 1 << dm[0]))
    return lb_frac, ub_frac, best_z, cover


def build_support_line_q(a, k, z_m, z_d, tau, include_k_tail=True):
    """Construct exact affine lower bound alpha + beta*t <= G_{k,z}(t) on [a/2^k, (a+1)/2^k]."""
    full_z = 1 << z_d
    z = Fraction(z_m, full_z)
    alpha = -Fraction(2, 1 << k) * z * (1 - z) if include_k_tail else Fraction(0)
    beta = Fraction(0)
    if z_d > 0 and 0 < z_m < full_z:
        mask = full_z - 1
        half_z = 1 << (z_d - 1)
        tau_z = tau * full_z
        al_c = 0
        be_c = 0
        for i in range(z_d):
            ym = (z_m << i) & mask
            if ym == 0:
                continue
            sh = z_d - 1 - i
            if ym <= half_z:
                v = ym << sh
                al_c += v
                be_c += v
            elif tau_z <= (ym << 1) - full_z:
                v = (full_z - ym) << sh
                al_c += v
                be_c -= v
            else:
                al_c += ((full_z << 1) - 3 * ym) << sh
                be_c += ym << sh
        denom_c = 1 << (2 * z_d - 1)
        alpha += Fraction(al_c, denom_c)
        beta += Fraction(be_c, denom_c)
    if k > 0:
        omz_m = full_z - z_m
        al_k = 0
        be_k = 0
        for i in range(k):
            qi = a >> (k - i)
            sh = k - 1 - i
            if (tau * (1 << i) - qi) * full_z <= z_m:
                al_k += (omz_m * qi) << sh
                be_k -= omz_m
            else:
                al_k -= (z_m * (qi + 1)) << sh
                be_k += z_m
        alpha += Fraction(al_k, 1 << (k - 1 + z_d))
        beta += Fraction(be_k, full_z)
    return alpha, beta


def min_max_linear_fractional(t0, t1, lines):
    """Exact minimum over t in [t0, t1] of max_j (alpha_j + beta_j * t) / (1 + t)."""
    require_cert(len(lines) > 0, "empty supporting-line set on t-leaf")
    candidates = [t0, t1]
    n_lines = len(lines)
    for j in range(n_lines):
        a1, b1 = lines[j]
        for j2 in range(j + 1, n_lines):
            a2, b2 = lines[j2]
            if b1 != b2:
                t_int = Fraction(a2 - a1, b1 - b2)
                if t0 < t_int < t1:
                    candidates.append(t_int)
    best = None
    for p in candidates:
        den = 1 + p
        val = max(Fraction(al + be * p, den) for al, be in lines)
        if best is None or val < best:
            best = val
    return best


def lower_bound_t_leaf(a, k, witnesses):
    t0 = Fraction(a, 1 << k)
    t1 = Fraction(a + 1, 1 << k)
    line_map = {}
    specs = []
    for zm, zd in witnesses[:3]:
        for tau in (t0, t1):
            ab = build_support_line_q(a, k, zm, zd, tau)
            if ab not in line_map:
                line_map[ab] = (zm, zd, tau)
                specs.append((zm, zd, tau, ab[0], ab[1]))
    lb_val = min_max_linear_fractional(t0, t1, list(line_map.keys()))
    return lb_val, specs


def discover_minimax_certificate(target_gap=Fraction(1, 10 ** 16), max_pops=600):
    ep_cache = {}

    def get_ep(a, k):
        while k > 0 and (a & 1) == 0:
            a >>= 1
            k -= 1
        if (a, k) not in ep_cache:
            ep_cache[(a, k)] = maximize_z_dyadic(a, k, tol_shift=60)
        return ep_cache[(a, k)]

    best_ub = Fraction(2, 3)
    best_t_ak = (0, 0)
    best_z_md = (0, 0)
    heap = []
    uid = 0

    for a in range(8):
        k = 3
        _, ub0, z0 = get_ep(a, k)
        _, ub1, z1 = get_ep(a + 1, k)
        _, ubm, zm = get_ep(2 * a + 1, k + 1)
        for ubc, ak_c, zc in (
            (ub0, (a, k), z0),
            (ub1, (a + 1, k), z1),
            (ubm, (2 * a + 1, k + 1), zm),
        ):
            if ubc < best_ub:
                best_ub, best_t_ak, best_z_md = ubc, ak_c, zc
        wits = sorted({z0, zm, z1, (1, 1)})
        lb_val, specs = lower_bound_t_leaf(a, k, wits)
        uid += 1
        heapq.heappush(heap, (lb_val, uid, k, a, wits, specs))

    accepted_t_leaves = []
    pops = 0
    while heap and pops < max_pops:
        lb_val, _, k, a, parent_wits, specs = heapq.heappop(heap)
        if lb_val >= best_ub:
            accepted_t_leaves.append((k, a, specs))
            continue
        if best_ub - lb_val <= target_gap or k >= 60:
            heapq.heappush(heap, (lb_val, 0, k, a, parent_wits, specs))
            break
        pops += 1
        for ca in (2 * a, 2 * a + 1):
            ck = k + 1
            _, ub0, z0 = get_ep(ca, ck)
            _, ub1, z1 = get_ep(ca + 1, ck)
            _, ubm, zm = get_ep(2 * ca + 1, ck + 1)
            for ubc, ak_c, zc in (
                (ub0, (ca, ck), z0),
                (ub1, (ca + 1, ck), z1),
                (ubm, (2 * ca + 1, ck + 1), zm),
            ):
                if ubc < best_ub:
                    best_ub, best_t_ak, best_z_md = ubc, ak_c, zc
            wits = sorted({z0, zm, z1} | set(parent_wits[:2]))
            clb, cspecs = lower_bound_t_leaf(ca, ck, wits)
            if clb < best_ub:
                uid += 1
                heapq.heappush(heap, (clb, uid, ck, ca, wits, cspecs))
            else:
                accepted_t_leaves.append((ck, ca, cspecs))

    all_t_leaves = accepted_t_leaves + [(it[2], it[3], it[5]) for it in heap]
    all_t_leaves.sort(key=lambda item: Fraction(item[1], 1 << item[0]))

    raw_lb = min(best_ub, heap[0][0]) if heap else best_ub
    # Build explicit upper-bound z-cover at witness best_t_ak
    ta, tk = best_t_ak
    _, ub_cert, z_best_cert, z_cover = maximize_z_dyadic(
        ta, tk, tol_shift=62, max_pops=8000, return_cover=True
    )

    # Set strict rational bounds l < raw_lb <= M <= ub_cert < h with tiny positive slack
    slack = Fraction(1, 1 << 64)
    l_strict = raw_lb - slack
    h_strict = ub_cert + slack

    t_leaf_dicts = []
    for k, a, specs in all_t_leaves:
        t_leaf_dicts.append(
            {
                "k": k,
                "a": a,
                "lines": [
                    {"zm": zm, "zd": zd, "tau": tau, "alpha": al, "beta": be}
                    for (zm, zd, tau, al, be) in specs
                ],
            }
        )

    z_leaf_dicts = [
        {"d": d, "m": m, "tail": Fraction(2, 3) * Fraction(1, 1 << d)}
        for (d, m) in z_cover
    ]

    return {
        "l": l_strict,
        "h": h_strict,
        "raw_lb": raw_lb,
        "raw_ub": ub_cert,
        "t_wit_a": ta,
        "t_wit_k": tk,
        "z_wit_m": z_best_cert[0],
        "z_wit_d": z_best_cert[1],
        "t_leaves": t_leaf_dicts,
        "z_leaves": z_leaf_dicts,
        "discovery_pops": pops,
    }


# ---------------------------------------------------------------------------
# 4. Pure-Fraction minimax certificate verifier
#    (separate upper dyadic evaluator; shared exact rational support-line builder)
# ---------------------------------------------------------------------------


def evaluate_A_dyadic_pair_q(t_a, t_k, z_m, z_d):
    """Pure-Fraction exact evaluation of A(t_a/2^{t_k}, z_m/2^{z_d}) (both finite sums)."""
    full_z = 1 << z_d
    if z_d == 0 or z_m == 0 or z_m == full_z:
        return Fraction(0)
    full_t = 1 << t_k
    c_acc = 0
    z_mask = full_z - 1
    half_z = 1 << (z_d - 1)
    for i in range(z_d):
        ym = (z_m << i) & z_mask
        if ym == 0:
            continue
        if ym <= half_z:
            ct_num = (full_t + t_a) * ym
        else:
            lhs = t_a << z_d
            rhs = ((ym << 1) - full_z) * full_t
            mn = lhs if lhs < rhs else rhs
            ct_num = (full_z - ym) * full_t - mn + t_a * ym
        c_acc += ct_num << (z_d - 1 - i)
    c_total = Fraction(c_acc, 1 << (t_k + 2 * z_d - 1))

    s_total = Fraction(0)
    if t_k > 0 and 0 < t_a < full_t:
        s_acc = 0
        t_mask = full_t - 1
        for i in range(t_k):
            um = (t_a << i) & t_mask
            if um == 0:
                continue
            lhs = um << z_d
            rhs = z_m << t_k
            mn = lhs if lhs < rhs else rhs
            s_acc += (mn - um * z_m) << (t_k - 1 - i)
        s_total = Fraction(s_acc, 1 << (2 * t_k + z_d - 1))
    return c_total - s_total


def verify_minimax_certificate(cert):
    """Verify l < M < h from an explicit dyadic partition certificate.

    Part A checks full [0, 1] t-coverage, strict Fraction types, and recomputes all
    supporting lines and linear-fractional minima via build_support_line_q and
    min_max_linear_fractional. Part B checks full [0, 1] z-coverage and evaluates
    dyadic endpoints via evaluate_A_dyadic_pair_q (separate from eval_A_3Q_scaled).
    """
    l_bound = cert["l"]
    h_bound = cert["h"]
    require_cert(
        isinstance(l_bound, Fraction) and isinstance(h_bound, Fraction),
        "bounds must be Fraction instances",
    )
    require_cert(Fraction(0) < l_bound < h_bound, "failed 0 < l < h")

    # Part A: Verify lower bound M > l via complete dyadic t-partition of [0, 1]
    t_leaves = cert["t_leaves"]
    require_cert(len(t_leaves) > 0, "empty t_leaves")
    cursor = Fraction(0)
    min_leaf_val = None
    for leaf in t_leaves:
        k = leaf["k"]
        a = leaf["a"]
        require_cert(isinstance(k, int) and k >= 0, "invalid t-leaf depth k")
        require_cert(isinstance(a, int) and 0 <= a < (1 << k), "t-leaf index out of [0, 2^k)")
        t0 = Fraction(a, 1 << k)
        t1 = Fraction(a + 1, 1 << k)
        require_cert(t0 == cursor, f"t-partition coverage gap or overlap at {cursor} vs {t0}")
        cursor = t1

        verified_lines = []
        for entry in leaf["lines"]:
            zm = entry["zm"]
            zd = entry["zd"]
            tau = entry["tau"]
            claimed_alpha = entry["alpha"]
            claimed_beta = entry["beta"]
            require_cert(
                isinstance(zd, int) and zd >= 0 and isinstance(zm, int) and 0 <= zm <= (1 << zd),
                "invalid dyadic z witness in t-leaf",
            )
            require_cert(
                isinstance(tau, Fraction)
                and isinstance(claimed_alpha, Fraction)
                and isinstance(claimed_beta, Fraction),
                "non-Fraction rational parameter in t-leaf supporting line",
            )
            require_cert(t0 <= tau <= t1, "reference tau outside t-leaf")
            # Recompute exact affine lower bound from elementary min(X,Y) <= X, Y + mandatory K-tail
            true_alpha, true_beta = build_support_line_q(a, k, zm, zd, tau, include_k_tail=True)
            require_cert(
                claimed_alpha == true_alpha and claimed_beta == true_beta,
                "corrupted or tail-omitted supporting line coefficients",
            )
            verified_lines.append((true_alpha, true_beta))

        leaf_min = min_max_linear_fractional(t0, t1, verified_lines)
        require_cert(leaf_min > l_bound, f"t-leaf [{t0}, {t1}] min {leaf_min} <= l {l_bound}")
        if min_leaf_val is None or leaf_min < min_leaf_val:
            min_leaf_val = leaf_min

    require_cert(cursor == Fraction(1), f"incomplete right boundary in t-partition: ended at {cursor}")

    # Part B: Verify upper bound M < h via complete dyadic z-partition at witness t_wit in [0, 1]
    t_a = cert["t_wit_a"]
    t_k = cert["t_wit_k"]
    require_cert(
        isinstance(t_k, int) and t_k >= 0 and isinstance(t_a, int) and 0 <= t_a <= (1 << t_k),
        "witness t_wit outside [0, 1] (wrap continuity requires 0 <= t <= 1)",
    )
    t_wit = Fraction(t_a, 1 << t_k)
    z_leaves = cert["z_leaves"]
    require_cert(len(z_leaves) > 0, "empty z_leaves")

    z_cursor = Fraction(0)
    z_eval_cache = {}

    def get_A_wit(m, d):
        while d > 0 and (m & 1) == 0:
            m >>= 1
            d -= 1
        if (m, d) not in z_eval_cache:
            z_eval_cache[(m, d)] = evaluate_A_dyadic_pair_q(t_a, t_k, m, d)
        return z_eval_cache[(m, d)]

    max_z_leaf_ub = Fraction(0)
    for zleaf in z_leaves:
        d = zleaf["d"]
        m = zleaf["m"]
        claimed_tail = zleaf["tail"]
        require_cert(isinstance(d, int) and d >= 1, "invalid z-leaf depth d")
        require_cert(isinstance(m, int) and 0 <= m < (1 << d), "z-leaf index out of [0, 2^d)")
        require_cert(
            isinstance(claimed_tail, Fraction),
            "non-Fraction tail parameter in z-leaf",
        )
        z0 = Fraction(m, 1 << d)
        z1 = Fraction(m + 1, 1 << d)
        require_cert(z0 == z_cursor, f"z-partition coverage gap or overlap at {z_cursor} vs {z0}")
        z_cursor = z1

        required_tail = Fraction(2, 3) * Fraction(1, 1 << d)
        require_cert(claimed_tail >= required_tail, "lost or undersized c_t tail term in z-leaf")

        a_left = get_A_wit(m, d)
        a_right = get_A_wit(m + 1, d)
        a_end_max = a_left if a_left >= a_right else a_right
        leaf_ub = Fraction(a_end_max, 1 + t_wit) + claimed_tail
        require_cert(leaf_ub < h_bound, f"z-leaf [{z0}, {z1}] ub {leaf_ub} >= h {h_bound}")
        if leaf_ub > max_z_leaf_ub:
            max_z_leaf_ub = leaf_ub

    require_cert(z_cursor == Fraction(1), f"incomplete right boundary in z-partition: ended at {z_cursor}")
    return min_leaf_val, max_z_leaf_ub


# ---------------------------------------------------------------------------
# 5. Reversed-quantifier duality gap & periodic rational saddle cascade
# ---------------------------------------------------------------------------


def certify_reversed_quantifiers():
    """Construct and independently verify l_rev <= max_z min_t H(t,z) <= h_rev."""
    k_t = 15
    t_cache = {}

    def get_t_scaled(a):
        if a not in t_cache:
            t_cache[a] = prep_dyadic_t_scaled(a, k_t)
        return t_cache[a]

    def ub_z_for_t(a, d, m):
        t_q, t_terms = get_t_scaled(a)
        a_l = eval_A_3Q_scaled(t_q, t_terms, m, d)
        a_r = eval_A_3Q_scaled(t_q, t_terms, m + 1, d)
        mx = a_l if a_l >= a_r else a_r
        tail = ((2 * (FULL_Q + t_q) << (2 * Q_BITS - d)) + 2) // 3
        return Fraction(mx + tail, (FULL_Q + t_q) << (2 * Q_BITS))

    coarse = list(range(0, (1 << k_t) + 1, 128))

    def best_t_for_z_box(d, m, hint=None):
        best_u = None
        best_a = 0
        cands = coarse
        if hint is not None:
            lo = max(0, hint - 256)
            hi = min(1 << k_t, hint + 256)
            cands = sorted(set(coarse) | set(range(lo, hi + 1, 16)))
        for a in cands:
            u = ub_z_for_t(a, d, m)
            if best_u is None or u < best_u:
                best_u, best_a = u, a
        for step in (16, 4, 1):
            lo = max(0, best_a - 4 * step)
            hi = min(1 << k_t, best_a + 4 * step)
            for a in range(lo, hi + 1, step):
                u = ub_z_for_t(a, d, m)
                if u < best_u:
                    best_u, best_a = u, a
        return best_u, best_a

    # Upper bound on max_z min_t H(t, z) via dyadic z-cover with per-leaf t-witness
    heap = []
    uid = 0
    for m in range(8):
        u, a = best_t_for_z_box(3, m)
        uid += 1
        heapq.heappush(heap, (-u, uid, 3, m, a))

    threshold = Fraction(331452, 1000000)
    pruned = []
    pops = 0
    while heap and pops < 400:
        neg_u, _, d, m, a = heapq.heappop(heap)
        if -neg_u <= threshold or d >= 44:
            heapq.heappush(heap, (neg_u, 0, d, m, a))
            if -neg_u <= threshold:
                break
            break
        pops += 1
        for cm in (2 * m, 2 * m + 1):
            cu, ca = best_t_for_z_box(d + 1, cm, a)
            if cu <= threshold:
                pruned.append((d + 1, cm, ca))
            else:
                uid += 1
                heapq.heappush(heap, (-cu, uid, d + 1, cm, ca))

    z_cover = pruned + [(it[2], it[3], it[4]) for it in heap]
    z_cover.sort(key=lambda item: Fraction(item[1], 1 << item[0]))

    # Independently verify z-cover in pure Fraction arithmetic
    z_cur = Fraction(0)
    verified_ub_rev = Fraction(0)
    for d, m, a in z_cover:
        z0 = Fraction(m, 1 << d)
        z1 = Fraction(m + 1, 1 << d)
        require(z0 == z_cur, "reversed-quantifier z-cover gap")
        z_cur = z1
        t_wit = Fraction(a, 1 << k_t)
        a_l = evaluate_A_dyadic_pair_q(a, k_t, m, d)
        a_r = evaluate_A_dyadic_pair_q(a, k_t, m + 1, d)
        leaf_ub = Fraction(a_l if a_l >= a_r else a_r, 1 + t_wit) + Fraction(2, 3) * Fraction(1, 1 << d)
        if leaf_ub > verified_ub_rev:
            verified_ub_rev = leaf_ub
    require(z_cur == Fraction(1), "reversed-quantifier z-cover incomplete right boundary")

    # Lower bound on max_z min_t H(t, z) at explicit witness z_rev = 575780 / 2^20 = floor(123 * 2^20 / 224) / 2^20
    z_rev_d = 20
    z_rev_m = (123 << z_rev_d) // 224
    t_heap = []
    for a in range(16):
        lb_v, specs = lower_bound_t_leaf(a, 4, [(z_rev_m, z_rev_d)])
        heapq.heappush(t_heap, (lb_v, a, 4, specs))
    for _ in range(120):
        lb_v, a, k, specs = heapq.heappop(t_heap)
        if k >= 26:
            heapq.heappush(t_heap, (lb_v, a, k, specs))
            break
        for ca in (2 * a, 2 * a + 1):
            clb, cspecs = lower_bound_t_leaf(ca, k + 1, [(z_rev_m, z_rev_d)])
            heapq.heappush(t_heap, (clb, ca, k + 1, cspecs))
    t_part = sorted(t_heap, key=lambda it: Fraction(it[1], 1 << it[2]))
    t_cur = Fraction(0)
    verified_lb_rev = None
    for lb_v, a, k, specs in t_part:
        t0 = Fraction(a, 1 << k)
        t1 = Fraction(a + 1, 1 << k)
        require(t0 == t_cur, "reversed-quantifier t-partition gap")
        t_cur = t1
        lines = [build_support_line_q(a, k, zm, zd, tau, True) for (zm, zd, tau, _, _) in specs]
        v = min_max_linear_fractional(t0, t1, lines)
        if verified_lb_rev is None or v < verified_lb_rev:
            verified_lb_rev = v
    require(t_cur == Fraction(1), "reversed-quantifier t-partition incomplete")

    return verified_lb_rev, verified_ub_rev, len(t_part), len(z_cover), (z_rev_m, z_rev_d)


def prep_sorted_periodic_t(pref_bits, per_bits):
    p0 = len(pref_bits)
    per = len(per_bits)
    m_per = (1 << per) - 1
    d_t = (1 << p0) * m_per
    num_t = (int(pref_bits, 2) if p0 > 0 else 0) * m_per + int(per_bits, 2)
    t = Fraction(num_t, d_t)
    pts = []
    cur = num_t
    for r in range(p0):
        w_num = (1 << (p0 - r)) * m_per
        pts.append((cur, w_num))
        cur = (cur * 2) % d_t
    for j in range(per):
        w_num = 1 << (per - j)
        pts.append((cur, w_num))
        cur = (cur * 2) % d_t
    pts.sort(key=lambda pair: pair[0])
    u_keys = [p[0] for p in pts]
    pref_wu = [0]
    for u_num, w_num in pts:
        pref_wu.append(pref_wu[-1] + w_num * u_num)
    suff_w1mu = [0] * (len(pts) + 1)
    for idx in range(len(pts) - 1, -1, -1):
        u_num, w_num = pts[idx]
        suff_w1mu[idx] = suff_w1mu[idx + 1] + w_num * (d_t - u_num)
    return t, num_t, d_t, u_keys, pref_wu, suff_w1mu


def eval_S_sorted_periodic(tdata, z):
    _, _, d_t, u_keys, pref_wu, suff_w1mu = tdata
    zd = z * d_t
    zf = zd.__floor__()
    thresh = zf - 1 if zd == zf else zf
    idx = bisect.bisect_right(u_keys, thresh)
    return Fraction((1 - z) * pref_wu[idx] + z * suff_w1mu[idx], d_t * d_t)


def eval_C_rational_t_dyadic_z(num_t, d_t, m, d):
    if m == 0 or m == (1 << d):
        return Fraction(0)
    mask = (1 << d) - 1
    half = 1 << (d - 1)
    full = 1 << d
    acc = 0
    for i in range(d):
        ym = (m << i) & mask
        if ym == 0:
            continue
        if ym <= half:
            ct_scaled = (d_t + num_t) * ym
        else:
            lhs = num_t << d
            rhs = ((ym << 1) - full) * d_t
            mn_scaled = lhs if lhs < rhs else rhs
            ct_scaled = (full - ym) * d_t - mn_scaled + num_t * ym
        acc += ct_scaled << (d - 1 - i)
    return Fraction(acc, d_t << (2 * d - 1))


def enclose_Psi_periodic_t(pref_bits, per_bits, probe_z_list, tol=Fraction(1, 10 ** 28), strict_cap=None):
    tdata = prep_sorted_periodic_t(pref_bits, per_bits)
    t, num_t, d_t = tdata[0], tdata[1], tdata[2]
    best_lb_a = Fraction(0)
    for zp in probe_z_list:
        ap = C_series_q(t, zp) - eval_S_sorted_periodic(tdata, zp)
        if ap > best_lb_a:
            best_lb_a = ap

    cache_a = {}

    def eval_a_dyad(m, d):
        while d > 0 and (m & 1) == 0:
            m >>= 1
            d -= 1
        if (m, d) not in cache_a:
            z = Fraction(m, 1 << d)
            val = eval_C_rational_t_dyadic_z(num_t, d_t, m, d) - eval_S_sorted_periodic(tdata, z)
            cache_a[(m, d)] = val
        return cache_a[(m, d)]

    cap_a = strict_cap * (1 + t) if strict_cap is not None else None
    tol_a = tol * (1 + t)
    heap = []
    uid = 0
    for mm in (0, 1):
        a_l = eval_a_dyad(mm, 1)
        a_r = eval_a_dyad(mm + 1, 1)
        if a_l > best_lb_a:
            best_lb_a = a_l
        if a_r > best_lb_a:
            best_lb_a = a_r
        ub = (a_l if a_l >= a_r else a_r) + Fraction(1 + t, 3)
        uid += 1
        heapq.heappush(heap, (-ub, uid, 1, mm, a_l, a_r))

    pops = 0
    max_seen_ub = Fraction(0)
    while heap and pops < 6000:
        neg_ub, _, d, mm, a_l, a_r = heapq.heappop(heap)
        ub = -neg_ub
        if cap_a is not None and ub < cap_a:
            if ub > max_seen_ub:
                max_seen_ub = ub
            break
        if cap_a is None and ub - best_lb_a <= tol_a:
            heapq.heappush(heap, (neg_ub, 0, d, mm, a_l, a_r))
            break
        pops += 1
        a_m = eval_a_dyad(2 * mm + 1, d + 1)
        if a_m > best_lb_a:
            best_lb_a = a_m
        tail = Fraction(2 * (1 + t), 3 * (1 << (d + 1)))
        for cm, c_l, c_r in ((2 * mm, a_l, a_m), (2 * mm + 1, a_m, a_r)):
            cub = (c_l if c_l >= c_r else c_r) + tail
            if cap_a is not None:
                if cub >= cap_a:
                    uid += 1
                    heapq.heappush(heap, (-cub, uid, d + 1, cm, c_l, c_r))
                elif cub > max_seen_ub:
                    max_seen_ub = cub
            else:
                if cub > best_lb_a:
                    uid += 1
                    heapq.heappush(heap, (-cub, uid, d + 1, cm, c_l, c_r))
                elif cub > max_seen_ub:
                    max_seen_ub = cub

    ub_final = max((-heap[0][0] if heap else max_seen_ub), best_lb_a)
    return t, Fraction(best_lb_a, 1 + t), Fraction(ub_final, 1 + t), pops


def verify_exact_level_zero_psi_one_third():
    """Verify Psi(1/3) = 1/3 exactly via the closed 15-line doubling invariant."""
    t0 = Fraction(1, 3)
    require(H_profile_q(t0, Fraction(2, 7)) == Fraction(1, 3), "H(1/3, 2/7) != 1/3")
    require(H_profile_q(t0, Fraction(4, 7)) == Fraction(1, 3), "H(1/3, 4/7) != 1/3")

    # Candidate upper-bound lines s*z + b >= 9*C(1/3, z) on each closed third [j/3, (j+1)/3]
    lines_by_third = {
        0: [(-2, 8), (10, 4), (10, 6), (16, 4), (22, 2), (34, 6)],
        1: [(-14, 16), (-8, 12), (-2, 8), (10, 4)],
        2: [(-26, 32), (-20, 24), (-14, 16), (-8, 12), (-2, 8)],
    }
    initial_lines = [(10, 4), (-2, 8), (-8, 12)]
    for j, init_sb in enumerate(initial_lines):
        require(init_sb in lines_by_third[j], f"missing initial line {init_sb} on third {j}")
        s0, b0 = init_sb
        for z_pt in (Fraction(j, 3), Fraction(2 * j + 1, 6), Fraction(j + 1, 3)):
            require(
                4 + 9 * S_series_q(t0, z_pt) == s0 * z_pt + b0,
                f"4 + 9*S(1/3, z) mismatch on third {j} at z={z_pt}",
            )

    # Check doubling closure across all 15 * 2 = 30 sixth-subintervals [h/6, (h+1)/6]
    total_lines = sum(len(v) for v in lines_by_third.values())
    transition_checks = 0
    for j in range(3):
        for s, b in lines_by_third[j]:
            for h in (2 * j, 2 * j + 1):
                if h < 3:
                    r_h, g_h = 12, 0
                elif h == 3:
                    r_h, g_h = -24, 18
                else:
                    r_h, g_h = -6, 6
                for z_pt in (Fraction(h, 6), Fraction(2 * h + 1, 12), Fraction(h + 1, 6)):
                    c_val = Fraction(0) if z_pt == 1 else 9 * c_kernel_q(t0, z_pt)
                    require(c_val == r_h * z_pt + g_h, f"9*c_(1/3) affine piece mismatch on sixth {h}")
                sp = s - r_h
                bp = 2 * (b - g_h) + (h // 3) * sp
                target_third = h % 3
                in_collection = (sp, bp) in lines_by_third[target_third]
                w_lo = Fraction(target_third, 3)
                w_hi = Fraction(target_third + 1, 3)
                dominates_takagi = (sp * w_lo + bp >= 8) and (sp * w_hi + bp >= 8)
                require(
                    in_collection or dominates_takagi,
                    f"15-line doubling closure failed at third={j}, line={(s, b)}, sixth={h}",
                )
                transition_checks += 1
    require(total_lines == 15 and transition_checks == 30, "unexpected Level-0 line/transition count")
    return total_lines, transition_checks


def eval_D_n_level4_exact(tdata4, z4, z_orb4, n):
    """Exact evaluation of D_n = 2^n * (A(t^(4), z^(4) + 2^-n) - A(t^(4), z^(4))).

    Since 2^n * (z^(4) + 2^-n) = 2^n * z^(4) + 1, all C terms with i >= n coincide
    identically; all n moving C terms (0 <= i < n) are summed in exact integer arithmetic.
    """
    t4 = tdata4[0]
    num_t = t4.numerator
    den_t = t4.denominator
    den_z = (1 << 62) - 1
    y_nums = [int(y * den_z) for y in z_orb4]
    require(all(Fraction(yn, den_z) == y for yn, y in zip(y_nums, z_orb4)), "z^(4) denominator mismatch")
    acc = 0
    for i in range(n):
        k = n - i
        yn = y_nums[i % 62]
        full = den_z << k
        half = den_z << (k - 1)
        yn_k = yn << k
        if yn_k <= half:
            c0 = (den_t + num_t) * yn_k
        else:
            pos_dt = ((yn_k << 1) - full) * den_t
            t_full = num_t * full
            mn = t_full if t_full < pos_dt else pos_dt
            c0 = (full - yn_k) * den_t - mn + num_t * yn_k
        yn_p = yn_k + den_z
        if yn_p >= full:
            yn_p -= full
        if yn_p <= half:
            c1 = (den_t + num_t) * yn_p
        else:
            pos_dt = ((yn_p << 1) - full) * den_t
            t_full = num_t * full
            mn = t_full if t_full < pos_dt else pos_dt
            c1 = (full - yn_p) * den_t - mn + num_t * yn_p
        acc += c1 - c0
    c_scaled = Fraction(acc, den_t * den_z)
    s_scaled = (1 << n) * (
        eval_S_sorted_periodic(tdata4, z4 + Fraction(1, 1 << n))
        - eval_S_sorted_periodic(tdata4, z4)
    )
    return c_scaled - s_scaled


# ---------------------------------------------------------------------------
# 6. Literal binary Champernowne finite-cutoff checks
# ---------------------------------------------------------------------------


def build_binary_champernowne_bits(max_width):
    chunks = []
    for s in range(1, max_width + 2):
        for n in range(1 << (s - 1), 1 << s):
            chunks.append(bin(n)[2:])
            if s == max_width + 1 and len(chunks) >= (1 << max_width) + 4:
                break
    return "".join(chunks)


def exact_discrepancies_from_bits(bit_str, n_shifts, window=30):
    """Exact rational enclosure of N*D_N^* and N*D_N from W-bit shift windows."""
    # Each true shift u_j lies in [v_j, v_j + 2^{-W}) with v_j = int(bits[j:j+W], 2) / 2^W
    denom = 1 << window
    ints = sorted(int(bit_str[j : j + window], 2) for j in range(n_shifts))
    # Lower and upper bounds on sup_z H_N(z) and inf_z H_N(z):
    # u_j in [ints[j]/2^W, (ints[j]+1)/2^W)
    max_pos_ub = Fraction(0)
    max_pos_lb = Fraction(0)
    min_neg_lb = Fraction(0)
    min_neg_ub = Fraction(0)
    for idx, val in enumerate(ints):
        # Just after u_(idx) <= (val + 1)/2^W, count is >= idx + 1:
        pos_lb = Fraction(idx + 1) - Fraction(n_shifts * (val + 1), denom)
        pos_ub = Fraction(idx + 1) - Fraction(n_shifts * val, denom)
        if pos_lb > max_pos_lb:
            max_pos_lb = pos_lb
        if pos_ub > max_pos_ub:
            max_pos_ub = pos_ub
        # Just before u_(idx) >= val / 2^W, count is <= idx:
        neg_ub = Fraction(idx) - Fraction(n_shifts * val, denom)
        neg_lb = Fraction(idx) - Fraction(n_shifts * (val + 1), denom)
        if neg_ub < min_neg_ub:
            min_neg_ub = neg_ub
        if neg_lb < min_neg_lb:
            min_neg_lb = neg_lb
    star_lb = max_pos_lb if max_pos_lb >= -min_neg_ub else -min_neg_ub
    star_ub = max_pos_ub if max_pos_ub >= -min_neg_lb else -min_neg_lb
    ext_lb = max_pos_lb - min_neg_ub
    ext_ub = max_pos_ub - min_neg_lb
    return star_lb, star_ub, ext_lb, ext_ub, ints


# ---------------------------------------------------------------------------
# 7. Full verification suite
# ---------------------------------------------------------------------------


def run_all_checks():
    lines = []
    source_path = pathlib.Path(__file__).resolve()

    # CHECK 01: AST self-audit
    node_count, byte_len, src_sha = audit_own_ast(source_path)
    lines.append(f"[CHECK 01] AST_SELF_AUDIT: PASS (nodes={node_count}, bytes={byte_len})")

    # CHECK 02: GF-639 profile identity A(t, z) = -F(t, z) and boundary/time normalization
    t_grid = [
        Fraction(0),
        Fraction(1, 8),
        Fraction(1, 4),
        Fraction(10, 31),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(7, 8),
        Fraction(1),
    ]
    z_grid = [
        Fraction(0),
        Fraction(1, 8),
        Fraction(2, 7),
        Fraction(1, 3),
        Fraction(11, 28),
        Fraction(1, 2),
        Fraction(4, 7),
        Fraction(3, 4),
        Fraction(7, 8),
        Fraction(1),
    ]
    pair_checks = 0
    for t in t_grid:
        require(A_series_q(t, Fraction(0)) == 0, "A(t, 0) != 0")
        require(A_series_q(t, Fraction(1)) == 0, "A(t, 1) != 0")
        h_half = H_profile_q(t, Fraction(1, 2))
        expected_half = Fraction(1, 2) - Fraction(takagi_q(t), 2 * (1 + t))
        require(h_half == expected_half, "H(t, 1/2) closed form mismatch")
        if t == Fraction(1, 3):
            require(h_half == Fraction(1, 4), "H(1/3, 1/2) != 1/4")
        else:
            require(h_half > Fraction(1, 4), "H(t, 1/2) <= 1/4 away from t=1/3")
        for z in z_grid:
            a_val = A_series_q(t, z)
            f_val = F_gf639_q(t, z)
            require(a_val == -f_val, f"A(t,z) != -F(t,z) at {(t, z)}")
            require(a_val >= 0, f"A(t,z) < 0 at {(t, z)}")
            pair_checks += 1
    for z in z_grid:
        tz = takagi_q(z)
        require(A_series_q(Fraction(0), z) == tz, "A(0, z) != T(z)")
        require(A_series_q(Fraction(1), z) == 2 * tz, "A(1, z) != 2*T(z)")
        require(H_profile_q(Fraction(0), z) == H_profile_q(Fraction(1), z), "H(0, z) != H(1, z)")
    require(H_profile_q(Fraction(0), Fraction(1, 3)) == Fraction(2, 3), "H(0, 1/3) != 2/3")
    require(H_profile_q(Fraction(1), Fraction(1, 3)) == Fraction(2, 3), "H(1, 1/3) != 2/3")
    lines.append(
        f"[CHECK 02] GF639_IDENTITY_AND_NORMALIZATION: PASS "
        f"(pairs={pair_checks}, H(0,1/3)=H(1,1/3)=2/3, min_t H(t,1/2)=H(1/3,1/2)=1/4)"
    )

    # CHECK 03: Old pointwise sign counterexample & Lyapunov whole-sum sign proof
    b_counter = B_kernel_q(Fraction(1, 2), Fraction(3, 4))
    require(b_counter == Fraction(1, 8), "B(1/2, 3/4) != 1/8")
    term0_neg = c_kernel_q(Fraction(3, 4), Fraction(7, 8)) - K_kernel_q(Fraction(3, 4), Fraction(7, 8))
    require(term0_neg == Fraction(-1, 16), "i=0 summand at (3/4, 7/8) != -1/16")
    whole_sum_pos = A_series_q(Fraction(3, 4), Fraction(7, 8))
    require(whole_sum_pos == Fraction(9, 32), "whole sum A(3/4, 7/8) != 9/32")
    # Check quadratic Lyapunov inequality c_t(y) + g({2y})/2 - g(y) >= y*(1-2y)_+ >= 0
    lyap_checks = 0
    for t in t_grid:
        for num_y in range(0, 33):
            y = Fraction(num_y, 32)
            gy = 2 * y * (1 - y)
            y2 = fract_q(2 * y)
            gy2 = 2 * y2 * (1 - y2)
            lhs = c_kernel_q(t, y) + Fraction(gy2, 2) - gy
            rhs = y * (1 - 2 * y) if 2 * y <= 1 else Fraction(0)
            require(lhs >= rhs >= 0, "Lyapunov step inequality failed")
            lyap_checks += 1
    lines.append(
        f"[CHECK 03] SIGN_COUNTEREXAMPLE_AND_LYAPUNOV: PASS "
        f"(B(1/2,3/4)=1/8, a_0(3/4,7/8)=-1/16, A(3/4,7/8)=9/32, lyapunov_pts={lyap_checks})"
    )

    # CHECK 04: Genuine integer cutoffs & uniform finite-N residual bounds (two-sided intervals)
    bits = build_binary_champernowne_bits(9)
    cutoff_checks = 0
    max_point_ratio = Fraction(0)
    max_star_ratio = Fraction(0)
    max_ext_ratio = Fraction(0)
    for r in (5, 6, 7, 8, 9):
        l_width = 1 << (r - 1)
        t_prev = (r - 2) * l_width + 1
        point_bound = Fraction(r * r + 3 * r)
        ext_bound = Fraction(2 * r * r + 6 * r)
        for t_target in (Fraction(0), Fraction(10, 31), Fraction(1, 3), Fraction(1, 2), Fraction(1)):
            a_cut = min((l_width * t_target).__floor__(), l_width - 1)
            t_n = Fraction(a_cut, l_width)
            psi_lb, psi_ub, _ = maximize_z_dyadic(a_cut, r - 1, tol_shift=44)
            model_lo = l_width * (1 + t_n) * psi_lb
            model_hi = l_width * (1 + t_n) * psi_ub
            for f_rem in (0, r - 1):
                n_cut = t_prev + r * a_cut + f_rem
                star_lb, star_ub, ext_lb, ext_ub, win_ints = exact_discrepancies_from_bits(
                    bits, n_cut, window=28
                )
                # Pointwise Lemma 1 check at z in {1/4, 1/2, 3/4} (exact 2-bit prefix test, no ties)
                for z_test, thresh in ((Fraction(1, 4), 1 << 26), (Fraction(1, 2), 1 << 27), (Fraction(3, 4), 3 << 26)):
                    c_count = bisect.bisect_left(win_ints, thresh)
                    h_n_z = Fraction(c_count) - n_cut * z_test
                    err_pt = abs(h_n_z + l_width * A_series_q(t_n, z_test))
                    require(err_pt < point_bound, f"Lemma 1 bound violated at N={n_cut}")
                    ratio = Fraction(err_pt, point_bound)
                    if ratio > max_point_ratio:
                        max_point_ratio = ratio
                # Two-sided interval checks against r^2+3r (star) and 2r^2+6r (extreme)
                err_star = max(star_ub - model_lo, model_hi - star_lb)
                require(err_star < point_bound, f"Star discrepancy bound violated at N={n_cut}")
                sr = Fraction(err_star, point_bound)
                if sr > max_star_ratio:
                    max_star_ratio = sr
                err_ext = max(ext_ub - model_lo, model_hi - ext_lb)
                require(err_ext < ext_bound, f"Extreme discrepancy bound violated at N={n_cut}")
                er = Fraction(err_ext, ext_bound)
                if er > max_ext_ratio:
                    max_ext_ratio = er
                cutoff_checks += 1
    lines.append(
        f"[CHECK 04] FINITE_CUTOFFS_AND_RESIDUALS: PASS "
        f"(cutoffs={cutoff_checks}, max_pt_err/bound={format_decimal_ceil(max_point_ratio, 4)}, "
        f"max_star_err/bound={format_decimal_ceil(max_star_ratio, 4)}, "
        f"max_ext_err/bound={format_decimal_ceil(max_ext_ratio, 4)})"
    )

    # CHECK 05: Continuity at fractional-part wraps & discontinuity negative control
    eps_wrap = Fraction(1, 1 << 70)
    wrap_checks = 0
    for n_sum in (1, 3, 6):
        lip_t = Fraction(n_sum + 2) - Fraction(1, 1 << (n_sum - 1))
        lip_z = Fraction(3 * n_sum + 2) - Fraction(1, 1 << (n_sum - 1))
        for m_wrap in (1, 2, 3, 5, 7):
            pt = Fraction(m_wrap, 8)
            for t in (Fraction(0), Fraction(1, 3), Fraction(10, 31), Fraction(1)):
                v0 = A_partial_q(n_sum, t, pt)
                vm = A_partial_q(n_sum, t, pt - eps_wrap)
                vp = A_partial_q(n_sum, t, pt + eps_wrap)
                require(abs(vp - v0) <= lip_z * eps_wrap, "z-wrap continuity failed (+)")
                require(abs(v0 - vm) <= lip_z * eps_wrap, "z-wrap continuity failed (-)")
                wrap_checks += 1
            for z in (Fraction(1, 4), Fraction(2, 7), Fraction(4, 7)):
                v0 = A_partial_q(n_sum, pt, z)
                vm = A_partial_q(n_sum, pt - eps_wrap, z)
                vp = A_partial_q(n_sum, pt + eps_wrap, z)
                require(abs(vp - v0) <= lip_t * eps_wrap, "t-wrap continuity failed (+)")
                require(abs(v0 - vm) <= lip_t * eps_wrap, "t-wrap continuity failed (-)")
                wrap_checks += 1
    # Negative control: out-of-domain t_bad = 5/4 > 1 breaks c_t(1^-) = 0 = c_t(0), creating jump 1/8 at z=1/2
    t_bad = Fraction(5, 4)
    jump_at_half = abs(
        A_partial_q(2, t_bad, Fraction(1, 2) - eps_wrap)
        - A_partial_q(2, t_bad, Fraction(1, 2) + eps_wrap)
    )
    require(jump_at_half > Fraction(1, 9), "expected wrap discontinuity for out-of-domain t=5/4 not detected")
    lines.append(
        f"[CHECK 05] WRAP_CONTINUITY_AND_JUMP_CONTROL: PASS "
        f"(wrap_checks={wrap_checks}, out_of_domain_jump={format_decimal_floor(jump_at_half, 6)})"
    )

    # CHECK 06: Exact truncation/tail bounds & sharp partial-sum Lipschitz constants
    tail_checks = 0
    for n_sum in (0, 1, 2, 4, 8):
        # Exact attainment of H - H_n = (2/3)*2^{-n} at t in {0, 1}, z = 1 / (3 * 2^n)
        z_att = Fraction(1, 3 * (1 << n_sum))
        for t_att in (Fraction(0), Fraction(1)):
            diff_h = H_profile_q(t_att, z_att) - Fraction(A_partial_q(n_sum, t_att, z_att), 1 + t_att)
            require(diff_h == Fraction(2, 3) * Fraction(1, 1 << n_sum), "upper H-tail bound not attained")
        for t in t_grid:
            for z in z_grid:
                rem = A_series_q(t, z) - A_partial_q(n_sum, t, z)
                lb_rem = -Fraction(2, 1 << n_sum) * z * (1 - z)
                ub_rem = Fraction(2, 3) * (1 + t) * Fraction(1, 1 << n_sum)
                require(lb_rem <= rem <= ub_rem, f"tail enclosure failed at n={n_sum}")
                tail_checks += 1

    # Sharpness of Lip_t(A_n) = n + 2 - 2^{1-n} and steep z-slope > 2n
    for n_sum in (1, 2, 3, 4, 5):
        lip_t_sharp = Fraction(n_sum + 2) - Fraction(1, 1 << (n_sum - 1))
        z_near1 = 1 - Fraction(1, 1 << (2 * n_sum + 24))
        t_hi = Fraction(1)
        t_lo = 1 - Fraction(1, 1 << (3 * n_sum + 30))
        obs_slope_t = Fraction(
            A_partial_q(n_sum, t_hi, z_near1) - A_partial_q(n_sum, t_lo, z_near1),
            t_hi - t_lo,
        )
        require(obs_slope_t <= lip_t_sharp, "Lip_t bound exceeded")
        require(lip_t_sharp - obs_slope_t < Fraction(1, 1 << 20), "Lip_t bound not sharp")

        lip_z_orbit = Fraction(2 * n_sum) + Fraction(n_sum, 1 << (n_sum - 1)) + Fraction(2) - Fraction(1, 1 << (n_sum - 1))
        t_steep = 1 - Fraction(1, 1 << (n_sum - 1)) + Fraction(1, 1 << (n_sum + 24))
        if t_steep > 1:
            t_steep = Fraction(1, 1 << 24)
        # Verify at n=1 that slope in z exceeds 2.999999 (refuting naive slope-2 bound!)
        if n_sum == 1:
            t_tiny = Fraction(1, 1 << 26)
            z_a = Fraction(1, 2)
            z_b = Fraction(1, 2) + Fraction(1, 1 << 28)
            obs_slope_z1 = Fraction(
                abs(A_partial_q(1, t_tiny, z_b) - A_partial_q(1, t_tiny, z_a)),
                z_b - z_a,
            )
            require(obs_slope_z1 > Fraction(2999999, 1000000) and obs_slope_z1 <= lip_z_orbit, "n=1 steep z-slope check failed")
    lines.append(
        f"[CHECK 06] TAIL_AND_LIPSCHITZ_SHARPNESS: PASS "
        f"(tail_checks={tail_checks}, exact_H_tail=(2/3)*2^-n, Lip_t=n+2-2^(1-n), steep_z_slope>2.999999)"
    )

    # CHECK 07: Blind discovery & verification of tight rational enclosure l < M < h < 1/3
    cert = discover_minimax_certificate(target_gap=Fraction(1, 10 ** 16), max_pops=600)
    v_min_leaf, v_max_z_ub = verify_minimax_certificate(cert)
    l_bound = cert["l"]
    h_bound = cert["h"]
    gap_bound = h_bound - l_bound
    margin_below_third = Fraction(1, 3) - h_bound
    require(l_bound < v_min_leaf <= v_max_z_ub < h_bound, "verified certificate extrema out of order")
    require(h_bound < Fraction(1, 3), "failed to prove M < 1/3 strictly")
    require(
        gap_bound < Fraction(859, 10 ** 19) and gap_bound < Fraction(1, 10 ** 16),
        "enclosure width exceeded 8.59e-17",
    )
    require(
        (l_bound.numerator * (10 ** 16)) // l_bound.denominator == 3314557452181703
        and (h_bound.numerator * (10 ** 16)) // h_bound.denominator == 3314557452181704,
        "unexpected 16-place decimal floor digits for (l, h)",
    )
    lines.append(
        f"[CHECK 07] MINIMAX_ENCLOSURE_CERTIFIED: PASS "
        f"(t_leaves={len(cert['t_leaves'])}, z_leaves={len(cert['z_leaves'])}, width<8.59e-17=True, M<1/3=True)"
    )
    lines.append(f"  L_EXACT = {l_bound.numerator}/{l_bound.denominator}")
    lines.append(f"  H_EXACT = {h_bound.numerator}/{h_bound.denominator}")
    lines.append(f"  L_DEC20 = {format_decimal_floor(l_bound, 20)}")
    lines.append(f"  H_DEC20 = {format_decimal_ceil(h_bound, 20)}")
    lines.append(f"  MARGIN_BELOW_1_3_DEC12 = {format_decimal_floor(margin_below_third, 12)}")

    # CHECK 08: Reversed-quantifier strict minimax duality gap
    lb_rev, ub_rev, rev_t_leaves, rev_z_leaves, rev_wit_z = certify_reversed_quantifiers()
    duality_gap_lb = l_bound - ub_rev
    require(rev_wit_z == (575780, 20), "unexpected reversed-quantifier z witness")
    require(rev_t_leaves == 85 and rev_z_leaves == 50, "unexpected reversed-quantifier leaf counts")
    require(
        lb_rev == Fraction(1010902532380423781, 3050426411402919936)
        and ub_rev == Fraction(5517349, 16646016),
        "unexpected reversed-quantifier rational bounds (l', h')",
    )
    require(lb_rev <= ub_rev < l_bound < h_bound, "failed to prove strict minimax duality gap M_rev < M")
    require(duality_gap_lb > Fraction(41234, 10 ** 10), "duality gap l - h' did not exceed 4.1234e-6")
    lines.append(
        f"[CHECK 08] REVERSED_QUANTIFIER_DUALITY_GAP: PASS "
        f"(z_wit=575780/2^20, t_leaves={rev_t_leaves}, z_leaves={rev_z_leaves}, "
        f"M_rev_in=[{format_decimal_floor(lb_rev, 9)}, {format_decimal_ceil(ub_rev, 9)}], "
        f"min_gap={format_decimal_floor(duality_gap_lb, 10)})"
    )

    # CHECK 09: Deliberate corrupt-certificate rejections (10 distinct negative controls + 2 type guards)
    corruptions = []

    c1 = copy.deepcopy(cert)
    del c1["t_leaves"][len(c1["t_leaves"]) // 2]
    corruptions.append(("t_interior_gap", c1, "t-partition coverage gap or overlap"))

    c2 = copy.deepcopy(cert)
    del c2["t_leaves"][0]
    corruptions.append(("t_left_boundary_gap", c2, "t-partition coverage gap or overlap"))

    c3 = copy.deepcopy(cert)
    del c3["t_leaves"][-1]
    corruptions.append(("t_right_boundary_gap", c3, "incomplete right boundary in t-partition"))

    c4 = copy.deepcopy(cert)
    c4["t_leaves"].insert(1, copy.deepcopy(c4["t_leaves"][0]))
    corruptions.append(("t_overlap_duplicate", c4, "t-partition coverage gap or overlap"))

    c5 = copy.deepcopy(cert)
    del c5["z_leaves"][len(c5["z_leaves"]) // 2]
    corruptions.append(("z_interior_gap", c5, "z-partition coverage gap or overlap"))

    c6 = copy.deepcopy(cert)
    mid_leaf = c6["t_leaves"][len(c6["t_leaves"]) // 2]
    e0 = mid_leaf["lines"][0]
    no_tail_al, no_tail_be = build_support_line_q(
        mid_leaf["a"], mid_leaf["k"], e0["zm"], e0["zd"], e0["tau"], include_k_tail=False
    )
    e0["alpha"] = no_tail_al
    e0["beta"] = no_tail_be
    corruptions.append(("lost_K_tail_lower", c6, "corrupted or tail-omitted supporting line coefficients"))

    c7 = copy.deepcopy(cert)
    c7["z_leaves"][0]["tail"] = Fraction(0)
    corruptions.append(("lost_c_tail_upper", c7, "lost or undersized c_t tail term in z-leaf"))

    c8 = copy.deepcopy(cert)
    c8["t_leaves"][0]["lines"][0]["alpha"] += Fraction(1, 1 << 60)
    corruptions.append(("inflated_support_intercept", c8, "corrupted or tail-omitted supporting line coefficients"))

    c9 = copy.deepcopy(cert)
    # Substitute [l', h'] for [l, h] so 0 < l' < h' and all t-leaves pass (min_leaf > l > h' > l'),
    # forcing rejection specifically inside Part B's upper-cover leaf comparison leaf_ub < h.
    c9["l"] = lb_rev
    c9["h"] = ub_rev
    corruptions.append(("reversed_quantifier_bound_substitution", c9, "] ub "))

    c10 = copy.deepcopy(cert)
    c10["t_wit_a"] = 5
    c10["t_wit_k"] = 2  # t_wit = 5/4 > 1 (out of domain, breaks wrap continuity)
    corruptions.append(("out_of_domain_witness", c10, "witness t_wit outside [0, 1]"))

    rejected_names = []
    for name, bad_cert, expected_msg in corruptions:
        rejected_msg = None
        try:
            verify_minimax_certificate(bad_cert)
        except CertificateError as exc:
            rejected_msg = str(exc)
        require(rejected_msg is not None, f"corrupt certificate '{name}' was NOT rejected")
        require(
            expected_msg in rejected_msg,
            f"corrupt certificate '{name}' rejected with unexpected reason '{rejected_msg}'",
        )
        rejected_names.append(name)

    type_corruptions = []
    ct1 = copy.deepcopy(cert)
    ct1["t_leaves"][0]["lines"][0]["tau"] = 0
    type_corruptions.append(("non_fraction_tau", ct1, "non-Fraction rational parameter"))
    ct2 = copy.deepcopy(cert)
    ct2["z_leaves"][0]["tail"] = 1
    type_corruptions.append(("non_fraction_tail", ct2, "non-Fraction tail parameter"))
    type_guard_hits = 0
    for name, bad_cert, expected_msg in type_corruptions:
        rejected_msg = None
        try:
            verify_minimax_certificate(bad_cert)
        except CertificateError as exc:
            rejected_msg = str(exc)
        require(
            rejected_msg is not None and expected_msg in rejected_msg,
            f"type-guard corruption '{name}' was not properly rejected",
        )
        type_guard_hits += 1

    lines.append(
        f"[CHECK 09] CORRUPT_CERTIFICATE_REJECTIONS: PASS "
        f"(rejected={len(rejected_names)}/{len(corruptions)}, type_guards={type_guard_hits}/{len(type_corruptions)})"
    )

    # CHECK 10: Candidate optimizer hierarchy, slope-drift refutation of z^(4), & Sturmian t-drift
    b51 = "010101010" + "0101010" * 6
    b58 = "010101010" + "0101010" * 7
    z62 = binary_periodic_rational("", "100" * 2 + "01" + "100" * 18)
    w80 = Fraction(1019, 1792) - Fraction(1, 1 << 80)
    z_probes = [Fraction(2, 7), Fraction(4, 7), Fraction(1019, 1792), w80, z62]

    # Exact Level-0 proof Psi(1/3) = 1/3 via closed 15-line doubling invariant (zero tolerance)
    lvl0_lines, lvl0_trans = verify_exact_level_zero_psi_one_third()
    require(lvl0_lines == 15 and lvl0_trans == 30, "Level-0 15-line check count mismatch")

    t1_cand, lb1, ub1, _ = enclose_Psi_periodic_t("", "01010", z_probes, tol=Fraction(1, 10 ** 26))
    t2_cand, lb2, ub2, _ = enclose_Psi_periodic_t("0101001010", "0101010", z_probes, tol=Fraction(1, 10 ** 26))
    t3_cand, lb3, ub3, _ = enclose_Psi_periodic_t(
        "0101001010010101010", "0101010", z_probes, tol=Fraction(1, 10 ** 28)
    )
    require(
        H_profile_q(t3_cand, w80) > H_profile_q(t3_cand, Fraction(1019, 1792)),
        "expected w80 = 1019/1792 - 2^-80 to strictly beat 1019/1792 at t^(3)",
    )
    t4_cand, lb4, ub4, _ = enclose_Psi_periodic_t("0101001010", b51, z_probes, tol=Fraction(1, 10 ** 36))
    h4_at_z62 = H_profile_q(t4_cand, z62)
    require(lb4 >= h4_at_z62 and ub4 > h4_at_z62, "invalid enclosure around Psi(t^(4))")
    require(
        format_decimal_floor(lb1, 23) == format_decimal_floor(ub1, 23) == "0.33145665573467782077427"
        and format_decimal_floor(lb2, 23) == format_decimal_floor(ub2, 23) == "0.33145575619233227075853"
        and format_decimal_floor(lb3, 23) == format_decimal_floor(ub3, 23) == "0.33145574521817040482924"
        and format_decimal_floor(lb4, 34) == format_decimal_floor(ub4, 34) == "0.3314557452181704048292393379446975",
        "table decimal prefix mismatch for Levels 1-4",
    )

    # Exact z-slope-drift refutation proving H(t^(4), z^(4)) < Psi(t^(4)) strictly:
    z4_orb, z4_p0, z4_per = doubling_orbit_q(z62)
    require(z4_p0 == 0 and z4_per == 62, "z^(4) orbit is not purely periodic of period 62")
    half_one_plus_t4 = Fraction(1 + t4_cand, 2)
    b1_cnt = sum(1 for y in z4_orb if 0 < y < Fraction(1, 2))
    b2_cnt = sum(1 for y in z4_orb if Fraction(1, 2) < y < half_one_plus_t4)
    b3_cnt = sum(1 for y in z4_orb if half_one_plus_t4 < y < 1)
    require((b1_cnt, b2_cnt, b3_cnt) == (41, 20, 1), "unexpected branch counts for z^(4)")
    cuts_z4 = (Fraction(0), Fraction(1, 2), half_one_plus_t4, Fraction(1))
    min_cut_dist = min(abs(y - c) for y in z4_orb for c in cuts_z4)
    require(min_cut_dist > Fraction(1, 32), "z^(4) iterate within 1/32 of a c_t branch cut")
    cycle_slope_z4 = b1_cnt * (1 + t4_cand) + b2_cnt * (t4_cand - 3) + b3_cnt * (t4_cand - 1)
    expected_cycle_slope = Fraction(22024862843009, 36028797018963952)
    require(
        cycle_slope_z4 == 62 * t4_cand - 20 == expected_cycle_slope > 0,
        "unexpected 62-period c_t slope sum at (t^(4), z^(4))",
    )

    orb4, p0_4, per_4 = doubling_orbit_q(t4_cand)
    require(p0_4 == 5 and per_4 == 51 and len(orb4) == 56, "t^(4) orbit parameters != (5, 51)")
    min_tz_dist = min(abs(u - z62) for u in orb4)
    require(
        min_tz_dist > Fraction(1, 100) and all(u != 0 for u in orb4),
        "t^(4) orbit too close to z^(4) or hits 0",
    )
    require(30000 * cycle_slope_z4 - 14 > 0, "D_1860004 Lipschitz lower bound failed")

    tdata4 = prep_sorted_periodic_t("0101001010", b51)
    d71_series = (1 << 71) * (A_series_q(t4_cand, z62 + Fraction(1, 1 << 71)) - A_series_q(t4_cand, z62))
    d71_direct = eval_D_n_level4_exact(tdata4, z62, z4_orb, 71)
    require(
        d71_series == d71_direct
        and Fraction(-274346, 1000000) < d71_direct < Fraction(-274345, 1000000),
        "D_71 check failed at (t^(4), z^(4))",
    )
    d27909_direct = eval_D_n_level4_exact(tdata4, z62, z4_orb, 27909)
    require(
        d27909_direct == d71_direct + 449 * cycle_slope_z4 > 0,
        "D_27909 = D_71 + 449*(62*t^(4) - 20) > 0 refutation check failed",
    )

    # Verify exact Sturmian t-orbit drift numerator at (t^(4), z^(4)) and C-kink threshold example
    n_lt_4 = sum(1 for u in orb4[p0_4:] if u < z62)
    drift_4 = Fraction(n_lt_4) - 51 * z62
    den_z62 = (1 << 62) - 1
    num_z62 = int(z62 * den_z62)
    require(
        den_z62 == 4611686018427387903
        and 29 * den_z62 - 51 * num_z62 == -2573485501354569
        and n_lt_4 == 29
        and drift_4 == Fraction(-2573485501354569, 4611686018427387903) < 0,
        "exact Sturmian drift numerator check failed for (t^(4), z^(4))",
    )

    # Referee C-kink threshold witness: t_0 = 1/3 (p_0 = 0, P = 2), z_0 = 1283/1536
    t0_kink = Fraction(1, 3)
    z0_kink = Fraction(1283, 1536)
    kink_vals = []
    for m_k in (3, 4, 5):
        d_k = Fraction(1, 1 << (2 * m_k))
        kap_k = (
            Fraction((1 + t0_kink + d_k) * (H_profile_q(t0_kink + d_k, z0_kink) - H_profile_q(t0_kink, z0_kink)), d_k)
            + m_k * (2 - 2 * z0_kink)
        )
        kink_vals.append(kap_k)
    require(
        kink_vals == [Fraction(563, 4608), Fraction(-589, 4608), Fraction(-589, 4608)],
        "C-kink threshold counterexample verification failed",
    )

    # Level-5 first differing bit from Level 4 is bit 732 (1-indexed after binary point)
    bits_t4 = "0101001010" + b51 * 16
    bits_t5 = "0101001010" + b51 * 13 + b58 * 3
    first_diff_bit = next(idx + 1 for idx, (b_a, b_b) in enumerate(zip(bits_t4, bits_t5)) if b_a != b_b)
    require(first_diff_bit == 732, "expected first differing bit between t^(4) and t^(5) to be 732")

    # Certify over ALL z in [0, 1] that Psi(t^(5)) < H(t^(4), z^(4)) - 2^-750 < Psi(t^(4)) - 2^-750
    t5_cand, lb5, ub5, pops5 = enclose_Psi_periodic_t(
        "0101001010" + b51 * 13, b58, [z62], strict_cap=h4_at_z62
    )
    require(
        Fraction(1, 3) > ub1 and lb1 > ub2 and lb2 > ub3 and lb3 > ub4 and lb4 >= h4_at_z62 > ub5,
        "strict descending cascade Psi(t^(0)) > ... > Psi(t^(4)) > H(t^(4), z^(4)) > Psi(t^(5)) failed",
    )
    gain_5 = h4_at_z62 - ub5
    require(gain_5 > Fraction(1, 1 << 750), "Level-5 global gain did not exceed 2^-750")
    gain_5_bits = gain_5.denominator.bit_length() - gain_5.numerator.bit_length()
    lines.append(
        f"[CHECK 10] OPTIMIZER_CASCADE_AND_STURMIAN_DRIFT: PASS "
        f"(Psi(1/3)=1/3 > Psi(10/31) > Psi(1311/4064) > Psi(167809/520192) > Psi(t^(4)) > H(t^(4),z^(4)) > Psi(t^(5)), "
        f"D_27909>0, drift4=-2573485501354569/4611686018427387903, pops5={pops5}, gain5>2^-{gain_5_bits + 1})"
    )

    lines.append("ALL_CHECKS_PASSED: 10/10")
    output = "\n".join(lines) + "\n"
    sys.stdout.buffer.write(output.encode("utf-8"))


if __name__ == "__main__":
    run_all_checks()
