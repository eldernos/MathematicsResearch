"""Independent exact check for Candidate P (binary digit counts of quadratic and higher-degree algebraic numbers).

Standard library only.  Exact integers and fractions.Fraction; there is NO floating-point number anywhere.  The source
audits itself at start-up and rejects float or complex literals, true division, the math module, dynamic execution,
`assert` statements and any import other than ast, sys and fractions.Fraction.  It imports no project module and reads
no project file: every quantity is recomputed from the definitions in the manuscript.  Predicates use the function
ok(), which raises RuntimeError, so `python -O` executes exactly the same checks and produces byte-identical output.

Run:  python -I -B independent_check.py          (a few tens of seconds)
      python -I -B -O independent_check.py       (identical output)

What the checks are, and what they are not.  They are FINITE CERTIFICATES.  Section 1 brackets pi by Machin's formula.
Section 2 replays the degree-11 Bernstein certificate (beta_2 >= 5633642896/5168950875 > 10899/10000).  Section 3 replays
the mixed-frequency certificate (beta_2 > 1103/1000) and its quadratic-projection sharpening (beta_2 > 110369/100000)
by exact rational arithmetic with explicit Taylor and interpolation margins.  Section 4 replays the cubic
(beta_3 > 1107/1000) and the uniform D >= 4 (beta_D > 223/200) certificates, with the whole exponent range
2/7 <= q <= 1/2 covered by 110 cells.  Section 5 encloses the Abel upper bounds Gamma(1+1/D)^(-D), D = 2, 3, 4.
Section 6 recomputes the doubling-cycle constants kappa(q), the factorial cycle constants kappa_D and the signed
cycle constants.  Section 7 checks the complement carry identity T'_k - T_k = A(k-1-2S(k)) - B exhaustively on binary
words of length 8.  Section 8 derives the leading binary digits of the benchmark numbers by exact bisection and checks
the carry recurrence against the digits, the two ordinary zero-carry examples and finite digit counts.  Section 9
compares the stated decimal constants.  None of this proves an infinite statement: the theorems are Paper proofs
(with Ridout 1957 as External input) and, for the conditional quadratic statement, Kernel-verified in Lean 4 (see
VERIFICATION.md).  Finite digit counts are finite measurements only.
"""

import ast
import sys
from fractions import Fraction

COUNT = [0]


