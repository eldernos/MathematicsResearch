"""Exact finite controls for Phase 87 F. Standard library, no input files."""

from itertools import combinations, product
from math import comb, gcd


def need(condition, label):
    if not condition:
        raise ValueError(label)


def rank(columns):
    """Fraction-free column elimination over Q with sparse integer entries."""
    basis = {}
    for column in columns:
        v = column.copy()
        while v:
            i = max(v)
            if i not in basis:
                basis[i] = v
                break
            w = basis[i]
            a, b = w[i], v[i]
            g = gcd(a, b)
            v = add(scale(a // g, v), scale(-b // g, w))
    return len(basis)


def scale(a, v):
    return {i: a * x for i, x in v.items() if a * x}


def add(*columns):
    out = {}
    for v in columns:
        for i, x in v.items():
            out[i] = out.get(i, 0) + x
    return {i: x for i, x in out.items() if x}


def moments(n, d, s):
    return {a: 1 for a in range(1, 1 << n) if a & s == a and a.bit_count() <= d}


def sign(s):
    return 1 if s.bit_count() % 2 else -1


def formal():
    for d in range(1, 6):
        for n in range(1, d + 2):
            full = (1 << n) - 1
            q = [moments(n, d, s) for s in range(1, full)]
            target = moments(n, d, full)
            r, ra = rank(q), rank(q + [target])
            need((r, ra) == (full - 1, full - int(n > d)), (n, d))
            if n == d + 1:
                alt = add(*(scale(sign(full ^ s), q[s - 1]) for s in range(1, full)))
                need(alt == target, ("alternation", n))
                print(f"d={d} n=1..{d} impossible; n={n} ranks {r}/{ra}, unique signed row")

    # Four atoms, all possible supports up to the proposed minimum.
    for d, bound in ((1, 2), (2, 6)):
        q = {s: moments(4, d, s) for s in range(1, 16)}
        winners = set()
        tried = 0
        for k in range(bound + 1):
            for sets in combinations(range(1, 15), k):
                tried += 1
                cols = [q[s] for s in sets]
                if rank(cols) == rank(cols + [q[15]]):
                    winners.add(sets)
        partitions = set()
        for assignment in product(range(d + 1), repeat=4):
            if len(set(assignment)) == d + 1:
                unions = [sum(1 << i for i, b in enumerate(assignment) if t >> b & 1)
                          for t in range(1, (1 << (d + 1)) - 1)]
                partitions.add(tuple(sorted(unions)))
        need(winners == partitions, ("extremizers", d))
        print(f"n=4 d={d} supports={tried} winners={len(winners)} all partitions")

    for n, d in ((5, 2), (6, 3), (7, 4)):
        full = (1 << n) - 1
        q = {s: moments(n, d, s) for s in range(1, full) if s.bit_count() <= d}
        alt = add(*(scale((-1)**(d - s.bit_count()) *
                          comb(n - s.bit_count() - 1, d - s.bit_count()), v)
                    for s, v in q.items()))
        need(rank(q.values()) == len(q) and alt == moments(n, d, full), "size cap")
        print(f"n={n} cap=d={d} unique cost={len(q)}")


# Sparse polynomials with sorted tuples of variable numbers. Atom variables
# are positive. -1 denotes sqrt(2), reduced in the product, never sampled.
def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            m = tuple(sorted(a + b))
            c = x * y
            if m[:2] == (-1, -1):
                m, c = m[2:], 2 * c
            out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c}


def power(p, k):
    v = {(): 1}
    for _ in range(k):
        v = mul(v, p)
    return v


def affine(n, s, degree, centered):
    """Eliminate the last atom. Other totals zero, x total sqrt(2) or 2."""
    root = 1 << (n - 1)
    c = {(): 2} if centered else {(-1,): 1}
    mask = (2 * root - 1) ^ s if s & root else s

    def coord(j):
        v = {(j * n + i + 1,): 1 for i in range(n - 1) if mask >> i & 1}
        if s & root:
            return add(c if j == 0 else {}, scale(-1, v))
        return v

    x, y, z = (coord(j) for j in range(3))
    fs = [x, add(scale(12, y), scale(6, power(x, 2))),
          add(scale(3, z), scale(3, mul(x, y)), power(x, 3))]
    for j in range(4, degree + 1):
        t = add(x, {(): -1}) if centered else x
        fs.append(add(coord(j - 1), power(t, j), {(): -(-1)**j} if centered else {}))
    return [{m: v for m, v in f.items() if m and m[-1] > 0} for f in fs[:degree]]


def feasible(blocks, sets, root):
    cols, augmented = [], []
    for s in sets:
        for j, v in enumerate(blocks[s]):
            cols.append(v)
            mark = {(): 1} if j == len(blocks[s]) - 1 and s & root else {}
            augmented.append(add(v, mark))
    return rank(augmented) > rank(cols)


def triangles():
    for d in range(1, 6):
        n = d + 1
        full = (1 << n) - 1
        blocks = {s: affine(n, s, d, False) for s in range(1, full)}
        cols = [v for block in blocks.values() for v in block]
        predicted = sum(sum(comb(n, k) for k in range(1, j + 1)) - 1
                        for j in range(1, d + 1))
        r = rank(cols)
        need(r == predicted, ("triangle", n, r))
        need(not add(*(scale(sign(full ^ s), v[-1]) for s, v in blocks.items())), "triangle row")
        need(not feasible(blocks, range(2, full), 1 << (n - 1)), "delete singleton")
        print(f"sqrt(2) n={n} degrees=1..{d} rank={r}/{len(cols)} deletion fails")

    for d in (4, 5):
        for n in (2, 3):
            root = 1 << (n - 1)
            blocks = {s: affine(n, s, d, True) for s in range(1, 2 * root - 1)}
            for k in range(len(blocks) + 1):
                winners = [q for q in combinations(blocks, k) if feasible(blocks, q, root)]
                if winners:
                    break
            cost = k if winners else None
            need(cost == (2 if d == 5 else (6 if n == 3 else None)), "centered minimum")
            print(f"centered n={n} d={d} cost={cost} minimizers={len(winners)}")

    # Total one, menu x^2, 3x. Mirrored top coefficient one requires
    # 3(a-b)=2 on two atoms. A rational solution exists, no integral one.
    need(rank([{(1,): 3}, {(1,): -3}, {(1,): 2}]) == 1 and
         all((3 * (a - b) - 2) % 3 for a, b in product(range(3), repeat=2)), "lattice")
    print("x^2,3x root coefficient 1: pair rational yes, integral no")


if __name__ == "__main__":
    formal()
    triangles()
