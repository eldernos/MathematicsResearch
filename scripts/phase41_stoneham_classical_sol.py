"""Exact replay for Phase 41 Wave I, Tracks M, O and P."""

import ast
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, gcd, isqrt, prod
from pathlib import Path


def require(condition, context):
    if not condition:
        raise AssertionError(context)


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    imports = {
        "fractions": {"Fraction"},
        "functools": {"cache"},
        "itertools": {"product"},
        "math": {"comb", "gcd", "isqrt", "prod"},
        "pathlib": {"Path"},
    }
    calls = {
        "AssertionError", "Q", "Path", "abs", "all", "any", "cache", "comb",
        "dict", "divmod", "enumerate", "gcd", "int", "isinstance", "isqrt", "len",
        "list", "max", "min", "pow", "print", "prod", "product", "range",
        "set", "sum", "tuple", "type", "zip",
    }
    attributes = {
        "add", "append", "denominator", "module", "name", "names", "asname",
        "level", "numerator", "body", "value", "attr", "func", "id", "op", "right",
        "parse", "walk", "read_text",
    }
    definitions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            require(type(node.value) in {int, bool, str, type(None)}, node)
        require(not isinstance(node, (ast.Div, ast.Lambda)), node)
        if isinstance(node, ast.Import):
            require(all(item.name == "ast" and item.asname is None for item in node.names), node)
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in imports, node)
            require(all(item.name in imports[node.module] and
                        item.asname == ("Q" if item.name == "Fraction" else None)
                        for item in node.names), node)
        if isinstance(node, ast.Attribute):
            require(node.attr in attributes or
                    isinstance(node.value, ast.Name) and node.value.id == "ast", node)
        if isinstance(node, ast.Call):
            target = node.func
            if isinstance(target, ast.Name):
                require(target.id in calls or target.id in definitions, node)
            else:
                require(isinstance(target, ast.Attribute), node)
                require(target.attr in {"add", "append"} or
                        isinstance(target.value, ast.Name) and target.value.id == "ast"
                        and target.attr in {"parse", "walk"} or
                        isinstance(target.value, ast.Call)
                        and isinstance(target.value.func, ast.Name)
                        and target.value.func.id == "Path" and target.attr == "read_text", node)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            require(not isinstance(node.right, ast.UnaryOp), node)
    print("AST: exact literals, no true division, approved imports and calls")


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def order(n, p):
    require(n != 0, (n, p))
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def residue(value, p):
    value = Q(value)
    return value.numerator * pow(value.denominator, -1, p) % p


@cache
def mass(a, cut, z, modulus):
    if a == 0:
        return 1
    if cut == 0:
        return 0
    if cut >= a:
        return pow(1 - z, -a, modulus)
    return sum(comb(a, m) * pow(z, a - m, modulus) *
               mass(a - m, 2 * (cut - m), z, modulus)
               for m in range(int(cut) + 1)) % modulus


def closed_mass_orbit(degree, p):
    live = [(a, n) for a in range(1, degree + 1) for n in range(a)]
    index = {state: i for i, state in enumerate(live)}
    constant = len(live)
    values = [mass(a, Q(n), 2, p) for a, n in live] + [1]
    transitions = []
    for digit in (0, 1):
        rows = []
        for a, n in live:
            row = []
            for m in range(n + 1):
                left, budget = a - m, 2 * (n - m) + digit
                weight = comb(a, m) * 2 ** left
                if budget >= left:
                    row.append((constant, weight * (-1) ** left))
                else:
                    row.append((index[left, budget], weight))
            rows.append(row)
        transitions.append(rows)
    start = tuple(int(i == index[degree, 1]) for i in range(constant + 1))
    seen, pending = {start}, [start]
    for row in pending:
        require(sum(u * v for u, v in zip(row, values)) % p != 0, (degree, p, row))
        for rows in transitions:
            child = [0] * constant + [row[constant]]
            for u, targets in zip(row, rows):
                if u:
                    for j, weight in targets:
                        child[j] += u * weight
            child = tuple(u % p for u in child)
            if child not in seen:
                seen.add(child)
                pending.append(child)
    return len(seen)


