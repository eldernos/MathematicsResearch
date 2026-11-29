"""Exact finite certificates for Phase 28 Track A (A1-A6). Run with python -B."""

import ast
import io
import tokenize
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path

import phase27_lambert_frontier as previous

SCALE = previous.SCALE
EXACT_COUNT = 0
ENCL_COUNT = 0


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


def ceil_s(x):
    """Exact directed upper rounding of Fraction x to the 2^{-100} grid."""
    return F(previous.ce_s(x), SCALE)


def floor_s(x):
    """Exact directed lower rounding of Fraction x to the 2^{-100} grid."""
    return F(previous.fl_s(x), SCALE)


def audit():
    """AST + tokenizer zero-float audit over Phase 28 and imported Phase 27 scripts."""
    forbidden = {
        "float", "complex", "eval", "exec", "log", "log2", "log10",
        "sqrt", "exp", "sin", "cos", "pow",
    }
    for path in (Path(__file__), Path(previous.__file__)):
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant):
                check_exact(
                    not isinstance(node.value, (float, complex)),
                    f"float/complex literal at {path}:{node.lineno}",
                )
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
                check_exact(
                    not (
                        isinstance(node.right, ast.UnaryOp)
                        and isinstance(node.right.op, ast.USub)
                        and isinstance(node.right.operand, ast.Constant)
                    ),
                    f"negative constant power at {path}:{node.lineno}",
                )
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    # Built-in pow with 3 arguments uses exact modular integer arithmetic.
                    check_exact(
                        node.func.id not in forbidden
                        or (node.func.id == "pow" and len(node.args) == 3),
                        f"forbidden call {node.func.id} at {path}:{node.lineno}",
                    )
                if isinstance(node.func, ast.Attribute):
                    check_exact(
                        node.func.attr not in forbidden,
                        f"forbidden attr {node.func.attr} at {path}:{node.lineno}",
                    )
        # Independent tokenizer check: no floating-point number tokens anywhere.
        for tok in tokenize.generate_tokens(io.StringIO(source).readline):
            if tok.type == tokenize.NUMBER:
                s = tok.string.lower()
                check_exact(
                    "." not in s and "e" not in s and "j" not in s,
                    f"float/complex token {tok.string!r} at {path}:{tok.start[0]}",
                )
    print("AST + tokenizer zero-float audit passed (Phase 28 and imported Phase 27 source)")


def sqrt_encl(x, steps=12):
    """Exact pure-Fraction enclosure [lo, hi] for sqrt(x) (x > 0)."""
    check_exact(x > 0, "sqrt_encl positive")
    # Integer starting approximation for x = p/q via isqrt(p * q * 4^20) / (q * 2^20)
    shift = 20
    num = isqrt(x.numerator * x.denominator << (2 * shift))
    y = F(max(1, num), x.denominator << shift)
    for _ in range(steps):
        y = (y + x / y) / 2
    hi = y if y * y >= x else (y + x / y) / 2
    lo = x / hi
    check_encl(lo * lo <= x <= hi * hi, "sqrt_encl valid")
    return lo, hi


def section_a1_a2():
    """Exact finite identities for A1 (E*(4)) and A2 (marked pair densities)."""
    # A1: elementary lower bound e^{-u^2} >= 1 - u^2 on [0,1] and sqrt(pi) < 2.
    integral_simple = F(1, 2) * (1 - F(1, 3)) / 2
    check_exact(integral_simple == F(1, 6), "A1 elementary c_* > 1/6")

    # Tight pure-Fraction enclosure for c_* = (1/(2 sqrt(pi))) * int_0^1 e^{-u^2} du
    # Alternating series int_0^1 e^{-u^2} du = sum_{n>=0} (-1)^n / (n! * (2n+1))
    s = F(0)
    fac = 1
    int_lo = int_hi = F(0)
    for n in range(20):
        if n > 0:
            fac *= n
        term = F(1 if n % 2 == 0 else -1, fac * (2 * n + 1))
        s += term
        if n == 18:
            int_hi = s  # even truncation is upper bound
        elif n == 19:
            int_lo = s  # odd truncation is lower bound
    check_encl(int_lo < int_hi, "erf integral enclosure")
    pi_lo, pi_hi = previous.pi_encl()
    spi_lo, spi_hi = sqrt_encl(pi_lo, steps=6)[0], sqrt_encl(pi_hi, steps=6)[1]
    c_star_lo = int_lo / (2 * spi_hi)
    c_star_hi = int_hi / (2 * spi_lo)
    check_encl(c_star_lo > F(1, 6), "c_star_lo > 1/6")
    print(
        f"A1 Gaussian collision constant: elementary c_* > {integral_simple}; "
        f"enclosure c_* in [{previous.dec_floor(c_star_lo, 6)}, {previous.dec_ceil(c_star_hi, 6)}]"
    )

    # A1 limitation check: block-alternating sequence (-1)^j on (2^j, 2^{j+1}]
    # Exact harmonic mass of (2^j, 2^{j+1}] is H_{2^{j+1}} - H_{2^j}; check cancellation on pairs.
    alt_sum = F(0)
    for j in range(1, 9):
        block = sum(F(1, n) for n in range((1 << j) + 1, (1 << (j + 1)) + 1))
        alt_sum += block if j % 2 == 0 else -block
    check_exact(abs(alt_sum) < F(1, 2), "alternating dyadic harmonic cancellation")

    # A2: exact mod-27 valuation-two example (v_3(n) = 2)
    modulus = 27
    marked = {n for n in range(modulus) if n % 9 == 0 and n % 27 != 0}
    counts = [sum((n + d) % modulus in marked for n in marked) for d in range(modulus)]
    pair_mean = F(sum(counts), modulus**2)
    check_exact(pair_mean == F(len(marked), modulus) ** 2 and counts[1] == 0, "A2 mod-27 identity")
    print(
        f"A2 exact valuation-two example: marginal {F(len(marked), modulus)}, "
        f"shift-one pair 0, shift-averaged pair {pair_mean}"
    )


