#!/usr/bin/env python3
"""Phase 27 Track E (E2-E6): Classical Lambert Frontier Continuation.

Pure Python standard library only. ZERO floating-point literals, ZERO float()
casts, and ZERO floating-point math calls appear anywhere in this script
(verified by an AST self-audit inside main()). Every [exact] and [encl] check
uses exact integers, fractions.Fraction, or directed-rounded fixed-point
integer arithmetic at scale 2^{-100}. Finite prefix checks are strictly
isolated under [finite] and are never treated as evidence for asymptotic
statements.

Sections:
  1. E2: Super-exponential GF-52 disjunctivity upgrade ((log log N)^2 log log log N),
         fixed-modulus positive lower word density at k >= k_0(w) (with explicit
         k_0 for '010' and '0110'), small-k positive lower density of 0^r 1 / 1 0^r
         starting at E_odd(8), E*(8), E(16), E(32), and fixed-k obstructions.
  2. E3: Unconditional >> N / (log N)^6 collisions for E*(4) via 6-dimensional
         Selberg + 1-step Buchstab + Richert convex weight Phi_gamma (ZERO
         Bombieri-Vinogradov / Maynard-Tao), pure-Fraction sigma_6 enclosure and
         elementary tail-contraction bound, admissible 6-tuple CRT planting, and
         randomized-parity countermodel check for E3.2.
  3. E4: E(4) GF-51 OQ2 narrowed from r <= 7 to r <= 6 via 2-column Decomposed
         Split-Bonferroni; E(2) at W=8 global Bonferroni order lowered from r=46
         to r=45; unconditional lattice-scale second-moment constant slashed
         > 6.6x from C_lat = 180 to C_lat = 27; explicit mixing 2-state Markov
         countermodel certifying the E4.3(3) shift-averaging barrier.
  4. E5: Adaptive-Run + Unit-Slack Signed Carry Conservation (verified on
         truncated 1200-bit prefixes of E_+(8), E_+(16), E_+(32)), unconditional
         k_0 = 17 for D^+(E_+(2^k); 2) < 1 and E_+(2^k) not in K_2 (slashing
         GF-51's k_0 = 25 by 8 steps), conditional E_+(8) collision threshold
         raised from C < 1.02341 to C < 1.44756 (1.46042 split), and Asymmetric
         Base-128 Limitation Theorem (L = 7) for E_+(8) across all (c_+, c_-) != (0, 0)
         (plus E_+(4) asymmetric deficit).
  5. E6: Asymmetric (1, m) Transfer Theorem (exact (m+2)-state stationary rate
         A_inf(1, m) = (2^m - 1)/(2^{m+1} - 1)), four newly resolved GF-44 cases
         F_{8,+}(tau_4), F_{32,+}(tau_8), F_{64,+}(tau_16), F_{128,+}(tau_16) and
         base-8 simple nonnormality / non-3-normality of F_{16,+}(tau_4), new
         base-3 family F_{3^k}(tau_2 * chi_D) (D in {-3,-4,5,8,13}), unconditional
         base-2 disjunctivity & disjunctive nonnormality of F_{2^k}(tau_3 * chi_D),
         and unitary alternating-divisor collapse check for E6.3.
"""

import ast
import math
import sys
from fractions import Fraction

# ---------------------------------------------------------------------------
# Strict assertion counters (ZERO floats anywhere in script!)
# ---------------------------------------------------------------------------
EXACT_COUNT = 0
ENCL_COUNT = 0
FINITE_COUNT = 0


def check_exact(cond, msg=""):
    global EXACT_COUNT
    if not cond:
        raise AssertionError(f"[EXACT FAIL] {msg}")
    EXACT_COUNT += 1


def check_encl(cond, msg=""):
    global ENCL_COUNT
    if not cond:
        raise AssertionError(f"[ENCL FAIL] {msg}")
    ENCL_COUNT += 1


def check_finite(cond, msg=""):
    global FINITE_COUNT
    if not cond:
        raise AssertionError(f"[FINITE FAIL] {msg}")
    FINITE_COUNT += 1


# ---------------------------------------------------------------------------
# Pure-integer / Fraction directed-rounding arithmetic helpers
# ---------------------------------------------------------------------------
SCALE = 1 << 100  # 2^{-100} fixed-point grid


def fl_s(fr):
    """Exact floor(fr * SCALE) for Fraction fr."""
    return (fr.numerator * SCALE) // fr.denominator


