"""Exact Phase 58 B2 replay. Run with python -I -B, optionally with -O."""

import ast
import sys
from collections import Counter
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, lcm, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit_source():
    tree = ast.parse(Path(__file__).read_bytes())
    forbidden = {"float", "complex"}
    for node in ast.walk(tree):
        check(not isinstance(node, (ast.Div, ast.Assert)), "forbidden AST node")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, ast.Name):
            check(node.id not in forbidden, "inexact name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden, "inexact attribute")


def floor_interval(lo, hi):
    check(lo < hi and floor(lo) == ceil(hi) - 1, "ambiguous open interval")
    return floor(lo)


def digit(x):
    return floor(4 * x) % 4


def odd_part(k):
    return k // (k & -k)


def powers_of_three(limit):
    k = 3
    while k <= limit:
        yield k
        k *= 3


def rays(d, cutoff, effective):
    j = 0
    while True:
        m = d << j
        s = m + j
        if (s if effective else m) > cutoff:
            return
        yield F(1, d << s)
        j += 1


def phase_head(i, effective):
    return (1 << i) * sum(term for d in (5, 7) for term in rays(d, i, effective))


def totals(depth):
    # All gaps are strict. The positive omitted Taylor tail is below 2^-depth.
    x = sum(F(1, k << k) for k in range(1, depth + 1))
    upper = F(1, 1 << depth)
    core = sum(F(1, k << k) for k in powers_of_three(depth))
    filt = sum(term for d in (5, 7) for term in rays(d, depth, True))
    # At each effective exponent the sum of the two possible coefficients is < 1.
    return x, core, filt, upper


def coprime_head(mask, t):
    u = mask << (t + 3)
    a = F(u, 3 * u + 1)
    m = 2 * ((t + 7) // 4)
    value = 2 * sum(a ** k * F(1, k) for k in range(1, 2 * m, 2))
    check(gcd(value.denominator, mask) == 1, "atanh mask")
    return value


def three_node(depth):
    # (9/8)(27/25)^2(10/9)^4 = 2. Sum the three positive geometric majorants.
    r = (depth + 2) // 3
    head, error = F(0), F(0)
    for weight, a, b in ((1, 1, 9), (2, 2, 27), (4, 1, 10)):
        node = F(a, b)
        head += weight * sum(node ** k * F(1, k) for k in range(1, r + 1))
        error += weight * node ** (r + 1) * F(b, (b - a) * (r + 1))
    return head, error


def odd_recovery():
    rows = []
    for i in range(10, 33, 2):
        e = lcm(*range(1, i + 1))
        two = 1 << (i.bit_length() - 1)
        odd = e // two
        core_indices = set(powers_of_three(i))
        core = sum(F(1 << (i - k), k) for k in core_indices)
        removed = phase_head(i, False)
        kept = [k for k in range(1, i + 1)
                if k not in core_indices and odd_part(k) not in (5, 7)]
        y = sum(F(1 << (i - k), k) for k in kept)
        a = e * y
        check(a.denominator == 1, "head lattice")
        v2 = sum((e // k) << (i - k) for k in kept if i - k < two.bit_length() - 1) % two
        theta = F(v2, two)
        look = (odd - 1).bit_length() + 2
        companion = (1 << i) * coprime_head(odd, i + look)
        future = sum(F(1, (i + k) << k) for k in range(1, look + 1))
        k_abs = floor(odd * (companion - core - removed - future) - theta + F(1, 2))
        j = k_abs % odd
        check(two * k_abs + v2 == a, "unwrapped recovery")
        check(F(j + theta, odd) == y % 1, "literal odd lift")
        rows.append(i)
    return len(rows)


def open_digit(x, e):
    return floor_interval(4 * (x - e), 4 * (x + e)) % 4


def entropy_exceeds(table, ratio):
    # exp(N H(B|C)) computed before taking an Nth root.
    cols = Counter()
    for (_, c), count in table.items():
        cols[c] += count
    n = sum(cols.values())
    return (prod(k ** k for k in cols.values()) * ratio.denominator ** n
            > prod(k ** k for k in table.values()) * ratio.numerator ** n)


def run_literal(q):
    depth = 3 * q + 40
    x, core, filt, err = totals(depth)
    other, other_err = three_node(depth)
    source = set(powers_of_three(depth))
    # An independent direct Taylor subsum for Z uses the index m, not its exponent s.
    z = sum(F(1, k << k) for k in range(1, depth + 1)
            if k not in source and odd_part(k) not in (5, 7))
    stats = Counter()
    table = Counter()
    last_segment = None
    word = true_word = length = 0
    y = sum(F(1 << (q - 1 - k), k) for k in range(1, q)
            if k not in source and odd_part(k) not in (5, 7))
    for i in range(q + 1, 3 * q, 2):
        scale = 1 << i
        y = 4 * y + sum(F(1 << (i - k), k) for k in (i - 1, i)
                        if k not in source and odd_part(k) not in (5, 7))
        g = sum(F(scale, k << k) for k in powers_of_three(i))
        b = floor_interval(12 * scale * core, 12 * scale * (core + err)) % 4
        check(b == floor(12 * g) % 4, "true core label")
        c = open_digit(scale * (x - core), scale * err)
        other_floor = floor_interval(4 * scale * (other - core - err),
                                     4 * scale * (other + other_err - core))
        check(other_floor % 4 == c, "independent three-node restored digit")
        zh = digit_at_lower(scale * z, scale * err)
        check(zh == open_digit(scale * (x - core - filt), 2 * scale * err), "independent Z")
        h = phase_head(i, True)
        k = digit_at_lower(scale * z + h, scale * err)
        tail = scale * z - y
        check(F(1, 32 * q) < tail < tail + scale * err < F(1, q), "positive Taylor band")
        stats["rational"] += digit(y + h) == b
        delta_lo = scale * filt - h
        delta_hi = delta_lo + scale * err
        check(0 <= delta_lo < delta_hi < F(1, 4), "effective tail")
        rlo = 4 * (scale * z + h)
        raw_floor = floor_interval(rlo, rlo + 4 * scale * err)
        restored_floor = floor_interval(rlo + 4 * delta_lo,
                                        rlo + 4 * delta_hi + 4 * scale * err)
        check(restored_floor % 4 == c and restored_floor - raw_floor in (0, 1), "carry")
        segment = F(h, scale)
        if segment != last_segment:
            last_segment = segment
            word = true_word = length = 0
            stats["segments"] += 1
        word, true_word = 4 * word + k, 4 * true_word + c
        length += 1
        check((true_word - word) % (4 ** length) in (0, 1), "block carry")
        table[b, c] += 1
        stats["hits"] += c == b
        stats["raw"] += zh == b
        stats["phase"] += k == b
        stats["cross"] += k != c
    check(sum(table.values()) == q, "incomplete packet")
    return (q, stats["hits"], stats["raw"], stats["phase"], stats["cross"],
            stats["rational"], stats["segments"], int(entropy_exceeds(table, F(16, 5))))


def digit_at_lower(x, width):
    return floor_interval(4 * x, 4 * (x + width)) % 4


def rough_lcm(k):
    value = lcm(*range(1, k + 1))
    for p in (2, 3, 5, 7):
        while value % p == 0:
            value //= p
    return value


def field_control():
    # J=5 gives a small insertion of exactly the same arithmetic type.
    # q=243 does not satisfy the narrower asymptotic ratio hypothesis.
    q, i0, left, right = 243, 244, 280, 336
    x, core, filt, err = totals(800)
    fresh = [p for p in range(i0 - 1, 3 * q + 1)
             if all(p % k for k in range(2, isqrt(p) + 1))]
    multiplier = 9 * prod(fresh)
    result = []
    for order in (rough_lcm(i0), rough_lcm((i0 + 2) // 3)):
        entry_near = floor_interval(order * (1 << i0) * x + F(1, 2),
                                    order * (1 << i0) * (x + err) + F(1, 2))
        entry_class = (-entry_near) % order
        entry_length = 62 if order == rough_lcm(i0) else 31
        for s in range(entry_length):
            i = i0 + 2 * s
            scale = 1 << i
            zeta = F((4 ** s * entry_class) % order, order)
            b = floor_interval(12 * scale * core, 12 * scale * (core + err)) % 4
            check(open_digit(scale * (x - core) + zeta, scale * err) != b,
                  "original BA entry control")
        unit = 1 << (left - i0)
        near = floor_interval(order * (1 << left) * x + F(1, 2),
                              order * (1 << left) * (x + err) + F(1, 2))
        rep = multiplier * ((-near * pow(multiplier * unit, -1, order)) % order)
        shift = F(rep, order << i0)
        check(all(shift.numerator % p == 0 for p in fresh), "fresh anchors")
        check(shift.denominator % 3 != 0 and shift.numerator % 9 == 0, "ternary anchor")
        check(rep % order != 0, "vacuous phase control")
        seen = Counter()
        for i in range(left, right + 1, 2):
            scale = 1 << i
            g = sum(F(scale, k << k) for k in powers_of_three(i))
            b = floor_interval(12 * scale * core, 12 * scale * (core + err)) % 4
            total = scale * (x + shift)
            center = floor(total + F(1, 2))
            check(abs(total - center) + scale * err < F(1, 200 * q), "single origin")
            c = open_digit(total - scale * core, scale * err)
            check(c == digit(-g) and c != b, "restored off-diagonal")
            if i <= 288 or i >= 328:
                post = i >= 328
                alpha = F(pow(2, i - 326, 5), 5) if post else F(0)
                check(phase_head(i, True) % 1 == alpha, "insertion phase")
                check(phase_head(i, False) % 1 == alpha, "Taylor insertion phase")
                s15 = sum(rays(15, i, True)) * scale
                check(s15 % 1 == F((11 * pow(2, i - 244, 15)) % 15, 15), "surviving 15")
                raw = open_digit(total - scale * (core + filt), 2 * scale * err)
                check(raw == digit(-g - alpha), "filtered control")
                old_head = sum(F(1 << (i - k), k) for k in range(1, i + 1)) - g
                calibrated = old_head - phase_head(i, False) + phase_head(i, True)
                if digit(calibrated + scale * shift) != c:
                    gap = (4 * (-g)) % 1
                    check(min(gap, 1 - gap) <= F(8, q), "calibrated control boundary")
                seen[post] += raw == b
        result.append((order.bit_length(), seen[False], seen[True]))
    return result


def cell_controls():
    off = Counter()
    post = Counter()
    changes = 0
    for t in range(60):
        z = F(2 * t + 1, 120)
        b, c = digit(3 * z), digit(-z)
        off[b, c] += 1
        for a in (F(1, 5), F(4, 5)):
            d = digit(-z - a)
            post[b, d] += 1
            changes += d != c
    check(len(off) == 12 and all(i != j and v == 5 for (i, j), v in off.items()),
          "twelve off-diagonal cells")
    check(not entropy_exceeds(off, F(3)) and entropy_exceeds(off, F(299, 100)),
          "off-diagonal endpoint")
    expected = (10, 8, 4, 8)
    check(all(post[b, c] == expected[(b - c) % 4] for b in range(4) for c in range(4)),
          "mixed raw table")
    check(entropy_exceeds(post, F(16, 5)) and changes == 96, "false raw surplus")
    # All words up to length six, including a carry onto the exact upper boundary.
    count = 0
    for length in range(1, 7):
        radix = 4 ** length
        for w in range(radix):
            old = F(2 * w + 1, 2 * radix)
            new = old + F(1, 2 * radix)
            digits = [(digit(4 ** j * old), digit(4 ** j * new)) for j in range(length)]
            diff = [j for j, pair in enumerate(digits) if pair[0] != pair[1]]
            first = diff[0]
            check(diff == list(range(first, length)), "carry positions")
            check(digits[first][1] == (digits[first][0] + 1) % 4
                  and all(pair == (3, 0) for pair in digits[first + 1:]), "carry digits")
            count += 1
    return count


def lacunary_controls():
    for d in (5, 7, 15):
        a = 1
        for j in range(1, 4229 + 1):
            a = (a * pow(2, (d << (j - 1)) + 1, d) + 1) % d
            if (j - 5) % 12 == 0 and d in (5, 7):
                check(a == 0, "joint reset")
            if j % 12 == 4 and d == 15:
                check(a == 11, "composite survivor")
    # Find the first true ratio without generating a packet of that size.
    m, q = 1, 3
    for j in range(5, 4230, 12):
        u = 1 << j
        while 5 * q <= 36 * u:
            m, q = m + 1, 3 * q
        if 5 * q < 37 * u:
            check((m, j) == (2670, 4229), "ratio witness")
            return m, j
    raise ArithmeticError("missing ratio witness")


def short_tail_controls():
    # Rational periodic orbits with long zero runs. Pick the tail adversarially
    # from the permitted band, depending on the target label of this row.
    q = 3 ** 7
    i0 = q + 1
    g = sum(F(1 << (i0 - k), k) for k in powers_of_three(i0))
    residue = int(3 * g * (q // 3)) % (q // 3)
    labels = []
    for _ in range(q):
        labels.append(4 * residue // (q // 3))
        residue = (4 * residue) % (q // 3)
    h = (q.bit_length() - 1) // 4
    wide = labels + labels[:h]
    words = Counter(tuple(wide[k:k + h]) for k in range(q))
    check(all(abs(words[w] * 4 ** h - q) <= 9 * 4 ** h for w in words)
          and len(words) == 4 ** h, "clock word grid")
    gains = [int(b == 0) - int(b == 3) for b in labels]
    maxima = []
    for n in range(q):
        partial = maximum = 0
        for j in range(h):
            partial += gains[(n + j) % q]
            maximum = max(maximum, abs(partial))
        maxima.append(maximum)
    result = []
    for period in (11, 23):
        x = F(1, 4 ** period - 1)
        hits = raw_hits = crossings = runs = predicted = 0
        active = []
        previous = False
        for n, b in enumerate(labels):
            r = (4 * x) % 1
            tail = F(1, 31 * q) if b == 0 else F(1, q + 1)
            candidate = r < F(4, q)
            runs += candidate and not previous
            active.append(candidate)
            predicted += candidate * gains[n]
            previous = candidate
            c, raw = digit(x), digit(x - tail)
            hits += b == c
            raw_hits += b == raw
            crossings += c != raw
            check((c != raw) == (r < 4 * tail), "signed Taylor crossing")
            x = r
        check(abs(hits - raw_hits - predicted) <= 5 * runs, "transition rows")
        for n in range(q):
            flags = [active[(n + j) % q] for j in range(h)]
            parts = int(flags[0]) + sum(b and not a for a, b in zip(flags, flags[1:]))
            check(parts <= 2, "cyclic short-window intersections")
        check(h * abs(predicted) <= 4 * sum(maxima), "short-word count domination")
        result.append((period, crossings, runs, hits, raw_hits))
    return result


def main():
    audit_source()
    output = [
        "Phase 58 B2 | exact integer and rational replay",
        f"first ratio (a,J)={lacunary_controls()}",
        f"coprime unwrapped odd recoveries={odd_recovery()}",
        f"carry words={cell_controls()} | offdiag=12 | post raw hits=40/120 | crossings=96/120",
        "q,true,unrestored,phase_restored,boundary_changes,rational,blocks,H_true>log(16/5)",
    ]
    for q in (9, 27, 81, 243):
        output.append(",".join(map(str, run_literal(q))))
    output.append(f"paired q=243 (grid bits,pre raw hits,post raw hits)={field_control()}")
    output.append(f"crowded q=2187 (period,crossings,runs,true,raw)={short_tail_controls()}")
    sys.stdout.buffer.write(("\n".join(output) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
