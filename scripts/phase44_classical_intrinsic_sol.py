"""Exact finite replay for Phase 44 Track D. Run with python -B."""

import ast
from builtins import pow as builtin_power
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path


def audit(source, extra_imports):
    allowed = {
        "fractions": {"Fraction"},
        "math": {"comb", "factorial", "gcd", "isqrt", "lcm"},
        "pathlib": {"Path"},
        **extra_imports,
    }
    for node in ast.walk(ast.parse(source)):
        match node:
            case ast.Constant(value=value) if type(value).__name__ in {"float", "complex"}:
                raise ValueError("inexact literal")
            case ast.Div() | ast.Pow():
                raise ValueError("operator outside the integer/rational grammar")
            case ast.Name(id=name) if name in {"float", "complex", "eval", "exec", "__import__", "pow"}:
                raise ValueError("name outside the integer/rational grammar")
            case ast.Import(names=names) if any(alias.name != "ast" for alias in names):
                raise ValueError("unexpected module")
            case ast.ImportFrom(module=module, names=names, level=level):
                if level or any(alias.name not in allowed.get(module, ()) for alias in names):
                    raise ValueError("unexpected import")


def power(base, exponent, modulus=None):
    if modulus is None:
        assert type(base) in (int, F) and type(exponent) is int and exponent >= 0
        result = builtin_power(base, exponent)
        assert type(result) in (int, F)
    else:
        # Negative exponents here compute exact modular inverses.
        assert type(base) is int and type(exponent) is int and type(modulus) is int
        result = builtin_power(base, exponent, modulus)
        assert type(result) is int
    return result


def check_arithmetic_source(path, extra_imports):
    if not __debug__:
        raise RuntimeError("Run the exact replay with assertions enabled")
    audit(Path(path).read_text(encoding="utf-8"), extra_imports)
    for control in ("x = 1.0", "z = 1j", "x = 1 / 2", "x /= 2", "x = 2 ** -1",
                    "x = (-1) ** n", "pow(2, -1)", "import random", "from math import log", "float(1)"):
        try:
            audit(control, extra_imports)
        except ValueError:
            continue
        raise AssertionError(f"inexact source passed: {control}")
    try:
        power(-1, -1)
    except AssertionError:
        assert power(2, -1, 5) == 3
    else:
        raise AssertionError("negative ordinary exponent passed the runtime guard")


def floor(value):
    return value.numerator // value.denominator


def frac(value):
    return value - floor(value)


def distance(value):
    residue = frac(value)
    return min(residue, 1 - residue)


def valuation(value, prime):
    assert value
    depth = 0
    while value % prime == 0:
        depth += 1
        value //= prime
    return depth


def residue(value, prime):
    assert value.denominator % prime
    return value.numerator * power(value.denominator, -1, prime) % prime


def primes_through(end):
    return [n for n in range(2, end + 1) if all(n % d for d in range(2, isqrt(n) + 1))]


def odd_part(value):
    return value >> valuation(value, 2)


def taylor_prefixes(end):
    prefixes = [F(0)]
    for n in range(1, end + 1):
        prefixes.append(prefixes[-1] + F(1, n << n))
    return prefixes


def moments_through(end):
    stirling = [1]
    moments = [1]
    for n in range(1, end + 1):
        stirling = [0] + [i * stirling[i] + stirling[i - 1] for i in range(1, n)] + [1]
        moments.append(sum(coefficient * factorial(i) for i, coefficient in enumerate(stirling)))
    return moments


def taylor_tail_box(j, order, moments):
    k = j.bit_length() - 1
    m = j - k
    center = (1 << k) * sum((F((-1 if s % 2 else 1) * moments[s], power(m + 1, s + 1))
                             for s in range(order)), F(0))
    width = F((1 << k) * moments[order], power(m + 1, order + 1))
    other = center + (-width if order % 2 else width)
    return min(center, other), max(center, other)


def in_transition_box(low, high):
    integer = floor(low)
    return low >= integer + F(1, 4) and high < integer + F(3, 4)


