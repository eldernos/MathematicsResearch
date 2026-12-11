"""Exact finite checks for Phase 59 W1-D. All arithmetic uses int or Fraction."""

import ast
from bisect import bisect_right
from collections import deque
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


def check(condition, label, *data):
    if not condition:
        raise RuntimeError((label, *data))


def rejected_nodes(source):
    bad = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            bad.append(type(node).__name__)
        if isinstance(node, ast.Name) and node.id in {"float", "complex"}:
            bad.append(node.id)
        if isinstance(node, ast.Attribute) and node.attr in {"float", "complex"}:
            bad.append(node.attr)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(type(node.value).__name__)
    return bad


def digits(number, base):
    """Return the nonnegative integer's digits from least to most significant."""
    result = []
    while number:
        number, digit = divmod(number, base)
        result.append(digit)
    return result


def weight(number, base):
    return sum(digit != 0 for digit in digits(number, base))


def multiplier_weight(multiplier, base):
    return max(weight(multiplier * digit, base) for digit in range(1, base))


def carry_weight(multiplier, base):
    return max(weight(carry, base) for carry in range(multiplier))


def multiplication_trial(floor_at, base, multiplier, cuts):
    width = multiplier_weight(multiplier, base)
    tail_bound = carry_weight(multiplier, base)
    integer_part = floor_at(1)
    for cut in cuts:
        power = base**cut
        prefix = floor_at(power)
        product = floor_at(multiplier * power)
        carry = product - multiplier * prefix
        block = prefix - integer_part * power
        check(0 <= block < power and 0 <= carry < multiplier, "floor and carry", base, cut)
        input_count = weight(block, base)
        output_count = weight(product % power, base)
        check(output_count <= width * input_count + weight(carry, base) <=
              width * input_count + tail_bound, "weight bound", base, multiplier, cut)


def rational_trials():
    count = 0
    sharp = 0
    for base in range(2, 11):
        for multiplier in range(1, 36):
            for denominator in (1, 2, 3, 7, 11):
                for numerator in range(-14, 15):
                    value = Fraction(numerator, denominator)
                    multiplication_trial(lambda q: (q * value).__floor__(), base, multiplier, range(9))
                    count += 9
            # A prefix of zeros realizes every carry, including a maximizer.
            cut = len(digits(multiplier, base))
            power = base**cut
            for carry in range(multiplier):
                value = -3 + Fraction(2 * carry + 1, 2 * multiplier * power)
                floor_at = lambda q: (q * value).__floor__()
                check(floor_at(power) % power == 0, "zero input prefix", base, multiplier, carry)
                check(floor_at(multiplier * power) % power == carry, "carry attained", base, multiplier, carry)
                sharp += 1
    print(f"rational multiplication cuts={count} carry realizations={sharp}")


def root_floor(root, scale):
    """Floor scale*(offset + sign*sqrt(discriminant))/denominator."""
    offset, sign, discriminant, denominator = root
    radical = isqrt(discriminant * scale**2)
    check(radical**2 < discriminant * scale**2 < (radical + 1)**2,
          "strict radical bracket", scale, root)
    if sign < 0:
        radical = -radical - 1
    return (scale * offset + radical) // denominator


def radix_prefix(root, base, depth):
    value = root_floor(root, base**depth) % base**depth
    reversed_digits = digits(value, base)
    return [0] * (depth - len(reversed_digits)) + reversed_digits[::-1]


def coprime_part_of(a, base):
    while (common := gcd(a, base)) > 1:
        a //= common
    return a


