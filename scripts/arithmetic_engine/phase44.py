"""Exact Phase 44 adapters and replayable order-extension receipts."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm

import phase44_order_extension_sol as extension
import phase44_wildcard_sol as polynomial
import representation_synthesis as exact


NOTE = "notes/phase44/w1-"


def result(spec, family, witness, verified, *, missing=(), conclusions=(), conditions=(), paper=False,
           status="exact_identity_verified", proof_locator=None, **details):
    return dict(parameters=spec, status=status, mathematical_evidence="Paper proof" if paper else "Finite certificate",
                finite_evidence="Finite certificate", proof_locator=proof_locator or f"{NOTE}{family}-sol.md",
                verified_hypotheses=list(verified), missing_hypotheses=list(missing), theorem_ids=[],
                proof_conditions=list(conditions), supported_conclusions=list(conclusions), witness=witness, **details)


def number(spec, key, lo, hi, default=None):
    return exact.integer(spec.get(key, default), key, lo, hi)


def receipt_rational(value):
    """Generated exact multipliers can exceed the user-input coefficient cap."""
    if isinstance(value, str):
        fraction = F(value)
        if str(fraction) != value:
            raise ValueError("a receipt must use canonical rational strings")
        return fraction
    if isinstance(value, F):
        return value
    raise ValueError("a receipt must use exact rational strings")


def sparse(values, maximum, parse=exact.rational):
    if not isinstance(values, dict):
        raise ValueError("expected a sparse object indexed by canonical decimal integers")
    result = {}
    for key, value in values.items():
        if not isinstance(key, str) or not key.isascii() or not key.isdecimal():
            raise ValueError("invalid sparse index")
        index = int(key)
        if str(index) != key or not 0 <= index < maximum:
            raise ValueError("sparse index outside its canonical range")
        result[index] = parse(value)
    return dict(sorted(result.items()))


def order_inputs(spec):
    exact.fields(spec, "base order lower equalities inequalities frequencies rational period compare_radices affine power_transfer",
                 required="base order")
    base, order = number(spec, "base", 2, 16), number(spec, "order", 2, 12)
    if base**order > 4096:
        raise exact.SearchLimit("word table exceeds 4096 cells")
    modes = {key for key in ("frequencies", "rational", "period") if key in spec}
    if len(modes) > 1:
        raise ValueError("supply a word table, rational or periodic model independently")
    if "affine" in spec and "rational" not in modes:
        raise ValueError("affine carry checks require a rational orbit")
    if "power_transfer" in spec and not modes:
        raise ValueError("power-radix transfer requires a complete word law")
    law = None
    if "frequencies" in modes:
        law = exact.rational_vector(exact.array(spec["frequencies"], "word frequencies", base**order, base**order))
    elif modes:
        if "rational" in modes:
            value = exact.rational(spec["rational"])
            counts = rational_law(value, base, order)
        else:
            period = [exact.integer(d, "period digit", 0, base-1)
                      for d in exact.array(spec["period"], "period", 1, 4096)]
            counts = extension.cyclic_counts(period, base, order)
        total = sum(counts.values())
        law = [F(counts[i], total) for i in range(base**order)]
    default_lower = [sum(law[i:i+base]) for i in range(0, len(law), base)] if law is not None else None
    problem = extension.OrderExtension(base, order, spec.get("lower", default_lower))

    def constraints(key):
        rows = []
        for row in exact.array(spec.get(key, []), key, 0, 128):
            exact.fields(row, "coefficients rhs", required="coefficients rhs")
            rows.append(extension.Row(sparse(row["coefficients"], problem.size), exact.rational(row["rhs"])))
        return rows

    return problem, constraints("equalities"), constraints("inequalities"), law


def rational_law(value, base, order):
    if value.denominator > 100_000:
        raise exact.SearchLimit("rational digit cycle denominator exceeds 100000")
    return extension.rational_counts(value, base, order)


def frequency_summary(laws, base):
    failure = next(((width, index, mass) for width, law in sorted(laws.items())
                    for index, mass in enumerate(law) if mass != F(1, base**width)), None)
    lower = failure[0] - 1 if failure else max(laws)
    return dict(normality_order_lower_bound=lower, exact_normality_order=lower if failure else None,
                first_nonuniform_word=([failure[0], failure[1], failure[2]] if failure else None),
                first_order_bias=any(mass != F(1, base) for mass in laws[1]))


def law_marginals(law, base, width):
    laws = {width: tuple(law)}
    for k in range(width - 1, 0, -1):
        law = tuple(sum(law[i:i + base]) for i in range(0, len(law), base))
        laws[k] = law
    return laws


def affine_carry(settings, value, base, order):
    exact.fields(settings, "p r q checks", required="p r q")
    p, r = [number(settings, key, -100_000, 100_000) for key in ("p", "r")]
    q = number(settings, "q", 1, 100_000)
    checks = number(settings, "checks", 1, 512, 16)
    output = (p*value+r)/q
    block_base = base**order
    carries = []
    for n in range(checks):
        x = base**n*value
        c = (p*extension.floor(x)+r*base**n) % q
        wx = extension.block(value, base, n, order)
        combined = block_base*c + p*wx
        tail = x - extension.floor(x)
        advanced = block_base*tail - wx
        eta = extension.floor((c+p*tail)/q)
        endpoint = extension.floor((combined % q+p*advanced)/q)
        wy = combined//q + endpoint - block_base*eta
        if wy != extension.block(output, base, n, order):
            raise ArithmeticError("affine carry identity disagrees with the rational output digit block")
        carries.append(dict(state=c, right_state=combined % q, input_word=wx, output_word=wy,
                            endpoint_corrections=[eta, endpoint]))
    counts = rational_law(output, base, order)
    mass = sum(counts.values())
    laws = law_marginals([F(counts[i], mass) for i in range(block_base)], base, order)
    return dict(value=output, carry_checks=carries, frequencies=laws, **frequency_summary(laws, base))


def order_extension(spec, receipt=None):
    problem, equalities, inequalities, law = order_inputs(spec)
    base, order = problem.base, problem.order
    if law is not None:
        if receipt is not None:
            raise ValueError("a supplied law has no solver receipt")
        lower = tuple(sum(law[i:i + base]) for i in range(0, problem.size, base))
        suffix = tuple(sum(law[i::problem.lower_size]) for i in range(problem.lower_size))
        if min(law) < 0 or lower != suffix or lower != problem.lower:
            raise ValueError("word law must be nonnegative with the specified stationary marginals")
        point = dict(enumerate(law))
        if any(not 0 <= i < problem.size for row in (*equalities, *inequalities) for i in row.coefficients):
            raise ValueError("invalid word index")
        if any(extension.dot(row.coefficients, point) != row.rhs for row in equalities):
            raise ValueError("word law violates an equality")
        if not all(row.holds(point) for row in inequalities):
            raise ValueError("word law violates an inequality")
        laws = law_marginals(law, base, order)
        summary = frequency_summary(laws, base)
        periodic = "rational" in spec or "period" in spec
        witness = dict(frequencies=laws, **summary)
        conditions = ["exact_local_digit_law"]
        if base == 2:
            moments = extension.walsh(law)
            witness["endpoint_walsh"] = {mask: moments[mask] for mask in range(problem.size)
                                         if mask & 1 and mask & (1 << (order-1))}
        if summary["normality_order_lower_bound"]:
            conditions.append("verified_lower_order_uniformity")
        if "affine" in spec:
            witness["affine"] = affine_carry(spec["affine"], exact.rational(spec["rational"]), base, order)
            conditions.append("verified_first_order_carry_identity")
        if "power_transfer" in spec:
            transfer = spec["power_transfer"]
            exact.fields(transfer, "radix block_width", required="radix block_width")
            radix, m = number(transfer, "radix", 2, base), number(transfer, "block_width", 1, 12)
            if radix**m != base:
                raise ValueError("power transfer requires base = radix**block_width")
            aligned = summary["normality_order_lower_bound"]
            witness["power_transfer"] = dict(radix=radix, block_width=m, aligned_order_lower_bound=aligned,
                                             overlapping_order_lower_bound=(aligned-1)*m+1 if aligned else 0,
                                             limiting_scope="specified model" if periodic else "conditional on input law")
        conclusions = ["digit and word frequencies of the supplied periodic expansion" if periodic
                       else "digit and word frequencies of the supplied stationary law"]
        classification = {}
        if periodic:
            classification["normality_order_lower"] = summary["normality_order_lower_bound"]
            if summary["exact_normality_order"] is not None:
                classification["exact_normality_order"] = summary["exact_normality_order"]
        return result(spec, "order-extension", witness,
                      ["exact stationary law and all marginals"], conditions=conditions,
                      conclusions=conclusions,
                      missing=[] if periodic else ["arithmetic proof that the target has this limiting word law"],
                      **classification)

    if receipt is None:
        solved = problem.solve(equalities=equalities, inequalities=inequalities)
    else:
        exact.fields(receipt, "status point tight remaining dual violated", required="status point tight remaining dual violated")
        rows = problem.inequality_system(equalities, inequalities)
        raw_tight = receipt["tight"]
        if not isinstance(raw_tight, dict) or not isinstance(receipt["remaining"], list) or any(
                type(i) is not int for i in receipt["remaining"]):
            raise ValueError("invalid tight rows or basis indices")
        indices = sparse({key: 1 for key in raw_tight}, len(rows))
        tight = {i: sparse(raw_tight[str(i)], len(rows) + 1, receipt_rational) for i in indices}
        point = sparse(receipt["point"], problem.dimension, receipt_rational) if receipt["point"] is not None else None
        pivots = extension.echelon(rows[i] for i in tight)
        raw_dual = receipt["dual"]
        dual = sparse(raw_dual, len(rows) + problem.dimension + base + 1, receipt_rational) if raw_dual is not None else None
        solved = extension.ExtensionResult(receipt["status"], rows, point, tight, pivots,
                                           tuple(receipt["remaining"]), dual, receipt["violated"])
    if not extension.verify_result(problem, solved, equalities=equalities, inequalities=inequalities):
        raise ValueError("invalid stationary countermodel or Farkas receipt")
    if solved.status == "infeasible" and (solved.tight or solved.remaining or solved.violated is not None):
        raise ValueError("infeasible receipt must contain only its exclusion dual")
    if solved.status in {"countermodel", "uniform-forced"} and (solved.dual is not None or solved.violated is not None):
        raise ValueError("unexpected exclusion dual")
    law = problem.expand(solved.point) if solved.point is not None else None
    radices = {exact.integer(b, "comparison radix", 2, 64)
               for b in exact.array(spec.get("compare_radices", [2, 3]), "comparison radices", 0, 32)} | {base}
    witness = dict(base=base, order=order, word_index="lexicographic, zero-based", lower_law=problem.lower,
                   full_basis_dimension=problem.dimension,
                   radix_comparison=[dict(base=b, words=b**order, lower_words=b**(order-1),
                                          free_coordinates=b**(order-2)*(b-1)**2) for b in sorted(radices)],
                   basis_words=[problem.coordinate_word(i) for i in solved.remaining],
                   remaining_basis_dimension=len(solved.remaining) if law is not None else None,
                   implied_frequencies=([problem.implied_word_value(solved, w) for w in range(problem.size)]
                                        if law is not None else None),
                   model_frequencies=law_marginals(law, base, order) if law is not None else None,
                   solver_receipt=dict(status=solved.status, point=solved.point, tight=solved.tight,
                                       remaining=solved.remaining, dual=solved.dual, violated=solved.violated))
    conditions = ["verified_lower_order_uniformity"] if problem.uniform_lower and law is not None else []
    return result(spec, "order-extension", witness, ["stationary marginal substitution", "exact affine hull or Farkas dual"],
                  conditions=conditions, conclusions=[f"stationary constraints: {solved.status}"],
                  missing=["proof that all subsequential arithmetic word laws satisfy these premises"])


def divisors(value):
    factors = exact.factor(abs(value))
    return sorted(p * sign for p in (prod_powers(factors, powers) for powers in
                  product(*(range(power + 1) for power in factors.values()))) for sign in (-1, 1))


def prod_powers(factors, powers):
    answer = 1
    for p, e in zip(factors, powers):
        answer *= p**e
    return answer


def remainder(left, right):
    left = list(left)
    while len(left) >= len(right):
        ratio = left[-1] / right[-1]
        offset = len(left) - len(right)
        for i, coefficient in enumerate(right):
            left[offset + i] -= ratio * coefficient
        while left and not left[-1]:
            left.pop()
    return left


def irreducible(coefficients):
    """Kronecker factor search over primitive integer polynomials."""
    if not coefficients[0]:
        return False
    degree = len(coefficients) - 1
    if degree == 2:
        a, b, c = reversed(coefficients)
        discriminant = b*b - 4*a*c
        return discriminant < 0 or isqrt(discriminant)**2 != discriminant
    points = []
    for x in range(degree + 1):
        value = polynomial.evaluate(coefficients, x)
        if not value:
            return False
        if abs(value) <= 10**10:
            points.append((x, divisors(int(value))))
    points.sort(key=lambda item: (len(item[1]), item[0]))
    budget = 250_000
    for d in range(1, degree//2 + 1):
        if len(points) <= d:
            raise exact.SearchLimit("minimal-polynomial factor search needs smaller evaluation values")
        xs, ys = zip(*points[:d+1])
        for evaluations in product(ys[0][len(ys[0])//2:], *ys[1:]):
            budget -= 1
            if budget < 0:
                raise exact.SearchLimit("minimal-polynomial factor search exceeded 250000 interpolation trials")
            factor = polynomial.interpolate(xs, evaluations)
            if factor[-1] and all(F(c).denominator == 1 for c in factor) and not remainder(tuple(map(F, coefficients)), factor):
                return False
    return True


def polynomial_phase(spec):
    exact.fields(spec, "base degree minimal isolator max_order", required="base degree minimal isolator max_order")
    base, degree = number(spec, "base", 2, 16), number(spec, "degree", 1, 6)
    width = number(spec, "max_order", 1, 12)
    source = exact.rational_vector(exact.array(spec["minimal"], "minimal polynomial", 3, 9))
    if not source[-1]:
        raise ValueError("minimal polynomial must have nonzero leading coefficient")
    scale = lcm(*(c.denominator for c in source))
    integers = [int(c*scale) for c in source]
    content = gcd(*integers) * (1 if integers[-1] > 0 else -1)
    minimal = [c//content for c in integers]
    lo, hi = exact.rational_vector(exact.array(spec["isolator"], "isolator", 2, 2))
    if not 0 <= lo < hi <= 1 or not irreducible(minimal):
        raise ValueError("phase requires an irreducible polynomial and an interval inside [0, 1]")
    # Exact Sturm variation verifies that bisection selects the claimed root.
    chain = [list(map(F, minimal)), [F(i*c) for i, c in enumerate(minimal) if i]]
    while residual := remainder(chain[-2], chain[-1]):
        chain.append([-c for c in residual])

    def variation(x):
        signs = [v > 0 for p in chain if (v := polynomial.evaluate(p, x))]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    if variation(lo) - variation(hi) != 1:
        raise ValueError("phase interval must isolate exactly one root")
    phase = polynomial.Phase(minimal, lo, hi)
    laws = {}
    failed = None
    tested = width + 1
    relation = polynomial.primitive_relation(tuple(range(degree + 1)))
    uniform_slice = any(c % base == 0 for c in relation)
    for k in range(1, tested + 1):
        if k > width and failed is not None:
            break
        if base**k > 4096:
            if k <= width:
                raise exact.SearchLimit("polynomial phase word table exceeds 4096 cells")
            break
        uniform = phase.reduce((F(1, base**k),))
        table = []
        for word in product(range(base), repeat=k):
            if k <= degree or (k == degree + 1 and uniform_slice):
                mass = uniform
            elif k == degree + 1:
                # The primitive consecutive relation has last coefficient +1.
                mass = polynomial.slice_frequency(base, relation, word, 1, phase)
            else:
                mass = polynomial.word_frequency(base, degree, word, phase)
            if mass != uniform and failed is None:
                failed = [k, word, mass]
            table.append(mass)
            if k > width and failed is not None:
                break
        if k <= width:
            laws[k] = table
    lower = failed[0] - 1 if failed else max(laws)
    return result(dict(spec, minimal=minimal, isolator=[lo, hi]), "wildcard",
                  dict(frequencies=laws, first_nonuniform_word=failed, normality_order_lower_bound=lower,
                       exact_normality_order=lower if failed else None, region_count_cutoff=polynomial.cutoff(base, degree),
                       rank_one_relation=relation, rank_one_uniform=uniform_slice),
                  ["irreducibility and unique isolated root", "exact cylinder volumes or uniform slice criterion"],
                  conditions=["exact_local_digit_law", "verified_lower_order_uniformity", "parameterized_uniformity_certificate"],
                  conclusions=["non-disjunctivity and exact tested word frequencies for the polynomial phase family",
                               f"normality through order {lower}"], paper=True,
                  **({"exact_normality_order": lower} if failed else {"normality_order_lower": lower}))
