"""Phase 59 B2. Exact local placed-hit, terminal-carry and fixed-origin checks."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def check(ok, what):
    if not ok:
        raise ValueError(what)


def safe(source):
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            return False
        if getattr(node, "id", "") in banned or getattr(node, "attr", "") in banned:
            return False
    return True


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def digit(x):
    return floor(4 * x) % 4


def fixed_floor(lo, hi):
    check(lo <= hi and floor(lo) == floor(hi), "floor not isolated")
    return floor(lo)


def core_indices(q):
    m = 3
    while m <= q:
        yield m
        m *= 3


def label(q, j):
    return (-12 * pow(4, j, q) // q) % 4


def clock_tests():
    for a in range(2, 11):
        q = 3**a
        g = sum((q // m) * pow(2, q + 1 - m, q) for m in core_indices(q)) % q
        check(g == q - 1, "entry unit")
        for j in range(q):
            check((12 * g // q) % 4 == label(q, j), "whole packet clock")
            g = 4 * g % q
    q = 9
    for a in range(2, 3307):
        h = (q.bit_length() - 1) // 2 - 1
        scale = 4**h
        exponent = 2 * h + 1
        if exponent % 12 == 5 and 192 * scale < 13 * q and 5 * q < 74 * scale:
            break
        q *= 3
    check((a, exponent, h, q) == (3306, 5237, 2618, 3**3306), "first narrow strip")
    for copy in range(9):
        start = 1 + copy * (q // 9)
        g = -pow(4, start, q) % q
        for _ in range(h):
            check((12 * g // q) % 4 == 3, "placed run")
            g = 4 * g % q
        check((12 * g // q) % 4 == 0 and (12 * ((16 * g) % q) // q) % 4 == 0,
              "two placed zeros")
        last_i = q + 1 + 2 * (start + h + 2)
        check(last_i < 3 * q and (4 * last_i <= 5 * q) == (copy < 2), "packet placement")
    return a, exponent, h


def contains_three(word, length):
    for _ in range(length):
        if word % 4 == 3:
            return True
        word //= 4
    return False


def insertions(first, h):
    # At row first+2j the exact head is 4**j * y + offsets[j].
    offsets = [F(0)]
    for i in range(first + 2, first + 2 * h + 1, 2):
        offsets.append(4 * offsets[-1] + F(2, i - 1) + F(1, i))
    return offsets


def placed(y, h, last_offset):
    p = floor(4**h * y)
    return contains_three(p, h) or digit(4**h * y + last_offset) == 0


def bad_intervals(h, last_offset):
    scale = 4**h
    for p in range(scale):
        if not contains_three(p, h):
            yield ((p + F(1, 4) - last_offset) * F(1, scale),
                   (p + 1 - last_offset) * F(1, scale))


def interval_tests():
    total = 0
    for h in range(1, 5):
        q = next(3**a for a in range(2, 12) if 3**a > 8 * 4**h)
        offsets = insertions(q + 3, h)
        intervals = list(bad_intervals(h, offsets[-1]))
        check(len(intervals) == 3**h and sum(b - a for a, b in intervals) == F(3, 4)**(h + 1),
              "exceptional intervals")
        # Every possible discontinuity of the independent row tests, the
        # frozen prefix test and the exceptional intervals, plus each open cell.
        cuts = {F(0), F(1)}
        for j, offset in enumerate(offsets):
            for k in range(4**(j + 1)):
                cuts.add(((F(k, 4) - offset) * F(1, 4**j)) % 1)
        cuts.update(F(k, 4**h) for k in range(4**h))
        cuts.update(x for pair in intervals for x in pair)
        ordered = sorted(cuts)
        probes = list(ordered) + [(a + b) * F(1, 2) for a, b in zip(ordered, ordered[1:])]
        for y in probes:
            raw = [digit(4**j * y + off) for j, off in enumerate(offsets)]
            hit = 3 in raw[:-1] or raw[-1] == 0
            check(placed(y, h, offsets[-1]) == hit, "row-wise equivalence")
            check(hit != any(a <= y % 1 < b for a, b in intervals), "exceptional cylinders")
        total += len(probes)
        for mask, stride, seed in ((221, 13, F(3, 8)), (385, 5, F(7, 9)), (81, 1, F(0))):
            for residue in range(stride):
                expected = sum(ceil((mask * b - seed - residue) * F(1, stride))
                               - ceil((mask * a - seed - residue) * F(1, stride))
                               for a, b in intervals)
                actual = sum(not placed((k + seed) * F(1, mask), h, offsets[-1])
                             for k in range(residue, mask, stride))
                check(actual == expected, "each numerator congruence class")
    return total


def paired_volume_tests():
    # Intersect the actual preimages with the first bad set on one circle.
    # The shift need not be dyadic or integral.
    h, gap = 2, 4
    first = list(bad_intervals(h, insertions(246, h)[-1]))
    second = list(bad_intervals(h, insertions(254, h)[-1]))
    multiplier = 4**gap
    for lag in (F(0), F(3, 7), F(-11, 9)):
        mass = F(0)
        for lo, hi in first:
            for a, b in second:
                for k in range(floor(multiplier * lo + lag - b),
                               ceil(multiplier * hi + lag - a) + 1):
                    left = max(multiplier * lo, k + a - lag)
                    right = min(multiplier * hi, k + b - lag)
                    mass += max(F(0), right - left) * F(1, multiplier)
        check(mass == F(3, 4)**(2 * (h + 1)), "same-origin intersection length")


def atanh_log(bits):
    # 2 atanh(1/3). At the first omitted coefficient the remaining Horner
    # value is below 9/8. Integer rounding is outward at every step.
    scale = 1 << bits
    lo, hi = 0, 2 * scale
    for j in reversed(range((bits + 2) // 3)):
        k = 2 * j + 1
        lo = scale // k + lo // 9
        hi = -((-scale) // k) - ((-hi) // 9)
    return F(2 * lo, 3 * scale), F(2 * hi, 3 * scale)


def modular_blocks(q):
    # A separate modular evaluation of each prescribed Taylor head. Each
    # rounded summand contributes less than one unit of fixed-point error.
    h = (q.bit_length() - 1) // 2 - 1
    unit = 1 << 80
    core = tuple(core_indices(q))
    if q == 3**10:
        log_low, log_high = atanh_log(q + 2 * (q // 9) + 4 * h + 100)
    results = []
    for j0 in (1, 1 + q // 9):
        first = q + 1 + 2 * j0
        scaled = sum((unit * pow(2, first - m, m)) // m for m in range(1, first + 1))
        scaled -= sum((unit * pow(2, first - m, m)) // m for m in core)
        low, high = F(scaled, unit), F(scaled + first - len(core), unit)
        offsets = insertions(first, h)
        labels = [label(q, j0 + j) for j in range(2 * h + 1)]
        check(labels[:h + 1] == [3] * h + [0] and first + 2 * (2 * h + 80) < 3 * q,
              "finite prescribed labels and noncore lookahead")
        length = 2 * h + 80
        extra = sum(F(1, (first + k) << k) for k in range(1, length + 1))
        tail = F(1, (first + length + 1) << length)
        raw = [fixed_floor(4**(j + 1) * low + 4 * offset,
                           4**(j + 1) * high + 4 * offset) % 4 for j, offset in enumerate(offsets)]
        literal = [fixed_floor(4**(j + 1) * (low + extra), 4**(j + 1) * (high + extra + tail)) % 4
                   for j in range(2 * h + 1)]
        if q == 3**10:
            s = sum(F(1, m << m) for m in core)
            core_tail = F(2, (3 * q) << (3 * q))
            for j, value in enumerate(literal):
                factor = 4 << (first + 2 * j)
                check(fixed_floor(factor * (log_low - s - core_tail),
                                  factor * (log_high - s)) % 4 == value, "independent atanh log")
        fixed_floor(4**h * low, 4**h * high)
        check(placed(low, h, offsets[-1]) == placed(high, h, offsets[-1])
              == any(raw[j] == labels[j] for j in range(h + 1)), "placed modular numerator")
        hits = tuple(first + 2 * j for j in range(h + 1) if raw[j] == labels[j]
                     and 0 in labels[j + 1:j + h + 1])
        check(hits and all(any(literal[k] == labels[k] for k in range(j, j + h + 1))
                           for j in ((i - first) // 2 for i in hits)), "finite guarded witnesses")
        common = tuple(i for i in hits if literal[(i - first) // 2] == labels[(i - first) // 2])
        results.append((hits, common))
    return results


def symmetric_tests():
    total = 0
    for scale in (1, 4, 16, 64):
        minus, plus = F(1, 3 * scale), F(1, 5 * scale)
        for p in range(-2, 3):
            for center in (p, p + minus, p - plus, p + F(1, 2),
                           p + minus - F(1, 17 * scale), p - plus - F(1, 17 * scale)):
                lo, hi = center - minus, center + plus
                a, b = floor(scale * lo), floor(scale * hi)
                seen = floor(lo) % 4 != floor(hi) % 4
                r = center % 1
                check(seen == (a + 1 == b and b % scale == 0), "terminal divisibility")
                check(seen == (r < minus or 1 - r <= plus), "signed strips")
                total += 1
    return total


def companion(mask, t):
    # Directed Horner bounds for the Phase 58 polynomial with node u/v.
    u = mask << (t + 3)
    v = 3 * u + 1
    unit = 1 << (t + 12)
    low = high = 0
    for j in reversed(range(2 * ((t + 7) // 4))):
        k = 2 * j + 1
        low = unit // k + (u * u * low) // (v * v)
        high = -((-unit) // k) - ((-u * u * high) // (v * v))
    return F(2 * u * low, unit * v), F(2 * u * high, unit * v)


def packet_fixture(q):
    first, end, last = q + 1, 3 * q - 1, 2 * (5 * q // 8)
    e_lcm = lcm(*range(1, end + 1))
    mask = e_lcm // (e_lcm & -e_lcm)
    t = 3 * q + (mask - 1).bit_length() + 2
    f0, f1 = companion(mask, t)
    depth = end + 96
    terms = [F(0)] + [F(1, m << m) for m in range(1, depth + 1)]
    full = sum(terms)
    tail = F(1, (depth + 1) << depth)
    s = sum(terms[m] for m in core_indices(q))
    rest = full - sum(terms[m] for m in core_indices(depth))
    minus, plus = F(2, (3 * q) << (3 * q)), F(1, 1 << t)
    short_heads = []
    head = F(0)
    for i in range(1, end + 1):
        head += terms[i]
        if i >= first and i % 2 == 0:
            short_heads.append((1 << i) * (head - s))
    shifts = [F(0)]
    if q == 243:
        # The precise larger-grid finite lift used in BA-268's replay.
        # Also test BA-268's smaller asymptotic grid at this finite size.
        fresh = [p for p in range(first + 1, end + 2) if all(p % d for d in range(2, isqrt(p) + 1))]
        block = 9 * prod(fresh)
        for cutoff in (first, (first + 2) // 3):
            grid = lcm(*range(1, cutoff + 1))
            for p in (2, 3, 5, 7):
                while grid % p == 0:
                    grid //= p
            nearest = fixed_floor((grid << first) * full + F(1, 2),
                                  (grid << first) * (full + tail) + F(1, 2))
            z = block * ((-nearest * pow(block, -1, grid)) % grid)
            check(z % grid != 0 and z % block == 0 and mask % grid == 0, "fresh-compatible lift")
            shifts.append(F(z, grid << first))
    rows = []
    for delta in shifts:
        endpoints = [fixed_floor((4 << end) * (f0 - s + delta + offset),
                                 (4 << end) * (f1 - s + delta + offset))
                     for offset in (-minus, plus)]
        a, b = endpoints
        check(0 <= b - a <= 1, "adjacent terminal floors")
        true_word = fixed_floor((4 << end) * (rest + delta), (4 << end) * (rest + delta + tail))
        check(true_word in endpoints, "literal full packet")
        direct_carry = any(((a >> (end - i)) - (b >> (end - i))) % 4 for i in range(first, last + 1, 2))
        check(direct_carry == (b == a + 1 and b % (1 << (end - last)) == 0), "last W row")
        for f in (f0 + delta, f1 + delta):
            v = f.denominator
            residue = ((q << (last + 2)) * f.numerator + (v << (last + 1 - q))) % (q * v)
            check(direct_carry == (residue < (q * v << (last + 2)) * minus
                                   or q * v - residue <= (q * v << (last + 2)) * plus),
                  "signed numerator condition")
        labels = [label(q, j) for j in range(q)]
        true = [(true_word >> (end - first - 2 * j)) % 4 for j in range(q)]
        h = (q.bit_length() - 1) // 2 - 1
        size = (last - first) // 2 + 1
        heads = [x + (1 << (first + 2 * j)) * delta for j, x in enumerate(short_heads)]
        raw = [digit(x) for x in heads]
        guarded = [j for j in range(size) if labels[j] == raw[j] and 0 in labels[j + 1:j + h + 1]]
        for j in guarded:
            check(any(true[k] == labels[k] for k in range(j, j + h + 1)), "guard restoration")
        runs = placed_runs = 0
        for j in range(size):
            for length in range(1, h + 1):
                if j + length >= size or labels[j:j + length + 1] != [3] * length + [0]:
                    continue
                off = insertions(first + 2 * j, length)[-1]
                test = placed(heads[j], length, off)
                check(test == any(raw[k] == labels[k] for k in range(j, j + length + 1)),
                      "literal or translated placed block")
                i = first + 2 * j
                if q == 243:
                    seed_mod = (1 << (i.bit_length() - 1)) * (q // 3)
                    grid = lcm(*range(1, i + 1)) // 3
                    rem_mask = grid // seed_mod
                    numerator = grid * heads[j]
                    check(numerator.denominator == 1, "surviving numerator")
                    quotient, seed = divmod(floor(numerator), seed_mod)
                    sigma = F(seed, seed_mod)
                    excluded = any(ceil(rem_mask * left - sigma) <= quotient % rem_mask
                                   < ceil(rem_mask * right - sigma)
                                   for left, right in bad_intervals(length, off))
                    check(excluded != test, "designated residue bands")
                if not direct_carry:
                    prefix = (a >> (end - i - 2 * length)) % (4**(length + 1))
                    common = contains_three(prefix // 4, length) or prefix % 4 == 0
                    check(common == any(true[k] == labels[k] for k in range(j, j + length + 1)),
                          "agreeing fixed-word test")
                runs += 1
                placed_runs += test
        paired = []
        if q == 243:
            adv = sum(terms[:320]) - s
            for i in range(first, 337, 2):
                j = (i - first) // 2
                if delta and i <= last:
                    denominator = lcm(*range(1, i + 1)) // 3
                    two = 1 << (i.bit_length() - 1)
                    check((denominator * ((1 << i) * delta)) % (two * (q // 3)) == 0,
                          "full entry and propagated seed invariant")
                    check(((1 << i) * delta).denominator > 1, "literal fixed-anchor veto")
                if i <= last:
                    check(digit((1 << i) * (adv + delta)) == true[j], "long lookahead at 319")
                if delta:
                    paired.append(true[j] == digit(-(1 << i) * s))
            if delta:
                check(all(paired[:size + h]), "zero-match control throughout W and guard")
                check(all(paired) and all(true[j] != labels[j] for j in range(len(paired))),
                      "same-origin zero matches on both windows")
                check(not guarded and not placed_runs and not direct_carry, "control predicates on W")
        rows.append((size, sum(x == y for x, y in zip(true[:size], labels)), len(guarded),
                     runs, placed_runs, sum(paired)))
    return rows


def main():
    probes = ("2/3", "assert 0", "1.0", "1j", "float(1)", "complex(0)", "x.float", "x.complex")
    check(safe(Path(__file__).read_text(encoding="utf-8")) and all(not safe(p) for p in probes)
          and safe("2//3"), "AST restrictions")
    paired_volume_tests()
    lines = [f"first narrow strip (a,J,h)={clock_tests()}; nine blocks, two on W, clock only",
             f"complete boundary and open-cell probes={interval_tests()}; congruence counts passed",
             f"synthetic signed carry cases={symmetric_tests()}",
             "rows: (W size,literal-or-translated hits,guarded short hits,3-run/0 blocks,blocks hit,off-diagonal control rows equal to d(-G))"]
    for q in (9, 27, 81, 243):
        lines.append(f"q={q} {packet_fixture(q)}")
    for q in (3**10, 3**15):
        lines.append(f"q={q} two blocks (guarded short shifts,same-row true shifts)={modular_blocks(q)}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
