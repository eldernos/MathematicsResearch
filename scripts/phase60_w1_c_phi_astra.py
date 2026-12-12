"""Exact Phase 60 Track C checks. All intervals are rational enclosures."""

import ast
from fractions import Fraction as R
from math import gcd, isqrt
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise ValueError("inexact literal")
        if any(getattr(node, key, None) in ("float", "complex")
               for key in ("id", "attr", "name", "asname", "arg")):
            raise ValueError("inexact constructor")


def frac(x):
    return x % 1


def divide(x, y):
    return R(x, y)


def ceil(x):
    return -(-x.numerator // x.denominator)


def union(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if lo >= hi:
            continue
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(hi, result[-1][1]))
        else:
            result.append((lo, hi))
    return result


def intersect(left, right):
    return union((max(a, c), min(b, d)) for a, b in left for c, d in right)


def measure(intervals):
    return sum((hi - lo for lo, hi in union(intervals)), R(0))


def preimage(intervals, multiplier):
    return union((divide(j + lo, multiplier), divide(j + hi, multiplier))
                 for j in range(multiplier) for lo, hi in intervals)


def bands(rows, denominator):
    return [(R(a, denominator), R(b, denominator)) for a, b in rows]


PHI = bands([(345, 419), (669, 709), (172, 212)], 1000)
WIDE = [(R(4, 81), R(1, 2))]
NARROW = [(R(0), R(1, 20000))]
FOUR = [
    (8, {1, 3}, bands([(647, 701)], 1000)),
    (8, {0, 2}, bands([(470, 525)], 1000)),
    (5, {1}, bands([(44, 183)], 1000)),
    (5, {2}, bands([(581, 720)], 1000)),
]


def slope(d):
    scale = 10**12
    s = isqrt(d * scale**2)
    return R(s, scale), R(s + 1, scale)


def pullbacks(d, threshold, targets, inner):
    """Branch j of sqrt(d)*t-t*t/Q in j-target; Q >= threshold."""
    low, high = slope(d)
    delta = R(1, threshold)
    ans = []
    for j in range(1, ceil(high) + 1):
        for a, b in targets:
            if inner:
                lo, hi = divide(j - b + delta, low), divide(j - a, high)
            else:
                lo, hi = divide(j - b, high), divide(j - a + delta, low)
            lo, hi = max(R(0), lo), min(R(1), hi)
            if lo < hi:
                ans.append((j, lo, hi))
    return ans


def arcs(d, threshold, targets, inner):
    return union((lo, hi) for _, lo, hi in pullbacks(d, threshold, targets, inner))


def digits(value, base, length):
    result = []
    for _ in range(length):
        value, d = divmod(value, base)
        result.append(d)
    return tuple(reversed(result))


def check_digits(intervals, base, length, required):
    mesh = base**length
    cells = set()
    for lo, hi in intervals:
        # Irrational tails are never rational cylinder boundaries.
        cells.update(range(int(mesh * lo), ceil(mesh * hi)))
    check(cells and all(required <= set(digits(w, base, length)) for w in cells),
          ("digit certificate", base, length, required))
    return len(cells)


def ppm(x):
    return int(x * 10**6)


def band_audit():
    check(measure(PHI) == R(77, 500), "three raw widths")
    cells = check_digits(arcs(5, 3**10, PHI, False), 3, 7, {0, 1, 2})
    wide = pullbacks(20, 3**4, WIDE, False)
    check([j for j, _, _ in wide] == [1, 2, 3, 4], "wide branches")
    check_digits([(l, h) for _, l, h in wide], 3, 2, {1})
    immediate = []
    odd = {}
    bad_words = {1: 0, 2: 6, 3: 2, 4: 8}
    for j, lo, hi in wide:
        for c in (0, 1):
            lift = [(divide(c + lo, 2), divide(c + hi, 2))]
            if lift[0][0] >= R(1, 3) and lift[0][1] <= R(2, 3):
                immediate.append((j, c))
            if c == j % 2:
                check_digits(lift, 3, 2, {1})
            else:
                word = bad_words[j]
                check(R(word,9) <= lift[0][0] < lift[0][1] <= R(word+1,9), "odd wide word")
                odd[j] = lift
    check(immediate == [(1, 1), (4, 0)], "first trit of phi")
    narrow = arcs(20, 3**12, NARROW, False)
    check_digits(narrow, 3, 6, {0, 1, 2})
    check_digits(preimage(narrow, 2), 3, 13, {0, 1, 2})
    print(f"ternary cells={cells} immediate={immediate} narrow horizons=6,13")
    successor = {1:3, 3:4, 4:2, 2:1}
    th = R(1,10)
    for j in (1,3,4,2):
        dest = [k for k in odd if intersect(odd[j],preimage(odd[k],3))]
        check(dest == [successor[j]], "unique odd-to-odd edge")
        real_arc, = [(l,h) for k,l,h in pullbacks(20,81,WIDE,True) if k == j]
        check(real_arc[0] < frac(2*th) < real_arc[1] and int(2*th) != j % 2,
              "limiting four-cycle in inner intervals")
        th = frac(3*th)
    check(th == R(1,10), "cycle closure")
    print("wide odd graph 1>3>4>2>1; phi rotation orbit 1,3,9,7 over 10")

    covers = []
    for inner in (True, False):
        p = arcs(5, 3**12, PHI, inner)
        w = preimage(arcs(20, 3**12, WIDE, inner), 2)
        s = preimage(arcs(20, 3**12, NARROW, inner), 2)
        even = [(divide(j % 2 + lo, 2), divide(j % 2 + hi, 2))
                for j, lo, hi in pullbacks(20, 3**12, WIDE, inner)]
        covers.append([p, union(p + w), union(p + w + s), union(p + even + s)])
    for idx, label in enumerate(("P", "PW", "PWN", "P+evenW+N")):
        values = []
        for horizon in (1, 2, 3):
            scales = [3**i for i in range(horizon)]
            lengths = [measure([item for scale in scales for item in preimage(row[idx], scale)])
                       for row in covers]
            values.append((ppm(lengths[0]), ceil(lengths[1] * 10**6)))
        print(f"phase measure per million {label} cuts 1,2,3: {values}")
    check(measure(covers[0][1]) > measure(covers[1][0]), "wide enlarges")
    check(measure(covers[0][2]) > measure(covers[1][1]), "narrow enlarges")
    check(measure(covers[0][3]) > measure(covers[1][0]), "full recurrence target enlarges")


def expanded_band(d, required, old):
    """Outward images of every bad base-four depth-five cell."""
    low, high = slope(d)
    mesh = 4**5
    bad = []
    for w in range(mesh):
        if required <= set(digits(w, 4, 5)):
            continue
        a, b = R(w, mesh), R(w + 1, mesh)
        for j in range(ceil(high) + 1):
            bad.append((max(R(0), j - high*b), min(R(1), j - low*a + a*a*R(1, 4**8))))
    occupied = union(bad)
    a, b = old[0]
    check(all(h <= a or l >= b for l, h in occupied), "old base-four cell exclusion")
    left = max(h for _, h in occupied if h <= a)
    right = min(l for l, _ in occupied if l >= b)
    wider = [(R(ceil(left*10**6), 10**6), R(ppm(right), 10**6))]
    check(wider[0][0] <= a < b <= wider[0][1] and measure(wider) > b-a, "strict enlargement")
    return wider


def base_four():
    enlarged, original, targets = [], [], []
    for d, required, old in FOUR:
        wider = expanded_band(d, required, old)
        targets.append(wider[0])
        original.append(arcs(d, 4**8, old, False))
        enlarged.append(arcs(d, 4**8, wider, True))
        print(f"base4 D={d} digits={sorted(required)} raw ppm endpoints="
              f"{ppm(wider[0][0])},{ppm(wider[0][1])}")
    for index in (0, 2):
        a, b = enlarged[index:index + 2]
        both = union(intersect(a, preimage(b, 4)) + intersect(b, preimage(a, 4)))
        x, y = original[index:index + 2]
        old = union(intersect(x, preimage(y, 4)) + intersect(y, preimage(x, 4)))
        check(measure(both) > measure(old), "strict gain for ordered two-cut test")
        required = FOUR[index][1] | FOUR[index + 1][1]
        check_digits(both, 4, 6, required)
        genuine = []
        for n in range(8,513):
            q = 4**n
            def root_floor(z):
                return isqrt(2*z*z) if index == 0 else floors(z)[0]
            r, s = [R(root_floor(z)**2 % z, z) for z in (q,4*q)]
            a1, b1 = targets[index:index+2]
            if any(l < r < h and u < s < v for (l,h),(u,v) in ((a1,b1),(b1,a1))):
                word = digits(root_floor(4**6*q)-4**6*root_floor(q),4,6)
                check(required <= set(word), "genuine ordered hit")
                genuine.append(n)
        check(genuine, "base-four genuine witnesses")
        print(f"base4 two ordered cuts digits={sorted(required)} old upper,new lower ppm="
              f"{ceil(measure(old)*10**6)},{ppm(measure(both))}; genuine n=8..512 {genuine}")


def phi_norm(p, q):
    return q*q + p*q - p*p


def floors(q):
    s = isqrt(5*q*q)
    return (q + s) // 2, s


def flags(p, s, q, n):
    r, t = R(p*p % q, q), R(s*s % q, q)
    return (n >= 10 and any(l < r < h for l, h in PHI),
            n >= 4 and WIDE[0][0] <= t <= WIDE[0][1],
            n >= 12 and t <= NARROW[0][1])


def common_factor(p, q):
    linear = 4*p - 2*q + 1
    g = gcd(phi_norm(p, q), linear)
    check(g == gcd(linear, 20*q*q - 1), "fixed resultant")
    return g


def trajectory():
    counts = [0, 0, 0]
    wide_parities = [0,0]
    outer_counts, ones = [0,0], 0
    odd_run, max_run, previous_branch = 0, 0, None
    last_two, links = None, 0
    next_branch = {1:3, 3:4, 4:2, 2:1}
    for n in range(257):
        q = 3**n
        p, s = floors(q)
        c = s - 2*p + q
        f = phi_norm(p, q)
        check(c in (0, 1) and c == (s+q) % 2 and 0 < f < 2*p-q+1, "floor bracket")
        check(5*q*q-s*s == 4*f-c*(4*p-2*q+c), "norm coupling")
        check((s*s-4*p*p-4*c*p-c*c) % q == 0, "residue coupling")
        active = flags(p, s, q, n)
        for i, hit in enumerate(active):
            counts[i] += hit
        if active[1]:
            residue = s*s % q
            j = (5*q*q-s*s+residue)//q
            p2, _ = floors(9*q)
            has_one = 1 in digits(p2-9*p,3,2)
            check(has_one == (residue % 2 == 0) == (c == j % 2), "wide parity equivalence")
            wide_parities[residue % 2] += 1
        if active[1] and s*s % q % 2:
            if previous_branch is not None:
                check(j == next_branch[previous_branch], "actual odd-run edge")
            previous_branch = j
            odd_run += 1
            max_run = max(odd_run, max_run)
        else:
            previous_branch, odd_run = None, 0
        g = common_factor(p, q)
        check((g % 11 == 0) == (n % 5 == 4 and p % 11 == 10), "marked graph state")
        if c:
            check(g == gcd(f, 5*q*q-s*s), "paired unmodded gcd")
        pnext, snext = floors(3*q)
        a = pnext-3*p
        ones += int(snext-3*s == 1)
        if a != 1:
            outer_counts[a//2] += 1
        check(ones//2 <= min(outer_counts), "companion finite count")
        if a == 2:
            if last_two is not None:
                check(gcd(last_two,g) == 1, "genuine consecutive outer return")
                links += 1
            last_two = g
        elif a == 1:
            last_two = None
        for length in (1, 2, 3, 7):
            b = 3**length
            z = b*q
            p1, s1 = floors(z)
            w, v = p1-b*p, s1-b*s
            c1 = s1-2*p1+z
            check(0 <= w < b and 0 <= v < b and v == 2*w+c1-b*c, "word transport")
            check(p1*p1 % z == (b*b*(p*p % q)+2*b*w*p+w*w) % z, "phi square")
            check(s1*s1 % z == (b*b*(s*s % q)+2*b*v*s+v*v) % z, "companion square")
            check(phi_norm(p1,z) == b*b*f+b*w*(q-2*p)-w*w, "norm transport")
            h = gcd(g, common_factor(p1, z))
            check((4*w+1-b) % h == 0 and (b*b-1) % h == 0, "cross-cut gcd")
    print(f"genuine cuts 0..256 raw P,W,N counts={counts}; wide even,odd={wide_parities}; offsets=1,2,3,7")
    print(f"genuine odd-wide maximum run={max_run}; successive 2-before-2 gcd links={links}")


def fibonacci(k):
    if k == 0:
        return 0, 1
    a, b = fibonacci(k // 2)
    c, d = a*(2*b-a), a*a+b*b
    return (d, c+d) if k % 2 else (c, d)


def pell(k):
    p, q = 1, 0
    a, b = 2, 1
    while k:
        if k % 2:
            p, q = p*a+5*q*b, q*a+p*b
        a, b = a*a+5*b*b, 2*a*b
        k //= 2
    return p, q


def power_cut(target):
    lo, hi = 0, target.bit_length()
    while hi-lo > 1:
        m = (lo+hi) // 2
        if 3**m <= target:
            lo = m
        else:
            hi = m
    return lo


def signed(k, n, minimum=R(0)):
    b, a = fibonacci(k)
    luc = 2*a-b
    q = 3**n
    p, rem = divmod(q*a, b)
    s, residual = divmod(q*luc, b)
    z, v = R(rem,b), R(residual,b)
    budget = R(2*q, b*(luc+2*b))
    minus, plus = (budget, 0) if k % 2 == 0 else (0, budget)
    margin = min(z-minus, 1-z-plus, v-2*minus, 1-v-2*plus)
    if margin <= minimum:
        return None
    check((p,s) == floors(q) and s-2*p+q == int(2*z), "signed joint floors")
    r, t = R(p*p % q, q), R(s*s % q, q)
    values = (max(min(r-l, h-r) for l, h in PHI), min(t-WIDE[0][0], WIDE[0][1]-t),
              min(t,NARROW[0][1]-t))
    return margin, values, flags(p,s,q,n)


def approximants():
    counts = [0, 0, 0]
    examples = {}
    for k in range(1, 241):
        b, a = fibonacci(k)
        luc = 2*a-b
        check(gcd(b, luc) == gcd(b, 2) and (b % 2 == 0) == (k % 3 == 0)
              and (b % 3 == 0) == (k % 4 == 0), "Fibonacci reduction")
        check(luc*luc-5*b*b == 4*(-1)**k, "Lucas norm")
        m = power_cut(b)
        gap = b-3**m
        check((3**m*a) % b == (-gap*a) % b and (3**m*luc) % b == (-gap*luc) % b,
              "same two Fibonacci moving numerators")
        for n in range(m, m+5):
            result = signed(k,n)
            if result is None:
                continue
            margin, distances, hits = result
            for i, hit in enumerate(hits):
                counts[i] += hit
                if hit and distances[i] > R(1,100) and margin > R(1,100) and m >= 10:
                    examples.setdefault((k % 2, i), (k, m, n))
    print(f"Fibonacci k=1..240 m=floor_log3(F_k) offsets 0..4 hit pairs={counts}")
    print(f"joint floor and raw margins >1/100 (parity,band): {sorted(examples.items())}")
    for k in (3,363,6155,14281):
        lead, small = pell(k)
        p, q = pell(2*k)
        b, a = fibonacci(6*k)
        check((q*2,p+q) == (b,a) and p*p-5*q*q == 1 and q == 2*lead*small,
              "identical reduced Pell numerator")
        m = power_cut(2*lead)
        t = 2*lead-3**m
        check((k*t <= 3*lead and 20*t <= small) == (k != 3), "Phase 59 moving index")
        if k != 3:
            hits = []
            reduced = q
            valuation = 0
            while reduced % 3 == 0:
                reduced //= 3
                valuation += 1
            check(q % 2 == 0 and p % (2*lead) == (-(-1)**k) % (2*lead)
                  and p % (2*small) == (-1)**k % (2*small), "Pell CRT lift")
            for offset in range(12):
                weight = 3**(m+offset)
                check(m >= valuation and 3**offset <= reduced, "inside Phase 59 grid")
                check((weight*p % q)//3**valuation == (3**(m+offset-valuation)*p) % reduced,
                      "actual saturated numerator")
                rational = R(weight*p,q)
                shorter = R(-3**offset*t*p,q) + R(3**offset*(-1)**k,small)
                check(rational-shorter == 3**offset*10*small, "short multiplier identity")
                check(frac(R(weight*a,b)) == frac(R(3**offset*(-1)**k,2*small)
                      - R(3**offset*t*a,b)), "halved moving phase")
                result = signed(6*k, m+offset, R(1,1000))
                if result:
                    for i in range(3):
                        if result[2][i] and result[1][i] > R(1,1000):
                            hits.append((offset,"PWN"[i]))
            check(hits, "moving Pell witness")
            print(f"Pell k={k} m={m} signed >1/1000: {hits}")
    check(pell(6) == (2889,1292) and fibonacci(18) == (2584,4181), "adverse seed")
    old, now, expired = [], [], []
    for n in range(14):
        z = frac(R(3**n*2889,1292))
        if R(1,8) <= z <= R(1,6):
            old.append(n)
        cert = signed(18,n)
        if cert is None:
            expired.append(n)
        elif any(cert[2]):
            now.append((n, "".join(b for b,h in zip("PWN",cert[2]) if h)))
    check(not old and 3**13 <= 1292**2 < 3**14, "old adverse horizon")
    print(f"2889/1292 cuts 0..13 old core={old} new signed raw={now} margin fails={expired}")
    for k,n in ((18,10),(18,13),(6*363,486),(6*6155,8091),(6*14281,18774)):
        q = 3**n
        p,s = floors(q)
        margin,dist,hit = signed(k,n)
        pw,sw = floors(3**7*q)
        words = ["".join(map(str,digits(num,3,7))) for num in (pw-3**7*p,sw-3**7*s)]
        check(hit[0] and set(words[0]) == set("012"), "direct seven-trit Pell witness")
        if hit[1]:
            check(("1" in words[0][:2]) == (s*s % q % 2 == 0), "adverse/wide parity witness")
        print(f"signed witness n={n} carry={s-2*p+q} words={','.join(words)} "
              f"floor,P margins ppm={ppm(margin)},{ppm(dist[0])}")
    n = 32415
    cert = signed(6*10000,n)
    check(cert and cert[2][2] and cert[1][2] > 0, "genuine narrow signed visit")
    print(f"narrow cut {n} Fibonacci k=60000 Pell k=10000 floor margin ppm="
          f"{ppm(cert[0])} raw margin ppb={int(cert[1][2]*10**9)}")


def graph(omit):
    edges = {}
    carries = (0,1) if omit == 1 else (int(omit == 0),)
    for t in range(5):
        for p in range(22):
            for c in carries:
                state = (t,p,c)
                edges[state] = []
                for a in set(range(3)) - {omit}:
                    for nxt in carries:
                        e = 2*a+nxt-3*c
                        if 0 <= e <= 2:
                            edges[state].append((a, ((t+1) % 5, (3*p+a) % 22, nxt)))
    return edges


def reachable(edges, root):
    done = {root}
    queue = [root]
    while queue:
        for _, v in edges[queue.pop()]:
            if v not in done:
                done.add(v)
                queue.append(v)
    return done


def graph_checks():
    for omit in (0,1,2):
        edges = graph(omit)
        unseen = set(edges)
        sizes = []
        while unseen:
            start = min(unseen)
            comp = reachable(edges,start)
            reverse = {s: [] for s in edges}
            for s, targets in edges.items():
                for a, v in targets:
                    reverse[v].append((a,s))
            check(comp == reachable(reverse,start), "closed strong component")
            sizes.append(len(comp))
            unseen -= comp
        allowed = sorted(set(range(3)) - {omit})
        periods = []
        for word in ((allowed[0],allowed[1]), (allowed[0],allowed[0],allowed[1])):
            h = len(word)
            value = sum(a*3**(h-i-1) for i,a in enumerate(word))
            rep = next(r for r in range(1,111) if r*h % 5 == 0
                       and value*((3**(r*h)-1)//(3**h-1)) % 22 == 0)
            c = (word[0] == 2) if omit == 1 else (omit == 0)
            s = start = (0,0,int(c))
            labels = word*rep
            for i, a in enumerate(labels):
                nc = (labels[(i+1)%len(labels)] == 2) if omit == 1 else (omit == 0)
                s, = [v for lab,v in edges[s] if lab == a and v[2] == nc]
            check(s == start, "cycle verification")
            periods.append(h*rep)
        print(f"omit={omit} vertices={len(edges)} edges={sum(map(len,edges.values()))} "
              f"SCC={sizes} two witness lengths={periods}")
    for h in range(1,257):
        b = 3**h
        w = 2*3**(h-1)
        check(16 % gcd(4*w+1-b, b*b-1) == 0, "return resultant divides 16")


def controls():
    q = 3**18
    seeds = [(2,866515340,432633965), (2,866562347,430228076),
             (3,867032840,133812365), (3,866488925,135313700)]
    for period, anchor, norm in seeds:
        rad = anchor**2+norm
        check(rad != 5*q*q and (rad-5*q*q) % (280*q) == 0, "varying quadratic")
        hits = [0,0,0]
        for offset in range(2*period+1):
            b = 3**offset
            z = b*q
            s = isqrt(b*b*rad)
            p = (z+s) // 2
            c = s+z-2*p
            check(s-b*anchor == (2*b)//(3**period-1), "surrogate word")
            check((s*s-4*p*p-4*c*p-c*c) % z == 0, "surrogate coupling")
            check((b*b*rad-s*s) % z == (-s*s) % z, "surrogate norm residue")
            check((p,s) != floors(z) and not (0 < phi_norm(p,z) < 2*p-z+1),
                  "fixed-floor rejection")
            active = flags(p,s,z,18+offset)
            for i,hit in enumerate(active):
                hits[i] += hit
            k = 6*(18+offset)
            cert = signed(k,18+offset)
            den, num = fibonacci(k)
            predicted = (z*num//den, z*(2*num-den)//den)
            check(cert and (p,s) != predicted, "signed original approximant excludes surrogate")
            g = common_factor(p,z)
            check((g % 11 == 0) == ((18+offset) % 5 == 4 and p % 11 == 10),
                  "surrogate passes modular mark")
        check(hits == [0,0,0], "all three raw tests miss throughout the surrogate")
        print(f"varying sqrt5 period={period} parity={anchor%2} raw counts P,W,N={hits}")
    for den, period in ((4,2),(13,3)):
        # Model phi itself omitting 1. The limiting companion can visit W.
        ct = []
        for j in range(period):
            phase = frac(R(3**j,den))
            comp = frac(2*phase)
            inside = lambda x,ints: any(a < x < b for a,b in ints)
            if inside(comp,arcs(20,3**12,WIDE,True)):
                ct.append(j)
            if period == 2:
                check(not inside(comp,arcs(20,3**12,WIDE,False)), "symbolic outer wide control")
            check(not inside(phase,arcs(5,3**12,PHI,False))
                  and not inside(comp,arcs(20,3**12,NARROW,False)), "symbolic outer control")
        check(ct == ([] if period == 2 else [0,2]), "wide versus omission of one")
        print(f"symbolic phi period={period} companion-wide phases={ct}")


def main():
    audit(Path(__file__).read_bytes())
    bad = ("1.0","2j","float(1)","complex(1)","x / y","x /= y","assert x",
           "builtins.float","from builtins import complex as z","from math import gcd as float")
    for example in bad:
        try:
            audit(example)
        except ValueError:
            continue
        raise ValueError(("AST control", example))
    print(f"AST exclusions passed; negative fixtures={len(bad)}")
    band_audit()
    base_four()
    trajectory()
    approximants()
    graph_checks()
    controls()


if __name__ == "__main__":
    import io
    from contextlib import redirect_stdout
    output = io.StringIO()
    with redirect_stdout(output):
        main()
    sys.stdout.buffer.write(output.getvalue().encode("ascii"))
