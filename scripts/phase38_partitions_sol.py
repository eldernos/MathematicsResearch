#!/usr/bin/env python3
"""Exact finite certificates for the Phase 38 Wave I Track D note."""

from collections import defaultdict
from collections.abc import Callable, Iterable
from fractions import Fraction
from functools import cache
from math import factorial, gcd, lcm


def valuation(n: int, p: int) -> int:
    """Return the valuation of a nonzero integer."""
    assert n
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def remove_primes(n: int, primes: tuple[int, ...]) -> int:
    for p in primes:
        n //= p ** valuation(n, p)
    return n


def term(n: int) -> Fraction:
    return Fraction(1, n << n)


def value(indices: Iterable[int]) -> Fraction:
    return sum(map(term, indices), Fraction())


def subset_sums(weights: list[int]) -> list[int]:
    sums = [0]
    for weight in weights:
        sums += [total + weight for total in sums]
    return sums


def positions(mask: int) -> Iterable[int]:
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


class IndexPool:
    """Enumerate all supported edges by meet-in-the-middle residue matching."""

    def __init__(self, indices: Iterable[int], support: tuple[int, ...] = (2,)):
        self.indices = tuple(indices)
        assert self.indices == tuple(sorted(set(self.indices)))
        terms = list(map(term, self.indices))
        self.scale = lcm(*(t.denominator for t in terms))
        self.weights = [t.numerator * (self.scale // t.denominator) for t in terms]
        modulus = remove_primes(self.scale, support)
        split = len(terms) // 2
        left = defaultdict(list)
        for mask, total in enumerate(subset_sums(self.weights[:split])):
            left[total % modulus].append(mask)
        self.groups = [
            low | (high << split)
            for high, total in enumerate(subset_sums(self.weights[split:]))
            for low in left[(-total) % modulus]
            if low or high
        ]
        self.groups.sort(key=lambda g: (g.bit_length(), g.bit_count(), self.decode(g)))
        self.by_position = [
            [group for group in self.groups if group & (1 << i)]
            for i in range(len(terms))
        ]
        self.full = (1 << len(terms)) - 1

    def decode(self, mask: int) -> tuple[int, ...]:
        return tuple(self.indices[i] for i in positions(mask))

    def amount(self, mask: int) -> Fraction:
        return Fraction(sum(self.weights[i] for i in positions(mask)), self.scale)

    def span(self, mask: int) -> int:
        first = (mask & -mask).bit_length() - 1
        return self.indices[mask.bit_length() - 1] - self.indices[first]

    def minimax(self, required: int, cost: Callable[[int], int]):
        """Cover all required indices with disjoint edges, minimizing the max cost."""
        @cache
        def solve(available: int):
            remaining = available & required
            if not remaining:
                return 0, ()
            first = (remaining & -remaining).bit_length() - 1
            answers = []
            for group in self.by_position[first]:
                if group & available != group:
                    continue
                tail = solve(available ^ group)
                if tail is not None:
                    answers.append((max(cost(group), tail[0]), (group,) + tail[1]))
            return min(answers, default=None)

        return solve(self.full)

    def max_mass(self):
        """Maximize completed mass, permitting every vertex to be unfinished."""
        @cache
        def solve(available: int):
            if not available:
                return 0, ()
            bit = available & -available
            first = bit.bit_length() - 1
            best = solve(available ^ bit)
            for group in self.by_position[first]:
                if group & available == group:
                    mass, tail = solve(available ^ group)
                    mass += sum(self.weights[i] for i in positions(group))
                    best = max(best, (mass, (group,) + tail))
            return best

        mass, groups = solve(self.full)
        return Fraction(mass, self.scale), groups

    def greedy(self, required: int, allow_unfinished: bool = False):
        available = self.full
        chosen = []
        for first in positions(required):
            if not (available & (1 << first)):
                continue
            group = next((g for g in self.by_position[first] if g & available == g), None)
            if group is None:
                if not allow_unfinished:
                    return None
                available ^= 1 << first
            else:
                chosen.append(group)
                available ^= group
        return tuple(chosen)


def certify_local_prime_completion() -> None:
    for p, expected in ((5, 2), (7, 6), (11, 4), (13, 3), (41, 4)):
        residues = [pow(j * (1 << j), -1, p) for j in range(1, expected + 1)]
        assert all((total + residues[0]) % p for total in subset_sums(residues[1:-1]))
        assert any((total + residues[0] + residues[-1]) % p == 0
                   for total in subset_sums(residues[1:-1]))
    assert value((13, 39)).denominator % 3 == 0
    assert value((3, 6, 13, 39)).denominator == 1 << 39
    print("Local OP-19 minima verified for five primes, including the same-cutoff lift at 13")


def certify_finite_optimization() -> None:
    first_six = (1 << 6) - 1
    before = IndexPool(range(1, 24))
    assert before.minimax(first_six, before.span) is None
    pool = IndexPool(range(1, 25))
    assert pool.minimax(pool.full, pool.span) is None
    assert pool.decode(pool.by_position[2][0]) == (3, 12)
    assert pool.decode(pool.by_position[5][0]) == (6, 12)
    assert pool.greedy(first_six) is None
    assert pool.minimax(first_six, pool.span)[0] == 21
    best, _ = pool.max_mass()
    greedy_mass = sum(map(pool.amount, pool.greedy(pool.full, allow_unfinished=True)), Fraction())
    common = value((1, 2, 4, 5, 8, 10, 16))
    assert best == common + value((3, 6, 24))
    assert greedy_mass == common + value((3, 12))
    assert best - greedy_mass == Fraction(346795, 134217728)
    assert pool.amount(pool.full) - best == value((7, 9, 11, 12, 13, 14, 15, 17,
                                                  18, 19, 20, 21, 22, 23))
    print("Horizon 24: optimal span 21 for [1,6], greedy infeasible, mass gain 346795/134217728")

    pool = IndexPool(range(1, 29))
    optimum, _ = pool.minimax(first_six, pool.span)
    greedy = pool.greedy(first_six)
    assert (optimum, max(map(pool.span, greedy))) == (21, 22)
    print("Horizon 28: maximum delay for [1,6] improves from 22 to 21")

    selected = IndexPool((3, 6, 12, 14, 21, 24, 28))
    optimum, groups = selected.minimax(selected.full, selected.span)
    greedy = selected.greedy(selected.full)
    optimized_groups = tuple(map(selected.decode, groups))
    greedy_groups = tuple(map(selected.decode, greedy))
    assert optimized_groups == ((3, 6, 24), (12, 14, 21, 28))
    assert greedy_groups == ((3, 12), (6, 14, 21, 24, 28))
    assert (optimum, max(map(selected.span, greedy))) == (21, 22)

    def width(mask: int) -> int:
        return selected.amount(mask).numerator.bit_length()

    assert (max(map(width, groups)), max(map(width, greedy))) == (23, 22)
    merged_ones = selected.amount(selected.full).numerator.bit_count()

    def carry(packing: Iterable[int]) -> int:
        return sum(selected.amount(g).numerator.bit_count() for g in packing) - merged_ones

    assert carry(groups) == carry(greedy) + 5
    print("Seven-index exact cover: optimal span 21 vs 22, width 23 vs 22, five extra carry merges")


def certify_selective_cancellation() -> None:
    indices = (5, 10, 14, 21, 28)
    pool = IndexPool(indices, (2, 3))
    v = pool.amount(pool.full)
    assert pool.full in pool.groups and v == Fraction(20461349, 3 * (1 << 30))
    assert lcm(*(term(n).denominator for n in indices)) == 3 * 5 * 7 * (1 << 30)
    dyadic_pool = IndexPool(indices)
    assert dyadic_pool.full not in dyadic_pool.groups

    ray = tuple(105 << j for j in range(6))
    residues = [pow(2, -(n + j), 105) for j, n in enumerate(ray)]
    assert sum(residues) % 35 == 0 and gcd(sum(residues), 3) == 1
    assert value(ray).denominator == 3 << (ray[-1] + 5)
    assert value((3, 9, 27, 81)).denominator == 81 << 81

    # The highest depth on this BBP slot ray is a unique 3-adic pole.
    # This is the -1 slot, d = 8k+5, on the ray d = 5 * 9**j.
    denominators = [5 * 9 ** j for j in range(5)]
    residues = [-pow(9 ** j * pow(2, (d - 5) // 2, 5), -1, 5)
                for j, d in enumerate(denominators)]
    mask = next(mask for mask, total in enumerate(subset_sums(residues))
                if mask & 1 and total % 5 == 0)
    chosen = tuple(positions(mask))
    amount = sum((Fraction(-1, denominators[j] << ((denominators[j] - 5) // 2))
                  for j in chosen), Fraction())
    assert remove_primes(amount.denominator, (2, 3)) == 1
    assert valuation(amount.denominator, 3) == 2 * max(chosen)
    print("Selective cancellation: 5 and 7 removed, exact 3 depth retained on Taylor and BBP groups")


def certify_unfinished_tradeoffs() -> None:
    cutoff = 12
    closed = (1, 2, 3, 4, 5, 8, 10, 12)
    prefix = value(range(1, cutoff + 1))
    completed = value(closed)
    unfinished = prefix - completed
    assert unfinished == value((6, 7, 9, 11))

    def q_odd(x: Fraction) -> int:
        return remove_primes(x.denominator, (2,))

    assert q_odd((1 << cutoff) * unfinished) == q_odd((1 << cutoff) * prefix) == 693
    assert (1 << cutoff) * unfinished > 10
    # A dyadic packing that instead uses {3,6,24} closing every vertex <= 6.
    early = 6
    closed_through_early = value((1, 2, 3, 4, 5, 6, 10, 24))
    early_prefix = value(range(1, early + 1))
    extra = closed_through_early - early_prefix
    assert extra == value((10, 24))
    assert Fraction(1, extra.denominator) <= extra < Fraction(1, (early + 1) << early)
    assert closed_through_early.denominator == 1 << 27
    assert closed_through_early.numerator.bit_length() == 27
    assert value((5, 8, 10)) == Fraction(7, 1 << 10)
    print("Unfinished pieces: odd denominator 693 at cutoff 12; closing cutoff 6 uses 27 bits")


def certify_factorials() -> None:
    count = 0
    for maximum in range(3, 16):
        scale = factorial(maximum)
        weights = [scale // factorial(k) for k in range(maximum)]
        odd = remove_primes(scale, (2,))
        for total in subset_sums(weights):
            assert (1 + total) % odd
            count += 1
    assert count == 65528
    # For S={2,3}, Størmer's S-smooth candidates may contain a genuine group.
    assert Fraction(1, factorial(4)) + Fraction(1, factorial(3)) == Fraction(5, 24)
    print("Factorials: 65,528 distinct positive subsets checked, all nondyadic")


def main() -> None:
    if not __debug__:
        raise SystemExit("Run without Python optimization to enable certificate assertions.")
    certify_local_prime_completion()
    certify_finite_optimization()
    certify_selective_cancellation()
    certify_unfinished_tradeoffs()
    certify_factorials()
    print("All Phase 38 partition certificates passed.")


if __name__ == "__main__":
    main()
