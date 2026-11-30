"""Exact finite checks for Phase 28 Track C. Run with python -B."""

import ast
import io
import math
import re
import tokenize
from collections import Counter
from fractions import Fraction
from pathlib import Path


COUNTS = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(f"{group}, check {COUNTS[group] + 1}")
    COUNTS[group] += 1


def audit():
    source = Path(__file__).read_bytes()
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value) in (float, complex):
            raise AssertionError("inexact constant")
        if isinstance(node, (ast.Div, ast.ImportFrom, ast.Import)):
            if isinstance(node, ast.Div):
                raise AssertionError("use explicit Fraction for rational division")
            names = [alias.name for alias in node.names]
            names.append(getattr(node, "module", None))
            if set(names) & {"decimal", "numpy", "cmath", "statistics"}:
                raise AssertionError("unaudited arithmetic import")
        if isinstance(node, ast.Name) and node.id in {"eval", "exec", "__import__"}:
            raise AssertionError("dynamic source execution")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex"}:
                raise AssertionError("inexact conversion")
            if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                if node.func.value.id == "math" and node.func.attr not in {"gcd", "lcm"}:
                    raise AssertionError("unaudited math call")
    tokens = list(tokenize.tokenize(io.BytesIO(source).readline))
    for token in tokens:
        if token.type == tokenize.NUMBER and not re.fullmatch(r"[0-9][0-9_]*", token.string):
            raise AssertionError(f"unaudited number token {token.string}")
    print("Audit: AST and tokenizer passed (zero float literals, conversions, or true division).")


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation requires a nonzero integer")
    power = 0
    while n % p == 0:
        n //= p
        power += 1
    return power


def lag_terms(c, limit):
    d, j = 1, 1
    while d <= limit:
        yield d, c ** (d - j)
        d, j = c * d + 1, j + 1


def truncated_a(c, p, t):
    d, j = 1, 1
    a = [1]
    while valuation(c, p) * (d - j) < t:
        a.extend([0] * (d - len(a)))
        a.append(pow(c, d - j, p**t))
        d, j = c * d + 1, j + 1
    return a


def poly_value(coeffs, x, modulus):
    value = 0
    for coeff in reversed(coeffs):
        value = (value * x + coeff) % modulus
    return value


def poly_product(a, b, modulus):
    coeffs = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coeffs[i + j] += x * y
    return [x % modulus for x in coeffs]


def reciprocal(c, limit, modulus=None):
    terms = list(lag_terms(c, limit))
    if modulus is not None:
        terms = [(d, a % modulus) for d, a in terms if a % modulus]
    h = [1]
    for n in range(1, limit + 1):
        coeff = -sum(a * h[n - d] for d, a in terms if d <= n)
        h.append(coeff if modulus is None else coeff % modulus)
    return h


def lambert(c, h, modulus=None):
    result = [0] * len(h)
    for n in range(1, len(h)):
        for q in range(1, (len(h) - 1) // n + 1):
            if q % c:
                r = q * n
                factor = c ** (r - n) if modulus is None else pow(c, r - n, modulus)
                result[r] -= factor * h[n]
    return result if modulus is None else [x % modulus for x in result]


def predicted_period(c, p, t):
    s = valuation(c, p) * (c - 1)
    if p != 2:
        return 2 * p ** max(0, t - s)
    if c == 2:
        return 2 ** max(0, t - 2)
    return 1 if t == 1 else 2 ** (1 + max(0, t - s - 1))


def extra_valuation(c, r, p):
    q = next((q for q in range(2, r + 1) if r % q == 0 and q % c), None)
    return None if q is None else valuation(c, p) * (r - r // q)


def lambert_onset(c, p, t):
    k = (t - 1) // valuation(c, p)
    if c != 2:
        return 2 * k + 1
    if t <= 3:
        return t
    return 2 * k


def prime_factors(n):
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))]


