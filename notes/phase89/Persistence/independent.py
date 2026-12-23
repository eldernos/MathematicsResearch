"""Independent exact audit of the binary Champernowne signed profile."""

from fractions import Fraction
from math import floor


def require(condition, label):
    if not condition:
        raise ValueError(label)


def rejected(check, label):
    try:
        check()
    except ValueError as error:
        require(str(error) == label, f"unexpected rejection: {error}")
        print(f"rejected: {label}")
        return
    raise ValueError(f"control accepted: {label}")


def cutoff(width):
    return sum(s * (1 << (s - 1)) for s in range(1, width + 1))


def tape(first, last):
    return "".join(format(n, "b") for n in range(first, last + 1))


def words(bits, depth, first, stop):
    require(len(bits) >= stop + depth - 1, "missing lookahead")
    return [int(bits[j:j + depth], 2) for j in range(first, stop)]


def histogram(encoded, q):
    counts = [0] * q
    for w in encoded:
        counts[w] += 1
    return counts


def centered(counts, n):
    q = len(counts)
    result = [0]
    for count in counts:
        result.append(result[-1] + q * count - n)
    return result


def takagi_grid(q):
    # At i/q the distance in the jth term is the distance to a multiple
    # of q/2**j, measured in units of 1/q.
    periods = [1 << j for j in range(1, q.bit_length())]
    return [sum(min(i % p, (-i) % p) for p in periods) for i in range(q + 1)]


def residual(counts, width, distances):
    return [h + (1 << width) * d
            for h, d in zip(centered(counts, cutoff(width)), distances, strict=True)]


