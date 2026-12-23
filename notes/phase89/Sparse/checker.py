"""Exact finite checks for the Phase 89 sparse binary construction."""

import argparse
from fractions import Fraction


def require(condition, description):
    if not condition:
        raise SystemExit(description)


def valuation(number):
    return (number & -number).bit_length() - 1


def height_exponent(shell):
    exponent = shell.bit_length() - 1
    return max(0, exponent // 2 - (exponent - 1).bit_length())


def digit(position):
    if position <= 1 << 16:
        return 0
    shell = (position - 1).bit_length() - 1
    spacing_exponent = shell - height_exponent(shell)
    index, offset = divmod(position - (1 << shell), 1 << spacing_exponent)
    return int(offset == 0 and valuation(index) % 2 == 0)


def list_shell(shell):
    # Independent generation: strip factors by division on the lattice.
    r = 0
    while 2 ** (r + 1) <= shell:
        r += 1
    h = max(1, 2 ** (r // 2) // 2 ** ((r - 1).bit_length()))
    q = 2**shell // h
    result = []
    for index in range(1, h + 1):
        odd = True
        reduced = index
        while reduced % 2 == 0:
            odd = not odd
            reduced //= 2
        if odd:
            result.append(2**shell + index * q)
    return result


def shell_checks():
    jumps = {-1: 0, 0: 0, 1: 0}
    for r in range(5, 257):
        before, after = (1 << r) - 1, 1 << r
        delta = height_exponent(after) - height_exponent(before)
        require(delta in jumps, "shell ratio")
        jumps[delta] += 1
        for m in (before, after, after + 1):
            inner = m.bit_length() - 1
            height = 1 << height_exponent(m)
            require((4 * inner * height) ** 2 >= m, "lower height")
            require(height == 1 or (inner * height) ** 2 <= m, "upper height")

    m = 256
    count = 0
    shells = (m - 1, m, m + 1, 32767, 32768, 32769)
    for p in [p for shell in shells for p in list_shell(shell)]:
        require(digit(p - 1) == 0 and digit(p) == 1 and digit(p + 1) == 0,
                "isolated one at a shell boundary or interior")
        count += 1
    for m in (16, 32, 128, 255, 256, 257, 511, 512, 32768):
        exponent = height_exponent(m)
        endpoint = 1 << (m + 1)
        require(digit(endpoint) == (exponent % 2 == 0), "right endpoint")
        require(digit(endpoint + 1) == 0, "right endpoint plus one")
    print(f"shell jumps down/same/up: {jumps[-1]}/{jumps[0]}/{jumps[1]}")
    print(f"independently enumerated isolated ones at six seam shells: {count}")


def lattice_digit(position, spacing, parity=True):
    index, offset = divmod(position, spacing)
    if offset or index <= 0:
        return 0
    if not parity:
        return 1
    # Equivalent characterization by divisibility by powers of four.
    while index % 4 == 0:
        index //= 4
    return int(index % 2 == 1)


def geometry_checks():
    pairs = 0
    for q in (1, 3, 16):
        for multiple in (8, 15, 16, 31, 32, 64):
            length = q * multiple
            bound = length // (8 * q)
            block = 1 << (bound.bit_length() - 1)
            w = block * q
            for a in range(0, 4 * w + 1):
                # Search the congruence class rather than round a formula.
                j = block
                while j * q <= a + w:
                    j += 4 * block
                first, second = j * q, (j + block) * q
                require(a < first - w + 1 and second + w - 1 <= a + length,
                        "geometry neighbor outside piece")
                differences = []
                for offset in range(1 - w, w):
                    if lattice_digit(first + offset, q) != lattice_digit(second + offset, q):
                        differences.append(offset)
                    require(lattice_digit(first + offset, q, False) ==
                            lattice_digit(second + offset, q, False),
                            "all-lattice negative control disagreement")
                require(differences == [0], "parity difference must be isolated")
                pairs += 1
    print(f"geometry pairs including B=1 and off-lattice offsets: {pairs}")


def word_at(shift, positions, width):
    value = 0
    for position in positions:
        distance = position - shift
        if 1 <= distance <= width:
            value |= 1 << (width - distance)
    return Fraction(value, 1 << width)


def distance(value):
    residue = value % 1
    return min(residue, 1 - residue)


def propagation_checks():
    tested = 0
    v, d = 65536, 2
    # Two shell pieces, one at a seam. The last two rows cut off earlier
    # positions to model an overwrite ending inside the original window.
    for seam, spacing, a, length in (
        (65536, 16, 0, 16384),
        (73728, 32, 0, 8192),
        (65536, 16, 8192, 8192),
        (73728, 32, 37, 8155),
    ):
        block = 1 << ((length // (8 * spacing)).bit_length() - 1)
        w = block * spacing
        j = block
        while j * spacing <= a + w:
            j += 4 * block
        centers = (seam + j * spacing, seam + (j + block) * spacing)
        positions = [
            seam + i for i in range(1, a + length + 1)
            if lattice_digit(i, spacing)
        ]
        for multiplier in (1, 2, 3, 4, 7, 8, 9, 255, 256, 257, 2**30 - 1):
            ell = (multiplier - 1).bit_length() + 2
            t, u = (center - ell for center in centers)
            require(v <= t < u <= v + v // (2 * d), "propagated shifts")
            require(multiplier**(1024 * d) <= 1 << (v - 1024 * d), "literal onset")
            width = ell + w - 1
            step = Fraction(1, 1 << width)
            truncated_difference = word_at(t, positions, width) - word_at(u, positions, width)
            require(abs(truncated_difference) == Fraction(1, 1 << ell), "center difference")
            endpoint_distances = [
                distance(multiplier * (truncated_difference + sign * step))
                for sign in (-1, 1)
            ]
            require(Fraction(1, 16) < min(endpoint_distances) and
                    abs(multiplier * truncated_difference) + multiplier * step < Fraction(1, 2),
                    "strict lower margin or modular wrap")
            require(Fraction(2, 1 << (v // (2 * d))) < Fraction(1, 16),
                    "propagated bound")
            tested += 1
    print(f"propagation pairs and both residual-tail endpoints: {tested}")


def count_checks():
    one_positions = list_shell(16) + list_shell(17) + list_shell(18)
    results = []
    for n in (131071, 131072, 131073, 262144, 262145, 270000):
        bits = [digit(i) for i in range(1, n + 1)]
        count = sum(p <= n for p in one_positions)
        changes = sum(a != b for a, b in zip(bits, bits[1:]))
        require(count == sum(bits), "one count at a partial shell")
        require(changes == 2 * count - bits[0] - bits[-1], "change endpoint identity")
        k = (n - 1).bit_length()
        risk = set()
        for p in one_positions:
            risk.update(range(max(0, p - k), min(p, n)))
        bits.extend(digit(i) for i in range(n + 1, n + k))
        window = sum(bits[:k])
        sampled = 0
        for start in range(n):
            sampled += int(window > 0)
            if start + 1 < n:
                window += bits[start + k] - bits[start]
        require(sampled == len(risk), "concentration charge")
        for start in range(n):
            if bits[start]:
                next_four = bits[start + 1:start + 4]
                require(not any(next_four), "visit interval isolation")
        results.append((n, count, changes, len(risk)))
    print(f"prefixes (length, ones, changes, nonzero windows): {results}")

    # Exact two-group discrepancy certificate on finite rational sample points.
    points = [
        Fraction(0), Fraction(1, 512), Fraction(1, 256),
        Fraction(1, 8), Fraction(1, 4), Fraction(1, 2),
    ]
    span = min(points[3] - points[2], 1 - points[-1] + points[0])
    lower_gap = min(Fraction(3, len(points)), span)
    # The two exact edge scans give the positive and negative suprema.
    positive = max(
        Fraction(j - i + 1, len(points)) - (points[j] - points[i])
        for i in range(len(points)) for j in range(i, len(points))
    )
    endpoints = sorted(set([Fraction(0), Fraction(1), *points]))
    negative = max(
        right - left - sum(left < p < right for p in points) / Fraction(len(points))
        for left in endpoints for right in endpoints if left <= right
    )
    require(1 - max(positive, negative) >= lower_gap, "two-sided discrepancy gap")
    print(f"finite discrepancy gap: {1-max(positive, negative)}, lower bound: {lower_gap}")


def saturation_checks():
    m, d, h, D = 20, 64, 8, 3
    v0, q = 1 << m, (1 << m) // h
    require(v0 >= 1024 * d * 3, "saturation onset even with rounded log of D")
    require(q // 2 - 2 * v0 // d > D.bit_length(), "strict saturation margin")
    stops = [v0 + j * q for j in range(h)]
    windows = [(left, left + q // 2) for left in stops]
    require(sum(right - left for left, right in windows) == v0 // 2,
            "half-cell count")
    require(Fraction(v0 // 2, 2 * v0) == Fraction(1, 4), "harmonic lower bound")
    for k in (1, 3, 7, 32):
        count = sum((right - 1) // k - (left - 1) // k for left, right in windows)
        require(count >= h * (q // 2 // k), "sampled dependent radix windows")
    print(f"saturation fixture (m, d, h, D, starts): {(m, d, h, D, v0 // 2)}")


def parity_removed_exception():
    h, q, d = 4096, 32, 2
    v = h * q
    multiplier = (1 << q) - 1
    require(v >= 1024 * d * (1 + q), "negative control onset")
    # All h periodic one bits give exactly this finite geometric sum.
    finite = sum(1 << (v - j * q) for j in range(1, h + 1))
    require(multiplier * finite == (1 << v) - 1, "periodic comparator")
    require(q - v < -(v // d), "every terminal continuation is exceptional")
    return v, multiplier, d


def prefix_checks():
    # The periodic prefix is balanced on inside-string starts up to order 2.
    word, repeats, zeros = "0011", 1024, 65
    prefix = word * repeats
    extended = prefix + "0" * zeros
    for k in (1, 2):
        targets = {format(j, f"0{k}b") for j in range(1 << k)}
        for target in targets:
            for bits in (prefix, extended):
                starts = len(bits) - k + 1
                frequency = Fraction(sum(bits[i:i+k] == target for i in range(starts)), starts)
                require(abs(frequency - Fraction(1, 1 << k)) < Fraction(1, 32),
                        "balanced finite prefix")
    v, d = len(prefix), 64
    require(zeros > v // d, "strict forced exception irrespective of tail")
    # A separate scaled fixture for the cutoff itself.
    require(d * 1024 <= 1 << 20, "large-start onset for multiplier one")
    n = 1 << 14
    require(n**60 <= 1 << n, "grid union estimate n^3 <= 2^(n/20)")
    require(96 * 40 * 4 < 1 << (n // 20), "tail sum from geometric envelope")
    print(f"balanced order-two prefix and forced zero window: {v}/{zeros}")

    cases = 0
    for K in (3, 5, 7):
        for multiplier in (1, 2, 5, 6, 16, 45):
            for tail in (Fraction(0), Fraction(1, 3), Fraction(7, 8)):
                grid = [((j + tail) * multiplier / (1 << K)) % 1 for j in range(1 << K)]
                grid_size = (1 << K) // min(1 << K, multiplier & -multiplier)
                require(len(set(grid)) == grid_size, "shifted grid size")
                for epsilon in (Fraction(1, 32), Fraction(1, 8), Fraction(1, 4)):
                    hits = sum(distance(point) <= epsilon for point in grid)
                    require(Fraction(hits, len(grid)) <= 2 * epsilon + Fraction(2, grid_size),
                            "closed exceptional arc grid bound")
                    cases += 1
    print(f"finite shifted-grid endpoint checks: {cases}")


def comparison_checks():
    log_two_lower = 2 * sum(Fraction(1, j * 3**j) for j in (1, 3, 5, 7, 9))
    sharp = 4 * 768**2 / log_two_lower
    coarse = 4 * 8192**2 / log_two_lower
    require(sharp < 3_410_000 < 6_000_000, "strict Phase 88 leading comparison")
    require(coarse / 4**4 < 6_000_000, "fixed rescaling leading comparison")
    require(Fraction((8192 * 56)**2 + 1, 1) / log_two_lower < 2**40,
            "explicit logarithmic cap")
    print("strict Phase 88 and rescaled leading constants: passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-no-exception", action="store_true")
    args = parser.parse_args()
    witness = parity_removed_exception()
    if args.require_no_exception:
        raise SystemExit("all-lattice control fails exclusion")
    shell_checks()
    geometry_checks()
    propagation_checks()
    count_checks()
    saturation_checks()
    prefix_checks()
    comparison_checks()
    print(f"all-lattice exception (v, D, d): {witness}")


if __name__ == "__main__":
    main()
