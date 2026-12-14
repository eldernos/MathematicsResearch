"""Exact integer and rational verification suite for Phase 67 Team Q (Candidate D).

Checks (using exact int / fractions.Fraction arithmetic only; no assert statements):
1. Support.md exact rational certificate replay for sqrt(2): liminf W_*(n)/n^(1/3) > 1.9862
   (with global majorant A_hi on the positive constant term and monotonicity slope check).
2. Candidate D exact signed quadratic remainder equivalence, step recursion, and two-scale
   transport across prefixes of sqrt(2), phi, and second polynomial sqrt(5).
3. Universal mod-4 half-index carry identity U_k == (-1)^k A - c N_k - 2 J_k - (-1)^k t_{floor(k/2)} (mod 4)
   across sqrt(2), phi, and sqrt(5), plus exact collapse of all even-jump 1-omitting trial paths
   for phi across every genuine anchor 1 <= m <= 199 (max survival depth 44 at m = 82, 0 at step 45)
   versus exponential survival (696 paths at cut 42 from m = 9) for sqrt(2).
4. Unconditional logarithmic balanced-ternary support bound for phi and explicit dyadic-octave
   sparse balanced-ternary control (W_*(512) = 10, U_k == 0 mod 2 on 509/509 cuts 4..512,
   U_k == 0 mod 8 on upper half-octaves), plus Sidon B_2 alternating-switch non-collision control
   (|S| >= ceil(sqrt(N)), > 1.9862 N^(1/3) at N = 4096, max_{m} |sigma_m| <= 2, |Sigma(n)| <= W(n)).
5. Pell (sqrt(2)) and Fibonacci (phi) double-scale signed-neighbor theorem (s in {1, 2},
   s * 3^m <= q_k q_{k+1}), exact ternary +/-1 suffix carry law (|Delta C_1| <= 1), single-index
   unit-norm coupling q_k^2 F_m == (-1)^k 3^(2m) + (2 p_k + c q_k) 3^m R_tilde - R_tilde^2,
   and explicit single-trit erasure / zero-1 last-third witnesses.
6. Reflected binary (2 - sqrt(2), 2 - phi) 2-adic transparency identity on passing gaps
   and dyadic spike-cycle exact L^1 / L^2 retention formulas.
"""

from fractions import Fraction as Q
from math import isqrt


def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


def floor_quad(c, A, q):
    d = c * c + 4 * A
    s = isqrt(d * q * q)
    val = (-c * q + s) // 2
    # Certify exact floor: (2*val + c*q)^2 <= d*q^2 < (2*(val+1) + c*q)^2 (when 2*val + c*q >= 0)
    require(2 * val + c * q >= 0, "positive branch required")
    require((2 * val + c * q) ** 2 < d * q * q < (2 * (val + 1) + c * q) ** 2, "exact floor_quad")
    return val


def nearest_quad(c, A, q):
    d = c * c + 4 * A
    s = isqrt(d * q * q)
    val = (-c * q + 1 + s) // 2
    # Certify |q*x - val| < 1/2 <=> |2*val + c*q - sqrt(d)*q| < 1
    # i.e. (2*val - 1 + c*q)^2 < d*q^2 < (2*val + 1 + c*q)^2
    require(2 * val - 1 + c * q >= 0, "positive nearest branch")
    require((2 * val - 1 + c * q) ** 2 < d * q * q < (2 * val + 1 + c * q) ** 2, "exact nearest_quad")
    return val


