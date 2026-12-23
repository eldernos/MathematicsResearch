"""Exact finite controls for the transition notes."""

from collections import Counter, deque
from math import isqrt


def require(condition, label):
    if not condition:
        raise ValueError(label)


def rejects(check, label):
    try:
        check()
    except ValueError as error:
        require(str(error) == label, f"unexpected rejection: {error}")
    else:
        raise RuntimeError(f"accepted invalid control: {label}")


def quadratic(n, m):
    return n + n * n // (m * m)


def quadratic_inverse(cutoff, m):
    lower, upper = 0, cutoff + 1
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if quadratic(middle, m) <= cutoff:
            lower = middle
        else:
            upper = middle
    return lower


def exponential_inverse(cutoff, m):
    remainder = cutoff - m
    if remainder < 0:
        return cutoff
    if remainder == 0:
        return m - 1
    highest = remainder.bit_length() - 1
    residue = remainder - highest
    fits = residue > 0 and residue.bit_length() > highest
    return m + highest - int(not fits)


def word_counts(digits, k):
    return Counter(digits[i:i + k] for i in range(len(digits) - k + 1))


def cyclic_counts(cycle, k):
    extended = (cycle * (1 + (len(cycle) + k - 2) // len(cycle)))
    return word_counts(extended[:len(cycle) + k - 1], k)


def de_bruijn(base, order):
    vertices = base ** (order - 1)
    next_digit = [0] * vertices
    stack = [(0, None)]
    reversed_edges = []
    while stack:
        vertex, incoming = stack[-1]
        digit = next_digit[vertex]
        if digit == base:
            stack.pop()
            if incoming is not None:
                reversed_edges.append(incoming)
        else:
            next_digit[vertex] += 1
            stack.append(((base * vertex + digit) % vertices, digit))
    return tuple(reversed(reversed_edges))


def check_uniform(cycle, base, order):
    counts = cyclic_counts(cycle, order)
    require(len(counts) == base ** order, "missing cyclic word")
    require(set(counts.values()) == {len(cycle) // base ** order},
            "unequal cyclic counts")


def inserted_examples():
    for m in (1, 2, 7, 39):
        quadratic_positions = [quadratic(n, m) for n in range(1, 501)]
        exponential_positions = [
            n + (0 if n < m else 1 << (n - m)) for n in range(1, 501)
        ]
        for positions, inverse in (
            (quadratic_positions, quadratic_inverse),
            (exponential_positions, exponential_inverse),
        ):
            require(all(a < b for a, b in zip(positions, positions[1:])),
                    "non-increasing positions")
            rank = 0
            for cutoff in range(501):
                if cutoff and positions[rank] == cutoff:
                    rank += 1
                require(inverse(cutoff, m) == rank, "incorrect inverse")
            require(positions[:m - 1] == list(range(1, m)), "lost prefix")
            require(m not in positions, "missing first hole")
            source = (1,) * (m - 1) + (0, 1)
            occupied = dict(zip(positions, source))
            require(occupied.get(m, 0) == source[m - 1], "zero digit moved")
            require(occupied.get(m + 1, 0) != source[m], "shift control")
    m = 10**12
    require(quadratic_inverse(m, m) == m - 1, "trillion prefix")
    require(quadratic_inverse(2 * m * m, m) == m * m, "half holes")
    require(exponential_inverse(m + 2**4096, m) == m + 4095,
            "exponential power boundary")
    require(exponential_inverse(m + 2**4096 + 4096, m) == m + 4096,
            "exponential exact boundary")
    print("insertion: exhaustive ranks through 500 at four delays")
    print("large thresholds: M=10^12; quadratic half holes; exponential 4096")


def cycle_and_stage_examples():
    for base in (2, 3, 10):
        for order in (1, 2, 3, 4):
            cycle = de_bruijn(base, order)
            for k in range(1, order + 1):
                check_uniform(cycle, base, k)
            if base == 2:
                rejects(lambda: check_uniform(cycle, base, order + 1),
                        "missing cyclic word")
            counts = cyclic_counts(cycle, order + 1)
            require(len(counts) == base**order and set(counts.values()) == {1},
                    "incorrect longer-word support")
            doubled = cycle * 2
            for start in range(len(cycle)):
                for length in (1, len(cycle) // 2, len(cycle)):
                    ones = doubled[start:start + length].count(1)
                    require(abs(base * ones - length) <= base * len(cycle),
                            "fair fragment error")
    for numerator in range(17):
        denominator = 16
        digits = [
            t * numerator // denominator - (t - 1) * numerator // denominator
            for t in range(1, 65)
        ]
        for start in range(32):
            for length in range(1, 33):
                count = sum(digits[start:start + length])
                require(abs(denominator * count - length * numerator)
                        < denominator, "biased fragment error")
    require(word_counts((0, 1, 0, 1), 2) == {(0, 1): 2, (1, 0): 1},
            "inside-string starts")
    require(cyclic_counts((0, 1), 2).get((0, 0), 0) == 0, "forbidden pair")
    tiny = (1,) * 101 + (0,) * 99
    require(tiny.count(1) == 101 and len(tiny) == 200, "tiny bias")
    print("cycles: bases 2, 3, 10 at orders 1 through 4; order k+1 fails")
    print("fragments: fair-cycle and denominator-16 mechanical controls")


def first_witness(left, right, alphabet, first_word):
    queue = deque([(0, 0, ())])
    seen = set()
    while queue:
        a, b, word = queue.popleft()
        key = (a, b, bool(word))
        if key in seen:
            continue
        seen.add(key)
        if word and (left[1][a] != right[1][b]):
            return word
        for symbol in alphabet if word else first_word:
            queue.append((left[0][a][symbol], right[0][b][symbol],
                          word + (symbol,)))
    return None


def machine_examples():
    for size in range(2, 17):
        zero = (((0, 0),), (0,))
        cycle = (tuple(((i + 1) % size,) * 2 for i in range(size)),
                 (1,) + (0,) * (size - 1))
        chain = (((0, 1),) + tuple((min(i + 1, size - 1),) * 2
                                    for i in range(1, size)),
                 (0,) * (size - 1) + (1,))
        require(first_witness(cycle, zero, (0, 1), (1,))
                == (1,) + (0,) * (size - 1), "canonical witness")
        require(first_witness(chain, zero, (0, 1), (1,))
                == (1,) + (0,) * (size - 2), "padded witness")
    print("automata: sharp witness lengths for 2 through 16 states")


def certify_sqrt2(prefix, places):
    scale = 10**places
    floor_root = scale + prefix
    require(floor_root**2 < 2 * scale**2 < (floor_root + 1)**2,
            "incorrect sqrt(2) prefix")


def sqrt2_by_digits(places):
    root, scale_squared = 1, 1
    for _ in range(places):
        scale_squared *= 100
        root = max(10 * root + digit for digit in range(10)
                   if (10 * root + digit)**2 <= 2 * scale_squared)
    return root


def digits_as_integer(digits, base):
    output = 0
    for digit in digits:
        output = base * output + digit
    return output


def splice_examples():
    places, prefix = 12, 414213562373
    scale = 10**places
    certify_sqrt2(prefix, places)
    require(sqrt2_by_digits(places) == scale + prefix, "decimal reconstruction")
    require(isqrt(2 * scale * scale) == scale + prefix, "integer square root")
    for offset in (-1, 1):
        rejects(lambda: certify_sqrt2(prefix + offset, places),
                "incorrect sqrt(2) prefix")

    prefix_digits = tuple(map(int, str(prefix)))
    # Both finite tails begin exactly as the two infinite constructions do.
    cycle = de_bruijn(10, 1)
    tail_digits = (cycle * 6, tuple(
        int(isqrt(n)**2 == n) for n in range(1, 61)
    ))
    tail_scale = 10**60
    for tail in tail_digits:
        numerator = prefix * tail_scale + digits_as_integer(tail, 10)
        require(divmod(numerator, tail_scale)
                == (prefix, digits_as_integer(tail, 10)), "splice quotient")
        spliced = prefix_digits + tail
        for order in range(1, 5):
            full = word_counts(spliced, order)
            suffix = word_counts(tail, order)
            entry = word_counts(spliced[:places + order - 1], order)
            require(full == entry + suffix, "overlapping splice count")
            require(sum(entry.values()) == places, "splice starts")
    require(tail_digits[0].count(0) == 6 and tail_digits[1].count(0) == 53,
            "tail observations")
    print("sqrt2: 12 decimal digits 414213562373; adjacent prefixes rejected")
    print("splice: 60 tail digits with zero counts 6 and 53; word orders 1 to 4")


if __name__ == "__main__":
    for m in range(1, 24):
        def position(n):
            return n + (0 if n < m else 2**(n-m))
        for gap in range(2, 131):
            earliest = next(n for n in range(1, m+10)
                            if position(n+1) - position(n) >= gap)
            predicted = max(1, m-1) if gap == 2 else m+(gap-2).bit_length()
            require(earliest == predicted, "first spacing")
    inserted_examples()
    cycle_and_stage_examples()
    machine_examples()
    splice_examples()
    print("all finite controls passed")
