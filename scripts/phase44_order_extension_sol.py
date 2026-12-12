"""Exact stationary word laws and rational order-extension certificates."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product


def rational(value):
    if isinstance(value, (int, str, Fraction)) and not isinstance(value, bool):
        return Fraction(value)
    raise TypeError("expected an integer, rational string, or Fraction")


def add_scaled(target, source, scale):
    for index, coefficient in source.items():
        value = target.get(index, 0) + scale * coefficient
        if value:
            target[index] = value
        else:
            target.pop(index, None)


def dot(coefficients, point):
    return sum((value * point.get(index, 0) for index, value in coefficients.items()), Fraction(0))


@dataclass
class Row:
    """A sparse row; strict is reserved for the feasibility verifier."""

    coefficients: dict
    rhs: Fraction
    strict: bool = False

    def __post_init__(self):
        converted = {i: rational(value) for i, value in self.coefficients.items()}
        self.coefficients = {i: value for i, value in converted.items() if value}
        self.rhs = rational(self.rhs)

    def holds(self, point):
        value = dot(self.coefficients, point)
        return value < self.rhs if self.strict else value <= self.rhs


def verify_dual(rows, weights, *, extra=None):
    """Replay a nonnegative weighted sum yielding an impossible constant row."""
    coefficients = {}
    rhs = Fraction(0)
    strict = False
    for index, weight in weights.items():
        weight = rational(weight)
        if type(index) is not int or not 0 <= index < len(rows) + (extra is not None) or weight <= 0:
            return False
        row = extra if index == len(rows) else rows[index]
        add_scaled(coefficients, row.coefficients, weight)
        rhs += weight * row.rhs
        strict |= row.strict
    return not coefficients and (rhs < 0 or (rhs == 0 and strict))


def compact(items):
    """Keep the strongest representative of each positively proportional row."""
    unique = {}
    for row, weights in items:
        if not row.coefficients:
            if not row.holds({}):
                return [], weights
            continue
        scale = 1 / abs(row.coefficients[min(row.coefficients)])
        row = Row({i: v * scale for i, v in row.coefficients.items()}, row.rhs * scale, row.strict)
        key = tuple(sorted(row.coefficients.items()))
        old = unique.get(key)
        if old is None or (row.rhs, not row.strict) < (old[0].rhs, not old[0].strict):
            unique[key] = row, {i: v * scale for i, v in weights.items()}
    return list(unique.values()), None


def choose_variable(items):
    positive, negative = Counter(), Counter()
    for row, _ in items:
        for i, value in row.coefficients.items():
            (positive if value > 0 else negative)[i] += 1
    return min(positive.keys() | negative.keys(), key=lambda i: (positive[i] * negative[i], i))


class _PivotBudgetExhausted(Exception):
    """The current solve has no budget for another elimination step."""


def eliminate(items, variable, *, charge_pivot=None):
    positive, negative, rest = [], [], []
    for row, weights in items:
        value = row.coefficients.get(variable, 0)
        bucket = positive if value > 0 else negative if value < 0 else rest
        bucket.append((row, weights))
    yield from rest
    for (upper, upper_weights), (lower, lower_weights) in product(positive, negative):
        if charge_pivot is not None:
            charge_pivot()
        up = -lower.coefficients[variable]
        down = upper.coefficients[variable]
        coefficients = {}
        weights = {}
        add_scaled(coefficients, upper.coefficients, up)
        add_scaled(coefficients, lower.coefficients, down)
        add_scaled(weights, upper_weights, up)
        add_scaled(weights, lower_weights, down)
        yield Row(coefficients, up * upper.rhs + down * lower.rhs, upper.strict or lower.strict), weights


def lift_point(history):
    point = {}
    for variable, items in reversed(history):
        lowers, uppers = [], []
        for row, _ in items:
            coefficient = row.coefficients.get(variable, 0)
            if coefficient:
                bound = (row.rhs - dot(row.coefficients, point)) / coefficient
                (uppers if coefficient > 0 else lowers).append(bound)
        low, high = max(lowers, default=None), min(uppers, default=None)
        if low is None:
            value = 0 if high is None else high - 1
        else:
            value = low + 1 if high is None else (low + high) / 2
        if value:
            point[variable] = value
    return point


def feasible(rows, seed=None, *, charge_pivot=None):
    """Return (rational point, None) or (None, exact Farkas weights)."""
    point = {} if seed is None else seed
    if all(row.holds(point) for row in rows):
        return point, None
    items, dual = compact((row, {i: Fraction(1)}) for i, row in enumerate(rows))
    history = []
    while items and dual is None:
        variable = choose_variable(items)
        history.append((variable, items))
        items, dual = compact(eliminate(items, variable, charge_pivot=charge_pivot))
    if dual is not None:
        return None, dual
    return lift_point(history), None


def remove_pivots(coefficients, pivots, *, charge_pivot=None):
    value = Fraction(0)
    while (index := min((i for i in coefficients if i in pivots), default=None)) is not None:
        if charge_pivot is not None:
            charge_pivot()
        scale = coefficients[index]
        known = pivots[index]
        add_scaled(coefficients, known.coefficients, -scale)
        value += scale * known.rhs
    return value


def echelon(rows, *, charge_pivot=None):
    """Return normalized pivot equations in a deterministic elimination order."""
    pivots = {}
    for row in rows:
        coefficients = row.coefficients.copy()
        rhs = row.rhs - remove_pivots(coefficients, pivots, charge_pivot=charge_pivot)
        if coefficients:
            if charge_pivot is not None:
                charge_pivot()
            i = min(coefficients)
            scale = coefficients[i]
            pivots[i] = Row({j: value / scale for j, value in coefficients.items()}, rhs / scale)
        elif rhs:
            raise ValueError("inconsistent equality rows")
    return pivots


def negate(row, *, strict=False):
    return Row({i: -v for i, v in row.coefficients.items()}, -row.rhs, strict)


def equality_query(row):
    return Row(row.coefficients, row.rhs, strict=True)


def row_key(row):
    return tuple(sorted(row.coefficients.items())), row.rhs


def exclusion_system(rows, violated):
    """Add only the equations fixing the offending row's support to zero."""
    return [*rows, *(Row({i: 1 if v < 0 else -1}, 0)
                     for i, v in sorted(rows[violated].coefficients.items()))]


