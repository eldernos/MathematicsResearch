"""Exact finite challenges for Phase 86 F. No command-line inputs."""
from fractions import Fraction as F
from math import ceil, floor, gcd, lcm


def check(test):
    if not test:
        raise ValueError("failed arithmetic check")


def val(n, q):
    power = 0
    while n and n % q == 0:
        n //= q
        power += 1
    return power


def term(q, i):
    return F(q - 1, i * q**i)


def table(q, limit):
    values = {0: F(0)}
    x = F(0)
    for i in range(1, limit + 1, q - 1):
        x += term(q, i)
        values[i] = x
    return values


def literal(q, s):
    indices = range(1, s + 1, q - 1)
    den = q**s * lcm(*indices)
    return F(sum((q - 1) * (den // (i * q**i)) for i in indices), den)


def tail(q, t):
    f = term(q, t + q - 1)
    return f, (2 if q == 2 else F(9, 8)) * f


def cuts(m):
    t = (3**m).bit_length()
    j = max(range(1, t + 1), key=lambda i: i + val(i, 2))
    r = m + 2 * (m // 24)
    return (j, m), ((3**r).bit_length(), r)


def dist(x):
    return min(x % 1, (-x) % 1)


def counts(pair, m):
    return tuple(sum(min(dist(k * 2**n * x) for x in pair) >= F(1, 8)
                     for n in range(m)) for k in (1, 3))


def integer_range(lo, hi):
    return range(floor(lo) + 1, ceil(hi))


def solve(q, start, t, u, d):
    p, den = start.as_integer_ratio()
    step = q**u
    check(den % step == 0)
    grid = den // step
    end = heads[q][t]
    f, g = tail(q, t)
    lo, hi = grid * (d - end - g), grid * (d - end - f)
    check(hi - lo == grid * (g - f))
    options = integer_range(lo, hi)
    if hi - lo <= 1:
        mid = (lo + hi) / 2
        nearest = round(mid)
        check(list(options) == ([nearest] if 2 * dist(mid) < hi - lo else []))
    for h in options:
        b = p + step * h
        if gcd(b, den) == 1:
            updated = F(b, den) + (end - start)
            check(f < d - updated < g and (b - p) % step == 0)
            return hi - lo, updated
    return hi - lo, None


def short_cases(q, s, t):
    start = heads[q][s]
    # Explore both axes, testing the narrow windows on both targets.
    outcomes = [0, 0]
    for u in range(val(start.denominator, q) + 1):
        for end in range(s, t + 1, q - 1):
            grid = start.denominator // q**u
            f, g = tail(q, end)
            if (g - f) * grid > 1:
                continue
            for d in targets:
                width, answer = solve(q, start, end, u, d)
                actual = heads[q][end]
                # Independent search about d-H(t), testing the restored fraction.
                a = floor((d - actual) * grid)
                check(g * grid <= 9)
                hits = [actual + F(h, grid) for h in range(a - 10, a + 1)
                        if (start + F(h, grid)).denominator == start.denominator
                        and f < d - actual - F(h, grid) < g]
                check(hits == ([] if answer is None else [answer]))
                outcomes[int(answer is not None)] += 1
    check(min(outcomes) > 0)
    print("short q s last misses passes", q, s, t, *outcomes)
    for bound in tail(q, t):
        # Width below one, exactly integral endpoint at h=0.
        width, answer = solve(q, start, t, 0, heads[q][t] + bound)
        check(width < 1 and answer is None)


def wide_count(q, s):
    """Compare direct counts with exact inclusion-exclusion and its bound."""
    start = heads[q][s]
    p, den = start.as_integer_ratio()
    for u in (0, 1):
        step = q**u
        grid = den // step
        primes = [l for l in range(2, s+1) if den % l == 0 and step % l
                  and all(l % j for j in range(2, l))]
        for d in targets:
            f, g = tail(q, s)
            lo, hi = grid * (d - start - g), grid * (d - start - f)
            direct = sum(gcd(p + step*h, den) == 1 for h in integer_range(lo, hi))
            density, count = F(1), 0
            subsets = [(1, 1)]
            for l in primes:
                density *= F(l-1, l)
                subsets += [(m*l, -sign) for m, sign in subsets]
            for modulus, sign in subsets:
                offset = -p * pow(step, -1, modulus) % modulus
                count += sign * len(integer_range((lo-offset)/modulus, (hi-offset)/modulus))
            check(0 < direct == count and abs(count - density*(hi-lo)) <= len(subsets))


def grouped(n, m):
    return sum(F(2)**(n - (m << l) - l) / m
               for l in range((n // m).bit_length()))


def height(b, depth):
    if not depth:
        return F(b, b + 1)
    return 1 - F(1, 2*b) + F(b-1, b*(b+1)) * (height(b*b, depth-1) - F(1, 2))


def returns():
    check([height(2, r)/2 for r in range(1, 4)] == [F(2, 5), F(7, 17), F(106, 257)])
    check([dist(F(3 * 2**i, 17)) for i in range(5)] ==
          [F(i, 17) for i in (3, 6, 5, 7, 3)])
    total = 0
    for b, r in ((2, 3), (4, 2), (16, 1)):
        h = height(b, r)
        low = b * (1 - h)
        scale = F(b-1, b+1)
        check(F(1, 2) + (F(1, 2) - low) / scale == height(b*b, r-1))
        for num in range(10001):
            w = F(num, 10000)
            if not low < w <= F(b, b+1):
                continue
            mid = b * min(w, 1-w)
            if mid >= h:
                continue
            end = b * min(mid, 1-mid)
            z = F(1, 2) + (F(1, 2) - w) / scale
            check(low < end <= F(b, b+1) and 0 <= z < height(b*b, r-1))
            check(F(1, 2) + (F(1, 2) - end)/scale == b*b*min(z, 1-z))
            total += 1
    print("two-step returns checked", total)


def cylinders():
    answers = []
    for n in range(1, 50):
        passes = []
        for v, rho in ((2*n+1, F(1, 3**n)), (7*n+1+n % 2, F(1, 3**(6*n)))):
            x = (3**n * heads[3][v]) % 1
            err = 3**n * tail(3, v)[1]
            check(err < rho/12)
            ok = F(1, 3) + rho < x < F(2, 3) - rho
            if ok:
                check(F(1, 3) < x < x+err < F(2, 3))
            passes.append(ok)
        # Independent binary series determines the true digit on these cases.
        x = 3**(n+1) * heads[2][160]
        check(floor(x) == floor(x + 3**(n+1) * tail(2, 160)[1]))
        digit = floor(x) % 3
        check(not any(passes) or digit == 1)
        answers.append((*passes, digit))
    check(any(a and b for a, b, _ in answers))
    check(any(not a and not b for a, b, _ in answers))
    # A point strictly inside the cylinder can fail the larger guard.
    point = F(1, 3) + F(1, 54)
    check(F(1, 3) + F(1, 3**18) < point < F(1, 3) + F(1, 27))
    print("ternary first joint pass, first joint miss",
          next(i for i, (a, b, _) in enumerate(answers, 1) if a and b),
          next(i for i, (a, b, _) in enumerate(answers, 1) if not a and not b))


def histories(m, starts, pair, lower, upper):
    rows = [(q, i, heads[q][i]) for q, s in zip((2, 3), starts)
            for i in range(s, 6*m + 1, q - 1)]
    grid = gcd(*(x.denominator // q**val(x.denominator, q) for q, i, x in rows))
    forbidden = {}
    for prime in range(2, m+1):
        if grid % prime or any(prime % p == 0 for p in range(2, prime)):
            continue
        classes = set()
        for _, _, x in rows:
            coef = (x.denominator // grid) % prime
            if coef:
                classes.add((-x.numerator * pow(coef, -1, prime)) % prime)
        forbidden[prime] = classes
    nxt = cuts(3*m)[1]
    for d in targets:
        lo = (d - F(1, 64 * 2**m) - lower) * grid
        hi = (d - upper) * grid
        for h in integer_range(lo, hi):
            if all(h % p not in bad for p, bad in forbidden.items()):
                shift = F(h, grid)
                break
        else:
            raise ValueError("no finite history")
        for q, i, x in rows:
            y = x + shift
            check(y.denominator == x.denominator)
            check((y.numerator - x.numerator) % q**val(x.denominator, q) == 0)
            check(y - term(q, i) == heads[q][max(0, i-q+1)] + shift)
        shifted = tuple(x + shift for x in pair)
        check(shifted[0] - shifted[1] == pair[0] - pair[1])
        check(counts(shifted, m) == ((0, 0) if d == 1 else (m, 0)))
        later = counts(tuple(heads[q][i] + shift for q, i in zip((2, 3), nxt)), 3*m)
        check(min(later) > 0)
        print("history m d rows shift next-hits", m, d, len(rows), shift, *later)


def synchronized(m):
    starts, ends = cuts(m)
    pair = tuple(heads[q][i] for q, i in zip((2, 3), ends))
    x, y = pair
    (j, _), (u, r) = starts, ends
    a, b = tail(2, u)
    c, e = tail(3, r)
    lower, upper = max(x+a, y+c), min(x+b, y+e)
    check(lower < upper and x-term(2, u)+b < y+c and x+b < y+term(3, r)+c)
    # Every class: coefficient 1 and empty complement.
    parts = [sum(term(3, i) for i in range(1, r+1, 2) if i % 3 == label)
             for label in range(3)]
    check(sum(parts) == y and y - sum(parts) == 0)
    for q, s, t in zip((2, 3), starts, ends):
        start = heads[q][s]
        check(start == literal(q, s) and heads[q][t] == literal(q, t))
        check(val(start.denominator, q) == s + val(s, q))
    for n in range(m):
        early = sum((grouped(n, i) for i in range(1, n+1, 2)), F(0))
        check(early == 2**n * heads[2][n])
        rest = 2**n * x - early
        check(0 < rest < F(1, n+1))
        for k in (1, 3):
            raw = (k*early) % 1 + k*rest
            check(raw - floor(raw) == (k*2**n*x) % 1)
    strong = 0
    for n in range(m):
        eps = (upper - lower) * 2**n
        if dist(2**n * lower) - eps >= F(106, 257):
            strong += 1
            check(min(dist(k * 2**n * z) for z in pair for k in (1, 3)) >= F(61, 257))
    check(strong > 0)
    print("literal m j u r hits1 hits3 certified-106/257", m, j, u, r, *counts(pair, m), strong)
    for d in targets:
        check(not lower <= d <= upper)
        altered = []
        for q, s, t in zip((2, 3), starts, ends):
            protected = val(heads[2][j].denominator, 2) if q == 2 else s//12
            _, z = solve(q, heads[q][s], t, protected, d)
            check(z is not None)
            altered.append(z)
        check(counts(altered, m) == ((0, 0) if d == 1 else (m, 0)))
        check(altered[0] - altered[1] != x-y)
        # Exact common-d intersection on the full starting gcd.
        grid = gcd(heads[2][j].denominator, heads[3][m].denominator)
        check(not integer_range((d-upper)*grid, (d-lower)*grid))
    if m == 243:
        histories(m, starts, pair, lower, upper)


heads = {q: table(q, 6*243) for q in (2, 3)}
targets = F(1), F(1, 3)
returns()
for n in (34, 35):
    terms = [grouped(n, i) for i in (27, 31)]
    check(min(map(dist, terms)) > F(1, 5) and dist(sum(terms)) == F(n-33, 837))
check((F(3, 4) + F(1, 4)) % 1 == 0)
wide_count(2, 8)
wide_count(3, 21)
cylinders()
for radix, start in zip((2, 3), cuts(27)[0]):
    short_cases(radix, start, 3*start)
for scale in (81, 243):
    synchronized(scale)
