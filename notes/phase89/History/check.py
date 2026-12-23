from fractions import Fraction as Q
from itertools import combinations
from math import lcm


def require(condition, context):
    if not condition:
        raise ValueError(context)


def nearest(x):
    return (x + Q(1, 2)) // 1


def carry_controls():
    samples = ((-Q(1, 2), -1), (-Q(1, 4), 0), (Q(1, 4), 1))
    for error, carry in samples:
        require(nearest(2 * error) == carry, ("tie", error))
        require(-Q(1, 2) <= 2 * error - carry < Q(1, 2), "remainder")
    for x, expected in ((Q(1, 50), 0), (Q(1, 14), -1), (-Q(1, 14), 1)):
        p3, p4 = nearest(8 * x), nearest(16 * x)
        e3, e4 = 8 * x - p3, 16 * x - p4
        require(p4 - 2 * p3 == 2 * e3 - e4 == expected, "signed carry")
    # At an exact budget of one, opposite signs can realize a nonzero carry.
    require(nearest(2 * Q(3, 8)) == 1 and 2 * Q(3, 8) - 1 == -Q(1, 4),
            "equality must be allowed")
    print("carry: half-open ties, both signs, and equality failure")


def log_interval(q, cut):
    head = sum(Q(q - 1, i * q**i) for i in range(1, cut + 1, q - 1))
    next_term = Q(q - 1, (cut + q - 1) * q**(cut + q - 1))
    return head + next_term, head + next_term / (1 - Q(1, q**(q - 1)))


def angle_interval(q, terms):
    head = sum(Q((-1)**i, (2 * i + 1) * q**(2 * i + 1)) for i in range(terms))
    other = head + Q((-1)**terms, (2 * terms + 1) * q**(2 * terms + 1))
    return min(head, other), max(head, other)


