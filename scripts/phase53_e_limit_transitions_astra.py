"""Exact finite replay for Phase 53, lane W1-E. No input files except this source."""

import ast
import hashlib
import sys
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def audit_source():
    source = Path(__file__).read_bytes()
    tree = ast.parse(source)
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Div, ast.Assert)), "division or assert")
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), "inexact literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            require(node.func.id not in ("float", "complex", "eval", "exec"), "unsafe call")


def valuation(z, prime):
    if z == 0:
        raise ValueError("valuation of zero")
    z = abs(z)
    if prime == 2:
        return (z & -z).bit_length() - 1
    result = 0
    while z % prime == 0:
        z //= prime
        result += 1
    return result


def columns(bound):
    denominators = [1, 1]
    numerators = [1, 3]
    for k in range(1, bound):
        for seq in (numerators, denominators):
            seq.append((4 * k + 2) * seq[-1] + seq[-2])
    return denominators, numerators


def factorial_columns(k, terms):
    """Signed reversed denominator and positive numerator sums, possibly truncated."""
    term = 1
    signed = 1
    positive = 1
    for j in range(1, min(k + 1, terms)):
        term, remainder = divmod(term * (k - j + 1) * (k + j), j)
        require(remainder == 0, "nonintegral factorial term")
        signed += (-1) ** j * term
        positive += term
    return (-1) ** (k % 2) * signed, positive


def inspect_columns(den, num):
    for k, pair in enumerate(zip(den, num)):
        require(factorial_columns(k, k + 1) == pair, "independent Pade columns")
        require(den[k] % 8 == (1, 1, 7, 7)[k % 4], "denominator mod 8")
        require(den[k] % 3 == (1, 1, 1, 2, 2, 2)[k % 6], "denominator mod 3")
        if k:
            d, prev = den[k], den[k - 1]
            require(num[k] * prev - num[k - 1] * d == 2 * (-1) ** (k - 1), "determinant")
            require(valuation(d + prev, 3) == valuation(k, 3), "sum valuation at 3")
            if k > 1:
                require(valuation(d - prev, 3) == valuation(k * k - 1, 3), "difference at 3")


def check_ratio_differences(den):
    # Include the reflected anchors and all ordered-increasing pairs through 128.
    def extended(k):
        return den[k] if k >= 0 else -den[-k - 1]

    counts = {"even": 0, "odd": 0, "ternary": 0}
    for t in range(-2, 128):
        for k in range(t + 1, 129):
            det = extended(k) * extended(t - 1) - extended(t) * extended(k - 1)
            if t % 2 == k % 2 == 0:
                require(valuation(det, 2) == 2 + valuation(k - t, 2), "even-index isometry")
                counts["even"] += 1
            if t % 2 and (k - t) % 4 == 0:
                require(valuation(det, 2) == 4 + valuation(k - t, 2), "odd-index isometry")
                counts["odd"] += 1
            if (k - t) % 3 == 0:
                require(valuation(det, 3) == valuation(k - t, 3), "ternary isometry")
                counts["ternary"] += 1
    return counts


