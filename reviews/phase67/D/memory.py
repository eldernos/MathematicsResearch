"""Independent finite tests of the hidden-state construction in proof.md §4.
No finite depth is used as a substitute for the analytic argument.
"""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

counts = Counter()


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
    counts[label] += 1


def norm(row):
    return tuple(Q(v, sum(row)) for v in row)


def example(z, h, length):
    # Relative pair weights from uniform and maximal-contrast data.
    endpoint = ((10, 5, 11, 6), (5, 4+h, 7-h, 0),
                (14, 4, 8, 6), (3, 3-h, 6+h, 4))
    pair = [[6*(1-z)+z*v for v in row] for row in endpoint]
    theta = (z/(6-z))**2
    b, r = pair[2][0], pair[0][0]
    # -1 represents infinite persistence. Geometric sum in closed form.
    beta = theta*Q(8, 7)*(1 if length < 0 else 1-Q(1, 8)**length)
    w = 6*r/(8-beta)
    u = beta*w
    delta = u/(8*b)
    slow = norm((3, 3-z, 3+z, 3))
    fast = (Q(1, 8), slow[1]+Q(1, 8), slow[2], slow[3])
    b0, b1, b2, b3 = norm((3+8*z, 3+z, 3+7*z, 3))
    rows = {"C": slow, "A": slow, "B": (b0+delta, b1-delta, b2, b3)}
    mass = {"C": 18-r, "A": r-u, "B": b}
    for j in (1, 2, 3):
        rows[str(j)] = norm(pair[j])
        mass[str(j)] = sum(pair[j])
    extra = [-1] if length < 0 else range(1, length+1)
    for j in extra:
        rows[j] = fast
        mass[j] = u if j < 0 else w*theta*Q(1, 8)**(length-j)
    check(sum(mass.values()) == 96 and min(mass.values()) > 0, "positive mass")
    check(0 <= delta <= z*z/200 and u <= theta*r, "perturbation")
    for row in rows.values():
        check(sum(row) == 1 and min(row) >= 0 and max(row) < Q(1, 2), "row")

    def next_zero(i):
        if i in ("C", "B") and length:
            return {"A": 1-theta, length: theta}
        if isinstance(i, int):
            dest = -1 if i < 0 else ("A" if i == 1 else i-1)
        elif i in ("1", "3"):
            dest = "C"
        elif i == "2":
            dest = "B"
        else:
            dest = "A"
        return {dest: Q(1)}

    def advance(law, digit):
        if digit:
            total = sum(v*rows[i][digit] for i, v in law.items())
            return {str(digit): total}
        out = Counter()
        for i, v in law.items():
            for j, p in next_zero(i).items():
                out[j] += v*rows[i][0]*p
        return out

    after = [advance(mass, d) for d in range(4)]
    for i, v in mass.items():
        check(v == sum(a.get(i, 0) for a in after), "hidden balance")
    for i, j in product(range(4), repeat=2):
        check(sum(advance(after[i], j).values()) == pair[i][j], "pairs")
    run = after[0]
    for k in range(1, 13):
        longer = advance(run, 0)
        diff = 4*sum(longer.values())-sum(run.values())
        if k == 1:
            check(diff > 0, "one-step continuation")
        elif length < 0 or k < length+2:
            check(diff < 0, "short continuation")
        else:
            check(diff == 0, "stable continuation")
        run = longer

    # Independently accumulate all depth-five interval endpoints by
    # propagating unnormalized hidden-state vectors in digit order.
    layer = [mass]
    for _ in range(5):
        layer = [advance(law, digit) for law in layer for digit in range(4)]
    cumulative = Q(0)
    for j, law in enumerate(layer):
        check(0 <= cumulative/96 - Q(j, 1024) <= z/12, "grid")
        cumulative += sum(law.values())
    check(cumulative == 96, "total")


if __name__ == "__main__":
    for args in product((Q(1, 100), Q(1, 2), Q(1)),
                        (Q(0), Q(2, 3)), (0, 1, 2, 5, -1)):
        example(*args)
    check(counts["grid"] == 30720 and counts["pairs"] == 480, "coverage")
    for name, count in sorted(counts.items()):
        print(name, count)
    print("PASS")
