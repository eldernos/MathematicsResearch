#!/usr/bin/env python3
"""Phase 83 D1 exact checker: coefficients in F(C) under the original schedule (S).

Standard library only. All arithmetic is in integers and fractions.Fraction.
The file contains no assert statement (it parses its own source to confirm
this), so `python3 -I -B -O checker.py` performs exactly the same checks.
It certifies finite statements only: no normality, no almost-sure event and
no limit is established by running it.
"""
import ast
import itertools
from fractions import Fraction as Fr
from math import isqrt

CHECKS = 0
FAILS = 0


def check(name, cond):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL", name)


def up(x, sig=4):
    """Decimal string that is >= the positive Fraction x (rounded outward)."""
    x = Fr(x)
    if x <= 0:
        return "0"
    e = 0
    while Fr(10) ** (e + 1) <= x:
        e += 1
    while Fr(10) ** e > x:
        e -= 1
    scaled = x / Fr(10) ** (e - sig + 1)
    m = -((-scaled.numerator) // scaled.denominator)  # ceiling
    if m >= 10 ** sig:
        m //= 10
        e += 1
    s = str(m)
    return s[0] + "." + s[1:] + "e" + str(e)


def lo(x, sig=4):
    """Decimal string that is <= the positive Fraction x (rounded inward)."""
    x = Fr(x)
    e = 0
    while Fr(10) ** (e + 1) <= x:
        e += 1
    while Fr(10) ** e > x:
        e -= 1
    scaled = x / Fr(10) ** (e - sig + 1)
    m = scaled.numerator // scaled.denominator
    s = str(m)
    return s[0] + "." + s[1:] + "e" + str(e)


# ---------------------------------------------------------------- section 0
print("== 0. self-scan and logarithm brackets")
with open(__file__, "rb") as fh:
    RAW_SRC = fh.read()
SRC = RAW_SRC.decode("utf-8")
TREE = ast.parse(SRC)
check("0.1 no assert statements", not any(isinstance(n, ast.Assert) for n in ast.walk(TREE)))
check("0.2 source has LF endings only", b"\r" not in RAW_SRC)


def e_bracket():
    s = Fr(0)
    f = 1
    for k in range(0, 21):
        if k > 0:
            f *= k
        s += Fr(1, f)
    # tail sum_{k>=21} 1/k! < (1/21!)(1+1/22+1/22^2+...) < 2/21!
    return s, s + Fr(2, f * 21)


E_LO, E_HI = e_bracket()
LN2_LO, LN2_HI = Fr(69, 100), Fr(70, 100)
LN3_LO, LN3_HI = Fr(109, 100), Fr(110, 100)
check("0.3 e bracket 2.718 < e_lo < e_hi < 2.7183", Fr(2718, 1000) < E_LO < E_HI < Fr(27183, 10000))
check("0.4 ln2 > 69/100 (e^69 < 2^100)", E_HI ** 69 < 2 ** 100)
check("0.5 ln2 < 70/100 (e^70 > 2^100)", E_LO ** 70 > 2 ** 100)
check("0.6 ln3 > 109/100 (e^109 < 3^100)", E_HI ** 109 < 3 ** 100)
check("0.7 ln3 < 110/100 (e^110 > 3^100)", E_LO ** 110 > 3 ** 100)


def ln_lo(n):
    return Fr(0) if n <= 1 else (n.bit_length() - 1) * LN2_LO


def ln_hi(n):
    return Fr(0) if n <= 1 else n.bit_length() * LN2_HI


print("ln2 in [0.69, 0.70], ln3 in [1.09, 1.10]; ln n bracketed by bit length")

# ---------------------------------------------------------------- section A
print("== A. Hermite cutoff g_a (C^2 reciprocal patch on |s| < a)")


def deg(p):
    d = len(p) - 1
    while d >= 0 and p[d] == 0:
        d -= 1
    return d


def trim(p):
    d = deg(p)
    return [Fr(c) for c in p[: d + 1]] if d >= 0 else [Fr(0)]


def pv(p, x):
    r = Fr(0)
    for c in reversed(p):
        r = r * x + c
    return r


def pder(p):
    return trim([i * p[i] for i in range(1, len(p))] or [0])


def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def psub(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) - (q[i] if i < len(q) else 0) for i in range(n)])


