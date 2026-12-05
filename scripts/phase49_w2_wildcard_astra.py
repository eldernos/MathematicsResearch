"""First occurrences in geometric Lambert chains. All endpoints are one-based."""

from fractions import Fraction
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def seed(base, clock, length):
    width = clock
    head = 1
    while width // clock < length + 2:
        radix = base**width
        head = head * ((radix**clock - 1) // (radix - 1)) + 1
        width *= clock
    return width, head


def first_end(base, clock, length, value, width, head):
    """Return (height, offset) for the endpoint width * clock**height + offset."""
    count = base**length
    best = ((value - head) % count, 0)
    for depth in range(1, width - length + 1):
        scale = base**depth
        if (head // scale) % count == value:
            height = 0
        else:
            height = (value * scale - head) % (count * scale)
        best = min(best, (height, -depth))
    for right in range(1, length):
        scale = base**right
        if value % scale == head // base**(width - right):
            height = (value // scale - head) % (count // scale)
            best = min(best, (height, right))
    return best


def rational_prefix(base, clock, size):
    """Independent two-sided enclosure from the defining real series."""
    partial = Fraction()
    exponent = clock
    while exponent <= size + 3:
        partial += Fraction(1, base**exponent - 1)
        exponent *= clock
    scaled = base**size * partial
    high = scaled + Fraction(2, base**(exponent - size))
    prefix = scaled.numerator // scaled.denominator
    require(prefix == high.numerator // high.denominator, "prefix enclosure")
    digits = [0] * size
    for index in reversed(range(size)):
        prefix, digits[index] = divmod(prefix, base)
    require(prefix == 0, "prefix width")
    return digits


def check_formula():
    checked = 0
    seen = 0
    chains = ((2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (4, 2), (5, 4), (6, 2))
    for base, clock in chains:
        size = 32768 if (base, clock) == (2, 2) else 4096
        digits = rational_prefix(base, clock, size)
        for length in range(1, 6):
            width, head = seed(base, clock, length)
            count = base**length
            first = {}
            value = 0
            for index, digit in enumerate(digits, 1):
                value = (base * value + digit) % count
                if index >= length:
                    first.setdefault(value, index)
            for word in range(count):
                h, offset = first_end(base, clock, length, word, width, head)
                end = width * clock**h + offset
                require(first.get(word) == (end if end <= len(digits) else None),
                        "first occurrence disagrees with series prefix")
                checked += 1
            seen += len(first)
    print(f"Independent prefixes (32768 binary, 4096 elsewhere): {len(chains)} chains, "
          f"{checked} word tests, {seen} hits")


def block_contexts(base, clock, length, width, head, max_height):
    """Read actual windows at the earliest block and adjacent pair of each type."""
    def block(value):
        digits = [0] * width
        for index in reversed(range(width)):
            value, digits[index] = divmod(value, base)
        require(value == 0, "block overflow")
        return digits

    count = base**length
    first = {}

    def scan(digits, before):
        word = 0
        for offset, digit in enumerate(digits, 1):
            word = (word * base + digit) % count
            if offset >= length:
                end = before + offset
                first[word] = min(end, first.get(word, end))

    def seam(left, right, boundary):
        side = length - 1
        if side:
            scan(left[-side:] + right[:side], boundary - side)

    seed_digits = block(head)
    scan(seed_digits, 0)
    if clock >= 3:
        seam(seed_digits, seed_digits, width)
    for height in range(1, max_height + 1):
        digits = block(head + height)
        boundary = width * clock**height
        scan(digits, boundary - width)
        # Block clock**height is the earliest of this height. Both neighbours
        # have height zero because their indices are coprime to the clock.
        seam(seed_digits, digits, boundary - width)
        seam(digits, seed_digits, boundary)
    return first


def check_counting_bound():
    cuts_checked = 0
    full_word_tests = 0
    for base, clock, length in ((2, 2, 12), (2, 5, 10), (6, 2, 5)):
        width, head = seed(base, clock, length)
        count = base**length
        cuts = sorted({0, 1, 2, count // 128, count // 64, count // 32})
        first = block_contexts(base, clock, length, width, head, cuts[-1])
        for level in cuts:
            cutoff = width * clock**level
            missing = count - sum(end <= cutoff for end in first.values())
            bound = Fraction(count, 16) - Fraction(level * base, base - 1) - 2 * width
            require(missing >= bound, "Theorem 2 missing-word bound")
            if level == count // 64 and count >= 128 * width:
                require(64 * missing >= count, "Theorem 2 explicit threshold")
            if (base, clock, length, level) == (2, 2, 12, 64):
                require(missing == 3531 and bound == 64, "binary equality-threshold example")
                print(f"Theorem 2 at b=c=2, L=12, j=64: {missing} missing, bound {bound}")
            cuts_checked += 1

    for base, clock, length in ((2, 5, 6), (6, 2, 3)):
        width, head = seed(base, clock, length)
        count = base**length
        first = block_contexts(base, clock, length, width, head, count - 1)
        for word in range(count):
            h, t = first_end(base, clock, length, word, width, head)
            require(first.get(word) == width * clock**h + t, "block-context first hit")
        full_word_tests += count
    print(f"Block contexts: {cuts_checked} Theorem 2 cutoffs, "
          f"{full_word_tests} exact first endpoints checked")


def fermat_receipts():
    size = 4096
    partial = Fraction()
    exponent = 1
    while exponent <= size + 3:
        partial += Fraction(1, 2**exponent + 1)
        exponent *= 2
    lower = (1 << size) * partial
    upper = lower + Fraction(2, 2**(exponent - size))
    prefix = lower.numerator // lower.denominator
    require(prefix == upper.numerator // upper.denominator, "Fermat prefix enclosure")
    for bit in reversed(rational_prefix(2, 2, size)):
        prefix, digit = divmod(prefix, 2)
        require(digit == 1 - bit, "Fermat complement")
    print("Independent 4096-digit reciprocal Fermat complement: verified")
    for length in range(1, 13):
        width, head = seed(2, 2, length)
        count = 2**length
        endpoints = [first_end(2, 2, length, count - 1 - word, width, head)
                     for word in range(count)]
        height, offset = max(endpoints)
        last = endpoints.index((height, offset))
        require(endpoints.count((height, offset)) == 1, "last word is unique")
        print(f"F L={length:2} last={last:0{length}b} T={width}*2^{height}{offset:+}")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    check_formula()
    check_counting_bound()
    fermat_receipts()