def add_intervals(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale_interval(a, factor):
    products = a[0] * factor, a[1] * factor
    return min(products), max(products)


def initialized_controls():
    ln2 = log_interval(2, 320)
    ln2_odd = log_interval(3, 241)
    pi = scale_interval(add_intervals(angle_interval(2, 160), angle_interval(3, 160)), 4)
    pi_machin = scale_interval(add_intervals(scale_interval(angle_interval(5, 90), 4),
                                              scale_interval(angle_interval(239, 30), -1)), 4)
    kappa = sum(Q(1, 2**(2**j)) for j in range(8))
    cap = kappa + Q(1, 2**255)
    for primary, alternate in ((ln2, ln2_odd), (pi, pi_machin)):
        lo, hi = primary
        require(max(lo, alternate[0]) < min(hi, alternate[1]), "independent enclosures")
        cut = 2**192
        shift_index = (cut * (kappa - hi)) // 1
        require(shift_index == (cut * (cap - lo)) // 1 != 0, "unique displacement")
        shift = Q(shift_index, cut)
        require(abs(shift) < 4, "displacement range")
        previous = None
        for v in (8, 16, 32, 64):
            require(nearest(2**v * lo) == nearest(2**v * hi), "literal numerator")
            true_p = nearest(2**v * lo)
            require(nearest(2**v * alternate[0]) == nearest(2**v * alternate[1]) == true_p,
                    "independent numerator")
            sparse_p = (2**v * kappa) // 1
            require(nearest(2**v * (lo + shift)) == nearest(2**v * (hi + shift)) == sparse_p,
                    "shifted nearest numerator")
            err_lo, err_hi = 2**v * (lo + shift) - sparse_p, 2**v * (hi + shift) - sparse_p
            require(0 < err_lo <= err_hi < Q(1, 2), "shifted sign")
            require(0 <= 2**v * cap - sparse_p - err_lo < Q(1, 2**(192 - v)),
                    "shift error budget")
            if previous is not None:
                prev_v, prev_p = previous
                require(sparse_p - 2**(v - prev_v) * prev_p == 1, "one new sparse bit")
            previous = v, sparse_p

    for v in (8, 16, 32, 64):
        dyadic, odd = log_interval(2, 32), log_interval(3, 21)
        # Compare finite heads by subtracting their signed errors.
        h2 = dyadic[0] - Q(1, 33 * 2**33)
        h3 = odd[0] - Q(2, 23 * 3**23)
        p = nearest(2**v * ln2[0])
        for displacement in (0, Q(7, 16)):
            a = 2**v * (h2 + displacement) - p
            b = 2**v * (h3 + displacement) - p
            require(a - b == 2**v * (h2 - h3), "Taylor subtraction")
    print("initialization: ln 2 and pi, two enclosures each, four signed shifted starts")


def rank_two(vectors):
    if any(x1 * y2 != x2 * y1 for (x1, y1), (x2, y2) in combinations(vectors, 2)):
        return 2
    return int(any(x or y for x, y in vectors))


def greedy(vectors, indices):
    basis = []
    for i in indices:
        if rank_two([vectors[j] for j in basis + [i]]) > len(basis):
            basis.append(i)
    return basis


def jet_and_denominator_controls():
    vectors = [(0, 0), (1, 0), (1, 0), (0, 1), (0, 1)]
    ascending = greedy(vectors, range(len(vectors)))
    descending = greedy(vectors, reversed(range(len(vectors))))
    require(sum(descending) - sum(ascending) == 2, "spread equality")
    require(all(rank_two(vectors[:i] + vectors[i + 1:]) == 2
                for i in range(len(vectors))), "no coloop")
    control = [(0, 0), (1, 0), (0, 1)]
    require(set(greedy(control, range(3))) == set(greedy(control, reversed(range(3)))),
            "coloop counterexample")

    # X and X squared at c=2/3, truncated log G=t-t^2/2.
    c = Q(2, 3)
    first = (-Q(1, 2), 1 - c)
    second = (0, -1)
    g = (c, Q(1), -Q(1, 2))
    square = [sum(g[i] * g[j] for i in range(3) for j in range(3) if i + j == k)
              for k in range(5)]
    require((square[2], square[3]) == (first[1], second[1]), "convolution")
    det = first[0] * second[1] - first[1] * second[0]
    require(det == Q(1, 2) and (27 * det).denominator == 2, "genuine denominator")
    require((2 * 27 * det).denominator == 1 and 2**(5 // 2) < lcm(1, 2)**3,
            "row cost improves column cost")
    # Y alone cannot see two points on the unit fibre, but X can.
    require(1 * (2 * c) - 1 * c == c != 0, "common fibre separation")

    d = 399
    t = Q(1, 100 * d)
    a = 1 - t
    theta = (a + 2 * t**2)**2 + t**2
    baseline = 1 + Q(1, d)
    slow, fast = 1 + Q(19, 20 * d), 1 + Q(21, 20 * d)
    require(slow * fast > (baseline - 25 * t**2)**2, "geometric mean bound")
    xmin = a * (1 - t**2)
    margin = (1 + baseline - 25 * t**2) * xmin - 1 - theta * baseline
    require(margin > 60 * t**2 and (slow + fast) / 2 == baseline, "mixed margin")
    print("jets: spread and coloop controls, repeated fibre, exact 1/2 denominator, mixed margin")


def shell_controls():
    v, d, lattice, length, multiplier = 65536, 2, 16, 16384, 5
    cap = length // (8 * lattice)
    size = 1 << (cap.bit_length() - 1)
    width = size * lattice
    j = size
    while j * lattice <= width:
        j += 4 * size
    first, second = v + j * lattice, v + (j + size) * lattice
    ell = (multiplier - 1).bit_length() + 2
    require(v < first - ell < second - ell < v + length and second + width < v + length,
            "propagation and clipping")

    def digit(position, parity):
        index, remainder = divmod(position - v, lattice)
        if remainder or index < 1:
            return 0
        valuation = (index & -index).bit_length() - 1
        return int(not parity or valuation % 2 == 0)

    differing = [offset for offset in range(1 - ell, width)
                 if digit(first + offset, True) != digit(second + offset, True)]
    require(differing == [0], "one-bit defect")
    require(all(digit(first + offset, False) == digit(second + offset, False)
                for offset in range(1 - ell, width)), "parity-free control")
    require(multiplier * (Q(1, 2**ell) - Q(1, 2**(ell + width - 1))) > Q(1, 16),
            "distance lower bound")
    require(2 * Q(1, 2**(v // (2 * d))) < Q(1, 16), "propagated upper bound")

    for start, stop, limit, witness in ((10, 19, 16, 10), (10, 18, 16, 9)):
        h = Q(stop - 2, 1 + Q(1, 2)) // 1
        require(h == witness + 1 and (start <= h), "witness floor")
        require(Q(stop - 2, 1 + Q(1, 2)) < h + 1 < limit, "first excluded index")
    print("shell: one-bit defect versus parity-free control, propagation and endpoint floors")


if __name__ == "__main__":
    carry_controls()
    initialized_controls()
    jet_and_denominator_controls()
    shell_controls()