def grid(den):
    visited = zero = 0
    high = -1
    witnesses = []
    special_powers = []
    first_survivor = []
    digest = hashlib.sha256()
    for a in range(-15, 16, 2):
        for b in range(-15, 16, 2):
            for k in range(1, len(den)):
                visited += 1
                value = a * den[k] + b * den[k - 1]
                if value == 0:
                    zero += 1
                    digest.update(b"Z")
                    continue
                v = valuation(value, 2)
                digest.update(bytes([v]))
                if v > high:
                    high, witnesses = v, []
                if v == high:
                    witnesses.append((a, b, k))
                if a * b % 8 in (3, 5):
                    representative = a * (1 if k % 2 else -1) + b
                    require(v == valuation(representative, 2) <= 2, "mod-eight sieve")
                if a > 0 and abs(a * b) in (3, 5, 7):
                    if abs(a * b) == 7:
                        if b > 0:
                            expected = 3 if k % 2 else 1
                        elif k % 2:
                            expected = 1
                        else:
                            anchor = 2 if a == 1 else -2
                            expected = 2 + valuation(k - anchor, 2)
                        require(v == expected, "product-seven valuation")
                    if abs(value) == 1 << v:
                        special_powers.append((a, b, k, abs(value)))
                if (a, b) == (1, 9) and v >= 5:
                    require(k % 8 == 6 and jacobi(value, den[k - 1]) == -1, "Jacobi sieve")
                if (a, b) == (9, 1) and value == 1 << v:
                    first_survivor.append((k, v))
    require(visited == 128000 and zero == 18, "grid coverage")
    require(first_survivor == [(2, 6)], "frontier through 500")
    return visited, zero, high, witnesses, digest.hexdigest(), special_powers


def jacobi(a, m):
    require(m > 0 and m % 2 == 1, "Jacobi denominator")
    sign = 1
    while a % m:
        a %= m
        twos = valuation(a, 2)
        a >>= twos
        if twos % 2 and m % 8 in (3, 5):
            sign = -sign
        if a % 4 == m % 4 == 3:
            sign = -sign
        a, m = m, a
    return sign if m == 1 else 0


def form_residue(a, b, k, precision):
    d, _ = factorial_columns(k, precision)
    prev = factorial_columns(k - 1, precision)[0] if k else -1
    return (a * d + b * prev) % (1 << precision)


def check_odd_lifts(den):
    modulus = 1 << 11
    target = -63 % modulus
    indices = [k for k in range(1, modulus >> 4, 2)
               if den[k] * pow(den[k - 1], -1, modulus) % modulus == target]
    require(sorted(k % 4 for k in indices) == [1, 3], "odd branches")
    return indices


def lift_even_form(a, b, precision):
    k = 0
    for m in range(3, precision):
        other = k + (1 << (m - 2))
        lifts = [t for t in (k, other) if form_residue(a, b, t, m + 1) == 0]
        require(len(lifts) == 1, "root lift")
        k = lifts[0]
    return k


def reflected_prime_checks(den):
    primes = [p for p in range(3, 501, 2) if all(p % d for d in range(3, p, 2))]
    count = 0
    for k in range(2, 501, 2):
        value = 9 * den[k] + den[k - 1]
        for p in primes:
            for anchor, residue in ((2, 64), (-2, -16)):
                if (k - anchor) % p == 0:
                    require((value - residue) % p == 0, "reflected odd-prime residue")
                    count += 1
    require((den[49] % 8192, den[50] % 8192) == (1825, 7079), "root seed")
    return count


