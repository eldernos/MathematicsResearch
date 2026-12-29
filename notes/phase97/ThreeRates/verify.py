"""Exact finite controls for the three-rate proof, independent of machine code."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from sys import argv, stdout


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rejects(reason, test, *args):
    try:
        test(*args)
    except ValueError as error:
        require(str(error) == reason, "wrong rejection")
        return
    raise ValueError("missed corruption " + reason)


def root(n, power):
    lo, hi = 0, n + 1
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        if mid ** power <= n:
            lo = mid
        else:
            hi = mid
    require(lo ** power <= n < (lo + 1) ** power, "root bracket")
    return lo


def height(k):
    return (4 * k - 1).bit_length()


def stride_length(k):
    return k >> 4


def charge(precision):
    m = precision.bit_length()
    limit = 16 * m
    indices = range(256, limit + 1)
    h = sum(((k >> 1) + 1) * height(k) for k in indices)
    cost = sum(stride_length(k) for k in indices)
    # Independent sums by constant-height and constant-word-length groups.
    def cumulative(k):
        return k + (k * k >> 2)

    grouped = 0
    for j in range(8, limit.bit_length() + 1):
        bottom = max(255, 1 << (j - 1))
        top = min(limit, 1 << j)
        if bottom < top:
            grouped += (j + 2) * (cumulative(top) - cumulative(bottom))
    require(h == grouped and cost == (0 if m < 16 else 8 * (m - 16) * (m + 15) + m),
            "grouped sums")
    bound = 256 * m * m * (6 + (m - 1).bit_length())
    require(h <= bound and (1 << stride_length(limit + 1)) > precision,
            "domination constant")
    return h, cost, bound


def budgets():
    cases = set(range(1, 257))
    for k in (7, 16, 31, 64, 128, 256):
        cases.update((k ** 3 - 1, k ** 3, k ** 3 + 1))
    rows = []
    for n in sorted(cases):
        exponent = root(n, 3)
        clock = 1 << exponent
        precision = n * (clock + 2) + n * n + 20
        require(precision - (n - 1) * clock > n * n, "sample motion")
        require(precision <= 24 * n * n * clock, "prefix size")
        h, cost, bound = charge(precision)
        j = divmod(n.bit_length() - 1, 3)[0]
        if j >= 6:
            require(precision.bit_length() <= 1 << (j + 2), "dyadic size")
            require(Fraction(bound, n) <= Fraction(4096 * (j + 8), 1 << j),
                    "effective constant")
        if n in (256, 4096, 262144, 16777216):
            rows.append(f"M={n} T={clock} P={precision} H={h} stride_bits={cost}")
    for j in range(6, 81):
        require(6 * (j + 1) + 5 <= 1 << (j + 1), "block comparison")
        require(4096 * (j + 9) < 2 * 4096 * (j + 8), "ratio")
    require(Fraction(4096 * 32, 1 << 24) == Fraction(1, 128), "tail")
    return [f"budgets={len(cases)} blocks=6..80 margin_at_24=1:128", *rows]


def mask_of(precision, windows):
    return sum(1 << (i - 1) for i in range(1, precision + 1)
               if any(start < i <= start + width for start, width in windows))


def domination():
    # A small source with overlap, clipping, and unused choices.
    size = 8
    mixed = Counter()
    masks = []
    for a, b in product(range(2), range(4)):
        windows = [(2 + a, 3), (4 + b, 3)]
        mask = mask_of(size, windows)
        masks.append(mask)
        counts = Counter(word & ~mask for word in range(1 << size))
        for word in range(1 << size):
            exact = 0 if word & mask else 1 << mask.bit_count()
            require(counts[word] == exact <= 1 << 6, "conditional fiber")
        mixed.update(counts)
    require({mask.bit_count() for mask in masks} == {4, 5, 6}, "overlap")
    require(sum(mixed.values()) == 1 << (size + 3), "source count")
    require(max(mixed.values()) <= len(masks) << 6, "mixture")
    # Original indices 256 and 257 with coincident windows at the prefix edge.
    precision = (1 << 16) + 7
    windows = [(j * (1 << stride_length(k)), height(k))
               for k in (256, 257) for j in range(1, (k >> 1) + 1)]
    clipped = {i for start, width in windows
               for i in range(start + 1, min(precision, start + width) + 1)}
    h, cost, _ = charge(precision)
    require(len(clipped) == 7 <= h and cost == 273, "edge clipping")
    return f"source_words={sum(mixed.values())} max_fiber={max(mixed.values())} clipped=7"


def discrepancies(x, b, n):
    values = sorted((x * pow(b, i)) % 1 for i in range(n))
    up = max(Fraction(i + 1, n) - z for i, z in enumerate(values))
    down = max(z - Fraction(i, n) for i, z in enumerate(values))
    return max(up, down), up + down


def transfer():
    # Fine dyadics and their coarse left endpoints, including crossings of zero.
    regular = wrapped = 0
    for b, n in product((2, 3, 5), range(2, 5)):
        precision = (b ** (n - 1)).bit_length() + 4
        scale = 1 << precision
        delta = Fraction(1, 16)
        for j in range(128):
            x = Fraction(4 * divmod(j * scale, 128)[0] + 3, 4 * scale)
            z = Fraction(int(x * scale), scale)
            star, extreme = discrepancies(x, b, n)
            left_star, left_extreme = discrepancies(z, b, n)
            require(abs(extreme - left_extreme) <= 2 * delta, "circle")
            if any(int(b ** i * x) != int(b ** i * z) for i in range(n)):
                wrapped += 1
                require(any((b ** i * z) % 1 >= 1 - delta for i in range(n)), "cut")
            else:
                regular += 1
                require(abs(star - left_star) <= delta, "star")
    require(wrapped > 0, "missing cut control")
    return f"ordinary={regular} wrap={wrapped}"


def charge_zero(automatic):
    # All three samples are below the cut. Only two are at positive times.
    cut = Fraction(7, 16)
    x = Fraction(3, 32)
    hits = sum((x * (1 << i)) % 1 < cut for i in range(1, 3))
    require(discrepancies(x, 2, 3)[0] == Fraction(5, 8), "star witness")
    require(Fraction(hits + automatic, 3) - cut > Fraction(1, 2), "zeroth")


def persistent(inputs):
    # A toy trace halts at input 4 alone, writing 10 in two steps.
    x = Fraction(1, 8)
    half = Fraction(1, 2)
    require(discrepancies(x, 2, 4)[1] == half, "equality passes")
    require(discrepancies(x, 2, 5)[1] == Fraction(11, 20), "later failure")
    traces = {(4, ""): (2, "10")}
    words = [""] + ["0", "1"]
    outputs = set()
    for n, word in product(inputs, words):
        time, bits = traces.get((n, word), (3, ""))
        if time <= 1 << root(5, 3) and len(bits) >= 2 and bits[0] == "1":
            outputs.add(int(bits, 2))
    require(2 in outputs, "earlier input")
    require(len(outputs) <= 5 * ((1 << 2) - 1), "program union")


def output(d, bits, time):
    require(bits == "1" + "0" * d, "truncated output")
    require(time >= len(bits), "underpowered clock")


def separate(m, left, right):
    k, d = left
    other, stride = right
    for index, value in (left, right):
        width = 1 << stride_length(index)
        require(256 <= index <= 32 * m and width <= value < 2 * width,
                "stride domain")
        require(m ** 14 <= value <= 1 << m, "stride scale")
    require(k != other, "indices")
    # One tuple of (7) with i, i', j, j' all equal to one.
    radius = 4 * ((m - 1).bit_length() + 4)
    require(abs(d - stride) > 2 * m * radius, "near touch")


def controls():
    charge_zero(1)
    rejects("zeroth", charge_zero, 0)
    persistent(range(1, 6))
    rejects("earlier input", persistent, (5,))
    m = 256
    d = 1 << stride_length(m)
    bits = "1" + "0" * d
    output(d, bits, 1 << m)
    rejects("truncated output", output, d, bits[:-1], 1 << m)
    rejects("underpowered clock", output, d, bits, 1 << root(m, 3))
    long_stride = m ** 16
    radius = 4 * ((m - 1).bit_length() + 4)
    left = (2048, long_stride)
    separate(m, left, (2049, long_stride + 2 * m * radius + 1))
    for gap in (0, 2 * m * radius):
        rejects("near touch", separate, m, left, (2049, long_stride + gap))
    require((32 * m) ** 6 * (4 * m * radius + 1) * 2 <= (1 << 36) * m ** 8,
            "collision budget")
    return ["strict_pass=1:2 later_extreme=11:20 long_bits=65537",
            "rejected=zeroth,earlier_input,truncation,underpowered,collision,boundary"]


def main():
    data = ("\n".join([*budgets(), domination(), transfer(), *controls()]) + "\n").encode("ascii")
    require(len(argv) <= 2, "arguments")
    if len(argv) == 2:
        require(Path(argv[1]).read_bytes() == data, "transcript mismatch")
    stdout.buffer.write(data)


if __name__ == "__main__":
    main()
