#!/usr/bin/env python3
"""Exact prescribed-state samples for the Phase 33 ln(2) note."""

from collections import Counter
from fractions import Fraction

from phase30_log_two_innovations import limit_floor
from phase31_log_two_arithmetic import START, trajectory


def verify(stop=4096):
    # The windows [n,2*n) and an extra three true digits require lookahead.
    end = 2 * stop + 4
    den, states, prefixes, forces, raw, crossings = trajectory(end)
    true_prefix = limit_floor(end)
    actual_runs = [0] * (end + 1)
    for n in range(end - 1, START - 1, -1):
        if raw[n] == 1:
            actual_runs[n] = actual_runs[n + 1] + 1

    def constant_true_word(n, length):
        mask = (1 << length) - 1
        word = (true_prefix >> (end - n - length)) & mask
        return word == 0 or word == mask

    bits = [0] * (stop + 1)
    bins = [0] * (stop + 1)
    neutral_windows = Counter()
    graph_visits = Counter()
    for n in range(START, stop + 1):
        lag = n.bit_length() - 1
        forcing_sum = 0
        for j in range(lag):
            forcing_sum = 2 * forcing_sum + forces[n + j]
        difference = (states[n + lag] - (states[n] << lag)) % den
        assert difference == forcing_sum % den
        bins[n] = 8 * difference // den
        bits[n] = bins[n] // 4
        if n == stop:
            continue
        residue = prefixes[n] % 4
        true_integer = true_prefix >> (end - n)
        assert true_integer - prefixes[n] in (0, 1)
        assert true_integer % 4 not in (1, 2) or residue != 3
        if n > START:
            step_crossing = crossings[n - 1] if forces[n - 1] else 0
            upper = (prefixes[n - 1] + step_crossing) % 2
            assert residue == 2 * upper + raw[n - 1] % 2
        if n >= START + 2 and raw[n - 2:n] == [1, 1]:
            assert residue == 3
        for divisor in (64, 4, 1):
            length = (n + divisor - 1) // divisor
            all_neutral = actual_runs[n] >= length
            weighted = prefixes[n + length] - (prefixes[n] << length)
            assert all_neutral == (weighted == (1 << length) - 1)
            graph = constant_true_word(n, length)
            assert not all_neutral or graph
            assert not constant_true_word(n, length + 3) or all_neutral
            neutral_windows[divisor] += all_neutral
            graph_visits[divisor] += graph

    for cutoff in (stop // 2, 2 * stop // 3, stop):
        pairs = Counter(2 * bits[n] + bits[n + 1] for n in range(START, cutoff))
        table = [pairs[pair] for pair in range(4)]
        collision = Fraction(sum(count ** 2 for count in table), (cutoff - START) ** 2)
        assert sum(table) == cutoff - START
        assert table[1] - table[2] == bits[cutoff] - bits[START]
        print(f"N={cutoff}: pair counts {table}, Q={collision}")
        residues = Counter(prefix % 4 for prefix in prefixes[START:cutoff])
        counts = [residues[j] for j in range(4)]
        q4 = Fraction(sum(count ** 2 for count in counts), (cutoff - START) ** 2)
        print(f"N={cutoff}: residue counts {counts}, Q4={q4}")
    for divisor in (64, 4, 1):
        print(f"N={stop}, L=ceil(n/{divisor}): "
              f"{neutral_windows[divisor]} all neutral, "
              f"{graph_visits[divisor]} within 2^(-L) of reset graph")
    histogram = Counter(bins[stop // 2:stop])
    print(f"Last complete block, eighths: {[histogram[i] for i in range(8)]}")


if __name__ == "__main__":
    verify()
