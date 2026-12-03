"""Independent exact check of finite certificates for Candidate H (v2).

Standard library only.  Integers and fractions.Fraction only: no floats, no true division.
Does not import any repository verifier.  Every output line is a finite exact computation.  These are finite
measurements: they certify the stated instances and say nothing about the asymptotic theorems, whose proofs
are in the manuscript.
Run:  python3 -I -B independent_check.py
"""
import ast
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}
        assert not isinstance(node, ast.Div)
        if isinstance(node, ast.Name):
            assert node.id not in {"float", "complex", "eval", "exec", "__import__"}
    print("AST audit passed: no float or complex literal, no true division")


def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out


def vp(x, p):
    """p-adic valuation of a nonzero Fraction or int."""
    x = F(x)
    assert x != 0
    v = 0
    n, d = x.numerator, x.denominator
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def a_term(n):
    return F(1, n * 2 ** n)


def is_dyadic(x):
    d = F(x).denominator
    return d & (d - 1) == 0


# ------------------------------------------------------------------ 1. the scalar bank, small primes
def covers(Q, values):
    full = (1 << Q) - 1
    mask = 1
    for v in values:
        v %= Q
        mask |= ((mask << v) | (mask >> (Q - v))) & full
    return mask == full


def least_universal_width(p):
    """Least h <= (p-1)/2 such that for EVERY B in F_p^x the subset sums of {B^m/m : h <= m < 2h} fill F_p, else None."""
    for h in range(1, (p - 1) // 2 + 1):
        ok = True
        for B in range(1, p):
            vals = [pow(B, m, p) * pow(m, -1, p) % p for m in range(h, 2 * h)]
            if not covers(p, vals):
                ok = False
                break
        if ok:
            return h
    return None


def bank_table(limit):
    res = {}
    for p in primes_upto(limit):
        if p >= 5:
            res[p] = least_universal_width(p)
    return res


# ------------------------------------------------------------------ 2. the descent lemma, replayed on small cutoffs
def odd_part_primes(n):
    out = {}
    x = n
    while x % 2 == 0:
        x //= 2
    q = 3
    while q * q <= x:
        while x % q == 0:
            out[q] = out.get(q, 0) + 1
            x //= q
        q += 2
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def complete_group(X, T, Tmax):
    """Seed {1..X}; for odd primes p <= X (decreasing) and depths e (decreasing) add helpers n in (T, Tmax] with v_p(n) = e,
    every other odd prime l | n having l <= p and l^v(n) <= X, so that the sum becomes a dyadic rational (Lemma 'Descent')."""
    group = set(range(1, X + 1))
    total = sum(a_term(n) for n in group)
    ps = [p for p in primes_upto(X) if p > 2]
    pool_factor = {n: odd_part_primes(n) for n in range(T + 1, Tmax + 1)}
    used = set(group)
    for p in sorted(ps, reverse=True):
        e = 0
        q = 1
        while q * p <= X:
            q *= p
            e += 1
        while e >= 1:
            q = p ** e
            s = total * q
            assert vp(s, p) >= 0 if s != 0 else True, "invariant v_p >= -e violated"
            target = (-s.numerator * pow(s.denominator, -1, p)) % p if s != 0 else 0
            cands = []
            for n, fac in pool_factor.items():
                if n in used or fac.get(p, 0) != e:
                    continue
                if any(l > p or l ** v > X for l, v in fac.items()):
                    continue
                r = (q * a_term(n))
                assert vp(r, p) >= 0
                cands.append((n, r.numerator * pow(r.denominator, -1, p) % p))
            # subset-sum DP over F_p with parent pointers, taking candidates in increasing order of n
            reach = {0: None}
            for n, r in sorted(cands):
                for x in list(reach):
                    y = (x + r) % p
                    if y not in reach:
                        reach[y] = (x, n)
                if target in reach:
                    break
            assert target in reach, ("bank does not cover", p, e)
            chosen = []
            x = target
            while reach[x] is not None:
                x, n = reach[x]
                chosen.append(n)
            for n in chosen:
                used.add(n)
                group.add(n)
                total += a_term(n)
            assert vp(total, p) >= -(e - 1) if total != 0 else True
            e -= 1
    assert is_dyadic(total), "group sum is not dyadic"
    return group, total


# ------------------------------------------------------------------ 3. factorial impossibility, finite instances
def smooth(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def prime_factors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def factorial_group_sum(G, b):
    from math import factorial
    return sum(F(1, factorial(n) * b ** n) for n in G)


def in_ring(x, b):
    """x in Z[1/b]: the denominator has only prime factors dividing b."""
    d = F(x).denominator
    return all(b % p == 0 for p in prime_factors(d))


def main():
    audit()
    print("[1] scalar subset-sum bank {B^m/m : h <= m < 2h} over F_p, every B (exact exhaustive search)")
    tab = bank_table(251)
    sentinels = [p for p, h in tab.items() if h is None]
    good = {p: h for p, h in tab.items() if h is not None}
    mx = max(good.values())
    print("   primes 5..251: no universal width below p/2 for p in %s" % sentinels)
    print("   least universal width h(p): max over the remaining primes is %d (at p = %s)" % (mx, [p for p, h in good.items() if h == mx][:3]))
    print("   h(p) for p = 101, 151, 199, 251: %s" % [tab[p] for p in (101, 151, 199, 251)])
    for p, h in good.items():
        assert 2 ** h >= p, (p, h)
    print("   counting lower bound 2^h >= p holds for every listed h(p)")
    print("   mod p^2 bank {B^m/m^2 : h <= m < 2h}, 2h <= p, least covering width (finite measurement)")
    for p in (37, 43):
        row = []
        for B in (1, 2, 1 + p):
            Q = p * p
            found = None
            for h in range(1, p // 2 + 1):
                vals = [pow(B, m, Q) * pow(m * m, -1, Q) % Q for m in range(h, 2 * h)]
                if covers(Q, vals):
                    found = h
                    break
            row.append((B, found))
        print("   p=%d: (B, least h) = %s" % (p, row))

    print("[2] the descent lemma replayed at small cutoffs (T = X^2, banks in (T, 4T])")
    for X in (4, 8, 16):
        group, total = complete_group(X, X * X, 4 * X * X)
        M = max(group)
        assert M <= 16 * X * X
        den = F(total).denominator
        print("   X=%2d: group of %d indices closes at %d (<= 4X^2 = %d); reduced denominator 2^%d" % (X, len(group), M, 4 * X * X, den.bit_length() - 1))

    print("[3] Fermat self-similarity and the odd denominator of the aggregate")
    for p in (3, 5, 7, 11, 13):
        for e in (1, 2):
            for m in (1, 2, 4, 5):
                if m % p:
                    lhs = p ** e * a_term(p ** e * m)
                    assert vp(lhs, p) >= 0
                    num, den = lhs.numerator, lhs.denominator
                    rhs = F(1, m * 2 ** m)
                    assert (num * pow(den, -1, p) - rhs.numerator * pow(rhs.denominator, -1, p)) % p == 0
    print("   p^e a_{p^e m} is p-integral and congruent to 1/(m 2^m) mod p for p <= 13, e <= 2, small m")
    group, total = complete_group(8, 64, 256)
    M = max(group)
    N = M
    P = sum(a_term(n) for n in range(1, N + 1))
    D = total  # one completed dyadic group, all of whose indices are <= N
    U = P - D
    def odd_den(x):
        d = F(x).denominator
        while d % 2 == 0:
            d //= 2
        return d
    assert odd_den(U) == odd_den(P)
    print("   conservation: odd part of den(P_N - D_N) equals that of den(P_N) at N = %d" % N)
    for N in (50, 100, 150, 200):
        P = sum(a_term(n) for n in range(1, N + 1))
        for p in primes_upto(N):
            if p > 2 and 2 * p > N:
                assert P.denominator % p == 0
    print("   every odd prime p in (N/2, N] divides den(P_N) for N = 50, 100, 150, 200")

    print("[4] factorial rows: finite instances of the top-pair lemma")
    from math import factorial
    for b in (2, 3, 5, 6):
        ps = prime_factors(b * (b + 1))
        pairs = [t for t in range(2, 20001) if smooth(t - 1, ps) and smooth(t, ps)]
        print("   b=%d: largest t <= 20000 with t-1 and t both %s-smooth is %d" % (b, ps, max(pairs)))
        if b == 2:
            assert max(pairs) == 9
    found = []
    for mask in range(1, 1 << 16):
        G = [n + 1 for n in range(16) if mask >> n & 1]
        if len(G) >= 2 and in_ring(factorial_group_sum(G, 2), 2):
            found.append(max(G))
    assert found and max(found) <= 9, max(found) if found else None
    singles = [t for t in range(1, 17) if in_ring(factorial_group_sum([t], 2), 2)]
    assert singles == [1, 2], singles
    print("   b=2: all %d subsets of {1..16} checked; groups of size >= 2 with sum in Z[1/2] have top <= %d; admissible singletons %s" % ((1 << 16) - 1, max(found), singles))

    print("[5] selective localization and pole tests for Li_3(2/3), Li_4(3/4)")
    x3 = lambda n: F(2, 3) ** n * F(1, n ** 3)
    vals = {n: vp(x3(n), 2) for n in range(1, 256)}
    mn = min(vals.values())
    assert mn == -2 and [n for n, v in vals.items() if v == mn] == [4], mn
    pole = sum(x3(n) for n in range(1, 256) if vals[n] < 0)
    assert vp(pole, 2) == -2
    print("   Li_3(2/3): 2-adic poles at n in %s, the unique deepest pole is n = 4 and the pole sum is not 2-integral" % [n for n in vals if vals[n] < 0])
    G = [5, 10, 30, 90]
    s = sum(x3(n) for n in G)
    den = s.denominator
    assert den == 3 ** 96, den
    for n in (1, 2, 3, 4):
        assert F(x3(n)).denominator and all(q in (2, 3) for q in prime_factors(x3(n).denominator))
    print("   Z[1/6]: {1},{2},{3},{4} are singletons and the four-term group {5,10,30,90} has reduced denominator 3^96")
    x4 = lambda n: F(3, 4) ** n * F(1, n ** 4)
    neg = [n for n in range(1, 256) if vp(x4(n), 3) < 0]
    assert neg == [3], neg
    s = sum(x4(n) for n in (1, 2, 3, 4))
    assert s.denominator == 2 ** 16 * 3, s.denominator
    print("   Li_4(3/4): the only 3-adic pole for n <= 255 is n = %d; {1,2,3,4} sums to denominator 2^16 * 3" % neg[0])
    assert 4 * 3 + 3 == 15 and 4 * 4 + 3 == 19
    print("   exponents 4s+3 (elementary joint bank of Theorem C): s = 3 gives 15, s = 4 gives 19")

    print("[6] elementary joint bank (Theorem C): Chebyshev-type bound and explicit sufficient widths")
    primes = primes_upto(3000)
    prod = 1
    pi_idx = 0
    for x in range(1, 3001):
        while pi_idx < len(primes) and primes[pi_idx] <= x:
            prod *= primes[pi_idx]
            pi_idx += 1
        assert prod < 4 ** x, x
    print("   Lemma 4.1 upper bound: the product of all primes <= x is < 4^x for every 1 <= x <= 3000")
    for S, A in ((1, 1), (2, 1), (1, 2)):
        row = []
        for bp in (256, 512, 1024):
            r = 2 * S * A * bp + 2
            J = 2 ** 20 * r * r
            assert J % (8 * r) == 0
            M0 = J // 2 + 1
            found = None
            for k in range(1, 400):
                H = 2 ** k
                X_ok = H >= J * 2 ** 20 and H > 32 * 34 * J * J and 2 * H < 2 ** (bp - 1)
                lhs = 4 * S * A * bp * (34 * J) ** (2 * S) * J * H.bit_length() * 8 * (8 * M0).bit_length()
                if X_ok and lhs <= H:
                    found = k
                    break
            assert found is not None
            row.append((bp, found))
        print("   S=%d, A=%d: least k with H = 2^k satisfying all four sufficient inequalities, for bit lengths 256/512/1024: %s" % (S, A, row))
    assert 210 + 1 + 1 < 2 ** 17
    print("   final contradiction 2^17 r > 300 r log 2 + log r + r/2 holds (log 2 < 7/10, log r < r)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
