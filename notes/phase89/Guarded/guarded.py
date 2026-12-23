"""Exact nonlinear guards and finite replay for the Phase 89 selector."""

from fractions import Fraction as F
from itertools import islice
from math import ceil, floor, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv


def weight(m):
    return F(2, m * 3**m)


def tail(m):
    return F(9, 8) * weight(m)


def product(left, right):
    endpoints = [a * b for a in left for b in right]
    return min(endpoints), max(endpoints)


def interval_value(poly, box):
    lo = hi = F(0)
    for coefficient in reversed(poly):
        lo, hi = product((lo, hi), box)
        lo, hi = lo + coefficient, hi + coefficient
    return lo, hi


def signed_bounds(box):
    lo, hi = box
    if lo > 0:
        return lo, hi
    if hi < 0:
        return -hi, -lo
    return None


def derivative_numerator(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            if i + j:
                result[i + j - 1] += (i - j) * a * b
    return tuple(result)


def certify(expression, parent):
    p, q = expression
    if not any(q):
        return None
    numerator = derivative_numerator(p, q)
    if not any(numerator):
        return None
    denominator_bounds = signed_bounds(interval_value(q, parent))
    numerator_bounds = signed_bounds(interval_value(numerator, parent))
    if denominator_bounds is None or numerator_bounds is None:
        return None
    d, D = denominator_bounds
    h, H = numerator_bounds
    return min(F(1), h / D**2), max(1, ceil(H / d**2))


def image(expression, box):
    p, q = expression
    endpoints = [interval_value(p, (x, x))[0] / interval_value(q, (x, x))[0]
                 for x in box]
    return min(endpoints), max(endpoints)


def simplest(lo, hi):
    """A reduced fraction of minimum denominator in a closed interval."""
    shifts = []
    while ceil(lo) > floor(hi):
        k = floor(lo)
        shifts.append(k)
        lo, hi = 1 / (hi - k), 1 / (lo - k)
    z = F(ceil(lo))
    for k in reversed(shifts):
        z = k + 1 / z
    return z


def distance(z, box):
    lo, hi = box
    return max(lo - z, z - hi, F(0))


def guard(m, width, prefix, expression, bounds):
    if width < 2:
        raise ValueError("a guard needs at least two labels")
    c, C = bounds
    g = c * weight(m) / 4
    cap_square = F(1, 2 * C) / weight(m)
    cap = isqrt(floor(cap_square))
    lo, hi = image(expression, (prefix, prefix + tail(m)))
    z = simplest(lo - g, hi + g)
    threatened = z if z.denominator <= cap else None
    boxes = []
    for slot in (m, m + 2):
        start = prefix + weight(slot)
        boxes.append(image(expression, (start, start + tail(m + 2 * width))))
    choice = 0
    if threatened is not None and distance(threatened, boxes[1]) > distance(threatened, boxes[0]):
        choice = 1
    remaining = tuple(range(2, width))
    permutation = (choice, 1 - choice) + remaining
    return permutation, cap, g, threatened, tuple(boxes)


X = ((0, 1), (1,))
SQUARE = ((0, 0, 1), (1,))
RECIPROCAL = ((1,), (1, -1))


def decode(index):
    if index < 3:
        return (X, SQUARE, RECIPROCAL)[index]
    if index == 3:
        return None
    bits = bin(index - 3)[3:]
    if not bits or bits[-1] != "0":
        return None
    codes = [len(run) for run in bits[:-1].split("0")]
    length = codes[0] + 1
    if not 0 < length < len(codes) - 1:
        return None
    values = [t // 2 if t % 2 == 0 else -(t + 1) // 2 for t in codes[1:]]
    p, q = tuple(values[:length]), tuple(values[length:])
    if not any(q) or not any(derivative_numerator(p, q)):
        return None
    return p, q


def encode(p, q):
    def unary(t):
        return "1" * t + "0"

    parts = [unary(len(p) - 1)]
    parts.extend(unary(2 * c if c >= 0 else -2 * c - 1) for c in (*p, *q))
    return 3 + int("1" + "".join(parts), 2)


def reservations(r, count):
    for j in range(r):
        s = j + 1
        index = (s & -s).bit_length() - 1
        yield j * count // r, index


def stream(reference, locks=None):
    """Yield labels at the positive odd slots, starting at slot 1."""
    if locks is None:
        locks = {}
    past = [0]
    prefix = weight(1)
    yield 0
    r = 1
    while True:
        n, _, width = reference["schedule"](r, True)
        count, remainder = divmod(n, width)
        reserved = dict(reservations(r, count)) if r >= 216 else {}
        node = []
        for j in range(count):
            m = n + 2 * j * width
            expression = decode(reserved[j]) if j in reserved else None
            bounds = None
            if expression is not None:
                index = reserved[j]
                if index not in locks:
                    bounds = certify(expression, (prefix, prefix + tail(m)))
                    if bounds is not None:
                        locks[index] = (m, bounds)
                else:
                    _, bounds = locks[index]
            if width == 1:
                chosen = (0,)
            elif r == 2 and j == 0:
                chosen = (2, 1, 0)
            elif bounds is None:
                _, chosen = min(reference["scores"](r, True, past, node))
            else:
                chosen, *_ = guard(m, width, prefix, expression, bounds)
            node.append(chosen)
            prefix += weight(m + 2 * chosen.index(0))
            yield from chosen
        for block in node:
            past.extend(block)
        past.extend(range(remainder))
        if remainder:
            prefix += weight(n + 2 * count * width)
        yield from range(remainder)
        r += 1


def check(condition, error):
    if not condition:
        raise ArithmeticError(error)


def brute(lo, hi, cap):
    """Independent integer grid enumeration, for small finite controls only."""
    return {F(p, q) for q in range(1, cap + 1)
            for p in range(ceil(lo * q), floor(hi * q) + 1)}


def specimen(m, width, prefix, expression, force_other=False):
    I = prefix, prefix + tail(m)
    bounds = certify(expression, I)
    check(bounds is not None, "finite derivative certificate failed")
    chosen, cap, margin, z, boxes = guard(m, width, prefix, expression, bounds)
    # Reconstruct endpoint images by direct powers and slot-specific prefix sums.
    p, q = expression

    def value(x):
        return sum(a * x**i for i, a in enumerate(p)) / sum(b * x**j for j, b in enumerate(q))

    actual_boxes = []
    for winner in (0, 1):
        subtotal = prefix + F(2, (m + 2 * winner) * 3**(m + 2 * winner))
        t = m + 2 * width
        actual_boxes.append(tuple(sorted((value(subtotal), value(subtotal + F(9, 4 * t * 3**t))))))
    check(boxes == tuple(actual_boxes), "candidate endpoints disagree")
    left, right = sorted((value(I[0]), value(I[1])))
    check((2 * bounds[1] * weight(m)) * cap**2 <= 1 <
          (2 * bounds[1] * weight(m)) * (cap + 1)**2, "incorrect integer cap")
    check(brute(left - margin, right + margin, cap) == ({z} if z is not None else set()),
          "enlarged grid disagrees")
    index = chosen[0] ^ int(force_other)
    a, b = actual_boxes[index]
    check(not brute(a - margin, b + margin, cap), "selected image violates guard margin")
    print(f"image m={m} w={width} cap={cap} threat={z} branch={index}")


def old_prefix(t):
    # The pinned LS-44 labels are zero throughout the width-one shells.
    if not 1 <= t < 3**216:
        raise ValueError("outside the proved initial run")
    return sum((F(2, m * 3**m) for m in range(1, t + 1, 2)), F(0))


def replay():
    # Include a threat inside exactly one image box by centering X^2 there.
    # At m=5 the algebraic map is X^2 - (S+a_5)^2, written over Z.
    s = old_prefix(3)
    anchor = (s + weight(5))**2
    hit = ((-anchor.numerator, 0, anchor.denominator), (anchor.denominator,))
    specimen(5, 2, s, X)
    specimen(5, 3, s, SQUARE)
    specimen(5, 2, s, hit)
    specimen(5, 2, s, ((anchor.numerator, 0, -anchor.denominator), (anchor.denominator,)))
    specimen(5, 3, s, ((1,), (0, 1)))
    scaled = (tuple(10_000 * a for a in hit[0]), hit[1])
    wide = image(scaled, (s, s + tail(5)))
    input_cap = isqrt(floor(1 / (2 * weight(5))))
    bounds = certify(scaled, (s, s + tail(5)))
    check(bounds is not None, "scaled derivative certificate failed")
    _, correct_cap, _, _, _ = guard(5, 2, s, scaled, bounds)
    check(len(brute(*wide, input_cap)) > 1 and correct_cap < input_cap, "input-scale cap control failed")
    print(f"scaled control input-cap={input_cap} image-cap={correct_cap}")
    critical = ((0, -1, 1), (1,))
    pole = ((1,), (-1, 2))
    failed = (F(2, 5), F(3, 5))
    later = (F(7, 12), F(3, 5))
    for expr in (critical, pole):
        check(certify(expr, failed) is None, "accepted undecided interval")
        check(certify(expr, later) is not None, "failed after shrinkage")
    for expr in (((0,), (1,)), ((1, 1), (1, 1)), ((1,), (0,))):
        check(certify(expr, failed) is None, "accepted constant or invalid expression")
    check(F(0) == simplest(F(-1, 3), F(0)), "lost closed integer endpoint")
    for a in range(-11, 12):
        for b in range(a, 12):
            lo, hi = F(a, 11), F(b, 11)
            z = simplest(lo, hi)
            expected = min(f.denominator for f in brute(lo, hi, 11))
            check(lo <= z <= hi and z.denominator == expected, "minimum denominator disagrees")
    print("closed-grid intervals=276 critical=skip/pass pole=skip/pass invalid=3")
    for p, q in (SQUARE, pole, ((0, 4, 0, -1), (2, -3, 1))):
        check(decode(encode(p, q)) == (p, q), "code failed round trip")
    seed = {"schedule": lambda r, _: (3**r, 3, 3 if r == 2 else 1)}
    labels = tuple(islice(stream(seed), 7))
    check(labels == (0, 0, 0, 0, 2, 1, 0), "initial slots disagree")
    print("new slots 1..13 odd=" + ",".join(map(str, labels)))
    for r in (216, 217, 728, 729):
        n = 3**r
        width = 2 if r < 729 else 3
        count = n // width
        points = list(reservations(r, count))
        check(len(dict(points)) == r, "reservation collision")
        for j, (rank, i) in enumerate(points):
            check(rank * r <= j * count < (rank + 1) * r and
                  (j + 1) % 2**(i + 1) == 2**i, "reservation mesh disagrees")
        for i in range(3):
            starts = [n + 2 * width * rank for rank, k in points if k == i]
            check(all(r * y <= (r + 6 * 2**(i + 1)) * x for x, y in zip(starts, starts[1:])),
                  "within-shell spacing disagrees")
            next_width = 2 if r + 1 < 729 else 3
            next_rank = (2**i - 1) * (3 * n // next_width) // (r + 1)
            next_start = 3 * n + 2 * next_width * next_rank
            check(r * next_start <= (r + 6 * 2**(i + 1)) * starts[-1], "shell join disagrees")
    print("mesh shells=216,217,728,729 built-in expressions=3")
    coarse = old_prefix(5), old_prefix(5) + tail(7)
    fine = old_prefix(7), old_prefix(7) + tail(9)
    check(brute(*coarse, 101) == {F(70, 101)} and not brute(*fine, 101), "old grid control disagrees")
    limit = 101
    t = 1
    while 3**t < 128 * limit**2:
        t += 2
    s = old_prefix(t)
    margin = F(1, 128 * limit**2)
    check(not brute(s - margin, s + tail(t + 2) + margin, limit), "old enlarged grid disagrees")
    print(f"old LS-44 cut=5 survives=70/101 cut=7 excluded batch=1..{limit} cut={t}")


if __name__ == "__main__":
    if argv[1:] == ["--check"]:
        replay()
    elif argv[1:] == ["--reject"]:
        s = old_prefix(3)
        anchor = (s + weight(5))**2
        hit = ((-anchor.numerator, 0, anchor.denominator), (anchor.denominator,))
        try:
            specimen(5, 2, s, hit, force_other=True)
        except ArithmeticError as error:
            raise SystemExit(str(error))
        raise SystemExit(0)
    else:
        slot = int(argv[1])
        if slot < 1 or slot % 2 == 0:
            raise SystemExit("slot must be positive and odd")
        source = Path(__file__).resolve().parents[2] / "phase86/Selection/Early/selector.py"
        print(*islice(stream(run_path(str(source))), (slot + 1) // 2))
