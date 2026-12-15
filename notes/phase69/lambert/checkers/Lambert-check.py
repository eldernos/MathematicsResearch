"""Exact subprobability enclosures for five specified Poisson carry laws.
Python 3.10+, standard library. Run: python -I -B Lambert-check.py
See Benchmark-Review.md for hypotheses and derivation. No assertions about
the arithmetic transfer are tested here. No empirical digits are sampled.
"""
from fractions import Fraction
from math import factorial, isqrt

D = 10**24          # denominator for all stored subprobabilities
P = 1_000_000       # largest prime considered
B = 255             # cutoff on odd products and individual marks
K = 15              # largest Poisson count
M = 7               # bits in the grid for the discrepancy check


def require(condition):
    if not condition:
        raise ArithmeticError("certificate check failed")


def odd(x):
    return x // (abs(x) & -abs(x)) if x else 0


def lower(weights, divisor):
    out = {i: w // divisor for i, w in weights.items() if w >= divisor}
    require(0 < sum(out.values()) <= D)
    return out


def odd_product():
    # For primes > P we keep only exponents 0 or 1 (joint mass >= 1-1/P).
    prime = bytearray([1]) * (P + 1)
    for p in range(2, isqrt(P) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((P - p*p) // p + 1)
    w = {1: D * (P - 1) // P}
    for p in range(P, 2, -1):
        if not prime[p]:
            continue
        # Common denominator p^(h+1), combine v=0,1 into 1-p^-2.
        h = 2 if p > 2000 else 28
        den = p ** (h + 1)
        f = {1: den - den // (p*p)}
        for v in range(2, h + 1):
            y = odd(v + 1)
            f[y] = f.get(y, 0) + (p - 1) * p**(h - v)
        nxt = {}
        for x, a in w.items():
            for y, b in f.items():
                if x*y <= B:
                    nxt[x*y] = nxt.get(x*y, 0) + a*b
        w = lower(nxt, den)
    return w


def marks(w, case):
    if case == "star":
        return {1: D}
    if case == "plus_star":
        return {-1: D // 4, 0: D // 4, 1: D // 2}
    if case == "odd":
        return w
    require(case in ("ordinary", "plus"))
    out = {}
    for v in range(41):
        y = odd(v + 1 if case == "ordinary" else 1 - v)
        for x, a in w.items():
            if abs(x*y) <= B:
                out[x*y] = out.get(x*y, 0) + a * 2**(40 - v)
    return lower(out, 2**41)


def column(m, stretch, cap):
    e_lower = sum(Fraction((-1)**j, factorial(j)*stretch**j) for j in range(30))
    term = {0: int(D * e_lower)}
    total = term.copy()
    for k in range(1, K+1):
        out = {}
        for x, a in term.items():
            for y, b in m.items():
                if abs(x+y) <= cap:
                    out[x+y] = out.get(x+y, 0) + a*b
        if max(out.values(), default=0) < k * D * stretch:
            break  # omit this and every higher Poisson count
        term = lower(out, k * D * stretch)
        for x, a in term.items():
            total[x] = total.get(x, 0) + a
    require(0 < sum(total.values()) <= D)
    return total


def tail_error(stretch, length):
    return 10 * Fraction(8*stretch - 3, 8*stretch)**length


def carry_law(s, count, cap):
    # Polynomial packing. The sum of ALL product coefficients is at most
    # D^2, so no digit can overflow into its neighbor. Inputs use offset cap.
    size = (2 * D.bit_length() + 7) // 8
    def pack(a):
        return int.from_bytes(b''.join(a.get(i, 0).to_bytes(size, 'little')
                                       for i in range(-cap, cap+1)), 'little')
    fixed = pack(s)
    carry = {0: D}
    for j in range(count):
        raw = (pack(carry) * fixed).to_bytes((4*cap+2)*size, 'little')
        out = {}
        for i in range(-cap, cap+1):
            p = 2*(i+cap)*size
            out[i] = (int.from_bytes(raw[p:p+size], 'little') +
                      int.from_bytes(raw[p+size:p+2*size], 'little'))
        if j == 0 or j == count-1:
            direct = {}
            for x, a in carry.items():
                for y, b in s.items():
                    z = (x+y)//2
                    direct[z] = direct.get(z, 0) + a*b
            require(out == {i: direct.get(i, 0) for i in out})
        carry = lower(out, D)
    return carry


def bounds(s, stretch, cap, grid):
    length = 30 * stretch
    m = M if grid else 1
    n = 2**m
    carry = carry_law(s, length-m, cap)
    # Assemble the first m columns from least to most significant, modulo n.
    w = {}
    for x, a in carry.items():
        w[x % n] = w.get(x % n, 0) + a
    for j in range(m):
        out = {}
        for x, a in w.items():
            for y, b in s.items():
                z = (x + (y << j)) % n
                out[z] = out.get(z, 0) + a*b
        w = lower(out, D)
    missing = 1 - Fraction(sum(w.values()), D)
    error = tail_error(stretch, length)
    zero = Fraction(sum(a for x, a in w.items() if x < n//2), D)
    extra = None
    if grid:
        # Every grid CDF lies between the retained cumulative submass
        # minus error and the same submass plus missing + error.
        h = [Fraction(0)]
        for i in range(n):
            h.append(h[-1] + Fraction(w.get(i, 0), D) - Fraction(1, n))
        margin = missing + 2*error
        spread = max(h) - min(h)
        extra = (max(0, spread - margin), spread + margin + Fraction(2, n))
    return zero-error, zero+missing+error, extra


def display(a, b):
    scale = 10**9
    lo = a * scale
    hi = b * scale
    require(0 < a <= b < 1)
    return f"[0.{lo.__floor__():09d}, 0.{hi.__ceil__():09d}]"


def direct_test(s, a, b, delta):
    # Cross-check k=1 without polynomial packing, using the exact parity
    # formula for column 1 and a different truncation and horizon.
    carry = {0: D}
    for _ in range(23):
        out = {}
        for x, c in carry.items():
            for y, prob in s.items():
                if abs(y) <= 127:
                    t = (x + y) // 2
                    out[t] = out.get(t, 0) + c*prob
        carry = lower(out, D)
    ev = Fraction(sum(w for x, w in carry.items() if x % 2 == 0), D)
    od = Fraction(sum(carry.values()), D) - ev
    lo = (1 + sum((-2*delta)**i / factorial(i) for i in range(24))) / 2
    hi = lo + (2*delta)**24 / (2*factorial(24))
    e = tail_error(1, 24)
    left = ev*lo + od*(1-hi) - e
    right = 1 - ev*(1-hi) - od*lo + e
    require(left > Fraction(1, 2) and max(a, left) <= min(b, right))


def check_coefficients():
    # Check finite identities separately by geometric-series indexing.
    limit = 2048
    rows = [[0]*5 for _ in range(limit+1)]
    for n in range(1, limit+1):
        sf = int(all(n % (i*i) != 0 for i in range(2, isqrt(n)+1)))
        for m in range(n, limit+1, n):
            sign = 1 if (m//n) % 2 else -1
            for j, value in enumerate([1, n % 2, sign, sf, sf*sign]):
                rows[m][j] += value
    for m in range(1, limit+1):
        q = odd(m)
        v = (m//q).bit_length() - 1
        tau = omega2 = 1
        d = 3
        while d <= q:
            if q % d == 0:
                exponent = 0
                while q % d == 0:
                    exponent += 1
                    q //= d
                tau *= exponent+1
                omega2 *= 2
            d += 2
        h = 1 if v == 0 else (0 if v == 1 else -2)
        require(rows[m] == [(v+1)*tau, tau, (1-v)*tau,
                             (1 if v == 0 else 2)*omega2, h*omega2])


def main():
    check_coefficients()
    w = odd_product()
    for case in ("ordinary", "odd", "plus", "star", "plus_star"):
        m = marks(w, case)
        for stretch in range(1, 20):
            grid = (case == "ordinary" and stretch in (2, 3)) or (
                case == "star" and stretch == 1)
            cap = 255 if stretch <= 3 else 63
            s = column(m, stretch, cap)
            a, b, disc = bounds(s, stretch, cap, grid)
            print(case, stretch, "p0", display(a, b), "p1", display(1-b, 1-a),
                  *(["D " + display(*disc)] if disc else []))
            require(a > Fraction(1, 2))
            if stretch == 1:
                delta = Fraction(3, 4) if case in ("plus", "plus_star") else Fraction(1)
                direct_test(s, a, b, delta)
            if case == "ordinary" and stretch == 1:
                require(a <= Fraction(50754579, 10**8) and b >= Fraction(50754291, 10**8))
            if case == "star" and stretch == 1:
                require(a <= Fraction(5140071734830, 10**13) and b >= Fraction(5140071734829, 10**13))
            if disc:
                target = Fraction(994137369, 10**9) if case == "star" else (
                    Fraction(85, 100) if stretch == 2 else Fraction(80, 100))
                require(disc[1] < target)


if __name__ == "__main__":
    main()
