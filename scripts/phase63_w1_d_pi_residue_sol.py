"""Exact finite verifier for Phase 63 Wave I Lane D."""

import ast
import sys
from fractions import Fraction as F
from math import lcm
from pathlib import Path


B = 16
LAST = 512
CENTER = F(5, 64)
RADIUS = F(1, 128)
GUARD_LO = 9 * B * RADIUS
GUARD_HI = 11 * B * RADIUS
HALF = F(1, 2)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def expect_failure(action, message):
    try:
        action()
    except ValueError as error:
        require(str(error) == message, "unexpected failure reason")
    else:
        raise ValueError("negative fixture accepted")


def audit(source):
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant):
            require(type(node.value) in (str, bytes, int, bool, type(None)), "literal type")
        if isinstance(node, ast.Name):
            require(node.id not in banned, "forbidden name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in banned, "forbidden attribute")
        if isinstance(node, ast.alias):
            require(node.name not in banned and node.asname not in banned, "forbidden import")
        if isinstance(node, ast.arg):
            require(node.arg not in banned, "forbidden parameter")
        require(not isinstance(node, ast.Div), "true division")
        require(not isinstance(node, ast.Assert), "assertion statement")


def audit_self():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and source.endswith(b"\n"), "source line endings")
    audit(source)
    fixtures = (
        ("x = 1.25", "literal type"),
        ("x = 0j", "literal type"),
        ("x = float(1)", "forbidden name"),
        ("x = complex(1)", "forbidden name"),
        ("x = 1 / 2", "true division"),
        ("assert False", "assertion statement"),
        ("eval('1')", "forbidden name"),
        ("exec('pass')", "forbidden name"),
        ("builtins.float(1)", "forbidden attribute"),
        ("builtins.exec('pass')", "forbidden attribute"),
        ("from builtins import eval as alias", "forbidden import"),
        ("def subroutine(float):\n    pass", "forbidden parameter"),
        ("compile('1', 'fixture', 'eval')", "forbidden name"),
    )
    for sample, message in fixtures:
        expect_failure(lambda: audit(sample), message)
    return len(fixtures)


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def nearest(value):
    return floor(value + HALF)


def open_floor(lower, upper):
    first = floor(lower)
    if first == ceil(upper) - 1:
        return first
    return None


def sign(value):
    return (value > 0) - (value < 0)


def beta(n):
    return F(1, 64 * (n + 1)**2)


def sigma(n):
    return F(1, 512 * (n + 1)**3)


def bbp_coeff(n):
    expanded = F(4, 8*n + 1) - F(2, 8*n + 4) - F(1, 8*n + 5) - F(1, 8*n + 6)
    reduced = F(120*n*n + 151*n + 47, (2*n + 1)*(4*n + 3)*(8*n + 1)*(8*n + 5))
    require(expanded == reduced and reduced.denominator % 2 == 1, "combined BBP coefficient")
    if n > 0:
        require(F(120, 2457*n*n) < reduced < F(15, 64*n*n), "BBP coefficient bounds")
    return reduced


class Arctan:
    def __init__(self, base, parity):
        self.base = base
        self.terms = 0
        self.partial = F(0)
        if parity:
            self.extend()

    def extend(self):
        self.partial += (-1)**self.terms * self.omitted()
        self.terms += 1

    def omitted(self):
        exponent = 2*self.terms + 1
        return F(1, exponent * self.base**exponent)

    def extend_pair(self):
        self.extend()
        self.extend()

    def reach(self, threshold):
        while self.base**(2*self.terms + 1) < threshold:
            self.extend_pair()


def machin_bounds(pair, n):
    five, large = pair
    require(five.terms % 2 == 0 and large.terms % 2 == 1, "Machin tail signs")
    scale = B**n
    low = scale * (16*five.partial - 4*large.partial)
    width = scale * (16*five.omitted() + 4*large.omitted())
    return low, low + width


