"""Exact replay for Phase 63, Wave II, B × D."""

import ast
import sys
from fractions import Fraction as F
from math import factorial, gcd, lcm, prod
from pathlib import Path


HALF = F(1, 2)
UNIT = 1 << 224
PRIMES = (17, 89, 137, 193, 233, 241, 257, 313, 353, 401)
SIGNS = {1: 4, 4: -2, 5: -1, 6: -1}


class Failure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Failure(message)


def rejects(action, label):
    try:
        action()
    except Failure:
        return
    raise Failure(f"accepted negative fixture: {label}")


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "__import__"}
    nodes = list(ast.walk(ast.parse(source)))
    guarded = set()
    for node in nodes:
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            require(len(node.args) in (2, 3) and not node.keywords, "pow arity")
            exponent = node.args[1]
            require(isinstance(exponent, ast.Call) and isinstance(exponent.func, ast.Name)
                    and exponent.func.id == "nonnegative", "unchecked pow exponent")
            guarded.add(node.func)
    for node in nodes:
        require(not isinstance(node, (ast.Div, ast.Assert)), "division or assertion")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (int, bool, str, bytes, type(None)), "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            names = (getattr(node, field, None) for field in ("id", "attr", "name", "asname"))
            require(all(name not in forbidden for name in names), "forbidden name")
            if isinstance(node, ast.Name) and node.id == "pow":
                require(node in guarded, "unguarded pow reference")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exponent = node.right
            require(isinstance(exponent, ast.Constant) and type(exponent.value) is int
                    and exponent.value >= 0, "unchecked power exponent")


def nonnegative(exponent):
    require(type(exponent) is int and exponent >= 0, "negative or noninteger exponent")
    return exponent


def power(base, exponent, modulus=None):
    if modulus is None:
        return pow(base, nonnegative(exponent))
    return pow(base, nonnegative(exponent), modulus)


def self_check():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source, "source line endings")
    audit(source)
    fixtures = ("0.5", "1j", "float(2)", "complex(1)", "a / b", "assert True",
                "eval('0')", "exec('0')", "__import__('math')", "2 ** -1",
                "2 ** (1 - 2)", "pow(2, -1, 7)", "alias = pow",
                "from builtins import float as hidden")
    for fixture in fixtures:
        rejects(lambda: audit(fixture), fixture)
    rejects(lambda: power(2, -1), "runtime exponent")
    rejects(lambda: power(2, -1, 7), "runtime modular exponent")
    rejects(lambda: require(False, "active"), "active requirement")
    print("AST audit: 14 negative source fixtures and 3 active failures")


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def nearest(value):
    return floor(value + HALF)


def sign(value):
    return (value > 0) - (value < 0)


def strict_floor(low, high):
    result = floor(low)
    require(result < low <= high < result + 1, "floor clearance")
    return result


def recover(low, high, cap, denominator, modulus=1, residue=0):
    require(0 < cap <= F(modulus, denominator), "lattice spacing")
    index = strict_floor(F(denominator * low - residue, modulus),
                         F(denominator * high - residue, modulus))
    head = F(residue + modulus * index, denominator)
    require(0 < low - head <= high - head < cap, "unadjusted residual")
    return head


def mixed_guard(head, companion, period, left, right, cap):
    common = lcm(head.denominator, companion.denominator)
    gap = common * (companion - head)
    residue = (common * companion) % (period * common)
    require(0 < gap < common * cap, "mixed-numerator clearance")
    answer = common * left <= residue - gap <= common * right
    require(answer == (left <= head % period <= right), "mixed-numerator guard wrap")
    if left + cap <= F(residue, common) <= right:
        require(answer, "companion-only sufficient guard")
    return answer


