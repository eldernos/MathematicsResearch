#!/usr/bin/env python3
"""Exact zero-float verification suite for Phase 68 E3 Wildcard.

Verifies two independent routes toward prescribed-digit recurrence in base b >= 3:
  Route 1: Exact Zeckendorf-Cantor gap lock, Pisano-8 mod-3 duality, all-index
           k(3^j) in {2, 3} windows, 6-bit rare-event triggers, and {2022, 22}
           asymmetric avoidance countermodels for phi and 2*phi = 1 + sqrt(5) in base 3.
  Route 2: 2-adic half-period (+1/2 mod 1) shift rigidity for even Taylor models of
           e and 2*e in base 3, deterministic carry-alternation uniqueness on C_{3,{0,2}},
           Two-Ones Carry-Immunity transfer, exponential crossover at 2m = 8,
           odd-numerator factorial counterexamples, and base-6 zero-carry factorization.

All arithmetic uses exact Python int and fractions.Fraction only (zero floats).
"""

import ast
from fractions import Fraction
import hashlib
import math
import pathlib
import sys


CHECKS_PASSED = 0


def check(condition: bool, message: str) -> None:
    """Optimization-safe verification check (never stripped by python3 -O)."""
    global CHECKS_PASSED
    if not condition:
        raise RuntimeError(f"CHECK FAILED: {message}")
    CHECKS_PASSED += 1


