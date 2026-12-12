"""Exact finite replay for the Phase 57 exceptional-start and cofactor note."""

import ast
from bisect import bisect_right
from fractions import Fraction
import json
from math import gcd, isqrt
from pathlib import Path
import sys


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def audit(source):
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("forbidden arithmetic syntax")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            raise ValueError("inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for field in ("id", "attr", "name", "asname"):
                if getattr(node, field, None) in banned:
                    raise ValueError("inexact numeric type")


def valuation(number, prime):
    require(number != 0, "zero valuation input")
    exponent = 0
    while number % prime == 0:
        exponent += 1
        number //= prime
    return exponent


def factorial_interval(digits):
    top, bottom, k = 1, 1, 0
    target = 3**digits
    while bottom <= target:
        k += 1
        top, bottom = k * top + 1, k * bottom
    return top * (k + 1), top * (k + 1) + 2, bottom * (k + 1)


def digit_interval(digits, base):
    number = 0
    for digit in digits:
        number = number * base + digit
    return number, number + 1, base**len(digits)


def e_columns(limit):
    previous, current = (1, 0), (2, 1)
    columns = [current]
    while current[1] <= limit:
        k = len(columns)
        a = 2 * ((k + 1) // 3) if k % 3 == 2 else 1
        previous, current = current, tuple(a * u + v for u, v in zip(current, previous))
        columns.append(current)
    return columns


def cf_prefix(numerator, denominator):
    quotients = []
    while denominator:
        a, remainder = divmod(numerator, denominator)
        quotients.append(a)
        numerator, denominator = denominator, remainder
    return quotients


def shared_columns(interval):
    lo, hi, den = interval
    previous, current = (0, 1), (1, 0)
    columns = []
    for left, right in zip(cf_prefix(lo, den), cf_prefix(hi, den)):
        if left != right:
            break
        previous, current = current, tuple(left * u + v for u, v in zip(current, previous))
        columns.append(current)
    return columns


def inspect(interval, base, p):
    lo, hi, den = interval
    scale = (base - 1) * base**p
    left, right = scale * lo, scale * hi
    m = (2 * left + den) // (2 * den)
    require(m == (2 * right + den) // (2 * den), ("rounding", p))
    left -= den * m
    right -= den * m
    low = 0 if left <= 0 <= right else min(abs(left), abs(right))
    high = max(abs(left), abs(right))
    hit = low * (base + 1) >= den
    require(hit or high * (base + 1) < den, ("hit boundary", p))
    # delta = 1/2. Square only nonnegative quantities.
    factor = (base + 1)**2 * base**p
    bound = (base * den)**2
    exceptional = high * high * factor < bound
    require(exceptional or low * low * factor >= bound, ("exception boundary", p))
    return m, hit, exceptional


def phase_parameters(base, n):
    # N=b^n. ln b = 2 sum z^(2r+1)/(2r+1), z=(b-1)/(b+1).
    z = Fraction(base - 1, base + 1)
    terms = 48
    lo = 2 * n * sum(Fraction(1, 2*r + 1) * z**(2*r + 1) for r in range(terms))
    error = 2 * n * z**(2*terms + 1) * Fraction(1, 2*terms + 1)
    hi = lo + error * Fraction(1, 1 - z*z)

    def params(x):
        k = 0
        while (base + 1) * base**(k + 1) * x**3 <= base**n:
            k += 1
        return -((-x*x) // 1), k - 1

    require(params(lo) == params(hi), "unresolved logarithmic floor")
    return params(lo)


def centered(value, modulus):
    return (value + modulus // 2) % modulus - modulus // 2


def check_pair(base, p, hit, u, m, next_m, columns):
    radix = base**(u - p)
    Q = (base - 1) * base**u
    K = u - hit
    carry = next_m - radix * m
    require(0 < abs(carry) < base**K, "carry width")
    require(valuation(next_m, base) == valuation(carry, base), "incoming valuation")
    require(2 * (base + 1) * abs(carry) >= 2 * base**K - (base + 1), "lower carry")
    target = isqrt(isqrt(base**(3*u)))
    k = bisect_right([q for _, q in columns], target) - 1
    require(0 <= k < len(columns)-1, "uncertified CF scale")
    (h, q), (j, v) = columns[k:k+2]
    sign = h*v - j*q
    require(abs(sign) == 1, "nonadjacent columns")
    rs = []
    for numerator, den in columns[k:k+2]:
        residue = Q*numerator - next_m*den
        g = gcd(Q, den)
        M = den // g
        require(gcd(residue, den) == g, "cofactor gcd")
        require((residue // g - (Q // g)*numerator) % M == 0, "unit residue")
        require((residue + carry*den) % radix == 0, "bridge congruence")
        rs.append(residue)
    require(gcd(*rs) == gcd(Q, next_m), "primitive row")
    unique = 2 * max(map(abs, rs)) < radix
    if unique:
        z, w = (centered(-carry * den, radix) for den in (q, v))
        require([z, w] == rs, "incorrect centered lift")
        require(sign*(v*z-q*w) == Q and sign*(j*z-h*w) == next_m, "inverse")
    return carry, k, unique, rs


def pade_direction(columns, u, m):
    target = isqrt(isqrt(3**(3*u)))
    # D_l = q_(3l-2), l >= 1.
    indices = range(1, len(columns), 3)
    loc = bisect_right([columns[i][1] for i in indices], target) - 1
    if loc < 1:
        return None
    (h, q), (j, v) = (columns[i] for i in (indices[loc-1], indices[loc]))
    Q = 2 * 3**u
    require(abs(h*v-j*q) == 2 and gcd(q*v, 6) == 1, "Pade columns")
    a, b = Q*h-m*q, m*v-Q*j
    divisor = gcd(a, b)
    require(valuation(divisor, 3) == valuation(gcd(m, Q), 3), "Pade cancellation")
    if a < 0 or (a == 0 and b < 0):
        divisor = -divisor
    return (a//divisor, b//divisor), (loc+1) % 3


def prefix_at(interval, base, p):
    lo, hi, den = interval
    head = (base**p * lo) // den
    require(head == (base**p * hi) // den, "prefix boundary")
    return head


def actual_run(interval, base, p):
    digit = prefix_at(interval, base, p + 1) % base
    left = p
    while left and prefix_at(interval, base, left) % base == digit:
        left -= 1
    end = p+1
    while prefix_at(interval, base, end+1) % base == digit:
        end += 1
    return [left, end-left, digit]


def exchange(label, interval, base, N, p, hit, u, m, next_m, result, columns):
    if "--exchange" not in sys.argv:
        return
    carry, k, unique, rs = result
    values = []
    for (h, q), r in zip(columns[k:k+2], rs):
        g = gcd(q, (base-1)*base**u)
        values.append(dict(h=h, q=q, g=g, M=q//g, R=r, z=centered(-carry*q, base**(u-p))))
    record = dict(x=label, base=base, N=N, delta="1/2", K=u-hit, p=p, t=hit, u=u,
                  E=[True, True], runs=[actual_run(interval, base, s) for s in (p, u)],
                  nearest=[m, next_m], C=carry, k=k, unique=unique, columns=values)
    if label == "Euler" and base == 3:
        record["pade"] = pade_direction(columns, u, next_m)
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))


def middle_test(interval, columns):
    pade = [(1, 1), *columns[1::3]]
    denominators = [q for _, q in pade]
    tested, close = 0, []
    for n in range(1, 257):
        if prefix_at(interval, 3, n+1) % 3 != 1 or prefix_at(interval, 3, n) % 3 == 1:
            continue
        _, length, _ = actual_run(interval, 3, n)
        Q = 2 * 3**n
        m = 2 * prefix_at(interval, 3, n) + 1
        U = 4 * 3**max(0, n-length)
        k = bisect_right(denominators, Q)-1
        if Q > 4*U*denominators[k]:
            k += 1
        (h, q), (j, v) = pade[k-1:k+1]
        sign = (-1)**(k-1)
        product = -sign * (Q*h-m*q) * (Q*j-m*v)
        residue = (product+4*m*3**n) % 24
        require(residue == (7 if k % 6 in (2,3,4) else 23), "middle modulus 24")
        lo, hi, den = interval
        if max(abs(2*Q*(Q*x-m*den)-product*den) for x in (lo,hi)) < den:
            doubled = prefix_at(interval, 3, 2*n)
            require(8*doubled == 4*m*3**n+product-7, "doubled prefix")
            require((8*doubled+7+sign*m*m*q*v) % 3**n == 0, "full ternary suffix")
            require(doubled % 3 == (0 if residue == 7 else 2), "predicted digit")
            close.append(n)
        tested += 1
    print(f"Euler middle starts n=1..256 unit classes={tested} actual |2Y-P|<1 at {close}")
    cells = 0
    for k in range(1, 19):
        (h, q), (j, v) = pade[k-1:k+1]
        sign = (-1)**(k-1)
        for n in range(1, 9):
            Q = 2*3**n
            for m in (1, 5, 7, 11):
                product = -sign*(Q*h-m*q)*(Q*j-m*v)
                for error in (Fraction(-8,9), Fraction(8,9)):
                    head = (4*m*3**n+product+error) // 8
                    require(8*head == 4*m*3**n+product-7, "signed floor cell")
                    require((8*head+7+sign*m*m*q*v) % 3**n == 0, "suffix cell")
                    require(head % 3 == (0 if k % 6 in (2,3,4) else 2), "digit cell")
                    cells += 1
    print(f"signed doubled-prefix arithmetic cells={cells}")


def e_tests():
    interval = factorial_interval(1800)
    columns = e_columns(3**750)
    certified = shared_columns(interval)
    require(certified[:len(columns)] == columns, "factorial and Euler CF disagree")
    nrows = 0
    for m in range(1, (len(columns)-2)//3 + 1):
        qminus, qplus, unit = (q for _, q in columns[3*m-1:3*m+2])
        require(valuation(qminus, 3) == valuation(m, 3) + valuation(m+2, 3), m)
        require(valuation(qplus, 3) == valuation(m+1, 3) and unit % 3, m)
        nrows += 3
    print(f"Euler denominator valuation columns={nrows}")
    middle_test(interval, columns)
    for base in (2, 3):
        data = [inspect(interval, base, p) for p in range(740)]
        hits = [p for p, (_, hit, _) in enumerate(data) if hit]
        exceptions = [p for p, (_, _, bad) in enumerate(data[:701]) if bad]
        starts, K = phase_parameters(base, 24 if base == 2 else 16)
        counts = []
        for start, width in ((0, 2), (starts, K)):
            p = start
            pairs = both = lifts = 0
            directions = set()
            while p <= 700:
                hit = hits[bisect_right(hits, p - 1)]
                u = hit + width
                if u > 700:
                    break
                result = check_pair(base, p, hit, u, data[p][0], data[u][0], columns)
                _, _, unique, _ = result
                if data[p][2] and data[u][2]:
                    N = (2**24 if base == 2 else 3**16) if start == starts else None
                    exchange("Euler", interval, base, N, p, hit, u, data[p][0], data[u][0], result, columns)
                if base == 3 and u >= 16:
                    direction = pade_direction(columns, u, data[u][0])
                    require(direction is not None and direction not in directions, "Pade row reuse")
                    directions.add(direction)
                pairs += 1
                both += data[p][2] and data[u][2]
                lifts += unique
                p = u
            counts.append((start, width, pairs, both, lifts, len(directions)))
        print(f"Euler b={base} E[0,700]={exceptions} (p0,K,edges,EE,lifts,Pade-classes)={counts}")


def spike(j):
    return 2**j + 8*j + 24


def spike_tests():
    positions = [spike(j) for j in range(13)]
    word = [int(i in positions) for i in range(1, positions[-1]+1)]
    interval = digit_interval(word, 3)
    columns = shared_columns(interval)
    start, K = phase_parameters(3, 16)
    p = start
    records = []
    heights = []
    while p < positions[10]:
        index = bisect_right(positions, p)
        hit = positions[index] - 1
        m, _, bad = inspect(interval, 3, p)
        require(all(not inspect(interval, 3, z)[1] for z in range(p, hit)), "earlier spike hit")
        require(inspect(interval, 3, hit)[1], "missing spike hit")
        u = hit + K
        next_m, _, next_bad = inspect(interval, 3, u)
        result = check_pair(3, p, hit, u, m, next_m, columns)
        carry, k, unique, rs = result
        if bad and next_bad:
            exchange("BA-259", interval, 3, 3**16, p, hit, u, m, next_m, result, columns)
        require(carry == 2 * 3**(K-1) and next_bad and (not records or unique), "guarded edge")
        height = max(map(abs, rs)) // gcd(*rs)
        heights.append(height.bit_length())
        records.append((p, hit, u, int(bad), k, int(unique)))
        p = u
    require(len(set(heights)) == len(heights), "guarded directions repeat")
    print(f"BA-259 (p,t,u,E(p),k,lift)={records} primitive-height bits={heights}")


def other_controls():
    word = []
    for j in range(1, 49):
        word.extend((0, 0, 1, 1, 0, 1))
        word.extend((1, 0, 0, 1) if j & (j-1) == 0 else (0, 1, 0, 1))
    run = longest = 0
    previous = None
    for digit in word:
        run = run + 1 if digit == previous else 1
        longest = max(longest, run)
        previous = digit
    require(longest == 2, "marker run length")
    bracket = digit_interval(word, 3)
    data = [inspect(bracket, 3, p) for p in range(410)]
    hits = [p for p, (_, hit, _) in enumerate(data) if hit]
    delay = max(hits[bisect_right(hits, p-1)] - p for p in range(400))
    require(delay <= 2 and not any(x[2] for x in data[6:400]), "bounded control")
    print(f"bounded marker p=0..399 max-wait={delay} E[6,399]=0")
    positions = [128]
    for j in range(7):
        n = positions[-1]
        positions.append((2*n if j % 2 else (3*n)//2) - (j+1))
    word = [int(i in positions) for i in range(1, positions[-1]+1)]
    bracket = digit_interval(word, 3)
    flags = [int(inspect(bracket, 3, n+3)[2]) for n in positions[:-1]]
    require(flags == [j % 2 for j in range(7)], "alternating sharpness control")
    print(f"balanced spikes K=4 E={flags}")


def return_window():
    # The three pure ternary cylinders are closed. Check their distances
    # after scaling by 24 to every relevant integer prime to 3.
    gaps = []
    for digit in range(3):
        left = Fraction(24*13*digit, 27)
        right = left + Fraction(24, 27)
        gaps.append(min(max(0, left-r, r-right) for r in range(-1, 26) if r % 3))
    require(min(gaps) == Fraction(1, 9), "three-digit margin")
    require(0 < Fraction(1, 24) < Fraction(1, 9), "two-digit witness")
    deficits = []
    for j in (256, 512, 1024):
        n = 2**j + j//8 + 24
        m = 2**(j+1) + (j+1)//8 + 24
        after = 2**(j+2) + (j+2)//8 + 24
        deficit = 2*n - m + 1
        require(m < 2*n and 2*n+2 < after, "refined control window")
        require(18432 * 3**(2*deficit) * (j+1)**2 < n, "refined control margin")
        require(2*spike(j)-spike(j+1)+1 > j, "BA-259 deficit")
        deficits.append(deficit)
    print(f"pure-cylinder margins={','.join(map(str,gaps))} refined deficits={deficits}")
    # Position arithmetic for the middle-run control, including both bridge ends.
    n = 2**16
    for j in range(16, 1025):
        d = 2*(j//8)
        end = 2*n - d
        next_n = 2*n + d + 1
        digit = lambda pos: 2 if (pos-end) % 2 else 1
        require(digit(end+1) == digit(next_n) == 2 and digit(2*n) == 1, "middle bridge")
        if j >= 256:
            require(3**(3*d) > n and 3**(2*d+1) < n, "middle shadow and bridge width")
        n = next_n
    print("middle control j=16..1024 pivot digit=1, next alternating digit=2")


def main():
    audit(Path(__file__).read_bytes())
    e_tests()
    spike_tests()
    other_controls()
    return_window()


if __name__ == "__main__":
    # Use LF on every platform so optimizer and platform change no output bytes.
    sys.stdout.reconfigure(newline="\n")
    main()