def score_edge(base, first, last, modes):
    previous_head, previous_nearest, previous_interval = first
    head, absolute_nearest, interval = last
    r0, r1 = nearest(previous_head), nearest(head)
    x0, x1 = previous_nearest - r0, absolute_nearest - r1
    require(x0 in (0, 1) and x1 in (0, 1), "crossing size")
    d = r1 - base * r0
    g = absolute_nearest - base * previous_nearest
    require(g == d + x1 - base * x0, "crossing endpoints")
    require((g - d - x1) % 2 == 0, "predecessor parity")
    previous_low, previous_high = previous_interval
    low, high = interval
    for h in modes:
        center = F(h, base - 1)
        lo, hi = previous_low - previous_nearest - center, previous_high - previous_nearest - center
        require(hi < 0 or lo > 0, "signed orientation clearance")
        orientation = sign(lo)
        require(-1 < low - absolute_nearest - center <= high - absolute_nearest - center < 1,
                "last phase radius")
        correction = orientation * (x1 - base * x0)
        require(orientation * (d - h) + correction == abs(g - h), "signed score")
        if correction:
            require(orientation * (d - h) != abs(g - h), "missing correction fixture")
    return g, x0, x1


def synthetic_crossings():
    for base in (4, 16):
        e = F(1, 1001)
        x = HALF + e
        values = (F(x, base), x, base * x, base * base * x)
        tails = (e, 2 * e, e, e)
        rows = [(value - tail, nearest(value), (value, value))
                for value, tail in zip(values, tails)]
        modes = range(1 - base // 2, base // 2)
        require(score_edge(base, rows[0], rows[1], modes)[1:] == (0, 1), "current crossing")
        require(score_edge(base, rows[1], rows[2], modes) == (-base // 2, 1, 0),
                "predecessor crossing")
        require(score_edge(base, rows[2], rows[3], modes)[1:] == (0, 0), "crossing separation")
        step, factor = 1, base
        while factor * 3 * e <= HALF:
            absolute = factor * x
            require(absolute % 1 == factor * e < HALF, "separated half-integer crossing")
            require(nearest(absolute) == nearest(absolute - e), f"synthetic gap at step {step}")
            step += 1
            factor *= base
    print("crossing fixtures: both endpoints, bases 4 and 16")


class Arctan:
    def __init__(self, base, parity):
        self.base = base
        self.terms = 0
        self.partial = F(0)
        if parity:
            self.extend()

    def omitted(self):
        exponent = 2 * self.terms + 1
        return F(1, exponent * power(self.base, exponent))

    def extend(self):
        self.partial += (1 - 2 * (self.terms % 2)) * self.omitted()
        self.terms += 1

    def reach(self, threshold):
        while power(self.base, 2 * self.terms + 1) < threshold:
            self.extend()
            self.extend()


def machin(pair, scale, threshold):
    five, big = pair
    five.reach(threshold)
    big.reach(threshold)
    low = scale * (16 * five.partial - 4 * big.partial)
    return low, low + scale * (16 * five.omitted() + 4 * big.omitted())


def weights(degree, a, b):
    p = [j * (degree + 1 - j) for j in range(1, degree + 1)]
    corr = [sum(x * y for x, y in zip(p, p[k:])) for k in range(degree + 2)]
    return [a * (corr[abs(k - 1)] + corr[k + 1]) - b * corr[k] for k in range(degree + 1)]


def minorants(pi_low, pi_high):
    require(F(157, 50) < pi_low < pi_high < 4, "pi sign bounds")
    require(pi_high - pi_low < F(1, UNIT), "angle precision")
    require(UNIT * 4**130 < factorial(130), "cosine remainder")
    results = []
    for degree, a, b, expected in ((16, 55, 108, (4896, 663408, 5486784)),
                                   (64, 1250, 2497, (1629056, 3140151872, 100811302592))):
        t = F(157, 50 * degree)
        threshold = F(b, 2 * a)
        require(1 - t**2 * HALF + F(t**4, 24) < threshold, "exterior cosine sign")
        require(1 - HALF * F(4, 2 * degree)**2 > threshold, "interior cosine sign")
        require(F(degree - 1, 2 * degree) < HALF, "interior polynomial nonvanishing")
        w = weights(degree, a, b)
        require(all(k % degree for k in range(1, degree)), "grid aliases a lower frequency")
        require(all(c > 0 for c in w), "Fourier coefficient signs")
        require((w[0], sum(w[1:]), sum(k * c for k, c in enumerate(w))) == expected,
                "Fourier coefficient sums")
        results.append(w)
        print(f"minorant degree {degree}: mean {w[0]}, peak {w[0] + 2 * sum(w[1:])}")
    return results


def value_bound(phase, center, w, pi_low):
    centered = phase - center
    centered -= nearest(centered)
    angle = floor(2 * centered * pi_low * UNIT)
    square = angle**2 // UNIT
    term = cosine = UNIT
    for k in range(1, 65):
        term = term * square // (UNIT * (2 * k - 1) * (2 * k))
        cosine += (1 - 2 * (k % 2)) * term
    cosine = max(-UNIT, min(UNIT, cosine))
    older, last = UNIT, cosine
    err_older, err_last = 0, 4096
    value = w[0] * UNIT + 2 * w[1] * last
    error = 2 * w[1] * err_last
    for coefficient in w[2:]:
        current = 2 * cosine * last // UNIT - older
        current = max(-UNIT, min(UNIT, current))
        err_current = 2 * err_last + err_older + 8193
        value += 2 * coefficient * current
        error += 2 * coefficient * err_current
        older, last = last, current
        err_older, err_last = err_last, err_current
    return value - error, value + error


def grid_taylor(cut, unit, after=0):
    low = sum((unit >> k) // k for k in range(after + 1, cut + 1))
    return low, low + cut - after


def grid_atanh(cut, unit):
    low = 0
    term = 2 * unit // 3
    for k in range(1, cut + 1, 2):
        low += term // k
        term //= 9
    return low, low + (cut + 1) // 2


def ln_packet(q):
    end = 3 * q - 1
    lattice = lcm(*range(1, end + 1))
    two = lattice & -lattice
    odd = lattice // two
    cut = end + lattice.bit_length() + 5
    last_odd = cut | 1
    unit = 1 << (cut + 3 * cut.bit_length() + 20)
    atanh_low, atanh_high = grid_atanh(last_odd, unit)
    tail_units = ceil(F(unit >> cut, cut + 1))
    tay_low, tay_high = grid_taylor(cut, unit)
    require(0 < atanh_low - tay_high <= atanh_high - tay_low < tail_units, "prefix order")
    suffix_low, suffix_high = grid_taylor(cut, unit, end)
    slots = set()
    k = 3
    while k <= q:
        slots.add(k)
        k *= 3
    core = sum((F(1, k << k) for k in slots), F(0))
    scale = 1 << end
    lo = F((atanh_low - suffix_high) * scale, unit) - scale * core
    hi = F((atanh_high - suffix_low) * scale, unit) - scale * core
    cap = F(1, 16 * (cut + 1) * lattice)
    head = recover(lo, hi, cap, lattice)
    exact = 0
    for k in range(1, end + 1):
        exact = 2 * exact + (0 if k in slots else lattice // k)
    require(head == F(exact, lattice), "terminal retained Taylor numerator")
    dyadic = F(exact * power(odd, two // 2 - 1, two) % two, two)
    require(recover(lo - dyadic, hi - dyadic, cap, odd) + dyadic == head, "odd affine lattice")
    rejects(lambda: require(0 < lo - head - scale * F(1, 4) < cap, "shifted terminal"),
            "ln2 terminal dyadic shift")
    numerator = exact + scale * core * lattice
    require(numerator.denominator == 1, "restored Taylor lattice")
    numerator = numerator.numerator
    rows = []
    for i in range(end, q, -2):
        scaled_unit = unit >> i
        absolute = F(atanh_low, scaled_unit), F(atanh_high + tail_units, scaled_unit)
        taylor = F(tay_low, scaled_unit), F(tay_high + tail_units, scaled_unit)
        head = F(numerator, lattice)
        local_low = sum((1 << (64 - j)) // (i + j) for j in range(1, 65))
        local = head + F(local_low, 1 << 64), head + F(local_low + 65, 1 << 64)
        p = strict_floor(absolute[0] + HALF, absolute[1] + HALF)
        digit = strict_floor(4 * absolute[0], 4 * absolute[1]) % 4
        for a, b in (taylor, local):
            require(strict_floor(a + HALF, b + HALF) == p, "ln2 independent roundings")
            require(strict_floor(4 * a, 4 * b) % 4 == digit, "ln2 independent digits")
        require(0 < local[0] - head < local[1] - head < F(1, i + 1), "Taylor tail")
        rows.append((head, p, absolute, digit))
        if i > q + 1:
            for slot in (i, i - 1):
                numerator, rem = divmod(numerator - lattice // slot, 2)
                require(rem == 0, "terminal backward recurrence")
    return rows[::-1]


def verify_ln(w, pi_low):
    for q in (81, 729):
        totals = [0, 0]
        edges = []
        guards = crossings = 0
        for packet in (q, 3 * q):
            rows = ln_packet(packet)
            for first, last in zip(rows, rows[1:]):
                head, _, _, digit = first
                g, x0, x1 = score_edge(4, first[:3], last[:3], (0, 1, -1))
                edges.append(g)
                crossings += x0
                if F(25, 64) <= head % 1 <= F(29, 64):
                    require(digit == 1 and g == 2 and x0 == x1 == 0, "ln2 guard")
                    guards += 1
                lo, hi = value_bound(head % 1, F(27, 64), w, pi_low)
                totals[0] += lo
                totals[1] += hi
        counts = tuple(sum(g != h for g in edges) for h in (0, 1, -1))
        moments = tuple(sum((g - h)**2 for g in edges) for h in (0, 1, -1))
        peak = w[0] + 2 * sum(w[1:])
        require(totals[1] <= UNIT * peak * guards and guards <= min(counts), "ln2 sum transfer")
        print(f"ln2 q={q}: counts={counts} moments={moments} guards={guards} crossings={crossings} "
              f"score=[{totals[0] // UNIT},{ceil(F(totals[1], UNIT))}]")


def beta(n):
    return F(1, 64 * (n + 1)**2)


def epsilon(n):
    return F(1, 1024 * (n + 1)**3)


def bbp(j):
    num = 120 * j**2 + 151 * j + 47
    den = (2 * j + 1) * (4 * j + 3) * (8 * j + 1) * (8 * j + 5)
    c = F(num, den)
    denominators = (8 * j + 1, 8 * j + 4, 8 * j + 5, 8 * j + 6)
    expanded = sum((F(SIGNS[d % 8], d) for d in denominators), F(0))
    require(c == expanded and c.denominator % 2 == 1, "odd BBP coefficient")
    if j:
        require(F(120, 2457 * j**2) < c < F(15, 64 * j**2) - F(1, 32 * j**3),
                "BBP coefficient envelope with strict slack")
    return c


def verify_pi(w, pi_low, end):
    pair = Arctan(5, 0), Arctan(239, 1)
    rows = []
    head, lattice, scale = F(0), 1, 1
    blocks = [[0, 0, 0, 0, 0, 0] for _ in range(2)]
    guards = []
    coefficients = [bbp(j) for j in range(end + 3)]
    for n in range(end + 1):
        coefficient = coefficients[n]
        head = 16 * head + coefficient
        lattice = lcm(lattice, coefficient.denominator)
        lo, hi = machin(pair, scale, (1 << 14) * scale * (n + 1)**3)
        cap = beta(n)
        require(0 < hi - lo < F(1, 512 * (n + 1)**3), "Machin width")
        require(2 * epsilon(n) < lo - head < hi - head < cap - 2 * epsilon(n), "BBP tail slack")
        three = 1
        while lattice % (3 * three) == 0:
            three *= 3
        modulus = 16 * (lattice // three)
        numerator = (lattice * head).numerator
        require(recover(lo, lo, cap, lattice, modulus, numerator % modulus) == head,
                "Machin reconstruction on raw coset")
        a = head + F(coefficients[n + 1], 16) + F(coefficients[n + 2], 256)
        b = a + F(beta(n + 2), 256)
        p = strict_floor(lo + HALF, hi + HALF)
        digit = strict_floor(lo, hi) % 16
        require(p == strict_floor(a + HALF, b + HALF) and digit == strict_floor(a, b) % 16,
                "independent BBP tail decisions")
        hit = mixed_guard(head, lo, 16, F(9, 8), F(11, 8), cap)
        rows.append((head, p, (lo, hi), lattice))
        if n:
            g, x0, x1 = score_edge(16, rows[-2][:3], rows[-1][:3], range(-7, 8))
            if hit:
                require(digit == g == 1 and x0 == x1 == 0, "pi guarded digit")
                guards.append(n)
            block = blocks[(n - 1) // 192]
            block[3] += x1
            if n % 2 == 0:
                block[nearest(head) % 2] += 1
                block[2] += hit
                lower, upper = value_bound(F(head % 16, 16), F(5, 64), w, pi_low)
                block[4] += lower
                block[5] += upper
        scale *= 16
    for k, (even, odd, hit, crossings, low, high) in enumerate(blocks):
        require(high <= UNIT * (w[0] + 2 * sum(w[1:])) * hit, "BBP minorant bound")
        print(f"pi block {k + 1}: odd={odd} even={even} guards={hit} crossings={crossings} "
              f"score=[{low // UNIT},{ceil(F(high, UNIT))}]")
    print(f"pi all guarded rows: {guards}")
    return rows


def leading_power(p, n):
    w = 1
    while w * p <= 8 * n + 1:
        w *= p
    return w


def unit_tables():
    tables = {}
    for p in PRIMES:
        require(p % 8 == 1 and all(p % j for j in range(2, p)), "BBP sieve prime")
        require(power(2, (p - 1) // 2, p) == 1, "BBP exponent reduction")
        accum = 0
        events = []
        for t in range(1, p):
            r = t % 8
            if r in SIGNS:
                inverse = power(t * power(16, (t - r) // 8, p), p - 2, p)
                accum = (accum + SIGNS[r] * inverse) % p
                require(accum != 0, "BBP leading-pole unit")
                events.append((t, r, accum))
        tables[p] = events
    require(sum(2 * ((31 + p) // p) for p in PRIMES) == 22, "sieve union bound")
    product = prod(PRIMES)
    require(prod(leading_power(p, 64) for p in PRIMES) > (1 << 20) * 4096**4,
            "grid bound below 4096")
    require((8 * 4096)**10 > (1 << 20) * 4096**4 * product, "grid bound above 4096")
    print(f"BBP sieve: {sum(map(len, tables.values()))} nonzero prefixes; at most 22 of 32 excluded")
    return tables


def model_interval(end):
    prefix = 80
    unit = power(16, end + 80)
    low, high = machin((Arctan(5, 0), Arctan(239, 1)), 1, 32 * unit)
    denominator = power(16, prefix)
    start = strict_floor(low * denominator, high * denominator)
    lower = F(start - 1, denominator)
    k = 9
    while k**2 + 1 <= end + 80:
        lower += F(1, power(16, k**2 + 1))
        k += 1
    upper = lower + F(1, unit)
    delta = lower - high, upper - low
    require(-2 * F(1, denominator) < delta[0] <= delta[1] < 0, "square control below pi")
    require(2 * F(power(16, 63), denominator) < epsilon(63), "pre-update slack")
    return (lower, upper), delta


def choose_update(m, stop, scale, delta, tables):
    prime_powers = {p: leading_power(p, m) for p in PRIMES}
    grid = prod(prime_powers.values())
    require(grid > (1 << 20) * m**4, "sparse grid density")
    target = strict_floor(F(grid * scale * delta[0], 16), F(grid * scale * delta[1], 16))
    forbidden = []
    for p, w in prime_powers.items():
        require(8 * (stop - m) < w - 7, "pole event spacing")
        current = set()
        for i in range(m, stop):
            if leading_power(p, i) != w:
                continue
            terms = [val for t, r, val in tables[p] if t * w <= 8 * i + r]
            require(terms, "no BBP leading pole")
            conversion = (scale // 16) * (grid // w)
            current.add(-terms[-1] * conversion % p)
        require(len(current) <= 2, "too many residues excluded")
        forbidden.extend((p, residue) for residue in current)
    choices = [u for u in range(target - 15, target + 17)
               if all(u % p != residue for p, residue in forbidden)]
    require(len(choices) >= 10, "empty or too small sieve")
    return F(16 * choices[0], grid * scale), grid


def verify_control(rows):
    tables = unit_tables()
    end = len(rows) - 1
    (low, high), delta = model_interval(end)
    correction = F(0)
    prev_difference = F(0)
    next_update, updates, odd, hits, rejections = 64, 0, 0, 0, 0
    previous_head = F(0)
    scale = 1
    for n, (literal, literal_nearest, (machin_low, _), lattice) in enumerate(rows):
        update = n == next_update
        if update:
            next_update = n + 1 + (n.bit_length() - 1) // 4
            correction, _ = choose_update(n, next_update, scale, delta, tables)
            updates += 1
        difference = scale * correction
        require(max(abs(difference - scale * delta[0]), abs(difference - scale * delta[1]))
                < epsilon(n), "square-control approximation")
        head = literal + difference
        increment = head - 16 * previous_head
        require(increment > 0, "projected coefficients positive")
        literal_increment = literal - 16 * (previous_head - prev_difference)
        require(update or increment == literal_increment, "changed coefficient outside update slots")
        if n:
            require(abs(increment - literal_increment) < epsilon(n) + 16 * epsilon(n - 1),
                    "projected coefficient perturbation")
        numerator, original = lattice * head, lattice * literal
        require(numerator.denominator == original.denominator == 1, "lattice integrality")
        numerator, original = numerator.numerator, original.numerator
        factors = [leading_power(p, n) for p in PRIMES]
        grid = prod(factors)
        require(lattice % grid == 0 and (numerator - original) % (16 * (lattice // grid)) == 0,
                "raw mod-16 and complementary congruence")
        require(gcd(numerator, lattice) == gcd(original, lattice), "exact reduced BBP denominator")
        for p, w in zip(PRIMES, factors):
            if w > 1:
                require(numerator % p != 0 and original % p != 0, "projected BBP unit")
        model_lo, model_hi = scale * low, scale * high
        require(0 < model_lo - head < model_hi - head < beta(n), "projected BBP tail")
        gap = machin_low - head
        admits = 0 < gap < beta(n)
        if n >= 81:
            p = strict_floor(model_lo + HALF, model_hi + HALF)
            require(p == nearest(head), "projected no crossing beyond prefix")
            require(not admits, "unadjusted Machin rejects fixed model")
            hit = F(9, 8) <= head % 16 <= F(11, 8)
            require(not hit, "square model avoids guarded hex-1")
            hits += hit
            if n % 2 == 0:
                odd += p % 2
            require(abs(p - model_lo) < F(1, 15) and abs(p - model_hi) < F(1, 15),
                    "square model narrow phase")
        else:
            require(literal_nearest == nearest(literal), "literal prefix crossing")
        rejections += not admits
        shifted = machin_low + scale * delta[0], machin_low + scale * delta[1]
        require(0 < shifted[0] - head <= shifted[1] - head < beta(n), "joint-companion clearance")
        previous_head, prev_difference = head, difference
        scale *= 16
    square_odds = sum(n % 2 == 0 and any(k**2 + 1 == n for k in range(9, 20))
                      for n in range(81, end + 1))
    require(odd == square_odds, "square-position parity")
    print(f"pi square model: {end + 1} exact denominators, {updates} update slots, "
          f"{rejections} unadjusted rejections, {odd} odd even-row quotients and {hits} guards after 80")


def overlap_fixture():
    for q in (27, 81):
        shared = 3 * q
        minority = shared // 4
        first = [0] * q + [0] * (shared - minority) + [1] * minority
        last = first[q:] + [1] * (9 * q)
        first_cost, last_cost = sum(first), last.count(0)
        require(first_cost < len(first) - first_cost and last_cost < len(last) - last_cost,
                "opposite majority parities")
        require(first_cost + last_cost == shared and max(3 * first_cost, last_cost)
                == (9 * q + 3) // 4, "sharp parity overlap")
    print("pi parity overlap: exact rounded 3/4 threshold in two fixtures")


def main():
    sys.stdout.reconfigure(newline="\n")
    self_check()
    synthetic_crossings()
    pi_low, pi_high = machin((Arctan(5, 0), Arctan(239, 1)), 1, 32 * UNIT)
    ln_weights, pi_weights = minorants(pi_low, pi_high)
    verify_ln(ln_weights, pi_low)
    rows = verify_pi(pi_weights, pi_low, 384)
    verify_control(rows)
    overlap_fixture()


if __name__ == "__main__":
    try:
        main()
    except Failure as error:
        sys.exit(f"FAIL: {error}")
