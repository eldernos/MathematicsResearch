"""Phase 62 D2. Exact reflected carries and two abstract old-pair controls."""

from array import array
from bisect import bisect_right
from fractions import Fraction as Q
from math import isqrt


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def margins():
    check(Q(2, 3)**5 * Q(1, 40**4 * 9 * 8) < Q(1, 60)**5, "Abel cost")
    check((2 - Q(47, 50)*Q(5, 8))**2 < 2, "column cap")
    check(Q(47, 50)**2 + Q(33, 50)**2 < Q(33, 25), "macroscopic energy")
    for energy, budget in [(Q(87, 50), Q(1, 20)), (Q(19, 10), Q(7, 100))]:
        cost = Q(1, 60) + 4*budget
        slack = (energy-Q(33, 25))**4 - 16*Q(8, 5)**2*cost**5
        check(slack > 0, "positive fourth-power margin")
        print("energy budget fourth-power-slack", energy, budget, slack)


def root_word(H, D, n):
    return ((H << n) - isqrt(D << (2*n)) - 1) // 2


def old_score(R, h, columns, support):
    """Return the coarse numerator and the six more precise prefix numerators."""
    score = columns[R] + 2*columns[R-1] + 4*columns[R-2]
    scores = [score] if h == 0 else []
    for j in range(1, h+7):
        s = R+j
        fresh = sum(1 if s-i >= R else 2 for i in range(R, s)
                    if i in support and s-i in support)
        old = columns[s]-fresh
        check(old >= 0, "fresh pair subtraction")
        score = 2*score + old
        if j >= h:
            scores.append(score)
    return scores


def near_root(numerator, length, D):
    c, w = 16*numerator, 1 << length
    return c > w and (c-w)**2 < D*(16*w)**2 < (c+w)**2


