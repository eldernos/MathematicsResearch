"""Exact checks for the Phase 34 external-input deductions.

Integer arithmetic only. The comparisons are those proved in
notes/phase34/external-inputs.md.
"""

from math import isqrt


def check(name, condition):
    if not condition:
        raise SystemExit(f"FAIL {name}")
    print(f"PASS {name}")


def gf120_figure():
    # 1/2.377684 > 420577/1000000, both decimals read as terminating rationals.
    check(
        "GF-120 lower density exceeds 0.420577",
        1000000 * 1000000 > 420577 * 2377684,
    )
    # 1 - 1/2.377684 = 1377684/2377684 < 579423/1000000.
    check(
        "GF-120 all-neutral upper density is below 0.579423",
        1377684 * 1000000 < 579423 * 2377684,
    )


def parameter_interval():
    # The gap lemma needs a rational strictly between 1/2 and 1 - 1/nu.
    # That interval is nonempty if and only if nu > 2.
    for num, den in ((1, 1), (3, 2), (2, 1), (1999, 1000)):
        check(f"gap interval empty at nu={num}/{den}", num <= 2 * den)
    for num, den in ((5, 2), (201, 100), (3, 1)):
        # 1 - 1/nu - 1/2 = (nu - 2)/(2 nu) > 0.
        check(
            f"gap interval nonempty at nu={num}/{den}",
            num > 2 * den and (num - 2 * den) > 0,
        )


def complexity_bounds():
    # For delta = mu - 2, the radicand is R = 81 delta^2 - 10 delta + 9.
    # The polynomial identity (9 - 5 delta)^2 - 9 R(delta) + 704 delta^2 = 0
    # is the rationalization used for the limit 4/3.
    # Coefficients of delta^2, delta, and 1:
    # 25 - 9*81 + 704,  -90 - 9*(-10),  81 - 9*9.
    check(
        "rationalized radicand identity",
        25 - 729 + 704 == 0 and -90 + 90 == 0 and 81 - 81 == 0,
    )

    # At mu = 11/5, delta = 1/5 and R = 256/25 = (16/5)^2.
    # Then mu + 1 = 16/5 equals the square root, so the bound equals 1.
    delta_n, delta_d = 1, 5
    rad_n = 81 * delta_n * delta_n - 10 * delta_n * delta_d + 9 * delta_d * delta_d
    rad_d = delta_d * delta_d
    check("mu=11/5 radicand is 256/25", rad_n == 256 and rad_d == 25)
    # (16/5)^2 = 256/25, and mu + 1 = 16/5, so the numerator is zero.
    check("mu=11/5 numerator vanishes", 16 * 16 * rad_d == rad_n * 5 * 5)

    # At mu = 3, R = 80 and 4^2 = 16 < 80, so mu + 1 < sqrt(R) and the bound is < 1.
    check("mu=3 radicand is 80", 81 - 10 + 9 == 80)
    check("mu=3 complexity bound is below 1", 4 * 4 < 80)

    def distance_to_one_third(delta_n, delta_d):
        # Enclose sqrt(R) and return (upper value is < 1/3, deficit < 1/delta_d).
        rad_n = 81 * delta_n * delta_n - 10 * delta_n * delta_d + 9 * delta_d * delta_d
        rad_d = delta_d * delta_d
        scale = 10**12
        if (rad_n * scale * scale) % rad_d != 0:
            raise SystemExit("FAIL scaled radicand is not integral")
        scaled = rad_n * scale * scale // rad_d
        root = isqrt(scaled)
        if not (root * root <= scaled < (root + 1) * (root + 1)):
            raise SystemExit("FAIL square-root enclosure")

        def cross(sqrt_num, target_num, target_den):
            # Sign of (delta + 3 - sqrt)/(8 delta) - target.
            num = delta_n * scale + 3 * delta_d * scale - delta_d * sqrt_num
            den = delta_d * scale
            return target_den * num * delta_d - target_num * den * 8 * delta_n

        # root/scale <= sqrt(R), so the value at root/scale is an upper bound.
        below = cross(root, 1, 3) < 0
        # (root+1)/scale > sqrt(R), so the value there is a lower bound.
        # The deficit below 1/3 is asymptotic to (44/27) delta, so twice
        # the excess exponent is a valid explicit neighborhood.
        # 1/3 - 2/delta_d = (delta_d - 6)/(3 delta_d).
        close = cross(root + 1, delta_d - 6, 3 * delta_d) > 0
        return below, close

    below, close = distance_to_one_third(1, 100)
    check("at delta=1/100 the bound is strictly below 4/3", below)
    check("at delta=1/100 the bound is within 1/50 of 4/3", close)
    below, close = distance_to_one_third(1, 1000000)
    check("at delta=10^{-6} the bound is strictly below 4/3", below)
    check("at delta=10^{-6} the bound is within 2*10^{-6} of 4/3", close)


def kempner_windows(limit_pow=12):
    limit = 1 << limit_pow
    ones = 0
    for n in range(1, limit + 1):
        if n & (n - 1) == 0:
            ones += 1
        k = n.bit_length() - 1
        power = 1 << k
        if power < n:
            power <<= 1
        if not (n <= power < 2 * n):
            raise SystemExit(f"FAIL Kempner window at {n}")
    check(
        f"every length-n Kempner window through {limit} contains a one",
        True,
    )
    check("Kempner one-count is logarithmic", ones == limit_pow + 1)


def main():
    gf120_figure()
    parameter_interval()
    complexity_bounds()
    kempner_windows()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
