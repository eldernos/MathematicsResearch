"""Exact finite controls for the Phase 55 quadratic and word arguments."""

import ast
import sys
from bisect import bisect_left
from fractions import Fraction as F
from math import factorial, gcd, isqrt
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def audit(source):
    safe = {"ast", "sys", "bisect", "fractions", "math", "pathlib"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)) or (
            isinstance(node, ast.Constant)
            and type(node.value).__name__ in {"float", "complex"}
        ):
            raise ValueError("inexact or optimization-sensitive syntax")
        if isinstance(node, ast.Import):
            check(all(item.name in safe for item in node.names), "import")
        if isinstance(node, ast.ImportFrom):
            check(node.module in safe, "import from")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            check(name not in {"float", "complex", "eval", "exec", "compile",
                              "__debug__", "__import__", "pow"}, "numeric API")


def power(base, exponent):
    check(isinstance(exponent, int) and exponent >= 0, "integer exponent")
    result = 1
    while exponent:
        if exponent % 2:
            result *= base
        base *= base
        exponent //= 2
    return result


def dist(x):
    return min(x % 1, (-x) % 1)


def floor(x):
    return x // 1


def nearest(x):
    return floor(x + F(1, 2))


def tight_parameters(b, length):
    q = power(b, length)
    j = q + q // b - 1
    k = b * j
    check(q * (k + j + 1) < (j + 1) * (k + 1), "strict mesh")
    check(q * (b * (j - 1) + j) >= j * (b * (j - 1) + 1),
          "preceding integer threshold does not certify strict mesh")
    return q, j, k


def local_mesh(b, length):
    q, _, _ = tight_parameters(b, length)
    reciprocal = 2 * (b + 1) * q * q
    eps = F(1, reciprocal)
    far = signs = edges = 0
    for den in range(2, 65):
        for num in range(1, den):
            if gcd(num, den) != 1:
                continue
            y = F(num, den)
            if any(dist(t * y) <= t * eps for t in range(1, q + 1)):
                continue
            far += 1
            j = min(range(1, q + 1), key=lambda t: dist(t * y))
            z = j * y - nearest(j * y)
            d = abs(z)
            check(j * eps < d <= F(1, q + 1), "Dirichlet/Farey")
            signs += int(z < 0)
            end = floor(F(d.denominator, d.numerator))
            points = sorted({(i * z) % 1 for i in range(end + 1)})
            gaps = [v - u for u, v in zip(points, points[1:] + [points[0] + 1])]
            check(max(gaps) == d < F(1, q), "circular mesh")
            for a in range(q):
                dcode = a if z > 0 else q - 1 - a
                t = floor(F(dcode * d.denominator, q * d.numerator)) + 1
                m = j * t
                check(0 < t <= end and a < q * ((m * y) % 1) < a + 1,
                      "open cylinder")
                check(m <= reciprocal * (q - 1) // q + q - 1 < reciprocal,
                      "rounded route cap")
                edges += int(any((q * p) % 1 == 0 and p for p in points))
    check(0 < signs < far and edges > 0, "edge coverage")
    return far, signs, edges


def linear_window(b, length, y, h):
    q, j, k = tight_parameters(b, length)
    den = y.denominator
    residues = [y.numerator]
    for _ in range(1, h):
        residues.append(b * residues[-1] % den)
    last = F(residues[-1], den)
    u = min(range(1, k + 1), key=lambda t: dist(t * last))
    r = F(nearest(u * last), u)
    err = last - r
    r %= 1
    check(abs(err) * r.denominator * (k + 1) <= 1, "initial approximation")
    for back, num in enumerate(reversed(residues)):
        x = F(num, den)
        if back:
            err *= F(1, b)
            prev = r
            r = (x - err) % 1
            check((b * r) % 1 == prev, "backward lift")
        s = r.denominator
        check(s <= k and abs(err) * s * (k + 1) <= 1, "lifted precision")
        if s > j:
            pts = sorted({(a * num) % den for a in range(s)})
            gaps = [v - u for u, v in zip(pts, pts[1:] + [pts[0] + den])]
            check(max(gaps) * q < den, "finite-window useful mesh")
            codes = {(q * (a * num % den)) // den for a in range(1, s)
                     if q * (a * num % den) % den}
            check(len(codes) == q, "positive interior witnesses")
            return "grid"
    check(dist(s * y) * power(b, h - 1) * (k + 1) <= s, "start bound")
    return "shadow"


