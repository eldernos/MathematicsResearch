"""Replay the finite certificates and regenerate the exact plot data in memory."""
import itertools
import json
import sys
from fractions import Fraction as Q
from math import ceil, factorial, floor, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import calculator as calc
import oracle


FIRST, LAST, CAP = 4, 24, 48
EPS = Q(1, 4)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rejected(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise ValueError("invalid input accepted")


def log_box(x, m=44):
    w = (x - 1) / (x + 1)
    value = sum(2*w**i / i for i in range(1, 2*m, 2))
    tail = 2*abs(w)**(2*m+1) / ((2*m+1)*(1-w*w))
    return value - tail, value + tail


def atan_box(d, m=108):
    value = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(m))
    return value, value + Q(1, (2*m+1)*d**(2*m+1))


def exp_box(x, m):
    require(0 <= x < m+2, "bad exponential input")
    value = sum((x**i)/factorial(i) for i in range(m+1))
    return value, value + x**(m+1)/factorial(m+1)/(1-x/(m+2))


def intersect(left, right):
    a, b = max(left[0], right[0]), min(left[1], right[1])
    require(a < b and b-a < Q(1, 2**190), "enclosures disagree or too wide")
    return a, b


def constants():
    a, b = atan_box(5)
    c, d = atan_box(239)
    g, h = atan_box(2)
    i, j = atan_box(3)
    yield "pi", intersect((16*a-4*d, 16*b-4*c), (4*(g+i), 4*(h+j)))

    # ln(2) = sum 1/(k*2^k)
    l = sum(Q(1, k*2**k) for k in range(1, 201))
    yield "ln2", intersect(log_box(Q(2), 70), (l, l+Q(1, 201*2**200)))

    v = sum(Q((-1)**k, factorial(k)) for k in range(60))
    yield "e", intersect(exp_box(Q(1), 60), (1/(v+Q(1, factorial(60))), 1/v))

    scale = 2**200
    z = isqrt(2*scale**2)
    p, q = 1, 1
    for _ in range(90):
        p, q = p+2*q, p+q
    require(p*p-2*q*q == -1, "Pell identity")
    yield "sqrt2", intersect((Q(z, scale), Q(z+1, scale)), (Q(p, q), Q(2*q, p)))


def controls():
    yield "rational", (Q(1, 21),)*2
    word = "00010111"
    require(len({(word*2)[k:k+3] for k in range(8)}) == 8, "de Bruijn")
    yield "deBruijn", (Q(int(word, 2), 255),)*2
    digits = "".join(map(str, range(1, 51)))
    yield "Champernowne10", (Q(int(digits), 10**len(digits)),
                             Q(int(digits)+1, 10**len(digits)))
    # Prescribe a cylinder, without evaluating the infinite B1 search.
    bits = "".join(format(i**3, "b") for i in range(1, 40))[:192]
    require(len(bits) == 192, "prefix")
    yield "B1prefix", (Q(int(bits, 2), 2**192), Q(int(bits, 2)+1, 2**192))
    partial = sum(Q(2, m*3**m) for m in range(1, 202, 2))
    yield "LS85-W0", (partial, partial+Q(1, 202*3**201))
    yield from constants()


def rate():
    # Bisect the derivative for this one tolerance. An unresolved sign fails.
    def derivative(p):
        q = p + EPS
        return tuple(t-EPS/(p*(1-p)) for t in log_box(q*(1-p)/(p*(1-q))))

    l, r = Q(1, 4), Q(1, 2)
    require(derivative(l)[1] < 0 < derivative(r)[0], "initial bracket")
    for _ in range(28):
        p = (l+r)/2
        a, b = derivative(p)
        require(a > 0 or b < 0, "uncertain sign")
        if a > 0:
            r = p
        else:
            l = p
    q = l+EPS
    value = [q*a+(1-q)*b for a, b in zip(log_box(q/l), log_box((1-q)/(1-l)))]
    scale = 10**15
    lo = Q(floor((value[0]+(r-l)*derivative(l)[0])*scale), scale)
    hi = Q(ceil(value[1]*scale), scale)
    require(0 < hi-lo < Q(1, 10**13) and lo > 2*EPS**2, "rate")
    return lo, hi


def theory(interval, n):
    scale = 10**8
    a = floor(exp_box(n*interval[0], 36)[0]*scale)
    b = ceil(exp_box(n*interval[1], 36)[1]*scale)
    require(0 < b-a <= 2, "curve width")
    return [str(Q(a, scale)), str(Q(b, scale))]


