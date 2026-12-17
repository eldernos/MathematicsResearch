#!/usr/bin/env python3
"""Exact integer and rational verification suite for Phase 68 Workstream A (Native).

All computations use exact Python integers and fractions.Fraction only.
No floating-point types, float division, or Python assert statements are used,
so normal execution (python3 -I -B) and optimized execution (python3 -I -B -O)
execute identical checks and produce byte-identical output.
"""

from fractions import Fraction
import math
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError("VERIFICATION FAILURE: " + message)


def v_p(n, p):
    require(n != 0, "v_p called on zero")
    val = 0
    m = abs(n)
    while m % p == 0:
        m //= p
        val += 1
    return val


def double_factorial_odd(two_r_minus_1):
    if two_r_minus_1 <= 0:
        return 1
    prod = 1
    k = 1
    while k <= two_r_minus_1:
        prod *= k
        k += 2
    return prod


def binom_int(x, m):
    """Exact binomial polynomial C(x, m) evaluated at any integer x (positive or negative)."""
    require(m >= 0, "negative m in binom_int")
    if m == 0:
        return 1
    num = 1
    den = 1
    for j in range(m):
        num *= (x - j)
        den *= (j + 1)
    require(num % den == 0, "binom_int non-integral")
    return num // den


def pade_recurrence_rows(max_k):
    p_rows = [1, 3]
    q_rows = [1, 1]
    for k in range(1, max_k):
        c = 4 * k + 2
        p_rows.append(c * p_rows[k] + p_rows[k - 1])
        q_rows.append(c * q_rows[k] + q_rows[k - 1])
    return p_rows, q_rows


def signed_factorial_sum(k, sign):
    total = 0
    for i in range(k + 1):
        term = math.factorial(2 * k - i) // (math.factorial(i) * math.factorial(k - i))
        if sign < 0 and (i % 2 == 1):
            total -= term
        else:
            total += term
    return total


def mahler_bessel_eval(x, max_r, sign):
    """Evaluate sum_{r=0}^{max_r} (sign * 2)^r (2r-1)!! C(x + r, 2r) at integer x."""
    total = 0
    for r in range(max_r + 1):
        coeff = (2 ** r) * double_factorial_odd(2 * r - 1)
        if sign < 0 and (r % 2 == 1):
            coeff = -coeff
        total += coeff * binom_int(x + r, 2 * r)
    return total


def euler_enclosure(num_terms):
    """Return exact Fraction interval (low, high) enclosing Euler's e using num_terms!."""
    require(num_terms >= 4, "num_terms too small")
    fact = math.factorial(num_terms)
    # s_n * n! = sum_{m=0}^n n! / m!
    scaled_sum = 0
    cur = fact
    for m in range(num_terms + 1):
        if m > 0:
            cur //= m
        scaled_sum += cur
    s_n = Fraction(scaled_sum, fact)
    low = s_n + Fraction(1, fact * (num_terms + 1))
    high = s_n + Fraction(1, fact * num_terms)
    require(low < high, "invalid Euler enclosure")
    return low, high


def certified_floor_pow3_e(max_j, e_low, e_high):
    """Compute exact certified p_j = floor(3^j * e) for 0 <= j <= max_j."""
    prefixes = []
    pow3 = 1
    for j in range(max_j + 1):
        fl_low = (pow3 * e_low.numerator) // e_low.denominator
        fl_high = (pow3 * e_high.numerator) // e_high.denominator
        require(fl_low == fl_high, f"enclosure precision insufficient at j={j}")
        prefixes.append(fl_low)
        pow3 *= 3
    return prefixes