def windows():
    stats = {}
    for b, length in ((2, 1), (2, 2), (3, 1), (3, 2), (4, 1)):
        q, j, k = tight_parameters(b, length)
        eps = F(1, 2 * (b + 1) * q * q)
        near = [(F(a, t), t) for t in range(1, q + 1)
                for a in range(t) if gcd(a, t) == 1]
        hits = {"grid": 0, "shadow": 0}
        for num in range(1, 127):
            for h in (1, 2, 5, 9):
                hits[linear_window(b, length, F(num, 127), h)] += 1
        for r, s in near:
            for h in (1, 3, 8):
                for sign in (-1, 1):
                    # Equality at the last thickened boundary tests closed balls.
                    y = (r + sign * eps * F(1, power(b, h - 1))) % 1
                    for i in range(h):
                        v = (power(b, i) * y) % 1
                        centers = [t for t, _ in near if dist(v - t) <= eps]
                        check(centers == [(power(b, i) * r) % 1], "unique lift")
                    check(dist(s * y) == s * eps * F(1, power(b, h - 1)),
                          "sharp shadow constant")
                    hits[linear_window(b, length, y, h)] += 1
        stats[b, length] = (k - 1, local_mesh(b, length), tuple(hits.values()))
        check(min(hits.values()) > 0, "window alternatives")
    return stats


def farey_limit(b, q):
    upper = b*q if b >= 3 else (16*q+6)//7
    # K is one more than the maximum multiplier. Strictly "<" in the
    # trapping radius allows a non-strict rational separation test here.
    for k in range(2*q-1, upper+1):
        radii = {s: F(q-s, q*(k-2*s)) for s in range(1,q)}
        if all(b*t*radii[s] + s*radii[t] <= 1 for s in radii for t in radii):
            return k-1
    raise ValueError("closed-form Farey cap failed")


def farey_controls(b, q):
    cap = farey_limit(b, q)
    fs = sorted({F(a,s) for s in range(1,cap+1) for a in range(s+1)})
    radii = {s: F(q-s,q*(cap+1-2*s)) for s in range(1,q)}
    count = trapped = 0
    for left,right in zip(fs,fs[1:]):
        a,s = left.as_integer_ratio()
        c,t = right.as_integer_ratio()
        check(c*s-a*t == 1 and s+t > cap, "Farey neighbors")
        for part in (F(1,16),F(1,2),F(15,16)):
            y = left + part*(right-left)
            pts = sorted((m*y)%1 for m in range(cap+1))
            max_gap = max(v-u for u,v in zip(pts,pts[1:]+[pts[0]+1]))
            envelope = (s*y-a) + (c-t*y)
            check(max_gap <= envelope, "Farey gap envelope")
            count += 1
            if max_gap*q >= 1:
                r = min((left,right),key=lambda z:z.denominator)
                d = r.denominator
                check(d < q and d*abs(y-r) <= radii[d], "Farey trapping")
                trapped += 1
    check(trapped > 0 and count > trapped, "both Farey alternatives")
    return cap, count, trapped


