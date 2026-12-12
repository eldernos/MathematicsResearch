"""Replay the Phase 57 same-row logarithm and hexadecimal cofactor exchange."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys


def check(ok, message):
    if not ok:
        raise ValueError(message)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)):
            raise ValueError("forbidden operation")
        if isinstance(node, ast.Constant) and type(node.value) not in (
            int, str, bytes, bool, type(None)
        ):
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise ValueError("inexact constructor")
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            raise ValueError("inexact attribute")


def check_audit():
    audit(Path(__file__).read_bytes())
    controls = ("float(0)", "complex(2)", "a.float(1)", "0.25", "3j",
                "a / b", "a /= 2", "assert False", "2**-1")
    for source in controls:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("AST accepted a negative control")
    return len(controls)


def floor(x):
    return x.numerator // x.denominator


def nearest(x):
    return floor(x + F(1, 2))


def norm(x):
    return abs(x - nearest(x))


def ceildiv(a, b):
    return -((-a) // b)


def integral(x):
    check(x.denominator == 1, "integer lift")
    return x.numerator


def common_floor(lo, hi):
    value = floor(lo)
    check(lo <= hi and floor(hi) == value, "floor not certified")
    return value


def rough(value):
    for p in (2, 3, 5, 7):
        while value % p == 0:
            value //= p
    return value


def primes(limit):
    return [p for p in range(2, limit + 1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def exact_poly(x, count, alternating=False):
    power = x
    total = F(0)
    for k in range(count):
        term = power * F(1, 2*k + 1)
        total += -term if alternating and k % 2 else term
        power *= x*x
    return total


def poly_box(x, count, bits, alternating):
    """Enclose the finite polynomial by outward dyadic multiplication."""
    scale = 1 << bits
    a, b = x.as_integer_ratio()
    lo, hi = scale*a // b, ceildiv(scale*a, b)
    a2, b2 = a*a, b*b
    x2lo, x2hi = scale*a2 // b2, ceildiv(scale*a2, b2)
    lower = upper = 0
    for k in range(count):
        odd = 2*k + 1
        low_term, high_term = lo // odd, ceildiv(hi, odd)
        if alternating and k % 2:
            lower -= high_term
            upper -= low_term
        else:
            lower += low_term
            upper += high_term
        lo, hi = (lo*x2lo) >> bits, ceildiv(hi*x2hi, scale)
    return F(lower, scale), F(upper, scale)


def d2_box(mask, t, logarithm):
    u = mask << (t + 3)
    count = 2*ceildiv(t + 4, 4)
    if logarithm:
        args, weight = (F(u, 3*u + 1),), 2
    else:
        args, weight = (F(u, 2*u + 1), F(u*u, 3*u*u + 3*u + 1)), 4
    pairs = [poly_box(x, count, t + count.bit_length() + 12, not logarithm)
             for x in args]
    return tuple(weight*sum(pair[j] for pair in pairs) for j in (0, 1))


def history_test():
    history = coefficients = 1
    previous = F(0)
    stages = []
    for k in range(1, 13):
        mask = lcm(*range(1, 3*k + 1))
        u = mask << (k + 3)
        count = 2*ceildiv(k + 4, 4)
        value = 2*exact_poly(F(u, 3*u + 1), count)
        lo, hi = d2_box(mask, k, True)
        check(lo <= value <= hi and gcd(value.denominator, mask) == 1,
              "exact atanh head")
        stages.append((rough(mask), history))
        coefficients = lcm(coefficients, (value-previous).denominator)
        history = lcm(history, value.denominator)
        check(history == coefficients, "all difference denominators")
        for grid, old in stages:
            check(gcd(grid, history) == gcd(grid, old), "old primes reintroduced")
        previous = value
    return len(stages)


def grid_tests():
    cases = lag_cases = 0
    for q in range(1, 14):
        for d in range(1, 10):
            g = gcd(q, d)
            for base in (4, 16):
                for width in (0, 1, 2):
                    initial = [F(j, q) for j in range(q)]
                    errors = []
                    for x in initial:
                        errors.append(min(max(norm(pow(base, s)*(x-F(k, d)))
                                              for s in range(width + 1))
                                          for k in range(d)))
                    for eps in (F(0), F(1, base+2), F(pow(base, width), lcm(q, d))):
                        if eps*(base+1) >= 1:
                            continue
                        limit = eps*F(1, pow(base, width))
                        expected = g*min(q//g, 1 + 2*floor(lcm(q, d)*limit))
                        check(sum(e <= eps for e in errors) == expected, "packet tolerance")
                        cases += 1
            for slopes in ((15,), (4095,), (255, 4095), (12, 18)):
                passed = sum(any(all((m*(F(j, q)-F(k, d))).denominator == 1
                                     for m in slopes) for k in range(d)) for j in range(q))
                check(passed == gcd(q, lcm(d, gcd(*slopes))), "lag-only intersection")
                lag_cases += 1
    return cases, lag_cases


def logarithm_checks():
    last = 728
    core_indices = {3, 9, 27, 81, 243, 729}
    core_origin = sum(F(1, k << k) for k in core_indices)
    core_error = F(1, 1 << 2186)
    log_origin = 2*exact_poly(F(1, 3), 300)
    log_error = F(3, pow(3, 601))
    cores = [F(0)]
    heads = [F(0)]
    lattices = [1]
    for i in range(1, last + 28):
        cores.append(2*cores[-1] + (F(1, i) if i in core_indices else 0))
        heads.append(2*heads[-1] + F(1, i))
        lattices.append(lcm(lattices[-1], i))
    recovered = raw = hits = selected = 0
    true_digits = {}
    for i in range(2, last + 1, 2):
        scale = 1 << i
        y = heads[i] - cores[i]
        e = lattices[i]
        t = 1 << (i.bit_length()-1)
        m = e//t
        numerator = integral(e*y)
        label = floor(3*cores[i+2]) % 4
        current = common_floor(4*scale*(log_origin-core_origin-core_error),
                               4*scale*(log_origin+log_error-core_origin)) % 4
        check(common_floor(12*scale*core_origin, 12*scale*(core_origin+core_error))
              % 4 == label, "literal label")
        future = (heads[i+24] - cores[i+24])*F(1, 1 << 24) - y
        width = F(1, (i+25) << 24)
        check(common_floor(4*(y+future), 4*(y+future+width)) % 4 == current,
              "signed Taylor minus core restoration")
        true_digits[i] = current == label
        active = [k for k in range(max(1, i-i.bit_length()), i+1)
                  if k not in core_indices and ((e//k) << (i-k)) % t]
        seed = sum((e//k) << (i-k) for k in active) % t
        check(seed == numerator % t, "short dyadic seed")
        ell = (m-1).bit_length()
        lo, hi = d2_box(m, i+ell+2, True)
        tail = sum(F(1, (i+k) << k) for k in range(1, ell+3))
        origin = cores[i]+tail
        offset = F(1, 2)-F(seed, t)
        lifted = common_floor(m*(scale*lo-origin)+offset, m*(scale*hi-origin)+offset)
        check(t*lifted+seed == numerator, "unwrapped odd lift")
        if i % 4 != 2 or active != [i]:
            continue
        check(seed == t//2 and offset == 0, "dyadic half")
        z = lifted % m
        v = numerator % m
        j = (t//2-v*pow(m, -1, t)) % t
        midpoint = F(2*z+1, 2*m)
        check(midpoint == F(j*m+v, e) == y % 1, "coupled representatives")
        check(common_floor(4*(midpoint+future), 4*(midpoint+future+width))
              % 4 == current, "odd midpoint signed cell")
        recovered += 1
        if i >= 244:
            selected += 1
            raw += floor(4*midpoint) == label
            hits += current == label
    check((selected, raw, hits) == (57, 14, 13), "inherited full packet")
    controls = []
    for bound, width in ((244, 61), (163, 61), (82, 30)):
        grid = rough(lattices[bound])
        scale = 1 << 244
        nu = common_floor(grid*scale*log_origin+F(1, 2),
                          grid*scale*(log_origin+log_error)+F(1, 2))
        fresh = [p for p in primes(245+2*width) if p >= 243]
        k = 9*prod(fresh)
        shift = F(k*(-nu*pow(k, -1, grid) % grid), grid)
        order = shift.denominator
        u = grid << 11
        head = 2*exact_poly(F(u, 3*u+1), 6)  # F_log(grid,8) at entry.
        check(order > 1 and gcd(grid, (scale*head).denominator) == 1
              and ((scale*head+shift).denominator % order == 0), "exact grid veto")
        check(all((shift*F(1, scale)).numerator % p == 0 for p in fresh),
              "fresh anchors")
        genuine = 0
        for s in range(width+1):
            i = 244+2*s
            new = (1 << (2*s))*shift
            scale_i = 1 << i
            changed = common_floor(4*(scale_i*(log_origin-core_origin-core_error)+new),
                                   4*(scale_i*(log_origin+log_error-core_origin)+new))
            check(changed % 4 != floor(3*cores[i+2]) % 4, "translated hit")
            genuine += true_digits[i]
        controls.append((width+1, genuine, order))
    return recovered, selected, raw, hits, controls


def bbp(k):
    return F(4, 8*k+1) - F(2, 8*k+4) - F(1, 8*k+5) - F(1, 8*k+6)


def prime_witness(p):
    if p % 8 == 1:
        return (p-1)//8, 4
    if p % 8 == 5:
        return (p-5)//8, -1
    return (p-3)//4, -pow(2, -1, p)


def rounded_bbp(n, q, fraction, coeff):
    ell = (q-1).bit_length()
    length = ceildiv(ell, 4)
    coeff.extend(bbp(i) for i in range(len(coeff), n+length+1))
    lo, hi = d2_box(q, 4*n+ell+2, False)
    future = sum(coeff[n+k]*F(1, 1 << (4*k)) for k in range(1, length+1))
    offset = -q*future-fraction+F(1, 2)
    return common_floor(q*(1 << (4*n))*lo+offset, q*(1 << (4*n))*hi+offset)


def pi_checks():
    count = 192
    all_primes = primes(4*count)
    coeff = [bbp(k) for k in range(2*count + 40)]
    heads = []
    lattices = []
    centers = []
    witnesses = fixed = nonempty = 0
    e, head = 1, F(0)
    for n in range(count):
        e = lcm(e, coeff[n].denominator)
        head = 16*head + coeff[n]
        heads.append(head)
        lattices.append(e)
        b = integral(e*head)
        check(e % 2 and (b-integral(e*coeff[n])) % 16 == 0, "terminal hex residue")
        for p in (3, 5):
            if n >= 5:
                check(sum(c.denominator % p == 0 for c in coeff[:n+1]) >= 2,
                      "fixed prime full block")
            r = p*p
            while r <= 8*n+1:
                start = (r-1)//8
                if start <= n <= (r-6)//4:
                    check(e % r == 0 and e % (p*r) != 0, "top depth")
                    check((b*pow(e//r, -1, p) - 4*pow(16, n-start, p)) % p == 0,
                          "single top digit")
                    fixed += 1
                r *= p*p
        band = [p for p in all_primes if n >= 6 and 3*n < p <= 4*n]
        r = prod(band)
        m = e//r
        check(e == m*r and gcd(m, r) == 1, "simple prime band")
        v = b % m
        residues = 0
        for p in band:
            k, weight = prime_witness(p)
            check([i for i in range(n+1) if coeff[i].denominator % p == 0] == [k],
                  "one reduced coefficient")
            residues += (r//p)*(weight*pow(16, n-k, p) % p)
        j = (residues-v*pow(m, -1, r)) % r
        check(j == ((b-v)//m) % r, "band CRT high quotient")
        check(rounded_bbp(n, r, F(v, m), coeff) == (b-v)//m, "literal BBP rounding")
        seed = m*residues % r
        reverse = rounded_bbp(n, m, F(seed, r), coeff)
        check(seed+r*reverse == b, "entire unwrapped numerator from single poles")
        centers.append(F(j, r))
        check(0 <= (head % 1)-centers[-1] < F(1, r), "one-sided midpoint bound")
        witnesses += len(band)
        nonempty += bool(band)
    # Machin's identity follows from tan(4 atan(1/5) - atan(1/239)) = 1.
    terms = 200
    pi_lo = 16*exact_poly(F(1, 5), terms, True)-4*exact_poly(F(1, 239), terms, True)
    pi_hi = pi_lo+F(16, pow(5, 2*terms+1))
    pi_lo -= F(4, pow(239, 2*terms+1))
    grid = rough(lcm(*range(1, 17)))
    nu = common_floor((grid << 64)*pi_lo+F(1, 2), (grid << 64)*pi_hi+F(1, 2))
    modulus = (1 << 16)*81*125
    shift = F(modulus*(-nu*pow(modulus, -1, grid) % grid), grid)
    check(shift.denominator > 1 and grid == 143, "nonzero BBP translate")
    for n in range(16, 41):
        change = integral(lattices[n]*(1 << (4*(n-16)))*shift)
        check(change % modulus == 0 and
              all(change % p == 0 for p in all_primes if 3*n < p <= 4*n),
              "BBP fixed and one-pole observations preserved")
    check(gcd(grid, 15) == 1 and gcd(grid, 4095) == 13, "anchored lag kernels")
    lag_rows = []
    poles = cancelled = 0
    for h in (1, 5, 11):
        literal = center_hits = 0
        for n in range(count-h):
            inc = sum((1 << (4*(h-k)))*coeff[n+k] for k in range(1, h+1))
            lag = ((1 << (4*h))-1)*(heads[n] % 1)+inc
            check((heads[n+h]-heads[n]-lag).denominator == 1, "raw signed lag")
            overlap = [p for p in all_primes if n >= 6 and 3*(n+h) < p <= 4*n]
            survive = [p for p in overlap if pow(16, h, p) != 1]
            check(gcd(lag.denominator, prod(overlap)) == prod(survive),
                  "exact literal lag denominator support")
            if n in (36, 80, 176) and overlap:
                mask = prod(overlap)
                u = mask << 11
                f = 4*(exact_poly(F(u, 2*u+1), 6, True) +
                       exact_poly(F(u*u, 3*u*u+3*u+1), 6, True))
                cross = heads[n+h]-heads[n]-(((1 << (4*h))-1) << (4*n))*f
                check(gcd(cross.denominator, mask) == prod(survive),
                      "exact cross-formula lag support")
            poles += len(survive)
            cancelled += len(overlap)-len(survive)
            # Enclose both signed tails by twelve future increments.
            tails = [sum(coeff[z+k]*F(1, 1 << (4*k)) for k in range(1, 13))
                     for z in (n, n+h)]
            estimate = lag+tails[1]-tails[0]
            width = F(4, 15 << 48)
            slope = ((1 << (4*h))-1) << (4*n)
            actual = slope*pi_lo
            pi_width = slope*(pi_hi-pi_lo)
            check(norm(estimate-actual)+pi_width < width, "two signed tails")
            check(abs(norm(actual)-F(1, 8)) > width+pi_width,
                  "lag threshold boundary")
            literal += norm(estimate) >= F(1, 8)
            center_hits += norm(centers[n+h]-centers[n]) >= F(1, 8)
        lag_rows.append((h, literal, center_hits))
    check(lag_rows[1][1] == 132, "known lag-five sample")
    return nonempty, witnesses, fixed, lag_rows, poles, cancelled


def main():
    controls = check_audit()
    stages = history_test()
    cases, lag_cases = grid_tests()
    recovered, selected, raw, hits, translations = logarithm_checks()
    rows, witnesses, fixed, lag_rows, poles, cancelled = pi_checks()
    lines = [
        f"AST negative controls {controls}; atanh history stages {stages}",
        f"packet tolerance counts {cases}; signed lag-only counts {lag_cases}",
        f"log i=2..728 even: 364 full lifts, {recovered} single-term half-integer floors",
        f"B243 selected/raw hits/restored hits: {selected}/{raw}/{hits}",
        f"B243 (starts, genuine hits, rejected order), translated hits zero: {translations}",
        f"BBP n=0..191: 192 reverse full lifts; nonempty bands {rows}; prime witnesses {witnesses}; top-depth pairs {fixed}",
        "BBP Q=143: 25 translated rows preserve the band and 2/3/5 tests; lag 1/3 kernels 1/13",
        f"BBP overlapping one-pole blocks: {poles} lag poles retained, {cancelled} cancelled",
        f"BBP (lag, genuine >=1/8, band center >=1/8): {lag_rows}",
    ]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
