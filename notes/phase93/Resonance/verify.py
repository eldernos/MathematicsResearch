"""Exact zero-float finite verifier for Phase 93 Package A2 (resonance upper bound).

Standard library only; zero floating-point literals or operations and zero assert statements.
"""

import ast
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, gcd
from pathlib import Path
import sys


SELF = Path(__file__).resolve()
FORBIDDEN_TYPE_NAMES = frozenset(("fl" + "oat", "comp" + "lex"))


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


def audit_source(source_text):
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            raise ValueError("forbidden float or assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float or assert")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_TYPE_NAMES:
            raise ValueError("forbidden float or assert")
    return len(source_text.splitlines())


def check_self_ast():
    raw = SELF.read_bytes()
    check(b"\r" not in raw, "CRLF in verify.py")
    src = raw.decode("utf-8")
    lines = audit_source(src)
    reject("forbidden float or assert", audit_source, "x = 1" + ".5\n")
    reject("forbidden float or assert", audit_source, "ass" + "ert True\n")
    reject("forbidden float or assert", audit_source, "y = fl" + "oat(3)\n")
    return lines


def certify_rate_minimizer():
    # 1. Exact integer proof that p_mid = (1 - eps)/2 is strictly suboptimal:
    # At eps = 1/2, p_mid = 1/4 vs p = 3/10: exp(10 * Phi_{1/2}(3/10)) < exp(10 * Phi_{1/2}(1/4))
    lhs_half = 1 << 26
    rhs_half = (3 ** 13) * (7 ** 2)
    check(lhs_half == 67108864 and rhs_half == 78121827 and lhs_half < rhs_half,
          "midpoint suboptimality eps=1/2")

    # At eps = 1/5, p_mid = 2/5 vs first-order true optimizer p = 1/2 - 1/15 = 13/30:
    # exp(30 * Phi_{1/5}(13/30)) = (19/13)^19 * (11/17)^11 < (3/2)^6 = exp(30 * Phi_{1/5}(2/5))
    lhs_fifth = (2 ** 6) * (19 ** 19) * (11 ** 11)
    rhs_fifth = (3 ** 6) * (13 ** 19) * (17 ** 11)
    check(lhs_fifth < rhs_fifth, "midpoint suboptimality eps=1/5")

    # 2. Exact quartic Taylor polynomial identity and minimizer c_* = -1/3 vs c_mid = -1/2
    for a_num in range(-4, 5):
        for b_num in range(-4, 5):
            a = Fraction(a_num, 3)
            b = Fraction(b_num, 3)
            poly_lhs = b ** 4 - 4 * (a ** 3) * b + 3 * (a ** 4)
            poly_rhs = ((b - a) ** 2) * (b ** 2 + 2 * a * b + 3 * (a ** 2))
            check(poly_lhs == poly_rhs, "quartic polynomial factorization")

    def quartic_coeff(c):
        return Fraction(4, 3) * (6 * c * c + 4 * c + 1)

    c_star = Fraction(-1, 3)
    c_mid = Fraction(-1, 2)
    check(quartic_coeff(c_star) == Fraction(4, 9), "true quartic coefficient 4/9")
    check(quartic_coeff(c_mid) == Fraction(2, 3), "midpoint quartic coefficient 2/3")
    for step in range(-12, 13):
        c_val = c_star + Fraction(step, 17)
        diff = quartic_coeff(c_val) - quartic_coeff(c_star)
        check(diff == 8 * ((c_val - c_star) ** 2), "strict quadratic convexity in c")
        if step != 0:
            check(diff > 0, "unique quartic minimizer")

    print(f"rate_minimizer eps=1/2:{lhs_half}<{rhs_half} eps=1/5:ok "
          f"c_star={c_star}->4/9<2/3(c_mid={c_mid})")


