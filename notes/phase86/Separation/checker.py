"""Exact finite controls for the LS-44 separation note. Run in isolation."""

from fractions import Fraction as Q
from itertools import combinations
from math import factorial, gcd
import sys


def require(condition):
    if not condition:
        raise ArithmeticError("failed separation control")


def product(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def congruence(s, roots, p):
    # Roots here are already scaled. Work with the polynomial in x.
    terms = [(sum(sub), (-1) ** (len(roots) - k) * 2**k)
             for k in range(len(roots) + 1) for sub in combinations(roots, k)]
    c0 = sum(c for a, c in terms if not a)
    a0 = 1
    f = [0] * (p - 1) + [s ** (p - 1)]
    for a, _ in terms:
        if a:
            a0 *= a
            for _ in range(p):
                f = product(f, [a, s])
    require(c0 % 2 and gcd(s * a0 * c0, p) == 1)
    # Independent direct derivative sum, in rational arithmetic.
    total = 0
    while f:
        for a, c in terms:
            value = 0
            for coeff in reversed(f):
                value = value * Q(-a, s) + coeff
            total += c * value
        f = [j * f[j] for j in range(1, len(f))]
    total /= factorial(p - 1)
    residue = c0 * s ** (p - 1) * a0**p % p
    require(total.denominator == 1 and total % p == residue != 0)
    print("scaled roots", roots, "s", s, "c0", c0, "p", p, "residue", residue)


def unary(n):
    return "1" * n + "0"


def encode(terms):
    return unary(len(terms)) + "".join(
        unary(2*a if a >= 0 else -2*a-1) + "".join(map(unary, powers))
        for a, powers in terms
    )


def cutoff():
    # d=D=H=A=I=1, J=2, b=2, g=4, Y=1. Integer eighth root is exact.
    c = 1 + 4 * (2 + 1 + 1 + 3)
    length = 2 * c + 1
    # All three allowed monomials for total degree 1, not the product z*x.
    poly = encode([(1, (0, 0)), (1, (0, 1)), (1, (1, 0))])
    unit = encode([(1, (0, 0))])
    require(len(poly) == 21 and len(unit) == 7)
    require(len(poly + unit + unary(0)) == 29 <= length)
    require(len(poly + poly + unary(2)) == 45 <= 2*c + 3)
    require(len(encode([(-1, (1, 0))])) < len(encode([(1, (1, 0))])))
    u = 2 * (18 + 36 * 17 + 6 * (3000 * 8 + 10))
    z = 12 + 1080 * 8 + 100 + 75 * u + 25 * 3 + 40 * (1 + 9 * 4 + 27 * 4)
    root = 32 * z
    k = root**8
    r = k**3
    w = k // 3
    require(r > 2 ** (length + 1) and w > 2 and k >= 48)
    # Restore the seven charges separately with rational upper bounds.
    require(w >= 3 * root**2 and (5 * u) <= (75 * u)**2)
    cost = (Q(2, r) + Q(10, r) + Q(1080 * 8 + 100 + 75 * u, root)
            + Q(5, root) + Q(40 * (1 + 9 * 4 + 27 * 4), k))
    require(cost < Q(1, 32) and Q(2, 16) + 3 * cost < Q(1, 4))
    print("length", length, "U", u, "Z", z, "r0", r, "B = 16*3^r0+2")


def arithmetic():
    # Every odd slot here precedes the first nonzero label.
    a = lambda m: Q(2, m * 3**m)
    x = sum(a(m) for m in range(1, 101, 2))
    tail = Q(1, 101 * 3**100)
    require(Q(2, 3) < x < x + tail < Q(7, 10))
    # Actual W0 quotient, beta=1 by the first term, P=1, Q=x.
    # Use the series through p+2 at the precision from section 4.
    t = 40
    p = t + 2 + (2 * 4 * 5).bit_length()
    y = sum(a(m) for m in range(1, p + 3, 2))
    estimate = Q(int(y * 2**(p + 1)), 2**(p + 1))
    require(0 <= x - estimate and x + tail - estimate < Q(1, 2**p))
    require(1 / estimate - 1 / (x + tail) < Q(1, 2**t))
    lo, hi = (1 / estimate + Q(sign, 2**t) for sign in (-1, 1))
    digits = int(lo * 10**10)
    require(digits == int(hi * 10**10) == 14426950408)
    print("1/W0 p", p, "floor(10^10/W0)", digits)
    n = 3**216
    require(n.bit_length() == 343 and 2 * (n + 2) + (n + 2).bit_length() < 3 * (n + 4))
    require(a(3) == Q(2, 81) and a(5) == Q(2, 1215))
    require(-a(3) - a(5) + Q(32, 1215) == 0)
    print("birth index", n, "seed deltas", -a(3) - a(5), a(3), a(5))


def quotient(num, den):
    if not any(den):
        raise ZeroDivisionError
    return num, den


def controls():
    # Coefficients ascending, with exact cancellation before zero test.
    x, one = [0, 1], [1]
    num = product(x, [1, 1])
    den = product([1, 1], x)
    top, bottom = quotient(num, den)
    require(top == bottom and any(bottom))
    zero = [a - b for a, b in zip(num, den)]
    try:
        quotient(one, zero)  # must fail before a surrounding power of zero
    except ZeroDivisionError:
        pass
    else:
        raise ArithmeticError("accepted pole")
    # In the formal coefficient variable z, the ratio reduces to z+1.
    top, bottom = quotient([-1, 0, 1], [-1, 1])
    require(product(bottom, [1, 1]) == top)
    require(product(one, x) == x != one)  # all labels return formal z
    # Nonzero restriction on x1+x2=z? Test both signs after substitution.
    for z in range(1, 9):
        for t in range(-8, 9):
            a, b = z - t, t
            require(a + b - z == 0 and a - b == z - 2*t)
    for h in range(8, 2049):
        require(Q(2, 3) * (h - 2) - 2 >= Q(h, 4) > Q(3 * h, 16))
    print("formal cancellation, pole, constant row, chart and run controls OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    cutoff()
    arithmetic()
    controls()
    congruence(2, (1, -1, 0), 9)
    congruence(3, (1, 1), 25)
