#!/usr/bin/env python3
"""Exact Phase 40 ordinary Lambert carry, discrepancy and obstruction ledger."""

import ast
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path


SCALE = 10**12
C_LOW = F(1339103, 10**6)
C_HIGH = F(1339116, 10**6)
ETA = F(1, 1000)
SQUARE_LOSS = F(1, 10**5)
SMOOTH = 997
FIXED_CUTOFF = 1 << 24
MOD8_OFFSETS = ((0,), (0, 1), (0, 2), (0, 1, 2))
# Width, four mark counts, product exponent, inverse prime cutoff.
PAIR = {
    2: (3, (3, 5, 0, 1), F(3, 20), 183),
}
CREDIT = {
    2: (4, (2, 7, 0, 1), F(3, 20), 195),
    3: (4, (2, 7, 0, 1), F(3, 20), 195),
    4: (3, (2, 5, 0, 2), F(1, 8), 171),
}
# Width, GF-223 occupancy numerator, GF-223 discrepancy numerator, target.
# Source: notes/phase39/w3-lambert-exploitation-sol.md, Section 3.
PHASE39 = {
    2: (12, 930136115537, 873994321739, F(85, 100)),
    3: (10, 811922370593, 815653691167, F(4, 5)),
    4: (9, 709211905533, 797102919214, F(3, 4)),
}
# BA-92 occupancy numerators in consecutive widths, starting at the given width.
# Source: PHASE38 in scripts/phase39_ordinary_stationary_sonnet.py (BA-92).
PHASE38 = {
    2: (7, (
        679985855881, 750654895964, 813964889875, 856823615630, 884995024202, 912832810983,
        938819010665, 954560646027, 965311695310, 974813910467, 980498526499, 984979467900,
        988654212284, 991954515881, 993794607499, 994914312589, 995856577657, 996233692121,
        996539867390, 996615454358, 996632393651, 996468278960, 995123872283, 991055179890,
    )),
    3: (6, (
        536528536077, 620208669587, 684866707695, 742955865655, 789284213597, 831490876203,
        864684834070, 888466490153, 907247429201, 925805953722, 942841437076, 955040449297,
        963765804033, 970933170223, 977159976549, 981595895934, 984706641518, 987693935786,
        990143765376, 992296330809, 993803565541, 994719576482, 995466046542, 996089644595,
        996499429797, 996703546643, 996785676885, 996836068197, 996847361059, 996685528281,
        995987710071, 994410033163, 991272429210,
    )),
    4: (5, (
        403445734194, 493410491439, 566419264722, 629179364855, 686038256885, 730319476160,
        773886344629, 808371882350, 840026879305, 866883277034, 887797703596, 904083829013,
        918169533299, 932088426689, 944769060993, 954640875806, 962322354314, 968292532170,
        973668056812, 978301906343, 981899677704, 984672695756, 986913166457,
        989020152245, 990857524437, 992454943282, 993696786843, 994591535623, 995164547482,
        995724400026, 996200231161, 996565719849, 996743427989, 996896515624, 996934309107,
        996946527929, 996954997576, 996794152941, 996335538192, 995449746264, 993917545712,
        991381053871,
    )),
}
# Outward-rounded endpoints printed in the note.
EXPECTED = {
    2: (195778464, 873994321622952, 65984384624, 864503525505),
    3: (8201669, 815649906271320, 46950344663, 800348484483),
    4: (897490, 797087898843704, 125628129624, 776965051054),
}
WITNESS = {
    2: (38, 39, F(62, 100), 5),
    3: (21, 22, F(12, 100), 4),
    4: (18, 19, F(30, 100), 4),
}


def lower_ticks(value, places):
    value *= 10**places
    return value.numerator // value.denominator


def upper_ticks(value, places):
    return -lower_ticks(-value, places)


def decimal(ticks, places):
    whole, tail = divmod(ticks, 10**places)
    return f"{whole}.{tail:0{places}d}"


def int_product(values):
    result = 1
    for value in values:
        result *= value
    return result


def log_upper(x):
    """Natural log by range reduction and the odd geometric series."""
    exponent = 0
    while x > 2:
        x *= F(1, 2)
        exponent += 1
    assert 1 <= x <= 2
    return exponent * log_series(F(1, 3)) + log_series((x - 1) * F(1, x + 1))


def log_series(z):
    assert 0 <= z <= F(1, 3)
    # Every omitted odd term has denominator at least 41, leaving a geometric tail.
    return 2 * (sum(z**(2*i + 1) * F(1, 2*i + 1) for i in range(20))
                + z**41 * F(1, 41 * (1 - z*z)))


