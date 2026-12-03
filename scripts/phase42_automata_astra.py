"""Phase 42 D. Exact finite replays. Run with python -B and assertions enabled."""
import ast
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
from sys import argv


def audit():
    imports = {"collections": {"Counter"}, "fractions": {"Fraction"}, "functools": {"cache"},
               "itertools": {"product"}, "math": {"factorial", "gcd", "isqrt", "lcm"},
               "pathlib": {"Path"}, "sys": {"argv"}}
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise ValueError("inexact literal")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise ValueError("use Fraction or integer helpers")
        names = {"float", "complex", "eval", "exec", "compile", "__import__", "getattr"}
        if isinstance(node, ast.Name) and node.id in names or isinstance(node, ast.Attribute) and node.attr in names:
            raise ValueError("inexact or dynamic operation")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            if len(node.args) != 3:
                raise ValueError("only modular pow")
        if isinstance(node, ast.Import) and any(a.name != "ast" for a in node.names):
            raise ValueError("import outside audit")
        if isinstance(node, ast.ImportFrom) and any(a.name not in imports.get(node.module, set()) for a in node.names):
            raise ValueError("import outside audit")


@cache
def order(d):
    u, o = 2 % d, 1
    while u != 1 % d:
        u, o = 2*u % d, o+1
    return o


