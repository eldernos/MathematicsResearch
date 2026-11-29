"""Phase 28 Track B. Run with python -B. All enclosures use exact arithmetic."""

import ast
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, comb, factorial, floor, isqrt, lcm
from pathlib import Path
from time import perf_counter_ns
import tracemalloc


# Frozen integer proposals on the Chebyshev scale 2**60. The first two are
# from GF-63's candidate generator. Only the checks below certify them.
C2 = (
    823171984597902848, -277562764448943744, 43891035681910224,
    -6970077728057772, 1113173915847738, -178358404890487, 28628359793831,
    -4600003486693, 739647416708, -118992049833, 19151166136, -3083406566,
    496601116, -80003554, 12892790, -2078210, 334868, -53521, 8686, -2134, 629,
)
C3 = (
    831357344369122048, -272904819516437024, 41264568230349408,
    -6261483921253962, 958619998303294, -147653994959241, 22827148098229,
    -3537348490159, 549040227630, -85320585291, 13271612514, -2066086241,
    321872551, -50175478, 7826749, -1221553, 190549, -29279, 4637, -1500, 505,
)
H4 = (
    856442221257050368, -255663225194552256, 35159760107349208,
    -4860950487772183, 682182275213330, -96928683277206, 13893402181122,
    -2003611802684, 290215611348, -42175654742, 6145236486,
)
U4 = (
    842408025831541632, -266302446321397056, 37938794606780728,
    -5374843003504788, 767979935922673, -110643970049691, 16037288593839,
    -2334374613106, 340825720881, -49876983670, 7312716938,
)
H6 = (
    834257937260413056, -271236386916345376, 40347428217073840,
    -6013310966500494, 904747987449153, -137075122368008, 20859768534542,
    -3183497286764, 486813240473, -74553410250, 11431215437,
)
H3 = (
    867192052249612928, -247948883679151904, 32769875280068516,
    -4337257095114794, 581805127909134, -79044336190689, 10845646519109,
    -1499054303671, 208328072935, -29073585511, 4071021591,
)
BARRIERS = (
    (3, Q(3, 4), Q(969123, 1000000), (
        849535906065319808, -261523359419793408, 36140641558307560,
        -4935010705599607, 677637923377610, -93764698381558, 13058024535441,
        -1827420720084, 256685337195, -36158457161, 5105425899,
    )),
    (6, Q(7, 8), Q(31053, 31250), (
        828966405525049088, -275152738670332128, 41457287154314624,
        -6232098141820220, 943462452562887, -143610533985615, 21935830231585,
        -3358056585685, 514861137917, -79031113448, 12142832082,
    )),
    (10, Q(13, 14), Q(498667, 500000), (
        821899507061503360, -278766272122308064, 43985655799920288,
        -6954969273914038, 1105385260114263, -176220444508698, 28140076930597,
        -4498030415444, 719456414664, -115133475596, 18432209073,
    )),
)
GRID = 256
SCALE = 1 << 96
REGIMES = (
    (11, 220, Q(93, 100), Q(3, 4), Q(17, 40), Q(31, 800), Q(1, 5000)),
    (7, 84, Q(22, 25), Q(1, 2), Q(37, 100), Q(27, 400), Q(1, 1000)),
)


