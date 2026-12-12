#!/usr/bin/env python3
"""Phase 51 Wave I, lane W1-W2 (Campaign VII, Protected Wildcard #2, Sonnet): exact verifier for the
Sylvester-radix digit law of Cahen's constant (BC-44).

Companion to notes/phase51/w1-w2-wildcard-sonnet.md.  Exact integers and fractions.Fraction only:
no float or complex literal, no true division, no math import, no `assert` statement (an embedded AST
audit enforces this).  Every check goes through require(...), a function that raises, so it stays
active under `python -O`.  The output is byte-identical under `python -B` and `python -B -O`.

Notation (see the note).  s_0 = 2, s_{j+1} = s_j^2 - s_j + 1 (Sylvester), Q_k = s_k - 1 = s_0 ... s_{k-1},
P(x) = x^2 - x + 1 (so s_{j+m} = P^(m)(s_j)), C = sum_{n>=0} (-1)^n / (s_n - 1) = sum_{j even} 1/s_j.
For k >= 3 put b = s_k, eps = (-1)^k, A' = (b-1) rho_k with rho_k = sum_{j<k, j even} 1/s_j (k even) or
rho_k = 1/(b-1) + sum_{j<k, j even} 1/s_j (k odd).  The universal integer sequence (e_n) is the Taylor
series of u(t) = sum_{i>=0} 1/P^(2i)(1/t).  The checks below replay, in exact arithmetic:

  S1  Sylvester basics: Q_k = prod s_j, s_j | s_k - 1, sum_{j<k} 1/s_j = 1 - 1/Q_k, the pairing identity
      1/Q_n - 1/Q_{n+1} = 1/s_n, the alternating partial sums = even Egyptian partial sums, the bracket for C;
  S2  analytic constants: the conjugacy f(z + 1/2) - 1/2 = z^2 + 1/4, the escape sequence zeta_n, the
      summable majorant M < 3 (so |e_n| <= 3 (7/4)^n by Cauchy), the polynomial recurrence for the reversed
      iterates ptilde_k against direct composition;
  S3  the universal sequence e_n (n <= NMAX) computed from the series, the Cauchy bound 4^n |e_n| <= 3 7^n,
      and an independent enclosure test  |U_k - sum_{n<=N} e_n b^-n| <= tail  for several k;
  S4  the heads are constant-digit in base s_k (1/s_j has the single repeating digit Q_k / s_j);
  S5  the digit law d_m(C; s_k) = A' + eps e_m on the rigorously proved window m <= W_proved(k) and on the
      measured window (exact first mismatch), certified against the true digits of C by an exact tail
      enclosure; the exit index m_out; the exact identity W_meas = m_out - 2 on the replayed range and the
      carry/borrow of size one at position m_out - 1;
  S6  orbit concentration {b^n C} within eta_n of rho_k and the discrepancy lower bound D_N >= 1 - 2 eta_{N-1};
  S7  reflection law between consecutive Sylvester radices;
  S8  multiplicative-order data: s_k^3 = -1 mod s_{k+1}, ord_{s_{k+2}}(s_k), ord_{s_j}(2): the data behind
      the first missing hypothesis of the fixed-radix handoff.

The final count is the number of finite checks that were executed.  They are not logically independent.
Finite digit computations are finite measurements; the proved statements are the paper proofs of the note.
"""
import ast
import sys
from fractions import Fraction

CHECKS = [0]
GROUPS = {}


def require(cond, name):
    """Count a passed check; raise (also under python -O) when it fails."""
    if not cond:
        raise AssertionError("FAILED: " + name)
    CHECKS[0] += 1
    group = name.split(":")[0]
    GROUPS[group] = GROUPS.get(group, 0) + 1