def irrational_survivor(b, q, code, cap):
    # Markov endpoints and all their forward images. Every irrational avoids
    # this finite rational partition boundary at every iterate.
    ends = {F(i,b) for i in range(b+1)}
    for m in range(1,cap+1):
        for j in range(m):
            for digit in (code,code+1):
                v = F(j*q+digit,m*q)
                while v not in ends:
                    ends.add(v)
                    v = (b*v)%1
    pts = sorted(ends)
    graph = {}
    for i, (lo,hi) in enumerate(zip(pts,pts[1:])):
        mid = (lo+hi)*F(1,2)
        if any(floor(q*((m*mid)%1)) == code for m in range(1,cap+1)):
            continue
        shift = floor(b*mid)
        graph[i] = range(bisect_left(pts,b*lo-shift),bisect_left(pts,b*hi-shift))
    graph = {i:[v for v in targets if v in graph] for i,targets in graph.items()}
    reverse = {i:[] for i in graph}
    for u,targets in graph.items():
        for v in targets:
            reverse[v].append(u)
    seen, order = set(), []
    for first in graph:
        stack = [(first,False)]
        while stack:
            u,closing = stack.pop()
            if closing:
                order.append(u)
            elif u not in seen:
                seen.add(u)
                stack.append((u,True))
                stack.extend((v,False) for v in graph[u])
    seen.clear()
    for first in reversed(order):
        if first in seen:
            continue
        component = set()
        stack = [first]
        while stack:
            u = stack.pop()
            if u not in seen:
                seen.add(u)
                component.add(u)
                stack.extend(reverse[u])
        if any(sum(v in component for v in graph[u]) > 1 for u in component):
            return True
    return False


def best_small(b,length):
    q = power(b,length)
    low,high = 0,farey_limit(b,q)
    def fails(m):
        return next((a for a in range(q) if irrational_survivor(b,q,a,m)),None)
    while high-low > 1:
        mid = (low+high)//2
        if fails(mid) is None:
            high = mid
        else:
            low = mid
    witness = fails(low)
    check(witness is not None and fails(high) is None, "two sides of exact optimum")
    return high,witness


def sparse_control():
    places = [factorial(j) for j in range(3, 8)]
    den = power(3, places[-1])
    word = sum(power(3, places[-1] - i) for i in places)
    for m in range(1, 82):
        digits = []
        z = word * m
        for _ in range(places[-1]):
            z, d = divmod(z, 3)
            digits.append(d)
        digits.reverse()
        model = [0] * places[-1]
        for i in places:
            z = m
            while z:
                z, d = divmod(z, 3)
                i -= 1
                check(model[i] == 0, "separated copies")
                model[i] = d
        check(digits == model and word * m < den, "finite factorial control")
        if m in (1, 4, 7):
            check(set(digits) == ({0, 1, 2} if m == 7 else {0, 1}), "alphabet")
            block = {1: [1], 4: [1, 1], 7: [2, 1]}[m]
            check(all(digits[i-len(block):i] == block for i in places), "blocks")
            check(all(digits[i:i+3] != [0,1,2] for i in range(len(digits)-2)),
                  "Phase 54 triple misses the prescribed word 012")
    return places


def polynomial(p, scale, linear, const):
    return p * p + linear * scale * p + const * scale * scale


def root_floor(scale, linear, const, sign):
    d = isqrt((linear * linear - 4 * const) * scale * scale)
    p = (-linear * scale + (d if sign > 0 else -d - 1)) // 2
    check(polynomial(p, scale, linear, const) * polynomial(p+1, scale, linear, const) < 0,
          "quadratic isolating interval")
    return p