def check_stoneham():
    cases = ((3, 2731, 1270), (4, 43691, 67643), (4, 262657, 42454))
    for degree, p, count in cases:
        require(prime(p), p)
        require(closed_mass_orbit(degree, p) == count, (degree, p, count))
    require(mass(18, Q(131, 128), pow(2, 9, 27), 27) == 0, "third-order cell")
    print("M1: three closed nonzero orbits", cases, "and the third-order zero residue")


def check_shell_separation():
    # Two late candidates on the same root sheet must agree at the lesser precision.
    cases = 0
    for p, stride in ((3, 2), (5, 4)):
        for depth in range(1, 5):
            step = stride * p ** depth
            for root in range(step):
                a, b = root + step, root + 3 * step
                require(order(b - a, p) >= depth and b - a >= p ** depth, (p, depth, root))
                cases += 1
    print("M2: shell separation at", cases, "finite lifted pairs")


def reciprocal_coefficients(a, t, limit):
    coefficients = [Q(1, a)]
    for k in range(1, limit + 1):
        power, index, total = 1, 1, Q(0)
        while power <= k:
            total += Q(coefficients[k - power], t * 3 ** index)
            power *= 3
            index += 1
        coefficients.append(-Q(total, a))
    return coefficients


def ternary_leading(k):
    digits = []
    while k:
        k, d = divmod(k, 3)
        digits.append(d)
    weight = sum(digits)
    permutations, room = 1, weight
    for digit in digits:
        permutations *= comb(room, digit)
        room -= digit
    exponent = sum(j * digit for j, digit in enumerate(digits, 1))
    return weight, Q((-1) ** weight * permutations, 3 ** exponent)


def check_reciprocal():
    cases = 0
    for k in range(2, 5):
        t = 3 ** k
        B = 2 ** t
        a = sum(Q(1, 3 ** j * 2 ** (3 ** j)) for j in range(1, k + 1))
        U = int(a * t * B)
        z = Q(1, B ** 3)
        coefficients = reciprocal_coefficients(a, t, 12)
        expanded = Q(1, a + Q(z, 3 * t) + Q(z ** 3, 9 * t) + Q(z ** 9, 27 * t))
        for j in range(1, 11):
            start = sum(coefficients[i] * z ** i for i in range(j + 1)) * B ** (3 * j)
            depth3 = order(start.denominator, 3)
            require(start.denominator // 3 ** depth3 == U ** (j + 1) and
                    depth3 <= max(0, j - k), (k, j))
            reference = expanded * B ** (3 * j)
            require(abs(reference - start) < Q(200 ** (j + 2), t * B ** 3), (k, j))
            weight, leading = ternary_leading(j)
            scaled = coefficients[j] * t ** weight * a ** (weight + 1)
            require(scaled != 0 and scaled * leading > 0, (k, j))
            cases += 1
        require(coefficients[3] == -Q(1, 9 * t * a ** 2) - Q(1, 27 * t ** 3 * a ** 4), k)
    print("M3:", cases, "rational starts, exact denominators and Taylor error checks")


def check_signed_model():
    checks = 0
    for width in range(2, 8):
        for mask in range(1, 2 ** width, 2):
            shifts = [j for j in range(1, width) if mask & (1 << j)]
            result = sum(bits[0] * (2 * bits[1] - 1) * prod(bits[j] for j in shifts)
                         for bits in product((0, 1), repeat=width))
            expected = Q(2 ** width, 2 ** (len(shifts) + 1)) if 1 in shifts else 0
            require(result == expected, (width, shifts))
            checks += 1
    print("O1:", checks, "signed local moments of the conversion barrier")


def check_cube_depth():
    end = 29 * 27 ** 2
    triples = [0] * (end + 1)
    exponents = [0] * (end + 1)
    for x, y, z in product(range(1, 29), repeat=3):
        cut = x ** 3 + y ** 3 + z ** 3
        if cut <= end:
            depth = order(x * y * z, 3)
            triples[cut] += 3 ** (9 - depth)
            exponents[cut] = max(exponents[cut], depth)
    acc, peak = 0, 0
    thresholds = [(size * 27 ** a, 3 * a + j)
                  for a in range(4) for j, size in enumerate((3, 29, 55))]
    checked = 0
    for cut in range(3, end):
        acc = (4 * acc + triples[cut]) % 3 ** 10
        peak = max(peak, exponents[cut])
        E = max(e for position, e in thresholds if position <= cut)
        require(peak == E, (cut, E, peak))
        if E % 3 == 0:
            require(9 - order(acc, 3) == E, (cut, E, acc))
            checked += 1
        else:
            require(acc % 3 ** (10 - E) == 0, (cut, E))
    print("O2:", end - 3, "cube cuts with envelope checked,", checked, "full-depth cuts")


