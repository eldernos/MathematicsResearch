"""Replay the literal Phase 57 C2 comparisons and both controls."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


NODES = (
    ("machin", ((1, 1, 9), (2, 2, 27), (4, 1, 10))),
    ("signed", ((7, 1, 10), (-2, 1, 25), (3, 1, 81))),
    ("split", ((1, 1, 3), (1, 1, 4))),
)


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("nonrational literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise ValueError("nonrational name")
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            raise ValueError("nonrational attribute")
        if isinstance(node, ast.alias) and node.name in ("float", "complex"):
            raise ValueError("nonrational import")


def audit_self():
    audit(Path(__file__).read_bytes())
    for bad in ("1.0", "1j", "1 / 2", "assert 1", "float(1)", "complex(1)", "a.float(1)"):
        try:
            audit(bad)
        except ValueError:
            continue
        raise ValueError("AST filter accepted " + bad)


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def joint_cell(low, high, radix):
    check(low < high, "nonempty open tube")
    cell = floor(radix * low)
    return cell if cell == ceil(radix * high) - 1 else None


def intersect(first, second):
    result = max(first[0], second[0]), min(first[1], second[1])
    check(result[0] < result[1], "signed tubes intersect")
    return result


def quarter_gap(value):
    return F(floor(4 * value) + 1, 4) - value


def crossed_quarter(head, enclosure, actual):
    raw = floor(4*head)
    left = F(raw, 4) - head
    right = quarter_gap(head)
    lo, hi = enclosure[0]-head, enclosure[1]-head
    if actual < raw:
        check(hi <= left, "negative correction crosses the lower boundary")
    elif actual > raw:
        check(lo >= right, "positive correction crosses the upper boundary")
    else:
        check(left <= lo < hi <= right, "correction lies inside both boundaries")
    return actual != raw


def primes_through(limit):
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def rough(value):
    for prime in (2, 3, 5, 7):
        while value % prime == 0:
            value //= prime
    return value


def taylor_data(limit):
    total, core, lattice = [F(0)], [F(0)], [1]
    power = 3
    for k in range(1, limit + 1):
        is_core = k == power
        total.append(2 * total[-1] + F(1, k))
        core.append(2 * core[-1] + (F(1, k) if is_core else 0))
        lattice.append(lcm(lattice[-1], k))
        if is_core:
            power *= 3
    return total, core, lattice


def companion_data(limit):
    atanh, odd = [F(0)], [1]
    for r in range(1, limit + 1):
        atanh.append(atanh[-1] + F(2, 3*(2*r - 1)*9**(r - 1)))
        odd.append(lcm(odd[-1], 2*r - 1))
    series = {}
    for name, nodes in NODES:
        identity = prod(F(b, b-a)**weight for weight, a, b in nodes)
        check(identity == 2, "identity product " + name)
        sums = [F(0)]
        for r in range(1, limit + 1):
            sums.append(sums[-1] + sum(F(weight*a**r, r*b**r)
                                      for weight, a, b in nodes))
        series[name] = sums
    return atanh, odd, series


def atanh_bracket(i, r, data):
    head = data[0][r] * (1 << i)
    first = F(2 << i, 3*(2*r + 1)*9**r)
    return head, first, first*F(9, 8), 3*9**(r-1)*data[1][r]


def other_bracket(i, r, sums, lattice, nodes):
    head = sums[r] * (1 << i)
    lower, upper = F(0), F(0)
    for weight, a, b in nodes:
        first = F((weight << i)*a**(r+1), (r+1)*b**(r+1))
        majorant = first*F(b, b-a)
        lower += min(first, majorant)
        upper += max(first, majorant)
    unscaled = lattice[r] * lcm(*(b for _, _, b in nodes))**r
    return head, lower, upper, unscaled // gcd(unscaled, 1 << i)


def paired_rows(i, data, lattice):
    yield atanh_bracket(i, (i+2)//3, data)
    for name, nodes in NODES:
        cut = (2*i+2)//3 if name == "split" else (i+2)//3
        yield other_bracket(i, cut, data[2][name], lattice, nodes)


def retained_tail_interval(i, t, total):
    lower = F(total[i+t], 1 << t) - total[i]
    return lower, lower + F(1, (i+t+1) << t)


def core_interval(i, core):
    power = 3
    while 3*power <= i:
        power *= 3
    check(power <= i < 3*power and core[i].denominator == power, "ternary lattice")
    return F(1, (3*power) << (3*power-i)), F(2, (3*power) << (3*power-i))


def restore_numerator(head, tail, y, e):
    m = e // rough(e)
    q = e // m
    a = e*y
    check(a.denominator == 1, "Taylor numerator is integral")
    v = a.numerator % m
    low = q*(head + tail[0] - tail[3]) - F(v, m)
    high = q*(head + tail[1] - tail[2]) - F(v, m)
    j = (a.numerator-v)//m
    check(low < j < high, "complementary lift in projected interval")
    lo, hi = floor(low)+1, ceil(high)-1
    if lo != hi:
        return False
    recovered = v+m*(lo % q)
    check(recovered == a.numerator % e and recovered == floor(e*(y % 1)),
          "exclusive complementary lift")
    return True


def literal_packets(total, core, lattice, data):
    last = 3*243 - 1
    deep = 960
    precision = F(1, (deep+1) << deep)
    logarithm = F(total[deep], 1 << deep)
    core_lo = sum(F(1, k << k) for k in (3, 9, 27, 81, 243, 729))
    core_width = F(2, 2187 << 2187)
    prime_list = primes_through(last)
    pole_rows = [0]*4
    deeper_rows = [0]*4
    actual_floor_crossings = [0]*5
    min_upper_gap = F(1)
    for q in (3, 9, 27, 81, 243):
        covered = [0]*6
        hits = [0]*6
        cheap_restoration = 0
        for i in range(q+1, 3*q, 2):
            scale = 1 << i
            true_total = scale*logarithm, scale*(logarithm+precision)
            true_core = scale*core_lo, scale*(core_lo+core_width)
            h, g, e = total[i], core[i], lattice[i]
            y = h-g
            tlo, thi = retained_tail_interval(i, 0, total)
            clo, chi = core_interval(i, core)
            check(h+tlo < true_total[0] < true_total[1] < h+thi, "Taylor tail")
            check(g+clo <= true_core[0] < true_core[1] <= g+chi, "core tail")
            target = floor(3*core[i+2])
            check(target == joint_cell(12*true_core[0], 12*true_core[1], 1),
                  "literal fourth label")
            true_remainder = true_total[0]-true_core[1], true_total[1]-true_core[0]
            actual = joint_cell(*true_remainder, 4)
            check(actual is not None, "independent corrected cell")
            min_upper_gap = min(min_upper_gap,
                                F(actual+1, 4) - (true_total[1]-true_core[0]))
            reference = h+tlo, h+thi
            common = reference
            for slot, (a, lo, hi, f) in enumerate(paired_rows(i, data, lattice)):
                check(f % a.denominator == 0 and 0 < lo < hi, "companion lattice and tail")
                check(a+lo < true_total[0] < true_total[1] < a+hi,
                      f"companion signed tail at shift {i}, slot {slot}")
                common = intersect(common, (a+lo, a+hi))
                big = lcm(e, f)
                difference = h-a
                num = big*difference
                check(num.denominator == 1 and lo-thi < difference < hi-tlo,
                      "unwrapped comparison and CRT lattice")
                check(F(num.numerator, big)+a-g == y, "complementary rational formula")
                modulus = gcd(e, f)
                block = min(num.numerator % modulus, -num.numerator % modulus)
                check(min(difference % 1, -difference % 1) >= F(block, big),
                      "projected CRT minimum")
                fresh = next((p for p in prime_list if 2*p > i and p <= i
                              and f % p and p > 7), None)
                if fresh is not None:
                    check(residue(fresh*difference, fresh) == pow(2, i-fresh, fresh)
                          and difference.denominator % fresh == 0, "Taylor-only pole")
                    check(min(difference % 1, -difference % 1) >= F(1, big),
                          "Taylor-only pole separates the raw heads")
                    pole_rows[slot] += 1
                companion_only = a.denominator // gcd(a.denominator, e)
                if companion_only > 1:
                    check(difference.denominator % companion_only == 0 and difference % 1 != 0,
                          "companion-only prime powers survive")
                    deeper_rows[slot] += 1
                actual_floor_crossings[slot+1] += crossed_quarter(a-g, true_remainder, actual)
                independent = joint_cell(a+lo-g-chi, a+hi-g-clo, 4)
                if independent is not None:
                    check(independent == actual, "standalone companion floor")
                    covered[slot+1] += 1
                    hits[slot+1] += independent % 4 == target % 4
            actual_floor_crossings[0] += crossed_quarter(y, true_remainder, actual)
            for slot, (lower, upper) in ((0, reference), (5, common)):
                certified = joint_cell(lower-g-chi, upper-g-clo, 4)
                if certified is not None:
                    check(certified == actual, "restored signed floor")
                    covered[slot] += 1
                    hits[slot] += certified % 4 == target % 4
            t = rough(e).bit_length()+2
            r = (i+t+2)//3+1
            a, lo, hi, _ = atanh_bracket(i, r, data)
            lt, ut = retained_tail_interval(i, t, total)
            check(restore_numerator(a-g, (lo, hi, lt, ut), y, e),
                  "high precision reconstruction at every literal start")
            a, lo, hi, _ = atanh_bracket(i, (i+2)//3, data)
            cheap_restoration += restore_numerator(
                a-g, (lo, hi, tlo, thi), y, e)
        print("literal", q, "covered", tuple(covered), "hits", tuple(hits),
              "short-cut exact lifts", cheap_restoration)
    print("Taylor-only pole rows", tuple(pole_rows), "companion-only rows", tuple(deeper_rows),
          "raw-to-corrected floors",
          tuple(actual_floor_crossings), "minimum upper gap on 2^-32 grid",
          floor((1 << 32)*min_upper_gap))


def anchor_values(i, p, total, core, delta):
    f = ((1 << (p-1))-1)//p
    sigma = F(core[p-1], 1 << (p-1))
    actual_first = F(total[p-1]-core[p-1], 1 << (p-1))+delta
    check(residue(actual_first-f+sigma, p) == 0, "first absolute anchor")
    actual_second = p*(F(total[p+1]-core[p+1], 1 << (p+1))+delta)
    expect_second = F(1, 2)+p*(F(f, 2)+F(1, 4)-sigma)
    check(residue(actual_second-expect_second, p*p) == 0, "second absolute anchor")
    check(p > i, "fresh anchors disjoint from origin lattice")


def avoiding_shift(i, end, q, block, total, core, log_interval):
    fresh = [p for p in primes_through(end+1) if p >= i-1]
    k = 9*prod(fresh)
    xlo, xhi = log_interval
    target = -floor(block*(1 << i)*xlo+F(1, 2))
    check(target == -floor(block*(1 << i)*xhi+F(1, 2)), "nearest grid decision")
    j = k*(target*pow(k, -1, block) % block)
    delta = F(j, block << i)
    check(delta != 0 and residue(delta, 9) == 0, "nonzero shifted origin and mod-nine")
    for p in fresh:
        anchor_values(i, p, total, core, delta)
    center = j-target
    radius = max(abs(block*(1 << i)*x+j-center) for x in (xlo, xhi))
    check(radius < F(1, 2) and F(1 << (end-i), 2*block) < F(1, 20*q),
          "clearance for all propagated starts")
    return delta, len(fresh)


def avoiding_rows(i, end, core, total, delta, log_interval):
    core_lo = sum(F(1, k << k) for k in (3, 9, 27, 81, 243, 729))
    core_hi = core_lo + F(2, 2187 << 2187)
    raw = corrected = 0
    for t in range(i, end+1, 2):
        scale = 1 << t
        b = floor(3*core[t+2]) % 4
        raw += floor(4*(total[t]-core[t]+scale*delta)) % 4 == b
        digit = joint_cell(scale*(log_interval[0]+delta-core_hi),
                           scale*(log_interval[1]+delta-core_lo), 4)
        prediction = joint_cell(-scale*core_hi, -scale*core_lo, 4)
        check(digit is not None and prediction is not None and digit % 4 == prediction % 4,
              "signed alternative equals zero fixed-point label")
        corrected += digit % 4 == b
    return raw, corrected


def ba_control(total, core, lattice, data):
    q, i, end, deep = 243, 244, 366, 760
    xlo = F(total[deep], 1 << deep)
    enclosure = xlo, xlo+F(1, (deep+1) << deep)
    old = rough(lattice[i])
    delta, anchors = avoiding_shift(i, end, q, old, total, core, enclosure)
    counts = avoiding_rows(i, end, core, total, delta, enclosure)
    check((anchors, counts) == (20, (0, 0)), "published BA-260 replay")
    f = [row[3] for row in paired_rows(i, data, lattice)]
    missing = tuple((delta*(1 << i)*mod).denominator for mod in f)
    accepted = tuple(den == 1 for den in missing)
    check(not any(accepted), "published BA-260 origin vetoed at the initial row")
    print("BA-260 published rows", 62, "anchors", anchors, "raw/corrected",
          counts, "survives companion lattices", accepted)
    print("BA-260 first missing prime", tuple(next(p for p in primes_through(i)
                                                  if den % p == 0) for den in missing))
    for tag, stop, divisors, slots in (
        ("atanh", end, f[:1], 1),
        ("all", i+2*(i//8), f, 4),
    ):
        block = gcd(old, *divisors)
        delta, anchors = avoiding_shift(i, stop, q, block, total, core, enclosure)
        for t in range(i, stop+1, 2):
            shift = (1 << t)*delta
            e = lattice[t]
            check(e % block == 0 and (shift*block).denominator == 1, "Taylor projection")
            for a, lo, hi, mod in list(paired_rows(t, data, lattice))[:slots]:
                check(mod % block == 0, "companion projection divides")
                require_shift = (a+shift)*mod - a*mod
                check(require_shift.denominator == 1
                      and require_shift.numerator % (mod//block) == 0,
                      "companion projection retained")
                check((total[t]+shift)-(a+shift) == total[t]-a,
                      "exact interformula difference retained")
                shifted = (a+shift+lo, a+shift+hi)
                check(shifted[0] < (1 << t)*(enclosure[0]+delta)
                      < (1 << t)*(enclosure[1]+delta) < shifted[1],
                      "same signed companion tail after translation")
        raw, corrected = avoiding_rows(i, stop, core, total, delta, enclosure)
        check(corrected == 0, "paired-grid avoider")
        print("BA-260 paired-grid", tag, "rows", (stop-i)//2+1, "anchors", anchors,
              "origin denominator bits", delta.denominator.bit_length(),
              "grid bits", block.bit_length(), "raw/corrected", (raw, corrected))


def lambert_control():
    nonintegral = [0, 0]
    crosses = [0, 0]
    for dmax in (2, 4, 8, 16, 32, 64, 128, 256):
        j = (1 << (dmax//2))+1
        if dmax == 64:
            check(j % 641 == 0 and j > 641, "composite Lambert modulus")
        for n in range(dmax, 2*dmax):
            for slot, origin in enumerate((0, 5)):
                first, third, combined = F(0), F(0), F(0)
                for d in range(n, 0, -1):
                    weight = F(d << ((n+origin) % d), (1 << d)-1)
                    first += weight
                    third += d*d*weight
                    combined += (d*d-dmax*dmax)*weight
                check(combined == third-dmax*dmax*first, "same-shift Lambert difference")
                check(residue(j*first, j) == residue(-F(dmax << ((n+origin) % dmax), 2), j),
                      "composite Lambert residue")
                check(gcd(combined.denominator, j) == 1
                      and (combined-first).denominator % j == 0, "right and wrong cancellation")
                nonintegral[slot] += combined.denominator != 1
                tail = sum(F((d*(d*d-dmax*dmax)) << origin,
                             (1 << (d-n))*((1 << d)-1)) for d in range(n+1, n+17))
                cap = F((88*(n+17)**3) << origin, 27 << (n+32))
                known = joint_cell(combined+tail, combined+tail+cap, 2)
                check(known is not None, "Lambert signed floor")
                crosses[slot] += known != floor(2*combined)
    check(nonintegral == [508, 508] and crosses == [10, 16], "positive control agreement")
    print("Lambert rows", 510, "origins", (0, 5), "nonintegral", tuple(nonintegral),
          "signed crossings", tuple(crosses))


def main():
    audit_self()
    total, core, lattice = taylor_data(1850)
    data = companion_data(900)
    literal_packets(total, core, lattice, data)
    ba_control(total, core, lattice, data)
    lambert_control()


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
