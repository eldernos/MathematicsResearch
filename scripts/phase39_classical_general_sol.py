"""Exact finite replays for notes/phase39/w1-classical-general-sol.md."""

import ast
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition, witness):
    if not condition:
        raise AssertionError(witness)


def valuation(n, p):
    require(n != 0, (n, p))
    power = 0
    while n % p == 0:
        n //= p
        power += 1
    return power


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(Q, row))
        for j, value in enumerate(row):
            if not value:
                continue
            if j in basis:
                row = [x - value * y for x, y in zip(row, basis[j])]
            else:
                basis[j] = [x * Q(1, value) for x in row]
                break
    return len(basis)


def lift24(row):
    return tuple(Q(a, 16**i) for i in range(3) for a in row)


def dyadic_polylog24(d, s):
    return tuple(Q((2*d)**s, 2**(j//2)) if j % (2*d) == 0 else Q(0)
                 for j in range(1, 25))


def check_bbp():
    kernel = (-8, 8, 4, 8, 2, 2, -1, 0)
    a = lift24(tuple(-2*k for k in kernel))
    ladder = [dyadic_polylog24(d, 2) for d in (1, 2, 3, 6)]
    b = tuple(sum(w*x for w, x in zip((36, -36, -12, 6), col)) for col in zip(*ladder))
    require(rank([a, b]) == 2, 'two formally independent pi-squared rows')
    require(all(a[j-1] and not b[j-1] for j in range(1, 25, 2) if gcd(j, 24) == 1), a)
    for j in range(1, 13):
        if gcd(j, 12) == 1:
            require(b[2*j-1] == Q(144, 2**j), (j, b))

    def even(row):
        return tuple(x for v in row for x in (0, v))

    first_order = [even(row) for row in [(1, Q(1, 2), Q(1, 4), Q(1, 8)),
                                        (-1, Q(1, 2), -Q(1, 4), Q(1, 8)),
                                        (0, -Q(1, 2), 0, Q(1, 8)),
                                        (1, 0, -Q(1, 4), 0)]]
    first_order.append((4, 0, 0, -2, -1, -1, 0, 0))
    cubic = (2048, -11264, -1024, 11776, -512, 4096, 256, 3456, 128, -704, -64,
             -128, -32, -176, 16, 216, 8, 64, -4, 46, -2, -11, 1, 0)
    zero = (0,)*24
    rows = [lift24(row) + zero + zero for row in first_order]
    rows.extend(zero + row + zero for row in [dyadic_polylog24(1, 2), a])
    rows.append(zero + zero + cubic)
    require(rank(rows) == 8, 'mixed orders on the common clock')
    for p in (5, 7, 13, 73):
        for v in range(4):
            for n in range(max(2, v+1), 8):
                z = 2*p**v
                terms = [Q(3, p**n), Q(-7, p**(2*n)), Q(z, p**(3*n))]
                require(sum(terms).denominator == p**(3*n-v), (p, v, n))
    print('J: independent order-two rows, common-clock rank 8, mixed deepest poles')


UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gaussian_mul(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def gaussian_norm(z):
    a, b = z
    return a*a + b*b


def gaussian_div(z, w):
    c, d = w
    norm = gaussian_norm(w)
    a, b = gaussian_mul(z, (c, -d))
    return Q(a, norm), Q(b, norm)


def gaussian_factor(z):
    norm = gaussian_norm(z)
    candidates = sorted((gaussian_norm((a, b)), a, b)
                        for a in range(1, isqrt(norm) + 1)
                        for b in range(isqrt(norm) + 1)
                        if 1 < a*a+b*b <= norm)
    factors = Counter()
    for _, a, b in candidates:
        while True:
            x, y = gaussian_div(z, (a, b))
            if x.denominator != 1 or y.denominator != 1:
                break
            z = (int(x), int(y))
            factors[a, b] += 1
    return UNITS.index(z), factors


def gaussian_ratio_signature(num, den):
    u, a = gaussian_factor(num)
    v, b = gaussian_factor(den)
    a.subtract(b)
    return (u-v) % 4, a


def arg_side(z):
    a, b = z
    return (b > 0 or (b == 0 and a < 0)) - (b < 0)


def multiply_lifted(z, winding, w):
    result = gaussian_mul(z, w)
    zside, wside, rside = map(arg_side, (z, w, result))
    if zside == wside == 1 and rside <= 0:
        winding += 1
    if zside == wside == -1 and rside >= 0:
        winding -= 1
    return result, winding


def search_gaussian():
    points = tuple((a, b) for a, b in product(range(-3, 4), repeat=2)
                   if 0 < a*a+b*b <= 9)
    bases = [(4-a, -b) for a, b in points]
    targets = {
        'zero': ((1, 0), (1, 0)),
        'ln2': ((2, 0), (1, 0)),
        'ln3': ((3, 0), (1, 0)),
        'ln5': ((5, 0), (1, 0)),
        'ln16': ((16, 0), (1, 0)),
        'i*pi/2': ((0, 1), (1, 0)),
        'i*pi': ((-1, 0), (1, 0)),
        '2i*atan(1/2)': ((2, 1), (2, -1)),
        '(ln2)/2+i*pi/4': ((1, 1), (1, 0)),
    }
    base_sigs = [gaussian_ratio_signature((4, 0), den) for den in bases]
    target_sigs = {name: gaussian_ratio_signature(*ratio) for name, ratio in targets.items()}
    primes = sorted(set().union(*(factors for _, factors in base_sigs + list(target_sigs.values()))))

    def signature(unit, factors, exponent):
        return exponent*unit % 4, tuple(exponent*factors[p] for p in primes)

    target_lookup = {signature(*sig, 1): name for name, sig in target_sigs.items()}
    powers = range(-8, 9)
    signatures = [{k: signature(*sig, k) for k in powers if k} for sig in base_sigs]
    squares = [gaussian_mul(z, z) for z in points]
    candidates = 0
    accepted, aliases, first_zero, two_zero, real_two, imag_two = (Counter() for _ in range(6))
    witnesses = []
    for size, height in ((1, 8), (2, 8), (3, 2)):
        for sites in combinations(range(len(points)), size):
            for coeff in product(tuple(k for k in range(-height, height+1) if k), repeat=size):
                candidates += 1
                rows = [signatures[i][k] for i, k in zip(sites, coeff)]
                unit = sum(row[0] for row in rows) % 4
                key = unit, tuple(map(sum, zip(*(row[1] for row in rows))))
                name = target_lookup.get(key)
                if name is None:
                    continue
                numerator, denominator, winding = (1, 0), (1, 0), 0
                for i, k in zip(sites, coeff):
                    a, b = bases[i]
                    magnitude = (4*a, -4*b) if k > 0 else (a, b)
                    for _ in range(abs(k)):
                        numerator, winding = multiply_lifted(numerator, winding, magnitude)
                    factor = gaussian_norm(bases[i]) if k > 0 else 4
                    denominator = (denominator[0]*factor**abs(k), 0)
                tnum, tden = targets[name]
                require(gaussian_mul(numerator, tden) == gaussian_mul(denominator, tnum),
                        (sites, coeff, name))
                if winding:
                    aliases[name] += 1
                    continue
                accepted[name] += 1
                moments = [tuple(sum(k*ps[i][j] for i, k in zip(sites, coeff)) for j in (0, 1))
                           for ps in (points, squares)]
                if moments[0] == (0, 0):
                    first_zero[name] += 1
                    witnesses.append((name, tuple((points[i], k) for i, k in zip(sites, coeff))))
                if moments == [(0, 0), (0, 0)]:
                    two_zero[name] += 1
                if all(m[0] == 0 for m in moments):
                    real_two[name] += 1
                if all(m[1] == 0 for m in moments):
                    imag_two[name] += 1
    require(len(points) == 28 and candidates == 306_880, (len(points), candidates))
    expected = ((106, 16, 0, 0, 0, 26), (68, 6, 3, 0, 0, 18), (20, 0, 0, 0, 0, 8),
                (21, 0, 0, 0, 0, 11), (34, 14, 0, 0, 0, 16), (51, 7, 0, 0, 1, 0),
                (15, 17, 0, 0, 1, 0), (26, 0, 0, 0, 2, 0), (47, 6, 0, 0, 0, 0))
    print(f'J: {candidates} bounded Gaussian candidates, {len(primes)} Gaussian primes')
    for name, counts in zip(targets, expected):
        actual = tuple(c[name] for c in (accepted, aliases, first_zero, two_zero, real_two, imag_two))
        require(actual == counts, (name, actual, counts))
        print(name, *actual)
    print('J: first complex moment witnesses', witnesses)


def harmonic(n):
    return sum((Q(1, j) for j in range(1, n + 1)), Q(0))


def check_gamma():
    shells = 0
    for n in range(1, 13):
        m = 8*n
        numerator = sum((Q(n**(2*k)*(factorial(m)//factorial(k))**2)*harmonic(k)
                         for k in range(m+1)), Q(0))
        denominator = sum(n**(2*k)*(factorial(m)//factorial(k))**2 for k in range(m+1))
        f = numerator*Q(1, denominator)
        bound = lcm(*range(1, m+1))*denominator
        require((bound*f).denominator == 1, n)
        for p in range(m//2+1, m+1):
            if not prime(p):
                continue
            reduced_d = sum(n**(2*j)*pow(factorial(j), -2, p) for j in range(m-p+1)) % p
            require(bool(reduced_d) == bool(denominator % p), (n, p))
            if reduced_d:
                require(f.denominator % p == 0 and f.denominator % (p*p) != 0, (n, p, f))
                shells += 1
    require(shells > 60, shells)
    for n in range(1, 501):
        r = isqrt(n)
        require(sum(n//k for k in range(1, n+1)) == 2*sum(n//k for k in range(1, r+1))-r*r, n)
    print(f'K: {shells} Bessel quotient shell poles')


def pade(n, x):
    return sum(comb(n+j, j)*(factorial(n)//factorial(n-j))*(-x)**(n-j)
               for j in range(n+1))


def check_pade():
    current, previous = (3, 1), (2, 1)
    for n in range(1, 41):
        require(current == (pade(n, -1), pade(n, 1)), (n, current))
        for quotient in (2*n, 1, 1):
            current, previous = tuple(quotient*a+b for a, b in zip(current, previous)), current
    for x in (-1, 1, 2):
        for n in range(1, 41):
            p, q = pade(n, -x), pade(n, x)
            scale = 2**n if x == 2 else 1
            require(gcd(p, q) == scale*(2 if x == 2 and n % 3 == 1 else 1), (n, x))
            require(p*pade(n-1, x) - q*pade(n-1, -x) == 2*(-1)**(n-1)*x**(2*n-1), (n, x))
            for ell in (p for p in (3, 5, 7, 11, 13, 17, 19, 23) if x % p):
                r = n % ell
                s = min(r, ell-1-r)
                require(q % ell == pow(-x, n-s, ell)*pade(s, x) % ell, (n, x, ell))
    print('K: exact Pade gcd, determinant and prime reflection replays')


def check_cahen_and_newton():
    sylvester = [2]
    for _ in range(7):
        s = sylvester[-1]
        sylvester.append(s*s-s+1)
    for k in range(1, len(sylvester)):
        den = prod(sylvester[j] for j in range(k) if (k-j) % 2)
        c = sum((Q((-1)**j, sylvester[j]-1) for j in range(k+1)), Q(0))
        require(c.denominator == den, k)
        require(all(gcd(sylvester[k], s) == 1 for s in sylvester[:k]), k)
    for a, c, f, update in (
        (3, 2, lambda a, c: a*a-2*c*c, lambda a, c: (a*a+2*c*c, 2*a*c)),
        (2, 1, lambda a, c: a*a-a*c-c*c, lambda a, c: (a*a+c*c, c*(2*a-c))),
    ):
        for _ in range(7):
            require(f(a, c) == 1, (a, c))
            a, c = update(a, c)
    a, c = 31, 23
    for _ in range(6):
        num, den = 2*a**3+c**3, c*(3*a*a-c*c)
        g = gcd(num, den)
        require(g == (2 if c % 2 == 0 else 1), (a, c))
        require(c**3 < den//g < 5*c**3, (a, c))
        a, c = num//g, den//g
        require(c % 23 == 0 and a % 23 != 0, (a, c))
    print('K: Cahen denominators and three reduced Newton recurrences')


def log_scale(n, p):
    power, s = 1, 0
    while power*p <= n:
        power *= p
        s += 1
    return s


def depth(n, m, p):
    return log_scale(n//m, p)


def cyclotomic_prefix(n, b, p, weights):
    value = Q(0)
    for m, c in weights.items():
        j, at = 0, m
        while at <= n:
            value += Q((p-1)*c*b**(n-at), p**j)
            j += 1
            at *= p
    return value


def cyclotomic_mantissa(n, p, weights):
    s = log_scale(n, p)
    t = Q(n, p**s)
    value = 0
    for m, c in weights.items():
        r = log_scale(m, p)
        value += c*p**r*(1 if t >= Q(m, p**r) else p)
    return value


def check_cyclotomic():
    b = 2
    configurations = ((3, {2: 3, 4: -3, 8: -8, 10: 2, 26: 9, 28: -2}),
                      (5, {4: -11, 8: 3, 12: 1, 16: -8, 24: -2, 28: 5}))
    for n in range(1, 240):
        parts = []
        for p, weights in configurations:
            value = cyclotomic_prefix(n, b, p, weights)
            left = sum((Q(c, p**depth(n, m, p)) for m, c in weights.items() if m <= n), Q(0))
            right = Q(cyclotomic_mantissa(n, p, weights), p**log_scale(n, p))
            require((left-right).denominator == 1, (p, n, left, right))
            require((value+b**n*right).denominator == 1, (p, n, value, right))
            parts.append(value)
        require(sum(parts).denominator == prod(x.denominator for x in parts), n)
    require(13*Q(5, 63) > 1 + Q(1, 2*4**4) and 12*Q(5, 63) < 1, 'dense alphabet threshold')
    for num, den in ((1, 2), (5, 13), (23, 27)):
        for ell in range(1, 34):
            masks = {tuple((a+(j+1)*num)//den-(a+j*num)//den for j in range(ell)) for a in range(den)}
            require(len(masks) <= ell+1, (num, den, ell))
    for b in (2, 3, 10):
        for ell in range(2, 9):
            for m in range(1, b**ell, max(1, b**ell//24)):
                q = max(1, log_scale(m, b) + 1)
                if m >= ell and q <= ell:
                    require(Q(ell-q+1) - Q(m, b**q) > ell-q, (b, ell, m))
    print('L: mantissa identity, mixed denominators and prescribed-window inequalities')


def check_reciprocal():
    t, u = 3, 1
    for _ in range(4):
        x = 2**(2*t)
        v = 3*x*u
        t, u = 3*t, 1+v
        b = 2**t
        a = Q(u, t*b)
        j = Q(t*b**4, u)-Q(t*b*b, 3*u*u)
        big_v = 3*b*b*u
        lift = Q((t//9)*(big_v**2-big_v+1), u**3)
        require(j.denominator == u**2 and lift.denominator == u**3, (t, u))
        require(b**3*(lift-j) == Q(1, 9*t*t)*a**(-3), t)
        for exponent in (2, 3):
            modulus = u**exponent
            point = 1
            seen = set()
            require(pow(u, -exponent, x*x) == (1-exponent*v) % (x*x), (t, exponent))
            for _ in range(3*t):
                require(point not in seen, (t, exponent, point))
                seen.add(point)
                point = 2*point % modulus
    print('M: exact two-phase shadow and return replays')


def check_cubes_and_phases():
    for modulus in (2, 3, 5, 7, 13, 19, 27, 49, 81, 243):
        cubes = {pow(j, 3, modulus) for j in range(modulus)}
        pairs = {(x+y) % modulus for x, y in product(cubes, repeat=2)}
        residues = {(x+y) % modulus for x, y in product(pairs, cubes)}
        expected = {j for j in range(modulus) if modulus % 9 or j % 9 not in (4, 5)}
        require(residues == expected, modulus)
    zeta = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))
    for j in (1, 3, 5):
        for a in range(3):
            plus, minus = zeta[(j+2*a) % 6], zeta[(-j-2*a) % 6]
            rational = tuple(x+y for x, y in zip(plus, minus))
            require(rational in ((1, 0), (-2, 0)), (j, a, rational))
    print('M: sharp cube congruence tests and all nine odd phase exponents')


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding='utf-8'))
    allowed_imports = {'ast', 'collections', 'fractions', 'itertools', 'math', 'pathlib'}
    forbidden_names = {'float', 'complex', 'eval', 'exec', 'compile', '__import__'}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in {'float', 'complex'}, node)
        require(not isinstance(node, ast.Div), node)
        require(not (isinstance(node, ast.Name) and node.id in forbidden_names), node)
        if isinstance(node, ast.Import):
            require(all(alias.name in allowed_imports for alias in node.names), node)
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in allowed_imports, node)
    print('AST audit passed: no float/complex literals, true division, or dynamic execution')


if __name__ == '__main__':
    audit_source()
    check_bbp()
    search_gaussian()
    check_gamma()
    check_pade()
    check_cahen_and_newton()
    check_cyclotomic()
    check_reciprocal()
    check_cubes_and_phases()
