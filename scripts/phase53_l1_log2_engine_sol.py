"""Exact common-window checks for Phase 53, Wave I, Lane 1."""

import ast
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def audit(source):
    allowed_imports = {
        "ast": set(),
        "fractions": {"Fraction"},
        "math": {"gcd", "isqrt", "lcm", "prod"},
        "pathlib": {"Path"},
    }
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), "inexact syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ in {"int", "str", "bool", "NoneType"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec", "__import__"}, "unsafe name")
        if isinstance(node, ast.Import):
            require(all(alias.name == "ast" for alias in node.names), "unsafe import")
        if isinstance(node, ast.ImportFrom):
            names = {alias.name for alias in node.names}
            require(node.level == 0 and names <= allowed_imports.get(node.module, set()), "unsafe import")


def power(base, exponent):
    require(type(exponent) is int and exponent >= 0, "nonnegative integral exponent")
    if type(base) is int:
        return pow(base, exponent)
    require(isinstance(base, Fraction), "exact base")
    return Fraction(pow(base.numerator, exponent), pow(base.denominator, exponent))


def valuation(integer, prime):
    require(integer != 0, "valuation of zero")
    depth = 0
    while integer % prime == 0:
        integer //= prime
        depth += 1
    return depth


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def floor(value):
    return value.numerator // value.denominator


def log_terms(node, count):
    term_power = node
    for j in range(1, count + 1):
        yield Fraction(term_power, j)
        term_power *= -node


def prefix(rows):
    return sum((a * sum(log_terms(z, h), Fraction(0)) for z, a, h in rows), Fraction(0))


def tail(rows):
    return sum((Fraction(abs(a) * power(abs(z), h + 1), (h + 1) * (1 - abs(z)))
                for z, a, h in rows), Fraction(0))


def check_identity(rows):
    scale = lcm(*(Fraction(a).denominator for _, a, _ in rows))
    value = Fraction(1)
    for z, a, _ in rows:
        exponent = int(scale * a)
        base = 1 + z if exponent >= 0 else Fraction(1, 1 + z)
        value *= power(base, abs(exponent))
    require(value == power(2, scale), "log identity")


THREE = ((Fraction(-1, 9), -1), (Fraction(-2, 27), -2), (Fraction(1, 9), 4))
MIXED = (
    ((Fraction(-3, 4), 4), (Fraction(-2, 3), Fraction(-9, 2)),
     (Fraction(-1, 4), Fraction(-13, 2)), (Fraction(1, 3), -2)),
    ((Fraction(-1, 6), -4), (Fraction(-1, 9), -1), (Fraction(-2, 27), 2)),
    ((Fraction(-1, 6), -2), (Fraction(-1, 9), -1), (Fraction(1, 9), 2)),
)
TWELVE = (
    (5, -1, 24, -183), (5, 1, 24, 18), (6, 1, 24, -180), (7, -3, 24, -172),
    (8, -3, 24, -18), (8, -1, 24, 174), (8, 5, 24, -360), (10, 1, 12, 174),
    (14, 15, 12, 9), (15, -9, 11, -174), (15, 31, 12, 180), (16, 29, 11, 174),
)


def three_numerator(j):
    sign = -1 if j % 2 else 1
    return (1 - 4 * sign) * power(3, j) + power(2, j + 1)


def atanh_bracket(last):
    require(last % 2 == 1, "last atanh exponent")
    value = sum((Fraction(2, j * power(3, j)) for j in range(1, last + 1, 2)), Fraction(0))
    error = Fraction(9, 4 * (last + 2) * power(3, last + 2))
    return value, value + error


