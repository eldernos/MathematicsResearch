"""Exact phase 57 ternary residue sieve and infinite-control certificate."""

import ast
from itertools import count, product
from math import isqrt
from pathlib import Path
import sys


SCALE = 10**12
GRID = 2000
CELLS = 2 * GRID
ANCHOR = 20
BLOCK = 8
RANK_LIMIT = 32
ROWS = (
    ("sqrt5", 0, -5, 1, 1, 4472135954999, 944270, ((0, 509), (1007, 1503))),
    ("phi-1", 1, -1, 2, 1, 4472135954999, 944270, ((0, 508), (1008, 1502))),
    ("sqrt2", 0, -2, 2, 0, 5656854249492, 1313700, ((0, 114), (744, 1370))),
    ("sqrt8", 0, -8, 1, 0, 5656854249492, 1313700, ((0, 114), (744, 1371))),
)
COMPANION_FLOOR = {1: 1006, 0: 742}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "inexact operator")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (int, str, bytes, bool, type(None)), "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            require(name not in ("float", "complex", "eval", "exec"), "inexact constructor")


def ternary_value(digits):
    value = 0
    for digit in digits:
        value = 3 * value + digit
    return value


def prefix(row, depth):
    _, b, c, _, _, _, _, _ = row
    h = 3**depth
    return (isqrt((b * b - 4 * c) * h * h) - b * h) // 2


def norm(row, h, m):
    _, b, c, _, _, _, _, _ = row
    return m * m + b * h * m + c * h * h


def state_num(row, h, m):
    return row[3] * norm(row, h, m) % (2 * h)