def pdivmod(a, b):
    a = trim(a)
    b = trim(b)
    db = deg(b)
    qt = [Fr(0)] * max(1, len(a))
    while deg(a) >= db and deg(a) >= 0:
        da = deg(a)
        c = a[da] / b[db]
        qt[da - db] += c
        for i in range(db + 1):
            a[da - db + i] -= c * b[i]
        a = trim(a)
        if deg(a) < 0:
            break
    return trim(qt), a


def sturm(p):
    seq = [trim(p), pder(p)]
    while deg(seq[-1]) > 0:
        _, r = pdivmod(seq[-2], seq[-1])
        if deg(r) < 0:
            break
        seq.append([-c for c in r])
    return seq


def changes(seq, x):
    vals = [v for v in (pv(q, x) for q in seq) if v != 0]
    return sum(1 for u, v in zip(vals, vals[1:]) if (u < 0) != (v < 0))


def positive_on(p, a, b):
    """p > 0 on [a,b], via p(a), p(b) > 0 and no Sturm root in (a,b]."""
    if not (pv(p, a) > 0 and pv(p, b) > 0):
        return False
    s = sturm(p)
    return changes(s, a) - changes(s, b) == 0


def solve(mat, rhs):
    n = len(mat)
    m = [list(map(Fr, row)) + [Fr(v)] for row, v in zip(mat, rhs)]
    det = Fr(1)
    for col in range(n):
        piv = next((i for i in range(col, n) if m[i][col] != 0), None)
        if piv is None:
            return None, Fr(0)
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det *= m[col][col]
        for i in range(n):
            if i != col and m[i][col] != 0:
                f = m[i][col] / m[col][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[col])]
    return [m[i][n] / m[i][i] for i in range(n)], det


def rank(rows):
    m = [list(map(Fr, r)) for r in rows]
    rk = 0
    cols = len(m[0])
    for col in range(cols):
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[rk])]
        rk += 1
    return rk


def hermite_rows(a, degree):
    rows, rhs = [], []
    for x in (a, -a):
        rows.append([x ** j for j in range(degree + 1)])
        rhs.append(1 / x)
        rows.append([j * x ** (j - 1) if j >= 1 else 0 for j in range(degree + 1)])
        rhs.append(-1 / x ** 2)
        rows.append([j * (j - 1) * x ** (j - 2) if j >= 2 else 0 for j in range(degree + 1)])
        rhs.append(2 / x ** 3)
    return rows, rhs


H = [Fr(0), Fr(3), Fr(0), Fr(-3), Fr(0), Fr(1)]  # h(s) = 3s - 3s^3 + s^5 on [-1,1]
for a in (Fr(1), Fr(1, 2), Fr(3, 7), Fr(5)):
    rows, rhs = hermite_rows(a, 5)
    coef, det = solve(rows, rhs)
    check("A.1 6x6 Hermite system invertible, a=%s" % a, det != 0)
    want = [H[j] / a ** (j + 1) for j in range(6)]
    check("A.2 unique patch is h(s/a)/a, a=%s" % a, coef == want)
    aug = [r + [v] for r, v in zip(*hermite_rows(a, 4))]
    check("A.3 degree <= 4 cannot match the six conditions, a=%s" % a,
          rank([r[:-1] for r in aug]) == 5 and rank(aug) == 6)
h0, h1, h2 = H, pder(H), pder(pder(H))
for x in (Fr(1), Fr(-1)):
    check("A.4 value/first/second derivative match 1/s at s=%s" % x,
          pv(h0, x) == 1 / x and pv(h1, x) == -1 / x ** 2 and pv(h2, x) == 2 / x ** 3)
check("A.5 h odd, h' even, h'' odd", all(H[j] == 0 for j in (0, 2, 4)))
S2 = [Fr(0), Fr(0), Fr(1)]
q3, r3 = pdivmod(psub([Fr(3)], h1), S2)
check("A.6 3 - h'(s) = s^2 (9 - 5 s^2)", deg(r3) < 0 and q3 == [Fr(9), Fr(0), Fr(-5)])
check("A.7 9 - 5 s^2 > 0 on [0,1]", positive_on(q3, Fr(0), Fr(1)))
check("A.8 5/4 - h > 0 on [0,1]", positive_on(psub([Fr(5, 4)], h0), Fr(0), Fr(1)))
check("A.9 5/4 + h > 0 on [0,1]", positive_on(psub([Fr(5, 4)], [-c for c in h0]), Fr(0), Fr(1)))
check("A.10 3 + h' > 0 on [0,1]", positive_on(psub([Fr(3)], [-c for c in h1]), Fr(0), Fr(1)))
check("A.11 7 - h'' > 0 on [0,1]", positive_on(psub([Fr(7)], h2), Fr(0), Fr(1)))
check("A.12 7 + h'' > 0 on [0,1]", positive_on(psub([Fr(7)], [-c for c in h2]), Fr(0), Fr(1)))
check("A.13 outer branch |1/s|,|1/s^2|,|2/s^3| <= 1,1,2 on |s|>=1 (monotone)",
      Fr(1) <= Fr(5, 4) and Fr(1) <= 3 and Fr(2) <= 7)
