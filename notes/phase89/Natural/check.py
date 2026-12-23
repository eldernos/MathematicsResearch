"""Replay the Phase 89 slot tests with exact integer and rational arithmetic."""

from fractions import Fraction
from math import gcd, isqrt, lcm


def require(condition, message):
    if not condition:
        raise ValueError(message)


def primes_through(limit):
    flags = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for multiple in range(p * p, limit + 1, p):
                flags[multiple] = False
    primes = [p for p in range(2, limit + 1) if flags[p]]
    trial = [
        p for p in range(2, limit + 1)
        if all(p % j for j in range(2, isqrt(p) + 1))
    ]
    require(primes == trial, "prime list")
    return primes


def signed(numerator, denominator, length):
    return denominator < 10 ** (length + 1) * numerator < 10 * denominator


def height(d):
    h = 0
    while 10 ** (h + 1) < 9 * d:
        h += 1
    return h


def main():
    primes = primes_through(107)
    states = {}
    terms = []
    V = Fraction(0)
    I, D, s = 0, 1, 0
    for p in primes:
        k = len(str(p))
        start = s
        s += k
        terms.append((p, k - 1 - start))
        V += Fraction(10 ** (k - 1), p * 10**start)
        P = p if p not in (2, 5) else 1
        D *= P
        I = P * 10**k * I + (D * 10 ** (2 * k - 1)) // p
        require(I == D * 10**s * V, f"initialized carry at {p}")
        require(gcd(I, D) == 1, f"exact off-base denominator at {p}")
        states[p] = start, s, V

        for d in (1, 3, 7, 9, 11, 13, 77, 101, 14121):
            h = height(d)
            L = lcm(d, D)
            M = L // d
            ell = k + h
            N = (L // D) * I
            residue = (-N) % (M * 10**ell)
            lattice = d * Fraction(10) ** (start - h)
            lower = lattice * (V + Fraction(1, 10 ** (s + 1)))
            upper = lattice * (V + Fraction(1, 10**s))
            a = lower.numerator // lower.denominator + 1
            point = Fraction(a) / lattice if a < upper else None
            require((point is not None) == signed(residue, L, 0), (p, d))
            if point is not None:
                require(point == Fraction(N + residue, L * 10**s), (p, d, "lift"))

            if start - h >= 3 and all(start - h + e >= 0 for _, e in terms):
                require(N % 10**ell == 0, (p, d, "decimal residue"))
                prime_residues = [
                    (prime, -(L // prime) * pow(10, start - h + e, prime))
                    for prime, e in terms if M % prime == 0
                ]
                z = sum(
                    r * (M // prime) * pow(M // prime, -1, prime)
                    for prime, r in prime_residues
                ) % M
                require(z * 10**ell == residue, (p, d, "prime reconstruction"))
                require(gcd(z, M) == 1, (p, d, "unit residues"))

        if p == 7:
            require((s, D, I, V) == (4, 21, 112450, Fraction(2249, 4200)), "class 1")
        if p == 101:
            G = 97 * 101
            mesh = D // G
            true = (-I) % D
            true = true * pow(10**k, -1, D) % D
            retained = true % mesh
            hits, misses = [], []
            for j in range(G):
                lift = retained + j * mesh
                if gcd(lift, G) != 1:
                    continue
                (hits if signed(lift, D, k) else misses).append(j)
            require((true // mesh, len(hits), len(misses)) == (289, 9, 9591), "two omissions")
            require(true // mesh in misses, "actual lift must miss")
            for j, passes in ((hits[0], True), (misses[0], False)):
                lift = retained + j * mesh
                synthetic = V + Fraction(true - lift, D * 10**start)
                shifted = 10**start * synthetic
                require(shifted.denominator == D, "synthetic reduced denominator")
                require((-D * shifted) % D == lift, "synthetic signed residue")
                require(signed(lift, D, k) == passes, "synthetic outcome")
            print("p=101 two omissions", D, true, retained, true // mesh,
                  len(hits), hits[0], len(misses), misses[0])

    def candidate(p, d, h):
        start, s, V = states[p]
        grid = d * Fraction(10) ** (start - h)
        left = grid * (V + Fraction(1, 10 ** (s + 1)))
        right = grid * (V + Fraction(1, 10**s))
        a = left.numerator // left.denominator + 1
        return Fraction(a) / grid if a < right else None

    left = candidate(97, 14121, 5)
    right = candidate(101, 14121, 5)
    require(left is not None and left == right, "same candidate across classes")
    require(candidate(103, 14121, 5) is None, "matched partial tail fails")
    print("p=97,101 d=14121", left, "p=103 miss")
    require(all(candidate(p, 1, 0) is None for p in (7, 11, 13, 97, 101, 103, 107)),
            "d=1 finite misses")
    print("d=1 misses at p=7,11,13,97,101,103,107")
    first = candidate(2, 7, 0)
    second = candidate(3, 7, 0)
    require((first, second) == (Fraction(4, 7), Fraction(19, 35)), "insufficient h")
    require(not signed(1, 10, 0) and not signed(1, 1, 0), "strict endpoints")
    print("d=7 h=0", first, second, "disagree")
    print("strict endpoints excluded; 28 primes checked")


if __name__ == "__main__":
    main()
