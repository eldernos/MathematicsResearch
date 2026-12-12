"""Exact finite checks for Phase 56 mixed fibers and polynomial duals."""

import ast
from collections import Counter
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def audit_source():
    source = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(source):
        require(not isinstance(node, (ast.Assert, ast.Div)), type(node).__name__)
        if isinstance(node, ast.Constant):
            require(type(node.value) in {str, int, bool, type(None)}, "literal")
        if isinstance(node, ast.Name):
            require(node.id not in banned, node.id)
        if isinstance(node, ast.Attribute):
            require(node.attr not in banned, node.attr)


def reciprocal(value):
    value = Q(value)
    return Q(value.denominator, value.numerator)


def floor_root(form, n):
    d = 1 << n
    if form == "sqrt2":
        return isqrt(2 * d * d) - d
    if form == "phi":
        return (isqrt(5 * d * d) - d) // 2
    require(form == "reciprocal", "root")
    return isqrt(d * d // 2)


def digit_data(form, precision):
    prefix = floor_root(form, precision)
    digits = [0] + [(prefix >> (precision - n)) & 1 for n in range(1, precision + 1)]
    support = {n for n in range(1, precision + 1) if digits[n]}
    columns = [0] * (precision + 1)
    for i in support:
        for j in support:
            if i + j <= precision:
                columns[i + j] += 1
    return digits, support, columns


def column_pairs(support, target):
    return {(p, target - p) for p in support if p <= target - p and target - p in support}


def partition(support, m, target):
    mixed, far, near = set(), set(), set()
    for p, q in column_pairs(support, target):
        if p <= m:
            (mixed if q <= 2 * m else far).add((p, q))
        else:
            near.add((p, q))
    return mixed, far, near


def next_gap(support, m):
    return min(i for i in support if i > m) - m


def tight_charge_interval(support, target):
    previous = max((i for i in support if i < target), default=0)
    half_previous = max((i for i in support if i < target // 2), default=0)
    left = max(1, (target + 2) // 3, (previous + 1) // 2, half_previous)
    return left, (target - 1) // 2


def check_cut(support, m, h, g_m, g_2m, ordered=None):
    target = 2 * m + h
    mixed, far, near = partition(support, m, target)
    require(mixed == {(p, target - p) for p in range(h, m + 1)
                      if p in support and target - p in support}, ("mixed", m, h))
    require(all(1 <= p <= h - g_2m <= 2 for p, _ in far), ("far", m, h))
    require(all(0 <= q - p <= h - 2 * g_m <= 2 for p, q in near), ("near", m, h))
    if ordered is not None:
        require(sum(1 + (p != q) for p, q in mixed | far | near) == ordered,
                ("ordered", m, h))
    for step in range(1, (h - 1) // 2 + 1):
        shifted_mixed, shifted_far, shifted_near = partition(support, m + step, target)
        expected_far = {(p, q) for p, q in far if p < h - 2 * step}
        expected_near = {(p, q) for p, q in near if p > m + step}
        require(shifted_far == expected_far and shifted_near == expected_near,
                ("shifted ranges", m, h, step))
        require(shifted_mixed == mixed | (far - expected_far) | (near - expected_near),
                ("shifted mixed", m, h, step))
    return mixed, far, near


def root_fibers(form, linear, init):
    digits, support, columns = digit_data(form, 4096)
    carry = init
    clean, eligible = 0, 0
    windows, columns_checked = 0, 0
    hole_counts, column_counts, completions = Counter(), Counter(), Counter()
    tight_defects = Counter()
    for n in range(1, 2049):
        carry = 2 * carry - columns[n] - linear * digits[n]
        if n % 2:
            continue
        m = n // 2
        clean += carry == 2
        first, second = next_gap(support, m), next_gap(support, n)
        window = min(2 * first + 2, second + 2)
        consecutive = m + first + 1 in support
        tight = min(2 * first + (not consecutive), second)
        if carry == 2 and tight <= m:
            witnessed = False
            for h in range(1, tight + 1):
                target = n + h
                mixed, far, near = check_cut(support, m, h, first, second, columns[target])
                if mixed:
                    continue
                require(not far and all(p == q for p, q in near), ("tight completions", form, m, h))
                require(columns[target] <= 1, ("full-column defect", form, m, h))
                left, right = tight_charge_interval(support, target)
                require(left <= m <= right, ("tight charge range", form, m, h))
                tight_defects[columns[target]] += 1
                witnessed = True
            require(witnessed, ("tight signed hole conclusion", form, m))
        if window > m:
            continue
        windows += 1
        eligible += carry == 2
        missing = 0
        for h in range(1, window + 1):
            mixed, far, near = check_cut(support, m, h, first, second, columns[n + h])
            columns_checked += 1
            if mixed:
                continue
            missing += 1
            if carry != 2:
                continue
            target = n + h
            hole_counts["occurrences"] += 1
            column_counts[target] += 1
            tag = "both" if far and near else "far" if far else "near" if near else "empty"
            completions[tag] += 1
        if carry == 2:
            require(missing > 0, ("signed hole conclusion", form, m))
    print(form, "all windows/columns", windows, columns_checked, "clean/eligible", clean, eligible,
          "hole occurrences/columns/max reuse",
          hole_counts["occurrences"], len(column_counts), max(column_counts.values(), default=0),
          "empty/far/near/both", *(completions[tag] for tag in ("empty", "far", "near", "both")))
    print(form, "tight full-column defects r=0/1", tight_defects[0], tight_defects[1])


def repeated_columns():
    for t in (25, 100, 401):
        far = {1, t}
        target = t + 1
        cuts = range((target + 2) // 3, (t - 1) // 2 + 1)
        for m in cuts:
            h = target - 2 * m
            g_m, g_2m = next_gap(far, m), next_gap(far, 2 * m)
            require(1 <= h <= min(m, 2 * g_m + 2, g_2m + 2), ("far window", t, m))
            require(check_cut(far, m, h, g_m, g_2m, 2) ==
                    (set(), {(1, t)}, set()), ("far control", t, m))
        near = {t, t + 1, 4 * t}
        target = 2 * t + 1
        near_cuts = range((target + 2) // 3, t)
        for m in near_cuts:
            h = target - 2 * m
            g_m, g_2m = next_gap(near, m), next_gap(near, 2 * m)
            require(1 <= h <= min(m, 2 * g_m + 2, g_2m + 2), ("near window", t, m))
            require(check_cut(near, m, h, g_m, g_2m, 2) ==
                    (set(), set(), {(t, t + 1)}), ("near control", t, m))
        print("repeated-column controls", t, "far/near reuse", len(cuts), len(near_cuts))


def repeated_first_hole():
    for t in (2, 8, 32):
        p = 5 * t
        middle = {p, *range(11 * t + 1, 15 * t + 1)}
        target = 20 * t + 1
        for completed in (False, True):
            support = middle | ({1, 20 * t} if completed else {20 * t + 2})
            far_pairs = {(1, 20 * t)} if completed else set()
            for m in range(8 * t, 9 * t + 1):
                h = target - 2 * m
                g_m, g_2m = next_gap(support, m), next_gap(support, 2 * m)
                require(1 <= h <= min(m, 2 * g_m + 2, g_2m + 2), ("first-hole window", t, m))
                for j in range(1, m + 1):
                    expected = {(p, 2 * m + j - p)} if j < h else set()
                    require(partition(support, m, 2 * m + j)[0] == expected,
                            ("first hole and entire mixed tail", t, completed, m, j))
                require(check_cut(support, m, h, g_m, g_2m, 2 * completed) ==
                        (set(), far_pairs, set()), ("completed or empty first hole", t, completed, m))
                tight = min(2 * g_m + (m + g_m + 1 not in support), g_2m)
                require((h <= tight) != completed, ("tight first-hole control", t, completed, m))
                if not completed:
                    left, right = tight_charge_interval(support, target)
                    require(left <= m <= right, ("repeated empty charge", t, m))
        print("first-hole control", t, "reuse in each of completed and empty variants", t + 1)


def centered_cross(samples):
    size = len(samples)
    return (size * sum(x * y for x, y in samples)
            - sum(x for x, _ in samples) * sum(y for _, y in samples))


def backward_correlation():
    precision = 2112
    _, _, columns = digit_data("reciprocal", precision)
    weighted_future = [0] * (precision + 1)
    for n in range(precision, 0, -1):
        weighted_future[n - 1] = weighted_future[n] + (columns[n] << (precision - n))
    carry = 1  # L_1 = 2*y^2, since r_1 = 0.
    samples = []
    for n in range(2, 2049):
        old = carry
        carry = 2 * old - columns[n]
        tail_difference = (carry << (precision - n)) - weighted_future[n]
        require(0 <= tail_difference <= precision + 1, ("independent tail enclosure", n))
        samples.append((columns[n], 2 * old, carry))
    for name, group in (("all", samples), ("even", samples[::2]), ("odd", samples[1::2])):
        raw = centered_cross([(r, old) for r, old, _ in group])
        corrected = centered_cross([(r, tail) for r, _, tail in group])
        diagonal = centered_cross([(r, r) for r, _, _ in group])
        require(raw == corrected + diagonal, ("backward covariance split", name))
        print("reciprocal", name, "n/raw/corrected/self", len(group), raw, corrected, diagonal)


def ldl(matrix):
    size = len(matrix)
    require(all(len(row) == size for row in matrix), "square matrix")
    require(all(matrix[i][j] == matrix[j][i] for i in range(size) for j in range(size)),
            "symmetric matrix")
    lower = [[Q(i == j) for j in range(size)] for i in range(size)]
    diagonal = []
    for j in range(size):
        pivot = matrix[j][j] - sum(lower[j][k] ** 2 * diagonal[k] for k in range(j))
        require(pivot >= 0, ("negative pivot", j, pivot))
        diagonal.append(pivot)
        for i in range(j + 1, size):
            entry = matrix[i][j] - sum(lower[i][k] * lower[j][k] * diagonal[k] for k in range(j))
            if pivot:
                lower[i][j] = entry * reciprocal(pivot)
            else:
                require(entry == 0, ("nonzero zero-pivot column", i, j))
    for i in range(size):
        for j in range(size):
            require(matrix[i][j] ==
                    sum(lower[i][k] * lower[j][k] * diagonal[k] for k in range(size)),
                    ("LDL reconstruction", i, j))
    return diagonal


def affine_polynomial(coefficients):
    result = {(): Q(coefficients[0])}
    result.update({(i,): Q(value) for i, value in enumerate(coefficients[1:]) if value})
    return result


def polynomial_sum(*polynomials):
    result = Counter()
    for polynomial in polynomials:
        result.update(polynomial)
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def polynomial_product(left, right, factor=1):
    result = Counter()
    for s, a in left.items():
        for t, b in right.items():
            result[tuple(sorted(s + t))] += factor * a * b
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def gram_polynomial(left, gram, right):
    return polynomial_sum(*(polynomial_product(x, y, gram[i][j])
                            for i, x in enumerate(left) for j, y in enumerate(right)))


def sign_control():
    one = affine_polynomial([1])
    total = affine_polynomial([-1, 1, 1, 1, 1])
    f_sym = polynomial_product(total, total)
    h_left = [affine_polynomial([0, 1, 1, 0, 0]), one]
    h_right = [affine_polynomial([0, 0, 0, 1, 1]), one]
    gram = [[Q(2), Q(-1)], [Q(-1), Q(1, 2)]]
    require(ldl(gram) == [2, 0], "rank-one certificate")
    left = affine_polynomial([Q(-1, 2), 1, 1, 0, 0])
    right = affine_polynomial([Q(-1, 2), 0, 0, 1, 1])
    require(polynomial_sum(gram_polynomial(h_left, gram, h_right),
                           polynomial_product(left, left), polynomial_product(right, right)) == f_sym,
            "continuum sum-of-squares identity")
    require(-1 + 1 == 0 and -1 - 1 < 0, "constant plus/minus control")
    print("minus-sign continuum SOS, exact Gram pivots 2,0; plus-sign counterexample -1")


def moment_barrier(degree, excess, locations, weights):
    require(degree % 2 == 1 and 0 <= excess and sum(weights) == 1, "moment packet")
    require(all(0 <= p <= 2 and w >= 0 for p, w in zip(locations, weights, strict=True)),
            "positive residual on [0,2]")
    mass = 1 + excess
    target = [(Q(1, k + 1) + excess * sum(w * t ** k for t, w in zip(locations, weights))) *
              reciprocal(mass) for k in range(degree + 1)]
    root = [Q(1)]
    for k in range(1, degree + 1):
        middle = sum(comb(k, j) * root[j] * root[k - j] for j in range(1, k))
        root.append(Q(1, 2) * (target[k] - middle))
    require(all(sum(comb(k, j) * root[j] * root[k - j] for j in range(k + 1)) == target[k]
                for k in range(degree + 1)), "square convolution moments")
    centered = [sum(comb(k, j) * 2 ** j * (-1) ** (k - j) * root[j] for j in range(k + 1))
                for k in range(degree + 1)]
    size = (degree + 1) // 2
    for sign in (-1, 1):
        local = [[centered[i + j] + sign * centered[i + j + 1] for j in range(size)]
                 for i in range(size)]
        pivots = ldl(local)
        require(all(p > 0 for p in pivots), ("strict support certificate", degree, sign))
        print("moment barrier", degree, "mass", mass, "sign", sign,
              "pivot lower millionths", *(p.numerator * 10**6 // p.denominator for p in pivots))
    for threshold in (Q(1118609, 1000000), Q(23, 20), Q(585561, 500000)):
        require(0 <= excess <= threshold - 1, ("admissible residual mass", threshold))


def main():
    audit_source()
    root_fibers("sqrt2", 2, 1)
    root_fibers("phi", 1, 1)
    repeated_columns()
    repeated_first_hole()
    backward_correlation()
    sign_control()
    moment_barrier(9, Q(95761, 10**6), (Q(478935, 10**6), Q(1271588, 10**6), Q(1742960, 10**6)),
                   (Q(235207, 10**6), Q(763851, 10**6), Q(942, 10**6)))
    moment_barrier(11, Q(103232, 10**6), (Q(1402085, 10**6), Q(1211307, 10**6), Q(1138774, 10**6)),
                   (Q(386914, 10**6), Q(373058, 10**6), Q(240028, 10**6)))


if __name__ == "__main__":
    main()
