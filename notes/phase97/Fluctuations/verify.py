"""Finite controls for Phase 97 E. All inputs and comparisons are exact."""

from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
from sys import stdout


def require(condition, label):
    if not condition:
        raise ValueError(label)


def ceiling(x):
    return -divmod(-x.numerator, x.denominator)[0]


def frequency(b, step, coeff, start):
    total = sum(h * b ** (start + step * j) for j, h in enumerate(coeff))
    for j, h in enumerate(coeff):
        if h:
            unit = b ** (start + step * j)
            t, rem = divmod(total, unit)
            require(rem == 0 and (t - h) % (b ** step) == 0, "residue")
            require(abs(total) >= unit >= b ** start, "zero collision")
            return
    require(total == 0, "constant row")


def split(row, size):
    count = max(1, divmod(len(row), size)[0])
    return [row[j * size:(j + 1) * size] for j in range(count - 1)] + [
        row[(count - 1) * size:]
    ]


def partition(n, s, step, size, blocks):
    flat = [i for block in blocks for i in block]
    require(sorted(flat) == list(range(s, n)), "partition")
    for block in blocks:
        require(0 < len(block) < 2 * size, "length")
        require(block == list(range(block[0], block[-1] + 1, step)), "stride")
        require(len(block) >= size or (step == 1 and len(blocks) == 1),
                "short remainder")


def progression_controls():
    degree = 3
    rows = cuts = 0
    for b in range(2, 6):
        step = 1 if b > degree else degree.bit_length()
        require(b ** step > degree, "degree")
        for coeff in product(range(-degree, degree + 1), repeat=4):
            frequency(b, step, coeff, 3)
            rows += 1
        for n in range(8, 65):
            s = divmod(n, 4)[0]
            for size in range(1, n + 2):
                if step > 1 and step * (size + 1) > n - s:
                    continue
                parts = [block for r in range(step)
                         for block in split(list(range(s + r, n, step)), size)]
                partition(n, s, step, size, parts)
                cuts += 1
    return rows, cuts


def budget(length, log_tail, target):
    require(log_tail >= length + target, "coefficient budget")


def endpoint(n, u, gain):
    # (n u) raised to three fifths, minus twice u.
    require((n * u) ** 3 >= (2 * u + gain) ** 5, "concave endpoint")


def block_controls():
    # Binary units, rho = 1, C = 2, delta = one quarter, P = 5.
    cases = 0
    for power in (10, 15, 20):
        n = 2 ** power
        s = divmod(n, 4)[0]
        for u in (1, 2, 3, 7, 19, divmod(n, 8)[0], s):
            size = 5 * (u + power)
            target = 5 * (u + power)
            require((2 * size + target) ** 2 <= 32 ** 2 * s * u, "cone")
            budget(min(n - s, 2 * size), isqrt(32 ** 2 * s * u), target)
            if u == 1:
                require(divmod(n - s, 2)[0] > size, "shortest progression")
            if size >= n - s:
                require(n - s - s >= divmod(n, 2)[0], "intact charge")
            cases += 1
        for power_n in (power + 2, power + 5, 100, 500):
            late = 2 ** power_n
            size = 2 * n + 5 * power_n
            budget(2 * size, isqrt(32 ** 2 * divmod(late, 4)[0] * s), size)
            # The intact constant term has exponent three quarters of late.
            require(late > 3 * n and 3 * divmod(late, 4)[0] > F(3, 2) * n,
                    "late rate")
            cases += 1
    n = 2 ** 30
    gain = 2 ** 17
    for u in (1, 2, 32, 2 ** 10, 2 ** 20, 2 ** 28):
        endpoint(n, u, gain)
        cases += 1
    for u, v in ((1, 2), (11, 12), (1023, 1024)):
        # Midpoint concavity on fifth powers.
        require(4 * (u ** 5 + v ** 5) ** 3 >= (u ** 3 + v ** 3) ** 5,
                "concavity")
    for p in range(3, 9):
        for n in range(2, 65):
            require(F(1, n ** (p - 1)) <= F(1, (n - 1) ** (p - 2))
                    - F(1, n ** (p - 2)), "tail telescoping")
        require(sum(F(1, b ** p) for b in range(2, 80)) <= 1, "base sum")
    return cases


def intensity(theta):
    return 3 * theta + F(1, 3) * (1 - theta)


def mass_test(theta, target):
    require(intensity(theta) == target, "mixture law")