def records(family, d, stretch=1):
    """One forcing block, including the drift, with the sign of the next term."""
    o = order(d)
    square = family in ("phi", "theta")
    signed = family in ("phi", "false")
    p = lcm(2, o // gcd(stretch, o)) if square else 2*o
    start = -1 if square else 0
    head, rows = start, []
    for n in range(p):
        e = n*n if square else n*(n+1)//2
        c = (2 if square else 1) * (-1 if signed and n % 2 else 1)
        head = (head + c*pow(2, -stretch*e, d)) % d
        rows.append((head, signed and n % 2 == 0))
    return rows, (head-start) % d


def histogram(rows, d, k, a=1):
    m = 1 << k
    counts = [0]*m
    for (v, negative), weight in Counter(rows).items():
        v = a*v % d
        for _ in range(order(d)):
            counts[m-1 if v == 0 and negative else m*v//d] += weight
            v = 2*v % d
    return tuple(F(c, sum(counts)) for c in counts)


def expanded(rows, drift, d):
    return [((v+j*drift) % d, side) for j in range(d//gcd(drift, d)) for v, side in rows]


def uniform(hist):
    return len(set(hist)) == 1


@cache
def prime_powers(n):
    result = []
    p = 2
    while p*p <= n:
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        if power > 1:
            result.append((p, power))
        p = 3 if p == 2 else p+2
    if n > 1:
        result.append((n, n))
    return tuple(result)


@cache
def local_order(p, q):
    length = (p-1)*(q//p)
    for r, _ in prime_powers(length):
        while length % r == 0 and pow(2, length//r, q) == 1:
            length //= r
    return length


@cache
def undilated_pair(d):
    """Test the difficult mixed denominators after the prime-power reductions."""
    factors = prime_powers(d)
    orders = {p: local_order(p, q) for p, q in factors}
    o = lcm(*orders.values())
    if o % 4 or all(v % 2 == 0 for v in orders.values()):
        return False
    for p, v in orders.items():
        if p >= 5 and v % 2 == 0 and all(w % p for r, w in orders.items() if r != p):
            return undilated_pair(d//p)
    powers = [1]
    inverse = pow(2, -1, d)
    for _ in range(1, o):
        powers.append(inverse*powers[-1] % d)
    rows = []
    head = -1
    for n in range(o):
        head = (head+2*(1-2*(n%2))*powers[n*n%o])%d
        rows.append(head)
    g = gcd(d, head+1)
    if g < d:
        return undilated_pair(g)
    # Reflection balances single bits; stationarity balances 01 and 10.
    # Count 01 once per cyclic orbit, repeating to the full rotation length.
    transitions = {0: 0}
    for v in rows:
        if v in transitions:
            continue
        orbit, w = [], v
        while not orbit or w != v:
            orbit.append(w)
            w = 2*w % d
        count = (o//len(orbit))*sum(4*w//d == 1 for w in orbit)
        transitions.update(dict.fromkeys(orbit, count))
    return 4*sum(transitions[v] for v in rows) == o*o


def fixed_scan():
    totals = Counter()
    for family in ("phi", "psi", "false", "theta"):
        for d in range(1, 256, 2):
            rows, drift = records(family, d)
            g = gcd(drift, d)
            h = histogram(rows, g, 2)
            if d <= 35:
                direct = expanded(rows, drift, d)
                for k in (1, 2, 3):
                    assert uniform(histogram(rows, g, k)) == uniform(histogram(direct, d, k))
            if family == "psi":
                assert sum(h[2:]) < F(1, 2)
            if family == "phi":
                assert sum(h[2:]) == F(1, 2)
                if order(d) % 4 == 2 and d <= 75:
                    closed = expanded(rows, drift, d)
                    total = len(closed)*order(d)
                    count = histogram(closed, d, 2)[1]*total
                    assert total % 8 == 4 and count.denominator == 1 and count % 2 == 0
            totals[family] += uniform(h)
    assert not any(totals.values())
    assert not any(undilated_pair(d) for d in range(1, 50001, 2))
    print("undilated signed theta through denominator 50000: exact order one")
    return totals


def direct_scan():
    """Check the original denominator at every row and clock, without descent."""
    for d in range(1, 1001, 2):
        rows, drift = records("phi", d)
        closed = expanded(rows, drift, d)
        pairs = histogram(closed, d, 2)
        assert sum(pairs[2:]) == F(1, 2), d
        assert not uniform(pairs), d
    print("full lifted cycles at all odd denominators through 1000: exact order one")


def phi_witness(d, k, allow_numerator=True):
    m, o = 1 << k, order(d)
    if d+1 < m or lcm(2, o)*o % m:
        return None
    reps = [1]
    if allow_numerator and d > 1:
        units = {x for x in range(1, d) if gcd(x, d) == 1}
        reps = []
        while units:
            a = min(units)
            reps.append(a)
            units.difference_update(a*pow(2, u, d) % d for u in range(o))
    for stretch in range(1, o+1):
        rows, drift = records("phi", d, stretch)
        g = gcd(d, drift)
        if g+1 < m or len(rows)*order(g) % m:
            continue
        for a in reps:
            if uniform(histogram(rows, g, k, a)):
                return a, stretch
    return None


def minimum_tests():
    for k, top in enumerate((1, 5, 15, 255), 1):
        for d in range((1 << k)-1, top, 2):
            assert phi_witness(d, k) is None
        witness = phi_witness(top, k)
        assert witness is not None
        a, h = witness
        rows, drift = records("phi", top, h)
        closed = expanded(rows, drift, top)
        assert uniform(histogram(closed, top, k, a))
        assert not uniform(histogram(closed, top, k+1, a))
        print("minimum (order, denominator, numerator, dilation)", k, top, a, h)
    assert phi_witness(255, 4, False) is None
    assert all(phi_witness(d, 4, False) is None for d in range(257, 527, 2))
    assert phi_witness(527, 4, False) == (1, 8)
    rows, drift = records("phi", 527, 8)
    closed = expanded(rows, drift, 527)
    assert uniform(histogram(closed, 527, 4)) and not uniform(histogram(closed, 527, 5))
    print("minimum at order four with numerator one and variable dilation: 527")
    for p in (5, 11, 13, 17, 19, 29, 37):
        for a in (1, 2, 3):
            d = int_power(p, a)
            period = order(p)*int_power(p, a-1)
            drift = sum(2*(1-2*(n%2))*pow(2, -n*n, d) for n in range(period))
            assert gcd(d, drift) == d//p


def int_power(x, k):
    assert type(x) is int and type(k) is int and k >= 0
    return int.__pow__(x, k)


# Ordered basis 1, sqrt(2), sqrt(3), sqrt(6). Only rational division is needed.
def scalar(x):
    return (F(x), F(0), F(0), F(0))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(x, q):
    return tuple(a*q for a in x)


def mul(x, y):
    out = list(scalar(0))
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            overlap = i & j
            out[i ^ j] += a*b*(2 if overlap & 1 else 1)*(3 if overlap & 2 else 1)
    return tuple(out)


def winner_volume(i, widths):
    """Integrate on the common interval scaled to [0,1]. widths are sqrt(A)."""
    least = min(widths)
    roots = {1: scalar(1), 2: (0, 1, 0, 0), 3: (0, 0, 1, 0)}
    ratios = [scale(mul(roots[least], roots[a]), F(1, a)) for a in widths]
    polynomial = [scalar(1)]
    for j, ratio in enumerate(ratios):
        if j == i:
            continue
        nxt = polynomial + [scalar(0)]
        for k, coeff in enumerate(polynomial):
            nxt[k+1] = add(nxt[k+1], scale(mul(coeff, ratio), -1))
        polynomial = nxt
    integral = scalar(0)
    for k, coeff in enumerate(polynomial, 1):
        integral = add(integral, scale(coeff, F(1, k)))
    return mul(integral, ratios[i])


# Variable-rank field coordinates: key s denotes sqrt(s), s squarefree.
# Comparing the *squares* of the positive box widths suffices at every cut.
def root(q):
    q = F(q)
    n, factor, key, outside = q.numerator*q.denominator, 2, 1, 1
    while factor*factor <= n:
        while n % (factor*factor) == 0:
            n //= factor*factor
            outside *= factor
        if n % factor == 0:
            key *= factor
            n //= factor
        factor += 1
    return key*n, F(outside, q.denominator)


def times_root(x, radical):
    s, c = radical
    out = Counter()
    for t, v in x.items():
        g = gcd(s, t)
        out[(s//g)*(t//g)] += v*c*g
    return out


@cache
def box_prob(squares, i):
    ratios = [root(F(min(squares), w)) for w in squares]
    coefficients = [Counter({1: F(1)})]
    for j, ratio in enumerate(ratios):
        if i == j:
            continue
        coefficients.append(Counter())
        for k in reversed(range(len(coefficients)-1)):
            coefficients[k+1].subtract(times_root(coefficients[k], ratio))
    integral = Counter()
    for k, coeff in enumerate(coefficients, 1):
        integral.update({s: F(v, k) for s, v in coeff.items()})
    return times_root(integral, ratios[i])


def word_law(b, d, groups, k, stride=1, offset=0, constant_head=0):
    """Post-normalization decision procedure. Each independent group supplies
    (quadratic scale, [(integer gap in lattice coordinate, head, next sign)]).
    Rows run through an entire closing head period, ignoring finite edge shifts.
    Return sparse maps word -> {squarefree radicand: rational coefficient}.
    """
    assert b >= 2 and d >= 1 and gcd(b, d) == 1 and k >= 1 and stride >= 1
    m = int_power(b, k)
    rotations, v = [], pow(b, offset, d)
    first = v
    while True:
        rotations.append(v)
        v = v*pow(b, stride, d) % d
        if v == first:
            break
    laws = {}
    normalizer = len(rotations)
    tables = []
    for scale_a, rows in groups:
        assert scale_a > 0 and rows
        normalizer *= sum(gap for gap, _, _ in rows)
        tables.append([(scale_a*gap*gap, h, s, gap*count)
                       for (gap, h, s), count in Counter(rows).items()])
    for box in product(*tables):
        head = constant_head + sum(rec[1] for rec in box)
        weight = F(1, normalizer)
        for rec in box:
            weight *= rec[3]
        if head % d or not box:
            for rotation in rotations:
                word = m*((head*rotation) % d)//d
                laws.setdefault(word, Counter())[1] += weight
            continue
        squares = tuple(rec[0] for rec in box)
        for i, (_, _, s, _) in enumerate(box):
            assert s in (-1, 1)
            out = laws.setdefault(m-1 if s < 0 else 0, Counter())
            for rad, coeff in box_prob(squares, i).items():
                out[rad] += weight*len(rotations)*coeff
    return {word: {s: v for s, v in coeff.items() if v}
            for word, coeff in laws.items() if any(coeff.values())}


def evaluate(coeffs, n):
    value = 0
    for c in reversed(coeffs):
        value = value*n+c
    return value


def exact_int(x):
    if int(x) != x:
        raise ValueError("integer-valued input required")
    return int(x)


def grouped_rows(b, d, radical, streams, clock):
    """Merge one square class. The initial finite head is returned separately."""
    lattice = lcm(*(q.denominator for speed, shift, *_ in streams for q in (speed, shift)))
    a = F(radical, lattice*lattice)
    forms = [(exact_int(lattice*speed), exact_int(lattice*shift), gamma, cs)
             for speed, shift, gamma, cs in streams]
    period = lcm(*(step*len(cs) for step, _, _, cs in forms))
    degree = max(len(poly)-1 for _, _, _, cs in forms for poly in cs)
    start = max(0, max((shift+period-1)//period for _, shift, _, _ in forms))
    classes = []
    for r in range(period):
        active = [(step, shift, gamma, cs) for step, shift, gamma, cs in forms if (r-shift)%step == 0]
        if not active:
            continue
        gamma = max(form[2] for form in active)
        pieces = []
        for step, shift, off, cs in active:
            initial_n = (r-shift)//step
            pieces.append((int_power(b, exact_int(gamma-off)), cs[initial_n%len(cs)],
                           initial_n, period//step))
        def coefficient(j, pieces=pieces):
            return sum(weight*evaluate(poly, n+rate*j) for weight, poly, n, rate in pieces)
        differences = [coefficient(start+i) for i in range(degree+1)]
        jet = []
        while differences:
            jet.append(differences[0])
            differences = [y-x for x, y in zip(differences, differences[1:])]
        while jet and not jet[-1]:
            jet.pop()
        if not jet:
            continue
        sign = 1 if jet[-1] > 0 else -1
        # Forward differences translate by Pascal's rule. Agreement of all signs
        # persists forever; every lower difference eventually has the leading sign.
        while any(sign*x <= 0 for x in jet):
            jet = [x+y for x, y in zip(jet, jet[1:])] + jet[-1:]
            start += 1
        classes.append((r, gamma, coefficient, sign))
    finite = 0
    for step, shift, gamma, cs in forms:
        for n in range(max(0, (period*start-shift+step-1)//step)):
            m = step*n+shift
            e = exact_int(a*m*m+gamma)
            finite += evaluate(cs[n%len(cs)], n)*pow(b, -e, d)
    if not classes:
        return None, finite
    span = lcm(d*factorial(degree), 2*clock)
    events = []
    for j in range(start, start+span):
        for r, gamma, coefficient, sign in classes:
            m = period*j+r
            e = exact_int(a*m*m+gamma)
            events.append((m, coefficient(j)*pow(b, -e, d) % d, sign))
    drift = sum(x for _, x, _ in events)%d
    head, rows = 0, []
    for _ in range(d//gcd(d, drift)):
        for i, (m, increment, _) in enumerate(events):
            head = (head+increment)%d
            nxt, _, sign = events[(i+1)%len(events)]
            gap = nxt-m if i+1 < len(events) else nxt+span*period-m
            rows.append((gap, head, sign))
    assert head == 0
    return (a, rows), finite


def quadratic_word_law(b, d, streams, k, stride=1, offset=0, constant=0):
    """Compute words of (constant + sum c(n)b^(-Q(n)))/d from rational input.

    Each stream is ((A,B,C), constituents, exceptions). Each constituent is
    a nonempty low-degree-first polynomial evaluated at n; select by n % period.
    exceptions maps finitely many nonnegative indices to replacement coefficients.
    """
    if b < 2 or d < 1 or stride < 1 or k < 1:
        raise ValueError("invalid word parameters")
    clear = F(constant).denominator
    for _, cs, exceptions in streams:
        clear = lcm(clear, *(F(x).denominator for poly in cs for x in poly),
                    *(F(x).denominator for x in exceptions.values()))
    d *= clear
    smooth = 1
    while (factor := gcd(d, b)) > 1:
        d //= factor
        smooth *= factor
    shift_factor = 1
    while shift_factor % smooth:
        shift_factor *= int_power(b, stride)
    multiplier = clear*(shift_factor//smooth)
    finite = exact_int(multiplier*constant)
    classes = {}
    for quad, cs, exceptions in streams:
        A, B, C = map(F, quad)
        if A <= 0 or any((A*n*n+B*n+C).denominator != 1 for n in (0, 1, 2)):
            raise ValueError("exponents must be integral quadratics increasing eventually")
        scaled = [tuple(exact_int(multiplier*x) for x in poly) for poly in cs]
        for n, val in exceptions.items():
            assert n >= 0
            delta = exact_int(multiplier*val)-evaluate(scaled[n%len(cs)], n)
            finite += delta*pow(b, -exact_int(A*n*n+B*n+C), d)
        radical, speed = root(A)
        shift = F(speed*B, 2*A)
        gamma = C-F(B*B, 4*A)
        classes.setdefault(radical, []).append((speed, shift, gamma, scaled))
    clock = 1
    while pow(b, clock, d) != 1 % d:
        clock += 1
    groups = []
    for radical, same_class in classes.items():
        group, initial = grouped_rows(b, d, radical, same_class, clock)
        finite += initial
        if group is not None:
            groups.append(group)
    return word_law(b, d, groups, k, stride, offset, finite)


def cluster_tests():
    # For n>=1: 2^(-n²) - 2*2^(-n²-1) cancels exactly. On even
    # n add 3*2^(-n²-2); transport to the last exponent of each cluster.
    for n in range(1, 30):
        coeff = 3 if n%2 == 0 else 0
        original = F(1, 1 << (n*n))-F(2, 1 << (n*n+1))+F(coeff, 1 << (n*n+2))
        assert original == F(coeff, 1 << (n*n+2))
    # A single commensurate group with repeated gap widths 1,2.
    assert word_law(2, 1, [(F(1, 3), [(1, 0, -1), (2, 0, 1)])], 3) == {
        0: {1: F(2, 3)}, 7: {1: F(1, 3)}}
    assert word_law(2, 3, [], 2, constant_head=1) == {1: {1: F(1, 2)}, 2: {1: F(1, 2)}}
    streams = [((1, 0, 0), [(1,)], {}), ((1, 0, 1), [(-2,)], {})]
    assert quadratic_word_law(2, 3, streams, 2, constant=1) == word_law(2, 3, [], 2, constant_head=1)
    # Hexagonal numbers are precisely the odd-index triangular numbers.
    tri = ((F(1, 2), F(1, 2), 0), [(1,)], {0: 0})
    hexa = ((2, -1, 0), [(-1,)], {0: 0})
    assert quadratic_word_law(2, 1, [tri, hexa], 3) == {0: {1: 1}}
    for s, mass in ((11, F(1, 9)), (18, F(3, 16)), (27, F(1, 25)), (38, F(1, 9))):
        polygon = ((F(s-2, 2), F(4-s, 2), 0), [(-1,)], {0: 0})
        assert quadratic_word_law(2, 1, [tri, polygon], 3) == {0: {1: 1-mass}, 7: {1: mass}}
    penta = ((F(3, 2), F(-1, 2), 0), [(-1,)], {0: 0})
    assert quadratic_word_law(2, 1, [tri, penta], 3) == {7: {3: F(1, 6)}, 0: {1: 1, 3: F(-1, 6)}}
    # A transient sign change, a dropped identical polynomial, a finite
    # override, and a radix-smooth input denominator tested against its shift.
    shifted = [((1, -6, 2), [(-12, 1), (0,)], {3: F(7, 2)})]
    twice = [((1, -6, 2), [(-24, 2), (0,)], {3: 7})]
    assert quadratic_word_law(2, 6, shifted, 3, 2, 1) == quadratic_word_law(2, 3, twice, 3, 2, 1)


def volume_tests():
    for widths in ((1, 2), (2, 3), (1, 2, 3)):
        volumes = [winner_volume(i, widths) for i in range(len(widths))]
        total = scalar(0)
        for volume in volumes:
            total = add(total, volume)
        assert total == scalar(1)
    w = winner_volume(0, (1, 2, 3))
    assert w == (1, F(-1, 4), F(-1, 6), F(1, 18))
    assert winner_volume(0, (1, 2)) == (1, F(-1, 4), 0, 0)
    conjugates = {tuple(x * s for x, s in zip(w, (1, e, f, e*f)))
                  for e, f in product((-1, 1), repeat=2)}
    assert len(conjugates) == 4
    primes = (2, 3, 5, 7)
    expected = {}
    for mask in range(1 << len(primes)):
        rad = 1
        for j, p in enumerate(primes):
            if mask & (1 << j):
                rad *= p
        size = mask.bit_count()
        expected[rad] = F(1-2*(size%2), rad*(1+size))
    assert box_prob((1, *primes), 0) == expected
    assert box_prob((8, 9), 0) == {1: 1, 2: F(-1, 3)}
    assert box_prob((9, 8), 0) == {2: F(1, 3)}
    # Partial negative square stream /3. Two positive competitors are integral.
    rows = []
    head = 0
    for n in range(1, 5):
        head = (head-pow(2, -n*n, 3)) % 3
        rows.append(head)
    assert rows == [1, 0, 1, 0]
    for k in range(1, 9):
        m = 1 << k
        words = [scalar(0) for _ in range(m)]
        words[-1] = scale(w, F(1, 2))
        words[0] = add(scalar(F(1, 2)), scale(w, F(-1, 2)))
        for v in (1, 2):
            words[m*v//3] = add(words[m*v//3], scalar(F(1, 4)))
        groups = [(1, [(1, 0, -1), (1, 1, -1)]),
                  (2, [(1, 0, 1)]), (3, [(1, 0, 1)])]
        expected = {j: {s: v for s, v in zip((1, 2, 3, 6), coeffs) if v}
                    for j, coeffs in enumerate(words) if any(coeffs)}
        assert word_law(2, 3, groups, k) == expected
        streams = [((a, 0, 0), [(c,)], {0: 0}) for a, c in ((1, -1), (2, 3), (3, 3))]
        assert quadratic_word_law(2, 3, streams, k) == expected
        if k > 1:
            assert [add(x, y) for x, y in zip(words[::2], words[1::2])] == previous
        previous = words
    print("three-clock winning volume (1, sqrt2, sqrt3, sqrt6)", w)


def euler_hist(family, d, values, sign, stride=1):
    """values[e % d] specifies P(e) modulo d; sign is its eventual sign."""
    o, length = order(d), 2*lcm(d, order(d))
    head = values[0] % d
    visits = Counter()
    for n in range(1, length+1):
        s = 1-2*(n%2)
        e = n*(3*n-1)//2
        row = ((e, s, 1, s), (e+n, s, 2, -s)) if family == "E" else (
            (n*(n+1)//2, (2*n+1)*s, 1, -s),)
        for e, coeff, weight, side in row:
            head = (head + coeff*values[e%d]*pow(2, -e, d)) % d
            visits[head, side*sign] += weight
    assert head == values[0] % d
    counts = [0]*4
    for (h, side), weight in visits.items():
        for u in range(o):
            v = h*pow(2, stride*u, d) % d
            counts[3 if v == 0 and side < 0 else 4*v//d] += weight
    return tuple(F(c, sum(counts)) for c in counts)


def newton_tables(d):
    moduli = []
    j = 0
    while factorial(j) % d:
        moduli.append(d//gcd(d, factorial(j)))
        j += 1
    for coeffs in product(*(range(m) for m in moduli)):
        values = []
        for x in range(d):
            term, total = 1, 0
            for j, c in enumerate(coeffs):
                total += c*term
                term *= x-j
            values.append(total % d)
        yield tuple(values)


def operator_tests():
    tables = set(newton_tables(3))
    assert tables == set(product(range(3), repeat=3))
    for family in ("E", "cube"):
        laws = {euler_hist(family, 3, v, s) for v in tables for s in (-1, 1)}
        assert len(laws) == (15 if family == "E" else 3) and not any(map(uniform, laws))
        print("all integer polynomial operators /3", family, len(laws), "laws; uniform pair", any(map(uniform, laws)))
    for d in (7, 9, 25):
        values = tuple((x*x-x+1)%d for x in range(d))
        for family in ("E", "cube"):
            h = euler_hist(family, d, values, 1)
            assert sum(h) == 1 and h[1] == h[2]
            print("P=X^2-X+1", family, d, h)
    assert euler_hist("E", 5, tuple(range(5)), 1) == tuple(F(x, 240) for x in (77,49,49,65))
    assert euler_hist("E", 5, tuple(range(5)), 1, 2) == tuple(F(x, 40) for x in (12,9,9,10))
    # Compare the independent Euler two-gap recurrence to raw quadratic input.
    streams = []
    for linear in (F(-1, 2), F(1, 2)):
        polynomial = (0, linear, F(3, 2))
        streams.append(((F(3, 2), linear, 0), [polynomial, tuple(-v for v in polynomial)], {}))
    for d in (3, 5, 7, 9):
        for stride in (1, 2):
            law = quadratic_word_law(2, d, streams, 2, stride)
            assert law == {j: {1: p} for j, p in enumerate(euler_hist("E", d, tuple(range(d)), 1, stride)) if p}


def square_stream_prefix():
    # 3Y = -S_1+3S_2+3S_3; S_a sums over positive n. Each |coefficient| <= 7.
    digits, end = 4096, 4224
    terms = Counter()
    for a, c in ((1, -1), (2, 3), (3, 3)):
        for n in range(1, isqrt(end//a)+1):
            terms[a*n*n] += c
    numerator = sum(c << (end-e) for e, c in terms.items())
    den = 3 << (end-digits)
    low, high = (numerator-7)//den, (numerator+7)//den
    assert low == high
    bits = low % (1 << digits)
    # Independent pointwise comparison. Certify the dominant tail sign where the
    # first omitted coefficient exceeds the absolute sum bound for all later ones.
    events = sorted(e for e, c in terms.items() if c)
    head, checked = 0, 0
    for j, e in enumerate(events[:-2]):
        head = (head+terms[e]*pow(2, -e, 3))%3
        nxt, following = events[j+1:j+3]
        if following-nxt < 5:
            continue
        for t in range(e, min(digits-2, nxt-8)):
            v = head*pow(2, t, 3)%3
            predicted = 7 if not v and terms[nxt] < 0 else 8*v//3
            assert predicted == ((bits >> (digits-t-3)) & 7)
            checked += 1
    assert checked > 2000
    print("finite prefix measurement: bits, ones, certified three-bit starts", digits, bits.bit_count(), checked)


def higher_powers():
    end = 1024
    euler = {0: 1}
    for n in range(1, isqrt(end)+2):
        for e in (n*(3*n-1)//2, n*(3*n+1)//2):
            if e <= end:
                euler[e] = 1-2*(n%2)
    def square(a):
        c = Counter()
        for i, x in a.items():
            for j, y in a.items():
                if i+j <= end:
                    c[i+j] += x*y
        return {i: x for i, x in c.items() if x}
    a2 = square(euler)
    a4 = square(a2)
    for n in range(end+1):
        even = n % 2 == 0
        assert (a2.get(n, 0) - (euler.get(n//2, 0) if even else 0)) % 2 == 0
        assert (a4.get(n, 0) - (a2.get(n//2, 0) if even else 0)) % 4 == 0
    for a in (a2, a4):
        # Transport every trailing power of two exactly, then aggregate collisions.
        shifted = Counter()
        for n, x in a.items():
            lowbit = abs(x) & -abs(x)
            shifted[n-lowbit.bit_length()+1] += x//lowbit
        assert sum(x << (end-n) for n, x in a.items()) == sum(x << (end-n) for n, x in shifted.items())
        print("finite power transport: nonzero before/after", len(a), sum(bool(x) for x in shifted.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit()
    if argv[1:] == ["--direct"]:
        direct_scan()
    elif argv[1:]:
        raise SystemExit("usage: python -B scripts/phase42_automata_astra.py [--direct]")
    print("fixed undilated denominators <=255 attaining pairs", dict(fixed_scan()))
    minimum_tests()
    volume_tests()
    cluster_tests()
    operator_tests()
    square_stream_prefix()
    higher_powers()
