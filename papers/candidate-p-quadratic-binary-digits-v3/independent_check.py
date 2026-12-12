"""Finite exact checks of the Phase 55 digit and range transfers and true supports.

Run with python3 -I -B or python3 -I -B -O. No project files or imports are
needed. The two full Fourier row replays have separate commands in VERIFICATION.md.
"""

import ast
from fractions import Fraction
from math import isqrt
from pathlib import Path


def require(predicate, message):
    if not predicate:
        raise ValueError(message)


def audit_source(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("assertion or true division")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "pow"}:
            raise ValueError("inexact or unchecked operation")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            if not (isinstance(exponent, ast.Constant) and type(exponent.value) is int
                    and exponent.value >= 0):
                raise ValueError("unbounded exponent")


def transfers():
    mass = Fraction(585561, 500000)
    earlier = Fraction(117107, 100000)
    digit_squared = 2 * mass
    require(mass > earlier > Fraction(23, 20), "order of certificates")
    require(digit_squared == Fraction(585561, 500 ** 2), "digit normalization")
    require(Fraction(1530439, 1000000) ** 2 < digit_squared
            < Fraction(1530440, 1000000) ** 2, "six-place bracket")
    require(digit_squared * Fraction(250000, 585561) == 1, "quadratic range")
    require(6 * Fraction(289, 250) * Fraction(125, 867) == 1, "cubic range")
    require(24 * earlier * Fraction(25000, 702642) == 1, "quartic range")
    require(2 * Fraction(23, 20) * Fraction(10, 23) == 1, "compact transfer")
    require(Fraction(227, 200) * Fraction(200, 227) == 1, "uniform multiplier")


def root_floor(scale, linear, constant, orientation=1):
    """floor(scale * y) for the chosen irrational root of y² + By + C."""
    discriminant = linear ** 2 - 4 * constant
    radical = isqrt(discriminant * scale ** 2)
    signed_floor = radical if orientation == 1 else -radical - 1
    value = (-linear * scale + signed_floor) // 2
    left = value ** 2 + linear * scale * value + constant * scale ** 2
    right = left + 2 * value + 1 + linear * scale
    require(orientation * left < 0 < orientation * right, "quadratic floor bracket")
    return value


def binary_support(linear, constant, orientation):
    bits = 256
    prefix = root_floor(1 << bits, linear, constant, orientation)
    support = [i for i in range(1, bits + 1) if (prefix >> (bits - i)) & 1]
    occupied = set(support)
    carry = [-constant]
    for n in range(1, 181):
        pairs = sum(n - i in occupied for i in support if i < n)
        carry.append(2 * carry[-1] - pairs - linear * (n in occupied))

    holes = 0
    for m in range(1, 91):
        d = 1 << m
        full = prefix >> (bits - 2 * m)
        old, new = divmod(full, d)
        fibers = [0] * (m + 1)
        mixed_integer = 0
        for i in support:
            if i > m:
                break
            for k in support:
                if m < k <= 2 * m:
                    h = i + k - 2 * m
                    if h > 0:
                        fibers[h] += 1
                    else:
                        mixed_integer += 1 << (-h)
        weighted = sum(fibers[h] << (m - h) for h in range(1, m + 1))
        require(old * new == d * mixed_integer + weighted, "reflected product")

        # Multiply the signed identity by d and reduce y² modulo y²+By+C.
        # The coefficient of y and the remaining integer are checked separately.
        slope = linear * d + 2 * old
        require(-linear * d ** 3 - 2 * old * d ** 2 + slope * d ** 2 == 0,
                "linear term of signed identity")
        rhs = -constant * d ** 3 + d * old ** 2 - slope * full
        require(d * carry[2 * m] - 2 * weighted == rhs, "signed two-cut identity")

        if linear > 0 and carry[2 * m] == 2:
            gap1 = next(i - m for i in support if i > m)
            gap2 = next(i - 2 * m for i in support if i > 2 * m)
            window = min(2 * gap1 + 2, gap2 + 2)
            if window <= m:
                require(0 in fibers[1:window + 1], "occupied every reflected fiber")
                holes += 1
    return holes


def ternary_support(linear, constant):
    scales = [1]
    for _ in range(512):
        scales.append(scales[-1] * 3)
    floors = [root_floor(s, linear, constant) for s in scales]
    nearest = [(root_floor(2 * s, linear, constant) + 1) // 2 for s in scales]
    ordinary = [0] + [v - 3 * u for u, v in zip(floors, floors[1:])]
    balanced = [0] + [v - 3 * u for u, v in zip(nearest, nearest[1:])]
    require(set(balanced) <= {-1, 0, 1}, "balanced alphabet")
    require(all(e != 1 for e, t in zip(ordinary[1:], balanced[1:]) if t == 0),
            "zero balanced digit")
    nonzero = [i for i, value in enumerate(balanced) if value]
    for i, j in zip(nonzero, nonzero[1:]):
        require((ordinary[i] == 1) == (balanced[i] == balanced[j]), "sign equivalence")

    high = low = 0
    charged = set()
    delta = linear ** 2 - 4 * constant
    for i, j, k, last in zip(nonzero, nonzero[1:], nonzero[2:], nonzero[3:]):
        scale, value = scales[i], nearest[i]
        norm = value ** 2 + linear * scale * value + constant * scale ** 2
        magnitude = scales[j - i] * abs(norm)
        if (2 * magnitude) ** 2 >= (2 * scale + 1) ** 2 * delta:
            require(balanced[j] == balanced[k] and ordinary[j] == 1, "high norm band")
            charged.add(j)
            high += 1
        if (6 * magnitude) ** 2 <= (4 * scale - 3) ** 2 * delta:
            require(k == j + 1 and balanced[j] == -balanced[k] == -balanced[last]
                    and ordinary[k] == 1, "low norm band")
            charged.add(k)
            low += 1
    require(2 * len(charged) >= high + low, "two-to-one charging")
    return len(nonzero) - 3, high, low, len(charged)


def main():
    audit_source(Path(__file__).read_text(encoding="utf-8"))
    for invalid in ("v = 1/2", "v /= 2", "assert True", "v = 0.5", "v = 1j",
                    "v = 2 ** -1", "v = 2 ** e", "v = float(1)"):
        try:
            audit_source(invalid)
        except ValueError:
            continue
        raise ValueError("source guard missed a negative control")
    transfers()
    roots = ((2, -1, 1), (1, -1, 1), (-4, 2, -1), (-3, 1, -1))
    holes = [binary_support(*root) for root in roots]
    require(holes == [2, 0, 0, 0], "positive-orientation hole counts")
    ternary = [ternary_support(0, -2), ternary_support(-1, -1)]
    require(ternary == [(338, 160, 61, 160), (353, 189, 55, 189)], "norm flag counts")
    print("Exact transfers: quadratic, cubic, quartic, uniform, compact.")
    print("Two-cut identity: 4 orientations x 90 cuts; positive hole witnesses:", holes[:2])
    print("Ternary windows (completed, high, low, distinct) for sqrt(2), phi:", ternary)


if __name__ == "__main__":
    main()
