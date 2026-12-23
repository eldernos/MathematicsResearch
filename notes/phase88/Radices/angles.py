"""Exact finite controls for Angles.md, with no dependency on assertions."""

from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, lcm, prod


def require(condition, context):
    if not condition:
        raise ValueError(context)


def exp_bounds(x, order):
    terms = [x**k / factorial(k) for k in range(order + 2)]
    partial = sum(terms[:-1])
    return partial, partial + terms[-1] / (1 - x / (order + 2))


def check_cutoffs():
    lower_e, upper_e = exp_bounds(Q(1), 22)
    for b in (2, 3, 4, 6, 10):
        for v in range(1, 19):
            q = (b - 1) * b**v
            upper_power = Q(1)
            weight = 0
            while upper_power < q:
                upper_power *= upper_e
                weight += 1
            require(upper_e ** (weight - 1) < q < lower_e**weight, (b, v))
            require(b**v < lower_e**weight < b ** (4 * v), (b, v, weight))
    require(2 < lower_e < upper_e < 3, "ceil log(2) = 1, floor log(2) = 0")
    for d in range(1, 130):
        h = 1 << (4 * d - 1).bit_length()
        require(4 * d <= h < 8 * d, d)
        for b in (2, 3, 4, 6, 10):
            for v in (h, h + 1, 2 * h):
                require((b - 1) ** (h - 1) <= b**v, (b, h, v))
                require(h * v >= 2 * d * (v + 1), (h, d, v))
    require(9**31 > 10, "cofactor condition can fail below cutoff")
    require(32 < 2 * 32 * 2, "h = d does not furnish the error comparison")
    print("Rounded weights and dyadic cofactor cutoffs passed")


def distance(x):
    x %= 1
    return min(x, 1 - x)


def check_quiet_runs():
    count = 0
    for b in (2, 3, 4, 6, 10):
        threshold = Q(1, b + 1)
        for denominator in (7, 13, 17, 23, 2 * b**5):
            for p in range(min(denominator, 31)):
                x = Q(p, denominator)
                values = [(b - 1) * b**j * x for j in range(12)]
                for s in range(1, 12):
                    for t in range(s + 1, 13):
                        if any(distance(y) >= threshold for y in values[s:t]):
                            break
                        for d in (1, 2, 5):
                            end = max(s, d * (t - 1) // (d + 1) + 1)
                            for v in range(s, end):
                                require(distance(values[v]) ** d <= Q(1, b**v),
                                        (b, x, s, t, d, v))
                            require(Q(t, end) <= Q(d + 1, d) * Q(t, t - 1),
                                    (s, t, d, end))
                            count += 1
        require(distance(threshold) == distance(b * threshold) == threshold,
                "inclusive quiet threshold breaks the recurrence")
        require(round(b * threshold) != b * round(threshold), b)
    print(f"Quiet-run endpoint and tail inequalities passed in {count} cases")


def check_packing():
    count = 0
    for b in (2, 3, 4, 6, 10):
        h = 32
        first = 2**14
        starts = []
        for band in (first, 2 * first, 4 * first):
            width = 8 * band // h
            for start in range(band, 2 * band, 2 * width):
                require(start + width < 2 * band, (band, start))
                require((b - 1) ** (h - 1) <= b**h and start >= h, b)
                require(h * (width - 1) >= 2 * (start + 1), (h, start))
                starts.append((start, width))
        require(all(s + w + 7 <= t for (s, w), (t, _) in zip(starts, starts[1:])),
                "dyadic buffers, including cross-band")
        for x in (Q(1, b**4 + 1), Q(1, b**3 - 1), Q(1, b + 1), Q(1, 7)):
            points = [b**n * x % 1 for n in range(45)]
            threshold = Q(1, b + 1)
            for k in (2, 3, 4, 5):
                length = threshold / (2 * b**k)
                for n in range(k, len(points)):
                    if distance((b - 1) * points[n]) < threshold:
                        continue
                    for start in (*points[n-k:n], 1 - length / 2):
                        inside = [(p - start) % 1 < length for p in points[n-k:n]]
                        require(sum(inside) <= (k + 1) // 2, (b, x, k, n, start))
                        require(all(not (a and c) for a, c in zip(inside, inside[1:])),
                                (b, x, k, n, start))
                        count += 1
    x = Q(1, 7)
    require((2 * x - x) % 1 >= Q(1, 8), "outside the stated short-arc regime")
    require(x < Q(3, 8) and 2 * x < Q(3, 8) and distance(4 * x) > Q(1, 3),
            "a larger arc contains adjacent points before a hit")
    print(f"Dyadic buffers and {count} circular predecessor controls passed")


def convolve(left, right):
    out = defaultdict(int)
    for j, a in left.items():
        for k, b in right.items():
            out[j + k] += a * b
    return dict(out)


def check_gaussian_forms():
    y = {-1: 5, 0: -4, 1: 1}
    polynomial = convolve(y, {-1: -10, 0: 9, 1: -2})
    require(polynomial == {-2: -50, -1: 85, 0: -56, 1: 17, 2: -2}, polynomial)
    powers = [(1, 0)]
    for _ in range(16):
        a, b = powers[-1]
        powers.append((2 * a - b, a + 2 * b))
    x_lo = sum(Q((-1)**k, (2*k + 1) * 2**(2*k + 1)) for k in range(120))
    x_hi = x_lo + Q(1, 241 * 2**241)
    coeffs = {0: 1}
    for n in range(1, 9):
        coeffs = convolve(coeffs, polynomial)
        clear = lcm(*range(1, 2 * n + 1))
        require(all(coeffs[-k] == 5**k * coeffs[k] for k in range(1, 2*n+1)),
                (n, "reciprocal coefficients"))
        primitive = sum(Q(2 * coeffs[k] * powers[k][1], k) for k in range(1, 2*n+1))
        if n == 1:
            require(primitive == 26 and coeffs[0] == -56, "first integral")
            require(primitive / 2 + coeffs[0] * x_lo < 0, "missing conjugate half")
        endpoints = sorted(coeffs[0] * x + primitive for x in (x_lo, x_hi))
        require(Q(1, 40) * Q(3, 32)**n <= endpoints[0], (n, "positive lower bound"))
        require(endpoints[1] <= Q(1, 2) * Q(1, 8)**n, (n, "upper bound"))
        require((clear * primitive).denominator == 1, (n, "denominator clearing"))
        require(abs(clear * coeffs[0]) <= 1680**n, (n, "coefficient size"))
        require(prod((a*a + b*b for a, b in powers[:n+1])) == 5**(n*(n+1)//2),
                (n, "Gaussian norms"))
    low, high = exp_bounds(Q(103883, 50000), 24)
    require(low < high < Q(799, 100), "explicit lcm clearance")
    require((Q(1, 8) * (1 - 2 * Q(1, 8))) == Q(3, 32), "arc lower bound")
    require((Q(1, 4) * (1 - 2 * Q(1, 4))) == Q(1, 8), "arc upper bound")
    print("Gaussian forms and rational enclosures passed for n=1..8")


if __name__ == "__main__":
    check_cutoffs()
    check_quiet_runs()
    check_packing()
    check_gaussian_forms()
