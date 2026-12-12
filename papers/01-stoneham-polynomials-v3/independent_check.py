"""Replay the Paper I v3 additions. Run with Python 3.10+; no project imports."""
from fractions import Fraction
from functools import cache
from math import comb, isqrt


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def two_order(n):
    """Use on nonzero integers only."""
    if n == 0:
        raise ValueError("zero has infinite order")
    return (n & -n).bit_length() - 1


def prime_check(p):
    require(p > 2 and all(p % k for k in range(2, isqrt(p) + 1)), p)


def mass_system(degree, modulus):
    # Row indexed by a, then by the number of coordinates with zero deficit.
    weight = [[comb(a, i) << (a - i) for i in range(a + 1)]
              for a in range(degree + 1)]

    @cache
    def endpoint(a, n):
        if n >= a:
            return (-1) ** a
        if n == 0:
            return 0
        return sum(weight[a][i] * endpoint(a - i, 2 * (n - i))
                   for i in range(n + 1)) % modulus

    return weight, endpoint


@cache
def lower_order(a, n):
    s = (a // (n + 1)).bit_length() - 1
    return max(a - n, (s + 2) * a - ((n + 1) << (s + 1)))


def partition(degree, precision):
    modulus = 1 << precision
    mask = modulus - 1
    weight, endpoint = mass_system(degree, modulus)
    # Children are generated together. Their absorbed constants may differ.
    pending = [(Fraction(1), Fraction(1), 0, {(degree, 1): 1})]
    next_left = Fraction(1)
    leaves = 0
    smallest = precision
    largest = -1
    first_max = None
    while pending:
        left, width, constant, row = pending.pop()
        at_left = (constant + sum(w * endpoint(*state) for state, w in row.items())) & mask
        order = two_order(at_left) if at_left else precision
        variation = min((two_order(w) + lower_order(*state) for state, w in row.items()),
                        default=precision)
        if order < min(precision, variation):
            require(left == next_left, ("gap or overlap", left, next_left))
            next_left = left + width
            leaves += 1
            smallest = min(smallest, order)
            if order > largest:
                largest, first_max = order, left
            continue
        require(variation < precision, ("unresolved cylinder", degree, left, width))
        halves = [{}, {}]
        offsets = [constant, constant]
        for (a, n), w in row.items():
            for i in range(n + 1):
                e = a - i
                base_cut = 2 * (n - i)
                coefficient = (w * weight[a][i]) & mask
                if not coefficient:
                    continue
                for bit in (0, 1):
                    cut = base_cut + bit
                    if cut >= e:
                        offsets[bit] += coefficient * (-1 if e % 2 else 1)
                    else:
                        state = e, cut
                        target = halves[bit]
                        target[state] = (target.get(state, 0) + coefficient) & mask
        width *= Fraction(1, 2)
        for bit in (1, 0):
            reduced = {s: w for s, w in halves[bit].items()
                       if w and two_order(w) + lower_order(*s) < precision}
            pending.append((left + bit * width, width, offsets[bit] & mask, reduced))
    require(next_left == 2, ("coverage", next_left))
    return leaves, smallest, largest, first_max


def orbit(degree, p):
    prime_check(p)
    weight, endpoint = mass_system(degree, p)
    states = [(a, n) for a in range(1, degree + 1) for n in range(a)]
    # A final coordinate holds the constant contribution.
    constant = len(states)
    outputs = [endpoint(*s) for s in states] + [1]
    moves = [[], []]
    for bit in (0, 1):
        for a, n in states:
            terms = []
            for i in range(n + 1):
                e, cut = a - i, 2 * (n - i) + bit
                if cut >= e:
                    terms.append((constant, (-1) ** e * weight[a][i]))
                else:
                    terms.append((states.index((e, cut)), weight[a][i]))
            moves[bit].append(terms)
    start = tuple(int(s == (degree, 1)) for s in states) + (0,)
    seen, stack = {start}, [start]
    while stack:
        current = stack.pop()
        require(sum(v * w for v, w in zip(current, outputs)) % p, (degree, p, current))
        for move in moves:
            child = [0] * constant + [current[-1]]
            for coefficient, terms in zip(current, move):
                if coefficient:
                    for dest, factor in terms:
                        child[dest] += coefficient * factor
            key = tuple(x % p for x in child)
            if key not in seen:
                seen.add(key)
                stack.append(key)
    return len(seen)


def cubic(p):
    prime_check(p)
    group = set()
    b = 1
    while b not in group:
        group.add(b)
        b = 2 * b % p
    require(b == 1 and 32 % p, p)
    choices = group | {0}
    require(all((-8 + 48 * (1 - c)) % p for c in choices), p)
    require(all((32 - 24*b + 48*b*b*(1-c)) % p for b in group for c in choices), p)
    return len(group), (len(group) + 1) * len(choices)


def main():
    for d, precision, lo, hi, witness in [
        (129, 917, 783, 916, Fraction(524289, 524288)),
        (130, 921, 791, 920, Fraction(259, 256)),
        (256, 2050, 1801, 2049, Fraction(2129, 2048)),
    ]:
        count, minimum, maximum, left = partition(d, precision)
        require((minimum, maximum, left) == (lo, hi, witness), (d, count, minimum, maximum, left))
        if d == 256:
            require(count == 582, count)
        print(f"degree {d}: {count} cells, losses {minimum}..{maximum}, first maximum {left}",
              flush=True)
    for e, p, expected in [(3, 2731, 1270), (4, 43691, 67643), (4, 262657, 42454),
                           (4, 178481, 27100), (4, 616318177, 109562), (4, 164511353, 147977)]:
        count = orbit(e, p)
        require(count == expected, (e, p, count))
        print(f"seed ({e},{p}): {count} reachable rows, all nonzero", flush=True)
    for p, expected in [(1103, 29), (2089, 29), (178481, 23)]:
        order, tests = cubic(p)
        require(order == expected, (p, order))
        print(f"cubic seed {p}: subgroup order {order}, {tests} nonzero tests", flush=True)


if __name__ == "__main__":
    main()
