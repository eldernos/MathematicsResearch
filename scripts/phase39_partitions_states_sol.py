"""Exact finite checks for Phase 39 Wave I, Tracks H and I."""

import ast
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def audit_source():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, ast.Div), node.lineno
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, node.lineno
        if isinstance(node, ast.Name):
            assert node.id not in {"float", "complex"}, node.lineno
        if isinstance(node, ast.ImportFrom):
            allowed = {
                "collections": {"Counter"},
                "fractions": {"Fraction"},
                "itertools": {"combinations"},
                "math": {"gcd", "isqrt", "lcm", "prod"},
                "pathlib": {"Path"},
            }
            assert {name.name for name in node.names} <= allowed.get(node.module, set())
        if isinstance(node, ast.Import):
            assert {name.name for name in node.names} == {"ast"}


def valuation(value, prime):
    assert value != 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def factor(value):
    factors = {}
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            exponent = valuation(value, divisor)
            factors[divisor] = exponent
            value //= divisor**exponent
        divisor += 1
    if value > 1:
        factors[value] = 1
    return factors


def order(value, modulus):
    if modulus == 1:
        return 1
    current = value % modulus
    length = 1
    while current != 1:
        current = current * value % modulus
        length += 1
    return length


def centered(value, modulus):
    value %= modulus
    return value - modulus if 2 * value > modulus else value


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def distance(value):
    value %= 1
    return min(value, 1 - value)


def taylor(index):
    return Fraction(1, index << index)


def character(index):
    return (0, 1, 0, -1)[index % 4]


def packet_profile(base, packet, local_factors):
    level = valuation(packet, 2)
    if local_factors:
        divisors = [d for d in range(2, isqrt(level + 1) + 1) if gcd(d, base) == 1]
        modulus = prod(d * d for d in divisors)

        def coefficient(index):
            return prod(Fraction(d * d - 1, d * d) for d in divisors if index % (d * d) == 0)

        return modulus, modulus, coefficient

    modulus = base * (level + 1) + 1
    divisor = 2 * level + 3

    def coefficient(index):
        return Fraction(2 + character(index) + (index % divisor == 0), modulus)

    return modulus, 4 * divisor, coefficient


def check_packets():
    last_packet = 35
    end = (last_packet + 1)**2 - 1
    window, guard = 4, 3
    checked = 0
    for base in (2, 3, 5):
        for local_factors in (False, True):
            coefficients = [Fraction(0)]
            profiles = {}
            for packet in range(1, last_packet + 1):
                start, stop = packet**2, (packet + 1)**2
                modulus, period, coefficient = packet_profile(base, packet, local_factors)
                profiles[packet] = (modulus, period, coefficient)
                values = [coefficient(i) for i in range(start, stop)]
                scaled_numerator = 0
                for value in values:
                    numerator = modulus * value
                    assert numerator.denominator == 1
                    scaled_numerator = scaled_numerator * base + numerator.numerator
                correction = -scaled_numerator % modulus
                values[-1] += Fraction(correction, modulus)
                assert (scaled_numerator + correction) % modulus == 0
                assert all(0 < value <= 3 for value in values)
                coefficients.extend(values)

            # A finite series with a zero tail after its last complete packet.
            z = Fraction(0)
            for index in range(end, 0, -1):
                z = Fraction(z + coefficients[index], base)
            phase = z % 1
            partial = Fraction(0)
            labels = Counter()
            types = Counter()
            for start in range(end):
                if start:
                    partial = base * partial + coefficients[start]
                packet = isqrt(start + 1)
                if start + window + guard < (packet + 1)**2 - 1:
                    modulus, period, coefficient = profiles[packet]
                    scaled_past = (partial % 1) * modulus
                    assert scaled_past.denominator == 1
                    one_period = Fraction(0)
                    for offset in range(1, period + 1):
                        one_period = base * one_period + coefficient(start + offset)
                    representative = Fraction(scaled_past, modulus) + Fraction(one_period, base**period - 1)
                    packet_type = (valuation(packet, 2), valuation(packet, 3))
                    labels[packet_type, start % period, scaled_past] += 1
                    types[packet_type] += 1
                    error = Fraction(6, (base - 1) * base**guard)
                    for shift in range(window):
                        assert distance(base**shift * (phase - representative)) <= error
                    checked += 1
                phase = phase * base % 1
            assert end - sum(labels.values()) <= (window + guard + 1) * last_packet
            for (j, k), count in types.items():
                assert count * 2**j * 3**k <= 4 * end
    for base in (2, 3, 5):
        for level in range(9):
            modulus, period, coefficient = packet_profile(base, 2**level, False)
            total = sum(coefficient(n) * base**(period - n) for n in range(1, period + 1))
            phase = Fraction(total, base**period - 1)
            for past in range(modulus):
                denominator = (phase + Fraction(past, modulus)).denominator
                assert denominator * (base**4 - 1) >= base**(2 * level + 3) - 1
    print(f"[finite] rational packet representative starts: {checked}")


