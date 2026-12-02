"""Exact residue laws and independent rational-prefix checks for Phase 41 Q."""

import ast
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path


def audit():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    imports = {
        "collections": {"Counter"},
        "fractions": {"Fraction"},
        "itertools": {"product"},
        "math": {"gcd", "isqrt", "lcm"},
        "pathlib": {"Path"},
    }
    calls = {
        "Counter", "F", "Path", "RuntimeError", "abs", "all", "dict", "divmod",
        "format", "gcd", "int", "isinstance", "isqrt", "lcm", "len", "list", "max",
        "min", "pow", "print", "product", "range", "reversed", "sorted", "str",
        "sum", "tuple", "type", "zip",
    }
    methods = {"__floor__", "append", "bit_length", "extend", "get", "items", "join", "keys", "total"}
    attributes = methods | {"args", "asname", "attr", "body", "func", "id", "keywords", "level",
                            "module", "name", "names", "op", "right", "value", "read_text"}
    definitions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in {int, str, bool, type(None)}, node
        assert not isinstance(node, (ast.Div, ast.Lambda)), node
        if isinstance(node, ast.Import):
            assert all(item.name == "ast" and item.asname is None for item in node.names), node
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0 and node.module in imports, node
            assert all(item.name in imports[node.module] and
                       item.asname == ("F" if item.name == "Fraction" else None)
                       for item in node.names), node
        if isinstance(node, ast.Attribute):
            assert (node.attr in attributes or
                    isinstance(node.value, ast.Name) and node.value.id == "ast"), node
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert not isinstance(node.right, ast.UnaryOp), node
        if isinstance(node, ast.Call):
            target = node.func
            if isinstance(target, ast.Name):
                assert target.id in calls or target.id in definitions, node
                if target.id == "pow":
                    assert len(node.args) == 3 and not node.keywords, node
            else:
                assert isinstance(target, ast.Attribute), node
                assert (target.attr in methods or
                        isinstance(target.value, ast.Name) and target.value.id == "ast"
                        and target.attr in {"parse", "walk"} or
                        isinstance(target.value, ast.Call)
                        and isinstance(target.value.func, ast.Name)
                        and target.value.func.id == "Path" and target.attr == "read_text"), node
    print("AST: 0 float/complex literals, 0 true divisions, 0 inexact calls")


def order(b, d):
    assert gcd(b, d) == 1
    o = 1
    while pow(b, o, d) != 1 % d:
        o += 1
    return o


