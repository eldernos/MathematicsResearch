"""Exact finite controls for the one-labelling note (Phase 85 C).

Python 3, standard library only, no input files.  The file contains no `assert`
statement: every check goes through require(), so the optimized interpreter
mode (-O) performs exactly the same checks.  Everything printed is a finite
statement about the listed parameters.
"""

import cmath
import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import ceil, isqrt

getcontext().prec = 80
CHECKS = 0
SOURCES = (2, 3, 5)
CONST = {2: 2, 3: 2, 5: 16}  # numerator c_q of the weight


def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise ValueError(message)


def ilog(q, x):
    """floor(log_q x) for integers x >= 1, exact."""
    k = int(x.bit_length() * math.log(2) / math.log(q))
    while k > 0 and q**k > x:
        k -= 1
    while q ** (k + 1) <= x:
        k += 1
    return k


def icbrt(n):
    k = int(round(n ** (1.0 / 3.0)))
    while k**3 > n:
        k -= 1
    while (k + 1) ** 3 <= n:
        k += 1
    return k


def weight(q, m):
    if q == 5:
        return (-1) ** ((m - 1) // 2) * (F(16, m * 5**m) - F(4, m * 239**m))
    return F(2, m * q**m)


def dweight(q, m):
    if q == 5:
        sign = -1 if ((m - 1) // 2) % 2 else 1
        return sign * (Decimal(16) / (m * Decimal(5) ** m) - Decimal(4) / (m * Decimal(239) ** m))
    return Decimal(2) / (m * Decimal(q) ** m)


def schedule(r, mode="cube"):
    K = max(3, icbrt(r)) if mode == "cube" else max(3, r // 6)
    w = max(1, K // 3)
    N = 3**r
    Q0 = N // w
    s_r = N - Q0 * w
    return N, K, w, Q0, s_r, 3 * N - 2 * s_r


# ---------------------------------------------------------------- A: schedule
def part_schedule():
    RMAX = 3000
    prev_K = prev_w = 0
    first_w2 = None
    for r in range(1, RMAX + 1):
        N, K, w, Q0, s_r, E = schedule(r)
        require(N % 2 == 1, "N odd")
        require(0 <= s_r < w and E == N + 2 * Q0 * w, "remainder and first remainder slot")
        require(K >= prev_K and w >= prev_w, "monotone K and w")
        prev_K, prev_w = K, w
        if w >= 2 and first_w2 is None:
            first_w2 = r
    require(first_w2 == 216, "first stage with a nontrivial permutation is 216")
    # K <= r/6 and q^{4K} <= N (equivalently q^{2K} <= sqrt N) from a first stage on
    onset = {}
    for q in SOURCES:
        last_bad = 0
        for r in range(1, RMAX + 1):
            N, K, w, _, _, _ = schedule(r)
            if q ** (4 * K) > N:
                last_bad = r
        onset[q] = last_bad + 1
    last_bad6 = max(r for r in range(1, RMAX + 1) if 6 * schedule(r)[1] > r)
    require(onset[5] == 18, "q^{2K} <= sqrt N for q = 5 from stage 18")
    require(last_bad6 + 1 == 18, "K <= r/6 from stage 18 (cube-root schedule)")
    # no upper-edge rejection: s_q(r) >= K + 2w from some stage on
    sonset = {}
    for q in SOURCES:
        last_bad = 0
        for r in range(1, RMAX + 1):
            N, K, w, _, _, _ = schedule(r)
            if ilog(q, N) < K + 2 * w:
                last_bad = r
        sonset[q] = last_bad + 1
    # the K = max(3, r // 6) schedule used by the exhaustive search
    for r in range(18, RMAX + 1):
        N, K, w, _, _, _ = schedule(r, "div6")
        require(5 ** (4 * K) <= N, "division schedule satisfies q^{2K} <= sqrt N for q <= 5")
        require(ilog(5, N) >= K + 2 * w, "division schedule: s >= K + 2w")
    print("schedule: K=max(3,icbrt r), w=max(1,K//3); first w>=2 at r=216; K<=r/6 from r=18;"
          " q^{4K}<=N from r=%d/%d/%d (q=2/3/5); s_q>=K+2w from r=%d/%d/%d; all checked to r=%d"
          % (onset[2], onset[3], onset[5], sonset[2], sonset[3], sonset[5], RMAX))


def part_beta():
    worst = {}
    for q in SOURCES:
        best = None
        for r in range(1, 3001):
            N = 3**r
            s = ilog(q, N)
            beta = F(q**s, N)
            require(F(1, q) < beta <= 1, "beta in (1/q,1]")
            require((beta == 1) == (q == 3), "beta = 1 exactly when q = 3")
            gap = beta * q - 1
            if best is None or gap < best[0]:
                best = (gap, r)
        worst[q] = best
    for q in (2, 5):
        gap, r = worst[q]
        require(gap > 0, "strict")
    print("beta=q^s/N: 1/q<beta<=1 for r<=3000, beta=1 iff q=3; closest to 1/q: q=2 r=%d (q*beta-1=%.4f),"
          " q=5 r=%d (q*beta-1=%.4f)"
          % (worst[2][1], float(worst[2][0]), worst[5][1], float(worst[5][0])))
    # the LS-42 convention (beta fixed to 1) is wrong at q = 2, 5: identity q^{n-m} = beta*N*q^{theta+2i+1}
    for q in SOURCES:
        for r in (7, 9, 12):
            N = 3**r
            s = ilog(q, N)
            for n in range(N, N + 12):  # b = q, so x = n is an integer
                B = 2 * ((n - s) // 2)
                theta = n - s - B
                for i in range(0, 4):
                    m = B - 2 * i - 1
                    require(q ** (n - m) == q**s * q ** (theta + 2 * i + 1), "exact common-scale identity")
                    require((q**s == N) == (q == 3), "beta convention distinguishes q=3")
    print("scale identity b^n a_m m/(c sigma) = beta N q^(theta+2i+1) exact at b=q; beta=1 convention fails for q=2,5")


# --------------------------------------------------------------- B: weights
def part_weights():
    M = 261
    atan_half = atan_inv(2)
    atan_third = atan_inv(3)
    pi = 4 * (atan_half + atan_third)
    targets = {2: Decimal(3).ln(), 3: Decimal(2).ln(), 5: pi}
    T = {2: Decimal(2), 3: Decimal(1), 5: Decimal(4)}
    out = []
    for q in SOURCES:
        total = sum(dweight(q, m) for m in range(1, M + 1, 2))
        tail = T[q] * Decimal(q) ** (-M) / (M + 1)
        diff = abs(total - targets[q])
        require(diff <= tail + Decimal(10) ** -70, "endpoint")
        require(tail < Decimal(10) ** -60, "tail small")
        out.append("%d:%.1e" % (q, float(diff)))
    # tangent identities for Machin
    require(F(120, 119) == (2 * F(5, 12)) / (1 - F(5, 12) ** 2), "tan 4 theta")
    require((F(120, 119) - F(1, 239)) / (1 + F(120, 119) * F(1, 239)) == 1, "Machin tangent one")
    # signs, ratios, secondary component
    for m in range(3, 302, 2):
        ratio = weight(5, m - 2) / weight(5, m)
        require(ratio < 0, "alternating sign")
        rho_m = F(5, 239) ** m / 4
        rho_p = F(5, 239) ** (m - 2) / 4
        require(rho_m <= F(1, 128) and rho_p < F(2, m), "rho bounds")
        mag = -ratio
        require(F(127, 128) * F(25 * m, m - 2) <= mag <= F(25 * m, m - 2) and mag > 25, "Machin magnitude ratio")
        require(abs(weight(5, m)) < F(16, m * 5**m), "pair is dominated by the first term")
    for q in (2, 3):
        for m in range(3, 302, 2):
            require(weight(q, m - 2) / weight(q, m) == F(q * q * m, m - 2), "log ratio")
    print("endpoints: |partial sum - target| for q=2/3/5 (ln3, ln2, pi) = %s, all below the certified tail bound;"
          " Machin tangent one, alternating ratios, secondary bounds checked to m=301" % "/".join(out))


def atan_inv(n):
    x = Decimal(1) / n
    total = Decimal(0)
    k = 0
    while True:
        term = x ** (2 * k + 1) / (2 * k + 1)
        if term < Decimal(10) ** -90:
            break
        total += term if k % 2 == 0 else -term
        k += 1
    return total


# ------------------------------------------------- C: shells differ in LS-42
def part_shells():
    m = 100
    shells = {q: (q ** ilog(q, m), q ** (ilog(q, m) + 1)) for q in SOURCES}
    require(shells == {2: (64, 128), 3: (81, 243), 5: (25, 125)}, "LS-42 shells of index 100")
    require(len({v for v in shells.values()}) == 3, "different shells")
    print("LS-42 shells containing index 100: q=2 %s, q=3 %s, q=5 %s (no common block law); common shell: [81,243) for N=3^4"
          % (shells[2], shells[3], shells[5]))


# ----------------------------------------- D: exact cut geometry on shells
def floor_log_table(q, b, N):
    """Return {n: floor(x_n)} for N <= n log_q b < 3N, by exact integer arithmetic."""
    lo, hi = q**N, q ** (3 * N)
    table = {}
    P = 1
    n = 0
    k, pw = 0, q
    while P < hi:
        while pw <= P:
            k += 1
            pw *= q
        if P >= lo:
            table[n] = k
        P *= b
        n += 1
    return table


def pmin(q, b, K):
    """least p with b^p >= q^{3K+2}, i.e. alpha p >= 3K+2."""
    target = q ** (3 * K + 2)
    p, P = 0, 1
    while P < target:
        P *= b
        p += 1
    return p


def geometry(q, b, r, K, w):
    N = 3**r
    s = ilog(q, N)
    Q0 = N // w
    s_r = N - Q0 * w
    E = 3 * N - 2 * s_r
    table = floor_log_table(q, b, N)
    alpha = Decimal(b).ln() / Decimal(q).ln()
    cut = {}
    for n, Lx in table.items():
        B = 2 * ((Lx - s) // 2)
        cut[n] = (B - 2 * K, B, B + K)
    retained = {n for n, (l, B, u) in cut.items() if l >= N and u < E}
    lower_rej = sum(1 for n, (l, B, u) in cut.items() if l < N)
    upper_rej = sum(1 for n, (l, B, u) in cut.items() if l >= N and u >= E)
    require(lower_rej <= (s + 2 * K + 2) / alpha + 1, "lower rejections bound")
    if s >= K + 2 * w:
        require(upper_rej == 0, "no upper rejection when s >= K + 2w")
    starts = [N + 2 * w * j for j in range(Q0)]
    for n in retained:
        l, B, u = cut[n]
        require(q**s <= u + 1, "tail: q^s <= u+1")
        require(l % 2 == 0 and (l + 1 - N) % 2 == 0 and B % 2 == 0, "parity at odd N")
        k0 = (l + 1 - N) // 2
        k1 = -(-k0 // w) * w
        first, last = N + 2 * k1, N + 2 * (k1 + w - 1)
        require(l < first and last <= B - 1 < u < E, "complete fresh block inside (l, B]")
        idx = [(B - 1 - (N + 2 * k)) // 2 for k in range(k1, k1 + w)]
        require(all(0 <= i < K for i in idx) and idx == sorted(idx, reverse=True)
                and idx[0] - idx[-1] == w - 1, "reversed interval of exponents in [0,K)")
        if q == 5:
            for i in idx:
                m = B - 1 - 2 * i
                require((-1) ** ((m - 1) // 2) == (-1) ** (B // 2 - 1 + i), "Machin sign (-1)^(B/2-1)(-1)^i")
        s_n = sum(1 for m in starts if m <= l)
        t_n = sum(1 for m in starts if m <= u)
        require(t_n - s_n <= -(-3 * K // (2 * w)) and t_n - s_n <= 8, "at most ceil(3K/2w) <= 8 hidden blocks")
    p = pmin(q, b, K)
    pairs = 0
    for n in retained:
        if n + p in retained:
            pairs += 1
            require(cut[n][2] < cut[n + p][0], "nesting u_n < l_{n+p} at the exact stride")
    # affected starts per block (the forecast changes only at l_n < m_j <= u_n)
    worst = 0
    for m in starts:
        cnt = sum(1 for n in retained if cut[n][0] < m <= cut[n][2])
        worst = max(worst, cnt)
    bound_real = int((Decimal(3 * K + 2) / alpha).to_integral_value(rounding="ROUND_FLOOR")) + 1
    require(worst <= bound_real, "affected starts per block within floor((3K+2)/alpha)+1")
    require(worst <= 9 * K, "affected starts per block at most 9K")
    return len(table), len(retained), lower_rej, upper_rej, pairs, worst, p


def part_geometry():
    rows = 0
    total_retained = 0
    max_aff = 0
    seen = []
    configs = [(5, 3, 1), (5, 6, 2), (5, 9, 3), (6, 12, 4)]
    bases = (2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 25, 239)
    for (r, K, w) in configs:
        for q in SOURCES:
            for b in bases:
                n_obs, n_ret, lo, up, pairs, worst, p = geometry(q, b, r, K, w)
                rows += 1
                total_retained += n_ret
                max_aff = max(max_aff, worst / K)
                if (q, b) in ((5, 2), (3, 2), (2, 2), (3, 3), (5, 5)) and (r, K, w) == (5, 6, 2):
                    seen.append("q=%d b=%d obs=%d ret=%d aff=%d" % (q, b, n_obs, n_ret, worst))
    print("geometry: %d (q,b,r,K,w) cases, exact cuts by integer powers, %d retained starts: containment, parity, Machin sign,"
          " nesting at stride p, hidden blocks<=8, affected starts<=9K (max ratio %.2f)"
          % (rows, total_retained, max_aff))
    print("geometry r=5 K=6 w=2: " + "; ".join(seen))
    top = 0
    for K in range(3, 5001):
        w = max(1, K // 3)
        require(K >= 3 * w and 2 * w - 1 <= K and 5 * w >= K, "K/5 <= w <= K/3 and a block fits")
        top = max(top, -(-3 * K // (2 * w)))
    require(top == 8, "ceil(3K/(2w)) <= 8 for 3 <= K <= 5000, with equality at K=5")
    # the exact slowest clock: b=2 observed through q=5 has alpha=log_5 2 < 1/2
    require(2**2 < 5, "log_5 2 < 1/2")
    print("slowest observation clock: alpha=log_5 2 < 1/2 (A's alpha > 1/2 needs the stride p=ceil((3K+2)/alpha), not 8K)")


# ----------------------------------------------------- E: mesh constants
def part_mesh():
    cases = 0
    worst_margin = None
    max_resets_ratio = Decimal(0)
    for q in SOURCES:
        for b in (2, 3, 4, 5, 6, 7, 10, 16, 239):
            alpha = Decimal(b).ln() / Decimal(q).ln()
            for r in (6, 8, 10, 12, 14):
                N = 3**r
                J0 = isqrt(N)
                require(2 * J0 >= isqrt(N) + 1 or N < 4, "J0 >= sqrt(N)/2")
                seen = {}
                found = None
                for j in range(J0 + 1):
                    f = (j * alpha / 2) % 1
                    bin_ = int(f * J0)
                    if bin_ in seen:
                        found = (seen[bin_], j)
                        break
                    seen[bin_] = j
                require(found is not None, "pigeonhole collision")
                k = found[1] - found[0]
                a = int((k * alpha / 2).to_integral_value(rounding="ROUND_HALF_EVEN"))
                dev = abs(k * alpha - 2 * a)
                require(1 <= k <= J0 and dev < Decimal(2) / J0, "|k alpha - 2a'| < 2/J0")
                Aprime = (alpha - Decimal(2 * a) / k) * N / alpha
                Delta = alpha * k / N
                lhs = Delta * (1 + abs(Aprime))
                rhs = (alpha + 4) / Decimal(N).sqrt()
                require(lhs <= rhs, "Delta (1+|A'|) <= (alpha+4)/sqrt N")
                margin = rhs - lhs
                if worst_margin is None or margin / rhs < worst_margin:
                    worst_margin = margin / rhs
                # resets of theta on [1,3] for several residues
                for z in range(min(k, 4)):
                    cz = Decimal(2 * a * z) / k - ilog(q, N)
                    t1, t3 = cz + Aprime, cz + 3 * Aprime
                    lo, hi = (t1, t3) if t1 <= t3 else (t3, t1)
                    # even integers strictly inside (lo, hi)
                    n_even = int((hi / 2).to_integral_value(rounding="ROUND_CEILING")) - int(
                        (lo / 2).to_integral_value(rounding="ROUND_FLOOR")) - 1
                    n_even = max(n_even, 0)
                    require(n_even <= abs(Aprime) + 1, "interior resets <= |A'|+1")
                    if abs(Aprime) > 0:
                        max_resets_ratio = max(max_resets_ratio, Decimal(n_even) / (abs(Aprime) + 1))
                cases += 1
    print("mesh: %d (q,b,r) cases: pigeonhole |k alpha-2a'|<2/J0, Delta(1+|A'|)<=(alpha+4)/sqrt N (min relative margin %.3f),"
          " interior resets <= |A'|+1 (max ratio %.3f)" % (cases, float(worst_margin), float(max_resets_ratio)))


# ------------------------------------------------ F: algebraic constants of p_I
def part_trig():
    for q in SOURCES:
        c = CONST[q]
        for K in range(1, 41):
            tau = [(-1) ** i if q == 5 else 1 for i in range(K)]
            freq = [c * q * tau[i] * q ** (2 * i) for i in range(K)]
            require(len(set(freq)) == K and all(f != 0 for f in freq), "distinct nonzero integer frequencies")
            require(sum(abs(f) for f in freq) == c * q * (q ** (2 * K) - 1) // (q * q - 1), "sum |lambda_i| geometric")
    # constants of Lemma 3 for the three sources at a sample (delta, D*)
    rows = []
    for q in SOURCES:
        for alpha in (Decimal(2).ln() / Decimal(5).ln(), Decimal(1), Decimal(2)):
            delta, Dstar = Decimal(1) / 2, Decimal(8)
            D = q * q + 2 / delta
            C1 = 18 * q * D + 18
            U = 2 * Decimal(math.pi) * CONST[q] * q / (q * q - 1)
            C3 = C1 + (alpha + 4) * (4 * U * q * q * (1 + Decimal(q).ln()) * Dstar + 3)
            require(C1 > 0 and C3 > C1, "constants")
        rows.append("q=%d C1=%.0f" % (q, float(18 * q * (q * q + 4) + 18)))
    print("p_I: frequencies c q tau_i q^(2i) distinct nonzero integers (q=2,3,5, K<=40), sum|lambda| geometric; sample constants "
          + ", ".join(rows) + " at (delta,D*)=(1/2,8)")


# ----------------------------------------- G: counts of the common law
def part_counts():
    # label count bound of the common law for the cube-root schedule
    for r in range(1, 151):
        total = 1
        for t in range(1, r + 1):
            N, K, w, Q0, _, _ = schedule(t)
            total += Q0 + 1
        t0 = r // 2
        w1 = schedule(t0 + 1)[2]
        bound1 = 1 + r + F(3 ** (t0 + 1) - 3, 2) + F(3 ** (r + 1) - 3 ** (t0 + 1), 2 * w1)
        require(total <= bound1, "sum bound")
        bound2 = 1 + r + F(3 * isqrt(3**r), 2) + F(3 * 3**r, 2 * w1)
        require(bound1 <= bound2 + 2, "closed form bound (floor of sqrt allows slack 2)")
        require(total <= bound2 + 2, "closed form count bound")
    # the labelling on small shells, with an artificial width, is a partition with every label once per block
    rng = random.Random(85)
    for (Kart, wart) in ((6, 2), (9, 3)):
        owner = {1: 0}
        for r in range(1, 6):
            N = 3**r
            Q0 = N // wart
            for j in range(Q0):
                perm = list(range(wart))
                rng.shuffle(perm)
                for pos in range(wart):
                    owner[N + 2 * (wart * j + pos)] = perm[pos]
            for k in range(N - Q0 * wart):
                owner[N + 2 * (Q0 * wart + k)] = k
            for j in range(Q0):
                labels = sorted(owner[N + 2 * (wart * j + pos)] for pos in range(wart))
                require(labels == list(range(wart)), "each label once per full block")
        odds = set(range(1, 3**6, 2))
        require(set(owner) == odds, "labels cover the odd integers exactly once")
    print("counts: sup_i d_i(X) <= 1+r+(3^(t0+1)-3)/2+(3^(r+1)-3^(t0+1))/(2 w_(t0+1)) <= r+1+3sqrt(X)/2+3X/(2w_(t0+1)) for 3^r<=X (r<=150);"
          " shells [N,3N) partition the odd integers with every label once per full block (artificial widths 2, 3)")


# ------------------------------- H: test-count budgets for the common list
def part_budget():
    # greedy potential, common list: 6480 T' K r^2 < N from stage 216
    worst = None
    for r in range(216, 2001):
        N, K, w, Q0, _, _ = schedule(r)
        m_r = r + 1
        S = sum(3**d * (2 * K + 1) ** (d * w) for d in range(1, K + 1))
        Tr = 2 * r * (r - 1) * m_r * r * S
        Tp = (32 * r + 1) * Tr
        lhs = 6480 * Tp * K * r * r
        require(lhs < N, "common-list greedy budget 6480 T' K r^2 < N")
        ratio = F(lhs, N)
        if worst is None or ratio > worst[0]:
            worst = (ratio, r)
    print("greedy budget (common list: 3 sources, m_r=r+1, 32r+1 prefixes, 9K affected starts): 6480 T' K r^2 < N for 216<=r<=2000,"
          " worst r=%d, log10 ratio %.1f" % (worst[1], math.log10(worst[0].numerator) - math.log10(worst[0].denominator)))
    # exhaustive search with K = max(3, r//6): LS-39 test family (heights up to r, d <= r) times 3^d source assignments
    alpha_min = math.log(2) / math.log(5)
    require(alpha_min**2 / (16 * (5 + alpha_min) ** 2) > 1 / 2600, "exponent constant 1/2600")
    last_bad = 0
    for r in range(18, 701):
        N, K, w, Q0, _, _ = schedule(r, "div6")
        # every term of S is at most its largest, d = r: ln S <= ln r + r ln 3 + r w ln(2r+1)
        lnP = (Decimal(4).ln() + Decimal(5 * N + 1).ln() + Decimal(2 * r * (r - 1) * r).ln()
               + Decimal(r).ln() + r * Decimal(3).ln() + r * w * Decimal(2 * r + 1).ln())
        if lnP >= Decimal(N) / (2600 * K * r * r):
            last_bad = r
    require(last_bad == 0, "exhaustive union bound from stage 18")
    print("exhaustive search (K=max(3,r//6), w=K//3 so w>=2 from r=36, epsilon=1/r, zero background, heights<=r, d<=r, 3^d source"
          " assignments): ln P_r < N/(2600 K r^2) for every 18<=r<=700")


# -------------------------------------------------------- I: toy selection
def toy_setup():
    N, K, w = 27, 6, 2
    Q0 = N // w
    s_r = N - Q0 * w
    E = 3 * N - 2 * s_r
    starts = [N + 2 * w * j for j in range(Q0)]
    return N, K, w, Q0, E, starts


ROWS = {  # coefficient on (X_2, X_3, X_5) and clock q0 = smallest nonzero radix
    "2": ((1, 0, 0), 2),
    "3": ((0, 1, 0), 3),
    "5": ((0, 0, 1), 5),
    "(1,-1,1)": ((1, -1, 1), 2),
    "(0,-1,1)": ((0, -1, 1), 3),
}


def toy_tests(names, bases=(2, 3)):
    return [(name, b) for name in names for b in bases]


def toy_tables(tests, N, K, w, Q0, E, starts, NFREE):
    """For every test and retained start: (s_n, t_n, [(e0,e1) for blocks < t_n])."""
    tables = []
    for name, b in tests:
        coeff, q0 = ROWS[name]
        s = ilog(q0, N)
        table = floor_log_table(q0, b, N)
        obs = []
        for n in sorted(table):
            Lx = table[n]
            B = 2 * ((Lx - s) // 2)
            l, u = B - 2 * K, B + K
            if l < N or u >= E:
                continue
            s_n = sum(1 for m in starts if m <= l)
            t_n = sum(1 for m in starts if m <= u)
            blocks = []
            for j in range(t_n):
                m0 = starts[j]
                vals = []
                for bit in (0, 1):  # bit 1 swaps: label 1 sits on the first slot
                    slot = m0 if bit else m0 + 2
                    turn = F(0)
                    if slot <= u:
                        turn = sum(c * weight(qq, slot) for c, qq in zip(coeff, SOURCES)) * b**n
                        turn = turn % 1
                    vals.append(cmath.exp(2j * math.pi * float(turn)))
                blocks.append(tuple(vals))
            obs.append((n, s_n, t_n, blocks))
        tables.append(obs)
    return tables


OFFSET = 1  # block 0 starts at N, so it is always known at a lower cut; blocks 1..NFREE are free


def ez(obs, prefix, NFREE):
    """E[Z_n | first len(prefix) free blocks]: independent blocks, so the mean factorizes."""
    n, s_n, t_n, blocks = obs
    val = 1 + 0j
    for j in range(t_n):
        e0, e1 = blocks[j]
        f = j - OFFSET
        if f < 0 or f >= NFREE:
            val *= e0
        elif f < len(prefix):
            val *= e1 if prefix[f] else e0
        else:
            val *= (e0 + e1) / 2
    return val


def forecast(obs, prefix, NFREE):
    n, s_n, t_n, blocks = obs
    if OFFSET + len(prefix) <= s_n:
        return 0j
    return ez(obs, prefix, NFREE) - ez(obs, prefix[:max(0, s_n - OFFSET)], NFREE)


def potential_and_deltas(tables, prefix, NFREE):
    """sum over tests and all prefixes of |M_{j,t}|^2 and the per-test prefix sums."""
    phi = 0.0
    sums = []
    for obs_list in tables:
        run = 0j
        row = []
        for obs in obs_list:
            run += forecast(obs, prefix, NFREE)
            phi += abs(run) ** 2
            row.append(run)
        sums.append(row)
    return phi, sums


def exhaustive_scores(tables, NFREE):
    scores = {}
    for code in range(2**NFREE):
        bits = tuple((code >> i) & 1 for i in range(NFREE))
        best = 0.0
        for obs_list in tables:
            run = 0j
            for obs in obs_list:
                n, s_n, t_n, blocks = obs
                run += ez(obs, bits, NFREE) - ez(obs, bits[:max(0, s_n - OFFSET)], NFREE)
                best = max(best, abs(run))
        scores[bits] = best
    return scores


def greedy(tables, NFREE):
    bits = ()
    ties = 0
    for j in range(NFREE):
        children = []
        for bit in (0, 1):
            phi, _ = potential_and_deltas(tables, bits + (bit,), NFREE)
            children.append(phi)
        if abs(children[0] - children[1]) <= 1e-9 * (1 + children[0]):
            ties += 1  # lexicographically first permutation, as in the selector
        bits += (0 if children[0] <= children[1] + 1e-9 * (1 + children[0]) else 1,)
    return bits, ties


def part_toy():
    N, K, w, Q0, E, starts = toy_setup()
    NFREE = 6
    lists = {
        "A: q=3 only": ("3",),
        "C: q=2,3,5": ("2", "3", "5"),
        "CD: marginals + mixed rows": ("2", "3", "5", "(1,-1,1)", "(0,-1,1)"),
    }
    cache = {}
    for key, names in lists.items():
        tests = toy_tests(names)
        cache[key] = (tests, toy_tables(tests, N, K, w, Q0, E, starts, NFREE))
    full = cache["CD: marginals + mixed rows"][1]
    # affected starts per free block, |Delta M| <= 4 * count, and the martingale potential identity at every node
    max_aff = 0
    for obs_list in full:
        for j in range(OFFSET, OFFSET + NFREE):
            aff = sum(1 for obs in obs_list if obs[1] < j + 1 <= obs[2])
            max_aff = max(max_aff, aff)
    require(max_aff <= 9 * K, "toy affected starts <= 9K")
    nodes = 0
    biggest = 0.0
    for depth in range(NFREE):
        for code in range(2**depth):
            prefix = tuple((code >> i) & 1 for i in range(depth))
            parent, psums = potential_and_deltas(full, prefix, NFREE)
            drift = 0.0
            kids = []
            for bit in (0, 1):
                phi, csums = potential_and_deltas(full, prefix + (bit,), NFREE)
                kids.append(phi)
                for prow, crow in zip(psums, csums):
                    for pv, cv in zip(prow, crow):
                        step = abs(cv - pv)
                        biggest = max(biggest, step)
                        require(step <= 4 * max_aff + 1e-9, "|Delta M| <= 4 * affected starts")
                        drift += step**2 / 2
            require(abs((kids[0] + kids[1]) / 2 - (parent + drift)) < 1e-9 * (1 + parent + drift),
                    "conditional cross terms vanish: E[Phi_j | F_{j-1}] = Phi_{j-1} + E|Delta M|^2")
            nodes += 1
    print("toy shell N=27 K=6 w=2 (artificial; blocks 1..%d of %d free, 2 orders each): %d tree nodes satisfy"
          " E[Phi_j|F_(j-1)]=Phi_(j-1)+E|dM|^2 for the list CD; affected starts per block <= %d, |dM| <= 4*count"
          % (NFREE, Q0, nodes, max_aff))
    winners = {}
    ties_total = 0
    for key, (tests, tables) in cache.items():
        scores = exhaustive_scores(tables, NFREE)
        ordered = sorted(scores.items(), key=lambda kv: (kv[1], kv[0]))
        require(ordered[1][1] - ordered[0][1] > 1e-9, "unique exhaustive minimizer")
        gbits, ties = greedy(tables, NFREE)
        ties_total += ties
        winners[key] = (ordered[0][0], ordered[0][1], gbits)
    out = []
    for key in lists:
        ex, exs, gr = winners[key]
        out.append("%s -> exhaustive %s (max prefix score %.3f), greedy %s"
                   % (key, "".join(map(str, ex)), exs, "".join(map(str, gr))))
    print("toy winners (bit j = swap of block j+1): " + "; ".join(out))
    fullscores = exhaustive_scores(full, NFREE)
    cross = []
    for key in lists:
        ex, exs, gr = winners[key]
        cross.append("%s exhaustive %.3f greedy %.3f" % (key.split(":")[0], fullscores[ex], fullscores[gr]))
    print("max prefix score of each winner on the list CD (best over all 64: %.3f): %s"
          % (min(fullscores.values()), "; ".join(cross)))
    differ_eg = any(winners[k][0] != winners[k][2] for k in lists)
    differ_lists_ex = len({winners[k][0] for k in lists}) > 1
    differ_lists_gr = len({winners[k][2] for k in lists}) > 1
    print("toy: exhaustive differs from greedy for some list: %s; exhaustive winners differ between lists: %s;"
          " greedy winners differ between lists: %s; greedy exact ties broken lexicographically: %d"
          % (differ_eg, differ_lists_ex, differ_lists_gr, ties_total))


def part_integral():
    """Finite measurement (floating point midpoint rule) of the integral bound of Lemma 3 on single monotone pieces."""
    worst = 0.0
    count = 0
    for q, K, npts, intervals in ((2, 4, 80000, ((1, 3), (0, 4))), (3, 2, 40000, ((0, 2), (1, 2)))):
        beta = float(F(2 ** ilog(2, 3**5), 3**5)) if q == 2 else 1.0
        for Ap in (0.0, 2.5, 31.0):
            for cz in (0.0, 1.3):
                for i0, i1 in intervals:
                    total = 0.0
                    for j in range(npts):
                        v = 1 + 2 * (j + 0.5) / npts
                        theta = (cz + Ap * v) % 2.0
                        t = beta * q**theta / v
                        z = 0j
                        for i in range(i0, i1):
                            z += cmath.exp(2j * math.pi * CONST[q] * q * q ** (2 * i) * t)
                        total += abs(z) ** 2
                    integral = 2 * total / npts
                    bound = (18 * q * (q * q + 2) + 18) * K**1.5
                    require(integral <= bound, "integral of |p_I(xi T)|^2 within C_1 K^(3/2)")
                    worst = max(worst, integral / bound)
                    count += 1
    print("integral of |p_I(xi T_z(v))|^2 over [1,3] (finite measurement, q=2 and 3, xi=1, beta<1 for q=2): %d cases,"
          " largest measured/bound = %.3f" % (count, worst))


def main():
    part_schedule()
    part_beta()
    part_weights()
    part_shells()
    part_geometry()
    part_mesh()
    part_trig()
    part_integral()
    part_counts()
    part_budget()
    part_toy()
    print("checks: %d  failures: 0" % CHECKS)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
