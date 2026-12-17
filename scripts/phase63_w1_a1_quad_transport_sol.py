"""Replay the Phase 63 A1 identities using integers and exact fractions."""

import ast
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    banned_names = {"float", "complex", "eval", "exec"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("forbidden syntax")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned_names:
            raise ValueError("forbidden numeric literal")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise ValueError("forbidden name")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise ValueError("forbidden attribute")


def rejects(function, message):
    try:
        function()
    except ValueError:
        return
    raise ValueError(message)


def audit_self():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source must use LF")
    audit(source)
    bad = (
        "1.25", "1e2", "3j", "x / y", "assert x", "float(1)",
        "complex(1)", "eval('1')", "exec('pass')", "builtins.eval('1')",
        "builtins.float(1)", "builtins.complex(1)", "builtins.exec('pass')",
    )
    for sample in bad:
        rejects(lambda: audit(sample), "audit admitted " + sample)
    return len(bad)


def norm(h, c, a, base):
    return a * a - h * a * base + c * base * base


def check_bracket(h, c, a, base):
    require(0 <= a < base, "prefix outside fractional range")
    require(norm(h, c, a, base) > 0 > norm(h, c, a + 1, base), "prefix bracket")


def words(h, c, limit):
    delta = h * h - 4 * c
    digits = [0]
    prefixes = [0]
    reflected_count = 0
    ones = 0
    previous_x = 1
    for m in range(1, limit + 1):
        base = 1 << m
        a = (h * base - isqrt(delta * base * base) - 1) // 2
        check_bracket(h, c, a, base)
        x = (
            isqrt(2 * base * base) if h == 4
            else (base + isqrt(5 * base * base)) // 2
        )
        require(x + a == 2 * base - 1, "reflected floor sum")
        d = a - 2 * prefixes[-1]
        dx = x - 2 * previous_x
        require(d in (0, 1) and dx == 1 - d, "reflected digit direction")
        reflected_count += 1 - dx
        ones += d
        require(reflected_count == ones == a.bit_count(), "reflected zero count")
        digits.append(d)
        prefixes.append(a)
        previous_x = x
    return digits, prefixes


def square_and_carries(h, c, digits, prefixes):
    limit = len(digits) - 1
    occupied = [m for m in range(1, limit + 1) if digits[m]]
    fibers = [[] for _ in range(limit + 1)]
    for i in occupied:
        for j in occupied:
            column = i + j
            if column > limit:
                break
            fibers[column].append(i)

    counts = [len(fiber) for fiber in fibers]
    carries = [-c]
    prefix_mass = 0
    check_bracket(h, c, 0, 1)
    for m, r in enumerate(counts):
        if m:
            prefix_mass = 2 * prefix_mass + r
            carries.append(2 * carries[-1] - r + h * digits[m])
        base = 1 << m
        a = prefixes[m]
        t = carries[m]
        square_tail = a * a - base * prefix_mass
        require(t == h * a - c * base - prefix_mass, "unrolled recurrence")
        require(base * t == square_tail - norm(h, c, a, base), "initialized square")
        require(0 <= square_tail <= base * a.bit_count(), "old square tail")
        require(-h < t < a.bit_count(), "global carry walls")
        require(r % 2 == (digits[m // 2] if m % 2 == 0 else 0), "diagonal parity")
    return occupied, fibers, counts, carries


def check_transport(h, a, b, digits, counts, carries):
    require(a < b and carries[a] == carries[b] == 0, "transport needs true zeros")
    positive = 0
    negative = 0
    first = None
    for m in range(a + 1, b + 1):
        positive += h * digits[m] << (b - m)
        negative += counts[m] << (b - m)
        require(positive - negative == carries[m] << (b - m), "transport at cut")
        if first is None and counts[m] != h * digits[m]:
            first = m
    require(positive == negative, "transport balance")
    return first


def weighted_tail(columns, start, end):
    if end <= start:
        return Fraction(0)
    mass = 0
    for m in range(start + 1, end + 1):
        mass = 2 * mass + columns[m]
    return Fraction(mass, 1 << (end - start))


def collision_key(column, fiber):
    left, right = [i for i in fiber if 2 * i <= column][:2]
    shift = right - left
    return shift, left, column - right


def check_collision(column, key, support):
    shift, left, other = key
    require(shift > 0 and left < other, "distinct overlap starts")
    require({left, left + shift, other, other + shift} <= support, "overlap endpoints")
    require(column == left + other + shift, "overlap recovers its column")


def check_overlaps(occupied, fibers, counts):
    support = set(occupied)
    used = set()
    witnesses = 0
    limit = len(counts) - 1
    next_digit = dict(zip(occupied, occupied[1:] + [limit + 1]))
    next_pair = limit + 1
    for column in range(limit, 0, -1):
        fiber = fibers[column]
        if len(fiber) >= 3:
            key = collision_key(column, fiber)
            check_collision(column, key, support)
            require(key not in used, "reused overlap witness")
            used.add(key)
            witnesses += 1
            shift, left, other = key
            clearance = next_pair - column
            endpoints = {left, left + shift, other, other + shift}
            require(all(next_digit[i] - i >= clearance for i in endpoints),
                    "overlap clearance bounded by all four successor gaps")
        if fiber:
            next_pair = column

    cut = 192
    early = [i for i in occupied if i <= cut]
    early_set = set(early)
    excess = sum(max(0, r - 2) for r in counts[1:2 * cut + 1])
    largest = 0
    for shift in range(1, cut):
        starts = [i for i in early if i + shift in early_set]
        mapped = set()
        for i in starts:
            for j in starts:
                if i != j:
                    image = (i, j + shift)
                    require(image not in mapped, "fixed-shift injection")
                    mapped.add(image)
                    column = i + j + shift
                    require(i in fibers[column] and j in fibers[column], "two representations")
                    require(counts[column] >= 3, "fixed shift needs repeated sum")
        size = len(starts)
        require(len(mapped) == size * (size - 1), "overlap domain size")
        require(len(mapped) <= 2 * excess + len(early), "overlap excess bound")
        largest = max(largest, size)
    return witnesses, largest


def check_anchor(p, r_end, sigma, first, digits, counts, carries, fibers, support):
    require(p > first and p + first <= sigma <= r_end - 3, "deep anchor range")
    require(digits[sigma] == 0 and carries[sigma] == 0, "initialized anchor")
    require(counts[sigma] == 2 * carries[sigma - 1] >= 2, "anchor recurrence")
    if counts[sigma] == 2:
        require((sigma - 1) % 2 == 0 and digits[(sigma - 1) // 2], "anchor diagonal")
        return "diagonal"
    key = collision_key(sigma, fibers[sigma])
    check_collision(sigma, key, support)
    return "overlap"


def check_gates(h, c, occupied, fibers, counts, carries, digits, prefixes):
    limit = len(digits) - 1
    old = [0] * (2 * limit + 1)
    support = set(occupied)
    first = occupied[0]
    passing = []
    anchors = []
    tested = 0
    for index, (p, successor) in enumerate(zip(occupied, occupied[1:])):
        for i in occupied[:index]:
            old[i + p] += 2
        old[2 * p] += 1
        if successor - p < 3:
            continue
        tested += 1
        t = successor - 3
        h_cut = index.bit_length()
        total = 4 * old[t + 1] + 2 * old[t + 2] + old[t + 3]
        require(old[t + 1:successor + 1] == counts[t + 1:successor + 1], "old columns")
        truncated = total + weighted_tail(old, successor, successor + h_cut)
        full = total + weighted_tail(old, successor, 2 * p)
        root_increment = Fraction(
            norm(h, c, prefixes[successor] - 1, 1 << successor), 1 << successor
        )
        require(2 < root_increment < 7, "exact noncarry gate term")
        require(full == 8 * carries[t] + root_increment, "gate norm identity")
        require(0 <= full - truncated <= 1, "gate truncation")
        sigma = next((m for m in range(t, 0, -1) if counts[m]), 0)
        prefix_norm = norm(h, c, prefixes[p], 1 << p)
        norm_edge = 2 * p - prefix_norm.bit_length()
        early = norm_edge + 2
        comparison = norm(h, c, (prefixes[p] << (early - p)) + 1, 1 << early)
        require(comparison != 0 and successor == early + (comparison < 0),
                "norm bracket selects the literal successor")
        for q in {p, sigma, t}:
            if p <= q <= min(t, 2 * p):
                scale = 1 << (2 * p - q)
                initialized_tail = weighted_tail(old, q, 2 * p) * scale
                require(carries[q] * scale == initialized_tail - prefix_norm,
                        "initialized-square row filter")
        passes = 1 < truncated < 7
        require(carries[t] >= 0 and passes == (carries[t] == 0), "signed gate")
        start = max(p, sigma)
        actual = [m for m in range(p, t + 1) if carries[m] == 0]
        expected = list(range(start, t + 1)) if passes else []
        require(actual == expected, "zero interval")
        if passes:
            for cut in range(p, successor + 1):
                weight = max(0, min(cut, t) - start + 1)
                require(weight == sum(m <= cut for m in actual), "terminal clipping")
                norm_weight = max(0, min(cut + 1, norm_edge) - start)
                require(0 <= weight - norm_weight <= 1, "norm-only clipped weight")
            passing.append((p, successor, start, len(actual)))
            if p > first and t >= p + first:
                kind = check_anchor(p, successor, sigma, first, digits, counts, carries,
                                    fibers, support)
                anchors.append((sigma, kind))
                tau = next((m for m in range(sigma + 1, limit + 1) if counts[m]), None)
                old_tau = next((m for m in range(sigma + 1, 2 * p + 1) if old[m]), None)
                require(old_tau is not None and tau == min(old_tau, successor + first),
                        "old-square pair successor")
                require(successor - 2 <= tau <= successor + first, "anchor pair clearance")
                for cut in range(sigma, tau + 1):
                    weight = min(cut, t) - sigma + 1
                    clearance = min(cut + 1, tau) - sigma
                    require(0 <= clearance - weight <= first + 2, "clipped clearance")
                if kind == "diagonal":
                    diagonal = (sigma - 1) // 2
                    require(all(i + diagonal >= tau for i in occupied if i >= diagonal + 2),
                            "diagonal clearance bounded by its second-offset successor")
    return tested, passing, anchors


def check_budget():
    allowance_fifth = Fraction(pow(2, 5), pow(3, 5) * pow(2, 3) * pow(40, 4) * 9)
    require(allowance_fifth < pow(Fraction(1, 67), 5), "envelope coefficient")
    slack = pow(Fraction(87 - 59, 50), 4) - 16 * pow(Fraction(8, 5), 2) * pow(
        Fraction(1, 67) + 4 * (Fraction(11, 200) + Fraction(2, 125)), 5
    )
    require(slack == Fraction(599611688672412176, 1030063710784912109375) > 0,
            "Phase 62 rational budget slack")


def main():
    fixtures = audit_self()
    check_budget()
    limit = 1024
    lines = [f"AST rejection fixtures={fixtures} arithmetic rejection fixtures=6",
             "Phase 62 budget slack verified"]
    cases = (
        (4, 2, "2-sqrt(2)", [1, 4, 6, 9, 10], [(1, 4, 1, 1)], [], (4, 6, 5, 2), 10),
        (3, 1, "2-phi", [5, 12, 21], [(3, 8, 5, 1)], [(5, "diagonal")], (5, 12, 6, 1), 12),
    )
    for h, c, label, known_zeros, known_passes, known_anchors, lead, collision in cases:
        digits, prefixes = words(h, c, limit)
        occupied, fibers, counts, carries = square_and_carries(h, c, digits, prefixes)
        zeros = [m for m, t in enumerate(carries) if t == 0]
        require(zeros == known_zeros, "genuine zero cuts changed")
        transports = 0
        for index, a in enumerate(zeros):
            for b in zeros[index + 1:]:
                check_transport(h, a, b, digits, counts, carries)
                transports += 1
        a, b, q, multiplicity = lead
        require(check_transport(h, a, b, digits, counts, carries) == q
                and counts[q] == multiplicity and digits[q] == 0, "uncollided first term")
        tested, passing, anchors = check_gates(h, c, occupied, fibers, counts, carries,
                                              digits, prefixes)
        require(passing == known_passes and anchors == known_anchors, "genuine gate data")
        count, largest = check_overlaps(occupied, fibers, counts)
        require(carries[collision] == 0 and counts[collision] == 4, "literal collision at zero")
        key = collision_key(collision, fibers[collision])
        support = set(occupied)
        rejects(lambda: check_bracket(h, c, prefixes[16] ^ 1, 1 << 16), "false bracket admitted")
        rejects(lambda: check_transport(h, 0, zeros[0], digits, counts, carries),
                "nonzero transport endpoint admitted")
        rejects(lambda: check_collision(collision + 1, key, support), "false overlap admitted")
        lines.append(f"{label} prefix={limit} ones={len(occupied)} zero_cuts={zeros}")
        lines.append(f"gates={tested} passing={passing} anchors={anchors} transports={transports}")
        lines.append(f"overlap_columns={count} max_shift_overlap_through_192={largest} "
                     f"uncollided_first={q} multiplicity={multiplicity} collision_key={key}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
