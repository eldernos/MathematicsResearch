#!/usr/bin/env python3
"""Exact Euler and factorial checks for zero packets on the original schedule."""

from bisect import bisect_left
from fractions import Fraction
from math import ceil, floor

from phase31_classical_frontiers import e_prefix
from phase33_factorial import stages


def euler_path(limit):
    pairs = []
    p_previous, p_current = 0, 1
    q_previous, q_current = 1, 0
    for j in range(limit + 1):
        coefficient = 2 * ((j + 1) // 3) if j % 3 == 2 else 1
        if j == 0:
            coefficient = 2
        p_previous, p_current = p_current, coefficient * p_current + p_previous
        q_previous, q_current = q_current, coefficient * q_current + q_previous
        pairs.append((p_current, q_current))
    return pairs


def ordered_pair(path, j):
    return (path[j], path[j + 1]) if j % 2 == 0 else (path[j + 1], path[j])


def bracket(path, j):
    return tuple(Fraction(p, q) for p, q in ordered_pair(path, j))


def intersects(lower, upper, start, stop):
    return max(lower, start) < min(upper, stop)


def check_packet(rows, scales, path, products, m, n, verify_recurrences=False):
    u, f, _ = rows[m]
    scale = scales[m]
    anchor = scale * u // f + 1
    start = sum((Fraction(1, scales[i]) for i in range(m + 1, n + 2)),
                Fraction(anchor, scale))
    stop = start + Fraction(2, scales[n + 2])
    j = bisect_left(products, 4 * scales[n + 2])
    pair = ordered_pair(path, j)
    (p_low, q_low), (p_high, q_high) = pair
    lower, upper = bracket(path, j)
    theta = scale * start - anchor
    eta = scale * (stop - start)
    delta = Fraction(scale, q_low * q_high)
    windows = ((q_low * (theta - delta), q_low * (theta + eta)),
               (q_high * theta, q_high * (theta + eta + delta)))

    d_low, d_high = scale * p_low - q_low * anchor, scale * p_high - q_high * anchor
    assert q_low * d_high - q_high * d_low == scale
    assert d_low % q_low == (-scale * pow(q_high, -1, q_low)) % q_low
    hit = intersects(lower, upper, start, stop)
    assert hit == all(left < d < right for d, (left, right)
                      in zip((d_low, d_high), windows))

    u_n, f_n, _ = rows[n]
    from_factorial = start - Fraction(u_n, f_n)
    gap = upper - lower
    low_det, high_det = (f_n * p - u_n * q for p, q in pair)
    assert 0 < low_det < f_n and 0 < high_det < f_n
    assert low_det == (-u_n * q_low) % f_n
    assert high_det == (-u_n * q_high) % f_n
    assert hit == (q_low * f_n * (from_factorial - gap) < low_det
                   < q_low * f_n * (from_factorial + stop - start)
                   and q_high * f_n * from_factorial < high_det
                   < q_high * f_n * (from_factorial + stop - start + gap))

    if all(right - left < 1 for left, right in windows):
        candidates = [floor(left) + 1 for left, _ in windows]
        assert hit == (candidates == [d_low, d_high]
                       and all(d <= ceil(right) - 1
                               for d, (_, right) in zip(candidates, windows)))

    if verify_recurrences:
        d = (d_low, d_high)
        mixed = tuple(f * p - u * q for p, q in pair)
        prefix = anchor
        for i in range(m, n + 2):
            u_i, f_i, _ = rows[i]
            scale_i = scales[i]
            gap = f_i * prefix - scale_i * u_i
            assert mixed == tuple(f_i * p - u_i * q for p, q in pair)
            assert d == tuple(scale_i * p - prefix * q for p, q in pair)
            assert all(f_i * value == scale_i * det - q * gap
                       for value, det, (_, q) in zip(d, mixed, pair))
            assert q_low * mixed[1] - q_high * mixed[0] == f_i
            if i == n + 1:
                break
            enlargement = scales[i + 1] // scale_i
            prefix = enlargement * prefix + 1
            d = tuple(enlargement * value - q for value, (_, q) in zip(d, pair))
            mixed = tuple((i + 1) * det - q for det, (_, q) in zip(mixed, pair))

    return hit, (start, stop), tuple(right - left for left, right in windows)


def check_radix(base, path, products):
    rows = stages(base, 520)
    scales = [base**k if k >= 0 else None for _, _, k in rows]
    precision = rows[-1][2]
    truth = e_prefix(base, precision)
    prefixes = [None] * 64 + [truth // base**(precision - k) for _, _, k in rows[64:]]
    old_hits, same_precision_hits, guarded_hits, zero_pairs = [], [], [], []
    for m in range(64, 512):
        qscale = scales[m + 1]
        j = bisect_left(products, 4 * qscale)
        lower, upper = bracket(path, j)
        anchors = {Fraction(floor(scales[m] * value), scales[m]) for value in (lower, upper)}
        if any(lower < anchor + Fraction(2, qscale) and upper >= anchor + Fraction(1, qscale)
               for anchor in anchors):
            old_hits.append(m)

        hit, (start, stop), _ = check_packet(rows, scales, path, products, m, m)
        if intersects(lower, upper, start, stop):
            same_precision_hits.append(m)
        # Verify the true prefix against the open CF bracket without decimal arithmetic.
        floor_scale = scales[m + 2]
        tight_j = bisect_left(products, 4 * floor_scale)
        fine_lower, fine_upper = bracket(path, tight_j)
        assert floor(floor_scale * fine_lower) <= prefixes[m + 2] <= floor(floor_scale * fine_upper)
        if hit:
            guarded_hits.append(m)
        if all(scales[i] * rows[i][0] // rows[i][1] % (scales[i] // scales[i - 1]) == 0
               for i in (m + 1, m + 2)):
            zero_pairs.append(m)
            assert hit
            assert start * floor_scale <= prefixes[m + 2] < stop * floor_scale
    print("radix", base, "old survivors", old_hits, "guarded at old precision",
          same_precision_hits, "guarded at new precision", guarded_hits, "zero pairs", zero_pairs)


def main():
    path = euler_path(3 * 525)
    products = [left[1] * right[1] for left, right in zip(path, path[1:])]
    for base in (2, 3, 6, 10):
        check_radix(base, path, products)

    rows = stages(2, 520)
    scales = [None] * 64 + [2**k for _, _, k in rows[64:]]
    for m in (64, 96, 128, 192, 256):
        n = bisect_left(scales[64:], 1024 * scales[m] ** 2) + 64
        hit, _, widths = check_packet(rows, scales, path, products, m, n,
                                      verify_recurrences=True)
        assert all(width < 1 for width in widths)
        print("binary packet", m, n + 2, "open residue widths in thousandths",
              *(ceil(1000 * width) for width in widths), "survives", hit)


if __name__ == "__main__":
    main()