hp = pv(h0, Fr(2, 3))
check("A.14 the patch overshoots the outer sup: h(2/3) = 302/243 > 1", hp == Fr(302, 243) and hp > 1)
# C^1-only odd cubic patch: alpha s + beta s^3 with value and slope matched at 1
cub, _ = solve([[1, 1], [1, 3]], [1, -1])
check("A.15 negative control: C^1 odd cubic has h''(1) = -6 != 2", cub == [Fr(2), Fr(-1)] and 6 * cub[1] != 2)
print("g_a(s) = h(s/a)/a, h = 3s - 3s^3 + s^5; |g_a| <= (5/4)/a, |g_a'| <= 3/a^2, |g_a''| <= 7/a^3")

# ---------------------------------------------------------------- section B
print("== B. nets of the rapid-decay set C_R = {sum_j sigma_j 3^(-j^2)} and of C_R^k")


def J_up(N):
    return isqrt(4 * N)  # least J with (J+1)^2 >= 4N+1


def J_lo(N):
    return isqrt(4 * N - 2)  # largest J with J^2 <= 4N-2


check("B.1 geometric tail ratio 3^-(2i+1) <= 1/27 for i>=1 gives factor 27/26 <= 9/8", Fr(27, 26) <= Fr(9, 8))
for r in range(1, 11):
    N = 3 ** r
    J = J_up(N)
    e = (J + 1) ** 2 - 4 * N
    check("B.2 r=%d internal net: (9/8)3^-(J+1)^2 <= 3^-4N" % r, e >= 1 and 9 <= 8 * 3 ** e and J * J <= 4 * N)
    Jl = J_lo(N)
    check("B.3 r=%d separation: (1/2)3^-(J'^2) > 2*3^-4N" % r, 4 * N - Jl * Jl >= 2 and 3 ** (4 * N - Jl * Jl) > 4)
check("B.4 first-difference factor 1 - (27/26)/27 = 25/26 > 1/2", 1 - Fr(27, 26) / 27 == Fr(25, 26) > Fr(1, 2))
# exhaustive finite model: six bits
BITS = 6
pts = sorted({sum(Fr(s, 3 ** ((j + 1) ** 2)) for j, s in enumerate(sig)): sig
              for sig in itertools.product((0, 1), repeat=BITS)}.items())
ok = True
for (x, sx), (y, sy) in itertools.combinations(pts, 2):
    j = next(i for i in range(BITS) if sx[i] != sy[i]) + 1
    ok &= abs(x - y) >= Fr(25, 26) * Fr(1, 3 ** (j * j))
check("B.5 six-bit model: all 2016 pairs separated by (25/26)3^-(j^2)", ok and len(pts) == 64)
J = 3
rho = Fr(9, 8) / 3 ** ((J + 1) ** 2)
centers = {sig[:J]: sum(Fr(s, 3 ** ((j + 1) ** 2)) for j, s in enumerate(sig[:J])) for _, sig in pts}
cov1 = all(abs(x - centers[sig[:J]]) <= rho for x, sig in pts)
cov2 = all(max(abs(x - centers[sx[:J]]), abs(y - centers[sy[:J]])) <= rho
           for (x, sx), (y, sy) in itertools.product(pts, repeat=2))
check("B.6 8 frozen centers cover the 64 points at radius (9/8)3^-16", cov1 and len(centers) == 8)
check("B.7 64 product centers cover all 4096 points of the square (sup norm)", cov2)
rad = Fr(25, 104) / 3 ** (J * J)  # 2*rad < (25/26)3^-(J^2)
xs = [x for x, _ in pts]
greedy, i = 0, 0
while i < len(xs):
    greedy += 1
    left = xs[i]
    while i < len(xs) and xs[i] <= left + 2 * rad:
        i += 1
