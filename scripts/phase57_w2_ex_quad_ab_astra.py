"""Exact replay for Phase 57 Wave II. No external data or dependencies."""

import ast
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path


# B, C, joint period, sharp finite witness depth, original Hail zero-start band.
ROWS = (
    ("sqrt5", 0, -5, 4, 45364, (5, 45)),
    ("phi-1", 1, -1, 1, 1476, (52, 73)),
    ("sqrt2", 0, -2, 1, 21278, (39, 67)),
    ("sqrt8", 0, -8, 4, 9132, (1, 11)),
)
# First digits from W1-A1 control(), after the four-trit bridge, in depth order.
DEPTHS = (20, 21, 28, 56)
GRAFTS = ((1, 0, 1, 1), (1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 1, 0))
CONTROLS = (
    ("2200200020222200022222220002200222000002002000002000220",
     "2200000000200000020002222000022000002000022000220220002",
     "2200002220000222002202000022000002222222022200222000222",
     "0222202022222222002000222200000002000222000022220020222"),
    ("0020200200200202220020222002020022020200220222202220022",
     "2202220022220022220222002202020022022200220020022020022",
     "2022002222022020202200202220022020202200200220200202020",
     "0022002022020202222222022220020200222222202220020022200"),
    ("2002020202002020222200202020200222002220022022222002020",
     "0200200220022200222022020020020020022200220200222002202",
     "2022002020200220222020020022200202002220202020222220020",
     "0020022022202202002020020020202020022020020200202200200"),
    ("0222002200022220222020200000200200020022022020020202222",
     "0200000020000002022220020020200022002220002202002200002",
     "0020002000220000022220000022000000002222000002222200020",
     "2000002202000200002000000022002000200222202000222220002"),
)
# (length, lower and upper thousandths), all with h >= 3^12.
PAIR_BANDS = (((2, 25, 503),), ((2, 13, 254),),
              ((4, 45, 57), (5, 93, 102)), ((5, 43, 65), (4, 90, 114)))
OWN = (((0, 509), (1007, 1503)), ((0, 508), (1008, 1502)),
       ((0, 114), (744, 1370)), ((0, 114), (744, 1371)))


def check(condition, why):
    if not condition:
        raise ValueError(why)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "inexact operator")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (str, int, bool, bytes, type(None)), "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            check(name not in ("float", "complex", "eval", "exec"), "inexact constructor")


def digits(n, length):
    result = []
    for _ in range(length):
        n, trit = divmod(n, 3)
        result.append(trit)
    return tuple(reversed(result))


def floor_root(row, h):
    _, b, c, _, _, _ = row
    return (isqrt((b*b - 4*c)*h*h) - b*h) // 2


def norm(row, p, h):
    _, b, c, _, _, _ = row
    return p*p + b*p*h + c*h*h