def profile(a, i, L, q):
    # A common dyadic denominator for both variables. The returned integer
    # measures F in units of 1/denominator**3, including the series weights.
    denominator = max(L, q)
    t = a * (denominator // L)
    z = i * (denominator // q)
    total = 0
    frequency = 1
    while frequency < denominator:
        y = (frequency * z) % denominator
        x = (frequency * t) % denominator
        takagi = min(y, denominator - y) * denominator
        leading = min(t, max(2 * y - denominator, 0)) * denominator - t * y
        remainder = min(x, z) * denominator - x * z
        total += (remainder + leading - takagi) * (denominator // frequency)
        frequency *= 2
    return total


def literal_profile(max_width, alternate=False):
    maximum = Fraction(0)
    comparisons = 0
    starts = 0
    cutoffs = [cutoff(r) for r in range(max_width + 1)]
    source = tape(1, (1 << max_width) + max_width)
    for k in range(1, max_width + 1):
        q = 1 << k
        u = k - 1
        n0 = cutoff(u)
        bits = "0" * n0 + source[n0:] if alternate else source
        encoded = words(bits, k, 0, cutoff(max_width))
        counts = histogram(encoded[:n0], q)
        distances = takagi_grid(q)
        seed = residual(counts, u, distances)
        for r in range(k, max_width + 1):
            L = 1 << (r - 1)
            scale = max(L, q) ** 3
            budget = q + 3 * r + 2
            for a in range(L):
                values = [profile(a, i, L, q) for i in range(q + 1)]
                for value in values:
                    require(value <= 0 and -2 * (L + a) * scale <= 3 * L * value,
                            "profile sign or lower bound")
                require(values[0] == values[-1] == 0, "profile endpoint")
                if a == 0:
                    require([q * v for v in values] == [-d * scale for d in distances],
                            "left width endpoint")
                for f in range(r):
                    n = cutoffs[r - 1] + r * a + f
                    h = centered(counts, n)
                    require(h[0] == h[-1] == 0, "count endpoint")
                    error = max(abs((c - d) * scale - L * q * v)
                                for c, d, v in zip(h, seed, values, strict=True))
                    require(error <= budget * q * scale, "literal profile error")
                    if error * maximum.denominator > maximum.numerator * q * scale:
                        maximum = Fraction(error, q * scale)
                    counts[encoded[n]] += 1
                    starts += 1
                    comparisons += q + 1
            require(seed == residual(counts, r, distances), "completed-width transport")
            require([q * profile(L, i, L, q) for i in range(q + 1)]
                    == [-2 * d * scale for d in distances], "right width endpoint")
    print(f"literal {'zero-seed' if alternate else 'ordinary'}: widths <= {max_width}, "
          f"{starts} cut/depth pairs, {comparisons} endpoint comparisons, max error {maximum}")


def carry_controls():
    bits = tape(1, 9)
    n = cutoff(3)
    rejected(lambda: words(bits[:n], 3, n - 1, n), "missing lookahead")
    real = words(bits, 3, n - 2, n)
    padded = words(bits[:n] + "00", 3, n - 2, n)
    require(real == [0b111, 0b110] and padded == [0b110, 0b100], "width carry witness")
    rejected(lambda: require(real == padded, "zero-padded width carry"),
             "zero-padded width carry")
    end_five = len(tape(1, 5))
    actual = words(bits, 3, end_five - 1, end_five)
    stale = words(bits[:end_five] + "10", 3, end_five - 1, end_five)
    require(actual == [0b111] and stale == [0b110], "internal carry witness")
    rejected(lambda: require(actual == stale, "stale internal successor"),
             "stale internal successor")
    print("carry words: width 111,110 vs 110,100; internal 111 vs 110")


def signed_extrema():
    # Check [i/q,j/q) in its actual order. An unordered span by itself
    # cannot distinguish the two signs of interval discrepancy.
    q = 8
    bits = tape(1, 8)
    for n in range(1, cutoff(3) + 1):
        h = centered(histogram(words(bits, 3, 0, n), q), n)
        lower = upper = positive = negative = 0
        for value in h:
            positive = max(positive, value - lower)
            negative = max(negative, upper - value)
            lower, upper = min(lower, value), max(upper, value)
        differences = [right - left for i, left in enumerate(h) for right in h[i:]]
        require((positive, negative) == (max(differences), -min(differences)),
                "ordered interval signs")
        require((upper, -lower) == (max(h), -min(h)), "star signs")
        require(max(positive, negative) == upper - lower, "interval oscillation")
        if n == 2:
            print("signed grid extrema at N=2, units 1/8:",
                  (positive, negative), "interval;", (upper, -lower), "star")


def certified_bound(width, q, W):
    r = width + 1
    denominator = (r - 2) * (1 << width)
    return Fraction(2, 3 * (r - 2)) + (W + 2 * (q + 3 * r + 2)) / denominator + Fraction(2, q)


def certificates():
    k = 16
    q = 1 << k
    bits = tape(1, q + 1)
    encoded = words(bits, k, 0, cutoff(k))
    initial = histogram(encoded[:cutoff(k - 1)], q)
    literal_next = histogram(encoded, q)
    distances = takagi_grid(q)
    seed = residual(initial, k - 1, distances)
    require([b - a for a, b in zip(initial, literal_next, strict=True)]
            == [w.bit_count() for w in range(q)], "literal width 16 identity")
    require(seed == residual(literal_next, k, distances), "literal width 16 residual")
    bad = initial.copy()
    bad[-1] -= 1
    bad[0] += 1
    require(min(bad) >= 0 and sum(bad) == cutoff(k - 1), "corrupted bin shape or total")
    corrupted_seed = residual(bad, k - 1, distances)
    require(max(corrupted_seed) - min(corrupted_seed) <= q * (1 << 40),
            "corruption should pass coarse W test")
    rejected(lambda: require(corrupted_seed == residual(literal_next, k, distances),
                             "same-total seed disagrees with independently counted next cutoff"),
             "same-total seed disagrees with independently counted next cutoff")
    W = Fraction(max(seed) - min(seed), q)
    print(f"residual range: {min(seed)}/{q} to {max(seed)}/{q}; W={W}")
    for u, cap in ((32, 46), (64, 94)):
        # Analytic transport summed by bin, vastly beyond the literal tape.
        uniform = sum((s - k) * (1 << (s - k - 1)) for s in range(k + 1, u + 1))
        weight = (1 << (u - k + 1)) - 1
        transported = [a + weight * w.bit_count() + uniform for w, a in enumerate(initial)]
        require(sum(transported) == cutoff(u), "transported start total")
        require(residual(transported, u, distances) == seed, "large-width transport")
        margin = Fraction(1, cap) - certified_bound(u, q, W)
        require(margin > 0, "measured margin")
        print(f"width {u}, N0={cutoff(u)}: margin below 1/{cap} = {margin}")

    cap = Fraction(1, 94)
    coarse = 1 << 40
    seed_free = Fraction(cutoff(k - 1)) + Fraction(2, 3) * (1 << (k - 1))
    for label, bound in (("coarse", coarse), ("seed-free", seed_free)):
        margin = cap - certified_bound(64, q, Fraction(bound))
        require(margin > 0, label + " margin")
        print(f"width 64 {label} margin: {margin}")
    crossing = (cap - certified_bound(64, q, Fraction(0))) * 63 * (1 << 64)
    last = Fraction(floor(q * crossing), q)
    require(certified_bound(64, q, last) < cap, "last passing mesh-sized W")
    rejected(lambda: require(certified_bound(64, q, last + Fraction(1, q)) < cap,
                             "first excessive mesh-sized W"), "first excessive mesh-sized W")
    rejected(lambda: require(certified_bound(64, q, crossing) < cap, "strict margin equality"),
             "strict margin equality")
    rejected(lambda: require(certified_bound(63, q, Fraction(0)) < cap, "one width early"),
             "one width early")
    n0 = cutoff(64)
    require(Fraction(3, 4) - Fraction(1, n0) > cap, "wrong history control")
    require(Fraction(n0 - k + 1, 2 * n0) - Fraction(1, q) > cap, "wrong tail control")
    print("same rule with zero history, and same certificate with zero tail: both exceed 1/94")


def main():
    example = min(Fraction(1, 2), 2 * Fraction(3, 4) - 1) - Fraction(3, 8)
    require(example == Fraction(1, 8), "B sign counterexample")
    print(f"B(1/2,3/4)={example}")
    literal_profile(9)
    literal_profile(6, alternate=True)
    carry_controls()
    signed_extrema()
    certificates()


if __name__ == "__main__":
    main()
