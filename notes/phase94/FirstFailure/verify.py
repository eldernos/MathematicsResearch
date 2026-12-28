"""Independent finite controls and byte replay. Works under -I and -O."""

from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, lcm, prod
from pathlib import Path
import ast
import sys


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("bounded_calculator", HERE / "calculator.py")
c = module_from_spec(SPEC)
sys.modules[SPEC.name] = c
SPEC.loader.exec_module(c)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reject(action, message):
    try:
        action()
    except ValueError as error:
        require(str(error) == message, "unexpected rejection")
    else:
        raise ValueError("accepted corruption: " + message)


def syntax():
    for filename in ("calculator.py", "verify.py"):
        for node in ast.walk(ast.parse((HERE / filename).read_bytes())):
            require(not isinstance(node, ast.Assert), "assert check")
            if isinstance(node, ast.Constant):
                require(type(node.value) not in (float, complex), "inexact literal")
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                require(node.func.id != "float", "inexact conversion")


def enclosures():
    cases = dict(c.inputs())
    require(tuple(cases) == ("grid0", "grid1", "grid2", "grid3", "curve",
                            "sqrt2", "pi", "ln2", "e"), "sample roster")
    scale = 2**256
    for name, box in cases.items():
        require(0 <= box.hi - box.lo <= Q(2, scale), "precision")
        for value in (box.lo, box.hi):
            require(scale % value.denominator == 0, "dyadic precision")
    for i, radicand in enumerate((3, 5, 7, 11)):
        box = cases[f"grid{i}"]
        require(box.lo == box.hi and box.lo.denominator == scale
                and box.lo * 4 // 1 == i, "stratum")
        root = (1, 2, 2, 3)[i]
        odd = box.lo.numerator % (scale // 4) + root * (scale // 4)
        require((odd-1)**2 <= radicand * (scale // 4)**2 < (odd+1)**2, "offset")
    y = 0
    for j in range(192):
        y = 3*y + 2*(bin(j).count("1") % 2)
    curve = cases["curve"]
    require((1 + curve.lo)**2 <= 1 + Q(y, 3**192)
            and (1 + curve.hi)**2 >= 1 + Q(y+1, 3**192), "curve enclosure")
    root = cases["sqrt2"]
    require(0 < root.lo and root.lo**2 < 2 < root.hi**2, "sqrt enclosure")
    # atan(1/2)+atan(1/3) and atanh(1/5)+atanh(1/7) give independent splits.
    for name, sign, ds, multiplier in (("pi", -1, (2, 3), 4), ("ln2", 1, (5, 7), 2)):
        lower = sum(Q(multiplier * sign**j, (2*j+1) * d**(2*j+1))
                    for d in ds for j in range(160))
        upper = lower + sum(Q(2 * multiplier, 321 * d**321) for d in ds)
        require(cases[name].lo <= lower < upper <= cases[name].hi, name + " enclosure")
    e = Q(1)
    for i in reversed(range(1, 101)):
        e = 1 + e / i
    require(cases["e"].lo <= e < e + Q(2, factorial(101)) <= cases["e"].hi,
            "e enclosure")


def convergents(value):
    num, den = value.as_integer_ratio()
    digits = []
    result = set()
    while den:
        a, rem = divmod(num, den)
        digits.append(a)
        v = Q(a)
        for digit in reversed(digits[:-1]):
            v = digit + 1 / v
        if v.denominator > 96:
            break
        result.add(v.denominator)
        num, den = den, rem
    return tuple(sorted(result))


def brute(x, b, n, test):
    """Enumerate all oriented spans by rank, independently of CDF extrema."""
    d = x.denominator
    ys = [x.numerator * pow(b, i, d) % d for i in range(n)]
    z = sorted(ys)
    if test == "positive":
        return Q(sum(4*v < d for v in ys), n) - Q(1, 4), {"[0,1/4)"}
    candidates = {}
    if test == "star":
        for i, y in enumerate(ys):
            candidates[f"[0,y{i}+)"] = d * sum(t <= y for t in z) - n*y
            candidates[f"[y{i},1)"] = n*y - d * sum(t < y for t in z)
    else:
        for i, y in enumerate(ys):
            distances = sorted((t-y) % d for t in z)
            counts = {v: k for k, v in enumerate(distances, 1)}
            for j, t in enumerate(ys):
                length = (t-y) % d
                candidates[f"arc(y{i},y{j}+)"] = d * counts[length] - n*length
    peak = max(candidates.values())
    return Q(peak, n*d), {k for k, v in candidates.items() if v == peak}


def audit(name, box, n, test, status, trace, cf):
    require(cf == convergents(box.lo) == convergents(box.hi), "CF digits")
    require([r.base for r in trace] == list(range(2, trace[-1].base + 1)), "prefix")
    for r in trace:
        edges = []
        for x in (box.lo, box.hi):
            statistic, winners = brute(x, r.base, n, test)
            require(r.witness in winners, "wrong maximizing interval")
            edges.append(statistic - Q(1, 2))
        require(r.margin == c.Box(min(edges), max(edges)), "endpoint margin")
        require(r.status == ("FAIL" if min(edges) > 0 else "PASS")
                and (min(edges) > 0 or max(edges) <= 0), "undecided sign")
    require(all(r.status == "PASS" for r in trace[:-1]), "skipped failure")
    b = trace[-1].base
    if status == "FAIL":
        require(trace[-1].status == "FAIL", "false failure")
        parts = c.factors(b)
        require(prod(parts) == b and all(k > 1 and all(k % j for j in range(2, k))
                                         for k in parts), "factorization")
    else:
        require(status == "CENSORED" and b == 96 and trace[-1].status == "PASS",
                "false censor")


def pairs():
    # All three samples in [0,1/2) exactly when the excess exceeds 1/4.
    for b, d, target in ((4, 16, Q(1, 16)), (6, 9, Q(25, 648)),
                         (6, 8, Q(1, 32)), (8, 11, Q(271, 7744))):
        steps = {1, b, b*b, d, d*d}
        grid = 2 * lcm(*steps)
        total = sum(all(2*(v*t % grid) < grid for v in steps) for t in range(grid))
        require(Q(total, grid) == target, "joint grid")
        breaks = sorted({Q(i, 2*v) for v in steps for i in range(2*v + 1)})
        mass = Q(0)
        for left, right in zip(breaks, breaks[1:]):
            x = (left + right) / 2
            if all((x*v) % 1 < Q(1, 2) for v in steps):
                mass += right-left
        require(mass == target, "joint breakpoints")


def controls():
    require(c.BASES == tuple(range(2, 97)) and c.CAP == 96 and c.BITS == 256
            and c.DEPTH == 192 and c.LENGTHS == (8, 12) and c.UNIT == 10**12
            and c.TESTS == ("extreme", "star", "positive")
            and c.TOLERANCE == Q(1, 2) and c.P == Q(1, 4), "changed protocol")
    z, h = Q(0), Q(1, 2)
    exact = c.Box(h, h)
    require(c.search(exact, 2, h, "extreme", (2,))[0] == "CENSORED", "equality")
    require(c.search(exact, 2, h, "extreme", (2, 3))[1][-1].base == 3, "first hit")
    require(c.compare(exact, 2, 2, h, "positive", h).margin.lo == -h, "half-open")
    require(c.compare(c.Box(z, z), 3, 4, h, "extreme").margin.lo == h, "ties")
    require(c.compare(c.Box(Q(1, 8), Q(1, 4)), 2, 2, Q(4, 5), "extreme").status
            == "UNRESOLVED", "uncertain margin")
    state, trace = c.search(c.Box(h-Q(1, 100), h), 2, h, "extreme", (2, 3))
    require(state == "UNRESOLVED" and len(trace) == 1, "unresolved wrap")
    require(c.denominators(c.Box(Q(1, 3), h), 96) is None, "uncertain continued fraction")
    reject(lambda: c.Box(h, z), "invalid rational enclosure")
    reject(lambda: c.search(exact, 2, h, "star", (3, 2)), "expected nonempty increasing base list")
    sample = c.Box(Q(1, 3), Q(1, 3))
    bad = c.Evidence("FAIL", 2, "arc(y0,y1+)", c.Box(z, z))
    reject(lambda: audit("control", sample, 2, "extreme", "FAIL", [bad], (1, 3)),
           "endpoint margin")
    reject(lambda: audit("control", sample, 2, "extreme", "FAIL", [bad], (1,)),
           "CF digits")


def match(actual, expected):
    require(actual == expected, "transcript mismatch")


def main(args):
    if args and (len(args) != 2 or args[0] != "--check"):
        raise ValueError("usage: verify.py [--check expected.txt]")
    path = Path(args[1]) if args else HERE / "expected.txt"
    syntax()
    enclosures()
    pairs()
    controls()
    data = c.report(audit)
    reject(lambda: match(data, data[:-1] + b"!"), "transcript mismatch")
    match(data, path.read_bytes())
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
