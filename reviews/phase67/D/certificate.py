"""Exact Phase 67 D certificate. Run python3 -I -B certificate.py, also with -O.

The finite assertion is the nonnegativity of 192 homogeneous cubics
coefficient by coefficient, plus the balance, range and reference checks
described in proof.md. The induction and interpretation are on paper.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

digits = range(4)
states = "G123AB"
ends = (F(0), F(1))
counts = Counter()


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
    counts[label] += 1


def rows(z, h):
    # G is the row after the initial 0 only. The first four rows
    # give the pair distribution after division by 96.
    return {
        "G": (6+4*z, 6-z, 6+5*z, 6),
        "1": (6-z, 6-2*z+h*z, 6+z-h*z, 6-6*z),
        "2": (6+8*z, 6-2*z, 6+2*z, 6),
        "3": (6-3*z, 6-3*z-h*z, 6+h*z, 6-2*z),
        "A": (3, 3-z, 3+z, 3),
        "B": (3+8*z, 3+z, 3+7*z, 3),
    }


def next_state(i, j):
    if j:
        return str(j)
    return "B" if i == "2" else "A"


def walls(i, x, z):
    # Return numerator, positive denominator. Index 0 lower, 1 upper.
    return {
        "G": ((3*x, 3+z), (3*x+z, 3+z)),
        "1": ((x, 1), (3*x, 3-z)),
        "2": ((x, 1), (3*x+z, 3+z)),
        "3": (((3+z)*x-z, 3), (x, 1)),
        "A": (((6-2*z)*x, 6-z), (x, 1)),
        "B": ((x, 1), (3*x+4*z, 3+4*z)),
    }[i]


def cleared(z, h, i, j, x, side):
    row = rows(z, h)[i]
    a, b = walls(i, (j+x)/4, z)[side]
    c, d = walls(next_state(i, j), x, z)[side]
    num = sum(row)*a*d - b*(sum(row[:j])*d + row[j]*c)
    return num if side else -num


def cubic(values):
    # Coefficients in (1-z)^3, z(1-z)^2, z^2(1-z), z^3.
    e, f, g, k = values
    a, b = 27*f-8*e-k, 27*g-e-8*k
    return e, (2*a-b)/6, (2*b-a)/6, k


def enclosure():
    grid = [F(k, 3) for k in range(4)]
    for args in product((F(0), F(2, 3)), states, digits, ends, range(2)):
        coeff = cubic([cleared(z, *args) for z in grid])
        check(coeff[0] == 0, "uniform contacts")
        for value in coeff:
            check(value >= 0, "coefficients")
            counts["strict coefficients"] += int(value > 0)
        for z in (F(1, 5), F(1, 2), F(4, 5)):
            reconstructed = sum(c*z**k*(1-z)**(3-k)
                                for k, c in enumerate(coeff))
            check(reconstructed == cleared(z, *args), "interpolation checks")
    check(counts["coefficients"] == 768, "coverage")


def law(z, h):
    r = rows(z, h)
    m = [r[i] for i in "G123"]
    w = [24+8*z, 24-8*z]*2
    check(sum(w) == 96 and w[0]-w[1] == 16*z, "marginal")
    for i in digits:
        check(sum(m[i]) == sum(row[i] for row in m) == w[i], "pair margins")
    for i, row in r.items():
        for j, entry in enumerate(row):
            check((entry == 0 if z == 1 and i == "1" and j == 3
                   else entry > 0) and 2*entry < sum(row), "entry")
    # Direct pair-to-pair flows, including the row of mass zero.
    for j, k in product(digits, repeat=2):
        total = F(0)
        for i in digits:
            row = r[next_state("G123"[i], j)]
            total += m[i][j]*F(row[k], sum(row))
        check(total == m[j][k], "pair balance")
    for i, x in product(states, ends):
        (a, b), (c, d) = walls(i, x, z)
        check(b > 0 and d > 0 and a <= x*b and x*d <= c, "diagonal")
    return m, w


def reference(z, h, depth=5):
    # Independent raw prefix products. Do not call next_state or walls.
    # Use endpoint interpolation of the raw rows, not rows(z,h).
    all_rows = [(10, 5, 11, 6), (5, 4+h, 7-h, 0),
                (14, 4, 8, 6), (3, 3-h, 6+h, 4),
                (3, 2, 4, 3), (11, 4, 10, 3)]
    data = [[F(6 if i < 4 else 3)*(1-z)+z*v for v in row]
            for i, row in enumerate(all_rows)]
    check(data == [list(rows(z, h)[i]) for i in states], "input cross-check")
    cumulative = F(0)
    for n, word in enumerate(product(digits, repeat=depth)):
        error = cumulative - F(n, 4**depth)
        check(0 <= error <= z/12, "reference grid")
        if n % (4**(depth-1)) == 0:
            check(error == (word[0] % 2)*z/12, "quarter contacts")
        mass = data[word[0]][word[1]] / 96
        for i, j, k in zip(word, word[1:], word[2:]):
            row = data[j if j else (5 if i == 2 else 4)]
            mass *= row[k]/sum(row)
        cumulative += mass
    check(cumulative == 1, "total")
    # Forget the extra memory while keeping the very same pair law.
    # Error excess above z/12 at the left endpoint .101 (base four).
    excess = data[1][0]*data[0][0]/(96*sum(data[0]))-F(1, 64)
    check(excess == z*(3-2*z)/(384*(3+z)) and (excess > 0) == (z > 0),
          "memory loss")


if __name__ == "__main__":
    enclosure()
    for z, h in product((F(0), F(1, 2), F(1)), (F(0), F(1, 3), F(2, 3))):
        law(z, h)
        reference(z, h)
    for name, count in sorted(counts.items()):
        print(name, count)
    print("PASS")
