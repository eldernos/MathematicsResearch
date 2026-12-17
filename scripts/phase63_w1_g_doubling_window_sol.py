"""Exact finite checks for the Phase 63 doubling-window paper proof."""

import ast
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError(f"forbidden AST node: {type(node).__name__}")
        if isinstance(node, ast.Constant) and type(node.value) not in {
            int, bool, str, bytes, type(None),
        }:
            raise ValueError("forbidden literal type")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise ValueError(f"forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            raise ValueError(f"forbidden attribute: {node.attr}")
        if isinstance(node, ast.alias) and (
            node.name in forbidden or node.asname in forbidden
        ):
            raise ValueError("forbidden imported name")


def check_audit():
    source = Path(__file__).read_bytes()
    require(bytes([13]) not in source, "source contains CR")
    audit(source)
    audit("x = Fraction(1, 3); y = 5 // 2; label = 'float'")
    fixtures = (
        "x = float(1)", "x = complex(1)", "x = 1.25", "x = 1j",
        "x = 1 / 2", "x /= 2", "assert x", "eval('1')", "exec('x = 1')",
        "x = builtins.float(1)", "from builtins import eval as call",
    )
    for fixture in fixtures:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError(f"AST audit accepted {fixture}")
    try:
        require(False, "failure path sentinel")
    except ValueError as error:
        require(str(error) == "failure path sentinel", "wrong failure")
    else:
        raise ValueError("disabled failure path")
    return len(fixtures)


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def nearest(value):
    return floor(value + Fraction(1, 2))


def dist_int(value):
    return abs(value - nearest(value))


def radix_power(base, exponent):
    return Fraction(base) ** exponent


def orbit(base, x, start, size):
    point = (x * base**start) % 1
    points = []
    for _ in range(size):
        points.append(point)
        point = (base * point) % 1
    return points


def linear_deficit(points):
    """Use the left and right values of the signed empirical primitive."""
    size = len(points)
    values = [Fraction(0)]
    for point in sorted(set(points)):
        left = sum(value < point for value in points) - size * point
        values.extend((left, left + points.count(point)))
    return size - (max(values) - min(values))


def arc_minimizers(points):
    """Enumerate closed directed arcs with endpoints at sample atoms."""
    size = len(points)
    best = Fraction(size)
    witnesses = []
    for start in sorted(set(points)):
        lifts = [(point - start) % 1 for point in points]
        for length in sorted(set(lifts)):
            hits = tuple(i for i, lift in enumerate(lifts) if lift <= length)
            cost = size - len(hits) + size * length
            if cost < best:
                best = cost
                witnesses = []
            if cost == best:
                witnesses.append((start, length, hits))
    require(bool(witnesses), "no arc minimizer")
    return best, witnesses


def check_half_open_complement(points, start, length):
    count = sum((point - start) % 1 < length for point in points)
    other_start = (start + length) % 1
    other = sum((point - other_start) % 1 < 1 - length for point in points)
    require(count + other == len(points), "half-open complement lost an atom")
    require(
        count - len(points) * length == -(other - len(points) * (1 - length)),
        "complement changed absolute discrepancy",
    )


def check_window(base, x, start, size, rho=Fraction(1)):
    points = orbit(base, x, start, size)
    w, witnesses = arc_minimizers(points)
    require(w == linear_deficit(points), "linear and circular deficits differ")
    num, den = rho.numerator, rho.denominator
    for h in range(size):
        delta = dist_int((base - 1) * x * base ** (start + h))
        span = Fraction(base ** (size - 1 - h) - 1, base - 1) * delta
        require(w <= h + size * span, "finite tail-span estimate")
        if size == start:
            a = base ** (start + h) * delta
            require(w <= h + size * a * radix_power(base, -2 * h), "tail")
        # Take a denominator-th power to check a normalized real-power bound.
        a_to_den = delta**den * radix_power(base, num * (start + h))
        if w > h:
            normalized = a_to_den * radix_power(
                base, den * size - num * start - (num + den) * h,
            )
            require(
                ((w - h) * Fraction(base * (base - 1), size))**den
                <= normalized,
                "proportional tail bound",
            )

    original = sharpened = 0
    for arc_start, length, hits in witnesses:
        if length:
            check_half_open_complement(points, arc_start, length)
        misses = size - len(hits)
        if 2 * misses >= size - 1:
            continue
        h = hits[0]
        r = size - 1 - hits[-1]
        gap = max(j - i for i, j in zip(hits, hits[1:]))
        require(gap <= misses - h - r + 1, "gap exceeds interior misses")
        proposed = (base ** (misses + 1) + 1) * base * length < 1
        suffices = Fraction(base ** (gap + 1) - 1, base - 1) * length < 1
        require(not proposed or suffices, "proposed guard is too weak")
        delta = dist_int((base - 1) * x * base ** (start + h))
        if proposed:
            require(delta <= radix_power(base, 2 - size + h + r) * length,
                    "original arc estimate")
            if size == start:
                a = base ** (start + h) * delta
                require(a <= base ** (2 + misses + h) * length,
                        "proposed centered inequality after cancellation")
            original += 1
        if suffices:
            require(
                delta * (base ** (hits[-1] - h) - 1) <= (base - 1) * length,
                "sharp first-to-last span",
            )
            normalized = delta**den * radix_power(base, num * (start + h))
            exponent = 2 * den + num * start - den * size + (num + den) * misses
            require(normalized <= length**den * radix_power(base, exponent),
                    "proportional arc bound")
            sharpened += 1
    return original, sharpened


def check_edges():
    for points, expected in (
        ([Fraction(0)], Fraction(0)),
        ([Fraction(0)] * 5, Fraction(0)),
        ([Fraction(1, 4)] * 2 + [Fraction(3, 4)], Fraction(1)),
        ([Fraction(0), Fraction(1, 2)], Fraction(1)),
        ([Fraction(1, 16), Fraction(11, 16)], Fraction(3, 4)),
        ([Fraction(0), Fraction(1, 32), Fraction(31, 32)] * 2, Fraction(3, 8)),
    ):
        best, _ = arc_minimizers(points)
        require(best == linear_deficit(points) == expected, "hand-computed sample")
        for start in points:
            for stop in points:
                check_half_open_complement(points, start, (stop - start) % 1)
            check_half_open_complement(points, start, 1)

    wrap_points = orbit(3, Fraction(11, 144), 2, 2)
    value, witnesses = arc_minimizers(wrap_points)
    require(value == Fraction(3, 4), "wrapping orbit deficit")
    require(all(a + length >= 1 for a, length, _ in witnesses),
            "wrapping orbit fixture lost its crossing")
    # Equality in either sharpened guard can fail, even on minimizing arcs.
    points = orbit(2, Fraction(1, 3), 0, 3)
    value, witnesses = arc_minimizers(points)
    require(value == 1 and (Fraction(1, 3), 0, (0, 2)) in witnesses,
            "adjacency boundary fixture")
    require((Fraction(1, 3), Fraction(1, 3), (0, 1, 2)) in witnesses,
            "strict no-wrap boundary fixture")
    require(dist_int(Fraction(1, 3)) * (2**2 - 1) > Fraction(1, 3),
            "guard equality fails to produce a counterexample")
    for x in (Fraction(0), Fraction(-7, 8), Fraction(5, 8)):
        require(linear_deficit(orbit(2, x, 4, 4)) == 0, "terminating orbit")
        require(dist_int(16 * x) == 0, "terminating orbit distance")
    require(linear_deficit(orbit(2, Fraction(1, 3), 4, 4)) == Fraction(4, 3),
            "periodic nonfixed control")
    require(dist_int(Fraction(-3, 2)) == Fraction(1, 2), "nearest tie")


def check_doubling():
    windows = original = sharpened = 0
    for base in range(2, 7):
        grid = {Fraction(p, q) for q in range(1, 18) for p in range(q)}
        for size in range(1, 11):
            tiny = Fraction(1, (base - 1) * base ** (2 * size + 5))
            fixed = Fraction(1, base - 1)
            controls = {fixed + tiny, fixed - tiny, -tiny, tiny}
            for x in sorted(grid | controls):
                first, second = check_window(base, x, size, size)
                windows += 1
                original += first
                sharpened += second
    require(original > 0 and sharpened > original, "no strict-guard coverage")
    return windows, original, sharpened


def e_enclosure(order):
    term = total = Fraction(1)
    for index in range(1, order + 1):
        term *= Fraction(1, index)
        total += term
    return total, total + term * Fraction(1, order)


def distance_enclosure(low, high):
    integer = nearest(low)
    require(integer == nearest(high), "nearest-integer cell split")
    bottom = 0 if low <= integer <= high else min(abs(low - integer), abs(high - integer))
    return bottom, max(abs(low - integer), abs(high - integer))


def check_euler():
    low, high = e_enclosure(180)
    require(Fraction(27, 10) < low < high < Fraction(11, 4), "e bracket")
    positive = negative = windows = 0
    for i, j in ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 2)):
        base = 2**i * 3**j
        for a, c, d in ((1, 0, 1), (2, -3, 5), (-5, 7, 3), (7, 3, 2)):
            s = abs(a) * (base - 1)
            left, right = sorted(((a * low + c) * Fraction(1, d),
                                  (a * high + c) * Fraction(1, d)))
            for p in range(1, 25):
                q = s * 2 ** (i * p) * 3 ** (j * p)
                require(q == s * base**p, "smooth denominator identity")
                e_min, e_max = distance_enclosure(q * low, q * high)
                m = (base - 1) * base**p
                distance_enclosure(m * left, m * right)
                # On fixed nearest-integer cells, the difference of two
                # affine absolute values can turn only at a zero.
                numerator = nearest(m * left)
                knots = {
                    low, high, Fraction(nearest(q * low), q),
                    Fraction(d * numerator - c * m, a * m),
                }
                for value in sorted(v for v in knots if low <= v <= high):
                    y = (a * value + c) * Fraction(1, d)
                    require(d * dist_int(m * y) >= dist_int(q * value),
                            "Euler affine transfer")
                if q * e_min > Fraction(5, 2):
                    positive += 1
                elif q * e_max < Fraction(5, 2):
                    negative += 1
                else:
                    raise ValueError("Euler floor threshold is undecided")

            for size in (3, 8, 16, 24):
                # The orbit representatives and their cyclic ordering are
                # fixed across the bracket. Each arc cost is affine in e.
                scale = [base**p for p in range(size, 2 * size)]
                require(all(floor(left * k) == floor(right * k) for k in scale),
                        "Euler orbit enclosure crosses an integer")
                left_points = orbit(base, left, size, size)
                right_points = orbit(base, right, size, size)
                order_left = sorted(range(size), key=left_points.__getitem__)
                order_right = sorted(range(size), key=right_points.__getitem__)
                require(order_left == order_right and len(set(left_points)) == size
                        and len(set(right_points)) == size, "Euler arc order changes")
                midpoint = (left + right) * Fraction(1, 2)
                mid_points = orbit(base, midpoint, size, size)
                require(all(2 * y == l + r for l, y, r in
                            zip(left_points, mid_points, right_points)), "orbit affine")
                w_left = linear_deficit(left_points)
                w_right = linear_deficit(right_points)
                w_mid = linear_deficit(mid_points)
                require(2 * w_mid >= w_left + w_right, "Euler deficit concavity")
                check_window(base, midpoint, size, size)
                windows += 1
    require(positive > 0 and negative > 0, "Euler cutoff edge coverage")
    require(10 % 5 == 0 and 2**8 * 3**8 % 5 != 0, "decimal prime exclusion")
    return positive, negative, windows


