"""Exact finite controls for the binary-order constructions."""

import sys
from fractions import Fraction
from math import isqrt


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(reason, action):
    try:
        action()
    except ValueError as exc:
        require(exc.args == (reason,), "wrong rejection")
        return
    raise ValueError("corruption accepted")


def tickets(n):
    # Natural positions b-1. This fixture is empty beyond horizon 16.
    if n > 16:
        return ()
    return (100 + n, 100 + n, n, 2 ** (n % 9 + 2), 700 - n)


def requests(limit, source):
    # All scheduled slots through limit, computed without querying the order.
    serial = 0
    for n in range(1, limit.bit_length() ** 2 + 1):
        scale = 1 << (1 + isqrt(n - 1))
        for target in source(n):
            serial += 1
            slot = 2 * serial * scale
            if slot > limit:
                return
            yield slot, target


def local(limit, source):
    active = {}
    seen = set()
    for slot, target in requests(limit, source):
        if 2 * target > slot and target not in seen:
            active[slot] = target
        seen.add(target)
    return active


def count(holes, bound):
    return bound - sum(h <= bound for h in holes)


def select(holes, rank, bound):
    require(rank >= 1 and count(holes, bound) >= rank, "select range")
    lo, hi = 1, bound
    while lo < hi:
        mid = (lo + hi) // 2
        if count(holes, mid) < rank:
            lo = mid + 1
        else:
            hi = mid
    return lo


def order(j, source=tickets):
    active = local(4 * j, source)
    if j in active:
        return active[j] + 1
    return select(active.values(), count(active, j), 2 * j) + 1


def inverse(b, source=tickets):
    t = b - 1
    active = local(2 * t, source)
    reverse = {v: k for k, v in active.items()}
    if t in reverse:
        return reverse[t]
    return select(active, count(reverse, t), 2 * t)


def check_deadline(position, slot):
    require(position <= slot, "deadline")


def check_prefix(values, size):
    require(sorted(values) == list(range(2, size + 2)), "bijection")


def check_inverse(got, wanted):
    require(got == wanted, "inverse")


def describe(j):
    return "101" + bin(j)[3:]


def decode(program):
    require(program.startswith("101") and set(program) <= {"0", "1"}, "header")
    return order(int("1" + program[3:], 2))


def check_orders():
    # Independent full construction by removing both finite sets and zipping.
    size = 2560
    pairs = []
    for n in range(1, 17):
        root = next(k for k in range(1, n + 1) if k * k >= n)
        for t in tickets(n):
            pairs.append(((len(pairs) + 1) * (2 ** (root + 1)), t))
    require(pairs[-1][0] == size, "fixture size")
    slots = {}
    for s, t in pairs:
        if s < 2 * t and t not in slots.values():
            slots[s] = t
    domain = range(1, size + 1)
    free = iter(t for t in domain if t not in slots.values())
    reference = [1 + (slots[j] if j in slots else next(free)) for j in domain]
    actual = [order(j) for j in domain]
    check_prefix(actual, size)
    require(reference == actual, "complement ordering")
    positions = {b: j for j, b in enumerate(actual, 1)}
    for j, b in enumerate(actual, 1):
        check_inverse(inverse(b), j)
        require(j <= 2 * (b - 1), "linear inverse")
        code = describe(j)
        require(len(code) == 2 + j.bit_length() and decode(code) == b, "code")
    for s, t in pairs:
        check_deadline(positions[t + 1], s)
    require(describe(1) == "101" and describe(8) == "101000", "plain payload")
    # A finite success at N=16 and rank 2^(N/8), allowing for time zero.
    def hit(program):
        b = decode(program)
        inside = sum(16 * pow(b, i, 102) < 102 for i in range(16))
        require(Fraction(inside - 1, 16) > Fraction(1, 2), "star witness")

    hit(describe(4))
    reject("star witness", lambda: hit(describe(1)))
    reject("header", lambda: decode("001000"))
    reject("bijection", lambda: check_prefix(actual[1:] + actual[1:2], size))
    reject("inverse", lambda: check_inverse(inverse(actual[0]) + 1, 1))
    reject("deadline", lambda: check_deadline(positions[102], 3))
    # The first slot is 4. Only the target 3 qualifies in the second case.
    for t in (2, 3):
        def one(n):
            return (t,) if n == 1 else ()

        require((4 in local(4, one)) == (t == 3), "half-slot boundary")
        check_deadline(inverse(t + 1, one), 4)

    def distant(n):
        return (1 << 256,) if n == 81 else ()

    require(order(1024, distant) == (1 << 256) + 1, "large output")
    check_inverse(inverse((1 << 256) + 1, distant), 1024)
    return (f"lists tickets={len(pairs)} active={len(slots)} permutation={size} "
            f"codes={size} large-output-bits=257")


def target(z):
    return 6 * z + 4 + z % 2


