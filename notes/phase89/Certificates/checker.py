"""Exact finite radix certificates. Run with --details for full rational records."""
from dataclasses import dataclass, replace
from fractions import Fraction as Q
from math import ceil, floor, isqrt
import sys


class Rejected(ValueError):
    """A certificate or claimed consequence failed verification."""


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q
    left_closed: bool = True
    right_closed: bool = True

    def __post_init__(self):
        require(type(self.lo) in (int, Q) and type(self.hi) in (int, Q) and
                type(self.left_closed) is bool and type(self.right_closed) is bool,
                "expected rational endpoints and Boolean flags")
        object.__setattr__(self, "lo", Q(self.lo))
        object.__setattr__(self, "hi", Q(self.hi))
        require(self.lo < self.hi or
                (self.lo == self.hi and self.left_closed and self.right_closed),
                "empty enclosure")

    @property
    def width(self):
        return self.hi - self.lo

    def affine(self, scale, offset=0):
        require(scale > 0, "nonpositive scale")
        return Interval(scale * self.lo + offset, scale * self.hi + offset,
                        self.left_closed, self.right_closed)

    def covers(self, other):
        left = self.lo < other.lo or (
            self.lo == other.lo and (self.left_closed or not other.left_closed))
        right = self.hi > other.hi or (
            self.hi == other.hi and (self.right_closed or not other.right_closed))
        return left and right

    def intersects(self, other):
        lo = max(self.lo, other.lo)
        hi = min(self.hi, other.hi)
        if lo != hi:
            return lo < hi
        point = Interval(lo, lo)
        return self.covers(point) and other.covers(point)

    def floors(self, scale):
        upper = self.hi * scale
        return floor(self.lo * scale), (
            floor(upper) if self.right_closed else ceil(upper) - 1)


def atan_bounds(z, terms):
    head = sum(((-1)**j * z**(2*j + 1) / (2*j + 1)
                for j in range(terms)), Q(0))
    other = head + (-1)**terms * z**(2*terms + 1) / (2*terms + 1)
    return min(head, other), max(head, other)


def log_bounds(z, terms):
    head = 2 * sum((z**(2*j + 1) / (2*j + 1)
                    for j in range(terms)), Q(0))
    return head, head + 2*z**(2*terms + 1) / ((2*terms + 1)*(1-z*z))


def exp_bounds(z, terms):
    term = head = Q(1)
    for j in range(1, terms + 1):
        term *= z / j
        head += term
    first = term*z / (terms + 1)
    return head, head + first / (1 - z / (terms + 2))


def odd_series_recurrence(z, terms, alternating):
    head, power = Q(0), z
    ratio = -z*z if alternating else z*z
    for j in range(terms):
        head += power / (2*j + 1)
        power *= ratio
    next_term = power / (2*terms + 1)
    if alternating:
        other = head + next_term
        return min(head, other), max(head, other)
    return 2*head, 2*(head + next_term/(1-ratio))


def half_exp_horner(terms):
    head, denominator = Q(1), 1
    for j in range(terms, 0, -1):
        head = 1 + head/(2*j)
        denominator *= 2*j
    first = Q(1, denominator*2*(terms + 1))
    hi = head + first/(1-Q(1, 2*(terms + 2)))
    return head*head, hi*hi


def roots(d, precision, alternate):
    if not alternate:
        unit = 1 << precision
        n = isqrt(d * unit * unit)
        return Q(n, unit), Q(n + 1, unit)
    lo, hi = Q(1), Q(3)
    for _ in range(precision + 1):
        mid = (lo + hi) / 2
        if mid * mid < d:
            lo = mid
        else:
            hi = mid
    return lo, hi


RULES = {
    "pi": ("Machin 16 atan(1/5)-4 atan(1/239)", "4(atan(1/2)+atan(1/3))"),
    "e": ("factorial series exp(1)", "square of factorial series exp(1/2)"),
    "ln2": ("log odd series z=1/3", "log odd series z=1/5 plus z=1/7"),
    "ln3": ("log odd series z=1/2", "log odd series z=1/3 plus z=1/5"),
    "atan_half": ("alternating atan(1/2)", "atan(1/3)+atan(1/7)"),
    "sqrt2": ("scaled integer square root", "rational bisection for square 2"),
    "phi": ("(1+scaled square root of 5)/2", "(1+bisected square root of 5)/2"),
}


