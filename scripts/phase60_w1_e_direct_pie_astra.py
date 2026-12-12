"""Exact same-row BBP and signed Euler certificates for Phase 60, Wave I."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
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


def factorial_block(a, b):
    # Product and sum of reciprocal partial products with a shared denominator.
    if b == a + 1:
        return a, 1
    mid = (a + b) // 2
    left, left_sum = factorial_block(a, mid)
    right, right_sum = factorial_block(mid, b)
    return left * right, left_sum * right + right_sum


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


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def machin(n):
    scale = 16**(n + 16)
    a, b = atan_interval(5, 2 * (n // 2 + 10), scale)
    c, d = atan_interval(239, 2 * (n // 6 + 10), scale)
    return Fraction(16*a - 4*d, scale), Fraction(16*b - 4*c, scale)


def pi_rows(nmax):
    lo, hi = machin(nmax)
    head = Fraction(0)
    common = 1
    native, machin_word, heads = [], [], []
    for n in range(nmax + 1):
        slot = bbp(n)
        head = 16 * head + slot
        common = lcm(common, slot.denominator)
        check(0 < lo - head < hi - head < Fraction(1, 64*(n+1)**2), "signed tail")
        r, m = nearest(head), nearest(lo)
        check(m == nearest(hi) and m-r in (0, 1), "same-row signed rounding")
        check(r % 16 == rounded_residue(head, slot, common), "full BBP modulus")
        native.append(r)
        machin_word.append(m)
        heads.append(head)
        lo, hi = 16 * lo, 16 * hi
    d, g, x = crossing_identity(native, machin_word)
    counts = Counter(d)
    modal = max(counts[j] for j in range(-7, 8))
    print("pi rows 1..%d: active %d, modal escapes %d, signed +/- %d/%d, crossings %d"
          % (nmax, nmax-counts[0], nmax-modal, sum(v>0 for v in d),
             sum(v<0 for v in d), sum(x[1:])))
    print("signed changes at lags 1,2,4,16:", *(sum(d[n] != d[n-k]
          for n in range(k, nmax)) for k in (1,2,4,16)))
    check(len(d) == len(g) == nmax and all(abs(v) <= 8 for v in d), "native defects")
    return heads


def discrepancy(lo, hi, base, size):
    points = []
    for _ in range(size):
        cut = lo//1
        check(cut == hi//1, "phase floor")
        points.append((lo-cut,hi-cut))
        lo, hi = base*lo, base*hi
    points.sort()
    check(all(a[1] < b[0] for a,b in zip(points,points[1:])), "sorted phase separation")
    lowers = [Fraction(i,size)-b for i,(_,b) in enumerate(points)]
    uppers = [Fraction(i,size)-a for i,(a,_) in enumerate(points)]
    lower = Fraction(1,size) + max(lowers)-min(uppers)
    upper = Fraction(1,size) + max(uppers)-min(lowers)
    bucket = (10**6 * lower)//1
    check(bucket == (10**6 * upper)//1, "discrepancy bin")
    print("pi extreme discrepancy floor in millionths, radix", base, "N", size, ":", bucket)


def crossing_identity(native, machin_word):
    diff = [m-r for m, r in zip(machin_word, native)]
    check(all(v in (0, 1) for v in diff), "crossing orientation")
    d = [v-16*u for u, v in zip(native, native[1:])]
    g = [v-16*u for u, v in zip(machin_word, machin_word[1:])]
    running = [0]
    for j, (a, b) in enumerate(zip(d, g), 1):
        check(a-b == 16*diff[j-1]-diff[j], "signed crossing identity")
        if diff[j-1]:
            check((diff[j], a, b) == (0, 8, -8), "forced next signed defects")
        running.append(running[-1] + a - b)
    cross = 0
    for j in range(1, len(native)):
        cross += diff[j]
        check(running[j] == 15*cross + 16*(diff[0]-diff[j]), "signed prefix surplus")
    return d, g, diff


def translated_rows(heads):
    # Place a translated head just below a half-integer using a lower true tail.
    lo, hi = machin(len(heads)-1)
    fixtures = tight = 0
    for n in (2, 8, 23, 41):
        tail_lo = 16**n * lo - heads[n]
        for k in range(-16, 16):
            shift = k + Fraction(1, 2) - tail_lo * Fraction(1, 2) - heads[n]
            native, real = [], []
            for j in range(4):
                lift = 16**j * shift
                native.append(nearest(heads[n+j] + lift))
                real.append(nearest(16**(n+j)*lo + lift))
                check(real[-1] == nearest(16**(n+j)*hi + lift), "translated anchor")
            _, _, x = crossing_identity(native, real)
            check(x == [1, 0, 0, 0], "isolated nonvacuous crossing")
            raw = sum(m % 16 != 0 for m in real[:2])
            common = sum(m == r and r % 16 != 0 for m,r in zip(real[:2],native[:2]))
            check(raw <= 2 * common, "charged common-active rows")
            tight += int(raw == 2 * common and common > 0)
            fixtures += 1
    print("translated crossing fixtures", fixtures, "attaining factor two", tight)


def sparse_replay(heads, positions, name, amplitude=1):
    lo, hi = machin(len(heads)-1)
    lower = 3 + sum(Fraction(amplitude, 16**p) for p in positions)
    upper = lower + Fraction(2*amplitude, 16**512)
    primes = [p for p in range(2, 429) if all(p % d for d in range(2, isqrt(p)+1))]
    common = control_common = 1
    a, b = 24, 36
    lift = Fraction(0)
    corrections = []
    checks = neg = active = 0
    rounded, exact = [], []
    for n in range(108):
        propagated = 16 * lift
        lift = propagated
        if n == a:
            grid = prod(p for p in primes if b < p <= 3*a)
            scale = 16**n * grid
            z = nearest(scale*(lower-hi))
            check(z == nearest(scale*(upper-lo)) and common % grid == 0, "splice grid")
            lift = Fraction(z, grid)
            corrections.append(lift-propagated)
            a, b = b, 3*b//2
        slot = bbp(n)
        control_slot = slot + lift - propagated
        common = lcm(common, slot.denominator)
        control_common = lcm(control_common, control_slot.denominator)
        check(common == control_common, "same coefficient lcm")
        if n < 24:
            continue
        for p in primes:
            if 3*n < p <= 4*n:
                check(all(c.denominator % p for c in corrections), "slot principal part")
                checks += 1
        head = heads[n] + lift
        r = rounded_residue(head, control_slot, common)
        rounded.append(nearest(head))
        exact.append(nearest(16**n*lower))
        cross = int(amplitude == 8 and n+1 in positions)
        check(r == amplitude*int(n in positions) and exact[-1] == nearest(16**n*upper)
              and rounded[-1]+cross == exact[-1], "same-row sparse rounding")
        check(16**n * lo - head > Fraction(1, 64*(n+1)**2), "unadjusted Machin veto")
        active += int(bool(r))
        neg += int(lift < 0)
    check(len(corrections) == 4 and checks == 943 and neg == 84, "sparse coverage")
    print(name, "rows 24..107: active", active, "unadjusted vetoes", neg, "prime checks", checks)
    if amplitude == 8:
        d,g,x = crossing_identity(rounded,exact)
        common = sum(m == r and r % 16 != 0 for m,r in zip(exact,rounded))
        union = sum(bool(m % 16 or r % 16) for m,r in zip(exact,rounded))
        check(common == sum(x) == 2 and union == 2*common and
              all(a != b or a == 0 for a,b in zip(d,g)), "sharp signed obstruction")
        print("eight-spike control: crossings", sum(x), "common/union", common, union,
              "same-signed nonzero increments 0")


def sparse_cells():
    # One spike per cell. A fixed small test of the conditional spacing argument.
    cells = (range(7, 10), range(11, 15), range(16, 20))
    scale = 16**19
    values = sorted(sum(16**(19-p) for p in choice) for choice in product(*cells))
    check(len(values) == 48 and all(a < b for a,b in zip(values, values[1:])),
          "distinct points on terminal lattice")
    tests = nonempty = 0
    for q in (2**24, 3**16, 5**11, 2**8*3**5*5**3):
        # The outside cells contribute an arbitrary fixed translate.
        for prefix in (Fraction(3), Fraction(17, 13), Fraction(127,q)-Fraction(values[11],scale)):
            seen = set()
            for v in values:
                y = prefix + Fraction(v, scale)
                p = nearest(q*y)
                if abs(q*y-p) * (3*scale) < q:
                    check(p not in seen, "at most one configuration per numerator")
                    seen.add(p)
            tests += 1
            nonempty += int(bool(seen))
    check(nonempty >= 4, "nonempty spacing witnesses")
    print("sparse-cell lattice", len(values), "configurations,", tests, "pairs,", nonempty, "nonempty")
    prefix = Fraction(19,41) - Fraction(values[11],scale)
    hits = set()
    for q in range(16,256):
        for v in values:
            y = prefix + Fraction(v,scale)
            p = nearest(q*y)
            if 3*scale*abs(q*y-p) < q:
                hits.add((Fraction(p,q),v))
    check(hits == {(Fraction(19,41),values[11])}, "Farey shell across all denominators")
    print("unrestricted Farey shell 16..255: 48 choices, one distinct rational/choice")


def quotient(k):
    return 2*((k+1)//3) if k % 3 == 2 else 1


def columns(bound):
    data = [(2, 1)]
    h, q = 1, 0
    past_bound = 0
    while past_bound < 6:
        k = len(data)
        h0, q0 = data[-1]
        a = quotient(k)
        data.append((a*h0+h, a*q0+q))
        check(h0*data[-1][1] - q0*data[-1][0] == (-1)**(k % 2), "signed determinant")
        h, q = h0, q0
        past_bound += int(q > bound)
    return data


def root16(n):
    for _ in range(4):
        n = isqrt(n)
    return n


def labels(k):
    m = (k+1)//3
    return {m, m+1, m+2} if m >= 1 else set()


def covered(index):
    # kappa=log(2)/4, hence radius 2**j/(4*j) at a dyadic center.
    j = index.bit_length()-1
    if any(4*h*abs(index-2**h) <= 2**h for h in (j, j+1) if h >= 1):
        return True
    base = 8**(j//3)
    return 8*base <= 7*index and 4*index <= 7*base


def euler_scale(data):
    d = [1, 1]
    for m in range(1, 2304):
        d.append((4*m+2)*d[-1]+d[-2])
    for m in range(1, 257):
        expected = ((d[m+1]-d[m])//2, (d[m+1]+d[m])//2, d[m+1])
        check(tuple(q for _,q in data[3*m-1:3*m+2]) == expected, "literal Euler triple")
    # Extremal actual denominators at both ends of the narrow tubes.
    for j in range(5, 11):
        t = 2**j
        for r in (1, 2):
            if 2**r*t > 2048:
                continue
            left = t + t//(4*j)
            right = 2**r*t - (2**r*t)//(4*(j+r))
            check(d[right] > d[left]**(2**r), "curvature at rounded endpoints")
    # Intervals of possible limiting index ratios for the off-axis comparisons.
    windows = [("D", Fraction(2**j), Fraction(2**j)) for j in range(16)]
    windows += [("A", Fraction(8*8**j, 7), Fraction(7*8**j, 4)) for j in range(6)]
    exclusions = 0
    for t, lo, hi in windows:
        for s, ll, rr in windows:
            if t == s == "D":
                continue
            for r in (1, 2):
                lower, upper = ll * Fraction(1,hi), rr * Fraction(1,lo)
                check(upper < Fraction(15,8)**r or lower > 2**r, "off-axis separation")
                exclusions += 1
    print("Euler scales: 256 triples, mixed and annulus ratio exclusions", exclusions)
    attained = set()
    for flags in product((0,1), repeat=7):
        for selected in product((0,1), repeat=6):
            # Interior arrival j+1 has flags j and j+1. The scale lemma
            # forbids endpoints in the band across r fast steps, r=1,2.
            if any(selected[j] and selected[j+r] and all(flags[j+1:j+r+1])
                   for r in (1,2) for j in range(6-r)):
                continue
            for name, marks, cap in (
                ("incoming", [s and flags[j] for j,s in enumerate(selected)], 3),
                ("outgoing", [s and flags[j+1] for j,s in enumerate(selected)], 3),
                ("both", [s and flags[j] and flags[j+1] for j,s in enumerate(selected)], 2),
                ("either", [s and (flags[j] or flags[j+1]) for j,s in enumerate(selected)], 4)):
                check(sum(marks) <= cap, "six-arrival packing count")
                if sum(marks) == cap:
                    attained.add(name)
    check(len(attained) == 4, "nonvacuous combinatorial bounds")
    print("Euler flag packing: 8192 six-arrival masks, all four caps attained in masks")


def exceptional_limits(lo, hi, u):
    # The same integer m has been subtracted at both endpoints.
    lower = min(abs(lo), abs(hi)) if lo*hi > 0 else Fraction(0)
    upper = max(abs(lo), abs(hi))
    power = 3**((7*u)//8)
    if lower*power >= 1:
        return False
    if 4*upper*power <= 1:
        return True
    limit = Fraction(3**8, 4**8 * 3**(7*u))
    if upper**8 < limit:
        return True
    if lower**8 >= limit:
        return False
    raise ValueError("finite exception interval straddles threshold")


class EulerRows:
    def __init__(self, last):
        self.data = columns(root16(3**(15*last)))
        self.qs = [q for _, q in self.data]
        self.width = 18000
        fac, series = factorial_block(1, 4097)
        scale = 3**self.width
        self.prefix = scale*(fac+series)//fac
        check(scale*(4096*(fac+series)+1)//(4096*fac) == self.prefix, "factorial tail")

    def phase(self, u):
        den = 3**20
        val = 2*(self.prefix//3**(self.width-u-20))
        m = (2*val+den)//(2*den)
        check((2*(val+2)+den)//(2*den) == m, "factorial nearest numerator")
        return m, Fraction(val-m*den,den), Fraction(val+2-m*den,den)

    def signed(self, u):
        qpower = 2*3**u
        target = root16(3**(15*u))
        k = bisect_right(self.qs, target)-1
        (h,q), (j,v) = self.data[k:k+2]
        (c,s), (d,t) = self.data[k+4:k+6]
        a, b = Fraction(qpower*c,s), Fraction(qpower*d,t)
        lo, hi = sorted((a,b))
        m = nearest(lo)
        ref, ll, rr = self.phase(u)
        check(nearest(hi) == m == ref and lo <= m+rr and m+ll <= hi, "signed strip overlap")
        check(hi-lo == Fraction(qpower,s*t), "exact strip width")
        i = (k+2)//3
        check(s >= 2*i*v and s <= t and v > target, "four-step relative width")
        z, w = qpower*h-m*q, qpower*j-m*v
        check(v*z-q*w == (h*v-j*q)*qpower, "oriented denominator")
        for pos in range(k+2, k+6):
            z, w = w, quotient(pos)*w+z
        check((z,w) == (qpower*c-m*s,qpower*d-m*t), "signed recurrence refinement")
        flag = exceptional_limits(lo-m,hi-m,u)
        check(flag == exceptional_limits(ll,rr,u), "independent Euler exception")
        return flag, any(covered(l) for l in labels(k) | labels(k+1))


def guarded_cylinder(n, k, denominators):
    # Original BA-264 graft with deficit 2 and nine alternating trits.
    span = 3**n
    suffix = 0 if k % 6 in (2,3,4) else 2
    wanted = -4*9 + 8*suffix + 7
    factor = (-1)**(k % 2) * denominators[k-1]*denominators[k]
    unit = wanted * pow(factor,-1,span) % span
    root, digits = 1, 1
    while digits < n:
        digits = min(n, 2*digits)
        modulus = 3**digits
        root = (root + unit*pow(root,-1,modulus))*pow(2,-1,modulus) % modulus
    check(root**2 % span == unit and root % 3 == 1, "guarded Hensel root")
    m = root if root % 2 else root+span
    prefix = ((m-1)//2)*span + (span-9)//2 + suffix
    check(8*prefix == 4*m*span+wanted-7, "guarded signed prefix")
    for i in range(9):
        prefix = 3*prefix + (2 if i % 2 == 0 else 1)
    first = 2*n+10
    second = 2*first-80
    third = 2*second-88
    prefix = 3*prefix + 1 + k % 2
    prefix = prefix*3**(second-first)+1
    prefix = (prefix*3**(third-second)+1)*3**8
    return prefix,prefix+1,3**(third+8)


def guarded_distance(interval, p):
    a, b, den = interval
    scale = 2*3**p
    lo, hi = scale*a, scale*b
    m = (2*lo+den)//(2*den)
    check(m == (2*hi+den)//(2*den), "guarded cell nearest")
    lo, hi = lo-m*den, hi-m*den
    return m, min(abs(lo),abs(hi)) if lo*hi>0 else 0, max(abs(lo),abs(hi))


def guarded_hit(interval, p):
    den = interval[2]
    _, lo, hi = guarded_distance(interval,p)
    check(lo > 0, "guarded distance sign")
    a, b = -1, 0
    while 4*lo*3**b < den:
        b = 2*b+1
    while b-a > 1:
        m = (a+b)//2
        if 4*lo*3**m >= den:
            b = m
        else:
            a = m
    check(b == 0 or 4*hi*3**(b-1) < den, "guard first-hit uncertainty")
    return p+b


def guarded_columns(interval, bound):
    a,b,den = interval
    ad = bd = den
    left, right = (0,1), (1,0)
    while right[1] <= bound:
        x,r = divmod(a,ad)
        y,s = divmod(b,bd)
        check(x == y and r and s, "guard interval CF prefix")
        a,ad = ad,r
        b,bd = bd,s
        left,right = right,(x*right[0]+left[0],x*right[1]+left[1])
    return left,right


def replay_guard_origins(grafts):
    d = [1,1]
    while d[-1] <= 2*3**6680:
        k = len(d)-1
        d.append((4*k+2)*d[-1]+d[-2])
    residues, edges = set(), set()
    for n in range(6561,6681):
        k = bisect_right(d,2*3**n)-1
        k += int(2*3**n > 16*9*d[k])
        if k % 6 in residues:
            continue
        residues.add(k % 6)
        box = guarded_cylinder(n,k,d)
        p = 1932
        while p < n:
            p = guarded_hit(box,p)+27
        u = guarded_hit(box,p)+27
        edges.add((p,u))
        for pos in (p,u):
            _, _, hi = guarded_distance(box,pos)
            check(16*3**pos*hi**2 < 9*box[2]**2, "original strict exception")
            check((4*hi)**8*3**(7*pos) < (3*box[2])**8, "strict one-eighth exception")
        Q, B = 2*3**u, 3**(u-p)
        m = guarded_distance(box,u)[0]
        for target in (root16(3**(15*u)),isqrt(isqrt(3**(3*u)))):
            (h,q),(j,v) = guarded_columns(box,target)
            z,w = Q*h-m*q,Q*j-m*v
            sign = h*v-j*q
            check(-B <= 2*z < B and -B <= 2*w < B and abs(sign) == 1 and
                  v*z-q*w == sign*Q, "guard's own signed box")
        if len(residues) == 6:
            break
    check(edges == set(grafts), "all six reconstructed greedy edges")
    print("BA-264 grafts: 6 greedy edges, 12 own signed boxes, 24 strict endpoint/parameter tests")


def euler_replay():
    grafts = ((6571,13147),(6592,13161),(6594,13176),
              (6588,13190),(6599,13206),(6609,13221))
    replay_guard_origins(grafts)
    rows = EulerRows(max(u for _,u in grafts))
    euler_scale(rows.data)
    early = [rows.signed(u)[0] for u in range(1, 97)]
    # Exact logarithmic floors for the Phase 57 horizon N=3**40.
    x = 80*sum(Fraction(1,(2*j+1)*2**(2*j+1)) for j in range(36))
    for value in (x,x+Fraction(320,3*73*2**73)):
        check(1931 < value**2 < 1932 and 4*3**28*value**3 <= 3**40
              < 4*3**29*value**3, "horizon floors")
    p = 1932
    flags, band = [], []
    for _ in range(129):
        f, s = rows.signed(p)
        flags.append(f)
        band.append(s)
        if len(flags) == 129:
            break
        hit = p
        while True:
            _, lo, hi = rows.phase(hit)
            if lo >= Fraction(1,4) or hi <= Fraction(-1,4):
                break
            check(max(abs(lo),abs(hi)) < Fraction(1,4), "real first hit")
            hit += 1
        p = hit + 27
    incoming = [i for i in range(1,128) if band[i] and flags[i-1]]
    outgoing = [i for i in range(1,128) if band[i] and flags[i]]
    both = sorted(set(incoming) & set(outgoing))
    either = set(incoming) | set(outgoing)
    for marks, gap in ((incoming,2),(outgoing,2),(both,3)):
        check(all(j-i >= gap for i,j in zip(marks,marks[1:])), "actual marked spacing")
    check(all(not {i,i+1,i+2} <= either for i in range(1,126)), "either-flag spacing")
    print("Euler first 128 jumps: terminal", p, "covered interior", sum(band[1:-1]),
          "incoming/outgoing/both", len(incoming), len(outgoing), len(both),
          "early exceptions 1..96", sum(early))
    # Same prescribed BA-264 edges, all incoming carries, at both delta scales.
    vetoes = 0
    for p,u in grafts:
        for scale in (root16(3**(15*u)), isqrt(isqrt(3**(3*u)))):
            k = bisect_right(rows.qs,scale)-1
            (h,q), (j,v) = rows.data[k:k+2]
            Q, B = 2*3**u, 3**(u-p)
            z = (Q*h+q//2) % q-q//2
            w, rem = divmod(v*z-(h*v-j*q)*Q,q)
            check(B < q and not rem and 2*abs(z)>B and
                  w == Q*j-((Q*h-z)//q)*v, "all-carry veto")
            vetoes += 1
        for pos in (p,u):
            flag, _ = rows.signed(pos)
            check(not flag, "guard literal exception")
    print("BA-264 literal endpoint flags rejected 12, oriented box vetoes", vetoes)


def main():
    audit_tests()
    heads = pi_rows(512)
    lo,hi = machin(512)
    discrepancy(lo,hi,16,512)
    discrepancy(lo,hi,2,2048)
    translated_rows(heads)
    sparse_replay(heads,tuple(2**j for j in range(9)),"BA-269")
    sparse_replay(heads,(2,4,16,256),"BA-275")
    sparse_replay(heads,(32,64,128,256),"eight-spike",amplitude=8)
    sparse_cells()
    euler_replay()


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    main()


