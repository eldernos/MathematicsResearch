"""Exact Fourier and affine certificates for Phase 51 W2-Exchange."""

from fractions import Fraction as Q
from functools import cache
from math import factorial

from phase51_a1_quadratics_extremal_sol import (
    COS_ERROR, PI_HI, PI_LO, cosine_at_pi_multiple, pi_bracket, require,
    verify_mixed_frequency_certificate,
)


SCALE = 10**7


@cache
def power_floor(x, exponent):
    """Return floor(SCALE * x**exponent), using only integer comparisons."""
    p, q = exponent.numerator, exponent.denominator
    target = SCALE**q * x.numerator**p
    divisor = x.denominator**p
    low, high = 0, 2 * SCALE
    require(0 <= target < high**q * divisor, "power bracket")
    while high - low > 1:
        mid = (high + low) // 2
        if mid**q * divisor <= target:
            low = mid
        else:
            high = mid
    return low


def quadratic():
    verify_mixed_frequency_certificate()
    # (twice frequency, eight times centered phase, sign, weight) as in W1.
    modes = [(5, -1, -1, 124769), (2, 0, 1, 271088), (6, 0, -1, 69336),
             (9, 0, 1, 15154), (10, 0, 1, 104154), (6, 1, -1, 50540),
             (14, 1, -1, 56954), (18, 1, 1, 16808), (19, 1, 1, 5199),
             (22, 1, -1, 4229)]
    integral = Q(0)
    for f, h, sign, weight in modes:
        sine = sign * cosine_at_pi_multiple(Q(1, 2) - Q(f, 4)) - COS_ERROR
        cosine = cosine_at_pi_multiple(Q(h, 8)) - COS_ERROR
        require(min(sine, cosine) > 0, "positive integral factors")
        integral += 4 * weight * sine * cosine / (PI_HI * f)
    extra = 2260
    a, b = 69336, 50540
    cos_cap = Q(924, 1000)
    require(cosine_at_pi_multiple(Q(1, 8)) + COS_ERROR < cos_cap,
            "relative phase")
    require((a + extra)**2 + b*b + 2*(a + extra)*b*cos_cap < (a + b)**2,
            "combined frequency-three projection")
    lower = (integral - 135600 + extra * 2 / (3 * PI_HI)) / (1000200 + extra)
    require(lower > Q(10369, 100000), "quadratic defect")
    print("D=2: beta > 110369/100000")


def square_coefficients(vector):
    return [(1 if k == 0 else 2) * sum(a*b for a, b in zip(vector, vector[k:]))
            for k in range(len(vector))]


def sine_cap(weights):
    # P(y) = w1*y + w3*(3y-4y^3) + w5*(5y-20y^3+16y^5).
    a, b, c = weights
    linear, cubic, quintic = a + 3*b + 5*c, -4*b - 20*c, 16*c
    n = 256
    max_node = max(abs(linear*i*n**4 + cubic*i**3*n**2 + quintic*i**5)
                   for i in range(n + 1))
    return Q(max_node, n**5) + Q(6*abs(cubic) + 20*abs(quintic), 8*n*n)


def coupled_bound(coefficients, defect, q_low, q_high):
    """Upper bound for SCALE times the integral under the mass hypothesis."""
    bound = coefficients[0] * (1 + power_floor(1 + defect, q_high))
    bound += sum(coefficients[2::2]) * (1 + power_floor(defect, q_low))
    slopes = []
    for k in range(1, len(coefficients), 2):
        weight = coefficients[k]
        z_low, z_high = 2 / (k * PI_HI), 2 / (k * PI_LO)
        left, right = z_low - defect, z_high + defect
        require(0 < left < right < 1, "chord domain")
        lo, hi = power_floor(left, q_high), power_floor(right, q_high)
        slope = (hi - lo) // (right - left)
        intercept = min(lo - slope*left, hi - slope*right)
        require(slope >= 0, "increasing chord")
        bound -= weight * (intercept + slope*z_low)
        slopes.append(weight * slope)
    return bound + defect * sine_cap(slopes)


