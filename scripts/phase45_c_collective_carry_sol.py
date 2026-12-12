"""Exact finite replay for Phase 45 Track C."""

from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, lcm


RADICES = ((2, 3, 1, 1), (3, 5, 2, 2))
NORMALIZED = (15, 20, 21, 28, 30, 35, 42)
SEEDS = (5, 20, 7, 28, 10, 35, 14)
WIDE = (1, 2, 4, 8, 10, 40)
N = 256
CUTOFF = 448


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def strip(index, prime):
    while index % prime == 0:
        index //= prime
    return index


def valuation(index, prime):
    power = 0
    while index % prime == 0:
        index //= prime
        power += 1
    return power


def powers(base, limit):
    value = 1
    while value <= limit:
        yield value
        value *= base


def sign(index, base):
    if base == 2:
        return 1 if index % 2 == 0 else -1
    return 1 if index % 4 == 1 else -1


def floor(value):
    return value.numerator // value.denominator


def phase(value):
    return value - floor(value)


def atom(base, factor, index):
    return Q(factor, index * base**index)


def bound(base, factor, spacing, index):
    """Sum with minimum spacing starting no earlier than index."""
    return Q(factor * base**spacing, index * base**index * (base**spacing - 1))


def owner(base, seed):
    if seed == 1:
        return 0
    if base == 2:
        if seed % 8 == 0 and strip(seed // 8, 5) == 1:
            return 1
        for template in SEEDS:
            scale, remainder = divmod(seed, template)
            if remainder == 0 and gcd(scale, 210) == 1:
                if any(20 * scale < 21 * shell for shell in powers(3, scale)):
                    return 2
        return 3
    if strip(strip(seed, 7), 11) == 1:
        return 1
    return 2 if seed % 4 == 1 else 3


def enumerated_seeds(base, prime, spacing):
    if base == 2:
        smooth = {8 * power for power in powers(5, CUTOFF // 8)}
        structured = {
            scale * template
            for shell in powers(3, CUTOFF)
            for scale in range(shell, (21 * shell + 19) // 20)
            if gcd(scale, 210) == 1
            for template in SEEDS
            if scale * template <= CUTOFF
        }
    else:
        smooth = {
            first * second
            for first in powers(7, CUTOFF)
            for second in powers(11, CUTOFF // first)
        } - {1}
        structured = {
            seed
            for seed in range(1, CUTOFF + 1, 4)
            if seed % prime and seed != 1 and seed not in smooth
        }
    seeds = {m for m in range(1, CUTOFF + 1, spacing) if m % prime}
    return ({1}, smooth, structured, seeds - ({1} | smooth | structured))


def native_components(base, prime, factor, spacing):
    direct = [set() for _ in range(4)]
    for index in range(1, CUTOFF + 1, spacing):
        direct[owner(base, strip(index, prime))].add(index)
    enumeration = [
        {seed * power for seed in group for power in powers(prime, CUTOFF // seed)}
        for group in enumerated_seeds(base, prime, spacing)
    ]
    check(direct == enumeration, "seed generation and direct ownership differ")
    terms = {i: atom(base, factor, i) for i in range(1, CUTOFF + 1, spacing)}
    partial = Q(0)
    by_owner = [Q(0) for _ in direct]
    for i, term in terms.items():
        owners = [j for j, group in enumerate(enumeration) if i in group]
        check(len(owners) == 1, "index has multiple or missing owners")
        partial += term
        by_owner[owners[0]] += term
        check(partial == sum(by_owner), "cutoff equality")
    check(
        by_owner[0] == terms[1] + sum(
            (atom(base, factor, j) for j in powers(prime, CUTOFF) if j > 1), Q(0)
        ),
        "Stoneham core",
    )
    if base == 2:
        smooth = sum(
            Q(1, 8 * j * k * (2**8) ** (j * k))
            for j in powers(3, CUTOFF // 8)
            for k in powers(5, CUTOFF // (8 * j))
        )
        check(by_owner[1] == smooth, "dilated binary smooth support")
        seed_two = {2 * j for j in powers(3, CUTOFF // 2)}
        seed_four = {4 * j for j in powers(3, CUTOFF // 4)}
        dilated = {
            16 * j * k
            for j in powers(3, CUTOFF // 16)
            for k in powers(2, CUTOFF // (16 * j))
        }
        support = seed_two | seed_four | dilated
        check(len(support) == len(seed_two) + len(seed_four) + len(dilated) and support <= direct[3],
              "disjoint binary normal subseries of the complement")
    else:
        smooth = sum(
            terms[i] for i in terms if strip(strip(strip(i, 5), 7), 11) == 1
        ) - by_owner[0]
        check(by_owner[1] == smooth, "ternary masked smooth support")
        rays = [
            [m * j for j in powers(7, CUTOFF // m)] for m in terms if m % 7
        ]
        check(Counter(i for ray in rays for i in ray) == Counter(terms.keys()),
              "ternary axis-7 ray partition")
        check(sum(terms[i] for i in rays[0]) == Q(2, 3) + sum(
            Q(2, i * 3**i) for i in powers(7, CUTOFF) if i > 1
        ), "ternary axis-7 Stoneham core")
    return by_owner, terms, direct


def check_change_of_variable():
    for k in range(1, 81):
        expanded = sum(
            Q(2**n * sign(k - n, 2) * comb(k - 1, n - 1), n)
            for n in range(1, k + 1)
        )
        check(expanded == Q(1 - sign(k, 2), k), "logarithm substitution coefficient")


def prime_factors(integer):
    factors = []
    for candidate in range(2, isqrt(integer) + 1):
        if integer % candidate == 0:
            factors.append(candidate)
            integer = strip(integer, candidate)
    if integer > 1:
        factors.append(integer)
    return factors


def is_prime(integer):
    return integer > 1 and prime_factors(integer) == [integer]


def check_reset(base, axis, packet, layers, expected_integral=True):
    """Clear the rational diagonal and check it modulo each axis prime power."""
    for k in layers:
        indices = [index * axis**k for index, _ in packet]
        coefficients = [weight / index for index, (_, weight) in zip(indices, packet)]
        denominator = lcm(*(c.denominator for c in coefficients))
        for prime in prime_factors(axis):
            modulus = prime ** valuation(denominator, prime)
            numerator = sum(
                c.numerator * (denominator // c.denominator) * pow(base, -index, modulus)
                for index, c in zip(indices, coefficients)
            )
            check((numerator % modulus == 0) == expected_integral, "reset integrality mismatch")


def signed_sum(base, packet):
    return sum((w * Q(sign(i, base), i) for i, w in packet), Q(0))


def native_weights(base, prime, packet, residual):
    check(signed_sum(base, packet) == 0, "weighted signed sum")
    seeds = {m for m, _ in packet}
    check(max(seeds) < prime * min(seeds), "weighted reset spread")
    check(all(weight.denominator % prime for _, weight in packet), "axis-integral packet weights")
    factor = 1 if base == 2 else 2
    native = {m * prime**j: atom(base, factor, m * prime**j) for m in seeds for j in range(3)}
    allocated = Counter()
    for tags in (packet, residual):
        check(len({m for m, _ in tags}) == len(tags), "duplicate seed within a tag")
        for m, weight in tags:
            check(0 < weight <= 1, "native tag weights must be positive and at most one")
            for j in range(3):
                index = m * prime**j
                allocated[index] += weight * atom(base, factor, index)
    check(allocated == native, "packet and residual tags must conserve each native atom")
    check_reset(base, prime, packet, range(4))


def check_large_prime_threshold():
    # This Mersenne prime exceeds the factorial bound even at axis 5, offset 2.
    exponent = 1279
    q = (1 << exponent) - 1
    lucas_lehmer = 4
    for _ in range(exponent - 2):
        lucas_lehmer = (lucas_lehmer * lucas_lehmer - 2) % q
    check(is_prime(exponent) and lucas_lehmer == 0, "threshold replay modulus must be prime")

    B, W = 2, 2
    for base, axis, multiplier in ((2, 3, 2), (3, 5, 3)):
        for offset in range(3):
            K = axis ** (offset + 1) - 1
            clearing = B * factorial(K)
            bound = W * K * clearing
            check(q > max(B, K, bound), "Barrier 8 catalogue threshold")
            top = q * axis**offset
            for companion_weight, cancels in ((Q(multiplier, B), True), (Q(1, B), False)):
                packet = ((top, Q(1, B)), (multiplier * top, companion_weight), (top + 2, Q(1)))
                check(len({strip(index, axis) for index, _ in packet}) == len(packet)
                      and max(index for index, _ in packet) < axis * top, "threshold packet spread and seeds")
                check(all(B % w.denominator == 0 and abs(w) <= W for _, w in packet),
                      "bounded catalogue weights")
                local = sum(w * Q(sign(i, base), i // q) for i, w in packet if i % q == 0)
                cleared = clearing * local
                check(cleared.denominator == 1 and abs(cleared) <= bound, "cleared local sum")
                scaled = q * signed_sum(base, packet)
                residue = scaled.numerator * pow(scaled.denominator, -1, q) % q
                check(residue * clearing % q == cleared.numerator % q, "isolation of the q-part")
                check((residue == 0) == (local == 0) == cancels, "bounded catalogue obstruction")


def check_packets():
    seven = tuple((i, Q(1)) for i in NORMALIZED)
    check(tuple(strip(i, 3) for i in NORMALIZED) == SEEDS, "seven distinct seed offsets")
    check([420 * sign(i, 2) // i for i in NORMALIZED] == [-28, 21, -20, 15, 14, -12, 10],
          "seven-ray cleared numerator")
    for scale in (1, 19, 29):
        check(gcd(scale, 210) == 1, "admissible coprime scale")
        packet = tuple((i * scale, w) for i, w in seven)
        check(signed_sum(2, packet) == 0, "scaled seven-ray signed cancellation")
        check_reset(2, 3, packet, range(5))
    for level in range(4):
        left = (441 * 3**level + 9) // 10
        right = 45 * 3**level
        for shift in sorted({left, right - 1}.intersection(range(left, right))):
            prefix = sum(
                (atom(2, 1, n) for n in range(1, shift + 1) if owner(2, strip(n, 3)) == 2),
                Q(0),
            )
            check(prefix.denominator % 3 != 0, "shared shell prefix has a 3-pole")

    for base, prime, multiplier in ((2, 3, 2), (3, 5, 3)):
        seed = 11
        companion = multiplier * seed
        unscaled = ((seed, Q(1)), (companion, Q(multiplier)))
        check(signed_sum(base, unscaled) == 0, "unscaled companion cancellation")
        check_reset(base, prime, unscaled, range(4))
        native_weights(base, prime, ((seed, Q(1, multiplier)), (companion, Q(1))),
                       ((seed, Q(multiplier - 1, multiplier)),))
        for offset in (0, 1, 2):
            cap = prime ** (offset + 1) - 1
            clearing = factorial(cap)
            top = prime**offset
            for include_companion in (False, True):
                chosen = [i for i in range(1, top) if i % 9 == 1 and (base == 2 or i % 2)]
                chosen.append(top)
                if include_companion:
                    chosen.append(multiplier * top)
                local = sum(Q(sign(i, base), i) for i in chosen)
                cleared = local * clearing
                check(cleared.denominator == 1 and 0 < abs(cleared) <= cap * clearing,
                      "unweighted local barrier")
                for q in (127, 131, 137):
                    unit_sum = sum(sign(i, base) * pow(i, -1, q) for i in chosen) % q
                    check((cleared.numerator * pow(clearing, -1, q)) % q == unit_sum,
                          "local reduction after clearing")

    used = set()
    for q in (q for q in range(5, 400) if is_prime(q)):
        if q in (5, 7):
            companion = {5: 2, 7: 4}[q]
        else:
            companion = q - (1 if q % 3 == 2 else 5)
        check(companion not in used and companion % 3 and companion % 2 == 0,
              "binary companion is not disjoint and 3-free")
        used.add(companion)
        native_weights(2, 3, ((q, Q(1)), (companion, Q(companion, q))),
                       ((companion, Q(q - companion, q)),))
    used.clear()
    ternary_primes = [q for q in range(1009, 1300) if is_prime(q)][:24]
    check(len(ternary_primes) == 24, "ternary replay range has too few primes")
    for q in ternary_primes:
        companion = next(
            m for m in range(q // 2 + 1, q)
            if m not in used and m % 3 == 0 and m % 5 and m % 4 == (q + 2) % 4
        )
        check(not is_prime(companion), "ternary companion must be composite")
        used.add(companion)
        native_weights(3, 5, ((q, Q(1)), (companion, Q(companion, q))),
                       ((companion, Q(q - companion, q)),))

    # The startup is 3-integral, but the first completed diagonal need not be.
    startup = atom(2, 1, 5)
    check(startup.denominator % 3 != 0 and (startup + atom(2, 1, 15)).denominator % 3 == 0,
          "Theorem 7 window counterexample without the reset hypothesis")
    check_reset(2, 3, ((15, Q(1)),), range(3), expected_integral=False)
    check_large_prime_threshold()

    for sieve in (Q(0), Q(1, 7), Q(1)):
        packet = ((11, sieve), (10, Q(10, 11) * sieve))
        check(signed_sum(2, packet) == 0, "sieve-weighted cancellation")
        check_reset(2, 3, packet, range(3))
    for denominator in (3, 9):
        packet = ((11, Q(1, denominator)), (22, Q(2, denominator)))
        check(signed_sum(2, packet) == 0, "signed sum with an axis prime denominator")
        check_reset(2, 3, packet, range(5), expected_integral=(denominator == 3))

    check(sum(Q(1, i) for i in WIDE[1:]) == 1, "wide reciprocal identity")
    q = 7
    for residue in range(4):
        packet = tuple((q * i * 3**residue, Q(1)) for i in WIDE)
        check(signed_sum(2, packet) == 0, "wide residue packet")
        check(max(i for i, _ in packet) < 81 * min(i for i, _ in packet), "wide reset spread")
        check_reset(2, 81, packet, range(4))
    original = {q * i * 3**j for i in WIDE for j in range(16)}
    split = {q * i * 3**r * 81**j for i in WIDE for r in range(4) for j in range(4)}
    check(original == split and len(split) == 16 * len(WIDE), "smooth-axis dissection")

    axis = 1105
    q = 101
    representatives = [next(i for i in range(r, 97, 24) if gcd(i, axis) == 1) for r in range(1, 25)]
    packet = tuple((q * i, Q(i)) for i in representatives)
    for prime, order in ((5, 4), (13, 12), (17, 8)):
        check((axis - 1) % order == 0 and pow(2, order, prime) == 1
              and all(pow(2, j, prime) != 1 for j in range(1, order)), "composite-axis orders")
        frequencies = Counter(index % order for index, _ in packet)
        check(frequencies == {i: 24 // order for i in range(order)}, "complete cyclotomic residues")
    check_reset(2, axis, packet, range(5))
    scaled = tuple((i, w / Q(97)) for i, w in packet)
    check(all(0 < w <= 1 and gcd(w.denominator, axis) == 1 for _, w in scaled), "composite tags")
    check_reset(2, axis, scaled, range(5))
    for q in (11, 13, 17, 19, 23, 29):
        for divisor in (1, 5):
            ternary = tuple((q * i, Q(i, divisor)) for i in (1, 3, 5))
            classes = {j: sum(w / i for i, w in ternary if i % 6 == j) for j in (1, 3, 5)}
            check(set(classes.values()) == {Q(1, q * divisor)}, "ternary axis-7 class totals")
            check_reset(3, 7, ternary, range(5))
    print("reset replay passed for axes 3, 5, 7, 81, 1105")


def digits(base, value, shifts):
    return tuple(floor(base * phase(base**n * value)) for n in shifts)


def check_carry_algebra(base, components):
    total = sum(components)
    a = components[0]
    defect = []
    for n in range(31):
        phases = [phase(base**n * x) for x in components]
        u, v = phases[0], sum(phases[1:])
        carry = floor(u + v)
        t = phase(base**n * total)
        check(u + v - carry == t, "multicomponent phase")
        rho = phase(v)
        check(v - carry == rho - (u + rho >= 1), "single effective carry")
        running, total_carry = u, 0
        for piece in reversed(phases[1:]):
            step = running + piece
            total_carry += floor(step)
            running = phase(step)
        check(total_carry == carry and running == t, "permuted sequential carry")
        signed = sum(
            (phase(base**n * abs(x)) if x >= 0 else -phase(base**n * abs(x)))
            for x in components[1:]
        )
        check(phase(u + signed) == t, "signed fractional representatives")
        for width in range(1, 5):
            radix = base**width
            baseline = floor(radix * u)
            word = (baseline + floor(phase(radix * u) + radix * rho)) % radix
            check(word == floor(radix * t), "carry identity for a word")
        defect.append(t - u)
    for start, length in ((0, 30), (2, 25), (6, 1)):
        start_indices = range(start, start + length)
        observed = sum(digits(base, total, start_indices)) - sum(digits(base, a, start_indices))
        expected = (base - 1) * sum(defect[start:start + length]) + defect[start] - defect[start + length]
        check(observed == expected, "window telescope")
    for bins in (1, 3, 7, 13):
        low_error = Q(0)
        high_error = Q(0)
        for i in range(bins):
            left, right = Q(i, bins), Q(i + 1, bins)
            residues = [
                n for n in range(30) if left <= phase(base**n * (total - a)) < right
            ]
            for endpoint, lower in ((left, True), (right, False)):
                error = Q(sum(phase(base**n * a) >= 1 - endpoint for n in residues), 30)
                error -= endpoint * Q(len(residues), 30)
                if lower:
                    low_error += error
                else:
                    high_error += error
        mean = sum(defect[:30]) / Q(30)
        check(-Q(1, bins) - high_error <= mean <= Q(1, bins) - low_error, "threshold sandwich")


def certified_floor(lower, upper, scale):
    a, b = floor(lower * scale), floor(upper * scale)
    check(a == b, "insufficient cutoff to certify a floor")
    return a


def check_shell_counts():
    scale_residues = [r for r in range(1, 211) if gcd(r, 210) == 1]
    check(owner(2, 5 * 83) == 2 and prime_factors(5 * 83) == [5, 83], "large-prime packet scale")
    for stop in (44, 81, 256, 448, 729, 4096):
        counted = 0
        lengths = Q(0)
        collapsed = Q(0)
        for seed in SEEDS:
            for layer in powers(3, stop // seed):
                for shell in powers(3, stop // (seed * layer)):
                    upper = min(stop // (seed * layer), (21 * shell - 1) // 20)
                    counted += sum(
                        (upper - r) // 210 - (shell - 1 - r) // 210
                        for r in scale_residues
                    )
                    lengths += min(Q(21 * shell, 20), Q(stop, seed * layer)) - shell
            for joint_power in powers(3, stop // seed):
                width = min(Q(21, 20), Q(stop, seed * joint_power)) - 1
                collapsed += ((3 * joint_power - 1) // 2) * width
        direct = sum(owner(2, strip(i, 3)) == 2 for i in range(1, stop + 1))
        check(counted == direct, "exact shell arrival fiber count")
        check(lengths == collapsed, "geometric shell and layer collapse")


def finite_native_profile(base, factor, spacing, components, terms):
    error = bound(base, factor, spacing, max(terms) + spacing)
    total = sum(components)
    powers_n = [base**n for n in range(N + 1)]
    all_floors = [certified_floor(total, total + error, scale) for scale in powers_n]
    by_component = [
        [certified_floor(value, value + error, scale) for scale in powers_n]
        for value in components
    ]
    carries = Counter(
        all_floors[n] - sum(floors[n] for floors in by_component) for n in range(N)
    )
    check(all(0 <= carry <= 3 for carry in carries), "native carry range")
    output = [all_floors[n + 1] - base * all_floors[n] for n in range(N)]
    core = [by_component[0][n + 1] - base * by_component[0][n] for n in range(N)]
    digit_differences = []
    for component in components[1:]:
        head = component + components[0]
        floors = [certified_floor(head, head + error, scale) for scale in powers_n]
        digit_differences.append(sum(floors[n + 1] - base * floors[n] - core[n] for n in range(N)))
    check_carry_algebra(base, components)
    prefix = Q(0)
    wraps = 0
    for n in range(N):
        prefix = base * prefix + (Q(factor, n) if n in terms else 0)
        increment = all_floors[n] - floor(prefix)
        check(increment in (0, 1), "native prefix wrap is an indicator")
        wraps += increment
    print(
        f"base {base}, shifts {N}, cutoff {CUTOFF}: carry bins "
        f"{tuple(carries[i] for i in range(4))}, output digits "
        f"{tuple(output.count(i) for i in range(base))}, core digits "
        f"{tuple(core.count(i) for i in range(base))}, wraps {wraps}, "
        f"digit sum changes {sum(output) - sum(core)} vs individual {tuple(digit_differences)}"
    )
    return total, total + error


def rough_profiles(base, prime, factor, spacing, terms, owners):
    residual = owners[3] if base == 2 else owners[2] | owners[3]
    for y in (11, 19, 31, 61, 127):
        filters = {name: set() for name in ("largest", "prime", "least")}
        for index in terms:
            seed = strip(index, prime)
            factors = prime_factors(seed)
            if not factors:
                continue
            if factors[-1] > y:
                filters["largest"].add(index)
            if seed > y and is_prime(seed):
                filters["prime"].add(index)
            if factors[0] > y:
                filters["least"].add(index)
        first = next(q for q in range(y + 1, CUTOFF) if is_prime(q))
        check(filters["prime"] <= filters["least"] <= filters["largest"], "filter nesting")
        smooth = {i for i in terms if all(p <= y for p in prime_factors(i))}
        check(smooth == terms.keys() - filters["largest"], "full smooth head complement")
        filters["residual"] = filters["largest"] & residual
        check(filters["least"] <= filters["residual"], "rough seeds belong to the residual")
        if base == 2:
            check(filters["largest"] - filters["residual"] == filters["largest"] & owners[2],
                  "large prime factors in the binary packet family")
        else:
            check(filters["largest"] == filters["residual"], "ternary high-prime ownership")
        counts = []
        windows = []
        for name, indices in filters.items():
            check(min(indices) == first, f"{name} first arrival")
            counts.append(sum(i <= N for i in indices))
            ordered = sorted(indices)
            full = sum(terms[i] for i in ordered)
            upper_error = bound(base, factor, spacing, max(terms) + spacing)
            check(terms[first] < full <= full + upper_error <= terms[first] + bound(
                base, factor, spacing, ordered[1]
            ), "absolute tail envelope")
            prefix = Q(0)
            remaining = full
            for n in range(0, N + 1):
                if n in indices:
                    remaining -= terms[n]
                prefix = base * prefix + (Q(factor, n) if n in indices else 0)
                shift_tail = base**n * remaining
                check(prefix + shift_tail == base**n * full, "prefix/tail recurrence")
                check(0 <= shift_tail <= Q(factor, (base - 1) * (n + 1)), "geometric tail")
                future = [i for i in ordered if i > n]
                if len(future) >= 2:
                    lower = base**n * terms[future[0]]
                    upper = lower + base**n * bound(base, factor, spacing, future[1])
                    check(lower <= shift_tail <= upper, "two-arrival enclosure")
                if n % 16 == 0:
                    for q in indices:
                        if n // 2 < q <= n and is_prime(q):
                            check(valuation(prefix.denominator, q) == 1, "retained prime pole")
            delta = Q(1, 8)
            m = 1
            while base**m * (full + upper_error) <= delta:
                m += 1
            check(base**(m - 1) * (full + upper_error) <= delta < base**m * full,
                  "ambiguous exact window budget")
            windows.append(m)
        print(f"base {base}, y={y}, first={first}, arrivals {tuple(counts)}, lift windows {tuple(windows)}")


def check_signed_transfer():
    # Include exact boundary hits, negative seam crossings, and shifts outside a budget.
    for base in (2, 3):
        for head in (Q(0), Q(1, 2), Q(3, 7), Q(-2, 9)):
            for tail in (Q(0), Q(1, 256), Q(-1, 243), Q(1, 2)):
                delta = Q(1, 8)
                counts = Counter()
                head_phases = []
                output_phases = []
                for n in range(12):
                    u = phase(base**n * head)
                    eta = base**n * tail
                    small = abs(eta) <= delta
                    counts["bad"] += not small
                    counts["up"] += small and u + eta >= 1
                    counts["down"] += small and u + eta < 0
                    head_phases.append(u)
                    output_phases.append(phase(base**n * (head + tail)))
                difference = sum(output_phases) - sum(head_phases)
                observed = abs(difference + counts["up"] - counts["down"])
                check(observed <= 12 * delta + counts["bad"], "signed window transfer")
                check(abs(arc_discrepancy(head_phases) - arc_discrepancy(output_phases))
                      <= 2 * delta + Q(counts["bad"], 12), "arc window transfer")


def arc_discrepancy(phases):
    # An arc discrepancy is the difference of two centered cumulative counts.
    # Include both sides of each jump to get the supremum over half-open arcs.
    ordered = sorted(phases)
    upper = max(Q(i + 1, len(ordered)) - u for i, u in enumerate(ordered))
    lower = min(Q(i, len(ordered)) - u for i, u in enumerate(ordered))
    return upper - lower


def main():
    check_change_of_variable()
    check_packets()
    check_shell_counts()
    check_signed_transfer()
    intervals = []
    for base, prime, factor, spacing in RADICES:
        components, terms, owners = native_components(base, prime, factor, spacing)
        intervals.append(finite_native_profile(base, factor, spacing, components, terms))
        rough_profiles(base, prime, factor, spacing, terms, owners)
        for test in ((Q(1, 7), Q(2, 7), Q(1, 7), Q(0)),
                     (Q(1, 2), Q(-1, 2), Q(2, 3), Q(-2, 3)),
                     (Q(-1, 7), Q(5, 11), Q(-8, 9), Q(1, base))):
            check_carry_algebra(base, test)
    check(max(lower for lower, _ in intervals) <= min(upper for _, upper in intervals),
          "binary and ternary logarithm enclosures are disjoint")
    print("Phase 45 C exact replay passed")


if __name__ == "__main__":
    main()
