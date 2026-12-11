"""Exact same-origin Taylor and BBP checks for Phase 59, Wave II."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            return False
        if isinstance(node, (ast.Name, ast.Attribute)):
            if getattr(node, "id", getattr(node, "attr", "")) in {"float", "complex"}:
                return False
    return True


def floor(x):
    return x // 1


def ceil(x):
    return -floor(-x)


def nearest(x):
    return floor(x + F(1, 2))


def distance(x):
    return abs(x - nearest(x))


def primes_upto(limit):
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, isqrt(n) + 1))]


def atanh_head(bits):
    terms = (bits + 3) // 3
    head = sum(F(2, (2*j + 1) * 3**(2*j + 1)) for j in range(terms))
    error = F(9, 4 * (2*terms + 1) * 3**(2*terms + 1))
    check(error < F(1, 1 << bits), "fixed atanh precision")
    return head, head + error


def signed_bin(lo, hi, threshold):
    integer = nearest(lo)
    check(integer == nearest(hi), "unique centered lift")
    a, b = lo - integer, hi - integer
    if a > threshold:
        return 1
    if b < -threshold:
        return -1
    check(-threshold < a <= b < threshold, "undecided signed bin")
    return 0


def clock_arc(value, lo, hi):
    """Membership in a positive half-open arc (lo, hi] on the circle."""
    width = hi-lo
    return width >= 1 or 0 < (value-lo) % 1 <= width


def check_residue_arcs(left, right, rows, residues, q):
    for center in (F(0), F(1, 3), F(2, 3)):
        for j, (i, g, _) in enumerate(rows):
            if i+2 > 2*(5*q//8):
                break
            if signed_bin((1 << i)*left-center, (1 << i)*right-center, F(1, 32)):
                continue
            for slot, b in enumerate((1, 3)):
                low = b*(center-F(1, 32))-F(b, 4*(q+2))
                high = b*(center+F(1, 32))
                for digit in range(4):
                    base = F(digit, 4)
                    union = clock_arc(b*g, low-base-F(1, 8), high-base+F(1, 8))
                    common = clock_arc(b*g, high-base-F(1, 8), low-base+F(1, 8))
                    actual = residues[j+1][slot] % 4 == digit
                    check(common <= actual <= union, "arc bounds on each original-head residue")


def taylor_data(q):
    end = 3*q - 1
    grid = lcm(*range(1, end + 1))
    bits = end + grid.bit_length() + 4 if q == 243 else end + 72
    lo, hi = atanh_head(bits)
    half = F(1, 2)
    cores = set()
    power = 3
    while power <= end:
        cores.add(power)
        power *= 3
    full = [F(0)]
    original = [F(0)]
    for i in range(1, bits + 1):
        full.append(2 * full[-1] + F(1, i))
        if i <= end:
            original.append(2 * original[-1] + (0 if i in cores else F(1, i)))
    taylor_lo = F(full[-1], 1 << bits)
    taylor_hi = taylor_lo + F(1, (bits + 1) << bits)
    check(max(lo, taylor_lo) < min(hi, taylor_hi), "atanh/Taylor intersection")
    first, last = q + 1, 2 * (5*q // 8)
    window = range(first, last + 1, 2)
    prefix = sum(F(1, k << k) for k in cores)
    grid0 = lcm(*(n for n in range(1, (first + 2)//3 + 1) if gcd(n, 210) == 1))
    primes = primes_upto(end)
    lifts = [F(0)]
    if q == 243:
        fresh = 9 * prod(p for p in primes if p > first)
        scale = grid0 << first
        a = nearest(scale * lo)
        check(a == nearest(scale * hi), "CRT entry integer")
        z = fresh * ((-a * pow(fresh, -1, grid0)) % grid0)
        check(grid0.bit_length() == 94 and z % grid0 and z % fresh == 0, "BA-268 lift")
        lifts.append(F(z, scale))
    records = []
    for lift in lifts:
        left, right = lo + lift, hi + lift
        u_minus = floor((4 << end) * (left - prefix - F(2, (3*q) << (3*q))))
        u_plus = floor((4 << end) * (lo + lift + F(1, 1 << bits) - prefix))
        check(u_plus - u_minus in (0, 1), "two log words")
        disagreement = any(((u_minus >> (end-i)) - (u_plus >> (end-i))) % 4 for i in window)
        check(disagreement == (u_plus == u_minus + 1 and u_plus % (1 << (end-last)) == 0),
              "nested terminal condition")
        rows = []
        poles = rejected = short_hits = placed = 0
        residues = []
        for i in range(first, end + 1, 2):
            j = (i-first)//2
            delta = (1 << i) * lift
            y = original[i] + delta
            g = (1 << i) * prefix
            check(g == full[i] - original[i] and (g + F(4**j, q)).denominator == 1,
                  "literal core clock")
            r = nearest(3 * (y + g))
            check(r == nearest(3 * (full[i] + delta)), "restoration before rounding")
            raw = nearest(3*y)
            check(r == raw + floor(3*g + (3*y - raw) + half), "exact signed carry")
            if i in window:
                label = floor(12*g) % 4
                short_hits += (floor(4*y) % 4 == label)
                if q == 243:
                    den = lcm(*range(1, i+1)) // 3
                    tail = F(full[bits], 1 << (bits-i)) - full[i]
                    anchored = nearest(den * ((1 << i)*lo - g - tail))
                    check(anchored == den * original[i], "unwrapped atanh anchor")
                    seed = (q//3) << (i.bit_length()-1)
                    check((den * delta) % seed == 0, "unchanged dyadic and ternary seed")
                    rejected += (anchored != den*y)
                    if i+2 in window:
                        den2 = lcm(*range(1, i+3)) // 3
                        lag_num = den2 * (original[i+2] - original[i] + 3*delta)
                        check(lag_num.denominator == 1, "integral adjacent numerator")
                        for p in primes:
                            if i+2 < 2*p and p <= i:
                                check(lag_num % p == (den2//p)*3*pow(2, i-p, p) % p,
                                      "overlapping single-slot prime")
                                poles += 1
            residues.append((nearest(y), raw, r))
            if i < end:
                signed = [signed_bin((3 << i)*left, (3 << i)*right, t)
                          for t in (F(1, 5), F(4, 17), F(1, 4))]
                rows.append((i, g, signed))
        for j, (i, g, signed) in enumerate(rows):
            r0, r1 = residues[j][2], residues[j+1][2]
            check(abs(r1-4*r0) == min(r1 % 4, (-r1) % 4), "restored defect weight")
            if q == 243 and lift and i <= 334:
                check(signed == [0, 0, 0], "same lift through the post-insertion span")
            for slot, b in enumerate((1, 3)):
                for k in (1, 2, 3):
                    if j+k >= len(residues):
                        continue
                    if any(residues[m][slot] % 4 for m in range(j+1, j+k+1)):
                        continue
                    eps = F(3, b * 4**k) * (half + F(b, q+2)) + F(1, q)
                    clock = 3*g - nearest(3*g)
                    if abs(clock) > F(1, 4) + eps:
                        check(signed[-1] != 0, "raw head or literal quarter lag")
                    if F(1, 4) + eps < abs(clock) < half - eps:
                        check(signed[-1] == (1 if clock > 0 else -1), "prescribed sign")
        for j in range(len(window)):
            for h in range(1, (q.bit_length()-1)//2):
                if j+h >= len(window):
                    continue
                i = first + 2*j
                labels = [floor(12*(1 << (i+2*m))*prefix) % 4 for m in range(h+1)]
                if labels != [3]*h + [0]:
                    continue
                y = original[i] + (1 << i)*lift
                base = 4**h
                drift = original[i+2*h] - base*original[i]
                word = floor(base*y) % base
                has_three = any(((word >> (2*m)) % 4) == 3 for m in range(h))
                decision = has_three or floor(4*(base*y + drift)) % 4 == 0
                actual = any(floor(4*(original[i+2*m] + (1 << (i+2*m))*lift)) % 4 == labels[m]
                             for m in range(h+1))
                check(decision == actual, "placed Taylor numerator")
                placed += decision
        internal = [(j, signs) for j, (i, _, signs) in enumerate(rows) if i+2 in window]
        counts = tuple(sum(residues[j+1][slot] % 4 != 0 for j, _ in internal) for slot in (0, 1, 2))
        signs = tuple(sum(s[t] == sign for _, s in internal) for t in range(3) for sign in (-1, 1))
        if q == 243:
            check_residue_arcs(left, right, rows, residues, q)
            check(poles == 721 and rejected == (30 if lift else 0), "protected incidences and veto")
            check(signs[-2:] == ((0, 0) if lift else (9, 7)), "literal/control quarter bins")
            check(short_hits == (0 if lift else 6) and not disagreement, "B1/B2 finite decisions")
            check(not lift or (counts[2] == 0 and placed == 0), "avoiding translated origin")
        records.append((len(internal), counts, signs, short_hits, placed, poles, rejected))
    return records


def threshold_tests():
    # Integer lifts and both branches, including the rational threshold orbits.
    count = switches = 0
    for j in range(1701):
        x = F(j, 1700)
        a, b, c = (distance(scale*x) for scale in (1, 4, 16))
        if max(a, b) < F(1, 5):
            check(b == 4*a, "one-fifth propagation")
        if max(a, b, c) < F(4, 17):
            first_flat, second_flat = b == 4*a, c == 4*b
            check(first_flat or not second_flat, "folded edges cannot revert to flat")
            if not first_flat:
                check(b-F(1, 5) == -4*(a-F(1, 5)), "alternating fixed point")
            switches += first_flat and not second_flat
            count += 1
    check(switches > 0 and distance(F(4, 17)*4) == F(1, 17), "threshold boundary orbit")
    for gap in range(7):
        for a in range(-33, 34):
            for b in (a, a+1):
                direct = any(((a >> j) - (b >> j)) % 4 for j in range(gap, gap+7, 2))
                check(direct == (b == a+1 and b % (1 << gap) == 0), "nested signed log boundaries")
    return count, switches


def bbp(k):
    d = 8*k
    return F(4, d+1) - F(2, d+4) - F(1, d+5) - F(1, d+6)


def atan_bounds(q, terms):
    s = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms))
    tail = F(1, (2*terms+1)*q**(2*terms+1))
    check(terms % 2 == 0, "one-sided atan enclosure")
    return s, s + tail


def bbp_boundaries(coeff, end, low, high):
    """All native rounding boundaries strictly inside an open terminal interval."""
    offset, scale = F(0), 1
    candidates = []
    for n in range(end, -1, -1):
        a = F(low-offset, scale) + F(1, 2)
        b = F(high-offset, scale) + F(1, 2)
        for h in range(floor(a)+1, ceil(b)):
            candidates.append((offset + scale*(h-F(1, 2)), n))
        check(ceil(b)-1 - floor(a) == sum(row == n for _, row in candidates),
              "open interval and upper endpoint")
        offset += scale * coeff[n]
        scale *= 16
    check(len({point for point, _ in candidates}) == len(candidates), "disjoint BBP grids")
    return sorted(candidates)


def bbp_test():
    end = 256
    a, b = atan_bounds(5, 384)
    c, d = atan_bounds(239, 120)
    lo, hi = 16*a - 4*d, 16*b - 4*c
    coeff = [bbp(n) for n in range(end+1)]
    heads, grids = [], []
    head, grid = F(0), 1
    for n, value in enumerate(coeff):
        head = 16*head + value
        grid = lcm(grid, value.denominator)
        check(grid % 2 and 0 < 16**n * lo - head < 16**n * hi - head < F(1,64*(n+1)**2),
              "BBP and unadjusted Machin anchor")
        heads.append(head)
        grids.append(grid)
    active = sum(nearest(x) % 16 != 0 for x in heads[1:])
    check(active == 239, "literal BBP count")
    # The same terminal enclosure projects to every native head.
    lower = 16**end * lo - F(1, 64*(end+1)**2)
    upper = 16**end * hi
    cuts = bbp_boundaries(coeff, end, lower, upper)
    check(not cuts, "all 256 literal rounded residues pinned")
    for n in range(end+1):
        scale = 16**(end-n)
        offset = heads[end] - scale * heads[n]
        check(nearest(F(lower-offset, scale)) == nearest(heads[n]) == nearest(F(upper-offset, scale)),
              "direct joint native rounding")
    # Force an exact boundary at each row in turn, including terminal and negative lifts.
    nlast = 16
    en = grids[nlast]
    sample_cases = 0
    for n in range(nlast+1):
        step = 16**(nlast-n)
        offset = heads[nlast] - step*heads[n]
        boundary = offset - F(3*step, 2)
        radius = F(1, 5*en)
        for low, high, inside in ((boundary-radius, boundary+radius, True),
                                  (boundary, boundary+radius, False),
                                  (boundary-radius, boundary, False)):
            cuts = bbp_boundaries(coeff, nlast, low, high)
            A, B = floor(2*en*low), ceil(2*en*high)-1
            test = []
            for j in range(nlast+1):
                size = 16**(nlast-j)
                off = heads[nlast] - size*heads[j]
                if B == A+1 and (B-en*size-2*en*off) % (2*en*size) == 0:
                    test.append(j)
            check(test == [j for _, j in cuts] == ([n] if inside else []), "signed BBP pivot")
            sample_cases += 1
    coarse_pairs = 0
    for depth in range(2, 33):
        pivot = coeff[depth] + 8
        cuts = bbp_boundaries(coeff, depth, pivot-F(1, 8), pivot+F(3, 4))
        check({depth-1, depth}.issubset({n for _, n in cuts}), "two coarse ambiguities")
        for point, n in cuts:
            for later, m in cuts:
                if n < m:
                    segment_grid = lcm(*(c.denominator for c in coeff[n+1:m+1]))
                    check(16**(depth-m) <= 2*segment_grid*abs(later-point) < 2*segment_grid,
                          "local odd denominator separates coarse pivots")
                    coarse_pairs += 1
    primes = primes_upto(4*107)
    sparse = 3 + sum(F(1, 16**p) for p in (2, 4, 16, 256))
    sparse_hi = sparse + F(2, 16**512)
    entry, stop = 24, 36
    shift, other_head, other_grid = F(0), F(0), 1
    corrections = []
    native = adverse = poles = vetoes = 0
    for n in range(108):
        propagated = 16*shift
        if n == entry:
            old_grid = prod(p for p in primes if stop < p <= 3*n)
            check(grids[n-1] % old_grid == 0, "old coefficient grid")
            factor = old_grid * 16**n
            z = nearest(factor * (sparse - hi))
            check(z == nearest(factor * (sparse_hi - lo)), "one fixed sparse control")
            shift = F(z, old_grid)
            corrections.append(shift-propagated)
            entry, stop = stop, 3*stop//2
        else:
            shift = propagated
        other = coeff[n]+shift-propagated
        other_grid = lcm(other_grid, other.denominator)
        other_head = 16*other_head + other
        check(other_grid == grids[n] and other_head == heads[n]+shift, "exact sparse splice")
        if n >= 24:
            for p in primes:
                if 3*n < p <= 4*n:
                    check(all(v.denominator % p for v in corrections), "protected BBP principal parts")
                    poles += 1
            for x, slot in ((heads[n], coeff[n]), (other_head, other)):
                num = x*other_grid
                centered = (num+other_grid//2) % other_grid - other_grid//2
                check((other_grid*slot-centered)*pow(other_grid, -1, 16) % 16 == nearest(x) % 16,
                      "full-modulus BBP residue")
            native += nearest(heads[n]) % 16 != 0
            adverse += nearest(other_head) % 16 != 0
            vetoes += not (16**n*lo-F(1, 64*(n+1)**2) < other_head < 16**n*hi)
    check((len(corrections), native, adverse, poles, vetoes) == (4, 79, 0, 943, 84), "sparse contrast")
    return active, sample_cases, coarse_pairs, native, adverse, poles, vetoes


def main():
    check(audit(Path(__file__).read_bytes()), "AST audit")
    probes = ("1.0", "2j", "float(1)", "complex(1)", "a.float", "a.complex", "1/2", "assert True")
    check(all(not audit(probe) for probe in probes), "AST rejection probes")
    out = ["Taylor W internal pairs | active Y,3Y,restored 3H | signed -,+ at 1/5,4/17,1/4 | short,placed,poles,veto"]
    for q in (9, 27, 81, 243, 729):
        for index, record in enumerate(taylor_data(q)):
            out.append(f"q={q} {'BA-268' if index else 'literal'} {record}")
    out.append(f"Strict 4/17 triple tests, flat-to-folded: {threshold_tests()}")
    out.append(f"BBP active/256, fine pivots, coarse pairs, literal/sparse 24..107, incidences, vetoes: {bbp_test()}")
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
