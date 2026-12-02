"""Exact finite certificates for Phase 41, Wave I, tracks K and L."""
import ast
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path


def audit(source):
    bindings = {"collections": {"Counter"}, "fractions": {"Fraction"},
                "math": {"gcd", "isqrt", "lcm"}, "pathlib": {"Path"}}
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__", "round"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise ValueError("inexact literal")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise ValueError("use exact helpers")
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") in forbidden:
            raise ValueError("inexact or dynamic call")
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "pow":
            if len(node.args) != 3 or isinstance(node.args[2], ast.Constant) and node.args[2].value is None:
                raise ValueError("use modular pow or checked integer_power")
        if isinstance(node, ast.Import) and any(a.name != "ast" for a in node.names):
            raise ValueError("import")
        if isinstance(node, ast.ImportFrom) and any(
            a.name not in bindings.get(node.module, set()) for a in node.names
        ):
            raise ValueError("import")


def integer_power(base, exponent):
    if type(base) is not int or type(exponent) is not int or exponent < 0:
        raise ValueError("nonnegative integer exponent required")
    return int.__pow__(base, exponent)


def order(b, d):
    assert gcd(b, d) == 1
    length = 1
    while pow(b, length, d) != 1 % d:
        length += 1
    return length


def rows(family, k):
    sign = 1 - 2 * (k % 2)
    if family == "cube":
        return [(k * (k + 1) // 2, sign * (2 * k + 1), 1, -sign)]
    if family == "theta":
        return [(k * k, 2, 1, 1)]
    assert family == "euler"
    left = k * (3 * k - 1) // 2
    return [(left, sign, 1, sign), (left + k, sign, 2, -sign)]


def law(family, b, d, polynomial, stride=1):
    """Terms are (degree, multiplier). Row zero supplies the constant term."""
    o = order(b, d)
    length = 2 * lcm(d, o)
    leading_sign = 1 if max(polynomial)[1] > 0 else -1
    inverses = [pow(b, -i, d) for i in range(o)]
    initial = sum(c for j, c in polynomial if j == 0) % d
    head = initial
    heads = Counter()
    for k in range(1, length + 1):
        for t, c, weight, side in rows(family, k):
            value = sum(a * pow(t, j, d) for j, a in polynomial)
            head = (head + c * value * inverses[t % o]) % d
            heads[head, side * leading_sign] += weight
    g = gcd(d, head - initial)
    reduced = Counter()
    for (u, side), w in heads.items():
        reduced[u % g, side] += w
    lifted = Counter()
    for (u, side), w in reduced.items():
        for v in range(u, d, g):
            lifted[v, side] += w
    # Rotate absolute starts n = stride*i, independently of the row.
    atoms = Counter()
    multiplier = pow(b, stride, d)
    while lifted:
        (u, side), total = lifted.popitem()
        orbit = [u]
        v = u * multiplier % d
        while v != u:
            orbit.append(v)
            total += lifted.pop((v, side), 0)
            v = v * multiplier % d
        for v in orbit:
            atoms[v, side] += Fraction(total, len(orbit))
    return atoms, g


def words(atoms, b, d, s):
    size = integer_power(b, s)
    counts = [0] * size
    for (v, side), weight in atoms.items():
        index = size - 1 if v == 0 and side < 0 else size * v // d
        counts[index] += weight
    total = sum(counts)
    return tuple(Fraction(c, total) for c in counts)


def direct(family, b, d, polynomial, s, stride, stretch=1):
    # Uncompressed recurrence in the actual, unnormalized radix head.
    o = order(b, d)
    length = 2 * lcm(o, d)
    size = integer_power(b, s)
    counts = [0] * size
    initial = sum(c for j, c in polynomial if j == 0) % d
    head, previous = initial, 0
    for k in range(1, d * length + 1):
        for t, c, w, side in rows(family, k):
            position = stretch * t
            head = (head * pow(b, position - previous, d) +
                    c * sum(a * pow(t, j, d) for j, a in polynomial)) % d
            previous = position
            first = (-position) % stride
            for i in range(o):
                v = head * pow(b, first + stride * i, d) % d
                index = size - 1 if not v and side * max(polynomial)[1] < 0 else size * v // d
                counts[index] += w
        if k % length == 0 and head == initial * pow(b, previous, d) % d:
            break
    else:
        raise AssertionError("cycle failed to close")
    return tuple(Fraction(x, sum(counts)) for x in counts)


def derivative_tests():
    simple = {}
    for f in ("euler", "cube"):
        simple[f] = [d for d in range(1, 82, 2)
                     if words(law(f, 2, d, [(1, 1)])[0], 2, d, 1)[1] == Fraction(1, 2)]
    assert simple["euler"] == [1, 7, 23, 31, 47, 49, 71, 73, 79]
    assert simple["cube"] == sorted(simple["euler"] + [3, 21, 69])
    for f in ("euler", "cube", "theta"):
        for b, d in ((2, 1), (2, 5), (2, 9), (2, 15), (3, 8), (4, 7)):
            for stride in (1, 2):
                for polynomial in ([(1, 1)], [(3, 1)], [(0, 3), (2, -1)]):
                    atoms, g = law(f, b, d, polynomial, stride)
                    dist = words(atoms, b, d, 2)
                    assert dist == direct(f, b, d, polynomial, 2, stride)
                    smaller = words(law(f, b, g, polynomial, stride)[0], b, g, 2)
                    assert (len(set(smaller)) == 1) == (len(set(dist)) == 1)
    for f in ("euler", "cube"):
        for d, period in ((3, 2), (11, 10)):
            for j in range(1, period + 1):
                assert len(set(words(law(f, 2, d, [(j, 1)])[0], 2, d, 2))) > 1
    for d in (3, 21, 69, 147):
        for j in (1, 2, 7):
            masses = words(law("cube", 2, d, [(j, 1)])[0], 2, d, 2)
            assert sum(masses[2:]) == Fraction(1, 2) and Fraction(1, 4) not in masses
    for f in ("cube", "euler"):
        print(f, "simple binary denominators through 81:", simple[f])
    for f, expected in (("euler", Fraction(83, 168)), ("cube", Fraction(141, 280))):
        assert words(law(f, 2, 35, [(1, 1)])[0], 2, 35, 1)[1] == expected
    for f in ("euler", "cube"):
        for b, d in ((2, 35), (2, 45), (3, 77), (4, 63)):
            local_tables = {}
            for prime, exponent in factors(d):
                modulus = integer_power(prime, exponent)
                half = lcm(modulus, order(b, modulus))
                table, first_half, local_head = [], [], 0
                for k in range(1, 2*half+1):
                    record = []
                    for i, (t, c, _, _) in enumerate(rows(f, k)):
                        delta = c*pow(t, 3, modulus)*pow(b, -t, modulus) % modulus
                        if k > half:
                            assert (delta + first_half[k-half-1][i]) % modulus == 0
                        local_head = (local_head+delta) % modulus
                        record.append((delta, local_head))
                    if k <= half:
                        first_half.append([x for x, _ in record])
                    table.append([v for _, v in record])
                assert local_head == 0
                local_tables[modulus] = table
            head = 0
            for k in range(1, 1+lcm(*(len(tab) for tab in local_tables.values()))):
                for i, (t, c, _, _) in enumerate(rows(f, k)):
                    head = (head+c*pow(t, 3, d)*pow(b, -t, d)) % d
                    for modulus, tab in local_tables.items():
                        assert head % modulus == tab[(k-1) % len(tab)][i]
    for stride in (1, 2):
        print("euler d=5, stride", stride, *words(law("euler", 2, 5, [(1, 1)], stride)[0], 2, 5, 2))
    polynomial = [(10, 1)]
    raw, _ = law("euler", 256, 17, polynomial)
    assert raw[0, 1] == raw[0, -1] == 5
    assert [raw[v, 1]+raw[v, -1] for v in range(1, 17)] == [
        10, 6, 14, 2, 4, 4, 6, 0, 0, 6, 4, 4, 2, 14, 6, 10]
    rotated = Counter()
    for (v, side), mass in raw.items():
        for i in range(8):
            rotated[v * pow(2, i, 17) % 17, side] += mass
    triples = words(rotated, 2, 17, 3)
    assert triples == direct("euler", 2, 17, polynomial, 3, 1, stretch=8)
    assert tuple(204*f for f in triples) == (28, 23, 28, 23, 23, 28, 23, 28)
    assert set(words(rotated, 2, 17, 2)) == {Fraction(1, 4)}
    aligned = direct("euler", 2, 17, polynomial, 2, 2, stretch=8)
    assert tuple(102*f for f in aligned) == (29, 22, 22, 29)
    print("D^10 E(1/256)/17: overlapping triples", *triples, "aligned pairs", *aligned)


def mixed_one_frequency():
    d = 3
    period = order(2, d)
    row_period = 2*lcm(d, period)

    # The cube head stays at zero. Its two signs have equal unit-length intervals.
    cube_sides = Counter()
    for k in range(1, row_period+1):
        for t, c, w, side in rows("cube", k):
            assert t*c % d == 0 and w == 1
            cube_sides[side] += 1
    assert cube_sides[1] == cube_sides[-1] and cube_sides[1] > 0

    head = total = 0
    zero_sides = Counter()
    for k in range(1, row_period+1):
        for t, c, w, side in rows("euler", k):
            head = (head + t*c*pow(2, -t, d)) % d
            total += w
            if head == 0:
                zero_sides[w, side] += w
            else:
                assert {head*pow(2, i, d) % d for i in range(period)} == {1, 2}
    assert head == 0 and total == 36
    assert zero_sides == {(1, 1): 6, (2, 1): 4, (2, -1): 4}

    # (a, b) denotes a + b*sqrt(3). Integrate max(0, 1-sqrt(3)*x)
    # over the Euler distance x, uniform on [0, width].
    rational, radical = Fraction(1, 2), Fraction(0)
    for (weight, side), count in zero_sides.items():
        width = Fraction(weight, 3)
        if 3*width*width <= 1:
            wins = (1, -width*Fraction(1, 2))
        else:
            wins = (0, Fraction(1, 6*width))
        bias_weight = Fraction(-side*count, 2*total)
        rational += bias_weight*wins[0]
        radical += bias_weight*wins[1]
    fractional = (rational, radical)
    magnitude = (1-rational, -radical)
    assert fractional == (Fraction(5, 12), Fraction(1, 72))
    assert magnitude == (Fraction(7, 12), Fraction(-1, 72))
    print(f"Mixed derivative one-frequency (a, b) for a + b*sqrt(3): "
          f"fractional part ({rational}, {radical}), magnitude ({magnitude[0]}, {magnitude[1]})")


def lattice_test(hexagonal):
    limit = 768
    c, h = (3, 6) if hexagonal else (2, 4)
    coeff = [0] * (limit + 1)
    radius = 2 * isqrt(limit) + 2
    for x in range(-radius, radius + 1):
        for y in range(-radius, radius + 1):
            n = x*x + y*y + (x*y if hexagonal else 0)
            if n <= limit:
                coeff[n] += 1
    cases = 0
    for d in range(1, 2*h + 1):
        if 2*h % d:
            continue
        for b in range(2, 12):
            if gcd(d, b) > 1:
                continue
            head = 0
            for n, count in enumerate(coeff):
                head = (b * head + count) % d
                rays = isqrt(n) + isqrt(n // c)
                assert head == pow(b, n, d) * (1 + h*rays) % d
                cases += 1
    return cases


def actual_binary_prefix():
    digits, cutoff = 4096, 640
    numerator = 0
    k = 1
    while True:
        terms = rows("euler", k)
        if terms[0][0] > cutoff:
            break
        for t, c, _, _ in terms:
            if t <= cutoff:
                numerator += (c * integer_power(t, 10)) << (8*(cutoff-t))
        k += 1
    # In units 2^(-8*cutoff), even summing all subsequent integer
    # exponents costs at most (cutoff+1)^10: successive terms halve.
    assert 2*integer_power(cutoff+2, 10) <= 256*integer_power(cutoff+1, 10)
    error = integer_power(cutoff+1, 10)
    scale = 17 << (8*cutoff-digits)
    low = (numerator-error) // scale
    high = (numerator+error) // scale
    assert low == high < 0
    bits = format(low % (1 << digits), "0" + str(digits) + "b")
    pairs = Counter(bits[i:i+2] for i in range(digits-1))
    print(f"Finite sanity check: {digits}-bit fractional prefix, overlapping pair counts",
          sorted(pairs.items()))


def eta_coeffs(r, n):
    """Logarithmic derivative and exact division."""
    sigma = [0] * (n + 1)
    for t in range(1, n + 1):
        for k in range(t, n + 1, t):
            sigma[k] += t
    a = [1]
    for k in range(1, n + 1):
        value, remainder = divmod(-r * sum(sigma[i] * a[k-i] for i in range(1, k+1)), k)
        assert remainder == 0
        a.append(value)
    return a


def factors(n):
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


def v2(x):
    assert x
    return (x & -x).bit_length() - 1


def higher_power_tests():
    for r in (4, 6, 8):
        a = eta_coeffs(r, 1024)
        h, weight = 24 // r, r // 2
        widths = Counter()
        for n, value in enumerate(a):
            m = h*n+1
            assert value % 2 == int(isqrt(m)*isqrt(m) == m and m % 2 == 1)
            local = 1
            for p, e in factors(m):
                trace = a[(p-1)//h] if p % h == 1 else 0
                character = -1 if r == 6 and p % 4 == 3 else 1
                determinant = character * integer_power(p, weight-1)
                previous, term = 1, trace
                for _ in range(2, e+1):
                    previous, term = term, trace*term - determinant*previous
                if p % 2 and trace and e % 2:
                    assert v2(term) == v2(trace) + v2((e+1)//2)
                local *= term
            assert local == value
            if value:
                widths[abs(value).bit_length()] += 1
        print("power", r, "supported", sum(widths.values()), "width histogram", sorted(widths.items()))


def gap_tests():
    coefficients = eta_coeffs(2, 4096)
    support = [12*i+1 for i, a in enumerate(coefficients) if a]
    gaps = dict(zip(support, [0] + [b-a for a,b in zip(support, support[1:])]))
    x = 12*4096+1
    size = len(support)
    p, q = 13, 37
    starts = [m for m in support if q*m <= x]
    for t in (1, 2, 4, 64):
        # Integer scaling of A_X*(T-G/A_X)_+ by S_X.
        cap = t*x
        u = {m: max(0, cap-size*g) for m,g in gaps.items()}
        total = sum(u.values())
        both = single = inherited = covariance = 0
        for m in starts:
            if m > 1:
                assert gaps[p*m] <= p*gaps[m] and gaps[q*m] <= q*gaps[m]
                if 2*q*size*gaps[m] <= cap:
                    inherited += 1
                    assert 2*min(u[p*m],u[q*m]) >= cap
            left, right = u[p*m], u[q*m]
            both += left*right
            single += left+right
            covariance += (size*left-total)*(size*right-total)
        assert covariance == size*size*both - size*total*single + len(starts)*total*total
        assert 4*both >= cap*cap*inherited and single <= 2*total
        if t == 64:
            assert inherited > 0
        print("gap cap", t, "shared short predecessors", inherited, "cross moment / S_X",
              Fraction(covariance, integer_power(size, 3)*x*x))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit(Path(__file__).read_text(encoding="utf-8"))
    for snippet in ("1.25", "2/3", "2**-1", "pow(2,-1)", "float(1)",
                    "import cmath", "from math import sin"):
        try:
            audit(snippet)
        except ValueError:
            continue
        raise AssertionError(snippet)
    derivative_tests()
    mixed_one_frequency()
    actual_binary_prefix()
    print("square and hexagonal head identities:", lattice_test(False), lattice_test(True))
    gap_tests()
    higher_power_tests()
    print("Exact checks passed.")
