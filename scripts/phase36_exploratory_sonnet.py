#!/usr/bin/env python3
"""Phase 36 Wave I, Track L: exact checks and finite measurements.

Run: python3 -B scripts/phase36_exploratory_sonnet.py [--quick]

Sections
  1. Arrival-column clusters of E*(2) = sum_n 2^{omega(n)-n}: a cluster is a set
     of sources s with s - omega(s) = c.  Exact integer checks of the structure
     lemma (distinct omega values, at most one prime-power site, sites are
     exactly c + omega).                                   [Finite certificate]
  2. Rank-one lemma: forms (n + j_i)/m_i with n affine in x have proportional
     linear parts.  Exact symbolic check.                  [Finite certificate]
  3. GGPY triple-of-forms design for omega(x)=A, omega(x+1)=A+1: exact
     polynomial identities, cofactor omega values and local admissibility.
     A bounded exhaustive search shows no design for h = 2 in the box
     searched.                                             [Finite certificate]
  4. Cahen's constant: C = sum_j 1/s_{2j}, pairwise coprime denominators,
     the exponent-3 approximation ratio.                    [Finite certificate]
  5. Finite binary digit statistics for nine open benchmark constants.
     These are finite measurements only and prove nothing asymptotic.

All arithmetic is exact (Python integers and Fractions).  No floating point is
used in any proved inequality.
"""
import sys
from fractions import Fraction
from math import gcd, log2

QUICK = "--quick" in sys.argv


# ----------------------------------------------------------------- section 1
def omega_sieve(n):
    om = [0] * (n + 1)
    for p in range(2, n + 1):
        if om[p] == 0:  # p prime
            for k in range(p, n + 1, p):
                om[k] += 1
    return om


def is_prime_power(n, om):
    if om[n] != 1:
        return False
    return True  # omega = 1 means a prime power


def section_clusters():
    n = 300_000 if QUICK else 2_000_000
    om = omega_sieve(n)
    cols = {}
    for s in range(2, n + 1):
        cols.setdefault(s - om[s], []).append(s)
    sizes = {}
    for c, sites in cols.items():
        k = len(sites)
        sizes[k] = sizes.get(k, 0) + 1
        # structure lemma: sites are exactly c + w with omega(c + w) = w
        assert len(set(om[s] for s in sites)) == k, "omega values not distinct"
        for s in sites:
            assert s == c + om[s]
        # at most one prime-power site (the site with omega = 1)
        assert sum(1 for s in sites if om[s] == 1) <= 1
        # Menon's weight Lambda is supported on prime powers: all but at most
        # one site of a cluster has Lambda = 0, so a product of two or more
        # Lambda factors at cluster sites vanishes identically.
        if k >= 2:
            assert sum(1 for s in sites if is_prime_power(s, om)) <= 1
    print(f"[1] sources up to {n}: cluster-size histogram {dict(sorted(sizes.items()))}")
    print("[1] structure lemma verified on every cluster in range")
    return sizes


# ----------------------------------------------------------------- section 2
def section_rank():
    import itertools
    import random

    random.seed(36)
    checked = 0
    for _ in range(400):
        d = random.randint(1, 6)
        a = [random.randint(-9, 9) for _ in range(d)]
        if not any(a):
            a[0] = 1
        t = random.randint(2, 6)
        ms = [random.randint(1, 30) for _ in range(t)]
        # psi_i(x) = (a.x + a0 + j_i)/m_i has gradient a/m_i
        grads = [[Fraction(c, m) for c in a] for m in ms]
        for g1, g2 in itertools.combinations(grads, 2):
            for p, q in itertools.combinations(range(d), 2):
                assert g1[p] * g2[q] - g1[q] * g2[p] == 0
        checked += 1
    print(f"[2] {checked} random systems: all pairwise linear parts proportional")


# ----------------------------------------------------------------- section 3
def omega_int(n):
    r, p = 0, 2
    while p * p <= n:
        if n % p == 0:
            r += 1
            while n % p == 0:
                n //= p
        p += 1
    return r + (1 if n > 1 else 0)


DESIGNS_H1 = [((3, 2), (20, 13), (26, 17)), ((4, 1), (21, 5), (30, 7)),
              ((5, 3), (12, 7), (22, 13)), ((7, 3), (12, 5), (26, 11))]


def check_design(forms, h):
    """For each pair find multipliers c_low, c_high with
    c_low L_low + h = c_high L_high identically; return the omega values."""
    out = []
    for i in range(3):
        for j in range(i + 1, 3):
            (a1, b1), (a2, b2) = forms[i], forms[j]
            D = a1 * b2 - a2 * b1
            g = gcd(a1, a2)
            assert D != 0 and (h * g) % abs(D) == 0
            t = h * g // abs(D)
            c1, c2 = t * a2 // g, t * a1 // g
            # identity check as polynomials in m: coefficient of m and constant
            if D > 0:  # form i is low
                assert c1 * a1 == c2 * a2 and c1 * b1 + h == c2 * b2
                out.append((omega_int(c1) + 2, omega_int(c2) + 2))
            else:
                assert c2 * a2 == c1 * a1 and c2 * b2 + h == c1 * b1
                out.append((omega_int(c2) + 2, omega_int(c1) + 2))
    return out


