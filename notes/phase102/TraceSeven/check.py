"""Exact parity certificates, five-term witness and independent short-support regression."""
from collections import deque
from itertools import combinations, product
from math import gcd


def check(test, label):
    if not test:
        raise ValueError(label)


def conv(x, y, mod=7):
    out = {}
    for j, a in x.items():
        for k, b in y.items():
            out[j+k] = (out.get(j+k, 0)+a*b) % mod
    return {k: a for k, a in out.items() if a}


def corr(h, mod=7):
    return conv(h, {-j: a for j, a in h.items()}, mod)


def certificate(h):
    check(h and all(a % 7 for a in h.values()), "normalize first")
    w = max(h)-min(h)
    a = corr(h)
    powers = [{0: 1}]
    for _ in range(6):
        powers.append(conv(powers[-1], a))
    basis = [{}, {}]
    words = []
    todo = deque([(0, {0: 1}, ())])
    while todo:
        parity, f, digits = todo.popleft()
        if parity and f.get(0):
            n = sum(d*7**i for i, d in enumerate(digits))
            check(n % 2 and len(digits) <= 2*w+1, "word")
            return n, f[0]
        vec = dict(f)
        while vec:
            pivot = max(vec)
            if pivot not in basis[parity]:
                scale = pow(vec[pivot], -1, 7)
                basis[parity][pivot] = {k: v*scale % 7 for k, v in vec.items()}
                break
            row = basis[parity][pivot]
            t = vec[pivot]
            for k, v in row.items():
                vec[k] = (vec.get(k, 0)-t*v) % 7
                if not vec[k]:
                    del vec[k]
        else:
            continue
        words.append(digits)
        for d, p in enumerate(powers):
            u = {k//7: v for k, v in conv(f, p).items() if k % 7 == 0}
            check(all(abs(k) <= w and u[-k] == v for k, v in u.items()), "support")
            todo.append(((parity+d) % 2, u, digits+(d,)))
    check(len(words) <= 2*(w+1), "dimension")
    return words


def moment(h, n):
    # Independently square the coefficient vector of h^n.
    power = {0: 1}
    for _ in range(n):
        power = conv(power, h)
    return sum(t*t for t in power.values()) % 7


def primitive(z):
    d = gcd(*z)
    if not d:
        return z
    if next(a for a in z if a) < 0:
        d = -d
    return tuple(a//d for a in z)


def cross(a, b):
    return primitive(tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)))


def keys(n):
    # Position differences have sum zero and positive mass at most n.
    return {primitive((x, y, z)) for x, y, z in product(range(-n, n+1), repeat=3)
            if min(x, y, z) < 0 < max(x, y, z)
            and abs(x)+abs(y-x)+abs(z-y)+abs(z) <= 2*n}


def regression():
    # Use a direct Laurent convolution on generic representatives of all strata.
    rel = keys(5)
    rays = {z for a, b in combinations(rel, 2) if min(z := cross(a, b)) > 0}
    check(keys(3) <= rel and (len(keys(3)), len(rel), len(rays)) == (20, 95, 663), "rays")
    generic = [(1, 11, 121)]
    check(all(sum(x*y for x,y in zip(a, generic[0])) for a in rel), "rank zero")
    for a in sorted(rel):
        # Two positive independent solutions in a^perp. Their combination
        # with a sufficiently large multiplier avoids every other plane.
        pos = sum(max(x, 0) for x in a)
        neg = sum(max(-x, 0) for x in a)
        v = tuple(neg if x > 0 else pos if x < 0 else 1 for x in a)
        t = cross(a, v)
        z = tuple(10000*x+y for x, y in zip(v, t))
        check(min(z) > 0 and {b for b in rel if sum(x*y for x,y in zip(b,z)) == 0} == {a},
              "plane")
        generic.append(z)
    reps = set()
    for c in product(range(1, 7), repeat=4):
        if sum(x*x for x in c) % 7 == 0:
            reps.add(min(tuple(t*x % 7 for x in y) for t in range(1, 7) for y in (c, c[::-1])))
    check(len(reps) == 16, "orbits")
    survivors = []
    for u, v, w in generic+sorted(rays):
        for c in reps:
            h = dict(zip((0, u, u+v, u+v+w), c))
            if moment(h, 3) == moment(h, 5) == 0:
                check((u,v,w) in rays, "unresolved stratum")
                survivors.append(h)
    counts = [len(survivors)]
    for n in (9, 11, 13):
        if n == 13:
            for h in survivors:
                witness = certificate(h)
                check(isinstance(witness, tuple) and moment(h, witness[0]) == witness[1], "witness")
        survivors = [h for h in survivors if moment(h, n) == 0]
        counts.append(len(survivors))
    check(counts == [66, 30, 8, 0], "cascade")
    print("four terms:", len(rel), "planes,", len(rays), "rays,", counts)

def check_word(h, digits, expected):
    n = sum(d*7**i for i,d in enumerate(digits))
    check(n % 2 == 1, "even word")
    check(moment(h, n) == expected != 0, "digit order")


def reject(f, reason):
    try:
        f()
    except ValueError as exc:
        check(str(exc) == reason, "wrong rejection")
        return
    raise ValueError("accepted corruption")


def main():
    regression()
    h = dict(enumerate((1, 2, 2, -2, 1)))
    check(corr(h) == {-4:1, 4:1}, "lags")
    proof = certificate(h)
    check(isinstance(proof, list), "closure")
    print("five terms: generating words (least digit first)", proof)
    check(all(moment(h, n) == 0 for n in range(1, 50, 2)), "direct")
    # Use one of the eight prior order-eleven survivors for a digit reversal control.
    g = {0:1, 1:2, 2:6, 4:6}
    check_word(g, (6, 1), 4)
    reject(lambda: check_word(g, (1, 6), 4), "digit order")
    reject(lambda: check_word(g, (6, 0), 4), "even word")
    reject(lambda: check(corr(h | {2: 3}) == {-4:1, 4:1}, "lags"), "lags")
    reject(lambda: check(corr(h, 49).get(0, 0) == 0, "integer lift"), "integer lift")
    a = 2
    for k in range(1, 9):
        mod = 7**k
        b = a*a*pow(2, -1, mod) % mod
        check(corr(dict(enumerate((1, a, b, -a, 1))), mod) == {-4:1,4:1}, "lift")
        f = a**4+8*a*a+8
        check(f % mod == 0, "equation")
        a += mod*(-(f//mod)*pow(4*a**3+16*a, -1, 7) % 7)
    print("lifts: 7^1 through 7^8, four corruptions rejected")


if __name__ == "__main__":
    main()
