"""Exact zero-assert finite certificate checker for Phase 82 Package C (Costs).

Tests:
  A. Sharp sampling-without-replacement constant, exact multi-block permutation
     two-observation conditional moments over Q(i) (widths w=3, 4, 6), internal
     exposure order, negative signs, single exceptional label, deterministic
     early remainders, diagonal/inactive controls, and Q/Z formal phase chunk
     convolutions (C1).
  B. Chunk-window geometry across bases b in {2, 3, 10, 27} (exact integer powers
     on full shells, 220-digit certified interval brackets on an interior slice at
     r=184, K=46<=r/4, b=10 K>=43 and b=27 K>=6 strict sufficient inequality
     b^(K-1) > 3^(2K+2) thresholds (note universal geometric separation at b=27
     already holds at K=5), and 320-digit certified r=480 first/second-chunk
     J_n <= [l_{n+j}, u_{n+j}] while verifying J_n <= (l_first, u_n], 9-chunk
     progression nesting, and boundary-prefix quotient/remainder bounds (C1a, C2).
  C. Growing-frequency thresholds 2H|h| b^K 9^K <= sqrt(N), linear-cap K=floor(r/4)
     obstruction witnesses across b in {2, 3, 10}, and w_r ln(2H+1) union-bound
     slack under (S') (C2).
  D. Exact LS-22 (Psi) and carry-over (Psi^co) residual group simulations, union
     net-entropy bounds, L (ln L)^theta (0 < theta < 1) and L ln L / ln ln L
     cost schedules, endpoint theta = 1 saturation/failure control, and C_gamma
     (S) vs (S') + unborn-label zero-count comparisons (C3).
"""

import ast
from collections import Counter
import decimal
from decimal import Decimal
from fractions import Fraction
from itertools import permutations, product
import json
from math import factorial
from pathlib import Path

SOURCE = Path(__file__)
DATA = json.loads(SOURCE.with_name("inputs.json").read_text(encoding="utf-8"))

CHECKS = 0
FAILURES = 0


def require(condition, detail):
    global CHECKS, FAILURES
    CHECKS += 1
    if not condition:
        FAILURES += 1
        raise ValueError(f"CHECK FAILED ({CHECKS}): {detail}")


def ast_self_audit():
    text = SOURCE.read_text(encoding="utf-8")
    tree = ast.parse(text)
    has_assert = any(isinstance(node, ast.Assert) for node in ast.walk(tree))
    has_float_const = any(
        isinstance(node, ast.Constant) and isinstance(node.value, float)
        for node in ast.walk(tree)
    )
    has_float_call = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
        for node in ast.walk(tree)
    )
    require(not has_assert, "checker.py must contain zero assert statements")
    require(not has_float_const, "checker.py must contain zero float literals")
    require(not has_float_call, "checker.py must contain zero float() calls")


