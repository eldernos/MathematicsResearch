"""Exact checks for Binary/README.md. No input files or numerical libraries."""
import sys
from fractions import Fraction as F
from functools import cache
from math import isqrt

sys.stdout.reconfigure(newline="\n")


class Invalid(ValueError):
    pass


def need(test, label):
    if not test:
        raise Invalid(label)


D = 1 << 50
TL, TR = F(363204619577674, D), F(363204619577687, D)
ZL, ZR = F(640229913544984, D), F(640229913545000, D)
T = F(167809, 520192)
E = max(T - TL, TR - T)
HIGH = F("0.33145574521817042")
A0, A1 = F(147, 1000), F(150, 1000)
B0, B1 = F(1078, 1000), F(1082, 1000)
R = 1040384
N = 1 << 26
MARGIN = F(36, 66064384)
ALPHA = ((0, 2, 4, 0, 0), (4, 0, 0, 0, 2))
BETA = ((4, 0, 0) * 9, (2,) + (4, 0, 0) * 8 + (0, 2))


def thresholds(t):
    return (3 - 7*t)/5, (4108699 + 83543707*t)/28760941


def orbit(x):
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = 2*x % 1
    return list(seen), seen[x]


def slope(t):
    xs, p = orbit(t)
    period = len(xs) - p
    value = F(0)
    for i, x in enumerate(xs):
        need(x < ZL or x > ZR, "sweep collision")
        term = (x - int(x > ZR)) / (1 << i)
        value += term if i < p else term * F(1 << period, (1 << period)-1)
    return value


def costs(t, z, n):
    y, u = z, t
    total = F(0)
    for i in range(n):
        c = min(y, 1-y) - min(t, max(2*y-1, 0)) + t*y
        total += (c - min(u, z) + u*z) / (1 << i)
        y, u = 2*y % 1, 2*u % 1
    return total / (1+t)


def periodic(prefix, word):
    return (int(prefix or '0', 2) + F(int(word, 2), (1 << len(word))-1)) / (1 << len(prefix))


def brackets():
    # Depth 16 terminal max(L,0). Scale the first-action scores by two.
    @cache
    def g(lam, depth):
        if depth == 0:
            return max(lam, F(0))
        return max(scores(lam, depth))/2

    def scores(lam, depth):
        x = lam + 1 + T
        return (g(x, depth-1), x + g(x-4, depth-1), x - 2*T + g(x-2, depth-1))

    for lam, winner in ((A0, 0), (A1, 1), (B0, 1), (B1, 2)):
        row = scores(lam, 16)
        need(all(row[winner]-v > F(1, 3000) for j, v in enumerate(row)
                 if j != winner), "coarse score")
    need(F(2, 1 << 14) + 8*E < F(1, 3000), "score error")


def trace(t, lam, path):
    reward = F(0)
    for i, k in enumerate(path):
        if i:
            forced = 0 if lam < A0 else 4 if A1 < lam < B0 else 2 if lam > B1 else None
            need(k == forced, "continuation")
        if k:
            reward += (lam + 1 + t - (2*t if k == 2 else 0)) / (1 << (i+1))
        lam += 1 + t - k
    return reward, lam


def merge(t, theta, words):
    left, right = words
    need(len(left) == len(right) and (left[0], right[0]) in ((0, 4), (4, 2)), "actions")
    need(trace(t, theta, left) == trace(t, theta, right), "merge")