@dataclass
class ExtensionResult:
    status: str
    rows: list
    point: dict | None
    tight: dict
    pivots: dict
    remaining: tuple
    dual: dict | None = None
    violated: int | None = None

    def implied_value(self, row):
        """Return the forced value of a linear expression in reduced coordinates."""
        if self.status == "incomplete":
            raise ValueError("the search is incomplete")
        if self.point is None:
            raise ValueError("the system is infeasible")
        coefficients = row.coefficients.copy()
        value = remove_pivots(coefficients, self.pivots)
        return None if coefficients else value


class OrderExtension:
    """Lexicographic words with the last digit of each endpoint as reference."""

    def __init__(self, base, order, lower=None):
        if type(base) is not int or type(order) is not int or base < 2 or order < 2:
            raise ValueError("expected integer base and order at least two")
        self.base, self.order = base, order
        self.middle_count = base ** (order - 2)
        self.lower_size = base ** (order - 1)
        self.size = base ** order
        self.dimension = self.middle_count * (base - 1) ** 2
        self.lower = ((Fraction(1, self.lower_size),) * self.lower_size if lower is None
                      else tuple(rational(value) for value in lower))
        if len(self.lower) != self.lower_size or min(self.lower) < 0 or sum(self.lower) != 1:
            raise ValueError("lower law must be a probability vector of length base**(order-1)")
        self.uniform_lower = all(value == Fraction(1, self.lower_size) for value in self.lower)
        self.middle_mass = tuple(sum(self.lower[a * self.middle_count + u] for a in range(base))
                                 for u in range(self.middle_count))
        if any(self.middle_mass[u] != sum(self.lower[u * base:u * base + base])
               for u in range(self.middle_count)):
            raise ValueError("lower law must have equal prefix and suffix marginals")

    def cell(self, a, u, c):
        return (a * self.middle_count + u) * self.base + c

    def decode(self, word):
        au, c = divmod(word, self.base)
        a, u = divmod(au, self.middle_count)
        return a, u, c

    def coordinate(self, u, i, j):
        side = self.base - 1
        return (u * side + i) * side + j

    def coordinate_word(self, index):
        ui, j = divmod(index, self.base - 1)
        u, i = divmod(ui, self.base - 1)
        return self.cell(i, u, j)

    def particular(self, word):
        a, u, c = self.decode(word)
        b = self.base
        return (self.lower[a * self.middle_count + u] + self.lower[u * b + c]) / b - self.middle_mass[u] / b**2

    def cell_coefficients(self, word):
        a, u, c = self.decode(word)
        side = self.base - 1
        left = range(side) if a == side else (a,)
        right = range(side) if c == side else (c,)
        sign = -1 if (a == side) != (c == side) else 1
        return {self.coordinate(u, i, j): sign for i, j in product(left, right)}

    def reduce(self, row):
        coefficients, rhs = {}, row.rhs
        for word, weight in row.coefficients.items():
            if type(word) is not int or not 0 <= word < self.size:
                raise ValueError("invalid word index")
            add_scaled(coefficients, self.cell_coefficients(word), weight)
            rhs -= weight * self.particular(word)
        return Row(coefficients, rhs, row.strict)

    def expand(self, point):
        point = {index: rational(value) for index, value in point.items()}
        return tuple(self.particular(w) + dot(self.cell_coefficients(w), point) for w in range(self.size))

    def inequality_system(self, equalities=(), inequalities=()):
        rows = []
        for row in equalities:
            if row.strict:
                raise ValueError("equalities must be closed")
            reduced = self.reduce(row)
            rows.extend((reduced, negate(reduced)))
        rows.extend(self.reduce(row) for row in inequalities)
        if any(row.strict for row in rows):
            raise ValueError("extension constraints must be closed")
        rows.extend(Row({i: -v for i, v in self.cell_coefficients(w).items()}, self.particular(w))
                    for w in range(self.size))
        return rows

    def solve(self, *, equalities=(), inequalities=(), max_pivots=None):
        """Solve exactly, with an optional shared budget for elimination steps."""
        if max_pivots is not None and (type(max_pivots) is not int or max_pivots < 0):
            raise ValueError("max_pivots must be a nonnegative integer or None")
        rows = self.inequality_system(equalities, inequalities)

        def charge_pivot():
            nonlocal max_pivots
            if max_pivots == 0:
                raise _PivotBudgetExhausted
            max_pivots -= 1

        try:
            return self._solve(rows, charge_pivot if max_pivots is not None else None)
        except _PivotBudgetExhausted:
            return ExtensionResult("incomplete", rows, None, {}, {}, ())

    def _solve(self, rows, charge_pivot):
        point, dual = feasible(rows, charge_pivot=charge_pivot)
        if point is None:
            return ExtensionResult("infeasible", rows, None, {}, {}, (), dual)
        indices = {row_key(row): i for i, row in enumerate(rows)}
        tight = {}
        for index, row in enumerate(rows):
            if dot(row.coefficients, point) != row.rhs or not row.coefficients:
                continue
            opposite = indices.get(row_key(negate(row)))
            if opposite is not None:
                tight[index] = {opposite: Fraction(1), len(rows): Fraction(1)}
                continue
            other, proof = feasible([*rows, equality_query(row)], seed=point, charge_pivot=charge_pivot)
            if proof is not None:
                tight[index] = proof
            else:
                point = midpoint(point, other)
        pivots = echelon((rows[i] for i in tight), charge_pivot=charge_pivot)
        remaining = tuple(i for i in range(self.dimension) if i not in pivots)
        if not self.uniform_lower:
            prefix = next(i for i, v in enumerate(self.lower) if v != Fraction(1, self.lower_size))
            dual = dict.fromkeys(range(self.base + 1), Fraction(1))
            return ExtensionResult("uniform-excluded-by-lower", rows, point, tight, pivots, remaining, dual, prefix)
        violated = next((i for i, row in enumerate(rows) if row.rhs < 0), None)
        if violated is not None:
            dual = {violated: Fraction(1)}
            for j, (_, value) in enumerate(sorted(rows[violated].coefficients.items())):
                dual[len(rows) + j] = abs(value)
            return ExtensionResult("uniform-excluded", rows, point, tight, pivots, remaining, dual, violated)
        if not remaining:
            return ExtensionResult("uniform-forced", rows, point, tight, pivots, remaining)
        if not point:
            point = perturb(rows, pivots, remaining[0])
        return ExtensionResult("countermodel", rows, point, tight, pivots, remaining)

    def implied_word_value(self, result, word):
        reduced = self.reduce(Row({word: 1}, 0))
        value = result.implied_value(reduced)
        return None if value is None else value - reduced.rhs

    def lower_exclusion_system(self, prefix):
        target = Fraction(1, self.lower_size)
        sign = 1 if self.lower[prefix] < target else -1
        words = range(prefix * self.base, (prefix + 1) * self.base)
        return [Row(dict.fromkeys(words, sign), sign * self.lower[prefix]),
                *(Row({w: -sign}, -sign * Fraction(1, self.size)) for w in words)]


