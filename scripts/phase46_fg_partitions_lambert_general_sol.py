"""Replay finite arithmetic in the Phase 46 F/G paper."""

from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt, lcm, prod


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def valuation(value, prime):
    require(value > 0, "valuation requires a positive integer")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def check_banks():
    require(16 * 17**16 < 2**8 * 15**16, "shift-code count")
    require(2**36 * 9 * 16 < 2**50, "energy margin")
    for s in range(9, 101):
        b = 2**(s - 1)
        require(58 + 10 * s <= b - 2, "ordinary primes exceed bank")
        require(57 + 9 * s <= 16 * s, "bank bit length")
        require(2**43 * b**5 > 24 * 2 * b, "color union bound")
    require(2 * 3 * 4 * 2**50 <= 2**55, "deadline constant")

    # Replay the sharp collision threshold at a small stage exponent.
    stage_exponent, bank_prime = 8, 257
    for r in (255, 256):
        earlier = {bank_prime * j for j in range(1, r + 1)}
        later = {index << stage_exponent for index in earlier}
        require(earlier & later == ({bank_prime << stage_exponent} if r == 256 else set()),
                "one-color stage collision threshold")
        colors = 2 + r.bit_length()
        require(earlier.isdisjoint(index << (colors * stage_exponent) for index in earlier),
                "same-color stage separation")


