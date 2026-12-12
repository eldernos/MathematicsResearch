"""Replay the Phase 56 quadratic carry charge and degree-twelve separation."""

import ast
import sys
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path


def check(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "forbidden syntax")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (str, int, bool, type(None)), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in forbidden, "name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden, "attribute")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            check(isinstance(node.right, (ast.Name, ast.Constant)), "power syntax")
            if isinstance(node.right, ast.Constant):
                check(type(node.right.value) is int and node.right.value >= 0, "exponent")


def audit_replay():
    audit(Path(__file__).read_text(encoding="utf-8"))
    bad = ("1.0", "1j", "float(1)", "complex(2)", "x.float", "1 / 2",
           "a /= 2", "assert True", "2 ** -1")
    for source in bad:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("audit mutation passed: " + source)
    print("AST mutation controls", len(bad))


def root_prefix(linear, places):
    scale = 1 << places
    if linear == 2:
        return isqrt(2 * scale * scale) - scale
    return (isqrt(5 * scale * scale) - scale) // 2


def carries(linear, limit):
    prefix = root_prefix(linear, limit)
    bits = [0] + [(prefix >> (limit - k)) & 1 for k in range(1, limit + 1)]
    support = [k for k in range(1, limit + 1) if bits[k]]
    cols = [0] * (limit + 1)
    for i in support:
        for j in support:
            if i + j > limit:
                break
            cols[i + j] += 1

    carry = [1]
    pop = [0]
    signed = [0]
    holes = [0]
    for n in range(1, limit + 1):
        old = carry[-1]
        cur = 2 * old - cols[n] - linear * bits[n]
        pop.append(pop[-1] + bits[n])
        check(1 <= cur <= pop[-1] + linear + 2, "positive tail")
        check(cur % 2 == ((n % 2 == 0 and bits[n // 2]) + linear * bits[n]) % 2,
              "integer parity")
        hole = max(0, 2 - cols[n])
        check(cur - 2 >= hole - 2 * (old == 1) - (cur == 1) - linear * bits[n],
              "one-step charge")
        carry.append(cur)
        signed.append(signed[-1] + cols[n] - 2)
        holes.append(holes[-1] + hole)

    # Subtract the literal prefix from 2^n*(y^2 + B*y) = 2^n.
    for n in (1, 2, 8, 64, limit):
        literal = (1 << n) - sum((cols[j] + linear * bits[j]) << (n - j)
                                 for j in range(1, n + 1))
        check(literal == carry[n], "tail from the original quadratic")
    intervals = 0
    for u in range(1, limit + 1):
        error = (8 + 2 * linear) * pop[u] + 2 * linear + 5
        for l in range(u):
            check(signed[u] - signed[l] >= holes[u] - holes[l] - error, "interval charge")
            intervals += 1
    print("B", linear, "N", limit, "ones/signed/shortfall", pop[-1], signed[-1],
          holes[-1], "intervals", intervals)


def transport():
    for t in (2, 7, 23):
        support = {5 * t, 20 * t + 2, *range(11 * t + 1, 15 * t + 1)}
        previous = None
        for m in range(8 * t, 9 * t + 1):
            pairs = [i + j - 2 * m for i in support if i <= m
                     for j in support if m < j <= 2 * m and i + j > 2 * m]
            mass = sum(Q(1, 1 << h) for h in pairs)
            first = next(h for h in range(1, m + 1) if h not in pairs)
            check(2 * m + first == 20 * t + 1, "shared first hole")
            invariant = Q(2, 4 ** m) * (1 - mass)
            check(invariant == Q(1, 1 << (20 * t - 1)), "normalized defect")
            if previous is not None:
                check(mass == 4 * previous - 3, "two-cut transport")
            previous = mass
        count = 4 * t
        double_sums = [i + j for i in range(11 * t + 1, 15 * t + 1)
                       for j in range(11 * t + 1, 15 * t + 1)]
        check(len(double_sums) == count * count and len(set(double_sums)) == 2 * count - 1,
              "interval packing")
    print("shared first-hole transport t=2,7,23")


def reciprocal(x):
    x = Q(x)
    return Q(x.denominator, x.numerator)


def atan_bounds(q):
    partial = Q(0)
    for k in range(9):
        odd = 2*k + 1
        term = Q(1, odd * q ** odd)
        partial += term if k % 2 == 0 else -term
    return partial - Q(1, 19 * q**19), partial


def rounded_abel_control():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    lo, hi = 16*a - 4*d, 16*b - 4*c
    check(Q(157, 50) < lo < hi, "Machin lower bound")
    limit = 65536
    support = set()
    for k in range(1, 1025):
        step = 1 << (1 + (k.bit_length()-1)//2)
        unit = Q(k*k, 8*step)
        left = -((-lo * unit) // 1)
        right = -((-hi * unit) // 1)
        check(left == right, "certified Abel quantile")
        if step * left <= limit:
            support.add(step * left)
    check(lo * Q(1025**2, 8) > limit, "complete prefix")
    counts = [0] * (limit + 1)
    for i in support:
        for j in support:
            if i + j <= limit:
                counts[i+j] += 1
    check(all(counts[n] == 0 for n in range(1, limit+1, 2)), "odd holes")
    print("Abel control N/ones/occupied columns/absolute defect", limit, len(support),
          sum(r > 0 for r in counts), sum(abs(r-2) for r in counts[1:]))


def witness(degree):
    mass = Q(17238, 15625)
    atoms = [(Q(x, 10**6), Q(w, 10**6)) for x, w in (
        (1402085, 386914), (1211307, 373058), (1138774, 240028))]
    check(sum(w for _, w in atoms) == 1 and all(1 < x < 2 and w > 0 for x, w in atoms),
          "residual support")
    raw, centered = [], []
    for k in range(degree + 1):
        sign = 1 if k % 2 == 0 else -1
        raw.append((Q(1, k + 1) + (mass - 1) * sum(w * x ** k for x, w in atoms))
                   * reciprocal(mass))
        centered.append((Q(sign, k + 1) + (mass - 1) * sum(w * (x - 1) ** k for x, w in atoms))
                        * reciprocal(mass))
    return raw, centered


def root_moments(target):
    values = [Q(1)]
    for k in range(1, len(target)):
        cross = sum(comb(k, i) * values[i] * values[k - i] for i in range(1, k))
        values.append(Q(1, 2) * (target[k] - cross))
    return values


def strict_positive(matrix):
    # Symmetric Schur complements; positive pivots imply positive definiteness.
    while matrix:
        pivot = matrix[0][0]
        check(pivot > 0, "degree-eleven localizing pivot")
        matrix = [[matrix[i][j] - matrix[i][0] * matrix[0][j] * reciprocal(pivot)
                   for j in range(1, len(matrix))] for i in range(1, len(matrix))]


def poly_add(target, source, factor):
    for term, coef in source.items():
        target[term] = target.get(term, 0) + factor * coef


def poly_product(a, b):
    result = {}
    for left, u in a.items():
        for right, v in b.items():
            key = tuple(sorted(left + right))
            result[key] = result.get(key, 0) + u * v
    return result


def chebyshev_square(moments):
    # T6(x) = 32*x^6 - 48*x^4 + 18*x^2 - 1.
    test = {0: -1, 2: 18, 4: -48, 6: 32}
    result = {}
    for i, a in test.items():
        for j, b in test.items():
            poly_add(result, moments[i + j], a * b)
    return {t: c for t, c in result.items() if c}


def product(values):
    answer = Q(1)
    for v in values:
        answer *= v
    return answer


def evaluate(poly, moments):
    return sum(c * product(moments[j] for j in term) for term, c in poly.items())


def four_copy_controls(poly, center, penalty):
    gradient = [Q(0)] * len(center)
    for term, coefficient in poly.items():
        for i, j in enumerate(term):
            gradient[j] += coefficient * product(center[k] for k in term[:i] + term[i+1:])
    base = evaluate(poly, center)
    for root in ([(Q(0), 1)], [(Q(1), 1)], [(Q(1, 4), Q(2, 3)), (Q(3, 4), Q(1, 3))]):
        sums = [(x+y, p*q) for x, p in root for y, q in root]
        moments = [sum(p*(s-1)**k for s, p in sums) for k in range(13)]
        shifts = [z-w for z, w in zip(moments, center)]
        majorant = base + sum(g*h + penalty*h*h for g, h in zip(gradient, shifts))
        integral = Q(0)
        for s, p in sums:
            for t, q in sums:
                value = base
                for k in range(1, 13):
                    a = (s-1)**k - center[k]
                    b = (t-1)**k - center[k]
                    value += Q(1, 2)*gradient[k]*(a+b) + penalty*a*b
                integral += p*q*value
        check(integral == majorant >= evaluate(poly, moments) >= 0, "four-copy integral")
    print("four-copy Taylor controls: two endpoints and an unequal two-atom root")


def dual():
    raw, b = witness(12)
    root = root_moments(raw)
    centered = root_moments([(1 << k) * v for k, v in enumerate(b)])
    check(centered == [sum(comb(k, j) * (1 << j) * (-1 if (k-j) % 2 else 1) * root[j]
                           for j in range(k + 1)) for k in range(13)], "independent centering")
    for sign in (-1, 1):
        strict_positive([[centered[i+j] + sign * centered[i+j+1] for j in range(6)]
                         for i in range(6)])
    check(root[1] < Q(1, 3), "Abel mean comparison")

    symbolic = [{(): Q(1)}]
    for k in range(1, 13):
        row = {(k,): Q(1 << k, 2)}
        for j in range(1, k):
            poly_add(row, poly_product(symbolic[j], symbolic[k-j]), Q(-comb(k, j), 2))
        symbolic.append(row)
    check([evaluate(row, b) for row in symbolic] == centered, "symbolic deconvolution")
    poly = chebyshev_square(symbolic)
    value = evaluate(poly, b)

    t0, t1 = [1], [0, 1]
    for k in range(2, 13):
        t0, t1 = t1, [x - y for x, y in zip([0] + [2*a for a in t1], t0 + [0, 0])]
    check(value == Q(1, 2) * (1 + sum(c*m for c, m in zip(t1, centered, strict=True))),
          "T6-square/T12 identity")
    check(-9 < value < -8, "degree-twelve separation")

    lip = sum(abs(c) * len(term) for term, c in poly.items())
    hess = sum(abs(c) * len(term) * (len(term)-1) for term, c in poly.items()) * Q(1, 2)
    check(lip.denominator == hess.denominator == 1, "integer bounds")
    power = lip.numerator.bit_length()
    check(lip * Q(1, 1 << power) < 1, "closed moment box")
    test_row = chebyshev_square([{(k,): 1} for k in range(13)])
    def error_bound(radius):
        errors = [Q(0)]
        for k in range(1, 13):
            total = sum(comb(k, j) * (2 * abs(centered[j]) * errors[k-j] +
                                      errors[j] * errors[k-j]) for j in range(1, k))
            errors.append((1 << (k-1)) * radius + Q(1, 2) * total)
        return sum(abs(coef) * errors[k] for (k,), coef in test_row.items())

    local_power = next(j for j in range(1, power + 1) if value + error_bound(Q(1, 1 << j)) < 0)
    upper = value + error_bound(Q(1, 1 << local_power))
    print("degree 11 localizers 6+6 positive; root mean", root[1])
    print("degree 12 floor(10^8 E[T6^2])", (10**8 * value) // 1)
    print("Taylor polynomial monomials/L/K", len(poly), lip, hess, "box radius 2^-", power)
    print("local box radius exponent/upper ceiling millionths", local_power, -((-10**6 * upper)//1))
    four_copy_controls(poly, b, hess)


def main():
    sys.stdout.reconfigure(newline="\n")
    audit_replay()
    carries(2, 512)
    carries(1, 512)
    transport()
    rounded_abel_control()
    dual()
    # Rational comparisons proving the printed overshoot and packing constants.
    check(30**5 > 70**4 and 3 < Q(7, 4)**2 and 2**3 < Q(8, 5)**5, "fifth powers")
    check(Q(8, 3) < Q(5, 3)**2 and 30 * 6 * Q(5, 3) * Q(8, 5) == 480, "overshoot")
    check(Q(109, 100) * Q(585561, 500000) * Q(314, 100) > 4, "packing transfer")
    print("overshoot constant >1/480; 9/100 interval hole density suffices")


if __name__ == "__main__":
    main()