def recognized(t, color):
    return (t % 2 == color and t >= 10 and (t - 4 - color) % 6 == 0
            and ((t - 4 - color) // 6) % 10 in
            ({1, 3, 7, 9} if color else {2, 4, 6, 8}))


def ladder(a, k, d):
    return 4 * ((2 * a - 1) << (k - 1)) + 2 + d


def perm(i, color, backwards=False):
    d = 1 - color

    def donor(a):
        z = a // 4
        return a % 4 == d and z > 0 and z % 5 != 0 and target(z) % 2 == color

    if donor(i):
        return ladder(i, 1, d) if backwards else target(i // 4)
    if recognized(i, color):
        if backwards:
            return 4 * ((i - 4 - color) // 6) + d
        return ladder(i, 1, d)
    if i % 4 == 2 + d and i // 4:
        u = i // 4
        k = (u & -u).bit_length()
        a = ((u >> (k - 1)) + 1) // 2
        if donor(a) or recognized(a, color):
            if donor(a) != backwards:
                return a if k == 1 else ladder(a, k - 1, d)
            return ladder(a, k + 1, d)
    return i


def check_ladders():
    checked = 0
    for c in (0, 1):
        d = 1 - c
        for i in range(1, 4097):
            check_inverse(perm(perm(i, c), c, True), i)
            check_inverse(perm(perm(i, c, True), c), i)
            if i % 5 and target(i) % 2 == c:
                s = 4 * i + d
                t = target(i)
                require(perm(s, c) == t and perm(t, c) == ladder(t, 1, d),
                        "donor edge")
                for k in (1, 7, 100):
                    check_inverse(perm(ladder(s, k + 1, d), c), ladder(s, k, d))
                    check_inverse(perm(ladder(t, k, d), c), ladder(t, k + 1, d))
                checked += 1
    reject("inverse", lambda: check_inverse(perm(11, 1, True), 5))
    return f"ladders colors=2 two-sided=8192 active-edges={checked}"


def extreme(points):
    n = len(points)
    ranks = list(enumerate(sorted(points), 1))
    return (max(Fraction(i, n) - y for i, y in ranks)
            + max(y - Fraction(i - 1, n) for i, y in ranks))


def certify(error):
    require(error <= Fraction(1, 32), "sample error")


def check_precision():
    n = 16
    b = 1 << 32
    power = b ** (n - 1)
    old = 2 * n + 5
    p = 2 * n * (n - 1) + 5
    delta = Fraction(1, 2 * power)
    require(delta <= Fraction(1, 1 << old) and power * delta == Fraction(1, 2),
            "half turn")
    reject("sample error", lambda: certify(power * delta))
    reject("sample error", lambda: certify(Fraction(power, 1 << (p - 1))))
    for i in range(n):
        certify(Fraction(b ** i, 1 << p))
    require(32 * power == 1 << p, "sharp precision")
    source = Fraction(1, 7)
    left = [(source * b ** i) % 1 for i in range(n)]
    right = [((source + Fraction(1, 1 << p)) * b ** i) % 1 for i in range(n)]
    require(abs(extreme(left) - extreme(right)) <= Fraction(1, 16), "stability")
    equal = extreme([Fraction(k, 8) for k in (0, 0, 0, 2, 3, 4, 5, 6)])
    require(equal == Fraction(3, 8) and not equal > Fraction(3, 8), "strict")
    return f"precision N={n} b={b} rejected={old} error=1/2 certified={p} bound=1/32"


def check_separation():
    # Tiny rational distances emulate the forbidden q*x near an integer.
    for q in range(2, 34):
        m = 8 * q.bit_length()
        for sign in (-1, 1):
            scale = 1 << (8 * q.bit_length() ** 2 + 4)
            x = Fraction(scale + sign, q * scale)
            samples = [(q ** i * x) % 1 for i in range(m)]
            require(all(min(y, 1 - y) <= Fraction(1, 16) for y in samples[1:]),
                    "propagation")
            require(extreme(samples) > Fraction(1, 2), "near integer")
    return "separation q=2..33 signs=2 extreme>1/2"


def check_unary():
    covered = 0
    for length in (16, 17, 31):
        for m in range(6, 13):
            start = 1 << (m - 1)
            stages = range(start, start + length)
            horizons = {length * h.bit_length() + h % length for h in stages}
            require(horizons == set(range(length * m, length * (m + 1))),
                    "residue coverage")
            require(2 * max(stages) <= 1 << (m + 1), "unary deadline")
            covered += len(horizons)
    return f"unary L=16,17,31 m=6..12 horizons={covered}"


if __name__ == "__main__":
    lines = [check_orders(), check_ladders(), check_precision(), check_separation(), check_unary(),
             "rejected wrong-rank header duplicate inverse deadline ladder-inverse half-turn one-bit-loss"]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