def finite_model(c, p, t, group):
    modulus = p**t
    a = truncated_a(c, p, t)
    e = valuation(c, p)
    root, precision = p - 1, p
    for _ in range(1, t):
        lifts = [root + j * precision for j in range(p)
                 if poly_value(a, root + j * precision, p * precision) == 0]
        check(group, len(lifts) == 1)
        root = lifts[0]
        precision *= p
    check(group, poly_value(a, root, modulus) == 0)
    s = e * (c - 1)
    if c == 2:
        check(group, (root - 1) % (2 ** min(t, 2)) == 0)
        if t > 2:
            check(group, valuation(root - 1, 2) == 2)
    else:
        check(group, (root + 1) % (p ** min(t, s)) == 0)
        if t > s:
            check(group, valuation(root + 1, p) == s)
    lam = pow(root, -1, modulus)
    b = [1]
    for ai in a[1:-1]:
        b.append((ai + lam * b[-1]) % modulus)
    check(group, poly_product([1, -lam], b, modulus) == a)
    check(group, all(bi % p == 0 for bi in b[1:]))
    c_poly = [1]
    term = [1]
    perturbation = [0] + [-bi for bi in b[1:]]
    for _ in range(1, (t - 1) // s + 1):
        term = poly_product(term, perturbation, modulus)
        while len(term) > 1 and term[-1] == 0:
            term.pop()
        c_poly.extend([0] * (len(term) - len(c_poly)))
        for i, coeff in enumerate(term):
            c_poly[i] = (c_poly[i] + coeff) % modulus
    while c_poly[-1] == 0:
        c_poly.pop()
    onset = len(c_poly) - 1
    k = (t - 1) // e
    check(group, poly_product(c_poly, b, modulus) == [1] + [0] * (onset + len(b) - 1))
    check(group, onset <= (c * k) // (c - 1))
    check(group, onset <= ((t - 1) // s) * (len(a) - 2))
    if len(a) <= c + 2:
        check(group, onset == c * (k // (c - 1)))
    scale = poly_value(c_poly, root, modulus)
    check(group, scale % p == 1)
    return lam, scale, onset


def local_period(c, p, t):
    group = "local"
    modulus = p**t
    group_size = predicted_period(c, p, t)
    s = valuation(c, p) * (c - 1)
    lam, scale, onset = finite_model(c, p, t, group)
    check(group, pow(lam, group_size, modulus) == 1)
    order_primes = {2, p} if group_size % 2 == 0 else {p}
    for prime in order_primes:
        if group_size % prime == 0:
            check(group, pow(lam, group_size // prime, modulus) != 1)

    onset_h = lambert_onset(c, p, t)
    limit = max(2 * group_size + onset, 2 * group_size + onset_h)
    h = reciprocal(c, limit, modulus)
    big_h = lambert(c, h, modulus)
    for n in range(limit + 1):
        model = scale * pow(lam, n, modulus) % modulus
        check(group, math.gcd(h[n], p) == 1)
        if n >= onset:
            check(group, h[n] == model)
        if n == onset - 1:
            check(group, h[n] != model)
        if n == 0:
            continue
        if n >= onset_h:
            check(group, big_h[n] == -model % modulus)
        if n == onset_h - 1:
            check(group, big_h[n] != -model % modulus)
        weight = extra_valuation(c, n, p)
        excess = (big_h[n] + h[n]) % modulus
        if weight is None or weight >= t:
            check(group, excess == 0)
        else:
            check(group, excess != 0 and valuation(excess, p) == weight)

    orbit = {h[n] for n in range(onset, onset + group_size)}
    if p != 2:
        m = p ** min(s, t)
        expected = {x for x in range(modulus) if x % m in {scale % m, -scale % m}}
    elif c == 2:
        m = 2 ** min(2, t)
        expected = {x for x in range(modulus) if x % m == scale % m}
    else:
        m = 2 ** min(t, s + 1)
        expected = {x for x in range(modulus) if x % m in {scale % m, scale * lam % m}}
    check(group, len(orbit) == group_size and orbit == expected)
    return group_size, onset, onset_h


def period_certificates():
    for t, expected in [(3, 4), (4, 4), (5, 20)]:
        check("local", poly_value(truncated_a(2, 2, t), 1, 2**t) == expected)
    print("A(2): mod 8 = 4, mod 16 = 4, mod 32 = 20")
    h_two = reciprocal(2, 3)
    big_h_two = lambert(2, h_two)
    check("local", (h_two[2], h_two[3], big_h_two[2] % 8, big_h_two[3] % 8) == (1, -3, 7, 7))
    local_cases = [(2, 2, 9), (3, 3, 6), (4, 2, 9), (5, 5, 6),
                   (6, 2, 8), (6, 3, 8), (7, 7, 8), (9, 3, 8),
                   (10, 2, 8), (10, 5, 8), (15, 3, 8), (15, 5, 8)]
    for c, p, last in local_cases:
        rows = [local_period(c, p, t) for t in range(1, last + 1)]
        print(f"Local c={c}, p={p}, t=1..{last} (T, N_h, N_H): {rows}")
    composite_cases = [(4, 6), (6, 7), (9, 10), (10, 11), (12, 13),
                       (15, 16), (18, 19), (35, 36)]
    for c, high_t in composite_cases:
        for t in [1, 2, 3, 4, high_t]:
            p_t = [(p, valuation(c, p) * t) for p in prime_factors(c)]
            periods = [predicted_period(c, p, u) for p, u in p_t]
            period = math.lcm(*periods)
            check("CRT", period == math.lcm(2, c ** max(0, t - c + 1)))
            start = 2 * t - 1
            h = reciprocal(c, start + 2 * period, c**t)
            big_h = lambert(c, h, c**t)
            orbit = big_h[start:start + period]
            check("CRT", orbit == big_h[start + period:start + 2 * period])
            check("CRT", len(set(orbit)) == period)
            phases = [tuple(x % p**u for p, u in p_t) for x in orbit]
            check("CRT", len(set(phases)) == period)
            for (p, u), local in zip(p_t, periods):
                frequencies = Counter(x % p**u for x in orbit)
                check("CRT", len(frequencies) == local and set(frequencies.values()) == {period // local})
            if start > 1:
                check("CRT", big_h[start - 1] != big_h[start + period - 1])
            if t == high_t:
                print(f"CRT c={c}, t={t}: local periods={periods}, T={period}, N_H={start}")
    for c in [2, 3, 4, 6, 9, 15]:
        h = reciprocal(c, 192)
        coeffs = lambert(c, h)
        for r in range(1, len(h)):
            for p in prime_factors(c):
                e = valuation(c, p)
                t = 1 + (r * e * (c - 1)) // c
                check("moving", (coeffs[r] + h[r]) % (p ** min(t, e * ((r + 1) // 2))) == 0)
                check("moving", h[r] % p == (-1)**r % p and coeffs[r] % p == (-1)**(r + 1) % p)
            if r % 16 == 0:
                for p in prime_factors(c):
                    t = 1 + valuation(c, p) * (r - 1) // 2
                    lam, scale, onset = finite_model(c, p, t, "moving")
                    modulus = p**t
                    value = scale * pow(lam, r, modulus) % modulus
                    check("moving", r >= onset and r >= lambert_onset(c, p, t))
                    check("moving", value == h[r] % modulus == -coeffs[r] % modulus)


def interval_rational(lo, hi):
    prefix = []
    while True:
        low_floor = lo.numerator // lo.denominator
        high_floor = hi.numerator // hi.denominator
        if lo == low_floor or low_floor != high_floor:
            value = Fraction(low_floor if lo == low_floor else low_floor + 1)
            break
        prefix.append(low_floor)
        lo, hi = Fraction(1, hi - low_floor), Fraction(1, lo - low_floor)
    for a in reversed(prefix):
        value = a + Fraction(1, value)
    return value, len(prefix)


def solve(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivots = []
    for k in range(len(rows)):
        pivot_index = next((i for i in range(k, len(rows)) if rows[i][k]), None)
        if pivot_index is None:
            return None, Fraction(0)
        if k != pivot_index:
            rows[k], rows[pivot_index] = rows[pivot_index], rows[k]
        pivot = rows[k][k]
        pivots.append(pivot if k == pivot_index else -pivot)
        rows[k] = [Fraction(x, pivot) for x in rows[k]]
        for i, row in enumerate(rows):
            if i != k:
                rows[i] = [x - row[k] * y for x, y in zip(row, rows[k])]
    det = Fraction(1)
    for pivot in pivots:
        det *= pivot
    return [row[-1] for row in rows], det


def rational_certificates():
    n = 384
    h = reciprocal(3, n)
    big_h = lambert(3, h)
    denominator = 12**n
    numerator = 0
    for a in big_h:
        numerator = 12 * numerator + a
    check("value", numerator % 3 == (-1)**(n + 1) % 3)
    center = Fraction(numerator, denominator)
    tail = Fraction(1, 3 * 4**n)
    lo, hi = center - tail, center + tail
    small, prefix_len = interval_rational(lo, hi)
    check("value", lo < small < hi)
    digits = 10**40
    lower = (lo * digits).__floor__()
    check("value", lower == (hi * digits).__floor__())
    print(f"C_3,2: 0.{lower:040d}... (N={n}, shared interval CF terms={prefix_len})")
    print(f"C_3,2: all positive reduced denominators below {small.denominator} excluded")

    # Independent positive grouped-series enclosure, with monotone A bounds.
    group_lo, group_hi = Fraction(0), Fraction(0)
    for m in range(1, 101):
        if m % 3 == 0:
            continue
        a = Fraction(1)
        j, d = 1, 1
        while m * d <= 112:
            a += Fraction(1, 3**j * 4 ** (m * d))
            j, d = j + 1, 3 * d + 1
        error = Fraction(3, 2 * 3**j * 4 ** (m * d))
        group_lo += 1 - Fraction(1, a)
        group_hi += 1 - Fraction(1, a + error)
    group_hi += Fraction(1, 6 * 4**100)
    check("value", group_lo < hi and group_hi > lo)
    check("value", (group_lo * digits).__floor__() == (group_hi * digits).__floor__() == lower)

    g = [Fraction(a, 3**r) for r, a in enumerate(h)]
    remaining_mass = 1 - sum(abs(a) for a in g[1:])
    check("value", remaining_mass >= 0)
    residue_tail = Fraction(4 * remaining_mass, 3 * (n + 1))
    signed_orders = []
    for order in range(1, 17):
        residue = sum((-Fraction(a, r) if r % order == 0 else 0)
                      + (Fraction(a, 3 * r) if 3 * r % order == 0 else 0)
                      for r, a in enumerate(g[1:], 1))
        if abs(residue) > residue_tail:
            signed_orders.append(order if residue > 0 else -order)
    check("value", bool(signed_orders))
    print(f"C_3 Lambert radial limits, certified signed orders 1..16: {signed_orders}")

    # Type (j-1,j) Pade to L(3x), whose constant coefficient is zero.
    nonsingular, below_one, depths = [], [], []
    for j in range(1, 17):
        system = [[big_h[k - i] for i in range(j, 0, -1)] + [-big_h[k]]
                  for k in range(j, 2 * j)]
        solution, det = solve(system)
        if solution is None:
            check("Pade", det == 0)
            continue
        check("Pade", det.denominator == 1 and det)
        nonsingular.append(j)
        q = [Fraction(1)] + list(reversed(solution))
        coeffs = [sum(q[i] * big_h[k - i] for i in range(min(j, k) + 1))
                  for k in range(2 * j + 1)]
        check("Pade", all(x == 0 for x in coeffs[j:2 * j]))
        pval = sum(Fraction(a, 12**k) for k, a in enumerate(coeffs[:j]))
        qval = sum(Fraction(a, 12**k) for k, a in enumerate(q))
        check("Pade", qval != 0)
        approx = Fraction(pval, qval)
        v = approx.denominator
        check("Pade", not lo <= approx <= hi)
        near = min(abs(lo - approx), abs(hi - approx)) * v
        far = max(abs(lo - approx), abs(hi - approx)) * v
        check("Pade", far < 1 or near > 1)
        if far < 1:
            below_one.append(j)
        depths.append(valuation(det.numerator, 3))
    print(f"Pade orders 1..16: nonsingular={nonsingular}")
    print(f"Pade orders 1..16: determinant v_3={depths}; 0 < v*error < 1 at {below_one}")
    for t in range(1, 9):
        for j in range(1, 9):
            mod = 3**t
            start = lambert_onset(3, 3, t)
            h_tail = reciprocal(3, start + 2 * j, mod)
            coeffs = lambert(3, h_tail, mod)
            for i in range(j):
                for k in range(j):
                    check("Pade", (coeffs[start + i + k] * coeffs[start]
                                   - coeffs[start + i] * coeffs[start + k]) % mod == 0)


def stoneham_prefix(b, c, k):
    p = 0
    last = 1
    for i in range(1, k + 1):
        m = c**i
        p = c * b ** (m - last) * p + 1
        last = m
    return Fraction(p, c**k * b**last)


def reciprocal_run_certificates():
    group = "runs"
    k = 8
    alpha = stoneham_prefix(2, 3, k)
    alpha_hi = alpha + Fraction(2, 3 ** (k + 1) * 2 ** (3 ** (k + 1)))
    lo, hi = Fraction(1, alpha_hi), Fraction(1, alpha)
    length = 8000
    lo_bits = (lo * 2**length).__floor__()
    check(group, lo_bits == (hi * 2**length).__floor__())
    digits = format(lo_bits % 2**length, f"0{length}b")
    transitions = sum(a != b for a, b in zip(digits, digits[1:]))
    lengths = []
    run = 1
    for a, b in zip(digits, digits[1:]):
        if a == b:
            run += 1
        else:
            lengths.append(run)
            run = 1
    lengths.append(run)
    print(f"Binary reciprocal prefix: digits={length}, transitions={transitions}, max observed run={max(lengths)}")

    j_value = 0
    for n, h in enumerate(reciprocal(3, 60)):
        j_value = 192 * j_value + h
        dense_prefix = Fraction(24 * j_value, 192**n)
        radius = Fraction(24, 64 ** (n + 1))
        check(group, dense_prefix - radius < hi and dense_prefix + radius > lo)
        if n >= 1:
            shifted = dense_prefix * 2 ** (6 * n)
            check(group, shifted.denominator == 3 ** (n - 1))
        if n >= 2:
            modulus, order = 3 ** (n - 1), 2 * 3 ** (n - 2)
            check(group, pow(2, order, modulus) == 1 and pow(2, order // 2, modulus) != 1)
            if order % 3 == 0:
                check(group, pow(2, order // 3, modulus) != 1)

    for k in range(2, 7):
        m = 3**k
        prefix = stoneham_prefix(2, 3, k)
        p, q = prefix.numerator, prefix.denominator
        e = q * (alpha - stoneham_prefix(2, 3, k + 1))
        e_bound = Fraction(2, 9 * 2 ** (8 * m))
        check(group, 0 < e < e_bound)
        for n in [2 * m - 5, 2 * m, 3 * m, 5 * m, 6 * m - 6]:
            s = n + 5 - 2 * m
            check(group, 0 <= s < 4 * m and 4 * (s + 1) <= 3 * (n + 1))
            for j in range(k + 3):
                y = Fraction(hi, 3**j)
                a = (2**n * y + Fraction(1, 2)).__floor__()
                v = max(0, j - k)
                jp = j + 1 - v
                d = a - 2**n * y
                integer = 3**v * a * p - 3 ** (k + v - j) * 2 ** (n + m)
                reduced = Fraction(Fraction(2**s * hi, 3**jp), 32)
                check(group, 3**v * (p + e) * d == integer + reduced + 3**v * a * e)
                prefix_next = stoneham_prefix(2, 3, k + 1)
                compare = Fraction(2**n, 3**j * prefix_next)
                gap = abs(compare - a)
                check(group, gap >= Fraction(1, 3**j * prefix_next.numerator))
                check(group, abs(2**n * y - compare) < Fraction(1, 2 * 3**j * prefix_next.numerator))


def rational_function_certificates():
    group = "functions"
    examples = [(2, 3), (3, 4), (2, 5), (3, 10), (2, 35)]
    for b, c in examples:
        last = 2 if c == 35 else 4
        for k in range(2, last + 1):
            x = stoneham_prefix(b, c, k)
            q = x.denominator
            primes = prime_factors(b * c)
            for a, d in [(0, 1), (1, 1), (2, 1), (4, 2), (1, 3)]:
                y = Fraction(x**a, 1 + x**d)
                denominator = y.denominator
                for p in primes:
                    expected = max(0, (a - d) * valuation(q, p))
                    check(group, valuation(denominator, p) == expected)
                    denominator //= p**expected
                check(group, denominator == q**d + x.numerator**d)
    print("Rational image families checked: x^a/(1+x^d), (a,d)=(0,1),(1,1),(2,1),(4,2),(1,3)")


def main():
    audit()
    period_certificates()
    rational_certificates()
    reciprocal_run_certificates()
    rational_function_certificates()
    print("Exact checks: " + ", ".join(f"{name}={count}" for name, count in COUNTS.items()))
    print(f"Total exact checks: {sum(COUNTS.values())}")


if __name__ == "__main__":
    main()
