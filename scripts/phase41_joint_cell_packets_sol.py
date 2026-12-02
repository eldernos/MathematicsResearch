"""Exact finite replay for Phase 41 Wave I Tracks I and J."""

import ast
from collections import Counter
from fractions import Fraction as Q
from math import isqrt, lcm
from pathlib import Path


CHECKS = 0


def require(condition, context):
    if not condition:
        raise AssertionError(context)


def check(condition, context):
    global CHECKS
    require(condition, context)
    CHECKS += 1


def power(base, exponent):
    require(type(base) is int and type(exponent) is int and exponent >= 0,
            (base, exponent))
    return pow(base, exponent)


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    imports = {
        "collections": {"Counter"}, "fractions": {"Fraction"},
        "math": {"isqrt", "lcm"}, "pathlib": {"Path"},
    }
    calls = {
        "AssertionError", "Counter", "Path", "Q", "abs", "all", "any", "dict",
        "divmod", "enumerate", "isinstance", "isqrt", "lcm", "len", "list", "max", "min",
        "print", "range", "reversed", "set", "sorted", "sum", "tuple", "type", "zip",
    }
    methods = {"append", "bit_length", "extend", "get", "items", "keys", "setdefault",
               "startswith", "update", "values"}
    definitions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    checked_power = definitions["power"].body[-1].value
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            require(type(node.value) in {int, bool, str, type(None)}, node.lineno)
        require(not isinstance(node, (ast.Div, ast.Pow)), node)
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
                if target.id == "pow":
                    require(node is checked_power or len(node.args) == 3, node)
                else:
                    require(target.id in calls or target.id in definitions, node)
            else:
                require(isinstance(target, ast.Attribute), node)
                owner = target.value
                if isinstance(owner, ast.Name) and owner.id == "ast":
                    require(target.attr in {"parse", "walk"}, node)
                elif (isinstance(owner, ast.Call) and isinstance(owner.func, ast.Name)
                      and owner.func.id == "Path"):
                    require(target.attr == "read_text", node.lineno)
                else:
                    require(target.attr in methods, node.lineno)
    print("AST PASS | approved imports and calls, no float or complex literals or inexact operators")


def floor(q):
    return q.numerator // q.denominator