def midpoint(left, right):
    return {i: value for i in left.keys() | right.keys()
            if (value := (left.get(i, Fraction(0)) + right.get(i, 0)) / 2)}


def perturb(rows, pivots, free):
    direction = {free: Fraction(1)}
    for index in sorted(pivots, reverse=True):
        value = -dot(pivots[index].coefficients, direction)
        if value:
            direction[index] = value
    bounds = [row.rhs / slope for row in rows if (slope := dot(row.coefficients, direction)) > 0]
    amount = min(bounds, default=Fraction(1)) / 2
    return {i: amount * value for i, value in direction.items()}


def verify_result(problem, result, *, equalities=(), inequalities=()):
    """Replay the receipt against the original word constraints, without LP search."""
    rows = problem.inequality_system(equalities, inequalities)
    if result.rows != rows:
        return False
    if result.status == "infeasible":
        return result.point is None and result.dual is not None and verify_dual(rows, result.dual)
    if result.point is None or any(type(i) is not int or not 0 <= i < problem.dimension
                                   for i in result.point):
        return False
    point = {i: rational(value) for i, value in result.point.items()}
    if not all(row.holds(point) for row in rows):
        return False
    for index, proof in result.tight.items():
        if type(index) is not int or not 0 <= index < len(rows):
            return False
        if not verify_dual(rows, proof, extra=equality_query(rows[index])):
            return False
    if any(row.coefficients and dot(row.coefficients, point) == row.rhs and i not in result.tight
           for i, row in enumerate(rows)):
        return False
    pivots = echelon(rows[i] for i in result.tight)
    remaining = tuple(i for i in range(problem.dimension) if i not in pivots)
    if result.pivots != pivots or result.remaining != remaining:
        return False
    if result.status == "uniform-forced":
        return problem.uniform_lower and not remaining and all(row.holds({}) for row in rows)
    if result.status == "countermodel":
        return problem.uniform_lower and bool(remaining) and any(point.values()) and all(row.holds({}) for row in rows)
    if result.status == "uniform-excluded-by-lower":
        i = result.violated
        return (not problem.uniform_lower and type(i) is int and 0 <= i < problem.lower_size
                and result.dual is not None and verify_dual(problem.lower_exclusion_system(i), result.dual))
    if result.status == "uniform-excluded":
        i = result.violated
        return (problem.uniform_lower and type(i) is int and 0 <= i < len(rows) and rows[i].rhs < 0
                and result.dual is not None and verify_dual(exclusion_system(rows, i), result.dual))
    return False