def brackets(row):
    _, b, c, scale, _, mu, alpha, bands = row
    squared = scale * scale * (b * b - 4 * c)
    require(mu * mu < squared * SCALE * SCALE < (mu + 1) * (mu + 1), "mu")
    # Next 0 gives w in (0,D/3); the two-trit 01 window contains the second band.
    gap_end = bands[0][1] * (SCALE // 1000)
    left, right = (bound * (SCALE // 1000) for bound in bands[1])
    h = 3**ANCHOR
    require(3 * (2 * SCALE - gap_end) > mu + 1, "first band")
    require(9 * h * left > (18 * SCALE - 2 * mu) * h + scale * SCALE, "left band")
    require(9 * (2 * SCALE - right) > mu + 1, "right band")
    # Strictly bound the actual shift on any continuation of the anchor.
    err = 4 * scale * (SCALE // h + 1)
    shift = 2 * mu % (2 * SCALE)
    mid = alpha * (SCALE // 10**6)
    require(abs(shift - mid) + 2 + err < 50 * (SCALE // 10**6), "shift")
    if scale == 2:
        upper = COMPANION_FLOOR[row[4]] * (SCALE // 1000)
        require(9 * (2 * SCALE - upper) > 2 * (mu + 1), "companion 00 band")


def circle_interval(lo, hi, period):
    length = hi - lo
    require(0 < length <= period, "interval length")
    left = lo % period
    end = left + length
    if end <= period:
        return [(left, end)]
    return [(0, end - period), (left, period)]


def merge(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], hi))
        else:
            result.append((lo, hi))
    return result


def lifted_intervals(lo, hi, offset, power, tail_power):
    stride = 2 * SCALE
    factor = tail_power // power
    base = (lo - offset) % stride
    period = stride * tail_power
    result = []
    for turn in range(power):
        start = factor * (base + stride * turn)
        result.extend(circle_interval(start, start + factor * (hi - lo), period))
    return result


def suffix_census(row, companion, core_length, tail_length):
    tail_power = 3**(tail_length - 1)
    period = 2 * SCALE * tail_power
    h = 3**ANCHOR
    cap = 3**(core_length + tail_length - 1) - 1
    trim = SCALE // 1000
    require(cap * (2 * row[3] * (SCALE // h + 1) + 1) < trim, "suffix error")
    events = {0: 0, period: 0}
    dictionaries = []
    for digits in product((0, 2), repeat=tail_length):
        inputs = []
        z = 0
        for j, digit in enumerate(digits):
            if digit == 0:
                for a, b in row[7]:
                    lo = a * (SCALE // 1000) + trim
                    hi = b * (SCALE // 1000) - trim
                    inputs.extend(lifted_intervals(lo, hi, row[5] * z, 3**j, tail_power))
            if row[3] == 2 and digits[j:j + 3] == (0, 0, 0):
                for a, b in companion[7]:
                    for turn in (0, 1):
                        lo = turn * SCALE + a * (SCALE // 2000) + trim
                        hi = turn * SCALE + b * (SCALE // 2000) - trim
                        inputs.extend(lifted_intervals(lo, hi, row[5] * z, 3**j, tail_power))
            if row[3] == 2 and digits[j:j + 2] == (0, 0):
                for turn in (0, 1):
                    lo = turn * SCALE + trim
                    hi = turn * SCALE + COMPANION_FLOOR[row[4]] * (SCALE // 2000) - trim
                    inputs.extend(lifted_intervals(lo, hi, row[5] * z, 3**j, tail_power))
            z = 3 * z + digit
        dictionaries.append((digits, merge(inputs)))

    cores = [ternary_value(digits) for digits in product((0, 2), repeat=core_length)]
    for value in cores:
        shift = row[5] * value * tail_power % period
        for _, intervals in dictionaries:
            for a, b in intervals:
                for lo, hi in circle_interval(a - shift, b - shift, period):
                    events[lo] = events.get(lo, 0) + 1
                    events[hi] = events.get(hi, 0) - 1
    minimum = len(cores) * len(dictionaries)
    tally = 0
    witness = 0
    for point in sorted(events):
        tally += events[point]
        if point < period and tally < minimum:
            minimum = tally
            witness = point
    require(tally == 0 and minimum > 0, "event census")

    # Independently evaluate the modular digit rules at the worst translation.
    misses = 0
    for value in cores:
        for digits, _ in dictionaries:
            s = (witness + row[5] * value * tail_power) % period
            failed = False
            for j, digit in enumerate(digits):
                if digit == 0:
                    failed |= any(
                        (a * (SCALE // 1000) + trim) * tail_power <= s
                        < (b * (SCALE // 1000) - trim) * tail_power
                        for a, b in row[7]
                    )
                if row[3] == 2 and digits[j:j + 3] == (0, 0, 0):
                    doubled = 2 * s % period
                    failed |= any(
                        (a * (SCALE // 1000) + 2 * trim) * tail_power <= doubled
                        < (b * (SCALE // 1000) - 2 * trim) * tail_power
                        for a, b in companion[7]
                    )
                if row[3] == 2 and digits[j:j + 2] == (0, 0):
                    doubled = 2 * s % period
                    failed |= 2 * trim * tail_power <= doubled < (
                        COMPANION_FLOOR[row[4]] * (SCALE // 1000) - 2 * trim
                    ) * tail_power
                s = (3 * s + row[5] * digit * tail_power) % period
            misses += failed
    require(misses == minimum, "independent worst-cell check")
    return len(cores) * len(dictionaries) - minimum


def graph(row):
    # A small row tags zero-runs by 0, 1, 2, or 3 (unsafe first zero).
    small = row[3] == 2
    nstates = CELLS * (4 if small else 1)
    unit = 10**6
    shift = row[6] * GRID
    error = 50 * GRID
    result = []
    for state in range(nstates):
        run, cell = divmod(state, CELLS)
        zero_possible = run < 2 and all(
            (cell + 1) * 1000 <= lo * GRID or cell * 1000 > hi * GRID
            for lo, hi in row[7]
        )
        unsafe = small and run == 0 and any(
            (cell + 1) * 2000 > turn * GRID
            and cell * 2000 <= (turn + COMPANION_FLOOR[row[4]]) * GRID
            for turn in (0, 2000)
        )
        zero_run = 3 if unsafe else run + 1 if small else 0
        zero = tuple(zero_run * CELLS + j % CELLS for j in range(3 * cell, 3 * cell + 3))
        low = (3 * cell * unit + shift - error) // unit
        high = ((3 * cell + 3) * unit + shift + error + unit - 1) // unit
        two = tuple(j % CELLS for j in range(low, high))
        result.append((zero if zero_possible else (), two))
    return tuple(result)


def lands(edges, allowed):
    return bool(edges) and all(allowed[j] for j in edges)


def predecessors(edges, for_zero, for_two):
    return bytes(lands(zero, for_zero) or lands(two, for_two) for zero, two in edges)


def mixed_tables(edges, target):
    empty = bytes(len(target))
    # Mask 1 requires a zero, mask 2 requires a two.
    tables = [(target, empty, empty, empty)]
    for _ in range(BLOCK):
        old = tables[-1]
        tables.append(tuple(predecessors(edges, old[mask & 2], old[mask & 1])
                            for mask in range(4)))
    return tables


def branching_ranks(edges, target):
    ranks = [-1] * len(target)
    for i, (zero, two) in enumerate(edges):
        if target[i] and lands(zero, target) and lands(two, target):
            ranks[i] = 0
    for step in range(1, RANK_LIMIT + 1):
        reached = bytes(rank >= 0 for rank in ranks)
        new = predecessors(edges, reached, reached)
        for i, allowed in enumerate(new):
            if allowed and target[i] and ranks[i] < 0:
                ranks[i] = step
        if sum(reached) == sum(rank >= 0 for rank in ranks):
            break
    return ranks


def invariant(edges):
    # Descending iteration is finite since a strict step removes a state.
    target = bytes([1]) * len(edges)
    for _ in range(len(edges) + 1):
        tables = mixed_tables(edges, target)
        mixed = bytes(a and b for a, b in zip(target, tables[BLOCK][3]))
        ranks = branching_ranks(edges, mixed)
        smaller = bytes(rank >= 0 for rank in ranks)
        if smaller == target:
            require(any(target) and mixed == target, "stable nonempty invariant")
            return target, tables, ranks
        target = smaller
        require(any(target), "empty invariant")
    raise ValueError("descending iteration failed")


def gap_certificate(row, target):
    start = 0
    runs = []
    for i, bit in enumerate(target[:CELLS] + bytes(1)):
        if bit == 0:
            if i > start:
                runs.append((start, i))
            start = i + 1
    lo, hi = max(runs, key=lambda bounds: bounds[1] - bounds[0])
    width = (hi - lo) * (SCALE // GRID)
    trim = SCALE // 10000
    h = 3**ANCHOR
    require(80 * (2 * row[3] * (SCALE // h + 1) + 1) < trim, "anchor error")
    for parity in (0, 1):
        residues = sorted(row[5] * z % (2 * SCALE) for z in range(parity, 81, 2))
        gaps = [b - a for a, b in zip(residues, residues[1:])]
        gaps.append(2 * SCALE + residues[0] - residues[-1])
        require(max(gaps) < width - 2 * trim, "every anchor translation")
    return lo, hi


def graft(row, target, depth):
    h = 3**depth
    m = prefix(row, depth)
    new_h = h * 81
    for z in range(81):
        new_m = 81 * m + z
        if row[3] == 1 and (new_m - row[4]) % 2 != 1:
            continue
        if target[state_num(row, new_h, new_m) * GRID // new_h]:
            return new_h, new_m, z
    raise ValueError("no four-trit graft")


def periodic_candidates():
    for size in count(1):
        for start in range(size):
            for digits in product((0, 2), repeat=size):
                yield start, digits


def control(row, target, tables, ranks, edges, depth, rounds):
    h, m, graft_value = graft(row, target, depth)
    zrun = 0
    digits = []
    candidates = periodic_candidates()

    def cell():
        return CELLS * zrun + state_num(row, h, m) * GRID // h

    def step(digit):
        nonlocal h, m, zrun
        options = edges[cell()][digit // 2]
        h, m = 3 * h, 3 * m + digit
        require(bool(options), "empty move")
        zrun = options[0] // CELLS
        require(cell() in options, "exact successor outside conservative image")
        digits.append(digit)

    for round_number in range(rounds + 1):
        mask = 3
        for steps in range(BLOCK, 0, -1):
            zero, two = edges[cell()]
            if lands(zero, tables[steps - 1][mask & 2]):
                step(0)
                mask &= 2
            else:
                require(lands(two, tables[steps - 1][mask & 1]), "mixed block")
                step(2)
                mask &= 1
        require(mask == 0 and target[cell()], "mixed block end")
        while ranks[cell()] > 0:
            rank = ranks[cell()]
            for digit, options in zip((0, 2), edges[cell()]):
                if options and all(0 <= ranks[j] < rank for j in options):
                    step(digit)
                    break
            else:
                raise ValueError("unreachable branching cell")
        require(ranks[cell()] == 0, "branch")
        p = len(digits)
        if round_number == 0:
            actual = prefix(row, depth + 4 + p + 1) % 3
            step(2 if actual == 0 else 0)
        else:
            periodic_start, pattern = next(candidates)
            index = p if p < periodic_start else periodic_start + (p - periodic_start) % (
                len(pattern) - periodic_start
            )
            step(2 - pattern[index])
        require(target[cell()], "branch exit")
    return graft_value, digits


def control_checks(row, depth, graft_value, digits):
    companion = ROWS[1] if row[0] == "sqrt5" else ROWS[0]
    if row[4] == 0:
        companion = ROWS[3] if row[0] == "sqrt2" else ROWS[2]
    h = 3**(depth + 4)
    m = 81 * prefix(row, depth) + graft_value
    # Backward exact tail enclosures give rounding and carry away from ties.
    value = 0
    power = 1
    tails = []
    for digit in reversed(digits):
        value += digit * power
        power *= 3
        tails.append((value, power))
    tails.reverse()
    previous = [None, None]
    checked = 0
    for j in range(len(digits) - 20):
        v, q = tails[j]
        c = (2 * v) // q
        require(c == (2 * v + 1) // q, "control rounding interval")
        if row[3] == 2:
            small_m, large_m = m, 2 * m + row[4] * h + c
            small_v, large_v = v, 2 * v - c * q
            rows = row, companion
        else:
            small_m, large_m = (m - row[4] * h - 1) // 2, m
            small_v, large_v = v + q, v
            rows = companion, row
        small_q = q if row[3] == 2 else 2 * q
        carry = large_m - 2 * small_m - row[4] * h
        require(carry == (2 * small_v) // small_q and carry in (0, 1), "companion carry")
        require((2 * small_v + 1) // small_q == carry, "companion carry enclosure")
        qsmall = norm(rows[0], h, small_m)
        qlarge = norm(rows[1], h, large_m)
        require(qlarge == 4 * qsmall + carry * (4 * small_m + 2 * rows[0][1] * h + 1),
                "transport of floor norms")
        require(qlarge % 2 == carry, "companion lift parity")
        a = m + c
        s = state_num(row, h, m)
        if digits[j] == 0:
            require(all(not (lo * h <= 1000 * s <= hi * h) for lo, hi in row[7]), "residue")
        if row[3] == 2:
            require(digits[j:j + 3] != [0, 0, 0], "companion zero test")
            if digits[j:j + 2] == [0, 0]:
                ystate = state_num(companion, h, large_m)
                require(1000 * ystate > h * COMPANION_FLOOR[row[4]], "companion 00 band")
        next_nearest = []
        for index, (this_row, floor, tail, denominator) in enumerate(
            zip(rows, (small_m, large_m), (small_v, large_v), (small_q, q))
        ):
            rounding = (2 * tail) // denominator
            width = 4 if index == 1 and row[3] == 2 else 2
            require((2 * tail + width - 1) // denominator == rounding, "nearest enclosure")
            nearest = floor + rounding
            if j:
                pos = depth + 4 + j
                balanced = nearest - 3 * old_nearest[index]
                require(balanced in (-1, 0, 1), "balanced digit")
                if balanced and previous[index] is not None:
                    old_pos, old_sign = previous[index]
                    gap = pos - old_pos
                    require((norm(this_row, h, nearest) - 1) % 3**(gap + 1)
                            == (2 * old_sign * balanced % 3) * 3**gap, "centered norm")
                    checked += 1
                if balanced:
                    previous[index] = pos, balanced
            next_nearest.append(nearest)
        old_nearest = next_nearest
        if (depth + 4 + j) % 2 == 0:
            q2 = 3**((depth + 4 + j) // 2)
            p, v2 = divmod(m, q2)
            require(m * m % h == (2 * q2 * p * v2 + v2 * v2) % h, "two-cut residue")
        delta = next_nearest[1] - 2 * next_nearest[0] - row[4] * h
        require(delta in (-1, 0, 1), "centered transport shift")
        require(norm(rows[1], h, next_nearest[1]) == 4 * norm(rows[0], h, next_nearest[0])
                + delta * (4 * next_nearest[0] + 2 * rows[0][1] * h) + delta * delta,
                "transport of centered norms")
        require(a == m + int(digits[j] == 2), "avoider carry")
        h, m = 3 * h, 3 * m + digits[j]
    return checked


def main():
    sys.stdout.reconfigure(newline="\n")
    audit(Path(__file__).read_bytes())
    for mutation in (b"x=1.0", b"x=2j", b"x=1/2", b"assert True", b"x=float(1)", b"x=complex(1)"):
        try:
            audit(mutation)
        except ValueError:
            continue
        raise ValueError("AST mutation passed")
    print("Phase 57 A1 | exact residue sieve and control certificate")
    for row in ROWS:
        brackets(row)
        large = ROWS[0] if row[4] else ROWS[3]
        cap = suffix_census(row, large, 7, 6)
        edges = graph(row)
        target, tables, ranks = invariant(edges)
        lo, hi = gap_certificate(row, target)
        lengths = []
        pairs = 0
        for depth in (20, 21, 28, 56):
            z, digits = control(row, target, tables, ranks, edges, depth, 96)
            lengths.append(len(digits))
            pairs += control_checks(row, depth, z, digits)
        print(f"{row[0]} cap13={cap} cells={sum(target)}/{len(edges)} rank={max(ranks)} "
              f"graft_run=[{lo},{hi}) lengths={','.join(map(str, lengths))} centered_pairs={pairs}")
    print("AST mutants rejected: 6; suffix endpoint worst-cell checks: 4")


if __name__ == "__main__":
    main()
