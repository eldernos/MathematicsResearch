"""Replay the base-six pre-clearing digits and exact phase diagnostics."""

from collections import Counter
from math import gcd


REGRESSION = {
    625: (238, 38, 28),
    3125: (1204, 147, 140),
    15625: (6039, 353, 261),
    78125: (30216, 779, 450),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def first_shift(denominator, q):
    require(denominator > 1, "Expected a nontrivial denominator")
    lower, upper = 0, q
    require(6**upper >= denominator, "No pre-clearing start")
    while lower < upper:
        middle = (lower + upper) // 2
        if 6**middle >= denominator:
            upper = middle
        else:
            lower = middle + 1
    require(6 ** (lower - 1) < denominator <= 6**lower, "Wrong start")
    return lower


def remainder_digits(numerator, denominator, start, stop):
    remainder = (pow(6, start, denominator) * numerator) % denominator
    digits = []
    for _ in range(start, stop):
        digit, remainder = divmod(6 * remainder, denominator)
        digits.append(digit)
    return digits


def modular_floor_digits(numerator, denominator, start, stop):
    digits = []
    for block_start in range(start, stop, 512):
        width = min(512, stop - block_start)
        anchor = (numerator * pow(6, block_start, denominator)) % denominator
        word = (6**width * anchor) // denominator
        block = [0] * width
        for index in range(width - 1, -1, -1):
            word, block[index] = divmod(word, 6)
        require(word == 0, "Block word exceeded its width")
        digits.extend(block)
    return digits


def imbalance(digits):
    histogram = [0] * 6
    positive = (0, 0, 0)
    negative = (0, 0, 0)
    for prefix, digit in enumerate(digits, 1):
        histogram[digit] += 1
        for candidate, count in enumerate(histogram):
            error = 6 * count - prefix
            if error > positive[0]:
                positive = (error, prefix, candidate)
            if error < negative[0]:
                negative = (error, prefix, candidate)
    endpoint = tuple(6 * count - len(digits) for count in histogram)
    return tuple(histogram), positive, negative, endpoint


def joint_stats(table):
    rows = [sum(row) for row in table]
    columns = [sum(column) for column in zip(*table)]
    size = sum(rows)
    deviations = [
        size * table[i][j] - rows[i] * columns[j]
        for i in range(6)
        for j in range(6)
    ]
    uniform_deviations = [36 * cell - size for row in table for cell in row]
    return (
        f"product_TV={sum(map(abs, deviations))}/{2 * size**2}",
        f"uniform_TV={sum(map(abs, uniform_deviations))}/{72 * size}",
        f"max_product_cell={max(map(abs, deviations))}/{size**2}",
    )


def phase_diagnostics(numerator, previous, q, start, digits):
    old_q = q // 5
    power3 = 3 ** (q - start)
    modulus = q * power3
    two_power = 2**start
    two_mod3 = two_power % 3
    old = (previous * pow(6, start, old_q) * pow(pow(3, old_q, old_q), -1, old_q)) % old_q
    new = two_power % modulus
    new_q = (two_power * pow(power3, -1, q)) % q
    z = (numerator * new_q) % q
    t = (two_power * pow(q, -1, power3)) % power3
    crt_table = [[0] * 6 for _ in range(6)]
    layer_table = [[0] * 6 for _ in range(6)]
    crt_carries = Counter()
    layer_carries = Counter()
    short_v2 = Counter()
    short_mod5 = Counter()
    width = 8
    word = 0
    block_t = t
    for offset, digit in enumerate(digits):
        e = q - start - offset
        crt_total = z * power3 + q * t
        layer_total = 5 * old * power3 + new
        require(z == (5 * old + new_q) % q, "Layer projection differs")
        require(new == (new_q * power3 + q * t) % modulus, "New-layer CRT differs")
        require(crt_total % modulus == layer_total % modulus, "Phase lifts differ")
        require((6 * (crt_total % modulus)) // modulus == digit, "CRT digit differs")
        crt_table[6 * z // q][6 * t // power3] += 1
        layer_table[6 * old // old_q][6 * new // modulus] += 1
        crt_carries[crt_total // modulus] += 1
        layer_carries[layer_total // modulus] += 1
        require(t % 3 == two_mod3 * (q % 3) % 3, "Wrong low ternary digit")

        power3 //= 3
        modulus //= 3
        transient_digit, t = divmod(2 * t, power3)
        z = 6 * z % q
        new_q = 6 * new_q % q
        old = 6 * old % old_q
        new = 2 * new % modulus
        two_mod3 = 2 * two_mod3 % 3

        word = 6 * word + transient_digit
        if (offset + 1) % width == 0:
            require(t == 2**width * block_t - power3 * word, "Short-block carry differs")
            require(t % 2**width == -power3 * word % 2**width, "Short-block dyadic residue differs")
            require(t % 25 == (2**width * block_t - pow(3, e - 1, 25) * word) % 25,
                    "Short-block residue modulo 25 differs")
            if e - 1 >= 2:
                require((t - block_t) % 9 in (3, 6), "Wrong ternary difference valuation")
            if e > 1:
                low_bits = t % 2**width
                valuation = (low_bits & -low_bits).bit_length() - 1 if low_bits else width
                short_v2[valuation] += 1
                short_mod5[t % 5] += 1
            word = 0
            block_t = t

    require(t == 0, "The transient must vanish at clearance")
    return crt_table, layer_table, crt_carries, layer_carries, short_v2, short_mod5


def check_suffix(k, digits, width):
    suffix = digits[-width:]
    changes = sum(left != right for left, right in zip(suffix, suffix[1:]))
    minimum_runs = 1
    while 3**minimum_runs * (3 * k) < 3 * k + 2 * width:
        minimum_runs += 1
    require(changes + 1 >= minimum_runs, "Suffix run bound failed")
    histogram, _, _, endpoint = imbalance(suffix)
    return (width, histogram, max(map(abs, endpoint)), changes, minimum_runs - 1)


def lift_control(numerator, q, start, digits):
    e = q - start
    power3 = 3**e
    keep = e // 2
    grid = 3 ** (e - keep)
    width = first_shift(grid, e) - 1
    require(6**width <= grid < 6 ** (width + 1), "Wrong lift threshold")
    z = numerator * pow(6, start, q) * pow(pow(3, q, q), -1, q) % q
    t_low = pow(2, start, 3**keep) * pow(q, -1, 3**keep) % 3**keep
    denominator = q * power3
    spacing = q * 3**keep
    offset = (z * power3 + q * t_low) % spacing
    radix_power = 6**width
    balanced_word = 0
    for index in range(width):
        balanced_word = 6 * balanced_word + index % 6
    inverse = pow(pow(2, start, denominator), -1, denominator)
    for word in (0, radix_power - 1, balanced_word):
        # Move to the first lift at or above the cylinder's left endpoint.
        steps = (word * denominator - radix_power * offset + radix_power * spacing - 1)
        residue = offset + spacing * (steps // (radix_power * spacing))
        require(0 <= residue < denominator, "Lift missed the unit interval")
        require(radix_power * residue // denominator == word, "Lift missed its cylinder")
        reduced_numerator = residue * inverse % denominator
        require(gcd(reduced_numerator, denominator) == 1, "Lift lost a unit condition")
        require(reduced_numerator % q == numerator % q, "Lift changed the cleared orbit")
        require(reduced_numerator % 3**keep == numerator % 3**keep,
                "Lift changed prescribed ternary digits")
        shift = e - keep
        common_denominator = q * 3**keep
        common_residue = pow(2, shift, common_denominator) * residue % common_denominator
        actual_residue = numerator * pow(2, start + shift, common_denominator) % common_denominator
        require(common_residue == actual_residue, "Lift lost the actual terminal suffix")
    return keep, width, tuple(digits[:8])


def replay():
    q, numerator, previous = 5, 1, 0
    for k in range(1, 8):
        denominator = q * 3**q
        start = first_shift(denominator, q)
        require(2 * q * 6 ** (q + 1) < 5 * q * 3 ** (5 * q), "Tail guard failed")
        require(numerator % 3 == numerator % 5 == 1, "Numerator is not the claimed unit")
        digits = remainder_digits(numerator, denominator, start, q)
        require(digits == modular_floor_digits(numerator, denominator, start, q),
                f"Independent floor verification failed at q={q}")
        # Verify the maximal-run inequality 6^L <= q * 3^e and 3L < 3k + 2e on every run.
        idx = 0
        run_count = 0
        while idx < len(digits):
            j = idx + 1
            while j < len(digits) and digits[j] == digits[idx]:
                j += 1
            run_len = j - idx
            e_run = q - (start + idx)
            require(6**run_len <= q * 3**e_run, f"Run bound 6^L <= q*3^e failed at k={k}, idx={idx}")
            require(3 * run_len < 3 * k + 2 * e_run, f"Linear run bound failed at k={k}, idx={idx}")
            run_count += 1
            idx = j
        if k <= 5:
            next_q = 5 * q
            next_num = 1 + 5 * 3 ** (4 * q) * numerator
            next_den = next_q * 3**next_q
            require(digits == remainder_digits(next_num, next_den, start, q),
                    f"P_{{k+1}} digit agreement failed at k={k}")
        histogram, positive, negative, endpoint = imbalance(digits)
        peak = max(positive[0], -negative[0])
        endpoint_peak = max(map(abs, endpoint))
        if q in REGRESSION:
            require((len(digits), peak, endpoint_peak) == REGRESSION[q], f"Regression failed at q={q}")
        print(f"q={q} s={start} gap={len(digits)} 6I={peak} 6E={endpoint_peak}")
        print(f"  counts={histogram} peak+={positive} peak-={negative} endpoint={endpoint}")
        if q in REGRESSION:
            e = len(digits)
            quarter_prefixes = tuple(imbalance(digits[:r * e // 4])[3] for r in range(1, 5))
            print(f"  6*quarter-prefix-errors={quarter_prefixes}")
            for width in sorted({min(64, e), min(256, e), min(1024, e), e}):
                print(f"  suffix={check_suffix(k, digits, width)}")
            crt, layer, crt_carries, layer_carries, v2, mod5 = phase_diagnostics(
                numerator, previous, q, start, digits
            )
            print(f"  CRT {joint_stats(crt)} carries={sorted(crt_carries.items())}")
            print(f"  layer {joint_stats(layer)} carries={sorted(layer_carries.items())}")
            if k == 7:
                print(f"  CRT joint={crt}")
                print(f"  layer joint={layer}")
                print(f"  t width-8 capped-v2={sorted(v2.items())} mod5={sorted(mod5.items())}")
                print(f"  fixed-suffix lift control (kept ternary digits, width, true prefix)="
                      f"{lift_control(numerator, q, start, digits)}")
        if k < 7:
            previous, numerator = numerator, 1 + 5 * 3 ** (4 * q) * numerator
            q *= 5
    print("All exact guards, cross-checks and regressions passed.")


if __name__ == "__main__":
    replay()