def endpoint_projection(matrix):
    """Return the exact zero-row-sum, zero-column-sum part of one middle matrix."""
    b = len(matrix)
    entries = tuple(tuple(rational(value) for value in row) for row in matrix)
    if b < 2 or any(len(row) != b for row in entries):
        raise ValueError("expected a square matrix of size at least two")
    rows = tuple(sum(row) / b for row in entries)
    columns = tuple(sum(column) / b for column in zip(*entries))
    mean = sum(rows) / b
    return tuple(tuple(entries[a][c] - rows[a] - columns[c] + mean for c in range(b)) for a in range(b))


def helmert(base):
    return tuple(tuple(1 if a < j else -j if a == j else 0 for a in range(base)) for j in range(1, base))


def matrix_coordinates(matrix, contrasts):
    """Compute raw endpoint correlations via two small matrix products."""
    left = [[sum(x * y for x, y in zip(contrast, column)) for column in zip(*matrix)]
            for contrast in contrasts]
    return tuple(tuple(sum(x * y for x, y in zip(row, contrast)) for contrast in contrasts) for row in left)


def walsh(values):
    """Unnormalized binary transform for the sign 2*digit-1, indexed by bit masks."""
    values = [rational(value) for value in values]
    size = len(values)
    if not size or size & (size - 1):
        raise ValueError("expected a positive power-of-two size")
    step = 1
    while step < size:
        for start in range(0, size, 2 * step):
            for i in range(start, start + step):
                x, y = values[i], values[i + step]
                values[i], values[i + step] = x + y, y - x
        step *= 2
    return tuple(values)


def inverse_walsh(moments):
    # The sign convention multiplies each row of the usual Walsh transform by parity.
    moments = tuple(rational(v) for v in moments)
    signed = (v if mask.bit_count() % 2 == 0 else -v for mask, v in enumerate(moments))
    transformed = walsh(signed)
    return tuple((-v if w.bit_count() % 2 else v) / len(moments) for w, v in enumerate(transformed))


