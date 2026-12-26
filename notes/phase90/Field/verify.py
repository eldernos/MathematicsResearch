"""Finite certificate. Only the first block and specified prefix/schedule are actual."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil, floor
from pathlib import Path
from types import SimpleNamespace
import runpy

G = SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name("guard.py"))))


def check(ok, what):
    if not ok:
        raise ValueError(what)


def brute(lo, hi, cap):
    return {F(p, q) for q in range(1, cap+1)
            for p in range(ceil(q*lo), floor(q*hi)+1)}


def verify_grid(result):
    cap = result.cap
    z = result.threat
    check(brute(*result.enlarged, cap) == (set() if z is None else {z}), "threat")
    lo, hi = result.images[result.choice]
    check(not brute(lo-result.margin, hi+result.margin, cap), "strict guard")


def actual():
    # r=1, no b with 2 <= b <= r. Every child score is the empty sum.
    greedy = min(permutations(range(3)))
    d = G.guard(G.decode(5), {0: F(2, 3)}, 3, 3)
    verify_grid(d)
    check((d.certificate.axis, d.certificate.c, d.certificate.C) ==
          (0, 1, F(37, 36)), "partial bounds")
    check((d.cap, d.margin, d.threat) == (3, F(1, 162), F(1, 2)), "actual threat")
    check(d.enlarged == (F(571, 1296), F(661, 1296)), "parent")
    chosen = d.candidates[d.choice]
    check(chosen == (2, 0, 1) and greedy == (0, 1, 2), "permutations")

    # Independent direct evaluation on even the larger tail square, by monotonicity.
    def bounds(perm):
        slots = (F(2, 81), F(2, 1215), F(2, 15309))
        x, y = F(2, 3)+slots[perm.index(0)], slots[perm.index(1)]
        u = F(1, 78732)
        return x*(1+y)-F(31, 162), (x+u)*(1+y+u)-F(31, 162)

    for perm in (greedy, d.candidates[0]):
        lo, hi = bounds(perm)
        check(d.threat-d.margin < lo <= hi < d.threat+d.margin, "lost margin")
    lo, hi = bounds(chosen)
    check(hi < d.threat-d.margin and not brute(lo-d.margin, hi+d.margin, 3),
          "independent enclosure")
    print("actual m=3 greedy=012 guarded=201 cap=3 threat=1/2 margin=1/162")
    print(f"greedy upper error={bounds(greedy)[1]-d.threat} guarded gap>={d.threat-hi}")

    # No later score is simulated. The r=216 width is two. Its first three
    # mesh indices address labels 0 and 1 with no spare, hence no replacement.
    check([G.offer(216, 2, j)[1] for j in range(3)] == [0, 1, 0], "early mesh")
    for i in range(6):
        check(G.guard(G.decode(i), {}, 3**216, 2) is None, "no spare")
    joins = 0
    for r, w, wn in [(216, 2, 2), (728, 2, 3), (729, 3, 3), (1727, 3, 4)]:
        here = [G.offer(r, w, j) for j in range(r)]
        after = [G.offer(r+1, wn, j) for j in range(r+1)]
        check(all(a[0] < b[0] for a, b in zip(here, here[1:] + after[:1])), "order")
        for i in range(6):
            seq = [m for m, k in here if k == i] + [next(m for m, k in after if k == i)]
            check(all(r*(b-a) <= 6*2**(i+1)*a for a, b in zip(seq, seq[1:])), "spacing")
            joins += 1
    print(f"actual mesh indices 0..5 checked at {joins} shell joins (including width changes)")


def toy():
    m = 9
    u = G.tail(m)
    x = F(1, 3)
    close = {0: x, 1: x+u/2}
    check(G.guard(G.decode(3), close, m, 3) is None, "critical diagonal")
    check(G.guard(G.decode(3), {0: x, 1: x+2*u}, m, 3) is None, "poor comparison")
    for m in (9, 19, 39):
        u = G.tail(m)
        d = G.guard(G.decode(3), {0: x, 1: x+3*u}, m, 3)
        check((d.certificate.c, d.certificate.C, d.certificate.sign) == (4*u, 8*u, -1),
              "shrinking gradient")
        if m == 9:
            verify_grid(d)
    # A zero-containing partial does not veto another axis. Third label fixed.
    pair = ({(0,): 1, (1, 1): 1, (2,): -1}, G.ONE)
    d = G.guard(pair, {0: x, 2: x}, 5, 4)
    verify_grid(d)
    check(d.threat == 0 and d.candidates == ((0, 3, 1, 2), (3, 0, 1, 2)), "third axis")
    check(G.guard(pair, {}, 5, 2) is None, "unborn")
    future = ({(0, 7): 1}, G.ONE)
    check(G.guard(future, {0: x}, 9, 4) is None, "unborn despite spare")
    # A large derivative can empty the denominator range completely.
    steep = G.guard(G.decode(2), {0: x, 1: F(2, 15309)}, 9, 3)
    check(steep.cap == 0 and steep.threat is None and steep.choice == 0, "zero cap")
    # Right on the pole and then well to one side.
    y = F(2, 15309)
    check(G.guard(G.decode(4), {0: x, 1: y}, 9, 3) is None, "pole")
    check(G.guard(G.decode(4), {0: x, 1: y-G.tail(9)/2}, 9, 3) is None, "inside pole")
    d = G.guard(G.decode(4), {0: x, 1: y+G.weight(9)}, 15, 3)
    check(d.certificate.axis == 1 and d.certificate.sign == -1, "negative partial")
    verify_grid(d)
    print("toy cancellation, shrinking partials, third variable, unborn label and pole passed")

    # Upper image boundary of the first branch touches the forbidden closed band.
    g = G.weight(3)/4
    offset = G.weight(3)+G.weight(7)+G.tail(9)+g
    pair = ({(0,): offset.denominator, (1,): offset.denominator, (): -offset.numerator},
            {(): offset.denominator})
    d = G.guard(pair, {}, 3, 3)
    verify_grid(d)
    check(d.images[0][1] == -g and d.threat == 0 and d.choice == 1, "margin equality")
    check(brute(d.images[0][0]-g, d.images[0][1]+g, d.cap) == {0}, "closed boundary")

    prefix = {0: F(2, 3)}
    saved = G.guard(G.decode(5), prefix, 3, 3).certificate
    count = 0
    for perm in permutations(range(3)):
        s = G.extend(prefix, 3, perm)
        d = G.guard(G.decode(5), s, 9, 3, saved)
        check(d.certificate == saved, "changed bounds")
        verify_grid(d)
        for p, image in zip(d.candidates, d.images):
            t = G.extend(s, 9, p)
            for dx, dy in [(0, 0), (G.tail(15), 0), (0, G.tail(15))]:
                y = (t[0]+dx)*(1+t[1]+dy)-F(31, 162)
                check(image[0] <= y <= image[1], "simplex vertex")
                count += 1
    print(f"toy exact margin rejected, saved bounds checked at {count} descendant vertices")


def syntax():
    # Encode one pair independently as unary lists of term counts, coefficients,
    # degrees and labels. The two product terms cancel on permuting the variables.
    def parse(*ks):
        return G.decode(5 + int("1" + "".join("1"*k+"0" for k in ks), 2))

    check(parse(1, 2, 2, 1, 0, 1, 2, 0) == G.decode(1), "product code")
    check(parse(1, 2, 2, 7, 3, 1, 2, 0) == ({(3, 7): 1}, G.ONE), "large labels")
    zero = parse(2, 2, 2, 0, 1, 1, 2, 1, 0, 1, 2, 0)
    check(zero == ({}, G.ONE), "zero after collection")
    for i in (6, 7, 8, 13):
        check(G.decode(i) is None, "malformed unary code")
    check(parse(0, 0, 0) is None, "extra bits")
    for pair in (None, zero, parse(0, 0), (G.ONE, {}), ({(): 2}, G.ONE),
                 ({(0, 1): -3}, {(0, 1): 2})):
        check(G.guard(pair, {0: F(1, 4), 1: F(1, 4)}, 9, 3) is None, "invalid/constant")
    print("toy syntax, constants, zero polynomials and malformed codes passed")


def fractions():
    ends = sorted({F(p, q) for p, q in product(range(-9, 10), range(1, 9))})
    count = 0
    for lo, hi in combinations_with_replacement(ends, 2):
        z = G.simplest(lo, hi)
        values = brute(lo, hi, 8)
        check(z in values and z.denominator == min(v.denominator for v in values), "CF")
        count += 1
    print(f"toy minimum denominators matched enumeration on {count} closed intervals")


if __name__ == "__main__":
    actual()
    toy()
    syntax()
    fractions()