def odd_distribution(kind, cap=128):
    """Certified lower mass of exact odd parts from a finite set of valuation patterns."""
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    law = {1: SCALE}
    for p, limit in zip(primes, (42, 20, 13, 10, 8, 8, 7, 7)):
        if p == 2 and kind == "odd":
            continue
        local = defaultdict(F)
        for exponent in range(limit):
            value = abs(1 - exponent) if p == 2 and kind == "signed" else exponent + 1
            if value:
                local[previous.odd_part(value)] += F(p - 1, p ** (exponent + 1))
        local_s = {val: previous.fl_s(prob) for val, prob in local.items()}
        merged = defaultdict(int)
        for (a, pa), (b, pb) in product(law.items(), local_s.items()):
            if a * b <= cap:
                merged[a * b] += previous.mul_lo(pa, pb)
        law = merged
    _, pi_high = previous.pi_encl()
    squarefree = F(6) / pi_high**2
    for p in primes:
        squarefree /= 1 - F(1, p * p)
    sq_s = previous.fl_s(squarefree)
    return {n: F(previous.mul_lo(mass, sq_s), SCALE) for n, mass in law.items()}


def section_a3(consts, table, step):
    """A3: Signed carries, 1 mod 4 bonus, bad-column charge <= 5, and k_0 = 16."""
    count = 0
    for arrival, before, digit, run in product(
        range(-23, 24, 2), range(-12, 13), (-1, 0, 1), range(4)
    ):
        after = 2 * before - arrival + digit
        cancellation = abs(arrival) + abs(after) - abs(arrival + after)
        if digit == 0:
            check_exact(
                cancellation + ((1 << (run + 1)) - 1) * abs(after)
                >= (1 << (run + 1)) - 1 + 2 * int(before % 2 == 0 and abs(arrival) % 4 == 1),
                f"A3 local signed inequality ({arrival}, {before}, {run})",
            )
        count += 1
    # Exhaustive check: a bad column costs at most 5 against the pure-good prize sum.
    bad_maximum = 0
    for left_center, center, right_bonus, center_bonus in product((0, 1), repeat=4):
        if (left_center and center) or (center_bonus and not center):
            continue
        # If center is occupied (odd), the right column cannot have an even predecessor bonus.
        if center and right_bonus:
            continue
        forward = (3 + 2 * center_bonus) if center else 2 * left_center
        bad_maximum = max(bad_maximum, forward + 2 * right_bonus)
    check_exact(bad_maximum == 5, "A3 bad-column maximum charge == 5")
    # Even without using the mutual exclusion (center => not right_bonus), center with
    # occupied right_center has R = 0 (prize <= 1 + 2 = 3), so 3 + 2 = 5 still holds.
    bad_relaxed = 0
    for left_center, center, right_bonus, center_bonus in product((0, 1), repeat=4):
        if (left_center and center) or (center_bonus and not center):
            continue
        forward = (3 - 2 * right_bonus + 2 * center_bonus) if center else 2 * left_center
        bad_relaxed = max(bad_relaxed, forward + 2 * right_bonus)
    check_exact(bad_relaxed == 5, "A3 relaxed bad-column maximum charge == 5")
    print(f"A3 local signed cases: {count}; bad-column charge <= {bad_maximum}")

    u, alpha = F(23, 2), F(12, 25)
    moments = previous.simplex_I_encl_batch(u, [5, 6, 7], n_grid=690)
    bad = ceil_s(
        moments[5][1] - 5 * moments[6][0] + 15 * moments[7][1]
        + previous.rankin_encl(u * alpha, 1, F(23, 10)) + F(1, 10**8)
    )
    efficiency = ceil_s(previous.eff_sig2_certified(table, step, u, alpha, n_shells=64))
    law = odd_distribution("signed", cap=4096)
    cu = consts["cu_plus"][1]

    for use_bonus in (False, True):
        is_bonus = (lambda n: n % 4 == 1) if use_bonus else (lambda n: n == 1)
        bonus = sum(mass for n, mass in law.items() if is_bonus(n))
        # Worst-case detachment charge 5 per extra digit removes 6*w_pm(n) - 5 in total.
        saving = sum(
            mass * max(0, n - (6 * previous.naf_weight(n) - 5))
            for n, mass in law.items()
        )
        rhs = (F(15, 4) + 4 * bonus) * F(21, 4) * efficiency
        base = (F(9, 4) + 2 * bonus) * (1 - bad) - F(15, 4) * bad - cu + saving
        threshold = int(rhs / base) + 1
        check_encl(2 * (1 - bad) - 21 * efficiency / threshold > 0, "A3 bonus monotonicity")
        gap = (base - rhs / threshold) / (32 * threshold)
        conditional = 4 * (F(9, 4) + 2 * bonus - cu + saving) / (F(15, 4) + 4 * bonus)
        check_encl(cu - saving > F(3, 8), "A3 conditional monotonicity in bonus")
        check_encl(0 < gap < F(1, 4) and conditional < 2, "A3 gap and conditional bounds")
        label = "absolute residue 1 modulo 4" if use_bonus else "units"
        print(
            f"A3 {label}: bonus >= {previous.dec_floor(bonus, 6)}, "
            f"k_req <= {previous.dec_ceil(rhs / base, 6)}, "
            f"k >= {threshold}, gap at k={threshold} >= {previous.dec_floor(gap, 9)}, "
            f"conditional C < {previous.dec_floor(conditional, 6)}"
        )
        if use_bonus:
            test_k = 16
            check_encl(2 * (1 - bad) - 21 * efficiency / test_k > 0, "A3 k=16 bonus monotonicity")
            # Conservative upper bound delta <= s = 3/4 gives 5s + 4delta <= 9s = 27/4.
            detachment_cost = ceil_s(5 * bad + F(27, 4) * 7 * efficiency / test_k)
            saving_det = sum(
                mass * max(
                    F(0),
                    n - previous.naf_weight(n) - detachment_cost * (previous.naf_weight(n) - 1),
                )
                for n, mass in law.items()
            )
            improved_base = (F(9, 4) + 2 * bonus) * (1 - bad) - F(15, 4) * bad - cu + saving_det
            k_req_det = rhs / improved_base
            gap_det = (improved_base - rhs / test_k) / (32 * test_k)
            check_encl(0 < gap_det < F(1, 4) and k_req_det < test_k, "A3 k=16 certified positive")
            print(
                f"A3 good-parent detachment: k={test_k}, "
                f"k_req <= {previous.dec_ceil(k_req_det, 6)}, "
                f"cost per detached digit <= {previous.dec_ceil(detachment_cost, 6)}, "
                f"saving >= {previous.dec_floor(saving_det, 6)}, "
                f"gap >= {previous.dec_floor(gap_det, 9)}"
            )


