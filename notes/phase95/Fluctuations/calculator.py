"""Strict finite searches on the original GF-678 inputs, with rank and cost."""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import factorial, isqrt, lcm
import sys


LENGTHS = (8, 12)
TOLERANCE = Q(1, 2)
P = Q(1, 4)
TESTS = ("extreme", "star", "positive")
BITS = 256
DEPTH = 192
UNIT = 10**12


def lists():
    natural = tuple(range(2, 97))
    primes = tuple(b for b in natural if all(b % i for i in range(2, isqrt(b)+1)))
    powers = {a**k for a in range(2, 10) for k in range(2, 7) if a**k <= 96}
    descending = (b for b in reversed(natural) if b not in powers)
    mixed = tuple(b for k in range(1, 17) for b in (1 << k, next(descending)))
    return {"natural": natural, "primes": primes,
            "powers": tuple(sorted(powers)), "mixed": mixed}


# GF-678 §8 source programs, unchanged.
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



def search(box, n, eps, test, bases):
    bases = tuple(bases)
    if (not bases or any(type(b) is not int or b < 2 for b in bases)
            or len(set(bases)) != len(bases)):
        raise ValueError("expected distinct integer bases >= 2")
    trace = []
    for base in bases:
        row = compare(box, base, n, eps, test)
        trace.append(row)
        if row.status != "PASS":
            return row.status, trace
    return "CENSORED", trace


def describe(status, trace):
    last = trace[-1]
    earlier = trace[:-1]
    prev = max((r.base for r in earlier), default="-")
    best = max((-(-r.margin.hi * UNIT // 1) for r in earlier), default="-")
    bounds = "?"
    if last.margin is not None:
        low = last.margin.lo * UNIT // 1
        high = -(-last.margin.hi * UNIT // 1)
        bounds = f"[{low},{high}]"
    j, b = (len(trace), last.base) if status == "FAIL" else ("-", "-")
    passed = len(trace) - int(status != "CENSORED")
    return (f"{status} J={j} b_J={b} passed={passed} stop={len(trace)}/{last.base} "
            f"prev_max={prev} best={last.witness} margin={bounds} earlier_upper={best}")


def report(audit=None):
    lines = [
        "FINITE ONLY | calculator.py | GF-678 sources | instantaneous, i=0..N-1",
        f"N={LENGTHS} eps={TOLERANCE} positive=[0,{P}) fail iff statistic>eps",
        f"scale=2^{BITS} curve_depth={DEPTH} outward signed margin unit=1/{UNIT}",
        "stop=rank/base prev_max excludes stop bits=stop_base/stop_power/max_power_tried",
    ]
    orders = lists()
    for label, order in orders.items():
        lines.append(label + "=" + ",".join(map(str, order)))

    def run(name, box, n, test, label, order):
        status, trace = search(box, n, TOLERANCE, test, order)
        if audit is not None:
            audit(name, box, n, test, label, order, status, trace)
        base = trace[-1].base
        largest = max(row.base for row in trace)
        bits = (base.bit_length(), (base**(n-1)).bit_length(),
                (largest**(n-1)).bit_length())
        lines.append(f"  {label} {n} {test} " + describe(status, trace)
                     + " bits=" + "/".join(map(str, bits)))

    for name, box in inputs():
        lines.append(f"{name} numerator=[{int(box.lo * 2**BITS)},{int(box.hi * 2**BITS)}]")
        for label, order in orders.items():
            for n in LENGTHS:
                for test in TESTS:
                    run(name, box, n, test, label, order)
    for point, n, test, order in (
            (Q(1, 2), 2, "extreme", (2, 3)),
            (Q(1, 2), 2, "star", (2, 3)),
            (Q(1, 8), 4, "positive", (2, 4, 8))):
        lines.append(f"tie x={point} bases=" + ",".join(map(str, order)))
        run("tie", Box(point, point), n, test, "tie", order)
    return ("\n".join(lines) + "\n").encode("ascii")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: calculator.py")
    sys.stdout.buffer.write(report())
