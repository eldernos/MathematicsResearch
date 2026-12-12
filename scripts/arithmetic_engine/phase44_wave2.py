"""Replay the audited Lambert, Gould, Kempner and Taylor constructions."""

from fractions import Fraction as F
from math import gcd, lcm

from phase44_classical_intrinsic_sol import (
    floor, frac, in_transition_box, moments_through, odd_part, taylor_prefixes, taylor_tail_box, valuation,
)
import phase44_general_discovery_sol as general
import phase44_wildcard_sonnet as reflection
import representation_synthesis as exact

from .phase44 import number, result


def word_value(word, base):
    value = 0
    for digit in word:
        value = value * base + digit
    return value


def chain_seed(chain, width, level):
    """Read the seed by counting unchanged repetitions and the one edited block."""
    periods, base = chain.a(level), chain.b
    if level == 1:
        counts = {base**i: 1 for i in range(width)}
        counts[0] = periods - width
        return counts, [0] * (width - 1)
    prev = level - 1
    size = chain.a(prev)
    w = chain.w_list(prev)[prev]
    block = reflection.digits_be(w, base, size)
    edited = reflection.digits_be(w + 1, base, size)
    repeated = general.cyclic_words(block, base, width)
    counts = {word: count * chain.m(prev) for word, count in repeated.items()}
    # Only starts whose windows meet the last block can change. When the
    # affected range wraps all the way around, count the small full seed.
    if periods <= size + width - 1:
        seed = block * (chain.m(prev) - 1) + edited
        return general.cyclic_words(seed, base, width), seed[:width - 1]
    start = periods - size - width + 1
    before = [block[i % size] for i in range(start, periods + width - 1)]
    after = before.copy()
    after[width - 1:width - 1 + size] = edited
    for digits, sign in ((before, -1), (after, 1)):
        for word, count in general.windows(digits, base, width).items():
            counts[word] = counts.get(word, 0) + sign * count
    return counts, [block[i % size] for i in range(width - 1)]