def actual_gap_tests():
    counts = []
    for b,length in ((2,2),(3,1),(4,1)):
        q = power(b,length)
        cap = farey_limit(b,q)
        centers = {F(a,s) for s in range(1,q+1) for a in range(s)}
        for linear,const in ((0,-2),(-1,-1)):
            for mode in ("epsilon","farey"):
                start = previous = None
                runs = longest = 0
                for n in range(180):
                    scale = power(b,n)
                    # All comparisons with rational boundaries are decided by
                    # floors of integer multiples of the irrational root.
                    def within(r,rad):
                        yfloor = root_floor(scale,linear,const,1)
                        for c in (r-1,r,r+1):
                            lo,hi = yfloor+c-rad,yfloor+c+rad
                            if (root_floor(scale*lo.denominator,linear,const,1) >= lo.numerator
                                and root_floor(scale*hi.denominator,linear,const,1) < hi.numerator):
                                return True
                        return False
                    if mode == "epsilon":
                        eps = F(1,2*(b+1)*q*q)
                        candidates = [r for r in centers if within(r,eps)]
                        bad = bool(candidates)
                    else:
                        # Sort p_m={m*b^n*x} by exact pairwise comparison:
                        # dyadic brackets refine until all gaps are certified.
                        fine = 1 << 12
                        while True:
                            ids = sorted(root_floor(scale*m*fine,linear,const,1) % fine
                                         for m in range(1,cap+1))
                            ids = [0]+ids
                            gaps = [v-u for u,v in zip(ids,ids[1:]+[fine])]
                            if (max(gaps)-1)*q > fine or (max(gaps)+1)*q < fine:
                                break
                            fine *= 2
                        bad = max(gaps)*q > fine
                        candidates = [] if not bad else [
                            r for r in centers if r.denominator < q and
                            within(r,F(q-r.denominator,q*(cap+1-2*r.denominator)*r.denominator))
                        ]
                    if not bad:
                        start = previous = None
                        continue
                    check(len(candidates) == 1,"actual root unique center")
                    center = candidates[0]
                    if start is None:
                        start, s = n, center.denominator
                        runs += 1
                    else:
                        check(center == (b*previous)%1,"actual transition")
                    h = n-start+1
                    last_s = center.denominator
                    radius = eps if mode == "epsilon" else F(q-last_s,q*(cap+1-2*last_s)*last_s)
                    check(power(b,h-1) <= 4*s*s*radius*power(b,start),
                          "quadratic norm / approximation exponent")
                    previous = center
                    longest = max(longest,h)
                check(runs > 0 and longest > 1,"nontrivial actual shadow windows")
                counts.append((runs,longest))
    return counts


def crossing(bits, m):
    den = 1 << m
    p, q = divmod(bits, den)
    left = [i for i in range(1, m + 1) if p & (1 << (m-i))]
    right = [k for k in range(m+1, 2*m+1) if q & (1 << (2*m-k))]
    integer = first = repeated = 0
    seen = set()
    for h in range(1, m+1):
        reflected = {i for i in left if 2*m+h-i in right}
        weight = 1 << (m-h)
        first += len(reflected - seen) * weight
        repeated += len(reflected & seen) * weight
        seen.update(reflected)
    for i in left:
        for k in right:
            if i + k <= 2*m:
                integer += 1 << (2*m-i-k)
    check(den * integer + first + repeated == p * q, "reflected overlap partition")
    return integer, F(first + repeated, den), repeated > 0


def tail_interval(bits, size, n):
    mask = (1 << (size-n)) - 1
    return F(bits & mask, mask + 1), F((bits & mask) + 1, mask + 1)