def literal(H, C):
    D = H*H - 4*C
    limit = 1 << 17
    end = limit + 128
    word = root_word(H, D, end)
    digits = [0] + [int(ch) for ch in format(word, "0%db" % end)]
    points = [j for j in range(1, end+1) if digits[j]]
    support = set(points)
    check(points[-2] > limit + 32 and len(points) < 1 << 24, "packed guards")
    payload = bytearray(3*(end+1))
    for j in points:
        payload[3*j] = 1
    raw = (int.from_bytes(payload, "little")**2).to_bytes(3*(2*end+1), "little")
    r = [int.from_bytes(raw[3*s:3*s+3], "little") for s in range(end+1)]
    for s in [*range(128), 32768, limit//2, limit, limit+1]:
        check(r[s] == sum(digits[i]*digits[s-i] for i in range(1, s)),
              "independent ordered convolution")
    T, last = [-C], [0]
    for m in range(1, end+1):
        T.append(2*T[-1]+H*digits[m]-r[m])
        last.append(m if r[m] else last[-1])
    zeros = [m for m in range(limit+1) if T[m] == 0]
    check(zeros == ([1, 4, 6, 9, 10] if H == 4 else [5, 12, 21]), "zero sets")
    print("literal H zeros through", H, limit, zeros)
    gaps = []
    for count, (p, R, V) in enumerate(zip(points, points[1:], points[2:]), 1):
        if p > limit:
            break
        if R-p < 3:
            continue
        h = (count-1).bit_length()
        scores = old_score(R, h, r, support)
        gate = (1 << h) < scores[0] < (7 << h)
        check(gate == (T[R-3] == 0) and T[R-3] >= 0, "signed gate")
        if V-R >= 6:
            check(scores[3] >> (h+3) == 8*T[R-3]+2, "integer gate")
        if min(R, V-R) >= 8:
            check(near_root(scores[6] - (8*T[R-3] << (h+6)), h+6, D),
                  "discriminant window")
        lo = max(p, last[R-3])
        check(all((T[m] == 0) == (gate and m >= lo) for m in range(p, R-2)),
              "exact run reconstruction")
        gaps.append((p, R, lo, gate))
    for n in [2, 4, 6, 10, 20, 16384, 32768, 65536, limit]:
        check(word >> (end-n) == root_word(H, D, n), "root prefix")
        total = G = 0
        for p, R, lo, gate in gaps:
            if p > n:
                break
            B = max(0, min(n, R-3)-lo+1)
            total += B
            G += gate*B
        count = bisect_right(points, n)
        J = bisect_right(zeros, n)
        check(0 <= J-G <= points[0]+2*count, "clipped endpoint error")
        if n == 32768:
            check((total, G) == ((4084, 1) if H == 4 else (4147, 1)), "GF-534")
        if n >= 16384:
            energy = sum((a-2)**2 for a in r[1:n//2+1])
            check(G == 1 and 10*energy >= 19*(n//2), "literal energy cuts")
            print("H N S B G J0 energy(X)", H, n, count, total, G, J, energy)


def atan_bounds(q):
    t = 20
    lo = sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(t))
    return lo, lo+Q(1, (2*t+1)*q**(2*t+1))


def pi_eighth():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    return 2*a-d*Q(1, 2), 2*b-c*Q(1, 2)


def baseline(j, bounds):
    a, b = bounds
    v = j*j*a.numerator//a.denominator
    check(v == j*j*b.numerator//b.denominator, "Machin floor")
    return v


def plant(points, bases, M, H, L):
    """Single centered progression for the small explicit control."""
    check(M == 16, "fixture modulus")
    start, step = 4416-2*L, 3456
    center = bases[4416] - (bases[4416]-M) % (4*M)
    for j in range(start, start+4*L):
        points[j] = center + (j-4416)*step
        check(bases[j-1] < points[j] < bases[j+1], "progression displacement")
    initial = {1, 4, 6, 8} if H == 4 else {2, 3, 7, 8}
    small = initial | {v for v in points if 8 < v <= L}
    for offset in range(L+1):
        if offset in small or (offset == 1 and H == 3):
            continue
        target = (offset+1)*step+offset
        j = bisect_right(points, target)
        if target < bases[j-1] or target-points[j-1] <= points[j]-target:
            j -= 1
        check(bases[j-1] <= target < bases[j+1], "helper displacement")
        points[j] = target
    targets = set(points[start+2*L:start+4*L])
    return sorted(initial) + points[5:], targets


def sparse_columns(points, last):
    check(len(points) < 65536, "sparse width")
    r = array("H", [0])*(last+1)
    for i, x in enumerate(points):
        if 2*x > last:
            break
        r[2*x] += 1
        for j in range(i+1, bisect_right(points, last-x)):
            r[x+points[j]] += 2
    return r


def model(M, H=0):
    n, K = (4*M)**4, 12*M*M + 4*M
    L = (26*M*M).bit_length()+6
    bounds = pi_eighth()
    bases, points = [0, 0], [0, 0]
    j = 2
    while bases[-2] <= n+2*L:
        b = baseline(j, bounds)
        bases.append(b)
        e = b if b <= K or b > n else b-(b-M-j % M) % (4*M)
        points.append(e)
        j += 1
    targets = set()
    if H:
        points, targets = plant(points, bases, M, H, L)
    else:
        points = points[2:]
    check(all(p < R for p, R in zip(points, points[1:])), "strict support")
    support = set(points)
    r = sparse_columns(points, points[-1]+L)
    X = n//2
    energy = sum((x-2)**2 for x in r[1:X+1])
    check(10*energy >= 19*X, "model energy cut")
    total = G = upper = gated_upper = planted = 0
    for count, (p, R) in enumerate(zip(points, points[1:]), 1):
        if p > n:
            break
        if R-p < 3:
            continue
        h = (count-1).bit_length()
        check(h+6 <= L, "lookahead")
        lo = R-3
        while lo > p and r[lo] == 0:
            lo -= 1
        B = max(0, min(n, R-3)-lo+1)
        scores = old_score(R, h, r, support)
        gate = (1 << h) < scores[0] < (7 << h)
        total += B
        G += gate*B
        if X <= p and R <= n:
            upper += B
            gated_upper += gate*B
            if not H and R % M + h < M and R-p > K+2:
                check(scores[0] == 0, "BA-285 upper exclusion")
        if R in targets:
            check(gate and B >= M-2 and scores[3] >> (h+3) == 2, "planted gate")
            check(near_root(scores[6], h+6, H*H-4*(H-2)), "planted band")
            check(r[R] == 2 and all(r[v] == 0 for v in range(R-M+1, R)),
                  "planted hole")
            T = 0
            # At M=16 the residue protection ends at +15. Both old-score
            # tests above still use their full lookaheads, including +19.
            for v in range(R-2, R+min(L, M-1)+1):
                T = 2*T + H*(v in support) - r[v]
                expect = 0 if v < R else H-2 if v == R else 2
                check(T == expect, ("local continuation", R, v-R, T, expect))
            planted += B
    if H:
        check(G >= planted == 690 and planted >= 2*L*(M-2), "planted subtotal")
    expected = {(4, 0): (1641, 856), (8, 0): (14116, 3753),
                (16, 0): (127444, 5534), (16, 4): (125011, 10388),
                (16, 3): (125152, 10394)}
    check((total, G) == expected[M, H], "model totals")
    print("model M H B G upper-B upper-G planted energy(X)", M, H, total,
          G, upper, gated_upper, planted, energy)


def compressed():
    M = 1 << 40
    N = (4*M)**4
    L = (26*M*M).bit_length()+6
    q = 4*M*(M//(4*L**3))
    check(q-L > 100*M*(L+1), "helper separation")
    check(4*L*((L+1)*q+4*L)+4*M+2 < M*M, "block displacement")
    a, b = pi_eighth()
    check(34*a*M*M-(L+1)*q > 13*M*M and 35*b < 14, "slope range")
    check(b*35**2 < 512, "below half")
    blocks = M*M//(8*L)
    good = blocks//M * (M-L)
    subtotal = good*(2*L)*(M-2)
    check(subtotal**5 > N**3 and subtotal > M**3//5, "compressed lower bound")
    print("compressed M L whole-good-blocks lower-G", M, L, good, subtotal)


def main():
    margins()
    for H in [4, 3]:
        literal(H, H-2)
    for M in [4, 8, 16]:
        model(M)
    for H in [4, 3]:
        model(16, H)
    compressed()


if __name__ == "__main__":
    main()
