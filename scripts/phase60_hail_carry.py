"""Exact reflected quadratic carries and fixed-pair floor-gcd diagnostics."""

from collections import Counter
from math import gcd, isqrt


STAGES = ("carry:sqrt2:2", "carry:phi:2", "carry:sqrt2:4", "carry:phi:4",
          "gcd:phi:2", "gcd:sqrt5:2", "gcd:phi:3", "gcd:sqrt5:3", "gcd:paired:3")
PARAMETERS = {"carry_last_cut": 32768, "gcd_last_cut": 512, "trial_prime_cap": 10000,
              "ratio_precision": 1000000000}
CARRY_FORMS = {"sqrt2": (-4, 2), "phi": (-3, 1)}
GCD_FORMS = {"phi": (1, -1, -1, 0, 0, 0), "sqrt5": (1, 0, -5, 0, 0, 0),
             "paired": (5, -5, 1, 0, 0, 0)}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def reflected_floor(root, scale):
    if root == "sqrt2":
        return 2 * scale - 1 - isqrt(2 * scale * scale)
    return 2 * scale - 1 - (scale + isqrt(5 * scale * scale)) // 2


def fifth_root(n):
    lo, hi = 0, 1 << ((n.bit_length() + 4) // 5)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**5 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def ratio(charge, n):
    unit = PARAMETERS["ratio_precision"]
    low = fifth_root(unit**5 * n**3)
    # The returned integers bound charge / N^(3/5) in units of 1/unit.
    return [charge * unit**2 // (low + 1), -((-charge * unit**2) // low)]


def carries(root, base):
    depth = PARAMETERS["carry_last_cut"]
    step = 1 if base == 2 else 2
    full = reflected_floor(root, 1 << (step * depth))
    digits = [(full >> (step * (depth - n))) % base for n in range(1, depth + 1)]
    width = ((depth * (base - 1)**2).bit_length() + 7) // 8
    packed = int.from_bytes(b"".join(d.to_bytes(width, "little") for d in digits), "little")
    square = (packed * packed).to_bytes(2 * depth * width, "little")
    B, C = CARRY_FORMS[root]
    t = -C
    all_carries, zero, negative = [t], [], [0]
    direct_checked = []
    sample = {}
    checkpoints = {10, 21, 32, 64, 256, 1024, 4096, 8192, 16384, depth}
    occupied, loss, loss_without_initial = 0, max(0, 2 - t), 0
    for n, digit in enumerate(digits, 1):
        col = (int.from_bytes(square[(n - 2) * width:(n - 1) * width], "little") if n >= 2 else 0)
        t = base * t - col - B * digit
        all_carries.append(t)
        occupied += digit != 0
        loss_without_initial += max(0, 2 - t)
        loss += max(0, 2 - t)
        check(-abs(B) <= t <= (base - 1) * occupied + base + abs(B), "signed carry envelope")
        if n <= 48 or n in checkpoints or t == 0:
            direct = sum(digits[j - 1] * digits[n - j - 1] for j in range(1, n))
            check(col == direct, "direct convolution")
            direct_checked.append(n)
        if t == 0:
            zero.append(n)
        elif t < 0:
            negative.append(n)
        if n in checkpoints:
            check(full >> (step * (depth - n)) == reflected_floor(root, base**n), "independent prefix floor")
            raw = {"J0": len(zero), "J_nonpositive": len(zero) + len(negative),
                   "sum_positive_part_2_minus_T": loss, "sum_positive_part_excluding_initial": loss_without_initial,
                   "zero_term_in_binary_D2_bound": 6 * (2 + abs(B)) * len(zero)}
            sample[str(n)] = {"counts": raw, "ratio_enclosures_units": {
                key: ratio(count, n) for key, count in raw.items()}, "nonzero_digits": occupied}
    if base == 2:
        prefix = [1, 4, 6, 9, 10] if root == "sqrt2" else [5, 12, 21]
        check([n for n in zero if n <= 8192] == prefix, "Phase 59 binary zero carry replay")
    initial_cutoff = 10 if root == "sqrt2" else 21
    return {"root": root, "radix": base, "last_cut": depth, "coefficients_B_C": [B, C],
            "reflected_prefix_integer_hex": hex(full), "signed_carries_0_to_last": all_carries,
            "zeros": zero, "negatives": negative, "zeros_after_requested_cutoff": [n for n in zero if n > initial_cutoff],
            "ratio_precision": PARAMETERS["ratio_precision"], "checkpoints": sample,
            "direct_convolution_cuts": direct_checked}


def primes_through(cap):
    primes = []
    for n in range(2, cap + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


def factor_probe(n, primes):
    found = []
    for p in primes:
        if p * p > n:
            if n > 1:
                found.append([n, 1])
            return found, 1
        if n % p:
            continue
        exp = 0
        while not n % p:
            exp, n = exp + 1, n // p
        found.append([p, exp])
    if n > 1 and primes[-1]**2 > n:
        found.append([n, 1])
        n = 1
    return found, n


def poly(coefficients, p, q):
    a, b, c, d, e, f = coefficients
    return a * p * p + b * p * q + c * q * q + d * p + e * q + f


def gcd_scan(root, base):
    primes = primes_through(PARAMETERS["trial_prime_cap"])
    norm = GCD_FORMS[root]
    pairs = {
        "homogeneous_sum_squares": (1, 0, 1, 0, 0, 0),
        "homogeneous_product": (0, 1, 0, 0, 0, 0),
        "norm_plus_sum_plus_one": (*norm[:3], 1, 1, 1),
        "norm_plus_product_plus_one": (norm[0], norm[1] + 1, norm[2], 0, 0, 1),
    }
    counts, maxima, unknown = {key: Counter() for key in pairs}, dict.fromkeys(pairs, (0, 0)), Counter()
    rows = []
    for n in range(PARAMETERS["gcd_last_cut"] + 1):
        scale = base**n
        sqrt5 = isqrt(5 * scale**2)
        phi = (sqrt5 + scale) // 2
        p, q = (phi if root != "sqrt5" else sqrt5), (sqrt5 if root == "paired" else scale)
        f = poly(norm, p, q)
        values = {}
        for name, coeff in pairs.items():
            g = poly(coeff, p, q)
            common = gcd(abs(f), abs(g))
            check(common > 0, "nonzero gcd")
            factor, residual = factor_probe(common, primes)
            certified = residual
            for prime, exponent in factor:
                certified *= prime**exponent
            check(certified == common, "factor product")
            if name.startswith("homogeneous"):
                primitive = common // gcd(p, q)**2
                check(primitive * gcd(p, q)**2 == common, "homogeneous common-coordinate factor")
            else:
                primitive = None
            values[name] = [g, common, factor, residual, primitive]
            counts[name].update(prime for prime, _ in factor if prime != base)
            maxima[name] = max(maxima[name], (common, n))
            unknown[name] += residual != 1
        rows.append([n, p, q, f, values])
    summary = {name: {"maximum_gcd_and_cut": maxima[name], "prime_cut_counts_excluding_radix": sorted(counts[name].items()),
                      "unfactored_residual_rows": unknown[name]} for name in pairs}
    return {"root": root, "base": base, "norm_coefficients": norm, "G_coefficients": pairs,
            "monomials": ["P^2", "PQ", "Q^2", "P", "Q", "1"],
            "columns": ["n", "P", "Q", "F", "pair_results"],
            "pair_result_columns": ["G", "gcd", "certified_prime_powers", "unfactored_cofactor", "primitive_gcd"],
            "summary": summary, "rows": rows}


def compute(stage):
    kind, root, base = stage.split(":")
    return carries(root, int(base)) if kind == "carry" else gcd_scan(root, int(base))
