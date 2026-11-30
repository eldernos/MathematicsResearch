"""Exact finite certificates for notes/phase30/pi-factorial-algebraic.md.

Run with python -B scripts/phase30_classical_frontiers.py (standard library).
Positions start at 1. All bounds, floors and comparisons use integers or Fraction.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, gcd, isqrt


def floor(x):
    return x.numerator // x.denominator


def valuation(n, base):
    """Largest k with base**k dividing a positive integer; base may be composite."""
    assert n > 0 and base > 1
    k = 0
    while n % base == 0:
        n //= base
        k += 1
    return k


def bbp_parts(m):
    return tuple(F(c, 16**m * (8*m + j)) for c, j in ((4, 1), (-2, 4), (-1, 5), (-1, 6)))


def bbp_bounds(m):
    return (F(16, 16**m) / (8*m + F(98, 15))**2,
            F(16, 16**m * (8*m + 1)**2))


@cache
def bbp_prefix(m):
    return tuple(sum((bbp_parts(j)[i] for j in range(m)), F(0)) for i in range(4))


def atan_box(a, m):
    s = sum((F((-1)**j, (2*j+1) * a**(2*j+1)) for j in range(m)), F(0))
    t = s + F((-1)**m, (2*m+1) * a**(2*m+1))
    return min(s, t), max(s, t)


def machin_box(m):
    lo, hi = atan_box(5, m)
    other_lo, other_hi = atan_box(239, m)
    return 16*lo - 4*other_hi, 16*hi - 4*other_lo


@cache
def bellard_box(m):
    weights = ((-32, 4, 1), (-1, 4, 3), (256, 10, 1), (-64, 10, 3),
               (-4, 10, 5), (-4, 10, 7), (1, 10, 9))
    s = sum(F(c * (-1)**j, 64 * 1024**j * (h*j+k))
            for j in range(m) for c, h, k in weights)
    radius = F(362 * 1024, 64 * 1023 * 1024**m * (4*m+1))
    return s - radius, s + radius


@cache
def kernel_box(m):
    # P(u)=u(u-1); (c-P(u))/(a^2+u)=a^2+1-u. Integrate u=t^2.
    s = F(0)
    error = F(0)
    for w, a in ((24, 3), (28, 7)):
        c = a*a*(a*a+1)
        for j in range(m):
            s += F(w, c**(j+1)) * sum(
                (-1)**(j-i) * comb(j, i) *
                (F(a*a+1, 2*(j+i)+1) - F(1, 2*(j+i)+3)) for i in range(j+1))
        error += F(w, a*a * (4*c)**m)
    return (s-error, s) if m % 2 else (s, s+error)


def certified_stage(bound, b, n, start=0):
    m = start
    while bound(m) * b**(n+1) > 1:
        m += 1
    return m


def check_pi():
    ref_lo, ref_hi = machin_box(140)
    target = F(28, 9)   # 3.111... in decimal
    previous_shifted = None
    for m in range(81):
        s = sum(bbp_prefix(m))
        lo, hi = bbp_bounds(m)
        assert s + lo < ref_lo < ref_hi < s + hi
        bracket = sum(bbp_parts(m)) * 16**m
        assert bracket > sum(bbp_parts(m+1)) * 16**(m+1) > 0
        assert bracket == F(120*m*m+151*m+47, (8*m+1)*(2*m+1)*(8*m+5)*(4*m+3))
        assert bracket.denominator % 2 == 1
        bits = 4*m + 3*(8*m+5).bit_length()  # ceil(log2(8m+6))
        grid = 2**bits
        shift = floor(grid*(target-ref_hi))
        assert shift == floor(grid*(target-ref_lo))
        shifted = s + F(shift, grid)
        assert lo < target-shifted < hi
        if previous_shifted is not None:
            assert previous_shifted < shifted
        previous_shifted = shifted
        den, new_den = s.denominator, shifted.denominator
        assert den >> valuation(den, 2) == new_den >> valuation(new_den, 2)
        for p in (7, 11, 13, 17, 19, 23, 29, 31):
            depths = [valuation(8*m+j, p) for j in (1, 4, 5, 6)]
            assert valuation(bracket.denominator, p) == max(depths)
    for b, end in ((2, 192), (16, 96), (10, 96)):
        prev = None
        hist = Counter()
        symbols = []
        for n in range(end+1):
            m = certified_stage(lambda j: bbp_bounds(j)[1], b, n)
            scale = b**n
            parts = tuple(scale * z for z in bbp_prefix(m))
            p = floor(sum(parts))
            q = tuple(map(floor, parts))
            carry = p - sum(q)
            x = floor(scale*ref_lo)
            assert x == floor(scale*ref_hi) and 0 <= x-p <= 1 and 0 <= carry <= 3
            if prev is not None:
                old_p, old_q, old_carry, old_x = prev
                a = p - b*old_p
                assert a == sum(v-b*u for u, v in zip(old_q, q)) + carry-b*old_carry
                assert 0 <= a <= b and x-b*old_x == a+(x-p)-b*(old_x-old_p)
                if a == b-1:
                    assert old_x-old_p == x-p
                if a == b:
                    assert old_x-old_p == 1 and x == p
                hist[a] += 1
                symbols.append(a)
            prev = (p, q, carry, x)
        print(f"BBP base {b}, {end} innovations: {dict(sorted(hist.items()))}")
        if b == 10:
            hits = [k for k, (a, nxt) in enumerate(zip(symbols, symbols[1:]), 1)
                    if a == 7 and nxt < 9]
            assert all(floor(10**k*ref_lo) % 10 == 7 for k in hits)
            assert hits == [39, 47, 56, 66]
            print(f"Decimal 7 from adjacent BBP anchors, positions 1..{end-1}: {hits}")

    # Align independent intervals by decimal precision. Strictly interior reference
    # checks also catch coefficient signs and off-by-one truncation errors.
    counts = Counter()
    constructors = (bellard_box, machin_box, kernel_box)
    stages = [0]*len(constructors)
    disagreements = []
    for k in range(1, 97):
        scale = 10**k
        m = certified_stage(lambda j: bbp_bounds(j)[1], 10, k)
        s = sum(bbp_prefix(m))
        boxes = [(s, s+bbp_bounds(m)[1])]
        for i, box in enumerate(constructors):
            while True:
                lo, hi = box(stages[i])
                if (hi-lo)*scale*10 <= 1:
                    break
                stages[i] += 1
            boxes.append((lo, hi))
        assert all(lo < ref_lo < ref_hi < hi for lo, hi in boxes)
        lo, hi = max(z[0] for z in boxes), min(z[1] for z in boxes)
        joined = floor(scale*lo) == floor(scale*hi)
        solo = any(floor(scale*l) == floor(scale*h) for l, h in boxes)
        assert joined == solo
        counts["intersection certifies prefix"] += joined
        if len({floor(scale*l) for l, _ in boxes}) > 1:
            disagreements.append(k)
            assert max(floor(scale*l) for l, _ in boxes) == floor(scale*ref_lo)
    assert counts["intersection certifies prefix"] == 96 and disagreements == [31, 76, 96]
    print(f"Four pi enclosures, decimal positions 1..96: {dict(counts)}, "
          f"lower-prefix disagreements {disagreements}")


def factorial_bounds(m):
    first = F(1, factorial(m+1))
    return first, first * F(m+2, m+1)


def check_factorial():
    nums = [1]
    for m in range(1, 401):
        nums.append(m*nums[-1]+1)
        for q in (2, 4, 8, 9, 25, 27, 35, 49, 125):
            assert (nums[m]-nums[m % q]) % q == 0
        s = F(nums[m], factorial(m))
        assert s.denominator == factorial(m) // gcd(factorial(m), nums[m])
        for p in (2, 3, 5, 7, 11):
            if p <= m < p*p:
                d, r = divmod(m, p)
                lhs = s*p**d
                rhs = F((-1)**d, factorial(d)) * F(nums[r], factorial(r))
                assert (lhs-rhs).numerator % p == 0
    ref = F(nums[-1], factorial(400))
    ref_hi = ref + factorial_bounds(400)[1]
    for b in (2, 10):
        stage, blocks = 0, {}
        for n in range(601):
            stage = certified_stage(lambda m: factorial_bounds(m)[1], b, n, stage)
            blocks.setdefault(stage, []).append(n)
        corrected = 0
        largest = 0
        below_median = 0
        for m, positions in blocks.items():
            s = F(nums[m], factorial(m))
            lo, hi = factorial_bounds(m)
            assert s+lo < ref < ref_hi < s+hi
            prefixes = [floor(b**i*s) for i in positions]
            exact = [floor(b**i*ref) for i in positions]
            assert all(x == floor(b**i*ref_hi) for i, x in zip(positions, exact))
            cs = [x-p for p, x in zip(prefixes, exact)]
            count = min(len(cs), 1+valuation(prefixes[-1]+1, b)) if cs[-1] else 0
            assert cs == [0]*(len(cs)-count) + [1]*count
            corrected += count
            largest = max(largest, len(cs))
            for n in positions:
                # Z_n <= 1/2 iff (b*r_n)^2*(m+1) >= 1.
                factor = b**(2*n+2)*(m+1)
                comparison = factor*(ref-s)**2 >= 1
                assert comparison == (factor*(ref_hi-s)**2 >= 1)
                below_median += comparison
        print(f"e base {b}, positions 0..600: {len(blocks)} stages, longest observed "
              f"block {largest}, {corrected} outstanding prefix corrections, "
              f"{below_median} log margins <= 1/2")


def root_prefix(d, scale):
    root = isqrt(d*scale*scale)
    return (scale+root)//2 if d == 5 else root


def root_transform(d, x):
    return (1+x)*F(1, 2) if d == 5 else x


def binomial_box(d, m):
    a = isqrt(d)+1
    z = F(a*a-d, a*a)
    term = F(d, a)
    s = F(0)
    for j in range(m):
        s += term
        term *= z*F(2*j+1, 2*j+2)
    return root_transform(d, s), root_transform(d, s + term/(1-z))


def pell_height(m):
    weights = [1, 2]
    while weights[-1] <= m:
        weights.append(2*weights[-1]+weights[-2])
    for j in range(len(weights)-1, -1, -1):
        c, m = divmod(m, weights[j])
        if c:
            height = j+1
    return height


def ground(m, u):
    return 2*(m+2)**2 > (u+3)**2 and 2*(m+1)**2 < (u+2)**2


def check_return_gaps(d):
    def phi_polynomial(v, scale):
        return v*v-scale*v-scale*scale

    scale = 2**480
    numerator = isqrt(d*scale*scale)
    lo = root_transform(d, F(numerator, scale))
    hi = root_transform(d, F(numerator+1, scale))
    # The ground test in linear form is (M+i)*alpha > u+j and (M+k)*alpha < u+l.
    i, j, k, l = {2: (2, 3, 1, 2), 3: (1, 2, 3, 6), 5: (1, 2, 2, 4)}[d]
    returns = []
    for n in range(321):
        m = 2**n
        u = root_prefix(d, m)
        if d == 5:
            inside = phi_polynomial(u+j, m+i) < 0 < phi_polynomial(u+l, m+k)
        else:
            inside = d*(m+i)**2 > (u+j)**2 and d*(m+k)**2 < (u+l)**2
        certain = (m+i)*lo > u+j and (m+k)*hi < u+l
        possible = (m+i)*hi > u+j and (m+k)*lo < u+l
        assert inside == certain == possible
        if inside:
            t = 2*u+1
            defect = abs(t*t-2*m*t-4*m*m) if d == 5 else abs(t*t-4*d*m*m)
            returns.append((n, m, defect))
    for (n, m, defect), (next_n, _, _) in zip(returns, returns[1:]):
        normalized = F(2**(next_n-n)*defect, m)
        assert F(1, 4) <= normalized <= 64
    return len(returns)-1


def check_roots():
    for d, first, period in ((2, 1, (2,)), (3, 1, (1, 2)), (5, 1, (1,))):
        lo, hi = binomial_box(d, 260)
        scale = 2**128
        assert floor(scale*lo) == root_prefix(d, scale) == floor(scale*hi)
        upper = F(isqrt(d)+1)
        for _ in range(8):
            lower = d/upper
            assert lower*lower < d < upper*upper
            upper = (upper+lower)*F(1, 2)
        assert (floor(scale*root_transform(d, lower)) == root_prefix(d, scale)
                == floor(scale*root_transform(d, upper)))
        p0, q0, p1, q1 = 0, 1, 1, 0
        for j in range(129):
            a = first if j == 0 else period[(j-1) % len(period)]
            p0, p1 = p1, a*p1+p0
            q0, q1 = q1, a*q1+q0
            norm = p1*p1-(p1*q1+q1*q1 if d == 5 else d*q1*q1)
            assert norm == ((-1)**(j+1) if d != 3 else (-2 if j % 2 == 0 else 1))
        assert floor(scale*F(p0, q0)) == root_prefix(d, scale) == floor(scale*F(p1, q1))
        for b in (2, 10):
            for n in range(81):
                m = b**n
                u, v = root_prefix(d, m), root_prefix(d, b*m)
                if d == 5:
                    residual, linear = m*m+m*u-u*u, 2*u-m
                else:
                    residual, linear = d*m*m-u*u, 2*u
                t = v-b*u
                assert 0 <= t < b and t*(b*linear+t) <= b*b*residual < (t+1)*(b*linear+t+1)
    print("Complete gap-defect comparisons through shift 320, sqrt2/sqrt3/phi:",
          [check_return_gaps(d) for d in (2, 3, 5)])
    heights = []
    min_defect = None
    for n in range(321):
        m = 2**n
        u = root_prefix(2, m)
        defect = abs(8*m*m-(2*u+1)**2)
        residual = 2*m*m-u*u
        assert defect == abs(4*(residual-u)-1)
        assert (isqrt(defect)**2 == defect) == (n == 0)
        assert ground(m, u) == (pell_height(m) == 1)
        if ground(m, u):
            h = pell_height(2*m)
            heights.append(h)
            min_defect = defect if min_defect is None else min(min_defect, defect)
    p, q = 1, 0
    for j in range(1, 33):
        p, q = 3*p+4*q, 2*p+3*q
        m = q//2
        u = root_prefix(2, m)
        assert ground(m, u) and 2*u+1 == p and 8*m*m-p*p == -1
        assert pell_height(2*m) == 2*j
    print(f"sqrt2 start 1, shifts 0..320: {len(heights)} returns, "
          f"maximum post-return height {max(heights)}, minimum absolute odd defect {min_defect}")
    print("sqrt2 adjustable starts: 32 unit defects, post-return heights 2,4,...,64")


def check_apery():
    def magnitude(k):
        return F(5, 2*k**3*comb(2*k, k))
    def partial(k):
        return sum((-1)**(j-1)*magnitude(j) for j in range(1, k+1))
    ref_lo, ref_hi = partial(160), partial(161)
    for m in range(1, 63):
        j = 2*m+1
        term = magnitude(j)
        assert magnitude(j+1)/term == F(j**3, 2*(j+1)**2*(2*j+1)) < F(1, 4)
        s = partial(2*m)
        assert s+term-magnitude(j+1) < ref_lo < ref_hi < s+term
    # Independent Dirichlet-series integral test.
    s = sum(F(1, j**3) for j in range(1, 501))
    assert s+F(1, 2*501**2) < ref_lo < ref_hi < s+F(1, 2*500**2)
    print("zeta(3): 62 paired alternating tail boxes, independent 500-term integral enclosure")


if __name__ == "__main__":
    check_pi()
    check_factorial()
    check_roots()
    check_apery()