def binary_reconstruction(prefix, suffix, anchored):
    """Inverse for two compatible marginals and moments ordered by interior mask."""
    prefix, suffix, anchored = (tuple(rational(v) for v in data) for data in (prefix, suffix, anchored))
    if len(prefix) != len(suffix) or len(prefix) != 2 * len(anchored):
        raise ValueError("marginals and anchored moments have incompatible lengths")
    lower = len(prefix)
    moments = list(walsh(suffix)) + [Fraction(0)] * lower
    moments[lower::2] = walsh(prefix)[lower // 2:]
    moments[lower + 1::2] = anchored
    return inverse_walsh(moments)


def pack(digits, base):
    result = 0
    for digit in digits:
        result = result * base + digit
    return result


def digits(word, base, length):
    result = [0] * length
    for i in reversed(range(length)):
        word, result[i] = divmod(word, base)
    return tuple(result)


def cyclic_counts(period, base, length, stride=1, offset=0):
    return Counter(pack((period[(i + j) % len(period)] for j in range(length)), base)
                   for i in range(offset, len(period), stride))


def rational_counts(value, base, length):
    """Count a complete rational orbit cycle, after discarding the transient."""
    numerator, denominator = value.numerator % value.denominator, value.denominator
    seen, bins = {}, []
    while numerator not in seen:
        seen[numerator] = len(bins)
        bins.append(numerator * base**length // denominator)
        numerator = base * numerator % denominator
    return Counter(bins[seen[numerator]:])


def floor(value):
    return value.numerator // value.denominator


def block(value, base, start, length):
    return floor(base**(start + length) * value) % base**length


def euler_labels(adjacency, start):
    stack, labels, reverse = [start], [], []
    while stack:
        edges = adjacency[stack[-1]]
        if edges:
            next_vertex, label = edges.pop()
            stack.append(next_vertex)
            labels.append(label)
        else:
            stack.pop()
            if labels:
                reverse.append(labels.pop())
    return tuple(reversed(reverse))


def de_bruijn(base, order):
    vertices = base ** (order - 1)
    adjacency = {v: [((v * base + c) % vertices, (v * base + c) // vertices)
                     for c in reversed(range(base))] for v in range(vertices)}
    return euler_labels(adjacency, vertices - 1)


def automatic_blocks(base, order):
    """Two distinct rotations of one cycle at the same nonzero vertex."""
    first = de_bruijn(base, order)
    vertex = (base - 1,) * (order - 1)
    repeated = first + first[:order - 1]
    index = next(i for i in range(1, len(first)) if repeated[i:i + order - 1] == vertex)
    return first, first[index:] + first[:index]


def aligned_sharp_period(base, width, order):
    """A reproducible periodic instance of the delayed-copy construction."""
    source = de_bruijn(base ** (width - 1), 2 * order)
    period = []
    for i, value in enumerate(source):
        period.append(source[i - order] % base)
        period.extend(digits(value, base, width - 1))
    return tuple(period)


def reverse_power_period(base, width, order):
    """Realize a biased aligned phase with uniform overlapping order."""
    vertices = base ** (order - 1)
    phase_sign = (1, -1) + (0,) * (width - 2)
    adjacency = defaultdict(list)
    for phase, word in product(range(width), range(vertices * base)):
        score = sum(phase_sign[(phase + j) % width] * ((d == 0) - (d == 1))
                    for j, d in enumerate(digits(word, base, order)))
        source = phase, word // base
        target = (phase + 1) % width, word % vertices
        adjacency[source].extend([(target, word // vertices)] * (order + 1 + score))
    return euler_labels(adjacency, (0, 0))


def theta_counts():
    """Reconstruct the GF-290 closed oriented table at the published witness."""
    denominator, order = 164365, 4620
    require(denominator == 5 * 71 * 463 and pow(2, order, denominator) == 1)
    require(all(pow(2, order // p, denominator) != 1 for p in (2, 3, 5, 7, 11)))
    weights, zeros = Counter(), Counter()
    head = denominator - 1
    inverse = pow(2, -1, denominator)
    for n in range(order // 2):
        orientation = 1 if n % 2 == 0 else -1
        head = (head + orientation * 2 * pow(inverse, n*n % order, denominator)) % denominator
        if head:
            weights[head] += 1
        else:
            zeros[0 if orientation > 0 else 7] += 1
    require(head == denominator - 1)
    bins = Counter({w: count * order for w, count in zeros.items()})
    visited = set()
    for first in weights:
        if first in visited:
            continue
        current, cycle, mass = first, Counter(), 0
        while current not in visited:
            visited.add(current)
            mass += weights[current]
            cycle[8 * current // denominator] += 1
            current = 2 * current % denominator
        length = sum(cycle.values())
        require(current == first and order % length == 0)
        for word, count in cycle.items():
            bins[word] += mass * count * (order // length)
    return bins


def require(condition):
    if not condition:
        raise ArithmeticError("order-extension certificate check failed")


def verify_matrices(base):
    matrix = tuple(tuple(Fraction((1 + a) * (2 + c*c), base**4) for c in range(base)) for a in range(base))
    residual = endpoint_projection(matrix)
    require(all(sum(row) == 0 for row in residual) and all(sum(col) == 0 for col in zip(*residual)))
    reference = tuple(tuple(Fraction(a == i) - Fraction(1, base) for a in range(base))
                      for i in range(base - 1))
    free = matrix_coordinates(matrix, reference)
    require(free == tuple(row[:-1] for row in residual[:-1]))
    vectors = helmert(base)
    norms = [j * (j + 1) for j in range(1, base)]
    for i, vector in enumerate(vectors):
        require(sum(vector) == 0)
        require(all(sum(a * b for a, b in zip(vector, other)) == (norms[i] if i == j else 0)
                    for j, other in enumerate(vectors)))
    coefficients = matrix_coordinates(matrix, vectors)
    for a, c in product(range(base), repeat=2):
        reconstructed = sum(coefficients[i][j] * Fraction(vectors[i][a] * vectors[j][c], norms[i] * norms[j])
                            for i, j in product(range(base - 1), repeat=2))
        require(reconstructed == residual[a][c])
    # The reference corner attains the maximum stability coefficient.
    problem = OrderExtension(base, 2)
    require(sum(problem.cell_coefficients(problem.size - 1).values()) == (base - 1)**2)


def verify_boundary(base, order):
    # A sample with its final starts allowed to read beyond the count interval.
    count = 23
    sample = tuple((i*i + i//2) % base for i in range(count + order - 1))
    full = [sample[i:i + order] for i in range(count)]
    prefix = Counter(w[:-1] for w in full)
    suffix = Counter(w[1:] for w in full)
    boundary = Counter({sample[count:count + order - 1]: 1})
    boundary[sample[:order - 1]] -= 1
    require(all(suffix[w] - prefix[w] == boundary[w] for w in prefix.keys() | suffix.keys() | boundary.keys()))
    observed = Counter(full)
    largest = Fraction(0)
    # Empty interior slices have zero contrast, so test only populated slices.
    for middle in {word[1:-1] for word in full}:
        matrix = [[Fraction(observed[(a, *middle, c)], count) for c in range(base)] for a in range(base)]
        largest = max(largest, *(abs(v) for row in endpoint_projection(matrix)[:-1] for v in row[:-1]))
    lower = Fraction(1, base**(order - 1))
    target = Fraction(1, base**order)
    error = max(lower, *(abs(Fraction(value, count) - lower) for value in prefix.values()))
    bound = Fraction(3 * base - 2, base**2) * error + Fraction(1, count * base) + (base - 1)**2 * largest
    require(max(target, *(abs(Fraction(value, count) - target) for value in observed.values())) <= bound)


def verify_parameter_grid():
    checks = 0
    for base in (2, 3, 4, 5, 6, 10):
        verify_matrices(base)
        for order in range(2, 6):
            verify_boundary(base, order)
            problem = OrderExtension(base, order)
            model = problem.solve()
            require(verify_result(problem, model) and model.status == "countermodel")
            require(len(model.remaining) == base**(order - 2) * (base - 1)**2)
            require(all(problem.cell_coefficients(problem.coordinate_word(i)) == {i: 1}
                        for i in model.remaining))
            law = problem.expand(model.point)
            prefix = tuple(sum(law[w:w + base]) for w in range(0, problem.size, base))
            suffix = tuple(sum(law[w::problem.lower_size]) for w in range(problem.lower_size))
            require(prefix == suffix == problem.lower and min(law) >= 0)

            blocks = automatic_blocks(base, order)
            require(blocks[0] != blocks[1])
            for first, second in product(blocks, repeat=2):
                require(first[:order - 1] == second[:order - 1])
                joined = first + second
                table = Counter(pack(joined[i:i + order], base) for i in range(len(first)))
                require(len(table) == base**order and set(table.values()) == {1})
                require(all(joined[i:i + order + 1] != (0,) * (order + 1) for i in range(len(first))))
            uniform_layer = [(Fraction(1, problem.size),) * base] * base
            require(not any(value for row in endpoint_projection(uniform_layer) for value in row))

            if base == 2:
                moments = walsh(law)
                anchored = moments[problem.lower_size + 1::2]
                require(len(anchored) == 2**(order - 2) and any(anchored))
                require(binary_reconstruction(prefix, suffix, anchored) == law)
                arbitrary = tuple(Fraction(w + 1, problem.size * (problem.size + 1) // 2)
                                  for w in range(problem.size))
                prefix = tuple(sum(arbitrary[w:w + 2]) for w in range(0, problem.size, 2))
                suffix = tuple(sum(arbitrary[w::problem.lower_size]) for w in range(problem.lower_size))
                require(binary_reconstruction(prefix, suffix, walsh(arbitrary)[problem.lower_size + 1::2])
                        == arbitrary)
            checks += 1
        print(f"Base {base}: orders 2-5, rational bases, stationary countermodels, automatic witnesses")
    return checks


def verify_certificates():
    problem = OrderExtension(2, 3)
    a, b = (problem.coordinate_word(i) for i in range(2))
    u = Fraction(1, 8)
    lower_a, lower_b = Row({a: -1}, -u), Row({b: -1}, -u)
    strict_forcing = (lower_a, lower_b, Row({a: 1, b: 1}, 2 * u))
    forced = problem.solve(inequalities=strict_forcing)
    require(forced.status == "uniform-forced" and verify_result(problem, forced, inequalities=strict_forcing))
    stopped = problem.solve(inequalities=strict_forcing, max_pivots=1)
    require(stopped == ExtensionResult("incomplete", forced.rows, None, {}, {}, ()))
    require(not verify_result(problem, stopped, inequalities=strict_forcing))
    require(problem.solve(inequalities=strict_forcing, max_pivots=100) == forced)
    require(problem.solve(max_pivots=0) == problem.solve())
    require(all(problem.implied_word_value(forced, w) == u for w in range(problem.size)))
    bad = dict(forced.tight[0])
    del bad[len(forced.rows)]
    require(not verify_dual(forced.rows, bad, extra=equality_query(forced.rows[0])))

    symmetry = (Row({a: 1, b: -1}, 0),)
    partial = problem.solve(equalities=symmetry)
    require(verify_result(problem, partial, equalities=symmetry) and partial.status == "countermodel")
    require(len(partial.remaining) == 1 and problem.implied_word_value(partial, a) is None)
    fixed = problem.solve(equalities=(Row({a: 1}, u),))
    require(problem.implied_word_value(fixed, a) == u and problem.implied_word_value(fixed, b) is None)
    require(verify_result(problem, fixed, equalities=(Row({a: 1}, u),)))

    exclude = (Row({a: 1}, u / 2),)
    excluded = problem.solve(inequalities=exclude)
    require(verify_result(problem, excluded, inequalities=exclude) and excluded.status == "uniform-excluded")
    contradiction = (*exclude, lower_a)
    impossible = problem.solve(inequalities=contradiction)
    require(verify_result(problem, impossible, inequalities=contradiction) and impossible.status == "infeasible")
    require(problem.solve(inequalities=contradiction, max_pivots=0).status == "incomplete")
    custom = OrderExtension(2, 2, lower=(1, 0))
    custom_result = custom.solve()
    require(custom_result.status == "uniform-excluded-by-lower" and verify_result(custom, custom_result))
    require(custom.expand(custom_result.point) == (1, 0, 0, 0))


def verify_transfers():
    for base, width, order in ((2, 2, 2), (2, 3, 3), (3, 2, 3)):
        period = aligned_sharp_period(base, width, order)
        count = cyclic_counts(period, base, width * order, stride=width)
        require(len(count) == base**(width * order) and len(set(count.values())) == 1)
        first_guaranteed = width * (order - 1) + 1
        count = cyclic_counts(period, base, first_guaranteed)
        require(len(count) == base**first_guaranteed and len(set(count.values())) == 1)
        matches = sum(period[i] == period[(i + first_guaranteed) % len(period)] for i in range(len(period)))
        require(Fraction(matches, len(period)) == Fraction(width + base - 1, width * base))
        reverse = reverse_power_period(base, width, order)
        count = cyclic_counts(reverse, base, order)
        require(len(count) == base**order and len(set(count.values())) == 1)
        require(sum(reverse[i] == 0 for i in range(0, len(reverse), width)) * base > len(reverse) // width)

    x = Fraction(1, 65)
    x_pairs = rational_counts(x, 2, 2)
    require(tuple(x_pairs[i] for i in range(4)) == (5, 1, 1, 5))
    require(rational_counts(13 * x, 2, 2) == dict.fromkeys(range(4), 1))
    require(rational_counts(13 * x, 2, 3)[7] == 0)
    require(rational_counts(3 * Fraction(1, 3), 2, 1) == {0: 1})
    require(rational_counts(6 * x + 2, 2, 2) == rational_counts(3 * x, 2, 2))
    require(rational_counts(1 - x, 2, 3) == {7 - i: c for i, c in rational_counts(x, 2, 3).items()})
    composite = Fraction(pack((0, 1, 3, 2), 4), 4**4 - 1)
    require(rational_counts(composite, 4, 1) == dict.fromkeys(range(4), 1))
    require(rational_counts(2 * composite, 4, 1)[0] == 2)

    lifts = tuple(Fraction(j + r, 3) for j, r in product(range(3), (Fraction(1, 3), Fraction(2, 3))))
    for k in range(1, 6):
        tiled = Counter(floor(2**k * u) for u in lifts)
        require(tiled == rational_counts(Fraction(1, 9), 2, k))
        for j in range(2**k + 1):
            cut = Fraction(j, 2**k)
            source_cut = 3 * cut % 1
            before = Fraction(sum(r < source_cut for r in (Fraction(1, 3), Fraction(2, 3))), 2)
            after = Fraction(sum(u < cut for u in lifts), 6)
            require(after - cut == (before - source_cut) / 3)


def verify_carries():
    x, z = Fraction(7, 13), Fraction(17, 19)
    p, q, r = -3, 7, 2
    y, affine = 3 * x - 2 * z, (p * x + r) / q
    for base, k, n in product((2, 3, 4, 5, 6, 10), range(2, 6), range(8)):
        def carry(site):
            return floor(y * base**site) - 3 * floor(x * base**site) + 2 * floor(z * base**site)

        b = base**k
        joined = 3 * block(x, base, n, k) - 2 * block(z, base, n, k) + carry(n + k) - b * carry(n)
        require(joined == block(y, base, n, k))
        state = (p * floor(base**n * x) + r * base**n) % q
        nxt = (b * state + p * block(x, base, n, k)) % q
        require(nxt == (p * floor(base**(n + k) * x) + r * base**(n + k)) % q)
        first_tail = floor((state + p * (base**n * x % 1)) / q)
        last_tail = floor((nxt + p * (base**(n + k) * x % 1)) / q)
        value = (b * state + p * block(x, base, n, k)) // q + last_tail - b * first_tail
        require(value == block(affine, base, n, k))

    low = tuple(digits(w, 2, 12) for w in (63, 126))
    high = tuple(digits(w, 2, 12) for w in (819, 1638))
    require(all(13 * pack(left, 2) == pack(right, 2) < 4096 for left, right in zip(low, high)))
    for first, second in product(range(2), repeat=2):
        for words, expected in ((low, (5, 1, 1, 5)), (high, (3, 3, 3, 3))):
            joined = words[first] + words[second]
            counts = [0] * 4
            for i in range(12):
                counts[pack(joined[i:i + 2], 2)] += 1
                if words == high:
                    require(joined[i:i + 3] != (1, 1, 1))
            require(tuple(counts) == expected and counts[0] + counts[1] == counts[2] + counts[3] == 6)
            require(walsh(counts)[3] == (0 if words == high else 8))

    table = theta_counts()
    total = 2310 * 4620
    require(sum(table.values()) == total and set(table.values()) == {1333665, 1334385})
    pairs = tuple(sum(table[2*i + j] for j in range(2)) for i in range(4))
    require(pairs == (total // 4,) * 4 and walsh(pairs)[3] == 0)
    moments = walsh([table[i] for i in range(8)])
    require((moments[5], moments[7]) == (2880, 0))


def main():
    checks = verify_parameter_grid()
    verify_certificates()
    verify_transfers()
    verify_carries()
    print(f"Verified {checks} base/order cases, Farkas receipts, transfer laws, and exact carry tables")
    print("Binary Thue-Morse block values: X exact order 1, 13X exact order 2")
    print("GF-290 theta table: order 2 passes, order 3 fails")


if __name__ == "__main__":
    main()
