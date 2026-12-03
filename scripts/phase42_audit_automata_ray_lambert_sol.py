"""Exact finite checks for the Stage 0 proof reconstruction."""

import ast
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd
from pathlib import Path


def audit_source():
    allowed = {
        "ast": {"ast"}, "collections": {"Counter"}, "fractions": {"Fraction"},
        "itertools": {"product"}, "math": {"comb", "factorial", "gcd"},
        "pathlib": {"Path"},
    }
    forbidden = {"float", "complex", "Decimal", "eval", "exec", "compile",
                 "getattr", "setattr", "globals", "locals", "__import__"}
    assert __debug__, "run with assertions enabled"
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Constant):
            assert type(node.value) in (int, bool, str, bytes, type(None))
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div)
            if isinstance(node.op, ast.Pow):
                assert not (isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub))
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Div)
        if isinstance(node, ast.Import):
            assert all(entry.name == "ast" and entry.asname is None for entry in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and all(entry.name in allowed[node.module] for entry in node.names)
        if isinstance(node, ast.Name):
            assert node.id not in forbidden
        if isinstance(node, ast.Attribute):
            assert node.attr not in forbidden and not node.attr.startswith("__")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            assert len(node.args) == 3 and not node.keywords


def floor(x):
    return x // 1


def site(head, shift, base, denominator, sign):
    residue = head * pow(base, shift, denominator) % denominator
    return Q(1) if residue == 0 and sign < 0 else Q(residue, denominator)


def cylinder(x, cells):
    return min(cells - 1, floor(cells * x))


def records(terms, period, denominator, exponent_scale=1, initial=0):
    """One period after the initial row, retaining both outgoing gap types."""
    head = initial
    for row in range(1, period + 1):
        events = terms(row)
        for gap, (exponent, coefficient, weight) in enumerate(events):
            head = (head + coefficient * pow(2, -exponent_scale * exponent, denominator)) % denominator
            following = events[gap + 1] if gap + 1 < len(events) else terms(row + 1)[0]
            yield head, weight, following[1], gap
    assert head == initial


def pentagonal(row, kind, derivative=0):
    first = row * (3 * row - 1) // 2
    sign = (-1) ** row
    left, right = {"E": (sign, sign), "U": (-1, 1), "V": (-sign, sign)}[kind]
    return [(first, left * first**derivative, 1),
            (first + row, right * (first + row)**derivative, 2)]


def triangular(row, cube=False):
    exponent = row * (row + 1) // 2
    coefficient = (-1) ** row
    if cube:
        coefficient *= (2 * row + 1) * exponent
    return [(exponent, coefficient, 1)]


def conditional(records_, denominator, clock):
    result = Counter()
    total = sum(weight for _, weight, _, _ in records_)
    for head, weight, sign, _ in records_:
        result[site(head, clock, 2, denominator, sign)] += Q(weight, total)
    return result


def word_counts(law, width):
    counts = Counter()
    for x, mass in law.items():
        counts[cylinder(x, 1 << width)] += mass
    return tuple(counts[k] for k in range(1 << width))


def joint_boxes(law, denominator):
    grid = [Q(k, denominator) for k in range(denominator + 1)]
    intervals = [(x, y) for x in grid for y in grid if x <= y]
    best = 0
    for (a, b), (c, d) in product(intervals, repeat=2):
        area = (b - a) * (d - c)
        inside = sum(p for (x, y), p in law.items() if a < x < b and c < y < d)
        closed = sum(p for (x, y), p in law.items() if a <= x <= b and c <= y <= d)
        best = max(best, closed - area, area - inside)
    return best


def check_automata():
    for b, k in product(range(2, 6), range(1, 4)):
        cells = b**k
        d = cells - 1
        head = 0
        emissions = []
        increments = [-d] + [1] * d
        for term, following in zip(increments, increments[1:] + increments[:1]):
            head = (head + term) % d
            emissions.append(cylinder(site(head, k - 1, b, d, following), cells))
        assert sorted(emissions) == list(range(cells))
        for residue in range(d):
            for sign in (-1, 1):
                x = site(residue, 0, b, d, sign)
                perturbation = (Q(residue, d) + Q(sign, 2 * d * cells)) % 1
                assert cylinder(x, cells) == cylinder(perturbation, cells)

    for d, width in [(5, 2), (15, 3)]:
        law = Counter(site(head, u, 2, d, 1) for head in (1, -1) for u in range(4))
        assert word_counts(law, width) == (8 >> width,) * (1 << width)
        assert word_counts(law, width + 1)[0] == 0
    assert sorted(int(("00010111" * 2)[i:i + 3], 2) for i in range(8)) == list(range(8))

    a = list(records(triangular, 4, 3, initial=1))
    b = list(records(lambda n: pentagonal(n, "U"), 12, 3, initial=1))
    law = Counter()
    for u in range(2):
        for x, y in product(conditional(a, 3, u).items(), conditional(b, 3, u).items()):
            law[x[0], y[0]] += x[1] * y[1] * Q(1, 2)
    check_joint(law, (2, 3, 1, 2), 8, Q(9, 16))

    a = list(records(lambda n: pentagonal(n, "E", 1), 12, 3))
    heads_v = records(lambda n: pentagonal(n, "V"), 12, 3, initial=1)
    law = Counter()
    for (h, weight, s, _), (v, v_weight, z, _) in zip(a, heads_v, strict=True):
        assert weight == v_weight
        for u in range(2):
            law[site(h, u, 2, 3, s), site(v, u, 2, 3, z)] += Q(weight, 72)
    check_joint(law, (4, 3, 2, 3), 12, Q(5, 9))

    seventeen = list(records(lambda n: pentagonal(n, "E", 10), 34, 17, 8))
    for step, width, target, divisor in [
        (1, 2, (1, 1, 1, 1), 4),
        (1, 3, (28, 23, 28, 23, 23, 28, 23, 28), 204),
        (2, 2, (29, 22, 22, 29), 102),
    ]:
        marginal = Counter()
        for u in range(0, 8, step):
            marginal.update(conditional(seventeen, 17, u))
        assert word_counts(marginal, width) == tuple(Q(t * (8 // step), divisor) for t in target)
    print("GF-254/255/257: oriented endpoints, theta orders, d=17 and both joint maxima")


def check_joint(law, weights, divisor, discrepancy):
    digits = Counter()
    for (x, y), p in law.items():
        digits[cylinder(x, 2), cylinder(y, 2)] += p
    assert tuple(digits[pair] for pair in product(range(2), repeat=2)) == tuple(Q(w, divisor) for w in weights)
    assert digits[0, 0] * digits[1, 1] != digits[0, 1] * digits[1, 0]
    assert joint_boxes(law, 3) == discrepancy
    assert 1 - sum(p for (x, y), p in law.items() if 0 < x < 1 and 0 < y < 1) == discrepancy


def check_euler():
    euler = list(records(lambda n: pentagonal(n, "E", 1), 12, 3))
    zeros = Counter()
    for h, w, sign, gap in euler:
        if h == 0:
            zeros[gap, sign > 0] += w
    assert zeros == {(0, True): 6, (1, True): 4, (1, False): 4}
    assert all(triangular(n, True)[0][1] % 3 == 0 for n in range(6))
    # Integrate 1 - sqrt(3)*distance up to the lesser of the gap and 1/sqrt(3).
    # Each pair stores the rational and sqrt(3) coefficients of the result.
    short, long = Q(1, 3), Q(2, 3)
    assert 3 * short**2 < 1 < 3 * long**2
    wins = [(Q(1), -Q(short, 2)), (Q(0), Q(1, 6*long))]
    assert wins[1] == (0, Q(1, 4))
    one = tuple(Q(int(i == 0), 2) + sum(
        Q(zeros[g, False] - zeros[g, True], 72) * win[i]
        for g, win in enumerate(wins)
    ) for i in range(2))
    assert one == (Q(5, 12), Q(1, 72))
    assert (1 - one[0], -one[1]) == (Q(7, 12), Q(-1, 72))

    # For a cube jump e >= 1, (2n+1)e <= (2e+1)e. Include both streams.
    # The majorant 2e(e+1) has successive dyadic-tail ratio <= 3/4 for e>=4.
    stop = 20
    head = sum(Q(c, 1 << e) for n in range(1, stop + 1)
               for e, c, _ in pentagonal(n, "E", 1) + triangular(n, True) if e <= stop)
    e = stop + 1
    assert head + 4 * Q(2 * e * (e + 1), 1 << e) < 0
    print("GF-256: Q(sqrt(3)) one-frequencies (5/12, 1/72) and (7/12, -1/72)")


def latest(seed, cell):
    while seed * 3 <= cell:
        seed *= 3
    return seed


def ray_marginal(a, start, length):
    """Preimage under multiplication by nonzero a of a lifted circular arc."""
    lo, hi = (start, start + length) if a > 0 else (-start - length, -start)
    d = abs(a)
    return [(max(0, Q(lo + i, d)), min(1, Q(hi + i, d))) for i in range(-2, d + 2)
            if hi + i > 0 and lo + i < d]


def ray_mass(a, x, u, y, v):
    intervals = product(ray_marginal(-2, x, u), ray_marginal(a, y, v))
    return sum(max(0, min(b, d) - max(a0, c)) for (a0, b), (c, d) in intervals)


def check_rays():
    for u in range(2, 6):
        vector = [-Q(1, latest(1, u)), Q(1, latest(2, u))]
        a = 1 if u == 2 else 3
        assert a * vector[0] + 2 * vector[1] == 0 and gcd(a, 2) == 1
    for k in range(8):
        power = 3**k
        assert pow(2, power, power * 3) == power * 3 - 1
        assert pow(2, power, power * 9) != power * 9 - 1
    for seeds, coefficients, want in [
        ((1, 2), (1, 2), (Q(1, 2), Q(3, 4))),
        ((1, 2), (3, 2), (Q(1, 4), Q(1, 2))),
        ((1, 2), (1, Q(2, 3)), (Q(1, 4), Q(1, 2))),
        ((20, 28, 35), (1, 1, 1), (Q(7, 10), Q(7, 8))),
    ]:
        start = max(seeds)
        zeros = [u for u in range(start, 3 * start)
                 if sum(Q(c * (-1)**m, latest(m, u)) for m, c in zip(seeds, coefficients)) == 0]
        fractions = [Q(Q(len(zeros), 2) + sum(u < t for u in zeros), t)
                     for t in range(start, 3 * start + 1)]
        assert (1 - max(fractions), 1 - min(fractions)) == want

    assert ray_mass(1, 0, Q(1, 4), 0, Q(1, 4)) == 0
    assert ray_mass(3, 0, Q(1, 4), 0, Q(1, 4)) == Q(1, 24)
    for a in (1, 3):
        assert all(ray_mass(a, Q(i, 2), Q(1, 2), Q(j, 2), Q(1, 2)) == Q(1, 4)
                   for i, j in product(range(2), repeat=2))
    # A=[0,1/2), J=[3/4,1) reaches the closed form for every mixture.
    for w, answer in [(Q(1, 4), Q(1, 16)), (Q(1, 2), Q(1, 12))]:
        assert w * ray_mass(1, 0, Q(1, 2), Q(3, 4), Q(1, 4)) + (1-w) * ray_mass(
            3, 0, Q(1, 2), Q(3, 4), Q(1, 4)) - Q(1, 8) == answer == Q(1 + 2*w, 24)
        # It suffices to maximize at l=x or l={3x}. Each segment is a quadratic.
        for lo, hi, coefficients in [
            (Q(0), Q(1, 3), (0, Q(1 + 2*w, 3), -1)),
            (Q(0), Q(1, 3), (0, 1, -3)),
            (Q(1, 3), Q(1, 2), (Q(w-1, 3), Q(4-w, 3), -1)),
            (Q(1, 3), Q(1, 2), (-Q(2+w, 3), 3+w, -3)),
        ]:
            c, b, a = coefficients
            vertex = min(hi, max(lo, Q(-b, 2*a)))
            assert c + b * vertex + a * vertex**2 <= 2 * answer
    print("GF-258: primitive kernels, packet valuations, Haar weights and box extrema")


def exp_partial(x, degree):
    return sum(Q(x**i, factorial(i)) for i in range(degree + 1))


def trim_parameters(order, q):
    band = 64 * order + 128
    assert Q(1, 8) + Q(2 * band + 5, 1 << q) < 1
    cutoff = Q(1 << q, 8 * order)
    k = floor(cutoff)
    assert k >= 1
    return cutoff, k, 4 * band - 2 * order - 2


def trim_error(order, q):
    cutoff, k, log_band = trim_parameters(order, q)
    e = Q(8 * factorial(k), cutoff**k)
    return 2 * (order * e + Q(1, 1 << log_band)), 2 * e


def compare_budget(intensity, order, q, bits):
    """Bound the three Bonferroni errors and the discard charge."""
    _, k, log_band = trim_parameters(order, q)
    assert Q(3, 8)**5 < Q(1, 1 << 7)
    assert Q(11, 4)**2 < 8 and Q(11, 16)**4 < Q(1, 4)
    assert intensity // 2 >= bits + 3
    allowance = 3 * intensity + bits + 3
    assert 7 * k // 5 - (48 * order * k).bit_length() >= allowance
    assert log_band - 1 >= allowance
    return Q(1, 1 << bits)


def basic_crossing(q, buffer, tilt):
    base = 1 + Q(tilt, q)
    assert base >= 2
    return Q(1 << tilt, base**(buffer + 1))


def split_crossing(q, buffer, tilt):
    z = Q(tilt, q)
    assert z >= 1
    # log(2) = 2 sum 1/((2j+1)3^(2j+1)); bound its positive remainder.
    log_low = 2 * sum(Q(1, (2*j+1) * 3**(2*j+1)) for j in range(4))
    assert Q(69, 100) < log_low < log_low + Q(9, 4 * 3**9) < Q(7, 10)
    return Q((1 << tilt) * (1 + Q(7, 10)*z), (1+z)**(buffer+1) * exp_partial(Q(69, 100)*z, 9))


def guard_error(width, inner, q, order):
    assert order % 2 == 0
    relative, _ = trim_error(order, q)
    void = exp_partial(-inner, order) + relative * exp_partial(inner, order)
    return void + min(split_crossing(q, width - inner, t) for t in range(q, 4*q))


def terminal_error(depth, threshold, order, q, pad, tilt):
    assert order - 1 <= threshold < 1 << depth
    relative, discard = trim_error(order, q)
    nominal = pad + 1
    moment = Q((1 + relative) * nominal**order, factorial(order) * comb(threshold, order - 1))
    return Q(moment + nominal * discard + basic_crossing(q, pad, tilt), (1 << depth) - threshold)


def reflected_probability(length, checks, threshold):
    """Forward sub-probability DP. Absorb success at the first checked hit."""
    grid = 1 << 54
    low = exp_partial(-1, 31)
    weights = [floor(Q(grid * low, factorial(z))) for z in range(12)]
    cap = threshold + 12
    active = [grid] + [0] * cap
    success = 0
    ends = {j * length // checks for j in range(1, checks + 1)}
    for r in range(1, length + 1):
        advanced = [0] * (cap + 1)
        for w, mass in enumerate(active):
            for z, weight in enumerate(weights):
                advanced[min(cap, max(0, w + 1 - z))] += mass * weight
        active = [mass // grid for mass in advanced]
        if r in ends:
            success += sum(active[threshold:])
            active[threshold:] = [0] * (cap + 1 - threshold)
    return Q(success, grid)


def check_carry_identities():
    for raw in product(range(4), repeat=5):
        packed = sum(x << (4-i) for i, x in enumerate(raw))
        for terminal in range(6):
            carry = terminal
            digits, starts = [], []
            for a in reversed(raw):
                carry, digit = divmod(a + carry, 2)
                digits.insert(0, digit)
                starts.insert(0, carry)
            finite, residue = divmod(packed, 32)
            final = sum(x << (4-i) for i, x in enumerate(digits))
            assert packed + terminal == 32 * carry + final
            assert carry - finite == (residue + terminal) // 32
            for u in (Q(1, 32), Q(1, 8), Q(3, 4)):
                assert carry - finite <= u * terminal + max(0, 1 - u * (32 - residue))
            if 0 in starts:
                assert carry == finite
            if "01" not in "".join(map(str, digits)) and raw[-1] > 0:
                assert sum(raw[:4]) + starts[4] >= 4
        state = 0
        for r, z in enumerate(raw, 1):
            state = max(0, state+1-z)
            assert state == max(r-l-sum(raw[l:r]) for l in range(r+1))


def poisson_interval(mean, last):
    numerator = 1
    for j in range(1, last+1):
        numerator = j * numerator + mean**j
    scale = Q(numerator, factorial(last))
    unit = 1 << 128
    lo = Q(floor(unit * exp_partial(-1, 39)), unit)
    hi = Q(-floor(-unit * exp_partial(-1, 40)), unit)
    return lo**mean * scale, hi**mean * scale


def check_lambert():
    check_carry_identities()
    discard = Q(1, 1 << 60)
    for a, q in [(1400, 28), (476, 25)]:
        assert compare_budget(a, 6*a+1, q, 60) == discard
        assert Q(3, 4)**a < discard
    tail6 = terminal_error(6, 61, 34, 13, 28, 29)
    tail7 = terminal_error(7, 124, 44, 14, 45, 52)
    assert tail6 < Q(615, 10**9) and tail7 < Q(46, 10**17)
    d = reflected_probability(1400, 36, 45) - (1400+2) * discard
    d -= guard_error(44, 9, 14, 36)
    d -= 36 * (min(split_crossing(28, 38, t) for t in range(28, 84)) + Q(615, 10**9))
    eta = 1 - Q(1, 1 << 31)
    losses = [Q(1, 32), d, Q(eta, 4)] + [Q(s*d, 1399) + Q(eta, 1 << (s+1)) for s in range(2, 1400)]
    assert floor(d * 10**9) == 370411360
    assert -floor((min(losses)-1) * 10**9) == 996864033
    both = reflected_probability(238, 1, 58)**2 - (476+2) * discard
    both -= 2 * (split_crossing(25, 50, 50) + Q(46, 10**17) + guard_error(57, 20, 16, 82))
    assert floor(Q(both * 10**15, 476)) == 1030

    width, bins, degree = 2800, 48, 10
    error = compare_budget(20*width, 5*20*width+1, 38, 110)
    lo, hi = poisson_interval(width, width-54-6-1)
    # Enclose the CDF on a decimal grid before the binomial-square calculation.
    places = 10**24
    lo, hi = Q(floor(lo*places), places), Q(-floor(-hi*places), places)
    assert 0 < lo <= hi < Q(1, 2)
    denominator = sum(comb(bins, h) * Q(lo, 1-lo)**h for h in range(degree+1))
    norm = sum(comb(bins, h) * Q(1+hi, 1-hi)**h for h in range(degree+1))
    full_width = bins * width
    upper = Q(1, denominator) + error * norm**2 + Q(1, 1 << full_width)
    upper += bins * (width * error + basic_crossing(38, 54, 41) + tail6)
    assert full_width == 134400 and -floor(-upper * 10**12) == 1969634163
    for n in range(1, 100):
        assert comb(2*n, n)**2 * (n+1) <= 1 << (4*n)
        assert comb(2*n+1, n)**2 * (n+1) <= 1 << (4*n+2)
    print("GF-253: D+ <= 0.996864033, gap-family floor 1030/10^15, recovery <= 0.001969634163")


if __name__ == "__main__":
    audit_source()
    check_automata()
    check_euler()
    check_rays()
    check_lambert()
