"""Same-start Phase 58 exchange. All enclosures and clocks are exact."""

import ast
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def safe_source(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            return False
        if getattr(node, "id", "") in ("float", "complex") or getattr(node, "attr", "") in ("float", "complex"):
            return False
    return True


def floor(x):
    return x.numerator // x.denominator


def digit(x):
    return floor(4 * x) % 4


def same_floor(low, high):
    check(low <= high and floor(low) == floor(high), "uncertified floor")
    return floor(low)


def is_power_of_three(k):
    while k % 3 == 0:
        k //= 3
    return k == 1


def indices(depth):
    return [k for k in range(3, depth + 1) if is_power_of_three(k)]


def oddpart(k):
    return k // (k & -k)


def ray_head(d, i, effective):
    total, j = F(0), 0
    while (d << j) + (j if effective else 0) <= i:
        total += F(1 << i, d << ((d << j) + j))
        j += 1
    return total


def crt_cases():
    # Enumerate a complete eventual period, checking the periodic state of
    # (prefix residue, 2^j mod ord_d(2)); the exponent increment is d*2^j+1.
    options = {}
    for d, period, offset in ((5, 4, 0), (7, 6, 0), (23, 110, -2),
                              (343, 294, -6), (355, 420, -6)):
        order = next(k for k in range(1, d) if pow(2, k, d) == 1)
        residue, power = 1, 1 % order
        start = 10
        states = []
        for j in range(start + period + 1):
            if j >= start:
                states.append((residue, power))
            residue = (residue * pow(2, d * power + 1, d) + 1) % d
            power = 2 * power % order
        check(states[0] == states[-1], "periodic state")
        options[d] = period, {(start + k - offset) % period
                              for k, (a, _) in enumerate(states[:-1]) if a == 0}

    def joint(ds):
        period = lcm(*(options[d][0] for d in ds))
        return period, tuple(j for j in range(period)
                             if all(j % options[d][0] in options[d][1] for d in ds))

    pair23 = joint((5, 7, 23))
    composites = joint((5, 7, 343, 355))
    extra = joint((5, 7, 23, 343))
    veto = joint((5, 7, 23, 355))
    check(pair23 == (660, (221, 353)) and composites == (2940, (5,)), "B1 classes")
    check(extra == (32340, (24113, 30581)) and not veto[1], "union compatibility")
    return pair23, composites, extra, veto


def companion_interval(mask, t):
    # Outward-rounded integer Horner for the precise adaptive polynomial.
    u = mask << (t + 3)
    v = 3 * u + 1
    steps = 2 * ((t + 7) // 4)
    scale = 1 << (t + 8)
    low = high = 0
    for j in reversed(range(steps)):
        k = 2 * j + 1
        low = scale // k + u**2 * low // v**2
        high = -((-scale) // k) - ((-u**2 * high) // v**2)
    return F(2 * u * low, scale * v), F(2 * u * high, scale * v)


def recover(i, old, g, p, fixed):
    e = lcm(*range(1, i + 1))
    two = 1 << (i.bit_length() - 1)
    mask = e // two
    a = e * (old - p)
    check(a.denominator == 1, "Taylor lattice")
    # Compute the seed from the recent retained terms independently.
    w = sum((e // k) << (i - k) for k in range(max(1, i - two.bit_length() + 2), i + 1)
            if (k == 1 or not is_power_of_three(k)) and oddpart(k) not in (5, 7)) % two
    length = (mask - 1).bit_length() + 2
    low, high = companion_interval(mask, i + length)
    look = sum(F(1, (i + k) << k) for k in range(1, length + 1))
    offset = mask * (g + p + look) + F(w, two) - F(1, 2)
    integer = same_floor((mask << i) * low - offset, (mask << i) * high - offset)
    check(two * integer + w == a, "fixed unwrapped floor")
    check(same_floor((mask << i) * fixed[0] - offset, (mask << i) * fixed[1] - offset) == integer,
          "one coprime head for all packet rows")
    return e, two, mask, integer, w


def smaller_masks(i, q, y, g, p, e, two):
    e_small = e // 3
    retained = {m for m in range(1, i + 1) if (m == 1 or not is_power_of_three(m))
                and oddpart(m) not in (5, 7)}
    check(oddpart(lcm(*retained)) == e_small // two and gcd(y.denominator, q) == q // 3,
          "coefficient lcm and exact ternary pole")
    dyadic = sum((e_small // m) << (i - m) for m in retained
                 if i - m < two.bit_length() - 1) % two
    power = 1
    while power <= q // 3:
        stride = q // power
        ternary = sum((e_small // m) << (i - m) for m in range(stride, i + 1, stride)
                      if m in retained) % power
        seed = dyadic + two * ((ternary - dyadic) * pow(two, -1, power) % power)
        mask = e_small // (two * power)
        length = (mask - 1).bit_length() + 2
        look = sum(F(1, (i + k) << k) for k in range(1, length + 1))
        low, high = companion_interval(mask, i + length)
        base = -mask * (g + p + look) - F(seed, two * power) + F(1, 2)
        quotient = same_floor((mask << i) * low + base, (mask << i) * high + base)
        check(seed + two * power * quotient == e_small * y, "smaller-mask recovery")
        if power == 3:
            check(ternary == (two * (e // (two * q)) * pow(2, i - 2 * q // 3 - 1, 3)) % 3,
                  "one-term ternary seed")
        power *= 3


def three_node(terms):
    low, width = F(0), F(0)
    for weight, x in ((1, F(1, 9)), (2, F(2, 27)), (4, F(1, 10))):
        low += weight * sum(x**k * F(1, k) for k in range(1, terms + 1))
        width += weight * x**(terms + 1) * F(1, terms + 1) * F(1, 1 - x)
    return low, width


def jump(y, delta):
    a = delta % 1
    return (floor(4 * a) + ((4 * y) % 1 >= 1 - (4 * a) % 1)) % 4


def fixture():
    q, i0, last, cut, depth = 243, 244, 336, 319, 720
    terms = [F(0)] + [F(1, k << k) for k in range(1, depth + 1)]
    cs = indices(depth)
    core = sum(terms[k] for k in cs)
    true = sum(terms) - core
    tail = F(1, (depth + 1) << depth)
    third, third_width = three_node(222)
    removed = sum(v for k, v in enumerate(terms) if k and oddpart(k) in (5, 7))
    grid = lcm(*range(1, i0 + 1))
    for p in (2, 3, 5, 7):
        while grid % p == 0:
            grid //= p
    near = same_floor((grid << i0) * sum(terms) + F(1, 2),
                      (grid << i0) * (sum(terms) + tail) + F(1, 2))
    fresh = [p for p in range(i0 + 1, 3 * q + 1) if all(p % k for k in range(2, isqrt(p) + 1))]
    lift = 9 * prod(fresh)
    z = lift * ((-near * pow(lift, -1, grid)) % grid)
    shift = F(z, grid << i0)
    check(z % grid and gcd(lift, grid) == 1, "nonzero fresh-compatible class")
    advanced = sum(terms[k] for k in range(1, cut + 1)
                   if k not in cs and oddpart(k) not in (5, 7))
    end = 3 * q - 1
    common_mask = oddpart(lcm(*range(1, end + 1)))
    t = 3 * q + (common_mask - 1).bit_length() + 2
    fixed = companion_interval(common_mask, t)
    head_s = sum(terms[k] for k in cs if k <= q)
    s_bound = F(2, (3 * q) << (3 * q))
    lower = tuple(f - head_s - s_bound for f in fixed)
    upper = tuple(f + F(1, 1 << t) - head_s for f in fixed)
    def endpoint(i, bracket):
        return same_floor(*((4 << i) * x for x in bracket))
    terminal = endpoint(end, lower), endpoint(end, upper)
    check(0 <= terminal[1] - terminal[0] <= 1, "two adjacent terminal words")
    counts = Counter()
    for i in range(i0, last + 1, 2):
        scale = 1 << i
        g = scale * sum(terms[k] for k in cs if k <= i)
        old = scale * sum(terms[:i + 1]) - g
        p = sum(ray_head(d, i, False) for d in (5, 7))
        ell = sum(ray_head(d, i, True) for d in (5, 7))
        y = scale * sum(terms[k] for k in range(1, i + 1)
                        if k not in cs and oddpart(k) not in (5, 7))
        check(y == old - p, "independent retained Taylor sum")
        e, two, mask, integer, w = recover(i, old, g, p, fixed)
        check(((integer % mask) + F(w, two)) * F(1, mask) == y % 1, "circle phase")
        entry_delta = scale * shift
        check((mask * entry_delta).denominator == 1 and (mask * entry_delta) % mask != 0,
              "fixed Flog veto on the same row")
        b = same_floor(12 * scale * core, 12 * scale * (core + tail)) % 4
        c = same_floor(4 * scale * true, 4 * scale * (true + tail)) % 4
        bracket_digits = tuple((v >> (end - i)) % 4 for v in terminal)
        check(bracket_digits == tuple(endpoint(i, bnd) % 4 for bnd in (lower, upper))
              and c in bracket_digits, "literal packet candidates")
        counts["ambiguous"] += bracket_digits[0] != bracket_digits[1]
        other = 4 * scale * (third - core)
        check(same_floor(other - 4 * scale * tail, other + 4 * scale * third_width) % 4 == c,
              "three-node independent literal digit")
        raw = same_floor(4 * scale * (true - removed), 4 * scale * (true - removed + tail)) % 4
        ctl = same_floor(4 * scale * (true + shift), 4 * scale * (true + shift + tail)) % 4
        raw_ctl = same_floor(4 * scale * (true + shift - removed),
                             4 * scale * (true + shift - removed + tail)) % 4
        check(ctl == digit(-g) and b != ctl, "one avoiding origin")
        rational = digit(y + ell)
        check(rational == digit(old - (p - ell)), "cut-gap rational test")
        if i <= 318:
            check(p == ell and p.denominator == 1 and old.denominator == y.denominator,
                  "cancelling heads and denominator")
            check((e * old) % e == (e * y) % e, "unchanged grid")
            adv = digit(scale * advanced)
            check(digit(y + scale * sum(terms[k] for k in range(i + 1, cut + 1)
                                        if k not in cs and oddpart(k) not in (5, 7))) == adv,
                  "fixed lookahead at the same start")
            check(c == raw == adv, "literal finite carry")
            counts["overlap"] += c == b
            if i <= 302:
                smaller_masks(i, q, y, g, p, e, two)
                counts["inner"] += c == b
                counts["raw rational"] += rational == b
                counts["short changes"] += rational != c
        if 320 <= i < 326:
            check(p - ell == F(scale, 5 << 326), "original/effective cut gap")
        delta = F(scale, 5 << 326)
        before = y + ell - (delta if i >= 326 else 0)
        check((digit(before + delta) - digit(before)) % 4 == jump(before, delta), "insertion")
        if i >= 326:
            check(rational == digit(before + delta) and p == ell, "recalibration")
            counts["post raw control"] += raw_ctl == b
        counts["anchored rows"] += 1
        counts["control short hits"] += digit(y + ell + entry_delta) == b
    for i in range(224, 230):
        check((ray_head(7, i, False).denominator == 1) == (i == 229), "dyadic entry")
    for i, j in ((302, 328), (324, 326), (326, 330)):
        left = sum(ray_head(d, i, True) for d in (5, 7))
        right = sum(ray_head(d, j, True) for d in (5, 7))
        check(right - (1 << (j - i)) * left == (F(1 << j, 5 << 326) if i < 326 else 0),
              "unwrapped insertion lag")
    check(counts["overlap"] == 10 and counts["anchored rows"] == 47, "fixture coverage")
    return tuple(counts[k] for k in ("anchored rows", "inner", "raw rational", "short changes",
                                     "overlap", "control short hits", "post raw control", "ambiguous"))


def clock(q):
    i = q + 1
    start = sum((q // k) * pow(2, i - k, q) for k in indices(q)) % q
    labels = []
    for _ in range(q):
        labels.append((12 * start // q) % 4)
        start = (4 * start) % q
    return labels


def packet_words():
    results = []
    for q in (9, 27, 81, 243):
        end = 3 * q - 1
        mask = oddpart(lcm(*range(1, end + 1)))
        depth = end + 80
        last_core = set(indices(depth))
        remainder = sum(F(1, k << k) for k in range(1, depth + 1) if k not in last_core)
        exact = same_floor((4 << end) * remainder,
                           (4 << end) * (remainder + F(1, (depth + 1) << depth)))
        counts = []
        labels = clock(q)
        for horizon in (3 * q, 9 * q):
            t = horizon + (mask - 1).bit_length() + 2
            lo, hi = companion_interval(mask, t)
            s = sum(F(1, k << k) for k in indices(horizon - 1))
            words = [same_floor((2 << horizon) * (lo - s + offset),
                                (2 << horizon) * (hi - s + offset))
                     for offset in (-F(2, horizon << horizon), F(1, 1 << t))]
            check(words[1] - words[0] in (0, 1), "whole-horizon floor difference")
            projected = [v >> (horizon - 1 - end) for v in words]
            check(exact in projected, "one literal word on whole packet")
            counts.extend(sum(((v >> (end - i)) % 4) == b
                              for i, b in zip(range(q + 1, end + 1, 2), labels, strict=True))
                          for v in projected)
        results.append((q, *counts))
    return results


def guard_tests():
    guards = []
    for q in (243, 2187):
        labels = clock(q)
        h = (q.bit_length() - 1) // 2 - 1
        base = 4**h
        words = Counter(tuple(labels[(n + k) % q] for k in range(1, h + 1)) for n in range(q))
        rare = sum(count for word, count in words.items() if 0 not in word)
        check(max(words.values()) <= q // base + 9 and rare <= 3**h * (q // base + 9),
              "zero-free word count")
        x = F(1, 4**(h + 4) - 1)
        cells = []
        for _ in range(q):
            cells.append((digit(x), digit(x - F(1, q + 1))))
            x = (4 * x) % 1
        crossings = witnesses = 0
        for n, (real, proxy) in enumerate(cells[:q - h]):
            if real == proxy:
                continue
            crossings += 1
            check(all(cells[n + k][0] == 0 for k in range(1, h + 1)), "forward zeros")
            if proxy == labels[n] and 0 in labels[n + 1:n + h + 1]:
                check(any(cells[k][0] == labels[k] for k in range(n + 1, n + h + 1)),
                      "guarded short rational witness")
                witnesses += 1
        guards.append((q, h, rare, crossings, witnesses))
    # One coherent origin realizes a full carry into exact zero, even with a
    # positive offset smaller than any prescribed power in this finite test.
    labels = clock(243)
    hits = 0
    for i in range(244, 303, 2):
        check(digit(-F(1 << i, 5 << 326)) == 3 and digit(F(0)) == 0, "long carry")
        hits += labels[(i - 244) // 2] == 0
    return guards, hits


def cells_and_endpoints():
    pairs = Counter((r % 4, 3 - r // 3) for r in range(12))
    check(len(pairs) == 12 and all(b != c for b, c in pairs), "off-diagonal cells")
    post = Counter()
    for j in range(60):
        phase = F(2 * j + 1, 120)
        for k in (1, 4):
            b = floor(12 * phase) % 4
            post[b, (digit(-phase - F(k, 5)) - b) % 4] += 1
    check(all(tuple(post[b, d] for d in range(4)) == (10, 8, 4, 8) for b in range(4)),
          "false filtered entropy surplus")
    for d in (5, 7):
        for k in range(d):
            delta = F(k, d)
            for j in range(4 * d):
                y = F(j, 4 * d)
                check(jump(y, delta) == (digit(y + delta) - digit(y)) % 4, "half-open endpoints")


def ambiguous_word():
    q, first, end = 243, 302, 728
    at = F(1, 4 << first)
    radius = F(1, 16 << end)
    lo, hi = at - radius, at + radius
    low_word, high_word = (floor((4 << end) * x) for x in (lo, hi))
    check(high_word == low_word + 1 and digit((1 << first) * lo) != digit((1 << first) * hi),
          "forced ambiguity")
    labels = clock(q)
    counts = []
    for origin, letter in ((lo, 3), (at, 0), (hi, 0)):
        suffix = [digit((1 << i) * origin) for i in range(first + 2, end + 1, 2)]
        check(suffix == [letter] * len(suffix), "whole suffix for both resolutions")
        counts.append(sum(d == b for d, b in zip(suffix, labels[-len(suffix):], strict=True)))
    return len(suffix), counts


def main():
    probes = ("2/3", "assert 1", "1.25", "3j", "float(2)", "complex(2)", "x.float", "x.complex")
    check(safe_source(Path(__file__).read_text(encoding="utf-8"))
          and all(not safe_source(p) for p in probes) and safe_source("2//3"), "AST guard")
    classes = crt_cases()
    literal = fixture()
    guard, carry = guard_tests()
    cells_and_endpoints()
    lines = (f"classes (23;343+355;23+343;23+355)={classes}",
             f"q=243 anchored,inner hits,short hits,short changes,overlap hits,control short hits,post raw control,ambiguous={literal}",
             f"q,h,zero-free words with multiplicity,crossings,short witnesses={guard}",
             f"full carry=30/30; true zero-label hits={carry}; off-diagonal=12; post raw hits=40/120",
             f"ambiguous terminal words: suffix length, hits below/at/above boundary={ambiguous_word()}",
             f"full packets (q, two counts at 3q, two at 9q)={packet_words()}",
             "30 inner rows x 5 ternary seeds; exact 3-part=81; final odd mask=M/243",
             "fixed anchor rejects nonzero class at every tested start; insertion endpoints include wrap")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
