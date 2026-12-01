"""Construct and check finite affine word-transfer certificates with exact rationals."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from math import ceil, floor


def phases(base, denominator, shift):
    seen = {}
    phase = (denominator * shift) % 1
    while phase not in seen:
        seen[phase] = None
        phase = (base * phase) % 1
    return tuple(seen)


def certificate(base, p, q, shift, length, word):
    if base < 2 or p == 0 or q <= 0 or length < 1 or not 0 <= word < base**length:
        raise ValueError("Need b >= 2, p != 0, q > 0 and a valid nonempty radix word.")
    scale = base**length
    target_lo = Fraction(4 * word + 1, 4 * scale)
    target_hi = Fraction(4 * word + 3, 4 * scale)
    step = length
    while base**step < 4 * scale:
        step += 1
    delay = 0
    while base**delay * abs(p) < 2 * q:
        delay += 1
    lo, hi = Fraction(0), Fraction(1)
    rows = []
    for phase, branch in product(phases(base, q, shift), range(q)):
        factor = Fraction(base**delay, q)
        offset = phase + branch
        image_lo = min(p * lo, p * hi) * factor + offset * factor
        turn = ceil(image_lo)
        first = ((turn + target_lo) / factor - offset) / p
        last = ((turn + target_hi) / factor - offset) / p
        lo, hi = sorted((first, last))
        rows.append((phase, branch, delay, turn))
        delay += step
    source_length = rows[-1][2] + length
    while (hi - lo) * base**source_length < 2:
        source_length += 1
    return source_length, ceil(lo * base**source_length), rows


def verify(base, p, q, shift, length, word, result):
    source_length, source_word, rows = result
    width = base**source_length
    if not 0 <= source_word < width:
        raise AssertionError("Source word is out of range.")
    expected = set(product(phases(base, q, shift), range(q)))
    if len(rows) != len(expected) or {(phase, branch) for phase, branch, _, _ in rows} != expected:
        raise AssertionError("Translation phase or covering branch missing.")
    for phase, branch, delay, turn in rows:
        if not 0 <= delay <= source_length - length:
            raise AssertionError("Delay exceeds the source window allowance.")
        for edge in (source_word, source_word + 1):
            source = Fraction(edge, width)
            target = base**delay * (p * source + phase + branch) / q - turn
            if not word < target * base**length < word + 1:
                raise AssertionError("Image endpoint lies outside the target interior.")


def word_at(point, base, length, start):
    return floor((base**start * point % 1) * base**length)


def count(point, base, length, word, start, size):
    return sum(
        word_at(point, base, length, n) == word for n in range(start, start + size - length + 1)
    )


def self_check():
    branch_checks = window_checks = 0
    for base, p, q, shift, length in [
        (2, 1, 3, Fraction(0), 3),
        (2, -3, 1, Fraction(-1, 3), 3),
        (2, 1, 3, Fraction(-1, 9), 2),
        (2, 2, 4, Fraction(1, 12), 2),
        (2, 3, 2, Fraction(1, 16), 2),
        (3, -2, 6, Fraction(5, 24), 2),
        (4, 7, 3, Fraction(1, 5), 2),
        (10, -9, 11, Fraction(1, 6), 1),
        (12, 1, 1, Fraction(0), 1),
    ]:
        for word in range(base**length):
            result = certificate(base, p, q, shift, length, word)
            verify(base, p, q, shift, length, word, result)
            source_length, source_word, rows = result
            branch_checks += len(rows)
            width = base**source_length
            for start, edge in product((0, 1, 3, 7), (0, 1)):
                x = Fraction(2 * source_word + edge, 2 * width * base**start)
                y = Fraction(p, q) * x + shift
                for size in (source_length - 1, source_length, source_length + 3):
                    left = count(x, base, source_length, source_word, start, size)
                    right = count(y, base, length, word, start, size)
                    assert left <= len(rows) * right
                    if size == source_length:
                        assert left == 1 and right >= 1
                    window_checks += 1

    # Verify the finite GF-77 refinement at each length-five dyadic cell
    # and pin down the six exact boundary cuts of the preimage arcs.
    intervals = [
        (Fraction(1, 12), Fraction(1, 4)),
        (Fraction(5, 12), Fraction(7, 12)),
        (Fraction(3, 4), Fraction(11, 12)),
    ]
    indicators = [(3, 1), (3, 6), (4, 7), (4, 8), (5, 3), (5, 28)]
    cuts = {Fraction(i, 32) for i in range(33)}
    cuts.update(edge for interval in intervals for edge in interval)
    cuts = sorted(cuts)
    arc_checks = 0
    for lo, hi in zip(cuts, cuts[1:]):
        for y in (lo, (lo + hi) / 2):
            x = 3 * y % 1
            event = Fraction(1, 4) <= x < Fraction(3, 4)
            assert event == any(left <= y < right for left, right in intervals)
            assert sum(word_at(y, 2, size, 0) == word for size, word in indicators) <= event
            arc_checks += 1

    joint_checks = 0
    for y, start, size in product(cuts[:-1], (0, 1, 4), range(1, 12)):
        x_transitions = sum(count(3 * y, 2, 2, w, start, size) for w in (1, 2))
        y_transitions = sum(count(y, 2, 2, w, start, size) for w in (1, 2))
        alternations = sum(count(y, 2, 3, w, start, size) for w in (2, 5))
        added_words = sum(count(y, 2, length, w, start, size) for length, w in indicators[2:])
        assert x_transitions >= y_transitions - alternations + added_words - 1
        joint_checks += 1

    y = Fraction(1, 15)
    assert sum(count(3 * y, 2, 2, word, 0, 5) for word in (1, 2)) == 2
    assert sum(count(y, 2, size, word, 0, size + 3) for size, word in indicators) == 2
    print(f"{branch_checks} exact branch rows, {window_checks} affine window inequalities, "
          f"{arc_checks} exact arc checks, {joint_checks} complete joint-window checks "
          "and the period-four equality example")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", nargs=6, metavar=("B", "P", "Q", "S", "LENGTH", "INDEX"))
    args = parser.parse_args()
    if args.certificate is None:
        self_check()
        return
    b, p, q, shift, length, word = args.certificate
    try:
        if any(len(value) > 128 for value in args.certificate):
            raise ValueError("Each argument may have at most 128 characters.")
        b, p, q, shift, length, word = (int(b), int(p), int(q), Fraction(shift), int(length), int(word))
        if not (2 <= b <= 36 and 1 <= q <= 32 and 1 <= length <= 64 and shift.denominator <= 4096):
            raise ValueError("Use radix 2–36, slope denominator 1–32, width 1–64 and shift denominator at most 4096.")
        if q * len(phases(b, q, shift)) > 256:
            raise ValueError("The certificate may have at most 256 phase and branch rows.")
        inputs = (b, p, q, shift, length, word)
        result = certificate(*inputs)
        if result[0] * (b - 1).bit_length() > 12_000:
            raise ValueError("The source cylinder is too large for the command's decimal output.")
        verify(*inputs, result)
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    source_length, source_word, rows = result
    print(f"Source length {source_length}, source index {source_word}")
    print(f"Maximum charge {len(rows)}, no endpoint loss")
    for phase, branch, delay, turn in rows:
        print(f"Phase {phase}, branch {branch}, delay {delay}, integer part {turn}")


if __name__ == "__main__":
    main()