def verify_minorant():
    pair = Arctan(5, 0), Arctan(239, 1)
    pair[0].extend_pair()
    pi_low, pi_high = machin_bounds(pair, 0)
    require(F(157, 50) < pi_low < pi_high < 4, "rational pi bounds")
    require(GUARD_LO == F(9, 8) and GUARD_HI == F(11, 8), "guard scaling")
    require(CENTER - RADIUS == F(9, 128) and CENTER + RADIUS == F(11, 128), "arc endpoints")
    angle = F(157, 3200)
    # For 0 <= x <= 1, cos(x) <= 1 - x^2/2 + x^4/24, whose upper bound decreases.
    require(0 < angle < F(4, 64) < 1, "cosine Taylor domain")
    cosine_upper = 1 - F(1, 2)*angle**2 + F(1, 24)*angle**4
    require(2500*cosine_upper < 2497, "cosine cutoff outside the arc")
    # At distance <= 1/256, the cosine factor is positive and all 64 terms have positive real part.
    require(2500*(1 - F(1, 2)*F(1, 32)**2) > 2497 and 2*63 < 128, "inner arc positivity")

    weights = [j*(65-j) for j in range(1, 65)]
    correlation = [sum(a*b for a, b in zip(weights, weights[k:])) for k in range(66)]
    for k, value in enumerate(correlation):
        t = 65 - k
        require(30*value == t**5 - t + 325*k*(t**3 - t), "exact correlation formula")
    coefficients = [1250*(correlation[abs(k-1)] + correlation[k+1]) - 2497*correlation[k]
                    for k in range(65)]
    mean, *positive = coefficients
    require(mean == 1629056 and all(value > 0 for value in positive), "mean and exact frequencies")
    total = sum(positive)
    first_moment = sum(k*value for k, value in enumerate(positive, 1))
    require(total == 3140151872 and first_moment == 100811302592, "Fourier error weights")
    require(mean + 2*total == 3*sum(weights)**2 == 6281932800, "minorant maximum")
    # Multiples of 1/64 starting at the left endpoint avoid the open arc.
    grid = [(CENTER - RADIUS + F(j, 64)) % 1 for j in range(64)]
    require(len(set(grid)) == 64 and all(not CENTER-RADIUS < x < CENTER+RADIUS for x in grid),
            "degree-63 quadrature support")
    return mean, total, first_moment


def clearance(head, machine_low, n):
    require(0 < machine_low - head < beta(n), "unadjusted signed Machin clearance")


def rounding_cells(head, low, high):
    integer = open_floor(low, high)
    rounded = open_floor(low + HALF, high + HALF)
    if integer is None or rounded is None:
        return None
    phases = low - rounded, high - rounded
    if any(phases[0] < F(h, 15) < phases[1] for h in range(-7, 8)):
        return None
    r = nearest(head)
    chi = rounded - r
    require(chi in (0, 1) and chi == int(low >= r + HALF), "absolute crossing flag")
    k = rounded - integer
    require(k == int(high <= rounded), "ordinary floor correction")
    return r, rounded, integer, chi, k, phases


