#!/usr/bin/env python3
"""Exact checks for the squarefree-index Lambert collision proof."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def numerical_budgets():
    k = 256
    beta = Fraction(1, 10**6 * k**2)
    assert (200 * (2*k) + 8) * beta < Fraction(1, 100)
    assert 1 - Fraction(1, 6) - Fraction(1, 100) - Fraction(1, 10) > Fraction(1, 2)
    assert 12*k*beta < Fraction(1, 100)
    assert Fraction(5, 2)**25 > 1/(10*beta)
    assert 10 + Fraction(101, 99)*25 < 40 < Fraction(k - 1, 4)
    # e<3. The geometric majorant is worst at dimension one.
    ratio = Fraction(3, 50)
    assert 3**4 * ratio**100 / (1 - ratio**2) < Fraction(1, 1000)
    assert 3**4 * ratio**100 < 1


def bonferroni(count, depth):
    return sum((-1)**k * comb(count, k) for k in range(min(count, depth)+1))


def product_sieve():
    checks = 0
    for counts in product(range(8), repeat=3):
        for orders in product((2, 4), repeat=3):
            upper = [bonferroni(v, m) for v, m in zip(counts, orders)]
            gaps = [comb(v, m) for v, m in zip(counts, orders)]
            joint_upper = prod(upper)
            lower = joint_upper - sum(gaps[i]*prod(upper[:i]+upper[i+1:])
                                      for i in range(3))
            assert lower <= (sum(counts) == 0) <= joint_upper
            checks += 1
    return checks


def omegas(x, z):
    full = [0]*(x+1)
    small = [0]*(x+1)
    for p in range(2, x+1):
        if full[p]:
            continue
        for n in range(p, x+1, p):
            full[n] += 1
            small[n] += p <= z
    return full, small


def finite_pairs(x, z, width, base_target):
    # Fixed illustrative parameters allow testing actual pairs at small x.
    full, small = omegas(x, z)
    seen = set()
    productive = 0
    chosen = set()
    for n in range(x//2 + 1, x-width+1):
        hits = [n+i for i in range(width) if small[n+i] == base_target + 2*i]
        for s in hits:
            assert s not in seen
            assert n == s - (small[s] - base_target)//2
            seen.add(s)
        for a, b in combinations(hits, 2):
            same_tail = full[a]-small[a] == full[b]-small[b]
            assert same_tail == (2*a-full[a] == 2*b-full[b])
            if same_tail:
                assert a not in chosen and b not in chosen
                chosen.update((a, b))
                productive += 1
                break
    assert len(chosen) == 2*productive
    assert productive > 0
    return len(seen), productive


def main():
    numerical_budgets()
    print(f"Numerical sieve budgets passed; {product_sieve()} exact product-sieve checks")
    for x in (2**15, 2**17):
        print(f"x={x}, z=61, width=8, base target=1:", finite_pairs(x, 61, 8, 1),
              "(distinct eligible sources, source-disjoint completed collisions)")


if __name__ == "__main__":
    main()
