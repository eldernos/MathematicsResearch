"""Replay finite controls for Packing.md with integer and rational arithmetic."""

from fractions import Fraction
from math import ceil, prod


def require(condition, label):
    if not condition:
        raise SystemExit(f"failed: {label}")


def last_witness(end, step, multiplier, quality):
    # (quality + 1) * z <= quality * (end - step) - log2(multiplier**quality).
    log_ceil = (multiplier**quality - 1).bit_length()
    return (quality * (end - step) - log_ceil) // (quality + 1)


def witness_error_test(z, end, step, multiplier, quality):
    return (multiplier**quality << ((quality + 1) * z)) <= (
        1 << (quality * (end - step))
    )


def check_witness_edges():
    require(last_witness(40, 1, 8, 2) == 24, "integer boundary")
    require(witness_error_test(24, 40, 1, 8, 2), "equality is a witness")
    require(not witness_error_test(25, 40, 1, 8, 2), "next index fails")
    require(last_witness(39, 1, 8, 2) == 23, "one position shorter")
    require(last_witness(43, 4, 6, 2) == 24, "nonintegral clearing cost")
    require(witness_error_test(24, 43, 4, 6, 2), "last depth witness")
    require(not witness_error_test(25, 43, 4, 6, 2), "first excluded depth witness")
    print("witness floor: equality, successor, shortened run and step-four cases")


def check_target_edges():
    # Q=2s fits exactly for s=8, while any larger Q needs the next dyadic.
    start, multiplier_cutoff, quality = 120, 2, 2
    cap = Fraction(start, 4 * max(multiplier_cutoff, quality))
    exponents = (Fraction(16), Fraction(129, 8))
    depths = [next(r for r in range(6) if (2 << r) >= q) for q in exponents]
    require(depths == [3, 4], "dyadic ceiling at and above equality")
    require(2 ** depths[0] <= cap < 2 ** depths[1], "admissibility flips")
    require(Fraction(33, 2) / 2 < 16 <= Fraction(33, 2), "dyadic floor")
    # A finite product bounds theta from below. The rest costs less
    # than twice the first omitted factor's loss before division by 4.
    factors = [1 - Fraction(1, 2 ** (2**j)) for j in range(6)]
    theta_lower = Fraction(1, 2) - prod(factors) / 4
    theta_upper = theta_lower + Fraction(1, 2**65)
    for r in range(5):
        s = 2**r
        level = Fraction(1, 2) - prod(factors[:r]) / (4 * (1 + Fraction(1, 2**s)))
        require(level < theta_lower, "level below the limit")
        require(theta_upper - level < Fraction(1, 2 ** (2 * s)), "rounded tolerance")
    print("depth rounding: equality, first failing precision and five level bounds")


def check_binary_orbit():
    quality, ratio, multiplier, start = 2, 3, 6, 12
    blocks = [(a, ceil(ratio * (a - 5)) - 1) for a in (240, 900)]
    end = blocks[-1][1] + 9
    # Finish on a 001-word boundary, then append the exact tail 1/7.
    prefix_length = ((end + 2) // 3) * 3
    bits = ["001"[(i - 1) % 3] for i in range(1, prefix_length + 1)]
    for a, b in blocks:
        bits[a:b] = ["0"] * (b - a)
    numerator = 7 * int("".join(bits), 2) + 1
    denominator = 7 << prefix_length
    phases = {
        v: (numerator << v) % denominator
        for v in range(start, end + 1)
    }
    distances = {v: min(r, denominator - r) for v, r in phases.items()}
    exceptional = []
    for v, remainder in phases.items():
        scaled = (multiplier * remainder) % denominator
        error = min(scaled, denominator - scaled)
        if (error**quality << v) <= denominator**quality:
            exceptional.append(v)
    require(all(any(a - 5 <= v < b for a, b in blocks) for v in exceptional),
            "exceptions stay inside the padded blocks")
    require((1 << end) > 7**quality, "periodic tail has no exceptions")

    greedy = []
    for v in exceptional:
        if not greedy or v >= ratio * greedy[-1]:
            greedy.append(v)
    require(len(greedy) == 2 and greedy[1] >= ratio * greedy[0], "two separated witnesses")
    require(len(greedy) < 3, "three-witness exclusion")

    product_of_ratios = Fraction(1)
    for a, b in blocks:
        require(all(4 * distances[v] < denominator for v in range(a, b - 1)),
                "inner block stays on the left branch")
        v = 1 + max(w for w in range(a - 8, a) if 3 * distances[w] >= denominator)
        e = next(w for w in range(b - 1, b + 3) if 4 * distances[w] >= denominator)
        require(all(4 * distances[w] < denominator for w in range(v, e)), "actual left run")
        h = last_witness(e, 1, multiplier, quality)
        require(v <= h < e and all(w in exceptional for w in range(v, h + 1)),
                "propagated witness chain")
        # Use the nearest integer to initialize the left fixed point.
        integer_part = ((numerator << v) + denominator // 2) // denominator
        signed_error = (numerator << v) - integer_part * denominator
        require(abs(signed_error) << (e - v - 1) <= denominator, "initialized error")
        product_of_ratios *= Fraction(b - 1, a)
    require(product_of_ratios > 8, "occupied product exceeds eight, versus cover product nine")
    print("binary orbit: two separated witnesses, no third, occupied product above 8 of 9")


if __name__ == "__main__":
    check_witness_edges()
    check_target_edges()
    check_binary_orbit()
