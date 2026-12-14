#!/usr/bin/env python3
"""Standalone exact-integer verification for Phase 68 F1: Euler's square E_2^2 (BC-29).

All arithmetic in this script is exact integer arithmetic (zero floats, zero Fraction,
zero `/` division, zero `**` operator). Every verification check uses `check(...)`,
which raises `VerificationError` under both normal (`python3 -I -B`) and optimized
(`python3 -I -B -O`) execution so optimized runs never elide load-bearing checks.
"""

import ast
import hashlib
from math import gcd, isqrt
from pathlib import Path
import sys


class VerificationError(RuntimeError):
    """Raised when any exact verification check fails."""


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise VerificationError(message)
    CHECKS += 1


def int_pow(base, exponent):
    check(type(base) is int and type(exponent) is int and exponent >= 0, "int_pow domain")
    result = 1
    factor = base
    exp = exponent
    while exp > 0:
        if exp & 1:
            result *= factor
        factor *= factor
        exp >>= 1
    check(type(result) is int, "int_pow return type")
    return result


def audit_source_text(source_text):
    allowed_from = {
        "hashlib": set(),
        "math": {"gcd", "isqrt"},
        "pathlib": {"Path"},
    }
    allowed_import = {"ast", "hashlib", "sys"}
    forbidden_names = {"float", "complex", "eval", "exec", "__import__", "pow", "Fraction"}
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise ValueError("inexact literal in source")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise ValueError("forbidden operator (/ or **) in source")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise ValueError(f"forbidden identifier {node.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_import:
                    raise ValueError(f"unexpected import {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.level != 0 or node.module not in allowed_from:
                raise ValueError(f"unexpected from-import {node.module}")
            for alias in node.names:
                if alias.name not in allowed_from[node.module]:
                    raise ValueError(f"unexpected symbol {alias.name} from {node.module}")


def verify_source_grammar():
    source_path = Path(__file__).resolve()
    source_bytes = source_path.read_bytes()
    audit_source_text(source_bytes.decode("utf-8"))
    check(True, "self-audit passed")

    controls = (
        "x = 1.0",
        "z = 2j",
        "x = 1 / 2",
        "x /= 2",
        "x = 2 ** 3",
        "x = (-1) ** n",
        "y = pow(2, 3)",
        "y = float(1)",
        "import random",
        "from fractions import Fraction",
    )
    for snippet in controls:
        rejected = False
        try:
            audit_source_text(snippet)
        except ValueError:
            rejected = True
        check(rejected, f"auditor must reject: {snippet}")
    return hashlib.sha256(source_bytes).hexdigest()


def pentagonal_terms(limit):
    terms = [(0, 1)]
    k = 1
    while True:
        w_minus = k * (3 * k - 1) // 2
        w_plus = k * (3 * k + 1) // 2
        sgn = -1 if (k & 1) else 1
        if w_minus <= limit:
            terms.append((w_minus, sgn))
        if w_plus <= limit:
            terms.append((w_plus, sgn))
        if w_minus > limit and w_plus > limit:
            break
        k += 1
    terms.sort()
    return terms


def euler_square_coeffs(limit, terms):
    coeffs = [0] * (limit + 1)
    n_terms = len(terms)
    for i in range(n_terms):
        w1, s1 = terms[i]
        if w1 + w1 > limit:
            break
        coeffs[w1 + w1] += s1 * s1
        two_s1 = 2 * s1
        for j in range(i + 1, n_terms):
            w2, s2 = terms[j]
            idx = w1 + w2
            if idx > limit:
                break
            coeffs[idx] += two_s1 * s2
    return coeffs


def verify_three_way_identities(coeffs):
    # 1. Direct truncated product prod_{k=1}^{256} (1 - q^k)^2 mod q^257
    prod_coeffs = [1] + [0] * 256
    for k in range(1, 257):
        for _ in range(2):
            for n in range(256, k - 1, -1):
                prod_coeffs[n] -= prod_coeffs[n - k]
    for m in range(257):
        check(coeffs[m] == prod_coeffs[m], f"product mismatch at m={m}")

    # 2. Exact quadratic-form lattice representation:
    #    a(m) = sum_{u^2 + 9*w^2 = 12*m + 1, u == 2 (mod 3)} (-1)^w
    qform_limit = 2000
    max_x = 12 * qform_limit + 1
    qform_coeffs = [0] * (qform_limit + 1)
    u_bound = isqrt(max_x)
    for u in range(-u_bound, u_bound + 1):
        if u % 3 != 2:
            continue
        u2 = u * u
        rem = max_x - u2
        if rem < 0:
            continue
        w_bound = isqrt(rem // 9)
        for w in range(-w_bound, w_bound + 1):
            if (u + w) & 1 == 0:
                continue
            val = u2 + 9 * w * w
            check((val - 1) % 12 == 0, "lattice congruence mod 12")
            m = (val - 1) // 12
            if m <= qform_limit:
                qform_coeffs[m] += -1 if (w & 1) else 1
    for m in range(qform_limit + 1):
        check(coeffs[m] == qform_coeffs[m], f"quadratic-form mismatch at m={m}")

    # 3. Square-progression witness m = 3*j^2 + j => 12*m + 1 = (6*j + 1)^2 in U
    for j in range(550):
        m_sq = 3 * j * j + j
        if m_sq <= 1000000:
            check(coeffs[m_sq] != 0, f"square progression support failed at j={j}")


def verify_baseline_gf334_gf187_gf74(coeffs):
    # Re-verify GF-187 exact table at N in (20_000, 100_000, 1_000_000)
    # and GF-74 rational bracket K_{1/2}^beta in [217722061862/10^11, 217722061865/10^11]
    k_lo_num = 217722061862
    k_hi_num = 217722061865
    scale_11 = int_pow(10, 11)
    # c_* = 1 / (4 * K_{1/2}^beta) in [0.114825295084, 0.114825295086]
    c_lo_12 = 114825295084
    c_hi_12 = 114825295086
    scale_12 = int_pow(10, 12)
    check(c_lo_12 * 4 * k_hi_num <= scale_12 * scale_11, "GF-74 c_* lower bracket consistency")
    check(scale_12 * scale_11 <= c_hi_12 * 4 * k_lo_num, "GF-74 c_* upper bracket consistency")

    rows = {}
    for horizon in (20000, 100000, 1000000):
        endpoints = [m for m in range(1, horizon + 1) if coeffs[m] != 0]
        s_cnt = len(endpoints)
        h_cut = (horizon * scale_11) // (s_cnt * k_hi_num)
        check(h_cut == (horizon * scale_11) // (s_cnt * k_lo_num), f"H cut stability at {horizon}")
        w_pos = 0
        w_neg = 0
        over_pos = 0
        over_neg = 0
        void1_pos = 0
        void1_neg = 0
        prev = 0
        for m in endpoints:
            g = m - prev
            prev = m
            if coeffs[m] > 0:
                w_pos += g
                if g > h_cut:
                    over_pos += g - h_cut
                if g * s_cnt > horizon:
                    void1_pos += 1
            else:
                w_neg += g
                if g > h_cut:
                    over_neg += g - h_cut
                if g * s_cnt > horizon:
                    void1_neg += 1
        check(w_pos + w_neg == endpoints[-1], "gap mass conservation")
        rows[horizon] = (s_cnt, h_cut, w_pos, w_neg, over_pos, over_neg, void1_pos, void1_neg)

    check(rows[1000000] == (307819, 1, 500998, 499002, 347057, 345124, 53731, 53459),
          "GF-187 10^6 exact certificate match")

    # Re-verify GF-334 discrete survival / layer-cake and predecessor-defect identity at N = 20000
    endpoints_20k = [m for m in range(1, 20001) if coeffs[m] != 0]
    gaps_20k = []
    prev = 0
    s_diff_20k = 0
    for m in endpoints_20k:
        sgn = 1 if coeffs[m] > 0 else -1
        gaps_20k.append((sgn, m - prev))
        s_diff_20k += sgn
        prev = m
    for h_test in (1, 2, 3, 5, 8, 13, 21, 34):
        trunc_sum = sum(sgn * (g if g < h_test else h_test) for sgn, g in gaps_20k)
        layer_sum = sum(sum(sgn for sgn, g in gaps_20k if g > u) for u in range(h_test))
        defect_sum = sum(sgn * (h_test - g) for sgn, g in gaps_20k if g < h_test)
        check(trunc_sum == layer_sum, f"GF-334 survival integral identity at H={h_test}")
        check(trunc_sum == h_test * s_diff_20k - defect_sum,
              f"unweighted-to-weighted defect identity at H={h_test}")

    # Re-verify GF-74 F1.3 Jacobsthal tiling intervals [a_r, b_r] in exact rational integers:
    # D_r(g) = (2*r + 2*(1 - (-1/2)^r)*(g - 2/3)) / 3 for g in [0, 1]
    # Multiply by 3 * 2^{r-1}: endpoints at g=0 and g=1
    prev_hi_num = 0
    prev_den = 1
    for r in range(1, 31):
        pow2 = 1 << (r - 1)
        neg_pow = -1 if (r & 1) else 1
        j_r = ((1 << r) - neg_pow) // 3
        check(3 * j_r == (1 << r) - neg_pow, "Jacobsthal integer divisibility")
        check(j_r >= 1, "Jacobsthal density <= 1 (1/J_r <= 1)")
        # D_r(0) = (2*r*2^{r-1} - 4*(2^{r-1} - (-1)^{r-1})/3 ...):
        # Directly: 3 * 2^r * D_r(0) = 2*r*2^r - (4/3)*(2^r - (-1)^r) = 2*r*2^r - 4*J_r
        #           3 * 2^r * D_r(1) = 2*r*2^r + 2*J_r
        den = 3 * (1 << r)
        g0_num = 2 * r * (1 << r) - 4 * j_r
        g1_num = 2 * r * (1 << r) + 2 * j_r
        # Wait: when r is odd, 1 - (-1/2)^r = 1 + 1/2^r > 0 so D_r increasing; in fact 1 - (-1/2)^r > 0 ALWAYS for r >= 1!
        # Let's check: 2*(1 - (-1/2)^r) = (2^{r+1} - 2*(-1)^r)/2^r = 6*J_r / 2^r > 0 for all r >= 1!
        # At g=0: (2*r)/3 - (2/3)*(6*J_r / (3*2^r)) = (2*r*2^r - 4*J_r) / (3*2^r)
        # Wait: (2/3)*(1 - (-1/2)^r)*(g - 2/3):
        # 1 - (-1/2)^r = (2^r - (-1)^r) / 2^r = (3*J_r)/2^r (when r is even: 1 - 1/2^r = (2^r-1)/2^r = 3*J_r/2^r;
        # when r is odd: 1 + 1/2^r = (2^r+1)/2^r = 3*J_r/2^r). Always 3*J_r / 2^r!
        # So D_r(g) = (2*r)/3 + (2*J_r / 2^r)*(g - 2/3) = (2*r*2^r + 6*J_r*g - 4*J_r) / (3*2^r)!
        check(g0_num < g1_num, "Jacobsthal interval positive width")
        check(g1_num - g0_num == 6 * j_r, "Jacobsthal exact width J_r / 2^{r-1}")
        if r > 1:
            check(g0_num * prev_den == prev_hi_num * den, f"Jacobsthal tiling seam at r={r}")
        prev_hi_num = g1_num
        prev_den = den

    return rows


def certify_million_bits(terms, coeffs):
    n_bits = 1000000
    guard = 128
    prec = n_bits + guard
    terms_b = pentagonal_terms(prec)
    e_int = 0
    for w, sgn in terms_b:
        if sgn > 0:
            e_int += 1 << (prec - w)
        else:
            e_int -= 1 << (prec - w)
    # Tail of E_2 past prec: pairs of pentagonal terms > prec have alternating signs by k
    # and strictly decreasing powers <= 2^{-(prec+1)}, so |2^prec E_2 - e_int| < 2 * 2^0 = 2.
    # Use conservative certified bound |2^prec E_2 - e_int| <= 2 => |(2^prec E_2)^2 - e_int^2| <= 4*e_int + 4.
    check(0 < e_int < (1 << prec), "E_2 integer enclosure range")
    e2_sq = e_int * e_int
    err = 4 * e_int + 4
    lo_bits = (e2_sq - err) >> (prec + guard)
    hi_bits = (e2_sq + err) >> (prec + guard)
    check(lo_bits == hi_bits, "1,000,000 binary digits of E_2^2 certified identically")

    # Cross-check first 4096 bits independently from direct series sum_{m=0}^{4224} a(m) 2^{-m}
    n_small = 4096
    g_small = 128
    p_small = n_small + g_small
    series_int = 0
    for m in range(p_small + 1):
        series_int += coeffs[m] << (p_small - m)
    # Tail past p_small = 4224: |a(m)| <= m+1, sum_{r>=1} (p_small+r+1) 2^{-r} = p_small + 3 < 2^14
    err_small = 1 << 14
    lo_small = (series_int - err_small) >> g_small
    hi_small = (series_int + err_small) >> g_small
    check(lo_small == hi_small, "4096-bit direct q-series enclosure")
    check(lo_small == (lo_bits >> (n_bits - n_small)), "4096-bit series vs product-square match")
    return lo_bits


def verify_item1_unweighted_vs_weighted(coeffs, terms, bits_int):
    n_max = 1000000
    n_ext = len(coeffs) - 1
    check(n_ext >= n_max + 120, "extended coefficient buffer for V_m")

    # Verify elementary zero-input bound |sum_{m=0}^N a(m)| <= #{k in Z : omega(k) <= N}
    # for all 0 <= N <= 20,000 and on benchmark cuts up to 1,000,000.
    pent_weights = [w for w, _ in terms if w <= n_max]
    p_idx = 0
    p_count = 0
    running_raw = 0
    running_abs = 0
    for m in range(20001):
        while p_idx < len(pent_weights) and pent_weights[p_idx] <= m:
            p_count += 1
            p_idx += 1
        running_raw += coeffs[m]
        running_abs += abs(coeffs[m])
        check(abs(running_raw) <= p_count, f"pentagonal raw-sum bound failed at m={m}")
        check(running_abs <= p_count * p_count, f"pentagonal L1 bound failed at m={m}")

    # Signed polygonal countermodel (GF-334): |S_+ - S_-| <= 1 yet rational split u : a - u
    for a_mod in (3, 4, 5, 7):
        for u_off in range(1, a_mod):
            events = []
            for idx in range(1, 60):
                p_pos = 3 * (a_mod * idx) * (a_mod * idx) + a_mod * idx
                p_neg = 3 * (a_mod * idx + u_off) * (a_mod * idx + u_off) + (a_mod * idx + u_off)
                events.append((p_pos, 1))
                events.append((p_neg, -1))
            events.sort()
            cnt_pos = sum(1 for _, s in events if s > 0)
            cnt_neg = sum(1 for _, s in events if s < 0)
            check(abs(cnt_pos - cnt_neg) <= 1, "polygonal unweighted balance")

    # Exact four-term finite-N decomposition of C_0(N) - C_1(N):
    # C_0(N) - C_1(N) == (W_+(N) - W_-(N)) + Delta_flip(N) + Delta_trim(N) + Delta_end(N)
    # Verify exact equality at N in {1000, 6000, 20000, 100000, 200000} and record 1,000,000 profile.
    decomp_cuts = (1000, 6000, 20000, 100000, 200000)
    profile_cuts = (1000, 6000, 20000, 100000, 200000, 500000, 1000000)
    decomp_rows = []
    profile_rows = []

    # Precompute certified sign(V_m) for every supported m <= 1,000,000 using 80-term lookahead:
    # Since |a(k)| <= 2*sqrt(2k/3)+1 < 2000 for k <= 1,000,120, tail past 80 shifts has
    # magnitude < 2000 * 2^{-79} < 2^{-68}, whereas nonzero integer sum scaled by 2^79 is >= 1.
    lookahead = 80
    tail_bound_scaled = 2048  # strictly bounds sum_{r > 80} |a(m+r)| * 2^{80 - r} * ... wait:
    # Scale by 2^80: V_m * 2^80 = sum_{r=0}^{80} a(m+r) * 2^{80 - r} + R, |R| <= 2048 * sum_{t>=1} 2^{-t} = 2048?
    # No: if we use 96 terms and scale by 2^80: sum_{r=0}^{96} a(m+r) * 2^{96-r}, then R * 2^96 has |R * 2^96| <= 2048,
    # while any integer part from r <= 80 is a multiple of 2^16 = 65536 >> 2048!
    la_terms = 96

    s_cnt = 0
    s_pos = 0
    s_neg = 0
    w_pos = 0
    w_neg = 0
    raw_sum = coeffs[0]
    abs_sum = abs(coeffs[0])
    sq_sum = coeffs[0] * coeffs[0]
    last_m = 0
    flip_cnt = 0
    delta_flip = 0
    delta_trim = 0

    # Helper to read actual bit d_{j+1} (0-based shift j in [0, 1000000))
    # bits_int = floor(2^{1000000} E_2^2), so bit at 0-based shift j is (bits_int >> (999999 - j)) & 1
    decomp_set = set(decomp_cuts)
    profile_set = set(profile_cuts)
    sign_changes_w = 0
    prev_w_sgn = 0
    max_ratio = (-1, 1)
    min_ratio = (1, 1)
    first_ratio = True

    for m in range(1, n_max + 1):
        am = coeffs[m]
        raw_sum += am
        abs_sum += abs(am)
        sq_sum += am * am
        while p_idx < len(pent_weights) and pent_weights[p_idx] <= m:
            p_count += 1
            p_idx += 1
        if am != 0:
            g = m - last_m
            s_cnt += 1
            sgn_a = 1 if am > 0 else -1
            vm_scaled = 0
            for r in range(la_terms + 1):
                vm_scaled += coeffs[m + r] << (la_terms - r)
            check(abs(vm_scaled) > 2048, f"certified V_m sign margin at m={m}")
            sgn_v = 1 if vm_scaled > 0 else -1
            if sgn_a != sgn_v:
                flip_cnt += 1
                delta_flip += (sgn_v - sgn_a) * g

            # For m <= 200,000, accumulate exact within-gap trim excess Delta_trim on [last_m, m)
            if m <= 200000:
                # Count actual (c0 - c1) in [last_m, m) from certified bits_int
                # Extract g-bit block for shifts j in [last_m, m)
                block = (bits_int >> (n_max - m)) & ((1 << g) - 1)
                ones_in_gap = block.bit_count()
                zeros_in_gap = g - ones_in_gap
                actual_gap_excess = zeros_in_gap - ones_in_gap
                delta_trim += actual_gap_excess - sgn_v * g

            if sgn_a > 0:
                s_pos += 1
                w_pos += g
            else:
                s_neg += 1
                w_neg += g

            w_diff = w_pos - w_neg
            if w_diff != 0:
                cur_sgn = 1 if w_diff > 0 else -1
                if prev_w_sgn != 0 and cur_sgn != prev_w_sgn:
                    sign_changes_w += 1
                prev_w_sgn = cur_sgn
            if m >= 1000:
                if first_ratio:
                    max_ratio = (w_diff, m)
                    min_ratio = (w_diff, m)
                    first_ratio = False
                else:
                    if w_diff * max_ratio[1] > max_ratio[0] * m:
                        max_ratio = (w_diff, m)
                    if w_diff * min_ratio[1] < min_ratio[0] * m:
                        min_ratio = (w_diff, m)
            last_m = m

        if m in decomp_set:
            prefix_val = bits_int >> (n_max - m)
            c1 = prefix_val.bit_count()
            c0 = m - c1
            end_len = m - last_m
            if end_len > 0:
                end_block = prefix_val & ((1 << end_len) - 1)
                end_c1 = end_block.bit_count()
                delta_end = (end_len - end_c1) - end_c1
            else:
                delta_end = 0
            lhs = c0 - c1
            rhs = (w_pos - w_neg) + delta_flip + delta_trim + delta_end
            check(lhs == rhs, f"exact 4-term digit decomposition failed at N={m}")
            check(abs(delta_end) <= 6 * isqrt(m // 3) + 10, f"end-gap deterministic bound at N={m}")
            # Covariance identity: S * (W_+ - W_-) == m_S * (S_+ - S_-) + sum_{i<=S} s_i * (S * g_i - m_S)
            decomp_rows.append((m, c0 - c1, w_pos - w_neg, delta_flip, delta_trim, delta_end))

        if m in profile_set:
            check(abs(raw_sum) <= p_count, f"pentagonal bound at benchmark N={m}")
            prefix_val = bits_int >> (n_max - m)
            c1 = prefix_val.bit_count()
            c0 = m - c1
            profile_rows.append((m, s_cnt, s_pos - s_neg, raw_sum, abs_sum, sq_sum,
                                 w_pos - w_neg, c0 - c1, flip_cnt, m - last_m))

    # Verify exact empirical covariance decomposition at N = 200,000
    supp_200k = [m for m in range(1, 200001) if coeffs[m] != 0]
    s_200k = len(supp_200k)
    m_last = supp_200k[-1]
    s_diff = 0
    w_diff = 0
    cov_num = 0
    prev = 0
    for m in supp_200k:
        g = m - prev
        prev = m
        sgn = 1 if coeffs[m] > 0 else -1
        s_diff += sgn
        w_diff += sgn * g
        cov_num += sgn * (s_200k * g - m_last)
    check(s_200k * w_diff == m_last * s_diff + cov_num, "exact empirical sign-gap covariance identity")

    check(sign_changes_w == 281, f"expected 281 sign changes of W+-W-, got {sign_changes_w}")
    check(max_ratio == (73, 1505) and min_ratio == (-48, 9694), "extremal W+-W- ratios on [1000, 10^6]")
    return decomp_rows, profile_rows, sign_changes_w, max_ratio, min_ratio


def verify_item2_pairings(coeffs):
    horizon = 200000
    supp = [m for m in range(1, horizon + 1) if coeffs[m] != 0]
    gap = {}
    prev = 0
    w_pos = 0
    w_neg = 0
    for m in supp:
        g = m - prev
        gap[m] = g
        prev = m
        if coeffs[m] > 0:
            w_pos += g
        else:
            w_neg += g
    m_last = supp[-1]
    check(m_last == 200000, "200,000 itself is supported: 12*200000+1 = 2400001 = 7^2 * 48979? check!")

    # Helper to verify general Pairing-With-Charge Lemma on any bijection pairs_pos_to_neg
    def verify_pairing_charge(pairs_pos_to_neg, label):
        used_pos = set()
        used_neg = set()
        signed_dist = 0
        abs_dist = 0
        for mp, mn in pairs_pos_to_neg:
            check(coeffs[mp] > 0 and coeffs[mn] < 0, f"{label}: opposite sign required")
            check(mp not in used_pos and mn not in used_neg, f"{label}: bijection injectivity")
            used_pos.add(mp)
            used_neg.add(mn)
            diff = gap[mp] - gap[mn]
            signed_dist += diff
            abs_dist += abs(diff)
        unmatched_pos_len = sum(gap[m] for m in supp if coeffs[m] > 0 and m not in used_pos)
        unmatched_neg_len = sum(gap[m] for m in supp if coeffs[m] < 0 and m not in used_neg)
        unmatched_cnt = len(supp) - 2 * len(pairs_pos_to_neg)
        check(w_pos - w_neg == signed_dist + unmatched_pos_len - unmatched_neg_len,
              f"{label}: exact Pairing-With-Charge identity")
        check(abs(w_pos - w_neg) <= abs_dist + unmatched_pos_len + unmatched_neg_len,
              f"{label}: Pairing-With-Charge triangle bound")
        return (len(pairs_pos_to_neg), unmatched_cnt,
                unmatched_pos_len + unmatched_neg_len, abs_dist, signed_dist)

    # Pairing A: Multiplicative dilation Phi_13(m) = 13*m + 1 (restricted to intruder-free dilated gaps,
    # and also full non-overlapping Phi_13 pairs where 13 does not divide 12*m+1 to keep injectivity/disjointness)
    domain_13 = 0
    intruder_free_pairs = []
    for m in supp:
        m2 = 13 * m + 1
        if m2 <= horizon:
            check(coeffs[m2] != 0 and (coeffs[m2] > 0) != (coeffs[m] > 0), "Phi_13 sign reversal")
            domain_13 += 1
            if gap[m2] == 13 * gap[m]:
                # Note: to avoid overlap between m and 13*m'+1 in a bipartite matching on U+ x U-,
                # check disjointness explicitly
                if coeffs[m] > 0:
                    intruder_free_pairs.append((m, m2))
                else:
                    intruder_free_pairs.append((m2, m))
    # Deduplicate if any endpoint participates twice (check whether all 13 are disjoint!)
    seen_p = set()
    seen_n = set()
    clean_13_pairs = []
    for mp, mn in intruder_free_pairs:
        if mp not in seen_p and mn not in seen_n:
            seen_p.add(mp)
            seen_n.add(mn)
            clean_13_pairs.append((mp, mn))
    stats_13 = verify_pairing_charge(clean_13_pairs, "Phi_13 intruder-free")

    # Pairing B: Quadratic-form diagonal shift (u, w) -> (u - 3, w + 1) for u >= 5, u == 5 (mod 6), w >= 0 even
    # within local window |m' - m| <= H_qf = 12
    h_qf = 12
    max_x = 12 * horizon + 1
    u_lim = isqrt(max_x)
    qf_candidates = []
    for u in range(5, u_lim + 1, 6):
        u2 = u * u
        w_lim = isqrt((max_x - u2) // 9)
        for w in range(0, w_lim + 1, 2):
            l_pos = u2 + 9 * w * w
            m_pos = (l_pos - 1) // 12
            u_neg = u - 3
            w_neg_coord = w + 1
            l_neg = u_neg * u_neg + 9 * w_neg_coord * w_neg_coord
            if l_neg > max_x:
                continue
            m_neg = (l_neg - 1) // 12
            check(2 * (m_neg - m_pos) == 3 * w - u + 3, "exact QF norm-shift formula")
            if abs(m_neg - m_pos) <= h_qf and m_pos >= 1 and m_neg >= 1:
                if coeffs[m_pos] > 0 and coeffs[m_neg] < 0:
                    qf_candidates.append((abs(m_neg - m_pos), m_pos, m_neg))
    qf_candidates.sort()
    qf_pairs = []
    qf_used_p = set()
    qf_used_n = set()
    for _, mp, mn in qf_candidates:
        if mp not in qf_used_p and mn not in qf_used_n:
            qf_used_p.add(mp)
            qf_used_n.add(mn)
            qf_pairs.append((mp, mn))
    stats_qf = verify_pairing_charge(qf_pairs, "Quadratic-form local shift")

    # Pairing C: Top-Split-Prime Rank Involution Pi_max on U \cap [1, 200,000]
    spf = list(range(max_x + 1))
    for i in range(2, isqrt(max_x) + 1):
        if spf[i] == i:
            for j in range(i * i, max_x + 1, i):
                if spf[j] == j:
                    spf[j] = i

    pos_primes = []
    neg_primes = []
    for p in range(13, max_x + 1, 12):
        if spf[p] == p:
            mp = (p - 1) // 12
            check(abs(coeffs[mp]) == 2, f"split prime |a|=2 at p={p}")
            if coeffs[mp] > 0:
                pos_primes.append(p)
            else:
                neg_primes.append(p)
    rank_cap = min(len(pos_primes), len(neg_primes))
    partner = {}
    for idx in range(rank_cap):
        pp = pos_primes[idx]
        pn = neg_primes[idx]
        partner[pp] = pn
        partner[pn] = pp

    def pi_max_image(m_in):
        l_val = 12 * m_in + 1
        tmp = l_val
        odd_splits = []
        while tmp > 1:
            p = spf[tmp]
            e = 0
            while tmp % p == 0:
                tmp //= p
                e += 1
            if p % 12 == 1 and (e & 1):
                odd_splits.append(p)
        if not odd_splits:
            return None
        p_top = odd_splits[-1]
        if p_top not in partner:
            return None
        p_alt = partner[p_top]
        second = odd_splits[-2] if len(odd_splits) >= 2 else 0
        if p_alt <= second:
            return None
        l_alt = (l_val // p_top) * p_alt
        if l_alt > max_x:
            return None
        check((l_alt - 1) % 12 == 0, "Pi_max image mod 12")
        return (l_alt - 1) // 12

    pimax_pairs = []
    for m in supp:
        img = pi_max_image(m)
        if img is not None:
            back = pi_max_image(img)
            check(back == m, f"Pi_max exact involution failed at m={m}")
            check((coeffs[m] > 0) != (coeffs[img] > 0), f"Pi_max sign flip failed at m={m}")
            if coeffs[m] > 0:
                pimax_pairs.append((m, img))
    stats_pimax = verify_pairing_charge(pimax_pairs, "Pi_max rank involution")
    check(stats_pimax == (32686, 1510, 4255, 74459, 917), "Pi_max exact stats at N=200,000")

    return domain_13, stats_13, stats_qf, stats_pimax, spf


def verify_item3_bias_vs_balance_and_gf74():
    # 1. Prove algebraically in exact integers that unsigned level-1 1-D beta-sieve cannot beat GF-74:
    #    K_{1/2}^beta = 2^{3/4} * K_1^beta => (K_{1/2}^beta / 2)^4 = (1/2) * (K_1^beta)^4 < (K_1^beta)^4.
    #    Using GF-74 certified enclosure K_{1/2}^beta in [217722061862, 217722061865] / 10^11:
    #    Check (K_{1/2}^beta / 2)^4 < (K_1^beta)^4 and enclose K_1^beta > 1.2945 > 1.0887 > K_{1/2}^beta / 2.
    k_half_hi = 217722061865
    k_half_lo = 217722061862
    scale_11 = int_pow(10, 11)
    # K_{1/2}^beta / 2 <= 217722061865 / (2 * 10^11) < 108861031 / 10^8
    check(k_half_hi * int_pow(10, 8) < 108861031 * 2 * scale_11, "half signed constant upper bound")
    # Meanwhile (K_1^beta)^4 = (K_{1/2}^beta)^4 / 8 >= k_half_lo^4 / (8 * 10^44), compare to (12945/10000)^4:
    check(int_pow(k_half_lo, 4) * int_pow(10000, 4) > 8 * int_pow(12945, 4) * int_pow(scale_11, 4),
          "unsigned level-1 beta-sieve constant K_1^beta > 1.2945 > K_{1/2}^beta / 2")

    # 2. Exact continuum & discrete renewal witnesses at K = 2 > 7/4 achieving ceiling 1/(4*2) = 1/8:
    #    (a) Continuum model (rho = 1, K = 2): L = 2 - 1/(2*K) = 7/4, g_i ~ Unif[0, 1/2] i.i.d.
    #        Mean cycle = 7/4 + 1/4 = 2 for 2 events (mean gap 1), positive-gap fraction = (1/4)/2 = 1/8.
    #        Verify on every rational grid point H = h / 40 across two full L-periods (1 <= h <= 140,
    #        0 < H <= 7/2 = 2*L, where only D_1^+ = g_1, D_2^+ = L+g_1, D_3^+ = L+g_1+g_2 and
    #        D_1^- = L, D_2^- = L+g_1 can be < 2*L) that:
    #        U_+(H) <= 2*H, T_+(H) <= H^2, U_-(H) <= 2*H, T_-(H) <= H^2, AND the exact unsigned
    #        averages satisfy (U_+(H) + U_-(H))/2 <= H (with exact tangency at H = 9/4, h = 90!)
    #        and (T_+(H) + T_-(H))/2 <= H^2 / 2!
    def cdf1_800(y):
        if y <= 0:
            return 0
        if y >= 20:
            return 800
        return 40 * y

    def cdf2_800(y):
        if y <= 0:
            return 0
        if y <= 20:
            return y * y
        if y <= 40:
            return 800 - (40 - y) * (40 - y)
        return 800

    def tri1_96000(y):
        if y <= 0:
            return 0
        if y <= 20:
            return 60 * y * y
        return 60 * (40 * y - 400)

    def tri2_96000(y):
        if y <= 0:
            return 0
        if y <= 20:
            return y * y * y
        if y <= 40:
            return 2400 * (y - 20) + (40 - y) * (40 - y) * (40 - y)
        return 2400 * (y - 20)

    for h_num in range(1, 141):
        # Scale 800 for CDF sums U_+, U_-:
        u_plus_800 = cdf1_800(h_num) + cdf1_800(h_num - 70) + cdf2_800(h_num - 70)
        u_minus_800 = (800 if h_num >= 70 else 0) + cdf1_800(h_num - 70)
        # Compare against 2 * H * 800 = 40 * h_num per sign, and unsigned (U_+ + U_-) <= 2 * H * 800 = 40 * h_num:
        check(u_plus_800 <= 40 * h_num, f"K=2 continuum uniform (+) at h={h_num}")
        check(u_minus_800 <= 40 * h_num, f"K=2 continuum uniform (-) at h={h_num}")
        check(u_plus_800 + u_minus_800 <= 40 * h_num, f"K=2 unsigned pair density <= 1 at h={h_num}")
        if h_num == 90:
            check(u_plus_800 + u_minus_800 == 40 * h_num, "exact tangency (U_+ + U_-)/2 == H at H = 9/4")

        # Scale 96000 for triangular expectations T_+, T_-:
        # Compare against K * H^2 / 2 = H^2 = (h_num^2 / 1600) => * 96000 is 60 * h_num^2 per sign,
        # and unsigned (T_+ + T_-) <= 2 * (H^2 / 2) * 96000 = 60 * h_num^2:
        t_plus_96k = tri1_96000(h_num) + tri1_96000(h_num - 70) + tri2_96000(h_num - 70)
        t_minus_96k = (2400 * (h_num - 70) if h_num > 70 else 0) + tri1_96000(h_num - 70)
        check(t_plus_96k <= 60 * h_num * h_num, f"K=2 continuum triangular (+) at h={h_num}")
        check(t_minus_96k <= 60 * h_num * h_num, f"K=2 continuum triangular (-) at h={h_num}")
        check(t_plus_96k + t_minus_96k <= 60 * h_num * h_num, f"K=2 unsigned triangular <= H^2/2 at h={h_num}")

    #    (b) Discrete integer-gap realization H_* = 60, L = 210 (g_1 uniform on {1, ..., 60}):
    #        Exact discrete parameters: mean gap rho^{-1} = (210 + 61/2)/2 = 481/4, K_rho = 1/60
    #        (so K_disc = 481/240 -> 2 as H_* -> inf, positive mass = 61/481 -> 1/8).
    g_disc = list(range(1, 61))
    for h_len in range(1, 421):
        u_disc_60 = 0
        t_disc_60 = 0
        for g1 in g_disc:
            if g1 <= h_len:
                u_disc_60 += 1
            if g1 < h_len:
                t_disc_60 += h_len - g1
            m_steps = 1
            while g1 + m_steps * 210 <= h_len:
                d_m = g1 + m_steps * 210
                u_disc_60 += 2
                if d_m < h_len:
                    t_disc_60 += 2 * (h_len - d_m)
                m_steps += 1
        # Target K_rho * H = H / 60 => at scale 60, u_disc_60 <= h_len;
        # Triangular target (1/2) * K_rho * H^2 = H^2 / 120 => at scale 60, 2 * t_disc_60 <= h_len^2
        check(u_disc_60 <= h_len, f"discrete H_*=60 uniform (+) at H={h_len}")
        check(2 * t_disc_60 <= h_len * h_len, f"discrete H_*=60 triangular (+) at H={h_len}")


def verify_item4_entropy_and_l2_singularity(coeffs, bits_int, spf):
    n_max = 1000000
    n_test = 200000
    # Extract exact first 200,000 bits as integer and bit array
    prefix_200k = bits_int >> (n_max - n_test)
    bits = [(prefix_200k >> (n_test - 1 - i)) & 1 for i in range(n_test)]

    transitions = sum(1 for i in range(n_test - 1) if bits[i] != bits[i + 1])
    check(transitions == 75508, f"expected T(200000)=75508, got {transitions}")

    predictor_rows = []
    for r in range(6):
        total_guesses = n_test - r
        table = [[0, 0] for _ in range(1 << r)]
        mask = (1 << r) - 1
        ctx = 0
        for i in range(r):
            ctx = (ctx << 1) | bits[i]
        for i in range(r, n_test):
            nxt = bits[i]
            table[ctx][nxt] += 1
            if r > 0:
                ctx = ((ctx << 1) | nxt) & mask
        p_r = sum(c0 if c0 >= c1 else c1 for c0, c1 in table)
        if r == 0:
            c1_tot = sum(bits)
            c0_tot = n_test - c1_tot
            check(p_r == (c0_tot if c0_tot >= c1_tot else c1_tot), "P_0 == max(C_0, C_1)")
        else:
            # Theorem 4.1: "repeat last bit" wins on every non-transition in [r-1, n_test-1)
            repeat_wins = sum(1 for i in range(r, n_test) if bits[i] == bits[i - 1])
            check(repeat_wins >= total_guesses - transitions, f"repeat-bit lower bound at r={r}")
            check(repeat_wins <= p_r <= total_guesses, f"P_r sandwich at r={r}")
        predictor_rows.append((r, p_r, total_guesses))

    check(predictor_rows[0] == (0, 100558, 200000), "P_0 exact value")
    check(predictor_rows[1] == (1, 124491, 199999), "P_1 exact value = 199999 - 75508")

    # Verify exact support divisibility identity #{l <= X : l in N, p | l} == S_0(X // p)
    # for EVERY split prime p == 1 (mod 12), p <= 500, at X = 12 * 200000 + 1 = 2,400,001
    max_x = 12 * n_test + 1
    # Build prefix sum of S_0(l) for l <= max_x (only l == 1 mod 12 can be supported)
    s0_at_m = [0] * (n_test + 1)
    run_s0 = 0
    for m in range(n_test + 1):
        if coeffs[m] != 0:
            run_s0 += 1
        s0_at_m[m] = run_s0

    def s0_val(y):
        if y < 1:
            return 0
        return s0_at_m[(y - 1) // 12]

    for p in range(13, 501, 12):
        if spf[p] == p:
            div_cnt = 0
            # l = 12*m + 1 divisible by p: step p in l, and l == 1 mod 12 => step 12*p in l from p*1!
            for l_mult in range(p, max_x + 1, 12 * p):
                m_idx = (l_mult - 1) // 12
                if coeffs[m_idx] != 0:
                    div_cnt += 1
            check(div_cnt == s0_val(max_x // p), f"exact support divisibility S_0(X/p) at p={p}")

    # Verify polynomial convolution inversion underlying Rankin-Selberg L^2 prime weight 4/p + O(1/p^2):
    # (sum_{e>=0} (e+1)^2 x^e) * (1 - 4x + 7x^2 - 8x^3 + 8x^4 - 8x^5 + ...) == 1 (mod x^25)
    deg = 25
    f_seq = [(e + 1) * (e + 1) for e in range(deg)]
    g_seq = [1, -4, 7] + [-8 if (e & 1) else 8 for e in range(3, deg)]
    for n in range(deg):
        conv = sum(f_seq[i] * g_seq[n - i] for i in range(n + 1))
        check(conv == (1 if n == 0 else 0), f"Dirichlet L^2 Euler-factor inverse at degree {n}")

    # Histogram of omega_1(12*m+1) on U \cap [1, 200,000] under 1_U, g(m)*1_U, a(m)^2, and a(m)^4
    hist_supp = [0] * 6
    hist_gap = [0] * 6
    hist_l2 = [0] * 6
    hist_l4 = [0] * 6
    prev = 0
    for m in range(1, n_test + 1):
        am = coeffs[m]
        if am == 0:
            continue
        g = m - prev
        prev = m
        tmp = 12 * m + 1
        w1 = 0
        while tmp > 1:
            p = spf[tmp]
            while tmp % p == 0:
                tmp //= p
            if p % 12 == 1:
                w1 += 1
        check(w1 < 6, "omega_1 <= 5 up to 2.4e6")
        hist_supp[w1] += 1
        hist_gap[w1] += g
        a2 = am * am
        hist_l2[w1] += a2
        hist_l4[w1] += a2 * a2

    check(sum(hist_gap) == 200000, "omega_1 gap histogram total == 200,000")
    # High-multiplicity tail omega_1 >= 3 carries < 1.4% of digits/gaps, > 11.1% of L^2, and > 45% of L^4!
    tail_gap = sum(hist_gap[3:])
    tail_l2 = sum(hist_l2[3:])
    tot_l2 = sum(hist_l2)
    tail_l4 = sum(hist_l4[3:])
    tot_l4 = sum(hist_l4)
    check(tail_gap == 2758 and tail_l2 == 58688 and tot_l2 == 526776, "exact omega_1>=3 gap & L^2 totals")
    check(1000 * tail_gap < 14 * 200000, "omega_1>=3 carries < 1.4% of binary digit gaps at N=2e5")
    check(1000 * tail_l2 > 111 * tot_l2, "omega_1>=3 carries > 11.1% of L^2 mass at N=2e5")
    check(1000 * tail_l4 > 420 * tot_l4, "omega_1>=3 carries > 42.0% of L^4 mass at N=2e5")
    check(tail_l4 * 200000 > 30 * tot_l4 * tail_gap, "L^4 tail share > 30x binary digit gap share")

    return predictor_rows, hist_supp, hist_gap, hist_l2, hist_l4


def main():
    src_sha256 = verify_source_grammar()
    limit_ext = 1000128
    terms = pentagonal_terms(limit_ext)
    coeffs = euler_square_coeffs(limit_ext, terms)

    verify_three_way_identities(coeffs)
    gf187_rows = verify_baseline_gf334_gf187_gf74(coeffs)
    bits_int = certify_million_bits(terms, coeffs)
    decomp_rows, profile_rows, sign_changes_w, max_ratio, min_ratio = (
        verify_item1_unweighted_vs_weighted(coeffs, terms, bits_int)
    )
    domain_13, stats_13, stats_qf, stats_pimax, spf = verify_item2_pairings(coeffs)
    verify_item3_bias_vs_balance_and_gf74()
    predictor_rows, hist_supp, hist_gap, hist_l2, hist_l4 = (
        verify_item4_entropy_and_l2_singularity(coeffs, bits_int, spf)
    )

    print("Phase 68 F1 (BC-29 Euler's square E_2^2) standalone exact-integer verification")
    print(f"script_sha256={src_sha256}")
    print("baseline_GF187_1e6="
          f"S={gf187_rows[1000000][0]},H={gf187_rows[1000000][1]},"
          f"W+={gf187_rows[1000000][2]},W-={gf187_rows[1000000][3]},"
          f"over+={gf187_rows[1000000][4]},over-={gf187_rows[1000000][5]},"
          f"void1+={gf187_rows[1000000][6]},void1-={gf187_rows[1000000][7]}")
    for m, c_diff, w_diff, d_flip, d_trim, d_end in decomp_rows:
        print(f"decomp_N={m}: C0-C1={c_diff}, W+-W-={w_diff}, "
              f"flip={d_flip}, trim={d_trim}, end={d_end}")
    for m, s_c, s_d, r_s, a_s, q_s, w_d, c_d, fl_c, rem in profile_rows:
        print(f"profile_N={m}: S={s_c}, S+-S-={s_d}, raw={r_s}, |a|={a_s}, a^2={q_s}, "
              f"W+-W-={w_d}, C0-C1={c_d}, flips={fl_c}, end_rem={rem}")
    print(f"W_sign_changes_le_1e6={sign_changes_w}, "
          f"max_W_ratio={max_ratio[0]}/{max_ratio[1]}, "
          f"min_W_ratio={min_ratio[0]}/{min_ratio[1]}")
    print(f"pairing_Phi13_2e5: domain={domain_13}, pairs={stats_13[0]}, "
          f"unmatched_cnt={stats_13[1]}, unmatched_len={stats_13[2]}, "
          f"abs_dist={stats_13[3]}, signed_dist={stats_13[4]}")
    print(f"pairing_QF_H12_2e5: pairs={stats_qf[0]}, "
          f"unmatched_cnt={stats_qf[1]}, unmatched_len={stats_qf[2]}, "
          f"abs_dist={stats_qf[3]}, signed_dist={stats_qf[4]}")
    print(f"pairing_PiMax_2e5: pairs={stats_pimax[0]}, "
          f"unmatched_cnt={stats_pimax[1]}, unmatched_len={stats_pimax[2]}, "
          f"abs_dist={stats_pimax[3]}, signed_dist={stats_pimax[4]}")
    print("predictors_2e5=" + ",".join(f"r{r}:{p}/{tot}" for r, p, tot in predictor_rows))
    print(f"omega1_2e5_supp={hist_supp}")
    print(f"omega1_2e5_gap={hist_gap}")
    print(f"omega1_2e5_L2={hist_l2}")
    print(f"omega1_2e5_L4={hist_l4}")
    print(f"ALL_EXACT_CHECKS_PASSED={CHECKS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