def slice_row(pair, n, head, denominator):
    for truncation in pair:
        truncation.reach(2**14 * B**n * (n + 1)**3)
    low, high = machin_bounds(pair, n)
    literal_lower = low
    require(0 < high - low < sigma(n), "Machin width")
    clearance(head, literal_lower, n)
    bbp_lower = F(1, B)*bbp_coeff(n+1) + F(1, B*B)*bbp_coeff(n+2)
    bbp_upper = bbp_lower + F(beta(n+2), B*B)
    require(0 < head + bbp_lower < low < high < head + bbp_upper < head + beta(n),
            "independent signed BBP and Machin enclosures")

    cells = rounding_cells(head, low, high)
    while cells is None:
        for truncation in pair:
            truncation.extend_pair()
        low, high = machin_bounds(pair, n)
        require(low < high, "refined Machin interval")
        cells = rounding_cells(head, low, high)

    r, rounded, integer, chi, k, phases = cells
    numerator = head * denominator
    require(numerator.denominator == 1, "integral BBP numerator")
    a = numerator.numerator
    folded = a % (B*denominator)
    odd = denominator <= 2*(a % (2*denominator)) < 3*denominator
    guard = 9*denominator <= 8*folded <= 11*denominator
    require(odd == bool(r % 2), "rounded quotient parity modulo 2E")
    require(guard == (GUARD_LO <= head % B <= GUARD_HI), "guard equivalence modulo 16E")
    mixed = lcm(denominator, literal_lower.denominator)
    gap = mixed*(literal_lower - head)
    residue = (mixed*literal_lower) % (B*mixed)
    require(gap.denominator == residue.denominator == 1, "mixed absolute numerators")
    require(guard == (9*mixed <= 8*(residue - gap) <= 11*mixed), "absolute Machin residue gate")
    require(chi == int(literal_lower >= r + HALF) or literal_lower < r + HALF < high,
            "initial Machin half-integer comparison")
    require(open_floor(F(low, 4), F(high, 4)) == integer//4, "base-four preceding position")
    return (r, rounded, integer, chi, k, odd, guard, phases, literal_lower)


def increments(previous, current):
    r0, m0, q0, chi0, k0 = previous[:5]
    r, m, q, chi, k = current[:5]
    d, g = r - B*r0, m - B*m0
    digit = q % B
    require(q == B*q0 + digit, "floor radix recursion")
    require(digit == d + chi - B*chi0 - k + B*k0, "ordinary digit with both endpoints")
    require(-8 <= d <= 8 and -8 <= g <= 8 and g == d + chi - B*chi0, "signed increments")
    if chi0:
        require((d, g, digit) == (8, -8, 8), "crossing successor")
    return d, g, digit


def corrected_score(d, g, chi0, chi, phases, h):
    threshold = F(h, 15)
    orientation = 1 if phases[0] >= threshold else -1
    require(orientation == 1 or phases[1] <= threshold, "Machin phase orientation")
    current = orientation*chi
    previous = -B*orientation*chi0
    corrected = orientation*(d-h) + current + previous
    require(corrected == abs(g-h), "P1 with separate signed corrections")
    return corrected, current, previous


def verify_rows():
    pair = Arctan(5, 0), Arctan(239, 1)
    heads = []
    rows = []
    head = F(0)
    denominator = 1
    for n in range(LAST + 1):
        coefficient = bbp_coeff(n)
        head = B*head + coefficient
        denominator = lcm(denominator, coefficient.denominator)
        heads.append((head, denominator))
        rows.append(slice_row(pair, n, head, denominator))
    require((rows[1][2] % B, rows[2][2] % B) == (2, 4), "one-based hexadecimal indexing")
    require(rows[0][3] == 0, "initial row clearance")

    odd = 0
    witnesses = []
    current_crossings = []
    previous_crossings = []
    scores = [0]*15
    for n in range(1, LAST + 1):
        _, _, _, chi0, _, _, _, phases, _ = rows[n-1]
        _, _, q, chi, _, row_odd, guard, _, _ = rows[n]
        d, g, digit = increments(rows[n-1], rows[n])
        if n % 2:
            continue
        odd += row_odd
        if chi:
            current_crossings.append(n)
        if chi0:
            previous_crossings.append(n-1)
        for h in range(-7, 8):
            corrected, _, _ = corrected_score(d, g, chi0, chi, phases, h)
            if row_odd != bool(h % 2):
                scores[h+7] += corrected
        if guard:
            require((digit, q % 4, (q // 4) % 4, d, g, chi, chi0) == (1, 1, 0, 1, 1, 0, 0),
                    "guarded hex and aligned base-four witness")
            witnesses.append(n)

    crossings = sorted(current_crossings + previous_crossings)
    for earlier, later in zip(crossings, crossings[1:]):
        require(B**(later-earlier)*beta(earlier) > HALF, "crossing separation")
    even = LAST//2 - odd
    require(min(scores) >= min(odd, even) - len(current_crossings), "refined parity escape bound")
    require(witnesses and any(rows[n+1][2] % B != 1 for n in witnesses if n < LAST),
            "off-by-one counterexample")
    next_digits = [(n, rows[n+1][2] % B) for n in witnesses if n < LAST]
    return heads, rows, odd, even, witnesses, next_digits, current_crossings, previous_crossings


def verify_crossing_fixtures(heads, rows):
    # Joint translations create crossings while keeping the signed BBP and Machin gaps.
    for n in (20, 21):
        head = heads[n][0]
        shift = nearest(head) + HALF - F(head + rows[n][-1], 2)
        cells = []
        for j in range(n-1, n+2):
            offset = shift * B**(j-n) if j >= n else F(shift, B)
            translated = heads[j][0] + offset
            low = rows[j][1] + rows[j][7][0] + offset
            high = rows[j][1] + rows[j][7][1] + offset
            require(0 < low - translated < high - translated < beta(j), "synthetic signed enclosures")
            row = rounding_cells(translated, low, high)
            require(row is not None, "synthetic absolute rounding")
            cells.append(row)
        left, crossing, right = cells
        require((left[3], crossing[3], right[3]) == (0, 1, 0), "active crossing fixture")
        require((crossing[1] - crossing[0]) % 2 == 1, "crossing flips current parity")
        for previous, current in ((left, crossing), (crossing, right)):
            d, g, _ = increments(previous, current)
            for h in range(-7, 8):
                score, add_current, add_previous = corrected_score(d, g, previous[3], current[3], previous[5], h)
                omitted = add_current if current[3] else add_previous
                require(abs(omitted) == (1 if current[3] else B), "active endpoint magnitude")
                expect_failure(lambda: require(score-omitted == abs(g-h), "omitted endpoint"), "omitted endpoint")
        require((right[1] - right[0]) % 2 == 0, "predecessor crossing preserves successor parity")
    return 2


def three_part(n):
    part = 1
    while n % 3 == 0:
        n //= 3
        part *= 3
    return part


def cylinder_shift(low, high, start, width, mesh):
    multiple = floor(F(start - low % B, mesh)) + 1
    shift = mesh*multiple
    turn = B*floor(F(low, B))
    require(start < low + shift - turn < high + shift - turn < start + width,
            "translated phase cylinder")
    return shift


def check_guarded_translate(head, digit):
    fractional_cell = head % B - digit
    require(GUARD_LO - 1 < fractional_cell < GUARD_HI - 1, "translated guarded cell")
    require(nearest(head) % 2 == digit % 2, "translated rounded parity")


def verify_translations(heads, rows):
    seed = 128
    head, denominator = heads[seed]
    part = three_part(denominator)
    mesh = F(B, part)
    require(F(8*seed + 1, 9) < part <= 8*seed + 5, "3-primary mesh bounds")
    require(beta(seed) < mesh < F(1, B), "unique absolute clearance within the mesh")
    # The Machin lower endpoint and width place the true phase in every translated cylinder tested.
    low = rows[seed][-1]
    high = low + sigma(seed)
    bad_shifts = 0
    for digit in range(B):
        start = digit + F(1, 4)
        shift = cylinder_shift(low, high, start, F(1, B), mesh)
        check_guarded_translate(head + shift, digit)
        if digit == 1:
            require(abs((head + shift) % B - B*CENTER) < F(1, 16), "translated positive minorant arc")
        else:
            require(not GUARD_LO <= (head + shift) % B <= GUARD_HI, "translated nonpositive minorant arc")
        offset = shift
        for n in range(seed, seed + 5):
            old, den = heads[n]
            difference = offset*den
            require(difference.denominator == 1 and difference.numerator % (B*(den//three_part(den))) == 0,
                    "translation preserves raw congruences")
            if n > seed:
                prior = heads[n-1][0] + F(offset, B)
                require(old + offset == B*prior + bbp_coeff(n), "translation preserves BBP recursion")
            machine_low = rows[n][-1]
            clearance(old, machine_low, n)
            require(machine_low + offset - (old + offset) == machine_low - old, "joint gap is invariant")
            if shift:
                expect_failure(lambda: clearance(old + offset, machine_low, n),
                               "unadjusted signed Machin clearance")
                bad_shifts += 1
            offset *= B

    raw_modulus = B*(denominator//part)
    anchor = head*denominator
    representative = anchor.numerator % raw_modulus
    recovered = representative + raw_modulus*floor(F(denominator*low - representative, raw_modulus))
    require(recovered == anchor, "absolute lattice recovery")
    require(bad_shifts == 5*B, "all translated fixtures are nonliteral")
    return seed, part, bad_shifts


def verify_two_row_patterns():
    part = 3**12
    seed = (part - 1)//8
    require(three_part(bbp_coeff(seed).denominator) == part <= 8*seed + 5, "two-row BBP mesh factor")
    mesh = F(B, part)
    require(B**4 < part and beta(seed) < mesh, "two-row cylinder width")
    initial = F(3*part + 1, part)
    coeffs = [bbp_coeff(seed+j) for j in range(1, 5)]
    final = B*(B*initial + coeffs[0]) + coeffs[1]
    low = initial + sum(F(value, B**j) for j, value in enumerate(coeffs, 1))
    high = low + F(beta(seed+4), B**4)
    require(0 < low-initial < high-initial < beta(seed), "synthetic seed tail")
    patterns = 0
    for first in range(B):
        for second in range(B):
            start = first + F(4, B) + F(second, B**2) + F(4, B**3)
            shift = cylinder_shift(low, high, start, F(1, B**3), mesh)
            check_guarded_translate(initial + shift, first)
            check_guarded_translate(final + B**2*shift, second)
            require(shift and not 0 < low-initial-shift < beta(seed), "synthetic absolute rejection")
            patterns += 1
    return seed, patterns


def main():
    sys.stdout.reconfigure(newline="\n")
    fixtures = audit_self()
    mean, weight, first_moment = verify_minorant()
    heads, rows, odd, even, witnesses, next_digits, current, previous = verify_rows()
    crossing_fixtures = verify_crossing_fixtures(heads, rows)
    seed, part, rejected = verify_translations(heads, rows)
    pair_seed, patterns = verify_two_row_patterns()
    print("AST rejection fixtures:", fixtures)
    print("Minorant frequencies -64..64, mean, positive-frequency weight, first moment:",
          mean, weight, first_moment)
    print("Literal even rows through", LAST, "odd/even:", odd, even)
    print("Guarded one-based hex positions:", witnesses)
    print("Aligned one-based base-four positions:", [2*n for n in witnesses])
    print("Guarded rows with their next hexadecimal digit:", next_digits)
    print("Crossing rows at current/previous endpoints:", current, previous)
    print("Synthetic crossing fixtures with both endpoint paths:", crossing_fixtures)
    print("Translation seed, 3-primary mesh denominator, absolute rejections:", seed, part, rejected)
    print("Synthetic two-row seed and translated guarded patterns:", pair_seed, patterns)


if __name__ == "__main__":
    main()
