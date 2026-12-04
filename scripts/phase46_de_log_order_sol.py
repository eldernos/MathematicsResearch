"""Exact replay of the Phase 46 logarithm and order-extension certificates."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def floor(value):
    return value.numerator // value.denominator


def phase(value):
    return value - floor(value)


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def log_box(base, count):
    """The native binary and odd ternary boxes for logarithm two."""
    step, amplitude = (1, 1) if base == 2 else (2, 2)
    prefix = sum(F(amplitude, k * base**k) for k in range(1, 1 + count * step, step))
    k = 1 + count * step
    first = F(amplitude, k * base**k)
    return prefix + first, prefix + first / (1 - F(1, base**step))


def atanh_box(t, count):
    prefix = sum(2 * t**k / k for k in range(1, 2 * count, 2))
    first = 2 * t**(2 * count + 1) / (2 * count + 1)
    return prefix + first, prefix + first / (1 - t*t)


def intersect(*boxes):
    lo, hi = max(box[0] for box in boxes), min(box[1] for box in boxes)
    require(lo <= hi, "representation boxes must overlap")
    return lo, hi


def range_at(box, scale):
    return tuple(floor(scale * endpoint) for endpoint in box)


def replay_logarithm():
    size = 512
    binary, ternary = log_box(2, size + 30), log_box(3, 190)
    box = intersect(binary, ternary)
    binary_scale, ternary_scale = 2**(size + 1), 3**210
    lower, upper = range_at(box, binary_scale * ternary_scale)
    binary_floor, ternary_floor = lower // ternary_scale, lower // binary_scale
    require(upper // ternary_scale == binary_floor and upper // binary_scale == ternary_floor,
            "joint integer bin must certify both prefixes")
    require(range_at(binary, binary_scale) == (binary_floor, binary_floor),
            "binary native replay")
    require(range_at(ternary, ternary_scale) == (ternary_floor, ternary_floor),
            "ternary native replay")
    r, s = F(0), F(0)
    flags, carries, digits = [], [], []
    corrected_mass = F(0)
    phase_mass = [F(0), F(0)]
    tail_mass = [F(0), F(0)]
    for n in range(1, size + 2):
        r = phase(2*r + F(1, n))
        s = phase(2*s + F(1, n * (n + 1)))
        p_lo, p_hi = range_at(box, 2**n)
        require(p_lo == p_hi, "logarithm two floor")
        require(p_lo == binary_floor >> (size + 1 - n), "integer scale quotient")
        t_lo, t_hi = (2**n * endpoint - p_lo for endpoint in box)
        # Recover the actual tail from its recurrence head, including the lift.
        if n == 1:
            head, opposite = F(1), F(1, 2)
        else:
            head = 2*head + F(1, n)
            opposite = 2*opposite + F(1, n * (n + 1))
        c_plus = p_lo - floor(head)
        c_minus = 2**n - 1 - p_lo - floor(opposite)
        require(phase(head) == r and phase(opposite) == s, "rational recurrence")
        require(c_plus in (0, 1) and c_minus in (0, 1), "two tail lifts")
        require(c_plus + c_minus == (r > 1 - F(1, n + 1)), "marked occupancy")
        require(r - c_plus + s - c_minus == 1 - F(1, n + 1),
                "coupled corrected states")
        require(t_lo <= t_hi and 0 <= t_lo <= t_hi < 1, "certified lifted phase bounds")
        flags.append((c_plus, c_minus))
        carries.append(floor(2*r + F(1, n + 1)))
        if n <= size:
            digits.append((binary_floor >> (size - n)) & 1)
            corrected_mass += r - c_plus
            for j, endpoint in enumerate(box):
                phase_mass[j] += endpoint * 2**n - p_lo
                tail_mass[j] += endpoint * 2**n - head
    for i, digit in enumerate(digits):
        plus, minus = flags[i]
        next_plus, next_minus = flags[i + 1]
        require(carries[i] == digit + 2*plus - next_plus, "signed carry")
        if plus or minus:
            require(digit == minus, "wrapped digit")
            require(not (plus and next_minus or minus and next_plus), "wrap sign persists")
            if next_plus + next_minus == 0:
                require(carries[i] == 1 + plus, "exit carry recovers sign")
    require(sum(digits) == (binary_floor % 2**size).bit_count(), "binary popcount")
    for j, endpoint in enumerate(box):
        first_phase = 2*endpoint - (binary_floor >> size)
        last_phase = binary_scale*endpoint - binary_floor
        require(corrected_mass + tail_mass[j] == phase_mass[j]
                == sum(digits) + last_phase - first_phase, "corrected mean telescope")
    require(sum(digits) == 261 and tuple(map(sum, zip(*flags[:size]))) == (5, 0),
            "reported logarithm digit and wrap counts")
    print("ln 2 shifts", size, "ones", sum(digits),
          "wrap durations", tuple(sum(pair[i] for pair in flags[:size]) for i in (0, 1)))

    for exponent in range(1, 6):
        # Integer-scale models of the geometric-slab bound after removing at most
        # one initial partial slab. These controls illustrate dependence on K.
        multiplier = 1 << exponent
        lengths = [max(0, ((multiplier**i + 1).bit_length() - 1) - 1)
                   for i in range(1, 16)]
        require(sum(lengths) == 120 * exponent - 15, "clipped dyadic slab count")
    for degree in range(1, 51):
        coefficient = sum(F(2**n * (-1)**(degree - n) * comb(degree - 1, n - 1), n)
                          for n in range(1, degree + 1))
        require(coefficient == F(1 - (-1)**degree, degree), "formal log clock change")


def replay_resets():
    for base, axis, helper, forbidden in ((2, 3, 2, 210), (3, 5, 3, 2310)):
        amplitude = base - 1
        weights = defaultdict(F)
        for seed in range(2, 400):
            if gcd(seed, forbidden) != 1:
                continue
            weights[seed] += 1
            weights[seed * helper] += F(helper, axis)
            weights[seed * helper] += 1 - F(helper, axis)
            for j in range(4):
                p = axis**j
                # Work modulo a higher p-power before dividing by p**(j+1).
                modulus = axis * p
                require((pow(base, -seed * axis * p, modulus)
                         + pow(base, -seed * helper * p, modulus)) % modulus == 0,
                        "offset-one diagonal local reset")
            startup = F(amplitude, seed * base**seed)
            require(startup.denominator % axis != 0, "integral startup")
        require(weights and all(weight == 1 for weight in weights.values()),
                "conservation and disjoint rough owners")
    axis = 1105
    representatives = [next(k for k in range(r, r + 96, 24) if gcd(k, axis) == 1)
                       for r in range(1, 25)]
    require(max(representatives) <= 96 and 1 in representatives, "composite representatives")
    for prime, order in ((5, 4), (13, 12), (17, 8)):
        require(pow(2, order, prime) == 1 and all(pow(2, d, prime) != 1
                for d in range(1, order)) and (axis - 1) % order == 0, "local order")
        for j in range(5):
            modulus = prime**(j + 1)
            require(sum(pow(2, -101 * k * axis**j, modulus)
                        for k in representatives) % modulus == 0,
                    "simultaneous composite reset")


def cyclic_counts(word, width):
    repeated = word * (1 + (width + len(word) - 2) // len(word))
    return Counter(repeated[i:i + width] for i in range(len(word)))


def has_order(word, base, order):
    counts = cyclic_counts(word, order)
    return len(counts) == base**order and len(set(counts.values())) == 1


def euler_word(counts):
    queues = defaultdict(list)
    for edge, count in sorted(counts.items(), reverse=True):
        queues[edge[:-1]].extend([edge[-1]] * count)
    stack, arrived, reverse_path = [min(queues)], [], []
    while stack:
        vertex = stack[-1]
        if queues[vertex]:
            digit = queues[vertex].pop()
            stack.append((vertex + (digit,))[1:])
            arrived.append(digit)
        else:
            stack.pop()
            if arrived:
                reverse_path.append(arrived.pop())
    word = tuple(reversed(reverse_path))
    require(len(word) == sum(counts.values()) and cyclic_counts(word, len(next(iter(counts)))) == counts,
            "Euler digit circuit has requested edge counts")
    return word


def value_of(word, base):
    value = 0
    for digit in word:
        value = base * value + digit
    return value


def word_of(value, base, length):
    digits = []
    for _ in range(length):
        value, digit = divmod(value, base)
        digits.append(digit)
    return tuple(reversed(digits))


def replay_order():
    source, image = word_of(1499, 2, 16), word_of(5 * 1499, 2, 16)
    require(has_order(source, 2, 2) and not has_order(source, 2, 3), "multiplier five source")
    require(has_order(image, 2, 3) and not has_order(image, 2, 4), "multiplier five image")
    expected_hits = {(1, 2): (None, 0), (2, 4): (53, 4), (3, 4): (89, 1)}
    for base, k, target in ((2, 1, 2), (2, 2, 4), (2, 3, 4), (3, 2, 3), (3, 1, 3)):
        edges = Counter({w: 2 * base**(target - k - 1)
                         for w in product(range(base), repeat=k + 1)})
        middle = (0,) * (k - 1)
        for left, right in product(range(2), repeat=2):
            edges[(left,) + middle + (right,)] += (-1)**(left + right)
        first = euler_word(edges)
        second = euler_word(Counter({w: 1 for w in product(range(base), repeat=target)})) * 2
        require(len(first) == len(second), "common block length")
        require(has_order(first, base, k) and not has_order(first, base, k + 1), "exact source order")
        require(has_order(second, base, target) and not has_order(second, base, target + 1),
                "exact target order")
        denominator = base**len(first) - 1
        r, s = (F(value_of(word, base), denominator) for word in (first, second))
        tail = sum(F(1, base**(2**i)) for i in range(1, 6))
        require(3 * (r + tail) + s - 3*r == s + 3*tail, "rational affine lift")
        require(s + (r.denominator * (r + tail) - r.numerator)**3
                == s + r.denominator**3 * tail**3, "polynomial lift arithmetic")
        if base == 2:
            image_code = value_of(second, base)
            hits = []
            for multiplier in range(2, 129):
                if gcd(multiplier, denominator) != 1:
                    continue
                code = image_code * pow(multiplier, -1, denominator) % denominator
                trial = word_of(code, base, len(second))
                if has_order(trial, base, k) and not has_order(trial, base, k + 1):
                    hits.append(multiplier)
            first_hit = next(iter(hits), None)
            require((first_hit, len(hits)) == expected_hits[k, target], "reported multiplier search")
            code = (None if first_hit is None else
                    image_code * pow(first_hit, -1, denominator) % denominator)
            print("integer multiplier search", k, target, "length", len(second),
                  "first hit", first_hit, "hit count", len(hits), "codes", code, image_code)


def add_boxes(*boxes):
    return tuple(sum(box[i] for box in boxes) for i in range(2))


def scale_box(box, factor):
    return tuple(sorted(factor * value for value in box))


def atan_box(q, n):
    partial = sum(F((-1)**j, (2*j + 1) * q**(2*j + 1)) for j in range(n))
    return tuple(sorted((partial, partial + F((-1)**n, (2*n + 1) * q**(2*n + 1)))))


def bbp(n):
    return (F(4, 8*n + 1) - F(2, 8*n + 4) - F(1, 8*n + 5) - F(1, 8*n + 6)) / 16**n


def bbp_box(n):
    partial = sum(bbp(j) for j in range(n))
    return partial + bbp(n), partial + F(64, 15 * (8*n + 1) * 16**n)


def log_legendre(u, w, n):
    d = w - u
    coefficients = [F((-1)**(n-j) * d**n * comb(n, j) * comb(n + j, j)) for j in range(n + 1)]
    integral = F(0)
    for j in range(n, 0, -1):
        integral += coefficients[j] / j
        coefficients[j - 1] -= F(u, d) * coefficients[j]
    return -integral / coefficients[0]


def exp_pade(n, t):
    return sum(F(factorial(2*n - j), factorial(n - j) * factorial(j)) * (-t)**j
               for j in range(n + 1))


def zeta_term(k):
    return F(5 * (-1)**(k - 1), 2 * k**3 * comb(2*k, k))


def zeta_box(n):
    partial = sum(zeta_term(k) for k in range(1, n + 1))
    return tuple(sorted((partial, partial + zeta_term(n + 1))))


def apery(n):
    a0, a1, b0, b1 = F(1), F(5), F(0), F(6)
    for j in range(1, n):
        c = 34*j**3 + 51*j*j + 27*j + 5
        a0, a1 = a1, (c*a1 - j**3*a0) / (j + 1)**3
        b0, b1 = b1, (c*b1 - j**3*b0) / (j + 1)**3
        require(a1.denominator == 1 and b1*a0 - b0*a1 == F(6, (j + 1)**3),
                "Apery section determinant")
    return a1, b1


def window_record(name, box, center=None, base=2, limit=160):
    depth = 0
    for j in range(1, limit + 1):
        lo, hi = range_at(box, base**j)
        if lo != hi:
            break
        depth = j
    require(depth >= 16, "named representation must certify a nonempty observation window")
    code = floor(box[0] * base**depth)
    word = word_of(code % base**depth, base, depth)
    count = sum(a != b for a, b in zip(word, word[1:]))
    ones = word.count(1)
    guard = None
    if center is not None:
        q, shift, remaining = center.denominator, 0, center.denominator
        while gcd(remaining, base) > 1:
            remaining //= gcd(remaining, base)
            shift += 1
        error = max(abs(endpoint - center) for endpoint in box)
        valid = [j for j in range(shift, limit + 1)
                 if remaining > 1 and remaining * base**j * error < 1]
        if valid:
            guard = valid[-1]
            require(range_at(box, base**guard)[0] == range_at(box, base**guard)[1]
                    == floor(center * base**guard), "height-based guard")
        require(q % remaining == 0, "radix clearing")
    print(name, "radix", base, "depth", depth, "changes", count, "ones", ones, "grid guard", guard)


def replay_windows():
    lb = log_box(2, 160)
    lt = log_box(3, 56)
    window_record("ln 2 Taylor", lb)
    window_record("ln 2 odd atanh", lt, base=3)
    log3 = atanh_box(F(1, 2), 65)
    log10 = add_boxes(scale_box(atanh_box(F(1, 3), 48), 3), atanh_box(F(1, 9), 48))
    window_record("ln 3 rational log", log3)
    window_record("ln 10 rational log", log10)
    machin = add_boxes(scale_box(atan_box(5, 24), 16), scale_box(atan_box(239, 24), -4))
    bb = bbp_box(32)
    for j in (2, 5, 9, 11, 12):
        p = 8*j + 1
        require(residue(p * sum(bbp(i) for i in range(j + 1)), p) == residue(F(4, 16**j), p),
                "protected BBP pole")
    window_record("pi Gaussian", machin)
    window_record("pi BBP", bb, base=16, limit=40)
    window_record("pi intersected", intersect(machin, bb))
    require(intersect(add_boxes(scale_box(atan_box(5, 4), 16), scale_box(atan_box(239, 4), -4)),
                      bbp_box(4)) != bbp_box(4), "finite Machin/BBP sharpening")
    for u, w in ((1, 2), (1, 3), (2, 3), (4, 5)):
        for p in (7, 11, 13, 17, 19):
            if (u + w) % p and (w - u) % p:
                center = log_legendre(u, w, p)
                require(residue(p*center, p) == residue(F(2*(w - u), u + w), p),
                        "prime-index Legendre pole")
    window_record("ln 2 Legendre", log_box(2, 400), log_legendre(1, 2, 18))
    d = 2
    a, q = 1, 0
    for _ in range(23):
        a, q = a + d*q, a + q
    require(a*a - d*q*q == -1 and q % 2 == 1, "Pell norm and odd denominator")
    scale = 2**200
    lo = isqrt(d * scale**2)
    window_record("sqrt 2 Pell", (F(lo, scale), F(lo + 1, scale)), F(a, q))
    denominator, numerator = exp_pade(20, 1), exp_pade(20, -1)
    require(numerator*exp_pade(19, 1) - denominator*exp_pade(19, -1) == -2,
            "exponential Pade determinant")
    require(denominator % 2 == numerator % 2 == 1, "exponential odd grid")
    ef = sum(F(1, factorial(k)) for k in range(101))
    exp = ef + F(1, factorial(101)), ef + F(2, factorial(101))
    window_record("e Pade", exp, numerator / denominator)
    window_record("1/e Pade", (1 / exp[1], 1 / exp[0]), denominator / numerator)
    for p in (7, 11, 13, 17, 19):
        a, b = apery(p)
        previous_a, _ = apery(p - 1)
        require(residue(p**3 * b, p) * residue(previous_a, p) % p == 6 % p
                and a.denominator == 1, "Apery protected pole")
    a, b = apery(24)
    window_record("zeta(3) binomial and Apery", zeta_box(160), b / a)


def replay_growing_heads():
    for depth in range(4, 9):
        grid = 2**(depth + 1)
        for boundary in range(1, grid):
            center = F(boundary, grid)
            box = center - F(1, 4*grid), center + F(1, 4*grid)
            undecided_transition = []
            undecided_interior = []
            for n in range(depth):
                lo, hi = range_at(box, 2**(n + 2))
                require(hi - lo <= 1, "one common grid boundary")
                if lo != hi and hi % 4 in (1, 3):
                    undecided_transition.append(n)
                if lo != hi and hi % 4 in (1, 2):
                    undecided_interior.append(n)
            require(len(undecided_transition) <= 1, "primitive transition endpoint")
            require(len(undecided_interior) <= 2, "interior word endpoint")
    low, high = range_at((F(31, 64), F(33, 64)), 16)
    require(high == low + 1 and (low.bit_count(), high.bit_count()) == (3, 1),
            "signed seam popcount")
    for base in (2, 3):
        for a, y, z in product(range(7), repeat=3):
            core, remainder = F(a, 7), phase(F(y, 7) + F(z, 7))
            corrected = remainder - floor(core + remainder)
            require(core + corrected == phase(F(a + y + z, 7)), "collective signed seam")
            for width in (1, 2, 3):
                scale = base**width
                left, right = scale*core, scale*remainder
                candidate = (floor(left) + floor(right) + floor(phase(left) + phase(right))) % scale
                require(candidate == floor(scale * phase(F(a + y + z, 7))), "collective word guard")


def main():
    replay_logarithm()
    replay_resets()
    replay_growing_heads()
    replay_order()
    replay_windows()
    print("Phase 46 exact replay passed")


if __name__ == "__main__":
    main()