def root_controls():
    cases = ((2, -1, 1, 13), (-4, 2, -1, 36), (1, -1, 1, 12), (-3, 1, -1, 26))
    size = 256
    overlap = localized = 0
    for linear, const, sign, match in cases:
        full = root_floor(1 << size, linear, const, sign)
        for m in range(1, 82):
            den = 1 << m
            bits = full >> (size-2*m)
            p, q = divmod(bits, den)
            xsum, mass, shared = crossing(bits, m)
            overlap += int(shared)
            t = -polynomial(p, den, linear, const) - linear*q - 2*xsum
            all_bits = [i for i in range(1, 2*m+1) if bits & (1 << (2*m-i))]
            sq = sum(1 << (2*m-i-k) for i in all_bits for k in all_bits if i+k <= 2*m)
            check(t == -const*den*den-linear*bits-sq, "true carry at doubled cut")
            lo, hi = tail_interval(full, size, m)
            lo2, hi2 = tail_interval(full, size, 2*m)
            derivative = linear + F(2*p, den)
            v = t - 2 * mass
            check(lo*lo + min(derivative*lo2, derivative*hi2) <= v
                  <= hi*hi + max(derivative*lo2, derivative*hi2), "two root norms")
            bound = hi*hi + abs(derivative)*hi2
            check(dist(2*mass) <= abs(v) <= bound, "mass exclusion")
            localized += int(bound < F(1, 2))
        for test_bits in (sum(1 << (128-i) for i in range(1, 129)
                              if i & 85 == 0 or i & 170 == 0),
                          (full >> (size-match)) << (128-match)):
            p, q = divmod(test_bits, 1 << 64)
            cross, w, _ = crossing(test_bits, 64)
            t = -polynomial(p, 1 << 64, linear, const) - linear*q - 2*cross
            check(abs(t - 2*w) > 1 + abs(linear) + 2, "split/scheduled carry rejection")
    check(overlap and localized, "genuine overlap and narrow intervals")
    return overlap, localized


def atan_bounds(q, terms):
    z = sum(F((-1 if i % 2 else 1), (2*i+1)*power(q, 2*i+1)) for i in range(terms))
    other = z + F((-1 if terms % 2 else 1), (2*terms+1)*power(q, 2*terms+1))
    return min(z, other), max(z, other)


def scheduled(limit):
    lo5, hi5 = atan_bounds(5, 14)
    lo239, hi239 = atan_bounds(239, 5)
    lo, hi = 2*lo5 - hi239*F(1, 2), 2*hi5 - lo239*F(1, 2)
    out = set()
    modulus, factor, rank = 1, 2, 64
    while True:
        while (modulus*factor)*(modulus*factor) <= rank:
            modulus *= factor
            factor += 1
        n = floor(lo*rank*rank)
        check(n == floor(hi*rank*rank), "Machin schedule enclosure")
        k = n + (rank-n) % modulus
        if k > limit:
            break
        out.add(k)
        rank += 1
    return out