def residue(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def strip_prime(n, p):
    while n % p == 0:
        n //= p
    return n


def valuation(q, p):
    require(q != 0, ("valuation of zero", p))
    numerator, denominator = q.numerator, q.denominator
    order = 0
    while numerator % p == 0:
        order += 1
        numerator //= p
    while denominator % p == 0:
        order -= 1
        denominator //= p
    return order


def last_site(m, p, cut):
    require(m <= cut, (m, cut))
    while m * p <= cut:
        m *= p
    return m


def prefix(b, p, terms, cut, scaled):
    """Terms are triples of coefficient, seed and inverse-power order."""
    total = Q(0)
    for coefficient, m, order in terms:
        n = m
        while n <= cut:
            if scaled:
                total += Q(coefficient * power(b, cut - n), power(n, order))
            else:
                total += Q(coefficient, power(n, order) * power(b, n))
            n *= p
    return total


def packet(b, p, terms, u, k):
    scale = power(p, k)
    return sum(Q(coefficient * power(b, (u - c) * scale), power(c * scale, order))
               for coefficient, m, order in terms if coefficient
               for c in (last_site(m, p, u),))


def scalar_reconciliation():
    cases = [
        (((1, 1, 1), (2, 2, 1)), (2,), (Q(1, 2), Q(3, 4)), (1, 1)),
        (((3, 1, 1), (2, 2, 1)), (3, 4, 5), (Q(1, 4), Q(1, 2)), (3, 1)),
        (((1, 20, 1), (1, 28, 1), (1, 35, 1)), tuple(range(84, 105)),
         (Q(7, 10), Q(7, 8)), (7, 5, 4)),
    ]
    for terms, resonant, dimensions, weights in cases:
        start = max(m for _, m, _ in terms)
        check(len({strip_prime(m, 3) for _, m, _ in terms}) == len(terms),
              ("distinct chains", terms))
        ratios = [Q(a, m) for a, m, _ in terms]
        clearing = lcm(*(q.denominator for q in ratios))
        check(tuple(clearing * q for q in ratios) == weights, ("GF-177 normalization", terms))
        actual = []
        for u in range(start, 3 * start):
            pole = sum(Q(a * power(-1, m), last_site(m, 3, u)) for a, m, _ in terms)
            if pole == 0:
                actual.append(u)
        check(tuple(actual) == resonant, ("resonant cells", terms, actual))
        masses = [Q(Q(len(resonant), 2) + sum(u < t for u in resonant), t)
                  for t in range(start, 3 * start + 1)]
        check((1 - max(masses), 1 - min(masses)) == dimensions, ("scalar dimensions", terms))
    print("Scalar reconciliation PASS | 78 cells, pairs (1/2,3/4), (1/4,1/2), (7/10,7/8)")


def grid_counts(a, width):
    counts = Counter()
    for j in range(6 * width):
        odd = 2 * j + 1
        counts[(-odd % (6 * width)) // 6, (a * odd % (12 * width)) // 12] += 1
    return counts


def interval_word_law(a, width):
    nodes = sorted({Q(j, 2 * width) for j in range(2 * width + 1)}
                   | {Q(j, a * width) for j in range(a * width + 1)})
    law = Counter()
    for lo, hi in zip(nodes, nodes[1:]):
        middle = Q(lo + hi, 2)
        word = (floor((-2 * middle % 1) * width), floor((a * middle % 1) * width))
        law[word] += hi - lo
    return law


def binary_pair():
    for k in range(6):
        scale = power(3, k)
        for a, u, width in ((1, 2, 1), (3, 3, 3)):
            terms = ((a, 1, 1), (2, 2, 1))
            start = u * scale
            left = prefix(2, 3, terms, start, True)
            check(left.denominator == 1, ("binary cell relation", a, k))
            for n in range(start, start + width * scale):
                check(prefix(2, 3, terms, n, True) == left * power(2, n - start),
                      ("exact cell", a, n))
            if k:
                check(packet(2, 3, terms, u, k) == Q(power(2, scale) + 1, scale),
                      ("binary reset", a, k))
    for length in range(1, 9):
        width = power(2, length)
        tables = []
        for a in (1, 3):
            counts = grid_counts(a, width)
            law = {word: Q(v, 6 * width) for word, v in counts.items()}
            check(law == interval_word_law(a, width), ("exact word law", a, length))
            xs, ys = Counter(), Counter()
            rows = {}
            for (x, y), count in counts.items():
                xs[x] += count
                ys[y] += count
                rows.setdefault(x, []).append(count)
            for j in range(width):
                check(xs[j] == ys[j] == 6, ("uniform marginals", a, length, j))
                if length >= 2:
                    expected = [3, 3] if a == 1 else [1, 1, 2, 2]
                    check(sorted(rows[j]) == expected, ("conditional bins", a, length, j))
            tables.append(law)
        if length == 1:
            check(all(len(law) == 4 and set(law.values()) == {Q(1, 4)} for law in tables),
                  "one-bit independence")
        if length == 2:
            check(tables[0].get((0, 0), 0) == 0 and tables[1][0, 0] == Q(1, 24),
                  "two-word dependence")
        check(len(tables[0].keys() & tables[1].keys()) <= 12, ("intersection grid cells", length))
    print("Binary joint law PASS | both exact prefix relations, word and conditional tables through L=8")


def binary_discrepancy():
    witness_masses = [
        sum(mass for (x, y), mass in interval_word_law(a, 4).items() if x < 2 and y == 3)
        for a in (1, 3)
    ]
    for w in (Q(0), Q(1, 4), Q(1, 3), Q(1, 2), Q(1)):
        bound = Q(1 + 2 * w, 24)
        actual = w * witness_masses[0] + (1 - w) * witness_masses[1] - Q(1, 8)
        check(actual == bound, ("attaining discrepancy rectangle", w))
        for i in range(73):
            x = Q(i, 144)
            r = (3 * x) % 1
            for length in (x, r):
                envelope = (w * (min(x, length) - x * length)
                            + Q(1 - w, 3) * (min(r, length) - r * length))
                check(envelope <= 2 * bound, ("box discrepancy envelope", w, x, length))
    print("Binary discrepancy PASS | extremizing rectangle and exact sampled box bounds")


def rational_rank(rows):
    matrix = [list(row) for row in rows]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = [i for i in range(rank, len(matrix)) if matrix[i][column]]
        if not pivot:
            continue
        row = pivot[0]
        matrix[rank], matrix[row] = matrix[row], matrix[rank]
        lead = matrix[rank][column]
        for i in range(rank + 1, len(matrix)):
            ratio = Q(matrix[i][column], lead)
            matrix[i] = [a - ratio * b for a, b in zip(matrix[i], matrix[rank])]
        rank += 1
    return rank


def mixed_rank_and_resets():
    tested = 0
    for p, d, degree, orders in ((2, 1, 1, (1, 2, 3)), (3, 2, 1, (1, 2, 3)),
                                  (5, 4, 2, (1, 2, 3))):
        coordinates = [(j, s, m) for j in range(degree) for s in orders
                       for m in [m for m in range(1, 100) if m % d == j and m % p][:s]]
        start = max(m for _, _, m in coordinates)
        for u in range(start, p * start):
            rows = [[Q(1, power(last_site(m, p, u), a)) if (j, s) == (j0, s0) else Q(0)
                     for j, s, m in coordinates]
                    for j0 in range(degree) for s0 in orders for a in range(1, s0 + 1)]
            check(rational_rank(rows) == degree * sum(orders), ("full moment rank", p, u))
            tested += 1

    for b, p, u, order, terms, log_valuation in (
        (2, 3, 4, 2, ((1, 2, 2), (-4, 4, 2)), 1),
        (3, 2, 3, 2, ((4, 1, 2), (-9, 3, 2)), 2),
    ):
        check(sum(Q(a, power(last_site(m, p, u), order)) for a, m, _ in terms) == 0,
              ("top moment vanishes", b, p))
        check(valuation(sum(Q(a, last_site(m, p, u)) for a, m, _ in terms), p) == 0,
              ("lower moment survives", b, p))
        for k in range(3, 7):
            check(valuation(prefix(b, p, terms, u * power(p, k), True), p) == log_valuation - k,
                  ("lower prefix pole", b, p, k))
            check(valuation(packet(b, p, terms, u, k), p) == log_valuation - k,
                  ("lower packet pole", b, p, k))

    terms = ((3, 2, 1), (-2, 4, 1), (72, 2, 2), (-16, 4, 2), (-64, 8, 2))
    for s in (1, 2):
        for a in range(1, s + 1):
            check(sum(Q(c, power(last_site(m, 3, 8), a)) for c, m, order in terms if order == s) == 0,
                  ("mixed reset moment", s, a))
    for k in range(1, 7):
        value = packet(2, 3, terms, 8, k)
        end, prev = 8 * power(3, k), 8 * power(3, k - 1)
        check(value == prefix(2, 3, terms, end, True)
              - power(2, end - prev) * prefix(2, 3, terms, prev, True), ("natural packet", k))
        check((2 * value).denominator == 1, ("bounded mixed denominator", k))
    print(f"Mixed orders PASS | {tested} full-rank cells, lower poles at 2 and 3, signed mixed resets")


def quotient_residues():
    terms = ((1, 1, 1), (2, 2, 1))
    for k in range(7):
        start = 2 * power(3, k)
        rational = prefix(2, 3, terms, start, False)
        check(residue(rational, 9) == 3 * (k + 1) % 9, ("affine depth residue", k))
        for j in range(6):
            n = start + j
            actual = (power(2, n) * (Q(rational, 9) + Q(1, 7))) % 1
            expected = (Q((k + 1) * pow(2, n, 3), 3) + Q(pow(2, n, 7), 7)) % 1
            if n >= 2:
                check(actual == expected, ("CRT quotient phase", k, j))
    check({pow(2, j, 7) for j in range(3)} == {1, 2, 4}, "finite quotient cycle")
    print("Quotient residues PASS | p-divisible affine scale and CRT with the 1/7 cycle")


def events(p, terms, limit):
    result = {}
    for coefficient, m, order in terms:
        n = m
        while n <= limit:
            result[n] = result.get(n, Q(0)) + Q(coefficient, power(n, order))
            n *= p
    return result


def mantissa(n, p):
    scale = 1
    while scale * p <= n:
        scale *= p
    return Q(n, scale)


def multi_prime():
    limit = 1400
    shapes = ((3, 10, 14), (5, 28, 32))
    streams = [events(p, (((p - 1) * m1, m1, 1), (-(p - 1) * m2, m2, 1)), limit)
               for p, m1, m2 in shapes]
    running = [Q(0), Q(0)]
    reset_count = 0
    for n in range(1, limit + 1):
        active = []
        for i, (p, m1, m2) in enumerate(shapes):
            running[i] = 2 * running[i] + streams[i].get(n, Q(0))
            if n >= 32:
                t = mantissa(n, p)
                growing = Q(m1, p * p) <= t < Q(m2, p * p)
                active.append(growing)
                check((running[i].denominator > 1) == growing, ("denominator hole", p, n))
        if n >= 32:
            joined = running[0] + running[1]
            for (p, _, _), growing in zip(shapes, active):
                check((joined.denominator % p == 0) == growing, ("prime intersection", p, n))
            if not any(active):
                reset_count += 1
    check(reset_count > 0 and any(running), "nontrivial simultaneous resets")
    check(Q(3, 7) + Q(5, 32) == Q(131, 224), "union envelope")
    print(f"Two-prime resets PASS | through n={limit}, {reset_count} simultaneous reset cuts from n=32")


def sparse_moments():
    terms = [(m % 7 - 3, m, s) for m in (2, 4, 7, 10, 13, 17, 37, 50, 100, 211)
             for s in (1, 2)]
    tested = 0
    for k in range(1, 6):
        scale = power(3, k)
        modulus = scale * scale
        log_unit = sum(residue(Q(-power(3, j), j), modulus) for j in range(1, 4 * k + 1))
        for n in range(scale, 3 * scale, max(1, scale // 14)):
            actual = sum(prefix(2, 3, ((c * power(m, s), m, s),), n, False)
                         for c, m, s in terms)
            expected = 0
            for a in (1, 2):
                moment = 0
                for coefficient, m, s in terms:
                    if s < a:
                        continue
                    depth = 0
                    seed_scale = 1
                    while seed_scale * 3 <= m:
                        seed_scale *= 3
                        depth += 1
                    indicator = n * seed_scale < m * scale
                    moment += (coefficient * power(-1, m) * power(m, s - a)
                               * power(3, a * (depth + indicator)) * power(-log_unit, s - a))
                expected += (moment * power(3, (2 - a) * k)
                             * pow(1 - power(3, a), -1, modulus))
            check(residue(modulus * actual, modulus) == expected % modulus,
                  ("sparse mixed pole formula", k, n))
            tested += 1
    print(f"Sparse mixed moments PASS | {tested} exact modular comparisons, five scales")


def sparse_side_labels():
    event_weights = ((12, Q(1, 3)), (13, Q(-2, 3)), (81, Q(-1, 3)),
                     (82, Q(1, 5)), (162, Q(3, 5)), (168, Q(-1, 9)))
    for cut in range(170):
        future = [(n, Q(weight, power(2, n))) for n, weight in event_weights if n > cut]
        total = sum(weight for _, weight in future)
        side = 0
        cluster = Q(0)
        for i, (n, weight) in enumerate(future):
            cluster += weight
            last = i + 1 == len(future)
            gap_threshold = 4 * (2 * n - 1).bit_length() + 4
            if last or future[i + 1][0] - n > gap_threshold:
                if cluster:
                    side = 1 if cluster > 0 else -1
                    break
        expected = (total > 0) - (total < 0)
        check(side == expected, ("first nonzero cluster side", cut))
    print("Signed sparse seam labels PASS | 170 cuts including a cancelled first cluster")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def moebius(n):
    sign = 1
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign = -sign
    return -sign if n > 1 else sign


def digit_sum(n, b):
    total = 0
    while n:
        n, digit = divmod(n, b)
        total += digit
    return total


def lambert_rows():
    limit = 160
    for target in ({n for n in range(1, limit + 1) if prime(n)},
                   {j * j * j + j + 1 for j in range(1, 7)}):
        coefficients = [sum(moebius(d // j) for j in target if d % j == 0)
                        for d in range(1, limit + 1)]
        for m in range(1, limit + 1):
            check(sum(coefficients[d - 1] for d in range(1, m + 1) if m % d == 0)
                  == (m in target), ("Lambert inversion", m))
    for b in (2, 3, 5):
        for n in range(5, 121, 5):
            for parity in (0, 1):
                rows = [(j * j + j + 1, 1 + j % 3, j * j + 2) for j in range(1, 12)
                        if j % 2 == parity]
                total = Q(0)
                low = 0
                budget = 0
                for d, k0, weight in rows:
                    total += Q(weight, power(b, d * (k0 - 1)) * (power(b, d) - 1))
                    for k in range(k0, n // d + 1):
                        low += weight * power(b, n - k * d)
                        budget += digit_sum(weight, b)
                high = floor(total * power(b, n))
                carry = high - low
                check(0 <= carry <= sum(weight for _, _, weight in rows),
                      ("Lambert carry", b, n, parity))
                check(digit_sum(high, b) <= budget + digit_sum(carry, b),
                      ("Lambert digit-sum budget", b, n, parity))
    print("Sparse Lambert PASS | prime and cubic columns, polynomial row weights and carries")


def open_partition_indices():
    groups, used = [], set()
    for x in (1, 2, 4, 8, 16):
        group = {m for m in range(1, x + 1) if m not in used}
        subtotal = sum(Q(1, m * power(2, m)) for m in group)
        for p in reversed([p for p in range(3, x + 1) if prime(p)]):
            q = p
            while q * p <= x:
                q *= p
            while q >= p:
                helpers = []
                for odd in range(1, p, 2):
                    m = q * odd
                    while m <= x * x:
                        m *= 2
                    helpers.extend((m, 2 * m))
                choices = {0: ()}
                for m in helpers:
                    value = residue(Q(q, m * power(2, m)), p)
                    choices.update({(a + value) % p: old + (m,) for a, old in choices.items()})
                selected = choices[-residue(q * subtotal, p) % p]
                group.update(selected)
                subtotal += sum(Q(1, m * power(2, m)) for m in selected)
                q //= p
        check(not (used & group) and strip_prime(subtotal.denominator, 2) == 1,
              ("positive dyadic partition stages", x))
        used.update(group)
        groups.append(group)
    for n in range(1, 17):
        unfinished = {m for group in groups if max(group) > n for m in group if m <= n}
        phase = sum(Q(power(2, n - m), m) for m in range(1, n + 1))
        open_phase = sum(Q(power(2, n - m), m) for m in unfinished)
        odd_denominator = strip_prime(phase.denominator, 2)
        check(odd_denominator == strip_prime(open_phase.denominator, 2),
              ("odd denominator lives in unfinished terms", n))
        check(lcm(*unfinished) % odd_denominator == 0, ("open index divisor budget", n))
    print("Positive partition fusion PASS | 5 completion stages, 16 positional cutoffs")


def main():
    audit_source()
    scalar_reconciliation()
    binary_pair()
    binary_discrepancy()
    mixed_rank_and_resets()
    quotient_residues()
    multi_prime()
    sparse_moments()
    sparse_side_labels()
    lambert_rows()
    open_partition_indices()
    print(f"SUMMARY | {CHECKS} exact checks passed, zero floats")


if __name__ == "__main__":
    main()