def replay_taylor():
    end = 2048
    reference_end = end + 72
    prefixes = taylor_prefixes(reference_end)
    true_low = prefixes[-1]
    true_high = true_low + F(1, (reference_end + 1) << reference_end)
    moments = moments_through(5)
    assert moments == [1, 1, 3, 13, 75, 541]
    states = {}
    witnesses = set()
    transitions = set()
    for j in range(2, end + 2):
        k = j.bit_length() - 1
        m = j - k
        if j == 2:
            c, odd_lcm, previous = 0, 1, 1
        elif m == previous:
            c = 2 * c % odd_lcm
        else:
            assert m == previous + 1
            d = odd_part(m)
            next_lcm = lcm(odd_lcm, d)
            c = (2 * (next_lcm // odd_lcm) * c
                 + ((next_lcm // d) << (k - valuation(m, 2)))) % next_lcm
            odd_lcm = next_lcm
        previous = m
        rational_phase = prefixes[m] * (1 << j)
        assert odd_lcm % 2 and rational_phase.denominator % 2
        assert F(c, odd_lcm) == frac(rational_phase)
        states[j] = F(c, odd_lcm)
        true_phase = frac(true_low * (1 << j))
        assert floor(4 * true_low * (1 << j)) == floor(4 * true_high * (1 << j))
        is_transition = F(1, 4) <= true_phase < F(3, 4)
        if is_transition:
            transitions.add(j)
        for order in range(1, 6):
            low, high = taylor_tail_box(j, order, moments)
            assert low <= (true_low - prefixes[m]) * (1 << j)
            assert (true_high - prefixes[m]) * (1 << j) <= high
            certified = in_transition_box(states[j] + low, states[j] + high)
            assert not certified or is_transition
            if order == 1:
                if certified:
                    witnesses.add(j)
                elif is_transition:
                    assert min(distance(true_phase - F(1, 4)), distance(true_phase - F(3, 4))) <= high - low
    for j in transitions:
        if 128 <= j <= end:
            assert j in witnesses or j + 1 in witnesses
    print(f"Taylor shifts 2..{end + 1}: {len(witnesses)} order-one certificates, "
          f"{len(transitions)} independently enclosed transitions")
    return states, moments


def raw_log_sum(rows):
    terms = []
    for k, j, cutoff, weight in rows:
        for n in range(1, cutoff + 1):
            d = odd_part(n)
            terms.append((weight * power(j, n) * (1 if n % 2 else -1),
                          k * n + valuation(n, 2), d))
    depth = max(e for _, e, _ in terms)
    odd_lcm = lcm(*(d for _, _, d in terms))
    numerator = sum((c << (depth - e)) * (odd_lcm // d) for c, e, d in terms)
    return numerator, depth, odd_lcm


def flagship_rows():
    fixture = Path(__file__).with_name("phase43_intrinsic_transfer_sol.py")
    tree = ast.parse(fixture.read_text(encoding="utf-8"))
    for statement in tree.body:
        if isinstance(statement, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "TWENTY_FOUR" for target in statement.targets
        ):
            rows = ast.literal_eval(statement.value)
            assert len(rows) == 24 and all(len(row) == 4 and all(type(item) is int for item in row)
                                           for row in rows)
            return rows
    raise AssertionError("missing Phase 43 flagship fixture")


def replay_preclearing(states, moments):
    fixtures = []
    for cutoff in (48, 96, 144, 192):
        shifts = range(cutoff // 2, cutoff - 8)
        fixtures.append((((1, -1, cutoff, -1),), shifts))
        fixtures.append((((2, -1, cutoff // 2, -2), (3, 1, cutoff // 3, 1)), shifts))
    flagship = flagship_rows()
    for n in (5, 8, 12, 16):
        fixtures.append((tuple((k, j, h * n, w) for k, j, h, w in flagship), range(7 * n, 11 * n)))

    for rows, shifts in fixtures:
        z, depth, odd_lcm = raw_log_sum(rows)
        u = z * power(odd_lcm, -1, 1 << depth) % (1 << depth)
        v = z * power(1 << depth, -1, odd_lcm) % odd_lcm
        approximation = F(z, odd_lcm << depth)
        tail = F(0)
        for k, node, cutoff, weight in rows:
            x = F(abs(node), 1 << k)
            tail += F(abs(weight) * power(x, cutoff + 1), (cutoff + 1) * (1 - x))
        for j in shifts:
            assert j < depth
            b = 1 << (depth - j)
            actual = F(u % b, b)
            odd_phase = F((v << j) % odd_lcm, odd_lcm)
            assert frac(actual + odd_phase) == frac(approximation * (1 << j))
            left, right = taylor_tail_box(j, 3, moments)
            low = states[j] + left - odd_phase
            high = states[j] + right - odd_phase
            center = F(low + high, 2)
            radius = F(high - low, 2)
            error = tail * (1 << j)
            assert distance(actual - center) <= radius + error
            assert radius + error < F(1, 2)
            count = floor(b * (center + radius + error)) - (
                -floor(-b * (center - radius - error))
            ) + 1
            assert count <= b * (2 * radius + 2 * error) + 2


def shifted_legendre(n):
    return [(-1 if (n - i) % 2 else 1) * comb(n, i) * comb(n + i, i) for i in range(n + 1)]


def linear_legendre(u, w, n):
    d = w - u
    poly = [power(d, n) * coefficient for coefficient in shifted_legendre(n)]
    integral = F(0)
    for i in range(n, 0, -1):
        integral += F(poly[i], i)
        poly[i - 1] -= F(u * poly[i], d)
    return F(-integral, poly[0])


def bc24_legendre(n):
    poly = shifted_legendre(2 * n)
    integral = F(0)
    for i in range(2 * n, 1, -1):
        integral += F(poly[i], i - 1)
        poly[i - 1] += poly[i]
        poly[i - 2] -= poly[i]
    assert poly[1] == 0 and poly[0] % 2
    return F(-integral, 2 * poly[0])


def even_legendre(c, multiplier, n):
    poly = [(-1 if (n - i) % 2 else 1) * comb(2 * n, n - i) * comb(2 * n + 2 * i, 2 * n)
            for i in range(n + 1)]
    integral = F(0)
    for i in range(n, 0, -1):
        integral += F(poly[i], 2 * i - 1)
        poly[i - 1] += c * poly[i]
    return F(multiplier * integral, poly[0])


def log_box(u, w, terms=420):
    x = F(w - u, w + u)
    total = F(0)
    term = 2 * x
    for i in range(terms):
        total += F(term, 2 * i + 1)
        term *= x * x
    return total, total + F(term, (2 * terms + 1) * (1 - x * x))


def kernel_box(c, multiplier, terms=420):
    total = F(0)
    term = F(multiplier, c)
    for i in range(terms):
        total += F(term, 2 * i + 1)
        term = F(term, c)
    first = F(term, 2 * terms + 1)
    if c < 0:
        return min(total, total + first), max(total, total + first)
    return total, total + F(first, 1 - F(1, c))


def replay_guarded_words(approximation, bounds):
    low, high = bounds
    epsilon = max(abs(low - approximation), abs(high - approximation))
    a = valuation(approximation.denominator, 2)
    q = odd_part(approximation.denominator)
    assert any(p % 8 == 7 and q % p == 0 for p in primes_through(71))
    length = (2 * q - 1).bit_length()
    mask = (1 << length) - 1
    candidates = []
    phases = []
    for j in range(a, a + q.bit_length()):
        if 4 * q * epsilon * (1 << j) > 1:
            break
        left = floor(low * (1 << (j + length)))
        right = floor(high * (1 << (j + length)))
        if left == right:
            candidates.append(left & mask)
        phase = frac(approximation * (1 << j))
        for previous in phases:
            assert distance(phase - previous) >= F(1, q)
            assert distance(phase + previous) >= F(1, q)
        phases.append(phase)
    assert len(candidates) == len(set(candidates))
    assert all((word ^ mask) not in candidates for word in candidates)
    return len(candidates)


def replay_legendre():
    primes = [p for p in primes_through(71) if p >= 7]
    successes = [0, 0, 0]
    log2 = log_box(1, 2)
    bc24 = kernel_box(-3, -2)
    atan_third = kernel_box(-9, -3)
    for p in primes:
        for r in (0, 1, 2, p // 2, p - 1):
            small = shifted_legendre(r)
            expected = [-item for item in small] + [0] * (p - len(small)) + [2 * item for item in small]
            assert [item % p for item in shifted_legendre(p + r)] == [item % p for item in expected]
            for u, w in ((1, 2), (2, 3), (4, 5)):
                z = F(-u, w - u)
                assert (u + w) % p
                small_value = sum((coefficient * power(z, i) for i, coefficient in enumerate(small)), F(0))
                if residue(small_value, p):
                    approximation = linear_legendre(u, w, p + r)
                    assert valuation(approximation.denominator, p) == 1
                    assert residue(p * approximation - F(2 * (w - u), u + w), p) == 0
        n = (p + 1) // 2
        b24 = bc24_legendre(n)
        assert valuation(b24.denominator, p) == 1
        assert residue(p * b24, p) == residue(F(2 if p % 6 == 1 else -2, 3), p)
        quadratic = {}
        for c, multiplier in ((2, 1), (3, 2), (-4, -2), (-9, -3)):
            approximation = even_legendre(c, multiplier, n)
            assert valuation(approximation.denominator, p) == 1
            assert residue(p * approximation, p) == multiplier * power(power(c, n, p), -1, p) % p
            quadratic[c] = approximation
        if p % 8 == 7:
            assert power(2, (p - 1) // 2, p) == 1
            ln2 = linear_legendre(1, 2, p)
            ln3 = ln2 + linear_legendre(2, 3, p)
            ln10 = 3 * ln2 + linear_legendre(4, 5, p)
            pi = 4 * (quadratic[-4] + quadratic[-9])
            for approximation, target in ((ln3, F(16, 15)), (ln10, F(20, 9)), (pi, F(-10, 3))):
                assert valuation(approximation.denominator, p) == 1
                assert residue(p * approximation - target, p) == 0
            for i, (value, bounds) in enumerate(((ln2, log2), (b24, bc24), (quadratic[-9], atan_third))):
                successes[i] = max(successes[i], replay_guarded_words(value, bounds))
    assert min(successes) >= 4
    for u, w in ((1, 2), (2, 3), (4, 5), (3, 7)):
        d = w - u
        old_a, a = 1, u + w
        old_b, b = F(0), F(2 * d)
        for n in range(1, 31):
            approximation = linear_legendre(u, w, n)
            assert F(b, a) == approximation
            assert b * old_a - old_b * a == F(2 * power(d, 2 * n - 1), n)
            for p in primes:
                if p > n and d % p and a % p == 0:
                    assert valuation(approximation.denominator, p) == valuation(a, p)
            next_a = F((2 * n + 1) * (u + w) * a - n * d * d * old_a, n + 1)
            assert next_a.denominator == 1
            old_a, a = a, next_a.numerator
            old_b, b = b, F((2 * n + 1) * (u + w) * b - n * d * d * old_b, n + 1)
    for n in (1, 3, 9, 27, 81):
        assert valuation(even_legendre(3, 2, n).denominator, 3) <= valuation(
            lcm(*range(1, 2 * n, 2)), 3
        )
    print(f"Legendre maximum guarded word counts (ln 2, BC-24, arctan(1/3)): {successes}")


def prime_power_modulus(cutoff, primes, b, p):
    factors = []
    for q in primes:
        if b * p % q:
            factor = q
            while factor * q <= cutoff:
                factor *= q
            factors.append((q, factor))
    return factors


def smooth(value, primes):
    for q in primes:
        while value % q == 0:
            value //= q
    return value == 1


def replay_hybrid_head():
    cutoff, far, y = 18, 200, 7
    small_primes = primes_through(y)
    for b, p, multiplicity in ((2, 3, 1), (3, 5, 2)):
        seeds = [m for m in range(1, far + 1)
                 if m % p and (b == 2 or m % 2) and (m <= cutoff or smooth(m, small_primes))]
        assert any(m > cutoff for m in seeds)
        core = prime_power_modulus(cutoff, primes_through(cutoff), b, p)
        extra = prime_power_modulus(far, small_primes, b, p)
        auxiliary = 1
        stride = 1
        for q, factor in extra:
            auxiliary *= factor
            stride = lcm(stride, factor - factor // q)
        assert stride <= auxiliary and power(b, stride, auxiliary) == 1
        moduli = [factor for _, factor in core] + [auxiliary]
        budget = 1
        for modulus in moduli:
            budget *= modulus
        for m in seeds:
            while m % b == 0:
                m //= b
            assert budget % m == 0
        cleared = power(b, stride, budget) - 1
        for q, factor in core:
            cleared *= power(b, factor - factor // q, budget) - 1
        assert cleared % budget == 0

        events = []
        for seed in seeds:
            event = seed
            while event <= 1200:
                events.append(event)
                event *= p
        assert len(events) == len(set(events))
        prefix = F(0)
        cells = 0
        for n, next_event in zip(sorted(events), sorted(events)[1:]):
            prefix += F(multiplicity, n * power(b, n))
            p_power = 1
            while p_power * p <= n:
                p_power *= p
            assert valuation(prefix.denominator, p) == valuation(p_power, p)
            start = n + far.bit_length()
            guard = 8
            if start + guard < next_event:
                value = frac(prefix * power(b, start))
                assert gcd(value.denominator, b) == 1 and budget * p_power % value.denominator == 0
                assert F(multiplicity * b, (b - 1) * power(b, next_event - start)) < F(4, power(b, guard))
                cells += 1
        assert cells > 0
    cycle = (F(1, 3), F(2, 3))
    assert [floor(2 * x) for x in cycle] == [0, 1]
    assert all(F(1, 5) <= x < F(7, 10) for x in cycle)


def exponential_polynomial(n, t):
    return sum(F(factorial(2 * n - k), factorial(n - k) * factorial(k)) * power(-t, k)
               for k in range(n + 1))


def replay_pade():
    partial = sum((F(1, factorial(k)) for k in range(241)), F(0))
    exp_bounds = partial, partial + F(2, factorial(241))
    previous_d, previous_e = 1, 1
    denominator_mod_seven = []
    for n in range(1, 71):
        d = exponential_polynomial(n, 1)
        e = exponential_polynomial(n, -1)
        assert d.denominator == e.denominator == 1
        assert d % 2 == e % 2 == 1 and gcd(d.numerator, e.numerator) == 1
        assert e * previous_d - d * previous_e == (2 if n % 2 else -2)
        if n >= 2:
            for t in (-2, -1, 1, 2):
                assert exponential_polynomial(n, t) == (
                    (4 * n - 2) * exponential_polynomial(n - 1, t)
                    + t * t * exponential_polynomial(n - 2, t)
                )
        gap = F(factorial(n), factorial(2 * n + 1))
        for t, bounds in ((1, exp_bounds), (-1, (F(1, exp_bounds[1]), F(1, exp_bounds[0])))):
            errors = sorted(((-1 if n % 2 else 1) * t *
                             (exponential_polynomial(n, t) * x - exponential_polynomial(n, -t))
                             for x in bounds))
            assert F(gap, 3) <= errors[0] <= errors[1] <= 3 * gap
        denominator_mod_seven.append(d % 7)
        previous_d, previous_e = d, e
    assert denominator_mod_seven[1] == 0
    assert denominator_mod_seven[:14] == denominator_mod_seven[14:28]
    assert replay_guarded_words(F(exponential_polynomial(16, -1), exponential_polynomial(16, 1)),
                                exp_bounds) > 5
    reciprocal = F(exponential_polynomial(32, 1), exponential_polynomial(32, -1))
    assert reciprocal.denominator % 71 == 0
    assert replay_guarded_words(reciprocal, (F(1, exp_bounds[1]), F(1, exp_bounds[0]))) > 5


def replay_apery():
    for r, c, sigma in ((2, 5, -1), (3, 6, 1)):
        a, b = [1, 3 if r == 2 else 5], [F(0), F(c)]
        common = 1
        for n in range(1, 31):
            recurrence = 11 * n * n + 11 * n + 3 if r == 2 else 34 * n * n * n + 51 * n * n + 27 * n + 5
            scale = power(n + 1, r)
            next_a = F(recurrence * a[-1] - sigma * power(n, r) * a[-2], scale)
            assert next_a.denominator == 1
            a.append(next_a.numerator)
            b.append(F(recurrence * b[-1] - sigma * power(n, r) * b[-2], scale))
            assert b[-1] * a[-2] - a[-1] * b[-2] == F(c * power(sigma, n), scale)
            common = lcm(common, n + 1)
            assert (2 * power(common, r) * b[-1]).denominator == 1
        for p in (7, 23, 31):
            assert residue(power(p, r) * b[p], p)
            assert residue(F(a[p - 1]), p)
            assert valuation(F((6 if r == 2 else 1) * b[p], a[p]).denominator, p) >= r


def replay_cahen():
    raw = [1]
    values = [F(1)]
    for n in range(1, 9):
        last = raw[-1]
        raw.append(last * (last + 1))
        values.append(values[-1] + F(-1 if n % 2 else 1, raw[-1]))
        denominator = 1
        for i in range(n - 1, -1, -2):
            denominator *= raw[i] + 1
        assert values[-1].denominator == denominator
        if n >= 3 and n % 2:
            assert denominator % 7 == 0
    bounds = sorted(values[-2:])
    assert replay_guarded_words(values[5], bounds) >= 5


def replay_pell():
    for d, t in ((2, 1), (5, 2)):
        a, b = 1, 0
        scale = 1 << 160
        lower = isqrt(d * scale * scale)
        bounds = F(lower, scale), F(lower + 1, scale)
        for n in range(1, 31):
            a, b = t * a + d * b, a + t * b
            assert a * a - d * b * b == (-1 if n % 2 else 1)
            assert gcd(a, b) == 1
            if n % 2:
                assert b % 2
            if d == 2:
                assert valuation(b, 2) == valuation(n, 2)
                if n % 6 == 0:
                    assert b % 7 == 0
                    assert replay_guarded_words(F(a, b), bounds) > 0


def replay_fibonacci_and_gamma():
    fib = [0, 1]
    for _ in range(230):
        fib.append(fib[-1] + fib[-2])
    lo = sum((F(1, d) for d in fib[1:-1]), F(0))
    hi = lo + F(4, fib[-1])
    product = 1
    terms = []
    for n in range(11):
        lucas = 2 * fib[2 * n] + fib[2 * n + 1]
        assert valuation(lucas, 2) <= 2
        product *= lucas
        sign = -1 if n * (n - 1) // 2 % 2 else 1
        terms.append(F(sign * (fib[4 * n + 3] + (-1 if n % 2 else 1) * fib[2 * n + 2]),
                       fib[2 * n + 1] * fib[2 * n + 2] * product))
    for n in range(9):
        head = sum(terms[:n + 1], F(0))
        tail = terms[n + 1]
        assert head + tail - 2 * abs(terms[n + 2]) <= lo <= hi <= head + tail + 2 * abs(terms[n + 2])

    log2 = log_box(1, 2, 32)
    reference_harmonic = sum((F(1, i) for i in range(1, 2049)), F(0))
    reference = reference_harmonic - 11 * log2[1] - F(1, 2048), reference_harmonic - 11 * log2[0]
    prefixes = taylor_prefixes(16)
    for k in range(3, 9):
        n = 1 << k
        harmonic = sum((F(1, i) for i in range(1, n + 1)), F(0))
        log_low = prefixes[2 * k]
        log_high = log_low + F(1, (2 * k + 1) << (2 * k))
        low = harmonic - k * log_high - F(1, n)
        high = harmonic - k * log_low
        assert low < reference[0] <= reference[1] < high
        assert F(1, n) < high - low < F(2, n)


def replay_transition_reduction():
    for width in range(2, 8):
        denominator = (1 << width) - 1
        for numerator in range(denominator):
            phases = [F((numerator << j) % denominator, denominator) for j in range(width)]
            changes = sum(F(1, 4) <= y < F(3, 4) for y in phases)
            assert 4 * sum(map(distance, phases)) >= changes
            for g in range(2, width + 1):
                outside = sum(distance(y) > F(1, 1 << g) for y in phases)
                assert outside <= g * changes
    for lower_end in (F(1, 4), F(3, 4)):
        assert frac(2 * lower_end) == F(1, 2) and frac(4 * lower_end) == 0


def main():
    check_arithmetic_source(__file__, {"builtins": {"pow"}})
    states, moments = replay_taylor()
    replay_preclearing(states, moments)
    replay_legendre()
    replay_hybrid_head()
    replay_pade()
    replay_apery()
    replay_cahen()
    replay_pell()
    replay_fibonacci_and_gamma()
    replay_transition_reduction()
    print("Phase 44 Track D exact finite replay passed (D1–D6, source and runtime arithmetic guards).")


if __name__ == "__main__":
    main()
