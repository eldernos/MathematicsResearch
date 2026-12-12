"""Exact replay of Phase 57 C1. Run with python -I -B, optionally with -O."""

import ast
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit(source):
    forbidden = {"float", "complex", "assert"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Name) and node.id in forbidden:
            return False
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            return False
    return True


def audit_self():
    check(audit(Path(__file__).read_bytes()), "source AST")
    for probe in ("float(1)", "complex(0)", "1.5", "3j", "2/3", "assert 1",
                  "x.float", "x.complex", "x /= 2"):
        check(not audit(probe), "AST negative control")


def floor(value):
    return value.numerator // value.denominator


def certified_digit(lo, hi, factor):
    left = floor(factor * lo)
    right = -floor(-factor * hi) - 1
    check(lo < hi and left == right, "open interval crosses a digit boundary")
    return left % 4


def ternary_powers(stop):
    powers = []
    value = 3
    while value <= stop:
        powers.append(value)
        value *= 3
    return powers


def primes(stop):
    return [p for p in range(2, stop + 1)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def older_terms(i):
    return tuple(t for t in range(1, i.bit_length() - 1)
                 if (i - t) % (1 << (t + 1)) == 0)


def single(i):
    return i % 4 == 2 and not older_terms(i)


def positive_multiples_at_or_below(end, t):
    return max(0, (end - t) // (1 << (t + 1)))


def count_single(first, last):
    count = (last + 2) // 4 - (first + 1) // 4
    for t in range(2, last.bit_length(), 4):
        if single(t):
            count -= (positive_multiples_at_or_below(last, t)
                      - positive_multiples_at_or_below(first - 1, t))
    return count


def density_tests():
    cutoff = 150
    primitive = [i for i in range(2, cutoff + 1, 4) if single(i)]
    upper = F(1, 4) - sum(F(1, 1 << (t + 1)) for t in primitive)
    lower = upper - F(1, 1 << (cutoff + 1))
    check(lower > F(239, 2040), "strict sharpened union bound")
    for first, last in ((1, 2), (2, 2), (6, 6), (1, 16384), (256, 1040),
                        (131071, 150000), (1000000, 1048577),
                        ((1 << 80) - 17, (1 << 80) + 256)):
        good = 0
        for i in range(first, last + 1):
            if i % 4 == 2:
                offsets = older_terms(i)
                if offsets:
                    check(single(min(offsets)), "least surviving older index")
                else:
                    good += 1
        check(good == count_single(first, last), "exact interval endpoints")
        width = last - first + 1
        check(max(abs(good - width * v) for v in (lower, upper))
              <= 2 * last.bit_length() + 2, "interval discrepancy")
    print("density 2^64 lower units, primitive offsets through 150:",
          floor(lower * (1 << 64)), tuple(primitive))


def constants(precision):
    """Outward dyadic brackets for log(2) by atanh(1/3), and the core."""
    unit = 1 << precision
    log_lo, k, power = 0, 0, 3
    while power < 3 * unit:
        log_lo += (2 * unit) // ((2 * k + 1) * power)
        k += 1
        power *= 9
    # The omitted positive series is bounded by 9/(4*(2*k+1)*power).
    check(9 * unit < 4 * (2 * k + 1) * power, "atanh truncation")
    powers = ternary_powers(precision)
    core_lo = sum((unit >> p) // p for p in powers)
    return log_lo, log_lo + k + 1, core_lo, core_lo + len(powers) + 1


def head_rows(stop):
    powers = set(ternary_powers(stop))
    denominators, numerators, cores = [1], [0], [F(0)]
    for k in range(1, stop + 1):
        e = lcm(denominators[-1], k)
        a = 2 * (e // denominators[-1]) * numerators[-1]
        g = 2 * cores[-1]
        if k in powers:
            g += F(1, k)
        else:
            a += e // k
        denominators.append(e)
        numerators.append(a)
        cores.append(g)
    return denominators, numerators, cores


def direct_dyadic(i, e, a, deleted):
    tmod = 1 << (i.bit_length() - 1)
    direct = 0
    survivors = []
    for k in range(1, i + 1):
        k_term = (e // k) << (i - k)
        keep = k_term % tmod != 0
        check(keep == (i - k < (k & -k).bit_length() - 1), "term valuation")
        if k in deleted:
            check(not keep, "deleted odd term")
        else:
            direct += k_term
            if keep:
                survivors.append(i - k)
    check(direct == a and sorted(survivors) == [0, *older_terms(i)],
          "literal complete sum vs recurrence")


def prime_power_coordinates(i, e, a, deleted, odd_primes):
    tmod = e & -e
    odd = e // tmod
    primary_sum = F((a * pow(odd, -1, tmod)) % tmod, tmod)
    odd_sum = F(0)
    local_inverses = 0
    for p in odd_primes:
        if p > i:
            break
        block = p
        while block * p <= i:
            block *= p
        coefficient = 0
        for k in range(p, i + 1, p):
            if k not in deleted:
                fraction = F(block, k)
                coefficient += (pow(2, i - k, block) * fraction.numerator
                                * pow(fraction.denominator, -1, block))
        coordinate = coefficient % block
        check((a - (e // block) * coordinate) % block == 0, "primary pole sum")
        primary_sum += F(coordinate, block)
        u = (tmod * coordinate) % block
        odd_sum += F(u, block)
        local_inverses += u * pow(block, -1, tmod)
    check(primary_sum % 1 == F(a % e, e), "all primary coordinates")
    check(odd_sum % 1 == F(a % odd, odd), "least odd representative")
    check((local_inverses - floor(odd_sum)) % tmod
          == (a % odd) * pow(odd, -1, tmod) % tmod, "global odd CRT carry")


def literal_rows(stop, precision, brackets, rows):
    log_lo, log_hi, core_lo, core_hi = brackets
    es, nums, cores = rows
    deleted = set(ternary_powers(len(es)))
    odd_primes = primes(stop)[1:]
    samples = {6, 14, 16, 126, 134, 242, 246, 510, 998, 1000,
               2046, 4094, 4096, 4098, 8190, 8192, stop}
    changes, boundary_carries = [], 0
    packet_counts = {}
    predictor_pairs = Counter()
    previous = None
    for i in range(2, stop + 1, 2):
        e, a = es[i], nums[i]
        tmod = 1 << (i.bit_length() - 1)
        odd = e // tmod
        v = a % odd
        whole = a % e
        j = ((a % tmod - v) * pow(odd, -1, tmod)) % tmod
        check(whole == v + odd * j, "mixed radix reconstruction")
        if i <= 1000 or i in samples:
            direct_dyadic(i, e, a, deleted)
        if i in samples:
            prime_power_coordinates(i, e, a, deleted, odd_primes)
        good = single(i)
        if good:
            check(a % tmod == tmod // 2 and j == (
                tmod // 2 - v * pow(odd, -1, tmod)) % tmod, "single term CRT")
        if previous is not None:
            pt, pj, px = previous
            scale = 4 * (tmod // pt)
            inc = F(1, i) + (F(2, i - 1) if i - 1 not in deleted else 0)
            carry = scale * px + tmod * inc
            check(j == (scale * pj + floor(carry)) % tmod
                  and F(v, odd) == carry % 1, "successive least representative")
        previous = tmod, j, F(v, odd)
        unit = 1 << (precision - i)
        h = F(a, e) + cores[i]
        left = F(log_lo - core_hi, unit)
        right = F(log_hi - core_lo, unit)
        check(0 < F(log_lo, unit) - h < F(log_hi, unit) - h < F(1, i + 1),
              "signed Taylor tail")
        core_scale = F(core_lo, unit)
        # Early core cuts can have tails far below the precision grid.
        check(cores[i] < F(core_hi, unit), "positive core tail, compatible bracket")
        y = F(a, e)
        look = 24
        look_lo = F(nums[i + look], es[i + look] << look)
        look_hi = look_lo + F(1, (i + look + 1) << look)
        check(y < look_lo < left < right < look_hi and right - y < F(1, i + 1),
              "retained signed tail in independent lookahead bracket")
        digit = certified_digit(left, right, 4)
        check(digit == certified_digit(look_lo, look_hi, 4), "two corrected floors")
        target = floor(3 * cores[i + 2]) % 4
        check(target == certified_digit(core_scale, F(core_hi, unit), 12),
              "true fourth label")
        raw = 4 * whole // e
        if tmod >= 4:
            check(raw == 4 * j // tmod, "exact raw quarter")
            total = F(v, odd) + tmod * (left - y)
            upper = F(v, odd) + tmod * (right - y)
            near = (j + 1) % (tmod // 4) == 0
            if near:
                check(upper <= 1 or total >= 1, "signed boundary is decided")
            carry = near and total >= 1
            check(digit == (raw + carry) % 4, "single boundary strip")
            boundary_carries += carry
        if raw != digit and i <= 512:
            changes.append(i)
        if i >= 4:
            q = max(p for p in deleted if p <= i)
            stats = packet_counts.setdefault(q, [0] * 6)
            stats[0] += 1
            stats[1] += raw == target
            stats[2] += digit == target
            stats[3] += good
            stats[4] += good and raw == target
            stats[5] += good and digit == target
            if q == 2187 and good:
                predictor_pairs[(i // 2) % 16, digit, target] += 1
    check(changes == [14, 20, 28, 40, 420, 422, 424], "historical signed crossings")
    check(packet_counts[243][1:3] == [56, 56], "historical packet")
    print("literal even rows through, rows, signed crossings:", stop, stop // 2,
          boundary_carries)
    for q, stats in sorted(packet_counts.items()):
        if stats[0] == q:
            print("q, all/raw-hit/corrected-hit/single/single-raw/single-corrected:",
                  q, tuple(stats))
    # Maximize matches to the target minus disagreements with the true digit,
    # separately in each residue class. This exhausts all period-16 tables.
    best_difference = 0
    for r in range(16):
        gains = [sum(count * ((target == d) - (digit != d))
                     for (residue, digit, target), count in predictor_pairs.items()
                     if residue == r) for d in range(4)]
        best_difference += max(gains)
    check(sum(predictor_pairs.values()) == packet_counts[2187][3]
          and best_difference <= packet_counts[2187][5], "joint predictor inequality")


def translate_tests(precision, brackets, rows):
    es, nums, cores = rows
    for i in (6, 14, 16, 22, 126, 246):
        e = es[i]
        tmod = e & -e
        anchor = 9 * prod(p for p in primes(i) if p > 3)
        images = set()
        for k in range(tmod):
            eta = F(k * anchor, tmod)
            shift = e * eta
            check(shift.denominator == 1, "row lattice")
            images.add(eta % 1)
            check((shift.numerator % tmod == 0) == (eta.denominator == 1),
                  "one circle lift after dyadic test")
            check(((1 << ((tmod.bit_length() // 2) * 2)) * eta).denominator == 1,
                  "dyadic shift has expired")
        check(len(images) == tmod, "all earlier anchor classes")
        for s in range(tmod.bit_length() // 2 + 1):
            later_e = es[i + 2 * s]
            later_t = later_e & -later_e
            power = 1 << (2 * s)
            kept = [x for x in images if (power * later_e * x) % later_t == 0]
            check(len(kept) == gcd(tmod, power) and
                  all((power * x).denominator == 1 for x in kept),
                  "exact kernel at a later dyadic observation")
    start, end = 122, 183
    i = 2 * start
    q = 243
    common = es[i]
    for p in (2, 3, 5, 7):
        while common % p == 0:
            common //= p
    ps = primes(2 * end + 1)
    fresh = [p for p in ps if p >= i - 1 and p > 3]
    anchor = 9 * prod(fresh)
    log_lo, log_hi, core_lo, core_hi = brackets
    unit = 1 << (precision - i)
    nearest_lo = F(common * log_lo, unit) + F(1, 2)
    nearest_hi = F(common * log_hi, unit) + F(1, 2)
    nearest = floor(nearest_lo)
    check(nearest == floor(nearest_hi), "canonical BA-260 lift")
    z = anchor * ((-nearest * pow(anchor, -1, common)) % common)
    eta = F(z, common)
    delta = F(eta, 1 << i)
    check(eta.denominator > 1 and delta.numerator % 9 == 0, "physical BA-260 shift")
    vetoes = []
    for p in ps:
        if p <= 3:
            continue
        row = p + 1
        pp = p * p
        u = F(nums[row], es[row] << row)
        sigma = F(cores[p - 1], 1 << (p - 1))
        fermat = ((1 << (p - 1)) - 1) // p
        expected = F(1, 2) + p * (F(fermat, 2) + F(1, 4) - sigma)
        check((p * u - expected).numerator % pp == 0, "literal absolute anchor")
        passes = (p * (u + delta) - expected).numerator % pp == 0
        check(passes == (delta.numerator % p == 0), "translated absolute anchor")
        if p in fresh:
            check(passes, "fresh BA-260 anchor")
        elif not passes:
            vetoes.append(p)
    pole = next(p for p in ps if eta.denominator % p == 0)
    check(pole in vetoes and pole < i, "old denominator witness")
    counts = [0, 0, 0, 0]
    off_diagonal = Counter()
    for n in range(start, end + 1):
        row = 2 * n
        scale = 1 << (precision - row)
        moved = eta * (1 << (row - i))
        added = es[row] * moved
        tmod = es[row] & -es[row]
        check(added.denominator == 1 and added.numerator % tmod == 0,
              "BA-260 passes every dyadic observation")
        label = floor(3 * cores[row + 2]) % 4
        head = F(nums[row], es[row])
        lo, hi = F(log_lo - core_hi, scale), F(log_hi - core_lo, scale)
        counts[0] += floor(4 * (head + moved)) % 4 == label
        moved_digit = certified_digit(lo + moved, hi + moved, 4)
        counts[1] += moved_digit == label
        check(moved_digit == floor(-4 * cores[row]) % 4, "locked digit at literal core head")
        if single(row):
            off_diagonal[moved_digit, label] += 1
        counts[2] += certified_digit(lo, hi, 4) == label
        counts[3] += single(row)
    check((len(fresh), *counts[:2]) == (20, 0, 0) and counts[2] > 0
          and counts[3] == count_single(i, 2 * end), "translated vs literal packet")
    print("BA-260 fresh, veto-prime at pole, old vetoes, moved raw/corrected,"
          " literal corrected, single rows:", len(fresh), pole, len(vetoes), tuple(counts))
    check(all(a != b for a, b in off_diagonal) and sum(off_diagonal.values()) == counts[3],
          "BA-260 off-diagonal pairing")


def fourier_structure():
    cases = 0
    for exponent in range(2, 10):
        modulus = pow(3, exponent)
        ell = (exponent + 1) // 2
        length = pow(3, ell - 1)
        step = 3 * length
        residual = modulus // step
        for stride in (1, 2, 8, 128, 1 << 19):
            for multiplier in (1, 2, 7):
                block = pow(4, stride * length, modulus)
                c, remainder = divmod(block - 1, step)
                check(remainder == 0 and c % 3, "primitive linearized block")
                slopes = Counter()
                for r in range(length):
                    lead = multiplier * pow(4, stride * r, modulus)
                    slopes[(lead * c) % residual] += 1
                    for v in (0, 1, 2, residual - 1, residual + 1):
                        check(multiplier * pow(4, stride * (r + length * v), modulus)
                              % modulus == lead * (1 + c * step * v) % modulus,
                              "exact additive progression after splitting")
                check(len(slopes) == residual // 3 and max(slopes.values()) <= 3
                      and all(b % 3 for b in slopes), "unit-slope multiplicities")
                cases += 1
    print("ternary splitting tests (modulus, dyadic stride, additive unit):", cases)


def label_packets():
    for q in (27, 243, 2187, 19683, 59049):
        first = (q + 1) // 2
        powers = ternary_powers(q)
        modulus = q // 3
        a = sum((q // k) * pow(2, 2 * first - k, q) for k in powers) % q
        labels, good = [], []
        locked = Counter()
        for n in range(first, first + q):
            i = 2 * n
            label = 4 * (a % modulus) // modulus
            pred = (-4 * a // q) % 4
            twelfth = 12 * a // q
            check(a % 3 and (pred, label) == (3 - twelfth // 3, twelfth % 4)
                  and pred != label, "twelve off-diagonal cells")
            if (n - first) % 23 == 0 or n == first + q - 1:
                # Evaluate floor(3 G_{i+2}) from its individual terms modulo four.
                common = 3 * q
                numerator = sum((common // k) * pow(2, i + 2 - k, 4 * common)
                                for k in ternary_powers(i + 2))
                check(label == 3 * numerator // common % 4, "absolute fourth label")
            labels.append(label)
            good.append(single(i))
            if good[-1]:
                locked[pred, label] += 1
            a = 4 * a % q
        counts = [sum(g for g, b in zip(good, labels) if b == k) for k in range(4)]
        check(sum(counts) == count_single(2 * first, 2 * (first + q - 1)),
              "masked label population")
        # Exhaust the best and worst packet-dependent predictors of period 16.
        bins = [[0] * 4 for _ in range(16)]
        for s, (valid, label) in enumerate(zip(good, labels)):
            if valid:
                bins[(first + s) % 16][label] += 1
        extrema = sum(map(min, bins)), sum(map(max, bins))
        check(extrema[0] <= min(counts) <= max(counts) <= extrema[1],
              "periodic predictor envelope")
        print("q, single rows per label, period-16 predictor min/max:", q,
              tuple(counts), extrema)
        if q == 59049:
            check(len(locked) == 12 and sum(locked.values()) == sum(counts),
                  "all twelve predicted off-diagonal pairs observed")
            print("q, least/most frequent of twelve locked pairs:", q,
                  min(locked.values()), max(locked.values()))


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit_self()
    density_tests()
    stop = 8200
    precision = stop + 100
    brackets = constants(precision)
    rows = head_rows(stop + 24)
    literal_rows(stop, precision, brackets, rows)
    translate_tests(precision, brackets, rows)
    fourier_structure()
    label_packets()


if __name__ == "__main__":
    main()
