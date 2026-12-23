"""Paired decimal orders. Run without arguments for the finite certificate."""

from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import count, islice, product
from math import isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("failed construction check")


def pools():
    """Sieve one aligned interval at a time, split also at changes of length."""
    for k in count(1):
        for lo in range(10 ** (k - 1), 10**k, 10**6):
            hi = min(lo + 10**6, 10**k)
            flags = bytearray([1]) * (hi - lo)
            if lo == 1:
                flags[0] = 0
            for d in range(2, isqrt(hi - 1) + 1):
                start = max(d * d, lo + (-lo) % d)
                if start < hi:
                    flags[start - lo :: d] = bytes(1 + (hi - 1 - start) // d)
            block = tuple(lo + i for i, flag in enumerate(flags) if flag)
            if block:
                yield k, block


def evaluate(coeff, x):
    value = 0
    for c in reversed(coeff):
        value = value * x + c
    return value


def isolated(coeff, a, b):
    # A Lipschitz bound on the derivative certifies strict monotonicity.
    radius = max(abs(a), abs(b))
    second = sum(i * (i - 1) * abs(c) * radius ** (i - 2)
                 for i, c in enumerate(coeff) if i >= 2)
    derivative = tuple(i * c for i, c in enumerate(coeff) if i)
    return (a < b and evaluate(coeff, a) * evaluate(coeff, b) < 0
            and abs(evaluate(derivative, a)) > (b - a) * second)


def targets():
    # First two examples exercise close separation and a rational midpoint.
    yield (-2868329, 0, 10000000), F(1, 2), F(3, 5)
    yield (0, 1), F(-1), F(1)
    for h in count(1):
        values = range(-h, h + 1)
        for degree in range(1, h + 1):
            for coeff in product(values, repeat=degree + 1):
                if coeff[-1]:
                    for u, v in product(range(-h * h, h * h + 1), repeat=2):
                        a, b = F(u, h), F(v, h)
                        if isolated(coeff, a, b):
                            yield coeff, a, b


def bisect(coeff, a, b):
    mid = (a + b) / 2
    value = evaluate(coeff, mid)
    if value == 0:
        return mid, mid
    return (a, mid) if evaluate(coeff, a) * value < 0 else (mid, b)


def width(s):
    return F(2, 10**s)


def gain(s, k, p, q):
    return F((10**k - 1) * (q - p), 10 ** (s + 1) * p * q)


def reversed_pair(block):
    return (block[1], block[0]) + block[2:]


def buffer_pools(source, end, gap):
    extra = []
    while 4 * width(end) >= gap:
        length, tail = next(source)
        extra.append((length, (tail, tail)))
        end += length * len(tail)
    return extra


def avoid(history, k, block, continuation, target):
    """Try coarse enclosures first, taking one more slot per bisection."""
    coeff, a, b = target
    require(isolated(coeff, a, b))
    heads = [F(0), F(0)]
    s = 0
    steps = 0
    options = block, reversed_pair(block)
    for length, pair in history + [(k, options)] + continuation:
        for p, q in zip(*pair, strict=True):
            factor = F(10 ** (length - 1), 10**s)
            heads[0] += factor / p
            heads[1] += factor / q
            s += length
            for swap, head in enumerate(heads):
                if b < head or head + width(s) < a:
                    return bool(swap), steps
            a, b = bisect(coeff, a, b)
            steps += 1
    # Endpoint contact is inconclusive. At full depth the two boxes are disjoint.
    while True:
        for swap, head in enumerate(heads):
            if b < head or head + width(s) < a:
                return bool(swap), steps
        a, b = bisect(coeff, a, b)
        steps += 1


def difference_bound(i, partial):
    return F(1, max(2**i, partial.denominator**i))


@dataclass(frozen=True)
class Step:
    kind: str
    first: int  # first slot, one-based
    offset: int  # digits before this pool
    k: int
    x: tuple
    y: tuple
    partial: F  # difference through the pool
    refinements: int = 0


def orders(prefix, epsilon, lower=lambda r: 0, budget=lambda n: n + 1):
    """Yield completed pools. See Construction.md for the input promises."""
    if prefix < 0 or epsilon <= 0:
        raise ValueError("need a nonnegative prefix and positive tolerance")
    source = pools()
    histories = ([], [])
    first, s, changed = 1, 0, 0
    partial = F(0)
    guard = epsilon

    def freeze(kind, k, x, y, refinements=0):
        nonlocal first, s
        step = Step(kind, first, s, k, x, y, partial, refinements)
        for history, side in zip(histories, (x, y), strict=True):
            history.append((k, (side, side)))
        first += len(x)
        s += len(x) * k
        return step

    for i, target in enumerate(targets(), 1):
        for kind in ("D", "X", "Y", "F"):
            threshold = max(prefix, lower(changed + 2))
            for k, block in source:
                if (len(block) >= 2 and first > threshold
                        and budget(first) >= changed + 2
                        and (kind != "D" or width(s) < guard)):
                    break
                yield freeze("skip", k, block, block)
            else:
                raise ArithmeticError("no further pools")

            x = y = block
            steps = 0
            extra = []
            if kind == "D":
                y = reversed_pair(block)
                partial += gain(s, k, *block[:2])
                guard = difference_bound(i, partial)
            elif kind == "F":
                x = y = reversed_pair(block)
            else:
                end = s + k * len(block)
                gap = gain(s, k, *block[:2])
                extra = buffer_pools(source, end, gap)
                history = histories[0] if kind == "X" else histories[1]
                swap, steps = avoid(history, k, block, extra, target)
                if swap:
                    x = y = reversed_pair(block)
            if x != block or y != block:
                changed += 2
            yield freeze(kind, k, x, y, steps)
            for length, pair in extra:
                yield freeze("tail", length, *pair)


def slots(*args, **kwargs):
    """Iterate the actual (X prime, Y prime) at each slot."""
    for step in orders(*args, **kwargs):
        yield from zip(step.x, step.y, strict=True)


def reference_primes(stop):
    # Independent full sieve. Cross off multiples of primes, starting at 2p.
    live = bytearray([1]) * stop
    for p in range(2, stop):
        if live[p]:
            yield p
            if 2 * p < stop:
                live[2 * p :: p] = bytes((stop - 1) // p - 1)


def direct_head(primes):
    s, total = 0, F(0)
    for p in primes:
        k = len(str(p))  # small finite control only
        total += F(10 ** (k - 1), p * 10**s)
        s += k
    return total


def certificate():
    coeff, a, b = next(targets())
    require(isolated(coeff, a, b))
    require(bisect((0, 1), F(-1), F(1)) == (0, 0))
    require(not isolated((0, 1), F(0), F(1)))
    require(not isolated((0, -1, 0, 1), F(-2), F(2)))
    require(all(isolated(*t) for t in islice(targets(), 20)))
    # Synthetic short pool: stopping after two slots would violate the guard.
    gap = gain(0, 1, 5, 7)
    extra = buffer_pools(iter([(2, (11,))]), 2, gap)
    require(len(extra) == 1 and 4 * width(4) < gap <= 4 * width(2))
    require(avoid([], 1, (5, 7), extra, ((-1, 5), F(0), F(1)))[0])
    require(difference_bound(5, F(1, 2) + F(1, 2)) == F(1, 32))
    require((F(1, 6) + F(1, 3)).denominator == 2)
    require(width(10) < difference_bound(3, F(1, 1000)) < width(9))
    print("synthetic: isolation, endpoint, extra pool, cancellation, Q=1 OK")

    baseline = list(reference_primes(4_000_000))
    steps = list(islice(orders(0, F(3)), 9))
    require("".join(t.kind for t in steps) == "DXYFDXYFD")
    j = s = i = 0
    delta = F(0)
    print("kind first offset size X-pair Y-pair bisections")
    for t in steps:
        end = j + len(t.x)
        block = tuple(baseline[j:end])
        p, q = block[:2]
        require((t.first, t.offset) == (j + 1, s))
        require(all(len(str(r)) == t.k and r // 10**6 == p // 10**6 for r in block))
        upper = min(10**t.k, (p // 10**6 + 1) * 10**6)
        require(end == len(baseline) and upper == 4_000_000 or
                end < len(baseline) and baseline[end] >= upper)
        for side in (t.x, t.y):
            require(side[2:] == block[2:] and sorted(side[:2]) == [p, q])
        print(t.kind, t.first, s, len(block), t.x[:2], t.y[:2], t.refinements)
        if t.kind == "D":
            require(t.x == block and t.y[:2] == (q, p))
            scale = 10**s
            if i:
                require(2 * max(2**i, delta.denominator**i) < scale)
            i += 1
            delta += (direct_head((p, q)) - direct_head((q, p))) / scale
            den = delta.denominator
            digest = sha256(den.to_bytes((den.bit_length() + 7) // 8, "big"))
            print("Q", i, "bits", den.bit_length(), "sha256", digest.hexdigest())
        else:
            require(t.x == t.y)
            require((t.x != block) == (t.kind == "F" or j == 4))
        require(delta == t.partial)
        j, s = end, s + len(block) * t.k
    require(j == len(baseline) and steps[0].partial == F(3, 20))

    # Compare the first target to the two full boxes by exact endpoint signs.
    natural = direct_head(baseline[:25])
    swapped = direct_head(steps[0].x + steps[1].x)
    require(a < swapped < swapped + width(46) < natural < b)
    require(evaluate(coeff, swapped + width(46)) < 0 < evaluate(coeff, natural))
    require(evaluate(coeff, direct_head(steps[0].y) + width(4)) < 0)
    print("first target strictly between X boxes, above both Y boxes")

    sparse = list(islice(orders(5, F(1, 10000), lambda r: 2 * r, lambda n: n // 10), 6))
    require([t.kind for t in sparse] == ["skip", "skip", "D", "X", "Y", "F"])
    changed = []
    for t in sparse:
        for n, (x, y) in enumerate(zip(t.x, t.y, strict=True), t.first):
            if x != baseline[n - 1] or y != baseline[n - 1]:
                changed.append(n)
                require(n > 2 * len(changed))
            require(len(changed) <= n // 10)
    require(changed == [26, 27, 9593, 9594] and width(sparse[2].offset) < F(1, 10000))
    print("sparse prefix=5 tolerance=1/10000 through", n, "changed", changed)
    # Separate binding constraints. Equality in the strict lower bound fails.
    for args in [(5, F(3)), (0, F(1, 10000)), (0, F(3), lambda r: r + 3),
                 (0, F(3), lambda r: 0, lambda n: n // 10)]:
        require(next(t.first for t in orders(*args) if t.kind == "D") == 26)
    print("independent prefix, tolerance, lower bound and budget checks OK")


if __name__ == "__main__":
    certificate()