# Each row specifies (a, b, exponent period, odd primes, moving indices).
SMALL_COVERS = (
    (1, 9, 504, (), (0,)),
    (9, 1, 504, (5, 7, 17, 19, 29, 37, 43, 73, 3361), (-2, 3)),
    (1, -15, 504, (), (-3,)), (3, -5, 504, (), (-1,)),
    (15, -1, 504, (), (-2,)), (1, 17, 504, (), (-1, 1)),
    (17, 1, 504, (), (-1, 0)), (1, -23, 504, (3,), (0,)),
    (23, -1, 504, (3,), (0,)), (25, 1, 504, (3,), (0,)),
    (1, -31, 504, (3,), (2,)), (31, -1, 504, (3, 5), (1,)),
    (1, 33, 504, (5, 29, 43, 113), (-2, 0, 2)),
    (3, 11, 504, (5, 7, 29, 127, 1429), (-2, 0, 3)),
    (11, 3, 504, (), (-2,)), (33, 1, 504, (5, 17), (-2, -1, 1)),
    (1, -39, 504, (13, 17), (-2, 2, 4)), (3, -13, 504, (5,), (-1, 1)),
    (13, -3, 720, (11, 13, 41, 61), (-3, -2, 3)),
    (39, -1, 504, (5,), (-2,)), (1, 41, 504, (7, 19, 109), (-2,)),
    (41, 1, 504, (3,), (-2,)), (1, -47, 504, (5, 17), (2,)),
    (47, -1, 504, (3, 5, 17), (0,)), (1, 49, 504, (), (-1, 1)),
    (49, 1, 504, (), (-1, 1)), (1, -55, 504, (3,), (-5,)),
    (5, -11, 504, (3,), (-2,)), (11, -5, 504, (3,), (-2,)),
    (55, -1, 504, (3,), (-4,)),
    (1, 57, 504, (5, 7, 19, 29, 37, 241), (-2, -1, 0)),
    (3, 19, 504, (5, 17), (-2, 4)), (19, 3, 2520, (7, 11, 19, 23311), (-1,)),
    (57, 1, 504, (5, 29, 43), (-2, 1)),
    (1, -63, 2520, (5, 7, 11, 29, 31, 43, 127), (-4, -3, -1, 1, 2)),
    (7, -9, 504, (), (-1, 0)), (9, -7, 504, (), (-1, 0)),
    (63, -1, 720, (5, 7, 31, 41), (-4, -2, 0, 1)),
    (1, 65, 504, (3, 5, 13, 19), (-2,)), (5, 13, 504, (), (0, 1)),
    (13, 5, 504, (3,), (2,)), (65, 1, 720, (3, 11, 31), (1,)),
    (1, -71, 504, (5, 7), (-1, 1)), (71, -1, 504, (5, 7), (-2, -1)),
    (1, 73, 504, (), (0,)),
    (73, 1, 5544, (17, 19, 37, 43, 67, 89, 113, 127, 199, 463), (-1, 1, 2)),
)

ODD_COVERS = (
    (1, 63, 1, 504, (), (-1, 1)),
    (1, 63, 3, 504, (5, 7, 19, 29, 43, 113, 127, 433), (-3, 2)),
    (63, 1, 1, 504, (), (-3,)),
    (63, 1, 3, 504, (), (-3,)),
    (1, -65, 1, 504, (), (1,)),
    (1, -65, 3, 504, (13, 29, 37, 113, 127, 433, 1009), (-1, 2)),
    (65, -1, 1, 504, (), (-1, 1)),
    (65, -1, 3, 5544, (13, 19, 29, 37, 73, 127, 397, 463, 617, 683, 21169), (-2,)),
)


def even_columns(modulus, steps):
    d, prev = 1, -1 % modulus
    for j in range(steps):
        k = 2 * j
        yield k, d, prev
        nxt = ((4 * k + 2) * d + prev) % modulus
        d, prev = ((4 * k + 6) * nxt + d) % modulus, nxt


@lru_cache(maxsize=None)
def check_prime(p):
    require(p >= 3 and p % 2 and all(p % d for d in range(3, isqrt(p) + 1, 2)), "odd prime")


def index_domains(a, b, period, p, odd=False):
    if p != 25:
        check_prime(p)
    require(pow(2, period, p) == 1, "exponent period")
    domains = {}
    values = [None] * p
    for k, d, prev in even_columns(p, p + 1):
        if k == 2 * p:
            require((d, prev) == (1, p - 1), "odd-prime column period")
        else:
            value = a * d + b * prev
            residue = (-value if odd else value) % p
            values[k % p] = residue
            domains.setdefault(residue, []).append(k % p)
    # Cross-check the parity interpolation directly on the actual indices.
    prev, d = -1, 1
    for k in range(2 * p):
        if k % 2 == int(odd):
            require((a * d + b * prev) % p == values[k % p], "direct one-step column")
        prev, d = d, ((4 * k + 2) * d + prev) % p
    return domains


def even_root(a, b):
    roots = [k for k, d, prev in even_columns(16384, 2048) if (a * d + b * prev) % 16384 == 0]
    require(len(roots) == 1, "even seed modulo 4096")
    return roots[0]


