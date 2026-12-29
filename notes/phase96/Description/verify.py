"""Bounded exact controls for Phase 96 A. No shortest-program search."""

from fractions import Fraction as Q
from itertools import product
from sys import stdout


def require(ok, message):
    if not ok:
        raise ValueError(message)


def reject(function, *args):
    try:
        function(*args)
    except ValueError:
        return 1
    raise ValueError("corruption accepted")


def words(length):
    return ("".join(bits) for bits in product("01", repeat=length))


def bits(value, width):
    require(0 <= value < 1 << width, "payload out of range")
    return format(value, "b").zfill(width) if width else ""


def number(word):
    require(set(word) <= {"0", "1"}, "nonbinary")
    return int(word or "0", 2)


HEADER = "011"


def literal(word):
    require(word.startswith(HEADER), "wrong branch")
    payload = word[len(HEADER):]
    base = number(payload)
    require(base >= 2 and payload.startswith("1"), "noncanonical base")
    return base


def split_fixed(word, width):
    require(0 <= width <= len(word), "missing payload")
    cut = len(word) - width
    return word[:cut], word[cut:]


def pack(program, advice):
    size = format(len(advice) + 1, "b")
    return "0" * (len(size) - 1) + size + program + advice


def unpack(word):
    start = word.find("1")
    end = 2 * start + 1
    require(start >= 0 and end <= len(word), "truncated gamma")
    width = number(word[start:end]) - 1
    return split_fixed(word[end:], width)


def trial(word, cap):
    program, payload = split_fixed(word, (cap - 1).bit_length())
    index = number(payload) + 1
    require(index <= cap, "unused slot")
    return program, index


def coding():
    total = 0
    for length in range(13):
        row = set(words(length))
        require(len(row) == 1 << length, "word count")
        total += len(row)
        require(total == (1 << (length + 1)) - 1, "through-length cap")
    boundaries = 0
    for rank in range(1, 8192):
        base = rank + 1
        code = HEADER + format(base, "b")
        require(literal(code) == base, "literal")
        width = len(code) - len(HEADER)
        require(1 << (width - 1) <= base < 1 << width, "leading bit")
        carry = int(base & (base - 1) == 0)
        require(width == rank.bit_length() + carry, "rank offset")
        boundaries += carry
    pairs = slots = 0
    for length in range(7):
        for program in words(length):
            for width in range(7):
                for advice in words(width):
                    code = pack(program, advice)
                    cost = 2 * (width + 1).bit_length() - 1
                    require(len(code) == length + width + cost, "parse cost")
                    require(unpack(code) == (program, advice), "gamma split")
                    require(split_fixed(program + advice, width) ==
                            (program, advice), "known split")
                    pairs += 1
            for cap in range(1, 18):
                for index in range(1, cap + 1):
                    code = program + bits(index - 1, (cap - 1).bit_length())
                    require(trial(code, cap) == (program, index), "trial split")
                    slots += 1
    for width in range(9):
        cap = 1 << width
        outputs = set()
        for length in range(7):
            for program in words(length):
                high = (1 << length) - 1 + number(program)
                for offset in range(cap):
                    base = 2 + high * cap + offset
                    require(divmod(base - 2, cap) == (high, offset), "block")
                    outputs.add(base)
            require(len(outputs) == cap * ((1 << (length + 1)) - 1), "list cap")
    bad = sum(reject(literal, code) for code in
              ("", "10110", HEADER, HEADER + "1", HEADER + "010", HEADER + "1x"))
    bad += sum(reject(unpack, code) for code in ("", "00", "0010", "010"))
    bad += reject(trial, "11", 3) + reject(trial, "0", 4)
    return (f"lengths=0..12 words={total} ranks=8191 leading-bit-carries={boundaries}",
            f"advice-pairs={pairs} trial-slots={slots} list-caps=63 rejected={bad}")


def orbit(x, base, size):
    return [(base ** i * x) % 1 for i in range(size)]


def excess(points, left, right):
    count = sum(left <= point < right for point in points)
    return Q(count, len(points)) - (right - left)


def star(points):
    size = len(points)
    return max(max(Q(i + 1, size) - point, point - Q(i, size))
               for i, point in enumerate(sorted(points)))