def arithmetic(name, precision, alternate=False):
    """Return a strict outward enclosure proved by the named arithmetic rule."""
    require(name in RULES and type(precision) is int and precision >= 1,
            "unknown rule or invalid precision")
    if name in ("sqrt2", "phi"):
        d = 2 if name == "sqrt2" else 5
        lo, hi = roots(d, precision, alternate)
        require(lo*lo < d < hi*hi, "square-root bracket failed")
        if name == "phi":
            lo, hi = (1+lo)/2, (1+hi)/2
    elif name == "e":
        lo, hi = half_exp_horner(precision) if alternate else exp_bounds(Q(1), precision)
    elif name in ("ln2", "ln3"):
        radices = {"ln2": ((3,), (5, 7)), "ln3": ((2,), (3, 5))}
        pairs = [
            odd_series_recurrence(Q(1, d), precision, False) if alternate
            else log_bounds(Q(1, d), precision)
            for d in radices[name][alternate]
        ]
        lo = sum(pair[0] for pair in pairs)
        hi = sum(pair[1] for pair in pairs)
    elif name == "pi" and not alternate:
        a, b = atan_bounds(Q(1, 5), precision)
        c, d = atan_bounds(Q(1, 239), precision)
        lo, hi = 16*a-4*d, 16*b-4*c
    elif name == "pi":
        a, b = odd_series_recurrence(Q(1, 2), precision, True)
        c, d = odd_series_recurrence(Q(1, 3), precision, True)
        lo, hi = 4*(a+c), 4*(b+d)
    elif alternate:
        a, b = odd_series_recurrence(Q(1, 3), precision, True)
        c, d = odd_series_recurrence(Q(1, 7), precision, True)
        lo, hi = a+c, b+d
    else:
        lo, hi = atan_bounds(Q(1, 2), precision)
    return Interval(lo, hi, False, False)


@dataclass(frozen=True)
class Window:
    base: int
    start: int
    starts: int
    word: tuple

    def __post_init__(self):
        require(all(type(value) is int for value in
                    (self.base, self.start, self.starts)) and
                self.base >= 2 and self.start >= 0 and self.starts >= 1 and
                isinstance(self.word, tuple) and len(self.word) >= 1 and
                all(type(d) is int and 0 <= d < self.base for d in self.word),
                "invalid window")

    @property
    def digits(self):
        return self.starts + len(self.word) - 1

    @property
    def value(self):
        value = 0
        for digit in self.word:
            value = self.base*value + digit
        return value


def extract(enclosure, window):
    base = window.base
    modulus = base**window.digits
    low, high = enclosure.floors(base**window.start * modulus)
    if low != high:
        return None
    residue = low % modulus
    digits = []
    for _ in range(window.digits):
        residue, digit = divmod(residue, base)
        digits.append(digit)
    return tuple(reversed(digits))


def extract_long(enclosure, window):
    """Check individual cylinders by rational containment and repeated shifts."""
    remaining = enclosure
    digits = []
    for i in range(window.start + window.digits + 1):
        # The first step removes the integer part, including for negative inputs.
        cell = remaining.lo.numerator // remaining.lo.denominator
        cylinder = Interval(Q(cell), Q(cell + 1), True, False)
        if not cylinder.covers(remaining):
            return None
        if i > window.start:
            digits.append(cell)
        remaining = remaining.affine(window.base, -cell * window.base)
    return tuple(digits)


def word_counts(enclosure, window):
    """Return inclusive lower/upper bounds on the overlapping count."""
    modulus = window.base**len(window.word)
    scale = window.base**(window.start + len(window.word))
    word = window.value
    must = may = 0
    for _ in range(window.starts):
        low, high = enclosure.floors(scale)
        must += low == high and low % modulus == word
        may += low + ((word - low) % modulus) <= high
        scale *= window.base
    return must, may


def interval_counts(enclosure, window, a, b):
    """Count visits to the half-open interval [a,b) with inclusive bounds."""
    require(type(a) in (int, Q) and type(b) in (int, Q) and
            0 <= a <= b <= 1, "invalid orbit interval")
    if a == b:
        return 0, 0
    if a == 0 and b == 1:
        return window.starts, window.starts
    scale = window.base**window.start
    must = may = 0
    for _ in range(window.starts):
        lift = enclosure.affine(scale)
        cell = floor(lift.lo)
        # The translates in cells at and immediately after floor(lo) suffice
        # to decide intersection. Containment can use only the first cell.
        first = Interval(Q(cell)+a, Q(cell)+b, True, False)
        second = first.affine(1, 1)
        must += first.covers(lift)
        may += first.intersects(lift) or second.intersects(lift)
        scale *= window.base
    return must, may