def odd_root(a, b, branch):
    roots = []
    for k, d, prev in even_columns(65536, 2048):
        nxt = ((4 * k + 2) * d + prev) % 65536
        if (k + 1) % 4 == branch and (a * nxt + b * d) % 65536 == 0:
            roots.append(k + 1)
    require(len(roots) == 1, "odd seed modulo 4096")
    return roots[0]


def two_character(w):
    return 1 if w % 8 in (1, 7) else -1


def moving_rule(a, b, root, r, primes, den):
    def extended(i):
        return den[i] if i >= 0 else -den[-i - 1]

    delta = (root - r) % 4096
    t = valuation(delta, 2)
    require(t + 3 <= 12, "odd part not determined modulo eight")
    w = delta >> t
    signed = (-1) ** ((root - r) % 2) * (a * extended(r) + b * extended(r - 1))
    e = valuation(signed, 2)
    odd = abs(signed) >> e
    factors = []
    for p in primes:
        if odd % p == 0:
            v = valuation(odd, p)
            odd //= p ** v
            if v % 2:
                factors.append(p)
    require(isqrt(odd) ** 2 == odd, "uncertified square class")
    sign = -1 if signed < 0 and w % 4 == 3 else 1
    sign *= two_character(w) ** e
    if w % 4 == 3 and sum(p % 4 == 3 for p in factors) % 2:
        sign = -sign
    kernel = (-1 if signed < 0 else 1) * 2 ** (e % 2)
    for p in factors:
        kernel *= p
    return r, t, two_character(w), sign, kernel, root, factors


def accepts_moving_rules(n, rules, domains):
    allowed = {p: residues[pow(2, n, p)] for p, residues in domains.items()}
    for r, t, chi, sign, kernel, root, factors in rules:
        surviving = {p: set() for p in factors}
        accepted = False
        for indices in product(*(allowed[p] for p in factors)):
            value = sign
            representative, modulus = root + 4096, 4096
            for p, z in zip(factors, indices):
                value *= jacobi((z - r) * pow(2, -t, p), p)
                representative += modulus * (((z - representative) * pow(modulus, -1, p)) % p)
                modulus *= p
            w = (representative - r) >> t
            require(w % 2 and jacobi(kernel, w) == value, "independent CRT symbol")
            if value == chi ** (n % 2):
                accepted = True
                for p, z in zip(factors, indices):
                    surviving[p].add(z)
        if not accepted:
            return False
        allowed.update(surviving)
    return True


def small_cover(a, b, period, primes, shifts, den, branch=0, candidates=None):
    root = odd_root(a, b, branch) if branch else even_root(a, b)
    domains = {p: index_domains(a, b, period, p, odd=bool(branch)) for p in primes}
    rules = [moving_rule(a, b, root, r, primes, den) for r in shifts]
    rules.sort(key=lambda rule: len(rule[-1]))
    if candidates is None:
        candidates = range(period)
    return [n for n in candidates
            if all(pow(2, n, p) in rows for p, rows in domains.items())
            and accepts_moving_rules(n, rules, domains)]


def filter_exponents(a, b, period, candidates, primes, special=None):
    for p in primes:
        rows = index_domains(a, b, period, p)
        image = set(rows)
        if special and p == special[0]:
            r = special[1]
            image = {value for value, indices in rows.items()
                     if any(jacobi(k - r, p) == 1 for k in indices)}
        candidates = [n for n in candidates if pow(2, n, p) in image]
    return candidates


