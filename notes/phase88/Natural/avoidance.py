"""Finite exact controls for signed avoidance and the stabilization recurrence."""
from fractions import Fraction
from hashlib import sha256
from math import ceil, floor, gcd, isqrt, prod
from sys import set_int_max_str_digits


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def primes_below(limit):
    flags = bytearray(b"\1") * limit
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(limit - 1) + 1):
        if flags[p]:
            flags[p * p:limit:p] = bytes(1 + (limit - 1 - p * p) // p)
    result = [p for p in range(2, limit) if flags[p]]
    trial = [p for p in range(2, limit)
             if all(p % d for d in range(2, isqrt(p) + 1))]
    require(result == trial, "prime list")
    return result


def slots(base, classes, past_last, reverse_first=False):
    selected = []
    for k in classes:
        block = [(p, k) for p in past_last if base**(k - 1) <= p < base**k]
        selected.extend(reversed(block) if reverse_first and k == classes[0] else block)
    return selected


def shifted(base, terms):
    """Return the digit count and shift-scaled partial sum by two exact routes."""
    value = Fraction(0)
    digits = sum(k for _, k in terms)
    for p, k in terms:
        value = base**k * value + Fraction(base**(2 * k - 1), p)
    remaining = digits
    direct = Fraction(0)
    for p, k in terms:
        direct += Fraction(base**(remaining + k - 1), p)
        remaining -= k
    require(value == direct, "forward versus termwise history")
    return digits, value


def interval(base, A, denominator, rho):
    center = Fraction(A, denominator)
    return center + rho / base, center + rho


def pair(base, k, primes, reverse_first=False):
    prefix = slots(base, range(1, k), primes)
    terms = slots(base, (k, k + 1), primes, reverse_first)
    require(terms[-1][1] == k + 1 and all(base % p for p, _ in terms),
            "formula requires nonempty last class and off-base terms")
    s, past = shifted(base, prefix)
    D = prod(p for p, _ in prefix if base % p)
    I = int(D * past)
    require(I == D * past and gcd(I, D) == 1, "initialized numerator")
    P = prod(p for p, _ in terms)
    digits, value = shifted(base, terms)
    cancelled = 2 * k + 1
    T = base**(digits - cancelled)
    center = D * value / base**digits
    A = center.numerator
    require(center.denominator == T * P, "exact reduced denominator")
    remaining = digits - cancelled
    for p, length in terms:
        contribution = D * (P // p) * pow(base, remaining + length - 1, p)
        require(contribution % p == A % p != 0, "isolated prime residue")
        remaining -= length
    rho = Fraction(D, base**digits)
    return A, T, P, rho, s, D, I


def open_count(lo, hi):
    return ceil(hi) - floor(lo) - 1


def minimum(lo, hi):
    """Accelerated Farey descent, with an independent determinant certificate."""
    shift = floor(lo)
    u, v = (lo - shift).as_integer_ratio()
    w, z = (hi - shift).as_integer_ratio()
    a, b, c, d = 0, 1, 1, 0
    while True:
        if (a + c) * v <= (b + d) * u:
            step = (b * u - a * v) // (c * v - d * u)
            next_a, next_b = a + step * c, b + step * d
            a, b = next_a, next_b
        elif (a + c) * z >= (b + d) * w:
            step = (c * z - d * w) // (b * w - a * z)
            next_c, next_d = c + step * a, d + step * b
            c, d = next_c, next_d
        else:
            break
        require(step > 0, "nonpositive Farey jump")
    a, c = a + shift * b, c + shift * d
    n, q = a + c, b + d
    require(b * c - a * d == 1 and b * lo >= a and d * hi <= c,
            "Farey bracket")
    require(lo < Fraction(n, q) < hi and gcd(n, q) == 1, "strict witness")
    for v in range(1, min(q, 65)):
        require(open_count(v * lo, v * hi) == 0, "bounded direct avoidance")
    if q <= 10000:
        for v in range(1, q):
            require(open_count(v * lo, v * hi) == 0, "direct minimality")
        require(open_count(q * lo, q * hi) > 0, "direct hit")
    return n, q


def compact(n):
    raw = str(n).encode("ascii")
    if len(raw) <= 100:
        return str(n)
    return f"{len(raw)}chars/{sha256(raw).hexdigest()}"


def largest_power(base, threshold):
    exponent = 0
    while base**(exponent + 1) < threshold:
        exponent += 1
    require(base**exponent < threshold, "no eligible power")
    return exponent


def progression_open(residue, step, lo, hi):
    return open_count((lo - residue) / step, (hi - residue) / step)


def shadows(base, k, data):
    A, T, P, rho, _, D, _ = data
    width = rho * (1 - Fraction(1, base))
    ell = largest_power(base, width * T)
    modulus = P * base**ell
    require(1 <= ell <= largest_power(base, T + 1) and rho < Fraction(1, 768),
            "shadow control domain")
    Y = Fraction(A, T * P)
    integer = floor(Y + Fraction(1, 2))
    bound = 64
    points = (Fraction(integer), Fraction(integer) + Fraction(1, 2 * bound))
    for point in points:
        centered = (point - (1 + Fraction(1, base)) * rho / 2) * T * P
        shadow = A + modulus * floor((centered - A) / modulus + Fraction(1, 2))
        require((shadow - A) % modulus == 0 and gcd(shadow, T * P) == 1,
                "same reduced denominator and congruences")
        shadow_lo, shadow_hi = interval(base, shadow, T * P, rho)
        require(shadow_lo < point < shadow_hi, "mesh covers target")
        if point != integer:
            require(all(open_count(v * shadow_lo, v * shadow_hi) == 0
                        for v in range(1, bound + 1)), "shadow avoidance")
    # At the first coarser mesh, the midpoint between two consecutive
    # interval edges lies in a gap. Verify the missing strict integer.
    step = base * modulus
    gap_point = (Fraction(A, T * P) + (rho + Fraction(step, T * P)
                                      + rho / base) / 2)
    require(progression_open(A, step, (gap_point - rho) * T * P,
                             (gap_point - rho / base) * T * P) == 0,
            "first coarser mesh has a gap")
    print(f"shadows b={base} k={k} ell={ell} slots={ell // (k + 1)} "
          f"signed-hit=1 avoidance-cap={bound} next-mesh-gap=1 D={D}")


def carry_control(base, k, row, next_row, primes):
    data, (n, q) = row
    next_data, _ = next_row
    _, _, _, _, s, D, I = data
    A1, T1, P1, rho1, s1, D1, I1 = next_data
    R = (D1 // D) * base**(s1 - s)
    _, shifted_class = shifted(base, slots(base, (k,), primes))
    L = int(D1 * shifted_class)
    require(I1 == R * I + L and L == D1 * shifted_class, "carry via true history")
    fixed = Fraction(n + q * I, q * D * base**s)
    next_n = R * n - q * L
    require(fixed * D1 * base**s1 - I1 == Fraction(next_n, q), "pullback versus carry")
    reduced = fixed.denominator
    for p, _ in slots(base, range(1, k + 1), primes):
        if base % p:
            require((reduced % p == 0) == (q % p == 0 or
                    (D % p == 0 and (n + q * I) % p != 0)),
                    "support at anchor")
    lo, hi = interval(base, A1, T1 * P1, rho1)
    require(not lo < Fraction(next_n, q) < hi, "genuine next pair rejects survivor")
    # With the terminal continuation free, choose the incoming phase to
    # cancel a point of that interval. The initialized phase is fixed.
    free_phase = -(lo + hi) / (2 * D1)
    require(free_phase + (lo + hi) / (2 * D1) == 0 and
            (free_phase - Fraction(I1, D1)).denominator != 1, "free phase")
    print(f"carry b={base} k={k} n={compact(n)} q={compact(q)} I={I} "
          f"R={R} L={L} next-n={compact(next_n)} "
          f"next-gcd={gcd(next_n, q)} rational={compact(fixed.numerator)}/"
          f"{compact(fixed.denominator)} true-next=0")


def grid_controls(row, next_row):
    data, (n, q) = row
    A, T, P, rho, s, D, I = data
    lo, hi = interval(2, A, T * P, rho)
    require(open_count(q * lo, q * hi) == 1, "unique numerator on the grid")
    survivors = [j for j in range(D) if (n + q * j) % D == 0]
    require(survivors == [1] and I % D == 2 and gcd(I, D) == 1,
            "true grid numerator loses")
    _, _, _, _, s1, D1, I1 = next_row[0]
    C = D * 2**s
    C1 = D1 * 2**s1
    witness = Fraction(1 + 9 * I, 9 * C)
    require(witness.denominator == 16 * 27 and
            (C1 * witness - I1).denominator == 9, "repeated prime factor survives")
    print(f"grid b=2 k=3 v={q} actual={I % D}/{D} viable=1/{D} "
          f"repeated-factor-control={witness} next-reduced=9")


def main():
    # The largest fixture is a fixed pair of classes below 10,000.
    set_int_max_str_digits(0)
    for lo, hi, expected in ((0, 1, (1, 2)), (1, 2, (3, 2)),
                             (Fraction(2, 3), 1, (3, 4)),
                             (Fraction(-1, 7), Fraction(1, 9), (0, 1)),
                             (Fraction(9, 10), Fraction(11, 10), (1, 1))):
        require(minimum(Fraction(lo), Fraction(hi)) == expected, "open-endpoint control")
    binary = primes_below(128)
    require(not slots(2, (1,), binary) and slots(2, (2,), binary)[0] == (2, 2),
            "empty class and base prime")
    base_five = primes_below(25)
    require(slots(5, (2,), base_five)[:2] == [(5, 2), (7, 2)]
            and Fraction(1) + Fraction(5, 7 * 25) > 1, "prime-base exception")
    require(gcd(9, Fraction(9, 21).denominator) == 1 and
            Fraction(9, 21).denominator == 7, "grid gcd saving")
    print("open-controls=5 empty-binary=1 prime-base-tail-exception=1 gcd-grid=1")
    for base, ks in ((2, (3, 4, 5, 6)), (3, (3,)), (10, (2, 3))):
        primes = primes_below(base**(ks[-1] + 1))
        rows = {}
        for k in ks:
            data = pair(base, k, primes)
            A, T, P, rho, s, D, I = data
            lo, hi = interval(base, A, T * P, rho)
            n, q = minimum(lo, hi)
            rows[k] = data, (n, q)
            E = n * T * P - q * A
            bound = q * D * P
            require(bound < E * base**(2 * k + 2) < base * bound,
                    "signed integer bounds")
            if q > 1:
                require(open_count(lo, hi) == 0, "integer control")
            decimal_bound = len(str(q)) - 1
            require(10**decimal_bound <= q < 10**(decimal_bound + 1), "Q decade")
            print(f"true b={base} k={k} S={s} I={I} A={compact(A)} "
                  f"Tbits={T.bit_length()} Pbits={P.bit_length()} "
                  f"n={compact(n)} Q={compact(q)} E={compact(E)} "
                  f"Qdecade={decimal_bound}")
        if base in (2, 10):
            if base == 2:
                grid_controls(rows[3], rows[4])
            k = 5 if base == 2 else 2
            carry_control(base, k, rows[k], rows[k + 1], primes)
            control = pair(base, k, primes, reverse_first=True)
            A, T, P, rho, _, _, _ = control
            actual, (_, q) = rows[k]
            reversed_n, reversed_q = minimum(*interval(base, A, T * P, rho))
            require((T, P, rho) == actual[1:4] and reversed_q != q, "reordered control")
            print(f"reverse b={base} k={k} n={compact(reversed_n)} "
                  f"Q={compact(reversed_q)}")
            shadow_k = 6 if base == 2 else 3
            shadows(base, shadow_k, rows[shadow_k][0])


if __name__ == "__main__":
    main()
