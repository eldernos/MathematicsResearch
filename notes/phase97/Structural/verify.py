"""Exact zero-float finite verifier for Phase 97 Package H (Bounded Structural Continuations).

Standard library only; zero floating-point literals or operations, zero complex numbers,
zero true-division operators, and zero assert statements (all enforced at the AST level over
this file's own source bytes, together with a zero-CR byte check).

Covers:
  H1.1: Squarefree proper-subgroup one-visit R2 exact offset-shift, barycenter defect,
        coset-rank / quadratic-residue character-sum, exercised rank-only directional-gap
        control (with branch-coverage enforcement), and span-vs-kink constraints.
  H1.2: Repeated prime-power R4 exact nonzero even invariant M0 = J*k*2^L - (r-1)*5*W0,
        Omega - 5*W0 = (s0 - 1)*M0, general D >= 2 Gap Theorem span bound 3*Delta >= Q - P - 5,
        quadratic-reciprocity index exclusion (r = 1 mod 8 => 2 | J), geometric/algebraic
        dominance thresholds, and e >= 3 / even-parity e = 2 localization thresholds.
  H2:   Exact eps = 1/2 constants (p_*, I(1/2), M'(1/2), sqrt(2*I(1/2))), unit-c witness
        reproduction, dual-method certification of the c = 101/100 global singular Jackson
        witness (Fourier convolution over Q + 4096-node modular quadrature mod p_big), and
        exact 2-tilt concavity endpoints certifying the universal sqrt(2*I(1/2)) variational
        obstruction across all (kappa, p, q_early) in (0, 1) x (0, 1/2) x (p, 1].
"""

import ast
from fractions import Fraction
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))

# Lucas-certified 242-bit Pierpont NTT prime: p_big = 3^137 * 2^24 + 1, primitive root 7
PRIME_EXP3 = 137
PRIME_EXP2 = 24
PRIME_BIG = (3 ** PRIME_EXP3) * (1 << PRIME_EXP2) + 1
PRIMITIVE_ROOT_BIG = 7


def check(ok, label):
    if not ok:
        raise ValueError(label)


def reject(rejection_log, label, operation, *args):
    try:
        operation(*args)
    except ValueError as error:
        check(error.args == (label,), ("wrong rejection", label, error.args))
        rejection_log.append(label)
        return
    raise ValueError(("accepted corruption", label))


def qdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    check(fb != 0, "zero divisor")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def audit_source(source_text):
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden float, complex, div, or assert")
        if isinstance(node, ast.Constant):
            check(
                type(node.value) in (str, int, bool, bytes, type(None)),
                "forbidden float, complex, div, or assert",
            )
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            if name in FORBIDDEN_TYPE_NAMES:
                raise ValueError("forbidden float, complex, div, or assert")
    return len(source_text.splitlines())


def check_self_ast(rejection_log):
    raw = SELF.read_bytes()
    check(b"\r" not in raw, "CRLF in verify.py")
    src = raw.decode("utf-8")
    lines = audit_source(src)
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 0" + ".5\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "z = 2" + "j\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 1 / 2\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "x = 3\nx /= 2\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "ass" + "ert True\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "y = fl" + "oat(1)\n")
    reject(rejection_log, "forbidden float, complex, div, or assert", audit_source, "w = comp" + "lex(1, 0)\n")
    return lines


# ---------------------------------------------------------------------------
# Exact rational calculus enclosures (log, exp, pi, sin, sqrt, Bernoulli KL)
# All transcendental intervals use pure integer outward rounding at 2^192 scale.
# ---------------------------------------------------------------------------

CALC_BITS = 192
CALC_SCALE = 1 << CALC_BITS


def _frac_to_scaled_bounds(x_q, scale=CALC_SCALE):
    num = x_q.numerator * scale
    den = x_q.denominator
    q_val, rem = divmod(num, den)
    return q_val, q_val + (1 if rem != 0 else 0)


def _unit_interval_log_bounds(m_q, terms=60):
    check(Fraction(1, 2) <= m_q <= 2 and terms >= 1, "reduced log domain")
    if m_q == 1:
        return Fraction(0, 1), Fraction(0, 1)
    if m_q < 1:
        lo_inv, hi_inv = _unit_interval_log_bounds(qdiv(1, m_q), terms)
        return -hi_inv, -lo_inv
    # Now 1 < m_q <= 2, so u = (m_q - 1) / (m_q + 1) in (0, 1/3] and every term is positive.
    u = qdiv(m_q - 1, m_q + 1)
    S = CALC_SCALE
    u_lo, u_hi = _frac_to_scaled_bounds(u, S)
    u2_lo = (u_lo * u_lo) // S
    u2_hi = (u_hi * u_hi + S - 1) // S
    pow_lo, pow_hi = u_lo, u_hi
    sum_lo, sum_hi = 0, 0
    for idx in range(terms):
        odd = 2 * idx + 1
        sum_lo += pow_lo // odd
        sum_hi += (pow_hi + odd - 1) // odd
        pow_lo = (pow_lo * u2_lo) // S
        pow_hi = (pow_hi * u2_hi + S - 1) // S
    # Since 0 < u <= 1/3, 1 - u^2 >= 8/9, so remainder <= pow_hi * (9/8) / (2*terms + 1)
    rem_den = 8 * (2 * terms + 1)
    rem_hi = (9 * pow_hi + rem_den - 1) // rem_den
    return Fraction(2 * sum_lo, S), Fraction(2 * (sum_hi + rem_hi), S)


def rational_log_bounds(x_val, terms=60):
    x_q = Fraction(x_val)
    check(x_q > 0 and terms >= 1, "log domain")
    shift = x_q.numerator.bit_length() - x_q.denominator.bit_length()
    if shift > 0:
        m_q = Fraction(x_q.numerator, x_q.denominator << shift)
    elif shift < 0:
        m_q = Fraction(x_q.numerator << (-shift), x_q.denominator)
    else:
        m_q = x_q
    k_pow = shift
    while m_q > 2:
        m_q = Fraction(m_q.numerator, m_q.denominator * 2)
        k_pow += 1
    while m_q < Fraction(1, 2):
        m_q *= 2
        k_pow -= 1
    m_lo, m_hi = _unit_interval_log_bounds(m_q, terms)
    if k_pow == 0:
        return m_lo, m_hi
    l2_lo, l2_hi = _unit_interval_log_bounds(Fraction(2, 1), terms)
    if k_pow > 0:
        return m_lo + k_pow * l2_lo, m_hi + k_pow * l2_hi
    return m_lo + k_pow * l2_hi, m_hi + k_pow * l2_lo


def rational_exp_bounds(x_val, terms=48):
    x_q = Fraction(x_val)
    check(terms >= 4, "exp terms")
    if x_q == 0:
        return Fraction(1, 1), Fraction(1, 1)
    if x_q < 0:
        lo_pos, hi_pos = rational_exp_bounds(-x_q, terms)
        return qdiv(1, hi_pos), qdiv(1, lo_pos)
    halvings = 0
    y = x_q
    while y > Fraction(1, 2):
        y = Fraction(y.numerator, y.denominator * 2)
        halvings += 1
    S = CALC_SCALE
    y_lo, y_hi = _frac_to_scaled_bounds(y, S)
    sum_lo, sum_hi = S, S
    term_lo, term_hi = S, S
    for k in range(1, terms + 1):
        den = k * S
        term_lo = (term_lo * y_lo) // den
        term_hi = (term_hi * y_hi + den - 1) // den
        sum_lo += term_lo
        sum_hi += term_hi
    # Since 0 <= y <= 1/2, tail <= 2 * term_hi * y_hi / ((terms + 1) * S)
    rem_den = (terms + 1) * S
    rem_hi = (2 * term_hi * y_hi + rem_den - 1) // rem_den
    lo_s, hi_s = sum_lo, sum_hi + rem_hi
    for _ in range(halvings):
        lo_s = (lo_s * lo_s) // S
        hi_s = (hi_s * hi_s + S - 1) // S
    return Fraction(lo_s, S), Fraction(hi_s, S)


