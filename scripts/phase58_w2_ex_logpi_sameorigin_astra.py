"""Exact Phase 58 B/D exchange. A start n is a zero-based radix shift."""

import ast
import sys
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("forbidden operator")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("inexact literal")
        if getattr(node, "id", "") in ("float", "complex") or getattr(node, "attr", "") in ("float", "complex"):
            raise ValueError("inexact cast")


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def rounded(x):
    return floor(x + F(1, 2))


def exact_int(x):
    check(x.denominator == 1, "expected integer")
    return x.numerator


def prefix_range(interval, scale):
    # Image of the OPEN enclosure under floor(scale*x), both endpoints exact.
    lo, hi = interval
    check(lo < hi and scale > 0, "empty input interval")
    return floor(scale * lo), ceil(scale * hi) - 1


def word(interval, scale):
    first, last = prefix_range(interval, scale)
    check(first == last, "undecided word")
    return first


def signed_class(interval, slope):
    lo, hi = (slope * x for x in interval)
    k = rounded(lo)
    check(rounded(hi) == k, "antipode")
    lo, hi = lo - k, hi - k
    for cut in (F(-1, 4), F(0), F(1, 4)):
        check(not lo <= cut <= hi, "unresolved threshold")
    return int(lo > F(1, 4)) - int(hi < F(-1, 4)), min(abs(lo), abs(hi))


def signed_millionth(interval, slope):
    k = rounded(slope * interval[0])
    check(k == rounded(slope * interval[1]), "signed pin at antipode")
    return word(tuple(slope*x - k for x in interval), 10**6)


