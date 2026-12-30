"""Exact, bounded replay of the Track D paper calculations and orbit controls."""

import argparse
from fractions import Fraction
from itertools import product
from math import comb, isqrt
import sys


ZERO = (0, 0)
ONE = (1, 0)
STRETCH_POWERS = (2, 4, 6, 8, 12)


class VerificationError(Exception):
    pass


def equal(label, actual, expected):
    if actual != expected:
        raise VerificationError(f"{label}: got {actual!r}, expected {expected!r}")


def conjugate(value):
    return (value[0], -value[1])


def multiply(d, left, right):
    a, b = left
    c, e = right
    return (a * c + d * b * e, a * e + b * c)


def norm(d, value):
    return multiply(d, value, conjugate(value))[0]


def quotient(d, left, right):
    numerator = multiply(d, left, conjugate(right))
    denominator = norm(d, right)
    return tuple(Fraction(coordinate, denominator) for coordinate in numerator)


def convolve(d, left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            r, s = result.get(i + j, ZERO)
            u, v = multiply(d, a, b)
            result[i + j] = (r + u, s + v)
    return {k: value for k, value in result.items() if value != ZERO}


def autocorrelation(d, polynomial):
    partner = {-lag: conjugate(value) for lag, value in polynomial.items()}
    return convolve(d, polynomial, partner)


def moments(d, polynomial, through):
    power = {0: ONE}
    result = []
    for _ in range(through + 1):
        rational, radical = power.get(0, ZERO)
        equal("rational central coefficient", radical, 0)
        result.append(rational)
        power = convolve(d, power, polynomial)
    return result


def paired_lags(positive):
    return positive | {-j: conjugate(value) for j, value in positive.items()}


def check_short():
    one = autocorrelation(7, {-3: (2, 1)})
    equal("one term", one, {0: (-3, 0)})
    equal("one-term moments", moments(7, one, 5), [(-3)**j for j in range(6)])

    # The Q(sqrt(34)) element from dispatch C0 needs a denominator.
    a, b = (3, 1), (5, 0)
    equal("opposite field norms", (norm(34, a), norm(34, b)), (-25, 25))
    equal("norm of ratio", norm(34, quotient(34, a, b)), -1)
    gap = 5
    two = autocorrelation(34, {-2: b, 3: a})
    equal("two-term lags", two, paired_lags({gap: (15, 5)}))
    equal("two-term moments", moments(34, two, 12),
          [0 if j % 2 else comb(j, j // 2) * (-625)**(j // 2) for j in range(13)])
    equal("unmatched norms", autocorrelation(34, {0: ONE, gap: a})[0], (-24, 0))

    t = (1, 1)
    h = quotient(3, (-1, -1), conjugate(t))
    equal("norm minus two and unit-norm outer coefficient",
          (norm(3, t), h, norm(3, h)), (-2, (2, 1), 1))
    three = {0: ONE, 1: t, 2: h}
    equal("three-term lags", autocorrelation(3, three), paired_lags({2: h}))
    equal("three-term moments", moments(3, autocorrelation(3, three), 12),
          [0 if j % 2 else comb(j, j // 2) for j in range(13)])
    dilated = {4 - 3 * j: multiply(3, (2, 1), value) for j, value in three.items()}
    equal("field scaling, shift, and negative dilation", autocorrelation(3, dilated),
          paired_lags({6: conjugate(h)}))
    denominators = {j: multiply(3, (Fraction(1, 2), 0), value)
                    for j, value in three.items()}
    equal("clearing denominators", autocorrelation(3, denominators),
          paired_lags({2: (Fraction(1, 2), Fraction(1, 4))}))

    # All differences are distinct. Test a generic triple and a 1:2 gap ratio.
    for r, s, cubic_moment in [(2, 7, -24), (1, 3, -12), (2, 3, -36)]:
        g = {0: ONE, r: t, s: h}
        expected = paired_lags({r: t, s - r: multiply(3, h, conjugate(t)), s: h})
        equal("distinct lags survive", autocorrelation(3, g), expected)
        equal("unequal-gap cubic", moments(3, expected, 3)[3], cubic_moment)

    # Lag 1 survives, but its squared coefficient divided by lag 2 has trace 0.
    beta = (-4, 3)
    gamma = (-3, 3)
    cubic = autocorrelation(2, {0: ONE, 1: ONE, 2: beta})
    equal("cubic-control lags", cubic, paired_lags({1: gamma, 2: beta}))
    trace_term = multiply(2, multiply(2, gamma, gamma), conjugate(beta))
    equal("cubic-control trace", trace_term, (0, -9))
    equal("cubic-control odd moments", moments(2, cubic, 11)[1::2], [0] * 6)
    return ["short: one term, opposite norms, equal outer norms, distinct lags",
            "cubic: nonzero first lag, zero moments at 1,3,5,7,9,11"]


def check_local():
    squares = sorted({a * a % 7 for a in range(7)})
    equal("mod-7 square classes", squares, [0, 1, 2, 4])
    for m in (1, 2):
        zeros = [(x, z) for x, z in product(range(7), repeat=2)
                 if (x * x + m * z * z) % 7 == 0]
        equal(f"mod-7 norm -{m} conic", zeros, [(0, 0)])
        solutions = [(x, y, z) for x, y, z in product(range(-16, 17), repeat=3)
                     if x * x + m * z * z == 7 * y * y]
        equal(f"height-16 norm -{m} conic", solutions, [(0, 0, 0)])
    return ["sqrt(7): mod-7 squares 0,1,2,4; primitive conics excluded",
            "sqrt(7): height 16, no nonzero solution for -1 or -2"]


def lift(g, stride):
    """Specialize X=Z, Y=Z**stride in X*g(Y) + X**-1*bar(g)(Y**-1)."""
    return paired_lags({1 + stride * j: value for j, value in g.items()})


def lifted_moments(ac, through):
    return [0 if i % 2 else comb(i, i // 2) * ac[i // 2]
            for i in range(through + 1)]


def check_lift(g, d, stride, through):
    expected = lifted_moments(moments(d, autocorrelation(d, g), through // 2), through)
    polynomial = lift(g, stride)
    equal("unaliased trace moments", moments(d, polynomial, through), expected)
    return expected


def orbit_base(n, g):
    k = (128 * n * 16**n).bit_length()
    top = 1 + n * max(g)
    # Sequential multiplication in Z[sqrt(2)] and the field trace 2a.
    power, base = ONE, 0
    unit = (3, 2)
    for _ in range(k):
        power = multiply(2, power, unit)
    z, power = power, ONE
    for exponent in range(1, top + 1):
        power = multiply(2, power, z)
        if (exponent - 1) % n == 0:
            base += 2 * multiply(2, g[(exponent - 1) // n], power)[0]
    return base


def orbit_hits(base, n, radius_denominator):
    # The sqrt is irrational. Cells are open at both ends and both arc
    # boundaries are grid points, so cell membership decides every hit.
    scale = radius_denominator * 10**6
    width = scale // radius_denominator
    hit_indices = []
    for i in range(n):
        cell = isqrt(2 * (scale * base**i)**2) % scale
        if cell < width or cell >= scale - width:
            hit_indices.append(i)
    return hit_indices


def check_stretch():
    g = {0: ONE, 1: (1, 1), 2: (1, 1), 3: ONE}
    ac = autocorrelation(2, g)
    equal("reciprocal four-term lags", ac, paired_lags({1: ONE, 2: (2, 0), 3: ONE}))
    ac_moments = moments(2, ac, 12)
    ac_test = [ac_moments[j] for j in STRETCH_POWERS]
    trace = check_lift(g, 2, 13, 12)
    trace_test = [trace[j] for j in STRETCH_POWERS]
    lines = [f"stretch powers: {','.join(map(str, STRETCH_POWERS))}",
             f"stretch A: {','.join(map(str, ac_test))}",
             f"stretch P: {','.join(map(str, trace_test))}"]
    for n in (5, 8, 13, 16, 20):
        base = orbit_base(n, g)
        central = check_lift(g, 2, n, n - 1)
        formal = [i for i, value in enumerate(central) if value == 0]
        equal("stretch formal indices", formal, sorted([2] + list(range(1, n, 2))))
        actual = orbit_hits(base, n, 32 * n)
        equal("stretch formal indices are actual hits",
              [i for i in formal if i in actual], formal)
        lines.append(f"N={n} bits={base.bit_length()} "
                     f"formal={','.join(map(str, formal))} actual={','.join(map(str, actual))}")
    return lines


def independent_modes(amplitudes, length):
    combined = [1] + [0] * length
    for amplitude, reflection in amplitudes:
        mode = [0 if j % 2 else comb(j, j // 2) * reflection**(j // 2) * amplitude**j
                for j in range(length + 1)]
        combined = [sum(comb(j, i) * combined[i] * mode[j - i] for i in range(j + 1))
                    for j in range(length + 1)]
    return combined


def check_d0():
    through = 16
    for a, b in product(range(1, 5), repeat=2):
        actual = independent_modes([(a, -1), (b, 1)], through)
        for s in range(through // 2 + 1):
            t = Fraction(b * b, a * a)
            legendre = sum((-1)**j * comb(s, j)**2 * t**j for j in range(s + 1))
            expected = (-1)**s * comb(2 * s, s) * a**(2 * s) * legendre
            equal("Legendre identity", actual[2 * s], expected)
        equal("Legendre zero pattern", [i for i, m in enumerate(actual) if m == 0],
              [i for i in range(through + 1) if (i % 4 if a == b else i % 2)])

    three = independent_modes([(3, 1), (4, 1), (5, -1)], 48)
    equal("D0 1+1+1 even test values", three[2:9:2], [0, -5772, -864000, 97171620])
    equal("D0 1+1+1 finite even zeros", [i for i in range(0, 49, 2) if not three[i]], [2])
    sidon = {10: (5, 0), -10: (5, 0), 1: (3, 0), -1: (-3, 0), 3: (4, 0), -3: (-4, 0)}
    equal("D0 Sidon literal conditions", len({1 + 1, 1 + 3, 3 + 3}), 3)
    equal("D0 Sidon counterexample", moments(2, sidon, 4)[2:5:2], [0, -6636])

    paired = independent_modes([(1, -1), (1, 1)], 12)
    equal("paired moments", paired[4::4], [-12, 420, -18480])
    cumulants = [paired[8]**d - comb(8, 4) // 2 * paired[4]**(2 * d)
                 for d in range(1, 5)]
    equal("D0 eighth cumulants", cumulants, [-4620, -549360, -30421440, 16067600640])
    return ["D0 Legendre: 16 amplitude pairs, powers through 16",
            "D0 1+1+1: isolated even zero at 2 through 48",
            "D0 Sidon: literal hypotheses allow CT2=0, CT4=-6636 (predicted -5772)",
            "D0 kappa8 at degrees 1,2,3,4: " + ",".join(map(str, cumulants))]


def reject(label, test):
    try:
        test()
    except VerificationError as error:
        equal("mutation failed at its intended check", str(error).split(":")[0], label)
        return
    raise VerificationError(f"mutation was accepted: {label}")


def self_test():
    t, h = (1, 1), (2, 1)
    g = {0: ONE, 1: t, 2: h}
    expected = paired_lags({2: h})
    reject("reversal only", lambda: equal("reversal only",
           convolve(3, g, {-j: value for j, value in g.items()}), expected))
    reject("conjugation only", lambda: equal("conjugation only",
           convolve(3, g, {j: conjugate(value) for j, value in g.items()}), expected))
    reject("wrong outer sign", lambda: equal("wrong outer sign",
           autocorrelation(3, g | {2: (-2, -1)}), expected))
    reject("unaliased trace moments", lambda: check_lift(g, 3, 1, 6))
    reject("wrong local exclusion", lambda: equal("wrong local exclusion",
           [(x, z) for x, z in product(range(7), repeat=2) if (x*x + 3*z*z) % 7 == 0],
           [(0, 0)]))
    reject("wrong orbit hit", lambda: equal("wrong orbit hit", orbit_hits(2, 5, 160), [0]))
    return "self-test: 6 mutations rejected"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()
    try:
        lines = check_short() + check_local() + check_stretch() + check_d0()
        if options.self_test:
            lines.append(self_test())
    except VerificationError as error:
        parser.exit(1, f"verification failed: {error}\n")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