def paired_trials():
    trials = 0
    negative_parts = 0
    delayed_prefixes = 0
    for a, linear, constant in ((1, 11, 29), (2, 0, -1), (3, 9, 1), (4, -27, 1),
                                (7, 0, -2), (9, 0, -2), (11, 5, -1), (15, 0, -7),
                                (22, 0, -3), (259, 1, -1)):
        disc = linear**2 - 4 * a * constant
        larger = (-linear, 1, disc, 2 * a)
        smaller = (-linear, -1, disc, 2 * a)
        reflected_smaller = (linear, 1, disc, 2 * a)
        for base in (2, 3, 4, 6, 10):
            coprime_part = coprime_part_of(a, base)
            for multiplier in sorted({a, 3 * a, coprime_part}):
                width = multiplier_weight(multiplier, base)
                carry = carry_weight(multiplier, base)
                n = 128
                x = radix_prefix(larger, base, n)
                z = radix_prefix(reflected_smaller, base, n)
                small = radix_prefix(smaller, base, n)
                check(all(d + e == base - 1 for d, e in zip(z, small)), "negative complement")
                t = next(j for j in range(n) if multiplier * base**j % a == 0 and
                         min(sum(d != 0 for d in x[:j]), sum(d != 0 for d in z[:j])) * width > carry)
                smaller_t = next(j for j in range(n) if multiplier * base**j % a == 0 and
                                 sum(d != 0 for d in x[:j]) * width > carry)
                delayed_prefixes += t > smaller_t
                scale = multiplier * base**t
                negative_parts += sum(root_floor(root, scale) < 0 for root in (larger, smaller))
                check(scale % a == 0 and scale * linear % a == 0 and
                      scale**2 * constant % a == 0, "integral trace and norm")
                for n in (0, 1, 2, 8, 17, 31, 63):
                    pair_counts = []
                    for root, stream in ((larger, x), (reflected_smaller, z)):
                        shifted = root_floor(root, base**(n + t)) % base**n
                        check(weight(shifted, base) == sum(d != 0 for d in stream[t:n + t]),
                              "shifted block identity", base, a, multiplier, n)
                        scaled = root_floor(root, scale * base**n) % base**n
                        scaled_count = weight(scaled, base)
                        left = width * sum(d != 0 for d in stream[:n + t])
                        margin = width * sum(d != 0 for d in stream[:t]) - carry
                        check(left >= scaled_count + margin and margin > 0,
                              "paid prefix", base, a, multiplier, n)
                        pair_counts.append(scaled_count)
                    check(pair_counts[0] == pair_counts[1], "common scaled cut", base, a, t, n)
                    trials += 1
            if coprime_part == 1:
                t = next(j for j in range(32) if base**j % a == 0)
                for root in (larger, reflected_smaller):
                    for n in (0, 1, 32):
                        full = root_floor(root, base**(n + t)) % base**(n + t)
                        shifted = full % base**n
                        head = (root_floor(root, base**t) % base**t)
                        check(full == head * base**n + shifted and
                              weight(full, base) == weight(head, base) + weight(shifted, base),
                              "localized direct shift", base, a, t, n)
    # An admissible multiplier need not clear a before multiplying the product.
    check(3 % 9 != 0 and (3**2 * -2) % 9 == 0, "trace-and-norm multiplier for 9X^2 - 2")
    check(negative_parts > 0 and delayed_prefixes > 0, "paired edge-case coverage")
    print(f"paired cuts={trials} negative scaled integer parts={negative_parts} "
          f"larger root alone chooses earlier t={delayed_prefixes}")


def binary_minimum(a):
    odd = a // (a & -a)
    if odd == 1:
        return 1, a
    powers = [1]
    residue = 2 % odd
    while residue != 1:
        powers.append(residue)
        residue = 2 * residue % odd
    queue = deque([(1, ())])
    seen = {1}
    while queue:
        residue, exponents = queue.popleft()
        if residue == 0:
            # Separate the exponents while preserving their residues modulo the order.
            period = len(powers)
            odd_witness = 1 + sum(1 << (exponent + period * j)
                                  for j, exponent in enumerate(exponents, 1))
            return len(exponents) + 1, (a & -a) * odd_witness
        for exponent, power in enumerate(powers):
            following = (residue + power) % odd
            if following not in seen:
                seen.add(following)
                queue.append((following, (*exponents, exponent)))
    raise RuntimeError(("unreachable residue", a))


def radix_witness_under_cap(base, modulus, cap):
    products = tuple(range(1, base))
    zero = (0,) * (base - 1)
    initial = (0, 1 % modulus, zero, zero)
    queue = deque([(initial, 0, 1)])
    seen = {initial}
    while queue:
        (residue, power, carries, counts), value, place = queue.popleft()
        if value and residue == 0 and all(
                count + weight(carry, base) <= cap for carry, count in zip(carries, counts)):
            return value
        for digit in range(1 if value == 0 else 0, base):
            output = tuple(divmod(carry + factor * digit, base)
                           for carry, factor in zip(carries, products))
            next_counts = tuple(count + (out_digit != 0) for count, (_, out_digit) in zip(counts, output))
            if max(next_counts) > cap:
                continue
            state = ((residue + digit * power) % modulus, power * base % modulus,
                     tuple(carry for carry, _ in output), next_counts)
            if state not in seen:
                seen.add(state)
                queue.append((state, value + digit * place, place * base))
    return None


