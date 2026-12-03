"""Replay finite witnesses from notes/phase44/w1-arithmetic-balance-sol.md."""

from fractions import Fraction
from math import factorial, isqrt


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def frac(value):
    return value - value // 1


def floor_on_interval(lower, upper):
    check(lower <= upper and lower // 1 == upper // 1, (lower, upper))
    return lower // 1


def orbit(value, radix, length):
    state = frac(value)
    states = [state]
    digits = []
    for _ in range(length):
        scaled = radix * state
        digits.append(scaled // 1)
        state = frac(scaled)
        states.append(state)
    return states, digits


def check_balance():
    for radix in range(2, 9):
        for value in (Fraction(0), Fraction(1, radix), Fraction(11, 63), Fraction(-5, 17)):
            states, digits = orbit(value, radix, 25)
            for start in range(5):
                for end in range(start + 1, 26):
                    check(
                        sum(digits[start:end])
                        == (radix - 1) * sum(states[start:end]) + states[start] - states[end],
                        "telescoping on a window",
                    )
        if radix > 2:
            states, digits = orbit(Fraction(1, radix + 1), radix, 10)
            check(set(digits) == {0, radix - 1} and sum(states[:-1]) == 5, "higher radix")

    states, digits = orbit(Fraction(11, 63), 2, 6)
    check(digits == [0, 0, 1, 0, 1, 1] and sum(states[:-1]) == 3, "balanced period")
    check(not set(states).intersection(1 - state for state in states), "no reflection")
    pairs = [(0, 4), (1, 5)]
    unmatched = 6 - 2 * len(pairs)
    state_error = sum(abs(states[i] + states[j] - 1) for i, j in pairs)
    digit_error = sum(digits[i] == digits[j] for i, j in pairs)
    check(abs(sum(digits) - 3) <= state_error + Fraction(unmatched, 2), "state pairs")
    check(abs(sum(digits) - 3) <= digit_error + Fraction(unmatched, 2), "digit pairs")
    groups = [(0, 1, 2), (3, 4, 5)]
    group_error = sum(abs(sum(states[i] for i in group) - Fraction(len(group), 2))
                      for group in groups)
    check(abs(sum(states[:-1]) - 3) <= group_error, "state group budget")
    sharp_digits, sharp_pairs = [1, 1, 1, 0, 1], [(0, 1), (3, 4)]
    errors = sum(sharp_digits[i] == sharp_digits[j] for i, j in sharp_pairs)
    check(
        abs(sum(sharp_digits) - Fraction(5, 2)) == errors + Fraction(1, 2),
        "sharp digit-pair bound",
    )


def taylor_bracket(n, terms, complement=False):
    def coefficient(index):
        return index * (index + 1) if complement else index

    lower = sum(Fraction(1, (1 << j) * coefficient(n + j)) for j in range(1, terms + 1))
    return lower, lower + Fraction(1, (1 << terms) * coefficient(n + terms + 1))


def wrap_pair(r, s, t, v):
    """Check a finite wrap instance, including the strict joint threshold."""
    delta = t + v
    check(0 < t and 0 < v and delta <= 1 and (r + s + delta) % 1 == 0, "wrap inputs")
    c_plus, c_minus = (r + t) // 1, (s + v) // 1
    u = r + t - c_plus
    check(0 < u < 1, "non-boundary orbit")
    check(s + v - c_minus == 1 - u, "opposite orbit")
    check(c_plus == (u < t) and c_minus == (1 - u < v), "wrap threshold equivalence")
    check(r + s == 1 - delta + (r > 1 - delta), "rational state-sum formula")
    check(c_plus + c_minus == (r > 1 - delta), "strict joint wrap test")
    return c_plus, c_minus


def decode_wraps(carries):
    # Walking backwards labels each run of 1s by the next 0 or 2.
    flag = None
    decoded = []
    for carry in reversed(carries):
        check(carry in (0, 1, 2), "carry alphabet")
        if carry != 1:
            flag = int(carry == 2)
        decoded.append(flag)
    return decoded[::-1]


def check_episodes(flags_plus, flags_minus, digits, prefix, starts_at):
    starts = [[], []]
    for side, flags in enumerate((flags_plus, flags_minus)):
        for n in range(1, prefix + 1):
            if flags[n]:
                check(digits[n] == side, ("wrap digit", n, side))
                if n > 1 and digits[n - 1] == side:
                    check(flags[n - 1], ("wrap is a run prefix", n, side))
                if n == 1 or not flags[n - 1]:
                    starts[side].append(n)
    for start in starts_at:
        h = (start + 1).bit_length() - 1
        charged = set()
        for side, positions in enumerate(starts):
            size = h * (side + 1)
            for n in positions:
                if n >= start:
                    interval = range(n, n + size)
                    check(len(digits) >= n + size, "episode lookahead")
                    check(all(digits[i] == side for i in interval), ("charged run", n, side))
                    check(charged.isdisjoint(interval), "disjoint charged intervals")
                    charged.update(interval)
        weight = len(starts[0]) + 2 * len(starts[1])
        check(weight * h <= 2 * (start - 1) * h + prefix + 2 * h, "episode bound")
    return starts


def check_logarithm():
    prefix, horizon, terms = 512, 576, 640
    lower, upper = taylor_bracket(0, terms)
    lower_y, upper_y = taylor_bracket(0, terms, complement=True)
    check(lower + lower_y < 1 < upper + upper_y, "independent log enclosures")
    check(lower <= 1 - lower_y and 1 - upper_y <= upper, "consistent enclosures")

    heads_x, heads_y = [Fraction(0)], [Fraction(0)]
    floors_x, floors_y = [], []
    wraps_plus, wraps_minus = [], []
    tails_x = []
    marked = []
    for n in range(horizon + 1):
        if n:
            heads_x.append(2 * heads_x[-1] + Fraction(1, n))
            heads_y.append(2 * heads_y[-1] + Fraction(1, n * (n + 1)))
        scale = 1 << n
        rx, ry = heads_x[n], heads_y[n]
        delta = Fraction(1, n + 1)
        check(rx + ry + delta == scale, ("complement head", n))
        fx = floor_on_interval(scale * lower, scale * upper)
        fy = floor_on_interval(scale * lower_y, scale * upper_y)
        floors_x.append(fx)
        floors_y.append(fy)
        check(fx + fy == scale - 1, ("prefix reflection", n))

        t_low, t_high = scale * lower - rx, scale * upper - rx
        v_low, v_high = scale * lower_y - ry, scale * upper_y - ry
        check(Fraction(1, n + 2) < t_low <= t_high < delta, ("positive tail", n))
        check(0 < v_low <= v_high < Fraction(1, (n + 1) * (n + 2)), ("dual tail", n))
        if n < 64:
            check(taylor_bracket(n, 16)[0] <= t_low <= t_high <= taylor_bracket(n, 16)[1],
                  ("log local tail enclosure", n))
            check(taylor_bracket(n, 16, True)[0] <= v_low <= v_high <= taylor_bracket(n, 16, True)[1],
                  ("dual local tail enclosure", n))
        if n:
            check(t_low == 2 * tails_x[-1] - Fraction(1, n), ("tail recurrence", n))
            check(t_low < tails_x[-1], ("decreasing tail", n))
        tails_x.append(t_low)

        c_plus, c_minus = wrap_pair(frac(rx), frac(ry), t_low, delta - t_low)
        check(c_plus == fx - rx // 1 and c_minus == fy - ry // 1, ("actual wraps", n))
        wraps_plus.append(c_plus)
        wraps_minus.append(c_minus)
        marked.append(frac(rx) > 1 - delta)

    digits = [b - 2 * a for a, b in zip(floors_x, floors_x[1:])]
    digits_y = [b - 2 * a for a, b in zip(floors_y, floors_y[1:])]
    check(all(a + b == 1 for a, b in zip(digits, digits_y)), "opposite log digits")
    carries = []
    for n in range(1, horizon):
        carry = heads_x[n + 1] // 1 - 2 * (heads_x[n] // 1)
        check(carry == (2 * frac(heads_x[n]) + Fraction(1, n + 1)) // 1, ("rational carry", n))
        check(carry == digits[n] + 2 * wraps_plus[n] - wraps_plus[n + 1], ("carry identity", n))
        check((carry == 2) == (wraps_plus[n] == 1 and wraps_plus[n + 1] == 0), ("carry exit", n))
        carries.append(carry)
    decoded = decode_wraps(carries)
    check(decoded[:prefix] == wraps_plus[1:prefix + 1], "decode log carry runs")
    starts, _ = check_episodes(wraps_plus, wraps_minus, digits, prefix, (1, 16, 64, 256, prefix))
    run_ones = sum(carry == 1 and flag == 0 for carry, flag in zip(carries[:prefix], decoded))
    entries = sum(a == 0 and b == 1 for a, b in zip(wraps_plus[1:prefix + 1], wraps_plus[2:prefix + 2]))
    check(run_ones + entries == sum(digits[1:prefix + 1]), "digit count from rational carries")
    check(carries[:prefix].count(2) <= len(starts), "sparse exits")

    state_sum = Fraction(0)
    rational_sum = Fraction(0)
    tail_bound_sum = Fraction(0)
    log_wraps = joint_wraps = digit_mass = 0
    for n in range(1, prefix + 1):
        state_sum += (1 << n) * lower - floors_x[n]
        rational_sum += frac(heads_x[n])
        tail_bound_sum += Fraction(1, n + 1)
        log_wraps += wraps_plus[n]
        joint_wraps += marked[n]
        digit_mass += digits[n]
        check(rational_sum - joint_wraps <= state_sum <= rational_sum + tail_bound_sum,
              ("rational state sandwich", n))
        check(state_sum == rational_sum - log_wraps + sum(tails_x[1:n + 1]), ("signed state sum", n))
        check(
            digit_mass == state_sum + frac(2 * lower) - frac((1 << (n + 1)) * lower),
            ("log endpoint identity", n),
        )

    # Synthetic rows exercise both directions and exact equality at the joint threshold.
    t, v = Fraction(2, 10), Fraction(1, 10)
    for r, expected in ((Fraction(7, 10), (0, 0)), (Fraction(17, 20), (1, 0)),
                        (Fraction(3, 4), (0, 1))):
        check(wrap_pair(r, frac(-r - t - v), t, v) == expected, "joint threshold edge")
    check(decode_wraps([1, 1, 2, 0, 1, 0, 1]) == [1, 1, 1, 0, 0, 0, None],
          "terminal run uncertainty")
    print("Finite certificate: log Taylor heads, two wraps and carry runs through time", prefix)
    print(f"  {sum(digits[:prefix])}/{prefix} prefix ones; wraps at {log_wraps} log times"
          f" and {joint_wraps - log_wraps} complement times in 1..{prefix}")


def check_wrap_duration_example():
    word = "".join("0" * k + "1" * k for k in range(1, 41))
    value = Fraction(3 * int(word, 2) + 1, 3 * (1 << len(word)))
    states, digits = orbit(value, 2, len(word))
    check(digits == [int(digit) for digit in word], "sample of growing runs")
    flags_plus, flags_minus = [], []
    for n, state in enumerate(states):
        t_low, t_high = taylor_bracket(n, 18)
        delta = Fraction(1, n + 1)
        v_low, v_high = delta - t_high, delta - t_low
        plus = floor_on_interval(state - t_high, state - t_low)
        minus = floor_on_interval(1 - state - v_high, 1 - state - v_low)
        flags_plus.append(-plus)
        flags_minus.append(-minus)
    prefix = len(word) - 32
    check_episodes(flags_plus, flags_minus, digits, prefix, (1, 128, 512))
    h = (prefix + 1).bit_length()
    for n in range(1, prefix + 1):
        if not any(digits[n:n + h]):
            check(flags_plus[n] == 1, ("long zero run wraps", n))
    check(sum(flags_plus[1:prefix + 1]) > Fraction(prefix, 4), "many wrapped times")
    print("Finite certificate: short circle error with many wrapped times")


def check_modular_cycle(numerator, modulus, h):
    check(modulus % 2 == 1 and numerator % modulus != 0, "valid modular phase")
    check(pow(2, h, modulus) == modulus - 1, "half-turn congruence")
    residues = [numerator * pow(2, j, modulus) % modulus for j in range(2 * h)]
    for j, residue in enumerate(residues):
        partner = (j + h) % (2 * h)
        check((partner + h) % (2 * h) == j and partner != j, "involution")
        check(residue + residues[partner] == modulus, "residue reflection")
        check(2 * residue // modulus + 2 * residues[partner] // modulus == 1, "digit pairing")


def check_modular_obstruction():
    for k in range(1, 6):
        for numerator in (1, 2, 3**k - 1):
            check_modular_cycle(numerator, 3**k, 3 ** (k - 1))
    for h in range(1, 10):
        check_modular_cycle(1, (1 << h) + 1, h)
    check(all(pow(2, h, 15) != 14 for h in range(4)) and pow(2, 4, 15) == 1,
          "incompatible composite half-turn")

    head = [Fraction(0)]
    for n in range(1, 270):
        head.append(2 * head[-1] + Fraction(1, n))
    cases = set()
    for p in range(5, 130):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        for n in range(p, 2 * p):
            for h in range(1, 5):
                if p <= 4 + 5 * (1 << h):
                    continue
                second_multiple = 2 * p <= n + h
                cases.add(second_multiple)
                total = head[n] + head[n + h]
                reduced = 4 * p * total
                check(total.denominator % p == 0 and reduced.denominator % p != 0,
                      ("prime obstruction", n, h, p))
                residue = reduced.numerator * pow(reduced.denominator, -1, p) % p
                expected = pow(2, n - p, p) * (4 + (4 + second_multiple) * (1 << h)) % p
                check(residue == expected != 0, ("prime residue", n, h, p))
    check(cases == {False, True}, "both top-band cases")
    print("Finite certificate: modular involutions and exact Taylor reflection obstruction")


def check_complementary_approximants():
    _, left = orbit(Fraction(1, 15), 2, 12)
    _, right = orbit(Fraction(14, 15), 2, 12)
    copies_left = [n % 3 for n in range(12)]
    copies_right = [n % 4 for n in range(12)]
    observed = sum(g * a + k * b for g, k, a, b in zip(copies_left, copies_right, left, right))
    excess = observed - Fraction(sum(copies_left) + sum(copies_right), 2)
    predicted = sum(Fraction((g - k) * (2 * a - 1), 2) for g, k, a in zip(copies_left, copies_right, left))
    error = sum(abs(g - k) for g, k in zip(copies_left, copies_right))
    check(all(a + b == 1 for a, b in zip(left, right)), "complementary rays")
    check(excess == predicted and 2 * abs(excess) <= error, "weighted ray excess")
    root = pow(2, 2, 17)
    check((root * root + 1) % 17 == 0, "Gaussian evaluation")
    check_modular_cycle(3, 17, 4)

    z = Fraction(1, 3)
    approx = 2 * z * Fraction(1, 1 - Fraction(z**2, 3))
    check(approx == Fraction(9, 13), "log Pade approximant")
    check_modular_cycle(9, 13, 6)
    lower, upper = taylor_bracket(0, 48)
    check(0 < lower - approx <= upper - approx <= 2 * z**5 * Fraction(1, 5 * (1 - z**2)),
          "log Pade error enclosure")
    for length, equal in ((9, True), (10, False)):
        scale = 1 << length
        actual = floor_on_interval(scale * lower, scale * upper)
        check((actual == (scale * approx) // 1) == equal, ("log Pade prefix", length))

    check(7**2 - 2 * 5**2 == -1, "quadratic norm")
    check_modular_cycle(2, 5, 2)
    for length, equal in ((4, True), (5, False)):
        scale = 1 << length
        actual = isqrt(2 * scale**2) - scale
        check((actual == 2 * scale // 5) == equal, ("quadratic prefix", length))
    print("Finite certificate: complementary rays and exact Pade and quadratic model prefixes")


def packet_mass(packets):
    total = sum(packets)
    raw = sum(packet.bit_count() for packet in packets)
    columns = [0] * (total.bit_length() + 1)
    for packet in packets:
        for i in range(packet.bit_length()):
            columns[i] += (packet >> i) & 1
    carries = 0
    for i in range(len(columns) - 1):
        moved, columns[i] = divmod(columns[i], 2)
        columns[i + 1] += moved
        carries += moved
    check(sum(bit << i for i, bit in enumerate(columns)) == total, "column conservation")
    check(raw - carries == total.bit_count() == sum(columns), "carry mass identity")
    return total, raw, carries


def check_packet_bounds(ones, zeros, length, upper_plus, upper_minus):
    check(ones + zeros == length, "two-sided digit complement")
    check(length - upper_minus <= ones <= upper_plus, "two-sided budget")


def check_packets():
    factorials = {factorial(j) for j in range(1, 9)}
    for k in (1, 2, 6, 25, 121, 256):
        positive = [4 ** (k - j) for j in range(1, k + 1)]
        positive += [4 ** (k - j) for j in factorials if j <= k]
        negative = [(1 if j in factorials else 2) * 4 ** (k - j) for j in range(1, k + 1)]
        a, raw_a, carries_a = packet_mass(positive)
        b, raw_b, carries_b = packet_mass(negative)
        check(a + b == (1 << (2 * k)) - 1, "factorial complement floors")
        tail = Fraction(2, 3)
        check(floor_on_interval(a, a + tail) == a and floor_on_interval(b, b + tail) == b,
              "factorial tail certificate")
        check(carries_a == sum(j <= k for j in factorials) and carries_b == 0,
              "factorial carries")
        check_packet_bounds(raw_a - carries_a, raw_b - carries_b, 2 * k, k, k)
        word = format(a, f"0{2 * k}b")
        check("000" not in word and "111" not in word, "factorial missing words")

        for coefficients in ([1] * k, [3] * k,
                             [1 + 2 * (isqrt(j)**2 == j) for j in range(1, k + 1)]):
            a, raw_a, carries_a = packet_mass([
                digit * 8 ** (k - j) for j, digit in enumerate(coefficients, 1)
            ])
            b, raw_b, carries_b = packet_mass([
                (7 - digit) * 8 ** (k - j) for j, digit in enumerate(coefficients, 1)
            ])
            check(a + b == (1 << (3 * k)) - 1, "triple complements")
            check(floor_on_interval(a, a + Fraction(3, 7)) == a, "positive triple tail")
            check(floor_on_interval(b, b + Fraction(6, 7)) == b, "negative triple tail")
            check(carries_a == carries_b == 0, "disjoint triples")
            check(raw_a == k + coefficients.count(3), "triple mass formula")
            check_packet_bounds(raw_a, raw_b, 3 * k, 2 * k, 2 * k)

    # Check individual Taylor floors plus residual packet for both representations.
    for length in (16, 40, 80):
        budgets = []
        totals = []
        for complement in (False, True):
            lower, upper = taylor_bracket(0, length + 48, complement)
            packets = [
                (1 << (length - m)) // (m * (m + 1) if complement else m)
                for m in range(1, length + 1)
            ]
            head_total = sum(packets)
            residual = floor_on_interval((1 << length) * lower - head_total,
                                         (1 << length) * upper - head_total)
            check(residual >= 0, "positive series residual")
            total, raw, carries = packet_mass(packets + [residual])
            totals.append(total)
            budgets.append(raw - carries)
        check(sum(totals) == (1 << length) - 1, "independent log prefix sums")
        check_packet_bounds(budgets[0], budgets[1], length, budgets[0], budgets[1])

    length = 1024
    for exponent in range(1, 7):
        for m, shift, q, h in (
            (3**exponent, 0, 3**exponent, 3 ** (exponent - 1)),
            (1 << exponent, exponent, (1 << exponent) + 1, exponent),
        ):
            size = length - m - shift
            integer = (1 << size) // q
            cycles, tail = divmod(size, 2 * h)
            _, tail_digits = orbit(Fraction(1, q), 2, tail)
            check(integer.bit_count() == cycles * h + sum(tail_digits), "raw Taylor packet mass")
    print("Finite certificate: independent digit budgets, carry savings and raw Taylor packets")


def circle_distance(a, b):
    diff = abs(a - b)
    return min(diff, 1 - diff)


def check_local_witness(value, length, radix, digit, windows, eta):
    states, digits = orbit(value, radix, length)
    covered = set()
    count = mismatch = boundary_count = 0
    total_error = Fraction(0)
    boundaries = Fraction(digit, radix), frac(Fraction(digit + 1, radix))
    for start, size, model in windows:
        indices = range(start, start + size)
        check(start >= 0 and size > 0 and start + size <= length, "window bounds")
        check(covered.isdisjoint(indices), "disjoint windows")
        covered.update(indices)
        model_states, model_digits = orbit(model, radix, size)
        count += model_digits.count(digit)
        for offset, n in enumerate(indices):
            state = model_states[offset]
            distance = circle_distance(states[n], state)
            margin = min(circle_distance(state, b) for b in boundaries)
            error = (digits[n] == digit) != (model_digits[offset] == digit)
            check(not error or margin <= eta or distance > eta, "indicator boundary control")
            mismatch += error
            boundary_count += margin <= eta
            total_error += distance
    check(eta * (mismatch - boundary_count) <= total_error, "summed boundary bound")
    coverage = len(covered)
    balance = abs(count - Fraction(coverage, radix))
    lower = max(0, Fraction(coverage, radix) - balance - mismatch)
    upper = min(length, Fraction(coverage, radix) + balance + mismatch + length - coverage)
    actual = digits.count(digit)
    check(lower <= actual <= upper, "local transfer sandwich")
    signed_error = sum(digits[n] == digit for n in covered) - count
    check(abs(signed_error) <= mismatch, "signed aggregate comparison")
    return lower, upper, actual, mismatch, signed_error, total_error


def check_local_models():
    phase = Fraction(1, 3)
    for fill in ("00", "11"):
        pairs = ["01" if (j * 3) // 7 != ((j - 1) * 3) // 7 else fill for j in range(1, 36)]
        word = "".join(pairs)
        value = Fraction(int(word, 2), 1 << len(word))
        windows = [(2 * j, 2, phase) for j, pair in enumerate(pairs) if pair == "01"]
        bound = check_local_witness(value, len(word), 2, 1, windows, Fraction(1, 12))
        lower, upper, actual, mismatch, signed_error, _ = bound
        check(len(windows) == 15 and mismatch == signed_error == 0, "periodic covered pairs")
        check(actual == (lower if fill == "00" else upper), "sharp coverage witness")

    length = 24
    for start, size in ((0, 20), (4, 20)):
        bound = check_local_witness(phase, length, 2, 1, [(start, size, 2 * phase)], Fraction(1, 12))
        check(bound[3:] == (size, 0, Fraction(size, 3)), "overlap with equal signed counts")
    check_local_witness(Fraction(5, 27), 13, 3, 0, [(1, 6, Fraction(1, 4))], Fraction(1, 12))
    check_local_witness(Fraction(1, 2), 3, 2, 1, [(0, 1, 0)], Fraction(1, 12))

    for m in range(2, 9):
        q = (1 << m) + 1
        model = Fraction(1, q)
        length = m << m
        check(q <= length and length % (2 * m) == 0, "polynomial-size denominator")
        states, digits = orbit(model, 2, 2 * m)
        check(digits == [0] * m + [1] * m, "balanced high-boundary model")
        check(all(circle_distance(state, 0) >= Fraction(1, 2 * q) for state in states),
              "rational margin from zero")
        check(all(circle_distance(state, Fraction(1, 2)) >= Fraction(1, 2 * q) for state in states),
              "rational margin from half")
        bound = check_local_witness(Fraction(0), length, 2, 1, [(0, length, model)], Fraction(1, 8))
        check(bound[3] == length // 2 and m * bound[-1] < length, "circle-error barrier")
    print("Finite certificate: sharp coverage, phase switching and boundary obstructions")


def main():
    check_balance()
    print("Finite certificate: scalar mean and pairing criteria")
    check_logarithm()
    check_wrap_duration_example()
    check_modular_obstruction()
    check_complementary_approximants()
    check_packets()
    check_local_models()
    print("All arithmetic-balance witnesses verified.")


if __name__ == "__main__":
    main()
