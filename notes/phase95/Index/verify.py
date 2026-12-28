"""Finite integer checks for the trial-index proof. No input data required."""

from bisect import bisect_left, bisect_right
from itertools import product
from math import comb
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def reject(label, check, *args):
    try:
        check(*args)
    except RuntimeError as error:
        if str(error) == label:
            return
        raise
    raise RuntimeError("control accepted: " + label)


def distinct(bases):
    require(len(set(bases)) == len(bases), "duplicate trials")


def row_table(b, s, n, k):
    rows = []
    for digits in product(range(-k, k + 1), repeat=n - s):
        freq = sum(d * b**i for i, d in enumerate(digits, s))
        if any(digits):
            low = next(i for i, d in enumerate(digits, s) if d)
            require(freq % b**low == 0 and freq % b**(low + 1), "low digit")
            require(abs(freq) >= b**s, "one row")
            top = max(i for i, d in enumerate(digits, s) if d)
            rows.append((freq, top, digits[top - s]))
        else:
            require(freq == 0, "constant")
            rows.append((0, 0, 0))
    return rows


def horner_table(b, s, n, k):
    # Build the nonzero spectrum by appending one digit per step.
    values = [0]
    for _ in range(n - s):
        values = [b * x + d for x in values for d in range(-k, k + 1)]
    return sorted(x * b**s for x in values if x)


def counts(left, right, limit):
    # Multiplicities for zero, strict interior excluding zero, and boundary.
    zero = inside = boundary = 0
    for x in left:
        a, b = -x - limit, -x + limit
        zero += bisect_right(right, -x) - bisect_left(right, -x)
        inside += bisect_left(right, b) - bisect_right(right, a)
        boundary += bisect_right(right, b) - bisect_left(right, a)
    return zero, inside - zero, boundary - inside


def check_witness(b, c, first, second, k, s, limit):
    f, i, h = first
    g, j, l = second
    require(b >= c and i >= s and j >= s, "orientation")
    require(h * l < 0, "leading signs")
    u, v = abs(h), abs(l)
    p, q = b**i, c**j
    require(abs(f - h * p) * (b - 1) <= k * (p - b**s), "first tail")
    require(abs(g - l * q) * (c - 1) <= k * (q - c**s), "second tail")
    require(2 * c * limit <= p + q, "residual budget")
    x, y = u * p, v * q
    require(abs(x - y) * (c - 1) <= 2 * k * (p + q), "leading bound")
    require(abs(x - y) * (c - 1) <= 8 * k * min(x, y), "ratio")
    # Clear denominators and raise to j, truncating the lower endpoint at zero.
    for width in (16 * k, 32 * k):
        lo = v * max(0, j * c - width)**j
        hi = v * (j * c + width)**j
        require(lo <= x * j**j <= hi, "absolute width")
    return b, i, j, u, v


