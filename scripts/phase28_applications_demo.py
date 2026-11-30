"""Phase 28 applications, using only the Python standard library.

Run with python -B. Exact paths use integer and rational arithmetic. Floating
diagnostics and timing live in the functions explicitly marked finite or bench.
"""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import count
from math import lcm, prod
from pathlib import Path


def floor_scaled(x, bits):
    return (x.numerator << bits) // x.denominator


def common_floor(lo, hi, bits):
    low = floor_scaled(lo, bits)
    return low if low == floor_scaled(hi, bits) else None


def stoneham_intervals(c=3):
    total, p = Q(0), c
    while True:
        total += Q(1, p << p)
        p *= c
        yield total, total + Q(2, p << p)


def stoneham_words(bits, degrees):
    for lo, hi in stoneham_intervals():
        words = [common_floor(lo ** d, hi ** d, bits) for d in degrees]
        if all(word is not None for word in words):
            return words, max(hi.numerator.bit_length(), hi.denominator.bit_length())


def windows(word, n, bits):
    """Roll fixed-width lookahead in linear space, with one full prefix encoding."""
    size = n + bits - 1
    padding = (-size) % 8
    data = (word << padding).to_bytes((size + 7) // 8, 'big')
    rolling, mask = 0, (1 << bits) - 1
    for i in range(size):
        rolling = ((rolling << 1) | ((data[i // 8] >> (7 - i % 8)) & 1)) & mask
        if i >= bits - 1:
            yield rolling


def stoneham_grid(n, bits, dimension):
    words, endpoint_bits = stoneham_words(n + bits - 1, range(1, dimension + 1))
    return list(zip(*(windows(word, n, bits) for word in words))), endpoint_bits


def star_numerator(points, scale):
    """Return D* times N*scale**s, including both one-sided box counts."""
    n = len(points)
    if len(points[0]) == 1:
        return max(max(i * scale - n * x, n * x - (i - 1) * scale)
                   for i, (x,) in enumerate(sorted(points), 1))
    by_x = {}
    for x, y in points:
        by_x.setdefault(x, []).append(y)
    ys = sorted({y for _, y in points} | {scale})
    ranks = {y: i for i, y in enumerate(ys)}
    counts = [0] * len(ys)
    best = 0
    for x in sorted(by_x.keys() | {scale}):
        before = counts.copy()
        for y in by_x.get(x, ()):
            counts[ranks[y]] += 1
        strict, closed = 0, 0
        for j, y in enumerate(ys):
            closed += counts[j]
            volume = n * x * y
            best = max(best, volume - strict * scale**2, closed * scale**2 - volume)
            strict += before[j]
    return best


def integrals(dimension):
    return Q(1, 3)**dimension, Q(1, 3) * (Q(2, 5) if dimension == 2 else 1)


def indicator(grid, scale):
    """Certify that a grid cell does not cross a test-box boundary."""
    for value, (p, q) in zip(grid, ((1, 3), (2, 5))):
        if q * value < p * scale:
            assert q * (value + 1) <= p * scale
        else:
            return 0
    return 1


def quadrature_exact():
    assert star_numerator([(0, 0), (1, 1)], 2) == 6
    for dimension in (1, 2):
        n, bits = 64, 32
        scale = 1 << bits
        points, _ = stoneham_grid(n, bits, dimension)
        disc = Q(star_numerator(points, scale), n * scale**dimension) + Q(dimension, scale)
        smooth, step = integrals(dimension)
        products = [prod(x*x for x in row) for row in points]
        lower = Q(sum(products), n * scale**(2 * dimension))
        upper = lower + Q(2 * dimension, scale)
        smooth_error = max(abs(lower - smooth), abs(upper - smooth))
        step_error = abs(Q(sum(indicator(row, scale) for row in points), n) - step)
        variation = 2**dimension - 1
        assert smooth_error <= variation * disc and step_error <= disc
        print(f'[encl] quad d={dimension} N={n} grid={bits} D*<={disc} '
              f'KH_smooth<={variation * disc} smooth_error<={smooth_error} step_error={step_error}')


def sobol_grid(n, bits, dimension):
    """Unscrambled Sobol in dimensions 1 and 2, primitive polynomial x+1."""
    first = [1 << (bits - j) for j in range(1, bits + 1)]
    second = [first[0]]
    for _ in range(1, bits):
        second.append(second[-1] ^ (second[-1] >> 1))
    directions = (first, second)[:dimension]
    state = [0] * dimension
    points = [tuple(state)]
    for i in range(1, n):
        bit = (i & -i).bit_length() - 1
        for j, direction in enumerate(directions):
            state[j] ^= direction[bit]
        points.append(tuple(state))
    return points


def radical_inverse(n, base):
    numerator, denominator = 0, 1
    while n:
        n, digit = divmod(n, base)
        numerator = numerator * base + digit
        denominator *= base
    return Q(numerator, denominator)


def measure(function):
    """Time an untraced call, then measure allocations in a separate replay."""
    from time import perf_counter_ns
    import tracemalloc

    start = perf_counter_ns()
    result = function()
    elapsed = perf_counter_ns() - start
    tracemalloc.start()
    try:
        replay = function()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert replay == result
    return result, elapsed / 1_000_000, peak


def quadrature_bench():
    import random

    bits, scale = 32, 1 << 32
    assert sobol_grid(4, 2, 2) == [(0, 0), (2, 2), (3, 1), (1, 3)]

    def evaluate(name, n, dimension):
        endpoint_bits = 0
        if name == 'Stoneham':
            rows, endpoint_bits = stoneham_grid(n, bits, dimension)
            points = [tuple(value / scale for value in row) for row in rows]
        elif name == 'Sobol':
            points = [tuple(value / scale for value in row)
                      for row in sobol_grid(n, bits, dimension)]
        elif name == 'Halton':
            points = [tuple(float(radical_inverse(i, base)) for base in (2, 3)[:dimension])
                      for i in range(n)]
        else:
            rng = random.Random(2801)
            points = [tuple(rng.random() for _ in range(dimension)) for _ in range(n)]
        if dimension == 1:
            smooth = sum(x*x for (x,) in points) / n
            step = sum(x < 1/3 for (x,) in points) / n
        else:
            smooth = sum(x*x*y*y for x, y in points) / n
            step = sum(x < 1/3 and y < 2/5 for x, y in points) / n
        targets = integrals(dimension)
        return abs(smooth - float(targets[0])), abs(step - float(targets[1])), endpoint_bits

    for dimension in (1, 2):
        for n in (64, 256, 2048):
            for name in ('Stoneham', 'Sobol', 'Halton', 'MC'):
                (smooth, step, width), ms, peak = measure(lambda: evaluate(name, n, dimension))
                print(f'[bench] quad d={dimension} N={n} {name} smooth={smooth:.7f} step={step:.7f} '
                      f'alpha_endpoint_bits={width} ms={ms:.3f} peak_B={peak}')


def certified_word(intervals, bits):
    for lo, hi in intervals:
        word = common_floor(lo, hi, bits)
        if word is not None:
            assert 0 <= word < 1 << bits
            return f'{word:0{bits}b}'
    raise ValueError('the supplied enclosure did not resolve the requested prefix')


def lambert_intervals(k, sign):
    total, base = Q(0), 1 << k
    power = base
    while True:
        total += Q(1, power + sign)
        power *= base
        # Absolute tail: each term is at most twice its leading geometric term.
        yield total, total + Q(2 * base, power * (base - 1))


def cubic_intervals(retired):
    total, old, position, q = Q(0), Q(0), 0, 3
    for k in count(1):
        if k == q:
            q *= 3
        next_position = 2 * k**3
        target = Q(0) if retired(k) else Q(1, q)
        coefficient = (target - (1 << (next_position - position)) * old) % 1 or Q(1)
        total += coefficient / (1 << next_position)
        yield total, total + Q(2, 1 << (2 * (k + 1)**3))
        old, position = target, next_position


def oscillating_mask(k):
    end, retired = 4, False
    while k >= end:
        end, retired = end * end, not retired
    return retired


def de_bruijn(order):
    """Lexicographically first binary de Bruijn cycle by concatenating Lyndon words."""
    word = [0] * (order + 1)

    def visit(i, period):
        if i > order:
            if order % period == 0:
                yield from word[1:period + 1]
        else:
            word[i] = word[i - period]
            yield from visit(i + 1, period)
            for digit in range(word[i - period] + 1, 2):
                word[i] = digit
                yield from visit(i + 1, i)

    return ''.join(map(str, visit(1, 1)))


def reciprocal_seed_word(bits):
    """A certified cylinder for the specified GF-45 witness, before its first pad."""
    cycle = de_bruijn(5)
    seed = Q(int(cycle, 2), (1 << len(cycle)) - 1)
    points = [(((1 << i) * seed) % 1,) for i in range(len(cycle))]
    grid = [(x.numerator * (seed.denominator // x.denominator),) for (x,) in points]
    assert Q(2 * star_numerator(grid, seed.denominator), len(cycle) * seed.denominator) < Q(1, 2)
    # Every continuation in the note has its i-th factor at a scale >= 2048+i.
    radius = Q(4, 1 << 2048)
    return certified_word([(seed - radius, seed + radius)], bits)


def champernowne(bits):
    chunks, size = [], 0
    for i in count(1):
        chunk = f'{i:b}'
        chunks.append(chunk)
        size += len(chunk)
        if size >= bits:
            return ''.join(chunks)[:bits]


def corpus_word(name, bits):
    # Frozen public prefix for the adversarial controls, generated by the documented seed.
    import random

    if name == 'Stoneham':
        return certified_word(stoneham_intervals(), bits)
    if name == 'Champernowne':
        return champernowne(bits)
    if name == 'periodic':
        return ('01' * ((bits + 1) // 2))[:bits]
    if name == 'E(8)':
        return certified_word(lambert_intervals(3, -1), bits)
    if name == 'Eplus(2^17)':
        return certified_word(lambert_intervals(17, 1), bits)
    if name == 'GF45(1/2)':
        return reciprocal_seed_word(bits)
    if name == 'Mahler':
        return ''.join(str(1 - (k.bit_count() % 2)) for k in range(2, bits + 2))
    if name == 'mixture(2/5)':
        return certified_word(cubic_intervals(lambda k: 2*k//5 != 2*(k-1)//5), bits)
    if name == 'deBruijn-repeat':
        cycle = de_bruijn(8)
        return (cycle * ((bits + 255) // 256))[:bits]
    rng = random.Random(2802)
    planted = f'{rng.getrandbits(416):0416b}'
    if bits <= len(planted):
        return planted[:bits]
    remaining = bits - len(planted)
    if name == 'planted-K':
        ones = set()
        for k in count(1):
            position = 2 * k**3
            if position > remaining:
                break
            ones.add(position)
        return planted + ''.join('1' if i in ones else '0' for i in range(1, remaining + 1))
    if name == 'planted-osc':
        return planted + certified_word(cubic_intervals(oscillating_mask), remaining)
    raise ValueError(name)


def signed_weight(value):
    weight = 0
    while value:
        if value & 1:
            value -= 2 - value % 4
            weight += 1
        value >>= 1
    return weight


def carry_count(a, b):
    carry = total = 0
    while a or b:
        carry = ((a & 1) + (b & 1) + carry) // 2
        total += carry
        a, b = a >> 1, b >> 1
    return total


def chi_square_finite(counts):
    """Asymptotic upper tail for 2^L - 1 degrees of freedom (odd)."""
    from math import erfc, exp, pi, sqrt

    expected = sum(counts) / len(counts)
    if expected < 5:
        return None
    half_x = sum((count - expected)**2 / expected for count in counts) / 2
    tail = erfc(sqrt(half_x))
    term = 2 * sqrt(half_x / pi) * exp(-half_x)
    for j in range(len(counts) // 2 - 1):
        tail += term
        term *= half_x / (j + 1.5)
    return min(tail, 1.0)


def gram_finite(points, rank):
    from cmath import exp
    from math import tau

    fourier = [1] + [sum(exp(tau * 1j * k * x) for x in points) / len(points)
                     for k in range(1, rank)]
    matrix = [[fourier[j-i] if j >= i else fourier[i-j].conjugate()
               for j in range(rank)] for i in range(rank)]
    determinant = 1.0
    for i in range(rank):
        pivot = matrix[i][i].real
        if pivot <= 1e-14:
            return 0.0
        determinant *= pivot
        for j in range(i + 1, rank):
            ratio = matrix[j][i] / pivot
            for k in range(i + 1, rank):
                matrix[j][k] -= ratio * matrix[i][k]
    return determinant**(1 / rank)


def corpus_finite():
    from math import log2

    outcomes = {}
    names = ('Stoneham', 'Champernowne', 'periodic', 'E(8)', 'planted-K', 'Eplus(2^17)',
             'planted-osc', 'GF45(1/2)', 'Mahler', 'mixture(2/5)', 'deBruijn-repeat')
    for n in (128, 384, 1024):
        for name in names:
            word = corpus_word(name, n + 31)
            prefix = word[:n]
            grid = list(windows(int(word, 2), n, 32))
            star = star_numerator([(x,) for x in grid], 1 << 32) / (n << 32)
            gram = gram_finite([x / (1 << 32) for x in grid], 4)
            a, b = int(prefix[:n//2], 2), int(prefix[n//2:], 2)
            carries = carry_count(a, b)
            assert (a + b).bit_count() + carries == a.bit_count() + b.bit_count()
            summaries, p_values = [], []
            for length in range(1, 5):
                keys = [f'{i:0{length}b}' for i in range(1 << length)]
                counts = Counter(prefix[i:i+length] for i in range(n - length + 1))
                aligned = Counter(prefix[i:i+length] for i in range(0, n - length + 1, length))
                entropy = -sum((v / counts.total()) * log2(v / counts.total()) for v in counts.values())
                probability = chi_square_finite([aligned[key] for key in keys])
                p_values.append(probability)
                p_text = 'NA' if probability is None else f'{probability:.6f}'
                summaries.append(f'L{length}={"/".join(str(counts[key]) for key in keys)}'
                                 f':{entropy:.4f}:{p_text}')
            outcomes[name, n] = p_values
            print(f'[finite] corpus N={n} {name} D*grid={star:.6f} Gram4={gram:.6f} '
                  f'NAF={signed_weight(int(prefix, 2))} carries={carries} ' + ' '.join(summaries))
    for name in ('planted-K', 'planted-osc'):
        assert all(p >= 0.05 for p in outcomes[name, 384])
    assert outcomes['Champernowne', 128][0] < 0.05


class Work:
    """Count observed integer widths at the named algorithms' core steps."""

    def __init__(self):
        self.steps = self.max_bits = self.total_bits = 0

    def observe(self, *values):
        widths = [value.bit_length() for value in values]
        self.steps += 1
        self.max_bits = max(self.max_bits, *widths)
        self.total_bits += sum(widths)


def geometric_cutoff(rate, multiplier, bits):
    cutoff, tail = 0, Q(multiplier)
    while (tail.numerator << bits) > tail.denominator:
        cutoff += 1
        tail *= rate
    return cutoff, tail


def chebyshev_kernel(pole, degree, work):
    z = abs(2 * pole - 1)
    values = [1, z]
    for _ in range(degree):
        values.append(2*z*values[-1] - values[-2])
    k = ((values[-1] - 1) // 2).bit_length() - 1
    remainder, weights = 1 << k, [0] * (degree + 1)
    for j in range(degree, -1, -1):
        value = values[j]
        digit = (remainder + value // 2) // value
        remainder -= digit * value
        assert abs(digit) <= z
        weights[j] = digit * (-1 if pole < 0 and j % 2 else 1)
        work.observe(value, remainder, digit)
    assert remainder == 0
    bound = sum(map(abs, weights))
    polynomial = [0] * (degree + 1)
    previous, current = [0], [1]
    for j, weight in enumerate(weights):
        for i, coefficient in enumerate(current):
            polynomial[i] += weight * coefficient
        nxt = [0] * (len(current) + 1)
        for i, coefficient in enumerate(current):
            nxt[i] -= 2 * coefficient
            nxt[i + 1] += 4 * coefficient
        if j == 0:
            nxt = [-1, 2]
        else:
            for i, coefficient in enumerate(previous):
                nxt[i] -= coefficient
        previous, current = current, nxt
    while polynomial[-1] == 0:
        polynomial.pop()
    assert sum(value * pole**i for i, value in enumerate(polynomial)) == 1 << k
    return polynomial, 1 << k, Q(bound)


def polynomial_power(polynomial, exponent, work):
    """Kronecker substitution with signed, carry-free coefficient recovery."""
    if exponent == 0:
        return [1]
    bound_bits = sum(map(abs, polynomial)).bit_length() * exponent
    stride = (bound_bits + 8) // 8
    width = 8 * stride
    radix = 1 << width
    packed = 0
    for coefficient in reversed(polynomial):
        packed = (packed << width) + coefficient
    powered = pow(packed, exponent)
    degree = (len(polynomial) - 1) * exponent
    work.observe(packed, powered)
    data = abs(powered).to_bytes((degree + 1) * stride, 'little')
    sign = -1 if powered < 0 else 1
    result, carry = [], 0
    for i in range(0, len(data), stride):
        digit = int.from_bytes(data[i:i+stride], 'little') + carry
        carry = int(digit >= radix // 2)
        result.append(sign * (digit - carry * radix))
    assert carry == 0
    return result


def kernel_integral(polynomial, base, norm, constant, slope, stride, weight, bits, work):
    """Integrate the finite geometric sum exactly, with u=t**stride."""
    min_denominator = min(constant, constant + slope)
    assert min_denominator > 0 and norm < base
    order, tail = geometric_cutoff(norm / base, Q(abs(weight), min_denominator), bits)
    power = polynomial_power(polynomial, order, work)
    scale = base**order
    carry, quotient = 0, []
    for value in reversed(power[1:]):
        carry = (-value - constant * carry) // slope
        quotient.append(carry)
    assert scale - power[0] == constant * carry
    denominators = range(1, stride * len(quotient) + 1, stride)
    clearing = lcm(*denominators)
    numerator = 0
    for value, denominator in zip(reversed(quotient), denominators):
        piece = value * (clearing // denominator)
        numerator += piece
        work.observe(value, clearing, piece, numerator)
    middle = Q(weight * numerator, clearing * scale)
    return middle - tail, middle + tail


def polynomial_constant(name, bits, work):
    if name in ('P1', 'P3d', 'P4sym'):
        polynomial, base, bound = {
            'P1': ([0, -1, 1], 2, Q(1, 4)),
            'P3d': ([0, 6, -17, 11], 32, Q(123, 200)),
            'P4sym': ([0, -6, 35, -58, 29], 128, Q(5, 16)),
        }[name]
        return kernel_integral(polynomial, base, bound, 2, -1, 1, 1, bits, work)
    specs = {
        'multipole': ((4, -1, 1, 2, 200), (8, 1, 1, 1, 200)),
        'Machin-kernel': ((25, 1, 2, 80, 200), (57121, 1, 2, -956, 150)),
    }[name]
    intervals = []
    for constant, slope, stride, weight, degree in specs:
        kernel = chebyshev_kernel(-constant * slope, degree, work)
        intervals.append(kernel_integral(*kernel, constant, slope, stride, weight, bits, work))
    return add_intervals(intervals)


def add_intervals(intervals):
    lo, hi = zip(*intervals)
    return sum(lo), sum(hi)


def split_sum(first, last, ratio, work):
    """Product P/Q and sum T/Q of nonempty prefix products of ratios."""
    if last - first == 1:
        p, q = ratio(first)
        work.observe(p, q)
        return p, q, p
    mid = (first + last) // 2
    p, q, t = split_sum(first, mid, ratio, work)
    p2, q2, t2 = split_sum(mid, last, ratio, work)
    result = p*p2, q*q2, t*q2 + p*t2
    work.observe(*result)
    return result


def arctan_or_atanh(a, weight, sign, bits, work, split):
    rate = Q(1, a*a)
    order, tail = geometric_cutoff(rate, Q(abs(weight), a) / (1 - rate), bits)
    if split:
        _, denominator, numerator = split_sum(1, order, lambda i: (sign * (2*i - 1), a*a*(2*i + 1)), work)
        middle = Q(weight * (denominator + numerator), a * denominator)
        return middle - tail, middle + tail
    scale = 1 << bits
    low, power, numerator = 0, a, weight * scale
    for k in range(order):
        denominator = (2*k + 1) * power
        low += numerator // denominator
        work.observe(numerator, denominator, low)
        power *= a*a
        numerator *= sign
    return Q(low, scale) - tail, Q(low + order, scale) + tail


def bbp(bits, work):
    scale = 1 << bits
    order, tail = geometric_cutoff(Q(1, 16), Q(128, 15), bits)
    low = 0
    for k in range(order):
        for weight, j in ((4, 1), (-2, 4), (-1, 5), (-1, 6)):
            numerator = weight * scale
            denominator = (8*k + j) << (4*k)
            low += numerator // denominator
            work.observe(numerator, denominator, low)
    return Q(low, scale) - tail, Q(low + 4*order, scale) + tail


def classical_constant(name, bits, work):
    if name == 'BBP':
        return bbp(bits, work)
    if name.startswith('atanh'):
        return arctan_or_atanh(3, 2, 1, bits, work, name == 'atanh-split')
    return add_intervals([arctan_or_atanh(a, w, -1, bits, work, name == 'Machin-split')
                          for a, w in ((5, 16), (239, -4))])


def p1_split(bits, work):
    order, tail = geometric_cutoff(Q(1, 8), 1, bits)
    _, denominator, numerator = split_sum(1, order, lambda i: (-i, 4 * (2*i + 1)), work)
    middle = Q(3 * (denominator + numerator), 4 * denominator)
    return middle - tail, middle + tail


def reciprocal_coefficients(order, work):
    shifts = []
    for j in count(1):
        d = (3**j - 1) // 2
        if d > order:
            break
        shifts.append((d, 3**(d-j)))
    h = [1]
    for n in range(1, order + 1):
        value = 0
        for d, coefficient in shifts:
            if d > n:
                break
            term = coefficient * h[n-d]
            value -= term
            work.observe(coefficient, h[n-d], term, value)
        assert value % 3 == (-1)**n % 3
        h.append(value)
    return h


def horner_over_base(coefficients, base, work):
    total, denominator = 0, 1
    for coefficient in reversed(coefficients):
        total += coefficient * denominator
        work.observe(coefficient, denominator, total)
        denominator *= base
    return Q(total, denominator // base)


def reciprocal_series(name, bits, work):
    if name == 'reciprocal-coeff':
        order, tail = geometric_cutoff(Q(1, 64), 48, bits)
        middle = 24 * horner_over_base(reciprocal_coefficients(order, work), 192, work)
    else:
        order, tail = geometric_cutoff(Q(1, 4), Q(4, 3), bits)
        h = reciprocal_coefficients(order, work)
        powers = [3**i for i in range(order + 1)]
        coefficients = [0] * (order + 1)
        for n in range(1, order + 1):
            for r in range(n, order + 1, n):
                if (r // n) % 3:
                    term = h[n] * powers[r-n]
                    coefficients[r] -= term
                    work.observe(h[n], powers[r-n], term, coefficients[r])
        assert all(value % 3 == (-1)**(i+1) % 3 for i, value in enumerate(coefficients[1:], 1))
        middle = horner_over_base(coefficients, 12, work)
    return middle - tail, middle + tail


def reciprocal_direct(bits, work):
    for lo, hi in stoneham_intervals():
        lower, upper = 1 / hi, 1 / lo
        work.observe(hi.denominator, hi.numerator, lo.denominator, lo.numerator)
        if upper - lower <= Q(1, 1 << bits):
            return lower, upper


def grouped_direct(bits, work):
    """Enclose each 1-1/A(4^-m) by a lacunary sum, then round outwards."""
    scale = 1 << bits
    cutoff, tail = geometric_cutoff(Q(1, 4), Q(2, 3), bits)
    low = high = 0
    for m in range(1, cutoff):
        if m % 3 == 0:
            continue
        total = Q(0)
        for j in count(1):
            exponent = m * (3**j - 1)
            value = Q(1, 3**j << exponent)
            work.observe(value.denominator, total.numerator, total.denominator)
            if exponent >= bits + 1:
                break
            total += value
        left = total / (1 + total)
        upper = total + 2*value
        right = upper / (1 + upper)
        low += floor_scaled(left, bits)
        high += -floor_scaled(-right, bits)
        work.observe(left.numerator, left.denominator, right.numerator, right.denominator, low, high)
    return Q(low, scale), Q(high, scale) + tail


def solve_constant(solver, target):
    for guard in (24, 48, 96):
        work = Work()
        lo, hi = solver(target + guard, work)
        assert lo < hi and hi - lo < Q(1, 1 << target)
        word = common_floor(lo, hi, target)
        if word is not None:
            return lo, hi, word, (work.steps, work.max_bits, work.total_bits)
    raise ArithmeticError('certification failed at all guard precisions')


def constants_bench():
    families = {
        'ln2': ('P1', 'P1-split', 'P3d', 'P4sym', 'multipole', 'atanh-fixed', 'atanh-split'),
        'pi': ('Machin-kernel', 'Machin-fixed', 'Machin-split', 'BBP'),
        '1/Stoneham': ('reciprocal-coeff', 'reciprocal-direct'),
        'C3,2': ('Lambert-coeff', 'grouped-direct'),
    }
    solvers = {name: lambda bits, work, name=name: polynomial_constant(name, bits, work)
               for name in ('P1', 'P3d', 'P4sym', 'multipole', 'Machin-kernel')}
    solvers.update({name: lambda bits, work, name=name: classical_constant(name, bits, work)
                    for name in ('atanh-fixed', 'atanh-split', 'Machin-fixed', 'Machin-split', 'BBP')})
    solvers.update({name: lambda bits, work, name=name: reciprocal_series(name, bits, work)
                    for name in ('reciprocal-coeff', 'Lambert-coeff')})
    solvers.update({'P1-split': p1_split, 'reciprocal-direct': reciprocal_direct, 'grouped-direct': grouped_direct})

    for target in (100, 500, 2000):
        for family, methods in families.items():
            intervals, words = [], set()
            for method in methods:
                (lo, hi, word, (steps, width, volume)), ms, peak = measure(
                    lambda: solve_constant(solvers[method], target))
                intervals.append((lo, hi))
                words.add(word)
                print(f'[bench] const {family} bits={target} {method} steps={steps} '
                      f'max_bits={width} observed_bits={volume} ms={ms:.3f} peak_B={peak}')
            assert len(words) == 1 and max(lo for lo, _ in intervals) <= min(hi for _, hi in intervals)
            # The equality above covers the entire scaled integer. Print its final 64 bits.
            print(f'[encl] const {family} bits={target} agree={len(methods)} '
                  f'floor_tail={words.pop() % (1 << 64):016x}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-note', action='store_true', help='verify results against the recorded note')
    args = parser.parse_args()
    if args.check_note:
        import contextlib
        import io
        import re

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            run()
        note = Path(__file__).resolve().parents[1] / 'notes/phase28/applications-and-demonstrations.md'
        reference = [line for line in note.read_text(encoding='utf-8').splitlines()
                     if line.startswith(('[exact]', '[encl]', '[finite]', '[bench]'))]
        actual = output.getvalue().splitlines()
        # Allocation counts can depend on allocator state. Timing always varies.
        def stable(lines):
            return [re.sub(r' ms=\d+\.\d+ peak_B=\d+$', '', line) for line in lines]

        assert stable(actual) == stable(reference), 'deterministic output differs from the note'
    else:
        run()


def run():
    quadrature_exact()
    quadrature_bench()
    corpus_finite()
    constants_bench()


if __name__ == '__main__':
    main()
