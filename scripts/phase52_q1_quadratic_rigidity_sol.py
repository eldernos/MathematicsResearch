"""Exact finite replay for the Phase 52 quadratic carry note."""

import ast
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def audit_source():
    source = ast.parse(Path(__file__).read_bytes())
    allowed = {"ast", "fractions", "math", "pathlib", "sys"}
    for node in ast.walk(source):
        require(not isinstance(node, (ast.Assert, ast.Div)), "prohibited syntax")
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), "inexact literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            require(node.func.id not in {"float", "complex", "eval", "exec"}, "audit call")
        if isinstance(node, ast.Import):
            require(all(alias.name in allowed for alias in node.names), "audit import")
        if isinstance(node, ast.ImportFrom):
            require(node.level == 0 and node.module in allowed, "audit from-import")


def polynomial(numerator, scale, linear, constant):
    return numerator * numerator + linear * numerator * scale + constant * scale * scale


def root_digits(length, linear):
    digits = [0]
    prefix = 0
    discriminant = linear * linear + 4
    for cut in range(1, length + 1):
        scale = 1 << cut
        boundary = 2 * prefix + 1
        digit = int(polynomial(boundary, scale, linear, -1) < 0)
        prefix = 2 * prefix + digit
        square_root = isqrt(discriminant * scale * scale)
        require(prefix == (square_root - linear * scale) // 2, "root prefix")
        require(polynomial(prefix, scale, linear, -1) < 0, "lower root bracket")
        require(polynomial(prefix + 1, scale, linear, -1) > 0, "upper root bracket")
        digits.append(digit)
    return digits


def prefixes(digits):
    packed = [0]
    for digit in digits[1:]:
        packed.append(2 * packed[-1] + digit)
    return packed


def pair_columns(digits):
    columns = [sum(digits[i] * digits[k - i] for i in range(1, k))
               for k in range(len(digits))]
    width = len(digits).bit_length()
    mask = (1 << width) - 1
    packed = sum(digit << (width * k) for k, digit in enumerate(digits))
    square = packed * packed
    for k, column in enumerate(columns):
        require(((square >> (width * k)) & mask) == column, "packed convolution")
    return columns


def carries(digits, columns, linear, constant):
    states = [-constant]
    for k in range(1, len(digits)):
        states.append(2 * states[-1] - columns[k] - linear * digits[k])
    return states


def diagonal(digits, k):
    return digits[k // 2] if k % 2 == 0 else 0


def check_two_scales(digits, columns, states, linear, constant):
    packed = prefixes(digits)
    upper_square = 0
    for k in range(1, (len(digits) - 1) // 2 + 1):
        scale = 1 << k
        prefix = packed[k]
        norm = polynomial(prefix, scale, linear, constant)
        block = packed[2 * k] - scale * prefix
        cross = sum(digits[i] * (block >> i) for i in range(1, k + 1))
        upper_square = 2 * upper_square + columns[k]
        lower_square = prefix * prefix - scale * upper_square
        require(lower_square >= 0, "lower square")
        require(lower_square == norm + scale * states[k], "cut k")
        require(states[2 * k] == -norm - linear * block - 2 * cross, "cut 2k")
        require(lower_square + linear * block + 2 * cross
                == scale * states[k] - states[2 * k], "linked cuts")
        if prefix:
            low_bit = prefix & -prefix
            valuation_square = low_bit * low_bit
            require((norm // valuation_square) % 2 == 1, "norm valuation")
            last_occupied = k + 1 - low_bit.bit_length()
            if last_occupied >= 3:
                require(norm % (8 * valuation_square) == valuation_square, "norm residue")
    return (len(digits) - 1) // 2


def check_reflection(digits, columns, states, reflected_columns, reflected_states, linear):
    count = 0
    require(reflected_states[0] - states[0] == -1 - linear, "initial reflection")
    for k in range(1, len(digits)):
        require(reflected_columns[k] == k - 1 - 2 * count + columns[k], "pair reflection")
        count += digits[k]
        require(reflected_states[k] - states[k] == k - 1 - 2 * count - linear,
                "carry reflection")
        require((states[k] - diagonal(digits, k) - linear * digits[k]) % 2 == 0,
                "carry parity")


def arctan_bounds(base):
    upper = sum(Fraction((-1) ** i, (2 * i + 1) * base ** (2 * i + 1))
                for i in range(15))
    return upper - Fraction(1, 31 * base ** 31), upper


def scheduled_positions(limit):
    low5, high5 = arctan_bounds(5)
    low239, high239 = arctan_bounds(239)
    low = 2 * low5 - Fraction(1, 2) * high239
    high = 2 * high5 - Fraction(1, 2) * low239
    modulus = 1
    next_factor = 2
    previous = 0
    for j in range(64, limit + 1):
        while (modulus * next_factor) ** 2 <= j:
            modulus *= next_factor
            next_factor += 1
        lower_position = (low * j * j) // 1
        require(lower_position == (high * j * j) // 1, "exact scheduled floor")
        position = lower_position + (j - lower_position) % modulus
        require(position - previous >= 2, "separated schedule")
        previous = position
        yield position


def relaxed_states(digits, genuine, prefix_cut, linear):
    states = genuine[:prefix_cut + 1]
    for k in range(prefix_cut + 1, len(digits)):
        parity = (diagonal(digits, k) + linear * digits[k]) % 2
        if k == prefix_cut + 1 or (linear == 2 and digits[k]):
            states.append(2 - parity)
        else:
            states.append(2 + parity)
    return states


def check_pulse(length):
    states = [2] + [1 << (offset + 1) for offset in range(1, length + 1)] + [2]
    columns = [2 * previous - state for previous, state in zip(states, states[1:])]
    peak = (1 << (length + 2)) - 2
    require(columns == [0] * length + [peak], "pulse shape")
    require(sum(column - 2 for column in columns) == peak - 2 * (length + 1),
            "pulse signed mass")
    require(sum((column - 2) ** 2 for column in columns) == 4 * length + (peak - 2) ** 2,
            "pulse squared mass")


def check_relaxation(digits, columns, genuine, linear, constant, prefix_cut, positions, limit):
    model_digits = digits[:prefix_cut + 1] + [0] * (limit - prefix_cut)
    for position in positions:
        if position <= limit:
            model_digits[position] = 1
    require(digits != model_digits[:len(digits)], "different root prefix after bridge")
    states = relaxed_states(model_digits, genuine, prefix_cut, linear)
    nonbaseline = set()
    for k in range(prefix_cut + 1, limit + 1):
        if model_digits[k] or diagonal(model_digits, k):
            nonbaseline.add(k)
    nonbaseline.update((prefix_cut + 1, prefix_cut + 2))

    # Insert local pulses in eight disjoint ordinary windows in one annulus.
    pulse_cuts = set()
    candidate = 4096
    for _ in range(8):
        while any(k in nonbaseline for k in range(candidate - 1, candidate + 4)):
            candidate += 1
        require(candidate + 4 < 8192, "finite pulse window")
        for offset in range(3):
            states[candidate + offset] = 1 << (offset + 2)
        pulse_cuts.update(range(candidate, candidate + 4))
        candidate += 5

    model_columns = [0] + [2 * states[k - 1] - states[k] - linear * model_digits[k]
                           for k in range(1, limit + 1)]
    require(model_columns[:prefix_cut + 1] == columns[:prefix_cut + 1], "genuine prefix pairs")
    reflected_digits = [0] + [1 - digit for digit in model_digits[1:]]
    reflected_columns = [0]
    count = 0
    for k in range(1, limit + 1):
        r = model_columns[k]
        reflected_r = k - 1 - 2 * count + r
        require(0 <= r <= count, "relaxed pair cap")
        require(0 <= reflected_r <= k - 1 - count, "reflected pair cap")
        require((r - diagonal(model_digits, k)) % 2 == 0, "relaxed pair parity")
        require((reflected_r - diagonal(reflected_digits, k)) % 2 == 0, "reflected pair parity")
        if (k > prefix_cut and k not in pulse_cuts and k - 1 not in nonbaseline
                and k not in nonbaseline):
            require(r == states[k] == 2, "ordinary column")
        reflected_columns.append(reflected_r)
        count += model_digits[k]
    reflected_states = carries(reflected_digits, reflected_columns, -2 - linear,
                               1 + linear + constant)
    check_reflection(model_digits, model_columns, states, reflected_columns, reflected_states, linear)

    # Unroll k steps directly and compare with the single global trajectory.
    for k in range(1, limit // 2 + 1):
        weighted = sum((model_columns[j] + linear * model_digits[j]) << (2 * k - j)
                       for j in range(k + 1, 2 * k + 1))
        require(states[2 * k] == (states[k] << k) - weighted, "relaxed linked recurrence")


def main():
    audit_source()
    root_limit = 512
    model_limit = 8192
    positions = tuple(scheduled_positions(160))
    linked_cases = 0
    for linear, cuts in ((2, (13, 36)), (1, (12, 26))):
        digits = root_digits(root_limit, linear)
        reflected = [0] + [1 - digit for digit in digits[1:]]
        columns = pair_columns(digits)
        reflected_columns = pair_columns(reflected)
        states = carries(digits, columns, linear, -1)
        reflected_states = carries(reflected, reflected_columns, -2 - linear, linear)
        check_reflection(digits, columns, states, reflected_columns, reflected_states, linear)
        for stream, pairs, trajectory, b, c, cut in (
            (digits, columns, states, linear, -1, cuts[0]),
            (reflected, reflected_columns, reflected_states, -2 - linear, linear, cuts[1]),
        ):
            linked_cases += check_two_scales(stream, pairs, trajectory, b, c)
            check_relaxation(stream, pairs, trajectory, b, c, cut, positions, model_limit)
    for length in range(1, 33):
        check_pulse(length)
    lines = (
        "AST audit passed",
        f"genuine digits through {root_limit} in four orientations",
        f"genuine two-scale checks: {linked_cases}",
        f"relaxed columns through {model_limit} in four orientations",
        f"relaxed linked recurrences: {4 * (model_limit // 2)}",
        "pulse lengths 1 through 32 checked",
    )
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
