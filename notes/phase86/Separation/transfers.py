"""Exact finite controls for Transfers.md. No stage optimizer is run."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def weight(m):
    return F(2, m * 3**m)


def tail(m):
    return F(1, (m + 1) * 3**m)


def reciprocal_floors(lo, hi):
    return 10**41 // hi, 10**41 // lo


def prefixes():
    width = 1
    births = {}
    for r in range(1, 217):
        width = max(width, r // r.bit_length().bit_length())
        for name, w in (("Wide", width), ("WideFast", max(1, r // 96))):
            if w > 1:
                births.setdefault(name, r)
    check(births == {"Wide": 4, "WideFast": 192}, "width two")
    early = dict(zip(range(9, 27, 2), map(int, "012120102"), strict=True))
    for name, labels in (("Seed", {3: 1, 5: 2}), ("Early", early),
                         ("Wide", {83: 1}), ("WideFast", {})):
        last = 83 if name == "Wide" else 101
        sums = [sum((weight(m) for m in range(1, last + 1, 2)
                     if labels.get(m, 0) == i), F()) for i in range(3)]
        check(sum(sums) == sum(map(weight, range(1, last + 1, 2))), "all labels")
        lo, hi = sums[0], sums[0] + tail(last)
        if name == "Wide":
            # A geometric odd-slot bound still straddles a boundary.
            a, b = reciprocal_floors(lo, lo + F(1, 4 * 85 * 3**83))
            check(b == a + 1, "need a second block")
            lo, hi = lo + weight(87), lo + weight(85) + tail(87)
        left, right = reciprocal_floors(lo, hi)
        check(left == right, name)
        print(name, left)


def charts():
    delta = (-weight(3) - weight(5), weight(3), weight(5))
    check(tuple(1215 * x for x in delta) == (-32, 30, 2), "Seed")
    for row in product(range(-2, 3), repeat=3):
        move = sum(x * y for x, y in zip(row, delta))
        check(1215 * move == 30 * (row[1] - row[0]) + 2 * (row[2] - row[0]),
              "direction")
        check(abs(1215 * move) <= 128, "height")
        if len(set(row)) == 1:
            check(move == 0, "constant")
    # Test a nonzero anchor with difference (2,-2), projecting to row 1.
    for z, t in product((F(1, 2), F(2, 3)), (F(0), F(1, 9))):
        x, y = z + 2*t, -2*t
        check(y == z - x and x + y - z == 0, "projection pole")
        check((x + delta[1]) + (y - delta[1]) == z, "translation")
        check((x + delta[1]) + y != z, "off-chart shift")
        check((x + delta[1])**2 - x**2 != delta[1]**2, "nonlinear")
    print("125 Seed rows, complementary pole and off-chart control")


def subset_weights():
    # Scaled root lists of x(x^2-1) and (x^2+1)^2 (imaginary units).
    for roots, u, v in (((0, 1, -1), 3, 2), ((1, -1, 1, -1), 1, -1)):
        weights = [u**k * (-v)**(len(roots)-k)
                   for k in range(len(roots)+1)
                   for subset in combinations(roots, k) if sum(subset) == 0]
        c0 = sum(weights)
        check(len(weights) > 1 and c0 != 0, "collisions")
        if v > 0:
            check(c0 % u == (-v)**len(roots) % u, "empty residue")
        else:
            check(min(weights) == 1, "positive coefficients")
        print("zero subset coefficient", c0)


def coverage():
    for w in range(1, 257):
        for d in range(1, isqrt(w)+1):
            check(comb(w, d) <= w**d <= 2**(16*w), "exceptions")
    w = 96 * 2**40
    n = w // isqrt(96*w)
    check(n == 2**20 and n // 4 > 2**16, "all allowed moduli")
    print("WideFast minimum residue size", n)


def cutoff():
    # d=A=D=H=1, I=1, rational coefficients, ordinary ternary source.
    # Polynomial x+1, denominator one, cutoff zero. No endpoint.
    def unary(k):
        return "1" * k + "0"

    one = unary(2) + unary(0)
    code = unary(0) + unary(2) + one + unary(2) + unary(1)
    code += unary(1) + one + unary(0)
    c = 1 + 2 * (2 + 1 + 1 + 2)
    ell = 1 + 2*c + 1
    check(len(code) == 20 and len(code) <= ell, "unary template")
    check(len(unary(1) + unary(0) + unary(3)) == 7, "L header")
    q, b, g, y, G, U = 3, 2, 4, 1, 32, 32
    P, T, D, B = 2*q + 1, 16, 2*G, 3
    mesh = 10**7 * q**6 * (b+4) * (1+D+4*y) * 17
    z = 10 + 8*q + 2 + 2*mesh + P*(768*D*q**3 + 1+B)
    z += P*(8*(G*T*q**2+1+U*T**2*q**3) + 8*G*T*q**2*(q+1) + 20)
    w = (6*b*g*z)**2
    check(w >= 3 and F(z, isqrt(w)) == F(1, 6*b*g), "shell error")
    # Compare with 2^(2^J*) without constructing the double power.
    check(max(256, 96, 2**(ell+1), 4*U*(T+1), (192*w)**2).bit_length()
          <= 2**(64**3), "budget dominance")
    print("linear code, cap, mesh, Z", len(code), ell, mesh, z)


if __name__ == "__main__":
    prefixes()
    charts()
    subset_weights()
    coverage()
    cutoff()
