"""Exact finite replay for the Phase 48 W1-B2 Lambert constructions."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod


HALF = Fraction(1, 2)
LIMIT = Fraction(5, 8)
BITS = 128
MODULUS = 1 << BITS
FULL_WORD_LIMIT = 4096
BLOCKS = 384
STATS = Counter()
NEW_FREQUENCIES = set()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def valuation(value):
    require(value > 0, "valuation needs a nonzero positive representative")
    return (value & -value).bit_length() - 1


def factor(value):
    for divisor in range(2, isqrt(value) + 1):
        if value % divisor == 0:
            return divisor, value // divisor
    return None


def block_value(block, c, successor):
    b, left, right, j = block
    return ((left * right + 1) * j - c + successor) / prod(block)


class Chain:
    def __init__(self):
        self.a = 2
        self.k = 1
        self.word = 1
        self.full_word = 1
        self.partial = HALF
        self.omega = 0
        self.valuations = []

    def c(self, ahead=0):
        require(self.k % 4 == 0, "causal query requires a block boundary")
        precision = 1 << min(self.a, BITS)
        return valuation((self.word + 4 * (1 + ahead)) % precision) - 1

    def advance(self, multiplier):
        require(multiplier >= 2, "invalid chain multiplier")
        t = valuation((self.word + 1) % MODULUS)
        self.valuations.append(t)
        require(t <= self.k, "trailing-run bound")
        require(t == valuation((self.k + 1 + self.omega) % MODULUS), "partial ruler law")
        new_a = self.a * multiplier
        self.partial += Fraction(1 - t, new_a)
        shifts = min(multiplier, (BITS - 1) // self.a + 1)
        powers = sum(1 << (i * self.a) for i in range(shifts))
        old_word = self.word
        self.word = (old_word * powers + 1) % MODULUS
        self.omega = (self.omega + old_word * (powers - 1)) % MODULUS
        if self.full_word is not None:
            require(t == valuation(self.full_word + 1), "full integer trailing-run check")
            STATS["full-word valuations"] += 1
            if new_a <= FULL_WORD_LIMIT:
                geometric_sum = ((1 << new_a) - 1) // ((1 << self.a) - 1)
                self.full_word = self.full_word * geometric_sum + 1
                require(self.full_word % MODULUS == self.word, "full word disagrees with modular recursion")
                require(Fraction(self.full_word.bit_count(), new_a) == self.partial, "full prefix density")
            else:
                self.full_word = None
        self.a = new_a
        self.k += 1
        return t

    def advance_block(self, block, c):
        actual = tuple(self.advance(multiplier) for multiplier in block)
        require(actual == (0, 1, 0, c + 1), "causal input disagrees with four direct word valuations")
        STATS["blocks"] += 1

    def check_final_ruler(self):
        require(self.a >= BITS and self.omega % 16 == 4, "insufficient precision for final ruler")
        for k, t in enumerate(self.valuations, 1):
            require(t == valuation((k + 1 + self.omega) % MODULUS), "final ruler law")
        STATS["ruler comparisons"] += len(self.valuations)


def edge_parameters(numerator, denominator, h_value):
    difference = denominator - h_value
    require(numerator != 0 and difference != 0, "degenerate edge is outside the search domain")
    for p in range(4, abs(difference) + 1):
        if difference % p == 0:
            b, remainder = divmod(denominator + difference // p, numerator)
            factors = factor(p)
            if remainder == 0 and b >= 2 and factors is not None:
                yield b, *factors


def universal(residual):
    if 0 < residual < LIMIT and residual.denominator > 1:
        return next(edge_parameters(residual.numerator, residual.denominator, 1), None)
    return None


def universal_block(parameters, successor, denominator, c):
    scaled = denominator * successor
    require(parameters is not None and scaled.denominator == 1, "invalid universal successor")
    return (*parameters, denominator * c - scaled.numerator)


def check_periodic_edges(chain, initial, choose, period):
    if period is None:
        return
    e = valuation(period)
    require(chain.a >= e + 2, "stem did not fix the ruler phase")
    theta = 1 + chain.omega // 4
    current = initial
    for r in range(1, period + 1):
        phase = (r + theta) % (1 << e)
        c = 1 + valuation(phase) if phase else e + 1
        block, successor = choose(r, c)
        b_den = current.denominator
        require(successor.denominator == b_den, "periodic edge changed denominator")
        if phase:
            scaled = b_den * c - successor.numerator
            candidates = (h_value for h_value in range(1, scaled // 2 + 1)
                          if scaled % h_value == 0 and h_value != b_den)
        else:
            candidates = (1,)
            large_c = e + 121
            large_block, large_next = choose(r, large_c)
            require(large_next == successor and block_value(large_block, large_c, successor) == current,
                    "unbounded phase failed independent large input")
        require(any(next(edge_parameters(current.numerator, b_den, h_value), None) is not None
                    for h_value in candidates), "periodic phase fails the divisor criterion")
        require(block_value(block, c, successor) == current, "periodic edge mismatch")
        current = successor
        STATS["periodic phase tests"] += 1
    require(current == initial, "periodic list did not close")


def first_residuals(frequency):
    g = frequency - HALF
    for a3 in range(8, (1 / g).__ceil__(), 2):
        if factor(a3 // 2) is not None:
            gap = 1 - a3 * g
            for m3 in range(2, (2 / gap).__ceil__()):
                residual = 2 - m3 * gap
                if 0 < residual < LIMIT:
                    yield a3, m3, residual


def baseline(frequency):
    for a3, m3, residual in first_residuals(frequency):
        factors = factor(residual.denominator - 1)
        if residual.numerator == 1 and factors is not None:
            return (*factor(a3 // 2), m3), residual, factors
    return None


def periodic_provider(residuals):
    period = len(residuals)
    denominator = residuals[0].denominator

    def choose(r, c):
        u = residuals[(r - 1) % period]
        v = residuals[r % period]
        return universal_block(universal(u), v, denominator, c), v

    return choose


def fixed_provider(residual, parameters=None):
    if parameters is None:
        parameters = universal(residual)

    def choose(r, c):
        return universal_block(parameters, residual, residual.denominator, c), residual

    return choose


def alternate_provider(p, high, schedule):
    denominator = high.denominator
    low = Fraction(1, denominator)
    factors = factor(p)
    require(factors is not None, "noncomposite cycle parameter")
    low_parameters = universal(low)

    def choose(r, c):
        successor = high if schedule(r + 1) else low
        if schedule(r):
            require(c == 1 and successor == low, "odd cycle phase")
            return (2, *factors, 2), low
        return universal_block(low_parameters, successor, denominator, c), successor

    return choose


def run_case(name, prefix, initial, choose, expected, missed, period=None, lookahead=False):
    if missed:
        require(baseline(expected) is None, f"{name}: frequency occurs in D2.3")
        STATS["strict novelty witnesses"] += 1
        NEW_FREQUENCIES.add(expected)
    chain = Chain()
    for multiplier in prefix:
        chain.advance(multiplier)
    check_periodic_edges(chain, initial, choose, period)
    residual = initial
    inputs = set()
    predicted = None
    require(chain.partial + residual / chain.a == expected, f"{name}: wrong initial frequency")
    for r in range(1, BLOCKS + 1):
        c = chain.c()
        inputs.add(c)
        require((r % 2 != 0) == (c == 1) and (r % 4 != 0 or c == 2), f"{name}: wrong causal class")
        if lookahead:
            if r % 2:
                predicted = chain.c(ahead=1)
            else:
                require(predicted == c, f"{name}: two-block lookahead was not causal")
                STATS["lookahead comparisons"] += 1
            block, successor = choose(r, c, predicted, residual)
        else:
            block, successor = choose(r, c)
        require(0 < successor < LIMIT, f"{name}: residual out of bounds")
        require(block_value(block, c, successor) == residual, f"{name}: block identity fails at {r}")
        divisor = gcd(residual.denominator, prod(block))
        require(successor.denominator == residual.denominator // divisor, f"{name}: denominator law fails")
        STATS["denominator drops"] += divisor > 1
        chain.advance_block(block, c)
        require(expected - chain.partial == successor / chain.a, f"{name}: wrong exact remainder at {r}")
        require(0 < expected - chain.partial < LIMIT / chain.a, f"{name}: telescoping bound")
        residual = successor
    require(len(inputs) >= 8 and max(inputs) >= 8, f"{name}: insufficient variation in causal input")
    chain.check_final_ruler()
    STATS["constructed chains"] += 1
    STATS["maximum constructed c"] = max(STATS["maximum constructed c"], max(inputs))
    final_bits = chain.a.bit_length()
    STATS["minimum final a bit length"] = min(STATS.get("minimum final a bit length", final_bits), final_bits)


def replay_families():
    prefix = (2, 2, 5)
    for b_den in (7, 9, 17, 33, 101):
        high = Fraction(b_den + 1, 2 * b_den)
        low = Fraction(1, b_den)
        expected = Fraction(47, 80) + Fraction(1, 80 * b_den)
        params = (2, *factor(b_den - 1))
        if b_den == 17:
            params = (2, 4, 4)
        run_case(f"odd fixed {b_den}", prefix, high, fixed_provider(high, params), expected, True, period=1)
        for period in (3, 4, 7):
            choose = periodic_provider((high,) + (low,) * (period - 1))
            run_case(f"universal period {period} at {b_den}", prefix, high, choose, expected, True, period=period)

        def aperiodic(r, c):
            current = high if r.bit_count() == 1 else low
            successor = high if (r + 1).bit_count() == 1 else low
            return universal_block(universal(current), successor, b_den, c), successor

        run_case(f"aperiodic universal states {b_den}", prefix, high, aperiodic, expected, True)

        def causal_selector(r, c, upcoming, current):
            successor = low if r % 2 and upcoming == 2 else high
            return universal_block(universal(current), successor, b_den, c), successor

        run_case(f"causal selector {b_den}", prefix, high, causal_selector, expected, True, lookahead=True)

    for n in (1, 2, 3, 6):
        b_den = 7 * (6 * n + 1) ** 2 + 1
        u = Fraction((b_den + 7) // 3, b_den)
        choose = fixed_provider(u, (3, 6 * n + 1, 6 * n + 1))
        run_case(f"even fixed {b_den}", prefix, u, choose, Fraction(7, 12) + Fraction(7, 120 * b_den), True, period=1)

    for p, z in ((4, 3), (4, 5), (4, 9), (6, 3), (9, 5)):
        b_den = 2 * p * z - 1
        high = Fraction(b_den + z, 2 * b_den)
        require(high.denominator == b_den and universal(high) is None, "cycle starting state must fail the fixed test")
        expected = Fraction(47, 80) + Fraction(z, 80 * b_den)
        for period in (2, 4, 6):
            choose = alternate_provider(p, high, lambda r: (r - 1) % period == 0)
            run_case(f"alternate period {period} for {p},{z}", prefix, high, choose, expected, True, period=period)
        choose = alternate_provider(p, high, lambda r: r % 2 == 1 and ((r + 1) // 2).bit_count() == 1)
        run_case(f"aperiodic alternate {p},{z}", prefix, high, choose, expected, True)

    for b_den in (9, 13, 17, 33, 105):
        initial = Fraction(9 * b_den + 1, 16 * b_den)
        require(initial.denominator == 8 * b_den, "wrong stem denominator")
        low = Fraction(1, b_den)
        fixed = fixed_provider(low, (b_den + 1, 2, (b_den - 1) // 2))

        def one_block_stem(r, c):
            if r == 1:
                return (2, 2, 2, 2), low
            return fixed(r, c)

        run_case(f"denominator drop {b_den}", prefix, initial, one_block_stem, Fraction(377, 640) + Fraction(1, 640 * b_den), True)

    require(Fraction(47, 80) + Fraction(1, 80 * 17) == Fraction(10, 17), "10/17 evaluation")
    for residual, params, frequency in ((Fraction(2, 7), (4, 2, 3), Fraction(163, 280)),
                                        (Fraction(3, 11), (4, 2, 5), Fraction(32, 55))):
        require(universal(residual) is not None, "nonunit residual should pass the criterion")
        run_case(f"nonunit residual {residual}", prefix, residual, fixed_provider(residual, params), frequency, False, period=1)


def replay_controls():
    witnessed = {Fraction(3, 5), Fraction(4, 7), Fraction(6, 11), Fraction(7, 13), Fraction(8, 13),
                 Fraction(9, 17), Fraction(11, 18), Fraction(10, 19), Fraction(11, 19), Fraction(11, 20)}
    for frequency in sorted(witnessed):
        hit = baseline(frequency)
        require(hit is not None, f"expected a D2.3 witness for {frequency}")
        prefix, residual, factors = hit
        params = (residual.denominator + 1, *factors)
        run_case(f"D2.3 control {frequency}", prefix, residual, fixed_provider(residual, params), frequency, False, period=1)
    excluded = {Fraction(7, 12), Fraction(9, 16), Fraction(13, 24)}
    for q in (7, 8, 11, 12, 13, 14, 16, 17, 18, 19, 20, 24):
        for a in range(q // 2 + 1, (5 * q + 7) // 8):
            if gcd(a, q) == 1:
                frequency = Fraction(a, q)
                require(frequency in witnessed | excluded | {Fraction(10, 17)}, f"unhandled target {frequency}")
                STATS["small targets"] += 1
    for frequency in (Fraction(7, 12), Fraction(9, 16)):
        allowed = ((0, Fraction(1, 4)), (Fraction(1, 4), Fraction(5, 16)),
                   (Fraction(1, 3), Fraction(5, 12)), (HALF, LIMIT))
        require(all(not any(lo < u < hi for lo, hi in allowed) for _, _, u in first_residuals(frequency)),
                f"D2.4 control {frequency}")
    observed = {(a3, u) for a3, _, u in first_residuals(Fraction(13, 24))}
    expected = {(12, HALF), (16, Fraction(1, 3)), (18, HALF), (18, Fraction(1, 4)),
                (20, HALF), (20, Fraction(1, 3)), (20, Fraction(1, 6))}
    require(observed == expected, "13/24 initial residual list")
    forbidden = {1, 2, 3, 4, 6, 8, 12}
    require(all(u.denominator in forbidden for _, u in observed), "13/24 denominator obstruction")
    for denominator in sorted(forbidden):
        require(all(divisor in forbidden for divisor in range(1, denominator + 1) if denominator % divisor == 0),
                "forbidden denominators must be closed under divisors")
        least = next(b for b in range(2, denominator + 2) if gcd(b, denominator) == 1)
        for a in range(1, denominator):
            if gcd(a, denominator) == 1:
                next_b = next(b for b in range(denominator // a + 1, 2 * denominator + 2) if gcd(b, denominator) == 1)
                require(Fraction(a, denominator) >= (1 + Fraction(1, least**2)) / next_b,
                        "adjacent positive residual obstruction")
    ratio = Fraction(1, 16)
    require(3 / (1 - ratio) + ratio / (1 - ratio) ** 2 == Fraction(736, 225) < 8, "positive pair budget")


def replay_negative_control():
    chain = Chain()
    for _ in range(3):
        chain.advance(2)
    for r in range(1, 551):
        c = chain.c()
        if r == 550:
            require(c == 11, "negative all-2 block valuation")
            require(block_value((2, 2, 2, 2), c, LIMIT) == Fraction(-3, 128), "negative residual upper bound")
        chain.advance_block((2, 2, 2, 2), c)
    chain.check_final_ruler()


def main():
    replay_families()
    replay_controls()
    replay_negative_control()
    STATS["distinct new frequencies"] = len(NEW_FREQUENCIES)
    for key, value in sorted(STATS.items()):
        print(f"{key}: {value}")
    print("PASS: Phase 48 W1-B2 exact Lambert replay")


if __name__ == "__main__":
    main()
