#!/usr/bin/env python3
"""Exact Phase 30 probe audit and convergence-control measurements."""

import argparse
from bisect import bisect_left
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from hashlib import sha256
from io import StringIO
from itertools import count, islice
import json
from math import factorial, prod
from pathlib import Path
import random

from phase28_applications_demo import (
    corpus_word, cubic_intervals, de_bruijn, oscillating_mask, stoneham_intervals,
    stoneham_words,
)


PROBE_SHA = "864c83832de3c1ad8d006245a13a21386b210112420f4fd6bd6ad79599b35437"
PROBE_NAMES = ("ln2 Taylor", "ln2 atanh", "pi BBP", "e factorial",
               "Stoneham (2,3)", "E(8)", "Sparse powers")
LOOKAHEADS = (0, 2, 8, 16)
BANDS = range(9)
DELAY = 8


def floor_at(value, n):
    return (value.numerator << n) // value.denominator


def probe_term(name, m):
    j = m + 1
    if name == "ln2 Taylor":
        term = Q(1, j << j)
        return term, 2*term
    if name == "ln2 atanh":
        term = Q(2, (2*m + 1) * 3**(2*m + 1))
        return term, Q(9, 8)*term
    if name == "pi BBP":
        k = 8*m
        bracket = sum(Q(d, (k + 1)*(k + 1 + d)) for d in (3, 3, 4, 5))
        term = bracket / (1 << (4*m))
        return term, Q(16, 15)*term
    if name == "e factorial":
        term = Q(1, factorial(m))
        return term, Q(j, m)*term if m else Q(3)
    if name == "Stoneham (2,3)":
        p = 3**j
        term = Q(1, p << p)
        return term, 2*term
    if name == "E(8)":
        term = Q(1, 8**j - 1)
        return term, Q(8, 7)*term
    if name == "Sparse powers":
        term = Q(1, 1 << (1 << j))
        return term, 2*term
    raise ValueError(name)


def power_series(name):
    """Yield (exact S_m, advertised U_m), beginning at m = 0."""
    total = Q(0)
    for m in count():
        term, bound = probe_term(name, m)
        yield total, bound
        total += term


def inverse_tangent_interval(q, bits, alternating):
    """Enclose atan(1/q) or atanh(1/q) before summing signed identities."""
    total = Q(0)
    for j in count():
        term = Q(1, (2*j + 1) * q**(2*j + 1))
        if term <= Q(1, 1 << (bits + 8)):
            if alternating:
                return sorted((total, total + (-1)**j * term))
            return total, total + term / (1 - Q(1, q*q))
        total += (-1)**j * term if alternating else term


def final_enclosure(name, bits):
    """Use alternate identities or tighter direct tails, independent of probe arrays."""
    target = Q(1, 1 << (bits + 4))
    if name.startswith("ln2"):
        a, b = inverse_tangent_interval(5, bits, False)
        c, d = inverse_tangent_interval(7, bits, False)
        return 2*(a+c), 2*(b+d)
    if name == "pi BBP":
        a, b = inverse_tangent_interval(5, bits, True)
        c, d = inverse_tangent_interval(239, bits, True)
        return 16*a - 4*d, 16*b - 4*c
    if name == "e factorial":
        total = Q(0)
        for j in count():
            term = Q((-1)**j, factorial(j))
            if abs(term) < target:
                a, b = sorted((total, total + term))
                return 1/b, 1/a
            total += term
    if name == "E(8)":
        # E(8) = sum d(j)/8^j. Count divisors by sieving the truncated sum.
        m = bits // 3 + 1
        while Q(7*m + 8, 49 * 8**m) > target:
            m += 1
        divisors = [0] * (m + 1)
        for d in range(1, m + 1):
            for j in range(d, m + 1, d):
                divisors[j] += 1
        numerator = 0
        for d in divisors[1:]:
            numerator = 8*numerator + d
        lower = Q(numerator, 8**m)
        return lower, lower + Q(7*m + 8, 49 * 8**m)
    assert name in ("Stoneham (2,3)", "Sparse powers")
    lower, p = Q(0), 3 if name == "Stoneham (2,3)" else 2
    while True:
        term = Q(1, (p if name == "Stoneham (2,3)" else 1) << p)
        following = p*3 if name == "Stoneham (2,3)" else p*2
        tail = term / (1 - Q(1, 1 << (following - p)))
        if tail <= target:
            return lower, lower + tail
        lower += term
        p = following


