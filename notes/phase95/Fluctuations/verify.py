"""Check every prefix independently, then require the exact LF transcript."""

from fractions import Fraction as Q
from math import factorial, lcm
from pathlib import Path
import runpy
import sys


HERE = Path(__file__).resolve().parent
calc = runpy.run_path(str(HERE / "calculator.py"))
S = 2**256
HALF = Q(1, 2)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def odd_series(d, sign):
    t = sum(Q(sign**k, (2*k+1)*d**(2*k+1)) for k in range(160))
    err = Q(2, 321*d**321)
    return t-err, t+err


def check_sources():
    raw = list(calc["inputs"]())
    boxes = dict(raw)
    require(len(raw) == len(boxes) == 9, "source count")
    for name, box in raw:
        require((S*box.lo).denominator == (S*box.hi).denominator == 1
                and 0 <= S*(box.hi-box.lo) <= 1, "dyadic box")
    for i, r in enumerate([3, 5, 7, 11]):
        box = boxes[f"grid{i}"]
        z = box.lo*S - i*(S//4)
        w = z + (1 if r == 3 else 2 if r < 9 else 3)*(S//4)
        require(box.lo == box.hi and 0 <= z < S//4 and z % 2 == 1
                and (w-1)**2 <= r*(S//4)**2 < (w+1)**2, "grid offset")
    root = boxes["sqrt2"]
    require(root.lo**2 <= 2 <= root.hi**2, "root enclosure")
    digits = "0"
    while len(digits) < 192:
        digits += "".join("2" if c == "0" else "0" for c in digits)
    v = int(digits[:192], 3)
    curve = boxes["curve"]
    require((1+curve.lo)**2 <= 1+Q(v, 3**192)
            and 1+Q(v+1, 3**192) <= (1+curve.hi)**2, "Cantor image")
    for name, d, e, sign, factor in (("pi", 2, 3, -1, 4), ("ln2", 5, 7, 1, 2)):
        a, b = odd_series(d, sign), odd_series(e, sign)
        require(boxes[name].lo <= factor*(a[0]+b[0])
                and factor*(a[1]+b[1]) <= boxes[name].hi, "series enclosure")
    tail = Q(1)
    for k in range(100, 0, -1):
        tail = 1 + tail/k
    require(boxes["e"].lo <= tail < tail+Q(2, factorial(101)) <= boxes["e"].hi,
            "factorial enclosure")
    return boxes


def orders():
    natural = tuple(range(2, 97))
    composites = {i*j for i in natural for j in natural}
    powers = set()
    for i in natural:
        v = i*i
        while v <= 96:
            powers.add(v)
            v *= i
    mixed = []
    for b in range(96, 1, -1):
        if b not in powers and len(mixed) < 32:
            mixed.extend((2**(1+len(mixed)//2), b))
    return {"natural": natural, "primes": tuple(sorted(set(natural)-composites)),
            "powers": tuple(sorted(powers)), "mixed": tuple(mixed)}


def margin(points, d, kind):
    # Work in units 1/(N*d). Test all closed directed spans by direct counts.
    n = len(points)
    if kind == "positive":
        return Q(sum(4*x < d for x in points), n) - Q(3, 4)
    if kind == "star":
        score = max(max(sum(x <= z for x in points)*d-n*z,
                        n*z-sum(x < z for x in points)*d) for z in points)
    else:
        score = 0
        for start in points:
            gaps = [(x-start) % d for x in points]
            for span in gaps:
                score = max(score, d*sum(g <= span for g in gaps)-n*span)
    return Q(score, n*d) - HALF


def check_trial(box, base, n, kind, row):
    d = lcm(box.lo.denominator, box.hi.denominator)
    powers = [pow(base, i) for i in range(n)]
    left = [divmod(int(d*box.lo)*v, d) for v in powers]
    right = [divmod(int(d*box.hi)*v, d) for v in powers]
    require(all(l[0] == h[0] for l, h in zip(left, right)), "wrap")
    a, b = [l[1] for l in left], [h[1] for h in right]
    if kind == "positive":
        require(all((4*x < d) == (4*y < d) for x, y in zip(a, b)), "boundary")
    else:
        require(all((a[i]-a[j])*(b[i]-b[j]) >= 0
                    for i in range(n) for j in range(i)), "order change")
    u, v = margin(a, d, kind), margin(b, d, kind)
    mid = margin([x+y for x, y in zip(a, b)], 2*d, kind)
    require(2*mid == u+v, "nonaffine maximum")
    require(row.base == base and row.margin is not None
            and (row.margin.lo, row.margin.hi) == (min(u, v), max(u, v)), "margin")
    status = "PASS" if max(u, v) <= 0 else "FAIL" if min(u, v) > 0 else "UNRESOLVED"
    require(row.status == status, "strict comparison")
    return status


def checked_report():
    boxes = check_sources()
    tests = ("extreme", "star", "positive")
    protocol = [(name, box, n, t, key, bases)
                for name, box in boxes.items() for key, bases in orders().items()
                for n in (8, 12) for t in tests]
    Box = calc["Box"]
    half = Box(HALF, HALF)
    eighth = Box(Q(1, 8), Q(1, 8))
    protocol.extend([("tie", half, 2, t, "tie", (2, 3)) for t in tests[:2]])
    protocol.append(("tie", eighth, 4, "positive", "tie", (2, 4, 8)))
    protocol.reverse()

    def audit(name, box, n, kind, label, bases, status, trace):
        require(protocol.pop() == (name, box, n, kind, label, bases), "protocol")
        require(1 <= len(trace) <= len(bases), "prefix length")
        for j, row in enumerate(trace):
            current = check_trial(box, bases[j], n, kind, row)
            if j+1 < len(trace):
                require(current == "PASS", "skipped stop")
        if current == "PASS":
            require(len(trace) == len(bases), "premature censoring")
            current = "CENSORED"
        require(status == current, "stop status")
        if name == "tie":
            require(any(r.margin.hi == 0 for r in trace), "missing tie")

    data = calc["report"](audit)
    require(not protocol, "incomplete protocol")
    search = calc["search"]
    for bad in ((), (2, 2), (2, 1), (True, 3)):
        try:
            search(half, 2, HALF, "star", bad)
        except ValueError:
            continue
        raise ValueError("invalid list accepted")
    for box, kind in ((Box(Q(1, 5), Q(1, 4)), "positive"),
                      (Box(Q(1, 3), HALF), "extreme"),
                      (Box(Q(1, 5), Q(3, 10)), "star")):
        status, rows = search(box, 2, HALF, kind, (2, 3))
        require(status == "UNRESOLVED" and len(rows) == 1, "unsafe continuation")
    return data


if __name__ == "__main__":
    target = HERE / "expected.txt"
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        target = Path(sys.argv[2])
    elif len(sys.argv) != 1:
        raise SystemExit("usage: verify.py [--check FILE]")
    result = checked_report()
    if target.read_bytes() != result:
        raise SystemExit("transcript mismatch")
    sys.stdout.buffer.write(result)