def primes(limit):
    return [p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def grid(n):
    g = lcm(*range(1, n + 1))
    for p in (2, 3, 5, 7):
        while g % p == 0:
            g //= p
    return g


def check_word_geometry():
    # Each cylinder is half-open. Enumerate it directly, including negative origins.
    for base in (4, 16):
        scale = base**2
        for u in range(-7, 8):
            for width in (1, 3, 4, 5, 9, 23):
                interval = F(u, 4 * scale), F(u + width, 4 * scale)
                first, last = prefix_range(interval, scale)
                direct = [k for k in range(-4, 9)
                          if max(F(k, scale), interval[0]) < min(F(k + 1, scale), interval[1])]
                check(direct == list(range(first, last + 1)), "open cylinder endpoints")
    base, length, index = 16, 12, 3
    boundary = F(0x2345, base**(index + 1))
    eps = F(1, 4 * base**length)
    left, right = prefix_range((boundary - eps, boundary + eps), base**length)
    low_word, high_word = format(left, "012x"), format(right, "012x")
    check((low_word, high_word) == ("2344ffffffff", "234500000000"), "long carry")
    for pivot in range(15):
        k = (pivot+1)*base**8-1
        for hits in (range(4, 8), range(8, 12), range(4, 12)):
            a, b = (format(w, "09x") for w in (k, k+1))
            flags = [int(int(x, 16) in hits) - int(int(y, 16) in hits) for x, y in zip(a, b)]
            check(sum(abs(f) for f in flags) <= 1, "carry changes at most one threshold flag")
    for n in range(index + 1, length):
        for delta in (-eps, eps):
            x = base**n * (boundary + delta)
            check(abs(x - rounded(x)) <= base**(n - length) * F(1, 4), "signed carry suffix")
    # Two-sided radius smaller than a cell can meet three words.
    symmetric = F(19, 4 * base), F(25, 4 * base)
    check(prefix_range(symmetric, base) == (4, 6), "radius versus width")
    left, right = F(1, 256), F(1, 240)
    lo, hi = left-F(1, 15360), right+F(1, 15360)
    check(hi-lo < F(1, 256), "fine joint bracket")
    pieces = (lo, left, right, hi)
    joint = [(word((a, b), 256), word((a, b), 240)) for a, b in zip(pieces, pieces[1:])]
    check(joint == [(0, 0), (1, 0), (1, 1)], "shared origin for different multipliers")


def polynomial_interval(numerator, denominator, terms, unit, alternating):
    # Enclose sum (+/-) x^(2j+1)/(2j+1) by outward rounding individual powers.
    x = F(numerator, denominator)
    low, high = floor(unit * x), ceil(unit * x)
    sq_num, sq_den = numerator**2, denominator**2
    lower_sum = upper_sum = 0
    for j in range(terms):
        d = 2*j + 1
        a, b = low // d, -(-high // d)
        if alternating and j % 2:
            lower_sum -= b
            upper_sum -= a
        else:
            lower_sum += a
            upper_sum += b
        low, high = low * sq_num // sq_den, -(-high * sq_num // sq_den)
    return F(lower_sum, unit), F(upper_sum, unit)


def literal_companion(mask, t, logarithm):
    u = mask << (t + 3)
    terms, unit = 2 * ((t + 7) // 4), 1 << (t + 40)
    if logarithm:
        nodes, factor = ((u, 3*u + 1),), 2
    else:
        nodes, factor = ((u, 2*u + 1), (u*u, 3*u*u + 3*u + 1)), 4
    pieces = [polynomial_interval(a, b, terms, unit, not logarithm) for a, b in nodes]
    head = tuple(factor * sum(row[k] for row in pieces) for k in (0, 1))
    return head, (head[0], head[1] + F(1, 1 << t))


def bbp(k):
    return F(4, 8*k + 1) - F(2, 8*k + 4) - F(1, 8*k + 5) - F(1, 8*k + 6)


def pi_certificate():
    N, t, K = 128, 544, 160
    ps = primes(4*N)
    heads, denoms = [], []
    H, E = F(0), 1
    for k in range(352):
        c = bbp(k)
        H, E = 16*H + c, lcm(E, c.denominator)
        heads.append(H)
        denoms.append(E)
    bbp_lo = H * F(1, 16**(len(heads) - 1))
    native = bbp_lo, bbp_lo + F(4, 15 * 16**(len(heads) - 1))
    head, anchor = literal_companion(denoms[N - 1], t, False)
    check(head[1] < native[0] < native[1] < head[0] + F(1, 1 << t), "literal GF-509 error")
    check(word(anchor, 16**N) == word(native, 16**N), "hex word from both formulas")
    coarse = F(1, 16**(N-2))
    coarse_counts = []
    for scale in (16**N, 15*16**(N-1)):
        first = floor(scale * head[0])
        last = floor(scale * (head[0]+coarse))
        check(first < scale*head[0] <= scale*head[1] < first+1
              and last < scale*(head[0]+coarse) <= scale*(head[1]+coarse) < last+1,
              "coarse endpoints strictly inside their cells")
        coarse_counts.append(last-first+1)
    check(coarse_counts == [257, 241], "coarse GF-509 word counts")
    sparse = 3 + sum(F(1, 16**(1 << j)) for j in range(9))
    sparse_tail = F(2, 16**512)
    # Append the sparse fractional expansion after K literal digits.
    prefix = word(native, 16**K)
    delayed = tuple(F(prefix + x - 3, 16**K) for x in (sparse, sparse + sparse_tail))
    check(head[1] < delayed[0] < delayed[1] < head[0] + F(1, 1 << t), "delayed literal anchor")
    check(delayed[1] < native[0] or native[1] < delayed[0], "delayed target distinct")
    totals = [0, 0]
    band_counts = [0, 0]
    pairs = poles = 0
    norm = full_norm = F(0)
    for h in (1, 3, 9):
        multiplier = 16**h - 1
        scale = multiplier * 16**(N-h)
        encoding = word(anchor, scale)
        check(encoding == word(native, scale) == word(delayed, scale), "one coherent lag word")
        for n in range(N-h):
            slope = multiplier * 16**n
            code, bound = signed_class(anchor, slope)
            check(signed_class(native, slope)[0] == code, "native signed displacement")
            digit = (encoding >> (4*(N-h-1-n))) % 16
            check(code == int(4 <= digit < 8) - int(8 <= digit < 12), "signed digit encoding")
            if h != 1:
                continue
            full_norm += bound
            if code:
                totals[int(code > 0)] += 1
            band = [p for p in ps if n >= 6 and 3*(n+1) < p <= 4*n]
            if band:
                pairs += 1
                poles += len(band)
                norm += bound
                if code:
                    band_counts[int(code > 0)] += 1
    check((pairs, poles, band_counts) == (120, 1314, [33, 32]), "Track D counts")
    frac = floor(100000 * norm * F(1, N))
    check(frac == 24092, "prime-bearing lag mean")
    # Both literal signed comparisons hold for copied heads of the delayed control.
    # The original immediate-splice control uses a nonzero adjustment at every tested row.
    vetoes = 0
    offsets = []
    for a, b in ((24, 36), (36, 54)):
        g = prod(p for p in ps if b < p <= 3*a)
        fac = g*16**a
        z = rounded(fac * (sparse - native[1]))
        check(z == rounded(fac * (sparse + sparse_tail - native[0])), "sparse entry rounding")
        check(denoms[a-1] % g == 0 and z % g != 0, "nontrivial old grid")
        for n in range(a, b):
            shift = F(16**(n-a) * z, g)
            check(shift.denominator > 1 and gcd(shift.denominator, 16) == 1, "literal veto")
            left = heads[n] + shift - 16**n * head[1]
            right = heads[n] + shift - 16**n * head[0]
            check(right < heads[n] - 16**n * head[1] or heads[n] - 16**n * head[0] < left,
                  "unwrapped comparisons disjoint")
            offsets.append(shift)
            vetoes += 1
    lag_vetoes = sum((v-u).denominator != 1 for u, v in zip(offsets, offsets[1:]))
    check(lag_vetoes == 29, "signed lag residuals including the splice boundary")
    # The delayed origin copies all 128 native coefficients at the tested prefix.
    # Reconstruct its first two later splices and the actual coefficient lcm at every row.
    previous = F(0)
    adjusted_lcm = 1
    changes = []
    later_ps = primes(4*256)
    for n in range(256):
        if n in (128, 176):
            a, b = n, (176 if n == 128 else 3*n//2)
            g = prod(p for p in later_ps if b < p <= 3*a)
            fac = g*16**a
            lift = rounded(fac*(delayed[0]-native[1]))
            check(lift == rounded(fac*(delayed[1]-native[0])), "delayed splice lift")
            v = F(lift, g)
        else:
            v = 16*previous
        adjustment = v - 16*previous
        if adjustment:
            changes.append(n)
        c = bbp(n) + adjustment
        adjusted_lcm = lcm(adjusted_lcm, c.denominator)
        check(adjusted_lcm == denoms[n], f"delayed coefficient lcm at {n}")
        check(c > 0, f"delayed coefficient positivity at {n}")
        if n < N:
            check(v == 0, "copied literal head, same signed difference at fixed F")
            check(0 < 16**n*delayed[0] - heads[n]
                  and 16**n*delayed[1] - heads[n] < F(1, 15*(n+1)**2),
                  "delayed origin passes native signed tail bounds")
        else:
            check(all(adjustment.denominator % p for p in later_ps if p > 3*n),
                  "correction integral at every future single-slot prime")
        previous = v
    check(changes == [128, 176], "delayed changes only at actual entries")
    print("pi N=128 lag1 all(-,+)", *totals, "band pairs/poles", pairs, poles,
          "band(-,+)", *band_counts, "mean floor x100000 band/all", frac, floor(100000*full_norm*F(1, N)))
    print("pi literal and delayed K=160: identical hex word and lag words h=1,3,9;",
          "original splice fixed-head/lag vetoes", vetoes, lag_vetoes)
    print("pi delayed changed slots through 255", *changes, "coarse word counts", *coarse_counts,
          "35->36 signed floor x1000000", signed_millionth(native, 15*16**35))


def oddpart(n):
    return n // (n & -n)


def filtered_slots(limit):
    core = set()
    m = 3
    while m <= limit:
        core.add(m)
        m *= 3
    return core, {m for m in range(1, limit + 1) if m not in core and oddpart(m) not in (5, 7)}


def finite_tail(i, stop):
    return sum(F(1, k << (k - i)) for k in range(i+1, stop+1))


def ray_head(i, effective):
    return sum(F(1 << i, k << k) for k in range(1, i+1)
               if oddpart(k) in (5, 7) and k + ((k & -k).bit_length()-1 if effective else 0) <= i)


def log_certificate():
    q, first, end, depth = 243, 244, 336, 1024
    core, retained = filtered_slots(depth)
    ps = primes(3*q)
    heads, removed, lattices = [F(0)], [F(0)], [1]
    native_sum = F(0)
    for m in range(1, depth+1):
        native_sum += F(1, m << m)
        if m <= end:
            term = F(1, m)
            heads.append(2*heads[-1] + (term if m in retained else 0))
            removed.append(2*removed[-1] + (term if m not in retained else 0))
            lattices.append(lcm(lattices[-1], m) if m in retained else lattices[-1])
    native = native_sum, native_sum + F(1, (depth + 1) << depth)
    E = lcm(*range(1, end+1))
    _, anchor = literal_companion(oddpart(E), 896, True)
    check(anchor[0] < native[0] < native[1] < anchor[1], "Taylor interval inside fixed log enclosure")
    g = grid((first + 2) // 3)
    fac = g << first
    near = rounded(fac * native[0])
    check(near == rounded(fac * native[1]), "entry rounding")
    fresh = 9 * prod(p for p in ps if p > first)
    z = fresh * ((-near * pow(fresh, -1, g)) % g)
    shift = F(z, fac)
    check(z % g != 0 and first in retained and lattices[first-1] % g == 0, "retained splice")
    adjusted = tuple(x + shift for x in native)
    true_core = sum(F(1, k << k) for k in core)
    tail = native[1] - native[0]
    retained_sum = sum(F(1, k << k) for k in retained)
    filtered = retained_sum, retained_sum + tail
    band_rows = pairs = poles = 0
    control_hits = matches = 0
    for i in range(first, end+1, 2):
        active = [p for p in ps if p > 7 and i < 2*p <= 2*i]
        actual = [p for p in ps if p <= i and sum(k % p == 0 for k in retained if k <= i) == 1]
        check(actual == active, "complete retained single-slot prime list")
        e = lattices[i]
        v = (1 << i)*shift
        check((e % v.denominator, gcd(v.denominator, 6)) == (0, 1), "translated reduced mask")
        for p in active:
            check(v.denominator % p != 0 and exact_int(e*v) % p == 0, "protected pole")
            check(exact_int(e*heads[i]) % p == (e//p)*pow(2, i-p, p) % p, "native pole")
        if i <= 302:
            raw_rays = ray_head(i, False)
            check(raw_rays == ray_head(i, True) and raw_rays.denominator == 1, "simultaneous removal")
            check(e == lcm(*range(1, i+1)) // 3, "reduced lcm")
            seed = (1 << (i.bit_length()-1)) * (q//3)
            check(e // seed == oddpart(lcm(*range(1, i+1))) // q
                  and exact_int(e*v) % seed == 0, "entire dyadic and ternary seed")
            check(heads[i].denominator % 81 == 0 and heads[i].denominator % 243 != 0,
                  "exact 3-part")
            band_rows += len(active)
        label = word((true_core, true_core + tail), 12 << i) % 4
        actual_digit = word((native[0]-true_core-tail, native[1]-true_core), 4 << i) % 4
        control_digit = word((adjusted[0]-true_core-tail, adjusted[1]-true_core), 4 << i) % 4
        if i <= 302:
            matches += actual_digit == label
        control_hits += control_digit == label
    # Use exact retained heads at both rows, and an independent fixed log head to recover
    # the signed unwrapped numerator from the dyadic, ternary, and prime-band seeds.
    counts = [0, 0]
    filtered_counts = [0, 0]
    partials = {i: finite_tail(i, depth) for i in range(first, 303, 2)}
    for i in range(first, 302, 2):
        j = i+2
        e = lattices[j]
        seed = (1 << (j.bit_length()-1)) * (q//3)
        w = 0
        for m in retained:
            if m <= j and (e//m) % seed:
                c = pow(2, j-m, seed) - (pow(2, i-m, seed) if m <= i else 0)
                w = (w + (e//m)*c) % seed
        band = [p for p in ps if p > 7 and j < 2*p and p <= i]
        for p in band:
            residue = (e//p)*3*pow(2, i-p, p) % p
            w += seed * ((residue-w)*pow(seed, -1, p) % p)
            seed *= p
        missing = e//seed
        check(missing*seed == e, "CRT complementary modulus")
        slope = (1 << j) - (1 << i)
        check((missing*slope*shift).denominator == 1, "translated lag retains the entire CRT seed")
        correction = removed[i] - removed[j] + partials[i] - partials[j]
        # Taylor tails beyond the SAME terminal index enter with slope of opposite sign.
        base = correction - F(w, e)
        low = missing * (slope*(anchor[0]-tail) + base)
        high = missing * (slope*anchor[1] + base)
        k = ceil(low)
        check(k == floor(high) and F(w + seed*k, e) == heads[j]-heads[i], "absolute lag recovery")
        code, _ = signed_class(anchor, slope)
        check(code == signed_class(native, slope)[0], "restored logarithm lag")
        if code:
            counts[int(code > 0)] += 1
        code_z, _ = signed_class(filtered, slope)
        if code_z:
            filtered_counts[int(code_z > 0)] += 1
        check(signed_class(adjusted, slope)[0] == 0, "translated total has no separated lag")
        pairs += 1
        poles += len(band)
    all_counts = [0, 0]
    norm = F(0)
    for n in range(168):
        code, bound = signed_class(anchor, 3 * 4**n)
        norm += bound
        check(code == signed_class(native, 3*4**n)[0], "complete log prefix signed pair")
        if code:
            all_counts[int(code > 0)] += 1
    # Across the new 5-ray, use BOTH cuts at their own exponents.
    before, after = 302, 328
    for i in (before, after):
        check(ray_head(i, True) == ray_head(i, False), "separated cut")
    jump = ray_head(after, True) - (1 << (after-before))*ray_head(before, True)
    check(jump == F(4, 5), "unwrapped 5 insertion")
    slope = (1 << after) - (1 << before)
    cross = signed_class(anchor, slope)[0]
    check(cross == signed_class(native, slope)[0] and signed_class(adjusted, slope)[0] == 0,
          "cross-insertion signed pair")
    check((matches, pairs, control_hits) == (6, 29, 0), "removal fixture coverage")
    print("ln2 N=169 lag1 all(-,+)", *all_counts, "W243 pairs/poles", pairs, poles,
          "single-row incidences", band_rows, "X(-,+)", *counts, "Z(-,+)", *filtered_counts)
    print("ln2 W243 matches", matches, "control matches on 47 rows", control_hits,
          "control W243 separated lags 0; i=302->328 signed class", cross, "control 0")
    print("ln2 all mean floor x100000", floor(100000*norm*F(1, 169)),
          "302->328 signed floor x1000000", signed_millionth(native, slope))


def sparse_log_replay():
    # Three entry changes, all at odd retained indices, one fixed target.
    end, depth = 372, 660
    _, retained = filtered_slots(depth)
    ps = primes(end)
    x = sum(F(1, m << m) for m in range(1, depth+1))
    xerr = F(1, (depth+1) << depth)
    sparse = sum(F(1, 4**(1 << j)) for j in range(9))
    sparse_err = F(2, 4**512)
    entry, changed, incidences = 193, 0, 0
    v = F(0)
    e = other_e = 1
    for i in range(1, end+1):
        old = v
        if i == entry:
            a = entry
            entry = 1 + 6*ceil(F(5*a - 4, 24))
            g = grid(a//3)
            fac = g << a
            z = rounded(fac*(sparse-x-xerr))
            check(z == rounded(fac*(sparse+sparse_err-x)), "common sparse lift")
            v = F(z, g)
            check(a in retained and e % g == 0, "entry is old-lcm supported")
        else:
            v = 2*old
        c = F(1, i) if i in retained else F(0)
        adjusted = c + v - 2*old
        changed += adjusted != c
        e, other_e = lcm(e, c.denominator), lcm(other_e, adjusted.denominator)
        check(e == other_e and (c != 0 or adjusted == 0), "preserve lcm and removed slots")
        if i >= 193:
            radius = F(1 << (i-a), 2*g)
            check(max(abs((1 << i)*(sparse-x-xerr)-v), abs((1 << i)*(sparse+sparse_err-x)-v))
                  <= radius, "one target across sparse entries")
            for p in ps:
                if p > 7 and i < 2*p <= 2*i:
                    check(v.denominator % p and (adjusted-c).denominator % p, "preserved p-part")
                    incidences += 1
    check(changed == 3, "sparse entry count")
    print("global log control through", end, "changed coefficients", changed, "protected incidences", incidences)


def main():
    audit(Path(__file__).read_bytes())
    for expression in ("float(1)", "complex(1)", "a.float", "a.complex", "0.1", "1j", "1/2", "assert 1"):
        try:
            audit(expression)
        except ValueError:
            continue
        raise ValueError("negative AST probe accepted")
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    check_word_geometry()
    pi_certificate()
    log_certificate()
    sparse_log_replay()


if __name__ == "__main__":
    main()