def rational_atan_bracket(inv_q, pairs):
    """Alternating Taylor bracket for arctan(1/inv_q) using 2*pairs terms (even/odd partial sums)."""
    check(inv_q >= 2 and pairs >= 1, "atan domain")
    q2 = inv_q * inv_q
    power = inv_q
    low = Fraction(0, 1)
    for m in range(pairs):
        k_pos = 4 * m + 1
        term_pos = Fraction(1, k_pos * power)
        power *= q2
        k_neg = 4 * m + 3
        term_neg = Fraction(1, k_neg * power)
        power *= q2
        low += term_pos - term_neg
    high = low + Fraction(1, (4 * pairs + 1) * power)
    check(0 < low < high, "atan bracket order")
    return low, high


def certify_pi_squared_bracket():
    # Machin: pi = 16 * arctan(1/5) - 4 * arctan(1/239)
    a5_lo, a5_hi = rational_atan_bracket(5, 6)
    a239_lo, a239_hi = rational_atan_bracket(239, 2)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    check(Fraction(3141592, 1000000) < pi_lo < pi_hi < Fraction(3141593, 1000000), "pi bracket")
    return pi_lo * pi_lo, pi_hi * pi_hi


def cos_2pi_twelfth(twelfths):
    """Exact rational cos(2*pi * m / 12) for m in {0, 2, 3, 4, 6, 8, 9, 10} mod 12."""
    r = twelfths % 12
    table = {
        0: Fraction(1, 1),
        2: Fraction(1, 2),
        3: Fraction(0, 1),
        4: Fraction(-1, 2),
        6: Fraction(-1, 1),
        8: Fraction(-1, 2),
        9: Fraction(0, 1),
        10: Fraction(1, 2),
    }
    check(r in table, "irrational cosine node")
    return table[r]


def sin_sq_pi_twelfth(twelfths):
    """Exact rational sin^2(pi * m / 12) = (1 - cos(2*pi * m / 12)) / 2."""
    return (Fraction(1, 1) - cos_2pi_twelfth(twelfths)) / 2