def check_binary_chains():
    for initial_ratios in product((2, 3, 4), repeat=5):
        period = 2
        prefix = 1
        ones = Fraction(1, 2)
        partial = Fraction(1, 3)
        for level, ratio in enumerate((*initial_ratios, 2, 2), 1):
            trailing = valuation(prefix + 1, 2)
            require(trailing <= level and prefix % 4 == level % 4, "run bound")
            if level == 3:
                require(trailing == 3, "third increment loss")
            if level % 2 == 0:
                require(trailing == 0, "even-level increment gain")
            if level % 4 == 1:
                require(trailing == 1, "zero increment at levels 1 mod 4")
            if level == 7:
                require(2 <= trailing <= 7, "first loss covered by the later loss budget")
            radix = 2**period
            prefix = prefix * ((radix**ratio - 1) // (radix - 1)) + 1
            period *= ratio
            partial += Fraction(1, 2**period - 1)
            ones += Fraction(1 - trailing, period)
            require(prefix == scale_floor(partial, 2**period), "period numerator")
            require(ones == Fraction(prefix.bit_count(), period), "one-count recursion")
    ratio = Fraction(1, 16)
    loss = Fraction(1, 8) * (6 / (1 - ratio) + 4 * ratio / (1 - ratio)**2)
    require(loss == Fraction(188, 225), "negative increment budget")


def scale_floor(value, scale):
    return (value.numerator * scale) // value.denominator


def check_phase_orders():
    for prime, exponent, multiplier in ((3, 2, 1), (5, 2, 3), (3, 3, 1)):
        step = prime**exponent
        degree = step * multiplier
        width = (degree + 1) // (multiplier + 1)
        require(width * (multiplier + 1) == degree + 1 and width <= step,
                "rectangle dimensions")
        require(all(comb(multiplier, j) % prime for j in range(multiplier + 1)),
                "nonzero Lucas coefficients")
        support = [i * step + j for i in range(multiplier + 1) for j in range(width)]
        denominators = [prod(t - u for u in support if t != u) for t in support]
        common = lcm(*(abs(denominator) for denominator in denominators))
        relation = [common // denominator for denominator in denominators]
        require(gcd(*relation) == 1, "primitive interpolation vector")
        require(any(h % prime == 0 for h in relation), "first rectangle is invisible")
        require(all(sum(h * t**k for h, t in zip(relation, support)) == 0
                    for k in range(degree)), "lower moments vanish")
        require(sum(h * t**degree for h, t in zip(relation, support)) == common,
                "top moment")
    witness = (0, 1, 2, 5, 9, 10, 11, 14, 18, 19)
    levels = {valuation(abs(prod(t - u for u in witness if t != u)), 3) for t in witness}
    require(len(levels) == 1, "ternary width-20 witness")


def finite_carry_block(radix, digits, terminal):
    carry = terminal
    output = []
    for coefficient in reversed(digits):
        carry, digit = divmod(coefficient + carry, radix)
        output.append(digit)
    return carry, tuple(reversed(output))


def check_carries():
    for radix in (2, 3):
        for raw in product(range(-2, 4), repeat=4):
            packed = sum(a * radix**(3 - i) for i, a in enumerate(raw))
            for lower in range(-2, 3):
                upper = lower + 3
                left, right = (packed + lower) // radix**4, (packed + upper) // radix**4
                for terminal in range(lower, upper + 1):
                    carry, word = finite_carry_block(radix, raw, terminal)
                    require(left <= carry <= right, "ordered carry enclosure")
                    require(sum(d * radix**(3 - i) for i, d in enumerate(word))
                            == (packed + terminal) % radix**4, "packed output")
    require(Fraction(318680305, 10**9 * 587) > Fraction(5428, 10**7),
            "critical individual-frequency input")


def theta_period(order):
    return order // 2 if order % 2 == 0 else 2 * order


def theta_table(modulus, order):
    size = theta_period(order)
    if modulus == 1:
        return (1, 0, 0, 0, 0, 0, 0, 1)
    inverse = pow(2, -1, modulus)
    counts = [0] * 8
    head = -1 % modulus
    for n in range(size):
        head = (head + 2 * (-1)**n * pow(inverse, n * n, modulus)) % modulus
        residue = head
        for _ in range(order):
            digit = 8 * residue // modulus if residue else 7 * (n % 2 == 0)
            counts[digit] += 1
            residue = (2 * residue) % modulus
    require(head == -1 % modulus, "closed stable theta rows")
    require(counts == counts[::-1], "theta complement symmetry")
    return tuple(counts)


def exceptional_theta_table(modulus, period, order):
    counts = [0] * 8
    head = 1
    for row in range(period):
        if row:
            head = (head << (2 * row - 1)) + 2 * (-1)**row
        for shift in range(order):
            site = Fraction((head << shift) % modulus, modulus)
            digit = scale_floor(site, 8) if site else 7 * (row % 2 == 0)
            counts[digit] += 1
    return tuple(counts)


def divisor_candidates(primes, exponents):
    for powers in product(*(range(limit + 1) for limit in exponents)):
        yield prod(prime**power for prime, power in zip(primes, powers))


def order_of_two(modulus, multiple):
    return next(order for order in range(1, multiple + 1)
                if multiple % order == 0 and pow(2, order, modulus) == 1 % modulus)


def check_theta():
    odd_factors = (7, 31, 73, 151, 631, 23311)
    require(2**45 - 1 == prod(odd_factors), "odd divisor factorization at 45")
    require(2**21 - 1 == 7**2 * 127 * 337, "odd divisor factorization at 21")
    for prime in (*odd_factors, 127, 337):
        require(all(prime % divisor for divisor in range(2, isqrt(prime) + 1)),
                "odd factor primality")
    checks = []
    for odd_order, primes, exponents in (
        (45, (3, 5, *odd_factors), (3, 2, 1, 1, 1, 1, 1, 1)),
        (21, (3, 7, 127, 337), (2, 2, 1, 1)),
    ):
        pair_uniform = []
        tested = 0
        cores = set()
        for modulus in divisor_candidates(primes, exponents):
            if pow(2, 4 * odd_order, modulus) != 1 % modulus:
                continue
            while modulus > 1:
                order = order_of_two(modulus, 4 * odd_order)
                inverse = pow(2, -1, modulus)
                drift = sum(2 * (-1)**n * pow(inverse, n * n, modulus)
                            for n in range(theta_period(order)))
                core = gcd(drift, modulus)
                if core == modulus:
                    break
                modulus = core
            cores.add(modulus)
        for modulus in sorted(cores):
            order = order_of_two(modulus, 4 * odd_order)
            if order % 4:
                continue
            tested += 1
            counts = theta_table(modulus, order)
            pair_count = counts[2] + counts[3]
            if 4 * pair_count == sum(counts):
                pair_uniform.append((modulus, counts))
        checks.append((tested, pair_uniform))
    return checks


def bernoulli_policy(maximize):
    probabilities = tuple(Fraction(weight, 16) for weight in (0, 8, 1, 1, 4, 0, 2, 0))
    slopes = tuple(Fraction(value, 4) for value in (1, 2, 4, 8, 16))
    choices = []
    for slope in slopes:
        branches = []
        cumulative = Fraction(0)
        for digit, probability in enumerate(probabilities):
            offset = cumulative - slope * Fraction(digit, 8)
            cumulative += probability
            if probability:
                successor = slope / (8 * probability)
                if successor <= Fraction(1, 8):
                    endpoint = Fraction(6 if maximize else 1, 7)
                    branches.append((offset + probability * (int(maximize) - successor * endpoint),
                                     Fraction(0), None, digit, endpoint))
                elif successor >= 8:
                    endpoint = Fraction(int(not maximize))
                    branches.append((offset + probability * (1 - successor) * endpoint,
                                     Fraction(0), None, digit, endpoint))
                else:
                    branches.append((offset, probability, slopes.index(successor), digit, None))
            else:
                endpoint = Fraction(int(not maximize))
                branches.append((offset - slope * endpoint / 8, Fraction(0), None, digit, endpoint))
        choices.append(branches)

    def follow(policy, start, endpoint=False):
        current, offset, factor = start, Fraction(0), Fraction(1)
        visited = {}
        while current not in visited:
            visited[current] = (offset, factor)
            value, discount, successor, digit, end = policy[current]
            offset += factor * (Fraction(digit, 8) if endpoint else value)
            if successor is None:
                return offset + (factor * end / 8 if endpoint else 0)
            factor *= Fraction(1, 8) if endpoint else discount
            current = successor
        initial, weight = visited[current]
        return initial + (offset - initial) / (1 - factor / weight)

    policy = [branches[0] for branches in choices]
    while True:
        values = tuple(follow(policy, i) for i in range(len(slopes)))

        def value(branch):
            offset, discount, successor, _, _ = branch
            return offset if successor is None else offset + discount * values[successor]

        improvement = max if maximize else min
        new = [improvement(branches, key=value) for branches in choices]
        if all(value(branch) == old for branch, old in zip(new, values)):
            break
        policy = [before if value(before) == value(after) else after
                  for before, after in zip(policy, new)]
    endpoint = follow(policy, 2, endpoint=True)
    require(values[2] == bernoulli_cdf(endpoint, probabilities) - endpoint,
            "policy realizes the stated endpoint")
    return values[2], endpoint


def bernoulli_cdf(endpoint, probabilities):
    value, mass = Fraction(0), Fraction(1)
    visited = {}
    while endpoint not in visited:
        if endpoint == 1:
            return value + mass
        if endpoint == 0:
            return value
        visited[endpoint] = (value, mass)
        digit = scale_floor(endpoint, 8)
        value += mass * sum(probabilities[:digit])
        mass *= probabilities[digit]
        if not mass:
            return value
        endpoint = 8 * endpoint - digit
    initial, weight = visited[endpoint]
    return initial + (value - initial) / (1 - mass / weight)


def check_octal():
    prices = (1, 2, 4), (6, 5, 3)
    for p in (11, 13, 17, 19, 23):
        odd_part = 9 * 5 * 7 * p
        divisors = sum(2 - int(d * d == odd_part) for d in range(1, isqrt(odd_part) + 1)
                       if odd_part % d == 0)
        require(-divisors == (-4 + 1) * 2**3, "actual signed source replacement")
    require(prices[1][0] + prices[1][1] - prices[1][2] - prices[0][0] == 7,
            "single-source octal saving")
    require(all((a - 1)**2 <= Fraction(9, 16) * 2**a for a in range(2, 12)),
            "divisor bound initial segment")
    require(Fraction(12, 11)**2 < 2, "divisor bound decreasing tail")
    minimum_valuation = 2 + 2 * (3 * 4)
    odd_primes = [n for n in range(3, 102, 2)
                  if all(n % d for d in range(3, isqrt(n) + 1, 2))]
    require(len(odd_primes) == minimum_valuation - 1, "odd-prime count at the valuation cutoff")
    minimum_source = 4 * prod(odd_primes)
    require(minimum_source == 465724728716994721800126633761014726140
            and 9 * minimum_source > 2**54, "squarefree prime-product lower bound")


def main():
    check_banks()
    check_binary_chains()
    check_phase_orders()
    check_carries()
    check_octal()
    theta = check_theta()
    maximum, minimum = bernoulli_policy(True), bernoulli_policy(False)
    core = 3**3 * 5 * 7 * 151 * 631
    expected = (2048, 2002, 2048, 2002, 2002, 2048, 2002, 2048)
    require(theta == [(239, [(core, expected)]), (0, [])], f"theta classification: {theta}")
    require(order_of_two(core, 180) == 180, "exceptional theta order")
    require(exceptional_theta_table(core, 90, 180) == expected,
            "exceptional theta replay from independently scaled integer heads")
    require(all(a + b == 4050 for a, b in zip(expected[::2], expected[1::2]))
            and expected[1] != 2025, "exceptional theta exact order two")
    require(maximum == (Fraction(15, 56), Fraction(13, 56)), "radix-eight maximum")
    require(minimum == (Fraction(-1, 7), Fraction(1, 7)), "radix-eight minimum")
    print(f"Stable theta tables (tested, pair-uniform): {theta}")
    print(f"Markov max and min (deviation, endpoint): {maximum}, {minimum}")
    print(f"Markov discrepancy: {maximum[0] - minimum[0]}")
    print("Phase 46 F/G finite checks passed")


if __name__ == "__main__":
    main()
