"""Replay Phase 46 Track A finite certificates with exact arithmetic."""

from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def intersect(*boxes):
    lo = max(box[0] for box in boxes)
    hi = min(box[1] for box in boxes)
    upper_closed = all(box[2] for box in boxes if box[1] == hi)
    require(lo < hi or (lo == hi and upper_closed), "empty enclosure")
    return lo, hi, upper_closed


def floor_range(box, scale):
    lo, hi, upper_closed = box
    require(lo < hi or (lo == hi and upper_closed), "empty enclosure")
    upper = floor(scale * hi) if upper_closed else ceil(scale * hi) - 1
    return floor(scale * lo), upper


def classify(box, b, start, length, value):
    modulus = b**length
    first, last = floor_range(box, b**(start + length))
    first_hit = first + (value - first) % modulus
    if first_hit > last:
        return "missed"
    if first == last:
        return "hit"
    return "unresolved_boundary"


def avoids_in_box(box, b, start, length, digit):
    first, last = floor_range(box, b**(start + length))
    modulus = b**length
    for digits in product((d for d in range(b) if d != digit), repeat=length):
        value = 0
        for d in digits:
            value = b * value + d
        if first + (value - first) % modulus <= last:
            return True
    return False


def verify_intervals():
    for b, start, length in product(range(2, 6), range(3), range(1, 4)):
        modulus = b**length
        scale = b**(start + length)
        for origin, width, upper_closed in product((-5, -1, 0, 3), (1, 3, 10), (False, True)):
            lo = Q(2 * origin - 1, 2 * scale)
            hi = lo + Q(width, 2 * scale)
            box = (lo, hi, upper_closed)
            grid_start = 2 * (2 * origin - 1)
            grid_stop = grid_start + 2 * width + int(upper_closed)
            values = {t // 4 % modulus for t in range(grid_start, grid_stop)}
            for value in range(modulus):
                expected = "unresolved_boundary"
                if value not in values:
                    expected = "missed"
                elif values == {value}:
                    expected = "hit"
                require(classify(box, b, start, length, value) == expected, "floor range predicate")
            for digit in range(b):
                forbidden_free = any(all(v // b**i % b != digit for i in range(length))
                                     for v in values)
                require(avoids_in_box(box, b, start, length, digit) == forbidden_free,
                        "finite avoidance predicate")
    seam = Q(1, 4)
    strict = (Q(1, 5), seam, False)
    closed = (Q(1, 5), seam, True)
    require(classify(strict, 2, 0, 2, 0) == "hit", "open upper endpoint")
    require(classify(closed, 2, 0, 2, 0) == "unresolved_boundary", "closed upper endpoint")
    require(intersect(strict, closed) == strict, "intersection topology")
    require(classify((seam, seam, True), 2, 0, 2, 1) == "hit", "singleton")
    for b, length in product(range(2, 7), range(2, 5)):
        modulus = b**length
        for word in range(1, modulus - 1):
            boundary_counts = {}
            for start in range(8):
                for endpoint in (word, word + 1):
                    for translate in range(b**start if start < 3 else 1):
                        boundary = Q(endpoint + translate * modulus, b**(start + length))
                        boundary_counts[boundary] = boundary_counts.get(boundary, 0) + 1
            require(max(boundary_counts.values()) <= 2, "non-extreme boundary multiplicity")
    box = (-Q(1, 2**22), Q(1, 2**22), True)
    require(all(classify(box, 2, j, 2, 0) == "unresolved_boundary" for j in range(16)),
            "extreme word repeated boundary")


def verify_orbit_guard():
    for b, denominator in ((2, 28), (3, 45), (4, 28), (10, 140)):
        q = denominator
        clearing = 0
        while gcd(q, b) > 1:
            q //= gcd(q, b)
            clearing += 1
        supported = denominator // q
        require(b**clearing % supported == 0, "radix clearing")
        require(clearing == 0 or b**(clearing - 1) % supported != 0, "minimal clearing")
        center = Q(-3 if b != 3 else -2, denominator)
        residue = center.numerator * (b**clearing // supported) % q
        modulus = b**2
        for j in range(clearing, clearing + 12):
            require((b**j * center) % 1 == Q(residue, q), "projected rational residue")
            word = modulus * residue // q
            left = (Q(residue, q) - Q(word, modulus)) / b**j
            right = (Q(word + 1, modulus) - Q(residue, q)) / b**j
            require(classify((center - left, center + right, False), b, j, 2, word) == "hit",
                    "full one-sided cylinder margin")
            require(classify((center - left, center + right, True), b, j, 2, word) == "unresolved_boundary",
                    "closed upper cylinder boundary")
            residue = b * residue % q


def verify_dual(objective, equalities, inequalities, alpha, beta, optimum, witness):
    def dot(a, b):
        require(len(a) == len(b), "LP dimension")
        return sum(x * y for x, y in zip(a, b))

    require(len(alpha) == len(equalities) and len(beta) == len(inequalities), "dual shape")
    require(all(y >= 0 for y in beta), "dual sign")
    require(all(x >= 0 for x in witness), "primal sign")
    require(all(dot(row, witness) == rhs for row, rhs in equalities), "primal equality")
    require(all(dot(row, witness) >= rhs for row, rhs in inequalities), "primal inequality")
    rows = equalities + inequalities
    multipliers = alpha + beta
    for i, coefficient in enumerate(objective):
        require(sum(multiplier * row[i] for multiplier, (row, _) in zip(multipliers, rows))
                <= coefficient, "dual coordinate dominance")
    require(dot(multipliers, tuple(rhs for _, rhs in rows)) == optimum, "dual objective")
    require(dot(objective, witness) == optimum, "sharp primal objective")


def verify_stationary():
    total = ((1, 1, 1, 1), 1)
    flow = ((0, 1, -1, 0), 0)
    balance = ((1, 0, 0, -1), 0)
    binary = (total, flow, balance)
    bounds = (((0, -1, -1, 0), -Q(3, 4)),)
    witness = (Q(1, 8), Q(3, 8), Q(3, 8), Q(1, 8))
    verify_dual((1, 0, 0, 0), binary, bounds, (Q(1, 2), 0, Q(1, 2)), (Q(1, 2),), Q(1, 8), witness)
    verify_dual((0, 0, 0, 1), binary, bounds, (Q(1, 2), 0, -Q(1, 2)), (Q(1, 2),), Q(1, 8), witness)
    simplex = (((1, 1, 1), 1),)
    ternary = (((1, 0, 1), Q(1, 3)), ((-1, 0, -1), -Q(2, 3)),
               ((-1, 0, 1), -Q(1, 6)), ((1, 0, -1), -Q(1, 6)))
    verify_dual((1, 0, 0), simplex, ternary, (0,), (Q(1, 2), 0, 0, Q(1, 2)),
                Q(1, 12), (Q(1, 12), Q(2, 3), Q(1, 4)))
    verify_dual((0, 1, 0), simplex, ternary, (1,), (0, 1, 0, 0),
                Q(1, 3), (Q(1, 3), Q(1, 3), Q(1, 3)))
    verify_dual((0, 0, 1), simplex, ternary, (0,), (Q(1, 2), 0, Q(1, 2), 0),
                Q(1, 12), (Q(1, 4), Q(2, 3), Q(1, 12)))

    # All locally feasible edges in the binary addition transducer.
    edges = tuple((a, d, z, c, nxt) for a, d, z, c, nxt in product(range(2), repeat=5)
                  if a + d + nxt == z + 2 * c)
    a, d, z, c, nxt = tuple(zip(*edges))
    eq = (((1,) * len(edges), 1), (tuple(y - x for x, y in zip(c, nxt)), 0))
    ge = ((a, Q(2, 5)), (d, Q(2, 5)), (tuple(-x for x in c), -Q(3, 5)))
    masses = {(0, 0, 0, 0, 0): Q(2, 5), (0, 1, 0, 1, 1): Q(1, 5),
              (1, 0, 0, 1, 1): Q(1, 5), (1, 1, 1, 1, 1): Q(1, 5)}
    verify_dual(z, eq, ge, (0, 1), (1, 1, 1), Q(1, 5), tuple(masses.get(e, 0) for e in edges))


def atan_box(q, n):
    head = sum(Q((-1)**k, (2 * k + 1) * q**(2 * k + 1)) for k in range(n))
    next_head = head + Q((-1)**n, (2 * n + 1) * q**(2 * n + 1))
    return min(head, next_head), max(head, next_head), True


def machin_box(n):
    lo, hi, _ = atan_box(5, n)
    a, d, _ = atan_box(239, n)
    return 16 * lo - 4 * d, 16 * hi - 4 * a, True


def bbp_term(k):
    u = 8 * k + 1
    return (Q(6, u * (u + 3)) + Q(4, u * (u + 4)) + Q(5, u * (u + 5))) / 16**k


def bbp_box(n):
    head = sum(bbp_term(k) for k in range(n))
    return head + bbp_term(n), head + Q(64, 15 * (8 * n + 1) * 16**n), True


def factorial_box(n):
    head = sum(Q(1, factorial(k)) for k in range(n + 1))
    term = Q(1, factorial(n + 1))
    return head + term, head + term * Q(n + 2, n + 1), True


def pade_box(n):
    old_d, d = 1, 1
    old_e, e = 1, 3
    for k in range(1, n):
        old_d, d = d, (4 * k + 2) * d + old_d
        old_e, e = e, (4 * k + 2) * e + old_e
    require(e * old_d - old_e * d == 2 * (-1)**(n - 1), "Pade determinant")
    step = Q(factorial(n), d * factorial(2 * n + 1))
    center = Q(e, d)
    tails = (center + (-1)**n * step, center + (-1)**n * 3 * step)
    return min(tails), max(tails), True


def atanh_box(n):
    head = sum(Q(2, (2 * k + 1) * 3**(2 * k + 1)) for k in range(n))
    term = Q(2, (2 * n + 1) * 3**(2 * n + 1))
    return head + term, head + Q(9, 8) * term, True


def legendre_box(n):
    previous_u, u = 1, 3
    previous_v, v = Q(0), Q(2)
    for k in range(1, n):
        next_u = (2 * k + 1) * 3 * u - k * previous_u
        require(next_u % (k + 1) == 0, "integral Legendre column")
        previous_u, u = u, next_u // (k + 1)
        previous_v, v = v, ((2 * k + 1) * 3 * v - k * previous_v) / (k + 1)
    require(v * previous_u - previous_v * u == Q(2, n), "Legendre determinant")
    # t(1-t)/(1+t) <= 1/5, by 5t^2-4t+1 > 0.
    return v / u, v / u + Q(1, u * 5**n), True


def verify_classical():
    for name, wide, other, tight in (
        ("pi", machin_box(4), bbp_box(4), intersect(machin_box(480), bbp_box(480))),
        ("e", factorial_box(7), pade_box(4), intersect(factorial_box(420), pade_box(200))),
        ("ln 2", atanh_box(8), legendre_box(7), intersect(atanh_box(750), legendre_box(650))),
    ):
        coupled = intersect(wide, other)
        require(intersect(coupled, tight) == tight, f"nested bounds for {name}")
        if name == "pi":
            require(floor_range(coupled, 2**23)[0] == floor_range(coupled, 2**23)[1], "Machin-BBP gain")
            require(all(floor_range(q, 2**19)[0] != floor_range(q, 2**19)[1] for q in (wide, other)),
                    "separate Machin-BBP ambiguity")
        for base, length in ((2, 2), (3, 1), (4, 1), (10, 1)):
            modulus = base**length
            end = 256 + 64 + length - 1
            lo, hi = floor_range(tight, base**end)
            require(lo == hi, f"guarded prefix for {name}, base {base}")
            counts = [0] * modulus
            for start in range(256, 320):
                expected = lo // base**(end - start - length) % modulus
                for word in range(modulus):
                    result = classify(tight, base, start, length, word)
                    require(result == ("hit" if word == expected else "missed"), "independent packed word")
                counts[expected] += 1
            require(min(counts) > 0, f"finite late-window hits for {name}, base {base}")
            print(f"Finite certificate | {name}, base {base}, width {length}, starts 256..319 | {counts}")


def triangular(n):
    return n * (n + 1) // 2


def cube_coeff(n):
    return (-1)**n * (2 * n + 1)


def signed_cube_coeff(n):
    return cube_coeff(n) - int(n % 2 == 0)


def verify_cube():
    for b in (2, 3, 4, 10):
        m = 64
        prefix_depth = triangular(m)
        numerator = sum(cube_coeff(n) * b**(prefix_depth - triangular(n)) for n in range(m + 1))
        numerator -= int(m % 2 == 0)
        digits = []
        for _ in range(prefix_depth):
            numerator, digit = divmod(numerator, b)
            digits.append(digit)
        digits.reverse()
        for n in range(4, m + 1):
            # Successive magnitudes decrease, and the next scaled term is below one.
            require(2 * n + 3 < b**(n + 1), "cube tail guard")
            for length in (1, 2, 3):
                modulus = b**length
                for h in range(n - length + 1):
                    end = triangular(n) - h
                    code = 0
                    for digit in digits[end - length:end]:
                        code = b * code + digit
                    require(code == signed_cube_coeff(n) // b**h % modulus, "cube local digit identity")
        for r in (1, 2, 3, 5, 6):
            for c in range(2 * r):
                require(triangular(c + 2 * r) % r == triangular(c) % r, "triangular alignment phase")
                h = 0
                while b**h % gcd(4 * r, b**(h + 1)) or (triangular(c) - h) % r:
                    h += 1
                block = b**h
                for length in (1, 2):
                    words = b**length
                    modulus = words * block
                    g = gcd(4 * r, modulus)
                    residue = signed_cube_coeff(c) % g
                    counts = [((word + 1) * block - 1 - residue) // g
                              - (word * block - 1 - residue) // g for word in range(words)]
                    require(gcd(4 * r // g, modulus // g) == 1 and counts == [block // g] * words,
                            "cube alignment arithmetic")


def verify_alternation_transfer():
    depth = 10
    for a in range(2**depth):
        source = f"{a:0{depth}b}"
        scaled = f"{(3 * a) % 2**depth:0{depth}b}"
        cuts = [0] + [j for j in range(1, depth) if source[j - 1] == source[j]] + [depth]
        for u, v in zip(cuts, cuts[1:]):
            constant_core = scaled[u:max(u, v - 2)]
            require(len(set(constant_core)) <= 1, "alternation becomes a constant core")


def verify_pentagonal_grouping():
    ternary = "1200"
    markers = []
    for j in range(1, 41):
        a = j * (6 * j - 1)
        require(len(ternary) == a - 1, "pentagonal block offset")
        ternary += "1" + "0" * (2 * j) + "2" * (4 * j) + "1" + "2" * (2 * j + 1) + "0" * (4 * j + 2)
        events = (a, a + 2 * j, a + 6 * j + 1, a + 8 * j + 2)
        pair_lefts = {p - (p % 2 == 0) for p in (events[0], events[2])}
        pair_lefts.update(p for p in (events[1], events[3]) if p % 2)
        codes = sorted(int(ternary[p - 1:p + 1], 3) for p in pair_lefts)
        require(codes == ([2, 3, 6, 7] if j % 2 else [1, 5]), "pentagonal phase word list")
        markers.extend(pair_lefts)
    counted = {p for p in range(5, len(ternary), 2) if ternary[p - 1:p + 1] not in ("00", "22")}
    require(counted == set(markers), "all exceptions counted in completed pairs")

    digits = 800
    cutoff = digits + 100
    head = 3**cutoff
    for n in range(1, cutoff + 1):
        left, right = n * (3 * n - 1) // 2, n * (3 * n + 1) // 2
        if left > cutoff:
            break
        head += (-1)**n * 3**(cutoff - left)
        if right <= cutoff:
            head += (-1)**n * 3**(cutoff - right)
    # The omitted coefficients have absolute value at most one, so the tail
    # scaled by 3**cutoff has absolute value at most 1/2.
    scale = 3**(cutoff - digits)
    lower, upper = (head - 1) // scale, (head + 1) // scale
    require(lower == upper, "E_3 pentagonal tail certifies the digit prefix")
    require(len(ternary) >= digits and lower == int(ternary[:digits], 3),
            "E_3 pentagonal series agrees with the GF-03 blocks")


def main():
    verify_intervals()
    verify_orbit_guard()
    verify_stationary()
    verify_classical()
    verify_cube()
    verify_alternation_transfer()
    verify_pentagonal_grouping()
    print("Phase 46 Track A exact finite replay passed")


if __name__ == "__main__":
    main()
