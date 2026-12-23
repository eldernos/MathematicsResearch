"""Exact finite controls for Phase 89 E. Run with Python in isolated mode."""

import sys
from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd, isqrt, lcm


class CertificateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise CertificateError(message)


def floor(value):
    return value.numerator // value.denominator


def certified_floor(lower, upper):
    require(lower <= upper, "reversed enclosure")
    result = floor(lower)
    require(result == floor(upper), "enclosure straddles an integer seam")
    return result


def overlap(first, second):
    lower = max(first[0], second[0])
    upper = min(first[1], second[1])
    require(lower < upper, "independent enclosures do not overlap")


def log_head(cut):
    numerator, denominator = 0, 1
    common = 1
    for n in range(1, cut + 1):
        common = lcm(common, n)
        divisor = n * 2**n
        next_denominator = 2**n * common
        numerator = next_denominator // denominator * numerator + next_denominator // divisor
        denominator = next_denominator
    return F(numerator, denominator)


def log_alt(cut):
    head = sum(F(2, (2*n + 1) * 3**(2*n + 1)) for n in range(cut))
    term = F(2, (2*cut + 1) * 3**(2*cut + 1))
    return head, head + term, head + F(9, 8) * term


def exp_head(cut):
    numerator = 1
    for n in range(1, cut + 1):
        numerator = n * numerator + 1
    return F(numerator, factorial(cut))


def exp_half_interval(cut):
    half = sum(F(1, 2**n * factorial(n)) for n in range(cut + 1))
    term = F(1, 2**(cut + 1) * factorial(cut + 1))
    return (half + term)**2, (half + 2 * term)**2


def atan_parts(q, cut):
    head = sum(F((-1)**n, (2*n + 1) * q**(2*n + 1)) for n in range(cut))
    term = F((-1)**cut, (2*cut + 1) * q**(2*cut + 1))
    return head, min(0, term), max(0, term)


def machin_parts(cut):
    head5, low5, high5 = atan_parts(5, cut)
    head239, low239, high239 = atan_parts(239, cut)
    return 16*head5 - 4*head239, 16*low5 - 4*high239, 16*high5 - 4*low239


def accuracy_cut(kind, limit):
    cut = 1
    if kind == "ln2":
        while 2**cut * (cut + 1) < limit:
            cut += 1
    elif kind == "e":
        while cut * factorial(cut) < limit:
            cut += 1
    elif kind == "pi":
        while (2*cut + 1) * 5**(2*cut + 1) < 20 * limit:
            cut += 1
    else:
        raise CertificateError("unknown series")
    return cut


def parts(kind, cut):
    if kind == "ln2":
        head = log_head(cut)
        direct = sum(F(1, n * 2**n) for n in range(1, cut + 1))
        require(head == direct, "ln2 numerator recurrence")
        return head, F(1, (cut + 1) * 2**(cut + 1)), F(1, (cut + 1) * 2**cut)
    if kind == "e":
        head = exp_head(cut)
        direct = sum(F(1, factorial(n)) for n in range(cut + 1))
        require(head == direct, "e numerator recurrence")
        return head, F(1, factorial(cut + 1)), F(1, cut * factorial(cut))
    return machin_parts(cut)


def independent_interval(kind):
    if kind == "ln2":
        return log_alt(64)[1:]
    if kind == "e":
        return exp_half_interval(64)
    # arctan(1/2) + arctan(1/3) = pi/4.
    h2, a2, b2 = atan_parts(2, 64)
    h3, a3, b3 = atan_parts(3, 64)
    return 4*(h2 + h3 + a2 + a3), 4*(h2 + h3 + b2 + b3)


