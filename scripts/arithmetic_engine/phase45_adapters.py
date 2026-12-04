"""Bounded exact checkers for the Phase 45 research grids."""

from collections import Counter
from fractions import Fraction as F
from itertools import groupby, islice, product
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm, prod

import phase44_wildcard_sol as geometry
import representation_synthesis as exact
from phase45_ab_wrap_recurrence_sol import binary_moment_bounds, odd_schedule, prefix, tail_bounds

from .log_nullspace import named_system
from .phase44 import number


def result(parameters, witness, verified, conclusions, *, missing=(), theorems=(),
           problems=(), paper=False, evidence=None, note, **fields):
    return dict(parameters=parameters, witness=witness, verified_hypotheses=verified,
                supported_conclusions=conclusions, missing_hypotheses=list(missing),
                theorem_ids=list(theorems), open_problem_ids=list(problems),
                proof_locator=f"notes/phase45/{note}.md",
                mathematical_evidence=evidence or ("Paper proof" if paper else "Finite certificate"),
                status="asymptotic_result_certified" if paper else "exact_finite_arithmetic_result", **fields)


def bounded_rational(value, height):
    value = exact.rational(value)
    if max(abs(value.numerator), value.denominator) > height:
        raise ValueError(f"rational height must be at most {height}")
    return value


def words(digits, radix, width, starts):
    """Histogram with one count per overlapping start in the supplied digit array."""
    value = 0
    modulus = radix ** (width - 1)
    for digit in digits[:width - 1]:
        value = value * radix + digit
    counts = Counter()
    for digit in digits[width - 1:width - 1 + starts]:
        value = value % modulus * radix + digit
        counts[value] += 1
    return dict(counts)


def shifted_word_polytopes(base, degree, word, shifts, phase):
    """Form the strip lifts in GF-341 with a rational progression offset."""
    box = []
    for i, digit in enumerate(word[:degree]):
        row = geometry.newton_row(degree, i)
        box.extend(((row, (F(digit + 1, base), 0)),
                    (tuple(-a for a in row), (F(-digit, base), 0))))
    lifts = []
    for j, shift in enumerate(shifts, degree):
        row = geometry.newton_row(degree, j)
        opposite = tuple(-a for a in row)
        slope = comb(j, degree) * factorial(degree)
        left, right = F(word[j], base), F(word[j] + 1, base)
        lo = shift + sum(a * F(digit + (a < 0), base) for a, digit in zip(row, word))
        hi = shift + sum(a * F(digit + (a > 0), base) for a, digit in zip(row, word))
        lifts.append([((row, (k + right - shift, -slope)),
                       (opposite, (shift - k - left, slope)))
                      for k in range(floor(lo + slope * phase.lo), ceil(hi + slope * phase.hi))
                      if phase.above(F(k + left - hi, slope))
                      and not phase.above(F(k + right - lo, slope))])
    return box, lifts


