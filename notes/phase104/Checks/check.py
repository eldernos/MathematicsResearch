"""Finite certificates for Moving and Cancellation. Standard library only."""

from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, factorial, floor, prod


def check(condition, diagnostic):
    if not condition:
        raise ArithmeticError(diagnostic)


def log_bounds(x):
    """First 18 terms of 2 atanh(y), then a geometric tail bound."""
    y = Q(x - 1, x + 1)
    check(0 <= y < 1, f"log argument {x} outside [1,infinity)")
    lo = 2 * sum(y**i / i for i in range(1, 36, 2))
    return lo, lo + 2 * y**37 / (37 * (1 - y*y))


def unique_ceil(lo, hi):
    check(ceil(lo) == ceil(hi), f"ambiguous ceiling in [{lo},{hi}]")
    return ceil(lo)


def paths():
    # Circle of circumference 256. The arc [224,32) wraps through zero.
    def hit(y):
        return int((y - 224) % 256 < 64)

    def label(c, w):
        # Diameter <= 16, so at most one boundary. A left touch is resolved.
        return hit(c) if hit(c - w) == hit(c + w) else None

    budget = 3
    centers = {c: Q(1, 32) for c in range(0, 256, 8)}
    tail = []
    for depth in range(budget + 1):
        w = 8 >> depth
        check(centers == dict.fromkeys(range(0, 256, w), Q(w, 256)),
              f"nonuniform center paths at depth {depth}")
        uncertain = [c for c in centers if label(c, w) is None]
        tail.append(sum(centers[c] for c in uncertain))
        check(len(uncertain) == 4 and tail[-1] <= Q(6*w, 256),
              f"endpoint count at depth {depth}")
        if depth < budget:
            children = {}
            for c, mass in centers.items():
                for step, p in [(0, Q(1, 2)), (-1, Q(1, 4)), (1, Q(1, 4))]:
                    child = (c + step * (w // 2)) % 256
                    children[child] = children.get(child, 0) + mass * p
            centers = children

    # Enumerate actual stopped products, keeping repeated leaves separate.
    def leaves(box, left):
        labels = [label(*hat) for hat in box]
        if None not in labels or left == 0:
            yield box, 1, (0, 1) if None in labels else (prod(labels),) * 2
            return
        i = labels.index(None)
        c, w = box[i]
        for step, scalar in [(0, 1), (-1, Q(1, 2)), (1, Q(1, 2))]:
            child = ((c + step * (w // 2)) % 256, w // 2)
            for leaf, weight, bounds in leaves(box[:i] + [child] + box[i+1:], left-1):
                yield leaf, weight * scalar, bounds

    probes = [0, Q(63, 2), 32, Q(65, 2), Q(447, 2), 224, Q(449, 2), 255]
    values = {xy: [0, 0, 0] for xy in product(probes, repeat=2)}
    mass = gap = cost = count = 0
    for start in product(range(0, 256, 8), repeat=2):
        for box, weight, (lo, hi) in leaves([(c, 8) for c in start], budget):
            count += 1
            cost += weight
            area = weight * prod(Q(w, 256) for c, w in box)
            mass += area
            gap += (hi - lo) * area
            supports = []
            for c, w in box:
                terms = {}
                for y in probes:
                    dist = min(abs(y-c), 256-abs(y-c))
                    if dist < w:
                        terms[y] = Q(w-dist, w)
                supports.append(terms)
            for x, y in product(*supports):
                value = weight * supports[0][x] * supports[1][y]
                record = values[x, y]
                for j, multiplier in enumerate((1, lo, hi)):
                    record[j] += multiplier * value
    for (x, y), (total, lo, hi) in values.items():
        check(total == 1 and 0 <= lo <= hit(x)*hit(y) <= hi <= 1,
              f"stopped partition or bracket failed at {(x, y)}")
    # Distinct computation using T1 + T2 > budget under product length.
    resolved = [a-b for a, b in zip([1] + tail, tail)]
    exact = 1 - sum(a*b for i, a in enumerate(resolved) for b in resolved[:budget+1-i])
    check(mass == 1 and 0 < gap == exact and gap**2 * 2**budget <= 4**2,
          f"integral {mass}, leaf gap {gap}, convolution {exact}")
    check(cost <= 32**2 * 2**budget, f"excess scalar cost {cost}")
    print(f"paths: {count} leaves, {len(values)} probes, gap {gap}, scalar sum {cost}")


def grids():
    # Circumference 1024, same translation at all levels, delta = 1.
    def dist(x):
        return min(x % 1024, (-x) % 1024)

    for w in (32, 16, 8, 4):
        grid = range(2, 1024, w)
        for length in (Q(1, 2), 256, Q(2047, 2)):
            distances = [min(dist(c), dist(c-length)) for c in grid]
            check(min(distances) > 1, f"grid too close at mesh {w}, length {length}")
            for end in (0, length):
                check(sum(dist(c-end) <= w+1 for c in grid) <= 2,
                      f"three centers near translated endpoint {end} at mesh {w}")
            active = sum(d <= w+1 for d in distances)
            enlarged = sum(c < length or d <= w+1 for c, d in zip(grid, distances))
            check(active <= 4 and enlarged*w <= length + 3*w,
                  f"translated count at mesh {w}, length {length}")
        aligned = sum(min(c, 1024-c) <= w+1 for c in range(0, 1024, w))
        check(aligned == 3 > 2, f"aligned endpoint did not break two-center bound at {w}")
    print("centers: aligned endpoint has 3 neighbors, translated grid allows at most 2 per end")


def signed_weights():
    # F_2(tX) on 768 bits, X = sum(bits) - 384. Budget zero at aligned
    # endpoints of [0,1/2): every nonempty monomial has bounds [0,1].
    h, t = 768, Q(1, 128)

    def taylor(hits):
        y = t * (hits - h//2)
        return 1 + y + y*y/2

    a = taylor(0)
    b = taylor(1) - a
    c = taylor(2) - a - 2*b
    check(b < 0 < c, "Taylor bracket requires both coefficient signs")
    lower, upper = a + h*b, a + comb(h, 2)*c
    for hits in range(h+1):
        value = taylor(hits)
        check(lower <= value == a + b*hits + c*comb(hits, 2) <= upper and value > 0,
              f"Taylor reduction or sign swap failed at {hits} hits")
    actual = taylor(h//2)
    check(a > actual, "without sign exchange the putative lower value should already be too large")
    check(lower < 0 and lower**2 > actual**2,
          "two signed lower brackets should overshoot the true product")
    factors = [(lower, actual, upper), (0, 0, 0), (-1, 0, 2), (1, 1, 1)]
    for triple in product(factors, repeat=3):
        low, true, high = zip(*triple)
        loss = prod(high) - prod(true)
        telescoped = sum((high[i]-true[i])*prod(true[:i])*prod(high[i+1:]) for i in range(3))
        bound = sum((high[i]-low[i])*prod(high[:i]+high[i+1:]) for i in range(3))
        check(0 <= loss == telescoped <= bound, f"product gap failed for {triple}")
    print(f"Taylor: lower {lower}, squared {lower**2} > {actual**2}, 64 telescopes including zeros")
    # With an empty arc the centered count and the power mark vanish
    # identically, including their tight brackets. Ordinary z is exp(0).
    v = Q(0)
    centered = [int(Q(y, 32) < v) - v for y in range(32)]
    mark = Q(sum(x**2 for x in centered), 32)
    z = 1
    check(mark == 0 and prod([z, mark, z])/z**3 == 0, "empty-arc replacement did not vanish")
    print(f"empty arc: ordinary z={z}, marked mean={mark}, normalization by the mark is undefined")


def costs():
    # Symmetric multilinear expansion by binomial inversion, grouped by degree.
    h, t = 7, Q(1, 128)

    def expansion(values):
        coeff = [sum((-1)**(j-i)*comb(j, i)*values[i] for i in range(j+1))
                 for j in range(h+1)]
        for i in range(h+1):
            check(sum(comb(i, j)*coeff[j] for j in range(i+1)) == values[i],
                  f"multilinear reconstruction at weight {i}")
        return (max(j for j, a in enumerate(coeff) if a),
                sum(comb(h, j)*abs(a)*32**j for j, a in enumerate(coeff)))

    x = [Q(i) - Q(h, 3) for i in range(h+1)]
    f = [sum((t*y)**j / factorial(j) for j in range(5)) for y in x]
    q = [(y/2)**2 for y in x]
    df, cf = expansion(f)
    dq, cq = expansion(q)
    degree, cost = expansion([a*b for a, b in zip(f, q)])
    check((df, dq, degree) == (4, 2, 6) and cost <= cf*cq,
          "binary reduction lost degree or weighted submultiplicativity")
    check(cf <= sum((t*33*h)**j / factorial(j) for j in range(5)) and cq <= Q(33*h, 2)**2,
          "power cost exceeds centered-count majorant")

    # Actual parameters for a late, truncated block. Compare constant and
    # log(x_L) coefficients separately in D + (D+k) log(x_L).
    L, eps = 2**20, Q(1, 1000)
    m = L+5
    P = eps**2*m
    D, k = 2*ceil(50000*P), 2*ceil(50*P)
    check(L > eps*m and m-2-L+1 == 4 and 1 <= P and 100000*P <= D <= 100002*P
          and 100*P <= k <= 102*P, "late block or ceiling estimates failed")
    ratio = L/(eps*m)
    check(264*eps*L/D <= ratio and 33*ratio/1000 <= ratio and D+k <= 10**6*P,
          "FQ logarithmic cost exceeds A")
    # e < 3 < 4 for Taylor and 3^8 < 10^4 for the even moment.
    check(3*8000*P/(D+1) < Q(1, 4) and D+1-16000*P >= 100*P,
          "Taylor remainder cannot pay exp(-100P)")
    check(k/(2*1000**2*P) < Q(1, 10000) and 3**8 < 10000 and 8*k-32*P-2 >= 200*P,
          "Cauchy-Schwarz cost cannot pay exp(-100P)")
    check(1600**2 > 5*(680+35)**2 and 1600-1360 == 240
          and 10**18 > 5*(320*10**6+50)**2, "last-block exponent margins")
    lo, hi = log_bounds(2)
    check(1-8*lo <= -4 and 1+18*hi <= 20, "bracket gap or norm conversion for A >= 1")
    # A single large m for which the common early/late overhead is small.
    check(400*(1024*hi)**5/2**512 + 640/(1024*lo) <= 10, "eta at m=2^1024")
    print(f"costs: reduced degree {degree}, late block h=4, D={D}, k={k}, D+k={D+k}")


def tilt():
    eps, rho = Q(1, 1000), Q(1, 2)
    left, right = Q(49966, 100000), Q(49967, 100000)
    for p, sign in [(left, -1), (right, 1)]:
        q = p + eps
        lo, hi = log_bounds(q*(1-p)/(p*(1-q)))
        stationary = eps/(p*(1-p))
        check((hi < stationary if sign < 0 else lo > stationary),
              f"entropy derivative sign unresolved at p={p}")
        check(4*eps <= stationary <= 16*eps/3, f"stationary tilt at p={p}")
    beta = rho/32
    a = beta*eps/32
    check(64*eps**2 <= rho and 0 < 4*eps+beta*eps-a
          and 16*eps/3+beta*eps+a <= 8*eps, "adjacent tilt range")
    check(Q(3, 4)/(1-8*eps) < Q(4, 5) and min(Q(3, 16), Q(4, 25)) >= Q(1, 8)
          and beta*eps/8-a > beta*eps/16, "curvature or strict band slack")
    cap = 2/(1-4*eps**2) + 2*beta + beta/4
    check(cap < 2+rho/2 and (a*a/8-a*a)/2 == -Q(7, 16)*(rho/1024)**2*eps**2,
          "score cap or omitted band exponent")
    print(f"tilt: derivative changes from - to + on ({left},{right}), cap/eps^2 <= {cap}")


def groups(length, minimum):
    """Full groups with the trailing remainder absorbed, including one group."""
    full, extra = divmod(length, minimum)
    if full == 0:
        return [length]
    return [minimum]*(full-1) + [minimum+extra]


def progressions():
    lo, hi = log_bounds(2)
    N, eps = 2**48, Q(1, 1024)
    S = N*eps**2
    check(S >= 20000*(48*hi)**2, "two-logarithm cutoff missed")
    check([groups(n, 4) for n in (3, 4, 5, 8, 11)] == [[3], [4], [5], [4, 4], [4, 7]],
          "remainder absorption or intact group failed")
    # b=2^z, represented by z only. Verify coverage in residue coordinates.
    for z in (1, 1920, 2**28, 2**29):
        if z*lo > S:
            check(z >= 20*48, "whole row missed bandwidth")
            print(f"progressions: log2(b)={z}, whole row above cutoff")
            continue
        check(z*hi <= S, f"ambiguous partition regime for log2(b)={z}")
        d = ceil(Q(40*48, z))
        u = z+6*48
        minimum = unique_ceil(2*u*lo/eps**2, 2*u*hi/eps**2)
        check(d*z >= 40*48 and (d-1)*z < 40*48, f"wrong step {d}")
        least = ceil(2*u*hi/eps**2)
        greatest = floor(5*d*z*lo/eps**2)
        total = blocks = 0
        for residue in range(d):
            length = (N-1-residue)//d+1
            sizes = groups(length, minimum)
            split = length > minimum
            start = residue
            for size in sizes:
                check((split and minimum <= size < 2*minimum and least <= size)
                      or (not split and size == N), f"invalid split size {size}")
                check(size <= greatest and start % d == residue and start+(size-1)*d < N,
                      f"scale or original progression start {start} failed")
                start += size*d
                total += size
                blocks += 1
            check(start >= N, f"missing tail in residue {residue}")
        check(total == N, f"covered {total} of {N} times")
        print(f"progressions: log2(b)={z}, d={d}, minimum={minimum}, blocks={blocks}")


def offsets():
    N, eps, rho = 2**120, Q(1, 1024), Q(1, 2)
    lo, hi = (120*x for x in log_bounds(2))
    r = unique_ceil(lo, hi)
    ell = unique_ceil(lo**5, hi**5)
    S, c = N*eps**2, Q(7, 16)*(rho/1024)**2
    cutoff = max(40, 3200*3**50, 110/rho, 5/c)
    check(S >= cutoff*hi, "single-logarithm cutoff missed")
    check(max(-8, -9, -c*cutoff, 47-rho*cutoff/2, 2-rho*cutoff)+1 <= -4,
          "post-grid exponent exceeds -4")
    check(N*eps-2-ell-Q(3, N) >= N*eps/2 and (1600**2)*ell*Q(2, 3) >
          (2*r*(1+6*hi)+60*hi)**2, "small-base offset loss or Fourier saving")
    n, slack = N-r-1, rho*eps/512
    threshold = N*(Q(1, 2)+eps)
    check(n*slack > r+1 and n >= N//2 and S*r >= hi**2,
          "forcing offset loses too many hits")
    check(ceil(threshold) == threshold < floor(threshold)+1 <= ceil(n*(threshold/N+slack)),
          "strict threshold or omitted sites charged incorrectly")
    check(floor(n*(threshold/N))+1 < threshold,
          "a strict excess at the shortened length should be insufficient here")
    # Offset toy power with cancellation. Coefficients of (sum_i (e_i+e_-i))^4.
    modes = [sign*2**i for i in range(3, 6) for sign in (-1, 1)]
    frequencies = [sum(term) for term in product(modes, repeat=4)]
    check(0 in frequencies and min(abs(x) for x in frequencies if x) == 8
          and all(x % 8 == 0 for x in frequencies), "offset divisibility or zero mode lost")
    # At the smaller scale 40r test just the exponent, without invoking
    # the single-logarithm theorem or its much larger cutoff.
    scale = 40*r
    check(scale < lo**2 and scale*r >= hi**2,
          "resetting the first block to time 2 should lose the N^-9 estimate")
    print(f"offsets: r={r}, ell={ell}, toy fourth power has {frequencies.count(0)} zero terms")
    print(f"strict: equality {threshold} passes, first forcing count {floor(threshold)+1}")


def schedules():
    # A logical countermodel: declare an exception whenever N epsilon^4 <= 1.
    # Only finitely many N are exceptional at any fixed positive epsilon.
    for k in (10, 12, 16, 20):
        N, eps = 2**(4*k), Q(1, 2**k)
        onset = floor(eps**-4)+1
        check(N*eps**4 == 1 and N < onset and onset*eps**4 > 1
              and N*eps**2 > (4*k)**2, f"diagonal exception missed at k={k}")
    # Disjoint bad events on N^2 equally weighted atoms.
    N = 32
    bad = [{j} for j in range(N)]
    one, union = Q(len(bad[0]), N*N), Q(len(set.union(*bad)), N*N)
    check(one < union == N*one, "grid union did not require its full cardinality")
    print(f"onset: 4 diagonal exceptions before fixed onsets, grid probability {one} -> {union}")
    start = 4
    for _ in range(5):
        end = start**2-1
        root = 2**((start.bit_length()-1)//2)
        check(root**2 == start, f"invalid step square root at {start}")
        now = Q(end, root)
        frozen_next = Q(end+1, root)
        moving_next = Q(end+1, start)
        # Increasing inside each step. All subsequent step minima increase.
        check(moving_next == start < now < frozen_next and moving_next < start**2,
              f"frozen and moving future scales conflated at {end}")
        print(f"step: N={end}, scale={now}, next minimum={moving_next}")
        start = end+1


def orbit():
    b, modulus, N = 1001, 10**6, 1000
    points = [Q(pow(b, i, modulus), modulus) for i in range(N+1)]
    check(points[:N] == [Q(1+N*i, modulus) for i in range(N)] and points[N] == points[0],
          "modular orbit differs from the equally spaced row")

    def star(row):
        return max(max(Q(i+1, len(row))-x, x-Q(i, len(row))) for i, x in enumerate(sorted(row)))

    full, even, future = map(star, (points[:N], points[:N:2], points))
    eps = Q(1, N)
    check(full <= eps < min(even, future), "local failure or later failure did not separate")
    check(sum(x < eps for x in points[:N]) == 1 and points[0] < eps <= points[1],
          "half-open arc membership failed")
    print(f"star: full {full} passes, even progression {even} and next horizon {future} fail")


def dependence():
    # Bases 2 and 4 have a common power. Average over independent shifts
    # on one common 64-point sample, then compare to two independent samples.
    def hit(x, multiplier, shift):
        return int((multiplier*x + shift) % 64 < 32)

    shifts = (-8, 8)
    common = Q(sum(hit(x, 2**4, u)*hit(x, 4**2, v)
                   for x in range(64) for u, v in product(shifts, repeat=2)), 64*4)
    separate = prod(Q(sum(hit(x, b, u) for x in range(64) for u in shifts), 128)
                    for b in (2**4, 4**2))
    check(common == Q(3, 8) > separate == Q(1, 4), "shared and independent samples conflated")
    print(f"shared sample: joint {common}, artificial independence {separate}")

    # One Fejer component. The Gram matrix is a convex combination of
    # identity and the overlap Gram matrix of translated interval indicators.
    R, weight = 3**4, Q(1, 16)
    xi = [9*u+27*v for u, v in product(range(2), repeat=2)]
    rows = [set(range(x, x+R)) for x in xi]
    total = 0
    for i, j in product(range(4), repeat=2):
        d = abs(xi[i]-xi[j])
        entry = (1-weight)*(i == j) + weight*Q(len(rows[i] & rows[j]), R)
        check(entry == (1 if i == j else weight*(1-Q(d, R))), f"Fejer entry {i},{j}")
        check(i == j or (9 <= d <= R//2 and entry >= weight/2), "Gram separation or floor")
        total += entry
    check(total/4 >= 1+3*weight/2 > 1, "constant-vector Rayleigh bound")
    print(f"Fejer: 4 separated frequencies, Rayleigh quotient {total/4}")


if __name__ == "__main__":
    paths()
    grids()
    signed_weights()
    costs()
    tilt()
    progressions()
    offsets()
    schedules()
    orbit()
    dependence()