def multiply(z, w, radicand):
    a, b = z
    c, d = w
    return a * c + radicand * b * d, a * d + b * c


def quadratic_power(z, n, radicand):
    result = (1, 0)
    for _ in range(n):
        result = multiply(result, z, radicand)
    return result


def polylog_row(s, stride, z):
    return tuple(stride ** s * quadratic_power(z, j // stride, -1)[0]
                 if j % stride == 0 else 0 for j in range(1, 121))


def periodic_row(row, base):
    return tuple(x * Q(1, base ** k) for k in range(120 // len(row)) for x in row)


def combination(weights, rows):
    return tuple(sum(w * v for w, v in zip(weights, column)) for column in zip(*rows))


def normalized(row):
    return tuple(x * 2 ** (j // 2) for j, x in enumerate(row, 1))


def bbp_rows():
    A = periodic_row((16, -16, -8, -16, -4, -4, 2, 0), 16)
    E1, E2, E3, E6 = (polylog_row(2, 2 * d, (Q(1, 2 ** d), 0)) for d in (1, 2, 3, 6))
    B = combination((36, -36, -12, 6), (E1, E2, E3, E6))
    I = polylog_row(2, 2, (0, Q(1, 2)))
    L = polylog_row(2, 1, (Q(-1, 2), Q(1, 2)))
    J = polylog_row(2, 3, (Q(1, 4), Q(1, 4)))
    K = polylog_row(2, 5, (Q(1, 8), Q(1, 8)))
    C = combination((Q(144, 5), Q(-144, 5), Q(-48, 5)), (I, L, J))
    D = combination((192, 192, -96, -24), (I, J, K, E1))
    E = combination((10, -9), (C, A))
    G = combination((10, -6, -3), (B, E, D))
    T = periodic_row((2048, -11264, -1024, 11776, -512, 4096, 256, 3456,
                      128, -704, -64, -128, -32, -176, 16, 216, 8, 64, -4, 46,
                      -2, -11, 1, 0), 4096)
    atoms = ((5, (Q(1, 8), Q(1, 8))), (1, (Q(1, 2), Q(1, 2))),
             (3, (Q(1, 4), Q(1, 4))), (2, (0, Q(1, 2))))
    V = combination((1536, 3072, -4608, -8832),
                    tuple(polylog_row(3, stride, z) for stride, z in atoms))
    return G, T, combination((4, -3), (V, T))


def angle_interval(den):
    partial = sum(Q((-1) ** j, (2 * j + 1) * den ** (2 * j + 1)) for j in range(32))
    return partial, partial + Q(1, 65 * den ** 65)


def check_bbp():
    G, T, W = bbp_rows()
    a, b = angle_interval(5)
    c, d = angle_interval(239)
    pi2_lo, pi2_hi = (16 * a - 4 * d) ** 2, (16 * b - 4 * c) ** 2
    partial = sum(Q(v, k * k) for k, v in enumerate(G, 1))
    tail = sum(abs(v) for v in G) * Q(1, 2 ** 60 - 1)
    require(max(partial - tail, pi2_lo) <= min(partial + tail, pi2_hi), "pi^2 enclosure")
    for r in range(1, 121):
        if gcd(r, 120) != 1:
            continue
        g, t, w = (normalized(row) for row in (G, T, W))
        require(all(g[(k * r - 1) % 120] == 0 for k in range(1, 5)), r)
        require(abs(g[(5 * r - 1) % 120]) == 3600, (r, g[(5 * r - 1) % 120]))
        require(abs(t[r - 1]) == 2048 and w[r - 1] == 0, r)
        require(w[(2 * r - 1) % 120] == 67584, r)

    shell_counts = []
    for row, s, first, last in ((G, 2, 5, 149), (T, 3, 1, 5), (W, 3, 2, 74)):
        row = normalized(row)
        checks = 0
        for r, sign in product(range(1, 121), (-1, 1)):
            if gcd(r, 120) != 1:
                continue
            total = Q(0)
            for h in range(1, last + 1):
                total += sign ** h * Q(row[(h * r - 1) % 120], 2 ** (h // 2) * h ** s)
                require((total != 0) == (h >= first), (s, first, r, sign, h))
                checks += 1
        shell_counts.append(checks)
    print("P1/P5: four pi^2 bands, one alternative zeta(3) band,", shell_counts,
          "exact shell tests and a pi^2 enclosure")


def check_projection():
    projection = (0, 1, 2, 3, 4, 5, 6, 9)
    embedding = (0, 1, 2, 3, 4, 5, 6, 6, 6, 7)
    require(tuple(embedding[i] for i in projection) == tuple(range(8)), "split quotient")
    counts = [0] * 8
    h = (2, -3, 4, 5, -7, 11, 13, -17, 19, -23)
    for i, x in zip(embedding, h):
        counts[i] += x
    require(counts == [2, -3, 4, 5, -7, 11, 15, -23], counts)
    print("P2: split quotient and Fourier dependence")


def log_carrier(d, w, moments):
    # P(w^j)=values[j], P'(1)=0. Newton interpolation is followed by one correction.
    values = [Q(0)]
    for k in range(1, d + 1):
        values.append((-1) ** k * (moments[k - 1] -
                      sum((-1) ** j * comb(k, j) * values[j] for j in range(k))))
    coeffs = [Q(0)] * (d + 2)
    basis = [Q(1)]
    for j, value in enumerate(values):
        point = w ** j
        v = Q(value - sum(c * point ** k for k, c in enumerate(coeffs)),
              prod(point - w ** k for k in range(j)))
        for k, c in enumerate(basis):
            coeffs[k] += v * c
        basis = [a - point * b for a, b in zip([0] + basis, basis + [0])]
    correction = Q(-sum(j * c for j, c in enumerate(coeffs)),
                   prod(1 - w ** k for k in range(1, d + 1)))
    return [c + correction * r for c, r in zip(coeffs, basis)]


def check_gamma():
    d, w = 5, Q(129, 128)
    tests = 0
    for b, m in ((2, 7), (3, 5), (5, 3)):
        X = b ** m - 1
        moments = [m - 1 - m * b * int(k % b == 0) for k in range(1, d + 1)]
        row = log_carrier(d, w, moments)
        require(sum(j * c for j, c in enumerate(row)) == 0, (b, m))
        require(all(sum(c * (1 - w ** j) ** k for j, c in enumerate(row)) == v
                    for k, v in enumerate(moments, 1)), (b, m))
        for p in range(X // (d + 1) + 1, X + 1):
            if not prime(p) or p * p <= X or p == b or any(c.denominator % p == 0 for c in row):
                continue
            h = X // p
            native = m * sum(Q(1, k) for k in range(1, h // b + 1))
            native -= (m - 1) * sum(Q(1, k) for k in range(1, h + 1))
            require(residue(native + sum(Q(moments[k - 1], k) for k in range(1, h + 1)), p) == 0,
                    (p, h, b))
            tests += 1
    bessel = 0
    for n in (1, 2, 4, 8):
        K, H, A, B = 8 * n, Q(0), Q(0), 1
        for k in range(1, K + 1):
            H += Q(1, k)
            A = k * k * A + H * n ** (2 * k)
            B = k * k * B + n ** (2 * k)
        for p in range(2, K + 1):
            if prime(p) and p * p > K and B % p:
                h = K // p
                require(residue(p * Q(A, B) - sum(Q(1, j) for j in range(1, h + 1)), p) == 0,
                        (n, p, h))
                bessel += 1
    print("P3:", tests, "Vacca shell cancellations and", bessel, "Bessel unit-shell checks")


def pade_pair(n, x):
    prev_p, prev_q = 1, 1
    p, q = 2 + x, 2 - x
    for j in range(1, n):
        p, prev_p = 2 * (2 * j + 1) * p + x * x * prev_p, p
        q, prev_q = 2 * (2 * j + 1) * q + x * x * prev_q, q
    return p, q


def check_pade_and_cahen():
    cases = 0
    for x, b, n in product((-1, 1, 2), (2, 3, 7), (84, 168)):
        p, q = pade_pair(n, x)
        approximant = Q(p, q)
        q = approximant.denominator
        require(gcd(q, b) == 1, (x, b, n))
        scale = 1
        while 100 * scale * b <= n * q:
            scale *= b
        center, term = Q(1), Q(1)
        for k in range(1, 4 * n + 1):
            term *= Q(x, k)
            center += term
        radius = 2 * abs(term * Q(x, 4 * n + 1))
        digit_prefix = int(scale * approximant)
        require(int(scale * (center - radius)) == digit_prefix ==
                int(scale * (center + radius)), (x, b, n))
        cases += 1
    s, product_before = 2, 1
    terms = []
    for _ in range(8):
        terms.append(s)
        product_before *= s
        s = 1 + product_before
    packets = 0
    for size in range(1, len(terms) + 1):
        for digits in product((0, 1), repeat=size):
            selected = [s for s, used in zip(terms, digits) if used]
            value = sum(Q(1, s) for s in selected)
            require(Q(value).denominator == prod(selected), (digits, value))
            packets += 1
    print("P4:", cases, "radix-coprime Pade cuts with certified digit agreement and",
          packets, "positive Sylvester packets")


def check_fibonacci():
    F = [0, 1]
    for _ in range(800):
        F.append(F[-1] + F[-2])
    checks = 0
    for r in range(3, 84):
        for h in range(1, 7):
            require(F[h * r] % F[r] == 0, (h, r))
            require(F[h * r] // F[r] % F[r] == h * pow(F[r - 1], h - 1, F[r]) % F[r],
                    (h, r))
            checks += 1
    survival = 0
    for p in range(7, 130):
        if not prime(p):
            continue
        r = min(j for j in range(1, p + 2) if F[j] % p == 0)
        for h in range(1, 7):
            n = h * r
            a = sum(Q(1, F[j]) for j in range(1, n + 1))
            polar = residue(F[r] * a, p)
            model = sum(pow(F[r - 1], 1 - j, p) * pow(j, -1, p) for j in range(1, h + 1)) % p
            require(polar == model, (p, r, h))
            if model:
                require(order(a.denominator, p) == order(F[r], p), (p, r, h))
                survival += 1
    print("P5:", checks, "Fibonacci rank identities and", survival, "full-pole instances")


def check_quadratic_logs():
    for d, end, target in ((-1, Q(1), (0, 1)), (-3, Q(1, 3), (Q(1, 2), Q(1, 2))),
                           (2, Q(1, 2), (3, 2)), (3, Q(1, 3), (2, 1))):
        require((Q(1 + d * end * end, 1 - d * end * end),
                 Q(2 * end, 1 - d * end * end)) == target, d)
        t = Q(1, 64)
        w = Q(1 + d * t * t, 1 - d * t * t), Q(2 * t, 1 - d * t * t)
        require(multiply(w, (w[0], -w[1]), d) == (1, 0), d)
        row = [Q(1)]
        for j in range(1, 4):
            a, _ = quadratic_power(w, j, d)
            expanded = [Q(0)] * (len(row) + 2)
            for k, value in enumerate(row):
                expanded[k] += value
                expanded[k + 1] -= 2 * a * value
                expanded[k + 2] += value
            row = expanded
        weights = [Q(a - b, sum(row)) for a, b in zip(row + [0], [0] + row)]
        require(sum(weights) == 0 and sum(j * c for j, c in enumerate(weights)) == -1, d)
        for k in range(1, 4):
            moments = []
            for j, c in enumerate(weights):
                a, b = quadratic_power(w, j, d)
                u, v = quadratic_power((1 - a, -b), k, d)
                moments.append((c * u, c * v))
            require(tuple(sum(column) for column in zip(*moments)) == (0, 0), (d, k))
    print("P5: four quadratic log endpoints and 12 exact zero moments")


if __name__ == "__main__":
    audit_source()
    check_stoneham()
    check_shell_separation()
    check_reciprocal()
    check_signed_model()
    check_cube_depth()
    check_bbp()
    check_projection()
    check_gamma()
    check_pade_and_cahen()
    check_fibonacci()
    check_quadratic_logs()
