"""Replay the rational Fourier certificate and finite carry checks for W1-A1."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial


def require(condition, message):
    if not condition:
        raise ValueError(message)


def polynomial_sum(left, right):
    result = [0] * max(len(left), len(right))
    for polynomial in (left, right):
        for index, coefficient in enumerate(polynomial):
            result[index] += coefficient
    return result


def scale(polynomial, factor):
    return [coefficient * factor for coefficient in polynomial]


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def chebyshev(first_degree, degree):
    polynomials = [[1], first_degree]
    for _ in range(2, degree + 1):
        polynomials.append(polynomial_sum(
            multiply([0, 2], polynomials[-1]), scale(polynomials[-2], -1)
        ))
    return polynomials


def bernstein_on_unit_interval(polynomial):
    """Convert p(2t-1) from the monomial basis to the Bernstein basis."""
    transformed = [0]
    for coefficient in reversed(polynomial):
        transformed = polynomial_sum(multiply(transformed, [-1, 2]), [coefficient])
    degree = len(polynomial) - 1
    return [
        sum(Q(transformed[j] * comb(i, j), comb(degree, j)) for j in range(i + 1))
        for i in range(degree + 1)
    ]


def certify_nonnegative(polynomial, depth):
    """Cover [-1,1] by dyadic cells with nonnegative Bernstein coefficients."""
    pending = [(bernstein_on_unit_interval(polynomial), 0)]
    leaves = 0
    while pending:
        coefficients, level = pending.pop()
        if min(coefficients) >= 0:
            leaves += 1
            continue
        require(level < depth, "Bernstein subdivision certificate exhausted")
        left, right = [coefficients[0]], [coefficients[-1]]
        while len(coefficients) > 1:
            coefficients = [Q(a + b, 2) for a, b in zip(coefficients, coefficients[1:])]
            left.append(coefficients[0])
            right.append(coefficients[-1])
        pending.extend(((left, level + 1), (right[::-1], level + 1)))
    return leaves


def arctan_partial(inverse, terms):
    return sum(Q((-1)**j, (2*j + 1) * inverse**(2*j + 1)) for j in range(terms))


def pi_bracket():
    # Machin: pi = 16 atan(1/5) - 4 atan(1/239). Alternating-series endpoints.
    lower = 16 * arctan_partial(5, 12) - 4 * arctan_partial(239, 5)
    upper = 16 * arctan_partial(5, 13) - 4 * arctan_partial(239, 4)
    return lower, upper


def verify_fourier_certificate():
    # All coefficients and the sine cap share an arbitrary common scale.
    coefficients = (137180, 264301, 236451, 195951, 149755, 104756,
                    66280, 37233, 18024, 7141, 2090, 345)
    sine_cap = 390330
    degree = len(coefficients) - 1
    require(min(coefficients) >= 0 and sine_cap > 0, "Fourier coefficient signs")

    cosine = [0]
    first_kind = chebyshev([0, 1], degree)
    for k, coefficient in enumerate(coefficients):
        cosine = polynomial_sum(cosine, scale(first_kind[k], coefficient))

    sine_quotient = [0]
    second_kind = chebyshev([0, 2], degree - 1)
    for k in range(1, degree + 1, 2):
        sine_quotient = polynomial_sum(
            sine_quotient, scale(second_kind[k - 1], coefficients[k])
        )
    sine_slack = polynomial_sum(
        [sine_cap**2], multiply([-1, 0, 1], multiply(sine_quotient, sine_quotient))
    )
    cosine_leaves = certify_nonnegative(cosine, 14)
    sine_leaves = certify_nonnegative(sine_slack, 14)

    pi_upper = Q(355, 113)
    require(pi_bracket()[1] < pi_upper, "pi bound")
    integral_lower = sum(2 * Q(coefficients[k], k) / pi_upper
                         for k in range(1, degree + 1, 2))
    excess_lower = (integral_lower - coefficients[0]) / (sum(coefficients[::2]) + sine_cap)
    require(excess_lower > Q(899, 10000), "claimed rational excess bound")
    print(f"Fourier certificate: {cosine_leaves} cosine cells, {sine_leaves} sine cells")
    print(f"Mass squared / kappa > 10899/10000 (exact lower bound {1 + excess_lower})")


PI_LO = Q(3141592653589793, 10**15)
PI_HI = PI_LO + Q(1, 10**15)
COS_ERROR = Q(1, 10**14)


@cache
def small_cosine(angle):
    """Taylor approximation to cos(pi*angle), for 0 <= angle <= 1/2."""
    squared_argument = (PI_LO * angle)**2
    term = result = Q(1)
    for k in range(1, 11):
        term *= -squared_argument / (2*k * (2*k - 1))
        result += term
    return result


def cosine_at_pi_multiple(angle):
    reduced = abs((angle + 1) % 2 - 1)
    if reduced > Q(1, 2):
        return -small_cosine(1 - reduced)
    return small_cosine(reduced)


def verify_mixed_frequency_certificate():
    constant = 135600
    positive = ((2, 304807), (4, 146944), (6, 82277), (8, 35120),
                (10, 12637), (12, 935))
    # (twice the frequency in units of pi, phase in units of pi, sign, weight)
    negative = ((5, Q(-1, 8), -1, 124769), (2, Q(0), 1, 271088),
                (6, Q(0), -1, 69336), (9, Q(0), 1, 15154),
                (10, Q(0), 1, 104154), (6, Q(1, 8), -1, 50540),
                (14, Q(1, 8), -1, 56954), (18, Q(1, 8), 1, 16808),
                (19, Q(1, 8), 1, 5199), (22, Q(1, 8), -1, 4229))
    frequencies = [(Q(f), w) for f, w in positive]
    frequencies += [(Q(f, 2), -w) for f, _, _, w in negative]
    envelope_cap = 1000200
    divisions = 1024

    pi_lower, pi_upper = pi_bracket()
    require(PI_LO < pi_lower <= pi_upper < PI_HI, "tight pi bracket")
    require(Q(2**22, factorial(22)) + (PI_HI - PI_LO) / 2 < COS_ERROR,
            "cosine error certificate")

    def cosine_sum(terms, base, last_index):
        deviation = COS_ERROR * sum(abs(w) for _, _, w in terms)
        second_derivative = PI_HI**2 * sum(abs(w) * f**2 for f, _, w in terms)
        margin = deviation + second_derivative / (8 * divisions**2)
        for j in range(last_index + 1):
            value = base + sum(w * cosine_at_pi_multiple(f * Q(j, divisions) + phase)
                               for f, phase, w in terms)
            require(value >= margin, f"cosine sum failed at grid index {j}")

    cosine_sum([(f, Q(0), w) for f, w in frequencies], constant, divisions)
    cosine_sum([(Q(f, 2), phase - Q(f, 4), sign * weight)
                for f, phase, sign, weight in negative],
               envelope_cap - constant - sum(w for _, w in positive), 2 * divisions)

    integral_lower = Q(0)
    for f, phase, sign, weight in negative:
        sine = sign * cosine_at_pi_multiple(Q(1, 2) - Q(f, 4)) - COS_ERROR
        cosine = cosine_at_pi_multiple(phase) - COS_ERROR
        require(sine > 0 and cosine > 0, "signed integral factors")
        integral_lower += 4 * weight * sine * cosine / (PI_HI * f)
    require(integral_lower - constant > envelope_cap * Q(103, 1000),
            "mixed-frequency excess bound")
    print(f"Mixed frequencies: {divisions + 1} positivity and {2 * divisions + 1} envelope nodes")
    print("Mass squared / kappa > 1103/1000")


def square_coefficients(bits):
    positions = [i for i, bit in enumerate(bits, 1) if bit]
    counts = [0] * (2 * len(bits) + 1)
    for i, j in product(positions, repeat=2):
        counts[i + j] += 1
    return counts


def verify_complement_identity():
    length = 8
    ends_at = 2 * length
    checked = 0
    for bits in product((0, 1), repeat=length):
        r = square_coefficients(bits)
        a = [0, *bits, *([0] * length)]
        z = [0, *(1 - bit for bit in a[1:])]
        other_square = square_coefficients(z[1:])

        for leading, linear in ((1, 2), (1, -3), (2, 1), (9, -4)):
            other_linear = -2 * leading - linear
            for k in range(length + 1):
                tail = sum(Q(leading * r[j] + linear * a[j], 1 << (j - k))
                           for j in range(k + 1, ends_at + 1))
                other_tail = sum(Q(leading * other_square[j] + other_linear * z[j],
                                   1 << (j - k)) for j in range(k + 1, ends_at + 1))
                # For j > 2*length, the complementary bits are 1 and their
                # square coefficient is j-1-2*sum(bits).
                other_tail += Q(leading * (ends_at + 1 - 2 * sum(bits)) + other_linear,
                                1 << (ends_at - k))
                require(other_tail - tail == leading * (k - 1 - 2 * sum(bits[:k])) - linear,
                        "complement tail identity")
                checked += 1
    print(f"Complement tails: {checked} exact identities")


def verify_split_bit_model():
    depth = 6
    cutoff = 4**depth
    even_positions = {0}
    for i in range(depth):
        even_positions |= {n + 4**i for n in even_positions}
    odd_positions = {2*n for n in even_positions}
    require(even_positions & odd_positions == {0}, "disjoint positive supports")
    cross = [0] * cutoff
    for i, j in product(even_positions, odd_positions):
        cross[i + j] += 1
    require(all(count == 1 for count in cross), "unique cross sums")
    same = {i+j for support in (even_positions, odd_positions)
            for i, j in product(support, repeat=2) if i+j < cutoff}
    require(len(same) <= 2 * 3**depth, "exceptional columns bound")
    print(f"Split-bit model: {cutoff} unique cross sums, {len(same)} same-side columns")


def main():
    verify_fourier_certificate()
    verify_mixed_frequency_certificate()
    verify_complement_identity()
    verify_split_bit_model()


if __name__ == "__main__":
    main()
