"""Exact arctangent and logarithm heads, cofactor recovery, and hex discrepancy."""

import ast
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)):
            raise ValueError("forbidden arithmetic")
        if isinstance(node, ast.Constant) and type(node.value) not in (
            int, bool, str, bytes, type(None)
        ):
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise ValueError("inexact constructor")
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            raise ValueError("inexact attribute")


def check_audit():
    audit(Path(__file__).read_bytes())
    controls = ("float(4)", "complex(2)", "a.float(0)", "1.0", "3j", "3/2",
                "a /= 2", "assert False", "2**-1")
    for source in controls:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("missed negative control")
    return len(controls)


def ceil_ratio(a, b):
    return -((-a) // b)


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def angles(q):
    return F(q, 2*q + 1), F(q*q, 3*q*q + 3*q + 1)


def precision(mask, bits):
    q = mask << (bits + 3)
    terms = 2 * ceil_ratio(bits + 4, 4)
    return q, terms


def exact_terms(x, terms, alternating):
    power = x
    for k in range(terms):
        term = power * F(1, 2*k + 1)
        yield -term if alternating and k % 2 else term
        power *= x*x


def series_box(x, terms, scale, alternating):
    """Integer endpoints for scale times the *finite* Taylor polynomial."""
    a, b = x.as_integer_ratio()
    low, high = scale*a // b, ceil_ratio(scale*a, b)
    a2, b2 = a*a, b*b
    lower = upper = 0
    for k in range(terms):
        d = 2*k + 1
        small, large = low // d, ceil_ratio(high, d)
        if alternating and k % 2:
            lower -= large
            upper -= small
        else:
            lower += small
            upper += large
        low, high = low*a2 // b2, ceil_ratio(high*a2, b2)
    return lower, upper


def head_box(mask, bits, logarithm=False):
    q, terms = precision(mask, bits)
    scale = 1 << (bits + terms.bit_length() + 12)
    args = (F(q, 3*q + 1),) if logarithm else angles(q)
    factor = 2 if logarithm else 4
    pairs = [series_box(x, terms, scale, not logarithm) for x in args]
    return tuple(F(factor*sum(p[i] for p in pairs), scale) for i in (0, 1))


def check_terms():
    count = identities = 0
    for q in (1, 2, 6, 11, 23, 121, 253, 30030):
        a, b = angles(q)
        t = F(q, q+1)
        r = F(1, 2*q+1)
        require(a+b == t*(1-a*b) and t+r == 1-t*r, "tangent additions")
        z, s = F(q, 3*q+1), F(1, 8*q+3)
        require(3*(z+s) == 1+z*s, "hyperbolic tangent addition")
        identities += 3
        for x, alternating in ((a, True), (b, True), (z, False)):
            terms = tuple(exact_terms(x, 32, alternating))
            for term in terms:
                require(term.numerator % q == 0 and gcd(term.denominator, q) == 1,
                        "unprotected Taylor term")
            if x == a:
                require(terms[1].denominator % pow(2*q+1, 3) == 0,
                        "cubic lattice denominator")
            lo, hi = series_box(x, 32, 1 << 80, alternating)
            require(lo <= (1 << 80)*sum(terms) <= hi, "directed interval")
            count += len(terms)
    return identities, count


def check_fixed_series():
    # Densely spaced, small stages for an exact test of the history argument.
    # The lacunary anchor construction in the proof has much larger stages.
    masks, head_lattices, coefficient_lattices = [], [1], [1]
    previous = F(0)
    mask = 1
    for stage in range(1, 19):
        mask = lcm(mask, stage)
        q, terms = precision(mask, stage)
        head = 4*sum(sum(exact_terms(x, terms, True)) for x in angles(q))
        increment = head-previous
        masks.append(mask)
        head_lattices.append(lcm(head_lattices[-1], head.denominator))
        coefficient_lattices.append(lcm(coefficient_lattices[-1], increment.denominator))
        require(head_lattices[-1] == coefficient_lattices[-1], "triangular lattice")
        previous = head
    cases = 0
    for k, mask in enumerate(masks):
        old = gcd(mask, head_lattices[k])
        for lattice in coefficient_lattices[k+1:]:
            require(gcd(mask, lattice) == old, "old shared denominator changed")
            cases += 1
    return cases


def coefficient(k):
    z = 8*k
    return 4*F(1, z+1) - 2*F(1, z+4) - F(1, z+5) - F(1, z+6)


def strip_210(k):
    for p in (2, 3, 5, 7):
        while k % p == 0:
            k //= p
    return k


def carry_box(box, shift, tail, q, v, m):
    return tuple(nearest(q*(shift*endpoint-tail) - F(v, m)) for endpoint in box)


def local_residue(value, modulus):
    if modulus == 1:
        return 0
    require(gcd(value.denominator, modulus) == 1, "nonunit after combining terms")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def short_exact_head(mask, logarithm=False):
    q, terms = precision(mask, 2)
    if logarithm:
        return 2*sum(exact_terms(F(q, 3*q+1), terms, False))
    return 4*sum(sum(exact_terms(x, terms, True)) for x in angles(q))


def check_native_rows(count):
    coeffs = [coefficient(k) for k in range(2*count+10)]
    head = F(0)
    lattice = mask = 1
    nonsplit = nonzero = max_bits = full_masks = 0
    example = None
    for n in range(count):
        head = 16*head + coeffs[n]
        lattice = lcm(lattice, coeffs[n].denominator)
        mask = lcm(mask, strip_210(max(1, n)))
        require(lattice % mask == 0, "old lattice missing required factor")
        q = mask
        m = lattice // q
        numerator = head*lattice
        require(numerator.denominator == 1, "native numerator")
        v = numerator.numerator % m
        expected = ((numerator.numerator-v) // m) % q
        ell = (q-1).bit_length()
        look = ceil_ratio(ell, 4)
        tail = sum((coeffs[n+k]*F(1, 1 << (4*k)) for k in range(1, look+1)), F(0))
        box = head_box(q, 4*n+ell+2)
        shift = 1 << (4*n)
        difference = head-shift*short_exact_head(q)
        require(local_residue(q*difference-F(v, m), q) == expected, "native local label")
        # In the unwrapped line the interval must lie inside one rounding cell.
        absolute = carry_box(box, shift, tail, q, v, m)
        require(absolute == ((numerator.numerator-v)//m,)*2, "unwrapped native carry")
        if n == 16:
            example = (q, m, v, expected)
        if n in (0, 8, 16, 32):
            ell_full = (lattice-1).bit_length()
            depth = ceil_ratio(ell_full, 4)
            extra = sum(coeffs[n+k]*F(1, 1 << (4*k)) for k in range(1, depth+1))
            full_box = head_box(lattice, 4*n+ell_full+2)
            require(carry_box(full_box, shift, extra, lattice, 0, 1)
                    == (numerator.numerator,)*2, "whole-lattice reconstruction")
            full_masks += 1
        nonsplit += gcd(q, m) > 1
        nonzero += expected != 0
        max_bits = max(max_bits, q.bit_length())
    return nonsplit, nonzero, max_bits, full_masks, example


def check_log_rows(count):
    total = core = F(0)
    lattice, next_core = 1, 3
    nonzero = core_controls = 0
    for i in range(1, 2*count+1):
        term = F(1, i)
        total = 2*total + term
        core *= 2
        if i == next_core:
            core += term
            next_core *= 3
        lattice = lcm(lattice, i)
        if i % 2:
            continue
        q = strip_210(lattice)
        m = lattice // q
        num = lattice*(total-core)
        require(num.denominator == 1, "log numerator")
        v = num.numerator % m
        expected = ((num.numerator-v)//m) % q
        ell = (q-1).bit_length()
        tail = core + sum(F(1, (1 << k)*(i+k)) for k in range(1, ell+3))
        box = head_box(q, i+ell+2, logarithm=True)
        require(carry_box(box, 1 << i, tail, q, v, m) == ((num.numerator-v)//m,)*2,
                "unwrapped log remainder carry")
        difference = total-(1 << i)*short_exact_head(q, logarithm=True)
        require(local_residue(q*(difference-core)-F(v, m), q) == expected, "log local label")
        if i in (4, 16, 32, 64):
            full_difference = total-(1 << i)*short_exact_head(lattice, logarithm=True)
            observed = local_residue(lattice*(full_difference-core), lattice)
            require(observed == num.numerator % lattice, "full local label")
            require(local_residue(lattice*full_difference, lattice) != observed,
                    "dropped core unexpectedly preserved the full label")
            core_controls += 1
        nonzero += expected != 0
    return nonzero, core_controls


def check_translates():
    cases = slack_tests = 0
    for mask in (11, 23, 121, 253):
        q, terms = precision(mask, 24)
        a, _ = angles(q)
        d = pow(2*q+1, 3)
        require(list(exact_terms(a, 2, True))[1].denominator % d == 0 and terms >= 2,
                "cubic coefficient has the proposed lattice")
        for j in range(mask):
            old = F(j, mask)
            require((gcd(old.denominator, mask) == 1) == (j == 0), "exact rejection")
            adjusted = F(q*nearest(old*F(d, q)), d)
            require(adjusted.numerator % q == 0 and gcd(adjusted.denominator, q) == 1,
                    "separate lattice and local congruence")
            require(abs(adjusted-old)*2*d <= q, "nearby separate shift")
            require((adjusted == old) == (j == 0), "slack versus equality")
            cases += 1
        # Include exact contact, saturation and the half-step just before a threshold.
        for lattice in (d, 2*mask+3 if mask % 3 else 2*mask+1):
            require(gcd(lattice, mask) == 1, "test lattice")
            distances = [abs(F(lattice*j, mask)-nearest(F(lattice*j, mask)))*F(1, lattice)
                         for j in range(mask)]
            for k in range(mask+2):
                slack = F(k, 2*mask*lattice)
                require(sum(distance <= slack for distance in distances)
                        == min(mask, 1+2*(k//2)), "slack subgroup count")
                slack_tests += 1
    return cases, slack_tests


def discrepancy(count):
    grid = 1 << 40
    bits = 4*(count-1) + 80
    mask = lcm(*(strip_210(k) for k in range(1, count)))
    lo, hi = head_box(mask, bits)
    hi += F(1, 1 << bits)
    # Independent BBP bracket constructed at the original absolute origin.
    cut = ceil_ratio(bits, 4)
    bbp = sum(coefficient(k)*F(1, 1 << (4*k)) for k in range(cut+1))
    bbp_hi = bbp + F(4, 15 << (4*cut))
    require(max(lo, bbp) < min(hi, bbp_hi), "independent origin enclosures")
    rows = []
    for n in range(count):
        factor = grid << (4*n)
        floors = [(edge.numerator*factor)//edge.denominator for edge in (lo, hi, bbp, bbp_hi)]
        require(len(set(floors)) == 1, "absolute dyadic bin")
        rows.append((floors[0] % grid, n))
    rows.sort()
    require(len({bin_index for bin_index, _ in rows}) == count, "distinct bins")
    plus = [(i+1)*grid - count*k for i, (k, _) in enumerate(rows)]
    minus = [count*k - i*grid for i, (k, _) in enumerate(rows)]
    ip, im = plus.index(max(plus)), minus.index(max(minus))
    for scores, best in ((plus, ip), (minus, im)):
        require(all(scores[best]-s > count for i, s in enumerate(scores) if i != best),
                "extremizing rank ambiguous")
    # Check the sorted-CDF formula against every cyclic contiguous span of grid points.
    bins = [k for k, _ in rows]
    extended = bins + [k+grid for k in bins]
    brute = max(length*grid - count*(extended[i+length-1]-extended[i])
                for i in range(count) for length in range(1, count+1))
    require(brute == max(plus)+max(minus), "circular span supremum")
    lower, upper = F(brute-count, count*grid), F(brute+count, count*grid)
    unit = 1000000000
    low_units = lower.numerator*unit // lower.denominator
    high_units = ceil_ratio(upper.numerator*unit, upper.denominator)
    return (ip+1, rows[ip][1], im+1, rows[im][1], low_units, high_units)


def main():
    guards = check_audit()
    identities, terms = check_terms()
    fixed_history = check_fixed_series()
    translated, slack_tests = check_translates()
    nonsplit, nonzero, bits, full_masks, example = check_native_rows(192)
    log_nonzero, core_controls = check_log_rows(64)
    p, n_plus, m, n_minus, low, high = discrepancy(192)
    lines = [
        f"ast_negative_controls={guards} tangent_identities={identities} protected_terms={terms}",
        f"translation_classes={translated} slack_counts={slack_tests} masks=11,23,121,253",
        f"fixed_stream_nested_mask_comparisons={fixed_history}",
        f"pi_rows=192 nonsplit_rows={nonsplit} nonzero_labels={nonzero} max_mask_bits={bits}",
        f"whole_lattice_rows={full_masks} pi_row16_Q_M_v_j={example}",
        f"log_even_rows=64 nonzero_labels={log_nonzero} dropped_core_controls={core_controls}",
        f"D192 plus_rank={p} plus_shift={n_plus} minus_rank={m} minus_shift={n_minus}",
        f"D192 strict_billionths=({low},{high}) independent_cyclic_spans=36864",
    ]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