def higher_degrees():
    cubic = square_coefficients([2, 4, 5, 6, 5, 4, 2])
    fourth = square_coefficients([2, 4, 5, 5, 4, 2])
    require(cubic == [126, 232, 186, 128, 72, 32, 8], "cubic square")
    require(fourth == [90, 162, 120, 72, 32, 8], "fourth-degree square")
    bound = coupled_bound(cubic, Q(107, 1000), Q(2, 3), Q(2, 3))
    require(bound < 0, "cubic certificate")
    print(f"D=3: beta > 1107/1000, scaled upper bound <= {-(int(-bound))}")
    mesh = 512
    first = 2*mesh // 7
    last = mesh // 2
    worst = max(coupled_bound(fourth, Q(115, 1000), Q(i, mesh), Q(i + 1, mesh))
                for i in range(first, last))
    require(worst < 0, "uniform grouped-power certificate")
    print(f"D>=4: beta > 223/200, {last-first} exponent cells, "
          f"scaled upper bound <= {-(int(-worst))}")


def affine_checks():
    cells = 0
    for base in range(2, 13):
        period = base*(base-1)
        for cell in range(period):
            u = Q(2*cell + 1, 2*period)
            translated = [int(base*((u + Q(k, base-1)) % 1))
                          for k in range(base-1)]
            reflected = base-1-int(base*(((base-1)*u) % 1))
            require(sorted([*translated, reflected]) == list(range(base)), "partition")
            cells += 1
    for base, expected in [(3, 2), (4, 2)]:
        cycles = set()
        for seed in range(10):
            if seed % 5 == 0:
                continue
            path = []
            residue = seed
            while residue not in path:
                path.append(residue)
                residue = (base * residue) % 10
            cycle = path[path.index(residue):]
            cycles.add(Q(sum(min(r, 10-r) for r in cycle), len(cycle)))
        require(min(cycles) == expected, "signed transition modulus ten")
    print(f"Affine partitions: {cells} open phase cells; transition cycles in bases 3,4")


def reciprocal_pair():
    # Carry c before a digit and h after it give output 5*d+h-3*c.
    edges = {c: [(digit, h) for digit in (0, 2) for h in range(5)
                 if 5*digit + h - 3*c in (0, 2)] for c in range(5)}
    triples = {(a, b, d) for start in edges for a, i in edges[start]
               for b, j in edges[i] for d, _ in edges[j]}
    require(triples == {(0, 0, 0), (2, 2, 2), (0, 2, 0), (2, 0, 2)},
            "ternary multiplication by five on avoiding triples")
    print("Reciprocal pair: every one of the 4 avoiding triples has equal endpoints")


def base_four_endpoint():
    digits = (2, 3, 1) * 3
    for following in range(4):
        doubled = [(2*a + int(b >= 2)) % 4
                   for a, b in zip(digits, digits[1:] + (following,))]
        hits = digits.count(0) + digits.count(3) + doubled.count(0)
        changes = sum(a != b for a, b in zip(digits, digits[1:]))
        require((hits, changes) == (3, 8) and changes > 2*hits + 1,
                "base-four endpoint counterexample")
    print("Base 4: (231)^3 gives T=8 and K=3 for all four next digits")


def abel_values():
    for degree, cutoff in ((2, Q(5)), (3, Q(3)), (4, Q(9, 4))):
        # Gamma(1+1/D) is the integral of exp(-u**D) from zero to infinity.
        t = cutoff**degree
        term = cutoff
        total = Q(0)
        for j in range(130):
            total += term / (degree*j + 1)
            if j == 128:
                upper = total
            term *= -t / (j + 1)
        upper += Q(1, 2**int(t)) / (degree*cutoff**(degree-1))
        lo, hi = 1/upper**degree, 1/total**degree
        unit = 10**5
        first, last = int(unit*lo), int(unit*hi)
        require(0 < total < upper and first == last, "Abel bound enclosure")
        print(f"D={degree}: Abel mass power in ({first},{last+1})/{unit}")


if __name__ == "__main__":
    lower_pi, upper_pi = pi_bracket()
    require(PI_LO < lower_pi < upper_pi < PI_HI, "Machin enclosure")
    require(Q(2**22, factorial(22)) + (PI_HI-PI_LO)/2 < COS_ERROR, "Taylor error")
    quadratic()
    higher_degrees()
    affine_checks()
    reciprocal_pair()
    base_four_endpoint()
    abel_values()