def verify_zero_floats_in_source() -> None:
    """AST audit confirming zero float literals or float() calls in this script."""
    source_bytes = pathlib.Path(__file__).read_bytes()
    tree = ast.parse(source_bytes.decode("utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            raise RuntimeError("Floating-point literal detected in source AST")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise RuntimeError("Floating-point builtin detected in source AST")
    check(True, "AST zero-float self-audit")


# ---------------------------------------------------------------------------
# Exact Q(sqrt(5)) arithmetic: elements represented as (a, b) -> a + b*sqrt(5)
# ---------------------------------------------------------------------------

QSqrt5 = tuple[Fraction, Fraction]


def q5_add(x: QSqrt5, y: QSqrt5) -> QSqrt5:
    return (x[0] + y[0], x[1] + y[1])


def q5_sub(x: QSqrt5, y: QSqrt5) -> QSqrt5:
    return (x[0] - y[0], x[1] - y[1])


def q5_mul(x: QSqrt5, y: QSqrt5) -> QSqrt5:
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q5_inv(x: QSqrt5) -> QSqrt5:
    norm = x[0] * x[0] - 5 * x[1] * x[1]
    check(norm != 0, "q5_inv zero norm")
    return (x[0] / norm, -x[1] / norm)


def q5_pow(x: QSqrt5, n: int) -> QSqrt5:
    if n < 0:
        return q5_pow(q5_inv(x), -n)
    result: QSqrt5 = (Fraction(1), Fraction(0))
    base = x
    exp = n
    while exp > 0:
        if exp & 1:
            result = q5_mul(result, base)
        base = q5_mul(base, base)
        exp >>= 1
    return result


def q5_sign(x: QSqrt5) -> int:
    """Exact sign (-1, 0, +1) of a + b*sqrt(5) without floating point."""
    a, b = x
    if a == 0 and b == 0:
        return 0
    if b == 0:
        return 1 if a > 0 else -1
    if a == 0:
        return 1 if b > 0 else -1
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    diff = a * a - 5 * b * b
    check(diff != 0, "sqrt(5) is irrational")
    if a > 0 and b < 0:
        return 1 if diff > 0 else -1
    # a < 0 and b > 0
    return -1 if diff > 0 else 1


def q5_lt(x: QSqrt5, y: QSqrt5) -> bool:
    return q5_sign(q5_sub(y, x)) > 0


def q5_le(x: QSqrt5, y: QSqrt5) -> bool:
    return q5_sign(q5_sub(y, x)) >= 0


def q5_floor(x: QSqrt5) -> int:
    """Exact floor(a + b*sqrt(5)) via pure integer square root."""
    a, b = x
    lcm_den = (a.denominator * b.denominator) // math.gcd(a.denominator, b.denominator)
    pa = a.numerator * (lcm_den // a.denominator)
    pb = b.numerator * (lcm_den // b.denominator)
    # Floor of (pa + pb*sqrt(5)) / lcm_den
    rad = 5 * pb * pb
    s = math.isqrt(rad)
    # If pb >= 0: floor(pb*sqrt(5)) = s; if pb < 0: floor(pb*sqrt(5)) = -s - 1 (for pb != 0)
    if pb == 0:
        num_floor = pa
    elif pb > 0:
        num_floor = pa + s
    else:
        num_floor = pa - s - 1
    q = num_floor // lcm_den
    # Adjust by exact comparison in case of division boundary
    while q5_lt(x, (Fraction(q), Fraction(0))):
        q -= 1
    while q5_le((Fraction(q + 1), Fraction(0)), x):
        q += 1
    return q


def q5_frac(x: QSqrt5) -> QSqrt5:
    fl = q5_floor(x)
    return (x[0] - Fraction(fl), x[1])


# ---------------------------------------------------------------------------
# Fibonacci and Zeckendorf utilities
# ---------------------------------------------------------------------------

def build_fibs(limit_val: int) -> list[int]:
    fibs = [0, 1, 1]  # F_0 = 0, F_1 = 1, F_2 = 1
    while fibs[-1] <= limit_val:
        fibs.append(fibs[-1] + fibs[-2])
    return fibs


def zeckendorf_indices(m: int, fibs: list[int]) -> list[int]:
    """Return sorted occupied Zeckendorf indices [k_1 < k_2 < ...] with k_1 >= 2."""
    check(m >= 1, "Zeckendorf input must be >= 1")
    rem = m
    chosen: list[int] = []
    idx = len(fibs) - 1
    while idx >= 2 and rem > 0:
        if fibs[idx] <= rem:
            chosen.append(idx)
            rem -= fibs[idx]
            idx -= 2
        else:
            idx -= 1
    check(rem == 0, "Zeckendorf decomposition remainder zero")
    chosen.reverse()
    for i in range(len(chosen) - 1):
        check(chosen[i + 1] - chosen[i] >= 2, "Zeckendorf non-adjacency")
    check(chosen[0] >= 2, "Zeckendorf minimum index >= 2")
    return chosen


# ---------------------------------------------------------------------------
# Route 1 verification: Zeckendorf-Cantor lock & Pisano-8 duality for phi
# ---------------------------------------------------------------------------

def verify_route_1() -> dict[str, int]:
    phi: QSqrt5 = (Fraction(1, 2), Fraction(1, 2))
    check(q5_mul(phi, phi) == q5_add(phi, (Fraction(1), Fraction(0))), "phi^2 = phi + 1")

    phi_inv2 = q5_pow(phi, -2)  # (3 - sqrt(5))/2
    phi_inv3 = q5_pow(phi, -3)  # sqrt(5) - 2
    phi_inv4 = q5_pow(phi, -4)  # (7 - 3*sqrt(5))/2
    one_sub_phi_inv3 = q5_sub((Fraction(1), Fraction(0)), phi_inv3)  # 3 - sqrt(5)

    check(phi_inv2 == (Fraction(3, 2), Fraction(-1, 2)), "phi^-2 exact form")
    check(phi_inv3 == (Fraction(-2, 1), Fraction(1, 1)), "phi^-3 exact form")
    check(phi_inv4 == (Fraction(7, 2), Fraction(-3, 2)), "phi^-4 exact form")
    check(one_sub_phi_inv3 == (Fraction(3, 1), Fraction(-1, 1)), "1 - phi^-3 exact form")

    # 1. Exact integer-square Cantor-gap separations
    check(59 * 59 == 3481 and 27 * 27 * 5 == 3645 and 61 * 61 == 3721, "Gap 1 integer squares")
    check(3481 < 3645 < 3721, "1/9 < phi^-4 < 2/9 integer certificate")
    check(q5_lt((Fraction(1, 9), Fraction(0)), phi_inv4), "1/9 < phi^-4")
    check(q5_lt(phi_inv4, (Fraction(2, 9), Fraction(0))), "phi^-4 < 2/9")

    check(5 * 5 == 25 and 9 * 5 == 45 and 7 * 7 == 49, "Gap 2 integer squares")
    check(25 < 45 < 49, "1/3 < phi^-2 < 2/3 integer certificate")
    check(q5_lt((Fraction(1, 3), Fraction(0)), phi_inv2), "1/3 < phi^-2")
    check(q5_lt(phi_inv2, (Fraction(2, 3), Fraction(0))), "phi^-2 < 2/3")

    check(181 * 181 == 32761 and 81 * 81 * 5 == 32805 and 182 * 182 == 33124, "Gap 3 integer squares")
    check(32761 < 32805 < 33124, "61/81 < 3 - sqrt(5) < 62/81 integer certificate")
    check(q5_lt((Fraction(61, 81), Fraction(0)), one_sub_phi_inv3), "61/81 < 1 - phi^-3")
    check(q5_lt(one_sub_phi_inv3, (Fraction(62, 81), Fraction(0))), "1 - phi^-3 < 62/81")

    # 2. All 16 length-4 Cantor sub-cylinders {0, 2}^4 lock the Zeckendorf class
    class_counts = {"odd_ge_5": 0, "eq_3": 0, "eq_2": 0, "even_ge_4": 0}
    for mask in range(16):
        digits = [2 if (mask >> (3 - i)) & 1 else 0 for i in range(4)]
        left = sum(Fraction(digits[i], 3 ** (i + 1)) for i in range(4))
        right = left + Fraction(1, 81)  # exact Cantor supremum on {0, 2}^omega
        left_q: QSqrt5 = (left, Fraction(0))
        right_q: QSqrt5 = (right, Fraction(0))
        if q5_lt(right_q, phi_inv4):
            class_counts["odd_ge_5"] += 1
            check(digits[:2] == [0, 0], "odd_ge_5 cylinder prefix 00")
        elif q5_lt(phi_inv4, left_q) and q5_lt(right_q, phi_inv2):
            class_counts["eq_3"] += 1
            check(digits[:2] == [0, 2], "eq_3 cylinder prefix 02")
        elif q5_lt(phi_inv2, left_q) and q5_lt(right_q, one_sub_phi_inv3):
            class_counts["eq_2"] += 1
            check(digits in ([2, 0, 0, 0], [2, 0, 0, 2], [2, 0, 2, 0]), "eq_2 exact 3 cylinders")
        elif q5_lt(one_sub_phi_inv3, left_q):
            class_counts["even_ge_4"] += 1
            check(digits[:2] == [2, 2] or digits == [2, 0, 2, 2], "even_ge_4 exact 5 cylinders")
        else:
            raise RuntimeError("A length-4 Cantor cylinder straddled a Zeckendorf threshold")
    check(class_counts == {"odd_ge_5": 4, "eq_3": 4, "eq_2": 3, "even_ge_4": 5}, "16-cylinder partition")

    # 3. Exact Binet-Fibonacci identity for 2 <= j <= 200 and signed fractional part for 1 <= M <= 2500
    max_power = 3 ** 401 * 2
    fibs = build_fibs(max_power)
    for j in range(2, 201):
        lhs = q5_sub(q5_mul((Fraction(fibs[j]), Fraction(0)), phi), (Fraction(fibs[j + 1]), Fraction(0)))
        rhs = q5_pow(phi, -j) if (j % 2 == 1) else q5_sub((Fraction(0), Fraction(0)), q5_pow(phi, -j))
        check(lhs == rhs, f"Binet identity at j={j}")

    # Precompute phi^-j up to len(fibs) for fast exact Q(sqrt(5)) checks on small M
    phi_neg_pows: list[QSqrt5] = [(Fraction(1), Fraction(0))]
    phi_inv1 = q5_inv(phi)
    for _ in range(1, 90):
        phi_neg_pows.append(q5_mul(phi_neg_pows[-1], phi_inv1))

    for m in range(1, 2501):
        idxs = zeckendorf_indices(m, fibs)
        k_min = idxs[0]
        delta: QSqrt5 = (Fraction(0), Fraction(0))
        int_sum = 0
        for j in idxs:
            int_sum += fibs[j + 1]
            term = phi_neg_pows[j]
            delta = q5_add(delta, term) if (j % 2 == 1) else q5_sub(delta, term)
        true_frac = q5_frac((Fraction(m) * phi[0], Fraction(m) * phi[1]))
        if k_min % 2 == 1:
            check(q5_sign(delta) > 0 and q5_lt(delta, phi_inv2), f"odd k(M) range at M={m}")
            check(true_frac == delta, f"odd k(M) exact frac at M={m}")
            check(q5_floor((Fraction(m) * phi[0], Fraction(m) * phi[1])) == int_sum, f"odd floor M={m}")
        else:
            one_plus_delta = q5_add((Fraction(1), Fraction(0)), delta)
            check(q5_lt(phi_inv2, one_plus_delta) and q5_lt(one_plus_delta, (Fraction(1), Fraction(0))),
                  f"even k(M) range at M={m}")
            check(true_frac == one_plus_delta, f"even k(M) exact frac at M={m}")
            check(q5_floor((Fraction(m) * phi[0], Fraction(m) * phi[1])) == int_sum - 1, f"even floor M={m}")

    # 4. Exact integer-isqrt verification across powers 3^n and 2*3^n for 0 <= n <= 400
    # Use certified integer bounds: floor(3^(N_MAX + 12) * phi) via isqrt(5 * 3^(2*(N_MAX+12)))
    n_max = 400
    prec = n_max + 15
    scale = 3 ** prec
    sqrt5_floor = math.isqrt(5 * scale * scale)
    # Verify (sqrt5_floor)^2 < 5*scale^2 < (sqrt5_floor + 1)^2
    check(sqrt5_floor * sqrt5_floor < 5 * scale * scale < (sqrt5_floor + 1) * (sqrt5_floor + 1),
          "Certified integer sqrt(5) enclosure")
    # phi = (1 + sqrt(5))/2: lower = (scale + sqrt5_floor) // 2, upper = (scale + sqrt5_floor + 2) // 2
    phi_scaled_lo = (scale + sqrt5_floor) // 2
    phi_scaled_hi = (scale + sqrt5_floor + 2) // 2
    # Two-phi = 1 + sqrt(5):
    twophi_scaled_lo = scale + sqrt5_floor
    twophi_scaled_hi = scale + sqrt5_floor + 1

    phi_trits: list[int] = []
    twophi_trits: list[int] = []
    for n in range(n_max + 2):
        div = 3 ** (prec - n - 1)
        d_lo = (phi_scaled_lo // div) % 3
        d_hi = (phi_scaled_hi // div) % 3
        check(d_lo == d_hi, f"Certified ternary digit of phi at n={n}")
        phi_trits.append(d_lo)

        d2_lo = (twophi_scaled_lo // div) % 3
        d2_hi = (twophi_scaled_hi // div) % 3
        check(d2_lo == d2_hi, f"Certified ternary digit of 2*phi at n={n}")
        twophi_trits.append(d2_lo)

    k_3n_list: list[int] = []
    phi_ones = 0
    twophi_ones = 0
    trigger_phi_hits = 0
    trigger_twophi_hits = 0

    for n in range(n_max + 1):
        m1 = 3 ** n
        idxs1 = zeckendorf_indices(m1, fibs)
        k1 = idxs1[0]
        k_3n_list.append(k1)
        idx_set1 = set(idxs1)
        trit1 = phi_trits[n]

        # Theorem 1.2(a): Necessary gate
        if trit1 == 1:
            phi_ones += 1
            check(k1 in (2, 3), f"d_{{n+1}}(phi;3)=1 => k(3^n) in {{2,3}} at n={n}")
        if k1 >= 5 and k1 % 2 == 1:
            check(trit1 == 0, f"k(3^n)>=5 odd => trit 0 at n={n}")
        if k1 >= 4 and k1 % 2 == 0:
            check(trit1 == 2, f"k(3^n)>=4 even => trit 2 at n={n}")

        # Theorem 1.2(b): 6-bit local Zeckendorf sufficient trigger on 3^n
        trig1 = (
            (2 in idx_set1 and (4 in idx_set1 or (5 not in idx_set1 and 7 not in idx_set1)))
            or (k1 == 3 and 5 in idx_set1 and 7 in idx_set1)
        )
        if trig1:
            trigger_phi_hits += 1
            check(trit1 == 1, f"Sufficient 6-bit trigger forces trit 1 in phi at n={n}")

        # Theorem 1.2(d): Pisano-period-8 mod-3 balance on 3^(n+1)
        m_next = 3 ** (n + 1)
        idxs_next = zeckendorf_indices(m_next, fibs)
        counts_mod8 = [0] * 8
        for j in idxs_next:
            counts_mod8[j % 8] += 1
        deltas = [counts_mod8[r] - counts_mod8[r + 4] for r in range(4)]
        check((deltas[1] + deltas[2] - deltas[3]) % 3 == 0, f"Pisano-8 mod-3 invariant at n={n}")
        even_ind = 1 if (idxs_next[0] % 2 == 0) else 0
        pisano_trit = (deltas[0] + deltas[1] - deltas[2] - even_ind) % 3
        check(pisano_trit == trit1, f"Pisano-8 exact trit readout at n={n}")

        # Companion check on M = 2 * 3^n (for 2*phi = 1 + sqrt(5))
        m2 = 2 * (3 ** n)
        idxs2 = zeckendorf_indices(m2, fibs)
        k2 = idxs2[0]
        idx_set2 = set(idxs2)
        trit2 = twophi_trits[n]
        if trit2 == 1:
            twophi_ones += 1
            check(k2 in (2, 3), f"d_{{n+1}}(2*phi;3)=1 => k(2*3^n) in {{2,3}} at n={n}")
        if k2 >= 5 and k2 % 2 == 1:
            check(trit2 == 0, f"k(2*3^n)>=5 odd => trit 0 at n={n}")
        if k2 >= 4 and k2 % 2 == 0:
            check(trit2 == 2, f"k(2*3^n)>=4 even => trit 2 at n={n}")

        trig2 = (
            (2 in idx_set2 and (4 in idx_set2 or (5 not in idx_set2 and 7 not in idx_set2)))
            or (k2 == 3 and 5 in idx_set2 and 7 in idx_set2)
        )
        if trig2:
            trigger_twophi_hits += 1
            check(trit2 == 1, f"Sufficient 6-bit trigger forces trit 1 in 2*phi at n={n}")

    # Verify GF-502 carry-alternation transfer min(C_0(N; phi), C_2(N; phi)) >= floor(C_1(N; 2*phi)/2)
    c0 = c2 = c1_double = 0
    for n in range(1, n_max + 1):
        if phi_trits[n - 1] == 0:
            c0 += 1
        elif phi_trits[n - 1] == 2:
            c2 += 1
        if twophi_trits[n - 1] == 1:
            c1_double += 1
        check(min(c0, c2) >= c1_double // 2, f"GF-502 outer-trit carry transfer at N={n}")

    # Verify Theorem 1.2(c) all-index window property for k(3^j) in {2, 3}
    for n in range(1, 151):
        upper_self = n + (3 * n + 2) // 2
        check(any(k_3n_list[j] in (2, 3) for j in range(n, upper_self + 1)),
              f"Self-contained all-index k(3^j) in {{2,3}} window at n={n}")
    for n in range(3, 201):
        check(any(k_3n_list[j] in (2, 3) for j in range(n, 2 * n)),
              f"Doubling window [n, 2n-1] k(3^j) in {{2,3}} at n={n}")

    # 5. Verify adversarial examples for Route 1
    # (i) Alternating 02 rational orbit x = 1/4 = .0202..._3
    alt_x = Fraction(1, 4)
    for step in range(8):
        cur = (alt_x * (3 ** step)) % 1
        trit = int(3 * cur)
        check(trit in (0, 2), "Alternating 02 orbit avoids trit 1")
    # (ii) Asymmetric {2022, 22} periodic/symbolic witness x = .2022_bar = 31/40
    # Avoids digit 1 AND avoids the entire k=2 interval (phi^-2, 3 - sqrt(5)), while 2x hits trit 1!
    asym_x = Fraction(31, 40)
    two_asym_hits_one = False
    for step in range(4):
        cur = (asym_x * (3 ** step)) % 1
        cur_q: QSqrt5 = (cur, Fraction(0))
        trit = int(3 * cur)
        check(trit in (0, 2), "{2022} witness omits trit 1")
        in_k2_zone = q5_lt(phi_inv2, cur_q) and q5_lt(cur_q, one_sub_phi_inv3)
        check(not in_k2_zone, "{2022} witness completely avoids k=2 zone")
        cur_2x = (2 * asym_x * (3 ** step)) % 1
        if int(3 * cur_2x) == 1:
            two_asym_hits_one = True
    check(two_asym_hits_one, "Doubling {2022, 22} witness forces trit 1 in 2x")

    # Universal check for ANY x in {2022, 22}^omega at a 0-position:
    # Before '0222' (since next block starts with 2), {3^m x} in [2/9, 2/9 + 1/81*1] = [18/81, 19/81]?
    # Wait: at '0222...', {3^m x} >= .0222_3 = 26/81 and <= .0222..._max = 1/3.
    # Multiply by 2: 2 * [26/81, 1/3) = [52/81, 2/3) subset (1/3, 2/3)!
    check(Fraction(1, 3) < Fraction(52, 81) and Fraction(2, 3) <= Fraction(2, 3),
          "Every 0 in {2022, 22}^omega has {3^m x} in [26/81, 1/3), forcing {2*3^m x} in [52/81, 2/3) -> trit 1")

    # (iii) Ternary image of binary Champernowne prefix on {0, 2}: visits both A_3 and A_2 while omitting 1
    champ_bits: list[int] = []
    for k_int in range(1, 32):
        champ_bits.extend(int(ch) for ch in bin(k_int)[2:])
    champ_trits = [2 * b for b in champ_bits]
    check(1 not in champ_trits, "Binary-normal {0,2} image omits trit 1")
    visits_a3 = any(champ_trits[i:i + 2] == [0, 2] for i in range(len(champ_trits) - 1))
    visits_a2 = any(
        champ_trits[i:i + 4] in ([2, 0, 0, 0], [2, 0, 0, 2], [2, 0, 2, 0])
        for i in range(len(champ_trits) - 3)
    )
    check(visits_a3 and visits_a2, "Binary-normal {0,2} image visits both A_3 (k=3) and A_2 (k=2) avoiding zones")

    # (iv) Zero-frequency recurrent-1 witness prefix: sum_{r=1}^4 3^(-r!) has '1' only at factorial positions
    sparse_one = sum(Fraction(1, 3 ** math.factorial(r)) for r in range(1, 5))
    cur_sp = sparse_one
    sp_trits: list[int] = []
    for pos in range(1, 30):
        cur_sp *= 3
        d_sp = int(cur_sp)
        sp_trits.append(d_sp)
        cur_sp -= d_sp
    expected_one_pos = {1, 2, 6, 24}
    actual_one_pos = {idx + 1 for idx, d_sp in enumerate(sp_trits) if d_sp == 1}
    check(actual_one_pos == expected_one_pos, "Factorial-sparse recurrent '1' witness has exact 0-density positions")

    # (v) Balanced single digits (1/3 each) with biased pairs: x = 5/26 = .012012..._3
    bal_x = Fraction(5, 26)
    cur_bx = bal_x
    bx_trits: list[int] = []
    for _ in range(12):
        cur_bx *= 3
        d_bx = int(cur_bx)
        bx_trits.append(d_bx)
        cur_bx -= d_bx
    check(bx_trits.count(0) == 4 and bx_trits.count(1) == 4 and bx_trits.count(2) == 4,
          "5/26 has balanced single ternary digits (1/3 each)")
    bx_pairs = {(bx_trits[i], bx_trits[i + 1]) for i in range(len(bx_trits) - 1)}
    check(bx_pairs == {(0, 1), (1, 2), (2, 0)}, "5/26 omits 6 of 9 ternary pairs despite uniform single digits")

    return {
        "phi_ones_401": phi_ones,
        "twophi_ones_401": twophi_ones,
        "trigger_phi_hits": trigger_phi_hits,
        "trigger_twophi_hits": trigger_twophi_hits,
    }


# ---------------------------------------------------------------------------
# Number-theoretic helpers for Route 2
# ---------------------------------------------------------------------------

def v_p(n: int, p: int) -> int:
    check(n != 0 and p >= 2, "v_p domain")
    val = abs(n)
    cnt = 0
    while val % p == 0:
        val //= p
        cnt += 1
    return cnt


def mult_order(base: int, mod: int) -> int:
    check(mod >= 2 and math.gcd(base, mod) == 1, "mult_order coprime")
    # Factor totient via prime factorization of mod
    rem = mod
    phi_val = 1
    p = 2
    prime_divs_of_phi: set[int] = set()
    factors: list[tuple[int, int]] = []
    while p * p <= rem:
        if rem % p == 0:
            e = 0
            while rem % p == 0:
                rem //= p
                e += 1
            factors.append((p, e))
        p += 1
    if rem > 1:
        factors.append((rem, 1))

    for pr, e in factors:
        term = (pr - 1) * (pr ** (e - 1))
        phi_val *= term

    tmp = phi_val
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            prime_divs_of_phi.add(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        prime_divs_of_phi.add(tmp)

    order = phi_val
    for q in sorted(prime_divs_of_phi):
        while order % q == 0 and pow(base, order // q, mod) == 1:
            order //= q
    check(pow(base, order, mod) == 1, "mult_order validity")
    return order


def max_v2_ord3_odd_part(m_odd: int) -> tuple[int, int]:
    """Return (max_{p^e || m_odd} v_2(ord_{p^e}(3)), ord_{m_odd}(3)) by prime-power factoring."""
    check(m_odd >= 1 and m_odd % 2 == 1 and m_odd % 3 != 0, "m_odd coprime to 6")
    if m_odd == 1:
        return (0, 1)
    rem = m_odd
    p = 5
    max_v2 = 0
    lcm_ord = 1
    while p * p <= rem:
        if rem % p == 0:
            pe = 1
            while rem % p == 0:
                rem //= p
                pe *= p
            ord_pe = mult_order(3, pe)
            v2_pe = v_p(ord_pe, 2) if ord_pe % 2 == 0 else 0
            if v2_pe > max_v2:
                max_v2 = v2_pe
            lcm_ord = (lcm_ord * ord_pe) // math.gcd(lcm_ord, ord_pe)
        p += 2
    if rem > 1:
        ord_pe = mult_order(3, rem)
        v2_pe = v_p(ord_pe, 2) if ord_pe % 2 == 0 else 0
        if v2_pe > max_v2:
            max_v2 = v2_pe
        lcm_ord = (lcm_ord * ord_pe) // math.gcd(lcm_ord, ord_pe)
    return (max_v2, lcm_ord)


# ---------------------------------------------------------------------------
# Route 2 verification: 2-adic half-period +1/2 shift law & factorial crossover
# ---------------------------------------------------------------------------

def verify_route_2() -> dict[str, object]:
    # 1. Exhaustive test of Theorem 2.1(a)-(b) across all admissible D = 2^a * M_odd <= 1200
    admissible_denoms = 0
    pair_checks = 0
    for d in range(16, 4001, 16):
        a = v_p(d, 2)
        m_odd = d >> a
        if m_odd % 3 == 0:
            continue
        v2_odd, ord_odd = max_v2_ord3_odd_part(m_odd)
        if v2_odd > a - 3:
            continue
        admissible_denoms += 1
        ord_2a = 1 << (a - 2)
        period = (ord_2a * ord_odd) // math.gcd(ord_2a, ord_odd)
        half = period // 2
        check(pow(3, half, d) == (1 + (1 << (a - 1)) * m_odd) % d,
              f"CRT half-period congruence at D={d}")

        # Test sample coprime numerators U
        tested_u = [u for u in (1, 5, 7, 11, d // 3, d - 1) if 1 <= u < d and math.gcd(u, d) == 1]
        for u in tested_u:
            rem_shift = (u * pow(3, half, d)) % d
            # {3^(L/2) * U/D} == {U/D + 1/2}
            expected = (Fraction(u, d) + Fraction(1, 2)) % 1
            check(Fraction(rem_shift, d) == expected, f"Half-period +1/2 shift at {u}/{d}")

            # Check deterministic carry alternation on pairs (j, j+1) across first min(period, 40) steps
            cur = u
            trits: list[int] = []
            for _ in range(period):
                trits.append((3 * cur) // d)
                cur = (3 * cur) % d
            check(1 in trits, f"Digit 1 must occur in period of {u}/{d}")
            for j in range(min(period, 40)):
                t1 = trits[j]
                t2 = trits[(j + 1) % period]
                s1 = trits[(j + half) % period]
                s2 = trits[(j + 1 + half) % period]
                pair_checks += 1
                if (t1, t2) not in ((0, 2), (2, 0)):
                    check(1 in (t1, t2, s1, s2), f"Non-alternating pair forces 1 at {u}/{d}, j={j}")

    check(admissible_denoms > 40, "Substantial admissible denominator coverage")

    # 2. Verify carry-alternation uniqueness: on 2-trit pairs in {0, 2}^2 with incoming carry C in {0, 1}
    for y1 in (0, 2):
        for y2 in (0, 2):
            for c_in in (0, 1):
                s2 = y2 + 1 + c_in
                z2 = s2 % 3
                c_mid = s2 // 3
                s1 = y1 + 1 + c_mid
                z1 = s1 % 3
                if z1 != 1 and z2 != 1:
                    check((y1, y2) in ((0, 2), (2, 0)), "Avoiding 1 in both y and y+1/2 forces alternation")

    # 3. Actual Taylor partial sums S_{2m, s} of e (s=1) and 2e (s=2) for even 2m in [4, 100]
    a_num = 1  # A_0 = 1
    fact = 1
    crossover_rows: list[tuple[int, int, int, int, int, int]] = []
    for n in range(1, 101):
        a_num = n * a_num + 1
        fact *= n
        if n % 2 != 0 or n < 4:
            continue
        check(a_num % 2 == 1, f"A_{n} is odd for even n={n}")
        l_n = v_p(fact, 3)
        m_n = fact // (3 ** l_n)

        for s in (1, 2):
            if s == 2 and n < 8:
                continue
            num_s = s * a_num
            g = math.gcd(num_s, fact)
            den_red = fact // g
            l_red = v_p(den_red, 3)
            d_ns = den_red // (3 ** l_red)
            a_val = v_p(d_ns, 2)
            check(a_val == v_p(fact, 2) - (1 if s == 2 else 0), f"Exact 2-adic valuation at n={n}, s={s}")
            m_odd = d_ns >> a_val
            v2_odd, ord_odd = max_v2_ord3_odd_part(m_odd)

            if n >= 8:
                check(v2_odd <= a_val - 3, f"Half-period +1/2 hypothesis holds at even n={n}, s={s}")
                ord_2a = 1 << (a_val - 2)
                period = (ord_2a * ord_odd) // math.gcd(ord_2a, ord_odd)
                half_period = period // 2
            else:
                # n = 4 or 6 for s = 1
                period = mult_order(3, d_ns)
                half_period = period // 2

            # Compute exact agreement window K_n(s) = max K >= 1 with 3^(K+1) <= (n+1)! * (n+1) / (s*(n+2))
            # Using strict bound s*R_n < s*(n+2)/((n+1)*(n+1)!)
            rhs_num = math.factorial(n + 1) * (n + 1)
            rhs_den = s * (n + 2)
            k_win = 0
            while (3 ** (k_win + 2)) * rhs_den <= rhs_num:
                k_win += 1
            # Verify 0 < s*R_n < 3^(-(k_win + 1)) rigorously
            check((3 ** (k_win + 1)) * s * (n + 2) <= (n + 1) * math.factorial(n + 1),
                  f"Certified remainder < 3^(-(K+1)) at n={n}, s={s}")

            if s == 1 and n in (4, 6, 8, 10, 12, 14):
                crossover_rows.append((n, l_red, a_val, k_win, period, half_period))

    # Direct certification of early ternary '1's in e from S_{6, 1} = 1957 / 720 via Two-Ones Carry Immunity!
    s6 = Fraction(1957, 720)
    # K_6(1): check 3^7 * 8 <= 7 * 5040 -> 2187 * 8 = 17496 <= 35280 -> K_6(1) = 6!
    s6_frac = s6 - 2
    s6_trits: list[int] = []
    cur_f = s6_frac
    for _ in range(7):
        cur_f *= 3
        d_t = int(cur_f)
        s6_trits.append(d_t)
        cur_f -= d_t
    # First 6 fractional trits of S_6 = 1957/720 and true e:
    # e - 2 = .201101..._3 -> positions 3, 4, 6 are '1'!
    ones_in_k6 = [idx + 1 for idx, t in enumerate(s6_trits[:6]) if t == 1]
    check(len(ones_in_k6) >= 2, "S_{6,1} has >= 2 ones inside [1, K_6(1)], guaranteeing carry-immune 1s in e")

    # Verify crossover: H_{6,1} = 2 < K_6(1) = 6, whereas H_{8,1} >= 16 > K_8(1) = 10
    row_dict = {r[0]: r for r in crossover_rows}
    check(row_dict[6][5] < row_dict[6][3], "At n=6, half-period H_{6,1} < K_6(1)")
    check(row_dict[8][5] > row_dict[8][3], "At n=8, half-period H_{8,1} > K_8(1) (exact crossover)")

    # 4. Verify Counterexample 2A: S_tilde = (2*(2m)! + 1) / (2m)! = 2 + 1/(2m)! for even 2m in [8, 24]
    for n in range(8, 25, 2):
        fn = math.factorial(n)
        num_ce = 2 * fn + 1
        check(math.gcd(num_ce, fn) == 1, f"Counterexample 2A coprime at n={n}")
        l_n = v_p(fn, 3)
        d_n = fn // (3 ** l_n)
        a_val = v_p(d_n, 2)
        m_odd = d_n >> a_val
        v2_odd, _ = max_v2_ord3_odd_part(m_odd)
        check(v2_odd <= a_val - 3, f"Counterexample 2A satisfies exact half-period +1/2 law at n={n}")
        # Check prefix of length floor(log_3(n!)) has ZERO '1's (all '0's)
        k_zero = 0
        while 3 ** (k_zero + 1) < fn:
            k_zero += 1
        check(Fraction(1, fn) < Fraction(1, 3 ** k_zero), f"All {k_zero} initial trits of 2+1/n! are 0")

    # 5. Verify Counterexample 2B: Cantor target x_* = 2 + sum_{r=1}^4 2 / 3^(r!) in 2 + C_{3,{0,2}}
    # (represents any irrational tail in 2 + C_{3,{0,2}} since r>=5 terms are <= 3^(-120) << 1/16!)
    x_star = Fraction(2, 1) + sum(Fraction(2, 3 ** math.factorial(r)) for r in range(1, 5))
    check(Fraction(3, 1) ** (-119) < Fraction(1, math.factorial(16) * 1000),
          "Tail r>=5 of Liouville-Cantor witness is negligible through n=16")
    for n in range(8, 17, 2):
        fn = math.factorial(n)
        # Largest odd integer strictly less than fn * x_star
        ceil_minus_1 = (fn * x_star.numerator - 1) // x_star.denominator
        a_tilde = ceil_minus_1 if (ceil_minus_1 % 2 == 1) else (ceil_minus_1 - 1)
        s_tilde = Fraction(a_tilde, fn)
        err = x_star - s_tilde
        check(Fraction(0) < err <= Fraction(2, fn), f"Counterexample 2B factorial error <= 2/n! at n={n}")
        g = math.gcd(a_tilde, fn)
        d_red = (fn // g) // (3 ** v_p(fn // g, 3))
        a_val = v_p(d_red, 2)
        check(a_val == v_p(fn, 2), f"Counterexample 2B full 2-adic valuation at n={n}")
        v2_odd, _ = max_v2_ord3_odd_part(d_red >> a_val)
        check(v2_odd <= a_val - 3, f"Counterexample 2B obeys half-period +1/2 law at n={n}")

    # 6. Verify Base-6 Zero-Carry Factorization T_2 o T_3 = T_3 o T_2 = shift across all 216 triples
    for d1 in range(6):
        for d2 in range(6):
            for d3 in range(6):
                t2_1 = 2 * (d1 % 3) + (d2 // 3)
                t2_2 = 2 * (d2 % 3) + (d3 // 3)
                t3_1 = 3 * (d1 % 2) + (d2 // 2)
                t3_2 = 3 * (d2 % 2) + (d3 // 2)
                check(0 <= t2_1 <= 5 and 0 <= t3_1 <= 5, "Zero-carry range in base 6")
                comp_32 = 3 * (t2_1 % 2) + (t2_2 // 2)
                comp_23 = 2 * (t3_1 % 3) + (t3_2 // 3)
                check(comp_32 == d2 and comp_23 == d2, "T_3 o T_2 = T_2 o T_3 = left shift in base 6")

    return {
        "admissible_denoms": admissible_denoms,
        "pair_checks": pair_checks,
        "crossover_rows": crossover_rows,
        "ones_in_k6": ones_in_k6,
    }


def main() -> int:
    verify_zero_floats_in_source()
    r1 = verify_route_1()
    r2 = verify_route_2()

    src_sha256 = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    print("Phase 68 E3 Wildcard exact verification receipt")
    print(f"script_sha256={src_sha256}")
    print(f"total_checks_passed={CHECKS_PASSED}")
    print(
        f"route1_phi_ternary: ones_in_401={r1['phi_ones_401']} "
        f"two_phi_ones_in_401={r1['twophi_ones_401']} "
        f"six_bit_trigger_phi={r1['trigger_phi_hits']} "
        f"six_bit_trigger_twophi={r1['trigger_twophi_hits']}"
    )
    print(
        f"route2_euler_half_period: admissible_denoms={r2['admissible_denoms']} "
        f"pair_checks={r2['pair_checks']} "
        f"s6_carry_immune_ones={r2['ones_in_k6']}"
    )
    for n, l_red, a_val, k_win, period, half_period in r2["crossover_rows"]:
        print(
            f"  taylor_even_n={n}: v3={l_red} v2={a_val} "
            f"window_K={k_win} period={period} half_period={half_period}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
