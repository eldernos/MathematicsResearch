"""Exact checks for the Phase 59 exchange on the original logarithm head."""

import ast
from fractions import Fraction as F
from functools import cache
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            return False
        if any(getattr(node, field, "") in forbidden for field in ("id", "attr", "name")):
            return False
    return True


def floor(x):
    return x.numerator // x.denominator


def pinned(lo, hi):
    check(lo <= hi and floor(lo) == floor(hi), "floor not isolated")
    return floor(lo)


def height(q):
    return (q.bit_length() - 1) // 2 - 1


def clock(q, start, count):
    u = -pow(4, start, q) % q
    digits = []
    for _ in range(count):
        digits.append((12 * u // q) % 4)
        u = 4 * u % q
    return digits


def row_of_unit(unit, modulus):
    row, period, power = 0, 1, 3
    while power < modulus:
        power *= 3
        row = next(j for j in range(row, row + 3 * period, period)
                   if pow(4, j, power) == unit % power)
        period *= 3
    return row


def placements(q, length):
    # All copies modulo the label period, by upper-closed distance to phase 1.
    modulus, scale = q // 3, 4**length
    rows = []
    for unit in range(1, modulus // scale + 1, 3):
        if 4 * scale * unit > 3 * modulus:
            j = row_of_unit(unit, modulus)
            digits = clock(q, j, length + height(q) + 1)
            check(digits[:length + 1] == [3] * length + [0], "placed labels")
            later = digits[length + 1:]
            guard = later.index(0) + 1 if 0 in later else 0
            rows.append((j, guard))
    return sorted(rows)


def preferred(q):
    return next(guarded_blocks(q))


def guarded_blocks(q):
    h = height(q)
    for length in range(h, max(0, h - 4), -1):
        for j, guard in placements(q, length):
            if guard and 4 * (q + 1 + 2 * (j + length + guard)) <= 5 * q:
                yield j, length, guard


def clock_checks():
    full = []
    for a in range(3, 97):
        q, modulus = 3**a, 3**(a - 1)
        h = height(q)
        rows = placements(q, h)
        eligible = q >= 12 * 4**h
        check([j for j, _ in rows] == ([1] if eligible else []), "unique full run")
        if eligible:
            full.append(a)
        if a <= 11:
            digits = clock(q, 0, q // 9 + 2 * h)
            for s in range(max(1, h - 3), h + 1):
                explicit = [j for j in range(q // 9) if digits[j:j + s + 1] == [3] * s + [0]]
                check(explicit == [j for j, _ in placements(q, s)], "exhaustive cyclic starts")
        if a >= 5:
            preferred(q)
        if h >= 4:
            s = h - 3
            scale = 4**s
            unit = 1 + 3 * ((modulus // scale - 1) // 3)
            j = row_of_unit(unit, modulus)
            check(16 * scale * unit > 15 * modulus and scale * unit <= modulus
                  and clock(q, j, s + 2) == [3] * s + [0, 0], "uniform immediate guard")
    check(all(v - u in (4, 5) for u, v in zip(full, full[1:])), "full exponent gaps")
    return full


def offsets(first, length):
    values = [F(0)]
    for i in range(first, first + 2 * length, 2):
        values.append(4 * values[-1] + F(2, i + 1) + F(1, i + 2))
    return values


def has_three(word, length):
    return any((word >> (2 * j)) % 4 == 3 for j in range(length))


def missing(y, length, terminal_offset):
    base = 4**length * y
    return (not has_three(floor(base), length)
            and F(1, 4) <= base % 1 + terminal_offset < 1)


def splice(y, drift):
    length = len(drift)
    grid = 4**length * y
    base = floor(grid)
    word = []
    for j, offset in enumerate(drift):
        current = grid + 4**(length - j) * offset
        choice = base + int(current >= base + 1)
        check(floor(current) == choice, "one-unit carry")
        word.append((choice >> (2 * (length - j - 1))) % 4)
    return word


def interval_checks():
    count = 0
    for s in range(1, 5):
        first = 8 * 4**s + 2
        drift = offsets(first, s)
        eta = F(1, 2 * (first + 2 * s + 1))
        scale = 4**s
        D = drift[-1]
        tau = (D + eta) * F(1, scale)
        cuts = {F(0), F(1)}
        for j, off in enumerate(drift):
            for k in range(4**(j + 1)):
                cuts.add(((F(k, 4) - off) * F(1, 4**j)) % 1)
                cuts.add((F(k, 4**(j + 1)) - tau) % 1)
        cuts.update(F(k, scale) for k in range(scale + 1))
        ordered = sorted(cuts)
        joint_mass = F(0)
        for left, right in zip(ordered, ordered[1:]):
            for y in (left, (left + right) * F(1, 2)):
                raw = [floor(4 * (4**j * y + off)) % 4 for j, off in enumerate(drift)]
                true = [floor(4**(j + 1) * (y + tau)) % 4 for j in range(s + 1)]
                check(splice(y, drift) == raw, "direct independent short digits")
                short_miss = 3 not in raw[:-1] and raw[-1] != 0
                true_miss = 3 not in true[:-1] and true[-1] != 0
                check(short_miss == missing(y, s, D) and true_miss == missing(y, s, D + eta),
                      "shifted missing intervals")
                t = (scale * y) % 1
                joint = not has_three(floor(scale * y), s) and F(1, 4) - D <= t < 1 - D - eta
                check(joint == (short_miss and true_miss), "joint interval endpoints")
                if y != left and joint:
                    joint_mass += right - left
                count += 1
        check(joint_mass == F(3**s, scale) * (F(3, 4) - eta), "intersection length")
    return count


def core_through(limit):
    m = 3
    while m <= limit:
        yield m
        m *= 3


@cache
def head_interval(first):
    # Work modulo one whole integer, fixed across all rows of this block.
    unit = 1 << 80
    summed = sum((unit * pow(2, first - m, m)) // m for m in range(1, first + 1))
    core = list(core_through(first))
    summed -= sum((unit * pow(2, first - m, m)) // m for m in core)
    return F(summed, unit), F(summed + first - len(core), unit)


def finite_block(q, j, s):
    first, h = q + 1 + 2 * j, height(q)
    low, high = head_interval(first)
    drift = offsets(first, s)
    depth = 2 * (s + h) + 80
    check(first + depth < 3 * q, "positive tail uses retained slots")
    extra = sum(F(1, (first + k) << k) for k in range(1, depth + 1))
    error = F(1, (first + depth + 1) << depth)
    labels = clock(q, j, s + h + 1)
    raw = [pinned(4 * (4**r * low + off), 4 * (4**r * high + off)) % 4
           for r, off in enumerate(drift)]
    true = [pinned(4**(r + 1) * (low + extra), 4**(r + 1) * (high + extra + error)) % 4
            for r in range(s + h + 1)]
    check(splice(low, drift) == splice(high, drift) == raw, "certified splice")
    check(labels[:s + 1] == [3] * s + [0], "finite block word")
    pinned(4**s * low, 4**s * high)
    short_at = [r for r in range(s + 1) if raw[r] == labels[r]]
    true_at = [r for r in range(s + 1) if true[r] == labels[r]]
    for y, tau in ((low, extra), (high, extra + error)):
        check(missing(y, s, drift[-1]) == (not short_at)
              and missing(y, s, 4**s * tau) == (not true_at), "two strip tests")
    for r in short_at:
        if true[r] != labels[r]:
            check(true[r + 1:r + h + 1] == [0] * h, "carry restoration")
    return short_at, true_at


def large_control(q):
    # Bound the single BA-268 CRT lift symbolically, including a one-grid
    # move if nearest rounding would otherwise select the zero class.
    first, h = q + 1, height(q)
    last = 2 * (5 * q // 8)
    cutoff = (first + 2) // 3
    end = last + 2 * h
    bits = 8 * q.bit_length() + 80
    error = F(1, 1 << bits)
    check(end - first + 1 + 5 * (cutoff + 1).bit_length() - cutoff <= -bits - 2
          and end + 2 - 3 * q <= -bits - 2, "grid and endpoint clearance exponents")
    check(error + F(1, q + 2) < F(1, q) and error < F(1, 4 * q), "native tail clearance")
    size = (last - first) // 2 + 1
    check(size + h < q // 3, "first dangerous residue is beyond the guard")
    unit = 1
    for _ in range(size + h):
        numerator = 4 * unit
        label = (12 * (-unit % q) // q) % 4
        check(numerator % q >= 4 and numerator // q != label, "short and true off diagonal")
        unit = numerator % q
    blocks = {(1, h), (1 + q // 9, h), preferred(q)[:2]}
    for j, s in sorted(blocks):
        i = first + 2 * j
        length = 2 * s + 80
        check(i + length < 3 * q, "control tail cut")
        exact = sum(F(1, (i + k) << k) for k in range(1, length + 1))
        tail = F(1, (i + length + 1) << length)
        center = F(pow(4, j, q), q)
        lo, hi = center - error - exact - tail, center + error - exact
        T = 4**s
        pinned(T * lo, T * hi)
        drift = offsets(i, s)
        word = pinned(4 * T * (center - error), 4 * T * (center + error)) % (4 * T)
        labels = clock(q, j, s + 1)
        for y in (lo, hi):
            check(missing(y, s, drift[-1]), "translated short test in its exceptional interval")
            for native_tail in (exact, exact + tail):
                check(missing(y, s, T * native_tail), "translated genuine exceptional interval")
        raw = [pinned(4 * (4**r * lo + off), 4 * (4**r * hi + off)) % 4
               for r, off in enumerate(drift)]
        check(splice(lo, drift) == raw == splice(hi, drift)
              and all(x != b for x, b in zip(raw, labels, strict=True))
              and not has_three(word // 4, s) and word % 4 != 0, "translated common-word miss")
    return f"BA-268 q={q} W={size} short=genuine=0 window_disagreement=0 blocks={len(blocks)}"


def signed(word, labels):
    counts = [0] * 4
    for x, b in zip(word, labels, strict=True):
        counts[(x - b) % 4] += 1
    m, one, two, three = counts
    spectrum = m - two, one - three, m + two - one - three
    check(4 * m == len(word) + 2 * spectrum[0] + spectrum[2], "signed Fourier count")
    return m, spectrum


def threshold_check(labels, raw, true, h):
    m = sum(x == b for x, b in zip(raw, labels))
    hits = sum(x == b for x, b in zip(true, labels, strict=True))
    q = len(labels)
    for k in range(1, h + 1):
        zero_counts = [labels[j + 1:j + h + 1].count(0) for j in range(len(raw))]
        rare = sum(c < k for c in zero_counts)
        good_false = [j for j, c in enumerate(zero_counts)
                      if c >= k and raw[j] == labels[j] != true[j]]
        charges = [0] * q
        for j in good_false:
            for i in range(j + 1, j + h + 1):
                if labels[i] == 0:
                    check(true[i] == 0, "weighted charge has a genuine recipient")
                    charges[i] += 1
        cap = 2 * (q // (9 * 4**h) + 1) * sum(comb(h, r) * 3**(h - r) for r in range(k))
        check(k * len(good_false) <= sum(charges) <= h * hits and rare <= cap
              and k * (m - rare) <= (k + h) * hits, "weighted finite transfer")


def power_checks():
    check(256 * 769**1000 < 256**1000 * 4**800, "strict exponent below four fifths")
    for h in (1, 10, 999, 1000, 1001, 2000, 2048):
        k = (h + 999) // 1000
        exact = sum(comb(h, r) * 3**(h - r) for r in range(k))
        check(exact * 256**h <= 256**(k - 1) * 769**h and 1000 * (k - 1) <= h,
              "binomial tilt at integer cutoff")


def terminal_checks():
    cases = carries = 0
    for end in (6, 12):
        shifts = range(0, end + 1, 2)
        for minus in range(-2**(end + 1), 2**(end + 1) + 1):
            for plus in (minus, minus + 1):
                lower = [(minus >> (end - i)) % 4 for i in shifts]
                upper = [(plus >> (end - i)) % 4 for i in shifts]
                for j, i in enumerate(shifts):
                    test = plus == minus + 1 and plus % (1 << (end - i)) == 0
                    check(test == (lower[:j + 1] != upper[:j + 1]), "signed nested floors")
                    if test:
                        check(all(d == 3 for d in lower[j + 1:]) and all(d == 0 for d in upper[j + 1:]),
                              "terminal suffix alternatives")
                        carries += 1
                    cases += 1
    return cases, carries


def controls():
    q, first, last, end = 243, 244, 302, 728
    h = height(q)
    t = end + lcm(*range(1, end + 1)).bit_length() + 4
    f = sum(F(2, (2 * k + 1) * 3**(2 * k + 1)) for k in range((t + 3) // 3))
    tol = F(1, 1 << t)
    stop = 2 * t
    core = set(core_through(stop))
    terms = [F(0)] + [F(1, k << k) for k in range(1, stop + 1)]
    native = sum(terms)
    tail = F(1, (stop + 1) << stop)
    check(f < native and native + tail < f + tol, "independent fixed atanh enclosure")
    s_q = sum(terms[k] for k in core if k <= q)
    rem = native - sum(terms[k] for k in core)
    core_tail = F(2, (3 * q) << (3 * q))
    grid = lcm(*(k for k in range(1, (first + 2) // 3 + 1) if gcd(k, 210) == 1))
    fresh = 9 * prod(p for p in range(first + 1, 3 * q)
                     if all(p % d for d in range(2, isqrt(p) + 1)))
    nearest = pinned((grid << first) * native + F(1, 2),
                     (grid << first) * (native + tail) + F(1, 2))
    z = fresh * ((-nearest * pow(fresh, -1, grid)) % grid)
    check(grid.bit_length() == 94 and z % grid and z % fresh == 0, "published BA-268 grid")
    labels = clock(q, 0, q)
    size = (last - first) // 2 + 1
    prefix = [F(0)]
    for k in range(1, end + 1):
        prefix.append(prefix[-1] + terms[k])
    native_cut = sum(terms[:t + 1])
    # An additional dyadic remainder exercises a charged false hit with h
    # distinct recipients. Its heads use the same native tails as the literal.
    j0 = next(j for j in range(size) if labels[j + 1:j + h + 1] == [0] * h)
    entry = F(labels[j0] + 1, 4**(j0 + 1))
    toy_true = [floor(4**(j + 1) * entry) % 4 for j in range(q)]
    toy_raw = []
    for j in range(size):
        i = first + 2 * j
        native_tau = (1 << i) * (rem - prefix[i] + s_q)
        x = 4**(j + 1) * entry - 4 * native_tau
        toy_raw.append(pinned(x - (4 << i) * tail, x) % 4)
    check(toy_raw[j0] == labels[j0] != toy_true[j0], "nonvacuous multi-recipient hit")
    threshold_check(labels, toy_raw, toy_true, h)
    outputs = []
    for name, delta in (("literal", F(0)), ("BA-268", F(z, grid << first))):
        lower, upper = f + delta - s_q - core_tail, f + delta - s_q + tol
        minus, plus = floor((4 << end) * lower), floor((4 << end) * upper)
        actual = pinned((4 << end) * (rem + delta), (4 << end) * (rem + delta + tail))
        check(minus <= actual <= plus <= minus + 1, "whole packet enclosure")
        true = [(actual >> (end - i)) % 4 for i in range(first, end + 1, 2)]
        candidates = [[(word >> (end - i)) % 4 for i in range(first, end + 1, 2)]
                      for word in (minus, plus)]
        disagree = plus == minus + 1 and plus % (1 << (end - last)) == 0
        check(disagree == (candidates[0][:size] != candidates[1][:size]), "window divisibility")
        raw = []
        rejected = corrected = filtered_hits = restored_hits = 0
        for i in range(first, 337, 2):
            j = (i - first) // 2
            y = (1 << i) * (prefix[i] - s_q + delta)
            # The native noncore tail is unchanged by the single translation.
            native_head = (1 << i) * (prefix[i] - s_q)
            tau_low = (1 << i) * rem - native_head
            inc = pinned((4 * y) % 1 + 4 * tau_low,
                         (4 * y) % 1 + 4 * tau_low + (4 << i) * tail)
            short = floor(4 * y) % 4
            check(inc in (0, 1) and (short + inc) % 4 == true[j], "native-tail restoration")
            rays = (1 << i) * sum(terms[k] for k in range(1, i + 1) if k // (k & -k) in (5, 7))
            filtered = y - rays
            filtered_hits += floor(4 * filtered) % 4 == labels[j]
            repaired = pinned(4 * (filtered + rays + tau_low),
                              4 * (filtered + rays + tau_low) + (4 << i) * tail) % 4
            check(repaired == true[j], "restored both original-cut rays and native tail")
            restored_hits += repaired == labels[j]
            if delta:
                check(true[j] == floor(-(4 << i) * s_q) % 4 != labels[j], "off-diagonal control")
            if i > last:
                continue
            raw.append(short)
            corrected += inc * (int((short - labels[j]) % 4 == 3) - int(short == labels[j]))
            for endpoint, word in zip((lower, upper), candidates, strict=True):
                candidate_inc = floor((4 * y) % 1 + 4 * ((1 << i) * endpoint - y))
                check(candidate_inc in (0, 1) and (short + candidate_inc) % 4 == word[j],
                      "endpoint signed restoration")
            den = lcm(*range(1, i + 1)) // 3
            pin = den * (1 << i) * (f - s_q - (native_cut - prefix[i]))
            recovered = floor(pin + F(1, 2))
            check(recovered == den * native_head, "absolute literal recovery")
            new_num = den * y
            seed_mod = (q // 3) << (i.bit_length() - 1)
            check(new_num.denominator == 1 and (new_num - recovered) % seed_mod == 0,
                  "both lattice seeds agree")
            rejected += new_num != recovered
        m, spectrum = signed(raw, labels[:size])
        hits = sum(b == x for b, x in zip(labels, true, strict=True))
        check(m + corrected == sum(x == b for x, b in zip(true[:size], labels[:size])),
              "signed restoration balance")
        threshold_check(labels, raw, true, h)
        j, length, guard = preferred(q)
        i = first + 2 * j
        y = (1 << i) * (prefix[i] - s_q + delta)
        drift = offsets(i, length)
        restored = splice(y, drift)
        check(restored == raw[j:j + length + 1], "same BA origin at the chosen block")
        short_hit = not missing(y, length, drift[-1])
        word = (minus >> (end - i - 2 * length)) % (4**(length + 1))
        common_hit = has_three(word // 4, length) or word % 4 == 0
        check(not disagree and short_hit == any(x == b for x, b in zip(restored, labels[j:]))
              and common_hit == any(true[r] == labels[r] for r in range(j, j + length + 1)),
              "combined positive criterion on one word")
        check((m, hits, short_hit, common_hit, rejected) ==
              ((0, 52, False, False, size) if delta else (6, 56, True, True, 0)),
              "shared finite control")
        if delta:
            check((filtered_hits, restored_hits) == (2, 0), "47-row BA-268 raw and restored")
        outputs.append(f"{name} q=243 M={m} H={hits} S={spectrum} A_gap={plus-minus} "
                       f"block={(i, length, guard)} short/common={int(short_hit)}/{int(common_hit)} "
                       f"anchor_rejections={rejected} raw/restored47={filtered_hits}/{restored_hits}")
    return outputs


def main():
    probes = ("1/2", "assert False", "1.0", "1j", "float(1)", "complex(1)", "x.float", "x.complex")
    check(audit(Path(__file__).read_bytes()) and all(not audit(p) for p in probes), "AST audit")
    full = clock_checks()
    power_checks()
    lines = [f"full lengths, 3<=a<=96: {full}", f"joint-strip and splice probes={interval_checks()}",
             f"terminal predicates (cases, carries)={terminal_checks()}"]
    lines.extend(controls())
    for a in range(5, 16):
        q = 3**a
        j, s, guard = preferred(q)
        raw, true = finite_block(q, j, s)
        lines.append(f"a={a} first={q+1+2*j} s={s} guard={guard} short={raw} genuine={true}")
        if not true:
            for j, s, guard in guarded_blocks(q):
                raw, true = finite_block(q, j, s)
                if raw and true:
                    lines.append(f"a={a} alternate first={q+1+2*j} s={s} guard={guard} "
                                 f"short={raw} genuine={true}")
                    break
        check(raw and true, "guarded positive witness on each consecutive finite packet")
        if a in (10, 15):
            for j in (1, 1 + q // 9):
                s = height(q)
                raw, true = finite_block(q, j, s)
                after = clock(q, j + s + 1, s)
                g = after.index(0) + 1 if 0 in after else 0
                lines.append(f"full q={q} first={q+1+2*j} s={s} guard={g} short={raw} genuine={true}")
            lines.append(large_control(q))
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
