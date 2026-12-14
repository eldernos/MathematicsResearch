from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from math import ceil, floor


def require(condition, context):
    if not condition:
        raise RuntimeError(context)


def distance(a, b, period):
    gap = (a - b) % period
    return min(gap, period - gap)


def masks(points, period, threshold):
    return tuple(sum(1 << j for j, right in enumerate(points)
                     if distance(left, right, period) >= threshold)
                 for left in points)


def brute_counts(edges):
    @lru_cache(None)
    def solve(active):
        if active == 0:
            return 0, 0
        first = active & -active
        rest = active ^ first
        neighbors = edges[first.bit_length() - 1] & rest
        matching, independent = solve(rest)
        independent = max(independent, 1 + solve(rest & ~neighbors)[1])
        while neighbors:
            second = neighbors & -neighbors
            neighbors ^= second
            matching = max(matching, 1 + solve(rest ^ second)[0])
        return matching, independent

    return solve((1 << len(edges)) - 1)


def discrepancy_numerator(points, period):
    count = len(points)
    doubled = points + tuple(point + period for point in points)
    return min(period * (count - offset - 1)
               + count * (doubled[start + offset] - doubled[start])
               for start in range(count) for offset in range(count))


def short_arc_count(points, period, threshold):
    return max(sum((right - left) % period < threshold for right in points)
               for left in points)


