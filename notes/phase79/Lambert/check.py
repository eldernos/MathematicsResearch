"""Finite checks for the Lambert specialization. No external data or floating point."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def require(ok, context):
    if not ok:
        raise ValueError(context)


def factors(n):
    p = 2
    while p * p <= n:
        v = 0
        while n % p == 0:
            v += 1
            n //= p
        if v:
            yield p, v
        p += 1
    if n > 1:
        yield n, 1


def coefficients(limit):
    # Independent expansion by original divisor d and geometric index r.
    direct = [[0] * 6 for _ in range(limit + 1)]
    for d in range(1, limit + 1):
        odd = d % 2
        sf = all(d % (a * a) for a in range(2, isqrt(d) + 1))
        for r in range(1, limit // d + 1):
            sign = 1 if r % 2 else -1
            terms = (1, odd, sf, sign, sf * sign, odd * sf * sign)
            for i, term in enumerate(terms):
                direct[d * r][i] += term
    zeros = [0] * 6
    for m in range(1, limit + 1):
        powers = dict(factors(m))
        v = powers.pop(2, 0)
        tau = 1
        for j in powers.values():
            tau *= j + 1
        star = 2 ** len(powers)
        table = [tau * (v + 1), tau, star * (1 + (v > 0)), tau * (1 - v),
                 star * (1 if v == 0 else 0 if v == 1 else -2),
                 star * (1 if v == 0 else -1)]
        require(direct[m] == table, (m, direct[m], table))
        for i, z in enumerate(table):
            zeros[i] += z == 0
        require((table[3] == 0) == (table[4] == 0) == (v == 1), m)
    require(zeros == [0, 0, 0, limit // 4, limit // 4, 0], zeros)
    # Compare the first terms at three parameters before and after regrouping.
    for k in (1, 2, 5):
        b = 2 ** k
        for i in range(6):
            lhs = sum(direct[m][i] * b ** (24 - m) for m in range(1, 25))
            rhs = 0
            for d in range(1, 25):
                sf = all(j == 1 for _, j in factors(d))
                if (i in (1, 5) and d % 2 == 0) or (i in (2, 4, 5) and not sf):
                    continue
                for r in range(1, 24 // d + 1):
                    rhs += (-1 if i >= 3 and r % 2 == 0 else 1) * b ** (24 - d * r)
            require(lhs == rhs, (k, i))
    print(f"coefficients: 6 rows, 1..{limit}, zeros {zeros}, scaled prefixes k=1,2,5 OK")
    require(direct[4][4] == -2 and direct[2][5] == -1, "changed signs escaped")
    print("reject changed sign: squarefree-plus g(4)=-2, odd-squarefree-plus g(2)=-1")


def offsets():
    cases = 0
    for k, n in product(range(1, 5), range(1, 5)):
        width = k * ((k - 1 + n + k - 1) // k)
        for w in range(1 << width):
            digits = format(w, f"0{width}b")
            direct = Counter(int(digits[r:r+n], 2) for r in range(k))
            score = Counter((w >> (width - r - n)) % (1 << n) for r in range(k))
            require(direct == score and sum(score.values()) == k, (k, n, w))
            cases += 1
    print(f"offset extraction: {cases} aligned words, k,n=1..4 OK")
    # Periodic 01. Also the phase cycle of the rational translation by 1/3.
    cycle = [Q(2 ** r % 3, 3) for r in range(2)]
    zeros = [int(y < Q(1, 2)) for y in cycle]
    full, even = Q(sum(zeros), 2), Q(zeros[0])
    require(full == Q(1, 2) and even == 1, "omitted offset")
    require({2 ** (2 * i) % 3 for i in range(6)} == {1} and
            {2 ** i % 3 for i in range(6)} == {1, 2}, "unsupported progression")
    print(f"reject omitted offset: zero mass {even} vs {full}")
    print("reject unrestricted phase grid on stride two: residues {1} vs {1,2} mod 3")


def sampling():
    # Same eventual 01 cycle and exact limiting law after any finite prefix.
    for delay in (2, 100, 10000):
        bits = [0] * delay + [0, 1] * delay
        require(Q(bits[:delay].count(0), delay) - Q(1, 2) == Q(1, 2), delay)
        require(Q(bits[delay:].count(0), 2 * delay) == Q(1, 2), delay)
    print("zero model error, sample error 1/2 at N=2,100,10000")
    # Outward endpoints in units 10^-8 at predecessor and crossing, CC-68.
    gaps = [(10, 4740865, 16691751), (25, 16728649, 44991976),
            (50, 45052095, 64792517), (70, 64882934, 74695927),
            (80, 79840387, 82042313)]
    margin = min(min(t * 10**6 - hi, lo - t * 10**6) for t, hi, lo in gaps)
    require(margin == 159613, margin)
    # D=10000. The shortest residual precision is D-(k-1)-163.
    require(Q(1001, 1002) ** (10000 - 999 - 163) < Q(1, 4000), "boundary")
    require(Q(1, 1000) + 2 * Q(1, 4000) < Q(margin, 10**8), margin)
    print(f"CC-68: conditional budget 3/2000 < {margin}/100000000; no arithmetic rate")


if __name__ == "__main__":
    coefficients(4096)
    offsets()
    sampling()
