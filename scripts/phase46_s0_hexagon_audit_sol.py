#!/usr/bin/env python3
"""Replay bounded arithmetic checks for the Hexagon audit's conditional deductions."""

from fractions import Fraction
from math import gcd


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def floor(value):
    return value.numerator // value.denominator


def distance_to_integer(value):
    return abs(value - floor(value + Fraction(1, 2)))


def atanh_interval(r, terms):
    z = (r - 1) / (r + 1)
    power = abs(z)
    partial = Fraction(0)
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z * z
    error = 2 * power / ((2 * terms + 1) * (1 - z * z))
    return (partial, partial + error) if z >= 0 else (-partial - error, -partial)


def atan_interval(denominator, pairs):
    power = Fraction(1, denominator)
    partial = Fraction(0)
    for k in range(2 * pairs):
        partial += (-1) ** k * power / (2 * k + 1)
        power /= denominator ** 2
    return partial, partial + power / (4 * pairs + 1)


def pi_interval():
    tangent = Fraction(1, 5)
    for _ in range(2):
        tangent = 2 * tangent / (1 - tangent * tangent)
    correction = Fraction(1, 239)
    require(tangent - correction == 1 + tangent * correction, "Machin tangent identity")
    lo5, hi5 = atan_interval(5, 128)
    lo239, hi239 = atan_interval(239, 32)
    require(0 < 4 * lo5 - hi239 < 4 * hi5 - lo239 < 1, "Machin angle branch")
    return 16 * lo5 - 4 * hi239, 16 * hi5 - 4 * lo239


def affine_interval(interval, u, v):
    lo, hi = interval
    return tuple(sorted((u * lo + v, u * hi + v)))


def prefix_floors(interval, base, length):
    lo, hi = interval
    result = []
    for k in range(length + 1):
        scale = base ** k
        left, right = floor(scale * lo), floor(scale * hi)
        require(left == right and left < scale * lo < scale * hi < left + 1,
                f"unresolved base-{base} prefix at {k}")
        result.append(left)
    return result


def runs(digits):
    start = 0
    for end in range(1, len(digits)):
        if digits[end] != digits[start]:
            yield start, end
            start = end
    yield start, len(digits)


def check_periods(interval, base, floors, digits):
    lo, hi = interval
    cases = 0
    for a in range(0, 96, 3):
        for period in range(1, 9):
            factor = base ** period - 1
            q = base ** a * factor
            word = floors[a + period] - base ** period * floors[a]
            p = floors[a] * factor + word
            y = Fraction(p, q)
            require(0 <= word <= factor and q % factor == 0, "repetend encoding")
            for length in range(period, 25):
                if digits[a:a + length] != [digits[a + k % period] for k in range(length)]:
                    continue
                cell = floors[a + length]
                scale = base ** (a + length)
                require(cell <= scale * y <= cell + 1, "closed periodic cylinder")
                error = max(abs(lo - y), abs(hi - y))
                require(error < Fraction(1, scale), "periodic error")
                require(distance_to_integer(q * lo) <= q * error, "scaled periodic error")
                cases += 1
    return cases


