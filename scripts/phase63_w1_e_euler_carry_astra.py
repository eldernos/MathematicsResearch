"""Exact checks for binary first-hit carries and the signed Padé cutoff."""
import ast
import sys
from bisect import bisect_right
from fractions import Fraction as F
from pathlib import Path


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Div, ast.Assert)), "division or assertion")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (int, str, bytes, bool, type(None)), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in forbidden, "name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in forbidden, "attribute")
        if isinstance(node, ast.alias):
            check(node.name not in forbidden and node.asname not in forbidden, "alias")


def negative_tests():
    audit(Path(__file__).read_bytes())
    cases = ("1.0", "1j", "float('0')", "complex(2)", "a / b", "a /= b",
             "assert False", "eval('0')", "exec('pass')", "builtins.float(1)",
             "from builtins import eval as other", "f = exec", "compile('','','exec')")
    for source in cases:
        try:
            audit(source)
        except ValueError:
            continue
        raise ValueError("audit accepted " + source)
    try:
        check(False, "sentinel")
    except ValueError as exc:
        check(str(exc) == "sentinel", "wrong failure")
        return len(cases)
    raise ValueError("inactive failure path")


def ceil(x):
    return -(-x // 1)


def logs(z, count=28):
    low = sum(2 * z**i * F(1, i) for i in range(1, 2*count, 2))
    j = 2*count + 1
    return low, low + 2 * z**j * F(1, j) * (1 - z*z)**-1


LOG2 = logs(F(1, 3))


def parameters(exponent):
    lo, hi = (exponent * x for x in LOG2)
    start = ceil(lo**2)
    check(start == ceil(hi**2), "start")
    size = 1 << exponent
    k = (size // (3*lo**3)).bit_length() - 2
    check(3*hi**3 * (1 << (k+1)) <= size < 3*lo**3 * (1 << (k+2)), "K")
    return size, start, k


def matching(reject):
    selected = []
    for i, bad in enumerate(reject):
        if bad and (not selected or i > selected[-1] + 1):
            selected.append(i)
    return len(selected)


def coefficient_tests():
    # Independent path covers by exhaustive vertex masks, including both ends.
    for size in range(1, 10):
        covers = [(bits.bit_count(), (bits | (bits >> 1)) & ((1 << (size-1))-1))
                  for bits in range(1 << size)]
        for mask in range(1 << (size-1)):
            count = matching([(mask >> i) & 1 for i in range(size-1)])
            minimum = min(n for n, covered in covers if mask & covered == mask)
            check(minimum == count and 2*count >= mask.bit_count(), "matching")
    for rho, target in [(0, 208136898), (F(1, 100), 208330873)]:
        for two, ordinary in zip(LOG2, logs(F(7, 23))):
            base = two * (rho*ordinary + (1-rho)*two)
            check(target*base < 10**8 < (target+1)*base, "coefficient bounds")


def gamma(j, outer=True):
    return F(2, 3 << ((7*j + (0 if outer else 7)) // 8))


def geometry_tests():
    check(17**8 < 2*16**8 and 10**8 > 2*9**8, "eighth root bounds")
    count = 0
    for k in range(5, 65):
        w = 1 << k
        c = (w+2)//3
        for u in range(2, 130):
            lag = 7*u//8
            excess = 8*(lag+1) - 7*u
            check(1 <= excess <= 8 and w < 3*c < 2*w, "minimal lag")
            check((3*c)**8 < (w**8 << excess), "departure clipping")
            count += 1
    for u in range(9, 130, 8):
        v = u + 7*u//8 + 4
        check(5 + gamma(v) < F(16, 3) < F(160, 27) < 6 - gamma(v), "K=4")
    return count


def factorial_segment(lo, hi):
    # Affine map for adjoining lo,...,hi to the truncated factorial series.
    if hi - lo < 32:
        fac, offset = 1, 0
        for i in range(lo, hi+1):
            fac, offset = fac*i, offset*i + 1
        return fac, offset
    mid = (lo+hi)//2
    a, b = factorial_segment(lo, mid)
    c, d = factorial_segment(mid+1, hi)
    return a*c, b*c+d


def factorial_interval(m):
    fac, offset = factorial_segment(1, m)
    return fac+offset, fac


def columns(last):
    p0, q0, p1, q1 = 0, 1, 1, 0
    out = []
    for i in range(last+1):
        a = 2 if i == 0 else 2*((i+1)//3) if i % 3 == 2 else 1
        p0, q0, p1, q1 = p1, q1, a*p1+p0, a*q1+q0
        check(p1*q0-p0*q1 == (-1)**(i+1), "adjacent determinant")
        out.append((p1, q1))
    return out


def triples(length):
    cf = columns(3*length+1)
    pairs = [(1, 1), (3, 1)]
    for m in range(1, length+1):
        old, cur = pairs[-2:]
        new = tuple((4*m+2)*a+b for a, b in zip(cur, old))
        check(new[0]*cur[1]-cur[0]*new[1] == 2*(-1)**m, "Padé determinant")
        check((cur[1]-(-1)**(m-1)*old[1]) % 8 == 0, "mod-eight ratio")
        for sign, index in [(-1, 3*m-1), (1, 3*m)]:
            check(tuple(a+sign*b for a, b in zip(new, cur)) ==
                  tuple(2*z for z in cf[index]), "Euler half column")
        check(new == cf[3*m+1], "Euler full column")
        pairs.append(new)
    return cf, pairs


def nearest(lo, hi):
    m = (lo + F(1, 2)) // 1
    check(m == (hi+F(1, 2)) // 1 and (lo-m)*(hi-m) > 0, "rounding")
    return m, 1 if lo > m else -1


def window(boxes, u, t, v, outer=True):
    w = 1 << (v-t)
    low = max([F(w, 3)] + [a for a, b in boxes])
    high = min([F(w, 2) if t == u else F(2*w, 3), (1 << (v-u))*gamma(u, outer)]
               + [b for a, b in boxes])
    if low > high:
        return 0, None
    first = (low-gamma(v, outer)) // 1 + 1
    end = ceil(high+gamma(v, outer))
    return max(0, end-first), first if end > first else None


def local_edges(cf):
    top, den = factorial_interval(96)
    lo, hi = F(top, den), F(top+1, den)
    powers = [q**16 for _, q in cf]
    total = retained = lag_only = negative = 0
    for u in range(2, 65):
        m, sign = nearest((1 << u)*lo, (1 << u)*hi)
        t = u
        while True:
            a, b = (1 << t)*lo, (1 << t)*hi
            z, _ = nearest(a, b)
            if min(abs(a-z), abs(b-z)) >= F(1, 3):
                break
            check(max(abs(a-z), abs(b-z)) < F(1, 3), "first hit")
            t += 1
        for k in range(1, 33):
            v, w = t+k, 1 << k
            scale, anchor = 1 << v, m << (v-u)
            def signed(p, q):
                return F(sign*(scale*p - anchor*q), q)
            boxes = [sorted((signed(top, den), signed(top+1, den)))]
            for j in (u, v):
                i = bisect_right(powers, 1 << (15*j)) - 1
                ends = cf[i+4:i+6]
                check(len(ends) == 2, "missing columns")
                a, b = sorted(signed(p, q) for p, q in ends)
                check(b-a == F(scale, ends[0][1]*ends[1][1]), "E1 width")
                check(a < boxes[0][0] < boxes[0][1] < b, "E2 inside E1")
                boxes.append((a, b))
            a, b = boxes[0]
            check(F(w, 3) <= a < b < (F(w, 2) if u == t else F(2*w, 3)), "hit band")
            result = window(boxes, u, t, v)
            check(result == window(boxes, u, t, v, False), "ambiguous E3")
            pair = True
            for j in (u, v):
                l, h = (1 << j)*lo, (1 << j)*hi
                nearest_j, _ = nearest(l, h)
                l, h = sorted((abs(l-nearest_j), abs(h-nearest_j)))
                # Compare eighth powers, independently of the two rational boxes.
                left = (3*l)**8 * (1 << (7*j))
                right = (3*h)**8 * (1 << (7*j))
                check(right < 2**8 or left >= 2**8, "unresolved actual flag")
                pair = pair and right < 2**8
            expected = (1, sign*(nearest_j-anchor)) if pair else (0, None)
            check(result == expected, "direct moving carry")
            total += 1
            negative += sign < 0
            retained += pair
            if k >= 5 and 8*(t-u+1) > 7*u:
                check(window([], u, t, v)[0] > 0 and not pair, "geometry versus numerators")
                lag_only += 1
            if (u, k) == (2, 1):
                check(t == 4 and pair, "genuine 2 to 5")
    check((total, negative, retained, lag_only) == (2016, 1024, 1, 56), "local coverage")
    check(window([(1, 1)], 2, 4, 5) == (1, 1), "singleton window")
    return total, negative, retained, lag_only


def literal_chains():
    last, width = 1 << 20, 48
    m = 136000
    top, den = factorial_interval(m)
    # A single E2 inside *every* E1 through last, by separation at k+6,k+7.
    check(den > (1 << (2*last)) * (2*last+20)**12, "common nesting bound")
    bits = last+128
    cell = (top << bits)//den
    check(cell == ((top+1) << bits)//den, "common factorial prefix")
    digits = bin(cell)[4:]
    check(len(digits) == bits and digits[:8] == "10110111", "binary origin")
    unit = 1 << width
    for exponent in (14, 19, 20):
        size, seed, k = parameters(exponent)
        check(unit*gamma(seed) < 1, "all outer tolerances below one unit")
        u, count, bound, previous = seed, 0, unit, -1
        while u < size-1:
            t = u
            while True:
                word = digits[t:t+width]
                check(len(word) == width, "truncated hit search")
                low = int(word, 2)
                left = min(low, unit-low-1)
                if t == u:
                    bound = min(bound, left)
                if 3*left >= unit:
                    break
                check(3*(left+1) < unit, "uncertain hit")
                t += 1
            check(t-k+1 > previous, "predecessor overlap")
            previous = t
            u = t+k
            count += 1
        check(bound > 0 and size-1 <= u, "E2 ordinary or stop")
        # Strict ordinary status makes every outgoing E3 interval empty.
        matched = matching([True]*(count-1))
        check(matched == count//2 and 100*matched >= count, "finite target")
        row = seed, k, count, count-1, matched, u, bound
        expected = {14: (95, 1, 5400, 16385), 19: (174, 5, 82201, 524291),
                    20: (193, 6, 143353, 1048575)}
        check((seed, k, count, u) == expected[exponent], "complete chain")
        yield exponent, row


def signed_probes(pairs):
    # Exact dyadic rounding of e is unnecessary for these non-dyadic lattice tests.
    top, den = factorial_interval(640)
    count = resonance = 0
    for k in (32, 64, 128, 192, 256):
        e0, d0 = pairs[k-1]
        e1, d1 = pairs[k]
        sigma = (-1)**(k-1)
        x = F(d0, d1)
        z = F(pairs[k-2][1], d0)
        for a in range(1, 12, 2):
            for b in range(-11, 12, 2):
                height = max(a, abs(b))
                if height*4 > k:
                    continue
                q, p = (a*d1+b*d0)//2, (a*e1+b*e0)//2
                check(sigma*(d0*p-e0*q) == a and sigma*(e1*q-d1*p) == b, "signed coordinates")
                bounds = []
                for num in (top, top+1):
                    err = d1*num-e1*den
                    y = F(pairs[k+1][0]*den-pairs[k+1][1]*num, err)
                    check(0 < y < 1, "tail ratio")
                    direct = F(2*q*(q*num-p*den), den) - sigma*a*b
                    head = (4*k+2+y)*b*b - (4*k-2+z)*a*a - 2*a*b
                    check(direct == sigma*head*x*(4*k+2+x+y)**-1, "signed correction")
                    bounds.append(direct)
                check(bounds[0]*bounds[1] > 0, "sign crossing")
                low, high = sorted(map(abs, bounds))
                check(F(1, 24*k*k) < low <= high <= F(2*height**2, k), "correction bounds")
                count += 1
                resonance += a == abs(b)
    return count, resonance


def grid_threshold(d, width, c):
    trailing = (c & -c).bit_length()-1
    r = max(0, width-d-1-trailing)
    return 512 << (2*max(0, d)+r)


def grid_tests():
    scanned = kept = 0
    for d in range(-1, 8):
        square = 1 << (2*max(d, 0))
        for k in (512*square, 8192*square):
            for width in range(5, 14):
                w = 1 << width
                # Only the mod-eight test. Keep the whole inclusive [0,W].
                mul, den = 1 << max(0, d+1-width), 1 << max(0, width-d-1)
                for sign in (-1, 1):
                    count = 0
                    for c in range(w+1):
                        z = (sign*c*mul+den) % (8*den)
                        distance = min(z, 8*den-z)
                        if distance and distance*k <= 163*square*den:
                            check(c > 0 and k < grid_threshold(d, width, c), "grid sieve")
                            count += 1
                    check(4*k*count <= 9*163*square*w, "residue count")
                    scanned += w+1
                    kept += count
    check(0 < kept < scanned, "nonempty grid alternatives")
    return scanned, kept


def spikes(end, offset):
    ratio = F(33, 32)
    h, power = 0, F(1)
    for j in range(1, end+1):
        while power*ratio <= j:
            h += 1
            power *= ratio
        if j >= 170:
            m = j-h
            n = (6*power*(1 << m)) // 5
            if offset is not None:
                n += m//2 + offset
            yield j, m, n


def sparse(exponent, offset):
    size, seed, k = parameters(exponent)
    points = list(spikes(exponent+512, offset))
    w = 1 << k
    c = w//2
    check(F(w, 3) < c and c+1 < F(2*w, 3), "positive control carry")
    first = next(i for i, (_, _, n) in enumerate(points) if n > seed)
    check(first == 0 or points[first-1][2] <= seed, "start alignment")
    u = seed
    flags, rejects = [], []
    tested = veto = resets = 0
    for i in range(first, len(points)-1):
        j, m, n = points[i]
        nxt = points[i+1][2]
        t, v = n-1, n-1+k
        gap = n-u
        check(gap >= 3 and nxt-v >= 3, "first hit and isolated restart")
        # Error strictly between 2^-gap and 2^(1-gap). No giant powers needed.
        small = gap-1 >= (7*u+7)//8 + 1
        check(small or gap <= 7*u//8, "ambiguous sparse flag")
        flags.append(small)
        if i > first:
            _, old_m, old = points[i-1]
            check(u == old+k-1 and m-old_m in (0, 1), "alignment")
            resets += m == old_m
            if exponent == 16384:
                check(small == (m > old_m), "doubling versus reset")
            if j >= 1024 and small and m > old_m and points[i+1][1] > m and v < size-1:
                # Lower and upper bounds on the selected k from the D recurrence.
                unit = 1 << old_m
                check((old_m+3)*unit < old < old_m*(2*unit-1), "Padé index bracket")
                d = 2*old-t
                check(d >= 0 and c == 1 << (v-t-1), "integer grid origin")
                cut = grid_threshold(d, k, c)
                check(cut == 512 << (2*d), "power carry grid cancellation")
                check(8*(2*old+2-v+6+2*(old_m+1)) < 7*v, "E1 width margin")
                if offset == 0:
                    check(cut > 2*unit, "guard escapes cutoff")
                else:
                    check(cut <= unit, "power carry excluded")
                    veto += 1
                tested += 1
        if v >= size-1:
            break
        if exponent < 100:
            a, b = F(1, 1 << gap), F(1, 1 << (nxt-v))
            scale = 1 << (v-u)
            boxes = [(a*scale, 2*a*scale), (c+b, c+2*b)]
            result = window(boxes, u, t, v)
            check(result == window(boxes, u, t, v, False), "sparse clipping")
            check(result in ((0, None), (1, c)), "sparse carry")
            rejects.append(result[0] == 0)
        u = v
    check(v >= size-1, "incomplete sparse chain")
    edges = [not (a and b) for a, b in zip(flags, flags[1:])]
    if exponent < 100:
        check(edges == rejects, "sparse flags versus E3")
    else:
        check(tested > 14000 and sum(edges) <= 2*resets+1, "sparse coverage")
        check(100*matching(edges) < len(flags)-1, "sparse matching below target")
    out = len(flags), sum(edges), matching(edges), resets, tested, veto
    if exponent == 16:
        check(out[:3] == (8, 4, 2), "Phase 62 control")
    return out


def main():
    cases = negative_tests()
    coefficient_tests()
    cf, pairs = triples(256)
    lines = [
        f"AST negatives={cases} active check=yes path masks=511",
        "floor(10^8 coefficient) rho=0,1/100: 208136898 208330873",
        f"geometry K=5..64 cases={geometry_tests()} K=4 witnesses=16",
        f"literal windows total negative retained lag-only-admits: {local_edges(cf)}",
        f"signed probes total equal-magnitude: {signed_probes(pairs)}",
        f"mod-eight candidates scanned kept: {grid_tests()}",
    ]
    for exponent, row in literal_chains():
        lines.append(f"e 2^{exponent} seed K J R M stop clearance/2^-48: {row}")
    for exponent, offset in ((16, None), (19, None), (16384, None), (16384, -6), (16384, 0)):
        row = sparse(exponent, offset)
        lines.append(f"sparse 2^{exponent} offset={offset} J R M resets tested veto: {row}")
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
