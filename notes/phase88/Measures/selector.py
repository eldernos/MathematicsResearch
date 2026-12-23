"""Exact selector for a partition guarded against rational approximation."""

from fractions import Fraction
from itertools import chain, repeat
from math import ceil, floor, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv


def weight(m):
    return Fraction(2, m * 3**m)


def simplest(lo, hi):
    """Return a fraction of minimum denominator in a closed rational interval."""
    if lo > hi:
        raise ValueError("reversed interval")
    shifts = []
    while ceil(lo) > floor(hi):
        k = floor(lo)
        shifts.append(k)
        lo, hi = 1 / (hi - k), 1 / (lo - k)
    fraction = Fraction(ceil(lo))
    for k in reversed(shifts):
        fraction = k + 1 / fraction
    return fraction


def row(index):
    """Index zero is (1,). Other indices code all finite integer rows."""
    if index == 0:
        return (1,)
    bits = bin(index)[3:]
    if not bits or bits[-1] != "0":
        return ()
    codes = (len(run) for run in bits[:-1].split("0"))
    values = tuple(code // 2 if code % 2 == 0 else -(code + 1) // 2
                   for code in codes)
    return values if values[-1] else ()


def reservations(r, count, width):
    """Yield zero-based block rank and row at each eligible mesh point."""
    if r < 216:
        return
    for j in range(r):
        i = ((j + 1) & -(j + 1)).bit_length() - 1
        coefficients = row(i)
        if coefficients and len(coefficients) < width:
            height = max(map(abs, coefficients))
            if height <= 9**(width - 1):
                yield j * count // r, coefficients


def distance(x, interval):
    lo, hi = interval
    return max(lo - x, x - hi, Fraction(0))


def guarded_choice(m, width, coefficients, prefix):
    """Return (permutation, denominator cap, guarded rational, chosen box)."""
    c = coefficients + (0,) * (width - len(coefficients))
    height = max(map(abs, c))
    if len(c) != width or not height or height > 9**(width - 1):
        raise ValueError("row is outside the guard budget")
    try:
        v = next(i for i in range(1, width) if c[i] != c[0])
    except StopIteration as error:
        raise ValueError("row is constant on this block") from error
    first = (0, v) + tuple(i for i in range(1, width) if i != v)
    second = (v, 0) + first[2:]
    a = weight(m)
    radius = 9 * height * weight(m + 2 * width) / 8
    guard = a / 4
    spread = 9 * height * a / 8
    limit = 1 / (16 * height * a)
    cap = isqrt(limit.numerator // limit.denominator)
    candidate = simplest(prefix - spread - guard, prefix + spread + guard)
    if candidate.denominator > cap:
        candidate = None

    def box(permutation):
        partial = prefix + sum(c[i] * weight(m + 2 * j)
                               for j, i in enumerate(permutation))
        return partial - radius, partial + radius

    choices = [(permutation, box(permutation)) for permutation in (first, second)]
    if candidate is None:
        chosen, interval = min(choices)
    else:
        chosen, interval = min(choices, key=lambda item: (-distance(candidate, item[1]), item[0]))
        if distance(candidate, interval) < guard:
            raise ArithmeticError("guard failed")
    return chosen, cap, candidate, interval


def early_reference():
    path = Path(__file__).resolve().parents[2] / "phase86/Selection/Early/selector.py"
    return run_path(str(path))


def stream(reference):
    """Yield labels in odd-slot order, one history shared by all guarded rows."""
    past = [0]
    yield 0
    r = 1
    while True:
        n, _, width = reference["schedule"](r, True)
        if width == 1:
            past.extend(repeat(0, n))
            yield from repeat(0, n)
            r += 1
            continue
        count, remainder = divmod(n, width)
        forced = {0: (0, 1)} if r == 2 else dict(reservations(r, count, width))
        node = []
        for j in range(count):
            coefficients = forced.get(j)
            if coefficients:
                history = (label for block in node for label in block)
                prefix = sum(
                    coefficients[label] * weight(2 * k + 1)
                    for k, label in enumerate(chain(past, history))
                    if label < len(coefficients) and coefficients[label]
                )
                chosen, _, _, _ = guarded_choice(n + 2 * width * j, width,
                                                  coefficients, prefix)
            else:
                _, chosen = min(reference["scores"](r, True, past, node))
            node.append(chosen)
            yield from chosen
        for block in node:
            past.extend(block)
        past.extend(range(remainder))
        yield from range(remainder)
        r += 1


if __name__ == "__main__":
    slot = int(argv[1])
    if slot < 1 or slot % 2 == 0:
        raise SystemExit("slot must be positive and odd")
    labels = stream(early_reference())
    for k in range((slot + 1) // 2):
        print(next(labels), end="\n" if 2 * k + 1 == slot else " ")