def check_support_certificate():
    scale = 10**12
    roots = {}
    for n in (4, 16, 25):
        lo, hi = 0, n * scale
        target = n * (scale**3)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid**3 < target:
                lo = mid
            else:
                hi = mid
        a, b = Q(lo, scale), Q(hi, scale)
        require(a**3 < n < b**3, f"cbrt bracket {n}")
        roots[n] = (a, b)

    x, y, z = roots[4], roots[16], roots[25]
    cl, ch = Q(1325429, 10**6), Q(1325430, 10**6)
    al, ah = Q(62996, 10**5), Q(62997, 10**5)
    require(cl < (z[0] + y[0]) / (y[1] + x[1]), "C_lo")
    require((z[1] + y[1]) / (y[0] + x[0]) < ch, "C_hi")
    require(cl**3 > Q(9, 4) and al**3 < Q(1, 4) < ah**3, "cube comparisons")
    require(cl - Q(63, 100) > Q(69, 100) and Q(63, 100) ** 3 > Q(1, 4), "one-eligible margin")
    require(Q(2, 3) ** 3 * Q(3, 4) < Q(63, 100) ** 3, "two-eligible tangent margin")

    r = Q(16, 25)
    a_lo = (cl - 1) * al
    a_hi = (ch - 1) * ah
    slope_lo = cl - 2 * r * r * a_hi
    slope_hi = ch - 2 * r * r * a_lo
    require(slope_lo > Q(69, 100), "global monotonicity slope_lo > 0.69")

    ell = Q(19862, 10**4)
    m_up = (Q(2, 3) - Q(4, 1) / (ell**3)) / al
    require(0 < m_up < 1, "m_up in (0, 1)")
    const_pos = r**4 - Q(8, 15) * (r**5)
    require(const_pos > 0 and 2 * r * r * m_up > const_pos, "positive constant and grouped sign")
    global_upper = (ell**3) * (slope_hi * m_up + a_hi * const_pos - Q(23, 100) * (m_up**3))
    require(global_upper < Q(12, 5), "strict global upper bound < 12/5 at L = 1.9862")
    return Q(12, 5) - global_upper


