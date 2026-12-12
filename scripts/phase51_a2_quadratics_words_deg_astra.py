"""Exact finite checks for Phase 51, quadratic words and higher-degree digits."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, factorial, gcd

DEPTH = 192


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def homogeneous(coefficients, h, q):
    degree = len(coefficients) - 1
    return sum(a * h**j * q**(degree-j) for j, a in enumerate(coefficients))


def digits(coefficients, base, length):
    # Each fixture has a unique root in (0,1), crossed from negative to positive.
    h, q = 0, 1
    result = []
    for _ in range(length):
        h *= base
        q *= base
        digit = sum(homogeneous(coefficients, h+j, q) < 0 for j in range(1, base))
        h += digit
        require(homogeneous(coefficients, h, q) < 0 < homogeneous(coefficients, h+1, q),
                ("root bracket", base, q))
        result.append(digit)
    return result


def shift(coefficients, p, q, orientation=1):
    # Coefficients of q^D P(p/q + orientation*X).
    d = len(coefficients)-1
    return [sum(coefficients[h]*comb(h, j)*p**(h-j)*q**(d-h+j)
                for h in range(j, d+1))*orientation**j for j in range(d+1)]


def columns(coefficients, stream, depth):
    # Independent coefficient extraction by Horner multiplication of formal series.
    result = [0]*(depth+1)
    for a in reversed(coefficients):
        product = [0]*(depth+1)
        for j, v in enumerate(stream[:depth], 1):
            if v:
                for k in range(depth-j+1):
                    product[k+j] += v*result[k]
        product[0] = a
        result = product
    return result


def orbit_cost(base, modulus, divisor=1):
    # Zero residue is represented by the modulus for positive tails.
    costs = []
    seen = set()
    for start in range(modulus):
        if gcd(start, divisor) != 1:
            continue
        path = {}
        k = start
        while k not in path and k not in seen:
            path[k] = len(path)
            k = base*k % modulus
        if k in path:
            cycle = list(path)[path[k]:]
            if divisor == 1:
                weights = [r or modulus for r in cycle]
            else:
                weights = [min(r, modulus-r) for r in cycle]
            costs.append(Fraction(sum(weights), len(weights)))
        seen.update(path)
    return min(costs)


def certificate(base, stream, polynomial, divisor=1):
    n = DEPTH
    d = len(polynomial)-1
    modulus = abs(polynomial[-1])*factorial(d)
    col = columns(polynomial, stream, n)
    ordinary = [True]*(n+1)
    top = [0]*(n+1)
    indexed = [(i, v) for i, v in enumerate(stream[:n], 1) if v]

    # Enumerate unordered tuples recursively, pruning by index sum. Expand their
    # distinct permutations exactly, separately from formal Horner multiplication.
    def visit(indices, first, total, weight):
        h = len(indices)
        if h:
            if h < d or len(set(indices)) < h:
                ordinary[total] = False
            ways = factorial(h)
            for count in Counter(indices).values():
                ways //= factorial(count)
            top[total] += polynomial[h]*ways*weight
        if h < d:
            for pos in range(first, len(indexed)):
                i, v = indexed[pos]
                if total+i > n:
                    break
                visit(indices+(i,), pos, total+i, weight*v)

    visit((), 0, 0, 1)
    require(col[1:] == top[1:], "ordered coefficients")

    tail = -col[0]
    tails = [tail]
    for k in range(1, n+1):
        previous = tail
        tail = base*tail-col[k]
        tails.append(tail)
        if ordinary[k]:
            require((tail-base*previous) % modulus == 0, "ordinary orbit")
        if divisor > 1:
            require(gcd(tail, divisor) == 1, "signed carry residue")

    # Independently evaluate the polynomial on the guarded finite digit prefix.
    # Its distance to the true root is <= max_abs_digit*b^-L/(b-1).
    length = len(stream)
    scale = base**length
    h = 0
    for v in stream:
        h = base*h+v
    bound = max(base-1, max(map(abs, stream)))
    deriv = sum(j*abs(a)*bound**(j-1) for j, a in enumerate(polynomial) if j)
    require(deriv*bound*base**n < (base-1)*scale, "guard precision")
    full = homogeneous(polynomial, h, scale)
    prefix = 0
    for k, coefficient in enumerate(col):
        prefix = base*prefix+coefficient
        # Finite polynomial value minus columns through k, scaled by b^k.
        numerator = base**k*full-prefix*scale**d
        require(abs(numerator-tails[k]*scale**d)*(base-1)
                <= deriv*bound*base**k*scale**(d-1), "tail isolation")
    return tails, ordinary


def words(bits):
    pairs = [0]*4
    for a, b in zip(bits, bits[1:]):
        pairs[2*a+b] += 1
    changes = pairs[1]+pairs[2]
    for e in (0, 1):
        require(2*bits.count(e) == 2*pairs[3*e]+changes
                +int(bits[0] == e)+int(bits[-1] == e), "run endpoints")
    require(pairs[1]-pairs[2] == bits[-1]-bits[0], "oriented changes")
    return pairs


def check_gap_witnesses(degree, base, support):
    # The positivity inequality before use of integrality works for arbitrary
    # finite nonnegative supports. Keep complete columns, including the tail.
    last = degree*max(support)
    stream = [int(i in support) for i in range(1, last+1)]
    lower = columns([0]+[3]*(degree-1), stream, last)
    combined = columns([0]+[-3]*(degree-1)+[1], stream, last)
    scaled = [0]*(last+1)
    for j in range(last, 0, -1):
        scaled[j-1] = scaled[j]+combined[j]*base**(last-j)
    points = [j for j in range(1, last+1) if lower[j]]
    checked = 0
    for a, right in zip(points, points[1:]):
        bound = sum(lower[j]*base**(last-j) for j in range(right, last+1))
        margin = 0
        while base**(last-right+margin) <= bound:
            margin += 1
        for h in range(1, degree):
            if not any(sum(t) == a for t in combinations_with_replacement(support, h)):
                continue
            pad = (degree-1-h)*min(support)
            for i in support:
                end = a+pad+i
                if end <= right-margin:
                    require(all(scaled[k] > 0 for k in range(a, end)), "gap positivity")
                    checked += 1
    return checked


def main():
    require(orbit_cost(2, 6) == 3 and orbit_cost(2, 24) == 12, "factorial cycles")
    require(orbit_cost(3, 8, 2) == 2, "ternary signed cycles")
    require(orbit_cost(4, 18, 3) == Fraction(14, 3), "quaternary signed cycles")
    require(orbit_cost(2, 10, 5) == 3, "nonmonic transitions")
    fixtures = {"sqrt2": [-1, 2, 1], "phi": [-1, 1, 1], "cuberoot2": [-1, 3, 3, 1]}
    for name, poly in fixtures.items():
        bits = digits(poly, 2, 2*(DEPTH+64))
        pairs = words(bits[:DEPTH])
        certificate(2, bits, poly)
        comp = shift(poly, 1, 1, -1)
        if comp[-1] < 0:
            comp = [-a for a in comp]
        certificate(2, [1-v for v in bits], comp)
        print(name, "bits", DEPTH, "ones", sum(bits[:DEPTH]), "pairs", *pairs)
        if name == "cuberoot2":
            continue
        edge = [b-a for a, b in zip(bits, bits[1:])]
        tails, ordinary = certificate(2, edge, shift(poly, bits[0], 1))
        witness = 17 if name == "sqrt2" else 5
        require(tails[witness] == 0 and ordinary[witness], "ordinary zero")
        print(name, "ordinary signed zero", witness)
        for base in (3, 4):
            blocks = digits(poly, base, DEPTH+64)
            if base == 4:
                require(blocks == [2*a+b for a, b in zip(bits[::2], bits[1::2])],
                        "aligned pairs")
            for digit in range(base):
                center = Fraction(digit, base-1)
                if digit == base-1:
                    shifted = shift(poly, 1, 1, -1)
                    stream = [digit-v for v in blocks]
                else:
                    shifted = shift(poly, center.numerator, center.denominator)
                    stream = [v-digit for v in blocks]
                certificate(base, stream, shifted, center.denominator)
            print(name, "base", base, "counts", *(blocks[:DEPTH].count(i) for i in range(base)))
    inv = [-1, 0, 5]
    bits = digits(inv, 2, DEPTH+65)
    certificate(2, [b-a for a, b in zip(bits, bits[1:])], shift(inv, bits[0], 1), 5)
    equal = [a+b-1 for a, b in zip(bits, bits[1:])]
    c = bits[0]+1
    certificate(2, equal, [5*c*c-9, 10*c, 5], 5)
    # Sparse fixtures exercise repeated-index exceptions and nonempty ordinary runs.
    witness_count = 0
    for d in (2, 3, 4):
        support = (2, 7, 23, 57)
        for base in (2, 3, 4):
            count = check_gap_witnesses(d, base, support)
            require(count > 0, "empty witness test")
            witness_count += count
        stream = [int(i in support) for i in range(1, DEPTH+1)]
        col = columns([0]*d+[1], stream, DEPTH)
        repeated = {sum(t) for t in combinations_with_replacement(support, d)
                    if len(set(t)) < d}
        require(all(v % factorial(d) == 0 for i, v in enumerate(col) if i not in repeated),
                "sparse divisibility")
    print("factorial cycles 3 12; signed cycles 2 14/3 3")
    print("positive gap witnesses", witness_count)


if __name__ == "__main__":
    main()
