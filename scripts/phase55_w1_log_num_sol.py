"""Replay the Phase 55 absolute-numerator and signed-window checks."""

import ast
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path


LEVELS = tuple(3**m for m in range(1, 9))
ALPHABETS = tuple(combinations(range(4), 2))
G243 = 24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625
C243 = 21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003
CELL243 = 1042193097256272595132882080680689041024210728929440855018638888705077774464
CARD_GRID = 687428691868783865
CARD = Fraction(440082329556020601, CARD_GRID)


def require(condition, description):
    if not condition:
        raise ValueError(description)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("forbidden arithmetic or unchecked condition")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("forbidden numeric literal")
        if isinstance(node, (ast.Name, ast.Attribute)) and (
            (node.id if isinstance(node, ast.Name) else node.attr) in ("float", "complex")
        ):
            raise ValueError("forbidden numeric type")


def audit_selftest():
    audit(Path(__file__).read_text(encoding="utf-8"))
    banned = ("a=0.0", "a=1j", "a=b/c", "assert a", "a=float(1)",
              "a=complex(1)", "a=b.float(1)", "a=b.complex(1)", "a /= b")
    for source in banned:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST audit missed " + source)
    print("AST: source accepted; all", len(banned), "negative controls rejected")


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def part(value, prime):
    result = 1
    while value % prime == 0:
        value //= prime
        result *= prime
    return result


