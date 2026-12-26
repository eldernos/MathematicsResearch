"""Exact grid envelopes for ternary Champernowne. No generated input is trusted."""
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path
import sys


def require(test, name):
    if not test:
        raise ValueError(name)


@lru_cache(None)
def sample(k, j):
    """Exact p,q on the depth-k endpoint grid, scaled by 2D^2."""
    d = 3**k
    orbit = [(r, j*r % d) for r in (3**i for i in range(k))]
    p = q = 0

    def value(b):
        nonlocal p, q
        total = 0
        for r, u in orbit:
            s = b*r % d
            a = max(0, 3*s - d)
            h = d*(a + 2*min(a, j)) - 2*(d+j)*s
            tent = d*min(u, b) - u*b
            total += (h + 2*tent)//r
        p, q = max(p, total), max(q, -total)
        return total

    def visit(b, width, level, left, right):
        if width == 1:
            return
        # Discard only if neither sign can improve the grid record.
        if (4*max(left, right) + (6*level+9)*width*d <= 4*p and
                -4*min(left, right) + 15*width*d <= 4*q):
            return
        w = width//3
        x, y = value(b+w), value(b+2*w)
        visit(b, w, level+1, left, x)
        visit(b+w, w, level+1, x, y)
        visit(b+2*w, w, level+1, y, right)

    for seed in (309, 338, 115, 261, 347, 625, 666, 875):
        value(d*seed//1000)
    visit(0, d, 0, 0, 0)
    return p, q


def bands(k, j):
    """Closed-cell outer bounds in order star, extreme."""
    d = 3**k
    a, b = sample(k, j)
    c, e = sample(k, j+1)
    # Units of 1/(8D^2). Distance to nearest t vertex at most 1/(2D).
    drift = (4*k+6)*d
    pl = max(0, 4*min(a, c)-drift-12*d)
    ph = 4*max(a, c)+drift+(6*k+3+6)*d
    ql = max(0, 4*min(b, e)-drift-6*d)
    qh = 4*max(b, e)+drift+12*d
    if 3159*(j+1) <= 476*d:
        ph = 0
    lo, hi = 8*d*(d+j+1), 8*d*(d+j)
    return (Q(max(pl, ql), lo), Q(max(ph, qh), hi),
            Q(pl+ql, lo), Q(ph+qh, hi))


def locate(depth):
    todo = [0, 1]
    for k in range(1, depth+1):
        cells = {3*j+i: bands(k, 3*j+i) for j in set(todo) for i in range(3)}
        todo = []
        for a, b, opt in [(0, 1, min), (2, 3, min), (2, 3, max)]:
            l = opt(row[a] for row in cells.values())
            h = opt(row[b] for row in cells.values())
            keep = [j for j, row in cells.items() if row[a] <= h and row[b] >= l]
            todo.extend(keep)
            if k == depth:
                d = 3**k
                left, right = min(keep), max(keep)+1
                if a == 0:
                    label, low, high = "M_star", 14510, 14511
                    require(379*d < 1000*left and 1000*right < 380*d, label)
                elif opt == min:
                    label, low, high = "M_ext", 17388, 17389
                    require(1506*d < 10000*left and 3159*right < 476*d, label)
                else:
                    label, low, high = "U_ext", 49028, 49029
                    require(max(abs(Q(j, d)-Q(7, 8)) for j in (left, right))
                            < Q(1, 10**6), label)
                require(Q(low, 10**5) < l <= h < Q(high, 10**5), label)
                print(label, l, h, "cut hull", left, right, "/", d, "cells", len(keep))


def h(t, s):
    r = max(0, 3*s-1)
    return Q(r, 2)+min(t, r)-(1+t)*s


def partial(t, z, n):
    return sum((h(t, (r*z) % 1) + min((r*t) % 1, z) - ((r*t) % 1)*z)/Q(r)
               for r in (3**i for i in range(n)))


def signs():
    def tent(j, d):
        x = j % d
        return min(x, 2*(d-x))

    v = [2*j-729+2*sum(tent(j, 3**r) for r in range(1, 7))
         for j in range(366)]
    require(max(v[:110]) == v[109] == -13 and min(v[110:]) == v[110] == 1,
            "initial sign partition")
    w = [14*j-351+2*sum(tent(j, d) for d in (27, 9, 3)) for j in range(28)]
    require(max(w[:23]) == w[22] == -13 and min(w[23:]) == w[23] == 1,
            "repeating sign partition")
    require((109+Q(22, 26))/729 == Q(476, 3159), "fixed point")
    require(6*Q(1, 2048)+Q(3, 8*729) < (Q(1, 2)-Q(2, 2048))/81,
            "six sweeps")
    half = Q(1, 2)
    for z, target in [(half, Q(3, 8)), (Q(1, 3), -Q(1, 4))]:
        require(partial(half, z, 1)+Q(3, 2)*(partial(half, z, 2)-
                partial(half, z, 1)) == target, "half")
    blocks = [-partial(0, Q(j, 27), 3) for j in range(28)]
    require(max(blocks) == Q(21, 54) == -partial(0, Q(5, 13), 3), "block")
    require(max(blocks)*27/26 == Q(21, 52), "star maximum")
    print("onset 476/3159  vertices", len(v), len(w), "U_star 21/52")


def peak():
    t, z = Q(7, 8), Q(5, 8)
    vertices = sorted({z} | {(j+x)/3 for j in range(3)
                            for x in (Q(0), Q(1, 3), z, Q(1))})
    pair = {x: h(t, x)+h(t, (3*x) % 1)/3 for x in vertices}
    require(pair[z] == Q(5, 32) and max(v for x, v in pair.items() if x != z)
            == Q(1, 8), "pair maximum")
    require(partial(t, z, 2)*9/8 == Q(45, 128), "positive peak")
    d = 3**8

    def cost(j):
        v, s = 0, j
        for i in range(8):
            u = 7-2*(i % 2)
            r = max(0, 3*s-d)
            v = 3*v + 15*s-4*r-min(7*d, 8*r)-min(u*d, 8*j)+u*j
            s = 3*s % d
        return Q(3*v, 8*d*d)

    outside = max(cost(j) for j in range(d+1) if j <= d//3 or j >= 3*d//8)
    witness = cost(2278)
    require(witness == -partial(t, Q(2278, d), 8), "negative witness")
    error = Q(19, 2*10**6)+Q(3, 2*d)
    require(outside+error < witness-error, "negative endpoint localization")
    print("peak p 45/128  outside", outside, "witness", witness)


def cuts():
    # Compare exact shifts with the repeating ternary threshold .111...
    digits = []
    boundaries = [0]
    for m in range(1, 3**10+2):
        r, word = m, []
        while r:
            r, x = divmod(r, 3)
            word.append(x)
        digits.extend(reversed(word))
        boundaries.append(len(digits))
    for k in (5, 8, 10):
        d = 3**(k-1)
        m = d+d//2
        n = boundaries[m-1]
        require(n == k*m-(3*d-1)//2, "length")
        below, flag = 0, False
        for i in range(n-1, -1, -1):
            if digits[i] == 1:
                if i == n-1:
                    j = n
                    while digits[j] == 1:
                        j += 1
                    flag = digits[j] == 0
            else:
                flag = digits[i] == 0
            below += int(flag)
        signed = [Q(2*below-n, 2*d), Q(3*digits[:n].count(0)-n, 3*d)]
        for z, value in zip((Q(1, 2), Q(1, 3)), signed):
            model = partial(Q(m-d, d), z, k)
            require(abs(value-model)*d+Q(1, 2) < k*k+3*k, "finite cuts")
        require(signed[0] > 0 > signed[1], "digit signs")
        print("integer cut", k, m, n, *signed)

    # A nonzero partial integer at each width, full depth-three histogram.
    for k in range(3, 8):
        d = 3**(k-1)
        for a in (0, 1, d-1, d, d+1, 2*d-1):
            n = boundaries[d+a-1]+k-1
            hist = [0]*27
            for i in range(n):
                hist[9*digits[i]+3*digits[i+1]+digits[i+2]] += 1
            for b in range(28):
                z = Q(b, 27)
                value = sum(hist[:b])-n*z
                require(abs(value-d*partial(Q(a, d), z, k)) < k*k+3*k,
                        "partial integer")
    print("partial-width digit checks", 5*6*28)


def boundaries():
    # Direct unpruned Fraction evaluation on all small vertices.
    for k in (1, 2, 3):
        d = 3**k
        for j in range(2*d+1):
            values = [2*d*d*partial(Q(j, d), Q(b, d), k) for b in range(d+1)]
            require(sample(k, j) == (max(values), -min(values)), "grid")
    for t in (Q(0), Q(1, 2), Q(7, 8), Q(2)):
        for s in (Q(0), Q(1, 3), (1+t)/3, Q(1)):
            a = 3*s
            left = -(1+t)*s
            middle = (Q(7, 2)-t)*s-Q(3, 2)
            right = (t-Q(1, 2))*(1-s)
            if a <= 1:
                require(h(t, s) == left, "left branch")
            if 1 <= a <= 1+t:
                require(h(t, s) == middle, "middle branch")
            if a >= 1+t:
                require(h(t, s) == right, "right branch")
    # Every wrap and every tent vertex at these depths, both representatives.
    for i in range(5):
        r = 3**i
        for j in range(2*r+1):
            t = Q(j, r)
            for z in (Q(0), Q(1, 3), Q(5, 8), Q(1)):
                x = r*t-j
                require(min(x, z)-x*z == min(x+1, z)-(x+1)*z == 0, "u wrap")
                require(h(t, x) == h(t, x+1) == 0, "s wrap")
                require(z*(1-z) == min(z, z)-z*z, "tent vertex")
    print("grid, breaks and wraps OK")


def figure():
    k = 7
    d = 3**k

    def point(j):
        p, q = sample(k, j)
        return [str(Q(x, 2*d*(d+j))) for x in (max(p, q), p+q)]

    rows = [[j, *point(j), *map(str, bands(k, j))] for j in range(2*d)]
    return {"depth": k, "denominator": d, "equality": ["[0,476/3159]", "{2}"],
            "strict": "(476/3159,2)",
            "columns": ["j", "star_sample", "extreme_sample", "star_lower",
                        "star_upper", "extreme_lower", "extreme_upper"],
            "right_samples": point(2*d), "cells": rows}


def pack(data):
    return (json.dumps(data, separators=(",", ":")).replace("],[", "],\n[")
            + "\n").encode("ascii")


def validate(blob, expected):
    require(blob == expected, "certificate differs from exact reconstruction")


def main():
    sys.stdout.reconfigure(newline="\n")
    require(sys.argv[1:] in ([], ["--write"]), "usage: verify.py [--write]")
    signs()
    peak()
    cuts()
    boundaries()
    locate(16)
    data = figure()
    expected = pack(data)
    path = Path(__file__).with_name("figure.json")
    if sys.argv[1:]:
        path.write_bytes(expected)
    validate(path.read_bytes(), expected)
    rows = data["cells"]
    for bad in (rows[1:], rows[::-1], [[0, *rows[0][1:5], "1", "0"], *rows[1:]]):
        try:
            validate(pack(dict(data, cells=bad)), expected)
        except ValueError:
            continue
        raise ArithmeticError("accepted corrupt certificate")
    print("figure cells", len(rows), "corruptions rejected", 3)


if __name__ == "__main__":
    main()