def zero_float_audit():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    forbidden_names = {"float", "complex", "Decimal", "eval", "exec", "__import__"}
    allowed_imports = {
        "ast", "fractions", "functools", "itertools", "math", "pathlib", "time",
        "tracemalloc",
    }
    allowed_math = {"ceil", "comb", "factorial", "floor", "isqrt", "lcm"}
    benchmark_names = {"perf_counter_ns", "tracemalloc"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert type(node.value) in {int, bool, str, bytes, type(None)}
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"inexact or dynamic call at line {node.lineno}")
        if isinstance(node, ast.Import):
            assert all(alias.name in allowed_imports for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports
            if node.module == "math":
                assert all(alias.name in allowed_math for alias in node.names)
    for item in tree.body:
        if isinstance(item, ast.FunctionDef) and item.name != "main":
            for node in ast.walk(item):
                if isinstance(node, ast.Name) and node.id in benchmark_names:
                    raise AssertionError(f"benchmark call in {item.name} at line {node.lineno}")
    print("AST audit: zero float or imaginary literals; exact math imports only; "
          "benchmark timing isolated to main()")


def floor_root(value, order):
    if order == 2:
        return isqrt(value)
    if value < 2 or order == 1:
        return value
    lo = 1 << ((value.bit_length() - 1) // order)
    hi = lo * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** order <= value:
            lo = mid
        else:
            hi = mid
    return lo


@cache
def weight_interval(num, den, power):
    p, q = power.as_integer_ratio()
    top, bottom = SCALE ** q * num ** p, den ** p
    lo = floor_root(top // bottom, q)
    assert lo ** q * bottom <= top < (lo + 1) ** q * bottom
    return lo, lo + 1


def chebyshev(coeffs, numerator, denominator):
    degree = len(coeffs) - 1
    previous, current = 1, numerator
    result = coeffs[0] * denominator ** degree
    for k, coefficient in enumerate(coeffs[1:], 1):
        result += coefficient * current * denominator ** (degree - k)
        previous, current = current, 2 * numerator * current - denominator ** 2 * previous
    return Q(result, (1 << 60) * denominator ** degree)


def transfer_grid(m, s, coeffs, lam, row, state=Q(1), upper=False):
    """row[a-1] weights h at the successor state. A zero deletes a branch."""
    h0 = sum(Q(abs(c), 1 << 60) for c in coeffs)
    h1 = sum(Q(2 * k ** 2 * abs(c), 1 << 60) for k, c in enumerate(coeffs))
    h2 = sum(Q(4 * k ** 2 * (k ** 2 - 1) * abs(c), 3 << 60)
             for k, c in enumerate(coeffs))
    h_values = [chebyshev(coeffs, 2 * i - GRID, GRID) for i in range(GRID + 1)]
    min_h = min(h_values) - h1 / (2 * GRID)
    max_h = max(h_values) + h1 / (2 * GRID)
    assert min_h > 0 and len(row) == m
    z3 = sum(Q(c, a ** 3) for a, c in enumerate(row, 1))
    error = (z3 * (6 * h0 + 6 * h1 + h2) + lam * state * h2) / (8 * GRID ** 2)
    gap = None
    for i, hx in enumerate(h_values):
        total = 0
        for a, coefficient in enumerate(row, 1):
            if coefficient == 0:
                continue
            n = a * GRID + i
            w_lo, w_hi = weight_interval(GRID, n, 2 * s)
            hy = chebyshev(coeffs, 2 * GRID - n, n)
            assert hy > 0
            value = coefficient * hy
            total += ceil(value * w_hi) if upper else floor(value * w_lo)
        f = floor(lam * state * hx * SCALE) - total if upper else (
            total - ceil(lam * state * hx * SCALE)
        )
        gap = f if gap is None else min(gap, f)
    return Q(gap, SCALE) - error, min_h, max_h, h_values[-1]


def min_even_length(lam, factor, target):
    hi = 2
    while lam ** (hi - 1) * factor <= target:
        hi *= 2
    lo = hi // 2
    while hi - lo > 2:
        mid = ((lo + hi) // 4) * 2
        if lam ** (mid - 1) * factor > target:
            hi = mid
        else:
            lo = mid
    assert lam ** (hi - 1) * factor > target
    assert hi == 2 or lam ** (hi - 3) * factor <= target
    return hi


def check_markov_identities():
    """Verify exact transfer-operator reversal identities at 2s=1 for L=2,3."""
    def iterate(transitions, states, length):
        funcs = {st: (lambda t, s0=st: Q(1) if s0 == 0 else Q(0)) for st in states}
        for _ in range(length):
            prev = funcs
            funcs = {
                st: (lambda t, tr=transitions[st], p=prev:
                     sum((Q(1, a + t) * p[nxt](Q(1, a + t)) for a, nxt in tr), Q(0)))
                for st in states
            }
        return funcs

    t44 = {0: ((1, 0), (2, 0), (3, 0), (4, 1)), 1: ((1, 0), (2, 0), (3, 0))}
    t141 = {
        0: ((1, 1), (2, 0), (3, 0), (4, 0)),
        1: ((1, 1), (2, 0), (3, 0), (4, 2)),
        2: ((2, 0), (3, 0), (4, 0)),
    }
    for length in (2, 3):
        lhs44 = iterate(t44, (0, 1), length)[0](Q(1))
        rhs44 = sum(
            (Q(1, sum(convergent(u)[::2])) for u in product(range(1, 5), repeat=length)
             if u[-1] != 4 and all(u[i:i + 2] != (4, 4) for i in range(length - 1))),
            Q(0),
        )
        assert lhs44 == rhs44
        op141 = iterate(t141, (0, 1, 2), length)
        for start in (0, 2):
            lhs = op141[start](Q(1))
            rhs = sum(
                (Q(1, sum(convergent(u)[::2])) for u in product(range(1, 5), repeat=length)
                 if (start != 2 or u[0] != 1) and u[-1] != 1 and u[-2:] != (1, 4)
                 and all(u[i:i + 3] != (1, 4, 1) for i in range(length - 2))),
                Q(0),
            )
            assert lhs == rhs


def check_transfer():
    for regime, coeffs, lam in zip(
        REGIMES, (C2, C3), (Q(2507777, 2500000), Q(10080301, 10000000))
    ):
        m, length, s, *_ = regime
        gap, _, hmax, h_at_one = transfer_grid(m, s, coeffs, lam, (1,) * m)
        assert gap > 0 and lam ** (length - 2) * h_at_one <= hmax
        assert lam ** length * h_at_one > hmax
        print(f"transfer M={m} s={s} lambda={lam} grid_nodes={GRID + 1} "
              f"root_order={(2 * s).denominator} L={length} alphabet_digits={len(str(m ** length))} "
              f"q_norm_bound>{Q(1, m + 2)}")

    for m, s, lam, coeffs in BARRIERS:
        assert transfer_grid(m, s, coeffs, lam, (1,) * m, upper=True)[0] > 0
        print(f"barrier M={m} s={s} lambda={lam}: Hausdorff_measure=0")

    s, lam, c = Q(19, 25), Q(101, 100), Q(9, 10)
    general = transfer_grid(4, s, H4, lam, (1, 1, 1, c))
    after_four = transfer_grid(4, s, H4, lam, (1, 1, 1, 0), state=c)
    assert general[0] > 0 and after_four[0] > 0
    lam_upper = Q(991435, 1000000)
    assert transfer_grid(4, Q(4, 5), U4, lam_upper, (1,) * 4, upper=True)[0] > 0
    # Count only words whose last digit in operator order is in {1,2,3}.
    # In operator order the weights at x=1 use q+p, by matrix reversal.
    block_length = min_even_length(lam, general[3], 8 * general[2])
    assert Q(35, 6) > 3 and (Q(35, 6) - 3) ** 2 > 8
    # Exact degree-1 horizontal-bijection parameters at s=19/25 (for no-44 and no-141).
    alpha1, beta1 = Q(1, 4), Q(51, 400)
    lin1 = 2 * alpha1 + 4 * beta1 - 1
    main1 = s - 2 * alpha1 - 2 * beta1
    err1 = alpha1 - (1 - s)
    eta1 = min(lin1, main1 / 2, err1 / 2)
    assert min(lin1, main1, err1, 1 - 2 * alpha1 - 2 * beta1) > 0 and eta1 == Q(1, 400)
    print(f"no-44: dimension >= {s}, dimension < 4/5; lambda={lam} "
          f"state_scale={c} upper_lambda={lam_upper} safe_even_L={block_length} "
          f"deg1_params=({alpha1},{beta1},0) eta1={eta1}")
    print("F4 and no-44: sharp uniform infimum=1/(3+2*sqrt(2)); "
          "sharp limiting infimum=1/(4*sqrt(2)); uniform lower bound > 6/35")

    check_markov_identities()
    # Three-state Markov certificates forbidding the Lagrange-extremizer palindrome (1, M, 1)
    # with start state 2 (a_1 >= 2) and terminal state 0 (u_L != 1 and (u_{L-1}, u_L) != (1, M)).
    sft_cases = (
        ("no-141", 4, Q(19, 25), H4, Q(126, 125), Q(47, 50), Q(12, 25)),
        ("no-171", 7, Q(22, 25), C3, Q(201, 200), Q(49, 50), Q(49, 100)),
        ("no-(1,11,1)", 11, Q(93, 100), C2, Q(501, 500), Q(124, 125), Q(49, 100)),
    )
    for label, m, s_val, coeffs, lam_val, c1, c2 in sft_cases:
        row0 = (c1,) + (1,) * (m - 1)
        row1 = (c1,) + (1,) * (m - 2) + (c2,)
        row2 = (0,) + (1,) * (m - 1)
        g0 = transfer_grid(m, s_val, coeffs, lam_val, row0, state=Q(1))
        g1 = transfer_grid(m, s_val, coeffs, lam_val, row1, state=c1)
        g2 = transfer_grid(m, s_val, coeffs, lam_val, row2, state=c2)
        assert g0[0] > 0 and g1[0] > 0 and g2[0] > 0
        # On all three states, (L(1,0,0))_j >= 3^(-2s) + 4^(-2s) > 1/9 + 1/16 = 25/144 > 1/6.
        assert Q(1, 9) + Q(1, 16) > Q(1, 6) and 0 < c1 < 1 and 0 < c2 < 1
        even_l = min_even_length(lam_val, c2 * g0[3], 6 * g0[2])
        q_num, q_den = 2 * (2 * m + 3), 4 * m * m + 12 * m + 5
        q_bound = Q(q_num, q_den)
        # Uniform bound q_bound strictly beats the full-F_M limiting infimum 1/sqrt(M^2+4M)
        # and lies below the sharp limiting infimum (2M+3)/(2*sqrt(M(M+1)(M+2)(M+3))).
        rad = m * (m + 1) * (m + 2) * (m + 3)
        assert q_den ** 2 < (m * m + 4 * m) * q_num ** 2
        assert 4 * rad * q_num ** 2 < (2 * m + 3) ** 2 * q_den ** 2
        print(f"{label}: M={m} s={s_val} lambda={lam_val} states=({c1},{c2}) "
              f"safe_even_L={even_l} uniform_q_norm>{q_bound} "
              f"sharp_lim=({2 * m + 3})/(2*sqrt({rad}))")

    for m, s, coeffs in ((3, Q(7, 10), H3), (6, Q(43, 50), H6)):
        small_lam = Q(1001, 1000)
        gap, _, _, _ = transfer_grid(m, s, coeffs, small_lam, (1,) * m)
        assert gap > 0
        ratio = (1 - s) / (s - Q(1, 2))
        threshold = f"sigma > {ratio - 1}" if m == 3 else f"kappa < {1 - ratio}"
        print(f"Cantor threshold M={m} s={s} lambda={small_lam}: {threshold}")


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def add(left, right, scale=1):
    result = left.copy()
    for key, value in right.items():
        result[key] = result.get(key, 0) + scale * value
    return clean(result)


def multiply(left, right):
    result = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            key = (i + k, j + l)
            result[key] = result.get(key, 0) + a * b
    return clean(result)


def power(poly, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = multiply(result, poly)
    return result


def partial(poly, axis):
    result = {}
    for (i, j), value in poly.items():
        if axis == 0 and i:
            result[i - 1, j] = i * value
        if axis == 1 and j:
            result[i, j - 1] = j * value
    return result


def degree(poly, axis):
    return max((key[axis] for key in poly), default=-1)


def coefficients_y(poly):
    return [{(i, 0): c for (i, j), c in poly.items() if j == k}
            for k in range(degree(poly, 1) + 1)]


def sylvester(first, second):
    """Inputs are ascending Y-coefficients in Q[t,z], including formal zeros."""
    d, e = len(first) - 1, len(second) - 1
    size = d + e
    matrix = []
    for coeffs, shift_count in ((first, e), (second, d)):
        for shift in range(shift_count):
            matrix.append([{}] * shift + coeffs[::-1] + [{}] * (shift_count - shift - 1))

    @cache
    def minor(columns):
        if not columns:
            return {(0, 0): 1}
        row = matrix[size - len(columns)]
        result = {}
        for i, col in enumerate(columns):
            if row[col]:
                term = multiply(row[col], minor(columns[:i] + columns[i + 1:]))
                result = add(result, term, (-1) ** i)
        return result

    return minor(tuple(range(size)))


def at_z_zero(poly):
    return [Q(poly.get((i, 0), 0)) for i in range(degree(poly, 0) + 1)]


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def evaluate(poly, x):
    result = Q(0)
    for coefficient in reversed(poly):
        result = result * x + coefficient
    return result


def remainder(numerator, denominator):
    rem = trim(list(map(Q, numerator)))
    while rem and len(rem) >= len(denominator):
        shift = len(rem) - len(denominator)
        quotient = rem[-1] / denominator[-1]
        for i, coefficient in enumerate(denominator):
            rem[i + shift] -= quotient * coefficient
        trim(rem)
    return rem


def sturm(poly):
    poly = trim(list(map(Q, poly)))
    assert poly
    polys = [poly]
    derivative = [i * poly[i] for i in range(1, len(poly))]
    if derivative:
        polys.append(derivative)
        while rem := remainder(polys[-2], polys[-1]):
            polys.append([-v for v in rem])
    return polys


def root_count(poly, lo, hi):
    chain = sturm(poly)
    assert evaluate(poly, lo) and evaluate(poly, hi)

    def variations(x):
        signs = [value > 0 for p in chain if (value := evaluate(p, x))]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    return variations(lo) - variations(hi)


def isolate(poly, lo, hi, tolerance):
    intervals = []
    queue = [(lo, hi, root_count(poly, lo, hi))]
    while queue:
        a, b, count = queue.pop()
        if count == 0:
            continue
        if count == 1 and b - a <= tolerance:
            intervals.append((a, b))
            continue
        middle = (a + b) / 2
        # Find a nonroot split in the middle quarter, even for rational roots.
        offset = (b - a) / 8
        while evaluate(poly, middle) == 0:
            middle += offset
            offset /= 2
        left_count = root_count(poly, a, middle)
        queue.extend(((a, middle, left_count), (middle, b, count - left_count)))
    return sorted(intervals)


def nonzero_lower(poly, lo=Q(0), hi=Q(1)):
    assert root_count(poly, lo, hi) == 0
    derivative = sum((i * abs(c) for i, c in enumerate(poly)), Q(0))
    mesh = 1
    while True:
        bound = min(abs(evaluate(poly, lo + (hi - lo) * i / mesh))
                    for i in range(mesh + 1)) - derivative / mesh
        if bound > 0:
            return bound
        mesh *= 2


def convergent(word):
    p_prev, p, q_prev, q = 1, 0, 0, 1
    for digit in word:
        p_prev, p = p, digit * p + p_prev
        q_prev, q = q, digit * q + q_prev
    return p, p_prev, q, q_prev


def transport(poly, word):
    p, p_prev, q, q_prev = convergent(word)
    numerator = clean({(0, 0): p, (1, 0): p_prev})
    denominator = clean({(0, 0): q, (1, 0): q_prev})
    result = {}
    for (i, j), c in poly.items():
        term = multiply(power(numerator, i), power(denominator, degree(poly, 0) - i))
        result = add(result, {(k, j): v for (k, _), v in term.items()}, c)
    return result


def norm(poly, root_bound):
    return sum(abs(c) * root_bound ** j for (_, j), c in poly.items())


def branch_data(poly):
    coeffs = coefficients_y(poly)
    d = len(coeffs) - 1
    gx, gy = partial(poly, 0), partial(poly, 1)
    leading = coeffs[-1]
    min_a = nonzero_lower(at_z_zero(leading))
    max_a = Q(norm(leading, 1))
    root_bound = 1 + max(norm(c, 1) for c in coeffs[:-1]) / min_a
    # Res(G,G_Y) = +/- leading * discriminant. A lower bound suffices.
    disc_lower = nonzero_lower(at_z_zero(sylvester(coeffs, coefficients_y(gy)))) / max_a
    if d == 1:
        min_gy = min_a
    else:
        sqrt_lower = Q(1, ceil(1 / min(Q(1), disc_lower)))
        assert sqrt_lower ** 2 <= disc_lower
        min_gy = max_a ** (2 - d) * sqrt_lower / (2 * root_bound) ** comb(d - 1, 2)
    gxx, gxy, gyy = partial(gx, 0), partial(gx, 1), partial(gy, 1)
    derivative = norm(gx, root_bound) / min_gy
    second = (norm(gxx, root_bound) + 2 * norm(gxy, root_bound) * derivative
              + norm(gyy, root_bound) * derivative ** 2) / min_gy
    third = (norm(partial(gxx, 0), root_bound)
             + 3 * norm(partial(gxx, 1), root_bound) * derivative
             + 3 * norm(partial(gxy, 1), root_bound) * derivative ** 2
             + norm(partial(gyy, 1), root_bound) * derivative ** 3
             + 3 * (norm(gxy, root_bound) + norm(gyy, root_bound) * derivative) * second) / min_gy
    e = max(degree(gx, 1), d - 1)
    second_arg = coefficients_y(gx) + [{}] * (e + 1 - len(coefficients_y(gx)))
    for k, coeff in enumerate(coefficients_y(gy)):
        second_arg[k] = add(second_arg[k], {(i, 1): c for (i, _), c in coeff.items()})
    levels = sylvester(coeffs, second_arg)
    resultant = sylvester(coeffs, coefficients_y(gx))
    assert resultant and levels
    assert clean({(i, j): c for (i, j), c in levels.items() if j == 0}) == multiply(
        power(leading, e - degree(gx, 1)), resultant
    )
    level_i = max(i for (i, j) in levels if j == 0)
    level_c = abs(levels[level_i, 0])
    level_tail = sum(abs(c) for (i, j), c in levels.items() if i == level_i and j)
    delta = min(Q(1), Q(level_c, 2 * max(1, level_tail)))
    constant = max_a ** degree(gx, 1) * norm(gy, root_bound) * max(1, norm(gx, root_bound)) ** (d - 1)
    dres = degree(resultant, 0)
    factor = max(Q(1), constant / abs(resultant[dres, 0]))
    return (root_bound, min_gy, derivative, second, third, dres,
            1 + (d + e) * degree(poly, 0), delta, factor)


def fourier_majorants(regime, data, affine_slope=None):
    m, length, s, rho, alpha, beta, theta = regime
    _, _, derivative, second, third, dres, components, delta, factor = data
    b = 2 * (m + 1) ** length
    frostman = 2 * b ** 2 + 2
    bar_m = max(1, derivative)
    affine = affine_slope is not None
    if affine:
        assert second == third == 0 and abs(affine_slope) > 0
        theta = Q(0)
    lin = 2 * alpha + 4 * beta - 1
    main = s - 2 * alpha - 2 * beta - 3 * theta / 2
    error = alpha - (1 - s) if affine else 2 * (1 - rho) * alpha / 3 - (1 - s) - 2 * theta
    gamma1 = 1 - 2 * alpha - 2 * beta - theta
    gamma2, gamma3 = 4 * alpha + 2 * beta - 1, 2 * alpha - theta
    assert min(lin, main, error, gamma1, gamma2, gamma3) > 0

    def threshold(a, exponent):
        return max(1, ceil(a)) ** ceil(1 / exponent)

    xmin = max(16, threshold(8 * b ** 2 / (abs(affine_slope) if affine else Q(1)), gamma1),
               threshold(2 * second, gamma2), threshold(16 * b ** 2 * second, gamma3))
    if affine:
        eta = min(lin, main / 2, error / 2)
        excision = 0
        ka = 4096 * (m + 1) * b ** 4 * bar_m * max(1, abs(affine_slope) ** -2)
        kb = 2 * b
    else:
        xmin = max(xmin, threshold(1 / delta, theta))
        eta = min(lin, 2 * alpha * s, s * theta / max(1, dres), main / 2, error / 4)
        excision = max(1, dres) * (2 * frostman * factor + 4)
        ka = 4096 * (components + 1) * (m + 1) * b ** 4 * bar_m
        s3 = 4 * (m + 1) * b * (third + second ** 2)
        kb = 2 * (components + 1) * b ** 2 * (10 * s3 + 5 * (216 * b / error) ** 4)
    large_sieve = 16 * frostman * b * bar_m * (ka + kb)
    constant = max(1 + xmin, 2 * (excision + 4 * (second + 2 * derivative) + large_sieve))
    assert 0 < eta < 1 and constant >= xmin
    return eta, ceil(constant).bit_length(), (lin, main, error)


def check_branches():
    examples = {
        "quadratic": {(0, 2): 1, (0, 0): -1, (1, 0): -1},
        "cubic": {(0, 3): 1, (0, 1): 1, (0, 0): -1, (1, 0): -1},
        "rational": {(0, 1): 1, (1, 1): 1, (0, 0): -1},
        "critical": {(0, 1): 256, (2, 0): -256, (1, 0): 224, (0, 0): -49},
        "affine": {(1, 0): 7, (0, 0): -3, (0, 1): -1, (1, 1): 2},
    }
    for name, poly in examples.items():
        word = (2, 3)
        transported = transport(poly, word)
        data = branch_data(transported)
        root, ly, mg, lg, lg3, dres, components, delta, _ = data
        specialized = [evaluate(at_z_zero(c), Q(1, 2)) for c in coefficients_y(transported)]
        isolators = isolate(specialized, -root - 1, root + 1, Q(1, 1024))
        roots = len(isolators)
        assert roots == (2 if name == "quadratic" else 1)
        assert all(evaluate(specialized, lo) * evaluate(specialized, hi) < 0 for lo, hi in isolators)
        if name == "critical":
            gx = partial(transported, 0)
            critical = at_z_zero(sylvester(coefficients_y(transported), coefficients_y(gx)))
            assert evaluate(critical, Q(1, 2)) == 0 and root_count(critical, Q(0), Q(1)) == 1
        if name == "affine":
            assert transported == {(0, 1): -1, (1, 0): 1}
        print(f"{name}: roots={roots} B_root={root} l_Y={ly} M_g={mg} L_g={lg} "
              f"L_g3={lg3} resultant_degree={dres} r_g={components} delta_g={delta}")
        print("  t=1/2 root isolators: " + " ".join(f"({lo},{hi})" for lo, hi in isolators))
        for regime in REGIMES:
            eta, bits, margins = fourier_majorants(regime, data)
            print(f"  M={regime[0]} tangent eta={eta} ceil(C_g)_bits={bits} "
                  f"margins={','.join(map(str, margins))}")
            if name == "affine":
                eta, bits, margins = fourier_majorants(regime, data, Q(1))
                print(f"  M={regime[0]} horizontal eta={eta} ceil(C_g)_bits={bits} "
                      f"margins={','.join(map(str, margins))}")


@cache
def pi_enclosure():
    def arctan(k):
        terms = 20
        total = sum(Q((-1) ** n, (2 * n + 1) * k ** (2 * n + 1)) for n in range(terms))
        return total, total + Q(1, (2 * terms + 1) * k ** (2 * terms + 1))

    a, b = arctan(5)
    c, d = arctan(239)
    lo, hi = 16 * a - 4 * d, 16 * b - 4 * c
    assert 3 < lo < hi < Q(22, 7)
    scale = 1 << 48
    return Q(floor(lo * scale), scale), Q(ceil(hi * scale), scale)


TRIG_GRID = 2048
SCORE_SCALE = 1 << 16


@cache
def cosine_bin(index):
    lo, hi = pi_enclosure()
    x = (lo + hi) * Q(index, TRIG_GRID)
    term = total = Q(1)
    for n in range(1, 13):
        term *= -x * x / (2 * n * (2 * n - 1))
        total += term
    error = hi - lo + Q(7 ** 25, factorial(25)) + Q(8, TRIG_GRID)
    return total - error, total + error


def moment_upper(lo, hi, base, horizon, phase_power):
    midpoint = (lo + hi) / 2
    value = midpoint ** phase_power
    upper = Q(horizon)
    for n in range(1, horizon):
        for j in range(n):
            angle = (base ** n - base ** j) * value
            index = floor((angle % 1) * TRIG_GRID)
            upper += 2 * cosine_bin(index)[1]
    upper /= horizon ** 2
    lipschitz = 16 * phase_power * base ** (horizon - 1)
    return min(SCORE_SCALE, ceil((upper + lipschitz * (hi - lo) / 2) * SCORE_SCALE))


def prefix_demo():
    # Product measure on two-digit blocks, with rational transfer weights
    # evaluated at x=1 and order 2s=1 after reversing the block.
    blocks = tuple(product(range(1, 5), repeat=2))
    norms = {block: sum(convergent(block)[::2]) for block in blocks}
    denominator = lcm(*norms.values())
    weights = {block: denominator // norm_value for block, norm_value in norms.items()}
    mass = sum(weights.values())
    tests = ((2, 4, 1), (3, 3, 2))
    windows = 4
    leaf_scores = {}
    for head, tail in product(blocks, repeat=2):
        p, p_prev, q, q_prev = convergent(head + tail)
        lo, hi = Q(p, q), Q(p + p_prev, q + q_prev)
        leaf_scores[head, tail] = tuple(moment_upper(lo, hi, *test) for test in tests)
    child_totals = {head: sum(weights[tail] * sum(leaf_scores[head, tail]) for tail in blocks)
                    for head in blocks}
    root_total = sum(weights[head] * child_totals[head] for head in blocks)
    prefix = ()
    previous = Q(windows * root_total, mass ** 2)
    scores = []
    decisions = 0
    for window in range(windows):
        residual = Q((windows - window - 1) * root_total, mass ** 2)
        head = min(blocks, key=child_totals.__getitem__)
        conditional = residual + Q(child_totals[head], mass)
        decided = sum(map(sum, scores))
        assert decided + conditional <= previous
        tail = min(blocks, key=lambda candidate: sum(leaf_scores[head, candidate]))
        measured = leaf_scores[head, tail]
        assert sum(measured) + residual <= conditional
        prefix += head + tail
        scores.append(measured)
        previous = decided + sum(measured) + residual
        decisions += 2
    assert sum(map(sum, scores)) <= Q(windows * root_total, mass ** 2)
    score_bits = max(root_total.bit_length(), (mass ** 2).bit_length())
    print(f"finite horizon: cap=4 digits={len(prefix)} prefix={','.join(map(str, prefix))} "
          f"decisions={decisions} local_leaves={len(leaf_scores)} full_leaves={len(blocks) ** decisions}")
    print(f"finite scores per window={','.join(str(Q(v, SCORE_SCALE)) for v in scores[0])} "
          f"total={Q(sum(map(sum, scores)), SCORE_SCALE)} "
          f"initial_mean={Q(windows * root_total, mass ** 2 * SCORE_SCALE)} "
          f"weight_mass={mass} DP_bits={score_bits} cosine_bins={cosine_bin.cache_info().currsize}")


def main():
    zero_float_audit()
    check_transfer()
    check_branches()
    start = perf_counter_ns()
    tracemalloc.start()
    prefix_demo()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"finite horizon measurement: elapsed_ms={(perf_counter_ns() - start) // 10 ** 6} "
          f"peak_traced_bytes={peak}")


if __name__ == "__main__":
    main()