def count_ternary_ones_band(p_end, width):
    """Count digit 1s in the last `width` ternary places of nonnegative integer p_end."""
    c = 0
    val = p_end
    for _ in range(width):
        if val % 3 == 1:
            c += 1
        val //= 3
    return c


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def verify_section_1_factorial_and_mahler(p_rows, q_rows):
    max_k = 70
    # 1. Exact agreement of recurrence, signed factorial sums, and Mahler-Bessel sums
    for k in range(max_k + 1):
        pf = signed_factorial_sum(k, 1)
        qf = signed_factorial_sum(k, -1)
        require(pf == p_rows[k], f"P_k factorial mismatch at k={k}")
        require(qf == q_rows[k], f"Q_k factorial mismatch at k={k}")

        pm = mahler_bessel_eval(k, k, 1)
        qm_tilde = mahler_bessel_eval(k, k, -1)
        qm = -qm_tilde if (k % 2 == 1) else qm_tilde
        require(pm == p_rows[k], f"P_k Mahler mismatch at k={k}")
        require(qm == q_rows[k], f"Q_k Mahler mismatch at k={k}")

    # 2. Exact Taylor partial-sum bridge P_k = sum_{i=0}^k (-1)^i a_k(i) s_{M-i} for all k <= M <= 2k
    max_bridge_k = 20
    s_partials = [Fraction(0, 1)]
    acc = Fraction(0, 1)
    for m in range(2 * max_bridge_k + 1):
        acc += Fraction(1, math.factorial(m))
        if m == 0:
            s_partials[0] = acc
        else:
            s_partials.append(acc)

    bridge_checks = 0
    for k in range(max_bridge_k + 1):
        for big_m in range(k, 2 * k + 1):
            lhs = Fraction(0, 1)
            for i in range(k + 1):
                ak_i = math.factorial(2 * k - i) // (math.factorial(i) * math.factorial(k - i))
                term = Fraction(ak_i, 1) * s_partials[big_m - i]
                if i % 2 == 1:
                    lhs -= term
                else:
                    lhs += term
            require(lhs == Fraction(p_rows[k], 1), f"Taylor bridge failed at k={k}, M={big_m}")
            bridge_checks += 1

    # 3. Mod-16 period 4 of P_k, period 8 of Q_k, and mod-32 joint identity
    p_mod16_expected = [1, 3, 3, 1]
    q_mod16_expected = [1, 1, 7, 7, 9, 9, 15, 15]
    for k in range(len(p_rows)):
        require(p_rows[k] % 16 == p_mod16_expected[k % 4], f"P_k mod 16 failed at k={k}")
        require(q_rows[k] % 16 == q_mod16_expected[k % 8], f"Q_k mod 16 failed at k={k}")
        joint = p_rows[k] + ((-1) ** k) * q_rows[k]
        rhs32 = (2 + 24 * binom_int(k + 2, 4)) % 32
        require(joint % 32 == rhs32, f"joint mod 32 failed at k={k}")

    return max_k + 1, bridge_checks