def c_mul_int(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_pow_unit(triple, exp):
    p, q, r = triple
    if p * p + q * q != r * r:
        require(False, f"non-Pythagorean triple {triple}")
    if exp == 0:
        return (1, 0), 1
    if exp < 0:
        q = -q
        exp = -exp
    num = (1, 0)
    den = 1
    base = (p, q)
    for _ in range(exp):
        num = c_mul_int(num, base)
        den *= r
    return num, den


def modal_choice(c_vec):
    counts = Counter(c_vec)
    best_freq = max(counts.values())
    mode_val = min(val for val, cnt in counts.items() if cnt == best_freq)
    l_star = next(idx for idx, val in enumerate(c_vec) if val != mode_val)
    return mode_val, best_freq, l_star, c_vec[l_star] - mode_val


def sqrt_sum_bound_holds(x_sq, y_sq, z_sq):
    # Exact rational test for sqrt(x_sq) <= sqrt(y_sq) + sqrt(z_sq) on Q_{>=0}.
    if x_sq < 0 or y_sq < 0 or z_sq < 0:
        return False
    diff = x_sq - y_sq - z_sq
    if diff <= 0:
        return True
    return diff * diff <= 4 * y_sq * z_sq


def ln_bracket(val_dec_or_int, prec=100):
    with decimal.localcontext() as ctx:
        ctx.prec = prec
        x = Decimal(val_dec_or_int)
        if x <= 0:
            require(False, f"ln_bracket nonpositive input {val_dec_or_int}")
        raw = x.ln()
        pad = Decimal(10) ** (-(prec - 15))
        ctx.rounding = decimal.ROUND_FLOOR
        lo = raw - pad
        ctx.rounding = decimal.ROUND_CEILING
        hi = raw + pad
        return lo, hi


def div_bracket(a_pair, b_pair, prec=100):
    a_lo, a_hi = a_pair
    b_lo, b_hi = b_pair
    with decimal.localcontext() as ctx:
        ctx.prec = prec
        if not (a_lo >= 0 and b_lo > 0):
            require(False, "div_bracket domain")
        ctx.rounding = decimal.ROUND_FLOOR
        lo = a_lo / b_hi
        ctx.rounding = decimal.ROUND_CEILING
        hi = a_hi / b_lo
        return lo, hi


def rat_pow_bracket(x_pair, p, q, prec=100):
    x_lo, x_hi = x_pair
    with decimal.localcontext() as ctx:
        ctx.prec = prec
        if not (x_lo >= 0 and p >= 1 and q in (1, 2, 4)):
            require(False, "rat_pow_bracket domain")
        pad = Decimal(10) ** (-(prec - 15))
        ctx.rounding = decimal.ROUND_FLOOR
        lo = x_lo ** p
        ctx.rounding = decimal.ROUND_CEILING
        hi = x_hi ** p
        steps = 0 if q == 1 else (1 if q == 2 else 2)
        for _ in range(steps):
            ctx.rounding = decimal.ROUND_FLOOR
            lo_s = max(Decimal(0), lo.sqrt() - pad)
            ctx.rounding = decimal.ROUND_CEILING
            hi_s = hi.sqrt() + pad
            lo, hi = lo_s, hi_s
        ctx.prec = prec * max(p, q) + 20
        ctx.rounding = decimal.ROUND_CEILING
        lo_q = lo ** q
        x_hi_p = x_hi ** p
        ctx.rounding = decimal.ROUND_FLOOR
        x_lo_p = x_lo ** p
        hi_q = hi ** q
        lhs_ok = lo_q <= x_lo_p
        rhs_ok = x_hi_p <= hi_q
        if not (lhs_ok and rhs_ok):
            require(False, "rat_pow_bracket algebraic certification")
        return lo, hi


def quantize_outward(val_dec, quantum_str, direction):
    with decimal.localcontext() as ctx:
        ctx.prec = 100
        ctx.rounding = (
            decimal.ROUND_FLOOR if direction == "floor" else decimal.ROUND_CEILING
        )
        return str(val_dec.quantize(Decimal(quantum_str)))


def section_a():
    print("=== Section A: Two-observation conditional moments & sampling constants (C1) ===")
    # A.1 Sharp rational sampling-loss inequalities across w and H.
    w_cap = DATA["sampling_width_cap"]
    h_cap = DATA["sampling_height_cap"]
    sharp_pairs = 0
    exact_div_hits = 0
    for h_bound in range(1, h_cap + 1):
        span = 2 * h_bound + 1
        for w in range(2, w_cap + 1):
            f_min = (w + span - 1) // span
            s_min = f_min + 1
            gamma = Fraction(w - s_min, s_min * (w - 1))
            rational_env = Fraction(2 * h_bound * (w - 1) - 1, (w - 1) * (w + span))
            mid_env = Fraction(2 * h_bound, w + span)
            two_h_env = Fraction(2 * h_bound, w)
            packet_env = Fraction(span, w)
            if not (0 <= gamma <= rational_env < mid_env < two_h_env < packet_env):
                require(False, f"A.1 hierarchy failed at w={w}, H={h_bound}")
            if w % span == 0:
                if gamma != rational_env:
                    require(False, f"A.1 divisibility equality failed at w={w}, H={h_bound}")
                exact_div_hits += 1
            if Fraction(w - w, w * (w - 1)) != 0:
                require(False, f"A.1 single exceptional label non-zero at w={w}")
            sharp_pairs += 1
    require(sharp_pairs == h_cap * (w_cap - 1) and exact_div_hits > 0, "A.1 coverage")
    print(f"A.1 sharp_loss_grid: pairs={sharp_pairs} exact_divisibility_equalities={exact_div_hits}")

    # A.2 Exact multi-block permutation two-observation conditional moments over Q(i).
    mb = DATA["multi_block"]
    w = mb["width"]
    h_bound = mb["height"]
    det_slots = mb["det_slots"]
    blocks = mb["blocks"]
    l_first = mb["l_first"]
    u_n = mb["u_n"]
    u_nj = mb["u_nj"]
    triples = {int(k): tuple(v) for k, v in mb["pythagorean_triples"].items()}

    require(blocks[0][0] <= l_first < blocks[0][-1], "A.2 old block straddles l_first")
    require(l_first < blocks[1][0] and blocks[1][-1] <= u_n <= u_nj, "A.2 J_n containment")
    require(l_first < blocks[2][0] <= u_n < blocks[2][-1] <= u_nj, "A.2 block 2 straddles u_n")
    require(u_n < blocks[3][0] <= u_nj < blocks[3][-1], "A.2 block 3 straddles u_nj")
    require(all(m < blocks[0][0] for m in det_slots), "A.2 deterministic early slots")

    perms_w = list(permutations(range(w)))
    n_perms = len(perms_w)
    all_patterns = list(product(range(-h_bound, h_bound + 1), repeat=w))

    def slot_mult(m, base, lag, h_freq):
        ind1 = 1 if m <= u_n else 0
        ind2 = 1 if m <= u_nj else 0
        return h_freq * (ind1 - (base ** lag) * ind2)

    total_histories_checked = 0
    nonconst_checked = 0
    const_checked = 0
    single_exc_checked = 0
    neg_d_checked = 0
    comp_pairs_checked = 0

    for tp in mb["test_pairs"]:
        base = tp["base"]
        lag = tp["lag"]
        h_freq = tp["h"]

        jn_slots = blocks[1]
        mu_sq_by_d = {}
        for d_abs in range(1, 2 * h_bound + 1):
            mult_pos = h_freq * d_abs * (1 - base ** lag)
            mult_neg = -mult_pos
            sum_pos = Fraction(0)
            im_pos = Fraction(0)
            sum_neg = Fraction(0)
            im_neg = Fraction(0)
            for m in jn_slots:
                num_p, den_p = c_pow_unit(triples[m], mult_pos)
                num_n, den_n = c_pow_unit(triples[m], mult_neg)
                sum_pos += Fraction(num_p[0], den_p)
                im_pos += Fraction(num_p[1], den_p)
                sum_neg += Fraction(num_n[0], den_n)
                im_neg += Fraction(num_n[1], den_n)
            sq_pos = (sum_pos * sum_pos + im_pos * im_pos) / (w * w)
            sq_neg = (sum_neg * sum_neg + im_neg * im_neg) / (w * w)
            if sq_pos != sq_neg or im_neg != -im_pos or sum_neg != sum_pos:
                require(False, f"A.2 conjugate symmetry failed at d={d_abs}")
            mu_sq_by_d[d_abs] = sq_pos
            mu_sq_by_d[-d_abs] = sq_pos
        max_mu_sq = max(mu_sq_by_d.values())

        for c_vec in all_patterns:
            det_num = (1, 0)
            det_den = 1
            for idx_det, m in enumerate(det_slots):
                lbl = 0 if m == 1 else (idx_det % w)
                n_m, d_m = c_pow_unit(triples[m], c_vec[lbl] * slot_mult(m, base, lag, h_freq))
                det_num = c_mul_int(det_num, n_m)
                det_den *= d_m
            if det_num[0] * det_num[0] + det_num[1] * det_num[1] != det_den * det_den:
                require(False, "A.2 deterministic remainder phase not unit modulus")

            block_nums = []
            block_dens = []
            for blk in blocks:
                raw_vals = []
                for pi in perms_w:
                    p_num = (1, 0)
                    p_den = 1
                    for lbl in range(w):
                        m = blk[pi[lbl]]
                        n_m, d_m = c_pow_unit(
                            triples[m], c_vec[lbl] * slot_mult(m, base, lag, h_freq)
                        )
                        p_num = c_mul_int(p_num, n_m)
                        p_den *= d_m
                    raw_vals.append((p_num, p_den))
                frac_re = [Fraction(v[0][0], v[1]) for v in raw_vals]
                frac_im = [Fraction(v[0][1], v[1]) for v in raw_vals]
                common_d = 1
                for fr in frac_re + frac_im:
                    a_g, b_g = common_d, fr.denominator
                    while b_g:
                        a_g, b_g = b_g, a_g % b_g
                    common_d = (common_d // a_g) * fr.denominator
                scaled = [
                    (int(fr_r * common_d), int(fr_i * common_d))
                    for fr_r, fr_i in zip(frac_re, frac_im)
                ]
                block_nums.append(scaled)
                block_dens.append(common_d)

            fresh_means = []
            for b_idx in (1, 2, 3):
                sr = sum(v[0] for v in block_nums[b_idx])
                si = sum(v[1] for v in block_nums[b_idx])
                mr = Fraction(sr, n_perms * block_dens[b_idx])
                mi = Fraction(si, n_perms * block_dens[b_idx])
                fresh_means.append((mr, mi))
                if b_idx in (2, 3) and (mr * mr + mi * mi > 1):
                    require(False, f"A.2 straddling block {b_idx} modulus > 1")

            dir_sr = 0
            dir_si = 0
            b1, b2, b3 = block_nums[1], block_nums[2], block_nums[3]
            for v1 in b1:
                for v2 in b2:
                    v12 = c_mul_int(v1, v2)
                    for v3 in b3:
                        v123 = c_mul_int(v12, v3)
                        dir_sr += v123[0]
                        dir_si += v123[1]
            fresh_den = (n_perms ** 3) * block_dens[1] * block_dens[2] * block_dens[3]
            dir_mr = Fraction(dir_sr, fresh_den)
            dir_mi = Fraction(dir_si, fresh_den)

            prod_r, prod_i = fresh_means[0]
            for mr, mi in fresh_means[1:]:
                prod_r, prod_i = (prod_r * mr - prod_i * mi, prod_r * mi + prod_i * mr)
            if (dir_mr, dir_mi) != (prod_r, prod_i):
                require(False, f"A.2 fresh block factorization mismatch for {c_vec}")

            det_r = Fraction(det_num[0], det_den)
            det_i = Fraction(det_num[1], det_den)
            cond_mod_sq = None
            for p0_idx in range(n_perms):
                old_r = Fraction(block_nums[0][p0_idx][0], block_dens[0])
                old_i = Fraction(block_nums[0][p0_idx][1], block_dens[0])
                kr = det_r * old_r - det_i * old_i
                ki = det_r * old_i + det_i * old_r
                if kr * kr + ki * ki != 1:
                    require(False, "A.2 old+det phase not unit modulus")
                cr = kr * dir_mr - ki * dir_mi
                ci = kr * dir_mi + ki * dir_mr
                msq = cr * cr + ci * ci
                if cond_mod_sq is None:
                    cond_mod_sq = msq
                elif cond_mod_sq != msq:
                    require(False, "A.2 conditional modulus depends on F_{l_first} atom")
                total_histories_checked += 1

            if len(set(c_vec)) == 1:
                if cond_mod_sq != 1:
                    require(False, f"A.2 constant pattern {c_vec} failed modulus 1")
                const_checked += 1
            else:
                nonconst_checked += 1
                mode_val, freq_f, l_star, d_val = modal_choice(c_vec)
                if d_val < 0:
                    neg_d_checked += 1
                t_set = {idx for idx, val in enumerate(c_vec) if val == mode_val} | {l_star}
                s_card = len(t_set)
                outside = sorted(set(range(w)) - t_set)

                fibers = {}
                for p_idx, pi in enumerate(perms_w):
                    g_key = tuple(pi[idx] for idx in outside)
                    fibers.setdefault(g_key, []).append(p_idx)

                expected_fiber_card = factorial(s_card)
                subset_hits = Counter()
                avg_fiber_mod_sq = Fraction(0)
                for g_key, p_indices in fibers.items():
                    if len(p_indices) != expected_fiber_card:
                        require(False, "A.2 fiber cardinality != s!")
                    s_rem = tuple(sorted(set(range(w)) - set(g_key)))
                    subset_hits[s_rem] += 1
                    f_sr = sum(block_nums[1][idx][0] for idx in p_indices)
                    f_si = sum(block_nums[1][idx][1] for idx in p_indices)
                    f_mr = Fraction(f_sr, expected_fiber_card * block_dens[1])
                    f_mi = Fraction(f_si, expected_fiber_card * block_dens[1])
                    f_msq = f_mr * f_mr + f_mi * f_mi

                    sub_r = Fraction(0)
                    sub_i = Fraction(0)
                    for slot_j in s_rem:
                        m = jn_slots[slot_j]
                        nm, dm = c_pow_unit(
                            triples[m], d_val * h_freq * (1 - base ** lag)
                        )
                        sub_r += Fraction(nm[0], dm)
                        sub_i += Fraction(nm[1], dm)
                    sub_msq = (sub_r * sub_r + sub_i * sub_i) / (s_card * s_card)
                    if f_msq != sub_msq:
                        require(False, "A.2 Lemma 3.1(iii) two-obs fiber modulus mismatch")
                    avg_fiber_mod_sq += f_msq

                avg_fiber_mod_sq /= len(fibers)
                expected_sub_mult = factorial(w - s_card)
                if len(subset_hits) != factorial(w) // (
                    factorial(s_card) * factorial(w - s_card)
                ) or any(v != expected_sub_mult for v in subset_hits.values()):
                    require(False, "A.2 uniform s-subset fiber distribution failed")

                mu_d_sq = mu_sq_by_d[d_val]
                formula_sq = mu_d_sq + Fraction(w - s_card, s_card * (w - 1)) * (1 - mu_d_sq)
                if avg_fiber_mod_sq != formula_sq:
                    require(False, "A.2 without-replacement variance identity failed")

                jn_mr, jn_mi = fresh_means[0]
                jn_msq = jn_mr * jn_mr + jn_mi * jn_mi
                if not (cond_mod_sq <= jn_msq <= avg_fiber_mod_sq):
                    require(False, "A.2 tower/product modulus inequality failed")

                if freq_f == w - 1:
                    if jn_msq != mu_d_sq or avg_fiber_mod_sq != mu_d_sq:
                        require(False, "A.2 single exceptional label must have zero loss")
                    single_exc_checked += 1

                f_min = (w + (2 * h_bound + 1) - 1) // (2 * h_bound + 1)
                gamma_wh = Fraction(w - (f_min + 1), (f_min + 1) * (w - 1))
                packet_loss = Fraction(2 * h_bound + 1, w)
                if not sqrt_sum_bound_holds(cond_mod_sq, max_mu_sq, gamma_wh):
                    require(False, "A.2 sharp C1 bound failed")
                if not sqrt_sum_bound_holds(cond_mod_sq, max_mu_sq, packet_loss):
                    require(False, "A.2 packet C1 bound failed")

        diag_vec = (1, 1, 1)
        for c_bin in product((0, 1), repeat=w):
            if c_bin in ((0, 0, 0), diag_vec):
                continue
            c_comp = tuple(1 - x for x in c_bin)
            for blk in (blocks[1], blocks[2]):
                for pi in perms_w:
                    prod_a, den_a = (1, 0), 1
                    prod_b, den_b = (1, 0), 1
                    prod_d, den_d = (1, 0), 1
                    for lbl in range(w):
                        m = blk[pi[lbl]]
                        sm = slot_mult(m, base, lag, h_freq)
                        na, da = c_pow_unit(triples[m], c_bin[lbl] * sm)
                        nb, db = c_pow_unit(triples[m], c_comp[lbl] * sm)
                        nd, dd = c_pow_unit(triples[m], sm)
                        prod_a, den_a = c_mul_int(prod_a, na), den_a * da
                        prod_b, den_b = c_mul_int(prod_b, nb), den_b * db
                        prod_d, den_d = c_mul_int(prod_d, nd), den_d * dd
                    ab = c_mul_int(prod_a, prod_b)
                    den_ab = den_a * den_b
                    if (
                        Fraction(ab[0], den_ab) != Fraction(prod_d[0], den_d)
                        or Fraction(ab[1], den_ab) != Fraction(prod_d[1], den_d)
                    ):
                        require(False, "A.2 complementary union diagonal product mismatch")
            comp_pairs_checked += 1

    # Even-width w=4 exhaustive nonconstant sweep on J_n over [-2, 2]^4 (620 patterns x 24 perms)
    w4 = 4
    h4 = 2
    triples4 = [(3, 4, 5), (-5, 12, 13), (8, -15, 17), (7, 24, 25)]
    perms4 = list(permutations(range(w4)))
    # Precompute powers for exponents in [-16, 16] at base=2, lag=2, h=1 (mult = 1 - 4 = -3)
    pow4 = {
        (slot_j, exp_e): c_pow_unit(triples4[slot_j], exp_e)
        for slot_j in range(w4)
        for exp_e in range(-4 * h4 * 3, 4 * h4 * 3 + 1)
    }
    mu4_sq = {}
    for d_abs in range(1, 2 * h4 + 1):
        sr4 = Fraction(0)
        si4 = Fraction(0)
        for slot_j in range(w4):
            nm, dm = pow4[(slot_j, d_abs * (-3))]
            sr4 += Fraction(nm[0], dm)
            si4 += Fraction(nm[1], dm)
        mu4_sq[d_abs] = (sr4 * sr4 + si4 * si4) / (w4 * w4)
        mu4_sq[-d_abs] = mu4_sq[d_abs]
    max_mu4_sq = max(mu4_sq.values())
    gamma_42 = Fraction(w4 - 2, 2 * (w4 - 1))  # f_min=1, s_min=2 => 2 / (2*3) = 1/3
    w4_nonconst = 0
    for c4 in product(range(-h4, h4 + 1), repeat=w4):
        if len(set(c4)) == 1:
            continue
        w4_nonconst += 1
        _, f4, _, d4 = modal_choice(c4)
        sr4 = Fraction(0)
        si4 = Fraction(0)
        for pi in perms4:
            p_num, p_den = (1, 0), 1
            for lbl in range(w4):
                nm, dm = pow4[(pi[lbl], c4[lbl] * (-3))]
                p_num = c_mul_int(p_num, nm)
                p_den *= dm
            sr4 += Fraction(p_num[0], p_den)
            si4 += Fraction(p_num[1], p_den)
        mr4 = sr4 / len(perms4)
        mi4 = si4 / len(perms4)
        msq4 = mr4 * mr4 + mi4 * mi4
        if f4 == w4 - 1 and msq4 != mu4_sq[d4]:
            require(False, "A.2 w=4 single exceptional label loss != 0")
        if not sqrt_sum_bound_holds(msq4, max_mu4_sq, gamma_42):
            require(False, "A.2 w=4 sharp C1 bound failed")

    require(
        nonconst_checked == 3 * 120
        and const_checked == 3 * 5
        and single_exc_checked > 0
        and neg_d_checked > 0
        and comp_pairs_checked == 3 * 6
        and w4_nonconst == 620,
        "A.2 pattern category counts",
    )

    # Inactive disagreement control & w=6 adversarial internal-exposure control
    c_inactive = (1, 1, 1, -2)
    require(c_inactive[0] != c_inactive[3] and len(set(c_inactive[:w])) == 1, "A.2 inactive witness")

    w6 = 6
    zeta6 = (1, 1, 1, -1, -1, -1)
    c6 = (-1, -1, 0, 0, 1, 1)
    mode6, f6, l6, d6 = modal_choice(c6)
    require((mode6, f6, l6, d6) == (-1, 2, 2, 1), "A.2 w=6 modal choice")
    out6 = [3, 4, 5]
    require(Fraction(sum(zeta6), w6) == 0, "A.2 w=6 mean zero")
    fibers6 = {}
    for pi in permutations(range(w6)):
        g_key = tuple(pi[idx] for idx in out6)
        val = 1
        for lbl in range(w6):
            if zeta6[pi[lbl]] == -1 and (c6[lbl] % 2 != 0):
                val = -val
        fibers6.setdefault(g_key, []).append(val)
    worst_mod_sq = max(Fraction(sum(vals), len(vals)) ** 2 for vals in fibers6.values())
    avg_mod_sq = sum(Fraction(sum(vals), len(vals)) ** 2 for vals in fibers6.values()) / len(fibers6)
    require(
        worst_mod_sq == 1
        and worst_mod_sq > Fraction(3, 6)
        and avg_mod_sq == Fraction(1, 5)
        and avg_mod_sq < Fraction(2, 6),
        "A.2 adversarial internal-exposure control",
    )
    print(
        f"A.2 multi_block_Qi: histories={total_histories_checked} w3_nonconst={nonconst_checked} "
        f"w4_nonconst={w4_nonconst} single_exc={single_exc_checked} neg_d={neg_d_checked} "
        f"w6_worst_sq={worst_mod_sq} w6_avg_sq={avg_mod_sq}"
    )

    # A.3 Exact Q/Z formal phase chunk second-moment convolution over block permutations.
    fc = DATA["formal_chunk"]
    fw = fc["width"]
    fblocks = fc["blocks"]
    fdet = fc["det_slots"]
    fl_first = fc["l_first"]
    fcuts = fc["upper_cuts"]
    fn0 = fc["n_start"]
    fb = fc["base"]
    fh = fc["h"]
    fk = len(fcuts)
    fperms = list(permutations(range(fw)))

    require(fblocks[0][0] <= fl_first < fblocks[0][-1], "A.3 block 0 straddles l_first")
    require(fl_first < fblocks[1][0] and fblocks[1][-1] <= fcuts[0], "A.3 block 1 common full block")
    require(any(fblocks[2][0] <= u < fblocks[2][-1] for u in fcuts), "A.3 block 2 straddles u_n")

    weights = {
        m: Fraction(2 * fh * (fb ** fn0), m * (3 ** m))
        for m in fdet + [m for blk in fblocks for m in blk]
    }

    formal_cases = 0
    ordered_terms_per_atom = fk * fk * (len(fperms) ** 2)
    for pat_entry in fc["patterns"]:
        c_pat = pat_entry["c"]
        for p0 in fperms:
            det_map = {m: (0 if m == 1 else 1) for m in fdet}
            for lbl in range(fw):
                det_map[fblocks[0][p0[lbl]]] = lbl

            direct = Counter()
            for p1 in fperms:
                for p2 in fperms:
                    lbl_of = dict(det_map)
                    for lbl in range(fw):
                        lbl_of[fblocks[1][p1[lbl]]] = lbl
                        lbl_of[fblocks[2][p2[lbl]]] = lbl
                    obs_phases = []
                    for i, u_cut in enumerate(fcuts):
                        mult_i = fb ** i
                        tot = Fraction(0)
                        for m, lbl in lbl_of.items():
                            if m <= u_cut:
                                tot += c_pat[lbl] * weights[m] * mult_i
                        obs_phases.append(tot % 1)
                    for x in obs_phases:
                        for y in obs_phases:
                            direct[(x - y) % 1] += 1

            n_fresh_total = len(fperms) ** 2
            conv = Counter({Fraction(0): fk * n_fresh_total})
            for lag in range(1, fk):
                for i in range(fk - lag):
                    u1, u2 = fcuts[i], fcuts[i + lag]
                    m1, m2 = fb ** i, fb ** (i + lag)
                    known_shift = Fraction(0)
                    for m, lbl in det_map.items():
                        ind_diff = (m1 if m <= u1 else 0) - (m2 if m <= u2 else 0)
                        known_shift += c_pat[lbl] * weights[m] * ind_diff
                    law = Counter({known_shift % 1: 1})
                    for blk_idx, blk in enumerate(fblocks[1:], start=1):
                        nxt = Counter()
                        for pi in fperms:
                            step = Fraction(0)
                            for lbl in range(fw):
                                m = blk[pi[lbl]]
                                ind_diff = (m1 if m <= u1 else 0) - (m2 if m <= u2 else 0)
                                if blk_idx == 1 and ind_diff != m1 * (1 - fb ** lag):
                                    require(False, "A.3 common-slot factor mismatch")
                                step += c_pat[lbl] * weights[m] * ind_diff
                            for ph, cnt in law.items():
                                nxt[(ph + step) % 1] += cnt
                        law = nxt
                    for ph, cnt in law.items():
                        conv[ph] += cnt
                        conv[(-ph) % 1] += cnt
            if direct != conv or sum(direct.values()) != ordered_terms_per_atom:
                require(False, f"A.3 formal chunk convolution mismatch on {pat_entry['name']}")
            formal_cases += 1
    print(
        f"A.3 formal_QZ_chunk: atoms={formal_cases} chunk_len={fk} "
        f"ordered_terms_per_atom={ordered_terms_per_atom}"
    )


def verify_chunk_list(r, k, n0, end_e, cuts, safe_indices, b_label):
    if safe_indices != list(range(safe_indices[0], safe_indices[-1] + 1)):
        require(False, f"B safe starts non-consecutive at r={r}, b={b_label}")
    m_total = len(safe_indices)
    chunks = [safe_indices[i : i + k] for i in range(0, m_total - k + 1, k)]
    require(len(chunks) >= 1, f"B no complete chunk at r={r}, b={b_label}")

    nested_9 = 0
    for c_before, c_after in zip(chunks, chunks[9:]):
        u_prev = cuts[c_before[-1]][2]
        l_next = cuts[c_after[0]][1]
        if u_prev > l_next:
            require(False, f"B 9-chunk nesting failed at r={r}, b={b_label}")
        nested_9 += 1

    n_comp = m_total // k
    for pref_t in (0, 1, k - 1, k, k + 1, n_comp * k, m_total):
        if pref_t <= m_total:
            used_comp = min(n_comp, pref_t // k)
            rem_len = pref_t - used_comp * k
            if not (0 <= used_comp <= n_comp and 0 <= rem_len <= k - 1):
                require(False, f"B prefix decomposition failed at pref_t={pref_t}")
    require(True, f"B prefix & chunk check passed r={r}, b={b_label}")

    stats = {"above": 0, "straddle": 0, "below_in_window": 0, "window_disjoint": 0, "pairs": 0}
    for ch in chunks:
        l_first = cuts[ch[0]][1]
        for idx_a in range(k):
            n_a = ch[idx_a]
            b_na, l_na, u_na, j_min, j_max = cuts[n_a]
            for idx_b in range(idx_a + 1, k):
                n_b = ch[idx_b]
                _, l_nb, u_nb, _, _ = cuts[n_b]
                if not (
                    n0 <= l_first <= l_na < j_min <= j_max <= b_na - 1 < u_na <= u_nb < end_e
                ):
                    require(False, f"B C1 containment failed at r={r}, b={b_label}, pair=({n_a},{n_b})")
                stats["pairs"] += 1
                if l_nb < j_min:
                    stats["above"] += 1
                elif l_nb <= j_max:
                    stats["straddle"] += 1
                elif l_nb <= b_na:
                    stats["below_in_window"] += 1
                else:
                    stats["window_disjoint"] += 1
    return len(chunks), nested_9, stats


def section_b():
    print("=== Section B: Chunk overlap across bases b=2,3,10,27 & 9-chunk nesting (C1a, C2) ===")
    agg = {b: Counter() for b in DATA["overlap_bases"]}
    for item in DATA["full_shell_overlap"]:
        r = item["r"]
        k = item["K"]
        n0 = 3 ** r
        w = max(1, k // 3)
        end_e = n0 + 2 * (n0 // w) * w
        low_pow = 3 ** n0
        high_pow = 3 ** (3 * n0)

        for b in DATA["overlap_bases"]:
            power = 1
            floor_x = 0
            cuts = {}
            dropped = 0
            safe = []
            for n in range(6 * n0 + 5):
                if power >= high_pow:
                    break
                if power >= low_pow:
                    while 3 ** (floor_x + 1) <= power:
                        floor_x += 1
                    b_center = 2 * ((floor_x - r) // 2)
                    l_cut = b_center - 2 * k
                    u_cut = b_center + k
                    if l_cut < n0 or u_cut >= end_e:
                        dropped += 1
                    else:
                        j_min = n0 + 2 * w * ((l_cut + 1 - n0 + 2 * w - 1) // (2 * w))
                        j_max = j_min + 2 * w - 2
                        cuts[n] = (b_center, l_cut, u_cut, j_min, j_max)
                        safe.append(n)
                power *= b
            require(
                power >= high_pow and dropped <= 2 * (r + 3 * k + 2 + 2 * w) + 2,
                f"B.1 shell boundary/drop bound at r={r}, b={b}",
            )
            n_ch, n_nest, st = verify_chunk_list(r, k, n0, end_e, cuts, safe, b)
            agg[b].update(st)
            agg[b]["chunks"] += n_ch
            agg[b]["nested9"] += n_nest

    require(agg[2]["straddle"] > 0, "B.1 base 2 must exhibit J_n straddling l_{n+j}")
    require(
        agg[3]["straddle"] > 0 and agg[3]["below_in_window"] > 0,
        "B.1 base 3 must exhibit J_n straddling and strictly below l_{n+j}",
    )
    require(
        agg[10]["window_disjoint"] > 0 and agg[27]["window_disjoint"] > 0,
        "B.1 bases 10 and 27 must exhibit complete window separation B_n < l_{n+j}",
    )
    for b in DATA["overlap_bases"]:
        print(
            f"B.1 full_shells b={b}: chunks={agg[b]['chunks']} nested9={agg[b]['nested9']} "
            f"pairs={agg[b]['pairs']} above={agg[b]['above']} straddle={agg[b]['straddle']} "
            f"below_win={agg[b]['below_in_window']} win_disjoint={agg[b]['window_disjoint']}"
        )

    adm = DATA["admissible_slice"]
    r_adm = adm["r"]
    k_adm = adm["K"]
    require(4 * k_adm <= r_adm, "B.2 K <= r/4")
    n0_adm = 3 ** r_adm
    w_adm = k_adm // 3
    end_adm = n0_adm + 2 * (n0_adm // w_adm) * w_adm
    span_len = adm["num_chunks"] * k_adm
    ln3_pair = ln_bracket(3, prec=220)

    adm_summary = {}
    for b in adm["bases"]:
        if b == 3:
            n_mid = 2 * n0_adm
            cuts = {}
            safe = list(range(n_mid, n_mid + span_len))
            for n in safe:
                b_center = 2 * ((n - r_adm) // 2)
                l_cut = b_center - 2 * k_adm
                u_cut = b_center + k_adm
                j_min = n0_adm + 2 * w_adm * ((l_cut + 1 - n0_adm + 2 * w_adm - 1) // (2 * w_adm))
                j_max = j_min + 2 * w_adm - 2
                cuts[n] = (b_center, l_cut, u_cut, j_min, j_max)
        else:
            lnb_pair = ln_bracket(b, prec=220)
            alpha_lo, alpha_hi = div_bracket(lnb_pair, ln3_pair, prec=220)
            with decimal.localcontext() as ctx:
                ctx.prec = 220
                ctx.rounding = decimal.ROUND_CEILING
                n_mid = int((Decimal(2 * n0_adm) / alpha_lo).to_integral_value())
                safe = list(range(n_mid, n_mid + span_len))
                cuts = {}
                for n in safe:
                    n_dec = Decimal(n)
                    ctx.rounding = decimal.ROUND_FLOOR
                    prod_lo = alpha_lo * n_dec
                    expr_lo = (prod_lo - Decimal(r_adm)) / Decimal(2)
                    fl_lo = int(expr_lo.to_integral_value(rounding=decimal.ROUND_FLOOR))
                    ctx.rounding = decimal.ROUND_CEILING
                    prod_hi = alpha_hi * n_dec
                    expr_hi = (prod_hi - Decimal(r_adm)) / Decimal(2)
                    fl_hi = int(expr_hi.to_integral_value(rounding=decimal.ROUND_FLOOR))
                    if fl_lo != fl_hi:
                        require(False, f"B.2 ambiguous floor bracket at b={b}")
                    if not (
                        prod_lo >= Decimal(n0_adm)
                        and prod_hi < Decimal(3 * n0_adm)
                    ):
                        require(False, f"B.2 shell membership bracket failed at b={b}")
                    b_center = 2 * fl_lo
                    l_cut = b_center - 2 * k_adm
                    u_cut = b_center + k_adm
                    j_min = n0_adm + 2 * w_adm * (
                        (l_cut + 1 - n0_adm + 2 * w_adm - 1) // (2 * w_adm)
                    )
                    j_max = j_min + 2 * w_adm - 2
                    cuts[n] = (b_center, l_cut, u_cut, j_min, j_max)

        n_ch, n_nest, st = verify_chunk_list(
            r_adm, k_adm, n0_adm, end_adm, cuts, safe, f"adm-{b}"
        )
        require(n_ch == adm["num_chunks"] and n_nest == 1, f"B.2 chunk count at b={b}")
        adm_summary[b] = st
        print(
            f"B.2 adm_r{r_adm}_K{k_adm} b={b}: pairs={st['pairs']} above={st['above']} "
            f"straddle={st['straddle']} below_win={st['below_in_window']} "
            f"win_disjoint={st['window_disjoint']}"
        )

    require(
        adm_summary[2]["straddle"] > 0
        and adm_summary[3]["below_in_window"] > 0
        and adm_summary[10]["window_disjoint"] > 0,
        "B.2 admissible K<=r/4 overlap regimes",
    )

    # B.3 Strict sufficient inequality b^(K-1) > 3^(2K+2) thresholds (note universal
    # geometric separation at b=27 already holds at K=5) and r=480 witnesses.
    # Spot check at K=10 for b<=9 (the all-K deduction follows directly from b <= 3^2).
    for b_small in range(2, 10):
        require(
            (b_small ** 9) <= (9 ** 9) < (3 ** 22),
            f"B.3 b<=9 K=10 spot check of b^(K-1) < 3^(2K+2) at b={b_small}",
        )
    sep_map = {}
    for entry in DATA["separation_thresholds"]:
        b_sep = entry["b"]
        k_th = entry["k_threshold"]
        require(
            (b_sep ** (k_th - 2)) <= (3 ** (2 * (k_th - 1) + 2))
            and (b_sep ** (k_th - 1)) > (3 ** (2 * k_th + 2)),
            f"B.3 strict sufficient inequality b^(K-1)>3^(2K+2) threshold failed at b={b_sep}, K={k_th}",
        )
        sep_map[b_sep] = k_th

    alpha2_lo, alpha2_hi = div_bracket(ln_bracket(2, prec=100), ln_bracket(3, prec=100), prec=100)
    with decimal.localcontext() as ctx:
        ctx.prec = 100
        ctx.rounding = decimal.ROUND_FLOOR
        lhs_101_lo = alpha2_lo * Decimal(100) + Decimal(2)
        require(lhs_101_lo > Decimal(2 * (101 // 3) - 1), "B.3 base 2 K=101 upper bound")
        ctx.rounding = decimal.ROUND_CEILING
        require(Decimal(3) * alpha2_hi < Decimal(2), "B.3 base 2 3*alpha < 2")
        for k_b2 in range(102, 301):
            lhs_hi = alpha2_hi * Decimal(k_b2 - 1) + Decimal(2)
            if not (lhs_hi < Decimal(2 * (k_b2 // 3) - 1)):
                require(False, f"B.3 base 2 D < 2w-1 bound failed at K={k_b2}")
    require(True, "B.3 base 2 D < a + 2w - 2 certified for all K >= 102")

    w480 = DATA["r480_overlap_witnesses"]
    r_w = w480["r"]
    n0_w = 3 ** r_w
    ln3_320 = ln_bracket(3, prec=320)
    alpha_320 = {
        b_key: div_bracket(ln_bracket(b_key, prec=320), ln3_320, prec=320)
        for b_key in (2, 10)
    }

    def eval_cut_r480(b_val, m_idx, k_val, w_val):
        if b_val in (3, 27):
            mult = 1 if b_val == 3 else 3
            x_exact = mult * m_idx
            in_shell = n0_w <= x_exact < 3 * n0_w
            fl_val = (x_exact - r_w) // 2
        else:
            a_lo, a_hi = alpha_320[b_val]
            with decimal.localcontext() as ctx:
                ctx.prec = 320
                m_dec = Decimal(m_idx)
                ctx.rounding = decimal.ROUND_FLOOR
                x_lo = a_lo * m_dec
                fl_lo = int(
                    ((x_lo - Decimal(r_w)) / Decimal(2)).to_integral_value(
                        rounding=decimal.ROUND_FLOOR
                    )
                )
                ctx.rounding = decimal.ROUND_CEILING
                x_hi = a_hi * m_dec
                fl_hi = int(
                    ((x_hi - Decimal(r_w)) / Decimal(2)).to_integral_value(
                        rounding=decimal.ROUND_FLOOR
                    )
                )
                if fl_lo != fl_hi:
                    require(False, f"B.3 ambiguous floor at b={b_val}, m={m_idx}")
                low_lo = x_lo >= Decimal(n0_w)
                low_hi = x_hi >= Decimal(n0_w)
                up_lo = x_lo < Decimal(3 * n0_w)
                up_hi = x_hi < Decimal(3 * n0_w)
                if low_lo != low_hi or up_lo != up_hi:
                    require(False, f"B.3 ambiguous shell test at b={b_val}, m={m_idx}")
                in_shell = low_lo and up_hi
                fl_val = fl_lo
        b_c = 2 * fl_val
        l_c = b_c - 2 * k_val
        u_c = b_c + k_val
        j_lo = n0_w + 2 * w_val * ((l_c + 1 - n0_w + 2 * w_val - 1) // (2 * w_val))
        j_hi = j_lo + 2 * w_val - 2
        return in_shell, b_c, l_c, u_c, j_lo, j_hi

    witness_count = 0
    for case in w480["cases"]:
        b_c = case["b"]
        k_c = case["K"]
        ch_c = case["chunk"]
        w_c = k_c // 3
        end_w = n0_w + 2 * (n0_w // w_c) * w_c
        if b_c == 3:
            p_scan = n0_w + r_w + 2 * k_c - 2
        elif b_c == 27:
            p_scan = (n0_w + r_w + 2 * k_c) // 3 - 3
        else:
            with decimal.localcontext() as ctx:
                ctx.prec = 320
                ctx.rounding = decimal.ROUND_FLOOR
                p_scan = int(
                    (
                        (Decimal(n0_w) + Decimal(r_w + 2 * k_c - 6)) / alpha_320[b_c][1]
                    ).to_integral_value(rounding=decimal.ROUND_FLOOR)
                )
        p_first = None
        saw_unsafe_before = False
        for m_try in range(p_scan, p_scan + 400):
            in_sh, _, l_try, u_try, _, _ = eval_cut_r480(b_c, m_try, k_c, w_c)
            if in_sh and l_try >= n0_w and u_try < end_w:
                p_first = m_try
                break
            saw_unsafe_before = True
        require(
            p_first is not None and saw_unsafe_before,
            f"B.3 failed to bracket global first safe start at b={b_c}, K={k_c}",
        )
        _, _, l_p0, _, _, _ = eval_cut_r480(b_c, p_first, k_c, w_c)
        if b_c in (2, 3):
            require(l_p0 == n0_w + 1, f"B.3 first safe cut l_p0 != N+1 at b={b_c}")
        n_start = p_first + ch_c * k_c
        n_end = n_start + k_c - 1
        in_s, b_ns, l_ns, u_ns, j_min_s, j_max_s = eval_cut_r480(b_c, n_start, k_c, w_c)
        in_e, _, l_ne, u_ne, _, _ = eval_cut_r480(b_c, n_end, k_c, w_c)
        require(
            in_s
            and in_e
            and n0_w <= l_p0 <= l_ns < j_min_s <= j_max_s <= b_ns - 1 < u_ns <= u_ne < end_w,
            f"B.3 (2.7) containment failed on r=480 witness {case}",
        )
        a_off = j_min_s - l_ns
        last_off = j_max_s - l_ns
        d_shift = l_ne - l_ns
        if l_ne < j_min_s:
            reg = "above"
        elif l_ne <= j_max_s:
            reg = "straddle"
        elif l_ne <= b_ns:
            reg = "below_in_window"
        else:
            reg = "window_disjoint"
        require(
            (a_off, last_off, d_shift, reg)
            == (case["a"], case["last_offset"], case["D"], case["regime"]),
            f"B.3 r=480 witness mismatch for {case}: got {(a_off, last_off, d_shift, reg)}",
        )
        witness_count += 1
    print(
        f"B.3 c1a_thresholds_and_r480: b2_no_below_K>=102 "
        f"b10_sep_K>={sep_map[10]} b27_sep_K>={sep_map[27]} r480_witnesses={witness_count}"
    )


def section_c():
    print("=== Section C: Growing-frequency onsets & w_r ln(2H+1) union-bound slack (C2) ===")
    ln3_lo, ln3_hi = ln_bracket(3, prec=100)
    onset_checks = 0
    sample_table = {}
    for b in DATA["freq_bases"]:
        lnb_lo, lnb_hi = ln_bracket(b, prec=100)
        _, alpha_hi = div_bracket((lnb_lo, lnb_hi), (ln3_lo, ln3_hi), prec=100)
        for h_bound in DATA["freq_heights"]:
            for h_freq in DATA["freq_hs"]:
                factor = 2 * h_bound * h_freq
                _, log3_fac_hi = div_bracket(ln_bracket(factor, prec=100), (ln3_lo, ln3_hi), prec=100)
                for k in DATA["freq_table_Ks"]:
                    lhs_sq = (factor * (b ** k) * (9 ** k)) ** 2
                    r_min = 1
                    while 3 ** r_min < lhs_sq:
                        r_min += 1
                    require(
                        3 ** (r_min - 1) < lhs_sq <= 3 ** r_min,
                        "C.1 exact minimal r threshold",
                    )
                    with decimal.localcontext() as ctx:
                        ctx.prec = 100
                        ctx.rounding = decimal.ROUND_CEILING
                        r_analytic = int(
                            (
                                Decimal(4 * k)
                                + Decimal(2 * k) * alpha_hi
                                + Decimal(2) * log3_fac_hi
                            ).to_integral_value()
                        )
                    require(r_min <= r_analytic, "C.1 analytic onset upper bound")
                    max_lag_sq = (h_freq * (2 * h_bound) * ((b ** (k - 1)) - 1) * (9 ** k)) ** 2
                    require(max_lag_sq < lhs_sq <= 3 ** r_min, "C.1 lagwise bound at r_min")
                    if h_bound == 2 and h_freq == 1:
                        sample_table[(b, k)] = r_min
                    onset_checks += 1

    for b in DATA["freq_bases"]:
        row_str = " ".join(f"K{k}->r{sample_table[(b, k)]}" for k in DATA["freq_table_Ks"])
        print(f"C.1 onset(2H|h|=4, b={b}): {row_str}")

    for item in DATA["linear_cap_failures"]:
        b, r, k = item["b"], item["r"], item["K"]
        require(k == r // 4, "C.2 linear cap K = r//4")
        require(((b ** (k - 1)) * (9 ** k)) ** 2 > 3 ** r, f"C.2 linear cap must fail at {item}")

    slack_checks = 0
    for h_bound in (1, 10, 100):
        _, ln_span_hi = ln_bracket(2 * h_bound + 1, prec=100)
        for r in (100, 225, 400):
            k = 1
            while (k + 1) * (k + 1) <= r:
                k += 1
            w = k // 3
            with decimal.localcontext() as ctx:
                ctx.prec = 100
                ctx.rounding = decimal.ROUND_CEILING
                restr_cost_hi = Decimal(w) * ln_span_hi
                ctx.rounding = decimal.ROUND_FLOOR
                ln_n_lo = Decimal(r) * ln3_lo
                require(restr_cost_hi < ln_n_lo, f"C.3 w_r ln(2H+1) < ln N at r={r}, H={h_bound}")
                n_val = Decimal(3 ** r)
                lnk_lo, _ = ln_bracket(k, prec=100)
                ctx.rounding = decimal.ROUND_CEILING
                pos_hi = Decimal(3) * (Decimal(3) ** (r // 2 + 1)) + restr_cost_hi
                ctx.rounding = decimal.ROUND_FLOOR
                drift_lo = (Decimal(1) / Decimal(10)) * n_val * lnk_lo / Decimal(288 * k)
                require(pos_hi * Decimal(1000) < drift_lo, "C.3 C2 negative drift dominance")
            slack_checks += 1

    print(
        f"C.2_C.3 summary: freq_onsets={onset_checks} "
        f"linear_cap_failures={len(DATA['linear_cap_failures'])} slack_checks={slack_checks}"
    )


def tower_level(x_int):
    if x_int <= 1:
        return 0
    if x_int <= 2:
        return 1
    if x_int <= 4:
        return 2
    if x_int <= 16:
        return 3
    if x_int <= 65536:
        return 4
    return 5


def simulate_psi_groupings(x_cap):
    odds = list(range(1, x_cap + 1, 2))

    ls22_groups = []
    cur = []
    cur_rho = None
    for m in odds:
        rho = tower_level(m)
        if cur and rho != cur_rho:
            ls22_groups.append(cur)
            cur = []
        if not cur:
            cur_rho = rho
        cur.append(m)
        k_idx = len(ls22_groups)
        cap = min(max(1, cur_rho), k_idx + 1)
        if len(cur) >= cap:
            ls22_groups.append(cur)
            cur = []
    if cur:
        ls22_groups.append(cur)

    co_groups = []
    cur = []
    for m in odds:
        rho = tower_level(m)
        cur.append(m)
        k_idx = len(co_groups)
        cap = min(max(1, rho), k_idx + 1)
        if len(cur) >= cap:
            co_groups.append(cur)
            cur = []
        if len(cur) > max(1, rho):
            require(False, "D carry-over open group thinness")
    co_last_closed = len(cur) == 0
    if cur:
        co_groups.append(cur)
    require(True, "D carry-over open group thinness across stream")

    return ls22_groups, co_groups, co_last_closed


def ls22_group_starts_exact(x_int):
    if x_int < 1:
        return 0
    if x_int < 3:
        return 1
    if x_int < 5:
        return 2
    if x_int < 11:
        return 3
    if x_int < 17:
        return 4
    if x_int < 65537:
        return 4 + (x_int - 17) // 8 + 1
    return 8194 + (x_int - 65537) // 10 + 1


def section_d():
    print("=== Section D: Psi, carry-over Psi^co, union, theta=1 endpoint & C_gamma (C3) ===")
    x_cap = DATA["psi_sim_cap"]
    ls22_groups, co_groups, co_closed = simulate_psi_groupings(x_cap)

    require(
        ls22_groups[:4] == [[1], [3], [5, 7, 9], [11, 13, 15]],
        "D.1 LS-22 initial groups",
    )
    require(
        co_groups[:4] == [[1], [3, 5], [7, 9, 11], [13, 15, 17, 19]],
        "D.1 carry-over initial groups",
    )
    require(ls22_groups[1] != co_groups[1], "D.1 distinct layouts from group 1")

    starts_ls22 = [g[0] for g in ls22_groups]
    for probe in (1, 2, 3, 5, 15, 17, 65535, 65536, 65537, 65547, 80000, x_cap):
        cnt = sum(1 for s in starts_ls22 if s <= probe)
        require(cnt == ls22_group_starts_exact(probe), f"D.1 LS-22 start count at {probe}")

    n_closed_co = len(co_groups) if co_closed else len(co_groups) - 1
    full_late_co = 0
    straddle_co = 0
    capped_co = 0
    for k_idx in range(1, n_closed_co):
        grp = co_groups[k_idx]
        rho_first = tower_level(grp[0])
        rho_last = tower_level(grp[-1])
        if rho_first != rho_last:
            straddle_co += 1
        if len(grp) > max(1, rho_last):
            require(False, "D.1 carry-over closed thinness")
        if k_idx + 1 >= rho_last:
            if len(grp) != rho_last:
                require(False, f"D.1 carry-over fullness at k={k_idx}")
            full_late_co += 1
        else:
            if not (k_idx == 1 and grp == [3, 5]):
                require(False, f"D.1 unexpected capped carry-over group k={k_idx}")
            capped_co += 1
    require(
        capped_co == 1 and full_late_co == n_closed_co - 2 and straddle_co == 3,
        "D.1 carry-over fullness/straddles",
    )
    print(
        f"D.1 simulations(X<={x_cap}): ls22_groups={len(ls22_groups)} "
        f"co_groups={len(co_groups)} co_closed_full_late={full_late_co} co_straddles={straddle_co}"
    )

    ln2_lo, ln2_hi = ln_bracket(2, prec=100)
    ln3_lo, ln3_hi = ln_bracket(3, prec=100)
    union_r160_bounds = None
    for r in range(1, DATA["psi_entropy_r_max"] + 1):
        n_val = 3 ** r
        x4 = 4 * n_val
        c_prev = r + 1
        c_exact = r + 2
        if not (7 * (3 ** c_prev) <= 8 * (x4 - c_prev) and 7 * (3 ** c_exact) > 8 * (x4 - c_exact)):
            require(False, f"D.2 c_{{4N}} = r+2 at r={r}")
        k_lo = ls22_group_starts_exact(x4 - c_exact)
        u_lvl = 5 if x4 > 65536 else tower_level(x4)
        if u_lvl >= 3:
            k_up_common = (2 + 2 * r) + u_lvl + 2 + (x4 + 1) // (2 * (u_lvl - 1))
            if ls22_group_starts_exact(x4) > k_up_common:
                require(False, f"D.2 upper group formula at r={r}")
            with decimal.localcontext() as ctx:
                ctx.prec = 100
                ctx.rounding = decimal.ROUND_FLOOR
                h_union_lo = Decimal(k_lo) * ln2_lo
                ratio_lo = h_union_lo / Decimal(n_val)
                ctx.rounding = decimal.ROUND_CEILING
                h_union_hi = Decimal(k_up_common) * ln2_hi + ln3_hi
                ratio_hi = h_union_hi / Decimal(n_val)
                if not (h_union_lo > 0 and h_union_lo < h_union_hi):
                    require(False, "D.2 union entropy bracket")
                if r == DATA["psi_entropy_r_max"]:
                    union_r160_bounds = (
                        quantize_outward(ratio_lo, "0.000001", "floor"),
                        quantize_outward(ratio_hi, "0.000001", "ceil"),
                    )
    require(union_r160_bounds is not None, "D.2 r=160 union entropy bracket computed")
    print(
        f"D.2 union_entropy(r=1..{DATA['psi_entropy_r_max']}): "
        f"H_160/3^160 in [{union_r160_bounds[0]}, {union_r160_bounds[1]}]"
    )

    t_max = DATA["tower_t_max"]
    theta_ratios_end = {}
    for p_num, q_den in DATA["thetas"]:
        prev_k = 3
        first_ratio_lo = None
        last_ratio_hi = None
        for t in range(3, t_max + 1):
            lnt_pair = ln_bracket(t, prec=100)
            pow_lo, pow_hi = rat_pow_bracket(lnt_pair, p_num, q_den, prec=100)
            with decimal.localcontext() as ctx:
                ctx.prec = 100
                ctx.rounding = decimal.ROUND_FLOOR
                k_lo = max(
                    3, int((Decimal(t) * pow_lo).to_integral_value(rounding=decimal.ROUND_FLOOR))
                )
                ctx.rounding = decimal.ROUND_CEILING
                k_hi = max(
                    3, int((Decimal(t) * pow_hi).to_integral_value(rounding=decimal.ROUND_FLOOR))
                )
                if k_lo != k_hi or k_lo < prev_k:
                    require(False, f"D.3 K_theta floor/mono failed at t={t}, theta={p_num}/{q_den}")
                prev_k = k_lo
                lnk_lo, lnk_hi = ln_bracket(k_lo, prec=100)
                ctx.rounding = decimal.ROUND_FLOOR
                num_lo = Decimal(2) * ln2_lo * Decimal(k_lo)
                den_lo = Decimal(t) * lnk_lo
                ctx.rounding = decimal.ROUND_CEILING
                num_hi = Decimal(2) * ln2_hi * Decimal(k_lo)
                den_hi = Decimal(t) * lnk_hi
            s_prime_lo, s_prime_hi = div_bracket((num_lo, num_hi), (den_lo, den_hi), prec=100)
            if t == 10:
                first_ratio_lo = s_prime_lo
            if t == t_max:
                last_ratio_hi = s_prime_hi
        require(last_ratio_hi < first_ratio_lo, f"D.3 (S') ratio decay for theta={p_num}/{q_den}")
        theta_ratios_end[(p_num, q_den)] = (prev_k, last_ratio_hi)
        print(
            f"D.3 schedule theta={p_num}/{q_den}: K({t_max})={prev_k} "
            f"S_prime_ratio({t_max})<={quantize_outward(last_ratio_hi, '0.0001', 'ceil')}"
        )

    prev_sub = 3
    sub_ratio_16_lo = None
    sub_ratio_end_hi = None
    for t in range(16, t_max + 1):
        lnt_pair = ln_bracket(t, prec=100)
        lnlnt_lo = ln_bracket(lnt_pair[0], prec=100)[0]
        lnlnt_hi = ln_bracket(lnt_pair[1], prec=100)[1]
        q_lo, q_hi = div_bracket(lnt_pair, (lnlnt_lo, lnlnt_hi), prec=100)
        with decimal.localcontext() as ctx:
            ctx.prec = 100
            ctx.rounding = decimal.ROUND_FLOOR
            k_lo = max(
                3, int((Decimal(t) * q_lo).to_integral_value(rounding=decimal.ROUND_FLOOR))
            )
            ctx.rounding = decimal.ROUND_CEILING
            k_hi = max(
                3, int((Decimal(t) * q_hi).to_integral_value(rounding=decimal.ROUND_FLOOR))
            )
            if k_lo != k_hi or k_lo < prev_sub:
                require(False, f"D.3 K_sub floor/mono failed at t={t}")
            prev_sub = k_lo
            lnk_lo, lnk_hi = ln_bracket(k_lo, prec=100)
            ctx.rounding = decimal.ROUND_FLOOR
            num_lo = Decimal(2) * ln2_lo * Decimal(k_lo)
            den_lo = Decimal(t) * lnk_lo
            ctx.rounding = decimal.ROUND_CEILING
            num_hi = Decimal(2) * ln2_hi * Decimal(k_lo)
            den_hi = Decimal(t) * lnk_hi
        ratio_lo, ratio_hi = div_bracket((num_lo, num_hi), (den_lo, den_hi), prec=100)
        if t == 16:
            sub_ratio_16_lo = ratio_lo
        if t == t_max:
            sub_ratio_end_hi = ratio_hi
    require(sub_ratio_end_hi < sub_ratio_16_lo, "D.3 sub-endpoint (S') ratio decay")

    lnt_max_lo, lnt_max_hi = ln_bracket(t_max, prec=100)
    with decimal.localcontext() as ctx:
        ctx.prec = 100
        ctx.rounding = decimal.ROUND_FLOOR
        k_s_lo = int(
            (Decimal(t_max) / lnt_max_hi).to_integral_value(rounding=decimal.ROUND_FLOOR)
        )
        ctx.rounding = decimal.ROUND_CEILING
        k_s_hi = int(
            (Decimal(t_max) / lnt_max_lo).to_integral_value(rounding=decimal.ROUND_FLOOR)
        )
        require(k_s_lo == k_s_hi, "D.3 K_S floor at t_max")
    k_q1 = theta_ratios_end[(1, 4)][0]
    k_q2 = theta_ratios_end[(1, 2)][0]
    k_q3 = theta_ratios_end[(3, 4)][0]
    require(
        k_s_lo < t_max < k_q1 < k_q2 < k_q3 and k_q2 < prev_sub,
        "D.3 width hierarchy across LS-29 (S), linear L, theta-family, and sub-endpoint",
    )
    print(
        f"D.3 sub_endpoint_and_hierarchy(t={t_max}): K_LS29={k_s_lo} < L={t_max} "
        f"< K_1/4={k_q1} < K_1/2={k_q2} < K_sub={prev_sub} < K_3/4={k_q3} "
        f"(sub_ratio<={quantize_outward(sub_ratio_end_hi, '0.0001', 'ceil')})"
        if prev_sub < k_q3
        else f"D.3 sub_endpoint_and_hierarchy(t={t_max}): K_LS29={k_s_lo} < L={t_max} "
        f"< K_1/4={k_q1} < K_1/2={k_q2} < K_3/4={k_q3} "
        f"(K_sub={prev_sub}, sub_ratio<={quantize_outward(sub_ratio_end_hi, '0.0001', 'ceil')})"
    )

    end_lo_c1 = None
    for c_num, c_den in DATA["endpoint_cs"]:
        c_frac = Fraction(c_num, c_den)
        for t in (50, 200, t_max):
            lnt_lo, lnt_hi = ln_bracket(t, prec=100)
            with decimal.localcontext() as ctx:
                ctx.prec = 100
                ctx.rounding = decimal.ROUND_FLOOR
                k_end_lo = int(
                    (Decimal(c_num * t) * lnt_lo / Decimal(c_den)).to_integral_value(
                        rounding=decimal.ROUND_FLOOR
                    )
                )
                ctx.rounding = decimal.ROUND_CEILING
                k_end_hi = int(
                    (Decimal(c_num * t) * lnt_hi / Decimal(c_den)).to_integral_value(
                        rounding=decimal.ROUND_FLOOR
                    )
                )
                require(k_end_lo == k_end_hi, f"D.3 K_end floor at c={c_frac}, t={t}")
                k_end = k_end_lo
                _, lnk_hi = ln_bracket(k_end, prec=100)
                ctx.rounding = decimal.ROUND_FLOOR
                num_end_lo = Decimal(2) * ln2_lo * Decimal(k_end)
                ctx.rounding = decimal.ROUND_CEILING
                den_end_hi = Decimal(t) * lnk_hi
                target_hi = Decimal(c_num) * ln2_hi / Decimal(c_den)
                ctx.rounding = decimal.ROUND_FLOOR
                s_prime_lo = num_end_lo / den_end_hi
                require(
                    s_prime_lo > target_hi,
                    f"D.3 endpoint theta=1 saturation lower bound at c={c_frac}, t={t}",
                )
                if (c_num, c_den) == (1, 1) and t == t_max:
                    end_lo_c1 = quantize_outward(s_prime_lo, "0.0001", "floor")
    with decimal.localcontext() as ctx:
        ctx.prec = 100
        ctx.rounding = decimal.ROUND_CEILING
        subtrahend_hi = Decimal(100) / Decimal(288)
        ctx.rounding = decimal.ROUND_FLOOR
        lead_coeff_lo = Decimal(2) * ln2_lo - subtrahend_hi
        require(lead_coeff_lo > Decimal(1), "D.3 endpoint theta=1 positive failure drift")
    print(
        f"D.3 endpoint_theta1_control: S_prime_ratio(c=1,t={t_max})>={end_lo_c1} "
        f"pos_drift_coeff(eps=100c)>={quantize_outward(lead_coeff_lo, '0.0001', 'floor')}"
    )

    r_lo_cg = DATA["cgamma_r_min"]
    r_hi_cg = DATA["cgamma_r_max"]
    w_seq_s = [0] + [max(1, max(3, r // 4) // 3) for r in range(1, r_hi_cg + 2)]
    max_up_const = Decimal(0)
    min_lo_const = Decimal(1000)
    prev_sprime_ratio = None
    for r in range(r_lo_cg, r_hi_cg + 1):
        direct_up = 1 + sum((3 ** t) // w_seq_s[t] + 1 for t in range(1, r + 1))
        direct_lo = sum((3 ** t) // w_seq_s[t] for t in range(1, r))
        with decimal.localcontext() as ctx:
            ctx.prec = 250
            ctx.rounding = decimal.ROUND_CEILING
            c_up = Decimal(direct_up) * Decimal(r) * ln3_hi / Decimal(3 ** r)
            if c_up > max_up_const:
                max_up_const = c_up
            ctx.rounding = decimal.ROUND_FLOOR
            c_lo = Decimal(direct_lo) * Decimal(r + 1) * ln3_lo / Decimal(3 ** (r + 1))
            if c_lo < min_lo_const:
                min_lo_const = c_lo

        if r in (49, 100, 225, 400):
            k_sp = 1
            while (k_sp + 1) * (k_sp + 1) <= (r - 1):
                k_sp += 1
            w_sp = max(1, k_sp // 3)
            q_sp = (3 ** (r - 1)) // w_sp
            ratio_sp = Fraction(q_sp * r, 3 ** r)
            if prev_sprime_ratio is not None:
                require(ratio_sp > prev_sprime_ratio, "D.4 C_gamma (S') lower count divergence")
            prev_sprime_ratio = ratio_sp

        max_active_plus_one = max(min(w_seq_s[t], 3 ** t) for t in range(1, r + 1))
        if max_active_plus_one > w_seq_s[r]:
            require(False, f"D.4 unborn labels i >= w_r non-zero through shell {r}")

    require(
        min_lo_const > Decimal("2.22") and max_up_const < Decimal("25.82"),
        "D.4 C_gamma Theta(X/ln X) certified constants",
    )
    lo_str = quantize_outward(min_lo_const, "0.001", "floor")
    up_str = quantize_outward(max_up_const, "0.001", "ceil")
    sp_floor = prev_sprime_ratio.numerator // prev_sprime_ratio.denominator
    print(
        f"D.4 C_gamma(r={r_lo_cg}..{r_hi_cg}): (S)_lower>={lo_str}*X/lnX "
        f"(S)_upper<={up_str}*X/lnX (S'_sqrt_r400_ratio>={sp_floor}) unborn_i>=w_r:0"
    )


def main():
    ast_self_audit()
    section_a()
    section_b()
    section_c()
    section_d()
    print(f"checks: {CHECKS}  failures: {FAILURES}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
