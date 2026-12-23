"""Exact finite controls for Wide. No assertions, floating point or network."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import permutations, product
from math import factorial, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("finite control failed")


def mul(z, v):
    x, y = z
    a, b = v
    return x*a - y*b, x*b + y*a


def times(factors):
    z = (1, 0)
    for f in factors:
        z = mul(z, f)
    return z


def sub(z, v):
    return z[0] - v[0], z[1] - v[1]


def add(z, v):
    return z[0] + v[0], z[1] + v[1]


def scale(n, z):
    return n*z[0], n*z[1]


def norm(z):
    return z[0]**2 + z[1]**2


def total(values):
    z = (0, 0)
    for v in values:
        z = add(z, v)
    return z


def digest(value):
    return sha256(str(value).encode("ascii")).hexdigest()[:20]


def grid(r, K):
    return 1 << (4096*r**3*(1+3*r*K)-1).bit_length()


@cache
def factor(turn, D):
    """Integer pair in units of 1/D using the LS-47 angle rule."""
    h = (32*D-1).bit_length()
    pi0 = sum((-1)**((m-1)//2)*(Q(16, m*5**m)-Q(4, m*239**m))
              for m in range(1, h+1, 2))
    x = Q((2*pi0*(turn % 1)*D)//1, D)
    k = 7
    while 7**(k+1)*D > factorial(k+1):
        k += 1
    result = total(scale(x**j / factorial(j), ((1, 0), (0, 1), (-1, 0), (0, -1))[j % 4])
                   for j in range(k+1))
    return tuple((v*D)//1 for v in result)


def completion(rows, unused, classes):
    """Sum of products over distinct actual-label permutations of unused."""
    counts = Counter(classes[i] for i in unused)
    kinds = sorted(counts)
    representatives = [classes.index(k) for k in kinds]
    check(len(rows) == len(unused))
    check(all(row[i] == row[classes.index(classes[i])]
              for row in rows for i in unused))

    @cache
    def visit(state):
        if not any(state):
            return (1, 0)
        row = rows[-sum(state)]
        return total(scale(n, mul(row[representatives[j]],
                                  visit(state[:j]+(n-1,)+state[j+1:])))
                     for j, n in enumerate(state) if n)

    return visit(tuple(counts[k] for k in kinds))


def geometry():
    w = 1
    onset = {}
    for r in range(1, 4097):
        J = r.bit_length().bit_length()
        w = max(w, r//J)
        wf = max(1, r//96)
        for name, width in (("Wide", w), ("WideFast", wf)):
            if width > 1:
                onset.setdefault(name, r)
        if r >= 256:
            check(r <= 2*w*J and w*J <= 2*r)
        if r >= 96:
            check(239**(12*wf) <= 3**r)
    check(onset == {"Wide": 4, "WideFast": 192})
    print("births", onset, "widths at 4096", w, wf)

    def orders(word, a):
        return prod(factorial(len(word[i::a])) //
                    prod(factorial(n) for n in Counter(word[i::a]).values())
                    for i in range(a))

    word = list(range(5))*3
    check(orders(word, 5) == 1)
    check(orders(word, 1) == factorial(15)//6**5)
    # Scaled-down one-bit budget, compared with explicit accepted words.
    r, w = 9, 6
    words = list(product(range(3), repeat=w))
    accepted = 0
    for a in range(1, isqrt(r)+1):
        groups = Counter(tuple(tuple(sorted(v[i::a])) for i in range(a)) for v in words)
        for v in words:
            check(orders(v, a) == groups[tuple(tuple(sorted(v[i::a])) for i in range(a))])
            accepted += orders(v, a) <= 2**w
    print("toy histogram pairs accepted", accepted, "of", len(words)*isqrt(r))

    for q, sign in product((2, 3, 5), (1, -1)):
        freqs = [(sign*q*q)**i for i in range(20)]
        for p in range(1, 6):
            for a in range(p):
                xs = freqs[a::p]
                pairs = Counter(x+y for x in xs for y in xs)
                check(sum(t*t for t in pairs.values()) == 2*len(xs)**2-len(xs))
    print("fourth moments 90 filters OK")


def arithmetic():
    """Check the factorial denominators and one signed paired sum."""
    sums = {}
    for radix in (2, 3, 5, 239):
        u, fac, direct = 0, 1, Q(0)
        for m in range(1, 82):
            coeff = (2 if radix < 5 else
                     (16 if radix == 5 else -4)*(-1)**((m-1)//2))
            if m % 2 == 0:
                coeff = 0
            u = m*radix*u + coeff*fac
            fac *= m
            direct += Q(coeff, m*radix**m)
            check(direct == Q(u, fac*radix**m))
        sums[radix] = direct
    check(3 < sums[5]+sums[239] < 4)
    check(factor(Q(-1, 4), 4096) == factor(Q(3, 4), 4096))


def real_window(M):
    """A genuine local projection in shell 4. No claim about later choices."""
    r, N, K, w = 4, 81, 6, 2
    D = grid(r, K)
    L = M*K
    B = N+1+2*L
    n = B+r
    l, u = B-2*L, B+L
    check(l == N+1 and u < 3*N-2*(N % w))
    starts = list(range(N, 3*N-2*(N % w), 2*w))
    fresh = [m for m in starts if l < m <= u]
    check(len(fresh) == (4 if M == 1 else 9))
    # Columns (0,1), first block identity, label 1 absent in the past.
    periodic = M > 1

    def weight(m):
        if periodic and (m-1)//2 % 2:
            return Q(0)
        return Q(1 if periodic else 2, m*3**m)

    check(weight(N+2) != 0 or periodic)
    fixed = times([factor(0, D), factor(3**n*weight(N+2), D)])
    rows = [tuple(factor(i*3**n*weight(m), D) if m <= u else (D, 0)
                  for i in range(w)) for j in fresh for m in (j, j+2)]
    dp = times(completion(rows[k:k+w], [0, 1], (0, 1))
               for k in range(0, len(rows), w))
    leaves = [mul(fixed, times(row[i] for row, i in zip(rows, labels)))
              for bits in product((0, 1), repeat=len(fresh))
              for labels in [sum(((b, 1-b) for b in bits), ())]]
    check(mul(fixed, dp) == total(leaves))
    check(len(set(leaves)) > 1)
    print("shell 4", "M", M, "n", n, "cuts", l, u, "fresh", len(fresh),
          "leaves", len(leaves), "sum", digest(total(leaves)))


def miniature():
    """All conditional forecasts, with a lower straddler and a partial top."""
    w, blocks, D = 3, 3, grid(2, 9)
    size = w*blocks
    perms = list(permutations(range(w)))
    leaves = [sum(ps, ()) for ps in product(perms, repeat=blocks)]
    nodes = defaultdict(list)
    for leaf in leaves:
        for j in range(size+1):
            nodes[leaf[:j]].append(leaf)

    def available(node):
        used = node[len(node)//w*w:]
        return tuple(i for i in range(w) if i not in used)

    # Artificial shell slots m = 3,5,...,19 with one past slot m=1.
    # Cuts in slot counts here. 1 fixes a whole lower block, 8 reads
    # only two slots in the third. (4,5) has equal disclosure counts.
    cuts = ((0, 4), (1, 5), (4, 5), (4, 8), (6, 9))
    tests = (((1, 1, 1), 1), ((1, 0, 0), 2), ((0, 1, -1), 1))
    vectors = {node: [] for node in nodes}
    comparisons = 0
    denom = len(leaves)**2

    def weight(k):
        m = 3+2*k
        return Q(2, m*3**m)

    for col, power in tests:
        R = Q(2*col[0], 3)
        g = power*R**(power-1)
        for l, u in cuts:
            s, t = ((cut+w-1)//w*w for cut in (l, u))
            bpow = 3**(u*2+5)
            rows = [tuple(factor(bpow*g*weight(k)*i, D) if l <= k < u
                          else (D, 0) for i in col) for k in range(size)]

            def intercept(node):
                x = R+sum(weight(k)*col[node[k]] for k in range(l))
                return factor(bpow*x**power, D)

            values = {leaf: mul(intercept(leaf), times(rows[k][i] for k, i in enumerate(leaf)))
                      for leaf in leaves}
            if len(set(col)) == 1:
                check(len(set(values.values())) == 1)

            # Oracle via grouping complete leaves, without the block recursion.
            lower = {node: scale(len(leaves)//len(group), total(values[v] for v in group))
                     for node, group in nodes.items() if len(node) == s}
            centered = {v: sub(scale(len(leaves), values[v]), lower[v[:s]]) for v in leaves}
            oracle = {node: scale(len(leaves)//len(group), total(centered[v] for v in group))
                      for node, group in nodes.items()}

            def mean(node):
                z = mul(intercept(node), times(rows[k][i] for k, i in enumerate(node)))
                count = 1
                for start in range(len(node)//w*w, size, w):
                    j = max(start, len(node))
                    unused = available(node) if j == len(node) else range(w)
                    z = mul(z, completion(rows[j:start+w], unused, col))
                    count *= factorial(len(unused))
                return scale(denom//count, z)

            for node in nodes:
                j = len(node)
                change = sub(oracle[node], oracle[node[:-1]])
                actual = sub(mean(node), mean(node[:-1])) if s < j <= t else (0, 0)
                check(actual == change)
                if len(set(col)) == 1 or s == t:
                    check(oracle[node] == (0, 0))
                vectors[node].append(oracle[node] if l == 0 else add(vectors[node][-1], oracle[node]))
                comparisons += 1

    def score(node):
        return sum(map(norm, vectors[node]))

    for node in nodes:
        if len(node) == size:
            continue
        children = [node+(i,) for i in available(node)]
        increments = [sum(norm(sub(z, v)) for z, v in zip(vectors[c], vectors[node]))
                      for c in children]
        check(sum(score(c) for c in children) == len(children)*score(node)+sum(increments))

    node = ()
    strict = 0
    while len(node) < size:
        choices = sorted((score(node+(i,)), i) for i in available(node))
        strict += len({s for s, i in choices}) > 1
        node += (choices[0][1],)
    check(strict and node != (0, 1, 2)*blocks)
    print("toy leaves", len(leaves), "nodes", len(nodes), "increments", comparisons,
          "winner", node, "unequal steps", strict, "score", digest(score(node)))


if __name__ == "__main__":
    geometry()
    arithmetic()
    real_window(1)
    real_window(2)
    miniature()
    # e((x+y)^2/4) for two independent bits has rank two.
    check(sub(mul((1, 0), (1, 0)), mul((0, 1), (0, 1))) == (2, 0))
    print("nonlinear determinant 2")