def row(family, n):
    """Exponent, coefficient, relative gap slope, next coefficient's sign."""
    sign = (-1) ** n
    if family in ("psi", "tri", "cube"):
        c = {"psi": 1, "tri": sign, "cube": sign * (2*n + 1)}[family]
        return [(n*(n+1)//2, c, 1, 1 if family == "psi" else -sign)]
    if family in ("phi", "theta"):
        c = sign if family == "phi" else 1
        return [(n*n, 2*c, 1, -sign if family == "phi" else 1)]
    plus, minus, next_plus = {
        "pent": (1, -1, 1),
        "signed": (sign, sign, -sign),
        "euler": (sign, -sign, -sign),
    }[family]
    return [(n*(3*n+1)//2, plus, 2, minus),
            ((n+1)*(3*n+2)//2, minus, 1, next_plus)]


def columns(family, j, b, d, dilation=1, multiplier=1):
    """Conditional oriented grid laws, indexed by the common digit clock."""
    o = order(b, d)
    period = lcm(2*d, 2*o)
    initial = -multiplier if family in ("phi", "theta") and j == 0 else 0
    head = initial
    records = []
    for n in range(period):
        for t, c, weight, following in row(family, n):
            t *= dilation
            head = (head + multiplier*c*t**j*pow(b, -t, d)) % d
            records.append((head, weight, following))
    drift = (head-initial) % d
    normalized = Counter()
    for h in range(d//gcd(drift, d)):
        for r, weight, following in records:
            normalized[(r+h*drift) % d, following < 0] += weight
    total = normalized.total()
    result = []
    for u in range(o):
        col = Counter()
        for (r, negative), weight in normalized.items():
            v = r*pow(b, u, d) % d
            col[F(d if negative and v == 0 else v, d)] += F(weight, total)
        result.append(col)
    return result


def average(cols):
    law = Counter()
    for col in cols:
        for r, w in col.items():
            law[r] += w*F(1, len(cols))
    assert law.total() == 1
    return law


def skew_joint(left, right):
    period = lcm(len(left), len(right))
    cols = []
    for t in range(period):
        cols.append({(r, s): v*w for r, v in left[t % len(left)].items()
                     for s, w in right[t % len(right)].items()})
    return average(cols)


def bucket(r, size):
    return min(size-1, (r*size).__floor__())


def words(law, size):
    out = Counter()
    for r, w in law.items():
        out[bucket(r, size)] += w
    return out


def word_pairs(law, size):
    out = Counter()
    for (r, s), w in law.items():
        out[bucket(r, size), bucket(s, size)] += w
    return out


def discrepancy(law):
    """Absolute box discrepancy with independently movable faces."""
    corners = list(zip(*law))
    intervals = []
    for axis in corners:
        cuts = sorted({0, 1, *axis})
        intervals.append([(a, z) for a in cuts for z in cuts if a <= z])
    best = F(0)
    for box in product(*intervals):
        volume = F(1)
        for a, z in box:
            volume *= z-a
        closed = sum(w for p, w in law.items()
                     if all(a <= x <= z for x, (a, z) in zip(p, box)))
        opened = sum(w for p, w in law.items()
                     if all(a < x < z for x, (a, z) in zip(p, box)))
        best = max(best, closed-volume, volume-opened)
    return best


def direct_terms(family, end):
    """Separate evaluation from the defining one-sided sums / mod-12 signs."""
    if family in ("pent", "signed", "euler"):
        signs = {"pent": (1, -1, 1, -1), "signed": (1, 1, -1, -1),
                 "euler": (1, -1, -1, 1)}[family]
        char = dict(zip((1, 5, 7, 11), signs))
        for m in range(1, isqrt(24*end+1)+1):
            if m % 12 in char:
                # The unsigned-branch split depends on m mod 6.
                yield (m*m-1)//24, char[m % 12]
    elif family in ("phi", "theta"):
        yield 0, 1
        for n in range(1, isqrt(end)+1):
            yield n*n, 2*(-1)**n if family == "phi" else 2
    else:
        for n in range((isqrt(8*end+1)-1)//2+1):
            c = 1 if family == "psi" else (-1)**n
            yield n*(n+1)//2, c*(2*n+1 if family == "cube" else 1)


def enclosed_digits(terms, b, d, count, radius):
    """Truncate at twice the requested length, then round both rational endpoints."""
    end = 2*count
    if b == 2:
        numerator = sum(c << (end-t) for t, c in terms)
        scale = d << (end-count)
    else:
        numerator = sum(c*b**(end-t) for t, c in terms)
        scale = d*b**(end-count)
    lo, hi = (numerator-radius)//scale, (numerator+radius)//scale
    assert lo == hi
    digits = lo % b**count
    if b == 2:
        return format(digits, "0%db" % count)
    # Convert in short chunks to avoid quadratic single-digit division.
    blocks = []
    for offset in range(0, count, 32):
        width = min(32, count-offset)
        digits, chunk = divmod(digits, b**width)
        block = []
        for _ in range(width):
            chunk, digit = divmod(chunk, b)
            block.append(str(digit))
        blocks.append("".join(reversed(block)))
    return "".join(reversed(blocks))


def prefix(family, j, b, d, dilation=1, multiplier=1, count=65536):
    end = 2*count
    terms = ((t*dilation, multiplier*c*(t*dilation)**j)
             for t, c in direct_terms(family, end//dilation))
    # |a_e| <= 4*multiplier*(e+1)^(j+1), with at most one term per e.
    # At e > end successive terms of this majorant have ratio <= 3/4.
    assert 2*(end+3)**(j+1) <= 3*(end+2)**(j+1)
    return enclosed_digits(terms, b, d, count, 16*multiplier*(end+2)**(j+1))


def observed(stream, b, length):
    return [int(stream[t:t+length], b) for t in range(len(stream)-length+1)]


def compare(sample, predicted, tolerance):
    histogram = Counter(sample)
    count = histogram.total()
    error = max(abs(F(histogram[w], count)-predicted[w])
                for w in histogram.keys() | predicted.keys())
    assert error <= tolerance, (error, tolerance)
    return error


def check_interiors(stream, family, j, b, d, length, dilation=1, multiplier=1):
    # Compare individual certified words against their oriented residue predictions.
    sample = observed(stream, b, length)
    size = b**length
    threshold = 16*multiplier*(2*len(stream)+2)**(j+1)*size
    guard = 1
    while b**guard <= threshold:
        guard += 1
    head = -multiplier if family in ("phi", "theta") and j == 0 else 0
    n = 0
    checked = 0
    while True:
        entries = row(family, n)
        ends = [entry[0] for entry in entries[1:]] + [row(family, n+1)[0][0]]
        for (t, c, _, following), end in zip(entries, ends):
            t *= dilation
            if t >= len(sample):
                assert 4*checked > len(sample)
                return checked
            head = (head + multiplier*c*t**j*pow(b, -t, d)) % d
            residue = head*pow(b, t, d) % d
            for start in range(t, min(end*dilation-guard, len(sample))):
                expected = size-1 if not residue and following < 0 else size*residue//d
                assert sample[start] == expected
                residue = b*residue % d
                checked += 1
        n += 1


def oriented_prefix_indices(stream, count, d):
    """Round ten certified digits at each shift to the nearest grid index in [0, d]."""
    width = 10
    scale = 2 ** width
    lookup = [(d*word+scale//2)//scale for word in range(scale)]
    return (lookup[int(stream[t:t+width], 2)] for t in range(count))


def check_joints():
    count = 2 ** 19
    prefixes = {}
    max_word_error = F(0)
    max_site_error = F(0)
    for left, right, j, d, masses, disc in (
            ("euler", "tri", 0, 1, (1, 1, 1, 1), 1),
            ("euler", "cube", 0, 1, (1, 1, 1, 1), 1),
            ("euler", "theta", 0, 1, (1, 0, 1, 0), 1),
            ("tri", "cube", 0, 1, (1, 0, 0, 1), 1),
            ("euler", "cube", 1, 7, (1, 1, 1, 1), F(55, 147)),
            ("tri", "pent", 0, 3, (2, 3, 1, 2), F(9, 16))):
        lc, rc = columns(left, j, 2, d), columns(right, j, 2, d)
        if (left, right) == ("tri", "cube"):
            law = {(r, r): w for r, w in average(lc).items()}
        else:
            law = skew_joint(lc, rc)
        digit_law = word_pairs(law, 2)
        assert [digit_law[p]*sum(masses) for p in product(range(2), repeat=2)] == list(masses)
        assert discrepancy(law) == disc
        for family in (left, right):
            key = family, j, d
            if key not in prefixes:
                prefixes[key] = prefix(family, j, 2, d, count=count+9)
        x, y = prefixes[left, j, d], prefixes[right, j, d]
        for length in (1, 2):
            end = count+length-1
            error = compare(zip(observed(x[:end], 2, length), observed(y[:end], 2, length)),
                            word_pairs(law, 2**length), F(1, 100))
            max_word_error = max(max_word_error, error)
        print(left, right, j, d, "joint", sorted(digit_law.items()), "D", disc)
        if d > 1:
            clock_vectors = {
                3: ((1, 2, 1, 0), (1, 5, 2, 4)),
                7: ((17, 8, 14, 24, 24, 14, 8, 17), (3, 2, 10, 6, 6, 10, 2, 3)),
            }
            for col, vector in zip((lc[0], rc[0]), clock_vectors[d]):
                assert tuple(sum(vector)*col[F(i, d)] for i in range(d+1)) == vector
            rounded = Counter(zip(oriented_prefix_indices(x, count, d),
                                  oriented_prefix_indices(y, count, d)))
            empirical = Counter({(F(i, d), F(j, d)): F(hits, count)
                                 for (i, j), hits in rounded.items()})
            error = max(abs(empirical[p]-law[p]) for p in empirical.keys() | law.keys())
            assert error <= F(1, 500), (d, error)
            max_site_error = max(max_site_error, error)
            limiting_deficit = 1-sum(w for (r, s), w in law.items() if 0 < r < 1 and 0 < s < 1)
            measured_deficit = 1-sum(w for (r, s), w in empirical.items() if 0 < r < 1 and 0 < s < 1)
            assert limiting_deficit == disc
            assert abs(measured_deficit-disc) <= F(1, 200), (d, measured_deficit, disc)
            measured_disc = discrepancy(empirical)
            assert abs(measured_disc-disc) <= F(1, 200), (d, measured_disc, disc)
            boxes = ((d+1)*(d+2)//2)**2
            print("  clock-zero vectors", clock_vectors[d], "boxes", boxes,
                  "rounded open-square deficit", measured_deficit, "rounded D", measured_disc)
    print("6 paired checks at", count, "shifts each; max word / site-pair error",
          max_word_error, max_site_error)


def run():
    audit()
    thirds = {"psi": (12, 6, 6, 0), "tri": (6, 9, 9, 0),
              "phi": (4, 8, 8, 4), "pent": (2, 7, 7, 8), "signed": (4, 8, 8, 4)}
    odd_derivatives = {"tri": (6, 27, 27, 12), "psi": (36, 18, 18, 0),
                       "phi": (12, 24, 24, 12), "pent": (6, 25, 25, 16),
                       "signed": (14, 23, 23, 12)}
    even_derivatives = {**odd_derivatives, "pent": (10, 27, 27, 8), "signed": (10, 27, 27, 8)}
    worst = F(0)
    max_dilated_error = F(0)
    max_sharp_error = F(0)
    checked = 0
    for family in ("psi", "tri", "cube", "phi", "theta", "pent", "signed", "euler"):
        cases = [(0, 2, 1), (1, 2, 1), (0, 2, 3), (1, 2, 7), (2, 3, 5)]
        if family in thirds:
            cases.extend([(1, 2, 3), (2, 2, 3)])
        for j, b, d in cases:
            col = columns(family, j, b, d)
            law = average(col)
            stream = prefix(family, j, b, d, count=65536 if b == 2 else 8192)
            checked += check_interiors(stream, family, j, b, d, 3)
            for length in (1, 2, 3):
                error = compare(observed(stream, b, length), words(law, b**length), F(1, 12))
                worst = max(worst, error)
            if j == 0 and d in (1, 3):
                disc = discrepancy({(r,): w for r, w in law.items()})
                print(family, d, "one", words(law, 2)[1], "D", disc)
                if d == 1:
                    expected = {"psi": F(0), "theta": F(0), "pent": F(2, 3)}
                    assert disc == 1 and law[1] == expected.get(family, F(1, 2))
                if d == 3 and family in thirds:
                    assert tuple(24*law[F(i, 3)] for i in range(4)) == thirds[family]
                    expected = {"psi": F(1, 2), "tri": F(5, 12), "pent": F(5, 12)}
                    assert disc == expected.get(family, F(1, 3))
            if j > 0 and d == 3:
                expected = odd_derivatives if j == 1 else even_derivatives
                assert tuple(72*law[F(i, 3)] for i in range(4)) == expected[family]
                if family == "phi":
                    assert discrepancy({(r,): w for r, w in law.items()}) == F(1, 3)
    for bits, a, d, dilation in (("0011", 1, 5, 4), ("00010111", 23, 255, 8)):
        k = len(bits).bit_length()-1
        law = average(columns("phi", 0, 2, d, dilation, a))
        assert words(law, 2**k) == {i: F(1, 2**k) for i in range(2**k)}
        assert not words(law, 2**(k+1))[0]
        stream = prefix("phi", 0, 2, d, dilation, a)
        checked += check_interiors(stream, "phi", 0, 2, d, k+1, dilation, a)
        for length in (k, k+1):
            error = compare(observed(stream, 2, length), words(law, 2**length), F(1, 400))
            max_dilated_error = max(max_dilated_error, error)
        disc = discrepancy({(r,): w for r, w in law.items()})
        if k == 2:
            assert disc == F(2, 5)
            assert words(law, 8) == {i: F(1, 4) for i in (1, 3, 4, 6)}
        print("theta order", k, "D", disc)
    for b, k in ((2, 3), (3, 2)):
        d = b**k-1
        o = order(b, d)
        count = 32768
        terms = ((o*n*n, -d if n % (d+1) == 0 else 1)
                 for n in range(isqrt(2*count//o)+1))
        # Bounded coefficient tail after rescaling by b^(2*count) is <= d/(b-1).
        stream = enclosed_digits(terms, b, d, count, d)
        uniform = Counter({m: F(1, d+1) for m in range(d+1)})
        error = compare(observed(stream, b, k), uniform, F(1, 128))
        max_sharp_error = max(max_sharp_error, error)
    print("50 ordinary, 2 dilated, 2 sharp-denominator prefixes")
    print("individual interior words", checked, "max ordinary error", worst)
    print("max dilated error", max_dilated_error, "max sharp-denominator error", max_sharp_error)
    check_joints()


if __name__ == "__main__":
    run()
