"""Absolute Taylor anchors, common hexadecimal head factors, and signed carries."""

import ast
import sys
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


CARD = F(440082329556020601, 687428691868783865)+3
J6 = F(
    21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003,
    24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625,
)-F(35, 32)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex", "from_float", "__truediv__", "truediv"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert, ast.Pow)):
            raise ValueError("inexact operation or removable assertion")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("inexact literal")
        if getattr(node, "id", None) in forbidden or getattr(node, "attr", None) in forbidden:
            raise ValueError("inexact constructor")
        if isinstance(node, ast.alias) and (node.name in forbidden or node.asname in forbidden):
            raise ValueError("inexact import")


def audit_self():
    audit(Path(__file__).read_text(encoding="utf-8"))
    for bad in ("0.5", "1j", "float(1)", "complex(1)", "F.from_float(1)",
                "x / y", "x ** -1", "assert x", "from builtins import complex as c"):
        try:
            audit(bad)
        except ValueError:
            continue
        raise ValueError("missing audit rejection")


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def norm(x):
    x %= 1
    return min(x, 1-x)


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def primes(stop):
    return [p for p in range(2, stop+1) if all(p % k for k in range(2, isqrt(p)+1))]


def rough_part(value):
    for prime in (2, 3, 5, 7):
        while value % prime == 0:
            value //= prime
    return value


def log_heads(stop):
    total, core = [F(0)], [F(0)]
    next_spike = 3
    for i in range(1, stop+1):
        total.append(2*total[-1]+F(1, i))
        core.append(2*core[-1])
        if i == next_spike:
            core[-1] += F(1, i)
            next_spike *= 3
    return total, core


def log_anchors(total, core):
    count = 0
    for p in primes(511):
        if p <= 3:
            continue
        i = p-1
        sigma = F(core[i], 1 << i)
        u = F(total[i]-core[i], 1 << i)
        next_u = F(total[i+2]-core[i+2], 1 << (i+2))
        quotient = ((1 << i)-1) // p
        expected = F(1, 2) + p*(F(quotient, 2)+F(1, 4)-sigma)
        check(residue(u, p) == residue(quotient-sigma, p), "binomial boundary")
        check(residue(p*next_u-expected, p*p) == 0, "absolute next unit digit")
        for shift, passes in ((F(1, p), False), (F(1, 6), False), (F(p, 6), True)):
            check((residue(p*(next_u+shift)-expected, p*p) == 0) == passes,
                  "translate acceptance including the p-pole")
        q = 3
        while 3*q < p:
            q *= 3
        check(q+1 <= i < i+2 <= 3*q-1, "two starts in one complete level")
        count += 1
    print("absolute log anchors, primes 5..511:", count)
    for shift, historical in ((J6, 127), (CARD, 17)):
        check(shift.denominator % historical == 0, "published pole support")
        p = next(p for p in primes(100) if p > 3 and (shift.numerator*shift.denominator) % p)
        u = F(total[p+1]-core[p+1], 1 << (p+1))
        check(residue(p*(u+shift), p) == residue(p*u, p) and
              residue(p*(u+shift), p*p) != residue(p*u, p*p), "veto outside pole support")
        print("historical pole, new unit-prime veto:", (historical, p))