def audit_source():
    """Self audit: no float/complex literal, no assert, no true division, restricted imports."""
    with open(__file__, "r", encoding="utf-8") as handle:
        src = handle.read()
    tree = ast.parse(src)
    allowed = {"ast", "sys", "fractions"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise SystemExit("float/complex literal found")
        if isinstance(node, ast.Assert):
            raise SystemExit("assert statement found")
        if isinstance(node, ast.Div):
            raise SystemExit("true division found")
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "math", "random"):
            raise SystemExit("forbidden name " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed:
                    raise SystemExit("forbidden import " + alias.name)
        if isinstance(node, ast.ImportFrom) and node.module not in allowed:
            raise SystemExit("forbidden import-from " + str(node.module))
    require(True, "AUDIT: source has no float, complex, assert, true division or foreign import")


# ----------------------------------------------------------------------------------- Sylvester data
KMAX = 9          # largest radix index replayed in S4-S7
NMAX = 1000       # length of the universal sequence computed in S3
SYL = [2]


def syl(n):
    while len(SYL) <= n:
        last = SYL[-1]
        SYL.append(last * last - last + 1)
    return SYL[n]


def bits(n):
    return n.bit_length()


def recip(x):
    """Exact reciprocal of a positive Fraction (no true division)."""
    return Fraction(x.denominator, x.numerator)


# ----------------------------------------------------------------------------------- S1
def section_s1():
    for k in range(0, 14):
        q = 1
        for j in range(k):
            q *= syl(j)
        require(syl(k) - 1 == q, "S1: s_k - 1 = s_0 ... s_{k-1}, k=" + str(k))
    for k in range(1, 14):
        for j in range(k):
            require((syl(k) - 1) % syl(j) == 0, "S1: s_j divides s_k - 1, (j,k)=" + str((j, k)))
    for k in range(1, 12):
        total = Fraction(0)
        for j in range(k):
            total += Fraction(1, syl(j))
        require(total == 1 - Fraction(1, syl(k) - 1), "S1: sum_{j<k} 1/s_j = 1 - 1/Q_k, k=" + str(k))
    for n in range(0, 12):
        lhs = Fraction(1, syl(n) - 1) - Fraction(1, syl(n + 1) - 1)
        require(lhs == Fraction(1, syl(n)), "S1: 1/Q_n - 1/Q_{n+1} = 1/s_n, n=" + str(n))
    partial = Fraction(0)
    for n in range(0, 13):
        partial += Fraction((-1) ** n, syl(n) - 1)
        if n % 2 == 1:
            egypt = Fraction(0)
            for j in range(0, n, 2):
                egypt += Fraction(1, syl(j))
            require(partial == egypt, "S1: alternating partial sum equals even Egyptian partial sum, n=" + str(n + 1))
    low = Fraction(0)
    for j in range(0, 5, 2):
        low += Fraction(1, syl(j))
    high = low + Fraction(2, syl(6))
    require(Fraction(6434, 10000) < low and high < Fraction(6435, 10000),
            "S1: 0.6434 < C < 0.6435 (rigorous enclosure; tail of even terms < 2/s_{J+2})")
    for j in range(0, 12):
        require(syl(j + 2) >= 2 * syl(j + 1), "S1: s_{j+2} >= 2 s_{j+1}, j=" + str(j))
    return low


# ----------------------------------------------------------------------------------- S2
def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out


def poly_sub(a, b):
    return poly_add(a, [-x for x in b])


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


def reversed_iterates(top):
    """ptilde_k(t) = t^(2^k) p_k(1/t) for k = 0..top via ptilde_{k+1} = ptilde_k^2 - t^(2^k) ptilde_k + t^(2^(k+1))."""
    pt = [[1]]
    d = 1
    for _ in range(top):
        p = pt[-1]
        sq = poly_mul(p, p)
        shifted = [0] * d + p
        nxt = poly_sub(sq, shifted)
        nxt = nxt + [0] * (2 * d + 1 - len(nxt))
        nxt[2 * d] += 1
        pt.append(trim(nxt))
        d *= 2
    return pt


def direct_iterates(top):
    """p_k(x) by direct composition p_{k+1} = p_k^2 - p_k + 1, coefficient lists low-to-high."""
    ps = [[0, 1]]
    for _ in range(top):
        p = ps[-1]
        nxt = poly_add(poly_sub(poly_mul(p, p), p), [1])
        ps.append(trim(nxt))
    return ps


def section_s2():
    for num in range(-6, 7):
        z = Fraction(num, 3)
        x = z + Fraction(1, 2)
        lhs = x * x - x + 1 - Fraction(1, 2)
        require(lhs == z * z + Fraction(1, 4), "S2: f(z+1/2) - 1/2 = z^2 + 1/4 at z=" + str(z))
    # escape sequence zeta_0 = 5/4, zeta_{n+1} = zeta_n^2 - 1/4
    zeta = [Fraction(5, 4)]
    for _ in range(8):
        zeta.append(zeta[-1] * zeta[-1] - Fraction(1, 4))
    for n in range(8):
        require(zeta[n + 1] > zeta[n] and zeta[n] >= Fraction(5, 4), "S2: zeta increasing, n=" + str(n))
    mu = [recip(zeta[2 * i] - Fraction(1, 2)) for i in range(4)]
    for n in range(3, 8):
        require(zeta[n + 1] - Fraction(1, 2) >= 2 * (zeta[n] - Fraction(1, 2)), "S2: zeta doubling step, n=" + str(n))
    for n in range(6, 7):
        require(zeta[n + 2] - Fraction(1, 2) >= 4 * (zeta[n] - Fraction(1, 2)), "S2: zeta quadrupling over two steps, n=" + str(n))
    bound = mu[0] + mu[1] + mu[2] + 2 * mu[3]
    require(bound < 3, "S2: M <= mu_0 + mu_1 + mu_2 + 2 mu_3 < 3")
    # sanity: the iterates satisfy the lower bound |P^n(x)| >= zeta_n - 1/2 for real x on the escape circle
    for den in (7, 8, 9, 11):
        x = Fraction(den, 4)
        cur = x
        for n in range(6):
            require(abs(cur) >= zeta[n] - Fraction(1, 2), "S2: |P^n(x)| >= zeta_n - 1/2, x=" + str(x) + " n=" + str(n))
            cur = cur * cur - cur + 1
    # reversed iterates against direct composition
    top = 7
    pt = reversed_iterates(top)
    direct = direct_iterates(top)
    for k in range(top + 1):
        d = 2 ** k
        rev = trim(list(reversed(direct[k] + [0] * (d + 1 - len(direct[k])))))
        require(pt[k] == rev, "S2: ptilde_k equals the reversed coefficient list of p_k, k=" + str(k))
        require(len(direct[k]) == d + 1 and direct[k][-1] == 1 and direct[k][0] == (1 if k >= 1 else 0),
                "S2: p_k monic of degree 2^k with p_k(0) = 1 (k>=1), k=" + str(k))


# ----------------------------------------------------------------------------------- S3
def series_inverse(a, m):
    """Power series 1/a up to degree m, a[0] = 1 (list of ints, finite degree)."""
    out = [0] * (m + 1)
    out[0] = 1
    for n in range(1, m + 1):
        acc = 0
        top = min(n, len(a) - 1)
        for k in range(1, top + 1):
            acc += a[k] * out[n - k]
        out[n] = -acc
    return out


def universal_sequence(nmax):
    """e_n = [t^n] sum_{i>=0} t^(4^i) / ptilde_{2i}(t), n = 0..nmax."""
    imax = 0
    while 4 ** (imax + 1) <= nmax:
        imax += 1
    pt = reversed_iterates(2 * imax)
    e = [0] * (nmax + 1)
    i = 0
    while 4 ** i <= nmax:
        d = 4 ** i
        inv = series_inverse(pt[2 * i], nmax - d)
        for n in range(nmax - d + 1):
            e[n + d] += inv[n]
        i += 1
    return e


def section_s3(e):
    require(e[0] == 0 and e[1] == 1 and e[2] == 0 and e[3] == 0 and e[4] == 1, "S3: e_0..e_4 = 0,1,0,0,1")
    require(e[5:15] == [2, 2, 1, -1, -4, -7, -8, -5, 3, 15], "S3: e_5..e_14 = 2,2,1,-1,-4,-7,-8,-5,3,15")
    # linear recurrence of order 4 (characteristic polynomial p_2) holds while only the first two terms of u contribute
    for n in range(8, 16):
        require(e[n] == 2 * e[n - 1] - 2 * e[n - 2] + e[n - 3] - e[n - 4], "S3: order-4 recurrence for e_n, 8<=n<16, n=" + str(n))
    for n in range(0, len(e)):
        require(4 ** n * abs(e[n]) <= 3 * 7 ** n, "S3: Cauchy bound 4^n |e_n| <= 3 7^n, n=" + str(n))
    peak = max(abs(x) for x in e)
    require(peak > 10 ** 100, "S3: |e_n| reaches 10^100 within NMAX (finite growth evidence)")
    # independent enclosure: U_k = sum_{i>=0} 1/s_{k+2i} against sum_{n<=N} e_n b^-n
    for k, nn in ((3, 300), (4, 300), (5, 300), (6, 300)):
        b = syl(k)
        icount = 0
        while bits(syl(k + 2 * icount + 2)) <= nn * bits(b) + 6:
            icount += 1
        head = Fraction(0)
        for i in range(icount + 1):
            head += Fraction(1, syl(k + 2 * i))
        tail_u = Fraction(2, syl(k + 2 * icount + 2))
        series = Fraction(0)
        for n in range(1, nn + 1):
            series += Fraction(e[n], b ** n)
        r = Fraction(7, 4 * b)
        tail_s = 3 * r ** (nn + 1) * recip(1 - r)
        diff = head - series
        if diff < 0:
            diff = -diff
        require(diff <= tail_u + tail_s, "S3: |U_k - sum_{n<=N} e_n b^-n| <= tails, k=" + str(k))
        require(tail_u + tail_s < Fraction(2, b) ** nn, "S3: the tails are below (2/b)^N, k=" + str(k))


# ----------------------------------------------------------------------------------- S4
def law_data(k):
    b = syl(k)
    q = b - 1
    a_prime = 0
    for j in range(0, k, 2):
        a_prime += q // syl(j)
    eps = 1
    if k % 2 == 1:
        a_prime += 1
        eps = -1
    return b, a_prime, eps


def section_s4():
    for k in range(3, KMAX + 1):
        b = syl(k)
        q = b - 1
        for j in range(k):
            m = q // syl(j)
            require(q % syl(j) == 0, "S4: s_j | b - 1, (j,k)=" + str((j, k)))
            r = 1
            ok = True
            for _ in range(30):
                r *= b
                dgt = r // syl(j)
                r -= dgt * syl(j)
                if dgt != m:
                    ok = False
            require(ok, "S4: 1/s_j has constant digit Q_k/s_j in base s_k, (j,k)=" + str((j, k)))
        total = 0
        for j in range(k):
            total += q // syl(j)
        require(total == q - 1, "S4: sum_{j<k} Q_k/s_j = Q_k - 1, k=" + str(k))
        b2, a_prime, eps = law_data(k)
        rho = Fraction(a_prime, b - 1)
        require(Fraction(6, 10) < rho < Fraction(7, 10), "S4: 0.6 < rho_k < 0.7, k=" + str(k))
        require((b - 1) * rho == a_prime, "S4: (b-1) rho_k = A' integer (fixed point of x -> b x mod 1), k=" + str(k))


# ----------------------------------------------------------------------------------- S5
def proved_window(b):
    """Largest W with 21 (7/4)^W <= (4b - 7) / 4, i.e. eta_W <= 1/4 (integer arithmetic)."""
    w = 0
    while 84 * 7 ** (w + 1) <= (4 * b - 7) * 4 ** (w + 1):
        w += 1
    return w


def true_digits(k, nd):
    """First nd base-s_k digits of C with an exact tail certificate; returns the digit list."""
    b = syl(k)
    j = k
    if j % 2 == 1:
        j += 1
    while bits(syl(j + 2)) <= nd * bits(b) + 8:
        j += 2
    while True:
        den = 1
        for i in range(0, j + 1, 2):
            den *= syl(i)
        num = 0
        for i in range(0, j + 1, 2):
            num += den // syl(i)
        r = num
        digs = []
        for _ in range(nd):
            r *= b
            dgt = r // den
            r -= dgt * den
            digs.append(dgt)
        if (den - r) * syl(j + 2) >= 2 * b ** nd * den:
            return digs, j
        j += 2


RESULTS = {}


def section_s5(e):
    for k in range(3, KMAX + 1):
        b, a_prime, eps = law_data(k)
        wp = proved_window(b)
        nd = min(NMAX - 1, 4 * wp + 20)
        digs, jj = true_digits(k, nd)
        for m in range(1, wp + 1):
            require(digs[m - 1] == a_prime + eps * e[m], "S5: proved window d_m = A' + eps e_m, (k,m)=" + str((k, m)))
        mis = 0
        for m in range(1, nd + 1):
            if digs[m - 1] != a_prime + eps * e[m]:
                mis = m
                break
        require(mis > wp, "S5: first mismatch lies beyond the proved window, k=" + str(k))
        mout = 0
        for m in range(1, NMAX + 1):
            v = a_prime + eps * e[m]
            if v < 0 or v > b - 1:
                mout = m
                break
        require(mout > 0, "S5: the generalized digit string exits [0, b-1], k=" + str(k))
        require(mis <= mout, "S5: the measured mismatch precedes or equals the exit index, k=" + str(k))
        wmeas = mis - 1
        require(wmeas == mout - 2, "S5: measured window equals m_out - 2, k=" + str(k))
        sign = 1 if a_prime + eps * e[mout] > b - 1 else -1
        require(digs[mout - 2] - (a_prime + eps * e[mout - 1]) == sign,
                "S5: true digit m_out-1 differs from the law by +1 (carry) or -1 (borrow), k=" + str(k))
        RESULTS[k] = (b, a_prime, eps, wp, wmeas, mout, jj, nd, digs)
        # no digit 0 or b-1 inside the measured window
        for m in range(1, wmeas + 1):
            require(0 < digs[m - 1] < b - 1, "S5: no extreme digit inside the window, (k,m)=" + str((k, m)))
    # digits in the proved window are all within 3 (7/4)^m of A'
    for k in range(3, KMAX + 1):
        b, a_prime, eps, wp, wmeas, mout, jj, nd, digs = RESULTS[k]
        for m in range(1, wp + 1):
            require(4 ** m * abs(digs[m - 1] - a_prime) <= 3 * 7 ** m, "S5: |d_m - A'| <= 3 (7/4)^m, (k,m)=" + str((k, m)))


# ----------------------------------------------------------------------------------- S6
def section_s6():
    for k in range(3, KMAX + 1):
        b, a_prime, eps, wp, wmeas, mout, jj, nd, digs = RESULTS[k]
        # eta_n = 21 (7/4)^n / (4b - 7); orbit points {b^n C} lie within eta_n of rho
        val = 0
        for dg in digs:
            val = val * b + dg
        pw = b ** (nd - 1)
        for n in range(0, wp):
            tlen = nd - n
            # x_n in [val / b^tlen, (val + 1) / b^tlen) where val is the integer spelled by digits n+1..nd
            lhs_lo = val * (b - 1) - a_prime * b ** tlen
            lhs_hi = (val + 1) * (b - 1) - a_prime * b ** tlen
            worst = max(abs(lhs_lo), abs(lhs_hi))
            # worst / ((b-1) b^tlen) <= eta_n  <=>  worst * (4b-7) 4^n <= (b-1) b^tlen 21 7^n
            require(worst * (4 * b - 7) * 4 ** n <= (b - 1) * b ** tlen * 21 * 7 ** n,
                    "S6: |{b^n C} - rho_k| <= eta_n, (k,n)=" + str((k, n)))
            val -= digs[n] * pw
            pw //= b
        # discrepancy lower bound D_N >= 1 - 2 eta_{N-1}, evaluated at N = W_proved (eta <= 1/4)
        n_last = wp - 1
        eta_num = 21 * 7 ** n_last
        eta_den = (4 * b - 7) * 4 ** n_last
        require(4 * eta_num <= eta_den, "S6: eta_{N-1} <= 1/4 at N = W_proved, k=" + str(k))
        RESULTS[k] = RESULTS[k] + ((eta_num, eta_den),)
    # uniform statement: for the largest n with (7/4)^(2n) <= b one has eta_n^2 b <= 30
    for k in range(3, KMAX + 1):
        b = RESULTS[k][0]
        n_star = 0
        while 49 ** (n_star + 1) <= 16 ** (n_star + 1) * b:
            n_star += 1
        eta_num = 21 * 7 ** n_star
        eta_den = (4 * b - 7) * 4 ** n_star
        require(eta_num * eta_num * b <= 30 * eta_den * eta_den, "S6: eta_n^2 b <= 30 at n ~ (1/2) log_{7/4} b, k=" + str(k))
        if k >= 5:
            require(n_star >= 1 and 4 * eta_num <= eta_den, "S6: that index lies inside the proved window, k=" + str(k))


# ----------------------------------------------------------------------------------- S7
def section_s7():
    for k in range(3, KMAX):
        b1, a1, e1, wp1, wm1, mo1, j1, nd1, d1 = RESULTS[k][:9]
        b2, a2, e2, wp2, wm2, mo2, j2, nd2, d2 = RESULTS[k + 1][:9]
        require(e1 == -e2, "S7: consecutive radices have opposite parity sign, k=" + str(k))
        lim = min(wm1, wm2)
        total = a1 + a2
        for m in range(1, lim + 1):
            require(d1[m - 1] + d2[m - 1] == total, "S7: reflection law d_m^(k) + d_m^(k+1) = A'_k + A'_{k+1}, (k,m)=" + str((k, m)))
        require(syl(k + 1) == b1 * b1 - b1 + 1, "S7: s_{k+1} = s_k^2 - s_k + 1, k=" + str(k))


# ----------------------------------------------------------------------------------- S8
def order_mod(base, mod):
    x = base % mod
    n = 1
    while x != 1:
        x = x * base % mod
        n += 1
    return n


def section_s8():
    for k in range(1, 11):
        m = syl(k + 1)
        s = syl(k)
        require((s ** 3 + 1) % m == 0, "S8: s_{k+1} divides s_k^3 + 1, k=" + str(k))
        require((s * s - 1) % m != 0 and (s - 1) % m != 0, "S8: s_k^2 and s_k are not 1 mod s_{k+1}, k=" + str(k))
    orders = {}
    for k in (1, 2, 3):
        orders[k] = order_mod(syl(k), syl(k + 2))
    require(orders == {1: 42, 2: 276, 3: 155402}, "S8: ord_{s_{k+2}}(s_k) = 42, 276, 155402 for k = 1, 2, 3")
    two = {}
    for j in range(1, 6):
        two[j] = order_mod(2, syl(j))
    require(two[1] == 2 and two[2] == 3 and two[3] == 14, "S8: ord_{s_j}(2) = 2, 3, 14 for j = 1, 2, 3")
    require(two[4] > 100, "S8: ord_{s_4}(2) exceeds 100")
    require(two[5] > 10 ** 4, "S8: ord_{s_5}(2) exceeds 10^4")
    return orders, two


# ----------------------------------------------------------------------------------- main
def main():
    audit_source()
    low = section_s1()
    section_s2()
    e = universal_sequence(NMAX)
    section_s3(e)
    section_s4()
    section_s5(e)
    section_s6()
    section_s7()
    orders, two = section_s8()
    print("Phase 51 W1-W2 verifier: Sylvester-radix digit law of Cahen's constant (BC-44)")
    print("universal sequence e_1..e_14 = " + ",".join(str(x) for x in e[1:15]))
    print("max |e_n| for n <= " + str(NMAX) + " has " + str(len(str(max(abs(x) for x in e)))) + " digits")
    print("C enclosure low numerator/denominator bit sizes: " + str(bits(low.numerator)) + "/" + str(bits(low.denominator)))
    print("k  bits(s_k)  W_proved  W_measured  m_out  A'-digit-count  (measured window = m_out - 2)")
    for k in range(3, KMAX + 1):
        b, a_prime, eps, wp, wmeas, mout, jj, nd, digs = RESULTS[k][:9]
        print(str(k) + "  " + str(bits(b)) + "  " + str(wp) + "  " + str(wmeas) + "  " + str(mout) + "  " + str(len(str(a_prime))))
    print("measured window per bit of s_k (x1000): " + ",".join(str(RESULTS[k][4] * 1000 // bits(RESULTS[k][0])) for k in range(3, KMAX + 1)))
    print("proved window per bit of s_k (x1000): " + ",".join(str(RESULTS[k][3] * 1000 // bits(RESULTS[k][0])) for k in range(3, KMAX + 1)))
    print("ord_{s_{k+2}}(s_k), k=1..3: " + ",".join(str(orders[k]) for k in (1, 2, 3)))
    print("ord_{s_j}(2), j=1..5: " + ",".join(str(two[j]) for j in range(1, 6)))
    for key in sorted(GROUPS):
        print("group " + key + ": " + str(GROUPS[key]) + " checks")
    print("ALL CHECKS PASSED: " + str(CHECKS[0]))


if __name__ == "__main__":
    main()
    sys.exit(0)
