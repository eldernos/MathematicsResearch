"""Exact finite replay of the Phase 62 numerator and signed-carry tests."""

import ast
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm, prod
from pathlib import Path
import sys


B = 16
PI_LAST = 384


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def audit():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source must use LF")
    forbidden = {"float", "complex", "eval", "exec", "__truediv__", "__float__"}
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Div, ast.Assert)), "unsafe arithmetic operation")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in forbidden, "inexact literal")
        for field in ("id", "attr", "name", "asname"):
            value = getattr(node, field, None)
            if isinstance(value, str):
                require(value not in forbidden, "unsafe operation name")


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def near(x):
    return floor(x + F(1, 2))


def sign(x):
    return int(x > 0) - int(x < 0)


def primes_through(limit):
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def beta(n):
    return F(1, 64 * (n + 1)**2)


def sigma(n):
    return F(1, 512 * (n + 1)**3)


def atan_heads(base, parity, last):
    count, power, total = 0, base, F(0)
    for n in range(last + 1):
        threshold = 2**14 * B**n * (n + 1)**3
        while power < threshold or count % 2 != parity:
            total += F((-1)**count, (2 * count + 1) * power)
            count += 1
            power *= base*base
        yield total


def bbp_coeff(n):
    j = 8*n
    return F(4, j + 1) - F(2, j + 4) - F(1, j + 5) - F(1, j + 6)


def round_row(bounds, head, den):
    low, high = bounds
    m, r = near(low), near(head)
    digit = floor(low) % B
    require(near(high) == m and floor(high) == floor(low), "rounding cell")
    require((head*den).denominator == 1 and den % 2, "odd numerator grid")
    return low - m, high - m, m, r, digit, (head*den).numerator, den


def gate(row):
    _, _, _, r, _, num, den = row
    x = num % (2*den)
    odd = den <= 2*x < 3*den
    require(odd == bool(r % 2), "rounded parity numerator class")
    y = num % (16*den)
    digit_one = 9*den <= 8*y <= 11*den
    return odd, digit_one


def pi_edges(rows, start):
    counts = Counter()
    scores = Counter()
    for n in range(start, len(rows)):
        pl, ph, pm, pr, _, _, _ = rows[n-1]
        el, eh, m, r, digit, _, _ = rows[n]
        c0, c1 = pm - pr, m - r
        require(c0 in (0, 1) and c1 in (0, 1), "crossing indicators")
        d, g = r - B*pr, m - B*pm
        require(-8 <= d <= 8 and -8 <= g <= 8, "signed increments")
        require((d + c1 - B*c0 - int(el < 0) + B*int(pl < 0)) % B == digit
                and (el < 0) == (eh < 0), "ordinary digit decoding")
        counts['enter'] += c0
        counts['leave'] += c1
        if c0:
            require((d, g, digit, c1) == (8, -8, 8, 0), "crossing successor")
        odd, digit_one = gate(rows[n])
        for h in range(-7, 8):
            w = sign(pl - F(h, 15))
            require(w == sign(ph - F(h, 15)), "absolute phase orientation")
            score = w*(d - h) + w*c1 - B*w*c0
            require(score == abs(g - h), "nonnegative oriented edge")
            if n % 2 == 0 and odd != bool(h % 2) and not (c0 or c1):
                require(score >= 1, "parity-gated mode escape")
                scores[h] += score
        if digit_one:
            require((d, g, digit, c0, c1) == (1, 1, 1, 0, 0), "guarded digit 1")
        if n % 2 == 0:
            counts['odd' if odd else 'even'] += 1
            counts['digit_one'] += digit_one
            counts['cross_even'] += bool(c0 or c1)
            if n in (48, 96, 192, 384):
                counts[('prefix', n)] = (counts['odd'], counts['even'], counts['digit_one'])
    return counts, min(scores.values(), default=0)


