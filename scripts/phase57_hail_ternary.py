"""Integer ternary convolutions, norm flags and symbolic avoidance trees."""

from collections import Counter
from fractions import Fraction
from math import isqrt


# B, C and percent endpoints for the root of X^2 + BX + C.
ROOTS = {
    "sqrt5": (0, -5, (5, 45)),
    "phi": (-1, -1, (52, 73)),
    "sqrt2": (0, -2, (39, 67)),
    "sqrt8": (0, -8, (1, 11)),
}
COMPANIONS = {
    "phi": ("sqrt5", -1),
    "sqrt2": ("sqrt8", 0),
}
SOURCE = {target: (name, k) for name, (target, k) in COMPANIONS.items()}
LIFTED_W = {"sqrt5": ((50, 54), (96, 99)), "sqrt8": ((65, 85), (104, 124))}
FIRST = 4
LAST = 2048
ANCHORS = (14, 18, 32, 128)
DEPTH = 16
RUN_CAPS = (0, 2, 4)
PARAMETERS = {
    "cut_limits": [FIRST, LAST],
    "anchored_tree_depth": DEPTH,
    "anchored_tree_starts": list(ANCHORS),
    "anchored_tree_run_caps": list(RUN_CAPS),
    "root_arcs_percent": {name: list(values[2]) for name, values in ROOTS.items()},
    "lifted_w_arcs_percent": {name: [list(arc) for arc in arcs] for name, arcs in LIFTED_W.items()},
}
STAGES = (*ROOTS, *(name + "-tree" for name in ROOTS), "controls")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def norm(p, h, name):
    b, c, _ = ROOTS[name]
    return p * p + b * h * p + c * h * h


def floor_root(h, name):
    b, c, _ = ROOTS[name]
    discriminant = b * b - 4 * c
    return (isqrt(discriminant * h * h) - h * b) // 2


def inside(residue, h, bounds):
    low, high = bounds
    return low * h <= 100 * residue <= high * h


