#!/usr/bin/env python3
"""
Phase 27 Track G — Exact Certificates & Rational Enclosures for:
  - G1.1: Two-Window Disjoint Coupling (H_2W), p_2-adic congruence & counterexamples,
          GF-47 cross-reset rank-jump detection, gapped Uvarov-Christoffel collapse,
          cross-window Vandermonde excess, and Casorati elimination;
  - G1.2: Shifted Prime-Centered Rukhadze-Hata Forms (b > c), 3-line Lucas numerator
          divisibility Phi, translate-robust nonvanishing v_p = -1, zero-float Fraction
          enclosures for translate-robust mu_2 <= 4.764573 (tightening GF-55's reset
          bracket from 6.178813 to 4.764573), mixed (ln 2, ln(3/2)) rank collapse, and
          (ln 2, Li_2(1/2)) p-adic cancellation (v_p >= -2r, equality -2r certified);
  - G1.3: Track B Fixed Polynomial-Kernel Moment Matrices (P1 = t(t-1), P2 = t^2(1-t),
          P3 = t^2(1-t)^2): exact Sylvester PD, exact Wilson pole v_p = -r, deterministic
          drop v_p(s1(p-2)) >= 0, exact Jacobi polynomials Q_k in Z[u] with automatic
          Lucas content Phi^(P1), zero-float Fraction enclosures for mu_2^(P1) <= 5.365005,
          exact r = 1 Shannon entropy ceiling H <= ln 2, and finite like-for-like primitive
          integer OP height comparison across P1, P2, P3 (heuristic evidence for d >= 3);
  - G2:   Toeplitz 5-Regime Diagnostic & Finite-vs-Asymptotic Traps: exact Verblunsky
          phases for Regime 3 (P = 1, 2, 3), exact Weinstein-Aronszajn P*log(r) atom-count
          law, exact GF-16 law for E_2/3 (D_3 = 25/32 > 0, D_4 = 0), Y_{b,2} fixed-point
          rotation & Regime 2 positive fixed-m determinants, Trap 3 exact det G_{54, r}(1) = 1
          (r <= 27) for rational 1/81 (a_* = 0), Regime 4 same-dimension oscillation, and
          Regime 5 K_b quantitative sandwich;
  - G3:   Unconditional GF-52 Short-Moving-Window Upgrade (prime-packed L^2 log L exponent
          2*kappa_0 < 12; L^3 holds for every C > 0): pure Fraction enclosures of kappa_0 and
          2*kappa_0 = 2(1 + 1/ln 2)^2 < 12, small-prime exclusion CRT divisor bounds, exact
          moving-window CRT plantings on E(16), E_odd(16), E_+(16), exact elementary X^{1/3}
          squarefree bound verification, Fejer nonnegative shift-weight sum at theta = pi,
          and GF-56 external-GRH scope bookkeeping.

Design policy:
  - ZERO floats in any [exact], [encl], or [consistency] function (AST-checked for no
    float/complex literals or constructors, strict integer-only math attribute whitelist,
    no negative constant exponents, and no int/int literal division; / acts only on Fraction).
  - Standard library only.

Run:
    python -B scripts/phase27_determinants_analytic.py
"""

from __future__ import annotations

import ast
import math
from fractions import Fraction
from pathlib import Path


EXACT_COUNT = 0
ENCL_COUNT = 0
CONSISTENCY_COUNT = 0


def check_exact(cond: bool, msg: str) -> None:
    global EXACT_COUNT
    if not cond:
        raise AssertionError(f"[EXACT FAIL] {msg}")
    EXACT_COUNT += 1


def check_encl(cond: bool, msg: str) -> None:
    global ENCL_COUNT
    if not cond:
        raise AssertionError(f"[ENCL FAIL] {msg}")
    ENCL_COUNT += 1


def check_consistency(cond: bool, msg: str) -> None:
    global CONSISTENCY_COUNT
    if not cond:
        raise AssertionError(f"[CONSISTENCY FAIL] {msg}")
    CONSISTENCY_COUNT += 1


# =============================================================================
# Core Pure-Integer & Pure-Fraction Utilities (ZERO FLOATS)
# =============================================================================


