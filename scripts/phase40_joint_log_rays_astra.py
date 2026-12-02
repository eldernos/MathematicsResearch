"""Exact certificates for the Phase 40 nonuniform logarithm and ray note."""

import ast
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    allowed = names | set("F Path RuntimeError abs all any enumerate gcd int isinstance len lcm list map max min next pow print prod product range reversed set sorted str sum tuple zip".split())
    methods = set("dump parse walk read_text split append get items values bit_length".split())
    imports = {"fractions": {("Fraction", "F")}, "itertools": {("product", None)},
               "math": {("gcd", None), ("lcm", None), ("prod", None)},
               "pathlib": {("Path", None)}}
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            assert isinstance(n.value, (int, str)) or n.value is None
        assert not isinstance(n, ast.Div)
        if isinstance(n, ast.Import):
            assert all(alias.name == "ast" and alias.asname is None for alias in n.names)
        if isinstance(n, ast.ImportFrom):
            assert n.level == 0 and n.module in imports
            assert all((a.name, a.asname) in imports[n.module] for a in n.names)
        if isinstance(n, ast.Call):
            f = n.func
            assert (isinstance(f, ast.Name) and f.id in allowed or
                    isinstance(f, ast.Attribute) and f.attr in methods), ast.dump(f)
    # Assertions are the certificate checks; optimization must be disabled.
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")


def factors(n):
    f = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = 1
    return f


def prefix(x, n):
    return sum((F((-1)**(j-1)*x**j, j) for j in range(1, n+1)), F(0))


def solve(matrix, rhs):
    rows = [list(map(F, row)) + [F(y)] for row, y in zip(matrix, rhs)]
    for i in range(len(rows)):
        k = next(k for k in range(i, len(rows)) if rows[k][i])
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [F(v, rows[i][i]) for v in rows[i]]
        for k, row in enumerate(rows):
            if k != i:
                rows[k] = [v-row[i]*z for v, z in zip(row, rows[i])]
    return [row[-1] for row in rows]


def sample(xs, weights, cuts):
    s = sum(a*prefix(x, h) for x, a, h in zip(xs, weights, cuts))
    low = -prefix(F(-1, 2), 224)
    high = low + F(1, 2**224)
    errors = [abs(s-low), abs(s-high)]
    assert not low <= s <= high
    precision = next(i for i in range(224) if max(errors) > F(1, 2**i))-1
    assert min(errors) > F(1, 2**(precision+1))
    shifted = 2**96*s
    den = shifted.denominator
    e = (den & -den).bit_length()-1
    q = den >> e
    period = next(j for j in range(1, q+1) if pow(2, j, q) == 1 % q)
    return precision, q, e, shifted.numerator.bit_length(), period


def chambers():
    half = F(1, 2)
    for v in (half, F(5, 8), F(2, 3), F(3, 4), F(1)):
        endpoints = sorted({F(a, j) for a in (1, v) for j in range(1, 33)
                            if F(a, j) >= F(1, 16)} | {F(1, 16)})
        for c in (-2, F(-5, 3), -1, 0):
            mass = F(1, 16)
            for left, right in zip(endpoints, endpoints[1:]):
                for t in ((left+right)*half, right):
                    h, k = 1//t, v//t
                    residue = ((c-1)*prefix(-half, h)+c*prefix(half, h)
                               - c*prefix(F(-1, 4), k))
                    assert (residue == 0) == (c == -2 and half < t <= v)
                if residue:
                    mass += right-left
            assert mass == (F(3, 2)-v if c == -2 else 1)
    for j in range(1, 6):
        n = 3**j
        s = prefix(F(1, 3), n)-prefix(F(-1, 3), n)
        assert s.denominator % 3**(n+j) == 0
        assert s.denominator % 3**(n+j+1) != 0
    print("continuous chamber witnesses and exceptional 3-depth")


