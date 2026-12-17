"""Exact finite certificates for the Phase 63 B1 literal log(2) heads."""

import ast
from fractions import Fraction
from hashlib import sha256
from math import lcm
from pathlib import Path
import sys


PACKETS = (81, 243, 729, 2187, 6561, 19683)
SHIFTS = (0, 1, -1)
ODD_PARTS = (1, 3, 5, 7)
SUPPORT = (0, 1, 2, 6, 7, 8)
FORBIDDEN = {"float", "complex", "eval", "exec"}


class CertificateError(Exception):
    """An exact check failed."""


def require(condition, message):
    if not condition:
        raise CertificateError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        kind = type(node).__name__
        require(kind not in {"Assert", "Div"}, "forbidden AST node " + kind)
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in FORBIDDEN, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            name = getattr(node, "id", getattr(node, "attr", getattr(node, "name", "")))
            require(name.split(".")[-1] not in FORBIDDEN, "forbidden name " + name)
            require(getattr(node, "asname", None) not in FORBIDDEN, "forbidden alias")


def audit_self():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source newline format")
    audit(source)
    fixtures = (
        "x = 0.5",
        "x = 1j",
        "x = float(1)",
        "x = complex(1)",
        "x = 1 / 2",
        "assert True",
        "eval('0')",
        "exec('pass')",
        "builtins.eval('0')",
        "from builtins import float as convert",
    )
    for fixture in fixtures:
        try:
            audit(fixture)
        except CertificateError:
            continue
        raise CertificateError("audit accepted " + fixture)
    try:
        require(False, "active failure fixture")
    except CertificateError as error:
        require(str(error) == "active failure fixture", "wrong failure")
    else:
        raise CertificateError("inactive failure path")
    return len(fixtures)


