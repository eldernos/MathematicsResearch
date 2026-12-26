"""Exact integer/rational verification for Phase 90 Package E (Natural order).

Verifies:
1. Unconditional strict head bounds, open interval nesting, base-dividing
   primes (2 and 5), exact 2-adic/5-adic valuations of I_i, and the
   sharpened clearing threshold (i >= 4 and k_i >= h + 1).
2. Exact signed one-step (including executed p_i | d at d = 103, p_27 = 103)
   and two-step (i >= 6, for both z_i and y_i) carry recursions across
   intra-class steps and length crossings (7->11 and 97->101), plus exact
   equality of adjacent passing rationals (d = 14121 at (97, 101)).
3. Exact distinction between slot-test denominator d and stabilized two-class
   minimum q_0 = d_0 / rad(d_0), plus Theorem A (exact unreduced pullback
   redundancy for y_i(x), z_i(x), valuations, CRT/unit conditions, and
   transitions for i > i_0, including an anchor with p_{i_0} | d).
4. Finite slot checks for d = 1 and small d coprime to 10 through p_70 = 349.
5. Mandatory final-two-residue deletion control (Theorem B: 2-omission break
   on G_hat and adjacent-slot passes vs 3-omission restoration) and multi-slot
   exact-carry obstruction keeping all final r primes and heads unmodified
   (Theorem C, with failing lifts selected in the no-wraparound interval
   L_i < E' < 2 L_i, for r = 2 across length crossing 97->101, r = 2
   intra-class for d in {1, 3, 7, 9, 11} with nonzero base-power residue
   e_{i,2}, r = 3 three-slot chain, and maximal-cleared G_hat two-slot chain).
6. Deliberate negative/corrupt-input controls without relying on assert:
   endpoint exclusion, insufficient height, sharp-vs-coarse compatibility
   bounds, corrupt-carry and corrupt-unit rejection, Theorem A anchor
   counterexamples (B1), Theorem C wraparound witness (B2), M1 scope
   witnesses (y_26 > D_24 and first-slot clearing loss mod 1000), and M2
   range/non-minimal-height witnesses (10 !| I_3 and d=1, h=1, i=26).
"""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod
import sys


def require(condition, message):
    if not condition:
        raise ValueError(f"Verification failed: {message}")


def primes_through(limit):
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for mult in range(p * p, limit + 1, p):
                flags[mult] = False
    sieve = [p for p in range(2, limit + 1) if flags[p]]
    trial = [
        p for p in range(2, limit + 1)
        if all(p % j for j in range(2, isqrt(p) + 1))
    ]
    require(sieve == trial, "prime list sieve vs trial division")
    return sieve


def v_prime(n, q):
    require(n > 0, "valuation of nonpositive integer")
    count = 0
    while n % q == 0:
        count += 1
        n //= q
    return count


def rad(n):
    require(n >= 1, "rad of nonpositive integer")
    r = 1
    m = n
    f = 2
    while f * f <= m:
        if m % f == 0:
            r *= f
            while m % f == 0:
                m //= f
        f += 1
    if m > 1:
        r *= m
    return r


def min_height(d):
    require(d >= 1 and gcd(d, 10) == 1, "d coprime to 10")
    h = 0
    while 10 ** (h + 1) < 9 * d:
        h += 1
    require(10 ** (h + 1) > 9 * d, "strict 10^(h+1) > 9d")
    return h


def signed_window(num, denom, pow10):
    return denom < (10 ** (pow10 + 1)) * num < 10 * denom


def grid_hit(V, S, d, m):
    """Return unique rational in (V + 10^(-S-1), V + 10^(-S)) cap (d*10^m)^(-1) Z, or None."""
    scale = d * (Fraction(10) ** m)
    lower = scale * (V + Fraction(1, 10 ** (S + 1)))
    upper = scale * (V + Fraction(1, 10 ** S))
    a = lower.numerator // lower.denominator + 1
    return Fraction(a) / scale if a < upper else None


def build_states(primes):
    states = []
    terms = []
    V = Fraction(0)
    I, D, S = 0, 1, 0
    for idx, p in enumerate(primes, 1):
        k = len(str(p))
        start = S
        S += k
        a = Fraction(10 ** (k - 1), p)
        # Strict head bounds for every prime including 2 and 5
        require(Fraction(1, 10) < a < Fraction(1) - Fraction(1, 10 ** k), f"head bounds at p={p}")
        V_prev = V
        V = V + a / (10 ** start)
        if idx > 1:
            # Strict open interval nesting: closure(A_i) subset A_{i-1}
            S_prev = start
            require(V_prev + Fraction(1, 10 ** (S_prev + 1)) < V + Fraction(1, 10 ** (S + 1)), f"left nest {p}")
            require(V + Fraction(1, 10 ** S) < V_prev + Fraction(1, 10 ** S_prev), f"right nest {p}")
        P = 1 if p in (2, 5) else p
        D_prev = D
        D *= P
        I = P * (10 ** k) * I + (D * (10 ** (2 * k - 1))) // p
        require(I == D * (10 ** S) * V, f"initialized carry at p={p}")
        require(gcd(I, D) == 1, f"exact off-base denominator at p={p}")
        terms.append((p, k - 1 - start))
        states.append({
            "idx": idx,
            "p": p,
            "k": k,
            "start": start,
            "S": S,
            "D": D,
            "D_prev": D_prev,
            "I": I,
            "V": V,
            "terms": list(terms),
        })
    return states