check("B.8 least 1D external net at radius (25/104)3^-9 has >= 8 points (greedy is optimal)", greedy >= 8)
for k in (1, 5):
    prev = None
    for r in (10, 20, 40):
        N = 3 ** r
        ratio = Fr(k * J_up(N)) * LN2_HI / (4 * N * LN3_LO)
        check("B.9 covering exponent bound k=%d r=%d decreases" % (k, r), prev is None or ratio < prev)
        prev = ratio
        print("k=%d r=%d  log N(C^k,3^-4N)/log 3^4N <= %s" % (k, r, up(ratio)))
check("B.10 k=5, r=40 exponent < 1e-8", prev < Fr(1, 10 ** 8))

# ---------------------------------------------------------------- section C
print("== C. one shell-failure exponent per test under (S): parameters cost (k+1)H_r")
EPS = Fr(1, 10)


def sched(r):
    K = max(3, r // 4)
    return K, max(1, K // 3)


def budget(r):
    N = 3 ** r
    K, _ = sched(r)
    return EPS ** 2 * N / (2048 * K)


def rest(r, d, Hc, side):
    N = 3 ** r
    _, w = sched(r)
    L = ln_hi if side == "hi" else ln_lo
    return L(4 * (4 * N + 1)) + d * w * L(2 * Hc + 1)


kups = []
for r in (40, 60, 80):
    N = 3 ** r
    B = budget(r)
    for (k, d, Hc) in ((0, 1, 1), (1, 1, 1), (2, 2, 10), (5, 3, 10), (10, 3, 1000)):
        lhs = rest(r, d, Hc, "hi") + (k + 1) * J_up(N) * LN2_HI
        check("C.1 r=%d k=%d d=%d H=%d: exponent <= -eps^2 N/(2048K)" % (r, k, d, Hc), lhs <= B)
    num_up = B - rest(r, 1, 1, "hi")
    k_up = (num_up / (J_up(N) * LN2_HI)).__floor__() - 1
    num_lo = B - rest(r, 1, 1, "lo")
    k_fail = (num_lo / (J_lo(N) * LN2_LO)).__floor__()
    lhs_fail = rest(r, 1, 1, "lo") + (k_fail + 1) * J_lo(N) * LN2_LO
    lhs_ok = rest(r, 1, 1, "hi") + (k_up + 1) * J_up(N) * LN2_HI
    check("C.2 r=%d certified half-margin pass at k_up and half-margin loss at k_fail" % r,
          lhs_ok <= B < lhs_fail and k_up < k_fail)
    check("C.3 r=%d k_fail <= 2 k_up + 2 (half-margin threshold located)" % r, k_fail <= 2 * k_up + 2)
    kups.append(k_up)
    print("r=%d  K=%d w=%d  half-margin passes for k <= %d, half-margin lost for k >= %d"
          % (r, sched(r)[0], sched(r)[1], k_up, k_fail))
check("C.4 the admissible parameter count grows with r (fixed k is eventually affordable)",
      kups[0] < kups[1] < kups[2])
prev = None
for r in (40, 80, 400):
    N = 3 ** r
    K, _ = sched(r)
    sval = K * (J_up(N) * LN2_HI + r * LN3_HI + 1) / N
    check("C.5 (S) quantity K(H_r+log N+1)/N decreasing, r=%d" % r, prev is None or sval < prev)
    prev = sval
    print("r=%d  K(H_r+log N+1)/N <= %s" % (r, up(sval)))

# ---------------------------------------------------------------- section D
print("== D. direct entropy cross-check: P(W_i in Sigma) = 0 under (S); S_0 control")
okr = all(Fr(2, (m + 2) * 3 ** (m + 2)) / Fr(2, m * 3 ** m) == Fr(m, 9 * (m + 2)) < Fr(1, 9)
          for m in range(1, 400, 2))
check("D.1 a_(m+2)/a_m = m/(9(m+2)) < 1/9 for odd m < 400", okr)
check("D.2 first-difference gap (8/9) - (1/8) = 55/72 > 3/4", Fr(8, 9) - Fr(1, 8) == Fr(55, 72) > Fr(3, 4))
for r in range(1, 8):
    N = 3 ** r
    lhs = Fr(3, 4) * Fr(2, 3 * N * 3 ** (3 * N))
    check("D.3 r=%d (3/4)a_3N > 2*3^-4N (equivalently 3^N > 4N)" % r,
          (lhs > Fr(2, 3 ** (4 * N))) == (3 ** N > 4 * N) and 3 ** N > 4 * N)


def shell_values(r, w):
    N = 3 ** r
    q = N // w
    slots = [N + 2 * j for j in range(N)]
    blocks = [slots[b * w:(b + 1) * w] for b in range(q)]
    top = 3 * N
    scale = 3 ** top
    for m in slots:
        scale = scale * m // __import__("math").gcd(scale, m)
    val = {m: 2 * scale // (m * 3 ** m) for m in slots}
    sums = sorted(sum(val[m] for m in choice) for choice in itertools.product(*blocks))
    return N, q, scale, sums, blocks, val


N2, q2, sc2, sums2, blocks2, val2 = shell_values(2, 3)
pairs_ok = True
for c1, c2 in itertools.combinations(list(itertools.product(*blocks2)), 2):
    b = next(i for i in range(q2) if c1[i] != c2[i])
    m = min(c1[b], c2[b])
    pairs_ok &= abs(sum(val2[x] for x in c1) - sum(val2[x] for x in c2)) * 4 > 3 * val2[m]
check("D.4 r=2, w=3: all 351 pairs of label-0 shell sums differ by > (3/4)a_m", pairs_ok and len(sums2) == 27)
for r, w in ((2, 3), (3, 3)):
    N, q, sc, sums, _, _ = shell_values(r, w)
    gap = min(b - a for a, b in zip(sums, sums[1:]))
    thr = Fr(2, 3 ** (4 * N)) * sc
    check("D.5 r=%d w=%d: %d sorted shell sums, adjacent gaps > 2*3^-4N" % (r, w, w ** q), gap > thr)
    print("r=%d w=%d  %d label-0 shell sums, min gap / (2*3^-4N) >= %s" % (r, w, w ** q, lo(Fr(gap) / thr)))
for r in (40, 60):
    N = 3 ** r
    K, w = sched(r)
    for k in (0, 1, 5):
        expo = (k + 1) * J_up(N) * LN2_HI - (N // w) * ln_lo(w)
        check("D.6 r=%d k=%d: log[e^((k+1)H_r) w^(-q_r)] < -10^18" % (r, k), expo < -10 ** 18)
prevdim = None
prevlow = None
for r in (40, 80, 400, 4000):
    N = 3 ** r
    K, w = sched(r)
    lower = Fr(K * (N // w)) * ln_lo(w) / N
    check("D.7 r=%d: S_0 (all label-0 sums) has K H_r(S_0)/N >= 2, increasing, so (S) fails for S_0" % r,
          lower >= 2 and (prevlow is None or lower > prevlow))
    prevlow = lower
    tot = Fr(0)
    for t in range(1, r + 2):
        Kt, wt = sched(t)
        tot += (3 ** t // wt) * ln_hi(wt)
    dim = tot / (4 * N * LN3_LO)
    check("D.8 r=%d: covering exponent bound of S_0 decreases" % r, prevdim is None or dim < prevdim)
    prevdim = dim
    print("r=%d  K H_r(S_0)/N >= %s   log N(S_0,3^-4N)/log 3^4N <= %s" % (r, lo(lower), up(dim)))
check("D.9 S_0 exponent bound at r=4000 below 1/20", prevdim < Fr(1, 20))

# ---------------------------------------------------------------- section E
print("== E. exact polynomial identities for the descent over F(C)")
NV = 6  # variables: s, l, x1, x2, T1, T2
S_, L_, X1, X2, T1, T2 = range(NV)


def mon(i):
    return tuple(1 if j == i else 0 for j in range(NV))


def var(i):
    return {mon(i): Fr(1)}


def const(c):
    return {tuple([0] * NV): Fr(c)} if c != 0 else {}


def madd(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def mscale(p, c):
    return {k: v * c for k, v in p.items() if v * c != 0}


def mmul(p, q):
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            r[k] = r.get(k, 0) + u * v
    return {k: v for k, v in r.items() if v != 0}


def mpow(p, e):
    r = const(1)
    for _ in range(e):
        r = mmul(r, p)
    return r


def mder(p, i):
    r = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k)
            kk[i] -= 1
            r[tuple(kk)] = r.get(tuple(kk), 0) + v * k[i]
    return {k: v for k, v in r.items() if v != 0}


def msub(p, images):
    r = {}
    for k, v in p.items():
        term = const(v)
        for i, e in enumerate(k):
            if e:
                term = mmul(term, mpow(images[i], e))
        r = madd(r, term)
    return r


# columns v0=(1,0), va=(2,1), vb=(1,-1); U = [va-v0, vb-v0]; B0 = U^-1; p = l*v0
U = [[Fr(1), Fr(0)], [Fr(1), Fr(-1)]]
B0 = [[Fr(1), Fr(0)], [Fr(1), Fr(-1)]]
check("E.1 B0 U = I", [[sum(B0[i][k] * U[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
      == [[1, 0], [0, 1]])
xm = [madd(var(X1), mscale(var(L_), -1)), var(X2)]  # x - p
img = {i: var(i) for i in range(NV)}
img[T1] = madd(mscale(xm[0], B0[0][0]), mscale(xm[1], B0[0][1]))
img[T2] = madd(mscale(xm[0], B0[1][0]), mscale(xm[1], B0[1][1]))
Qt = madd(mpow(var(T1), 2), mscale(mmul(var(S_), var(T2)), -1), mmul(var(T1), var(T2)), mmul(var(L_), var(T1)))
Pt = msub(Qt, img)
for j, Tj in ((0, T1), (1, T2)):
    dirder = madd(mscale(mder(Pt, X1), U[0][j]), mscale(mder(Pt, X2), U[1][j]))
    check("E.2 directional derivative of P_Q along U e_%d equals (dQ/dT_%d) o B0(x-p)" % (j + 1, j + 1),
          dirder == msub(mder(Qt, Tj), img))
# rational functions in (s, x) with x := X1
Nf = madd(mmul(var(S_), var(X1)), const(1))
Df = madd(var(X1), mscale(var(S_), -1))
num = madd(mmul(mder(Nf, X1), Df), mscale(mmul(Nf, mder(Df, X1)), -1))
check("E.3 f=(sx+1)/(x-s): tangent numerator is -(s^2+1), a nonzero polynomial",
      num == madd(mscale(mpow(var(S_), 2), -1), const(-1)))
Nc = madd(mmul(var(S_), var(X1)), mpow(var(S_), 2))
Dc = madd(var(X1), var(S_))
numc = madd(mmul(mder(Nc, X1), Dc), mscale(mmul(Nc, mder(Dc, X1)), -1))
check("E.4 control f=(sx+s^2)/(x+s) = s is constant: tangent numerator vanishes", numc == {})
hostile = madd(var(X1), mscale(var(S_), -1))
check("E.5 hostile P(s,x)=x-s: dP/dx = 1, and P(x,x) = 0 identically",
      mder(hostile, X1) == const(1) and msub(hostile, {**img, X1: var(S_)}) == {})
ratio = madd(var(X1), mscale(mmul(var(S_), var(X2)), -1))
check("E.6 hostile P(s,x)=x1-s x2: dP/dx1 = 1 although dP/dx1 - dP/dx2 = 1+s vanishes at s=-1",
      mder(ratio, X1) == const(1) and madd(mder(ratio, X1), mscale(mder(ratio, X2), -1)) == madd(const(1), var(S_)))
grid_s = [Fr(i, 4) for i in range(-4, 5)]
grid_x = [Fr(i, 2) for i in range(-4, 5)]


def Pex(s, x):
    return s * x * x - s * s * x + 3


def dPex(s, x):
    return 2 * s * x - s * s


lip = all(abs(Pex(s, x) - Pex(t, x)) <= 8 * abs(s - t) and abs(dPex(s, x) - dPex(t, x)) <= 6 * abs(s - t)
          for s in grid_s for t in grid_s for x in grid_x)
check("E.7 sx^2-s^2x+3 on |s|<=1,|x|<=2: Lipschitz in s with L=8 and L'=6 on a 729-point grid", lip)

# ---------------------------------------------------------------- section F
print("== F. windows and net errors")
check("F.1 9^(2K) <= N for K=max(3,floor(r/4)), 12 <= r <= 400",
      all(4 * sched(r)[0] <= r for r in range(12, 401)))
N = 3 ** 4
check("F.2 r=4: (4N+1)*7*|h|*(L*k+1)*3^-N < 10^-20 for |h|<=100, L<=10^4, k<=100",
      (4 * N + 1) * 7 * 100 * (10 ** 4 * 100 + 1) * 10 ** 20 < 3 ** N)
N = 3 ** 3
check("F.3 r=3: frozen-gap shift 8*B*L'*k*3^-4N <= eta for B<=100, L'<=10^6, k<=100, eta=10^-6",
      8 * 100 * 10 ** 6 * 100 * 10 ** 6 <= 3 ** (4 * N))

print("checks: %d  failures: %d" % (CHECKS, FAILS))
print("ALL CHECKS PASSED" if FAILS == 0 else "SOME CHECKS FAILED")
raise SystemExit(0 if FAILS == 0 else 1)