def log_windows(total, core):
    changes = []
    counts = [0, 0, 0]
    min_margin = F(1)
    widths, bits = [], []
    lattice = 1
    for i in range(2, 729, 2):
        lattice = lcm(lattice, i-1, i)
        y = total[i]-core[i]
        v = floor(lattice*y) % lattice
        check((lattice*y).denominator == 1, "literal Taylor lattice")
        q = rough_part(lattice)
        m = lattice // q
        known, lift = v % m, v // m
        check(gcd(m, q) == 1 and v == known+m*lift, "whole numerator")
        if q > 1:
            check((v-known)*pow(m, -1, q) % q == lift, "restored mixed radix digit")
        raw = 4*v // lattice
        target = floor(3*core[i+2]) % 4
        cut = i+24
        lo = F(total[cut]-core[cut], 1 << 24)
        width = F(1, (cut+1) << 24)
        hi = lo+width
        left = floor(4*lo)
        check(left == ceil(4*hi)-1, "one exact corrected digit")
        if i <= 512 and raw != left % 4:
            changes.append((i, raw, left % 4))
        if i == 16:
            print("log i=16 E,M,Q,V,known,lift:", (lattice, m, q, v, known, lift))
            print("log i=16 raw-to-upper-boundary, refined width, refined margin:",
                  F(raw+1, 4)-F(v, lattice), width, min(lo-F(left, 4), F(left+1, 4)-hi))
        if i < 244:
            continue
        inner = (target*q <= 4*lift and
                 (4*(lift+1))*(i+1)+4*q <= (target+1)*q*(i+1))
        counts[0] += raw == target
        counts[1] += left % 4 == target
        counts[2] += inner
        if inner:
            check(raw == left % 4 == target, "interior certifies literal and corrected hits")
        if left % 4 == target:
            min_margin = min(min_margin, lo-F(left, 4), F(left+1, 4)-hi)
        widths.append(width)
        bits.append(q.bit_length())
    check(changes == [(14, 0, 1), (20, 0, 1), (28, 1, 2), (40, 1, 2),
                      (420, 1, 2), (422, 3, 0), (424, 3, 0)], "256 Hail carry decisions")
    check(len(widths) == 243, "complete B_243")
    check(counts == [56, 56, 55], "complete-window literal hit totals")
    print("log B_243 raw, corrected, interior:", tuple(counts), "Q bits:", (min(bits), max(bits)))
    print("log B_243 max width, lower hit margin units 2^-40:",
          max(widths), floor((1 << 40)*min_margin))


def all_earlier_anchors():
    for i in (16, 30, 128):
        lattice = lcm(*range(1, i+1))
        dyadic = lattice & -lattice
        packet = 9*prod(p for p in primes(i) if p > 3)
        images = set()
        for k in range(dyadic):
            eta = F(k*packet, dyadic)
            delta = F(eta, 1 << i)
            check((eta*lattice).denominator == 1 and residue(delta, 9) == 0,
                  "bounded lattice and mod-nine anchor")
            check(all(residue(delta, p) == 0 for p in primes(i) if p > 3),
                  "all completed prime anchors")
            images.add(eta % 1)
        check(images == {F(k, dyadic) for k in range(dyadic)}, "exact dyadic projection")
        if i == 16:
            print("log i=16 all earlier anchors: real spacing, physical lifts:", F(packet, dyadic), dyadic)


def translated_log_packet(total, core):
    q, n, length = 243, 122, 61
    i = 2*n
    common = rough_part(lcm(*range(1, i+1)))
    fresh = [p for p in primes(i+2*length+1) if p >= i-1]
    product = 9*prod(fresh)
    check(gcd(product, common) == 1, "fresh anchors are disjoint from the old cofactor")
    scale = 1 << i
    cut = len(core)-1
    log_lo = F(total[cut], 1 << cut)
    core_lo = F(core[cut], 1 << cut)
    width = F(1, (cut+1) << cut)
    wanted = -floor(common*scale*log_lo+F(1, 2))
    numerator = product*(wanted*pow(product, -1, common) % common)
    delta = F(numerator, common*scale)
    check(all(residue(delta, p) == 0 for p in fresh), "all absolute packet anchors pass")
    check(residue(delta, 9) == 0, "preserve absolute Legendre mod-nine normalization")
    near = scale*(log_lo+delta)
    integer = floor(near+F(1, 2))
    radius = max(abs(near-integer), abs(near+width*scale-integer))
    check(radius < F(1, 2*common), "shared log shift reaches nearest grid cell")
    raw, true = 0, 0
    for pos in range(n, n+length+1):
        t = 2*pos
        y = total[t]-core[t]
        unit = 1 << t
        target = floor(3*core[t+2]) % 4
        raw += floor(4*(y+unit*delta)) % 4 == target
        lo = unit*(log_lo+delta-core_lo-width)
        hi = unit*(log_lo+delta-core_lo+width)
        digit = floor(4*lo)
        check(digit == ceil(4*hi)-1, "translated signed remainder floor")
        pred = floor(-4*unit*(core_lo+width))
        check(pred == ceil(-4*unit*core_lo)-1 and digit % 4 == pred % 4,
              "zero-fixed-point prediction everywhere")
        check(radius*(1 << (t-i)) < F(1, 20*q),
              "quarter boundary clearance")
        true += digit % 4 == target
    check((len(fresh), raw, true) == (20, 0, 0), "translated packet exact counts")
    print("log translated B_243 starts 122..183: anchors, raw, corrected:",
          (len(fresh), raw, true))