def common_floor(enclosure, n):
    low, high = (floor_at(value, n) for value in enclosure)
    return low if low == high else None


class Stages:
    """Finite monotone rational lower history with decreasing certified upper bounds."""

    def __init__(self, source, bits, extra_step=True):
        self.sums, self.bounds = [], []
        stopped = False
        for total, bound in source:
            if self.sums:
                assert -self.bounds[-1] >= bound >= 0
            self.sums.append(total)
            self.bounds.append(-bound)
            if stopped:
                break
            if bound <= Q(1, 1 << bits):
                if not extra_step:
                    break
                stopped = True
        assert self.bounds and -self.bounds[-1] <= Q(1, 1 << bits)

    def at(self, n, k=0):
        return bisect_left(self.bounds, -Q(1, 1 << (n+k)))

    def prefix(self, m, n):
        return floor_at(self.sums[m], n)

    def enclosure(self):
        return self.sums[-1], self.sums[-1] - self.bounds[-1]


def raw_symbols(prefixes, radix):
    return [right - radix*left for left, right in zip(prefixes, prefixes[1:])]


def word_paths(raw, start, length, lookahead, radix):
    """Output words allowed by the two-state correction alphabet."""
    suffixes = {0: {""}, 1: {""}}
    for j in reversed(range(start, start + length + lookahead)):
        parents = {0: set(), 1: set()}
        for left in (0, 1):
            for right, words in suffixes.items():
                digit = raw[j] + right - radix*left
                # State 1 implies y < 1/radix and thus the output is zero.
                if 0 <= digit < radix and (left == 0 or digit == 0):
                    prefix = str(digit) if j < start + length else ""
                    parents[left].update(prefix + word for word in words)
        suffixes = parents
    return suffixes[0] | suffixes[1]


