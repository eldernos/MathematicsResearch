"""Phase 40 signed Lambert certificates. Run with python -B, with assertions enabled."""

import ast
from collections import Counter, deque
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import factorial, gcd, isqrt
from pathlib import Path


SCALE = 10**24
LIMIT = 729
CUTOFF = 4095


def power(base, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    return pow(base, exponent)


def ceil_div(n, d):
    return -(-n // d)


def odd(n):
    return n // (n & -n)


def primes(bound):
    return [n for n in range(3, bound + 1, 2)
            if all(n % d for d in range(3, isqrt(n) + 1, 2))]


def mark_bounds():
    """Lower joint masses by sign, upper sign-specific first moments, in ticks."""
    mass = {1: SCALE}
    moment = SCALE
    cap = 32
    for p in primes(CUTOFF):
        den = power(p, cap)
        local = Counter()
        for e in range(cap):
            local[odd(e + 1)] += (p - 1) * power(p, cap - 1 - e)
        update = Counter()
        for n, count in mass.items():
            for t, weight in local.items():
                if n * t <= LIMIT:
                    update[n * t] += count * weight
        mass = {n: count // den for n, count in update.items() if count >= den}
        # e+1 bounds the omitted mark, with conditional mean cap+1+1/(p-1).
        kept = sum(t * weight for t, weight in local.items())
        moment = ceil_div(moment * ((kept + cap + 1) * (p - 1) + 1), den * (p - 1))
    tail_den = 2 * (CUTOFF - 1)
    moment = ceil_div(moment * tail_den, tail_den - 3)
    result = []
    for negative in (False, True):
        masses = Counter()
        factor = F(0)
        for a in (range(2, 41) if negative else (0,)):
            t = odd(a - 1) if negative else 1
            factor += F(t, power(2, a + 1))
            for n, count in mass.items():
                if n * t <= LIMIT:
                    masses[n * t] += count * (tail_den - 1) // (tail_den * power(2, a + 1))
        if negative:
            factor += F(41, 2**41)  # sum of (a-1)/2^(a+1) from 41 onwards
        upper = ceil_div(moment * factor.numerator, factor.denominator)
        missing = upper - sum(n * count for n, count in masses.items())
        assert missing >= 0
        result.append((masses, missing))
    return result


def costs(n, positive, negative, phase, length, free, potential=0):
    period = len(positive)
    infinity = (length + 3) * (max(positive + negative) + abs(potential) + 1)
    zero, one = 0, -potential if free else infinity
    for j in range(length):
        p = positive[(phase + j) % period]
        m = negative[(phase + j) % period]
        if n >> j & 1:
            zero, one = zero + p, min(one, zero + m)
        else:
            zero, one = min(zero, one + p), one + m
    return min(zero, one + potential) if free else zero


def source_interval(p, m, laws, k, extra=1):
    period = len(p)
    lower = upper = 0
    for (masses, missing), plus, minus in zip(laws, (p, m), (m, p)):
        for n, count in masses.items():
            total = sum(costs(n, plus, minus, phase, n.bit_length() + extra, False)
                        for phase in range(period))
            lower += count * total
        # Choose the ordinary expansion on omitted mass; popcount(n) <= n.
        upper += missing * sum(plus)
    return F(lower, period * SCALE * k), F(lower + upper, period * SCALE * k)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def primitive(row):
    g = gcd(*row)
    return tuple(x // g for x in row) if g else tuple(row)


def det(rows):
    if not rows:
        return 1
    return sum(power(-1, i) * x * det([r[:i] + r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]) if x)


@cache
def path_forms(n, length):
    states = {(s, ()) for s in (0, 1)}
    for i in range(length):
        states = {(t, row + (abs(d),)) for s, row in states for t in (0, 1)
                  if abs(d := ((n >> i) & 1) + s - 2*t) <= 1}
    forms = {row for _, row in states}
    return tuple(sorted(r for r in forms if not any(
        q != r and all(a <= b for a, b in zip(q, r)) for q in forms)))


@cache
def rays(facets, length):
    points = set()
    for rows in combinations(facets, length - 1):
        v = primitive([power(-1, i) * det([r[:i] + r[i+1:] for r in rows]) for i in range(length)])
        if sum(v) < 0:
            v = tuple(-x for x in v)
        if min(v) > 0 and all(dot(v, a) >= 0 for a in facets):
            points.add(v)
    return tuple(sorted(points))


def full_dimension(points, length):
    return any(det(list(group)) for group in combinations(points, length))


def fan(length):
    facets = tuple(tuple(2 * int(i == j) - int(i == (j+1) % length)
                         for i in range(length)) for j in range(length))
    cells = {rays(facets, length): facets}
    # Complementing a block preserves its symmetric forms.
    for n in range(1 << (length - 1)):
        forms = path_forms(n, length)
        new = {}
        for points, old in cells.items():
            for r in forms:
                walls = [tuple(b-a for a, b in zip(r, q)) for q in forms if q != r]
                add = [w for w in walls if any(dot(w, v) < 0 for v in points)]
                if any(max(dot(w, v) for v in points) <= 0 for w in add):
                    continue
                constraints = tuple(sorted(set(old).union(add)))
                vertices = rays(constraints, length) if add else points
                if full_dimension(vertices, length):
                    new[vertices] = constraints
        cells = new
    return cells


def endpoint(q, upper=False, digits=9):
    scale = power(10, digits)
    scaled = q.numerator * scale
    ticks = ceil_div(scaled, q.denominator) if upper else scaled // q.denominator
    whole, frac = divmod(abs(ticks), scale)
    return f"{'-' if ticks < 0 else ''}{whole}.{frac:0{digits}d}"


def symmetric(laws):
    for length in range(1, 5):
        cells = fan(length)
        vertices = sorted(set().union(*cells))
        scores = []
        potential_checks = 0
        for w in vertices:
            profile = [costs(n,w,w,0,length,True) for n in range(1 << length)]
            total = sum(profile)
            for h in range(-12, 13):
                with_potential = sum(costs(n, w, w, 0, length, True, h)
                                     for n in range(1 << length))
                assert with_potential <= total
                potential_checks += 1
            floor = F(total, (1 << length) * sum(w))
            factor = F(length, sum(w))
            lo, hi = (x * factor for x in source_interval(w,w,laws,3))
            scores.append((w, floor, floor-hi, floor-lo, F(floor, hi), F(floor, lo)))
        print("fan", length, len(cells), len(vertices))
        assert potential_checks == 25 * len(vertices)
        print("endpoint-potential comparisons", potential_checks)
        assert (len(cells), len(vertices)) == ((1,1),(2,3),(4,8),(11,24))[length-1]
        for lower, upper in ((2,3),(4,5)):
            best = max(row[lower] for row in scores)
            near = [r for r in scores if r[upper] >= best]
            winners = (((1,),),((1,1),),((1,2,3),(2,3,1)),((1,1,2,2),))[length-1]
            assert tuple(row[0] for row in near) == winners
            assert len({row[lower:upper+1] for row in near}) == 1
            assert max(row[3] for row in scores) < 0
            print("margin" if lower == 2 else "ratio", [(r[0],str(r[1]),endpoint(r[lower]),endpoint(r[upper],True)) for r in near])
        print("rays",vertices)
        print("chambers (zero-based ray indices)", [
            tuple(vertices.index(v) for v in cell) for cell in sorted(cells)])


def flagship(laws):
    p, m, h = (2,1,2,1), (1,2,4,2), -1
    for row in (p,m):
        assert all(row[(i+1)%4] <= 2*x for i,x in enumerate(row))
    profile = [costs(n,p,m,0,4,True,h) for n in range(16)]
    floor = F(sum(profile), 16)
    _, high = source_interval(p,m,laws,3)
    margin = floor - 4*high
    tv = F(margin, max(profile)-min(profile))
    print("base 16 profile", profile, "floor", floor, "cost per digit <=", endpoint(4*high,True),
          "TV >=", endpoint(tv), "TV exact certificate",tv)
    assert profile == [0,2,1,3,2,4,3,2,1,3,2,4,3,2,1,0]
    assert tv == F(18053127520463640709457,2000000000000000000000000)


def cdf(u, mesh=128):
    """Bracket the one-tag recurrence for r=0,...,24.

    Each CDF is nonincreasing in the cutoff parameter, so left sums are
    upper bounds and right sums are lower bounds. In the right sum the
    last term is the unknown itself, leaving n-1 on the left.
    """
    low = [deque((0,), maxlen=mesh + 1) for _ in range(25)]
    high = [deque((0,), maxlen=mesh + 1) for _ in range(25)]
    for n in range(u * mesh + 1):
        if n <= mesh:
            a = b = [SCALE] * 25
        else:
            a = [(s[-1] - s[1] + (low[i-1][1] - SCALE if i else 0)) // (n-1)
                 for i, s in enumerate(low)]
            b = [ceil_div(s[-1] - s[0] + (high[i-1][0] if i else 0), n)
                 for i, s in enumerate(high)]
        for row, upper, x, y in zip(low, high, a, b):
            assert 0 <= x <= y <= SCALE
            row.append(row[-1] + x)
            upper.append(upper[-1] + y)
    return [F(x, SCALE) for x in a], [F(x, SCALE) for x in b]


def chernoff(level, order, tilt):
    # Ein(tilt) = sum tilt^j/(j*j!). Ratios after term 31 are <= tilt/32.
    ein = sum(F(power(tilt, j), j*factorial(j)) for j in range(1, 31))
    ein += F(tilt**31 * 32, 31 * factorial(31) * (32 - tilt))
    x = level * tilt - order * ein
    assert x > 0
    # The positive 46-term exponential sum bounds exp(x) below.
    return F(1, sum(F(power(x, j), factorial(j)) for j in range(46)))


def historical_credit_cap(k, raw, extra, low):
    """Majorize every candidate in the published companion maximization."""
    # log(185) >= 5.22 by the lower atanh series after range reduction.
    log_lower = sum(F(2, 2*j+1) * (7*power(F(1,3), 2*j+1) + power(F(57,313), 2*j+1))
                    for j in range(12))
    assert log_lower > F(522,100)
    best = F(0)
    for gap in range(15):
        loss = min(sum(low[:a]) + F(522,100) - a - gap + sum(low[:a+gap])
                   for a in range(len(low)-gap))
        # Includes the older gap-zero single-window search up to width 6k.
        for core in range(1,6*k+1):
            width = core + gap
            if width < 2:
                continue
            x = F(F(core,4) + extra,k)
            exp_lower = sum(F(power(-x, j), factorial(j)) for j in range(16))
            value = F(1-exp_lower-F(loss,4*k)-F(raw,k),width-1)
            best = max(best,value)
    return best


def binary(laws):
    bad = 4 * chernoff(F(32,6), 1, 3) + F(1,10**6)
    gamma = F(1,6)
    y = F(1-2*gamma,2) - F(1,10000)
    assert 2*gamma + 2*y < 1
    factor = F(1+F(1,10**7),1-chernoff(y*32,2,2))
    low, high = cdf(32)
    historic_low, _ = cdf(185)
    masses, missing = laws[1]
    # Inherited selector endpoints in scripts/phase39_lambert_exploitation_sol.py.
    # The right displacement endpoints are the retained cutoffs in Wave I §4.
    for k, right, old in ((14,7,508445581794),(15,6,508107154440)):
        if k == 14:
            raw = upper = F(1,4)
            self_pairs = extra = F(0)
        else:
            raw = sum(F(count*n.bit_count(),SCALE) for n,count in masses.items())
            upper = raw + F(missing,SCALE)
            kernel = sum(F(count,1 << (j-i)) for n,count in masses.items()
                         for j in range(n.bit_length()) for i in range(j)
                         if (n >> i) & (n >> j) & 1)
            self_pairs = F(4*(kernel+missing),3*SCALE*k)
            extra = F(masses[3]+2*masses[5]+missing,SCALE)
        failed = bad + high[0] + 1 - low[right]
        rate = F(upper,k)
        pair_charge = F(2,3)*(2*(right-1)+3)*rate**2*factor
        credit = F(raw,k) - 2*rate*failed - self_pairs - pair_charge
        old_cap = historical_credit_cap(k,raw,extra,historic_low)
        new = F(old,10**12) + old_cap - credit
        print("binary",k,"prior credit <=",endpoint(old_cap,True),"new credit >=",
              endpoint(credit),"f1 <=",endpoint(new,True))
        assert F(1,2) < new < F(old,10**12)
        assert endpoint(new,True) == {14:"0.507627021",15:"0.507339998"}[k]
        assert endpoint(credit) == {14:"0.014449514",15:"0.013504572"}[k]
        assert endpoint(old_cap,True) == {14:"0.013630954",15:"0.012737416"}[k]


def further_checks(laws):
    # A signed period-three result that approaches the base-8 obstruction.
    p,m,h = (1,2,4),(6,12,3),1
    floor = F(sum(costs(n,p,m,0,3,True,h) for n in range(8)),8)
    _,upper = source_interval(p,m,laws,3,extra=3)
    print("asymmetric base 8",floor,"upper cost per block",endpoint(3*upper,True))
    assert floor == F(21,8) and endpoint(3*upper,True) == "2.744308029"
    # Opposite signs in a common and an adjacent column for every allowed difference.
    u, spacing = 1024, 6
    plus = tuple(j*(spacing+1) for j in range(spacing))
    minus = set(range(0,2*u+max(plus)+spacing+1,spacing))
    for d in range(2*u+1):
        exact = [d+x for x in plus if d+x in minus]
        near = [d+x for x in plus if d+x+1 in minus]
        assert exact and near and exact[0] != near[0]+1
    for order in (2, 3, 4):
        assert F(order, 16) + F(2*32+5, u) < 1
        trim_loss = F(16 * order, u)
        band_loss = 4 * power(4, order) * power(F(3 * order, 32), 32)
        assert F(1, 8) + trim_loss + (1 + band_loss) * band_loss < F(1, 2)
        assert 1 + band_loss < 2
    print("collision budget: 2049 offsets; nominal moment orders 2, 3, 4")
    # Sign densities of a mixture of iid binary recodings.
    mix = F(152,251)
    plus_rate = mix*F(5,16) + (1-mix)*F(1,6)
    minus_rate = mix*F(1,16) + (1-mix)*F(1,6)
    assert (plus_rate,minus_rate) == (F(64,251),F(26,251))
    common = sum(F(1,power(2, a+1)) for a in (2,3,5))
    obstruction = min(F(F(1,2),plus_rate),F(common,minus_rate)) + 2*(F(1,4)-common)
    assert obstruction == F(263,128) > 2
    mix = F(8,17)
    assert mix*F(5,16) + (1-mix)*F(1,6) == F(4,17)
    assert mix*F(1,16) + (1-mix)*F(1,6) == F(2,17)


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    functions = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    allowed = functions | set(
        "Counter F Path abs all any combinations deque divmod enumerate factorial gcd "
        "int isinstance isqrt len list max min pow print range set sorted str sum tuple zip".split())
    methods = set("add append bit_count bit_length dump index items parse read_text split startswith union walk".split())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex))
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div)
            if isinstance(node.op, ast.Pow):
                assert isinstance(node.right, ast.Constant) and node.right.value >= 0
        if isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, ast.Div)
        if isinstance(node, ast.Call):
            target = node.func
            assert ((isinstance(target, ast.Name) and target.id in allowed) or
                    (isinstance(target, ast.Attribute) and target.attr in methods)), ast.dump(target)
        if isinstance(node, ast.Attribute):
            assert not node.attr.startswith("__")
        if isinstance(node, ast.Import):
            assert all(a.name == "ast" and a.asname is None for a in node.names)
        if isinstance(node, ast.ImportFrom):
            safe = {"collections": ("Counter","deque"), "fractions": ("Fraction",),
                    "functools": ("cache",), "itertools": ("combinations",),
                    "math": ("factorial","gcd","isqrt"), "pathlib": ("Path",)}
            assert node.level == 0 and all(a.name in safe[node.module] and
                   (a.asname is None or (a.name,a.asname) == ("Fraction","F")) for a in node.names)


if __name__ == "__main__":
    audit()
    laws = mark_bounds()
    flagship(laws)
    symmetric(laws)
    binary(laws)
    further_checks(laws)