def signed_product_cover(den):
    tested = set()
    for a, b, period, primes, shifts in SMALL_COVERS:
        result = small_cover(a, b, period, primes, shifts, den)
        residual = {(1, 57): [6], (73, 1): [9]}.get((a, b), [])
        require(result == residual, f"small cover {a},{b}")
        tested.add((a, b))

    # For (5,-3), the moving indices -1 and 3 force N odd and (k-3 | 167)=1.
    root = even_root(5, -3)
    require(root % 8 == 2 and 5 * den[3] - 3 * den[2] == 334, "167 rule")
    p15 = (167, 37, 241, 997, 1993, 2657, 4649, 18593, 13, 21169, 11953,
           3361, 29, 43, 337, 10459, 499, 14449)
    require(not filter_exponents(5, -3, 41832, range(1, 41832, 2), p15, (167, 3)), "product 15")
    tested.add((5, -3))

    # The first period leaves only N=5 mod 2520. At r=5, the character over
    # 21557 is +1 for that odd exponent. Lift every survivor to the second period.
    p25 = (31, 13, 11, 241, 281, 3361, 61, 17, 337, 1321, 1009, 2521)
    require(filter_exponents(1, 25, 2520, range(2520), p25) == [5], "product 25 seed")
    period = 27160560
    require(period % 2520 == 0 and even_root(1, 25) % 8 == 2, "product 25 lift")
    require(den[5] + 25 * den[4] == 2 * 21557, "21557 rule")
    p25_lift = (21557, 1021, 70381, 239, 577, 53891, 34871, 97003, 9511,
                72911, 40577, 44381, 15217, 66571, 91297)
    require(not filter_exponents(1, 25, period, range(5, period, 2520), p25_lift, (21557, 5)), "product 25")
    tested.add((1, 25))
    # The (1,57) seed N=6 mod 504 fixes a short set of lifts. Testing F mod 25
    # first refines its index mod 5, needed by the moving symbol at r=3.
    period = 57960
    require(period % 504 == 0 and even_root(1, 57) % 8 == 2, "product 57 lift")
    require(den[3] + 57 * den[2] == 2 * 5 * 47, "5 and 47 rule")
    at25 = index_domains(1, 57, period, 25)
    at47 = index_domains(1, 57, period, 47)
    lifts = []
    for n in range(6, period, 504):
        if any(jacobi(i - 3, 5) * jacobi(j - 3, 47) == 1
               for i in at25.get(pow(2, n, 25), ()) for j in at47.get(pow(2, n, 47), ())):
            lifts.append(n)
    require(len(lifts) == 58, "product 57 refined residues")
    require(not filter_exponents(1, 57, period, lifts, (11, 31, 139, 277, 1289, 4831)), "product 57")
    needed = {(a, b) for a in range(1, 74, 2) for b in range(-73, 74, 2)
              if 9 <= abs(a * b) <= 73 and (a - b) % 8 == 0 and gcd(a, b) == 1}
    require(tested == needed and len(tested) == len(SMALL_COVERS) + 2, "signed product coverage")
    odd_needed = {(a, b, j) for a in range(1, 74, 2) for b in range(-73, 74, 2)
                  for j in (1, 3) if 9 <= abs(a * b) <= 73 and (a + b) % 64 == 0 and gcd(a, b) == 1}
    require(odd_needed == {(a, b, j) for a, b, j, *_ in ODD_COVERS}, "odd product coverage")
    for a, b, j, period, primes, shifts in ODD_COVERS:
        result = small_cover(a, b, period, primes, shifts, den, branch=j)
        residual = {(1, 63, 3): [9], (65, -1, 3): [6, 1854, 2778]}.get((a, b, j), [])
        require(result == residual, "odd product seed")
    for a, b, initial, seeds, period, primes, shifts in (
        (1, 63, 504, (9,), 5544, (7, 17, 19, 23, 67, 617), (-5, 4)),
        (65, -1, 5544, (6, 1854, 2778), 626472, (227, 2713, 3391, 7459, 19889, 23279, 28477), (2,)),
    ):
        require(period % initial == 0, "odd lift period")
        candidates = [n for seed in seeds for n in range(seed, period, initial)]
        require(not small_cover(a, b, period, primes, shifts, den, 3, candidates), "odd lift")
    frontier = [(k, value.bit_length() - 1) for k in range(1, 501)
                if (value := 73 * den[k] + den[k - 1]) & (value - 1) == 0]
    require(frontier == [(2, 9)], "frontier equalities through 500")
    return len(tested) + len(odd_needed)