def concentration():
    cases = controls = 0
    for size in range(1, 13):
        width = Q(1, size)
        bound = 1 - 2 * width
        # The membership bit exhausts the dependence on the zeroth point.
        for inside in (0, 1):
            if size == 1 and not inside:
                continue
            value = Q(size - 1 + inside, size) - width
            require(value >= bound, "arbitrary first point")
            first = Q(0) if inside else width
            points = [first] + [width / 2] * (size - 1)
            require(excess(points, 0, width) == value <= star(points), "star")
            cases += 1
        for denominator in range(1, 13):
            for numerator in range(denominator):
                x = Q(numerator, denominator)
                for multiplier in (2, 3):
                    points = orbit(x, multiplier * denominator, size)
                    require(points[1:] == [0] * (size - 1), "positive times")
                    require(star(points) >= 1 - width, "rational star")
                    controls += 1
    require(orbit(Q(1, 6), 2, 2)[1] != 0, "divisibility direction")
    require(star([Q(1, 2)]) == star([Q(1, 2)] * 2) == Q(1, 2), "short tie")
    return f"N=1..12 membership-cases={cases} rational-controls={controls}"


def check_box(prefix, base, size):
    scale = 1 << len(prefix)
    left = Q(number(prefix), scale)
    right = left + Q(1, scale)
    for i in range(1, size):
        low, high = base ** i * left, base ** i * right
        integer = low // 1
        require(integer < low and high < integer + Q(1, size), "strict box")


def check_certificate(x, horizon, tolerance, test, persistent, record):
    base, size, left, right, sign, margin = record
    require(type(base) is int and base >= 2, "base")
    require(type(size) is int and size >= horizon, "horizon")
    require(persistent or size == horizon, "instantaneous")
    require(0 <= left < right <= 1 and sign in (-1, 1), "interval")
    if test == "star":
        require(left == 0, "anchor")
    elif test == "fixed":
        require((left, right, sign) == (0, Q(1, 6), 1), "fixed test")
    else:
        require(test == "extreme", "test")
    value = sign * excess(orbit(x, base, size), left, right)
    require(margin > 0 and value > tolerance + margin, "strict margin")
    return value


def witnesses():
    x = Q(1, 243)
    points = orbit(x, 3, 4)
    ratio = max(3 ** i / min(y, Q(1, 4) - y)
                for i, y in enumerate(points) if i)
    precision = (ratio // 1).bit_length()
    require(precision == 8 and ratio == 243, "precision")
    prefix = bits((x * (1 << precision)) // 1, precision)
    check_box(prefix, 3, 4)
    bad = reject(check_box, prefix[:-1], 3, 4)
    bad += reject(check_box, "01", 2, 2)
    bad += reject(check_box, "001", 2, 2)  # upper endpoint exactly 1/2
    good = (3, 6, Q(0), Q(1, 6), 1, Q(1, 12))
    for test in ("star", "extreme", "fixed"):
        for persistent in (True, False):
            n = 2 if persistent else 6
            value = check_certificate(Q(1, 3), n, Q(1, 2), test, persistent, good)
            require(value == Q(2, 3), "five hits")
    short = (2, 1, Q(0), Q(3, 4), -1, Q(1, 8))
    require(check_certificate(Q(3, 4), 1, Q(1, 2), "star", False, short)
            == Q(3, 4), "excluded right endpoint")
    for index, replacement in ((0, 1), (1, 5), (2, Q(1, 12)), (3, 0),
                               (4, -1), (5, 0), (5, Q(1, 6))):
        changed = list(good)
        changed[index] = replacement
        bad += reject(check_certificate, Q(1, 3), 6, Q(1, 2), "star", False, changed)
    bad += reject(check_certificate, Q(1, 3), 2, Q(1, 2), "star", False, good)
    bad += reject(check_certificate, Q(1, 3), 7, Q(1, 2), "star", True, good)
    bad += reject(check_certificate, Q(3, 4), 1, Q(1, 2), "fixed", False, short)
    return f"box-prefix={prefix} certificates=7 excess={value} rejected={bad}"


if __name__ == "__main__":
    lines = (*coding(), concentration(), witnesses())
    stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