def multiplier_trials():
    expected = {3: 2, 5: 2, 7: 3, 9: 2, 11: 2, 13: 2, 15: 4,
                17: 2, 19: 2, 22: 2, 37: 2, 63: 6, 259: 3}
    samples = []
    for a in range(1, 300):
        optimum, witness = binary_minimum(a)
        check(witness % a == 0 and witness.bit_count() == optimum, "optimal witness", a)
        check(optimum <= a.bit_count(), "baseline admissible multiplier", a)
        check(all((k * a).bit_count() >= optimum for k in range(1, 257)), "direct finite scan", a)
        if a in expected:
            check(optimum == expected[a], "binary minimum example", a)
            samples.append(f"{a}:{a.bit_count()}->{optimum}")
    print("binary exact minima a=1..299 " + " ".join(samples))
    for base, cases in ((3, range(1, 41)), (4, range(1, 25)), (6, (7,)), (10, (9, 11, 37, 99))):
        improvements = []
        for a in cases:
            before = multiplier_weight(a, base)
            modulus = coprime_part_of(a, base)
            after, witness = next((cap, m) for cap in range(1, before + 1)
                                  if (m := radix_witness_under_cap(base, modulus, cap)) is not None)
            while witness % a:
                witness *= base
            check(multiplier_weight(witness, base) == after, "all-radix minimum witness", base, a)
            check(all(multiplier_weight(k * a, base) >= after for k in range(1, 65)),
                  "radix direct finite scan", base, a)
            if after < before:
                improvements.append(f"{a}:{before}->{after} via {witness}")
        print(f"base={base} exact minima cases={len(cases)} improvements={improvements}")


def pair_columns(stream, limit):
    support = [position for position, digit in enumerate(stream, 1) if digit]
    coefficients = [0] * (limit + 1)
    for i in support:
        for j in support:
            if j > i or i + j > limit:
                break
            coefficients[i + j] += (1 if i == j else 2) * stream[i - 1] * stream[j - 1]
    return support, coefficients


def signed_carries(base, stream, linear, constant, limit):
    support, columns = pair_columns(stream, limit)
    carries = [-constant]
    for index in range(1, limit + 1):
        carries.append(base * carries[-1] - columns[index] - linear * stream[index - 1])
    return support, columns, carries


