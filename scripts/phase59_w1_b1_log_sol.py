"""Exact replay of Phase 59 B1 short hits and the BA-268 control."""

import ast
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("inexact operator or removable check")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("inexact literal")
        if any(getattr(node, field, "") in forbidden for field in ("id", "attr", "name")):
            raise ValueError("inexact name")


def floor(x):
    return x.numerator // x.denominator


def pinned(bounds, scale):
    lo, hi = (floor(scale * x) for x in bounds)
    check(lo == hi, "uncertified fraction floor")
    return lo


def fixed_floor(lo, hi, bits, exponent):
    shift = bits - exponent
    check(shift >= 0 and lo >> shift == hi >> shift, "uncertified fixed-point floor")
    return lo >> shift


def oddpart(n):
    return n // (n & -n)


def powers3(stop):
    core = set()
    p = 3
    while p <= stop:
        core.add(p)
        p *= 3
    return core


def signed_counts(word, labels):
    counts = [0] * 4
    for a, b in zip(word, labels, strict=True):
        counts[(a - b) % 4] += 1
    m, one, two, three = counts
    re1, im1, s2 = m - two, one - three, m + two - one - three
    check(4 * m == len(word) + 2 * re1 + s2, "signed Fourier identity")
    return m, re1, im1, s2


def check_blocks(rows, short_word, labels, h, bits):
    switches = changes = 0
    for start in range(0, len(rows), h + 1):
        block = rows[start:start + h + 1]
        terminal_exponent = block[-1][0] + 2
        floors = [fixed_floor(lo, hi, bits, terminal_exponent) for _, lo, hi in block]
        a = floors[0]
        check(floors == sorted(floors) and floors[-1] - a <= 1, "monotone one-unit splice")
        switches += floors[-1] != a
        rebuilt = []
        for r, (i, _, _) in enumerate(block):
            offset = terminal_exponent - i - 2
            digit = (floors[r] >> offset) % 4
            frozen = (a >> offset) % 4
            changes += digit != frozen
            rebuilt.append(digit)
        stop = start + len(block)
        check(rebuilt == short_word[start:stop], "block digit projection")
        signed_counts(rebuilt, labels[start:stop])
    return switches, changes


