#!/usr/bin/env python3
"""Exact Phase 60 B2 replay. Output uses ASCII and LF on every host."""

import ast
from functools import cache
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


PACKETS = (9, 27, 81, 243, 729)
MULTIPLIERS = (1, 3)
LOG_SCALE = 1 << 21
ATANH = ((3, 1),)
COMPANION = ((17, 1), (26, 2), (19, 4))


def require(condition, context):
    if not condition:
        raise ValueError(context)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ('float', 'complex'):
            raise ValueError('inexact literal')
        if isinstance(node, ast.Name) and node.id in ('float', 'complex'):
            raise ValueError('inexact name')
        if isinstance(node, ast.Attribute) and node.attr in ('float', 'complex'):
            raise ValueError('inexact attribute')


def self_audit():
    audit(Path(__file__).read_bytes())
    for bad in ('1.0', '1j', 'float(1)', 'complex(1)', 'a.float(1)',
                'a.complex(1)', '1 / 2', 'assert True'):
        try:
            audit(bad)
        except ValueError:
            continue
        raise ValueError(('AST accepted', bad))


def emit(*values):
    sys.stdout.buffer.write((' '.join(map(str, values)) + '\n').encode('ascii'))


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def frac(x):
    return x - floor(x)


def nearest(x):
    return floor(x + F(1, 2))


def affine(interval, scale, shift=0):
    return interval[0] * scale + shift, interval[1] * scale + shift


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


def interval_floor(interval, context):
    lower, upper = interval
    first, last = floor(lower), ceil(upper) - 1
    require(lower < upper and first == last, (context, first % 4, last % 4))
    return first


def log_interval(bits, nodes):
    scale = 1 << bits
    total = error = 0
    for denominator, weight in nodes:
        power, terms = denominator, 0
        tail_numerator = 2 * weight * denominator**2 * scale
        while True:
            divisor = (2 * terms + 1) * power
            if tail_numerator <= divisor * (denominator**2 - 1):
                break
            total += (2 * weight * scale) // divisor
            power *= denominator**2
            terms += 1
        error += terms + 1
    return F(total, scale), F(total + error, scale)


def core_interval(bits):
    total, exponent = F(0), 3
    while exponent <= bits:
        total += F(1, exponent << exponent)
        exponent *= 3
    return total, total + F(2, exponent << exponent)


def cantor_interval(core, digits):
    source = interval_floor(affine(core, 3 * 4**digits), 'Cantor source prefix')
    target = 0
    for index in range(digits - 1, -1, -1):
        digit = (source >> (2 * index)) % 4
        target = 4 * target + (1 if digit < 2 else 2)
    return F(3 * target + 1, 3 * 4**digits), F(3 * target + 2, 3 * 4**digits)


def build_heads(terminal):
    head, core, denominator = F(0), F(0), 1
    next_core = 3
    rows = {}
    for i in range(1, terminal + 1):
        head *= 2
        core *= 2
        if i == next_core:
            core += F(1, i)
            next_core *= 3
        else:
            head += F(1, i)
            denominator = lcm(denominator, i)
        if i % 2 == 0:
            rows[i] = head, core, denominator
    return rows


def build_tails(terminal, cutoff):
    tail, result = F(0), {}
    for i in range(cutoff, 0, -1):
        tail = (tail + F(1, i)) * F(1, 2)
        if i - 1 <= terminal and i % 2:
            result[i - 1] = tail
    return result


