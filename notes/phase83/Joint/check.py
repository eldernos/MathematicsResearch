"""Integer and rational witnesses for the Phase 83 joint note."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod


def check(test, label):
    if not test:
        raise ValueError(label)


def isolation(d, eps):
    c = 8 * min(eps, F(1, 2)) ** 2
    L = -(-2 * d // c)
    A = c - F(d, L)
    W = c * L**d - A

    def fejer(h):
        return prod(max(L - abs(j), 0) for j in h)

    rows = list(product(range(-L, L + 1), repeat=d))
    total = 0
    for h in rows:
        coeff = (c - d) * fejer(h)
        for i in range(d):
            coeff += F(sum(fejer(h[:i] + (h[i] + u,) + h[i+1:])
                           for u in (-1, 1)), 2)
        check(coeff >= 0, "negative coefficient")
        if any(h):
            total += coeff
        else:
            check(coeff == A * L**d, "constant term")
    check(total == W * L**d and 0 < A <= W, "mass")
    return L, A, W, A / (2 * W), [h for h in rows if any(h)]


def uniform():
    for b, d, depth in [(2, 1, 1), (3, 2, 1), (2, 3, 1), (2, 2, 2)]:
        L, A, W, tau, rows = isolation(d, F(1, b**depth))
        B = d * factorial(d) * L**d
        check(len(rows) == (2 * L + 1)**d - 1, "row count")
        for j in (8*d, 8*d + 1, 12*d - 1, 12*d):
            M = b**j
            n = 1 + j // (4*d)
            inv = 4 * (b+1) * B**3 * b**(2*d*(n-1))
            bound = (F(1, n) + F(inv, 2*M)) / tau**2
            check(inv**2 <= (4 * (b+1) * B**3)**2 * M, "delta")
            check(bound <= (F(4*d, j) + F(inv, 2*M)) / tau**2, "log bound")
            if j % (4*d):
                check(F(1, n-1) > F(4*d, j), "old rounding control")
            p = j // (2*d+1)
            check((1 + tau/2)**p * b**(2*d*p) <= M, "product error")
        print(f"b={b} d={d} depth={depth} L={L} B={B} tau={tau} "
              f"log coefficient={4*d/tau**2}")
    check(isolation(2, F(2, 5))[1:3] == (F(39, 50), F(197, 10)), "cubic")
    # Sum formal expansion weights before coalescing equal signed sums.
    for b in (2, 3, 5):
        n = 7
        mass = constant = 0
        lam = F(1, 8)
        for signs in product((-1, 0, 1), repeat=n):
            q = sum(u*b**j for j, u in enumerate(signs))
            weight = (lam/2)**sum(map(abs, signs))
            mass += weight
            if q == 0:
                constant += weight
            check(abs(q) < b**n, "frequency support")
        check(constant == 1 and mass == (1+lam)**n, "product coefficients")
    check(2*2**0 - 2**1 == 0, "allowing digit 2 breaks dissociation")
    # Four phases at denominator four give exact real and imaginary parts.
    roots = [1, 0, -1, 0]
    for start in (-103, 0, 10**40+3):
        for M in (1, 3, 16, 37):
            for direction in range(4):
                values = [prod(1 + lam*roots[(m*2**j-direction) % 4]
                               for j in range(2)) for m in range(start, start+M)]
                check(abs(sum(values)/M - 1) <= ((1+lam)**2-1)*F(2, M),
                      "shifted product")
                if M == 16:
                    check(sum(values) == M, "full period")
    print("rounding, signed products, shifted intervals and collision controls OK")
    # Binary words of length 8 ending in zero with no 1111. Check both
    # internal and straddling windows, and every nontrivial denominator.
    allowed = [m for m in range(0, 256, 2) if "1111" not in f"{m:08b}"]
    check(len(allowed) >= 64, "union bound")
    for x, y in product(allowed, repeat=2):
        m = 256*x+y
        for j in range(1, 18):
            check((m % 2**j)*16 < 15*2**j, "missing last cell")
    print(f"binary obstruction: {len(allowed)} allowed blocks, "
          f"{len(allowed)**2} two-block failures")


def norm(u, v, w, z):
    # Multiply at x and -x first, then take the quadratic norm.
    return (u*u + 2*w*w - 4*v*z)**2 - 2*(2*u*w - v*v - 2*z*z)**2


def quartic():
    L, A, W, tau, rows = isolation(3, F(7, 16))
    check((L, A, W, tau) == (4, F(25, 32), F(3111, 32), F(25, 6222)), "quartic")
    n, a = 2**19, 5
    Q = 2**a * (2**(n-1)-1)
    M = n * (49*Q)**3
    check(M == 2**(3*a) * n * (49*(2**(n-1)-1))**3, "start cost")
    bound = (F(1, n) + F((49*Q)**3, 2*M)) / tau**2
    check(bound == F(3, 2*n) / tau**2 < F(1, 4), "horizon")
    # Independently enclose each power using the floor of its fourth root.
    scale = 2**192
    low = [isqrt(isqrt(2**i * scale**4)) for i in (1, 2, 3)]
    for i, t in enumerate(low, 1):
        check(t**4 < 2**i * scale**4 < (t+1)**4, "bracket")
    tests = 0
    for j, i in combinations(range(a, a+10), 2):
        q = 2**i - 2**j
        for h in rows:
            v, w, z = coeffs = tuple(q*t for t in h)
            lo = sum(t*r + min(t, 0) for t, r in zip(coeffs, low))
            hi = sum(t*r + max(t, 0) for t, r in zip(coeffs, low))
            p = (lo + scale//2) // scale
            lo, hi = lo-p*scale, hi-p*scale
            check(-scale < 2*lo <= 2*hi < scale, "nearest integer")
            check(abs(p) <= 6*L*q+1 and abs(p)+2*sum(map(abs, coeffs)) <= 49*q,
                  "conjugate bound")
            check(norm(-p, v, w, z) != 0, "zero norm")
            check(max(lo, -hi)*(49*q)**3 >= scale, "separation")
            tests += 1
    check(norm(0, 0, 0, 0) == 0 and norm(0, 1, 0, 0) == -2, "norm controls")
    print(f"quartic rows={len(rows)} enclosure tests={tests} a={a} n={n} "
          f"M bits={M.bit_length()} exception<={bound}")


def floor_log3(x):
    lo, hi = 0, x.bit_length()
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 3**mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


Q = {i: 2**(3**i) for i in range(1, 11)}
r = {i: i + floor_log3(q) for i, q in Q.items()}
L = {i: r[i+1]-r[i] for i in range(1, 10)}


def center(x, m):
    return (x + m//2) % m - m//2


def weight(code):
    w = 0
    while code:
        digit = center(code, 3)
        code = (code-digit)//3
        w += abs(digit)
    return w


def section(i, R):
    q = Q[i]
    y = start = center(R, q)
    code = w = e = 0
    for _ in range(L[i]):
        e += y*y
        nxt = center(3*y, q)
        digit = (3*y-nxt)//q
        check(abs(digit) <= 1 and 2*abs(nxt) < q, "balanced step")
        code = 3*code + digit
        w += abs(digit)
        y = nxt
    check(3**L[i]*start == q*code + y and weight(code) == w, "section code")
    check(w*q*q <= 36*e and 8*e <= (2*w+1)*q*q, "section energy")
    return w, y


def codes(s, w):
    powers = [3**i for i in range(s)]
    for size in range(w+1):
        for places in combinations(powers, size):
            for signs in product((-1, 1), repeat=size):
                yield sum(t*u for t, u in zip(places, signs))


def sieve(k, i, cap, actual, start_R):
    G = Q[k-1]//8
    s = floor_log3(G) + 1
    T = 3**s
    N = Q[i]
    U = N//G
    t = L[i]//s
    w = cap//t
    need = t - cap//(w+1)
    check(T//3 < G < T and need > 0, "block width")
    if cap == L[i]//64:
        check(32*w <= s and 16**s * 9**(32*s) < 3**(8*s)*8**(32*s),
              "volume estimate")
    base = 1
    for j in range(k-1, i):
        base = 1 + 3*Q[j]**2*base
    words = list(codes(s, w))
    counts = Counter()
    for a in range(0, t*s, s):
        shift = r[i]+a
        f = pow(3, shift-i, N)*base % N
        gamma = pow(3, shift-k+1, G)
        inv = pow(gamma, -1, G)
        mod = T*U

        def decode(code):
            diff = N*code - T*f
            h, rem = divmod(diff + mod//2, mod)
            if 2*abs(rem-mod//2) >= N:
                return None
            return h*inv % G

        y = center(pow(3, a, N)*start_R, N)
        C = (T*y + N//2)//N
        check(decode(C) == actual, "initialized inverse")
        found = set()
        for code in words:
            v = decode(code)
            if v is not None:
                found.add(v)
        check((actual in found) == (weight(C) <= w), "true block membership")
        if k == 3:
            direct = {v for v in range(G)
                      if weight((T*center(f+U*gamma*v, N)+N//2)//N) <= w}
            check(found == direct, "full grid inverse")
        counts.update(found)
    return {v for v, hits in counts.items() if hits >= need}, (s, t, w, need)


def stoneham():
    A, R, W = {}, {}, {}
    total = F(0)
    for i in range(1, 10):
        A[i] = 1 if i == 1 else 1 + 3*Q[i-1]**2*A[i-1]
        total += F(1, 3**i*Q[i])
        check(total == F(A[i], 3**i*Q[i]), "initialized numerator")
        R[i] = pow(3, r[i]-i, Q[i])*A[i] % Q[i]
        check(R[i] == (3**r[i]*total % 1)*Q[i], "prescribed phase")
        W[i], end = section(i, R[i])
        if i > 1:
            lift = Q[i-1]**2*prev + 3**(r[i]-i)
            check(lift % Q[i] == R[i] and (lift-center(R[i], Q[i]))//Q[i] in (0, 1),
                  "seam carry")
        prev = end
    print("initialized lengths", *L.values())
    print("initialized weights", *W.values())
    for H in (2, 3, 4):
        worst = min(max(F(W[j], L[j]) for j in range(i, i+H))
                    for i in range(1, 11-H))
        check(worst > F(1, 64), "initialized run")
        print(f"H={H} min of complete run maxima={worst}")
    for k in range(3, 7):
        G = Q[k-1]//8
        actual = (A[k-1] % Q[k-1] - 1)//8
        check(1+8*actual == A[k-1] % Q[k-1], "actual antecedent")
        candidates = []
        for i in (k, k+1):
            pool, data = sieve(k, i, L[i]//64, actual, R[i])
            print(f"k={k} i={i} s,t,w,need={data} survivors={len(pool)}")
            check(not pool, "individual low-weight survivor")
            candidates.append(pool)
        check(not (candidates[0] & candidates[1]), "pair obstruction")
    # Relax the caps on the small grid and retain the same seed at both levels.
    k = 3
    actual = (A[2]-1)//8
    pools = [sieve(k, i, W[i], actual, R[i])[0] for i in (3, 4)]
    joint = pools[0] & pools[1]
    check(actual in joint, "positive control discarded")
    exact = set()
    for v in range(64):
        a = 1+8*v
        weights = []
        for i in (3, 4):
            a = 1 + 3*Q[i-1]**2*a
            weights.append(section(i, 3**(r[i]-i)*a % Q[i])[0])
        if all(t <= W[i] for i, t in zip((3, 4), weights)):
            exact.add(v)
    check(actual in exact <= joint and joint-exact, "false positive control")
    print(f"relaxed k=3 actual v={actual} joint survivors={len(joint)} "
          f"true simultaneous hits={len(exact)}")


if __name__ == "__main__":
    uniform()
    quartic()
    stoneham()
