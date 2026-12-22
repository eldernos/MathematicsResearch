"""Seed and Early. Exact reference semantics, including the infeasibly large continuation."""
from fractions import Fraction as F
from itertools import chain, permutations, product
from math import factorial, prod
from sys import argv


def weight(m):
    return F(2, m * 3**m)


def schedule(r, early):
    k = 3
    while (k + 1)**3 <= r:
        k += 1
    w = 3 if early and r == 2 else k // 3
    return 3**r, k, w


def decode(bits, d):
    """An invalid string denotes zero. None is reserved for the projection."""
    it = iter(bits)

    def natural():
        value = 0
        while next(it) == '1':
            value += 1
        return value

    def polynomial():
        terms = []
        for _ in range(natural()):
            code = natural()
            exponents = [natural() for _ in range(d + 1)]
            terms.append(((code // 2 if code % 2 == 0 else -(code + 1) // 2), exponents))
        return terms

    try:
        p, q, j = polynomial(), polynomial(), natural()
        if next(it, None) is None:
            return p, q, j
    except StopIteration:
        pass
    return [], [], 0


def tests(r, early, k, w):
    if early and r == 2:
        yield 3, 1, ((0,), (1,), (2,)), None
        return
    width = max(w, 3) if early else w
    for b in range(2, r + 1):
        for h in range(-r, r + 1):
            if h == 0:
                continue
            for d in range(1, k + 1):
                for columns in product(product(range(-k, k + 1), repeat=d), repeat=width):
                    yield b, h, columns, None
                    for index in range(1, r):
                        yield b, h, columns, decode(bin(index)[3:], d)


def evaluator(template, r, N, k, D):
    if template is None:
        return lambda x: x[0]
    p, q, j = template
    a = F(1, 2**j)

    def bound(poly, derivative):
        return sum(abs(c) * k**sum(e) * (sum(e) if derivative else 1)
                   for c, e in poly)

    G = 7 * bound(p, True) / a + 17 * bound(p, False) * bound(q, True) / a**2
    threshold = D * r * 3**(3*N) * (1 + G)
    t = 3*N
    while 3**t < threshold:
        t += 1
    z = sum(weight(m) for m in range(1, t + 1, 2))

    def value(x):
        def evaluate(poly):
            return sum((c * prod(v**i for v, i in zip([z] + x, e))
                        for c, e in poly), F(0))

        y = evaluate(q)
        if abs(y) >= a:
            return evaluate(p) / y
        v = y / a
        return evaluate(p) * (3*v - 3*v**3 + v**5) / a

    return value


def rounding(r):
    """Return denominator and phase routine in integer grid units."""
    D = 1 << (4096*r - 1).bit_length()
    pi = F(0)
    j = 0
    while True:
        e = 2*j + 1
        x, y = F(16, e*5**e), F(4, e*239**e)
        if x + y <= F(1, 2*D):
            break
        pi += (-1)**j * (x - y)
        j += 1
    degree = 7
    while D*7**(degree + 1) > factorial(degree + 1):
        degree += 1

    def phase(turn):
        angle = (2*pi*(turn % 1)*D).__floor__()
        # Horner evaluation of the two components with a common denominator.
        re, im, den = 1, 0, 1
        for i in range(degree, 0, -1):
            den *= i*D
            re, im = den - im*angle, re*angle
        return re*D // den, im*D // den

    return D, phase


def windows(N, k, w, r, b):
    E = 3*N - 2*(N % w)

    def exposed(cut):
        return 1 + (cut - N) // (2*w)

    for n in range(6*N):
        power = b**n
        if power < 3**N:
            continue
        if power >= 3**(3*N):
            break
        lo, hi = 0, 3*N
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if 3**(r + 2*mid) <= power:
                lo = mid
            else:
                hi = mid
        lower, upper = 2*lo - 2*k, 2*lo + k
        if lower >= N and upper < E:
            yield power, upper, exposed(lower), exposed(upper)


def scores(r, early, past, node, visits=None):
    """Score the children of a frozen node. All scores scaled by D squared."""
    N, k, w = schedule(r, early)
    D, phase = rounding(r)
    for child in permutations(range(w)):
        trial = node + [child]
        score = F(0)
        for b, h, columns, template in tests(r, early, k, w):
            value = evaluator(template, r, N, k, D)
            cuts = list(windows(N, k, w, r, b))
            grid = {i*len(cuts) // (32*r) for i in range(32*r + 1)}
            real = imag = F(0)
            for index, (power, upper, s, t) in enumerate(cuts, 1):
                def mean(fixed):
                    x = y = 0
                    for suffix in product(permutations(range(w)), repeat=t-fixed):
                        labels = chain(past, chain.from_iterable(trial[:fixed]),
                                       chain.from_iterable(suffix))
                        point = [F(0)] * len(columns[0])
                        for m in range(1, upper + 1, 2):
                            v = columns[next(labels)]
                            cost = weight(m)
                            for a, c in enumerate(v):
                                point[a] += c * cost
                        dx, dy = phase(h * power * value(point))
                        x += dx
                        y += dy
                        if visits is not None:
                            visits['phase'] += 1
                    count = factorial(w)**(t-fixed)
                    return F(x, count), F(y, count)

                if len(trial) > s:
                    x, y = mean(min(len(trial), t))
                    u, v = mean(s)
                    real += x - u
                    imag += y - v
                if index in grid:
                    score += real**2 + imag**2
        yield score, child


def stream(name, trace=None, visits=None):
    if name not in ('Seed', 'Early'):
        raise ValueError(name)
    early = name == 'Early'
    past = [0]
    yield 0
    r = 1
    while True:
        N, k, w = schedule(r, early)
        if w == 1:
            for m in range(N, 3*N, 2):
                past.append(0)
                yield (m-1)//2 if not early and m in (3, 5) else 0
        else:
            node = []
            for _ in range(N // w):
                choices = scores(r, early, past, node, visits)
                if trace is not None:
                    choices = list(choices)
                    trace.append(choices)
                _, winner = min(choices)
                node.append(winner)
                yield from winner
            past.extend(chain.from_iterable(node))
            past.extend(range(N % w))
            yield from range(N % w)
        r += 1


def prefix(name, m, **kwargs):
    if m < 1 or m % 2 == 0:
        raise ValueError("last slot must be positive and odd")
    labels = stream(name, **kwargs)
    return [next(labels) for _ in range((m+1)//2)]


if __name__ == '__main__':
    print(*prefix(argv[1], int(argv[2])))
