"""Phase 49, Lane D: Exact consecutive-gap linear-shift recurrence, bounded-gap
digit/pair occurrence, and sharp two-gap obstructions for alpha_{3,5} in base 6.

Exact integer arithmetic only (no floats, no true division, no assert).
Produces byte-identical stdout and exit code 0 under both `python` and `python -O`.
"""


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def to_base6(x, length):
    digits = []
    cur = x
    for _ in range(length):
        digits.append(cur % 6)
        cur //= 6
    check(cur == 0, "to_base6 overflow")
    return digits


def from_base6(digits):
    val = 0
    pw = 1
    for d in digits:
        val += d * pw
        pw *= 6
    return val


def compute_level(k):
    q = 5 ** k
    A = 1
    for i in range(1, k):
        qi = 5 ** i
        A = 1 + 5 * (3 ** (4 * qi)) * A
    D = q * (3 ** q)
    s = 0
    p6 = 1
    while p6 < D:
        p6 *= 6
        s += 1
    g = q - s
    rho = (pow(2, q, q) * (A % q)) % q
    mod6 = 6 ** g
    # N_k = floor(2^q * A_k / q) = (2^q * A_k - rho) // q
    # Modulo 6^g, since A_k == 1 mod 3^g and 2^q == 0 mod 2^g (for k >= 2, and A_1 = 1):
    xi = ((pow(2, q, mod6) - rho) * pow(q, -1, mod6)) % mod6
    return {
        "k": k,
        "q": q,
        "A": A,
        "D": D,
        "s": s,
        "g": g,
        "rho": rho,
        "xi": xi,
    }


def C_exact(m, k):
    """Return C_{m, k} = 5^{-k} * (2^{5^{k+1}} - 2^{5^k}) mod 6^m for 5^k >= m."""
    check(5 ** k >= m, "5^k must be >= m")
    mod6 = 6 ** m
    mod2 = 2 ** m
    mod3 = 3 ** m
    ord3 = 2 * (3 ** (m - 1))
    e1 = pow(5, k, ord3)
    e2 = (e1 * 5) % ord3
    v3 = (pow(2, e2, mod3) - pow(2, e1, mod3)) % mod3
    # CRT: 0 mod 2^m and v3 mod 3^m
    val = mod2 * ((v3 * pow(mod2, -1, mod3)) % mod3)
    inv5k = pow(5, -k, mod6)
    return (val * inv5k) % mod6


def C_slice(r, m, k):
    """Return floor(C_{r+m, k} / 6^r), the m-digit base-6 slice at offset r."""
    return C_exact(r + m, k) // (6 ** r)


def phi_quintic(w, q, rho_in, rho_out, inv5q, mod6):
    y = (q * w + rho_in) % mod6
    return ((pow(y, 5, mod6) - rho_out) * inv5q) % mod6