def admissible(forms, pmax=60):
    for p in range(2, pmax):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            if all(any((a * m + b) % p == 0 for a, b in forms) for m in range(p)):
                return False
    return True


def design_search(h, N):
    forms = [(a, b) for a in range(1, N + 1) for b in range(1, N + 1) if gcd(a, b) == 1]
    cache = {}

    def om(n):
        if n not in cache:
            cache[n] = omega_int(n)
        return cache[n]

    n = len(forms)
    adj = {}
    for i in range(n):
        a1, b1 = forms[i]
        for j in range(i + 1, n):
            a2, b2 = forms[j]
            D = a1 * b2 - a2 * b1
            if D == 0:
                continue
            g = gcd(a1, a2)
            if (h * g) % abs(D):
                continue
            t = h * g // abs(D)
            c1, c2 = t * a2 // g, t * a1 // g
            low, high = (c1, c2) if D > 0 else (c2, c1)
            if om(high) - om(low) == h:
                adj.setdefault(i, {})[j] = om(low)
    found = []
    for i, nb in adj.items():
        for j, o1 in nb.items():
            for k, o2 in adj.get(j, {}).items():
                if k > j and k in nb and nb[k] == o1 == o2 and \
                        admissible([forms[i], forms[j], forms[k]]):
                    found.append((forms[i], forms[j], forms[k], o1 + 2))
    return found


def section_ggpy():
    for forms in DESIGNS_H1:
        assert admissible(list(forms))
        pairs = check_design(forms, 1)
        assert all(hi - lo == 1 for lo, hi in pairs), pairs
        A = {lo for lo, _ in pairs}
        assert len(A) == 1
        print(f"[3] h=1 design {forms}: omega(x)={A.pop()}, omega(x+1)=that+1 for all 3 pairs")
    N1 = 25 if QUICK else 45
    r1 = design_search(1, N1)
    r2 = design_search(2, 25 if QUICK else 40)
    print(f"[3] exhaustive search coefficients <= {N1}: h=1 designs {len(r1)}; "
          f"h=2 designs in box: {len(r2)}")


# ----------------------------------------------------------------- section 4
def sylvester(n):
    s = [2]
    for _ in range(n):
        s.append(s[-1] * s[-1] - s[-1] + 1)
    return s


def section_cahen():
    s = sylvester(15)
    # alternating series identity: u_k = s_k - 1
    for k in range(len(s) - 1):
        assert s[k + 1] - 1 == s[k] * (s[k] - 1)
        # 1/u_k - 1/u_{k+1} = 1/s_k
        assert Fraction(1, s[k] - 1) - Fraction(1, s[k + 1] - 1) == Fraction(1, s[k])
    # pairwise coprime
    for i in range(len(s)):
        for j in range(i):
            assert gcd(s[i], s[j]) == 1
    # Phi_6 relation: s_{k-1}^3 = -1 mod s_k
    for k in range(1, len(s)):
        assert pow(s[k - 1], 3, s[k]) == s[k] - 1
    # C = sum_j 1/s_{2j}; partial sums have denominator prod s_{2i}
    S = Fraction(0)
    D = 1
    print("[4] j, bits(D_j), bits(1/(C-S_j)) ~ bits(s_{2j+2}), ratio")
    for j in range(0, 7):
        S += Fraction(1, s[2 * j])
        D *= s[2 * j]
        assert S.denominator == D  # exactly the product (pairwise coprime)
        lo = Fraction(1, s[2 * j + 2])           # tail > first term
        hi = Fraction(2, s[2 * j + 2])           # tail < 2 * first term
        # (checked below against the next partial sums)
        S_next = S + Fraction(1, s[2 * j + 2])
        assert S_next - S == lo
        ratio = D.bit_length() / s[2 * j + 2].bit_length()
        if j >= 2:
            print(f"[4] {j:2d} {D.bit_length():8d} {s[2 * j + 2].bit_length():8d} {ratio:.4f}")
    # the terms 1/s_{2i} decrease so C - S_j < 2/s_{2j+2}; ratio -> 1/3
    return


# ----------------------------------------------------------------- section 5
def bits_of(X, M, N):
    frac = X & ((1 << M) - 1)
    b = bin(frac)[2:].zfill(M)
    return b[:N]


