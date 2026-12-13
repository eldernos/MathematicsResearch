"""Finite rational checks only. Run with python -I -B, optionally -O."""
from fractions import Fraction as Q
from math import comb, floor

N = 128


def check(ok, context):
    if not ok:
        raise ArithmeticError(context)


def polylogs():
    def li(s, z, n):
        return sum(z**k / k**s for k in range(1, n + 1))

    a = Q(1, 2)
    for s in (1, 2, 3):
        # Exact polynomial truncation, then equal cutoffs with geometric tails.
        factor = Q(2, 2**s)
        left = li(s, a, 200) + li(s, -a, 200)
        check(left == factor * li(s, a*a, 100), s)
        check(abs(left - factor * li(s, a*a, 200)) < Q(3, 2**200), s)

    # Euler transform of Li_3(-1). Integrate the geometric expansion
    # of 1/(1+t) against -log(t)^2/2 on [0,1]. Error <= 2^-160.
    row = [Q(1, k**3) for k in range(1, 161)]
    minus_one = Q(0)
    for k in range(1, 161):
        minus_one -= row[0] / 2**k
        row = [u-v for u, v in zip(row, row[1:])]

    # Independent Euler-Maclaurin enclosure for sum n^-3, tail from N.
    bern = [Q(1)]
    for k in range(1, 33):
        bern.append(-sum(comb(k+1, j)*v for j, v in enumerate(bern))/(k+1))
    zeta = sum(Q(1, k**3) for k in range(1, N)) + Q(N+1, 2*N**3)
    for r in range(1, 17):
        term = bern[2*r] * Q(2*r+1, 2*N**(2*r+2))
        zeta += term
    radius = Q(1, 2**160) + Q(3, 4)*abs(term)
    check(abs(minus_one + Q(3, 4)*zeta) <= radius < Q(1, 10**45), radius)
    print("polylogs s=1,2,3 OK; Li3(-1)+3*zeta(3)/4 enclosure radius < 10^-45")


def head(b, n):
    if b == 16:
        return Q(4, 8*n+1)-Q(2, 8*n+4)-Q(1, 8*n+5)-Q(1, 8*n+6)
    return Q(2, 2*n-1)+Q(1, 2*n) if n else Q(0)


def streams(b):
    h = Q(0)
    heads = []
    for n in range(N+25):
        h = b*h + head(b, n)
        heads.append(h)
    # Both omitted scaled tails are positive and less than one.
    scale = b**(N+24)
    bounds = (h/scale, (h+1)/scale)
    ordinary, signed = [], []
    for n, h in enumerate(heads[:N+1]):
        lo, hi = (b**n*x for x in bounds)
        cap = Q(1, 64*(n+1)**2) if b == 16 else Q(1, 2*n+1)
        check(0 < lo-h < hi-h < cap, (b, n, "tail"))
        check(floor(lo) == floor(hi), (b, n, "floor"))
        ordinary.append(floor(lo))
        signed.append(floor(h+Q(1, 2)))
    for kind, R in (("digits", ordinary), ("signed", signed)):
        d = tuple(v-b*u for u, v in zip(R, R[1:]))
        for x in bounds:
            e = [b**n*x-r for n, r in enumerate(R)]
            check(max(map(abs, e)) <= 1, (b, kind))
            check(all(b*u-v == w for u, v, w in zip(e, e[1:], d)), kind)
            for j in range(1, N):
                for i in range(j):
                    if d[i] != d[j]:
                        continue
                    length = match(d, d, i, j)
                    residual = (b**j-b**i)*x - (R[j]-R[i])
                    check(residual == e[j]-e[i] and
                          b**length*residual == e[j+length]-e[i+length] and
                          abs(residual)*b**length <= 2, (i, j, length))
                    back = match(d[:i][::-1], d[:j][::-1], 0, 0)
                    check((R[j]-R[i]) % b**back == 0, (i, j, back))
        yield kind, d


def match(u, v, i, j):
    k = 0
    while i+k < len(u) and j+k < len(v) and u[i+k] == v[j+k]:
        k += 1
    return k


def stats(d):
    pairs = [(match(d, d, i, j), j) for j in range(1, N) for i in range(j)]
    longest = max(pairs)[0]
    counts, first = [], []
    for k in range(1, N+1):
        seen = set()
        repeat = None
        for j in range(N-k+1):
            word = d[j:j+k]
            if word in seen and repeat is None:
                repeat = j
            seen.add(word)
        check(repeat == min((j for length, j in pairs if length >= k), default=None), k)
        check((len(seen) < N-k+1) == (k <= longest), k)
        if k <= 6:
            counts.append(len(seen))
            first.append(repeat)
    print("longest", longest, "counts", counts, "first j", first)


def main():
    polylogs()
    binary = []
    for name, b in (("pi", 16), ("ln2", 4)):
        for kind, d in streams(b):
            print(name, b, kind, end=" ")
            stats(d)
            if kind == "digits":
                bits = tuple((a >> i) & 1 for a in d
                             for i in reversed(range(b.bit_length()-1)))[:N]
                binary.append(bits)
                print(name, 2, end=" ")
                stats(bits)
    u, v = binary
    best = max(match(u, v, i, j) for i in range(N) for j in range(N))
    for k in (best, best+1):
        common = {u[i:i+k] for i in range(N-k+1)} & {v[i:i+k] for i in range(N-k+1)}
        check(bool(common) == (k == best), k)
    print("binary common longest", best, "N", N)


if __name__ == "__main__":
    main()