def verify_section_2_prime_periodicity_and_surrogates(p_rows, q_rows):
    primes = [p for p in range(3, 100) if is_prime(p)]
    period_checks = 0
    zero_free_primes = []

    for p in primes:
        for k in range(len(p_rows) - p):
            require(p_rows[k + p] % p == p_rows[k] % p, f"P periodicity mod {p} failed at k={k}")
            require((q_rows[k + p] + q_rows[k]) % p == 0, f"Q anti-periodicity mod {p} failed at k={k}")
            period_checks += 1
        for d in range(p):
            if p - 1 - d < len(p_rows) and d < len(p_rows):
                require(p_rows[p - 1 - d] % p == p_rows[d] % p, f"P reflection mod {p} failed at d={d}")
                require(q_rows[p - 1 - d] % p == q_rows[d] % p, f"Q reflection mod {p} failed at d={d}")
        z_p = [d for d in range(p) if d < len(q_rows) and q_rows[d] % p == 0]
        if p < len(q_rows) and len(z_p) == 0:
            zero_free_primes.append(p)

    require(3 in zero_free_primes and 5 in zero_free_primes, "3 and 5 must be zero-free for Q_k")
    for k in range(len(q_rows)):
        require(math.gcd(q_rows[k], 30) == 1, f"gcd(Q_k, 30) != 1 at k={k}")
        if k >= 1:
            require(p_rows[k] % k == 1 % k, f"P_k mod k failed at k={k}")
            require((q_rows[k] - ((-1) ** k)) % k == 0, f"Q_k mod k failed at k={k}")
        if k >= 2:
            mod_kk1 = k * (k - 1)
            require(p_rows[k] % mod_kk1 == (1 + 2 * k) % mod_kk1, f"P_k mod k(k-1) failed at k={k}")
            q_target = ((-1) ** k) * (1 - 2 * k)
            require((q_rows[k] - q_target) % mod_kk1 == 0, f"Q_k mod k(k-1) failed at k={k}")

    # Shared-tail coprime factorial modulus M_{k, 1} = k! / gcd(k!, Q_k^infty)
    min_ratio_num = None
    min_ratio_k = None
    exact_one_count = 0
    for k in range(2, 61):
        kf = math.factorial(k)
        qk = q_rows[k]
        # Strip all prime factors of qk from k!
        rem = kf
        g = math.gcd(rem, qk)
        while g > 1:
            rem //= g
            g = math.gcd(rem, qk)
        removed = kf // rem
        if removed == 1:
            exact_one_count += 1
        # Compare bit-lengths without floats: bit_length(rem) / bit_length(qk)
        ratio = Fraction(rem.bit_length(), qk.bit_length())
        if min_ratio_num is None or ratio < min_ratio_num:
            min_ratio_num = ratio
            min_ratio_k = k

    # Test explicit Phase 67 T2 witnesses at k=10 (T2/proof.md Section 8, line 232)
    t2_witnesses_k10 = [
        ("late_00", 10622818205, 1082998058577),
        ("late_10", 10622797655, 1093747065933),
    ]
    k10 = 10
    q10 = q_rows[k10]
    p10 = p_rows[k10]
    r9 = q_rows[9]
    witness_rejections = []
    for label, r_w, p_w in t2_witnesses_k10:
        # Confirm witness satisfies T2's M=6 and determinant congruences
        require(r_w % 6 == r9 % 6, "T2 witness r mod 6 unexpected")
        require(p_w % 6 == p10 % 6, "T2 witness p mod 6 unexpected")
        require((r_w * p_w - (-2)) % q10 == 0, "T2 witness determinant mod Q_10 unexpected")
        # Now verify our new initialized invariants reject it
        fails_r_mod5 = (r_w % 5 == 0)
        fails_p_mod5 = (p_w % 5 != p10 % 5)
        fails_p_mod10 = (p_w % 10 != 1)
        fails_p_mod16 = (p_w % 16 != p10 % 16)
        fails_r_mod16 = (r_w % 16 != r9 % 16)
        require(
            fails_r_mod5 and fails_p_mod5 and fails_p_mod10 and fails_p_mod16 and fails_r_mod16,
            f"T2 witness {label} was not rejected by all 5 invariants",
        )
        witness_rejections.append((label, r_w % 5, p_w % 5, p_w % 10, p_w % 16, r_w % 16))

    return period_checks, zero_free_primes, exact_one_count, min_ratio_k, min_ratio_num, witness_rejections


