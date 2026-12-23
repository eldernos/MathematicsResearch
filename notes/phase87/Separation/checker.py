"""Exact finite controls for Dominance.md."""

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, lcm


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def floor(x):
    return x.numerator // x.denominator


def weight(m):
    return F(2, m * 3**m)


def tail(m):
    """Strict upper bound after odd slot m."""
    return 9 * weight(m + 2) / 8


def beta(gap):
    n = max(0, gap.denominator.bit_length() - gap.numerator.bit_length())
    return n + int(F(1, 2**n) > gap)


def common_floor(lo, hi, scale):
    lo, hi = scale * lo, scale * hi
    require(floor(lo) == floor(hi), "the enclosure crosses a radix boundary")
    return floor(lo)


def reciprocal_floor(lo, hi, scale):
    require(lo <= hi and lo * hi > 0, "reciprocal interval crosses zero")
    return common_floor(1 / hi, 1 / lo, scale)


def phase86_scale():
    # Derive the syntax sizes separately from the published loose budget.
    def signed(c):
        return 2 * c if c >= 0 else -2 * c - 1

    def polynomial(terms):
        return "1" * len(terms) + "0" + "".join(
            "1" * field + "0"
            for c, *exponents in terms
            for field in (signed(c), *exponents)
        )

    longest = polynomial([(1, 0, 0), (1, 1, 0), (1, 0, 1)])
    form = polynomial([(-1, 0, 0), (1, 0, 1)])
    denominator = polynomial([(1, 0, 0)])
    actual = form + denominator + "0"
    require((len(longest), len(actual)) == (21, 21), "unary lengths")
    require(int("1" + actual, 2) + 1 == 3_814_065, "template index")

    d = degree = height = index = 1
    m = (degree + 1) ** (d + 1)
    gradient = hessian = m * height
    c = 1 + m * (2 * height + degree + d + 3)
    ell = 2 * c + 1
    gap_inverse = 1
    radix, target = 2, 4
    slope = max(1, 2 * d * gradient)
    mesh = 2 * (18 + 36 * (9 + 8 * gap_inverse)
                + (radix + 4) * (3000 * slope + 10))
    z = (12 + 1080 * slope + 100 + 75 * mesh
         + 25 * 3**d + 40 * (1 + 9 * gradient * d + 27 * hessian * d**2))
    scale = (4 * radix * target * z) ** 8
    require(scale > max(6, d, 3 * (index + 2), 12 * hessian), "shell maximum")
    require(scale**3 > 2**(ell + 1), "template maximum")
    require((c, ell, slope, mesh, z) == (29, 59, 8, 289380, 21718127),
            "Phase 86 section 5 constants")
    for height in (1, 8, 9, 11 * 3**11):
        slope_scalar = 2 * height
        mesh_scalar = 2 * (18 + 36 * 17 + 6 * (3000 * slope_scalar + 10))
        z_scalar = (12 + 1080 * slope_scalar + 100 + 75 * mesh_scalar
                    + 25 * (2 * height + 1) + 40 * (1 + 9 * height))
        require(z_scalar == 103677 + 5402570 * height < 6000000 * height,
                "scalar specialization")
    print(f"phase86 c={c} ell={ell} D*={slope} U={mesh} Z={z}")
    print(f"phase86 B=16*3^({4 * radix * target * z}^24)+2")
    print(f"unary affine example bits={len(actual)} index={int('1' + actual, 2) + 1}")