def initial_powers(den):
    by_index = {k: [] for k in range(1, 21)}
    for a in range(1, 74, 2):
        for b in range(-73, 74, 2):
            if abs(a * b) <= 73:
                for k, pairs in by_index.items():
                    value = abs(a * den[k] + b * den[k - 1])
                    if value and value & (value - 1) == 0:
                        pairs.append((a, b, value))
    counts = [(k, len(pairs)) for k, pairs in by_index.items() if pairs]
    require(counts == [(1, 47), (2, 21), (3, 3), (4, 1)], "initial powers")
    require(by_index[3] == [(1, -9, 8), (1, -1, 64), (1, 63, 512)], "third index")
    require(by_index[4] == [(1, -15, 64)], "fourth index")
    return counts


def check_digit_windows():
    # e lies strictly between S_j and S_j + 1/(j*j!) for j >= 2.
    fac = total = 1
    for j in range(1, 221):
        fac *= j
        total = j * total + 1
    counts = []
    for base in (2, 3):
        digits = 300
        scale = base ** digits
        prefix = scale * total // fac
        upper = (scale * (j * total + 1) - 1) // (j * fac)
        require(prefix == upper, "ambiguous digit prefix")
        data = []
        for _ in range(digits):
            prefix, digit = divmod(prefix, base)
            data.append(digit)
        data.reverse()
        require(prefix == 2, "integer part")
        failures = []
        for n in range(1, digits // 2 + 1):
            if len(set(data[n:2 * n])) == 1:
                failures.append(n)
        counts.append((base, digits // 2, failures))
    return counts


def main():
    audit_source()
    den, num = columns(500)
    inspect_columns(den, num)
    counts = check_ratio_differences(den)
    visited, zeros, high, witnesses, digest, powers = grid(den)
    require(all(gcd(d, 6) == 1 for d in den), "smooth-denominator domain")
    root = lift_even_form(73, 1, 96)
    for k in range(1, 501):
        require(form_residue(73, 1, k, 17) == (73 * den[k] + den[k - 1]) % (1 << 17), "tail cutoff")
    rows = [
        "W1-E exact finite certificate",
        "factorial and recurrence columns 0..500; ternary valuations 1..500 (difference from 2)",
        f"ratio difference pairs: dyadic even {counts['even']}, dyadic odd {counts['odd']}, ternary {counts['ternary']}",
        f"odd roots for D[k]+63D[k-1] mod 2^11, represented mod 2^7: {check_odd_lifts(den)}",
        f"signed coefficient grid: {visited} entries, {zeros} zeros, maximum v2 {high}: {witnesses}",
        f"valuation grid SHA-256 (lexicographic a,b,k; Z for zero): {digest}",
        f"absolute powers for positive a and |ab| in (3,5,7): {powers}",
        "9D[k]+D[k-1] powers for 1..500: [(2, 6)] (index, exponent)",
        f"even root for 73D[k]+D[k-1] mod 2^96, represented mod 2^94: {root}",
        f"odd-prime congruences at reflected indices 2 and -2: {reflected_prime_checks(den)}",
        f"primitive form and index classes for products 9..73: {signed_product_cover(den)}; sole survivor (73,1), k even, N=9 mod 5544; only k=2 through 500",
        f"absolute powers for a positive, |ab| <= 73, 1 <= k <= 20 (index, count): {initial_powers(den)}",
        f"constant windows (base, number tested, failing shifts): {check_digit_windows()}",
        "AST: zero true divisions, asserts and inexact literals",
    ]
    sys.stdout.buffer.write(("\n".join(rows) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
