"""Exact finite checks for the Phase 82 joint-tail note. No third-party imports."""
import json
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb
from pathlib import Path

CFG = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf8"))


def require(ok, *context):
    if not ok:
        raise ValueError(context)


def flog(x, base):
    lo, hi = 0, x.bit_length()
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if base**mid <= x:
            lo = mid
        else:
            hi = mid
    require(base**lo <= x < base**(lo+1), "log")
    return lo


def test_polynomial():
    rho = min(F(*CFG["epsilon"]), F(1, 2))
    c = 8*rho**2
    L = ceil(4/c)
    rows = list(product(range(-L, L+1), repeat=2))
    rows.remove((0, 0))

    def kernel(x, y):
        return F(max(0, L-abs(x))*max(0, L-abs(y)), L*L)

    def coeff(x, y):
        neighbors = (kernel(x+i, y+j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        return (c-2)*kernel(x, y) + sum(neighbors)/2

    margin = coeff(0, 0)
    mass = sum(abs(coeff(*h)) for h in rows)
    require(margin == c-F(2, L) and margin >= c/2, "constant")
    # Kernel product has coefficient sum L^2.
    require(mass <= 4*L**2, "mass")
    tau = margin/(2*mass)
    require(margin-tau*mass > 0, "isolation")
    print("isolation rho L rows mean mass:", rho, L, len(rows), margin, mass)
    return rho, L, rows, tau


def finite(rho, L, rows, tau):
    b, a, n = (CFG[key] for key in ("base", "start", "length"))
    require(b >= 2 and a >= 0 and 2 <= CFG["check_length"] <= n, "window")
    Q = b**(a+n-1) - b**a
    C = 12*L+1
    M = n*(C*Q)**2
    exceptional = F(3, 2*n*tau**2)
    require(exceptional < F(1, 4), "horizon")
    print("window start length Q-bits M-bits bad <=", a, n, Q.bit_length(),
          M.bit_length(), exceptional)

    # Integer Newton iteration for the positive cube root.
    den = 1 << (4*Q.bit_length()+64)
    hi = 2*den
    while True:
        lo = (2*hi + (2*den**3)//(hi**2))//3
        if lo >= hi:
            break
        hi = lo
    lo, hi = hi, hi+1
    require(lo**3 < 2*den**3 < hi**3, "cube")
    qs = [b**i-b**j for j, i in combinations(range(a, a+CFG["check_length"]), 2)]
    cases = 0
    for scale, batch in [(128, qs), (den.bit_length()-1, [Q])]:
        divisor = den >> scale
        low, high, unit = lo//divisor, (hi+divisor-1)//divisor, 1 << scale
        for h, g in rows:
            bits = [(h*low*unit, h*high*unit), (g*low**2, g*high**2)]
            lower, upper = sum(map(min, bits)), sum(map(max, bits))
            for q in batch:
                x, y = q*lower, q*upper
                p = (2*x+unit**2)//(2*unit**2)
                require(2*y < (2*p+1)*unit**2 and abs(p) <= (6*L+1)*q, "nearest")
                u, v, w = -p, q*h, q*g
                norm = u**3+2*v**3+4*w**3-6*u*v*w
                dist = max(x-p*unit**2, p*unit**2-y)
                require(norm != 0 and dist*(C*q)**2 >= unit**2, "norm", h, g, q)
                cases += 1
    print("cubic row/shift certificates:", cases)

    # Cover each cell by one observed point. The center error includes
    # the cell radius and the propagated rational enclosure width.
    grid = 8
    centers = [F(2*i+1, 2*grid) for i in range(grid)]
    sample = (F(lo, den), F(lo**2, den**2))
    approx = [F(int(x*(1 << 80)), 1 << 80) for x in sample]
    require(den > 4*(1 << 80), "rounding")
    for m in (1, 2, 3, 7):
        uncovered = set(product(centers, repeat=2))
        for i in range(a, a+32):
            radius = rho-F(1, 2*grid)-F(2*m*b**i, 1 << 80)
            points = [m*b**i*x for x in approx]
            uncovered = {t for t in uncovered if any(
                abs(x-y-round(x-y)) >= radius for x, y in zip(points, t))}
        require(not uncovered and n >= 32, "coverage", m)
    print("strict coverage on first 32 shifts for m = 1 2 3 7")

    # Two quarter-period points. Compute incomplete averages via Gaussian integers.
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for start, length in product(range(-4, 5), range(1, 25)):
        ms = range(start, start+length)
        avg = F(sum((1+roots[m % 4][0])**2+roots[m % 4][1]**2
                    for m in ms), 4*length)
        require(avg <= F(1, 2)+F(2, length), "geometric")
        if length % 4 == 0:
            require(avg == F(1, 2), "period")
    for T in CFG["prefix_lengths"]:
        scale = b**(T+20)
        require(4*1000*b**T < (F(1, 2)-rho)*scale, "prefix", T)
    print("scaled zero-prefix controls through:", *CFG["prefix_lengths"])


def limiting(L, rows):
    b = CFG["base"]
    B = 4*L**2
    # Test the separation of the escape grid and the successor rule.
    for D in range(2, 13):
        grid = sorted({F(p, q) for q in range(1, D+1) for p in range(q)})
        r = F(1, 4*(b+1)*D**2)
        require(min(y-x for x, y in zip(grid, grid[1:]+[1])) > (b+1)*r, "grid")
        require(all(b*t % 1 in grid for t in grid), "successor")

    for n in CFG["axis_lengths"]:
        D = B*b**(2*n)
        r = F(1, 4*(b+1)*D**2)
        delta = r/B
        ell = flog(2*D, b)+1
        den = b**ell
        require(r < F(1, den) < F(1, 2*D), "escape")
        samples = [[(b**i, 0) for i in range(n)], [(0, b**i) for i in range(n)]]
        missed = []
        for points in samples:
            require(all(0 in x for x in points), "axis")
            failed = set()
            for h, g in rows:
                vals = sorted((h*x+g*y) % den for x, y in points)
                gap = min(v-u for u, v in zip(vals, vals[1:]+[vals[0]+den]))
                if gap < delta*den:
                    failed.add((h, g))
            missed.append(failed)
        require(missed == [{h for h in rows if h[j] == 0} for j in range(2)], "rank")
        require(not missed[0] & missed[1], "two samples")
        M = n/delta
        require(M.denominator == 1, "interval")
        print("axes length exponent M-bits missed per sample:", n, ell,
              M.numerator.bit_length(), *map(len, missed))
    # Nonprimitive rows collide even where primitive rows separate.
    require(len({x % 6 for x in (1, 4)}) == 2 and 2*1 % 6 == 2*4 % 6, "torsion")

def trits(value, length):
    out = []
    for _ in range(length):
        value, digit = divmod(value, 3)
        out.append(digit)
    return out[::-1]


def clipped_control(k, R, q, r, length):
    # Preserve t whole numerator updates by varying the antecedent modulo Q/8 steps.
    for t in range(min(k-3, 2)+1):
        old = k-t
        size = q[old]
        step = 8*(q[k]//size)
        small = R % step
        change = ((small-R)//step * pow(3, -(r[k]-old), size//8)) % (size//8)
        require((R+step*change*pow(3, r[k]-old, q[k])) % q[k] == small, "lift")
        require(small % 8 == R % 8 and 0 < small < step, "class")
        j = flog(size, 3)-(3 if t == 0 else 4)
        require(0 < j < length and (t or small == R % 8), "clip")
        # Check the last pair with positive tail included, dominating all earlier ones.
        require(9*3**(j-1)*(small*3**length+2*q[k]) < q[k]*3**length, "pair")
        require(20*small**2*(9**j-1) < 8*q[k]**2, "loss")
        if k == CFG["last_level"]:
            print("shift depth, clipped length, section length:", t, j, length)


def stoneham():
    last, scale = CFG["last_level"], CFG["mean_scale"]
    require(last >= 8 and scale > 0, "coverage")
    q = {k: 1 << (3**k) for k in range(1, last+3)}
    d = {k: 3**k*v for k, v in q.items()}
    r = {k: flog(d[k], 3) for k in range(1, last+2)}
    end = r[last+1]
    parts = [F(0)]
    for k in range(1, last+2):
        parts.append(parts[-1]+F(1, d[k]))
    factor = 3**(end+1)
    head = int(factor*parts[-1])
    require(head == int(factor*(parts[-1]+F(2, d[last+2]))), "true digits")
    true = trits(head, end+1)
    stitch, switched = true[:r[1]], set()
    A = 1
    means = []
    print("level start stop R%8 floor(mean *", scale, ") weight carry switched")
    for k in range(1, last+1):
        a, s, Q = r[k], r[k+1], q[k]
        length = s-a
        R = A*pow(3, a-k, Q) % Q
        require(F(A, d[k]) == parts[k] and F(R, Q) == parts[k]*3**a % 1, "start")
        require(R % 8 in (1, 3), "unit")
        y = R-Q*(2*R > Q)
        start = y
        square = weight = code = 0
        for i in range(length):
            square += y*y
            stitch.append(3*(y % Q)//Q)
            c, z = divmod(3*y+Q//2, Q)
            y = z-Q//2
            require(c in (-1, 0, 1) and abs(2*y) < Q, "balanced")
            weight += abs(c)
            code = 3*code+c
            if k == last and i+1 == length//2:
                clipped = scale*square//((i+1)*Q**2)
        require(3**length*start == Q*code+y, "rounded code")
        require(weight*Q**2 <= 36*square and 8*square <= (2*weight+1)*Q**2, "energy")
        mean = F(square, length*Q**2)
        means.append(mean)
        u, rem = divmod(3**s*A, d[k])
        carry = int(rem*d[k+1]+3**s*d[k] >= d[k]*d[k+1])
        require(u+carry == head//3**(end+1-s), "carry", k)
        require(stitch[a:s] == trits(u, length), "section", k)
        w = s
        while carry and w > a and stitch[w-1] == 2:
            w -= 1
            switched.add(w)
        for i in range(a, s):
            target = 0 if i >= w else stitch[i]+int(carry and i == w-1)
            require(true[i] == target, "pivot", k, i)
        print(k, a, s, R % 8, int(scale*mean), weight, carry, s-w)
        if k >= 3:
            clipped_control(k, R, q, r, length)
        A = 1+3*Q**2*A
        next_R = A*pow(3, s-k-1, q[k+1]) % q[k+1]
        require(next_R == (pow(3, s-k-1, q[k+1])+Q**2*pow(3, length, Q)*R)
                % q[k+1], "transition")
    stitch.append(3*next_R//q[last+1])
    require(switched and len(stitch) == len(true), "suffix coverage")
    print("min of two-level maxima, scaled floor:",
          int(scale*min(map(max, zip(means, means[1:])))))
    print("last half-section start, stop, scaled floor:", r[last], (r[last]+end)//2, clipped)
    delta = [0]*9
    z = outer = 0
    for i in range(end):
        N = i+1
        z += i in switched
        actual = 3*true[i]+true[N]
        outer += actual not in (0, 8)
        delta[actual] += 1
        delta[3*stitch[i]+stitch[N]] -= 1
        J = sum(a < N for a in r.values())
        require(all(abs(v-z*((p == 0)-(p == 8))) <= 4*(J+1)
                    for p, v in enumerate(delta)), "signed", N)
        if N in ((r[last]+end)//2, end):
            print("prefix outer Z delta00 delta22:", N, outer, z, delta[0], delta[8])
    print("switched positions:", sorted(i+1 for i in switched))
    # A clipped long carry exposes both signs beyond any one-seam error.
    for count in (12, 24):
        old = trits(2*3**24-1, 25)
        new = trits(2*3**24, 25)
        require(new[1:count+1] == [0]*count and old[1:count+1] == [2]*count, "clip carry")
        for digit, sign in ((0, 1), (2, -1)):
            def pairs(word):
                return sum(word[i] == word[i+1] == digit for i in range(count))
            require(pairs(new)-pairs(old) == sign*(count-1), "signed clip")
    require(9**64*16 < 8**64*3**10, "entropy constant")
    # Exhaust one full antecedent class for the k=3 transition.
    k = 3
    length = r[k+1]-r[k]
    values = []
    for seed in range(1, q[k-1], 8):
        start = (1+3*q[k-1]**2*seed)*pow(3, r[k]-k, q[k]) % q[k]
        num = start-q[k]*(2*start > q[k])
        values.append((3**length*num+q[k]//2)//q[k])
    require(len(set(values)) == len(values), "injectivity")
    bound = sum(comb(length, j)*2**j for j in range(length//64+1))
    require(bound < len(values), "nontrivial count")
    print("level 3 compatible codes, sparse cap:", len(values), bound)


if __name__ == "__main__":
    rho, L, rows, tau = test_polynomial()
    finite(rho, L, rows, tau)
    limiting(L, rows)
    stoneham()
