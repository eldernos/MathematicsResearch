"""Exact finite controls for the interpolation dimension note."""

from fractions import Fraction as Q
from itertools import product
from math import comb, lcm


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def parameters(d, a, c):
    n = 100 * d
    t = Q(1, n)
    log_ceiling = (n - 1).bit_length()
    m = 100 * n**2 * log_ceiling
    scale = 4 * (1 + a + c) + c
    cutoff = 1 - t
    weight = cutoff + t**2
    centre = 1 / (cutoff + 2 * t**2)
    theta = centre**-2 + t**2
    sigma = Q(1, 20 * (m + 1))
    nu = 1 + 100 * t
    heavy = cutoff * (1 - t**2)
    margin = nu * (heavy - theta) - (1 - heavy)
    factors = (centre * weight, weight / (centre * theta),
               centre * cutoff, cutoff / weight)
    require(2 ** (log_ceiling - 1) < n <= 2**log_ceiling, "log ceiling")
    require(m <= 100 * t**-3, "dimension bound")
    require(all(f <= 1 - t**2 / 2 for f in factors), "power reserves")
    require((1 + sigma) * theta < 1, "fibre margin")
    require(3 * sigma * (m + 1) == Q(3, 20), "volume exponent")
    require(202 * t**47 < t**2 and t**-43 / 202 > 100, "simplex split")
    require(margin >= 85 * t**2 and 2 - (1 - heavy) > 1, "margin")
    errors = scale * t**50 + (4 * t**-3 + 2) * t**50 + 2 * t**3 + t**10
    if scale * t**48 <= 1:
        require(errors < 2 * t**2, "combined errors")
    return margin, theta, heavy


def check_scores():
    for height in range(1, 10):
        cone = [(i, j, l) for i, j, l in product(range(height + 1), repeat=3)
                if i + j + l <= height]
        require(len(cone) == comb(height + 3, 3), "cone volume control")
        require(sum(i + j for i, j, _ in cone) == 2 * comb(height + 3, 4),
                "integer moment control")
        require(sum(i + j + l for i, j, l in cone) == 3 * comb(height + 3, 4),
                "analytic moment control")
        for cutoff in range(height + 1):
            count = sum(i + j <= cutoff for i, j, _ in cone)
            exact = (height + 1) * comb(cutoff + 2, 2) - 2 * comb(cutoff + 2, 3)
            require(count == exact, "clipped cone control")
    # Two rows with b=0 compete for Taylor indices 0 and 1. Local counting
    # by centre instead would allow both to claim degree zero.
    scores = [Q(3, 2) * b + Q(1, 3) * l for b, l in product(range(3), repeat=2)]
    require(sum(sorted(scores)[:2]) == Q(1, 3), "distinct Taylor pair control")
    require(2 * min(scores) < Q(1, 3), "incorrect centre split must fail")


def check_lcms():
    for n in range(2, 81):
        current = lcm(*range(1, n + 1))
        previous = lcm(*range(1, (n + 1) // 2 + 1))
        require(comb(n, n // 2) % (current // previous) == 0, "lcm ratio")

    # For B=6, D=12 and c=6, use n=2, beta=1, b=alpha=3, h=l=0,
    # G=t-t^2/2 and s=4. The t^4 coefficient in G^2 is 1/4.
    q = 12 * 6**2
    coefficient = Q(1, 4) * comb(3, 1) * q**2
    clearing = lcm(1, 2)**3
    normalized = clearing * coefficient / 6**4
    require(normalized.denominator == 1, "common base power after clearing")
    # Clear the series itself before counting B powers, without borrowing
    # divisibility from the common multiplier.
    require((clearing * Q(1, 4)).denominator == 1, "clear log coefficient")
    require((Q(1, 4) * lcm(1, 2)).denominator != 1, "under-clearing control")


def check_margins():
    for d, a, c in ((1, 2, 1), (2, 1, 6), (7, 19, 13), (32, 3, 2), (257, 11, 3)):
        margin, theta, heavy = parameters(d, a, c)
        nu = 1 + Q(1, d)
        critical_theta = heavy - (1 - heavy) / nu
        perturbation = Q(1, (100 * d)**3)
        require(critical_theta - theta == margin / nu, "margin identity")
        require(nu * (heavy - (critical_theta - perturbation)) > 1 - heavy,
                "margin just passes")
        require(nu * (heavy - critical_theta) == 1 - heavy, "margin equality")
        require(nu * (heavy - (critical_theta + perturbation)) < 1 - heavy,
                "margin just fails")

    # With rho=1/2, m=2, nu=3/2, w0=K=1, and rational proxy lambda=1/3,
    # the analytic quantile y0 has y0^3=1/9. At either side of the root
    # both sign checks are exact. No implementation of a real root is used.
    y_power = Q(1, 3) * Q(1, 2) / Q(3, 2)
    require(Q(480, 1000)**3 < y_power < Q(481, 1000)**3, "analytic quantile")


def check_translation():
    # A formal jet at j=1, with rational x as a placeholder. With G=t,
    # the t^2 coefficient of (p/q+G)^2 is 1 independently of p/q.
    x = Q(2, 3)
    approximate = Q(7, 10)
    epsilon = approximate - x
    tail = Q(1, 2)
    cases = ((1, 1, True), (-1, 1, False), (1, -1, False))
    for epsilon_sign, tail_sign, matches in cases:
        constant = x + epsilon_sign * epsilon
        quadratic = -Q(1, 2) + tail_sign * tail
        coefficient = 1 + 2 * constant * quadratic
        linear = 2 * constant
        require(((linear, coefficient) == (2 * approximate, 1)) == matches,
                "signed translation in the first two coefficients")


def main():
    check_margins()
    print("parameter ledger: 5 tuples and strict/equality/failing margins")
    check_scores()
    print("score ledger: 9 simplex heights, clipped counts and two moments")
    check_lcms()
    print("integer ledger: 79 lcm ratios and composite-base clearing control")
    check_translation()
    print("translation ledger: both reversed signs fail the formal jet")


if __name__ == "__main__":
    main()