def divisibility_chain_reflection(spec):
    exact.fields(spec, "base a1 multipliers tail_multiplier width levels N reflection_level decimal_places",
                 required="base a1")
    base, a1 = number(spec, "base", 2, 10**6), number(spec, "a1", 2, 10**128)
    width, levels = number(spec, "width", 1, 128, 8), number(spec, "levels", 1, 160, 32)
    places = number(spec, "decimal_places", 1, 100, 27)
    level = number(spec, "reflection_level", 1, 160, levels)
    multipliers = [exact.integer(m, "strict multiplier", 2, 10**12)
                   for m in exact.array(spec.get("multipliers", []), "multipliers", 0, 160)]
    tail = number(spec, "tail_multiplier", 2, 10**12, 2)
    chain = reflection.Chain(base, a1, lambda i: multipliers[i - 1] if i <= len(multipliers) else tail)
    first = reflection.j0_for(chain, width)
    if levels < first:
        raise ValueError(f"levels must reach the first safe word level {first}")
    length = chain.a(levels)
    seed, head = chain_seed(chain, width, first)
    counts = {word: count * (length // chain.a(first)) for word, count in seed.items()}
    edits = []
    for j in range(first, levels):
        delta, run = reflection.local_delta(chain, j, width, head)
        weight = length // chain.a(j + 1)
        changes = {word_value(word, base): count for word, count in delta.items()}
        edits.append(dict(level=j, trailing_run=run, weight=weight, word_deltas=changes))
        for word, count in changes.items():
            counts[word] = counts.get(word, 0) + weight * count
    if min(counts.values()) < 0 or sum(counts.values()) != length:
        raise ArithmeticError("the cyclic word table failed exact mass verification")
    counts = {word: count for word, count in counts.items() if count}
    cells = base**width
    tail_error = reflection.tail_tv_bound(chain, levels, width)
    grid = general.grid_discrepancy(counts, length, cells)
    bounds = [max(0, grid - 2 * tail_error), min(1, grid + 2 * tail_error + F(2, cells))]
    lo, hi, scale = reflection.enclose_decimal(*bounds, places)

    N = number(spec, "N", 1, 10**4096, length) if "N" in spec else length
    count_level = 0
    while chain.a(count_level + 1) <= N:
        count_level += 1
    bound = chain.a(first) + width * sum(3 * j + 7 for j in range(first, count_level + 1))
    failure = next(w for w in range(1, 11) if base**w > 2 * (2*w*w + 22*w + 50))
    chain_failure = reflection.normality_cap(chain, L_max=failure + 1)

    size = chain.a(level)
    steps = [chain.a(j) for j in range(1, level)]
    suffix_width = min(size, level + width)
    suffix = (level + chain.u_partial(suffix_width)) % base**suffix_width
    # The geometric quotient sum encodes exactly the same integer at giant levels.
    integer = None
    if size <= 1024 and size * base.bit_length() <= 12_000:
        radix_power = base**size
        integer = 1 + sum((radix_power - 1) // (base**step - 1) for step in steps)
        if integer != level + chain.u_partial(size):
            raise ArithmeticError("Lambert reflection failed its integer cross-check")
    witness = dict(
        reflection=dict(level=level, digits=size, w_k=integer, geometric_steps=steps,
                        suffix_digits=suffix_width, suffix=suffix),
        period_length=length, seed_level=first, seed_counts=seed, signed_edits=edits,
        cyclic_word_counts=counts, frequency_centers={word: F(count, length) for word, count in counts.items()},
        frequency_l1_error=tail_error, count_bound=dict(prefix_length=N, last_level=count_level, error=bound),
        discrepancy_grid=grid, discrepancy_exact_enclosure=bounds,
        discrepancy_decimal_enclosure=[reflection.dec_scaled(x, scale, places) for x in (lo, hi)],
        nonuniform_width=chain_failure, universal_nonuniform_width=failure,
    )
    return result(spec, "wildcard", witness,
                  ["strict divisibility chain", "Lambert reflection, cyclic corrections and tail bound"],
                  conditions=["exact_local_digit_law"], paper=True, status="asymptotic_result_certified",
                  proof_locator="notes/phase44/w1-wildcard-sonnet.md",
                  conclusions=["limiting word frequencies with certified error", "prefix counting bound",
                               "limiting extreme discrepancy enclosure", "nonnormality in the defining radix"],
                  order_ceiling=chain_failure - 1, scope_kind="asymptotic_limit")


def gould_discrepancy(spec):
    exact.fields(spec, "base d degree", required="base d")
    base, d = number(spec, "base", 2, 10**6), number(spec, "d", 1, 10**12)
    degree = number(spec, "degree", 2, 4096, 2)
    if d % 2 == 0 or gcd(base, d) != 1:
        raise ValueError("Gould discrepancy requires an odd denominator coprime to the radix")
    e = general.valuation(d, 3)
    m = d // 3**e
    mass = F(1, 2**e * m)
    rows = [dict(valuation=t, sites=2*m*3**(e-t-1), mass=F(1, m * 2**(t+2) * 3**(e-t-1)))
            for t in range(e)]
    rows.append(dict(valuation=e, sites=m, mass=mass))
    if sum(row["sites"] * row["mass"] for row in rows) != 1:
        raise ArithmeticError("Gould residue law failed exact mass verification")
    witness = dict(three_exponent=e, coprime_part=m, dilation=exact.radix_order(base, d),
                   degree=degree, valuation_masses=rows, zero_orientation="positive",
                   binary_zero_frequency=(1 + mass) * F(1, 2) if base == 2 else None)
    return result(spec, "general-discovery", witness, ["odd denominator", "radix-coprime dilated positive Gould clock"],
                  conditions=["exact_local_digit_law"], paper=True, status="asymptotic_result_certified",
                  conclusions=["exact limiting extreme discrepancy"], limiting_discrepancy=mass,
                  scope_kind="asymptotic_limit", inherited_evidence={"GF-293 residue law": "Paper proof"})


def kempner_multiradix_order(spec):
    exact.fields(spec, "base clock prime exponent cofactor radix_powers", required="base clock prime")
    base, clock = number(spec, "base", 2, 10**6), number(spec, "clock", 2, 10**12)
    p = number(spec, "prime", 3, 10**6)
    a, m = number(spec, "exponent", 1, 128, 1), number(spec, "cofactor", 1, 10**12, 1)
    powers = [exact.integer(u, "radix power", 1, 128)
              for u in exact.array(spec.get("radix_powers", [1]), "radix powers", 1, 32)]
    if len(set(powers)) != len(powers):
        raise ValueError("radix powers must be distinct")
    exact.prime_key(p)
    if gcd(m, p) != 1 or (base - 1) % m or (p - 1) % m:
        raise ValueError("the coprime cofactor must divide both base - 1 and prime - 1")
    if gcd(base, p) != 1 or exact.radix_order(base, p) != p - 1:
        raise ValueError("the base must generate the prime-field units")
    lift = pow(base, p - 1, p*p)
    if a > 1 and lift == 1:
        raise ValueError("the base does not lift to a primitive root at the requested prime power")
    phi = (p - 1) * p**(a - 1)
    if any(gcd(u, phi) != 1 for u in powers):
        raise ValueError("each radix power must be coprime to the prime-power totient")
    shift, head = 1, 0
    seen = {}
    while (shift, head) not in seen:
        if len(seen) >= 200_000:
            raise exact.SearchLimit("Kempner nonzero-head cycle exceeds 200000 states")
        seen[shift, head] = len(seen)
        head = (head + pow(base, -shift, p)) % p
        if head == 0:
            raise ValueError("the Kempner head orbit reaches zero modulo the prime")
        shift = clock * shift % (p - 1)
    kappa = general.valuation(p - 1, base)
    orders = []
    for u in powers:
        radix, order = base**u, kappa // u
        orders.append(dict(power=u, radix=radix, exact_normality_order=order, units_per_word=phi // radix**order,
                           next_width_indivisibility=phi % radix**(order + 1)))
    witness = dict(denominator=m * p**a, prime_power_totient=phi, primitive_lift_residue=lift,
                   distinct_states=len(seen), cycle_entry=seen[shift, head], repeated_state=[shift, head],
                   radix_orders=orders)
    return result(spec, "general-discovery", witness,
                  ["primitive radix rotations", "cofactor congruences", "complete nonzero head orbit"],
                  paper=True, status="asymptotic_result_certified", scope_kind="asymptotic_limit",
                  conclusions=["exact normality order in every certified radix"])


def taylor_transition_recurrence(spec):
    exact.fields(spec, "start stop order")
    start, stop = number(spec, "start", 2, 2049, 2), number(spec, "stop", 2, 2049, 128)
    order = number(spec, "order", 1, 5, 1)
    if stop < start:
        raise ValueError("stop must be at or after start")
    moments = moments_through(order)
    prefixes = taylor_prefixes(stop + 72)
    lo = prefixes[-1]
    hi = lo + F(1, len(prefixes) << (len(prefixes) - 1))
    previous, numerator, denominator = 1, 0, 1
    rows = []
    for j in range(2, stop + 1):
        k = j.bit_length() - 1
        m = j - k
        if m == previous:
            numerator = 2 * numerator % denominator
        else:
            odd = odd_part(m)
            next_denominator = lcm(denominator, odd)
            numerator = (2 * (next_denominator // denominator) * numerator
                         + ((next_denominator // odd) << (k - valuation(m, 2)))) % next_denominator
            denominator = next_denominator
        previous = m
        if j < start:
            continue
        state = F(numerator, denominator)
        scaled_prefix = prefixes[m] * (1 << j)
        tail_lo, tail_hi = taylor_tail_box(j, order, moments)
        if (denominator % 2 != 1 or state != frac(scaled_prefix) or
                not tail_lo <= lo * (1 << j) - scaled_prefix <= hi * (1 << j) - scaled_prefix <= tail_hi):
            raise ArithmeticError("independent Taylor bounds failed to verify the recurrence")
        phase = [state + tail_lo, state + tail_hi]
        certified = in_transition_box(*phase)
        lower, upper = floor(lo * (4 << j)), floor(hi * (4 << j))
        independent = lower % 4 in (1, 2) if lower == upper else None
        if certified and independent is False:
            raise ArithmeticError("independent Taylor enclosure disagrees with the transition box")
        rows.append(dict(shift=j, cutoff=m, numerator=numerator, odd_denominator=denominator,
                         phase_enclosure=phase, certified_transition=certified, independent_transition=independent))
    witness = dict(moments=moments, rows=rows, certified_shifts=[r["shift"] for r in rows if r["certified_transition"]],
                   independently_enclosed_transitions=sum(r["independent_transition"] is True for r in rows),
                   positive_lower_density="Open", strict_upper_discrepancy="Open")
    return result(spec, "classical-intrinsic", witness,
                  ["odd-denominator Taylor recurrence", "exact signed tail enclosure"], canonical_target="BC-09",
                  conditions=["exact_classical_target_identity", "valid_actual_precision", "useful_observation_window"],
                  conclusions=["certified binary transitions on the tested shifts"],
                  missing=["positive lower density of certified transitions", "D^+(ln 2; 2) < 1"],
                  scope_kind="finite_measurement")
