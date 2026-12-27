"""Finite certificates for extreme discrepancy, N=2,3,4. No third-party code."""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def root(n):
    scale = 10**40
    k = isqrt(n * scale**2)
    require(k*k < n * scale**2 < (k+1)**2, "root")
    return F(k, scale), F(k+1, scale)


def atan(inv):
    # The first omitted positive term bounds the remainder.
    def term(k):
        return F(1, (2*k+1)*inv**(2*k+1))
    lo = sum((-1)**k * term(k) for k in range(32))
    return lo, lo + term(32)


def log_integer(n):
    t = F(n-1, n+1)
    lo = sum(2*t**j/j for j in range(1, 160, 2))
    return lo, lo + 2*t**161/(161*(1-t*t))


def boxes():
    e = sum(F(1, factorial(k)) for k in range(41))
    a, b = atan(5)
    c, d = atan(239)
    return {"sqrt2": root(2), "phi": tuple((1+x)/2 for x in root(5)),
            "e": (e, e + F(2, factorial(41))),
            "ln2": log_integer(2), "ln3": log_integer(3),
            "pi": (16*a-4*d, 16*b-4*c)}


def floor(x):
    return x.numerator // x.denominator


def ceiling(x):
    return -floor(-x)


def point(x):
    return x - floor(x)


def dist(x):
    return min(point(x), point(-x))


def discrepancy(box, n, base):
    lo, hi = box
    require(lo <= hi, "reversed enclosure")
    pairs = []
    for j in range(n):
        a, b = lo * base**j, hi * base**j
        require(floor(a) == floor(b), "wrap")
        pairs.append((point(a), point(b)))
    pairs.sort()
    require(all(a[1] <= b[0] for a, b in zip(pairs, pairs[1:])), "order")
    # Sum of the one-sided star discrepancies, bounded by interval endpoints.
    low = max(F(i+1, n)-b for i, (a, b) in enumerate(pairs))
    low += max(a-F(i, n) for i, (a, b) in enumerate(pairs))
    high = max(F(i+1, n)-a for i, (a, b) in enumerate(pairs))
    high += max(b-F(i, n) for i, (a, b) in enumerate(pairs))
    # Independent midpoint check by all circular arcs, including singletons.
    mid = (lo+hi)/2
    ys = [point(mid * base**j) for j in range(n)]
    exact = max(F(sum(point(y-u) <= point(v-u) for y in ys), n)-point(v-u)
                for u in ys for v in ys)
    require(low <= exact <= high, "arc cross-check")
    if n == 2:
        require(exact == 1-dist((base-1)*mid), "two-point identity")
    return low, high


def linear_bound(box, eps):
    # Fourier certificate for M consecutive bases 2,...,M+1.
    r = (1-eps)/4
    eta = r/4
    height = ceiling(8/r**2)
    mid = sum(box)/2
    radius = (box[1]-box[0])/2
    delta = min(dist(q*mid)-q*radius for q in range(1, height+1))
    require(delta > 0, "insufficient precision")
    m = ceiling(1/(2*delta*eta))
    require(1/(2*m*delta) <= eta and 2/(r*height) <= eta, "Fourier budget")
    require(r - 2*eta > 0 and 2*r < 1-eps, "arc slack")
    return height, m+1


def report():
    eps = F(3, 4)
    scale = 10**9
    out = ["finite only | extreme | eps=3/4 | D bounds in units of 1/10^9",
           "x N first_bad lower upper earlier_upper_or_dash"]
    for name, box in boxes().items():
        height, cap = linear_bound(box, eps)
        sharp = ceiling(1/(1-eps))
        out.append(f"{name} N=2 Fourier H={height} cap={cap} sharp_cap={sharp}")
        for n in (2, 3, 4):
            previous = []
            for base in range(2, 1001):
                a, b = discrepancy(box, n, base)
                left, right = floor(scale*a), ceiling(scale*b)
                if left > scale*eps:
                    if n == 2:
                        require(base <= min(sharp, cap), "bound")
                    out.append(f"{name} {n} {base} {left} {right} {max(previous, default='-')}")
                    break
                require(right <= scale*eps, "inconclusive")
                previous.append(right)
            else:
                raise ValueError("search exhausted")
    require(discrepancy((F(1,4), F(1,4)), 2, 2) == (eps, eps), "equality")
    require(discrepancy((F(0), F(0)), 4, 2) == (1, 1), "ties")
    for bad in [(F(1), F(0)), (F(2,5), F(3,5))]:
        try:
            discrepancy(bad, 2, 2)
        except ValueError:
            continue
        raise ValueError("invalid enclosure accepted")
    out.append("18 first failures | equality, ties, reversed and wrapping controls passed")
    return ("\n".join(out)+"\n").encode("ascii")


def check(data, correct):
    require(data == correct, "certificate mismatch")


if __name__ == "__main__":
    result = report()
    try:
        check(result.replace(b"3/4", b"1/4"), result)
    except ValueError:
        pass
    else:
        raise ValueError("corruption accepted")
    if len(sys.argv) != 1:
        require(len(sys.argv) == 3 and sys.argv[1] == "--check", "usage: --check FILE")
        check(Path(sys.argv[2]).read_bytes(), result)
    sys.stdout.buffer.write(result)
