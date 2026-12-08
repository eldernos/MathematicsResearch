"""Finite checks for the mixed ternary block tests at e. Standard library only."""

import ast
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def audit():
    tree = ast.parse(Path(__file__).read_bytes())
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(tree):
        check(not isinstance(node, (ast.Assert, ast.Div)), type(node).__name__)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact literal")
        if isinstance(node, ast.Name):
            check(node.id not in banned, "inexact name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in banned, "inexact attribute")


def value(word):
    result = 0
    for digit in word:
        result = 3 * result + digit
    return result


def center(word):
    return Fraction(value(word), 3 ** len(word) - 1)


def states(modulus):
    # Recurrence period includes the coefficient as well as both state entries.
    d, prev = 1, -1 % modulus
    for k in range(2 * modulus):
        yield k, d, prev
        d, prev = ((4 * k + 2) * d + prev) % modulus, d
    check((d, prev) == (1, -1 % modulus), ("cycle", modulus))


def shadow_orbits(s):
    modulus = 2 * s * s
    unseen = set(range(modulus))
    bad = set()
    max_wait = 0
    while unseen:
        start = min(unseen)
        i = start
        orbit = []
        while i in unseen:
            unseen.remove(i)
            digit, residue = divmod(3 * i, modulus)
            orbit.append((i, digit))
            i = residue
        check(i == start, ("orbit", s, start))
        if len({d for _, d in orbit}) < 3:
            bad.update(a for a, _ in orbit)
        else:
            # Every phase enters every first-digit cylinder within max_wait digits.
            digits = [d for _, d in orbit]
            double = digits * 2
            next_at = [len(double)] * 3
            for j in reversed(range(len(double))):
                next_at[double[j]] = j
                if j < len(digits):
                    max_wait = max(max_wait, max(next_at) - j + 1)
    return bad, max_wait


def shadow_tests():
    windows = ((4, 6), (8, 11), (5, 7), (10, 10), (16, 14), (20, 11),
               (40, 12), (80, 21), (13, 9), (26, 16))
    for s, expected in windows:
        bad, wait = shadow_orbits(s)
        check(wait == expected, ("full-alphabet window", s))
        if s in (4, 8, 16):
            check(all(i % 2 == 0 for i in bad), ("two", s))
        elif s % 5 == 0:
            check(all(i % 5 == 0 for i in bad), ("five", s))
        else:
            check(all(i % 13 == 0 for i in bad), ("thirteen", s))
        if s == 26:
            check({i for i in bad if i % 2} == {169*j for j in (1, 3, 5, 7)}, "odd shadows")
        print(f"shadow s={s} residues={2*s*s} deficient={len(bad)} full-orbit window={wait}")
    for p, zeros in ((5, set()), (13, {4, 8})):
        check({k % p for k, d, _ in states(p) if d == 0} == zeros, ("units", p))


@cache
def rational_alphabet_grid(den, alphabet):
    """Closed ternary cylinders, including both expansions at interior endpoints."""
    allowed = []
    for num in range(den + 1):
        if num == den:
            if 2 in alphabet:
                allowed.append(num)
            continue
        i = num
        seen = set()
        while i not in seen:
            seen.add(i)
            digit, i = divmod(3 * i, den)
            if i == 0:
                if ((digit in alphabet and 0 in alphabet)
                        or (digit > 0 and digit - 1 in alphabet and 2 in alphabet)):
                    allowed.append(num)
                break
            if digit not in alphabet:
                break
        else:
            allowed.append(num)
    return tuple(allowed)


def signed_rows(P):
    if P == 0:
        return
    magnitude = abs(P)
    for small in range(1, isqrt(magnitude) + 1):
        if magnitude % small:
            continue
        for a in sorted({small, magnitude // small}):
            for parity, sign in enumerate((-1, 1)):
                b = sign * P // a
                if (a - b) % 2 == 0 and gcd(a, b) in (1, 2) and a * b % 3:
                    yield a, b, parity


def root_table(modulus):
    rows = defaultdict(list)
    for k, d, prev in states(modulus):
        ratio = d * pow(prev, -1, modulus) % modulus
        rows[k % 2, ratio].append((k, pow(d, -1, modulus)))
    return rows


@cache
def modular_mask(s, a, b, parity, modulus, period):
    image = {(a*d + b*prev) % modulus for k, d, prev in states(modulus)
             if k % 2 == parity}
    powers = [1]
    while powers[-1] * 3 % modulus != 1:
        powers.append(powers[-1] * 3 % modulus)
        check(len(powers) <= modulus, "power cycle")
    order = len(powers)
    check(period % order == 0, ("exponent period", modulus, order))
    bits = sum(1 << j for j, v in enumerate(powers) if 2*s*v % modulus in image)
    return bits * (((1 << period) - 1) // ((1 << order) - 1))


MODULI = (16, 5, 7, 13, 19, 37, 17, 41, 73)
PERIOD = 720


@cache
def exponent_mask(s, a, b, parity):
    mask = (1 << PERIOD) - 1
    for modulus in MODULI:
        mask &= modular_mask(s, a, b, parity, modulus, PERIOD)
        if not mask:
            break
    return mask


def integral_anchors():
    # Ratios at negative indices use D[-j-1] = -D[j].
    ds = [1, 1]
    for k in range(1, 7):
        ds.append((4*k+2)*ds[-1]+ds[-2])
    d = {j: v for j, v in enumerate(ds)}
    d.update({-j-1: -v for j, v in enumerate(ds)})
    return {(Fraction(d[j], d[j-1]), j % 3) for j in d if j-1 in d}


def floor_search(s, limit, coprime=False):
    anchors = integral_anchors()
    period = 97920
    candidates = [32, 64, 128, 256, 512, 25, 49, 121, 169]
    candidates.extend(p for p in range(5, 1500, 2)
                      if all(p % j for j in range(2, isqrt(p)+1)))
    moduli = tuple(m for m in candidates if pow(3, period, m) == 1)
    for magnitude in range(1, limit+1):
        for P in (-magnitude, magnitude):
            for a in range(1, magnitude+1):
                if magnitude % a:
                    continue
                for parity, sign in enumerate((-1, 1)):
                    b = sign*P // a
                    if (a-b) % 2:
                        continue
                    common = gcd(a, b)
                    if coprime and gcd(common, s) != 1:
                        continue
                    u, v = a // common, b // common
                    if u*v % 3 == 0:
                        continue
                    ratio = Fraction(-v, u)
                    classes = (0,) if (u-v) % 3 == 0 else (1, 2)
                    if all((ratio, i) in anchors for i in classes):
                        continue
                    initial = exponent_mask(s, a, b, parity)
                    if initial:
                        mask = initial * (((1 << period)-1) // ((1 << PERIOD)-1))
                        for m in moduli:
                            mask &= modular_mask(s, a, b, parity, m, period)
                            if not mask:
                                break
                        if mask:
                            return P, a, b, parity
    return None


@cache
def denominator(k, modulus):
    if k < 0:
        return -denominator(-1-k, modulus) % modulus
    total = term = factorial = 1
    for j in range(1, k+1):
        factorial = factorial*j % modulus
        if factorial == 0:
            break
        term = term * (k-j+1) * (k+j) // j
        total += -term if j % 2 else term
    return (-total if k % 2 else total) % modulus


def lift_prefix(k, a, b, s, c, modulus, alphabet, depth, stop):
    roots = [k]
    while roots and depth < stop:
        old = modulus
        modulus *= 3
        depth += 1
        inv_s = pow(s, -1, modulus)
        lifted = []
        for base in roots:
            for shift in range(3):
                index = base + 2*old*shift
                d = denominator(index, modulus)
                if (a*d + b*denominator(index-1, modulus)) % modulus:
                    continue
                p = (1-2*(index % 2))*b*pow(d, -1, modulus)
                prefix = (p-c)*inv_s % modulus
                if prefix // old in alphabet:
                    lifted.append(index)
        roots = lifted
    return roots


def period_three_sieve(deficit, depth, stop):
    modulus = 3 ** depth
    left = root_table(modulus)
    anchors = integral_anchors()
    exp_phases = [sum(1 << j for j in range(i, PERIOD, 3)) for i in range(3)]
    counts = [0, 0, 0, 0, 0]
    survivors = set()
    for alphabet in ((0, 1), (0, 2), (1, 2)):
        suffixes = {value(w) for w in product(alphabet, repeat=depth)}
        for word in product(alphabet, repeat=3):
            if len(set(word)) == 1:
                continue
            y = center(word)
            s, c = y.denominator, y.numerator
            small_den = 2*s*s
            grid = {value(w)*small_den + z for w in product(alphabet, repeat=deficit)
                    for z in rational_alphabet_grid(small_den, alphabet)}
            inverse = pow(s, -1, modulus)
            for h in range(3):
                tail = center(word[h:] + word[:h])
                shift = 2*s*3**deficit*tail.numerator
                phase_mask = exp_phases[(h + deficit) % 3]
                for t in sorted(grid):
                    P = t - shift
                    for a, b, parity in signed_rows(P):
                        counts[0] += 1
                        if s % 2 == 0 and a % 2 == 0:
                            continue
                        if not exponent_mask(s, a, b, parity) & phase_mask:
                            continue
                        counts[1] += 1
                        target = -b * pow(a, -1, modulus) % modulus
                        for k, inv_d in left[parity, target]:
                            p = (1 - 2*parity) * b * inv_d
                            prefix = (p-c)*inverse % modulus
                            if prefix not in suffixes or prefix % 3 == word[-1]:
                                continue
                            counts[2] += 1
                            if (Fraction(-b, a), k % 3) in anchors:
                                continue
                            counts[3] += 1
                            for lifted in lift_prefix(k, a, b, s, c, modulus, alphabet, depth, stop):
                                counts[4] += 1
                                survivors.add((word, h, P, a, b, parity, lifted))
    print(f"period-three d={deficit} depth={depth}/{stop} rows/modular/left/nonanchor/final={counts}")
    return counts, survivors


def independent_checks():
    for m in (27, 81, 243):
        for k, d, prev in states(m):
            check(d == denominator(k, m) and prev == denominator(k-1, m), "Padé sum")
    for s in (13, 26):
        m = 2*s*s
        for digits in ((0, 1), (0, 2), (1, 2)):
            expanded = {value(w)*m + t for w in product(digits, repeat=2)
                        for t in rational_alphabet_grid(m, digits)}
            check(expanded == set(rational_alphabet_grid(9*m, digits)), "split grid")
    # Direct numerator recurrence at depth four versus roots lifted from depth two.
    mod = 81
    lifted_table = root_table(9)
    for a, b, odd in ((1, 13, 1), (2, -4, 0), (13, 5, 1), (1, -7, 0)):
        for c, s, digits in ((1, 13, (0, 1)), (7, 26, (1, 2)), (2, 13, (0, 2))):
            eligible = {value(w) for w in product(digits, repeat=4)}
            direct = set()
            es, eprev = 1, 1
            for k, d, prev in states(2*mod):
                if k < 2*mod and k % 2 == odd and (a*d+b*prev) % (2*mod) == 0:
                    p = ((a*es+b*eprev) % (2*mod)) // 2
                    if ((p-c)*pow(s, -1, mod)) % mod in eligible:
                        direct.add(k)
                es, eprev = ((4*k+2)*es+eprev) % (2*mod), es
            lifted = set()
            for k, inv_d in lifted_table[odd, -b*pow(a, -1, 9) % 9]:
                p = (1-2*odd)*b*inv_d
                if (p-c)*pow(s, -1, 9) % 9 in {value(w) for w in product(digits, repeat=2)}:
                    lifted.update(lift_prefix(k, a, b, s, c, 9, digits, 2, 4))
            check(lifted == direct, ("direct numerator", a, b, c, s))


def actual_prefix():
    places = 512
    scale = 3**places
    head = fact = 1
    for j in range(1, 151):
        head, fact = j*head+1, j*fact
    code = scale*head // fact
    check(code == scale*(150*head+1) // (150*fact), "factorial tail")
    # Consecutive Padé approximants independently enclose the same base-3 cell.
    d, prev, num, last_num = 1, -1, 1, 1
    for j in range(151):
        d, prev = (4*j+2)*d+prev, d
        num, last_num = (4*j+2)*num+last_num, num
    check(scale*num // d == code == scale*last_num // prev, "Padé enclosure")
    digits = [0]*places
    for j in reversed(range(places)):
        code, digits[j] = divmod(code, 3)
    check(code == 2, "integer part")
    peaks = []
    for period in (2, 3, 4):
        peak = 0
        for n in range(256):
            w = digits[n:n+period]
            if any(w == w[:h]*(period // h) for h in range(1, period) if period % h == 0):
                continue
            h = period
            while n+h < places and digits[n+h] == w[h % period]:
                h += 1
            check(n+h < places, "censored prefix")
            peak = max(peak, h)
        peaks.append(peak)
    print(f"actual e: 512 certified ternary digits; first 256 shifts, primitive periods 2/3/4 maxima={peaks}")
    return peaks


def controls():
    # Sharp Phase 55 bound on the grid, including its equality case.
    worst = None
    for a in range(10):
        before, after = Fraction(a, 9), Fraction(a+9, 18)
        err = max(abs(before-Fraction(1, 3)), abs(after-Fraction(1, 3)))
        worst = err if worst is None else min(worst, err)
    check(worst == Fraction(2, 9), "constant-block baseline")
    for u, v in ((0, 1), (0, 2), (1, 2)):
        flags = []
        for j in range(1, 1025):
            flags.extend((v, u) if j & (j-1) == 0 else (u, v))
        check(all(len(set(flags[i:i+3])) >= 2 for i in range(len(flags)-2)), "max run")
        for j in (8, 16, 32, 64, 128, 256):
            n = 2*j
            check(flags[n:n+n-2] == [u, v]*(j-1), "critical alternating block")
            check(flags[n-1] == u and flags[2*n-2:2*n+2] == [v, u, u, v], "actual cuts")
            check(value(flags[n:2*n])-value([u,v]*j) == 2*(v-u), "integer correction")
            check(flags[2*n:3*n] == [u,v]*j, "post-interruption phase")
        for j in range(5, 11):
            n = 3**j
            h = n-2*j
            check(3**(n-h) == n*n and (3*n-n-h) % 2 == 1, "sparse control")
        marker = (u,u,v,v,u,v)
        for lag in range(1, 5):
            check(marker[:-lag] != marker[lag:], ("marker", lag))
        blocks = (marker + (u,v,u,v), marker + (v,u,u,v))
        for first, second in product(blocks, repeat=2):
            joined = first + second
            check(all(len(set(joined[i:i+3])) >= 2 for i in range(len(joined)-2)), "marker run")
    check(center((2, 1)) == Fraction(7, 8) and center((1, 2)) == Fraction(5, 8), "cycle")
    for s, bound in ((4, 3), (8, 4)):
        check(3**bound <= 2*s*s < 3**(bound+1), "post-interruption bound")
    print("controls: 2/9; power-of-two flips; 3^j sparse gaps; 7/8 cycle; aperiodic marker")


if __name__ == "__main__":
    audit()
    independent_checks()
    controls()
    shadow_tests()
    for cofactor, expected in ((4, 7), (8, 7), (13, 8), (26, 32)):
        first = floor_search(cofactor, expected)
        check(first is not None and abs(first[0]) == expected, ("floor", cofactor))
        print("first modular floor candidate", cofactor, first)
    first = floor_search(26, 53, coprime=True)
    check(first == (-53, 1, -53, 1), "coprime floor")
    print("coprime modular floor candidate", 26, first)
    counts, remaining = period_three_sieve(6, 9, 36)
    check(counts == [187248, 13761, 506, 506, 0] and not remaining, "period-three cap")
    check(actual_prefix() == [5, 7, 8], "actual finite maxima")
