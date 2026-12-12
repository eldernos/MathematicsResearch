"""Exact finite witnesses for the Phase 60 A/E exchange. Run with -I -B [ -O ]."""

import ast
import sys
from fractions import Fraction as F
from math import isqrt, lcm, prod
from pathlib import Path


def check(test, message):
    if not test:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "forbidden operation")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            check(all(getattr(node, key, None) not in forbidden
                      for key in ("id", "attr", "name", "asname")), "inexact name")


def nearest(x):
    return (2*x.numerator + x.denominator) // (2*x.denominator)


def atan_box(q, scale):
    """Alternating series at 1/q in outward-rounded units of 1/scale."""
    low = high = j = 0
    power = q
    while (2*j + 1)*power <= scale:
        term, rem = divmod(scale, (2*j + 1)*power)
        ceil = term + bool(rem)
        if j % 2:
            low, high = low - ceil, high - term
        else:
            low, high = low + term, high + ceil
        power *= q*q
        j += 1
    return low - j % 2, high + (1 - j % 2)


def machin_box():
    scale = 16**1024
    a, b = atan_box(5, scale)
    c, d = atan_box(239, scale)
    return F(16*a - 4*d, scale), F(16*b - 4*c, scale)


def round_box(low, high):
    check(low <= high and nearest(low) == nearest(high), "ambiguous rounded enclosure")
    return nearest(low)


def coefficient(n):
    k = 8*n
    return F(4, k+1) - F(2, k+4) - F(1, k+5) - F(1, k+6)


