"""Phase 63 B2. Exact, standalone finite checks for the two projected series."""

import ast
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("numeric literal")
        if getattr(node, "id", None) in forbidden or getattr(node, "attr", None) in forbidden:
            raise ValueError("forbidden name")
        if isinstance(node, ast.alias) and node.name.split(".")[-1] in forbidden:
            raise ValueError("forbidden import")


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("negative fixture accepted")


def self_check():
    raw = Path(__file__).read_bytes()
    check(b"\r" not in raw, "CR byte")
    audit(raw)
    fixtures = ("1.0", "2j", "float(2)", "complex(1)", "a / b", "a /= 2",
                "assert 0", "eval('1')", "exec('x=1')", "builtins.eval",
                "from builtins import exec as f", "x ** -1")
    for sample in fixtures:
        reject(audit, sample)
    reject(check, False, "live guard")
    reject(counts, [3])
    reject(round_interval, 0, 2, 3, 0)
    reject(compare_head, 22, 1, 5, 11, 11)
    reject(compare_head, 22, 1, 1, 2, 11)
    emit("audit", len(fixtures), "negative AST fixtures and 5 live guards")


def emit(*items):
    sys.stdout.buffer.write((" ".join(map(str, items)) + "\n").encode("ascii"))


PRIMES = (11, 13, 23, 31, 73, 113)
MODES = (0, 1, -1)
PACKETS = (27, 81, 243, 729)


def core(i):
    if i < 3:
        return False
    while i % 3 == 0:
        i //= 3
    return i == 1


def power_at(p, i):
    w = 1
    while w * p <= i:
        w *= p
    return w