def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if is_p[p]:
            start = p * p
            is_p[start : limit + 1 : p] = b"\x00" * ((limit - start) // p + 1)
    return [i for i in range(2, limit + 1) if is_p[i]]


def is_prime(n: int) -> bool:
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


def lcm_upto(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res = math.lcm(res, i)
    return res


def vp_int(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("vp_int(0) is infinite")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vp_frac(f: Fraction, p: int) -> int:
    if f == 0:
        raise ValueError("vp_frac(0) is infinite")
    return vp_int(f.numerator, p) - vp_int(f.denominator, p)


def mod_p_frac(f: Fraction, p: int) -> int:
    """Reduce a p-integral Fraction modulo p."""
    check_exact(f.denominator % p != 0, f"not p-integral at p={p}: {f}")
    return (f.numerator * pow(f.denominator, -1, p)) % p


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    """Exact Bareiss / Gaussian elimination determinant over Q."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    a = [row[:] for row in mat]
    sign = Fraction(1)
    for c in range(n):
        piv = None
        for r in range(c, n):
            if a[r][c] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            a[c], a[piv] = a[piv], a[c]
            sign = -sign
        pv = a[c][c]
        sign *= pv
        for r in range(c + 1, n):
            fac = a[r][c] / pv
            if fac != 0:
                for k in range(c, n):
                    a[r][k] -= fac * a[c][k]
    return sign


def solve_linear_frac(mat: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    n = len(rhs)
    aug = [mat[i][:] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular linear system")
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for k in range(col, n + 1):
            aug[col][k] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for k in range(col, n + 1):
                    aug[r][k] -= fac * aug[col][k]
    return [aug[i][n] for i in range(n)]


def is_posdef_sylvester(mat: list[list[Fraction]]) -> bool:
    """Certify strict positive-definiteness via exact leading principal minors."""
    n = len(mat)
    for k in range(1, n + 1):
        sub = [row[:k] for row in mat[:k]]
        if det_frac(sub) <= 0:
            return False
    return True


def outward_lo(f: Fraction, scale: int = 10**12) -> Fraction:
    """Exact pure-integer outward lower rounding: returns r <= f with den(r) | scale."""
    q = (f.numerator * scale) // f.denominator
    return Fraction(q, scale)


def outward_hi(f: Fraction, scale: int = 10**12) -> Fraction:
    """Exact pure-integer outward upper rounding: returns r >= f with den(r) | scale."""
    num = f.numerator * scale
    den = f.denominator
    q = -((-num) // den)
    return Fraction(q, scale)


def ln_frac_encl(x: Fraction, terms: int = 20) -> tuple[Fraction, Fraction]:
    """
    Rigorous outward-rounded pure-Fraction enclosure [lo, hi] for ln(x), x > 0.
    Reduces x = 2^m * y with y in [2/3, 4/3] so |z| = |(y-1)/(y+1)| <= 1/5,
    and uses ln(y) = 2 * sum_{k>=0} z^{2k+1}/(2k+1) with exact geometric tail bound.
    """
    if x <= 0:
        raise ValueError("ln requires x > 0")

    def _ln_near_one(y: Fraction, n_terms: int) -> tuple[Fraction, Fraction]:
        z = (y - 1) / (y + 1)
        az = abs(z)
        assert az < Fraction(1, 2), f"|z| too large: {az}"
        z2 = z * z
        pw = z
        s = Fraction(0)
        for k in range(n_terms):
            s += pw / (2 * k + 1)
            pw *= z2
        tail = abs(pw) / ((2 * n_terms + 1) * (1 - z2))
        if z >= 0:
            return (outward_lo(2 * s), outward_hi(2 * (s + tail)))
        return (outward_lo(2 * (s - tail)), outward_hi(2 * s))

    ln43_lo, ln43_hi = _ln_near_one(Fraction(4, 3), terms)
    ln98_lo, ln98_hi = _ln_near_one(Fraction(9, 8), terms)
    ln2_lo = 2 * ln43_lo + ln98_lo
    ln2_hi = 2 * ln43_hi + ln98_hi

    m = 0
    y = x
    while y > Fraction(4, 3):
        y /= 2
        m += 1
    while y < Fraction(2, 3):
        y *= 2
        m -= 1
    ly_lo, ly_hi = _ln_near_one(y, terms)
    if m >= 0:
        return (outward_lo(m * ln2_lo + ly_lo), outward_hi(m * ln2_hi + ly_hi))
    return (outward_lo(m * ln2_hi + ly_lo), outward_hi(m * ln2_lo + ly_hi))


def ln_int_encl(n: int, terms: int = 20) -> tuple[Fraction, Fraction]:
    return ln_frac_encl(Fraction(n, 1), terms)


def bisect_root_encl(fn, lo: Fraction, hi: Fraction, steps: int = 55) -> tuple[Fraction, Fraction]:
    """Pure-Fraction bisection for a strictly monotone function fn(lo) < 0 < fn(hi) (or reversed)."""
    flo = fn(lo)
    fhi = fn(hi)
    assert flo * fhi < 0, "root not bracketed"
    for _ in range(steps):
        mid = (lo + hi) / 2
        fmid = fn(mid)
        if fmid == 0:
            return (mid, mid)
        if (flo < 0 and fmid < 0) or (flo > 0 and fmid > 0):
            lo, flo = mid, fmid
        else:
            hi, fhi = mid, fmid
    return (lo, hi)


# =============================================================================
# Precomputed BBP States s_n for ln 2 and s_n^{[2]} for Li_2(1/2)
# =============================================================================


def build_bbp_ln2(max_n: int) -> list[Fraction]:
    s = [Fraction(0)] * (max_n + 1)
    for n in range(1, max_n + 1):
        s[n] = 2 * s[n - 1] + Fraction(1, n)
    return s


def build_bbp_ln32(max_n: int) -> list[Fraction]:
    s = [Fraction(0)] * (max_n + 1)
    for n in range(1, max_n + 1):
        s[n] = 3 * s[n - 1] + Fraction(1, n)
    return s


def build_bbp_li2(max_n: int) -> list[Fraction]:
    s = [Fraction(0)] * (max_n + 1)
    for n in range(1, max_n + 1):
        s[n] = 2 * s[n - 1] + Fraction(1, n * n)
    return s


# =============================================================================
# SECTION 1: G1.1 — Two-Window Disjoint Coupling (H_2W) & Cross-Reset Analysis
# =============================================================================


def section_1_two_window(s_ln2: list[Fraction]) -> None:
    # 1A. Exact p_2-adic congruence: p_2^{r_2} det H_2W == (-1)^{r_2(r_2-1)/2} det H^{(11)} (mod p_2)
    configs = [
        (5, 2, 17, 2), (5, 2, 19, 2), (7, 2, 19, 2), (7, 3, 23, 2),
        (7, 3, 29, 3), (11, 3, 29, 3), (11, 3, 31, 3), (11, 4, 37, 3),
        (13, 3, 37, 3), (13, 3, 41, 3), (13, 4, 43, 3), (17, 3, 47, 3),
        (17, 4, 53, 3), (19, 3, 59, 3), (19, 4, 61, 3),
    ]
    for p1, r1, p2, r2 in configs:
        M1 = p1 - r1 + 1
        M2 = p2 - r2 + 1
        a1, b1 = M1 // 2, M1 - M1 // 2
        a2, b2 = M2 // 2, M2 - M2 // 2
        alpha = list(range(a1, a1 + r1)) + list(range(a2, a2 + r2))
        beta = list(range(b1, b1 + r1)) + list(range(b2, b2 + r2))
        R = r1 + r2
        # Verify disjointness hypothesis: off-diagonal indices strictly < p2
        check_exact(alpha[r1 - 1] + beta[R - 1] < p2, f"off-diag < p2 at {(p1, r1, p2, r2)}")
        check_exact(alpha[R - 1] + beta[r1 - 1] < p2, f"off-diag2 < p2 at {(p1, r1, p2, r2)}")
        check_exact(M2 + 2 * r2 - 2 < 2 * p2, f"window2 < 2*p2 at {(p1, r1, p2, r2)}")
        for shift_mode in (0, 1):
            H = [
                [
                    s_ln2[alpha[i] + beta[j]] - (shift_mode * (i * 3 + j * 5 + 1))
                    for j in range(R)
                ]
                for i in range(R)
            ]
            H11 = [row[:r1] for row in H[:r1]]
            dH = det_frac(H)
            d11 = det_frac(H11)
            lhs = Fraction(p2**r2, 1) * dH
            rhs = Fraction((-1) ** (r2 * (r2 - 1) // 2), 1) * d11
            check_exact(
                mod_p_frac(lhs, p2) == mod_p_frac(rhs, p2),
                f"p2 congruence failed at {(p1, r1, p2, r2)}, mode={shift_mode}",
            )
            if mod_p_frac(d11, p2) != 0:
                check_exact(vp_frac(dH, p2) == -r2, f"expected vp2=-r2 at {(p1, r1, p2, r2)}")
            else:
                check_exact(vp_frac(dH, p2) > -r2, f"expected vp2>-r2 at {(p1, r1, p2, r2)}")

    # 1B. Explicit weakened-nonvanishing counterexamples where p_2 | num(det H^{(11)})
    # Counterexample 1 (clean dyadic shift m_4 = 1, p1=5, r1=2; p2=19, r2=2):
    H11_c1 = [
        [s_ln2[4 + i + j] - (1 << (i + j)) for j in range(2)]
        for i in range(2)
    ]
    d11_c1 = det_frac(H11_c1)
    check_exact(d11_c1 == Fraction(-4237, 1800), f"d11_c1={d11_c1}")
    check_exact(4237 == 19 * 223, "4237 = 19 * 223")
    alpha_c1 = [2, 3, 9, 10]
    beta_c1 = [2, 3, 9, 10]
    H2W_c1 = [
        [s_ln2[alpha_c1[i] + beta_c1[j]] - (1 << (alpha_c1[i] + beta_c1[j] - 4)) for j in range(4)]
        for i in range(4)
    ]
    d2W_c1 = det_frac(H2W_c1)
    check_exact(vp_frac(d2W_c1, 19) == -1, f"clean counterexample vp19={vp_frac(d2W_c1, 19)}")
    check_exact(vp_frac(d2W_c1, 19) > -2, "strictly weaker than -r2 = -2")

    # Counterexample 2 (unshifted m = 0, p1=7, r1=3; p2=173, r2=2):
    H11_c2 = [[s_ln2[5 + i + j] for j in range(3)] for i in range(3)]
    d11_c2 = det_frac(H11_c2)
    check_exact(d11_c2 == Fraction(246871, 17781120), f"d11_c2={d11_c2}")
    check_exact(246871 == 173 * 1427, "246871 = 173 * 1427")
    s_180 = build_bbp_ln2(180)
    alpha_c2 = [2, 3, 4, 86, 87]
    beta_c2 = [3, 4, 5, 86, 87]
    check_exact(alpha_c2[2] + beta_c2[4] == 91 < 173, "off-diag < 173")
    H2W_c2 = [[s_180[alpha_c2[i] + beta_c2[j]] for j in range(5)] for i in range(5)]
    d2W_c2 = det_frac(H2W_c2)
    check_exact(vp_frac(d2W_c2, 173) == -1, "unshifted counterexample vp173=-1 > -2")

    # 1C. Cross-reset GF-47 detection (straddling reset n1, outside single-block hypothesis of GF-50 Thm 5.1(1))
    # Block 0: [24, 36), Q0 = 13*17*19*23; Block 1: [36, 54), Q1 = 19*23*29*31
    Q0_a = 13 * 17 * 19 * 23
    Q1_a = 19 * 23 * 29 * 31
    delta0_a = Fraction(1, Q0_a)
    delta1_a = Fraction(1, Q1_a)

    def s_tilde_a(n: int) -> Fraction:
        if n < 36:
            return s_ln2[n] + (1 << (n - 24)) * delta0_a
        return s_ln2[n] + (1 << (n - 36)) * delta1_a

    # Verify reset jump eta_1 != 0 at n = 36 and exact recurrence inside each block
    for n in range(24, 35):
        check_exact(s_tilde_a(n + 1) - 2 * s_tilde_a(n) == Fraction(1, n + 1), "block 0 rec")
    for n in range(36, 53):
        check_exact(s_tilde_a(n + 1) - 2 * s_tilde_a(n) == Fraction(1, n + 1), "block 1 rec")
    eta1_a = s_tilde_a(36) - 2 * s_tilde_a(35) - Fraction(1, 36)
    check_exact(eta1_a == delta1_a - (1 << 12) * delta0_a and eta1_a != 0, "nonzero reset jump")

    # Two-window matrix straddling reset n1=36: Window 1 [28, 30] < 36, Midpoint [37, 39] >= 36, Window 2 [46, 48] >= 36
    idx_a = [14, 15, 23, 24]
    H_true_a = [[s_ln2[i + j] for j in idx_a] for i in idx_a]
    H_res_a = [[s_tilde_a(i + j) for j in idx_a] for i in idx_a]
    d_true_a = det_frac(H_true_a)
    d_res_a = det_frac(H_res_a)
    check_exact(vp_frac(d_true_a, 29) == -2, "actual ln 2 has vp29 = -2")
    check_exact(vp_frac(d_res_a, 29) == -3, "GF-47 reset jumps vp29 from -2 to -3")

    # Second cross-reset certificate demonstrating NON-ENTERING reset prime rank 1 -> rank 2!
    # Block 0: [40, 60), Q0 = prod primes in (20, 40] = 23*29*31*37; Block 1: [60, 90), Q1 = prod (30, 60]
    Q0_b = 23 * 29 * 31 * 37
    Q1_b = 31 * 37 * 41 * 43 * 47 * 53 * 59
    delta0_b = Fraction(1, Q0_b)
    delta1_b = Fraction(1, Q1_b)

    def s_tilde_b(n: int) -> Fraction:
        if n < 60:
            return s_ln2[n] + (1 << (n - 40)) * delta0_b
        return s_ln2[n] + (1 << (n - 60)) * delta1_b

    # Window 1 around p1=53 (r1=2, [52, 54] < 60), Window 2 around p2=67 (r2=2, [66, 68] >= 60),
    # Midpoint [59, 61] -> choose [52, 54] and [68, 70] so midpoint is [60, 62] >= 60!
    # Wait: p1=53 -> a1=b1=26 (indices 52,53,54 < 60); p2=67? M2=66 gives 26+33=59<60; take p2=71, r2=2, M2=70 -> a2=b2=35!
    # Then Window 1=[52,54] < 60, Midpoint=[61,63] >= 60, Window 2=[70,72] >= 60, and 2*37 = 74 > 72!
    idx_b = [26, 27, 35, 36]
    check_exact(27 + 27 == 54 < 60 and 26 + 35 == 61 >= 60, "clean block split at 60")
    H_true_b = [[s_ln2[i + j] for j in idx_b] for i in idx_b]
    H_res_b = [[s_tilde_b(i + j) for j in idx_b] for i in idx_b]
    d_true_b = det_frac(H_true_b)
    d_res_b = det_frac(H_res_b)
    # Every prime q in {41, 43, 47} lies in (n_0=40, M_1=52) with 2*q > 72: non-entering in H_2W, q nmid M0, q | M1!
    for q in (41, 43, 47):
        check_exact(all((i + j) % q != 0 for i in idx_b for j in idx_b), f"{q} never enters H_b")
        check_exact(vp_frac(d_true_b, q) == -1, f"non-entering q={q} has rank 1 (vp=-1) on actual ln 2")
        check_exact(vp_frac(d_res_b, q) == -2, f"GF-47 reset jumps non-entering q={q} from vp=-1 to vp=-2")
    # Also entering prime q = 53 jumps from vp=-2 to vp=-3!
    check_exact(vp_frac(d_true_b, 53) == -2 and vp_frac(d_res_b, 53) == -3, "q=53 jumps -2 -> -3")

    # 1D. Exact Gapped Uvarov-Christoffel 1-D Collapse (det H_2W(m) is strictly AFFINE in m_M1!)
    # For clean two-window shifts m_{u+v} = 2^{u+v-M1} * m_M1, det H_2W(m) = c_0 + c_1 * m_M1 (degree 1, NOT degree R!)
    for p1, r1, p2, r2 in [(7, 3, 19, 3), (11, 3, 29, 3), (11, 4, 31, 4)]:
        M1 = p1 - r1 + 1
        M2 = p2 - r2 + 1
        a1, b1 = M1 // 2, M1 - M1 // 2
        a2, b2 = M2 // 2, M2 - M2 // 2
        alpha = list(range(a1, a1 + r1)) + list(range(a2, a2 + r2))
        beta = list(range(b1, b1 + r1)) + list(range(b2, b2 + r2))
        R = r1 + r2
        vals = []
        for m0 in range(5):
            Hm = [
                [s_ln2[alpha[i] + beta[j]] - m0 * (1 << (alpha[i] + beta[j] - M1)) for j in range(R)]
                for i in range(R)
            ]
            vals.append(det_frac(Hm))
        # Exact second differences must vanish identically (affine in m0 = rank-1 collapse!)
        for k in range(3):
            check_exact(vals[k + 2] - 2 * vals[k + 1] + vals[k] == 0, f"affine collapse at {(p1, r1, p2, r2)}")
        # Also verify explicit column reduction leaves epsilon ONLY in column 0:
        # Applying col_v <- 2*col_{v-1} - col_v (v != 0, r1) and col_{r1} <- 2^Delta * col_{r1-1} - col_{r1}
        Delta = beta[r1] - beta[r1 - 1]
        for m0 in (0, 7):
            Hm = [
                [s_ln2[alpha[i] + beta[j]] - m0 * (1 << (alpha[i] + beta[j] - M1)) for j in range(R)]
                for i in range(R)
            ]
            # Right-to-left column operations
            Red = [row[:] for row in Hm]
            for v in range(R - 1, 0, -1):
                mult = (1 << Delta) if v == r1 else 2
                for i in range(R):
                    Red[i][v] = mult * Red[i][v - 1] - Red[i][v]
            # Columns 1..R-1 must be INDEPENDENT of m0!
            if m0 == 0:
                Red0 = Red
            else:
                for i in range(R):
                    for v in range(1, R):
                        check_exact(Red[i][v] == Red0[i][v], "reduced col v>=1 independent of m0")
                # Determinant matches up to (-1)^{R-1}
                check_exact(det_frac(Red) == ((-1) ** (R - 1)) * det_frac(Hm), "col-red det identity")

    # 1E. Cross-window Vandermonde excess in rank-sensitive clearing D_B3(S) vs 1/|det C'(S, S)|
    # Pure integer comparison: D_B3(S) * |det C'(S, S)| > L_{p2} strictly and grows rapidly!
    ratios_excess = []
    for p1, r1, p2, r2 in [(11, 4, 31, 4), (17, 6, 47, 6), (23, 8, 67, 8)]:
        M1 = p1 - r1 + 1
        M2 = p2 - r2 + 1
        a1, b1 = M1 // 2, M1 - M1 // 2
        a2, b2 = M2 // 2, M2 - M2 // 2
        alpha = list(range(a1, a1 + r1)) + list(range(a2, a2 + r2))
        beta = list(range(b1, b1 + r1)) + list(range(b2, b2 + r2))
        R = r1 + r2
        Cp = [[Fraction(1, alpha[i] + beta[j]) for j in range(R)] for i in range(R)]
        dCp = abs(det_frac(Cp))
        maxidx = alpha[-1] + beta[-1]
        DB3 = 1
        for q in sieve_primes(maxidx):
            e = 1
            while q**e <= maxidx:
                d = q**e
                mc: dict[int, int] = {}
                nc: dict[int, int] = {}
                for i in range(R):
                    if i in (0, r1):
                        continue
                    c = (-alpha[i]) % d
                    mc[c] = mc.get(c, 0) + 1
                for j in range(R):
                    c = beta[j] % d
                    nc[c] = nc.get(c, 0) + 1
                rk = sum(min(mc.get(c, 0), nc.get(c, 0)) for c in mc)
                r0 = 1 if d <= alpha[0] + beta[-1] else 0
                rr1 = 1 if d <= alpha[r1] + beta[-1] else 0
                DB3 *= q ** min(R, r0 + rr1 + rk)
                e += 1
        Lp2 = lcm_upto(p2)
        excess_over_Lp2 = Fraction(DB3, Lp2) * dCp
        ratios_excess.append(excess_over_Lp2)
        check_exact(excess_over_Lp2 > 1, f"DB3*|dCp| > Lp2 at {(p1, r1, p2, r2)}")
    # Verify rapid growth: excess at r=6 exceeds 10^10, at r=8 exceeds 10^21!
    check_exact(ratios_excess[0] > 900, f"r=4 excess={ratios_excess[0]}")
    check_exact(ratios_excess[1] > 10**10, "r=6 excess > 10^10")
    check_exact(ratios_excess[2] > 10**21, "r=8 excess > 10^21")

    # 1F. Two-window Casorati elimination identity
    for n1, n2 in [(5, 11), (10, 19), (24, 41)]:
        for m1, m2 in [(0, 0), (3, 17)]:
            cas = det_frac([
                [s_ln2[n1] - m1, Fraction(1 << n1, 1)],
                [s_ln2[n2] - m2, Fraction(1 << n2, 1)],
            ])
            # 2^{n2}(s_{n1} - m1) - 2^{n1}(s_{n2} - m2) = 2^{n1}(2^{n2-n1}(s_{n1}-m1) - (s_{n2}-m2))
            # = -2^{n1} * sum_{t=n1+1}^{n2} 2^{n2-t}/t + 2^{n1} m2 - 2^{n2} m1
            gap_sum = sum(Fraction(1 << (n2 - t), t) for t in range(n1 + 1, n2 + 1))
            rhs = -(1 << n1) * gap_sum + (1 << n1) * m2 - (1 << n2) * m1
            check_exact(cas == rhs, f"Casorati identity at {(n1, n2, m1, m2)}")


# =============================================================================
# SECTION 2: G1.2 — Shifted Prime-Centered Rukhadze-Hata Forms & Mixed Matrices
# =============================================================================


def shifted_rh_lucas_encl(
    A_num: int, B_num: int, C_num: int, D: int, m_cut: int = 120
) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]:
    """
    Pure-Fraction outward-rounded enclosures for shifted Rukhadze-Hata tuple (A, B, C; D)
    with A_num + B_num - C_num = D, B_num > C_num.
    Returns: (dp_lo, dp_hi, gI_lo, gI_hi, gA_lo, gA_hi, mu2_lo, mu2_hi).
    """
    assert A_num + B_num - C_num == D and B_num > C_num > 0
    A = Fraction(A_num, D)
    B = Fraction(B_num, D)
    C = Fraction(C_num, D)
    # 1. Exact partition points of [0, D] for {A u} + {B u} < {C u}
    pts_set = {Fraction(0), Fraction(D)}
    for N in (A_num, B_num, C_num):
        for k in range(1, N):
            pts_set.add(Fraction(D * k, N))
    for k in range(1, D):
        pts_set.add(Fraction(k, 1))
    pts = sorted(pts_set)
    active_intervals: list[tuple[Fraction, Fraction]] = []
    for i in range(len(pts) - 1):
        u1, u2 = pts[i], pts[i + 1]
        um = (u1 + u2) / 2
        fa = (A * um) - int(A * um)
        fb = (B * um) - int(B * um)
        fc = (C * um) - int(C * um)
        if fa + fb < fc:
            assert u1 > 0
            active_intervals.append((u1, u2))
    # Monotone lower bound: finite sum over 0 <= m < m_cut of (1/(m*D+u1) - 1/(m*D+u2))
    # Upper bound: add exact integral tail over m >= m_cut!
    # Since f(x) = 1/(x+u1) - 1/(x+u2) = (u2-u1)/((x+u1)(x+u2)) is strictly decreasing in x >= 0:
    # sum_{m >= m_cut} f(m*D) <= f(m_cut*D) + (1/D) * int_{m_cut*D}^inf (1/(x+u1) - 1/(x+u2)) dx
    # = f(m_cut*D) + (1/D) * ln((m_cut*D + u2)/(m_cut*D + u1))
    # <= f(m_cut*D) + (u2 - u1) / (D * (m_cut*D + u1))!
    dp_lo = Fraction(0)
    dp_hi = Fraction(0)
    for u1, u2 in active_intervals:
        s_fin = Fraction(0)
        for m in range(m_cut):
            s_fin += Fraction(1, m * D + u1) - Fraction(1, m * D + u2)
        dp_lo += s_fin
        x0 = m_cut * D
        f_x0 = Fraction(1, x0 + u1) - Fraction(1, x0 + u2)
        tail_up = f_x0 + (u2 - u1) / (D * (x0 + u1))
        dp_hi += s_fin + tail_up

    # 2. Saddle roots of q(t) = t^2 - (3A + 2B - C) t + 2A = 0:
    # q(0) = 2A > 0, q(1) = -B < 0, q(2) = -2C < 0, q(inf) = +inf
    qb = 3 * A + 2 * B - C
    qc = 2 * A

    def qpoly(t: Fraction) -> Fraction:
        return t * t - qb * t + qc

    t1_lo, t1_hi = bisect_root_encl(qpoly, Fraction(0), Fraction(1), 60)
    # Find upper bracket for t2 > 2
    hi2 = Fraction(3)
    while qpoly(hi2) <= 0:
        hi2 *= 2
    t2_lo, t2_hi = bisect_root_encl(qpoly, Fraction(2), hi2, 60)

    # Evaluate phi_I(t) = A ln(t) + B ln(1-t) - C ln(2-t)
    # Since t1 is the unique global maximum of phi_I on (0, 1):
    # - Lower bound on phi_I(t1) (= upper bound on g_I = -phi_I(t1)): evaluate at t1_lo (valid for any point!)
    # - Upper bound on phi_I(t1) (= lower bound on g_I = -phi_I(t1)): by concavity? Even simpler:
    #   On [t1_lo, t1_hi], A ln(t) <= A ln(t1_hi), B ln(1-t) <= B ln(1-t1_lo), -C ln(2-t) <= -C ln(2-t1_hi)!
    l_t1_lo = ln_frac_encl(t1_lo)
    l_t1_hi = ln_frac_encl(t1_hi)
    l_1mt1_lo = ln_frac_encl(1 - t1_hi)
    l_1mt1_hi = ln_frac_encl(1 - t1_lo)
    l_2mt1_lo = ln_frac_encl(2 - t1_hi)
    l_2mt1_hi = ln_frac_encl(2 - t1_lo)
    phiI_hi = A * l_t1_hi[1] + B * l_1mt1_hi[1] - C * l_2mt1_lo[0]
    phiI_lo = A * l_t1_lo[0] + B * l_1mt1_lo[0] - C * l_2mt1_hi[1]
    gI_lo = -phiI_hi
    gI_hi = -phiI_lo

    # Evaluate phi_A(t) = A ln(t) + B ln(t-1) - C ln(t-2) on [t2_lo, t2_hi] (unique minimum on (2, inf)):
    l_t2_lo = ln_frac_encl(t2_lo)
    l_t2_hi = ln_frac_encl(t2_hi)
    l_t2m1_lo = ln_frac_encl(t2_lo - 1)
    l_t2m1_hi = ln_frac_encl(t2_hi - 1)
    l_t2m2_lo = ln_frac_encl(t2_lo - 2)
    l_t2m2_hi = ln_frac_encl(t2_hi - 2)
    gA_hi = A * l_t2_hi[1] + B * l_t2m1_hi[1] - C * l_t2m2_lo[0]
    gA_lo = A * l_t2_lo[0] + B * l_t2m1_lo[0] - C * l_t2m2_hi[1]

    ln2_lo, ln2_hi = ln_frac_encl(Fraction(2, 1))
    # mu_2 = (1 - dp + g_A) / ((1 - B) * ln 2)
    mu2_hi = outward_hi((1 - dp_lo + gA_hi) / ((1 - B) * ln2_lo))
    mu2_lo = outward_lo((1 - dp_hi + gA_lo) / ((1 - B) * ln2_hi))
    return (
        outward_lo(dp_lo), outward_hi(dp_hi),
        outward_lo(gI_lo), outward_hi(gI_hi),
        outward_lo(gA_lo), outward_hi(gA_hi),
        mu2_lo, mu2_hi,
    )


def section_2_numerator_divisibility(
    s_ln2: list[Fraction], s_ln32: list[Fraction], s_li2: list[Fraction]
) -> dict[str, tuple[Fraction, ...]]:
    # 2A. GF-50 Zero-Content Obstruction: P_{r-1}^{(0, M)}(1) = 1 and gcd_j c_j = 1 identically
    for M in range(1, 21):
        for r in range(1, 13):
            coeffs = [
                ((-1) ** (r - 1 - j)) * math.comb(r - 1, j) * math.comb(M + r - 1 + j, r - 1)
                for j in range(r)
            ]
            check_exact(sum(coeffs) == 1, f"P(1) != 1 at M={M}, r={r}")
            check_exact(math.gcd(*coeffs) == 1, f"content != 1 at M={M}, r={r}")

    # 2B. 3-line Lucas Numerator-Divisibility Theorem & Translate-Robust Nonvanishing for I(M+c, b, c)
    # Test across primes p in [13, 89] for ratio near (10, 5, 3; 12) and (24, 12, 7; 29)
    primes_test = [p for p in sieve_primes(89) if p >= 13]
    for p in primes_test:
        # Take b = (5*p)//12, c = (3*p)//12 (ensure 1 <= c < b < p), M = p - b, a = M + c
        b = max(2, (5 * p) // 12)
        c = max(1, min(b - 1, (3 * p) // 12))
        M = p - b
        a = M + c
        raw_coeffs = [((-1) ** k) * math.comb(b, k) * math.comb(a + k, c) for k in range(b + 1)]
        phi = math.gcd(*raw_coeffs)
        # Verify Lucas criterion: EVERY prime q <= a+b with (a%q)+(b%q) < (c%q) divides phi!
        for q in sieve_primes(a + b):
            if (a % q) + (b % q) < (c % q):
                check_exact(phi % q == 0, f"Lucas prime {q} failed to divide phi at p={p}")
        # Verify p does NOT divide phi (since c < p => p nmid C(p+c, c))
        check_exact(phi % p != 0, f"p={p} divided phi!")
        red_coeffs = [x // phi for x in raw_coeffs]
        check_exact(red_coeffs[b] % p != 0, f"p={p} divided top reduced coeff")
        A0_red = sum(red_coeffs[k] * (1 << k) for k in range(b + 1))
        B_red = sum(red_coeffs[k] * s_ln2[M + k] for k in range(b + 1))
        Lp = lcm_upto(p)
        check_exact((Lp * B_red).denominator == 1, f"Lp * B_red not integer at p={p}")
        # Check translate-robust integrality and v_p = -1 across 4 translates with den(x) | L_M!
        LM = lcm_upto(M)
        translates = [
            Fraction(0, 1),
            Fraction(1, LM),
            s_ln2[M],
            Fraction(7, max(1, LM // math.gcd(LM, 6))),
        ]
        for x in translates:
            lam = A0_red * x - B_red
            check_exact(lam != 0, f"lam == 0 at p={p}, x={x}")
            check_exact(vp_frac(lam, p) == -1, f"vp(lam) != -1 at p={p}")
            check_exact((Lp * lam).denominator == 1, f"Lp * lam not integer at p={p}")

    # 2C. Exact pure-Fraction outward enclosures for flagship shifted Rukhadze-Hata tuples!
    encl_10_5_3 = shifted_rh_lucas_encl(10, 5, 3, 12, m_cut=140)
    dp_lo, dp_hi, gI_lo, gI_hi, gA_lo, gA_hi, mu2_lo, mu2_hi = encl_10_5_3
    # Activation margin strictly positive: g_I > 1 - Delta_Phi!
    check_encl(dp_lo > Fraction(1560, 10000), f"dp_lo(10,5,3)={dp_lo}")
    check_encl(gI_lo > 1 - dp_lo + Fraction(20, 1000), f"margin(10,5,3)={gI_lo - (1 - dp_lo)}")
    check_encl(mu2_hi < Fraction(48045, 10000), f"mu2_hi(10,5,3)={mu2_hi}")
    check_encl(mu2_lo > Fraction(48030, 10000), f"mu2_lo(10,5,3)={mu2_lo}")

    encl_24_12_7 = shifted_rh_lucas_encl(24, 12, 7, 29, m_cut=140)
    dp2_lo, dp2_hi, gI2_lo, gI2_hi, gA2_lo, gA2_hi, mu2_2_lo, mu2_2_hi = encl_24_12_7
    check_encl(dp2_lo > Fraction(1480, 10000), f"dp_lo(24,12,7)={dp2_lo}")
    check_encl(gI2_lo > 1 - dp2_lo + Fraction(45, 10000), f"margin(24,12,7)={gI2_lo - (1 - dp2_lo)}")
    check_encl(mu2_2_hi < Fraction(47655, 10000), f"mu2_hi(24,12,7)={mu2_2_hi}")
    check_encl(mu2_2_lo > Fraction(47640, 10000), f"mu2_lo(24,12,7)={mu2_2_lo}")
    # Reset-count / bare-transition constant 1 / log_2(mu2) > 0.4439
    # (beats GF-50 0.3806 and CC-05 0.1966; weaker than published AR 0.4528 / Marcovecchio 0.5441 on bare ln 2;
    # genuine advance is translate-robust mu2 <= 4.764573 across all den(x) | L_M and GF-55 reset bracket)
    ln_mu2_hi = ln_frac_encl(mu2_2_hi)[1]
    ln2_lo = ln_frac_encl(Fraction(2, 1))[0]
    trans_lo = ln2_lo / ln_mu2_hi
    check_encl(trans_lo > Fraction(4439, 10000), f"trans_lo={trans_lo}")

    # 2D. Exact rank collapse of mixed (ln 2, ln(3/2)) 2r x 2r Sylvester-Hankel matrices
    for p, r in [(7, 2), (11, 2), (11, 3), (13, 2), (13, 3), (17, 3), (19, 4)]:
        M = p - 2 * r + 1
        if M < 1:
            continue
        Smat = [[s_ln2[M + i + j] for j in range(2 * r)] for i in range(r)] + [
            [s_ln32[M + i + j] for j in range(2 * r)] for i in range(r)
        ]
        check_exact(det_frac(Smat) == 0, f"mixed (ln2, ln(3/2)) did not collapse at p={p}, r={r}")
        # Also check that row-differenced rows i>=1 of top and bottom blocks are IDENTICAL!
        for i in range(1, r):
            for j in range(2 * r):
                top_diff = s_ln2[M + i + j] - 2 * s_ln2[M + i - 1 + j]
                bot_diff = s_ln32[M + i + j] - 3 * s_ln32[M + i - 1 + j]
                check_exact(top_diff == bot_diff == Fraction(1, M + i + j), "identical Cauchy rows")

    # 2E. Exact p-adic cancellation in mixed (ln 2, Li_2(1/2)) 2r x 2r Sylvester-Hankel:
    # v_p(det) >= -2r proved (loses >= p^r from naive -3r because p^2 s_n^{[2]} - p s_n in p Z_{(p)});
    # exact equality v_p(det) = -2r certified in all 7 test cases below!
    for p, r in [(7, 2), (11, 2), (11, 3), (13, 2), (13, 3), (17, 3), (19, 3)]:
        M = p - 2 * r + 1
        Smat = [[s_ln2[M + i + j] for j in range(2 * r)] for i in range(r)] + [
            [s_li2[M + i + j] for j in range(2 * r)] for i in range(r)
        ]
        dS = det_frac(Smat)
        check_exact(dS != 0, f"mixed (ln2, Li2) vanished at p={p}, r={r}")
        check_exact(vp_frac(dS, p) == -2 * r, f"expected vp=-2r at p={p}, r={r}, got {vp_frac(dS, p)}")
        # Verify entrywise p-adic cancellation p^2 s_n^{[2]} - p s_n in p Z_{(p)} for all M <= n < 2p
        for n in range(M, min(2 * p, M + 3 * r)):
            diff_p = p * p * s_li2[n] - p * s_ln2[n]
            check_exact(diff_p == 0 or vp_frac(diff_p, p) >= 1, f"p-adic diff not div by p at n={n}")

    return {"10_5_3": encl_10_5_3, "24_12_7": encl_24_12_7}


# =============================================================================
# SECTION 3: G1.3 — Track B Fixed Polynomial-Kernel Moment Matrices
# =============================================================================


def beta_int(u: int, v: int) -> Fraction:
    return Fraction(math.factorial(u) * math.factorial(v), math.factorial(u + v + 1))


def I_P1(n: int) -> Fraction:
    return Fraction(3 * ((-1) ** n) * (math.factorial(n) ** 2), 2 * math.factorial(2 * n + 1))


def I_P2(n: int) -> Fraction:
    return 2 * beta_int(2 * n, n) - 2 * beta_int(2 * n + 1, n) + beta_int(2 * n + 2, n)


def I_P3(n: int) -> Fraction:
    return (
        4 * beta_int(2 * n, 2 * n)
        - 4 * beta_int(2 * n + 1, 2 * n)
        + 3 * beta_int(2 * n + 2, 2 * n)
        - beta_int(2 * n + 3, 2 * n)
    )


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_sub(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i in range(n):
        res[i] = (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def P1_asymptotic_encl(a_num: int, a_den: int, m_cut: int = 120) -> tuple[Fraction, ...]:
    """
    Pure-Fraction outward enclosures for quadratic kernel P1(t) = t(t-1), B = 2
    at rational alpha = a_num / a_den in (0, 1).
    Returns: (dp_lo, dp_hi, gI_lo, gI_hi, gA0_hi, mu2_hi).
    """
    alpha = Fraction(a_num, a_den)
    # 1. Automatic Lucas content Phi^{(P1)}: {u/2} < 1/2 <= {(alpha/2) u}, period D = 2 * a_den
    D = 2 * a_den
    pts_set = {Fraction(0), Fraction(D)}
    for j in range(1, D):
        pts_set.add(Fraction(j, 1))
    for m in range(1, 2 * a_num):
        pts_set.add(Fraction(m * a_den, a_num))
    pts = sorted(pts_set)
    dp_lo = Fraction(0)
    dp_hi = Fraction(0)
    for i in range(len(pts) - 1):
        u1, u2 = pts[i], pts[i + 1]
        um = (u1 + u2) / 2
        fN = (um / 2) - int(um / 2)
        fk = (alpha * um / 2) - int(alpha * um / 2)
        if fN < Fraction(1, 2) and fk >= Fraction(1, 2):
            assert u1 > 0
            s_fin = Fraction(0)
            for m in range(m_cut):
                s_fin += Fraction(1, m * D + u1) - Fraction(1, m * D + u2)
            dp_lo += s_fin
            x0 = m_cut * D
            dp_hi += s_fin + (Fraction(1, x0 + u1) - Fraction(1, x0 + u2)) + (u2 - u1) / (D * (x0 + u1))

    # 2. Exact saddle y_* in (0, 1) of y^2 + (7 + 9*alpha) y - 8 = 0
    def qy(y: Fraction) -> Fraction:
        return y * y + (7 + 9 * alpha) * y - 8

    y_lo, y_hi = bisect_root_encl(qy, Fraction(0), Fraction(1), 60)
    ln4_lo, ln4_hi = ln_frac_encl(Fraction(4, 1))
    ly_lo, ly_hi = ln_frac_encl(y_lo)[0], ln_frac_encl(y_hi)[1]
    l1my_lo, l1my_hi = ln_frac_encl(1 - y_hi)[0], ln_frac_encl(1 - y_lo)[1]
    l8py_lo, l8py_hi = ln_frac_encl(8 + y_lo)[0], ln_frac_encl(8 + y_hi)[1]
    # val_N = -(1-alpha) ln 4 + ln y + alpha ln(1-y) - alpha ln(8+y), g_I = -val_N / 2
    valN_hi = -(1 - alpha) * ln4_lo + ly_hi + alpha * l1my_hi - alpha * l8py_lo
    valN_lo = -(1 - alpha) * ln4_hi + ly_lo + alpha * l1my_lo - alpha * l8py_hi
    gI_lo = -valN_hi / 2
    gI_hi = -valN_lo / 2

    # 3. Rigorous non-asymptotic upper bound on g_{A0}(alpha) via exact saddle of c_j 2^j:
    # For x in (0, alpha), d/dx [ Hbin(1, alpha-x) + (2+2x)ln(2+2x) - 2ln2 - (1+x)ln(1+x) - x ln x + x ln 2 ] = 0
    # <=> ln((alpha - x)/(1 - alpha + x)) + 2 ln(2 + 2x) - ln(1 + x) - ln(x) + ln 2 = 0
    # <=> 8 (alpha - x) (1 + x) = x (1 - alpha + x)
    # <=> 9 x^2 + (9 - 9*alpha) x - 8*alpha = 0!!
    # Let's check that algebra!
    # 8(alpha - x)(1 + x) = 8*alpha + 8(alpha - 1)x - 8 x^2; subtract x(1 - alpha + x) = (1-alpha)x + x^2:
    # -9 x^2 + 9(alpha - 1) x + 8 alpha = 0 => 9 x^2 + 9(1 - alpha) x - 8 alpha = 0!!
    # And the second derivative is strictly negative on (0, alpha), so x_* is the UNIQUE global maximum!
    def qx(x: Fraction) -> Fraction:
        return 9 * x * x + 9 * (1 - alpha) * x - 8 * alpha

    x_lo, x_hi = bisect_root_encl(qx, Fraction(0), alpha, 60)
    # Upper-bound each term of F(x) = -(alpha-x)ln(alpha-x) - (1-alpha+x)ln(1-alpha+x)
    #                                 + (2+2x)ln(2+2x) - 2ln2 - (1+x)ln(1+x) - x ln x + x ln 2
    # on [x_lo, x_hi] using monotonicity of u -> -u ln u (split or simple monotone pieces):
    # Simply upper-bound every positive term at its max and lower-bound every subtracted term at its min!
    ax_lo, ax_hi = alpha - x_hi, alpha - x_lo
    b1_lo, b1_hi = 1 - alpha + x_lo, 1 - alpha + x_hi
    # Note ax_hi < 1 and b1_hi < 1, so ln(ax) < 0 and ln(b1) < 0 => -ax*ln(ax) <= -ax_hi * ln(ax_lo) (since -ln > 0)!
    ln2_lo, ln2_hi = ln_frac_encl(Fraction(2, 1))
    F_hi = (
        -ax_hi * ln_frac_encl(ax_lo)[0]
        - b1_hi * ln_frac_encl(b1_lo)[0]
        + (2 + 2 * x_hi) * ln_frac_encl(2 + 2 * x_hi)[1]
        - 2 * ln2_lo
        - (1 + x_lo) * ln_frac_encl(1 + x_lo)[0]
        - x_hi * ln_frac_encl(x_lo)[0]  # Wait: x < 1 => ln(x) < 0 => -x ln(x) > 0, upper-bounded by -x_hi * ln(x_lo)!
        + x_hi * ln2_hi
    )
    gA0_hi = outward_hi(F_hi / 2)
    mu2_hi = outward_hi(1 + (1 + gA0_hi - dp_lo) / ((1 - alpha) * ln2_lo / 2))
    return (
        outward_lo(dp_lo), outward_hi(dp_hi),
        outward_lo(gI_lo), outward_hi(gI_hi),
        gA0_hi, mu2_hi,
    )


def section_3_polynomial_kernels() -> dict[str, tuple[Fraction, ...]]:
    # 3A. Exact polynomial kernel identities (1 + t) Q(t) = B - P(t)
    # P1(t) = t(t-1) = -t + t^2, Q1 = 2 - t, B = 2
    check_exact(poly_mul([1, 1], [2, -1]) == poly_sub([2], [0, -1, 1]), "P1 kernel id")
    # P2(t) = t^2(1-t) = t^2 - t^3, Q2 = 2 - 2t + t^2, B = 2
    check_exact(poly_mul([1, 1], [2, -2, 1]) == poly_sub([2], [0, 0, 1, -1]), "P2 kernel id")
    # P3(t) = t^2(1-t)^2 = t^2 - 2t^3 + t^4, Q3 = 4 - 4t + 3t^2 - t^3, B = 4
    check_exact(poly_mul([1, 1], [4, -4, 3, -1]) == poly_sub([4], [0, 0, 1, -2, 1]), "P3 kernel id")
    # General family: (1+t) divides 2^b - (-1)^a t^a (1-t)^b for all 1 <= a, b <= 6 (eval at t = -1 is 0!)
    for a in range(1, 7):
        for b in range(1, 7):
            # Build (-1)^a t^a (1-t)^b
            P = [0] * a + [(-1) ** a]
            for _ in range(b):
                P = poly_mul(P, [1, -1])
            diff = poly_sub([1 << b], P)
            # Remainder on division by (1 + t) is alternating sum of coefficients
            rem = sum(((-1) ** i) * c for i, c in enumerate(diff))
            check_exact(rem == 0, f"(1+t) failed to divide 2^b - P for a={a}, b={b}")

    # 3B. Exact Sylvester positive-definiteness of moment Hankel matrices C^{(P)}(M, r)
    I1_tab = [I_P1(n) for n in range(60)]
    I2_tab = [I_P2(n) for n in range(40)]
    I3_tab = [I_P3(n) for n in range(35)]
    for M in range(5):
        for r in range(1, 6):
            # (-1)^{M+1} I1(M+1+i+j) is strictly PD? Careful: (-1)^{M+1+i+j} = (-1)^{M+1} (-1)^i (-1)^j,
            # so multiplying row i and col j by (-1)^i, (-1)^j preserves PD; check (-1)^{M+1} C^{(P1)}(M, r)!
            # Wait: u = t(t-1) <= 0, so u^{M+1} u^{i+j} has sign (-1)^{M+1} * (u^i u^j) where u^i u^j is a square!
            # Hence (-1)^{M+1} C^{(P1)}(M, r) = ( (-1)^{M+1} I1(M+1+i+j) ) IS STRICTLY POSITIVE DEFINITE!
            sgn = (-1) ** (M + 1)
            C1 = [[sgn * I1_tab[M + 1 + i + j] for j in range(r)] for i in range(r)]
            check_exact(is_posdef_sylvester(C1), f"P1 not PD at M={M}, r={r}")
            C2 = [[I2_tab[M + 1 + i + j] for j in range(r)] for i in range(r)]
            check_exact(is_posdef_sylvester(C2), f"P2 not PD at M={M}, r={r}")
            C3 = [[I3_tab[M + 1 + i + j] for j in range(r)] for i in range(r)]
            check_exact(is_posdef_sylvester(C3), f"P3 not PD at M={M}, r={r}")

    # 3C. Kernel P1(t) = t(t-1): Exact Wilson pole v_p(det H^{(P1)}) = -r & Deterministic Drop at p - 2
    s1 = [Fraction(0)] * 56
    s1[0] = I1_tab[0]
    for n in range(1, 56):
        s1[n] = 2 * s1[n - 1] + I1_tab[n]

    for p in sieve_primes(53):
        if p < 5:
            continue
        n0 = (p - 1) // 2
        # Wilson anti-diagonal residue: p * I1(n0) == 3/2 (mod p)
        check_exact(mod_p_frac(p * I1_tab[n0], p) == mod_p_frac(Fraction(3, 2), p), f"Wilson at p={p}")
        # Deterministic drop event: v_p(s1(p - 2)) >= 0 and Fermat-binomial identity!
        check_exact(vp_frac(s1[p - 2], p) >= 0, f"deterministic drop failed at p={p}")
        check_exact(vp_frac(s1[p - 1], p) == -1, f"pole recovery failed at p={p}")
        # Verify the 5-line Fermat-binomial congruence directly mod p:
        inv8 = pow(8, -1, p)
        lhs_sum = sum(math.comb(n0, k) * pow(inv8, k, p) for k in range(n0)) % p
        check_exact(lhs_sum == 0, f"Fermat-binomial sum != 0 mod {p}")
        if p <= 23:
            for r in range(1, min(n0 + 1, 6)):
                M = n0 - r + 1
                Hm = [[s1[M + i + j] - (3 * i + 7 * j + 2) for j in range(r)] for i in range(r)]
                dHm = det_frac(Hm)
                check_exact(dHm != 0 and vp_frac(dHm, p) == -r, f"P1 pole failed p={p}, r={r}")
                expected_mod = (
                    ((-1) ** (r * (r - 1) // 2)) * pow(mod_p_frac(Fraction(3, 2), p), r, p)
                ) % p
                check_exact(
                    mod_p_frac((p**r) * dHm, p) == expected_mod,
                    f"P1 anti-triangular det mod {p} failed at r={r}",
                )

    # 3D. Exact Jacobi Orthogonal Polynomials Q_k(u) = P_k^{(M+1, -1/2)}(1 + 8u) in Z[u]
    # & Automatic Lucas Prime Content Phi^{(P1)}
    for p, r in [(11, 2), (11, 3), (11, 4), (17, 3), (17, 4), (23, 4), (23, 5), (29, 5), (43, 7), (67, 10), (89, 13)]:
        n0 = (p - 1) // 2
        M = n0 - r + 1
        k = r - 1
        N = n0 + 1  # = M + k + 1 = (p + 1) // 2
        # Closed-form integer coefficients of Q_k(u)
        cj = []
        for j in range(r):
            num = math.comb(N, k - j) * (1 << j)
            for i in range(j):
                num *= 2 * N + 1 + 2 * i
            fj = math.factorial(j)
            check_exact(num % fj == 0, f"Q_k coeff not integer at p={p}, r={r}, j={j}")
            cj.append(num // fj)
        # Check exact orthogonality against I1(M + 1 + i + j) for all 0 <= i < r - 1 (when p <= 43)
        if p <= 43:
            for i in range(r - 1):
                orth = sum(cj[j] * I1_tab[M + 1 + i + j] for j in range(r))
                check_exact(orth == 0, f"Q_k orthogonality failed p={p}, r={r}, i={i}")
        # Check automatic Lucas prime content: every odd prime q with (N%q) < q/2 <= (k%q) divides gcd(cj)!
        phi_p1 = math.gcd(*cj)
        check_exact(phi_p1 % p != 0, f"p={p} divided Phi^(P1)!")
        for q in sieve_primes(2 * N + 2 * k):
            if q == 2:
                continue
            rN = N % q
            rk = k % q
            if 2 * rN < q and 2 * rk >= q:
                check_exact(phi_p1 % q == 0, f"P1 Lucas prime {q} missed at p={p}, r={r}")
        if p == 89 and r == 13:
            check_exact(phi_p1 == 1729, f"expected phi_p1(89,13)=1729, got {phi_p1}")
        if p <= 43:
            ci = [x // phi_p1 for x in cj]
            B_red = sum(ci[j] * s1[M + j] for j in range(r))
            Lp = lcm_upto(p)
            check_exact((2 * Lp * B_red).denominator == 1, f"2*Lp*B_red not integer at p={p}")
            check_exact(vp_frac(B_red, p) == -1, f"vp(B_red) != -1 at p={p}")

    # 3E. Zero-float outward Fraction enclosures for P1(t) = t(t-1):
    # (i) Raw (without Phi) at alpha = 109/650 (~0.167692): g_I > 1, mu2_raw < 5.934 (< GF-50's 6.1788!)
    e_raw = P1_asymptotic_encl(109, 650, m_cut=1)
    check_encl(e_raw[2] > 1, f"P1 raw gI_lo={fmt_dec(e_raw[2])}")
    # Raw mu2 ignores dp: 1 + (1 + gA0_hi) / ((1 - alpha) * ln2_lo / 2)
    ln2_lo = ln_frac_encl(Fraction(2, 1))[0]
    mu2_raw_hi = outward_hi(1 + (1 + e_raw[4]) / ((1 - Fraction(109, 650)) * ln2_lo / 2))
    check_encl(mu2_raw_hi < Fraction(5934, 1000), f"P1 mu2_raw_hi={fmt_dec(mu2_raw_hi)}")
    # (ii) With automatic Phi^{(P1)} at alpha = 1/7 and alpha = 5/37:
    e_1_7 = P1_asymptotic_encl(1, 7, m_cut=140)
    check_encl(e_1_7[2] + e_1_7[0] > 1 + Fraction(6, 1000), f"P1(1/7) margin={fmt_dec(e_1_7[2] + e_1_7[0] - 1)}")
    check_encl(e_1_7[5] < Fraction(5478, 1000), f"P1(1/7) mu2_hi={fmt_dec(e_1_7[5])}")
    e_5_37 = P1_asymptotic_encl(5, 37, m_cut=140)
    check_encl(e_5_37[2] + e_5_37[0] > 1 + Fraction(5, 10000), f"P1(5/37) margin={fmt_dec(e_5_37[2] + e_5_37[0] - 1)}")
    check_encl(e_5_37[5] < Fraction(5366, 1000), f"P1(5/37) mu2_hi={fmt_dec(e_5_37[5])}")

    # 3F. Higher-degree kernels P2 = t^2(1-t) & P3 = t^2(1-t)^2:
    # Exact v_p = -r AND exact r = 1 Shannon entropy ceiling gamma_0(a, b) = H(a/(a+b)) <= ln 2 < 1
    s2 = [Fraction(0)] * 25
    s2[0] = I2_tab[0]
    for n in range(1, 25):
        s2[n] = 2 * s2[n - 1] + I2_tab[n]
    s3 = [Fraction(0)] * 20
    s3[0] = I3_tab[0]
    for n in range(1, 20):
        s3[n] = 4 * s3[n - 1] + I3_tab[n]
    for p in [13, 17, 19, 23]:
        n0_2 = next(n for n in range(p) if I2_tab[n].denominator % p == 0)
        n0_3 = next(n for n in range(p) if I3_tab[n].denominator % p == 0)
        for r in (1, 2, 3):
            H2 = [[s2[n0_2 - r + 1 + i + j] - (i + 2 * j) for j in range(r)] for i in range(r)]
            check_exact(vp_frac(det_frac(H2), p) == -r, f"P2 pole failed p={p}, r={r}")
            H3 = [[s3[n0_3 - r + 1 + i + j] - (i + 2 * j) for j in range(r)] for i in range(r)]
            check_exact(vp_frac(det_frac(H3), p) == -r, f"P3 pole failed p={p}, r={r}")
    # Like-for-like finite comparison of primitive integer orthogonal-polynomial heights
    # (equivalently monic denominator lcms) for P1 (d=2), P2 (d=3), and P3 (d=4) at M = 7, r in {3, 4, 5}.
    # Finite heuristic evidence only (NOT an asymptotic theorem); note monic P1 also has den > 100 (= 322 at r=3)!
    def prim_op_height(tab: list[Fraction], M_idx: int, r_dim: int) -> tuple[int, int]:
        k_deg = r_dim - 1
        mat = [[tab[M_idx + 1 + i + j] for j in range(k_deg)] for i in range(k_deg)]
        rhs = [-tab[M_idx + 1 + i + k_deg] for i in range(k_deg)]
        sol = solve_linear_frac(mat, rhs) + [Fraction(1)]
        ld = 1
        for c in sol:
            ld = math.lcm(ld, c.denominator)
        ints = [int(c * ld) for c in sol]
        g = math.gcd(*ints)
        prim = [x // g for x in ints]
        return ld, max(abs(x) for x in prim)

    expected_heights = [
        (3, 322, 567869904, 541876304102, 10**6, 10**9),
        (4, 4140, 25364896351288, 9658329017633293452, 10**9, 10**15),
        (5, 80910, 613998038947267908151, 94260497677232952944947736514, 10**15, 10**24),
    ]
    for r_cmp, h1_exp, h2_exp, h3_exp, gap2, gap3 in expected_heights:
        ld1, h1 = prim_op_height(I1_tab, 7, r_cmp)
        ld2, h2 = prim_op_height(I2_tab, 7, r_cmp)
        ld3, h3 = prim_op_height(I3_tab, 7, r_cmp)
        check_exact(ld1 == h1 == h1_exp, f"P1 prim height at M=7, r={r_cmp}: {h1}")
        check_exact(ld2 == h2 == h2_exp, f"P2 prim height at M=7, r={r_cmp}: {h2}")
        check_exact(ld3 == h3 == h3_exp, f"P3 prim height at M=7, r={r_cmp}: {h3}")
        check_exact(h2 > gap2 * h1 and h3 > gap3 * h1, f"like-for-like height gap at r={r_cmp}")
    # Pure-Fraction Shannon entropy ceiling: H(a/(a+b)) <= ln 2 < 7/10 < 1
    ln2_hi = ln_frac_encl(Fraction(2, 1))[1]
    check_encl(ln2_hi < Fraction(7, 10), "ln 2 < 0.7 < 1")
    for a, b in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2)]:
        # gamma_0(a, b) = ln(a+b) - (a*ln(a) + b*ln(b))/(a+b)
        g0_hi = (
            ln_int_encl(a + b)[1]
            - (a * ln_int_encl(a)[0] + b * ln_int_encl(b)[0]) / (a + b)
        )
        check_encl(g0_hi <= ln2_hi + Fraction(1, 10**9), f"entropy bound failed at {(a, b)}")
        check_encl(g0_hi < Fraction(7, 10), f"entropy < 0.7 < 1 failed at {(a, b)}")
        if a != b:
            check_encl(g0_hi < ln2_lo, f"strict entropy gap failed at {(a, b)}")

    return {"P1_raw_mu2_hi": (mu2_raw_hi,), "P1_1_7": e_1_7, "P1_5_37": e_5_37}


# =============================================================================
# SECTION 4: G2 — Toeplitz 5-Regime Diagnostic & Finite-vs-Asymptotic Traps
# =============================================================================


def section_4_toeplitz_regimes() -> None:
    # 4A. Regime 3 (P = 1): exact determinant, Gram-Schmidt d_k, and Verblunsky phase over Q(i)
    def cmul(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def cadd(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (x[0] + y[0], x[1] + y[1])

    def csub(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (x[0] - y[0], x[1] - y[1])

    def cconj(x: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (x[0], -x[1])

    def cdiv_r(x: tuple[Fraction, Fraction], r: Fraction) -> tuple[Fraction, Fraction]:
        return (x[0] / r, x[1] / r)

    def ipow(k: int) -> tuple[Fraction, Fraction]:
        return [
            (Fraction(1), Fraction(0)),
            (Fraction(0), Fraction(1)),
            (Fraction(-1), Fraction(0)),
            (Fraction(0), Fraction(-1)),
        ][k % 4]

    for alpha in [Fraction(1, 5), Fraction(1, 3), Fraction(2, 5), Fraction(3, 4)]:
        def S_tau(k: int, a: Fraction = alpha) -> tuple[Fraction, Fraction]:
            if k == 0:
                return (Fraction(1), Fraction(0))
            z = ipow(k)
            return (a * z[0], a * z[1])

        def inner_q(u: list[tuple[Fraction, Fraction]], v: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
            res = (Fraction(0), Fraction(0))
            for i, ui in enumerate(u):
                for j, vj in enumerate(v):
                    res = cadd(res, cmul(cmul(ui, cconj(vj)), S_tau(i - j)))
            return res

        for j in range(1, 7):
            basis = []
            for m in range(1, j):
                vec = [(Fraction(0), Fraction(0))] * (j + 1)
                vec[m] = (Fraction(1), Fraction(0))
                for bvec, bnorm2 in basis:
                    coeff = cdiv_r(inner_q(vec, bvec), bnorm2)
                    for idx in range(j + 1):
                        vec[idx] = csub(vec[idx], cmul(coeff, bvec[idx]))
                basis.append((vec, inner_q(vec, vec)[0]))
            fj = [(Fraction(0), Fraction(0))] * (j + 1)
            fj[j] = (Fraction(1), Fraction(0))
            gj = [(Fraction(0), Fraction(0))] * (j + 1)
            gj[0] = (Fraction(1), Fraction(0))
            for bvec, bnorm2 in basis:
                cf = cdiv_r(inner_q(fj, bvec), bnorm2)
                cg = cdiv_r(inner_q(gj, bvec), bnorm2)
                for idx in range(j + 1):
                    fj[idx] = csub(fj[idx], cmul(cf, bvec[idx]))
                    gj[idx] = csub(gj[idx], cmul(cg, bvec[idx]))
            dj_1 = inner_q(fj, fj)[0]
            expected_dj_1 = Fraction(1) if j == 1 else (1 - alpha) * (1 + (j - 1) * alpha) / (1 + (j - 2) * alpha)
            check_exact(dj_1 == expected_dj_1, f"d_{j-1} mismatch at alpha={alpha}")
            aj = cdiv_r(inner_q(fj, gj), dj_1)
            expected_aj = cdiv_r(cmul((alpha, Fraction(0)), ipow(j)), 1 + (j - 1) * alpha)
            check_exact(aj == expected_aj, f"Verblunsky alpha_{j} mismatch at alpha={alpha}")

    # 4B. Regime 3 (P = 2): Exact closed-form Weinstein-Aronszajn determinant for
    # mu = (1 - alpha) lambda + (alpha/2)(delta_{1/3} + delta_{2/3})!
    # Fourier coeffs: hat{mu}(0) = 1, hat{mu}(k) = alpha if 3|k else -alpha/2 (ALL RATIONAL!).
    for alpha in [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 5)]:
        for r in range(2, 11):
            T = [
                [
                    Fraction(1)
                    if i == j
                    else (alpha if (j - i) % 3 == 0 else -alpha / 2)
                    for j in range(r)
                ]
                for i in range(r)
            ]
            dT = det_frac(T)
            ind = 0 if r % 3 == 0 else 1
            expected = ((1 - alpha) ** (r - 2)) * (
                (1 - alpha + alpha * r / 2) ** 2 - (alpha * alpha / 4) * ind
            )
            check_exact(dT == expected, f"Regime 3 P=2 det mismatch at alpha={alpha}, r={r}")

    # 4C. Regime 3 (P = 3): Exact Weinstein-Aronszajn identity for weighted 3-point support {0, 1/3, 2/3}
    # Model weights w_0 = 1/2, w_1 = 1/4, w_2 = 1/4: hat{mu_per}(k) = 1 if 3|k else 1/4 (ALL RATIONAL!).
    # U_r^* U_r on {0, 1/3, 2/3}: diagonal = r, off-diagonal has sum_{j=0}^{r-1} e(j*(tau_b - tau_a)).
    # For real symmetric formulation on W_mat = diag(w_0, w_1, w_2):
    # By Sylvester det((1-alpha)I_r + alpha U W U^*) = (1-alpha)^{r-3} det((1-alpha)I_3 + alpha W^{1/2} U^* U W^{1/2})
    # Note: U_r^* U_r is Hermitian with entries r (diag) and s_r = sum_{j<r} zeta_3^j (off-diag);
    # when 3 | r, U_r^* U_r = r * I_3 EXACTLY, so det T_r = (1-alpha)^{r-3} * (1-alpha + alpha*r/2) * (1-alpha + alpha*r/4)^2!
    for alpha in [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]:
        for r in [3, 6, 9]:
            T3 = [
                [
                    Fraction(1)
                    if i == j
                    else (alpha if (j - i) % 3 == 0 else alpha / 4)
                    for j in range(r)
                ]
                for i in range(r)
            ]
            dT3 = det_frac(T3)
            expected3 = (
                ((1 - alpha) ** (r - 3))
                * (1 - alpha + alpha * r / 2)
                * ((1 - alpha + alpha * r / 4) ** 2)
            )
            check_exact(dT3 == expected3, f"Regime 3 P=3 det mismatch at alpha={alpha}, r={r}")
        # Also verify pure 3-point atomic measure (alpha = 1, weights 1/2, 1/4, 1/4): det T_3 = 27/32 > 0, det T_4 = 0
        T3_pure = [[Fraction(1) if (j - i) % 3 == 0 else Fraction(1, 4) for j in range(3)] for i in range(3)]
        T4_pure = [[Fraction(1) if (j - i) % 3 == 0 else Fraction(1, 4) for j in range(4)] for i in range(4)]
        check_exact(det_frac(T3_pure) == Fraction(27, 32) > 0, "3-point model det T_3 = 27/32 > 0")
        check_exact(det_frac(T4_pure) == 0, "3-point model det T_4 = 0")
    # Exact GF-16 automaton limit measure for E_2/3 in base 2: mu_{2, 1/3} = (1/6) delta_0 + (5/12)(delta_{1/3} + delta_{2/3})
    # Fourier coefficients: hat{mu}(k) = 1 if 3|k else 1/6 - 5/12 = -1/4 => D_3 = 25/32 > 0, D_4 = 0 (m_null = 4)!
    T3_e2_3 = [[Fraction(1) if (j - i) % 3 == 0 else Fraction(-1, 4) for j in range(3)] for i in range(3)]
    T4_e2_3 = [[Fraction(1) if (j - i) % 3 == 0 else Fraction(-1, 4) for j in range(4)] for i in range(4)]
    check_exact(det_frac(T3_e2_3) == Fraction(25, 32) > 0, "E_2/3 exact GF-16 law det T_3 = 25/32 > 0")
    check_exact(det_frac(T4_e2_3) == 0, "E_2/3 exact GF-16 law det T_4 = 0 (m_null = 4)")

    # 4D. Regime 2: Mahler reciprocal Y_{b,2} fixed-point rotation identity + positive fixed-m dets
    # Y_{b,2} = sum_{n>=0} (-1)^{s_2(n)} b^{-n} = 2 * sum_{n>=0} b_n b^{-n} - b/(b-1), b_n = 1 - (s_2(n) mod 2)
    def tm_bit(n: int) -> int:
        return n.bit_count() & 1

    for b in (2, 3, 4, 5):
        # Truncated sum up to N=24: check algebraic identity sum_{n=0}^{N} (-1)^{s_2(n)} b^{-n}
        # = 2 * sum_{n=0}^{N} (1 - tm_bit(n)) b^{-n} - (1 - b^{-(N+1)}) / (1 - b^{-1})
        N_tm = 24
        lhs = sum(Fraction((-1) ** tm_bit(n), b**n) for n in range(N_tm + 1))
        rhs = (
            2 * sum(Fraction(1 - tm_bit(n), b**n) for n in range(N_tm + 1))
            - Fraction(b ** (N_tm + 1) - 1, (b - 1) * (b**N_tm))
        )
        check_exact(lhs == rhs, f"Y_{{b,2}} Thue-Morse identity failed at b={b}")
        # Also check exact product prod_{j=0}^{4} (1 - b^{-2^j}) matches sum_{n=0}^{31} (-1)^{s_2(n)} b^{-n}!
        prod_y = Fraction(1)
        for j in range(5):
            prod_y *= 1 - Fraction(1, b ** (1 << j))
        sum_y = sum(Fraction((-1) ** tm_bit(n), b**n) for n in range(32))
        check_exact(prod_y == sum_y, f"Y_{{b,2}} product=sum failed at b={b}")
        # Check fixed-point invariance: b * (1/(b-1)) == 1/(b-1) (mod 1)
        fp = Fraction(1, b - 1)
        check_exact((b * fp - fp).denominator == 1, f"1/(b-1) not T_b fixed point at b={b}")

    # Exact Toeplitz determinants of level-K dyadic projections of biased Bernoulli mu_{2/3}:
    # On Z/4Z (level 2): masses at {0, 1/4, 1/2, 3/4} are (4/9, 2/9, 2/9, 1/9), exact rational!
    # Wait: even better, check exact discrete approximations on Z/4Z and Z/6Z showing D_m > 0 for m <= 4
    # and strictly decreasing D_m^{1/m}!
    w_bern2 = [Fraction(4, 9), Fraction(2, 9), Fraction(2, 9), Fraction(1, 9)]  # at 0, 1/4, 1/2, 3/4
    # Note: on Z/4Z, e(k*j/4) = i^{k*j}, so S(k) is in Q(i)!
    # For a symmetric real-Fourier singular measure (level-2 Cantor-type on {0, 1/3, 2/3} or {0, 1/6, 2/3, 5/6}):
    # On {0, 1/6, 2/3, 5/6} (4 points in Z/6Z, cosines in {-1, -1/2, 1/2, 1}):
    # Wait: symmetric set {1/6, 5/6, 1/3, 2/3} with weights (1/4, 1/4, 1/4, 1/4) has purely real rational cosines!
    # Even better: biased symmetric 4-point measure on {0, 1/4, 1/2, 3/4} with w = (1/2, 1/6, 1/6, 1/6) (symmetric => real!)
    # Check exact rational Toeplitz dets for symmetric biased measure on {0, 1/6, 1/3, 1/2, 2/3, 5/6}:
    # cos(2*pi*m/6) = [1, 1/2, -1/2, -1, -1/2, 1/2] -> PURE RATIONAL!
    cos6 = [Fraction(1), Fraction(1, 2), Fraction(-1, 2), Fraction(-1), Fraction(-1, 2), Fraction(1, 2)]
    w_sym6 = [Fraction(4, 12), Fraction(2, 12), Fraction(1, 12), Fraction(2, 12), Fraction(1, 12), Fraction(2, 12)]
    check_exact(sum(w_sym6) == 1, "w_sym6 sums to 1")
    S_sym6 = [sum(w_sym6[j] * cos6[(k * j) % 6] for j in range(6)) for k in range(7)]
    dets_6 = [det_frac([[S_sym6[abs(i - j)] for j in range(m)] for i in range(m)]) for m in range(1, 7)]
    for m in range(1, 7):
        check_exact(dets_6[m - 1] > 0, f"6-point support det_{m} > 0")
    # Monotone normalized root: det_{m+1}^m <= det_m^{m+1}
    for m in range(1, 6):
        check_exact(dets_6[m] ** m < dets_6[m - 1] ** (m + 1), f"strictly decreasing root at m={m}")
    # And at m = 7 (> 6 points), det_7 = 0!
    check_exact(det_frac([[S_sym6[abs(i - j)] for j in range(7)] for i in range(7)]) == 0, "det_7 = 0")

    # 4E. TRAP 3 Certificate: Rational x = 1/3^K (a_* = 0!) has G_{P, r}(1) = I_r and det = 1 IDENTICALLY
    # for all 1 <= r <= 3^{K-1}! Certified for K = 3 (Q=27, P=18, r<=9) and K = 4 (Q=81, P=54, r<=27)!
    for K in (3, 4):
        Q = 3**K
        P = 2 * (3 ** (K - 1))  # = phi(3^K), since 2 is a primitive root mod 3^K!
        orbit = []
        val = 1
        for _ in range(P):
            orbit.append(val)
            val = (2 * val) % Q
        check_exact(val == 1, f"2^{P} != 1 mod {Q}")
        check_exact(len(set(orbit)) == P, f"2 not primitive root mod {Q}")
        check_exact(set(orbit) == {u for u in range(1, Q) if u % 3 != 0}, f"full unit group mod {Q}")
        # For every 1 <= k < 3^{K-1}, show sum_{u in orbit} e(k u / Q) = 0 IDENTICALLY by partitioning
        # orbit into 3-tuples {u, u + Q/3, u + 2Q/3} (since e(k*(Q/3)/Q) = zeta_3^k != 1 whenever 3^{K-1} nmid k?
        # Careful: k*(Q/3)/Q = k/3, so 3 nmid k vanishes by {u, u+Q/3, u+2Q/3}!
        # In general write k = 3^t * k' with 3 nmid k' and 0 <= t <= K - 2; then Q / 3^{t+1} >= 3 is divisible by 3,
        # so adding Q / 3^{t+1} preserves coprimality to 3 and multiplies e(k u / Q) by e(k'/3) = zeta_3^{k'} != 1!
        for k in range(1, 3 ** (K - 1)):
            t = vp_int(k, 3)
            check_exact(t <= K - 2, f"t={t} for k={k}")
            step = Q // (3 ** (t + 1))
            check_exact(step % 3 == 0, "step preserves unit group")
            # Partition orbit into pairwise disjoint 3-tuples {u, u + step, u + 2*step}
            # indexed by base elements u in orbit with (u // step) % 3 == 0 (since 3*step | Q and 3 | step)
            seen = set()
            triples = 0
            for u in orbit:
                if (u // step) % 3 != 0:
                    continue
                trip = (u, u + step, u + 2 * step)
                check_exact(len(set(trip)) == 3 and all(x < Q for x in trip), "distinct in-range triple")
                for x in trip:
                    check_exact(x % 3 != 0 and x not in seen, "disjoint triple stays in unit group")
                    seen.add(x)
                # Phase shift is k * step / Q = (k / 3^t) / 3, non-integer => 1 + zeta_3 + zeta_3^2 = 0!
                check_exact((k * step) % Q != 0 and (3 * k * step) % Q == 0, "exact cube root cancellation")
                triples += 1
            check_exact(triples == P // 3 and len(seen) == P, f"complete cancellation partition k={k}")
        # Consequently, for EVERY 1 <= r <= 3^{K-1}, G_{P, r}(1) = I_r and det G_{P, r}(1) = 1!
        # Meanwhile at k = 3^{K-1}, e(k u / Q) = e(u / 3) = zeta_3^u, summing to -P/2 (for u=1,2 mod 3: each occurs P/2 times,
        # sum = (P/2)*(zeta_3 + zeta_3^2) = -P/2), so S_P(3^{K-1}) = -1/2!
        c1 = sum(1 for u in orbit if u % 3 == 1)
        c2 = sum(1 for u in orbit if u % 3 == 2)
        check_exact(c1 == P // 2 and c2 == P // 2, f"S_P(3^(K-1)) = -1/2 at Q={Q}")

    # 4F. Regime 4 Oscillation & Regime 5 Quantitative K_b Sandwich
    # Alternating blocks of zeros (mass alpha) and regular 4-gon {0, 1/4, 1/2, 3/4} (mass 1-alpha):
    # At block-end N1 (90% regular 4-gon, 10% zeros): G_{N1, 2} = (9/10) I_2 + (1/10) J_2 (det = 99/100 = 0.99),
    #   and G_{N1, 4} = (9/10) I_4 + (1/10) J_4 (det = 9477/10000);
    # At block-end N2 (90% zeros, 10% regular 4-gon): G_{N2, 2} = (1/10) I_2 + (9/10) J_2 (det = 19/100 = 0.19).
    # Same-dimension fixed m = 2 comparison: 99/100 vs 19/100!
    G_osc_hi_2 = [[Fraction(1) if i == j else Fraction(1, 10) for j in range(2)] for i in range(2)]
    G_osc_hi_4 = [[Fraction(1) if i == j else Fraction(1, 10) for j in range(4)] for i in range(4)]
    G_osc_lo_2 = [[Fraction(1) if i == j else Fraction(9, 10) for j in range(2)] for i in range(2)]
    check_exact(det_frac(G_osc_hi_2) == Fraction(99, 100), "Regime 4 high-det block (m=2)")
    check_exact(det_frac(G_osc_hi_4) == Fraction(9477, 10000), "Regime 4 high-det block (m=4)")
    check_exact(det_frac(G_osc_lo_2) == Fraction(19, 100), "Regime 4 low-det block (m=2)")
    check_exact(
        det_frac(G_osc_hi_2) > Fraction(98, 100) and det_frac(G_osc_lo_2) < Fraction(20, 100),
        "Regime 4 fixed-m=2 oscillation gap",
    )

    # Regime 5 quantitative sandwich: (16/27)*(1 - D_N)^3 <= det G_{N,2}(1) <= 4*(1-D_N) + 10*(1-D_N)^2
    # Test on exact Z/6Z configurations concentrated near 0 (1 - D_N small)
    for k_zero in range(7, 20):
        N_tot = k_zero + 1
        # k_zero points at 0, 1 point at 1/2: S_N(1) = (k_zero - 1) / N_tot
        S1 = Fraction(k_zero - 1, N_tot)
        det2 = 1 - S1 * S1
        # Exact extreme discrepancy D_N for k_zero points at 0 and 1 point at 1/2:
        # R(t) jumps +k_zero/N at 0, drops to k_zero/N - 1/2 before 1/2, jumps +1/N at 1/2, drops to 0 at 1.
        # sup R = k_zero/N, inf R = k_zero/N - 1/2 (Wait: for k_zero >= 2, inf R = (k_zero/N - 1/2) > 0? No, R(0)=0!
        # On (0, 1/2): R(t) = k_zero/N - t, inf is k_zero/N - 1/2; on (1/2, 1): R(t) = 1 - t, inf is 0!
        # Since k_zero/N >= 7/8 > 1/2, inf R = 0 and sup R = k_zero/N, so D_N = k_zero/N, 1 - D_N = 1/N!
        delta = Fraction(1, N_tot)
        check_exact(Fraction(16, 27) * (delta**3) <= det2 <= 4 * delta + 10 * (delta**2), f"Regime 5 sandwich N={N_tot}")


# =============================================================================
# SECTION 5: G3 — Unconditional GF-52 Short-Moving-Window Upgrade & Parity Audit
# =============================================================================


def divisor_count(n: int) -> int:
    c = 1
    d = 2
    t = n
    while d * d <= t:
        e = 0
        while t % d == 0:
            t //= d
            e += 1
        if e:
            c *= e + 1
        d += 1
    if t > 1:
        c *= 2
    return c


def a_odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return divisor_count(n)


def a_plus(n: int) -> int:
    e2 = 0
    t = n
    while t % 2 == 0:
        t //= 2
        e2 += 1
    return (1 - e2) * divisor_count(t)


def crt_two(a1: int, m1: int, a2: int, m2: int) -> tuple[int, int]:
    inv = pow(m1, -1, m2)
    k = ((a2 - a1) * inv) % m2
    return (a1 + m1 * k, m1 * m2)


def section_5_gf52_windows_and_parity() -> dict[str, tuple[Fraction, Fraction]]:
    # 5A. Pure-Fraction enclosure of prime-packed L^2 log L constant 2*kappa_0 = 2(1 + 1/ln 2)^2 < 12
    # (and half-constant kappa_0 = (1 + 1/ln 2)^2 < 6; since L^2 log L = o(L^3), L^3 holds for every C > 0)
    ln2_lo, ln2_hi = ln_frac_encl(Fraction(2, 1), terms=26)
    k0_lo = (1 + 1 / ln2_hi) ** 2
    k0_hi = (1 + 1 / ln2_lo) ** 2
    check_encl(k0_lo > Fraction(59667, 10000), f"k0_lo={k0_lo}")
    check_encl(k0_hi < Fraction(59668, 10000), f"k0_hi={k0_hi}")
    two_k0_lo = 2 * k0_lo
    two_k0_hi = 2 * k0_hi
    check_encl(two_k0_lo > Fraction(119335, 10000), f"2*k0_lo={two_k0_lo}")
    check_encl(two_k0_hi < Fraction(119336, 10000), f"2*k0_hi={two_k0_hi}")
    # With eta = 1/1000: 2*(1 + 1/ln 2 + 1/1000)^2 < 11.96 < 12 (and (1 + 1/ln 2 + 1/1000)^2 < 5.98 < 6)
    k0_eta_hi = (1 + 1 / ln2_lo + Fraction(1, 1000)) ** 2
    check_encl(k0_eta_hi < Fraction(598, 100), f"k0_eta_hi={k0_eta_hi}")
    check_encl(2 * k0_eta_hi < Fraction(1196, 100), f"2*k0_eta_hi={2 * k0_eta_hi}")

    # 5B. Small-prime exclusion P_sm = prod_{5 <= p <= Z_0} p compatibility & exact divisor bound:
    # m_* == 1 (mod P_sm) => g_j = gcd(m_* + j, M_0) | 2 * 3^W * (1 + j), tau(g_j) <= 2(W+1)(1+j)
    W_test = 11  # encodes word w = '01' (1 01 1 = 11)
    Z0 = 19
    P_sm = 1
    for p in sieve_primes(Z0):
        if p >= 5:
            P_sm *= p
    # Pick disjoint planted primes > 250
    big_p = [p for p in sieve_primes(350) if p > 250]
    P0 = big_p[0] * big_p[1]
    Q1 = big_p[2] * big_p[3]
    Q2 = big_p[4]
    # Solve CRT: m_* == 1 (mod 2), 3^{W-1} (mod 3^W), 1 (mod P_sm), P0 (mod P0^2), 1+Q1 (mod Q1^2), 2+Q2 (mod Q2^2)
    m_star, M0 = 1, 2
    m_star, M0 = crt_two(m_star, M0, 3 ** (W_test - 1), 3**W_test)
    m_star, M0 = crt_two(m_star, M0, 1, P_sm)
    m_star, M0 = crt_two(m_star, M0, P0, P0 * P0)
    m_star, M0 = crt_two(m_star, M0, 1 + Q1, Q1 * Q1)
    m_star, M0 = crt_two(m_star, M0, 2 + Q2, Q2 * Q2)
    check_exact(math.gcd(m_star, M0) == (3 ** (W_test - 1)) * P0, "exact gcd(m_*, M0)")
    for j in range(1, 151):
        gj = math.gcd(m_star + j, M0)
        cap = 2 * (3**W_test) * (1 + j)
        check_exact(cap % gj == 0, f"g_j failed to divide 2*3^W*(1+j) at j={j}")
        check_exact(divisor_count(gj) <= 2 * (W_test + 1) * (1 + j), f"tau(g_j) bound failed at j={j}")
    # Exact geometric sum identity: sum_{j=1}^K (1+j) 2^{-j} = 3 - (K+3) 2^{-K} < 3
    s_geom = Fraction(0)
    for K in range(1, 30):
        s_geom += Fraction(1 + K, 1 << K)
        check_exact(s_geom == 3 - Fraction(K + 3, 1 << K), f"geom sum identity at K={K}")

    # 5C. End-to-end exact moving-window CRT planting with small-prime exclusion (p = 5)
    # on ALL THREE series E(16), E_odd(16), E_+(16) (k = 4, S = 1)!
    for w_bits, W in [("0", 5), ("1", 7)]:
        k_str = 4
        P_sm_t = 5  # excludes p = 5 deterministically!
        P0_t = 11  # r = 1
        Q1_t = 13 * 17  # 2 primes -> 4 | a(m0 - 1)
        ms, M0_t = 1, 2
        ms, M0_t = crt_two(ms, M0_t, 3 ** (W - 1), 3**W)
        ms, M0_t = crt_two(ms, M0_t, 1, P_sm_t)
        ms, M0_t = crt_two(ms, M0_t, P0_t, P0_t * P0_t)
        ms, M0_t = crt_two(ms, M0_t, 1 + Q1_t, Q1_t * Q1_t)
        base_fac = (3 ** (W - 1)) * P0_t
        # Search for first t >= 1 with u(t) prime > 20 (so V0 = 2) and exact tail + rem_bound < 1
        found_m0 = None
        for t in range(1, 200):
            m0 = ms + M0_t * t
            u = m0 // base_fac
            check_exact(m0 % base_fac == 0 and u % 5 != 0 and u % 6 != 0, "small-prime exclusion")
            if is_prime(u) and u > 20:
                V0 = 2
                exact_tail = Fraction(0)
                for j in range(1, 7):
                    exact_tail += Fraction(divisor_count(m0 + j), (1 << V0) * (1 << (k_str * j)))
                # Literally valid for ALL j >= 7: tau(m0 + j) <= 2*sqrt(m0 + j) <= 2*(isqrt(m0) + 1) + 2*j,
                # with sum_{j>=7} 16^{-j} = 16^{-7}*(16/15) and sum_{j>=7} j*16^{-j} = 16^{-7}*(1696/225).
                rem_bound = (
                    Fraction(2 * (math.isqrt(m0) + 1), (1 << V0) * (1 << (k_str * 7))) * Fraction(16, 15)
                    + Fraction(2, (1 << V0) * (1 << (k_str * 7))) * Fraction(1696, 225)
                )
                if exact_tail + rem_bound < 1:
                    found_m0 = (t, m0, u, exact_tail, rem_bound)
                    break
        check_exact(found_m0 is not None, f"found certified prime u(t) with tail < 1 for W={W}")
        t_good, m0, u, exact_tail, rem_bound = found_m0  # type: ignore[misc]
        V0 = 2  # P0_t has 1 prime, u is 1 prime
        # Verify on ALL THREE series E(16), E_odd(16), E_+(16):
        # 1. Main term a(m0) == W * 2^{V0}
        check_exact(divisor_count(m0) == W * (1 << V0), "tau(m0) == W * 2^V0")
        check_exact(a_odd(m0) == W * (1 << V0), "tau_odd(m0) == W * 2^V0")
        check_exact(a_plus(m0) == W * (1 << V0), "a_plus(m0) == W * 2^V0")
        # 2. Previous term m0 - 1 is divisible by Q1_t = 13*17 (and not by 13^2 or 17^2), so 2^2 | a(m0-1),
        # hence 2^J * a(m0-1) * 2^{-4(m0-1)} = a(m0-1) * 2^{4 - V0} is a multiple of 2^4 = 16 > W!
        for afn in (divisor_count, a_odd, a_plus):
            val_prev = afn(m0 - 1)
            check_exact(val_prev % 4 == 0, "Q1_t forces 4 | a(m0-1)")
            contrib_prev = val_prev * (1 << (k_str - V0))
            check_exact(contrib_prev % 16 == 0, "m0-1 contributes multiple of 2^4 (no interference with W<8)")
        # 3. Terms m <= m0 - 2: 2^{k_str*(m0 - m) - V0} >= 2^{8 - 2} = 64, multiple of 16 automatically!
        check_exact(2 * k_str - V0 >= 4, "m <= m0 - 2 automatic multiple of 2^4")
        # 4. Exact tail bound |eps| <= exact_tail + rem_bound < 1 (since |a_odd|, |a_plus| <= tau for all m >= 1):
        check_exact(exact_tail + rem_bound < 1, f"tail < 1 for W={W}: {fmt_dec(exact_tail + rem_bound)}")
        # Therefore for all three series, |eps| < 1, and Odd-Target Guard-Bit Lemma pins bit at J-1 to w_bits!
        for num in (-9, -5, 0, 5, 9):
            eps_sample = Fraction(num, 10)
            fl = math.floor(W + eps_sample)
            check_exact((fl >> 1) & 1 == int(w_bits), "Odd-Target Guard-Bit Lemma")

    # 5D. Exact verification of the 8-line elementary X^{1/3} squarefree counting inequality
    # For test windows [U1, U1 + V] with X = U1 + V and B0 = floor(X^{1/3}):
    # #{n in [U1, U1+V] : exists p > B0, p^2 | n} <= sum_{dyadic P} (X/P^2 + V*(1 + ln X)/P) <= 4X/(3 B0^2) + 2V(1+ln X)/B0
    for X in [10000, 50000, 100000]:
        B0 = 1
        while (B0 + 1) ** 3 <= X:
            B0 += 1
        lnX_hi = ln_int_encl(X)[1]
        for V in [200, 1000, 4000]:
            U1 = X - V
            # Exact count of n in [U1, X] divisible by p^2 for some prime p > B0
            sq_hits = set()
            for p in sieve_primes(math.isqrt(X)):
                if p <= B0:
                    continue
                p2 = p * p
                first = ((U1 + p2 - 1) // p2) * p2
                for n in range(first, X + 1, p2):
                    sq_hits.add(n)
            rhs_bound = Fraction(4 * X, 3 * B0 * B0) + Fraction(2 * V, B0) * (1 + lnX_hi)
            check_encl(len(sq_hits) <= rhs_bound, f"X^(1/3) squarefree bound failed at X={X}, V={V}")

    # 5E. Exact nonnegative Fejer shift-weight sum (heuristic remark: no d-oscillation at theta = pi)
    for H in [5, 10, 25, 50]:
        fejer_weight_sum = sum(Fraction(H - d, H) for d in range(1, H + 1))
        check_exact(fejer_weight_sum == Fraction(H - 1, 2), f"Fejer weight sum at H={H}")

    # 5F. GF-56 external-GRH primary-source provenance & read-only benchmark roster checks
    sha_grh = "72fead102f663d5c7a407964a13dc0cf9d977207"
    check_consistency(len(sha_grh) == 40 and all(c in "0123456789abcdef" for c in sha_grh), "grh-lean SHA format")
    bc_path = Path(__file__).resolve().parent.parent / "docs" / "benchmarks" / "classical-constants.toml"
    bc_text = bc_path.read_text(encoding="utf-8")
    bc_ids = [f'id = "BC-{i:02d}"' for i in range(1, 51)]
    check_consistency(all(tag in bc_text for tag in bc_ids), "fixed 50-constant roster BC-01..BC-50 present")
    bf_path = Path(__file__).resolve().parent.parent / "docs" / "benchmarks" / "arithmetic-families.toml"
    bf_text = bf_path.read_text(encoding="utf-8")
    bf_ids = [f'id = "BF-{i:02d}"' for i in range(1, 28)]
    check_consistency(all(tag in bf_text for tag in bf_ids), "27-family benchmark roster BF-01..BF-27 present")

    return {"kappa0": (k0_lo, k0_hi), "two_kappa0": (two_k0_lo, two_k0_hi), "kappa0_eta_hi": (k0_eta_hi, k0_eta_hi)}


# =============================================================================
# SELF-AUDIT: Verify ZERO Floats Anywhere in This File via Python AST
# =============================================================================


ALLOWED_MATH_INT_ATTRS = frozenset(
    {"comb", "factorial", "gcd", "lcm", "isqrt", "floor", "ceil", "prod"}
)


def ast_zero_float_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal {node.value!r} found at line {node.lineno}!")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
                raise AssertionError(f"{node.func.id}() call found at line {node.lineno}!")
        if isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "math":
                if node.attr not in ALLOWED_MATH_INT_ATTRS:
                    raise AssertionError(
                        f"Non-whitelisted math.{node.attr} attribute access at line {node.lineno}!"
                    )
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent (may return float) at line {node.lineno}!")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError(f"Negative exponent (may return float) at line {node.lineno}!")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            if (
                isinstance(node.left, ast.Constant)
                and isinstance(node.left.value, int)
                and isinstance(node.right, ast.Constant)
                and isinstance(node.right.value, int)
            ):
                raise AssertionError(f"int/int literal true division at line {node.lineno}!")
    check_consistency(True, "AST zero-float audit passed across entire script")


def fmt_lo(f: Fraction, digits: int = 6) -> str:
    """Outward-rounded (floor) decimal string for a nonnegative Fraction without float()."""
    scale = 10**digits
    val = (f.numerator * scale) // f.denominator
    whole, frac = divmod(val, scale)
    return f"{whole}.{frac:0{digits}d}"


def fmt_hi(f: Fraction, digits: int = 6) -> str:
    """Outward-rounded (ceil) decimal string for a nonnegative Fraction without float()."""
    scale = 10**digits
    val = (f.numerator * scale + f.denominator - 1) // f.denominator
    whole, frac = divmod(val, scale)
    return f"{whole}.{frac:0{digits}d}"


def fmt_dec(f: Fraction, digits: int = 6) -> str:
    return fmt_lo(f, digits)


def main() -> None:
    s_ln2 = build_bbp_ln2(100)
    s_ln32 = build_bbp_ln32(45)
    s_li2 = build_bbp_li2(45)

    section_1_two_window(s_ln2)
    res2 = section_2_numerator_divisibility(s_ln2, s_ln32, s_li2)
    res3 = section_3_polynomial_kernels()
    section_4_toeplitz_regimes()
    res5 = section_5_gf52_windows_and_parity()

    e10 = res2["10_5_3"]
    e24 = res2["24_12_7"]
    e17 = res3["P1_1_7"]
    e537 = res3["P1_5_37"]
    k0 = res5["kappa0"]
    tk0 = res5["two_kappa0"]

    # Outward-certified reset-count / bare-transition constants ln(2) / ln(mu2_hi)
    ln2_lo = ln_frac_encl(Fraction(2, 1))[0]
    trans_rh24_lo = outward_lo(ln2_lo / ln_frac_encl(e24[7])[1])
    trans_rh10_lo = outward_lo(ln2_lo / ln_frac_encl(e10[7])[1])
    trans_p1_lo = outward_lo(ln2_lo / ln_frac_encl(e537[5])[1])
    check_encl(trans_rh24_lo > Fraction(4439, 10000), f"trans_rh24_lo={fmt_lo(trans_rh24_lo)}")
    check_encl(trans_rh10_lo > Fraction(4416, 10000), f"trans_rh10_lo={fmt_lo(trans_rh10_lo)}")
    check_encl(trans_p1_lo > Fraction(4125, 10000), f"trans_p1_lo={fmt_lo(trans_p1_lo)}")

    ast_zero_float_audit()

    print("=== Phase 27 Track G -- Exact Certificate Summary (ZERO FLOATS, OUTWARD-ROUNDED) ===")
    print(f"G1.2 (10,5,3;12) [translate-robust]: dp in [{fmt_lo(e10[0])}, {fmt_hi(e10[1])}], gI in [{fmt_lo(e10[2])}, {fmt_hi(e10[3])}], mu2 in [{fmt_lo(e10[6])}, {fmt_hi(e10[7])}], resets/trans >= {fmt_lo(trans_rh10_lo)} log2 N")
    print(f"G1.2 (24,12,7;29) [translate-robust]: dp in [{fmt_lo(e24[0])}, {fmt_hi(e24[1])}], gI in [{fmt_lo(e24[2])}, {fmt_hi(e24[3])}], mu2 in [{fmt_lo(e24[6])}, {fmt_hi(e24[7])}], resets/trans >= {fmt_lo(trans_rh24_lo)} log2 N")
    print(f"G1.3 P1=t(t-1) [translate-robust]: mu2_raw <= {fmt_hi(res3['P1_raw_mu2_hi'][0])}; with Phi at 1/7: mu2 <= {fmt_hi(e17[5])}; at 5/37: mu2 <= {fmt_hi(e537[5])}, resets/trans >= {fmt_lo(trans_p1_lo)} log2 N")
    print(f"G3.1 GF-52 prime-packed L^2 log L constant: 2*kappa_0 = 2(1+1/ln 2)^2 in [{fmt_lo(tk0[0])}, {fmt_hi(tk0[1])}] < 12 (kappa_0 in [{fmt_lo(k0[0])}, {fmt_hi(k0[1])}] < 6; L^3 holds for every C > 0)")
    print(
        f"ALL CHECKS PASSED: {EXACT_COUNT} [exact] + {ENCL_COUNT} [encl] + {CONSISTENCY_COUNT} [consistency] "
        f"= {EXACT_COUNT + ENCL_COUNT + CONSISTENCY_COUNT} zero-float assertions (AST verified)."
    )


if __name__ == "__main__":
    main()