def carry_rows(kind, base, places, guard):
    reference = independent_interval(kind)
    state = None
    digits = []
    carries = set()
    for s in range(places + 1):
        scale = base**s
        cut = accuracy_cut(kind, base**(s + guard))
        if state is not None:
            cut = max(cut, state[0])
        while True:
            head, low, high = parts(kind, cut)
            if floor(scale * (head + low)) == floor(scale * (head + high)):
                break
            cut += 1
            require(cut <= 128, "finite refinement budget exhausted")
        overlap((head + low, head + high), reference)
        require(scale * (high - low) <= F(1, base**guard), "accuracy-tracking width")
        scaled_head = scale * head
        residue = scaled_head - floor(scaled_head)
        carry = certified_floor(residue + scale * low, residue + scale * high)
        absolute_floor = floor(scaled_head) + carry
        carries.add(carry)
        require(absolute_floor == certified_floor(scale * reference[0], scale * reference[1]),
                "independent prefix")
        if state is not None:
            old_cut, old_head, old_residue, old_carry, old_absolute = state
            require(cut >= old_cut, "nonmonotone cut")
            jump = scale * (head - old_head)
            head_increment = floor(base * old_residue + jump)
            require(residue == base * old_residue + jump - head_increment, "head residue update")
            digit = head_increment + carry - base * old_carry
            require(digit == absolute_floor - base * old_absolute, "carry digit update")
            require(0 <= digit < base, "digit outside radix")
            digits.append(str(digit))
        state = cut, head, residue, carry, absolute_floor
    require(state is not None, "no carry states")
    print(f"{kind} base={base} places={places} guard={guard} final_cut={state[0]} "
          f"carry={','.join(map(str, sorted(carries)))} digits={''.join(digits)}")