def check_stoneham_boundaries():
    """Check the modular zero-crossing formula through 64 insertion scales."""
    for m in range(1, 65):
        q = 3**m
        residue = sum((q//t)*pow(2, q-t, q) for t in (3**j for j in range(1, m+1))) % q
        assert residue == (q-1)//2
        assert pow(2, 2*q, q) == 1
        for k in range(1, (3*q//2).bit_length()):
            shifted = (residue << k) % q
            assert shifted == q - (1 << (k-1))
            assert 3*shifted + (1 << k) < 3*q


def probe_audit():
    path = Path(__file__).with_name("phase29_convergence_dynamics_probe.py")
    original = path.read_bytes().replace(b"\r\n", b"\n")
    assert sha256(original).hexdigest() == PROBE_SHA
    lo, hi, size = 2048, 4096, 2048
    natural_rows, audit_rows, expected = {}, {}, StringIO()
    for name in PROBE_NAMES:
        # One extra step for the natural J, independent exact sums for every floor.
        history = Stages(power_series(name), hi + 24)
        final = final_enclosure(name, hi + 48)
        quartiles, natural, natural_stages = Counter(), [], []
        original_baseline, jumps = 0, 0
        labels = []
        for n in range(lo, hi):
            m = history.at(n)
            start, end = (history.prefix(j, n) for j in (m, m+1))
            increment = probe_term(name, m)[0] * (1 << n)
            original_baseline += floor_at(increment, 40)
            assert 0 < increment <= 1 and end - start in (0, 1)
            jumps += end - start
            natural.append(start)
            natural_stages.append((m, start, end))
            quarter = common_floor(final, n+2)
            assert quarter is not None
            labels.append(quarter)
            quartiles[quarter % 4] += 1
        baseline40 = Q(original_baseline, size << 40)
        print(name, "next-term corrections", jumps, "/", size,
              "uniform-phase baseline (40-bit lower)", baseline40,
              "central band", quartiles[1] + quartiles[2], "ambiguous", 0,
              "quartiles", [quartiles[i] for i in range(4)], file=expected)
        moving_stages = [(history.at(n, 1), history.prefix(history.at(n, 1), n))
                         for n in range(lo, hi+18)]
        raw = raw_symbols([prefix for _, prefix in moving_stages], 2)
        assert set(raw) <= {0, 1, 2}
        for radius in (8, 16):
            decoded = Counter()
            for i in range(size):
                n = lo + i
                # Enumerate every feasible anchor-path rather than searching for its
                # first nonneutral symbol. Mask constraints to reproduce the legacy
                # convention of using only the next radius symbols as anchors.
                if all(a == 1 for a in raw[i+1:i+radius+1]):
                    decoded[None] += 1
                    continue
                words = word_paths(raw, i, 1, radius, 2)
                actual = common_floor(final, n+1)
                assert actual is not None and words == {str(actual % 2)}
                decoded[actual % 2] += 1
            print("  lookahead", radius, "zeros", decoded[0], "ones", decoded[1],
                  "unresolved", decoded[None], file=expected)
        natural_rows[name] = natural, labels
        audit_rows[name] = natural_stages, moving_stages
    a, x = natural_rows["ln2 Taylor"]
    b, y = natural_rows["ln2 atanh"]
    assert x == y and all(abs(u-v) <= 1 for u, v in zip(a, b))
    print("Two ln2 frontiers differ at", sum(u != v for u, v in zip(a, b)),
          "of", size, "positions; certified quarter labels agree.", file=expected)

    # Call the original only after constructing the independent transcript.
    import phase29_convergence_dynamics_probe as probe

    actual = StringIO()
    with redirect_stdout(actual):
        for name in PROBE_NAMES:
            lower, upper, _, tails = probe.build(name)
            natural_stages, moving_stages = audit_rows[name]
            previous = final_stage = 0
            for n, (m, start, end) in enumerate(natural_stages, lo):
                previous = probe.stage(tails, previous, n)
                assert previous == m
                assert probe.floor_cert(lower, upper, m, n) == start
                assert probe.floor_cert(lower, upper, m+1, n) == end
                final_stage = probe.stage(tails, final_stage, n, 21)
                enclosed = lower[final_stage] >> (probe.BITS-n-1)
                final_upper = upper[final_stage] + probe.ceil_scaled(tails[final_stage])
                assert enclosed == final_upper >> (probe.BITS-n-1)
                assert enclosed == natural_rows[name][1][n-lo] // 2
            previous = 0
            for n, (m, prefix) in enumerate(moving_stages, lo):
                previous = probe.stage(tails, previous, n, 1)
                assert previous == m
                assert probe.floor_cert(lower, upper, m, n) == prefix
            assert probe.experiment(name) == natural_rows[name]
        print("Two ln2 frontiers differ at", sum(u != v for u, v in zip(a, b)),
              "of", size, "positions; certified quarter labels agree.")
    assert actual.getvalue() == expected.getvalue()
    check_stoneham_boundaries()
    print(f"[probe audit] source LF SHA-256 {PROBE_SHA}; exact transcript agrees")
    print(expected.getvalue(), end="")


def endpoint_history(intervals, offset=Q(0), power=1):
    for low, high in intervals:
        yield offset + low**power, high**power - low**power


def inserted_words(words, radix=2):
    """Append blocks at their actual radix lengths, retaining zero arrivals."""
    prefix, scale = 0, 1
    yield Q(0), Q(1)
    for word in words:
        block_scale = radix**len(word)
        prefix = block_scale*prefix + int(word, radix)
        scale *= block_scale
        yield Q(prefix, scale), Q(1, scale)


def lambert_source(exponent, sign, grouped=False):
    base, total = 1 << exponent, Q(0)
    lower, upper = Q(0), Q(2)
    for m in count():
        j = m+1
        power = base**j
        if grouped:
            # Collect powers of base and bound the absolute coefficient by d(j) <= j.
            coefficient = sum((-sign)**(j//d-1) for d in range(1, j+1) if j % d == 0)
            bound = Q(j*base-m, (base-1)**2 * base**m)
            if sign == -1:
                yield total, bound
            else:
                lower, upper = max(lower, total-bound), min(upper, total+bound)
                yield lower, upper-lower
            total += Q(coefficient, power)
        else:
            yield total, Q(2*base, power*(base-1))
            total += Q(1, power + sign)


def mahlers_product():
    product, p = Q(1), 1
    while True:
        first = Q(1, 1 << p)
        bound = 2 * first
        yield product*(1-bound), product*bound
        product *= 1-first
        p *= 2


def sparse_positions(radix, positions):
    total = Q(0)
    for position in positions:
        term = Q(1, radix**position)
        yield total, 2*term
        total += term


def trailing_carry(prefix, radix_bits):
    """Number of radix places touched by adding one, including the first nonmaximal digit."""
    assert prefix >= 0
    changed_bits = ((prefix + 1) ^ prefix).bit_length()
    return (changed_bits + radix_bits-1) // radix_bits


def neutral_runs(raw, radix):
    lengths = Counter()
    left_censored, right_censored = 0, 0
    i = 0
    while i < len(raw):
        if raw[i] != radix-1:
            i += 1
            continue
        end = i+1
        while end < len(raw) and raw[end] == radix-1:
            end += 1
        if i == 0:
            left_censored = end-i
        if end == len(raw):
            right_censored = end-i
        if i and end < len(raw):
            lengths[end-i] += 1
        i = end
    return {"complete": lengths, "left_min": left_censored, "right_min": right_censored,
            "same_censored_run": left_censored == len(raw)}


def cylinder(digits, radix=2):
    scale = radix**len(digits)
    value = int(digits, radix)
    return Q(value, scale), Q(value+1, scale)


def actual_band_stage(history, final, n, k):
    """The first stage selected by the actual scaled error, when enclosed uniquely."""
    # Binary search on the monotone exact partial sums, with threshold equality accepted.
    tolerance = Q(1, 1 << (n+k))
    early = bisect_left(history.sums, final[0] - tolerance)
    late = bisect_left(history.sums, final[1] - tolerance)
    return early if early == late and late < len(history.sums) else None


def band_counts(records, radix_bits):
    counts = Counter()
    for start, end in records:
        if start is None or end is None:
            counts["unresolved"] += 1
            continue
        counts["same_stage"] += int(start[0] == end[0])
        crossing = end[1] - start[1]
        assert crossing in (0, 1)
        counts["crossings"] += crossing
        if crossing:
            counts[f"carry_length_{trailing_carry(start[1], radix_bits)}"] += 1
    return {key: counts.pop(key, 0) for key in ("crossings", "same_stage", "unresolved")} | counts


def measure(history, final, digits, lo, hi, radix=2):
    guard = max(LOOKAHEADS) + 3
    offsets = range(lo, hi+guard+1)
    radix_bits = radix.bit_length()-1
    assert radix in (2, 4)
    limit_digits = int(digits, radix)
    final_floors = [limit_digits >> ((len(digits)-n)*radix_bits) for n in offsets]
    prefixes = [history.prefix(history.at(n*radix_bits, radix_bits), n*radix_bits)
                for n in offsets]
    corrections = [true - observed for true, observed in zip(final_floors, prefixes)]
    raw = raw_symbols(prefixes, radix)
    assert set(corrections) <= {0, 1} and all(0 <= a <= radix for a in raw)
    for i, (a, c, d) in enumerate(zip(raw, corrections, corrections[1:])):
        output = final_floors[i+1] % radix
        assert output == a + d - radix*c and (not c or output == 0)
    size = hi-lo
    natural, natural_carries, delays, right_censored = 0, Counter(), Counter(), Counter()
    upper_bands = [[] for _ in BANDS]
    true_bands = [[] for _ in BANDS]
    for i, n in enumerate(range(lo, hi)):
        shift = n*radix_bits
        m = history.at(shift)
        start, following = (history.prefix(j, shift) for j in (m, m+1))
        true = final_floors[i]
        assert 0 <= following-start <= true-start <= 1
        natural += following-start
        if following != start:
            natural_carries[trailing_carry(start, radix_bits)] += 1
        last = min(m + DELAY, len(history.sums)-1)
        if history.prefix(last, shift) < true:
            right_censored[last-m] += 1
        else:
            first = bisect_left(history.sums, Q(true, 1 << shift), lo=m, hi=last+1)
            delays[first-m] += 1
        for k in BANDS:
            j = history.at(shift, k*radix_bits)
            upper_bands[k].append((j, history.prefix(j, shift)))
            j = actual_band_stage(history, final, shift, k*radix_bits)
            true_bands[k].append(None if j is None else (j, history.prefix(j, shift)))

    word_counts, certificates = {}, {}
    word_symbols = "".join(map(str, raw))
    for length in (1, 2, 3):
        word_counts[length] = Counter(word_symbols[i:i+length] for i in range(size))
        certificates[length] = {}
        actual = Counter(digits[n:n+length] for n in range(lo, hi))
        for radius in LOOKAHEADS:
            certified, unresolved = Counter(), 0
            for i, n in enumerate(range(lo, hi)):
                words = word_paths(raw, i, length, radius, radix)
                truth = digits[n:n+length]
                assert truth in words
                if len(words) == 1:
                    certified[truth] += 1
                else:
                    unresolved += 1
            assert all(0 <= actual[w]-certified[w] <= unresolved for w in actual)
            certificates[length][radius] = {"forced": certified, "unresolved": unresolved}
    result = {
        "radix": radix, "shifts": [lo, hi], "observations": size,
        "natural_next_crossings": natural, "natural_carry_lengths": natural_carries,
        "certified_scale_bands": [band_counts(zip(a, b), radix_bits)
                                  for a, b in zip(upper_bands, upper_bands[1:])],
        "actual_scale_bands": [band_counts(zip(a, b), radix_bits)
                               for a, b in zip(true_bands, true_bands[1:])],
        "stabilization_delay": delays, "delay_right_censored_at": right_censored,
        "innovation_words": word_counts,
        "correction_states": Counter(corrections[:size]),
        "correction_transitions": Counter(f"{a}{b}" for a, b in zip(corrections[:size], corrections[1:])),
        "neutral_runs": neutral_runs(raw[:size], radix), "word_certificates": certificates,
    }
    return result, (prefixes[:size], raw[:size], corrections[:size])


def reset_checks():
    """Reconstruct GF-47 and GF-81's finite reset blocks with exact denominators."""
    from phase29_classical_frontiers import sieve_primes

    history = list(islice(power_series("ln2 Taylor"), 675))
    final = final_enclosure("ln2 Taylor", 1000)
    rows = {}
    for family, specs in (
        ("GF-47", ((240, 360, 120, 240), (360, 540, 180, 360))),
        ("GF-81", ((300, 450, 150, 274), (450, 675, 225, 412))),
    ):
        previous = None
        for lo, hi, p_lo, p_hi in specs:
            states = [history[n][0] * (1 << n) for n in range(lo, hi)]
            primes = [p for p in sieve_primes(p_hi)
                      if p_lo < p <= p_hi and all(s.denominator % p == 0 for s in states)]
            modulus = prod(primes)
            integer = common_floor(final, lo)
            assert integer is not None
            phase_lo, phase_hi = (x * (1 << lo) - integer for x in final)
            nearest_box = (Q(1, 2) - modulus * phase_hi, Q(1, 2) - modulus * phase_lo)
            target = common_floor(nearest_box, 0)
            assert target is not None, ("ambiguous reset numerator", family, lo)
            shift = Q(target, modulus << lo)
            translated = [s + shift*(1 << n) for n, s in enumerate(states, lo)]
            assert all(a.denominator == b.denominator for a, b in zip(states, translated))
            assert all(b == 2*a + Q(1, n)
                       for n, (a, b) in enumerate(zip(translated, translated[1:]), lo+1))
            assert previous is None or (translated[0] - 2*previous - Q(1, lo)) % 1
            previous = translated[-1]
            local_final = tuple(x + shift for x in final)
            distance = max(abs(x * (1 << lo) - integer) for x in local_final)
            assert distance * (1 << (hi-lo)) < Q(1, 1 << 10)
            bits = hi + max(LOOKAHEADS) + 16
            word = common_floor(local_final, bits)
            assert word is not None
            orbit_digits = f"{word:0{bits}b}"
            local_history = Stages(((s+shift, u) for s, u in power_series("ln2 Taylor")), bits+8)
            metrics, _ = measure(local_history, cylinder(orbit_digits), orbit_digits, lo, hi)
            rows[f"{family} [{lo},{hi})"] = {
                "positions": hi-lo, "primes": len(primes), "modulus_bits": modulus.bit_length(),
                "local_orbit_within_2^-10": hi-lo,
                "local_frontier": metrics,
            }
    return rows


def controls():
    lo, hi = 0, 1024
    guard = max(LOOKAHEADS) + 3
    precision = hi + guard + 12
    seed = random.Random(2802).getrandbits(416)
    planted = Q(seed, 1 << 416)
    cases = [
        ("Stoneham", "native sum", lambda: power_series("Stoneham (2,3)")),
        ("Stoneham square", "native squared partial sums",
         lambda: endpoint_history(stoneham_intervals(), power=2)),
        ("Champernowne", "native integer blocks",
         lambda: inserted_words(f"{k:b}" for k in count(1))),
        ("periodic", "native geometric blocks", lambda: inserted_words("01" for _ in count())),
        ("deBruijn-repeat", "native periodic blocks",
         lambda: inserted_words(de_bruijn(8) for _ in count())),
        ("E(8)", "native Lambert", lambda: power_series("E(8)")),
        ("E(8)", "native divisor regrouping", lambda: lambert_source(3, -1, grouped=True)),
        ("Eplus(2^17)", "native positive denominator form", lambda: lambert_source(17, 1)),
        ("Eplus(2^17)", "native signed divisor enclosures",
         lambda: lambert_source(17, 1, grouped=True)),
        ("Mahler", "native enclosed product", mahlers_product),
        ("planted-K", "native sparse insertions",
         lambda: ((planted + s/(1 << 416), u/(1 << 416))
                  for s, u in sparse_positions(2, (2*k**3 for k in count(1))))),
        ("planted-osc", "native cubic schedule",
         lambda: endpoint_history(((a/(1 << 416), b/(1 << 416))
                                  for a, b in cubic_intervals(oscillating_mask)), planted)),
        ("mixture(2/5)", "native cubic schedule",
         lambda: endpoint_history(cubic_intervals(lambda k: 2*k//5 != 2*(k-1)//5))),
        ("GF80 binary", "native missing-word sum", lambda: sparse_positions(2, (1 << k for k in count()))),
    ]
    names = dict.fromkeys([name for name, _, _ in cases] + ["GF45(1/2)"])
    certified = {name: corpus_word(name, precision) for name in names
                 if name not in ("Stoneham square", "GF80 binary")}
    (square,), _ = stoneham_words(precision, (2,))
    certified["Stoneham square"] = f"{square:0{precision}b}"
    powers = {1 << k for k in range(precision.bit_length())}
    certified["GF80 binary"] = "".join("1" if k in powers else "0" for k in range(1, precision+1))
    binary_rows = {}
    data = {}
    for name, label, source in cases:
        history = Stages(source(), hi + guard + 8)
        oracle = certified[name]
        final = history.enclosure()
        assert common_floor(final, hi+guard) == int(oracle[:hi+guard], 2)
        card, observables = measure(history, cylinder(oracle), oracle, lo, hi)
        binary_rows.setdefault(name, {})[label] = card
        data.setdefault(name, {})[label] = observables
    for name in names:
        digits = certified[name]
        history = Stages(inserted_words(digits), hi + guard + 8)
        if name == "GF45(1/2)":
            cycle = de_bruijn(5)
            seed_v = Q(int(cycle, 2), (1 << len(cycle))-1)
            radius = Q(4, 1 << 2048)
            final = seed_v-radius, seed_v+radius
        else:
            final = cylinder(digits)
        card, observables = measure(history, final, digits, lo, hi)
        binary_rows.setdefault(name, {})["digit encoded"] = card
        data.setdefault(name, {})["digit encoded"] = observables
    agreement = {}
    for name, models in data.items():
        labels = list(models)
        for j, a in enumerate(labels):
            for b in labels[j+1:]:
                agreement[f"{name} / {a} vs {b}"] = {
                    label: sum(u != v for u, v in zip(left, right))
                    for label, left, right in zip(("prefix", "innovation", "state"), models[a], models[b])
                }
    # The radix-four GF-80 witness uses the same position set and omits two digits.
    word = certified["GF80 binary"]
    missing = Stages(sparse_positions(4, (1 << k for k in count())), 2*(hi+guard+8))
    assert common_floor(missing.enclosure(), 2*(hi+guard)) == int(word[:hi+guard], 4)
    encoded = Stages(inserted_words(word, 4), 2*(hi+guard+8))
    base4_final = cylinder(word, 4)
    native_card, native_obs = measure(missing, base4_final, word, lo, hi, 4)
    encoded_card, encoded_obs = measure(encoded, base4_final, word, lo, hi, 4)
    agreement["GF80 radix-four / native sum vs digit encoded"] = {
        label: sum(u != v for u, v in zip(left, right))
        for label, left, right in zip(("prefix", "innovation", "state"), native_obs, encoded_obs)
    }
    return {"binary": binary_rows, "disagreements": agreement, "reset_checks": reset_checks(),
            "GF80 radix-four": {"native": native_card, "digit encoded": encoded_card,
                               "digit counts": [word[:hi].count(str(d)) for d in range(4)]}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--probe-only", action="store_true", help="reproduce and audit the original probe")
    mode.add_argument("--json", action="store_true", help="emit complete control metrics as JSON")
    args = parser.parse_args()
    if args.probe_only:
        probe_audit()
        return
    report = controls()
    if args.json:
        print(json.dumps(report, sort_keys=True))
        return
    for name, models in report["binary"].items():
        for label, row in models.items():
            states = row["correction_states"]
            arcs = row["word_certificates"][3][8]
            upper = [b["crossings"] for b in row["certified_scale_bands"]]
            actual = [b["crossings"] for b in row["actual_scale_bands"]]
            unresolved = [b["unresolved"] for b in row["actual_scale_bands"]]
            print(f"[finite] {name} ({label}) N={row['observations']} "
                  f"next={row['natural_next_crossings']} c1={states[1]} "
                  f"neutral={row['innovation_words'][1]['1']} unresolved3+8={arcs['unresolved']} "
                  f"bands={upper} actual={actual} ambiguous={unresolved}")
    for name, row in report["disagreements"].items():
        print(f"[finite] {name}: disagreements {row}")
    for name, row in report["reset_checks"].items():
        observed = row["local_frontier"]
        print(f"[exact local] {name}: primes={row['primes']} "
              f"modulus_bits={row['modulus_bits']} within_2^-10={row['local_orbit_within_2^-10']} "
              f"next={observed['natural_next_crossings']} "
              f"neutral={observed['innovation_words'][1]['1']}")
    print("[finite] GF80 radix-four digit counts", report["GF80 radix-four"]["digit counts"])


if __name__ == "__main__":
    main()
