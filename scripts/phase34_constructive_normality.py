"""Exact finite controls for the Phase 34 constructive normality note."""

from collections import Counter
from fractions import Fraction
from itertools import islice, product
from math import gcd, lcm


def moment_controls():
    cases = 0
    for base in range(2, 8):
        for length in range(1, 9):
            for order in range(1, 5):
                sums = Counter({0: 1})
                for _ in range(order):
                    next_sums = Counter()
                    for value, multiplicity in sums.items():
                        for index in range(length):
                            next_sums[value + base**index] += multiplicity
                    sums = next_sums
                assert sum(sums.values()) == length**order
                zero_terms = sum(multiplicity**2 for multiplicity in sums.values())
                assert zero_terms <= (16 * order * length) ** order
                late_stride = base ** (length + order)
                residues = Counter({late_stride * value: count for value, count in sums.items()})
                assert len(residues) == len(sums)
                assert all(value % late_stride == 0 for value in residues)
                assert sum(count**2 for count in residues.values()) == zero_terms
                if (base, length, order) == (2, 3, 3):
                    assert sums[6] == 4  # 1 + 1 + 4 and 2 + 2 + 2.
                cases += 1

    assert 8**4 < 2 * 7**4
    assert 7**4 <= 2 * 6**4
    for j in range(1, 257):
        assert j**4 <= 16**2 * 2**j
        p = 1 + (j).bit_length()
        assert 2 <= p <= j + 1
        assert (j + 1) ** 2 <= 2 ** (2 * p)
        for guess in range(1, 17):
            start = guess * ((guess + 2 * p + 1) * j + guess)
            assert start <= 7 * guess**2 * j**2
            assert start // guess - (guess + 2 * p + 1) * j >= guess.bit_length() - 1

    # Sum the elementary telescoping upper bounds for the candidate tails.
    for precision in range(9):
        first = 2**precision
        tail = sum((Fraction(1, j * (j + 1)) for j in range(first + 1, first + 65)), Fraction())
        assert tail + Fraction(1, first + 65) == Fraction(1, first + 1)
        assert Fraction(1, first + 1) <= Fraction(1, 2**precision)
    print(f"moments: {cases} exact convolution cases, 4096 start bounds, 9 tail checks")


def multiply(left, right):
    a, b, c, d = left
    x, y, z, w = right
    return a * x + b * z, a * y + b * w, c * x + d * z, c * y + d * w


def action(matrix, value):
    a, b, c, d = matrix
    return (a * value + b) / (c * value + d)


def separated_pairs():
    one, two = (1, 1, 1, 2), (1, 2, 2, 5)
    low, high = Fraction(1, 3), Fraction(3, 4)
    start = (1, 0, 0, 1)
    for length in range(1, 13):
        start = multiply(start, one)
        branches = (multiply(multiply(start, center), start) for center in (one, two))
        left, right = branches
        assert action(right, high) < action(left, low)
        for a, b, c, d in (left, right):
            assert a * d - b * c == 1 and b == c
            assert Fraction(1, (c * low + d) ** 2) <= Fraction(1, 4 ** (2 * length + 1))
        ab = multiply(left, right)
        ba = multiply(right, left)
        assert ab[1] - ba[1] != 0
        assert ab[1] - ba[1] == -(ab[2] - ba[2])
    lower_sqrt5, lower_sqrt2 = Fraction(2236, 1000), Fraction(1414, 1000)
    assert lower_sqrt5**2 < 5 and lower_sqrt2**2 < 2
    assert 1 / (3 + Fraction(1, 4**3)) > 2 / (1 + lower_sqrt5 + 2 * lower_sqrt2)
    print("subshift: 12 matrix pairs, exact separation, determinant, contraction and commutator")


def primes():
    candidate = 2
    known = []
    while True:
        if all(candidate % prime for prime in known if prime * prime <= candidate):
            known.append(candidate)
            yield candidate
        candidate += 1


def prime_factors(value):
    for prime in primes():
        if prime * prime > value:
            break
        if value % prime == 0:
            yield prime
            while value % prime == 0:
                value //= prime
    if value > 1:
        yield value


