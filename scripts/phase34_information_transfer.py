"""Exact finite checks for notes/phase34/information-transfer.md."""

from fractions import Fraction
from itertools import accumulate, product
from math import factorial


def compositions(total, bins):
    if bins == 1:
        yield (total,)
        return
    for head in range(total + 1):
        for tail in compositions(total - head, bins - 1):
            yield (head, *tail)


def occupancy():
    checks = 0
    for costs in ((0, 1, 2), (0, 0, 2, 7), (0, 1, 7, 20)):
        for group_size in range(2, 5):
            slots = [cost for cost in costs for _ in range(group_size - 1)]
            for size in range(10):
                minima = {}
                for counts in compositions(size, len(costs)):
                    groups = sum(count // group_size for count in counts)
                    cost = sum(count * weight for count, weight in zip(counts, costs))
                    minima[groups] = min(cost, minima.get(groups, cost))
                expected = {
                    groups: sum(slots[:rest])
                    for groups in range(size // group_size + 1)
                    if (rest := size - group_size * groups) <= len(slots)
                }
                assert minima == expected, (costs, group_size, size, minima, expected)
                checks += 1

    for group_size, expected_costs in ((2, (10296, 10011)), (4, (10458, 10127))):
        groups = 56 if group_size == 2 else 1
        slots = [j for j in range(256) for _ in range(group_size - 1)]
        assert tuple(
            sum(slots[:256 - group_size * trial])
            for trial in (groups, groups + 1)
        ) == expected_costs
        checks += 1
    return checks


def marked_envelope():
    checks = 0
    for masses, capacities in (
        ((3, 1, 1), (2, 1, 0)),
        ((2, 2, 1), (1, 1, 1)),
        ((2, 1, 1), (3, 2, 1)),
        ((1, 1, 1, 1), (2, 0, 0)),
    ):
        labels = [label for label, mass in enumerate(masses) for _ in range(mass)]
        rows = len(capacities)
        attained = {}
        expected = {}
        for bad in range(len(labels) + 1):
            prefixes = tuple(
                bad + min(len(labels) - bad, sum(masses[:capacity]))
                for capacity in accumulate(capacities)
            )
            if prefixes[-1] == len(labels):
                expected[bad] = prefixes
        for allocation in product(range(2 * rows), repeat=len(labels)):
            lists = [set() for _ in capacities]
            for label, destination in zip(labels, allocation):
                if destination < rows:
                    lists[destination].add(label)
            if any(len(row) > capacity for row, capacity in zip(lists, capacities)):
                continue
            bad = sum(destination >= rows for destination in allocation)
            totals = sorted(
                (sum(destination % rows == row for destination in allocation)
                 for row in range(rows)),
                reverse=True,
            )
            prefixes = tuple(accumulate(totals))
            assert all(x <= y for x, y in zip(prefixes, expected[bad]))
            if prefixes == expected[bad]:
                attained[bad] = prefixes
            checks += 1
        assert attained == expected
    return checks


def clock_packets():
    checks = 0
    for denominator in range(5, 43):
        for step in range(1, denominator):
            if not 3 * step < denominator < 4 * step:
                continue

            def mark(z):
                if z < denominator - 2 * step:
                    return "A"
                if z < denominator - step:
                    return "B"
                return "C"

            for start in range(denominator - step, denominator):
                packet = []
                phase = (start + step) % denominator
                while mark(phase) != "C":
                    packet.append(mark(phase))
                    assert len(packet) <= 3
                    phase = (phase + step) % denominator
                assert packet in (list("AB"), list("AAB"))
                allowed = []
                for word in product(range(2), repeat=len(packet) + 1):
                    if all(
                        left == right if edge == "A" else left <= right
                        for edge, left, right in zip(packet, word, word[1:])
                    ):
                        allowed.append(word)
                assert len(allowed) == 3
                checks += 1
    return checks


def carry_certificate():
    checks = 0
    size = 6
    for base in (2, 3):
        for arr in product((0, 1, 2, 2 * base), repeat=size):
            incoming = 0
            digits = []
            nondead = 0
            groups = 0
            cost = 0
            for raw in reversed(arr):
                nondead += raw + incoming > 0
                incoming, digit = divmod(raw + incoming, base)
                digits.append(digit)
                groups += raw // (2 * base)
                cost += incoming + digit
            assert nondead + groups <= cost <= sum(arr)
            digits.reverse()
            for run in (1, 2, 3):
                forward = sum(
                    digits[j:j + run] == [0] * run and digits[j + run] != 0
                    for j in range(size - run)
                )
                backward = sum(
                    digits[j] != 0 and digits[j + 1:j + run + 1] == [0] * run
                    for j in range(size - run)
                )
                for window in range(1, size + 1):
                    void = sum(
                        not any(arr[j:j + window])
                        for j in range(1, size - window + 1)
                    )
                    assert window * min(forward, backward) >= (
                        size - run * nondead - void - 2 * window
                    )
                    checks += 1
    return checks


def rational_stages():
    checks = 0
    size = 160
    for base in (2, 3, 6, 10):
        stages = [Fraction(2)]
        for m in range(1, 23):
            stages.append(stages[-1] + Fraction((-1)**m, base**(m * m)))
        low, high = sorted((1 / stages[-1], 1 / stages[-2]))
        true = []
        reading = []
        stage_ids = []
        corrected_boundary = set()
        previous_stage = -1
        previous_error = 0
        for n in range(1, size + 1):
            stage = next(m for m in range(len(stages)) if (m + 1)**2 >= n)
            scale = base**n
            lower, upper = (scale * bound for bound in (low, high))
            true_prefix = lower.numerator // lower.denominator
            assert true_prefix == upper.numerator // upper.denominator
            rational_prefix = (scale * stages[stage].denominator) // stages[stage].numerator
            error = true_prefix - rational_prefix
            assert error in (0, (-1)**stage)
            if stage == previous_stage and previous_error:
                assert error == previous_error
                assert (true_prefix % base, rational_prefix % base) == (
                    (0, base - 1) if error > 0 else (base - 1, 0)
                )
            elif error:
                corrected_boundary.add(n - 1)
            true.append(true_prefix % base)
            reading.append(rational_prefix % base)
            stage_ids.append(stage)
            previous_stage, previous_error = stage, error
            checks += 1

        for width in range(1, 15):
            exceptions = 0
            for start in range(size - width + 1):
                stop = start + width
                if stage_ids[start] != stage_ids[stop - 1] or any(
                    pos in corrected_boundary for pos in range(start, stop)
                ):
                    exceptions += 1
                    continue
                left, right = true[start:stop], reading[start:stop]
                extremes = ([0] * width, [base - 1] * width)
                assert left == right or (left in extremes and right in extremes)
                checks += 1
            assert exceptions <= 2 * width * len(set(stage_ids))
    return checks


def rational_margins():
    signed_mean = Fraction(908184, 10**6)
    signed_density = signed_mean / 3
    ordinary_mean = Fraction(1339116, 10**6)
    ordinary_zero_budget = Fraction(2436088, 10**6)
    assert Fraction(23, 4) * (Fraction(1, 3) - signed_density)**2 > Fraction(17, 3200)
    assert sum(Fraction(15, 2)**j / factorial(j) for j in range(15)) > 1600
    assert Fraction(1, 4) - Fraction(4, 3 * 32) - 5 * signed_mean / 32 > Fraction(664, 10000)
    assert 2 * ordinary_mean - ordinary_mean**2 / 8 > ordinary_zero_budget
    zero_pair = 1 - ordinary_zero_budget / 16
    one = ordinary_mean / 16
    off = 1 - zero_pair - one
    assert 0 < off < (1 - zero_pair) / 2
    assert (1 - zero_pair - 2 * off)**2 * (zero_pair + off) < off**2 * one
    return 6


def main():
    for check in (
        occupancy, marked_envelope, clock_packets, carry_certificate,
        rational_stages, rational_margins,
    ):
        print(f"{check.__name__}: {check():,} exact cases")


if __name__ == "__main__":
    main()
