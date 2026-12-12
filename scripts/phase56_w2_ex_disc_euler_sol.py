#!/usr/bin/env python3
"""Exact finite checks for the Phase 56 discrepancy and Euler exchange."""

import ast
from fractions import Fraction
from pathlib import Path


CUTOFFS = (32, 64, 128, 256, 512, 1024, 2048, 4096)
MAX_SCALE = 24
LAGS = (1, 2, 3)
DISTANCE_GRID = 64


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit_tree(source):
    forbidden_names = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError(f"forbidden syntax: {type(node).__name__}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden_names:
            raise ValueError("inexact numeric literal")
        if isinstance(node, (ast.Name, ast.Attribute, ast.alias)):
            name = getattr(node, "id", getattr(node, "attr", getattr(node, "name", "")))
            if name in forbidden_names or getattr(node, "asname", None) in forbidden_names:
                raise ValueError("inexact numeric name")


def factorial_bracket(target):
    numerator, denominator, index = 1, 1, 0
    while denominator <= target:
        index += 1
        numerator = index * numerator + 1
        denominator *= index
    # The positive omitted tail is below 2/(index+1)!.
    return (Fraction(numerator, denominator),
            Fraction(numerator * (index + 1) + 2, denominator * (index + 1)))


def continued_fraction_bracket(target):
    old_num, num = 1, 2
    old_den, den = 0, 1
    index = 0
    while old_den * den <= target:
        index += 1
        quotient = 2 * ((index + 1) // 3) if index % 3 == 2 else 1
        old_num, num = num, quotient * num + old_num
        old_den, den = den, quotient * den + old_den
    return tuple(sorted((Fraction(old_num, old_den), Fraction(num, den))))


def hit_masks(base, bracket, cutoff):
    low, high = bracket
    masks = {}
    distance_buckets = {}
    for lag in LAGS:
        multiplier = base**lag - 1
        low_residue = (multiplier * low.numerator) % low.denominator
        high_residue = (multiplier * high.numerator) % high.denominator
        low_den, high_den = low.denominator, high.denominator
        low_total = multiplier * low.numerator
        high_total = multiplier * high.numerator
        hits = []
        buckets = []
        for index in range(cutoff):
            require(low_total // low_den == high_total // high_den,
                    f"undecided wrap at {base}, {lag}, {index}")
            lo, hi = (base + 1) * low_residue, (base + 1) * high_residue
            if lo >= low_den and hi <= base * high_den:
                hits.append(index)
            else:
                require(hi < high_den or lo > base * low_den,
                        f"undecided hit at {base}, {lag}, {index}")
            lo_dist = min(low_residue, low_den - low_residue)
            hi_dist = min(high_residue, high_den - high_residue)
            buckets.append(min(DISTANCE_GRID * lo_dist // low_den,
                               DISTANCE_GRID * hi_dist // high_den))
            low_residue = base * low_residue % low_den
            high_residue = base * high_residue % high_den
            low_total *= base
            high_total *= base
        masks[lag] = tuple(hits)
        distance_buckets[lag] = tuple(buckets)
    return masks, distance_buckets


def check_lag_overlap(masks, cutoff):
    first_lag = set(masks[1])
    checked = 0
    for lag in (2, 3):
        for hit in masks[lag]:
            if hit + lag < cutoff:
                require(any(index in first_lag for index in range(hit, hit + lag + 1)),
                        "multi-lag hit without a nearby lag-one hit")
                checked += 1
    return checked


def coverage(masks, cutoff, lags, scale):
    intervals = []
    marks = [0] * (cutoff + 1)
    for lag in lags:
        for hit in masks[lag]:
            if hit + lag >= cutoff:
                break
            left = max(0, hit - scale + lag)
            intervals.append((left, hit + 1))
            marks[left] += 1
            marks[hit + 1] -= 1
    rightmost, covered = 0, 0
    for left, right in sorted(intervals):
        covered += max(0, right - max(left, rightmost))
        rightmost = max(right, rightmost)
    active, marked = 0, 0
    for mark in marks:
        active += mark
        marked += int(active > 0)
    require(covered == marked and active == 0, "coverage cross-check failed")
    return covered


def packing_bound(base, masks, cutoff, lags):
    # Both menus use the same arc-length bands, including the top band.
    best = Fraction(cutoff, (base + 1) * base**max(LAGS))
    for scale in range(max(LAGS), MAX_SCALE + 1):
        covered = coverage(masks, cutoff, lags, scale)
        misses = min(covered, (cutoff - max(LAGS) + 1) // 2)
        arc_cost = Fraction(0) if scale == MAX_SCALE else Fraction(
            cutoff, (base + 1) * base**(scale + 1))
        best = min(best, misses + arc_cost)
    return best


def matching_size(distance_buckets, cutoff, lags, threshold):
    occupied = set()
    for left in range(cutoff):
        if left in occupied:
            continue
        for lag in lags:
            right = left + lag
            if (right < cutoff and right not in occupied
                    and distance_buckets[lag][left] >= threshold):
                occupied.update((left, right))
                break
    return len(occupied) // 2


def matching_bound(distance_buckets, cutoff, lags):
    best = Fraction(cutoff, 2)
    for threshold in range(1, DISTANCE_GRID // 2 + 1):
        misses = max(matching_size(distance_buckets, cutoff, menu, threshold)
                     for menu in ((1,), lags, lags[::-1]))
        arc_cost = Fraction(cutoff * (threshold - 1), DISTANCE_GRID)
        best = min(best, arc_cost + misses)
    return best


def check_sparse_controls():
    spikes = [2**j + 8 * j + 24 for j in range(16)]
    require(all(right == 2 * left - (8 * j + 16)
                for j, (left, right) in enumerate(zip(spikes, spikes[1:]))),
            "wrong guarded deficit")
    extent = spikes[9] + 128
    digits = [0] * extent
    for spike in spikes:
        if spike <= extent:
            digits[spike - 1] = 1
    # Any five digits at large shifts contain at most one 1. The following
    # scan tests the period obstruction directly across the whole late range.
    checked = 0
    for period in (2, 3, 4):
        for start in range(spikes[0], extent - 2 * period + 1):
            word = digits[start:start + period]
            require(not (max(word) != min(word)
                         and word == digits[start + period:start + 2 * period]),
                    "two copies of a mixed word")
            checked += 1
    for cutoff in CUTOFFS[:5]:
        width = max(1, cutoff.bit_length() - 3)
        window_union = set()
        for spike in spikes:
            window_union.update(range(max(0, spike - width), min(cutoff, spike)))
        direct = {row for row in range(cutoff) if any(digits[row:row + width])}
        require(window_union == direct, "sparse arc window count mismatch")
    return checked


def check_filled_control():
    for index in range(5, 9):
        left = 2 * 3**index - 2 * index
        right = 3**(index + 1)
        numerator = 0
        for place in range(left + 1, right + 1):
            numerator = 3 * numerator + (place - left) % 2
        require(8 * numerator == 3**(right - left + 1) - 1,
                "alternating gap sum mismatch")
    checked = 0
    for n in range(16, 33):
        alpha = Fraction(n, 64)
        weights = (1 - alpha, Fraction(n, 128), Fraction(n, 128))
        for centers, expected in (
                ((0, Fraction(1, 8), Fraction(3, 8)), Fraction(16 + n, 128)),
                ((0, Fraction(1, 4), Fraction(3, 4)), alpha)):
            best = Fraction(1)
            for start in range(len(centers)):
                mass = Fraction(0)
                for offset in range(len(centers)):
                    end = (start + offset) % len(centers)
                    mass += weights[end]
                    length = (centers[end] - centers[start]) % 1
                    best = min(best, length + 1 - mass)
            require(best == expected, "three-atom circular gap mismatch")
            checked += 1
    return checked


def main():
    audit_tree(Path(__file__).read_text(encoding="utf-8"))
    cutoff = max(CUTOFFS)
    target = 3**(cutoff + 30)
    series = factorial_bracket(target)
    convergents = continued_fraction_bracket(target)
    require(max(series[0], convergents[0]) < min(series[1], convergents[1]),
            "disjoint e enclosures")
    print("Phase 56 discrepancy/Euler exchange: exact finite certificate")
    print(f"shifts=0..{cutoff - 1} lags=1,2,3 arc_scales=3..{MAX_SCALE} grid={DISTANCE_GRID}")
    for base in (2, 3):
        masks, buckets = hit_masks(base, series, cutoff)
        require((masks, buckets) == hit_masks(base, convergents, cutoff),
                "independent hit masks or distance buckets disagree")
        counts = tuple(len(masks[lag]) for lag in LAGS)
        print(f"base={base} hits={counts} nearby_lag_one_checks={check_lag_overlap(masks, cutoff)}")
        gains = 0
        for sample in CUTOFFS:
            single_blocks = packing_bound(base, masks, sample, (1,))
            multiple_blocks = packing_bound(base, masks, sample, LAGS)
            require(multiple_blocks >= single_blocks, "block certificate regressed")
            single = max(single_blocks, matching_bound(buckets, sample, (1,)))
            multiple = max(multiple_blocks, matching_bound(buckets, sample, LAGS))
            difference = multiple - single
            require(difference >= 0, "lag menu certificate regressed")
            gains += int(difference > 0)
            print(f"N={sample} lag1={single} lags123={multiple} gain={difference}")
        require(gains > 0, "no strict finite matching gain in this base")
        print(f"base={base} strict_gains={gains}")
    print(f"guarded_spikes_mixed_windows_checked={check_sparse_controls()}")
    print(f"filled_control_gaps_checked=4 atom_costs_checked={check_filled_control()}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
