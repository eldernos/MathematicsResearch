"""Exact finite replays for the Phase 89 persistence notes."""

import argparse
from fractions import Fraction
from itertools import accumulate, product


class Rejected(Exception):
    pass


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


def end_of_width(width):
    return (width - 1) * (1 << width) + 1


def binary_digits(length):
    chunks = []
    available = 0
    value = 1
    while available < length:
        word = format(value, "b")
        chunks.append(word)
        available += len(word)
        value += 1
    return "".join(chunks)[:length]


def scan(digits, start, stop, depth):
    require(start == stop or len(digits) >= stop + depth - 1,
            "insufficient lookahead")
    counts = [0] * (1 << depth)
    for pos in range(start, stop):
        counts[int(digits[pos:pos + depth], 2)] += 1
    return counts


def population_counts(width, depth):
    scale = 1 << (width - depth)
    interior = (width - depth) * scale // 2
    return [scale * word.bit_count() + interior for word in range(1 << depth)]


def residues_before(stop, modulus, low, high):
    complete, rest = divmod(stop, modulus)
    return complete * (high - low) + max(0, min(rest, high) - low)


def residues_between(start, stop, modulus, low, high):
    if start >= stop:
        return 0
    return (residues_before(stop, modulus, low, high)
            - residues_before(start, modulus, low, high))


def residue_counts(width, depth, start, stop, include_carry=True):
    counts = []
    last = (1 << width) - 1
    for word in range(1 << depth):
        count = 0
        for trailing in range(width - depth + 1):
            count += residues_between(start, stop, 1 << (depth + trailing),
                                      word << trailing, (word + 1) << trailing)
        for left in range(1, depth):
            right = depth - left
            prefix = word % (1 << right)
            suffix = word >> right
            if prefix < (1 << (right - 1)):
                continue
            high_width = width - right
            left_endpoint = (prefix << high_width) - 1
            right_endpoint = ((prefix + 1) << high_width) - 1
            count += residues_between(max(start, left_endpoint),
                                      min(stop, last, right_endpoint),
                                      1 << left, suffix, suffix + 1)
            carry_word = (((1 << left) - 1) << right) + (1 << (right - 1))
            if include_carry and start <= last < stop and word == carry_word:
                count += 1
        counts.append(count)
    return counts


def seed_counts(width, depth, include_carry=True):
    short = end_of_width(depth - 1)
    digits = binary_digits(short + depth - 1)
    analytic = scan(digits, 0, short, depth)
    reconstructed = analytic.copy()
    for current in range(depth, width + 1):
        closed = population_counts(current, depth)
        residue = residue_counts(current, depth, 1 << (current - 1),
                                 1 << current, include_carry)
        for word, (first, second) in enumerate(zip(closed, residue)):
            analytic[word] += first
            reconstructed[word] += second
    return analytic, reconstructed


def grid_bound(counts, size):
    grid = len(counts)
    require(all(count >= 0 for count in counts), "negative cylinder count")
    require(sum(counts) == size, "histogram total differs from the start count")
    errors = [0, *accumulate(grid * count - size for count in counts)]
    return Fraction(max(errors) - min(errors), grid * size) + Fraction(2, grid)


def graph_values(word, state, horizon):
    states = ["".join(tail) for tail in product("01", repeat=len(word) - 1)]
    bounds = dict.fromkeys(states, (0, 0))
    for _ in range(horizon):
        updated = {}
        for tail in states:
            candidates = []
            for digit in "01":
                completed = tail + digit
                low, high = bounds[completed[1:]]
                score = int(completed == word)
                candidates.append((low + score, high + score))
            updated[tail] = (min(x[0] for x in candidates), max(x[1] for x in candidates))
        bounds = updated
    return bounds[state]


def graph_controls():
    cases = 0
    for word, period in [("0", 1), ("00", 1), ("01", 2), ("0101", 2), ("00101", 5)]:
        width = len(word) - 1
        for digits in product("01", repeat=width):
            state = "".join(digits)
            first = min(j for j in range(1, len(word) + 1) if state.endswith(word[:-j]))
            for size in range(9):
                optimum = 0 if size < first else 1 + (size - first) // period
                outcomes = set()
                for extension in product("01", repeat=size):
                    text = state + "".join(extension)
                    outcomes.add(sum(text.startswith(word, j) for j in range(size)))
                require(outcomes == set(range(optimum + 1)), "sharp word envelope")
                require(graph_values(word, state, size) == (0, optimum), "graph recurrence")
                cases += 1
    return cases


