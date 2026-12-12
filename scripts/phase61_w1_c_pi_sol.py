"""Exact finite replay for Phase 61 W1-C. Run with -I -B or -I -B -O."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


B = 16
LAST = 192


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "forbidden AST operation")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for field in ("id", "attr", "name", "asname"):
                check(getattr(node, field, None) not in forbidden, "inexact name")


def replay_audit():
    audit(Path(__file__).read_bytes())
    fixtures = ("0.25", "1j", "float(1)", "complex(1)", "obj.float()",
                "import complex as x", "from math import x as float",
                "7 / 3", "n /= 2", "assert True")
    for source in fixtures:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST audit accepted a forbidden fixture")
    return len(fixtures)


def floor(x):
    return x.numerator // x.denominator


def nearest(x):
    return floor(x + F(1, 2))


def sign(x):
    return int(x > 0) - int(x < 0)


def beta(n):
    return F(1, 64 * (n + 1)**2)


def sigma(n):
    return F(1, 512 * (n + 1)**3)


def atan_heads(a, parity):
    """Yield nested truncation indices of the specified parity."""
    count, power, total = 0, a, F(0)
    for n in range(LAST + 257):
        threshold = 2**14 * B**n * (n + 1)**3
        while power < threshold or count % 2 != parity:
            total += F((-1)**count, (2 * count + 1) * power)
            count += 1
            power *= a * a
        yield total


def coefficient(n):
    j = 8 * n
    direct = F(4, j + 1) - F(2, j + 4) - F(1, j + 5) - F(1, j + 6)
    combined = F(120 * n*n + 151 * n + 47,
                 (2*n + 1) * (4*n + 3) * (j + 1) * (j + 5))
    check(direct == combined, "combined BBP coefficient")
    if n:
        check(F(120, 2457 * n*n) <= direct < F(15, 64 * n*n), "BBP coefficient bounds")
    return direct


def prime_part(n, primes):
    check(n != 0, "prime part of zero")
    n = abs(n)
    part = 1
    for p in primes:
        while n % p == 0:
            part *= p
            n //= p
    return part


def literal_rows():
    machin = [16*a - 4*b for a, b in zip(atan_heads(5, 0), atan_heads(239, 1))]
    low = machin[-1]
    m = len(machin) - 1
    high = low + F(sigma(m), B**m)
    heads, true, ordinary = [], [], []
    head, den = F(0), 1
    clear_count = odd_count = band_count = gap_band_count = 0
    primes = [p for p in range(7, 8*LAST+1) if all(p % d for d in range(2, isqrt(p)+1))]
    for n, approximation in enumerate(machin[:LAST+1]):
        scale = B**n
        slot = coefficient(n)
        den = lcm(den, slot.denominator)
        head = B*head + slot
        check(lcm(*range(1, 8*n+6, 2)) % den == 0, "odd BBP lcm bound")
        check(0 < scale*low - head <= scale*high - head < beta(n), "literal BBP tail")
        check(0 < scale*(low-approximation) <= scale*(high-approximation) < sigma(n),
              "literal Machin tail")
        check(approximation.denominator % 2 and approximation.numerator % 8 == 4,
              "Machin numerator parity")
        gap = scale*approximation - head
        check(0 < gap < beta(n), "same-row raw gap")
        if n:
            common_den = lcm(den, approximation.denominator)
            signed_num = (gap*common_den).numerator
            check(signed_num % B == (-(head*common_den).numerator) % B, "raw gap residue")
            for p in primes:
                if 3*n < p <= 4*n or (4*n+3 < p <= 8*n and p % 4 == 1):
                    check(head.denominator % p == 0, "prime band lost from BBP head")
                    if n >= 32 and p not in (5, 239):
                        check(approximation.denominator % p and gap.denominator % p == 0,
                              "prime band lost from raw difference")
                        gap_band_count += 1
                    band_count += 1
            if n % 2 == 0:
                check(signed_num % 2 == 1, "even row gap numerator is odd")
                odd_count += 1
        a = (head*den).numerator
        centered = (a + den//2) % den - den//2
        check(nearest(head) % B == ((slot*den).numerator-centered)*pow(den, -1, B) % B,
              "rounded BBP residue")
        check(nearest(scale*low) == nearest(scale*high), "Machin rounding unresolved")
        check(floor(scale*low) == floor(scale*high), "Machin floor unresolved")
        heads.append(nearest(head))
        true.append(nearest(scale*low))
        ordinary.append(floor(scale*low) % B)
        if n:
            digit = ordinary[-1]
            bbp_window = F(a % (B*den), den)
            mach_window = scale*approximation % B
            if digit <= bbp_window and bbp_window + beta(n) <= digit+1:
                if digit <= mach_window and mach_window + sigma(n) <= digit+1:
                    clear_count += 1
            first, second = divmod(digit, 4)
            check(floor(4**(2*n-1)*low) % 4 == first and floor(scale*high) % 4 == second,
                  "aligned base-four decoding")
        for h in range(-7, 8):
            center = true[-1] + F(h, 15)
            check(sign(scale*low - center) == sign(scale*high - center) != 0,
                  "phase sign unresolved")
    stats = clear_count, odd_count, band_count, gap_band_count
    return low, high, machin, heads, true, ordinary, stats


def weighted_windows(x, rounded, true, ordinary, windows):
    phase = [B**n*x - m for n, m in enumerate(true)]
    crosses = [m-r for m, r in zip(true, rounded)]
    check(set(crosses) <= {0, 1}, "crossing range")
    for n in range(1, len(true)):
        g = true[n] - B*true[n-1]
        digit = g - int(phase[n] < 0) + B*int(phase[n-1] < 0)
        check(digit == ordinary[n], "signed-to-ordinary digit")
        if crosses[n-1]:
            check((crosses[n], rounded[n] - B*rounded[n-1], g, digit) == (0, 8, -8, 8),
                  "crossing successor")
    for s, t in windows:
        for h in range(-7, 8):
            z = [e - F(h, 15) for e in phase[s:t+1]]
            w = [sign(e) for e in z[:-1]]
            d = [rounded[n] - B*rounded[n-1] for n in range(s+1, t+1)]
            g = [true[n] - B*true[n-1] for n in range(s+1, t+1)]
            escape = sum(v != h for v in d)
            change = sum(u*(v-a) for u, v, a in zip(w, d, g))
            endpoints = B*w[0]*crosses[s] - w[-1]*crosses[t]
            interior = sum((B*w[j]-w[j-1])*crosses[s+j] for j in range(1, t-s))
            check(change == endpoints + interior, "weighted crossing endpoints")
            moment = sum(abs(e) for e in z[:-1])
            weighted = sum(u*(v-h) for u, v in zip(w, g))
            correction = sum(abs(b)-u*b for u, b in zip(w, z[1:]))
            check(weighted == 15*moment + abs(z[0])-abs(z[-1]) + correction,
                  "unsigned moment identity")
            check((8+abs(h))*escape >= weighted + change >=
                  15*moment + abs(z[0])-abs(z[-1]) + change, "escape count lower bound")
    return len(windows)*15


def control_rows(low, high, machin, step):
    positions = (26, 48, 96, 192, 384, 768)
    lo = 3 + sum(F(8, B**p) for p in positions)
    hi = lo + F(8, 15*B**1023)
    primes = [p for p in range(2, 4*LAST+1) if all(p % d for d in range(2, isqrt(p)+1))]
    head = lift = F(0)
    den = modified_den = 1
    entry = 24
    rounded, true, ordinary = [], [], []
    for n in range(LAST+1):
        scale = B**n
        slot = coefficient(n)
        head = B*head + slot
        previous = B*lift
        lift = previous
        if n == entry:
            start = n
            entry = 3*n//2
            grid = prod(p for p in primes if entry < p <= 3*n)
            check(den % grid == 0, "control grid outside preceding lcm")
            a = nearest(F(scale*grid, step)*(lo-high))
            check(a == nearest(F(scale*grid, step)*(hi-low)), "control packet ambiguous")
            lift = F(step*a, grid)
        den = lcm(den, slot.denominator)
        modified_den = lcm(modified_den, (slot+lift-previous).denominator)
        check(den == modified_den, "control lcm changed")
        modified = head + lift
        if n >= 24:
            check(scale*machin[n] - modified > beta(n), "unadjusted Machin origin veto")
            error = max(abs(scale*(lo-high)-lift), abs(scale*(hi-low)-lift))
            check(2*grid*error <= step*B**(n-start), "control packet error")
            if step == B:
                common_den = lcm(den, machin[n].denominator)
                literal_gap = common_den*(scale*machin[n]-head)
                control_gap = common_den*(scale*machin[n]-modified)
                check((literal_gap-control_gap) % B == 0, "raw control residue differs")
        r, m = nearest(modified), nearest(scale*lo)
        check(m == nearest(scale*hi) and floor(scale*lo) == floor(scale*hi), "control cell")
        rounded.append(r if n >= 24 else m)
        true.append(m)
        ordinary.append(floor(scale*lo) % B)
    mismatches = []
    for n in range(25, LAST+1):
        pair = rounded[n]-B*rounded[n-1], true[n]-B*true[n-1]
        expected = (8, -8) if n in positions else (0, int(n+1 in positions))
        if pair != expected:
            mismatches.append(n)
    return lo, rounded, true, ordinary, mismatches


def repeats(x, rounded, first):
    increments = [0] + [r-B*s for s, r in zip(rounded, rounded[1:])]
    tested = reduced = 0
    for i in range(first, len(rounded)-2):
        for h in range(1, min(8, len(rounded)-2-i)+1):
            period = increments[i+1:i+h+1]
            for t in range(i+h+1, min(len(rounded), i+3*h+1)):
                if increments[t] != increments[t-h]:
                    break
                lag_den = B**h-1
                p = rounded[i+h]-rounded[i]
                q = B**i*lag_den
                rotation = (t-i) % h
                cyclic = period[rotation:] + period[:rotation]
                tail_num = sum(a*B**(h-1-j) for j, a in enumerate(cyclic))
                upper = F(2, B**t)
                residual = q*x-p
                check(residual == F(lag_den, B**(t-i))*(B**t*x-rounded[t])-F(tail_num, B**(t-i)),
                      "periodic signed residual")
                check(abs(residual) < q*upper, "periodic residual bound")
                p_part = prime_part(p, (2, 3, 5, 7))
                q_part = prime_part(q, (2, 3, 5, 17))
                check(q_part == B**i*prime_part(lag_den, (3, 5, 17)), "denominator prime part")
                common = gcd(p, q)
                g_parts = prime_part(common, (2, 3, 5, 7))*prime_part(common, (2, 3, 5, 17))
                check(p_part*q_part == g_parts*prime_part(p//common, (2, 3, 5, 7))
                      *prime_part(q//common, (2, 3, 5, 17)), "prime parts under reduction")
                reduced += int(common > 1)
                tested += 1
    return tested, reduced


def spacing_replay():
    tested = 0
    for p_set, q_set in (((), ()), ((2, 3), (2, 5)), ((5, 239), (5, 239))):
        groups = {}
        for q in range(16, 64):
            for p in range(1, 5*q):
                key = prime_part(p, p_set), prime_part(q, q_set)
                groups.setdefault(key, set()).add(F(p, q))
        for (gp, gq), centers in groups.items():
            ordered = sorted(centers)
            for x, y in zip(ordered, ordered[1:]):
                check(y-x >= F(gp*gq, 64**2), "two-sided prime-pair spacing")
                tested += 1
    return tested


def main():
    print("AST audit fixtures", replay_audit())
    low, high, machin, heads, true, ordinary, stats = literal_rows()
    clear, odd, bands, gap_bands = stats
    windows = [(0, LAST), (24, 48), (25, 26), (24, 25), (26, 27),
               (25, 27), (46, 48), (47, 48), (95, 96), (191, 192)]
    native_checks = weighted_windows(low, heads, true, ordinary, windows)
    x, control, control_true, control_digits, mismatches = control_rows(low, high, machin, 1)
    check(not mismatches, "original control signed support")
    grid_mismatches = control_rows(low, high, machin, B)[-1]
    control_checks = weighted_windows(x, control, control_true, control_digits, windows[1:])
    literal_repeats = repeats(low, heads, 0)
    control_repeats = repeats(x, control, 24)
    print("literal rows 1..192, simultaneous clearances", clear, "odd raw numerators", odd)
    print("raw prime band incidences", bands, gap_bands, "control raw congruences", LAST-23)
    print("factor-16 grid transient signed deviations", *grid_mismatches)
    print("weighted window-symbol checks", native_checks, control_checks,
          "unadjusted control vetoes", LAST-23)
    print("periodic residuals and nontrivial reductions", *literal_repeats, *control_repeats)
    print("grouped adjacent rational spacings", spacing_replay())


if __name__ == "__main__":
    main()