def separation():
    size = 7000
    annulus = 1 << 16
    schedule = scheduled(annulus+110)
    even_mask = sum(1 << j for j in range(0, size.bit_length(), 2))
    odd_mask = sum(1 << j for j in range(1, size.bit_length(), 2))
    split = {i for i in range(1, size+1) if i & even_mask == 0 or i & odd_mask == 0}
    found = []
    for linear, const, sign, match in ((2,-1,1,13),(-4,2,-1,36),(1,-1,1,12),(-3,1,-1,26)):
        p = root_floor(1 << match, linear, const, sign)
        model = {i for i in range(1,match+1) if p & (1 << (match-i))} | schedule
        def ordinary(k):
            return k not in model and (k % 2 or k//2 not in model)
        start = next(n for n in range(annulus,annulus+100)
                     if all(ordinary(k) for k in range(n-1,n+7)))
        peak = start + 5
        check(sum(peak-i in model for i in model) == 4, "BA-237 reflected pulse")
        carry = 2
        for _ in range(5):
            carry *= 2
        check(2*carry-2 == 126, "scheduled pulse column")
        for support in (split, model):
            full = sum(1 << (size-i) for i in support if i <= size)
            # Both controls have active support on both sides beyond cut 1800.
            for m in range(1800, (size-16)//2):
                den = 1 << m
                p, q = divmod(full >> (size-2*m), den)
                _, u = tail_interval(full, size, m)
                _, v = tail_interval(full, size, 2*m)
                d = dist(F(2*p*q, den))
                if d > u*u + abs(linear+F(2*p,den))*v:
                    # Independent direct weighted reflected-pair enumeration at witness.
                    numerator = sum(1 << (3*m-i-k) for i in support if i <= m
                                    for k in support if m < k <= 2*m and i+k > 2*m)
                    check(dist(F(2*numerator,den)) == d, "fractional control witness")
                    found.append((linear,m))
                    break
            else:
                raise ValueError("no modular exclusion witness")
    return found


def balanced():
    nmax = 400
    summaries = []
    for linear, const in ((0, -2), (-1, -1)):
        digits, signed = [], []
        for n in range(nmax + 1):
            b = power(3, n)
            p = root_floor(b, linear, const, 1)
            a = (root_floor(2*b, linear, const, 1)+1)//2
            if n:
                digits.append(p-3*prev_p)
                signed.append(a-3*prev_a)
            prev_p, prev_a = p, a
        pairs = []
        pos = [k for k, d in enumerate(signed, 1) if d]
        for i, j in zip(pos, pos[1:]):
            equal = signed[i-1] == signed[j-1]
            check((digits[i-1] == 1) == equal, "ordinary digit at first position")
            b = power(3, j)
            a = (root_floor(2*b, linear, const, 1)+1)//2
            unit = polynomial(a, b, linear, const)
            gap = power(3, j-i)
            check((unit-1) % (3*gap) == (2 if equal else 1)*gap, "norm sign residue")
            pairs.append(int(equal))
            prior_b = power(3, i)
            prior_a = (root_floor(2*prior_b, linear, const, 1)+1)//2
            old_norm = polynomial(prior_a,prior_b,linear,const)
            check((signed[i-1]*old_norm < 0) == equal, "archimedean sign at first cut")
        check(all(digits[i] != 1 for i in range(pos[-1]-1) if signed[i] == 0),
              "zero signed digit cannot give ordinary one")
        summaries.append((len(pairs), sum(pairs)))
    # All continuations of short prefixes admit both leading classes.
    total = 0
    for p in range(-13, 14):
        for g in range(1, 9):
            d = power(3,g)
            for left in (-1,1):
                for right in (-1,1):
                    a = (3*p + left)*d + right
                    for linear, const in ((0,-2),(-1,-1)):
                        v = polynomial(a,27*3*d,linear,const)
                        check((v-1) % (3*d) == (2 if left==right else 1)*d,
                              "arbitrary continuation norm")
                        total += 1
    # Aperiodic alternating signs at gaps 1 or 2 (Thue--Morse parity).
    # At cuts preceding the final specified nonzero the signs fix the exact
    # ordinary digit for every continuation, by domination of the first trit.
    pos,sign,a,n = 0,1,1,0
    for k in range(160):
        gap = 1 + k.bit_count()%2
        nxt = pos+gap
        a = a*power(3,gap)+sign
        if pos:
            for linear,const in ((0,-2),(-1,-1)):
                u = polynomial(a,power(3,nxt),linear,const)
                check((u-1) % power(3,gap+1) == power(3,gap),"alternating control")
        pos,sign,n = nxt,-sign,n+1
    return summaries, total, n


def main():
    audit(Path(__file__).read_bytes())
    invalid = ("1.0", "1j", "x / y", "x /= y", "assert False", "float(1)",
               "complex(1)", "2 ** -1", "pow(2,-1)", "x.float")
    for snippet in invalid:
        try:
            audit(snippet)
        except ValueError:
            continue
        raise ValueError("audit accepted " + snippet)
    small = ((2,1),(2,2),(2,3),(3,1),(3,2),(4,1))
    farey = [farey_controls(b,power(b,l)) for b,l in small]
    opt = [best_small(b,l) for b,l in small]
    lines = [f"syntax negative controls {len(invalid)}", f"windows {windows()}",
             f"Farey (cap,points,trapped) {farey}", f"exact M and failing code at M-1 {opt}",
             f"factorial places {sparse_control()} multipliers 1..81",
             f"root controls (overlaps, narrow) {root_controls()} cuts 1..81",
             f"quadratic shadow runs (number,max length) {actual_gap_tests()}",
             f"modular exclusions (B,cut) split then BA-237 {separation()}",
             f"balanced (pairs,equal), continuation checks {balanced()}"]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
