"""Exact finite replay for lagged discrepancy and the two signed pi heads."""

import ast
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def audit():
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        check(not isinstance(node, (ast.Div, ast.Assert)), "division or removable check")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact number")
        if isinstance(node, ast.Name):
            check(node.id not in banned, "inexact constructor")
        if isinstance(node, ast.Attribute):
            check(node.attr not in banned, "inexact attribute")
        if isinstance(node, ast.alias):
            check(node.name not in banned, "inexact import")


def norm(x):
    r = x % 1
    return min(r, 1 - r)


def floor(x):
    return x.numerator // x.denominator


def step(a, b, q):
    r = (b - a) % q
    return min(r, q - r)


@lru_cache(maxsize=16384)
def gap(sorted_points, q):
    """N*q times the discrepancy gap from the extrema of F(t)-t."""
    n = len(sorted_points)
    before = min(i*q - n*t for i, t in enumerate(sorted_points))
    after = max((i+1)*q - n*t for i, t in enumerate(sorted_points))
    return n*q - (after - before)


def arc_controls(points, q):
    """Use both one-sided limits at sample points, including at the seam."""
    n = len(points)
    g = gap(points, q)
    arcs = []
    best = 0
    for start in range(q):
        for length in range(q):
            arc = {u for u in range(q) if (u-start) % q <= length}
            count = sum(u in arc for u in points)
            best = max(best, count*q - n*length)
            arcs.append((arc, count))
    check(g == n*q-best, "closed arc limit v. sorted distribution")
    for left, p in arcs:
        for right, r in arcs:
            d = min(step(a, b, q) for a in left for b in right)
            check(g >= min(q*p, q*r, n*d), "two separated sets")