def check_tuple(partners, j, k):
    require(len(partners) <= 1 + 64 * k // j, "tuple count")
    require(j * (max(partners) - min(partners)) <= 32 * k, "diameter")


def check_pairs(bases, near, n, s, k):
    m = len(bases)
    cap = (1 + 64 * k) * k**2 * (n - s)**2
    require(all((b, b) in near for b in bases), "missing diagonal")
    require(all((c, b) in near for b, c in near), "asymmetry")
    sizes = [sum((b, c) in near for c in bases if c <= b) for b in bases]
    require(max(sizes) <= cap, "partner count")
    require(len(near) == 2 * sum(sizes) - m <= 2 * m * cap, "ordered count")
    return max(sizes), cap


def scan(h, s, n, k, bases):
    distinct(bases)
    require(min(bases) >= h >= 4 * k + 2 and 1 <= s < n, "domain")
    limit = h**(s - 1)
    table = {b: row_table(b, s, n, k) for b in bases}
    spectra = {b: horner_table(b, s, n, k) for b in bases}
    for b in bases:
        require(sorted(f for f, _, _ in table[b] if f) == spectra[b], "spectrum")

    exact, near, tuples = set(), set(), {}
    zero = small = edge = scanned = 0
    for b, c in product(bases, repeat=2):
        z = t = e = 0
        for left, right in product(table[b], table[c]):
            scanned += 1
            f, g = left[0], right[0]
            residual = abs(f + g)
            if not f or not g:
                require((f == g == 0) or residual >= h**s, "single row")
                continue
            if residual == limit:
                e += 1
            if residual >= limit:
                continue
            if residual:
                t += 1
            else:
                z += 1
            if b >= c:
                key = check_witness(b, c, left, right, k, s, limit)
                tuples.setdefault(key, set()).add(c)
        require((z, t, e) == counts(spectra[b], spectra[c], limit), "pair counts")
        if z:
            exact.add((b, c))
        if z or t:
            near.add((b, c))
        zero += z
        small += t
        edge += e

    m = len(bases)
    require(scanned == (m * (2 * k + 1)**(n - s))**2, "exhaustion")
    for (_, _, j, _, _), partners in tuples.items():
        check_tuple(partners, j, k)
    cover = {(key[0], c) for key, values in tuples.items() for c in values}
    require(cover == {(b, c) for b, c in near if c <= b}, "missing witnesses")
    peak, cap = check_pairs(bases, near, n, s, k)
    reject("missing diagonal", check_pairs, bases, near - {(h, h)}, n, s, k)
    if k == 2:
        require((15, 12) in exact and (17, 12) in near - exact, "weighted rows")
        require((21, 15) in near - exact and edge > 0, "strict cutoff")
        require(11**3 - 11**2 - 10**3 - 2 * 10**2 == limit, "boundary")
    if s == 3:
        require((11, 6) in near - exact and 11**3 - 6**4 == limit - 1, "near only")
    if s == 2 and k == 1:
        require((16, 8) in exact and (36, 6) in exact, "shared powers")
    if s == 1:
        require(m > 2 * cap and near == exact and len(near) == m, "sparse scan")
    return (f"H={h} s={s} N={n} K={k} bases={m} L={limit} rows^2={scanned}\n"
            f"  witnesses exact/interior/boundary={zero}/{small}/{edge}"
            f" pairs exact/near-only/far={len(exact)}/{len(near - exact)}/{m*m-len(near)}"
            f" tuples={len(tuples)} max-smaller-incl-self={peak} cap={cap}")

def reverse_control():
    c, j = 10, 10
    larger = set()
    for digits in product((-1, 0, 1), repeat=j - 1):
        b = c**j + sum(d * c**i for i, d in enumerate(digits, 1))
        # Opposite row evaluated by Horner, not by the generating expression.
        value = -1
        for d in reversed(digits):
            value = c * value - d
        require(b > c and b + c * value == 0, "reverse witness")
        larger.add(b)
    require(len(larger) == 3**(j - 1) > 65 * (j + 1)**2, "reverse count")
    reject("tuple count", check_tuple, larger, 1, 1)
    return len(larger)


def check_leakage(mass, denominator, n, allowance):
    require(mass * 4**n <= allowance * denominator, "omitted leakage")


def leakage_control():
    # x=1/4, b=5, all points 1/4, star equals 3/4, outside [0,1/8).
    # At each retained point use the same positive allowed coin bias 2^-256.
    n, s = 32, 1
    points = [pow(5, i, 4) for i in range(n)]
    require(points == [1] * n and all(2 * y >= 1 for y in points), "orbit")
    star = max(max(4 * i - n * y, n * y - 4 * (i - 1))
               for i, y in enumerate(sorted(points), 1))
    require(star == 3 * n, "equality passes")
    r, den = n - s, 2**256
    k = (15 * r + 15) // 16
    require(28 * n <= 29 * r and k == 30, "passage slack")
    mass = sum(comb(r, i) * (den - 1)**(r - i) for i in range(k, r + 1))
    require(mass == 1 + r * (den - 1) > 0, "leakage")
    check_leakage(mass, den**r, n, 1)
    reject("omitted leakage", check_leakage, mass, den**r, n, 0)


def check_separation(f, g, limit):
    require(abs(f + g) >= limit, "shared zero")


def transcript():
    cases = [
        (6, 2, 5, 1, (36, 6, 16, 8, 7, 14, 11, 13, 31, 17, 6**8, 6**4)),
        (6, 3, 5, 1, (14, 7, 11, 6, 8, 16, 6**4, 6**3)),
        (10, 2, 4, 2, (17, 10, 11, 21, 15, 12, 100, 1000, 10**12, 10**8)),
        (6, 1, 2, 1, tuple(range(6, 536))),
    ]
    lines = [scan(*case) for case in cases]
    reject("duplicate trials", distinct, (10, 100, 10))
    check_separation(6**2, -100**2, 6)
    reject("shared zero", check_separation, 6**0, -100**0, 6)
    leakage_control()
    lines.append(f"reverse c=10 j=10 exact larger partners={reverse_control()} > 65*11^2")
    lines.append("rejected: reverse bound, missing diagonal, duplicate trials, "
                 "omitted leakage, shared zero")
    return ("\n".join(lines) + "\n").encode("ascii")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("usage: verify.py [transcript]")
    output = transcript()
    if len(sys.argv) == 2 and Path(sys.argv[1]).read_bytes() != output:
        raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(output)
