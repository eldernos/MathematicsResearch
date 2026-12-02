"""Exact finite replay for Phase 40 Wave I K, L and M."""

import ast
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition, context):
    if not condition:
        raise AssertionError(context)


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    imports = {
        "ast": set(), "fractions": {"Fraction"}, "functools": {"cache"},
        "itertools": {"combinations", "product"},
        "math": {"comb", "gcd", "isqrt", "lcm", "prod"}, "pathlib": {"Path"},
    }
    calls = {
        "AssertionError", "Q", "Path", "abs", "all", "any", "cache", "comb",
        "combinations", "dict", "divmod", "enumerate", "gcd", "int", "isinstance",
        "isqrt", "lcm", "len", "list", "max", "min", "pow", "print", "prod",
        "product", "range", "reversed", "set", "sorted", "sum", "tuple", "type", "zip",
    }
    methods = {
        "Path": {"read_text"}, "ast": {"parse", "walk"},
    }
    exact_methods = {"append", "bit_length", "extend", "get", "items", "pop", "startswith"}
    definitions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            require(type(node.value) in {int, bool, str, type(None)}, node)
        require(not isinstance(node, ast.Div), node)
        if isinstance(node, ast.Import):
            require(all(alias.name == "ast" and alias.asname is None for alias in node.names), node)
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in imports, node)
            require(all(alias.name in imports[node.module] and
                        alias.asname == ("Q" if alias.name == "Fraction" else None)
                        for alias in node.names), node)
        if isinstance(node, ast.Attribute):
            require(not node.attr.startswith("_"), node)
        if isinstance(node, ast.Call):
            target = node.func
            if isinstance(target, ast.Name):
                require(target.id in calls or target.id in definitions, node)
            else:
                require(isinstance(target, ast.Attribute), node)
                owner = target.value
                if isinstance(owner, ast.Name) and owner.id in methods:
                    require(target.attr in methods[owner.id], node)
                elif isinstance(owner, ast.Call):
                    require(isinstance(owner.func, ast.Name) and owner.func.id == "Path"
                            and target.attr == "read_text", node)
                else:
                    require(target.attr in exact_methods, node)
    print("AST: integer/rational arithmetic, approved imports and call sites")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def order_b(b, p):
    order, residue = 1, b % p
    while residue != 1:
        residue = residue * b % p
        order += 1
    return order


def valuation(n, p):
    require(n != 0, (n, p))
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def power_floor(n, p):
    expt, value = 0, 1
    while value * p <= n:
        expt, value = expt + 1, value * p
    return expt, value