def card_guard():
    terms = 70
    lo = CARD + sum((F(2, 3*(2*k+1)*pow(9, k)) for k in range(terms)), F(0))
    hi = lo+F(3, 4*(2*terms+1)*pow(9, terms))
    histograms = []
    for multiplier in (1, 9):
        factor = multiplier << 92
        word = floor(factor*lo)
        check(word == ceil(factor*hi)-1, "translated 45 digits after first place")
        digits = [(word >> (2*j)) & 3 for j in range(45)]
        histograms.append(tuple(digits.count(d) for d in range(4)))
    check(histograms == [(0, 37, 8, 0), (29, 5, 6, 5)], "review N1 both exact tuples")
    print("card N1 histograms:", tuple(histograms))


def bbp(k):
    return F(4, 8*k+1)-F(2, 8*k+4)-F(1, 8*k+5)-F(1, 8*k+6)


def euler(k):
    return F(2, 4*k+1)+F(1, 2*k+1)+F(1, 4*k+3)


def bellard(k):
    terms = (-F(32, 4*k+1), -F(1, 4*k+3), F(256, 10*k+1), -F(64, 10*k+3),
             -F(4, 10*k+5), -F(4, 10*k+7), F(1, 10*k+9))
    return F(sum(terms), 64)


def heads(fun, base, stop, alternating):
    values, moduli = [], []
    head, modulus = F(0), 1
    for k in range(stop+1):
        term = fun(k)
        head = base*head + (-term if alternating and k % 2 else term)
        modulus = lcm(modulus, term.denominator)
        values.append(head)
        moduli.append(modulus)
    return values, moduli


def minimax():
    cases = 0
    for slopes in ((2,), (2, 4), (4, 6), (2, 3, 5), (6, 9, 12)):
        c = max(slopes)
        for q in (c*c+1, c*c+2, 2*c*c):
            grid = lcm(q, gcd(*slopes))
            for u in (F(1, 2*grid), F(7, 13), F(-8, 17), F(0), F(39, 11)):
                exact = min(max(norm(k*(u+F(j, q))) for k in slopes) for j in range(q))
                check(exact == c*F(norm(grid*u), grid), "simultaneous sharp minimum")
                cases += 1
    print("sharp minimax exhaustive label comparisons:", cases)


def transfer_labels():
    for b in (4, 16):
        modulus = b*(b-1)
        for step in range(2*modulus):
            s = F(step, 2*modulus)
            labels = {floor(b*((F(j, b-1)-s) % 1)) for j in range(b-1)}
            missing = (ceil(modulus*s)-1) % b
            check(labels == set(range(b))-{missing}, "open cells and partition endpoints")