def approximants(q):
    three = tuple((z, a, q) for z, a in THREE)
    atanh = ((Fraction(-1, 3), -1, q), (Fraction(1, 3), 1, q))
    wide = tuple((z, a, 2 * q - 1) for z, a, _ in atanh)
    grouped = ((Fraction(-1, 4), -2, 3 * q // 2), (Fraction(1, 8), 1, q))
    step = (3 * q + 119) // 120
    twelve = tuple((Fraction(j, power(2, k)), a, h * step) for k, j, h, a in TWELVE)
    values = (prefix(three), atanh_bracket(q)[0], atanh_bracket(2 * q - 1)[0],
              prefix(grouped), prefix(twelve))
    bounds = (Fraction(32, 115 * (q + 1) * power(9, q)),
              atanh_bracket(q)[1] - values[1], atanh_bracket(2 * q - 1)[1] - values[2],
              tail(grouped), tail(twelve))
    return (three, atanh, wide, grouped, twelve), values, bounds


def primes_to(limit):
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def prime_profile(value, primes):
    remaining = value.denominator
    profile = {}
    for p in primes:
        if remaining % p == 0:
            depth = valuation(remaining, p)
            remaining //= power(p, depth)
            profile[p] = depth
    require(remaining == 1, "prime support")
    return profile


def check_numerator(rows, value, primes):
    cutoff = max(h for _, _, h in rows)
    modulus = lcm(*(power(z.denominator, h) for z, _, h in rows)) * lcm(*range(1, cutoff + 1))
    numerator = sum(a * power(-1, j - 1) * power(z.numerator, j)
                    * (modulus // (j * power(z.denominator, j)))
                    for z, a, h in rows for j in range(1, h + 1))
    common = gcd(numerator, modulus)
    require((numerator // common, modulus // common) == (value.numerator, value.denominator),
            "full reduced numerator")
    for p in primes:
        if p == 2 or p * p <= cutoff or p > cutoff:
            continue
        if any(z.denominator % p == 0 for z, _, _ in rows):
            continue
        local = prefix(tuple((z, a, h // p) for z, a, h in rows))
        require(residue(p * value, p) == residue(local, p), "prime-band formula")


def taylor_heads(stop):
    heads = [Fraction(0)]
    for j in range(1, stop + 1):
        heads.append(2 * heads[-1] + Fraction(1, j))
    return heads


def core_bracket(m):
    core = sum((Fraction(1, power(3, i) * power(2, power(3, i)))
                for i in range(1, m + 1)), Fraction(0))
    after = sum((Fraction(1, power(3, i) * power(2, power(3, i)))
                 for i in range(m + 1, m + 3)), Fraction(0))
    h = power(3, m + 3)
    return core, core + after, core + after + Fraction(2, h * power(2, h))


def word(lower, upper):
    start = floor(16 * lower)
    require(start == floor(16 * upper), "unresolved two-digit word")
    return start % 16


def distance_to_word_boundary(value):
    scaled = 16 * value
    remainder = scaled - floor(scaled)
    return Fraction(min(remainder, 1 - remainder), 16)


def error_bits(value):
    exponent = value.denominator.bit_length() - value.numerator.bit_length()
    scale = power(2, exponent) if exponent >= 0 else Fraction(1, power(2, -exponent))
    if value * scale > 1:
        exponent -= 1
    return exponent


def compare_level(m, p):
    q = power(3, m)
    rows, values, bounds = approximants(q)
    three, atanh, wide, grouped, twelve = values
    lo, hi = atanh_bracket(max(2 * q + 79, 80 * ((3 * q + 119) // 120) + 81))
    core, slo, shi = core_bracket(m)
    normalized = three * power(3, 3 * q + m)
    require(lo < hi < three and three - lo < bounds[0], "negative three-node error")
    direct = [sum(parts) for parts in zip(*(tuple(a * t for t in log_terms(z, q)) for z, a in THREE))]
    for j, term in enumerate(direct, 1):
        require(term == Fraction(three_numerator(j), j * power(3, 3 * j)), "three-node term")
    require(sum(direct) == three, "three-node head")
    require(valuation(three.denominator, 3) == 3 * q + m, "three-node depth")
    require(valuation((three - core).denominator, 3) == 3 * q + m, "difference depth")
    require(valuation(three.denominator, 2) == q.bit_length() - 1, "three-node binary depth")
    require(valuation(atanh.denominator, 3) == q + m and atanh.denominator % 2, "atanh depth")
    require(valuation(wide.denominator, 3) == 2 * q - 1 and wide.denominator % 2, "wide atanh depth")
    if m >= 2:
        require(residue(normalized, power(3, m + 3)) == power(2, q + 1) % power(3, m + 3),
                "normalized congruence")
        require(valuation((normalized + 2).numerator, 3) == m + 1, "normalized depth")
        require(residue(normalized, power(3, m + 6))
                == residue(Fraction(power(2, q + 1))
                           + Fraction(power(3, m + 3) * three_numerator(q - 1), q - 1),
                           power(3, m + 6)), "next normalized digit block")
    else:
        require(residue(normalized - power(2, q + 1), 81) == 54, "minimal congruence failure")
    for recipe, value, bound in zip(rows, values, bounds):
        check_identity(recipe)
        require(max(abs(lo - value), abs(hi - value)) < bound, "independent error bracket")
        require(not lo <= value <= hi, "exact error sign")
        check_numerator(recipe, value, primes_to(max(p, 24, 2 * q)))
    require(grouped < lo <= hi < three, "grouped tail sign")
    require(sum(a * Fraction(j, power(2, k)) for k, j, h, a in TWELVE if h == 24) == 0,
            "twelve-node upper cancellation")

    last = min(2 * p - 2, 3 * q - 5)
    k_values = range(p + 1, last + 1, 2)
    if not k_values:
        return
    heads = taylor_heads(last)
    margins = [[] for _ in values]
    protected = []
    for k in k_values:
        scale = power(2, k)
        tag = pow(2, k - p, p)
        head = heads[k]
        difference = scale * three - head
        require(0 < difference < Fraction(1, k + 1) + scale * bounds[0], "real compensator")
        require(residue(p * difference, p) == -tag % p and residue(p * head, p) == tag,
                "opposite Taylor pole")
        require(valuation(difference.denominator, 3) == 3 * q + m, "compensator depth")
        require(residue(p * (head - scale * grouped), p) == 0, "grouped pole cancellation")
        require(residue(p * scale * atanh, p) == 0, "atanh pole absence")
        require(residue(p * scale * wide, p) == residue(Fraction(4 * tag, 3), p), "wide atanh pole")
        if p > 12 * ((3 * q + 119) // 120):
            require(residue(p * scale * twelve, p) == 0, "twelve-node pole absence")
        clock = word(scale * slo, scale * shi)
        require(clock == floor(16 * scale * core) % 16, "Stoneham word")
        ratio = normalized * Fraction(1, q * core)
        require(residue(ratio * (scale * q * core), 243) == residue(scale * normalized, 243),
                "dependent 3-adic coordinates")
        remainder = word(scale * (lo - shi), scale * (hi - slo))
        actual = word(scale * lo, scale * hi)
        require(actual in ((clock + remainder) % 16, (clock + remainder + 1) % 16),
                "carry reconstruction")
        if (clock + remainder) % 16 < 4:
            protected.append((k // 2, clock, remainder, actual))
        for i, (value, bound) in enumerate(zip(values, bounds)):
            signed = distance_to_word_boundary(scale * value) - scale * bound
            margins[i].append(signed)
            if signed > 0:
                require(actual == floor(16 * scale * value) % 16, "positive margin")
    print(f"q={q} p={p} shifts={len(k_values)} protected={len(protected)} first_n_u_v_w={protected[:1]}")
    names = ("three", "atanh", "wide", "grouped", "twelve")
    last_scale = power(2, last)
    for name, value, margin in zip(names, values, margins):
        profile = prime_profile(value, primes_to(max(p, 24, 2 * q)))
        two = profile.get(2, 0)
        odd = value.denominator // power(2, two)
        upper_error = last_scale * max(abs(lo - value), abs(hi - value))
        lower_error = last_scale * min(abs(lo - value), abs(hi - value))
        require(error_bits(upper_error) == error_bits(lower_error), "unresolved error exponent")
        minimum = min(margin)
        encoded_margin = "<-1" if minimum < -1 else floor(minimum * power(2, 32))
        print(f"  {name} error_bits={error_bits(upper_error)} "
              f"v2={two} left_v2={max(0, two-last)} v3={profile.get(3, 0)} "
              f"other_primes={len(profile.keys()-{2, 3})} odd_bits={odd.bit_length()} "
              f"safe={sum(v > 0 for v in margin)} min_margin_2^32={encoded_margin}")


def check_sharp_bound():
    low = Fraction(99, 40) + Fraction(13, 27 * 29) - Fraction(54, 25) * power(Fraction(2, 3), 28)
    for d in (4, 10, 82):
        upper = Fraction(99, 40) + Fraction(5, 9 * (d + 1))
        if d < 82:
            upper -= 2 * power(Fraction(2, 3), d)
        require(upper < low, "location of global sharp constant")
    require(low > Fraction(99, 40), "finite maximum above limit")
    require(Fraction(99, 40) + Fraction(5, 9 * 29) < Fraction(288, 115), "uniform replay bound")
    require(Fraction(13, 27) - 0 > 0 and Fraction(54, 25) == Fraction(2, 1 - Fraction(2, 27)),
            "kernel constants")
    print("sharp scaled constant attained at q=27 and last J_m shift; limiting coefficient=11/1280")


def avoider_bracket(last, irrational):
    if not irrational:
        return Fraction(2, 5), Fraction(2, 5)
    numerator = 0
    for j in range(1, last + 1):
        numerator = 16 * numerator + (9 if power(isqrt(j), 2) == j else 6)
    return Fraction(numerator, power(16, last)), Fraction(numerator + 1, power(16, last))


def verify_proxy(m, p, r, short, irrational):
    q = power(3, m)
    _, values, _ = approximants(q)
    next_three = prefix(tuple((z, a, 3 * q) for z, a in THREE))
    a, b, wide, g, multi = values
    values = (a, b, wide, g, next_three, multi) if short else (a, b, wide, g, next_three)
    start = p - 1
    stop = min(2 * r - 2, start + 2 * (q // 10)) if short else 2 * r - 2
    primes = primes_to(r)
    shared = [ell for ell in primes if (q // 20 < ell <= q // 4 if short else q // 10 < ell <= q)
              and all(v.denominator % ell == 0 and v.denominator % (ell * ell) for v in values)]
    modulus = prod(shared)
    require(modulus > 1, "nontrivial common grid")
    band = [ell for ell in primes if p <= ell <= r]
    lift = prod(band)
    xlo, xhi = atanh_bracket(q + 80)
    ylo, yhi = avoider_bracket(stop + 100, irrational)
    scale = power(2, start)
    c0 = floor(modulus * scale * (ylo - xhi))
    for step in range(8 * len(shared) + 1):
        c = c0 + step
        j = c * pow(scale * lift, -1, modulus) % modulus
        delta = Fraction(lift * j, modulus)
        if all((v + delta).denominator == v.denominator for v in values):
            break
    else:
        raise ArithmeticError("missing proxy")
    integer = scale * delta - Fraction(c, modulus)
    require(integer.denominator == 1, "initial integer phase")
    error_lo = scale * (xlo + delta - yhi) - integer
    error_hi = scale * (xhi + delta - ylo) - integer
    require(max(abs(error_lo), abs(error_hi)) * power(2, stop - start) < Fraction(1, 48),
            "rigid avoiding words")
    heads = taylor_heads(stop)
    core, slo, shi = core_bracket(m)
    d = 1
    shifts = 0
    for k, h in enumerate(heads):
        if k:
            d = lcm(d, k)
        if k < start:
            continue
        scaled_delta = power(2, k) * delta
        modified = h + scaled_delta
        require((d * modified).denominator == 1, "proxy Taylor lattice")
        if k > start:
            require(modified - 2 * (heads[k - 1] + power(2, k - 1) * delta) == Fraction(1, k),
                    "proxy Taylor recurrence")
        for ell in band:
            if ell <= k < 2 * ell:
                require(residue(d * modified, ell * ell) == residue(d * h, ell * ell), "lifted band")
        for value in values:
            require(power(2, k) * (value + delta) - modified == power(2, k) * value - h,
                    "preserved exact rational difference")
        if k % 2 or not any(ell < k < 2 * ell for ell in band):
            continue
        shifts += 1
        scale = power(2, k)
        total_word = word(scale * (xlo + delta), scale * (xhi + delta))
        require(total_word == word(scale * ylo, scale * yhi), "proxy agrees with avoider")
        clock = floor(16 * scale * core) % 16
        remainder = word(scale * (xlo + delta - shi), scale * (xhi + delta - slo))
        require((clock + remainder) % 16 >= 4, "no protected shift")
    require(shifts > 0, "nonempty proxy")
    z_delta = power(3, 3 * q + m) * delta
    require(z_delta.numerator % power(3, 3 * q + m) == 0, "unchanged normalized low digits")
    kind = "irrational" if irrational else "2/5"
    print(f"proxy={kind} p={p} r={r} heads={len(values)} grid_primes={len(shared)} "
          f"grid_bits={modulus.bit_length()} step={step} shifts={shifts} protected=0")


def main():
    audit(Path(__file__).read_text(encoding="utf-8"))
    for invalid in ("assert True", "a = 1 / 2", "a = 2 ** -1", "a = 0.25", "a = 2j", "import random"):
        try:
            audit(invalid)
        except ArithmeticError:
            continue
        raise ArithmeticError("AST mutation accepted")
    for recipe in MIXED:
        check_identity(tuple((z, a, 16) for z, a in recipe))
    check_sharp_bound()
    for m, p in ((1, 5), (2, 11), (3, 29), (4, 83), (5, 251), (6, 733), (7, 2731)):
        require(p in primes_to(p), "sample prime")
        compare_level(m, p)
    for irrational in (False, True):
        verify_proxy(5, 251, 257, False, irrational)
        verify_proxy(6, 733, 739, True, irrational)


if __name__ == "__main__":
    main()
