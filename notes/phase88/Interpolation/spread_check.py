"""Finite controls for the ordered basis spread over F_2^3."""

from collections import Counter
from itertools import combinations, product
from math import prod


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def greedy(vectors, order):
    span = {0}
    basis = set()
    for index in order:
        vector = vectors[index]
        if vector not in span:
            basis.add(index)
            span |= {value ^ vector for value in span}
    return frozenset(basis)


def independent(vectors, indices):
    """Test all nonempty subset sums, independently of the greedy scan."""
    for size in range(1, len(indices) + 1):
        for subset in combinations(indices, size):
            total = 0
            for index in subset:
                total ^= vectors[index]
            if total == 0:
                return False
    return True


def all_bases(vectors):
    for size in range(min(3, len(vectors)), -1, -1):
        bases = [
            frozenset(indices)
            for indices in combinations(range(len(vectors)), size)
            if independent(vectors, indices)
        ]
        if bases:
            return bases
    raise RuntimeError("the empty list is independent")


def basis_spread(vectors):
    return sum(greedy(vectors, reversed(range(len(vectors))))) - sum(
        greedy(vectors, range(len(vectors)))
    )


def exhaust():
    tested = 0
    admitted = Counter()
    tight = Counter()
    for size in range(1, 6):
        for vectors in product(range(8), repeat=size):
            tested += 1
            bases = all_bases(vectors)
            rank = len(bases[0])
            if not rank or frozenset.intersection(*bases):
                continue

            admitted[rank] += 1
            order = range(size)
            a = greedy(vectors, reversed(order))
            b = greedy(vectors, order)
            require(0 not in a, ("positive basis", vectors, a))
            require(a in bases and b in bases, ("basis membership", vectors))
            require(sum(a) == max(map(sum, bases)), ("maximum", vectors))
            require(sum(b) == min(map(sum, bases)), ("minimum", vectors))
            for cut in range(size - 1):
                prefix = frozenset(range(cut + 1))
                left = len(b & prefix)
                right = len(a & prefix)
                require(left == max(len(base & prefix) for base in bases),
                        ("prefix rank", vectors, cut))
                require(right == min(len(base & prefix) for base in bases),
                        ("suffix rank", vectors, cut))
                require(left >= right and (cut not in b or left > right),
                        ("cut excess", vectors, cut))
            require(size - 1 not in b, ("final cut", vectors))
            spread = sum(a) - sum(b)
            require(spread >= rank, ("spread", vectors, spread, rank))
            if spread == rank:
                tight[rank] += 1
            weights = tuple(3 ** (i * (i + 1) // 2) for i in order)
            require(prod(weights[i] for i in a) >
                    2 ** rank * prod(weights[i] for i in b),
                    ("strict weighted spread", vectors))
    return tested, admitted, tight


def controls():
    # Consecutive parallel pairs attain equality, including rank 3.
    for rank in range(1, 4):
        vectors = tuple(1 << i for i in range(rank) for _ in range(2))
        require(basis_spread(vectors) == rank, ("tight pairs", rank))

    vectors = (1, 1, 2)
    bases = all_bases(vectors)
    require(frozenset({1, 2}) in bases, "positive indices span")
    require(frozenset.intersection(*bases) == {2}, "positive coloop")
    require(basis_spread(vectors) == 1 < len(bases[0]),
            "rank-2 bound should fail with a coloop")
    print("failure without coloop exclusion: rank=2 spread=1")

    vectors = (1, 0)
    require(greedy(vectors, reversed(range(2))) == {0},
            "zero index should be necessary without positive spanning")
    print("failure without positive spanning: reverse basis={0}")

    weights = (1, 2, 4, 8)
    vectors = (1, 1, 2, 2)
    a = greedy(vectors, reversed(range(4)))
    b = greedy(vectors, range(4))
    require(prod(weights[i] for i in a) == 2 ** 2 * prod(weights[i] for i in b),
            "non-strict adjacent ratios should give equality")
    print("failure of strict conclusion at weak ratios: product ratio=4=2^2")


def main():
    tested, admitted, tight = exhaust()
    print(f"ordered lists over F_2^3 of lengths 1 through 5: {tested}")
    for rank in range(1, 4):
        print(f"rank {rank}: admitted={admitted[rank]} tight={tight[rank]}")
    controls()


if __name__ == "__main__":
    main()
