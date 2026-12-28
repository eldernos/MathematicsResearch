"""Exact finite controls for the Fourier lower bounds. See README.md."""

import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path


EPS, D, DELTA = F(31, 32), F(7, 12), F(1, 32)
RATE, RHO = F(1, 64), F(1, 32)
GRID, K, C, T0 = 6, 2, 4, 192


def require(condition, label):
    if not condition:
        raise ValueError(label)


def reject(label, check, *args):
    try:
        check(*args)
    except ValueError as exc:
        require(str(exc) == label, "unexpected rejection")
    else:
        raise ValueError("accepted mutation: " + label)


def grid_check(g):
    require(0 < RATE < (1 - DELTA) * RHO < RHO < 2 * D**2, "rate slack")
    require(F(2, g) < EPS - DELTA - D, "mesh")
    # Units of 1/96. Include all translations, both exact endpoints and wraps.
    scale = 96
    step = scale // g
    require(step * g == scale, "grid scale")
    lengths = set()
    arcs = 0
    n = 64
    s = (n * DELTA) // 1
    for left in range(scale):
        for width in range(1, scale):
            ell = F(width, scale)
            if ell + EPS >= 1:
                continue
            right = left + width
            lo = (left // step) * step
            hi = -((-right) // step) * step
            p = F(hi - lo, scale)
            lengths.add(p)
            require(0 < p < 1 - D and ell <= p < ell + F(2, g), "outward")
            for y in range(scale):
                inside = (y - left) % scale < width
                opposite = (y - right) % scale < scale - width
                require(inside != opposite, "half-open complement")
                require(not inside or (y - lo) % scale < hi - lo, "cover")
            for count in range(n + 1):
                if F(count, n) > ell + EPS:
                    require(F(count - s, n - s) > p + D, "prefix loss")
            arcs += 1
    require(lengths == {F(1, 6), F(1, 3)}, "active lengths")
    return arcs


def majorant(p, ratio, a, degree, lower, coeff):
    """Centered coefficients for h=0,...,degree. The negative half is even."""
    q = p + D
    require(0 < p < q < 1 and ratio == q * (1 - p) / (p * (1 - q)), "odds")
    require(a > 0 and a**q.denominator * ratio**q.numerator > 1, "exponential")
    bernoulli = a * (1 + (ratio - 1) * p)
    require(bernoulli < 1 - RHO, "Bernoulli slack")
    # F_k is the squared modulus of 1+z+...+z^k divided by k+1.
    pairs = Counter(i - j for i in range(degree + 1) for j in range(degree + 1))
    weight = a * (ratio - 1) / lower
    require(0 < degree <= K and weight > 0 and len(coeff) == degree + 1, "SOS")
    for h in range(-degree, degree + 1):
        value = weight * F(pairs[h], degree + 1) + (a if h == 0 else 0)
        require(value == coeff[abs(h)], "Fourier coefficients")
    # On the closed arc cos(2*pi*y) >= sqrt(3)/2 or 1/2 respectively.
    if (p, degree) == (F(1, 6), 2):
        require(3 * lower <= 4 + 2 * F(3, 2) and F(3, 2)**2 < 3, "F2 floor")
    else:
        require((p, degree) == (F(1, 3), 1) and lower <= F(3, 2), "F1 floor")
    norm = abs(coeff[0]) + 2 * sum(map(abs, coeff[1:]))
    require(coeff[0] < 1 - RHO and norm <= C, "mean and norm")
    # Additional exact checks on the unit circle via the half-angle parameter.
    for j in range(-512, 513):
        t = F(j, 128)
        y = (1 - t*t) / (1 + t*t)
        value = coeff[0] + 2 * coeff[1] * y
        if degree == 2:
            value += 2 * coeff[2] * (2*y*y - 1)
        require(value >= a, "positive")
        if y >= 0 and (4*y*y >= 3 if degree == 2 else 2*y >= 1):
            require(value >= a * ratio, "arc height")
    return f"p={p} Bernoulli<{bernoulli} mean={coeff[0]} norm={norm}"


def frequencies(b, start, size):
    rows = Counter()
    for row in product(range(-K, K + 1), repeat=size):
        freq = sum(digit * b**(start + j) for j, digit in enumerate(row))
        require(freq % b**start == 0, "divisibility")
        if any(row):
            require(freq != 0, "nontrivial zero")
        rows[freq] += 1
    require(rows[0] == 1, "zero row")
    return rows


def digit_check(coeff):
    total = 0
    for b in (3, 4, 5, 7):
        for start in (0, 3, 5):
            rows = frequencies(b, start, 4)
            total += rows.total()
            require((max(rows.values()) == 1) == (b > 2*K), "nonzero collisions")
    # Compare constant terms for two consecutive copies of a centered test.
    for b in (2, 3):
        terms = [(i, j) for i, j in product(range(-K, K + 1), repeat=2) if i + b*j == 0]
        mean = sum(coeff[abs(i)] * coeff[abs(j)] for i, j in terms)
        if b == 2:
            require(terms == [(-2, 1), (0, 0), (2, -1)], "collision rows")
            require(mean == coeff[0]**2 + 2 * coeff[1] * coeff[2] > coeff[0]**2, "extra mass")
        else:
            require(mean == coeff[0]**2, "constant term")
    return total


def log_bounds(n):
    """log n via binary reduction and a geometric tail on the odd series."""
    def unit(x):
        z = (x - 1) / (x + 1)
        require(0 <= z <= F(1, 3), "log argument")
        lo = 2 * sum(z**j / j for j in range(1, 24, 2))
        return lo, lo + 2 * z**25 / (25 * (1 - z*z))

    k = n.bit_length() - 1
    a, b = unit(F(2))
    c, d = unit(F(n, 2**k))
    return k*a + c, k*b + d


def partition(m, m0):
    if m <= m0:
        return [m]
    full, rem = divmod(m, m0)
    return [m0] * (full - 1) + [m0 + rem]


def validate(m, m0, blocks):
    require(sum(blocks) == m and min(blocks) > 0, "coverage")
    if m <= m0:
        require(blocks == [m], "short case")
    else:
        require(all(m0 <= size < 2*m0 for size in blocks), "short remainder")
        require(all(size == m0 for size in blocks[:-1]), "initial blocks")


def block_check():
    lo2, hi2 = log_bounds(2)
    require(F(1, 2) < lo2 <= hi2 < 1, "log two")
    # sigma = 1 and b0 = 2^132. Compare the log difference in units of log 2.
    require(C == 2**2 and (132 * DELTA / 2 - 2) * lo2 > RHO, "polynomial threshold")
    require(RHO * T0 > 5, "block exponent")
    L, A = 13, 10101
    require(2 / DELTA == 8**2 and RATE == F(1, 8)**2 and F(3, 2)**2 * lo2 > 1, "L")
    require(L == 8 * (F(1, 8) + F(3, 2)), "uniform log bound")
    require(A > L * (5 + 2 * (T0 + 1) * 2 * hi2), "decay threshold")
    for m0 in range(1, 65):
        for m in range(1, 5*m0 + 2):
            validate(m, m0, partition(m, m0))
    examples = []
    for n, b in ((1024, 4), (1754, 4), (1755, 4), (1756, 4),
                 (4096, 4), (8192, 2**184)):
        s = (DELTA * n) // 1
        m = n - s
        log_b, upper_b = log_bounds(b)
        u, upper_u = log_bounds(b*n)
        require(K < b and upper_b <= RATE*n and u >= 1, "base window")
        require(s >= DELTA*n / 2 and b**s >= 2**s >= 2**32, "common cutoff")
        require(upper_u**2 <= L**2 * s * log_b, "uniform ratio")
        m0 = (T0*u) // 1 + 1
        require(m0 - 1 < T0*u <= T0*upper_u <= m0, "ceiling")
        blocks = partition(m, m0)
        validate(m, m0, blocks)
        for size in blocks:
            require((size * 2 * hi2 + 5 * upper_u)**2 < A**2 * s * log_b, "cost")
            if m > m0:
                require(RHO * size > 5 * upper_u, "long case")
        examples.append((m, m0, blocks))
    require([m - k for m, k, _ in examples[1:4]] == [-1, 0, 1], "boundary")
    require(examples[4][2] == [1864, 2104], "append")
    return " ".join(f"{m}/{k}" for m, k, _ in examples)


def star(x, n):
    values = sorted((x * 2**j) % 1 for j in range(n))
    return max(max(F(j, n) - y, y - F(j-1, n)) for j, y in enumerate(values, 1))


def dyadic_check():
    n, shift, r = 10, 3, F(3, 4)
    raw = star(F(99, 100 * 2**n), n)
    shifted = star(F(99, 100 * 2**(n + shift)), n)
    require(raw == F(541, 800) < F(4, 5) < F(7, 8) <= shifted == F(1501, 1600), "shift")
    tail = r**(n + shift - 1)
    require(sum((1-r) * r**j for j in range(n + shift - 1)) + tail == 1, "mixture")
    require(tail > F(1, 2**n) and 2**(n-1) * F(1, 2**(n+shift)) < F(1, 2**shift), "tail")
    for k in range(25):
        bound = sum((1-r) * r**(m-1) * F(2**m, 2**k) for m in range(1, k+1)) + r**k
        require(bound == 2*r**k - F(1, 2**k), "dyadic Fourier split")
    return f"star={raw},{shifted} mixture_tail={tail}>1/{2**n}"


def certificate():
    first = (F(1, 6), 15, F(2, 15), 2, F(9, 4))
    coeff = (F(26, 27), F(224, 405), F(112, 405))
    second = (F(1, 3), 22, F(3, 50), 1, F(3, 2))
    lines = [
        f"grid={GRID} arcs={grid_check(GRID)} rho={RHO} rate={RATE}",
        majorant(*first, coeff),
        majorant(*second, (F(9, 10), F(21, 50))),
        f"rows={digit_check(coeff)} unique_zero=3,4,5,7 extra_zero=2",
        f"b0=2^132 A=10101 M/m0={block_check()}",
        dyadic_check(),
    ]
    reject("mesh", grid_check, 5)
    reject("Fourier coefficients", majorant, *first, (coeff[0], coeff[1], F(0)))
    reject("nontrivial zero", frequencies, 2, 3, 2)
    reject("short remainder", validate, 3968, 1864, [1864, 1864, 240])
    lines.append("rejected=mesh,coefficient,zero-row,short-remainder")
    return ("\n".join(lines) + "\n").encode("ascii")


def main(args):
    if args and (args[0] != "--check" or len(args) > 2):
        raise ValueError("usage: verify.py [--check [transcript]]")
    data = certificate()
    if args:
        path = Path(args[1]) if len(args) == 2 else Path(__file__).with_name("expected.txt")
        require(path.read_bytes() == data, "transcript mismatch")
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (ValueError, OSError) as error:
        sys.exit(f"verify: {error}")