def check_period_boundaries():
    base, start, length = 10, 3, 16
    scale = base ** (start + length)
    for digit in (0, 9):
        # Repeating zeros and nines reaches opposite ends of the closed cell.
        q = (base - 1) * base ** start
        model = Fraction(-731 * (base - 1) + digit, q)
        endpoint = scale * model
        require(endpoint == floor(endpoint), "constant repetend boundary")
        offset = Fraction(1 if digit == 0 else -1, 2 * scale)
        cell = floor(scale * (model + offset))
        require(cell == endpoint - (digit == 9), "one-sided floor at boundary")
        require(abs(offset) < Fraction(1, scale), "periodic cylinder width")

    digits = [d for j in range(1, 9) for d in [0, 1] * (2 ** j) + [0, 0]]
    require(max(e - a for a, e in runs(digits)) == 3, "bounded-run period counterexample")
    a = 0
    for j in range(1, 9):
        length = 2 ** (j + 1)
        require(digits[a:a + length] == [0, 1] * (length // 2) and length >= a // 2,
                "long period-two blocks")
        a += length + 2


def check_prefixes():
    log2 = atanh_interval(Fraction(2), 512)
    log32 = atanh_interval(Fraction(3, 2), 512)
    intervals = (
        ("pi", pi_interval()),
        ("log(2)", log2),
        ("log(3/2)", log32),
        ("log(2/3)", atanh_interval(Fraction(2, 3), 512)),
        ("-7 log(3/2)/3 + 2/5", affine_interval(log32, Fraction(-7, 3), Fraction(2, 5))),
    )
    for name, interval in intervals:
        for base in (2, 10):
            floors = prefix_floors(interval, base, 257)
            digits = [n - base * m for m, n in zip(floors, floors[1:])]
            require(all(0 <= d < base for d in digits), "greedy digit bounds")
            edges = list(runs(digits))
            require(sum(e - a for a, e in edges) == len(digits), "prefix run partition")
            changes = sum(a != 0 for a, _ in edges)
            require(changes == sum(d != e for d, e in zip(digits, digits[1:])),
                    "run-to-transition count")
            for d in range(base):
                require(changes <= 2 * sum(k != d for k in digits), "change incidence")
            periods = check_periods(interval, base, floors, digits)
            require(periods > 0, "missing period checks")
            print(f"{name}, base {base}: 257 digits, {changes} transitions, {periods} periodic prefixes checked")
    return log2


def check_wraps(interval):
    lo, hi = interval
    floors = prefix_floors(interval, 2, 384)
    digits = [n - 2 * m for m, n in zip(floors, floors[1:])]
    heads = Fraction(0)
    opposite = Fraction(0)
    flags = {}
    for n in range(1, 384):
        scale = 2 ** n
        heads = 2 * heads + Fraction(1, n)
        opposite = 2 * opposite + Fraction(1, n * (n + 1))
        delta = Fraction(1, n + 1)
        require(heads + opposite == scale - delta, "head telescope")
        t_lo, t_hi = scale * lo - heads, scale * hi - heads
        v_lo, v_hi = scale * (1 - hi) - opposite, scale * (1 - lo) - opposite
        require(Fraction(1, n + 2) < t_lo <= t_hi < delta, "positive tail bounds")
        require(Fraction(1, (n + 2) * (n + 3)) < v_lo <= v_hi < delta / (n + 2),
                "negative tail bounds")
        plus = floors[n] - floor(heads)
        minus = scale - floors[n] - 1 - floor(opposite)
        require(plus in (0, 1) and minus in (0, 1), "wrap carry range")
        require(plus + minus == (heads - floor(heads) > 1 - delta), "rational mark")
        require(not plus or digits[n] == 0, "positive sign")
        require(not minus or digits[n] == 1, "negative sign")
        flags[n] = plus + minus
    for a, e in runs(digits):
        if e == len(digits):
            break
        lo_exit = 2 ** e * lo - floors[e]
        hi_exit = 2 ** e * hi - floors[e]
        xi = (lo_exit, hi_exit) if digits[a] == 0 else (1 - hi_exit, 1 - lo_exit)
        require(Fraction(1, 2) <= xi[0] <= xi[1] < 1, "opposite exit digit")
        for n in range(max(1, a), e):
            h = e - n
            lo_phase, hi_phase = 2 ** n * lo - floors[n], 2 ** n * hi - floors[n]
            distance = ((lo_phase, hi_phase) if digits[a] == 0 else
                        (1 - hi_phase, 1 - lo_phase))
            require(distance == tuple(z / 2 ** h for z in xi), "exit-distance identity")
            if Fraction(1, 2 ** (h + 1)) >= Fraction(1, n + 1):
                require(flags[n] == 0, "unwrapped suffix")
    print(f"log(2): {sum(flags.values())} wrapped and {len(flags) - sum(flags.values())} unwrapped shifts through 383")


def check_slabs():
    for k, c, lam in (
        (Fraction(3, 2), Fraction(2), Fraction(5, 4)),
        (Fraction(9, 8), Fraction(5, 4), Fraction(17, 16)),
        (Fraction(33, 32), Fraction(17, 16), Fraction(65, 64)),
    ):
        require(1 < k < c and 1 < lam < c / k, "slab parameters")
        first = 32
        i = 0
        completed = 0
        charge = 0
        while completed < 32:
            m, stop = floor(c ** i), floor(c ** (i + 1))
            i += 1
            h = (m + 1).bit_length() - 2
            target = -floor(-lam * m)
            if m < first or target - m < h or k * target > stop:
                continue
            require(2 ** (h + 1) <= m + 1 < 2 ** (h + 2), "binary slab floor")
            a = first
            while a < target:
                a = floor(k * a)
            e = a
            require(target <= e <= stop and e - m >= h, "first endpoint placement")

            a = first
            pieces = []
            segments = 0
            while a < e:
                nxt = floor(k * a)
                require(a < nxt <= k * a, "finite run growth")
                segments += 1
                require(nxt <= first * k ** segments, "iterated run bound")
                if nxt > m:
                    pieces.append(nxt - max(m, a))
                a = nxt
            require(a == e and sum(pieces) == e - m, "clipped partition")
            require(m <= first * k ** segments, "finite transition lower bound by cross powers")
            slab_charge = sum(min(h, size) for size in pieces)
            require(slab_charge >= min(h, sum(pieces)) == h, "slab charge")
            # Both distances exceed the tail bound at the final h shifts of each piece.
            require(Fraction(1, 2 ** (h + 1)) >= Fraction(1, m + 1), "slab tail clearance")
            charge += h
            completed += 1
        print(f"K={k}, C={c}: {completed} finite slabs, minimum summed charge {charge}")


def check_support_and_guards():
    prod = 2 * 3 * 5
    for e2 in (0, 1, 39, 90):
        for e3 in (0, 1, 57):
            for e5 in (0, 1, 72):
                exponents = (e2, e3, e5)
                q = 2 ** e2 * 3 ** e3 * 5 ** e5
                require(2 ** sum(exponents) <= q <= prod ** sum(exponents),
                        "support height")
                for j in (1, 4, 23, 64):
                    k = sum(exponents) // j + 1
                    e = [n // k + 1 for n in exponents]
                    b = 2 ** e[0] * 3 ** e[1] * 5 ** e[2]
                    require(all(1 <= t <= j for t in e), "bounded covering exponents")
                    Q = b ** k
                    require(2 <= b <= prod ** j and Q % q == 0 and q <= Q <= q * prod ** k,
                            "smooth covering")
                    require(Fraction(-7 * (Q // q), Q) == Fraction(-7, q), "covering lift")
                    # For delta=1/2, this finite sufficient budget implies Q <= q^(3/2).
                    if prod ** (2 * k) <= q:
                        require(Q ** 2 <= q ** 3, "covering inflation budget")
    require(Fraction(5, 4) * Fraction(6, 5) < Fraction(8, 5), "exponent slack")
    for b in (2, 3, 10):
        for period in range(1, 7):
            for a in (0, 3, 16, 32, 55):
                q = (b ** period - 1) * b ** a
                L = a // 2 + 1
                if q ** 5 < b ** (4 * (a + L)):
                    require(Fraction(1, b ** (4 * (a + L))) < Fraction(1, q ** 5),
                            "period contradiction budget")
    for a in (1, 5, 40):
        for w in (1, 4, 8):
            m = a + w
            for c in (1, 3, 12):
                q = c * 2 ** m
                if c ** 5 < 2 ** m:
                    require(q ** 5 < 2 ** (6 * m), "scaled guard constant absorption")
                    require(Fraction(1, 2 ** (6 * m)) < Fraction(1, q ** 5),
                            "scaled clearance")
                for p in (-7, 0, 1, q - 1, q):
                    for numer, denom in ((-7, 3), (5, 11)):
                        v = Fraction(2, 5)
                        u = Fraction(numer, denom)
                        xi = Fraction(17, 23)
                        y = u * xi + v
                        signed_q = numer * v.denominator * q
                        P = denom * (p * v.denominator - v.numerator * q)
                        require(abs(signed_q) == abs(numer) * v.denominator * q,
                                "affine support")
                        require(abs(xi - Fraction(P, signed_q)) * abs(u) == abs(y - Fraction(p, q)),
                                "affine error identity")
            for q in (3, 33, 2 ** m, 7 * 2 ** (m // 2)):
                for p in (-7, 0, 1, q - 1):
                    y = Fraction(p, q)
                    scale = 2 ** m
                    gap = Fraction(gcd(q, scale), q * scale)
                    cell = floor(scale * y)
                    if scale * y == cell:
                        require(p * scale % q == 0, "grid equality")
                        require(floor(scale * (y - gap / 2)) < cell ==
                                floor(scale * (y + gap / 2)), "boundary direction")
                        continue
                    require(distance_to_integer(scale * y) >= scale * gap, "rational grid gap")
                    for perturbation in (-gap / 2, gap / 2):
                        x = y + perturbation
                        require(floor(scale * x) == cell, "guarded prefix")
                        for depth in range(m + 1):
                            shorter = cell // (2 ** (m - depth))
                            require(floor(2 ** depth * x) == shorter == floor(2 ** depth * y),
                                    "all shallower prefix floors")
                        word = cell % (2 ** w)
                        require(floor(scale * x) % (2 ** w) == word, "guarded word")
                        require(Fraction(word, 2 ** w) <= 2 ** a * x - floor(2 ** a * x)
                                < Fraction(word + 1, 2 ** w), "word cylinder")
    # Exact threshold eligibility via cross powers, with strict and equality controls.
    q = 2 ** 12
    edge = Fraction(1, 2 ** 15)
    require(edge ** 4 == Fraction(1, q ** 5), "exact exponent equality")
    require((edge / 2) ** 4 < Fraction(1, q ** 5) < (2 * edge) ** 4,
            "exact exponent comparisons")
    for precision in (15, 30, 91):
        for m in range(1, precision + 1):
            if 5 * m <= 4 * precision:
                require(Fraction(1, 2 ** (4 * precision)) <= Fraction(1, 2 ** (5 * m)),
                        "simultaneous guarded depth")


def main():
    check_period_boundaries()
    log2 = check_prefixes()
    check_wraps(log2)
    check_slabs()
    check_support_and_guards()
    print("Phase 46 S0.3 exact replay passed")


if __name__ == "__main__":
    main()
