"""Exact Phase 82 F2 certificate. Run with Python 3.11 or later."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from itertools import accumulate
from json import loads
from math import comb, factorial, gcd, inf, lcm
from pathlib import Path
from sys import stdout


def need(condition, context):
    if not condition:
        raise ArithmeticError(context)


def emit(line):
    stdout.buffer.write((line + "\n").encode("ascii"))


def valuation(value, prime):
    if not value:
        return inf
    return integer_valuation(value.numerator, prime) - integer_valuation(
        value.denominator, prime
    )


def integer_valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def floor_log(value, prime):
    exponent = 0
    while value >= prime:
        value //= prime
        exponent += 1
    return exponent


def wallis_coefficients(stop):
    coefficients = [Q(1)]
    for n in range(1, stop + 1):
        term = coefficients[-1] * Q(n, 2 * n + 1)
        need(term == Q(2**n, (2 * n + 1) * comb(2 * n, n)), ("Wallis", n))
        coefficients.append(term)
    return coefficients


def evaluate(coefficients, argument, modulus):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * argument + coefficient) % modulus
    return result


def rational_mod(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def interpolation(prime, rho, scale, digits, source):
    modulus = prime**digits
    blocks = digits + 12
    stop = prime * blocks
    # For j in block b >= blocks, 2j+1 <= 2p(b+1)-1.
    # The strict inequality propagates since p times the RHS exceeds its next value.
    tail = 2 * prime * (blocks + 1) - 1
    need(prime ** (blocks - digits - scale + 1) > tail, "tail precision")
    need(prime * tail >= tail + 2 * prime, "tail induction")
    scaled = [(-1)**j * Q(prime)**(-scale) * source[j] for j in range(stop)]
    guard = max(0, -min(valuation(term, prime) for term in scaled))
    guard_power = prime**guard
    working_modulus = modulus * guard_power
    coefficients = [0] * stop
    falling = [1]
    for j, value in enumerate(scaled):
        weight = rational_mod(guard_power * value, working_modulus)
        for i, coefficient in enumerate(falling):
            coefficients[i] = (coefficients[i] + weight * coefficient) % working_modulus
        falling = [
            ((rho - j) * x + prime * y) % working_modulus
            for x, y in zip(falling + [0], [0] + falling)
        ]
    need(all(x % guard_power == 0 for x in coefficients), "integral normalization")
    return [x // guard_power for x in coefficients]


def hensel_lifts(coefficients, prime, digits, first):
    derivative = [i * x for i, x in enumerate(coefficients) if i]
    need(evaluate(derivative, first, prime) != 0, ("simple derivative", first))
    history = [first]
    modulus = prime
    for _ in range(1, digits):
        root = history[-1]
        next_modulus = modulus * prime
        residue = evaluate(coefficients, root, next_modulus)
        need(residue % modulus == 0, ("previous lift", modulus))
        slope = evaluate(derivative, root, prime)
        digit = (-(residue // modulus) * pow(slope, -1, prime)) % prime
        lifted = root + digit * modulus
        direct = [
            root + j * modulus for j in range(prime)
            if evaluate(coefficients, root + j * modulus, next_modulus) == 0
        ]
        need(direct == [lifted], ("unique next lift", modulus))
        history.append(lifted)
        modulus = next_modulus
    return history


def test_thresholds(inputs, rho, scale, history):
    depths = range(2, len(history) + 2)
    reps = [rho + 3 * root for root in history]
    branch = reps[0]
    digits = [branch % 3, branch // 3]
    trailing = 0
    longest = 0
    for i, depth in enumerate(depths):
        rep = reps[i]
        modulus = 3**depth
        need(0 <= rep < modulus and rep % 9 == branch, ("index representative", depth))
        if i:
            prior = modulus // 3
            delta = rep - reps[i - 1]
            need(delta in (0, prior, 2 * prior), ("nested index residues", depth))
            digits.append(delta // prior)
            trailing = trailing + 1 if delta == 0 else 0
            longest = max(trailing, longest)
    emit(f"  branch n mod 9={branch}; index digits low-to-high={''.join(map(str, digits))}")
    emit(f"    longest repeated-representative run (zero increments)={longest}")
    for depth in inputs["sample_depths_in_n"]:
        emit(f"    k={depth} r_k={reps[depth - 2]}")

    for offset in sorted({0, scale}, reverse=True):
        for slope_text in inputs["slope_controls"]:
            slope = Q(slope_text)
            failures = []
            hits = set()
            for depth, rep in zip(depths, reps):
                threshold = Q(depth + offset - 1) / slope
                cutoff = threshold.numerator // threshold.denominator
                modulus = 3**depth
                count = max(0, 1 + (cutoff - rep) // modulus)
                candidates = set(range(rep, cutoff + 1, modulus))
                need(len(candidates) == count, ("integer count", branch, depth, slope))
                if depth <= 8:
                    brute = {
                        n for n in range(cutoff + 1)
                        if n % modulus == rep and slope * n <= depth + offset - 1
                    }
                    need(candidates == brute, ("brute cutoff", branch, depth, slope))
                need(bool(candidates) == (slope * rep <= depth + offset - 1),
                     ("sharp cutoff", branch, depth, slope))
                if candidates:
                    failures.append(depth)
                    hits.update(candidates)
            need(reps[-1] > max(hits, default=0), ("nonempty exclusion range", branch))
            kind = "unit" if offset == 0 else "unscaled"
            emit(f"    {kind} slope={slope_text}: failing k={failures}; hit n={sorted(hits)}")
    return reps


def interpolation_controls(inputs, wallis, cumulative, h, sums):
    final_depth = inputs["lift_digits_in_argument_n"]
    published_depth = inputs["published_lift_digits_in_m"]
    rows = {}
    partial_branches = {}
    for prime, sequence, rho, scale, expected, known in inputs["gf604_rows"]:
        partial = sequence == "S"
        digits = final_depth - 1 if partial and prime == 3 else published_depth
        modulus = prime**digits
        coefficients = interpolation(
            prime, rho, scale, digits, cumulative if partial else wallis
        )
        actual = [x % prime for x in coefficients]
        need(actual == expected + [0] * (len(actual) - len(expected)),
             ("GF-604 reduction", prime, sequence, rho))
        histories = [
            hensel_lifts(coefficients, prime, digits, first)
            for first in range(prime) if evaluate(expected, first, prime) == 0
        ]
        need(sorted(path[published_depth - 1] for path in histories) == known,
             ("GF-604 lifts", prime, sequence, rho))
        roots = {path[0]: path[-1] for path in histories}
        expected_valuations = []
        for n in range(rho, len(h), prime):
            m = (n - rho) // prime
            value = (-1)**n * factorial(n) * (sums if partial else h)[n]
            unit = value * Q(prime)**(-scale)
            need(evaluate(coefficients, m, modulus) == rational_mod(unit, modulus),
                 ("exact convolution against interpolation", prime, sequence, n))
            depth = valuation(m - roots[m % prime], prime) if m % prime in roots else 0
            need(depth < digits and valuation(unit, prime) == depth,
                 ("exact normalized valuation", prime, sequence, n))
            expected_valuations.append(depth + scale)
        rows[prime, sequence, rho] = expected_valuations
        emit(f"p={prime} {sequence} rho={rho} eps={scale}: "
             f"mod-{prime} coefficients={expected}; m roots mod {prime}^{digits}={list(roots.values())}")
        if partial and prime == 3:
            for path in histories:
                reps = test_thresholds(inputs, rho, scale, path)
                partial_branches[reps[0]] = reps[-1]
    need(sorted(partial_branches) == [3, 6, 7, 8], "four partial-sum branches")
    emit(f"least final representative over the four branches={min(partial_branches.values())}")
    return rows


def deformation_controls(inputs, wallis, exp, h, sums, rows):
    limit = inputs["valuation_degree"]
    odd_exceptions = []
    for parameters in inputs["deformations"]:
        ts = [Q(t) for t in parameters]
        d = lcm(*(t.denominator for t in ts))
        polynomial = [
            sum(t * comb(j, k) * (-2)**(j - k) for j, t in enumerate(ts) if j >= k)
            for k in range(len(ts))
        ]
        correction_sums = [
            -sum(t * wallis[n-k] for k, t in enumerate(polynomial) if k <= n)
            for n in range(limit + 1)
        ]
        correction_coefficients = [
            s - (correction_sums[n-1] if n else 0)
            for n, s in enumerate(correction_sums)
        ]
        c = [a + b for a, b in zip(h, correction_coefficients)]
        partial = list(accumulate(c))
        need(partial == [a+b for a, b in zip(sums, correction_sums)], "sum correction")
        multiplier = exp[:limit + 1]
        for j, term in enumerate(polynomial):
            multiplier[j] -= term
            multiplier[j + 1] += term
        for n in range(limit + 1):
            need(c[n] == sum(multiplier[j] * wallis[n-j] for j in range(n+1)),
                 ("independent deformation convolution", parameters, n))
        ties = 0
        cancellations = 0
        late = 0
        for prime in (2, 3):
            for n in range(limit + 1):
                fact = factorial(n)
                base = valuation(fact, prime)
                bound = base - valuation(d, prime)
                if prime == 3:
                    bound -= floor_log(2 * n + 1, prime)
                for sequence, value, correction in (
                    ("c", c[n], correction_coefficients[n]),
                    ("S", partial[n], correction_sums[n]),
                ):
                    rho = n % prime
                    original = rows[prime, sequence, rho][n // prime]
                    extra = valuation(fact * correction, prime)
                    actual = valuation(fact * value, prime)
                    need(extra >= bound, ("correction valuation bound", prime, sequence, n))
                    need(actual >= min(original, extra), ("ultrametric lower bound", n))
                    if original != extra:
                        need(actual == min(original, extra), ("strict valuation", n))
                    else:
                        ties += 1
                        cancellations += actual > original
                    need(valuation(value.denominator, prime) == max(0, base - actual),
                         ("reduced valuation", prime, sequence, n))
                if prime == 2 and base > valuation(d, 2):
                    need(valuation(partial[n].denominator, 2) == base, ("late 2-factor", n))
                    late += 1
                    if not parameters and valuation(c[n].denominator, 2) < base:
                        odd_exceptions.append(n)
        emit(f"T={parameters}: n=0..{limit}; late 2-factor indices={late}; "
             f"valuation ties={ties}; strict cancellations at ties={cancellations}")
    need(odd_exceptions and all(n % 2 for n in odd_exceptions), "odd coefficient exceptions")
    emit(f"undeformed coefficient loses a late 2-factor at n={odd_exceptions}")


def alternating_bounds(terms):
    last = terms[-1]
    total = sum(terms)
    return tuple(sorted((total, total - last)))


def arctan_bounds(denominator, count):
    return alternating_bounds([
        Q((-1)**j, (2*j + 1) * denominator**(2*j + 1)) for j in range(count)
    ])


def reference(inputs, wallis, exp):
    def tangent_double(x):
        return 2*x / (1 - x*x)

    tangent = tangent_double(tangent_double(Q(1, 5)))
    need((tangent - Q(1, 239)) / (1 + tangent / 239) == 1, "Machin tangent")
    first, second = inputs["machin_terms"]
    a_lo, a_hi = arctan_bounds(5, first)
    b_lo, b_hi = arctan_bounds(239, second)
    pi_lo, pi_hi = 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo
    e_lo, e_hi = alternating_bounds(exp[:inputs["alternating_exp_terms"]])
    need(0 < pi_lo < pi_hi and 0 < e_lo < e_hi, "positive reference factors")
    lo, hi = pi_lo * e_lo / 2, pi_hi * e_hi / 2
    degree = inputs["wallis_reference_degree"]
    partial = sum(wallis[:degree+1])
    wallis_lo, wallis_hi = e_lo * partial, e_hi * (partial + Q(1, 2**degree))
    need(max(lo, wallis_lo) < min(hi, wallis_hi), "independent reference overlap")
    return lo, hi


def pade(series, degree, label):
    m = degree
    matrix = [
        [series[n-j] for j in range(1, m+1)] + [-series[n]]
        for n in range(m+1, 2*m+1)
    ]
    for column in range(m):
        pivot = next((row for row in range(column, m) if matrix[row][column]), None)
        need(pivot is not None, ("full-rank Pade equations", label, m, column))
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        leading = matrix[column][column]
        matrix[column] = [x / leading for x in matrix[column]]
        for row in range(m):
            if row != column and matrix[row][column]:
                multiplier = matrix[row][column]
                matrix[row] = [x - multiplier*y for x, y in zip(matrix[row], matrix[column])]

    denominator = [Q(1)] + [row[-1] for row in matrix]
    product = [
        sum(denominator[j] * series[n-j] for j in range(min(n, m)+1))
        for n in range(2*m+2)
    ]
    numerator = product[:m+1]
    need(not any(product[m+1:2*m+1]), ("exact matching through 2m", label, m))
    need(product[-1] and numerator[-1] and denominator[-1],
         ("exact degrees and first nonzero residual", label, m))
    need(sum(denominator) != 0, ("no endpoint pole", label, m))
    return sum(numerator) / sum(denominator)


def displayed_interval(lo, hi, precision):
    endpoints = []
    for value, mode in ((lo, ROUND_FLOOR), (hi, ROUND_CEILING)):
        with localcontext() as context:
            context.prec = precision
            context.rounding = mode
            endpoints.append(format(Decimal(value.numerator) / Decimal(value.denominator), "E"))
    need(Q(endpoints[0]) <= lo <= hi <= Q(endpoints[1]), "outward decimal rounding")
    return "[" + ", ".join(endpoints) + "]"


def error_line(label, value, bounds, precision):
    p, q = value.as_integer_ratio()
    need(q > 0 and gcd(p, q) == 1, ("reduced rational", label))
    lo, hi = bounds[0] - value, bounds[1] - value
    need(lo * hi > 0, ("nonzero error", label))
    least, greatest = sorted((abs(lo), abs(hi)))
    scaled_lo, scaled_hi = q * least, q * greatest
    need(scaled_hi < 1 or scaled_lo > 1, ("decisive threshold", label))
    relation = ">1" if scaled_lo > 1 else "<1"
    sign = "+" if lo > 0 else "-"
    emit(f"  {label}: q={q}")
    emit(f"    sign(target-value)={sign}; abs={displayed_interval(least, greatest, precision)} "
         f"q*abs={displayed_interval(scaled_lo, scaled_hi, precision)} {relation}")
    return scaled_lo, scaled_hi


def pade_controls(inputs, wallis, cumulative, exp, h, sums):
    precision = inputs["display_significant_digits"]
    bounds = reference(inputs, wallis, exp)
    emit(f"pi/(2e)={displayed_interval(*bounds, precision)}")
    exp_sums = list(accumulate(exp))
    for m in inputs["pade_degrees"]:
        emit(f"Pade m={m}; Taylor and Wallis truncation degree={2*m}")
        direct = pade(h, m, "direct")
        split = pade(wallis, m, "Wallis") * pade(exp, m, "exponential")
        # The separate Padé product also matches the convolution through 2m,
        # with numerator and denominator degree bounded by 2m.
        values = {
            "direct Pade": direct,
            "split Pade": split,
            "Wallis-exponential partial sum": sums[2*m],
            "Wallis partial sum times exponential partial sum": cumulative[2*m] * exp_sums[2*m],
        }
        scaled = {name: error_line(name, value, bounds, precision)
                  for name, value in values.items()}
        order = sorted(scaled, key=lambda name: scaled[name][0])
        need(all(scaled[a][1] < scaled[b][0] for a, b in zip(order, order[1:])),
             ("disjoint scaled errors", m))
        emit("  increasing q*abs: " + " < ".join(order))


def main():
    inputs = loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"))
    limit = inputs["valuation_degree"]
    depth = inputs["lift_digits_in_argument_n"]
    stop = max(inputs["wallis_reference_degree"], 3*(depth + 12), limit)
    wallis = wallis_coefficients(stop)
    cumulative = list(accumulate(wallis))
    exp = [Q((-1)**n, factorial(n)) for n in range(limit+1)]
    h = []
    for n in range(limit+1):
        rhs = exp[n] + ((n-2)*h[n-1] if n >= 1 else 0) + (h[n-2] if n >= 2 else 0)
        h.append(rhs / (2*n+1))
        need(h[n] == sum(exp[j]*wallis[n-j] for j in range(n+1)),
             ("independent undeformed recurrence", n))
    sums = list(accumulate(h))
    for n in range(limit+1):
        need(sums[n] > 0 and sums[n] == sum(exp[j]*cumulative[n-j] for j in range(n+1)),
             ("positive partial-sum convolution", n))
    emit("F2a: GF-604 branch replay, lifted prefixes, and exact linear cutoffs")
    rows = interpolation_controls(inputs, wallis, cumulative, h, sums)
    deformation_controls(inputs, wallis, exp, h, sums, rows)
    emit("F2b: reduced endpoint denominators and certified errors")
    pade_controls(inputs, wallis, cumulative, exp, h, sums)
    emit("PASS Phase 82 F2 finite checks")


if __name__ == "__main__":
    main()
