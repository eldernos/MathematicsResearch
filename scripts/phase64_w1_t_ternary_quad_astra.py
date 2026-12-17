"""Phase 64 T. Integer-only finite checks, with no limiting inference."""

from math import isqrt


def check(test, tag):
    if not test:
        raise ArithmeticError(tag)


def floor_at(q, b, delta):
    return (isqrt(delta * q * q) - b * q) // 2


def label(p, q, b, c):
    return c * q * q - b * p * q - p * p


def branch(B, F):
    check(0 < F < B + 1, "bracket")
    check(9 * F not in (3 * B + 1, 6 * B + 4), "wall")
    return int(9 * F > 3 * B + 1) + int(9 * F > 6 * B + 4)


def common(counts, n):
    # sqrt(32n/25) + fourth_root(n)/600 dominates the claimed threshold.
    return 600 * min(counts[0], counts[2]) > (
        600 * (isqrt(32 * n // 25) + 1) + isqrt(isqrt(n)) + 1
    )


def actual(b, c, limit):
    delta = b * b + 4 * c
    p = q = 1
    counts = [0] * 3
    last_bad = 0
    for i in range(limit):
        B, F = 2 * p + b * q, label(p, q, b, c)
        check(B * B + 4 * F == delta * q * q, "square")
        new = floor_at(3 * q, b, delta)
        d = new - 3 * p
        check(branch(B, F) == d, "true trit")
        check(label(new, 3 * q, b, c) == 9 * F - 3 * B * d - d * d, "edge")
        counts[d] += 1
        if not common(counts, i + 1):
            last_bad = i + 1
        p, q = new, 3 * q
    check(last_bad < 128, "finite common cuts")
    return counts, last_bad


def trial(b, c, anchor, limit):
    delta = b * b + 4 * c
    q = 3**anchor
    p = floor_at(q, b, delta)
    check(p % 3 == 1, "anchor unit")
    low, high = (282, 284) if b == 0 else (223, 224)
    check(low * q < 100 * (2 * p + b * q), "lower cylinder")
    check(100 * (2 * p + b * q + 2) < high * q, "upper cylinder")
    previous = prediction = first = None
    counts = [0] * 3
    breaks = longest = run = 0
    for i in range(anchor, limit):
        B, true_label = 2 * p + b * q, label(p, q, b, c)
        r, g = true_label % q, (B + 1 - true_label) % q
        check(0 < r < q and 0 < g < q, "nonzero residues")
        options = {0: r, 2: B + 1 - g}
        allowed = [d for d, f in options.items() if branch(B, f) == d]
        check(allowed, "extension")
        if i == anchor:
            d, F = branch(B, true_label), true_label
            check(d in allowed, "initial outer edge")
        else:
            d = 2 - previous if 2 - previous in allowed else previous
            F = options[d]
            check((F - prediction) % q == 0, "edge residue")
            check(((F - prediction) % (3 * q) == 0) == (F == prediction), "edge lift")
            if F != prediction:
                check(abs(F - prediction) in (q, 2 * q), "lost lift")
                breaks += 1
            if d == previous:
                forced = r if d == 0 else g
                lo, hi = (82, 90) if b == 0 else (23, 50)
                check(lo * q < 100 * forced < hi * q, "forced band")
                if b == -1:
                    check(200 * forced < 99 * q, "phi band")
        check((B * B + 4 * F - delta * q * q) % (4 * q) == 0, "square residue")
        if F != true_label and first is None:
            first = i
            check((F - true_label) % (3 * q) != 0, "first lift")
        if first is not None and i > first:
            check(not 0 < true_label < B + 1, "formal exit")
        run = run + 1 if d == previous else 1
        longest = max(longest, run)
        check(run <= 6, "run")
        counts[d] += 1
        check(min(counts[0], counts[2]) >= (i + 1 - anchor) // 7, "blocks")
        if i + 1 >= 128:
            check(common(counts, i + 1), "trial common cuts")
        prediction = 9 * F - 3 * B * d - d * d
        previous, p, q = d, 3 * p + d, 3 * q
    check(first is not None and breaks > 0, "missing defect")
    return counts, longest, first, breaks


if __name__ == "__main__":
    # Rational slack for the localized Abel estimate and persistence.
    from fractions import Fraction as R

    cmax = R(8, 7)
    check(R(27, 16) * R(3, 2) * (2 * cmax / 590 + cmax**2 / 10**6)
          < R(1, 100), "excess budget")
    check(R(1, 590) - R(1, 600) > cmax / 200000, "persistence")
    for name, b, c, anchor in (("sqrt2", 0, 2, 9), ("phi", -1, 1, 8)):
        print(name, "actual 4096 counts,last_failed_bound", actual(b, c, 4096))
        print(name, "trial through 4096 counts,max_run,first_defect,broken_edges",
              trial(b, c, anchor, 4096))
