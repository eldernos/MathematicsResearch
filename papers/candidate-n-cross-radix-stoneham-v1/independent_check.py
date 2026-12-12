"""Independent exact check for Candidate N (cross-radix Stoneham windows).

Standard library only.  Exact integers and fractions.Fraction; the single approximate piece (the Gauss-sum bound of
Section 3) uses fixed-point *integer* arithmetic with a 60-digit scale and a stated tolerance, never a floating-point
number.  The source audits itself at start-up and rejects float or complex literals, true division, the math module
and dynamic execution.  It imports no project module and does not read the project's verifier
(scripts/phase45_w3_escalation_sol.py): every quantity is recomputed from the definitions in the manuscript.

Predicates use the function ok(), not assert, so `python -O` runs exactly the same checks.

Run:  python -I -B independent_check.py          (about 20-60 seconds)
      python -I -B -O independent_check.py       (identical output)

What the checks are, and what they are not.  Items 1-2 test the algebraic steps of the incomplete-cycle estimate on small
moduli.  Item 3 is a NUMERICAL enclosure check of the Gauss-sum bound in 60-digit fixed point (a stated relative tolerance,
not an exact algebraic identity).  Item 4 tests the final inequality at one large modulus: an exact enclosure of every factor
of its right side, sampled interval counts, and an exact unit-orbit control with many complete cycles that cannot pass if
the full-cycle term is deleted.  Items 5-7 replay the Stoneham window construction on exact rationals.  Item 8 re-derives the
parameter conditions, the explicit decimals and the Bailey-Borwein list.  Item 9 replays the ternary stitching of the ternary
section; its digit counts are finite measurements.  None of this proves an infinite statement: the limit theorems are proved
in the manuscript.
"""

import ast
import sys
from bisect import bisect_left
from fractions import Fraction

COUNT = [0]