def discrepancy(points):
    """Exact extreme interval discrepancy for a nonempty rational point cloud."""
    ordered = sorted(points)
    n = len(ordered)
    upper = max(Q(i+1, n)-y for i, y in enumerate(ordered))
    lower = min(Q(i, n)-y for i, y in enumerate(ordered))
    return upper - lower


def discrepancy_bounds(enclosure, window):
    """Sandwich extreme discrepancy by circular displacement from midpoints."""
    mid = (enclosure.lo + enclosure.hi) / 2
    scale = window.base**window.start
    radius = enclosure.width * window.base**(
        window.start + window.starts - 1) / 2
    if radius >= Q(1, 2):
        return Q(0), Q(1)
    points = []
    for _ in range(window.starts):
        points.append((mid*scale) % 1)
        scale *= window.base
    center = discrepancy(points)
    return max(Q(0), center-2*radius), min(Q(1), center+2*radius)


@dataclass(frozen=True)
class Certificate:
    name: str
    precision: int
    window: Window
    enclosure: Interval
    alternate: Interval
    width_budget: Q
    digits: tuple | None


def verify(certificate):
    w = certificate.window
    primary = arithmetic(certificate.name, certificate.precision)
    alternate = arithmetic(certificate.name, certificate.precision, True)
    require(certificate.enclosure.covers(primary) and
            certificate.alternate.covers(alternate), "arithmetic enclosure failed")
    require(type(certificate.width_budget) in (int, Q) and
            certificate.enclosure.width <= certificate.width_budget and
            certificate.alternate.width <= certificate.width_budget,
            "claimed precision failed")
    digits = extract(certificate.enclosure, w)
    require(digits == certificate.digits, "digit claim failed")
    alternate_digits = extract_long(certificate.alternate, w)
    counts = word_counts(certificate.enclosure, w)
    if digits is not None:
        require(alternate_digits == digits, "independent extraction failed")
        observed = sum(digits[i:i+len(w.word)] == w.word for i in range(w.starts))
        require(counts == (observed, observed), "overlapping count failed")
    # Also compare the independent interval count of the word cylinder.
    modulus = w.base**len(w.word)
    alternative = interval_counts(certificate.alternate, w,
                                  Q(w.value, modulus), Q(w.value+1, modulus))
    require(max(alternative[0], counts[0]) <= min(alternative[1], counts[1]),
            "independent count failed")
    primary_d = discrepancy_bounds(certificate.enclosure, w)
    alternate_d = discrepancy_bounds(certificate.alternate, w)
    bounds = max(primary_d[0], alternate_d[0]), min(primary_d[1], alternate_d[1])
    require(bounds[0] <= bounds[1], "independent discrepancy failed")
    return (max(alternative[0], counts[0]), min(alternative[1], counts[1])), bounds


def require_onset(start, effective_onset):
    require(effective_onset is not None and start >= effective_onset,
            "effective onset unavailable or too late")


def require_coverage(observed, required):
    require(all(n in observed for n in required), "missing required cutoffs")


def rejects(action, message):
    try:
        action()
    except Rejected as error:
        require(str(error) == message, "unexpected rejection reason")
    else:
        raise Rejected("corruption was accepted")


FIXTURES = (
    ("pi", Window(10, 0, 24, (1, 4))),
    ("e", Window(10, 0, 24, (1, 8))),
    ("ln2", Window(2, 0, 64, (0, 1))),
    ("ln3", Window(2, 3, 64, (0, 0))),
    ("atan_half", Window(2, 0, 64, (0, 1))),
    ("sqrt2", Window(10, 0, 24, (1, 4))),
    ("phi", Window(2, 0, 64, (1, 1))),
)