def schedules():
    xs = []
    choices = []
    for k in range(1, 21):
        cap = min(15, 168//k)
        for j in range(1, 2**k, 2):
            if j**cap * 2**96 > 2**(k*cap):
                break
            for n in (-j, j):
                if set(factors(2**k+n)) <= {3, 5, 11}:
                    xs.append(F(n, 2**k))
                    choices.append([h for h in range(1, cap+1) if
                                    abs(xs[-1])**h * 2**96 <= 1])
    assert xs == [F(-23,2048), F(29,4096), F(-49,16384), F(37,32768)]
    logs = [1+x for x in xs]
    rows = [[factors(y.numerator).get(p, 0)-factors(y.denominator).get(p, 0)
             for y in logs] for p in (2, 3, 5, 11)]
    a = solve(rows, [1, 0, 0, 0])
    assert a == [-41, 24, -12, 22]
    assert prod(y**int(c) for y, c in zip(logs, a)) == 2
    assert list(product(*choices)) == [(15,14,12,10), (15,14,12,11)]
    for cuts in product(*choices):
        powers = [abs(x)**h for x, h in zip(xs, cuts)]
        assert max(powers) == powers[0] and all(v < powers[0] for v in powers[1:])
        assert sample(xs, a, cuts) == (102, 9009, 72, 181, 60)
    old = sample([F(-1,64), F(-1,16), F(3,32), F(-1,8), F(1,8)],
                 [44,-2,2,-46,-43], [32]*5)
    assert old == (100, 45045, 99, 210, 60)
    print("control (precision, odd denominator, depth, numerator bits, period)", old)
    for n in range(1, 17):
        cuts = [h*n for h in (15,14,12,10)]
        s = sum(c*prefix(x,h) for c,x,h in zip(a,xs,cuts))
        if n & (n-1) == 0:
            depth = (s.denominator & -s.denominator).bit_length()-1
            assert depth == 168*n + n.bit_length()-1
        for p in range(3, max(cuts)+1, 2):
            if p*p <= max(cuts) or factors(p) != {p:1}:
                continue
            band = sum(c*prefix(x,h//p) for c,x,h in zip(a,xs,cuts))
            assert (p*s-band).numerator % p == 0 and (p*s-band).denominator % p
    print("two schedules (102, 9009, 72, 181, 60)")
    return xs, a


def growing(xs, weights):
    for r in range(1, 9):
        ts = [F(1, 2**k) for k in range(21+r, 21+2*r)]
        mat = [[t**j+(-t)**j-(-t*t)**j for t in ts] for j in range(1,r+1)]
        rhs = [-sum(c*x**j for x,c in zip(xs, weights)) for j in range(1,r+1)]
        w = solve(mat, rhs)
        for row, y in zip(mat, rhs):
            assert sum(a*b for a,b in zip(w,row)) == y
        for t in ts:
            for h in range(10):
                assert prefix(t,h)+prefix(-t,h) == prefix(-t*t,h//2)
    print("growing-order graft, r = 1 through 8")


def witness(values, facts):
    if len(values) < 2:
        return True
    tops = {}
    for n in values:
        for q, e in facts[n].items():
            highest, count = tops.get(q,(0,0))
            if e >= highest:
                tops[q] = (e, count+1 if e == highest else 1)
    return any(c == 1 for e,c in tops.values())


def blocks():
    # Finite end of Dusart's bound. Two successive larger primes for CR-07.
    top = 401000
    spf = list(range(top+1))
    for q in range(2, top+1):
        if spf[q] == q:
            for n in range(q*q, top+1, q):
                if spf[n] == n:
                    spf[n] = q
    facts = [{}]
    for n in range(1,top+1):
        f = {}
        k = n
        while k > 1:
            q = spf[k]
            f[q] = f.get(q,0)+1
            k //= q
        facts.append(f)
    one = two = top+1
    counts = [0, 0]
    single_deletion_intervals = 0
    immediate_witnesses = 0
    for k in reversed(range(top)):
        if k+1 > 5 and spf[k+1] == k+1:
            two, one = one, k+1
        if k >= 400000:
            continue
        assert two <= top
        for L in range(k//64+1, min(two-k, k+1)):
            vals = range(k+1, k+L+1)
            unique = max(vals, key=lambda v:v & -v)
            # Every other odd deletion leaves the unique v_2 witness intact.
            protected = [p for p in facts[unique] if p != 2]
            single_deletion_intervals += 1
            if not protected:
                immediate_witnesses += 1
            for p in protected:
                assert witness([v for v in vals if v % p], facts)
                counts[0] += 1
        for L in range(k//2048+1, min(one-k, k+1)):
            assert witness([n for n in range(k+1,k+L+1) if gcd(n,10)==1], facts)
            counts[1] += 1
    for end in range(1,13):
        for k in range(end):
            assert witness([n for n in range(k+1,end+1) if gcd(n,10)==1], facts)
    for L in range(1,129):
        initial = prod(n for n in range(1,L+1) if gcd(n,10)==1)
        for r in range(10):
            h = sum(gcd(n,10)==1 for n in range(r+1,r+L+1))
            assert h <= 1 or (2048*L)**h > initial*lcm(*range(1,L+1))**2
    assert counts == [4785, 103703] and single_deletion_intervals == 3912
    assert immediate_witnesses == 222
    print("CR-07 residual checks:", single_deletion_intervals, "intervals,",
          immediate_witnesses, "settled by v_2 alone;", counts[0], "(K, L, p) triples;",
          counts[1], "gcd-10 intervals")


def rays():
    # Mod 3^k, 2^{-m 3^j} tends to (-1)^m. Signed pair cancels the
    # leading order-2 pole, leaving a pole of order one in the top cell.
    for k in range(2,9):
        modulus = 3**(2*k+2)
        z = sum(3**(2*(k-j)) * sum(pow(pow(2,m*3**j,modulus),-1,modulus)
                for m in (1,2)) for j in range(k+1))
        assert z % 3**(k+1) == 0 and z % 3**(k+2) != 0
    print("second-order ray pole checks, k = 2 through 8")


if __name__ == "__main__":
    audit()
    chambers()
    growing(*schedules())
    blocks()
    rays()
