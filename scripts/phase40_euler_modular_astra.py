"""Exact finite replay for Phase 40 Track J. Run with python -B."""

import ast
from fractions import Fraction
from math import isqrt, lcm
from pathlib import Path


def audit(source):
    tree = ast.parse(source)
    imports = {"ast", "fractions", "math", "pathlib"}
    functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    calls = functions | {
        "AssertionError", "Fraction", "Path", "ValueError", "abs", "any", "audit",
        "dict", "enumerate", "int", "isinstance", "isqrt", "lcm", "len", "max", "min",
        "pow", "print", "range", "set", "sum", "tuple", "zip",
    }
    methods = {"append", "get", "items", "bit_length", "read_text"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            if any(alias.name != "ast" or alias.asname for alias in node.names):
                raise ValueError("unexpected import")
        if isinstance(node, ast.ImportFrom):
            exports = {"fractions": {"Fraction"}, "math": {"isqrt", "lcm"}, "pathlib": {"Path"}}
            if (node.level or node.module not in imports or node.module not in exports
                    or any(a.name not in exports[node.module] or a.asname for a in node.names)):
                raise ValueError("unexpected from-import")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise ValueError("inexact literal")
        if isinstance(node, ast.Div):
            raise ValueError("true division")
        if isinstance(node, ast.Call):
            target = node.func
            if isinstance(target, ast.Name) and target.id in calls:
                continue
            if isinstance(target, ast.Attribute):
                if target.attr in methods:
                    continue
                if (isinstance(target.value, ast.Name) and target.value.id == "ast"
                        and target.attr in {"parse", "walk"}):
                    continue
            raise ValueError("unapproved call")


def coefficients(r, limit):
    """n*c[n] = -r * sum sigma(j)*c[n-j], by logarithmic differentiation."""
    sigma = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            sigma[n] += d
    c = [1]
    for n in range(1, limit + 1):
        value = -r * sum(sigma[j] * c[n-j] for j in range(1, n+1))
        assert value % n == 0
        c.append(value // n)
    return c


def factors(n):
    result = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            result.append((p, e))
        p += 1
    if n > 1:
        result.append((n, 1))
    return result


def cm(n):
    value = 1
    for p, e in factors(n):
        if p % 12 == 1:
            for y in range(0, isqrt(p)+1, 2):
                x = isqrt(p-y*y)
                if x*x+y*y == p:
                    sign = 1 if y % 3 == 0 else -1
                    break
            else:
                raise AssertionError(p)
            value *= (e+1) * sign**e
        elif p in (2, 3) or e % 2:
            return 0
        elif p % 4 == 1:
            value *= (-1)**(e//2)
    return value


def square_checks():
    limit = 2048
    c = coefficients(2, limit)
    gaps = {}
    last = 0
    mass = [0, 0]
    for n, value in enumerate(c):
        assert value == cm(12*n+1)
        if n and value:
            gaps[12*n+1] = n-last
            mass[value < 0] += n-last
            last = n
    primes = (13, 37, 61, 73)
    ceiling = 12*limit+1
    # The signed prime-divisor incidence identity, with repeated factors included.
    direct = sum((1 if cm(k) > 0 else -1)*min(g, 7)*sum(k%p == 0 for p in primes)
                 for k, g in gaps.items())
    dilated = 0
    for p in primes:
        for m in range(1, ceiling//p+1, 12):
            if cm(m):
                assert m*p in gaps
                assert (cm(m*p)>0) == (cm(m)*cm(p)>0)
                dilated += (1 if cm(m)*cm(p)>0 else -1)*min(gaps[m*p], 7)
    assert direct == dilated
    # Enclose the complete infinite series by |a(n)| <= 4(n+1):
    # the first pentagonal summand has at most n+1 possible distinct indices,
    # and the second summand is then fixed. The looser factor four suffices.
    for b in (2, 3, 10):
        head = 0
        for value in c:
            head = b*head+value
        guard = 4*(limit+3)
        width = b**(limit-512)
        assert (head-guard)//width == (head+guard)//width
        prefix = (head-guard)//width
        labels = [0]*512
        for endpoint, gap in gaps.items():
            end = (endpoint-1)//12
            for n in range(end-gap,min(end,512)):
                labels[n] = (b-1)*int(c[end]<0)
        mismatch = sum(prefix//b**(511-n)%b != label for n,label in enumerate(labels))
        assert mismatch == {2: 211, 3: 246, 10: 253}[b]
        print("native radix, first 512 orientation mismatches", b, mismatch)
    print("square: support, positive/negative preceding mass, incidence", len(gaps), *mass, direct)
    return (len(gaps), *mass, direct)


def edited_block(old, target, b, g, reserve, modulus, sign):
    place = b**reserve
    prefix = target//place*place
    block = prefix + (old-prefix)%modulus
    assert 0 <= block < b**g and block//place == target//place
    assert block%place < b**(reserve-1)
    correction = block-old + sign*modulus*b**g
    assert sign*correction > 0 and correction%modulus == 0
    return block, correction


def replacement_checks():
    cases = 0
    for b, modulus, reserve in ((2, 3, 3), (3, 4, 3), (5, 5, 2)):
        g = reserve+1
        for old in range(b**g):
            for target in range(b**g):
                for sign in (-1, 1):
                    block, diff = edited_block(old, target, b, g, reserve, modulus, sign)
                    assert diff-sign*modulus*b**g == block-old
                    cases += 1
    for r in (4, 6, 8, 24):
        coeff = coefficients(r, 128)
        # Independent finite Euler product, including the Delta index shift.
        product = [1]+[0]*128
        for k in range(1, 129):
            for _ in range(r):
                for n in range(128, k-1, -1):
                    product[n] -= product[n-k]
        assert product == coeff
        if r == 24:
            assert coeff[:4] == [1, -24, 252, -1472]
    return cases


def chain_checks():
    edits = 0
    for family in (2, 4, 6, 8, 24, "four squares"):
        if family == "four squares":
            coeff = [1]+[8*sum(d for d in range(1,n+1) if n%d == 0 and d%4)
                         for n in range(1,513)]
            indices = range(513)
        else:
            coeff = coefficients(family, 512)
            indices = [1+24*n//family for n in range(513)]
        mutable = [a != 0 and k>1 and len(factors(k))>1 for a,k in zip(coeff,indices)]
        boundaries = [n for n in range(1,513) if coeff[n]]
        if family in (24, "four squares"):
            selected = []
            for first in range(1,513,8):
                for n in range(first,first+8):
                    if mutable[n]:
                        selected.append(n)
                        break
            boundaries = selected
            chosen = set(selected)
            mutable = [n in chosen for n in range(513)]
        base = [a + (6 if a>0 else -6) if free else a for a,free in zip(coeff,mutable)]
        result = base[:]
        head = 0
        for a in base:
            head = 2*head+a
        desired = head
        previous = 0
        for n in boundaries:
            g = n-previous
            if mutable[previous] and mutable[n] and 3 <= g <= 16:
                offset = 512-n
                old = (head >> offset) % (2**g)
                target = (n*137) % (2**g)
                sign = 1 if coeff[n]>0 else -1
                block, correction = edited_block(old,target,2,g,3,3,sign)
                result[n] += correction
                result[previous] -= sign*3
                desired += (block-old)*2**offset
                edits += 1
            previous = n
        actual = 0
        for a,v,free in zip(coeff,result,mutable):
            actual = actual*2+v
            assert (v>0)-(v<0) == (a>0)-(a<0)
            assert (v-a)%3 == 0 and (free or a == v)
        assert actual == desired
    assert edits > 0
    return edits


def derivative_cycle(d, order):
    period = lcm(2*d, order)
    assert pow(2, order, d) == 1
    u = 0
    frequency = Fraction(0)
    zero = [0, 0]
    masses = [Fraction(0)]*d
    pairs = [Fraction(0)]*4
    for j in range(period):
        triangle = j*(j+1)//2
        coeff = (-1)**j * (2*j+1)*triangle
        u = (u+coeff)%d
        for h in range(order):
            residue = u*pow(2,h,d)%d
            weight = Fraction(1,period*order)
            masses[residue] += weight
            word = 4*residue//d if residue else 3*int(j%2 == 0)
            pairs[word] += weight
        if u:
            frequency += Fraction(sum(2*((u*pow(2,h,d))%d) >= d for h in range(order)), order)
        else:
            zero[j%2] += 1
            frequency += int(j%2 == 0)
        u = u*pow(2,j+1,d)%d
    assert u == 0
    excess = max(sum(masses[(i+j)%d] for j in range(length))-Fraction(length-1,d)
                 for i in range(d) for length in range(1,d+1))
    assert excess == {5: Fraction(1,4), 7: Fraction(1,7), 9: Fraction(1,2)}[d]
    if d == 7:
        assert pairs == [Fraction(k,14) for k in (3,4,4,3)]
    return period, tuple(zero), frequency*Fraction(1,period)


def derivative_prefix(d, places):
    # Direct enclosure, independent of the cycle calculation. Coefficients
    # at integer exponent n have magnitude <= 4(n+1)^2.
    stop = places+256
    head = 0
    for j in range(isqrt(2*stop)+1):
        n = j*(j+1)//2
        if n <= stop:
            head += (-1)**j*(2*j+1)*n*2**(stop-n)
    error = 4*((stop+1)**2+4*(stop+1)+6)
    # The low bits of this negative scaled floor encode the fractional part.
    assert -d * 2**stop < head-error <= head+error < 0
    divisor = d*2**(stop-places)
    low = (head-error)//divisor
    assert low == (head+error)//divisor
    return sum((low >> h)&1 for h in range(places))


def theta_checks():
    limit = 2048
    r = [0]*(limit+1)
    for x in range(-isqrt(limit), isqrt(limit)+1):
        for y in range(-isqrt(limit-x*x), isqrt(limit-x*x)+1):
            r[x*x+y*y] += 1
    for b in (3, 5, 7, 9):
        head = 1
        for n in range(1, limit+1):
            head = (b*head+r[n])%8
            parity = (isqrt(n)+isqrt(n//2))%2
            assert head == (pow(b,n,8)+4*parity)%8
        states = {(pow(b,n,8)+4*h)%8 for n in range(2) for h in range(2)}
        assert states == ({1,5} if b%4 == 1 else {1,3,5,7})
    return 4*limit


def main():
    audit(Path(__file__).read_text(encoding="utf-8"))
    for sample in ("x = 0.5", "x /= 2", "eval('2')", "import random", "x.unlink()"):
        try:
            audit(sample)
        except ValueError:
            continue
        raise AssertionError(sample)
    assert square_checks() == (934, 1054, 989, 29)
    cases = replacement_checks()
    assert cases == 44884
    print("block substitutions", cases)
    edits = chain_checks()
    assert edits == 154
    print("substitutions on Euler and theta supports", edits)
    print("theta prefix residues", theta_checks())
    expected = {5: (4, 20, (2, 1), Fraction(21,40)),
                7: (3, 42, (3, 3), Fraction(1,2)),
                9: (6, 18, (6, 3), Fraction(7,12))}
    for d, (order, period, zero, frequency) in expected.items():
        assert derivative_cycle(d, order) == (period, zero, frequency)
        ones = derivative_prefix(d,4096)
        assert ones == {5: 2115, 7: 2084, 9: 2292}[d]
        print("derivative divisor, period, zero counts, limit, first 4096 ones",
              d, period, zero, frequency, ones)
    print("PASS")


if __name__ == "__main__":
    main()
