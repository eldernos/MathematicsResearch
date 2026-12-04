"""Exact finite replay for the four Wave III results."""

import ast
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digits(code, base, length):
    result = []
    for _ in range(length):
        code, digit = divmod(code, base)
        result.append(digit)
    require(code == 0, 'digit width overflow')
    return tuple(reversed(result))


def encode(word, base):
    code = 0
    for digit in word:
        code = base * code + digit
    return code


def floor_log(base, number):
    lower, upper = 0, number.bit_length()
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if base**middle <= number:
            lower = middle
        else:
            upper = middle
    return lower


def ceil_log(base, number):
    return 1 + floor_log(base, number - 1)


def valuation(number, prime):
    require(number != 0, 'valuation of zero')
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


def inverse(value, modulus):
    a, b = value % modulus, modulus
    u, v = 1, 0
    while b:
        quotient, remainder = divmod(a, b)
        a, b = b, remainder
        u, v = v, u - quotient * v
    require(a == 1, 'modular inverse of a nonunit')
    return u % modulus


def stoneham_data(b, c, last):
    result = [(0, 1)]
    for k in range(1, last + 1):
        denominator = c**k * b ** (c**k)
        a, d = result[-1]
        require(denominator % d == 0, 'Stoneham denominator nesting')
        result.append((1 + a * (denominator // d), denominator))
    return result


def word_code(numerator, denominator, radix, length):
    return radix**length * (numerator % denominator) // denominator


def certified_prefix(model, next_denominator, base, length):
    a, d = model
    lo = a * base**length // d
    hi = (a * next_denominator + 2 * d) * base**length // (d * next_denominator)
    require(lo == hi, f'prefix guard at {base}^{length}')
    return lo


def stoneham_windows():
    cases = {
        (2, 3): ((2, 3), (2, 3, 4), (3, 4, 5), (2, 5)),
        (2, 9): ((2, 3, 4),),
    }
    same_level = {(2, 3): (True, False, True, False), (2, 9): (True,)}
    for (b, c), tuples in cases.items():
        data = stoneham_data(b, c, 9 if c == 3 else 5)
        for ps, expected in zip(tuples, same_level[b, c]):
            bases = tuple(5 * b**p for p in ps)
            require((bases[-1] < b ** (c * ps[0])) == expected, 'threshold sign')
            offsets = (0, 1) if (c, ps) == (3, (2, 5)) else (0,) * len(ps)
            for k in ((5, 6) if c == 3 else (2, 3)):
                left = max((c ** (k + j) + p - 1) // p for p, j in zip(ps, offsets))
                right = min(ceil_log(base, data[k + j + 1][1]) for base, j in zip(bases, offsets))
                same_left = (c**k + ps[0] - 1) // ps[0]
                same_right = ceil_log(bases[-1], data[k + 1][1])
                require((same_right > same_left) == expected, 'actual same-level intersection')
                if not expected and offsets[-1] == 0:
                    continue
                require(right >= left + 12, 'nonempty sample inside the overlap')
                for base, p, j in zip(bases, ps, offsets):
                    level = k + j
                    a, d = data[level]
                    q = c**level
                    for n in range(left, min(right - 4, left + 8)):
                        unit = a * pow(5, n, q) * pow(b, p * n - q, q) % q
                        require(gcd(unit, q) == 1, 'cleared numerator is a unit')
                        require(Fraction(unit, q) == Fraction(a * base**n % d, d), 'cleared orbit')
                        prefix = certified_prefix(data[level + 1], data[level + 2][1], base, n + 2)
                        require(prefix % base**2 == word_code(unit, q, base, 2), 'joint word guard')
    # At the largest tested common level the negative-overlap example has no
    # common interval even if different levels are admitted.
    data = stoneham_data(2, 3, 8)
    for k in (6, 7):
        left, right = (3**k + 1) // 2, ceil_log(20, data[k + 1][1])
        for j in range(k - 1, k + 2):
            lo = (3**j + 3) // 4
            hi = ceil_log(80, 3 ** (j + 1) * 2 ** (3 ** (j + 1)))
            require(max(left, lo) >= min(right, hi), 'negative mixed-level overlap')
    # Independently sum the exact pair-window lengths at both endpoint types.
    k = 8
    data = stoneham_data(2, 3, k + 1)
    widths = [max(0, ceil_log(40, data[j + 1][1]) - (3**j + 1) // 2) for j in range(1, k + 1)]
    density_left = Fraction(sum(widths[:-1]), (3**k + 1) // 2)
    density_right = Fraction(sum(widths), ceil_log(40, data[k + 1][1]))
    require(Fraction(6, 100) < density_left < Fraction(7, 100), 'sampled lower coverage')
    require(Fraction(16, 100) < density_right < Fraction(18, 100), 'sampled upper coverage')
    for c, bases, primes, offsets in (
        (3, (20, 40, 80), (3,), (0, 0, 0)),
        (3, (40, 80, 160), (3,), (0, 0, 0)),
        (3, (20, 160), (3,), (1, 0)),
        (6, (175, 875, 4375), (2, 3), (0, 0, 0)),
    ):
        for k in (6, 8):
            modulus = c**k
            j = (k + 1) // 2
            step = lcm(2, *(p - 1 for p in primes)) * c**j
            length = c ** (k - j)
            jumps = [pow(base, step, modulus) - 1 for base in bases]
            require(all(jump % c**j == 0 for jump in jumps), 'common binomial step')
            require(all(pow(base, step * length, modulus) == 1 for base in bases), 'common period')
            for n in (0, 1, 11, step - 1):
                starts = [pow(base, n, modulus) for base in bases]
                weights = [(-2 if i % 2 else 1) * c**offset for i, offset in enumerate(offsets)]
                phase = sum(w * a for w, a in zip(weights, starts))
                slope = sum(w * a * d for w, a, d in zip(weights, starts, jumps))
                for ell in (0, 1, 2, length - 1):
                    actual = sum(w * pow(base, n + ell * step, modulus) for w, base in zip(weights, bases))
                    require((actual - phase - ell * slope) % modulus == 0, 'linearized character')
                if length <= 100:
                    histogram = Counter((phase + ell * slope) % modulus for ell in range(length))
                    require(len(histogram) == modulus // gcd(slope, modulus), 'stationary character support')
                    require(set(histogram.values()) == {length // len(histogram)}, 'linear character multiplicities')
    print('Stoneham windows: same and mixed levels, joint words and common binomial steps')


def stoneham_gaps():
    for b, c, base, p, q in ((2, 3, 20, 2, 5), (2, 3, 40, 3, 5), (3, 5, 6, 1, 2)):
        levels = (5, 6) if base == 40 else (4, 5)
        data = stoneham_data(b, c, levels[-1] + 2)
        for k in levels:
            m = c**k
            a, d = data[k]
            s = ceil_log(base, d)
            end = (m + p - 1) // p
            require(s < end - 10, 'nontrivial pre-clearing gap')
            prefix = certified_prefix(data[k + 1], data[k + 2][1], base, end + 1)
            orbit = []
            for n in range(s, end):
                exp = m - p * n
                den = b**exp * m
                numerator = a * pow(q, n, den) % den
                phase = Fraction(numerator, den)
                require(phase.denominator == den, 'reduced pre-clearing denominator')
                prior_a, prior_d = data[k - 1]
                head = Fraction(prior_a * base**n % prior_d, prior_d)
                split = head + Fraction(q**n, den)
                require(m % head.denominator == 0, 'prior level is cleared')
                require(split % 1 == phase, 'gap split with wrap')
                require(q**n >= den, 'growth after s_k')
                require(word_code(numerator, den, base, 2) == prefix // base ** (end - n - 1) % base**2,
                        'direct gap word')
                orbit.append(phase)
            require(all((base * x) % 1 == y for x, y in zip(orbit, orbit[1:])), 'transient recurrence')
            e = m - p * s
            fixed_z = a * pow(q, s, m) * inverse(b**e, m) % m
            for w in (0, base + 1, base**2 - 1):
                lo = Fraction(w, base**2)
                hi = Fraction(w + 1, base**2)
                scale = b**e
                t = (lo - Fraction(fixed_z, m)) % 1 * scale
                t = -(-t.numerator // t.denominator)
                if t % b == 0:
                    t += 1
                residue = (fixed_z * scale + t * m) % (scale * m)
                alternate_phase = Fraction(residue, scale * m)
                require(lo <= alternate_phase < hi and gcd(residue, scale * m) == 1, 'branch word reach')
                require((base ** (end - s) * alternate_phase) % 1 == (base ** (end - s) * orbit[0]) % 1,
                        'same cleared phase after different gap word')
    print('Stoneham gaps: six exact transient blocks and cleared-orbit branch witnesses')


def reach(graph, start):
    visited = {start}
    queue = [start]
    for state in queue:
        for target in graph[state]:
            if target not in visited:
                visited.add(target)
                queue.append(target)
    return visited


def graph_kind(graph):
    if not graph:
        return '-'
    reachable = {state: reach(graph, state) for state in graph}
    cyclic = False
    for state, targets in graph.items():
        internal = sum(state in reachable[target] for target in targets)
        if internal > 1:
            return 'P'
        cyclic |= internal == 1
    return 'R' if cyclic else '-'


def ternary_recurrence():
    words = tuple(product(range(3), repeat=2))
    for mask in range(1 << len(words)):
        allowed = {pair for i, pair in enumerate(words) if mask >> i & 1}
        graph = {a: [b for b in range(3) if (a, b) in allowed] for a in range(3)}
        cycles = []
        for size in (1, 2, 3):
            for cycle in product(range(3), repeat=size):
                if len(set(cycle)) != size or cycle[0] != min(cycle):
                    continue
                if all(pair in allowed for pair in zip(cycle, cycle[1:] + cycle[:1])):
                    cycles.append(set(cycle))
        branching = any(a & b for i, a in enumerate(cycles) for b in cycles[i + 1:])
        require((graph_kind(graph) == 'P') == branching, 'pair SCC versus simple cycles')
    data = stoneham_data(2, 3, 8)
    for k in range(2, 7):
        a, d = data[k]
        start = floor_log(3, d)
        end = floor_log(3, data[k + 1][1])
        q = 2 ** (3**k)
        for n in (start, start + 1, (start + end) // 2, end - 1):
            u = a * pow(3, n - k, q) % q
            require(u % 8 in (1, 3), 'dyadic orbit classes')
            require(Fraction(u, q) == Fraction(a * 3**n % d, d), 'direct dyadic phase')
        old = a * 3**end // d
        new = certified_prefix(data[k + 1], data[k + 2][1], 3, end)
        carry = new - old
        require(carry in (0, 1), 'one carry per stitch')
        switched = 0
        if carry:
            trail = valuation(old + 1, 3)
            require(old % 3**trail == 3**trail - 1 and new % 3**trail == 0, 'exact carry suffix')
            switched = min(trail, end - start)
        left = digits(old % 3 ** (end - start), 3, end - start)
        right = digits(new % 3 ** (end - start), 3, end - start)
        for length in (1, 2, 3, 4):
            count = lambda string: Counter(string[i:i + length] for i in range(len(string) - length + 1))
            before, after = count(left), count(right)
            significant = (before.keys() | after.keys()) - {(0,) * length, (2,) * length}
            require(sum(abs(before[w] - after[w]) for w in significant) <= 4 * length, 'carry word loss')
            for extreme, direction in ((0, 1), (2, -1)):
                word = (extreme,) * length
                require(abs(after[word] - before[word] - direction * switched) <= 4 * length,
                        'signed extreme carry correction')
    # Force a long carry and every placement of its pivot relative to a stitch.
    for trail in range(1, 20):
        left = (2, 0, 1) + (2,) * trail
        right = (2, 0, 2) + (0,) * trail
        require(encode(right, 3) == encode(left, 3) + 1, 'long carry witness')
        for begin in range(len(left)):
            clipped_switched = min(trail, len(left) - begin)
            for length in (1, 2, 3):
                words_at = lambda stream: Counter(stream[i:i + length] for i in range(begin, len(stream) - length + 1))
                x, y = words_at(left), words_at(right)
                require(sum(abs(x[w] - y[w]) for w in (x.keys() | y.keys()) - {(0,) * length, (2,) * length})
                        <= 4 * length, 'clipped long carry comparison')
                for extreme, direction in ((0, 1), (2, -1)):
                    word = (extreme,) * length
                    require(abs(y[word] - x[word] - direction * clipped_switched) <= 4 * length,
                            'clipped signed extreme carry correction')
    print('Ternary: 512 pair languages and exact dyadic stitch and carry comparisons')


def affine_graph(base, multiplier, excluded, shift):
    allowed = sorted(set(range(base)) - {excluded})
    low = Fraction(allowed[0] - multiplier * allowed[-1], base - 1)
    high = Fraction(allowed[-1] - multiplier * allowed[0], base - 1)
    if not low <= shift <= high:
        return {}
    pending = [shift]
    graph = {}
    for state in pending:
        if state in graph:
            continue
        graph[state] = []
        for a, e in product(allowed, repeat=2):
            target = base * state - e + multiplier * a
            if low <= target <= high:
                graph[state].append(target)
                pending.append(target)
    return graph


def matrix_kind(matrix):
    return graph_kind({i: [j for j, count in enumerate(row) for _ in range(count)]
                       for i, row in enumerate(matrix)})


def dyadic_carry_matrix(base, d):
    matrix = [[0, 0], [0, 0]]
    for a in range(base):
        for incoming in (0, 1):
            outgoing, e = divmod(2 * a + incoming, base)
            if a != d and e != d:
                matrix[outgoing][incoming] += 1
    return matrix


def carry_classification():
    special = {
        3: (((1, 0), (1, 1)), ((1, 0), (0, 1)), ((1, 1), (0, 1))),
        4: (((1, 1), (1, 2)), ((1, 0), (2, 1)), ((1, 2), (0, 1)), ((2, 1), (1, 1))),
        5: (((2, 1), (2, 2)), ((2, 0), (1, 3)), ((1, 2), (2, 1)), ((3, 1), (0, 2)), ((2, 2), (1, 2))),
    }
    for base in range(3, 32):
        for d in range(base):
            matrix = dyadic_carry_matrix(base, d)
            if base in special:
                require(tuple(map(tuple, matrix)) == special[base][d], 'small doubling matrix')
            else:
                require(min(map(min, matrix)) >= base // 2 - 2, 'doubling entry bound')
            expected = 'R' if base == 3 or (base == 4 and d in (1, 2)) else 'P'
            require(matrix_kind(matrix) == expected, 'doubling classification')
            # The strict relation 2x - carry = y gives the same full-tail test
            # after taking the union over the two possible integer parts.
            strict = [graph_kind(affine_graph(base, 2, d, Fraction(-a))) for a in (0, 1)]
            require(('P' if 'P' in strict else 'R') == expected, 'independent doubling graph')
    for base in range(3, 10):
        for d in range(base):
            allowed = sorted(set(range(base)) - {d})
            weights = Counter(e - a for a, e in product(allowed, repeat=2))
            size = Fraction(allowed[-1] - allowed[0], base - 1)
            for a in range(1, base - 1):
                r = Fraction(a, base - 1)
                graph = affine_graph(base, 1, d, r)
                expected = {r: [r] * weights[a]}
                if r - 1 >= -size:
                    if weights[a + 1]:
                        expected[r] += [r - 1] * weights[a + 1]
                        expected[r - 1] = [r] * weights[a - base] + [r - 1] * weights[a - base + 1]
                require({t: Counter(es) for t, es in graph.items()} ==
                        {t: Counter(es) for t, es in expected.items()}, 'constant-phase translation matrix')
    for k in range(1, 5):
        for a in range(3**k + 1):
            expected = 'P' if a % 2 == 0 else 'R'
            graph = affine_graph(3, 1, 1, Fraction(a, 3**k))
            require(graph_kind(graph) == expected, 'strict ternary terminating translation parity')
    shifts = tuple(map(Fraction, ('-1/2', '-1/3', '-1/4', '0', '1/4', '1/3', '1/2')))
    rows = ('RRPPPRR', 'PRRRPRP', 'RRPPPRR', 'RPRPPPR', 'PRPRPRP', 'PRRRPRP', 'PRPPPRP', 'PRRRRRP')
    for m, row in enumerate(rows, 1):
        observed = ''.join(graph_kind(affine_graph(3, m, 1, r)) for r in shifts)
        require(observed == row, f'strict real Cantor table for m={m}')
    # Eventual forward-orbit check at r = 1/3 (forward phases {1/3, 0}, integer offsets in [-m, 1]).
    for m in range(1, 9):
        phases = (Fraction(1, 3), Fraction(0))
        eventual_pos = any(
            graph_kind(affine_graph(3, m, 1, phase - j)) == 'P'
            for phase in phases for j in range(-1, m + 1)
        )
        require(eventual_pos == (m in (1, 3, 4, 7)), f'eventual forward-orbit Cantor check for m={m}, r=1/3')
    for den in range(2, 23):
        for num in range(den + 1):
            r = Fraction(num, den)
            graph = affine_graph(3, 1, 1, r)
            # Independent construction by balanced ternary on [-1/2, 1/2].
            graph_positive = False
            pending = [(r * Fraction(1, 2), ())]
            for state, history in pending:
                seen = tuple(s for s, _ in history)
                if state in seen:
                    graph_positive |= any(a == 0 for _, a in history[seen.index(state):])
                    continue
                for choice in (-1, 0, 1):
                    next_state = 3 * state - choice
                    if abs(next_state) <= Fraction(1, 2):
                        pending.append((next_state, history + ((state, choice),)))
            require((graph_kind(graph) == 'P') == graph_positive, 'balanced ternary translation')
    print('Carry classification: doubling through base 31, rational translations and 56 real Cantor cases')


def cyclic_counts(word, width):
    extended = word + word[:width - 1]
    return Counter(extended[i:i + width] for i in range(len(word)))


def exact_binary_order(code, length, order):
    word = digits(code, 2, length)
    counts = cyclic_counts(word, order)
    deeper = cyclic_counts(word, order + 1)
    return (len(counts) == 2**order and set(counts.values()) == {length // 2**order}
            and (len(deeper) != 2 ** (order + 1) or len(set(deeper.values())) != 1))


def debruijn_binary(order):
    """Read an Euler circuit of the binary overlap graph."""
    mask = (1 << (order - 1)) - 1
    exits = [0] * (mask + 1)
    stack = [(0, 0)]
    reverse_edges = []
    while stack:
        state, edge = stack[-1]
        if exits[state] == 2:
            reverse_edges.append(edge)
            stack.pop()
        else:
            bit = exits[state]
            exits[state] += 1
            stack.append((((state << 1) | bit) & mask, bit))
    return tuple(reversed(reverse_edges[:-1]))


def verify_lift(length, low, high, multiplier, source, target):
    modulus = 2**length - 1
    require(0 < source < modulus and 0 < target < modulus and multiplier > 1, 'nontrivial lift')
    require(multiplier * source % modulus == target, 'integer multiplication of templates')
    require(exact_binary_order(source, length, low), 'source exact order')
    require(exact_binary_order(target, length, high), 'destination exact order')
    # Certify identical leading template words for two exact positive sparse
    # perturbations, hundreds of shifts from either rational boundary.
    perturbation = sum((Fraction(1, 2 ** (2**j)) for j in range(7, 10)), Fraction(0))
    for n in (0, 1, 7, 19):
        for code, amount in ((source, perturbation), (target, multiplier * perturbation)):
            width = high + 1
            model = Fraction(code, modulus) * 2 ** (n + width)
            bound = model + amount * 2 ** (n + width)
            require(model // 1 == bound // 1, 'sparse template carry guard')


def order_lifts():
    for witness in ((8, 1, 3, 7, 149, 23), (16, 1, 4, 7, 19087, 2539),
                    (32, 1, 5, 7, 3691939935, 73775775), (32, 2, 5, 7, 1851240836, 73783967),
                    (32, 3, 5, 7, 1851398084, 74884703)):
        verify_lift(*witness)
    for high in range(2, 8):
        length = 3 * 2**high
        modulus = 2**length - 1
        source = modulus // 3 + 1
        require(gcd(source, modulus) == 1, 'parametric source is a unit')
        target = encode(debruijn_binary(high) * 3, 2)
        multiplier = target * inverse(source, modulus) % modulus
        require(multiplier > 1, 'parametric multiplier is nontrivial')
        require(multiplier * source % modulus == target, 'parametric lift congruence')
        require(exact_binary_order(source, length, 1) and exact_binary_order(target, length, high),
                'parametric exact orders')
    print('Order lifts: five multiplier-seven certificates and six parametric instances')


def e3_events(r, j):
    a = j * (6 * j - 1)
    top = 3**r - 1
    result = []
    for pos, complement in ((a, False), (a + 6 * j + 1, True)):
        index, offset = divmod(pos - 1, r)
        digit = 3 ** (r - 1 - offset)
        result.append((index, top - digit if complement else digit))
    for cut, complement in ((a + 2 * j, False), (a + 8 * j + 2, True)):
        index, offset = divmod(cut, r)
        if offset:
            digit = 3 ** (r - offset) - 1
            result.append((index, top - digit if complement else digit))
    return sorted(result)


def euler_prefix(base, length, cube):
    # The alternating term/group bound uses the *first unused* term. For
    # pentagonal pairs each group has norm less than twice its first term.
    total = base**length
    n = 1
    while True:
        if cube:
            places = (n * (n + 1) // 2,)
            coefficient = 2 * n + 1
        else:
            places = (n * (3 * n - 1) // 2, n * (3 * n + 1) // 2)
            coefficient = 1
        if places[0] > length:
            require((coefficient if cube else 2) < base ** (places[0] - length), 'alternating tail below one')
            total -= n % 2
            return total
        require(places[-1] <= length, 'prefix must end in a full group')
        total += (-1)**n * coefficient * sum(base ** (length - p) for p in places)
        n += 1


def euler_powers():
    # End at a complete pentagonal pair, with room to test all alignments.
    length = 65 * (3 * 65 + 1) // 2
    ternary = digits(euler_prefix(3, length, False), 3, length)
    for r in range(1, 9):
        grouped = tuple(encode(ternary[i:i + r], 3) for i in range(0, length - r + 1, r))
        periodic = Counter(d for j in range(r, 2 * r) for _, d in e3_events(r, j))
        if r == 3:
            require(periodic == dict.fromkeys((1, 2, 3, 8, 9, 17, 18, 23, 24, 25), 1), 'base 27 rare classes')
            require(grouped[0] == 15 and grouped.count(15) == 1, 'base 27 initial exception')
            expected_rare = {0: 15}
            for j in range(1, 32):
                for index, code in e3_events(r, j):
                    require(index not in expected_rare, 'base 27 disjoint early events')
                    expected_rare[index] = code
            prefix = grouped[:(32 * (6 * 32 - 1) - 1) // 3]
            require({index: code for index, code in enumerate(prefix) if code not in (0, 26)} == expected_rare,
                    'base 27 all rare codes including startup')
            for j in range(1, 12):
                previous, current, following = [dict((code, index) for index, code in e3_events(r, j + offset))
                                                for offset in (0, 3, 6)]
                require(previous.keys() == current.keys() == following.keys(), 'base 27 recurring event types')
                for code, index in current.items():
                    require(following[code] - 2 * index + previous[code] == 36, 'base 27 gap polynomial')
        events = {}
        for j in range(r + 1, 32):
            for index, code in e3_events(r, j):
                require(index not in events, 'isolated Euler digit event')
                events[index] = code
        start = ((r + 1) * (6 * (r + 1) - 1) + r - 2) // r
        stop = (32 * (6 * 32 - 1) - r) // r
        for index in range(start, stop):
            code = grouped[index]
            if index in events:
                require(code == events[index], 'exact aligned Euler digit')
            else:
                require(code in (0, 3**r - 1), 'no extra aligned Euler events')
    for base in (2, 3, 5):
        end = 96 * 97 // 2
        stream = digits(euler_prefix(base, end, True), base, end)
        for n in range(12, 97):
            last = n * (n + 1) // 2
            prior = last - n
            effective = 2 * n if n % 2 == 0 else -(2 * n + 1)
            for width in (1, 2, 3, 4):
                for finish in range(prior + width, last + 1):
                    code = encode(stream[finish - width:finish], base)
                    require(code == (effective // base ** (last - finish)) % base**width, 'signed cube floor')
            h = ceil_log(base, 2 * n + 2)
            require(set(stream[prior:last - h]) == {0 if n % 2 == 0 else base - 1}, 'cube extreme core')
        for r, width in ((1, 2), (2, 2), (3, 3)):
            for h in (3, 4):
                step = 4 * r
                precision = base ** (h + width)
                g = gcd(step, precision)
                require(base**h % g == 0, 'progression stride divides cylinder length')
                for offset in range(2 * r):
                    start = 2 * offset if offset % 2 == 0 else -(2 * offset + 1)
                    signed_step = step if offset % 2 == 0 else -step
                    for j in range(1, 5):
                        n_val = offset + 2 * r * j
                        if 12 <= n_val <= 96:
                            actual_eff = 2 * n_val if n_val % 2 == 0 else -(2 * n_val + 1)
                            require(actual_eff == start + signed_step * j, 'cube progression step matches actual effective coefficient')
                    counts = Counter(((start + signed_step * j) % precision) // base**h
                                     for j in range(precision // g))
                    require(len(counts) == base**width and set(counts.values()) == {base**h // g},
                            'all cube codes including extremes in a full progression')
    print('Euler power radices: E_3 alignments through width eight and three signed cube expansions')


def exact_source():
    tree = ast.parse(Path(__file__).read_text(encoding='utf-8'))
    forbidden_imports = {'math', 'cmath', 'numpy', 'scipy', 'decimal'}
    exact_math_names = {'gcd', 'lcm', 'isqrt', 'comb', 'perm', 'factorial', 'prod'}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), 'assert or true division')
        if isinstance(node, ast.Import):
            require(all(alias.name.split('.')[0] not in forbidden_imports for alias in node.names), 'inexact module import')
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split('.')[0]
            if root == 'math':
                require(all(alias.name in exact_math_names for alias in node.names), 'inexact math import')
            else:
                require(root not in forbidden_imports, 'inexact from-import')
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), 'inexact literal')
        if isinstance(node, ast.Name):
            require(node.id != '__debug__', 'debug-dependent branch')
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            require(node.func.id not in {'float', 'complex'}, 'float or complex constructor call')
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            require(not (isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub)), 'negative power')


def main():
    exact_source()
    stoneham_windows()
    stoneham_gaps()
    ternary_recurrence()
    carry_classification()
    order_lifts()
    euler_powers()
    print('Phase 46 Wave III exact replay passed')


if __name__ == '__main__':
    main()