def order_at_prime(base, prime):
    order = prime - 1
    for factor in prime_factors(order):
        while order % factor == 0 and pow(base, order // factor, prime) == 1:
            order //= factor
    return order


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def multiplier(j):
    return max(2, ((j + 1).bit_length() - 1) // 4)


def varying_budgets():
    limits = Fraction()
    levels = [0]
    orders = set()
    for j in range(1, 65537):
        m = multiplier(j)
        orders.add(m)
        limits += Fraction(1, m)
        level = -(-limits.numerator // limits.denominator)
        levels.append(level)
        assert level * m >= j
        assert (level - levels[j // 2] + 1) * m >= j - j // 2
        assert (128**2) * (j + 1) >= 2 ** (4 * m + 6)
    assert len(orders) == 3
    print(f"budgets: {j} levels across {len(orders)} distinct differencing orders")


def schedule_controls(base, pole, restricted):
    tau = order_at_prime(base, pole)
    initial_depth = valuation(base**tau - 1, pole)
    limits = Fraction()
    aux_modulus, numerator, position, old_budget = 1, 0, 0, 0
    order_factors = {pole, *prime_factors(tau)}
    introduced = 0
    for auxiliary in primes():
        if base * pole % auxiliary == 0 or (restricted and auxiliary % 3 != 2):
            continue
        introduced += 1
        j = introduced
        aux_order = order_at_prime(base, auxiliary)
        order_factors.update(prime_factors(aux_order))
        old_tau = tau
        tau = lcm(tau, aux_order)
        assert tau % old_tau == 0 and tau // old_tau < auxiliary
        depth = initial_depth + valuation(tau, pole)
        if restricted:
            assert depth == 1

        limits += Fraction(1, multiplier(j))
        level = -(-limits.numerator // limits.denominator)
        assert level * multiplier(j) >= j
        budget = tau * pole**level
        assert old_budget <= budget
        offset = budget if j > 1 else 0
        position += offset
        assert position <= (j - 1) * budget

        previous_modulus = aux_modulus
        aux_modulus *= auxiliary
        denominator = pole**j * aux_modulus
        numerator = (
            pow(base, offset, denominator) * pole * auxiliary * numerator + previous_modulus
        ) % denominator
        assert gcd(numerator, denominator) == 1
        period = tau * pole ** max(0, j - depth)
        assert pow(base, period, denominator) == 1
        for factor in order_factors:
            if period % factor == 0:
                assert pow(base, period // factor, denominator) != 1
        if j >= 24:
            assert position < period
        old_budget = budget
        if j == 48:
            return introduced
    raise AssertionError("prime enumeration ended")


def twisted_polynomial_controls():
    base, pole = 2, 3
    auxiliaries = list(islice((q for q in primes() if q not in (base, pole)), 13))
    cases = 0
    for degree in (2, 3):
        tau = order_at_prime(base, pole)
        positions, numerators = [], []
        for j, auxiliary in enumerate(auxiliaries, 1):
            aux_order = order_at_prime(base, auxiliary) * auxiliary ** (degree - 1)
            while aux_order % auxiliary == 0 and pow(
                base, aux_order // auxiliary, auxiliary**degree
            ) == 1:
                aux_order //= auxiliary
            tau = lcm(tau, aux_order)
            geometric = -(-(3**j) // 2**j)
            position = max(positions[-1] + 1 if positions else 1, geometric * tau)
            positions.append(position)
            modulus = pole**j
            twist = auxiliary * pow(base, position, modulus) % modulus
            numerator = twist + modulus * ((1 - twist) * pow(modulus, -1, auxiliary) % auxiliary)
            assert gcd(numerator, auxiliary * pole) == 1
            numerators.append(numerator)

        for j in range(2, len(positions)):
            precision = j // 2
            modulus = pole**precision
            units = [
                numerator * pow(auxiliary, -1, modulus) * pow(base, -position, modulus) % modulus
                for numerator, auxiliary, position in zip(numerators, auxiliaries, positions)
            ]
            start, stop = positions[j - 1], positions[j]
            for shift in (start, (start + stop) // 2, stop - 1):
                expected, actual = 0, 0
                for indices in product(range(j), repeat=degree):
                    if sum(positions[index] for index in indices) > shift:
                        continue
                    loss = sum(j - 1 - index for index in indices)
                    if loss < precision:
                        contribution = pole**loss
                        expected += contribution
                        for index in indices:
                            contribution = contribution * units[index] % modulus
                        actual += contribution
                assert actual % modulus == expected % modulus
                cases += 1
    print(f"polynomials: {cases} exact normalized CRT prefix congruences")


def main():
    moment_controls()
    separated_pairs()
    varying_budgets()
    cases = sum(schedule_controls(base, pole, restricted) for base, pole, restricted in (
        (2, 3, False), (3, 5, False), (10, 3, False), (2, 3, True),
    ))
    print(f"schedules: {cases} exact prefix denominators and minimal periods")
    twisted_polynomial_controls()


if __name__ == "__main__":
    main()
