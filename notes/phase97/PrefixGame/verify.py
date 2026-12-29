"""Finite checks for the prefix game. All bounds are rational."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(why, check, *args):
    try:
        check(*args)
    except ValueError as exc:
        require(str(exc) == why, "wrong rejection")
        return
    raise ValueError("corruption accepted: " + why)


def series(x):
    """For 1 <= x <= 2 use 18 terms of twice the atanh series."""
    require(1 <= x <= 2, "log reduction")
    z = F(x - 1, x + 1)
    z2 = z * z
    power = z
    lo = F(0)
    for odd in range(1, 36, 2):
        lo += F(2 * power, odd)
        power *= z2
    return lo, lo + F(2 * power, 37 * (1 - z2))


LN2 = series(F(2))


@cache
def log_bounds(x):
    require(x > 0, "log domain")
    if x < 1:
        lo, hi = log_bounds(F(1, x))
        return -hi, -lo
    n = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << n:
        n -= 1
    lo, hi = series(F(x, 1 << n))
    return lo + n * LN2[0], hi + n * LN2[1]


def kl(q, p):
    require(0 < p < q < 1, "interior pair")
    a = log_bounds(F(q, p))
    b = log_bounds(F(1 - q, 1 - p))
    return tuple(q * x + (1 - q) * y for x, y in zip(a, b))


def entropy(e):
    """Bisect the derivative, then bound the minimum by a tangent."""
    left, right = F(0), 1 - e
    for _ in range(28):
        p = (left + right) * F(1, 2)
        q = p + e
        a, b = log_bounds(F(q * (1 - p), p * (1 - q)))
        slope = F(e, p * (1 - p))
        if b < slope:
            left = p
        elif a > slope:
            right = p
        else:
            raise ValueError("uncertain derivative")
    lo, hi = kl(q, p)
    lower = lo - (right - left) * max(abs(a - slope), abs(b - slope))
    require(0 < lower <= hi and hi - lower < F(1, 10**7), "tangent")
    return lower, hi


def ratio(e, r, bounds):
    require(0 < e < r <= 1, "impossible displacement")
    if r == 1:
        return F(1)
    lower = F(r * r * bounds[F(e, r)][0], bounds[e][1])
    require(lower > 1, "entropy contraction")
    return lower


def check_entropy():
    bounds = {F(i, 64): entropy(F(i, 64)) for i in range(1, 64)}
    pairs = 0
    for e in bounds:
        for d in bounds:
            if e <= d:
                r = F(e, d)
                require(ratio(e, r, bounds) >= 1, "ratio")
                pairs += 1
    reject("impossible displacement", ratio, F(1, 3), F(1, 4), bounds)
    reject("impossible displacement", ratio, F(1, 3), F(1, 3), bounds)
    broken = dict(bounds)
    broken[F(1, 2)] = bounds[F(1, 4)]
    reject("entropy contraction", ratio, F(1, 4), F(1, 2), broken)
    return bounds, pairs


def transfer(q, power, g, j, bound):
    """Count every mesh residue. Singleton tests imply the subset bound."""
    hits = [0] * (q * g)
    for i in range(j * power * g, (j + 1) * power * g):
        hits[i % (q * g)] += 1
    periods, rem = divmod(power, q)
    require(sum(hits) == power * g, "total length")
    require(hits.count(periods) == (q - rem) * g, "low multiplicity")
    require(hits.count(periods + 1) == rem * g, "high multiplicity")
    require(F(max(hits) * q, power) <= bound, "density")
    return hits


def check_density():
    count = 0
    for m in range(7):
        q = 1 << m
        for b in range(2, 10):
            for s in range(4):
                power = b**s
                for g in (1, 3, 5):
                    for j in range(q):
                        transfer(q, power, g, j, 1 + F(q, power))
                        count += 1
    require(transfer(2, 3, 1, 0, F(4, 3)) == [2, 1], "half cell")
    reject("density", transfer, 2, 3, 1, 0, F(1))
    return count


def cut(q, b, s):
    require(b**s >= q and (s == 0 or b**(s - 1) < q), "seam")


def precision(m, b, i, w):
    require(F(b**i, 1 << m) < w, "insufficient prefix")


def certified(j, m, power, p):
    low = F(j * power, 1 << m)
    high = low + F(power, 1 << m)
    n = int(low)
    return n < low and high < n + p


def check_seams():
    count = 0
    for m in range(13):
        for b in range(2, 12):
            q = 1 << m
            s = 0
            while b**s < q:
                s += 1
            cut(q, b, s)
            count += 1
    reject("seam", cut, 32, 3, 3)
    reject("seam", cut, 32, 2, 6)
    precision(10, 3, 4, F(1, 10))
    reject("insufficient prefix", precision, 9, 3, 4, F(1, 10))
    reject("insufficient prefix", precision, 8, 2, 4, F(1, 16))
    require(not certified(5, 4, 3, F(1, 2)), "wrap")
    require(not certified(1, 4, 4, F(1, 2)), "right tie")
    require(not certified(4, 4, 4, F(1, 2)), "zero tie")
    require(certified(6, 4, 3, F(1, 2)), "interior")
    # Check each cylinder against every translated target meeting the image.
    for m in range(1, 8):
        for power in (2, 3, 5, 9, 16):
            for j in range(1 << m):
                for p in (F(1, 3), F(1, 2), F(7, 8)):
                    a, c = j * power, (j + 1) * power
                    good = any((n << m) < a and c < (n + p) * (1 << m)
                               for n in range(power))
                    require(certified(j, m, power, p) == good, "wrap test")
    return count


def tradeoff(h, rate, beta, bounds):
    p, u, v, r = F(1, 3), F(2, 3), F(13, 25), F(1, 2)
    e, d = F(1, 4), F(1, 2000)
    require(r * u + (1 - r) * v - 2 * d > p + e, "mean")
    a = r * kl(u, p)[1]
    back = (1 - r) * kl(v, p)[1]
    retained = r * kl(u - 2 * d, p)[0]
    require(a + back < beta, "shell")
    require(r * beta < h, "visible cost")
    require(back < rate and beta - retained < rate, "list cap")
    require(h + rate < bounds[e][0], "strict saving")


def run():
    bounds, pairs = check_entropy()
    cells = check_density()
    seams = check_seams()
    h, rate, beta = F(2, 25), F(1, 25), F(77, 500)
    tradeoff(h, rate, beta, bounds)
    reject("visible cost", tradeoff, F(3, 40), rate, beta, bounds)
    reject("list cap", tradeoff, h, F(3, 100), beta, bounds)
    reject("shell", tradeoff, h, rate, F(3, 20), bounds)
    return (
        f"KL minima {len(bounds)} on denominator 64, ordered pairs {pairs}\n"
        f"Density transfers {cells}, minimal cuts {seams}, wrap tests passed\n"
        "List witness in thousandths of a nat: h=80, rate=40, shell=154\n"
        "Rejected impossible displacements, corrupt KL, false independence,\n"
        "broken seams, insufficient precision, visible cost, list cap and shell\n"
    ).encode("ascii")


if __name__ == "__main__":
    output = run()
    if len(sys.argv) > 2:
        raise ValueError("expected at most one transcript")
    if len(sys.argv) == 2 and Path(sys.argv[1]).read_bytes() != output:
        raise ValueError("transcript mismatch")
    sys.stdout.buffer.write(output)
