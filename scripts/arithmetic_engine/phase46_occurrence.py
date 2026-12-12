"""Bounded exact occurrence predicates and replayable paper-proof interfaces."""

from collections import Counter
from fractions import Fraction
from math import gcd, lcm
import re

from phase46_a_digit_recurrence_sol import floor_range
from phase46_de_log_order_sol import cyclic_counts, value_of, word_of
from phase46_wildcard_sol import grid_cycles, word_index
from representation_synthesis import array, fields, integer, rational, unit


COMMON = "open_problem"
INPUT_FIELDS = {
    "phase46-digit-word-hit": ("base word box start stop stride phase cube_offset", "base word"),
    "phase46-stationary-lp": ("base word width equalities inequalities alpha beta primal justification",
                             "base word width alpha beta primal"),
    "phase46-coverage-transfer": ("base word prefix windows coverage model_frequency justification",
                                  "base word prefix windows"),
    "phase46-order-lift": ("base multiplier length numerator source_order destination_order width phase prices phase_prices",
                           "base multiplier"),
    "phase46-missing-digit-model": ("base word period alphabet block_length", "base word period"),
}
FINITE_PROFILES = {
    "phase46-digit-word-hit": ("finite_occurrence", "finite_lower_count"),
    "phase46-coverage-transfer": ("finite_occurrence", "finite_lower_count", "finite_lower_frequency"),
}
FINITE_OBJECTIVES = frozenset(objective for objectives in FINITE_PROFILES.values() for objective in objectives)
OBJECTIVES = FINITE_OBJECTIVES | {
    "infinite_occurrence", "lower_count", "positive_lower_frequency", "strict_discrepancy",
    "first_order_normality", "higher_order_normality", "nonnormality",
}
NOTES = "notes/phase46/"
RECURRENCE = NOTES + "w1-a-digit-recurrence-sol.md"
TRANSFER = NOTES + "w1-bc-stoneham-transfer-sol.md"
ORDER = NOTES + "w1-de-log-order-sol.md"
CONCENTRATION = NOTES + "w1-wildcard-sol.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digits(value, base, label, maximum):
    return tuple(integer(d, label, 0, base - 1) for d in array(value, label, 1, maximum))


def parameters(adapter, spec):
    allowed, required = INPUT_FIELDS[adapter]
    fields(spec, allowed + " " + COMMON, required=required)
    if "open_problem" in spec:
        problem = spec["open_problem"]
        require(isinstance(problem, str) and re.fullmatch(r"EOP-(0[1-9]|1[0-5])", problem),
                "open_problem must be EOP-01 through EOP-15")
    return integer(spec["base"], "base", 2, 36)


def result(spec, radix, proof, witness, objectives, *, word=None, evidence="Finite certificate",
           conclusions=(), missing=(), coverage=None, status=None, **extra):
    return dict(parameters=spec, theorem_ids=[], mathematical_evidence=evidence, proof_locator=proof,
                status=status or ("asymptotic_result_certified" if evidence == "Paper proof"
                                  else "candidate_missing_hypothesis" if evidence == "Conditional"
                                  else "exact_finite_arithmetic_result"),
                witness=witness, missing_hypotheses=list(missing), supported_conclusions=list(conclusions),
                occurrence=dict(radix=radix, target_word=word, objectives=list(objectives), coverage=coverage),
                **extra)


