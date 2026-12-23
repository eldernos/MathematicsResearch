"""Exact finite checks for Phase 84 F. Python standard library only."""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, prod
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def pools(width):
    size = 1 << ((width + 1) // 2)
    return {
        v: tuple(p for p in range(v * size, (v + 1) * size) if prime(p))
        for v in range((1 << (width - 1)) // size, (1 << width) // size)
    }


def suffixes(width, class_pools):
    end = 0
    offsets = {}
    for v, ps in reversed(class_pools.items()):
        offsets[v] = end
        end += width * len(ps)
    return offsets


def numerator(width):
    return (1 << (2 * width - 1)) * ((1 << width) - 1)


def norm_num(n, modulus):
    r = n % modulus
    return min(r, modulus - r)


def far(n, modulus):
    return 4 * norm_num(n, modulus) >= modulus


def swap_far(width, factor, j, p, r):
    modulus = p * r
    n = factor * numerator(width) * (r - p) % modulus
    return far(n * pow(2, 2 * width * j, modulus), modulus)


def energy(width, factor, ps):
    pairs = list(combinations(ps, 2))
    if not pairs:
        return Fraction(0)
    count = sum(swap_far(width, factor, j, p, r)
                for j in range(len(ps) // 2) for p, r in pairs)
    return Fraction(count, len(pairs))


def crt_odd(residues):
    modulus = prod(residues)
    value = 0
    for p, a in residues.items():
        cofactor = modulus // p
        value += a * cofactor * pow(cofactor, -1, p)
    value %= modulus
    return value if value % 2 else value + modulus


def adversary(width, class_pools, offsets, targets):
    residues = {}
    for v, ps in class_pools.items():
        for p in ps:
            coefficient = numerator(width) * pow(2, offsets[v], p) % p
            residues[p] = targets[p] * pow(coefficient, -1, p) % p
    seed = crt_odd(residues)
    require(gcd(seed, 2 * prod(residues)) == 1, "CRT seed is not a unit")
    for v, ps in class_pools.items():
        for p in ps:
            residue = seed * numerator(width) * pow(2, offsets[v], p) % p
            require(residue == targets[p], "CRT target was missed")
    return seed


def phase_mask(residue, modulus, shifts):
    return sum(1 << i for i, shift in enumerate(shifts)
               if far(residue * pow(2, shift, modulus), modulus))


def check_torus(spec):
    width, shifts = spec["width"], spec["shifts"]
    class_pools = pools(width)
    offsets = suffixes(width, class_pools)
    rows = []
    for v in spec["prefixes"]:
        ps = class_pools[v]
        require(len(ps) // 2 == 1, "fixture needs one swap per pool")
        p, r = ps[-2:]
        modulus = p * r
        coeff = numerator(width) * (r - p) * pow(2, offsets[v], modulus)
        divisor = gcd(coeff, modulus)
        modulus //= divisor
        coeff //= divisor
        counts = Counter(phase_mask(a, modulus, shifts) for a in range(modulus))
        require(sum(n for m, n in counts.items() if m & 1 == 0)
                == 1 + 2 * (modulus // 4), "one-time near count")
        rows.append((modulus, coeff, counts))

    period = prod(modulus for modulus, _, _ in rows)
    factored = Counter({masks: prod(rows[i][2][mask] for i, mask in enumerate(masks))
                       for masks in product(*(counts for _, _, counts in rows))})
    direct = Counter(tuple(phase_mask(q * coeff, modulus, shifts)
                           for modulus, coeff, _ in rows) for q in range(period))
    require(direct == factored, "multi-time mask CRT factorization")
    short_length = (width + 1) * sum(map(len, pools(width + 1).values())) - max(shifts)
    orbit = Counter(tuple(phase_mask((1 << a) * coeff, modulus, shifts)
                          for modulus, coeff, _ in rows) for a in range(short_length))
    print(f"CRT swap-mask period={period} shifts={shifts} "
          f"joint-near={direct[(0, 0)]}/{period} populated-masks={len(direct)} "
          f"q=1-short-joint-near={orbit[(0, 0)]}/{short_length}")


def terminal_target(width, slots, p):
    coordinates = slots - 1
    grid = 1
    while (grid + 1) ** coordinates <= 1 << (width - 1):
        grid += 1
    multipliers = [pow(2, width * j, p) - 1 for j in range(1, slots)]
    seen = {}
    for a in range(grid ** coordinates + 1):
        cell = tuple((a * b % p) * grid // p for b in multipliers)
        if cell in seen:
            target = a - seen[cell]
            require(0 < target < p, "terminal CRT target is not a unit")
            return target, grid
        seen[cell] = a
    raise ValueError("pigeonhole collision missed")


def check_obstruction(width, slots):
    class_pools = pools(width)
    offsets = suffixes(width, class_pools)
    all_primes = [p for ps in class_pools.values() for p in ps]
    seed = adversary(width, class_pools, offsets, dict.fromkeys(all_primes, 1))
    max_shift = 9 * width // 8
    max_gap = Fraction(0)
    deeper = []
    for a in range(max_shift + 1):
        for v, ps in class_pools.items():
            for p, r in combinations(ps, 2):
                denom = p * r
                delta = Fraction(norm_num((1 << a) * (r - p), denom), denom)
                max_gap = max(max_gap, delta)
                require(abs(Fraction((1 << a) * (r - p), denom))
                        < Fraction(2) ** (a - (3 * width) // 2 + 2),
                        "Phase 83 simultaneous pair envelope")
                for j in range(1, len(ps) // 2):
                    if swap_far(width, seed << (a + offsets[v]), j, p, r):
                        deeper.append((a, v, j, p, r))
    require(max_gap < Fraction(1, 4) and deeper, "no terminal/deeper separation")

    targets = {p: terminal_target(width, slots, p) for p in all_primes}
    terminal_seed = crt_odd({p: targets[p][0] * pow(2, -(2 * width - 1 + offsets[v]), p) % p
                             for v, ps in class_pools.items() for p in ps
                             })
    require(gcd(terminal_seed, 2 * prod(all_primes)) == 1, "terminal seed is not a unit")
    for v, ps in class_pools.items():
        for p in ps:
            target, grid = targets[p]
            base = terminal_seed * pow(2, offsets[v] + 2 * width - 1, p) % p
            require(base == target, "terminal CRT target was missed")
            for j in range(1, slots):
                require(grid * norm_num(base * (pow(2, j * width, p) - 1), p) < p,
                        "terminal-slot pigeonhole coordinate")
    terminal_bound = Fraction(slots - 1, targets[all_primes[0]][1])
    for v, ps in class_pools.items():
        for assignment in permutations(ps, slots):
            phase = sum(Fraction(1 << ((j + 2) * width - 1), p)
                        for j, p in enumerate(reversed(assignment)))
            center = sum(Fraction(targets[p][0], p) for p in assignment)
            difference = ((terminal_seed << offsets[v]) * phase - center) % 1
            require(min(difference, 1 - difference) < terminal_bound,
                    "terminal-slot phase bound")
    print(f"BA-332 width={width} shifts=0..{max_shift} max-terminal-gap={max_gap} "
          f"first-far-deeper={deeper[0]} terminal-slots={slots} "
          f"grid={targets[all_primes[0]][1]}")
    return seed


def check_orbit(width, seed, length, label):
    class_pools = pools(width)
    offsets = suffixes(width, class_pools)
    window = 2 * width - 1
    clean = [v for v, ps in class_pools.items() if len(ps) >= 2 and gcd(seed, prod(ps)) == 1]
    totals = []
    by_pool = {v: [] for v in clean}
    for a in range(length):
        loss = Fraction(0)
        for v, ps in class_pools.items():
            mu = energy(width, seed << (a + offsets[v]), ps)
            loss += min(1, mu)
            if v in by_pool:
                by_pool[v].append(mu)
        totals.append(loss)
    blocks = [totals[start:start + window] for start in range(0, length, window)]
    for v, values in by_pool.items():
        for start in range(length - window + 1):
            require(sum(values[start:start + window]) >= len(class_pools[v]) // 2,
                    "escape over all full matching rows")
    low = [sum(value <= 1 for value in block) for block in blocks]
    print(f"orbit {label} width={width} shifts={length} clean-pools={len(clean)} "
          f"energy<=1={sum(low)}/{length} "
          f"blocks-with-return={sum(n > 0 for n in low)}/{len(blocks)} "
          f"max-low-per-block={max(low)}")


def check_moments(width):
    class_pools = pools(width)
    offsets = suffixes(width, class_pools)
    v = max(class_pools, key=lambda key: len(class_pools[key]))
    ps = class_pools[v]
    m = len(ps)
    require(4 <= m <= 8, "moment fixture needs two swaps and small factorial")
    for a in range(2 * width - 1):
        factor = (1 << (a + offsets[v])) * 5
        histogram = Counter(sum(swap_far(width, factor, j, perm[-2*j-2], perm[-2*j-1])
                                for j in range(m // 2)) for perm in permutations(ps))
        mu = energy(width, factor, ps)
        require(sum(histogram.values()) == factorial(m), "permutation enumeration")
        require(Fraction(sum(x * n for x, n in histogram.items()), factorial(m)) == mu,
                "full-matching first moment")
        second = Fraction(sum(x*x*n for x, n in histogram.items()), factorial(m))
        require(second <= mu + 6 * mu**2, "full-matching second moment")
        loss = sum(Fraction(x*n, 4+x) for x, n in histogram.items()) / factorial(m)
        require(loss >= min(Fraction(1), mu) / 11, "rational contraction inequality")
    print(f"full matching width={width} prefix={v} primes={ps} "
          f"permutations={factorial(m)} shifts={2 * width - 1}")


def check_coupling(width):
    all_pools = [(k, ps) for k in range(2, width + 1) for ps in pools(k).values() if ps]
    orders = [(k, ps[::-1]) for k, ps in all_pools]
    shift_terms = []
    completed = []
    prefix = Fraction(0)
    time = 0
    for k, ps in orders:
        start = time
        for p in ps:
            term = Fraction(1 << (k - 1), p * (1 << time))
            prefix += term
            shift_terms.extend((start, prefix, time + r) for r in range(k))
            time += k
        z = sum(Fraction(1 << ((j + 2) * k - 1), p)
                for j, p in enumerate(reversed(ps)))
        completed.append((time, z))

    class_start = sum(k * len(ps) for k, ps in orders if k < width)
    count = 0
    partial = 0
    for i in range(class_start, time):
        for j in range(i + 1, time):
            start, left, t = shift_terms[i]
            _, right, u = shift_terms[j]
            require((t, u) == (i, j), "shift indexing")
            previous = sum(z / (1 << end) for end, z in completed if end <= start)
            for h in range(1, 9):
                q = h * ((1 << (u - t)) - 1)
                earlier = sum((q << (t - end)) * z for end, z in completed if end <= start)
                active = h * ((1 << u) * (right - previous) - (1 << t) * (left - previous))
                require(h * ((1 << u) * right - (1 << t) * left) == earlier + active,
                        "coupled all-shift phase identity")
                count += 1
                partial += all(end != j + 1 for end, _ in completed)
    require(partial > 0, "partial cuts were not exercised")
    print(f"coupling width={width} mode-lag-shift identities={count} partial-end-cuts={partial}")


def main():
    config = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"))
    check_torus(config["torus"])
    for width in config["obstruction_widths"]:
        seed = check_obstruction(width, config["terminal_slots"])
        length = (width + 1) * sum(map(len, pools(width + 1).values()))
        check_orbit(width, seed, length, "CRT")
    for case in config["short_orbits"]:
        width, h, d, length = (case[key] for key in ("width", "mode", "lag", "length"))
        require(1 <= h <= 8 and 1 <= d < (width + 1)**3, "inadmissible mode or lag")
        require(1 <= length <= (width + 1) * sum(map(len, pools(width + 1).values())),
                "class-prefix length out of range")
        check_orbit(width, h * ((1 << d) - 1), length, f"h={h} d={d}")
    check_moments(config["moment_width"])
    check_coupling(config["coupled_width"])
    print("PASS (finite certificate)")


if __name__ == "__main__":
    main()