def tests():
    count = 0
    for d in range(1, 13):
        for k, b in itertools.product(range(d), range(2, 9)):
            box = (Q(k, d),)*2
            points = calc.orbit(box, b, 8)
            direct, scale = oracle.orbit(box, b, 8)
            for n in range(1, 9):
                require(calc.bounds(points[:n]) == oracle.bounds(direct[:n], scale),
                        "exact samples disagree")
                count += 1
    require(count == 4368, "coverage")
    x = (Q(1, 21),)*2
    result = calc.bounds(calc.orbit(x, 2, 6))
    require(result == ((Q(5, 14),)*2, (Q(13, 42),)*2), "exact equality")
    require(calc.failures(result, Q(5, 14)) == (False, False), "threshold")
    for engine in (calc, oracle):
        rows = engine.ranges(x, Q(5, 14), 5, 7, 4)
        require(rows == {5: [1, 1], 6: [3, 3], 7: [1, 1]}, "first failures")
        censored = engine.ranges(x, Q(5, 14), 6, 7, 3)
        require(censored == {6: [None, None], 7: [1, 1]} and
                calc.horizon(censored)[6] == [1, 1], "censored start")
        for invalid in ((Q(1), Q(0)), (Q(0), "1"), (Q(0),)):
            rejected(engine.orbit, invalid, 2, 3)
        rejected(engine.orbit, x, 1, 3)
        rejected(engine.orbit, x, 2, 0)
        rejected(engine.ranges, x, Q(1), 1, 2, 4)
        rejected(engine.orbit, (Q(49, 100), Q(51, 100)), 2, 2)
        # A coarse sqrt(2) box crosses 3/2. Refine before reducing modulo one.
        rejected(engine.orbit, (Q(7, 5), Q(3, 2)), 2, 2)
        engine.orbit(dict(constants())["sqrt2"], 2, 2)
    rejected(calc.failures, calc.bounds(calc.orbit((Q(1, 5), Q(3, 10)), 2, 2)), Q(3, 4))
    rejected(oracle.orbit, (Q(49, 100), Q(51, 100)), 3, 2)
    rejected(calc.refine, [(Q(0), Q(1)), (Q(1), Q(2))], EPS, 1, 2, 2)
    rejected(calc.refine, [(Q(0), Q(1))], EPS, 1, 2, 2)
    require(calc.horizon({1: [None, 3], 2: [4, None]}) ==
            {1: [4, 3], 2: [4, None]}, "censoring")
    return count


def checked(expected, actual):
    require(expected == actual, "byte mismatch")


def build():
    count = tests()
    interval = rate()
    figure = dict(epsilon=str(EPS), T=LAST, base_cap=CAP, first_N=FIRST,
                  rate_bounds=list(map(str, interval)),
                  interpretation="null means >= base_cap. Exact horizon minima upper-bound "
                                 "infinite persistent ranges. The curve is an exponential "
                                 "scale, not a finite bound.",
                  curve=[dict(N=n, exp_IN=theory(interval, n))
                         for n in range(FIRST, LAST+1)], series=[])
    lines = [f"exact rational comparisons={count} (both errors)",
             "equality passes; first bad bases 2,4,2 at 1/21 eps=5/14 N=5..7",
             "invalid inputs, wrap, uncertainty and changed bytes rejected",
             f"eps={EPS} N={FIRST}..{LAST} bases=2..{CAP} T={LAST}",
             "B,S = instantaneous ranges (first bad base minus one)",
             "H_B,H_S = exact finite minima, upper bounds on persistent ranges",
             f">={CAP} = censored range or censored finite minimum only"]
    for name, box in controls():
        coarse = (Q(floor(box[0])), Q(floor(box[0])+1))
        rows = calc.refine([coarse, box], EPS, FIRST, LAST, CAP)
        independent = oracle.ranges(box, EPS, FIRST, LAST, CAP)
        require(rows == independent, f"{name} first failures disagree")
        suffix = calc.horizon(rows)
        data = []
        for n, (b, s) in rows.items():
            for j in (0, 1):
                exact = [v[j] for m, v in independent.items() if m >= n and v[j] is not None]
                require(suffix[n][j] == min(exact, default=None), "finite horizon")
            data.append(dict(N=n, B=b, S=s, H_B=suffix[n][0], H_S=suffix[n][1]))
        figure["series"].append(dict(name=name, enclosure=list(map(str, box)), rows=data))
        lines.append(name)
        for key in ("B", "S", "H_B", "H_S"):
            lines.append(key+" "+" ".join(str(row[key]) if row[key] is not None
                                         else f">={CAP}" for row in data))
    for payload in (b"control\n", b'{"B":1}\n'):
        rejected(checked, payload, payload[:-2]+b"!\n")
    chart = (json.dumps(figure, indent=2, sort_keys=True)+"\n").encode("ascii")
    require(json.loads(chart) == figure, "serialization")
    return ("\n".join(lines)+"\n").encode("ascii"), chart


if __name__ == "__main__":
    transcript, chart = build()
    if sys.argv[1:] == ["--write"]:
        (HERE/"figure.json").write_bytes(chart)
        (HERE/"expected.txt").write_bytes(transcript)
    else:
        require(len(sys.argv) <= 2, "expected optional transcript path")
        checked(chart, (HERE/"figure.json").read_bytes())
        checked(transcript, (Path(sys.argv[1]) if len(sys.argv) == 2
                             else HERE/"expected.txt").read_bytes())
    sys.stdout.buffer.write(transcript)