def protected_fibers(n, num, den, primes):
    band = prod(p for p in primes if 3*n < p <= 4*n
                or (4*n + 3 < p <= 8*n and p % 4 == 1))
    require(den % band == 0, "protected prime product")
    power = 9
    while 9*power <= 8*n + 1:
        power *= 9
    require((den // band) % power == 0, "independent 3-power in row LCM")
    stride = B*band
    if 4*stride > den:
        return 0
    for digit in range(B):
        low = F((8*digit + 1)*den, 8)
        candidate = num + stride*ceil(F(low - num, stride))
        require(low <= candidate <= low + F(den, 4), "compatible cell lift")
        require(gate((0, 0, 0, near(F(candidate, den)), 0, candidate, den))
                == (bool(digit % 2), digit == 1), "lifted numerator classes")
    return B


def circle():
    precision = PI_LAST + 32
    machin = [16*a - 4*b for a, b in zip(atan_heads(5, 0, precision),
                                         atan_heads(239, 1, precision))]
    low = machin[-1]
    high = low + F(sigma(precision), B**precision)
    spikes = (26, 48, 96, 192, 384, 768)
    control_lo = 3 + sum(F(8, B**p) for p in spikes)
    control_hi = control_lo + F(8, 15*B**1023)
    primes = primes_through(8*PI_LAST)
    head = F(0)
    den = 1
    lifts = {1: F(0), B: F(0)}
    control_dens = {1: 1, B: 1}
    entry = 24
    literal, control = [], []
    fibers = congruent_odd = 0
    for n in range(PI_LAST + 1):
        scale = B**n
        slot = bbp_coeff(n)
        head = B*head + slot
        new_entry = n == entry
        if new_entry:
            start, entry = entry, 3*entry // 2
            grid = prod(p for p in primes if entry < p <= 3*n)
            require(den % grid == 0, "factor-16 packet grid")
        den = lcm(den, slot.denominator)
        mach = scale*machin[n]
        pi_bounds = scale*low, scale*high
        require(mach < pi_bounds[0] <= pi_bounds[1] < mach + sigma(n), "absolute Machin tail")
        require(head < pi_bounds[0] <= pi_bounds[1] < head + beta(n), "literal BBP tail")
        row = round_row(pi_bounds, head, den)
        literal.append(row)
        if n >= 24:
            mixed_den = lcm(den, machin[n].denominator)
            sparse_bounds = scale*control_lo, scale*control_hi
            for step in lifts:
                previous = B*lifts[step]
                lift = previous
                if new_entry:
                    a = near(F(scale*grid, step)*(control_lo - high))
                    require(a == near(F(scale*grid, step)*(control_hi - low)), "stable packet")
                    lift = F(step*a, grid)
                lifts[step] = lift
                control_dens[step] = lcm(control_dens[step], (slot + lift - previous).denominator)
                require(den == control_dens[step], "control row LCM")
                require(mach - head - lift > beta(n), "unadjusted Machin control veto")
                bound = F(step*B**(n-start), 2*grid)
                require(max(abs(scale*(control_lo - high) - lift),
                            abs(scale*(control_hi - low) - lift)) <= bound, "packet error")
                sparse_row = round_row(sparse_bounds, head + lift, den)
                if step == B:
                    require((mixed_den*lift) % B == 0, "mod-16 raw mixed numerator")
                    congruent_odd += int(n % 2 == 0 and gate(sparse_row)[0])
                else:
                    control.append(sparse_row)
            fibers += protected_fibers(n, row[-2], den, primes)
        else:
            control_dens = dict.fromkeys(lifts, den)
            control.append(None)
    counts, score = pi_edges(literal, 1)
    sparse, _ = pi_edges(control, 25)
    for cut in (48, 96, 192, 384):
        odd, even, one = counts['prefix', cut]
        require(8*min(odd, even) >= cut, "finite parity inequality")
        print("pi prefix", cut, "even rows: odd/even quotient, guarded 1", odd, even, one)
    require(sparse['odd'] == sparse['digit_one'] == 0, "sparse control passed parity/digit target")
    print("pi literal minimum corrected gated score", score, "protected fiber cells", fibers)
    print("pi BA-278 even rows: odd/even quotient, guarded 1", sparse['odd'], sparse['even'],
          sparse['digit_one'], "crossing charges", sparse['enter'], sparse['leave'],
          "factor-16-grid odd quotients", congruent_odd)


def binary_chain_parameters(exponent):
    # log(2) = 2*atanh(1/3), with a positive geometric remainder bound.
    terms = 24
    low = sum(F(2, (2*j + 1)*3**(2*j + 1)) for j in range(terms))
    high = low + F(9, 4*(2*terms + 1)*3**(2*terms + 1))
    start = ceil((exponent*low)**2)
    require(start == ceil((exponent*high)**2), "seed enclosure")
    ratios = [F(1 << exponent, 3*(exponent*x)**3) for x in (low, high)]
    q = floor(ratios[0]).bit_length() - 1
    require(F(2)**q <= ratios[1] <= ratios[0] < F(2)**(q+1), "restart enclosure")
    return start, q - 1


def factorial_cell(bits):
    n, top, den = 0, 1, 1
    while den.bit_length() < bits + 10:
        n += 1
        top, den = n*top + 1, n*den
    cell = (top << bits) // den
    require(cell == ((top + 1) << bits) // den, "factorial prefix and positive tail")
    return cell


def e_columns(bit_limit):
    columns = []
    a, b, p, q = 0, 1, 1, 0
    while q.bit_length() < bit_limit:
        i = len(columns)
        digit = 2 if i == 0 else 2*((i+1)//3) if i % 3 == 2 else 1
        a, b, p, q = p, q, a + digit*p, b + digit*q
        require(a*q-b*p == (-1)**i, "CF determinant")
        columns.append((p, q))
    older, last = 1, 1
    for m in range(1, (len(columns)-2)//3 + 1):
        high = (4*m+2)*last + older
        require(tuple(q for p, q in columns[3*m-1:3*m+2])
                == ((high-last)//2, (high+last)//2, high), "Euler triple identity")
        older, last = last, high
    return columns


def prefix_row(cell, bits, u, width):
    unit = 1 << width
    index = cell >> (bits-u-width)
    m = (index + unit//2) // unit
    low = F(index-m*unit, unit)
    high = low + F(1, unit)
    require(-F(1, 2) <= low < high <= F(1, 2), "nearest integer box")
    distance_low = max(0, low, -high)
    distance_high = max(abs(low), abs(high))
    hit = 3*distance_low >= 1
    require(hit or 3*distance_high < 1, "first hit unresolved")
    return m, low, high, hit


def gamma_upper(u):
    return F(2, 3*2**(7*u//8))


def gamma_lower(u):
    return F(2, 3*2**((7*u+7)//8))


def carry_count(boxes, u, v, hit, restart, gamma):
    scale, weight = 1 << (v-u), 1 << restart
    low = max(F(weight, 3), *(lo for lo, hi in boxes))
    hit_high = F(weight, 2) if hit == u else F(2*weight, 3)
    high = min(hit_high, scale*gamma(u), *(hi for lo, hi in boxes))
    if low > high:
        return 0, None
    first = floor(low - gamma(v)) + 1
    last = ceil(high + gamma(v)) - 1
    return max(0, last-first+1), first


def signed_box(lo, hi, direction, scale, shift=0):
    if direction > 0:
        return shift+scale*lo, shift+scale*hi
    return shift-scale*hi, shift-scale*lo


def matching(reject, limit):
    edges = []
    for i in range(limit):
        if (not edges or edges[-1] + 1 < i) and reject(i):
            edges.append(i)
    return edges


def euler_literal(exponent):
    horizon = 1 << exponent
    start, restart = binary_chain_parameters(exponent)
    require(restart >= 1, "positive greedy restart")
    bits, width = horizon + 64, 32
    cell = factorial_cell(bits)
    columns = e_columns(horizon+16)
    qs = [q**16 for _, q in columns]

    def departure(u):
        return prefix_row(cell, bits, u, width)

    def hop(u):
        t = u
        while not departure(t)[3]:
            t += 1
        return t, t + restart

    def cf_box(u, v, anchor, direction):
        k = bisect_right(qs, 1 << (15*u)) - 1
        ends = [F(direction*((p << v)-anchor*q), q) for p, q in columns[k+4:k+6]]
        require(len(ends) == 2, "CF enclosure columns")
        return min(ends), max(ends)

    def check_edge(u, t, v, gamma=gamma_upper):
        m, lo, hi, _ = departure(u)
        mv, vlo, vhi, _ = departure(v)
        direction = sign(lo) or sign(hi)
        require(lo*hi >= 0 and direction != 0, "departure sign")
        scale = 1 << (v-u)
        anchor = m*scale
        carry = direction*(mv-anchor)
        boxes = [signed_box(lo, hi, direction, scale), signed_box(vlo, vhi, direction, 1, carry),
                 cf_box(u, v, anchor, direction), cf_box(v, v, anchor, direction)]
        require(max(a for a, _ in boxes) <= min(b for _, b in boxes), "CF/factorial overlap")
        require(carry >= 0, "oriented first-hit carry")
        return carry_count(boxes, u, v, t, restart, gamma)[0]

    starts, rejected = [], []
    u = start
    while u < horizon - 1:
        starts.append(u)
        t, v = hop(u)
        if v < horizon - 1:
            rejected.append(check_edge(u, t, v) == 0)
        u = v
    selected = matching(rejected.__getitem__, len(rejected))
    require(sum(rejected) == len(starts)-1 and len(selected) == len(starts)//2,
            "literal finite edge count")
    print("e literal complete binary", horizon, "seed/K", start, restart, "J/R/matching",
          len(starts), sum(rejected), len(selected), "terminal", u)
    t, v = hop(2)
    require(v == 5 and check_edge(2, t, v, gamma_lower) == 1, "literal double-exception fixture")
    for row in (2, v):
        _, lo, hi, _ = departure(row)
        require(max(abs(lo), abs(hi)) < gamma_lower(row), "literal strict exceptional end")
    t, w = hop(v)
    require(check_edge(v, t, w) == 0, "successor rejection after an exceptional departure")
    print("e literal auxiliary seed 2: retained edge 2->5, rejected edge", f"5->{w}")


def spike_rows(first, last):
    t, z = 0, F(1)
    ratio = F(33, 32)
    for j in range(1, last + 1):
        while z*ratio <= j:
            z *= ratio
            t += 1
        if j >= first:
            require(t <= j, "nonnegative spike scale")
            yield j, t, floor(F(6, 5)*z*(1 << (j-t)))


def euler_control():
    # A complete finite chain on (1) of Phase 61 with the series started at j=170.
    exponent = 16
    horizon = 1 << exponent
    start, restart = binary_chain_parameters(exponent)
    spikes = [n for _, _, n in spike_rows(170, 185)]
    bits, width = next(n for n in spikes if n >= horizon) + 64, 32
    cell = sum(1 << (bits-n) for n in spikes if n <= bits)
    require(spikes[-1] > bits, "truncated sparse series has later spikes")
    starts, rejected = [], []
    u = start
    for i, spike in enumerate(spikes):
        starts.append(u)
        t, v = spike-1, spike-1+restart
        require(u < t and t >= 1, "control start/hit ordering")
        m, _, _, hit = prefix_row(cell, bits, u, width)
        require(not hit and prefix_row(cell, bits, t, width)[3], "control hit")
        # The next spike is the only possible first hit in this interval.
        prior, lo, hi, _ = prefix_row(cell, bits, t-1, width)
        require(prior == m << (t-1-u) and 0 <= lo < hi < F(1, 3), "pre-hit upper bound")
        if v >= horizon - 1:
            break
        mv, _, _, _ = prefix_row(cell, bits, v, width)
        scale = 1 << (v-u)
        carry = mv - m*scale
        require(carry == 1 << (restart-1), "BA-285 literal moving carry")
        lo = F(1, 1 << (spike-u))
        vlo = F(1, 1 << (spikes[i+1]-v))
        hi, vhi = 2*lo, 2*vlo
        boxes = [signed_box(lo, hi, 1, scale), signed_box(vlo, vhi, 1, 1, carry)]
        outer = carry_count(boxes, u, v, t, restart, gamma_upper)
        inner = carry_count(boxes, u, v, t, restart, gamma_lower)
        require((outer[0] == 0 and inner[0] == 0) or outer == inner == (1, carry),
                "BA-285 interval rule unresolved")
        rejected.append(outer[0] == 0)
        u = v
    selected = matching(rejected.__getitem__, len(rejected))
    require(0 < sum(rejected) < len(rejected), "control exercises rejects and surviving carries")
    print("e BA-285 complete binary", horizon, "seed/K", start, restart, "J/R/matching",
          len(starts), sum(rejected), len(selected), "terminal", v)


def compressed_euler_control():
    # Same Phase 61 orbit at all these starts on the complete horizon 2^68100.
    exponent = 68100
    seed, restart = binary_chain_parameters(exponent)
    early = list(spike_rows(170, 210))
    i = next(i for i, (_, _, n) in enumerate(early) if seed < n-1)
    require(i > 0 and early[i-1][2] <= seed and early[i][2]//32-2 > restart+2,
            "early alignment and permanent gap margin after the actual seed")
    weight = 1 << restart
    carry = weight//2
    require(F(weight, 3) < carry and carry+1 < F(2*weight, 3), "positive carry in first-hit band")
    previous = None
    flags = []
    for j, t, spike in spike_rows(65000, 68001):
        power = 1 << (j-t)
        u = spike + restart - 1
        require(u.bit_length() < exponent, "aligned departures inside the horizon")
        if j <= 68000:
            lo, hi = 17*power//16, 73*power//64
            d = j-t
            require(16*(d+4)*(lo+4) < 15*u < 16*d*(hi-4), "real Euler label bounds")
            require(7*hi < 8*power and lo > power, "off annuli and dyadic powers")
            require(2*d*(lo-power) > power and (d+1)*(2*power-hi) > power,
                    "outside both adjacent dyadic tube bounds")
        if previous is not None:
            old_t, old_u = previous
            gap = spike-old_u
            require(gap > restart+3, "only the next spike can be the first hit")
            # Signed error is in (2^-gap, 2^(1-gap)); compare to both threshold bounds.
            if t == old_t:
                require(gap-1 >= (7*old_u+7)//8 + 1, "inside the stricter exception band")
                flags.append(True)
            else:
                require(t == old_t+1 and gap <= 7*old_u//8, "outside even the wider band")
                flags.append(False)
        previous = t, u
    # At a doubling/doubling edge the unique feasible carry from the sparse
    # successor box is 2^(K-1). The positive successor remainder is strictly
    # below gamma_lower(v), so the same integer-box test passes. A reset
    # endpoint excludes the double exception even with gamma_upper.
    rejected = [not (a and b) for a, b in zip(flags, flags[1:])]
    selected = matching(rejected.__getitem__, len(rejected))
    require(flags.count(False) == 1 and sum(rejected) == 2, "two reset incidences")
    print("e BA-285 compressed departures 65000..68000: covered/R/matching",
          0, sum(rejected), len(selected), "constant positive carry 2^(K-1)")


def main():
    sys.stdout.reconfigure(newline="\n")
    audit()
    circle()
    euler_literal(14)
    euler_control()
    compressed_euler_control()


if __name__ == "__main__":
    main()