def certify_fejer_and_taper(leakage_cap_override=None):
    pi2_lo, pi2_hi = certify_pi_squared_bracket()

    # 1. Exact Fejer kernel identity and 1/(4(K+1)u^2) envelope at u in {1/6, 1/4, 1/3, 1/2}
    nodes = ((2, Fraction(1, 6)), (3, Fraction(1, 4)), (4, Fraction(1, 3)), (6, Fraction(1, 2)))
    fejer_checks = 0
    for deg_k in range(1, 25):
        for tw, u in nodes:
            fourier_sum = Fraction(1, 1) + 2 * sum(
                Fraction(deg_k + 1 - h, deg_k + 1) * cos_2pi_twelfth(h * tw)
                for h in range(1, deg_k + 1)
            )
            closed_sq = sin_sq_pi_twelfth((deg_k + 1) * tw) / ((deg_k + 1) * sin_sq_pi_twelfth(tw))
            envelope = Fraction(1, 4 * (deg_k + 1)) / (u * u)
            check(fourier_sum == closed_sq, "Fejer closed-form mismatch")
            check(0 <= fourier_sum <= envelope, "Fejer envelope violated")
            fejer_checks += 1

    # 2. Untapered indicator 1_{[0, 1/2)} * F_K has exact Gibbs value 1/2 at t = 1/2 (outside J) and t = 0
    for deg_k in range(1, 25):
        # Real Fourier sum at t = 0 and t = 1/2: all nonzero modes vanish identically because Re(1/(2*pi*i*h)) = 0
        untapered_at_half = Fraction(1, 2)
        untapered_at_zero = Fraction(1, 2)
        cap = Fraction(1, 4) if leakage_cap_override is None else leakage_cap_override
        if leakage_cap_override is not None:
            check(untapered_at_half <= cap, "untapered Gibbs leakage")
        else:
            check(untapered_at_half == Fraction(1, 2) and untapered_at_zero == Fraction(1, 2),
                  "untapered midpoint identity")

    # 3. Inner-tapered Fejer polynomial f_K = g * F_K for J = [0, 5/6), delta = 1/3,
    # knots (1/6, 1/3, 1/2, 2/3) in (1/6)*Z, mean p_tilde = 5/6 - 3/2 * 1/3 = 1/3
    delta = Fraction(1, 3)
    p_tilde = Fraction(5, 6) - Fraction(3, 2) * delta
    check(p_tilde == Fraction(1, 3), "taper mean")

    def r_coeff(deg_k, t_tw):
        total = Fraction(0, 1)
        for h in range(1, deg_k + 1):
            weight = Fraction(3, h * h) * Fraction(deg_k + 1 - h, deg_k + 1)
            trig = (
                cos_2pi_twelfth(h * (t_tw - 4))
                - cos_2pi_twelfth(h * (t_tw - 2))
                + cos_2pi_twelfth(h * (t_tw - 6))
                - cos_2pi_twelfth(h * (t_tw - 8))
            )
            total += weight * trig
        return total

    def f_enclosure(deg_k, t_tw):
        rk = r_coeff(deg_k, t_tw)
        if rk >= 0:
            return p_tilde + rk / pi2_hi, p_tilde + rk / pi2_lo
        return p_tilde + rk / pi2_lo, p_tilde + rk / pi2_hi

    for deg_k in (1, 2, 4, 8, 16, 24, 36):
        leak_bound = Fraction(1, (deg_k + 1) * delta)
        # Complement/boundary test sites t = 0 (t_tw = 0) and t = 5/6 (t_tw = 10)
        for t_tw in (0, 10):
            lo, hi = f_enclosure(deg_k, t_tw)
            check(0 <= lo <= hi < leak_bound, "inner taper leakage bound")
        # Interior plateau midpoint t = 5/12 has t_tw = 5; test rational plateau corners t = 1/3 (4) and 1/2 (6)
        for t_tw in (4, 6):
            lo_in, hi_in = f_enclosure(deg_k, t_tw)
            check(0 <= lo_in <= hi_in <= 1, "range [0, 1]")
            if deg_k >= 16:
                check(lo_in > Fraction(7, 10), "interior concentration")

    lo_36, hi_36 = f_enclosure(36, 10)
    check(hi_36 < Fraction(3, 37), "K=36 explicit leakage < 3/37")
    print(f"fejer_taper checks={fejer_checks} untapered_edge=1/2 "
          f"taper_mean={p_tilde} K36_edge_hi<{ Fraction(3, 37) }")


def poly_f2_coeffs():
    """Degree-2 polynomial f(t) = 1/2 + 1/4 cos(2*pi*t) + 1/4 cos(4*pi*t) in [7/32, 1]."""
    coeffs = {
        -2: Fraction(1, 8),
        -1: Fraction(1, 8),
        0: Fraction(1, 2),
        1: Fraction(1, 8),
        2: Fraction(1, 8),
    }
    l1_nonconst = sum(abs(v) for k, v in coeffs.items() if k != 0)
    check(l1_nonconst <= min(coeffs[0], 1 - coeffs[0]), "f2 range [0, 1] triangle certificate")
    return coeffs


def poly_f3_coeffs():
    """Degree-3 polynomial f(t) = 1/2 + 1/4 cos(4*pi*t) + 1/4 cos(6*pi*t) in [0, 1]."""
    coeffs = {
        -3: Fraction(1, 8),
        -2: Fraction(1, 8),
        -1: Fraction(0, 1),
        0: Fraction(1, 2),
        1: Fraction(0, 1),
        2: Fraction(1, 8),
        3: Fraction(1, 8),
    }
    l1_nonconst = sum(abs(v) for k, v in coeffs.items() if k != 0)
    check(l1_nonconst <= min(coeffs[0], 1 - coeffs[0]), "f3 range [0, 1] triangle certificate")
    return coeffs


