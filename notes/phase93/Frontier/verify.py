"""Finite checks for Phase 93 A1. All inputs below are integers or rationals."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import ceil, factorial
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rejects(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise RuntimeError("corrupted input accepted")


def log_bounds(x, terms=80):
    require(x > 0 and terms > 0, "log domain")
    u = (x - 1) / (x + 1)
    approximation = 2 * sum(u**k / k for k in range(1, 2 * terms, 2))
    odd = 2 * terms + 1
    error = 2 * abs(u)**odd / (odd * (1 - u*u))
    return approximation - error, approximation + error


def entropy(e, p):
    q = p + e
    require(0 < p < q < 1, "entropy domain")
    a, b = log_bounds(q/p)
    c, d = log_bounds((1-q)/(1-p))
    correction = e/(p*(1-p))
    return (q*a+(1-q)*c, q*b+(1-q)*d, a-d-correction, b-c-correction)


def bracket(e, left, right):
    require(0 < left < right < 1-e, "bracket domain")
    lower, upper, dl, du = entropy(e, left)
    _, other, dr, _ = entropy(e, right)
    require(du < 0 < dr, "derivative signs")
    lower += dl * (right-left)
    upper = min(upper, other)
    midpoint = (1-e)/2
    trial, trial_hi, _, slope = entropy(e, midpoint)
    a, b = log_bounds((1+e)/(1-e))
    require(e*a <= trial_hi and trial <= e*b, "midpoint evaluation")
    require(midpoint < left and slope < 0, "false stationarity")
    require(2*e*e < lower < upper < trial, "minimum bounds")
    return lower, upper


def series():
    # Through degree 7 in the inverse. Divide t by exp(t)-1 first.
    def multiply(a, b):
        return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(8)]

    reciprocal = [Q(1)]
    for j in range(1, 9):
        reciprocal.append(-sum(reciprocal[j-i]/factorial(i+1)
                               for i in range(1, j+1)))
    p = [-x for x in reciprocal[1:]]
    variance = [x-y for x, y in zip(p, multiply(p, p))]
    shift = [Q(0)] + variance[:-1]
    inverse = [Q(0)] * 8
    for j in range(1, 8):
        composed = [Q(0)] * 8
        for coefficient in reversed(shift):
            composed = multiply(composed, inverse)
            composed[0] += coefficient
        inverse[j] = (int(j == 1)-composed[j])/shift[1]
    result = [v/(i+1) for i, v in enumerate(inverse)]
    require(result == [0, 2, 0, Q(4, 9), 0, Q(32, 135), 0, Q(7072, 42525)],
            "inverse series")
    return " ".join(str(x) for x in result[1::2])


def discrepancies(xs):
    require(xs and all(0 <= x < 1 for x in xs), "sample domain")
    zs = sorted(xs)
    a = max(Q(i+1, len(zs))-z for i, z in enumerate(zs))
    b = max(z-Q(i, len(zs)) for i, z in enumerate(zs))
    return a+b, max(a, b)


def arc_controls(closed=False):
    size = 5
    cases = 0
    for n in range(1, 5):
        for xs in combinations_with_replacement(range(size), n):
            # Evaluate the value and the symbolic right limit at each grid cut.
            cuts = [(x, after) for x in range(size) for after in (0, 1)]
            values = [Q(sum(y < x or (after and y == x) for y in xs), n)
                      - Q(x, size) for x, after in cuts]
            extreme, star = discrepancies([Q(x, size) for x in xs])
            require((extreme, star) == (max(values)-min(values), max(map(abs, values))),
                    "rank limits")
            for a, length in product(range(size), range(size+1)):
                end = (a+length) % size
                count = sum((x-a) % size < length for x in xs)
                complement = sum((x-end) % size < size-length+int(closed) for x in xs)
                require(count+complement == n, "complement ownership")
                ordinary = sum(a <= x < end for x in xs)
                if a+length >= size:
                    ordinary = n-sum(end <= x < a for x in xs)
                require(count == ordinary, "wrapped membership")
                require(Q(count, n)-Q(length, size) <= extreme, "arc excess")
                cases += 1
    return cases


def witness(tolerance):
    ranges = []
    for n in (5, 6, 7):
        errors = [discrepancies([Q(pow(b, i, 21), 21) for i in range(n)])
                  for b in (2, 3, 4)]
        if n == 6:
            require(errors == [(Q(5, 14), Q(13, 42)), (Q(13, 42), Q(11, 42)),
                               (Q(4, 7), Q(10, 21))], "six starts")
        else:
            require(errors[0][1] == {5: Q(44, 105), 7: Q(8, 21)}[n], "neighbors")
        require(all(any(x > tolerance for x in row) for row in zip(*errors)),
                "censored witness")
        ranges.append(tuple(next(i+1 for i, x in enumerate(row) if x > tolerance)
                            for row in zip(*errors)))
    require(ranges == [(1, 1), (3, 3), (1, 1)], "equality witness")
    require(discrepancies([Q(1, 2)]) == (1, Q(1, 2)), "star obstruction")


def block_tail(b, k, onset, g=16, cutoff=16, e=Q(1, 2), d=Q(1, 4)):
    require(2 <= b < cutoff and k >= 1 and onset >= 1, "block inputs")
    require(0 < d < e < 1 and Q(2, g)+Q(2, cutoff) <= e-d, "grid slack")
    h = b**k
    require(h >= cutoff > b**(k-1), "minimal width")
    for start, length in product(range(g), range(1, g)):
        left, right = Q(start, g), Q(start+length, g)
        cells = {a % h for a in range(int(h*left), ceil(h*right))}
        # Independently intersect the lifted arc with the two copies of each cell.
        actual = {a % h for a in range(2*h)
                  if a*g < (start+length)*h and (a+1)*g > start*h}
        require(cells == actual and Q(len(cells), h) <= right-left+Q(2, h),
                "grid cover")
    ratio = 1/(1+2*d*d)
    for n in range(1, 3*k+1):
        classes = [range(r, n, k) for r in range(k)]
        require(sum(map(len, classes)) == n and min(map(len, classes)) == n//k,
                "class sizes")
        for starts in classes:
            used = {i+j for i in starts for j in range(k)}
            require(len(used) == k*len(starts), "overlapping digits")
    # Direct sum over one complete period starting at L, then repeat.
    direct = g*g*k*sum(ratio**(m//k) for m in range(onset, onset+k))/(1-ratio)
    bound = g*g*k*k*ratio**(onset//k)/(1-ratio)
    require(direct <= bound and (direct == bound) == (onset % k == 0), "tail")
    return bound


def independent_blocks():
    # Enumerate every binary cylinder for four starts of width two.
    counts = [[0]*4 for _ in range(4)]
    adjacent = 0
    for digits in product(range(2), repeat=5):
        blocks = [2*digits[i]+digits[i+1] for i in range(4)]
        counts[blocks[0]][blocks[2]] += 1
        adjacent += int(blocks[0] == blocks[1] == 0)
    require(counts == [[2]*4 for _ in range(4)] and adjacent == 4, "block law")


def transcript():
    lines = ["A1 finite certificate"]
    for e, i in [(Q(1, 10), 466), (Q(1, 2), 324), (Q(3, 4), 210)]:
        l, r = Q(i, 1000), Q(i+1, 1000)
        lo, hi = bracket(e, l, r)
        lines.append(f"e={e} p in ({l},{r}) 10^6 I in ({int(lo*10**6)},{ceil(hi*10**6)})")
    lines.append("I coefficients 2,4,6,8: " + series())
    lines.append(f"half-open arc checks: {arc_controls()}")
    witness(Q(5, 14))
    lines.append("x=1/21 e=5/14 N=5,6,7 B=S=1,3,1; singleton 1/2 D=1 D*=1/2")
    independent_blocks()
    for b, k in [(2, 4), (3, 3), (4, 2), (15, 2)]:
        bound = block_tail(b, k, 13)
        lines.append(f"g=b0=16 d=1/4 L=13 b={b} k={k} tail<={bound}")
    small = sum(block_tail(b, 4 if b == 2 else 3 if b == 3 else 2, 1024)
                for b in range(2, 16))
    require(small < Q(1, 10**8), "small base budget")
    lines.append("g=b0=16 e=1/2 d=1/4 L=1024 sum over b=2..15 < 1/10^8")
    tiny = Q(1, 10**9)
    require(Q(2, 8*10**9)*2 == tiny/2, "tiny tolerance grid")
    rejects(bracket, Q(1, 2), Q(249, 1000), Q(251, 1000))
    rejects(entropy, Q(1, 2), Q(1, 2))
    rejects(arc_controls, True)
    rejects(witness, Q(5, 14)-tiny)
    rejects(block_tail, 2, 3, 13)
    rejects(block_tail, 3, 3, 13, 15)
    lines.append("rejected: false minimizer, endpoint, closed cut, shifted pass, short block, coarse grid")
    return ("\n".join(lines)+"\n").encode("ascii")


if __name__ == "__main__":
    require(len(sys.argv) <= 2, "usage: verify.py [transcript]")
    output = transcript()
    if len(sys.argv) == 2:
        require(Path(sys.argv[1]).read_bytes() == output, "changed transcript")
    sys.stdout.buffer.write(output)
