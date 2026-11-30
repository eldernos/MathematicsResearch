"""Exact finite checks for notes/phase31/classical-innovation-frontiers.md.

Run with python3 -B scripts/phase31_classical_frontiers.py (standard library).
"""

from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd, isqrt, prod

from phase30_classical_frontiers import (
    bbp_bounds, bbp_parts, bellard_box, factorial_bounds, floor, kernel_box,
    machin_box, root_prefix, valuation,
)


def bbp_row(m):
    return [(c, 16**m * (8*m+j)) for c, j in ((4, 1), (-2, 4), (-1, 5), (-1, 6))]


def machin_pair(k):
    return [(weight * (-1)**j, (2*j+1) * a**(2*j+1))
            for j in (2*k, 2*k+1) for a, weight in ((5, 16), (239, -4))]


def fixed_boxes(end, unit, row):
    """Scaled rational endpoints for partial sums, rounding each signed term down."""
    low = high = 0
    boxes = [(low, high)]
    for m in range(end):
        for num, den in row(m):
            quot, rem = divmod(unit*num, den)
            low += quot
            high += quot + bool(rem)
        boxes.append((low, high))
    return boxes


def pi_clocks(cuts):
    end = cuts[-1]
    unit = 10**(end+24)
    # 16 > 10 and 625 > 100. Both final truncation errors are below one grid unit.
    bbp = fixed_boxes(end+25, unit, bbp_row)
    mach = fixed_boxes((end+26)//2+1, unit, machin_pair)
    lo = max(bbp[-1][0], mach[-1][0])
    hi = min(bbp[-1][1]+1, mach[-1][1]+1)
    assert lo <= hi
    m = k = 1
    totals = [0]*4
    previous_forced_pair = False
    width = unit
    for n in range(1, end+1):
        width //= 10
        scale = unit//width
        while scale > 4*m*m*16**m:
            m += 1
        while 10*scale > 13*k*625**k:
            k += 1
        bl, bu = bbp[m]
        ml, mu = mach[k]
        assert bl//width == bu//width and ml//width == mu//width
        dis = bl//width != ml//width
        # r_BBP is the larger residual in the ordered target.
        b0, b1 = lo-bu, hi-bl
        h0, h1 = lo-mu, hi-ml
        if previous_forced_pair:
            assert not dis
        previous_forced_pair = (n >= 100 and dis and
                                75*width <= 100*min(b0, h0) and
                                100*max(b1, h1) <= 79*width)
        # Certify each bounding inequality, including outside the rectangle.
        assert ((10*h0 >= 7*width) == (10*h1 >= 7*width)
                and (h1 < b0) == (h0 < b1)
                and (10*b0 <= 8*width) == (10*b1 <= 8*width))
        target = 7*width <= 10*h0 and h1 < b0 and 10*b1 <= 8*width
        if target and dis:
            assert 10*lo//width % 10 == 10*hi//width % 10 == 7
        for i, event in enumerate((not dis, dis, target, target and dis)):
            totals[i] += event
        if n in cuts:
            print("pi shifts 1..", n, "agree/disagree/ordered/ordered-disagree", *totals)


def pi_controls():
    # Phase 30's four ordinary decimal paths, with permanently unshifted endpoints.
    m = k = j = h = 0
    bbp = F(0)
    dis = 0
    for n in range(1, 97):
        scale = 10**n
        while bbp_bounds(m)[1]*10*scale > 1:
            bbp += sum(bbp_parts(m))
            m += 1
        boxes = [(bbp, bbp+bbp_bounds(m)[1])]
        for stage, factory in ((k, bellard_box), (j, machin_box), (h, kernel_box)):
            while True:
                l, u = factory(stage)
                if (u-l)*10*scale <= 1:
                    break
                stage += 1
            boxes.append((l, u))
            if factory is bellard_box:
                k = stage
            elif factory is machin_box:
                j = stage
            else:
                h = stage
        dis += len({floor(l*scale) for l, _ in boxes}) > 1
        if n in (24, 48, 96):
            print("pi four-path shifts 1..", n, "lower-prefix disagreements", dis)

    s = F(0)
    y = F(28, 9)
    checked = 0
    for m in range(1, 97):
        s += sum(bbp_parts(m-1))
        l, u = bbp_bounds(m)
        q = s.denominator
        num = floor(q*(y-u))+1
        while gcd(num, q) != 1:
            num += 1
        if m >= 8:
            assert y-u < F(num, q) < y-l and F(num, q).denominator == q
            checked += 1
    print("pi exact full BBP denominator, calibrated missing-7 stages", checked)
    ref_lo, ref_hi = machin_box(300)
    for m in range(8, 97):
        lower, upper = bellard_box(m)
        s = (lower+upper)/2
        q = s.denominator
        tolerance = F(1, 2**(12*m))
        # Intersect the target boxes for every pi in the reference enclosure.
        left = y+s-ref_lo-tolerance
        right = y+s-ref_hi+tolerance
        num = floor(q*left)+1
        while gcd(num, q) != 1:
            num += 1
        model = F(num, q)
        assert left < model < right and model.denominator == q
        assert 0 < (-1)**m*(y-model) < (upper-lower)/2
    print("pi exact full Bellard denominator, signed missing-7 stages", 89)


def e_prefix(b, n):
    f = u = 1
    scale = b**n
    m = 0
    while True:
        m += 1
        f *= m
        u = m*u+1
        if f > scale:
            low = scale*u//f
            if low == floor(scale*(F(u, f)+factorial_bounds(m)[1])):
                return low


def check_word_transfer(b, rational_digits, true_digits, corrected, block_count):
    """Count across insertion boundaries as well as within each factorial block."""
    for length in range(1, 6):
        def words(digits):
            return Counter(tuple(digits[i:i+length])
                           for i in range(len(digits)-length+1))
        r = words(rational_digits)
        t = words(true_digits)
        zeros = (0,)*length
        maximal = (b-1,)*length
        for word in r.keys() | t.keys() | {zeros, maximal}:
            offset = corrected*((word == zeros)-(word == maximal))
            assert abs(t[word]-r[word]-offset) <= 3*length*block_count
        assert corrected <= length*block_count + min(t[zeros], r[maximal])


def factorial_counts(b, cuts):
    limit = cuts[-1]
    prefix = e_prefix(b, limit)
    true = [prefix]
    for _ in range(limit):
        true.append(true[-1]//b)
    true.reverse()
    m = 0
    f = u = scale = 1
    stages = []
    for n in range(limit+1):
        while scale*b*(m+2) > (m+1)**2*f:
            m += 1
            f *= m
            u = m*u+1
        p = scale*u//f
        if not stages or stages[-1][0] != m:
            stages.append((m, u, f, []))
        stages[-1][3].append((n, p))
        scale *= b
    for cut in cuts:
        hist = Counter()
        rational_digits = []
        corrected_digits = block_count = 0
        for m, u, f, block in stages:
            portion = [(n, p) for n, p in block if n <= cut]
            if not portion:
                break
            n, p = portion[-1]
            carry = true[n]-p
            assert carry in (0, 1)
            length = carry*min(len(portion), 1+valuation(p+1, b))
            assert [true[i]-v for i, v in portion] == (
                [0]*(len(portion)-length)+[1]*length)
            d = gcd(f, b**portion[0][0])
            q = f//d
            if gcd(q, b) == 1:
                h = q - (b**n//d*u) % q
                assert length == carry*min(len(portion), 1+valuation(h, b))
                for j in range(length):
                    gap = h//b**j
                    assert gap*b**j == h
                    assert gap*(m+1)**2*f <= q*b**(n-j)*(m+2)
            hist[length] += 1
            positive = [(i, v) for i, v in portion if i > 0]
            block_count += bool(positive)
            corrected_digits += sum(true[i]-v for i, v in positive)
            rational_digits.extend(v % b for _, v in positive)
        check_word_transfer(b, rational_digits, [v % b for v in true[1:cut+1]],
                            corrected_digits, block_count)
        print("e base", b, "positions 0..", cut, "suffixes", dict(sorted(hist.items())),
              "corrected", sum(i*h for i, h in hist.items()))


def primary_lifts():
    """Exhaust the top-layer-preserving numerator family in short sample stages."""
    for b, p, m in ((10, 3, 12), (6, 5, 15), (2, 3, 12)):
        f = factorial(m)
        u = sum(f//factorial(j) for j in range(m+1))
        s = F(u, f)
        q = s.denominator
        h = p**(valuation(q, p)-1)
        assert h > 1 and m % p == 0
        upper = factorial_bounds(m)[1]
        n = 0
        while b**(n+2)*upper <= 1:
            n += 1
        # The common true tail is enclosed by two further rational truncations.
        t = F(0)
        for j in range(m+1, m+15):
            t += F(1, factorial(j))
        t_hi = t + factorial_bounds(m+14)[1]
        for pos in range(max(0, n-2), n+1):
            z = b**pos
            cnt = 0
            for i in range(h):
                v = s+F(i, h)
                assert v.denominator == q
                low = floor(z*(v+t))-floor(z*v)
                assert low == floor(z*(v+t_hi))-floor(z*v)
                cnt += low
            assert floor(h*z*t) == floor(h*z*t_hi)
            assert floor(h*z*t) <= cnt <= -floor(-h*z*t_hi)
    print("e prime-layer lifts: exact endpoint counts at nine positions")


def product_path(cuts):
    end = cuts[-1]
    prefix = e_prefix(2, end+2)
    f = u = 1
    m = disagreements = forced = 0
    for n in range(1, end+1):
        z = 2**n
        k = 3*(z//2)
        while 2*z*(m+2) > (m+1)**2*f:
            m += 1
            f *= m
            u = m*u+1
        p = z*u//f
        # Binomial terms descend at ratio <= 1/(j+1) to term j+1.
        term = s = F(1)
        for j in range(1, k+1):
            term *= F(k-j+1, k*j)
            s += term
            err = term*F(k-j, k*(j+1))*F(j+2, j+1)
            v = floor(z*s)
            if floor(z*(s+err)) == v:
                break
        hit = (prefix >> (end-n)) % 4 == 2
        if n >= 4 and hit:
            assert p != v
            forced += 1
        disagreements += p != v
        if n in cuts:
            print("e factorial/product through", n, "disagreements/10 at n>=4",
                  disagreements, forced)


def product_tree(values):
    while len(values) > 1:
        values = [prod(values[i:i+2]) for i in range(0, len(values), 2)]
    return values[0]


def deficit_interval(defects, shifts):
    """Outward dyadic bounds on the mean log2(M/J), using the exact product."""
    product = product_tree(defects)
    top = product.bit_length()-1
    scale = 4096
    bits = 16
    head = product >> (top-bits) if top >= bits else product << (bits-top)
    lower = (head**scale).bit_length()-1 + (top-bits)*scale
    upper = ((head+1)**scale).bit_length() + (top-bits)*scale
    numerator = sum(shifts)*scale
    den = len(shifts)*scale
    return (1000*(numerator-upper)//den, -((-1000*(numerator-lower))//den))


def quadratic_counts(d, cuts):
    end = cuts[-1]
    last = root_prefix(d, 2**end)
    visits = []
    signed = []
    for n in range(end+1):
        m = 2**n
        u = last >> (end-n)
        t = 2*u+1
        if d == 5:
            def norm(k, v):
                return v*v-k*v-k*k
            ground = norm(m+1, u+2) < 0 < norm(m+2, u+4)
            defect = norm(2*m, t)
        else:
            i, j, k, l = (2, 3, 1, 2) if d == 2 else (1, 2, 3, 6)
            ground = d*(m+i)**2 > (u+j)**2 and d*(m+k)**2 < (u+l)**2
            defect = t*t-4*d*m*m
        signed.append(defect)
        if ground:
            if visits:
                prev = visits[-1]
                bounded = abs(signed[prev]) * F(2**(n-prev), 2**prev)
                assert F(1, 4) <= bounded <= 64
            visits.append(n)
        if n in cuts:
            shifts = visits[:-1]
            defects = [abs(signed[i]) for i in shifts]
            lo, hi = deficit_interval(defects, shifts)
            print("quadratic", d, "through", n, "completed/gap-sum", len(shifts),
                  visits[-1], "mean log2(M/J) in thousandths", lo, hi)
    # The spacing law applies to all shifts, including nonground ones.
    seen = {}
    wheel = {2: 3*5*11*13, 3: 5*7*17*19, 5: 3*7*13*17}[d]
    for n, z in enumerate(signed):
        if n >= 4:
            v = abs(z)
            assert gcd(v, wheel) == 1
            assert v not in seen or n > 2*seen[v]-4
            seen[v] = n
            if d == 2:
                assert isqrt(v)**2 != v


if __name__ == "__main__":
    pi_clocks((512, 2048, 8192))
    pi_controls()
    for base in (2, 6, 10):
        factorial_counts(base, (256, 1024, 4096))
    primary_lifts()
    product_path((24, 48, 96))
    for field in (2, 3, 5):
        quadratic_counts(field, (256, 1024, 4096))
