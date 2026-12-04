"""Exact adapters for arithmetic discovery and distribution theorems."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm, prod

import representation_synthesis as toolbox

from .phase44 import order_extension, polynomial_phase, result as phase44_result
from .phase44_balance import arithmetic_balance, finite_family
from .phase44_wave2 import divisibility_chain_reflection, gould_discrepancy, kempner_multiradix_order, taylor_transition_recurrence
from .phase45_adapters import PHASE45_ADAPTERS
from .phase46_occurrence import PHASE46_ADAPTERS
from .log_nullspace import linear_exclusion
from phase43_automata_discrepancy_gemini import (
    PureRadicalElem, classify_euler_poly_ops, rth_power_free_decomp, v_p, waiting_probabilities,
)
from phase43_intrinsic_transfer_sol import (
    FAMILIES, SLOPES, TWELVE, bc24, depth, floor, kernel_enclosure, linear_legendre, log_sample, nodes,
)
from phase43_wildcard_sonnet import R_partial, carry_decomposition, dc_digits, nu, tail_weight, w_list


PHASE42_SCOPE = {
    "log-identity": "Dyadic identities, parity tail constants and prime-band rates",
    "log-pareto": "Interval Pareto comparison of dyadic representations of one target",
    "log-dual": "Full dyadic alphabet or supplied rational equality system",
    "dyadic-packet": "Finite reduced denominators and two-term dyadic criteria",
    "quadratic-word-law": "Algebraic word laws for sums on quadratic clocks",
    "coupled-recoding": "Coupled signed prices, finite packets and tagged constructions",
    "stern-residues": "Stern partial-sum residue densities",
    "kempner-mahler": "Residue cycles, word-frequency extrema and discrepancy polygons",
}


def candidate(spec, reason, **arithmetic):
    return dict(status="candidate_missing_hypothesis", mathematical_evidence="Open",
                parameters=spec, theorem_ids=[], verified_hypotheses=[],
                missing_hypotheses=[reason], **arithmetic)


def exact_order(law, base, width):
    """Find the first failed width, or give a lower bound from the checked widths."""
    for size in range(1, width + 1):
        scale = base**size
        prefix = Counter()
        block = base**(width - size)
        for word, components in law.items():
            for radical, coefficient in components.items():
                prefix[word // block, radical] += coefficient
        nonzero = {key: value for key, value in prefix.items() if value}
        if len(nonzero) != scale or any(radical != 1 or value != F(1, scale)
                                        for (_, radical), value in nonzero.items()):
            return size - 1, size - 1
    return None, width


PHASE43_THEOREMS = {
    "mixed-degree-word-law": ["GF-289"],
    "phi-undilated-order": ["GF-290"],
    "euler-poly-operator": ["GF-272"],
    "increment-doubling": ["GF-297", "GF-298"],
    "legendre-window": ["GF-284"],
    "ln2-transition-menu": ["GF-283"],
    "ln2-twelve-node-endpoint": ["GF-283"],
}
MAX_THETA_HALF_PERIOD = 1_000_000
DEFAULT_THETA_HALF_PERIOD = 200_000


class EvaluationLimit(toolbox.SearchLimit):
    def __init__(self, message, resources):
        super().__init__(message, resources)
        self.required_resources = resources

    def __str__(self):
        return self.args[0]


def phase43_result(adapter, spec, *hypotheses, finite=False, missing=(), scope=None, theorems=None, **witness):
    return dict(status="exact_finite_arithmetic_result" if finite else "asymptotic_result_certified",
                mathematical_evidence="Finite certificate" if finite else "Paper proof",
                parameters=spec, theorem_ids=list(PHASE43_THEOREMS[adapter] if theorems is None else theorems),
                verified_hypotheses=list(hypotheses),
                scope_kind=scope or ("finite_measurement" if finite else "asymptotic_limit"),
                missing_hypotheses=list(missing), **witness)


def phase43_candidate(adapter, spec, reason):
    record = candidate(spec, reason, scope_kind="open")
    record["theorem_ids"] = PHASE43_THEOREMS[adapter]
    return record


def mixed_clock_cycle(streams, base, d, order, degree, radical):
    """Align one leading-coefficient class and close its surviving modular heads."""
    alignments = [rth_power_free_decomp(poly[-1], degree)[0] for poly, _, _ in streams]
    shifts = [s * poly[-2] / (degree * poly[-1]) for s, (poly, _, _) in zip(alignments, streams)]
    alignment = lcm(*(x.denominator for x in alignments + shifts))
    leading = F(radical, alignment**degree)
    rows = []
    period = 1
    cutoff = 1
    for (poly, coefficients, start), s, shift in zip(streams, alignments, shifts):
        step, offset = int(alignment * s), int(alignment * shift)
        transformed = tuple(sum(c * F(comb(j, i) * (-offset)**(j - i), step**j)
                                for j, c in enumerate(poly) if j >= i) for i in range(degree - 1))
        exponent_period = order * lcm(*(c.denominator for c in poly)) if order > 1 else 1
        period = lcm(period, step * lcm(len(coefficients), exponent_period))
        rows.append((step, offset, transformed, poly, coefficients, start))
        cutoff = max(cutoff, step * start + offset)
    for left, right in combinations(rows, 2):
        difference = [a - b for a, b in zip(left[2], right[2])]
        while difference and difference[-1] == 0:
            difference.pop()
        if len(difference) > 1:
            cutoff = max(cutoff, 2 + max(abs(x) for x in difference[:-1]) // abs(difference[-1]))
    cutoff = ((cutoff + period - 1) // period) * period
    stops = [(cutoff - offset + step - 1) // step for step, offset, *_ in rows]
    required = period * len(rows) + sum(stop - row[-1] for stop, row in zip(stops, rows))
    if required > 200_000:
        raise EvaluationLimit("mixed-clock forcing and finite head exceed 200000 rows",
                              dict(required_rows=required, configured_max_rows=200_000))

    # Preserve every initial term, including those of streams which cancel for all later phases.
    head = 0
    for (_, _, _, poly, coefficients, start), stop in zip(rows, stops):
        for n in range(start, stop):
            exponent = int(toolbox.polynomial_value(poly, n))
            head = (head + coefficients[n % len(coefficients)] * pow(base, -(exponent % order), d)) % d

    active = []
    for m in range(cutoff, cutoff + period):
        clusters = defaultdict(list)
        for step, offset, sub, poly, coefficients, _ in rows:
            n, remainder = divmod(m - offset, step)
            if remainder == 0 and (coefficient := coefficients[n % len(coefficients)]):
                clusters[tuple(reversed(sub[1:]))].append((int(toolbox.polynomial_value(poly, n)), coefficient))
        increment = 0
        first_sign = 0
        for _, terms in sorted(clusters.items()):
            last = max(e for e, _ in terms)
            bits = (last - min(e for e, _ in terms)) * base.bit_length()
            if bits > 12_000:
                raise EvaluationLimit("mixed-clock merge offsets exceed the exact coefficient budget",
                                      dict(required_coefficient_bits=bits, configured_max_coefficient_bits=12_000))
            merged = sum(a * base**(last - e) for e, a in terms)
            if merged:
                if not first_sign:
                    first_sign = 1 if merged > 0 else -1
                increment += merged * pow(base, -(last % order), d)
        if first_sign:
            active.append((m - cutoff, increment % d, first_sign))
    if not active:
        return head, None

    repeats = d // gcd(d, sum(increment for _, increment, _ in active))
    if repeats * len(active) > 200_000:
        raise EvaluationLimit("mixed-clock closure exceeds 200000 active rows",
                              dict(required_active_rows=repeats * len(active), configured_max_active_rows=200_000))
    intervals = Counter()
    current = 0
    for _ in range(repeats):
        for i, (position, increment, _) in enumerate(active):
            current = (current + increment) % d
            next_position, _, next_sign = active[(i + 1) % len(active)]
            width = (next_position - position) % period or period
            intervals[width, current, next_sign] += 1
    return head, (leading, repeats * period, intervals)


def mixed_degree_parameters(spec):
    toolbox.fields(spec, "base d width streams finite_head stride offset", required="base d width streams")
    base = toolbox.integer(spec["base"], "base", 2, 64)
    d = toolbox.integer(spec["d"], "denominator", 1, 4096)
    width = toolbox.integer(spec["width"], "word width", 1, 256)
    stride = toolbox.integer(spec.get("stride", 1), "sampling stride", 1)
    offset = toolbox.integer(spec.get("offset", 0), "sampling offset")
    initial = toolbox.integer(spec.get("finite_head", 0), "cleared finite head", -10**30, 10**30)
    streams = []
    for row in toolbox.array(spec["streams"], "mixed-clock streams", 1, 8):
        toolbox.fields(row, "poly coeff n0", required="poly coeff")
        poly = toolbox.rational_vector(toolbox.array(row["poly"], "exponent coefficients", 3, 13))
        while poly and not poly[-1]:
            poly.pop()
        if len(poly) < 3 or poly[-1] <= 0:
            raise ValueError("mixed clock needs degree at least two and a positive leading coefficient")
        start = toolbox.integer(row.get("n0", 1), "initial index")
        coefficients = [toolbox.integer(c, "periodic coefficient", -10**9, 10**9)
                        for c in toolbox.array(row["coeff"], "periodic coefficients", 1, 256)]
        # Integral values at degree + 1 consecutive indices give integral Newton differences.
        if any(toolbox.polynomial_value(poly, n).denominator != 1 for n in range(start, start + len(poly))):
            raise ValueError("mixed clock exponents must be integer-valued")
        streams.append((poly, coefficients, start))
    return base, d, width, stride, offset, initial, streams


def mixed_degree_word_law(spec):
    base, d, width, stride, offset, initial, streams = mixed_degree_parameters(spec)
    if gcd(base, d) != 1:
        return phase43_candidate("mixed-degree-word-law", spec,
                                 "clear denominators and remove radix factors before applying the mixed-clock theorem")
    order = toolbox.radix_order(base, d)
    scale = base**width
    classes = defaultdict(list)
    for poly, coefficients, start in streams:
        if any(max(abs(c.numerator), c.denominator) > 100_000 for c in poly):
            raise toolbox.SearchLimit("mixed-clock exponent coefficients exceed the exact factorization budget")
        degree = len(poly) - 1
        _, radical = rth_power_free_decomp(poly[-1], degree)
        classes[degree, radical].append((poly, coefficients, start))

    groups = defaultdict(list)
    cancelled_head = 0
    for (degree, radical), streams in sorted(classes.items()):
        head, cycle = mixed_clock_cycle(streams, base, d, order, degree, radical)
        initial = (initial + head) % d
        if cycle is None:
            cancelled_head = (cancelled_head + head) % d
        else:
            groups[degree].append(cycle)
    minimum = min(groups, default=None)
    high_heads = {initial: F(1)}
    for degree, cycles in groups.items():
        if degree == minimum:
            continue
        for _, period, intervals in cycles:
            distribution = Counter()
            for (length, head, _), count in intervals.items():
                distribution[head] += F(length * count, period)
            if len(distribution) * len(high_heads) > 2_000_000:
                raise toolbox.SearchLimit("mixed-clock head convolution exceeds 2000000 pairs")
            convolved = Counter()
            for left, p in high_heads.items():
                for right, q in distribution.items():
                    convolved[(left + right) % d] += p * q
            high_heads = convolved

    rotations = order // gcd(stride, order)
    if rotations * d > 2_000_000:
        raise toolbox.SearchLimit("mixed-clock radix rotations exceed 2000000 pairs")
    multiplier = pow(base, stride, d)
    first_multiplier = pow(base, offset, d)
    bins = {}
    frequencies = defaultdict(Counter)

    def deposit(head, weight):
        if head not in bins:
            residue = head * first_multiplier % d
            counts = Counter()
            for _ in range(rotations):
                counts[scale * residue // d] += 1
                residue = residue * multiplier % d
            bins[head] = counts
        for word, count in bins[head].items():
            frequencies[word][1] += weight * F(count, rotations)

    if minimum is None:
        deposit(initial, F(1))
    else:
        cycles = groups[minimum]
        if prod(len(cycle[2]) for cycle in cycles) * len(high_heads) > 100_000:
            raise toolbox.SearchLimit("mixed-clock lowest-degree convolution exceeds 100000 boxes and heads")
        waiting = {}
        oriented = {}
        for box in product(*(intervals.items() for _, _, intervals in cycles)):
            mass = prod(F(length * count, period)
                        for ((length, _, _), count), (_, period, _) in zip(box, cycles))
            head = sum(row[1] for row, _ in box)
            signs = tuple(row[2] for row, _ in box)
            powers = tuple(leading * row[0]**minimum for (row, _), (leading, _, _) in zip(box, cycles))
            for high_head, weight in high_heads.items():
                site = (head + high_head) % d
                if site:
                    deposit(site, mass * weight)
                    continue
                if len(set(signs)) == 1:
                    frequencies[0 if signs[0] > 0 else scale - 1][1] += mass * weight
                    continue
                key = (powers, signs)
                if key not in oriented:
                    if powers not in waiting:
                        if (len(waiting) + 1) * 2**len(cycles) > 100_000:
                            raise toolbox.SearchLimit("mixed-clock waiting integrals exceed the radical arithmetic budget")
                        waiting[powers] = waiting_probabilities(minimum, powers)
                    positive = sum((p for p, sign in zip(waiting[powers], signs) if sign > 0), PureRadicalElem(minimum))
                    oriented[key] = (positive.terms, (PureRadicalElem.from_rational(minimum, 1) - positive).terms)
                for word, terms in zip((0, scale - 1), oriented[key]):
                    for radical, coefficient in terms.items():
                        frequencies[word][radical] += coefficient * mass * weight

    law = {word: terms for word, raw in frequencies.items()
           if (terms := {radical: mass for radical, mass in raw.items() if mass})}
    total = Counter()
    for terms in law.values():
        total.update(terms)
    if {radical: mass for radical, mass in total.items() if mass} != {1: F(1)} or len(law) > d + 1:
        raise ArithmeticError("mixed-clock law failed mass or support verification")
    exact, lower = exact_order(law, base, width)
    return phase43_result("mixed-degree-word-law", spec, "E1.2 coprime polynomial-clock phase transfer and oriented word reading",
                          r_min=minimum, rational_periodic=minimum is None, finite_head_mod_d=initial,
                          cancelled_head_mod_d=cancelled_head,
                          frequencies=law, radix_order=order, sampled_rotations=rotations,
                          clock_scope="all starts" if stride == 1 else "specified start-position progression",
                          exact_word_uniformity_order=exact, word_uniformity_order_lower=lower)


def rotated_word_counts(rows, base, d, order, width):
    """Push weighted, oriented head rows through all rotations of each residue orbit."""
    scale = base**width
    counts = [0] * scale
    counts[0] = order * rows.get((0, 1), 0)
    counts[-1] = order * rows.get((0, -1), 0)
    weights = Counter()
    for (head, _), weight in rows.items():
        if head:
            weights[head] += weight
    seen = set()
    for head in weights:
        if head in seen:
            continue
        value = head
        bins = Counter()
        mass = 0
        while value not in seen:
            seen.add(value)
            if len(seen) > 2_000_000:
                raise EvaluationLimit("oriented radix orbit exceeds 2000000 residues",
                                      dict(required_residues_at_least=len(seen), configured_max_residues=2_000_000))
            mass += weights[value]
            bins[scale * value // d] += 1
            value = base * value % d
        multiplicity = mass * (order // bins.total())
        for word, count in bins.items():
            counts[word] += multiplicity * count
    if sum(counts) != order * sum(rows.values()):
        raise ArithmeticError("oriented radix orbit failed mass verification")
    return counts


def word_count_marginals(counts, base, width):
    tables = {}
    for k in range(1, width + 1):
        block = base**(width - k)
        tables[k] = [sum(counts[i:i + block]) for i in range(0, len(counts), block)]
    return tables


def phi_parameters(spec):
    toolbox.fields(spec, "d max_k max_half_period", required="d")
    d = toolbox.integer(spec["d"], "denominator", 1, 10**9)
    max_k = toolbox.integer(spec.get("max_k", 3), "maximum tested width", 1, 12)
    max_half_period = toolbox.integer(spec.get("max_half_period", DEFAULT_THETA_HALF_PERIOD), "maximum half-period",
                                     1, MAX_THETA_HALF_PERIOD)
    return d, max_k, max_half_period


def phi_undilated_order_test(spec):
    d, max_k, max_half_period = phi_parameters(spec)
    shift = toolbox.depth(d, 2)
    core = d >> shift
    reductions = []
    while True:
        factors = toolbox.factor(core)
        local_orders = {p: toolbox.radix_order(2, p**e) for p, e in factors.items()}
        for prime, local in local_orders.items():
            rest = lcm(*(order for p, order in local_orders.items() if p != prime))
            if prime >= 5 and local % 2 == 0 and toolbox.depth(local, prime) >= toolbox.depth(rest, prime):
                reductions.append(dict(rule="exponent cap", before=core, after=core // prime, prime=prime,
                                       prime_power_order=local, complementary_order=rest))
                core //= prime
                break
        else:
            order = lcm(*local_orders.values())
            valuation = toolbox.depth(order, 2)
            if valuation < 2:
                theorems = ["GF-272"]
                if any(row["rule"] == "half-period drift" for row in reductions):
                    theorems.append("GF-290")
                return phase43_result("phi-undilated-order", spec, "GF-272 odd- and twice-odd-order obstruction after E3.1 peeling",
                                      theorems=theorems,
                                      odd_core=core, binary_shift=shift, peeling=reductions, radix_order=order,
                                      exact_normality_order=1, normality_order_lower=1, order_ceiling=1,
                                      word_counts={}, one_bit_frequencies=[F(1, 2), F(1, 2)])
            half = order // 2
            if half > max_half_period:
                raise EvaluationLimit(f"theta half-period exceeds {max_half_period} rows",
                                      dict(d=d, half_period=half, configured_max_half_period=max_half_period))
            rows = Counter()
            head = (-1) % core
            for n in range(half):
                sign = -1 if n % 2 else 1
                head = (head + 2 * sign * pow(2, -(n*n % order), core)) % core
                rows[head, -sign] += 1
            drift = (head + 1) % core
            if drift == 0:
                break
            reduced = gcd(core, drift)
            reductions.append(dict(rule="half-period drift", before=core, after=reduced, drift=drift))
            core = reduced

    ceiling = 2 * valuation - 1
    width = min(max_k, ceiling)
    counts = rotated_word_counts(rows, 2, core, order, width)
    tables = word_count_marginals(counts, 2, width)
    total = half * order
    failed = next((k for k, bins in tables.items() if any(count * (1 << k) != total for count in bins)), None)
    lower = failed - 1 if failed is not None else width
    exact = lower if failed is not None or width == ceiling else None
    return phase43_result("phi-undilated-order", spec, "E3.1 half-period forcing, drift reduction and valuation ceiling",
                          odd_core=core, binary_shift=shift, peeling=reductions, radix_order=order,
                          half_period=half, half_period_drift=drift, order_ceiling=ceiling,
                          table_size=total, word_counts=tables, exact_normality_order=exact,
                          normality_order_lower=lower)


def theta_prime_power_core(spec):
    toolbox.fields(spec, "d max_k max_half_period", required="d")
    d = toolbox.integer(spec["d"], "denominator", 1, 10**128)
    max_k = toolbox.integer(spec.get("max_k", 3), "maximum tested width", 1, 12)
    budget = toolbox.integer(spec.get("max_half_period", DEFAULT_THETA_HALF_PERIOD), "maximum half-period",
                             1, MAX_THETA_HALF_PERIOD)
    shift = toolbox.depth(d, 2)
    core, retained, steps = 1, [], []
    for p, a in sorted(toolbox.factor(d >> shift).items(), reverse=True):
        order_p = toolbox.radix_order(2, p)
        cap = max((toolbox.depth(q_order, p) for q_order in retained), default=0)
        full = order_p % 2 == 1 or (p == 3 and a >= 2)
        exponent = a if full else min(a, cap)
        steps.append(dict(prime=p, exponent=a, prime_field_order=order_p,
                          larger_prime_valuation=cap, full_retention=full, retained_exponent=exponent))
        if exponent:
            core *= p**exponent
            retained.append(order_p)

    order = toolbox.radix_order(2, core)
    valuation = toolbox.depth(order, 2)
    ceiling = 1 if valuation < 2 else 2 * valuation - 1
    lower, exact_order_value = 1, 1 if ceiling == 1 else None
    tables, half, three = {}, None, None
    missing = []
    conclusions = ["canonical odd prime-power core", "all-order invariance under reduction",
                   "simple binary normality", "structural upper bound on binary normality order"]
    if valuation >= 2:
        half = order // 2
        if half > budget:
            missing.append("closed core row table exceeds the configured half-period budget")
        else:
            width = min(max_k, ceiling)
            rows = Counter()
            head = -1 % core
            for n in range(half):
                sign = 1 if n % 2 == 0 else -1
                head = (head + 2 * sign * pow(2, -(n*n % order), core)) % core
                rows[head, -sign] += 1
            if head != -1 % core:
                raise ArithmeticError("theta forcing drift is nonzero at the computed stable core")
            counts = rotated_word_counts(rows, 2, core, order, width)
            tables = word_count_marginals(counts, 2, width)
            total = half * order
            failed = next((k for k, bins in tables.items() if any(count * (1 << k) != total for count in bins)), None)
            if failed == 1:
                raise ArithmeticError("closed theta rows failed binary complement symmetry")
            lower = failed - 1 if failed else width
            exact_order_value = lower if failed or width == ceiling else None
            if width >= 3:
                three = dict(eight_A=4 * tables[2][1], eight_B=8 * tables[3][1], required=total)
    if exact_order_value is not None:
        conclusions.append("exact binary normality order")
    elif not missing:
        missing.append("wider core word table needed for an exact order decision")
    witness = dict(binary_shift=shift, odd_core=core, reductions=steps, radix_order=order, half_period=half,
                   two_adic_order_valuation=valuation, table_size=half * order if tables else None,
                   word_counts=tables, order_three_test=three)
    return phase44_result(spec, "general-discovery", witness,
                          ["descending-prime drift reduction", "invariance of each order under odd lift"],
                          paper=True, status="asymptotic_result_certified", scope_kind="asymptotic_limit",
                          missing=missing, conclusions=conclusions, conditions=[
                              "exact_local_digit_law", "verified_lower_order_uniformity"],
                          normality_order_lower=lower, exact_normality_order=exact_order_value, order_ceiling=ceiling,
                          inherited_evidence={"GF-272 low-order obstruction": "Paper proof"})


def euler_parameters(spec):
    toolbox.fields(spec, "base d kind polynomial width target_order", required="d kind")
    base = toolbox.integer(spec.get("base", 2), "base", 2, 64)
    d = toolbox.integer(spec["d"], "denominator", 3, 4096)
    kind = spec["kind"]
    target = toolbox.integer(spec.get("target_order", 2), "target order", 1, 2)
    if kind not in ("E", "E3"):
        raise ValueError("Euler operator kind must be E or E3")
    polynomial = width = None
    if "polynomial" in spec:
        polynomial = [toolbox.integer(c, "Euler polynomial coefficient", -10**30, 10**30)
                      for c in toolbox.array(spec["polynomial"], "Euler polynomial", 1, 128)]
        if not any(polynomial):
            raise ValueError("Euler operator polynomial must be nonzero")
        width = toolbox.integer(spec.get("width", 2), "word width", target, 256)
    elif "width" in spec:
        raise ValueError("individual word width requires an Euler polynomial")
    return base, d, kind, target, polynomial, width


def euler_poly_operator_classify(spec):
    base, d, kind, target, polynomial, width = euler_parameters(spec)
    if gcd(base, d) != 1:
        return phase43_candidate("euler-poly-operator", spec, "the Euler operator denominator must be coprime to the radix")
    order = toolbox.radix_order(base, d)
    period = 2 * lcm(d, order)
    gap_weight = 3 if kind == "E" else 1
    total = gap_weight * period * order
    zero_lower = F(1, gap_weight * period)
    obstruction = None
    profile = dict(radix_order=order, closing_period=period, table_size=total, zero_row_mass_lower=zero_lower)
    if base == 2 and d == 5:
        obstruction = "E4.1 zero-row mass forces the 01 frequency below 1/4"
        profile["frequency_01_upper"] = (1 - zero_lower) * F(1, 4)
    elif base == 2 and order % 2:
        obstruction = "E4.2 odd radix order prevents uniform division into four bins"
    profile["order_two_obstruction"] = obstruction

    if polynomial is not None:
        top = next(c for c in reversed(polynomial) if c)
        if base**width > 4096 or period > 200_000:
            raise EvaluationLimit("Euler operator exceeds the word or closing-row budget",
                                  dict(required_words=base**width, configured_max_words=4096,
                                       required_closing_rows=period, configured_max_closing_rows=200_000))
        sign = 1 if top > 0 else -1
        initial = polynomial[0] % d
        head = initial
        rows = Counter()
        polynomial = [c % d for c in polynomial]
        for n in range(1, period + 1):
            parity = -1 if n % 2 else 1
            if kind == "E":
                events = ((n * (3*n - 1) // 2, parity, 1, parity),
                          (n * (3*n + 1) // 2, parity, 2, -parity))
            else:
                events = ((n * (n + 1) // 2, parity * (2*n + 1), 1, -parity),)
            for exponent, factor, weight, next_sign in events:
                value = toolbox.polynomial_value(polynomial, exponent % d)
                head = (head + value * factor * pow(base, -(exponent % order), d)) % d
                rows[head, sign * next_sign] += weight
        zero = F(rows[0, 1] + rows[0, -1], gap_weight * period)
        if head != initial or zero < zero_lower:
            raise ArithmeticError("Euler cycle failed its closure or zero-row bound")
        counts = rotated_word_counts(rows, base, d, order, width)
        tables = word_count_marginals(counts, base, width)
        failed = next((k for k, bins in tables.items() if any(count * base**k != total for count in bins)), None)
        if base == 2 and d == 5 and width >= 2:
            transition = F(tables[2][1], total)
            if transition != (1 - zero) * F(1, 4):
                raise ArithmeticError("Euler operator failed the d=5 transition bound")
            profile["frequency_01"] = transition
        if failed is None and obstruction is not None:
            failed = 2
        return phase43_result("euler-poly-operator", spec, "E4.1 closed oriented Euler head cycle", **profile, word_counts=tables,
                              theorems=["GF-272", "GF-290"],
                              barrier_ids=["BA-139"] if base == 2 and d == 5 else [],
                              zero_row_mass=zero, exact_normality_order=None if failed is None else failed - 1,
                              normality_order_lower=width if failed is None else failed - 1,
                              meets_target_order=failed is None or failed > target)

    if obstruction is not None and target == 2:
        return phase43_result("euler-poly-operator", spec, obstruction, **profile, method="analytic", target_order_hits=0,
                              theorems=["GF-290"] if d == 5 else ["GF-272"],
                              scope="certified_bound", barrier_ids=["BA-139"] if base == 2 and d == 5 else [])
    if base != 2:
        return phase43_candidate("euler-poly-operator", spec, "the implemented exhaustive falling-factorial classifier is binary")
    factorial = 1
    j = 0
    choices = 1
    while factorial % d:
        choices *= d // gcd(d, factorial)
        if choices * period > 25_000_000:
            raise EvaluationLimit("Euler falling-factorial search exceeds the exact evaluation budget",
                                  dict(required_evaluations_at_least=choices * period, configured_max_evaluations=25_000_000))
        j += 1
        factorial *= j
    vectors, laws, first, second, minimum_zero, checked_total = classify_euler_poly_ops(d, kind)
    if checked_total != total or F(minimum_zero, total) < zero_lower:
        raise ArithmeticError("Euler exhaustive classification failed its zero-row bound")
    return phase43_result("euler-poly-operator", spec, "E4.2 falling-factorial restriction vectors and both eventual signs", finite=True,
                          **profile, method="exhaustive", active_residue_vectors=vectors,
                          distinct_two_bit_laws=laws, order_one_hits=first, order_two_hits=second,
                          target_order_hits=first if target == 1 else second,
                          minimum_zero_row_mass=F(minimum_zero, total))


def increment_doubling(spec):
    toolbox.fields(spec, "base c k family frequency_terms block_level", required="base c k")
    base = toolbox.integer(spec["base"], "base", 2, 64)
    c = toolbox.integer(spec["c"], "exponent multiplier", 2, 32)
    k = toolbox.integer(spec["k"], "prefix level", 1, 16)
    r = toolbox.integer(spec.get("block_level", 1), "carry block level", 1, k)
    terms = toolbox.integer(spec.get("frequency_terms", 32), "digit-frequency terms", 1, 1024)
    family = spec.get("family", "reciprocal-minus")
    if family not in ("reciprocal-minus", "fermat"):
        raise ValueError("increment-doubling family must be reciprocal-minus or fermat")
    if family == "fermat" and c != 2:
        raise ValueError("the reciprocal Fermat identity requires c = 2")
    length = c**k
    if length * base.bit_length() > 12_000:
        raise toolbox.SearchLimit("increment-doubling prefix exceeds the exact integer budget")
    scale = base**length
    suffix_level = 1
    while c**suffix_level <= terms:
        suffix_level += 1
    words = w_list(base, c, max(k, suffix_level))
    w = words[k]
    counter = (w - k) % scale
    for j in range(1, k + 1):
        if (counter - words[j] + j) % base**(c**j):
            raise ArithmeticError("increment-doubling counter congruence failed")

    partial = R_partial(base, c, k)
    next_power = base**(c**(k + 1))
    upper = partial + F(2, next_power - 1)
    if floor(scale * partial) != w or floor(scale * upper) != w:
        raise ArithmeticError("recurrence disagrees with the reciprocal series enclosure")
    prefix = w
    if family == "fermat":
        reference = F(1, base - 1)
        finite_sum = sum(F(1, base**(2**n) + 1) for n in range(k + 1))
        if finite_sum != reference - partial - F(2, next_power - 1):
            raise ArithmeticError("finite reciprocal Fermat telescoping failed")
        prefix = floor(scale * (reference - upper))
        if prefix != floor(scale * (finite_sum + F(2, next_power + 1))):
            # The first omitted Fermat term is at index k+1. Include it for a tighter upper bound.
            prefix = floor(scale * (finite_sum + F(1, next_power + 1)))
            if prefix != floor(scale * (finite_sum + F(1, next_power + 1) + F(2, next_power**2 + 1))):
                return phase43_candidate("increment-doubling", spec, "the reciprocal Fermat enclosure must isolate the requested prefix")
        if base == 2 and prefix != scale - 1 - w:
            raise ArithmeticError("binary reciprocal Fermat complement failed")

    block_base = base**(c**r)
    count = c**(k - r)
    ruler = [nu(c, m) for m in range(1, count + 1)]
    raw = [words[r] + value for value in ruler]
    digits, carries = carry_decomposition([0, *raw], block_base)
    carry_sum = sum(carries)
    ruler_sum = sum(ruler)
    if (carries[1] or digits[1:] != dc_digits(w, block_base, count)
            or any(block_base * carries[i] > 2 * (value + carries[i + 1])
                   for i, value in enumerate(ruler, 1))
            or (block_base - 2) * carry_sum > 2 * ruler_sum
            or (c - 1) * ruler_sum > count):
        raise ArithmeticError("increment-doubling block identity or carry balance failed")
    affected_bound = F(4 * c, (c - 1) * (block_base - 2))
    affected = 0
    for position, (coefficient, digit) in enumerate(zip(raw, digits[1:]), 1):
        affected += coefficient != digit
        if position > count // c and F(affected, position) > affected_bound:
            raise ArithmeticError("increment-doubling affected-block bound failed")

    modulus = base**(terms + 1)
    p1 = F(1, c)
    for i in range(1, terms + 1):
        residue = (words[i] if i <= suffix_level else words[suffix_level] + i - suffix_level) % modulus
        trailing = v_p(residue + 1, base)
        if trailing > i:
            raise ArithmeticError("increment-doubling counter exceeds the proven run bound")
        previous = residue // base**trailing % base
        delta = int(previous == 0) - int(previous == 1) - (trailing if base == 2 else 0)
        p1 += F(delta, c**(i + 1))
    tail = tail_weight(c, terms)
    r_bounds = (max(F(0), p1 - tail), min(F(1), p1 + tail))
    bounds = r_bounds
    missing = []
    if family == "fermat":
        if base == 2:
            bounds = (1 - r_bounds[1], 1 - r_bounds[0])
        else:
            bounds = None
            missing.append("digit-frequency transfer for the reciprocal Fermat identity in this radix")
    return phase43_result("increment-doubling", spec, "Finite certificate for the exact prefix, counter congruences and carry balance",
                          "Finite certificate for ν_b(w_k + 1) ≤ k at 1 ≤ k ≤ frequency_terms",
                          "Paper proof of the tail bound |δ_k| ≤ k+1 from Wave I Theorem 3(d)",
                          finite=bounds is None, missing=missing, scope="certified_bound" if bounds else None,
                          prefix=prefix, prefix_length=length, w_k=w,
                          counter_residue=counter, counter_modulus=scale, final_digit=prefix % base,
                          carry_balance=dict(blocks=count, sum_carries=carry_sum, sum_ruler=ruler_sum,
                                             affected_blocks=affected, affected_fraction_upper=min(F(1), affected_bound)),
                          reciprocal_minus_p1_interval=r_bounds, p1_interval=bounds,
                          frequency_terms=terms, frequency_tail_bound=tail,
                          simple_nonnormality_certified=bounds is not None and not bounds[0] <= F(1, base) <= bounds[1])


def floor_radix_log(value, base):
    """Compute the floor of log in the given radix using rational comparisons."""
    exponent = 0
    while value < 1:
        value *= base
        exponent -= 1
    while value >= base:
        value /= base
        exponent += 1
    return exponent


def legendre_window(spec):
    toolbox.fields(spec, "target n base", required="target n")
    n = toolbox.integer(spec["n"], "Legendre step", 1, 64)
    base = toolbox.integer(spec.get("base", 2), "radix", 2, 36)
    target = spec["target"]
    if target == "ln 2":
        value = linear_legendre(1, 2, n)
        lo, hi = log_sample("Taylor", 525)[1:]
    elif target == "BC-24":
        value = bc24(n)
        lo, hi = kernel_enclosure(-3, -2, 400)
    else:
        return phase43_candidate("legendre-window", spec, "a registered Legendre approximant and exact target enclosure for this value")
    epsilon = max(abs(value - lo), abs(value - hi))
    minimum_error = max(F(0), lo - value, value - hi)
    clearing, q = depth(value.denominator, base)
    slack = F(1, base**clearing * q * epsilon)
    precision = floor_radix_log(1 / epsilon, base)
    precision_upper = floor_radix_log(1 / minimum_error, base) if minimum_error else None
    words = []
    width = 0
    if q > 1:
        width = floor_radix_log(F(2 * q - 1), base) + 1
        scale = base**width
        shift = clearing
        while 4 * q * epsilon * base**shift <= 1 and base**(shift - clearing) <= q:
            power = base**shift * scale
            lower, upper = floor(lo * power), floor(hi * power)
            words.append(lower % scale if lower == upper else None)
            shift += 1
    known = [word for word in words if word is not None]
    if len(set(known)) != len(known):
        raise ArithmeticError("Legendre window produced a collision")
    return phase43_result("legendre-window", spec, "local digit separation from a graded rational approximation", finite=True,
                          missing=["global digit distribution for the target"], approximation=value,
                          target_enclosure=(lo, hi), absolute_error_interval=(minimum_error, epsilon),
                          precision_floor=precision if precision == precision_upper else None,
                          precision_floor_lower=precision, clearing_shift=clearing, coprime_denominator=q,
                          post_clearing_scale_slack_lower=slack, post_clearing_window_floor_lower=floor_radix_log(slack, base),
                          positive_post_clearing_window_certified=slack > 1, word_width=width,
                          distinct_word_count=len(words), words_from_clearing=words)


def ln2_transition_menu(spec):
    toolbox.fields(spec, "start stop")
    start = toolbox.integer(spec.get("start", 16), "first shift", 16, 360)
    stop = toolbox.integer(spec.get("stop", 360), "last shift", start, 360)
    quarter, three_quarters = F(1, 4), F(3, 4)
    labels = ["Taylor", "CC-01", "4-node", "6-node", "12-node", "13-node", "24-node"]
    for family in FAMILIES:
        prime_vector = toolbox.exponent_vector([[1 + F(j, 1 << k), a] for k, j, _, a in nodes(family, 1)])
        if prime_vector != {2: F(1)}:
            raise ArithmeticError("ln 2 transition family failed the exact identity")
    hits = [0] * len(labels)
    transitions = []
    mixed_signs = all_active = 0
    for shift in range(start, stop + 1):
        scale = 1 << shift
        lower_row = upper_row = None
        families = 0
        signs = set()
        for i, (family, slope) in enumerate(zip(FAMILIES, SLOPES)):
            anchor = shift - (shift.bit_length() - 1) if i < 2 else shift // slope
            radius = 5 if i < 2 else 2
            active = False
            for cutoff in range(max(1, anchor - radius), anchor + radius + 1):
                value, lo, hi = log_sample(family, cutoff)
                lo, hi = scale * (lo - value), scale * (hi - value)
                if quarter <= lo <= hi <= three_quarters or -three_quarters <= lo <= hi <= -quarter:
                    active = True
                    signs.add(1 if lo > 0 else -1)
                    integer = floor(scale * value)
                    if lower_row is None or integer + lo > lower_row[0]:
                        lower_row = (integer + lo, labels[i], cutoff)
                    if upper_row is None or integer + 1 + hi < upper_row[0]:
                        upper_row = (integer + 1 + hi, labels[i], cutoff)
            families += active
            if lower_row is None:
                continue
            lower, upper = lower_row[0], upper_row[0]
            if lower >= upper:
                raise ArithmeticError("inconsistent ln 2 floor projections")
            integer = floor(lower)
            if integer + quarter <= lower and upper < integer + three_quarters:
                hits[i] += 1
                if i == len(labels) - 1:
                    transitions.append(dict(shift=shift, target_floor=integer, lower_row=lower_row[1:],
                                            upper_row=upper_row[1:]))
                    mixed_signs += len(signs) == 2
        all_active += families == len(labels)
    for left, right in zip(transitions, transitions[1:]):
        if right["shift"] == left["shift"] + 1 and right["target_floor"] - 2 * left["target_floor"] not in (0, 1):
            raise ArithmeticError("adjacent ln 2 floors fail the binary transition rule")
    return phase43_result("ln2-transition-menu", spec, "seven exact log identities and signed floor projections", finite=True,
                          missing=["positive lower density of transition certificates"],
                          families=labels, menu_hit_counts=hits, transitions=transitions,
                          certified_phase_interval=(quarter, three_quarters), mixed_sign_transitions=mixed_signs,
                          all_families_active_shifts=all_active)


def ln2_twelve_node_endpoint(spec):
    toolbox.fields(spec, "n gap")
    n = toolbox.integer(spec.get("n", ((1 << 65) + 1) // 3), "12-node step", 1, 10**30)
    endpoint = 24 * n
    gap = toolbox.integer(spec.get("gap", 8), "contender gap", 1, min(1024, endpoint - 1))
    contender = endpoint - gap
    deepest = [(j, a) for k, j, h, a in TWELVE if (k, h) == (8, 24)]
    # The coefficient sum has valuation at least two, exactly two at every even index.
    residues = [sum(a * pow(j, m, 8) for j, a in deepest) % 8 for m in range(4)]
    if any(value % 4 for value in residues) or residues[0] != 4 or residues[2] != 4:
        raise ArithmeticError("12-node layer residue law failed")
    endpoint_depth = 8 * endpoint + v_p(endpoint, 2) - 2
    threshold = endpoint_depth - 8 * contender + 2
    contender_valuation = v_p(contender, 2)
    contender_bound = 8 * contender + contender_valuation - 2
    contender_depth = contender_bound if contender % 2 == 0 else None
    other_bound = max(k*h*n + (h*n).bit_length() - 1 for k, _, h, _ in TWELVE if (k, h) != (8, 24))
    earlier = contender - 1
    earlier_bound = 8 * earlier + earlier.bit_length() - 3 if earlier else 0
    rivals = max(earlier_bound, other_bound, *[8*m + v_p(m, 2) - 2 for m in range(contender + 1, endpoint + 1)])
    unique_deepest = contender_depth is not None and contender_depth > rivals
    reduced = contender_depth if unique_deepest else None
    if n <= 64:
        reduced = v_p(log_sample(TWELVE, n)[0].denominator, 2)
    return phase43_result("ln2-twelve-node-endpoint", spec, "12-node layer congruences and reduced-depth comparison", finite=True,
                          threshold_offset=threshold - 8 * gap - v_p(n, 2),
                          endpoint_index=endpoint, endpoint_depth=endpoint_depth,
                          contender_index=contender, contender_valuation=contender_valuation,
                          contender_valuation_threshold=threshold, contender_can_tie_or_beat=contender_valuation >= threshold,
                          contender_depth=contender_depth, rival_depth_upper=rivals,
                          unique_deepest_contender=unique_deepest, reduced_depth=reduced)


def phase42_result(action, spec):
    if action == "log-pareto":
        if toolbox.rational(spec["left"]["target"]) != toolbox.rational(spec["right"]["target"]):
            raise ValueError("Pareto comparison requires one common logarithm target")
    if action == "kempner-mahler":
        base = toolbox.integer(spec["base"], "base", 2)
        d = toolbox.integer(spec["d"], "denominator", 1, 4096)
        if gcd(base, d) != 1:
            return candidate(spec, "the denominator must be coprime to the radix for the residue-cycle theorem")
    witness = toolbox.PHASE42_OPERATIONS[action](spec)
    if witness["status"] != "verified" and action != "dyadic-packet":
        if action == "log-dual" and witness["status"] == "no_exclusion":
            return candidate(spec, "a rational left-null functional pairing to one with the target", witness=witness)
        return dict(status="mathematical_rejection", mathematical_evidence="Finite certificate",
                    parameters=spec, theorem_ids=[], verified_hypotheses=[], missing_hypotheses=[], witness=witness)
    theorem = {
        "quadratic-word-law": "GF-272", "stern-residues": "GF-277", "kempner-mahler": "GF-278",
    }.get(action)
    status = "asymptotic_result_certified" if theorem else "exact_finite_arithmetic_result"
    missing = []
    profile = {}
    if action == "log-identity":
        status = "exact_identity_verified"
        if witness["rate_status"] == "verified":
            theorem = "GF-265"
            profile["asymptotic_status"] = "asymptotic_result_certified"
        else:
            missing.append(witness["reason"])
        missing.append("distributional transfer for the complete logarithm")
    elif action == "coupled-recoding" and spec.get("mode") == "tagged":
        theorem = "GF-274"
        profile["asymptotic_status"] = "asymptotic_result_certified"
    elif action == "quadratic-word-law":
        scope = "all starts" if spec.get("stride", 1) == 1 else "specified start-position progression"
        exact, lower = exact_order(witness["frequencies"], spec["base"], spec["width"])
        profile.update(clock_scope=scope, exact_word_uniformity_order=exact, word_uniformity_order_lower=lower)
    elif action == "kempner-mahler":
        profile["exact_normality_order"] = witness["exact_normality_order"]
    return dict(status=status, parameters=spec, mathematical_evidence=witness["evidence"],
                theorem_ids=[theorem] if theorem else [], verified_hypotheses=[PHASE42_SCOPE[action]],
                missing_hypotheses=missing, witness=witness, **profile)


def stern_clock(spec):
    toolbox.fields(spec, "base d clocks width dilation", required="base d clocks")
    base = toolbox.integer(spec["base"], "base", 2)
    d = toolbox.integer(spec["d"], "denominator", 2, 1024)
    width = toolbox.integer(spec.get("width", 1), "word width", 1, 256)
    clocks = sorted(tuple(toolbox.array(row, "degree and amplitude", 2, 2))
                    for row in toolbox.array(spec["clocks"], "Stern clocks", 1, 8))
    degrees = [toolbox.integer(k, "degree", 2, 1000) for k, _ in clocks]
    for _, amplitude in clocks:
        toolbox.integer(amplitude, "amplitude", -10**9, 10**9)
    if gcd(base, d) != 1:
        return candidate(spec, "a denominator coprime to the radix for the Stern site transfer")
    order = toolbox.radix_order(base, d)
    dilation = toolbox.integer(spec.get("dilation", order), "clock dilation", 1)
    if dilation % order:
        return candidate(spec, "the joint residue law of Stern partial sums twisted by nontrivial radix powers")
    if any(a <= 0 for _, a in clocks) or len(set(degrees)) != len(degrees):
        return candidate(spec, "positive coefficients and distinct clock degrees for the independent-height theorem")
    parameters = dict(base=base, d=d, width=width, dilation=dilation, clocks=clocks)
    densities = toolbox.stern_residues({"modulus": d})["frequencies"]
    heads = {0: F(1)}
    if len(clocks) * d*d > 2_000_000:
        raise toolbox.SearchLimit("Stern convolution exceeds 2000000 pairs")
    for _, a in clocks:
        next_heads = Counter()
        for head, weight in heads.items():
            for r, mass in enumerate(densities):
                if mass:
                    next_heads[(head + a*r) % d] += weight * mass
        heads = next_heads
    rotations = [pow(base, j, d) for j in range(order)]
    sites = [F(0)] * d
    for r, mass in heads.items():
        for unit in rotations:
            sites[r*unit % d] += mass / order
    scale = base**width
    words = Counter()
    for r, mass in enumerate(sites):
        if mass:
            words[scale*r // d] += mass
    maximum = 0
    scale = base
    while scale <= d:
        counts = Counter()
        for r, mass in enumerate(sites):
            if mass:
                counts[scale*r // d] += mass
        if len(counts) != scale or any(mass != F(1, scale) for mass in counts.values()):
            break
        maximum += 1
        scale *= base
    excess = toolbox.centered_prefixes(sites)
    return dict(status="asymptotic_result_certified", mathematical_evidence="Paper proof",
                parameters=parameters, theorem_ids=["GF-277"],
                verified_hypotheses=["coprime denominator", "positive amplitudes", "distinct degrees at least two",
                                     "clock dilation divisible by the radix order"],
                missing_hypotheses=[], radix_order=order, frequencies=words, site_law=sites,
                exact_normality_order=maximum, discrepancy=F(1, d) + max(excess) - min(excess))


def bbp_polylog(spec):
    toolbox.fields(spec, "family target order cutoff left right argument form", required="family")
    cutoff = toolbox.integer(spec.get("cutoff", 8), "cutoff", 1, 512)
    order = toolbox.integer(spec.get("order", 1), "order", 1, 20)
    family = spec["family"]
    if family == "hexadecimal":
        toolbox.fields(spec, "family target order cutoff left right", required="left right target")
        proof = toolbox.rewrite(dict(rule="bbp_slots", left=spec["left"], right=spec["right"], order=order))
        if proof["special_value_equality"] is None:
            return candidate(spec, proof["failed_hypothesis"], witness=proof)
        if not proof["special_value_equality"]:
            return dict(status="mathematical_rejection", mathematical_evidence="Paper proof",
                        parameters=spec, verified_hypotheses=["first-order hexadecimal slot kernel"],
                        theorem_ids=[], missing_hypotheses=[], witness=proof)
        if spec["target"] == "pi" and (order != 1 or list(map(F, spec["right"])) != [4, 0, 0, -2, -1, -1, 0, 0]):
            return candidate(spec, "the reference vector must be the order-one BBP formula for pi")
        if spec["target"] not in ("pi", "right-slot-value"):
            return candidate(spec, "a certified identity identifying the supplied reference slots with this named target")
        weights = toolbox.rational_vector(spec["left"])
        prefix = sum(F(1, 16**n) * sum(a / (8*n+j)**order for j, a in enumerate(weights, 1))
                     for n in range(cutoff))
        tail = F(16, 15 * 16**cutoff) * sum(abs(a) / (8*cutoff+j)**order for j, a in enumerate(weights, 1))
        parameters = dict(spec, order=order, cutoff=cutoff)
    elif family == "polylog":
        toolbox.fields(spec, "family argument order cutoff form", required="argument")
        x = toolbox.rational(spec["argument"])
        if abs(x) >= 1:
            return candidate(spec, "absolute convergence of the native power series at the supplied argument")
        form = spec.get("form", "native")
        if form not in ("native", "duplication"):
            return candidate(spec, "a convergent value identity linking the submitted form to the native polylogarithm")
        rows = [(F(1), x)] if form == "native" else [(F(1, 2**(order-1)), x*x), (F(-1), -x)]
        prefix = sum(a * sum(z**n / n**order for n in range(1, cutoff+1)) for a, z in rows)
        tail = sum(abs(a) * abs(z)**(cutoff+1) / ((cutoff+1)**order * (1-abs(z))) for a, z in rows)
        proof = {"identity": "termwise equality by even/odd splitting" if form == "duplication" else "native series",
                 "series": rows}
        parameters = dict(family=family, argument=str(x), order=order, cutoff=cutoff, form=form)
    else:
        return candidate(spec, "a registered absolutely convergent BBP or polylogarithm template")
    return dict(status="exact_identity_verified", mathematical_evidence="Paper proof", parameters=parameters,
                theorem_ids=[], verified_hypotheses=["absolutely convergent registered series and exact value identity"],
                missing_hypotheses=["intrinsic digit law for the value"], finite_evidence="Finite certificate",
                prefix=prefix, target_enclosure=[prefix-tail, prefix+tail], witness=proof)


PHASE44_ADAPTERS = {
    "order-extension-synthesis": (order_extension, "Stationary word-law implications, models and Farkas duals"),
    "polynomial-phase-order": (polynomial_phase, "Limit laws for algebraic polynomial phases"),
    "arithmetic-balance-certificate": (arithmetic_balance, "First-order balance and carry identities"),
    "finite-family-sieve": (finite_family, "Native-ray partitions, staggered resets and collective carries"),
    "log-system-exclusion": (linear_exclusion, "Inconsistent log support systems with exact row duals"),
    "divisibility-chain-reflection": (divisibility_chain_reflection, "Lambert reflection, word laws and discrepancy bounds"),
    "gould-discrepancy": (gould_discrepancy, "Exact Gould discrepancy at odd denominators"),
    "kempner-multiradix-order": (kempner_multiradix_order, "Exact finite orders for single clocks in multiple radices"),
    "theta-prime-power-core": (theta_prime_power_core, "Undilated theta core, structural order bounds and closed rows"),
    "taylor-transition-recurrence": (taylor_transition_recurrence, "Finite binary Taylor transition certificates for ln 2"),
}