def columns(digits, m, tail_total, h):
    """Return W_(m+1), W_(m+2) and the scaled contribution from later columns."""
    w1 = sum(digits[j] * digits[m + 1 - j] for j in range(1, m + 1))
    w2 = sum(digits[j] * digits[m + 2 - j] for j in range(2, m + 1))
    return w1, w2, tail_total - w1 * (h // 3) - w2 * (h // 9)


def advance_tail(tail, w1, a, p, h, leading):
    return 9 * tail - 3 * h * w1 + 6 * a * (p - h * leading) + a * a


def tables(name):
    denominators = [3 ** m for m in range(LAST + 3)]
    floors = [floor_root(h, name) for h in denominators]
    carries = [floor_root(2 * h, name) - 2 * p for h, p in zip(denominators, floors)]
    nearest = [p + c for p, c in zip(floors, carries)]
    digits = [floors[0], *(floors[m] - 3 * floors[m - 1] for m in range(1, LAST + 3))]
    balanced = [0, *(nearest[m] - 3 * nearest[m - 1] for m in range(1, LAST + 3))]
    require(all(c in (0, 1) for c in carries), name + " carry range")
    require(all(a in (-1, 0, 1) for a in balanced), name + " balanced trit")
    return denominators, floors, carries, nearest, digits, balanced


def flags(name, denominators, nearest, digits, balanced):
    b, c, _ = ROOTS[name]
    disc = b * b - 4 * c
    positions = [m for m in range(1, LAST + 1) if balanced[m]]
    result = {}
    for i, j, k, ell in zip(positions, positions[1:], positions[2:], positions[3:]):
        h = denominators[i]
        q = norm(nearest[i], h, name)
        scaled = 3 ** (j - i) * abs(q)
        high = (2 * scaled) ** 2 >= (2 * h + 1) ** 2 * disc
        low = (6 * scaled) ** 2 <= (4 * h - 3) ** 2 * disc
        require(not high or digits[j] == 1, name + " high flag")
        require(not low or digits[k] == 1, name + " low flag")
        if digits[j] == 1 and not high:
            require(k - j >= i, name + " missed flag gap")
        result[i] = [j, k, ell, q, int(high), int(low), digits[j]]
    return result


def genuine(name):
    powers, floors, carries, nearest, digits, balanced = tables(name)
    normalized = flags(name, powers, nearest, digits, balanced)
    b, c, own_arc = ROOTS[name]
    rows = []
    counts = {str(a): Counter() for a in (0, 1, 2)}
    first = {}
    deepest = {}
    tail = 0
    high_coeff_sum = floors[0] ** 2
    for m in range(1, LAST + 1):
        h, p = powers[m], floors[m]
        a = digits[m]
        # Shift the previous integer sum by 3 and move the first old column across.
        if m == 1:
            tail = a * a
            high_coeff_sum = 3 * high_coeff_sum + 2 * digits[0] * a
        else:
            tail = advance_tail(tail, w1, a, floors[m - 1], powers[m - 1], digits[0])
            high_coeff_sum = 3 * high_coeff_sum + w1 + 2 * digits[0] * a
        w1, w2, late = columns(digits, m, tail, h)
        if m < FIRST:
            continue
        square = p * p
        require(square == high_coeff_sum * h + tail and late >= 0, name + " convolution")
        residue = square % h
        next_trit, after = digits[m + 1:m + 3]
        group = counts[str(next_trit)]
        group["cuts"] += 1
        group[f"after_{after}"] += 1
        group[f"carry_{carries[m]}{carries[m + 1]}"] += 1
        own = inside(residue, h, own_arc)
        common = inside(residue, h, (5, 45))
        if own and next_trit == 0:
            require(after == 1, name + " primary residue arc")
        index = (m + 2) // 2
        shape = m % 2 == 0 and digits[index] == 2 and w1 == 0 and w2 == 4
        pattern = shape and 180 * late <= h
        if pattern:
            require(common, name + " coordinator arc arithmetic")
        tests = {"own_arc": own, "common_arc": common, "shape": shape, "pattern": pattern}
        for label, passed in tests.items():
            if passed:
                group[label] += 1
                key = f"{next_trit}:{label}:after_{after}"
                first.setdefault(key, m)
                deepest[key] = m
                if m % 2 == 0:
                    group[label + "_even"] += 1
                if digits[m] == 2:
                    group[label + "_prev2"] += 1
                    if m % 2 == 0:
                        group[label + "_even_prev2"] += 1
        n = m // 2
        power, prefix = powers[m - n], floors[n]
        v = p - power * prefix
        mixed, low = 2 * power * prefix * v, v * v
        require(0 <= v < power and (mixed + low) % h == residue, name + " two-cut cross term")
        # s*(2P*u+u^2) = constant - B*{3^m*x}, for u={3^n*x}.
        s = powers[m - 2 * n]
        cross = [n, prefix, power, v, mixed, low, s, -s * prefix * prefix - b * p - c * h, -b]
        carry_w = None
        if name in COMPANIONS:
            other, k = COMPANIONS[name]
            y = floor_root(h, other)
            carry = carries[m]
            require(y == 2 * p + k * h + carry, name + " companion floor")
            a_y = floor_root(2 * h, other) - y
            delta = a_y - 2 * nearest[m] - k * h
            expected = 4 * norm(nearest[m], h, name) + delta * (4 * nearest[m] + 2 * b * h) + delta * delta
            require(norm(a_y, h, other) == expected, name + " companion centered norm")
            y_digit = floor_root(3 * h, other) - 3 * y
            require(y_digit == 2 * next_trit + carries[m + 1] - 3 * carry, name + " carried digit")
            group[f"companion_next_{y_digit}"] += 1
            carry_w = [y, a_y, delta, y_digit]
        else:
            source, k = SOURCE[name]
            incoming = p - 2 * floor_root(h, source) - k * h
            lift = norm(p, h, name) % (2 * h)
            require(incoming in (0, 1) and lift % 2 == incoming, name + " same-cut carry lift")
            group[f"incoming_{incoming}"] += 1
            lifted_hit = next_trit == 0 and any(inside(2 * h - lift, h, arc) for arc in LIFTED_W[name])
            if lifted_hit:
                require(after == 1, name + " lifted norm arc")
                group["lifted_arc"] += 1
                first.setdefault("lifted_arc", m)
                deepest["lifted_arc"] = m
            carry_w = [incoming, lift]
        rows.append([
            m, p, next_trit, after, w1, w2, residue, late, cross, carries[m],
            norm(nearest[m], h, name), normalized.get(m), carry_w,
        ])
    high = sum(row[4] for row in normalized.values())
    low = sum(row[5] for row in normalized.values())
    ones = digits[1:LAST + 1].count(1)
    require(0 <= ones - high <= 3 + 2 * LAST.bit_length(), name + " aggregate flag bound")
    return {
        "next_digit": counts, "first": first, "deepest": deepest,
        "all_digits": [digits[1:LAST + 1].count(a) for a in range(3)],
        "windows": len(normalized), "high": high, "low": low,
        "misses_in_complete_windows": sum(row[6] == 1 and not row[4] for row in normalized.values()),
        "ones_minus_high": ones - high,
    }, rows


def residue_reject(name, p, h, suffix, parity=None):
    if suffix // 3 % 3 != 0 or suffix % 3 == 1:
        return False
    if inside((p * p) % h, h, ROOTS[name][2]):
        return True
    if parity is None or name not in LIFTED_W:
        return False
    lift = norm(p, h, name) % (2 * h)
    require(lift % 2 == parity, name + " parity lift")
    return any(inside(2 * h - lift, h, arc) for arc in LIFTED_W[name])


def tree_counts(name, n, cap):
    companion_is_avoider = name in LIFTED_W
    if companion_is_avoider:
        other, k = SOURCE[name]
    else:
        other, k = COMPANIONS[name]
    initial_h = 3 ** n
    states = [(floor_root(initial_h, name), -1, 0)]
    levels = []
    for depth in range(1, DEPTH + 1):
        h = initial_h * 3 ** (depth - 2) if depth >= 2 else initial_h
        next_level = []
        rejects = Counter()
        for prefix, last, run in states:
            for digit in (0, 2):
                run_length = run + 1 if digit == last else 1
                if cap and run_length > cap:
                    rejects["run"] += 1
                    continue
                p = 3 * prefix + digit
                if depth >= 2:
                    m_floor = p // 9
                    parity = (m_floor - k * h) % 2 if companion_is_avoider else None
                    if residue_reject(name, m_floor, h, p, parity):
                        rejects["own"] += 1
                        continue
                    if companion_is_avoider:
                        x_m = (m_floor - k * h) // 2
                        x_end = (p - 9 * k * h) // 2
                        reject = residue_reject(other, x_m, h, x_end)
                    elif depth >= 3:
                        short_h = h // 3
                        y_m = 2 * (p // 27) + k * short_h + (p // 9 % 3) // 2
                        y_end = 2 * (p // 3) + k * h + digit // 2
                        reject = residue_reject(other, y_m, short_h, y_end, (p // 9 % 3) // 2)
                    else:
                        reject = False
                    if reject:
                        rejects["companion"] += 1
                        continue
                next_level.append((p, digit, run_length))
        require(len(next_level) + sum(rejects.values()) == 2 * len(states), name + " tree census")
        levels.append([depth, len(next_level), rejects["run"], rejects["own"], rejects["companion"]])
        states = next_level
    return levels


def controls():
    rows = []
    sparse = []
    position = 28
    while position <= LAST + 2:
        sparse.append(position)
        position *= 2
    for name in ROOTS:
        visits = Counter()
        first = {}
        for m in range(14, LAST + 1):
            h = 3 ** m
            p = sum(2 * 3 ** (m - pos) for pos in sparse if pos <= m)
            residue = p * p % h
            next_a = 2 * int(m + 1 in sparse)
            next_b = 2 * int(m + 2 in sparse)
            if m in sparse:
                require(100 * residue < h, "sparse control at 20")
                visits["sparse_20"] += 1
            raw = inside(residue, h, ROOTS[name][2])
            visits["sparse_any_zero_arc"] += raw and next_a == 0
            if raw and next_a == 0:
                first.setdefault("sparse_any_zero_arc", [m, next_b])
        rows.append([name, visits, first])
    m, i = 54, 28
    h = 3 ** m
    digits = [2 * int(j == i) for j in range(m + 1)]
    total = 4 * 3 ** (m - 2)
    w1, w2, tail = columns(digits, m, total, h)
    require((w1, w2, tail) == (0, 4, 0) and inside(total, h, (5, 45)), "isolated diagonal")
    require(m + 1 not in sparse and m + 2 in sparse, "sparse control next trit")
    return {
        "isolated_diagonal": [m, i, w1, w2, tail],
        "sparse_next_at_m_plus_2": 2,
        "sparse_census": rows,
    }, rows


def compute(stage):
    if stage in ROOTS:
        return genuine(stage)
    if stage == "controls":
        return controls()
    name = stage.removesuffix("-tree")
    rows = [[n, cap, tree_counts(name, n, cap)] for n in ANCHORS for cap in RUN_CAPS]
    return {
        "columns": ["depth", "survivors", "run_rejects", "own_rejects", "companion_rejects"],
        "final": [[n, cap, levels[-1][1]] for n, cap, levels in rows],
    }, rows
