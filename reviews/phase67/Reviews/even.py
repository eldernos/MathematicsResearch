"""Exact finite examples for even.md. Run with Python 3.10+ and no dependencies."""
from fractions import Fraction as Q


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def verify(rows, lower, upper, successor):
    checks = 0
    for i, row in rows.items():
        require(sum(row) == 1 and min(row) >= 0 and max(row) < 1, i)
        prefix = 0
        for j, v in enumerate(row):
            k = successor(i, j)
            for t in [0, 1]:
                x = Q(j + t, len(row))
                for sign, wall in [(1, lower), (-1, upper)]:
                    slope, offset = wall[k]
                    target, intercept = wall[i]
                    slack = sign * (prefix + v * (slope*t + offset) - target*x - intercept)
                    require(slack >= 0, i, j, t, sign, slack)
                    checks += 1
            prefix += v
    return checks


def four():
    pair = [[10, 5, 11, 6], [5, 4, 7, 0], [14, 4, 8, 6], [3, 3, 6, 4]]
    require(list(map(sum, pair)) == list(map(sum, zip(*pair))) == [32, 16, 32, 16])
    rows = {i: [Q(x, sum(r)) for x in r]
            for i, r in zip("G123AB", pair + [[3, 2, 4, 3], [11, 4, 10, 3]])}

    def successor(i, j):
        return str(j) if j else ("B" if i == "2" else "A")

    for i in range(4):
        for j in range(4):
            flow = sum(pair[k][i]*rows[successor(str(k), i)][j] for k in range(4))
            require(flow == pair[i][j], i, j, flow)
    lower = {"G": (Q(3, 4), 0), "A": (Q(4, 5), 0), "B": (1, 0), "1": (1, 0),
             "2": (1, 0), "3": (Q(4, 3), -Q(1, 3))}
    upper = {"G": (Q(3, 4), Q(1, 4)), "A": (1, 0), "B": (Q(3, 7), Q(4, 7)),
             "1": (Q(3, 2), 0), "2": (Q(3, 4), Q(1, 4)), "3": (1, 0)}
    return verify(rows, lower, upper, successor)


def larger(m, p, small):
    b = 2*m
    a, c = 1+p, 1-p
    w = dict(Z=a, E=a, O=c, L=c)
    types = ["Z" if small else "E", "O"] + ["E", "O"]*(m-2) + ["E", "L"]
    if small:
        h = Q(2, m-1)
        def build(weight, first, even, odd):
            d = [0, first] + [even, odd]*(m-1) + [0]
            return [weight + p*(y-x) for x, y in zip(d, d[1:])]
        V = dict(Z=build(a, 0, -Q(4, 3), 0), L=build(c, 0, -Q(4, 3), 0),
                 E=build(a, 1+h, h/3, 1), O=build(c, 1, h, 1+h))
        lower = dict(Z=(1/a, 0), E=(1/a, 0), O=(1, 0), L=(1/c, -p/c))
        upper = dict(Z=(1, 0), E=(1/a, p/a), O=(1/c, 0), L=(1, 0))
    else:
        V = dict(E=[2*a, p]+[1+3*p, c]*(m-2)+[3*p+c/m, 2*c-c/m],
                 O=[0, 2*c-p]+[c, c]*(m-2)+[1+c, 0],
                 L=[0, 2*c-p]+[c, c]*(m-2)+[1, c])
        lower = dict(E=(1/a, 0), O=(1/c, -p/c), L=(1/c, -p/c))
        upper = dict(E=(1/a, p/a), O=(Q(6, 5), 0), L=(1, 0))
    for j, k in enumerate(types):
        require(sum(V[i][j] for i in types) == b*w[k], m, p, j)
    rows = {i: [v/(b*w[i]) for v in row] for i, row in V.items()}
    return verify(rows, lower, upper, lambda i, j: types[j])


if __name__ == "__main__":
    print("Base 4 endpoint inequalities:", four())
    count = total = 0
    for m in range(3, 51):
        for small, start, end in [(True, Q(0), Q(1, 3)), (False, Q(1, 3), Q(m-1, 2*m-1))]:
            for t in [Q(0), Q(1, 3), Q(1, 2), Q(1)]:
                total += larger(m, start + (end-start)*t, small)
                count += 1
    print("Bases 6 through 100:", count, "examples,", total, "endpoint inequalities")