def finite_hits(spec, base, word, stride, phase):
    fields(spec["box"], "lo hi upper_closed", required="lo hi upper_closed", label="box")
    lo, hi = (rational(spec["box"][key]) for key in ("lo", "hi"))
    closed = spec["box"]["upper_closed"]
    require(type(closed) is bool and (lo < hi or lo == hi and closed), "invalid enclosure")
    start = integer(spec.get("start", 0), "start", 0, 2047)
    stop = integer(spec.get("stop", start + 1), "stop", start + 1, 2048)
    starts = range(start + (phase - start) % stride, stop, stride)
    require(1 <= len(starts) <= 256, "inspect between 1 and 256 starts")
    width, code = len(word), value_of(word, base)
    modulus = base**width
    rows = []
    for j in starts:
        first, last = floor_range((lo, hi, closed), base**(j + width))
        hit = first + (code - first) % modulus
        state = "missed" if hit > last else "hit" if first == last else "unresolved_boundary"
        rows.append(dict(start=j, status=state))
    counts = Counter(row["status"] for row in rows)
    lower, upper = counts["hit"], len(rows) - counts["missed"]
    # The finest floor projects onto every shallower floor, including negative values.
    deepest = starts[-1]
    first, last = floor_range((lo, hi, closed), base**(deepest + width))
    if last - first < 4096:
        scales = [base**(deepest - j) for j in starts]
        possible = [sum(value // scale % modulus == code for scale in scales)
                    for value in range(first, last + 1)]
        lower, upper = min(possible), max(possible)
    witness = dict(start=start, stop=stop, stride=stride, phase=phase, starts=rows,
                   count_lower=lower, count_upper=upper)
    return result(spec, base, RECURRENCE + "#a2-exact-sparse-hitting-and-reproduction", witness,
                  FINITE_PROFILES["phase46-digit-word-hit"], word=word,
                  conclusions=("finite count bounds for any real in the submitted enclosure",))


def cube_returns(spec, base, word, stride, phase):
    require(not {"box", "start", "stop"} & spec.keys(), "cube schedule takes no finite enclosure")
    h = integer(spec["cube_offset"], "cube_offset", 0, 64)
    width = len(word)
    cell = base**h
    modulus = cell * base**width
    step = 4 * stride
    divisor = gcd(step, modulus)
    left = value_of(word, base) * cell
    # Pick an alignment class whose signed Euler coefficient visits the target cell.
    for c in range(2 * stride):
        if (c * (c + 1) // 2 - h - width) % stride != phase:
            continue
        coefficient = 2 * c if c % 2 == 0 else -(2 * c + 1)
        sign = (-1)**c
        residue = left + (coefficient - left) % divisor
        if residue >= left + cell:
            continue
        period = modulus // divisor
        index = ((residue - coefficient) // divisor * pow(sign * step // divisor, -1, period)) % period
        first = c + 2 * stride * index
        level_step = 2 * stride * period
        minimum = max(4, h + width)
        first += max(0, (minimum - first + level_step - 1) // level_step) * level_step
        witness = dict(first_level=first, level_step=level_step, offset=h,
                       start_rule="n*(n+1)//2 - offset - word_length", stride=stride, phase=phase)
        return result(spec, base, RECURRENCE + "#a6-quantitative-occurrence", witness,
                      ("infinite_occurrence", "lower_count"), word=word, evidence="Paper proof",
                      canonical_target=f"Euler product cube in base {base}",
                      conclusions=("infinitely many occurrences", "all-prefix count at least the number of scheduled starts below N"))
    return result(spec, base, RECURRENCE + "#a6-quantitative-occurrence", dict(offset=h),
                  ("infinite_occurrence", "lower_count"), word=word, evidence="Conditional",
                  missing=("a successful alignment class and offset for the return construction",))


def digit_word_hit(spec):
    base = parameters("phase46-digit-word-hit", spec)
    word = digits(spec["word"], base, "word", 32)
    stride = integer(spec.get("stride", 1), "stride", 1, 256)
    phase = integer(spec.get("phase", 0), "phase", 0, stride - 1)
    if "cube_offset" in spec:
        return cube_returns(spec, base, word, stride, phase)
    require("box" in spec, "provide a finite enclosure or a cube_offset")
    return finite_hits(spec, base, word, stride, phase)


def vector(value, size):
    return tuple(map(rational, array(value, "vector", size, size)))


def rows(value, size):
    return [(vector(row, size), rational(rhs)) for row, rhs in
            (array(entry, "constraint", 2, 2) for entry in array(value, "constraints", 0, 32))]


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), Fraction(0))


def justification(spec):
    text = spec.get("justification")
    require(isinstance(text, str) and 1 <= len(text.strip()) <= 1024, "supply a hypothesis or proof locator")
    return text


def stationary_lp(spec):
    base = parameters("phase46-stationary-lp", spec)
    word = digits(spec["word"], base, "word", 8)
    width = integer(spec["width"], "width", len(word), 8)
    size = base**width
    require(size <= 256, "stationary LP has at most 256 variables")
    vertices = size // base
    equalities = [((1,) * size, 1)]
    if width > 1:
        equalities.extend((tuple(int(i // base == v) - int(i % vertices == v) for i in range(size)), 0)
                          for v in range(vertices))
    extra_equalities = rows(spec.get("equalities", []), size)
    inequalities = rows(spec.get("inequalities", []), size)
    equalities.extend(extra_equalities)
    alpha, beta = vector(spec["alpha"], len(equalities)), vector(spec["beta"], len(inequalities))
    primal = vector(spec["primal"], size)
    require(all(x >= 0 for x in (*primal, *beta)), "primal masses and inequality prices must be nonnegative")
    require(all(dot(row, primal) == rhs for row, rhs in equalities), "infeasible primal equalities")
    require(all(dot(row, primal) >= rhs for row, rhs in inequalities), "infeasible primal inequalities")
    constraints = equalities + inequalities
    dual = alpha + beta
    objective = tuple(int(i // base**(width - len(word)) == value_of(word, base)) for i in range(size))
    require(all(dot(dual, [row[i] for row, _ in constraints]) <= g for i, g in enumerate(objective)),
            "dual does not bound every objective coordinate")
    margin = dot(dual, [rhs for _, rhs in constraints])
    require(margin > 0, "dual does not separate the zero-frequency face")
    # Without additional rows a stationary constant sequence avoiding the word
    # is feasible, so no valid dual can reach this positive-margin branch.
    missing = [f"all actual cluster points satisfy the submitted additional rows ({justification(spec)})"]
    witness = dict(variables=size, automatic_equalities=len(equalities) - len(extra_equalities),
                   lower_frequency=margin, feasible_objective=dot(objective, primal))
    return result(spec, base, RECURRENCE + "#a4-stationary-polytopes-and-rational-dual-proofs", witness,
                  ("positive_lower_frequency", "lower_count", "infinite_occurrence"), word=word, margin=margin,
                  evidence="Conditional", missing=missing,
                  conclusions=("positive lower frequency under the stationary constraints",))


def coverage_transfer(spec):
    base = parameters("phase46-coverage-transfer", spec)
    word = digits(spec["word"], base, "word", 32)
    width = len(word)
    prefix = integer(spec["prefix"], "prefix", 1, 16_384)
    known = {}
    interior = set()
    covered = set()
    for window in array(spec["windows"], "windows", 1, 128):
        fields(window, "start digits uncertain", required="start digits", label="window")
        start = integer(window["start"], "window start", 0, prefix - 1)
        model = digits(window["digits"], base, "model digits", 4096)
        stop = start + len(model)
        locations = set(range(start, stop))
        require(not covered & locations, "digit windows must be disjoint")
        covered.update(locations)
        uncertain = {integer(i, "uncertain digit offset", 0, len(model) - 1)
                     for i in array(window.get("uncertain", []), "uncertain offsets", 0, len(model))}
        known.update((start + i, d) for i, d in enumerate(model) if i not in uncertain)
        interior.update(range(start, min(prefix, stop - width + 1)))
    seam = {j for j in covered if j < prefix} - interior
    guaranteed, ruled_out, checked_seams = 0, 0, 0
    for j in interior | seam:
        letters = tuple(known.get(j + i) for i in range(width))
        if None not in letters:
            checked_seams += j in seam
        if letters == word:
            guaranteed += 1
        elif any(d is not None and d != w for d, w in zip(letters, word)):
            ruled_out += 1
    usable = sum(all(j + i in known for i in range(width)) for j in interior | seam)
    witness = dict(prefix=prefix, raw_covered_starts=len(interior) + len(seam),
                   interior_starts=len(interior), seam_starts=len(seam), stitched_seam_starts=checked_seams,
                   uncovered_starts=prefix - len(interior) - len(seam), certified_starts=usable,
                   count_lower=guaranteed, count_upper=prefix - ruled_out, finite_coverage=Fraction(usable, prefix))
    proof = TRANSFER + "#1-transfer-on-clipped-windows-b1"
    if not {"coverage", "model_frequency", "justification"} & spec.keys():
        witness["finite_lower_frequency"] = Fraction(guaranteed, prefix)
        return result(spec, base, proof, witness, FINITE_PROFILES["phase46-coverage-transfer"],
                      word=word, coverage=Fraction(usable, prefix),
                      conclusions=("finite count and frequency bounds for completions of the certified digits",))
    require("coverage" in spec, "conditional transfer requires coverage")
    rho = unit(spec["coverage"])
    frequency = unit(spec.get("model_frequency", Fraction(1, base**width)))
    witness["conditional_lower_frequency"] = rho * frequency
    missing = (
        f"all-prefix usable-start lower coverage at least {rho} after clipping ({justification(spec)})",
        f"model lower count at least {frequency} times usable starts minus o(N), with o(N) transfer losses",
    )
    objectives = ("lower_count", "positive_lower_frequency", "infinite_occurrence") if rho * frequency else ()
    return result(spec, base, proof, witness, objectives, word=word, coverage=rho,
                  margin=rho * frequency, evidence="Conditional", missing=missing,
                  conclusions=("conditional lower-frequency transfer",))


def exact_period_order(period, base):
    order = 0
    size = base
    while len(period) % size == 0:
        counts = cyclic_counts(period, order + 1)
        if len(counts) != size or len(set(counts.values())) != 1:
            break
        size *= base
        order += 1
    return order


def priced_cycles(base, size, d, sigma, price_input):
    prices = vector(price_input, size)
    require(min(prices) >= 0, "cylinder prices must be nonnegative")
    cycles = grid_cycles(base, d, sigma)
    require(all(sum(prices[word_index(p, size)] for p in cycle) >= len(cycle) for cycle in cycles),
            "cylinder prices underprice a grid cycle")
    cap = sum(prices) / size
    require(cap <= 1, "use a dual price bound at most one")
    return cap, list(map(len, cycles))


def concentration(spec, base, multiplier):
    width = integer(spec.get("width", 1), "width", 1, 8)
    size = base**width
    require(size <= 256, "provide at most 256 prices per fixed phase")
    d, s, a, power = multiplier, 1, 0, 1
    while (factor := gcd(d, base)) > 1:
        d //= factor
        s *= factor
        a += 1
        power *= base
    require(d <= 256, "concentration grid has at most 256 points before splitting the endpoint")
    q = power // s
    all_phases = "phase_prices" in spec
    if all_phases:
        require(not {"phase", "prices"} & spec.keys(), "choose single-phase or all-phase prices")
        price_rows = array(spec["phase_prices"], "phase prices", base - 1, base - 1)
        priced = [(Fraction(k, base - 1), row) for k, row in enumerate(price_rows)]
    else:
        phase = rational(spec.get("phase", 0))
        require(0 <= phase < 1 and (phase * (base - 1)).denominator == 1, "phase must be radix-fixed")
        require("prices" in spec, "provide cylinder prices")
        priced = [(phase, spec["prices"])]
    bounds = []
    horizon = 1
    for phase, prices in priced:
        cap, lengths = priced_cycles(base, size, d, q * phase % 1, prices)
        horizon = lcm(horizon, *lengths)
        bounds.append(dict(phase=phase, cycle_lengths=lengths, concentration_upper=cap,
                           error_coefficient=cap * size))
    require(horizon <= 2048, "concentration horizon exceeds 2048")
    radius = Fraction(1, 4 * q * size * (base - 1) * base**(horizon - 1))
    for bound in bounds:
        bound["boundary_coefficient"] = bound["error_coefficient"] * (a + Fraction(horizon - 1, 2))
    witness = dict(horizon=horizon, clearing_shift=a, radius=radius, phases=bounds)
    conclusions = ["fixed-phase concentration inequality, and a limsup cap on width-normal inputs"]
    objectives = []
    if all_phases:
        cap = max(1 - radius / 2, *(row["concentration_upper"] for row in bounds))
        witness["discrepancy_upper"] = cap
        if cap < 1:
            objectives.append("strict_discrepancy")
            conclusions.append("strict discrepancy limsup upper bound for all width-normal inputs")
    return result(spec, base, CONCENTRATION, witness, objectives, evidence="Paper proof", conclusions=conclusions)


def order_lift(spec):
    base = parameters("phase46-order-lift", spec)
    multiplier = integer(spec["multiplier"], "multiplier", 1, 1_000_000)
    if {"width", "phase", "prices", "phase_prices"} & spec.keys():
        require(not {"length", "numerator", "source_order", "destination_order"} & spec.keys(),
                "choose a concentration certificate or a periodic lift")
        return concentration(spec, base, multiplier)
    require({"length", "numerator", "source_order", "destination_order"} <= spec.keys(),
            "periodic lift requires length, numerator, source_order and destination_order")
    length = integer(spec["length"], "length", 1, 256)
    denominator = base**length - 1
    numerator = integer(spec["numerator"], "numerator", 0, denominator - 1)
    image = multiplier * numerator % denominator
    source_order = exact_period_order(word_of(numerator, base, length), base)
    destination_order = exact_period_order(word_of(image, base, length), base)
    require(integer(spec["source_order"], "source_order", 0, 8) == source_order
            and integer(spec["destination_order"], "destination_order", 1, 8) == destination_order
            and destination_order > source_order, "submitted exact cyclic order lift failed")
    objectives = ["first_order_normality"]
    if destination_order >= 2:
        objectives.append("higher_order_normality")
    witness = dict(source_numerator=numerator, image_numerator=image, denominator=denominator,
                   source_order=source_order, destination_order=destination_order)
    return result(spec, base, ORDER + "#5-arithmetic-order-ladders-e", witness, objectives,
                  evidence="Paper proof", normality_order=destination_order,
                  exact_normality_order=destination_order,
                  conclusions=("exact overlapping orders of the specified rational periods",))


def missing_digit_model(spec):
    base = parameters("phase46-missing-digit-model", spec)
    word = digits(spec["word"], base, "forbidden word", 32)
    period = digits(spec["period"], base, "period", 256)
    alphabet = set(digits(spec.get("alphabet", list(range(base))), base, "alphabet", base))
    require(set(period) <= alphabet and set(period) != {base - 1}, "period must be canonical and use the alphabet")
    require(word not in cyclic_counts(period, len(word)), "period contains the forbidden word")
    length = integer(spec.get("block_length", len(word)), "block length", len(word), 256)
    transitions = []
    for i in range(len(word)):
        edges = []
        for d in sorted(alphabet):
            extended = word[:i] + (d,)
            if extended != word:
                edges.append(max(k for k in range(len(extended) + 1) if extended[len(extended) - k:] == word[:k]))
        transitions.append(edges)
    counts = [1] + [0] * (len(word) - 1)
    for _ in range(length):
        following = [0] * len(word)
        for count, edges in zip(counts, transitions):
            for j in edges:
                following[j] += count
        counts = following
    allowed = sum(counts)
    require(0 < allowed < base**length, "block count must show a strict entropy gap")
    discrepancy = Fraction(1, base**len(word))
    witness = dict(model=Fraction(value_of(period, base), base**len(period) - 1),
                   block_length=length, allowed_blocks=allowed, full_blocks=base**length,
                   entropy_upper_rule="log(allowed_blocks) / block_length", discrepancy_lower=discrepancy)
    if len(alphabet) >= 2 and any(d not in alphabet for d in word):
        low, high = sorted(alphabet)[:2]
        witness["irrational_model"] = dict(background=low, marker=high,
                                           marker_positions="n*(n+1)//2 for n >= 1, positions start at 1")
    return result(spec, base, RECURRENCE + "#a3-restricted-digits-and-arithmetic-obstructions", witness,
                  ("nonnormality", "strict_discrepancy"), word=word, evidence="Paper proof", margin=discrepancy,
                  conclusions=("forbidden-word avoidance on the submitted subshift",
                               "strict entropy upper bound for the subshift",
                               "positive discrepancy lower bound for canonical expansions in the subshift"))


PHASE46_ADAPTERS = {
    "phase46-digit-word-hit": (digit_word_hit, "Guarded word hits and Euler cube return schedules"),
    "phase46-stationary-lp": (stationary_lp, "Stationary word-flow rational dual bounds"),
    "phase46-coverage-transfer": (coverage_transfer, "Clipped and stitched word coverage transfer"),
    "phase46-order-lift": (order_lift, "Cyclic integer lifts and multiplier concentration"),
    "phase46-missing-digit-model": (missing_digit_model, "Forbidden-word subshift countermodels"),
}