def prime_tables():
    table = {}
    for p in PRIMES:
        check(all(p % k for k in range(2, p)), "prime")
        for b in (2, 3):
            row = [0]
            for t in range(1, p):
                add = (b - 1) * pow(t * pow(b, t, p), -1, p) if b == 2 or t % 2 else 0
                row.append((row[-1] + add) % p)
            check(0 not in row[1:], "vanishing partial sum")
            table[b, p] = row
    check(sum(2 * ((31 + p) // p) for p in PRIMES) == 24, "union")
    check(31 * 73 * 113 > 77 * 11 * 13 * 23, "grid")
    emit("prime partial sums", sum(len(row) - 1 for row in table.values()),
         "nonzero; forbidden candidates <= 24 of 32")
    return table


def next_slot(m):
    h = 0
    while 200 * pow(3, h + 1) <= m:
        h += 1
    j = m + h + 1
    while j % 2 == 0 or core(j):
        j += 1
    check(j <= m + h + 4 and 10 * j <= 11 * m, "gap")
    return j


def grid(i):
    g = 1
    for p in PRIMES:
        g *= power_at(p, i)
    return g


def choose(b, m, stop, scale, delta, unit, table):
    g = grid(m)
    check(g > 77 * m * m * m, "grid size")
    lo, hi = (scale * g * t // unit for t in delta)
    check(lo == hi, "ambiguous increment")
    bad = []
    for p in PRIMES:
        w = power_at(p, m)
        check(stop - m < w, "multiple spacing")
        for t in range(m // w, min(p, (stop - 1) // w + 1)):
            bad.append((p, -table[b, p][t] * pow(b, m, p) * (g // w) % p))
    good = [u for u in range(lo - 15, lo + 17)
            if all(u % p != a for p, a in bad)]
    check(len(good) >= 8, "sieve")
    return good[0], g


def precision(q):
    e = 3 * q - 1
    return max(4 * q + 4 * q.bit_length() + 96,
               e + lcm(*range(1, e + 1)).bit_length() + 4)


def enclosures(bits):
    # Floor each Taylor summand at a common scale, then include the tail.
    unit = 1 << bits
    lo = sum((unit >> i) // i for i in range(1, bits + 1))
    hi = lo + bits + 1
    prefix = lo >> (bits - 400)
    check(prefix == hi >> (bits - 400), "prefix")
    sample = (prefix - 1) << (bits - 400)
    k = 15
    while 2 * (k * k + 1) <= bits:
        sample += unit >> (2 * (k * k + 1))
        k += 1
    check(sample + 1 < lo, "orientation")
    return unit, (lo, hi), (sample, sample + 1)


def head_step(d, j, b, i, take):
    if not take:
        return d, b * j
    e = lcm(d, i)
    return e, b * j * (e // d) + (b - 1) * (e // i)


def compare_head(d, j, a, g, gi):
    check(d % gi == 0 and gi % g == 0, "denominator")
    extra = a * (d // g)
    check(extra % (d // gi) == 0, "projected numerator")
    check(gcd(j, d) == gcd(j + extra, d), "reduced scaled denominator")
    return extra


def series(b, limit, targets, delta, unit, table):
    # Scaled head correction a/g, propagated exactly at all unchanged slots.
    d, j, e, y, a, g, scale, slot = 1, 0, 1, 0, 0, 1, 1, 201
    saved, rows = {}, {}
    changes = 0
    for i in range(1, limit + 1):
        scale *= b
        old_a, old_g = a, g
        if i == slot:
            slot = next_slot(i)
            a, g = choose(b, i, slot, scale, delta, unit, table)
        else:
            a *= b
        change = a * old_g - b * old_a * g
        if change:
            changes += 1
            check(i >= 201 and i % 2 and not core(i), "protected slot")
            check(28 * i * i * abs(change) < (b + 1) * g * old_g, "coefficient")
        for t in delta:
            check(28 * (i + 1) * (i + 1) * abs(scale * t * g - a * unit)
                  < g * unit, "head error")
        gi = grid(i)
        d, j = head_step(d, j, b, i, b == 2 or i % 2)
        extra = compare_head(d, j, a, g, gi)
        if b == 2:
            e, y = head_step(e, y, 2, i, not core(i))
            shift = compare_head(e, y, a, g, gi)
            if i % 2 == 0 and i <= 3 * PACKETS[-1] - 1:
                rows[i] = (e, shift, Fraction(y, e))
        if i in targets:
            saved[i] = (Fraction(j, d * scale), Fraction(j + extra, d * scale))
    emit("base", b, "through", limit, "changed coefficients", changes,
         "scaled heads", limit * (2 if b == 2 else 1))
    return saved, rows


def round_interval(lo, hi, den, n):
    a, b = ((2 * (v << (2 * n)) + den) // (2 * den) for v in (lo, hi))
    check(a == b, "half-up boundary")
    return a


def rounded(value, n):
    return round_interval(value.numerator, value.numerator, value.denominator, n)


def difference(ps):
    return [v - 4 * u for u, v in zip(ps, ps[1:])]


def counts(z):
    check(all(-2 <= t <= 2 for t in z), "difference range")
    return tuple(len(z) - z.count(d) for d in MODES)


def packet(q, heads, odd, rows, total, sample, unit):
    t = precision(q)
    r = 2 * ((t + 3) // 3) - 1
    e = 3 * q - 1
    core_sum = sum(Fraction(1, i << i) for i in range(3, q + 1) if core(i))
    c, cp = heads[t]
    f, fp = odd[r]
    for h, v, interval in ((c, f, total), (cp, fp, sample)):
        low, high = (Fraction(z, unit) for z in interval)
        check(h < v < low <= high < h + Fraction(1, (t + 1) << t), "dyadic envelope")
        check(high < v + Fraction(9, 4 * (r + 2) * pow(3, r + 2)), "odd envelope")
    paths = [[], []]
    rejected = 0
    for i in range(q + 1, e + 1, 2):
        n = i // 2
        d, shift, y = rows[i]
        check((heads[i][0] - core_sum) * (1 << i) == y, "literal bridge")
        check((heads[i][1] - core_sum) * (d << i) == d * y + shift, "new bridge")
        bound = Fraction(1, 16 * (t + 1))
        actual = (f - c) * (d << i)
        other = (fp - cp) * (d << i)
        check(0 < actual < bound and 0 < other < bound, "residual")
        check((actual - shift) % (d // grid(i)) == actual, "literal modular residual")
        if shift:
            check(actual - shift > bound and shift < 0, "unadjusted rejection")
            rejected += 1
        for path, interval, h, v in zip(paths, (total, sample), (c, cp), (f, fp)):
            p = round_interval(*interval, unit, n)
            check(p == rounded(v, n) == rounded(h, n), "two independent roundings")
            path.append(p)
    if q >= 243:
        check(rejected == q and (f - cp) * (rows[e][0] << e) > bound, "full rejection")
    # Last edge, with the same literal atanh value for both forward signs.
    i = e - 2
    for index in (0, 1):
        drift = 4 * (heads[e][index] - f) - (heads[i][index] - f)
        if index == 0:
            check(drift > 0, "literal forward sign")
        elif q >= 243:
            check(drift < 0, "sparse forward sign")
    check(Fraction(1, (i + 1) << i) + Fraction(9, 4 * (r + 2) * pow(3, r + 2))
          < Fraction(1, 1 << (e + 2)), "two signs precision")
    emit("packet", q, "T", t, "odd end", r, "full head rejections", rejected)
    return tuple(difference(path) for path in paths)


def literal_replay():
    table = prime_tables()
    ts = {precision(q) for q in PACKETS}
    rs = {2 * ((t + 3) // 3) - 1 for t in ts}
    unit, total, sample = enclosures(2 * max(ts) + 256)
    delta = (sample[0] - total[1], sample[1] - total[0])
    targets = ts | set(range(2, 3 * PACKETS[-1], 2))
    heads, rows = series(2, max(ts), targets, delta, unit, table)
    odd, _ = series(3, max(rs), rs, delta, unit, table)
    data = {q: packet(q, heads, odd, rows, total, sample, unit) for q in PACKETS}
    known = {81: (245, 242, 231), 243: (747, 701, 732)}
    for q in PACKETS[:-1]:
        a, b = (counts(x + y) for x, y in zip(data[q], data[3 * q]))
        if q in known:
            check(a == known[q], "inherited counts")
        if q == 243:
            # B_243 still includes the inherited prefix. B_729 is wholly sparse.
            square_rows = [k * k for k in range(15, 34) if 365 <= k * k < 1093]
            hits = [365 + j for j, z in enumerate(data[729][1]) if z]
            check(hits == square_rows and set(data[729][1]) == {0, 1}, "sparse sample")
            emit("squares B_729", *hits)
        emit("pair", q, "literal", a, "projected", b)
    # Additional pair from the independent dyadic enclosures only.
    q = 729
    for name, interval in (("literal", total), ("projected", sample)):
        edges = []
        for size in (q, 3 * q):
            path = [round_interval(*interval, unit, n)
                    for n in range((size + 1) // 2, (3 * size + 1) // 2)]
            edges.extend(difference(path))
        if name == "literal":
            check(counts(edges) == (2230, 2106, 2197), "third inherited pair")
        else:
            squares = [k * k for k in range(20, 58) if k * k not in (1093, 3280)]
            check(counts(edges) == (len(squares), 2914 - len(squares), 2914), "square pair")
        emit("dyadic pair", q, name, counts(edges))


def word_edges(digits):
    return [a + int(b >= 2) - 4 * int(a >= 2) for a, b in zip(digits, digits[1:])]


def prefix_test():
    # Alternating constant packet pairs. Exact discrepancy for a terminating
    # finite sample by the range of the two one-sided empirical CDF errors.
    digits = [0]
    for j in range(4):
        q = pow(9, j)
        digits.extend([j % 2] * (4 * q))
        n = len(digits)
        check(2 * n == 9 * q + 1, "pair endpoint")
        unit = 1 << (2 * n)
        phase = 0
        points = []
        for value in reversed(digits):
            phase = (value * unit + phase) // 4
            points.append(phase)
        errors = [k * unit - n * y for k, y in enumerate(sorted(points))]
        disc = Fraction(max(errors) - min(errors) + unit, n * unit)
        if j >= 2:
            check(Fraction(89, 100) < disc < Fraction(91, 100), "prefix discrepancy")
    # The orbit of 2/5 has no good edges for any mode. Keep a prefix of it
    # and replace the tail with each of the three constant continuations.
    s, n = 14, 122
    edges = [i for i in range(s, n - 1) if i != 40]
    for h in range(n + 1):
        visible = sum(i + 1 < h for i in edges)
        unit = 1 << (2 * h)
        for mode, c in zip(MODES, (0, 1, 2)):
            y = Fraction(3 * (2 * unit // 5) + c, 3 * unit)
            path = difference([rounded(y, i) for i in range(n)])
            check(visible <= sum(path[i] != mode for i in edges) <= visible + 1,
                  "precision horizon")
    emit("alternating endpoints", 4, "horizons", 3 * (n + 1))


def combinatorics():
    for a in range(1, 10):
        q = pow(3, a)
        k = (3 * q - 1) // 4
        x = word_edges([0] * q)
        y = word_edges([0] * (3 * q - 1 - k) + [1] * (k + 1))
        z = word_edges([1] * (9 * q))
        left, right = min(counts(x + y)), min(counts(y + z))
        check(left == k and right == 3 * q - 1 - k and
              max(3 * left, right) == (3 * (3 * q - 1) + 3) // 4,
              "overlap equality")
        first = word_edges([1] * q)
        second = word_edges([2] * (q - 2) + [3] + [0] * (2 * q + 1))
        check(sum(first + second) == 0 and min(counts(first + second)) == 2 * q - 2,
              "signed cancellation")
        check(min(counts(x + word_edges([1] * (3 * q)))) == q - 1, "minimum penalty")
    # Exhaust all short base-4 words, including half-grid endpoints.
    for code in range(4096):
        digits = [(code >> (2 * i)) % 4 for i in reversed(range(6))]
        x = Fraction(code, 4096)
        ref = [rounded(x, n) for n in range(6)]
        check(word_edges(digits) == difference(ref), "ordinary digits")
        for h in range(1, 7):
            for sign in (-1, 1):
                y = x + Fraction(15 * sign, 16 << (2 * h))
                check(sum(rounded(y, n) != ref[n] for n in range(h)) <= 1,
                      "nested half-grid")
    emit("overlap and cancellation", 9, "scales; word and half-grid checks", 4096)


def main():
    self_check()
    combinatorics()
    prefix_test()
    literal_replay()
    emit("PASS")


if __name__ == "__main__":
    main()
