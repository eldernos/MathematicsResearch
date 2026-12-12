"""Exact replays for the Phase 56 Lambert, logarithm and pi lane."""

import ast
import sys
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path


J6 = F(
    21863272240471455670873874117544079755905004939342266926389344763740915841751604667675481363273163003,
    24835000018849622254085582423536404777861834359538905356233594088598724681988551165754704416434129625,
) - F(35, 32)
CARD = F(440082329556020601, 687428691868783865) + 3
GRID = 1 << 40
LAGS = (1, 5, 11)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(source):
    forbidden = {"float", "complex", "from_float", "__truediv__", "truediv"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert, ast.Pow)):
            raise ValueError("unchecked arithmetic or removable check")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("inexact literal")
        if (getattr(node, "id", None) in forbidden
                or getattr(node, "attr", None) in forbidden
                or isinstance(node, ast.alias) and
                (node.name in forbidden or node.asname in forbidden)):
            raise ValueError("inexact constructor or operation")


def audit_self():
    audit(Path(__file__).read_text(encoding="utf-8"))
    bad = ("0.5", "1j", "float(1)", "complex(1)", "F.from_float(1)",
           "a / b", "assert True", "a ** -1", "from x import float as f")
    for example in bad:
        try:
            audit(example)
        except ValueError:
            continue
        raise ValueError("audit accepted a negative control")


def residue(value, modulus):
    value = F(value)
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def floor(value):
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-value)


def norm(value):
    phase = value % 1
    return min(phase, 1 - phase)


def nearest(value):
    return floor(value + F(1, 2))


def part(modulus, prime):
    result = 1
    while modulus % prime == 0:
        modulus //= prime
        result *= prime
    return result