def ceil_div(numerator, denominator):
    return -((-numerator) // denominator)


def valuation(value, prime):
    require(value != 0, "valuation of zero")
    if isinstance(value, Fraction):
        return valuation(value.numerator, prime) - valuation(value.denominator, prime)
    power = 0
    while value % prime == 0:
        value //= prime
        power += 1
    return power


def odd_part(k):
    return k // (k & -k)


def exact_taylor(cut, omit=()):
    return sum((Fraction(1, k << k) for k in range(1, cut + 1)
                if odd_part(k) not in omit), Fraction(0))


def exact_atanh(cut, omit=()):
    return sum((Fraction(2, k * 3**k) for k in range(1, cut + 1, 2)
                if k not in omit), Fraction(0))


def check_odd_primes():
    rows = []
    for prime, exponent in ((5, 2), (7, 2), (11, 2), (13, 2), (17, 2)):
        peak = prime**exponent
        cut = peak + 6
        skip = tuple(d for d in (9, 11, 13, 17, 19) if d != peak)
        taylor, taylor_masked = exact_taylor(cut), exact_taylor(cut, skip)
        atanh, atanh_masked = exact_atanh(cut), exact_atanh(cut, skip)
        gap = atanh - taylor
        require(0 < gap < Fraction(1, (cut + 1) << cut), "literal odd-prime cut")
        taylor_peak, atanh_peak = Fraction(1, peak << peak), Fraction(2, peak * 3**peak)
        observed = []
        for keep_taylor, keep_atanh in ((1, 1), (1, 0), (0, 1), (0, 0)):
            masked = atanh_masked - (1 - keep_atanh) * atanh_peak
            masked -= taylor_masked - (1 - keep_taylor) * taylor_peak
            reduced = peak * masked
            target = (keep_atanh * 2 * pow(3, -1, prime)
                      - keep_taylor * pow(2, -1, prime)) % prime
            require(reduced.denominator % prime != 0, "odd-prime pole exceeds peak")
            residue = reduced.numerator * pow(reduced.denominator, -1, prime) % prime
            require(residue == target, "odd-prime peak residue")
            if target:
                require(valuation(masked, prime) == -exponent, "odd-prime peak valuation")
            observed.append(residue)
        require(valuation(gap, prime) == -exponent, "literal odd-prime valuation")
        require(gap != atanh_masked - taylor_masked, "mask changed no terms")
        rows.append(f"prime={prime} cut={cut} residues={tuple(observed)}")
    return rows


def taylor_grid(cut, bits, after=0):
    lower = 0
    power = 1 << (bits - after - 1)
    for k in range(after + 1, cut + 1):
        lower += power // k
        power >>= 1
    return lower, lower + cut - after


def atanh_grid(cut, bits):
    lower = 0
    power = (2 << bits) // 3
    for k in range(1, cut + 1, 2):
        lower += power // k
        power //= 9
    return lower, lower + (cut + 1) // 2


def core_grid(cut, bits):
    lower, count, k = 0, 0, 3
    while k <= cut:
        lower += (1 << (bits - k)) // k
        count += 1
        k *= 3
    return lower, lower + count, k


def difference(left, right):
    return left[0] - right[1], left[1] - right[0]


def floor_bounds(interval, shift, label):
    lower, upper = interval
    result = lower >> shift
    boundary = result << shift
    require(boundary < lower <= upper < boundary + (1 << shift), label)
    clearance = min(lower - boundary, boundary + (1 << shift) - upper)
    return result, shift - (clearance.bit_length() - 1)


def scaled(interval, factor):
    return interval[0] * factor, interval[1] * factor


def decisions(total, core, shift):
    half = 1 << (shift - 1)
    p, p_clearance = floor_bounds((total[0] + half, total[1] + half), shift, "half-up")
    dx, digit_clearance = floor_bounds(total, shift - 2, "ordinary digit")
    ds, _ = floor_bounds(core, shift - 2, "core quarter floor")
    g, _ = floor_bounds(scaled(core, 36), shift, "core rank")
    remainder = difference(total, core)
    b, b_clearance = floor_bounds(scaled(remainder, 36), shift, "remainder rank")
    dr, native_clearance = floor_bounds(remainder, shift - 2, "remainder quarter floor")
    borrow = dx - ds - dr
    require(borrow in (0, 1), "native quotient borrow")
    clearance = max(p_clearance, digit_clearance, b_clearance, native_clearance)
    return (p, dx % 4, g % 36, b % 36, dr % 4, borrow), clearance


def local_grid(interval, shift):
    return interval[0] >> shift, ceil_div(interval[1], 1 << shift)


def recovered_total(quotient, residue, retained, i, finite_core):
    bits = 64
    lower = (quotient << bits) + ((residue << bits) // retained)
    lower += sum((1 << (bits - j)) // (i + j) for j in range(1, bits + 1))
    # One unit for the head, 64 for the terms and one for the geometric tail.
    return lower + finite_core[0], lower + bits + 2 + finite_core[1]


def lcm_through(end):
    result = 1
    for k in range(1, end + 1):
        result = lcm(result, k)
    return result


def ordinary_packet(q):
    s, e = q + 1, 3 * q - 1
    retained = lcm_through(e)
    # Each omitted power of 3 has an even multiple in the retained prefix.
    require(2 * q <= e and retained % (2 * q) == 0, "terminal retained lcm")
    cut = e + retained.bit_length() + 5
    last_odd = cut | 1
    bits = cut + 3 * (cut + last_odd).bit_length() + 16
    taylor = taylor_grid(cut, bits)
    atanh = atanh_grid(last_odd, bits)
    gap = difference(atanh, taylor)
    require(0 < gap[0] <= gap[1]
            and gap[1] * (cut + 1) < (1 << (bits - cut)), "prefix gap")
    # Both tails are positive and bounded above by the added units.
    taylor_total = (taylor[0], taylor[1] + ceil_div(2 << (bits - cut), cut + 1))
    atanh_total = (atanh[0], atanh[1] + ceil_div(2 << (bits - cut), cut + 1))
    prefix_lo, prefix_hi, after_q = core_grid(q, bits)
    core_lo, core_hi, after_3q = core_grid(3 * q, bits)
    core = core_lo, core_hi + ceil_div(1 << max(0, bits - after_3q + 1), after_3q)
    require(after_q == 3 * q and after_3q == 9 * q, "core truncation indices")
    suffix = taylor_grid(cut, bits, after=e)
    anchor = scaled(difference(atanh, (prefix_lo + suffix[0], prefix_hi + suffix[1])),
                    retained)
    candidate, _ = floor_bounds(anchor, bits - e, "terminal literal anchor")
    unit = 1 << (bits - e)
    require((anchor[1] - candidate * unit) * 16 * (cut + 1) < unit,
            "terminal residual window")
    core_slots = set()
    k = 3
    while k <= q:
        core_slots.add(k)
        k *= 3
    independent = 0
    for k in range(1, e + 1):
        independent *= 2
        if k not in core_slots:
            independent += retained // k
    require(candidate == independent, "literal head unequal to independent Taylor head")
    quotient, residue = divmod(candidate, retained)
    rows = []
    max_clearance_exponent = 0
    phase_intervals = []
    lag_signal = scaled(atanh_total, 4**6 - 1)
    for i in range(e, s - 1, -2):
        literal, clearance = decisions(atanh_total, core, bits - i)
        taylor_row, _ = decisions(taylor_total, core, bits - i)
        core_part = local_grid((prefix_lo, prefix_hi), bits - i - 64)
        recovered = recovered_total(quotient, residue, retained, i, core_part)
        recovered_row, recovered_clearance = decisions(
            recovered, local_grid(core, bits - i - 64), 64)
        require(literal == taylor_row == recovered_row, f"absolute row disagreement at {i}")
        max_clearance_exponent = max(max_clearance_exponent, clearance, recovered_clearance)
        rows.append(literal)
        phase_intervals.append(local_grid(lag_signal, bits - i - 48))
        if i > s:
            for k in (i, i - 1):
                require(k not in core_slots, "unexpected internal omitted coefficient")
                numerator = residue + (quotient % 2) * retained - retained // k
                require(numerator % 2 == 0, "backward coefficient lattice")
                extra, residue = divmod(numerator // 2, retained)
                quotient = quotient // 2 + extra
    rows.reverse()
    phase_intervals.reverse()
    return rows, phase_intervals, cut, max_clearance_exponent


def activation_cuts(q):
    starts = set()
    for d in ODD_PARTS:
        k, exponent = d, 0
        while k <= 3 * q - 1:
            row = (k + exponent + 1) // 2
            if (d, exponent) != (3, 0) and (q + 1) // 2 < row <= (3 * q - 1) // 2:
                starts.add(row)
            k *= 2
            exponent += 1
    return starts


def activated_residue(n):
    result = 0
    for d in ODD_PARTS:
        k, exponent = d, 0
        while k + exponent <= 2 * n:
            if (d, exponent) != (3, 0):
                result += (105 // d) * pow(2, 2 * n - k - exponent, d)
            k *= 2
            exponent += 1
    return result % 105


def circle_bounds(interval, unit):
    lower, upper = interval
    residue = lower % unit
    distance = min(residue, unit - residue)
    width = upper - lower
    require(0 <= width <= 2, "lag enclosure too wide")
    return max(0, distance - width), min(unit // 2, distance + width)


def lift(row):
    return (row[2] + row[3] + 1) % 36


def packet_summary(q, rows, phase_intervals, digest):
    first = (q + 1) // 2
    z = [right[0] - 4 * left[0] for left, right in zip(rows, rows[1:])]
    require(len(rows) == q and len(z) == q - 1, "packet cardinality")
    hist = tuple(z.count(k) for k in range(-2, 3))
    require(sum(hist) == q - 1, "signed edge alphabet")
    counts = tuple(len(z) - z.count(d) for d in SHIFTS)
    moments = tuple(sum((v - d)**2 for v in z) for d in SHIFTS)
    require(min(moments) == moments[0] + min(0, len(z) - 2 * abs(sum(z))),
            "minimum moment identity")
    for d, count, moment in zip(SHIFTS, counts, moments):
        require(moment == sum(hist[k + 2] * (k - d)**2 for k in range(-2, 3)),
                "histogram moment")
        require(count <= moment <= (2 + abs(d))**2 * count, "moment comparison")
    hits = [0, 0, 0]
    native_ordinary = [0, 0, 0, 0]
    native_different = 0
    for row in rows:
        _, ordinary, g, b, digit, _ = row
        require(digit == b // 9, "quarter and rank disagree")
        for t in range(3):
            shifted = (b - 12 * t) // 9 % 4
            gate = (g % 3 + 1 <= lift(row) % 12 <= g % 3 + 9
                    and t == (lift(row) // 12 - g // 3) % 3)
            require((shifted == g // 3 % 4) == gate, "native gate")
            if gate:
                hits[t] += 1
                if t == 0:
                    native_ordinary[ordinary] += 1
                    native_different += ordinary != digit
    used, unequal, separated, packed = set(), 0, 0, []
    cuts = activation_cuts(q)
    unit = 1 << 48
    lag_square = 0
    pair_energy = 0
    for j in range(q - 8):
        low, high = circle_bounds(phase_intervals[j], unit)
        lag_square += low**2
        a, b = z[j] - z[j + 6], z[j + 1] - z[j + 7]
        pair_energy += a*a + b*b
        if any(first + j + r in cuts for r in range(1, 9)):
            continue
        is_separated = 9 * low >= 2 * unit
        require(is_separated or 9 * high < 2 * unit, "lag separation clearance")
        if a == b == 0:
            require(not is_separated, "separated words agree")
            continue
        unequal += 1
        separated += is_separated
        support = {j + r for r in SUPPORT}
        if is_separated:
            left, right = lift(rows[j]), lift(rows[j + 6])
            require(min((left - right) % 36, (right - left) % 36) >= 7, "lift separation")
            if used.isdisjoint(support):
                used.update(support)
                packed.append(first + j)
                require(activated_residue(first + j) == activated_residue(first + j + 6),
                        "selected support does not return modulo 105")
    require(len(used) == 6 * len(packed), "support overlap")
    require(len(packed) <= min(counts) and pair_energy <= 8 * min(moments), "support costs")
    # One packet pays a single terminal boundary in the squared-error identity.
    require(27 * lag_square <= (12 * min(moments) + 100) * unit**2, "lag moment bound")
    for index, row in enumerate(rows):
        # Keep the full rounded orbit in a hashed byte stream without decimal-size limits.
        rounded = row[0]
        encoded = rounded.to_bytes((rounded.bit_length() + 7) // 8, "big")
        digest.update(len(encoded).to_bytes(4, "big"))
        digest.update(encoded)
        digest.update(bytes(row[1:]))
        if index < len(z):
            digest.update(bytes((z[index] + 2,)))
    digest.update(len(packed).to_bytes(4, "big"))
    for n in packed:
        digest.update(n.to_bytes(4, "big"))
    lag_rate = (1000 * lag_square) // (q * unit**2)
    print_line = (f"q={q} z={hist} H={tuple(hits)} native_ordinary={tuple(native_ordinary)} "
                  f"native_diff={native_different} unequal={unequal} separated={separated} "
                  f"packed={len(packed)} lag_square_per_1000={lag_rate} word_energy={pair_energy}")
    return counts, moments, len(packed), print_line, packed[0]


def fraction_floor(lower, upper):
    floor = lower.numerator // lower.denominator
    require(floor < lower <= upper < floor + 1, "translated strict floor")
    return floor


def check_moving_freeze():
    q = 27
    s, e = q + 1, 9 * q - 1
    retained = lcm_through(e)
    cut = 1 << (e + retained.bit_length() + 3).bit_length()
    odd_cut, exponent = 1, 0
    while odd_cut < cut:
        odd_cut *= 3
        exponent += 1
    taylor, atanh = exact_taylor(cut), exact_atanh(odd_cut)
    gap = atanh - taylor
    step_2, step_3 = cut + cut.bit_length() - 1, odd_cut + exponent
    require(valuation(gap, 2) == -step_2 and valuation(gap, 3) == -step_3, "2,3 peaks")
    for mask in ((), (9, 11, 13, 17)):
        altered = exact_atanh(odd_cut, mask) - exact_taylor(cut, mask)
        require(valuation(altered, 2) == -step_2 and valuation(altered, 3) == -step_3,
                "2,3 peaks after odd-mask change")
    prefix_lcm = lcm_through(max(cut, odd_cut))
    prime_to_six = prefix_lcm // (2**valuation(prefix_lcm, 2) * 3**valuation(prefix_lcm, 3))
    denominator = (prime_to_six << step_2) * 3**step_3
    require((denominator * gap).denominator == 1, "cleared gap")
    require(retained % 6 == 0, "congruence does not protect the poles")
    mesh = Fraction(retained, denominator)
    high = atanh + Fraction(1, 4 * (odd_cut + 2) * 3**odd_cut)
    require(0 < gap < Fraction(1, (cut + 1) << cut), "exact freeze cut sign")
    radius = Fraction(1, (54 * q) << e)
    eighth = radius * Fraction(1, 8)
    require(high - atanh < eighth and mesh < eighth, "freeze resolution")
    k = (atanh * (1 << s)).numerator // (atanh * (1 << s)).denominator - 1
    core = sum((Fraction(1, k << k) for k in (3, 9, 27, 81, 243)), Fraction(0))
    core_tail = Fraction(2, 729 << 729)
    outputs = []
    for d in SHIFTS:
        center = Fraction(k, 1 << s) + Fraction(d, 3 << s)
        grid_index = (center - high - radius * Fraction(1, 2)) * Fraction(denominator, retained)
        delta = (grid_index.numerator // grid_index.denominator) * mesh
        require(delta < 0 and center - radius < atanh + delta < high + delta < center,
                "negative frozen translate")
        shifted = gap - delta
        require(shifted > 0 and valuation(shifted, 2) == -step_2
                and valuation(shifted, 3) == -step_3, "shifted gap sign and valuations")
        integer_change = denominator * (shifted - gap)
        require(integer_change.denominator == 1 and integer_change.numerator % retained == 0,
                "shifted change modulo terminal retained lcm")
        require((retained << e) * gap < Fraction(1, 16 * (cut + 1))
                < (retained << e) * shifted, "unadjusted anchor must reject the freeze")
        previous = None
        for i in range(s, e + 1, 2):
            lower, upper = (atanh + delta) * (1 << i), (high + delta) * (1 << i)
            p = fraction_floor(lower + Fraction(1, 2), upper + Fraction(1, 2))
            g = fraction_floor(36 * core * (1 << i), 36 * (core + core_tail) * (1 << i)) % 36
            b = fraction_floor(36 * (lower - (core + core_tail) * (1 << i)),
                               36 * (upper - core * (1 << i))) % 36
            require((g + b + 1) % 36 == 12 * d % 36, "moving freeze lift")
            require(all((b - 12 * t) // 9 % 4 != g // 3 % 4 for t in range(3)),
                    "moving freeze hit")
            if previous is not None:
                require(p - 4 * previous == d, "moving freeze rounded edge")
            previous = p
        outputs.append(d)
    return (f"freeze q={q} cuts=({cut},{odd_cut}) v2={-step_2} v3={-step_3} "
            f"constants={tuple(outputs)} rows={4*q} seam_checked=1")


def main():
    fixture_count = audit_self()
    lines = [f"AST negative fixtures={fixture_count} active failure=1"]
    lines.extend(check_odd_primes())
    lines.append(check_moving_freeze())
    digest = sha256()
    packet_results = {}
    for q in PACKETS:
        rows, intervals, cut, clearance = ordinary_packet(q)
        counts, moments, packed, line, witness = packet_summary(q, rows, intervals, digest)
        packet_results[q] = counts, moments, packed
        j = witness - (q + 1) // 2
        word = tuple(rows[j + k + 1][0] - 4 * rows[j + k][0] for k in (0, 1, 6, 7))
        ranks = tuple((rows[j + k][2], rows[j + k][3], lift(rows[j + k])) for k in SUPPORT)
        lines.append(f"{line} cut={cut} clearance_exp={clearance}")
        lines.append(f"witness n={witness} z={word} ranks={ranks}")
    for q in PACKETS[:-1]:
        left, right = packet_results[q], packet_results[3*q]
        counts = tuple(a + b for a, b in zip(left[0], right[0]))
        moments = tuple(a + b for a, b in zip(left[1], right[1]))
        packed = left[2] + right[2]
        require(100 * min(counts) >= q and 100 * min(moments) >= 9 * q, "finite targets")
        require(100 * packed >= q, "finite disjoint target")
        lines.append(f"pair q={q} N={(9*q+1)//2} edges={4*q-2} C={counts} "
                     f"M={moments} packed={packed}")
    lines.append(f"row-and-support-sha256={digest.hexdigest()}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