def band_exponent(order):
    """Even sieve degree with a strict joint relative-error allowance."""
    e_upper = F(87, 32)
    assert sum(F(1, factorial(j)) for j in range(9)) + F(10, 9 * factorial(9)) < e_upper
    mass = F(3 * order, 4)
    for degree in range(2, 12 * order + 40, 2):
        ratio = mass**2 * F(1, (degree + 1) * (degree + 2))
        if ratio < 1:
            error = e_upper**order * mass**degree * F(1, factorial(degree) * (1 - ratio))
            if error < ETA * (1 - ETA):
                return 2 * degree + 4
    raise ValueError("No admissible even sieve degree")


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def mark_masses():
    """Lower mod-8 masses from all valuations below 18 through 997."""
    scale = 10**15
    primes = []
    masses = [scale, 0, 0, 0]
    for p in range(2, SMOOTH + 1):
        if any(p % q == 0 for q in primes if q*q <= p):
            continue
        primes.append(p)
        updated = [0] * 4
        for label, mass in enumerate(masses):
            for a in range(18):
                residue = ((2 * label + 1) * odd_part(a + 1)) % 8
                updated[residue // 2] += mass * (p - 1) // p**(a + 1)
        masses = updated
    assert primes[-1] == SMOOTH
    lower = tuple(F(mass, scale) for mass in masses)
    missing = 1 - sum(lower)
    assert 0 <= missing < F(1, 10**5)
    return lower, tuple(mass + missing for mass in lower)


def packing(k, params, masses, strict):
    """Moment ratio for either a bit pair or one strict dyadic carry layer."""
    width, counts, exponent, inverse_cutoff = params
    order = sum(counts)
    assert exponent + F(band_exponent(order), inverse_cutoff) + F(1, 2) < 1
    assert 2 * exponent + F(band_exponent(2 * order), inverse_cutoff) < 1
    retention = 1 - F(order, exponent * inverse_cutoff)
    assert retention > 0
    relative = (1 + ETA) * F(1, 1 - ETA)
    assert relative * F(order, retention * (FIXED_CUTOFF - 1)) < SQUARE_LOSS
    mean = 1 + relative * log_upper(F(inverse_cutoff, 2))
    bits = sum(n * len(offsets) for n, offsets in zip(counts, MOD8_OFFSETS))
    offset_sum = sum(n * sum(offsets) for n, offsets in zip(counts, MOD8_OFFSETS))
    required = F((bits - 1) * (bits - 2), 2 * bits) if strict else F(bits - 1, 2)
    mean += F(width - 1, 2) + F(offset_sum, bits)
    success = 1 - mean * F(1, required) - SQUARE_LOSS
    assert success > 0
    strip = F(99, 100)
    squarefree_mass = 1 - F(1, 2 * (SMOOTH - 1))
    lo, hi = masses
    intensities_low = [F(width, k) * strip * squarefree_mass * a for a in lo]
    intensities_high = [F(width, k) * b for b in hi]
    first = (1 - ETA) * retention * success * int_product(
        a**n * F(1, factorial(n)) for n, a in zip(counts, intensities_low)
    )
    second = (1 + ETA) * int_product(
        sum(b**(n + t) * F(1, factorial(n - t) * factorial(t)**2) for t in range(n + 1))
        for n, b in zip(counts, intensities_high)
    )
    return first**2 * F(1, width * second)


def arc_tests():
    # Length threshold, no-chain exclusion, radial multiplier.
    yield F(9, 32), F(1, 5), 1
    for r in range(1, 9):
        for h in range(2, 65):
            length = F((1 << (h - 1)) - 1, 1 << (h + r))
            exclusion = F(1, h)
            if r >= 2:
                exclusion = max(exclusion, min(F(1, 5), F(r, h + r - 1)))
            yield length, exclusion, r + 1


def discrepancy(slope):
    tests = tuple((length, min(excluded, slope * weight))
                  for length, excluded, weight in arc_tests())
    edges = {F(0)} | {length for length, _ in tests}
    return 1 - min(edge + max((b for a, b in tests if edge < a), default=F(0))
                   for edge in edges)


def required_credit(width, mass, target):
    """Infimum of strict improvements for this finite family of arc tests."""
    gap = 1 - target
    tests = tuple(arc_tests())
    edges = {F(0)} | {a for a, _, _ in tests if a <= gap}
    return max(F(0), max(
        min((gap - edge) * F(width - 1, weight) - mass
            for length, excluded, weight in tests if edge < length and edge + excluded > gap)
        for edge in edges
    ))


def raw_cycle(period, active):
    digits = (1,) + (0,) * (period - 1)
    carry = (1,) * active + (0,) * (period - active)
    return tuple(digits[j] + 2 * carry[j - 1] - carry[j] for j in range(period))


def occupied_density(raw, width):
    n = len(raw)
    return F(sum(any(raw[(j+i) % n] for i in range(width)) for j in range(n)), n)


def lift_occupancy(period, rho, width):
    mean_active = rho * period - 1
    active = lower_ticks(mean_active, 0)
    weight = mean_active - active
    assert 1 <= active < active + 1 < period
    short, long = raw_cycle(period, active), raw_cycle(period, active + 1)
    assert (1 - weight) * F(sum(short), period) + weight * F(sum(long), period) == rho
    return (1 - weight) * occupied_density(short, width) + weight * occupied_density(long, width)


def anchored(period, right):
    """Measure of the closed anchored interval, used as a supremum of half-open excesses."""
    return F(sum(F(1 << j, (1 << period) - 1) <= right for j in range(period)), period)


def witness(k, credit, immediate):
    rho = C_LOW * F(1, k)
    first, second, weight, power = WITNESS[k]
    small = F(1, 10**5)
    # A '100' digit component alternates zero-carry and two-carry variants as often as possible.
    share = (3 * rho - 1) * F(1, 2)
    assert raw_cycle(3, 0) == (1, 0, 0)
    assert raw_cycle(3, 2) == (0, 1, 2)
    assert (1 - share) * F(1, 3) + share == rho
    assert 0 < share < 1
    assert small * F(1, 3) * min(share, 1 - share) > credit
    assert small * F(1, 3) * share > immediate
    # Every 2-variant followed by a 0-variant supplies raw 21 in consecutive columns.
    for a, b in product((0, 2), repeat=2):
        combined = raw_cycle(3, a) + raw_cycle(3, b)
        assert occupied_density(combined, 5) == 1
    width, occupancy, _, target = PHASE39[k]
    base, floors = PHASE38[k]
    data = dict(enumerate(floors, base))
    data[width] = max(data[width], occupancy)
    for g, floor in data.items():
        mix = weight * lift_occupancy(first, rho, g) + (1 - weight) * lift_occupancy(second, rho, g)
        assert (1 - small) * mix + small > F(floor, SCALE)
    right = max(F(1 << (period - power), (1 << period) - 1) for period in (first, second))
    mass = (1 - small) * (weight * anchored(first, right) + (1 - weight) * anchored(second, right))
    excess = mass + small * anchored(3, right) - right
    assert excess > target
    if k == 2:
        assert small * (rho - F(1, 3)) < rho - F(1, 2)
        assert rho - (1 - small) * (weight * F(1, first) + (1 - weight) * F(1, second)) - small * F(1, 3) > rho - F(1, 2)
    return excess


def packed(raw):
    value = 0
    for entry in raw:
        value = 2 * value + entry
    return value


def strict_score(raw):
    modulus = 1 << len(raw)
    value = packed(raw)
    return max(0, (value - 1) // modulus)


def check_local_identities():
    cases = 0
    for width in range(2, 5):
        modulus = 1 << width
        rows = tuple(product(range(4), repeat=width))
        for raw in rows:
            value = packed(raw)
            score = strict_score(raw)
            for terminal in range(9):
                running = terminal
                digits = []
                for entry in reversed(raw):
                    running, digit = divmod(entry + running, 2)
                    digits.append(digit)
                carry, residue = divmod(value + terminal, modulus)
                assert running == carry and packed(reversed(digits)) == residue
                indicator = int(value > 0 and residue == 0)
                assert carry - indicator >= score
                cases += 1
            for added in rows:
                total = tuple(a + b for a, b in zip(raw, added))
                assert strict_score(total) >= score + strict_score(added)
    for width in range(2, 8):
        for row in product(range(3), repeat=width):
            count = sum(row)
            distance = sum(j * v for j, v in enumerate(row))
            if max(row) <= 1:
                assert distance >= count * (count - 1) // 2
            # Distance increases to the left. A zero-score row has no double followed by a hit.
            if count >= 2 and all(row[j] < 2 or row[j-1] == 0 for j in range(1, width)):
                assert distance >= (count - 1) * (count - 2) // 2
    return cases


def audit_source(source):
    names = {"F", "Path", "RuntimeError", "ValueError", "all", "any", "dict", "divmod",
             "enumerate", "factorial", "int", "len", "max", "min", "print", "product",
             "range", "reversed", "sum", "tuple", "type", "zip", "isinstance"}
    methods = {"append", "get", "items", "update", "read_text"}
    ast_calls = {"parse", "walk"}
    ast_types = {"Attribute", "Call", "Constant", "Div", "FunctionDef", "Import",
                 "ImportFrom", "Lambda", "Name", "keyword"}
    tree = ast.parse(source)
    names.update(node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value) not in (int, str, bool, type(None)):
            raise ValueError("Non-exact literal")
        if isinstance(node, (ast.Div, ast.Lambda)):
            raise ValueError("Disallowed arithmetic or dynamic function")
        if isinstance(node, ast.Import) and any(alias.name != "ast" or alias.asname for alias in node.names):
            raise ValueError("Disallowed import")
        if isinstance(node, ast.ImportFrom):
            allowed = {"fractions": (("Fraction", "F"),), "itertools": (("product", None),),
                       "math": (("factorial", None),), "pathlib": (("Path", None),)}
            if node.level or tuple((item.name, item.asname) for item in node.names) != allowed.get(node.module):
                raise ValueError("Disallowed import")
        if isinstance(node, ast.Attribute):
            allowed_attributes = methods | {"arg", "asname", "attr", "denominator", "func",
                                            "id", "level", "module", "name", "names", "numerator", "value"}
            if node.attr not in allowed_attributes and (
                not isinstance(node.value, ast.Name) or node.value.id != "ast"
                or node.attr not in ast_calls | ast_types
            ):
                raise ValueError("Disallowed attribute")
        if isinstance(node, ast.Call):
            callee = node.func
            direct = isinstance(callee, ast.Name) and callee.id in names
            method = isinstance(callee, ast.Attribute) and callee.attr in methods
            ast_call = (isinstance(callee, ast.Attribute) and isinstance(callee.value, ast.Name)
                        and callee.value.id == "ast" and callee.attr in ast_calls)
            if not (direct or method or ast_call):
                raise ValueError("Disallowed call")


def verify_audit():
    audit_source(Path(__file__).read_text(encoding="utf-8"))
    for sample in ("x / y", "a /= 2", "0.25", "2j", "float(1)", "eval('1')", "x.__class__",
                   "__import__('os')", "import os", "from math import exp", "F(1).limit_denominator()"):
        try:
            audit_source(sample)
        except ValueError:
            continue
        raise ValueError("AST audit accepted a forbidden sample")
    print("AST audit passed with 11 rejection tests")


def main():
    if not __debug__:
        raise RuntimeError("Run the certificate with assertions enabled")
    verify_audit()
    cases = check_local_identities()
    assert cases == 3024
    masses = mark_masses()
    immediate = packing(2, PAIR[2], masses, False)
    immediate_ticks = lower_ticks(immediate, 18)
    assert immediate_ticks == 4369287
    assert F(immediate_ticks, 10**18) > F(3245, 10**21) * 10**6
    print("E(4) immediate carry floor", decimal(immediate_ticks, 18))
    for k, (width, occ, old, target) in PHASE39.items():
        credit = packing(k, CREDIT[k], masses, True)
        mass = F(occ, SCALE) - C_HIGH * F(1, k)
        slope = (mass + credit) * F(1, width - 1)
        bound = discrepancy(slope)
        threshold = required_credit(width, mass, target)
        excess = witness(k, credit, immediate if k == 2 else F(0))
        assert bound < F(old, SCALE)
        assert bound > target and threshold > credit
        display = (lower_ticks(credit, 21), upper_ticks(bound, 15),
                   upper_ticks(threshold, 12), lower_ticks(excess, 12))
        assert display == EXPECTED[k]
        print(f"E({1 << k}) credit, D+ ceiling, sufficient total credit, witness excess")
        print(*(decimal(ticks, places) for ticks, places in zip(display, (21, 15, 12, 12))))
        if k == 2:
            upper_carry = C_HIGH * F(1, 2) - slope
            carry_ticks = upper_ticks(upper_carry, 12)
            assert carry_ticks == 645869080406
            print("E(4) carry ceiling", decimal(carry_ticks, 12))
    assert C_LOW * F(1, 2) - F(1, 2) == F(1695515, 10**7)
    assert C_HIGH * F(1, 2) - F(1, 2) == F(169558, 10**6)
    print("Replay passed", cases, "carry and packed-residue checks")


if __name__ == "__main__":
    main()
