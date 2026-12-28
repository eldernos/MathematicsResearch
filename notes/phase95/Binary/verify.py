"""Phase 95 F2. Weighted scores and period obstructions. Census adapted from GF-682."""
import ast
import sys  # Force LF stdout on Windows as well as Unix.
from bisect import bisect_left
from fractions import Fraction as F
from math import gcd
from pathlib import Path

I = (F(363204619577674, 1 << 50), F(363204619577687, 1 << 50))
J = (F(640229913544984, 1 << 50), F(640229913545000, 1 << 50))
T = F(167809, 520192)


class Invalid(ValueError):
    pass


def check(test, label):
    if not test:
        raise Invalid(label)


def reject(label, fn, *args):
    try:
        fn(*args)
    except Invalid as exc:
        check(str(exc) == label, "unexpected rejection")
        return
    raise Invalid("accepted corruption " + label)


def audit(src):
    check(b"\r" not in src and src.endswith(b"\n"), "line endings")
    for node in ast.walk(ast.parse(src)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "unsafe syntax")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in ("float", "complex"), "literal")
        if isinstance(node, ast.Name):
            check(node.id not in ("float", "complex"), "constructor")


def order(d):
    check(d > 0 and d % 2, "odd modulus")
    x, i = 2 % d, 1
    while x != 1 % d:
        x, i = 2*x % d, i+1
    return i


def graph(t, offsets=(0, -2, 0, -4, -2)):
    """Six affine pieces after splitting the second row at the wrap."""
    h = 1+t
    alpha, beta = (3-7*t)*F(1, 5), (4108699+83543707*t)*F(1, 28760941)
    e = (0, 2*t, 4*t, h, 1+3*t, 2)
    cuts = (*e[:2], 2-h, *e[2:])
    bounds = {0: (alpha+h-4, alpha), 4: (alpha, beta), 2: (beta, alpha+h)}
    for j, (i, dest) in enumerate(zip((0, 1, 1, 2, 3, 4), (3, 4, 0, 0, 1, 2))):
        left, right = cuts[j:j+2]
        k = (4, 0, 2, 0, 0)[i]
        lo, hi = bounds[k]
        x = alpha+offsets[i]
        check(lo <= x+left < x+right <= hi, "branch")
        shift = h-2*int(j >= 2)
        check(e[dest] <= left+shift < right+shift <= e[dest+1], "image")
        check(x+h-k == alpha+shift+offsets[dest], "lift")
    return e


def rotation(a, q, sign=1):
    e = graph(F(a, q))
    f = gcd(a+q, 2*q)
    Q, v = 2*q//f, (a+q)//f
    n = sign*pow(v, -1, Q) % Q
    E = (1 << Q)-1
    check(Q > 5 and n*v % Q == 1, "inverse")
    edges = [int(x*F(Q, 2)) for x in e]
    check(all(2*k == x*Q for x, k in zip(e, edges)), "alignment")
    lo, mid, hi = edges[1:4]
    # Visit every phase cell once. Bits in the first and third rows are 1.
    base = b"1"*lo + b"0"*(mid-lo) + b"1"*(hi-mid) + b"0"*(Q-hi)
    word = int(bytes(base[i*v % Q] for i in range(Q)), 2)

    def rotate(num, shift):
        k = shift % Q
        return ((num << k) & E) | (num >> (Q-k))

    def cell(j):
        return rotate(word, n*j)

    check(word-cell(-1) == 5 << (Q-5), "seam")
    check((32*(cell(1)-word)-5*(1 << n)) % E == 0, "transport")
    check(gcd(word, E) == gcd(5, E), "word denominator")
    return Q, n, E, cell


def lift(residue, d):
    # One reduced four-bit preperiod for each pointed primitive cycle.
    a = max(residue+j*d for j in range(16)
            if (residue+j*d) % 2 and 16*d < 5*(residue+j*d)
            and 3*(residue+j*d) < 16*d)
    check(a % d == residue and gcd(a, 16*d) == 1, "pointed cycle")
    return a