def residue(value, modulus):
    require(gcd(value.denominator, modulus) == 1, "nonunit modular denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def prime(value):
    return value > 1 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def head_data():
    n_max = 2 * LEVELS[-1]
    selected = {index for q in LEVELS for index in (q - 1, q, q + 1, 2*q)}
    legendre = {0: (1, Fraction(0)), 1: (3, Fraction(2))}
    previous_d, d = 1, 3
    previous_n, n = Fraction(0), Fraction(2)
    for order in range(1, n_max):
        weight = 3 * (2*order + 1)
        next_d, remainder = divmod(weight*d - order*previous_d, order + 1)
        require(remainder == 0, "Delannoy recurrence division")
        next_n = (weight*n - order*previous_n) * Fraction(1, order + 1)
        if order + 1 in selected:
            require(d*next_n - next_d*n == Fraction(2, order + 1), "adjacent determinant")
            legendre[order + 1] = (next_d, next_n)
        previous_d, d = d, next_d
        previous_n, n = n, next_n

    logs = {}
    common = 1
    numerator = 0
    power = 1
    for j in range(1, LEVELS[-1] + 1):
        power *= 3
        coefficient = 2**(j + 1) + (1 + 4*(-1)**(j - 1))*power
        next_common = lcm(common, j)
        numerator = 27*(next_common // common)*numerator + (next_common // j)*coefficient
        common = next_common
        if j in LEVELS:
            denominator = common*power**3
            scale = j*power**3
            logs[j] = Fraction(numerator, denominator)
            require(residue(scale*logs[j], 3) != 0, "logarithmic 3-unit")
    return legendre, logs


def laurent_head(order):
    # Independent construction by successive multiplication by 3-t-2/t.
    row = [1]
    for _ in range(order):
        extended = [0] * (len(row) + 2)
        for index, value in enumerate(row):
            extended[index] -= 2*value
            extended[index + 1] += 3*value
            extended[index + 2] -= value
        row = extended
    numerator = -2*sum(
        (Fraction(row[order+j] * (2**j - 1), j) for j in range(1, order + 1)),
        Fraction(0),
    )
    return row[order], numerator


def log_enclosure(bits):
    # The omitted series and all fixed-point rounding errors have separate bounds.
    scale = 1 << bits
    power, order, lower = 3, 1, 0
    while power <= 4*scale:
        lower += 2*scale // (order*power)
        power *= 9
        order += 2
    terms = (order - 1) // 2
    # The geometric tail is less than 9/(4*power), hence less than 1/scale.
    return Fraction(lower, scale), Fraction(lower + terms + 1, scale)


def stoneham_enclosure():
    power = 3
    lower = Fraction(0)
    for _ in range(7):
        lower += Fraction(1, power*(1 << power))
        power *= 3
    return lower, lower + Fraction(2, power*(1 << power))


def crt_remainder(value, scale, primes):
    """Use prime powers through q and one coprime block for every larger factor."""
    denominator = value.denominator
    residual = denominator
    blocks = []
    for p in primes:
        if residual % p == 0:
            divisor = part(residual, p)
            blocks.append(divisor)
            residual //= divisor
    if residual > 1:
        blocks.append(residual)
    remainder = 0
    for divisor in blocks:
        cofactor = denominator // divisor
        require(gcd(cofactor, divisor) == 1, "CRT coprimality")
        local = (scale % divisor) * (value.numerator % divisor) * pow(cofactor, -1, divisor)
        remainder += (local % divisor)*cofactor
    result = remainder % denominator
    require(result == scale*value.numerator % denominator, "whole scaled CRT reconstruction")
    return result


def signed_window(lower, upper, start, count, primes):
    scale = 4**(start + count)
    a = floor(scale*lower)
    b = ceil(scale*upper) - 1
    remainder = crt_remainder(lower, scale, primes)
    upper_remainder = crt_remainder(upper, scale, primes)
    require(b == floor(scale*upper) - int(upper_remainder == 0), "strict upper endpoint")
    gap = scale*(upper - lower)
    require(0 < gap and (a == b) == (gap <= Fraction(lower.denominator - remainder, lower.denominator)),
            "signed right endpoint and carry")
    require(a == b, "signed bracket straddles a radix boundary")
    return a % 4**count


def word(lo, hi, start_bits, width):
    scale = 1 << (start_bits + width)
    a = floor(lo*scale)
    b = floor(hi*scale)
    require(a == b, "independent enclosure straddles radix boundary")
    return a % (1 << width)


def digits(value, count):
    return tuple(value >> (2*i) & 3 for i in range(count - 1, -1, -1))


def counts(values):
    return tuple(values.count(i) for i in range(4))


def protected(lo, hi, core_lo, core_hi, start, count, mult):
    hits = 0
    for shift in range(start, start + count - 1):
        u = word(mult*core_lo, mult*core_hi, 2*shift, 4)
        v = word(mult*(lo-core_hi), mult*(hi-core_lo), 2*shift, 4)
        w = word(mult*lo, mult*hi, 2*shift, 4)
        t = (u+v) % 16
        require(w in (t, (t+1) % 16), "two-clock carries")
        if t <= 3:
            require(0 in digits(w, 2), "protected digit")
            hits += 1
    return hits


def joint_union(count):
    union = set()
    incidences = 0
    for source in ALPHABETS:
        for target in ALPHABETS:
            states = {(h, 0) for h in range(9)}
            for i in range(count):
                following = set()
                for carry, suffix in states:
                    for digit in source:
                        leading, output = divmod(9*digit + carry, 4)
                        if output in target:
                            following.add((leading, suffix + digit*4**i))
                states = following
            accepted = {value for _, value in states}
            union.update(accepted)
            incidences += len(accepted)
    return len(union), incidences


def check_level(q, data, logs, lo, hi):
    d0, n0 = data[q-1]
    d1, n1 = data[q]
    d2, n2 = data[q+1]
    d_end, n_end = data[2*q]
    for d, n in ((d0, n0), (d_end, n_end)):
        require(d % 3 == 1 and residue(n, 9) == 0, "3-primary depth vanishes")
        require(residue(n, 27) != 0, "finite numerator valuation equals two")
    require(part(d1, 3) == 3*q and residue(Fraction(d1, 3*q), 3) == 1, "central Delannoy valuation and unit")
    require(residue(q*n1 - Fraction(2, d0), 27*q*q) == 0, "central absolute numerator congruence")
    correction = Fraction(2*(2*q + 1), (q+1)*d0)
    require(residue(Fraction(q, 3)*n2 - correction, 3*q*q) == 0, "right absolute numerator congruence")

    if q == 3:
        return
    p = next(candidate for candidate in range(q + 1, (4*q + 2) // 3) if prime(candidate))
    start = count = (p + 1) // 2
    primes = [candidate for candidate in range(2, q+2) if prime(candidate)]
    s = n2*Fraction(1, d2)
    l = logs[q]
    upper = min(l, s + Fraction(1, 7*(q + 1)*d1*d2))
    require(s < lo < hi < upper, "signed bracket independent log check")
    exact = signed_window(s, upper, start, count, primes)
    require(exact == signed_window(n0*Fraction(1, d0), l, start, count, primes), "literal Phase 54 pair")
    require(exact == word(lo, hi, 2*start, 2*count), "whole signed word versus Taylor enclosure")
    actual = digits(exact, count)
    print(f"q={q} p={p} D={count} first_zero_digit={start+actual.index(0)+1} counts={counts(actual)}")


def check_witnesses(data, logs, lo, hi):
    q, start, count = 243, 126, 126
    d0, n0 = data[q-1]
    d1, _ = data[q]
    d2, n2 = data[q+1]
    lower = n2*Fraction(1, d2)
    upper = min(logs[q], lower + Fraction(1, 7*(q + 1)*d1*d2))
    s = n0*Fraction(1, d0)
    l = logs[q]
    require(gcd(l.denominator, s.denominator) == 64*G243 and gcd(C243,G243) == 71, "j=6 grid")
    delta = Fraction(C243, G243)
    require(all((head+delta).denominator == head.denominator for head in (l, s)), "j=6 denominators")
    require((l+delta)-(s+delta) == l-s, "j=6 head difference")
    anchors = [p for p in range(5, q+1) if p*p > q and G243 % p == 0 and prime(p)]
    changed = [p for p in anchors if residue(p*(l+delta), p) != residue(p*l, p)]
    require(73 in changed, "j=6 violates the absolute L anchor at 73")
    core_lo, core_hi = stoneham_enclosure()
    require(word(lo-core_hi+delta, hi-core_lo+delta, 2*start, 2*count) == CELL243 // 9,
            "j=6 remainder cell word")
    rho_lo = ((lo-core_hi)*4**start) % 1
    rho_hi = ((hi-core_lo)*4**start) % 1
    require(rho_lo < rho_hi, "unwrapped remainder phase enclosure")
    cells = 9*4**count
    target = Fraction(2*CELL243 + 1, 2*cells)
    h = floor(G243*(target-rho_lo))
    require(h == floor(G243*(target-rho_hi)), "midpoint steering floor")
    require(C243 == (h+6)*pow(4, -start, G243) % G243, "j=6 midpoint reconstruction")
    phase_offset = (4**start*delta) % 1
    require(floor(cells*(rho_lo+phase_offset)) % cells == CELL243
            == floor(cells*(rho_hi+phase_offset)) % cells, "j=6 full joint cell")
    for mult, expected, genuine_hits in ((1, (0, 46, 58, 22), 29), (9, (0, 54, 49, 23), 32)):
        proxy = digits(word(mult*(lo+delta), mult*(hi+delta), 2*start, 2*count), count)
        require(counts(proxy) == expected, "j=6 zero-free digit counts")
        require(protected(lo+delta, hi+delta, core_lo, core_hi, start, count, mult) == 0, "j=6 two clocks")
        require(protected(lo, hi, core_lo, core_hi, start, count, mult) == genuine_hits, "actual two clocks")
    proxy_word = signed_window(lower+delta, upper+delta, start, count, anchors)
    require(proxy_word == word(lo+delta, hi+delta, 2*start, 2*count), "j=6 signed bracket certifies proxy too")
    require(proxy_word != word(lo, hi, 2*start, 2*count), "j=6 word differs")
    require(residue(delta, 9) == 7 and residue(n0+delta*d0, 9) == 1,
            "j=6 violates absolute Legendre numerator modulo nine")
    # b/32 clears at the first shift and has smaller 2-depth than either head.
    adjusted = delta - Fraction(35, 32)
    require(0 < lo+adjusted < hi+adjusted < 1 and residue(d0*adjusted, 9) == 0,
            "j=6 normalized adjustment restores the modulo-nine anchor")
    require(all((head+adjusted).denominator == head.denominator for head in (l, s)), "adjusted j=6 denominators")
    require(word(lo+adjusted, hi+adjusted, 2*start, 2*count) == proxy_word, "adjusted j=6 digits survive")
    for mult in (1, 9):
        require(word(mult*(lo+adjusted), mult*(hi+adjusted), 2*start, 2*count)
                == word(mult*(lo+delta), mult*(hi+delta), 2*start, 2*count), "adjusted j=6 digits survive")
        require(protected(lo+adjusted, hi+adjusted, core_lo, core_hi, start, count, mult) == 0,
                "adjusted j=6 clocks survive")
    print(f"j=6: {len(changed)}/{len(anchors)} large anchors changed; N242 mod 9 = 1; dyadic adjustment restores mod 9")

    d, n = data[18]
    s = n*Fraction(1, d)
    require(s == Fraction(3811914076838871501, 5499429534950270920), "ab002c1f literal head")
    require(s.denominator == (s+CARD).denominator == 8*CARD_GRID, "ab002c1f denominators")
    error_upper = hi-s
    error_lower = lo-s
    budget = 4*CARD_GRID
    require(budget*error_upper*2**30 <= 1 < budget*error_lower*2**31, "ab002c1f clearing and precision")
    require((2*CARD_GRID - 1).bit_length() == 61, "ab002c1f word width")
    genuine = {word(lo, hi, shift, 61) for shift in range(3, 31)}
    proxy = {word(lo+CARD, hi+CARD, shift, 61) for shift in range(3, 31)}
    require(len(genuine) == len(proxy) == 28 and not genuine & proxy, "ab002c1f disjoint word sets")
    first = word(lo+CARD, hi+CARD, 2, 90)
    require(set(digits(first, 45)) == {1, 2}, "ab002c1f single-coordinate avoidance")
    companion = word(9*(lo+CARD), 9*(hi+CARD), 2, 90)
    require(set(digits(companion, 45)) == {0, 1, 2, 3}, "ab002c1f companion uses all four base-4 digits")
    require(residue(n+CARD*d, 9) == 6, "ab002c1f violates absolute Legendre numerator modulo nine")
    require(residue(n+(CARD+3)*d, 9) == 0, "ab002c1f integer restores modulo-nine anchor")
    require(word(lo+CARD+3, hi+CARD+3, 2, 90) == first, "ab002c1f adjustment preserves the window")
    print(f"ab002c1f: 28/28 disjoint; 9x proxy digits {sorted(set(digits(companion, 45)))}; N18 mod 9 = 6")


def main():
    audit_selftest()
    data, logs = head_data()
    for order in (0, 2, 3, 4, 6, 8, 9, 10, 18, 26, 27, 28, 54, 80, 81, 82, 162, 242, 243, 244, 486):
        require(laurent_head(order) == data[order], "independent Laurent numerator reconstruction")
    for q in (3, 9, 27, 81, 243):
        direct = sum(
            (Fraction(2**(j+1) + (1+4*(-1)**(j-1))*3**j, j*27**j) for j in range(1, q+1)),
            Fraction(0),
        )
        require(logs[q] == direct, "independent logarithmic head")
    require(joint_union(1) == (4, 36*2), "single-digit carry calibration")
    require(joint_union(126) == (576, 640), "joint avoiding word union and incidences")
    print("D=126: joint avoiding union=576, alphabet-pair incidences=640")
    require(signed_window(Fraction(-1, 4), Fraction(0), 0, 1, (2,)) == 3, "strict endpoint wrap")
    lo, hi = log_enclosure(6*LEVELS[-1] + 256)
    require(Fraction(6931, 10000) < lo < hi < Fraction(6932, 10000), "independent log enclosure")
    for q in LEVELS:
        check_level(q, data, logs, lo, hi)
    print("Absolute numerator checks: m=1..8; independent Laurent checks through order 486")
    check_witnesses(data, logs, lo, hi)
    print("All exact checks passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