def ba_lift(q, logarithm):
    entry = q + 1
    grid = lcm(*range(1, (entry + 2) // 3 + 1))
    while gcd(grid, 210) > 1:
        grid //= gcd(grid, 210)
    if grid == 1:
        return F(0)
    prime_product = 9 * prod(p for p in range(entry + 1, 3 * q)
                             if all(p % d for d in range(2, isqrt(p) + 1)))
    selected = interval_floor(affine(logarithm, grid << entry, F(1, 2)), 'BA-268 entry')
    z = prime_product * (-selected * pow(prime_product, -1, grid) % grid)
    require((z + selected) % grid == 0 and z % prime_product == 0, 'BA-268 CRT')
    return F(z, grid << entry)


@cache
def log2_integer(value):
    exponent = value.bit_length() - 1
    power = 1 << exponent
    if value == power:
        return exponent * LOG_SCALE, exponent * LOG_SCALE
    ln_lower, ln_upper = small_log(F(value - power, value + power))
    two_lower, two_upper = small_log(F(1, 3))
    lower = exponent * LOG_SCALE + floor(ln_lower * F(LOG_SCALE * two_upper.denominator, two_upper.numerator))
    upper = exponent * LOG_SCALE + ceil(ln_upper * F(LOG_SCALE * two_lower.denominator, two_lower.numerator))
    return lower, upper


@cache
def small_log(v):
    power, total = v, F(0)
    for j in range(16):
        total += power * F(2, 2 * j + 1)
        power *= v * v
    tail_denominator = 33 * (1 - v * v)
    return total, total + 2 * power * F(tail_denominator.denominator, tail_denominator.numerator)


def log_linear(terms, size):
    lower = upper = 0
    for value, coefficient in terms:
        if coefficient == 0:
            continue
        low, high = log2_integer(value)
        if coefficient < 0:
            low, high = high, low
        lower += coefficient * low
        upper += coefficient * high
    return lower // size, -(-upper // size)


def power_product(values):
    return prod(value**value for value in values if value)


def entropy(table):
    columns = [sum(table[c][label] for c in range(4)) for label in range(4)]
    cells = [cell for row in table for cell in row]
    size, hits = sum(columns), sum(table[k][k] for k in range(4))
    misses = size - hits
    require(power_product(columns) * power_product((hits, misses))
            <= power_product(cells) * size**size * 3**misses, 'exact Fano comparison')
    conditional = [(col, col) for col in columns] + [(cell, -cell) for cell in cells]
    surplus = log_linear(conditional + [(3, -size)], size)
    fano = log_linear([(size, size), (hits, -hits), (misses, -misses), (3, misses)], size)
    require(surplus[1] - surplus[0] <= 5 and fano[1] - fano[0] <= 5, 'entropy precision')
    collision = F(0)
    character_energy = F(0)
    for label, column in enumerate(columns):
        if not column:
            continue
        counts = [table[c][label] for c in range(4)]
        collision += F(sum(cell**2 for cell in counts), size * column)
        real, imag, parity = fourier(counts)
        character_energy += F(2 * (real**2 + imag**2) + parity**2, size * column)
    require(4 * collision == 1 + character_energy, 'conditional Fourier energy')
    if collision <= F(5, 16):
        require(surplus[0] > 0, 'strict collision threshold')
    return hits, surplus, fano, collision


def discrepancy(points, grid):
    size = len(points)
    ordered = sorted(points)
    lower, first = min((j * grid - size * x, j) for j, x in enumerate(ordered))
    upper, last = max(((j + 1) * grid - size * x, j) for j, x in enumerate(ordered))
    start, length = ordered[first], (ordered[last] - ordered[first]) % grid
    outside = sum((x - start) % grid > length for x in points)
    gap = F(length, grid) + F(outside, size)
    require(gap == 1 - F(upper - lower, grid * size), 'discrepancy extremizer')
    return gap, start, length, outside


def in_arc(x, start, length):
    return length >= 1 or (length > 0 and 0 < frac(x - start) <= length)


def verify_ceiling(q, starts, clock, raw, total):
    size, count = starts[-1] + 1, len(starts) - 1
    if not count:
        return 0
    grid = 1 << 36
    tail_cap = F(1, 4 * (q + 2))
    # Quantize the true orbit from a single certified prefix of the total.
    terminal_precision = (grid.bit_length() - 1) + 2 * (size - 1)
    prefix = interval_floor(affine(total, 1 << terminal_precision), ('total prefix', q))
    points = [(prefix >> (2 * (size - 1 - n))) % grid for n in range(size)]
    gap, start, length, outside = discrepancy(points, grid)
    ell = F(length + 1, grid)
    checks = 0
    for b in MULTIPLIERS:
        clocks = [(b * floor(q * clock[n])) % q for n in starts[:-1]]
        clock_error = count * (1 - discrepancy(clocks, q)[0])
        u_low, u_high = b * (F(start, grid) - tail_cap), b * (F(start, grid) + ell)
        u_width = u_high - u_low
        for residue in range(4):
            left_offset = F(2 * residue + 1, 8)
            present = union = common = 0
            for n, numer in zip(starts[:-1], clocks):
                g = F(numer, q)
                possible = in_arc(g, u_low - left_offset, F(1, 4) + u_width)
                required = in_arc(g, u_high - left_offset, F(1, 4) - u_width)
                hit = raw[b][n + 1] == residue
                if (points[n] - start) % grid <= length:
                    require((not hit or possible) and (not required or hit),
                            ('eq(4) row inclusion', q, n, b, residue))
                present += hit
                union += possible
                common += required
            require(common - outside <= present <= union + outside, 'eq(4) exact arc counts')
            bias = abs(present - F(count, 4))
            require(bias <= b * count * ell + outside + clock_error + b * count * tail_cap,
                    'eq(4) separate length and exception costs')
            require(bias <= max(b * count, size) * (gap + F(1, grid))
                    + clock_error + b * count * tail_cap, 'eq(4) explicit ceiling')
            checks += 1
    return checks


def frequency(starts, word):
    return tuple(sum(word[n] == r for n in starts) for r in range(4))


def fourier(counts):
    a, b, c, d = counts
    coefficients = (a - c, b - d, a + c - b - d)
    real, imag, parity = coefficients
    inverse = (2 * real + parity, 2 * imag - parity, -2 * real + parity, -2 * imag - parity)
    require(inverse == tuple(4 * count - sum(counts) for count in counts), 'Fourier inversion')
    return coefficients


def terminal_words(q, packet, total, clock):
    last = packet[-1]
    core_head = clock * F(1, 4**last)
    core_bracket = core_head, core_head + F(2, (3 * q) << (3 * q))
    tails = subtract(total, core_bracket)
    words = {}
    for b in MULTIPLIERS:
        lower, upper = affine(tails, 2 * b * 4**last)
        first, second = floor(lower), ceil(upper) - 1
        require(second - first in (0, 1), ('terminal word width', q, b))
        choices = tuple(tuple((candidate + 4**(last - n)) // (2 * 4**(last - n))
                              for n in packet) for candidate in (first, second))
        require(sum(a != z for a, z in zip(*choices)) <= 1, ('one rounded ambiguity', q, b))
        words[b] = choices
    return words


def show_sample(q, name, window, starts, raw, remainder_word, labels):
    table = [[0] * 4 for _ in range(4)]
    for n in starts:
        table[remainder_word[n]][labels[n]] += 1
    hits, surplus, fano, collision = entropy(table)
    if name in ('shift', 'cantor'):
        require(hits == 0 and collision >= F(1, 3), (name, q, window, 'genuine matches'))
    residues = [frequency(starts[1:], raw[b]) for b in MULTIPLIERS]
    triples = [fourier(counts) for counts in residues]
    joint_rows = '/'.join(','.join(map(str, row)) for row in table)
    emit(q, name, window, len(starts), *residues, *triples,
         'entry residues', *(raw[b][starts[0]] for b in MULTIPLIERS), joint_rows,
         'matches', hits, 'H-log2(3)', surplus, 'Fano', fano, 'collision', collision)
    return hits


def certify_packet(q, rows, tails, logs, core, cantor, cutoff):
    first, last = (q + 1) // 2, (3 * q - 1) // 2
    packet = range(first, last + 1)
    window = range(first, 5 * q // 8 + 1)
    require(len(packet) == q, ('packet size', q))
    lift = ba_lift(q, logs[0])
    core_shift = add(affine(core, 4), (F(1, 3), F(1, 3)))
    core_cantor = add(affine(core, 4), cantor)
    totals = {'literal': logs[0], 'shift': core_shift, 'cantor': core_cantor,
              'BA-268': affine(logs[0], 1, lift)}
    shifts = {'shift': subtract(core_shift, logs[0]), 'cantor': subtract(core_cantor, logs[0])}
    clock, labels = {}, {}
    clearance_ties = {b: 0 for b in MULTIPLIERS}
    counts = 0
    for name, total in totals.items():
        raw = {b: {} for b in MULTIPLIERS}
        rounded_true = {b: [] for b in MULTIPLIERS}
        word, rounding_changes = {}, {b: [] for b in MULTIPLIERS}
        for n in packet:
            i = 2 * n
            scale = 1 << i
            head, g, denominator = rows[i]
            clock[n] = g
            labels[n] = interval_floor(affine(core, 12 * scale), ('label', q, n)) % 4
            require(labels[n] == floor(12 * g) % 4, ('label clock', q, n))
            remainder = affine(subtract(total, core), scale)
            word[n] = interval_floor(affine(remainder, 4), ('true remainder', name, q, n)) % 4
            if name == 'literal':
                companion_remainder = affine(subtract(logs[1], core), 4 * scale)
                require(interval_floor(companion_remainder, 'companion true remainder') % 4 == word[n],
                        ('two true digits', q, n))
                cap = F(1, (cutoff + 1) << (cutoff - i))
                numerator = int(denominator * head)
                require(numerator == denominator * head, 'head lattice')
                for log in logs:
                    projected = affine(log, scale, -g - tails[i])
                    enclosure = affine((projected[0] - cap, projected[1]), denominator, F(1, 2))
                    require(interval_floor(enclosure, 'unwrapped numerator') == numerator,
                            ('anchor recovery', q, n))
            if name == 'BA-268':
                increment = denominator * scale * lift
                require(increment.denominator == 1, ('BA-268 lattice', q, n))
                if lift:
                    require(increment != 0, 'literal anchor must veto the translation')
                head += scale * lift
            for b in MULTIPLIERS:
                if name in shifts:
                    interval = affine(shifts[name], b * scale, b * head + F(1, 2))
                    rounded = interval_floor(interval, ('translated raw', name, q, n, b))
                else:
                    rounded = nearest(b * head)
                    if name == 'literal':
                        distance = abs(frac(b * head) - F(1, 2))
                        require(distance == 0 or distance >= F(1, 2 * denominator), 'boundary clearance')
                        from_numerator = ((2 * b * numerator + denominator) % (8 * denominator)) // (2 * denominator)
                        require(rounded % 4 == from_numerator, 'literal signed residue')
                        clearance_ties[b] += distance == 0
                raw[b][n] = rounded % 4
                # Includes exact endpoints if an interval certifies their floor.
                actual = interval_floor(affine(remainder, b, F(1, 2)),
                                        ('rounded true remainder', name, q, n, b))
                rounded_true[b].append(actual)
                if rounded != actual:
                    require(actual == rounded + 1, ('rounding change sign', name, q, n, b))
                    rounding_changes[b].append(n)
        possible_words = terminal_words(q, packet, total, clock[last])
        for b, changes in rounding_changes.items():
            require(tuple(rounded_true[b]) in possible_words[b], ('common terminal word', q, name, b))
            h = 0
            while 4**(h + 1) * 4 * b <= q + 2:
                h += 1
            require(all(v - u > h for u, v in zip(changes, changes[1:])),
                    ('half-boundary spacing', q, name, b))
        for label, starts in (('B', packet), ('W', window)):
            checked = verify_ceiling(q, starts, clock, raw, total)
            counts += checked
            hits = show_sample(q, name, label, starts, raw, word, labels)
            if name == 'BA-268' and q == 243 and label == 'W':
                require(lift > 0 and hits == 0, 'published BA-268 window')
                require(tuple(frequency(starts[1:], raw[b])[0] for b in MULTIPLIERS) == (7, 9),
                        'published BA-268 active counts')
        emit('rounding changes', q, name, *(len(rounding_changes[b]) for b in MULTIPLIERS))
    emit('boundary ties', q, *(clearance_ties[b] for b in MULTIPLIERS), 'BA nonzero', int(lift != 0))
    return counts


def solve_linear(matrix):
    for j in range(len(matrix)):
        pivot = next(i for i in range(j, len(matrix)) if matrix[i][j])
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        entry = matrix[j][j]
        matrix[j] = [value * F(entry.denominator, entry.numerator) for value in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [a - row[j] * b for a, b in zip(row, matrix[j])]
    return [row[-1] for row in matrix]


def cantor_law():
    # V = (a + V')/4 with a uniform on (1,2,4,5). Solve its CDF on the 1/24 grid.
    interior = list(range(9, 40))
    increments = (1, 2, 4, 5)
    system = []
    for x in interior:
        images = [4 * x - 24 * a for a in increments]
        system.append([F(4 * (x == y) - images.count(y)) for y in interior]
                      + [F(sum(y >= 40 for y in images))])
    cdf = dict(zip(interior, solve_linear(system)))

    def probability(x):
        if x <= 8:
            return F(0)
        if x >= 40:
            return F(1)
        return cdf[x]

    require(all(probability(x) <= probability(x + 1) for x in range(8, 40)), 'Cantor CDF monotonicity')
    require(all(4 * probability(x) == sum(probability(4 * x - 24 * a) for a in increments)
                for x in range(8, 41)), 'Cantor CDF exact equations')
    require(probability(24) == F(1, 2), 'Cantor carry probability')
    for b in MULTIPLIERS:
        counts = [F(0)] * 4
        for j in range(-1, 8 * b):
            upper = F(3 * (2 * j + 1), b)
            lower = F(3 * (2 * j - 1), b)
            require(lower.denominator == upper.denominator == 1, 'Cantor threshold grid')
            counts[j % 4] += probability(int(upper)) - probability(int(lower))
        expected = (F(1, 16), F(1, 4), F(7, 16), F(1, 4)) if b == 1 else (
            F(13, 48), F(1, 4), F(11, 48), F(1, 4))
        require(tuple(counts) == expected, 'Cantor exact limiting rounded law')
        emit('Cantor limiting rounded', b, ','.join(map(str, counts)))
    shift_cells = [[0] * 4 for _ in range(4)]
    for j in range(12):
        x = F(2 * j + 1, 24)
        shift_cells[floor(4 * (x + F(1, 3))) % 4][floor(4 * x)] += 1
    require(shift_cells == [[(0, 2, 1, 0)[(c - label) % 4] for label in range(4)] for c in range(4)],
            'shift limiting law')
    ba_cells = [[0] * 4 for _ in range(4)]
    for j in range(12):
        x = F(2 * j + 1, 24)
        ba_cells[floor(-4 * x) % 4][floor(12 * x) % 4] += 1
    require(ba_cells == [[int(c != label) for label in range(4)] for c in range(4)],
            'BA-268 limiting law')
    emit('shift limiting H=log2(3)-2/3; Cantor limiting H=1; BA-268 W limiting H=log2(3)')


def main():
    self_audit()
    require(F(9, 8) * F(27, 25)**2 * F(10, 9)**4 == 2, 'three-node log identity')
    terminal = 3 * max(PACKETS) - 1
    denominator = lcm(*range(1, terminal + 1))
    cutoff = terminal + denominator.bit_length() + 6
    logs = tuple(log_interval(cutoff + 32, nodes) for nodes in (ATANH, COMPANION))
    require(max(log[0] for log in logs) < min(log[1] for log in logs), 'log brackets overlap')
    core = core_interval(2 * terminal + 256)
    cantor = cantor_interval(core, terminal + 56)
    rows = build_heads(terminal)
    tails = build_tails(terminal, cutoff)
    emit('q origin sample size terminal-raw1 terminal-raw3 Fourier1 Fourier3 entry joint(C rows,L columns)',
         'entropy scale', LOG_SCALE)
    cantor_law()
    total_checks = sum(certify_packet(q, rows, tails, logs, core, cantor, cutoff) for q in PACKETS)
    require(total_checks == 288, ('eq(4) coverage', total_checks))
    emit('eq(4) exact residue bounds', total_checks, 'AST rejection cases', 8)


if __name__ == '__main__':
    main()