def crt_phase(value, modulus, primes):
    numerator = value * modulus
    require(numerator.denominator == 1, "head in original normalization")
    numerator = int(numerator)
    blocks = [part(modulus, prime) for prime in primes]
    blocks.append(modulus // prod(blocks))
    restored = 0
    for block in blocks:
        if block > 1:
            cofactor = modulus // block
            restored += cofactor * (numerator * pow(cofactor, -1, block) % block)
    phase = F(restored % modulus, modulus)
    require(phase == value % 1, "restored CRT phase")
    return phase, blocks[-1]


def lambert():
    crossings = [0, 0]
    removed_only = [0, 0]
    bad_pole = 0
    for d_max in (1 << exponent for exponent in range(9)):
        if d_max == 1:
            continue
        stop = 2*d_max
        j = (1 << (d_max // 2)) + 1
        require(pow(2, d_max, j) == 1 and pow(2, d_max // 2, j) == j-1,
                "order at all prime divisors")
        terms = [(1 << d) - 1 for d in range(1, stop)]
        require([d for d, den in enumerate(terms, 1) if gcd(den, j) > 1] == [d_max],
                "unique pole in the full dyadic block")
        require(j % 641 == 0 and j > 641 if d_max == 64 else True,
                "explicit composite Fermat modulus")
        common = lcm(*terms)
        missing = common // j
        require(common % j == 0 and gcd(missing, j) == 1, "split both cofactors")
        weights = [common // denominator for denominator in terms]
        for n in range(d_max, stop):
            a = sum((d * weights[d-1]) << (n % d) for d in range(1, n+1))
            b = sum((pow(d, 3) * weights[d-1]) << (n % d) for d in range(1, n+1))
            coefficient = d_max*d_max
            for power, numerator in ((1, a), (3, b)):
                expected = residue(-F(pow(d_max, power) << (n % d_max), 2), j)
                require(residue(F(numerator, missing), j) == expected, "absolute Lambert residue")
            combined = b - coefficient*a
            disguised = sum(((d*(d*d-coefficient)*weights[d-1]) << (n % d))
                            for d in range(n, 0, -1))
            require(F(7*disguised, 7*common) == F(combined, common), "disguised head")
            require(combined % j == 0, "Lambert pole cancellation")
            wrong = F(combined-a, common)
            require(wrong.denominator % j == 0 and gcd(a, j) == 1, "wrong coefficient retains all J")
            bad_pole += 1
            for slot, shift in enumerate((0, 5)):
                shifted = sum(((d*(d*d-coefficient)*weights[d-1]) << ((n+shift) % d))
                              for d in range(1, n+1))
                shifted_one = sum((d * weights[d-1]) << ((n+shift) % d)
                                  for d in range(1, n+1))
                require(residue(F(shifted_one, missing), j)
                        == residue(-F(d_max << ((n+shift) % d_max), 2), j),
                        "shifted-origin absolute residue")
                require((shifted - (combined << shift)) % common == 0
                        and shifted % j == 0, "shifted-origin carry")
                value = F(shifted // j, missing)
                phase = crt_phase(value, missing, (3, 5, 7, 17))[0]
                removed_only[slot] += phase != 0
                # Positive leftover after subtracting the exact geometric integer.
                tail_low = F(0)
                for k in range(1, 17):
                    d = n+k
                    tail_low += F(d*(d*d-coefficient) << shift,
                                  (1 << k)*((1 << d)-1))
                tail_width = (F(88*pow(n+17, 3) << shift, 27*(1 << (n+32))))
                require(0 < tail_low, "positive Lambert residual")
                quotient = floor(2*(phase+tail_low))
                require(quotient == ceil(2*(phase+tail_low+tail_width))-1,
                        "both tail endpoints certify the same binary floor")
                crossings[slot] += quotient != floor(2*phase)
    print("Lambert N=2..511 origins=0,5 wrong-full-J", bad_pole,
          "noninteger-restorations", tuple(removed_only), "true-binary-floor-crossings", tuple(crossings))


def atanh_log(bits):
    scale = 1 << bits
    lower = 0
    power = 3
    count = 0
    while power <= 4*scale:
        lower += 2*scale // ((2*count+1)*power)
        power *= 9
        count += 1
    return lower, lower + count + 1


def core_interval(bits, limit):
    scale = 1 << bits
    lower = 0
    p = 3
    count = 0
    while p <= limit:
        lower += scale // (p << p)
        count += 1
        p *= 3
    return lower, lower+count+1


def legendre(orders):
    modulus = lcm(*range(1, max(orders)+1))
    result = {}
    d0, d1, a0, a1 = 1, 3, 0, 2*modulus
    for r in range(1, max(orders)):
        d2, rem_d = divmod(3*(2*r+1)*d1-r*d0, r+1)
        a2, rem_a = divmod(3*(2*r+1)*a1-r*a0, r+1)
        require(rem_d == rem_a == 0, "absolute Legendre recurrence")
        if r+1 in orders:
            require((r+1)*(d1*a2-d2*a1) == 2*modulus, "literal Legendre determinant")
            result[r+1] = d2, F(a2, modulus)
        d0, d1, a0, a1 = d1, d2, a1, a2
    return result


def outward(interval, bits):
    return floor(interval[0]*(1 << bits)), ceil(interval[1]*(1 << bits))


def downshift(interval, bits):
    lower, upper = interval
    return lower >> bits, ((upper-1) >> bits)+1


def digit_mask(pair, radix):
    lower, upper = pair
    return {value % radix for value in range(radix*lower // GRID,
                                             (radix*upper-1) // GRID+1)}


def lag_minimum(interval, grid=GRID):
    lower, upper = interval
    distance = (-lower) % grid
    if lower+distance <= upper:
        return 0
    return min(lower % grid, (-upper) % grid)


def diagnostic(heads, snapshots, precise, bits):
    for name, t, r, p, n in (("j6", J6, 242, 127, 126), ("card", CARD, 18, 17, 8)):
        d, numerator = heads[r]
        require(residue(numerator+d*t, 9) == residue(numerator, 9) == 0,
                "adjusted Legendre mod-nine controls")
        require((numerator*F(1, d)+t).denominator == (numerator*F(1, d)).denominator,
                "control keeps its published Legendre denominator")
        pair = []
        tubes = []
        for step in (0, 1):
            order = r+step
            dd, nn = heads[order]
            require(residue(dd, p) != 0 and p <= order < 2*p, "Legendre prime-band hypotheses")
            require(residue(p*nn, p) == residue(F(2*dd, 3), p), "absolute Legendre numerator prime band")
            require(residue(p*nn+p*dd*t, p) != residue(p*nn, p), "absolute prime-to-three veto")
            index = n+step
            e, a, b, tube = snapshots[index]
            tubes.append(tube)
            y = F(a-b, e)
            normalized = F(p*p, 1 << (2*index)) * y
            expected = sum((F(1, k << k) for k in range(1, (2*index)//p+1)), F(0))
            require(residue(normalized, p*p) == residue(p*expected, p*p),
                    "Taylor prime-band numerator, original binary scale")
            pair.append((normalized, e))
        require(residue(pair[0][0]+p*p*t, p) == residue(pair[0][0], p),
                "same control passes the first coarse row")
        require(residue(pair[1][0]+p*p*t, p*p) != residue(pair[1][0], p*p),
                "same control fails the second refined row")
        # Promote the translated phase to a common ambient lattice before testing it.
        first_lattice = lcm(pair[0][1], (t*(1 << (2*n))).denominator, p)
        require(part(first_lattice, p) == p, "one local pole layer")
        three_free = first_lattice//part(first_lattice, 3)
        starts = (three_free, three_free//p)
        common_lo = max(F(tubes[0][0], GRID), F(tubes[1][0], 4*GRID))
        common_hi = min(F(tubes[0][1], GRID), F(tubes[1][1], 4*GRID))
        width = common_hi-common_lo
        require(width > 0, "simultaneous original signed total interval")
        origins_in_widths = tuple(2*floor(width*F(count, 9))+1 for count in starts)
        require((t*(1 << (2*n))*first_lattice).denominator == 1
                and (t*(1 << (2*n))*first_lattice).numerator % p != 0,
                "the refined anchor deletes the control from the common grid")
        start, count = (126, 126) if name == "j6" else (1, 45)
        lower, upper = (F(value, 1 << bits)+t for value in precise)
        histograms = []
        for multiplier in (1, 9):
            factor = multiplier << (2*(start+count))
            word = floor(factor*lower)
            require(word == ceil(factor*upper)-1, "published translated control window")
            histograms.append(tuple(sum((word >> (2*j)) & 3 == digit for j in range(count))
                                    for digit in range(4)))
        require((histograms == [(0, 46, 58, 22), (0, 54, 49, 23)]) if name == "j6"
                else (histograms[0][0] == histograms[0][3] == 0 and min(histograms[1]) > 0),
                "translated control properties")
        print("log control", name, "Taylor starts", (n, n+1), "p", p,
              "ambient origins coarse/refined", starts,
              "same-scale width pieces of 1/(4*grid)", int(width*4*GRID),
              "closed-width origin counts", origins_in_widths,
              "control digit counts", tuple(histograms))


def logarithm():
    levels = tuple(pow(3, m) for m in range(1, 9))
    orders = {r for q in levels for r in (q-1, 2*q)} | {19, 243}
    heads = legendre(orders)
    last = (3*levels[-1]+1)//2
    bits = 2*last+80
    precise = atanh_log(bits)
    core = core_interval(bits, bits)
    snapshots = {}
    e, a, b = 1, 0, 0
    next_power = 3
    q = 0
    results = {}
    for n in range(last):
        i = 2*n
        if n >= 2 and (q == 0 or i >= 3*q):
            q = next(level for level in levels if i < 3*level)
            d0, a0 = heads[q-1]
            d1, a1 = heads[2*q]
            require(d0 % 3 == d1 % 3 == 1 and residue(a0, 9) == residue(a1, 9) == 0,
                    "absolute mod-nine Legendre anchors")
            lower = a1*F(1, d1)
            upper = min(a0*F(1, d0)+F(1, pow(15, q-1)), lower+F(1, pow(15, 2*q)))
            packet = outward((lower, upper), bits)
            require(max(packet[0], precise[0]) < min(packet[1], precise[1]),
                    "independent atanh overlaps the outward Legendre packet")
            results[q] = [0, 0, 0, GRID, [], 0]

        next_e = lcm(e, i+1, i+2)
        a_next = 4*a*(next_e//e)+2*(next_e//(i+1))+next_e//(i+2)
        b_next = 4*b*(next_e//e)
        removed = i+1 == next_power
        if removed:
            b_next += 2*(next_e//next_power)
            next_power *= 3
        require(a_next-b_next == 4*(a-b)*(next_e//e)
                + (0 if removed else 2*(next_e//(i+1)))+next_e//(i+2),
                "literal remainder link")
        if q:
            shift = bits-2*n-40
            x_normal = downshift(precise, shift)
            s_normal = downshift(core, shift)
            v = (a-b) % e
            raw = 4*v//e
            label = (3*b_next//next_e) % 4
            h_floor, h_ceil = a*GRID//e, -(-a*GRID//e)
            g_floor, g_ceil = b*GRID//e, -(-b*GRID//e)
            y_floor, y_ceil = (a-b)*GRID//e, -(-(a-b)*GRID//e)
            taylor_tail = -(-GRID//(i+1))
            stone_tail = -(-GRID//((3*q) << (3*q-i-1)))
            require(h_floor <= x_normal[0] and x_normal[1] <= h_ceil+taylor_tail
                    and g_floor <= s_normal[0] and s_normal[1] <= g_ceil+stone_tail,
                    f"independent outward Taylor and Stoneham residuals at n={n}")
            paired = downshift(packet, shift)
            lo = max(paired[0], h_floor)
            hi = min(paired[1], h_ceil+taylor_tail)
            if n in (8, 9, 126, 127):
                snapshots[n] = (e, a, b, (lo, hi))
            lo_r = max(lo-g_ceil-stone_tail, y_floor)
            hi_r = min(hi-g_floor, y_ceil+taylor_tail)
            require(lo_r <= x_normal[0]-s_normal[1] < x_normal[1]-s_normal[0] <= hi_r,
                    "same original scale for the signed remainder")
            require(digit_mask((3*s_normal[0], 3*s_normal[1]), 4) == {label},
                    "independent Stoneham target digit")
            masks = digit_mask((lo_r, hi_r), 4)
            entry = results[q]
            entry[0] += raw == label
            entry[1] += masks == {label}
            entry[2] = max(entry[2], hi_r-lo_r)
            if masks == {label}:
                left = lo_r % (GRID//4)
                boundary = min(left, lo_r-left+GRID//4-hi_r)
                entry[3] = min(entry[3], boundary)
            entry[4].append((lo, hi))
            if q >= 9:
                relevant = sum((F(3 << (i-k*(q//3)), k) for k in range(1, 3*i//q+1)
                                if k not in (1, 3)), F(0))
                require(residue(F(q*v, e), 9) == residue(relevant, 9),
                        "Taylor mod-nine switch before restoring odd factors")
                if n == (q+1)//2:
                    entry[5] = e.bit_length()
        e, a, b = next_e, a_next, b_next

    diagnostic(heads, snapshots, precise, bits)
    for q, (raw, certified, width, margin, rows, start_bits) in results.items():
        require(len(rows) == q, "full proportional window, including both end rows")
        lag_stats = []
        for h in LAGS:
            values = [lag_minimum((right[0]-left[1], right[1]-left[0]))
                      for left, right in zip(rows, rows[h:])]
            lag_stats.append((sum(value >= GRID//8 for value in values),
                              1000*sum(values)//(((3*q+1)//2)*GRID)))
        print("log q", q, "starts", ((q+1)//2, (3*q+1)//2),
              "raw/cert", (raw, certified), "max-width/min-hit-margin grid",
              (width, margin if certified else "none"), "initial E bitlength for switch", start_bits,
              "lag hits/mean in 1/1000 of prefix", tuple(lag_stats))
    prefix_rows = [row for entry in results.values() for row in entry[4]]
    floor_means = []
    for h in LAGS:
        total = sum(lag_minimum((right[0]-left[1], right[1]-left[0]))
                    for left, right in zip(prefix_rows, prefix_rows[h:]))
        floor_means.append(10000*total//(last*GRID))
    print("log N", last, "raw/cert starts n>=2", tuple(sum(entry[k] for entry in results.values())
          for k in (0, 1)), "common-lag prefix lower means per 10000", tuple(floor_means))


def bbp(k):
    return F(4, 8*k+1)-F(2, 8*k+4)-F(1, 8*k+5)-F(1, 8*k+6)


def euler(k):
    return F(2, 4*k+1)+F(1, 2*k+1)+F(1, 4*k+3)


def bellard(k):
    return (F(-32, 4*k+1)-F(1, 4*k+3)+F(256, 10*k+1)-F(64, 10*k+3)
            -F(4, 10*k+5)-F(4, 10*k+7)+F(1, 10*k+9))*F(1, 64)


def series_heads(stop, function, base, alternating):
    heads = []
    numerator = F(0)
    modulus = 1
    sign = 1
    for k in range(stop+1):
        term = function(k)
        numerator = base*numerator+sign*term
        modulus = lcm(modulus, term.denominator)
        heads.append((numerator, modulus))
        if alternating:
            sign = -sign
    return heads


def atan_enclosure(base, stop):
    total = sum((F((-1 if k % 2 else 1), (2*k+1)*pow(base, 2*k+1))
                 for k in range(stop)), F(0))
    adjacent = F((-1 if stop % 2 else 1), (2*stop+1)*pow(base, 2*stop+1))
    return min(total, total+adjacent), max(total, total+adjacent)


def pi_interval(stop):
    first = atan_enclosure(5, stop)
    second = atan_enclosure(239, stop//3)
    return 16*first[0]-4*second[1], 16*first[1]-4*second[0]


def tube_min(lower, upper):
    return F(0) if ceil(lower) <= upper else min(norm(lower), norm(upper))


def signed_hits(lower, upper, threshold=F(1, 8)):
    pivot = nearest((lower+upper)*F(1, 2))
    lower, upper = lower-pivot, upper-pivot
    return (threshold <= lower <= upper < F(1, 2),
            -F(1, 2) < lower <= upper <= -threshold)


def pi_sparse_and_reflection(precision, pairs):
    center = (precision[0]+precision[1])*F(1, 2)
    power = 1 << (4*192+32)
    translation = F(-floor(power*center), power)
    counts = [0, 0, 0, 0]
    sparse = sum((F(1, 1 << (4*pow(3, k))) for k in range(2, 7)), F(0))
    sparse_width = F(2, 1 << (4*pow(3, 7)))
    for h, n in pairs:
        slope = (pow(16, h)-1) << (4*n)
        require(max(abs(slope*(endpoint+translation)) for endpoint in precision) < F(1, 1 << 24),
                "one common dyadic translation moves every tested native row near zero")
        z = center*slope
        tau = F(slope, 9)
        reflected = -z-2*tau
        require(tau % 1 == F(1, 3) and (reflected+tau) % 1 == (-z-tau) % 1
                and norm(9*reflected) == norm(9*z), "companion reflection")
        lower, upper = slope*sparse, slope*(sparse+sparse_width)
        for index, hit in enumerate((*signed_hits(lower, upper),
                                     *signed_hits(lower, upper, F(1, 32)))):
            counts[index] += hit
    require(discrepancy([F(0)]*6) == 1
            and discrepancy([F((-2 << (4*n)) % 9, 9) for n in range(6)]) == F(1, 3),
            "identical unsigned records with unequal discrepancy")
    return tuple(counts)


def pi_lags():
    size = 192
    native = series_heads(size-1, bbp, 16, False)
    alternate = series_heads(2*size-2, euler, 4, True)[::2]
    bell = series_heads((4*size-4)//10, bellard, 1024, True)
    aligned = [(bell[4*n//10][0] * (1 << (4*n % 10)), bell[4*n//10][1])
               for n in range(size)]
    precise = pi_interval(240)
    pairs = []
    for h, deleted in ((5, 11), (11, 23)):
        a = pow(16, h)-1
        require(a % deleted == 0 and pow(16, h, deleted) == 1 and 16 % deleted != 1,
                "prime lag order")
        true_hits = 0
        native_hits = euler_hits = bellard_hits = 0
        total = F(0)
        width_sum = F(0)
        residual_bits = [0, 0, 0]
        common_count = opposite_count = 0
        signed = [0, 0, 0, 0]
        for n in range(size-h):
            pairs.append((h, n))
            slope = a << (4*n)
            real_lo, real_hi = (slope*limit for limit in precise)
            deltas = []
            for index, heads in enumerate((native, alternate, aligned)):
                first, first_den = heads[n]
                second, second_den = heads[n+h]
                lattice = lcm(first_den, second_den)
                delta = second-first
                phase, rest = crt_phase(delta, lattice, (2, 3, 5, 11, 17, 23, 73))
                deltas.append(phase+(delta//1))
                residual_bits[index] = max(residual_bits[index], rest.bit_length())
            native_delta, euler_delta, bell_delta = deltas
            epsilon = min(F(1, pow(8*n+9, 2)), F(16*h, pow(8*n+9, 3)))
            euler_error = (euler(2*n+1)-euler(2*n+2*h+1))*F(1, 4)
            require(native_delta-epsilon < real_lo < real_hi < native_delta
                    and euler_delta < real_lo < real_hi < euler_delta+euler_error,
                    "independent Machin bracket tests both signed residuals")
            k, r = divmod(4*n, 10)
            k1, r1 = divmod(4*(n+h), 10)
            bell_error = F(362 << r, 64*1023*(4*k+5))+F(362 << r1, 64*1023*(4*k1+5))
            if h == 5:
                bell_error = min(bell_error, F(823 << (r+1), 1280*1023*pow(k+1, 2)))
            require(bell_delta-bell_error < real_lo < real_hi < bell_delta+bell_error,
                    "restored Bellard signed difference")
            lower = max(native_delta-epsilon, euler_delta, bell_delta-bell_error)
            upper = min(native_delta, euler_delta+euler_error, bell_delta+bell_error)
            width_sum += upper-lower
            distance = tube_min(lower, upper)
            true_hits += distance >= F(1, 8)
            total += distance
            native_hits += norm(native_delta) >= F(1, 8)
            euler_hits += norm(euler_delta) >= F(1, 8)
            bellard_hits += norm(bell_delta) >= F(1, 8)
            common = gcd(native[n][1], alternate[n][1], aligned[n][1])
            free = part(common, 17)*part(common, 73)
            require(gcd(free, a) == 1, "uncancelled common odd cofactor")
            if free > 1:
                origin = (real_lo+real_hi)*F(1, 2*a)
                integer = nearest(15*free*origin)
                lift = -integer*pow(15, -1, free) % free
                for other_h in (5, 11):
                    other = pow(16, other_h)-1
                    require(norm(other*(origin+F(lift, free))) <= F(other, 30*free),
                            "one common origin can approach both lag kernels")
                common_count += 1
            if native[n][1] % deleted == 0:
                retained = native[n][1]//deleted
                pnum = int(native[n][0]*native[n][1])
                test = native_delta - a*F(pnum-pnum % retained, native[n][1])
                require(test % 1 == native_delta % 1, "cancelled cofactor before CRT restoration")
            tau = F(slope, 9) % 1
            reflected_lo, reflected_hi = -real_hi-2*tau, -real_lo-2*tau
            opposite_count += tube_min(reflected_lo, reflected_hi) >= F(1, 8)
            for index, hit in enumerate((*signed_hits(lower, upper),
                                         *signed_hits(reflected_lo, reflected_hi))):
                signed[index] += hit
        print("pi lag", h, "starts", size-h, "hits native/Euler/Bellard/tube/reflection",
              (native_hits, euler_hits, bellard_hits, true_hits, opposite_count),
              "lower mean per 10000", floor(total*F(10000, size)),
              "sum tube width per million (ceiling)", ceil(width_sum*1000000),
              "maximum residual-block bits", tuple(residual_bits),
              "common free", common_count, "signed +/- native and reflected", tuple(signed))
    print("pi dyadic/reflection rows", len(pairs), "sparse exponent-three +/- at 1/8 and 1/32",
          pi_sparse_and_reflection(precise, pairs))


def discrepancy(points):
    low = F(0)
    high = F(0)
    size = len(points)
    for index, point in enumerate(sorted(points)):
        low = min(low, F(index, size)-point)
        high = max(high, F(index+1, size)-point)
    return high-low


def binary_points(value, size):
    return [(value*(1 << n)) % 1 for n in range(size)]


def rectangle(k, ell):
    p, q = pow(3, k), pow(5, ell)
    denom = p*q
    u = sum(pow(3, k-i)*pow(2, p-pow(3, i), denom) for i in range(1, k+1))
    v = sum(pow(5, ell-j)*pow(2, q-pow(5, j), denom) for j in range(1, ell+1))
    return p, q, u*v % denom


def cross_radix():
    tests = 0
    for m in range(1, 24):
        for v in range(m):
            for size in range(2, 13):
                value = F(v, m)
                gap = 1-discrepancy(binary_points(value, size))
                for j in range(5):
                    c = pow(3, j)
                    require(1-discrepancy(binary_points(c*value, size)) <= c*gap,
                            "same-N bounded-menu return")
                    tests += 1
    for j in range(1, 9):
        c = pow(3, j)
        require(1-discrepancy(binary_points(F(1, 4*c), 2)) == F(1, 4*c)
                and 1-discrepancy(binary_points(F(1, 4), 2)) == F(1, 4),
                "sharp return loss on a two-start binary sample")
    print("cross-radix same-N checks", tests, "sharp binary examples", 8)

    for k, ell in ((3, 2), (6, 4), (9, 6)):
        p, q, numerator = rectangle(k, ell)
        width = isqrt(p)
        start = p+q+p//8
        bound = min(3*p, 5*q)
        require(3*p <= 4*q < 4*p and start+width <= bound and k % 4,
                "full Stoneham rectangle and surviving quinary component")
        require(numerator % 5 != 0 and pow(2, 4*pow(5, ell-1), q) == 1
                and pow(2, 4*pow(5, ell-2), q) != 1, "quinary unit and period")
        if k == 3:
            direct = sum((F(1 << (start-pow(3, i)-pow(5, j)), pow(3, i)*pow(5, j))
                          for i in range(1, k+1) for j in range(1, ell+1)), F(0))
            require(direct % 1 == F(numerator*pow(2, start-p-q, p*q) % (p*q), p*q),
                    "independent finite product")
        head_rows = [F(numerator*pow(2, n-p-q, p*q) % (p*q), p*q)
                     for n in range(start, start+width)]
        mixed = [F((pow(3, j-k, q)*numerator*pow(2, n-p-q, q)) % q, q)
                 for n in range(start, start+width) for j in range(k, k+width)]
        tail_bound = F(1 << (2*(k+width-1)), 8 << (bound-start-width+1))
        require(gcd(q, 3) == 1 and (bound-start-width+1 > 0), "product tail normalization")
        print("Stoneham K,L", (k, ell), "n width and j height", width,
              "native/mixed rational D ceilings per 1000",
              (ceil(1000*discrepancy(head_rows)), ceil(1000*discrepancy(mixed))),
              "scaled tail < 1/q", tail_bound < F(1, q))

    for k in (5, 7, 9):
        spike = pow(3, k)
        width = spike.bit_length()-5
        height = 1 << width
        native_cap = F(1, 1 << (width//2))
        max_error = F(2, 1 << (2*spike-2*height))
        g_min = width//2+1
        require(F(1, 1 << g_min)+max_error < native_cap, "sparse native rows near zero")
        for g in range(g_min, width+1):
            den = 1 << g
            pattern = {pow(3, j, den) for j in range(height)}
            require(pattern == {r for r in range(den) if r % 8 in (1, 3)}
                    and height % len(pattern) == 0, "growing sparse mixed rectangle")
            require(discrepancy([F(r, den) for r in pattern]) <= F(6, den),
                    "mixed row discrepancy")
        print("sparse rectangle spike", spike, "n length/j length", (width-g_min+1, height),
              "native cap denominator", native_cap.denominator,
              "mixed rational D bound", min(F(1), F(6, 1 << g_min)))


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit_self()
    lambert()
    logarithm()
    pi_lags()
    cross_radix()
    print("phase56 exact replay passed")