def check_valuations_and_recursions(states):
    # 1. Exact 2-adic and 5-adic valuations of I_i
    early_expected = {
        1: (0, 1),  # p=2, I=5
        2: (5, 1),  # p=3, I=160
        3: (1, 0),  # p=5, I=1606
        4: (1, 2),  # p=7, I=112450
        5: (5, 3),  # p=11 (crossing 1->2), I=123716000
    }
    for st in states:
        idx, p, k, I = st["idx"], st["p"], st["k"], st["I"]
        v2, v5 = v_prime(I, 2), v_prime(I, 5)
        if idx in early_expected:
            require((v2, v5) == early_expected[idx], f"early valuation at i={idx}")
        else:
            require((v2, v5) == (2 * k - 1, 2 * k - 1), f"late valuation at i={idx}, p={p}")
        if idx >= 4:
            require(min(v2, v5) == 2 * k - 1, f"10^(2k-1) || I at i={idx}")
            if idx >= 6:
                require((I // (10 ** (2 * k - 1))) % 10 == st["D_prev"] % 10, f"leading mod-10 at i={idx}")

    # 2. Exact signed tests, sharpened threshold, one-step & two-step carry recursions
    test_ds = (1, 3, 7, 9, 11, 21, 63, 77, 101, 103, 14121)
    hits_by_d = {}
    hit_pts_by_d = {}
    one_step_regular = 0
    p_div_d_steps = 0
    two_step_checks = 0
    adj_hit_comparisons = 0

    for d in test_ds:
        h = min_height(d)
        prev = None
        prev2 = None
        prev_pt = None
        z_hits = []
        y_hits = []
        pts = {}
        for st in states:
            idx, p, k, start, S, D, I, V = (
                st["idx"], st["p"], st["k"], st["start"], st["S"], st["D"], st["I"], st["V"]
            )
            L = lcm(D, d)
            M = L // d
            ell = k + h
            N = (L // D) * I
            E = (-N) % (M * (10 ** ell))
            passes_E = signed_window(E, L, 0)
            pt = grid_hit(V, S, d, start - h)
            require((pt is not None) == passes_E, f"lattice vs E at i={idx}, d={d}")
            if pt is not None:
                require(pt == Fraction(N + E, L * (10 ** S)), f"reconstructed point at i={idx}, d={d}")
                z_hits.append((idx, p))
                pts[(idx, p)] = pt
                if prev_pt is not None:
                    require(pt == prev_pt, f"adjacent passing rationals must match at i={idx}, d={d}")
                    adj_hit_comparisons += 1
            prev_pt = pt

            cur = None
            if idx >= 4 and k >= h + 1:
                # Sharpened threshold: 10^ell | N and all CRT exponents >= 0
                require(N % (10 ** ell) == 0, f"10^ell | N at i={idx}, d={d}")
                require(E % (10 ** ell) == 0, f"10^ell | E at i={idx}, d={d}")
                z = E // (10 ** ell)
                require(signed_window(z, L, ell) == passes_E, f"z window at i={idx}, d={d}")
                K = (N // (10 ** ell) + z) // M
                require(M * K == N // (10 ** ell) + z, f"exact K at i={idx}, d={d}")
                # Check nonnegative exponents and CRT reconstruction
                m_i = start - h
                for prime, exp_off in st["terms"]:
                    if prime in (2, 5):
                        require(m_i + exp_off >= 1, f"base prime clear exponent at i={idx}, d={d}, p={prime}")
                    else:
                        require(m_i + exp_off >= 0, f"off-base exponent at i={idx}, d={d}, p={prime}")
                if idx <= 35:
                    z_crt = 0
                    for prime, exp_off in st["terms"]:
                        if M % prime == 0:
                            r_p = (-(L // prime) * pow(10, m_i + exp_off, prime)) % prime
                            require(r_p != 0, f"unit residue at i={idx}, d={d}, prime={prime}")
                            Mp = M // prime
                            z_crt = (z_crt + r_p * Mp * pow(Mp, -1, prime)) % M
                    require(z_crt == z, f"CRT reconstruction at i={idx}, d={d}")
                # Maximal base-cleared grid G_hat
                N_hat = N // (10 ** (2 * k - 1))
                y = (-N_hat) % M
                K_hat = (N_hat + y) // M
                passes_y = signed_window(y, L, 2 * k - 1)
                pt_hat = grid_hit(V, S, d, S - 2 * k + 1)
                require((pt_hat is not None) == passes_y, f"G_hat lattice vs y at i={idx}, d={d}")
                # Exact equivalence: G_hat pass <=> 10^(k-1-h) | z and G pass
                require(passes_y == (passes_E and (z % (10 ** (k - 1 - h)) == 0)), f"G_hat equiv at i={idx}, d={d}")
                if passes_y:
                    y_hits.append((idx, p))

                cur = {
                    "idx": idx, "p": p, "k": k, "L": L, "M": M,
                    "z": z, "K": K, "y": y, "K_hat": K_hat, "passes": passes_E,
                }
                # Check exact one-step carry recursion (both p !| d and p | d)
                if prev is not None and p not in (2, 5):
                    require(idx >= 5, "one-step cleared recursion requires i >= 5")
                    C = K - (10 ** prev["k"]) * prev["K"]
                    C_hat = K_hat - (10 ** (2 * prev["k"] - k)) * prev["K_hat"]
                    if d % p != 0:
                        z_tilde = p * (10 ** prev["k"]) * prev["z"] - prev["L"] * (10 ** (k - 1 - h))
                        require(z == z_tilde + M * C, f"1-step z carry at i={idx}, d={d}")
                        require(C == -(z_tilde // M), f"1-step C floor at i={idx}, d={d}")
                        y_tilde = p * (10 ** (2 * prev["k"] - k)) * prev["y"] - prev["L"]
                        require(y == y_tilde + M * C_hat, f"1-step y carry at i={idx}, d={d}")
                        one_step_regular += 1
                    else:
                        # Pre-stabilization prime dividing d: M_i = M_{i-1}, L_i = L_{i-1}
                        require(M == prev["M"] and L == prev["L"], f"p|d M,L invariant at i={idx}, d={d}")
                        z_tilde = (10 ** prev["k"]) * prev["z"] - (prev["L"] // p) * (10 ** (k - 1 - h))
                        require(z == z_tilde + M * C, f"p|d 1-step z carry at i={idx}, d={d}")
                        y_tilde = (10 ** (2 * prev["k"] - k)) * prev["y"] - (prev["L"] // p)
                        require(y == y_tilde + M * C_hat, f"p|d 1-step y carry at i={idx}, d={d}")
                        p_div_d_steps += 1
                # Check exact two-step carry recursion for BOTH z and y (i >= 6)
                if prev2 is not None and prev is not None and p not in (2, 5) and prev["p"] not in (2, 5):
                    require(idx >= 6, "two-step cleared recursion requires i >= 6")
                    if d % p != 0 and d % prev["p"] != 0:
                        C_prev = prev["K"] - (10 ** prev2["k"]) * prev2["K"]
                        C_cur = K - (10 ** prev["k"]) * prev["K"]
                        z_two = (
                            p * prev["p"] * (10 ** (prev["k"] + prev2["k"])) * prev2["z"]
                            - prev2["L"] * (
                                p * (10 ** (2 * prev["k"] - 1 - h))
                                + prev["p"] * (10 ** (k - 1 - h))
                            )
                            + M * ((10 ** prev["k"]) * C_prev + C_cur)
                        )
                        require(z == z_two, f"2-step z carry at i={idx}, d={d}")
                        C_hat_prev = prev["K_hat"] - (10 ** (2 * prev2["k"] - prev["k"])) * prev2["K_hat"]
                        C_hat_cur = K_hat - (10 ** (2 * prev["k"] - k)) * prev["K_hat"]
                        y_two = (
                            p * prev["p"] * (10 ** (2 * prev2["k"] + prev["k"] - k)) * prev2["y"]
                            - prev2["L"] * (p * (10 ** (2 * prev["k"] - k)) + prev["p"])
                            + M * ((10 ** (2 * prev["k"] - k)) * C_hat_prev + C_hat_cur)
                        )
                        require(y == y_two, f"2-step y carry at i={idx}, d={d}")
                        two_step_checks += 1
            prev2 = prev
            prev = cur
        hits_by_d[d] = (z_hits, y_hits)
        hit_pts_by_d[d] = pts

    require(one_step_regular >= 500, f"expected >=500 regular 1-step checks, got {one_step_regular}")
    require(p_div_d_steps >= 1, f"expected >=1 executed p_i|d branch, got {p_div_d_steps}")
    require(two_step_checks >= 500, f"expected >=500 2-step checks, got {two_step_checks}")
    require(adj_hit_comparisons >= 1, f"expected >=1 adjacent hit comparison, got {adj_hit_comparisons}")
    return hits_by_d, hit_pts_by_d, {
        "one_step_regular": one_step_regular,
        "p_div_d_steps": p_div_d_steps,
        "two_step_checks": two_step_checks,
        "adj_hit_comparisons": adj_hit_comparisons,
    }


def check_d_vs_stabilized_and_pullback(states):
    # 1. Fiber of q_0 = d_0 / rad(d_0)
    for d0 in (1, 3, 7, 21, 33, 77):
        require(d0 // rad(d0) == 1, f"squarefree fiber q_0=1 at {d0}")
    for d0 in (9, 63, 99):
        require(d0 // rad(d0) == 3, f"q_0=3 fiber at {d0}")

    # 2. Anchored synthetic rationals x = K / (9 * 10^m) testing d_0 = 9 / gcd(9, K)
    st_cross = states[25]  # p_26 = 101 (crossing 97->101)
    d = 9
    h = min_height(d)
    m_anchor = st_cross["start"] - h
    for K, exp_d0, exp_q0 in ((1, 9, 3), (3, 3, 1), (9, 1, 1)):
        x = Fraction(K, d * (10 ** m_anchor))
        d0 = d // gcd(d, K)
        require(d0 == exp_d0, f"d_0 formula K={K}")
        for idx in (26, 27, 28):
            st = states[idx - 1]
            rem = st["D"] * (10 ** st["S"]) * x - st["I"]
            require(rem.denominator == exp_q0, f"stabilized denom for d0={d0} at i={idx}")

    # 3. Theorem A (Exact Pullback Redundancy): unreduced pullbacks y_i(x) and z_i(x)
    #    for arbitrary x = K / (d * 10^M) with m_hat_{i_0} > M, k_{i_0} >= h + 1,
    #    and transitions starting strictly at i > i_0 (including anchor p_{27}=103 | d=103).
    pullback_cases = (
        (1, 20, 32, 10, 1234567891),
        (3, 20, 32, 10, 1234567891),
        (9, 20, 32, 10, 1234567891),
        (103, 27, 35, 10, 1234567891),  # p_{i_0} = 103 | d, p_i !| 10d for all i > i_0
    )
    pullback_val_checks = 0
    for d, i0, i_end, M_exp, K_val in pullback_cases:
        h = min_height(d)
        x = Fraction(K_val, d * (10 ** M_exp))
        prev_y = None
        prev_z = None
        prev_k = None
        prev_L = None
        for idx in range(i0, i_end):
            st = states[idx - 1]
            p, k, S, D, I = st["p"], st["k"], st["S"], st["D"], st["I"]
            m_hat = S - 2 * k + 1
            require(m_hat > M_exp and k >= h + 1, f"ThmA anchor hyps at i={idx}, d={d}")
            L = lcm(D, d)
            M_mod = L // d
            N = (L // D) * I
            N_hat = N // (10 ** (2 * k - 1))
            N_ell = N // (10 ** (k + h))
            y_x = M_mod * (10 ** (m_hat - M_exp)) * K_val - N_hat
            z_x = (10 ** (k - 1 - h)) * y_x
            require(y_x == L * (10 ** m_hat) * (x - st["V"]), f"pullback y_x def i={idx}, d={d}")
            require(z_x == L * (10 ** (S - k - h)) * (x - st["V"]), f"pullback z_x def i={idx}, d={d}")
            require((y_x + N_hat) % M_mod == 0, f"pullback y prime CRT i={idx}, d={d}")
            require((z_x + N_ell) % M_mod == 0, f"pullback z prime CRT i={idx}, d={d}")
            require(gcd(y_x, M_mod) == 1 and gcd(z_x, M_mod) == 1, f"pullback unit residues i={idx}, d={d}")
            require((y_x + N_hat) % (10 ** (m_hat - M_exp)) == 0, f"pullback 10-adic i={idx}, d={d}")
            require(y_x != 0 and z_x != 0, f"pullback nonzero i={idx}, d={d}")
            require(v_prime(abs(y_x), 2) == 0 and v_prime(abs(y_x), 5) == 0, f"pullback y_x units at 2,5 i={idx}, d={d}")
            require(v_prime(abs(z_x), 2) == k - 1 - h and v_prime(abs(z_x), 5) == k - 1 - h, f"pullback z_x vals i={idx}, d={d}")
            pullback_val_checks += 1
            if prev_y is not None:
                # Transitions strictly for i > i_0 where p_i !| 10d
                require(d % p != 0, f"ThmA transition prime coprime to d at i={idx}, d={d}")
                require(y_x == p * (10 ** (2 * prev_k - k)) * prev_y - prev_L, f"pullback y carry i={idx}, d={d}")
                require(z_x == p * (10 ** prev_k) * prev_z - prev_L * (10 ** (k - 1 - h)), f"pullback z carry i={idx}, d={d}")
            prev_y, prev_z, prev_k, prev_L = y_x, z_x, k, L
    require(pullback_val_checks == 44, f"expected 44 pullback valuation checks, got {pullback_val_checks}")


def check_deletion_control_and_obstruction(states):
    results = {}

    # A. Theorem B at p_26 = 101 (crossing 97->101), d = 1, h = 0
    st26 = states[25]
    p, k, start, S, D, I, V = (
        st26["p"], st26["k"], st26["start"], st26["S"], st26["D"], st26["I"], st26["V"]
    )
    G2 = 97 * 101
    B2 = D // G2
    # A1. Phase 89 G_26 (10^3 | I_26) with 2 omissions (97, 101)
    z26 = (-(I // (10 ** k))) % D
    z_ret = z26 % B2
    g26_hits, g26_misses = 0, 0
    for t in range(G2):
        cand = z_ret + t * B2
        if gcd(cand, G2) != 1:
            continue
        if signed_window(cand, D, k):
            g26_hits += 1
        else:
            g26_misses += 1
    require((g26_hits, g26_misses) == (9, 9591), "Phase 89 G_26 2-omission counts")

    # A2. Maximal base-cleared G_hat_26 (= G_25 at this d=1, h=0 crossing!) with 2 omissions (97, 101)
    y26 = (-(I // (10 ** (2 * k - 1)))) % D
    y_ret2 = y26 % B2
    ghat2_hits, ghat2_misses = 0, 0
    for t in range(G2):
        cand = y_ret2 + t * B2
        if gcd(cand, G2) != 1:
            continue
        if signed_window(cand, D, 2 * k - 1):
            ghat2_hits += 1
        else:
            ghat2_misses += 1
    require((ghat2_hits, ghat2_misses) == (0, 9600), "G_hat_26 2-omission break: 0 hits")

    # A3. G_hat_26 with 3 omissions (89, 97, 101): restoration of both outcomes
    G3 = 89 * 97 * 101
    B3 = D // G3
    y_ret3 = y26 % B3
    lo_y = D // (10 ** (2 * k)) + 1
    hi_y = D // (10 ** (2 * k - 1))
    require(signed_window(lo_y, D, 2 * k - 1) and not signed_window(lo_y - 1, D, 2 * k - 1), "lo_y exact")
    require(signed_window(hi_y, D, 2 * k - 1) and not signed_window(hi_y + 1, D, 2 * k - 1), "hi_y exact")
    t_lo = (lo_y - y_ret3 + B3 - 1) // B3
    t_hi = (hi_y - y_ret3) // B3
    ghat3_hits = [t for t in range(max(0, t_lo), min(G3, t_hi + 1)) if gcd(y_ret3 + t * B3, G3) == 1]
    require(len(ghat3_hits) == 8, "G_hat_26 3-omission restored hits")
    # Explicit failing unit lift in upper complement
    t_fail = next(t for t in range(t_hi + 1, G3) if gcd(y_ret3 + t * B3, G3) == 1)
    require(not signed_window(y_ret3 + t_fail * B3, D, 2 * k - 1), "G_hat_26 3-omission fail lift")
    results["p101_deletion"] = (g26_hits, g26_misses, ghat2_hits, ghat2_misses, len(ghat3_hits), ghat3_hits[0], t_fail)

    # B. Theorem C helper: construct exact r-slot passing and no-wraparound failing shifts
    #    keeping all final r primes, heads, denominators, and stated decimal residues exact
    def verify_multislot_obstruction(idx_end, r, d, use_ghat=False):
        h = min_height(d)
        st_end = states[idx_end - 1]
        st_before = states[idx_end - 1 - r]
        st_first = states[idx_end - r]
        S_end, D_end, I_end = st_end["S"], st_end["D"], st_end["I"]
        L_end = lcm(D_end, d)
        M_end = L_end // d
        N_end = (L_end // D_end) * I_end
        if use_ghat:
            m = st_before["S"] - st_first["k"] + 1
            s_omit = r + 2
            last_exp = 2 * st_end["k"] - 1
        else:
            m = st_before["S"] - h
            s_omit = r + 1
            last_exp = st_end["k"] + h
        R = S_end - m
        require(R >= last_exp, f"R >= last_exp at i={idx_end}, r={r}, d={d}")
        require(10 ** last_exp > 2 * d, f"no-wraparound modulus bound at i={idx_end}, d={d}")
        # Preceding s_omit primes immediately before window {idx_end-r+1 .. idx_end}
        omit_primes = [states[j]["p"] for j in range(idx_end - r - s_omit, idx_end - r)]
        for q in omit_primes:
            require(q not in (2, 5) and d % q != 0, f"omitted prime coprime to 10d: {q}")
        G_pre = prod(omit_primes)
        B_pre = M_end // G_pre
        e = (-N_end) % (10 ** R)
        # Verify closed-form e_{i,2} when r == 2, not use_ghat, i >= 5, k_{i-1} >= h+1, p_i !| d
        if r == 2 and not use_ghat and idx_end >= 5 and st_first["k"] >= h + 1 and d % st_end["p"] != 0:
            L_prev = lcm(states[idx_end - 2]["D"], d)
            e_closed = (-L_prev * (10 ** (2 * st_end["k"] - 1))) % (10 ** R)
            require(e == e_closed, f"closed e_{{i,2}} at i={idx_end}, d={d}")
        w_true = (-((N_end + e) // (10 ** R))) % M_end
        w_ret = w_true % B_pre
        # Passing window: L_end < 10*(e + 10^R * w) < 10*L_end
        lo_w = (L_end - 10 * e) // (10 ** (R + 1)) + 1
        hi_w = (L_end - e - 1) // (10 ** R)
        require(10 * (e + (10 ** R) * lo_w) > L_end and 10 * (e + (10 ** R) * (lo_w - 1)) <= L_end, "lo_w exact")
        require(e + (10 ** R) * hi_w < L_end and e + (10 ** R) * (hi_w + 1) >= L_end, "hi_w exact")
        t_lo = (lo_w - w_ret + B_pre - 1) // B_pre
        t_hi = (hi_w - w_ret) // B_pre
        pass_ts = [
            t for t in range(max(0, t_lo), min(G_pre, t_hi + 1))
            if gcd(e + (10 ** R) * (w_ret + t * B_pre), G_pre) == 1
        ]
        require(len(pass_ts) >= 1, f"expected >=1 passing unit lift at i={idx_end}, r={r}, d={d}")
        t_pass = pass_ts[0]

        # Repaired failing window (B2): L_end < E' < 2*L_end, strictly below M_end * 10^last_exp
        lo_w_fail = (L_end - e) // (10 ** R) + 1
        hi_w_fail = (2 * L_end - e - 1) // (10 ** R)
        require(e + (10 ** R) * lo_w_fail > L_end and e + (10 ** R) * (lo_w_fail - 1) <= L_end, "lo_w_fail exact")
        require(e + (10 ** R) * hi_w_fail < 2 * L_end and e + (10 ** R) * (hi_w_fail + 1) >= 2 * L_end, "hi_w_fail exact")
        t_fail_lo = (lo_w_fail - w_ret + B_pre - 1) // B_pre
        t_fail_hi = (hi_w_fail - w_ret) // B_pre
        fail_ts = [
            t for t in range(max(0, t_fail_lo), min(G_pre, t_fail_hi + 1))
            if gcd(e + (10 ** R) * (w_ret + t * B_pre), G_pre) == 1
        ]
        require(len(fail_ts) >= 1, f"expected >=1 no-wraparound failing unit lift at i={idx_end}, r={r}, d={d}")
        t_fail = fail_ts[0]
        E_fail = e + (10 ** R) * (w_ret + t_fail * B_pre)
        require(L_end < E_fail < 2 * L_end < M_end * (10 ** last_exp), "no-wraparound failing interval")

        # Check BOTH passing and failing shifts explicitly across ALL slots in window
        for kind, t_val in (("pass", t_pass), ("fail", t_fail)):
            w_cand = w_ret + t_val * B_pre
            alpha = (((w_true - w_cand) // B_pre) * pow(d, -1, G_pre)) % G_pre
            delta = Fraction(alpha, G_pre * (10 ** m))
            window_pts = []
            prev_K = None
            prev_z = None
            prev_K_hat = None
            prev_y = None
            prev_k = None
            prev_L = None
            for jj in range(idx_end - r, idx_end + 1):
                stj = states[jj - 1]
                pj, kj, st_start, Sj, Dj, Ij, Vj = (
                    stj["p"], stj["k"], stj["start"], stj["S"], stj["D"], stj["I"], stj["V"]
                )
                Vp = Vj + delta
                Ip_frac = Dj * (10 ** Sj) * Vp
                require(Ip_frac.denominator == 1, f"integrality at slot {jj}")
                Ip = int(Ip_frac)
                require(gcd(Ip, Dj) == 1, f"exact denominator D_j preserved at slot {jj}")
                # Check EVERY prime residue outside G_pre (including ALL final r primes!)
                for pt, _ in stj["terms"]:
                    if pt not in (2, 5) and G_pre % pt != 0:
                        require((Ip - Ij) % pt == 0, f"prime residue {pt} preserved at slot {jj}")
                if jj >= idx_end - r + 1:
                    # Head a_j is unmodified because Vp_j - Vp_{j-1} = V_j - V_{j-1}
                    Lj = lcm(Dj, d)
                    Mj = Lj // d
                    Nj = (Lj // Dj) * Ip
                    require(Nj % (10 ** (kj + h)) == 0, f"10^ell | N' at slot {jj}")
                    if jj >= idx_end - r + 2 or use_ghat:
                        require(Nj % (10 ** (2 * kj - 1)) == 0, f"10^(2k-1) | N' at slot {jj}")
                    if jj == idx_end:
                        require((-Nj) % (10 ** R) == e, f"N'_i mod 10^R preserved at slot {jj}")
                    grid_m = (Sj - 2 * kj + 1) if use_ghat else (st_start - h)
                    pt_j = grid_hit(Vp, Sj, d, grid_m)
                    if kind == "pass":
                        require(pt_j is not None, f"expected pass at slot {jj}")
                        window_pts.append(pt_j)
                        # Check exact carry C'_j = 0 and z'_j = z_tilde'_j on G_j
                        ell_j = kj + h
                        zj = (-(Nj // (10 ** ell_j))) % Mj
                        Kj = (Nj // (10 ** ell_j) + zj) // Mj
                        if prev_K is not None:
                            require(Kj - (10 ** prev_k) * prev_K == 0, f"C'=0 at slot {jj}")
                            z_tilde_j = pj * (10 ** prev_k) * prev_z - prev_L * (10 ** (kj - 1 - h))
                            require(zj == z_tilde_j, f"cleared adjacent z'=z_tilde' at slot {jj}")
                        prev_K = Kj
                        prev_z = zj
                        if use_ghat:
                            Nj_hat = Nj // (10 ** (2 * kj - 1))
                            yj = (-Nj_hat) % Mj
                            Kj_hat = (Nj_hat + yj) // Mj
                            if prev_k is not None:
                                require(Kj_hat - (10 ** (2 * prev_k - kj)) * prev_K_hat == 0, f"C_hat'=0 at slot {jj}")
                                y_tilde_j = pj * (10 ** (2 * prev_k - kj)) * prev_y - prev_L
                                require(yj == y_tilde_j, f"cleared adjacent y'=y_tilde' at slot {jj}")
                            prev_K_hat = Kj_hat
                            prev_y = yj
                        prev_k = kj
                        prev_L = Lj
                    else:
                        if jj == idx_end:
                            require(pt_j is None, f"expected fail at end slot {jj}")
                            require((-Nj) % (Mj * (10 ** last_exp)) == E_fail, "exact no-wraparound E'_i")
            if kind == "pass":
                require(len(set(window_pts)) == 1, f"all {r} slots force same rational")
        return omit_primes, e != 0, len(pass_ts), len(fail_ts)

    # C1. r=2 crossing 97->101, d=1
    results["c_cross_r2_d1"] = verify_multislot_obstruction(26, 2, 1, use_ghat=False)
    # C2. r=2 intra-class (191, 193), d in {1, 3, 7, 9, 11} (nonzero e_{i,2})
    c_intra = {}
    b_adj_counts = {}
    for d in (1, 3, 7, 9, 11):
        c_intra[d] = verify_multislot_obstruction(44, 2, d, use_ghat=False)
        # Verify Theorem B directly on A_44 cap G_43: 2-omission (191, 193) has <=1 lift,
        # while 3-omission (181, 191, 193) restores passing unit lifts
        st42, st43, st44 = states[41], states[42], states[43]
        h = min_height(d)
        require(9 * d * st43["p"] * st44["p"] < 10 ** (st43["k"] + st44["k"] + h + 1), f"Lambda_2^(2) < 1 for d={d}")
        L44 = lcm(st44["D"], d)
        M44 = L44 // d
        N44 = (L44 // st44["D"]) * st44["I"]
        R44 = st43["k"] + st44["k"] + h
        e44 = (-N44) % (10 ** R44)
        w44 = (-((N44 + e44) // (10 ** R44))) % M44
        lo44 = (L44 - 10 * e44) // (10 ** (R44 + 1)) + 1
        hi44 = (L44 - e44 - 1) // (10 ** R44)
        counts_2_3 = []
        for G_om in (st43["p"] * st44["p"], st42["p"] * st43["p"] * st44["p"]):
            B_om = M44 // G_om
            w_r = w44 % B_om
            tl = (lo44 - w_r + B_om - 1) // B_om
            th = (hi44 - w_r) // B_om
            hits_om = [
                t for t in range(max(0, tl), min(G_om, th + 1))
                if gcd(e44 + (10 ** R44) * (w_r + t * B_om), G_om) == 1
            ]
            counts_2_3.append(len(hits_om))
        require(counts_2_3[0] <= 1 and counts_2_3[1] >= 1, f"ThmB adj 2-vs-3 at d={d}: {counts_2_3}")
        b_adj_counts[d] = tuple(counts_2_3)
    results["c_intra_r2"] = c_intra
    results["b_adj_193"] = b_adj_counts
    # C3. r=3 three-slot exact-carry chain at [61, 67, 71], d=1
    results["c_r3_d1"] = verify_multislot_obstruction(20, 3, 1, use_ghat=False)
    # C4. r=2 maximal base-cleared G_hat chain at (97, 101), d=1 (4 preceding primes)
    results["c_ghat_r2_d1"] = verify_multislot_obstruction(26, 2, 1, use_ghat=True)

    return results


def check_negative_controls(states):
    # 1. Strict endpoints excluded
    require(not signed_window(1, 10, 0) and not signed_window(1, 1, 0), "strict endpoints")

    # 2. Insufficient h breaks adjacent compatibility (d=7, h=0 at p=2,3)
    st1, st2 = states[0], states[1]
    p1 = grid_hit(st1["V"], st1["S"], 7, st1["start"])
    p2 = grid_hit(st2["V"], st2["S"], 7, st2["start"])
    require(p1 == Fraction(4, 7) and p2 == Fraction(19, 35) and p1 != p2, "insufficient h control")

    # 3. Sharpness vs sufficiency of a_i < 1 - 10^(-k_i):
    #    - For d=11, h=1: coarse sum fails at k=1 (1.1 > 1) but already holds at k=3 (0.9911 < 1).
    #    - For d=111, h=2, k=3 = h+1 (inside Prop. 2's range): coarse sum 1.00011 > 1 fails,
    #      while the sharp bound 1 - 9d/10^(h+1) = 1/1000 > 0 holds uniformly.
    require(min_height(11) == 1, "min_height(11)==1")
    require(Fraction(9 * 11, 100) + Fraction(11, 100) > 1, "d=11 k=1 coarse fails")
    require(Fraction(9 * 11, 100) + Fraction(11, 10000) < 1, "d=11 k=3 coarse holds")
    require(min_height(111) == 2, "min_height(111)==2")
    require(Fraction(9 * 111, 1000) + Fraction(111, 100000) > 1, "d=111 h=2 k=3 coarse fails")
    require(1 - Fraction(9 * 111, 1000) > 0, "d=111 h=2 sharp bound holds")

    # 4. Deliberate corrupt-carry rejection (perturbing C_i by +1 breaks z_i = z_tilde + M_i C_i)
    st25, st26 = states[24], states[25]
    D25, D26 = st25["D"], st26["D"]
    z25 = (-(st25["I"] // (10 ** st25["k"]))) % D25
    z26 = (-(st26["I"] // (10 ** st26["k"]))) % D26
    K25 = (st25["I"] // (10 ** st25["k"]) + z25) // D25
    K26 = (st26["I"] // (10 ** st26["k"]) + z26) // D26
    z_tilde = 101 * (10 ** st25["k"]) * z25 - D25 * (10 ** (st26["k"] - 1))
    C_true = K26 - (10 ** st25["k"]) * K25
    require(z26 == z_tilde + D26 * C_true, "true crossing carry holds")
    rejected = False
    try:
        require(z26 == z_tilde + D26 * (C_true + 1), "corrupt carry")
    except ValueError:
        rejected = True
    require(rejected, "corrupt carry must be rejected")

    # 5. Deliberate corrupt-unit distinction at nonzero e_{44,2}: naive gcd(w, G) != true unit condition
    st44 = states[43]
    I44 = st44["I"]
    R44 = 6
    e44 = (-I44) % (10 ** R44)
    require(e44 != 0 and e44 % 173 != 0, "nonzero e at slot 44 coprime to 173")
    require(gcd(0, 173) == 173 and gcd(e44 + (10 ** R44) * 0, 173) == 1, "unit condition distinction")

    # 6. B1 negative controls: necessity of Theorem A's anchor hypotheses
    st5, st6 = states[4], states[5]
    N_hat6 = st6["I"] // (10 ** (2 * st6["k"] - 1))
    # 6a. m_hat_{i_0} = M violates m_hat_{i_0} > M (d=1, h=0, i_0=6, M=5, K=1)
    y6_b1a = st6["D"] * 1 - N_hat6
    z6_b1a = 10 * y6_b1a
    require(y6_b1a == -160828028 and z6_b1a == -1608280280, "B1a exact values")
    require(v_prime(abs(z6_b1a), 2) == 3 and v_prime(abs(z6_b1a), 2) != st6["k"] - 1 - 0, "B1a v2=3 != 1")
    # 6b. k_{i_0} < h + 1 makes z_{i_0}(x) nonintegral (d=1, h=2, i_0=6, M=0, K=0)
    z6_b1b = Fraction(-N_hat6, 10)  # 10^(k_6 - 1 - h) = 10^(-1)
    require(z6_b1b == Fraction(-160831031, 10) and z6_b1b.denominator == 10, "B1b nonintegral z_6")
    # 6c. Admissible anchor with p_{i_0} | d: d=103, h=2, i_0=27, M=0, K=0 (transition INTO i_0 fails)
    st26_a, st27_a = states[25], states[26]
    h_b1c = 2
    require(10 ** (h_b1c + 1) > 9 * 103 and st27_a["k"] >= h_b1c + 1, "B1c d=103 h=2 admissible")
    require(st27_a["S"] - 2 * st27_a["k"] + 1 > 0, "B1c m_hat_{27} > M=0")
    L26_103, L27_103 = lcm(st26_a["D"], 103), lcm(st27_a["D"], 103)
    require(L26_103 == L27_103, "B1c L_27 == L_26")
    y26_b1c = -(((L26_103 // st26_a["D"]) * st26_a["I"]) // (10 ** (2 * st26_a["k"] - 1)))
    y27_b1c = -(((L27_103 // st27_a["D"]) * st27_a["I"]) // (10 ** (2 * st27_a["k"] - 1)))
    rhs_b1c = 103 * (10 ** (2 * st26_a["k"] - st27_a["k"])) * y26_b1c - L26_103
    require(y27_b1c != 0 and rhs_b1c == 103 * y27_b1c and rhs_b1c != y27_b1c, "B1c transition into i_0=27 fails")

    # 7. B2 negative control: exact wraparound witness at i=26, r=2, d=1, h=0, t=5836 (alpha=76036)
    G_b2 = 79 * 83 * 89
    B_b2 = D26 // G_b2
    R_b2 = 5
    e_b2 = (-st26["I"]) % (10 ** R_b2)
    require(G_b2 == 583573 and e_b2 == 0, "B2 witness setup")
    w_true_b2 = (-((st26["I"] + e_b2) // (10 ** R_b2))) % D26
    w_ret_b2 = w_true_b2 % B_b2
    t_b2 = 5836
    w_cand_b2 = w_ret_b2 + t_b2 * B_b2
    alpha_b2 = (((w_true_b2 - w_cand_b2) // B_b2) * pow(1, -1, G_b2)) % G_b2
    E_b2 = e_b2 + (10 ** R_b2) * w_cand_b2
    E_b2_mod = E_b2 % (1000 * D26)
    require(alpha_b2 == 76036 and gcd(E_b2, G_b2) == 1, "B2 witness alpha=76036 and unit")
    require(D26 < E_b2 < (10 ** R_b2) * D26, "B2 E' lies in naive upper complement")
    require(signed_window(E_b2_mod, D26, 0), "B2 E' mod 1000M wraps back into passing window")
    # Independent direct-sum check that slot 26 passes G_26 under this shift
    delta_b2 = Fraction(alpha_b2, G_b2 * (10 ** 44))
    require(grid_hit(st26["V"] + delta_b2, st26["S"], 1, st26["start"]) is not None, "B2 wraparound passes G_26")

    # 8. M1 scope witnesses:
    # 8a. True y_26 already exceeds D_24 (so y_i < D_{i-2} is conditional on a hatted hit)
    y26_true = (-(st26["I"] // (10 ** (2 * st26["k"] - 1)))) % D26
    require(y26_true > states[23]["D"], "M1 true y_26 > D_24")
    # 8b. Ordinary passing lift t=0 (alpha=81872) changes N_25 by 800 mod 1000 while keeping mod 100
    w_cand_t0 = w_ret_b2
    alpha_t0 = (((w_true_b2 - w_cand_t0) // B_b2) * pow(1, -1, G_b2)) % G_b2
    require(alpha_t0 == 81872, "M1 t=0 alpha=81872")
    I25_t0 = int(D25 * (10 ** st25["S"]) * (st25["V"] + Fraction(alpha_t0, G_b2 * (10 ** 44))))
    require((I25_t0 - st25["I"]) % 100 == 0 and (I25_t0 - st25["I"]) % 1000 == 800, "M1 N_25 shifts by 800 mod 1000")

    # 9. M2 range & non-minimal height controls:
    # 9a. Proposition 2(4) requires i >= 6: at i=5, d=1, h=0, 10 !| I_3
    require(states[2]["I"] == 1606 and states[2]["I"] % 10 != 0, "M2 i=3 not cleared by 10")
    # 9b. Crossing e_{i,2} = 0 requires h = 0: admissible d=1, h=1 at i=26 gives e_{26,2} = 300000 mod 10^6
    h_nonmin = 1
    require(10 ** (h_nonmin + 1) > 9 * 1 and st25["k"] >= h_nonmin + 1, "M2 d=1 h=1 admissible at i=26")
    R_nonmin = st25["k"] + st26["k"] + h_nonmin  # 2 + 3 + 1 = 6
    e_nonmin = (-st26["I"]) % (10 ** R_nonmin)
    e_nonmin_closed = (-D25 * (10 ** (2 * st26["k"] - 1))) % (10 ** R_nonmin)
    require(R_nonmin == 6 and e_nonmin == e_nonmin_closed == 300000, "M2 d=1 h=1 i=26 e_{26,2}=300000")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(newline="\n")

    primes = primes_through(349)
    require(len(primes) == 70 and primes[-1] == 349, "70 primes through 349")
    states = build_states(primes)
    hits_by_d, hit_pts_by_d, cov = check_valuations_and_recursions(states)
    check_d_vs_stabilized_and_pullback(states)
    obs = check_deletion_control_and_obstruction(states)
    check_negative_controls(states)

    # Sweep all 45 positive integers d <= 111 coprime to 10 at minimal height for true adjacent cleared hits
    d_45 = [d for d in range(1, 112) if gcd(d, 10) == 1]
    require(len(d_45) == 45, "45 values of d <= 111 coprime to 10")
    adj_cleared_45 = 0
    for d in d_45:
        h = min_height(d)
        prev_hit = False
        for idx, st in enumerate(states, start=1):
            if idx >= 4 and st["k"] >= h + 1:
                cur_hit = grid_hit(st["V"], st["S"], d, st["start"] - h) is not None
                if prev_hit and cur_hit:
                    adj_cleared_45 += 1
                prev_hit = cur_hit
            else:
                prev_hit = False
    require(adj_cleared_45 == 0, "zero true adjacent cleared hits across all 45 d <= 111")

    # Verify d = 1 has zero hits across G_i (1..70) and G_hat_i (4..70)
    require(hits_by_d[1] == ([], []), "d=1 zero hits through p=349")
    # Verify d = 77 hit at p_67 = 331 (k = h+1 = 3) and subsequent miss at p_68 = 337
    require((67, 331) in hits_by_d[77][0] and (68, 337) not in hits_by_d[77][0], "d=77 hit 331 then miss 337")
    # Verify d = 14121 adjacent hits at (97, 101) yield the EXACT same rational and miss at 103
    require((25, 97) in hits_by_d[14121][0] and (26, 101) in hits_by_d[14121][0], "d=14121 crossing hits")
    require(hit_pts_by_d[14121][(25, 97)] == hit_pts_by_d[14121][(26, 101)], "d=14121 identical rational at 97,101")
    require((27, 103) not in hits_by_d[14121][0], "d=14121 miss at 103")

    g26_h, g26_m, gh2_h, gh2_m, gh3_h, gh3_t0, gh3_tf = obs["p101_deletion"]
    intra_e_nz = all(obs["c_intra_r2"][d][1] for d in (1, 3, 7, 9, 11))
    print("primes=70 max_p=349 crossings=7->11,97->101 valuations_ok=True")
    print(
        f"coverage: 1step={cov['one_step_regular']} p_div_d={cov['p_div_d_steps']} "
        f"2step_zy={cov['two_step_checks']} adj_cmp={cov['adj_hit_comparisons']} adj_cleared_scan_45={adj_cleared_45}"
    )
    print("d=1 hits_G=0 hits_Ghat=0; d=77 hit=(67,331) miss=(68,337); d=14121 identical_hits=(25,97),(26,101) miss=(27,103)")
    print(f"p=101 d=1 deletion: G_26(2-omit)={g26_h}/{g26_m} G_hat(2-omit)={gh2_h}/{gh2_m} G_hat(3-omit)={gh3_h} first_pass_t={gh3_t0} fail_t={gh3_tf}")
    adj_parts = [f"d={d}:{obs['b_adj_193'][d][0]}->{obs['b_adj_193'][d][1]}" for d in (1, 3, 7, 9, 11)]
    print(f"p=193 adj(A_44 cap G_43) 2->3 omit hits: {' '.join(adj_parts)}")
    om_c, nz_c, cnt_c, fcnt_c = obs["c_cross_r2_d1"]
    print(f"ThmC crossing(97,101) r=2 d=1 omit={om_c} e_nonzero={nz_c} pass_lifts={cnt_c} nowrap_fail_lifts={fcnt_c}")
    parts = [f"d={d}:{obs['c_intra_r2'][d][2]}/{obs['c_intra_r2'][d][3]}" for d in (1, 3, 7, 9, 11)]
    print(f"ThmC intra(191,193) r=2 omit={obs['c_intra_r2'][1][0]} e_nonzero={intra_e_nz} pass/nowrap_fail={' '.join(parts)}")
    om_3, nz_3, cnt_3, fcnt_3 = obs["c_r3_d1"]
    print(f"ThmC intra(61,67,71) r=3 d=1 omit={om_3} e_nonzero={nz_3} pass_lifts={cnt_3} nowrap_fail_lifts={fcnt_3}")
    om_g, nz_g, cnt_g, fcnt_g = obs["c_ghat_r2_d1"]
    print(f"ThmC G_hat crossing(97,101) r=2 d=1 omit={om_g} e_nonzero={nz_g} pass_lifts={cnt_g} nowrap_fail_lifts={fcnt_g}")
    print("d_vs_rad_ok=True pullback_z_val_ok=True b1_b2_m1_m2_controls_ok=True")


if __name__ == "__main__":
    main()