def singular(split_index):
    # c0 = log 2, j and k chosen as fifth powers.
    j = 2 ** 40
    require(0 < split_index < j and j - split_index >= 36 * 2 ** 24,
            "singular Fourier split")
    require(2 * split_index >= j, "singular tail")
    k = 2 ** 101
    slope = F(3, 5 * 2 ** 40)
    require((divmod(k, 2)[0]) ** 2 == (2 ** 40) ** 5, "slope exponent")
    require(72 * slope <= 1, "geometric ratio")
    # With r >= -1 the geometric sum costs less than 4 times 144.
    require(F(143, 144) ** 72 >= F(1, 2), "ratio enclosure")
    require(32814 * 4 * 144 * slope < F(1, 12), "middle error")
    require((k + 1) ** 3 < (2 ** 61) ** 5 and
            divmod(k, 2)[0] > 36 * (2 ** 61 + 20) and
            F(32814, 2 ** 20) < F(1, 12), "early error")
    require(F(1, 4) * F(1, 2) <= F(1, 8) and F(1, 2) ** 2 < F(1, 2),
            "late cosine")
    require(F(1, 2) - 2 * F(1, 12) >= F(1, 3), "Fourier lower bound")


def measure_controls():
    x = F(1, 4)
    theta = F(1, 2) * x + 5 * x ** 3 - F(15, 2) * x ** 4 + 3 * x ** 5
    require(theta == F(181, 1024), "spline integral")
    mass_test(theta, F(103, 128))
    require(F(1, 3) < (1 + x) ** 2 - 1 < F(2, 3), "Cantor gap")
    require(2 < F(3, 2) ** 2 and F(1, 2) > x, "support")
    mass_test(F(1, 2), F(5, 3))
    mass_test(0, F(1, 3))
    mass_test(1, 3)
    # S1 = one half, first component has half its mass below one eighth.
    require(F(1, 2) ** 2 + F(1, 2) == F(3, 4), "eighth mass")
    singular(2 ** 40 - 36 * 2 ** 24)
    for n in range(2, 51):
        k0 = 3
        m = n - 2 + k0
        require(2 ** (n - 1) * F(1, 2 ** (m + 1)) <= F(1, 8) < x,
                "dyadic winner")
        require(m - 1 == n - 3 + k0 and 2 % 4 == 2, "floor index")


def ranks(z, free, moves, dz):
    # Units of one hundredth. Doubled zero radius two, free radius four.
    require(min(z, 100 - z) > 2 and all(min(v, 100 - v) > 4 for v in free),
            "wrap")
    require(all(abs(v - z) > 6 for v in free), "zero crossing")
    before = sorted([z, *free])
    after = sorted([z + dz, *(v + dv for v, dv in zip(free, moves))])
    r = before.index(z)
    require(after.index(z + dz) == r, "zero rank")
    for i, (a, b) in enumerate(zip(before, after)):
        require(abs(a - b) <= (2 if i == r else 4), "sorted band")


def rank_controls():
    count = 0
    for free in ((12, 15, 72), (30, 69, 70), (9, 11, 13), (81, 85, 95)):
        for shifts in product((-4, 0, 4), repeat=3):
            for dz in (-2, 0, 2):
                ranks(50, free, shifts, dz)
                count += 1
    return count


def cutoff(n, s):
    require((n * s) ** 3 > n ** 5, "three fifths cutoff")


def bandwidth(entropy, decay):
    require(entropy < decay, "bandwidth")