def check_geometry():
    period = 12
    grids = 0
    instances = 0
    for count in range(1, 7):
        for points in combinations_with_replacement(range(period), count):
            grids += 1
            deficit = discrepancy_numerator(points, period)
            profile = period * count // 3
            for threshold in range(1, period // 2 + 1):
                instances += 1
                matching, independent = brute_counts(masks(points, period, threshold))
                require(matching == min(count // 2, count - independent),
                        ("matching optimum", points, threshold))
                require(min(threshold * count, matching * period) <= deficit
                        <= 2 * threshold * count + 2 * matching * period,
                        ("deficit bounds", points, threshold))
                if matching < count // 2:
                    require(deficit < 2 * threshold * count + matching * period,
                            ("nonsaturated bound", points, threshold))
                if 3 * threshold <= period:
                    require(independent == short_arc_count(points, period, threshold),
                            ("short arc", points, threshold))
                    if matching < count // 2:
                        require(deficit < threshold * count + matching * period,
                                ("sharp short arc bound", points, threshold))
                    # This integer threshold gives the graph just above
                    # (threshold - 1)/period, where its cost is approached.
                    profile = min(profile, (threshold - 1) * count + matching * period)
            if count >= 2:
                require(profile == min(deficit, period * count // 3),
                        ("capped profile identity", points))
    require(brute_counts(masks((0,) * 8 + (6,), 12, 3))[0] == 1, "star")
    require(brute_counts(masks((0, 4, 8), 12, 5)) == (0, 3), "wrapped triple")
    require(short_arc_count((0, 4, 8), 12, 5) == 2, "wrapped triple arc")
    require(brute_counts(masks((0, 3, 6, 9), 12, 4)) == (2, 2), "two components")
    print(f"geometry grids={grids} threshold_instances={instances} passed")


def taylor_head(cut):
    return sum((F(2 ** (2 * cut - k), k) for k in range(1, 2 * cut + 1)), F(0))


def bbp_term(k):
    t = 8 * k
    return F(4, t + 1) - F(2, t + 4) - F(1, t + 5) - F(1, t + 6)


def bbp_head(cut):
    return sum((16 ** (cut - k) * bbp_term(k) for k in range(cut + 1)), F(0))


def natural_enclosure(kind, cut):
    if kind == "log2":
        head = taylor_head(cut)
        return ((head + F(1, 2 * cut + 2)) / 4 ** cut,
                (head + F(1, 2 * cut + 1)) / 4 ** cut)
    head = bbp_head(cut)
    center = F(8 * cut) + F(128, 15)
    lower = sum((F(weight) / ((center + 1) * (center + offset))
                 for weight, offset in ((6, 4), (4, 5), (5, 6))), F(0))
    upper = F(1, (8 * cut + 9) * (8 * cut + 12))
    return ((head + lower / 15) / 16 ** cut, (head + upper) / 16 ** cut)


def alternative_enclosure(kind, terms):
    if kind == "log2":
        head = 2 * sum((F(1, (2 * k + 1) * 3 ** (2 * k + 1))
                        for k in range(terms)), F(0))
        return head, head + F(9, 4 * (2 * terms + 1) * 3 ** (2 * terms + 1))
    low5, high5 = atan_enclosure(5, terms)
    low239, high239 = atan_enclosure(239, terms)
    return 16 * low5 - 4 * high239, 16 * high5 - 4 * low239


def atan_enclosure(inverse, terms):
    head = sum((F((-1) ** k, (2 * k + 1) * inverse ** (2 * k + 1))
                for k in range(terms)), F(0))
    next_head = head + F((-1) ** terms, (2 * terms + 1) * inverse ** (2 * terms + 1))
    return min(head, next_head), max(head, next_head)


def phase_bounds(lower, upper):
    endpoints = [distance(lower, 0, 1), distance(upper, 0, 1)]
    low = F(0) if ceil(lower) <= upper else min(endpoints)
    high = F(1, 2) if ceil(lower - F(1, 2)) + F(1, 2) <= upper else max(endpoints)
    return low, high


def edge_from_bound(interval, coefficient, threshold):
    low, high = phase_bounds(coefficient * interval[0], coefficient * interval[1])
    require(high < threshold or low >= threshold, "unresolved finite edge")
    return low >= threshold


def primes_through(limit):
    prime = [True] * (limit + 1)
    prime[0] = prime[1] = False
    for p in range(2, limit + 1):
        if prime[p]:
            for composite in range(p * p, limit + 1, p):
                prime[composite] = False
    return [p for p in range(2, limit + 1) if prime[p]]


def v2_integer(value):
    require(value != 0, "valuation of zero")
    return (value & -value).bit_length() - 1


def valuation_checks(kind, base, heads, primes):
    pairs = survived = shared_cancelled = fresh = binary = 0
    for j in range(1, len(heads)):
        if kind == "log2":
            selected = [p for p in primes if p > 2 and j < p <= 2 * j]
            max_old = 2
        else:
            selected = [p for p in primes if 4 * j + 3 < p <= 8 * j + 5
                        and p % 8 in (1, 5)]
            max_old = 8
        for i in range(j):
            pairs += 1
            difference = heads[j] - heads[i]
            denominator = difference.denominator
            if kind == "pi" and v2_integer(j - i) < 4 * (i + 1):
                require(denominator % 2 == 1
                        and v2_integer(difference.numerator) == v2_integer(j - i),
                        (kind, i, j, "binary valuation"))
                binary += 1
            for p in selected:
                shared = p <= max_old * i + (5 if kind == "pi" else 0)
                divides = not shared or pow(base, j - i, p) != 1
                require((denominator % p == 0) == divides, (kind, i, j, p))
                require(denominator % (p * p) != 0, (kind, i, j, p, "square"))
                survived += divides
                shared_cancelled += not divides
                fresh += not shared
    require(shared_cancelled > 0 and fresh > 0 and survived > fresh, (kind, "coverage"))
    print(f"{kind} head_pairs={pairs} prime_survivals={survived}"
          f" shared_cancellations={shared_cancelled} fresh={fresh} binary={binary}")


def finite_matchings(kind, base, heads):
    count = len(heads)
    # Both enclosures individually certify the same decisions. Each uses one
    # rational interval for x, before multiplying by the difference of powers.
    natural = natural_enclosure(kind, count + 20)
    alternative = alternative_enclosure(kind, 2 * count)
    common = max(natural[0], alternative[0]), min(natural[1], alternative[1])
    require(common[0] < common[1], (kind, "disjoint anchors"))
    powers = [base ** i for i in range(count)]
    for i, head in enumerate(heads):
        one_cut = natural_enclosure(kind, i)
        require(one_cut[0] < common[0] < common[1] < one_cut[1],
                (kind, i, "one-cut tail"))
        if i:
            lower = powers[i - 1] * common[0] - heads[i - 1]
            upper = powers[i] * common[1] - head
            require(0 < upper < lower, (kind, i, "directed shared tail"))
    for threshold in (F(1, 8), F(1, 4), F(1, 3)):
        edges = set()
        forward = set()
        for j in range(1, count):
            for i in range(j):
                coefficient = powers[j] - powers[i]
                first = edge_from_bound(natural, coefficient, threshold)
                second = edge_from_bound(alternative, coefficient, threshold)
                require(first == second, (kind, i, j, threshold))
                if first:
                    edges.add((i, j))
                low = coefficient * common[0]
                high = coefficient * common[1]
                lift = floor(low)
                require(lift == floor(high), (kind, i, j, "directed wrap"))
                low, high = low - lift, high - lift
                require(high < threshold or low >= threshold,
                        (kind, i, j, "directed threshold"))
                require(high <= 1 - threshold or low > 1 - threshold,
                        (kind, i, j, "reverse threshold"))
                if high < threshold:
                    forward.add((i, j))
                if low > 1 - threshold:
                    forward.add((j, i))
        order = sorted(range(count), key=lambda i: powers[i] * common[0] % 1)
        optima = []
        exhibited = []
        for cut in (16, 32, 64, count):
            prefix = [i for i in order if i < cut]
            arc_count = max(1 + sum((i, j) in forward for j in prefix)
                            for i in prefix)
            optimal = min(cut // 2, cut - arc_count)
            optima.append(optimal)
            lower_bound = 0
            for start in range(cut):
                subset = (prefix + prefix)[start:start + 2 * optimal]
                pairs = [(min(i, j), max(i, j)) for i, j
                         in zip(subset[:optimal], subset[optimal:])]
                require(len(set(value for pair in pairs for value in pair)) == 2 * optimal,
                        (kind, cut, "duplicate endpoint"))
                lower_bound = max(lower_bound, sum(pair in edges for pair in pairs))
            exhibited.append(lower_bound)
            if threshold <= F(1, 4):
                require(lower_bound == optimal == cut // 2, (kind, threshold, cut))
        print(f"{kind} rho={threshold} certified_edges={len(edges)}"
              f" optima={optima} exhibited={exhibited}")


def main():
    check_geometry()
    count = 96
    primes = primes_through(8 * count + 5)
    for kind, base, head in (("log2", 4, taylor_head), ("pi", 16, bbp_head)):
        heads = tuple(head(cut) for cut in range(count))
        valuation_checks(kind, base, heads, primes)
        finite_matchings(kind, base, heads)
    print("all exact checks passed")


if __name__ == "__main__":
    main()