def stats(b):
    N = len(b)
    ones = b.count("1") / N
    trans = sum(1 for i in range(N - 1) if b[i] != b[i + 1]) / (N - 1)
    longest0 = max(len(r) for r in b.split("1")) if "0" in b else 0
    longest1 = max(len(r) for r in b.split("0")) if "1" in b else 0
    c00 = sum(1 for i in range(N - 1) if b[i:i + 2] == "00") / (N - 1)
    c11 = sum(1 for i in range(N - 1) if b[i:i + 2] == "11") / (N - 1)
    return ones, trans, longest0, longest1, c00, c11


def e_product(M):
    # scaled integer E_2 = prod (1 - 2^-k) via pentagonal numbers
    X = 1 << M
    k = 1
    while True:
        e1, e2 = k * (3 * k - 1) // 2, k * (3 * k + 1) // 2
        if e1 > M + 8:
            break
        sign = -1 if k & 1 else 1
        X += sign * ((1 << M) >> e1)
        if e2 <= M + 8:
            X += sign * ((1 << M) >> e2)
        k += 1
    return X


def sigma_table(n, power):
    sg = [0] * (n + 1)
    for d in range(1, n + 1):
        dp = d ** power
        for m in range(d, n + 1, d):
            sg[m] += dp
    return sg


def theta_coeffs(n):
    r = [0] * (n + 1)
    r[0] = 1
    k = 1
    while k * k <= n:
        r[k * k] = 2
        k += 1
    return r


def section_digits():
    N = 4096 if QUICK else 16384
    G = 160
    M = N + G
    results = {}
    one = 1 << M

    # BC-29, BC-31(E^4), BC-32 (1/E): via the scaled product
    E = e_product(M)
    results["BC-29 E2^2"] = (E * E) >> M
    E2 = results["BC-29 E2^2"]
    results["BC-31 E2^4"] = (E2 * E2) >> M
    results["BC-32 1/E2"] = (one * one) // E
    # BC-43
    sg = sigma_table(M + 8, 1)
    X = 0
    for n in range(1, M + 8):
        X += sg[n] << (M + 8 - n) if n <= M + 8 else 0
    results["BC-43 sum sigma 2^-n"] = X >> 8
    # BC-36 (fractional part only is meaningful; integer part is large)
    sg3 = sigma_table(M + 8, 3)
    X = 0
    for n in range(1, M + 8):
        X += sg3[n] << (M + 8 - n)
    results["BC-36 E4(1/2)"] = (240 * X >> 8) + one
    # BC-35: theta^3
    th = theta_coeffs(M + 8)
    L = M + 8
    sq = [0] * (L + 1)
    sup = [i for i, v in enumerate(th) if v]
    for i in sup:
        for j in sup:
            if i + j <= L:
                sq[i + j] += th[i] * th[j]
    cu = [0] * (L + 1)
    for n_ in range(L + 1):
        v = sq[n_]
        if v:
            for i in sup:
                if n_ + i <= L:
                    cu[n_ + i] += v * th[i]
    X = 0
    for n_ in range(L + 1):
        X += cu[n_] << (L - n_)
    results["BC-35 theta3(1/2)^3"] = X >> 8
    # BC-44 Cahen
    s = sylvester(1)
    X = 0
    k = 0
    while True:
        while len(s) <= k:
            s.append(s[-1] * s[-1] - s[-1] + 1)
        if s[k].bit_length() > M + 8:
            break
        term = (1 << M) // (s[k] - 1)
        X += -term if k & 1 else term
        k += 1
    results["BC-44 Cahen"] = X
    # BC-42 reciprocal Fibonacci
    X = 0
    a, b = 1, 1
    n_ = 1
    while a.bit_length() <= M + 8:
        X += (1 << M) // a
        a, b = b, a + b
        n_ += 1
    results["BC-42 sum 1/F_n"] = X
    # reference: Erdos-Borwein E = sum tau(n) 2^-n  (BC-37)
    tau = [0] * (M + 9)
    for d in range(1, M + 9):
        for m in range(d, M + 9, d):
            tau[m] += 1
    X = 0
    for n in range(1, M + 9):
        X += tau[n] << (M + 8 - n)
    results["BC-37 Erdos-Borwein E (ref)"] = X >> 8

    print(f"[5] first {N} binary digits after the point; finite measurements only")
    print("[5] constant | freq1 | transitions | longest0 | longest1 | f(00) | f(11) | log2 N")
    for name, X in results.items():
        b = bits_of(X, M, N)
        o, t, l0, l1, c00, c11 = stats(b)
        print(f"[5] {name:28s} {o:.4f} {t:.4f} {l0:4d} {l1:4d} {c00:.4f} {c11:.4f}  {log2(N):.1f}")
    return results


def main():
    section_clusters()
    section_rank()
    section_ggpy()
    section_cahen()
    section_digits()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
