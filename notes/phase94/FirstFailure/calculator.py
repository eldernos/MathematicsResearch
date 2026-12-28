"""Finite first-failure search. Every comparison uses integers or rationals."""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import factorial, isqrt, lcm
import sys


# Fixed before the run. Strata and the Cantor cylinder are deterministic.
CAP = 96
BASES = tuple(range(2, CAP + 1))
LENGTHS = (8, 12)
TOLERANCE = Q(1, 2)
P = Q(1, 4)
TESTS = ("extreme", "star", "positive")
BITS = 256
DEPTH = 192
UNIT = 10**12


@dataclass(frozen=True)
class Box:
    lo: Q
    hi: Q

    def __post_init__(self):
        if type(self.lo) is not Q or type(self.hi) is not Q or self.lo > self.hi:
            raise ValueError("invalid rational enclosure")


def dyadic(lo, hi):
    scale = 1 << BITS
    return Box(Q(lo * scale // 1, scale), Q(-(-hi * scale // 1), scale))


def sqrt_floor(q):
    return isqrt((q.numerator << (2 * BITS)) // q.denominator)


def atan_box(d):
    terms = 80
    value = sum(Q((-1)**j, (2*j + 1) * d**(2*j + 1)) for j in range(terms))
    return Box(value, value + Q(1, (2*terms + 1) * d**(2*terms + 1)))


def inputs():
    scale = 1 << BITS
    for i, r in enumerate((3, 5, 7, 11)):
        # One odd numerator per quarter, with a reproducible interior offset.
        offset = isqrt(r << (2 * (BITS - 2))) % (scale // 4)
        x = Q(i * (scale // 4) + (offset | 1), scale)
        yield f"grid{i}", Box(x, x)
    y = sum(Q(2 * (j.bit_count() % 2), 3**(j+1)) for j in range(DEPTH))
    yield "curve", Box(Q(sqrt_floor(1 + y), scale) - 1,
                       Q(sqrt_floor(1 + y + Q(1, 3**DEPTH)) + 1, scale) - 1)
    root = sqrt_floor(Q(2))
    yield "sqrt2", Box(Q(root, scale), Q(root + 1, scale))
    a, b = atan_box(5), atan_box(239)
    yield "pi", dyadic(16*a.lo - 4*b.hi, 16*a.hi - 4*b.lo)
    value = sum(Q(2, (2*j+1) * 3**(2*j+1)) for j in range(96))
    yield "ln2", dyadic(value, value + Q(2, 193 * 3**193) * Q(9, 8))
    value = sum(Q(1, factorial(j)) for j in range(81))
    yield "e", dyadic(value, value + Q(2, factorial(81)))


def denominators(box, cap):
    """Canonical simple continued fractions. Return None at an ambiguous digit."""
    lo, hi = box.lo, box.hi
    previous, current = 1, 0
    result = set()
    while True:
        digit = lo // 1
        following = digit * current + previous
        if following > cap:
            break
        if digit != hi // 1:
            return None
        result.add(following)
        previous, current = current, following
        if lo == digit:
            if hi != lo:
                return None
            break
        lo, hi = 1 / (hi - digit), 1 / (lo - digit)
    return tuple(sorted(result))


def factors(n):
    if type(n) is not int or n < 2:
        raise ValueError("base below two")
    parts = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            parts.append(d)
            n //= d
        d += 1
    if n > 1:
        parts.append(n)
    return tuple(parts)


@dataclass(frozen=True)
class Evidence:
    status: str
    base: int
    witness: str
    margin: Box | None


def compare(box, base, n, eps, test, p=P):
    """Endpoint labels refer to orbit times. A trailing + means a right limit."""
    if (type(base) is not int or base < 2 or type(n) is not int or n < 1
            or type(eps) is not Q or not 0 < eps < 1 or test not in TESTS
            or type(p) is not Q or not 0 < p < 1):
        raise ValueError("invalid test")
    scale = lcm(box.lo.denominator, box.hi.denominator)
    left, right = int(box.lo * scale), int(box.hi * scale)
    points = []
    undecided = Evidence("UNRESOLVED", base, "-", None)
    for i in range(n):
        wrap, lo = divmod(left, scale)
        last, hi = divmod(right, scale)
        if wrap != last:
            return undecided
        points.append((lo, hi, i))
        left *= base
        right *= base

    if test == "positive":
        if any(lo * p.denominator < scale * p.numerator <= hi * p.denominator
               for lo, hi, _ in points):
            return undecided
        count = sum(hi * p.denominator < scale * p.numerator for _, hi, _ in points)
        lower = upper = Q(count, n) - p
        witness = f"[0,{p})"
    else:
        # For each affine quantity, evaluate at the two input endpoints.
        points.sort()
        if any(a[1] > b[1] for a, b in zip(points, points[1:])):
            return undecided
        plus = [((j+1)*scale - n*lo, (j+1)*scale - n*hi, i)
                for j, (lo, hi, i) in enumerate(points)]
        minus = [(n*lo - j*scale, n*hi - j*scale, i)
                 for j, (lo, hi, i) in enumerate(points)]

        def winner(rows):
            row = max(rows, key=lambda v: (v[0] + v[1], v[0], -v[2]))
            if all(row[0] >= a and row[1] >= b for a, b, _ in rows):
                return row
            return None

        if test == "extreme":
            up, down = winner(plus), winner(minus)
            if up is None or down is None:
                return undecided
            values = (up[0] + down[0], up[1] + down[1])
            witness = f"arc(y{down[2]},y{up[2]}+)"
        else:
            best = winner(plus + minus)
            if best is None:
                return undecided
            values = best[:2]
            witness = f"[0,y{best[2]}+)" if best in plus else f"[y{best[2]},1)"
        lower, upper = (Q(v, n * scale) for v in (min(values), max(values)))
    margin = Box(lower - eps, upper - eps)
    status = "FAIL" if margin.lo > 0 else "PASS" if margin.hi <= 0 else "UNRESOLVED"
    return Evidence(status, base, witness, margin)


def search(box, n, eps, test, bases=BASES, p=P):
    """Return the status and the entire tested prefix, including the stopping base."""
    bases = tuple(bases)
    if not bases or any(b >= c for b, c in zip(bases, bases[1:])):
        raise ValueError("expected nonempty increasing base list")
    trace = []
    for base in bases:
        row = compare(box, base, n, eps, test, p)
        trace.append(row)
        if row.status != "PASS":
            return row.status, trace
    return "CENSORED", trace


def describe(status, trace, cf):
    row = trace[-1]
    earlier = trace[:-1]
    previous = max((-(-r.margin.hi * UNIT // 1) for r in earlier), default="-")
    if row.margin is None:
        bounds = "UNRESOLVED"
    else:
        a, b = row.margin.lo * UNIT // 1, -(-row.margin.hi * UNIT // 1)
        bounds = f"[{a},{b}]"
    detail = (f"{status} through={row.base} best={row.witness} "
              f"margin={bounds} earlier_max_upper={previous}")
    if status != "FAIL":
        return detail + " F=-"
    parts = factors(row.base)
    match = "UNRESOLVED" if cf is None else f"{int(row.base in cf)},{int(row.base-1 in cf)}"
    return (detail + f" F={row.base} prime={int(len(parts) == 1)} "
            + "factors=" + "*".join(map(str, parts)) + f" cf(F,F-1)={match}")


def report(audit=None):
    lines = [
        "FINITE ONLY | instantaneous | y_i=frac(b^i*x), 0<=i<N | half-open",
        f"N={LENGTHS} eps={TOLERANCE} positive=[0,{P}) fail iff statistic>eps",
        f"cap={CAP} scale=2^{BITS} curve_depth={DEPTH} signed margin units=1/{UNIT}",
        "bases=" + ",".join(map(str, BASES)),
    ]
    for name, box in inputs():
        cf = denominators(box, CAP)
        digits = "UNRESOLVED" if cf is None else ",".join(map(str, cf))
        lines.append(f"{name} numerator=[{int(box.lo * 2**BITS)},"
                     f"{int(box.hi * 2**BITS)}] cf={digits}")
        for n in LENGTHS:
            for test in TESTS:
                status, trace = search(box, n, TOLERANCE, test)
                if audit is not None:
                    audit(name, box, n, test, status, trace, cf)
                lines.append(f"  {n} {test} " + describe(status, trace, cf))
    return ("\n".join(lines) + "\n").encode("ascii")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: calculator.py")
    sys.stdout.buffer.write(report())
