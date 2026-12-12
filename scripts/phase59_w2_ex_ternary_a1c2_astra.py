"""Exact finite checks for the Wave II ternary return and radical exchange."""

import ast
import sys
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path


def require(truth, context):
    if not truth:
        raise ValueError(context)


def audit(source):
    names = {"float", "complex"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in names, node.lineno)
        if isinstance(node, ast.Name):
            require(node.id not in names, node.lineno)
        if isinstance(node, ast.Attribute):
            require(node.attr not in names, node.lineno)
        if isinstance(node, ast.alias):
            require(node.name not in names and node.asname not in names, node.lineno)


def valuation(n, prime):
    require(n != 0, "valuation at zero")
    order = 0
    while n % prime == 0:
        n //= prime
        order += 1
    return order


def prime_part(n, primes):
    return prod(p ** valuation(n, p) for p in primes)


def radical_and_square_root(n):
    """Return rad(|n|) and the largest positive s with s**2 dividing n."""
    rest = abs(n)
    require(rest > 0, "factorization at zero")
    radical = square_root = 1
    p = 2
    while p * p <= rest:
        if rest % p == 0:
            exponent = valuation(rest, p)
            rest //= p**exponent
            radical *= p
            square_root *= p ** (exponent // 2)
        p = 3 if p == 2 else p + 2
    return radical * rest, square_root


def forbidden_residue(d, p, q):
    r = Fraction(p * p % q, q)
    if d == 2:
        return r <= Fraction(1, 350)
    return r <= Fraction(1, 20000) or Fraction(4, 81) <= r <= Fraction(1, 2)


def shifted_cut(p, norm, k, c):
    return norm - 2 * k * p - k * k + c


def check_genuine(d):
    counts = [0] * 6
    primes = (2, 3, 5, 7)
    previous_nonzero = None
    last_two_return = None
    digits = []
    prefixes = []
    for n in range(257):
        q = 3**n
        p = isqrt(d * q * q)
        norm = d * q * q - p * p
        require(0 < norm < 2 * p + 1, ("floor", d, n))
        prefixes.append(p)
        if n:
            digit = p - 3 * prefixes[n - 1]
            require(0 <= digit <= 2, ("trit", d, n))
            digits.append(digit)
            if digit and previous_nonzero is not None:
                m = previous_nonzero
                a = 3 ** (n - m)
                anchor = prefixes[m]
                old_norm = d * 9**m - anchor * anchor
                quotient = a * old_norm - 2 * digit * anchor
                require(p - digit == a * anchor, ("numerator link", d, m, n))
                require(norm + digit**2 == a * quotient, ("norm link", d, m, n))
                require(valuation(norm + digit**2, 3) == n - m, ("return", d, m, n))
                common = gcd(old_norm, norm)
                require(digit * (2*p - digit) % common == 0, ("norm overlap", d, m, n))
                if digit == 2:
                    odd = common // (2 ** valuation(common, 2))
                    require(gcd(p - 1, d*q*q - 1) % odd == 0, ("odd overlap", d, m, n))
                    counts[5] += 1
                counts[0] += 1
                if digit == 2 and last_two_return is not None:
                    h = m - last_two_return
                    require((quotient + 8) % 3**min(h, n - m) == 0, ("prior return", d, n))
                    counts[1] += 1
                last_two_return = m if digit == 2 else None
            if digit:
                previous_nonzero = n
        if 1 <= n <= 24:
            for k, c in product(range(-2, 3), (-4, 0, 1, 4)):
                f = shifted_cut(p, norm, k, c)
                require(f == d * q * q - (p + k)**2 + c, ("shift", d, n))
                if f == 0:
                    counts[3] += 1
                    continue
                # Strip |P-alpha*q|**4 from the real-place product.
                monomials = (1, p, q, f, p * q, q * q)
                local = Fraction(q**4, prod(prime_part(x, primes) for x in monomials))
                require(local == Fraction(1, prime_part(p * p * f, primes)), ("lift", d, n))
                counts[2] += 1
    for n in range(2, 97):
        for m in range(1, n):
            delta = prefixes[n] - prefixes[m]
            backward = 0
            while backward < m and digits[n-1-backward] == digits[m-1-backward]:
                backward += 1
            require(min(m, valuation(delta, 3)) == backward, ("common suffix", d, m, n))
            form_values = (3**n, 3**m, delta)
            local = Fraction(3**(m+n), prod(prime_part(x, primes) for x in form_values))
            require(local == Fraction(1, prime_part(delta, primes)), ("two cuts", d, m, n))
            counts[4] += 1
    return counts


def check_abc_algebra():
    triples = links = 0
    for d, m in product((2, 5), range(1, 10)):
        q = 3**m
        for scale in (1, 2):
            field = scale * scale * d
            center = isqrt(field * q * q)
            for offset in range(-m, m + 1):
                x = center + offset
                n = abs(field * q * q - x * x)
                g = gcd(x, q)
                a, v, e = x // g, q // g, n // (g * g)
                h = gcd(a * a, field)
                terms = sorted((a*a // h, e // h, field*v*v // h))
                require(terms[0] + terms[1] == terms[2] and gcd(*terms) == 1, ("abc triple", d, m))
                radical = prod(radical_and_square_root(t)[0] for t in terms)
                r0 = radical_and_square_root(3 * field)[0]
                rx, sx = radical_and_square_root(x)
                rn, sn = radical_and_square_root(n)
                require(radical <= r0 * min(a * e, rx * rn), ("radical bounds", d, m))
                for y, r, s in ((x, rx, sx), (n, rn, sn)):
                    require(y % (s*s) == 0 and s*r <= y <= s*s*r, ("square part", y))
                triples += 1
        p = isqrt(d * q * q)
        for j in range(1, 5):
            a = 3**j
            z = isqrt(d * (a*q)**2)
            w = z - a*p
            if w:
                difference = a*a*(d*q*q - p*p) - (d*(a*q)**2 - z*z)
                require(difference == w*(2*z-w), ("difference", d, m, j))
                r_diff, s_diff = radical_and_square_root(difference)
                r_y, s_y = radical_and_square_root(2*z-w)
                require(r_diff >= r_y and s_diff <= w*s_y, ("linked square", d, m, j))
                links += 1
    return triples, links


def check_gcd_basis():
    # (X-1, dY**2-1) has quotient basis 1,Y over Q.
    # Check pivot counts and the degree budget used by the overlap proof.
    for degree in range(2, 13):
        support = {(i, j) for i in range(degree + 1) for j in range(degree + 1 - i)}
        pivots = {(i+1, j) for i, j in support if i+j < degree}
        pivots.update((0, j) for j in range(2, degree + 1))
        require(support - pivots == {(0, 0), (0, 1)}, ("gcd basis", degree))
        weights = sorted(j for _, j in support)
        require(sum(weights[0:-2]) >= sum(weights) - 2*degree, ("gcd loss", degree))


def check_cycle_margins():
    count = 0
    for d, period in product((2, 5), (2, 3)):
        den = (3**period - 1) // 2
        for i in range(period):
            # The center has 2*sqrt(d)*u = sqrt(radicand)/den.
            radicand = 4*d*9**i
            k = isqrt(radicand) // den
            require((k*den)**2 < radicand, ("interior of branch", d, period, i))
            if d == 5:
                require(4*radicand < ((2*k+1)*den)**2, ("upper half residue", period, i))
            else:
                require(350**2 * radicand < ((350*k+349)*den)**2, ("narrow band", period, i))
            count += 1
    return count


def check_genuine_windows():
    results = []
    for d, start, word in ((5, 297, "0220002202000"), (5, 328, "22222022222002"),
                           (2, 669, "20022220200202220")):
        outside = 0
        for i, digit in enumerate(word):
            q = 3**(start + i)
            p = isqrt(d*q*q)
            require(isqrt(9*d*q*q) - 3*p == int(digit), ("genuine window", d, start, i))
            outside += int(not forbidden_residue(d, p, q))
        results.append(f"{d}@{start}:{outside}/{len(word)}")
    return ",".join(results)


def control(d, parity, depth, period):
    q = 3**depth
    genuine = isqrt(d*q*q)
    length = 2 * period
    cycle_den = (3**period - 1) // 2
    # Use the 02 suffix at the anchor, and its prescribed parity.
    lower = genuine + 2
    first = lower + ((2 - lower) % 9)
    if first % 2 != parity:
        first += 9
    for anchor in range(first, genuine + q // 32, 18):
        norm = (d*q*q - anchor*anchor) % (280*q)
        radicand = anchor*anchor + norm
        if isqrt(9**length * radicand) != 3**length * anchor + (3**length // cycle_den):
            continue
        cuts = []
        for i in range(length + 1):
            a = 3**i
            den = a*q
            p = isqrt(a*a*radicand)
            if forbidden_residue(d, p, den):
                break
            cuts.append((a, den, p, a*a*radicand - p*p))
        if len(cuts) != length + 1:
            continue
        values = []
        previous = anchor
        for i, (a, den, p, actual) in enumerate(cuts):
            w = p - a*anchor
            require(w == a // cycle_den and p % 2 == parity, ("control word", i))
            require(0 < actual < 2*p + 1, ("control bracket", i))
            require(actual == a*a*norm - 2*a*anchor*w - w*w, ("control link", i))
            require((d*den*den - p*p - actual) % (280*den) == 0, ("control congruence", i))
            if i and i % period == 0:
                require(valuation(actual + 4, 3) == period, ("control return", i))
            if i:
                require(p - 3*previous == (2 if i % period == 0 else 0), ("control digit", i))
            previous = p
            for k in (-1, 0, 1):
                values.append((den, p + k))
                for c in (0, 4):
                    values.append((den, shifted_cut(p, actual, k, c)))
        max_root = 1
        for den, y in values:
            r, s = radical_and_square_root(y)
            if s**4 >= den:
                break
            require(abs(y) % (s*s) == 0 and s*r <= abs(y) <= s*s*r, ("control radical", y))
            max_root = max(max_root, s)
        else:
            require(radicand != d*q*q, ("fixed root must differ", d, depth))
            return anchor, norm, max_root, len(values)
    raise ValueError(("no finite control", d, parity, depth, length))


def main():
    audit(Path(__file__).read_bytes())
    bad = ("float(1)", "complex(1)", "1.0", "1j", "a / b", "a /= b", "assert a",
           "b.float", "from builtins import complex as z", "from math import gcd as float")
    for fixture in bad:
        try:
            audit(fixture)
        except ValueError:
            continue
        raise ValueError(("unrejected fixture", fixture))
    lines = [f"Finite certificate | AST negative fixtures={len(bad)}"]
    for d in (2, 5):
        ret, prior, lifts, zero, pairs, odd = check_genuine(d)
        lines.append(f"Unconditional identities | d={d} returns={ret} prior={prior} "
                     f"odd_overlaps={odd} local_products={lifts} zero_skips={zero} cut_pairs={pairs}")
    check_gcd_basis()
    lines.append("Unconditional overlap proof | finite pivot and weight checks, degrees 2..12")
    lines.append(f"Unconditional controls | strict cycle margins={check_cycle_margins()} "
                 f"genuine window raw misses={check_genuine_windows()}")
    triples, links = check_abc_algebra()
    lines.append(f"Conditional on rational abc | finite algebra only | triples={triples} "
                 f"nonzero_links={links}; no uniform abc constant tested")
    for d, parity, period in product((2, 5), range(2), (2, 3)):
        p, n, s, count = control(d, parity, 18, period)
        lines.append(f"Unconditional relaxed control | d={d} m=18 L={2*period} period={period} parity={parity} "
                     f"P={p} N={n} max_square_root={s} values={count}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
