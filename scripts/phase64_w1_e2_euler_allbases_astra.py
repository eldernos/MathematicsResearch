"""Exact finite checks for Phase 64 E2. No assertions or floating arithmetic."""
from fractions import Fraction as Q
from math import factorial, gcd


def check(ok, *context):
    if not ok:
        raise ArithmeticError(context)


def val(x, p):
    check(x != 0)
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


D, E = [1, 1], [1, 3]
for i in range(1, 400):
    for row in (D, E):
        row.append((4*i+2)*row[-1]+row[-2])


def series(p, r, prec):
    # All j >= stop have slope*j - 2 >= prec.
    slope = Q(2, p) + Q(2, p*p) - Q(1, p-1)
    stop = -(-(prec+2) // slope)
    mod = p**prec
    out = [0]*(2*stop)
    poly = [1]
    for j in range(stop):
        if j:
            for a in (r-j+1, r+j):
                poly = [x*a + y*p*p for x, y in zip(poly+[0], [0]+poly)]
        f = factorial(j)
        v = val(f, p)
        lower = 2*j//p + 2*j//(p*p) - v
        check(lower >= slope*j-2 and lower >= 0)
        check(all(x % p**(lower+v) == 0 for x in poly), p, r, j)
        unit = (-1)**j * pow(f//p**v, -1, mod)
        for i, x in enumerate(poly):
            out[i] = (out[i] + x//p**v * unit) % mod
    return out


def interpolation(p):
    prec = 12 if p == 2 else 7
    mod = p**prec
    hist = {}
    detmax = 0
    for r in range(1, p*p+1):
        x, y = (series(p, i, prec) for i in (r, r-1))
        k = r+p*p
        detmax = max(detmax, val(D[r]*D[k-1]-D[k]*D[r-1], p))
        for a, h in ((1, 0), (1, 1), (1, -1), (2, 3), (D[r-1], -D[r])):
            c = [(a*u-h*v) % mod for u, v in zip(x, y)]
            for t in range(3):
                n = r+p*p*t
                z = 0
                for w in reversed(c):
                    z = (z*t+w) % mod
                check(z == (-1)**n*(a*D[n]+h*D[n-1]) % mod)
            # Rightmost point on the lowest horizontal support line.
            heights = [val(w, p) if w else prec for w in c]
            m = min(heights)
            check(m < prec, p, r, a, h)
            d = max(i for i, v in enumerate(heights) if v == m)
            hist[d] = hist.get(d, 0)+1
            roots = [t for t in range(p)
                     if sum((c[i]//p**m)*t**i for i in range(d+1)) % p == 0]
            check(len(roots) <= d)
            if a == D[r-1] and h == -D[r]:
                check(0 in roots)
    print("prime", p, "det-max", detmax, "Strassmann", sorted(hist.items()))


def factorial_box(m):
    a = 1
    for i in range(1, m+1):
        a = i*a+1
    return a, factorial(m)


def repeats():
    a, f = factorial_box(80)
    for b, n, h in ((7, 1, 19), (7, 2, 133), (14, 1, 38)):
        q = b**n
        check(max(abs(q*x-h*f) for x in (a, a+1))*q < 10*f)
        check(h*D[2] == q*E[2] and (h % b == 0) == (n == 2))
    check(gcd(38, 14) == 2)
    check(all(gcd(d, 30) == 1 for d in D))
    print("coincidences U=10: 19/7 133/49 38/14")


def schedule(b, power):
    # ln 2 via twice atanh(1/3), bounding the tail geometrically.
    n = 2**power
    lo = power*sum(Q(2, (2*j+1)*3**(2*j+1)) for j in range(24))
    hi = lo + power*Q(9, 4*3**49)
    seed = int(lo**2)+1
    check(hi**2 < seed)
    k = 0
    while b**(k+2)*(b+1)*hi**3 <= n:
        k += 1
    check(k > 0 and b**(k+2)*(b+1)*lo**3 > n)
    return n, seed, k


def chain(b, power, limit):
    n, seed, k = schedule(b, power)
    a, f = factorial_box(5000)
    scale = b**(limit+40)
    low = (b-1)*a*scale//f
    check(low == (b-1)*(a+1)*scale//f)
    # Enclose every row in units 1/B by long division.
    B = b**40
    phase = low//b**limit
    rest = low % (scale//B)
    digits = [0]*limit
    for j in range(limit-1, -1, -1):
        rest, digits[j] = divmod(rest, b)
    u = seed
    prev = None
    plus = minus = edges = matching = starts = 0
    check(b**(7*seed) > B**8)  # gamma_j < 1/B for j >= seed
    for j in range(limit):
        phase = phase*b + digits[j]
        i = j+1
        if i < u:
            continue
        m = (2*phase+B)//(2*B)
        r = phase-m*B
        check(-B <= 2*r and 2*(r+1) <= B and (r >= 1 or r <= -2))
        lo, hi = sorted((abs(r), abs(r+1)))
        hit = lo*(b+1) >= B
        check(hit or hi*(b+1) <= B)
        if i == u:
            starts += 1
            sign = 1 if r > 0 else -1
            start_m, start_lo, start_hi = m, lo, hi
            if prev:
                old, t, old_m, eps, left, right = prev
                carry = eps*(m-b**(i-old)*old_m)
                check(i == t+k and carry > 0)
                y0, y1 = sorted((carry*B+eps*r, carry*B+eps*(r+1)))
                check(left <= y0 < y1 <= right)
                check(y0*(b+1) >= B*b**k and y1*(b+1) <= B*b**(k+1))
                if t == old:
                    check(2*y1 <= B*b**k)
                # Both signed boxes miss the open exceptional clips.
                check(left >= b**(i-old) and lo >= 1)
                edges += 1
                matching += edges % 2
                plus += eps > 0
                minus += eps < 0
        if hit:
            v = i+k
            d = b**(v-u)
            prev = u, i, start_m, sign, start_lo*d, start_hi*d
            u = v
            if v >= n-1:
                break
    check(edges == starts-1 and plus*minus > 0 and matching == starts//2)
    if limit == n:
        check(u >= n-1)
    print("base N limit seed K starts +/- rejected matching next",
          b, n, limit, seed, k, starts, plus, minus, edges, matching, u)


if __name__ == "__main__":
    for prime in (2, 3, 5, 7, 11):
        interpolation(prime)
    repeats()
    chain(2, 15, 32768)
    for base in (2, 3, 10):
        for exponent in (24, 28):
            chain(base, exponent, 8192)