def levels(row, h, p, word, scale):
    """All integer labels in the half-open polynomial image of this cylinder."""
    period = row[3]
    left = scale*p + word
    den = scale*scale*h*period
    lo = -(-norm(row, left, h*scale) // den)
    hi = -(-norm(row, left+1, h*scale) // den)
    return range(lo, hi)


def candidates(row, h, p, length):
    scale = 3**length
    _, b, c, period, _, _ = row
    result = {}
    for j in levels(row, h, p, 0, 1):
        rad = (b*b-4*c)*h*h + 4*period*j*h
        full = (isqrt(rad*scale*scale) - b*h*scale) // 2
        word = full-scale*p
        check(0 <= word < scale and j in levels(row, h, p, word, scale), "root formula")
        if 1 not in digits(word, length):
            result[word] = j
    return result


def branch_tree(row, h, p, length, horizon=2):
    """Literal local recursion, without propagation of the anchor label."""
    states = [(p, 0)]
    current_h = h
    for step in range(1, length+1):
        nxt = []
        for head, word in states:
            for a in (0, 2):
                value = 3*head+a
                if horizon == 1:
                    valid = levels(row, current_h, head, a, 3)
                else:
                    valid = step < 2 or levels(row, current_h//3, head//3, value % 9, 9)
                if valid:
                    nxt.append((value, 3*word+a))
        current_h *= 3
        states = nxt
    return set(word for _, word in states)


def exclude_band(row, length, period, low, high, start):
    b, c = row[1:3]
    scale = 10**12
    d = isqrt((b*b-4*c)*scale*scale)
    t = 3**length
    for trits in product((0, 2), repeat=length):
        v = 0
        for a in trits:
            v = 3*v+a
        left = F(-(d+1)*(v+1), scale*t*period)
        right = F(-d*v, scale*t*period) + F((v+1)**2, t*t*period*3**start)
        for k in range(left//1-1, right//1+2):
            check(right < k+low or k+high < left, "arc intersects a cylinder")


def in_band(value, pair):
    return pair[0] <= 1000*value <= pair[1]


def projected_cap(i, row):
    """Upper count with global arcs, before retaining the observed two-trit label."""
    grid = 4000
    small = row[3] == 1
    period = 1 if small else 2
    own = OWN[i]
    companion = OWN[0 if i < 2 else 3]
    unit = 10**12
    shift = isqrt((row[1]**2-4*row[2])*unit**2)*2//period
    error = unit//10**8
    check(F(6, 3**20)+F(3, unit) < F(error, unit), "shift enclosure")
    low = (shift-error)*grid//unit
    high = -(-(shift+error)*grid//unit)
    moves = []
    for cell in range(grid):
        def contained(mult, scale, bands):
            left = mult*cell % grid
            right = left+mult
            return any(a*grid <= scale*left and scale*right <= b*grid for a, b in bands)

        arc = ((26, 250),) if i < 2 else ((500, 680),)
        banned = contained(1, 1000, arc) or contained(
            period, 1000, [(a, b) for _, a, b in PAIR_BANDS[i]])
        own_zero = contained(1, 2000, own)
        no_double = small and contained(2, 2000, ((0, 1006 if i < 2 else 742),))
        no_triple = small and contained(2, 2000, companion)
        zero_cells = tuple((3*cell+j) % grid for j in range(3))
        two_cells = tuple((3*cell+j) % grid for j in range(low, 3+high))
        moves.append((banned, own_zero, no_double, no_triple, zero_cells, two_cells))
    counts = [[1]*grid for _ in range(4)]
    for _ in range(13):
        nxt = [[0]*grid for _ in range(4)]
        for cell, (ban, own_zero, no_double, no_triple, zero, two) in enumerate(moves):
            if ban:
                continue
            two_count = max(counts[0][dst] for dst in two)
            for tag in range(4):
                value = two_count
                if not (tag & 1 or own_zero):
                    next_tag = int(no_double or bool(tag & 2)) + 2*int(no_triple)
                    value += max(counts[next_tag][dst] for dst in zero)
                nxt[tag][cell] = value
        counts = nxt
    return max(counts[0])


def sharp_window(i, row, h, p, word):
    """Direct checks on windows whose complete stated horizon fits in 13."""
    seq = digits(word, 13)
    per = 2 if row[3] == 4 else 1
    for j in range(12):
        tail = seq[j:]
        r = F(p*p % h, h)
        u = F(norm(row, p, h) % (per*h), per*h)
        check(not in_band(u, (26, 250) if i < 2 else (500, 680)), "lifted witness")
        for length, low, high in PAIR_BANDS[i]:
            if len(tail) >= length:
                check(not in_band(r, (low, high)), "pair witness")
        if i == 0:
            check(not (F(4, 81) <= r <= F(1, 2)), "original mass witness")
        length, delta = ((6, F(1, 20000)), (5, F(3, 1000)),
                         (3, F(9, 1000)), (3, F(19, 1000)))[i]
        if len(tail) >= length:
            check(r > delta, "small-residue witness")
        if len(tail) >= 8:
            gammas = ((F(1, 18), F(1, 800)), (F(1, 3000), F(1, 25)),
                      (F(1, 160), F(1, 15)), (F(1, 27), F(1, 2000)))[i]
            for v, g in zip((r, F((p+1)**2 % h, h)), gammas):
                check(not (F(4, 9) <= v <= F(4, 9)+g), "reflected witness")
        if tail[0] == 0:
            check(not any(in_band(2*u, band) for band in OWN[i]), "original zero bands")
            if per == 1 and tail[:2] == (0, 0):
                other = (4*u) % 2
                check(1000*other > (1006 if i < 2 else 742), "companion double zero")
                if tail[:3] == (0, 0, 0):
                    check(not any(in_band(other, band) for band in OWN[0 if i < 2 else 3]),
                          "companion triple zero")
        p, h = 3*p+seq[j], 3*h


def root_checks(i, row):
    name, b, c, period, depth, old = row
    wave_period = 2 if period == 4 else 1
    arc = (26, 250) if i < 2 else (500, 680)
    exclude_band(row, 2, wave_period, F(arc[0], 1000), F(arc[1], 1000), 4)
    for length, lo, hi in PAIR_BANDS[i]:
        exclude_band(row, length, 1, F(lo, 1000), F(hi, 1000), 12)
    if i == 3:
        exclude_band(row, 3, 1, F(1, 1000), F(19, 1000), 4)
    if i == 0:
        exclude_band(row, 2, 1, F(4, 81), F(1, 2), 4)
    limit = 2054
    h = 1
    p = floor_root(row, 1)
    trits = digits(floor_root(row, 3**limit), limit)
    old_hits = 0
    lifted = [0, 0, 0]
    j_counts = [0, 0, 0]
    for m in range(2049):
        if 4 <= m:
            r = F(p*p % h, h)
            next_digit = trits[m]
            if next_digit == 0 and old[0] <= 100*r <= old[1]:
                check(trits[m+1] == 1, "Hail reference arc")
                old_hits += 1
            if in_band(F(norm(row, p, h) % (wave_period*h), wave_period*h), arc):
                check(1 in trits[m:m+2], "lifted every-cut implication")
                lifted[next_digit] += 1
            if m >= 12:
                for length, lo, hi in PAIR_BANDS[i]:
                    if in_band(r, (lo, hi)):
                        check(1 in trits[m:m+length], "raw every-cut implication")
                        j_counts[next_digit] += 1
        p = 3*p + trits[m]
        h *= 3
    check(old_hits == (173, 169, 200, 31)[i], "Wave I baseline")
    controls = []
    for n, graft, word in zip(DEPTHS, GRAFTS[i], CONTROLS[i]):
        h = 3**(n+4)
        p = 81*floor_root(row, h//81) + graft
        raw_hit = endpoint_hit = None
        for j, char in enumerate(word[:-5]):
            if endpoint_hit is None and not levels(row, h, p, int(word[j:j+2], 3), 9):
                endpoint_hit = j
            r = F(p*p % h, h)
            v = F(norm(row, p, h) % (wave_period*h), wave_period*h)
            if raw_hit is None and (in_band(v, arc) or
                                    any(in_band(r, (lo, hi)) for _, lo, hi in PAIR_BANDS[i])):
                raw_hit = j
            p, h = 3*p+int(char), 3*h
        check(raw_hit is not None and endpoint_hit is not None, "old control")
        controls.append((raw_hit, endpoint_hit))
    # Two independent enumerations and one specific sharpness witness.
    hist = [0, 0, 0]
    for n in (14, 18, 32, 128, depth):
        h = 3**n
        p = floor_root(row, h)
        length = 13 if n == depth else 16
        result = candidates(row, h, p, length)
        check(set(result) == branch_tree(row, h, p, length), "tree versus level enumeration")
        eight = (*row[:3], 8, *row[4:])
        locked = candidates(eight, h, p, length)
        check(set(locked) == branch_tree(eight, h, p, length, 1), "one-trit carry lock")
        check(all(j == 0 for j in locked.values()), "unique genuine level")
        if n == depth:
            check(len(result) == 2, "sharp finite cap")
            check(len(locked) == 1, "sharp modulo-eight cap")
            for word in result:
                sharp_window(i, row, h, p, word)
            witnesses = sorted(result.values())
        else:
            hist[len(result)] += 1
    # Direct old-old convolution at modest genuine cuts; separate both orders.
    for m in range(12, 85):
        weights = [0]*(2*m+1)
        for j, a in enumerate(trits[:m], 1):
            for k, e in enumerate(trits[:m], 1):
                weights[j+k] += a*e
        h = 3**m
        p = floor_root(row, h)
        mass = F(sum(w*3**(2*m-k) for k, w in enumerate(weights) if k > m), h)
        check(mass % 1 == F(p*p % h, h), "unwrapped square")
        for j in range(4, (m+4)//2+1):
            k = m+4-j
            if trits[j-1] == trits[k-1] == 2:
                term = F(4 if j == k else 8, 81)
                for length, lo, hi in PAIR_BANDS[i]:
                    if in_band(term, (lo, hi)) and 1 not in trits[m:m+length]:
                        check(mass-term > F(hi, 1000)-term, "same-cut pair excess")
    print(name, "projected", projected_cap(i, row), "lifted", *lifted, "raw", *j_counts, "old", old_hits,
          "controls", controls, "tree016", hist, "sharp", depth, witnesses)


def block_pair_audit():
    tests = 0
    for k in (1, 2, 3, 4):
        n = 3
        for mask in range(1 << (k*n)):
            bits = [i for i in range(1, k*n+1) if mask & (1 << (i-1))]
            blocks = {(i+k-1)//k for i in bits}
            columns = {i+j for i in bits for j in bits}
            pairs = [(a, b) for a in blocks for b in blocks if a <= b and a+b <= n+1]
            for length in (1, 2, 3, 4):
                covered = sum(any(m-j in columns for j in range(length))
                              for m in range(1, k*n+1))
                check(covered <= (2*k+length-2)*len(pairs), "empty-run charge")
                tests += 1
    # All patterns of occupancy of two base-9 blocks, both parities of the cut.
    for a, b, r in product(range(4), range(4), range(2)):
        weights = [3 if (i+j-r) % 2 else 1 for i, j in product(range(2), repeat=2)
                   if (a >> i) & (b >> j) & 1]
        check(sum(weights) <= 8, "adaptive parity block budget")
    for start in range(8):
        orbit = {start or 8, (3*start) % 8 or 8}
        low = 3 if start % 2 else 6 if start % 4 else 4
        check(max(orbit) >= low and 9*start % 8 == start, "carry orbit")
    return tests


def binary_constant(k, length):
    cost = sum(2**(j-1)*(2*k+j-2) for j in range(1, length+1))
    return F(k*2**(length+1), k*k+cost)


def ternary_constant(p, length):
    cost = sum(3**(j-1)*(2+j) for j in range(1, length+1))
    return F(4*p*3**length, 16+2*p*cost)


def carry_formula():
    total = 0
    length = 2
    for row in ROWS:
        b, c = row[1:3]
        integer = floor_root(row, 1)
        for front in product(range(3), repeat=length):
            head = 9*integer+3*front[0]+front[1]
            for suffix in product((0, 2), repeat=6):
                seq = (integer, *front, *suffix)
                p = head
                for m in range(length+1, len(seq)):
                    p = 3*p+seq[m]
                    if m < 2*length:
                        continue
                    late = [j for j in range(length+1, m+1) if seq[j] == 2]
                    formula = -3**(m-2*length)*norm(row, head, 3**length)
                    formula -= 4*sum(2*j <= m for j in late)
                    formula -= 4*sum(seq[j] for j in range(length+1) for i in late if i+j <= m)
                    formula -= 2*b*sum(3**(m-i) for i in late)
                    mass = sum(a*e*3**(2*m-i-j) for i,a in enumerate(seq[1:m+1], 1)
                               for j,e in enumerate(seq[1:m+1], 1) if i+j > m)
                    h = 3**m
                    quotient, rem = divmod(mass-norm(row, p, h), h)
                    check(rem == 0 and quotient % 8 == formula % 8, "unwrapped carry class")
                    total += 1
    return total


def main():
    audit(Path(__file__).read_bytes())
    for mutation in ("v=1.5", "v=2j", "v=a/b", "assert a", "float(1)", "complex(2)"):
        try:
            audit(mutation)
        except ValueError:
            continue
        raise ValueError("mutation accepted")
    for i, row in enumerate(ROWS):
        root_checks(i, row)
    check(binary_constant(2, 1) == F(8, 7), "base four")
    check(binary_constant(3, 2) == F(12, 13), "base eight")
    check(2*(F(8, 7)-1) > 2*F(1, 12)*F(8, 5)+F(1, 144), "strict improvement")
    check(ternary_constant(1, 3) == F(27, 34) and ternary_constant(4, 1) == F(6, 5),
          "base nine carry charge")
    for v, old in ((1, F(1, 96)), (2, F(7, 48))):
        check(4+32*old-14*old**2 < F(13*v, 3), "strict mod-three improvement")
    print("carry classes", carry_formula(), "cover tests", block_pair_audit(), "base4", binary_constant(2, 1),
          "base8", binary_constant(3, 2), "base9", ternary_constant(1, 3),
          ternary_constant(4, 1), F(3, 2), "AST mutations", 6)


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