def pi_tests(core):
    end = 384
    h, eh = heads(bbp, 16, end, False)
    j, ej = heads(euler, 4, 2*end, True)
    beta, eb = heads(bellard, 1024, (4*end)//10, True)
    # Two independent strictly signed series enclose pi before scaling.
    unit = 1 << (4*end)
    pi_lo, pi_hi = F(j[-1]-F(euler(2*end+1), 4), unit), F(j[-1], unit)
    native_lo = F(h[-1], unit)
    native_hi = native_lo+F(4, 15*(8*end+9)*unit)
    check(max(pi_lo, native_lo) < min(pi_hi, native_hi), "BBP and Euler brackets")
    core_lo = F(core[-1], 1 << (len(core)-1))
    core_hi = core_lo+F(1, len(core) << (len(core)-1))
    raw_hits, true_hits, stable_hits = 0, 0, 0
    lattice = 1
    for n in range(257):
        i = 4*n
        scale = 1 << i
        k, r = divmod(i, 10)
        bell = beta[k]*(1 << r)
        radius = F(362 << r, 64*1023*(4*k+5))
        check(bell-radius < scale*pi_lo < scale*pi_hi < bell+radius, "Bellard alignment")
        lattice = lcm(lattice, max(n, 1))
        q = rough_part(lattice)
        check(all(e % q == 0 for e in (eh[n], ej[2*n], eb[k])), "three common rough factors")
        if n == 256:
            break
        label = floor(15*core[i+4]) % 16
        s = (15*scale) << 4
        check(floor(s*core_lo) == ceil(s*core_hi)-1 and floor(s*core_lo) % 16 == label,
              "exact omitted hexadecimal label")
        head = h[n]-core[i]
        left = floor(16*head)
        true = floor(16*scale*(pi_lo-core_hi))
        check(true == ceil(16*scale*(pi_hi-core_lo))-1, "corrected hexadecimal digit")
        lo = head-F(1, i+1)
        hi = head+F(4, 15*(8*n+9))
        stable = floor(16*lo) == ceil(16*hi)-1
        if stable:
            check(left == true, "short signed head interval")
        raw_hits += left % 16 == label
        true_hits += true % 16 == label
        stable_hits += stable and left % 16 == label
    print("pi n=0..255 raw, corrected, short-tube hits:", (raw_hits, true_hits, stable_hits))
    check((raw_hits, true_hits, stable_hits) == (17, 17, 16), "native hexadecimal label counts")
    n, length = 192, 38
    q = rough_part(lcm(*range(1, n+1)))
    shift = -floor((q << (4*n))*pi_lo+F(1, 2))
    low, high = ((1 << (4*n))*x+F(shift, q) for x in (pi_lo, pi_hi))
    check(-F(1, 2*q) < low < high < F(1, 2*q), "one translate for entire packet")
    check((1 << (4*length))*pow(2, 24) < 2*q, "common radius below 2^-24")
    pair_count = 0
    for offset in range(length+1):
        pos = n+offset
        k, r = divmod(4*pos, 10)
        change = F(shift << (4*offset), q)
        values = (h[pos], j[2*pos], beta[k]*(1 << r))
        moduli = (eh[pos], ej[2*pos], eb[k])
        moved = [v+change for v in values]
        for v, mv, e in zip(values, moved, moduli):
            check((e*mv).denominator == 1 and (e*(mv-v)) % (e//q) == 0, "retained quotient")
            check(mv-moved[0] == v-values[0], "interformula differences")
        for lag in range(1, length-offset+1):
            slope = ((1 << (4*lag))-1) << (4*offset)
            check(max(abs(slope*low), abs(slope*high)) < F(1, 1 << 24), "all signed lags")
            pair_count += 1
    print("pi common Q at 192:", q, "bits:", q.bit_length(), "pairs:", pair_count)


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    audit_self()
    total, core = log_heads(1184)
    log_anchors(total, core)
    log_windows(total, core)
    all_earlier_anchors()
    translated_log_packet(total, core)
    card_guard()
    minimax()
    transfer_labels()
    pi_tests(core)


if __name__ == "__main__":
    main()