def boundary_checks():
    w = Window(2, 0, 3, (0,))
    all_max = Interval(Q(7, 8), Q(1), True, False)
    seam = replace(all_max, right_closed=True)
    require(extract(all_max, w) == (1, 1, 1) == extract_long(all_max, w),
            "maximal cylinder failed")
    require(extract(seam, w) is None and extract_long(seam, w) is None,
            "integer carry failed")
    require(word_counts(seam, w) == (0, 3), "seam counts failed")
    require(interval_counts(seam, w, Q(0), Q(1, 2)) == (0, 3),
            "seam visits failed")
    zero = Interval(Q(0), Q(0))
    require(extract(zero, w) == (0, 0, 0) == extract_long(zero, w),
            "terminating zero failed")
    require(discrepancy_bounds(zero, w) == (1, 1), "repeated orbit failed")
    require(discrepancy([Q(0), Q(1, 2), Q(1, 2), Q(3, 4)]) == Q(1, 2),
            "sorted ties failed")
    negative = Interval(Q(-1, 8), Q(-1, 8))
    require(extract(negative, w) == (1, 1, 1) == extract_long(negative, w),
            "negative fractional part failed")
    require(word_counts(Interval(Q(-1), Q(1)), w) == (0, 3),
            "multi-period count failed")
    require(interval_counts(zero, w, Q(0), Q(0)) == (0, 0) and
            interval_counts(seam, w, Q(0), Q(1)) == (3, 3),
            "empty or full interval failed")
    boundary = Interval(Q(499, 1000), Q(1, 2))
    require(extract(boundary, w) is None and
            extract(replace(boundary, right_closed=False), w) == (0, 1, 1),
            "noninteger digit carry failed")


def continuation_checks():
    # Binary .1011 followed by either zeros or the repeating word 01.
    prefix = Q(11, 16)
    flat = Interval(prefix, prefix)
    alternating = prefix + Q(1, 48)
    periodic = Interval(alternating, alternating)
    common = Interval(prefix, Q(12, 16), True, False)
    prefix_window = Window(2, 0, 3, (0, 1))
    tail_window = Window(2, 4, 8, (1,))
    require(extract(flat, prefix_window) == (1, 0, 1, 1) ==
            extract(periodic, prefix_window) == extract(common, prefix_window) and
            common.covers(flat) and common.covers(periodic), "prefix splice failed")
    require(word_counts(flat, prefix_window) == (1, 1) ==
            word_counts(periodic, prefix_window), "prefix counts differ")
    require(word_counts(flat, tail_window) == (0, 0) and
            word_counts(periodic, tail_window) == (4, 4), "tail control failed")
    require(not flat.covers(periodic), "exact enclosure failed to separate tails")
    drift = [0, 1]
    for j in range(1, 8):
        n = 1 << j
        drift.extend([0]*(n//2))
        require(3*sum(drift) == len(drift), "between-cutoff drift failed")
        drift.extend([1]*(n//2))
        require(2*sum(drift) == len(drift), "dyadic balance failed")


def main(details=False):
    first = None
    for name, window in FIXTURES:
        precision = 128
        primary = arithmetic(name, precision)
        alternate = arithmetic(name, precision, True)
        digits = extract(primary, window)
        require(digits is not None, "fixture needs refinement")
        certificate = Certificate(name, precision, window, primary, alternate,
                                  Q(1, 2**120), digits)
        counts, bounds = verify(certificate)
        if name == "pi":
            require(digits[:8] == (1, 4, 1, 5, 9, 2, 6, 5), "decimal anchor failed")
        if name == "ln2":
            require(digits[:8] == (1, 0, 1, 1, 0, 0, 0, 1), "binary anchor failed")
        if first is None:
            first = certificate
        print(f"{name} base={window.base} start={window.start} "
              f"starts={window.starts} word={''.join(map(str, window.word))} verified")
        if details:
            print("rules", RULES[name])
            print("certificate", certificate)
            print("word count", counts, "extreme discrepancy", bounds)
            scale = window.base**(window.start + window.digits)
            cell, _ = primary.floors(scale)
            print("scaled clearance", min(primary.lo*scale-cell,
                                           cell+1-primary.hi*scale))
    boundary_checks()
    continuation_checks()
    print("half-open carries, repeated endpoints and opposite tails verified")

    # Corrupt separate fields. Test exact error messages so unrelated failures
    # cannot count as successful rejection.
    changed = ((first.digits[0]+1) % first.window.base,) + first.digits[1:]
    rejects(lambda: verify(replace(first, digits=changed)), "digit claim failed")
    rejects(lambda: verify(replace(first, width_budget=Q(0))),
            "claimed precision failed")
    rejects(lambda: verify(replace(first, enclosure=first.enclosure.affine(1, Q(1, 10)))),
            "arithmetic enclosure failed")
    rejects(lambda: require_onset(64, None), "effective onset unavailable or too late")
    rejects(lambda: require_onset(64, 65), "effective onset unavailable or too late")
    require_onset(64, 64)
    dyadic = {1 << j for j in range(1, 9)}
    rejects(lambda: require_coverage(dyadic, range(2, 257)), "missing required cutoffs")
    print("corrupt digit, enclosure, precision, onset and cutoff claims rejected")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--details"]), "usage: checker.py [--details]")
    main(sys.argv[1:] == ["--details"])