def packet(q):
    first, end = q + 1, 3 * q - 1
    stop = end + 32
    bits = stop + stop.bit_length() + 8
    tail = (1 << (bits - stop)) // (stop + 1) + 1
    core = powers3(stop)
    rem_lo = core_lo = 0
    rows = []
    for k in range(1, stop + 1):
        term = (1 << (bits - k)) // k
        if k in core:
            core_lo += term
        else:
            rem_lo += term
        if first <= k <= 5 * q // 4 and k % 2 == 0:
            rows.append((k, rem_lo, rem_lo + k))
    rem_floor = fixed_floor(rem_lo, rem_lo + stop + tail, bits, end + 2)
    # The factor 3 is kept outside the power of two in the scaled label floor.
    label_floor = fixed_floor(3 * core_lo, 3 * (core_lo + len(core) + tail), bits, end + 2)
    digits = [(rem_floor >> (end - i)) % 4 for i in range(first, end + 1, 2)]
    labels = [(label_floor >> (end - i)) % 4 for i in range(first, end + 1, 2)]
    u = sum((q // k) * pow(2, first - k, q) for k in core if k <= first) % q
    clock, clock_points = [], set()
    for _ in range(q):
        clock.append((12 * u // q) % 4)
        clock_points.add((3 * u) % q)
        u = 4 * u % q
    check(clock == labels and len(clock_points) == q // 9, "exact packet clock")
    check(all(x % 9 == 6 for x in clock_points), "clock grid offset")
    w = len(rows)
    h = (q.bit_length() - 1) // 2 - 1
    short_word = [fixed_floor(lo, hi, bits, i + 2) % 4 for i, lo, hi in rows]
    m, re1, im1, s2 = signed_counts(short_word, labels[:w])
    if q >= 729:
        check(35 * m >= q, "finite lower bound on the four largest packets")
    h_total = sum(a == b for a, b in zip(digits, labels, strict=True))
    words = {}
    for j in range(q):
        word = tuple(labels[(j + k) % q] for k in range(h))
        words[word] = words.get(word, 0) + 1
    cap = q // 4**h + 9
    check(max(words.values()) <= cap, "word multiplicity")
    zero_free = sum(count for word, count in words.items() if 0 not in word)
    check(zero_free <= 3**h * cap, "zero-free count")
    crossings = witnessed = 0
    for j, digit in enumerate(short_word):
        if digit != digits[j]:
            crossings += 1
            check((digit + 1) % 4 == digits[j] and j + h < q, "forward carry and room")
            check(digits[j + 1:j + h + 1] == [0] * h, "forward zero suffix")
        if digit == labels[j] and 0 in labels[j + 1:j + h + 1]:
            witnessed += 1
            check(any(digits[k] == labels[k] for k in range(j, j + h + 1)), "carry witness")
    check(m <= (h + 1) * h_total + zero_free, "all-packet transfer")
    switches, changes = check_blocks(rows, short_word, labels, h, bits)
    print(f"q={q} |W|={w} h={h} M={m} H={h_total} Fourier={re1},{im1},{s2} "
          f"crossings={crossings} witnesses={witnessed} splices={switches},{changes}")
    return labels, digits


def atanh_lower(t):
    terms = (t + 3) // 3
    f = sum(Fraction(2, (2 * j + 1) * 3**(2 * j + 1)) for j in range(terms))
    check(Fraction(9, 4 * (2 * terms + 1) * 3**(2 * terms + 1)) < Fraction(1, 1 << t),
          "atanh truncation")
    return f


def heads_through(stop, retained):
    heads, grids = [Fraction(0)], [1]
    for k in range(1, stop + 1):
        heads.append(2 * heads[-1] + (Fraction(1, k) if k in retained else 0))
        grids.append(lcm(grids[-1], k) if k in retained else grids[-1])
    return heads, grids


def shifted_tail(i, stop):
    return sum(Fraction(1, k << (k - i)) for k in range(i + 1, stop + 1))


def separated_lag(bounds, i, j):
    slope = (1 << j) - (1 << i)
    k = pinned(tuple(x + Fraction(1, 2 * slope) for x in bounds), slope)
    lo, hi = (slope * x - k for x in bounds)
    if lo > Fraction(1, 4):
        return 1
    if hi < Fraction(-1, 4):
        return -1
    check(Fraction(-1, 4) < lo <= hi < Fraction(1, 4), "undecided lag threshold")
    return 0


def ray_head(i, effective):
    return sum(Fraction(1 << i, k << k) for k in range(1, i + 1)
               if oddpart(k) in (5, 7) and k + (k.bit_length() - oddpart(k).bit_length()
                                               if effective else 0) <= i)


def replay_ba268(labels, digits):
    q, first, last, end = 243, 244, 302, 336
    t = 3 * q - 1 + lcm(*range(1, 3 * q)).bit_length() + 4
    stop = 2 * t
    core = powers3(stop)
    noncore = set(range(1, end + 1)) - core
    retained = {k for k in noncore if oddpart(k) not in (5, 7)}
    original, grids = heads_through(end, noncore)
    filtered, filtered_grids = heads_through(end, retained)
    core_sum = sum(Fraction(1, k << k) for k in core)
    native_lo = shifted_tail(0, stop)
    error = Fraction(1, (stop + 1) << stop)
    native = native_lo, native_lo + error
    f = atanh_lower(t)
    anchor = f, f + Fraction(1, 1 << t)
    check(anchor[0] < native[0] < native[1] < anchor[1], "independent atanh pin")
    s = sum(Fraction(1, k << k) for k in core if k <= q)
    core_tail = Fraction(1, (3 * q) << (3 * q - 1))
    a, b = (floor(x * (1 << (3 * q + 1))) for x in
            (anchor[0] - s - core_tail, anchor[1] - s))
    check(a == b and [(a >> (3 * q - 1 - i)) % 4 for i in range(first, 3 * q, 2)] == digits,
          "fixed full-packet word")

    g = lcm(*(k for k in range(1, (first + 2) // 3 + 1) if gcd(k, 210) == 1))
    primes = [p for p in range(2, 3 * q) if all(p % k for k in range(2, isqrt(p) + 1))]
    fresh = 9 * prod(p for p in primes if p > first)
    scale = g << first
    half = Fraction(1, 2 * scale)
    nearest = pinned(tuple(x + half for x in native), scale)
    z = fresh * ((-nearest * pow(fresh, -1, g)) % g)
    shift = Fraction(z, scale)
    check(z % g != 0 and g.bit_length() == 94 and filtered_grids[first - 1] % g == 0,
          "same nonzero Phase 58 entry lift")
    control = tuple(x + shift for x in native)
    control_digits = [pinned((control[0] - core_sum - error, control[1] - core_sum), 4 << i) % 4
                      for i in range(first, 3 * q, 2)]
    control_h = sum(d == label for d, label in zip(control_digits, labels, strict=True))
    window = range(first, last + 1, 2)
    short, short_control, lags, poles = [], [], [], 0
    raw_matches = true_hits = 0
    for i in range(first, end + 1, 2):
        scaled_shift = shift * (1 << i)
        row = (i - first) // 2
        r, label = control_digits[row], labels[row]
        true_hits += r == label
        rays = ray_head(i, False)
        check(original[i] == filtered[i] + rays, "original Taylor ray restoration")
        raw_matches += floor(4 * (filtered[i] + scaled_shift)) % 4 == label
        if i in window:
            check(rays == ray_head(i, True) and rays.denominator == 1, "old-ray cancellation")
            e = grids[i]
            ternary_seed = (q // 3) << (i.bit_length() - 1)
            check(e == filtered_grids[i] == lcm(*range(1, i + 1)) // 3
                  and original[i].denominator % (q // 3) == 0
                  and original[i].denominator % q != 0
                  and (e * scaled_shift).denominator == 1
                  and (e * scaled_shift).numerator % ternary_seed == 0, "unchanged seeds")
            core_head = sum(Fraction(1 << (i - k), k) for k in core if k <= i)
            tail = shifted_tail(i, t)
            pin = e * ((1 << i) * f - core_head - tail)
            n = floor(pin + Fraction(1, 2))
            check(Fraction(n) == e * original[i] and abs(pin - n) < Fraction(1, 16),
                  "fixed anchor selects the unwrapped short numerator")
            w = sum((e // k) * pow(2, i - k, ternary_seed) for k in noncore if k <= i) % ternary_seed
            shifted_pin = pin - w
            k = floor(Fraction(shifted_pin, ternary_seed) + Fraction(1, 2))
            check(ternary_seed * k + w == n and abs(shifted_pin - ternary_seed * k) < Fraction(1, 16),
                  "same anchor with reduced odd mask")
            check(e * (original[i] + scaled_shift) != n, "absolute anchor rejects the translate")
            short.append(floor(4 * original[i]) % 4)
            short_control.append(floor(4 * (original[i] + scaled_shift)) % 4)
            if short_control[-1] != r:
                check(control_digits[row + 1:row + 3] == [0, 0], "translated forward-zero transfer")
        if i + 2 in window:
            j = i + 2
            e = grids[j]
            slope = 3 << i
            lag = original[j] - original[i]
            control_lag = lag + slope * shift
            check(lag == 3 * original[i] + Fraction(2, i + 1) + Fraction(1, i + 2), "short recursion")
            check(control_lag == 3 * (original[i] + scaled_shift) + Fraction(2, i + 1)
                  + Fraction(1, i + 2), "translated short recursion")
            for p in (p for p in primes if p > 7 and j < 2 * p and p <= i):
                residue = (e // p) * 3 * pow(2, i - p, p) % p
                for candidate in (lag, control_lag, filtered[j] - filtered[i]):
                    numerator = e * candidate
                    check(numerator.denominator == 1 and numerator.numerator % p == residue,
                          "overlapping prime lag incidence")
                poles += 1
            lags.append(separated_lag(native, i, j))
            check(separated_lag(control, i, j) == 0, "common translated total lag")
    check((poles, true_hits, lags.count(-1), lags.count(1)) == (721, 0, 9, 7), "BA-268 coverage")
    a = signed_counts(short, labels[:len(window)])
    b = signed_counts(short_control, labels[:len(window)])
    check(a[0] == 6 and b[0] == 0, "short literal and projected counts")
    translated_heads = [original[i] + (1 << i) * shift for i in window]
    for start in range(0, len(window), 3):
        block = translated_heads[start:start + 3]
        floors = [floor(4**(len(block) - r) * head) for r, head in enumerate(block)]
        check(floors == sorted(floors) and floors[-1] - floors[0] <= 1, "translated block splice")
        for r, value in enumerate(floors):
            digit = (value >> (2 * (len(block) - r - 1))) % 4
            check(digit == short_control[start + r], "translated block preserves zero short incidence")
    for i in range(320, 327, 2):
        expected = Fraction(1 << (i - 320), 320) if i < 326 else 0
        check(ray_head(i, False) - ray_head(i, True) == expected, "cut gap")
    jump = ray_head(328, True) - (1 << 26) * ray_head(302, True)
    check(jump == Fraction(4, 5) and separated_lag(native, 302, 328) == -1
          and separated_lag(control, 302, 328) == 0, "same origin across effective insertion")
    end_packet = 3 * q - 1
    carry_boundary = 1 << (end_packet - last)
    suffix = range(last + 2, end_packet + 1, 2)
    suffix_labels = labels[len(window):]
    for candidate, digit in ((carry_boundary - 1, 3), (carry_boundary, 0)):
        check(all((candidate >> (end_packet - j)) % 4 == digit for j in suffix)
              and suffix_labels.count(digit) >= 7 * (q // 36), "two-word ambiguity with a carry suffix")
    print(f"BA-268 rows=47 pairs={len(lags)} poles={poles} literal={a} control={b} "
          f"control-restored={true_hits} control-raw={raw_matches} control-H={control_h} rejected={len(window)}")
    print(f"B2 q=243 W labels={''.join(map(str, labels[:len(window)]))} "
          f"short={''.join(map(str, short))} literal={''.join(map(str, digits[:len(window)]))} "
          f"artificial-suffix-labels={suffix_labels.count(0)},{suffix_labels.count(3)}")


def main():
    audit(Path(__file__).read_bytes())
    for source in ("x = 1.0", "x = 1j", "x = float(0)", "x = complex(0)", "x = 1 / 2", "assert True"):
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST audit failed to reject a forbidden example")
    for exponent in range(2, 10):
        q = 3**exponent
        labels, digits = packet(q)
        if q == 243:
            replay_ba268(labels, digits)


if __name__ == "__main__":
    main()