def early_blocks():
    grid = 8192
    choices = tuple(permutations(range(3)))
    pi = sum(
        F(scale * (-1)**j, (2 * j + 1) * base**(2 * j + 1))
        for scale, base in ((16, 5), (-4, 239))
        for j in range(3)
    )
    require(F(16, 7 * 5**7) + F(4, 7 * 239**7) <= F(1, 2 * grid)
            < F(16, 5 * 5**5) + F(4, 5 * 239**5), "Machin length")
    require(F(7**25, factorial(25)) <= F(1, grid)
            < F(7**24, factorial(24)), "Taylor degree")
    rows = {}
    for blocks in product(choices, repeat=3):
        labels = tuple(label for block in blocks for label in block)
        phases = []
        for n in range(18, 26):
            upper = 2 * (n // 2) + 1
            turn = sum(
                (3**n * weight(m) * label
                 for m, label in zip(range(9, upper + 1, 2), labels)),
                F(0),
            )
            angle = F(floor(2 * pi * (turn % 1) * grid), grid)
            parts = tuple(sum(
                ((-1)**(k // 2) * angle**k / factorial(k))
                for k in range(part, 25, 2)
            ) for part in range(2))
            phases.append(tuple(floor(grid * part) for part in parts))
        rows[blocks] = phases

    lower_sums = {}
    for leaf, phases in rows.items():
        for n, phase in enumerate(phases):
            key = (n, leaf[:1 if n < 6 else 2])
            real, imag = lower_sums.get(key, (0, 0))
            lower_sums[key] = (real + phase[0], imag + phase[1])
    forecasts = {}
    for leaf, phases in rows.items():
        real = imag = 0
        vectors = []
        for n, (x, y) in enumerate(phases):
            depth = 1 if n < 6 else 2
            a, b = lower_sums[n, leaf[:depth]]
            real += 36 * x - 6**(depth - 1) * a
            imag += 36 * y - 6**(depth - 1) * b
            vectors.extend((real, imag))
        forecasts[leaf] = vectors

    node = ()
    minima = []
    for count in (36, 6, 1):
        scores = []
        for child in choices:
            descendants = [v for leaf, v in forecasts.items()
                           if leaf[:len(node) + 1] == (*node, child)]
            require(len(descendants) == count, "descendant count")
            sums = [sum(column) for column in zip(*descendants)]
            scores.append((F(sum(x*x for x in sums), count**2), child))
        score, child = min(scores)
        if not node:
            require(all(value == 0 for value, _ in scores), "first-block tie")
        else:
            require(sum(value == score for value, _ in scores) == 1, "strict choice")
        node += (child,)
        minima.append(int(score))
    require(node == ((0, 1, 2), (1, 2, 0), (1, 0, 2)), "Early winners")
    print("Early blocks=012 120 102 scaled scores=" + ",".join(map(str, minima)))
    return dict(zip(range(9, 26, 2), (label for block in node for label in block)))


def dominance_controls():
    # The open geometric envelope shrinks at either finite cut.
    for m in (1, 3, 9, 19, 21, 101):
        partial = sum(weight(j) for j in range(m + 2, m + 44, 2))
        lo, hi = partial / weight(m), (partial + tail(m + 42)) / weight(m)
        require(F(9, 4*m + 10) < 1 - 8*hi < 1 - 8*lo < F(9, 4*m),
                "height-eight boundary")
    require(weight(21) < 9 * sum(weight(j) for j in range(23, 30, 2)),
            "finite height-nine sign reversal")
    require(weight(9) == 11 * weight(11), "exact two-slot cancellation")
    # A positive two-slot difference much smaller than its first term.
    m = 101
    require(weight(m) - 9 * weight(m + 2) == F(2, m + 2) * weight(m),
            "exact near-cancellation")
    require(tail(21) < weight(21) / 8, "strict geometric tail")
    print("dominance H=8 boundary; H=9 reversal at 21; a_9=11*a_11; two-slot ratio=2/103")


def selector_examples(labels):
    n = 3**216
    m = n + 2
    require((n.bit_length(), m % 2) == (343, 1), "symbolic birth scale")
    # First two blocks 01,01. Use normalized ratios; no 3**m is built.
    second = F(m, 81 * (m + 4))
    remaining = F(9*m, 8 * 729 * (m + 6))
    ls_prefix = reciprocal_floor(1 + second, 1 + second + remaining, 100)
    require(ls_prefix == 98, "LS-44 normalized reciprocal")

    early_slots = tuple(s for s, label in labels.items() if label == 1)
    require(early_slots == (11, 15, 21), "early occupied slots")
    early = sum(weight(s) for s in early_slots)
    numerator, denominator = early.as_integer_ratio()
    require(lcm(*(s * 3**s for s in early_slots)) == denominator, "reduced Early denominator")
    require(numerator == sum(2 * (denominator // (s * 3**s)) for s in early_slots),
            "integer prefix")
    early_hi = early + tail(101)
    early_prefix = reciprocal_floor(early, early_hi, 10**6)
    reduced = denominator * early - numerator
    require(reduced == 0, "exact cancellation of the Early prefix")
    q = 11 * 3**11
    gap = q * early - 2
    require(gap == q * (weight(15) + weight(21)) > 0, "first-slot cancellation")
    quotient = reciprocal_floor(gap, gap + q * tail(101), 10**6)
    negative = reciprocal_floor(-early_hi, -early, 10**6)
    require(negative == -early_prefix - 1, "negative denominator floor")
    # Independently obtain the earlier reciprocal example at two cuts.
    original = []
    for cutoff in (49, 99):
        partial = sum(weight(j) for j in range(1, cutoff + 1, 2))
        original.append(reciprocal_floor(partial, partial + tail(cutoff), 10**10))
    require(original == [14426950408] * 2, "Phase 86 reciprocal")
    s = sum(weight(j) for j in range(1, 50, 2))
    p = 40 + 2 + (2 * 4 * (1 + 4)).bit_length()
    rounded = F(floor(s * 2**(p + 1)), 2**(p + 1))
    center = 1 / rounded
    require(p == 48 and common_floor(center - F(1, 2**40),
                                     center + F(1, 2**40), 10**10) == original[0],
            "Phase 86 dyadic guard")
    early_zero = sum(weight(j) for j in range(1, 102, 2) if labels.get(j, 0) == 0)
    early_zero_floor = reciprocal_floor(early_zero, early_zero + tail(101), 10**10)
    require(early_zero_floor != original[0], "distinct selectors")

    for value in (early, gap):
        b = beta(value)
        require(F(1, 2**b) <= value < F(1, 2**(b - 1)), "least sufficient beta")
    print(f"LS-44 birth m=3^216+2, bits={m.bit_length()}, floor(100*a_m/W1)={ls_prefix}")
    print(f"Early W1 prefix={numerator}/{denominator}, denominator bits={denominator.bit_length()}")
    print(f"Early beta(W1)={beta(early)}, floor(10^6/W1)={early_prefix}")
    print(f"Early beta({q}*W1-2)={beta(gap)}, floor(10^6/({q}*W1-2))={quotient}")
    print(f"Early floor(-10^6/W1)={negative}")
    print(f"floor(10^10/W0): LS-44={original[0]} with p={p}, Early={early_zero_floor}")


if __name__ == "__main__":
    phase86_scale()
    dominance_controls()
    selector_examples(early_blocks())
