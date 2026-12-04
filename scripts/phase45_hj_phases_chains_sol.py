"""Exact replays for notes/phase45/w1-hj-phases-chains-sol.md."""

import ast
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition, message="Exact replay check failed."):
    if not condition:
        raise AssertionError(message)


def sign(n):
    return 1 if n % 2 == 0 else -1


def digits(n, b, length):
    out = [0] * length
    for i in range(length - 1, -1, -1):
        n, out[i] = divmod(n, b)
    return tuple(out)


def windows(seq, b, length):
    return Counter(sum(x * b**j for j, x in enumerate(reversed(seq[i:i + length])))
                   for i in range(len(seq) - length + 1))


def bezout(a, b):
    if b == 0:
        return abs(a), (1 if a >= 0 else -1), 0
    g, x, y = bezout(b, a % b)
    return g, y, x - (a // b) * y


def impose_zero(basis, values):
    """Kernel of one integral linear form on the current lattice."""
    pivot = next((i for i, value in enumerate(values) if value), None)
    if pivot is None:
        return basis
    vectors = basis.copy()
    vectors[0], vectors[pivot] = vectors[pivot], vectors[0]
    h = values[pivot]
    for i in range(1, len(vectors)):
        value = values[0] if i == pivot else values[i]
        if value:
            g, x, y = bezout(h, value)
            first, other = vectors[0], vectors[i]
            vectors[0] = tuple(x * u + y * v for u, v in zip(first, other))
            vectors[i] = tuple((h // g) * v - (value // g) * u
                               for u, v in zip(first, other))
            h = g
    return vectors[1:]


@cache
def moment_basis(d, offsets):
    if len(offsets) == d + 1:
        denominators = []
        for i, t in enumerate(offsets):
            value = 1
            for u in offsets[:i] + offsets[i + 1:]:
                value *= t - u
            denominators.append(value)
        common = lcm(*denominators)
        return [tuple(common // x for x in denominators)]
    basis = [tuple(int(i == j) for i in range(len(offsets))) for j in range(len(offsets))]
    for k in range(d):
        basis = impose_zero(basis, [sum(x * t**k for x, t in zip(row, offsets))
                                    for row in basis])
    return basis


def visible(b, basis):
    if any(all(row[i] % b == 0 for row in basis) for i in range(len(basis[0]))):
        return False
    return any(all(sum(a * x for a, x in zip(coefficients, column)) % b
                   for column in zip(*basis))
               for coefficients in product(range(b), repeat=len(basis)))


def relation_test(b, d, length):
    """Decide invisibility and find a nonuniform marginal when certified."""
    supports = []
    indices = tuple(range(length))
    for size in range(d + 1, length + 1):
        for offsets in combinations(indices, size):
            if offsets[0] != 0 or any(set(s).issubset(offsets) for s in supports):
                continue
            basis = moment_basis(d, offsets)
            if not visible(b, basis):
                continue
            if len(basis) == 1:
                return "failure", offsets
            supports.append(offsets)
    if (b, d, length) == (2, 2, 4):
        return "quadratic", indices
    return ("undecided", supports[0]) if supports else ("uniform", ())


def polynomial_order_table():
    rows = []
    for d in range(2, 8):
        row = []
        for b in range(2, 13):
            for length in range(d + 1, 2 * d + 5):
                decision, offsets = relation_test(b, d, length)
                if decision != "uniform":
                    row.append("3/4" if decision == "quadratic" else
                               length - 1 if decision == "failure" else f"{length - 1}+")
                    break
            else:
                row.append(f"{2*d+4}+")
        rows.append(row)
    for d in range(1, 8):
        for t in range(13):
            for k in range(d + 1):
                lhs = sum(comb(t, j) * sum(sign(j-i) * comb(j, i) * i**k
                                           for i in range(j+1)) for j in range(d+1))
                require(lhs == t**k)
    return rows


def clip(poly, a, b, bound):
    out = []
    for u, v in zip(poly, poly[1:] + poly[:1]):
        eu = bound - a*u[0] - b*u[1]
        ev = bound - a*v[0] - b*v[1]
        if eu >= 0:
            out.append(u)
        if (eu > 0 > ev) or (ev > 0 > eu):
            t = eu * Fraction(1, eu - ev)
            out.append(tuple(x + t*(y-x) for x,y in zip(u,v)))
    return out


def quadratic_zero_area(t, offsets):
    box = [(0,0), (1,0), (1,1), (0,1)]
    area = Fraction(0)
    lifts = [range(-(j // 2), (j+comb(j,2))//2+1) for j in offsets]
    for shifts in product(*lifts):
        p = box
        for j,n in zip(offsets,shifts):
            weight = comb(j,2)
            p = clip(p, j-1, -j, weight*t - 2*n)
            p = clip(p, 1-j, j, 2*n + 1 - weight*t)
        area += Fraction(1,2) * sum(x*v - y*u for (x,y),(u,v) in zip(p, p[1:] + p[:1]))
    return area


def quadratic_pieces(offsets):
    """All shape changes are triple-line incidences in the scaled unit square."""
    lines = [(1,0,0,0), (1,0,1,0), (0,1,0,0), (0,1,1,0)]
    for j in offsets:
        weight = comb(j,2)
        lines += [(1-j,j,k,-weight) for k in range(1-j,j+weight+1)]
    knots = {Fraction(0), Fraction(1)}
    for (a,b,c,d),(e,f,g,h),(i,j,k,l) in combinations(lines,3):
        r = a*f - b*e
        if r == 0:
            continue
        constant = i*(c*f-b*g) + j*(a*g-c*e) - k*r
        slope = i*(d*f-b*h) + j*(a*h-d*e) - l*r
        if slope:
            root = Fraction(-constant,slope)
            if 0 < root < 1:
                knots.add(root)
    pieces = []
    for lo, hi in zip(sorted(knots), sorted(knots)[1:]):
        midpoint = (lo+hi)*Fraction(1,2)
        f0, f1, f2 = (quadratic_zero_area(t, offsets) - Fraction(1,2**len(offsets))
                      for t in (lo, midpoint, hi))
        step = midpoint-lo
        a = (f0-2*f1+f2)*Fraction(1,2*step**2)
        b = (f1-f0)*Fraction(1,step) - a*(midpoint+lo)
        c = f0-a*lo**2-b*lo
        if pieces and pieces[-1][2:] == (a,b,c):
            pieces[-1] = (pieces[-1][0], hi, a,b,c)
        else:
            pieces.append((lo,hi,a,b,c))
    return pieces


def rational_coefficient_phase():
    """Quadratic rational term creates two opposed rows for first differences."""
    rows = []
    for n in range(2):
        const = Fraction((n+1)**2-n*n,4) % 1
        two_steps = Fraction((n+2)**2-n*n,4) % 1
        rows.append(const)
        require(two_steps == 0)
    require((rows[1]-rows[0]) % 1 == Fraction(1,2))
    for j in range(41):
        alpha = Fraction(j,41)
        distances = [min(t % 1, -t % 1) for t in (alpha+rows[0],alpha+rows[1])]
        require(sum(distances) == Fraction(1,2))
        two_steps = min(2*alpha % 1,-2*alpha % 1)
        require(two_steps != Fraction(1,4))


def prime_factors(n):
    factors = []
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
    return factors + ([n] if n > 1 else [])


def order(b, p):
    require(prime_factors(p) == [p])
    exponent = p - 1
    for q in prime_factors(exponent):
        while exponent % q == 0 and pow(b, exponent // q, p) == 1:
            exponent //= q
    return exponent


def orbit_histogram(b, d, rotations, heads, width):
    scale = b**width
    counts = [0] * scale
    marked = set()
    for (h, right), mass in heads.items():
        if h == 0:
            counts[0 if right else -1] += rotations * mass
        elif h not in marked:
            orbit = []
            x = h
            while x not in marked:
                marked.add(x)
                orbit.append(x)
                x = b * x % d
            require(x == h and rotations % len(orbit) == 0)
            weight = sum(heads.get((y, True), 0) + heads.get((y, False), 0) for y in orbit)
            for y in orbit:
                counts[scale * y // d] += weight * (rotations // len(orbit))
    require(sum(counts) == rotations * sum(heads.values()))
    return tuple(counts)


def theta(d, prime_powers):
    o = lcm(*(order(2, p) * p**(a - 1) for p, a in prime_powers))
    require(pow(2, o, d) == 1 and all(pow(2, o // p, d) != 1 for p in prime_factors(o)))
    require(o % 4 == 0)
    period = o // 2
    inv = pow(2, -1, d)
    powers = [1]
    for _ in range(1, o):
        powers.append(powers[-1] * inv % d)
    h = d - 1
    heads = Counter()
    half = Counter()
    for n in range(period):
        h = (h + sign(n) * 2 * powers[n*n % o]) % d
        heads[(h, n % 2 == 1)] += 1
        if n < period // 2:
            half[(h, n % 2 == 1)] += 1
    require(h == d - 1)
    full = orbit_histogram(2, d, o, heads, 3)
    half_hist = orbit_histogram(2, d, o, half, 3)
    require(full == full[::-1])
    require(full[2] + full[3] == 2 * (half_hist[2] + half_hist[3]))
    require(full[1] == half_hist[1] + half_hist[6])
    return o, full


def theta_family():
    primes = (31, 71, 127, 122921)
    require(prod(primes) == 2**35-1)
    require(tuple(order(2, p) for p in primes) == (5, 35, 7, 35))
    excess = []
    for size in range(1, len(primes)+1):
        for factors in combinations(primes, size):
            if factors == (127,):
                continue
            o, hist = theta(5*prod(factors), ((5,1),) + tuple((p,1) for p in factors))
            excess.append(hist[2] + hist[3] - o*o//8)
    require((len(excess), min(excess), max(excess)) == (14, -262, -10))
    o, hist = theta(164365, ((5,1),(71,1),(463,1)))
    require(o == 4620 and hist[2]+hist[3] == o*o//8 and hist[1] == 1333665)


def euler_cube(a, b):
    """Oriented table for P(D)E^3/3 with positive leading coefficient."""
    period = []
    head = 0
    for n in range(36):
        t = n * (n + 1) // 2
        residue = (a, b)[t % 3]
        head = (head + sign(n) * (2*n + 1) * residue * pow(2, -t, 3)) % 3
        period.append((head, n % 2 == 1))
    require(head == 0)
    return orbit_histogram(2, 3, 2, Counter(period), 2)


def euler_modular_powers():
    limit = 48
    for p in (2,3,5):
        for degree in (1,2,3):
            truncations = []
            for exponent in (degree, degree*p, degree*p*p):
                coeffs = [1] + [0]*limit
                for step in range(1,limit+1):
                    # Multiply by (1-q^step)^exponent, truncating in q.
                    row = [comb(exponent,j)*sign(j) % p
                           for j in range(min(exponent,limit//step)+1)]
                    coeffs = [sum(c*coeffs[n-j*step] for j,c in enumerate(row)
                                  if j*step <= n) % p for n in range(limit+1)]
                truncations.append(coeffs)
            for a,coeffs in enumerate(truncations):
                require(coeffs == [truncations[0][n//(p**a)] if n % p**a == 0 else 0
                                  for n in range(limit+1)])


def kempner_rows(b, c, d, stride, radix_order, width):
    radix = b**stride
    rotations = radix_order // gcd(radix_order, stride)
    state = 1, 0
    seen = {}
    rows = []
    while state not in seen:
        seen[state] = len(rows)
        exponent, head = state
        head = (head + pow(b, -exponent, d)) % d
        rows.append(orbit_histogram(radix, d, rotations, Counter({(head, True): 1}), width))
        state = c * exponent % radix_order, head
    return rows[seen[state]:]


def collapsed_recurrences():
    p = 5
    stern = Counter()
    gould = Counter()
    for r in range(2):
        for x,y in product(range(p), repeat=2):
            if x or y:
                stern[(4 + 2*r)*x % p] += 1
        for x in range(1,p):
            gould[2*r*x % p] += 1
    require(tuple(stern[i] for i in range(p)) == (8,10,10,10,10))
    require(tuple(gould[i] for i in range(p)) == (4,1,1,1,1))
    for counts, expected in ((stern,Fraction(7,30)),(gould,Fraction(1,2))):
        low, high = discrepancy_grid(p, 1, counts)
        require(high-low+Fraction(1,p) == expected)


def mixed_clock_range():
    # Uniform interior and arbitrary orientations at the common zero site.
    for d in (1, 3, 5, 9):
        m = Fraction(1,d)
        for z in (Fraction(0), m*Fraction(3,7), m):
            deviations = [Fraction(0), z, z-m]
            for i in range(1,d):
                before = z+(i-1)*m-Fraction(i,d)
                deviations.extend((before, before+m))
            require(max(deviations)-min(deviations) == m)
    # Each row addresses a distinct rotation coordinate until the next order.
    for k in range(1,13):
        require(all(len({i % k for i in range(s,s+k)}) == k for s in range(2*k)))
        slopes = [Fraction(i+1,4*3*k) for i in range(k)]
        equality = Fraction(1)-Fraction(3,2*k)*sum(slopes)
        require(equality > Fraction(3,4))


def reflect_low(b, a, length):
    return sum(sum(i % step == 0 for step in a if step <= i) * b**i
               for i in range(1, length))


def reflected_prefix(b, a):
    power = b**a[-1]
    return sum((power - 1) // (b**step - 1) for step in a)


def chain_data(b, chain, width, level):
    a = {j: chain(j) for j in range(1, level + 1)}
    seed = next(j for j in a if a[j] >= width + j + 1)
    w = reflected_prefix(b, [a[j] for j in range(1, seed + 1)])
    block = digits(w, b, a[seed])
    head = block[:width - 1]
    u = reflect_low(b, tuple(a.values()), width + level)
    edits = {}
    for j in range(seed, level):
        t = 0
        counter = j + u + 1
        while counter % b == 0:
            t += 1
            counter //= b
        require(t <= j)
        length = width + t
        low = (j + u) % b**length
        require(low + 1 < b**length)
        edits[j] = (digits(low,b,length)+head, digits(low+1,b,length)+head)
    return a, seed, block+head, edits


def chain_counts(b, chain, width, level, starts=None):
    """Cyclic counts, optionally truncated at a specified number of starts."""
    a, seed, block, edits = chain_data(b, chain, width, level)
    counts = windows(block, b, width)
    all_counts = {seed: counts}
    for j in range(seed, level):
        counts = Counter({w:c*(a[j+1]//a[j]) for w,c in counts.items()})
        old, new = edits[j]
        counts.subtract(windows(old, b, width))
        counts.update(windows(new, b, width))
        require(all(count >= 0 for count in counts.values()))
        counts = +counts
        require(counts.total() == a[j+1])
        all_counts[j+1] = counts
    if starts is None:
        return counts
    require(0 <= starts <= a[level])
    prefix = Counter()
    for j in range(level-1,seed-1,-1):
        old, new = edits[j]
        edit_start = a[j+1]-(len(old)-width+1)
        affected = max(0, starts-edit_start)
        if affected:
            prefix.subtract(windows(old[:affected+width-1], b, width))
            prefix.update(windows(new[:affected+width-1], b, width))
        copies, starts = divmod(starts,a[j])
        prefix.update({w:c*copies for w,c in all_counts[j].items()})
    prefix.update(windows(block[:starts+width-1], b, width))
    require(all(count >= 0 for count in prefix.values()))
    return +prefix


def discrepancy_grid(b, width, counts):
    height = counts.total()
    scale = b**width
    values = [Fraction(0)]
    cumulative = 0
    for word, count in sorted(counts.items()):
        values.append(Fraction(cumulative, height) - Fraction(word, scale))
        cumulative += count
        values.append(Fraction(cumulative, height) - Fraction(word+1, scale))
    return min(values), max(values)


def chain_replay():
    for b, chain in ((2, lambda j: 2**j), (3, lambda j: 2*3**(j-1)),
                     (4, lambda j: factorial(j+1))):
        level = 5
        a = [chain(j) for j in range(1, level+2)]
        require(all(v % u == 0 and v >= 2*u for u,v in zip(a, a[1:])))
        for j in range(1, level+1):
            power = b**a[j-1]
            w = reflected_prefix(b, a[:j])
            require(w == j + reflect_low(b, a[:j], a[j-1]))
            prefix = sum((Fraction(1, b**h-1) for h in a[:j+1]), Fraction(0))
            tail = Fraction(4, b**(2*a[j]))
            require(int(prefix*power) == int((prefix+tail)*power) == w)
        for width in (1, 2, 3):
            block = digits(reflected_prefix(b, a[:level]), b, a[level-1])
            circular = block + block[:width-1]
            require(chain_counts(b, chain, width, level) == windows(circular, b, width))
            for starts in (0,1,13,a[level-2],a[level-1]-1,a[level-1]):
                actual = windows(circular[:starts+width-1], b, width)
                require(chain_counts(b, chain, width, level, starts) == actual)
        # The weighted period, reflected low columns, and each mean layer.
        for polynomial in (lambda k: k*k-k+1, lambda k: 3-k*k):
            for level in range(1,5):
                period = a[level-1]
                layers = tuple(a[:level])
                weight = [polynomial(j)-polynomial(j-1) for j in range(1,level+1)]
                num = polynomial(0)*((b**period-1)//(b-1))
                for c,step in zip(weight,layers):
                    num += c*((b**period-1)//(b**step-1))
                low = polynomial(level) + sum(
                    polynomial(sum(h % step == 0 for step in layers))*b**h
                    for h in range(1,period)
                )
                require(num == low)
                for step in layers:
                    require(sum(Fraction(b**(step-r),b**step-1) for r in range(1,step+1)) == Fraction(1,b-1))


def fermat_replay():
    width, level = 120, 109
    chain = lambda j: 2**j
    counts = chain_counts(2, chain, width, level)
    rmin, rmax = discrepancy_grid(2, width, counts)
    complement = Counter({2**width-1-w: c for w, c in counts.items()})
    fmin, fmax = discrepancy_grid(2, width, complement)
    require((fmin, fmax) == (-rmax, -rmin))
    error = Fraction(level + width + 1, 2**level)
    d = fmax - fmin
    require(Fraction("0.211806683357029269532497753") <= d - error)
    require(d + error + Fraction(2, 2**width) <= Fraction("0.211806683357029269532497755"))
    for actual, lower, upper in (
        (fmin,"-0.077727606073857491","-0.077727606073857489"),
        (fmax,"0.134079077283171778","0.134079077283171780"),
    ):
        require(Fraction(lower) < actual-error-Fraction(1,2**width))
        require(actual+error+Fraction(1,2**width) < Fraction(upper))

    cap = 512
    u = reflect_low(2, tuple(2**j for j in range(1, cap.bit_length() + 1)), cap)
    correction = Fraction(0)
    for r in range(1, 8):
        period = 2**r
        first = (-u - 1) % period + 1
        require(first >= r)
        correction += Fraction(2**(period-first), 2**period-1)
    literal = sum((Fraction(((k+u) & -(k+u)).bit_length()-1, 2**k)
                   for k in range(1, 129)), Fraction(0))
    require(correction - Fraction(1, 2**127) <= literal <= correction + Fraction(1, 2**7))
    f1 = Fraction(chain_counts(2, chain, 1, level)[0], 2**level)
    require(Fraction("0.462989253565433725275763") < f1 - error)
    require(f1 + error < Fraction("0.462989253565433725275764"))
    return fmin, fmax


@cache
def stoneham_mass(d, cut):
    if d == 0:
        return int(cut >= 0)
    if cut <= 0:
        return 0
    if cut >= d:
        return sign(d)
    if cut < 1:
        return 2**d * stoneham_mass(d, 2*cut)
    # Every branch that retains d doubles the cut and eventually terminates.
    return sum(comb(d,i) * 2**(d-i) * stoneham_mass(d-i, 2*(cut-i))
               for i in range(int(cut)+1))


@cache
def binomial_row_mod(degree, prime):
    # Expand (1+z)^degree modulo prime using its base-prime digits.
    # Only these exponents can survive when selecting the zero deficits.
    row = [(0, 1)]
    place = 1
    while degree:
        degree, digit = divmod(degree, prime)
        row = [(exponent + i * place, coefficient * comb(digit, i) % prime)
               for i in range(digit + 1) for exponent, coefficient in row]
        place *= prime
    return tuple(row)


@cache
def stoneham_mass_mod(degree, cut, prime):
    if degree == 0:
        return int(cut >= 0)
    if cut <= 0:
        return 0
    if cut >= degree:
        return sign(degree) % prime

    # Evaluate the zero-deficit recurrence at the original degree and cut.
    # Sparse binomial rows and modular powers keep even p^3-degree cases small.
    total = 0
    for zeros, coefficient in binomial_row_mod(degree, prime):
        if zeros > cut:
            break
        remaining = degree - zeros
        child = stoneham_mass_mod(remaining, 2 * (cut - zeros), prime)
        total += coefficient * pow(2, remaining, prime) * child
    return total % prime


def stoneham_orbit(d, p):
    first = ((d, 1, 1),)
    pending = [first]
    seen = {first}
    while pending:
        row = pending.pop()
        require(sum(c * stoneham_mass(e, Fraction(n)) for e,n,c in row) % p)
        for bit in (0,1):
            new = Counter()
            for e,n,c in row:
                if e == 0:
                    new[0, 0] += c
                    continue
                for j in range(n+1):
                    size, cut = e-j, 2*(n-j)+bit
                    weight = c * comb(e,j) * 2**size
                    if cut >= size:
                        new[0, 0] += sign(size) * weight
                    else:
                        new[size, cut] += weight
            dest = tuple((e,n,c % p) for (e,n),c in sorted(new.items()) if c % p)
            if dest not in seen:
                pending.append(dest)
                seen.add(dest)
    return len(seen)


def cubic_subgroup(p):
    o = order(2,p)
    group = {pow(2,j,p) for j in range(o)}
    choices = group | {0}
    require(all((-8+48*(1-c)) % p for c in choices))
    require(all((32-24*b+48*b*b*(1-c)) % p for b,c in product(group, choices)))
    for n in range(128,256):
        cut = Fraction(n,128)
        y = 2*(cut-1)
        if y == 0:
            simple = 32
        elif y >= 1:
            simple = -8+12*stoneham_mass(2,y)
        else:
            factor = 1
            while y < 1:
                y *= 2
                factor *= 2
            simple = 32-24*factor+12*factor**2*stoneham_mass(2,y)
        require(stoneham_mass(3,cut) == simple and simple % p)
    return o


def stoneham_retention_replay():
    cuts = tuple(Fraction(n, 128) for n in (128, 129, 144, 160, 191, 192, 193, 224, 255))
    # Calibrate the modular recurrence against integer evaluation on small degrees.
    for prime, seed in ((3, 2), (5, 3), (31, 3)):
        degree = seed * prime
        for cut in cuts:
            direct = stoneham_mass_mod(degree, cut, prime)
            require(direct == stoneham_mass(degree, cut) % prime)
            require(direct == stoneham_mass(seed, cut * Fraction(1, prime)) % prime)

    families = (1103, 2089, 178481)
    require(tuple(cubic_subgroup(p) for p in families) == (29,29,23))
    for prime in families:
        for r in (1, 2, 3):
            power = prime**r
            for cut in cuts:
                direct = stoneham_mass_mod(3 * power, cut, prime)
                reduced = stoneham_mass(3, cut * Fraction(1, power)) % prime
                require(direct == reduced != 0, ((prime, r, cut, direct, reduced)))
    print(f"Stoneham retention verified at {len(cuts)} cuts per family for r=1,2,3")


def audit():
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        require(not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))))
        require(not isinstance(node, ast.Div))


def main():
    audit()
    expected_orders = [
        ["3/4", 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
        [3, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3],
        ["7+", "5+", 5, 4, 5, 4, 4, 4, 4, 4, 4],
        ["7+", 5, 5, 7, 5, 5, 5, 5, 6, 5, 5],
        ["7+", "8+", "7+", "8+", 7, 6, 6, 6, 7, 6, 6],
        [7, "8+", 7, 8, 7, 10, 7, 7, 7, 7, 7],
    ]
    require(polynomial_order_table() == expected_orders)
    require(quadratic_pieces((2,3)) == [
        (0,Fraction(1,3),-1,0,Fraction(1,12)),
        (Fraction(1,3),Fraction(2,3),2,-2,Fraction(5,12)),
        (Fraction(2,3),1,-1,2,Fraction(-11,12)),
    ])
    require(quadratic_pieces((3,4))[1] == (Fraction(1,6),Fraction(1,2),3,-2,Fraction(1,4)))
    require(Fraction(1,6)**2 < Fraction(1,12) < Fraction(1,3)**2)
    require(Fraction(1,4)**2 != Fraction(1,12))
    rational_coefficient_phase()
    print("Polynomial-phase classification and binary quadratic exceptions verified", flush=True)
    mixed_clock_range()
    theta_family()
    for a,b in product(range(3), repeat=2):
        require(euler_cube(a,b) == ((12,30,30,0) if a else (36,0,0,36)))
    euler_modular_powers()
    rows = kempner_rows(3,8,974,2,486,1)
    require(len(set(rows)) == 4 and all(sum(row) == 243 for row in rows))
    require(any(row[0] == 23 for row in rows))
    collapsed_recurrences()
    chain_replay()
    fermat_replay()
    print("Theta, Euler, recurrence, chain and Fermat certificates verified", flush=True)
    require(stoneham_orbit(3,31) == 64)
    stoneham_retention_replay()


if __name__ == "__main__":
    main()