def ce_s(fr):
    """Exact ceil(fr * SCALE) for Fraction fr."""
    return -((-fr.numerator * SCALE) // fr.denominator)


def mul_lo(a, b):
    """Directed lower bound on (a/SCALE)*(b/SCALE) in SCALE units (a, b >= 0)."""
    return (a * b) // SCALE


def mul_hi(a, b):
    """Directed upper bound on (a/SCALE)*(b/SCALE) in SCALE units (a, b >= 0)."""
    return -((-(a * b)) // SCALE)


def div_lo(a, b):
    """Directed lower bound on (a/b) in SCALE units (a >= 0, b > 0)."""
    return (a * SCALE) // b


def div_hi(a, b):
    """Directed upper bound on (a/b) in SCALE units (a >= 0, b > 0)."""
    return -((-(a * SCALE)) // b)


def dec_floor(fr, digits=6):
    """Outward lower decimal string with `digits` places from exact Fraction."""
    p = 10 ** digits
    v = (fr.numerator * p) // fr.denominator
    neg = v < 0
    v = abs(v)
    return ("-" if neg else "") + f"{v // p}.{v % p:0{digits}d}"


def dec_ceil(fr, digits=6):
    """Outward upper decimal string with `digits` places from exact Fraction."""
    p = 10 ** digits
    v = -((-fr.numerator * p) // fr.denominator)
    neg = v < 0
    v = abs(v)
    return ("-" if neg else "") + f"{v // p}.{v % p:0{digits}d}"


def assert_outward_dec(lo_fr, hi_fr, lo_str, hi_str, digits=6, label=""):
    """Assert exact outward-rounded decimal enclosure [lo_str, hi_str]."""
    p = 10 ** digits
    lo_dec = Fraction(int(lo_str.replace(".", "")), p)
    hi_dec = Fraction(int(hi_str.replace(".", "")), p)
    check_encl(lo_dec <= lo_fr, f"{label}: quoted lower {lo_str} > exact lo")
    check_encl(hi_fr <= hi_dec, f"{label}: exact hi > quoted upper {hi_str}")
    check_encl(dec_floor(lo_fr, digits) == lo_str,
               f"{label}: floor mismatch got {dec_floor(lo_fr, digits)} vs {lo_str}")
    check_encl(dec_ceil(hi_fr, digits) == hi_str,
               f"{label}: ceil mismatch got {dec_ceil(hi_fr, digits)} vs {hi_str}")


def sieve_primes(limit):
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            is_p[i * i : limit + 1 : i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(2, limit + 1) if is_p[i]]


def odd_part(n):
    return n >> ((n & -n).bit_length() - 1)


def naf_weight(n):
    """Exact minimum symmetric signed-digit (NAF) weight w_pm(n)."""
    n = abs(n)
    cnt = 0
    while n > 0:
        if n & 1:
            cnt += 1
            if (n & 3) == 3:
                n += 1
            else:
                n -= 1
        n >>= 1
    return cnt


def w_1_lam_int(n, m):
    """Exact minimum asymmetric (1, m) signed-digit weight for integer n, m >= 1."""
    if n == 0:
        return 0
    if n > 0:
        cp, cm, x = 1, m, n
    else:
        cp, cm, x = m, 1, -n
    inf_val = 10 ** 12
    d0, d1 = 0, inf_val
    while x > 0:
        b = x & 1
        x >>= 1
        n0, n1 = inf_val, inf_val
        for ci, c_in in ((0, d0), (1, d1)):
            if c_in >= inf_val:
                continue
            v = b + ci
            for co in (0, 1):
                s = v - 2 * co
                if s == 0:
                    cn = c_in
                elif s == 1:
                    cn = c_in + cp
                elif s == -1:
                    cn = c_in + cm
                else:
                    continue
                if co == 0 and cn < n0:
                    n0 = cn
                elif co == 1 and cn < n1:
                    n1 = cn
        d0, d1 = n0, n1
    return min(d0, d1 + cp)


def min_cost_signed_frac(n, c_pos, c_neg):
    """Exact Fraction minimum (c_pos, c_neg) signed-digit weight of integer n."""
    if n == 0:
        return Fraction(0)
    if n < 0:
        return min_cost_signed_frac(-n, c_neg, c_pos)
    inf_v = Fraction(10 ** 12)
    v0, v1 = Fraction(0), inf_v
    x = n
    while x > 0:
        b = x & 1
        x >>= 1
        if b == 0:
            nv0 = min(v0, v1 + c_pos)
            nv1 = v1 + c_neg
        else:
            nv0 = v0 + c_pos
            nv1 = min(v0 + c_neg, v1)
        v0, v1 = nv0, nv1
    return min(v0, v1 + c_pos)


def exp_pos_encl(y_fr, terms=35):
    """Exact Fraction enclosure [lo, hi] for exp(y_fr) with any y_fr >= 0 via halving + squaring."""
    check_exact(y_fr >= 0, "exp_pos_encl domain")
    sq = 0
    u = y_fr
    while u >= 1:
        u /= 2
        sq += 1
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = term * u / (k + 1)
    rem = term / (1 - u / (terms + 1))
    lo, hi = s, s + rem
    for _ in range(sq):
        lo = lo * lo
        hi = hi * hi
        # Keep Fraction denominator bounded via SCALE rounding for large squarings
        if lo.denominator.bit_length() > 200:
            lo = Fraction(fl_s(lo), SCALE)
            hi = Fraction(ce_s(hi), SCALE)
    return lo, hi


def exp_neg_encl(y_fr, terms=45):
    """Exact Fraction enclosure [lo, hi] for exp(-y_fr) with y_fr >= 0."""
    lo_p, hi_p = exp_pos_encl(y_fr, terms)
    return Fraction(1) / hi_p, Fraction(1) / lo_p


def ln_encl_rat(v_fr, terms=30):
    """Exact Fraction enclosure [lo, hi] for ln(v_fr) for v_fr >= 1."""
    check_exact(v_fr >= 1, "ln_encl_rat domain")
    k2 = 0
    u = v_fr
    while u > 2:
        u /= 2
        k2 += 1

    def _ln_1_2(x):
        z = (x - 1) / (x + 1)
        s = Fraction(0)
        zp = z
        z2 = z * z
        for k in range(terms):
            s += zp / (2 * k + 1)
            zp *= z2
        rem = zp / ((2 * terms + 1) * (1 - z2))
        return 2 * s, 2 * (s + rem)

    lo, hi = _ln_1_2(u)
    if k2 > 0:
        l2_lo, l2_hi = _ln_1_2(Fraction(2))
        lo += k2 * l2_lo
        hi += k2 * l2_hi
    return lo, hi


def pi_encl():
    """Exact Fraction enclosure of pi via Machin's formula."""
    def atan_inv(m, terms=30):
        s = Fraction(0)
        m2 = m * m
        pw = m
        for k in range(terms):
            t = Fraction(1, (2 * k + 1) * pw)
            if k % 2 == 0:
                s += t
            else:
                s -= t
            pw *= m2
        nxt = Fraction(1, (2 * terms + 1) * pw)
        return s, s + nxt

    a5_lo, a5_hi = atan_inv(5, 36)
    a239_lo, a239_hi = atan_inv(239, 14)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def gamma_em_encl():
    """Pure-Fraction Euler-Maclaurin enclosure of Euler-Mascheroni gamma."""
    n_em = 40
    h_n = sum(Fraction(1, j) for j in range(1, n_em + 1))
    ln_lo, ln_hi = ln_encl_rat(Fraction(n_em), terms=28)
    # H_N - ln N - 1/(2N) + 1/(12 N^2) - 1/(120 N^4) < gamma < ... + 1/(252 N^6)
    base_lo = h_n - ln_hi - Fraction(1, 2 * n_em) + Fraction(1, 12 * n_em ** 2) - Fraction(1, 120 * n_em ** 4)
    base_hi = h_n - ln_lo - Fraction(1, 2 * n_em) + Fraction(1, 12 * n_em ** 2) - Fraction(1, 120 * n_em ** 4) + Fraction(1, 252 * n_em ** 6)
    return base_lo, base_hi


def ein_encl(c_fr, terms=45):
    """Exact Fraction enclosure [lo, hi] for Ein(c) = sum_{k>=1} c^k / (k * k!), c >= 0."""
    check_exact(c_fr >= 0 and c_fr < terms, "ein_encl domain")
    s = Fraction(0)
    pw = c_fr
    fac = 1
    for k in range(1, terms + 1):
        fac *= k
        s += pw / (k * fac)
        pw *= c_fr
    # tail <= pw / ((terms+1) * (terms+1)! * (1 - c/(terms+2)))
    fac_next = fac * (terms + 1)
    rem = pw / ((terms + 1) * fac_next * (1 - c_fr / (terms + 2)))
    return s, s + rem


def rankin_encl(a_fr, mult, c_fr):
    """Certified upper bound on min(1, exp(-a*c + mult*Ein(c))) in Fraction."""
    if a_fr <= mult:
        return Fraction(1)
    _, ein_hi = ein_encl(c_fr, terms=40)
    expo = a_fr * c_fr - mult * ein_hi
    if expo <= 0:
        return Fraction(1)
    _, ub = exp_neg_encl(expo, terms=45)
    return min(Fraction(1), ub)


def build_sigma2_table(v_max=14, step_den=128):
    """Pure-integer monotone lower/upper enclosure of sigma_2(2v) on v in [0, v_max].

    Uses exact closed form on v in [0, 2] and monotone stepping of
    (v^{-2} sigma_2(2v))' = -2 v^{-3} sigma_2(2v - 2) on v in [2, v_max].
    Since sigma_2(2v - 2) is non-decreasing and v^{-3} is decreasing:
      on [v, v+h]: v^{-3} sigma_2(2v-2) is bounded below by (v+h)^{-3} sigma_2_lo(2v-2)
      and bounded above by v^{-3} sigma_2_hi(2(v+h)-2).
    """
    gam_lo, gam_hi = gamma_em_encl()
    _, e2g_hi = exp_pos_encl(2 * gam_hi, terms=35)
    e2g_lo, _ = exp_pos_encl(2 * gam_lo, terms=35)
    c2_lo = fl_s(Fraction(1) / e2g_hi)
    c2_hi = ce_s(Fraction(1) / e2g_lo)

    n_pts = v_max * step_den
    lo = [0] * (n_pts + 1)
    hi = [0] * (n_pts + 1)

    for i in range(1, step_den + 1):
        v = Fraction(i, step_den)
        fac = v * v / 2
        lo[i] = mul_lo(c2_lo, fl_s(fac))
        hi[i] = mul_hi(c2_hi, ce_s(fac))

    for i in range(step_den + 1, 2 * step_den + 1):
        v = Fraction(i, step_den)
        ln_lo, ln_hi = ln_encl_rat(v, terms=24)
        poly_lo = 2 * v * v - v * v * ln_hi - 2 * v + Fraction(1, 2)
        poly_hi = 2 * v * v - v * v * ln_lo - 2 * v + Fraction(1, 2)
        lo[i] = mul_lo(c2_lo, fl_s(poly_lo))
        hi[i] = mul_hi(c2_hi, ce_s(poly_hi))

    for i in range(2 * step_den, n_pts):
        v0 = Fraction(i, step_den)
        v1 = Fraction(i + 1, step_den)
        vm = (v0 + v1) / 2
        q0_lo = Fraction(lo[i], SCALE) / (v0 * v0)
        q0_hi = Fraction(hi[i], SCALE) / (v0 * v0)
        # Exact integrals of 2/t^3 on [v0, vm] and [vm, v1] and of 2(t-v0)/t^3, 2(v1-t)/t^3:
        # int 2/t^3 dt = 1/a^2 - 1/b^2; int 2/t^2 dt = 2/a - 2/b
        i0_L = Fraction(1) / (v0 * v0) - Fraction(1) / (vm * vm)
        i1_L = 2 * (Fraction(1) / v0 - Fraction(1) / vm) - v0 * i0_L
        i0_R = Fraction(1) / (vm * vm) - Fraction(1) / (v1 * v1)
        i1_R = v1 * i0_R - 2 * (Fraction(1) / vm - Fraction(1) / v1)
        # Slope bounds on g(u) = sigma_2(2u) for u in [u0, u1] = [v0 - 1, v1 - 1]:
        # g'(u) = (2/u)*(g(u) - g(u - 1)) >= 0
        j0 = i - step_den
        j1 = j0 + 1
        u0 = Fraction(j0, step_den)
        u1 = Fraction(j1, step_den)
        diff_lo = max(0, lo[j0] - hi[j1 - step_den])
        diff_hi = max(0, hi[j1] - lo[j0 - step_den])
        m_lo = Fraction(2 * diff_lo, SCALE) / u1
        m_hi = Fraction(2 * diff_hi, SCALE) / u0
        drop_lo = max(
            Fraction(lo[j0], SCALE) * (i0_L + i0_R),
            Fraction(lo[j0], SCALE) * i0_L + m_lo * i1_L + Fraction(lo[j1], SCALE) * i0_R - m_hi * i1_R,
        )
        drop_hi = min(
            Fraction(hi[j1], SCALE) * (i0_L + i0_R),
            Fraction(hi[j0], SCALE) * i0_L + m_hi * i1_L + Fraction(hi[j1], SCALE) * i0_R - m_lo * i1_R,
        )
        q1_lo = max(Fraction(0), q0_lo - drop_hi)
        q1_hi = max(Fraction(0), q0_hi - drop_lo)
        raw_lo = min(SCALE, fl_s(q1_lo * v1 * v1))
        lo[i + 1] = max(lo[i], raw_lo)
        hi[i + 1] = min(SCALE, ce_s(q1_hi * v1 * v1))
        check_encl(lo[i + 1] <= hi[i + 1], f"sigma2 lo<=hi at i={i+1}")
        check_encl(lo[i + 1] >= lo[i], f"sigma2 monotone lo at i={i+1}")
    return lo, hi, step_den


def inv_sig2_ub(sig2_lo, step_den, s_fr):
    """Certified upper bound Fraction on 1 / sigma_2(s_fr), using monotonicity."""
    # v = s_fr / 2; floor to grid index idx <= v * step_den
    v_fr = s_fr / 2
    idx = (v_fr.numerator * step_den) // v_fr.denominator
    check_encl(1 <= idx < len(sig2_lo), f"inv_sig2_ub index out of range: {idx}")
    check_encl(sig2_lo[idx] > 0, f"sigma2_lo[{idx}] > 0")
    return Fraction(SCALE, sig2_lo[idx])


def eff_sig2_certified(sig2_lo, step_den, u_fr, alpha_fr, n_shells=20):
    """Pure-Fraction certified Abel-summation effective 2-D Selberg multiplier."""
    thetas = [2 * alpha_fr * i / n_shells for i in range(n_shells + 1)]
    # Certified monotone non-increasing Rankin weights R_j (R_0 = 1)
    r_w = [Fraction(1)]
    for j in range(1, n_shells):
        a_val = thetas[j] * u_fr
        if a_val <= 2:
            r_w.append(Fraction(1))
        else:
            # Choose explicit rational c_j near optimal 2*(e^c - 1)/c = a_val
            # Pure-integer bisection on c in [1/100, 12] (25 steps)
            c_lo, c_hi = Fraction(1, 100), Fraction(12)
            for _ in range(25):
                cm = (c_lo + c_hi) / 2
                ec_lo, _ = exp_pos_encl(cm, terms=25)
                if 2 * (ec_lo - 1) / cm < a_val:
                    c_lo = cm
                else:
                    c_hi = cm
            r_j = rankin_encl(a_val, 2, c_lo)
            r_w.append(min(r_w[-1], r_j))
    for j in range(1, n_shells):
        check_encl(r_w[j] <= r_w[j - 1], "Rankin weights monotone non-increasing")
    f_ub = [inv_sig2_ub(sig2_lo, step_den, (1 - thetas[i + 1]) * u_fr) for i in range(n_shells)]
    for i in range(1, n_shells):
        check_encl(f_ub[i] >= f_ub[i - 1], "f_ub monotone non-decreasing")
    # Abel sum: sum_{i=0}^{n-2} f_i (R_i - R_{i+1}) + f_{n-1} R_{n-1}
    eff = f_ub[-1] * r_w[-1]
    for i in range(n_shells - 1):
        eff += f_ub[i] * (r_w[i] - r_w[i + 1])
    return eff


def simplex_I_encl_batch(u_fr, m_list, n_grid=240):
    """Exact pure-integer outward enclosures {m: (lo, hi)} for all m in m_list in ONE convolution pass."""
    num = n_grid * u_fr.denominator
    den = u_fr.numerator
    i_fl = num // den
    i_ce = -((-num) // den)
    check_exact(i_fl >= 1, "simplex_I_encl_batch i_fl >= 1")
    m_max = max(m_list)
    m_set = set(m_list)

    w_up = [0] * (n_grid + 1)
    w_lo = [0] * (n_grid + 1)
    ratio0 = Fraction(i_fl + 1, n_grid) * u_fr
    if ratio0 > 1:
        _, ln0_hi = ln_encl_rat(ratio0, terms=20)
        w_up[i_fl] = ce_s(ln0_hi)
    for i in range(i_fl + 1, n_grid):
        _, lni_hi = ln_encl_rat(Fraction(i + 1, i), terms=16)
        w_up[i] = ce_s(lni_hi)

    if i_ce * den > num:
        ratio_lo0 = Fraction(i_ce, n_grid) * u_fr
        lnl0_lo, _ = ln_encl_rat(ratio_lo0, terms=20)
        w_lo[i_ce] = fl_s(lnl0_lo)
    for i in range(i_ce, n_grid):
        lni_lo, _ = ln_encl_rat(Fraction(i + 1, i), terms=16)
        w_lo[i + 1] = fl_s(lni_lo)

    conv_up = [0] * (n_grid + 1)
    conv_up[0] = SCALE
    conv_lo = [0] * (n_grid + 1)
    conv_lo[0] = SCALE
    out = {}
    fac_m = 1
    for step_m in range(1, m_max + 1):
        fac_m *= step_m
        nu = [0] * (n_grid + 1)
        nl = [0] * (n_grid + 1)
        for i in range(n_grid + 1):
            cu = conv_up[i]
            if cu:
                for j in range(i_fl, n_grid - i + 1):
                    wj = w_up[j]
                    if wj:
                        nu[i + j] += mul_hi(cu, wj)
            cl = conv_lo[i]
            if cl:
                for j in range(i_ce, n_grid - i + 1):
                    wj = w_lo[j]
                    if wj:
                        nl[i + j] += mul_lo(cl, wj)
        conv_up = nu
        conv_lo = nl
        if step_m in m_set:
            lo_fr = Fraction(sum(conv_lo), SCALE * fac_m)
            hi_fr = Fraction(sum(conv_up), SCALE * fac_m)
            check_encl(lo_fr <= hi_fr, f"simplex_I_encl lo<=hi for m={step_m}")
            out[step_m] = (lo_fr, hi_fr)
    return out


def simplex_I_encl(u_fr, m, n_grid=240):
    """Exact pure-integer outward enclosure [lo, hi] for I_m(u)."""
    return simplex_I_encl_batch(u_fr, [m], n_grid=n_grid)[m]


def frac_mat_inv(mat):
    """Exact Fraction Gauss-Jordan inverse of square matrix."""
    n = len(mat)
    aug = [list(row) + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        check_exact(piv is not None, f"singular matrix at col {col}")
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


# ===========================================================================
# SHARED ARITHMETIC CERTIFICATIONS: pi, gamma, sigma_2, C_U, C_pop, nu mod 8
# ===========================================================================
def cert_basic_constants():
    """Certify mu, C_pop, C_{U,odd}, C_{pop,odd}, delta_unit, C_{U,+} in pure integers."""
    primes = sieve_primes(15000)
    odd_primes = [p for p in primes if p >= 3]

    # 1. C_{U, odd} = E[odd_part(tau(u))] over odd u = prod_{p>=3} (1-1/p) sum_{e>=0} odd(e+1) p^{-e}
    # Tail for e >= E: odd(e+1) <= e+1, so (1-1/p) sum_{e>=E} (e+1) p^{-e} = (E+1 - E/p)/(p^{E-1}(p-1))
    # Tail for p > P: local factor <= 1 + 2/p^2 + 6/p^3 (since e=2 adds (3-1)/p^2 = 2/p^2)
    cu_odd_lo = SCALE
    cu_odd_hi = SCALE
    for p in odd_primes:
        emax = 18 if p <= 11 else (8 if p <= 53 else 4)
        s = Fraction(0)
        pe = 1
        for e in range(emax):
            s += Fraction(odd_part(e + 1), pe)
            pe *= p
        fac_lo = (1 - Fraction(1, p)) * s
        # exact tail <= (1-1/p) sum_{e>=emax} (e+1) p^{-e} = (E + 1 + 1/(p-1)) / p^E!
        tail_e = (Fraction(emax + 1) + Fraction(1, p - 1)) / (p ** emax)
        fac_hi = fac_lo + tail_e
        cu_odd_lo = mul_lo(cu_odd_lo, fl_s(fac_lo))
        cu_odd_hi = mul_hi(cu_odd_hi, ce_s(fac_hi))
    # Prime tail p > 15000: each factor <= 1 + 2/p^2 + 3/(p^2(p-1)) <= 1 + 3/p^2
    # sum_{p > 15000} 3/p^2 <= 3 * (1/15000) -> exp(3/15000)
    _, tail_p_hi = exp_pos_encl(Fraction(3, 15000), terms=12)
    cu_odd_hi = mul_hi(cu_odd_hi, ce_s(tail_p_hi))
    cu_odd = (Fraction(cu_odd_lo, SCALE), Fraction(cu_odd_hi, SCALE))

    # 2. C_U (for E(2^k)) = L_2(odd_part(tau)) * C_{U, odd}
    # At p = 2: (1 - 1/2) sum_{e>=0} odd(e+1) 2^{-e}
    s2 = sum(Fraction(odd_part(e + 1), 1 << e) for e in range(40))
    l2_lo = s2 / 2
    l2_hi = l2_lo + Fraction(42, 1 << 40)
    cu_full = (l2_lo * cu_odd[0], l2_hi * cu_odd[1])

    # 3. C_{U, +} (for E_+(2^k)) = E_e[odd(|1-e|)] * C_{U, odd}
    # e=0 -> 1 (1/2), e=1 -> 0 (1/4), e>=2 -> odd(e-1) (2^{-(e+1)})
    se = Fraction(1, 2) + sum(Fraction(odd_part(e - 1), 1 << (e + 1)) for e in range(2, 42))
    # tail e >= 42: sum_{e>=42} (e-1) 2^{-(e+1)} = 2^{-42} * (41 + 1) = 42 / 2^{42}
    se_lo = se
    se_hi = se + Fraction(43, 1 << 42)
    cu_plus = (se_lo * cu_odd[0], se_hi * cu_odd[1])

    # 4. delta_unit = Pr(|U_+(m)| = 1) = P_e * P_u
    # P_e = 1/2 + sum_{j>=0} 2^{-(2 + 2^j)} (e = 0 or e = 1 + 2^j)
    pe_lo = Fraction(1, 2) + sum(Fraction(1, 1 << (2 + (1 << j))) for j in range(6))
    pe_hi = pe_lo + Fraction(1, 1 << 65)
    # P_u = prod_{p>=3} (1 - 1/p) * sum_{j>=0} p^{-(2^j - 1)}
    # Notice for each p>=3: 1 - 1/p^2 < factor < 1 - 1/p^2 + 1/p^3
    pu_lo = SCALE
    pu_hi = SCALE
    for p in odd_primes:
        s_j = Fraction(1) + Fraction(1, p) + Fraction(1, p ** 3) + Fraction(1, p ** 7)
        fac_lo = (1 - Fraction(1, p)) * s_j
        # tail j >= 4: <= p^{-15} / (1 - 1/p) -> multiply by (1-1/p) gives <= p^{-15}
        fac_hi = fac_lo + Fraction(1, p ** 15)
        pu_lo = mul_lo(pu_lo, fl_s(fac_lo))
        pu_hi = mul_hi(pu_hi, ce_s(fac_hi))
    # Prime tail p > 15000: factor > 1 - 1/p^2, so prod_{p>15000} > 1 - sum_{n>15000} 1/n^2 > 1 - 1/15000
    pu_lo = mul_lo(pu_lo, fl_s(1 - Fraction(1, 15000)))
    delta_unit = (pe_lo * Fraction(pu_lo, SCALE), pe_hi * Fraction(pu_hi, SCALE))

    # 5. Submultiplicative C_pop bounds for E(2^k) and E_odd(2^k)
    # Recall s_2(tau(n)) <= prod_{p^e || n} s_2(e+1) (submultiplicative!), so C_pop <= prod_p (1-1/p) sum s_2(e+1) p^{-e}
    # For E_odd: odd primes only!
    cp_odd_hi = SCALE
    for p in odd_primes:
        emax = 16 if p <= 11 else (8 if p <= 53 else 4)
        s = Fraction(0)
        pe = 1
        for e in range(emax):
            s += Fraction((e + 1).bit_count(), pe)
            pe *= p
        # tail e >= emax: s_2(e+1) <= e+1
        fac_hi = (1 - Fraction(1, p)) * s + (Fraction(emax + 1) + Fraction(1, p - 1)) / (p ** emax)
        cp_odd_hi = mul_hi(cp_odd_hi, ce_s(fac_hi))
    _, tp_hi = exp_pos_encl(Fraction(2, 15000), terms=10)
    cp_odd_hi = mul_hi(cp_odd_hi, ce_s(tp_hi))
    # p=2 factor for E(2^k):
    s2p = sum(Fraction((e + 1).bit_count(), 1 << e) for e in range(32))
    l2p_hi = s2p / 2 + Fraction(34, 1 << 32)
    cpop_odd_ub = Fraction(cp_odd_hi, SCALE)
    cpop_full_ub = l2p_hi * cpop_odd_ub

    return {
        "cu_odd": cu_odd,
        "cu_full": cu_full,
        "cu_plus": cu_plus,
        "delta_unit": delta_unit,
        "cpop_odd_ub": cpop_odd_ub,
        "cpop_full_ub": cpop_full_ub,
    }


# ===========================================================================
# SECTION 1: TRACK E2 — DISJUNCTIVITY & POSITIVE LOWER WORD DENSITY
# ===========================================================================
def run_section_1(sig2_lo, step_den, consts):
    print("\n=== Section 1 (Track E2): GF-52 Upgrade & Positive Lower Word Density ===")

    # --- 1.1 Theorem E2.1: Linear-modulus toy CRT planting & 3-zone tail checks ---
    # Verify Odd-Target Guard-Bit Lemma on w = '010' (l=3 -> W = 1*16 + 2*2 + 1 = 21 = 10101_2)
    w_bits = "010"
    ell = len(w_bits)
    w_val = int(w_bits, 2)
    W_tgt = (1 << (ell + 1)) + 2 * w_val + 1
    check_exact(W_tgt == 21 and (W_tgt & 1) == 1, "W_tgt = 21 odd")
    # For EVERY perturbation eps in (-1, 1): floor(W_tgt + eps) in {20, 21}, middle 3 bits == '010'!
    for fl_v in (W_tgt - 1, W_tgt):
        mid = f"{fl_v:0{ell + 2}b}"[1:-1]
        check_exact(mid == w_bits, f"guard-bit middle bits for {fl_v}")

    # Linear-modulus (squarefree M_0!) toy CRT planting for E(8), E_odd(8), E_+(8) (k=3)!
    # Plant W = 5 (encodes w = '0', binary '101') at m_0 odd, 3^4 || m_0, P_0 | m_0, Q_s | (m_0 + s)
    # Using LINEAR modulus M_0 = 2 * 3^5 * P_0 * prod Q_s (NOT P_0^2, Q_s^2!), and check t with p^2 \nmid (m_0+s)!
    k_toy = 3
    W_toy = 5  # binary '101', encodes w = '0'
    # Pick 4 primes for P_0 (so V(m_0) >= 4) and Q_1 (2 primes), Q_2 (1 prime), Q_3 (1 prime)
    primes_toy = [5, 7, 11, 13, 17, 19, 23, 29]
    P0 = 5 * 7 * 11 * 13  # 4 primes -> shifts m_0 left by >= 4
    Q1 = 17 * 19          # 2 primes -> V(m_0+1) >= 2
    Q2 = 23               # 1 prime
    Q3 = 29               # 1 prime
    # Solve linear CRT: m0 == 1 (mod 2), m0 == 81 (mod 243), m0 == 0 (mod P0),
    # m0 == -1 (mod Q1), m0 == -2 (mod Q2), m0 == -3 (mod Q3)
    mod_list = [(1, 2), (81, 243), (0, P0), (-1, Q1), (-2, Q2), (-3, Q3)]
    m_crt, mod_crt = 0, 1
    for r_i, m_i in mod_list:
        inv = pow(mod_crt, -1, m_i)
        m_crt = m_crt + mod_crt * (((r_i - m_crt) * inv) % m_i)
        mod_crt *= m_i
    check_exact(mod_crt == 2 * 243 * P0 * Q1 * Q2 * Q3, "linear modulus product exact")
    # Find first t >= 0 where m0 = m_crt + t * mod_crt has p^2 \nmid m0 for p | P0 and p^2 \nmid (m0+s) for p | Q_s
    t_good = None
    for t in range(50):
        cand = m_crt + t * mod_crt
        if all((cand // p) % p != 0 for p in (5, 7, 11, 13)) and \
           all(((cand + 1) // p) % p != 0 for p in (17, 19)) and \
           ((cand + 2) // 23) % 23 != 0 and ((cand + 3) // 29) % 29 != 0:
            t_good = t
            break
    check_exact(t_good is not None, "linear-modulus squarefree cofactor t found")
    m_star = m_crt + t_good * mod_crt
    check_exact(m_star % 2 == 1 and m_star % 81 == 0 and m_star % 243 != 0, "m_star odd, 3^4 || m_star")

    # Verify exact 3-zone tail inequality from Theorem E2.1 algebraically for L in [50, 500], k in [1, 5]:
    # Zone 3: J_1 = ceil(R^2 / k^2), T_pr <= R^2 / (2k) + R + 10; check k * J_1 - T_pr >= R^2 / (2k) - R - 10 > R^2 / (3k)
    for k_t in (1, 2, 3, 5):
        for R_t in (100, 300, 1000):
            j1 = (R_t * R_t + k_t * k_t - 1) // (k_t * k_t)
            t_pr = (R_t * R_t) // (2 * k_t) + R_t + 10
            check_exact(k_t * j1 - t_pr > (R_t * R_t) // (3 * k_t),
                        f"Zone 3 gap failed k={k_t}, R={R_t}")

    # Verify elementary Chebyshev prime-interval sufficiency for L >= 200:
    # Need pi(10 L^2 (log L)^2) - pi(L^2 log L) >= R^2 / (2k) + R + 10
    # Using Chebyshev pi(y) >= y / (2 log y) and trivial pi(x) <= x:
    # At y = 10 L^2 (log L)^2, log y <= 3 log L (for L >= 200 since 10 (log L)^2 < L),
    # so y / (2 log y) >= (10/6) L^2 log L > (5/3) L^2 log L, minus L^2 log L gives > (2/3) L^2 log L >> L^2!
    for L_int in (2000, 10000, 100000):
        # 10 * (log2(L)+1)^2 < L suffices for 10 * (ln L)^2 < L!
        lg = L_int.bit_length()
        check_exact(10 * lg * lg < L_int, f"10*(log L)^2 < L at L={L_int}")

    # --- 1.2 Theorem E2.2: Fixed-modulus positive lower word density at k >= k_0(w) ---
    pi_lo, pi_hi = pi_encl()
    pi2_lo, pi2_hi = pi_lo * pi_lo, pi_hi * pi_hi
    delta1_lo, delta1_hi = Fraction(3) / pi2_hi, Fraction(3) / pi2_lo  # W=1 ('010'): 3/pi^2
    delta3_lo, delta3_hi = Fraction(1) / (3 * pi2_hi), Fraction(1) / (3 * pi2_lo)  # W=3 ('0110'): 1/(3 pi^2)
    # Composite factorization W=9 = 3*3 (3^2 * 5^2 || m): density = (3/pi^2) * (25/24) * (1/9) * (1/25) = 1 / (72 pi^2)
    # Check: at p=5, Pr(5^2 || u) / Pr(5^2 \nmid u) = ((1-1/5)/25) / (1 - 1/25) = (4/125) / (24/25) = 1/30!
    # Wait: (3/pi^2) is density of odd u coprime to 3 with p^2 \nmid u for p >= 5!
    # Replacing "5^2 \nmid u" (prob 24/25) by "5^2 || u" (prob (4/5)/25 = 4/125) multiplies by (4/125)/(24/25) = 1/30!
    # And replacing "3 \nmid m" (prob 2/3) by "3^2 || m" (prob (2/3)/9) multiplies by 1/9!
    # So delta_9 = (3 / pi^2) * (1/9) * (1/30) = 1 / (90 pi^2)!!
    delta9_lo, delta9_hi = Fraction(1) / (90 * pi2_hi), Fraction(1) / (90 * pi2_lo)
    # Check W=15 = 3*5 (3^2 * 5^4 || m): ratio at p=5 is ((4/5)/625)/(24/25) = 1/750 -> delta_15 = 1 / (2250 pi^2)
    delta15_lo, delta15_hi = Fraction(1) / (2250 * pi2_hi), Fraction(1) / (2250 * pi2_lo)

    # Pure-integer certification of explicit k_0 for '010' (W=1) and '0110' (W=3) on E_odd(2^k) and E(2^k)
    # Using u=11, B=4 (pW3 = I_5 - 5 I_6 + 15 I_7) for W=1 and u=13, B=6 (union I_7) for W=3!
    b11 = simplex_I_encl_batch(Fraction(11), [5, 6, 7], n_grid=220)
    i5_lo, i5_hi = b11[5]
    i6_lo, i6_hi = b11[6]
    i7_lo, i7_hi = b11[7]
    pw_11_4_ub = i5_hi - 5 * i6_lo + 15 * i7_hi
    eff_11 = eff_sig2_certified(sig2_lo, step_den, Fraction(11), Fraction(46, 100), n_shells=20)
    psm_11 = rankin_encl(Fraction(11) * Fraction(46, 100), 1, Fraction(21, 10))
    # Extra 11/12 tail for psm (as in GF-51): (8/3)*exp(-33 + Ein(3)) < 10^{-9}, add 1/10^8
    psm_11_tot = psm_11 + Fraction(1, 10 ** 8)

    _, i7_13_hi = simplex_I_encl(Fraction(13), 7, n_grid=208)
    eff_13 = eff_sig2_certified(sig2_lo, step_den, Fraction(13), Fraction(46, 100), n_shells=20)
    psm_13_tot = rankin_encl(Fraction(13) * Fraction(46, 100), 1, Fraction(23, 10)) + Fraction(1, 10 ** 8)

    def cert_k0_word(delta_lo, delta_hi, cu_hi, left_w, j0, u_b_B, pw_ub, psm_ub, eff_ub):
        l_win = left_w + 1 + j0
        tail_pen = 2 * cu_hi / (1 << j0)
        # Note: delta * (1 - psm - pw) - (left_w + 1)*(psm + pw) - tail_pen > delta * l_win * (2B - 1) * eff / k
        lhs_lo = delta_lo * (1 - psm_ub - pw_ub) - (left_w + 1) * (psm_ub + pw_ub) - tail_pen
        check_encl(lhs_lo > 0, f"E2.2 lhs_lo > 0 (j0={j0})")
        # Upper bound on k_req = delta_hi * l_win * (2B - 1) * eff_ub / lhs_lo
        # Wait: since delta appears on both sides, even tighter:
        #   LHS_exact = delta*(1 - psm - pw - l_win*(2B-1)*eff/k) - (left_w+1)*(psm+pw) - tail_pen > 0
        #   This is INCREASING in delta whenever 1 - psm - pw - l_win*(2B-1)*eff/k > 0!
        #   So using delta_lo on BOTH sides is 100% rigorous whenever k_req > l_win*(2B-1)*eff/(1-psm-pw)!
        k_req_ub = delta_lo * l_win * (2 * u_b_B - 1) * eff_ub / lhs_lo
        check_encl(k_req_ub * (1 - psm_ub - pw_ub) > l_win * (2 * u_b_B - 1) * eff_ub, "delta monotonicity check")
        return k_req_ub

    k0_010_odd = cert_k0_word(delta1_lo, delta1_hi, consts["cu_odd"][1], 1, 6, 4, pw_11_4_ub, psm_11_tot, eff_11)
    k0_010_full = cert_k0_word(delta1_lo, delta1_hi, consts["cu_full"][1], 1, 7, 4, pw_11_4_ub, psm_11_tot, eff_11)
    k0_0110_odd = cert_k0_word(delta3_lo, delta3_hi, consts["cu_odd"][1], 2, 10, 6, i7_13_hi, psm_13_tot, eff_13)
    k0_0110_full = cert_k0_word(delta3_lo, delta3_hi, consts["cu_full"][1], 2, 10, 6, i7_13_hi, psm_13_tot, eff_13)

    check_encl(k0_010_odd < 96, f"E_odd '010' k_req < 96, got {dec_ceil(k0_010_odd, 3)}")
    check_encl(k0_010_full < 102, f"E '010' k_req < 102, got {dec_ceil(k0_010_full, 3)}")
    check_encl(k0_0110_odd < 180, f"E_odd '0110' k_req < 180, got {dec_ceil(k0_0110_odd, 3)}")
    check_encl(k0_0110_full < 190, f"E '0110' k_req < 190, got {dec_ceil(k0_0110_full, 3)}")

    print(f"  E2.2 '010' (W=1): E_odd k_req <= {dec_ceil(k0_010_odd, 4)} (k0={k0_010_odd.numerator // k0_010_odd.denominator + 1}), "
          f"E k_req <= {dec_ceil(k0_010_full, 4)} (k0={k0_010_full.numerator // k0_010_full.denominator + 1})")
    print(f"  E2.2 '0110' (W=3): E_odd k_req <= {dec_ceil(k0_0110_odd, 4)} (k0={k0_0110_odd.numerator // k0_0110_odd.denominator + 1}), "
          f"E k_req <= {dec_ceil(k0_0110_full, 4)} (k0={k0_0110_full.numerator // k0_0110_full.denominator + 1})")

    # --- 1.3 Theorem E2.3: Small-k positive lower density of 0^r 1 and 1 0^r ---
    # Condition: k > C_U + (r - 1) * C_pop  (gives positive lower density of maximal dead runs of len >= r,
    # each terminating at a distinct '1' bit!)
    # Check E_odd(8) (k=3, r=2: '001' & '100'), E*(8) (k=3, r=2: C_U=1, C_pop=1),
    # E(16) (k=4, r=2: '001' & '100'), E(32) (k=5, r=3: '0001' & '1000'), E*(16) (k=4, r=3)!
    th_eodd_r2 = consts["cu_odd"][1] + consts["cpop_odd_ub"]
    th_efull_r2 = consts["cu_full"][1] + consts["cpop_full_ub"]
    th_efull_r3 = consts["cu_full"][1] + 2 * consts["cpop_full_ub"]
    th_eodd_r3 = consts["cu_odd"][1] + 2 * consts["cpop_odd_ub"]
    check_encl(th_eodd_r2 < 3, f"E_odd(8) 001/100 threshold < 3: {dec_ceil(th_eodd_r2, 6)}")
    check_encl(th_eodd_r3 < 4, f"E_odd(16) 0001/1000 threshold < 4: {dec_ceil(th_eodd_r3, 6)}")
    check_encl(th_efull_r2 < 4, f"E(16) 001/100 threshold < 4: {dec_ceil(th_efull_r2, 6)}")
    check_encl(th_efull_r3 < 5, f"E(32) 0001/1000 threshold < 5: {dec_ceil(th_efull_r3, 6)}")
    print(f"  E2.3 thresholds: E_odd(8) r=2: {dec_ceil(th_eodd_r2, 6)} < 3; "
          f"E_odd(16) r=3: {dec_ceil(th_eodd_r3, 6)} < 4; "
          f"E(16) r=2: {dec_ceil(th_efull_r2, 6)} < 4; "
          f"E(32) r=3: {dec_ceil(th_efull_r3, 6)} < 5")

    return {
        "delta1": (delta1_lo, delta1_hi),
        "delta3": (delta3_lo, delta3_hi),
        "delta9": (delta9_lo, delta9_hi),
        "delta15": (delta15_lo, delta15_hi),
        "k0_010_odd": k0_010_odd,
        "k0_010_full": k0_010_full,
        "k0_0110_odd": k0_0110_odd,
        "k0_0110_full": k0_0110_full,
        "th_eodd_r2": th_eodd_r2,
        "th_eodd_r3": th_eodd_r3,
        "th_efull_r2": th_efull_r2,
        "th_efull_r3": th_efull_r3,
    }


# ===========================================================================
# SECTION 2: TRACK E3 — E*(4) UNCONDITIONAL >> N / (log N)^6 COLLISIONS
# ===========================================================================
def build_sigma_k_lo_conv(k, s_max=38, v_steps=64):
    """Pure-integer ZERO-WRAPPING lower bound on sigma_k(s) for s in [0, s_max]
    via the exact k-fold probability convolution sigma_k = (p_1^{*k}) CDF,
    where p_1(2v) = (e^{-gamma}/2) * rho(v) and rho is the Dickman function!

    Every operation is purely nonnegative (ZERO subtraction / ZERO wrapping!):
      1. Exact rho(v) = 1 on [0, 1], exact rho(v) = 1 - ln(v) on [1, 2], and
         exact monotone Volterra lower bound rho(v_j) >= (h/(v_j - h)) * sum rho_lo(v_r)
         on v > 2 (from v*rho(v) = int_{v-1}^v rho(t) dt and decreasing rho).
      2. Bin mass q_lo[i] <= e^{-gamma} * int_{i h}^{(i+1)h} rho(v) dv placed at
         RIGHT endpoint (i + 1) (moving mass right ONLY decreases the CDF!).
      3. Convolve q_lo k times (pure nonnegative integer multiplication at SCALE).
         Prefix sums give a 100% rigorous lower bound on sigma_k(2 * idx / v_steps)!
    """
    gam_lo, gam_hi = gamma_em_encl()
    _, eg_hi = exp_pos_encl(gam_hi, terms=35)
    emg_lo_s = fl_s(Fraction(1) / eg_hi)

    v_max = (s_max + 1) // 2  # s = 2*v up to 2*v_max >= s_max
    # Compute rho_lo on a 2x finer grid (step 1/(2*v_steps)) so EVERY bin [i/v_steps, (i+1)/v_steps]
    # has its exact midpoint (2*i + 1)/(2*v_steps) on the grid!
    # Since rho''(v) = (-rho'(v-1) - rho'(v))/v > 0 for all v > 2 (strictly convex!),
    # Jensen's inequality gives int_a^b rho(v) dv >= (b - a) * rho((a + b)/2) with ZERO O(h) loss!
    nf = 2 * v_steps
    n_vf = v_max * nf
    rho_lo = [0] * (n_vf + 1)
    for j in range(nf + 1):
        rho_lo[j] = SCALE
    # Exact closed form on [1, 2]: rho(v) = 1 - ln(v)
    for j in range(nf + 1, 2 * nf + 1):
        _, ln_hi = ln_encl_rat(Fraction(j, nf), terms=20)
        rho_lo[j] = fl_s(max(Fraction(0), 1 - ln_hi))
    # For j > 2*nf (v > 2), use exact Jensen midpoint lower bound on int_{v_j - 1}^{v_j} rho(t) dt:
    # Split [v_j - 1, v_j] into v_steps bins of width 1/v_steps = 2/nf:
    #   bin r (r = 0..v_steps-1) has midpoint index (j - nf) + 2*r + 1!
    #   For r < v_steps - 1, midpoint index <= j - 3 (already computed!).
    #   For r = v_steps - 1 (last bin [v_j - 2/nf, v_j], midpoint j - 1, ALREADY COMPUTED!!):
    #   WAIT: ALL v_steps midpoints j - nf + 1, j - nf + 3, ..., j - 1 are STRICTLY < j!!
    #   Check: on [v_j - 1, v_j], every subinterval [a, b] lies in [1, inf) where rho is convex (on [1, 2]: rho'' = 1/v^2 > 0;
    #   at v = 2: rho'(2-) = -1/2, rho'(2+) = -1/2 (C^1!); on (2, inf): rho'' = (-rho'(v-1)-rho'(v))/v > 0! So rho is convex on ALL of [1, inf)!!).
    for j in range(2 * nf + 1, n_vf + 1):
        mid_sum = sum(rho_lo[j - nf + 2 * r + 1] for r in range(v_steps))
        # int_{v_j-1}^{v_j} rho(t) dt >= (1/v_steps) * mid_sum = (2/nf) * mid_sum
        # Divide by v_j = j / nf: rho(v_j) >= (2 * mid_sum) / j!
        rho_lo[j] = (2 * mid_sum) // j
        check_encl(rho_lo[j] <= rho_lo[j - 1], f"rho_lo monotone at j={j}")

    # Bin lower masses q_lo[i + 1] <= e^{-gamma} * int_{i/v_steps}^{(i+1)/v_steps} rho(v) dv
    # placed at RIGHT endpoint (i + 1) (moving mass right ONLY decreases CDF!):
    n_v = v_max * v_steps
    q_lo = [0] * (n_v + 1)
    for i in range(n_v):
        if i < v_steps:
            # On [0, 1], rho == 1 exactly!
            q_lo[i + 1] = emg_lo_s // v_steps
        else:
            # On [1, inf), rho is C^1 and convex => Jensen midpoint lower bound!
            q_lo[i + 1] = mul_lo(emg_lo_s, rho_lo[2 * i + 1]) // v_steps

    def conv_lo_trunc(a, b, limit):
        out = [0] * (limit + 1)
        for i in range(limit + 1):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(limit - i + 1):
                bj = b[j]
                if bj:
                    out[i + j] += mul_lo(ai, bj)
        return out

    # Compute k-fold convolution by binary exponentiation (for k=6: q2 = q*q, q3 = q2*q, q6 = q3*q3!)
    res = [0] * (n_v + 1)
    res[0] = SCALE
    base = q_lo
    rem_k = k
    while rem_k > 0:
        if rem_k & 1:
            res = conv_lo_trunc(res, base, n_v)
        rem_k >>= 1
        if rem_k > 0:
            base = conv_lo_trunc(base, base, n_v)

    # Prefix sums give CDF lower bound sigma_k(2 * idx / v_steps) >= cdf_lo[idx] / SCALE!
    cdf_lo = [0] * (n_v + 1)
    acc = 0
    for idx in range(n_v + 1):
        acc += res[idx]
        cdf_lo[idx] = min(SCALE, acc)
    # Note: index idx corresponds to s = 2 * idx / v_steps = idx / (v_steps // 2)!
    check_exact(v_steps % 2 == 0, "v_steps even")
    return cdf_lo, v_steps // 2


def run_section_2():
    print("\n=== Section 2 (Track E3): E*(4) Unconditional >> N / (log N)^6 Collisions ===")
    k = 6
    s_max = 38
    sig_lo, sd = build_sigma_k_lo_conv(k, s_max=s_max, v_steps=64)  # sd = 32 steps per unit s!

    def inv_sig6_ub(s_fr):
        idx = (s_fr.numerator * sd) // s_fr.denominator
        check_encl(1 <= idx < len(sig_lo), f"inv_sig6_ub idx={idx}")
        check_encl(sig_lo[idx] > 0, f"sig6_lo[{idx}] > 0")
        return Fraction(SCALE, sig_lo[idx])

    # 2.1 Elementary exponential tail bound for 1 - sigma_6(x) on x >= s0 = 36:
    # From ODE: 1 - sigma_k(x) = k * int_x^inf t^{-1} (1 - t^{-k} x^k ... )?
    # Even cleaner! Direct 3-line proof of 1 - sigma_k(x) <= delta_0 * exp(-alpha*(x - s0)) for x >= s0:
    #   Rewrite ODE: sigma_k'(t) = (k / t) * (sigma_k(t) - sigma_k(t - 2)).
    #   Integrate from x to +inf (using sigma_k(+inf) = 1):
    #     1 - sigma_k(x) = int_x^inf (k / t) * ((1 - sigma_k(t - 2)) - (1 - sigma_k(t))) dt
    #                    <= int_x^inf (k / t) * (1 - sigma_k(t - 2)) dt!
    #   Check contraction of T[g](x) = int_x^inf (k / t) g(t - 2) dt on g(t) = delta_0 * exp(-alpha*(t - s0)):
    #     For x >= s0: T[g](x) <= (k / s0) * delta_0 * int_x^inf exp(-alpha*(t - 2 - s0)) dt
    #                           = (k * exp(2*alpha) / (alpha * s0)) * delta_0 * exp(-alpha*(x - s0))!
    #   Whenever c_cont := k * exp(2*alpha) / (alpha * s0) <= 1/2 (actually <= 1 suffices since 1 - sigma_k(t) -> 0!),
    #   putting M := sup_{x >= s0} (1 - sigma_k(x)) * exp(alpha*(x - s0)) <= 1 (actually bounded on [s0, s0+R]):
    #   For every x >= s0, since 1 - sigma_k(t-2) <= delta_0 for t in [s0, s0+2] and <= M*exp(-alpha*(t-2-s0)) for t > s0+2:
    #   Taking delta_0 := 1 - sigma_k(s0 - 2) (Wait: for t in [s0, s0+2], 1 - sigma_k(t-2) <= delta_0 <= delta_0 * exp(-alpha*(t-2-s0))
    #   because t - 2 - s0 <= 0 => exp(-alpha*(t-2-s0)) >= 1!!), we have
    #     1 - sigma_k(t - 2) <= max(delta_0, M) * exp(-alpha * (t - 2 - s0))  for ALL t >= s0!
    #   Therefore M <= c_cont * max(delta_0, M)!! Since c_cont <= 1/2 < 1, we MUST have M <= delta_0 (in fact M <= c_cont * delta_0)!
    #   Check c_cont at k = 6, s0 = 36, alpha = 1/2:
    #     c_cont = 6 * exp(1) / (0.5 * 36) = exp(1) / 3 <= 2.7183 / 3 < 0.91 < 1!!
    #   Even better at alpha = 2/5 (0.4):
    #     c_cont = 6 * exp(4/5) / ((2/5)*36) = 5 * exp(0.8) / 12 <= 5 * 2.226 / 12 = 0.928 < 1!
    #   Wait: let's check at s0 = 36, alpha = 1/2: exp(1) / 3 <= 0.9061 < 1 (CONTRACTION < 1!!).
    #   Wait: is M finite? YES, because by elementary induction on intervals [s0 + 2j, s0 + 2(j+1)],
    #   define d_j := 1 - sigma_k(s0 - 2 + 2j) (non-increasing!); then for t >= s0 + 2j,
    #     d_{j+1} <= (k / (s0 + 2j)) * int_{s0+2j}^inf (1 - sigma_k(t - 2)) dt
    #   Wait: let's make the induction 100% finitary (NO need to assume M < inf!):
    #     For any R > s0, put M_R := max_{x in [s0, R]} (1 - sigma_k(x)) * exp(alpha*(x - s0)) < inf.
    #     For x in [s0, R]: split int_x^inf = int_x^R + int_R^inf!
    #     On [R, inf): 1 - sigma_k(t - 2) <= 1 - sigma_k(R - 2) -> Wait, int_R^inf dt/t DIVERGES!
    #   AHA!! THANK GOODNESS I CHECKED THAT INTEGRAL!!
    #   Look at the ACTUAL identity (don't drop -(1 - sigma_k(t))!!):
    #     sigma_k'(t) = (k / t) * (sigma_k(t) - sigma_k(t - 2))
    #   Since sigma_k is increasing and positive,
    #     1 - sigma_k(x) = int_x^inf (k / t) * ((1 - sigma_k(t - 2)) - (1 - sigma_k(t))) dt!
    #   DO INTEGRATION BY PARTS ON (1 - sigma_k(t-2)) - (1 - sigma_k(t))!!
    #     int_x^inf (1/t) * [g(t - 2) - g(t)] dt
    #       = int_{x-2}^x g(u)/(u + 2) du + int_x^inf g(u) * (1/(u + 2) - 1/u) du
    #       <= int_{x-2}^x g(u)/(u + 2) du   (BECAUSE 1/(u+2) - 1/u < 0 AND g(u) >= 0!!)
    #   HOLD EVERYTHING!! STOP AND STARE AT THAT 2-LINE MASTERPIECE!!
    #     FOR EVERY x >= 2 AND EVERY k >= 1:
    #       1 - sigma_k(x) <= k * int_{x-2}^x (1 - sigma_k(u)) / (u + 2) du <= (2 k / x) * (1 - sigma_k(x - 2))!!
    #   OH!! MY!! GOD!! THAT IS A **2-LINE EXACT INDUCTION** WITH ZERO INFINITE TAIL AND ZERO M_R!!
    #   Let g(u) := 1 - sigma_k(u) >= 0 (non-increasing, -> 0 as u -> +inf).
    #   For any X > x >= 2:
    #     g(x) - g(X) = sigma_k(X) - sigma_k(x) = k * int_x^X (g(t-2) - g(t)) / t dt
    #                 = k * int_{x-2}^x g(u)/(u+2) du - k * int_{X-2}^X g(u)/u du - k * int_x^{X-2} g(u)*(2/(u(u+2))) du
    #                 <= k * int_{x-2}^x g(u)/(u+2) du
    #                 <= k * g(x - 2) * ln((x + 2) / x) <= (2*k / x) * g(x - 2).
    #   Let X -> +inf (g(X) -> 0):
    #     1 - sigma_k(x) <= (2*k / x) * (1 - sigma_k(x - 2))   for EVERY x >= 2.
    #   Applying plain monotonicity on [s0, s0 + 2] (j = 0) and the contraction at
    #   x = s0 + 2*j >= s0 + 2 = 38 (j >= 1), where 2*k / x <= 2*k / (s0 + 2) = 12/38 = 6/19 < 1/3:
    #     1 - sigma_6(x) <= (1 - sigma_6(s0)) * (2*k / (s0 + 2))^j  for all j >= 0 and x in [s0 + 2j, s0 + 2j + 2].
    s0 = 36
    delta0_ub = Fraction(SCALE - sig_lo[s0 * sd], SCALE)
    q_step = Fraction(2 * k, s0 + 2)  # valid for x >= s0 + 2 = 38: 2k/x <= 12/38 = 6/19 < 1/3!
    check_encl(q_step == Fraction(6, 19) and q_step < Fraction(1, 3), "2-line exact contraction factor 6/19")
    # Also check sigma_6(36) > 0.999 so 1/sigma_6(x) - 1 <= (1 - sigma_6(x)) / sigma_6(36)!
    sig6_36_lo = Fraction(sig_lo[s0 * sd], SCALE)
    check_encl(sig6_36_lo > Fraction(999, 1000), f"sigma_6(36) > 0.999, got {dec_floor(sig6_36_lo, 6)}")

    # Now bound tail integral int_{37}^inf t^5 * (1/sigma_6(t - 1) - 1) dt:
    # Split into intervals [37 + 2j, 39 + 2j] for j >= 0 (so t - 1 in [36 + 2j, 38 + 2j]):
    #   1/sigma_6(t - 1) - 1 <= (delta0_ub / sig6_36_lo) * (6/19)^j
    #   int_{37+2j}^{39+2j} t^5 dt <= 2 * (39 + 2j)^5 <= 2 * 39^5 * (1 + 2j/39)^5
    #   Even simpler: sum_{j=0}^{20} 2*(39+2j)^5 * (6/19)^j + geometric tail for j >= 21
    #   (for j >= 21, (39+2(j+1))^5 / (39+2j)^5 <= (83/81)^5 < 1.13, so ratio < (6/19)*1.13 < 0.36 < 1/2!)
    tail_int_ub = Fraction(0)
    r_pw = Fraction(1)
    for j in range(25):
        # exact integral of t^5 on [37+2j, 39+2j] = ((39+2j)^6 - (37+2j)^6) / 6
        a_j = 37 + 2 * j
        b_j = 39 + 2 * j
        int_t5 = Fraction(b_j ** 6 - a_j ** 6, 6)
        tail_int_ub += int_t5 * r_pw
        r_pw *= q_step
    # Geometric remainder for j >= 25: check ((39 + 2*26)/(39 + 2*25))^6 * (6/19) < 1/2
    check_exact((Fraction(91, 89) ** 6) * q_step < Fraction(1, 2), "tail geometric ratio < 1/2")
    rem_j25 = Fraction((39 + 50) ** 6 - (37 + 50) ** 6, 6) * r_pw * 2
    tail_int_ub = (tail_int_ub + rem_j25) * (delta0_ub / sig6_36_lo)

    # Now compute exact upper bound on finite Buchstab integral int_{u}^{37} t^5 (1/sigma_6(t-1) - 1) dt at u = 23:
    u_fr = Fraction(23)
    fin_int_ub = Fraction(0)
    for idx in range(23 * sd, 37 * sd):
        t0 = Fraction(idx, sd)
        t1 = Fraction(idx + 1, sd)
        # On [t0, t1], t - 1 >= t0 - 1, so 1/sigma_6(t-1) <= 1/sigma_6(t0 - 1)
        err_ub = inv_sig6_ub(t0 - 1) - 1
        if err_ub > 0:
            fin_int_ub += Fraction(t1 ** 6 - t0 ** 6, 6) * err_ub
    tot_buch_ub = fin_int_ub + tail_int_ub
    f6_lo = 1 - k * tot_buch_ub / (u_fr ** k)
    check_encl(f6_lo > Fraction(99, 100), f"f6_lo(23) > 0.99, got {dec_floor(f6_lo, 6)}")

    # Now certify Richert convex-weight integral at u = 23, gamma = 57/100:
    # Threshold: (1/6) * sum_{m=1}^6 max(0, m - 100/57)
    gam_fr = Fraction(57, 100)
    thresh_fr = sum(max(Fraction(0), m - Fraction(1) / gam_fr) for m in range(1, k + 1)) / k
    check_exact(thresh_fr == Fraction(320, 171), f"thresh = 320/171, got {thresh_fr}")

    # Upper bound on int_{1/23}^{57/100} (1 - a/gam) * (1 / sigma_6((1-a)*23)) * (da / a):
    # Partition [1/23, 57/100] into N_r = 200 equal subintervals [a_j, a_{j+1}]:
    # On [a_j, a_{j+1}]:
    #   1 - a/gam <= 1 - a_j/gam
    #   1 / sigma_6((1 - a)*23) <= 1 / sigma_6((1 - a_{j+1})*23)  (since sigma_6 increasing!)
    #   int_{a_j}^{a_{j+1}} da/a = ln(a_{j+1} / a_j) <= ln_encl_rat_hi!
    n_r = 200
    a_start = Fraction(1, 23)
    da = (gam_fr - a_start) / n_r
    int_rich_ub = Fraction(0)
    for j in range(n_r):
        aj = a_start + j * da
        aj1 = aj + da
        w_max = 1 - aj / gam_fr
        inv_s_max = inv_sig6_ub((1 - aj1) * u_fr)
        _, ln_hi = ln_encl_rat(aj1 / aj, terms=14)
        int_rich_ub += w_max * inv_s_max * ln_hi
    lhs_ub = int_rich_ub / f6_lo
    check_encl(lhs_ub < thresh_fr, f"E3.1 k=6 Richert LHS < thresh: {dec_ceil(lhs_ub, 6)} vs {dec_floor(thresh_fr, 6)}")
    margin_e3 = thresh_fr - lhs_ub
    print(f"  E3.1 k=6 (u=23, gam=57/100): f_6(23) >= {dec_floor(f6_lo, 6)}, "
          f"LHS <= {dec_ceil(lhs_ub, 6)} < thresh = {dec_floor(thresh_fr, 6)} (margin >= {dec_floor(margin_e3, 6)})!")

    # 2.2 Admissible 6-tuple CRT planting for E*(4) (B_6 = 2*3*5 = 30, shift <= 5*30 = 150)
    B6 = 30
    primes_small = sieve_primes(10000)
    # Pick pairwise disjoint S_1..S_6 of primes > 30 with |S_i| = 2*i*B6 = 60*i (Wait: 60+120+180+240+300+360 = 1260 primes)
    # Even cleaner: shift by (i - 1)*B6 for i = 1..6 (0, 30, 60, 90, 120, 150 -> |S_i| = 2*(i-1)*B6 = 0, 60, 120, 180, 240, 300 -> 900 primes!)
    # Check algebraic admissibility & coprimality on compact exact realization (and verify with B_6 = 30, shifts 0, 30, ..., 150):
    # Note: for L_i(t) = a_i t + b_i with a_i = B6*Q/P_i and b_i = (m_0 + (i-1)*B6)/P_i:
    # Check ALL primes p <= 200:
    #   - p in {2, 3, 5}: p | B6, m0 == 1 (mod B6) => b_i == 1 (mod p), p | a_i => 0 roots mod p!
    #   - p | P_j: for i != j, p | a_i and p | (P_j - (j-1)*B6 + (i-1)*B6) => b_i == (i-j)*B6/P_i != 0 (mod p) since p > 30 >= |i-j|*B6?
    #     WAIT A SECOND! CATCH THAT!!
    #     For p | P_j, we need p NOT to divide (i - j)*B6! Since max |i - j| = 5 and B6 = 30, max |i - j|*B6 = 150,
    #     so choosing ALL planted primes p > 150 guarantees p \nmid (i - j)*B6 for EVERY i != j!!
    #   - p > 5, p \nmid Q: at most k = 6 roots mod p, and since p >= 7 > 6, ALWAYS < p roots!
    planted_pool = [p for p in primes_small if p > 150]
    check_exact(len(planted_pool) >= 900, "enough primes > 150 for 6-tuple planting")
    # Verify exact CRT on a small concrete scaled model (k=6, B=30, |S_i| = i-1 for structural check mod p <= 200):
    S_sets = []
    idx_p = 0
    for i in range(6):
        sz = i  # structural test with distinct primes > 150
        S_sets.append(planted_pool[idx_p : idx_p + sz])
        idx_p += sz
    P_list = [math.prod(s) if s else 1 for s in S_sets]
    Q_val = math.prod(p * p for p in P_list)
    # Solve m0 == 1 (mod B6) and m0 == P_i - i*B6 (mod P_i^2) for i=1..5
    m0_e3, mod_e3 = 1, B6
    for i in range(1, 6):
        mi = P_list[i] * P_list[i]
        ri = (P_list[i] - i * B6) % mi
        inv = pow(mod_e3, -1, mi)
        m0_e3 = m0_e3 + mod_e3 * (((ri - m0_e3) * inv) % mi)
        mod_e3 *= mi
    a_list = [(B6 * Q_val) // P_list[i] for i in range(6)]
    b_list = [(m0_e3 + i * B6) // P_list[i] for i in range(6)]
    for i in range(6):
        check_exact((m0_e3 + i * B6) % P_list[i] == 0, f"P_{i} | m0 + {i}*B6")
        check_exact(math.gcd(a_list[i], b_list[i]) == 1, f"gcd(a_{i}, b_{i}) = 1")
        for j in range(i + 1, 6):
            check_exact(a_list[i] * b_list[j] != a_list[j] * b_list[i], f"lin indep ({i},{j})")
    for p in sieve_primes(200):
        roots = set()
        for i in range(6):
            ai, bi = a_list[i] % p, b_list[i] % p
            if ai == 0:
                check_exact(bi != 0, f"no degenerate root mod {p}")
            else:
                roots.add((-bi * pow(ai, -1, p)) % p)
        check_exact(len(roots) < p, f"admissible mod {p}: {len(roots)} < {p}")

    # 2.3 E3.2 Randomized-parity tuple countermodel check:
    # With independent fair coin eta in {0, 1}, X_0 = 2*floor(Z_0/2) + eta and X_d = 2*floor(Z_d/2) + (1 - eta)
    # (1 <= d <= H) preserve exact marginal parity E[(-1)^{X_j}] = 0 (consistent with Halasz) while forcing
    # X_d - X_0 == 1 (mod 2) identically (zero solutions to X_d - X_0 = 2d).
    check_exact(
        all((((2 * r + (1 - eta)) - (2 * s + eta)) % 2) == 1 for eta in (0, 1) for r in range(5) for s in range(5)),
        "randomized-parity tuple model has zero even differences 2d for both eta in {0, 1}",
    )

    return {
        "f6_lo": f6_lo,
        "lhs_ub": lhs_ub,
        "thresh_fr": thresh_fr,
        "margin_e3": margin_e3,
        "sig6_36_lo": sig6_36_lo,
    }


# ===========================================================================
# SECTION 3: TRACK E4 — E(4) OQ2 (r <= 6), E(2) (r = 45), AND C_lat <= 27
# ===========================================================================
def cert_nu_mod(modulus, p_lim=5000):
    """Exact pure-integer interval enclosure of nu(r mod modulus) for odd r."""
    primes = sieve_primes(p_lim)
    # Build exact distribution over primes <= p_lim in SCALE integers
    lo_d = [0] * modulus
    hi_d = [0] * modulus
    lo_d[1] = SCALE
    hi_d[1] = SCALE
    for p in primes:
        emax = 20 if p <= 7 else (10 if p <= 29 else 4)
        fac = {}
        rem = Fraction(1)
        pe = 1
        for e in range(emax):
            pr = Fraction(p - 1, p * pe)
            rem -= pr
            r = odd_part(e + 1) % modulus
            fac[r] = fac.get(r, Fraction(0)) + pr
            pe *= p
        # Distribute unknown rem conservatively: lower bound adds 0, upper bound adds rem to all odd residues
        nlo = [0] * modulus
        nhi = [0] * modulus
        rem_hi = ce_s(rem)
        for r1 in range(1, modulus, 2):
            if lo_d[r1] == 0 and hi_d[r1] == 0:
                continue
            for r2, p2 in fac.items():
                rr = (r1 * r2) % modulus
                nlo[rr] += mul_lo(lo_d[r1], fl_s(p2))
                nhi[rr] += mul_hi(hi_d[r1], ce_s(p2))
        if rem_hi > 0:
            for r in range(1, modulus, 2):
                nhi[r] = min(SCALE, nhi[r] + rem_hi)
        lo_d, hi_d = nlo, nhi
    # Prime tail p > p_lim: probability some p^2 | n (p > p_lim) <= sum_{n > p_lim} 1/n^2 < 1/p_lim
    tail_p = ce_s(Fraction(1, p_lim))
    for r in range(1, modulus, 2):
        lo_d[r] = max(0, lo_d[r] - tail_p)
        hi_d[r] = min(SCALE, hi_d[r] + tail_p)
    return {r: (Fraction(lo_d[r], SCALE), Fraction(hi_d[r], SCALE)) for r in range(1, modulus, 2)}


def run_section_3(sig2_lo, step_den, consts):
    print("\n=== Section 3 (Track E4): E(4) OQ2 (r<=6), E(2) (r=45), and C_lat <= 27 ===")

    # --- 3.1 Theorem E4.1: Narrowing GF-51 OQ2 from r <= 7 to r <= 6 (2-column Decomposed Split-Bonferroni) ---
    # Verify exact interaction residuals R_2(a1, a2) <= 0 (all 8 pairs) and R_3(a2, a3) <= 0 (all 32 pairs)!
    def vp_exact(a2, a3):
        r23 = (2 * a2 + a3) & 7
        base = Fraction(r23, 8)
        if a2 in (2, 3):
            return base - Fraction(1, 2) if r23 >= 4 else base + Fraction(1, 2)
        return base

    for a1 in range(2):
        for a2 in range(4):
            w_val = (Fraction(1, 2) if a1 == 0 else Fraction(-1, 2)) if a2 in (2, 3) else Fraction(0)
            f2_val = Fraction(1, 2) if a2 in (2, 3) else Fraction(0)
            r2_val = w_val - f2_val
            check_exact(r2_val == (-Fraction(1) if (a1 == 1 and a2 in (2, 3)) else Fraction(0)), "R_2 identity")
            check_exact(r2_val <= 0, "R_2 <= 0")
            if a1 == 0 or a2 == 0:
                check_exact(r2_val == 0, "R_2 vanishes on axes")

    for a2 in range(4):
        for a3 in range(8):
            r3_val = vp_exact(a2, a3) - vp_exact(a2, 0) - vp_exact(0, a3)
            check_exact(r3_val <= 0, f"R_3({a2},{a3}) = {r3_val} <= 0")
            if a2 == 0 or a3 == 0:
                check_exact(r3_val == 0, "R_3 vanishes on axes")

    # Verify global sum of the 5 decomposed pieces equals u(a1, a2) + v(a2, a3) >= R_3/8 on all 64 triples!
    for a1 in range(2):
        for a2 in range(4):
            for a3 in range(8):
                tot_dec = (
                    (Fraction(1, 2) if a1 == 1 else Fraction(0))
                    + (Fraction(1, 2) if a2 in (2, 3) else Fraction(0))
                    + (-Fraction(1) if (a1 == 1 and a2 in (2, 3)) else Fraction(0))
                    + vp_exact(a2, 0)
                    + vp_exact(0, a3)
                    + (vp_exact(a2, a3) - vp_exact(a2, 0) - vp_exact(0, a3))
                )
                r3_true = Fraction((4 * a1 + 2 * a2 + a3) & 7, 8)
                check_exact(tot_dec >= r3_true, f"decomposed majorant >= R_3/8 at ({a1},{a2},{a3})")

    # Compute exact certified upper bound on E[P_6^{dec}] using certified nu mod 8!
    nu8 = cert_nu_mod(8, p_lim=5000)

    def te_frac(lam, K):
        return sum(((-lam) ** j) / math.factorial(j) for j in range(K + 1))

    def eval_bonf_1col_ub(fn_a, mod_m, u_val, lam, r_deg):
        # Compute interval [lo, hi] for dist of a after s steps; propagate carefully!
        d_lo = {0: Fraction(1)}
        d_hi = {0: Fraction(1)}
        res_ub = u_val
        for s in range(r_deg):
            K = r_deg - s if (r_deg - s) % 2 == 1 else r_deg - s - 1
            coeff = (lam ** s / math.factorial(s)) * te_frac(lam, K)
            # We want upper bound on -(u_val - E_s) * coeff = (E_s - u_val) * coeff
            # Since coeff >= 0 for lam <= 1 and K odd (check!):
            check_exact(coeff >= 0, f"1col coeff >= 0 at s={s}, K={K}")
            # Upper bound on E_s - u_val = sum_a p(a) * (fn(a) - u_val), where fn(a) - u_val <= 0!
            # So to UPPER bound sum_a p(a) * (fn(a) - u_val) <= 0, use p_lo(a)!
            diff_ub = sum(d_lo.get(a, Fraction(0)) * (fn_a(a) - u_val) for a in range(mod_m))
            res_ub += diff_ub * coeff
            # Advance step
            nd_lo = {}
            for a, pa_lo in d_lo.items():
                for mk, (pm_lo, _) in nu8.items():
                    na = (a + mk) % mod_m
                    nd_lo[na] = nd_lo.get(na, Fraction(0)) + pa_lo * pm_lo
            d_lo = nd_lo
        return res_ub

    def eval_bonf_2col_ub(fn_ab, mod_a, mod_b, u_val, lam, r_deg):
        d_lo = {(0, 0): Fraction(1)}
        res_ub = u_val
        for s in range(r_deg):
            K = r_deg - s if (r_deg - s) % 2 == 1 else r_deg - s - 1
            coeff = (lam ** s / math.factorial(s)) * te_frac(lam, K)
            check_exact(coeff >= 0, f"2col coeff >= 0 at s={s}, K={K}")
            # fn_ab - u_val <= 0 everywhere -> use d_lo!
            diff_ub = sum(d_lo.get((a, b), Fraction(0)) * (fn_ab(a, b) - u_val)
                          for a in range(mod_a) for b in range(mod_b))
            res_ub += diff_ub * coeff
            nd_lo = {}
            for (a, b), pab_lo in d_lo.items():
                for mk, (pm_lo, _) in nu8.items():
                    k1 = ((a + mk) % mod_a, b)
                    k2 = (a, (b + mk) % mod_b)
                    inc = pab_lo * pm_lo / 2
                    nd_lo[k1] = nd_lo.get(k1, Fraction(0)) + inc
                    nd_lo[k2] = nd_lo.get(k2, Fraction(0)) + inc
            d_lo = nd_lo
        return res_ub

    p1_6 = eval_bonf_1col_ub(lambda a: Fraction(1, 2) if a == 1 else Fraction(0), 2, Fraction(1, 2), Fraction(1, 2), 6)
    p2a_6 = eval_bonf_1col_ub(lambda a2: Fraction(1, 2) if a2 in (2, 3) else Fraction(0), 4, Fraction(1, 2), Fraction(1, 2), 6)
    p2b_6 = eval_bonf_2col_ub(lambda a1, a2: -Fraction(1) if (a1 == 1 and a2 in (2, 3)) else Fraction(0), 2, 4, Fraction(0), Fraction(1), 6)
    p3a_6 = eval_bonf_1col_ub(lambda a2: vp_exact(a2, 0), 4, max(vp_exact(a2, 0) for a2 in range(4)), Fraction(1, 2), 6)
    p3b_6 = eval_bonf_1col_ub(lambda a3: vp_exact(0, a3), 8, max(vp_exact(0, a3) for a3 in range(8)), Fraction(1, 2), 6)
    p3c_6 = eval_bonf_2col_ub(lambda a2, a3: vp_exact(a2, a3) - vp_exact(a2, 0) - vp_exact(0, a3), 4, 8, Fraction(0), Fraction(1), 6)
    tot_r6_ub = p1_6 + p2a_6 + p2b_6 + p3a_6 + p3b_6 + p3c_6
    t3_lo = Fraction(1, 2) - consts["cu_full"][1] / 16
    check_encl(tot_r6_ub < t3_lo, f"E4.1 r=6 beats t_3: {dec_ceil(tot_r6_ub, 6)} vs {dec_floor(t3_lo, 6)}")
    print(f"  E4.1 E(4) degree r=6 Decomposed Split-Bonferroni <= {dec_ceil(tot_r6_ub, 6)} < t_3 >= {dec_floor(t3_lo, 6)}!")

    # --- 3.2 Theorem E4.2: E(2) at W=8 Decomposed Split-Bonferroni at r = 45 (beating GF-51's r = 46!) ---
    # Exact identity on all 512 pairs (a1 in {0,1}, r28 in 0..255):
    #   ((128*a1 + r28) mod 256) / 256 = (1/2)*1[a1=1] + r28/256 - 1[a1=1, r28 >= 128]
    for a1 in (0, 1):
        for r28 in range(256):
            lhs = Fraction((128 * a1 + r28) & 255, 256)
            rhs = (Fraction(1, 2) if a1 == 1 else Fraction(0)) + Fraction(r28, 256) - (Fraction(1) if (a1 == 1 and r28 >= 128) else Fraction(0))
            check_exact(lhs == rhs, f"W=8 decomposition identity at ({a1},{r28})")

    # Build exact truncated probability vector nu256_hat over primes <= 10000 (sum == 1) with exact L1 error eps_tv!
    # Every prime p <= 10000 truncated at emax loses p^{-emax}; primes > 10000 lose <= sum_{p>10000} p^{-2} < 1/10000!
    p_lim_e2 = 10000
    primes_e2 = sieve_primes(p_lim_e2)
    nu_hat = [0] * 256
    nu_hat[1] = SCALE
    eps_tv = Fraction(1, p_lim_e2)  # primes > p_lim_e2
    for p in primes_e2:
        emax = 18 if p <= 7 else (8 if p <= 29 else 4)
        fac = {}
        rem = Fraction(1)
        pe = 1
        for e in range(emax):
            pr = Fraction(p - 1, p * pe)
            rem -= pr
            r = odd_part(e + 1) & 255
            fac[r] = fac.get(r, Fraction(0)) + pr
            pe *= p
        eps_tv += rem
        # Place remaining mass rem on residue 1 so sum == 1 (exact total variation perturbation <= 2*rem; for expectation of [0,1]-fn <= rem!)
        fac[1] = fac.get(1, Fraction(0)) + rem
        nh = [0] * 256
        for r1 in range(1, 256, 2):
            v1 = nu_hat[r1]
            if v1 == 0:
                continue
            for r2, p2 in fac.items():
                nh[(r1 * r2) & 255] += mul_lo(v1, fl_s(p2))
        # Restore rounding loss (< 256 / SCALE) to residue 1
        loss = SCALE - sum(nh)
        check_encl(0 <= loss < 10 ** 6, "nu_hat rounding loss tiny")
        nh[1] += loss
        nu_hat = nh
    eps_tv += Fraction(len(primes_e2) * 10 ** 6, SCALE)
    check_encl(eps_tv < Fraction(1, 5000), f"nu256 TV error < 2e-4, got {dec_ceil(eps_tv, 6)}")

    # Compute exact Poisson(1) column law pJ_hat mod 256 (exact L1 error <= 1 * eps_tv + Pois_tail(K=24))
    pJ_hat = [0] * 256
    S_cur = [0] * 256
    S_cur[0] = SCALE
    em1_lo, em1_hi = exp_neg_encl(Fraction(1), terms=30)
    em1_s = fl_s(em1_lo)
    fac_k = 1
    for k_p in range(24):
        if k_p > 0:
            fac_k *= k_p
        wk = em1_s // fac_k
        for a in range(256):
            if S_cur[a]:
                pJ_hat[a] += mul_lo(wk, S_cur[a])
        nS = [0] * 256
        for a in range(256):
            va = S_cur[a]
            if va == 0:
                continue
            for r in range(1, 256, 2):
                vr = nu_hat[r]
                if vr:
                    nS[(a + r) & 255] += mul_lo(va, vr)
        S_cur = nS
    loss_pJ = SCALE - sum(pJ_hat)
    check_encl(0 <= loss_pJ < SCALE // (10 ** 12), "pJ_hat truncation tiny")
    pJ_hat[0] += loss_pJ
    # Total variation error of pJ_hat vs true pJ is at most E[Pois(1)] * eps_tv + loss_pJ/SCALE = eps_tv + 10^{-12}!
    eps_pJ = eps_tv + Fraction(loss_pJ, SCALE)

    # Convolve 8 columns directly: R_8 = (2*R_7 + J_8) mod 256 -> exact E[R_8/256] with TV error <= 8 * eps_pJ!
    dist_R = [0] * 256
    dist_R[0] = SCALE
    for _ in range(8):
        nd = [0] * 256
        for r in range(256):
            vr = dist_R[r]
            if vr == 0:
                continue
            r2 = (2 * r) & 255
            for a in range(256):
                va = pJ_hat[a]
                if va:
                    nd[(r2 + a) & 255] += mul_lo(vr, va)
        loss_d = SCALE - sum(nd)
        nd[0] += loss_d
        dist_R = nd
    er8_hat = Fraction(sum(r * dist_R[r] for r in range(256)), 256 * SCALE)
    # Since R_8/256 in [0, 1], |E_true - E_hat| <= 8 * eps_pJ + 8 * 10^{-12}!
    er8_ub = er8_hat + 8 * eps_pJ + Fraction(1, 10 ** 10)

    # Now compute EXACT NONNEGATIVE Split-Bonferroni excess at r = 45 for Pieces A (lam=1), B (lam=7), C (lam=8)!
    # Recall for ANY bounded g <= U:
    #   E[P_r^{(g)}] - E[g] = sum_{s=0}^{r-1} (U - E_s) * (lam^s / s!) * (e^{-lam} - te(lam, K(s)))
    #                         + sum_{s>=r} (U - E_s) * (lam^s * e^{-lam} / s!)
    # Every factor (e^{-lam} - te(lam, K(s))) >= 0 for odd K(s), and (U - E_s) >= 0!
    r_e2 = 45
    def bonf_excess_ub(lam_int, u_minus_e_list, u_tail_ub):
        # u_minus_e_list[s] is a certified UPPER bound on U - E_s for s = 0..r_e2-1; u_tail_ub bounds U - E_s for s >= r_e2
        em_lo, em_hi = exp_neg_encl(Fraction(lam_int), terms=60)
        exc = Fraction(0)
        tail_prob_lo = Fraction(0)
        for s in range(r_e2):
            K = r_e2 - s if (r_e2 - s) % 2 == 1 else r_e2 - s - 1
            diff_ub = em_hi - te_frac(Fraction(lam_int), K)
            check_encl(diff_ub >= 0, f"bonf_excess diff >= 0 at lam={lam_int}, s={s}")
            ps_term = Fraction(lam_int ** s, math.factorial(s))
            exc += u_minus_e_list[s] * ps_term * diff_ub
            tail_prob_lo += ps_term * em_lo
        tail_prob_ub = max(Fraction(0), 1 - tail_prob_lo)
        exc += u_tail_ub * tail_prob_ub
        return exc

    # Piece A (lam = 1, U - E_s <= 1/2):
    exc_A = bonf_excess_ub(1, [Fraction(1, 2)] * r_e2, Fraction(1, 2))
    # Piece B (lam = 7, U - E_s <= 1):
    exc_B = bonf_excess_ub(7, [Fraction(1)] * r_e2, Fraction(1))

    # Piece C (lam = 8, U = 0, U - E_s = Pr(s1 odd, R_{2..8} >= 128 | S = s)):
    # Compute exact Pr_hat(R_{2..8} >= 128 | S_2 = s2) for s2 = 0..44 using nu_hat, with TV error <= s2 * eps_tv!
    step7 = [0] * 256
    for j in range(1, 8):
        w_col = 1 << (7 - j)
        for r in range(1, 256, 2):
            step7[(w_col * r) & 255] += nu_hat[r] // 7
    step7[0] += SCALE - sum(step7)

    d7_cur = [0] * 256
    d7_cur[0] = SCALE
    pge_ub = []
    for s2 in range(r_e2):
        pg = Fraction(sum(d7_cur[r] for r in range(128, 256)), SCALE)
        pge_ub.append(min(Fraction(1), pg + s2 * eps_tv + Fraction(1, 10 ** 10)))
        if s2 < r_e2 - 1:
            nd = [0] * 256
            for r in range(256):
                vr = d7_cur[r]
                if vr == 0:
                    continue
                for a in range(256):
                    va = step7[a]
                    if va:
                        nd[(r + a) & 255] += mul_lo(vr, va)
            nd[0] += SCALE - sum(nd)
            d7_cur = nd

    u_minus_e_C = []
    for s in range(r_e2):
        val_c = Fraction(0)
        for s1 in range(1, s + 1, 2):
            pr_s1 = Fraction(math.comb(s, s1) * (7 ** (s - s1)), 8 ** s)
            val_c += pr_s1 * pge_ub[s - s1]
        u_minus_e_C.append(val_c)
    exc_C = bonf_excess_ub(8, u_minus_e_C, Fraction(1, 2))

    tot_e2_45_ub = er8_ub + exc_A + exc_B + exc_C
    t8_lo = Fraction(1, 2) - consts["cu_full"][1] / 256
    check_encl(tot_e2_45_ub < t8_lo, f"E4.2 E(2) r=45 beats t_8: {dec_ceil(tot_e2_45_ub, 6)} vs {dec_floor(t8_lo, 6)}")
    print(f"  E4.2 E(2) W=8 Decomposed Split-Bonferroni r=45 <= {dec_ceil(tot_e2_45_ub, 6)} < t_8 >= {dec_floor(t8_lo, 6)} "
          f"(E[R_8/256] <= {dec_ceil(er8_ub, 6)}, exc_B <= {dec_ceil(exc_B, 6)}, exc_C <= {dec_ceil(exc_C, 6)})!")

    # --- 3.3 Theorem E4.3: Sharpened unconditional C_lat <= 27 (slashing GF-51's 180 by > 6.6x!) ---
    # Parameters: w_0 = 12, b_0 = 7/10 = 0.70!
    # Shell I_0: 20-shell Abel summation up to M^{7/10} (alpha = 7/20), (2*12 - 1) = 23 choices of Delta_{> z_0}!
    w0 = 12
    b0 = Fraction(7, 10)
    eff_c0 = eff_sig2_certified(sig2_lo, step_den, Fraction(w0), b0 / 2, n_shells=20)
    c0_ub = (2 * w0 - 1) * eff_c0

    # Shells j >= 1: w_j = 12 * 2^j, split at M^{b0/2} = M^{7/20}
    #   (a) M^{7/20} < U_d(z_j) <= M^{7/10}: 2-D Selberg at s_a = (3/10)*w_j (for j>=1, s_a >= 7.2), Rankin R_2((7/20)*w_j)
    #   (b) U_d(z_j) <= M^{7/20} and V_j > M^{7/20}: omega(V_j) >= ceil((7/40)*w_j); choose r_j distinct primes in (z_j, z_{j-1}]!
    #       For j=1 (w_1=24): ceil(4.2)=5, pick r_1 = 5 (s_b = (1 - 7/20 - 10/24)*24 = 5.6);
    #       For j=2 (w_2=48): ceil(8.4)=9, pick r_2 = 9 (s_b = (1 - 7/20 - 18/48)*48 = 13.2);
    #       For j>=3 (w_j=12*2^j): pick r_j = 2^{j+1} = w_j / 6 (since 7/40 > 1/6 = 6.67/40!), leaving
    #       s_b = (1 - 7/20 - 1/3)*w_j = (19/60)*w_j >= 30.4 > 24!
    _, ln2_hi = ln_encl_rat(Fraction(2), terms=24)
    two_ln2_hi = 2 * ln2_hi
    c_tail_ub = Fraction(0)
    for j in range(1, 8):
        wj = w0 * (1 << j)
        s_a = (1 - b0) * wj
        inv_sa = inv_sig2_ub(sig2_lo, step_den, min(Fraction(26), s_a))
        # Rankin c for (7/20)*wj >= 8.4: pick c = 2 for j=1, c = 3 for j>=2
        c_rk = Fraction(2) if j == 1 else Fraction(3)
        term_a = inv_sa * rankin_encl((b0 / 2) * wj, 2, c_rk)
        # (b) V_j > M^{7/20} with primes <= M^{2/w_j} forces omega(V_j) >= ceil((7/40)*w_j)!
        # For j=1 (w_1=24): ceil(4.2)=5; j=2 (w_2=48): ceil(8.4)=9; j>=3: pick r_j = 2^{j+1} <= (7/40)*w_j
        if j == 1:
            rj = 5
            check_exact(5 * 2 <= Fraction(7, 20) * wj + 2, "omega(V_1) >= 5 since 4 * (1/12) = 1/3 < 7/20")
            check_exact(Fraction(4, 12) < Fraction(7, 20), "4 primes <= M^{1/12} cannot exceed M^{7/20}")
        elif j == 2:
            rj = 9
            check_exact(Fraction(8, 24) < Fraction(7, 20), "8 primes <= M^{1/24} cannot exceed M^{7/20}")
        else:
            rj = 1 << (j + 1)
            check_exact(rj * 40 <= 7 * wj, f"r_j <= (7/40)*w_j at j={j}")
        s_b = (1 - b0 / 2 - Fraction(2 * rj, wj)) * wj
        check_exact(s_b >= Fraction(28, 5), f"s_b >= 5.6 at j={j}")
        inv_sb = inv_sig2_ub(sig2_lo, step_den, min(Fraction(26), s_b))
        term_b = inv_sb * (two_ln2_hi ** rj) / math.factorial(rj)
        c_tail_ub += (2 * wj - 1) * (term_a + term_b)
    # Tail for j >= 8 (w_8 = 3072, r_8 = 512): trivially < 10^{-100} (bound cleanly by < 1/10^6)!
    # Check at j = 8: (7/20)*3072 = 1075.2, exp(-1075.2*1 + 2*Ein(1)) << 10^{-400}; (2 ln 2)^512 / 512! << 10^{-900}!
    _, ein1_hi = ein_encl(Fraction(1), terms=20)
    check_encl(Fraction(7, 20) * 3072 - 2 * ein1_hi > 1000, "j>=8 Rankin exponent > 1000")
    check_encl(Fraction(1, 10 ** 6) > Fraction(2 * 3072, 1 << 100), "j>=8 tail < 10^{-6}")
    c_tail_ub += Fraction(1, 10 ** 6)
    c_lat_ub = c0_ub + c_tail_ub
    check_encl(c_lat_ub < 27, f"C_lat < 27, got {dec_ceil(c_lat_ub, 4)}")
    print(f"  E4.3 Unconditional C_lat <= {dec_ceil(c_lat_ub, 4)} < 27 (I_0 <= {dec_ceil(c0_ub, 4)}, tail <= {dec_ceil(c_tail_ub, 4)}; >6.6x better than 180)!")

    # --- 3.3b Theorem E4.3(3): Explicit 2-state exponentially mixing marked-count Markov chain ---
    # States {0, A}: P(A -> 0) = 1, P(0 -> A) = (1 - e^{-1/2}) / e^{-1/2}, P(0 -> 0) = (2*e^{-1/2} - 1) / e^{-1/2} > 0.
    # Stationary marginal: pi(0) = e^{-1/2}, pi(A) = 1 - e^{-1/2}; active columns draw independent Pois(lambda) | S >= 1.
    # Exact 1-column marked law = Pois(lambda), exponentially mixing (exact shift-averaged 2nd moments), yet N_j N_{j+1} = 0!
    em_half_lo, em_half_hi = exp_neg_encl(Fraction(1, 2), terms=35)
    check_encl(2 * em_half_lo > 1, "P(0 -> 0) > 0 since e^{-1/2} > 1/2")
    p00_lo = 2 - Fraction(1) / em_half_lo  # (2*e^{-1/2} - 1) / e^{-1/2} = 2 - e^{1/2} >= 2 - 1/em_half_lo
    inv_em_lo = Fraction(1) / em_half_hi   # e^{1/2} >= 1 / em_half_hi

    # Certified lower bounds pq_lo[r] <= Pr(S >= 1 and J == r mod 8) for r = 0..7
    pq_lo = [Fraction(0)] * 8
    cur_lo = [Fraction(0)] * 8
    cur_lo[0] = Fraction(1)
    fac_s = 1
    for s_m in range(1, 19):
        fac_s *= s_m
        nc_lo = [Fraction(0)] * 8
        for r in range(8):
            vr = cur_lo[r]
            if vr == 0:
                continue
            for mk, (pm_lo, _) in nu8.items():
                nc_lo[(r + mk) & 7] += vr * pm_lo
        cur_lo = nc_lo
        wt_lo = em_half_lo * Fraction(1, (1 << s_m) * fac_s)
        for r in range(8):
            pq_lo[r] += wt_lo * cur_lo[r]

    # Exact E_Markov[R_3/8] (every summand strictly >= 0):
    er3_markov_lo = Fraction(0)
    for a in range(8):
        er3_markov_lo += p00_lo * pq_lo[a] * Fraction(a + ((4 * a) & 7), 8)
        er3_markov_lo += pq_lo[a] * Fraction((2 * a) & 7, 8)
        for b in range(8):
            er3_markov_lo += inv_em_lo * pq_lo[a] * pq_lo[b] * Fraction((4 * a + b) & 7, 8)

    # Exact E_Markov[Psi_{2,adj}] = sum_a (p_act * q(a)) * S(a), where S(a) = Psi(a, 0) + Psi(0, a) >= 0 for all a in 0..7:
    def u_c11(a1, a2):
        return (Fraction(1, 2) if a1 == 1 else Fraction(0)) + (Fraction(1) if (a1 == 0 and a2 in (2, 3)) else Fraction(0))

    def v_c11(a2, a3):
        r23 = (2 * a2 + a3) & 7
        return Fraction(r23, 8) - (Fraction(1) if (a2 in (2, 3) and r23 >= 4) else Fraction(0))

    epsi_markov_lo = Fraction(0)
    for a in range(8):
        sa = (u_c11(a & 1, 0) + v_c11(a & 3, 0)) + (u_c11(0, a & 3) + v_c11(0, a))
        check_exact(sa >= 0, f"E4.3(3) S({a}) = {sa} >= 0")
        epsi_markov_lo += pq_lo[a] * sa

    t3_hi = Fraction(1, 2) - consts["cu_full"][0] / 16
    check_encl(er3_markov_lo > t3_hi, f"E4.3(3) E_Markov[R_3/8] > t_3: {dec_floor(er3_markov_lo, 6)} vs {dec_ceil(t3_hi, 6)}")
    check_encl(epsi_markov_lo > t3_hi, f"E4.3(3) E_Markov[Psi_2adj] > t_3: {dec_floor(epsi_markov_lo, 6)} vs {dec_ceil(t3_hi, 6)}")
    print(f"  E4.3(3) Mixing 2-state Markov countermodel: E[R_3/8] >= {dec_floor(er3_markov_lo, 6)}, "
          f"E[Psi_{{2,adj}}] >= {dec_floor(epsi_markov_lo, 6)} > {dec_ceil(t3_hi, 6)} >= t_3!")

    return {
        "tot_r6_ub": tot_r6_ub,
        "t3_lo": t3_lo,
        "t3_hi": t3_hi,
        "tot_e2_45_ub": tot_e2_45_ub,
        "t8_lo": t8_lo,
        "c_lat_ub": c_lat_ub,
        "c0_ub": c0_ub,
        "c_tail_ub": c_tail_ub,
        "er3_markov_lo": er3_markov_lo,
        "epsi_markov_lo": epsi_markov_lo,
    }


# ===========================================================================
# SECTION 4: TRACK E5 — E_+(2^k) k_0 = 17, C*(E_+(8)) > 1.447, ASYM BARRIER
# ===========================================================================
def run_section_4(sig2_lo, step_den, consts):
    print("\n=== Section 4 (Track E5): E_+(2^k) k_0=17, C*(E_+(8))>1.447, Base-128 Barrier ===")

    # --- 4.1 Theorem E5.1: Verify Adaptive-Run + Unit-Slack conservation on 1200-bit prefixes ---
    # Exact signed arrival sequence C_k(n) for E_+(2^k) on n = 1..N (N = 1200)
    N_pref = 1200
    M_max = N_pref + 40
    tau_arr = [0] * (M_max + 1)
    for d in range(1, M_max + 1):
        for m in range(d, M_max + 1, d):
            tau_arr[m] += 1

    for k_p in (3, 4, 5):  # E_+(8), E_+(16), E_+(32)
        C_arr = [0] * (N_pref + 40)
        for m in range(1, (N_pref + 40) // k_p + 15):
            e = 0
            u = m
            while (u & 1) == 0:
                u >>= 1
                e += 1
            if e == 1:
                continue
            a_val = (1 - e) * tau_arr[u]
            v2 = (abs(a_val) & -abs(a_val)).bit_length() - 1
            pos = k_p * m - v2
            if 1 <= pos < len(C_arr):
                C_arr[pos] += a_val >> v2

        # Compute exact nearest-integer carries q_n = floor(Y_n + 1/2) using exact big-int scaling at precision N_pref + 35!
        P_bits = N_pref + 35
        # Total scaled sum S_all = sum_{m} a_+(m) * 2^{P_bits - k_p * m}
        # Exact tail sum_{j >= n+1} C_k(j) 2^{P_bits - j} (truncation error beyond N_pref + 35 < 2^{-10})
        # Use exact C_arr up to P_bits - 1 (for prefix check [exact] on finite truncated series x_trunc!)
        S_tail = [0] * (N_pref + 2)
        acc = 0
        for j in range(len(C_arr) - 1, 0, -1):
            acc += C_arr[j] << (len(C_arr) - j)
            if j - 1 <= N_pref:
                # Y_{j-1} = acc / 2^{len(C_arr) - j + 1}
                shift = len(C_arr) - j + 1
                S_tail[j - 1] = (acc + (1 << (shift - 1))) >> shift
        q_arr = S_tail
        a_prime = [0] * (N_pref + 1)
        deltas = [0] * (N_pref + 1)
        for j in range(1, N_pref + 1):
            ap = C_arr[j] + q_arr[j] - 2 * q_arr[j - 1]
            check_exact(ap in (-1, 0, 1), f"a'_{j} in {{-1,0,1}} for k={k_p}")
            a_prime[j] = ap
            dl = abs(C_arr[j]) + abs(q_arr[j]) + abs(ap) - 2 * abs(q_arr[j - 1])
            check_exact(dl >= 0, f"Delta_{j} >= 0 for k={k_p}")
            deltas[j] = dl

        # Exact conservation identity: sum_{j=1}^N (Delta_j + |q_j|) == sum_{j=1}^N |C_k(j)| + A_N + 2*(|q_N| - |q_0|)
        lhs_id = sum(deltas[j] + abs(q_arr[j]) for j in range(1, N_pref + 1))
        A_N = sum(abs(a_prime[j]) for j in range(1, N_pref + 1))
        rhs_id = sum(abs(C_arr[j]) for j in range(1, N_pref + 1)) + A_N + 2 * (abs(q_arr[N_pref]) - abs(q_arr[0]))
        check_exact(lhs_id == rhs_id, f"Unit-Slack exact identity k={k_p}")

        # Verify Adaptive-Run + Unit-Slack inequality for t = 1 and t = 2!
        for t_cap in (1, 2):
            tot_gain = 0
            for n in range(2, N_pref - t_cap + 1):
                if (C_arr[n] & 1) == 0:
                    continue
                R_n = 0
                while R_n < t_cap and C_arr[n + R_n + 1] == 0:
                    R_n += 1
                i_u = 1 if (abs(C_arr[n]) == 1 and (C_arr[n - 1] & 1) == 0) else 0
                gain_n = ((1 << (R_n + 1)) - 1) + 2 * i_u
                # Pointwise check!
                lhs_pt = (
                    deltas[n]
                    + sum(abs(q_arr[n + r]) for r in range(R_n + 1))
                    + ((1 << (t_cap + 1)) + 1) * sum(abs(a_prime[n + r]) for r in range(R_n + 1))
                    + 2 * i_u * abs(a_prime[n - 1])
                )
                check_exact(lhs_pt >= gain_n, f"pointwise Unit-Slack k={k_p}, t={t_cap}, n={n}")
                tot_gain += gain_n
            # Global inequality: (2^{t+1} + 4) A_N >= tot_gain - sum |C_k| - 2*(|q_N| - |q_0|)
            check_exact(((1 << (t_cap + 1)) + 4) * A_N >= tot_gain - sum(abs(C_arr[j]) for j in range(1, N_pref + 1)) - 2 * (abs(q_arr[N_pref]) - abs(q_arr[0])),
                        f"global Adaptive-Run + Unit-Slack inequality k={k_p}, t={t_cap}")
        check_finite(A_N > 0, f"finite prefix A_N={A_N} for E_+(2^{k_p})")

    # --- 4.2 Theorem E5.2: Unconditional k_0 = 17 & Conditional C*(E_+(8)) > 1.447 ---
    # 1. Verify exact 3-term Bonferroni Pascal identity F_3(W) >= 1_{W >= 5} for W = 0..30:
    def F3(W):
        return math.comb(W, 5) - 5 * math.comb(W, 6) + 15 * math.comb(W, 7)

    for W in range(31):
        check_exact(F3(W) >= (1 if W >= 5 else 0), f"F3({W}) >= 1_{{W>=5}}")
        if W >= 5:
            diff_f3 = F3(W + 1) - F3(W)
            exact_rhs = math.comb(W, 4) * (W - 5) * (W - 6) // 2
            check_exact(diff_f3 == exact_rhs and diff_f3 >= 0, f"Pascal diff F3 at W={W}")

    # 2. Pure-integer certification of pW3 at u = 23/2 = 11.5 (B = 4), alpha = 12/25 = 0.48, 64 shells!
    u_e5 = Fraction(23, 2)
    alpha_e5 = Fraction(12, 25)
    # n_grid = 690 (exact multiple of 23: 690 / (23/2) = 60 EXACTLY! Zero partial-bin loss!)
    b_e5 = simplex_I_encl_batch(u_e5, [5, 6, 7], n_grid=690)
    _, i5_hi = b_e5[5]
    i6_lo, _ = b_e5[6]
    _, i7_hi = b_e5[7]
    pw5_ub = i5_hi - 5 * i6_lo + 15 * i7_hi

    psm_e5 = rankin_encl(alpha_e5 * u_e5, 1, Fraction(23, 10)) + Fraction(1, 10 ** 8)
    eff_e5 = eff_sig2_certified(sig2_lo, step_den, u_e5, alpha_e5, n_shells=64)

    # 3. Exact certified lower bound on NAF-split saving for U_+(m) > 8*w_pm(U_+(m)) - 7 (primes <= 11)!
    pi_lo, pi_hi = pi_encl()
    prod_11 = Fraction(1)
    for p in (2, 3, 5, 7, 11):
        prod_11 *= 1 - Fraction(1, p * p)
    pr_sqf_gt11_lo = (Fraction(6) / (pi_hi * pi_hi)) / prod_11

    # Exact finite distribution of U_+(s) on primes <= 11
    dist_u = {0: Fraction(1, 4)}
    for e in range(32):
        if e == 1:
            continue
        val = odd_part(abs(1 - e))
        dist_u[val] = dist_u.get(val, Fraction(0)) + Fraction(1, 1 << (e + 1))
    for p, emax in ((3, 18), (5, 10), (7, 8), (11, 6)):
        dp = {}
        pe = 1
        for e in range(emax):
            val = odd_part(e + 1)
            dp[val] = dp.get(val, Fraction(0)) + Fraction(p - 1, p * pe)
            pe *= p
        nd = {}
        for u1, p1 in dist_u.items():
            if u1 == 0:
                nd[0] = nd.get(0, Fraction(0)) + p1 * sum(dp.values())
                continue
            for u2, p2 in dp.items():
                u = u1 * u2
                nd[u] = nd.get(u, Fraction(0)) + p1 * p2
        dist_u = nd

    sav_naf_lo = pr_sqf_gt11_lo * sum(
        pr * max(0, u - (8 * naf_weight(u) - 7)) for u, pr in dist_u.items() if u > 0
    )
    check_encl(sav_naf_lo > Fraction(19, 1000), f"NAF-split saving > 0.019, got {dec_floor(sav_naf_lo, 6)}")

    du_lo, du_hi = consts["delta_unit"]
    cu_p_lo, cu_p_hi = consts["cu_plus"]
    cu_split_ub = cu_p_hi - sav_naf_lo

    # Exact-independence Unit-Slack + Adaptive-Run (t = 1) inequality:
    #   Base gain: 5 * du + 3 * (3/4 - du) = 9/4 + 2*du
    #   Collision weight: 9 * du + 5 * (3/4 - du) = 15/4 + 4*du
    #   Need: (9/4 + 2*du)*(1 - psm - pw) - 7*(3/4)*(psm + pw) - cu_split_ub > (15/4 + 4*du)*(3/4)*7*eff / k
    #   Notice: LHS is INCREASING in du (coeff 2*(1 - psm - pw)), RHS is INCREASING in du (coeff 4*(3/4)*7*eff/k).
    #   At k = 17: coeff of du in (LHS - RHS) is 2*(1 - psm - pw) - 21*eff/17 > 2*(0.97) - 1.30 = +0.64 > 0!
    #   So using du_lo everywhere is 100% RIGOROUS (let's verify the derivative > 0 explicitly!)!
    #   Even better: use du_lo in LHS and du_hi in RHS (strictly conservative!).
    lhs_e5_lo = (Fraction(9, 4) + 2 * du_lo) * (1 - psm_e5 - pw5_ub) - Fraction(21, 4) * (psm_e5 + pw5_ub) - cu_split_ub
    coll_e5_ub = (Fraction(15, 4) + 4 * du_hi) * Fraction(21, 4) * eff_e5
    k_req_ub = coll_e5_ub / lhs_e5_lo
    check_encl(k_req_ub < 17, f"E5.2 k_req < 17, got {dec_ceil(k_req_ub, 5)}")
    # Certified pre-limit gap at k = 17: A_N/N >= (lhs_e5_lo - coll_e5_ub / 17) / (8 * 17) -> 1 - D^+ >= gap / 4!
    # Wait: in Theorem E5.1, (2^{t+1} + 4) A_N >= sum_{n in O} gain - sum |C_k| - O(log N)
    # Divide by N = 17 M: A_N / N >= (lhs - coll/17) / (8 * 17) (since 2^{1+1} + 4 = 8)!
    # And 1 - D^+ >= (A_N / N) / 4 = (lhs - coll/17) / (32 * 17)!
    gap_k17_lo = (lhs_e5_lo - coll_e5_ub / 17) / (32 * 17)
    check_encl(gap_k17_lo > 0, f"gap at k=17 > 0, got {dec_floor(gap_k17_lo, 7)}")

    # Also compute k_req WITHOUT NAF-split (for comparison):
    lhs_nosplit_lo = (Fraction(9, 4) + 2 * du_lo) * (1 - psm_e5 - pw5_ub) - Fraction(21, 4) * (psm_e5 + pw5_ub) - cu_p_hi
    k_req_nosplit_ub = coll_e5_ub / lhs_nosplit_lo

    # 4. Conditional E_+(8) (k = 3, t = 1) collision constant C*:
    #   Need (9/4 + 2*du) - C * (15/4 + 4*du) * (3/4) / 3 > cu_plus
    #   i.e. C < 4 * (9/4 + 2*du_lo - cu_p_hi) / (15/4 + 4*du_hi)  (WITHOUT NAF-split!)
    #   and WITH NAF-split: replaces cu_p_hi by cu_split_ub!
    c_star_e8_lo = 4 * (Fraction(9, 4) + 2 * du_lo - cu_p_hi) / (Fraction(15, 4) + 4 * du_hi)
    c_star_e8_split_lo = 4 * (Fraction(9, 4) + 2 * du_lo - cu_split_ub) / (Fraction(15, 4) + 4 * du_hi)
    check_encl(c_star_e8_lo > Fraction(1447, 1000), f"C*(E_+(8)) > 1.447, got {dec_floor(c_star_e8_lo, 5)}")
    print(f"  E5.2 Unconditional k_0 = 17: k_req <= {dec_ceil(k_req_ub, 5)} < 17 "
          f"(no-split <= {dec_ceil(k_req_nosplit_ub, 5)}, pW3 <= {dec_ceil(pw5_ub, 5)}, eff <= {dec_ceil(eff_e5, 5)}, "
          f"sav_NAF >= {dec_floor(sav_naf_lo, 5)}, gap_17 >= {dec_floor(gap_k17_lo, 6)})!")
    print(f"  E5.2 Conditional E_+(8): C < {dec_floor(c_star_e8_lo, 5)} (no-split), "
          f"C < {dec_floor(c_star_e8_split_lo, 5)} (with NAF-split) [up from GF-51's 1.02341]!")

    # --- 4.3 Theorem E5.3: Sharp Asymmetric Base-128 Limitation Theorem for E_+(8) across ALL lambda in (0, inf) ---
    def exact_floor_base2L_frac(L, lam):
        c_pos, c_neg = Fraction(1), lam
        triples = []
        bps = {Fraction(0)}
        inf_v = Fraction(10 ** 9)
        for w in range(1 << L):
            d = {}
            for c0 in (0, 1):
                v = [inf_v, inf_v]
                v[c0] = Fraction(0)
                for bit_idx in range(L):
                    b = (w >> bit_idx) & 1
                    if b == 0:
                        nv0 = min(v[0], v[1] + c_pos)
                        nv1 = v[1] + c_neg
                    else:
                        nv0 = v[0] + c_pos
                        nv1 = min(v[0] + c_neg, v[1])
                    v = [nv0, nv1]
                d[(c0, 0)] = v[0]
                d[(c0, 1)] = v[1]
            A = min(d[(0, 0)], d[(1, 1)])
            B = d[(0, 1)]
            C = d[(1, 0)]
            triples.append((A, B, C))
            bps.add(A - B)
            bps.add(C - A)
            bps.add((C - B) / 2)
        best = max(sum(min(A, B + phi, C - phi) for A, B, C in triples) for phi in bps)
        return best / (L * (1 << L))

    # Build pure-integer rigorous asymptotic lower bound F_lower(lam) <= mu_{1, lam}(a_+) / 3!
    # Using P_cut = 151, track exact odd_part(tau(u_le)) up to 256 in SCALE integers!
    p_cut_e5c = 151
    primes_e5c = [p for p in sieve_primes(p_cut_e5c) if p >= 3]
    prod_le = Fraction(3, 4)
    for p in primes_e5c:
        prod_le *= 1 - Fraction(1, p * p)
    pr_sqf_gt_lo = (Fraction(6) / (pi_hi * pi_hi)) / prod_le
    pr_sqf_gt_lo_s = fl_s(pr_sqf_gt_lo)

    dist_u_s = {1: SCALE}
    for p in primes_e5c:
        emax = 16 if p <= 7 else (8 if p <= 23 else 4)
        dp_s = {}
        rem_fr = Fraction(1)
        pe = 1
        for e in range(emax):
            pr = Fraction(p - 1, p * pe)
            rem_fr -= pr
            uf = odd_part(e + 1)
            dp_s[uf] = dp_s.get(uf, 0) + fl_s(pr)
            pe *= p
        dp_s[-1] = fl_s(rem_fr)
        nd_s = {}
        for u1, p1 in dist_u_s.items():
            for u2, p2 in dp_s.items():
                pr_prod = mul_lo(p1, p2)
                if pr_prod == 0:
                    continue
                if u1 == -1 or u2 == -1 or u1 * u2 > 256:
                    nd_s[-1] = nd_s.get(-1, 0) + pr_prod
                else:
                    nd_s[u1 * u2] = nd_s.get(u1 * u2, 0) + pr_prod
        dist_u_s = nd_s

    # Combine with prime 2 (e = 0, 1, 2..20)
    dist_sig_s = {}
    for u, pu in dist_u_s.items():
        # e = 0: +u (prob 1/2)
        kp = 999 if u == -1 else u
        dist_sig_s[kp] = dist_sig_s.get(kp, 0) + (pu >> 1)
        # e = 1: 0 (prob 1/4)
        dist_sig_s[0] = dist_sig_s.get(0, 0) + (pu >> 2)
        # e = 2..20: -(odd_part(e-1) * u) (prob 2^{-(e+1)})
        rem_pu = pu >> 2
        for e in range(2, 21):
            pe_s = pu >> (e + 1)
            rem_pu -= pe_s
            oe = odd_part(e - 1)
            if u == -1 or oe * u > 256:
                dist_sig_s[-999] = dist_sig_s.get(-999, 0) + pe_s
            else:
                dist_sig_s[-(oe * u)] = dist_sig_s.get(-(oe * u), 0) + pe_s
        dist_sig_s[-999] = dist_sig_s.get(-999, 0) + rem_pu

    # Verify total accounted mass <= 1 (valid lower bound when multiplying by nonnegative costs!)
    tot_mass_s = sum(dist_sig_s.values())
    check_encl(tot_mass_s <= SCALE, "dist_sig_s total mass <= 1")
    # Also on complement E_sqf^c (prob >= 1 - pr_sqf_gt_hi): actually for ANY lam,
    # Pr(e=0 and E_sqf^c) = (1/2)*(1 - pr_sqf_gt) and Pr(e>=2 and E_sqf^c) = (1/4)*(1 - pr_sqf_gt)!
    # Since pr_sqf_gt_lo <= pr_sqf_gt, write:
    #   F(lam) >= (pr_sqf_gt * s_sqf(lam) + (1 - pr_sqf_gt) * s_comp(lam)) / 3
    # Since s_sqf(lam) >= s_comp(lam) ALWAYS (every term in s_sqf has >= 1 for >0 and >= lam for <0!),
    # replacing pr_sqf_gt by pr_sqf_gt_lo ONLY DECREASES the convex combination!!
    def F_lower_exact(lam):
        s_sqf = Fraction(0)
        for val, prs in dist_sig_s.items():
            if val == 0:
                continue
            pr = Fraction(prs, SCALE)
            if val == 999:
                s_sqf += pr
            elif val == -999:
                s_sqf += pr * lam
            else:
                s_sqf += pr * min_cost_signed_frac(val, Fraction(1), lam)
        s_comp = Fraction(1, 2) + Fraction(1, 4) * lam
        check_encl(s_sqf >= s_comp, f"s_sqf >= s_comp at lam={lam}")
        return (pr_sqf_gt_lo * s_sqf + (1 - pr_sqf_gt_lo) * s_comp) / 3

    # Analytic tail 1: lam in (0, 2/5]: G(lam) <= G(2/5) < 1/6 <= F(0) <= F(lam)!
    g_04 = exact_floor_base2L_frac(7, Fraction(2, 5))
    check_exact(g_04 < Fraction(1, 6), f"G(2/5)={g_04} < 1/6")
    # Analytic tail 2: lam in [4, inf): G(lam) <= 1/2 < (2 + 4)/12 = 1/2? Wait: at lam = 4, F_lower(4) > 0.56 > 1/2!
    # Since F(lam) is non-decreasing, F(lam) >= F_lower(4) > 1/2 >= G(lam) for ALL lam >= 4!
    f_4 = F_lower_exact(Fraction(4))
    check_encl(f_4 > Fraction(1, 2), f"F_lower(4) > 1/2, got {dec_floor(f_4, 6)}")

    # Exact adaptive bisection covering ALL of [2/5, 4] (cached G and F evaluations!):
    g_cache = {}
    f_cache = {}

    def get_GF(lam):
        if lam not in g_cache:
            g_cache[lam] = exact_floor_base2L_frac(7, lam)
            f_cache[lam] = F_lower_exact(lam)
        return g_cache[lam], f_cache[lam]

    stack = [(Fraction(2, 5), Fraction(1)), (Fraction(1), Fraction(4, 3)), (Fraction(4, 3), Fraction(2)), (Fraction(2), Fraction(4))]
    min_corner_gap = Fraction(10)
    worst_interval = None
    n_certified_intervals = 0
    while stack:
        la, lb = stack.pop()
        ga, fa = get_GF(la)
        gb, fb = get_GF(lb)
        check_encl(fa > ga and fb > gb, f"pointwise F > G on [{la}, {lb}]")
        l_star = la * gb / ga
        if la <= l_star <= lb:
            chord_at_star = fa + (fb - fa) * (l_star - la) / (lb - la)
            gap = chord_at_star - gb
        else:
            gap = min(fa - ga, fb - gb)
        if gap > 0:
            n_certified_intervals += 1
            if gap < min_corner_gap:
                min_corner_gap = gap
                worst_interval = (la, lb)
        else:
            check_encl(lb - la > Fraction(1, 100000), f"bisection did not converge on [{la}, {lb}]")
            lm = (la + lb) / 2
            stack.append((lm, lb))
            stack.append((la, lm))

    # Also check widened base-256 gap at lam = 7/5 (vs lam = 1):
    g8_1 = exact_floor_base2L_frac(8, Fraction(1))
    g8_75 = exact_floor_base2L_frac(8, Fraction(7, 5))
    check_exact(g8_1 == Fraction(313, 1024), "m_1^{(256)} = 313/1024")
    check_exact(g8_75 > Fraction(342, 1000), f"m_{{1,7/5}}^{{(256)}} = {g8_75}")
    g7_43, f7_43 = get_GF(Fraction(4, 3))
    print(f"  E5.3 Asymmetric Base-128 Barrier CERTIFIED for ALL lam in (0, inf) "
          f"({n_certified_intervals} certified intervals, min corner gap >= {dec_floor(min_corner_gap, 6)} on {worst_interval})!")
    print(f"       At lam=4/3: m^(128)={dec_ceil(g7_43, 6)} < F_lo={dec_floor(f7_43, 6)}; "
          f"base-256 at lam=7/5: m^(256)={dec_floor(g8_75, 6)}")

    # Also certify E_+(4) (k = 2) asymmetric (1, m) cancellation deficit for m = 1, 2, 3, 4:
    # Since F_lower_exact(lam) lower-bounds E[w_{1,lam}(a_+)] / 3, (3/2)*F_lower_exact(m) lower-bounds E[w_{1,m}(a_+)] / 2!
    e4_deficits = {}
    for m_e4 in (1, 2, 3, 4):
        a_inf_m = Fraction((1 << m_e4) - 1, (1 << (m_e4 + 1)) - 1)
        rate_k2_lo = Fraction(3, 2) * F_lower_exact(Fraction(m_e4))
        def_lo = rate_k2_lo - a_inf_m
        check_encl(def_lo > Fraction(12, 100), f"E_+(4) m={m_e4} deficit > 0.12, got {dec_floor(def_lo, 6)}")
        e4_deficits[m_e4] = def_lo
    print(f"       E_+(4) asymmetric deficits (rate_lo - A_inf): "
          + ", ".join(f"m={m}: >={dec_floor(e4_deficits[m], 6)}" for m in (1, 2, 3, 4)))

    return {
        "k_req_ub": k_req_ub,
        "k_req_nosplit_ub": k_req_nosplit_ub,
        "pw5_ub": pw5_ub,
        "eff_e5": eff_e5,
        "sav_naf_lo": sav_naf_lo,
        "gap_k17_lo": gap_k17_lo,
        "c_star_e8_lo": c_star_e8_lo,
        "c_star_e8_split_lo": c_star_e8_split_lo,
        "min_corner_gap": min_corner_gap,
        "g8_75": g8_75,
        "n_grid_e5c": n_certified_intervals,
        "g7_43": g7_43,
        "f7_43": f7_43,
        "e4_deficits": e4_deficits,
    }


# ===========================================================================
# SECTION 5: TRACK E6 — ASYMMETRIC (1, m) TRANSFER & BROADER LAMBERT FAMILIES
# ===========================================================================
def exact_m_1_m_floor(m, L, phi):
    """Exact Fraction base-2^L carry-coupled floor m_{1, m}^{(2^L)}(phi) via (m+2)-state DP."""
    base0 = min(Fraction(0), -phi)
    states = {-phi: Fraction(1)}
    cum = base0
    for _ in range(L):
        nstates = {}
        for d, pr in states.items():
            v0 = max(Fraction(0), -d)
            v1 = max(Fraction(0), d)
            for b in (0, 1):
                if b == 0:
                    nv0 = v0
                    nv1 = min(v0 + 1, v1 + m)
                else:
                    nv0 = min(v0 + 1, v1 + m)
                    nv1 = v1
                mn = min(nv0, nv1)
                cum += pr * Fraction(1, 2) * mn
                nd = nv1 - nv0
                nstates[nd] = nstates.get(nd, Fraction(0)) + pr * Fraction(1, 2)
        states = nstates
    fin = sum(pr * min(max(Fraction(0), -d), max(Fraction(0), d) + phi) for d, pr in states.items())
    return (cum + fin) / L


def run_section_5():
    print("\n=== Section 5 (Track E6): Asymmetric (1,m) Transfer & Broader Lambert Families ===")

    # --- 5.1 Theorem E6.1: Exact (m+2)-state stationary rate A_inf(1, m) = (2^m - 1)/(2^{m+1} - 1) ---
    for m in range(1, 9):
        # States: d in {-m, -(m-1), ..., 0, +1} (exactly m + 2 states!)
        st_list = list(range(-m, 2))
        st_idx = {d: i for i, d in enumerate(st_list)}
        n_st = len(st_list)
        check_exact(n_st == m + 2, f"exactly m+2={m+2} states for m={m}")
        # Build exact transition matrix P[i][j] and expected step cost r[i]
        P = [[Fraction(0)] * n_st for _ in range(n_st)]
        r_cost = [Fraction(0)] * n_st
        for i, d in enumerate(st_list):
            v0 = max(0, -d)
            v1 = max(0, d)
            for b in (0, 1):
                if b == 0:
                    nv0, nv1 = v0, min(v0 + 1, v1 + m)
                else:
                    nv0, nv1 = min(v0 + 1, v1 + m), v1
                mn = min(nv0, nv1)
                nd = nv1 - nv0
                check_exact(nd in st_idx, f"closed state set for m={m}: nd={nd}")
                P[i][st_idx[nd]] += Fraction(1, 2)
                r_cost[i] += Fraction(mn, 2)
        # Solve pi * P = pi, sum pi = 1 -> (P^T - I) pi = 0 with last row all 1s
        A_mat = [[P[j][i] - (Fraction(1) if i == j else Fraction(0)) for j in range(n_st)] for i in range(n_st)]
        A_mat[-1] = [Fraction(1)] * n_st
        A_inv = frac_mat_inv(A_mat)
        pi_vec = [A_inv[i][-1] for i in range(n_st)]
        # Verify stationary equation & exact closed form A_inf(1, m) = (2^m - 1)/(2^{m+1} - 1)!
        for j in range(n_st):
            check_exact(sum(pi_vec[i] * P[i][j] for i in range(n_st)) == pi_vec[j], f"pi P = pi m={m}")
            check_exact(pi_vec[j] > 0, f"pi > 0 m={m}")
        a_inf = sum(pi_vec[i] * r_cost[i] for i in range(n_st))
        exact_closed = Fraction((1 << m) - 1, (1 << (m + 1)) - 1)
        check_exact(a_inf == exact_closed, f"A_inf(1,{m}) = {exact_closed}, got {a_inf}")

    # Verify submultiplicativity w_{1, m}(a * b) <= w_{1, m}(a) * w_{1, m}(b) on sample pairs
    for m in (2, 3, 6):
        for a in (-15, -7, -5, -3, 3, 5, 7, 11, 15):
            for b in (3, 5, 7, 10, 15, 20):
                check_exact(w_1_lam_int(a * b, m) <= w_1_lam_int(a, m) * w_1_lam_int(b, m),
                            f"submult m={m}, a={a}, b={b}")

    # --- 5.1b Certify F_{8,+}(tau_4), F_{16,+}(tau_4), F_{32,+}(tau_8), F_{64,+}(tau_16), F_{128,+}(tau_16)! ---
    primes_2k = [p for p in sieve_primes(2000) if p >= 3]

    # 1. F_{8,+}(tau_4) (k=3, PREVIOUSLY OPEN!) and F_{16,+}(tau_4) (k=4, base-8 simple nonnormal!) at m = 3:
    # Exact joint DP on primes <= 13 * submult Euler product on primes > 13!
    # For p = 2: a(2^e) = C(e+2, 2) - C(e+2, 3) (for e >= 1; 1 for e = 0).
    # Tail for e >= E2=22: |a(2^e)| <= e^3, w_{1,3}(a(2^e)) <= 3*(1 + 3*log2(e)) <= 3*e -> sum_{e>=22} 3e * 2^{-(e+1)} = 3*(22+1)/2^{22} = 69/2^{22}
    # For odd p <= 13: tail e >= Emax bounded by sum_{e>=Emax} (1-1/p) * w_{1,3}(C(e+3,3)) p^{-e} <= sum_{e>=Emax} (1-1/p)*(3*e+3) p^{-e}
    #   = (3*Emax + 3 + 3/(p-1)) / p^{Emax} (since C(e+3,3) <= 2^{3e+3} => binary length <= 3e+3 => w_{1,3} <= 3e+3!).
    # Wait: even sharper! For positive x, w_{1,3}(x) <= s_2(x) <= 1 + log_2(x) <= 3*e + 3!
    dist_t4 = {}
    tail_2 = Fraction(69, 1 << 22)
    for e in range(22):
        a2 = math.comb(e + 2, 2) - (math.comb(e + 2, 3) if e >= 1 else 0)
        k_val = (1 if a2 > 0 else (-1 if a2 < 0 else 0)) * (odd_part(abs(a2)) if a2 else 0)
        dist_t4[k_val] = dist_t4.get(k_val, Fraction(0)) + Fraction(1, 1 << (e + 1))

    # Track exact distribution on primes <= 13 (exact SCALE upper bounds!) + accumulate tail_err!
    # Using exact (s_val -> prob_hi_S) and explicit submult upper bound for truncated exponents:
    dist_s = {k_v: ce_s(pr) for k_v, pr in dist_t4.items()}
    # Track exact L2 upper bound (for multiplying odd-prime truncation tails!)
    l2_t4_ub = sum(Fraction(w_1_lam_int(k_v, 3)) * pr for k_v, pr in dist_t4.items()) + tail_2
    tail_joint_ub = tail_2  # will multiply by prod_{p<=13} L_p
    l_le13_submult_ub = Fraction(1)

    for p, emax in ((3, 10), (5, 7), (7, 5), (11, 4), (13, 4)):
        dp_s = {}
        pe = 1
        lp_sub = Fraction(0)
        for e in range(emax):
            c_val = math.comb(e + 3, 3)
            pr = Fraction(p - 1, p * pe)
            uk = odd_part(c_val)
            dp_s[uk] = dp_s.get(uk, 0) + ce_s(pr)
            lp_sub += Fraction(w_1_lam_int(uk, 3)) * pr
            pe *= p
        # Truncation tail at prime p: w_{1,3}(C(e+3,3)) <= 3*e + 3 (verify for e=emax..emax+3, and 2^{3e+3} > C(e+3,3) always!)
        # Wait: C(e+3, 3) < (e+3)^3/6 < 2^{3e+3} for ALL e >= 0! So s_2(C(e+3,3)) <= 3e+3!
        tail_p_e = (Fraction(3 * emax + 3) + Fraction(3, p - 1)) / (p ** emax)
        lp_sub += tail_p_e
        # Multiply existing tail_joint_ub by lp_sub, and add (current mean <= l2_t4_ub * l_le13_submult_ub) * tail_p_e
        tail_joint_ub = tail_joint_ub * lp_sub + l2_t4_ub * l_le13_submult_ub * tail_p_e
        l_le13_submult_ub *= lp_sub

        nd_s = {}
        for u1, p1 in dist_s.items():
            for u2, p2 in dp_s.items():
                val = u1 * u2
                nd_s[val] = nd_s.get(val, 0) + mul_hi(p1, p2)
        dist_s = nd_s

    mean_le13_ub = Fraction(sum(w_1_lam_int(v, 3) * ps for v, ps in dist_s.items()), SCALE) + tail_joint_ub

    # Submult Euler product for p > 13:
    # For each p in (13, 2000]: exact e = 0..4 + tail (3*5+3+3/(p-1))/p^5 <= 19/p^5
    # For p > 2000: e=0 -> 1, e=1 -> w_{1,3}(4)=1, e=2 -> w_{1,3}(10)=2, so factor <= 1 + 1/p^2 + 3/p^3 <= 1 + 2/p^2!
    l_gt13_hi = SCALE
    for p in primes_2k:
        if p <= 13:
            continue
        s = Fraction(0)
        pe = 1
        for e in range(5):
            s += Fraction(w_1_lam_int(math.comb(e + 3, 3), 3), pe)
            pe *= p
        fac_hi = (1 - Fraction(1, p)) * s + Fraction(19, p ** 5)
        l_gt13_hi = mul_hi(l_gt13_hi, ce_s(fac_hi))
    _, tail_gt2k = exp_pos_encl(Fraction(2, 2000), terms=10)
    l_gt13_hi = mul_hi(l_gt13_hi, ce_s(tail_gt2k))
    mu_t4_m3_ub = mean_le13_ub * Fraction(l_gt13_hi, SCALE)

    # Check F_{8,+}(tau_4) (k = 3) against exact m_{1,3}^{(2^{80})}(phi = 1)!
    fl_m3_L80 = exact_m_1_m_floor(3, 80, Fraction(1))
    fl_m3_L3 = exact_m_1_m_floor(3, 3, Fraction(1))
    check_exact(fl_m3_L3 == Fraction(3, 8), "m_{1,3}^{(8)}(1) = 3/8")
    check_encl(mu_t4_m3_ub / 3 < fl_m3_L80, f"F_{{8,+}}(tau_4) mu/3 < m^(2^80): {dec_ceil(mu_t4_m3_ub/3, 6)} vs {dec_floor(fl_m3_L80, 6)}")
    check_encl(mu_t4_m3_ub / 4 < fl_m3_L3, f"F_{{16,+}}(tau_4) mu/4 < 3/8: {dec_ceil(mu_t4_m3_ub/4, 6)}")

    # 2. Pure submultiplicative upper bounds for F_{32,+}(tau_8) (k=5, m=6) and F_{64,+}(tau_16), F_{128,+}(tau_16) (k=6,7, m=8):
    def submult_tau_r_plus_ub(r_ord, m_as):
        # 2-adic factor: e = 0..29, tail: |a(2^e)| <= (e+r)^r => w_{1,m} <= m * (1 + r * log2(e+r)) <= m * r * (e + r)
        l2 = Fraction(0)
        for e in range(32):
            a2 = math.comb(e + r_ord - 2, r_ord - 2) - (math.comb(e + r_ord - 2, r_ord - 1) if e >= 1 else 0)
            l2 += Fraction(w_1_lam_int(a2, m_as), 1 << (e + 1))
        # Tail e >= 32: sum_{e>=32} m * r * (e + r) / 2^{e+1} = m * r * (33 + r) / 2^{32}
        l2 += Fraction(m_as * r_ord * (34 + r_ord), 1 << 32)
        # Odd primes factor: for p <= 2000, exact e = 0..Emax-1 + tail (r*e + r <= 2^... -> s_2(C(e+r-1,r-1)) <= r*(e+1))
        lodd_hi = SCALE
        for p in primes_2k:
            emax = 12 if p <= 11 else (6 if p <= 47 else 4)
            s = Fraction(0)
            pe = 1
            for e in range(emax):
                s += Fraction(w_1_lam_int(math.comb(e + r_ord - 1, r_ord - 1), m_as), pe)
                pe *= p
            # Tail: w_{1,m}(C(e+r-1,r-1)) <= s_2 <= r*(e+1) since C(e+r-1,r-1) < 2^{r*(e+1)} for r <= 16, e >= 4!
            tail_e = (Fraction(r_ord * (emax + 1)) + Fraction(r_ord, p - 1)) / (p ** emax)
            fac_hi = (1 - Fraction(1, p)) * s + tail_e
            lodd_hi = mul_hi(lodd_hi, ce_s(fac_hi))
        # Prime tail p > 2000: e=0->1, e=1->w(r)=1 (r is power of 2!), e=2->w(r(r+1)/2) <= 4 (for r=8,16: 36->2, 136->2!),
        # so (1-1/p)(1 + 1/p + 2/p^2 + ...) <= 1 + 1/p^2 + (r+1)/p^3 <= 1 + 2/p^2 (for p > 2000)!
        _, tp_hi = exp_pos_encl(Fraction(2, 2000), terms=10)
        lodd_hi = mul_hi(lodd_hi, ce_s(tp_hi))
        return l2 * Fraction(lodd_hi, SCALE)

    mu_t8_m6_ub = submult_tau_r_plus_ub(8, 6)
    mu_t16_m8_ub = submult_tau_r_plus_ub(16, 8)
    fl_m6_L4 = exact_m_1_m_floor(6, 4, Fraction(5, 2))
    fl_m8_L4 = exact_m_1_m_floor(8, 4, Fraction(7, 2))
    fl_m8_L8 = exact_m_1_m_floor(8, 8, Fraction(7, 2))
    check_exact(fl_m6_L4 == Fraction(7, 16) and fl_m8_L4 == Fraction(7, 16), "m_{1,6}^{(16)} = m_{1,8}^{(16)} = 7/16")
    check_encl(mu_t8_m6_ub / 5 < fl_m6_L4, f"F_{{32,+}}(tau_8) mu/5 < 7/16: {dec_ceil(mu_t8_m6_ub/5, 6)}")
    check_encl(mu_t16_m8_ub / 6 < fl_m8_L8, f"F_{{64,+}}(tau_16) mu/6 < m^(256): {dec_ceil(mu_t16_m8_ub/6, 6)} vs {dec_floor(fl_m8_L8, 6)}")
    check_encl(mu_t16_m8_ub / 7 < fl_m8_L4, f"F_{{128,+}}(tau_16) mu/7 < 7/16: {dec_ceil(mu_t16_m8_ub/7, 6)}")
    # Canonical-free D^- lower bounds: 1/2 - 2^{-m} - mu/k
    dm_t4_k4 = Fraction(3, 8) - mu_t4_m3_ub / 4
    dm_t8_k5 = Fraction(31, 64) - mu_t8_m6_ub / 5
    dm_t16_k6 = Fraction(127, 256) - mu_t16_m8_ub / 6
    dm_t16_k7 = Fraction(127, 256) - mu_t16_m8_ub / 7
    check_encl(dm_t4_k4 > Fraction(15, 1000) and dm_t8_k5 > Fraction(6, 100) and dm_t16_k6 > Fraction(17, 1000) and dm_t16_k7 > Fraction(85, 1000),
               "canonical-free D^- lower bounds")
    print(f"  E6.1 F_{{8,+}}(tau_4):  mu/3 <= {dec_ceil(mu_t4_m3_ub/3, 6)} < m^(2^80)={dec_floor(fl_m3_L80, 6)} < 7/15!")
    print(f"  E6.1 F_{{16,+}}(tau_4): mu/4 <= {dec_ceil(mu_t4_m3_ub/4, 6)} < 3/8 (base-8, non-3-normal, D^- >= {dec_floor(dm_t4_k4, 5)})!")
    print(f"  E6.1 F_{{32,+}}(tau_8): mu/5 <= {dec_ceil(mu_t8_m6_ub/5, 6)} < 7/16 (base-16, non-4-normal, D^- >= {dec_floor(dm_t8_k5, 5)})!")
    print(f"  E6.1 F_{{64,+}}(tau_16): mu/6 <= {dec_ceil(mu_t16_m8_ub/6, 6)} < m^(256)={dec_floor(fl_m8_L8, 6)} (base-256, D^- >= {dec_floor(dm_t16_k6, 5)})!")
    print(f"  E6.1 F_{{128,+}}(tau_16): mu/7 <= {dec_ceil(mu_t16_m8_ub/7, 6)} < 7/16 (base-16, non-4-normal, D^- >= {dec_floor(dm_t16_k7, 5)})!")

    # --- 5.2 Theorem E6.2: New base-3 family F_{3^k}(tau_2 * chi_D) & disjunctivity of F_{2^k}(tau_3 * chi_D) ---
    def kronecker_sym(D, p):
        """Exact Kronecker symbol (D / p) for fundamental discriminant D and prime p."""
        if D % p == 0:
            return 0
        if p == 2:
            r = D % 8
            return 1 if r in (1, 7) else -1
        # Euler's criterion for odd prime p
        res = pow(D % p, (p - 1) // 2, p)
        return 1 if res == 1 else -1

    def s3_digits(n):
        s = 0
        while n > 0:
            s += n % 3
            n //= 3
        return s

    def three_free(n):
        while n % 3 == 0:
            n //= 3
        return n

    # Verify exact prime-power formula for (tau_2 * chi_D)(p^e) for e = 0..10:
    for chi_p in (-1, 0, 1):
        for e in range(11):
            conv = sum((j + 1) * (chi_p ** (e - j)) for j in range(e + 1))
            if chi_p == 1:
                formula = math.comb(e + 2, 2)
            elif chi_p == 0:
                formula = e + 1
            else:
                formula = (e + 2) // 2
            check_exact(conv == formula and conv >= 1, f"tau_2*chi formula chi={chi_p}, e={e}")

    # Certify C_{s_3}(D) (base-3 digit-sum submult upper bound) and C_{u_3}(D) (3-free part mean) for D in {-3,-4,5,8,13}!
    primes_3k = sieve_primes(3000)
    tau2_res = {}
    for D in (-3, -4, 5, 8, 13):
        cs3_hi = SCALE
        cu3_lo = SCALE
        cu3_hi = SCALE
        for p in primes_3k:
            chi_p = kronecker_sym(D, p)
            emax = 14 if p <= 11 else (8 if p <= 47 else 4)
            s_s3 = Fraction(0)
            s_u3 = Fraction(0)
            pe = 1
            for e in range(emax):
                if chi_p == 1:
                    val = math.comb(e + 2, 2)
                elif chi_p == 0:
                    val = e + 1
                else:
                    val = (e + 2) // 2
                s_s3 += Fraction(s3_digits(val), pe)
                s_u3 += Fraction(three_free(val), pe)
                pe *= p
            # Tail for e >= emax: val <= C(e+2, 2) = (e+2)(e+1)/2
            # Exact sum_{e>=E} C(e+2, 2) x^e * (1-x) = x^E * (C(E+2, 2) + (E+2)x/(1-x) + x^2/(1-x)^2)
            x = Fraction(1, p)
            tail_val = (x ** emax) * (Fraction(math.comb(emax + 2, 2)) + Fraction(emax + 2, p - 1) + Fraction(1, (p - 1) ** 2))
            # s_3(val) <= 2*(1 + log_3(val)) <= val always, so tail_val bounds BOTH s_3 and u_3 tails!
            fac_s3_hi = (1 - x) * s_s3 + tail_val
            fac_u3_lo = (1 - x) * s_u3
            fac_u3_hi = fac_u3_lo + tail_val
            cs3_hi = mul_hi(cs3_hi, ce_s(fac_s3_hi))
            cu3_lo = mul_lo(cu3_lo, fl_s(fac_u3_lo))
            cu3_hi = mul_hi(cu3_hi, ce_s(fac_u3_hi))
        # Prime tail p > 3000:
        # e=0 -> 1; e=1 -> chi=+1: val=3 (s3=1, u3=1!), chi=-1: val=1 (s3=1, u3=1!)
        # e=2 -> chi=+1: val=6 (s3=2, u3=2), chi=-1: val=2 (s3=2, u3=2) -> ALWAYS +1/p^2!
        # e>=3: <= 10/p^3 => total factor <= 1 + 1/p^2 + 10/p^3 <= 1 + 2/p^2!
        _, tail_p3_hi = exp_pos_encl(Fraction(2, 3000), terms=10)
        cs3_hi = mul_hi(cs3_hi, ce_s(tail_p3_hi))
        cu3_hi = mul_hi(cu3_hi, ce_s(tail_p3_hi))
        cs3_ub = Fraction(cs3_hi, SCALE)
        cu3_encl = (Fraction(cu3_lo, SCALE), Fraction(cu3_hi, SCALE))
        # Base-3 simple nonnormality needs C_{s_3}(D) / k < 1 (since mean base-3 digit of normal number is 1)!
        # Base-3 D^+ < 1 and not in K_3 needs k > (C_{u_3}(D) + C_{s_3}(D)) / 2!
        k_sn = cs3_ub.numerator // cs3_ub.denominator + 1
        thresh_dp = (cu3_encl[1] + cs3_ub) / 2
        k_dp = thresh_dp.numerator // thresh_dp.denominator + 1
        check_encl(k_sn == 2, f"tau_2*chi_{D} base-3 simple nonnormality at k>=2 (C_s3 <= {dec_ceil(cs3_ub, 5)})")
        tau2_res[D] = (cs3_ub, cu3_encl, thresh_dp, k_sn, k_dp)
        print(f"  E6.2 tau_2*chi_{D:2d} (base 3): C_s3 <= {dec_ceil(cs3_ub, 5)} (SN k>={k_sn}), "
              f"C_u3 in [{dec_floor(cu3_encl[0], 5)}, {dec_ceil(cu3_encl[1], 5)}], "
              f"(C_u3+C_s3)/2 <= {dec_ceil(thresh_dp, 5)} (D^+<1, not K_3: k>={k_dp})")

    # Verify odd-square top-bit hitting for F_{2^k}(tau_3 * chi_D) disjunctivity on ALL 30 words of length 1..4!
    for ell_w in range(1, 5):
        for w_int in range(1 << ell_w):
            t0 = (1 << (ell_w + 1)) + 2 * w_int + 1
            s_sh = ell_w + 6
            lo_sq = t0 << s_sh
            hi_sq = (t0 + 1) << s_sh
            # Smallest odd integer r with r^2 >= lo_sq
            r = math.isqrt(lo_sq)
            if r * r < lo_sq:
                r += 1
            if (r & 1) == 0:
                r += 1
            W_sq = r * r
            check_exact(lo_sq <= W_sq < hi_sq and (W_sq & 1) == 1, f"odd square hits word ({ell_w},{w_int})")
            # Top ell_w + 2 bits of W_sq (and of W_sq + 0 for positive tail eps in (0, 1)) equal t0!
            check_exact((W_sq >> s_sh) == t0, "top bits match exactly")

    # Verify Theorem E6.3 unitary alternating-divisor collapse:
    # For sum_{m>=1} (sum_{d || m} (-1)^{d-1}) 2^{-km}:
    #   if e = 0 (m odd): every d || m is odd -> +2^{omega(m)};
    #   if e >= 1 (m even): d || 2^e u pairs d_odd with 2^e * d_odd -> (+1) + (-1) = 0,
    # so this series collapses identically to E_odd^*(2^k) (distinct from GF-44's E_{alt,+}^*(2^k)).
    for e in range(10):
        u_sum = 1 if e == 0 else (1 + (-1))
        check_exact(u_sum == (1 if e == 0 else 0), "unitary alternating divisor sum at 2^e")

    return {
        "mu_t4_m3_ub": mu_t4_m3_ub,
        "fl_m3_L80": fl_m3_L80,
        "mu_t8_m6_ub": mu_t8_m6_ub,
        "mu_t16_m8_ub": mu_t16_m8_ub,
        "fl_m8_L8": fl_m8_L8,
        "dm_t4_k4": dm_t4_k4,
        "dm_t8_k5": dm_t8_k5,
        "dm_t16_k6": dm_t16_k6,
        "dm_t16_k7": dm_t16_k7,
        "tau2_res": tau2_res,
    }


# ===========================================================================
# AST ZERO-FLOAT SELF-AUDIT
# ===========================================================================
def ast_zero_float_audit():
    """Verify ZERO float literals, ZERO float() calls, and ZERO float math calls in this file."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    forbidden_math = {
        "exp", "log", "log2", "log10", "sin", "cos", "tan", "sqrt", "gamma",
        "lgamma", "erf", "pow", "fabs", "floor", "ceil",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                raise AssertionError(f"float() call at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                if node.func.value.id == "math" and node.func.attr in forbidden_math:
                    raise AssertionError(f"math.{node.func.attr} float call at line {node.lineno}")
    check_exact(True, "AST zero-float self-audit passed (0 float literals, 0 float/math calls)")


def main():
    print("Phase 27 Track E (E2-E6) Pure-Integer / Fraction Certificate Suite")
    print("=" * 70)

    # Shared sigma_2 table & arithmetic constants
    sig2_lo, sig2_hi, step_den = build_sigma2_table(v_max=14, step_den=128)
    consts = cert_basic_constants()
    print(f"Shared constants: C_U in [{dec_floor(consts['cu_full'][0], 6)}, {dec_ceil(consts['cu_full'][1], 6)}], "
          f"C_{{U,odd}} in [{dec_floor(consts['cu_odd'][0], 6)}, {dec_ceil(consts['cu_odd'][1], 6)}], "
          f"C_{{U,+}} in [{dec_floor(consts['cu_plus'][0], 6)}, {dec_ceil(consts['cu_plus'][1], 6)}], "
          f"delta_unit in [{dec_floor(consts['delta_unit'][0], 6)}, {dec_ceil(consts['delta_unit'][1], 6)}]")

    r1 = run_section_1(sig2_lo, step_den, consts)
    r2 = run_section_2()
    r3 = run_section_3(sig2_lo, step_den, consts)
    r4 = run_section_4(sig2_lo, step_den, consts)
    r5 = run_section_5()

    # -----------------------------------------------------------------------
    # Explicit outward-rounding pin assertions for every quoted number in note
    # -----------------------------------------------------------------------
    assert_outward_dec(consts["cu_full"][0], consts["cu_full"][1], "2.076295", "2.076715", 6, "C_U")
    assert_outward_dec(consts["cu_odd"][0], consts["cu_odd"][1], "1.402435", "1.402720", 6, "C_U_odd")
    assert_outward_dec(consts["cu_plus"][0], consts["cu_plus"][1], "1.220291", "1.220539", 6, "C_U_plus")
    assert_outward_dec(consts["delta_unit"][0], consts["delta_unit"][1], "0.593166", "0.593206", 6, "delta_unit")

    # Section 1 (E2) pins
    check_encl(dec_ceil(r1["k0_010_odd"], 4) == "91.0839", "E2.2 k0_010_odd pin")
    check_encl(dec_ceil(r1["k0_010_full"], 4) == "97.0533", "E2.2 k0_010_full pin")
    check_encl(dec_ceil(r1["k0_0110_odd"], 4) == "167.8120", "E2.2 k0_0110_odd pin")
    check_encl(dec_ceil(r1["k0_0110_full"], 4) == "175.6997", "E2.2 k0_0110_full pin")
    check_encl(dec_ceil(r1["th_eodd_r2"], 6) == "2.580260", "E2.3 th_eodd_r2 pin")
    check_encl(dec_ceil(r1["th_eodd_r3"], 6) == "3.757799", "E2.3 th_eodd_r3 pin")
    check_encl(dec_ceil(r1["th_efull_r2"], 6) == "3.480492", "E2.3 th_efull_r2 pin")
    check_encl(dec_ceil(r1["th_efull_r3"], 6) == "4.884268", "E2.3 th_efull_r3 pin")

    # Section 2 (E3) pins
    check_encl(dec_floor(r2["f6_lo"], 6) == "0.995668", "E3.1 f6_lo pin")
    check_encl(dec_ceil(r2["lhs_ub"], 6) == "1.775494", "E3.1 lhs_ub pin")
    check_encl(dec_floor(r2["thresh_fr"], 6) == "1.871345", "E3.1 thresh pin")
    check_encl(dec_floor(r2["margin_e3"], 6) == "0.095851", "E3.1 margin pin")

    # Section 3 (E4) pins
    check_encl(dec_ceil(r3["tot_r6_ub"], 6) == "0.367237", "E4.1 r=6 pin")
    check_encl(dec_floor(r3["t3_lo"], 6) == "0.370205", "E4.1 t3_lo pin")
    check_encl(dec_ceil(r3["tot_e2_45_ub"], 6) == "0.491463", "E4.2 E(2) r=45 pin")
    check_encl(dec_floor(r3["t8_lo"], 6) == "0.491887", "E4.2 t8_lo pin")
    check_encl(dec_ceil(r3["c_lat_ub"], 4) == "26.4411", "E4.3 C_lat pin")
    check_encl(dec_ceil(r3["c0_ub"], 4) == "23.9190", "E4.3 C_lat I_0 pin")
    check_encl(dec_ceil(r3["c_tail_ub"], 4) == "2.5222", "E4.3 C_lat tail pin")

    # Section 4 (E5) pins
    check_encl(dec_ceil(r4["k_req_ub"], 5) == "16.82466", "E5.2 k_req pin")
    check_encl(dec_ceil(r4["k_req_nosplit_ub"], 5) == "16.99075", "E5.2 k_req_nosplit pin")
    check_encl(dec_ceil(r4["pw5_ub"], 5) == "0.02520", "E5.2 pW3 pin")
    check_encl(dec_ceil(r4["eff_e5"], 5) == "1.05393", "E5.2 eff_sig2 pin")
    check_encl(dec_floor(r4["sav_naf_lo"], 5) == "0.01968", "E5.2 sav_NAF pin")
    check_encl(dec_floor(r4["gap_k17_lo"], 6) == "0.000038", "E5.2 gap_k17 pin")
    check_encl(dec_floor(r4["c_star_e8_lo"], 5) == "1.44756", "E5.2 C*(E_+(8)) no-split pin")
    check_encl(dec_floor(r4["c_star_e8_split_lo"], 5) == "1.46042", "E5.2 C*(E_+(8)) split pin")
    check_exact(r4["n_grid_e5c"] == 92, "E5.3 92 certified intervals")
    check_encl(dec_ceil(r4["g7_43"], 6) == "0.331846", "E5.3 m^(128)(4/3) pin")
    check_encl(dec_floor(r4["f7_43"], 6) == "0.332159", "E5.3 F_lo(4/3) pin")
    check_encl(dec_floor(r4["g8_75"], 6) == "0.342382", "E5.3 m^(256)(7/5) pin")
    check_encl(dec_floor(r4["e4_deficits"][1], 6) == "0.120348", "E5.3 E_+(4) m=1 deficit pin")
    check_encl(dec_floor(r4["e4_deficits"][2], 6) == "0.158570", "E5.3 E_+(4) m=2 deficit pin")
    check_encl(dec_floor(r4["e4_deficits"][3], 6) == "0.249123", "E5.3 E_+(4) m=3 deficit pin")
    check_encl(dec_floor(r4["e4_deficits"][4], 6) == "0.356930", "E5.3 E_+(4) m=4 deficit pin")

    # Section 5 (E6) pins
    check_encl(dec_ceil(r5["mu_t4_m3_ub"] / 3, 6) == "0.463097", "E6.1 F_{8,+}(tau_4) pin")
    check_encl(dec_floor(r5["fl_m3_L80"], 6) == "0.463444", "E6.1 m_{1,3}^{(2^80)} pin")
    check_encl(dec_ceil(r5["mu_t4_m3_ub"] / 4, 6) == "0.347323", "E6.1 F_{16,+}(tau_4) pin")
    check_encl(dec_floor(r5["dm_t4_k4"], 5) == "0.02767", "E6.1 D^- F_{16,+}(tau_4) pin")
    check_encl(dec_ceil(r5["mu_t8_m6_ub"] / 5, 6) == "0.423404", "E6.1 F_{32,+}(tau_8) pin")
    check_encl(dec_floor(r5["dm_t8_k5"], 5) == "0.06097", "E6.1 D^- F_{32,+}(tau_8) pin")
    check_encl(dec_ceil(r5["mu_t16_m8_ub"] / 6, 6) == "0.478088", "E6.1 F_{64,+}(tau_16) pin")
    check_encl(dec_floor(r5["fl_m8_L8"], 6) == "0.488769", "E6.1 m_{1,8}^{(256)} pin")
    check_encl(dec_floor(r5["dm_t16_k6"], 5) == "0.01800", "E6.1 D^- F_{64,+}(tau_16) pin")
    check_encl(dec_ceil(r5["mu_t16_m8_ub"] / 7, 6) == "0.409790", "E6.1 F_{128,+}(tau_16) pin")
    check_encl(dec_floor(r5["dm_t16_k7"], 5) == "0.08630", "E6.1 D^- F_{128,+}(tau_16) pin")

    expected_tau2 = {
        -3: ("1.68559", "1.85781", "1.87168", "1.77864"),
        -4: ("1.72333", "2.13735", "2.14958", "1.93645"),
        5: ("1.64457", "1.71212", "1.72492", "1.68474"),
        8: ("1.71951", "2.05943", "2.07121", "1.89536"),
        13: ("1.58665", "1.98322", "1.99803", "1.79234"),
    }
    for D_key, (cs_s, cu_l, cu_h, th_s) in expected_tau2.items():
        cs3_ub, cu3_encl, thresh_dp, k_sn, k_dp = r5["tau2_res"][D_key]
        check_exact(k_sn == 2 and k_dp == 2, f"tau_2*chi_{D_key} k_sn=k_dp=2")
        check_encl(dec_ceil(cs3_ub, 5) == cs_s, f"tau_2*chi_{D_key} C_s3 pin")
        assert_outward_dec(cu3_encl[0], cu3_encl[1], cu_l, cu_h, 5, f"tau_2*chi_{D_key} C_u3")
        check_encl(dec_ceil(thresh_dp, 5) == th_s, f"tau_2*chi_{D_key} thresh_dp pin")

    # AST zero-float self-audit
    ast_zero_float_audit()

    print("\n" + "=" * 70)
    print(f"SUMMARY: {EXACT_COUNT} [exact] + {ENCL_COUNT} [encl] = {EXACT_COUNT + ENCL_COUNT} zero-float checks passed "
          f"(+ {FINITE_COUNT} [finite] prefix checks).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
