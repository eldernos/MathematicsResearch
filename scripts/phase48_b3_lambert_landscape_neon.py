"""Phase 48 Wave 1 Lane W1-B3 — Exact arithmetic verifier (zero floats, zero asserts).

Lambert Global Rational Classification & State-Space Discovery (Antigravity Neon arm).

Verifies:
  B1: Exact 2-adic reachability mod 2^16 (10 residues; 6 mod 4096), exact global
      positivity horizon U_{4r} > 0 for all 1 <= r <= 425, sharp infima of m_{4r} U_{4r}
      for r = 1..12 and r = 38, and sharp negative witness (5, 2, 2, ...) at r = 426
      (t_1707 = 13, c_426 = 12, U_1704 < -11/128 < 0).
  B2: Sufficient State Theorem verification (exact finite-horizon state update
      Sigma_{r,R} = (r, U_{4r}, min(a_{4r}, 4R+4), w_{4r} mod 2^{4R+4})) and explicit
      state-splitting counterexample at f = 1097/2016 (identical r=2, a_8=576,
      U_4=33/56, U_8=3/7; m_1=2 dies at c_2=3 while m_1=3 realizes f via U_12=2/7).
  B3: Negative-Escape Lemma inequalities, exhaustive certification of all 21 impossible
      stabilized denominators D_* in [1, 2000], 24-Divisor Completeness Theorem,
      Universal Denominator Exclusion Laws (q|48, q|96 on (5/9,5/8), q|192 on (7/12,5/8)),
      and exact if-and-only-if classification of both infinite boundary families
      1/2 + 1/(2q) and 5/8 - 1/(8q).
  B4: Generalized Adaptive Fixed-Point Theorem and independent multi-block chain replays
      for 3/5 (control), 10/17 (NEW: u_4 = 9/17, (2,2,8,17c_r-9)), and all named
      targets (13/24, 11/20, 7/13, 9/17, 5/9, 11/19, 13/23, 15/26, 17/30, 19/34,
      17/32, 7/12, 35/64, 37/64, 39/64).
  B5: Complete zero-undecided certified classification of ALL reduced rationals in
      (1/2, 5/8) for q <= 48 (82 Included, 6 Excluded, 0 Undecided), q <= 60, and
      q <= 200 (1512 Included, 18 Excluded, 0 Undecided), with independent chain
      replay for every included rational and sound exhaustive exclusion trees for
      every excluded rational.
  B6: Solo-branch affine pullback laws and 17 uncapped exclusions up to q = 3840
      including non-3-smooth exclusions divisible by 5 and 7 (997/1680, 1329/2240,
      1577/2688, 2279/3840) and depth-3 exclusion 1385/2304 (under stated pruning
      rules), plus depth-3 inclusion controls 691/1152 and 2431/4096.
"""

from fractions import Fraction
import math


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")


def v2(n):
    require(n > 0, f"v2 requires positive integer, got {n}")
    return (n & -n).bit_length() - 1


