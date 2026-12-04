#!/usr/bin/env python3
"""Replay Phase 45 D/E witnesses using integers and exact fractions."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt


def require(condition, message="certificate check failed"):
    if not condition:
        raise AssertionError(message)


def sign(parity):
    return 1 if parity % 2 == 0 else -1


def digits(value, base, width):
    return tuple(value // base**i % base for i in range(width - 1, -1, -1))


def cyclic_counts(word, width):
    return Counter(tuple(word[(j + i) % len(word)] for i in range(width))
                   for j in range(len(word)))


def walsh(word, mask):
    return sign(sum(bit for i, bit in enumerate(word) if (mask >> i) & 1))


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(F, row))
        for pivot, vector in basis.items():
            factor = row[pivot]
            row = [a - factor * b for a, b in zip(row, vector)]
        if any(row):
            pivot = next(i for i, x in enumerate(row) if x)
            basis[pivot] = [F(x, row[pivot]) for x in row]
    return len(basis)


def replay_contrasts():
    for b, k in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 1)):
        words = list(product(range(b), repeat=k + 1))
        pivots = list(product(range(b), repeat=k - 1))
        modes = list(product(pivots, range(b - 1), range(b - 1)))
        vectors = [[(int(w[0] == a) - int(w[0] == b - 1))
                    * (int(w[-1] == c) - int(w[-1] == b - 1))
                    * int(w[1:-1] == u) for w in words] for u, a, c in modes]
        for vector in vectors:
            for v in product(range(b), repeat=k):
                require(sum(x for w, x in zip(words, vector) if w[:-1] == v) == 0)
                require(sum(x for w, x in zip(words, vector) if w[1:] == v) == 0)
            require(all(F(1, b**(k + 1)) + F(x, 2 * b**(k + 1)) > 0 for x in vector))
        require(rank(vectors) == b**(k - 1) * (b - 1)**2)
        if b == 2:
            anchored = [mask for mask in range(1 << (k + 1)) if mask & 1 and mask >> k]
            require(len(anchored) == len(vectors))
            matrix = [[sum(x * walsh(w, mask) for x, w in zip(vector, words))
                       for vector in vectors] for mask in anchored]
            require(rank(matrix) == len(vectors))
            for vector in vectors:
                for w, x in zip(words, vector):
                    total = sum(walsh(w, mask) * sum(v * walsh(z, mask)
                                for v, z in zip(vector, words)) for mask in anchored)
                    require(total == (1 << (k + 1)) * x)


def check_order(word, b, order):
    counts = cyclic_counts(word, order)
    require(len(counts) == b**order and set(counts.values()) == {len(word) // b**order})
    next_counts = cyclic_counts(word, order + 1)
    require(sum((b**(order + 1) * next_counts[w] - len(word))**2
                for w in product(range(b), repeat=order + 1)) > 0)


def replay_transformations():
    # The templates at higher orders are de Bruijn cycles, padded by repetition.
    for b, k, source, target in ((2, 1, (0, 1), (0, 0, 1, 1)),
                                 (2, 2, (0, 0, 1, 1), (0, 0, 0, 1, 0, 1, 1, 1)),
                                 (3, 1, (0, 1, 2), (0, 0, 1, 0, 2, 1, 1, 2, 2))):
        check_order(source, b, k)
        check_order(target, b, k + 1)
        length = len(target)
        source *= length // len(source)
        x = sum(d * b**i for i, d in enumerate(reversed(source)))
        y = sum(d * b**i for i, d in enumerate(reversed(target)))
        B = b**length
        h = sum(F(1, B**(j * j)) for j in range(1, 13))
        for step_x, step_y in ((1, 1), (2, 1), (1, 2)):
            require(0 <= x + step_x < B and 0 <= y + step_y < B)
            m = F(step_y, step_x)
            offset = F(y - m * x, B - 1)
            require(m * (F(x, B - 1) + step_x * h) + offset == F(y, B - 1) + step_y * h)

    for length, x, y, m, k in ((12, 63, 819, 13, 1), (16, 1499, 7495, 5, 2)):
        B = 1 << length
        require(m * x == y)
        check_order(digits(x, 2, length), 2, k)
        check_order(digits(y, 2, length), 2, k + 1)
        if x == 1499:
            counts = cyclic_counts(digits(y, 2, length), 4)
            missing = {i for i in range(16) if not counts[digits(i, 2, 4)]}
            require(missing == {0b0000, 0b0010, 0b0110, 0b1001, 0b1011, 0b1111},
                    "7495 missing cyclic four-bit words")
        for displacement in (1, 2, 3):
            require(y + m * displacement < B)
        # Integer nonlinear family mX + (qX-a)^d, with r=a/q.
        r = F(x, B - 1)
        h = {2**j: 1 for j in range(1, 7)}
        value = sum(F(c, 2**i) for i, c in h.items())
        X = r + value
        coefficients = {0: 1}
        for degree in range(1, 5):
            polynomial = Counter()
            for i, a in coefficients.items():
                for j, b in h.items():
                    polynomial[i + j] += a * b
            coefficients = polynomial
            if degree >= 2:
                expanded = sum(F(c, 2**i) for i, c in coefficients.items())
                require(m * X + (r.denominator * X - r.numerator)**degree == (
                     m * r + m * value + r.denominator**degree * expanded))

    # Original GF-316 seams, also valid after repeating each block any fixed number of times.
    for repeat in (1, 2, 4):
        for left, right in product((63, 126), repeat=2):
            a = digits(left, 2, 12) * repeat
            b = digits(right, 2, 12) * repeat
            c = digits(13 * left, 2, 12) * repeat
            d = digits(13 * right, 2, 12) * repeat
            require(a[0] == b[0] and c[0] == d[0])
            doubled = c + d[:2]
            require(all(doubled[j:j + 3] != (1, 1, 1) for j in range(len(c))))
            check_order(a, 2, 1)
            check_order(c, 2, 2)


def distance(x):
    value = x % 1
    return min(value, 1 - value)


def replay_arithmetic_walsh():
    head = F(0)
    for j in range(1, 7):
        q = 3**j
        head += F(1, q * (1 << q))
        r = ((1 << q) * head * q).numerator % q
        require(((1 << q) * head * q).denominator == 1 and gcd(r, q) == 1)
        length = 2 * q // 3
        orbit = [(r * pow(2, i, q)) % q for i in range(length)]
        require(len(set(orbit)) == length and pow(2, length // 2, q) == q - 1)
        require(all(orbit[i] + orbit[i + length // 2] == q for i in range(length // 2)))
        for width in range(1, 5):
            counts = Counter(x * (1 << width) // q for x in orbit)
            words = [digits(i, 2, width) for i in range(1 << width)]
            require(all(abs(counts[i] - F(length, 1 << width)) < 2 for i in range(1 << width)))
            for mask in range(1, 1 << width):
                total = sum(counts[i] * walsh(w, mask) for i, w in enumerate(words))
                require(abs(total) < (2 << width))
                if mask.bit_count() % 2:
                    require(total == 0)
                if width == 2 and mask == 3:
                    require(total == 2 * sign(j))
        tail_bound = F(2, 3 * q * (1 << (3 * q)))
        for start in range(q, 3 * q - 4):
            require(word_in_box((head, head + tail_bound), start, 4) == word_in_box((head, head), start, 4))
        if j >= 4:
            c = (j + 1) // 2
            stride = 2 * 3**(c - 1)
            H, K = 3**(j // 4), 3**(j // 16)
            modulus = 3**(j - c)
            step = pow(2, stride, q) - 1
            require(step % 3**c == 0 and step // 3**c % 3 != 0)
            require(K * (H - 1) < modulus // 3)
            require(all(pow(2, v * stride, q) == (1 + v * step) % q for v in range(H)))
            for h, v in product(range(1, K + 1), range(1, H)):
                coefficient = h * v * (step // 3**c)
                counts = Counter(coefficient * a % modulus for a in orbit)
                reduced = modulus // gcd(coefficient, modulus)
                third = modulus // 3
                require(reduced >= 9)
                require(all(counts[a] == counts[a + third] == counts[a + 2 * third] for a in range(third)))
    for a in range(2, 13):
        word = (0,) * (a - 1) + (1,)
        for width in range(1, a + 1):
            counts = cyclic_counts(word, width)
            mask = (1 << width) - 1
            raw = sum(n * walsh(w, mask) for w, n in counts.items())
            require(raw == a - 2 * width)
            require(sum(n * walsh(tuple(1 - x for x in w), mask)
                        for w, n in counts.items()) == sign(width) * raw)

    # Infinite Lambert-chain bound starts with its first two actual cyclic counts.
    W, L = 1, 2
    for level in range(1, 13):
        word = digits(W, 2, L)
        old = sum(n * walsh(w, 3) for w, n in cyclic_counts(word, 2).items())
        next_W = W * ((1 << L) + 1) + 1
        new = sum(n * walsh(w, 3) for w, n in cyclic_counts(digits(next_W, 2, 2 * L), 2).items())
        require(abs(new - 2 * old) <= 4)
        if level == 8:
            require(old == -28 and F(old - 4, L) == F(-1, 8) and F(old + 4, L) == F(-3, 32))
        W, L = next_W, 2 * L

    # Polynomial-phase complement and the surviving lag-two obstruction.
    for coefficients in ((1, 1, 1, 1), (0, 0, 1), (1, 0, 0, 1)):
        if sum(coefficients[1:]) % 2 == 0:
            continue
        clock = [sum(c * n**i for i, c in enumerate(coefficients)) % 2 for n in range(30)]
        require(all(clock[i] + clock[i + 1] == 1 for i in range(29)))
        block = tuple(x for bit in clock[:2] for x in (bit, 1 - bit))
        check_order(block, 2, 2)
        require(sum(walsh(w, 5) * n for w, n in cyclic_counts(block, 3).items()) == -4)
        require(sum(walsh(w, 7) * n for w, n in cyclic_counts(block, 3).items()) == 0)


def add_boxes(*boxes):
    return sum((box[0] for box in boxes), F(0)), sum((box[1] for box in boxes), F(0))


def scale_box(box, m):
    return tuple(sorted(m * endpoint for endpoint in box))


def intersect(*boxes):
    lo, hi = max(box[0] for box in boxes), min(box[1] for box in boxes)
    require(lo <= hi)
    return lo, hi


def kernel_box(c, m, terms):
    """Box for m times the integral of 1/(c-t*t) from zero to one."""
    prefix = sum((F(m, c**(i + 1) * (2 * i + 1)) for i in range(terms)), F(0))
    omitted = F(m, c**(terms + 1) * (2 * terms + 1))
    if c < 0:
        return tuple(sorted((prefix, prefix + omitted)))
    return tuple(sorted((prefix, prefix + F(omitted, 1 - F(1, c)))))


def log_box(u, w, terms):
    t = F(w - u, w + u)
    return kernel_box(F(1, t * t), F(2, t), terms)


def atan_box(q, terms):
    return kernel_box(-q * q, -q, terms)


def machin_box(terms):
    return add_boxes(scale_box(atan_box(5, terms), 16), scale_box(atan_box(239, terms), -4))


def bbp_term(i):
    return F(F(4, 8 * i + 1) - F(2, 8 * i + 4) - F(1, 8 * i + 5) - F(1, 8 * i + 6),
             16**i)


def bbp_box(terms):
    prefix = sum((bbp_term(i) for i in range(terms)), F(0))
    return prefix + bbp_term(terms), prefix + F(64, 15 * (8 * terms + 1) * 16**terms)


def floor(x):
    return x.numerator // x.denominator


def word_in_box(box, j, width, base=2):
    lo, hi = (floor(x * base**(j + width)) for x in box)
    return lo % base**width if lo == hi else None


def precision(error, base=2):
    shift = 0
    require(0 < error < 1)
    while error * base <= 1:
        error *= base
        shift += 1
    return shift


def split_denominator(q, base):
    steps = 0
    while gcd(base, q) > 1:
        q //= gcd(base, q)
        steps += 1
    return steps, q


def replay_window(center, box, base=2):
    error = max(abs(x - center) for x in box)
    a, q = split_denominator(center.denominator, base)
    P = precision(error, base)
    require(P > a + 5)
    width = min(8, P - a - 4)
    accepted = sum(word_in_box(box, j, width, base) is not None for j in range(a, P - width))
    require(accepted > 0)
    if q > 1:
        height = 0
        while base**height < 2 * q:
            height += 1
        prefix = P - height
        if prefix >= a:
            expected = floor(base**prefix * center) % base**prefix
            require(word_in_box(box, 0, prefix, base) == expected)
        lag = 0
        while base**(lag + 1) + 1 < q:
            lag += 1
        end = min(P - height - 2, a + lag)
        for i in range(a, end + 1):
            scale = base**i
            phase = (scale * center) % 1
            require(distance(phase) >= F(1, q))
            require(min(distance(scale * x) for x in box) >= F(1, 2 * q))
            for j in range(a, i):
                old = (base**j * center) % 1
                require(min(distance(phase - old), distance(phase + old)) >= F(1, q))
    return P, a, accepted


def shifted_legendre(n):
    return [sign(n - i) * comb(n, i) * comb(n + i, i) for i in range(n + 1)]


def linear_legendre(u, w, n):
    d = w - u
    pol = [x * d**n for x in shifted_legendre(n)]
    integral = F(0)
    for i in range(n, 0, -1):
        integral += F(pol[i], i)
        pol[i - 1] -= F(u * pol[i], d)
    value = F(-integral, pol[0])
    require(abs(pol[0]) == sum(comb(n, i)**2 * u**i * w**(n - i) for i in range(n + 1)))
    return value, pol[0]


def bc24_legendre(n):
    pol = shifted_legendre(2 * n)
    integral = F(0)
    for i in range(2 * n, 1, -1):
        integral += F(pol[i], i - 1)
        pol[i - 1] += pol[i]
        pol[i - 2] -= pol[i]
    require(pol[1] == 0 and pol[0] % 2)
    return F(-integral, 2 * pol[0])


def even_legendre(c, m, n):
    pol = [sign(n - i) * comb(2 * n, n - i) * comb(2 * n + 2 * i, 2 * n)
           for i in range(n + 1)]
    integral = F(0)
    for i in range(n, 0, -1):
        integral += F(pol[i], 2 * i - 1)
        pol[i - 1] += c * pol[i]
    return F(m * integral, pol[0])


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def replay_legendres():
    for p in (7, 23, 31, 47, 71):
        for u, w in ((1, 2), (1, 3), (2, 3), (4, 5)):
            approx, _ = linear_legendre(u, w, p)
            require(residue(p * approx, p) == residue(F(2 * (w - u), w + u), p))
        for c, m in ((2, 1), (3, 2), (-4, -2), (-9, -3)):
            approx = even_legendre(c, m, (p + 1) // 2)
            require(residue(p * approx, p) == m * pow(c, -(p + 1) // 2, p) % p)
        bc24 = bc24_legendre((p + 1) // 2)
        require(residue(p * bc24, p) == residue(F(-2, -3 if p % 6 == 1 else 3), p))

    for u, w in ((1, 2), (1, 3), (2, 3), (4, 5)):
        d = w - u
        previous = None
        for n in range(1, 18):
            S, raw = linear_legendre(u, w, n)
            A = sign(n) * raw
            current = A, A * S
            if n == 1:
                older = (1, 0)
            else:
                require(all(n * x == (2 * n - 1) * (u + w) * y - (n - 1) * d * d * z
                            for x, y, z in zip(current, previous, older)))
                require(current[1] * previous[0] - previous[1] * current[0] == F(2 * d**(2 * n - 1), n))
                older = previous
            previous = current

    for n in (2, 4, 8, 16, 32):
        center, a = linear_legendre(1, 3, n)
        require(a % 4 == 2 and split_denominator(center.denominator, 2)[0] <= n.bit_length())

    n = 32
    log2, _ = linear_legendre(1, 2, n)
    log15, _ = linear_legendre(2, 3, 24)
    log125, _ = linear_legendre(4, 5, 20)
    even_pi = 4 * (even_legendre(-4, -2, 24) + even_legendre(-9, -3, 24))
    pairs = {
        "ln 2": (log2, log_box(1, 2, 192)),
        "ln 3": (log2 + log15, log_box(1, 3, 192)),
        "ln 10": (3 * log2 + log125, add_boxes(scale_box(log_box(1, 2, 192), 3), log_box(4, 5, 192))),
        "pi": (even_pi, intersect(machin_box(100), bbp_box(120))),
        "arctan(1/2)": (even_legendre(-4, -2, 24), atan_box(2, 192)),
        "BC-24": (bc24_legendre(24), kernel_box(-3, -2, 192)),
        "BC-25": (even_legendre(2, 1, 24), kernel_box(2, 1, 512)),
        "BC-26": (even_legendre(3, 2, 27), kernel_box(3, 2, 384)),
    }
    for name, (center, box) in pairs.items():
        print(name, replay_window(center, box))
    replay_window(*pairs["BC-26"], base=3)
    return pairs


def exp_polynomial(n, t):
    return sum(F(factorial(2 * n - k), factorial(n - k) * factorial(k)) * (-t)**k
               for k in range(n + 1))


def convergents(partials):
    p0, p1, q0, q1 = 0, 1, 1, 0
    for a in partials:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        yield F(p1, q1)


def exp_box(terms):
    prefix = sum((F(1, factorial(k)) for k in range(terms + 1)), F(0))
    return prefix + F(1, factorial(terms + 1)), prefix + F(2, factorial(terms + 1))


def reciprocal_box(box):
    require(0 < box[0] <= box[1])
    return F(1, box[1]), F(1, box[0])


def replay_exponentials():
    box = exp_box(160)
    reciprocal = reciprocal_box(box)
    partials = [2] + [a for n in range(1, 34) for a in (1, 2 * n, 1)]
    cf = list(convergents(partials))
    inv_cf = list(convergents([0] + partials))
    for n in range(1, 34):
        D, E = exp_polynomial(n, 1), exp_polynomial(n, -1)
        D0, E0 = exp_polynomial(n - 1, 1), exp_polynomial(n - 1, -1)
        require(E * D0 - D * E0 == 2 * sign(n - 1))
        require(D % 2 == E % 2 == 1 and gcd(D.numerator, E.numerator) == 1)
        require(F(E, D) == cf[3 * n - 2] and F(D, E) == inv_cf[3 * n - 1])
        for t in (-1, 1):
            if n >= 2:
                require(exp_polynomial(n, t) == ((4 * n - 2) * exp_polynomial(n - 1, t)
                                                  + t * t * exp_polynomial(n - 2, t)))
            for degree in range(n + 1, 2 * n + 1):
                require(sum(F(factorial(2 * n - k) * sign(k),
                              factorial(n - k) * factorial(k) * factorial(degree - k))
                            for k in range(n + 1)) == 0)
        lower_error = F(factorial(n), factorial(2 * n + 1))
        require(all(lower_error <= sign(n) * (D * x - E) <= 3 * lower_error for x in box))
    print("e", replay_window(cf[3 * 20 - 2], box))
    print("1/e", replay_window(inv_cf[3 * 20 - 1], reciprocal))


def zeta3_box(terms):
    def term(k):
        return F(5 * sign(k - 1), 2 * k**3 * comb(2 * k, k))

    prefix = sum((term(k) for k in range(1, terms + 1)), F(0))
    return tuple(sorted((prefix, prefix + term(terms + 1))))


def apery(r, count):
    sign_recurrence = sign(r + 1)
    c = 5 if r == 2 else 6
    A, B = [1, 3 if r == 2 else 5], [F(0), F(c)]
    for n in range(1, count):
        C = 11 * n * n + 11 * n + 3 if r == 2 else 34 * n**3 + 51 * n**2 + 27 * n + 5
        next_A = F(C * A[-1] - sign_recurrence * n**r * A[-2], (n + 1)**r)
        require(next_A.denominator == 1)
        A.append(next_A.numerator)
        B.append(F(C * B[-1] - sign_recurrence * n**r * B[-2], (n + 1)**r))
        require(B[-1] * A[-2] - B[-2] * A[-1] == F(c * sign_recurrence**n, (n + 1)**r))
    return A, B


def replay_apery():
    lo, hi = machin_box(120)
    for r, box, name in ((2, (lo * lo, hi * hi), "pi^2"), (3, zeta3_box(250), "zeta(3)")):
        scale = 6 if r == 2 else 1
        A, B = apery(r, 50)
        for p in (7, 23, 31, 47):
            require(residue(p**r * B[p], p) * residue(F(A[p - 1]), p) % p == (
                 (5 if r == 2 else 6) % p))
        centers = [F(scale * B[n], A[n]) for n in range(len(A))]
        if r == 2:
            require(intersect(box, tuple(sorted(centers[-2:]))))
        else:
            delta = centers[-1] - centers[-2]
            require(delta > 0 and intersect(box, (centers[-1], centers[-1] + delta)))
        print(name, replay_window(centers[24], box))


def fib_sequence(count):
    fib = [0, 1]
    for _ in range(count - 1):
        fib.append(fib[-1] + fib[-2])
    return fib


def replay_other_classicals():
    d, partials, factors = 1, [F(1)], []
    for n in range(1, 11):
        factors.append(d + 1)
        d *= d + 1
        partials.append(partials[-1] + F(sign(n), d))
        expected = 1
        for k in range(n - 1, -1, -2):
            expected *= factors[k]
        require(expected == partials[-1].denominator)
    print("Cahen", replay_window(partials[7], tuple(sorted(partials[-2:]))))

    scale = 1 << 512
    for D, t in ((2, 1), (5, 2)):
        lo = isqrt(D * scale * scale)
        box = F(lo, scale), F(lo + 1, scale)
        a, q = 1, 0
        fib = fib_sequence(50)
        for n in range(1, 34):
            a, q = t * a + D * q, a + t * q
            require(a * a - D * q * q == sign(n) and gcd(a, q) == 1)
            if n >= 3 and n % 2 and D == 2:
                require(q % 2)
                replay_window(F(a, q), box, base=2)
            if D == 5 and n >= 6 and n % 3:
                require(fib[n] % 2)
                replay_window(F(fib[n + 1], fib[n]), (F(1 + box[0], 2), F(1 + box[1], 2)))

    fib = fib_sequence(400)
    raw = sum((F(1, x) for x in fib[1:-1]), F(0))
    fib_box = raw, raw + F(4, fib[-1])
    accelerated, lucas_product = F(0), 1
    for n in range(14):
        lucas_product *= 2 * fib[2 * n] + fib[2 * n + 1]
        value = F(sign(n * (n - 1) // 2) * (fib[4 * n + 3] + sign(n) * fib[2 * n + 2]),
                  fib[2 * n + 1] * fib[2 * n + 2] * lucas_product)
        accelerated += value
    print("reciprocal Fibonacci", replay_window(accelerated, fib_box))

    log2_box = log_box(1, 2, 96)
    harmonic = F(0)
    gamma_boxes = []
    for n in range(1, 4097):
        harmonic += F(1, n)
        if n in (512, 1024, 2048, 4096):
            k = n.bit_length() - 1
            gamma_boxes.append((harmonic - k * log2_box[1] - F(1, n), harmonic - k * log2_box[0]))
    box = intersect(*gamma_boxes)
    require(word_in_box(box, 0, 8) is not None)
    print("gamma certified eight-bit prefix:", digits(word_in_box(box, 0, 8), 2, 8))


def change_in_box(box, j):
    lo, hi = ((1 << j) * x for x in box)
    z = floor(lo - F(1, 4))
    return z + F(1, 4) <= lo and hi < z + F(3, 4)


def replay_machin_bbp():
    gains = []
    last = 64
    for m in range(1, last + 1):
        machin = machin_box(m)
        bbp = bbp_box(m)
        contained = bbp[0] <= machin[0] <= machin[1] <= bbp[1]
        expected = m >= 17 or (9 <= m <= 15 and m % 2 == 1)
        require(contained == expected, f"equal-count Machin containment at m={m}")

        for n in range(m, m + 5):
            bbp = bbp_box(n)
            joint = intersect(machin, bbp)
            for width in range(1, precision(joint[1] - joint[0]) + 1):
                if word_in_box(joint, 0, width) is None:
                    break
                if word_in_box(machin, 0, width) is None and word_in_box(bbp, 0, width) is None:
                    gains.append((m, n, width))

    # Beyond the endpoint checks, compare the width and slack bounds from §4.2.
    m = last
    width_bound = F(4, 25**m * (2 * m + 1))
    slack_bound = F(15, (8 * m + 9) * (8 * m + 14) * 16**(m + 1))
    require(width_bound < slack_bound, "initial Machin width is below the BBP slack bound")
    # The width bound decays faster than 1/25, while the slack ratio increases with m.
    require(F((8 * m + 9) * (8 * m + 14), 16 * (8 * m + 17) * (8 * m + 22)) > F(1, 25),
            "BBP slack bound decays more slowly than the Machin width bound")

    require((4, 4, 23) in gains and (4, 4, 24) not in gains, "joint four-term prefix length")
    for box, width in ((machin_box(4), 18), (bbp_box(4), 16)):
        require(word_in_box(box, 0, width) is not None and word_in_box(box, 0, width + 1) is None,
                "individual four-term prefix length")
    print("Machin/BBP: equal-count containment at odd m=9..15 and at every m>=17")
    print(f"Machin/BBP: {len(gains)} certified two-box gains through Machin m={last}, "
          "including 23 bits at (4, 4)")


def replay_coupling_and_heads():
    def tangent_sum(x, y):
        return F(x + y, 1 - x * y)

    double = tangent_sum(F(1, 5), F(1, 5))
    quadruple = tangent_sum(double, double)
    require(tangent_sum(quadruple, F(-1, 239)) == 1)
    require(tangent_sum(F(1, 2), F(1, 3)) == 1)
    replay_machin_bbp()

    # ln 3 has a single native recurrence and an exactly determined binary depth.
    internal = F(0)
    for m in range(1, 129):
        internal = 4 * internal + F(1, 2 * m - 1)
        partial = F(internal, 4**(m - 1))
        require(split_denominator(partial.denominator, 2)[0] == 2 * m - 2)
        bound = log_box(1, 3, m)
        first_omitted = F(1, (2 * m + 1) * 4**m)
        require(bound == (partial, partial + F(4, 3) * first_omitted))
        sharp = partial + first_omitted, bound[1]
        require(intersect(sharp, log_box(1, 3, m + 5)))

    # Choose a prefix box, then count certified transitions and compare to an independent enclosure.
    for name, build, reference in (
        ("ln 2", lambda m: log_box(1, 2, m), log_box(1, 2, 320)),
        ("ln 3", lambda m: log_box(1, 3, m), add_boxes(log_box(1, 2, 320), log_box(2, 3, 320))),
        ("ln 10", lambda m: add_boxes(scale_box(log_box(1, 2, m), 3), log_box(4, 5, m)),
         add_boxes(log_box(1, 2, 320), log_box(1, 5, 640))),
    ):
        for N in (64, 128, 256):
            g = N.bit_length() - 1
            m = 1
            while True:
                lo, hi = build(m)
                if (hi - lo) * (1 << (N + g)) < 1:
                    break
                m += 1
            box = lo, hi
            intersect(box, reference)
            certified = set(j for j in range(N) if change_in_box(box, j))
            full = set(j for j in range(N) if change_in_box(reference, j))
            require(certified <= full and certified)
            missed = sorted(full - certified)
            require(len(missed) <= 1)
            center = F(lo + hi, 2)
            p, q = center.as_integer_ratio()
            state = p % q
            total = 0
            for _ in range(N):
                total += min(state, q - state)
                state = 2 * state % q
            require(F(total, q) == sum(distance((1 << j) * center) for j in range(N)))
            other = sum(distance((1 << j) * reference[0]) for j in range(N))
            radius = max(abs(x - center) for x in reference)
            require(abs(F(total, q) - other) <= ((1 << N) - 1) * radius)
            print(f"{name} N={N} terms={m} transitions={len(certified)}/{len(full)}")

    for N in (8, 16, 32):
        e = F(1, 1 << (N + 4))
        for j in range(N):
            boundary = F(1, 1 << (j + 2))
            box = boundary - e, boundary + e
            x = boundary + e
            exact = {i for i in range(N) if change_in_box((x, x), i)}
            guarded = {i for i in range(N) if change_in_box(box, i)}
            require(exact - guarded == {j})


def main():
    replay_contrasts()
    replay_transformations()
    replay_arithmetic_walsh()
    replay_legendres()
    replay_exponentials()
    replay_apery()
    replay_other_classicals()
    replay_coupling_and_heads()
    print("Phase 45 D/E exact-arithmetic certificates passed.")


if __name__ == "__main__":
    main()