def audit_source(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise SystemExit("audit: float or complex literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: true division")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: augmented true division")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "__import__"}:
            raise SystemExit("audit: forbidden name " + node.id)
        if isinstance(node, ast.Import) and any(a.name not in {"ast", "sys"} for a in node.names):
            raise SystemExit("audit: unexpected import")
        if isinstance(node, ast.ImportFrom) and not (
            (node.module == "fractions" and [a.name for a in node.names] == ["Fraction"])
            or (node.module == "bisect" and [a.name for a in node.names] == ["bisect_left"])
        ):
            raise SystemExit("audit: unexpected from-import")
        if isinstance(node, ast.Assert):
            raise SystemExit("audit: assert statement (use ok)")


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


# ---------------------------------------------------------------- integer helpers

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def prime_factors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def val(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def phi(n):
    r = n
    for p in prime_factors(n):
        r = r // p * (p - 1)
    return r


def ceil_div(a, b):
    return -((-a) // b)


def floor_log(v, base):
    """Largest n with base**n <= v, by doubling and bisection (v may have 10^5 digits)."""
    if v < 1:
        raise SystemExit("floor_log: v < 1")
    hi = 1
    while pow(base, hi) <= v:
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pow(base, mid) <= v:
            lo = mid
        else:
            hi = mid
    return lo if pow(base, lo) <= v else lo - 1


def orbit(B, Q, r=1):
    out, v = [], r % Q
    while True:
        out.append(v)
        v = v * B % Q
        if v == r % Q:
            return out


def qd(a, b):
    """Exact quotient of two rationals (Fraction division, no floating point)."""
    return Fraction(a).__truediv__(Fraction(b))


def lcg(state):
    return (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)


# ---------------------------------------------------------------- 1. kernel and coset structure (Lemma 1, steps 1-2)

def kernel_modulus(u, B):
    """d = prod p^{v_p(B^t - 1)} for the least t with B^t = 1 mod p (odd p | u) and mod 4 (if 2 | u)."""
    primes = prime_factors(u)
    t = 1
    while not all(pow(B, t, 4 if p == 2 else p) == 1 % (4 if p == 2 else p) for p in primes):
        t += 1
    d = 1
    for p in primes:
        v = val(pow(B, t) - 1, p)
        ok(v >= (2 if p == 2 else 1), "valuation at p of B^t - 1 below the required minimum")
        d *= p ** v
    return t, d


def check_structure():
    cases = [(3, 2, 3), (3, 2, 5), (3, 4, 4), (3, 4, 6), (5, 2, 3), (5, 7, 3), (2, 3, 6), (2, 3, 7), (2, 5, 6),
             (6, 5, 3), (7, 3, 2), (7, 3, 3), (15, 2, 2), (15, 2, 3), (9, 2, 3), (5, 6, 4), (3, 7, 5), (3, 5, 6)]
    state = 12345
    negative_control_failed = False
    total_intervals = 0
    for u, B, k in cases:
        Q = u ** k
        ok(gcd(B, Q) == 1, "B must be coprime to u")
        t, d = kernel_modulus(u, B)
        ok(Q % d == 0, "d does not divide Q for case %r" % ((u, B, k),))
        ok(prime_factors(d) == prime_factors(Q), "rad(d) = rad(Q)")
        H = orbit(B, Q)
        P = len(H)
        Hset = set(H)
        kernel = set(range(1, Q, d)) if d > 1 else set(range(Q))
        ok(len(kernel) == Q // d, "kernel size Q/d")
        ok(kernel <= Hset, "kernel of reduction mod d is contained in <B>")
        # negative control: shrinking d by one prime factor must break containment in at least some case
        for p in prime_factors(d):
            d2 = d // p
            ker2 = set(range(1, Q, d2)) if d2 > 1 else {x for x in range(Q) if gcd(x, Q) == 1}
            if not ker2 <= Hset:
                negative_control_failed = True
        for r in (1, 2 if gcd(2, Q) == 1 else 1, Q - 1):
            rH = sorted({(r * h) % Q for h in H})
            res = {x % d for x in rH}
            cosets = len(res)
            ok(cosets <= phi(d), "number of cosets at most phi(d) <= d")
            ok(P == cosets * (Q // d), "|H| = (#cosets) Q/d")
            ok(set(rH) == {x for x in range(Q) if x % d in res}, "rH is a union of full progressions mod d")
            # exact grid counts for every grid interval [A,A')
            pref = [0] * (Q + 1)
            inset = set(rH)
            for x in range(Q):
                pref[x + 1] = pref[x] + (x in inset)
            for A in range(0, Q, max(1, Q // 90)):
                for A2 in range(A + 1, Q + 1, max(1, Q // 90)):
                    ok(abs((pref[A2] - pref[A]) * Q - P * (A2 - A)) <= cosets * Q, "grid count within #cosets")
                    total_intervals += 1
            # random rational intervals with arbitrary endpoints
            for _ in range(60):
                state = lcg(state)
                a = Fraction(state % 100003, 100003)
                state = lcg(state)
                b = Fraction(state % 100003, 100003)
                if a > b:
                    a, b = b, a
                cnt = sum(1 for x in rH if a * Q <= x < b * Q)
                ok(abs(cnt - P * (b - a)) <= cosets, "count in a real interval within #cosets")
                total_intervals += 1
    ok(negative_control_failed, "negative control: a smaller kernel modulus must fail somewhere")
    return len(cases), total_intervals


# ---------------------------------------------------------------- 2. orbit sizes (Lemma 1, step 3)

def check_orbit_sizes():
    n = 0
    for Q, B in ((27, 2), (81, 4), (125, 2), (49, 3), (225, 2), (64, 3), (216, 5), (243, 4), (343, 3)):
        H = orbit(B, Q)
        P = len(H)
        for h in range(1, Q):
            g0 = gcd(h, Q)
            size = len({(h * w) % Q for w in H})
            ok(size * phi(Q) >= P * phi(Q // g0), "orbit h<B> has at least phi(Q/g0) P / phi(Q) elements")
            ok(phi(Q) <= g0 * phi(Q // g0), "phi(Q)/phi(Q/g0) <= g0")
            n += 1
    return n


# ---------------------------------------------------------------- 3. Gauss sums in fixed point (Lemma 1, step 3 bound)

SCALE = 10 ** 60


def atan_inv(x):
    term = SCALE // x
    total, k, sign, x2 = term, 1, -1, x * x
    while term:
        term //= x2
        k += 2
        total += sign * (term // k)
        sign = -sign
    return total


PI = 16 * atan_inv(5) - 4 * atan_inv(239)


def cos_sin(t):
    c, s = SCALE, t
    tc, ts = SCALE, t
    n = 1
    while tc or ts:
        tc = -(tc * t // SCALE) * t // SCALE // ((2 * n - 1) * (2 * n))
        ts = -(ts * t // SCALE) * t // SCALE // ((2 * n) * (2 * n + 1))
        c += tc
        s += ts
        n += 1
    return c, s


def root_table(N):
    cz, sz = cos_sin(2 * PI // N)
    tc, ts = [SCALE], [0]
    for _ in range(N - 1):
        a, b = tc[-1], ts[-1]
        tc.append((a * cz - b * sz) // SCALE)
        ts.append((a * sz + b * cz) // SCALE)
    return tc, ts


def check_gauss_bound():
    """Numerical enclosure check of |G_chi(h)|^2 <= Q gcd(h,Q) for every character chi of <B> and every h, where
    G_chi(h) = sum_v chi(v) e(h v / Q).  The roots of unity are 60-digit fixed-point integers, so each test carries the
    relative tolerance 10^-24; it is NOT an exact algebraic equality, and a ratio that rounds to 1000 per mille means
    'equal to within the tolerance', not 'equal'.  The exact proof of the bound is Lemma 2.3 of the manuscript."""
    slack = SCALE * SCALE // 10 ** 24
    worst = 0
    n = 0
    for Q, B in ((9, 4), (27, 2), (25, 2), (81, 4), (49, 3), (64, 3), (125, 2), (225, 2)):
        V = orbit(B, Q)
        P = len(V)
        N = P * Q
        tc, ts = root_table(N)
        pv = [v * P for v in V]
        total_per_chi = {}
        for m in range(P):
            tot = 0
            base = [(m * i * Q) for i in range(P)]
            for h in range(Q):
                re = im = 0
                for i in range(P):
                    j = (base[i] + h * pv[i]) % N
                    re += tc[j]
                    im += ts[j]
                sq = re * re + im * im
                g0 = gcd(h, Q)
                ok(sq <= Q * g0 * SCALE * SCALE + slack, "Gauss-sum bound |G|^2 <= Q g0 at Q=%d B=%d m=%d h=%d" % (Q, B, m, h))
                worst = max(worst, sq * 1000 // (Q * g0 * SCALE * SCALE))
                tot += sq
                n += 1
            # Parseval: sum over h of |G_chi(h)|^2 = Q P  (tests the fixed-point engine itself)
            ok(abs(tot - Q * P * SCALE * SCALE) <= slack * Q, "Parseval identity sum_h |G|^2 = QP at Q=%d m=%d" % (Q, m))
    return n, worst


# ---------------------------------------------------------------- 4. final inequality at one large modulus

def exp_lower(n):
    """Exact rational lower bound for e^n (n a nonnegative integer): a partial sum of the positive Taylor series."""
    total, term = Fraction(0), Fraction(1)
    for j in range(1, 80):
        total += term
        term = term * n * Fraction(1, j)
    return total


def check_large_scale():
    u, B, k = 3, 2, 13
    Q = u ** k
    t, d = kernel_modulus(u, B)
    # Exact enclosure of each factor of the right side  d M / Q + K_u sqrt(Q) (1 + log Q)^2  of inequality (A):
    #   K_3 <= 5/2  <=>  5 (1 - 3^(-1/2)) >= 2  <=>  3 sqrt3 >= 5  <=>  3^3 >= 5^2
    ok(u ** 3 >= 5 ** 2, "K_3 <= 5/2")
    sq = isqrt(Q) + 1
    ok(sq * sq > Q, "sq >= sqrt(Q)")
    L = 1 + (7 * Q.bit_length() + 9) // 10          # an integer meant to satisfy L >= 1 + log Q
    ok(exp_lower(L - 1) >= Q, "L >= 1 + log Q, because exp(L - 1) >= Q (exact Taylor lower bound for exp)")
    sqrt_part = ceil_div(5 * sq * L * L, 2)         # >= K_3 sqrt(Q) (1 + log Q)^2

    def rhs_upper(M):
        """Rounded-up upper enclosure of the right side of (A) for the window length M."""
        return sqrt_part + ceil_div(d * M, Q)

    M = 900000
    additive = rhs_upper(M)
    ok(additive < M, "the right-hand side of (A) is below the window length at this scale")
    for a in (0, 500000):
        pts = []
        v = pow(B, a, Q)
        for _ in range(M):
            pts.append(v)
            v = v * B % Q
        pts.sort()
        state = 99 + a
        worst = 0
        for _ in range(40):
            state = lcg(state)
            lo = state % Q
            state = lcg(state)
            hi = state % Q
            if lo > hi:
                lo, hi = hi, lo
            cnt = bisect_left(pts, hi) - bisect_left(pts, lo)
            err = abs(cnt * Q - M * (hi - lo))      # = Q * |count - M |I||
            worst = max(worst, err // Q)
            ok(err <= additive * Q, "inequality (A) at Q = 3^13, a = %d" % a)
    # Unit-orbit control with many complete cycles.  Every point of the orbit of 2 is a unit modulo 3^13, so the interval
    # I = [0, 1/Q), which contains only the residue 0, has zero visits in every window of m complete periods.  The exact
    # error is M |I| = M / Q (no point is enumerated).  With m = 1,300,000 the error M/Q exceeds the sqrt-term alone, so the
    # full-cycle term d M / Q of (A) is what keeps the inequality true: deleting it makes this test fail.
    P = len(orbit(B, Q))
    ok(P * 3 == 2 * Q, "the orbit of 2 modulo 3^13 has period 2 * 3^12 = 2Q/3")
    M_cyc = 1300000 * P
    ok(M_cyc > sqrt_part * Q, "the exact error M/Q of the unit-orbit control exceeds the sqrt-term of (A)")
    ok(M_cyc <= rhs_upper(M_cyc) * Q, "inequality (A) holds with its full-cycle term for the unit-orbit control")
    # Constant-orbit control B = 1 (outside Theorem A: B = 1 is not covered): every point equals 1, so [0, 2/Q) has all
    # M points while M|I| = 2M/Q.  This only shows that the sampled test is not vacuous at this scale; it is not an
    # additive-term control.
    ctrl_err = (M * Q - M * 2) // Q
    ok(ctrl_err > additive, "constant-orbit control (outside Theorem A) exceeds the bound, so the sampled test can fail")
    return additive, M, worst


# ---------------------------------------------------------------- Stoneham clocks

def clock(b, c, g, s, B):
    pb = prime_factors(B)
    ok(gcd(b, c) == 1, "gcd(b,c) = 1")
    ok(all(B % p == 0 for p in prime_factors(b)), "every prime of b divides B")
    u = 1
    for p in prime_factors(c):
        if B % p:
            u *= p ** val(c, p)
    return pb, u


def d_k(b, c, g, s, k):
    return c ** k * b ** (s * g ** k)


def a_k(b, c, g, s, B, k):
    return max(ceil_div(k * val(c, p) + s * g ** k * val(b, p), val(B, p)) for p in prime_factors(B))


def z_k(b, c, g, s, B, k, u):
    return min(a_k(b, c, g, s, B, k + 1), floor_log(d_k(b, c, g, s, k + 1) // u ** k, B))


def prefix(b, c, g, s, k):
    t = Fraction(0)
    for j in range(1, k + 1):
        t += Fraction(1, d_k(b, c, g, s, j))
    return t


FAMILIES = [
    ("alpha_{2,3}, B=20", 2, 3, 3, 1, 20),
    ("alpha_{2,3}, B=40", 2, 3, 3, 1, 40),
    ("alpha_{2,3}, B=80", 2, 3, 3, 1, 80),
    ("alpha_{3,5} (g=5), B=6", 3, 5, 5, 1, 6),
    ("clock (3,5,g=3), B=6", 3, 5, 3, 1, 6),
    ("clock (2,3,g=3,s=2), B=20", 2, 3, 3, 2, 20),
    ("clock (3,10,g=4), B=6", 3, 10, 4, 1, 6),
]


def check_windows():
    n_windows = 0
    for name, b, c, g, s, B in FAMILIES:
        pb, u = clock(b, c, g, s, B)
        ok(1 < u, "u > 1 for " + name)
        K = 6 if g <= 4 else 4
        for k in range(1, K + 1):
            dk = d_k(b, c, g, s, k)
            Pk = prefix(b, c, g, s, k)
            ok(Pk.denominator == dk, "prefix is reduced: " + name)
            a = a_k(b, c, g, s, B, k)
            Q = u ** k
            if k >= 3 or a >= 1:
                ok(((Pk * B ** a) % 1).denominator == Q, "denominator after a_k shifts is exactly u^k: %s k=%d" % (name, k))
                if a >= 1:
                    ok(((Pk * B ** (a - 1)) % 1).denominator != Q, "a_k is the least clearing shift: %s k=%d" % (name, k))
            z = z_k(b, c, g, s, B, k, u)
            if z > a:
                ok(2 * Q * B ** (z - 1) <= d_k(b, c, g, s, k + 1), "tail bound on the last window shift: %s k=%d" % (name, k))
                n_windows += 1
    return n_windows


def check_orbit_perturbation():
    checked, intervals = 0, 0
    state = 777
    for name, b, c, g, s, B in FAMILIES:
        pb, u = clock(b, c, g, s, B)
        for k in range(2, 6 if g <= 4 else 4):
            a = a_k(b, c, g, s, B, k)
            z = z_k(b, c, g, s, B, k, u)
            if z - a < 2:
                continue
            Q = u ** k
            Pk = prefix(b, c, g, s, k)
            PK = prefix(b, c, g, s, k + 3)
            r = (Pk * B ** a % 1) * Q
            ok(r.denominator == 1 and gcd(r.numerator, Q) == 1, "numerator is a unit mod u^k")
            r = r.numerator
            xs, ys = [], []
            for n in range(a, z):
                x = (PK * B ** n) % 1
                y = Fraction(r * pow(B, n - a, Q) % Q, Q)
                ok(0 < (x - y) % 1 <= Fraction(1, Q), "orbit point equals rational orbit point plus a tail in (0,1/Q]: %s k=%d n=%d" % (name, k, n))
                xs.append(x)
                ys.append(y)
                checked += 1
            step = Fraction(1, 2 * Q)
            for _ in range(60):
                state = lcg(state)
                i = state % len(ys)
                state = lcg(state)
                j = state % len(ys)
                state = lcg(state)
                da = (state % 4) * step
                state = lcg(state)
                db = (state % 4) * step
                al, be = sorted([max(Fraction(0), ys[i] - da), min(Fraction(1), ys[j] + db)])
                if al == be:
                    continue
                cx = sum(1 for x in xs if al <= x < be)
                cy = sum(1 for y in ys if al <= y < be)
                arcs = sum(1 for y in ys
                           if 0 < (al - y) % 1 <= Fraction(1, Q) or 0 < (be - y) % 1 <= Fraction(1, Q) or (be == 1 and y >= 1 - Fraction(1, Q)))
                ok(abs(cx - cy) <= arcs, "perturbation changes the interval count only through the boundary arcs")
                intervals += 1
    return checked, intervals


def log_bracket(b, B, D):
    """Rational bracket m/D <= log_B b < (m+1)/D by exact integer comparison of b^D with B^m."""
    target = pow(b, D)
    lo, hi = 0, D + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pow(B, mid) <= target:
            lo = mid
        else:
            hi = mid
    return Fraction(lo, D), Fraction(lo + 1, D)


def check_window_ratios():
    """R(a_K)/a_K near rho and R(z_K)/z_K near sigma; the shape of the error is a finite certificate, not the proof."""
    out = []
    for name, b, c, g, s, B in FAMILIES:
        pb, u = clock(b, c, g, s, B)
        lam = max(Fraction(s * val(b, p), val(B, p)) for p in prime_factors(b))
        th_lo, th_hi = log_bracket(b, B, 3000)
        th_lo, th_hi = s * th_lo, s * th_hi
        ok(lam < g * th_lo, "lambda < g theta: " + name)
        rho_lo = qd(g * th_lo - lam, (g - 1) * lam)
        rho_hi = qd(g * th_hi - lam, (g - 1) * lam)
        sig_lo = qd(g * th_lo - lam, (g - 1) * th_lo)
        sig_hi = qd(g * th_hi - lam, (g - 1) * th_hi)
        K = 9 if g <= 3 else 5
        zs, As = [], []
        R = 0
        for k in range(1, K + 1):
            A = a_k(b, c, g, s, B, k)
            Z = z_k(b, c, g, s, B, k, u)
            ok(Z <= a_k(b, c, g, s, B, k + 1), "windows are disjoint: " + name)
            As.append(A)
            zs.append(Z)
        for k in range(3, K + 1):
            Rk = sum(max(zs[j] - As[j], 0) for j in range(k - 1))
            ratio = Fraction(Rk, As[k - 1])
            allowance = Fraction(6 * k * k, As[k - 1])
            ok(rho_lo - allowance <= ratio <= rho_hi + allowance, "R(a_k)/a_k within 6k^2/a_k of rho: %s k=%d" % (name, k))
            Rz = sum(max(zs[j] - As[j], 0) for j in range(k))
            ratio2 = Fraction(Rz, zs[k - 1])
            allowance2 = Fraction(6 * k * k, zs[k - 1])
            ok(sig_lo - allowance2 <= ratio2 <= sig_hi + allowance2, "R(z_k)/z_k within 6k^2/z_k of sigma: %s k=%d" % (name, k))
        out.append((name, rho_lo, rho_hi))
    return out


# ---------------------------------------------------------------- parameter conditions and Bailey-Borwein list

def check_parameters():
    # classical clocks: s=1, g=c, B = b^p r, r prime not dividing bc
    n = 0
    for b, c in ((2, 3), (3, 5), (3, 2), (2, 5), (5, 2), (4, 3), (3, 4), (2, 7)):
        for r in (2, 3, 5, 7, 11, 13):
            if gcd(r, b * c) != 1:
                continue
            for p in range(1, 9):
                B = b ** p * r
                pb, u = clock(b, c, c, 1, B)
                ok(u == c, "classical windows have u = c (every prime of c is absent from B)")
                lam = Fraction(1, p)
                th_lo, th_hi = log_bracket(b, B, 300)
                cond = r < b ** (p * (c - 1))
                # exact: lambda < c theta  <=>  B < b^{pc}  <=>  r < b^{p(c-1)}
                ok(cond == (B < b ** (p * c)), "equivalent forms of the window condition")
                if lam < c * th_lo:
                    ok(cond, "enclosure says the window is nonempty; exact test agrees")
                if lam > c * th_hi:
                    ok(not cond, "enclosure says the window is empty; exact test agrees")
                # rho > 0 <=> r^c < B^{c-1}
                ok((r ** c < B ** (c - 1)) == cond, "rho > 0 iff r < b^{p(c-1)}")
                n += 1
    # alpha_{2,3} in B = 5 * 2^p: window exactly for p >= 2
    for p in range(1, 14):
        B = 5 * 2 ** p
        ok((5 ** 3 < B ** 2) == (p >= 2), "(3/2) log_B 5 < 1 exactly for p >= 2")
        ok((5 < 2 ** (2 * p)) == (p >= 2), "5 < 2^{2p} exactly for p >= 2")
    # (5/4) log_6 2 < 1/2 and (3/2) log_6 2 < 3/5 both reduce to 2^5 < 6^2
    ok(2 ** 5 < 6 ** 2, "2^5 < 6^2")
    ok(Fraction(5, 4) * Fraction(2, 5) == Fraction(1, 2) and Fraction(3, 2) * Fraction(2, 5) == Fraction(3, 5),
       "(5/4)(2/5) = 1/2 and (3/2)(2/5) = 3/5, the thresholds equivalent to log_6 2 < 2/5")
    # decimal values of the explicit bounds (c/(c-1)) log_B r, certified from both sides in parts per 10^4
    certified = {}
    for (b, c, r, p, lo4, hi4) in ((2, 3, 5, 2, 8058, 8059), (2, 3, 5, 3, 6544, 6545), (2, 3, 5, 4, 5509, 5510),
                                   (2, 3, 5, 5, 4756, 4757), (2, 3, 5, 6, 4185, 4186), (2, 3, 5, 7, 3736, 3737)):
        B = b ** p * r
        # bound = (c/(c-1)) log_B r  in (lo4/10^4, hi4/10^4)  <=>  r^{c*10^4} vs B^{(c-1)*lo4}
        ok(r ** (c * 10 ** 4) > B ** ((c - 1) * lo4) and r ** (c * 10 ** 4) < B ** ((c - 1) * hi4),
           "certified decimal for B=%d" % B)
        certified[B] = (lo4, hi4)
    # error exponents of the last two table rows (rounded down in the manuscript):
    #   eta = 1 - (1/2) log_3 5 in (0.267, 0.268)  <=>  log_3 5 in (1.464, 1.466)  <=>  3^1464 < 5^1000 < 3^1466
    ok(3 ** 1464 < 5 ** 1000 < 3 ** 1466, "eta of the clock (3,5,3,1) lies in (0.267, 0.268)")
    #   eta = min(log_4 5, 1 - (1/2) log_4 5) = 1 - (1/2) log_4 5 in (0.419, 0.420)  <=>  log_4 5 in (1.160, 1.162)
    ok(4 ** 1160 < 5 ** 1000 < 4 ** 1162, "eta of the clock (3,10,4,1) lies in (0.419, 0.420)")
    # in both rows the minimum defining eta is the second term, because 1 - x/2 < x  <=>  x > 2/3  <=>  5^3 > 3^2 (resp. 4^2)
    ok(5 ** 3 > 3 ** 2 and 5 ** 3 > 4 ** 2, "log_g 5 > 2/3 for g = 3, 4, so eta = 1 - (1/2) log_g 5")
    # Bailey-Borwein Example 1: the nonnormal bases for alpha_{2,3} up to 240 (their list), reproduced from Theorem 2
    bb = set()
    for B in range(2, 241):
        for p in range(1, 9):
            for q in range(1, 6):
                if B % (2 ** p * 3 ** q):
                    continue
                r = B // (2 ** p * 3 ** q)
                if r % 2 == 0 or r % 3 == 0:
                    continue
                if 3 ** q * r < 4 ** p:          # D = 3^{q/p} r^{1/p} / 2^{c-1} < 1 with c = 3
                    bb.add(B)
    published = {6, 12, 24, 36, 48, 60, 72, 96, 120, 144, 168, 192, 216, 240}
    ok(bb == published, "Theorem 2 hypotheses reproduce the published list of nonnormal bases up to 240: %r" % sorted(bb ^ published))
    # in every Bailey-Borwein base c divides B; in every window base above, no prime of c divides B
    ok(all(B % 3 == 0 for B in bb), "c | B in every Bailey-Borwein base")
    ok(all(gcd(5 * 2 ** p, 3) == 1 for p in range(2, 14)), "no prime of c divides B in our bases")
    # B = 6, c = 4 has c not dividing B but u = 1 : not covered by the u > 1 hypothesis
    pb, u = clock(3, 4, 4, 1, 6)
    ok(6 % 4 != 0 and u == 1, "c does not divide B but u = 1")
    # lambda >= g theta, e.g. alpha_{2,3} at B = 10: no window
    lam = Fraction(1, 1)
    th_lo, th_hi = log_bracket(2, 10, 400)
    ok(lam > 3 * th_hi, "B = 10 has no window (lambda > g theta)")
    return n, certified


# ---------------------------------------------------------------- ternary stitching of alpha_{2,3} (GF-364)

def to_digits(n, L):
    if L <= 30:
        out = []
        for _ in range(L):
            out.append(n % 3)
            n //= 3
        return out[::-1]
    h = L // 2
    hi, lo = divmod(n, 3 ** h)
    return to_digits(hi, L - h) + to_digits(lo, h)


def check_ternary():
    d = lambda k: 3 ** k * 2 ** (3 ** k)
    r = {k: floor_log(d(k), 3) for k in range(1, 11)}
    ok(r[1] == 2 and r[2] == 7 and 3 ** 2 <= 24 < 3 ** 3, "r_1 = 2, r_2 = 7")
    Kmax = 8
    stitched, errors, blocks, carries = [], 0, [], 0
    for k in range(1, Kmax + 1):
        m = r[k + 1]
        Pk, Pk1, PK = prefix(2, 3, 3, 1, k), prefix(2, 3, 3, 1, k + 1), prefix(2, 3, 3, 1, k + 3)
        # numerator of P_k is 1 mod 8 and 1 mod 3
        ok(Pk.numerator % 8 == 1 and Pk.numerator % 3 == 1, "reduced numerator of P_k is 1 mod 8 and mod 3")
        ok(Pk.denominator == d(k) and gcd(Pk.numerator, Pk.denominator) == 1, "P_k is in lowest terms with denominator d_k")
        sh = Pk1 * 3 ** m
        den = sh.denominator
        ok(den & (den - 1) == 0 and den.bit_length() - 1 <= 3 ** (k + 1), "denominator of 3^m P_{k+1} divides 2^{3^{k+1}} (m = r_{k+1})")
        U = (Pk * 3 ** m).__floor__()
        Upr = sh.__floor__()
        Ua = (PK * 3 ** m).__floor__()
        tailcap = Fraction(2 * 3 ** m, d(k + 4))
        ok((PK * 3 ** m) % 1 + tailcap < 1, "floor of 3^m alpha is determined by the partial sum")
        ok(Ua == Upr, "floor(3^m alpha) = floor(3^m P_{k+1})")
        C = Upr - U
        ok(C in (0, 1), "carry is 0 or 1")
        ratio = Fraction(3 ** m, d(k + 1))
        ok(Fraction(1, 3) < ratio < 1, "3^m / d_{k+1} in (1/3, 1)")
        ok((C == 1) == (((Pk * 3 ** m) % 1) + ratio >= 1), "carry iff {3^m P_k} + 3^m/d_{k+1} >= 1")
        dig_old, dig_new = to_digits(U, m), to_digits(Upr, m)
        ham = sum(1 for x, y in zip(dig_old, dig_new) if x != y)
        v3 = 0
        w = U + 1
        while w % 3 == 0:
            w //= 3
            v3 += 1
        ok(ham == (v3 + 1 if C else 0), "Hamming distance of the block equals v_3(U+1) + 1 on a carry")
        if C:
            carries += 1
            ok(dig_old[m - v3:] == [2] * v3 and dig_new[m - v3:] == [0] * v3, "trailing twos become zeros")
        blk_old = dig_old[r[k]:]
        blk_new = dig_new[r[k]:]
        stitched.extend(blk_old)
        errors += sum(1 for x, y in zip(blk_old, blk_new) if x != y)
        blocks.append(len(blk_old))
    n = len(stitched)
    ok(n == r[Kmax + 1] - r[1], "stitched blocks tile positions r_1+1 .. r_{K+1}")
    bad0 = sum(1 for i in range(n - 1) if (stitched[i], stitched[i + 1]) not in ((0, 0), (2, 2)))
    bad1 = sum(1 for i in range(n - 1) if (stitched[i], stitched[i + 1]) != (1, 1))
    ok(0 < bad0 < n and 0 < bad1 < n, "both pair counts are nontrivial on the finite stitched sequence")
    return n, errors, carries, bad0 * 1000 // n, bad1 * 1000 // n


# ---------------------------------------------------------------- main

def main():
    audit_source(__file__)
    print("1. kernel of reduction mod d inside <B>; coset and grid counts (Lemma 1, steps 1-2)")
    nc, ni = check_structure()
    print("   %d (u, B, k) cases, %d interval counts, negative control (smaller d fails) confirmed" % (nc, ni))
    print("2. orbit sizes |h<B>| >= phi(Q/g0) P / phi(Q) and phi(Q)/phi(Q/g0) <= g0")
    print("   %d (Q, B, h) cases" % check_orbit_sizes())
    print("3. numerical enclosure of the Gauss-sum bound |G_chi(h)|^2 <= Q gcd(h,Q) in 60-digit fixed point (tolerance 10^-24; Parseval as an engine test)")
    n3, worst = check_gauss_bound()
    print("   %d sums; largest |G|^2 / (Q g0) is %d per mille (numerical, to within the stated tolerance)" % (n3, worst))
    print("4. inequality (A) at Q = 3^13 where the right side is below the window length; exact enclosure of its factors; unit-orbit control with complete cycles")
    add, M, w = check_large_scale()
    print("   right side %d < M = %d; largest observed absolute error %d; 1,300,000-cycle control passes only with the full-cycle term" % (add, M, w))
    print("5. windows, clearance, minimality and tail bound for 7 clocks")
    print("   %d nonempty windows checked" % check_windows())
    print("6. orbit points = rational orbit + tail in (0, 1/Q]; boundary-arc perturbation lemma")
    c1, c2 = check_orbit_perturbation()
    print("   %d window points, %d random intervals" % (c1, c2))
    print("7. window-length ratios against rho and sigma (error shape 6k^2/N)")
    for name, lo, hi in check_window_ratios():
        print("   %-28s rho in (%d/10^6, %d/10^6)" % (name, lo.numerator * 10 ** 6 // lo.denominator, hi.numerator * 10 ** 6 // hi.denominator + 1))
    print("8. parameter conditions, certified decimals, Bailey-Borwein list reproduced")
    n8, cert = check_parameters()
    print("   %d classical (b,c,r,p) cases; certified bounds (units of 10^-4): %s" % (n8, ", ".join("B=%d: (%d,%d)" % (B, lo, hi) for B, (lo, hi) in sorted(cert.items()))))
    print("9. ternary stitching of alpha_{2,3} (finite measurement of the proved reduction)")
    n9, e9, c9, b0, b1 = check_ternary()
    print("   %d ternary positions, %d Hamming errors, %d carries, defect densities %d and %d per mille" % (n9, e9, c9, b0, b1))
    print("independent exact checks: %d assertions" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
