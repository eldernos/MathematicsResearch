"""Finite checks for the Phase 62 multibase note. No asymptotic inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
import sys


counts = Counter()


def check(group, ok, *witness):
    if not ok:
        raise ArithmeticError((group, witness))
    counts[group] += 1


def valuation(n, p):
    if n == 0:
        raise ValueError("zero has no finite valuation")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def floor_log(b, n):
    k = 0
    while n >= b:
        k += 1
        n //= b
    return k


def digits(b, a, length):
    out = []
    for _ in range(length):
        a, d = divmod(a, b)
        out.append(d)
    if a:
        raise ValueError("overflow")
    return out[::-1]


def changes(word):
    return [k for k in range(1, len(word)) if word[k - 1] != word[k]]


def approx(b, word, cut):
    """Numerator on the true last-change grid, followed by the repeated digit."""
    k = max(changes(word[:cut + 1]), default=0)
    value = 0
    for digit in word[:k]:
        value = b * value + digit
    r = (b - 1) * value + word[k]
    return k, r, F(r, (b - 1) * b**k)


def norm_product(values, primes, special):
    """Coordinate forms except that the first at special is replaced by the sum."""
    z = [F(v) for v in values]
    total = sum(z)
    result = abs(total if special == 0 else z[0])
    for v in z[1:]:
        result *= abs(v)
    for p in primes:
        vs = [total if special == p else z[0], *z[1:]]
        if not all(vs):
            return F(0)
        result *= F(p)**sum(valuation(v.denominator, p) - valuation(v.numerator, p)
                            for v in vs)
    return result


def reverse_tests():
    # Test the equal-support case FIRST, including both orientations.
    for n in (32, 80, 192, 512, 1024):
        # 1/6^n in the first orientation. The padded h is precisely (5.1).
        N = 2 * n
        C = 5  # 6^2 < 12^2 < 6^3
        h = floor_log(12, 6**(2*N - n + C - 1)) - 1
        rp = 11 * 12**h // 6**n
        check("padded (5.3)", h >= n and 5 * 12**h * 11 == rp * 6**n * 5
              and valuation(5, 2) == valuation(5, 3) == 0, n)
        for den, b, m, p, exponent, expected in (
                (6**n, 12, n, 2, 2, 11 * 2**n),
                (12**n, 6, 2*n, 3, 1, 5 * 3**n)):
            word = digits(b, b**m // den, m) + [0]
            k, r, q = approx(b, word, m)
            check("true (6,12) prefixes", (k, r, q) == (m, expected, F(1, den))
                  and valuation(r, p) == n and r % b != 0, n, b)
            rev = word[:m][::-1]
            coeff = [-rev[0]] + [rev[j-1] - rev[j] for j in range(1, m)]
            coeff.append(rev[-1])
            check("reversed identity", sum(v*b**j for j, v in enumerate(coeff)) == r
                  and {m-j for j in changes(rev)} == set(changes(word)) - {m}, n, b)
            changed = set(changes(word))
            for J in range(1, m):
                H = 2 * (J + 2)
                if H >= m or b**(J+2) >= p**n:
                    continue
                hits = [j for j in range(J, H) if rev[j] != rev[j+1]]
                check("reversed windows", hits and all(m-1-j in changed
                      for j in hits) and p**(exponent*(H+1)) > b**(J+2), m, J)
            # One product-of-forms test with a small initial coordinate.
            u, end = 2, min(m-1, n // exponent - 1)
            A = sum(coeff[j]*b**j for j in range(u+1))
            zs = [A] + [coeff[j]*b**j for j in range(u+1, end+1) if coeff[j]]
            bound = F(abs(A), p**(exponent*(end+1)))
            for j in range(u+1, end+1):
                if coeff[j]:
                    bound *= abs(coeff[j])
            check("reverse S-product", A % b and sum(zs) % p**(exponent*(end+1)) == 0
                  and norm_product(zs, (2, 3), p) <= bound, n, b)
    check("advantaged primes", 3**2 > 6 and 4**2 > 12 and 6 < 12 < 6**2)


def gap(points, den):
    """N(1-D) by the range of the empirical CDF minus the identity."""
    N = len(points)
    levels = [i*den - N*t for i, t in enumerate(sorted(points))]
    return F(N) - F(max(levels) + den - min(levels), den)


def clearance_and_packing():
    for b in range(2, 17):
        for d, e in product(range(b), repeat=2):
            if d == e:
                continue
            lo, hi = F(b*d+e, b*b), F(b*d+e+1, b*b)
            distance = min(max(lo-F(a, b-1), F(a, b-1)-hi, 0) for a in range(b))
            check("two-digit cylinders", min(lo, 1-hi) >= F(1, b*b)
                  and (b-1)*distance >= F(1, b*b), b, d, e)
        for K in range(1, 9):
            ell = F(1, b**(K+2))
            check("short arc", b**(K-1)*b*ell == F(1, b*b), b, K)
    # Independent check via all directed closed arcs with endpoints at samples.
    for pts in product(range(5), repeat=4):
        best = min(F(4 * ((v-u) % 5), 5)
                   + sum((w-u) % 5 > (v-u) % 5 for w in pts)
                   for u, v in product(pts, repeat=2))
        check("exact arc cost", gap(pts, 5) == best, pts)
    for b in (2, 3, 6, 10, 12, 15):
        for den in (97, 301, 1009):
            N = 8192
            pts = [37]
            for _ in range(N):
                pts.append(pts[-1]*b % den)
            word = [b*t // den for t in pts]
            actual = gap(pts[:-1], den)
            for K in (1, 2, 3, 5):
                selected = []
                covered = set()
                for k in changes(word):
                    if k < K or (selected and k - selected[-1] < K):
                        continue
                    selected.append(k)
                    covered.update(range(k-K, k))
                    residue = ((b-1)*pts[k-1]) % den
                    check("sample lag", min(residue, den-residue)*b*b >= den, b, k)
                lower = min(F(N, b**(K+2)), N//2, len(selected)*K)
                check("disjoint packing", selected and len(covered) == len(selected)*K
                      and min(covered) >= 0 and max(covered) < N and actual >= lower,
                      b, den, K)


def forward_tests():
    bases = (6, 10, 15)
    check("setwise only", gcd(*bases) == 1 and gcd(6, 10) == 2
          and gcd(6, 15) == 3 and gcd(10, 15) == 5)
    L = lcm(*(b-1 for b in bases))
    for ns in product(range(9), repeat=3):
        grid = gcd(*((b-1)*b**n for b, n in zip(bases, ns)))
        check("setwise grids", L % grid == 0, ns)
    for b, c in ((6, 12), (2, 3), (6, 10), (6, 15), (10, 15)):
        L = lcm(b-1, c-1)
        primes = [p for p in (2, 3, 5) if b*c % p == 0]
        for d, f in ((b, c), (c, b)):
            # v_p(d)/log d > v_p(f)/log f, tested without logarithms
            check("prime dominance", any(f**valuation(d, p) > d**valuation(f, p)
                                         for p in primes), d, f)
        for T in (8, 12, 24, 48, 80):
            # Scales measured in bits. All words are prefixes of sqrt(2)-1.
            z0 = F(0)
            rest = []
            D = 1
            A = 1
            for d, sign in ((b, 1), (c, -1)):
                u = floor_log(d, 2**T)
                v = floor_log(d, 2**(5*T))
                Q = d**(v+1)
                word = digits(d, isqrt(2*Q*Q) - Q, v+1)
                q = approx(d, word, u)[2]
                D *= d**v
                z0 += sign*L*q
                tail = F(0)
                for j in range(u+1, v+1, 4):
                    k = min(j+3, v)
                    a = sum((word[i]-word[i-1])*d**(k-i) for i in range(j, k+1))
                    if a:
                        check("cluster size", abs(a) < d**(k-j+1), d, j)
                        a *= sign*(L//(d-1))
                        A *= abs(a)
                        rest.append(F(a, d**k))
                        tail += rest[-1]
                check("telescoping", sign*L*(approx(d, word, v)[2]-q) == tail, d, v)
            z = [z0, *rest]
            if not z0:
                check("coincident grids", (b, c, T, q) == (10, 15, 12, F(466, 1125)),
                      b, c, T, q)
            else:
                check("distinct grids", rest and abs(z0)*2**(2*T) >= 1, b, c, T)
            check("forward error", abs(sum(z))*2**(5*T) <= 2*L, b, c, T)
            zz = [v*D for v in z]
            val = norm_product(z, primes, 0)
            check("forward S-product", all(v.denominator == 1 for v in zz)
                  and val == norm_product(zz, primes, 0)
                  and val <= abs(sum(z))*2**(2*T)*A, b, c, T)


def grouped_tests():
    for a, r in product((2, 3, 6), (1, 2, 5, 17)):
        b = a**r
        for N in (*range(2, 38), 63, 64, 65, 85, 127, 128, 255, 256, 257, 512):
            K = 1 + floor_log(b, N-1)
            M = N + K
            raw = [0]*(r*M)
            j = 4
            while j <= len(raw):
                raw[j-1] = 1
                j *= j
            prefix = 0
            for digit in raw:
                prefix = a*prefix + digit
            word = digits(b, prefix, M)
            nonzero = [i+1 for i, v in enumerate(word) if v]
            check("grouped digits", nonzero == sorted({i//r+1 for i, v in enumerate(raw)
                  if v}) and b**(K-1) < N <= b**K, a, r, N)
            spoiled = {n for j in nonzero for n in range(max(0, j-K), min(j, N))}
            check("grouped coverage", len(spoiled) <= K*len(nonzero), a, r, N)
            den = b**M
            pt = prefix
            pts = []
            unit = 1
            for n in range(N):
                pts.append(pt)
                # Actual numerator in [pt,pt+unit), by the infinite omitted tail.
                if n in spoiled:
                    ok = pt*b**K >= den
                else:
                    ok = (pt+unit)*b**K <= den
                check("half-open zero test", ok and pt+unit <= den, a, r, N, n)
                pt = pt*b % den
                unit *= b
            check("truncation gap", gap(pts, den) <= len(spoiled) + F(N, b**K)
                  <= K*len(nonzero) + 1, a, r, N)


def schedules(b, cuts, length):
    """All maximal constant-run words with exactly these cuts."""
    ends = [0, *cuts, length]
    den = b**length
    for ds in product(range(b), repeat=len(ends)-1):
        if any(d == e for d, e in zip(ds, ds[1:])):
            continue
        num = 0
        for d, i, k in zip(ds, ends, ends[1:]):
            num = num*b**(k-i) + d*((b**(k-i)-1)//(b-1))
        check("schedule reconstruction", changes(digits(b, num, length)) == cuts,
              b, cuts, length)
        yield F(num, den), F(num+1, den)


def fibonacci_tests():
    # A test of exact finite cylinder intersections, not of all possible alignments.
    cuts = {2: [], 3: []}
    now, nxt, previous = 1, 2, 1
    result = []
    for step in range(8):
        d = 3 - step % 2
        cuts[d].append(1 + floor_log(d, 2**now - 1))
        horizon = d**cuts[d][-1]
        check("nested horizons", previous < horizon and horizon//d < 2**now <= horizon)
        previous = horizon
        blocks = [list(schedules(b, cuts[b], floor_log(b, horizon)+1))
                  for b in (2, 3)]
        count = sum(max(a, c) < min(e, f)
                    for (a, e), (c, f) in product(*blocks))
        result.append(count)
        now, nxt = nxt, now+nxt
    check("schedule obstruction", result[0] > 0 and result[-1] == 0, result)
    return result


def log_bounds(q):
    # log(q) = 2 sum z^(2j+1)/(2j+1), with a geometric tail majorant
    z = (q-1)/(q+1)
    s = 2*sum(z**(2*j+1)/(2*j+1) for j in range(20))
    return s, s + 2*z**41/(41*(1-z*z))


def coefficients():
    for r, lo, hi, floor1000 in ((2, 1618033, 1618034, 2078),
                                 (3, 1324717, 1324718, 3556),
                                 (4, 1220744, 1220745, 5013)):
        left, right = F(lo, 10**6), F(hi, 10**6)
        check("root brackets", left**r < 1+left and right**r > 1+right and right < 2, r)
        check("GF coefficients", F(floor1000, 1000) < 1/log_bounds(right)[1]
              < 1/log_bounds(left)[0] < F(floor1000+1, 1000), r)
    check("doubling coefficient", F(1442, 1000) < 1/log_bounds(F(2))[1]
          < 1/log_bounds(F(2))[0] < F(1443, 1000))
    for k in range(2, 12):
        for j in range(2, 20):
            u = (k+1)*2**(j-1)-k
            check("doubling ranges", 2*u+k == (k+1)*2**j-k and u >= 2**(j-1), k, j)


def main():
    reverse_tests()
    clearance_and_packing()
    forward_tests()
    grouped_tests()
    coefficients()
    intersections = fibonacci_tests()
    lines = ["Finite certificate | Phase 62 W1-C1 | integer/Fraction",
             *(f"{name}: {n}" for name, n in sorted(counts.items())),
             "Fibonacci intersections: " + ",".join(map(str, intersections)),
             f"PASS {sum(counts.values())} checks"]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