def check_geometry():
    q = 4
    words = lags = 0
    seen = set()
    # Half-grid endpoints cover points exactly on a boundary and between endpoints.
    half_arcs = [([int((2*u-start) % (2*q) < length) for u in range(q)], length)
                 for start in range(2*q) for length in range(2*q+1)]
    for n in range(2, 7):
        for word in product(range(q), repeat=n):
            words += 1
            ordered = tuple(sorted(word))
            g = gap(ordered, q)
            if ordered not in seen:
                seen.add(ordered)
                arc_controls(ordered, q)
            sums = [sum(step(word[i], word[i+h], q) for i in range(n-h))
                    for h in range(1, n)]
            lags += len(sums)
            check(max(sums) <= g, "lag bound")
            check(8*q*sum(sums) >= g*g, "all-lag converse")
            for mask, length in half_arcs:
                outside = n - sum(mask[v] for v in word)
                for h, total in enumerate(sums, 1):
                    check(2*total <= (n-h)*length + 2*q*outside,
                          "half-open arc with truncated endpoints")
    print(f"geometry words={words} lags={lags} distinct-multisets={len(seen)}")

    orbits = 0
    for b, m in product((2, 3, 4, 16), range(1, 20)):
        for a in range(m):
            orbit = [a*pow(b, i, m) % m for i in range(10)]
            for n in range(2, 11):
                g = gap(tuple(sorted(orbit[:n])), m)
                for c in (1, 4, 7, 9):
                    scaled = [c*t % m for t in orbit[:n]]
                    cg = gap(tuple(sorted(scaled)), m)
                    check(cg <= c*g, "multiplier normalization")
                    for h in range(1, n):
                        pairs = [step(scaled[i], scaled[i+h], m) for i in range(n-h)]
                        direct = [m*norm(F((b**h-1)*b**i*c*a, m)) for i in range(n-h)]
                        check(pairs == direct and sum(pairs) <= cg, "return to x")
                    orbits += 1
    for n in range(2, 130):
        word = tuple(1 if i % 2 == 0 else 3 for i in range(n))
        g = gap(tuple(sorted(word)), 4)
        check((2*(n-1) == g) == (n % 2 == 1), "base three sharpness")
        if n % 2 == 0:
            # y=8/(16**2-1) and its successor differ by 8/17.
            check(gap(tuple(sorted((8, 128)*(n//2))), 255) == n*120,
                  "hexadecimal sharpness")
    print(f"radix prefixes with multiplier={orbits} sharpness N=2..129")


def native(i):
    s = 8*i
    return F(4, s+1) - F(2, s+4) - F(1, s+5) - F(1, s+6)


def euler(i):
    return F(2, 4*i+1) + F(1, 2*i+1) + F(1, 4*i+3)


def heads(count):
    first, second, den = [], [], []
    h = e = 0
    d = 1
    for i in range(count):
        a = native(i)
        s = 8*i
        check(a == sum(F(w, (s+1)*(s+k)) for w, k in ((6, 4), (4, 5), (5, 6))),
              "signed coefficient")
        h = 16*h + a
        e = 16*e + euler(2*i)
        if i:
            e -= 4*euler(2*i-1)
        d = lcm(d, a.denominator)
        check(d % 2 == 1 and (d*h).denominator == 1, "combined numerator modulus")
        first.append(h)
        second.append(e)
        den.append(d)
    return first, second, den


def pi_bounds():
    # Independent alternating partial sums, then the positive inverse-binomial square.
    depth = 444
    upper = sum(F(euler(k), (-4)**k) for k in range(depth+1))
    lower = upper + F(euler(depth+1), (-4)**(depth+1))
    terms = 440
    square = sum(F(18, k*k*comb(2*k, k)) for k in range(1, terms+1))
    k = terms+1
    square_hi = square + F(24, k*k*comb(2*k, k))
    check(square < upper*upper and lower*lower < square_hi, "independent square overlap")
    return lower, upper, square, square_hi


def modp(r, p):
    return (r.numerator * pow(r.denominator, -1, p)) % p


def check_rows():
    count = 96
    first, second, den = heads(count)
    lo, hi, sql, squ = pi_bounds()
    native_lo = sum(F(native(i), 16**i) for i in range(118))
    native_hi = native_lo + F(5, 16**118)
    check(max(lo, native_lo) < min(hi, native_hi), "independent full linear intervals")
    poles = [(i, 8*i+1) for i in range(1, count)
             if all((8*i+1) % k for k in range(2, isqrt(8*i+1)+1))]
    totals = {h: 0 for h in (1, 5, 11)}
    coarse = dict.fromkeys(totals, 0)
    prime_tests = rows = 0
    for n in range(count):
        k = 16**n
        check(first[n] < k*lo < k*hi < second[n], "signed linear enclosures")
        lift = floor(k*lo)
        check(lift == floor(k*hi), "true integer part")
        z = k*lo-lift
        check((k*k*lo*lo) % 1 == (2*lift*z + z*z) % 1, "square at double shift")
        check((k*lo*lo) % 1 == F(lift*lift+2*lift*z+z*z, k) % 1,
              "square at single shift")
        for multiplier in (k, k*k):
            grid = 16**6*multiplier
            check(floor(grid*sql) == floor(grid*squ) == floor(grid*lo*lo) == floor(grid*hi*hi),
                  "independent absolute square phase")
        increment = 0
        for h in range(1, count-n):
            rows += 1
            b = 16**h
            scale = k*(b-1)
            raw = first[n+h]-first[n]
            alt = second[n+h]-second[n]
            increment = 16*increment + native(n+h)
            check(raw == (b-1)*first[n]+increment, "linked signed head recurrence")
            for q in (11, 23):
                if den[n] % q == 0 and (b-1) % q == 0:
                    modulus = den[n]//q
                    residue = int(den[n]*first[n]) % modulus
                    check((raw-(b-1)*F(residue, den[n])-increment) % 1 == 0,
                          "true head from reduced congruence")
            error = min(F(1, (8*n+9)**2), F(16*h, (8*n+9)**3))
            alt_error = F(euler(2*n+1)-euler(2*n+2*h+1), 4)
            check(raw-error < scale*lo < scale*hi < raw, "native difference enclosure")
            check(alt < scale*lo < scale*hi < alt+alt_error, "alternating difference enclosure")
            if h in totals:
                threshold = F(1, 8)
                coarse[h] += int(norm(raw)-error >= threshold)
                # Refine decisions near the threshold with both full series independently.
                err = scale*(native_hi-native_lo)
                success = norm(scale*native_lo)-err >= threshold
                check(success or norm(scale*native_lo)+err < threshold, "native threshold ambiguous")
                err = scale*(hi-lo)
                check((norm(scale*lo)-err >= threshold) if success
                      else (norm(scale*lo)+err < threshold), "alternate threshold ambiguous")
                totals[h] += int(success)
            grid = 16**6
            check(floor(grid*scale**2*sql) == floor(grid*scale**2*squ)
                  == floor(grid*(scale*lo)**2) == floor(grid*(scale*hi)**2),
                  "six square digits at exact shifts")
            check(scale**2 == 16**(2*n+2*h)-2*16**(2*n+h)+16**(2*n),
                  "square second difference")
            for i, p in poles:
                if i > n or 2*p <= 8*(n+h)+6:
                    continue
                coef = (b-1)*pow(16, n-i, p)
                check(modp(p*raw, p) == 4*coef % p and modp(p*alt, p) == 2*coef % p,
                      "fresh prime residues")
                check(modp(den[n]*first[n], p) == 4*(den[n]//p)*pow(16, n-i, p) % p,
                      "designated numerator residue")
                prime_tests += 1
    check(sum(F(1, (8*i+9)**2) for i in range(count)) < F(1, 40), "uniform sum bound")
    print(f"true signed and square rows={rows} fresh-prime triples={prime_tests}")
    print("N=96 separated by 1/8 " + " ".join(f"h={h}:{v}" for h, v in totals.items()))
    print("native head-only lower counts " + " ".join(f"h={h}:{v}" for h, v in coarse.items()))
    # Actual translates of pi can make all finitely many excursions arbitrarily small.
    for size in (2, 12, 36, 72, 96):
        denom = 16**(2*size)
        translate = -F(floor(denom*lo), denom)
        left, right = lo+translate, hi+translate
        check(0 < left < right < F(1, denom), "cancelling rational origin")
        for n in range(size):
            scale = 16**n
            check(scale*right < F(1, 16**size) and scale*scale*right*right < F(1, denom),
                  "small absolute linear and square phases")
            for h in range(1, size-n):
                lag_scale = scale*(16**h-1)
                moved_lower = second[n+h]-second[n]+lag_scale*translate
                moved_upper = first[n+h]-first[n]+lag_scale*translate
                check(moved_lower < lag_scale*left < lag_scale*right < moved_upper
                      and lag_scale*right < F(1, 16**size), "true translated displacement")
    return first, second, lo, hi


def check_origins():
    cases = 0
    for q in range(1, 42):
        for h in range(1, 13):
            l = 16**h-1
            d = q//gcd(l, q)
            offsets = {F(l*j, q) % 1 for j in range(q)}
            check(offsets == {F(j, d) for j in range(d)}, "cofactor image")
            for z in (F(0), F(1, 2*d), F(-2, 7)):
                check(min(norm(z+t) for t in offsets) == F(norm(d*z), d),
                      "sharp worst completion")
            for n in range(3):
                k = 16**n
                for a in range(q):
                    x, t = F(13, 17), F(a-q, q)
                    s = k*l
                    check((s*(x+t)-s*x) % 1 == (s*t) % 1, "translated linear shift")
                    check((s*(x+t))**2 - (s*x)**2 == s*s*(2*x*t+t*t),
                          "translated square shift")
                    local = F(a, k*q)
                    check((s*local) % 1 in offsets and
                          k*k*q*((x+local)**2-x*x) == 2*a*k*(x+local)-F(a*a, q),
                          "local square lift including label zero")
                    cases += 1
    for m in range(1, 65):
        for j in range(1, 11):
            w = F(j, 11)
            # Squared rational inequalities bracket both possible nearest roots.
            small = min(w, 1-w)
            bound = F(small, 2*m+1)
            check((m+bound)**2 < m*m+w < (m+F(w, 2*m))**2 and
                  (m-F(1-w, m))**2 < m*m-(1-w) < (m-bound)**2,
                  "nearest square branches")
    print(f"rational origins={cases} q=1..41 h=1..12 square branches=640")


def check_sparse(first, second, lo, hi):
    # Choose the native/alternate displacement tubes at actual pi, then put
    # an explicitly bounded infinite sparse perturbation inside all of them.
    digits = 208
    r = F(floor(16**digits*lo), 16**digits)
    upper = r+F(16, 15*16**256)
    check(r < lo < hi < 4 and upper < 4, "sparse origin")
    sql = sum(F(18, k*k*comb(2*k, k)) for k in range(1, 101))
    squ = sql + F(24, 101**2*comb(202, 101))
    check(sql < r*r < upper*upper < squ, "finite independent square tube")
    for n in range(20):
        for h in range(1, 21-n):
            scale = (16**h-1)*16**n
            raw = first[n+h]-first[n]
            error = min(F(1, (8*n+9)**2), F(16*h, (8*n+9)**3))
            alt = second[n+h]-second[n]
            ae = F(euler(2*n+1)-euler(2*n+2*h+1), 4)
            check(max(raw-error, alt) < scale*r < scale*upper < min(raw, alt+ae),
                  "sparse countermodel inside anchored open row tubes")
    for t in range(1, 1025):
        pos = [2**k for k in range(8, 11) if 2**k <= t]
        trunc = r + sum(F(1, 16**k) for k in pos)
        nxt = 2**(8+len(pos))
        cap = trunc + F(16, 15*16**nxt)
        factor = 16**t
        check(floor(factor*trunc) == floor(factor*cap) and
              floor(factor*cap**2)-floor(factor*trunc**2) in (0, 1),
              "actual infinite sparse prefix enclosure")
        c = r.numerator.bit_count()
        cost = (r.numerator*r.numerator).bit_count()+2*len(pos)*c+len(pos)**2
        check(floor(factor*trunc).bit_count() <= c+len(pos) and
              floor(factor*trunc**2).bit_count()+1 <= cost+1, "sparse digit-sum budget")
    for k in range(8, 14):
        p = 2**k
        for h in (1, 5, 11):
            # Just before the spike, earlier terms are integral at both shifts.
            drift = F(16, 15*16**(p+1-h))
            check(F(1, 16)-drift > F(1, 17), "logarithmically many separated rows")
    # A second sparse origin preserves all fresh-prime residues under odd rational
    # head corrections. Enclose the actual corrections before reducing modulo p.
    x0 = sum(F(1, 16**(2**i)) for i in range(2, 10))
    x1 = x0+F(16, 15*16**1024)
    for d in range(64, 32769):
        partial = F(1, 16**4)
        q = partial.denominator
        while q <= 4*d:
            q *= q
            partial += F(1, q)
        check(partial.denominator == q and 4*d < q <= (4*d)**2,
              "sparse reduced approximant height")
        check(partial < x0 < x1 < partial+F(2, q*q), "sparse approximant remainder")
        check(norm(d*x0)-d*(x1-x0) >= F(1, 32*d*d), "sparse irrationality bound")
    corrected = []
    for n in range(96):
        den = 3**(2*n+20)
        left = floor(den*16**n*(x0-hi))
        right = floor(den*16**n*(x1-lo))
        check(left == right, "sparse rational correction belongs to one cell")
        corrected.append(F(left, den))
    tests = 0
    for i in range(1, 96):
        p = 8*i+1
        if any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        for n in range(i, 96):
            for t in range(n+1, 96):
                if 2*p <= 8*t+6:
                    break
                adjust = corrected[t]-corrected[n]
                for heads_, weight in ((first, 4), (second, 2)):
                    row = heads_[t]-heads_[n]+adjust
                    target = weight*(16**(t-n)-1)*pow(16, n-i, p)
                    check(modp(p*row, p) == target % p, "sparse pole survives")
                tests += 1
    print(f"sparse anchored tubes=210 binary prefix bounds=1024 spike lags=18 pole triples={tests}")
    print("sparse irrationality bound denominators=32705")


def main():
    audit()
    check_geometry()
    first, second, lo, hi = check_rows()
    check_origins()
    check_sparse(first, second, lo, hi)
    print("PASS")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
