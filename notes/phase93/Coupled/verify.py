"""Exact zero-float finite verifier for Phase 93 Package F (coupled two-partner entropy).

Standard library only; zero floating-point operations and zero assert statements.
Writes pure LF-terminated ASCII lines via sys.stdout.buffer for identical bytewise replay
on both Windows and Linux.
Certifies:
  1. Independent reproduction of BA-358 controls (fair-bit character rebound at steps 6 -> 9
     and the alpha = 1/4 Gibbs-tilt two-sided counterexample).
  2. Exhaustive 1,024-state mod-8 three-step jump-law certificate for (3,1) & (5,1) (plus
     general distinct and disjoint-coset pairs) and exact rational constant verification for
     the Discrete Parabolic ABP -> L^2 -> 2r - 26 full-entropy proof at alpha = 1/2.
  3. Exact rational verification of the 1-step test-function bound (3/2 r, exact ceiling K)
     and the linear-ramp travelling-wave obstruction (including exact 2D grid checks through
     M=64, 1D reduced recurrence at M=256, strict p1 > 1/12 at L=floor(sqrt(5M)), and the
     statewise 3-step escape violation at M=64, L=16, y=61).
  4. Exact rational verification of the alpha < 1/2 inward-drifting obstructions: exact
     1-step balance (M in {8, 16, 32}) and the genuinely slope-residue-compatible 3-step
     construction across all 16 odd mod-8 slope pairs (uniform drift polynomials, uniform
     Foster-Lyapunov MGF contraction at alpha=1/3, full 2D stationary check at M=16 for
     standard start (1,1), and deliberate rejection of both balance and slope-residue
     corruptions).
  5. Exact rational verification of the Discrete Parabolic ABP + Gambler's Ruin bounds on a
     finite box M=8, L=6 (matching Lemma 3.2/3.3 hypotheses M>=1, L>=2k_*), with full
     potential-vector SHA-256 digest, plus FINITE-HORIZON / FINITE-MODULUS diagnostics
     (explicitly labeled finite diagnostics only, never asymptotic proofs).
  6. Corrupted-input rejection tests across every check (Checks 1 through 5).
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import isqrt
import sys


THREE = (3, 1, 0, 1)
FIVE = (5, 1, 0, 1)


def emit(line):
    """Write a single ASCII line terminated by a raw LF byte on every OS."""
    sys.stdout.buffer.write((line + "\n").encode("ascii"))
    sys.stdout.buffer.flush()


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


def ceil_sqrt_div6(M):
    """Exact zero-float ceiling of sqrt(M / 6): least integer K >= 1 with 6 * K^2 >= M."""
    q = (M + 5) // 6
    k = isqrt(q)
    if k * k < q:
        k += 1
    check(k >= 1 and 6 * k * k >= M and 6 * (k - 1) * (k - 1) < M, "exact ceil sqrt(M/6)")
    return k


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
        re_vals = []
        im_vals = []
        for x in range(n_words):
            pref = tuple((x >> i) & 1 for i in range(3 * m))
            j1 = run_counts(3, 1, 0, 1, pref)[0]
            j2 = run_counts(5, 1, 0, 1, pref)[0]
            ph = (j1 + j2) & 3
            re_vals.append(1 if ph == 0 else (-1 if ph == 2 else 0))
            im_vals.append(1 if ph == 1 else (-1 if ph == 3 else 0))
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
    emit(f"ba358_controls Z1=(1-i)/4 Z2=0 Z3=(1+3i)/128 |Z3|^2={mod_sq_z3} "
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

    # Exact rational constants in Theorem 3.4 (H(U_{r,1}, U_{r,2}) >= 2r - 26 for all r >= 4):
    #   (1) 180 * sqrt(2) < 255 <=> 180^2 * 2 < 255^2, so 216 + 180*sqrt(2) < 471
    #   (2) sqrt(96/7) < 15/4 <=> 96 * 16 < 7 * 225
    #   (3) 471 * (15/4) < 2^11 = 2048 => C_3^2 < 2^22 => H_2 >= 2(r-2) - 22 = 2r - 26
    check(180 * 180 * 2 < 255 * 255, "const sqrt2 bound")
    check(96 * 16 < 7 * 225, "const abp bound")
    check(Fraction(471 * 15, 4) < 2048, "const C3 < 2^11")
    # Also check 1-step constant for Theorem 2.1: 4*sqrt(6) + 12/sqrt(8) < 15
    # 4*sqrt(6) < 10 (96 < 100) and 12/sqrt(8) = 3*sqrt(2) < 5 (18 < 25) => 10 + 5 = 15
    check(16 * 6 < 100 and 9 * 2 < 25, "1-step constant < 15")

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

    emit(f"jumps_3x5_mod8 states={st} distinct_laws={n_laws} min_P(dx>=1)={min_dx} "
         f"min_P(dz>=1)={min_pos} max|cov|={max_cov} min_det_cov={min_det} "
         f"dz_pos_hist={dict(sorted(hist.items()))} C3<2048_2r-26=OK")
    emit("jumps_general " + " ".join(gen_summary))


def verify_1step_balance(M, q0, q1):
    """Verify exact 1-step 2D balance equation on (Z/MZ)^2 in (x, z) = (x1, x1 - x2) coordinates."""
    for x in range(M):
        for z in range(M):
            check(q0[x][z] >= 0 and q1[x][z] >= 0, "negative probability")
            lhs = q0[x][z] - q0[(x - 1) % M][z]
            rhs = q1[(x - 1) % M][(z - 1) % M] + q1[x][(z + 1) % M] - 2 * q1[x][z]
            check(lhs == rhs, "1-step balance violated")


def check_1step_testfn_and_wave_obstruction():
    """Check 3: Exact 1-step test function (3/2 r) and linear-ramp travelling-wave obstruction."""
    # (a) Verify phi(x, z) = w(z) * f(x) inequalities at EVERY (x, z) for M in (8, 16, 32, 64)
    # using the exact proof choice K = ceil(sqrt(M / 6)).
    tf_checked = 0
    for M in (8, 16, 32, 64):
        K = ceil_sqrt_div6(M)
        check(1 <= K <= M // 2 - 1, "valid K range")
        # Also verify the exact Theorem 2.1 bound (12*K/M^2 + 2/(K*M))^2 * M^3 < 225
        bound_val = Fraction(12 * K, M * M) + Fraction(2, K * M)
        check(bound_val * bound_val * (M ** 3) < 225, "Theorem 2.1 constant < 15")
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

    # (b) Construct exact closed-form linear-ramp travelling wave at M in (16, 64, 256):
    #     q0(x, z) = V((x - L*z) % M) / M, q1(x, z) = U((x - L*z) % M) / M
    #     with U(y) = s * (M - 1 - y), s = 1 / (M * (M + L^2 - 2*L)), P = U + V.
    #     Direct 2D grid + all three uniform marginals are verified for M <= 64;
    #     the exact reduced 1D recurrence is verified for all tested M including M = 256.
    wave_reports = []
    escape_violation_ok = False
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
        # Verify exact 1D reduced balance V(y) - V(y-1) == U(y+L-1) + U(y-L) - 2*U(y)
        for y in range(M):
            check(V[y] - V[(y - 1) % M] == U[(y + L - 1) % M] + U[(y - L) % M] - 2 * U[y], "1D wave balance")
        # For M <= 64, materialize full 2D (x, z) grid and verify 2D balance + all 3 uniform marginals
        if M <= 64:
            q0_2d = [[V[(x - L * z) % M] / M for z in range(M)] for x in range(M)]
            q1_2d = [[U[(x - L * z) % M] / M for z in range(M)] for x in range(M)]
            verify_1step_balance(M, q0_2d, q1_2d)
            for idx in range(M):
                check(sum(q0_2d[idx][z] + q1_2d[idx][z] for z in range(M)) == Fraction(1, M), "x1 uniform")
                check(sum(q0_2d[x][idx] + q1_2d[x][idx] for x in range(M)) == Fraction(1, M), "z uniform")
                check(sum(q0_2d[x][(x - idx) % M] + q1_2d[x][(x - idx) % M] for x in range(M)) == Fraction(1, M), "x2 uniform")
            if M == 16:
                bad_q0 = [row[:] for row in q0_2d]
                bad_q0[0][0] += Fraction(1, 1000)
                reject("1-step balance violated", verify_1step_balance, M, bad_q0, q1_2d)
            if M == 64 and L == 16:
                # Explicitly check the statewise 3-step escape violation at y = 61 (e.g. x=61, z=0):
                # (1/4) p(61, 0) = 220 s / M  >  8 s / M = sum_{t=0}^2 sum_{j=0}^t q1(61 + j, 0)
                lhs_esc = (q0_2d[61][0] + q1_2d[61][0]) / 4
                rhs_esc = sum(q1_2d[(61 + j) % M][0] for t in range(3) for j in range(t + 1))
                check(lhs_esc == Fraction(220, 1) * s / M and rhs_esc == Fraction(8, 1) * s / M,
                      "statewise escape violation witness")
                check(lhs_esc > rhs_esc, "statewise escape violated")
                escape_violation_ok = True
        strip_mass = sum(P[y] for y in range(L - 1)) + sum(P[y] for y in range(M - L + 1, M))
        l2_factor = M * sum(v * v for v in P)
        wave_reports.append(f"M={M},L={L}:p1={p1}:strip={strip_mass}:M2*||p||2^2={l2_factor.numerator}/{l2_factor.denominator}")

    check(escape_violation_ok, "statewise escape witness checked")
    # Also verify L = floor(sqrt(5*M)) satisfies strict p1 > 1/12 for M in (16, 32, 64, 256)
    for M_5 in (16, 32, 64, 256):
        L_5 = isqrt(5 * M_5)
        check(2 <= L_5 <= M_5 // 2, "valid L=floor(sqrt(5M))")
        p1_5 = Fraction(M_5 - 1, 2 * (M_5 + L_5 * L_5 - 2 * L_5))
        check(p1_5 > Fraction(1, 12), "p1 strictly above 1/12")

    # Confirm l2_factor grows strictly from M=64,L=16 (719/324 > 2) to M=256,L=32 (5691/1444 > 3)
    l2_64 = Fraction(*map(int, wave_reports[2].split("M2*||p||2^2=")[1].split("/")))
    l2_256 = Fraction(*map(int, wave_reports[3].split("M2*||p||2^2=")[1].split("/")))
    check(l2_256 > 3 and l2_256 > l2_64 > 2, "wave L2 blowup")
    emit(f"1step_testfn points_checked={tf_checked} all_OK corrupt_balance=rejected")
    emit("1step_wave_obstruction " + " ".join(wave_reports[:3]) + " esc_viol_64_16_y61=220>8")
    emit(f"1step_wave_M256 {wave_reports[3]} l2_ratio_256_over_64>{int(l2_256 / l2_64)} p1_sqrt5M>1/12=OK")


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
    """Check 4: Exact alpha < 1/2 obstructions (1-step and slope-residue-compatible 3-step)."""
    # (a) Exact 3-step drift polynomials in t = 1 - 2*alpha and Foster-Lyapunov MGF contractions
    # across ALL 16 odd mod-8 slope pairs (m1, m2) in {1, 3, 5, 7}^2 for the universal intercept
    # pairs (c1, c2) = (0, 1) (inward negative drift) and (c1, c2) = (7, 0) (inward positive drift).
    w3 = tuple(words(3))
    p1 = Fraction(1, 3)
    p0 = Fraction(2, 3)
    w_probs = [(p1 ** sum(w)) * (p0 ** (3 - sum(w))) for w in w3]

    def drift_poly_and_mgf(c1, m1, c2, m2, lam, sign):
        by_wt = [0, 0, 0, 0]
        mgf = Fraction(0)
        for w, pr in zip(w3, w_probs):
            dz = run_counts(3, 1, c1, m1, w)[0] - run_counts(5, 1, c2, m2, w)[0]
            by_wt[sum(w)] += dz
            mgf += pr * (lam ** (sign * dz))
        s0, s1, s2, s3 = by_wt
        check(s0 + s1 + s2 + s3 == 0, "t^0 term vanishes")
        poly = (3 * s0 + s1 - s2 - 3 * s3, 3 * s0 - s1 - s2 + 3 * s3, s0 - s1 + s2 - s3)
        return poly, mgf

    max_mgf65_neg = Fraction(0)
    max_mgf65_pos = Fraction(0)
    max_mgf54_neg = Fraction(0)
    max_mgf54_pos = Fraction(0)
    for m1 in (1, 3, 5, 7):
        for m2 in (1, 3, 5, 7):
            p_neg, m65_n = drift_poly_and_mgf(0, m1, 1, m2, Fraction(6, 5), 1)
            _, m54_n = drift_poly_and_mgf(0, m1, 1, m2, Fraction(5, 4), 1)
            # Uniformly <= -4*t < 0 for all t in (0, 1): a1 <= -6 and a1 + max(0, a2) + max(0, a3) <= -4
            check(p_neg[0] <= -6 and p_neg[0] + max(0, p_neg[1]) + max(0, p_neg[2]) <= -4,
                  "universal neg drift poly")
            p_pos, m65_p = drift_poly_and_mgf(7, m1, 0, m2, Fraction(6, 5), -1)
            _, m54_p = drift_poly_and_mgf(7, m1, 0, m2, Fraction(5, 4), -1)
            # Uniformly >= +6*t > 0 for all t in (0, 1): b1 >= 6, b2 >= 0, b3 >= 0
            check(p_pos[0] >= 6 and p_pos[1] >= 0 and p_pos[2] >= 0, "universal pos drift poly")
            if m65_n > max_mgf65_neg:
                max_mgf65_neg = m65_n
            if m65_p > max_mgf65_pos:
                max_mgf65_pos = m65_p
            if m54_n > max_mgf54_neg:
                max_mgf54_neg = m54_n
            if m54_p > max_mgf54_pos:
                max_mgf54_pos = m54_p

    check(max_mgf65_neg == Fraction(9992, 10125) and max_mgf65_pos == Fraction(178931, 182250),
          "uniform MGF(6/5) bounds")
    check(max_mgf54_neg == Fraction(3599, 3600) and max_mgf54_pos == Fraction(17939, 18000),
          "uniform MGF(5/4) bounds")
    check(max_mgf65_neg < 1 and max_mgf65_pos < 1 and max_mgf54_neg < 1 and max_mgf54_pos < 1,
          "uniform Foster-Lyapunov contraction")

    # (b) Exact rational 1-step inward-drifting stationary joining at alpha = 1/3 for M in (8, 16, 32)
    def verify_1step_alpha13(M, perturb_a10=False):
        raw = [Fraction(0)] * M
        raw[0] = Fraction(1)
        for z in range(1, M // 2):
            raw[z] = Fraction(3, 4) * (Fraction(1, 2) ** (z - 1))
            raw[M - z] = raw[z]
        raw[M // 2] = Fraction(2, 3) * raw[M // 2 - 1]
        tot = sum(raw)
        pi = [r / tot for r in raw]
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
        if perturb_a10:
            a10[0] += Fraction(1, 100)
        for z in range(M):
            check(a10[z] == a01[(z + 1) % M], "1-step alpha=1/3 balance")
        check(sum(a10) == Fraction(1, 2) and sum(a01) == Fraction(1, 2), "single-partner marginal fairness")
        check(pi[0] > Fraction(1, 4), "localization pi(0) > 1/4")
        return pi[0]

    ob1_summary = []
    for M in (8, 16, 32):
        pi0 = verify_1step_alpha13(M)
        ob1_summary.append(f"M={M}:pi(0)={pi0}")
    reject("1-step alpha=1/3 balance", verify_1step_alpha13, 8, True)

    # (c) Exact rational SLOPE-RESIDUE-COMPATIBLE 3-step stationary distribution at alpha = 1/3, M = 16
    # for the standard start (m_inf_1, m_inf_2) = (1, 1):
    # At every (x, z), (m1, m2) = (3^x mod 8, 5^(x - z) mod 8) in {1, 3} x {1, 5}.
    # Assign (0, m1, 1, m2) on 1 <= z <= 7, (7, m1, 0, m2) on 9 <= z <= 15,
    # and (1/2)*(0, m1, 1, m2) + (1/2)*(7, m1, 0, m2) on z in {0, 8} (same slope pair!).
    M = 16
    m_inf_1, m_inf_2 = 1, 1

    def check_slope_compat(x, z, state):
        _, m1, _, m2 = state
        exp_m1 = (m_inf_1 * (3 if (x & 1) else 1)) % 8
        exp_m2 = (m_inf_2 * (5 if ((x - z) & 1) else 1)) % 8
        check(m1 == exp_m1 and m2 == exp_m2, "slope residue incompatible")

    # Deliberate corruption test: the old incompatible witness (0, 5, 5, 5) is rejected at (0, 1)
    reject("slope residue incompatible", check_slope_compat, 0, 1, (0, 5, 5, 5))

    def site_mixture(x, z):
        m1 = (m_inf_1 * (3 if (x & 1) else 1)) % 8
        m2 = (m_inf_2 * (5 if ((x - z) & 1) else 1)) % 8
        if 1 <= z < M // 2:
            mix = ((Fraction(1), (0, m1, 1, m2)),)
        elif M // 2 < z < M:
            mix = ((Fraction(1), (7, m1, 0, m2)),)
        else:
            mix = ((Fraction(1, 2), (0, m1, 1, m2)), (Fraction(1, 2), (7, m1, 0, m2)))
        for _, st in mix:
            check_slope_compat(x, z, st)
        return mix

    # Build and solve the reduced 2M-state chain on (Z/2Z) x (Z/16Z)
    N = 2 * M
    P_red = [[Fraction(0)] * N for _ in range(N)]
    for xp in (0, 1):
        for z in range(M):
            idx = xp * M + z
            for wt, st in site_mixture(xp, z):
                for w, pr in zip(w3, w_probs):
                    j1 = run_counts(3, 1, st[0], st[1], w)[0]
                    j2 = run_counts(5, 1, st[2], st[3], w)[0]
                    xp_n = (xp + j1) & 1
                    z_n = (z + j1 - j2) % M
                    P_red[idx][xp_n * M + z_n] += wt * pr

    A = [[P_red[j][i] - (Fraction(1) if i == j else Fraction(0)) for j in range(N)] for i in range(N)]
    A[N - 1] = [Fraction(1)] * N
    b = [Fraction(0)] * (N - 1) + [Fraction(1)]
    pi2d = solve_linear_exact(A, b)
    check(all(v > 0 for v in pi2d) and sum(pi2d) == 1, "3-step compat valid dist")

    # Lift to the full 2D torus (Z/16Z)^2: p_full[x][z] = pi2d[(x%2)*M + z] / (M/2)
    # and verify exact 2D 3-step stationarity + slope compatibility at ALL 256 sites!
    p_full = [[pi2d[(x & 1) * M + z] / (M // 2) for z in range(M)] for x in range(M)]
    check(sum(p_full[x][z] for x in range(M) for z in range(M)) == 1, "2D compat total mass")
    next_p = [[Fraction(0)] * M for _ in range(M)]
    for x in range(M):
        for z in range(M):
            pxz = p_full[x][z]
            for wt, st in site_mixture(x, z):
                for w, pr in zip(w3, w_probs):
                    j1 = run_counts(3, 1, st[0], st[1], w)[0]
                    j2 = run_counts(5, 1, st[2], st[3], w)[0]
                    next_p[(x + j1) % M][(z + j1 - j2) % M] += pxz * wt * pr
    for x in range(M):
        for z in range(M):
            check(next_p[x][z] == p_full[x][z], "3-step 2D compat exact stationarity")

    # Check 2-periodic marginals bounded by 2/M (hence H(X_j) >= log2(M) - 1)
    for x in range(M):
        px1 = sum(p_full[x][z] for z in range(M))
        px2 = sum(p_full[(x + z) % M][z] for z in range(M))
        check(px1 <= Fraction(2, M) and px2 <= Fraction(2, M), "compat marginals <= 2/M")
        check(px1 == sum(p_full[(x + 2) % M][z] for z in range(M)), "X1 2-periodic")
        check(px2 == sum(p_full[(x + 2 + z) % M][z] for z in range(M)), "X2 2-periodic")

    pi_z = [pi2d[z] + pi2d[M + z] for z in range(M)]
    core_mass_2 = sum(pi_z[z % M] for z in range(-2, 3))
    check(pi_z[0] > Fraction(1, 8), "3-step compat pi_z(0) > 1/8")
    check(core_mass_2 > Fraction(3, 5), "3-step compat localization |z|<=2 > 3/5")
    check(pi_z[0] > 6 * pi_z[M // 2], "3-step compat peak/trough > 6")
    pi3_sig = sha256("|".join(f"{x.numerator}/{x.denominator}" for x in pi2d).encode("ascii")).hexdigest()[:16]

    emit(f"alpha13_compat_16pairs neg_poly<=-4t pos_poly>=6t "
         f"max_mgf65_neg={max_mgf65_neg} max_mgf65_pos={max_mgf65_pos} "
         f"max_mgf54_neg={max_mgf54_neg} max_mgf54_pos={max_mgf54_pos}")
    emit("alpha13_1step_obstruction " + " ".join(ob1_summary) + " corrupt_1step=rejected")
    emit(f"alpha13_3step_compat_M16 all_256_sites=OK marginals<=2/M=OK "
         f"pi_z(0)>1/8=True mass_|z|<=2>3/5=True peak/trough>6=True "
         f"corrupt_slope=rejected sig={pi3_sig}")


def check_abp_box_and_finite_diagnostics():
    """Check 5: Exact Fraction box ABP + Gambler's Ruin + finite-modulus / finite-horizon diagnostics."""
    # (a) Exact Fraction verification of Discrete Parabolic ABP + Gambler's Ruin on M=8, L=6
    # (satisfies Lemma 3.2/3.3 hypotheses M >= 1, L = 6 >= 2*k_* = 6, z_pad = 3*L = 18).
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
        check(m_star * m_star <= Fraction(96, 7) * L_box * g_l2_sq, "ABP inequality failed")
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
        # Full interior potential vector + face maxima for deterministic regression digest
        u_entries = [u[x][z] for x in range(M_box) for z in range(z_min, z_max + 1)]
        return m_star, g_l2_sq, max_bot, max_top, u_entries

    m_star, g_l2_sq, max_bot, max_top, u_entries = run_exact_abp_box()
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
            num_r = ar * ar + 2 * as2 * as2 + br * br + 2 * bs2 * bs2
            num_s2 = 2 * (ar * as2 + br * bs2)
            dr = num_r - max_num8_rat
            ds = num_s2 - max_num8_s2
            if (dr >= 0 and ds >= 0 and (dr > 0 or ds > 0)) or (
                dr > 0 and ds < 0 and dr * dr > 2 * ds * ds
            ) or (dr < 0 and ds > 0 and 2 * ds * ds > dr * dr):
                max_num8_rat, max_num8_s2 = num_r, num_s2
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

    # Digest covering the full interior ABP potential vector (96 rationals) plus face maxima
    digest_payload = "|".join(
        f"{v.numerator}/{v.denominator}" for v in (u_entries + [m_star, max_bot, max_top])
    )
    abp_sig = sha256(digest_payload.encode("ascii")).hexdigest()[:16]
    emit(f"exact_abp_box M=8,L=6 n_u={len(u_entries)} g_l2^2={g_l2_sq} abp_ok=True "
         f"gambler_ok=True sig={abp_sig} corrupt_g=rejected")
    emit("finite_diag_spectral_avg3step " + " ".join(spec_diag))
    emit("finite_diag_actual_n10 " + " ".join(fin_diag))


def main():
    check_ba358_controls()
    check_jump_laws_and_constants()
    check_1step_testfn_and_wave_obstruction()
    check_biased_alpha_obstructions()
    check_abp_box_and_finite_diagnostics()


if __name__ == "__main__":
    main()
