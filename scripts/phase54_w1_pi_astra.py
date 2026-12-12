"""Exact replay for linked BBP rows, square origins and radix multiplication."""

import ast
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit():
    banned = ("float", "complex")
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        require(not isinstance(node, (ast.Assert, ast.Div)), "optional or inexact operation")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in banned, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in banned, "inexact constructor")
        if isinstance(node, ast.Attribute):
            require(node.attr not in banned, "inexact attribute")
        if isinstance(node, ast.alias):
            require(node.name not in banned, "inexact import")


def floor(x):
    return x.numerator // x.denominator


def powers16(q):
    terms = [1]
    a = 16 % q
    while a != 1:
        terms.append(a)
        a = 16 * a % q
    return terms


def centers(q, phases):
    for phase in phases:
        for j in range(1, q):
            den = 2 * j * q
            for ell in range(2 * j):
                num = (q * ell + phase * j * j) % den
                yield phase, j, ell, num, den


def first_distinct(num, den, target):
    seen = set()
    letters = set()
    while num not in seen:
        seen.add(num)
        d, num = divmod(4 * num, den)
        letters.add(d)
        if len(letters) >= target:
            return len(seen)
    return None


def threshold(q, phases, target):
    last = 0
    for _, _, _, num, den in centers(q, phases):
        depth = first_distinct(num, den, target)
        if depth is None:
            return None
        last = max(last, depth)
    return last


def unrank_word(rank, digits, depth):
    """Extend the lexicographic list periodically to handle the circle seam."""
    wrap, rank = divmod(rank, len(digits) ** depth)
    value = wrap * 4**depth
    for i in range(depth):
        rank, index = divmod(rank, len(digits))
        value += digits[index] * 4**i
    return value


def neighbors(cell, digits, depth):
    """Return bordering good endpoints or None inside a good cell."""
    rank = 0
    for i in reversed(range(depth)):
        digit = (cell >> (2 * i)) % 4
        rank += sum(d < digit for d in digits) * len(digits) ** i
        if digit not in digits:
            break
    else:
        return None
    return unrank_word(rank - 1, digits, depth) + 1, unrank_word(rank, digits, depth)


