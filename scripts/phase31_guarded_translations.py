"""Exact checks for guarded word counts, and the Stoneham/Lambert applications."""

from collections import Counter
from fractions import Fraction as Q
from math import floor

from phase29_classical_frontiers import ln_rat_encl
from phase30_control_comparison import common_floor, final_enclosure


def word(b, x, n, length):
    return floor(b**(n + length) * x) - b**length * floor(b**n * x)


def verify_guards():
    cases = 0
    hits = 0
    for b in (2, 3, 5):
        for q, r in ((1, 1), (1, 2), (2, 1), (2, 2)):
            for i in range(-9, 10):
                y = Q(i, 2*b**(q+r))
                for j in range(-8, 12):
                    z = Q(j, 3*b**(q+r))
                    for sign in (-1, 1):
                        x = y + sign*z
                        for n in range(4):
                            cases += 1
                            carry = floor(b**n*x) - floor(b**n*y) - sign*floor(b**n*z)
                            end = (floor(b**(n+q)*x) - floor(b**(n+q)*y)
                                   - sign*floor(b**(n+q)*z))
                            u, v, w = (word(b, t, n, q) for t in (x, y, z))
                            assert u == v + sign*w + end - b**q*carry
                            blocked = b**r-1 if sign == 1 else 0
                            if word(b, z, n, q+r) == 0 and word(b, y, n+q, r) != blocked:
                                assert u == v
                                hits += 1
    return cases, hits


def lambert_interval(k, bits):
    """Sum tau(j) at radix 2^k, using tau(j) <= j for the tail."""
    base = 2**k
    terms = (bits + 16)//k + 2
    tau = [0]*(terms+1)
    for divisor in range(1, terms+1):
        for j in range(divisor, terms+1, divisor):
            tau[j] += 1
    numerator = 0
    for c in tau[1:]:
        numerator = base*numerator + c
    denominator = base**terms
    lower = Q(numerator, denominator)
    tail = Q((terms+1)*base-terms, denominator*(base-1)**2)
    return lower, lower + tail


def measured_pairs(k, n, q=2, r=2):
    width = n + q + r
    bits = width + 32
    while True:
        y = final_enclosure("Stoneham (2,3)", bits)
        z = lambert_interval(k, bits)
        boxes = [y, z, (y[0]+z[0], y[1]+z[1]), (y[0]-z[1], y[1]-z[0])]
        words = [common_floor(box, width) for box in boxes]
        if all(w is not None for w in words):
            break
        bits *= 2
    # Only the fractional digits enter the window counts, including for a negative sum.
    def at(w, i, length):
        return (w >> (width-i-length)) % (1 << length)

    ybits, zbits, plus, minus = words
    zero = sum(at(zbits, i, q+r) == 0 for i in range(n))
    result = []
    for s, xbits in ((1, plus), (-1, minus)):
        hist = Counter(at(xbits, i, q) for i in range(n))
        source = Counter(at(ybits, i, q) for i in range(n))
        blocked = 2**r-1 if s == 1 else 0
        suffix_hits = Counter(at(ybits, i, q) for i in range(n)
                              if at(ybits, i+q, r) == blocked)
        for v in range(2**q):
            assert hist[v] >= source[v] - suffix_hits[v] + zero - n
        result.append(tuple(hist[v] for v in range(2**q)))
    return zero, result


def entropy_lower(k):
    p = Q(1339116, 1000000*k)
    assert p < Q(1, 2)
    lo2, _ = ln_rat_encl(Q(2))
    upper_h = p*ln_rat_encl(1/p)[1] + (1-p)*ln_rat_encl(1/(1-p))[1]
    return lo2 - upper_h


if __name__ == "__main__":
    print("finite window identities / guarded occurrences:", verify_guards())
    for k in (3, 6, 32):
        lower = entropy_lower(k)
        assert floor(lower*10**6) == {3: 5763, 6: 162236, 32: 519375}[k]
        print("k, lower entropy in millionths of a nat:", k, floor(lower*10**6))
        for n in (128, 512, 2048):
            print("finite k,N,zero guards, +/- pair counts:", k, n, measured_pairs(k, n))
    bound = Q(3, 16) - (4*Q(1339116, 10**6)-Q(3,160))/32
    assert bound == Q(331143,16000000)
    print("strict lower frequency of each pair at k=32:", bound)

    improved = Q(3, 16) - (4 + Q(436088, 10**6))/32
    assert improved == Q(4887225, 10**8)
    print("improved all-alignment pair floor at k=32:", improved)