def check_residue(head, slot, den):
    numerator, terminal = den*head, den*slot
    check(den % 2 == 1 and numerator.denominator == terminal.denominator == 1,
          "odd lcm numerator")
    centered = (numerator.numerator + den//2) % den - den//2
    residue = (terminal.numerator-centered)*pow(den, -1, 16) % 16
    check(residue == nearest(head) % 16, "terminal coefficient residue")


def rows(last):
    # One middle-half choice in each one-cell shell j=4,...,9.
    positions = (26, 48, 96, 192, 384, 768)
    for j, pos in enumerate(positions, 4):
        a = 2**j
        check(5*a <= 4*pos < 7*a, "position outside the middle half")
    yl = 3 + sum(F(8, 16**p) for p in positions)
    yu = yl + F(8, 15*16**1023)
    pl, pu = machin_box()
    check((pl*16**8)//1 == (pu*16**8)//1 == 0x3243F6A88, "pi anchor")
    primes = [p for p in range(2, 4*last+1) if all(p % d for d in range(2, isqrt(p)+1))]
    native = []
    model = []
    head = lift = F(0)
    entry = 24
    den = model_den = 1
    prime_checks = vetoes = 0
    entry_denominators = []
    for n in range(last+1):
        scale = 16**n
        slot = coefficient(n)
        head = 16*head + slot
        propagated = 16*lift
        lift = propagated
        if n == entry:
            start = n
            entry = 3*n//2
            grid = prod(p for p in primes if entry < p <= 3*n)
            check(den % grid == 0, "splice grid outside old lcm")
            lift = F(round_box(scale*grid*(yl-pu), scale*grid*(yu-pl)), grid)
            entry_denominators.append((lift-propagated).denominator)
        modified = head + lift
        den = lcm(den, slot.denominator)
        model_den = lcm(model_den, (slot + lift - propagated).denominator)
        check(den == model_den, "prefix coefficient lcm")
        check_residue(head, slot, den)
        check_residue(modified, slot + lift - propagated, model_den)
        check(0 < scale*pl-head <= scale*pu-head < F(1, 64*(n+1)**2), "literal BBP tail")
        native.append((nearest(head), round_box(scale*pl, scale*pu)))
        model.append((nearest(modified), round_box(scale*yl, scale*yu)))
        if n >= 24:
            for p in primes:
                if 3*n < p <= 4*n:
                    check(all(d % p for d in entry_denominators), "changed slot principal part")
                    prime_checks += 1
            error = max(abs(scale*(yl-pu)-lift), abs(scale*(yu-pl)-lift))
            check(2*grid*error <= 16**(n-start), "propagated packet error")
            check(model[-1][0] == (scale*yl)//1 == (scale*yu)//1 and
                  model[-1][1]-model[-1][0] == int(n+1 in positions), "spike rounding")
            veto = scale*pl-modified > F(1, 64*(n+1)**2)
            check(veto, "unadjusted Machin tail test")
            vetoes += veto
    return native, model, positions, prime_checks, vetoes


def counts(data, first, last):
    signed = [data[n][0]-16*data[n-1][0] for n in range(first, last+1)]
    true = [data[n][1]-16*data[n-1][1] for n in range(first, last+1)]
    check(all(abs(v) <= 8 for v in true), "true signed range")
    # The very first splice entry may have an arbitrary unwrapped increment.
    # L uses the literal signed definition even on this finite transient.
    rows_here = data[first:last+1]
    active = sum(bool(r % 16) for r, m in rows_here)
    common = sum(bool(r % 16) and r == m for r, m in rows_here)
    escape = min(sum(v != h for v in signed) for h in range(-7, 8))
    confirmed_escape = min(sum(r == m and r % 16 != h % 16 for r, m in rows_here)
                           for h in range(-7, 8))
    agree = sum(d == g != 0 for d, g in zip(signed, true))
    return active, common, escape, confirmed_escape, agree


def check_waits(data, first, last):
    """Test every terminal prefix of every quiet run, including a final crossing."""
    tests = 0
    for h in range(-7, 8):
        start = first-1
        for t in range(first, last+1):
            r, m = data[t]
            if r == m and r % 16 != h % 16:
                start = t
                continue
            # Without a confirmed escape, only the terminal row can cross.
            end = t - int(r != m)
            check(end >= start and 15*data[end][0]+h ==
                  16**(end-start)*(15*data[start][0]+h), "quiet word rational")
            if r != m and t < last:
                u, v = data[t+1]
                check(u == v and u-16*r == 8 and v-16*m == -8, "crossing successor")
            tests += 1
    return tests


def log_small(q):
    # Twice the positive atanh series, including a geometric bound on the tail.
    check(1 <= q <= 2, "log range")
    z = F(q-1, q+1)
    terms = 18
    low = 2*sum(F(z**(2*j+1), 2*j+1) for j in range(terms))
    tail = F(2*z**(2*terms+1), (2*terms+1)*(1-z*z))
    return low, low + tail


def log_box(q):
    k = 0
    while q >= 2:
        k += 1
        q = F(q, 2)
    a, b = log_small(F(2))
    c, d = log_small(q)
    return k*a+c, k*b+d


def reciprocal_bucket(low, high):
    a, b = F(10**6, high), F(10**6, low)
    check(a//1 == b//1, "unresolved coefficient")
    return a//1


def coefficients():
    # Decimal digits are external data from the last displayed bound in ZZ.
    printed = F("7.10320533413700172750577342281")
    upper = F("7.103205334138")
    check(F("7.103205334137") < printed < printed + F(1, 10**29) < upper < F("7.104"),
          "published rounding direction")
    low = log_box(printed)[0]
    high = log_box(upper)[1]
    prefix = reciprocal_bucket(low, high)
    print("ZZ coefficient floors in millionths: counts", prefix,
          "factor-half only", reciprocal_bucket(2*low, 2*high))
    gaps = []
    for b in (2, 3, 10, 16):
        bl, bu = log_box(F(b))
        gaps.append(reciprocal_bucket(low*bl, high*bu))
        for goal in (1, 10, 100, 1000):
            slope = 1 + F(1, b*goal)
            log_upper = log_box(slope)[1]
            check(log_upper < F(1, goal) and log_upper*bu < F(1, goal),
                  "smooth slope misses target")
    check(prefix == 510061 and gaps == [735863, 464278, 221517, 183965], "ZZ coefficients")
    check(log_box(F(16)) == tuple(4*v for v in log_box(F(2))), "radix normalization")
    print("ZZ gap floors at bases 2,3,10,16:", *gaps, " smooth slope tests 16")


def euler_masks():
    maxima = []
    total = 0
    for length in range(1, 11):
        mask = (1 << length)-1
        best = 0
        for flags in range(2 << length):
            # Bit i of out is the edge from arrival i to i+1 (zero-based).
            out = flags >> 1
            either = (flags | out) & mask
            two_edges = out & (out >> 1)
            for covered in range(mask+1):
                if covered & (covered >> 1) & out or covered & (covered >> 2) & two_edges:
                    continue
                best = max(best, (covered & either).bit_count())
        total += (mask+1)*(2 << length)
        check(best == length//2 + 1, "two-spacing extremum")
        maxima.append(best)
    print("Euler exhaustive masks", total, "maxima L=1..10:", *maxima)


def main():
    audit(Path(__file__).read_bytes())
    for fixture in ("1.0", "1j", "float(1)", "complex(1)", "x.float", "from x import complex",
                    "from x import y as float", "1/2", "x /= 2", "assert x"):
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError("audit accepted " + fixture)
    native, control, positions, checks, vetoes = rows(192)
    print("N, origin, first, active, common, modal escape, confirmed modal escape, equal nonzero")
    pi_prefixes = {32: (30, 26), 64: (60, 55), 128: (122, 115), 192: (179, 174)}
    for n in (32, 64, 128, 192):
        for name, data in (("pi", native), ("y8", control)):
            for first in (1, 25):
                result = counts(data, first, n)
                if name == "pi" and first == 1:
                    active, escape = pi_prefixes[n]
                    check(result == (active, active, escape, escape, active), "literal prefix")
                if name == "y8" and first == 25:
                    spikes = sum(first <= p <= n for p in positions)
                    check(result == (spikes, spikes, spikes, spikes, 0), "sparse counts")
                    union = sum(bool(r % 16 or m % 16) for r, m in data[first:n+1])
                    check(union == 2*spikes, "sharp common-to-union retention")
                print(n, name, first, *result)
    print("quiet-word endpoint checks pi/y8:", check_waits(native, 1, 192),
          check_waits(control, 25, 192), " slot checks", checks, " literal vetoes", vetoes)
    coefficients()
    euler_masks()


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