def polynomial_order(spec):
    exact.fields(spec, "base coefficients irrational max_order", required="base coefficients")
    base = number(spec, "base", 2, 16)
    cap = number(spec, "max_order", 0, 8, 4)
    coeffs = [bounded_rational(c, 256) for c in exact.array(spec["coefficients"], "coefficients", 1, 7)]
    root = spec.get("irrational")
    degree, phase = 0, None
    if root is not None:
        degree, radicand, divisor = exact.array(root, "degree, radicand and divisor", 3, 3)
        degree = exact.integer(degree, "irrational degree", 1, min(len(coeffs) - 1, 4))
        radicand = exact.integer(radicand, "radicand", 2, 255)
        divisor = exact.integer(divisor, "radical divisor", isqrt(radicand) + 1, 256)
        if isqrt(radicand)**2 == radicand:
            raise ValueError("irrational coefficient requires a nonsquare radicand")
        phase = geometry.Phase([-radicand, 0, divisor**2], F(isqrt(radicand), divisor),
                               F(isqrt(radicand) + 1, divisor))
    period = lcm(*(a.denominator for a in coeffs[degree + 1:]))
    if period > 256:
        raise exact.SearchLimit("phase progression period exceeds 256")
    # Below degree d the Newton residual vanishes. At degree d the rational
    # part contributes binom(j,d) d! c_d, independently of the progression.
    tail = [F(0)] * degree + coeffs[degree:]
    periodic = [] if phase else [floor(base * (geometry.evaluate(coeffs, n) % 1)) for n in range(period)]
    recoded = bool(periodic) and all(d == base - 1 for d in periodic)
    if recoded:
        periodic = [0] * period
    tested, contrast = [], None
    vertex_budget = 80_000
    for width in range(1, cap + 2):
        scale = base**width
        uniform = F(1, scale)
        if phase and width <= degree:
            tested.append(width)
            continue
        if not phase:
            counts = words(periodic * ((period + width - 2) // period + 1), base, width, period)
            # The first absent word, if any, has code no larger than the period.
            failed = next((v for v in range(min(scale, period + 1)) if counts.get(v, 0) * scale != period), None)
            if failed is not None:
                contrast = dict(width=width, word=failed, frequency=F(counts.get(failed, 0), period), uniform=uniform)
                break
        else:
            if scale > 512:
                break
            offsets = Counter()
            for n in range(period):
                head = [geometry.evaluate(tail, n + i) for i in range(degree)]
                offsets[tuple((geometry.evaluate(tail, n + j) - sum(a * y for a, y in
                              zip(geometry.newton_row(degree, j), head))) % 1
                              for j in range(degree, width))] += 1
            for code, word in enumerate(product(range(base), repeat=width)):
                mass = [F(0)] * (degree + 1)
                for shifts, count in offsets.items():
                    box, lifts = shifted_word_polytopes(base, degree, word, shifts, phase)
                    vertex_budget -= 1 + prod(map(len, lifts)) * comb(2 * width, degree)
                    if vertex_budget < 0:
                        raise exact.SearchLimit("phase search exceeds 80000 strip vertex slots")
                    for strips in product(*lifts):
                        inequalities = box + [bound for strip in strips for bound in strip]
                        for i, coefficient in enumerate(geometry.volume_polynomial(inequalities, degree, phase)):
                            mass[i] += F(count, period) * coefficient
                reduced = phase.reduce(mass)
                if reduced != phase.reduce([uniform]):
                    contrast = dict(width=width, word=code, frequency_in_root_basis=reduced, uniform=uniform)
                    break
            if contrast is not None:
                break
        tested.append(width)
    lower = max(tested, default=0)
    return result(dict(base=base, coefficients=list(map(str, coeffs)), irrational=root, max_order=cap),
                  dict(progression_period=period, periodic_digits=periodic, greedy_recoding=recoded,
                       uniform_widths=tested, contrast=contrast),
                  ["cyclic rational phase counts or exact Weyl and interpolation volumes"],
                  [f"uniform overlapping words through order {lower}"] + ([f"biased word at order {lower + 1}"] if contrast else []),
                  missing=[] if contrast else ["a tested nonuniform word at the next order"],
                  theorems=["GF-341"], paper=True, note="w1-hj-phases-chains-sol",
                  **(dict(exact_normality_order=lower, normality_order=lower) if contrast else dict(normality_order_lower=lower)))


def lambert_chain(spec):
    exact.fields(spec, "base chain tail_multiplier width starts", required="base chain")
    base = number(spec, "base", 2, 16)
    chain = [exact.integer(a, "chain period", 2, 8192) for a in exact.array(spec["chain"], "chain", 1, 13)]
    if any(b <= a or b % a for a, b in zip(chain, chain[1:])):
        raise ValueError("chain must be strictly increasing under divisibility")
    tail = number(spec, "tail_multiplier", 2, 16, 2)
    width = number(spec, "width", 1, 12, 3)
    level, length = len(chain), chain[-1]
    if length < level + width + 1 or base**width > 65536 or length * base.bit_length() > 12000:
        raise exact.SearchLimit("chain requires a safe word seed, at most 65536 cells and 12000 radix bits")
    starts = number(spec, "starts", 1, length - width + 1, length - width + 1)
    value = 1
    blocks = [[chain[0], value]]
    for previous, current in zip(chain, chain[1:]):
        value = value * ((base**current - 1) // (base**previous - 1)) + 1
        blocks.append([current, value])
    if value != 1 + sum((base**length - 1) // (base**a - 1) for a in chain[:-1]):
        raise ArithmeticError("reflection block disagrees with the geometric quotient")
    digits = exact_digits(value, base, length)
    counts, word_law = chain_frequency_law(blocks, base, width)
    digit_counts, digit_law = (counts, word_law) if width == 1 else chain_frequency_law(blocks, base, 1)
    eta = F(level + width, length * (tail - 1)) + F(1, length * (tail - 1)**2)
    digit_eta = F(level + 1, length * (tail - 1)) + F(1, length * (tail - 1)**2)
    low = high = F(0)
    total = 0
    cells = base**width
    for word, count in sorted(counts.items()):
        excess = F(total, length) - F(word, cells)
        low = min(low, excess)
        total += count
        excess = F(total, length) - F(word + 1, cells)
        high = max(high, excess)
    if total != length:
        raise ArithmeticError("cyclic word mass disagrees with period")
    grid = high - low
    enclosure = [max(F(0), grid - eta), min(F(1), grid + eta + F(2, cells))]
    discrepancy = "equal extreme discrepancy limits"
    if 0 < enclosure[0] and enclosure[1] < 1:
        discrepancy += " strictly between zero and one"
    return result(dict(base=base, chain=chain, tail_multiplier=tail, width=width, starts=starts),
                  dict(reflection_blocks=blocks, prefix_word_counts=words(digits, base, width, starts),
                       cyclic_word_counts=counts, period_length=length,
                       word_frequency_centers={word: F(count, length) for word, count in counts.items()},
                       word_frequency_error=eta, word_frequency_series=word_law,
                       digit_frequency_centers=[F(digit_counts.get(d, 0), length) for d in range(base)],
                       digit_frequency_error=digit_eta, digit_frequency_series=digit_law, grid_discrepancy=grid,
                       extreme_discrepancy=dict(liminf=enclosure, limsup=enclosure, common_limit=True)),
                  ["strict divisibility of the supplied finite chain", "finite reflection and cyclic edit checks"],
                  ["exact prefix and cyclic word counts"],
                  assumed_hypotheses=[f"each subsequent period is {tail} times the preceding period"],
                  conditional_conclusions=["convergent frequency series with rational error bounds", discrepancy],
                  asymptotic_status="Conditional on the declared geometric continuation",
                  theorems=["GF-342", "GF-343"], evidence="Conditional", note="w1-hj-phases-chains-sol")


def exact_digits(value, base, length):
    digits = []
    for _ in range(length):
        value, digit = divmod(value, base)
        digits.append(digit)
    return digits[::-1]


def chain_frequency_law(blocks, base, width):
    """Replay the exact rational seed and signed edits of the limiting law."""
    seed_level = next(j for j, (size, _) in enumerate(blocks, 1) if size >= j + width + 1)
    counts, previous_size = {}, 1
    seed_counts, edits = {}, []
    for j, (size, block) in enumerate(blocks[seed_level - 1:], seed_level):
        digits = exact_digits(block, base, size)
        histogram = words(digits + digits[:width - 1], base, width, size)
        if j == seed_level:
            seed_counts = histogram
        else:
            multiplier = size // previous_size
            changes = {word: histogram.get(word, 0) - multiplier * counts.get(word, 0)
                       for word in sorted(histogram.keys() | counts.keys())}
            edits.append(dict(period=size, changes={word: delta for word, delta in changes.items() if delta}))
            if sum(changes.values()) or sum(max(0, delta) for delta in changes.values()) > j - 1 + width:
                raise ArithmeticError("cyclic edit exceeds the reflection bound")
        counts, previous_size = histogram, size
    return counts, dict(seed_period=blocks[seed_level - 1][0], seed_counts=seed_counts, edits=edits)


def collective_balance(spec):
    exact.fields(spec, "kind base length width core components", required="core components")
    base = number(spec, "base", 2, 16, 2)
    length = number(spec, "length", 1, 256, 32)
    width = number(spec, "width", 1, 8, 2)
    core = bounded_rational(spec["core"], 65536)
    parts = [bounded_rational(x, 65536) for x in exact.array(spec["components"], "components", 1, 12)]
    scale, combined = base**width, core + sum(parts)
    rows, defects, mass = [], [], 0
    for n in range(length + 1):
        power = base**n
        u = power * core % 1
        v = sum(power * x % 1 for x in parts)
        carry = floor(u + v)
        phase = u + v - carry
        if phase != power * combined % 1:
            raise ArithmeticError("collective phase identity failed")
        defects.append(v - carry)
        if n < length:
            rho = v % 1
            word = floor(scale * phase)
            lifted = (floor(scale * u) + floor(scale * u % 1 + scale * rho)) % scale
            if word != lifted:
                raise ArithmeticError("collective word identity failed")
            mass += floor(base * phase) - floor(base * u)
            rows.append(dict(shift=n, core_phase=u, remainder_phase_sum=v, carry=carry, word=word))
    boundary = defects[0] - defects[-1]
    corrected = (base - 1) * sum(defects[:-1]) + boundary
    if mass != corrected:
        raise ArithmeticError("collective carry mass identity failed")
    return result(dict(kind="collective", base=base, length=length, width=width, core=str(core), components=list(map(str, parts))),
                  dict(rows=rows, digit_mass_difference=mass, corrected_mass=corrected,
                       mean_phase_defect=F(sum(defects[:-1]), length), boundary=boundary),
                  ["exact rational components and greedy carries"], ["finite word transfer and digit mass balance"],
                  note="w1-c-collective-carry-sol")


def arithmetic_balance(spec):
    if not isinstance(spec, dict):
        raise ValueError("balance input must be an object")
    if spec.get("kind") == "collective":
        return collective_balance(spec)
    exact.fields(spec, "kind length width moment lookahead")
    if spec.get("kind", "ln2") != "ln2":
        raise ValueError("balance kind must be ln2 or collective")
    length = number(spec, "length", 2, 256, 32)
    width = number(spec, "width", 2, 8, 2)
    moment = number(spec, "moment", 1, 12, 3)
    lookahead = number(spec, "lookahead", 1, 64, 8)
    end = length + lookahead
    precision = end + width + 2
    reference = prefix(2, 2, 1, precision)
    native = F(0)
    rows = []
    for n in range(1, end + 1):
        native = 2*native + F(1, n)
        head = native % 1
        opposite = ((1 << n) - F(1, n + 1) - native) % 1
        actual = reference >> (precision - n)
        plus = actual - floor(native)
        minus = (1 << n) - actual - 1 - floor((1 << n) - F(1, n + 1) - native)
        if plus not in (0, 1) or minus not in (0, 1) or plus + minus != int(head > 1 - F(1, n + 1)):
            raise ArithmeticError("native wrap flags disagree with the rational mark")
        digit = (reference >> (precision - n - 1)) & 1
        rows.append(dict(shift=n, head=head, opposite_head=opposite, digit=digit, wrap=plus - minus,
                         q=floor(2*head + F(1, n + 1))))
    sample = rows[:length]
    for row, next_row in zip(sample, rows[1:]):
        if row["q"] != row["digit"] + 2*(row["wrap"] == 1) - (next_row["wrap"] == 1):
            raise ArithmeticError("exit carry recurrence failed")
    plus = sum(row["wrap"] == 1 for row in sample)
    minus = sum(row["wrap"] == -1 for row in sample)
    entries = sum(a["wrap"] != 1 and b["wrap"] == 1 for a, b in zip(sample, rows[1:]))
    ones = sum(row["digit"] for row in sample)
    off_ones = sum(row["wrap"] == 0 and row["q"] == 1 for row in sample)
    corrected = sum(row["head"] for row in sample) - plus
    potential = rows[length]["head"] - rows[0]["head"]
    harmonic = sum(F(1, n + 1) for n in range(1, length + 1))
    if ones != off_ones + minus + entries or corrected != sum(row["q"] for row in sample) - plus - harmonic + potential:
        raise ArithmeticError("carry-corrected digit balance failed")

    episodes = []
    for marked, group in groupby(rows, key=lambda row: bool(row["wrap"])):
        episode = list(group)
        start, stop = episode[0]["shift"], episode[-1]["shift"] + 1
        if not marked or start > length:
            continue
        exit_carry = episode[-1]["q"] if stop <= end else None
        sign = episode[0]["wrap"]
        if any(row["wrap"] != sign for row in episode) or (exit_carry is not None and exit_carry != (2 if sign == 1 else 1)):
            raise ArithmeticError("marked episode disagrees with its exit carry")
        episodes.append(dict(start=start, observed_stop=stop, exit_carry=exit_carry, sign=sign,
                             clipped_duration=min(stop, length + 1) - start,
                             duration_bounds=[stop - start, stop - start if exit_carry is not None else None]))
    durations = []
    for digit, group in groupby(rows, key=lambda row: row["digit"]):
        run = list(group)
        start, stop = run[0]["shift"], run[-1]["shift"] + 1
        if start > length:
            break
        if stop > end:
            break
        denom = 1 << (precision - stop)
        phase_low = F(reference % denom, denom)
        phase_high = phase_low + F(1, denom)
        xi_low, xi_high = (phase_low, phase_high) if not digit else (1 - phase_high, 1 - phase_low)
        lower = upper = 0
        clipped = run[:length + 1 - start]
        for row in clipped:
            n = row["shift"]
            tmin, tmax = tail_bounds(n, digit)
            factor = 1 << (stop - n)
            lower += xi_high < tmin * factor
            upper += xi_low < tmax * factor
        occupancy = sum(bool(row["wrap"]) for row in clipped)
        if not lower <= occupancy <= upper:
            raise ArithmeticError("run duration escapes rational tail bounds")
        durations.append(dict(start=start, stop=stop, digit=digit, duration=occupancy, bounds=[lower, upper]))

    guards, guaranteed, possible = [], Counter(), Counter()
    transition_lower = transition_upper = 0
    modulus = 1 << width
    for j, cutoff, numerator, denominator, _ in odd_schedule(2, [(2, 1)], lambda _: 1, length):
        if j < 2:
            continue
        head = F(numerator, denominator)
        lo, hi = binary_moment_bounds(j, cutoff, moment)
        a, b = floor(modulus*(head + lo)), floor(modulus*(head + hi))
        choices = sorted({v % modulus for v in range(a, b + 1)}) if b - a < modulus else list(range(modulus))
        actual = (reference >> (precision - j - width)) % modulus
        if actual not in choices:
            raise ArithmeticError("moment guard misses an independently enclosed word")
        transitions = {v >> (width - 2) in (1, 2) for v in choices}
        transition_lower += transitions == {True}
        transition_upper += True in transitions
        if len(choices) == 1:
            guaranteed.update(choices)
        possible.update(choices)
        guards.append(dict(shift=j, cutoff=cutoff, odd_state=[numerator, denominator], tail=[lo, hi],
                           floor_range=[a, b], actual_word=actual))
    return result(dict(kind="ln2", length=length, width=width, moment=moment, lookahead=lookahead),
                  dict(ones=ones, zeros=length - ones, unmarked_ones=off_ones, positive_entries=entries,
                       positive_wraps=plus, negative_wraps=minus, corrected_mean=F(corrected, length),
                       potential_boundary=potential, episodes=episodes, digit_run_bounds=durations,
                       odd_guards=guards, word_count_lower=dict(guaranteed), word_count_upper=dict(possible),
                       transition_count_bounds=[transition_lower, transition_upper]),
                  ["independent rational logarithm enclosure", "odd-denominator recurrence and moment bounds"],
                  ["finite exact carry-corrected balance and word guards"],
                  missing=["an asymptotic balance estimate for ln 2"], target_constant="BC-09",
                  note="w1-ab-wrap-recurrence-sol")


def stoneham(spec):
    exact.fields(spec, "b c B level width start starts", required="b c B")
    b, c = number(spec, "b", 2, 16), number(spec, "c", 2, 12)
    radix = number(spec, "B", 2, 64)
    level = number(spec, "level", 1, 8, 2)
    width = number(spec, "width", 1, 6, 2)
    exponents = [c**k for k in range(1, level + 3)]
    if exponents[-1] * b.bit_length() > 10000:
        raise exact.SearchLimit("Stoneham lookahead denominator exceeds 10000 radix bits")
    ternary = (b, c, radix) == (2, 3, 3)
    first, next_block = exponents[-3:-1]
    start = number(spec, "start", 0, 2048, first)
    starts = number(spec, "starts", 1, 512, min(512, next_block - first))
    denominators = [c**k * b**m for k, m in enumerate(exponents, 1)]
    numerator, previous = 0, 1
    for denominator in denominators[:level]:
        numerator = 1 + numerator * (denominator // previous)
        previous = denominator
    d, following, after = denominators[-3:]
    if gcd(numerator, d) != 1:
        raise ArithmeticError("Stoneham numerator is not reduced")
    prefix_value = F(numerator, d)
    lookahead_prefix = prefix_value + F(1, following)
    remaining = F(1, after - following)
    # The first omitted term beyond lookahead is positive, and decreases by a
    # strictly decreasing geometric ratio. Use a closed outward enclosure.
    tail_low, tail_high = F(1, following), F(1, following) + remaining
    shift_bits = (start + starts - 1 + width) * radix.bit_length()
    if max(tail_high.numerator.bit_length() + shift_bits, tail_high.denominator.bit_length()) > 12000:
        raise exact.SearchLimit("scaled Stoneham tail enclosure exceeds 12000 bits")
    radix_primes = exact.factor(radix)
    b_primes, c_primes = exact.factor(b), exact.factor(c)
    clearing = max(ceil(F(first*b_primes.get(p, 0) + level*c_primes.get(p, 0), e))
                   for p, e in radix_primes.items())
    residual = prod(p**(first*b_primes.get(p, 0) + level*c_primes.get(p, 0))
                    for p in b_primes.keys() | c_primes.keys() if p not in radix_primes)
    scale = radix**width
    windows, counts, uncertain = [], Counter(), 0
    for n in range(start, start + starts):
        power = radix**(n + width)
        head_floor, head_residue = divmod(power * numerator, d)
        prefix_floor = floor(power * lookahead_prefix)
        upper_floor = floor(power * (prefix_value + tail_high))
        word = prefix_floor % scale if prefix_floor == upper_floor else None
        if word is None:
            uncertain += 1
        else:
            counts[word] += 1
        windows.append(dict(shift=n, residue=F(head_residue, d),
                            scaled_tail=[power * tail_low, power * tail_high],
                            exit_carry_bounds=[prefix_floor - head_floor, upper_floor - head_floor], word=word))

    support_b = b_primes.keys() <= radix_primes.keys()
    full = support_b and c_primes.keys() <= radix_primes.keys()
    law = None
    if support_b:
        rate = max(F(e, radix_primes[p]) for p, e in b_primes.items())
        # Compare rational multiples of logarithms by integer exponentiation.
        if radix**rate.numerator < b**(c * rate.denominator):
            simple = full and radix**(radix * rate.numerator) < b**((radix*c - c + 1) * rate.denominator)
            scale_exponent = 1024
            target = b**scale_exponent
            left, right = 0, scale_exponent * b.bit_length()
            while right - left > 1:
                middle = (right + left) // 2
                if radix**middle <= target:
                    left = middle
                else:
                    right = middle
            theta = F(left, scale_exponent)
            rho = max(F(0), F(c*theta - rate, (c - 1) * rate))
            sigma = max(F(0), F(c*theta - rate, (c - 1) * theta))
            law = dict(full_clearance=full, clearance_rate=rate,
                       logarithm_lower=theta, nonnormal=full, simple_nonnormal=simple, strict_upper_discrepancy=not full,
                       discrepancy_liminf_lower=rho if full else None,
                       discrepancy_limsup_lower=sigma if full else None,
                       discrepancy_limsup_upper=None if full else 1 - rho)
    grid = None
    if ternary:
        q = 1 << first
        def grid_prefix(endpoint):
            return sum(max(0, ceil(F(endpoint*q - r, 8))) for r in (1, 3))

        grid = [grid_prefix(F(w + 1, scale)) - grid_prefix(F(w, scale)) for w in range(scale)]
        if numerator % 8 != 1 or sum(grid) != q // 4:
            raise ArithmeticError("ternary two-grid cycle failed")
    missing = [] if law and law["nonnormal"] else ["a nonnormality or equidistribution theorem in the observation radix"]
    conclusions = ["finite numerator, tail, carry and word windows"]
    if law:
        conclusions.append("nonnormal observation radix from zero windows" if law["nonnormal"]
                           else "strict upper discrepancy from incomplete clearance")
    if law and law["simple_nonnormal"]:
        conclusions.append("simple nonnormality in the observation radix")
    problems = ["EOP-01", "EOP-02"] if ternary else ["EOP-02"] if gcd(b, c) == 1 else []
    return result(dict(b=b, c=c, B=radix, level=level, width=width, start=start, starts=starts),
                  dict(numerator=numerator, denominator=d, earliest_clearance=clearing, residual_denominator=residual,
                       tail_enclosure=[tail_low, tail_high], windows=windows, word_counts=dict(counts),
                       unresolved_starts=uncertain, ternary_complete_cycle_counts=grid,
                       conventional_block=[first, next_block], entire_conventional_block_certified=(
                           start == first and start + starts == next_block and not uncertain), asymptotic_witness=law),
                  ["integer numerator recurrence and decreasing tail ratios", "exact radix valuation comparisons"],
                  conclusions, missing=missing, problems=problems, paper=law is not None, note="w1-o1-open-problems-sol")


def factorial_reciprocals(spec):
    exact.fields(spec, "start terms count schedule", required="terms")
    start = number(spec, "start", 2, 32, 2)
    count = number(spec, "count", 2, 32, 8)
    schedule = spec.get("schedule", "dense")
    if schedule not in ("dense", "squared"):
        raise ValueError("factorial schedule must be dense or squared")
    terms = []
    for row in exact.array(spec["terms"], "periodic factorial coefficients and shifts", 1, 8):
        c, a = exact.array(row, "coefficient and shift", 2, 2)
        terms.append([exact.integer(c, "coefficient", 1, 16), exact.integer(a, "shift", -16, 16)])
    indices = []
    n = start
    for i in range(max(count, len(terms))):
        if i < count:
            if n > 256:
                raise exact.SearchLimit("factorial cutoff exceeds 256")
            indices.append(n)
        if i < len(terms) and factorial(min(n, 5)) + terms[i][1] <= 0:
            raise ValueError("all denominators must be positive on the declared schedule")
        n = n + 1 if schedule == "dense" else n*n

    prefixes, value = [], F(0)
    for i, n in enumerate(indices):
        coefficient, shift = terms[i % len(terms)]
        raw_denom = factorial(n) + shift
        value += F(coefficient, raw_denom)
        previous_denom = prefixes[-1][2].denominator if prefixes else 1
        prefixes.append((n, raw_denom, value, F(value.denominator, previous_denom)))
    cutoff = indices[-1]
    next_index = cutoff + 1 if schedule == "dense" else cutoff**2
    # Positive tail bounded by the dense series from the next occupied index.
    # For the squared schedule cap only the bound's factorial, never the series.
    first_bound = min(next_index, 257)
    cmax = max(c for c, _ in terms)
    max_shift = max(abs(a) for _, a in terms)
    first_factorial = factorial(first_bound)
    tail_upper = F(cmax * (first_bound + 1), first_bound * (first_factorial - max_shift))
    cnext, anext = terms[count % len(terms)]
    tail_lower = F(cnext, first_factorial + anext) if next_index == first_bound else F(0)
    upper, lower = value + tail_upper, value + tail_lower
    initial_scale = factorial(start - 1)
    lo, hi = floor(initial_scale*lower), floor(initial_scale*upper)
    windows, previous_floor, excluded = [], lo if lo == hi else None, 0
    sparse = schedule == "squared"
    minus_one = all(c == 1 and a == -1 for c, a in terms)
    e_tail = F(0)
    for n in range(start, cutoff + 1):
        q = factorial(n)
        head = next(total for index, _, total, _ in reversed(prefixes) if index <= n)
        head_floor = floor(q*head)
        lo, hi = floor(q*lower), floor(q*upper)
        current = lo if lo == hi else None
        digit = current - n * previous_floor if current is not None and previous_floor is not None else None
        if digit is not None and not 0 <= digit < n:
            raise ArithmeticError("factorial digit escaped its radix")
        if lo == hi:
            excluded = n
        windows.append(dict(index=n, prefix_floor=head_floor, carry_bounds=[lo - head_floor, hi - head_floor],
                            digit=digit, absorbing_prefix=q % head.denominator == 0))
        previous_floor = current
    if minus_one and not sparse:
        # The rationality corridor for the native #68 heads uses the e-tail
        # rather than the unknown tail of the perturbed sum.
        e_error = F(cutoff + 2, (cutoff + 1) * factorial(cutoff + 1))
        for (n, _, head, _), row in zip(reversed(prefixes), reversed(windows)):
            q = factorial(n)
            residual = 1 - (q*head % 1) - q*e_tail
            error = F(2, q * ((n + 1)**2 - 1))
            interval = [residual - q*e_error, residual]
            row["rationality_corridor_test"] = dict(residual_interval=interval, necessary_interval=[0, error],
                                                    excluded=interval[1] <= 0 or interval[0] > error)
            e_tail += F(1, q)
    unit_coefficients = all(c == 1 for c, _ in terms)
    decode_at = None
    if unit_coefficients and not sparse:
        for n in range(start, cutoff + 1):
            q = factorial(n)
            if q >= 2*max_shift:
                error = F(2*max_shift**2, q) + F(2*max_shift, (n + 1)**2 - 1)
                if error < F(1, 2):
                    decode_at = dict(index=n, worst_rounding_error=error)
                    break
    protected = []
    if minus_one and not sparse:
        for p in range(3, cutoff + 1, 2):
            if exact.factor(p) != {p: 1}:
                continue
            active = [(n, d) for n, d, _, _ in prefixes if n < p and d % p == 0]
            if active:
                active_sum = sum(F(1, d) for _, d in active)
                protected.append(dict(prime=p, active_indices=[n for n, _ in active],
                                      active_sum=active_sum, pole_remains=active_sum.denominator % p == 0))
    problems = []
    if unit_coefficients and all(a != 0 for _, a in terms):
        problems.append("EOP-04")
    if minus_one:
            problems.append("EOP-03")
    approximation_power = max((m for m in range(1, 17) if tail_upper * value.denominator**m < 1), default=0)
    return result(dict(start=start, terms=terms, count=count, schedule=schedule),
                  dict(prefixes=prefixes, indexed_windows=windows, tail_enclosure=[tail_lower, tail_upper],
                       excluded_denominators_through=excluded, approximation_power_lower=approximation_power,
                       sparse_liouville_criterion=sparse, perturbation_decoder=decode_at, finite_prime_supply=protected),
                  ["bounded periodic coefficients and shifts", "positive terms and factorial ratio tail bound"],
                  ["finite factorial-base carry and reduced denominator windows"] +
                  (["the squared-index subseries is Liouville"] if sparse else []),
                  missing=[] if sparse else ["infinitely many exclusions or an eventual rationality corridor"],
                  problems=problems, paper=sparse, note="w1-o1-open-problems-sol")


def bounded_log_target(target):
    if isinstance(target, str) and target.startswith("ln "):
        target = [[target[3:], 1]]
    if isinstance(target, dict):
        for prime, weight in target.items():
            bounded_rational(prime, 256)
            bounded_rational(weight, 10**70)
    else:
        for row in exact.array(target, "weighted logarithms", 0, 16):
            argument, weight = exact.array(row, "argument and weight", 2, 2)
            bounded_rational(argument, 256)
            bounded_rational(weight, 4096)
    return exact.exponent_vector(target)


def log_nullspace(spec):
    exact.fields(spec, "nodes target moment slopes zero_bands free_values min_active height visits cutoff",
                 required="nodes target")
    nodes = [bounded_rational(x, 128) for x in exact.array(spec["nodes"], "structured support", 9, 12)]
    size = len(nodes)
    if any(not 0 < abs(x) < 1 for x in nodes) or len(set(nodes)) != size:
        raise ValueError("log nodes must be distinct with 0 < |x| < 1")
    target = bounded_log_target(spec["target"])
    slopes = [bounded_rational(x, 16) for x in exact.array(spec.get("slopes", [1]*size), "slopes", size, size)]
    bands = sorted(set(bounded_rational(x, 64) for x in exact.array(spec.get("zero_bands", []), "bands", 0, 4)))
    if any(s <= 0 for s in slopes) or any(t <= 0 for t in bands) or any(s//t > 32 for s in slopes for t in bands):
        raise ValueError("slopes and bands must be positive and band cutoffs at most 32")
    grid = sorted(set(bounded_rational(x, 16) for x in exact.array(spec.get("free_values", [-1, 0, 1]), "free values", 1, 8)))
    moment = number(spec, "moment", 0, 8, 0)
    minimum = number(spec, "min_active", 1, size, 9)
    height = number(spec, "height", 1, 65536, 4096)
    visits = number(spec, "visits", 1, 16384, 4096)
    cutoff = number(spec, "cutoff", 1, 32, 8)
    parameters = dict(nodes=list(map(str, nodes)), target={str(p): str(a) for p, a in target.items()},
                      moment=moment, slopes=list(map(str, slopes)), zero_bands=list(map(str, bands)),
                      free_values=list(map(str, grid)), min_active=minimum, height=height, visits=visits, cutoff=cutoff)
    names, rows = named_system(parameters)
    matrix, pivots = exact.reduced_rows(rows, size)
    free = sorted(set(range(size)) - set(pivots))
    particular = [F(0)] * size
    for i, col in enumerate(pivots):
        particular[col] = matrix[i][-1]
    kernel = []
    for j in free:
        vector = [F(int(i == j)) for i in range(size)]
        for i, col in enumerate(pivots):
            vector[col] = -matrix[i][j]
        kernel.append(vector)
    if any(sum(a*x for a, x in zip(row, vector)) for row in rows for vector in kernel):
        raise ArithmeticError("exact nullspace basis does not annihilate the system")
    consistent = not any(row[-1] for row in matrix[len(pivots):])
    total = len(grid)**len(free) if consistent else 0
    # Truncation has a fixed lexicographic order, and the retained objective is exact.
    cutoffs = [floor(s * cutoff) for s in slopes]
    if max(cutoffs) > 64:
        raise exact.SearchLimit("scheduled Taylor cutoff exceeds 64 terms per node")
    errors = [F(abs(x)**(k + 1), (k + 1) * (1 - abs(x))) for x, k in zip(nodes, cutoffs)]
    best, weights, feasible = None, None, 0
    if consistent:
        for assignment in islice(product(grid, repeat=len(free)), visits):
            candidate = [p + sum(a*y for a, y in zip(assignment, column))
                         for p, column in zip(particular, zip(*kernel))] if kernel else particular
            active = sum(bool(x) for x in candidate)
            if active < minimum or any(max(abs(x.numerator), x.denominator) > height for x in candidate):
                continue
            feasible += 1
            error = sum(abs(x)*e for x, e in zip(candidate, errors))
            objective = (error, active, tuple(candidate))
            if best is None or objective < best:
                weights, best = candidate, objective
    taylor = None
    if weights is not None:
        if any(sum(a*x for a, x in zip(row, weights)) != row[-1] for row in rows):
            raise ArithmeticError("weighted logarithm violates a system constraint")
        taylor = sum(a * exact.logarithm_prefix(x, k) for a, x, k in zip(weights, nodes, cutoffs))
    missing = [] if weights is not None else ["a feasible weighted combination within the visited grid"]
    if visits < total:
        missing.append("the unvisited suffix of the bounded coefficient grid")
    return result(parameters, dict(row_names=names, rank=len(pivots), free_columns=free, nullspace=kernel,
                                   consistent=consistent, particular=particular if consistent else None,
                                   grid_size=total, assignments_visited=min(visits, total), feasible=feasible,
                                   exhaustive=total <= visits, coefficients=weights, scheduled_cutoffs=cutoffs,
                                   taylor_prefix=taylor, absolute_error_upper=best[0] if best else None),
                  ["exact prime-valuation, moment and zero-band equations", "rational nullspace replay"],
                  ["bounded sparse support search and rational Taylor error score"], missing=missing,
                  note="w2-s-search-adapters-sol")


PHASE45_ADAPTERS = {
    "phase45-polynomial-order": (polynomial_order, "Polynomial-phase orders and contrast words"),
    "phase45-lambert-chain": (lambert_chain, "Divisibility-chain Lambert laws"),
    "phase45-arithmetic-balance": (arithmetic_balance, "Carry balance and odd-denominator guards"),
    "phase45-stoneham": (stoneham, "Cross-radix Stoneham carry windows"),
    "phase45-factorial": (factorial_reciprocals, "Shifted factorial reciprocal sums"),
    "phase45-log-nullspace": (log_nullspace, "Nine- to twelve-node weighted logarithms"),
}