def audit_source(path):
    with open(path, encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise SystemExit("audit: float or complex literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: true division")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: augmented true division")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "__import__", "round"}:
            raise SystemExit("audit: forbidden name " + node.id)
        if isinstance(node, ast.Import) and any(a.name not in {"ast", "sys"} for a in node.names):
            raise SystemExit("audit: unexpected import")
        if isinstance(node, ast.ImportFrom) and not (
            node.module == "fractions" and [a.name for a in node.names] == ["Fraction"]
        ):
            raise SystemExit("audit: unexpected from-import")
        if isinstance(node, ast.Assert):
            raise SystemExit("audit: assert statement")


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        raise RuntimeError("check failed: " + msg)


def F(a, b=1):
    return Fraction(a, b)


def qdiv(a, b):
    a = Fraction(a)
    b = Fraction(b)
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ffloor(x):
    x = Fraction(x)
    return x.numerator // x.denominator


# ---------------------------------------------------------------------------------------------------------------
# 1. pi
# ---------------------------------------------------------------------------------------------------------------

def arctan_partial(inverse, terms):
    return sum(F((-1) ** j, (2 * j + 1) * inverse ** (2 * j + 1)) for j in range(terms))


def pi_bracket():
    # Machin: pi = 16 atan(1/5) - 4 atan(1/239); alternating-series endpoints.
    lower = 16 * arctan_partial(5, 12) - 4 * arctan_partial(239, 5)
    upper = 16 * arctan_partial(5, 13) - 4 * arctan_partial(239, 4)
    return lower, upper


PI_LO = F(3141592653589793, 10 ** 15)
PI_HI = PI_LO + F(1, 10 ** 15)
COS_ERROR = F(1, 10 ** 14)


def section1():
    # tan(4 atan(1/5)) = 120/119 and tan(4 atan(1/5) - atan(1/239)) = 1, so the angle is pi/4.
    t = F(1, 5)
    t2 = qdiv(2 * t, 1 - t * t)
    t4 = qdiv(2 * t2, 1 - t2 * t2)
    ok(t4 == F(120, 119), "tan(4 atan(1/5)) = 120/119")
    ok(qdiv(t4 - F(1, 239), 1 + t4 * F(1, 239)) == 1, "tan(4 atan(1/5) - atan(1/239)) = 1")
    lower, upper = pi_bracket()
    ok(lower < upper, "pi bracket ordered")
    ok(PI_LO < lower and upper < PI_HI, "tight pi bracket")
    ok(upper < F(355, 113), "pi < 355/113")
    ok(lower > F(314159, 100000), "pi > 3.14159")
    # the angle 4 atan(1/5) lies in (0, pi/2): atan(x) < x
    ok(F(4, 5) < qdiv(lower, 2), "4 atan(1/5) < pi/2")
    ok(F(2 ** 22, factorial(22)) + qdiv(PI_HI - PI_LO, 2) < COS_ERROR, "cosine error certificate")
    print("1. pi enclosed: 3141592653589793e-15 < pi < 3141592653589794e-15 (Machin), pi < 355/113")


def factorial(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


# ---------------------------------------------------------------------------------------------------------------
# 2. degree-11 Bernstein certificate
# ---------------------------------------------------------------------------------------------------------------

def binom(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k))


def poly_add(left, right):
    result = [0] * max(len(left), len(right))
    for poly in (left, right):
        for index, coefficient in enumerate(poly):
            result[index] += coefficient
    return result


def poly_scale(poly, factor):
    return [c * factor for c in poly]


def poly_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def chebyshev(first, degree):
    # first = [1] -> T0, [0,1] -> T1 ; for U use [0,2] as U1
    polys = [[1], first]
    for _ in range(2, degree + 1):
        polys.append(poly_add(poly_mul([0, 2], polys[-1]), poly_scale(polys[-2], -1)))
    return polys


def bernstein_unit(poly):
    """Bernstein coefficients on [0,1] of u -> poly(2u - 1)."""
    transformed = [0]
    for coefficient in reversed(poly):
        transformed = poly_add(poly_mul(transformed, [-1, 2]), [coefficient])
    degree = len(poly) - 1
    return [sum(F(transformed[j] * binom(i, j), binom(degree, j)) for j in range(i + 1)) for i in range(degree + 1)]


def certify_nonnegative(poly, depth):
    """Cover [-1,1] by dyadic cells whose Bernstein coefficients are all >= 0; return the number of cells."""
    pending = [(bernstein_unit(poly), 0)]
    leaves = 0
    while pending:
        coefficients, level = pending.pop()
        if min(coefficients) >= 0:
            leaves += 1
            continue
        ok(level < depth, "Bernstein subdivision exhausted")
        left, right = [coefficients[0]], [coefficients[-1]]
        while len(coefficients) > 1:
            coefficients = [qdiv(a + b, 2) for a, b in zip(coefficients, coefficients[1:])]
            left.append(coefficients[0])
            right.append(coefficients[-1])
        pending.extend(((left, level + 1), (right[::-1], level + 1)))
    return leaves


def section2():
    a = (137180, 264301, 236451, 195951, 149755, 104756, 66280, 37233, 18024, 7141, 2090, 345)
    cap = 390330
    degree = len(a) - 1
    ok(degree == 11 and min(a) >= 0 and cap > 0, "degree-11 data")
    # W(t) = sum (-1)^k a_k cos(k pi t) = sum a_k T_k(x), x = -cos(pi t) in [-1,1]
    first_kind = chebyshev([0, 1], degree)
    cosine = [0]
    for k, ak in enumerate(a):
        cosine = poly_add(cosine, poly_scale(first_kind[k], ak))
    # (sum_{k odd} a_k sin(k pi t))^2 = (1-x^2) Q(x)^2, Q = sum_{k odd} a_k U_{k-1}(x)
    second_kind = chebyshev([0, 2], degree - 1)
    quotient = [0]
    for k in range(1, degree + 1, 2):
        quotient = poly_add(quotient, poly_scale(second_kind[k - 1], a[k]))
    slack = poly_add([cap * cap], poly_scale(poly_mul([1, 0, -1], poly_mul(quotient, quotient)), -1))
    cells_cos = certify_nonnegative(cosine, 14)
    cells_sin = certify_nonnegative(slack, 14)
    ok(cells_cos == 8 and cells_sin == 14, "cell counts 8 and 14")
    # L = sum of even coefficients + cap ; integral of G over [0,1] bounded below with pi < 355/113
    even_sum = sum(a[0::2])
    big_l = even_sum + cap
    ok(big_l == 1000110, "L = 1000110")
    pi_hi = F(355, 113)
    integral = sum(qdiv(qdiv(2 * a[k], k), pi_hi) for k in range(1, degree + 1, 2))
    mass_sq = 1 + qdiv(integral - a[0], big_l)
    ok(mass_sq == F(5633642896, 5168950875), "exact lower bound 5633642896/5168950875")
    ok(mass_sq > F(10899, 10000), "m^2/kappa > 10899/10000")
    print("2. Degree-11 Bernstein: %d cosine cells, %d sine cells; beta_2 >= 5633642896/5168950875 > 10899/10000" % (cells_cos, cells_sin))


# ---------------------------------------------------------------------------------------------------------------
# 3. mixed-frequency certificate and quadratic projection
# ---------------------------------------------------------------------------------------------------------------

SMALL_COS = {}


def small_cosine(angle):
    """Taylor approximation (11 terms) of cos(pi * angle), 0 <= angle <= 1/2, with PI_LO."""
    if angle in SMALL_COS:
        return SMALL_COS[angle]
    square = (PI_LO * angle) ** 2
    term = result = F(1)
    for k in range(1, 11):
        term = qdiv(-term * square, 2 * k * (2 * k - 1))
        result += term
    SMALL_COS[angle] = result
    return result


def cosine_at_pi_multiple(angle):
    reduced = abs((angle + 1) % 2 - 1)
    if reduced > F(1, 2):
        return -small_cosine(1 - reduced)
    return small_cosine(reduced)


POSITIVE = ((2, 304807), (4, 146944), (6, 82277), (8, 35120), (10, 12637), (12, 935))
# (2*frequency, phase, sign, weight)
NEGATIVE = ((5, F(-1, 8), -1, 124769), (2, F(0), 1, 271088), (6, F(0), -1, 69336), (9, F(0), 1, 15154),
            (10, F(0), 1, 104154), (6, F(1, 8), -1, 50540), (14, F(1, 8), -1, 56954), (18, F(1, 8), 1, 16808),
            (19, F(1, 8), 1, 5199), (22, F(1, 8), -1, 4229))
CONSTANT = 135600
ENVELOPE = 1000200
DIVISIONS = 1024


def cosine_sum_check(terms, base, last_index):
    deviation = COS_ERROR * sum(abs(w) for _, _, w in terms)
    second = PI_HI ** 2 * sum(abs(w) * f ** 2 for f, _, w in terms)
    margin = deviation + qdiv(second, 8 * DIVISIONS ** 2)
    for j in range(last_index + 1):
        value = base + sum(w * cosine_at_pi_multiple(f * F(j, DIVISIONS) + phase) for f, phase, w in terms)
        ok(value >= margin, "cosine sum nonnegative at grid node %d" % j)


def modes_integral_lower():
    total = F(0)
    for f2, phase, sign, weight in NEGATIVE:
        sine = sign * cosine_at_pi_multiple(F(1, 2) - F(f2, 4)) - COS_ERROR
        cosine = cosine_at_pi_multiple(phase) - COS_ERROR
        ok(sine > 0 and cosine > 0, "positive integral factors")
        total += qdiv(4 * weight * sine * cosine, PI_HI * f2)
    return total


def section3():
    frequencies = [(F(f), F(0), w) for f, w in POSITIVE]
    frequencies += [(F(f2, 2), F(0), -w) for f2, _, _, w in NEGATIVE]
    cosine_sum_check(frequencies, CONSTANT, DIVISIONS)
    envelope_terms = [(F(f2, 2), phase - F(f2, 4), sign * weight) for f2, phase, sign, weight in NEGATIVE]
    cosine_sum_check(envelope_terms, ENVELOPE - CONSTANT - sum(w for _, w in POSITIVE), 2 * DIVISIONS)
    integral = modes_integral_lower()
    ok(integral - CONSTANT > ENVELOPE * F(103, 1000), "mixed-frequency excess > 0.103")
    ok(qdiv(integral - CONSTANT, ENVELOPE) > F(103, 1000), "beta_2 - 1 > 103/1000")
    # quadratic projection: merge the two frequency-3 modes (weights 69336 and 50540, phases 0 and pi/8)
    extra, wa, wb = 2260, 69336, 50540
    cos_cap = F(924, 1000)
    ok(cosine_at_pi_multiple(F(1, 8)) + COS_ERROR < cos_cap, "cos(pi/8) < 0.924")
    ok((wa + extra) ** 2 + wb * wb + 2 * (wa + extra) * wb * cos_cap < (wa + wb) ** 2, "merged frequency-3 projection")
    lower = qdiv(integral - CONSTANT + qdiv(2 * extra, 3 * PI_HI), ENVELOPE + extra)
    ok(lower > F(10369, 100000), "beta_2 - 1 > 10369/100000")
    print("3. Mixed frequencies: %d positivity nodes, %d envelope nodes; beta_2 > 1103/1000, then > 110369/100000"
          % (DIVISIONS + 1, 2 * DIVISIONS + 1))


# ---------------------------------------------------------------------------------------------------------------
# 4. cubic and D >= 4 certificates
# ---------------------------------------------------------------------------------------------------------------

SCALE = 10 ** 7
POWER_CACHE = {}


def power_floor(x, exponent):
    """floor(SCALE * x**exponent) for rational x in (0,2) and rational exponent in (0,1], integers only."""
    key = (x, exponent)
    if key in POWER_CACHE:
        return POWER_CACHE[key]
    p, q = exponent.numerator, exponent.denominator
    target = SCALE ** q * x.numerator ** p
    divisor = x.denominator ** p
    low, high = 0, 2 * SCALE
    ok(0 <= target < high ** q * divisor, "power bracket")
    while high - low > 1:
        mid = (high + low) // 2
        if mid ** q * divisor <= target:
            low = mid
        else:
            high = mid
    POWER_CACHE[key] = low
    return low


def square_coefficients(vector):
    return [(1 if k == 0 else 2) * sum(a * b for a, b in zip(vector, vector[k:])) for k in range(len(vector))]


def sine_cap(weights):
    # P(y) = w1 y + w3 (3y - 4y^3) + w5 (5y - 20 y^3 + 16 y^5), y = sin(pi t) in [0,1]; grid i/256
    a, b, c = weights
    linear, cubic, quintic = a + 3 * b + 5 * c, -4 * b - 20 * c, 16 * c
    n = 256
    top = max(abs(linear * i * n ** 4 + cubic * i ** 3 * n ** 2 + quintic * i ** 5) for i in range(n + 1))
    return F(top, n ** 5) + F(6 * abs(cubic) + 20 * abs(quintic), 8 * n * n)


def coupled_bound(coefficients, defect, q_low, q_high):
    """Upper bound for SCALE times the integral of W against eta * eta-tilde under the mass hypothesis."""
    bound = coefficients[0] * (1 + power_floor(1 + defect, q_high))
    bound += sum(coefficients[2::2]) * (1 + power_floor(defect, q_low))
    slopes = []
    for k in range(1, len(coefficients), 2):
        weight = coefficients[k]
        z_low = qdiv(2, k * PI_HI)
        z_high = qdiv(2, k * PI_LO)
        left, right = z_low - defect, z_high + defect
        ok(0 < left < right < 1, "chord domain")
        lo, hi = power_floor(left, q_high), power_floor(right, q_high)
        slope = ffloor(qdiv(hi - lo, right - left))
        intercept = min(lo - slope * left, hi - slope * right)
        ok(slope >= 0, "increasing chord")
        bound -= weight * (intercept + slope * z_low)
        slopes.append(weight * slope)
    return bound + defect * sine_cap(slopes)


def ceil_int(x):
    return -ffloor(-Fraction(x))


def section4():
    cubic = square_coefficients([2, 4, 5, 6, 5, 4, 2])
    fourth = square_coefficients([2, 4, 5, 5, 4, 2])
    ok(cubic == [126, 232, 186, 128, 72, 32, 8], "cubic |v-hat|^2 coefficients")
    ok(fourth == [90, 162, 120, 72, 32, 8], "quartic |v-hat|^2 coefficients")
    b3 = coupled_bound(cubic, F(107, 1000), F(2, 3), F(2, 3))
    ok(b3 < 0, "cubic certificate contradicts positivity")
    cubic_value = ceil_int(b3)
    ok(cubic_value <= -222029, "cubic scaled bound <= -222029")
    mesh = 512
    first, last = 2 * mesh // 7, mesh // 2
    ok(F(first, mesh) <= F(2, 7) and F(last, mesh) == F(1, 2), "cells cover 2/7 <= q <= 1/2")
    worst = None
    for i in range(first, last):
        value = coupled_bound(fourth, F(115, 1000), F(i, mesh), F(i + 1, mesh))
        if worst is None or value > worst:
            worst = value
    ok(last - first == 110, "110 exponent cells")
    ok(worst < 0, "uniform D>=4 certificate contradicts positivity")
    quartic_value = ceil_int(worst)
    ok(quartic_value <= -1035080, "D>=4 scaled bound <= -1035080")
    # the grouping exponents 2k/D with D = 4k + r, 0 <= r <= 3, lie in [2/7, 1/2] for every k >= 1
    for k in range(1, 40):
        for r in range(4):
            if 4 * k + r >= 4:
                q = F(2 * k, 4 * k + r)
                ok(F(2, 7) <= q <= F(1, 2), "grouping exponent range")
    print("4. Cubic: beta_3 > 1107/1000 (scaled bound %d); D>=4: beta_D > 223/200 over %d cells (scaled bound %d)"
          % (cubic_value, last - first, quartic_value))


# ---------------------------------------------------------------------------------------------------------------
# 5. Abel upper bounds
# ---------------------------------------------------------------------------------------------------------------

def gamma_enclosure(degree, cutoff):
    t = cutoff ** degree
    term = cutoff
    total = F(0)
    upper = None
    for j in range(130):
        total += qdiv(term, degree * j + 1)
        if j == 128:
            upper = total
        term = qdiv(-term * t, j + 1)
    upper += qdiv(F(1, 2 ** ffloor(t)), degree * cutoff ** (degree - 1))
    return total, upper


def section5():
    out = {}
    for degree, cutoff in ((2, F(5)), (3, F(3)), (4, F(9, 4))):
        low, high = gamma_enclosure(degree, cutoff)
        ok(0 < low < high, "gamma enclosure ordered")
        lo = qdiv(1, high ** degree)
        hi = qdiv(1, low ** degree)
        out[degree] = (lo, hi)
    unit = 10 ** 5
    ok(ffloor(unit * out[2][0]) == ffloor(unit * out[2][1]) == 127323, "D=2 in [1.27323, 1.27324)")
    ok(ffloor(unit * out[3][0]) == ffloor(unit * out[3][1]) == 140435, "D=3 in [1.40435, 1.40436)")
    ok(ffloor(unit * out[4][0]) == ffloor(unit * out[4][1]) == 148154, "D=4 in [1.48154, 1.48155)")
    # D = 2: Gamma(3/2) = sqrt(pi)/2, so Gamma(3/2)^(-2) = 4/pi
    ok(qdiv(4, PI_HI) < out[2][1] and out[2][0] < qdiv(4, PI_LO), "D=2 value agrees with 4/pi")
    # limsup constants (kappa * Abel)^(1/D)
    lo2, hi2 = out[2]
    ok(F(15957, 10000) ** 2 < 2 * lo2 and 2 * hi2 < F(15958, 10000) ** 2, "sqrt(8/pi) in (1.5957, 1.5958)")
    lo3, hi3 = out[3]
    ok(F(1615, 1000) ** 3 < 3 * lo3 and 3 * hi3 < F(1616, 1000) ** 3, "3^(1/3)/Gamma(4/3) in (1.615, 1.616)")
    lo4, hi4 = out[4]
    ok(F(20534, 10000) ** 4 < 12 * lo4 and 12 * hi4 < F(20535, 10000) ** 4, "12^(1/4)/Gamma(5/4) in (2.0534, 2.0535)")
    # lower bounds beta_D > ... stay below the Abel witnesses
    ok(F(110369, 100000) < lo2, "beta_2 lower bound below Abel witness 4/pi")
    ok(F(1107, 1000) < lo3 and F(223, 200) < lo4, "beta_3, beta_4 lower bounds below Abel witnesses")
    print("5. Abel witnesses: 4/pi in [1.27323,1.27324), D=3 in [1.40435,1.40436), D=4 in [1.48154,1.48155)")


# ---------------------------------------------------------------------------------------------------------------
# 6. cycle constants
# ---------------------------------------------------------------------------------------------------------------

def totient(n):
    r = 0
    for i in range(1, n + 1):
        a, b = n, i
        while b:
            a, b = b, a % b
        if a == 1:
            r += 1
    return r


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def periodic_cycles(residues, step):
    seen = set()
    cycles = []
    for s in residues:
        path = []
        x = s
        while x not in path:
            path.append(x)
            x = step(x)
        cycle = path[path.index(x):]
        key = frozenset(cycle)
        if key not in seen:
            seen.add(key)
            cycles.append(cycle)
    return cycles


def kappa_cycles(q):
    """2/q times the least mean of a cycle of doubling on {1,...,q}, q representing zero."""
    cycles = periodic_cycles(range(1, q + 1), lambda r: (2 * r - 1) % q + 1)
    ok(sum(len(c) for c in cycles) == q, "doubling is a permutation of {1..q} for odd q")
    best = min(F(sum(c), len(c)) for c in cycles)
    zero = [c for c in cycles if q in c][0]
    return F(2, q) * best, best, F(sum(zero), len(zero))


def kappa_totient(q):
    phi = totient(q)

    def rep(s, i):
        return (s * 2 ** i + q - 1) % q + 1

    best = min(sum(rep(s, i) for i in range(phi)) for s in range(q))
    return F(2 * best, q * phi)


def least_mean(residues, step, weight):
    cycles = periodic_cycles(residues, step)
    return min(F(sum(weight(r) for r in c), len(c)) for c in cycles)


def section6():
    ok(kappa_cycles(1)[0] == 2 and kappa_totient(1) == 2, "kappa(1) = 2")
    ok(kappa_cycles(9)[0] == 1 and kappa_totient(9) == 1, "kappa(9) = 1")
    ok(kappa_cycles(3)[0] == 1 and kappa_cycles(5)[0] == 1 and kappa_cycles(7)[0] == F(2, 3), "kappa(3), kappa(5), kappa(7)")
    count = 0
    for q in range(1, 302, 2):
        value, best, zero_mean = kappa_cycles(q)
        ok(value == kappa_totient(q), "cycle and totient-walk definitions agree, q=%d" % q)
        ok(value > 0, "kappa positive")
        if q > 1:
            ok(zero_mean > best, "zero cycle has strictly larger mean for q>1, q=%d" % q)
        count += 1
    # factorial cycles: multiplication by 2 modulo D!, zero weighted D!, least positive representative otherwise
    kd = {}
    for degree, modulus in ((2, 2), (3, 6), (4, 24)):
        kd[degree] = least_mean(range(modulus), lambda x: (2 * x) % modulus, lambda r: r if r > 0 else modulus)
    ok(kd == {2: 2, 3: 3, 4: 12}, "kappa_2 = 2, kappa_3 = 3, kappa_4 = 12")
    ok(sorted(tuple(sorted(c)) for c in periodic_cycles(range(6), lambda x: (2 * x) % 6)) == [(0,), (2, 4)], "cycles mod 6")
    ok(sorted(tuple(sorted(c)) for c in periodic_cycles(range(24), lambda x: (2 * x) % 24)) == [(0,), (8, 16)], "cycles mod 24")
    # signed cycle weights min(r, L - r) on residues prime to q
    def signed(base, modulus, q):
        residues = [r for r in range(modulus) if gcd(r, q) == 1]
        return least_mean(residues, lambda x: (base * x) % modulus, lambda r: min(r, modulus - r))

    m_ternary = signed(3, 8, 2)
    ok(m_ternary == 2 and F(2 * 2, 4 * 1) == 1, "ternary middle digit: mean 2, kappa = 1")
    m_quaternary = signed(4, 18, 3)
    ok(m_quaternary == F(14, 3) and qdiv(3 * m_quaternary, 9 * 4) == F(7, 18), "quaternary interior digits: mean 14/3, kappa = 7/18")
    m_fifth = signed(2, 10, 5)
    ok(m_fifth == 3 and qdiv(3, 5) == F(3, 5), "1/sqrt(5): cycle (2,4,8,6), mean 3, kappa = 3/5")
    ok(sorted(tuple(sorted(c)) for c in periodic_cycles([1, 2, 3, 4, 6, 7, 8, 9], lambda x: (2 * x) % 10)) == [(2, 4, 6, 8)],
       "single cycle (2,4,8,6) modulo 10")
    # ternary multiplication by 5: a digit a with carries c (before) and h (after) outputs 5a + h - 3c; keep outputs avoiding 1
    edges = {c: [(d, h) for d in (0, 2) for h in range(5) if 5 * d + h - 3 * c in (0, 2)] for c in range(5)}
    triples = set()
    for start in edges:
        for d1, c1 in edges[start]:
            for d2, c2 in edges[c1]:
                for d3, _ in edges[c2]:
                    triples.add((d1, d2, d3))
    ok(triples == {(0, 0, 0), (2, 2, 2), (0, 2, 0), (2, 0, 2)}, "ternary x5: every avoiding triple has equal end digits")
    print("6. kappa(q) by cycles equals the totient-walk definition for %d odd q <= 301; kappa(1)=2, kappa(9)=1; "
          "kappa_2,3,4 = 2,3,12; ternary 1, quaternary 7/18, 1/sqrt5 3/5; ternary x5 avoiding triples" % count)


# ---------------------------------------------------------------------------------------------------------------
# 7. complement carry identity
# ---------------------------------------------------------------------------------------------------------------

def square_counts(bits):
    positions = [i for i, bit in enumerate(bits, 1) if bit]
    counts = [0] * (2 * len(bits) + 2)
    for i in positions:
        for j in positions:
            counts[i + j] += 1
    return counts


def section7():
    length = 8
    horizon = 2 * length
    checked = 0
    for mask in range(1 << length):
        bits = [(mask >> (length - 1 - i)) & 1 for i in range(length)]
        a = [0] + bits + [0] * length
        z = [0] + [1 - bit for bit in a[1:]]
        r = square_counts(bits + [0] * length)
        rz = square_counts(z[1:])
        ones = sum(bits)
        for lead, lin in ((1, 2), (1, -3), (2, 1), (9, -4)):
            other_lin = -2 * lead - lin
            for k in range(length + 1):
                tail = sum(F(lead * r[j] + lin * a[j], 1 << (j - k)) for j in range(k + 1, horizon + 1))
                other = sum(F(lead * rz[j] + other_lin * z[j], 1 << (j - k)) for j in range(k + 1, horizon + 1))
                # for j > horizon the complementary bits are all 1 and the square coefficient is j - 1 - 2*ones
                other += F(lead * (horizon + 1 - 2 * ones) + other_lin, 1 << (horizon - k))
                ok(other - tail == lead * (k - 1 - 2 * sum(bits[:k])) - lin, "complement identity")
                checked += 1
    print("7. Complement carry identity T'_k - T_k = A(k-1-2S(k)) - B: %d exact instances (all words of length 8, 4 polynomials, 9 cuts)" % checked)


# ---------------------------------------------------------------------------------------------------------------
# 8. digits of the benchmark numbers
# ---------------------------------------------------------------------------------------------------------------

def root_bits(poly, nbits, lo_int, hi_int):
    """Fractional binary digits (list of nbits ints) of the unique root of the increasing polynomial on [lo, hi]."""
    degree = len(poly) - 1

    def negative(m):
        return sum(c * m ** h * (1 << (nbits * (degree - h))) for h, c in enumerate(poly)) < 0

    lo, hi = lo_int << nbits, hi_int << nbits
    ok(negative(lo) and not negative(hi), "sign change on the starting interval")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if negative(mid):
            lo = mid
        else:
            hi = mid
    ok(not negative(lo + 1) and negative(lo), "bisection bracket")
    fractional = lo - ((lo >> nbits) << nbits)
    return [(fractional >> (nbits - 1 - i)) & 1 for i in range(nbits)], lo >> nbits


NUMBERS = (
    ("BC-01 sqrt(2)", [-2, 0, 1], 1, 2, 2),
    ("BC-04 golden ratio", [-1, -1, 1], 1, 2, 2),
    ("BC-05 cube root of 2", [-2, 0, 0, 1], 1, 2, 3),
    ("BC-06 plastic constant", [-1, -1, 0, 1], 1, 2, 3),
    ("BC-07 sqrt(2)+sqrt(3)", [1, 0, -10, 0, 1], 3, 4, 4),
    ("fourth root of 2", [-2, 0, 0, 0, 1], 1, 2, 4),
)


def carries_and_square(bits, a_lead, b_lin, c_const, horizon, cuts):
    """T_k by the recurrence for the quadratic a_lead y^2 + b_lin y + c_const; compare with the digit tail sums."""
    n = len(bits)
    digits = [0] + bits
    r = [0] * (n + 2)
    positions = [i for i in range(1, n + 1) if digits[i]]
    for i in positions:
        for j in positions:
            if i + j <= n + 1:
                r[i + j] += 1
    t = [-c_const]
    for k in range(1, cuts + 1):
        t.append(2 * t[-1] - a_lead * r[k] - b_lin * digits[k])
    for k in range(cuts + 1):
        partial = sum(F(a_lead * r[j] + b_lin * digits[j], 1 << (j - k)) for j in range(k + 1, horizon + 1))
        ok(abs(t[k] - partial) < F(1, 2 ** 100), "carry recurrence equals digit tail, k=%d" % k)
    return t


def ordinary_zero_cut(bits_x, a1, a_lead, b_lin, c_const, limit):
    """Signed run-end expansion y = x - a_1 = sum (a_{i+1}-a_i) 2^-i; ordinary cuts k (k not in E or 2E) with U_k = 0."""
    n = len(bits_x)
    a = [0] + bits_x
    w = [0] + [a[i + 1] - a[i] for i in range(1, n)]
    support = set(i for i in range(1, n) if w[i] != 0)
    r = [0] * (n + 1)
    for i in support:
        for j in support:
            if i + j <= n - 1:
                r[i + j] += w[i] * w[j]
    u = [-c_const]
    for k in range(1, limit + 1):
        u.append(2 * u[-1] - a_lead * r[k] - b_lin * w[k])
    horizon = n - 2
    for k in range(limit + 1):
        partial = sum(F(a_lead * r[j] + b_lin * w[j], 1 << (j - k)) for j in range(k + 1, horizon + 1))
        ok(abs(u[k] - partial) < F(1, 2 ** 100), "signed carry equals tail, k=%d" % k)
    doubles = set(2 * i for i in support)
    zeros = [k for k in range(1, limit + 1) if k not in support and k not in doubles and u[k] == 0]
    return zeros, u


def section8():
    nbits = 1100
    sanity = 0
    rows = []
    bits_of = {}
    for name, poly, lo, hi, degree in NUMBERS:
        bits, integer = root_bits(poly, nbits, lo, hi)
        bits_of[name] = bits
        ones = 0
        for count in range(1, nbits + 1):
            ones += bits[count - 1]
            zeros = count - ones
            if count >= 64:
                # finite measurement: C_e(N)^D vs the stated limit constants times N (D=2: 2*110369/100000, D=3: 3*1107/1000, ...)
                const = {2: F(220738, 100000), 3: F(3321, 1000), 4: F(669, 50)}[degree]
                ok(ones ** degree > const * count and zeros ** degree > const * count, "finite digit counts exceed the limit constant, %s N=%d" % (name, count))
                sanity += 1
        rows.append((name, integer, sum(bits), nbits - sum(bits)))
    # carry recurrence on the quadratic roots (fractional parts): sqrt2-1: y^2+2y-1 ; phi-1: y^2+y-1
    bits, _ = root_bits([-2, 0, 1], 700, 1, 2)
    t = carries_and_square(bits, 1, 2, -1, 640, 120)
    ok(min(t[1:]) >= 0 and t[0] == 1, "sqrt(2)-1: carries nonnegative, T_0 = 1")
    bits_phi, _ = root_bits([-1, -1, 1], 700, 1, 2)
    t2 = carries_and_square(bits_phi, 1, 1, -1, 640, 120)
    ok(min(t2[1:]) >= 0 and t2[0] == 1, "phi-1: carries nonnegative, T_0 = 1")
    # complement: 1 - (sqrt2 - 1) = 2 - sqrt2 : y^2 - 2y + 1... use identity with B' = -2A - B, C' = A + B + C
    comp = [1 - b for b in bits]
    t_comp = carries_and_square(comp, 1, -2 - 2, 1 + 2 - 1, 640, 120)
    for k in range(0, 121):
        s = sum(bits[:k])
        ok(t_comp[k] - t[k] == 1 * (k - 1 - 2 * s) - 2, "complement identity on the digits of sqrt(2)-1, k=%d" % k)
    # ordinary zero-carry examples in the signed run-end expansion
    zeros_sqrt2, _ = ordinary_zero_cut(bits, 0, 1, 2, -1, 40)
    ok(17 in zeros_sqrt2 and zeros_sqrt2[0] == 17, "sqrt(2): the first ordinary cut with zero signed carry is 17")
    # phi - 1 = 0.1001111...: a_1 = 1, y = x - 1 satisfies y^2 + 3y + 1 = 0
    zeros_phi, _ = ordinary_zero_cut(bits_phi, 1, 1, 3, 1, 40)
    ok(5 in zeros_phi and 4 in zeros_phi, "phi: the ordinary cuts 4 and 5 both have zero signed carry")
    print("8. Digits by exact bisection (%d bits each); finite counts exceed the limit constants at %d checked prefixes" % (nbits, sanity))
    for name, integer, ones, zeros in rows:
        print("   %-24s integer part %d, first %d digits: %d ones, %d zeros" % (name, integer, nbits, ones, zeros))
    print("   carries of sqrt(2)-1 and phi-1: recurrence = digit tail for k <= 120; complement identity on digits; ordinary zero carries at cut 17 (sqrt 2), 5 (phi)")


# ---------------------------------------------------------------------------------------------------------------
# 9. decimal constants
# ---------------------------------------------------------------------------------------------------------------

def decimal_between(value, power, low, high, scale, name):
    ok(F(low, scale) ** power < value < F(high, scale) ** power, name)


def section9():
    big_b = F(110369, 100000)
    decimal_between(F(21798, 10000), 2, 1476414, 1476415, 10 ** 6, "sqrt(21798/10000) = 1.476414...")
    decimal_between(F(220738, 100000), 2, 1485725, 1485726, 10 ** 6, "sqrt(220738/100000) = 1.485725...")
    decimal_between(F(1103, 500), 2, 148526, 148527, 10 ** 5, "sqrt(1103/500) > 1.48526")
    decimal_between(F(3321, 1000), 3, 149195, 149196, 10 ** 5, "(3321/1000)^(1/3) > 1.49195")
    decimal_between(F(669, 50), 4, 191255, 191256, 10 ** 5, "(669/50)^(1/4) > 1.91255")
    ok(F(105056, 100000) ** 2 < big_b, "sqrt(B) > 1.05056")
    ok(F(81376, 100000) ** 2 < qdiv(3 * big_b, 5), "sqrt(3B/5) > 0.81376")
    ok(F(7071, 10000) ** 2 < qdiv(3 * big_b, 5), "sqrt(3B/5) > 0.7071 > 1/sqrt(2) - 0.0001")
    h_upper = 1 + qdiv(1, 4 * PI_LO * (PI_LO + 1))
    ok(2 < 2 * h_upper < F(203843, 100000), "2H < 2.03843")
    ok(2 * h_upper < F(21798, 10000), "previous threshold squared 2H < 21798/10000")
    ok(F(142773, 100000) ** 2 < 2 * (1 + qdiv(1, 4 * PI_HI * (PI_HI + 1))) and 2 * h_upper < F(142774, 100000) ** 2, "sqrt(2H) in (1.42773, 1.42774)")
    ok(F(21798, 10000) == 2 * F(10899, 10000), "21798/10000 = kappa(1) * 10899/10000")
    ok(F(220738, 100000) == 2 * big_b, "220738/100000 = kappa(1) * B")
    ok(F(3321, 1000) == 3 * F(1107, 1000) and F(669, 50) == 12 * F(223, 200), "kappa_3 * 1107/1000 and kappa_4 * 223/200")
    ok(F(10899, 10000) < F(1103, 1000) < big_b, "10899/10000 < 1103/1000 < 110369/100000")
    print("9. Decimal constants confirmed: 1.476414, 1.485725, 1.48526, 1.49195, 1.91255, 1.05056, 0.81376, 1.42773")


def main():
    audit_source(__file__)
    section1()
    section2()
    section3()
    section4()
    section5()
    section6()
    section7()
    section8()
    section9()
    print("independent checks run: %d" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