def opposite_trial(label, root, base, linear, constant, limit):
    extra = 24
    stream = radix_prefix(root, base, limit + extra)
    support, columns, carries = signed_carries(base, stream, linear, constant, limit + extra)
    guard = next(g for g in range(1, 32) if base**g >= base * abs(linear))
    check(support[-1] > limit, "lookahead includes next digit", label, base)
    gap_budget = support[0]
    pair_budget = support[0]
    pair_positions = [i for i, coefficient in enumerate(columns) if coefficient]
    previous = 0
    checked = 0
    for start, end in zip(support, support[1:]):
        if start > limit:
            break
        target = end - start - guard
        index = bisect_right(support, target)
        predecessor = support[index - 1] if index else 0
        bad_start = start + predecessor
        gap_budget += max(0, min(end, limit + 1) - bad_start)
        column_index = bisect_right(pair_positions, end - guard)
        last_column = pair_positions[column_index - 1] if column_index else 0
        pair_start = max(start, last_column)
        pair_budget += max(0, min(end, limit + 1) - pair_start)
        check(all(carries[index] > 0 for index in range(start, min(bad_start, limit + 1))),
              "gap positivity", label, base, start, end)
        check(pair_start >= bad_start and
              all(carries[index] > 0 for index in range(start, min(pair_start, limit + 1))),
              "pair-column positivity", label, base, start, end)
        check(all(carries[index] >= 0 for index in range(start, min(end - guard, limit + 1))),
              "negative confined to end", label, base, start, end)
        check(start >= previous, "ordered gaps", start, end)
        previous = end
        checked += 1
    zeros = [i for i in range(limit + 1) if carries[i] == 0]
    negative = [i for i in range(limit + 1) if carries[i] < 0]
    check(len(zeros) + len(negative) <= pair_budget <= gap_budget, "aggregate gap charge", label, base)
    longest = run = 0
    for carry in carries[:limit + 1]:
        run = run + 1 if carry == 0 else 0
        longest = max(longest, run)
    # Check the signed real tail with a rational interval and the actual finite columns.
    for cut in sorted({0, 1, 2, limit, *range(0, limit + 1, 97), *zeros, *negative}):
        prefix = Fraction(root_floor(root, base**cut), base**cut)
        approximation = Fraction(root_floor(root, base**(cut + extra)), base**(cut + extra))
        remainder = approximation - prefix
        weighted = sum(Fraction(columns[j], base**(j - cut)) for j in range(cut + 1, cut + extra + 1))
        count = sum(d != 0 for d in stream[:cut + extra])
        tail_bound = Fraction((base - 1) * count + base, base**extra)
        linear_bound = Fraction(abs(linear), base**extra)
        low = weighted + linear * (base**cut * remainder) - linear_bound
        high = weighted + linear * (base**cut * remainder) + tail_bound + linear_bound
        check(low <= carries[cut] <= high, "signed tail bracket", label, base, cut)
    print(f"{label} base={base} N={limit} occupied={sum(j <= limit for j in support)} "
          f"gaps={checked} zeros={len(zeros)} first_zeros={zeros[:12]} "
          f"negative={len(negative)} first_negative={negative[:12]} longest_zero_run={longest} "
          f"pair_budget={pair_budget} gap_budget={gap_budget}")


def opposite_trials():
    for label, root, linear, constant in (("sqrt2", (4, -1, 8, 2), -4, 2),
                                          ("phi", (3, -1, 5, 2), -3, 1)):
        for base, limit in ((2, 4096), (3, 1024), (10, 1024)):
            opposite_trial(label, root, base, linear, constant, limit)
        for p in range(3, 257):
            q = 2**p
            numerator = 2 * q - root_floor(root, q)
            digit = root_floor(root, q) % 2
            if digit:
                norm = (numerator**2 - 2 * q**2 if label == "sqrt2" else
                        numerator**2 - q * numerator - q**2)
                check(norm > 0 and norm % 8 == 1, "odd upper-cut norm", label, p)
    control_cuts = 0
    for base in (2, 3, 4, 10):
        for m in range(2, 13):
            power = base**m
            root = (power, -1, power**2 - 4, 2)
            stream = radix_prefix(root, base, 2 * m - 1)
            _, _, carries = signed_carries(base, stream, -power, 1, 2 * m - 1)
            check(stream == [0] * (m - 1) + [1] + [0] * (m - 1), "varying-root prefix", base, m)
            check(carries[m:] == [0] * m, "varying-root zero carries", base, m)
            control_cuts += m
    print(f"varying-root controls=44 zero cuts={control_cuts}")


def synthetic_gap_controls():
    budgets = []
    for j in (4, 8, 16, 32):
        p = 2**(j * j)
        length = p // j
        hole = length // j
        # The deleted integer interval has no square or other occupied position.
        end = p + length
        predecessor = length - hole
        target = length - 3
        check(predecessor <= target <= length and p + predecessor < end,
              "synthetic gap budget endpoints", j)
        budget = end - (p + predecessor)
        check(budget == hole and budget**5 > end**3, "synthetic budget beats three-fifths", j)
        budgets.append(j)
    print(f"synthetic gap budget controls j={budgets}")


def main():
    check(not rejected_nodes(Path(__file__).read_bytes()), "self AST audit")
    check(len(rejected_nodes("float(0)\ncomplex(0)\n1.0\n1j\n1 / 2\nassert True")) == 6,
          "AST negative controls")
    print("AST audit passes with six negative controls")
    rational_trials()
    paired_trials()
    multiplier_trials()
    opposite_trials()
    synthetic_gap_controls()
    print("PASS exact finite checks")


if __name__ == "__main__":
    main()
