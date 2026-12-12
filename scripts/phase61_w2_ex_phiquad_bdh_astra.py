"""Exact Wave II exit, reflected carry and signed Euler edge certificates."""

import ast
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit(source):
    forbidden = {"float", "complex", "__float__", "__complex__", "__truediv__",
                 "truediv", "pow", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            return False
        if isinstance(node, ast.Name) and node.id in forbidden:
            return False
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            return False
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                return False
    return True


BANDS = ((345, 419), (669, 709), (172, 212))
MARKED = {(2, "2H-"), (3, "4L-"), (4, "2L-")}
SCALE = 10**9
SQ5 = isqrt(5*SCALE*SCALE)


def cylinder_misses(word, depth):
    """Closed phase cylinder at n>=12. At each offset use only outward bounds."""
    den = 3**depth
    digits = [(word // 3**k) % 3 for k in reversed(range(depth))]
    if set(digits) != {0, 1, 2}:
        return False
    for i in range(5):
        width = den // 3**i
        l = word % width
        h = l+1
        c = (2*l)//width
        if (2*h)//width != c:
            return False
        qmin = 3**(12+i)

        def residue_bounds(low, high, factor):
            upper = Fraction(factor*(SQ5+1)*high, SCALE*width)
            lower = (Fraction(factor*SQ5*low, SCALE*width)
                     - Fraction(high*high, qmin*width*width))
            branch = upper.numerator//upper.denominator+1
            return branch, branch-upper, branch-lower

        _, rl, rh = residue_bounds(l, h, 1)
        j, tl, th = residue_bounds(2*l-c*width, 2*h-c*width, 2)
        if not (0 < rl <= rh < 1 and Fraction(1, 20000) < tl <= th < 1):
            return False
        if any(1000*rl <= b and 1000*rh >= a for a, b in BANDS):
            return False
        if (j-c) % 2 == 0 and 81*th >= 4 and 2*tl <= 1:
            return False
        if i == 0 and not (j == 1 and c == 0 and 10*h < width
                           and 81*tl > 4 and 2*th < 1):
            return False
        if i == 1 and not (j == 3 and 2*tl > 1):
            return False
    return True


def consecutive_positions(flags):
    start = None
    for i, flag in enumerate([*flags, False]):
        if flag and start is None:
            start = i
        if not flag and start is not None:
            yield start, i-1
            start = None


def return_arc(w, p, scale):
    check(w > 0, "positive return word")
    # The irrational scaled value is strictly above its integer floor.
    unit = 600*scale
    residue = (isqrt(5*(unit*w)**2)+600*(p*p % scale)) % unit
    return 475*scale <= residue < 500*scale+6


def ternary():
    last, depth = 4096, 10
    top = last+depth+5
    q = 3**top
    s = isqrt(5*q*q)
    p = (s+q)//2
    rows = []
    for _ in range(top+1):
        f, e = q*q+p*q-p*p, 5*q*q-s*s
        c = s-2*p+q
        check(c in (0, 1) and 0 < f < 2*p-q+1 and 0 < e < 2*s+1, "root brackets")
        r, t = p*p % q, s*s % q
        j = (e+t)//q
        zone = "L" if 81*t < 4*q else "H" if 2*t > q else "EO"[t % 2]
        target = zone == "E" or 20000*t <= q or any(a*q < 1000*r < b*q for a, b in BANDS)
        rows.append((p, s, f, e, j, zone, target, c))
        q, p, s = q//3, p//3, s//3
    rows.reverse()
    groups = list(consecutive_positions([n >= 4 and row[5] == "O"
                                         for n, row in enumerate(rows[:last+1])]))
    digits = [rows[n+1][0]-3*rows[n][0] for n in range(top)]
    signed, missed, firsts = Counter(), Counter(), Counter()
    positive, tiled_returns, marked, hits = [], [], 0, []
    den = 3**depth
    # All eligible branch-1 phases start in [0,1/10), with both endpoints checked.
    cylinders = {w for w in range(den//10+1) if cylinder_misses(w, depth)}
    for i, (a, n) in enumerate(groups):
        p, s, f, e, j, _, _, c = rows[n]
        pp, ss, _, _, dest, zone, _, cp = rows[n+1]
        q = 3**n
        check(zone != "O", "censored group")
        x = 10*p+(1, 7, 3, 9)[j-1]
        k = x*x-10*q*x-100*q*q
        check(k and ss-3*s == 2*(pp-3*p)+cp-3*c, "signed exit")
        label = str(dest)+zone+("+" if k > 0 else "-")
        key = j, label
        signed[key] += 1
        step = next((d for d in range(1, 5) if rows[n+d][6]), 0)
        firsts[step] += 1
        if step == 0:
            missed[key] += 1
            marked += int(key in MARKED or (key == (3, "5H-") and n > a))
        if key == (1, "3H+"):
            if positive and positive[-1][0] == i-1:
                m = positive[-1][1]
                block = digits[m:n]
                if all(rows[v][5] in ("L", "H") for v in range(m+1, a)) and 1 not in block:
                    b = 3**(n-m)
                    pm, sm, fm, em, *_, cm = rows[m]
                    w, v = p-b*pm, s-b*sm
                    check(v == 2*w+c-b*cm and f == b*b*fm+b*(3**m-2*pm)*w-w*w
                          and e == b*b*em-2*b*sm*v-v*v, "genuine two-cut identities")
                    tiled_returns.append((m, n))
            positive.append((i, n))
            w = rows[n+depth][0]-den*p
            if n >= 12 and w in cylinders:
                check(step == 0 and not rows[n][6], "enclosed phase hit")
                hits.append(n)
    check(sorted(firsts.items()) == [(0, 189), (1, 212), (2, 72), (3, 62), (4, 48)]
          and len(groups) == 583 and len(signed) == 12, "old run ledger")
    lengths = [(a, b+1) for a, b in consecutive_positions([d != 1 for d in digits[:last+1]])
               if b+1-a >= 8]
    pts = sorted({v for pair in lengths for v in pair if v <= last})
    maxima, pairs = [0]*4, 0
    check(all(4*(min(b, last)-a) < min(b, last) for a, b in lengths), "interior cut range")
    for n in pts:
        for m in pts:
            if n <= 4*(n-m) <= 3*n:
                fm, em = rows[m][2:4]
                fn, en = rows[n][2:4]
                values = [gcd(fm,fn), gcd(em,en), gcd(fm,en), gcd(em,fn)]
                maxima = list(map(max, maxima, values))
                pairs += 1
    check(len(lengths) == 57 and pairs == 3585 and maxima == [59049,14580,190269,59049],
          "gcd population")
    positive_set = {n for _, n in positive}
    for n in range(4, last+1):
        q = 3**n
        f = rows[n][2]
        check((6*f > q and 24*f < 5*q) == (n in positive_set), "one-norm exit gate")
    near_double = Counter()
    for m in sorted(positive_set):
        for lag in range(7):
            n = 2*m-lag
            if n in positive_set and n > m:
                p = rows[m][0]
                w = rows[n][0]-3**(n-m)*p
                check(return_arc(w,p,3**lag), "positive-return irrational arc")
                near_double[lag] += 1
    check(len(cylinders) == 247 and len(hits) == 13 and tiled_returns == [(738,741)]
          and marked == 16 and missed[1,"3H+"] == 18, "branch-1 intersections")
    bound = Fraction(579024,10**6)+Fraction(4,6561)+Fraction(len(cylinders),den)
    check(583816 < 10**6*bound < 583817, "disjoint cylinder gain")
    print("signed exits total/missed", " ".join(f"{j}>{s}:{signed[j,s]}/{missed[j,s]}"
          for j, s in sorted(signed)))
    print("missed marked", marked, "adjacent positive exits with outer-only bridge",
          len(tiled_returns), "first", tiled_returns[0])
    print("new depth", depth, "cylinders", len(cylinders), "first numerator", min(cylinders),
          "genuine sources", len(hits), "first", hits[0], "gcd pairs", pairs)
    print("near-doubling positive pairs, lag 0..6", *(near_double[j] for j in range(7)))
    for m in (5850,10452,12611):
        q = 3**m
        p = (q+isqrt(5*q*q))//2
        qq = q*q
        pp = (qq+isqrt(5*qq*qq))//2
        for scale, floor in ((q,p), (qq,pp)):
            f = scale*scale+floor*scale-floor*floor
            check(scale < 6*f and 24*f < 5*scale, "selected double-cut exit")
        w = pp-q*p
        check(return_arc(w,p,1) and isqrt(5*w*w)+1 == q*q+p*q-p*p,
              "irrational rounding at exact doubling")
    print("exact doubling source cuts", 5850, 10452, 12611)


def return_words():
    # A and B each contain one 002 token. Move one B between equal-length slots.
    radix, a, b = 243, int("02002", 3), int("00202", 3)
    cases = 0
    for mod in range(1, 129):
        coprime = mod
        padding = 0
        while coprime % 3 == 0:
            coprime //= 3
            padding += 1
        k = 1
        while (radix**k) % coprime != 1 % coprime:
            k += 1
        left = [b, a]+[a]*(k-1)+[b]+[a]*padding
        right = [b, b]+[a]*(k-1)+[a]+[a]*padding
        def block_value(block):
            value = 0
            for digit in block:
                value = radix*value+digit
            return value
        u, v = block_value(left), block_value(right)
        check(u-v == (a-b)*(radix**k-1)*radix**padding and (u-v) % mod == 0
              and u != v, "common return residue")
        cases += 1
    # At cuts 40 and 80 prescribe B; the intervening word is B then seven free blocks.
    words = [b]
    for _ in range(7):
        words = [radix*w+digit for w in words for digit in (a,b)]
    kept = sum(return_arc(w,0,1) for w in words)
    check(0 < kept < len(words), "both outcomes on positive-return words")
    print("equal-residue renewal pairs", cases, "model arc pass/reject", kept, len(words)-kept)


def quadratic(h, c):
    end, limit = 32768+96, 32768
    disc = h*h-4*c
    head = ((h << end)-isqrt(disc << (2*end))-1)//2
    bits = [0]+[(head >> (end-j)) & 1 for j in range(1, end+1)]
    points = [j for j in range(1, end+1) if bits[j]]
    check(points[-2] > limit+24, "successor and pair guards")
    stride = 2
    check(len(points) < (1 << (8*stride)), "carry-free convolution")
    packed = bytearray(stride*(end+1))
    for j in points:
        packed[stride*j] = 1
    square = (int.from_bytes(packed, "little")**2).to_bytes(stride*(2*end+1), "little")
    r = [int.from_bytes(square[stride*j:stride*(j+1)], "little") for j in range(end+1)]
    for s in [*range(120), limit//2, limit, limit+1]:
        check(r[s] == sum(bits[j]*bits[s-j] for j in range(1, s)), "ordered pairs")
    carry, prev = [-c], [0]
    for j in range(1, end+1):
        carry.append(2*carry[-1]+h*bits[j]-r[j])
        prev.append(j if r[j] else prev[-1])
    for cut in (16384, limit):
        screened = isolated = total = passed = 0
        reconstructed = {i for i in range(points[0]) if carry[i] == 0}
        phi4 = min(points[0], cut+1)
        for count, (p, R, V) in enumerate(zip(points, points[1:], points[2:]), 1):
            if p > cut:
                break
            phi4 += max(0, min(R,cut+1)-max(p,prev[max(0,R-4)]))
            if R-p >= 3:
                screened += 1
                basic = (count-1).bit_length()
                score = r[R]+2*r[R-1]+4*r[R-2]
                coarse = score
                for j in range(1, basic+4):
                    s = R+j
                    # Remove every ordered pair with at least one index >= R.
                    fresh = sum(bits[a]*bits[s-a]*(1 if s-a >= R else 2)
                                for a in range(R, s))
                    old = r[s]-fresh
                    check(0 <= old <= count, "old column")
                    score = 2*score+old
                    if j == basic:
                        coarse = score
                flag = (1 << basic) < coarse < (7 << basic)
                check(flag == (carry[R-3] == 0), "coarse gate")
                if V-R >= 6:
                    digit = score >> (basic+3)
                    check(digit == 8*carry[R-3]+2, "integer gate")
                    isolated += 1
                length = max(0, min(cut,R-3)-max(p,prev[R-3])+1)
                total += length
                if flag:
                    passed += length
                    reconstructed.update(range(max(p,prev[R-3]), min(cut,R-3)+1))
            reconstructed.update(i for i in range(max(p,R-2),min(cut+1,R)) if carry[i] == 0)
        truth = {i for i in range(cut+1) if carry[i] == 0}
        check(truth == reconstructed == ({1,4,6,9,10} if h == 4 else {5,12,21}),
              "clipped zero positions")
        count = sum(bits[:cut+1])
        expected = {(4,16384): (8155,15344), (4,32768): (16422,30823),
                    (3,16384): (8175,15386), (3,32768): (16350,30769)}
        check((count, phi4) == expected[h,cut], "Hail support and full gap charge")
        for mod in range(2, 33):
            bins = Counter(j % mod for j in points if j <= cut)
            check(len(bins) == mod, "all classes occupied")
            if mod == 11 and cut == 16384:
                tv = Fraction(sum(abs(11*x-count) for x in bins.values()), 22*count)
                check(tv == (Fraction(202,12815) if h == 4 else Fraction(29,3597)), "TV")
        print("H cut support Phi4 screens integer-gates unweighted-B weighted-B J0",
              h, cut, count, phi4, screened, isolated, total, passed, len(truth))


def factorial_interval(start, end):
    if end-start == 1:
        return start, 1
    middle = (start+end)//2
    a, b = factorial_interval(start, middle)
    c, d = factorial_interval(middle, end)
    return a*c, b*c+d


@cache
def threes(n):
    return 3**n


def trits(value, width):
    if width <= 16:
        out = [0]*width
        for i in reversed(range(width)):
            value, out[i] = divmod(value, 3)
        check(value == 0, "fixed-width base three")
        return out
    right = width//2
    hi, lo = divmod(value, threes(right))
    return trits(hi, width-right)+trits(lo, right)


def annulus_thresholds():
    # q_k <= 3^(15u/16) < q_(k+1). Endpoint memberships give eight thresholds.
    endpoints = []
    for j in range(1, 5):
        lo, hi = (8**(j+1)+6)//7, 7*8**j//4
        endpoints += [3*lo-8, 3*hi+2]
    # Last boundary exceeds the largest sampled label and precedes annulus five.
    sentinel = 3*13626
    indices = set(endpoints+[sentinel])
    thresholds = {}
    prev, q = 0, 1
    for k in range(sentinel+1):
        if k in indices:
            power = q**16
            lo, hi = -1, power.bit_length()//15+1
            while hi-lo > 1:
                mid = (lo+hi)//2
                if 3**(15*mid) >= power:
                    hi = mid
                else:
                    lo = mid
            thresholds[k] = hi
        coeff = 2*((k+2)//3) if (k+1) % 3 == 2 else 1
        prev, q = q, coeff*q+prev
    check(thresholds[sentinel] > 131023 and sentinel < 3*((8**6+6)//7)-8, "annulus five")
    return [(thresholds[a], thresholds[b]) for a,b in zip(endpoints[::2], endpoints[1::2])]


def euler():
    depth, width, terms = 131072, 24, 20000
    fact, partial = factorial_interval(1, terms+1)
    power = threes(depth)
    lower = 2*power*(fact+partial)
    head = lower//fact
    check((terms*lower+2*power)//(terms*fact) == head, "floor of scaled 2e")
    digits = trits(head % power, depth)
    unit = threes(width)
    windows = [0]*(depth-width+1)
    val = 0
    for j in reversed(range(depth)):
        val = digits[j]*threes(width-1)+val//3
        if j < len(windows):
            windows[j] = val
    cuts = annulus_thresholds()
    counts = [0]*4
    minimum = unit
    starts, signs, eligible, rejected, matching = [], [], 0, 0, 0
    last_matched = -1
    u = 1932
    while u <= depth-32:
        z = windows[u]
        sign = int(2*z >= unit)
        check(2*(z+1) < unit or 2*z > unit, "unique nearest integer")
        lo, hi = z-sign*unit, z+1-sign*unit
        # gamma=(3/4)*3^(-7u/8) < 1/unit; the literal signed box excludes zero.
        check(7*u >= 8*width and (lo >= 1 or hi <= -1), "ordinary endpoint")
        minimum = min(minimum, max(lo,-hi))
        if starts:
            v = starts[-1]
            w = 0
            for digit in digits[v:u]:
                w = 3*w+digit
            b = threes(u-v)
            oldlo, oldhi, oldsign = signs[-1]
            C = w+sign-b*oldsign
            check(max(lo,b*oldlo-C*unit) <= min(hi,b*oldhi-C*unit), "transported boxes")
            eligible += 1
            # Both exceptional boxes are contained in the closed box [-1,1]/unit.
            left = max(b*oldlo, -b, C*unit+max(lo,-1))
            right = min(b*oldhi, b, C*unit+min(hi,1))
            if left > right:
                rejected += 1
                if eligible-1 > last_matched:
                    matching += 1
                    last_matched = eligible
        starts.append(u)
        signs.append((lo,hi,sign))
        for j, (a,b) in enumerate(cuts):
            counts[j] += int(a <= u < b)
        h = u
        while True:
            check(h <= depth-32, "first-hit guard")
            z = windows[h]
            if unit <= 4*z and 4*(z+1) <= 3*unit:
                break
            check(4*(z+1) <= unit or 4*z >= 3*unit, "ambiguous hit")
            h += 1
        u = h+27
    check((len(starts), starts[128], starts[-1], h) == (4655,5466,131023,131024)
          and counts == [0,0,88,876] and eligible == rejected == 4654 and matching == 2327,
          "Hail prefix and signed-edge budgets")
    print("Euler starts ordinary", len(starts), len(signs), "eligible rejected matching",
          eligible, rejected, matching, "annuli", *counts, "last start/hit", starts[-1], h,
          "minimum lower distance times 3^24", minimum)


def main():
    fixtures = ("x=1.0", "x=2j", "x=a/b", "x/=2", "assert x", "float(x)",
                "complex(x)", "x=builtins.float", "x.__truediv__(2)", "x=2**-1")
    check(audit(Path(__file__).read_bytes()) and all(not audit(s) for s in fixtures), "AST")
    ternary()
    return_words()
    for h, c in ((4, 2), (3, 1)):
        quadratic(h, c)
    euler()
    print("AST rejection fixtures", len(fixtures), "all exact checks passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()