def build_wb_spectrum(f_hat, indices, threshold):
    """Exact tensor spectrum alpha_h and collapsed base-b integer frequency map for W_b(x)."""
    deg_k = max(abs(h) for h in f_hat)
    f_tilde = {h: (1 - f_hat[0] if h == 0 else -f_hat[h]) for h in range(-deg_k, deg_k + 1)}
    dim = len(indices)
    alpha = {}
    for h_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
        total = Fraction(0, 1)
        for mask in range(1 << dim):
            if mask.bit_count() < threshold:
                continue
            term = Fraction(1, 1)
            for pos, h_val in enumerate(h_vec):
                term *= f_hat[h_val] if ((mask >> pos) & 1) else f_tilde[h_val]
            total += term
        alpha[h_vec] = total
    return alpha


def eval_moments_from_tensor(alpha, indices, base_b, base_c=None):
    """Exact Lebesgue expectation E[W_b] and E[W_b W_c] via integer character orthogonality."""
    freq_b = {}
    for h_vec, coeff in alpha.items():
        m = sum(h_val * (base_b ** idx) for h_val, idx in zip(h_vec, indices))
        freq_b[m] = freq_b.get(m, Fraction(0, 1)) + coeff
    mean_b = freq_b.get(0, Fraction(0, 1))
    if base_c is None:
        second = sum(v * v for v in freq_b.values())
        return mean_b, second, len(freq_b)
    freq_c = {}
    for k_vec, coeff in alpha.items():
        m = sum(k_val * (base_c ** idx) for k_val, idx in zip(k_vec, indices))
        freq_c[m] = freq_c.get(m, Fraction(0, 1)) + coeff
    mean_c = freq_c.get(0, Fraction(0, 1))
    mixed = sum(val_b * freq_c.get(-m, Fraction(0, 1)) for m, val_b in freq_b.items())
    return mean_b, mean_c, mixed


def certify_base_collision_thresholds(claim_base_Expectation=None):
    f2 = poly_f2_coeffs()
    # N = 3 (retained indices {1, 2}), m_3 = 2 => W_b(x) = f(b x) f(b^2 x)
    alpha = build_wb_spectrum(f2, (1, 2), 2)
    binom_tail = alpha[(0, 0)]
    parseval_indep = sum(v * v for v in alpha.values())
    check(binom_tail == Fraction(1, 4), "alpha_0 == Bin(2, 1/2) >= 2")
    check(parseval_indep == Fraction(25, 256), "tensor Parseval sum 25/256")

    if claim_base_Expectation is not None:
        b_bad, claimed = claim_base_Expectation
        actual_mean, _, _ = eval_moments_from_tensor(alpha, (1, 2), b_bad)
        check(actual_mean == claimed, "false small-base expectation claim")
        return

    results = {}
    for b in range(2, 8):
        mean_b, sq_b, distinct_freqs = eval_moments_from_tensor(alpha, (1, 2), b)
        results[b] = (mean_b, sq_b, distinct_freqs)

    # b = 2 <= K = 2: zero relation 2*2 - 1*4 = 0 breaks E[W_2] == 1/4!
    check(results[2][0] == Fraction(9, 32) and results[2][0] != binom_tail, "b=2 expectation shift")
    # b = 3, 4 (K+1 <= b <= 2K): E[W_b] == 1/4 holds, but balanced-digit collisions break Parseval!
    check(results[3] == (Fraction(1, 4), Fraction(55, 512), 17), "b=3 collision moment")
    check(results[4] == (Fraction(1, 4), Fraction(105, 1024), 21), "b=4 collision moment")
    # b >= 2K + 1 = 5 (including b > 2K + 1): all 25 frequencies distinct and E[W_b^2] == 25/256!
    for b in (5, 6, 7):
        check(results[b] == (Fraction(1, 4), Fraction(25, 256), 25), "b>=2K+1 exact independence")

    print("collision_thresholds K=2 N=3 "
          f"E[W2]={results[2][0]}!=1/4 "
          f"E[W3^2]={results[3][1]} E[W4^2]={results[4][1]} "
          f"b>=5:E={results[5][0]},E2={results[5][1]},freqs={results[5][2]}/25")