def rational_mod(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def check_cyclotomic():
    cases = 0
    for b, primes in ((2, (3, 5, 7, 11)), (3, (2, 5, 7, 13))):
        for n in range(1, 151):
            denominators = []
            prefixes = []
            for p in primes:
                order = order_b(b, p)
                seeds = [(order * j, (-1) ** j * j) for j in range(1, 13) if j % p]
                scale, power = power_floor(n, p)
                prefix, mass = Q(0), 0
                for m, c in seeds:
                    _, seed_power = power_floor(m, p)
                    mass += c * seed_power * (p if n * seed_power < m * power else 1)
                    position, depth = m, 1
                    while position <= n:
                        prefix += Q((p - 1) * c * b ** (n - position), depth)
                        position, depth = position * p, depth * p
                require((power * prefix).denominator == 1, (b, p, n))
                require((power * prefix + b ** n * mass) % power == 0, (b, p, n))
                denominators.append(power // gcd(power, mass))
                prefixes.append(prefix)
            require(sum(prefixes).denominator == prod(denominators), (b, n))
            require(sum((i + 1) * x for i, x in enumerate(prefixes)).denominator ==
                    prod(d // gcd(i + 1, d) for i, d in enumerate(denominators)), (b, n))
            cases += 1
    thresholds = []
    for b, p in ((2, 3), (2, 5), (3, 2), (3, 7), (4, 3), (7, 2), (8, 7)):
        B = b ** order_b(b, p)
        r = sum(Q(1, B ** j) for j in range(2, p + 1)) * Q(B ** p, B ** p - 1)
        if p == 2:
            K = B * B + (B - 1) // 2
            x, y = Q(1, 2 * B), Q(1, 2 * B ** 3)
            require(K - 1 < (B * B - 1) * (1 + x) *
                    Q(1, 1 + (x + y) * Q(1, B * B + 1)), (b, p))
            require((B * B - 1) * (1 + x + y) < K, (b, p))
        else:
            K = B * (B - 1) + 1
            require((K - 1) * r < 1 < K * r, (b, p))
            require(K * r > 1 + Q(1, (p - 1) * B ** ((p - 1) ** 2)), (b, p))
            require(Q(K, B) > 1 + Q(1, (p - 1) * B ** (p - 1)), (b, p))
        thresholds.append((b, p, K))
    # Base two, primes 3, 5, 7, scale index two, seed gaps 4, 4, 3.
    holes = [(p, Q(m2 - m1, p ** 2)) for p, m1, m2 in
             ((3, 10, 14), (5, 28, 32), (7, 51, 54))]
    lower = max(hole * Q(1, p * (p - 1)) for p, hole in holes)
    upper = sum(hole * Q(p, p - 1) for p, hole in holes)
    require((lower, upper) == (Q(2, 27), Q(197, 210)), (lower, upper))
    print("K1/K2:", cases, "multi-prime cuts; alphabet thresholds", thresholds,
          "; explicit nonresonance envelope", lower, upper)


@cache
def dyadic_mass(d, t):
    if d == 0:
        return int(t >= 0)
    if t <= 0:
        return 0
    if t >= d:
        return (-1) ** d
    return sum(comb(d, m) * 2 ** (d - m) * dyadic_mass(d - m, 2 * (t - m))
               for m in range(int(t) + 1))


@cache
def dyadic_step(d, n, digit):
    return tuple((d - m, 2 * (n - m) + digit, comb(d, m) * 2 ** (d - m))
                 for m in range(n + 1))


def dyadic_partition(degree, precision):
    modulus = 2 ** precision
    stack = [({(degree, 1): 1}, 0, 0, 1)]
    leaves = []
    while stack:
        row, constant, left, width = stack.pop()
        value = (constant + sum(c * dyadic_mass(d, n) for (d, n), c in row.items())) % modulus
        loss = valuation(value, 2) if value else precision
        variation = min((valuation(c, 2) + d - n for (d, n), c in row.items()),
                        default=precision)
        if loss < variation or variation >= precision:
            require(loss < precision, (degree, left, width, loss))
            leaves.append((1 + Q(left, width), Q(1, width), loss))
            continue
        for digit in (0, 1):
            next_row, next_constant = {}, constant
            for (d, n), c in row.items():
                for e, m, weight in dyadic_step(d, n, digit):
                    if m >= e:
                        next_constant += c * weight * (-1) ** e
                    else:
                        target = (e, m)
                        next_row[target] = (next_row.get(target, 0) + c * weight) % modulus
            stack.append(({k: v for k, v in next_row.items() if v},
                          next_constant % modulus, 2 * left + digit, 2 * width))
    endpoint = Q(1)
    for start, length, _ in sorted(leaves):
        require(start == endpoint, (degree, start, endpoint))
        endpoint += length
    require(endpoint == 2, (degree, endpoint))
    high = max(v for _, _, v in leaves)
    return len(leaves), min(v for _, _, v in leaves), high, min(
        t for t, _, v in leaves if v == high)


def check_dyadic():
    expected = (
        (65, 404, (198, 333, 403, Q(131073, 131072))),
        (96, 651, (259, 550, 650, Q(2127, 2048))),
        (129, 917, (414, 783, 916, Q(524289, 524288))),
    )
    for degree, precision, witness in expected:
        result = dyadic_partition(degree, precision)
        require(result == witness, (degree, result, witness))
        print("K3 dyadic:", degree, "(leaves, min loss, max loss, first maximizer)", result)


@cache
def local_term(j, p, q, precision):
    modulus = p ** precision
    phi = (p - 1) * p ** (precision - 1)
    return pow(q, -j, modulus) * pow(2, -pow(q, j, phi), modulus) % modulus


@cache
def local_differences(p, q, stride, precision):
    modulus = p ** precision
    row = [sum(local_term(stride * z + i, p, q, precision)
               for i in range(1, stride + 1)) % modulus for z in range(precision - 1)]
    coefficients = []
    while row:
        coefficients.append(row[0])
        require(row[0] % p ** len(coefficients) == 0, (p, precision, row[0]))
        row = [(v - u) % modulus for u, v in zip(row, row[1:])]
    return tuple(coefficients)


def local_value(p, q, stride, a, d, z, precision):
    modulus = p ** precision
    index = a + stride * z
    coeffs = local_differences(p, q, stride, precision)
    initial = sum(c * comb(z, k) for k, c in enumerate(coeffs, 1))
    rest = sum(local_term(j, p, q, precision) for j in range(index - a + 1, index))
    return (initial + p * rest + p ** d * local_term(index, p, q, precision)) % modulus


def local_root(p, q, stride, a, d, depth):
    z = 0
    for precision in range(2, depth + 1):
        lifts = [z + digit * p ** (precision - 2) for digit in range(p)]
        roots = [t for t in lifts if local_value(p, q, stride, a, d, t, precision) == 0]
        require(len(roots) == 1, (p, a, d, precision, roots))
        z = roots[0]
    return a + stride * z


def check_mixed_product():
    eta, delta = Q(1, 10 ** 30), Q(1, 10 ** 31)
    A = power_floor(eta.denominator, 5)[0] + 1
    D = power_floor(eta.denominator, 3)[0] + 1
    R_K = power_floor(delta.denominator, 3)[0] + 2
    R_L = power_floor(delta.denominator, 5)[0] + 2
    h, k = 18, 15
    mod3, mod5 = 2 * 3 ** (h - 1), 4 * 5 ** (k - 1)
    require(mod3 > 2 * R_L and mod5 > 2 * R_K, (mod3, mod5))
    roots = [(local_root(3, 5, 2, a, d, h), local_root(5, 3, 4, d, a, k))
             for a in range(1, A + 1) for d in range(1, D + 1)]
    require(roots[0][0] % 54 == 27 and roots[0][1] % 500 == 349, roots[0])
    close3, collisions = 0, 0
    for (a, b), (c, d) in combinations(roots, 2):
        gap3 = (a - c) % mod3
        if min(gap3, mod3 - gap3) <= R_L:
            close3 += 1
            gap5 = (b - d) % mod5
            collisions += min(gap5, mod5 - gap5) <= R_K
    require(collisions == 0, (close3, collisions))
    error = Q(11, 4) * eta + delta
    require((A, D, R_K, R_L, len(roots), close3, error) ==
            (43, 63, 66, 46, 2709, 46437, Q(285, 10 ** 32)), error)
    print("K3 mixed product:", (A, D, R_K, R_L, h, k), len(roots), comb(len(roots), 2),
          close3, collisions, "slack", error)


def check_windows():
    # Finite packing illustration for radix 2. The general radix bound is in L1.
    tests = 0
    for digits in product(range(2), repeat=10):
        for m in range(2, 7):
            count = sum(d == 0 for d in digits[:m])
            shifted = sum(d == 0 for d in digits[2:m + 2])
            if digits[:2] == (0, 0) and digits[m:m + 2] == (1, 1):
                require(count - shifted == 2, (digits, m))
                tests += 1
    for H in (256, 1024, 4096):
        length = (H.bit_length() - 1) // 8
        for m in range(length, H // 2 + 1):
            used = set()
            for i in range(H // 4, H // 2 - length + 1):
                pair = set(range(i, i + length)) | set(range(i + m, i + m + length))
                if not pair & used:
                    used |= pair
            require(8 * length * (len(used) // (2 * length)) >= H // 4 - length + 1, (H, m))
    print("L1:", tests, "exact opposite-run sliding identities; dyadic packing at 3 horizons")


def check_reciprocal():
    for k in range(4, 8):
        t, B = 3 ** k, 2 ** (3 ** k)
        a = sum(Q(1, 3 ** j * 2 ** (3 ** j)) for j in range(1, k + 1))
        U = (a * t * B).numerator
        J = Q(t * B ** 4, U) - Q(t * B ** 2, 3 * U ** 2)
        Z = J + Q(t, 9 * U ** 3)
        require(B ** 3 * (Z - J) == Q(1, 9 * t * t * a ** 3), k)
        V = 3 * B * B * U
        require(Z - Q(3 * t * B ** 6, V + 1) == Q(t, 9 * (V + 1) * U ** 3), k)
        j = 0
        phase = B ** 3 * (Z - J)
        while phase < Q(1, 4):
            phase *= 2
            j += 1
        require(phase < Q(1, 2) and (phase >= Q(1, 3) or
                                    Q(1, 2) <= 2 * phase <= Q(2, 3)), (k, j))
    print("L2: four exact reciprocal packets and the two-step cubic phase bracket")


def check_cubes_and_characters():
    require({(x ** 3 + y ** 3 + z ** 3) % 9 for x, y, z in product(range(9), repeat=3)}
            == {0, 1, 2, 3, 6, 7, 8}, 9)
    tests = 0
    for p in range(5, 102):
        if not prime(p):
            continue
        cubes = [pow(x, 3, p) for x in range(p)]
        pair = [0] * p
        for x, y in product(cubes, repeat=2):
            pair[(x + y) % p] += 1
        for m in range(1, p):
            count = sum(pair[(m - z) % p] for z in cubes)
            diff = abs(count - p * p)
            if p % 3 == 2:
                require(diff == 0, (p, m, diff))
            require(diff <= 8 * p, (p, m, diff))
            tests += 1
    # xi = exp(i*pi/3), represented by a + b*xi with xi^2 = xi-1.
    roots = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    for j, a in product((1, 3, 5), range(3)):
        pair = zip(roots[(j + 2 * a) % 6], roots[(-j - 2 * a) % 6])
        require(tuple(x + y for x, y in pair) in ((1, 0), (-2, 0)), (j, a))
    print("L3/L4:", tests, "nonzero cubic residue counts; all nine odd-phase prime pairs")


def gaussian_mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def gaussian_pow(z, k):
    result = (1, 0)
    for _ in range(k):
        result = gaussian_mul(result, z)
    return result


def real_root_poly(roots):
    coeffs = [(1, 0)]
    for root in sorted(set(roots)):
        updated = [(0, 0)] * (len(coeffs) + 1)
        for i, c in enumerate(coeffs):
            a, b = gaussian_mul(root, c)
            x, y = updated[i]
            updated[i] = x - a, y - b
            x, y = updated[i + 1]
            updated[i + 1] = x + c[0], y + c[1]
        coeffs = updated
    require(all(b == 0 for _, b in coeffs), coeffs)
    return [a for a, _ in coeffs]


def log_atoms(w, d, constant, target):
    roots = [gaussian_pow(w, k) for k in range(1, d + 1)]
    R = real_root_poly(roots + [(a, -b) for a, b in roots])
    r0, r1 = sum(R), sum(i * c for i, c in enumerate(R))
    u = constant * Q(1, r0)
    v = (target - u * r1) * Q(1, r0)
    weights = [(u - v) * a + v * b for a, b in zip(R + [0], [0] + R)]
    require(sum(weights) == constant and sum(j * c for j, c in enumerate(weights)) == target,
            (w, constant, target))
    return [(c, (1 - a, -b)) for k, (c, (a, b)) in
            enumerate(zip(weights, (gaussian_pow(w, j) for j in range(len(weights)))))
            if k and c]


def log_moment(atoms, k):
    terms = [gaussian_pow(z, k) for _, z in atoms]
    return (sum(c * z[0] for (c, _), z in zip(atoms, terms)),
            sum(c * z[1] for (c, _), z in zip(atoms, terms)))


def rank(rows):
    rows = [list(row) for row in rows]
    pivots = 0
    for j in range(len(rows[0])):
        index = next_pivot(rows, pivots, j)
        if index == len(rows):
            continue
        rows[index], rows[pivots] = rows[pivots], rows[index]
        for i in range(pivots + 1, len(rows)):
            factor = Q(rows[i][j], rows[pivots][j])
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[pivots])]
        pivots += 1
    return pivots


def next_pivot(rows, start, column):
    for index in range(start, len(rows)):
        if rows[index][column]:
            return index
    return len(rows)


def lift24(row, clock):
    return tuple(x * Q(1, clock ** k) for k in range(24 // len(row)) for x in row)


def dyadic_polylog(d):
    return tuple(Q((2 * d) ** 2, 2 ** (j // 2)) if j % (2 * d) == 0 else Q(0)
                 for j in range(1, 25))


def quadratic_rows():
    A = lift24((16, -16, -8, -16, -4, -4, 2, 0), 16)
    B = tuple(sum(w * x for w, x in zip((36, -36, -12, 6), v)) for v in
              zip(*(dyadic_polylog(d) for d in (1, 2, 3, 6))))
    C_prime = []
    for j in range(1, 25):
        value = -Q(144, 5) * gaussian_pow((Q(-1, 2), Q(1, 2)), j)[0]
        if j % 2 == 0:
            value += 4 * Q(144, 5) * gaussian_pow((0, Q(1, 2)), j // 2)[0]
        if j % 3 == 0:
            value -= 9 * Q(48, 5) * gaussian_pow((Q(1, 4), Q(1, 4)), j // 3)[0]
        C_prime.append(value)
    E_prime = tuple(10 * c - 9 * a for a, c in zip(A, C_prime))
    F_prime = tuple(2 * b - e for b, e in zip(B, E_prime))
    return A, B, tuple(C_prime), E_prime, F_prime


def bbp_interval(row, order):
    blocks = 8
    partial = sum(Q(a, 4096 ** n * (24 * n + j) ** order)
                  for n in range(blocks) for j, a in enumerate(row, 1))
    radius = sum(abs(a) for a in row) * Q(1, 4095 * 4096 ** (blocks - 1))
    return partial - radius, partial + radius


def log_interval(z):
    # log((1+z)/(1-z)); all omitted terms are positive.
    terms = 48
    partial = 2 * sum(Q(z ** (2 * k + 1), 2 * k + 1) for k in range(terms))
    tail = Q(2 * z ** (2 * terms + 1), (2 * terms + 1) * (1 - z * z))
    return partial, partial + tail


def atan_interval(z):
    partial = sum(Q((-1) ** k * z ** (2 * k + 1), 2 * k + 1) for k in range(48))
    return partial, partial + Q(z ** 97, 97)


def check_bbp_values(first_order, quadratics, cubic):
    atan5_lo, atan5_hi = atan_interval(Q(1, 5))
    atan239_lo, atan239_hi = atan_interval(Q(1, 239))
    pi_lo, pi_hi = 16 * atan5_lo - 4 * atan239_hi, 16 * atan5_hi - 4 * atan239_lo
    log32_lo, log32_hi = log_interval(Q(1, 5))
    log54_lo, log54_hi = log_interval(Q(1, 9))
    li2_lo = sum(Q(1, 2 ** j * j ** 2) for j in range(1, 81))
    # Euler transform of eta(3), with differences in [0, 1]:
    # the integral for 1/(j+1)^3 turns each difference into
    # the integral of (1-t)^k * log(t)^2 / 2 on [0, 1].
    terms = 80
    eta = sum(Q((-1) ** j * comb(k, j), 2 ** (k + 1) * (j + 1) ** 3)
              for k in range(terms) for j in range(k + 1))
    zeta_scaled = 896 * eta  # 672 zeta(3) = 896 eta(3)
    references = (log_interval(Q(1, 3)), (-log32_hi, -log32_lo),
                  (-log54_hi * Q(1, 2), -log54_lo * Q(1, 2)),
                  atan_interval(Q(1, 2)), (pi_lo, pi_hi),
                  (li2_lo, li2_lo + Q(1, 2 ** 80)),
                  *((pi_lo ** 2, pi_hi ** 2),) * 5,
                  (zeta_scaled, zeta_scaled + Q(896, 2 ** terms)))
    rows = ([(lift24(row, 16), 1) for row in first_order]
            + [(row, 2) for row in (dyadic_polylog(1), *quadratics)]
            + [(cubic, 3)])
    labels = ("ln 2", "-ln(3/2)", "-ln(5/4)/2", "atan(1/2)", "pi", "Li2(1/2)",
              "A", "B", "C'", "E'", "F'", "672 zeta(3)")
    require(len(rows) == len(references) == len(labels) == 12, "value check coverage")
    for (row, order), (ref_lo, ref_hi), label in zip(rows, references, labels):
        lo, hi = bbp_interval(row, order)
        require(max(lo, ref_lo) <= min(hi, ref_hi), label)
        require(max(hi, ref_hi) - min(lo, ref_lo) < Q(1, 2 ** 60), label)
    print("M1/M2: 12 real-value enclosure checks, including five pi^2 rows; union widths < 2^-60")


def shell_coefficient(row, s, r, sign, h):
    return sum(row[(j * r - 1) % 24] * Q(sign ** j, j ** s) *
               Q(2) ** ((j * (r - 1) - (j * r - 1) // 24 * 24) // 2)
               for j in range(1, h + 1))


def check_bbp():
    A, B, C_prime, E_prime, F_prime = quadratic_rows()
    require(rank((dyadic_polylog(1), A, B, C_prime)) == 4, (A, B, C_prime))
    residues = [r for r in range(1, 24) if gcd(r, 24) == 1]
    for r, sign in product(residues, (-1, 1)):
        require(all(shell_coefficient(F_prime, 2, r, sign, h) == 0 for h in (1, 2)), (r, sign))
        require(shell_coefficient(F_prime, 2, r, sign, 3) != 0, (r, sign))
    cubic = (2048, -11264, -1024, 11776, -512, 4096, 256, 3456, 128, -704, -64,
             -128, -32, -176, 16, 216, 8, 64, -4, 46, -2, -11, 1, 0)
    first_order = [tuple(a for v in row for a in (0, v)) for row in
                   ((1, Q(1, 2), Q(1, 4), Q(1, 8)), (-1, Q(1, 2), Q(-1, 4), Q(1, 8)),
                    (0, Q(-1, 2), 0, Q(1, 8)), (1, 0, Q(-1, 4), 0))]
    first_order.append((4, 0, 0, -2, -1, -1, 0, 0))
    zero = (0,) * 24
    mixed = [lift24(row, 16) + zero + zero for row in first_order]
    mixed.extend(zero + row + zero for row in (dyadic_polylog(1), A, B, C_prime))
    mixed.append(zero + zero + cubic)
    require(rank(mixed) == 10, "mixed-order rank")
    check_bbp_values(first_order, (A, B, C_prime, E_prime, F_prime), cubic)
    checks = 0
    for p in range(7, 80):
        if not prime(p):
            continue
        r = p % 24
        sign = 1 if p % 8 in (1, 7) else -1
        for row, s in ((A, 2), (B, 2), (C_prime, 2), (E_prime, 2), (F_prime, 2), (cubic, 3)):
            for h in range(1, 6):
                if any(Q(v).denominator % p == 0 for v in row):
                    continue
                actual = sum(Q(row[(j * p - 1) % 24], j ** s) *
                             Q(1, 4096 ** ((j * p - 1) // 24)) for j in range(1, h + 1))
                predicted = shell_coefficient(row, s, r, sign, h)
                require(rational_mod(actual, p) == rational_mod(predicted, p), (row, p, h))
                checks += 1
    require(checks == 570, checks)
    print("M1/M2: 3-dimensional pi^2 row span, order-two rank 4, mixed-order rank 10;",
          checks, "native shell congruences")


def check_logs_and_gamma():
    atoms = log_atoms((Q(1), Q(1, 16)), 2, 0, -1)
    require(len(atoms) == 5 and all(a * a + b * b < Q(1, 4) for _, (a, b) in atoms), atoms)
    require([log_moment(atoms, k) for k in range(1, 3)] == [(0, 0)] * 2, atoms)
    third = (Q(-2869071689997, 4402341478400), Q(124635563184639, 70437463654400))
    require(log_moment(atoms, 3) == third, third)
    gaussian_tests = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        if any(Q(t).denominator % p == 0 for c, z in atoms for t in (c, *z)):
            continue
        for h in range(1, 4):
            terms = [log_moment(atoms, j * p) for j in range(1, h + 1)]
            contents = tuple(sum(Q(z, j) for j, z in enumerate(column, 1))
                             for column in zip(*terms))
            target = (0, 0) if h < 3 else (third[0] * Q(1, 3),
                                            third[1] * Q(1 if p % 4 == 1 else -1, 3))
            require(all(rational_mod(Q(u - v), p) == 0 for u, v in zip(contents, target)), (p, h))
            gaussian_tests += 1
    real_atoms = log_atoms((Q(17, 16), 0), 3, 1, 0)
    require([log_moment(real_atoms, k) for k in range(1, 4)] == [(1, 0)] * 3, real_atoms)
    tests = 0
    for N in (19, 31, 48, 64):
        residual = sum(Q(1 - log_moment(real_atoms, k)[0], k) for k in range(1, N + 1))
        support = lcm(*(c.denominator * z[0].denominator for c, z in real_atoms))
        for p in range(N // 4 + 1, N + 1):
            if prime(p) and p * p > N and support % p and p > 3:
                require(residual.denominator % p, (N, p))
                tests += 1
    bessel_tests = 0
    for n in (1, 2, 4, 8):
        K = 8 * n
        H, A, B = Q(0), Q(0), 1
        for k in range(1, K + 1):
            H += Q(1, k)
            A = k * k * A + H * n ** (2 * k)
            B = k * k * B + n ** (2 * k)
        L = sum(Q(log_moment(real_atoms, k)[0], k) for k in range(1, K + 1))
        for p in range(K // 2 + 1, K + 1):
            if prime(p) and B % p and support % p:
                require((A * Q(1, B)).denominator % p == 0 and
                        (A * Q(1, B) - L).denominator % p, (n, p))
                bessel_tests += 1
    print("M3/M4: five Gaussian arguments, two complex moments;", gaussian_tests,
          "Gaussian,", tests,
          "harmonic and", bessel_tests, "Bessel shell cancellations")


def pade_pair(n, x):
    prev_p, prev_q = 1, 1
    p, q = 2 + x, 2 - x
    for j in range(1, n):
        p, prev_p = 2 * (2 * j + 1) * p + x * x * prev_p, p
        q, prev_q = 2 * (2 * j + 1) * q + x * x * prev_q, q
    return (p, q) if n else (1, 1)


def check_exponential_and_cahen():
    tests = 0
    for x, mod in product((-1, 1, 2), (3, 5, 7, 9, 11, 13)):
        for n in (mod, 2 * mod, 3 * mod):
            p, q = pade_pair(n, x)
            require(p % mod == pow(x, n, mod) and q % mod == pow(-x, n, mod), (x, mod, n))
            tests += 1
    for a in range(1, 6):
        n = 3 * 2 ** a
        p, q = pade_pair(n, 2)
        require((p // 2 ** n) % 2 ** a == (q // 2 ** n) % 2 ** a == 1, (n, a))
    s = [2]
    for k in range(1, 9):
        s.append(s[-1] * (s[-1] - 1) + 1)
        d = prod(s[j] for j in range(k - 1, -1, -2))
        require(d % 6 == (2 if k % 2 else 3), (k, d))
    print("M5:", tests, "odd-modulus Pade residues, five lifted dyadic rows and eight Cahen rows")


if __name__ == "__main__":
    audit_source()
    check_cyclotomic()
    check_dyadic()
    check_mixed_product()
    check_windows()
    check_reciprocal()
    check_cubes_and_characters()
    check_bbp()
    check_logs_and_gamma()
    check_exponential_and_cahen()