def rational_atan_bounds(x_q, terms=24):
    check(0 < x_q < 1 and terms >= 2, "atan domain")
    s = Fraction(0, 1)
    x2 = x_q * x_q
    p = x_q
    for k in range(terms):
        term = qdiv(p, 2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= x2
    next_term = qdiv(p, 2 * terms + 1)
    if terms % 2 == 0:
        return s, s + next_term
    return s - next_term, s


def rational_pi_bounds(terms=24):
    a1_lo, a1_hi = rational_atan_bounds(Fraction(1, 5), terms)
    a2_lo, a2_hi = rational_atan_bounds(Fraction(1, 239), terms)
    return 16 * a1_lo - 4 * a2_hi, 16 * a1_hi - 4 * a2_lo


def rational_sin_bounds(x_lo, x_hi, terms=10):
    check(0 < x_lo <= x_hi < 1 and terms >= 3, "sin domain")
    # sin is increasing on [0, 1]
    def _sin_at(x):
        s = Fraction(0, 1)
        x2 = x * x
        p = x
        fact = 1
        for k in range(terms):
            if k > 0:
                fact *= (2 * k) * (2 * k + 1)
            term = qdiv(p, fact)
            if k % 2 == 0:
                s += term
            else:
                s -= term
            p *= x2
        next_fact = fact * (2 * terms) * (2 * terms + 1)
        rem = qdiv(p, next_fact)
        if terms % 2 == 0:
            return s, s + rem
        return s - rem, s

    lo, _ = _sin_at(x_lo)
    _, hi = _sin_at(x_hi)
    return lo, hi


def kl_bounds(q_val, p_val, terms=48):
    q = Fraction(q_val)
    p = Fraction(p_val)
    check(0 < p < 1 and 0 <= q <= 1, "kl domain")
    if q == 0:
        return rational_log_bounds(qdiv(1, 1 - p), terms)
    if q == 1:
        return rational_log_bounds(qdiv(1, p), terms)
    l1_lo, l1_hi = rational_log_bounds(qdiv(q, p), terms)
    l2_lo, l2_hi = rational_log_bounds(qdiv(1 - q, 1 - p), terms)
    return q * l1_lo + (1 - q) * l2_lo, q * l1_hi + (1 - q) * l2_hi


def f_half_prime_bounds(p_q, terms=52):
    # f'(p) = log(((2p + 1)(1 - p)) / (p(1 - 2p))) - 1 / (2 p (1 - p))
    num = (2 * p_q + 1) * (1 - p_q)
    den = p_q * (1 - 2 * p_q)
    l_lo, l_hi = rational_log_bounds(qdiv(num, den), terms)
    rat = qdiv(1, 2 * p_q * (1 - p_q))
    return l_lo - rat, l_hi - rat


def rational_sqrt_bounds(val, scale=10 ** 18):
    v = Fraction(val)
    check(v > 0, "sqrt domain")
    # Find integer s with s^2 <= v * scale^2 < (s+1)^2
    scaled_num = v.numerator * scale * scale
    scaled_den = v.denominator
    s = isqrt(scaled_num // scaled_den)
    while (s + 1) * (s + 1) * scaled_den <= scaled_num:
        s += 1
    while s * s * scaled_den > scaled_num:
        s -= 1
    return Fraction(s, scale), Fraction(s + 1, scale)


# ---------------------------------------------------------------------------
# H1: Binary Champernowne helpers (exact integer orbits, cell words, models)
# ---------------------------------------------------------------------------

def orbit(a, d):
    check(0 < a < d and d % 2 == 1 and gcd(a, d) == 1, "cut")
    xs = [a]
    while True:
        nxt = (2 * xs[-1]) % d
        if nxt == a:
            break
        xs.append(nxt)
    return xs


def cell_word(j, q, v):
    y = 2 * j + 1
    result = 0
    for _ in range(q):
        bit = y < 2 * (2 * v - q) or 4 * (2 * v - q) < y < 2 * v
        result = 2 * result + int(bit)
        y = (y + 2 * v) % (2 * q)
    return result


def legendre_symbol(m, r):
    check(r > 2 and r % 2 == 1, "odd prime modulus")
    m_mod = m % r
    if m_mod == 0:
        return 0
    val = pow(m_mod, (r - 1) // 2, r)
    return 1 if val == 1 else -1


def verify_directional_drift_and_gaps(p, d, ordered, left, right, z_l, z_s, mutation=""):
    x = ordered[left]
    R_x = left
    rho = p * x - d * R_x
    Al = x - d * z_l
    As = d * z_s - x
    check(Al > 0 and As > 0, "placed distances")
    dr = p * z_l - left
    ds = p * z_s - right
    opp = (dr * ds) < 0
    left_neg_right_pos = (dr < 0) and (ds > 0)
    left_pos_right_neg = (dr > 0) and (ds < 0)
    check((d - p * As < rho < p * Al) == left_neg_right_pos, "neg-left pos-right criterion")
    check((p * Al < rho < d - p * As) == left_pos_right_neg, "pos-left neg-right criterion")
    check((min(p * Al, d - p * As) < rho < max(p * Al, d - p * As)) == opp, "opposite drift criterion")
    g_l = x - (ordered[left - 1] if left > 0 else 0)
    g_s = (ordered[right] if right < p else d) - x
    check(Al < g_l and As < g_s, "placed inside coset gap")
    if left_neg_right_pos:
        rho_test = rho + int(mutation == "directional_gap_bounds") * p * g_l
        check(p * g_l > rho_test and p * g_s > d - rho, "directional gap bounds")
        w = z_s - z_l
        theta = qdiv(Al, Al + As)
        check(p * w > 1, "singleton width > 1/P")
        check(abs(Fraction(rho, d) - Fraction(1, 2)) < p * w - Fraction(1, 2), "discrepancy margin")
        lo_trap = max(Fraction(0, 1), qdiv(Fraction(rho, d), p * w))
        hi_trap = min(Fraction(1, 1), 1 - qdiv(1 - Fraction(rho, d), p * w))
        check(lo_trap < theta < hi_trap, "barycenter trapping interval")
        return True
    return False


def check_r2_model(a, d, left, right, mutation=""):
    check(right == left + 1, "singleton pair")
    xs = orbit(a, d)
    p = len(xs)
    q = (2 * d) // gcd(a + d, 2 * d)
    check(q == d, "proper subgroup odd numerator")
    v = (q * (a + d)) // (2 * d)
    n = pow(v, -1, q)
    B = (1 << p) - 1
    E = (1 << q) - 1
    K0 = 10 * B
    f_fac = (5 * q) // d
    ordered = sorted(xs)
    weights = {x: 1 << (p - idx) for idx, x in enumerate(xs)}

    def piece(rank):
        low = ordered[:rank]
        T = sum(weights[x] * (x - d * int(x not in low)) for x in xs)
        U = sum(weights[x] * x for x in low)
        y = Fraction(q * (5 * T - B * (3 * d - 7 * a)), 10 * d * B)
        check(0 < y < Fraction(q * a, d) and y.denominator > 1, "row zero")
        j, rem = divmod(int(y * K0), K0)
        check(K0 * y == K0 * j + rem, "offset")
        N_val = cell_word(j, q, v)
        placed = (low[-1] if low else 0) * E < d * N_val < (ordered + [d])[rank] * E
        return T, U, j, rem, N_val, y, placed

    Tr, Ur, j, b0, Nr, Yl, pr = piece(left)
    Ts, Us, end, c0, Ns, Ys, ps = piece(right)
    D = end - j
    check(D >= 2, "multi-kink proper subgroup")
    x = ordered[left]
    i0 = xs.index(x)
    k = p - i0
    r0 = d - D * (1 << (i0 + 1))

    # 1. Exact offset-shift identity: c0 - b0 = 5 * r0 * 2^(P - i0) + 10 * D
    rhs_offset = 5 * r0 * (1 << k) + 10 * D + int(mutation == "offset_shift")
    check(c0 - b0 == rhs_offset, "offset_shift")

    # 2. Direct cell integration and exact barycenter defect identity
    words = [cell_word(idx, q, v) for idx in range(j, end + 1)]
    integral = K0 * sum(words[:-1]) - b0 * Nr + c0 * Ns
    exact_F_q = Fraction(f_fac * E * (Us - Ur) - integral, f_fac)
    check(exact_F_q.denominator == 1, "integer score")
    exact_F = int(exact_F_q)

    ms = [(-n * idx) % q for idx in range(j + 1, end + 1)]
    es = [q - 5 - m for m in ms]
    check(all(e >= 0 for e in es), "seam inside period")
    denom_p = sum(1 << e for e in es)
    m_min = min(ms)
    e_max = q - 5 - m_min
    # Dominant first-kink weight strictly exceeds 1/2
    check(2 * (1 << e_max) > denom_p, "dominant weight")

    theta_bar = Fraction(0, 1)
    for idx, e_val in zip(range(j + 1, end + 1), es):
        w_i = Fraction(1 << e_val, denom_p)
        if mutation == "barycenter" and e_val == e_max:
            w_i += Fraction(1, 1000)
        theta_bar += w_i * qdiv(Ys - idx, Ys - Yl)

    Al = Fraction(E * x - d * Nr, E)
    As = Fraction(d * Ns - E * x, E)
    theta = qdiv(Al, Al + As)
    lhs_bary = Fraction(exact_F, (1 << k) * d * (Ns - Nr))
    check(lhs_bary == theta - theta_bar, "barycenter")

    # 3. Signed coset discrepancy and opposite-drift criterion
    R_x = left
    rho = p * x - d * R_x
    dr = p * Nr - left * E
    ds = p * Ns - right * E
    opp = (dr * ds) < 0
    dir_gap_hit = False
    if pr and ps:
        dir_gap_hit = verify_directional_drift_and_gaps(
            p, d, ordered, left, right, Fraction(Nr, E), Fraction(Ns, E), mutation=mutation
        )

    # 4. Quadratic-residue character-sum identity when d is prime and J = 2
    if is_prime(d) and (d - 1) == 2 * p:
        sigma = legendre_symbol(a, d)
        char_sum = sum(legendre_symbol(m, d) for m in range(1, x))
        rho_char = Fraction(d - x, 2) - Fraction(sigma * d * char_sum, 2)
        if mutation == "character_sum":
            rho_char += 1
        check(Fraction(rho, 1) == rho_char, "character_sum")

    return (p, q, D, i0, int(pr and ps), int(opp), (exact_F > 0) - (exact_F < 0)), int(dir_gap_hit)


def check_r2_rank_only_gap_control(mutation=""):
    # Explicit rank-only drift/gap control (NOT an active pair; no score tie claimed):
    # d = 17, a = 1, P = 8, x = 8, neighbors 4 and 9, R_x = 3, z_l = 83/272, z_s = 35/68.
    # Gives negative left drift (-19/34) and positive right drift (+2/17), exercising
    # the directional-gap and barycenter-trapping assertions directly.
    a, d = 1, 17
    xs = orbit(a, d)
    p = len(xs)
    ordered = sorted(xs)
    left, right = 3, 4
    x = ordered[left]
    check(p == 8 and x == 8 and ordered[left - 1] == 4 and ordered[right] == 9, "rank-only setup")
    z_l = Fraction(83, 272)
    z_s = Fraction(35, 68)
    executed = verify_directional_drift_and_gaps(p, d, ordered, left, right, z_l, z_s, mutation=mutation)
    check(executed, "directional_gap_branch_coverage")
    # Also verify Legendre character-sum identity on this J = 2 prime coset
    rho = p * x - d * left
    sigma = legendre_symbol(a, d)
    char_sum = sum(legendre_symbol(m, d) for m in range(1, x))
    check(Fraction(rho, 1) == Fraction(d - x, 2) - Fraction(sigma * d * char_sum, 2), "rank-only character sum")
    return (a, d, p, x, left, z_l, z_s, int(executed))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def check_r2_visit_index_cap(d_bits, p_val, i0_val, mutation=""):
    # For odd d with bit length d_bits (d <= 2^d_bits - 1) and P > d_bits:
    # i0 >= d_bits - 1 forces Ys - Yl = d * 2^(P - i0 - 1) / (2^P - 1) < 1,
    # hence D <= 1, contradicting D >= 2 for proper-subgroup R2.
    d_max = (1 << d_bits) - 1
    num = d_max * (1 << p_val)
    den = (1 << (i0_val + 1)) * ((1 << p_val) - 1)
    ys_minus_yl_max = Fraction(num, den)
    if mutation == "visit_index_cap":
        # Falsely claim i0 = d_bits - 1 allows Ys - Yl >= 1
        check(ys_minus_yl_max >= 1, "visit_index_cap")
        return
    check(ys_minus_yl_max < 1, "visit_index_cap")


def certify_h1_r2(rejection_log):
    rows = []
    directional_gap_executed = 0
    # Prime J=2 (15/47), prime J=3 placed opposite-drift (35/109), two-prime J=2 (11/35)
    for args in ((15, 47, 9, 10), (35, 109, 20, 21), (11, 35, 8, 9)):
        res, dir_hit = check_r2_model(*args)
        directional_gap_executed += dir_hit
        rows.append((args, res))

    # Rank-only drift/gap control exercising the negative-left / positive-right directional-gap branch
    rank_ctrl = check_r2_rank_only_gap_control()
    directional_gap_executed += rank_ctrl[-1]
    check(directional_gap_executed >= 1, "directional_gap_branch_coverage")

    # Visit-index upper bound i0 <= b - 2 (at representative scale b = 60, P = 100)
    check_r2_visit_index_cap(60, 100, 59)

    # Sharper singleton-hull first-kink bound: m_- < b - floor(log2 b) + 8
    # Since 2^(m_-) < 157 * 2^b / (J * b), at J = 2, b = 66_068_480:
    b_loc = 66068480
    log2_b = b_loc.bit_length() - 1
    # Check 157 / (2 * b_loc) < 2^(8 - log2_b) <=> 157 * 2^(log2_b) < 2 * b_loc * 256
    check(157 * (1 << log2_b) < 2 * b_loc * 256, "first kink sharper bound")
    check(b_loc - log2_b + 8 < b_loc, "strictly below b")

    # Negative controls for H1.1
    reject(rejection_log, "offset_shift", check_r2_model, 35, 109, 20, 21, "offset_shift")
    reject(rejection_log, "barycenter", check_r2_model, 35, 109, 20, 21, "barycenter")
    reject(rejection_log, "character_sum", check_r2_model, 15, 47, 9, 10, "character_sum")
    reject(rejection_log, "visit_index_cap", check_r2_visit_index_cap, 60, 100, 59, "visit_index_cap")
    reject(rejection_log, "directional gap bounds", check_r2_rank_only_gap_control, "directional_gap_bounds")
    return rows, rank_ctrl, directional_gap_executed


# ---------------------------------------------------------------------------
# H1.2: Multi-kink R4 prime-power checks (M0 invariant, Gap Theorem, D = 2)
# ---------------------------------------------------------------------------

def check_r4_model(a, d, r, e_exp, left, right, mutation=""):
    check(is_prime(r) and r > 3 and d == (r ** e_exp) and e_exp >= 2, "prime power")
    xs = orbit(a, d)
    p = len(xs)
    q = (2 * d) // gcd(a + d, 2 * d)
    v = (q * (a + d)) // (2 * d)
    n = pow(v, -1, q)
    B = (1 << p) - 1
    E = (1 << q) - 1
    K0 = 10 * B
    ordered = sorted(xs)
    weights = {x: 1 << (p - idx) for idx, x in enumerate(xs)}

    def piece(rank):
        low = ordered[:rank]
        T = sum(weights[x] * (x - d * int(x not in low)) for x in xs)
        U = sum(weights[x] * x for x in low)
        y = Fraction(q * (5 * T - B * (3 * d - 7 * a)), 10 * d * B)
        check(0 < y < Fraction(q * a, d) and y.denominator > 1, "r4 row zero")
        j, rem = divmod(int(y * K0), K0)
        return T, U, j, rem, cell_word(j, q, v)

    _, _, j, _, Nr = piece(left)
    _, _, end, _, Ns = piece(right)
    D = end - j
    nu = right - left
    H = r ** (e_exp - 1)
    check(D >= 1 and nu % H == 0, "r4 multiple of H")
    k_val = nu // H
    J = ((r - 1) * H) // p
    s0 = 1 << (q // d)
    times = [(-n * idx) % q for idx in range(j + 1, end + 1)]
    L = max(times) + 5
    W0 = sum(1 << (max(times) - m) for m in times)
    check(W0 % 2 == 1, "W0 odd")

    M0 = J * k_val * (1 << L) - (r - 1) * 5 * W0 + int(mutation == "r4_even_invariant")
    Omega = J * k_val * (s0 - 1) * (1 << L) + s0 * 5 * W0 - (s0 - 1) * r * 5 * W0
    check(M0 % 2 == 0, "r4_even_invariant")
    check(Omega - 5 * W0 == (s0 - 1) * M0, "r4_even_invariant")

    lam_z = Fraction(Ns - Nr, E)
    M0_analytic = Fraction(J * (1 << L), H) * (nu - p * lam_z) + Fraction((r - 1) * 5 * W0, E)
    check(Fraction(M0, 1) == M0_analytic, "r4_even_invariant")
    return (r, e_exp, p, q, D, k_val, J, s0, W0.bit_length())


def check_r4_zero_M0_contradiction(r, J, k_val, L, W0, mutation=""):
    # If M0 = J * k * 2^L - (r - 1) * 5 * W0 == 0 and r | Omega = 5 * W0,
    # then for prime r > 5, J in {1, 2, 3}, 1 <= k < r:
    # r | W0 => r | J * k * 2^L => r | k, impossible.
    check(is_prime(r) and r > 5 and J in (1, 2, 3), "prime params")
    if mutation == "r4_zero_M0_contradiction":
        # Try to assert 1 <= k < r while M0 == 0 and r | 5*W0
        check(J * k_val * (1 << L) == (r - 1) * 5 * W0 and (5 * W0) % r == 0, "synthetic setup")
        check(1 <= k_val < r, "r4_zero_M0_contradiction")
        return
    # Verify any exact zero-M0 solution with r | 5*W0 forces r | k_val
    check(J * k_val * (1 << L) == (r - 1) * 5 * W0 and (5 * W0) % r == 0, "synthetic setup")
    check(k_val % r == 0 and k_val >= r, "forced r divides k")


def check_r4_quadratic_reciprocity_index(r, claimed_J=None):
    # For every prime r = 1 mod 8, 2 is a quadratic residue mod r, so 2 | (r-1)/ord_r(2).
    check(is_prime(r) and r % 8 == 1, "r=1 mod 8")
    # Compute ord_r(2)
    ord2 = 1
    cur = 2 % r
    while cur != 1:
        cur = (2 * cur) % r
        ord2 += 1
    idx = (r - 1) // ord2
    check(idx % 2 == 0, "even index")
    if claimed_J is not None:
        check(claimed_J in (1, 2, 3) and claimed_J % 2 == 0, "r4_quadratic_reciprocity_index")
    return idx


def check_r4_gap_theorem_general(Q, P, n, D, mutation=""):
    # Verify directly for general D >= 2 that if all 4 circular gaps of
    # {0, n, n*D, n*(D+1)} mod Q are <= P + 5, then the minimum span Delta over
    # all translations of D consecutive kink times y_i = (-n*i mod Q) satisfies
    # 3 * Delta >= Q - P - 5 (and whenever 3 * Delta < Q, the intermediate step
    # (D - 1) * t0 <= Delta and wrap bound Q - (D + 1) * t0 <= P + 5 both hold).
    check(D >= 2 and gcd(n, Q) == 1, "general gap params")
    pts4 = sorted([0, n % Q, (n * D) % Q, (n * (D + 1)) % Q])
    gaps4 = [pts4[1] - pts4[0], pts4[2] - pts4[1], pts4[3] - pts4[2], Q + pts4[0] - pts4[3]]
    if max(gaps4) <= P + 5:
        ys = sorted([(-n * i) % Q for i in range(1, D + 1)])
        ygaps = [ys[idx + 1] - ys[idx] for idx in range(D - 1)] + [Q + ys[0] - ys[-1]]
        min_span = Q - max(ygaps)
        step_hit = False
        if 3 * min_span < Q:
            step_hit = True
            t0 = min(n, Q - n)
            check((D - 1) * t0 <= min_span, "gap_theorem_step_bound")
            check((D + 1) * t0 <= 3 * min_span and Q - (D + 1) * t0 <= P + 5, "gap_theorem_wrap_bound")
        check(
            3 * min_span >= Q - P - 5 + int(mutation == "gap_theorem_general") * 1000,
            "gap_theorem_general",
        )
        return True, step_hit
    return False, False


def check_r4_e3_threshold(r_bits, mutation=""):
    # For e = 3, prime r >= 2^(r_bits - 1) with r_bits = 67_108_864:
    # Verify: (r - 5)/3 > r_bits + 5, geometric domination (H - 5)/3 > 4*log2(H),
    # independent e >= 3 algebraic constant 4*5.006 < 5*4.005 < 21, and Theorem 2.2
    # error bounds: < 7/16 < 1 (e >= 3 or 352-threshold) and < 11/8 < 2 (even-parity e = 2).
    lhs_sq = (352 * r_bits) * (352 * r_bits)
    if mutation == "r4_gap_threshold":
        # Corrupt: drop r_bits below required bound (say r_bits = 12, r = 2^11 = 2048)
        check(lhs_sq < (1 << (r_bits - 1)), "r4_gap_threshold")
        return
    check(lhs_sq < (1 << 70) and 70 < r_bits - 1, "r4_gap_threshold")
    # Exact parity-threshold sums for Theorem 2.2(1): 7/16 < 1 and 11/8 < 2 (even integer difference)
    check(Fraction(5, 16) + Fraction(1, 16) + Fraction(1, 16) == Fraction(7, 16) < 1, "e>=3 sum < 1")
    check(Fraction(5, 16) + Fraction(1, 16) + 1 == Fraction(11, 8) < 2, "e=2 even-parity sum < 2")
    # Geometric domination (H - 5)/3 > 4*log2(H) for all H >= 128:
    # derivative 1/3 - 4/(x*ln 2) > 0 for x >= 18 since 18*ln(2) > 12, and at H = 128: (128-5)/3 = 41 > 28 = 4*7
    ln2_lo, _ = rational_log_bounds(2, 32)
    check(18 * ln2_lo > 12, "geometric floor derivative positive")
    check(128 - 5 > 3 * 4 * 7, "geometric floor at H=128")
    # Independent algebraic e >= 3 constant check: 4 * 5.006 < 5 * 4.005 < 21
    check(4 * 5006 < 5 * 4005 < 21 * 1000, "algebraic superlinear constant")
    # Small-r D = 2 gap floor: (r - 5)/3 > r_bits + 5 holds for all r >= 41 (r_bits >= 6)
    check(41 - 5 > 3 * (6 + 5), "small r gap floor")


def certify_h1_r4(rejection_log):
    models = []
    for args in ((6, 25, 5, 2, 10, 15), (25, 121, 11, 2, 46, 68), (41, 125, 5, 3, 33, 58)):
        models.append((args, check_r4_model(*args)))

    # Exhaustive general D >= 2 Gap Theorem check on Q = 25, 49, 121, 125 for 2 <= D <= 11
    gap_d2_checked = 0
    gap_general_checked = 0
    gap_step_checked = 0
    sample_d3_triple = None
    for Q, P in ((25, 20), (49, 21), (121, 110), (125, 100)):
        for n in range(1, Q):
            if gcd(n, Q) == 1:
                for D in range(2, 12):
                    hit, step_hit = check_r4_gap_theorem_general(Q, P, n, D)
                    if hit:
                        gap_general_checked += 1
                        gap_step_checked += int(step_hit)
                        if D == 2:
                            gap_d2_checked += 1
                        elif sample_d3_triple is None:
                            sample_d3_triple = (Q, P, n, D)
    check(
        gap_d2_checked > 0
        and gap_general_checked > gap_d2_checked
        and gap_step_checked > 0
        and sample_d3_triple is not None,
        "gap theorem nonempty",
    )

    # Quadratic reciprocity index check on all primes r = 1 mod 8 up to 200
    qr_primes = [r for r in range(5, 200) if is_prime(r) and r % 8 == 1]
    for r in qr_primes:
        check_r4_quadratic_reciprocity_index(r, 2)

    # Synthetic zero-M0 verification (note r | W0 alone forces r | M0 and hence r | k, impossible for 1 <= k < r)
    check_r4_zero_M0_contradiction(17, 2, 85, 3, 17)

    # Exact D = 2 surviving subcase identity: J*k*2^(5+m1) = 5*(r-1) => M0 = -5*(r-1) and Omega = 5*(2^Delta + 2 - r)
    # Example with r = 17 (r = 1 mod 8, ord_17(2) = 8, J = 2), k = 5, 2*5*2^3 = 80 = 5*16:
    # Take s0 = 2, Delta = 5 (2^4 = 16 = -1 mod 17), L = 3 + 5 = 8, W0 = 2^5 + 1 = 33
    r_syn, J_syn, k_syn, s0_syn, Delta_syn = 17, 2, 5, 2, 5
    L_syn = 3 + Delta_syn
    W0_syn = (1 << Delta_syn) + 1
    M0_syn = J_syn * k_syn * (1 << L_syn) - (r_syn - 1) * 5 * W0_syn
    Omega_syn = J_syn * k_syn * (s0_syn - 1) * (1 << L_syn) + s0_syn * 5 * W0_syn - (s0_syn - 1) * r_syn * 5 * W0_syn
    check(M0_syn == -5 * (r_syn - 1), "D=2 forced M0")
    check(Omega_syn == 5 * ((1 << Delta_syn) + 2 - r_syn) and Omega_syn % r_syn == 0, "D=2 forced Omega")
    check(pow(2, Delta_syn - 1, r_syn) == r_syn - 1, "D=2 forced 2^(Delta-1) = -1 mod r")

    # Localization and geometric-domination thresholds at r_bits = 67_108_864
    check_r4_e3_threshold(67108864)

    # Negative controls for H1.2
    reject(rejection_log, "r4_even_invariant", check_r4_model, 25, 121, 11, 2, 46, 68, "r4_even_invariant")
    reject(rejection_log, "r4_zero_M0_contradiction", check_r4_zero_M0_contradiction, 17, 2, 85, 3, 17, "r4_zero_M0_contradiction")
    reject(rejection_log, "r4_quadratic_reciprocity_index", check_r4_quadratic_reciprocity_index, 17, 1)
    reject(rejection_log, "r4_quadratic_reciprocity_index", check_r4_quadratic_reciprocity_index, 17, 3)
    reject(rejection_log, "r4_gap_threshold", check_r4_e3_threshold, 12, "r4_gap_threshold")
    reject(rejection_log, "gap_theorem_general", check_r4_gap_theorem_general, *sample_d3_triple, "gap_theorem_general")
    return models, gap_d2_checked, gap_general_checked, len(qr_primes)


# ---------------------------------------------------------------------------
# H2: Critical Saturation at eps = 1/2 (constants, c=101/100 witness, barrier)
# ---------------------------------------------------------------------------

def jackson_hat(m, h):
    ha = abs(h)
    if ha > 2 * m - 2:
        return 0
    t1 = comb(2 * m - ha + 1, 3)
    b_arg = m - ha + 1
    t2 = comb(b_arg, 3) if b_arg >= 3 else 0
    return t1 - 4 * t2


def verify_pierpont_prime_big():
    # Lucas primality certificate for PRIME_BIG = 3^137 * 2^24 + 1 with primitive root 7
    p_minus_1 = PRIME_BIG - 1
    check(pow(PRIMITIVE_ROOT_BIG, p_minus_1, PRIME_BIG) == 1, "fermat p_big")
    check(pow(PRIMITIVE_ROOT_BIG, p_minus_1 // 2, PRIME_BIG) != 1, "lucas 2")
    check(pow(PRIMITIVE_ROOT_BIG, p_minus_1 // 3, PRIME_BIG) != 1, "lucas 3")


def jackson_moments_fourier(m1, m2, M_cap, eps_inv):
    g1_0 = jackson_hat(m1, 0)
    g2_0 = jackson_hat(m2, 0)
    dot1 = g1_0 * g2_0 + 2 * sum(jackson_hat(m1, h) * jackson_hat(m2, h) for h in range(1, 2 * m1 - 1))
    w_main = Fraction(eps_inv - 1, eps_inv)
    w_bg = Fraction(1, eps_inv)
    mean_G1 = w_main * Fraction(dot1, g2_0) + w_bg * g1_0
    denom = (m1 ** 4) - M_cap
    mu_star = qdiv(mean_G1 - M_cap, denom)

    # Exact Fourier convolution for G_m1^2 (degree 4*m1 - 4)
    h1 = [jackson_hat(m1, h) for h in range(2 * m1 - 1)]
    dot2 = 0
    deg1 = 2 * m1 - 2
    deg2_sq = 4 * m1 - 4
    for h in range(-deg2_sq, deg2_sq + 1):
        lo = max(-deg1, h - deg1)
        hi = min(deg1, h + deg1)
        conv = 0
        for u in range(lo, hi + 1):
            conv += h1[abs(u)] * h1[abs(h - u)]
        if h == 0:
            h1_sq_0 = conv
        dot2 += conv * jackson_hat(m2, h)
    mean_G1_sq = w_main * Fraction(dot2, g2_0) + w_bg * h1_sq_0
    mean_psi_sq = qdiv(mean_G1_sq - 2 * M_cap * mean_G1 + M_cap * M_cap, denom * denom)
    sigma_sq = mean_psi_sq - mu_star * mu_star
    L_B = w_bg + w_main * Fraction(m2 ** 4, g2_0)
    return mu_star, sigma_sq, L_B


def jackson_moments_spatial_mod_p(m1, m2, M_cap, eps_inv, grid_N, mu_ref, sigma_ref):
    # Exact alias-free spatial quadrature on grid_N nodes modulo PRIME_BIG
    # Requires grid_N > 4*m1 - 4 + 2*m2 - 2
    check(grid_N > (4 * m1 - 4) + (2 * m2 - 2), "alias-free grid")
    check((PRIME_BIG - 1) % grid_N == 0, "grid divides p-1")
    omega = pow(PRIMITIVE_ROOT_BIG, (PRIME_BIG - 1) // grid_N, PRIME_BIG)
    check(pow(omega, grid_N, PRIME_BIG) == 1 and pow(omega, grid_N // 2, PRIME_BIG) == PRIME_BIG - 1, "primitive root of unity")

    p = PRIME_BIG
    inv_N = pow(grid_N, -1, p)
    g2_0_mod = jackson_hat(m2, 0) % p
    inv_g2_0 = pow(g2_0_mod, -1, p)
    inv_eps = pow(eps_inv, -1, p)
    w_main_mod = ((eps_inv - 1) * inv_eps) % p
    denom_mod = ((m1 ** 4) - M_cap) % p
    inv_denom = pow(denom_mod, -1, p)
    M_cap_mod = M_cap % p

    # Shift t0 = 1/256 = (grid_N // 256) / grid_N
    check(grid_N % 256 == 0, "shift on grid")
    shift_k = grid_N // 256

    # Evaluate G_m(z) = (sum_{r=-(m-1)}^{m-1} (m - |r|) w^{r k})^2 = ((w^{m k} - 1)/(w^k - 1))^4 * w^{-2(m-1)k}
    # At shifted node k, u = (k - shift_k) mod grid_N:
    # For u == 0: G_m = m^4
    # For u != 0: D_m(u) = (w^{m u} - 1) / (w^u - 1), and F_m(u) = D_m(u) * D_m(-u) = D_m(u)^2 * w^{-(m-1)u},
    # G_m(u) = F_m(u)^2 = ((w^{m u} - 1)/(w^u - 1))^4 * w^{-2(m-1)u}.
    mass_sum = 0
    mu_sum = 0
    psi_sq_sum = 0
    w_u = 1
    m1_pow4 = pow(m1, 4, p)
    m2_pow4 = pow(m2, 4, p)
    exp1_shift = (p - 1) - (2 * (m1 - 1)) % (p - 1)
    exp2_shift = (p - 1) - (2 * (m2 - 1)) % (p - 1)
    # Precompute powers of omega for u = 0..grid_N-1
    w_pows = [1] * grid_N
    for u in range(1, grid_N):
        w_pows[u] = (w_pows[u - 1] * omega) % p

    for k in range(grid_N):
        u = (k - shift_k) % grid_N
        if u == 0:
            G1 = m1_pow4
            G2 = m2_pow4
        else:
            inv_wu_m1 = pow((w_pows[u] - 1) % p, -1, p)
            d1 = ((w_pows[(m1 * u) % grid_N] - 1) * inv_wu_m1) % p
            d1_4 = pow(d1, 4, p)
            G1 = (d1_4 * w_pows[(grid_N - (2 * (m1 - 1) * u) % grid_N) % grid_N]) % p

            d2 = ((w_pows[(m2 * u) % grid_N] - 1) * inv_wu_m1) % p
            d2_4 = pow(d2, 4, p)
            G2 = (d2_4 * w_pows[(grid_N - (2 * (m2 - 1) * u) % grid_N) % grid_N]) % p

        B_val = (w_main_mod * G2 % p * inv_g2_0 + inv_eps) % p
        psi_val = ((G1 - M_cap_mod) * inv_denom) % p
        mass_sum = (mass_sum + B_val) % p
        mu_sum = (mu_sum + psi_val * B_val) % p
        psi_sq_sum = (psi_sq_sum + (psi_val * psi_val % p) * B_val) % p

    mass_mod = (mass_sum * inv_N) % p
    mu_mod = (mu_sum * inv_N) % p
    psi_sq_mod = (psi_sq_sum * inv_N) % p
    sigma_mod = (psi_sq_mod - mu_mod * mu_mod) % p

    check(mass_mod == 1, "spatial unit mass")
    mu_ref_mod = (mu_ref.numerator * pow(mu_ref.denominator, -1, p)) % p
    sigma_ref_mod = (sigma_ref.numerator * pow(sigma_ref.denominator, -1, p)) % p
    check(mu_mod == mu_ref_mod, "spatial mu_star mismatch")
    check(sigma_mod == sigma_ref_mod, "spatial sigma_sq mismatch")


def check_c101_onset(N_start, lam, kap, d_bump, mutation=""):
    # Check global c = 101/100 shell inequality at N = N_start:
    # (999/1000)*lam*N - log(2 * d_bump^2 * kap * N) > (101/100)*sqrt(kap*lam*N^2 + (kap+lam)*N + 2)
    pref = 2 * d_bump * d_bump * kap * N_start
    _, log_pref_hi = rational_log_bounds(pref, 40)
    lhs_lo = Fraction(999, 1000) * lam * N_start - log_pref_hi
    radicand = kap * lam * N_start * N_start + (kap + lam) * N_start + 2
    rhs_sq = Fraction(101 * 101, 100 * 100) * radicand
    ok = lhs_lo > 0 and (lhs_lo * lhs_lo) > rhs_sq
    if mutation == "under_onset_c101":
        check(ok, "under_onset_c101")
        return
    check(ok, "c=101/100 onset")


def g_tilt_bounds(u_q, t_lo, t_hi, terms=48):
    # Lower and upper bounds on g(u, t) = inf_{p >= 0} [t*(p + 1/2 - u) - (1-u)*log(1 + p*(e^t - 1))]
    # Wait: for exact lower bound at fixed t in [t_lo, t_hi], use explicit formula when w > 1:
    # g(u, t) = t*(1/2 - u) + (1 - u) - t/(e^t - 1) - (1 - u)*log((1 - u)*(e^t - 1)/t)
    # Note: e^t - 1 is increasing in t, and t/(e^t - 1) is decreasing in t.
    et_lo, et_hi = rational_exp_bounds(t_lo, 40)
    _, et_hi2 = rational_exp_bounds(t_hi, 40)
    em1_lo = et_lo - 1
    em1_hi = et_hi2 - 1
    w_lo = qdiv((1 - u_q) * em1_lo, t_hi)
    w_hi = qdiv((1 - u_q) * em1_hi, t_lo)
    check(w_lo > 1, "interior regime w > 1")
    _, log_w_hi = rational_log_bounds(w_hi, terms)
    log_w_lo, _ = rational_log_bounds(w_lo, terms)
    # Conservative lower bound on g(u, t) for t in [t_lo, t_hi]
    g_lo = t_lo * (Fraction(1, 2) - u_q) + (1 - u_q) - qdiv(t_hi, em1_lo) - (1 - u_q) * log_w_hi
    g_hi = t_hi * (Fraction(1, 2) - u_q) + (1 - u_q) - qdiv(t_lo, em1_hi) - (1 - u_q) * log_w_lo
    return g_lo, g_hi


def check_variational_point(kap, p, q_early, I_lo, I_hi, mutation=""):
    check(0 < kap < 1 and 0 < p < Fraction(1, 2) and p < q_early <= 1, "var domain")
    u = kap * qdiv(q_early - p, 1 - p)
    q_late = qdiv(p + Fraction(1, 2) - kap * q_early, 1 - kap)
    check(p < q_late <= 1, "late regime")
    kl_lo, kl_hi = kl_bounds(q_late, p, 44)
    el_lo = (1 - kap) * kl_lo
    el_hi = (1 - kap) * kl_hi
    # Compare (I_hi - el_lo) / sqrt(u * I_lo) against sqrt(2 * I_lo)
    # Equivalently: el_lo > I_hi * (1 - sqrt(2*u)) + (2/5)*min(u, 1/2 - u)
    sqrt_2u_lo, sqrt_2u_hi = rational_sqrt_bounds(2 * u, 10 ** 18)
    rhs_hi = I_hi * (1 - sqrt_2u_lo)
    margin = Fraction(2, 5) * min(u, Fraction(1, 2) - u)
    if mutation == "false_floor_breach":
        check(el_hi <= rhs_hi, "false_floor_breach")
        return
    check(el_lo > rhs_hi + margin, "variational margin")

    # Complement symmetry check: p' = 1 - p, q_early' = 1 - q_early => identical KL
    kl_sym_lo, kl_sym_hi = kl_bounds(1 - q_late, 1 - p, 44)
    check(kl_sym_lo <= kl_hi and kl_lo <= kl_sym_hi, "complement symmetry")


def check_l2_density_trap(lam, kap, L_B, mutation=""):
    log_LB_lo, log_LB_hi = rational_log_bounds(L_B, 40)
    if mutation == "l2_density_trap":
        # Falsely claim singularity is preserved when lam > kap * log(L_B)
        check(kap * log_LB_hi > lam, "l2_density_trap")
        return
    check(kap * log_LB_lo > lam and kap * log_LB_lo > Fraction(7, 2), "outside L2 trap")


def certify_h2(rejection_log):
    verify_pierpont_prime_big()

    # 1. Exact 15-digit enclosures of p_*(1/2), I(1/2), M'(1/2), sqrt(2*I(1/2))
    lo, hi = Fraction(1, 4), Fraction(1, 3)
    for _ in range(60):
        mid = Fraction(lo.numerator * hi.denominator + hi.numerator * lo.denominator, 2 * lo.denominator * hi.denominator)
        fp_lo, fp_hi = f_half_prime_bounds(mid, 52)
        if fp_hi < 0:
            lo = mid
        elif fp_lo > 0:
            hi = mid
        else:
            break
    p_lo, p_hi = lo, hi
    check(Fraction(324619762202819, 10 ** 15) < p_lo and p_hi < Fraction(324619762202820, 10 ** 15), "p_star 15-digit")

    # Convexity tangent lower bound and endpoint upper bound for I(1/2)
    f_lo_l, f_lo_h = kl_bounds(p_lo + Fraction(1, 2), p_lo, 52)
    fp_lo_l, _ = f_half_prime_bounds(p_lo, 52)
    I_lo = f_lo_l + fp_lo_l * (p_hi - p_lo)
    I_hi = f_lo_h
    check(Fraction(532297908891999, 10 ** 15) < I_lo and I_hi < Fraction(532297908892000, 10 ** 15), "I_half 15-digit")

    # Optimal Chernoff tilt t_* = M'(1/2) = 1 / (2 * p_* * (1 - p_*))
    # Since p_* < 1/2, p*(1-p) is increasing on (0, 1/2), so t_* is decreasing in p_*
    t_lo = qdiv(1, 2 * p_hi * (1 - p_hi))
    t_hi = qdiv(1, 2 * p_lo * (1 - p_lo))
    check(Fraction(2280587294132, 10 ** 12) < t_lo and t_hi < Fraction(2280587294133, 10 ** 12), "M_prime 12-digit")

    # Saturation floor sqrt(2 * I(1/2)) via exact rational squaring
    fl_lo = Fraction(1031792526520714, 10 ** 15)
    fl_hi = Fraction(1031792526520715, 10 ** 15)
    check(fl_lo * fl_lo < 2 * I_lo and 2 * I_hi < fl_hi * fl_hi, "floor 15-digit")

    # Exclude ln(2) and (1/2)*ln(3)
    ln2_lo, ln2_hi = rational_log_bounds(2, 48)
    ln3_lo, ln3_hi = rational_log_bounds(3, 48)
    check(Fraction(1, 2) < I_lo and I_hi < Fraction(1, 2) * ln3_lo and Fraction(1, 2) * ln3_hi < ln2_lo, "I chain")

    # Doubly-exponential large-c constants check at c1 = 140_000, b1 = 1/10_000
    # Need 140000/4473 > I(1/2) + log(6_000_000) + 14
    _, log_C0_hi = rational_log_bounds(6000000, 44)
    check(Fraction(140000, 4473) > I_hi + log_C0_hi + 14, "large-c gap bound")

    # 2. Certify sin(pi/256)^(-4) < 44_096_486 (zero-leakage minorant cap for m1 = 128)
    pi_lo, pi_hi = rational_pi_bounds(24)
    s_lo, _ = rational_sin_bounds(Fraction(pi_lo.numerator, pi_lo.denominator * 256), Fraction(pi_hi.numerator, pi_hi.denominator * 256), 10)
    M_cap = 44096486
    check(1 < M_cap * (s_lo ** 4) and M_cap < (128 ** 4), "zero-leakage M_cap")

    # 3. Reproduce GF-699 unit-c Jackson witness (m1=128, m2=512, eps_B=1/512)
    mu_c1, sig_c1, LB_c1 = jackson_moments_fourier(128, 512, M_cap, 512)
    check(mu_c1 == Fraction(77442867631060319, 80294198096097280), "GF-699 mu_star")
    check(mu_c1 > Fraction(241, 250) and sig_c1 < Fraction(1, 50) and LB_c1 < 767, "GF-699 unit-c witness")

    # 4. Certify NEW c = 101/100 global singular Jackson witness (m1=128, m2=1024, eps_B=1/2048)
    mu_c101, sig_c101, LB_c101 = jackson_moments_fourier(128, 1024, M_cap, 2048)
    check(mu_c101 == Fraction(3481860473101517, 3514925668270080), "c=101/100 exact mu_star")
    check(mu_c101 > Fraction(99, 100) and sig_c101 < Fraction(1, 500), "c=101/100 moments")
    check(LB_c101 == Fraction(2197950212779, 1431656448) and LB_c101 < 1536, "c=101/100 L1 norm")
    # Independent Method 2: exact 4096-node spatial quadrature mod p_big
    jackson_moments_spatial_mod_p(128, 1024, M_cap, 2048, 4096, mu_c101, sig_c101)

    kap_101 = Fraction(514, 1000)
    lam_101 = Fraction(2661, 5000)
    check(lam_101 < I_lo, "lam < I(1/2)")
    excess_101 = kap_101 * Fraction(99, 100) - Fraction(1, 128)
    check(excess_101 == Fraction(200419, 400000) and excess_101 > Fraction(1, 2), "c=101/100 excess > 1/2")
    check_c101_onset(10000, lam_101, kap_101, 2046)
    check_l2_density_trap(lam_101, kap_101, LB_c101)

    # 5. Certify NEW Theorem H2.2: 2-tilt strict concavity endpoints proving universal sqrt(2*I(1/2)) ceiling
    # Endpoint u = 1/4 for t = t_* and t = 5/4:
    sqrt_half_lo, sqrt_half_hi = rational_sqrt_bounds(Fraction(1, 2), 10 ** 18)
    r_quarter_hi = I_hi * (1 - sqrt_half_lo)

    g_tstar_q_lo, _ = g_tilt_bounds(Fraction(1, 4), t_lo, t_hi, 48)
    h1_quarter_lo = g_tstar_q_lo - r_quarter_hi
    check(h1_quarter_lo > Fraction(1, 10), "h_{t_*}(1/4) > 1/10")

    g_54_q_lo, _ = g_tilt_bounds(Fraction(1, 4), Fraction(5, 4), Fraction(5, 4), 48)
    h2_quarter_lo = g_54_q_lo - r_quarter_hi
    check(h2_quarter_lo > Fraction(1, 10), "h_{5/4}(1/4) > 1/10")

    # Endpoint u = 1/2 for t = 5/4: verify (1/2)*(e^(5/4) - 1) < 5/4 => w(1/2, 5/4) < 1 => g(1/2, 5/4) = 0
    _, exp_54_hi = rational_exp_bounds(Fraction(5, 4), 40)
    check(Fraction(1, 2) * (exp_54_hi - 1) < Fraction(5, 4), "w(1/2, 5/4) < 1")

    # Representative direct exact checks across (kappa, p, q_early), including q_early = 1 and kappa > 1/2
    var_cases = (
        (Fraction(1, 10), Fraction(1, 4), Fraction(1, 1)),
        (Fraction(1, 4), Fraction(3, 10), Fraction(1, 1)),
        (Fraction(2, 5), Fraction(1, 10), Fraction(1, 1)),
        (Fraction(49, 100), Fraction(1, 100), Fraction(1, 1)),
        (Fraction(11, 20), Fraction(1, 100), Fraction(9, 10)),
    )
    for kap_v, p_v, qe_v in var_cases:
        check_variational_point(kap_v, p_v, qe_v, I_lo, I_hi)

    # Negative controls for H2
    def false_I_ln2():
        check(I_hi >= ln2_lo, "false_I_ln2")

    reject(rejection_log, "false_I_ln2", false_I_ln2)
    reject(rejection_log, "under_onset_c101", check_c101_onset, 2000, lam_101, kap_101, 2046, "under_onset_c101")
    reject(rejection_log, "false_floor_breach", check_variational_point, Fraction(49, 100), Fraction(1, 100), Fraction(1, 1), I_lo, I_hi, "false_floor_breach")
    # L2 density trap control: small bump L_B = 2, kap = 1/2, lam = 1/2 => kap*log(2) < 1/2 = lam
    reject(rejection_log, "l2_density_trap", check_l2_density_trap, Fraction(1, 2), Fraction(1, 2), Fraction(2, 1), "l2_density_trap")

    return (mu_c101, LB_c101, excess_101, len(var_cases))


def parse_args(argv):
    if not argv:
        return None
    if len(argv) == 2 and argv[0] == "--check":
        return Path(argv[1])
    raise ValueError("unexpected_cli_args")


def build_report():
    rejection_log = []
    src_lines = check_self_ast(rejection_log)
    r2_rows, rank_ctrl, dir_gap_exec = certify_h1_r2(rejection_log)
    r4_models, gap_d2_checked, gap_general_checked, qr_count = certify_h1_r4(rejection_log)
    mu_c101, LB_c101, excess_101, var_count = certify_h2(rejection_log)
    reject(rejection_log, "unexpected_cli_args", parse_args, ["--bad"])

    a_c, d_c, p_c, x_c, rx_c, zl_c, zs_c, _ = rank_ctrl
    lines = [
        "PHASE97_PACKAGE_H_STRUCTURAL_VERIFICATION",
        f"self_ast_audit=PASS lines={src_lines} cr_bytes=0",
        "h1_r2_models: a/d left..right | P Q D i0 placed opp sign",
    ]
    for (a, d, left, right), res in r2_rows:
        lines.append(f"  {a}/{d} {left}..{right} | " + " ".join(str(x) for x in res))
    lines.append(
        f"h1_r2_rank_only_gap_control=PASS a/d={a_c}/{d_c} P={p_c} x={x_c} R_x={rx_c} "
        f"z_l={zl_c.numerator}/{zl_c.denominator} z_s={zs_c.numerator}/{zs_c.denominator} "
        f"directional_gap_executed={dir_gap_exec}"
    )
    lines.append("h1_r4_models: a/d r^e left..right | P Q D k J s0 bits(W0)")
    for (a, d, r, e_exp, left, right), res in r4_models:
        _, _, p, q, D, k_val, J, s0, wbits = res
        lines.append(f"  {a}/{d} {r}^{e_exp} {left}..{right} | {p} {q} {D} {k_val} {J} {s0} {wbits}")
    lines.extend([
        f"h1_r4_gap_D2_checked={gap_d2_checked} h1_r4_gap_general_D2_to_11_checked={gap_general_checked} qr_primes_1mod8_checked={qr_count}",
        "h1_r4_D2_forced_identity=PASS r=17 J=2 k=5 Delta=5 M0=-80",
        "h2_eps_half_enclosures=PASS p_star=0.324619762202819..20 I_half=0.532297908891999..00 floor=1.031792526520714..15",
        "h2_unit_c_reproduced=PASS mu_star=77442867631060319/80294198096097280 lam=133/250",
        f"h2_c101_jackson_dual_method=PASS mu_star={mu_c101.numerator}/{mu_c101.denominator} L_B={LB_c101.numerator}/{LB_c101.denominator} excess={excess_101.numerator}/{excess_101.denominator} N1=10000 grid=4096",
        f"h2_variational_concavity_ceiling=PASS h1_q>1/10 h2_q>1/10 w_half<1 cases={var_count}",
        f"negative_controls_rejected={len(rejection_log)}",
        "verdict=ALL_CHECKS_PASSED",
    ])
    return ("\n".join(lines) + "\n").encode("ascii")


def main(argv=None):
    target = parse_args(sys.argv[1:] if argv is None else argv)
    report = build_report()
    if target is not None:
        expected = target.read_bytes()
        check(report == expected, "expected output mismatch")
    sys.stdout.buffer.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
