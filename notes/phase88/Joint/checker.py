"""Finite controls for Joint. Python 3.10+, standard library, no assertions."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import floor
from sys import argv


def require(ok, what):
    if not ok:
        raise ValueError(what)


def term(m):
    return Q(2, m * 3**m)


def turn(z, h):
    c, d, e = h
    return z * (c + z * (d + z * e))


def bin_at(k, t):
    return floor(k * (t - floor(t)))


def controls():
    # Production parameters r=2, K=3, w=1. Compare the Lean evaluations.
    starts = [n for n in range(28) if 9 <= n < 27 and
              15 <= 2 * ((n-2)//2) and 2 * ((n-2)//2) + 3 < 27]
    require(starts == list(range(18, 26)), "production starts")
    t = turn(term(1) + term(3), (-1, 1, 0))
    require(t == Q(-1400, 6561), "signed turn")
    u = sum(term(m) for m in range(1, 22, 2))
    i = bin_at(3, 3**20 * turn(u, (-1, 1, -1)))
    require(i == 2, "production bin")
    print("r=2 starts", starts, "r=0 signed turn", t, "r=2 bin", i)
    require(bin_at(4, Q(-1, 4)) == 3 and bin_at(4, Q(-1)) == 0, "floor")
    # At X=2/3, (-4,3) has zero derivative. Test both nearby signs.
    for delta in (0, Q(1, 1000), Q(-1, 1000)):
        x = Q(2, 3) + delta
        slope = -4 + 6*x
        require(slope == 6*delta, "derivative sign")
        if delta:
            require(abs(slope) * 2**7 < 1 <= abs(slope) * 2**8, "amplification")
            require(2**(3+8)*turn(x, (-4, 3, 0)) ==
                    2**3*turn(x, (-1024, 768, 0)), "shift")
        else:
            require(slope * 2**8 == 0, "zero stays zero")
    # A full cyclic grid has uniform marginals, even on the diagonal.
    # On the diagonal character (1,-1) is constant. The other grid has
    # every difference equally often. All comparisons are modulo 5.
    diagonal = [(j, j) for j in range(5) for _ in range(5)]
    square = list(product(range(5), repeat=2))
    for points in (diagonal, square):
        for axis in zip(*points):
            require([axis.count(j) for j in range(5)] == [5]*5, "marginal")
    require(all((x-y) % 5 == 0 for x, y in diagonal), "diagonal")
    require(sum((x-y) % 5 == 0 for x, y in square) == 5, "grid")
    # The inverse-list tie rule differs from forward-list order in width 3.
    tied = [(1, 2, 0), (2, 0, 1)]
    winner = min(tied, key=lambda p: tuple(p.index(j) for j in range(3)))
    require(winner == tied[1], "inverse tie")
    print("zero and signed slopes, shift, diagonal and inverse tie passed")


# Deliberately reduce the shell and increase the width so every completion
# is accessible. Retain the exact cuts, grid, pivot, signed rows and bins.
N, R, K, W = 9, 2, 4, 2
QBLOCKS, REM = divmod(N, W)
STRIDE = N // K + 1
ENDS = list(range(0, (6*K+1)*STRIDE, STRIDE))
PATHS = list(product((0, 1), repeat=QBLOCKS))  # first bit 0 means identity
ROWS = list(product(range(-K, K+1), repeat=3))
PAST = sum(term(m) for m in range(1, N, 2))


def observations(b):
    s = 0
    for n in range(ENDS[-1]):
        while 3**(s+1) <= b**n:
            s += 1
        center = 2 * (max(0, s-R)//2)
        u = center+K
        if N <= s < 3*N and N+2*K <= center and u < 3*N-2*REM:
            p = ((center-N)//2 + W-K)//W
            require(0 <= p < QBLOCKS and
                    center-2*K < N+4*p < N+4*p+2 <= center, "pivot")
            yield n, u, p


def truncation(path, u):
    past = 0 if argv[1:] == ["--omit-history"] else PAST
    return past + sum(term(m) for j, bit in enumerate(path)
                      if (m := N+4*j+2*bit) <= u)


def all_bins(b, n, u):
    # Compute every bin as an integer residue. Independently recompute
    # each one with fractions, inverse permutations and a direct odd sum.
    table = {}
    changed = 0
    for path in PATHS:
        z = truncation(path, u)
        a, v = z.numerator, z.denominator
        den = v**3
        nums = (a*v*v, a*a*v, a**3)
        bins = [K * ((b**n * (c*nums[0]+d*nums[1]+e*nums[2])) % den) // den
                for c, d, e in ROWS]
        perms = list(permutations(range(W)))
        direct = sum(term(m) for m in range(1, u+1, 2) if m < N or
                     perms[path[(m-N)//4]].index(((m-N)//2) % W) == 0)
        require(direct == z, "inclusive sum or inverse slots")
        for h, i in zip(ROWS, bins):
            require(bin_at(K, b**n*turn(direct, h)) == i, "bin mismatch")
        changed += bin_at(K, b**n*turn(z, (1, -1, 0))) != bin_at(
            K, b**n*turn(z-PAST, (1, -1, 0)))
        table[path] = bins
    return table, changed


def finite_tree():
    # A coordinate of each vector is twice a score. Accumulate all grid
    # prefixes including repeated endpoints with identical retained sets.
    energies = {x[:j]: 0 for x in PATHS for j in range(QBLOCKS+1)}
    pairs = dict.fromkeys(energies, 0)
    axes = dict.fromkeys(energies, 0)
    touched = changed = partial = 0
    for b in range(2, K+2):
        events = list(observations(b))
        tables = []
        for n, u, p in events:
            table, diff = all_bins(b, n, u)
            changed += diff
            partial += int((u-N)//2 % W == 0)
            tables.append((n, p, table))
        print("base", b, "starts/cuts/pivots", events)
        for idx, h in enumerate(ROWS):
            axis = sum(c != 0 for c in h) <= 1 and h[2] == 0
            scores = {x: [0]*K for x in PATHS}
            j = 0
            for end in ENDS:
                while j < len(tables) and tables[j][0] < end:
                    _, p, table = tables[j]
                    for x, v in scores.items():
                        y = x[:p]+(1-x[p],)+x[p+1:]
                        v[table[x][idx]] += 1
                        v[table[y][idx]] -= 1
                    j += 1
                level = scores
                for depth in range(QBLOCKS, -1, -1):
                    parent = {}
                    for x, v in level.items():
                        require(sum(v) == 0, "partition")
                        en = sum(t*t for t in v)
                        if depth == 0 or h == (0, 0, 0):
                            require(en == 0, "zero row or root")
                        energies[x] += en
                        if h[2] == 0:
                            pairs[x] += en
                        if axis:
                            axes[x] += en
                        if depth and x[-1] == 0:
                            other = level[x[:-1]+(1,)]
                            parent[x[:-1]] = [a+b for a, b in zip(v, other)]
                    level = parent
                touched += K
    require(changed > 0 and partial > 0, "history and straddler")
    require(touched == K**2*(2*K+1)**3*(6*K+1), "menu")
    print("tests", touched, "paths", len(PATHS), "partial", partial,
          "changed without history", changed)
    winners = []
    for tag, tree in (("full", energies), ("pair", pairs), ("two axes", axes)):
        prefix = ()
        for j in range(QBLOCKS):
            children = [prefix+(i,) for i in range(2)]
            costs = [Q(tree[x], (2 * 2**(QBLOCKS-len(x)))**2) for x in children]
            # Uniformly duplicating the tests doubles every potential.
            winner = min(range(2), key=costs.__getitem__)
            require(min(range(2), key=lambda i: 2*costs[i]) == winner, "duplicates")
            prefix = children[winner]
            print(tag, "costs", *costs, "choose", winner)
        print(tag, "path", prefix)
        winners.append(prefix)
    require(winners == [(0, 0, 0, 1), (0, 0, 0, 1), (0, 0, 1, 1)], "descent")
    require(pairs != axes and energies != pairs, "omitted tests")


if __name__ == "__main__":
    require(argv[1:] in ([], ["--omit-history"]), "usage: checker.py [--omit-history]")
    controls()
    finite_tree()