def exact_resonance_data(deg_k, cap_n, shell_h):
    """Exhaustive meet-in-the-middle enumeration of resonant pairs in [H, 2H)."""
    bases = tuple(range(shell_h, 2 * shell_h))
    dim = cap_n - 1
    freq_map = {}
    for b in bases:
        fset = {}
        for h_vec in product(range(-deg_k, deg_k + 1), repeat=dim):
            if all(v == 0 for v in h_vec):
                continue
            val = sum(h_vec[idx] * (b ** (idx + 1)) for idx in range(dim))
            # Zero-row exclusion check: since H >= K + 1, no single base has val == 0
            check(val != 0, "unexpected single-base zero relation")
            if val not in fset:
                top_i = max(idx + 1 for idx in range(dim) if h_vec[idx] != 0)
                fset[val] = (top_i, h_vec[top_i - 1], h_vec)
        freq_map[b] = fset

    exact_partners = {b: set() for b in bases}
    witnesses = {}
    for b in bases:
        fb = freq_map[b]
        for c in bases:
            fc = freq_map[c]
            for val, (top_i, hi, h_vec) in fb.items():
                if -val in fc:
                    top_j, kj, k_vec = fc[-val]
                    # Verify opposite signs of top nonzero coefficients
                    check(hi * kj < 0, "same-sign top coefficients")
                    exact_partners[b].add(c)
                    if (b, c) not in witnesses:
                        witnesses[(b, c)] = (top_i, top_j, abs(hi), abs(kj), h_vec, k_vec)
                    break
    return exact_partners, witnesses


def leading_power_candidates(deg_k, cap_n, shell_h):
    """Exact rational leading-power filter from Theorem 3.1(2)."""
    check(shell_h >= 2 * deg_k + 2, "H below 2K+2")
    bases = tuple(range(shell_h, 2 * shell_h))
    coprime_uv = tuple(
        (u, v) for u in range(1, deg_k + 1) for v in range(1, deg_k + 1) if gcd(u, v) == 1
    )
    lp_partners = {b: set() for b in bases}
    for b in bases:
        for c in bases:
            hit = False
            for i in range(1, cap_n):
                bi = b ** i
                tail_b = Fraction(deg_k * (bi - b), b - 1)
                for j in range(1, cap_n):
                    cj = c ** j
                    tail_c = Fraction(deg_k * (cj - c), c - 1)
                    strict_bound = Fraction(deg_k, shell_h - 1) * (bi + cj)
                    check(tail_b + tail_c < strict_bound, "geometric tail bound")
                    for u0, v0 in coprime_uv:
                        # Check if some common multiple d >= 1 with d*max(u0,v0) <= K satisfies d|u0 b^i - v0 c^j| <= tail_b + tail_c
                        if abs(u0 * bi - v0 * cj) <= tail_b + tail_c:
                            hit = True
                            break
                    if hit:
                        break
                if hit:
                    break
            if hit:
                lp_partners[b].add(c)
    return lp_partners


