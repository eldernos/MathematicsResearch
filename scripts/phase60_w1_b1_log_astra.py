"""Exact Phase 60 B1 replay. All printed counts refer to the indicated finite rows."""

import ast
import sys
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        bad_literal = isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex")
        bad_name = isinstance(node, ast.Name) and node.id in ("float", "complex")
        bad_attr = isinstance(node, ast.Attribute) and node.attr in ("float", "complex")
        if bad_literal or bad_name or bad_attr or isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError(type(node).__name__)


def floor(x):
    return x.numerator // x.denominator


def pin(lo, hi):
    integer = floor(lo)
    check(lo <= hi and floor(hi) == integer, "enclosure straddles a floor")
    return integer


def digit(x):
    return floor(4 * x) % 4


def grid_tests():
    # Units of 1/d on the circle. Signed ideal displacements have denominator 4*d.
    d = 720
    rows = ties = equality = 0
    least = 9
    near = set()
    for u in range(d):
        distance = min(3 * u % d, -3 * u % d)
        if 5 * distance < d:
            continue
        for v in range(d):
            hits = 0
            errors = []
            for j in range(9):
                g = (v + j * (d // 9)) % d
                error = (4 * g - u + d // 2) % d - d // 2
                errors.append(abs(error))
                matches = (12 * g // d) % 4 == (4 * (u - g) // d) % 4
                hits += matches
                if 72 * abs(error) <= 4 * d:
                    common = 3 * (4 * g - error)
                    check(min(common % d, -common % d) == distance, "common clearance")
                    check(matches, "nearest witness including a tie")
            smallest = min(errors)
            near.add(smallest)
            check(72 * smallest <= 4 * d and hits >= 2, "circle covering")
            ties += 72 * smallest == 4 * d
            equality += 5 * distance == d
            least = min(least, hits)
            rows += 1
    check(least == 2 and ties and equality and {38, 39, 40} <= near, "grid boundary coverage")
    u, v = F(1, 15), F(1, 80)
    witnesses = [j for j in range(9) if digit(3 * (v + F(j, 9))) == digit(u - v - F(j, 9))]
    check(witnesses == [0, 7], "sharp separated row")
    # Check both sides of each threshold at finer scales. e is the signed offset.
    for k in range(4):
        for sign in (-1, 1):
            for bump in (-1, 0, 1):
                u = F(1, 3) + sign * (F(1, 15) + F(bump, 10**8))
                ideal = F(u + k, 4)
                for side in (-1, 1):
                    for tick in (-1, 0, 1):
                        e = side * (F(1, 72) + F(tick, 10**8))
                        g = ideal + e
                        check(digit(3 * g) == digit(u - g), "near separating threshold or grid tie")
    return f"cover denominator={d} separated_pairs={rows} clearance_equal={equality} ties={ties} min_hits={least}"


def signed_floors():
    tests = crosses = 0
    for end in (4, 6, 8):
        scale = 1 << (end + 2)
        for k in range(-scale, scale + 1):
            for left, right in ((-2, -1), (-1, 0), (0, 1), (-1, 1)):
                lo, hi = F(4 * k + left, 4 * scale), F(4 * k + right, 4 * scale)
                minus, plus = floor(scale * lo), floor(scale * hi)
                for w in range(2, end + 1, 2):
                    digits_differ = any(digit((1 << i) * lo) != digit((1 << i) * hi)
                                        for i in range(2, w + 1, 2))
                    crossed = plus == minus + 1 and plus % (1 << (end - w)) == 0
                    check(crossed == digits_differ, "nested floors")
                    units = 1 << (w + 2)
                    boundary = F(floor(units * hi), units)
                    check(crossed == (lo < boundary <= hi), "open left, closed right")
                    tests += 1
                    crosses += crossed
    return f"signed_floor_cases={tests} crossings={crosses}"


def cores(limit):
    k = 3
    while k <= limit:
        yield k
        k *= 3


def ordinary_bounds(bits):
    # Floor every positive ordinary Taylor summand on a common dyadic grid.
    low = sum((1 << (bits - k)) // k for k in range(1, bits + 1))
    return F(low, 1 << bits), F(low + bits + 1, 1 << bits)


def terminal(lo, hi, end):
    return pin((4 << end) * lo, (4 << end) * hi)


def digits_at(word, end, shift):
    return (word >> (end - shift)) % 4


def shifted_counts(rem_lo, rem_hi, s_lo, s_hi, end, shifts, size):
    whole, early = [], []
    for j in range(9):
        delta = F(j, 9)
        lab = terminal(3 * (s_lo + delta), 3 * (s_hi + delta), end)
        rem = terminal(rem_lo - delta, rem_hi - delta, end)
        flags = [digits_at(lab, end, i) == digits_at(rem, end, i) for i in shifts]
        whole.append(sum(flags))
        early.append(sum(flags[:size]))
    return early, whole


def full_digit_word(number, length):
    return [digit(4**k * number) for k in range(length)]


def exceptional(y, d, s):
    power = 4**s
    prefix = floor(power * y) % power
    prefix_allowed = all(((prefix >> (2 * k)) % 4) != 3 for k in range(s))
    return prefix_allowed and F(1, 4) - d <= (power * y) % 1 < 1 - d


def replay_pair(heads, labels, rlo, rhi, xlo, xhi, core, emit):
    q, period, length = 729, 81, 2
    previous = None
    for j in (4, 4 + period):
        ell = q + 1 + 2 * j
        y = heads[ell]
        power = 4**length
        drift = heads[ell + 2 * length] - power * y
        check(labels[j:j + 6] == [3, 3, 0, 2, 1, 0], "placed block with guard")
        entry_lo, entry_hi = (1 << ell) * rlo, (1 << ell) * rhi
        tau_lo, tau_hi = entry_lo - y, entry_hi - y
        check(0 < drift < power * tau_lo <= power * tau_hi < F(1, 4), "positive placed tails")
        raw = [digit(heads[ell + 2 * t]) for t in range(length + 1)]
        word = pin(4 * power * entry_lo, 4 * power * entry_hi) % (4 * power)
        actual = full_digit_word(F(word, 4 * power), length + 1)
        preds = labels[j:j + length + 1]
        short_fail = not any(a == b for a, b in zip(raw, preds))
        genuine_fail = not any(a == b for a, b in zip(actual, preds))
        check(exceptional(y, drift, length) == short_fail, "short exceptional set")
        check(exceptional(y, power * tau_lo, length) == genuine_fail
              and exceptional(y, power * tau_hi, length) == genuine_fail, "genuine exceptional set")
        den = lcm(*range(1, ell + 1)) // 3
        seed = (q // 3) << (ell.bit_length() - 1)
        numerator = den * y
        check(numerator.denominator == 1, "entry numerator integral")
        quotient, residue = divmod(numerator.numerator, seed)
        digest = sha256(str(numerator.numerator).encode("ascii")).hexdigest()
        emit(f"entry q=729 i={ell} seed={residue}/{seed} quotient_mod64={quotient % 64} J_decimal_sha256={digest} raw={raw} true={actual}")
        if previous is not None:
            first, old_y = previous
            shift = (1 << ell) - (1 << first)
            taylor_lag = sum(F(1 << (2 * period - k), first + k) for k in range(1, 2 * period + 1))
            check(y == 4**period * old_y + taylor_lag, "true Taylor drift")
            check((shift * core) % 1 == F(2, 3), "signed clock step")
            # y'-y = shift*X + 1/3 + Omega_first - Omega_last (mod 1).
            gap = F(2 * period, (first + 1) * (ell + 1))
            low = y - old_y - shift * xhi - F(1, 3)
            high = y - old_y - shift * xlo - F(1, 3)
            base = pin(low, high)
            check(F(gap, 2) < low - base <= high - base < gap, "signed ordinary-tail difference")
        previous = (ell, y)


def packet(q, emit):
    first, w, end = q + 1, 2 * ((5 * q) // 8), 3 * q - 1
    shifts = range(first, end + 1, 2)
    size = (w - first) // 2 + 1
    e_lcm = lcm(*range(1, end + 1))
    t = end + e_lcm.bit_length() + 4
    m = (t + 3) // 3
    f = sum(F(2, (2 * k + 1) * 3**(2 * k + 1)) for k in range(m))
    tol = F(1, 1 << t)
    xlo, xhi = ordinary_bounds(2 * t + 32)
    check(f < xlo < xhi < f + tol, "fixed atanh enclosure vs independent Taylor floors")
    core = sum(F(1, k << k) for k in cores(q))
    core_bound = F(2, (3 * q) << (3 * q))
    s_lo = core + F(1, (3 * q) << (3 * q))
    s_hi = s_lo + F(2, (9 * q) << (9 * q))
    check(core < s_lo < s_hi < core + core_bound, "outward core bounds")
    lo, hi = f - core - core_bound, f + tol - core
    rlo, rhi = xlo - s_hi, xhi - s_lo
    check(lo < rlo < rhi < hi and (4 << end) * (hi - lo) < 1, "broad endpoints")
    denom = q << (w + 2)
    check((denom * core).denominator == 1 and denom**3 * (core_bound + tol)**2 < 1,
          "smooth denominator and squared exponent margin")
    minus, plus = floor((4 << end) * lo), floor((4 << end) * hi)
    actual = terminal(rlo, rhi, end)
    check(minus <= actual <= plus <= minus + 1 and (minus >> (end - w)) == (plus >> (end - w)),
          "agreement on early window")
    labels_word = terminal(3 * s_lo, 3 * s_hi, end)
    labels = [digits_at(labels_word, end, i) for i in shifts]
    check(labels == [digit(F(-3 * pow(4, j, q), q)) for j in range(q)], "literal ternary clock")
    early, full = shifted_counts(rlo, rhi, s_lo, s_hi, end, shifts, size)
    separated = []
    for i in shifts:
        # X is irrational, so neither endpoint of [1/5,4/5] occurs.
        cell = pin((15 << i) * xlo, (15 << i) * xhi) % 5
        separated.append(1 <= cell <= 3)
    check(sum(early) >= 2 * sum(separated[:size]) and sum(full) >= 2 * sum(separated),
          "separated-row count")
    cut = sum(F(1, k << k) for k in range(1, t + 1))
    check(cut < xlo and xhi < cut + F(1, (t + 1) << t), "ordinary tail signs")
    heads = {}
    y = F(0)
    powers = set(cores(end))
    short = early_correction = 0
    den_all = 1
    for i in range(1, w + 1):
        den_all = lcm(den_all, i)
        y *= 2
        if i not in powers:
            y += F(1, i)
        if i < first or i % 2:
            continue
        heads[i] = y
        den = den_all // 3
        # cut = sum to t. After subtracting the ordinary tail i+1..t,
        # the literal anchor differs from y by exactly 2^i*(f-cut).
        anchor_error = (den << i) * (f - cut)
        check(-F(1, 16) < anchor_error < F(1, 16 * (t + 1)), "signed unwrapped error")
        check(floor(den * y + anchor_error + F(1, 2)) == den * y, "unadjusted numerator floor")
        lab = labels[(i - first) // 2]
        z = (digit(y) - lab) % 4
        short += z == 0
        bits = [floor((4 * y) % 1 + 4 * ((1 << i) * endpoint - y)) for endpoint in (lo, hi)]
        check(bits[0] == bits[1] and bits[0] in (0, 1), "both endpoint carry bits")
        early_correction += bits[0] * (int(z == 3) - int(z == 0))
    check(short + early_correction == early[0], "equation (6)")
    emit(f"log q={q} M={short} sepW={sum(separated[:size])} sepB={sum(separated)} W={early} B={full}")
    if q == 729:
        replay_pair(heads, labels, rlo, rhi, xlo, xhi, core, emit)

    # Terminating digits never arise for 3S plus a rational.
    for name, offset in (("normal", F(1, 3)), ("Cantor12", F(2, 5))):
        cw, cb = shifted_counts(3 * s_lo + offset, 3 * s_hi + offset, s_lo, s_hi, end, shifts, size)
        check(cb[0] == 0, "same-core avoiding control")
        if name == "normal":
            check(cb[3] == q and cb[6] == 0, "normal control fixed shifts")
            if q >= 243:
                check(all(cb[j] == 2 * (q // 9) for j in (1, 2, 4, 5, 7, 8)), "six exact shifted totals")
            for j in range(9):
                rem = terminal(3 * s_lo + offset - F(j, 9), 3 * s_hi + offset - F(j, 9), end)
                lab = terminal(3 * (s_lo + F(j, 9)), 3 * (s_hi + F(j, 9)), end)
                for i in shifts:
                    residue = (3 - (1 << (i + 2)) * j) % 9
                    if min(residue, 9 - residue) >= 3:
                        check(digits_at(rem, end, i) != digits_at(lab, end, i), "forbidden difference")
        else:
            check({((1 << i) * offset) % 1 for i in shifts} == {F(2, 5), F(3, 5)}, "Cantor orbit")
        emit(f"{name} q={q} W={cw} B={cb}")

    if q == 243:
        grid = lcm(*(d for d in range(1, (first + 2) // 3 + 1) if gcd(d, 210) == 1))
        fresh = 9 * prod(p for p in range(first + 1, 3 * q)
                         if all(p % d for d in range(2, isqrt(p) + 1)))
        nearest = pin((grid << first) * xlo + F(1, 2), (grid << first) * xhi + F(1, 2))
        z = fresh * ((-nearest * pow(fresh, -1, grid)) % grid)
        delta = F(z, grid << first)
        check(grid.bit_length() == 94 and z % grid and z % fresh == 0, "BA-268 exact CRT lift")
        bw, bb = shifted_counts(rlo + delta, rhi + delta, s_lo, s_hi, end, shifts, size)
        raw = sum(digit(heads[i] + (1 << i) * delta) == labels[j] for j, i in enumerate(shifts[:size]))
        extended = terminal(rlo + delta, rhi + delta, end)
        check(all(digits_at(extended, end, i) != labels[j] for j, i in enumerate(shifts[:47])),
              "BA-268 extended misses")
        for i in shifts[:size]:
            den = lcm(*range(1, i + 1)) // 3
            change = (den << i) * delta
            seed = (q // 3) << (i.bit_length() - 1)
            check(change.denominator == 1 and change and change % seed == 0, "same seed, distinct numerator")
        check((short, early[0], full[0], raw, bw[0], bb[0]) == (6, 6, 56, 0, 0, 52), "BA-268 regression")
        emit(f"BA-268 q=243 M={raw} W={bw} B={bb} extended_native=0/47")


def main():
    audit(Path(__file__).read_bytes())
    for probe in ("1.0", "1j", "float(1)", "complex(1)", "builtins.float(2)", "x / y", "x /= y", "assert x"):
        try:
            audit(probe)
        except ValueError:
            continue
        raise ArithmeticError("AST accepted " + probe)
    lines = [grid_tests(), signed_floors()]
    for q in (9, 27, 81, 243, 729):
        packet(q, lines.append)
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
