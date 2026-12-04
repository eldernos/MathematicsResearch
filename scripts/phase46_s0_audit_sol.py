"""Bounded exact-arithmetic replays of nine Phase 45 result families."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, factorial, floor, gcd, lcm, prod


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def phase(value):
    return value % 1


def read_digits(value, base, length):
    digits = [0] * length
    for i in range(length - 1, -1, -1):
        value, digits[i] = divmod(value, base)
    return tuple(digits)


def discrepancy(points):
    points = sorted(points)
    size = len(points)
    upper = max([0] + [F(i + 1, size) - x for i, x in enumerate(points)])
    lower = min([0] + [F(i, size) - x for i, x in enumerate(points)])
    return upper - lower


def log_bounds(x):
    z = (x - 1) / (x + 1)
    terms = 28
    lower = 2 * sum(z**(2 * j + 1) / (2 * j + 1) for j in range(terms))
    remainder = 2 * z**(2 * terms + 1) / ((2 * terms + 1) * (1 - z*z))
    return lower, lower + remainder


def check_wraps():
    log2_low, log2_high = log_bounds(F(2))
    for rate, rounded in ((F("3.376664"), 5928), (F("3.57455391"), 5663)):
        rate_low, rate_high = log_bounds(rate)
        low = 1 / (2 * log2_high * rate_high)
        high = 1 / (2 * log2_low * rate_low)
        require(F(2*rounded - 1, 20000) < low <= high < F(2*rounded + 1, 20000),
                "GF-348 rounded coefficient")

    # Use a dyadic point just inside each wrap boundary and the exact tail bounds.
    for end in (100, 801, 10000):
        for power in (1, 2):
            length = end // 3
            cutoff = prod(end + j for j in range(2, power + 2)).bit_length() - 1
            for prefix in (length // 2, length - cutoff, length):
                guaranteed = possible = 0
                for h in range(length, length - prefix, -1):
                    n = end - h
                    distance = F(3, 4 << h)
                    lower = F(1, prod(n + j for j in range(2, power + 2)))
                    upper = F(1, prod(n + j for j in range(1, power + 1)))
                    guaranteed += distance < lower
                    possible += distance < upper
                require(min(prefix, max(0, length - cutoff)) <= guaranteed <= possible
                        <= min(prefix, max(0, length - cutoff + power + 1)),
                        "GF-348 clipped run cost")
    # Slabs with K=3, C=4 and 1<lambda=5/4<C/K.
    ends = [20]
    while ends[-1] < 4**8:
        ends.append(3 * ends[-1])
        ends.append(ends[-1] + 1)
    for i in range(3, 8):
        start = 4**i
        end = next(e for e in ends if e >= ceil(F(5, 4) * start))
        cuts = [start] + [e for e in ends if start < e <= end]
        h = (start + 1).bit_length() - 2
        require(end <= 4**(i + 1) and
                sum(min(h, b - a) for a, b in zip(cuts, cuts[1:])) >= h,
                "GF-348 disjoint slab budget")


def check_constant_blocks():
    for digits in product(range(2), repeat=8):
        for length in (2, 3, 5):
            n = len(digits) - length + 1
            mixed = sum(len(set(digits[i:i+length])) > 1 for i in range(n))
            transitions = sum(a != b for a, b in zip(digits, digits[1:]))
            require(mixed <= (length - 1) * transitions, "GF-350 transition covering")
    # Uniform odd grids are doubling-invariant. Their Fourier means are
    # 1 at multiples of the grid size and 0 elsewhere by root orthogonality.
    for q in (3, 5, 9, 15):
        require({2*j % q for j in range(q)} == set(range(q)), "GF-350 invariant grid")
        for horizon in (5, 16, 33, 96):
            weights = Counter()
            direct = F(1)
            for h in range(1, horizon):
                odd = h // (h & -h)
                weight = F(horizon - h, horizon)
                weights[odd] += weight
                direct += 2 * weight * (h % q == 0)
            grouped = 1 + 2 * sum(w for odd, w in weights.items() if odd % q == 0)
            m = (horizon - 1) // q
            closed = 1 + 2*m - F(q*m*(m+1), horizon)
            require(direct == grouped == closed and
                    0 <= direct / horizon - F(1, q) <= F(1, horizon),
                    "GF-350 odd collapse and normalized mass")


def check_collective():
    for base in (2, 3, 5):
        core = F(3, 11)
        pieces = (F(7, 11), -F(12, 19), F(9, 19), F(1, 125))
        total = core + sum(pieces)
        h, size, width = 3, 30, 3
        defects, head, full = [], [], []
        for n in range(h, h + size + 1):
            scale = base**n
            u = phase(scale * core)
            target = phase(scale * total)
            v = sum((-1 if y < 0 else 1) * phase(scale * abs(y)) for y in pieces)
            rho = phase(v)
            defect = v - floor(u + v)
            require(u + defect == target and defect == rho - (u + rho >= 1),
                    "GF-353 signed carry")
            word = base**width
            require(floor(word * target) ==
                    (floor(word * u) + floor(phase(word * u) + word * rho)) % word,
                    "GF-353 word transfer")
            defects.append(defect)
            head.append(u)
            full.append(target)
        require(sum(floor(base * x) - floor(base * y) for x, y in zip(full[:-1], head))
                == (base - 1)*sum(defects[:-1]) + defects[0] - defects[-1],
                "GF-353 shifted telescope")
        delta = F(1, 8)
        lifts = [(x - y + F(1, 2)) % 1 - F(1, 2) for x, y in zip(full[:-1], head)]
        bad = sum(abs(e) > delta for e in lifts)
        signed = sum((y + e >= 1) - (y + e < 0)
                     for y, e in zip(head, lifts) if abs(e) <= delta)
        require(abs(sum(defects[:-1]) + signed) <= size*delta + bad and
                abs(discrepancy(full[:-1]) - discrepancy(head[:-1])) <= 2*delta + F(bad, size),
                "GF-353 signed seam and arc estimates")

    # The q-companions attain the coverage ceilings in the bounded catalogue.
    for base, axis, q, factors in ((2, 3, 101, (1, 2)), (3, 5, 101, (1, 3)),
                                   (3, 7, 101, (1, 3, 5))):
        weights = tuple(F(j, factors[-1]) for j in factors)
        require(weights[0] == F(1, factors[-1]) and weights[-1] == 1,
                "GF-355 companion mass")
        for k in range(4):
            exponents = [q*j*axis**k for j in factors]
            diagonal = sum(w / (e*base**e) for w, e in zip(weights, exponents))
            require(diagonal.denominator % axis != 0, "GF-354 exact reset")
            broken = diagonal + F(1, exponents[0]*base**exponents[0])
            require((broken.denominator % axis != 0) == (k == 0),
                    "GF-354 cutoff for nonzero cyclotomic sum")
    for k in range(4):
        e = 3**k
        # A cancellation survives its simple-pole weights but not its deeper weights.
        reset = F(1, e*2**e) + F(2, 2*e*2**(2*e))
        require((reset / 3).denominator % 3 != 0 and (reset / 9).denominator % 3 == 0,
                "GF-354 rational weights need initial tests")
    axis = 5*13*17
    q = 101
    exponents = [q*next(j for j in range(i, i+96, 24) if gcd(j, axis) == 1)
                 for i in range(1, 25)]
    # The weights proportional to e_m cancel e_m in each denominator.
    # Work modulo the prime part of the remaining denominator h^k.
    for prime in (5, 13, 17):
        for k in range(1, 6):
            modulus = prime**k
            residues = [pow(2, -e*axis**k, modulus) for e in exponents]
            require(sum(residues) % modulus == 0 and sum(residues[1:]) % modulus != 0,
                    "GF-354 composite-axis reset and omitted-ray control")
    # A rough-seed periodic bank with axis 3 removed from the forbidden factors.
    require(sum(gcd(n, 2*5*7) == 1 for n in range(2*5*7)) == 24,
            "GF-355 residual density control")


def reduce_polynomial(coefficients, divisor):
    coefficients = list(coefficients)
    for power in range(len(coefficients) - 1, len(divisor) - 2, -1):
        high = coefficients[power]
        for j, coefficient in enumerate(divisor):
            coefficients[power - len(divisor) + 1 + j] -= high * coefficient
    return tuple(coefficients[:len(divisor) - 1])


def check_cycles_and_windows():
    # Phi_16 = 1+X^8 and Phi_54 = 1-X^9+X^18. Write each squared
    # character sum as a polynomial evaluated at a primitive common root.
    for base, q, period, cyclotomic in (
            (3, 16, 4, [1] + [0]*7 + [1]),
            (2, 27, 18, [1] + [0]*8 + [-1] + [0]*8 + [1])):
        phases = [pow(base, i, q) for i in range(period)]
        require(len(set(phases)) == period and pow(base, period, q) == 1,
                "GF-365 period")
        common = lcm(period, q)
        unit_count = sum(gcd(x, q) == 1 for x in range(q))
        for character in (0, 1, period - 1):
            norms = []
            for h in range(q):
                exponents = [((common // period)*character*i + (common // q)*h*x) % common
                             for i, x in enumerate(phases)]
                polynomial = [0]*common
                for a, b in product(exponents, repeat=2):
                    polynomial[(a - b) % common] += 1
                norms.append(reduce_polynomial(polynomial, cyclotomic))
            require(tuple(map(sum, zip(*norms))) == (q*period,) + (0,)*(len(cyclotomic) - 2),
                    "GF-365 exact Gauss Parseval")
            for h in range(1, q):
                orbit = {h*x % q for x in phases}
                g = gcd(h, q)
                reduced_units = sum(gcd(x, q//g) == 1 for x in range(q//g))
                require(all(norms[j] == norms[h] for j in orbit) and
                        len(orbit)*unit_count >= reduced_units*period and
                        unit_count <= g*reduced_units,
                        "GF-365 exact Gauss subgroup bound")

    # An incomplete-cycle control with actual phase order and tight answers.
    for base, modulus, period, expected in ((6, 25, 5, (0, 2)), (13, 144, 12, (0, 3))):
        gate = F(1, 4)
        points = [F(pow(base, i, modulus), modulus) for i in range(period)]
        hits = [sum(points[(start + i) % period] < gate for i in range(3))
                for start in range(period)]
        require((min(hits), max(hits)) == expected, "GF-365 tight incomplete count")

    for b, c, g, base, residual in ((2, 3, 3, 20, 3), (3, 5, 5, 6, 5),
                                     (3, 5, 3, 6, 5), (2, 15, 4, 10, 3)):
        prefix = F(0)
        last_stop = 0
        for k in range(1, 4):
            q = residual**k
            denominator = c**k * b**(g**k)
            following = c**(k+1) * b**(g**(k+1))
            prefix += F(1, denominator)
            require(prefix.denominator == denominator, "GF-365 reduced prefixes")
            start = 0
            while (prefix * base**start).denominator != q:
                start += 1
            stop = start
            while q*base**(stop+1) <= following and (base**stop) % (following // (residual**(k+1))):
                stop += 1
            require(last_stop <= start, "GF-365 disjoint windows")
            if stop > start:
                shifted = prefix * base**start
                residue = shifted.numerator % q
                sample = range(start, min(stop, start + 20))
                rational_orbit = [phase(prefix * base**n) for n in sample]
                require(rational_orbit ==
                        [F(residue*pow(base, n - start, q) % q, q) for n in sample]
                        and 2*q*base**(stop-1) <= following,
                        "GF-365 residual grid and perturbation budget")
            last_stop = stop
    require(2**5 < 6**2 and all(5 < 2**(2*p) for p in range(2, 9)),
            "GF-365 strict classical gaps")


def check_stitching():
    prefix = F(0)
    changes = []
    for k in range(1, 8):
        def denom(j):
            return 3**j * 2**(3**j)

        prefix += F(1, denom(k))
        cuts = []
        for j in (k, k + 1):
            r = j
            while 3**(r+1) <= denom(j):
                r += 1
            cuts.append(r)
        start, end = cuts
        scale = 3**end
        low = scale * (prefix + F(1, denom(k+1)))
        high = low + F(2*scale, denom(k+2))
        old, new = floor(scale * prefix), floor(low)
        require(prefix.numerator % 8 == 1 and floor(high) == new,
                "GF-364 numerator and actual-prefix floor")
        changes.append(sum(a != b for a, b in zip(read_digits(old, 3, end - start),
                                                   read_digits(new, 3, end - start))))
        period = 2**(3**k - 2)
        modulus = 4*period
        require(pow(3, period, modulus) == 1 and pow(3, period//2, modulus) != 1,
                "GF-364 exact dyadic period")
    require(changes == [0, 0, 1, 2, 0, 0, 0], "GF-364 stitched Hamming fingerprint")
    margin = F(1, 30)
    for word, fixed in (("0"*53+"2"+"0"*49+"1", 0), ("1"*61+"0"+"1"*43+"2", 1),
                        ("2"*40+"0"*68+"1", 0), ("021"*36, None)):
        value = F(int(word, 3), 3**len(word) - 1)
        orbit = [phase(value * 3**n) for n in range(len(word))]
        pairs = [floor(9*x) for x in orbit]
        defects = [F(sum(p not in (0, 8) for p in pairs), len(word)),
                   F(sum(p != 4 for p in pairs), len(word))]
        d = discrepancy(orbit)
        require(d <= 1 - min(margin, *defects), "GF-364 two-pair inequality")
        if fixed is not None:
            require(0 < defects[fixed] <= 4*margin and d > F(9, 10),
                    "GF-364 nonconstant clustered orbit")


def check_factorials():
    end = 60
    sums = [F(0)]*(end + 1)
    plain = [F(0)]*(end + 1)
    for n in range(2, end + 1):
        sums[n] = sums[n-1] + F(1, factorial(n)-1)
        plain[n] = plain[n-1] + F(1, factorial(n))
    tail = F(2, end*factorial(end))
    failures = 0
    for n in range(2, 14):
        q = factorial(n)
        defect = q*(sums[end] - sums[n] - plain[end] + plain[n])
        width = F(2, q*((n+1)**2 - 1))
        require(0 < defect and defect + q*tail <= width, "GF-366 one-sided tail")
        floor_now = floor(q*sums[end])
        floor_next = floor(factorial(n+1)*sums[end])
        require(floor(q*(sums[end]+tail)) == floor_now and
                floor(factorial(n+1)*(sums[end]+tail)) == floor_next,
                "GF-366 floors certified by rational enclosure")
        head = phase(q*sums[n])
        carry = floor_now - floor(q*sums[n])
        next_carry = floor_next - floor(factorial(n+1)*sums[n+1])
        digit = 1 + floor((n+1)*head + F(1, factorial(n+1)-1)) + next_carry - (n+1)*carry
        require(0 <= digit <= n and digit == floor_next - (n+1)*floor_now,
                "GF-366 mixed-radix carry")
        if n >= 4:
            h = n + 2
            center = sums[h] + plain[3*h] - plain[h]
            radius = F(3, factorial(h)**2*((h+1)**2 - 1))
            require(center - radius < sums[end] <= sums[end] + tail < center + radius,
                    "GF-367 literal finite lookahead enclosure")
            failures += abs(center - F(floor(q*sums[n]) + 1, q)) > radius
    require(failures == 10, "GF-367 finite failures for literal shifts")
    for cap in (1, 3, 7):
        for h in (4, 7, 10):
            shifted = [F(1, factorial(n) + (cap if n % 2 else -cap))
                       for n in range(h+1, end+1)]
            error = sum(shifted) - (plain[3*h] - plain[h])
            radius = F(2*cap+1, factorial(h)**2*((h+1)**2-1))
            require(-radius < error <= error + tail < radius, "GF-367 signed tail envelope")
    n, m = 12, 27
    def budget(h):
        return F(3, factorial(h)**2*((h+1)**2-1))
    require(2*factorial(m)*(budget(n) + budget(m)) >= 1 >
            2*factorial(m)*(budget(n+5) + budget(m)), "GF-367 adjustable lattice separation")


def clip(polygon, a, b, limit):
    result = []
    for point, following in zip(polygon, polygon[1:] + polygon[:1]):
        u = a*point[0] + b*point[1] - limit
        v = a*following[0] + b*following[1] - limit
        if u <= 0:
            result.append(point)
        if (u < 0 < v) or (v < 0 < u):
            result.append(tuple((u*y - v*x) / (u - v) for x, y in zip(point, following)))
    return result


def phase_area(offsets, tau):
    square = [(F(x), F(y)) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    area = F(0)
    for lifts in product(range(-2, 6), repeat=len(offsets)):
        polygon = square
        for j, m in zip(offsets, lifts):
            shift = comb(j, 2) * tau
            polygon = clip(polygon, 1-j, j, 2*m+1-shift)
            polygon = clip(polygon, j-1, -j, shift-2*m)
        area += abs(sum(x*v - y*u for (x, y), (u, v)
                        in zip(polygon, polygon[1:] + polygon[:1]))) / F(2)
    return area


def chamber_cuts(offsets, left, right):
    # Lines a*x+b*y=c+d*tau. Vertices can change only on concurrence,
    # as distinct parallel boundaries have constant separation here.
    lines = [(1, 0, 0, 0), (1, 0, 1, 0), (0, 1, 0, 0), (0, 1, 1, 0)]
    lines += [(1-j, j, m, -comb(j, 2)) for j in offsets for m in range(-4, 13)]
    cuts = {left, right}
    for i, (a,b,c,d) in enumerate(lines):
        for e,f,g,h in lines[i+1:]:
            det = a*f-b*e
            if not det:
                continue
            for u,v,w,z in lines:
                constant = u*(c*f-b*g) + v*(a*g-c*e) - det*w
                linear = u*(d*f-b*h) + v*(a*h-d*e) - det*z
                if linear:
                    cut = F(-constant, linear)
                    if left < cut < right:
                        cuts.add(cut)
    return sorted(cuts)


def check_phases():
    for offsets, left, right in (((2, 3), F(0), F(1)), ((3, 4), F(1, 6), F(1, 2))):
        cuts = sorted(set(chamber_cuts(offsets, left, right)) |
                      {x for x in (F(1, 3), F(2, 3)) if left < x < right})
        for tau in sorted(set(cuts) | {(a+b)/2 for a, b in zip(cuts, cuts[1:])}):
            if offsets == (3, 4):
                excess = 3*tau*tau - 2*tau + F(1, 4)
            elif tau <= F(1, 3):
                excess = F(1, 12) - tau*tau
            elif tau <= F(2, 3):
                excess = 2*tau*tau - 2*tau + F(5, 12)
            else:
                excess = F(1, 12) - (1-tau)**2
            require(phase_area(offsets, tau) - F(1, 4) == excess, "GF-379 chamber area")
    require(F(1, 6)**2 < F(1, 12) < F(1, 3)**2 and F(1, 12) != F(1, 4)**2,
            "GF-379 exception in first chamber with nonzero five-digit excess")
    for p in (3, 5, 7, 11):
        for s in (s for s in range(1, p-1) if (p-1) % (s+1) == 0):
            d = p*s
            width = (d+1)//(s+1)
            offsets = [i*p+j for i in range(s+1) for j in range(width)]
            require(len(offsets) == d+1 and offsets[-1] == d+width-1,
                    "GF-380 critical support")
            require(sum(comb(d, j) % p != 0 for j in range(d+1)) == s+1,
                    "GF-380 Frobenius support")
            denoms = [prod(a-b for b in offsets if b != a) for a in offsets]
            multiple = lcm(*denoms)
            relation = [multiple//q for q in denoms]
            require(all(gcd(c, p) == 1 for c in relation) and
                    [sum(c*a**j for a, c in zip(offsets, relation)) for j in range(d+1)]
                    == [0]*d + [multiple], "GF-380 unit interpolation relation")
            for shift in (F(1, 7), F(2, 3)):
                coefficients = [F(1)]
                for j in range(d):
                    new = [F(0)]*(len(coefficients)+1)
                    for i, c in enumerate(coefficients):
                        new[i] += (shift+i)*c
                        new[i+1] += (j+1-shift-i)*c
                    coefficients = new
                reference = [sum((-1)**k * comb(d+1, k)*(n-k+shift)**d
                                 for k in range(min(n, d+1)+1)) for n in range(d+4)]
                require(coefficients + [0]*3 == reference and all(c > 0 for c in coefficients),
                        "GF-380 Euler-Frobenius defining series")
                folded = [sum(coefficients[i::p]) for i in range(p)]
                require(len(set(folded)) > 1, "GF-380 nonzero primitive-root sample")


def cyclic(words, width, stop):
    extended = words + words[:width-1]
    return Counter(extended[i:i+width] for i in range(stop))


def check_chains():
    loss = F(6, 8) / (1-F(1, 16)) + F(4, 8)*F(1, 16) / (1-F(1, 16))**2
    require(loss == F(188, 225) and 1-loss == F(37, 225), "GF-385 binary loss sum")
    for base, initial, multipliers in ((2, 2, (2,)*8), (2, 2, (3, 2, 3, 2, 2, 2, 2, 2)),
                                       (2, 2, (2, 4, 2, 3, 2, 2, 2, 2)),
                                       (2, 3, (2,)*8), (3, 2, (2,)*8)):
        periods = [initial]
        for m in multipliers:
            periods.append(m*periods[-1])
        prefix = F(0)
        old = None
        corrections = []
        for k, a in enumerate(periods, 1):
            modulus = base**a
            prefix += F(1, modulus-1)
            enclosure = prefix + F(2, modulus**2-1)
            w = sum((modulus-1)//(base**q-1) for q in periods[:k])
            require(floor(modulus*prefix) == floor(modulus*enclosure) == w,
                    "GF-384 greedy prefix floor")
            reflection = k + sum(sum(i % q == 0 for q in periods[:k])*base**i
                                 for i in range(1, a))
            require(w == reflection and w % base**initial == k % base**initial,
                    "GF-384 reflection and low counter")
            digits = read_digits(w, base, a)
            t = next(i for i, x in enumerate(reversed(digits)) if x != base-1)
            require(t <= k, "GF-385 trailing run")
            if old is not None:
                old_w, old_digits, old_t = old
                m = multipliers[k-2]
                length = len(old_digits)
                updated = read_digits(old_w+1, base, length)
                require(digits == old_digits*(m-1) + updated, "GF-384 block recurrence")
                corrections.append(digits.count(1) - m*old_digits.count(1))
                if base == 2:
                    require(corrections[-1] == 1-old_t, "GF-385 binary one edit")
                width = 3
                if length >= k + width and length > old_t + width:
                    edit = old_t+width
                    seam = old_digits[:width-1]
                    old_end, new_end = old_digits[-edit:] + seam, updated[-edit:] + seam
                    for stop in sorted({0, length-1, length, a-edit, a-edit+1, a-1, a}):
                        copies, remainder = divmod(stop, length)
                        slow = cyclic(digits, width, stop)
                        expected = Counter({word: copies*count for word, count
                                            in cyclic(old_digits, width, length).items()})
                        expected.update(cyclic(old_digits, width, remainder))
                        changes = max(0, stop - (a-edit))
                        expected.subtract(old_end[i:i+width] for i in range(changes))
                        expected.update(new_end[i:i+width] for i in range(changes))
                        require(expected == slow, "GF-385 exact partial-start histogram")
            old = (w, digits, t)
        if base == 2 and initial == 2:
            require(corrections[0] == 0 and corrections[1] == corrections[3] == 1
                    and corrections[2] == -2,
                    "GF-385 initial period two bias")
            require(all(edit == 1 - (level % 2) for level, edit in enumerate(corrections, 1)
                        if level % 4 != 3), "GF-385 parity of one edits")
            require(-6 <= corrections[6] < 0, "GF-385 level-seven loss")
            later_loss = sum(F(max(-edit, 0), periods[level])
                             for level, edit in enumerate(corrections, 1) if level >= 7)
            require(later_loss <= F(188, 225 * periods[4]), "GF-385 later loss budget")
            estimate = F(digits.count(1), periods[-1])
            k = len(periods)
            radius = F(k+1, periods[-1])
            require(estimate + radius >= F(1, 2) + F(37, 225*periods[4]),
                    "GF-385 finite counts compatible with analytic bias")
            if multipliers == (2,)*8:
                require(estimate - radius > F(1, 2), "GF-385 finite geometric bias enclosure")
    for k in (2, 6, 20):
        a = 1024
        small, large = 2*a, 4*a
        radius = lambda length: F(2*k+4, 32*(k+2)*length)
        require(F(1, small)-radius(small) > F(1, large)+radius(large),
                "GF-385 separated chain-frequency branches")


def markov_extrema(base, rows, stationary):
    size = len(rows)
    edges = [[(s*base+a) % size for a in range(base)] for s in range(size)]
    potentials = [F(1)]*size
    for _ in range(size-1):
        updated = potentials.copy()
        for s, row in enumerate(rows):
            for a, p in enumerate(row):
                if p:
                    j = edges[s][a]
                    updated[j] = min(updated[j], base*p*potentials[s])
        potentials = updated
    require(all(potentials[edges[s][a]] <= base*p*potentials[s]
                for s, row in enumerate(rows) for a, p in enumerate(row) if p),
            "GF-389 multiplier potential")
    require(sum(stationary) == 1 and all(
        sum(stationary[s]*p for s, row in enumerate(rows)
            for a, p in enumerate(row) if edges[s][a] == j) == stationary[j]
        for j in range(size)), "GF-389 stationarity")

    def extreme_tail(state, choose):
        visited = {}
        x = F(0)
        unit = F(1)
        while state not in visited:
            visited[state] = x, unit
            digit = choose(a for a, p in enumerate(rows[state]) if p)
            unit /= base
            x += digit*unit
            state = edges[state][digit]
        start, start_unit = visited[state]
        return start + (x-start)/(1-unit/start_unit)

    cutoff = min(potentials)/base
    initial = {(s, 1/(size*p)) for s, p in enumerate(stationary) if p}
    extrema = []
    for choose in (min, max):
        options = {}
        pending = list(initial)
        while pending:
            node = pending.pop()
            if node in options:
                continue
            s, t = node
            if t <= cutoff:
                x = extreme_tail(s, choose)
                options[node] = [(int(choose is max) - t*x, F(0), None)]
                continue
            alternatives = []
            prior = F(0)
            for a, p in enumerate(rows[s]):
                if p:
                    child = (edges[s][a], t/(base*p))
                    alternatives.append((prior - t*a/base, p, child))
                    pending.append(child)
                else:
                    end = a + (choose is min)
                    alternatives.append((prior - t*end/base, F(0), None))
                prior += p
            options[node] = alternatives
            require(len(options) <= 500, "GF-389 sampled slope graph did not close")

        policy = {node: 0 for node in options}
        while True:
            values = {None: F(0)}
            for start in options:
                route = {}
                node = start
                const, weight = F(0), F(1)
                while node not in values and node not in route:
                    route[node] = const, weight
                    a, p, node = options[node][policy[node]]
                    const, weight = const + weight*a, weight*p
                if node not in values:
                    before, old_weight = route[node]
                    require(weight < old_weight, "GF-389 probability-one policy cycle")
                    values[node] = (const-before)/(old_weight-weight)
                total = const + weight*values[node]
                for step, (before, old_weight) in route.items():
                    values[step] = (total-before)/old_weight
            changes = {}
            for node, alternatives in options.items():
                scores = [a + p*values[child] for a, p, child in alternatives]
                target = choose(scores)
                if target != values[node]:
                    changes[node] = scores.index(target)
            if not changes:
                break
            policy.update(changes)
        extrema.append(choose(
            sum(stationary[:s]) - F(s+(p == 0 and choose is min), size)
            + (p*values[(s, 1/(size*p))] if p else 0)
            for s, p in enumerate(stationary)))
    return tuple(extrema)


def bernoulli_cdf(x, p, depth):
    accumulator, weight = F(0), F(1)
    for _ in range(depth):
        if x == 1:
            return accumulator + weight
        digit = floor(2*x)
        if digit:
            accumulator += weight*p
        weight *= 1-p if digit else p
        x = 2*x - digit
    require(x in (0, 1), "GF-390 dyadic cut not resolved")
    return accumulator + x*weight


def check_markov_and_bernoulli():
    for b, k, expected in ((2, 2, F(15, 56)), (3, 2, F(55, 324)), (2, 3, F(31, 240))):
        count = b**k
        rows = []
        for s in range(count):
            if s % b**(k-1):
                rows.append([F(1, b)]*b)
            else:
                a = s//b**(k-1)
                forced = 1-a if a < 2 else a
                rows.append([F(j == forced) for j in range(b)])
        low, high = markov_extrema(b, rows, [F(1, count)]*count)
        require(high-low == expected and sum(rows[0]) == 1 and rows[0][0] == 0,
                "GF-389 exact order and rational optimum")
    rows = [[F(0), F(1)], [F(1, 3), F(2, 3)], [F(1), F(0)], [F(1, 2), F(1, 2)]]
    require(markov_extrema(2, rows, [F(j, 13) for j in (3,3,3,4)]) == (F(-1,7), F(7,104)),
            "GF-389 sub-uniform edge control")
    for p in (F(3,5), F(2,3), F(7,8)):
        slope, threshold, left, unit = F(1), 4*p*(1-p), F(0), F(1)
        for _ in range(24):
            require(slope != threshold, "GF-390 slope tie")
            digit = slope < threshold
            slope /= 2*(1-p if digit else p)
            unit /= 2
            left += digit*unit
            require(2*(1-p) < slope < 2*p, "GF-390 rotation slope interval")
        right = left+unit
        fl, fr = (bernoulli_cdf(x, p, 24) for x in (left, right))
        low, high = max(fl-left, fr-right), fr-left
        grid = [F(j, 256) for j in range(257)]
        heights = [bernoulli_cdf(x, p, 8)-x for x in grid]
        require(0 <= high-low <= unit and min(heights) == 0 and
                max(heights) <= high <= max(heights)+F(1,256),
                "GF-390 independent grid bounds")


def check_complexity():
    require(discrepancy([F(1,3), F(2,3)]) == F(2,3), "GF-391 period two promise")
    for word, r in (("0011", 2), ("00010111", 3), ("0000100110101111", 4)):
        circular = word + word[:r-1]
        require(len({circular[i:i+r] for i in range(len(word))}) == 2**r,
                "GF-391 de Bruijn period")
        for tail in (F(0), F(1,3), F(1)):
            points = [F(int(circular[i:], 2), 2**(len(circular)-i)) +
                      tail / 2**(len(circular)-i) for i in range(len(word))]
            require(discrepancy(points) <= F(2, 2**r), "GF-391 guarded de Bruijn burst")
    for k in (3, 6, 18):
        l = 2*k-2
        m = k*(l+1)
        require(F(m-k, l+m) - F(1,2**k) >= 1-F(2,k+1)-F(1,2**k),
                "GF-391 zero filler witness")
        q = ceil(F(k*l, 2**k))
        require(F(l,l+q*2**k) <= F(1,k+1), "GF-391 uniform burst witness")
    for row in (1, 2, 7, 25):
        for p in (16, 51, 287, factorial(20)):
            r = (p.bit_length()-1)//2
            q = ceil(F(p, (2**(row+1)-1)*2**r))
            burst = q*2**r
            require(F(burst, p+burst)*(1-F(2,2**r)) >= F(1,2**(row+2)) and
                    F(burst+r-1,p) <= F(1,2**(row+1)-1) + F(2,2**r),
                    "GF-391 row burst estimates")
    for permanent in (set(), {1,4}, set(range(1,31,2))):
        old = [1,2,3]
        for n in range(1, 25):
            stage = [j for j in range(1, n+7) if j > n or j in permanent][:3]
            require(all(a <= b for a, b in zip(old, stage)), "GF-392 missing ranks monotonicity")
            old = stage
        fixed = sorted(permanent)[:3]
        require(old[:len(fixed)] == fixed and all(j > 24 for j in old[len(fixed):]),
                "GF-392 finite coinfinite-source control")
    require(F(2,3) < F(5,6) < 1 and 0 < F(1,3) < F(2,3),
            "GF-392 two-value promise margins")


def main():
    checks = (
        ("GF-348", check_wraps),
        ("GF-350", check_constant_blocks),
        ("GF-353–355", check_collective),
        ("GF-364", check_stitching),
        ("GF-365", check_cycles_and_windows),
        ("GF-366–367", check_factorials),
        ("GF-379–380", check_phases),
        ("GF-384–385", check_chains),
        ("GF-389–392", lambda: (check_markov_and_bernoulli(), check_complexity())),
    )
    for family, replay in checks:
        replay()
        print(f"{family} PASS (bounded exact replay)")


if __name__ == "__main__":
    main()