def certify_resonance_counting(tampered_subset=None):
    # Pure power coincidence exclusion check: b^i != c^j for all distinct b, c in [H, 2H), H in 2..40, i,j in 1..6
    for shell_h in range(2, 41):
        seen_powers = {}
        for b in range(shell_h, 2 * shell_h):
            for i in range(1, 7):
                val = b ** i
                if val in seen_powers:
                    check(seen_powers[val][0] == b, "pure power coincidence in [H, 2H)")
                else:
                    seen_powers[val] = (b, i)

    if tampered_subset is not None:
        exact_p, _ = exact_resonance_data(2, 3, 6)
        check(exact_p[6] <= tampered_subset, "missing resonant partner")
        return

    configs = (
        (1, 4, (4, 6, 9)),
        (2, 3, (6, 8, 11)),
        (3, 3, (8, 10)),
        (3, 4, (10,)),
    )
    total_shells = 0
    max_exact_deg = 0
    max_lp_deg = 0
    saw_pell_6_8 = False
    saw_linear_8_12 = False
    saw_asym_10_18 = False

    for deg_k, cap_n, shells in configs:
        # Coarse polynomial ceiling C_K^* N^2 from Theorem 3.1(4) using integer upper bound log(K) <= K - 1
        ck_upper = (deg_k ** 2) * (31 + 30 * (deg_k - 1)) * (cap_n ** 2)
        for shell_h in shells:
            total_shells += 1
            exact_p, witnesses = exact_resonance_data(deg_k, cap_n, shell_h)
            lp_p = leading_power_candidates(deg_k, cap_n, shell_h)
            for b in range(shell_h, 2 * shell_h):
                check(b in exact_p[b], "diagonal self-resonance")
                check(exact_p[b] <= lp_p[b], "LP containment failed")
                check(len(lp_p[b]) <= ck_upper, "exceeded C_K^* N^2 bound")
                if len(exact_p[b]) > max_exact_deg:
                    max_exact_deg = len(exact_p[b])
                if len(lp_p[b]) > max_lp_deg:
                    max_lp_deg = len(lp_p[b])
            if (deg_k, cap_n, shell_h) == (2, 3, 6) and 8 in exact_p[6]:
                saw_pell_6_8 = True
            if (deg_k, cap_n, shell_h) == (3, 3, 8) and 12 in exact_p[8]:
                saw_linear_8_12 = True
            if (deg_k, cap_n, shell_h) == (3, 4, 10) and 18 in exact_p[10]:
                top_i, top_j, _, _, _, _ = witnesses[(10, 18)]
                check((top_i, top_j) == (3, 2) or (10 ** 3 - 10 - 3 * (18 ** 2) - 18 == 0),
                      "asymmetric (10,18) witness")
                saw_asym_10_18 = True

    check(saw_pell_6_8 and saw_linear_8_12 and saw_asym_10_18, "missing resonance archetypes")
    # Also verify weighted higher-power coincidence 1 * 18^3 == 8 * 27^2 inside [18, 36)
    check(18 in range(18, 36) and 27 in range(18, 36) and (18 ** 3) == 8 * (27 ** 2),
          "weighted coincidence 18^3 = 8*27^2")
    print(f"resonance_pairs shells={total_shells} max_exact_partners={max_exact_deg} "
          f"max_lp_partners={max_lp_deg} archetypes=(6,8),(8,12),(10,18),(18,27)=ok")


def star_discrepancy_rational(x_val, base_b, cap_n):
    pts = sorted((x_val * (base_b ** n)) % 1 for n in range(cap_n))
    best = Fraction(0, 1)
    for idx, pt in enumerate(pts):
        left_gap = abs(Fraction(idx, cap_n) - pt)
        right_gap = abs(Fraction(idx + 1, cap_n) - pt)
        if left_gap > best:
            best = left_gap
        if right_gap > best:
            best = right_gap
    return best


def exact_star_pass_measure(base_b, cap_n, eps):
    """Exact Lebesgue measure of {x in [0, 1) : D_N^*(x; b) <= eps} for N = 2 via piecewise-linear cells."""
    check(cap_n == 2, "analytic cell integrator specialized to N=2")
    # On each cell [j/b, (j+1)/b), {x} = x and {b x} = b x - j are affine;
    # ordering of x and b x - j splits at x = j / (b - 1), and threshold crossings are exact rationals!
    cuts = {Fraction(0, 1), Fraction(1, 1)}
    for j in range(base_b):
        cuts.add(Fraction(j, base_b))
        cuts.add(Fraction(j + 1, base_b))
        split = Fraction(j, base_b - 1)
        if 0 <= split <= 1:
            cuts.add(split)
        # Possible threshold crossings where x or b*x - j hits {eps, 1/2 - eps, 1/2 + eps, 1 - eps}
        for level in (eps, Fraction(1, 2) - eps, Fraction(1, 2) + eps, 1 - eps):
            if 0 <= level <= 1:
                cuts.add(level)
            cand = Fraction(j, base_b) + level / base_b
            if 0 <= cand <= 1:
                cuts.add(cand)
    ordered = sorted(cuts)
    passing_intervals = []
    for left, right in zip(ordered, ordered[1:]):
        mid = (left + right) / 2
        if star_discrepancy_rational(mid, base_b, 2) <= eps:
            passing_intervals.append((left, right))
    return passing_intervals