def word_bound(k, density, cu, support, bad, pair_factor, left, right, tail):
    spacing = max(left, right) + 1
    bad_penalty = 1 + (left + right) // spacing
    capped_tail = cu / ((1 << right) * 2 * (1 - F(1, 1 << spacing)) * tail)
    survivor = density * (1 - bad - support * (left + right + 1) * pair_factor / k)
    return (survivor - bad_penalty * support * bad - capped_tail) / k


def section_a4(consts, table, step):
    """A4: Positive lower word frequencies and lowered k_0(w)."""
    # Guard-bit verification for signed words (length 2..6).
    checked_signed = 0
    for width in range(2, 7):
        for value in range(1 << width):
            target = 2 * value + 1
            for perturbation in range(-7, 8):
                for multiplier in (-2, 0, 2):
                    scaled = 8 * (target + multiplier * (1 << (width + 1))) + perturbation
                    check_exact((scaled // 16) % (1 << width) == value, "A4 signed guard")
                    checked_signed += 1
    # Direct positive-series encoding verification for all 7 target words.
    checked_pos = 0
    for word in ("010", "101", "0110", "1001", "0101", "00101", "000101"):
        ell = len(word)
        value = int(word, 2)
        t_shift = (value & -value).bit_length() - 1
        odd_w = value >> t_shift
        for carry_block in (0, 1, 5):
            for tail_num in range(0, 16):  # represents 2^t * eta in [0, 1) at grid 1/16
                scaled = 16 * (carry_block * (1 << ell) + (odd_w << t_shift)) + tail_num
                check_exact((scaled // 16) % (1 << ell) == value, f"A4 positive {word}")
                checked_pos += 1
    print(f"A4 guard checks: signed={checked_signed}, positive={checked_pos}")

    laws = {kind: odd_distribution(kind) for kind in ("odd", "full", "signed")}
    params = []
    for u, cap, grid, tilt in (
        (11, 4, 220, F(21, 10)),
        (13, 6, 208, F(23, 10)),
        (15, 8, 240, F(5, 2)),
        (19, 11, 304, F(3)),
    ):
        alpha = F(23, 50)
        orders = [5, 6, 7] if cap == 4 else [cap + 1]
        moments = previous.simplex_I_encl_batch(F(u), orders, n_grid=grid)
        tail = (
            moments[5][1] - 5 * moments[6][0] + 15 * moments[7][1]
            if cap == 4
            else moments[cap + 1][1]
        )
        bad = ceil_s(tail + previous.rankin_encl(u * alpha, 1, tilt) + F(1, 10**8))
        efficiency = ceil_s(previous.eff_sig2_certified(table, step, F(u), alpha, n_shells=20))
        smooth_exception = ceil_s(
            2 * previous.exp_neg_encl(F(11 * u, 4) - previous.ein_encl(F(3))[1])[1]
        )
        params.append((u, cap, bad, (2 * cap - 1) * efficiency, smooth_exception))

    for kind, key in (("odd", "cu_odd"), ("full", "cu_full"), ("signed", "cu_plus")):
        support = F(3, 4) if kind == "signed" else F(1)
        for word in ("010", "101", "0110", "1001", "0101", "00101", "000101"):
            value = int(word, 2)
            if kind == "signed":
                if word not in ("010", "101", "0110"):
                    continue
                weight, left, tolerance = 2 * value + 1, len(word), F(1)
                density = laws["odd"].get(weight, F(0)) / 2
            else:
                trailing = (value & -value).bit_length() - 1
                weight, left = value >> trailing, len(word) - trailing - 1
                tolerance = F(1, 1 << trailing)
                density = laws[kind].get(weight, F(0))
            cu = consts[key][1]
            best = None
            for u, cap, bad, factor, smooth_exception in params:
                if smooth_exception > density * F(1, 10**8):
                    continue
                for j in range(max(1, left), 36):
                    tail_charge = cu / ((1 << (j + 1)) * (1 - F(1, 1 << (j + 1))) * tolerance)
                    base = density * (1 - bad) - 2 * support * bad - tail_charge
                    if base <= 0:
                        continue
                    req = density * support * (left + j + 1) * factor / base
                    if best is None or req < best[0]:
                        best = req, u, cap, j, bad, factor
            check_encl(best is not None, f"A4 {kind} {word} feasible")
            req, u, cap, j, bad, factor = best
            k0 = int(req) + 1
            check_encl(1 - bad - support * (left + j + 1) * factor / k0 > 0, "A4 density monotonicity")
            gap = word_bound(k0, density, cu, support, bad, factor, left, j, tolerance)
            check_encl(gap > 0, f"A4 {kind} {word} positive frequency")
            print(
                f"A4 {kind} {word}: k_req <= {previous.dec_ceil(req, 4)}, k >= {k0}, "
                f"u={u}, B={cap}, J={j}, "
                f"frequency at k={k0} >= {previous.dec_floor(gap, 16)}"
            )

    for name, bound in (
        ("E_odd(8)", 1 - 2 * consts["cpop_odd_ub"] / 3),
        ("E*(8)", F(1, 3)),
        ("E(8)", 1 - 2 * consts["cpop_full_ub"] / 3),
    ):
        check_encl(bound > 0, f"A4 {name} 00 positive")
        print(f"A4 {name} 00: frequency >= {previous.dec_floor(bound, 6)}")


def int_kth_root_ceil(num, den, k):
    """Exact integer ceiling of (num / den)^{1/k} for positive integers num, den, k."""
    # Find minimal integer r >= 0 such that r^k * den >= num.
    lo, hi = 0, 1
    while (hi**k) * den < num:
        hi <<= 1
    while lo < hi:
        mid = (lo + hi) // 2
        if (mid**k) * den >= num:
            hi = mid
        else:
            lo = mid + 1
    return lo


def section_a5():
    """A5: Moving-window disjunctivity below a = 1/3 (k=2, k=2+3, Huxley-Sargos, FT92)."""
    # 1. Pure algebraic divided-difference identities for f(t) = 1/t^2.
    dd2_checks = 0
    for d1 in range(2, 10):
        for d2 in range(d1 + 1, d1 + 7):
            for d3 in range(d2 + 1, d2 + 7):
                lhs = (
                    (F(1, d3 * d3) - F(1, d2 * d2)) / (d3 - d2)
                    - (F(1, d2 * d2) - F(1, d1 * d1)) / (d2 - d1)
                ) / (d3 - d1)
                rhs = F(d1 * d2 + d2 * d3 + d3 * d1, (d1 * d2 * d3) ** 2)
                check_exact(lhs == rhs, f"A5 dd2 identity ({d1},{d2},{d3})")
                dd2_checks += 1

    dd3_checks = 0
    for u in range(1, 6):
        for v in range(1, 6):
            for w in range(1, 6):
                d1, d2, d3, d4 = 5, 5 + u, 5 + u + v, 5 + u + v + w
                dd123 = F(d1 * d2 + d2 * d3 + d3 * d1, (d1 * d2 * d3) ** 2)
                dd234 = F(d2 * d3 + d3 * d4 + d4 * d2, (d2 * d3 * d4) ** 2)
                lhs = (dd234 - dd123) / (d4 - d1)
                e3 = d1 * d2 * d3 + d1 * d2 * d4 + d1 * d3 * d4 + d2 * d3 * d4
                rhs = -F(e3, (d1 * d2 * d3 * d4) ** 2)
                check_exact(lhs == rhs, f"A5 dd3 identity ({u},{v},{w})")
                # Alternating error weight identity Q1 + Q3 == Q2 + Q4 == (u+v)(v+w)(u+w).
                q1 = v * w * (v + w)
                q2 = w * (u + v) * (u + v + w)
                q3 = u * (v + w) * (u + v + w)
                q4 = u * v * (u + v)
                check_exact(
                    q1 + q3 == q2 + q4 == (u + v) * (v + w) * (u + w),
                    f"A5 dd3 error weights ({u},{v},{w})",
                )
                dd3_checks += 1

    # 2. Direct finite verification of explicit k=2 and k=3 upper bounds on S(U1, V; D).
    finite_bound_checks = 0
    for u1, v_len, d_base in (
        (100_000, 100, 20),
        (500_000, 300, 30),
        (2_000_000, 500, 40),
        (10_000_000, 1200, 60),
        (50_000_000, 2500, 100),
    ):
        actual = sum(
            (u1 + v_len) // (d * d) - u1 // (d * d)
            for d in range(d_base + 1, 2 * d_base + 1)
        )
        # Elementary k=2 bound: V/D + 2*(1 + ceil(sqrt(16*V*D^2/(3*U1)))) * (ceil((3*U1/(2*D))^{1/3}) + 2*V/D + 1)
        k2_mult = 1 + int_kth_root_ceil(16 * v_len * d_base * d_base, 3 * u1, 2)
        k2_span = int_kth_root_ceil(3 * u1, 2 * d_base, 3) + F(2 * v_len, d_base) + 1
        ub_k2 = F(v_len, d_base) + 2 * k2_mult * k2_span
        check_exact(actual <= ub_k2, f"A5 k=2 finite bound ({u1},{v_len},{d_base})")
        # Elementary k=3 bound: V/D + 3*(1 + ceil((8*V*D^3/U1)^{1/3})) * (ceil((8*D*U1/27)^{1/6}) + ceil((16*D*V/27)^{1/3}) + 1)
        k3_mult = 1 + int_kth_root_ceil(8 * v_len * (d_base**3), u1, 3)
        k3_span = (
            int_kth_root_ceil(8 * d_base * u1, 27, 6)
            + int_kth_root_ceil(16 * d_base * v_len, 27, 3)
            + 1
        )
        ub_k3 = F(v_len, d_base) + 3 * k3_mult * k3_span
        check_exact(actual <= ub_k3, f"A5 k=3 finite bound ({u1},{v_len},{d_base})")
        finite_bound_checks += 1

    # 3. Exact rational exponent checks across all four thresholds: 1/3, 1/4, 6/25, 2/9, 1/5.
    # Elementary k=2 threshold a > 1/4:
    # For theta > 1/4, B = X^{theta - eta}, D_high = X^{(1 - theta)/2 + eta}:
    a_k2, d_high_k2 = F(1, 4), F(3, 8)
    check_exact((1 - a_k2) / 3 == 1 - 2 * d_high_k2 == a_k2, "A5 k=2 critical balance at 1/4")
    check_exact((1 + a_k2) / 6 == F(5, 24) < a_k2, "A5 k=2 K-term slack at 1/4")

    # Verify all 6 exponents of k=2 strictly < theta at sample theta in (1/4, 7/20].
    for theta in (F(26, 100), F(3, 10), F(7, 20)):
        eta = min((4 * theta - 1) / 16, F(1, 100))
        b_exp = theta - eta
        hi_exp = (1 - theta) / 2 + eta
        exps_k2 = (
            b_exp,                           # small primes <= B
            (1 - b_exp) / 3,                 # U1^{1/3} / B^{1/3}
            (1 + theta) / 6 + F(2, 3) * eta, # V^{1/2} U1^{-1/6} D_high^{2/3}
            theta - b_exp,                   # V / B
            (3 * theta - 1) / 2,             # V^{3/2} U1^{-1/2} and V / D_high
            eta,                             # V^{1/2} D_high U1^{-1/2}
            1 - 2 * hi_exp,                  # hyperbola X / D_high^2
        )
        check_exact(all(e < theta for e in exps_k2), f"A5 k=2 exponents < {theta}")

    # Self-contained elementary k=2+3 threshold a > 6/25 = 0.24:
    # Split at B = X^{theta - eta}, D_* = X^{1 - 3*theta + 4*eta}, D_high = X^{(1 - theta)/2 + eta}.
    a_k23, d_star_k23 = F(6, 25), F(7, 25)
    check_exact(1 - 3 * a_k23 == d_star_k23, "A5 k=2+3 split D_* = X^{7/25}")
    check_exact((1 - d_star_k23) / 3 == a_k23, "A5 k=2 match at D_*")
    check_exact(a_k23 / 3 + F(7, 6) * d_star_k23 - F(1, 6) == a_k23, "A5 k=3 critical match at 6/25")
    for theta in (F(241, 1000), F(1, 4), F(3, 10)):
        eta = min((25 * theta - 6) / 100, F(1, 200))
        b_exp = theta - eta
        beta = 1 - 3 * theta + 4 * eta
        hi_exp = (1 - theta) / 2 + eta
        exps_k3 = (
            (1 + beta) / 6,                          # D_*^{1/6} U1^{1/6}
            (beta + theta) / 3,                      # D_*^{1/3} V^{1/3}
            theta / 3 + F(7, 6) * beta - F(1, 6),    # V^{1/3} D_*^{7/6} U1^{-1/6}
            F(2, 3) * theta + F(4, 3) * beta - F(1, 3),  # V^{2/3} D_*^{4/3} U1^{-1/3}
            theta / 3 + beta - F(1, 3),              # V^{1/3} D_* U1^{-1/3}
            (1 - beta) / 3,                          # k=2 handoff U1^{1/3} D_*^{-1/3}
            (1 + theta) / 6 + F(2, 3) * eta,         # k=2 K-term at D_high
            1 - 2 * hi_exp,                          # hyperbola X / D_high^2
        )
        check_exact(all(e < theta for e in exps_k3), f"A5 k=2+3 exponents < {theta}")

    # Huxley-Sargos (1995) n=3 external input: additive K-term gives a > 2/9.
    a_hs = F(2, 9)
    check_exact((2 - 3 * a_hs) / 6 == a_hs, "A5 Huxley-Sargos n=3 balance at 2/9")

    # Filaseta-Trifonov (1996, Thm 7 & §4; squarefree specialization 1992) external input: a > 1/5.
    # Split [B, D_*] at D = C*V (with C chosen so 2/C <= c_3, where c_3 is the thin-strip constant):
    # - On B <= D <= min(C*V, D_*): Lemma A5.2 cubic bound with D <= C*V = X^{theta + o(1)}.
    # - On max(B, C*V) <= D <= D_*: Filaseta-Trifonov Thm 7 (r=s=2, delta=2V/D^2 <= c_3/D, D^2 <= U1)
    #   gives S(U1,V;D) << U1^{1/5} + V U1^{1/15} D^{-1/3}; summing D >= C*V yields
    #   U1^{1/5} log X + V^{2/3} U1^{1/15} = X^{1/5+o(1)} + X^{2*theta/3 + 1/15 + o(1)}.
    a_ft = F(1, 5)
    for theta in (F(201, 1000), F(22, 100), F(24, 100), F(1, 4)):
        eta = min((5 * theta - 1) / 40, F(1, 200))
        b_exp = theta - eta
        beta = 1 - 3 * theta + 4 * eta
        hi_exp = (1 - theta) / 2 + eta
        # Self-contained k=2 + hyperbola clears all D >= D_* for every theta > 1/5:
        check_exact((1 - beta) / 3 < theta, "A5 FT handoff k=2 < theta")
        check_exact((1 + theta) / 6 + F(2, 3) * eta < theta, "A5 FT k=2 K-term < theta")
        check_exact(1 - 2 * hi_exp < theta, "A5 FT hyperbola < theta")
        # Low range B <= D <= min(C*V, D_*): Lemma A5.2 cubic bound exponents (with V/D <= X^{eta}):
        low_exps = (
            theta - b_exp,                   # V / B = X^{eta}
            (1 + theta) / 6,                 # D^{1/6} U1^{1/6} at D <= C*V
            F(2, 3) * theta,                 # D^{1/3} V^{1/3} at D <= C*V
            F(3, 2) * theta - F(1, 6),       # V^{1/3} D^{7/6} U1^{-1/6} at D <= C*V
            2 * theta - F(1, 3),             # V^{2/3} D^{4/3} U1^{-1/3} at D <= C*V
            F(4, 3) * theta - F(1, 3),       # V^{1/3} D U1^{-1/3} at D <= C*V
            F(0, 1),                         # constant term 1
        )
        check_exact(all(e < theta for e in low_exps), f"A5 FT low-range cubic exponents < {theta}")
        # Upper range max(B, C*V) <= D <= D_*: Filaseta-Trifonov Thm 7 hypotheses & summed exponents:
        # Thin-strip hypothesis 2V/D <= 2/C <= c_3 holds by construction for D >= C*V;
        # check D_*^2 / U1 -> 0 (2*beta < 1) and both summed exponents < theta:
        check_exact(2 * beta < 1, "A5 FT Thm 7 domain hypothesis D_*^2 / U1 -> 0")
        check_exact(a_ft < theta, "A5 FT Thm 7 main term U1^{1/5} < theta")
        check_exact(F(2, 3) * theta + F(1, 15) < theta, "A5 FT Thm 7 summed second term < theta")
    # Also verify upper boundary theta = 1/4 + eta_max (with eta_max = 1/200):
    theta_top = F(1, 4) + F(1, 200)
    eta_top = F(1, 200)
    low_exps_top = (
        eta_top,
        (1 + theta_top) / 6,
        F(2, 3) * theta_top,
        F(3, 2) * theta_top - F(1, 6),
        2 * theta_top - F(1, 3),
        F(4, 3) * theta_top - F(1, 3),
        F(0, 1),
    )
    check_exact(all(e < theta_top for e in low_exps_top), "A5 FT low-range cubic exponents at 1/4+eta")

    # 4. Squarefull peeling check: every exponent e >= 2 decomposes as 2a + 3b (a, b >= 0).
    for e in range(2, 100):
        b_cnt = e % 2
        a_cnt = (e - 3 * b_cnt) // 2
        check_exact(a_cnt >= 0 and 2 * a_cnt + 3 * b_cnt == e, f"A5 squarefull 2a+3b for e={e}")

    print(
        f"A5 divided-difference checks: dd2={dd2_checks}, dd3={dd3_checks}, "
        f"finite S(U1,V;D) checks={finite_bound_checks}; "
        f"thresholds: self-contained k=2 a > 1/4, self-contained k=2+3 a > 6/25, "
        f"Huxley-Sargos n=3 a > 2/9, Filaseta-Trifonov a > 1/5"
    )


def quadratic_type(discriminant, p):
    if discriminant % p == 0:
        return 0
    if p == 2:
        return 1 if discriminant % 8 in (1, 7) else -1
    return 1 if pow(discriminant % p, (p - 1) // 2, p) == 1 else -1


def free_part(n, base):
    while n % base == 0:
        n //= base
    return n


def digit_sum(n, base):
    total = 0
    while n:
        n, digit = divmod(n, base)
        total += digit
    return total


def local_coefficient(base, exponent, character):
    middle = (base + 1) // 2
    if character == 1:
        return comb(exponent + base - 1, base - 1)
    if character == 0:
        return comb(exponent + middle - 1, middle - 1)
    return comb(exponent // 2 + middle - 1, middle - 1)


def local_bounds(base, p, character, limit):
    ratio = F(1, p)
    mass = digits = F(0)
    for exponent in range(limit):
        coefficient = local_coefficient(base, exponent, character)
        weight = (1 - ratio) * ratio**exponent
        mass += weight * free_part(coefficient, base)
        digits += weight * digit_sum(coefficient, base)
    # Exact closed-form tail (1 - 1/p) sum_{e>=limit} comb(e + base - 1, base - 1) p^{-e}
    tail = ratio**limit * sum(
        F(comb(limit + base - 1 - j, base - 1 - j), (p - 1) ** j)
        for j in range(base)
    )
    return mass, mass + tail, digits + tail


def radix_bounds(base, discriminant, cutoff=251, extra_ramified=0):
    lower = upper = digits = SCALE
    for p in previous.sieve_primes(cutoff):
        ch = quadratic_type(discriminant, p)
        limit = 36 if p < 10 else 12
        lo_p, hi_p, ds_p = local_bounds(base, p, ch, limit)
        lower = previous.mul_lo(lower, previous.fl_s(lo_p))
        upper = previous.mul_hi(upper, previous.ce_s(hi_p))
        digits = previous.mul_hi(digits, previous.ce_s(ds_p))
    # Unramified prime tail p > cutoff:
    # (1 - 1/p) sum_{e>=3} comb(e+b-1, b-1) p^{-e} <= comb(b+2, 3) p^{-3} (p/(p-1))^{b-1}.
    curve = comb(base + 2, 3) * F(cutoff + 1, cutoff) ** (base - 1)
    tail_exponent = F(base - 1, 2 * cutoff) + curve / (2 * cutoff**2)
    full_tail = previous.exp_pos_encl(tail_exponent, terms=24)[1]
    # Exact ramified prime factor bound for p >= cutoff + 1:
    # L_p(0) <= (1 - 1/p)^{-(b-1)/2} <= ((cutoff + 1) / cutoff)^{(b-1)/2}.
    ramification = F(cutoff + 1, cutoff) ** (((base - 1) // 2) * extra_ramified)
    return (
        F(lower, SCALE),
        F(upper, SCALE) * full_tail * ramification,
        F(digits, SCALE) * full_tail * ramification,
    )


def unramified_uniform_bounds(base, cutoff=251, p2_character=None):
    """Universal upper bounds on prod_p max_{ch in {-1,1}} L_p(ch) for base b."""
    upper = digits = SCALE
    for p in previous.sieve_primes(cutoff):
        types = (p2_character,) if (p == 2 and p2_character is not None) else (-1, 1)
        limit = 36 if p < 10 else 12
        factors = [local_bounds(base, p, ch, limit) for ch in types]
        upper = previous.mul_hi(upper, previous.ce_s(max(row[1] for row in factors)))
        digits = previous.mul_hi(digits, previous.ce_s(max(row[2] for row in factors)))
    curve = comb(base + 2, 3) * F(cutoff + 1, cutoff) ** (base - 1)
    tail_exponent = F(base - 1, 2 * cutoff) + curve / (2 * cutoff**2)
    full_tail = previous.exp_pos_encl(tail_exponent, terms=24)[1]
    return F(upper, SCALE) * full_tail, F(digits, SCALE) * full_tail


def asym_automaton_rate(base, p_cost, q_cost):
    """Exact finite-state carry automaton stationary rate for costs (p_cost, q_cost) in base b."""
    states, seen, queue, trans = [], {0}, [0], {}
    while queue:
        delta = queue.pop(0)
        states.append(delta)
        v0, v1 = max(0, -delta), max(0, delta)
        out = []
        # d = 0 (prob 1/base)
        nv0, nv1 = v0, min(v0 + p_cost, v1 + q_cost)
        out.append((nv1 - nv0, min(nv0, nv1), F(1, base)))
        # 1 <= d <= base - 2 (prob (base - 2)/base): resets to Delta = 0
        if base > 2:
            m_step = min(v0 + p_cost, v1 + q_cost)
            out.append((0, m_step, F(base - 2, base)))
        # d = base - 1 (prob 1/base)
        nv0, nv1 = min(v0 + p_cost, v1 + q_cost), v1
        out.append((nv1 - nv0, min(nv0, nv1), F(1, base)))
        trans[delta] = out
        for nd, _, _ in out:
            if nd not in seen:
                seen.add(nd)
                queue.append(nd)
    states.sort()
    idx = {d: i for i, d in enumerate(states)}
    n = len(states)
    check_exact(n <= p_cost + q_cost + 1, "automaton state bound")
    mat = [[F(0) for _ in range(n)] for _ in range(n)]
    for i, d in enumerate(states):
        mat[i][i] += F(1)
        for nd, _, prob in trans[d]:
            mat[idx[nd]][i] -= prob
    mat[-1] = [F(1) for _ in range(n)]
    inv = previous.frac_mat_inv(mat)
    pi = [inv[i][-1] for i in range(n)]
    check_exact(sum(pi) == 1 and all(x > 0 for x in pi), "stationary vector valid")
    for j, d in enumerate(states):
        lhs = sum(
            pi[i] * sum(prob for nd, _, prob in trans[s] if nd == d)
            for i, s in enumerate(states)
        )
        check_exact(lhs == pi[j], "pi P == pi")
    rate_pq = sum(
        pi[i] * sum(cost * prob for _, cost, prob in trans[d])
        for i, d in enumerate(states)
    )
    return n, rate_pq, rate_pq / p_cost


def min_signed_weight_int(n, p_cost, q_cost):
    """Exact minimum (p_cost, q_cost)-weighted binary signed-digit cost of integer n."""
    if n == 0:
        return 0
    if n < 0:
        return min_signed_weight_int(-n, q_cost, p_cost)
    # DP on bits of n with incoming carry c_in in {0, 1}.
    # Recurrence (LSB-to-MSB): b + c_in - s = 2 * c_out with s in {-1, 0, 1}.
    inf = (n.bit_length() + 4) * (p_cost + q_cost)
    dp0, dp1 = 0, inf
    m = n
    while m > 0:
        b = m & 1
        m >>= 1
        if b == 0:
            # c_in=0, b=0 -> s=0 (c_out=0, cost 0)
            # c_in=1, b=0 -> s=+1 (c_out=0, cost p) or s=-1 (c_out=1, cost q)
            ndp0 = min(dp0, dp1 + p_cost)
            ndp1 = dp1 + q_cost
        else:
            # c_in=0, b=1 -> s=+1 (c_out=0, cost p) or s=-1 (c_out=1, cost q)
            # c_in=1, b=1 -> s=0 (c_out=1, cost 0)
            ndp0 = dp0 + p_cost
            ndp1 = min(dp0 + q_cost, dp1)
        dp0, dp1 = ndp0, ndp1
    return min(dp0, dp1 + p_cost)


def section_a6():
    """A6: Odd-base quadratic-twisted families (b=3,5,7), uniform bounds, and (p,q) automata."""
    # 1. Verify exact local power-series Euler factors of zeta(s)^m L(s, chi_D)^{m-1}
    #    for odd b in {3, 5, 7} and even-base zeta(s)^{(b^2+b)/2} L(s, chi_D)^{(b^2-b)/2} for b in {2, 4, 6}.
    series_checks = 0
    for b in (3, 5, 7):
        m = (b + 1) // 2
        for ch in (-1, 0, 1):
            # Compute (1 - x)^{-m} * (1 - ch*x)^{-(m-1)} up to degree 10
            a = [comb(e + m - 1, m - 1) for e in range(11)]
            c = [comb(e + m - 2, m - 2) * (ch**e) for e in range(11)]
            conv = [sum(a[i] * c[e - i] for i in range(e + 1)) for e in range(11)]
            for e in range(11):
                check_exact(conv[e] == local_coefficient(b, e, ch), f"A6 Euler b={b} ch={ch} e={e}")
                check_exact(conv[e] >= 1, f"A6 positivity b={b} ch={ch} e={e}")
                series_checks += 1
            if ch == 1:
                check_exact(conv[1] == b, f"A6 split e=1 == {b}")
            elif ch == -1:
                check_exact(conv[1] == 1, f"A6 inert e=1 == 1")
        # Verify tail binomial majorant comb(n + b + 2, b - 1) <= comb(b + 2, 3) * comb(n + b - 1, b - 1)
        for n in range(25):
            check_exact(
                comb(n + b + 2, b - 1) <= comb(b + 2, 3) * comb(n + b - 1, b - 1),
                f"A6 tail binomial majorant b={b} n={n}",
            )
    for b in (2, 4, 6):
        a_exp, b_exp = (b * b + b) // 2, (b * b - b) // 2
        for ch, expected_p in ((1, b * b), (-1, b)):
            a = [comb(e + a_exp - 1, a_exp - 1) for e in range(6)]
            c = [comb(e + b_exp - 1, b_exp - 1) * (ch**e) for e in range(6)]
            conv = [sum(a[i] * c[e - i] for i in range(e + 1)) for e in range(6)]
            check_exact(conv[1] == expected_p and all(v >= 1 for v in conv), f"A6 even base {b}")
            series_checks += 1
    print(f"A6 local Euler-factor and positivity checks: {series_checks}")

    # 2. Universal unramified bounds U_b^{unram}, S_b^{unram} (general and D == 5 mod 8)
    cutoff = 251
    for b in (3, 5, 7):
        u_all, s_all = unramified_uniform_bounds(b, cutoff, p2_character=None)
        u_in2, s_in2 = unramified_uniform_bounds(b, cutoff, p2_character=-1)
        sn_all = 2 * s_all / (b - 1)
        dead_all = (u_all + (b - 2) * s_all) / (b - 1)
        sn_in2 = 2 * s_in2 / (b - 1)
        dead_in2 = (u_in2 + (b - 2) * s_in2) / (b - 1)
        print(
            f"A6 uniform base {b} (all odd D): U_unram <= {previous.dec_ceil(u_all, 5)}, "
            f"S_unram <= {previous.dec_ceil(s_all, 5)}, "
            f"2S/(b-1) <= {previous.dec_ceil(sn_all, 5)}, "
            f"(U+(b-2)S)/(b-1) <= {previous.dec_ceil(dead_all, 5)}"
        )
        print(
            f"A6 uniform base {b} (D==5 mod 8): U_unram <= {previous.dec_ceil(u_in2, 5)}, "
            f"S_unram <= {previous.dec_ceil(s_in2, 5)}, "
            f"2S/(b-1) <= {previous.dec_ceil(sn_in2, 5)}, "
            f"(U+(b-2)S)/(b-1) <= {previous.dec_ceil(dead_in2, 5)}"
        )
        # Certify infinite prime-discriminant families:
        if b == 3:
            check_encl(sn_all * F(7, 6) < 2, "b=3 all prime |D| >= 7 -> SN for k >= 2")
            check_encl(dead_in2 * F(11, 10) < 2, "b=3 prime D==5(8), |D|>=11 -> D+<1 for k>=2")
        elif b == 5:
            check_encl(sn_all * F(5, 4) ** 2 < 2, "b=5 all prime |D| >= 5 -> SN for k >= 2")
            check_encl(dead_in2 * F(17, 16) ** 2 < 3, "b=5 prime D==5(8), |D|>=17 -> D+<1 for k>=3")
        elif b == 7:
            check_encl(sn_all * F(11, 10) ** 3 < 2, "b=7 all prime |D| >= 11 -> SN for k >= 2")
            check_encl(sn_in2 * F(7, 6) ** 3 < 2, "b=7 prime D==5(8), |D|>=7 -> SN for k>=2")
            check_encl(dead_in2 * F(29, 28) ** 3 < 5, "b=7 prime D==5(8), |D|>=29 -> D+<1 for k>=5")

    # 3. Individual certified fundamental discriminants for b = 3, 5, 7.
    cases = (
        *((3, d, 0) for d in (-3, -4, 5, 8, 13, -7, -8, -11, 12, 17, -19, 21, -23, -43, -67, -163)),
        *((5, d, 0) for d in (-3, -4, 5, 8, -11, 13, -19)),
        *((7, d, 0) for d in (-3, -4, 5, -7, 8, -11, 13, -19)),
    )
    for base, disc, ramified in cases:
        check_exact(
            all(p <= cutoff for p in previous.sieve_primes(abs(disc)) if disc % p == 0),
            f"ramified primes of D={disc} <= {cutoff}",
        )
        lo, hi, ds = radix_bounds(base, disc, cutoff, ramified)
        k_sn = int(2 * ds / (base - 1)) + 1
        k_dead = int((hi + (base - 2) * ds) / (base - 1)) + 1
        check_encl(lo <= hi and ds <= hi, f"A6 bounds valid b={base} D={disc}")
        print(
            f"A6 base {base}, D={disc}: "
            f"free mean in [{previous.dec_floor(lo, 5)}, {previous.dec_ceil(hi, 5)}], "
            f"digit-sum limsup <= {previous.dec_ceil(ds, 5)}, "
            f"SN for k >= {k_sn}, dead/D+<1 for k >= {k_dead}"
        )

    # 4. Asymmetric (p, q) finite-state carry automata in bases b = 2, 3, 5, 7.
    for b in (2, 3, 5, 7):
        for m in range(1, 5):
            nst, _, rate = asym_automaton_rate(b, 1, m)
            closed = F((b - 1) * (b**m - 1), b ** (m + 1) - 1)
            check_exact(nst == m + 2 and rate == closed, f"A6 closed form b={b} m={m}")
    for b in (2, 3, 5):
        for p_c, q_c in ((1, 1), (1, 2), (1, 3), (2, 3), (3, 4), (3, 5)):
            nst, rpq, r1l = asym_automaton_rate(b, p_c, q_c)
            check_exact(gcd(p_c, q_c) == 1 and nst == p_c + q_c + 1, "coprime state count p+q+1")
            print(
                f"A6 automaton base {b}, (p,q)=({p_c},{q_c}): "
                f"states={nst}, A_inf(1,{F(q_c, p_c)})={r1l} "
                f"(~{previous.dec_floor(r1l, 6)})"
            )

    # 5. Finite subadditivity & submultiplicativity checks for non-integer rational lambda = q/p >= 1.
    w_checks = 0
    for p_c, q_c in ((2, 3), (3, 4)):
        vals = {n: F(min_signed_weight_int(n, p_c, q_c), p_c) for n in range(-32, 33)}
        for a in range(-16, 17):
            for b_val in range(-16, 17):
                check_exact(vals[a + b_val] <= vals[a] + vals[b_val], "A6 subadditivity")
                if -32 <= a * b_val <= 32:
                    check_exact(vals[a * b_val] <= vals[a] * vals[b_val], "A6 submultiplicativity")
                w_checks += 1
    print(f"A6 rational-weight subadditivity/submultiplicativity checks: {w_checks}")


def main():
    audit()
    section_a1_a2()
    table, _, step = previous.build_sigma2_table()
    consts = previous.cert_basic_constants()
    section_a3(consts, table, step)
    section_a4(consts, table, step)
    section_a5()
    section_a6()
    print(
        f"ALL CHECKS PASSED: {EXACT_COUNT} [exact] + {ENCL_COUNT} [encl] = "
        f"{EXACT_COUNT + ENCL_COUNT} zero-float checks"
    )


if __name__ == "__main__":
    main()