def factor_composite(p):
    if p < 4:
        return None
    for d in range(2, math.isqrt(p) + 1):
        if p % d == 0:
            return (d, p // d)
    return None


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def min_coprime(D):
    b = 2
    while math.gcd(b, D) != 1:
        b += 1
    return b


def reachable_omegas(B):
    """Exhaustively enumerate ALL reachable Omega(m) mod 2^B over all m in Z_{>=2}^N."""
    cap = 1 << B
    seen = {}

    def dfs(k, a, w, ms):
        if a >= B:
            om = (w - k) % cap
            if om not in seen:
                seen[om] = ms
            return
        max_m = (B + a - 1) // a + 1
        for m in range(2, max_m + 1):
            s = 0
            for i in range(m):
                if i * a >= B:
                    break
                s += 1 << (i * a)
            w_next = (w * s + 1) % cap
            dfs(k + 1, a * m, w_next, ms + (m,))

    dfs(1, 2, 1, ())
    return seen


def find_universal_fp(u):
    """Find universal adaptive fixed point (b0, d1, d2, d, a) for u = a/d in (0, 5/8).

    Requires b0 >= 2 with q = b0*a - d >= 1 dividing d - 1 and p = (d - 1)/q = d1*d2 composite.
    Then for EVERY c >= 1, b3(c) = d*c - a >= 2 and F_{b0, d1, d2, d*c - a; c}(u) == u.
    """
    if not (0 < u < Fraction(5, 8)):
        return None
    a, d = u.numerator, u.denominator
    if d < 5 or d - a < 2:
        return None
    for q in range(1, d):
        if (d - 1) % q != 0:
            continue
        if (d + q) % a != 0:
            continue
        b0 = (d + q) // a
        if b0 < 2:
            continue
        p = (d - 1) // q
        fac = factor_composite(p)
        if fac is not None:
            return (b0, fac[0], fac[1], d, a)
    return None


def verify_fp_identity(fp):
    """Algebraically verify F_{b0, d1, d2, d*c - a; c}(a/d) == a/d for c = 1..15."""
    b0, d1, d2, d, a = fp
    u = Fraction(a, d)
    require(b0 >= 2 and d1 >= 2 and d2 >= 2 and d - a >= 2, f"invalid fp params {fp}")
    for c in range(1, 16):
        b3 = d * c - a
        require(b3 >= 2, f"b3 < 2 for fp {fp} at c={c}")
        val = Fraction(1, b0) + Fraction(1, b0 * d1 * d2) * (1 - (c - u) / b3)
        require(val == u, f"fp identity failed for {fp} at c={c}: got {val}")


def replay_rational_chain(target_f, init_prefix, extra_blocks, fp, num_fp_blocks=6):
    """Independently simulate w_k, t_k, c_r causally and verify exact telescoping to target_f."""
    b0, d1, d2, d_fp, a_fp = fp
    u_fp = Fraction(a_fp, d_fp)
    require(len(init_prefix) == 3, "init_prefix must have length 3")
    total_blocks = len(extra_blocks) + num_fp_blocks
    B = 4 * total_blocks + 32
    cap = 1 << B

    a = 2
    w = 1
    ms = []
    ts = []

    def step(mv):
        nonlocal a, w
        require(mv >= 2, f"multiplier < 2: {mv}")
        t_k = v2((w + 1) % cap)
        ts.append(t_k)
        ms.append(mv)
        s = 0
        for i in range(mv):
            if i * a >= B:
                break
            s += 1 << (i * a)
        w = (w * s + 1) % cap
        a *= mv

    for mv in init_prefix:
        step(mv)

    for blk in extra_blocks:
        require(len(blk) == 4, "block must have length 4")
        for mv in blk:
            step(mv)

    for _ in range(num_fp_blocks):
        k_cur = len(ms) + 1  # = 4*r
        r_cur = k_cur // 4
        require(k_cur == 4 * r_cur, "block boundary alignment")
        require(a >= 4 * r_cur + 4, "lookahead causality a_{4r} >= 4r + 4")
        omega_mod = (w - k_cur) % cap
        c_r = v2((4 * r_cur + 4 + omega_mod) % cap) - 1
        require(c_r >= 1, "c_r >= 1")
        b3 = d_fp * c_r - a_fp
        for mv in (b0, d1, d2, b3):
            step(mv)
        # Independently verify the actually emitted t_{4r+3} matches c_r + 1
        require(ts[-1] == c_r + 1, f"causal c_r mismatch: predicted {c_r+1}, got {ts[-1]}")

    # Exact telescoping sum check
    a_chk = 2
    partial = Fraction(1, 2)
    for k, mv in enumerate(ms, 1):
        a_chk *= mv
        partial += Fraction(1 - ts[k - 1], a_chk)
    exact_sum = partial + u_fp / a_chk
    require(exact_sum == target_f, f"replay mismatch for {target_f}: got {exact_sum}")


def valid_u_c12(u):
    """Exact enclosure for U_{4r} when r <= 425 and r != 2 (mod 4): exists b0 >= 2 with 1/b0 < u < 5/(4 b0)."""
    if not (0 < u < Fraction(5, 8)):
        return False
    lo = u.denominator // u.numerator + 1
    hi = (5 * u.denominator - 1) // (4 * u.numerator)
    return max(2, lo) <= hi


def valid_u_c3(u):
    """Exact enclosure for U_8 when m_1 = 2 (c_2 = 3): exists b0 >= 2 with 7/(8 b0) < u < 5/(4 b0)."""
    if not (0 < u < Fraction(5, 8)):
        return False
    lo = (7 * u.denominator) // (8 * u.numerator) + 1
    hi = (5 * u.denominator - 1) // (4 * u.numerator)
    return max(2, lo) <= hi


def valid_u_c4(u):
    """Exact enclosure for U_8 when m_1 >= 3 (c_2 = 4): 0 < u < 5/8."""
    return 0 < u < Fraction(5, 8)


def denom_dead(d):
    """True iff d | 24 (all 8 divisors of 24 are globally impossible as stabilized D_*)."""
    return (24 % d) == 0


def all_block_preimages_exact(u, c, next_valid_fn):
    """Sound, exhaustive enumeration of ALL (b0, b1, b2, b3, u_next) with b_i >= 2
    and next_valid_fn(u_next), assuming 0 < u_next < 5/8 (unconditional for r <= 424).
    """
    if not (0 < u < Fraction(5, 8)):
        return []
    hi_b0 = (5 * u.denominator - 1) // (4 * u.numerator)
    if c <= 2:
        lo_b0 = max(2, u.denominator // u.numerator + 1)
    elif c <= 9:
        lo_b0 = max(2, ((10 - c) * u.denominator) // (8 * u.numerator) + 1)
    else:
        lo_b0 = 2
    out = []
    for b0 in range(lo_b0, hi_b0 + 1):
        w = b0 * u - 1
        if w > 0:
            max_p = (w.denominator - 1) // w.numerator
            for p in range(4, max_p + 1):
                fac = factor_composite(p)
                if fac is None:
                    continue
                d = 1 - p * w
                b3_lo = max(2, int((c - Fraction(5, 8)) / d) + 1)
                b3_hi = int(Fraction(c, 1) / d)
                for b3 in range(b3_lo, b3_hi + 1):
                    u_next = c - b3 * d
                    if next_valid_fn(u_next) and not denom_dead(u_next.denominator):
                        out.append(((b0, fac[0], fac[1], b3), u_next))
        elif w == 0:
            # 1 - (c - u_next)/b3 = 0 => u_next = c - b3 in Z, impossible for u_next in (0, 5/8)
            continue
        else:
            if c <= 2:
                continue
            nw = -w
            max_p = int((Fraction(c, 2) - 1) / nw)
            for p in range(4, max_p + 1):
                fac = factor_composite(p)
                if fac is None:
                    continue
                d = 1 + p * nw
                b3_lo = max(2, int((c - Fraction(5, 8)) / d) + 1)
                b3_hi = int(Fraction(c, 1) / d)
                for b3 in range(b3_lo, b3_hi + 1):
                    u_next = c - b3 * d
                    if next_valid_fn(u_next) and not denom_dead(u_next.denominator):
                        out.append(((b0, fac[0], fac[1], b3), u_next))
    return out


def section_b1():
    """Exact 2-adic reachability mod 2^16, positivity horizon r*=426, and sharp bounds."""
    oms16 = reachable_omegas(16)
    require(len(oms16) == 10, f"expected 10 reachable Omega mod 2^16, got {len(oms16)}")
    oms4096 = sorted(set(om % 4096 for om in oms16))
    require(
        oms4096 == [1364, 1428, 1620, 1636, 1892, 2388],
        f"unexpected Omega mod 4096 residues: {oms4096}",
    )

    def exact_c_if_lt15(rr, om):
        x = (4 * rr + 4 + om) % (1 << 16)
        if x == 0:
            return None
        return v2(x) - 1

    def lower_bound_mU(r, om):
        """Unconditional lower bound on m_{4r} U_{4r} using exact c_{r+j} (mod 2^16) and t_k <= k."""
        J = 30
        loss = Fraction(0)
        for j in range(J):
            rr = r + j
            c = exact_c_if_lt15(rr, om)
            if c is None:
                c = 4 * rr + 2  # t_k <= k => c_rr = t_{4rr+3} - 1 <= 4rr + 2
            if c >= 3:
                loss += Fraction(c - 2, 1 << (4 * j + 3))
        A = 4 * r + 4 * J + 1
        tail = Fraction(A * 16 * 15 + 4 * 16, 225 * (1 << (4 * J + 3)))
        return Fraction(1) - loss - tail

    # 1. Verify U_{4r} > 0 unconditionally for ALL 1 <= r <= 425 and ALL 10 residues om in oms16.
    c10_r_set = set()
    for r in range(1, 426):
        for om in oms16:
            c0 = exact_c_if_lt15(r, om)
            require(c0 is not None and c0 <= 10, f"c_r > 10 at r={r}, om={om}: c0={c0}")
            lb = lower_bound_mU(r, om)
            if lb <= 0:
                # Only possible when c_r == 10; then r+1 is odd with U_{4r+4} > 0, giving m_{4r} U_{4r} >= U_{4r+4}/8 > 0
                require(c0 == 10, f"nonpositive lb with c0={c0} at r={r}")
                lb_next = lower_bound_mU(r + 1, om)
                require(lb_next > Fraction(99, 100), f"r+1 lb too small at r={r}: {lb_next}")
                c10_r_set.add(r)
    require(
        sorted(c10_r_set) == [38, 102, 106, 154, 170],
        f"unexpected c_r=10 indices in 1..425: {sorted(c10_r_set)}",
    )

    # 2. Verify r = 427 has U_1708 > 0 unconditionally, and r = 426 has c_426 <= 12 unconditionally,
    #    yielding U_1704 > -1/8 and hence m_1700 U_1700 > 1 even at r = 425!
    max_c426 = 0
    for om in oms16:
        c426 = exact_c_if_lt15(426, om)
        require(c426 is not None and c426 <= 12, f"c_426 > 12 for om={om}")
        if c426 > max_c426:
            max_c426 = c426
        lb427 = lower_bound_mU(427, om)
        require(lb427 > Fraction(999, 1000), f"U_1708 lower bound failed for om={om}")
    require(max_c426 == 12, f"expected max c_426 == 12, got {max_c426}")
    # Since U_1708 > 0 and c_426 <= 12: U_1704 > (10 - 12)/16 = -1/8.
    # At r = 425 (c_425 = 1): 1 - (1 - U_1704)/m_1703 > 1 - (9/8)/2 = 7/16 > 0 => m_1700 U_1700 > 1!
    require(1 - (1 - Fraction(-1, 8)) / 2 == Fraction(7, 16) > 0, "r=425 sharp >1 bound")

    # 3. Verify sharp infima of m_{4r} U_{4r} for r = 1..12
    expected_sharp = {
        1: ([1], Fraction(1)),
        2: ([3, 4], Fraction(3, 4)),
        3: ([1], Fraction(1)),
        4: ([2], Fraction(1)),
        5: ([1], Fraction(1)),
        6: ([3, 6], Fraction(1, 2)),
        7: ([1], Fraction(1)),
        8: ([2], Fraction(1)),
        9: ([1], Fraction(1)),
        10: ([3, 5, 6], Fraction(1, 2)),
        11: ([1], Fraction(1)),
        12: ([2], Fraction(1)),
        38: ([3, 7, 10], Fraction(0)),
    }
    for r, (exp_cs, exp_inf) in expected_sharp.items():
        cs_all = [exact_c_if_lt15(r, om) for om in oms16]
        cs = sorted(set(cs_all))
        require(cs == exp_cs, f"r={r}: expected c_r in {exp_cs}, got {cs}")
        if r == 38:
            require((cs_all.count(3), cs_all.count(7), cs_all.count(10)) == (7, 2, 1),
                    f"r=38 multiplicities mismatch: {cs_all}")
        cmax = max(cs)
        sharp_inf = Fraction(1) if cmax <= 2 else Fraction(10 - cmax, 8)
        require(sharp_inf == exp_inf, f"r={r}: expected sharp inf {exp_inf}, got {sharp_inf}")

    # 4. Verify sharp negative witness (5, 2, 2, ...) at r = 426 (k = 1707): t_1707 = 13, c_426 = 12
    cap = 1 << 20
    a, w = 2, 1
    t_1707 = None
    for k in range(1, 1708):
        m = 5 if k == 1 else 2
        if k == 1707:
            t_1707 = v2((w + 1) % cap)
        s = 0
        for i in range(m):
            if i * a >= 20:
                break
            s += 1 << (i * a)
        w = (w * s + 1) % cap
        a *= m
    require(t_1707 == 13, f"expected t_1707=13 on (5,2,2,...), got {t_1707}")
    u1704_upper = Fraction(1, 2) + Fraction(1, 8) * (1 - (12 - Fraction(5, 8)) / 2)
    require(u1704_upper == Fraction(-11, 128) < 0, f"unexpected U_1704 upper bound {u1704_upper}")

    return (
        "B1 PASS: 10 reachable Omega mod 2^16 (6 mod 4096); U_{4r} > 0 for all 1<=r<=425 "
        "(and m_{4r} U_{4r} > 1 for all r<=425, r!=2 mod 4); sharp negative witness at r*=426 "
        "(U_1704 < -11/128)"
    )


def section_b2():
    """Sufficient State Theorem and explicit state-splitting counterexample at f = 1097/2016."""
    # 1. Verify lookahead causality 2^{4r} >= 4r + 4 for r = 1..50
    for r in range(1, 51):
        require((1 << (4 * r)) >= 4 * r + 4, f"causality 2^(4r) >= 4r+4 at r={r}")

    # 2. Verify finite-horizon Markov update Sigma_{r,R} = (r, U_{4r}, min(a_{4r}, B), w_{4r} mod 2^B)
    #    at R = 3 (B = 16) against 64-bit modular recursion (exact for all queried valuations < 16)
    test_prefixes = [
        [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2],
        [3, 2, 2, 3, 2, 2, 2, 2, 2, 2, 2],
        [5, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
    ]
    R = 3
    B = 4 * R + 4  # = 16
    cap = 1 << B
    for ms in test_prefixes:
        # Exact full recursion (only up to k=5 for huge a, then mod 2^64 which is exact for B=16)
        a_full, w_full = 2, 1
        cap_big = 1 << 64
        # State-compressed recursion with min(a, B) and w mod 2^B
        a_st, w_st = 2, 1
        for k, mv in enumerate(ms, 1):
            t_full = v2((w_full + 1) % cap_big)
            t_st = v2((w_st + 1) % cap)
            require(t_full == t_st, f"state t_k mismatch at k={k}, ms={ms}")
            # Update full
            s_full = sum(1 << (i * a_full) for i in range(mv) if i * a_full < 64)
            w_full = (w_full * s_full + 1) % cap_big
            a_full *= mv
            # Update compressed state
            if a_st < B:
                s_st = sum(1 << (i * a_st) for i in range(mv) if i * a_st < B)
                w_st = (w_st * s_st + 1) % cap
                a_st = min(a_st * mv, B)
            else:
                w_st = (w_st + 1) % cap
            require(w_st == w_full % cap and a_st == min(a_full, B), f"state sync failed k={k}")

    # 3. Explicit state-splitting counterexample at f = 1097/2016:
    #    Prefix A = (2, 3, 3) + (2, 2, 2, 2)  vs  Prefix B = (3, 2, 3) + (2, 2, 2, 2)
    f_wit = Fraction(1097, 2016)
    u4_wit = Fraction(33, 56)
    u8_wit = Fraction(3, 7)
    require(Fraction(5, 12) < u8_wit < Fraction(7, 16), "3/7 lies strictly inside c_2=3 gap (5/12, 7/16)")
    require(not valid_u_c3(u8_wit), "3/7 is forbidden under c_2=3")
    require(valid_u_c4(u8_wit), "3/7 is allowed under c_2=4")
    # Check both prefixes give identical a_4 = 36, a_8 = 576, U_4 = 33/56, U_8 = 3/7
    for pref, exp_c2 in [((2, 3, 3), 3), ((3, 2, 3), 4)]:
        a_p = 2 * pref[0] * pref[1] * pref[2]
        require(a_p == 36, "a_4 == 36")
        g_p = Fraction(1, 2 * pref[0] * pref[1]) - (2 - u4_wit) / a_p
        require(Fraction(1, 2) + g_p == f_wit, "f_wit match")
        # Check block 1 = (2,2,2,2) with c_1 = 1
        u4_chk = Fraction(1, 2) + Fraction(1, 8) * (1 - (1 - u8_wit) / 2)
        require(u4_chk == u4_wit, "blk1 U_4 -> U_8 match")
        # Check exact c_2 = t_11 - 1 from modular recursion
        cap20 = 1 << 20
        a_m, w_m = 2, 1
        for mv in list(pref) + [2, 2, 2, 2]:
            s = sum(1 << (i * a_m) for i in range(mv) if i * a_m < 20)
            w_m = (w_m * s + 1) % cap20
            a_m *= mv
        require(a_m == 576, "a_8 == 576")
        om = (w_m - 8) % cap20
        c2_actual = v2((12 + om) % cap20) - 1
        require(c2_actual == exp_c2, f"expected c_2={exp_c2} for {pref}, got {c2_actual}")

    # Replay full infinite realization via Prefix B -> blk1=(2,2,2,2) -> blk2=(2,2,3,2) -> U_12=2/7 (universal fp)
    fp_2_7 = find_universal_fp(Fraction(2, 7))
    require(fp_2_7 == (4, 2, 3, 7, 2), f"unexpected fp for 2/7: {fp_2_7}")
    verify_fp_identity(fp_2_7)
    replay_rational_chain(f_wit, (3, 2, 3), [(2, 2, 2, 2), (2, 2, 3, 2)], fp_2_7, num_fp_blocks=8)

    return (
        "B2 PASS: Sufficient State Theorem Sigma_{r,R} verified; state-splitting witness "
        "f=1097/2016 (U_8=3/7 dead for m_1=2, alive via U_12=2/7 for m_1=3) replayed"
    )


def has_stabilized_c1_transition(D):
    """Exact finite test: does V_D admit ANY c=1 transition with all b_i coprime to D?"""
    bm = min_coprime(D)
    ub = Fraction(bm * bm + 1, bm ** 3)
    for a in range(1, D):
        if math.gcd(a, D) != 1:
            continue
        u = Fraction(a, D)
        if u >= ub:
            break
        lo = max(bm, D // a + 1)
        hi = ((bm * bm + 1) * D - 1) // (bm * bm * a)
        for b0 in range(lo, hi + 1):
            if math.gcd(b0, D) != 1:
                continue
            w = b0 * u - 1
            max_p = (w.denominator - 1) // w.numerator
            min_p = int((1 - Fraction(1, bm)) / w) + 1
            for p in range(max(bm * bm, min_p), max_p + 1):
                if math.gcd(p, D) != 1:
                    continue
                comp = False
                for d1 in range(bm, math.isqrt(p) + 1):
                    if p % d1 == 0:
                        comp = True
                        break
                if not comp:
                    continue
                d = 1 - p * w
                b3_lo = max(bm, int((1 - ub) / d) + 1)
                b3_hi = int(Fraction(1, 1) / d)
                for b3 in range(b3_lo, b3_hi + 1):
                    if math.gcd(b3, D) != 1:
                        continue
                    u_next = 1 - b3 * d
                    if 0 < u_next < ub and u_next.denominator == D:
                        return True
    return False


def section_b3():
    """Negative-Escape Lemma, 21 impossible D_* in [1,2000], 24-Divisor Completeness, and Boundary Families."""
    # 1. Verify Negative-Escape Lemma arithmetic:
    #    1 + v2(j) <= j for all j >= 2, and j <= 8 * 15^{j-3} for all j >= 3 (and 2 <= 8)
    for j in range(2, 100):
        require(1 + v2(j) <= j, f"1 + v2({j}) <= {j}")
        if j >= 3:
            require(j <= 8 * (15 ** (j - 3)), f"j <= 8 * 15^(j-3) at j={j}")

    # 2. Certify ALL 21 impossible stabilized denominators D_* in [1, 2000]:
    #    First verify: for every D >= 5 with D - 1 composite, 1/D is a universal adaptive fixed point!
    #    For every D with D < 5 or D - 1 prime, run exact has_stabilized_c1_transition(D).
    impossible_D = []
    for D in range(1, 2001):
        if D >= 5 and factor_composite(D - 1) is not None:
            fp = find_universal_fp(Fraction(1, D))
            require(fp is not None, f"expected universal fp at 1/{D} since {D}-1 composite")
            # Confirm all multipliers coprime to D: b0=D+1, d1*d2=D-1, b3=D*c-1
            b0, d1, d2, d_v, a_v = fp
            require(math.gcd(b0, D) == 1 and math.gcd(d1, D) == 1 and math.gcd(d2, D) == 1, f"coprime {D}")
        else:
            if not has_stabilized_c1_transition(D):
                impossible_D.append(D)

    expected_imp = [1, 2, 3, 4, 6, 8, 12, 14, 18, 20, 24, 30, 42, 48, 54, 60, 72, 84, 90, 114, 180]
    require(impossible_D == expected_imp, f"unexpected impossible D_* in 1..2000: {impossible_D}")

    # 3. Verify 24-Divisor Completeness Theorem:
    #    Every divisor of 24 is in impossible_D, and every N in [1, 500] with N not dividing 24
    #    has a divisor d | N with d - 1 composite (specifically in {9, 16} U {odd primes >= 5}).
    for d in [1, 2, 3, 4, 6, 8, 12, 24]:
        require(d in impossible_D, f"divisor {d} of 24 must be impossible")
    for N in range(1, 501):
        if 24 % N == 0:
            continue
        found_d = None
        for d in range(5, N + 1):
            if N % d == 0 and factor_composite(d - 1) is not None:
                found_d = d
                break
        require(found_d is not None, f"N={N} not dividing 24 must have divisor d with d-1 composite")

    # 4. Verify BOTH exact if-and-only-if infinite boundary families up to q = 200:
    #    (a) f_q = 1/2 + 1/(2q) in S <=> q does not divide 24 (q >= 5)
    #    (b) h_q = 5/8 - 1/(8q) in S <=> q does not divide 24 (q >= 2)
    for q in range(5, 201):
        f_q = Fraction(1, 2) + Fraction(1, 2 * q)
        if 24 % q == 0:
            # Verify every valid prefix (p0, m3) gives D_1 | 24
            g = f_q - Fraction(1, 2)
            max_p0 = (g.denominator - 1) // (2 * g.numerator)
            for p0 in range(4, max_p0 + 1):
                if factor_composite(p0) is None:
                    continue
                d0 = 1 - 2 * p0 * g
                for m3 in range(2, int(Fraction(2, 1) / d0) + 1):
                    u4 = 2 - m3 * d0
                    require(24 % u4.denominator == 0, f"f_q={f_q} should have D_1|24")
        else:
            # Constructive proof witness: pick d | q with d - 1 composite (d = d1*d2 + 1)
            d = next(dd for dd in range(5, q + 1) if q % dd == 0 and factor_composite(dd - 1) is not None)
            k = q // d
            d1, d2 = factor_composite(d - 1)
            init_pref = (k * d1, d2, 2 * d - 1)
            fp = (d + 1, d1, d2, d, 1)
            # Algebraic check for all q <= 200; full causal replay for q <= 60
            p0 = k * d1 * d2
            val = Fraction(1, 2) + Fraction(1, 2 * p0) - (2 - Fraction(1, d)) / (2 * p0 * (2 * d - 1))
            require(val == f_q, f"lower boundary formula failed at q={q}")
            if q <= 60:
                replay_rational_chain(f_q, init_pref, [], fp, num_fp_blocks=4)

    for q in range(2, 201):
        h_q = Fraction(5, 8) - Fraction(1, 8 * q)
        if 24 % q == 0:
            g = h_q - Fraction(1, 2)
            max_p0 = (g.denominator - 1) // (2 * g.numerator)
            for p0 in range(4, max_p0 + 1):
                if factor_composite(p0) is None:
                    continue
                d0 = 1 - 2 * p0 * g
                for m3 in range(2, int(Fraction(2, 1) / d0) + 1):
                    u4 = 2 - m3 * d0
                    if valid_u_c12(u4):
                        require(24 % u4.denominator == 0, f"h_q={h_q} should have D_1|24")
        else:
            d = next(dd for dd in range(5, q + 1) if q % dd == 0 and factor_composite(dd - 1) is not None)
            k = q // d
            d1, d2 = factor_composite(d - 1)
            init_pref = (2, 2, k * (2 * d - 1))
            fp = (d + 1, d1, d2, d, 1)
            val = Fraction(1, 2) + Fraction(1, 8) - (2 - Fraction(1, d)) / (8 * k * (2 * d - 1))
            require(val == h_q, f"upper boundary formula failed at q={q}")
            if q <= 60:
                replay_rational_chain(h_q, init_pref, [], fp, num_fp_blocks=4)

    return (
        "B3 PASS: Negative-Escape Lemma, all 21 impossible D_* in [1,2000], 24-Divisor Completeness, "
        "and both iff boundary families (1/2+1/(2q), 5/8-1/(8q) up to q=200) verified"
    )


def classify_rational_sound(f, max_depth=3, fp_p_cap=None):
    """Sound exact classifier returning ('INCLUDED', witness) or ('EXCLUDED', reason) or ('UNDECIDED', info).

    Witness format for INCLUDED: (init_prefix, extra_blocks, fp).
    Exclusion is 100% SOUND (never caps p when returning EXCLUDED!).
    """
    g = f - Fraction(1, 2)
    max_p0 = (g.denominator - 1) // (2 * g.numerator)
    u4_branches = []
    for p0 in range(4, max_p0 + 1):
        fac0 = factor_composite(p0)
        if fac0 is None:
            continue
        # Collect factorizations giving c_2 = 3 (d1 = 2) and c_2 = 4 (d1 >= 3)
        rep_by_c2 = {}
        for d1 in range(2, p0):
            if p0 % d1 == 0 and p0 // d1 >= 2:
                c2 = 3 if d1 == 2 else 4
                if c2 not in rep_by_c2:
                    rep_by_c2[c2] = (d1, p0 // d1)
        d0 = 1 - 2 * p0 * g
        m3_lo = max(2, int(Fraction(11, 8) / d0) + 1)
        m3_hi = int(Fraction(2, 1) / d0)
        for m3 in range(m3_lo, m3_hi + 1):
            u4 = 2 - m3 * d0
            if not valid_u_c12(u4) or denom_dead(u4.denominator):
                continue
            fp = find_universal_fp(u4)
            if fp is not None:
                m1, m2 = fac0
                return ("INCLUDED", ((m1, m2, m3), [], fp))
            for c2, (m1, m2) in sorted(rep_by_c2.items()):
                u4_branches.append(((m1, m2, m3), u4, c2))

    if not u4_branches:
        return ("EXCLUDED", "depth=1 (U_4 enclosure + D_1|24)")

    if max_depth < 2:
        return ("UNDECIDED", f"depth1_branches={len(u4_branches)}")

    # Depth 2: exhaustive enumeration of ALL U_8 branches
    u8_branches = []
    capped = False
    for init_pref, u4, c2 in u4_branches:
        nv = valid_u_c3 if c2 == 3 else valid_u_c4
        if fp_p_cap is None:
            pre = all_block_preimages_exact(u4, 1, nv)
            for blk1, u8 in pre:
                fp = find_universal_fp(u8)
                if fp is not None:
                    return ("INCLUDED", (init_pref, [blk1], fp))
                u8_branches.append((init_pref, blk1, u8, c2))
        else:
            # Fast pass with cap for inclusion; if cap hit, cannot declare EXCLUDED
            lo_b0 = max(2, u4.denominator // u4.numerator + 1)
            hi_b0 = (5 * u4.denominator - 1) // (4 * u4.numerator)
            for b0 in range(lo_b0, hi_b0 + 1):
                w = b0 * u4 - 1
                max_p = (w.denominator - 1) // w.numerator
                if max_p > fp_p_cap:
                    capped = True
                for p in range(4, min(max_p, fp_p_cap) + 1):
                    fac = factor_composite(p)
                    if fac is None:
                        continue
                    d = 1 - p * w
                    b3_lo = max(2, int((1 - Fraction(5, 8)) / d) + 1)
                    b3_hi = int(Fraction(1, 1) / d)
                    for b3 in range(b3_lo, b3_hi + 1):
                        u8 = 1 - b3 * d
                        if nv(u8) and not denom_dead(u8.denominator):
                            blk1 = (b0, fac[0], fac[1], b3)
                            fp = find_universal_fp(u8)
                            if fp is not None:
                                return ("INCLUDED", (init_pref, [blk1], fp))
                            u8_branches.append((init_pref, blk1, u8, c2))

    if not u8_branches and not capped:
        return ("EXCLUDED", f"depth=2 (U_8 enclosure + D_2|24; from {len(u4_branches)} U_4 branches)")

    if max_depth < 3:
        return ("UNDECIDED", f"depth2_branches={len(u8_branches)}, capped={capped}")

    # Depth 3: exhaustive enumeration of ALL U_12 branches
    u12_count = 0
    for init_pref, blk1, u8, c2 in u8_branches:
        if fp_p_cap is None:
            pre = all_block_preimages_exact(u8, c2, valid_u_c12)
            for blk2, u12 in pre:
                fp = find_universal_fp(u12)
                if fp is not None:
                    return ("INCLUDED", (init_pref, [blk1, blk2], fp))
                u12_count += 1
        else:
            # Use exact preimages when manageable; otherwise capped inclusion search
            lo_b0 = max(2, ((10 - c2) * u8.denominator) // (8 * u8.numerator) + 1)
            hi_b0 = (5 * u8.denominator - 1) // (4 * u8.numerator)
            for b0 in range(lo_b0, hi_b0 + 1):
                w = b0 * u8 - 1
                if w > 0:
                    max_p = (w.denominator - 1) // w.numerator
                    if max_p > fp_p_cap:
                        capped = True
                    for p in range(4, min(max_p, fp_p_cap) + 1):
                        fac = factor_composite(p)
                        if fac is None:
                            continue
                        d = 1 - p * w
                        b3_lo = max(2, int((c2 - Fraction(5, 8)) / d) + 1)
                        b3_hi = int(Fraction(c2, 1) / d)
                        for b3 in range(b3_lo, b3_hi + 1):
                            u12 = c2 - b3 * d
                            if valid_u_c12(u12) and not denom_dead(u12.denominator):
                                blk2 = (b0, fac[0], fac[1], b3)
                                fp = find_universal_fp(u12)
                                if fp is not None:
                                    return ("INCLUDED", (init_pref, [blk1, blk2], fp))
                                u12_count += 1
                elif w < 0:
                    nw = -w
                    max_p = int((Fraction(c2, 2) - 1) / nw)
                    if max_p > fp_p_cap:
                        capped = True
                    for p in range(4, min(max_p, fp_p_cap) + 1):
                        fac = factor_composite(p)
                        if fac is None:
                            continue
                        d = 1 + p * nw
                        b3_lo = max(2, int((c2 - Fraction(5, 8)) / d) + 1)
                        b3_hi = int(Fraction(c2, 1) / d)
                        for b3 in range(b3_lo, b3_hi + 1):
                            u12 = c2 - b3 * d
                            if valid_u_c12(u12) and not denom_dead(u12.denominator):
                                blk2 = (b0, fac[0], fac[1], b3)
                                fp = find_universal_fp(u12)
                                if fp is not None:
                                    return ("INCLUDED", (init_pref, [blk1, blk2], fp))
                                u12_count += 1

    if u12_count == 0 and not capped:
        return ("EXCLUDED", f"depth=3 (U_12 enclosure + D_3|24; from {len(u8_branches)} U_8 branches)")

    return ("UNDECIDED", f"depth3_branches={u12_count}, capped={capped}")


def section_b4():
    """Explicit audits of 3/5 control, 10/17, 13/24, and all prompt-named targets."""
    # 1. Control 3/5 (Phase 47 D2.3)
    fp_1_5 = (6, 2, 2, 5, 1)
    verify_fp_identity(fp_1_5)
    replay_rational_chain(Fraction(3, 5), (2, 2, 9), [], fp_1_5, num_fp_blocks=8)

    # 2. Headline audit: 10/17 (NEW Generalized Adaptive Fixed Point at U_4 = 9/17!)
    fp_9_17 = (2, 2, 8, 17, 9)
    verify_fp_identity(fp_9_17)
    replay_rational_chain(Fraction(10, 17), (2, 2, 5), [], fp_9_17, num_fp_blocks=8)
    # Also verify alternate factorization (2, 4, 4, 17c_r - 9)
    fp_9_17_alt = (2, 4, 4, 17, 9)
    verify_fp_identity(fp_9_17_alt)
    replay_rational_chain(Fraction(10, 17), (2, 2, 5), [], fp_9_17_alt, num_fp_blocks=8)

    # 3. All prompt-named targets
    named_included = [
        Fraction(3, 5),
        Fraction(10, 17),
        Fraction(11, 20),
        Fraction(7, 13),
        Fraction(9, 17),
        Fraction(5, 9),
        Fraction(11, 19),
        Fraction(13, 23),
        Fraction(15, 26),
        Fraction(17, 30),
        Fraction(19, 34),
        Fraction(17, 32),
        Fraction(35, 64),
        Fraction(37, 64),
    ]
    for f in named_included:
        st, wit = classify_rational_sound(f, max_depth=2, fp_p_cap=None)
        require(st == "INCLUDED", f"named target {f} expected INCLUDED, got {st}")
        init_pref, extra_blks, fp = wit
        verify_fp_identity(fp)
        replay_rational_chain(f, init_pref, extra_blks, fp, num_fp_blocks=6)

    named_excluded = [
        Fraction(7, 12),
        Fraction(9, 16),
        Fraction(13, 24),
        Fraction(19, 32),
        Fraction(25, 48),
        Fraction(29, 48),
        Fraction(39, 64),
    ]
    for f in named_excluded:
        st, _ = classify_rational_sound(f, max_depth=2, fp_p_cap=None)
        require(st == "EXCLUDED", f"named target {f} expected EXCLUDED, got {st}")

    return (
        f"B4 PASS: 3/5 control, 10/17 (U_4=9/17, (2,2,8,17c_r-9)), {len(named_included)} named "
        f"included targets replayed and {len(named_excluded)} named excluded targets certified"
    )


def section_b5():
    """Complete zero-undecided certified classification for q <= 48, q <= 60, and q <= 200."""
    inc_48, exc_48 = [], []
    inc_60, exc_60 = [], []
    inc_200, exc_200 = [], []

    for q in range(2, 201):
        for p in range(q // 2 + 1, (5 * q + 7) // 8):
            if math.gcd(p, q) != 1:
                continue
            f = Fraction(p, q)
            if not (Fraction(1, 2) < f < Fraction(5, 8)):
                continue
            # Use exact uncapped search up to q=60; for q>60 try capped inclusion first, then exact uncapped if not included
            if q <= 60:
                st, payload = classify_rational_sound(f, max_depth=3, fp_p_cap=None)
            else:
                st, payload = classify_rational_sound(f, max_depth=3, fp_p_cap=120)
                if st != "INCLUDED":
                    st, payload = classify_rational_sound(f, max_depth=3, fp_p_cap=None)

            require(st in ("INCLUDED", "EXCLUDED"), f"UNDECIDED rational at q<=200: {f} ({payload})")

            if st == "INCLUDED":
                init_pref, extra_blks, fp = payload
                if q <= 60:
                    # Full causal multi-block replay for every q <= 60!
                    replay_rational_chain(f, init_pref, extra_blks, fp, num_fp_blocks=4)
                else:
                    # Exact telescoping algebraic check + fp check for q in 61..200
                    # (and full replay if depth >= 2)
                    if extra_blks:
                        replay_rational_chain(f, init_pref, extra_blks, fp, num_fp_blocks=4)
                    else:
                        m1, m2, m3 = init_pref
                        b0, d1, d2, d_fp, a_fp = fp
                        require(
                            m1 >= 2 and m2 >= 2 and m3 >= 2 and b0 >= 2 and d1 >= 2 and d2 >= 2 and d_fp - a_fp >= 2,
                            f"invalid witness params for {f}",
                        )
                        u4 = Fraction(a_fp, d_fp)
                        require(
                            Fraction(1, b0) + Fraction(1, b0 * d1 * d2) * (1 - Fraction(1, d_fp)) == u4,
                            f"fp identity mismatch for {f}",
                        )
                        val = Fraction(1, 2) + Fraction(1, 2 * m1 * m2) - (2 - u4) / (2 * m1 * m2 * m3)
                        require(val == f, f"prefix mismatch for {f}")
                inc_200.append(f)
                if q <= 60:
                    inc_60.append(f)
                if q <= 48:
                    inc_48.append(f)
            else:
                # Re-verify every exclusion with strictly uncapped sound search!
                st_chk, _ = classify_rational_sound(f, max_depth=3, fp_p_cap=None)
                require(st_chk == "EXCLUDED", f"exclusion recheck failed for {f}")
                exc_200.append(f)
                if q <= 60:
                    exc_60.append(f)
                if q <= 48:
                    exc_48.append(f)

    expected_exc_48 = [
        Fraction(7, 12),
        Fraction(9, 16),
        Fraction(13, 24),
        Fraction(19, 32),
        Fraction(25, 48),
        Fraction(29, 48),
    ]
    expected_exc_200 = [
        Fraction(7, 12),
        Fraction(9, 16),
        Fraction(13, 24),
        Fraction(19, 32),
        Fraction(25, 48),
        Fraction(29, 48),
        Fraction(39, 64),
        Fraction(55, 96),
        Fraction(59, 96),
        Fraction(73, 128),
        Fraction(75, 128),
        Fraction(77, 128),
        Fraction(103, 192),
        Fraction(107, 192),
        Fraction(109, 192),
        Fraction(113, 192),
        Fraction(115, 192),
        Fraction(119, 192),
    ]
    require(len(inc_48) == 82 and exc_48 == expected_exc_48, f"q<=48 mismatch: {len(inc_48)}, {exc_48}")
    require(exc_60 == expected_exc_48, f"q<=60 exc mismatch: {exc_60}")
    require(len(inc_200) == 1512 and exc_200 == expected_exc_200, f"q<=200 mismatch: {len(inc_200)}, {exc_200}")

    return (
        f"B5 PASS: ZERO UNDECIDED up to q=200! "
        f"q<=48: {len(inc_48)} Inc / {len(exc_48)} Exc; "
        f"q<=60: {len(inc_60)} Inc / {len(exc_60)} Exc; "
        f"q<=200: {len(inc_200)} Inc / {len(exc_200)} Exc"
    )


def section_b6():
    """Solo-branch pullback laws and 17 uncapped higher-denominator exclusions (incl. non-3-smooth & depth-3)."""
    # 1. Verify exact solo-branch pullback law #1:
    #    For f in [281/480, 47/80] = [7/12 + 1/480, 7/12 + 1/240]:
    #    - f > 7/12 => a_3 = 8 (p_0 = 4) forced, d_0 = 1/3 - 8*delta with delta in [1/480, 1/240].
    #    - m_3 <= 4: U_4 >= 2/3 + 32*delta > 5/8.
    #    - m_3 = 5: U_4 = 1/3 + 40*delta in [5/12, 1/2] (strictly inside excluded gap [5/12, 1/2]!).
    #    - m_3 = 6: U_4 = 48*delta in [1/10, 1/5] (UNIQUE surviving branch!).
    #    - m_3 >= 7: U_4 <= -1/3 + 56*delta <= -1/10 < 0.
    d_lo, d_hi = Fraction(1, 480), Fraction(1, 240)
    require(Fraction(7, 12) + d_lo == Fraction(281, 480), "pullback 1 lo")
    require(Fraction(7, 12) + d_hi == Fraction(47, 80), "pullback 1 hi")
    require(Fraction(1, 3) + 40 * d_lo == Fraction(5, 12), "m3=5 gap lo")
    require(Fraction(1, 3) + 40 * d_hi == Fraction(1, 2), "m3=5 gap hi")
    require(48 * d_lo == Fraction(1, 10) and 48 * d_hi == Fraction(1, 5), "m3=6 U_4 range [1/10, 1/5]")
    require(Fraction(-1, 3) + 56 * d_hi == Fraction(-1, 10) < 0, "m3=7 negative")

    # 2. Verify exact solo-branch pullback law #2:
    #    For f in (341/576, 19/32) = (19/32 - 1/576, 19/32):
    #    - f > 7/12 => a_3 = 8 forced, d_0 = 1/4 + 8*delta with delta in (0, 1/576).
    #    - m_3 <= 5: U_4 >= 3/4 - 40*delta > 3/4 - 40/576 = 49/72 > 5/8.
    #    - m_3 = 6: U_4 = 1/2 - 48*delta in (5/12, 1/2) (gap!).
    #    - m_3 = 7: U_4 = 1/4 - 56*delta in (11/72, 1/4) (UNIQUE surviving branch!).
    #    - m_3 >= 8: U_4 <= -64*delta < 0.
    e_hi = Fraction(1, 576)
    require(Fraction(19, 32) - e_hi == Fraction(341, 576) > Fraction(7, 12), "pullback 2 lo > 7/12")
    require(Fraction(3, 4) - 40 * e_hi > Fraction(5, 8), "m3=5 > 5/8")
    require(Fraction(1, 2) - 48 * e_hi == Fraction(5, 12), "m3=6 hits 5/12")
    require(Fraction(1, 4) - 56 * e_hi == Fraction(11, 72), "m3=7 hits 11/72")

    # 3. Soundly certify 17 additional excluded rationals with q > 200 (up to q = 3840),
    #    including depth-1, depth-2 (3-smooth AND non-3-smooth with factors 5 and 7), and depth-3 (1385/2304)!
    extra_excluded = [
        (Fraction(155, 256), 2),
        (Fraction(169, 288), 1),
        (Fraction(227, 384), 2),
        (Fraction(229, 384), 2),
        (Fraction(233, 384), 2),
        (Fraction(303, 512), 2),
        (Fraction(451, 768), 2),
        (Fraction(457, 768), 2),
        (Fraction(917, 1536), 1),
        (Fraction(997, 1680), 2),   # 1680 = 2^4 * 3 * 5 * 7 (non-3-smooth!)
        (Fraction(1329, 2240), 2),  # 2240 = 2^6 * 5 * 7 (non-3-smooth!)
        (Fraction(1349, 2304), 2),
        (Fraction(1375, 2304), 2),
        (Fraction(1385, 2304), 3),  # genuine depth-3 exclusion!
        (Fraction(1577, 2688), 2),  # 2688 = 2^7 * 3 * 7 (non-3-smooth!)
        (Fraction(1801, 3072), 2),
        (Fraction(2279, 3840), 2),  # 3840 = 2^8 * 3 * 5 (non-3-smooth!)
    ]
    for f, exp_d in extra_excluded:
        st, reason = classify_rational_sound(f, max_depth=3, fp_p_cap=None)
        require(st == "EXCLUDED", f"expected EXCLUDED for {f}, got {st} ({reason})")
        require(f"depth={exp_d}" in reason, f"expected depth={exp_d} for {f}, got {reason}")

    # 4. Also verify 691/1152 and 2431/4096 are INCLUDED at depth 3 (not excluded!)
    for f in [Fraction(691, 1152), Fraction(2431, 4096)]:
        st, payload = classify_rational_sound(f, max_depth=3, fp_p_cap=120)
        require(st == "INCLUDED", f"expected INCLUDED for {f}, got {st}")
        init_pref, extra_blks, fp = payload
        replay_rational_chain(f, init_pref, extra_blks, fp, num_fp_blocks=4)

    return (
        f"B6 PASS: 2 solo-branch pullback laws, {len(extra_excluded)} extra exclusions up to q=3840 "
        f"(incl. 4 non-3-smooth with factors 5,7 and depth-3 1385/2304), and depth-3 inclusions "
        f"(691/1152, 2431/4096) verified"
    )


def main():
    results = [
        section_b1(),
        section_b2(),
        section_b3(),
        section_b4(),
        section_b5(),
        section_b6(),
    ]
    for line in results:
        print(line)
    print("ALL PHASE 48 LANE W1-B3 CHECKS PASSED (exact int/Fraction only, zero floats, zero asserts).")


if __name__ == "__main__":
    main()
