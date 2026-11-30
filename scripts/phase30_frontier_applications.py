"""Exact finite checks for notes/phase30/arithmetic-applications.md.

Run with python -B scripts/phase30_frontier_applications.py.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, isqrt

from phase25_euler_theta import euler_square, factors


def floor(x):
    return x.numerator // x.denominator


def check_collisions():
    x, h = 131072, 4  # A deliberately fixed test window, not an asymptotic H.
    omega = [0] * (x + h + 1)
    for p in range(2, len(omega)):
        if not omega[p]:
            for n in range(p, len(omega), p):
                omega[n] += 1
    sources = range(x // 2 + 1, x + 1)
    ys = [sum(omega[n+d] - omega[n] == 2*d for d in range(1, h+1))
          for n in sources]
    cols = Counter(2*n - omega[n] for n in range(x // 2 + 1, x + h + 1))
    marked = sum(y > 0 for y in ys)
    assert sum(ys)**2 <= marked * sum(y*y for y in ys)
    assert marked <= sum(r-1 for r in cols.values()) <= 2*sum(r//2 for r in cols.values())
    print(f"F1 x={x} H={h}: pairs={sum(ys)}, marked={marked}, sum Y^2={sum(y*y for y in ys)}")


def check_lambert(k, blocks=96):
    q = 2**k
    # Independent verification by rounding every original positive summand down.
    scale = q**(blocks + 8)
    terms = blocks + 8
    total = sum(scale // (q**j + 1) for j in range(1, terms+1))
    direct_lo = F(total, scale)
    direct_hi = F(total + terms + 1, scale)
    exact_prefix = floor(direct_lo * q**blocks)
    assert exact_prefix == floor(direct_hi * q**blocks)
    partial = F(0)
    certified = ones = transitions = 0
    for m in range(blocks):
        upper = partial + F(1, q**m * (q-1))
        lower = upper - F(1, q**(2*m) * (q*q-1))
        factor = q**(m+1)
        lo, hi = floor(factor * lower), -floor(-factor * upper) - 1
        if lo == hi:
            digit = lo % q
            assert digit == exact_prefix // q**(blocks-1-m) % q
            certified += 1
            ones += digit.bit_count()
            transitions += ((digit ^ (digit >> 1)) & (q//2-1)).bit_count()
        partial += F(1, q**(m+1)+1)
    print(f"F2 Q={q}: {certified}/{blocks} certified blocks, {ones} ones, "
          f"{transitions} internal transitions")


def check_divisors():
    count = 0
    for odd in range(1, 2048, 2):
        powers = factors(odd)
        if all(e == 1 for e in powers.values()):
            tau = 7 * 2**len(powers)
            assert tau.bit_count() == 3 and tau == (8 << len(powers)) - (1 << len(powers))
            count += 1
    c = F(1339116, 10**6)
    lower = 1 - (4*c - F(3, 160))/6
    assert lower > 1 - 4*c/6 > 0
    print(f"F3 {count} squarefree odd parts below 2048; k=6 certified lower bound > {lower}")


def ground(m):
    a = isqrt(2*m*m)
    return 2*(m+2)**2 > (a+3)**2 and 2*(m+1)**2 < (a+2)**2


def check_pell():
    visits = [n for n in range(1025) if ground(1 << n)]
    jumps = 0
    for n, successor in zip(visits, visits[1:]):
        if successor == n+1:
            continue
        jumps += 1
        t = 1 << (n+1)
        a = isqrt(2*t*t)
        p = a + (8*t*t > (2*a+1)**2)
        defect = abs(p*p - 2*t*t)
        gap = successor - n
        assert p % 2 == 1 and defect > 0
        # epsilon * 2^(gap-2) < boundary < epsilon * 2^(gap-1).
        # boundary in [s^2,s]; defect/t = (sqrt(2)+p/t)*epsilon.
        ratio = F(defect * 2**gap, t)
        assert F(1, 2) < ratio < 8
    print(f"F4 n=0..1024: {len(visits)} returns, {jumps} complete nontrivial excursions")


def mobius(a, x):
    return (a + x) / (1 + a*(a+x))


def square_weyl_moment():
    """Enclose the actual four-term binary Weyl moment for the x^2 chart."""
    left, right = F(1, 3), F(3, 4)
    # Nearest grid angle and Taylor's theorem. The Archimedean bounds
    # 333/106 < pi < 355/113 give angle error < 1/10000 on [-1/2,1/2].
    cosine = {}
    for j in range(-128, 129):
        angle = F(2*355*j, 113*256)
        value = sum((-1)**i * angle**(2*i)/factorial(2*i) for i in range(10))
        cosine[j] = F(floor(value * 10**6), 10**6)
    assert F(4**20, factorial(20)) < F(1, 10**6)
    # Rounding to nearest grid costs <= 2*pi/512. The total error is < 1/64.
    assert F(44, 7*512) + F(1, 10000) + F(2, 10**6) < F(1, 64)
    means = []
    for leading in (1,2):
        total = 0
        for suffix in product((1,2), repeat=6):
            z = left
            for digit in reversed((leading,) + suffix):
                z = mobius(digit, z)
            terms = []
            for b in range(1,4):
                for a in range(b):
                    phase = ((2**b - 2**a)*z*z) % 1
                    j = floor(256*phase + F(1, 2))
                    terms.append(cosine[j if j <= 128 else j-256])
            total += F(1, 4) + sum(terms)/8
        means.append(total/64)
    # The squared coordinate has Lipschitz constant <= 2, and max gap 7.
    error = F(6, 8)*(F(1, 64) + 7*14*(right-left)/4**7)
    assert means[0]+error < means[1]-error or means[1]+error < means[0]-error
    bounds = [(floor(1000*(v-error)), -floor(-1000*(v+error))) for v in means]
    print(f"F5 E[|S_4(x^2)|^2 | first symbol 1 or 2], thousandths: {bounds}")


def check_selector():
    left, right = F(1, 3), F(3, 4)
    assert left < mobius(2, left) < mobius(2, right) < mobius(1, left) < mobius(1, right) < right
    for word in product((1, 2), repeat=6):
        lo, hi = left, right
        for digit in word:
            lo, hi = mobius(digit, lo), mobius(digit, hi)
        assert hi-lo <= (right-left)/4**len(word)
    # Check exact fair splits against a known ideal potential, with deliberately
    # perturbed approximations. V is a finite positive leaf observable here.
    ideal = [1+F((37*i+11) % 31, 7) for i in range(64)]
    levels = [ideal]
    while len(levels[-1]) > 1:
        row = levels[-1]
        levels.append([(a+b)/2 for a, b in zip(row[::2], row[1::2])])
    capital = [F(1)]
    loss = F(1)
    for d, row in enumerate(reversed(levels[:-1])):
        error = F(1, 2**(d+5))
        approx = [a + (-1)**i * error for i, a in enumerate(row)]
        loss *= (1-error)/(1+error)
        new = []
        for i, prior in enumerate(capital):
            a, b = approx[2*i:2*i+2]
            children = [2*prior*v/(a+b) for v in (a,b)]
            assert sum(children) == 2*prior
            new.extend(children)
        capital = new
        assert all(c >= loss*v/levels[-1][0] for c,v in zip(capital,row))
    print("F5 64 disjoint-code cylinder paths tested; 63 rational fair splits and telescoping bounds")
    square_weyl_moment()


def check_reciprocal():
    u = 1
    for k in range(1, 7):
        t = 3**k
        b = t * 2**t
        next_u = 3*2**(2*t)*u + 1
        a = F(u, b)
        eps = F(1, 3*t*2**(3*t))
        z = 1/a - eps/(a*a)
        num = 3**(k-1)*(3*2**(2*t)*u - 1)
        assert z * 2**t == F(num, u*u) and gcd(num, u*u) == 1
        next_a = F(next_u, 3*t * 2**(3*t))
        assert next_a == a+eps
        tail = F(2, 9*t*2**(9*t))
        bound = 24**3*eps**2 + 24**2*tail
        assert z-bound <= 1/(next_a+tail) <= 1/next_a <= z+bound
        assert num % u == (-3**(k-1)) % u
        u = next_u
    print("F6 reciprocal: six exact modulus-square reductions and two-sided remainder enclosures")


def check_euler():
    limit = 6000
    coeff = euler_square(limit)
    support = [i for i in range(1, limit+1) if coeff[i]]
    # t=1/2 for this finite sample. Include the coefficient at zero as predecessor.
    h = limit // (2*len(support))
    for sign in (1,-1):
        gaps = [n-prev for prev,n in zip([0]+support, support) if sign*coeff[n] > 0]
        clipped = sum(min(g,h) for g in gaps)
        overshoot = sum(max(0,g-h) for g in gaps)
        assert sum(gaps) == clipped + overshoot
        print(f"F6 Euler sign={sign:+d} N={limit} H={h}: clipped={clipped}, overshoot={overshoot}")


if __name__ == "__main__":
    check_collisions()
    for width in (3, 6):
        check_lambert(width)
    check_divisors()
    check_pell()
    check_selector()
    check_reciprocal()
    check_euler()
