"""Exact finite replay for Phase 61 W1-D1. Run with Python -I -B [ -O ]."""

import ast
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit(source):
    forbidden = {"float", "complex", "__float__", "__complex__", "__truediv__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            return False
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            return False
        if isinstance(node, ast.Name) and node.id in forbidden:
            return False
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            return False
    return True


def chain_parameters(exponent):
    # 2*atanh(1/3), bounding the remaining positive terms geometrically.
    terms = 18
    low = sum(Fraction(2, (2*j+1) * 3**(2*j+1)) for j in range(terms))
    high = low + Fraction(9, 4 * (2*terms+1) * 3**(2*terms+1))
    results = []
    for x in (exponent*low, exponent*high):
        square = x*x
        start = -((-square.numerator) // square.denominator)
        ratio = Fraction(1 << exponent, 3) * Fraction(1, x**3)
        k = ratio.numerator.bit_length() - ratio.denominator.bit_length()
        if ratio < (1 << k):
            k -= 1
        results.append((start, k-1))
    need(results[0] == results[1], "parameter interval")
    return results[0]


def e_cell(precision):
    top, bottom, n = 1, 1, 0
    while bottom.bit_length() < precision+12:
        n += 1
        top, bottom = n*top+1, n*bottom
    lo = (top << precision) // bottom
    need(lo == ((top+1) << precision) // bottom, "factorial tail")
    return lo


def e_columns(limit):
    cols = []
    a, b, c, d = 0, 1, 1, 0
    i = 0
    while d.bit_length() < limit or len(cols) < 6:
        coeff = 2 if i == 0 else 2*((i+1)//3) if i % 3 == 2 else 1
        a, b, c, d = c, d, a+coeff*c, b+coeff*d
        cols.append((c, d))
        i += 1
    return cols


def literal_euler():
    exponent = 15
    horizon = 1 << exponent
    start, restart = chain_parameters(exponent)
    precision = horizon+96
    head = e_cell(precision)
    cols = e_columns(1800)
    mask = (1 << 48)-1
    unit = 1 << 48

    def row(u):
        bits = head >> (precision-u-48)
        frac = bits & mask
        sign = int(frac >= unit//2)
        near = (bits >> 48) + sign
        lo = frac-sign*unit
        hi = lo+1
        amin = max(0, lo, -hi)
        amax = max(abs(lo), abs(hi))
        need(3*amin >= unit or 3*amax < unit, "first-hit enclosure")
        return near, lo, hi, 3*amin >= unit, amin

    p = start
    jumps = 0
    crosschecks = 0
    index = 1
    while p < horizon-1:
        m, lo, hi, hit, amin = row(p)
        # gamma=(2/3)*2^(-7p/8) < 2^-48 throughout this chain.
        need(7*p >= 8*48 and amin > 0, "ordinary departure certificate")
        if jumps < 128:
            target = 1 << (15*p)
            while cols[index+1][1]**16 <= target:
                index += 1
            ends = []
            for num, den in cols[index+4:index+6]:
                residual = (num << p) - m*den
                ends.append(Fraction(residual, den))
            lower, upper = sorted(ends)
            need(lower <= Fraction(hi, unit) and upper >= Fraction(lo, unit),
                 "CF and factorial enclosures")
            need(lower > Fraction(1, unit) or upper < Fraction(-1, unit),
                 "signed CF ordinary flag")
            crosschecks += 1
        h = p
        while not hit:
            h += 1
            hit = row(h)[3]
        v = h+restart
        nxt, vl, vh, _, _ = row(v)
        carry = nxt-(m << (v-p))
        need((lo << (v-p)) - carry*unit <= vh and
             (hi << (v-p)) - carry*unit >= vl and 0 < abs(carry) < 1 << restart,
             "transported moving residue")
        jumps += 1
        p = v
    print("literal e binary", "N", horizon, "p0 K", start, restart,
          "edges ordinary", jumps, jumps, "stop", p, "CF departures", crosschecks)


def sampling_control():
    first, last = 65000, 68000
    _, restart = chain_parameters(68100)
    t, num, den = 0, 1, 1
    prev = None
    ordinary = exceptional = 0
    for j in range(first-1, last+2):
        while 33*num <= 32*den*j:
            t, num, den = t+1, 33*num, 32*den
        d = j-t
        scale = 1 << d
        spike = (6*num*scale) // (5*den)
        p = spike+restart-1
        # All balancing labels at this actual aligned start, via product bounds.
        lower = 17*scale//16
        upper = 73*scale//64
        need(16*(d+4)*(lower+4) < 15*p < 16*d*(upper-4), "Euler label bracket")
        if prev is not None:
            old_j, old_t, old_p = prev
            gap = spike-old_p
            need(gap > restart+3 and p.bit_length() <= 68100, "separated real hits")
            if first <= old_j <= last:
                # The signed binary tail lies in (2^-gap,2^(1-gap)).
                if t == old_t:
                    need(8*(gap-2) > 7*old_p, "strict exceptional")
                    exceptional += 1
                else:
                    need(t == old_t+1 and 8*gap < 7*old_p, "ordinary reset")
                    ordinary += 1
        prev = j, t, p
    print("aligned control j", first, last, "exceptional ordinary covered",
          exceptional, ordinary, 0)


def prefix(n, h, disc):
    return ((h << n) - isqrt(disc << (2*n)) - 1)//2


def quadratic(h, c, limit):
    disc = h*h-4*c
    end = limit+96
    word = prefix(end, h, disc)
    occupied = [j for j in range(1, end+1) if (word >> (end-j)) & 1]
    need(occupied[-2] > limit, "terminal successors")
    width = end.bit_length()
    packed = sum(1 << (width*j) for j in occupied)
    square = packed*packed
    mask = (1 << width)-1
    r = [(square >> (width*j)) & mask for j in range(end+1)]
    check_to = min(end, 256)
    direct = Counter(i+j for i in occupied if i <= check_to
                     for j in occupied if i+j <= check_to)
    need(all(r[j] == direct[j] for j in range(check_to+1)), "ordered convolution")
    support = set(occupied)
    carry, prevsum = [-c], [0]
    for j in range(1, end+1):
        carry.append(2*carry[-1] - r[j] + h*int(j in support))
        prevsum.append(j if r[j] else prevsum[-1])
    measured = {i for i in range(limit+1) if carry[i] == 0}
    rebuilt = {i for i in range(occupied[0]) if carry[i] == 0}
    deep = gates = windows = screens = 0
    for count, (p, R, V) in enumerate(zip(occupied, occupied[1:], occupied[2:]), 1):
        if p > limit:
            break
        if R-p >= 3:
            balance = carry[R]-h+r[R]+2*r[R-1]+4*r[R-2]
            need(balance == 8*carry[R-3] and balance >= 0, "three-column gate")
            basic = (count-1).bit_length()
            length = basic+6
            unit = 1 << length
            weight = r[R]+2*r[R-1]+4*r[R-2]
            coarse = weight
            for k in range(1, length+1):
                fresh = sum(2 if i < R else 1 for i in range(1, k+1)
                            if i in support and R+k-i in support)
                old_pairs = r[R+k]-fresh
                need(old_pairs >= 0, "old pair multiplicity")
                weight = 2*weight + old_pairs
                if k == basic:
                    coarse = weight
            need(((1 << basic) < coarse < (7 << basic)) == (balance == 0),
                 "carry-free screen")
            need(weight-8*unit*carry[R-3] > unit and
                 weight-8*unit*carry[R-3] < 7*unit, "two-sided root identity")
            if min(R, V-R) >= 8:
                centered = 16*(weight-8*unit*carry[R-3])
                need((centered-unit)**2 < disc*(16*unit)**2 < (centered+unit)**2,
                     "isolated discriminant band")
            screens += 1
            if balance == 0:
                gates += 1
                indexes = range(max(p, prevsum[R-3]), min(limit, R-3)+1)
                deep += len(indexes)
                rebuilt.update(indexes)
        rebuilt.update(i for i in range(max(p, R-2), min(R, limit+1)) if carry[i] == 0)
        # The finite old prefix is (F_R-1)/2^R. Evaluate its scaled square
        # and independently recover its discriminant expression in Q(sqrt(D)).
        F = word >> (end-R)
        scale = 1 << R
        # 1+u_R = (a - scale*sqrt(D))/2. Numerator below has denominator 4*scale.
        a = 2*(1-F) + h*scale
        const_part = a*a - disc*scale*scale
        need(const_part == 4*((F-1)**2 - scale*(h*(F-1)-c*scale)),
             "old pair discriminant identity")
        if min(R, V-R) >= 8:
            old = [v for v in occupied if v <= p]
            step = (len(old)-1).bit_length()+5
            offset = 0
            while 2*offset+8 <= min(R, V-R):
                stop = 2*offset+step
                # count only pairs with both endpoints strictly before R
                need(any(j in support and j <= p
                         for s in range(R+offset+1, R+stop+1) for i in old
                         for j in (s-i,)), "forced forward column")
                windows += 1
                offset = stop
    need(rebuilt == measured, "reconstructed zero set, including partial gap")
    print("quadratic H", h, "N", limit, "zeros", sorted(measured),
          "screened positive-gates deep forward-windows", screens, gates, deep, windows)


def arctan_interval(q):
    n = 16
    total = sum(Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))
    return total, total+Fraction(1, (2*n+1)*q**(2*n+1))


def pi_eighth():
    a, b = arctan_interval(5)
    c, d = arctan_interval(239)
    return 2*a-d*Fraction(1, 2), 2*b-c*Fraction(1, 2)


def original_support():
    N = 1 << 20
    M, K = 8, 256
    low, high = pi_eighth()
    points = []
    for j in range(2, 2*isqrt(N)):
        base = (low.numerator*j*j)//low.denominator
        need(base == (high.numerator*j*j)//high.denominator, "original baseline")
        if base > N:
            break
        points.append(base-base%M if base > K+M else base)
    index = next(i for i, p in enumerate(points) if 2*p >= N)
    p, R, V = points[index:index+3]
    old = sum(1 << (R-i) for i in points[:index+1])
    frac256 = ((old*old) % (1 << R)) >> (R-8)
    need(V-R >= 8 and (frac256 < 32 or frac256 >= 224), "original residue witness")
    print("BA-279 first stage p R V", p, R, V, "floor(256*fraction)", frac256)


def revised_support(exponent):
    N = 1 << exponent
    M = isqrt(isqrt(N))//4
    K = 3*isqrt(N)//4
    low, high = pi_eighth()
    # Machin yields pi/8. Test the floor with both endpoints at every j.
    points = []
    bins = [0]*M
    j = 2
    prior_base = 0
    while True:
        base = (low.numerator*j*j)//low.denominator
        need(base == (high.numerator*j*j)//high.denominator, "baseline floor")
        if base > N:
            break
        e = base
        if base > K+4*M:
            target = M+j%M
            e -= (base-target) % (4*M)
        need(e > prior_base, "no collisions or double crossings")
        prior_base = base
        points.append(e)
        bins[e%M] += 1
        j += 1
    count = mass = rejected = 0
    for number, (p, R) in enumerate(zip(points, points[1:]), 1):
        if 2*p < N:
            continue
        distance = M+R%M+2
        need(R-p > K+4*M+distance and 2*(K+4*M) < R-distance, "mixed pairs")
        need(R%(4*M) == M+R%M, "upper residue interval")
        count += 1
        mass += distance
        if R%M + (number-1).bit_length()+6 < M:
            # No old pairs through the end of the higher precision score.
            rejected += 1
    need(mass**5 > N**3, "finite lower charge")
    print("revised support N M", N, M, "sample", len(points), "bin min max",
          min(bins), max(bins), "upper gaps charge-at-least zero-score",
          count, mass, rejected)


def main():
    need(audit(Path(__file__).read_bytes()), "source audit")
    probes = ("x=1.0", "x=1j", "x=1/2", "x/=2", "assert x", "float(x)",
              "complex(x)", "x.__truediv__(2)")
    need(all(not audit(p) for p in probes), "audit rejection fixtures")
    print("AST passed; rejection fixtures", len(probes))
    literal_euler()
    sampling_control()
    for h, c in ((4, 2), (3, 1)):
        for n in (9, 512, 4096):
            quadratic(h, c, n)
    original_support()
    for exponent in (24, 28, 32):
        revised_support(exponent)


if __name__ == "__main__":
    main()