def check_candidate_d_and_mod4():
    stats = {}
    for name, c, A in (("sqrt2", 0, 2), ("phi", -1, 1), ("sqrt5", 0, 5)):
        d_disc = c * c + 4 * A
        n_max = 400
        q_arr = [3**i for i in range(n_max + 2)]
        p_arr = [floor_quad(c, A, q) for q in q_arr]
        n_near = [nearest_quad(c, A, q) for q in q_arr]
        b_arr = [2 * p_arr[i] + c * q_arr[i] for i in range(n_max + 2)]
        f_arr = [A * q_arr[i] ** 2 - c * p_arr[i] * q_arr[i] - p_arr[i] ** 2 for i in range(n_max + 2)]

        for i in range(n_max + 1):
            require(0 < f_arr[i] < b_arr[i] + 1, f"{name} floor bracket at {i}")
            require(b_arr[i] ** 2 + 4 * f_arr[i] == d_disc * (q_arr[i] ** 2), f"{name} disc at {i}")
            di = p_arr[i + 1] - 3 * p_arr[i]
            require(di in (0, 1, 2), f"{name} trit range")
            is_one = (di == 1)
            in_mid = (1 + 3 * b_arr[i] < 9 * f_arr[i] < 4 + 6 * b_arr[i])
            require(is_one == in_mid, f"{name} middle-third iff at {i}")
            require(b_arr[i + 1] == 3 * b_arr[i] + 2 * di, f"{name} B step")
            require(f_arr[i + 1] == 9 * f_arr[i] - 3 * b_arr[i] * di - di * di, f"{name} F step")

        # Two-scale convolution transport test
        for i, j in ((0, 7), (5, 19), (24, 61), (100, 145)):
            h = 3 ** (j - i)
            v = p_arr[j] - h * p_arr[i]
            require(b_arr[j] == h * b_arr[i] + 2 * v, f"{name} two-scale B")
            require(f_arr[j] == (h * h) * f_arr[i] - h * b_arr[i] * v - v * v, f"{name} two-scale F")

        # Universal mod-4 half-index carry identity
        w = [n_near[0]] + [n_near[k] - 3 * n_near[k - 1] for k in range(1, n_max + 1)]
        t = [x % 2 for x in n_near]
        u_carry = [0] * (n_max + 1)
        u_carry[0] = A - c * w[0] - w[0] * w[0]
        w_acc = abs(w[0])
        for k in range(1, n_max + 1):
            sig = sum(w[i] * w[k - i] for i in range(k + 1))
            u_carry[k] = 3 * u_carry[k - 1] - c * w[k] - sig
            w_acc += abs(w[k])
            # Corrected wall |U_k| <= W(k) + 1/4 + |c|/2 (with W(k) = sum_{j=0}^k |w_j|)
            require(4 * abs(u_carry[k]) <= 4 * w_acc + 1 + 2 * abs(c), f"{name} carry wall at {k}")

        for k in range(n_max + 1):
            jk = 0
            for i in range(k // 2 + 1, k + 1):
                di = t[i] - (t[i - 1] if i > 0 else 0)
                jk += di * t[k - i]
            tl = t[k // 2]
            sign_k = 1 if (k % 2 == 0) else -1
            rhs = (sign_k * A - c * n_near[k] - 2 * jk - sign_k * tl) % 4
            require(u_carry[k] % 4 == rhs, f"{name} universal mod-4 carry at {k}")

        stats[name] = (b_arr[0], f_arr[0], sum(1 for x in w[1:] if x != 0))
    return stats


def check_even_jump_trees():
    # 1. Exhaustive scan of genuine phi anchors 1 <= m <= 199 under even jumps h_k in {-2, 0, +2}
    max_depth_phi = 0
    max_anchor_phi = -1
    m8_seq = None
    m82_tail = None
    for m in range(1, 200):
        qm = 3**m
        pm = floor_quad(-1, 1, qm)
        bm = 2 * pm - qm
        fm = qm * qm + pm * qm - pm * pm
        if 1 + 3 * bm < 9 * fm < 4 + 6 * bm:
            continue
        states = {(pm, fm)}
        seq = [1]
        qk = qm
        step = 0
        while states:
            step += 1
            require(step <= 100, f"phi even-jump exceeded bound at m={m}")
            q_prev = qk
            qk *= 3
            nxt = set()
            for p_prev, f_prev in states:
                b_prev = 2 * p_prev - q_prev
                for dk in (0, 2):
                    rk = 9 * f_prev - 3 * b_prev * dk - dk * dk
                    bk = 3 * b_prev + 2 * dk
                    if not (0 < rk < bk + 1):
                        continue
                    for hk in (-2, 0, 2):
                        fk = rk + hk * qk
                        if 0 < fk < bk + 1 and not (1 + 3 * bk < 9 * fk < 4 + 6 * bk):
                            nxt.add((3 * p_prev + dk, fk))
            states = nxt
            seq.append(len(states))
        survived = len(seq) - 2  # last index with len(states) > 0
        if m == 8:
            m8_seq = seq
        if m == 82:
            m82_tail = (survived, max(seq), seq[-6:])
        if survived > max_depth_phi:
            max_depth_phi = survived
            max_anchor_phi = m

    require(m8_seq == [1, 1, 1, 1, 0], f"phi m=8 sequence mismatch: {m8_seq}")
    require(max_anchor_phi == 82 and max_depth_phi == 44, f"phi max survival mismatch: {max_anchor_phi}, {max_depth_phi}")

    # 2. Contrast with sqrt(2) at anchor m = 9 up to cut 42 (696 surviving even-jump paths)
    qm = 3**9
    pm = floor_quad(0, 2, qm)
    fm = 2 * qm * qm - pm * pm
    require((pm, fm) == (27835, 53753), "sqrt2 m=9 anchor")
    states = {(pm, fm)}
    qk = qm
    for _ in range(10, 43):
        q_prev = qk
        qk *= 3
        nxt = set()
        for p_prev, f_prev in states:
            b_prev = 2 * p_prev
            for dk in (0, 2):
                rk = 9 * f_prev - 3 * b_prev * dk - dk * dk
                bk = 3 * b_prev + 2 * dk
                if not (0 < rk < bk + 1):
                    continue
                for hk in (-2, 0, 2):
                    fk = rk + hk * qk
                    if 0 < fk < bk + 1 and not (1 + 3 * bk < 9 * fk < 4 + 6 * bk):
                        nxt.add((3 * p_prev + dk, fk))
        states = nxt
    require(len(states) == 696, f"sqrt2 cut 42 count: {len(states)}")
    return max_anchor_phi, max_depth_phi, m82_tail[1], len(states)


def check_phi_support_and_obstructions():
    # 1. Verify unconditional bound n + 1 <= 2^W * ((W+2)^2/2 + (W+2) + 1) on genuine phi for 1 <= n <= 400
    n_max = 400
    n_near = [nearest_quad(-1, 1, 3**k) for k in range(n_max + 1)]
    w = [n_near[0]] + [n_near[k] - 3 * n_near[k - 1] for k in range(1, n_max + 1)]
    w_star = 0
    for n in range(1, n_max + 1):
        if w[n] != 0:
            w_star += 1
        m_budget = ((w_star + 2) ** 2) // 2 + (w_star + 2) + 1
        require(n + 1 <= (1 << w_star) * m_budget, f"phi log support inequality at {n}")

    # 2. Sparse dyadic-octave mod-2 / mod-4 zero-witness obstruction for phi
    n_oct = 512
    ws = [0] * (n_oct + 1)
    ws[0] = 2
    n_mod = 2
    for k in range(1, n_oct + 1):
        if (k & (k - 1)) == 0:
            if n_mod % 4 == 0:
                wk = -1 if (k % 2 == 0) else 1
            else:
                wk = 1 if (k % 2 == 0) else -1
            ws[k] = wk
        n_mod = (3 * n_mod + ws[k]) % 16

    us = [0] * (n_oct + 1)
    us[0] = 1 + ws[0] - ws[0] * ws[0]
    for k in range(1, n_oct + 1):
        sig = sum(ws[i] * ws[k - i] for i in range(k + 1))
        us[k] = 3 * us[k - 1] + ws[k] - sig

    w_sparse = sum(1 for x in ws[1:] if x != 0)
    even_cuts = sum(1 for k in range(4, n_oct + 1) if us[k] % 2 == 0)
    mod4_zero_cuts = sum(1 for k in range(4, n_oct + 1) if us[k] % 4 == 0)
    subband_mod4 = all(
        us[k] % 4 == 0
        for m in range(5, 10)
        for k in (
            range((1 << (m - 1)) + (1 << (m - 2)), 1 << m)
            if (m % 2 == 1)
            else range((1 << (m - 1)) + (1 << (m - 3)), (1 << (m - 1)) + (1 << (m - 2)))
        )
    )
    require(
        w_sparse == 10 and even_cuts == n_oct - 3 and mod4_zero_cuts == 286 and subband_mod4,
        "dyadic sparse phi control",
    )

    # 3. Sidon (B_2) alternating-switch non-collision control exceeding Support.md cube-root count
    # Construct Singer/Bose-type greedy B_2 set in [1, N_sidon] with alternating signs w_{s_r} = (-1)^(r-1)
    n_sidon = 4096
    sidon = []
    sums = set()
    for x in range(1, n_sidon + 1):
        cand = {x + y for y in sidon} | {2 * x}
        if sums.isdisjoint(cand):
            sidon.append(x)
            sums |= cand
    # Check |sidon| > 1.9862 * 4096^(1/3) = 1.9862 * 16 = 31.7792
    require(len(sidon) * 10000 > 19862 * 16, f"Sidon size {len(sidon)} too small")
    w_sid = [0] * (n_sidon + 1)
    for idx, pos in enumerate(sidon):
        w_sid[pos] = 1 if (idx % 2 == 0) else -1
    # Check max |sigma_m| <= 2 across all 0 <= m <= 2 * n_sidon and |Sigma(n)| <= W_*(n) for all n <= n_sidon
    sigma = [0] * (2 * n_sidon + 1)
    for i in sidon:
        for j in sidon:
            sigma[i + j] += w_sid[i] * w_sid[j]
    require(max(abs(x) for x in sigma) <= 2, "Sidon pairwise collision bound |sigma_m| <= 2")
    cum_sig = 0
    w_pref = 0
    for n in range(1, n_sidon + 1):
        cum_sig += sigma[n]
        w_pref += abs(w_sid[n])
        require(abs(cum_sig) <= w_pref, f"Sidon cumulative carry cancellation at {n}")

    return w_sparse, len(sidon), max(abs(x) for x in sigma)


def trits(n, width):
    out = []
    for _ in range(width):
        out.append(n % 3)
        n //= 3
    return out[::-1]


def check_pell_fibonacci_candidate_a():
    # 0. Exhaustive check of ternary +/-1 suffix carry lemma on all suffixes of width L = 1..6
    for width in range(1, 7):
        mod = 3**width
        for a in range(mod, 2 * mod):
            c0 = trits(a, width).count(1)
            cp = trits(a + 1, width).count(1)
            cm = trits(a - 1, width).count(1)
            require(abs(cp - c0) <= 1 and abs(cm - c0) <= 1, "suffix +/-1 carry lemma")

    # 1. Pell convergents for sqrt(2): p_0/q_0 = 1/1, p_1/q_1 = 3/2, V_{k+1} = 2 V_k + V_{k-1}
    pell = [(1, 1), (3, 2)]
    for _ in range(2, 50):
        pell.append((2 * pell[-1][0] + pell[-2][0], 2 * pell[-1][1] + pell[-2][1]))

    pell_erasure_s2 = []
    for k in range(45):
        pk, qk = pell[k]
        pk1, qk1 = pell[k + 1]
        sign_k = 1 if (k % 2 == 0) else -1
        require(pk * pk - 2 * qk * qk == -sign_k, "Pell unit norm")
        require(pk1 * qk - pk * qk1 == sign_k, "Pell determinant")
        # Exact sandwich q_{k+1} < p_k + q_k sqrt(2) < p_{k+1}
        require((qk1 - pk) ** 2 < 2 * qk * qk < (pk1 - pk) ** 2, "Pell denominator sandwich")

        for s in (1, 2):
            limit = (qk * qk1) // s
            if limit < 1:
                continue
            m, pow3 = 0, 1
            while pow3 * 3 <= limit:
                pow3 *= 3
                m += 1
            ak = (s * pow3 * pk) // qk
            rk = (s * pow3 * pk) % qk
            bk = floor_quad(0, 2 * s * s, pow3)
            diff = bk - ak
            if k % 2 == 0:
                require(diff in (0, 1), f"Pell even neighbor k={k}, s={s}")
                # diff == 1 iff q_k - R_k < s * 3^m / (p_k + q_k sqrt(2))
                # <=> (q_k - R_k)*(p_k + q_k sqrt(2)) < s * 3^m
                lhs_rem = s * pow3 - (qk - rk) * pk
                jumped = lhs_rem > 0 and 2 * ((qk - rk) * qk) ** 2 < lhs_rem * lhs_rem
                require((diff == 1) == jumped, "Pell even jump criterion")
            else:
                require(diff in (-1, 0), f"Pell odd neighbor k={k}, s={s}")
                lhs_rem = s * pow3 - rk * pk
                jumped = lhs_rem > 0 and 2 * (rk * qk) ** 2 < lhs_rem * lhs_rem
                require((diff == -1) == jumped, "Pell odd jump criterion")

            if s == 1:
                fm = 2 * (pow3**2) - bk * bk
                r_tilde = pow3 * pk - qk * bk
                require(r_tilde == rk - diff * qk, "Pell R_tilde def")
                require(
                    qk * qk * fm == sign_k * (pow3**2) + 2 * pk * pow3 * r_tilde - r_tilde * r_tilde,
                    "Pell single-index unit-norm coupling",
                )
            if s == 2 and m >= 6:
                w = m // 3
                ca = trits(ak, w).count(1)
                cb = trits(bk, w).count(1)
                if ca == 1 and cb == 0:
                    pell_erasure_s2.append((k, m, diff))

    # 2. Fibonacci convergents for phi: p_k = F_{k+2}, q_k = F_{k+1}
    fib = [0, 1, 1]
    for _ in range(80):
        fib.append(fib[-1] + fib[-2])

    fib_zero_both = []
    fib_erasure = []
    for k in range(65):
        pk, qk = fib[k + 2], fib[k + 1]
        pk1, qk1 = fib[k + 3], fib[k + 2]
        sign_k = 1 if (k % 2 == 0) else -1
        require(pk * pk - pk * qk - qk * qk == -sign_k, "Cassini unit norm")
        require(pk1 * qk - pk * qk1 == sign_k, "Fibonacci determinant")
        # Exact sandwich q_{k+1} < p_k + phi^(-1) q_k < p_{k+1} = q_{k+2}
        # since 0 < phi^(-1) < 1 and q_k >= 1
        for s in (1, 2):
            limit = (qk * qk1) // s
            if limit < 1:
                continue
            m, pow3 = 0, 1
            while pow3 * 3 <= limit:
                pow3 *= 3
                m += 1
            ak = (s * pow3 * pk) // qk
            rk = (s * pow3 * pk) % qk
            bk = floor_quad(-s, s * s, pow3)
            diff = bk - ak
            if k % 2 == 0:
                require(diff in (0, 1), f"Fib even neighbor k={k}, s={s}")
            else:
                require(diff in (-1, 0), f"Fib odd neighbor k={k}, s={s}")

            if s == 1:
                fm = pow3**2 + bk * pow3 - bk * bk
                r_tilde = pow3 * pk - qk * bk
                require(r_tilde == rk - diff * qk, "Fib R_tilde def")
                require(
                    qk * qk * fm == sign_k * (pow3**2) + (2 * pk - qk) * pow3 * r_tilde - r_tilde * r_tilde,
                    "Fibonacci single-index unit-norm coupling",
                )
                if m >= 9:
                    w = m // 3
                    ca = trits(ak, w).count(1)
                    cb = trits(bk, w).count(1)
                    if ca == 0 and cb == 0:
                        fib_zero_both.append((k, m))
                    elif ca == 1 and cb == 0:
                        fib_erasure.append((k, m, diff))

    require((5, 7, -1) in pell_erasure_s2 and (7, 11, -1) in pell_erasure_s2, "Pell s=2 erasure witnesses")
    require((15, 12) in fib_zero_both, "Fib s=1 zero-both witness k=15")
    require((13, 11, -1) in fib_erasure and (14, 12, 1) in fib_erasure, "Fib s=1 erasure witnesses k=13,14")
    return pell_erasure_s2[:3], fib_zero_both, fib_erasure[:3]


def check_reflected_binary_identities():
    # 1. Verify dyadic spike cycle C_h : 2 -> 4 -> ... -> 2*2^h -> 2 exact retention & energy formulas
    for h in range(1, 10):
        big_l = 1 << h
        t_seq = [1 << j for j in range(1, h + 2)] + [2]
        r_seq = [2 * t_seq[j] - t_seq[j + 1] for j in range(h + 1)]
        require(r_seq[:-1] == [0] * h and r_seq[-1] == 4 * big_l - 2, "spike columns")
        net_ex = sum(r - 2 for r in r_seq)
        pos_ex = sum(max(0, r - 2) for r in r_seq)
        l1_dev = sum(abs(t_seq[j + 1] - 2) for j in range(h + 1))
        l2_dev = sum((t_seq[j + 1] - 2) ** 2 for j in range(h + 1))
        require(net_ex == 4 * big_l - 4 - 2 * h and pos_ex == 4 * big_l - 4, "spike excess")
        require(l1_dev == 4 * (big_l - 1) - 2 * h, "spike L1")
        require(3 * l2_dev == 16 * (big_l * big_l - 1) - 48 * (big_l - 1) + 12 * h, "spike L2")

    # 2. Verify 2-adic transparency identity on reflected passing gaps:
    # For any odd binary prefix P_p = sum_{i=1}^p a_i 2^(p-i) with a_p = 1 and gap length L >= 4 (R = p + L),
    # D_p = 4^p C - H * 2^p P_p + P_p^2 satisfies D_p == 1 + sum_{s=1}^{p-L+2} r_{2p-s}^{(p)} 2^s (mod 2^(p-L+3))
    # whenever p >= L - 3, identically for EVERY choice of prefix bits (a_1, ..., a_{p-1})!
    for H, C in ((4, 2), (3, 1)):
        p, big_l = 14, 6
        mod_depth = 1 << (p - big_l + 3)  # 2^11
        for mask in (0b0, 0b1010110011010, 0b1111111111111, 0b0100100010001):
            # bits a_1..a_{p-1} from mask, a_p = 1
            a = [0] + [((mask >> (p - 1 - i)) & 1) for i in range(1, p)] + [1]
            pp = sum(a[i] << (p - i) for i in range(1, p + 1))
            dp = ((1 << (2 * p)) * C) - H * (1 << p) * pp + pp * pp
            rhs = 1
            for s in range(1, p - big_l + 3):
                col = 2 * p - s
                r_col = sum(a[i] * a[col - i] for i in range(1, p + 1) if 1 <= col - i <= p)
                rhs += r_col << s
            require((dp - rhs) % mod_depth == 0, "2-adic transparency mod 2^(p-L+3)")

    # 3. Certify literal reflected zero-carry sets on 1 <= m <= 512 for 2 - sqrt(2) and 2 - phi
    # z = 2 - sqrt(2): z^2 - 4z + 2 = 0 => 2 - sqrt(2) = (4 - sqrt(8))/2
    zeros_sqrt2 = []
    zeros_phi = []
    for root_name, H, C, disc, out_list in (
        ("2-sqrt2", 4, 2, 8, zeros_sqrt2),
        ("2-phi", 3, 1, 5, zeros_phi),
    ):
        n_lim = 512
        a = [0] * (n_lim + 1)
        p_prev = 0
        for m in range(1, n_lim + 1):
            # floor(2^m * (H - sqrt(disc)) / 2) = H * 2^(m-1) - ceil(sqrt(disc * 4^(m-1)))
            rad = disc << (2 * (m - 1))
            sq = isqrt(rad)
            require(sq * sq < rad < (sq + 1) ** 2, f"{root_name} irrationality at {m}")
            pm = (H << (m - 1)) - (sq + 1)
            a[m] = pm - 2 * p_prev
            require(a[m] in (0, 1), f"{root_name} bit at {m}")
            p_prev = pm
        tm = -C
        for m in range(1, n_lim + 1):
            rm = sum(a[i] * a[m - i] for i in range(1, m))
            tm = 2 * tm - rm + H * a[m]
            if tm == 0:
                out_list.append(m)
    require(zeros_sqrt2 == [1, 4, 6, 9, 10], f"2-sqrt2 zero carries: {zeros_sqrt2}")
    require(zeros_phi == [5, 12, 21], f"2-phi zero carries: {zeros_phi}")
    return zeros_sqrt2, zeros_phi


def main():
    margin = check_support_certificate()
    d_stats = check_candidate_d_and_mod4()
    ej = check_even_jump_trees()
    phi_obs = check_phi_support_and_obstructions()
    pf = check_pell_fibonacci_candidate_a()
    refl = check_reflected_binary_identities()

    print("PHASE67_Q_VERIFY_PASS")
    print(f"support_margin_at_1.9862={margin}")
    print(f"candidate_d_mod4_checked_400={d_stats}")
    print(f"even_jump_phi_max_anchor={ej[0]} max_depth={ej[1]} peak_width={ej[2]} sqrt2_cut42={ej[3]}")
    print(f"phi_dyadic_W512={phi_obs[0]} sidon_4096_size={phi_obs[1]} sidon_max_col={phi_obs[2]}")
    print(f"pell_s2_erasures={pf[0]} fib_s1_zero_both={pf[1]} fib_s1_erasures={pf[2]}")
    print(f"reflected_zero_carries_512 sqrt2={refl[0]} phi={refl[1]}")


if __name__ == "__main__":
    main()