def check_proportional():
    windows = clocks = ample = 0
    windows_by_ratio = (
        (Fraction(1), Fraction(3, 2)), (Fraction(1), Fraction(5, 2)),
        (Fraction(2, 3), Fraction(7, 6)), (Fraction(5, 2), Fraction(4)),
        (Fraction(4), Fraction(5)),
    )
    for alpha, beta in windows_by_ratio:
        rho = (beta - alpha) * alpha**-1
        for horizon in range(3, 17):
            left, right = ceil(alpha * horizon), ceil(beta * horizon)
            size = right - left
            if size <= 0:
                continue
            mismatch = rho * left - size
            require(-1 < mismatch < rho + 1, "proportional endpoint rounding")
            for base in (2, 3, 6):
                tiny = Fraction(1, (base - 1) * base ** (right + 7))
                for x in (Fraction(2, 13), Fraction(-7, 22), tiny, -tiny):
                    _, sharp = check_window(base, x, left, size, rho)
                    ample += sharp
                    windows += 1
        for p in range(12, 90):
            for h0 in range(5):
                horizon = floor(Fraction(p - h0) * alpha**-1)
                if horizon <= 0:
                    continue
                left = ceil(alpha * horizon)
                require(h0 <= p - left < h0 + alpha, "missed start rounding")
                clocks += 1
    require(ample > 0, "proportional rigidity untested")
    return windows, clocks, ample


def main():
    negatives = check_audit()
    check_edges()
    windows, original, sharpened = check_doubling()
    above, below, e_windows = check_euler()
    proportional, clocks, rigidity = check_proportional()
    print(f"AST negatives {negatives}; failure path active")
    print("Exact linear, wrapping, repeated, terminating, periodic and guard edges passed")
    print(f"Doubling windows {windows}; original witnesses {original}; sharper witnesses {sharpened}")
    print(f"Euler denominator enclosures above floor {above}, below {below}; affine windows {e_windows}")
    print(f"Proportional windows {proportional}; rounding tests {clocks}; rigid witnesses {rigidity}")


if __name__ == "__main__":
    main()
