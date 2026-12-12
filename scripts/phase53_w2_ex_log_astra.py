"""Exact replay for the Phase 53 common-index logarithm and Stoneham exchange."""

import ast
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit(source):
    allowed = {"ast", "sys", "collections", "fractions", "functools",
               "itertools", "math", "pathlib"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), "unsafe operation")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in {"float", "complex"}, "inexact literal")
        if isinstance(node, ast.Name):
            check(node.id not in {"float", "complex", "eval", "exec", "__import__"},
                  "inexact or dynamic constructor")
        if isinstance(node, ast.Import):
            check(all(name.name in allowed for name in node.names), "foreign import")
        if isinstance(node, ast.ImportFrom):
            check(node.module in allowed and node.level == 0, "foreign import")


def floor(x):
    return x.numerator // x.denominator


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def valuation(n, prime):
    check(n != 0, "valuation of zero")
    depth = 0
    while n % prime == 0:
        n //= prime
        depth += 1
    return depth


def rational_depth(x, prime):
    return valuation(x.numerator, prime) - valuation(x.denominator, prime)


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def log_enclosure(bits):
    # An outward-rounded dyadic Taylor sum. The discarded scaled tail is < 1.
    low = sum((1 << (bits - j)) // j for j in range(1, bits + 1))
    return low, low + bits + 1


def stoneham_enclosure(p, bits):
    low = count = 0
    power = p
    while power <= bits:
        low += (1 << (bits - power)) // power
        count += 1
        power *= p
    return low, low + count + 1


def scaled_bin(bounds, bits, twice_n, bins):
    low, high = bounds
    divisor = 1 << (bits - twice_n)
    first = bins * low // divisor
    last = bins * high // divisor
    check(first == last, "unresolved enclosure")
    return first % bins


def log_node(node, cutoff):
    term = node
    total = Fraction()
    for j in range(1, cutoff + 1):
        total += Fraction(term, j)
        term *= -node
    return total


@lru_cache(maxsize=None)
def three(q):
    return sum((Fraction((1 - 4 * pow(-1, j)) * pow(3, j) + (2 << j),
                         j * pow(27, j)) for j in range(1, q + 1)), Fraction())


TWELVE = (
    (5, -1, 24, -183), (5, 1, 24, 18), (6, 1, 24, -180), (7, -3, 24, -172),
    (8, -3, 24, -18), (8, -1, 24, 174), (8, 5, 24, -360), (10, 1, 12, 174),
    (14, 15, 12, 9), (15, -9, 11, -174), (15, 31, 12, 180), (16, 29, 11, 174),
)


@lru_cache(maxsize=None)
def engines(q):
    def atanh(cap):
        return sum((Fraction(2, j * pow(3, j)) for j in range(1, cap + 1, 2)),
                   Fraction())

    t = (3 * q + 119) // 120
    grouped = -2 * log_node(Fraction(-1, 4), 3 * q // 2) + log_node(Fraction(1, 8), q)
    twelve = sum(w * log_node(Fraction(j, 1 << e), ht * t) for e, j, ht, w in TWELVE)
    return three(q), atanh(q), atanh(2 * q - 1), grouped, twelve


def taylor_heads(cap):
    heads = [Fraction()]
    for j in range(1, cap + 1):
        heads.append(2 * heads[-1] + Fraction(1, j))
    return heads


def clock_origin(p, m):
    modulus = pow(p, m)
    return sum(pow(p, m - i) * pow(2, -pow(p, i), modulus)
               for i in range(1, m + 1)) % modulus


def common_window(q, p):
    return range((p + 1) // 2, min(p - 1, (3 * q - 5) // 2) + 1)


PAIRS = tuple(combinations(range(4), 2))
WORDS = {pair: {4 * a + b for a, b in product(pair, repeat=2)} for pair in PAIRS}
SUPPORT = {pair: words | {(w - 1) % 16 for w in words} for pair, words in WORDS.items()}


def collision(cells):
    columns = [cells[16 * v:16 * v + 16] for v in range(16)]
    return Fraction(sum((Fraction(sum(t * t for t in col), sum(col))
                         for col in columns if sum(col)), Fraction()), sum(cells))


def common_tail_scores(rows, lower, upper):
    """All collision scores for a single error in the open rational interval."""
    check(0 <= lower < upper, "tail envelope")
    cells = [0] * 256
    crossings = {}
    for u, raw, scale in rows:
        check(16 * scale * upper < 1, "one-word correction")
        v = floor(16 * raw) % 16
        cut = Fraction(16 * raw - floor(16 * raw), 16 * scale)
        if cut <= lower:
            v = (v - 1) % 16
        elif cut < upper:
            crossings.setdefault(cut, []).append((u, v))
        cells[16 * v + u] += 1
    scores = [collision(cells)]
    for cut in sorted(crossings):
        for u, v in crossings[cut]:
            cells[16 * v + u] -= 1
            cells[16 * ((v - 1) % 16) + u] += 1
        scores.append(collision(cells))
    return scores


def check_tail_sweep():
    scales = (1, 4, 16, 4, 1, 4)
    cuts = tuple(Fraction(t, 4096) for t in (0, 1, 3, 3, 5, 6))
    bins = (0, 0, 0, 1, 1, 1)
    cores = (0, 1, 0, 1, 0, 0)
    rows = [(u, Fraction(v, 16) + cut * scale, scale)
            for u, cut, scale, v in zip(cores, cuts, scales, bins)]
    lo, hi = cuts[1], cuts[-2]
    scores = common_tail_scores(rows, lo, hi)
    expected = []
    for numerator in (2, 3, 4):
        cells = [0] * 256
        for u, raw, scale in rows:
            v = floor(16 * (raw - scale * Fraction(numerator, 4096))) % 16
            cells[16 * v + u] += 1
        expected.append(collision(cells))
    check(len(scores) == 2 and scores[0] != scores[1] and
          expected == [scores[0], scores[0], scores[1]], "tied cuts and open endpoints")


def log_windows():
    bits = 3400
    xlo, xhi = log_enclosure(bits)
    slo, shi = stoneham_enclosure(3, bits)
    five_bounds = stoneham_enclosure(5, bits)
    r_bounds = xlo - shi, xhi - slo
    x_lower, x_upper = (Fraction(t, 1 << bits) for t in (xlo, xhi))
    heads = taylor_heads(2 * 733)
    windows = shifts = empty = total_poles = raw_changes = 0
    for m in range(1, 7):
        q = pow(3, m)
        head, narrow, wide, grouped, twelve = engines(q)
        error = Fraction(32, 115 * (q + 1) * pow(9, q))
        check(0 < head - x_upper < head - x_lower < error, "signed three-node bound")
        check(rational_depth(pow(3, 3 * q + m) * head + 2, 3) == m + 1, "Z+2")
        truncated = sum(Fraction(1, j << j) for j in (pow(3, i) for i in range(1, m + 1)))
        primelist = [p for p in range(q + 1, 3 * q) if prime(p)] if m <= 4 else [
            {5: 251, 6: 733}[m]]
        for p in primelist:
            window = common_window(q, p)
            windows += 1
            if not window:
                empty += 1
                continue
            columns = []
            counts = [0] * len(PAIRS)
            triple_cells = Counter()
            escapes_by_five = [[0] * 16 for pair in PAIRS]
            model = [0] * 256
            anchored_cells = [0] * 256
            tail_rows = []
            for n in window:
                k = 2 * n
                scale = 1 << k
                h = heads[k]
                tag = pow(2, k - p, p)
                gap = scale * head - h
                check(0 < gap < Fraction(1, k + 1) + scale * error, "gap size")
                check(residue(p * gap, p) == -tag % p and rational_depth(gap, 3) == -3*q-m,
                      "simultaneous gap residues")
                check(residue(p * (scale * narrow - h), p) == -tag % p, "equal cap")
                wide_tag = tag * pow(3, -1, p) if p <= 2*q-1 else -tag
                check(residue(p * (scale * wide - h), p) == wide_tag % p, "wide cap")
                grouped_tag = 0 if p <= 3*q//2 else -tag
                check(residue(p * (scale * grouped - h), p) == grouped_tag % p, "grouped cutoff")
                t = (3*q + 119)//120
                if p > 12*t and p*p > 24*t:
                    check(residue(p * (scale * twelve - h), p) == -tag % p, "twelve-node band")
                total_poles += grouped_tag == 0

                u = scaled_bin((slo, shi), bits, k, 16)
                clock = clock_origin(3, m) * pow(4, n, q) % q
                check(u == 16 * clock // q and u == floor(16 * scale * truncated) % 16,
                      "common Stoneham word")
                v = scaled_bin(r_bounds, bits, k, 16)
                w = scaled_bin((xlo, xhi), bits, k, 16)
                raw = scale * (head - truncated)
                tail_rows.append((u, raw, scale))
                anchored_cells[16*v+u] += 1
                frac16 = 16 * raw - floor(16 * raw)
                eta_low = raw - Fraction(r_bounds[1] * scale, 1 << bits)
                eta_high = raw - Fraction(r_bounds[0] * scale, 1 << bits)
                check(0 < eta_low <= eta_high < Fraction(1, 16), "signed correction")
                carry_low, carry_high = frac16 < 16 * eta_low, frac16 < 16 * eta_high
                check(carry_low == carry_high and (floor(16 * raw)-carry_low) % 16 == v,
                      "exact remainder threshold")
                raw_changes += carry_low
                check((w-u-v) % 16 in (0, 1), "actual word carry")
                if m >= 5:
                    depth5 = {5: 3, 6: 4}[m]
                    b = pow(5, depth5)
                    check(b <= k <= 5*b-5, "same five-adic window")
                    five_word = 16 * (clock_origin(5, depth5) * pow(4, n, b) % b) // b
                    check(five_word == scaled_bin(five_bounds, bits, k, 16), "third coordinate")
                    triple_cells[u, five_word, v] += 1
                for i, pair in enumerate(PAIRS):
                    protected = (u+v) % 16 not in SUPPORT[pair]
                    check(not protected or w not in WORDS[pair], "protected word")
                    counts[i] += protected
                    if m >= 5:
                        escapes_by_five[i][five_word] += protected
                y = Fraction(2 * scale, 5)
                vy = floor(16 * (y - Fraction(slo * scale, 1 << bits))) % 16
                check(vy == floor(16 * (y - Fraction(shi * scale, 1 << bits))) % 16,
                      "model enclosure")
                model[16 * vy + u] += 1
                check((u + vy) % 16 in (5, 6, 8, 9), "2/5 avoiding support")
                columns.append((u, scaled_bin(r_bounds, bits, k, 16*p), tag))
            shifts += len(window)
            lower_tail = Fraction(1, (3*q) << (3*q))
            upper_tail = error + 2 * lower_tail
            feasible = common_tail_scores(tail_rows, lower_tail, upper_tail)
            check(collision(anchored_cells) in feasible, "anchored score in common-tail envelope")
            check(collision(model) >= Fraction(1, 4), "2/5 collision")
            if m < 5:
                continue
            check(len(feasible) == 1, "unique table from rational common-tail bounds")
            passes = [0, 0, 0]
            for tau in range(p):
                cells = [0] * 256
                for u, fine, tag in columns:
                    v = ((fine + 16 * (tau-1) * tag) // p) % 16
                    cells[16 * v + u] += 1
                statistic = collision(cells)
                for i, size in enumerate((6, 7, 8)):
                    passes[i] += statistic * size < 1
                if tau == 1:
                    measured = floor(statistic * 1000000)
                    for i, pair in enumerate(PAIRS):
                        check(statistic * len(SUPPORT[pair]) >= 1 or counts[i] > 0,
                              "designated twist implication")
            print(f"q={q} p={p} N={len(window)} protected={counts} twist_pass_6_7_8={passes}"
                  f" Q1_ppm={measured} model_ppm={floor(collision(model)*1000000)}")
            print(f"  tau=1 triple_cells={len(triple_cells)}"
                  f" min_protected_over_five_words={[min(row) for row in escapes_by_five]}")
    print(f"log windows={windows} empty={empty} shifts={shifts} grouped_cancellations={total_poles}"
          f" anchored_remainder_bin_changes={raw_changes}")


def cylinder_translations():
    m, p, r = 5, 251, 257
    q = pow(3, m)
    s, end = p-1, 2*r-2
    bits = 1300
    xlo, xhi = (Fraction(z, 1 << bits) for z in log_enclosure(bits))
    slo, shi = (Fraction(z, 1 << bits) for z in stoneham_enclosure(3, bits))
    packet = (*engines(q)[:4], three(3*q))
    shared = [b for b in range(q//10+1, q+1) if prime(b) and
              all(v.denominator % b == 0 and v.denominator % (b*b) for v in packet)]
    modulus = prod(shared)
    band = [b for b in range(p, r+1) if prime(b)]
    lift = prod(band)
    inverse = pow((1 << s) * lift, -1, modulus)
    digits = (end - s)//2 + 2
    common = sorted(set(common_window(q, p)) | set(common_window(q, r)))
    heads = taylor_heads(end)
    for a, b in PAIRS:
        # Long runs test cylinders next to digit boundaries, including 00 and 33.
        word = [a if i < digits//2 or isqrt(i)*isqrt(i) == i else b for i in range(digits)]
        prefix = 0
        for digit in word:
            prefix = 4 * prefix + digit
        mid = Fraction(2*prefix+1, 2 * pow(4, digits))
        first = floor(modulus * (mid - (1 << s)*xlo))
        for step in range(10*len(shared)+3):
            j = (first + step) * inverse % modulus
            delta = Fraction(lift * j, modulus)
            if j and all((v+delta).denominator == v.denominator for v in packet):
                break
        else:
            raise ArithmeticError("cylinder translation search exhausted")
        translated = xlo + delta, xhi + delta
        for x in translated:
            check(floor((1 << s)*x*pow(4, digits)) % pow(4, digits) == prefix,
                  "complete prescribed cylinder")
        for n in common:
            scale = 1 << (2*n)
            h = heads[2*n]
            d = scale * delta
            for z in packet:
                check(scale*(z+delta) - (h+d) == scale*z-h, "all head differences")
            for ell in band:
                if ell < 2*n < 2*ell:
                    check(rational_depth(d, ell) >= 1, "first regular digit")
            u = floor(16*scale*slo) % 16
            v = floor(16*scale*(translated[0]-shi)) % 16
            check(floor(16*scale*shi) % 16 == u and
                  floor(16*scale*(translated[1]-slo)) % 16 == v, "proxy bins")
            check((u+v) % 16 in SUPPORT[(a,b)], "protected proxy for its own pair")
    print(f"translated pair cylinders=6 digits_each={digits} shifts_each={len(common)}"
          f" retained_denominators={len(packet)}")


@lru_cache(maxsize=None)
def verify_zero_period(modulus):
    # Every occupied residue mod D/p has all p lifts with equal multiplicity.
    p = 3 if modulus % 9 == 0 else 5
    check(modulus % (p*p) == 0, "deep complete period")
    x = 1
    orbit = set()
    while x not in orbit:
        orbit.add(x)
        x = 4*x % modulus
    check(x == 1, "period closure")
    fibers = Counter(u % (modulus//p) for u in orbit)
    check(all(size == p for size in fibers.values()), "exact root-of-unity cancellation")


def differences():
    tests = quadratic = 0
    for m, k, d in product(range(3, 10), range(3, 8), (2, 3)):
        a, b = pow(3, m), pow(5, k)
        Q = a*b
        i, j = (m+d)//(d+1), (k+d)//(d+1)
        step = 2 * pow(3, i-1) * pow(5, j-1)
        increment = (pow(4, step, Q)-1) % Q
        for y in (0, 1, 2, 3, 11, 29):
            expansion = sum(comb(y, t)*pow(increment, t, Q) for t in range(d+1))
            check(expansion % Q == pow(4, step*y, Q), "truncated binomial")
            quadratic += d == 2
        for h, g in ((1, 1), (-3, 5), (0, 1), (1, 0)):
            coefficient = h*b*clock_origin(3, m) + g*a*clock_origin(5, k)
            for lags in product((1, 2, 3, 5), repeat=d):
                factors = [pow(4, step*u, Q)-1 for u in lags]
                reduced = Q // gcd(Q, coefficient*prod(factors))
                expected = 1
                for p, exponent, depth, freq in ((3,m,i,h), (5,k,j,g)):
                    if freq:
                        v = exponent - d*depth - valuation(freq,p) - sum(valuation(u,p) for u in lags)
                        expected *= pow(p, max(0,v))
                check(reduced == expected, "reduced conductor, axes included")
                exponent_sum = 0
                for mask in range(1 << d):
                    shift = sum(u for t, u in enumerate(lags) if mask & (1 << t))
                    sign = pow(-1, d-mask.bit_count())
                    exponent_sum += sign * pow(4, 17+step*shift, Q)
                check(coefficient*(exponent_sum - pow(4,17,Q)*prod(factors)) % Q == 0,
                      "signed finite difference")
                if reduced % 9 == 0 or reduced % 25 == 0:
                    verify_zero_period(reduced)
                tests += 1
    print(f"mixed finite differences={tests} quadratic_binomials={quadratic}"
          f" exact_zero_periods={verify_zero_period.cache_info().currsize}")


def shared_windows():
    bits = 60000
    three_bounds, five_bounds = (stoneham_enclosure(p, bits) for p in (3, 5))
    windows = total = largest = 0
    for m, k in product(range(1,10), range(1,7)):
        a, b = pow(3, m), pow(5, k)
        start = (max(a,b)+1)//2
        stop = (min(3*a,5*b)-5)//2
        if start > stop:
            continue
        N = stop-start+1
        check(3*N*N <= 5*a*b, "sharp geometric upper bound")
        x = clock_origin(3, m) * pow(4,start,a) % a
        y = clock_origin(5, k) * pow(4,start,b) % b
        cells = Counter()
        for n in range(start,stop+1):
            u, v = 16*x//a, 16*y//b
            check((u,v) == (scaled_bin(three_bounds,bits,2*n,16),
                            scaled_bin(five_bounds,bits,2*n,16)), "joint real words")
            cells[u,v] += 1
            x, y = 4*x%a, 4*y%b
        if N > largest:
            largest = N
            table = len(cells), min(cells.values()), max(cells.values())
        windows += 1
        total += N
    print(f"shared complete windows={windows} shifts={total} largest={largest}"
          f" largest_cells_min_max={table}")


def alternating_laws():
    for a, b in PAIRS:
        phases = (Fraction(4*a+b, 15), Fraction(4*b+a, 15))
        cells = [0] * 256
        # All breakpoints for either parity of the core phase are on the 1/240 grid.
        for phase in phases:
            for j in range(240):
                core = Fraction(2*j+1, 480)
                u, v = floor(16*core), floor(16*(phase-core)) % 16
                cells[16*v + u] += 1
        weights = [Fraction(t, 2) for phase in phases for t in (phase, 1-phase)]
        expected = sum(t*t for t in weights)
        check(collision(cells) == expected, "period-two exact limiting table")
        if (a,b) == (1,2):
            check(expected == Fraction(13,50), "2/5 limiting collision")


def main():
    audit(Path(__file__).read_text(encoding="utf-8"))
    for sample in ("assert True", "1 / 2", "2 ** -1", "0.25", "2j", "float(1)"):
        try:
            audit(sample)
        except ArithmeticError:
            continue
        raise ArithmeticError("AST mutation accepted")
    check([len(SUPPORT[pair]) for pair in PAIRS] == [6,8,7,6,8,6], "six exact sizes")
    # Boundary equality and its two neighbors, including an integer wrap.
    for v, f, eta in product(range(16), (Fraction(), Fraction(1,4), Fraction(1,2)),
                             (Fraction(1,8), Fraction(1,4), Fraction(3,8))):
        check(floor(v+f-eta) % 16 == (v-(f < eta)) % 16, "half-open threshold")
    alternating_laws()
    check_tail_sweep()
    log_windows()
    cylinder_translations()
    differences()
    shared_windows()
    print("PASS exact carry thresholds, translations, joint clocks and finite differences")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
