"""Exact finite controls for the binary return proof. Python 3.11+."""

from fractions import Fraction as F
from functools import cache
from math import ceil, prod

HALF = F(1, 2)


def require(ok, subject):
    if not ok:
        raise ValueError(subject)


@cache
def height(b, k):
    s = 1 << k
    product = prod((1 - F(1, b ** (1 << j)) for j in range(k)), start=F(1))
    return (1 + (b - 1) * (1 - product / (1 + F(1, b**s)))) / 2


def tent(b, w):
    return b * min(w, 1 - w)


def quiet_prefix(w, r, limit):
    values = []
    while len(values) < limit and w < height(2, r):
        values.append(w)
        w = tent(2, w)
    return values


def check_run(x, v, u, length, centre, slopes):
    """Unfold a branch centre and compare to the original number directly."""
    if length <= 1:
        require(v + length * u < 2 * v + 7 * u, "short run")
    if not length:
        return
    for b in reversed(slopes):
        centre = (b - (b - 1) * centre) / (b + 1)
    q = (1 << (v + 1)) * ((1 << (2 * u)) - 1)
    scaled = x * (1 << v)
    nearest = round(scaled)
    sign = 1 if scaled >= nearest else -1
    numerator = (nearest + sign * centre / 2) * q / (1 << v)
    require(numerator.denominator == 1, "denominator")
    error = abs(x - numerator / q)
    require(error <= F(1, 1 << (v + u * (length - 1))), "unfolded radius")


def audit(values, r, sign=1):
    """Carry actual times and values through the successive return maps."""
    p = 7
    x = (11 + sign * values[0] / 2) / (1 << p)
    t = p + len(values) - 1
    samples = list(enumerate(values, p))
    slopes = []
    runs = []
    for i in range(r + 1):
        u = 1 << i
        b = 1 << u
        k = r - i
        start = samples[0][0]
        require([v for v, _ in samples] == list(range(start, t + 1, u)), "progression")
        require(all(0 <= w < height(b, k) for _, w in samples), "height")
        require(all(tent(b, w) == y for (_, w), (_, y) in zip(samples, samples[1:])),
                "tent trajectory")
        require(not i or samples[0][1] > HALF, "strict right start")
        left = next((j for j, (_, w) in enumerate(samples) if w >= HALF), len(samples))
        cut = next((j for j in range(left, len(samples)) if samples[j][1] < HALF),
                   len(samples))
        if not i:
            runs.append(left)
            check_run(x, start, u, left, F(0), slopes)
        require(not i or not left, "extra left run")
        right = cut - left
        runs.append(right)
        check_run(x, start + left * u, u, right, F(b, b + 1), slopes)
        require(k or right <= 1, "depth zero")
        endpoint = start + cut * u
        if cut == len(samples):
            require(t < endpoint <= t + u, "terminal gap")
            require(sum(m > 0 for m in runs) <= r + 2, "run count")
            return runs, t - samples[-1][0]
        require(k and right and samples[cut][0] == endpoint, "return time")
        samples = [(v, (b - (b + 1) * w) / (b - 1)) for v, w in samples[cut::2]]
        slopes.append(b)
    raise ValueError("unfinished descent")


def grids():
    counts = []
    for r in range(1, 6):
        count = 0
        for q in (257, 509, 1024):
            for a in range(q + 1):
                values = quiet_prefix(F(a, q), r, 60)
                if values:
                    audit(values, r, (-1) ** a)
                    count += 1
        counts.append(count)
    require(sum(counts) == 7343, "grid size")
    print("nonempty prefixes by depth", *counts, "total", sum(counts))


def designs():
    for r in range(6):
        s = 1 << r
        z = height(1 << s, 0) - F(1, 8 << s)
        for j in reversed(range(r)):
            b = 1 << (1 << j)
            z = 1 - (b - (b - 1) * z) / (b * (b + 1))
        for left in (0, 1):
            values = quiet_prefix(z / (1 << left), r, s + left)
            require(len(values) == s + left, "design length")
            runs, gap = audit(values, r, -1 if left else 1)
            require(runs == [left] + [1] * (r + 1) and gap == 0, "full descent")
        print("depth", r, "length with leading left", len(values), "runs", *runs)


def boundaries():
    require(audit([HALF], 0) == ([0, 1], 0), "midpoint")
    require(audit([F(0)] * 4, 3) == ([4, 0], 0), "left only")
    require(audit([F(2, 3)] * 5, 2) == ([0, 5], 0), "right only")
    require(audit(quiet_prefix(F(41, 50), 2, 3), 2) == ([0, 1, 1], 1), "odd gap")
    require(quiet_prefix(F(6, 17), 2, 10) == [F(j, 17) for j in (6, 12, 10)],
            "boundary cycle")
    for b in (2, 4, 16, 256):
        for k in range(1, 6):
            ell = b * (1 - height(b, k))
            require(F(1, b + 1) < ell < HALF, "return interval")
            require((b - (b + 1) * ell) / (b - 1) == height(b * b, k - 1),
                    "forbidden endpoint")
    require(height(2, 3) / 2 == F(106, 257), "third threshold")
    require(3 * height(2, 3) / 2 - 1 == F(61, 257), "tripled threshold")
    print("midpoint, one-sided runs, odd gap, boundary cycle and 20 height identities pass")


def constants():
    require(2**15 * 3**10 * 5**6 < 30 * F(31, 10)**25, "lcm rate")
    require(F(3) - F(172, 1000) > 0 and (3 - F(172, 1000))**2 < 8, "kernel")
    require(2**7 * (F(31, 10) * F(172, 1000))**8 < 1 and 36**8 < 2**42,
            "integral rates")
    published = F(357455391, 100000000)
    require(2 < published < 4, "square-root tolerance")
    for nu in (F(6), published, F(8)):
        d = 3 * nu + 1
        c = d * (nu - 1) / (nu * (nu - 2))
        require(nu != 6 or c == F(95, 24), "elementary constant")
        p = max(4, ceil(c))
        v = nu * p + d
        for r in range(32):
            s = 1 << r
            require(nu**(r + 1) * (p + c) - v == d * s / (nu - 2) > s,
                    "terminal saving")
            v = nu * v + d * s
            ratio = nu**(r + 2)
            end = ceil(3 * ratio * p)
            require(v < ratio * (p + c) < end <= 4 * ratio * p, "deadline")
        print("nu", nu, "C", c, "32 terminal and rounded bounds pass")


if __name__ == "__main__":
    boundaries()
    designs()
    grids()
    constants()
