"""Finite certificate for the two binary observables and the head obstruction."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HALF = F(1, 2)


def check(condition, context):
    if not condition:
        raise ValueError(context)


def dist(x):
    t = x % 1
    return min(t, 1 - t)


def bit(x):
    return (2 * x) // 1


def fibre(t):
    """Integrate exactly over u. All discontinuities are subdivision points."""
    cuts = sorted({0, HALF, 1, t, (t + HALF) % 1})
    agree = carry = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        u = (lo + hi) * HALF
        v = (t - u) % 1
        agree += (hi - lo) * (bit(u) == bit(v))
        carry += (hi - lo) * ((u + v) // 1)
    check(agree == 2 * dist(t) and carry == 1 - t, ("fibre", t))
    return carry, agree


def orbit(a, z, length):
    w = a - z
    c = d = e = seams = 0
    total = weight = F(0)
    for n in range(length):
        scale = 1 << n
        u, v, t = ((scale * x) % 1 for x in (z, w, a))
        next_t = (2 * scale * a) % 1
        carry = (u + v) // 1
        check(u + v == t + carry and bit(t) == 2 * t - next_t, ("row", n))
        if u + v == 1:
            check(carry == 1 and t == 0, ("seam", n))
            seams += 1
        c += carry
        d += bit(t)
        e += bit(u) == bit(v)
        total += u + v
        check(c + d == total + (a % 1) - next_t, ("prefix", n + 1))
        weight += fibre(t)[1]
        check(weight >= 0 and dist(3 * t) <= 3 * dist(t), ("distance", n))
    return c, d, e, weight, seams


def controls(data):
    length = data["control_prefix"]
    seams = 0
    for label, period, c, d, e in data["controls"]:
        a = F(label)
        # Drop one initial row so the dyadic example has reached its cycle.
        start = t = (2 * a) % 1
        carry = ones = agree = F(0)
        for _ in range(period):
            mass, match = fibre(t)
            carry += mass
            agree += match
            ones += bit(t)
            t = (2 * t) % 1
        check(t == start and (carry, ones, agree) ==
              (period * F(c), period * F(d), period * F(e)), label)
        for split in data["splits"]:
            seams += orbit(a, F(split), length)[-1]
        print(f"a={label} cycle={period} mean(c,d,e)=({c},{d},{e})")
    check(seams > 0, "missing seam")
    check(orbit(F(1), HALF, 1) == (1, 0, 1, 0, 1), "finite mismatch")
    check(orbit(HALF, F(0), 1) == (0, 1, 0, 1, 0), "half-open endpoints")
    check(orbit(F(0), F(0), 1) == (0, 0, 1, 0, 0), "zero seam")
    # Affine on each half, so midpoint quadrature here is exact.
    for i in (0, 1):
        check(fibre(F(2*i + 1, 4))[1] == HALF, "normal model")
    print(f"prefix={length} splits={len(data['splits'])} seams={seams} "
          "pointwise agreement equality rejected")


def term(m):
    return F(2, m * 3**m)


def head(m):
    return sum((term(i) for i in range(1, m + 1, 2)), F(0))


def v3(x):
    check(x > 0, "valuation at zero")
    power = 0
    while x % 3 == 0:
        power += 1
        x //= 3
    return power


def surrogate(m, h, a):
    """Find an alternate reduced numerator inside the prescribed corridor."""
    p, q = h.numerator, h.denominator
    step = 3**(m // 12)
    end = m + 2 * (m // 24)
    known = head(end) - h
    first = term(end + 2)
    lo = (a - known - F(9, 8) * first) * q
    hi = (a - known - first) * q
    b = p + step * ((lo - p) // step + 1)
    while b < hi and gcd(b, q) != 1:
        b += step
    check(lo < b < hi and (b - p) % step == 0 and F(b, q).denominator == q,
          ("surrogate", m, a))
    # At every start distance is exactly the scaled deficit, with no folding.
    err = a - F(b, q)
    bound = 3 * (2**m - 1) * term(m + 2) * F(9, 8)
    score = sum(dist(3 * (1 << n) * F(b, q)) for n in range(m))
    check(0 < score == 3 * (2**m - 1) * err < bound < F(1, 4),
          ("surrogate score", m, a))


def heads(data):
    for j in data["exponents"]:
        m = 3**j
        h = head(m)
        z = sum((term(i) for i in range(1, m + 1, 4)), F(0))
        p, q = h.numerator, h.denominator
        check(v3(q) == m + j and p % 3 != 0, ("denominator", m))
        c, d, e, weight, _ = orbit(h, z, m)
        hits = []
        for k in (1, 3):
            residues = [(k * (1 << n) * p) % q for n in range(m)]
            gaps = [min(r, q - r) for r in residues]
            check(all(v3(r) == v3(k) for r in residues), ("residues", m, k))
            check(F(sum(gaps), q) >= min(F(1, 4), F(k * (2**m - 1), q)),
                  ("doubling", m, k))
            if k == 1:
                check(weight == F(2 * sum(gaps), q), ("weight", m))
            hits.append(sum(8 * gap >= q for gap in gaps))
        if j in data["surrogate_exponents"]:
            for a in (F(1), F(1, 3)):
                surrogate(m, h, a)
        print(f"M={m} v3(Q)={v3(q)} sums(c,d,e)=({c},{d},{e}) "
              f"guarded(1,3)=({hits[0]},{hits[1]})")
    check(set(data["surrogate_exponents"]) <= set(data["exponents"]),
          "unrun surrogates")
    print("surrogate cutoffs", *(3**j for j in data["surrogate_exponents"]),
          "both rational controls")


if __name__ == "__main__":
    inputs = json.loads(Path(__file__).with_name("inputs.json").read_bytes())
    print("Finite certificate")
    controls(inputs)
    heads(inputs)
    print("PASS")