def structural():
    brackets()
    for t in (TL, TR):
        a, b = thresholds(t)
        need(A0 < a < A1 and B0 < b < B1, "brackets")
        merge(t, a, ALPHA)
        merge(t, b, BETA)
    r = 2614631
    need(11*r == 28760941 and all(r % j for j in range(2, isqrt(r)+1)), "factor")
    quotient = (pow(2, r-1, r*r)-1)//r
    need((83543707*quotient - 11*(r-1)) % r == 1309391, "large prime")
    for prime in (5, 11):
        need(next(i for i in range(1, prime) if 2**i % prime == 1) == prime-1
             and pow(2, prime-1, prime*prime) != 1, "lifting")
    need(55*75*28760941 < 2**40 and N-R > 40, "period obstruction")
    need(1-ZL < F(12, 25) < F(1, 2) < ZL < ZR < F(17, 25), "five lifts")
    for c in (0, F(2, 5)):
        need(all(F(1, 11) < (2*z-c) % 1 < F(10, 11) for z in (ZL, ZR))
             and (2*ZL-c)//1 == (2*ZR-c)//1, "eleven lifts")
    points = sorted((i*(1+T)) % 2 for i in range(40))
    gap = max(y-x for x, y in zip(points, points[1:] + [F(2)]))
    need(gap + 80*E < F(7, 20), "synchronization")
    print("Tilt thresholds: merges 5,27 | sync <= 40 | prime obstruction 1309391")


def controls():
    for z, drift in ((F(2, 7), F(2, 7)), (F(4, 7), F(1, 14))):
        need(costs(F(1, 3), z, 6)*F(64, 63) == F(1, 3), "twins")
        need(z - F(sum(x < z for x in orbit(F(1, 3))[0]), 2) == drift, "twin drift")
    z = F(4, 7)
    need(z-1 < 0 < z and orbit(F(1, 2)) == ([F(1, 2), F(0)], 1), "dyadic cut")
    need(orbit(F(3, 4))[0][-1] == 0 and 1+T > 0, "dyadic endpoint")
    # t=1/3, z=2/3 hits the recurring cost kink once in two steps.
    need((1+F(1, 3)) + (F(1, 3)-3) < 0 < (1+F(1, 3)) + (F(1, 3)-1), "kink")
    print("Twins: H=1/3, drifts 2/7,1/14 | dyadic and kink controls OK")


def precision(n, margin):
    need(n > R and (n+3)*E + F(1, 1 << 36) < margin, "margin budget")


def reference(period=R):
    xs, p = orbit(T)
    need((p, len(xs)-p) == (12, 7) and sum(x < ZL for x in xs[p:]) == 4, "reference orbit")
    need(all(min(x, 1-x, max(ZL-x, x-ZR)) > F(1, 100) for x in xs), "clearance")
    need((1 << 39)*E < F(1, 100) and 40*E + F(1, 1 << 38) < F(1, 1 << 36), "slope budget")
    need(TL < T < TR and ZR < F(4, 7), "reference hull")
    lam = slope(T)
    need(lam == F(1496319, 8258048), "initial tilt")
    scale = 66064384
    start = lam*scale
    v = T*scale
    need(start.denominator == v.denominator == 1, "scale")
    state, u = start.numerator, v.numerator
    a, b = 3*scale-7*u, 4108699*scale+83543707*u
    first = []
    for i in range(period):
        da, db = 5*state-a, 28760941*state-b
        need(abs(da) >= 5*36 and abs(db) >= 28760941*36, "cycle clearance")
        k = 0 if da < 0 else 4 if db < 0 else 2
        if i < 3235:
            first.append(k)
        state += scale+u-k*scale
    need(state == start, "cycle closure")
    return first


def level4(first):
    base = '01010'*2
    word = '010101010' + '0101010'*6
    t = periodic(base, word)
    t5 = periodic(base + word*13, word + '0101010')
    z = periodic('', '100'*2 + '01' + '100'*18)
    need(t == F(23245095652971679, 72057594037927904)
         and z == F(2622381725880305956, 4611686018427387903), "Level 4 words")
    need(TL < T < t5 < t < TR and t-T < F(1, 1 << 68) and ZL < z < ZR, "candidate hull")
    xs, p = orbit(t)
    ys, r = orbit(z)
    need((p, len(xs)-p, r, len(ys)) == (5, 51, 0, 62), "periods")
    need(sum(x < ZL for x in xs[p:]) == 29 and ZL > F(29, 51), "cut drift")
    actions = [0 if y < F(1, 2) else 4 if y < (1+t)/2 else 2 for y in ys]
    need([actions.count(k) for k in (0, 4, 2)] == [41, 20, 1] and 62*t > 20, "cost drift")
    need(first[:3230] == [actions[i % 62] for i in range(3230)]
         and actions[6:11] == list(ALPHA[0]) and first[3230:] == list(ALPHA[1]), "first split")
    lam = slope(t) + 3230*(1+t) - sum(first[:3230])
    left, right = (trace(t, lam, path) for path in ALPHA)
    need(right[1] == left[1] and right[0]-left[0] > F(1, 50000), "swap gain")
    err = F(304, 1 << 100)
    need(costs(T, z, 100) + err + F(74, 1 << 68) + F(4, 1 << 70) < HIGH, "localization")
    need(costs(t5, z, 800) + F(2404, 1 << 800) + F(1, 1 << 750)
         < costs(t, z, 800) - F(2, 1 << 800), "Level 5 gain")
    print("Level 4: first split 3230 (zero-based), A gain > 2^-3230/50000")
    print("Level 4: 29/51 below hull | Level 5 envelope gain > 2^-750")


def reject(label, check, *args):
    try:
        check(*args)
    except Invalid as exc:
        if str(exc) == label:
            return
        raise
    raise Invalid("accepted corruption: " + label)


def main():
    controls()
    structural()
    precision(N, MARGIN)
    first = reference()
    print(f"Reference: period {R}, tilt 1496319/8258048, clearance >= {MARGIN}")
    print(f"Common bits {N} | rational denominators q_t,q_z > 2^{N-R}")
    level4(first)
    a, b = thresholds(T)
    reject("continuation", merge, T, a, (ALPHA[0], (4, 0, 0, 0, 4)))
    reject("merge", merge, T, b + F(1, 10**8), BETA)
    reject("cycle closure", reference, 62)
    reject("margin budget", precision, 2*N, MARGIN)
    print("Corrupt certificates rejected 4/4")


if __name__ == "__main__":
    main()
