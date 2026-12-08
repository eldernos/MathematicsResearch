"""Dyadic log Taylor CRT rows, signed floors, and BA-260 translates."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, lcm


PACKETS = (1, 3, 9, 27, 81, 243, 729, 2187)
CONTROL_PACKETS = (243, 729, 2187)
MAX_I = 3 * PACKETS[-1] - 1
LOOKAHEAD = 96
BITS = MAX_I + 192
GRID = 1 << 40
PARAMETERS = {
    "packets": list(PACKETS),
    "control_packets": list(CONTROL_PACKETS),
    "control_last_offset": "floor(first_start/2)",
    "even_binary_cut_limits": [2, MAX_I],
    "tail_lookahead_cap": LOOKAHEAD,
    "independent_precision_bits": BITS,
    "clearance_report_grid_bits": 40,
}
STAGES = tuple("B" + str(q) for q in PACKETS)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fraction_pair(value):
    return [hex(value.numerator), hex(value.denominator)]


def floor_cell(value):
    return (4 * value.numerator) // value.denominator


def last_cell(value):
    return -((-4 * value.numerator) // value.denominator) - 1


def valuation_two(i):
    return (i & -i).bit_length() - 1


def independent_bounds():
    """Bracket log 2 by the atanh(1/3) series and S by its sparse series."""
    scale = 1 << BITS
    lower = 0
    terms = 0
    power = 3
    while power * (2 * terms + 1) <= 2 * scale:
        lower += (2 * scale) // (power * (2 * terms + 1))
        power *= 9
        terms += 1
    # Omitted term is below a grid unit; the following terms shrink by at least 9.
    total = lower, lower + terms + 2
    # 3^0=1 is generated here and dropped explicitly.
    indices = [1]
    while 3 * indices[-1] <= BITS:
        indices.append(3 * indices[-1])
    core_lo = sum((scale >> k) // k for k in indices[1:])
    core = core_lo, core_lo + len(indices) + 1
    return total, core


def heads(last):
    powers = set()
    q = 3
    while q <= last:
        powers.add(q)
        q *= 3
    e, v, g, q = 1, 0, 0, 1
    rows = [(e, v, g, q)]
    for i in range(1, last + 1):
        lifted = lcm(e, i)
        v = 2 * v * (lifted // e)
        g *= 2
        if i in powers:
            g = 3 * g + 1
            q = i
        else:
            v += lifted // i
        e, v = lifted, v % lifted
        rows.append((e, v, g, q))
    return powers, rows


def active_terms(i, t, powers):
    terms = []
    residue = 0
    for lag in range(min(i, t.bit_length())):
        k = i - lag
        v2 = valuation_two(k)
        if k not in powers and v2 > lag:
            terms.append(lag)
            residue += (t >> (v2 - lag)) * pow(k >> v2, -1, t)
    return terms, residue % t


def restored(i, phase, powers):
    """Find the signed floor before reducing the restored Taylor phase modulo 1."""
    correction = Fraction()
    for steps in range(LOOKAHEAD + 1):
        if steps and i + steps not in powers:
            correction += Fraction(1, (1 << steps) * (i + steps))
        lo = phase + correction
        hi = lo + Fraction(1, (1 << steps) * (i + steps + 1))
        cell = floor_cell(lo)
        if cell == last_cell(hi):
            return cell, steps, lo, hi
    raise ValueError(f"Taylor lookahead exhausted at {i}")


def intersect_clearance(lo, hi, cell):
    left = Fraction(cell, 4)
    right = Fraction(cell + 1, 4)
    return min(lo - left, right - hi), min(hi - left, right - lo)


def independent_phase(i, lo, hi, cell):
    unit = 1 << (BITS - i)
    low_cell = (4 * lo) // unit
    high_cell = -((-4 * hi) // unit) - 1
    require(low_cell == high_cell and low_cell % 4 == cell % 4, f"independent digit at {i}")
    zero = (low_cell // 4 - cell // 4) * unit
    return Fraction(lo - zero, unit), Fraction(hi - zero, unit)


def primes(lo, hi):
    return [p for p in range(max(5, lo | 1), hi + 1, 2)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def translate_control(q, rows, powers, total, core):
    first_i = q + 1
    w = (first_i // 2) // 2
    last_i = first_i + 2 * w
    e = rows[first_i][0]
    complement = e
    for p in (2, 3, 5, 7):
        while complement % p == 0:
            complement //= p
    fresh = primes(first_i - 1, last_i + 1)
    k = 9
    for p in fresh:
        k *= p
    unit = 1 << (BITS - first_i)
    first = (2 * total[0] * complement + unit) // (2 * unit)
    last = (2 * total[1] * complement + unit - 1) // (2 * unit)
    require(first == last, "ambiguous BA-260 translate rounding")
    j = k * (-first * pow(k, -1, complement) % complement)
    require((j + first) % complement == 0, "translate origin")
    require(complement % 3 != 0 and j % 9 == 0
            and all(complement % p != 0 and j % p == 0 for p in fresh), "fresh absolutes")
    require(20 * q * (4 ** w) < 2 * complement, "translate clearance")
    counts = Counter()
    records = []
    for i in range(first_i, last_i + 1, 2):
        e, v, _, _ = rows[i]
        offset = i - first_i
        shift_num = (j << offset) % complement
        phase = Fraction(v + shift_num * (e // complement), e) % 1
        require(e % complement == 0, "translate lattice")
        shifted = (v + shift_num * (e // complement)) % e
        require((shifted - v) % (e // complement) == 0, "translate projection")
        shift = Fraction(shift_num, complement)
        g, core_denom = rows[i + 2][2:]
        label = (3 * g // core_denom) % 4
        raw = floor_cell(phase)
        cell, steps, lo, hi = restored(i, phase, powers)
        literal_unit = 1 << (BITS - i)
        independent = (
            Fraction(total[0] - core[1], literal_unit) + shift,
            Fraction(total[1] - core[0], literal_unit) + shift,
        )
        require(floor_cell(independent[0]) == last_cell(independent[1])
                and floor_cell(independent[0]) % 4 == cell % 4, "independent translated digit")
        core_pred = (
            Fraction(-core[1], literal_unit),
            Fraction(-core[0], literal_unit),
        )
        require(floor_cell(core_pred[0]) == last_cell(core_pred[1])
                and floor_cell(core_pred[0]) % 4 == cell % 4, "zero predictor")
        counts["rows"] += 1
        counts["raw_hits"] += raw == label
        counts["restored_hits"] += cell % 4 == label
        counts["carry_changes"] += cell != raw
        records.append([i, raw, cell, label, steps, fraction_pair(lo), fraction_pair(hi)])
    require(counts["restored_hits"] == 0 and counts["raw_hits"] <= 60, "BA-260 control")
    return {
        "counts": counts, "first_i": first_i, "last_i": last_i,
        "fresh_primes": len(fresh), "complement": hex(complement), "j": hex(j),
    }, records


def compute(stage):
    q = int(stage[1:])
    powers, rows = heads(3 * q + LOOKAHEAD + 2)
    total, core = independent_bounds()
    remainder = total[0] - core[1], total[1] - core[0]
    counts = Counter()
    cells = defaultdict(lambda: [0, 0, 0, 0])
    all_cells = defaultdict(lambda: [0, 0, 0, 0])
    quartiles = [[0, 0, 0, 0] for _ in range(4)]
    exact_t = {}
    records = []
    extremes = {}
    corrections = []
    for i in range(q + 1, 3 * q, 2):
        e, v, _, _ = rows[i]
        t = 1 << (i.bit_length() - 1)
        m = e // t
        odd = v % m
        z = odd * pow(m, -1, t) % t
        j = (v - odd) // m
        terms, residue = active_terms(i, t, powers)
        require((residue - z) % t == j, f"dyadic CRT at {i}")
        single = i % 4 == 2 and terms == [0]
        if single:
            require(residue == t // 2 and j == (t // 2 - z) % t, f"single local term at {i}")
        g, core_denom = rows[i + 2][2:]
        label = (3 * g // core_denom) % 4
        core_unit = 1 << (BITS - i - 2)
        require(3 * core[0] // core_unit == (3 * core[1] - 1) // core_unit == 3 * g // core_denom,
                f"fourth label at {i}")
        phase = Fraction(v, e)
        raw = floor_cell(phase)
        cell, steps, lo, hi = restored(i, phase, powers)
        rlo, rhi = independent_phase(i, *remainder, cell)
        require(rlo < hi and lo < rhi, f"signed tube overlap at {i}")
        # Distances from the raw phase and the true remainder to any quarter boundary.
        raw_clearance = min(phase - Fraction(raw, 4), Fraction(raw + 1, 4) - phase)
        true_lb, true_ub = intersect_clearance(max(lo, rlo), min(hi, rhi), cell)
        for name, distance, upper in (
            ("raw", raw_clearance, raw_clearance),
            ("true", true_lb, true_ub),
        ):
            if name not in extremes or distance < extremes[name][1]:
                extremes[name] = (i, distance, upper)
        all_cells[t, z][label] += 1
        counts["rows"] += 1
        counts["raw_hits"] += raw == label
        counts["restored_hits"] += cell % 4 == label
        counts["carry_changes"] += cell != raw
        counts["i_mod_4_eq_2"] += i % 4 == 2
        counts["active_single_all_even"] += terms == [0]
        counts["single"] += single
        counts["single_raw_hits"] += single and raw == label
        counts["single_restored_hits"] += single and cell % 4 == label
        counts["single_carry_changes"] += single and cell != raw
        counts["max_lookahead"] = max(counts["max_lookahead"], steps)
        gate = label * t <= 4 * j and 4 * (j + 1) * (i + 1) + 4 * t <= (label + 1) * t * (i + 1)
        if gate:
            require(raw == cell % 4 == label, f"robust dyadic gate at {i}")
        counts["dyadic_gate"] += gate
        counts["single_dyadic_gate"] += gate and single
        if single:
            cells[t, z][label] += 1
            quartiles[4 * z // t][label] += 1
            key = str(t)
            exact_t[key] = exact_t.get(key, 0) + 1
        if cell != raw:
            corrections.append([i, int(single), label, raw, cell, steps])
        records.append([
            i, hex(e), hex(v), t, z, j, terms, residue, label, raw, cell, steps, int(gate),
            fraction_pair(raw_clearance), fraction_pair(lo), fraction_pair(hi),
            fraction_pair(true_lb), fraction_pair(true_ub),
        ])
    require(counts["rows"] == q, "packet size")
    if q == 2187:
        require(counts["raw_hits"] == 559 and counts["restored_hits"] == 558, "Phase 56 known counts")
    control = None
    if q in CONTROL_PACKETS:
        control, control_rows = translate_control(q, rows, powers, total, core)
        records.extend(control_rows)
    return {
        "counts": counts, "single_by_T": exact_t, "single_z_quartile_by_label": quartiles,
        "min_clearance_grid": {
            key: [i, (lo.numerator * GRID) // lo.denominator,
                  -((-hi.numerator * GRID) // hi.denominator)]
            for key, (i, lo, hi) in extremes.items()
        },
        "corrections": corrections, "control": control,
    }, [
        *records,
        ["single_contingency", [[t, z, counts] for (t, z), counts in sorted(cells.items())]],
        ["all_even_contingency", [[t, z, counts] for (t, z), counts in sorted(all_cells.items())]],
    ]
