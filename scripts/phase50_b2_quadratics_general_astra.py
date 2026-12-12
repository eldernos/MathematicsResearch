"""Finite certificates for signed binary carries of real quadratic irrationals."""

from bisect import bisect_right
from fractions import Fraction
from itertools import accumulate
from math import gcd, isqrt
import sys


def check(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def floor_surd(p, sign, d, den, scale):
    """Floor of scale * (p + sign * sqrt(d)) / den, for nonsquare d."""
    root = isqrt(d * scale**2)
    radical = root if sign == 1 else -root - 1
    return (p * scale + radical) // den


def primitive(p, d, den):
    coeff = (den**2, -2 * den * p, p**2 - d)
    common = gcd(*coeff)
    return tuple(value // common for value in coeff)


def orbit_bounds(A):
    two_power = A & -A
    odd = A // two_power
    seen = set()
    means = []
    period_bound = 0
    for start in range(1, odd + 1):
        if start in seen:
            continue
        orbit = []
        t = start
        while t not in seen:
            seen.add(t)
            orbit.append(t)
            t = (2 * t - 1) % odd + 1
        check(t == start, ("cycle", A))
        wraps = sum(2 * t > odd for t in orbit)
        check(sum(orbit) == odd * wraps, ("wrap sum", A))
        means.append(Fraction(2 * wraps, len(orbit)))
        period_bound = max(period_bound, len(orbit))
    return min(means), period_bound


def check_equation(name, p, sign, d, den, n):
    A, B, C = primitive(p, d, den)
    # Vanishing rational and radical components after multiplication by den^2.
    check(A * (p * p + d) + B * p * den + C * den**2 == 0, name)
    check(2 * A * p + B * den == 0, name)
    depth = n + 512
    prefix = floor_surd(p, sign, d, den, 1 << depth)
    check(0 <= prefix < 1 << depth, name)
    a = [0] + [int(bit) for bit in f"{prefix:0{depth}b}"]
    support = [k for k in range(1, n + 1) if a[k]]
    r = [0] * (n + 1)
    for i in support:
        for j in support:
            if i + j > n:
                break
            r[i + j] += 1
    tail = [-C]
    hprefix = 0
    for k in range(1, n + 1):
        q = 1 << k
        hprefix = 2 * hprefix + a[k]
        lower = sign * (den * hprefix - p * q)
        upper = lower + sign * den
        lo, hi = sorted((lower, upper))
        check(hi > 0 and lo * abs(lo) < d * q**2 < hi**2, (name, k))
        diagonal = a[k // 2] if k % 2 == 0 else 0
        check(r[k] % 2 == diagonal, (name, k))
        tail.append(2 * tail[-1] - A * r[k] - B * a[k])
        check(tail[k] % 2 == (A * diagonal + B * a[k]) % 2, (name, k))

    # Sum from high indices down. An error below 1/2 isolates the integral tail.
    width = (depth + 1).bit_length()
    packed = sum(bit << (width * k) for k, bit in enumerate(a)) ** 2
    mask = (1 << width) - 1
    bound = A * (depth + 2) + abs(B)
    scaled = 0
    for j in range(depth, 0, -1):
        coefficient = (packed >> (width * j)) & mask
        scaled += (A * coefficient + B * a[j]) << (depth - j)
        if j <= n:
            check(coefficient == r[j], (name, j))
        k = j - 1
        if k <= n:
            scale = 1 << (depth - k)
            check(2 * bound < scale and abs(tail[k] * scale - scaled) <= bound,
                  ("series enclosure", name, k))

    margin = 0
    while (A << margin) <= 2 * max(-B, 0):
        margin += 1
    triples = 0
    for left, right in zip(support, support[1:] + [n + 1]):
        for i in support[:bisect_right(support, right - left - margin)]:
            for k in range(left, left + i):
                # Witness inequality scaled by 2^(right-k).
                lower = (A << (right - left - i)) - 2 * max(-B, 0)
                check(0 < lower <= tail[k] << (right - k), (name, left, right, i, k))
            triples += 1
    if B >= 0:
        check(min(tail) > 0, name)

    kappa, period = orbit_bounds(A)
    positive = list(accumulate((max(t, 0) for t in tail), initial=0))
    # All u,v with 0 <= u <= v-h(v). Prefix maxima check every left endpoint.
    mass = list(accumulate(A * r[k] + max(B, 0) * a[k] for k in range(n + 1)))
    maxima = list(accumulate((mass[k] - positive[k] for k in range(n + 1)), max))
    for v in range(1, n + 1):
        h = (A * (v + 2) + max(B, 0) - 1).bit_length()
        end = v - h
        if end >= 0:
            check(positive[end] + maxima[end] <= mass[v] + 1, ("interval", name, v))
    start = 1
    transient = (A & -A).bit_length()
    for k in range(1, n + 2):
        if k <= n and tail[k] > 0 and not a[k] and r[k] % 2 == 0:
            check((tail[k] - 2 * tail[k - 1]) % (2 * A) == 0, (name, k))
            if k - start + 1 >= transient:
                check(tail[k] % (2 * (A & -A)) == 0, (name, k))
            continue
        check(positive[k] - positive[start] >=
              A * kappa * (k - start - transient - period), ("orbit mass", name, k))
        start = k + 1

    # Exact convolution and first-derivative identities at z=i, reducing
    # exponents modulo four. The Fourier inequality itself is analytic.
    def moments(weights):
        values = [0] * 4
        first = [0] * 4
        for pos, weight in enumerate(weights):
            values[pos % 4] += weight
            first[pos % 4] += pos * weight
        return [(v[0] - v[2], v[1] - v[3]) for v in (values, first)]

    full_square = sum(1 << (width * i) for i in support) ** 2
    full = [(full_square >> (width * i)) & mask for i in range(2 * n + 1)]
    (x, y), (s, t) = moments(a[:n + 1])
    check(moments(full) == [(x*x-y*y, 2*x*y), (2*(x*s-y*t), 2*(x*t+y*s))], name)
    check(sum(full) == len(support)**2, name)
    return prefix, (A, B, C), kappa, triples


def main():
    sys.stdout.reconfigure(newline="\n")
    for leading, expected in ((1, 2), (2, 2), (4, 2), (6, 1), (7, Fraction(2, 3)), (9, 1)):
        check(orbit_bounds(leading)[0] == expected, ("cycle minimum", leading))
    for length in (1, 4, 32, 128):
        u = length + 1
        w = 3 * u + 2 * length + 1
        support = {u, *range(w, w + length)}
        carry = 2
        for k in range(w + u, w + u + length):
            pairs = sum(k - i in support for i in support)
            carry = 2 * carry - pairs
            check(k not in support and pairs == 2 and carry == 2, ("local block", k))
    # name, numerator offset, radical sign, radicand, denominator
    examples = [
        ("BC-01 sqrt2", 0, 1, 2, 1), ("BC-02 sqrt3", 0, 1, 3, 1),
        ("BC-03 sqrt5", 0, 1, 5, 1), ("BC-04 phi", 1, 1, 5, 2),
        ("sqrt10", 0, 1, 10, 1), ("sqrt19", 0, 1, 19, 1),
        ("(1+sqrt13)/2", 1, 1, 13, 2), ("(1+sqrt29)/2", 1, 1, 29, 2),
        ("sqrt2/3", 0, 1, 2, 3), ("(1+sqrt5)/6", 1, 1, 5, 6),
        ("sqrt2/2", 0, 1, 2, 2), ("(sqrt17-1)/8", -1, 1, 17, 8),
        ("(sqrt73-1)/12", -1, 1, 73, 12), ("-sqrt7", 0, -1, 7, 1),
        ("(sqrt29-1)/14", -1, 1, 29, 14),
    ]
    n = 1024
    for name, p, sign, d, den in examples:
        check(isqrt(d)**2 != d and den > 0, name)
        z = floor_surd(p, sign, d, den, 1)
        f = p - z * den
        direct = check_equation(name, f, sign, d, den, n)
        comp = check_equation(name, den - f, -sign, d, den, n)
        A, B, C = primitive(p, d, den)
        check(direct[1] == (A, B + 2*A*z, C + B*z + A*z*z), name)
        A, B, C = direct[1]
        check(comp[1] == (A, -2*A-B, A+B+C), name)
        check(direct[0] + comp[0] == (1 << (n + 512)) - 1, name)
        print(name, "N", n, "A", A, "kappa", direct[2], "C1", (direct[0] >> 512).bit_count(),
              "witness triples (one,zero)", direct[3], comp[3])


if __name__ == "__main__":
    main()