def scales():
    # log 2 = twice the odd series for atanh of one third.
    low = sum(F(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(96))
    high = low + F(9, 4 * 3 ** 193)
    q = 256
    n = 2 ** q
    lo, hi = q * low, q * high
    s = ceiling(F(n) * hi ** -1)
    require(s - 1 < F(n) * hi ** -1 <= F(n) * lo ** -1 <= s, "cut ceiling")
    cutoff(n, s)
    root = isqrt(n)
    require(root ** 2 == n and (n * root) ** 3 < n ** 5, "old cutoff")
    # k = 2, B = 6, xi = one quarter, log log N exceeds 7 log 2.
    require(2 ** 7 < lo < hi < 2 ** 8, "log log enclosure")
    iso = hi ** 2 * F(1, 7) * low ** -1 + 3 * hi + 2
    zero = hi ** 2 + 3 * hi + 2
    post = 13 * hi + 2
    require(post < iso < zero, "two scales")
    for d in (1, 2, root, s, n, 2 * n):
        radius = isqrt(divmod(n * d, 4)[0])
        bandwidth((2 * d + 1) * iso, 8 * radius * (lo - 2) ** 2)
        bandwidth(zero + 2 * d * post, 128 * radius * (lo - 2))
    require(2 * n * post > n * hi, "fixed coefficient obstruction")
    # Block cofactors for k = 3 and A = 2, log H = N.
    require(12 * root * hi + 6 * hi < n < 12 * s * lo, "block separation")
    require(11 - comb(3, 2) == 8 and n * s > 22 * n, "leader gap")
    return s


def hat(x):
    return max(0, 1 - abs(x))


def box_controls(allow_zero=True):
    # Eight-point circle, horizons three and four, excess strictly above one half.
    points = range(8)
    arcs = [frozenset((a + t) % 8 for t in range(width))
            for width in range(1, 4) for a in points]
    star = [a for a in arcs if (0 in a) != (7 in a)]
    cells = [frozenset((c + t) % 8 for t in (-1, 0, 1)) for c in points]
    checked = 0
    for family in ([arcs[8]], star, arcs):
        for box in product(cells, repeat=3):
            active = set()
            witnesses = []
            for n, arc in product((3, 4), family):
                used = box[:n - 1]
                hits = sum(bool(cell & arc) for cell in used)
                threshold = n * (len(arc) + 4)
                if 8 * (hits + int(allow_zero)) > threshold:
                    for i, cell in enumerate(used):
                        if cell & arc and cell - arc:
                            active.add(i)
                # Enumerate positive samples, placing point zero inside the arc.
                if any(8 * (1 + sum(v in arc for v in row)) > threshold
                       for row in product(*used)):
                    witnesses.append((n, arc))
            for n, arc in witnesses:
                for i in range(n - 1):
                    if i not in active:
                        require(len({v in arc for v in box[i]}) == 1, "unsafe reset")
            checked += 1
    return checked


def refinement(weight):
    for i in range(-24, 25):
        x = F(i, 16)
        require(hat(x) == hat(2 * x) + weight * (hat(2 * x - 1)
                + hat(2 * x + 1)), "hat refinement")
    n = 4096
    for d in range(1, 2 * n + 1):
        # D0 prime = 8, 20 stages, log N < 9.
        load = 2 * d + sum(min(d, 8 * (F(n, 2 ** l) + 9)) for l in range(2, 22))
        require(load ** 2 <= 32 ** 2 * n * d, "prefix cost")


def fourth(multiplier):
    trials = 0
    for m, r in product(range(1, 10), (F(1, 5), F(1, 2), F(3, 4))):
        u = m * r
        moment = sum(comb(m, x) * r ** x * (1 - r) ** (m - x) * (x - u) ** 4
                     for x in range(m + 1))
        var = r * (1 - r)
        exact = m * var * (1 - 3 * var) + multiplier * m * (m - 1) * var ** 2
        require(r * moment == r * exact <= r * (u + 3 * u ** 2), "marked fourth")
        trials += 1
    return trials


def negative_controls():
    cases = [
        ("zero collision", frequency, (2, 1, (2, -1), 1)),
        ("short remainder", partition, (7, 0, 1, 3, [[0, 1, 2], [3, 4, 5], [6]])),
        ("coefficient budget", budget, (1000, 600, 5)),
        ("concave endpoint", endpoint, (32, 32, 1)),
        ("singular Fourier split", singular, (2 ** 40 - 1,)),
        ("mixture law", mass_test, (F(1, 2), 1)),
        ("zero crossing", ranks, (50, (56,), (-4,), 2)),
        ("wrap", ranks, (1, (70,), (0,), -2)),
        ("bandwidth", bandwidth, (257, 256)),
        ("three fifths cutoff", cutoff, (2 ** 256, 2 ** 128)),
        ("hat refinement", refinement, (F(1, 3),)),
        ("unsafe reset", box_controls, (False,)),
        ("marked fourth", fourth, (2,)),
    ]
    for reason, test, args in cases:
        try:
            test(*args)
        except ValueError as exc:
            require(str(exc) == reason, "unexpected rejection")
        else:
            raise ValueError("accepted corruption " + reason)
    return len(cases)


def main():
    rows, cuts = progression_controls()
    measure_controls()
    refinement(F(1, 2))
    lines = [
        f"signed rows {rows}, progression partitions {cuts}",
        f"cone, very late and endpoint cases {block_controls()}",
        "Cantor, density, dyadic and singular bounds passed",
        f"star rank perturbations {rank_controls()}",
        f"bandwidth and deletion passed, time cut {scales()}",
        "hat identity and 8192 prefix budgets passed",
        f"finite scan and fixed boxes {box_controls()}",
        f"marked fourth moments {fourth(3)}",
        f"ValueError controls {negative_controls()}",
    ]
    stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