def arithmetic_controls():
    digits = binary_digits(end_of_width(9) + 5)
    checks = 0
    for depth in range(1, 6):
        for width in range(depth, 10):
            first = 1 << (width - 1)
            after = 1 << width
            offset = end_of_width(width - 1)
            for start, stop in [(first, after), (first + 1, after), (first, after - 1)]:
                lo = offset + width * (start - first)
                hi = offset + width * (stop - first)
                literal = scan(digits, lo, hi, depth) if lo <= hi else [0] * (1 << depth)
                require(literal == residue_counts(width, depth, start, stop),
                        "direct and residue cylinder counts disagree")
                if start == first and stop == after:
                    require(literal == population_counts(width, depth), "complete width count")
                checks += 1
    bounds = 0
    grid = 32
    for lo, hi in [(0, 25), (1, 4), (10, 31), (17, 96), (33, 61), (64, 171), (100, 185)]:
        full = 0
        residue_cost = 0
        for width in range(1, 10):
            first = end_of_width(width - 1)
            last = end_of_width(width)
            start = max(lo, first)
            stop = min(hi, last)
            if start < stop:
                blocks = max(0, (stop - first) // width - (start - first + width - 1) // width)
                if blocks:
                    full += width * blocks
                    residue_cost += 3 * blocks + (1 << width) - width - 1
        count = hi - lo
        bound = min(count, count - full + residue_cost)
        errors = [0, *accumulate(grid * amount - count for amount in scan(digits, lo, hi, 5))]
        require(max(errors) - min(errors) <= grid * bound, "half-open grid count budget")
        bounds += 1
    return checks, bounds


def scale_controls():
    digits = "01"
    for step in range(1, 9):
        size = 1 << step
        digits += "0" * (size // 2) + "1" * (size // 2)
        require(digits.count("1") * 2 == len(digits), "dyadic balance")
        require(digits[:size * 3 // 2].count("1") * 3 == size * 3 // 2,
                "intermediate drift")
    slow = []
    for j in range(4, 18):
        h = j.bit_length() - 1
        start = Fraction(1, 4) if h % 2 == 0 else Fraction(3, 4)
        slope = Fraction(1 if h % 2 == 0 else -1, 2 << h)
        q = start + slope * (j - (1 << h))
        target = q + 2 * slope
        require(0 <= target <= 1 and ((1 << j) * target).denominator == 1,
                "slow drift exact block density")
        slow.append(q)
    require(min(slow) == Fraction(1, 4) and max(slow) == Fraction(3, 4)
            and Fraction(1, 2) in slow, "slow drift subsequences")
    even = "01" * 64 + "0"
    require(even[:128].count("1") == 64 and "00" not in even and "11" not in even,
            "balanced digits and missing words")
    # Check odd losses on reverse chains with exact normalized discrepancies.
    values = [Fraction(0)]
    count = 0
    for digit in digits:
        count += digit == "1"
        values.append(abs(Fraction(count, len(values)) - Fraction(1, 2)))
    for n in range(2, len(digits) // 2):
        require(abs(values[2 * n + 1] - values[2 * n]) <= Fraction(1, 2 * n + 1),
                "odd scale Lipschitz loss")
    return 8, len(slow), len(digits) // 2 - 2


def verify_seed(negative):
    depth = 8
    width = 64
    size = end_of_width(width)
    histogram, independently = seed_counts(width, depth, negative != "carry")
    require(histogram == independently, "independent arithmetic counts disagree")
    if negative == "histogram":
        histogram[0] += 1
    if negative == "lookahead":
        scan("01010101", 0, 2, depth)
    seed = grid_bound(histogram, size)
    raw = Fraction(3 * ((1 << width) - 1)
                   + sum((1 << r) - r - 1 for r in range(1, width + 1)), size)
    require(seed < Fraction(3, 65) < raw, "initialized state must improve arithmetic seed")
    cap = Fraction(3, 65) + Fraction(4, 63) + Fraction(65, size)
    require(cap < Fraction(1, 9), "uniform discrepancy cap")
    next_bound = (size * seed + 1) / (size + 1)
    require(next_bound < (size * raw + 1) / (size + 1), "strict improvement at next start")
    # Zeros appended after the halo give this many zero orbit points by doubling.
    collapsed_lower = Fraction(size - (depth - 1), 2 * size)
    q65 = (1 << 65) - 66
    q66 = (1 << 66) - 67
    eta = (Fraction(3, 65) + Fraction(q65 + q66 + 132, size)) / 2
    require(collapsed_lower > seed / 2 + eta, "zero continuation must violate doubling")
    prefix = binary_digits(43)
    frozen = scan(prefix, 0, 40, 4)
    collapsed = prefix + "0" * 512
    require(scan(collapsed, 0, 40, 4) == frozen
            and scan(collapsed, 43, 43 + 500, 4)[0] == 500,
            "matched finite seed followed by collapse")
    return size, seed, raw, next_bound, cap


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative", choices=("carry", "histogram", "lookahead"))
    args = parser.parse_args()
    try:
        if args.negative:
            verify_seed(args.negative)
            raise RuntimeError("a malformed input passed its certificate gate")
        print(f"sharp word envelopes: {graph_controls()} exhaustive cases")
        residues, budgets = arithmetic_controls()
        print(f"arithmetic controls: {residues} residue comparisons, {budgets} interval budgets")
        balance, drift, odd = scale_controls()
        print(f"scale controls: {balance} dyadic drifts, {drift} slow-drift stages, {odd} odd losses")
        size, seed, raw, next_bound, cap = verify_seed(None)
        print(f"binary width 64, depth 8: {size} starts and 7 lookahead digits")
        print(f"independent 256-bin seed bound: {seed}")
        print(f"uninitialized arithmetic seed bound: {raw}")
        print(f"next-start initialized bound: {next_bound}")
        print(f"uniform cutoff bound: {cap} < 1/9")
        print("matched seed followed by zeros: doubling bound rejected at the very first scale")
    except Rejected as error:
        print(f"rejected: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
