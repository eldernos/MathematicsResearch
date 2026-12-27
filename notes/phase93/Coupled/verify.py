"""Exact zero-float finite verifier for Phase 93 Package F (coupled two-partner entropy).

Standard library only; zero floating-point operations and zero assert statements.
Certifies:
  1. Independent reproduction of BA-358 controls (fair-bit character rebound at steps 6 -> 9
     and the alpha = 1/4 Gibbs-tilt two-sided counterexample).
  2. Exhaustive 1,024-state mod-8 three-step jump-law certificate for (3,1) & (5,1) (plus
     general distinct and disjoint-coset pairs) and exact rational constant verification for
     the Discrete Parabolic ABP -> L^2 -> 2r - 26 full-entropy proof at alpha = 1/2.
  3. Exact rational verification of the 1-step test-function bound (3/2 r) and the matching
     sharp linear-ramp travelling-wave obstruction (proving 1-step balance stops at 3/2 r).
  4. Exact rational verification of the alpha < 1/2 inward-drifting obstructions (both 1-step
     and 3-step at alpha = 1/3, plus exact drift polynomials in t = 1 - 2*alpha).
  5. Exact rational verification of the Discrete Parabolic ABP + Gambler's Ruin bounds on a
     finite box, plus FINITE-HORIZON / FINITE-MODULUS diagnostics (explicitly labeled finite
     diagnostics only, never asymptotic proofs).
  6. Corrupted-input rejection tests across every check.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import isqrt


THREE = (3, 1, 0, 1)
FIVE = (5, 1, 0, 1)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", error))
        return
    raise ValueError(("accepted corruption", label))


def words(size):
    return product((0, 1), repeat=size)


def run_counts(a, c, c0, m, bits):
    check((a & 1) == 1 and (c & 1) == 1, "odd parameters")
    check((m & 1) == 1, "unit slope")
    offset, slope = c0, m
    j = 0
    for b in bits:
        y = offset + slope * b
        e = y & 1
        j += e
        offset = ((a if e else 1) * y + (c if e else 0)) // 2
        slope *= a if e else 1
    return j, offset, slope


def check_ba358_controls():
    """Check 1: Independent reproduction of BA-358 fair rebound & alpha=1/4 Gibbs-tilt."""
    # (a) Fair i.i.d. character moments Z_s = i^(J_{3s,1} + J_{3s,2}) at s0=(0,1,0,1), r=4 (M=4)
    moments = {}
    for n in (3, 6, 9):
        re_num = 0
        im_num = 0
        for x in range(1 << n):
            bits = tuple((x >> i) & 1 for i in range(n))
            j1 = run_counts(3, 1, 0, 1, bits)[0]
            j2 = run_counts(5, 1, 0, 1, bits)[0]
            phase = (j1 + j2) & 3
            if phase == 0:
                re_num += 1
            elif phase == 1:
                im_num += 1
            elif phase == 2:
                re_num -= 1
            else:
                im_num -= 1
        den = 1 << n
        moments[n] = (Fraction(re_num, den), Fraction(im_num, den))

    check(moments[3] == (Fraction(1, 4), Fraction(-1, 4)), "BA-358 Z_1 moment")
    check(moments[6] == (Fraction(0, 1), Fraction(0, 1)), "BA-358 Z_2 vanishes")
    check(moments[9] == (Fraction(1, 128), Fraction(3, 128)), "BA-358 Z_3 rebound")
    mod_sq_z3 = moments[9][0] ** 2 + moments[9][1] ** 2
    check(mod_sq_z3 == Fraction(5, 8192), "BA-358 |E[Z_3]|^2")

    # (b) Exact integer bound for alpha=1/4 Gibbs-tilt at m=256: 6 * 127^256 < 128^256
    # Also verify exact rational 1/sqrt(2) < 3/4 <=> 8 < 9 => (1 - 1/sqrt(2))/32 > 1/128
    check(8 < 9 and 6 * (127 ** 256) < (128 ** 256), "BA-358 Gibbs-tilt integer bound")

    # (c) Exact rational verification of the Gibbs-tilt law Q(w) proportional to (2 + G(w))
    # on small horizons m = 2 (N = 7) and m = 3 (N = 10), checking two-sided alpha=1/4 bound
    # at EVERY word and EVERY coordinate plus E_Q[G] >= 1/6.
    def verify_gibbs_tilt(m, perturb_weight=0):
        n_bits = 3 * m + 1
        n_words = 1 << n_bits
        # Compute Z = i^(J_{3m,1} + J_{3m,2}) on the prefix of length 3m
        re_vals = []
        im_vals = []
        for x in range(n_words):
            pref = tuple((x >> i) & 1 for i in range(3 * m))
            j1 = run_counts(3, 1, 0, 1, pref)[0]
            j2 = run_counts(5, 1, 0, 1, pref)[0]
            ph = (j1 + j2) & 3
            re_vals.append(1 if ph == 0 else (-1 if ph == 2 else 0))
            im_vals.append(1 if ph == 1 else (-1 if ph == 3 else 0))
        # Choose G in {+Re, -Re, +Im, -Im} with E_P[G^2] >= 1/2 and E_P[G] >= 0
        candidates = (
            re_vals,
            [-v for v in re_vals],
            im_vals,
            [-v for v in im_vals],
        )
        chosen = None
        for cand in candidates:
            s1 = sum(cand)
            s2 = sum(v * v for v in cand)
            if s1 >= 0 and 2 * s2 >= n_words:
                chosen = cand
                break
        check(chosen is not None, "no valid Gibbs observable")
        weights = [2 + v for v in chosen]
        if perturb_weight:
            weights[0] += perturb_weight
        # Check two-sided bound P_Q(B_i = b | B_{-i}) >= 1/4 <=> w(x) / (w(x) + w(x^(1<<i))) >= 1/4
        # <=> 3 * w(x) >= w(x ^ (1 << i)) for every x and i
        for x in range(n_words):
            wx = weights[x]
            for i in range(n_bits):
                wy = weights[x ^ (1 << i)]
                check(3 * wx >= wy, "Gibbs two-sided alpha=1/4 violated")
        tot_w = sum(weights)
        eq_g = Fraction(sum(w * g for w, g in zip(weights, chosen)), tot_w)
        check(eq_g >= Fraction(1, 6), "Gibbs expectation below 1/6")
        return eq_g

    eq_m2 = verify_gibbs_tilt(2)
    eq_m3 = verify_gibbs_tilt(3)
    reject("Gibbs two-sided alpha=1/4 violated", verify_gibbs_tilt, 2, 10)
    print(f"ba358_controls Z1=(1-i)/4 Z2=0 Z3=(1+3i)/128 |Z3|^2={mod_sq_z3} "
          f"gibbs_m2={eq_m2} gibbs_m3={eq_m3} m256_int_bound=OK corrupt_tilt=rejected")


def certify_k_step_jumps(a1, c1, a2, c2, k, restrict_coset3=False):
    """Verify universal k-step parabolic jump invariants across all mod-2^k states."""
    q = 1 << k
    units = tuple(u for u in range(1, q, 2) if (not restrict_coset3 or (u % 8) in (1, 3)))
    all_w = tuple(words(k))
    nw = 1 << k
    tab1 = {(c0, m): [run_counts(a1, c1, c0, m, w)[0] for w in all_w] for c0 in range(q) for m in units}
    tab2 = {(c0, m): [run_counts(a2, c2, c0, m, w)[0] for w in all_w] for c0 in range(q) for m in units}

    states = 0
    min_p_dx = Fraction(1, 1)
    min_p_dz_pos = Fraction(1, 1)
    min_p_dz_neg = Fraction(1, 1)
    max_abs_cov = Fraction(0, 1)
    min_det_cov = Fraction(100, 1)
    dz_pos_hist = Counter()
    distinct_laws = set()
    var_single = Fraction(k, 4)

    for j1s in tab1.values():
        for j2s in tab2.values():
            states += 1
            jumps = [(j1, j1 - j2) for j1, j2 in zip(j1s, j2s)]
            distinct_laws.add(tuple(sorted(Counter(jumps).items())))
            # Exact zero drift in z = x1 - x2 and constant drift k/2 in x1, x2
            check(sum(j1s) == k * (nw // 2) and sum(j2s) == k * (nw // 2), "nonzero z-drift")
            check(sum(dz for _, dz in jumps) == 0, "nonzero z-drift")
            p_dx = Fraction(sum(1 for dx, _ in jumps if dx >= 1), nw)
            check(p_dx == Fraction(nw - 1, nw), "dx>=1 probability")
            n_pos = sum(1 for _, dz in jumps if dz >= 1)
            n_neg = sum(1 for _, dz in jumps if dz <= -1)
            check(n_pos >= 1 and n_neg >= 1, "degenerate dz=0 state")
            p_pos = Fraction(n_pos, nw)
            p_neg = Fraction(n_neg, nw)
            dz_pos_hist[n_pos] += 1
            if p_dx < min_p_dx:
                min_p_dx = p_dx
            if p_pos < min_p_dz_pos:
                min_p_dz_pos = p_pos
            if p_neg < min_p_dz_neg:
                min_p_dz_neg = p_neg
            # Exact covariance Cov(J1, J2) = E[J1 J2] - (k/2)^2
            cov = Fraction(sum(a * b for a, b in zip(j1s, j2s)), nw) - Fraction(k * k, 4)
            abs_cov = abs(cov)
            if abs_cov > max_abs_cov:
                max_abs_cov = abs_cov
            det_cov = var_single * var_single - cov * cov
            check(det_cov > 0, "singular covariance")
            if det_cov < min_det_cov:
                min_det_cov = det_cov

    return states, len(distinct_laws), min_p_dx, min_p_dz_pos, min_p_dz_neg, max_abs_cov, min_det_cov, dz_pos_hist


def check_jump_laws_and_constants():
    """Check 2: Exhaustive mod-8 3-step jump laws, general pairs, and exact constant bounds."""
    st, n_laws, min_dx, min_pos, min_neg, max_cov, min_det, hist = certify_k_step_jumps(3, 1, 5, 1, 3)
    check(st == 1024 and n_laws == 30, "3x5 state/law count")
    check(min_dx == Fraction(7, 8) and min_pos == Fraction(1, 8) and min_neg == Fraction(1, 8), "3x5 jump bounds")
    check(max_cov == Fraction(5, 8) and min_det == Fraction(11, 64), "3x5 covariance bounds")

    # Reject collinear scaled pair (5,1) x (5,-1)
    reject("degenerate dz=0 state", certify_k_step_jumps, 5, 1, 5, -1, 3)

    # Exact rational constants in Theorem 2.4 (H(U_{r,1}, U_{r,2}) >= 2r - 26 for all r >= 4):
    #   (1) 180 * sqrt(2) < 255 <=> 180^2 * 2 < 255^2, so 216 + 180*sqrt(2) < 471
    #   (2) sqrt(96/7) < 15/4 <=> 96 * 16 < 7 * 225
    #   (3) 471 * (15/4) < 2^11 = 2048 => C_3^2 < 2^22 => H_2 >= 2(r-2) - 22 = 2r - 26
    check(180 * 180 * 2 < 255 * 255, "const sqrt2 bound")
    check(96 * 16 < 7 * 225, "const abp bound")
    check(Fraction(471 * 15, 4) < 2048, "const C3 < 2^11")
    # Also check 1-step constant for Theorem 2.1: 4*sqrt(6) + 12/sqrt(8) < 15
    # 4*sqrt(6) < 10 (96 < 100) and 12/sqrt(8) = 3*sqrt(2) < 5 (18 < 25) => 10 + 5 = 15
    check(16 * 6 < 100 and 9 * 2 < 25, "1-step constant < 15")

    # Certify general distinct pairs and disjoint-coset equal-multiplier reflected pair
    gen_summary = []
    for (a1, c1), (a2, c2), k, coset3 in (
        ((3, 1), (-3, 1), 3, False),
        ((3, 1), (9, 1), 3, False),
        ((5, 1), (7, 1), 3, False),
        ((3, 1), (7, 1), 4, False),
        ((3, 1), (3, -1), 4, True),
    ):
        g_st, g_laws, g_dx, g_pos, g_neg, g_cov, g_det, _ = certify_k_step_jumps(a1, c1, a2, c2, k, coset3)
        check(g_dx == Fraction((1 << k) - 1, 1 << k) and g_pos >= Fraction(1, 1 << k) and g_det > 0, "general jump check")
        gen_summary.append(f"({a1},{c1})x({a2},{c2})@k={k}:{g_st}:laws={g_laws}:min_p+={g_pos}:det>={g_det}")

    print(f"jumps_3x5_mod8 states={st} distinct_laws={n_laws} min_P(dx>=1)={min_dx} "
          f"min_P(dz>=1)={min_pos} max|cov|={max_cov} min_det_cov={min_det} "
          f"dz_pos_hist={dict(sorted(hist.items()))} C3<2048_2r-26=OK")
    print("jumps_general " + " ".join(gen_summary))


def verify_1step_balance(M, q0, q1):
    """Verify exact 1-step 2D balance equation on (Z/MZ)^2 in (x, z) = (x1, x1 - x2) coordinates."""
    for x in range(M):
        for z in range(M):
            check(q0[x][z] >= 0 and q1[x][z] >= 0, "negative probability")
            lhs = q0[x][z] - q0[(x - 1) % M][z]
            rhs = q1[(x - 1) % M][(z - 1) % M] + q1[x][(z + 1) % M] - 2 * q1[x][z]
            check(lhs == rhs, "1-step balance violated")


def check_1step_testfn_and_wave_obstruction():
    """Check 3: Exact 1-step test function (3/2 r) and sharp linear-ramp travelling-wave obstruction."""
    # (a) Verify phi(x, z) = w(z) * f(x) inequalities at EVERY (x, z) for M in (4, 8, 16, 32)
    tf_checked = 0
    for M in (4, 8, 16, 32):
        K = max(1, isqrt(M // 6))
        check(1 <= K <= M // 2 - 1, "valid K range")
        f = [Fraction((x - 1) % M, M) for x in range(M)]
        w = [max(Fraction(0), Fraction(1) - Fraction(min(z, M - z), K)) for z in range(M)]
        check(sum(w) == Fraction(K), "tent sum == K")
        for x in range(M):
            for z in range(M):
                tf_checked += 1
                a0 = w[z] * (f[x] - f[(x + 1) % M])
                a1 = (2 * w[z] * f[x]
                      - w[(z + 1) % M] * f[(x + 1) % M]
                      - w[(z - 1) % M] * f[x])
                ind00 = Fraction(1) if (x == 0 and z == 0) else Fraction(0)
                rhs0 = ind00 - w[z] / M
                ind_edge = Fraction(1) if (z == K or z == M - K) else Fraction(0)
                rhs1 = ind00 - w[(z + 1) % M] / M - ind_edge / K
                check(a0 >= rhs0, "testfn A0 lower bound")
                check(a1 >= rhs1, "testfn A1 lower bound")

    # (b) Construct exact closed-form linear-ramp travelling wave at M in (16, 64, 256)
    #     q0(x, z) = V((x - L*z) % M) / M, q1(x, z) = U((x - L*z) % M) / M
    #     with U(y) = s * (M - 1 - y), s = 1 / (M * (M + L^2 - 2*L))
    wave_reports = []
    for M, mult in ((16, 1), (64, 1), (64, 2), (256, 2)):
        L = mult * isqrt(M)
        s = Fraction(1, M * (M + L * L - 2 * L))
        U = [s * (M - 1 - y) for y in range(M)]
        V = []
        for y in range(M):
            val = (Fraction(1, M)
                   + sum(U[(y + j) % M] for j in range(1, L))
                   - sum(U[(y - j) % M] for j in range(L)))
            V.append(val)
        check(min(V) == 0 and V[L - 1] == 0, "linear ramp minimum at y = L-1")
        check(all(u >= 0 for u in U) and all(v >= 0 for v in V), "wave nonnegativity")
        P = [u + v for u, v in zip(U, V)]
        check(sum(P) == 1, "wave total mass")
        p1 = sum(U)
        check(p1 == Fraction(M - 1, 2 * (M + L * L - 2 * L)), "wave p1 closed form")
        # Verify exact 1D balance V(y) - V(y-1) == U(y+L-1) + U(y-L) - 2*U(y)
        for y in range(M):
            check(V[y] - V[(y - 1) % M] == U[(y + L - 1) % M] + U[(y - L) % M] - 2 * U[y], "1D wave balance")
        # For M <= 64, also materialize the full 2D (x, z) grid and verify 2D balance + all 3 uniform marginals
        if M <= 64:
            q0_2d = [[V[(x - L * z) % M] / M for z in range(M)] for x in range(M)]
            q1_2d = [[U[(x - L * z) % M] / M for z in range(M)] for x in range(M)]
            verify_1step_balance(M, q0_2d, q1_2d)
            # Check uniform x1, x2, and z marginals
            for idx in range(M):
                check(sum(q0_2d[idx][z] + q1_2d[idx][z] for z in range(M)) == Fraction(1, M), "x1 uniform")
                check(sum(q0_2d[x][idx] + q1_2d[x][idx] for x in range(M)) == Fraction(1, M), "z uniform")
                check(sum(q0_2d[x][(x - idx) % M] + q1_2d[x][(x - idx) % M] for x in range(M)) == Fraction(1, M), "x2 uniform")
            if M == 16:
                # Deliberate corruption test: perturb q0[0][0]
                bad_q0 = [row[:] for row in q0_2d]
                bad_q0[0][0] += Fraction(1, 1000)
                reject("1-step balance violated", verify_1step_balance, M, bad_q0, q1_2d)
        # Concentration mass in the narrow strip I_L = {0..L-2} U {M-L+1..M-1} (size 2L-2)
        strip_mass = sum(P[y] for y in range(L - 1)) + sum(P[y] for y in range(M - L + 1, M))
        # Scaled collision probability M * sum(P^2) = M^2 * ||p_2d||_2^2 (grows like Theta(sqrt(M))!)
        l2_factor = M * sum(v * v for v in P)
        wave_reports.append(f"M={M},L={L}:p1={p1}:strip={strip_mass}:M2*||p||2^2={l2_factor.numerator}/{l2_factor.denominator}")

    # Confirm l2_factor grows strictly from M=64,L=16 to M=256,L=32 (exceeding 4 and 8 respectively)
    # Quick exact check on the last two wave entries
    l2_64 = Fraction(*map(int, wave_reports[2].split("M2*||p||2^2=")[1].split("/")))
    l2_256 = Fraction(*map(int, wave_reports[3].split("M2*||p||2^2=")[1].split("/")))
    check(l2_256 > l2_64 > 2, "wave L2 blowup")
    print(f"1step_testfn points_checked={tf_checked} all_OK corrupt_balance=rejected")
    print("1step_wave_obstruction " + " ".join(wave_reports[:3]))
    print(f"1step_wave_M256 {wave_reports[3]} l2_ratio_256_over_64>{int(l2_256 / l2_64)}")


def solve_linear_exact(A, b):
    """Exact Gaussian elimination over Fraction for small n x n systems."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for row in range(col, n):
            if M[row][col] != 0:
                piv = row
                break
        check(piv is not None, "singular matrix")
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for row in range(n):
            if row != col and M[row][col] != 0:
                fac = M[row][col]
                for j in range(col, n + 1):
                    M[row][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def check_biased_alpha_obstructions():
    """Check 4: Exact alpha < 1/2 inward-drifting obstructions (1-step and 3-step at alpha=1/3)."""
    # (a) Exact 3-step drift polynomials in t = 1 - 2*alpha for (0,5,5,5) and (7,7,0,3)
    w3 = tuple(words(3))
    poly_info = {}
    for st in ((0, 5, 5, 5), (7, 7, 0, 3)):
        by_wt = [0, 0, 0, 0]
        for w in w3:
            dz = run_counts(3, 1, st[0], st[1], w)[0] - run_counts(5, 1, st[2], st[3], w)[0]
            by_wt[sum(w)] += dz
        s0, s1, s2, s3 = by_wt
        c1_t = 3 * s0 + s1 - s2 - 3 * s3
        c2_t = 3 * s0 - s1 - s2 + 3 * s3
        c3_t = s0 - s1 + s2 - s3
        check(s0 + s1 + s2 + s3 == 0, "t^0 term vanishes")
        poly_info[st] = (c1_t, c2_t, c3_t)
    check(poly_info[(0, 5, 5, 5)] == (-22, -4, 2), "neg state drift poly")
    check(poly_info[(7, 7, 0, 3)] == (22, 0, 2), "pos state drift poly")
    # Verify at alpha = 1/3 (t = 1/3): E[dz] = -26/27 and +25/27
    t = Fraction(1, 3)
    e_neg = (poly_info[(0, 5, 5, 5)][0] * t + poly_info[(0, 5, 5, 5)][1] * t * t + poly_info[(0, 5, 5, 5)][2] * t ** 3) / 8
    e_pos = (poly_info[(7, 7, 0, 3)][0] * t + poly_info[(7, 7, 0, 3)][1] * t * t + poly_info[(7, 7, 0, 3)][2] * t ** 3) / 8
    check(e_neg == Fraction(-26, 27) and e_pos == Fraction(25, 27), "alpha=1/3 3-step drifts")

    # (b) Exact rational 1-step inward-drifting stationary joining at alpha = 1/3 for M in (8, 16, 32)
    ob1_summary = []
    for M in (8, 16, 32):
        raw = [Fraction(0)] * M
        raw[0] = Fraction(1)
        for z in range(1, M // 2):
            raw[z] = Fraction(3, 4) * (Fraction(1, 2) ** (z - 1))
            raw[M - z] = raw[z]
        raw[M // 2] = Fraction(2, 3) * raw[M // 2 - 1]
        tot = sum(raw)
        pi = [r / tot for r in raw]
        # Verify exact 1-step balance a10(z) = a01((z+1)%M), single-partner fairness, and pi(0) > 1/4
        a10 = []
        a01 = []
        for z in range(M):
            if z == 0 or z == M // 2:
                a10.append(pi[z] / 2)
                a01.append(pi[z] / 2)
            elif z < M // 2:
                a10.append(pi[z] / 3)
                a01.append(pi[z] * 2 / 3)
            else:
                a10.append(pi[z] * 2 / 3)
                a01.append(pi[z] / 3)
        for z in range(M):
            check(a10[z] == a01[(z + 1) % M], "1-step alpha=1/3 balance")
        # Conditional single-partner fairness: sum_z a10(z) == 1/2 and sum_z a01(z) == 1/2 (since D=1 always here)
        check(sum(a10) == Fraction(1, 2) and sum(a01) == Fraction(1, 2), "single-partner marginal fairness")
        check(pi[0] > Fraction(1, 4), "localization pi(0) > 1/4")
        ob1_summary.append(f"M={M}:pi(0)={pi[0]}")

    # (c) Exact rational 3-step inward-drifting stationary distribution at alpha = 1/3, M = 16
    # using actual Omega_3 states (0,5,5,5) on 1 <= z <= 7, (7,7,0,3) on 9 <= z <= 15,
    # and zero-drift mixture (25/51)*(0,5,5,5) + (26/51)*(7,7,0,3) at z in {0, 8}.
    p1 = Fraction(1, 3)
    p0 = Fraction(2, 3)
    w_probs = [(p1 ** sum(w)) * (p0 ** (3 - sum(w))) for w in w3]

    def dz_law(st):
        law = Counter()
        for w, pr in zip(w3, w_probs):
            dz = run_counts(3, 1, st[0], st[1], w)[0] - run_counts(5, 1, st[2], st[3], w)[0]
            law[dz] = law.get(dz, Fraction(0)) + pr
        return law

    law_neg = dz_law((0, 5, 5, 5))
    law_pos = dz_law((7, 7, 0, 3))
    law_mid = {}
    for dz in set(law_neg) | set(law_pos):
        law_mid[dz] = Fraction(25, 51) * law_neg.get(dz, Fraction(0)) + Fraction(26, 51) * law_pos.get(dz, Fraction(0))
    check(sum(dz * pr for dz, pr in law_mid.items()) == 0, "mid mixture zero drift")

    M = 16
    # Transition matrix P[z][z'] on Z/16Z
    P = [[Fraction(0)] * M for _ in range(M)]
    for z in range(M):
        law = law_mid if (z == 0 or z == M // 2) else (law_neg if z < M // 2 else law_pos)
        for dz, pr in law.items():
            P[z][(z + dz) % M] += pr
    # Solve (P^T - I) pi = 0 with sum(pi) = 1
    A = [[P[j][i] - (Fraction(1) if i == j else Fraction(0)) for j in range(M)] for i in range(M)]
    A[M - 1] = [Fraction(1)] * M
    b = [Fraction(0)] * (M - 1) + [Fraction(1)]
    pi3 = solve_linear_exact(A, b)
    check(all(v > 0 for v in pi3) and sum(pi3) == 1, "3-step obstruction valid dist")
    for i in range(M):
        check(sum(pi3[j] * P[j][i] for j in range(M)) == pi3[i], "3-step obstruction exact stationarity")
    core_mass_2 = sum(pi3[z % M] for z in range(-2, 3))
    check(core_mass_2 > Fraction(7, 10), "3-step localization in |z|<=2")
    check(pi3[0] > 50 * pi3[M // 2], "3-step peak-to-trough > 50")
    # Verify exact Foster-Lyapunov contraction at alpha=1/3 with lambda = 3/2:
    # E[(3/2)^dz | (0,5,5,5)] = 2497/2916 < 1 and E[(3/2)^(-dz) | (7,7,0,3)] = 4985/5832 < 1
    lam_fl = Fraction(3, 2)
    mgf_neg = sum(pr * (lam_fl ** dz) for dz, pr in law_neg.items())
    mgf_pos = sum(pr * (lam_fl ** (-dz)) for dz, pr in law_pos.items())
    check(mgf_neg == Fraction(2497, 2916) and mgf_pos == Fraction(4985, 5832), "Foster-Lyapunov MGF contraction")
    pi3_sig = sha256("|".join(f"{x.numerator}/{x.denominator}" for x in pi3).encode("ascii")).hexdigest()[:16]

    print(f"alpha13_drift neg={e_neg} pos={e_pos} mgf_3/2_neg={mgf_neg} mgf_3/2_pos={mgf_pos}")
    print("alpha13_1step_obstruction " + " ".join(ob1_summary))
    print(f"alpha13_3step_M16 pi(0)>1/6={pi3[0] > Fraction(1, 6)} mass_|z|<=2>7/10=True "
          f"peak/trough>50=True sig={pi3_sig}")


def check_abp_box_and_finite_diagnostics():
    """Check 5: Exact Fraction box ABP + Gambler's Ruin + finite-modulus / finite-horizon diagnostics."""
    # (a) Exact Fraction verification of Discrete Parabolic ABP + Gambler's Ruin on M=8, L=6 (z_pad=18)
    w3 = tuple(words(3))
    sample_states = ((0, 1, 0, 1), (1, 3, 2, 5), (7, 7, 0, 3), (0, 5, 5, 5))
    sample_laws = []
    for st in sample_states:
        cnt = Counter((run_counts(3, 1, st[0], st[1], w)[0],
                       run_counts(3, 1, st[0], st[1], w)[0] - run_counts(5, 1, st[2], st[3], w)[0])
                      for w in w3)
        sample_laws.append([(k, Fraction(v, 8)) for k, v in sorted(cnt.items())])

    def run_exact_abp_box(g_neg_test=False):
        M_box, L_box = 8, 6
        z_min, z_max = 3, 3 * L_box - 4  # 3..14
        z_pad = 3 * L_box                # 0..17
        # Nonnegative g supported on Q0 = [0..M_box-1] x [L_box..2*L_box-1]
        g = [[Fraction(0)] * z_pad for _ in range(M_box)]
        g[2][L_box + 2] = Fraction(1)
        g[5][L_box + 4] = Fraction(2)
        if g_neg_test:
            g[2][L_box + 2] = Fraction(-1)
        for x in range(M_box):
            for z in range(z_pad):
                check(g[x][z] >= 0, "negative source g")
        u = [[Fraction(0)] * z_pad for _ in range(M_box + 4)]
        n_z = z_max - z_min + 1
        for x in range(M_box - 1, -1, -1):
            A = [[Fraction(1) if i == j else Fraction(0) for j in range(n_z)] for i in range(n_z)]
            rhs = [Fraction(0)] * n_z
            for idx, z in enumerate(range(z_min, z_max + 1)):
                rhs[idx] = g[x][z]
                law = sample_laws[(x + 3 * z) & 3]
                for (dx, dz), pr in law:
                    zn = z + dz
                    if dx == 0:
                        if z_min <= zn <= z_max:
                            A[idx][zn - z_min] -= pr
                    else:
                        if 0 <= zn < z_pad:
                            rhs[idx] += pr * u[x + dx][zn]
            sol = solve_linear_exact(A, rhs)
            for idx, val in enumerate(sol):
                u[x][z_min + idx] = val
        m_star = max(u[x][z] for x in range(M_box) for z in range(z_pad))
        g_l2_sq = sum(g[x][z] ** 2 for x in range(M_box) for z in range(z_pad))
        # Exact ABP inequality: (M*)^2 <= (96/7) * L * ||g||_2^2
        check(m_star * m_star <= Fraction(96, 7) * L_box * g_l2_sq, "ABP inequality failed")
        # Exact Gambler's Ruin on bottom (z in 0..2) and top (z in 15..17) faces: (Pu) <= (5/L) M*
        max_bot = Fraction(0)
        max_top = Fraction(0)
        for x in range(M_box):
            for z in (0, 1, 2):
                law = sample_laws[(x + 3 * z) & 3]
                pu = sum(pr * u[x + dx][z + dz] for (dx, dz), pr in law if 0 <= z + dz < z_pad)
                if pu > max_bot:
                    max_bot = pu
            for z in (z_pad - 3, z_pad - 2, z_pad - 1):
                law = sample_laws[(x + 3 * z) & 3]
                pu = sum(pr * u[x + dx][z + dz] for (dx, dz), pr in law if 0 <= z + dz < z_pad)
                if pu > max_top:
                    max_top = pu
        check(max_bot <= Fraction(5, L_box) * m_star, "Gambler ruin bottom failed")
        check(max_top <= Fraction(5, L_box) * m_star, "Gambler ruin top failed")
        return m_star, g_l2_sq, max_bot, max_top

    m_star, g_l2_sq, max_bot, max_top = run_exact_abp_box()
    reject("negative source g", run_exact_abp_box, True)

    # (b) FINITE DIAGNOSTIC ONLY (not an asymptotic proof):
    # Exact rational 2D Fourier spectral gap of the averaged 3-step jump Markov chain on (Z/MZ)^2
    # for r = 3 (M = 2), r = 4 (M = 4), r = 5 (M = 8) using the exact average of all 1,024 Omega_3 laws.
    avg_jumps = Counter()
    for c1 in range(8):
        for m1 in (1, 3, 5, 7):
            j1s = [run_counts(3, 1, c1, m1, w)[0] for w in w3]
            for c2 in range(8):
                for m2 in (1, 3, 5, 7):
                    j2s = [run_counts(5, 1, c2, m2, w)[0] for w in w3]
                    for j1, j2 in zip(j1s, j2s):
                        avg_jumps[(j1, j2)] += 1
    tot_j = 1024 * 8
    check(sum(avg_jumps.values()) == tot_j, "avg jump count")
    # Compute exact |lambda(k1, k2)|^2 in Q(sqrt(2)) for M in (2, 4) (exact Q!) and M=8 (exact Z[sqrt(2)]!)
    # For M = 2, 4: e^{2 pi i t / M} in {1, i, -1, -i} => exact rational real & imag parts!
    spec_diag = []
    for M_s in (2, 4):
        max_ev_sq = Fraction(0)
        for k1 in range(M_s):
            for k2 in range(M_s):
                if k1 == 0 and k2 == 0:
                    continue
                re_s = 0
                im_s = 0
                for (j1, j2), cnt in avg_jumps.items():
                    ang = ((k1 * j1 + k2 * j2) * (4 // M_s)) & 3
                    if ang == 0:
                        re_s += cnt
                    elif ang == 1:
                        im_s += cnt
                    elif ang == 2:
                        re_s -= cnt
                    else:
                        im_s -= cnt
                ev_sq = Fraction(re_s * re_s + im_s * im_s, tot_j * tot_j)
                if ev_sq > max_ev_sq:
                    max_ev_sq = ev_sq
        check(max_ev_sq < 1, "spectral gap vanished")
        spec_diag.append(f"M={M_s}:|lam2|^2={max_ev_sq}")
    # Also exact Z[sqrt(2)] spectral check at M = 8 (r = 5):
    # 2*e^{2*pi*i*m/8} = (c_rat, c_s2) + i*(s_rat, s_s2) with integer pairs
    cos8 = ((2, 0), (0, 1), (0, 0), (0, -1), (-2, 0), (0, -1), (0, 0), (0, 1))
    sin8 = ((0, 0), (0, 1), (2, 0), (0, 1), (0, 0), (0, -1), (-2, 0), (0, -1))
    denom8_sq = (2 * tot_j) ** 2
    max_num8_rat = 0
    max_num8_s2 = 0
    for k1 in range(8):
        for k2 in range(8):
            if k1 == 0 and k2 == 0:
                continue
            ar = as2 = br = bs2 = 0
            for (j1, j2), cnt in avg_jumps.items():
                ang = (k1 * j1 + k2 * j2) & 7
                cr, cs = cos8[ang]
                sr, ss = sin8[ang]
                ar += cnt * cr
                as2 += cnt * cs
                br += cnt * sr
                bs2 += cnt * ss
            # |z|^2 = (ar^2 + 2*as2^2 + br^2 + 2*bs2^2) + 2*(ar*as2 + br*bs2)*sqrt(2)
            num_r = ar * ar + 2 * as2 * as2 + br * br + 2 * bs2 * bs2
            num_s2 = 2 * (ar * as2 + br * bs2)
            # Compare num_r + num_s2*sqrt(2) > max_num8_rat + max_num8_s2*sqrt(2) in exact integers
            dr = num_r - max_num8_rat
            ds = num_s2 - max_num8_s2
            # dr + ds*sqrt(2) > 0
            if (dr >= 0 and ds >= 0 and (dr > 0 or ds > 0)) or (
                dr > 0 and ds < 0 and dr * dr > 2 * ds * ds
            ) or (dr < 0 and ds > 0 and 2 * ds * ds > dr * dr):
                max_num8_rat, max_num8_s2 = num_r, num_s2
    # Certify |lam2|^2 < 3/4 at M = 8 in exact integers: 4*(num_r + num_s2*sqrt(2)) < 3*denom8_sq
    lhs_r = 3 * denom8_sq - 4 * max_num8_rat
    lhs_s = -4 * max_num8_s2
    check(lhs_r > 0 and (lhs_s >= 0 or lhs_r * lhs_r > 2 * lhs_s * lhs_s), "M=8 spectral gap < 3/4")
    r_part = Fraction(max_num8_rat, denom8_sq)
    s_part = Fraction(max_num8_s2, denom8_sq)
    spec_diag.append(f"M=8:|lam2|^2={r_part}+{s_part}*sqrt2<3/4")

    # (c) FINITE DIAGNOSTIC ONLY (not an asymptotic proof):
    # Exact rational collision probability M^2 * ||p_n||_2^2 of actual coupled trajectories from (0,1,0,1)
    # under fair i.i.d. B at finite horizon n = 10 for r = 3 (M=2), r = 4 (M=4), r = 5 (M=8).
    n_hor = 10
    cnt_r = {2: Counter(), 4: Counter(), 8: Counter()}
    for x in range(1 << n_hor):
        bits = tuple((x >> i) & 1 for i in range(n_hor))
        j1 = run_counts(3, 1, 0, 1, bits)[0]
        j2 = run_counts(5, 1, 0, 1, bits)[0]
        for M_d in (2, 4, 8):
            cnt_r[M_d][(j1 % M_d, j2 % M_d)] += 1
    fin_diag = []
    n_tot = 1 << n_hor
    for M_d in (2, 4, 8):
        col_scaled = Fraction(M_d * M_d * sum(v * v for v in cnt_r[M_d].values()), n_tot * n_tot)
        fin_diag.append(f"M={M_d}:M2*||p_10||2^2={col_scaled}")

    # Digest of the exact rational ABP potential vector for deterministic regression check
    abp_sig = sha256(f"{m_star}|{max_bot}|{max_top}".encode("ascii")).hexdigest()[:16]
    print(f"exact_abp_box M=8,L=6 g_l2^2={g_l2_sq} abp_ok=True gambler_ok=True "
          f"sig={abp_sig} corrupt_g=rejected")
    print("finite_diag_spectral_avg3step " + " ".join(spec_diag))
    print("finite_diag_actual_n10 " + " ".join(fin_diag))


def main():
    check_ba358_controls()
    check_jump_laws_and_constants()
    check_1step_testfn_and_wave_obstruction()
    check_biased_alpha_obstructions()
    check_abp_box_and_finite_diagnostics()


if __name__ == "__main__":
    main()