def section_1_baseline_and_identities():
    print("=== SECTION 1: EXACT BASELINE & LINEAR-SHIFT IDENTITIES (k=1..5) ===")
    levels = {k: compute_level(k) for k in range(1, 6)}

    for k in range(1, 5):
        L = levels[k]
        q, A, s, g, rho, xi = L["q"], L["A"], L["s"], L["g"], L["rho"], L["xi"]
        # Tail guard: 12 * 6^q < 5 * 3^{5q} guarantees 6^q * (x - P_k) < 1/q
        check(12 * (6 ** q) < 5 * (3 ** (5 * q)), f"tail guard failed at k={k}")
        # Check exact A_k mod q = (q - 1) // 4 and A_k == 1 mod 3^{4q/5} (k >= 2)
        check(A % q == (q - 1) // 4, f"A_k mod q mismatch at k={k}")
        if k >= 2:
            check((A - 1) % (3 ** (4 * q // 5)) == 0, f"A_k == 1 mod 3^(4q/5) failed at k={k}")
        # Check rho_k = (-2^{q-2}) mod q and 16*rho_k^2 + 1 == 0 mod q
        rho_formula = (-pow(2, q - 2, q)) % q
        check(rho == rho_formula, f"rho formula mismatch at k={k}")
        check((16 * rho * rho + 1) % q == 0, f"quadratic 5-adic equation failed at k={k}")
        # Direct check that N_k mod 6^g == xi using exact integer division (for k <= 4)
        N_k = (pow(2, q) * A) // q
        check(N_k % (6 ** g) == xi, f"N_k mod 6^g != xi at k={k}")
        # Direct check against P_{k+1} digits on [s, q)
        L_next = levels[k + 1]
        q_next, A_next, D_next = L_next["q"], L_next["A"], L_next["D"]
        # floor(6^q * P_{k+1}) = (6^q * A_{k+1}) // D_{k+1}
        N_next_at_q = ((6 ** q) * A_next) // D_next
        check(N_next_at_q == N_k, f"P_{{k+1}} and P_k floors differ at q_{k}")
        # Check rho_{k+1} = rho_k + a_k * q_k with a_k in 0..4
        diff_rho = L_next["rho"] - rho
        check(diff_rho % q == 0, f"rho_{{k+1}} != rho_k mod q at k={k}")
        ak = diff_rho // q
        check(0 <= ak <= 4, f"a_k out of range at k={k}: {ak}")
        # Check last-digit sum law d_1(k) + d_1(k+1) == a_k (mod 6)
        d1 = xi % 6
        d1_next = L_next["xi"] % 6
        check((d1 + d1_next) % 6 == ak, f"d1 sum law failed at k={k}")
        # Full-gap linear-shift identity holds for ALL k >= 1 (since A_1 = 1 and 5^k >= g_k)
        mod6 = 6 ** g
        C_full = C_exact(g, k)
        lhs = (5 * L_next["xi"]) % mod6
        rhs = (xi - ak + C_full) % mod6
        check(lhs == rhs, f"full-gap linear-shift identity failed at k={k}")
        if k >= 2:
            # Also verify carry-coupled offset-r identity for every r in 0..g-6
            m_win = 6
            mod6_w = 6 ** m_win
            for r in range(0, g - m_win + 1):
                vk = (xi // (6 ** r)) % mod6_w
                vk1 = (L_next["xi"] // (6 ** r)) % mod6_w
                uk = xi % (6 ** r)
                uk1 = L_next["xi"] % (6 ** r)
                c_low = C_full % (6 ** r)
                c_mid = (C_full // (6 ** r)) % mod6_w
                num = uk - 5 * uk1 - ak + c_low
                check(num % (6 ** r) == 0, f"carry divisibility failed at k={k}, r={r}")
                kappa = num // (6 ** r)
                check(-4 <= kappa <= 1, f"carry out of [-4,1] at k={k}, r={r}: {kappa}")
                check((5 * vk1) % mod6_w == (vk + kappa + c_mid) % mod6_w,
                      f"offset-r identity failed at k={k}, r={r}")
        d_list = to_base6(xi, g)
        hist = [d_list.count(d) for d in range(6)]
        print(f"k={k}: q={q}, s={s}, g={g}, rho={rho}, a_k={ak}, d1={d1}, hist={hist}, full_shift_ok=True")

    # Verify exact minimal periods P(m) for m = 1..8 and period P(10) = 4374
    for m in range(1, 9):
        P_exp = 1 if m <= 3 else 2 * (3 ** (m - 3))
        check(C_exact(m, 2 + P_exp) == C_exact(m, 2), f"period {P_exp} failed at m={m}")
        if m <= 3:
            c_ref = C_exact(m, 2)
            for kk in range(1, 21):
                if 5 ** kk >= m:
                    check(C_exact(m, kk) == c_ref, f"constancy failed at m={m}, k={kk}")
        else:
            for div in (P_exp // 2, P_exp // 3):
                all_eq = all(C_exact(m, 2 + j + div) == C_exact(m, 2 + j) for j in range(P_exp))
                check(not all_eq, f"non-minimal period at m={m}, divisor={div}")
    check(C_exact(3, 2) == 192, "C_{3,k} should be 192")
    P10 = 2 * (3 ** 7)
    check(P10 == 4374, "P(10) mismatch")
    for j in range(20):
        check(C_exact(10, 3 + j + P10) == C_exact(10, 3 + j), f"P(10) periodicity failed at j={j}")
    print("Minimal periods verified for m=1..8 (P(1..3)=1 with C_{3,k}=192; P(m)=2*3^(m-3) for m=4..8); period P(10)=4374 checked on 20 shifts.")
    return levels


def section_2_twogap_obstructions_and_countermodels(levels):
    print("\n=== SECTION 2: SHARP TWO-GAP OBSTRUCTIONS & COUNTERMODEL CHECKS ===")
    # 2A: Exhaustive Triangular Skeleton-Shift Lemma verification on k=2 (g=7, all 3^7=2187 fibre elements)
    L2, L3 = levels[2], levels[3]
    q2, g2, rho2, xi2 = L2["q"], L2["g"], L2["rho"], L2["xi"]
    rho3 = L3["rho"]
    mod6_2 = 6 ** g2
    mod2_2 = 2 ** g2
    mod3_2 = 3 ** g2
    inv5q2 = pow(5 * q2, -1, mod6_2)

    unit_shift_checks = 0
    for t in range(mod3_2):
        w = (xi2 % mod2_2) + mod2_2 * t
        y = (q2 * w + rho2) % mod6_2
        if y % 3 == 0:
            continue
        w_out = phi_quintic(w, q2, rho2, rho3, inv5q2, mod6_2)
        d_in = to_base6(w, g2)
        d_out = to_base6(w_out, g2)
        # For each j = 2..g2 (0-indexed pos = 1..g2-1), increment c_pos by +1 mod 3
        for pos in range(1, g2):
            c_in = d_in[pos] // 2
            p_in = d_in[pos] % 2
            c_in_next = (c_in + 1) % 3
            d_alt = list(d_in)
            d_alt[pos] = p_in + 2 * c_in_next
            # Only digits 0..pos matter mod 6^{pos+1}
            mod_p = 6 ** (pos + 1)
            w_alt_low = from_base6(d_alt[:pos + 1])
            inv5q_p = pow(5 * q2, -1, mod_p)
            w_alt_out = phi_quintic(w_alt_low, q2, rho2, rho3, inv5q_p, mod_p)
            d_alt_out_pos = (w_alt_out // (6 ** pos)) % 6
            check(d_alt_out_pos % 2 == d_out[pos] % 2, "parity mismatch in skeleton shift")
            c_out = d_out[pos] // 2
            c_alt_out = d_alt_out_pos // 2
            check((c_alt_out - c_out) % 3 == 1, f"skeleton shift != +1 at t={t}, pos={pos}")
            unit_shift_checks += 1
    print(f"Triangular Skeleton-Shift Lemma verified exhaustively on k=2 unit locus: {unit_shift_checks} checks.")

    # 2B: Exact j=1 involution classification for k=2..12 & explicit full-gap/depth-1 quintic two-gap witnesses
    blocked_summary = []
    for k in range(2, 13):
        q = 5 ** k
        rho = (-pow(2, q - 2, q)) % q
        rho_n = (-pow(2, 5 * q - 2, 5 * q)) % (5 * q)
        ak = (rho_n - rho) // q
        d1 = (((-1) ** k) * (2 - rho)) % 6
        d1_n = (((-1) ** (k + 1)) * (2 - rho_n)) % 6
        p1, p2 = d1 % 2, d1_n % 2
        # Formula: c1_star = (p1 + (-1)^k * rho) mod 3, sigma = (p1 + p2 - ak) mod 3, c_fix = (-sigma) mod 3
        c1_star = (p1 + ((-1) ** k) * rho) % 3
        sigma = (p1 + p2 - ak) % 3
        c_fix = (-sigma) % 3
        unit_pairs = []
        for c1 in range(3):
            y = (q * (p1 + 2 * c1) + rho) % 3
            if y == 0:
                check(c1 == c1_star, "c1_star mismatch")
                continue
            c2 = (sigma - c1) % 3
            check((5 * q * (p2 + 2 * c2) + rho_n) % 3 == y, "j=1 involution formula mismatch")
            unit_pairs.append((c1, c2))
        blocked = [cf for cf in range(3) if not any(c1 != cf and c2 != cf for c1, c2 in unit_pairs)]
        if c1_star == c_fix:
            expected_blocked = sorted(x for x in range(3) if x != c_fix)
        else:
            expected_blocked = []
        check(blocked == expected_blocked, f"j=1 blocked classification mismatch at k={k}")
        blocked_summary.append((k, blocked))
    print(f"j=1 quintic involution classification verified for k=2..12: blocked_skels={blocked_summary}")

    # Construct explicit two-gap quintic omitting unit pairs at k=2,3,4 (r=0 when unblocked, r=1 always!)
    def build_quintic_twogap(k, forb_skel, r_freeze):
        Lk, Lkn = levels[k], levels[k + 1]
        qk, gk, rhok, xik = Lk["q"], Lk["g"], Lk["rho"], Lk["xi"]
        rhokn = Lkn["rho"]
        # Greedy LSB-to-MSB construction using Triangular Skeleton-Shift Lemma
        w = 0
        for j in range(1, gk + 1):
            mod6 = 6 ** j
            mod2 = 2 ** j
            step6 = 6 ** (j - 1)
            inv5q = pow(5 * qk, -1, mod6)
            target2 = xik % mod2
            diff2 = (target2 - w) % mod2
            check(diff2 % (2 ** (j - 1)) == 0, "dyadic invariant failed")
            p = (diff2 // (2 ** (j - 1))) % 2
            chosen = None
            if j <= r_freeze:
                d_true = (xik // step6) % 6
                check(d_true % 2 == p, "true parity mismatch")
                chosen = w + d_true * step6
            else:
                for c in range(3):
                    if c == forb_skel:
                        continue
                    cand = w + (p + 2 * c) * step6
                    if j == 1 and (qk * cand + rhok) % 3 == 0:
                        continue
                    out_cand = phi_quintic(cand, qk, rhok, rhokn, inv5q, mod6)
                    d_out = (out_cand // step6) % 6
                    if d_out // 2 != forb_skel:
                        chosen = cand
                        break
            check(chosen is not None, f"quintic two-gap construction failed at k={k}, j={j}")
            w = chosen
        mod6_full = 6 ** gk
        w_out = phi_quintic(w, qk, rhok, rhokn, pow(5 * qk, -1, mod6_full), mod6_full)
        # Verify full dyadic match, unit mod 3, and omission on [r_freeze, gk)
        check((qk * w + rhok) % (2 ** gk) == 0, "w dyadic match failed")
        check((5 * qk * w_out + rhokn) % (2 ** gk) == 0, "w_out dyadic match failed")
        check((qk * w + rhok) % 3 != 0, "w unit mod 3 failed")
        d_in = to_base6(w, gk)
        d_out = to_base6(w_out, gk)
        for pos in range(r_freeze, gk):
            check(d_in[pos] // 2 != forb_skel, "input failed omission")
            check(d_out[pos] // 2 != forb_skel, "output failed omission")
        return w, w_out

    for k in (2, 3, 4):
        for skel in (0, 1, 2):
            # r=1 ALWAYS works for every k and every skeleton!
            build_quintic_twogap(k, skel, 1)
            # r=0 works for all skels at k=2,3 and for skel=1 ({2,3}) at k=4
            if k in (2, 3) or skel == 1:
                build_quintic_twogap(k, skel, 0)
    print("Explicit two-gap quintic omitting unit pairs (to common depth g_k) verified at k=2,3,4 (r=0 where unblocked, r=1 always).")

    # Verify three-gap unit quintic extinction at k=3 (depths 1, 6, 1 for {0,1}, {2,3}, {4,5})
    L3, L4, L5 = levels[3], levels[4], levels[5]
    q3, g3, rho3, xi3 = L3["q"], L3["g"], L3["rho"], L3["xi"]
    q4, rho4, rho5 = L4["q"], L4["rho"], L5["rho"]
    threegap_depths = []
    for forb_skel in (0, 1, 2):
        frontier = [0]
        extinct_j = None
        for j in range(1, g3 + 1):
            mod6 = 6 ** j
            mod2 = 2 ** j
            step6 = 6 ** (j - 1)
            inv5q3 = pow(5 * q3, -1, mod6)
            inv5q4 = pow(5 * q4, -1, mod6)
            target2 = xi3 % mod2
            nxt = []
            for w_prev in frontier:
                diff2 = (target2 - w_prev) % mod2
                check(diff2 % (2 ** (j - 1)) == 0, "3-gap dyadic invariant failed")
                p = (diff2 // (2 ** (j - 1))) % 2
                for c in range(3):
                    if c == forb_skel:
                        continue
                    w = w_prev + (p + 2 * c) * step6
                    if j == 1 and (q3 * w + rho3) % 3 == 0:
                        continue
                    w1 = phi_quintic(w, q3, rho3, rho4, inv5q3, mod6)
                    if ((w1 // step6) % 6) // 2 == forb_skel:
                        continue
                    w2 = phi_quintic(w1, q4, rho4, rho5, inv5q4, mod6)
                    if ((w2 // step6) % 6) // 2 == forb_skel:
                        continue
                    nxt.append(w)
            frontier = nxt
            if not frontier:
                extinct_j = j
                break
        check(extinct_j is not None, f"3-gap quintic did not extinguish at k=3, skel={forb_skel}")
        threegap_depths.append(extinct_j)
    check(threegap_depths == [1, 6, 1], f"unexpected 3-gap extinction depths: {threegap_depths}")
    print(f"Three-gap unit quintic extinction at k=3 verified: depths={threegap_depths} for forbidden pairs {{0,1}}, {{2,3}}, {{4,5}}.")

    # 2C: Sharp Two-Gap Linear-Shift Obstruction: check >= 2 solutions per residue mod 6 for all 3 pairs,
    # and construct explicit full-gap (m = g_k) two-gap solutions at k=2,3,4!
    pairs_info = [("{4,5}", {4, 5}, [0, 1, 2, 3]), ("{0,1}", {0, 1}, [2, 3, 4, 5]), ("{2,3}", {2, 3}, [0, 1, 4, 5])]
    for name, forb, allowed_d in pairs_info:
        counts = [0] * 6
        for x in allowed_d:
            for y in allowed_d:
                counts[(5 * y - x) % 6] += 1
        check(min(counts) >= 2 and sum(counts) == 16, f"2-gap linear-shift counts failed for {name}: {counts}")
        # Construct explicit full-gap (m = g_k) solution (w0, w1) for k=2,3,4 using actual a_k and C_{g_k, k}
        for k in (2, 3, 4):
            Lk, Lkn = levels[k], levels[k + 1]
            g = Lk["g"]
            ak = (Lkn["rho"] - Lk["rho"]) // Lk["q"]
            C_full = C_exact(g, k)
            target = (C_full - ak) % (6 ** g)
            w0_digits = []
            w1_digits = []
            w0_val = 0
            w1_val = 0
            for j in range(g):
                pw = 6 ** j
                mod_j1 = 6 ** (j + 1)
                # Need 5*(w1_val + y*pw) - (w0_val + x*pw) == target (mod 6^{j+1})
                rem = (target - (5 * w1_val - w0_val)) % mod_j1
                check(rem % pw == 0, "linear-shift induction invariant failed")
                need = (rem // pw) % 6
                found = None
                for x in allowed_d:
                    for y in allowed_d:
                        if (5 * y - x) % 6 == need:
                            found = (x, y)
                            break
                    if found is not None:
                        break
                check(found is not None, "no digit pair found")
                x, y = found
                w0_digits.append(x)
                w1_digits.append(y)
                w0_val += x * pw
                w1_val += y * pw
            check((5 * w1_val - w0_val) % (6 ** g) == target, "2-gap full-depth linear-shift witness failed")
            check(all(d not in forb for d in w0_digits) and all(d not in forb for d in w1_digits), "omission failed")
    print("Sharp Two-Gap Linear-Shift Obstruction verified: >=2^m solutions for all 3 pairs; full-gap witnesses checked at k=2,3,4.")

    # 2D: Countermodel checks vs GF-453 / BA-220
    # (i) Single-level r=0 translate at k=3 (holding true next gap xi_4 fixed) breaks (3) mod 6^5 when 3^5 does not divide z_3
    L3, L4 = levels[3], levels[4]
    z_test = 1  # nontrivial r=0 translate: xi'_3 = (xi_3 + 2^{q_3} * z_test) mod 6^{g_3}
    xi3_pert = (L3["xi"] + pow(2, L3["q"], 6 ** L3["g"]) * z_test) % (6 ** L3["g"])
    a3 = (L4["rho"] - L3["rho"]) // L3["q"]
    mod6_5 = 6 ** 5
    check((5 * L4["xi"]) % mod6_5 != (xi3_pert - a3 + C_exact(5, 3)) % mod6_5,
          "single-level r=0 translate should violate mod 6^5 linear-shift identity against true xi_4")
    # (ii) Two independently translated r=0 rows CAN preserve a single edge (3) mod 6^5 while both fail depth-5 match:
    # z_3 = 3, z_4 = 42 give errors e_3 = 4416, e_4 = 7104 (mod 7776), both units mod 3, both != 0 mod 3^5, yet 5*e_4 == e_3 (mod 7776).
    z3_pair, z4_pair = 3, 42
    e3_pair = (pow(2, L3["q"], mod6_5) * z3_pair) % mod6_5
    e4_pair = (pow(2, L4["q"], mod6_5) * z4_pair) % mod6_5
    check(e3_pair == 4416 and e4_pair == 7104, "two-row error values mismatch")
    check((L3["A"] + L3["q"] * z3_pair) % 3 != 0 and (L4["A"] + L4["q"] * z4_pair) % 3 != 0,
          "two-row numerators should remain units mod 3")
    check(z3_pair % (3 ** 5) != 0 and z4_pair % (3 ** 5) != 0, "both rows should violate depth-5 match")
    check((5 * e4_pair - e3_pair) % mod6_5 == 0, "two-row single-edge preservation failed")
    xi3_two = (L3["xi"] + e3_pair) % mod6_5
    xi4_two = (L4["xi"] + e4_pair) % mod6_5
    check((5 * xi4_two) % mod6_5 == (xi3_two - a3 + C_exact(5, 3)) % mod6_5,
          "two-row translated edge congruence failed")
    # (iii) Fixed freeze depth r=10 translate at k=3 preserves mod 6^{10} linear-shift identity while changing digits above position 10
    r_fix = 10
    xi3_r10 = (L3["xi"] + pow(2, L3["q"], 6 ** L3["g"]) * (3 ** r_fix) * z_test) % (6 ** L3["g"])
    mod6_10 = 6 ** 10
    check((5 * L4["xi"]) % mod6_10 == (xi3_r10 - a3 + C_exact(10, 3)) % mod6_10,
          "GF-453(a) r=10 translate should preserve mod 6^{10} linear-shift identity")
    check(xi3_r10 != L3["xi"], "GF-453(a) r=10 translate should differ from true gap")
    print("Countermodel checks vs GF-453 / BA-220 verified (single-row r=0 breaks mod 6^5; two-row z3=3,z4=42 preserves single edge; r=10 preserves mod 6^10).")


def section_3_all_phase_pairs():
    print("\n=== SECTION 3: ALL-PHASE BOUNDED-GAP CERTIFICATES FOR DIGIT PAIRS (m=5,6,7) ===")
    pairs = [("{4,5}", {4, 5}), ("{0,1}", {0, 1}), ("{2,3}", {2, 3})]
    results = {}
    for m in (5, 6, 7):
        P = 2 * (3 ** (m - 3))
        mod6 = 6 ** m
        inv5 = pow(5, -1, mod6)
        R = (mod6 - 1) // 5  # equals -inv5 mod 6^m
        check((5 * (mod6 - R)) % mod6 == 1, "R = -5^{-1} mod 6^m check failed")
        Cs = [C_exact(m, 2 + j) for j in range(P)]
        check(C_exact(m, 2 + P) == Cs[0], f"period check failed at m={m}")

        for name, forb in pairs:
            # Build fast bytearray lookup table for allowed residues mod 6^m
            is_ok = bytearray(mod6)
            allowed = []
            def gen(idx, cur, pw):
                if idx == m:
                    is_ok[cur] = 1
                    allowed.append(cur)
                    return
                for d in range(6):
                    if d not in forb:
                        gen(idx + 1, cur + d * pw, pw * 6)
            gen(0, 0, 1)
            check(len(allowed) == 4 ** m, "allowed count mismatch")

            max_step = 0
            worst_p = -1
            for p0 in range(P):
                S = allowed
                step = 0
                while S:
                    c = Cs[(p0 + step) % P]
                    nxt = set()
                    for w in S:
                        x = ((w + c) * inv5) % mod6
                        for _ in range(5):
                            if is_ok[x]:
                                nxt.add(x)
                            x += R
                            if x >= mod6:
                                x -= mod6
                    S = nxt
                    step += 1
                    check(step <= 30, f"did not terminate at m={m}, {name}, p0={p0}")
                if step > max_step:
                    max_step = step
                    worst_p = p0
            results[(m, name)] = (P, max_step, worst_p)
            print(f"m={m} (P={P:3d}), omit {name}: max_consec_avoid={max_step:2d} (worst phase {worst_p:3d}) => hit in every {max_step + 1:2d} consec gaps (all k>=2)")

    # Negative control at m=5 with C=0: fixed point must survive!
    m_nc = 5
    mod6_nc = 6 ** m_nc
    inv5_nc = pow(5, -1, mod6_nc)
    R_nc = (mod6_nc - 1) // 5
    for name, forb, fp, a_fp in [("{4,5}", {4, 5}, 0, 0), ("{0,1}", {0, 1}, mod6_nc - 1, 4), ("{2,3}", {2, 3}, 0, 0)]:
        check(all(d not in forb for d in to_base6(fp, m_nc)), "neg control fp not allowed")
        check(((fp - a_fp) * inv5_nc) % mod6_nc == fp, f"neg control C=0 fixed point failed for {name}")
    print("Negative control (C=0 fixed points w=0 and w=6^m-1) verified for all 3 pairs.")
    return results


def is_allowed_single(x, m, d_forb):
    cur = x
    for _ in range(m):
        if cur % 6 == d_forb:
            return False
        cur //= 6
    return True


def section_4_single_digits_syndetic():
    print("\n=== SECTION 4: SYNDETIC OCCURRENCE CERTIFICATES FOR ALL 6 SINGLE DIGITS (m=10, k0=3) ===")
    P10 = 2 * (3 ** 7)  # 4374
    k0 = 3  # g_3 = 45 >= 10, so valid for ALL k = 3 + 4374*n (n >= 0)!
    schedule = [(6, 8), (7, 10), (8, 12), (9, 25), (10, 90)]

    for d_forb in range(6):
        m = 6
        S = set()
        def gen(idx, cur, pw):
            if idx == m:
                S.add(cur)
                return
            for d in range(6):
                if d != d_forb:
                    gen(idx + 1, cur + d * pw, pw * 6)
        gen(0, 0, 1)
        check(len(S) == 5 ** 6, "initial S size mismatch")

        t = 0
        killed_m = None
        killed_t = None
        for target_m, steps in schedule:
            while m < target_m:
                pw = 6 ** m
                S = {x + d * pw for x in S for d in range(6) if d != d_forb}
                m += 1
            mod6 = 6 ** m
            inv5 = pow(5, -1, mod6)
            R = (mod6 - 1) // 5
            for _ in range(steps):
                c = C_exact(m, k0 + t)
                nxt = set()
                for w in S:
                    x = ((w + c) * inv5) % mod6
                    for _a in range(5):
                        if is_allowed_single(x, m, d_forb):
                            nxt.add(x)
                        x += R
                        if x >= mod6:
                            x -= mod6
                S = nxt
                t += 1
                if not S:
                    killed_m = m
                    killed_t = t
                    break
            if killed_t is not None:
                break
        check(killed_t is not None and killed_m == 10, f"single digit d={d_forb} not killed at m=10")
        uniform_gap = P10 + killed_t
        print(f"Single digit d={d_forb}: killed at m={killed_m}, steps t={killed_t:3d} (starting k=3 mod {P10}) => uniform bounded gap <= {uniform_gap}")

    # Negative control: with C=0, w=0 (a=0) survives for d in 1..5 and w=6^{10}-1 (a=4) survives for d=0
    mod6_10 = 6 ** 10
    inv5_10 = pow(5, -1, mod6_10)
    for d_forb in range(6):
        fp = (mod6_10 - 1) if d_forb == 0 else 0
        a_fp = 4 if d_forb == 0 else 0
        check(is_allowed_single(fp, 10, d_forb), "single-digit neg control fp invalid")
        check(((fp - a_fp) * inv5_10) % mod6_10 == fp, "single-digit neg control fixed point failed")
    print("Negative control (C=0 fixed points for all 6 single digits at m=10) verified.")


def section_5_multihit_disjoint_offsets():
    print("\n=== SECTION 5: CARRY-COUPLED DISJOINT-OFFSET MULTI-HIT CERTIFICATE (m=6, 27 offsets, k0=4) ===")
    m = 6
    mod6 = 6 ** m
    inv5 = pow(5, -1, mod6)
    k0 = 4  # g_4 = 238 >= 162, so valid for ALL k = 4 + 2*3^{159}*n (n >= 0)
    num_offsets = 27
    pairs = [("{4,5}", {4, 5}), ("{0,1}", {0, 1}), ("{2,3}", {2, 3})]

    for name, forb in pairs:
        is_ok = bytearray(mod6)
        allowed = []
        def gen(idx, cur, pw):
            if idx == m:
                is_ok[cur] = 1
                allowed.append(cur)
                return
            for d in range(6):
                if d not in forb:
                    gen(idx + 1, cur + d * pw, pw * 6)
        gen(0, 0, 1)

        steps_list = []
        for j in range(num_offsets):
            r = 6 * j
            S = allowed
            step = 0
            while S:
                c = C_slice(r, m, k0 + step)
                nxt = set()
                for w in S:
                    for kappa in (-4, -3, -2, -1, 0, 1):
                        w2 = ((w + kappa + c) * inv5) % mod6
                        if is_ok[w2]:
                            nxt.add(w2)
                S = nxt
                step += 1
                check(step <= 25, f"offset {r} did not terminate for {name}")
            steps_list.append(step)
        max_s = max(steps_list)
        # In the (max_s + 1) consecutive gaps k, k+1, ..., k + max_s, all 27 disjoint 6-digit blocks hit >= 1 time.
        # By pigeonhole, at least one gap in [k, k + max_s] has >= ceil(27 / (max_s + 1)) hits in its last 162 digits!
        min_hits_one_gap = (num_offsets + max_s) // (max_s + 1)
        check(min_hits_one_gap >= 3, f"expected >= 3 hits in one gap for {name}")
        print(f"Pair {name}: 27 disjoint 6-digit offsets (last 162 digits, k0=4): max_step={max_s}, min_hits_in_single_gap>={min_hits_one_gap}")
        print(f"  per-offset killing steps: {steps_list}")


def main():
    levels = section_1_baseline_and_identities()
    section_2_twogap_obstructions_and_countermodels(levels)
    section_3_all_phase_pairs()
    section_4_single_digits_syndetic()
    section_5_multihit_disjoint_offsets()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
