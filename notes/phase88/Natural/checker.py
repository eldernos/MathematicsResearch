"""Exact two-class intervals, open minima, and initialized controls."""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod


def require(condition, context):
    if not condition:
        raise ValueError(context)


def sieve(limit):
    mask = bytearray(b'\1') * limit
    mask[:2] = b'\0\0'
    for p in range(2, isqrt(limit - 1) + 1):
        if mask[p]:
            start = p * p
            mask[start:limit:p] = bytes(1 + (limit - 1 - start) // p)
    return [p for p in range(2, limit) if mask[p]]


def class_sum(base, length, primes, start, end):
    if start == end:
        return Fraction(0), 1
    if end == start + 1:
        return Fraction(base ** (length - 1), primes[start]), base ** length
    mid = (start + end) // 2
    left, left_scale = class_sum(base, length, primes, start, mid)
    right, right_scale = class_sum(base, length, primes, mid, end)
    return left + right / left_scale, left_scale * right_scale


def endpoints(base, length, reverse=False):
    limit = base ** (length + 1)
    primes = sieve(limit)
    cut = base ** (length - 1)
    past = [p for p in primes if p < cut]
    first = [p for p in primes if cut <= p < base * cut]
    second = [p for p in primes if p >= base * cut]
    if reverse:
        first.reverse()
        second.reverse()
    d = prod(p for p in past if base % p)
    f, w = class_sum(base, length, first, 0, len(first))
    g, z = class_sum(base, length + 1, second, 0, len(second))
    y = d * (f + g / w)
    rho = Fraction(d, w * z)
    incoming, s = Fraction(0), 0
    for p in past:
        radix, digits = base, 1
        while p >= radix:
            radix *= base
            digits += 1
        incoming = radix * (incoming + Fraction(radix // base, p))
        s += digits
    i = d * incoming
    require(i.denominator == 1, 'true-grid integrality')
    next_prime = limit
    while any(next_prime % j == 0 for j in range(2, isqrt(next_prime) + 1)):
        next_prime += 1
    next_radix = limit * base
    while next_prime >= next_radix:
        next_radix *= base
    require(next_prime > base and next_prime > next_radix // base,
            'strict bound for omitted tail')
    return y + rho / base, y + rho, i.numerator, d, s, len(first), len(second)


def reference(base, length):
    """Trial division and a single cleared sum in unshifted slot coordinates."""
    cut = base ** (length - 1)
    places = 0
    terms = []
    past_product = 1
    for p in range(2, base ** (length + 1)):
        if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            continue
        if p < cut:
            if base % p:
                past_product *= p
            continue
        power = cut
        while power * base <= p:
            power *= base
        terms.append((p, power, places))
        places += length + (p >= base * cut)
    scale = base ** places
    product = prod(p for p, _, _ in terms)
    total = sum((scale // base ** start) * power * (product // p)
                for p, power, start in terms)
    return (Fraction(past_product * (base * total + product), base * scale * product),
            Fraction(past_product * (total + product), scale * product))


def minimum(lo, hi):
    """Invert open intervals sharing an integer part, allowing infinity."""
    require(lo < hi, 'empty or reversed interval')
    a, b = lo.as_integer_ratio()
    c, d = hi.as_integer_ratio()
    parts = []
    while True:
        integer = a // b + 1
        if d == 0 or integer * d < c:
            n, q = integer, 1
            break
        m = integer - 1
        parts.append(m)
        a, b, c, d = d, c - m * d, b, a - m * b
    for m in reversed(parts):
        n, q = m * n + q, n
    return Fraction(n, q)


def bracket(lo, hi, fraction):
    """Recover the two determinant-one parents without the search history."""
    require(lo < fraction < hi, 'candidate outside open interval')
    a, q = fraction.as_integer_ratio()
    if q == 1:
        return None
    s = pow(a, -1, q)
    r = (a * s - 1) // q
    t, u = a - r, q - s
    left, right = Fraction(r, s), Fraction(t, u)
    require(s * t - r * u == 1 and s + u == q and 0 < s < q and 0 < u < q,
            'bad determinant or denominator sum')
    require(left <= lo and hi <= right, 'candidate has a smaller competitor')
    return left, right


def direct(lo, hi, cap):
    for q in range(1, cap + 1):
        n = (lo.numerator * q) // lo.denominator + 1
        if n * hi.denominator < q * hi.numerator:
            return Fraction(n, q)
    return None


def small_controls():
    cases = [
        (Fraction(0), Fraction(1, 2), Fraction(1, 3)),
        (Fraction(1, 2), Fraction(2, 3), Fraction(3, 5)),
        (Fraction(2, 3), Fraction(3, 4), Fraction(5, 7)),
        (Fraction(5, 7), Fraction(1), Fraction(3, 4)),
        (Fraction(-1, 7), Fraction(1, 13), Fraction(0)),
        (Fraction(6, 7), Fraction(14, 13), Fraction(1)),
        (Fraction(-2, 3), Fraction(-1, 2), Fraction(-3, 5)),
        (Fraction(8, 12), Fraction(12, 16), Fraction(5, 7)),
    ]
    for lo, hi, expected in cases:
        require(minimum(lo, hi) == expected == direct(lo, hi, 40), 'hand case')
        bracket(lo, hi, expected)
    bad_cases = [
        (Fraction(0), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(0), Fraction(1, 2), Fraction(2, 7)),
    ]
    for lo, hi, bad in bad_cases:
        try:
            bracket(lo, hi, bad)
        except ValueError:
            continue
        raise ValueError('bad witness accepted')
    points = sorted({Fraction(n, d) for d in range(1, 10) for n in range(-d, d + 1)})
    count = 0
    for lo, hi in combinations(points, 2):
        candidate = minimum(lo, hi)
        require(candidate == direct(lo, hi, 18), 'direct grid disagrees')
        bracket(lo, hi, candidate)
        count += 1
    print(f'controls hand={len(cases)} rejects={len(bad_cases)} enumerated={count}')


def encode(value):
    return f'{value.numerator:x}/{value.denominator:x}'


def digest(values):
    payload = ' '.join(encode(value) for value in values) + '\n'
    return sha256(payload.encode('ascii')).hexdigest()


CASES = ((2, 1, 10), (3, 1, 6), (5, 1, 4), (6, 1, 3), (10, 1, 4))


def rows():
    for base, first, last in CASES:
        for k in range(first, last + 1):
            lo, hi, i, d, s, m, n = endpoints(base, k)
            checked = base ** (k + 1) <= 10_000
            if checked:
                require((lo, hi) == reference(base, k), 'independent endpoints')
            r = minimum(lo, hi)
            parents = bracket(lo, hi, r) or ()
            a, q = r.as_integer_ratio()
            if q <= 4096:
                require(r == direct(lo, hi, q), 'direct prime-interval enumeration')
            low, high = (i + lo) / d, (i + hi) / d
            actual = minimum(low, high)
            bracket(low, high, actual)
            grid_works = gcd(d, q) == 1
            true_works = (q * i + a) % d == 0
            require(hi - lo < 1 and actual.denominator >= q
                    and true_works == (actual.denominator == q),
                    'smallest survivor and true grid')
            free = (i + r) / d
            require(low < free < high, 'free phase missed interval')
            print(f'b={base:2} k={k:2} s={s:5} m={m:4}+{n:<4} '
                  f'endbits={max(lo.denominator.bit_length(), hi.denominator.bit_length()):6} '
                  f'q={q if q.bit_length() <= 128 else str(q.bit_length()) + "bits"} '
                  f'true={actual.denominator.bit_length()}bits '
                  f'grid/initialized={int(grid_works)}/{int(true_works)} '
                  f'ref={int(checked)} sha256={digest((lo, hi, r, *parents, actual))}')


def order_control():
    lo, hi, i, d, _, _, _ = endpoints(10, 2)
    a = minimum(lo, hi)
    low, high, _, _, _, _, _ = endpoints(10, 2, reverse=True)
    b = minimum(low, high)
    bracket(low, high, b)
    require(a != b and b.denominator != a.denominator, 'reversal control')
    # A free incoming phase cancels the whole completion to an integer.
    head = (lo + hi) / (2 * d)
    free = -head
    require(free + head == 0 and (Fraction(i, d) + head).denominator > 1,
            'free phase should differ from initialized phase')
    print(f'order control b=10 k=2 reversed-q={b.denominator.bit_length()}bits '
          f'sha256={digest((low, high, b))}')


def recurrence_control():
    # Fit an artificial rational completion into the genuine later interval.
    base, k, p = 10, 2, 7
    lo, hi, i, d, s, _, _ = endpoints(base, k)
    left, right, j, e, t, _, _ = endpoints(base, k + 1)
    c, next_c = d * base ** s, e * base ** t
    low, high = (j + left) / next_c, (j + right) / next_c
    width = high - low
    exponent, denominator = 1, p
    while 3 * width.denominator >= denominator * width.numerator:
        exponent += 1
        denominator *= p
    n = (denominator * low.numerator) // low.denominator + 1
    if n % p == 0:
        n += 1
    completion = Fraction(n, denominator)
    require(low < completion < high, 'chosen completion missed later interval')
    r, later = c * completion - i, next_c * completion - j
    q = denominator // p
    require(lo < r < hi and left < later < right and r.denominator == later.denominator == q,
            'adjacent completion or reduced denominator')
    ratio, remainder = divmod(next_c, c)
    require(remainder == 0 and gcd(ratio, q) == 1, 'clock and reduced denominator')
    carry = j - ratio * i
    first_n, next_n = r.numerator, later.numerator
    require(carry > 0 and next_n == ratio * first_n - q * carry
            and next_n != ratio * first_n - q * (carry + 1), 'integer carry')
    for prime in sieve(base ** k):
        if base ** (k - 1) <= prime:
            require(next_n % prime == -q * carry % prime != 0
                    and (q * j + next_n) % prime == 0, 'fresh-prime congruence')
    require(next_n % q == ratio * first_n % q and gcd(next_n, p) == 1
            and (q * j + next_n) % denominator
            == ratio * (q * i + first_n) % denominator != 0, 'repeated-factor congruence')
    print(f'rational completion b=10 k=2,3 off-base=7^{exponent} '
          f'sha256={digest((completion, r, later))}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fraction', nargs=2, type=int, metavar=('BASE', 'LENGTH'))
    args = parser.parse_args()
    if args.fraction:
        base, k = args.fraction
        require(any(base == b and first <= k <= last for b, first, last in CASES),
                'pair outside the documented computation')
        lo, hi, i, d, _, _, _ = endpoints(base, k)
        r = minimum(lo, hi)
        parents = bracket(lo, hi, r) or ()
        actual = minimum((i + lo) / d, (i + hi) / d)
        print(' '.join(encode(value) for value in (lo, hi, r, *parents, actual)))
    else:
        small_controls()
        rows()
        order_control()
        recurrence_control()


if __name__ == '__main__':
    main()