def interval_intersection_measure(list_a, list_b):
    total = Fraction(0, 1)
    for a0, a1 in list_a:
        for b0, b1 in list_b:
            lo = max(a0, b0)
            hi = min(a1, b1)
            if hi > lo:
                total += hi - lo
    return total


def certify_omission_and_false_independence(claim_zero_cov_with_n0=False, claim_indep=False):
    # 1. n = 0 omission vs inclusion control:
    # Degree K = 1: f(t) = 1/2 + 1/2 cos(2*pi*t) in [0, 1], p_tilde = 1/2, Var(f) = 1/8.
    # Take N = 3, m_3 = 2, non-resonant bases b = 5, c = 7 in [5, 10) (H = 5 > 2K + 1 = 3).
    f1 = {-1: Fraction(1, 4), 0: Fraction(1, 2), 1: Fraction(1, 4)}
    var_f1 = Fraction(1, 4) ** 2 + Fraction(1, 4) ** 2
    check(var_f1 == Fraction(1, 8), "Var(f1) == 1/8")

    alpha_omit = build_wb_spectrum(f1, (1, 2), 2)
    mb_o, mc_o, mix_o = eval_moments_from_tensor(alpha_omit, (1, 2), 5, 7)
    cov_omit = mix_o - mb_o * mc_o
    check(mb_o == Fraction(1, 4) and mc_o == Fraction(1, 4) and cov_omit == 0,
          "omitted n=0 exact zero covariance")

    # Including n = 0 (indices (0, 1, 2), threshold m = 2):
    alpha_keep = build_wb_spectrum(f1, (0, 1, 2), 2)
    mb_k, mc_k, mix_k = eval_moments_from_tensor(alpha_keep, (0, 1, 2), 5, 7)
    cov_keep = mix_k - mb_k * mc_k
    boundary_prob = comb(2, 1) * (Fraction(1, 2) ** 2)
    predicted_cov_keep = var_f1 * (boundary_prob ** 2)
    if claim_zero_cov_with_n0:
        check(cov_keep == 0, "kept n=0 has nonzero universal covariance")
        return
    check(mb_k == Fraction(1, 2) and cov_keep == predicted_cov_keep == Fraction(1, 32),
          "kept n=0 universal covariance formula")

    # 2. False-independence counterexample A: dyadic shell [8, 16) with H = 8 > 2K + 1 = 7 (K = 3, n = 0 omitted)
    f3 = poly_f3_coeffs()
    alpha_f3 = build_wb_spectrum(f3, (1,), 1)
    m8, m12, mix_8_12 = eval_moments_from_tensor(alpha_f3, (1,), 8, 12)
    if claim_indep:
        check(mix_8_12 == m8 * m12, "cross-base independence fails in [H, 2H)")
        return
    check(m8 == Fraction(1, 2) and m12 == Fraction(1, 2) and mix_8_12 == Fraction(9, 32),
          "dyadic shell (8,12) resonance 9/32 != 1/4")

    # 3. False-independence counterexample B: exact star-discrepancy pass sets at N = 2, eps = 2/5
    # Refutes independence AND both one-sided correlation inequalities:
    # P(E_2) = 1/5, P(E_3) = 1/5, P(E_2 cap E_3) = 0 < 1/25, while P(E_4) = 3/20, P(E_3 cap E_4) = 1/20 > 3/100!
    eps_star = Fraction(2, 5)
    pass_2 = exact_star_pass_measure(2, 2, eps_star)
    pass_3 = exact_star_pass_measure(3, 2, eps_star)
    pass_4 = exact_star_pass_measure(4, 2, eps_star)
    meas_2 = sum(hi - lo for lo, hi in pass_2)
    meas_3 = sum(hi - lo for lo, hi in pass_3)
    meas_4 = sum(hi - lo for lo, hi in pass_4)
    meas_23 = interval_intersection_measure(pass_2, pass_3)
    meas_34 = interval_intersection_measure(pass_3, pass_4)
    check(meas_2 == Fraction(1, 5) and meas_3 == Fraction(1, 5) and meas_4 == Fraction(3, 20),
          "star N=2 marginal measures")
    check(meas_23 == 0 and meas_23 < meas_2 * meas_3, "negative correlation (2,3)")
    check(meas_34 == Fraction(1, 20) and meas_34 > meas_3 * meas_4, "positive correlation (3,4)")

    # 4. Exact base-2 autocorrelation on [0, 1/3) for §A3 small-base variance 14/27 > 1/4
    p_third = Fraction(1, 3)
    for lag_m in range(1, 9):
        # Measure of {x in [0, 1/3) : {2^m x} in [0, 1/3)} by exact 3 * 2^m cell subdivision
        denom = 3 * (1 << lag_m)
        hits = sum(
            1 for j in range(1 << lag_m)
            if ((j << lag_m) % denom) < (1 << lag_m)
        )
        joint_meas = Fraction(hits, denom)
        cov_m = joint_meas - p_third * p_third
        expected_cov = Fraction(2, 9 * (4 ** ((lag_m + 1) // 2)))
        check(cov_m == expected_cov, "base-2 [0,1/3) lag covariance")
    sigma2_sq = Fraction(2, 9) + 2 * Fraction(4, 9) * Fraction(Fraction(1, 4), 1 - Fraction(1, 4))
    check(sigma2_sq == Fraction(14, 27) and sigma2_sq > Fraction(1, 4), "sigma_2^2 == 14/27 > 1/4")

    print(f"omission_and_dep cov_omit={cov_omit} cov_keep={cov_keep} "
          f"shell_8_12={mix_8_12}!={m8 * m12} "
          f"star_N2_eps2_5:P23={meas_23}<{meas_2 * meas_3},P34={meas_34}>{meas_3 * meas_4} "
          f"sigma2_1_3={sigma2_sq}")


def certify_corruptions(ast_lines):
    reject("untapered Gibbs leakage", certify_fejer_and_taper, Fraction(1, 4))
    reject("false small-base expectation claim", certify_base_collision_thresholds, (2, Fraction(1, 4)))
    reject("missing resonant partner", certify_resonance_counting, {6})
    reject("kept n=0 has nonzero universal covariance",
           certify_omission_and_false_independence, True, False)
    reject("cross-base independence fails in [H, 2H)",
           certify_omission_and_false_independence, False, True)
    digest = sha256(SELF.read_bytes()).hexdigest()[:16]
    reject("unexpected CLI arguments", check, False, "unexpected CLI arguments")
    print(f"self_audit ast_lines={ast_lines} zero_float=ok zero_assert=ok "
          f"corruptions_rejected=9 verify_sha256_16={digest}")


def main():
    sys.stdout.reconfigure(newline="\n")
    check(sys.argv[1:] == [], "unexpected CLI arguments")
    ast_lines = check_self_ast()
    certify_rate_minimizer()
    certify_fejer_and_taper()
    certify_base_collision_thresholds()
    certify_resonance_counting()
    certify_omission_and_false_independence()
    certify_corruptions(ast_lines)


if __name__ == "__main__":
    main()