def ray_step(odd, level, state):
    return centered(pow(2, (odd << level) + 1, odd) * state + 1, odd)


def ray_state(odd, level):
    state = 1
    for step in range(level):
        state = ray_step(odd, step, state)
    return state


def check_ray_cycles():
    total = 0
    for odd in range(3, 130, 2):
        radix_order = order(2, odd)
        preperiod = valuation(radix_order, 2)
        period = order(2, radix_order >> preperiod)
        multiplier = pow(2, period, odd)
        periodic_multipliers = [pow(2, (odd << j) + 1, odd) for j in range(preperiod, preperiod + period)]
        phase_lengths = set()
        for phase in range(preperiod, preperiod + period):
            x = ray_state(odd, phase)
            image = ray_state(odd, phase + period)
            delta = (image - x) % odd
            local_lengths = []
            for prime, exponent in factor(odd).items():
                depth = 0 if delta == 0 else max(0, exponent - valuation(delta, prime))
                modulus = prime**depth
                length = modulus if multiplier % prime == 1 else order(multiplier, modulus)
                local_lengths.append(length)
            length = lcm(*local_lengths)
            phase_lengths.add(length)
            expected = []
            geom, power = 0, 1
            for _ in range(length):
                expected.append(centered(x + delta * geom, odd))
                geom, power = (geom + power) % odd, (power * multiplier) % odd
            assert len(set(expected)) == length
            assert centered(x + delta * geom, odd) == x
            actual = x
            for step in range(period * length):
                if step % period == 0:
                    assert actual == expected[step // period]
                    total += 1
                multiplier_at_step = periodic_multipliers[(phase - preperiod + step) % period]
                actual = centered(multiplier_at_step * actual + 1, odd)
            assert actual == x
        assert len(phase_lengths) == 1
        for level in range(4):
            left = ray_state(odd, level)
            right = ray_step(odd, level, left)
            index = odd << level
            coefficient = 1 - right
            numerator = (left << (index + 1)) + coefficient
            assert numerator % odd == 0
            value = left * taylor(index) + coefficient * taylor(2 * index)
            assert value == Fraction(numerator // odd, 1 << (2 * index + level + 1))
            if left:
                assert value * left > 0 and coefficient
                assert value.denominator == 1 << (2 * index + level + 1 - valuation(coefficient, 2))
            else:
                assert coefficient == value == 0
        for divisor in range(3, odd, 2):
            if odd % divisor == 0 and (odd - divisor) % order(2, divisor) == 0:
                assert all((ray_state(odd, j) - ray_state(divisor, j)) % divisor == 0 for j in range(12))
    assert [ray_state(3, j) for j in range(5)] == [1, -1, -1, -1, -1]
    assert [j for j in range(16) if ray_state(5, j) == 0] == [1, 5, 9, 13]
    for a in range(2, 5):
        odd = (1 << (1 << a)) - 1
        height = max(abs(ray_state(odd, j)) for j in range(a, a + (1 << a)))
        assert 4 * (height + 1) >= odd
    print(f"[finite] ray cycle phase states for odd d <= 129: {total}")


def prime_profile(cutoff, prefix, primes):
    profile = {}
    for prime in primes:
        if prime > cutoff:
            break
        power = prime
        while power * prime <= cutoff:
            power *= prime
        profile[prime] = (power, cutoff - cutoff % power, residue(power * prefix, power))
    return profile


def sparse_state(profile, terms):
    assigned = {}
    for power, index, value in profile.values():
        unit = residue(power * terms[index], power)
        assigned.setdefault(index, {})[power] = value * pow(unit, -1, power) % power
    state = {}
    for index, local in assigned.items():
        modulus = index >> valuation(index, 2)
        coefficient = 0
        for power, value in local.items():
            complement = modulus // power
            coefficient += value * complement * pow(complement, -1, power)
        coefficient = centered(coefficient, modulus)
        for prime, exponent in factor(modulus).items():
            power = prime**exponent
            assert coefficient % power == local.get(power, 0)
        if coefficient:
            state[index] = coefficient
    return state


def check_sparse_states():
    limit = 550
    primes = [p for p in range(3, limit + 1, 2) if factor(p) == {p: 1}]
    terms = [Fraction(0)] + [taylor(n) for n in range(1, limit + 13)]
    prefixes = [Fraction(0)]
    for term in terms[1:]:
        prefixes.append(prefixes[-1] + term)
    previous, earlier_profile, balances = {}, {}, Counter()
    releases = 0
    for n in range(1, limit + 1):
        profile = prime_profile(n, prefixes[n], primes)
        state = sparse_state(profile, terms)
        assert len(state) <= len(profile)
        allowed = {n}
        for prime, (power, index, value) in profile.items():
            old_power, old_index, old_value = earlier_profile.get(prime, (1, 0, 0))
            assert value == (power // old_power * old_value + residue(power * terms[n], power)) % power
            if n % prime:
                assert (power, index, value) == (old_power, old_index, old_value)
            elif old_index:
                allowed.add(old_index)
        release = {i: previous.get(i, 0) + (i == n) - state.get(i, 0) for i in previous.keys() | state.keys() | {n}}
        release = {i: value for i, value in release.items() if value}
        assert release.keys() <= allowed
        if release:
            assert max(release) == n
            exponent = max(i + valuation(i, 2) for i in release)
            assert (sum(terms[i] * value for i, value in release.items()) * (1 << exponent)).denominator == 1
            releases += 1
        balances.update(release)
        assert all(balances[i] + state.get(i, 0) == 1 for i in range(1, n + 1))
        previous, earlier_profile = state, profile

        if n <= 200:
            ray = {}
            for i in range(n // 2 + 1, n + 1):
                level = valuation(i, 2)
                odd = i >> level
                if odd > 1:
                    coefficient = ray_state(odd, level)
                    if coefficient:
                        ray[i] = coefficient
            phases = []
            for vector in (ray, state):
                assert all(2 * i > n for i in vector)
                aggregate = sum(terms[i] * value for i, value in vector.items())
                completed = prefixes[n] - aggregate
                assert completed.denominator & (completed.denominator - 1) == 0
                assert abs(aggregate) <= Fraction(1, 1 << (n // 2 + 1))
                tail_bound = Fraction(1, (n + 1) << n)
                delta = prefixes[n + 12] - completed
                assert aggregate < delta < aggregate + tail_bound
                for shift in {0, n // 4, n // 2, n}:
                    assert distance(delta * (1 << shift)) <= (abs(aggregate) + tail_bound) * (1 << shift)
                for prime, (power, _, value) in profile.items():
                    assert residue(power * aggregate, power) == value
                binary_scale = 1 << (n + n.bit_length() - 1)
                phases.append(binary_scale * aggregate % 1)
            assert phases[0] == phases[1]
        if n == 548:
            prime = 137
            assert profile[prime][1] == 4 * prime
            assert profile[prime][2] == residue(Fraction(131, 192), prime)
            coefficient = state[4 * prime]
            assert (3 * coefficient - 131) % prime == 0
            assert 3 * abs(coefficient) >= prime - 131
            assert 8 * 16 + 3 == 131
    print(f"[finite] sparse CRT cutoffs: {limit}, nonzero releases: {releases}")


def subset_target(values, target, modulus):
    """Retrieve a subset of positions using one predecessor per newly reached residue."""
    predecessors = {0: None}
    for position, value in enumerate(values):
        if target in predecessors:
            break
        for previous in tuple(predecessors):
            subtotal = (previous + value) % modulus
            if subtotal not in predecessors:
                predecessors[subtotal] = previous, position
    if target not in predecessors:
        return None
    positions = []
    while target:
        target, position = predecessors[target]
        positions.append(position)
    return positions


def ray_residues(odd, count):
    inverse = pow(2, -1, odd)
    exponential = pow(inverse, odd, odd)
    shift = 1
    for _ in range(count):
        yield exponential * shift % odd
        exponential = exponential * exponential % odd
        shift = shift * inverse % odd


def check_deadlines():
    triples = 0
    for odd in (45, 101, 127, 211, 257, 315):
        for quotient in range(3, odd + 1, 2):
            if odd % quotient:
                continue
            length = order(2, quotient)
            for a, c in combinations(range(1, 9), 2):
                determinant = a * ((1 << c) - 1) - c * ((1 << a) - 1)
                assert 0 < determinant < 9 * (1 << 9)
                for start in range(20):
                    exponents = [((odd << index) + index) % length for index in (start, start + a, start + c)]
                    if len(set(exponents)) == 1:
                        assert determinant % length == 0
                        triples += 1

    groups = 0
    for odd in (45, 101, 211, 315):
        # These small moduli use finite subset-sum checks with the same slab supply rule.
        # The asymptotic order criterion is only needed for the paper's uniform bound.
        length = 6
        slabs = (512 * odd + length**2 - 1) // length**2
        steps = 8
        residues = list(ray_residues(odd, 6 * steps * slabs * length))
        used = set()
        anchor = 0
        for step in range(steps):
            while anchor in used:
                anchor += 1
            used.add(anchor)
            candidates = []
            good = 0
            horizon = 6 * (step + 1) * slabs * length
            for begin in range(0, horizon, length):
                available = [i for i in range(begin, begin + length) if i not in used]
                if 2 * len(available) >= length:
                    candidates.extend(available)
                    good += 1
                    if good == slabs:
                        break
            assert good == slabs and len(candidates) <= slabs * length
            values = [residues[i] for i in candidates]
            choices = subset_target(values, -residues[anchor] % odd, odd)
            assert choices is not None
            group = [anchor] + [candidates[i] for i in choices]
            assert len(set(group)) == len(group) <= slabs * length + 1
            assert max(group) < horizon and sum(residues[i] for i in group) % odd == 0
            used.update(group)
            groups += 1
    for exponent in (32, 128, 512, 2048):
        odd = (1 << exponent) + 1
        length = 2
        while 4 * (length + 1) * (1 << (length + 1)) < odd.bit_length():
            length += 1
        assert (1 << (4 * length * (1 << length))) <= odd
        assert odd < (1 << (4 * (length + 1) * (1 << (length + 1))))
    print(f"[finite] repeated ray triples checked: {triples}, slab groups: {groups}")


def unit_group(used, modulus, value_at, target=0):
    unused = []
    level = 0
    while len(unused) < modulus:
        if level not in used:
            unused.append(level)
        level += 1
    anchor, *candidates = unused
    values = [value_at(i) for i in candidates]
    chosen = subset_target(values, (target - value_at(anchor)) % modulus, modulus)
    assert chosen is not None
    group = [anchor] + [candidates[i] for i in chosen]
    assert not used.intersection(group) and sum(map(value_at, group)) % modulus == target
    used.update(group)
    return group


def check_localization():
    checked = 0
    for degree in (1, 2):
        for core in (1, 2, 3, 7, 11):
            weight = Fraction(2 + character(core), 5)
            outside = prod(p**e for p, e in factor(Fraction(weight, core**degree).denominator).items() if p not in {2, 3, 7})
            principal = Fraction(outside * weight, core**degree)

            def value_at(level):
                index = core * 441**level
                assert (2 + character(index)) == 5 * weight
                return residue(principal, outside) * pow(441, -level * degree, outside) * pow(2, -index, outside) % outside

            used = set()
            for step in range(3):
                group = unit_group(used, outside, value_at)
                assert max(group) <= (step + 1) * outside - 1
                for prime in (3, 7):
                    valuations = [valuation(weight.numerator, prime) - degree * valuation(core * 441**level, prime) for level in group]
                    assert valuations.count(min(valuations)) == 1
                    assert min(valuations) == valuation(weight.numerator, prime) - degree * valuation(core * 441**max(group), prime)
                checked += 1

    for numerator, offset in ((4, 1), (-2, 4), (-1, 5), (-1, 6)):
        two_part = offset & -offset
        core = (offset + 8) // two_part
        while core % 441 == 0:
            core //= 441
        outside = prod(p**e for p, e in factor(core).items() if p not in {2, 3, 7})
        principal = Fraction(numerator * outside, core * two_part)

        def value_at(level):
            index, remainder = divmod(two_part * core * 441**level - offset, 8)
            assert index >= 0 and remainder == 0
            return residue(principal, outside) * pow(441, -level, outside) * pow(16, -index, outside) % outside

        used = set()
        for _ in range(3):
            group = unit_group(used, outside, value_at)
            for prime in (3, 7):
                depths = [valuation(core * 441**level, prime) for level in group]
                assert depths.count(max(depths)) == 1
            checked += 1

    # Direct rational instance at a small protected multiplier.
    values = [Fraction(1, 5 * 9**level * (1 << (9**level))) for level in range(5)]
    chosen = subset_target([residue(5 * value, 5) for value in values[1:]], -residue(5 * values[0], 5) % 5, 5)
    assert chosen is not None
    largest = max([0] + [i + 1 for i in chosen])
    total = values[0] + sum(values[i + 1] for i in chosen)
    assert set(factor(total.denominator)) <= {2, 3}
    assert valuation(total.denominator, 3) == 2 * largest

    # Preserve a unit at a fixed protected depth 7^2 while cancelling 5.
    modulus = 5 * 7**2

    def joint_value(level):
        return 3 * pow(9, -level, modulus) * pow(2, -49 * 9**level, modulus) % modulus

    for target in (5, 10, 15):
        group = unit_group(set(), modulus, joint_value, target)
        total_residue = sum(map(joint_value, group)) % modulus
        assert total_residue % 5 == 0 and total_residue % 7 != 0
    print(f"[finite] protected-prime groups: {checked + 4}")


def main():
    audit_source()
    print("[exact] AST zero-float audit passed")
    check_packets()
    check_ray_cycles()
    check_sparse_states()
    check_deadlines()
    check_localization()
    print("All Phase 39 finite certificates passed.")


if __name__ == "__main__":
    main()