def quadratic_rows(base, places):
    p2, r2, p5, r5, q = 1, 1, 1, 1, 1
    sqrt_digits, phi_digits = [], []
    for _ in range(places):
        q *= base
        d2 = max(d for d in range(base) if base**2*r2 - 2*base*p2*d - d*d >= 0)
        d5 = max(d for d in range(base)
                 if base**2*r5 - (2*base*p5 - q)*d - d*d >= 0)
        r2 = base**2*r2 - 2*base*p2*d2 - d2*d2
        r5 = base**2*r5 - (2*base*p5 - q)*d5 - d5*d5
        p2, p5 = base*p2 + d2, base*p5 + d5
        require(p2 == isqrt(2*q*q) and r2 == 2*q*q - p2*p2, "sqrt2 residual")
        require(p5 == (q + isqrt(5*q*q))//2 and r5 == q*q + q*p5 - p5*p5, "phi residual")
        require(0 < r2 <= 2*p2 and 0 < r5 <= 2*p5 - q, "residual range")
        sqrt_digits.append(str(d2))
        phi_digits.append(str(d5))
    print(f"quadratic base={base} places={places} sqrt2={''.join(sqrt_digits)} phi={''.join(phi_digits)}")


def valuation(value, prime):
    require(value > 0, "nonpositive valuation input")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def grid_controls():
    for cut, prime in ((8, 5), (16, 11), (32, 17), (64, 37)):
        scale = 2**cut
        den = log_head(cut).denominator
        require(cut//2 < prime < cut and all(prime % j for j in range(2, isqrt(prime)+1)),
                "invalid prime witness")
        require(valuation(den, 2) == cut + cut.bit_length() - 1 and den % prime == 0,
                "ln2 reduced denominator divisibility")
        gap = F(gcd(den, scale), den)
        require(gap < F(1, 2*(cut + 1)), "ln2 grid obstruction")
        print(f"ln2 grid cut={cut} prime={prime} v2={valuation(den, 2)}")
    for cut in (6, 36, 216):
        fac = factorial(cut)
        scale = 2**(fac.bit_length() - 1)
        den = exp_head(cut).denominator
        require(valuation(den, 3) == valuation(fac, 3), "e reduced denominator divisibility")
        gap = F(gcd(den, scale), den)
        require(gap < F(1, 2*(cut + 1)), "e grid obstruction")
        print(f"e grid cut={cut} scale_exponent={fac.bit_length() - 1} v3={valuation(den, 3)}")


def sparse_controls():
    positions = {2**j for j in range(11)}
    stream = ''.join('1' if n in positions else '0' for n in range(1, 1025))
    for k in range(1, 129):
        brute = {stream[i:i+k] for i in range(len(stream) - k + 1)}
        count = 1 + k + min(1, k - 1)
        count += sum(min(2**(j - 1), k - 2**j) for j in range(1, k.bit_length()) if 2**j < k)
        require(len(brute) == count, "sparse factor count")
    require(stream.count('1') == 11, "sparse support count")
    samples = [len({stream[i:i+k] for i in range(len(stream)-k+1)}) for k in (1, 2, 4, 8, 16, 128)]
    print(f"Kempner prefix={len(stream)} nonzero=11 factors_1_2_4_8_16_128={samples}")


def delay_controls():
    period = "00010111"
    length = 12
    limit = 2**length
    actual = []
    periodic = []
    for n in range(1, limit + 65):
        seen, residue = 0, 0
        for bit in format(n, 'b'):
            seen += 1
            residue = (2*residue + int(bit)) % len(period)
        actual.append(period[residue] if seen <= length else '0')
        periodic.append(period[n % len(period)])
    require(actual[:limit-1] == periodic[:limit-1], "delay prefix")
    require(actual[limit-1:] == ['0']*65 and '1' in periodic[limit-1:], "delay negative control")
    cycle = period + period[:2]
    require(Counter(cycle[i:i+3] for i in range(8)) ==
            Counter(f"{value:03b}" for value in range(8)), "invalid de Bruijn cycle")
    word_counts = Counter(''.join(actual[i:i+3]) for i in range(limit - 3))
    require(sum(word_counts.values()) == limit - 3 and
            max(word_counts.values()) - min(word_counts.values()) <= 1, "internal word balance")
    print(f"delay prefix={limit-1} internal_starts={limit-3} word_count_range="
          f"{min(word_counts.values())}..{max(word_counts.values())} zero_tail_checked=65")


def perturbation_controls():
    lower, upper = exp_half_interval(64)
    prefix = certified_floor(2**24 * (lower - 2), 2**24 * (upper - 2))
    splice = F(prefix, 2**24)
    offset = F(17, 256)
    require(floor(splice * 2**24) == prefix and floor((splice + offset/2**24) * 2**24) == prefix,
            "canonical splice prefix")
    require(floor(splice * 2**40) == prefix * 2**16, "splice zero tail")
    require(floor((splice + offset/2**24) * 2**32) % 256 == 17, "splice competing tail")
    m = 18
    head = exp_head(m)
    require(0 < lower - head and upper - head < F(1, m * factorial(m)), "near-zero translate")
    for n in (m-1, m, m+1):
        ratio = (F(2**n, 2**m * factorial(n))) / F(1, factorial(n))
        require(ratio == F(2**n, 2**m), "slow competing term ratio")
    require(certified_floor(F(0), F(1, 8)) == 0, "one-sided seam positive control")
    require(certified_floor(F(-1, 8), F(-1, 16)) == -1, "negative carry control")
    require(certified_floor(F(2), F(17, 8)) == 2, "multiple carry control")
    l_head = log_head(28)
    alt_head, alt_lo, alt_hi = log_alt(9)
    require(l_head != alt_head and F(1, 29*2**29) != alt_lo - alt_head, "log states were not distinct")
    overlap((l_head + F(1, 29*2**29), l_head + F(1, 29*2**28)), (alt_lo, alt_hi))
    q = 2**24
    require(certified_floor(q*(l_head + F(1, 29*2**29)), q*(l_head + F(1, 29*2**28))) ==
            certified_floor(q*alt_lo, q*alt_hi), "same-value log floors")
    print(f"controls splice_prefix={prefix:024b} near_zero_cut={m} competing_cut={m} "
          "signed_carries=-1,0,2 same_log_floor=24_bits")


def main(arguments):
    if arguments == ['--reject-seam']:
        certified_floor(F(-1, 8), F(0))
        raise CertificateError("negative control unexpectedly certified")
    require(not arguments, "unsupported argument")
    for base, places in ((2, 48), (3, 24), (10, 24)):
        for kind in ('ln2', 'e', 'pi'):
            carry_rows(kind, base, places, 8)
        quadratic_rows(base, places)
    for kind in ('ln2', 'e', 'pi'):
        carry_rows(kind, 2, 48, 0)
    grid_controls()
    sparse_controls()
    delay_controls()
    perturbation_controls()
    print("all finite controls passed")


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except CertificateError as failure:
        print(f"certificate error: {failure}", file=sys.stderr)
        sys.exit(1)