def sweep(a, p, d, P, error=0):
    """Sorted visits. Units are 1/q for positions and 1/(B*2^p) for weights."""
    B, q = (1 << P)-1, d << p
    check(0 < a < q and gcd(a, q) == 1, "reduction")
    check(d > 1 and order(d) == P, "period")
    visits = []
    for i in range(p+P):
        x = (a << i) % q
        weight = B << (p-i) if i < p else 1 << (P+p-i)
        check(q//gcd(x, q) == d << max(0, p-i), "visit denominator")
        check((weight*x) % (1 << p) == 0, "scaled product")
        visits.append((x, i, weight + (error if i == p else 0)))
    visits.sort()
    check(len({x for x, _, _ in visits}) == p+P, "distinct")
    check(sum(w for _, _, w in visits) == B << (p+1), "mass")
    check((a << (p+P)) % q == (a << p) % q, "cycle")
    return visits


def powers(Q, n, D, K, b, c):
    # Keep all exponents reduced before forming the integer.
    return ((K-c) << (n*D % Q)) + (c << (n*(D+1) % Q)) - (K-b) - (b << n)


def largest_gap(Q, n, D):
    js = sorted(i*n % Q for i in (0, 1, D, D+1))
    return max(y-x for x, y in zip(js, js[1:]+[js[0]+Q]))


def grid_test(Q, n, D, K, b, c, j, E, cell, error=0):
    f = powers(Q, n, D, K, b, c)
    hit = (5*f) % E == 0
    if Q <= 256 or hit or error:
        # Compare with the untransformed exact integral, including full turns.
        if D == Q and Q > 256:
            full = E*bin(cell(0)).count("1")
            check(f == 0 and b == c, "complete turn")
            total = K*full+error
        else:
            total = K*sum(cell(j+k) for k in range(D))-b*cell(j)+c*cell(j+D)+error
            check((32*pow((1 << n)-1, 2, E)*total
                   -5*(1 << (n*(j+1) % Q))*f) % E == 0, "four powers")
        check((total % E == 0) == hit, "integral")
        return hit, total
    return hit, None


def integral_test(P, Q, n, D, K, b, hit):
    g = gcd(D, Q)
    if P+6+g <= (Q+1)//2:
        check(not hit, "integral exclusion")
    if Q <= 256:
        V = ((1 << Q)-1)//((1 << g)-1)
        short = K-b+(b << n) if 2*n <= Q else b+((K-b) << (Q-n))
        check(hit == (5*short % V == 0), "factorization")


def drift_sign(z, E, below, P):
    v = P*z-below*E
    return (v > 0)-(v < 0)


def scan(a, p, d, P, counts):
    q, B = d << p, (1 << P)-1
    K = 10*B
    visits = sweep(a, p, d, P)
    Q, n, E, cell = rotation(a, q)
    factor = 5*Q//q
    # Store B*q*L and -B*q*beta. Derive both from the entire sweep.
    tilt = sum(w*(x-q) for x, _, w in visits) >> p
    intercept = 0
    pieces = []
    points = [x*E for x, _, _ in visits]
    cyclic = [x*E for x, i, _ in visits if i >= p]
    for k in range(len(visits)+1):
        Y = factor*tilt-(Q//q)*B*(3*q-7*a)
        j, b = divmod(Y, K)
        check((tilt-P*a) % d == 0 and (n*b-10*P) % d == 0, "tilt residue")
        if d % 5 == 0:
            check(b % 5 == 0 and (n*(b//5)-2*(P+7*(B//5))) % d == 0,
                  "corrected tilt")
        z = cell(j)
        rank = bisect_left(points, z*q)
        on_visit = rank < len(points) and points[rank] == z*q
        below = bisect_left(cyclic, z*q)
        sign = drift_sign(z, E, below, P)
        inside = 0 < Y*q < K*Q*a and b != 0
        placed = rank == k and not on_visit
        pieces.append((tilt, intercept, j, b, z, below, sign, inside, placed))
        if k < len(visits):
            x, _, weight = visits[k]
            tilt += d*weight
            intercept += (weight*x) >> p

    counts[0] += 1
    for r, (L, U, j, b, z, below, sign, inside, placed) in enumerate(pieces):
        A = C = count = pre = 0
        for s in range(r+1, len(pieces)):
            x, i, weight = visits[s-1]
            if i < p:
                A += 1 << (p-i)
                pre += 1
            else:
                C += 1 << (P+p-i)
                count += 1
            R, V, k, c, zz, above, other, entered, located = pieces[s]
            D = k-j
            length = K*D+c-b
            check(R-L == d*(B*A+C) and length == factor*(R-L), "length")
            check((b == c) == (C % (B//d) == 0), "divisibility")
            check((V-U-count*a) % d == 0 and (V-U-pre) % 2 == 0, "counts")
            check(visits[r][0]*(R-L) <= (V-U)*q <= x*(R-L), "barycenter")
            hit, total = grid_test(Q, n, D, K, b, c, j, E, cell)
            if d < B:
                check(hit == (r == 0 and s == len(visits)), "finite hit census")
            if b == c:
                integral_test(P, Q, n, D, K, b, hit)
            if D == 1 and 5*length << (Q//2) < E:
                check(not hit, "one boundary")
            if hit and 0 < D and 32*(D+1) <= Q and b and c:
                check(largest_gap(Q, n, D) < P+6, "gap exclusion")
            fit = inside and entered and placed and located
            if not p and inside and entered and d < B:
                weighted(a, d, P, Q, n, E, cell, pieces[r], pieces[s], hit, fit, opposite=fit and sign*other < 0)
            if fit:
                check(zz > z and above-below == count, "drift count")
                check(P*(zz-z)-count*E == (P*zz-above*E)-(P*z-below*E),
                      "drift difference")
            opposite = fit and sign*other < 0
            if opposite:
                print("opposite", a, q, "pieces", r, s, "pre/cyc", pre, count,
                      "D", D, "b", b, "c", c, "four-power", int(hit))
            balanced = hit and total == factor*(V-U)*E
            if balanced:
                check((count*E-P*(zz-z)) % d == 0, "merge count")
            for idx, yes in enumerate((True, b == c, hit, fit, opposite,
                                       opposite and hit, opposite and balanced), 1):
                counts[idx] += int(yes)


def cycles():
    totals = [[0]*8 for _ in range(2)]
    for P in range(2, 13):
        B = (1 << P)-1
        divisors = [d for d in range(3, B, 2) if B % d == 0 and order(d) == P]
        rows = [[0]*8 for _ in range(2)]
        for d in divisors:
            for a in range(1, d):
                if gcd(a, d) != 1:
                    continue
                scan(lift(a, d), 4, d, P, rows[0])
                if d < 5*a and 3*a < d:
                    scan(a, 0, d, P, rows[1])
        for total, row in zip(totals, rows):
            for j, val in enumerate(row):
                total[j] += val
        print("P", P, "divisors", len(divisors), "pointed", rows[0][0],
              "pure", rows[1][0], "pairs", rows[0][1]+rows[1][1])
    print("cuts pairs integral four-power placed opposite joint balanced")
    print("lift", *totals[0])
    print("pure", *totals[1])
    check(totals == [[2998, 382284, 82191, 2998, 87, 0, 0, 0],
                     [400, 28750, 4953, 400, 14, 3, 0, 0]], "cycle census")


def arithmetic():
    # Elementary replacement for a primitive-divisor argument.
    for h in range(32, 81):
        for j in range(1, h):
            f = ((1 << h)-1)//((1 << gcd(j, h))-1)
            for P in range(1, 2*h+1):
                check((10*((1 << P)-1)) % f or P % h == 0, "period transfer")
    # The short shift reduction includes a missing prime 5 and odd orders.
    exceptional = geometric = shared = 0
    for d in range(3, 801, 2):
        P = order(d)
        g = gcd(P, d)
        d0 = d//gcd(d, 5*P)
        P0 = order(d0)
        check(P % P0 == 0, "projection")
        for h in range(1, P+1):
            if P % h or gcd(h, d) != 1:
                continue
            check(h <= P//g, "coprime divisor")
            if h <= P0:
                continue
            check(d == 5*g*d0 and d0 % 5 != 0, "lost five")
            if h % 4:
                check((2*P0) % h == 0, "odd order bound")
            exceptional += 1
        # Test the normalized geometric sum at every prime of d.
        for r in range(3, d+1, 2):
            if d % r or any(r % j == 0 for j in range(2, r) if j*j <= r):
                continue
            power = 1
            while P % (power*r) == 0:
                power *= r
            for h in range(1, P+1):
                if P % h or pow(2, h, r) != 1:
                    continue
                geometric += 1
                shared += int(h % r == 0)
                S = ((1 << P)-1)//((1 << h)-1)
                check((h*S-P) % (power*r) == 0, "geometric sum")
            if r == 5:
                B = (1 << P)-1
                check((4*(B//5)-3*P) % (power*5) == 0 and
                      (2*P+7*(B//5)) % (power*5) != 0, "five correction")
        if 4*P > d:
            # Possible high-order shapes are prime powers or two prime factors.
            primes = []
            ph = rest = d
            for r in range(3, d+1, 2):
                if rest % r == 0:
                    primes.append(r)
                    ph -= ph//r
                    while rest % r == 0:
                        rest //= r
            check(len(primes) <= 2 and ph % P == 0 and ph//P <= 3, "index")
            if len(primes) == 2:
                check(ph == 2*P, "two primes")
            if len(primes) == 1 and d != primes[0]:
                r = primes[0]
                check(P % r == 0 and pow(2, d, r) != 1, "odd singleton")
                if 2*P > d:
                    check((pow(2, 2*d, r) == 1) == (r == 3), "even singleton")
            for Q in (d, 2*d):
                if Q >= 4*P or primes == [3]:
                    continue
                if any(P % r == 0 and pow(2, Q, r) != 1 for r in primes):
                    continue
                check(gcd(P, d) == 1 and all(d % (r*r) for r in primes),
                      "singleton denominator")
                check(gcd(P, Q) == Q//d, "singleton period overlap")
                check(gcd((1 << P)-1, ((1 << Q)-1)//((1 << (Q//d))-1)) == 1,
                      "singleton multiplicity")
            if 2*P > d:
                check(len(primes) == 1 and ph == P, "large order")
    check((geometric, shared) == (1828, 364), "shared divisor coverage")
    print("Fact (8) triples", geometric, "including prime dividing H", shared)
    check(exceptional > 0, "fifth cases")
    print("Period transfer 32..80 | odd moduli 3..799 | lost-five cases", exceptional)


def clearance():
    for t in I:
        graph(t)
        alpha = (3-7*t)*F(1, 5)
        mid = F(1496319, 8258048)
        check(alpha < mid-F(1, 1 << 36) and mid+F(1, 1 << 36) < alpha+2*t,
              "entry")
    for h in range(1, 61):
        lo, hi = [h*(1+t)*F(1, 2) for t in I]
        check(lo//1 == hi//1 and min(lo % 1, 1-hi % 1) > F(1, 10000),
              "quarter clearance")
    check(3*32+8 < (1 << (32-3)) and 32 < 1040384 < 66068480, "one-cell scale")
    check(50*((1 << 32)-1) < (1 << 38)-1, "carry width")
    print("Localization: entry, 60 quarter-turn distances, short-length bounds")


def model(Q, n, D, P, b, c):
    K, E = 10*((1 << P)-1), (1 << Q)-1
    check(0 < b < K and 0 < c < K, "offset")
    check(5*powers(Q, n, D, K, b, c) % E == 0, "model powers")
    check(largest_gap(Q, n, D) >= P+6, "model gap")


def collisions(delta=0):
    # Positive collisions of the four powers alone, without the tilt residue.
    for a, d, P, h, m, D, swap in (
        (105, 107, 106, 53, 45, 17, False),
        (145, 139, 138, 46, 27, 24, True),
    ):
        Q, n, E, cell = rotation(a, 4*d)
        K = 10*((1 << P)-1)
        check(order(d) == P and 32*(D+1) <= Q, "model period")
        S = K//((1 << h)-1)
        if swap:
            r, s = h-m, m
            b, c = S*((1 << r)-1) << s, S*((1 << s)-1) << r
            check((1 << r)*(K-b) == c and (1 << s)*(K-c) == b, "exchange")
        else:
            b, c = S*((1 << m)-1)+(1 << m), 1
        model(Q, n, D, P, b+delta, c)
        check((n*b-10*P) % d or (n*c-10*P) % d, "model tilt")
        check(grid_test(Q, n, D, K, b, c, 0, E, cell)[0], "model integral")


def controls():
    # Every full denominator at P=6..12 with one pure cut in the graph window.
    for P in range(6, 13):
        d = (1 << P)-1
        a = next(a for a in range(d//5+1, d) if gcd(a, d) == 1 and 3*a < d)
        counts = [0]*8
        scan(a, 0, d, P, counts)
        check(counts[1] == counts[2] and P+6 <= d//4, "full denominator")
    # Actual sweep at 5/12. A mesh crossing need not give a distinct tilt.
    visits = sweep(5, 2, 3, 2)
    for left, expected in ((F(9, 20), []), (F(2, 5), [0])):
        right = F(11, 20)
        indices = [i for x, i, _ in visits if left < F(x, 12) < right]
        check(indices == expected, "mesh visits")
        for z in (left, right):
            check(sum(i >= 2 and F(x, 12) < z for x, i, _ in visits) == 1,
                  "mesh rank")
        check(left < F(1, 2) < right, "mesh drift")
    x, seen = T, set()
    while x not in seen:
        seen.add(x)
        x = (2*x) % 1
    check(all(not J[0] <= x <= J[1] for x in seen), "same piece")
    # A true tie outside the graph range with the wrong drift signs.
    check(F(2, 7) < F(1, 3) < F(4, 7) < F(2, 3) and
          drift_sign(2, 7, 0, 2) == drift_sign(4, 7, 1, 2) == 1, "twins")
    collisions()
    print("Controls: 7 full denominators, same piece, mesh, twins, 2 power collisions")


def moment(j, D, h, n):
    """Sum i*2^(n*i-5 mod Q) modulo 2^h-1, grouping cells by i mod h."""
    g = (1 << h)-1
    value = 0
    for r in range(h):
        start = j+1+(r-j-1) % h
        count = (j+D-start)//h+1
        progression = count*start+h*count*(count-1)//2
        value += progression << ((n*r-5) % h)
    return value % g


def reconstruct(B, E, g, re, rb, approx):
    """Recover the unique numerator in the one-sided approximation window."""
    ell = gcd(B, E//g)
    check((rb-re) % (g*ell) == 0, "incompatible residues")
    step = B*E//ell
    k = (rb-re)//(g*ell)*pow(E//(g*ell), -1, B//ell) % (B//ell)
    residue = re+E*k
    value = approx-(approx-residue) % step
    check(4*(approx-value) < step, "tail window")
    return value


def verify_gap(observed, exact):
    check(observed == exact, "weighted score")


# All counts below are for strict row-zero tilts in the pure model.
stats = [0]*9
opposites = []


def weighted(a, d, P, Q, n, E, cell, left, right, hit, fit, opposite):
    B = (1 << P)-1
    K, f = 10*B, 5*Q//d
    L, U, j, b, z = left[:5]
    R, V, k, c, zz = right[:5]
    D = k-j
    h = gcd(P, Q)
    g = (1 << h)-1
    ell = gcd(B, E//g)
    check((Q//h) % ell == 0, "lift multiplicity")
    M = d.bit_length()+ell.bit_length()+2
    v = Q*(a+d)//(2*d)
    # Direct cell integral, independent of the moment and truncated evaluation.
    total = K*sum(cell(i) for i in range(j, k))-b*z+c*zz
    check(total % f == 0, "row integral")
    F0 = E*(V-U)-total//f
    # Direct kink formula with exact, positive distance weights.
    base = E*(V-U)-(R-L)*z
    exact, J = base, 0
    for i in range(j+1, k+1):
        m = -n*i % Q
        e = Q-5-m
        check(e >= 0 and cell(i)-cell(i-1) == 5 << e, "seam jump")
        distance = 5*R-B*(3*d-7*a+10*d//Q*i)
        check(0 < distance < 5*(R-L), "kink distance")
        exact -= distance << e
        J += i << e
    verify_gap(exact, F0)
    # Resolve the two residues without summing the D jumps.
    X = 1 << n
    re = -5*pow(X, j+1, E)*powers(Q, n, D, K, b, c)
    re = re*pow(32*f*(X-1)**2, -1, E) % E
    check(re == exact % E and hit == (re == 0), "E residue")
    grouped = moment(j, D, h, n)
    check(grouped == J % g, "folded moment")
    check((zz-z) % 5 == 0, "jump divisibility")
    sig = E*(V-U)-R*zz+L*z
    rb = (sig+B*((3*d-7*a)*((zz-z)//5)+(10*d//Q)*grouped)) % (B*g)
    check(rb == exact % (B*g) and sig % B == exact % B, "sweep residue")
    # Enumerate rotation times, not cell indices, for the short correction.
    approx = base
    for m in range(min(M, Q)):
        i = -m*v % Q
        if j < i <= k:
            approx -= (5*R-B*(3*d-7*a+10*d//Q*i)) << (Q-5-m)
    recovered = reconstruct(B, E, g, re, rb, approx)
    verify_gap(recovered, exact)
    if fit:
        check(abs(exact) <= (R-L)*(zz-z), "placed bound")
        if (R-L)*(zz-z)*ell < B*E:
            check((exact == 0) == (re == rb == 0), "short range")
    for i, yes in enumerate((True, D > 0, ell > 1, approx != exact,
                             sig % B == 0, rb == 0, exact < 0, exact == 0, exact > 0)):
        stats[i] += int(yes)
    if opposite:
        opposites.append((a, d, sig % B, (exact > 0)-(exact < 0)))


def report():
    print("Pure row-zero pairs, D positive, nonunit lift, nonempty tail,",
          "B pass, Bg pass, negative, zero, positive")
    print(*stats)
    print("Opposite (a,d,F mod B,sign F)", *opposites)
    check(stats == [4398, 3934, 2473, 3909, 2, 1, 384, 0, 4014], "sign coverage")
    check(opposites == [(109, 341, 841, -1), (187, 585, 2077, -1),
                        (262, 819, 2325, -1)], "opposite scores")


def mask_check(H, D, n, mask):
    G = (1 << H)-1
    check((mask*(pow(2, n*D, G)-1)) % G != 0, "mask period")


def ternary_powers():
    # The reference interval is (3/7,4/7), with no endpoints on the grid.
    cases = shifts = nested = 0
    for power in range(3, 7):
        d = 3**power
        H = d//3
        P, G = 2*H, (1 << H)-1
        check(order(d) == P and pow(2, H, d) == d-1, "half period")
        for parity in (0, 1):
            a = next(x for x in range(d//5+1, d//3)
                     if x % 2 == parity and gcd(x, d) == 1)
            Q, n, E, cell = rotation(a, d)
            visits = sweep(a, 0, d, P)
            tilt = sum(w*(x-d*int(7*x > 4*d)) for x, _, w in visits)
            mask = sum(1 << ((P-i) % H) for x, i, _ in visits
                       if i < H and 3*d < 7*x < 4*d)
            check(0 < mask < G and (tilt-d*mask) % G == 0, "folded sweep")
            check(E % G == 0 and gcd(cell(0)*d, G) == 1, "mask unit")
            # Compare the distinct nested intervals at 7/13 and 4/7.
            small = sum(1 << ((P-i) % H) for x, i, _ in visits
                        if i < H and 6*d < 13*x < 7*d)
            lo = sum(w*(x-d*int(13*x > 7*d)) for x, _, w in visits)
            count = sum(7*d < 13*x and 7*x < 4*d for x, _, _ in visits)
            check((lo-d*small) % G == 0 and small & mask == small,
                  "nested sweep")
            check(mask.bit_count()-small.bit_count() == count, "intervening count")
            if power >= 4:
                check(count > 0, "strict nesting")
                for D in range(H):
                    check((tilt*cell(D)-lo*cell(0)) % G != 0, "nested rotation")
                    nested += 1
            for D in range(1, H):
                mask_check(H, D, n, mask)
                check(tilt*(cell(D)-cell(0)) % G != 0, "sweep obstruction")
                shifts += 1
            check(tilt*(cell(H)-cell(0)) % G == 0, "period endpoint")
            cases += 1
    check((cases, shifts, nested) == (8, 712, 702), "power coverage")
    print("Powers of three, exponents 3..6, cuts", cases, "excluded shifts", shifts,
          "nested shifts", nested)


def negatives():
    # At P=6, Q=18 the lift leaves multiplicity three. Both residues
    # vanish at each multiple of step. The short correction picks the sign.
    B, E, g = 63, 262143, 63
    step = B*E//3
    for sign in (-1, 0, 1):
        target = sign*step
        verify_gap(reconstruct(B, E, g, 0, 0, target+step//5), target)
    tests = [
        ("mask period", mask_check, 9, 9, 1, 1),
        ("mask period", mask_check, 9, 3, 1, 73),
        ("weighted score", verify_gap, 1, 0),
        ("incompatible residues", reconstruct, 63, 262143, 63, 0, 63, 0),
        ("tail window", reconstruct, 63, 262143, 63, 0, 0, 63*262143//6),
        ("literal", audit, b"x=1j\n"),
        ("constructor", audit, b"x=complex(1)\n"),
        ("line endings", audit, b"x=1\r\n"),
        ("unsafe syntax", audit, b"assert 1\n"),
        ("unsafe syntax", audit, b"x=1/2\n"),
        ("literal", audit, b"x=1.5\n"),
        ("constructor", audit, b"x=float(1)\n"),
        ("reduction", sweep, 3, 0, 9, 6),
        ("period", sweep, 1, 0, 5, 8),
        ("mass", sweep, 1, 0, 5, 4, 1),
        ("branch", graph, T, (0, 0, 0, -4, -2)),
        ("inverse", rotation, 10, 31, -1),
        ("model powers", collisions, 1),
        ("integral exclusion", integral_test, 6, 100, 9, 1, 630, 25, True),
    ]
    Q, n, E, cell = rotation(10, 31)
    tests.append(("four powers", grid_test, Q, n, 2, 310, 1, 2, 0, E, cell, 1))
    for test in tests:
        reject(*test)
    print("Deliberate corruptions rejected", len(tests))


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit(Path(__file__).read_bytes())
    clearance()
    arithmetic()
    controls()
    negatives()
    cycles()
    report()
    ternary_powers()