def margin(q, phases, depth, cap):
    grid = 4**depth
    best = q * grid
    masks = tuple(combinations(range(4), cap))
    for _, _, _, num, den in centers(q, phases):
        scaled = num * grid
        for digits in masks:
            pair = neighbors(scaled // den, digits, depth)
            if pair is None:
                return 0
            left, right = pair
            distance = min(scaled - den * left, den * right - scaled)
            best = min(best, distance)
    return best


def single_margin(q, phase, j, depth, digits):
    grid = 4**depth
    den = 2*j*q
    distances = []
    for ell in range(2*j):
        scaled = ((q*ell + phase*j*j) % den)*grid
        pair = neighbors(scaled//den, digits, depth)
        if pair is None:
            return F(0)
        left, right = pair
        distances.append(min(scaled-den*left, den*right-scaled))
    return F(min(distances), q*grid)


def check_selectors():
    for depth in range(1, 5):
        grid = 4**depth
        for cap in (2, 3):
            for digits in combinations(range(4), cap):
                allowed = [w for w in range(grid) if all(
                    (w >> (2*i)) % 4 in digits for i in range(depth))]
                for cell in range(grid):
                    expected = None
                    if cell not in allowed:
                        left = max((w for w in allowed if w < cell), default=allowed[-1]-grid)
                        right = min((w for w in allowed if w > cell), default=allowed[0]+grid)
                        expected = left + 1, right
                    require(neighbors(cell, digits, depth) == expected, "circle neighbor")
    for target, first_q in ((3, 11), (4, 23)):
        for q in range(3, first_q, 2):
            require(threshold(q, [1], target) is None, "smaller odd cofactor")
    for q, local, target, depth, numerator in (
        (11, False, 3, 8, 10), (23, True, 3, 10, 512),
        (23, False, 3, 11, 1132), (23, False, 4, 28, 262),
    ):
        phases = [1] if local else powers16(q)
        require(threshold(q, phases, target) == depth, "first sufficient prefix")
        aligned = depth + depth % 2
        require(margin(q, phases, aligned, target-1) == numerator, "sharp strip width")
        print(f"q={q} phases={len(phases)} distinct={target} places={depth} "
              f"hex={aligned//2} margin={numerator}/{q * 4**aligned}")


def check_three_survivors():
    # At the optimum the phases at labels 0 and b coincide. Vary the
    # remaining slope over all b possibilities and compare to the determinant.
    for q in range(3,24,2):
        best = {}
        for r in powers16(q):
            distances = []
            for b in range(2,q):
                for a in range(1,b):
                    g = gcd(a,b)
                    d = (r*a*b*(b-a)//g) % q
                    delta = F(g*min(d,q-d), b*q)
                    residuals = [(q*a*k-r*a*b*(b-a)) % (q*b) for k in range(b)]
                    direct = min(min(t,q*b-t) for t in residuals)
                    require(delta == F(direct,q*b), "primitive triple threshold")
                    distances.append(delta)
            best[r] = min(distances)
        prime = all(q % i for i in range(2,isqrt(q)+1))
        require((min(best.values()) > 0) == prime, "prime versus composite")
        if q == 11:
            require(best[1] == min(best.values()) == F(1,110), "11 triple threshold")
        if q == 23:
            require(best[1] == F(1,483) and min(best.values()) == F(1,506),
                    "23 triple threshold")
    print("three-survivor sharp widths: q=11 1/110; q=23 local 1/483, all phases 1/506")


def bbp(j):
    return F(120*j*j+151*j+47, (8*j+1)*(2*j+1)*(8*j+5)*(4*j+3))


def euler(j):
    return F(2, 4*j+1) + F(1, 2*j+1) + F(1, 4*j+3)


def square_bounds(s):
    # Ascending coefficients of (T_s(7)-T_s(8z-1))/(1-z).
    prior, current = [], [8]
    before, t = 1, 7
    for _ in range(1, s):
        nxt = [16*t] + [0]*len(current)
        for i, a in enumerate(current):
            nxt[i] -= 2*a
            nxt[i+1] += 16*a
        for i, a in enumerate(prior):
            nxt[i] -= a
        prior, current = current, nxt
        before, t = t, 14*t-before
    integral = sum(F(18*a, j*j*comb(2*j, j)) for j, a in enumerate(current, 1))
    return F(integral, t+1), F(integral, t-1)


def check_native():
    s, last = 140, 40
    lo, hi = square_bounds(s)
    raw = sum(F(18, j*j*comb(2*j, j)) for j in range(1, 301))
    raw_tail = F(24, 301**2 * comb(602, 301))
    require(lo < raw < raw + raw_tail < hi, "independent raw square")
    # Common lifted BBP bounds. Every a_j is positive and smaller than four.
    low = sum(F(bbp(j), 16**j) for j in range(160))
    high = low + F(5, 16**160)
    require(lo < low*low < high*high < hi, "common square and BBP enclosure")
    e_bbp = e_euler = 1
    both = {}
    tested = accepted = 0
    for n in range(last+1):
        k = 16**n
        e_bbp = lcm(e_bbp, bbp(n).denominator)
        for j in range(max(0, 2*n-1), 2*n+1):
            e_euler = lcm(e_euler, euler(j).denominator)
        for q in (11, 23):
            if gcd(e_bbp, e_euler) % q == 0:
                both.setdefault(q, n)
        # Euler's alternating base-four row independently pins the same word.
        end = 2*(n+14)+12
        e_hi = sum(F((-1)**j*euler(j), 4**j) for j in range(end+1))
        e_lo = e_hi - F(euler(end+1), 4**(end+1))
        scale = k*16**14
        rank = floor(scale*low)
        require(scale*high <= rank+1 and floor(scale*e_lo) == rank
                and scale*e_hi <= rank+1, "native Euler and BBP words")
        require(isqrt(floor(scale*scale*lo)) == rank
                and scale*scale*hi <= (rank+1)**2, "square word")
        for q in (11, 23):
            if q not in both:
                continue
            for h in sorted({1, 16**(n//2), k}):
                D = k*h*q
                t = 8 if q == 11 else 28
                eps = F(10 if q == 11 else 262, q*4**t)
                require(D*(hi-lo) <= eps, "square depth")
                for j in range(q):
                    u = F(j, h*q)
                    # The interval for D*((pi+u)^2-v0), v0 in (lo,hi).
                    bot = D*((low+u)**2-hi)
                    top = D*((high+u)**2-lo)
                    admissible = floor(bot)+1 < top
                    if j == 0:
                        require(admissible and bot < 0 < top, "true anchor")
                    elif admissible:
                        # Certify actual feasibility, not just overlapping outer bounds.
                        v = F(floor(bot)+1, D)
                        require(lo < (low+u)**2-v <= (high+u)**2-v < hi, "ambiguous square")
                        word = floor(4**t*k*(low+u))
                        require(4**t*k*(high+u) <= word+1, "translate word")
                        alphabet = {(word >> (2*i)) % 4 for i in range(t)}
                        require(len(alphabet) >= (3 if q == 11 else 4), "square survivor")
                        accepted += 1
                    # Verify the scaling identity without assuming pi rational.
                    phase = (k*(low+u)) % 1
                    require((D*(2*u*low+u*u)-2*j*phase+F((k//h)*j*j,q)) % 1 == 0,
                            "square carry and phase")
                    tested += 1
    require(both == {11: 2, 23: 5}, "common odd factors")
    # A first-row avoiding digit and a feasible nonzero square origin for
    # the SAME real, followed by an escape forced by the strip width alone.
    for n, h, j, s0, digits, best, expected_word, numerator in (
        (9, 1, 8, 13, (2,3), F(6823,22528), 0xe5d3, 3854040062458),
        (14, 16**14, 8, 33, (0,2), F(6823,45056), 0x8d41, 3622009729038561427),
    ):
        k, q = 16**n, 11
        D, u = k*h*q, F(j,h*q)
        L, U = square_bounds(s0)
        square_origin = F(numerator,D)
        require(L < (low+u)**2-square_origin <= (high+u)**2-square_origin < U,
                "actual nonzero completion and square")
        require(single_margin(q,(k//h)%q,j,8,digits) == best
                and D*(U-L) <= best, "mask-specific arithmetic exclusion")
        scale = k*16**4
        prefix = floor(scale*(low+u))
        require(scale*(high+u) <= prefix+1 and prefix % 16**4 == expected_word, "linked word")
        require(set(divmod(expected_word//16**3,4)) == set(digits), "first-row avoidance")
        require(any((expected_word >> (2*i)) % 4 not in digits for i in range(8)),
                "linked escape")
    for q0 in (3,7,11,15,23,33):
        for q1 in (5,7,11,21,23,33):
            for gap in (0,1,3):
                fixed = {F(j,q0) for j in range(q0) if (16**gap*j*q1) % q0 == 0}
                common = gcd(q0,q1)
                require(fixed == {F(j,common) for j in range(common)}, "linked congruences")
    print(f"BBP/Euler/square words={last+1} hex=14 moments={s} "
          f"origin_tests={tested} feasible_nonzero={accepted}")
    print("feasible first-row avoiders: n=9 fixed E5D3; n=14 local 8D41")


def carry_graph(b, c, source, target):
    return [[(b*h+e-c*d, d, e) for d in source for e in target
             if 0 <= b*h+e-c*d < c] for h in range(c)]


def reachability(graph):
    reachable = []
    for root in range(len(graph)):
        seen = {root}
        queue = [root]
        while queue:
            for w, _, _ in graph[queue.pop()]:
                if w not in seen:
                    seen.add(w)
                    queue.append(w)
        reachable.append(seen)
    return reachable


def component_test(graph):
    # A labelled edge is internal precisely when the destination can return.
    reachable = reachability(graph)
    counts = [sum(h in reachable[w] for w, _, _ in row) for h, row in enumerate(graph)]
    return max(counts)


def check_images():
    cases = ((4,9), (5,11), (6,11), (8,11), (9,11), (10,17), (12,17))
    for b, first in cases:
        masks = tuple(combinations(range(b), 2))
        for c in range(1, first+1):
            rigid = all(component_test(carry_graph(b,c,s,t)) <= 1 for s in masks for t in masks)
            require(rigid == (c == first), "least multiplier")
        print(f"base={b} least_multiplier={first} alphabet_pairs={len(masks)**2}")
    # Geometric implementation checks each labelled edge including endpoints.
    for c in range(1, 10):
        for h in range(c):
            real = set()
            for j in range(4):
                u = F(4*h+j, 4*c)
                real.add((floor(c*((4*u) % 1)), floor(4*u), floor(4*((c*u) % 1))))
            require(real == set(carry_graph(4,c,range(4),range(4))[h]), "carry coding")
    heights = []
    for s in combinations(range(4),2):
        for t in combinations(range(4),2):
            graph = carry_graph(4,9,s,t)
            reach = reachability(graph)
            reps = []
            for v,row in enumerate(graph):
                if any(v in reach[w] for w,_,_ in row):
                    if not any(v in reach[u] and u in reach[v] for u in reps):
                        reps.append(v)
            require(not any(v in reach[u] and w in reach[v] for u in reps
                            for v in reps for w in reps if len({u,v,w}) == 3), "three cycles")
            pair = any(v in reach[u] for u in reps for v in reps if u != v)
            heights.append(2 if pair else int(bool(reps)))
    require(tuple(heights.count(i) for i in range(3)) == (1,32,3), "cycle chain heights")
    print("base=4 multiplier=9 cycle-chain heights 0,1,2: 1,32,3")


def walsh(j, symbol):
    if j == 1:
        return 1-2*symbol
    return 1 if symbol in (0,3) else -1


def check_contrasts():
    for j, sign, num, den, span in ((1,1,1,1,3), (1,-1,1,1,3),
                                    (2,1,8,9,30), (2,-1,2,1,0)):
        radix = 2**j
        bins = 9*radix
        weight = [sign*(walsh(j,h//9)-walsh(j,h%radix)) for h in range(bins)]
        pot = [0]*bins
        for _ in range(bins):
            for h in range(bins):
                for bit in (0,1):
                    w = (2*h+bit) % bins
                    pot[w] = max(pot[w], pot[h]+den*weight[h]-num)
        require(max(pot)-min(pot) == span, "potential span")
        require(all(den*weight[h]-num <= pot[(2*h+e)%bins]-pot[h]
                    for h in range(bins) for e in (0,1)), "signed edge")
        if j == 2 or sign == -1:
            a, m, period = (19,511,9) if j == 2 and sign == 1 else (1,3,2)
            samples = [(a*2**i) % m for i in range(period)]
            diff = sum(sign*(walsh(j,radix*r//m)-walsh(j,radix*((9*r)%m)//m))
                       for r in samples)
            require(den*diff == num*period, "periodic sharpness")
    print("binary contrast A1 both bounds=1 span=3; A2 bounds=-2,8/9 spans=0,30/9")


def check_transition_polygon():
    edges = [(h,(2*h+e)%36) for h in range(36) for e in (0,1)]
    facets = ((3,1,3,1,3), (9,7,12,1,15), (-1,1,4,9,15),
              (-13,11,4,1,21), (-3,1,0,1,3))
    vertices = ((0,1,1,F(0),F(0)), (1,3,2,F(1),F(0)),
                (3,17,8,F(3,4),F(3,4)), (1,27,18,F(5,9),F(1)),
                (19,511,9,F(4,9),F(8,9)), (1,33,10,F(1,5),F(3,5)))
    for a,b,p,q,span in facets:
        weights = [q*(a*(h//9 in (1,2))+b*(h%4 in (1,2)))-p for h in range(36)]
        pot = [0]*36
        for _ in range(36):
            for h,w in edges:
                pot[w] = max(pot[w], pot[h]+weights[h])
        require(max(pot)-min(pot) == span and all(weights[h] <= pot[w]-pot[h]
                for h,w in edges), "transition facet")
        tight = [(x,y) for *_,x,y in vertices if q*(a*x+b*y) == p]
        require(len(tight) == 2, "facet endpoints")
    for r,m,period,x,y in vertices:
        require(r*2**period % m == r % m, "period closure")
        means = []
        for c in (1,9):
            bits = [(2*((c*r*2**i)%m))//m for i in range(period)]
            changes = sum(z != bits[(i+1)%period] for i,z in enumerate(bits))
            means.append(F(changes,period))
        require(means == [x,y], "actual polygon vertex")
    print("transition polygon: 6 attained vertices, 5 upper facets, 360 directed-edge checks")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit()
    check_selectors()
    check_three_survivors()
    check_native()
    check_images()
    check_contrasts()
    check_transition_polygon()