def verify_section_3_actual_quotient_and_parity_lock(p_rows, q_rows, prefixes, e_low, e_high):
    # 1. Single-denominator scale exact identity R_{k,j} = floor(f_j Q_k) + [k odd]
    #    and exact remainder-parity characterization of d_m(e; 3) == 1
    single_scale_checks = 0
    parity_digit_checks = 0
    for k in range(2, 35):
        qk = q_rows[k]
        qk1 = q_rows[k + 1]
        pk = p_rows[k]
        pow3 = 1
        j = 0
        while 2 * pow3 <= qk1 and j + 1 < len(prefixes):
            pj = prefixes[j]
            rkj = pow3 * pk - pj * qk
            # Certified floor(f_j * Q_k) from [e_low, e_high]
            fj_qk_low = ((pow3 * e_low - pj) * qk).__floor__()
            fj_qk_high = ((pow3 * e_high - pj) * qk).__floor__()
            require(fj_qk_low == fj_qk_high, f"f_j Q_k floor uncertified at k={k}, j={j}")
            expected_rkj = fj_qk_low + (1 if (k % 2 == 1) else 0)
            require(rkj == expected_rkj, f"R_{{k,j}} floor law failed at k={k}, j={j}")
            require(math.gcd(rkj, qk) == 1, f"gcd(R_{{k,j}}, Q_k) != 1 at k={k}, j={j}")
            single_scale_checks += 1

            # Check adjacent row determinant R_{k+1, j} Q_k - R_{k, j} Q_{k+1} = 2 (-1)^k 3^j
            rk1_j = pow3 * p_rows[k + 1] - pj * qk1
            det = rk1_j * qk - rkj * qk1
            expected_det = 2 * ((-1) ** k) * pow3
            require(det == expected_det, f"R determinant failed at k={k}, j={j}")

            # Check single-step parity-flip characterization of trit 1
            if j >= 1:
                r_prev = ((pow3 // 3) * pk) % qk
                r_curr = (pow3 * pk) % qk
                trit_j = prefixes[j] - 3 * prefixes[j - 1]
                parity_flipped = ((r_prev % 2) != (r_curr % 2))
                require(parity_flipped == (trit_j == 1), f"parity trit test failed at k={k}, j={j}")
                parity_digit_checks += 1

            pow3 *= 3
            j += 1

    # 2. Doubled-scale Parity-Carry Odd-Count Criterion (2 * 3^m <= Q_k * Q_{k+1})
    doubled_checks = 0
    doubled_forced_odd_bands = 0
    for k in range(2, 26):
        qk = q_rows[k]
        qk1 = q_rows[k + 1]
        qk2 = q_rows[k + 2]
        pk = p_rows[k]
        limit = (qk * qk1) // 2
        # Find maximal m_k with 3^{m_k} <= limit
        mk = 0
        pow3 = 1
        while pow3 * 3 <= limit:
            pow3 *= 3
            mk += 1
        require(mk < len(prefixes), f"prefixes too short for mk={mk} at k={k}")

        # Test m in [mk - 3, mk] against left cuts N in {0, 5, 10}
        t_pow = 1
        for _ in range(max(0, mk - 3)):
            t_pow *= 3
        for m in range(max(0, mk - 3), mk + 1):
            r_km = (t_pow * pk) % qk
            # Exact rational bounds on Q_k * theta_{k, m}:
            # upper_eta = ceil(2 * 3^m / Q_{k+1})
            upper_eta = (2 * t_pow + qk1 - 1) // qk1
            # lower_eta = floor((2 * 3^m / Q_{k+1}) * (1 - Q_k / Q_{k+2}))
            lower_eta = (2 * t_pow * (qk2 - qk)) // (qk1 * qk2)

            for left_n in (0, 5, 10):
                if left_n >= m:
                    continue
                p_n_parity = prefixes[left_n] % 2
                r_parity = r_km % 2
                forced_odd = False
                if k % 2 == 0:
                    if r_parity == p_n_parity and r_km <= qk - upper_eta:
                        forced_odd = True
                    elif r_parity != p_n_parity and r_km >= qk - lower_eta:
                        forced_odd = True
                else:
                    if r_parity == p_n_parity and r_km >= upper_eta:
                        forced_odd = True
                    elif r_parity != p_n_parity and r_km <= lower_eta:
                        forced_odd = True

                ones_in_band = count_ternary_ones_band(prefixes[m], m - left_n)
                require(
                    (ones_in_band % 2 == 1) == ((prefixes[m] - prefixes[left_n]) % 2 != 0),
                    f"prefix parity vs trit-1 count parity mismatch at m={m}, N={left_n}",
                )
                if forced_odd:
                    require(ones_in_band % 2 == 1, f"Parity-Carry false positive at k={k}, m={m}, N={left_n}")
                    require(ones_in_band >= 1, f"Parity-Carry failed to force trit 1 at k={k}, m={m}")
                    doubled_forced_odd_bands += 1
                doubled_checks += 1
            t_pow *= 3

    return single_scale_checks, parity_digit_checks, doubled_checks, doubled_forced_odd_bands


def verify_section_4_hyperbola_narrowing(p_rows, q_rows):
    """Exact verification of the 3^L cancellation r * u == 2(-1)^{k+1} s 3^N (mod Q_k)
    and narrowing counts along backward continuant intervals."""
    identity_checks = 0
    for k in range(2, 18):
        qk = q_rows[k]
        qk1 = q_rows[k + 1]
        pk = p_rows[k]
        re = q_rows[k - 1]
        # Find doubled scale mk for s=1
        mk = 0
        pow3 = 1
        while 2 * pow3 * 3 <= qk * qk1:
            pow3 *= 3
            mk += 1
        for left_n in (0, 2):
            if left_n >= mk:
                continue
            width_l = mk - left_n
            pow3_l = 3 ** width_l
            pow3_n = 3 ** left_n
            d_n = 2 * ((-1) ** (k + 1)) * pow3_n
            # u_true satisfies re * u_true == d_n (mod qk)
            u_true = (d_n * pow(re, -1, qk)) % qk
            require(u_true == (pow3_n * pk) % qk, f"u_true identity failed at k={k}, N={left_n}")
            a_u = (pow3_l * u_true) // qk
            a_direct = ((pow3_n * pow3_l * pk) // qk) % pow3_l
            require(a_u == a_direct, f"doubled suffix floor(3^L u / q) failed at k={k}, N={left_n}")
            identity_checks += 1

    # Exact survivor narrowing profile at k=5 (Q_5 = 18089, m_5 = 18) across backward depths m=0..4
    k = 5
    q = q_rows[k]
    q_next = q_rows[k + 1]
    mk = 0
    while 2 * (3 ** (mk + 1)) <= q * q_next:
        mk += 1
    pow3_mk = 3 ** mk
    d0 = 2 * ((-1) ** (k + 1))  # k=5 odd -> +2

    def in_lambda_minus(word_int, width):
        c1 = count_ternary_ones_band(word_int, width)
        if c1 == 0:
            return True
        if c1 > 1:
            return False
        # Unique 1 must be rightmost nonzero trit (borrow erases it)
        val = word_int
        for _ in range(width):
            rem = val % 3
            if rem == 1:
                return True
            if rem == 2:
                return False
            val //= 3
        return False

    narrowing_table = []
    for m_back in range(0, k):
        # Continuant matrix for a_{k-1}, ..., a_{k - m_back}
        mat_a, mat_b, mat_c, mat_h = 1, 0, 0, 1
        for t in range(k - 1, k - 1 - m_back, -1):
            a_t = 4 * t + 2
            # Multiply on right by [[0, 1], [1, a_t]]
            mat_a, mat_b = mat_b, mat_a + a_t * mat_b
            mat_c, mat_h = mat_h, mat_c + a_t * mat_h
        ep1 = Fraction(q * mat_b, mat_h)
        ep2 = Fraction(q * (mat_a + mat_b), mat_c + mat_h)
        low_ep = min(ep1, ep2)
        high_ep = max(ep1, ep2)
        # At m_back = k - 1, equal tail u=1 puts true r_e on ep2
        include_ep2 = (m_back == k - 1)

        unit_count = 0
        lambda_survivors = 0
        parity_locked_survivors = 0
        # p_0 = floor(e) = 2 (even -> parity 0)
        p0_parity = 0
        r_start = low_ep.__floor__() + 1
        r_stop = high_ep.__ceil__() - 1
        if include_ep2 and ep2.denominator == 1:
            if ep2 == high_ep:
                r_stop = int(ep2)
            else:
                r_start = int(ep2)
        for r in range(max(1, r_start), min(q - 1, r_stop) + 1):
            if math.gcd(r, q) != 1:
                continue
            unit_count += 1
            u = (d0 * pow(r, -1, q)) % q
            a_u = (pow3_mk * u) // q
            if in_lambda_minus(a_u, mk):
                lambda_survivors += 1
            # Parity-locked test: r_km = (3^mk * u) % q; A_k + r_km == 1 (mod 2) -> A_k == 1 - r_km (mod 2)
            r_km = (pow3_mk * u) % q
            a_parity = 1 - (r_km % 2)
            delta = 1 if (a_parity != p0_parity) else 0
            # For odd k=5, p_m = A_k - delta; also check archimedean borrow window when delta==1
            q_next_r = (4 * k + 2) * q + r
            upper_eta_r = (2 * pow3_mk + q_next_r - 1) // q_next_r
            arch_ok = (r_km < upper_eta_r) if (delta == 1) else True
            cand_suffix = (a_u - delta) % pow3_mk
            if arch_ok and count_ternary_ones_band(cand_suffix, mk) == 0:
                parity_locked_survivors += 1
        narrowing_table.append((m_back, unit_count, lambda_survivors, parity_locked_survivors))

    # At full backward depth m_back = 4, only the true predecessor r_e = Q_4 = 1001 survives,
    # and since e already has ternary 1s before m_5 = 18, 0 omitting survivors remain.
    require(narrowing_table[-1] == (4, 1, 0, 0), f"unexpected full-depth row at k=5: {narrowing_table[-1]}")
    return identity_checks, narrowing_table


def verify_section_5_binary_tate_and_involution(q_rows):
    # 1. Exact involution root valuation laws for tau = +-1 and tau = +-Q_l
    involution_checks = 0
    for k in range(4, len(q_rows)):
        qk = q_rows[k]
        rho = k % 4
        if rho == 0:
            require(v_p(qk - 1, 2) == 1 + v_p(k, 2), f"v_2(Q_k - 1) failed at k={k}")
        elif rho == 1:
            require(v_p(qk - 1, 2) == 1 + v_p(k - 1, 2), f"v_2(Q_k - 1) failed at k={k}")
        elif rho == 2:
            require(v_p(qk + 1, 2) == 1 + v_p(k + 2, 2), f"v_2(Q_k + 1) failed at k={k}")
        else:
            require(v_p(qk + 1, 2) == 1 + v_p(k + 1, 2), f"v_2(Q_k + 1) failed at k={k}")
        involution_checks += 1

        # Also check negative-index reflection v_2(Q_k + Q_l) = 1 + v_2(k + 1 + l) whenever k + l == 3 (mod 4)
        for l in range(0, min(16, len(q_rows))):
            if (k + l) % 4 == 3:
                require(
                    v_p(qk + q_rows[l], 2) == 1 + v_p(k + 1 + l, 2),
                    f"involution isometry v_2(Q_k + Q_l) failed at k={k}, l={l}",
                )
                involution_checks += 1
            if k != l and (k % 4 == l % 4):
                require(
                    v_p(qk - q_rows[l], 2) == 1 + v_p(k - l, 2),
                    f"same-class isometry v_2(Q_k - Q_l) failed at k={k}, l={l}",
                )
                involution_checks += 1

    # 2. Verify linear Tate coefficient valuation bound v_2(c_{rho, m}^{(r)}) >= m + 1
    #    and exact cancellation v_2(c_{rho, 1}) = 3, v_2(c_{rho, 2}) >= 4
    tate_coeff_checks = 0
    for rho in range(4):
        for m in range(1, 13):
            # Sum r up to 30 (for r > 2m, v_2 >= floor(r/2) + s_2(r), so r <= 30 is exact mod 2^16)
            coeff_sum = Fraction(0, 1)
            for r in range(1, 31):
                # Expand prod_{j=0}^{2r-1} (4t + rho + r - j) in powers of t up to m
                poly = [1]
                for j in range(2 * r):
                    const_term = rho + r - j
                    nxt = [0] * (min(len(poly), m) + 1)
                    for deg, val in enumerate(poly):
                        if deg <= m:
                            nxt[deg] += val * const_term
                        if deg + 1 <= m:
                            nxt[deg + 1] += val * 4
                    poly = nxt
                if m < len(poly) and poly[m] != 0:
                    term = Fraction(((-1) ** r) * poly[m], math.factorial(r))
                    # Check individual summand bound v_2(num) - v_2(den)
                    v2_term = v_p(term.numerator, 2) - v_p(term.denominator, 2)
                    if m >= 3:
                        require(v2_term >= m + 1, f"Tate summand bound failed at rho={rho}, m={m}, r={r}")
                    coeff_sum += term
                    tate_coeff_checks += 1
            require(coeff_sum.denominator % 2 == 1, "even denominator in Z_2 coefficient")
            v2_total = v_p(coeff_sum.numerator, 2) if coeff_sum.numerator != 0 else 999
            if m == 1:
                require(v2_total == 3, f"v_2(c_{{rho,1}}) != 3 at rho={rho}: got {v2_total}")
            elif m == 2:
                require(v2_total >= 4, f"v_2(c_{{rho,2}}) < 4 at rho={rho}: got {v2_total}")
            else:
                require(v2_total >= m + 1, f"v_2(c_{{rho,m}}) < m+1 at rho={rho}, m={m}: got {v2_total}")

    # 3. Constructive verification of the Tate-Algebra Blindness Countermodel (Theorem 5.3):
    #    Geometric odd schedule n_i = 3^i (1 <= i <= 6), precisions G_i = 6 * 3^{i-1} + 2,
    #    constructing f_tilde(t) = sum c_m t^m with c_0=1, c_1=8, v_2(c_2)>=4, v_2(c_m)>=m+1
    #    such that centered residue beta'_i of f_tilde(n_i) mod 2^{G_i} satisfies |beta'_i| < 2^{G_{i-1}-1}.
    n_sched = [3 ** i for i in range(1, 7)]
    g_sched = [4] + [6 * (3 ** (i - 1)) + 2 for i in range(1, 7)]
    max_deg = g_sched[-1]
    c_tate = [0] * (max_deg + 1)
    c_tate[0] = 1
    c_tate[1] = 8
    betas = []

    for i in range(1, len(g_sched)):
        ni = n_sched[i - 1]
        g_prev = g_sched[i - 1]
        g_curr = g_sched[i]
        # Evaluate current polynomial up to g_prev - 2
        s_val = 0
        ni_pow = 1
        for m in range(g_prev - 1):
            s_val += c_tate[m] * ni_pow
            ni_pow *= ni
        mod_prev = 1 << g_prev
        rem = s_val % mod_prev
        beta_i = rem - mod_prev if rem >= (mod_prev // 2) else rem
        require(abs(beta_i) < (1 << (g_prev - 1)), f"centered residue out of range at stage {i}")
        require((beta_i - s_val) % mod_prev == 0, "centered residue congruence mismatch")
        w_i = (beta_i - s_val) // mod_prev

        m_star = g_prev - 1
        span_bits = g_curr - g_prev
        mod_span = 1 << span_bits
        inv_ni_m = pow(ni ** m_star, -1, mod_span)
        u_star = (w_i * inv_ni_m) % mod_span
        c_tate[m_star] = (1 << g_prev) * u_star
        if c_tate[m_star] != 0:
            require(v_p(c_tate[m_star], 2) >= m_star + 1, f"Tate valuation violated at m={m_star}")
        betas.append((ni, g_prev, g_curr, beta_i))

    # Re-verify full constructed polynomial simultaneously at all stages and check global isometry on [0, 80]
    def eval_tate(t_val):
        acc = 0
        tp = 1
        for m, cm in enumerate(c_tate):
            if cm != 0:
                acc += cm * tp
            tp *= t_val
        return acc

    for ni, g_prev, g_curr, beta_i in betas:
        full_val = eval_tate(ni)
        require((full_val - beta_i) % (1 << g_curr) == 0, f"Tate countermodel stage congruence broke at n={ni}")
        require(abs(beta_i) < (1 << (g_prev - 1)), f"Tate countermodel height broke at n={ni}")

    isometry_pairs = 0
    for t1 in range(45):
        v1 = eval_tate(t1)
        for t2 in range(t1 + 1, 45):
            v2 = eval_tate(t2)
            require(v_p(v2 - v1, 2) == 3 + v_p(t2 - t1, 2), f"Tate countermodel isometry failed at ({t1},{t2})")
            isometry_pairs += 1

    return involution_checks, tate_coeff_checks, len(betas), isometry_pairs


def main():
    p_rows, q_rows = pade_recurrence_rows(95)
    e_low, e_high = euler_enclosure(520)
    prefixes = certified_floor_pow3_e(420, e_low, e_high)

    n_mahler, n_bridge = verify_section_1_factorial_and_mahler(p_rows, q_rows)
    (
        n_period,
        zero_free_primes,
        exact_one_count,
        min_ratio_k,
        min_ratio_val,
        witness_rej,
    ) = verify_section_2_prime_periodicity_and_surrogates(p_rows, q_rows)
    (
        n_single,
        n_parity_trit,
        n_doubled,
        n_forced_odd,
    ) = verify_section_3_actual_quotient_and_parity_lock(p_rows, q_rows, prefixes, e_low, e_high)
    n_hyp, narrowing_table = verify_section_4_hyperbola_narrowing(p_rows, q_rows)
    n_inv, n_tate_coeff, n_stages, n_iso_pairs = verify_section_5_binary_tate_and_involution(q_rows)

    print("PHASE 68 WORKSTREAM A (NATIVE) EXACT CERTIFICATE")
    print(f"1. Signed factorial & Mahler-Bessel rows checked: {n_mahler}; Taylor partial-sum bridge identities: {n_bridge}")
    print(f"2. Prime periodicity/reflection checks (p < 100): {n_period}")
    print(f"   Zero-free primes p < 95 (p never divides Q_k for any k >= 0): {zero_free_primes}")
    print(
        f"   Coprime factorial modulus M_{{k,1}} (2 <= k <= 60): gcd(k!, Q_k^infty) == 1 on {exact_one_count}/59 rows; "
        f"min bit-length ratio = {min_ratio_val.numerator}/{min_ratio_val.denominator} at k={min_ratio_k}"
    )
    for label, r5, p5, p10_d, p16, r16 in witness_rej:
        print(
            f"   Phase67 T2 witness k=10 [{label}] rejected: "
            f"r mod 5={r5} (true 4), p mod 5={p5} (true 1), p mod 10={p10_d} (true 1), "
            f"p mod 16={p16} (true 3), r mod 16={r16} (true 1)"
        )
    print(
        f"3. Actual-quotient floor/determinant checks: {n_single}; "
        f"single-step parity trit-1 equivalences: {n_parity_trit}"
    )
    print(
        f"   Doubled-scale Parity-Carry band tests: {n_doubled} "
        f"(certified odd trit-1 count directly from remainder parity/size on {n_forced_odd} bands)"
    )
    print(f"4. Doubled-scale 3^L hyperbola cancellation identities checked: {n_hyp}")
    print("   Backward continuant narrowing at k=5 (Q_5=18089, m_5=18): (m_back, units, Lambda_-, parity_locked)")
    for row in narrowing_table:
        print(f"     {row}")
    print(
        f"5. Binary A4 involution valuation checks: {n_inv}; Tate summand checks: {n_tate_coeff}; "
        f"Tate blindness countermodel stages: {n_stages}; global isometry pairs: {n_iso_pairs}"
    )
    print("ALL CHECKS PASSED (ZERO FLOATS, ZERO ASSERTS)")


if __name__ == "__main__":
    sys.exit(main())
