"""Exact certificates for the Phase 59 Euler index and BBP head estimates."""

import ast
from bisect import bisect_right
from fractions import Fraction
from math import isqrt, lcm, prod
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "inexact or removable operation")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            for field in ("id", "attr", "name", "asname"):
                check(getattr(node, field, None) not in forbidden, "inexact name")


def audit_tests():
    audit(Path(__file__).read_bytes())
    for source in ("0.1", "1j", "float(2)", "complex(2)", "x.float",
                   "from x import y as complex", "1 / 2", "x /= 2", "assert 0"):
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("missed forbidden AST")


def columns(limit):
    data = [(2, 1)]
    previous = (1, 0)
    while data[-1][1] <= limit:
        k = len(data)
        a = 2 * ((k + 1) // 3) if k % 3 == 2 else 1
        h, q = data[-1]
        data.append((a * h + previous[0], a * q + previous[1]))
        previous = (h, q)
    return data


def scale_tests():
    # At mu=2**j, the narrow radius corresponds to kappa=log(2)/4.
    pade = [1, 1]
    for m in range(1, 4096):
        pade.append((4 * m + 2) * pade[-1] + pade[-2])
    data = columns(pade[130])
    for m in range(1, 128):
        expected = ((pade[m + 1] - pade[m]) // 2,
                    (pade[m + 1] + pade[m]) // 2, pade[m + 1])
        check(tuple(q for _, q in data[3*m-1:3*m+2]) == expected, "ordinary triple")
    for j in range(6, 12):
        mu = 2**j
        for width, positive in ((1, True), (2, False), (8, False)):
            left = mu + width * mu // (4 * j)
            right = 2 * mu - width * (2 * mu) // (4 * (j + 1))
            check((pade[right] > pade[left]**2) == positive, "tube endpoint curvature")
    # Check the exact finite ratio separation in both exponent orders.
    tests = 0
    for prime in (3, 5):
        for H in range(1, 17):
            for d in range(1, H + 1):
                for f in range(1, H + 1):
                    if d % prime == 0 or f % prime == 0:
                        continue
                    for a in range(-5, 6):
                        ratio = Fraction(f * prime**max(0, a), d * prime**max(0, -a))
                        if 1 <= ratio <= 5:
                            check(ratio.denominator <= H, "bounded ratio denominator")
                            for r in (1, 2):
                                if ratio < 2**r:
                                    check(ratio < (2 - Fraction(1, 5 * H))**r,
                                          "forbidden interval below doubling")
                            tests += 1
    print("Euler scales: 127 ordinary triples, 18 tube extrema, ratio cases", tests)


def factorial_block(a, b):
    # Product and sum of reciprocal partial products with a shared denominator.
    if b == a + 1:
        return a, 1
    mid = (a + b) // 2
    left, left_sum = factorial_block(a, mid)
    right, right_sum = factorial_block(mid, b)
    return left * right, left_sum * right + right_sum


class EulerPrefix:
    width = 18000

    def __init__(self):
        n = 4096
        factorial, part = factorial_block(1, n + 1)
        scale = 3**self.width
        numerator = factorial + part
        self.prefix = scale * numerator // factorial
        check(scale * (n * numerator + 1) // (n * factorial) == self.prefix,
              "factorial tail did not isolate ternary prefix")

    def phase(self, u):
        # The signed error for 2*3**u*e, enclosed at 18 trits.
        width = 18
        check(0 <= u <= self.width - width, "phase outside prefix")
        den = 3**width
        low = 2 * (self.prefix // 3**(self.width - u - width))
        m = (2 * low + den) // (2 * den)
        check((2 * (low + 2) + den) // (2 * den) == m, "nearest integer ambiguity")
        left, right = low - m * den, low + 2 - m * den
        return m, min(abs(left), abs(right)) if left * right > 0 else 0, max(abs(left), abs(right)), den


def signed_row(pair, Q, B):
    (h, q), (j, v) = pair
    sign = h * v - j * q
    check(abs(sign) == 1 and 0 < B < q, "signed gate hypotheses")
    z = (Q * h + q // 2) % q - q // 2
    w, remainder = divmod(v * z - sign * Q, q)
    check(remainder == 0, "oriented row reconstruction")
    m, remainder = divmod(Q * h - z, q)
    check(remainder == 0 and w == Q * j - m * v, "numerator reconstruction")
    return z, w, m


def euler_edges():
    origin = EulerPrefix()
    grafts = ((6571, 13147), (6592, 13161), (6594, 13176),
              (6588, 13190), (6599, 13206), (6609, 13221))
    spike = lambda j: 2**j + 8 * j + 24
    # N=3**40. Check the known chain parameters with a log(3) enclosure.
    terms = 40
    x_lo = 80 * sum(Fraction(1, (2*j + 1) * 2**(2*j + 1)) for j in range(terms))
    x_hi = x_lo + Fraction(320, 3 * (2*terms + 1) * 2**(2*terms + 1))
    for x in (x_lo, x_hi):
        check(1931 < x*x <= 1932 and 4*3**28*x**3 <= 3**40 < 4*3**29*x**3,
              "actual chain parameters")
    check(spike(10) < 1932 < spike(11)-1, "entry into BA-259 tail")
    guards = []
    for j in range(11, 14):
        p, u = spike(j) + 26, spike(j+1) + 26
        for v, next_spike in ((p, spike(j+1)), (u, spike(j+2))):
            # Future spikes are separated by at least two places.
            check(9 * 3**v < 3**(2*(next_spike-v)), "BA-259 strict flag")
        guards.append((p, u))
    data = columns(isqrt(isqrt(3**(3 * (max(u for _, u in guards + list(grafts)) + 2)))))
    qs = [q for _, q in data]

    def pair_at(u):
        target = isqrt(isqrt(3**(3*u)))
        k = bisect_right(qs, target) - 1
        check(qs[k]**4 <= 3**(3*u) < qs[k+1]**4, "balanced Euler columns")
        return data[k:k+2]

    minimum = Fraction(1)
    for p, start in list(grafts) + guards:
        for u in range(start-2, start+3):
            Q, B = 2 * 3**u, 3**(u-p)
            pair = pair_at(u)
            _, low, _, den = origin.phase(u)
            minimum = min(minimum, Fraction(low, den))
            q_min = 4096 * max(B, isqrt(Q) + 1)
            check(2 * low * q_min**2 > den * (B * q_min + 2 * Q),
                  "all larger denominators vetoed")
            check(pair[0][1] >= q_min, "balance lies in vetoed range")
            z, _, _ = signed_row(pair, Q, B)
            check(2 * abs(z) > B, "independent first-coordinate veto")
    print("Euler guard vetoes: 6 BA-264 and 3 BA-259 edges, 45 offsets; min distance >=",
          minimum)

    p = 1932
    waits = []
    fits = 0
    for _ in range(96):
        t = p
        while True:
            _, lower, upper, den = origin.phase(t)
            if 4 * lower >= den:
                break
            check(4 * upper < den, "ambiguous literal first hit")
            t += 1
        u = t + 27
        B, Q = 3**(u-p), 2 * 3**u
        pair = pair_at(u)
        z, w, m = signed_row(pair, Q, B)
        m_e, _, _, _ = origin.phase(u)
        q, v = pair[0][1], pair[1][1]
        check(B*v + 2*Q < q*v, "candidate must be the nearest numerator")
        accepted = -B <= 2*z < B and -B <= 2*w < B
        real_row = [Q*h - m_e*d for h,d in pair]
        check(accepted == all(-B <= 2*y < B for y in real_row), "literal gate vs box")
        if accepted:
            check(m == m_e, "accepted literal numerator")
        fits += int(accepted)
        waits.append(t-p)
        p = u
    print("Actual Euler chain: 96 jumps, terminal shift", p, "max wait", max(waits),
          "signed boxes passing", fits)


def bbp(k):
    d = 8*k
    return Fraction(4, d+1) - Fraction(2, d+4) - Fraction(1, d+5) - Fraction(1, d+6)


def rounded_residue(head, coeff, common):
    # All three products used here are integers, including on the splice.
    num, slot = head * common, coeff * common
    check(num.denominator == slot.denominator == 1 and common % 2 == 1, "odd BBP lcm")
    centered = (num.numerator + common//2) % common - common//2
    residue = (slot.numerator - centered) * pow(common, -1, 16) % 16
    check(residue == ((head + Fraction(1, 2)) // 1) % 16, "centered CRT numerator")
    return residue


def sparse_bbp(lo, hi, positions, label):
    # The first omitted spike is at 512 or at 65536.
    sparse = 3 + sum(Fraction(1, 16**p) for p in positions)
    sparse_hi = sparse + Fraction(2, 16**512)
    primes = [p for p in range(2, 429) if all(p % d for d in range(2, isqrt(p)+1))]
    entry, stop = 24, 36
    shift = head = Fraction(0)
    native_lcm = other_lcm = 1
    changes = []
    counts = [0, 0]
    different = incidences = 0
    for n in range(108):
        c = bbp(n)
        head = 16*head + c
        propagated = 16*shift
        if n == entry:
            grid = prod(p for p in primes if stop < p <= 3*n)
            check(native_lcm % grid == 0, "old BBP coefficient grid")
            factor = grid * 16**n
            z = (factor*(sparse-hi) + Fraction(1, 2)) // 1
            check(z == (factor*(sparse_hi-lo) + Fraction(1, 2)) // 1, "one sparse origin")
            shift = Fraction(z, grid)
            check(shift != propagated, "actual changed slot")
            changes.append(shift-propagated)
            entry, stop = stop, 3*stop//2
        else:
            shift = propagated
        other = c + shift-propagated
        native_lcm = lcm(native_lcm, c.denominator)
        other_lcm = lcm(other_lcm, other.denominator)
        check(native_lcm == other_lcm, "literal lcm at every row")
        if n >= 24:
            for p in primes:
                if 3*n < p <= 4*n:
                    check(all(change.denominator % p for change in changes),
                          "each changed slot preserves its principal part")
                    incidences += 1
            original = rounded_residue(head, c, native_lcm)
            spliced = rounded_residue(head+shift, other, other_lcm)
            check(spliced == int(n in positions), "control digit at the same row")
            counts[0] += int(original != 0)
            counts[1] += int(spliced != 0)
            different += int(original != spliced)
    check(len(changes) == 4 and counts[1] < counts[0] and different > 0, "BA-269 comparison")
    print(label, "rows 24..107: native/sparse nonzero residues", *counts,
          "different residues", different, "prime incidences", incidences)


def atan_interval(q, terms, scale):
    # Outward fixed-point integer rounding of every term at 1/q.
    lo = hi = 0
    power = q
    for j in range(terms):
        den = power * (2*j+1)
        a, rem = divmod(scale, den)
        upper = a + int(rem != 0)
        if j % 2:
            lo, hi = lo - upper, hi - a
        else:
            lo, hi = lo + a, hi + upper
        power *= q*q
    check(terms % 2 == 0 and (2*terms+1)*power > scale, "alternating remainder")
    return lo, hi + 1


def pi_test():
    n_terms = 256
    scale = 16**(n_terms + 14)
    l5, r5 = atan_interval(5, 256, scale)
    l239, r239 = atan_interval(239, 80, scale)
    lo, hi = 16*l5 - 4*r239, 16*r5 - 4*l239
    for name, positions in (("BA-269", tuple(2**j for j in range(9))),
                            ("Double-exponential", (2, 4, 16, 256))):
        sparse_bbp(Fraction(lo, scale), Fraction(hi, scale), positions, name)
    head = bbp(0)
    common = head.denominator
    rounded = (head + Fraction(1, 2)) // 1
    weight = count = lower_sum = upper_sum = 0
    for n in range(n_terms):
        # Same Machin interval for every row. A 1-Lipschitz distance interval.
        r = lo % scale
        distance = min(r, scale-r)
        lower_sum += max(0, distance - (hi-lo))
        upper_sum += min(scale//2, distance + hi-lo)
        check(0 < lo*head.denominator - scale*head.numerator and
              15*(n+1)**2*(hi*head.denominator-scale*head.numerator) <
              scale*head.denominator, "BBP head and Machin tail consistency")
        c = bbp(n+1)
        head = 16*head + c
        common = lcm(common, c.denominator)
        next_rounded = (head + Fraction(1, 2)) // 1
        defect = next_rounded - 16*rounded
        r = rounded_residue(head, c, common)
        check(abs(defect) == min(r, 16-r), "rounded head residue")
        weight += abs(defect)
        count += int(r != 0)
        rounded = next_rounded
        lo, hi = 16*lo, 16*hi
    check(30*upper_sum < (2*weight+3)*scale and (2*weight-3)*scale < 34*lower_sum,
          "scalar mean vs residue weights")
    floor_mean = 10**6 * lower_sum // (n_terms*scale)
    check(10**6 * upper_sum // (n_terms*scale) == floor_mean, "scalar floor")
    print("Pi: 256 rounded BBP residues, nonzero", count, "weight", weight,
          "Machin mean floor in millionths", floor_mean)


def log_handoff():
    lo = sum(Fraction(2, (2*k+1)*3**(2*k+1)) for k in range(128))
    hi = lo + Fraction(9, 4*257*3**257)
    head = Fraction(0)
    previous = 0
    weight = count = 0
    lower = upper = Fraction(0)
    for j in range(1, 152):
        head = 4*head + Fraction(2, 2*j-1) + Fraction(1, 2*j)
        rounded = (3*head + Fraction(1, 2)) // 1
        if 123 <= j:
            r = rounded % 4
            check(abs(rounded-4*previous) == min(r, 4-r), "restored logarithm head")
            count += int(r != 0)
            weight += min(r, 4-r)
            a, b = (3*4**(j-1)*end for end in (lo, hi))
            dist = abs(a - ((a + Fraction(1, 2)) // 1))
            lower += max(0, dist-(b-a))
            upper += min(Fraction(1, 2), dist+(b-a))
        previous = rounded
    lower_error = Fraction(1, 2) + Fraction(9 * 29, 122)
    upper_error = Fraction(1, 2) + Fraction(12 * 29, 122)
    check(3*upper-lower_error <= weight <= 5*lower+upper_error, "logarithm window estimate")
    print("Restored log(2) on 122..150: 29 adjacent pairs, nonzero residues", count,
          "weight", weight)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit_tests()
    scale_tests()
    euler_edges()
    pi_test()
    log_handoff()
