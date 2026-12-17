"""Phase 65 W1-E3a verifier: literal digit changes of e (Team E3a, Opus).

Exact integer and Fraction arithmetic only.  The embedded AST check below
rejects float and complex literals or constructors, true division and assert
statements, so `python -I -B` and `python -I -B -O` run identical checks.
Every check raises ArithmeticError on failure.  Output is written as LF bytes.

Sections (see notes/phase65/w1-e3a-euler-literal-opus.md):
  P  Pade columns (Q_k, E_k): determinant, parity, units at 3 and 5, ratios,
     signed errors against a certified factorial enclosure of e.
  L  literal changes in bases 2, 3, 10: block identities, residues, signs,
     two-sided bounds, nearestness, binary unit corrections.
  S  run-distance sandwich b^(-H-1) < ||(b-1) b^n e|| < (b-1) b^(-H).
  V  averaging lemma (pairs and k-clusters), exhaustive on small cases.
  D  Pade coordinates at the balanced index: identities, parity, two-sided
     bounds, basis-independent floor, half-integer remainder sizes.
  X  transfer matrices, cross determinants, sparse corrections, 2-adic shadow.
  F  factorial integers N_s = q A_s - P s!: recurrence, residues, window
     equivalence, sign floor, crossing statistics.
  C  synthetic controls and a hybrid control; fixed-multiplier costs.
  G  near-doubling defects t_j - g_j (finite data) in bases 2, 3, 5, 7, 10.
  K  finite marked-gap counts for e (finite measurements only).
"""

import ast
import sys
from fractions import Fraction


def _ast_guard():
    with open(__file__, "rb") as handle:
        source = handle.read().decode("utf-8")
    tree = ast.parse(source)
    banned_names = ("fl" + "oat", "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            raise SystemExit("assert statement present")
        if isinstance(node, ast.Div):
            raise SystemExit("true division present")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned_names:
            raise SystemExit("non-exact literal present")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise SystemExit("non-exact constructor present")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise SystemExit("non-exact attribute present")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [alias.name for alias in node.names]
            if isinstance(node, ast.ImportFrom):
                names = [node.module]
            for name in names:
                if name not in ("ast", "sys", "fractions"):
                    raise SystemExit("unexpected import " + str(name))


_ast_guard()

OUT = []
COUNT = [0]


def check(ok, what="check"):
    if not ok:
        raise ArithmeticError("failed: " + what)
    COUNT[0] += 1


def emit(*parts):
    OUT.append(" ".join(str(p) for p in parts))


def frac_str(x):
    x = Fraction(x)
    return str(x.numerator) + "/" + str(x.denominator)


# ---------------------------------------------------------------------------
# Certified enclosure of e:  A/B < e < (A+1)/B with B = M!, A = sum_{i<=M} M!/i!
# ---------------------------------------------------------------------------

def _compose(lo, hi):
    if lo == hi:
        return lo, 1
    mid = (lo + hi) // 2
    a, c = _compose(lo, mid)
    b, d = _compose(mid + 1, hi)
    return a * b, b * c + d


MFAC = 1100
EB, _EC = _compose(1, MFAC)
EA = EB + _EC
_fact = 1
for _i in range(1, MFAC + 1):
    _fact *= _i
check(EB == _fact, "B = M!")
# tail: 0 < e - A/B < 1/(M * M!) < 1/B for M >= 2 (positive series, ratio <= 1/(M+1))
emit("ENC M =", MFAC, "bits(B) =", EB.bit_length())


def floor_be(b, t):
    x = b ** t
    lo = EA * x // EB
    hi = (EA + 1) * x // EB
    check(lo == hi, "floor(b^t e) certified")
    return lo


def lin_enclosure(m, n):
    """Return integers (lo, hi) with lo/B < m*e - n < hi/B, for integer m >= 1."""
    lo = m * EA - n * EB
    return lo, lo + m


def same_sign(lo, hi):
    return (lo > 0 and hi > 0) or (lo < 0 and hi < 0)


# ---------------------------------------------------------------------------
# P. Pade columns: Q_0 = Q_1 = 1, E_0 = 1, E_1 = 3, V_{k+1} = (4k+2) V_k + V_{k-1}
# ---------------------------------------------------------------------------

QP = [1, 1]
EP = [1, 3]
while QP[-1].bit_length() < 4400:
    k = len(QP) - 1
    QP.append((4 * k + 2) * QP[k] + QP[k - 1])
    EP.append((4 * k + 2) * EP[k] + EP[k - 1])
KMAX = len(QP) - 2
for k in range(KMAX + 1):
    sgn = 1 if k % 2 == 0 else -1
    check(QP[k] * EP[k + 1] - QP[k + 1] * EP[k] == 2 * sgn, "Pade determinant")
    check(QP[k] % 2 == 1 and QP[k] % 3 != 0 and QP[k] % 5 != 0, "Q_k unit at 2,3,5")
    if k >= 2:
        check((4 * k - 2) * QP[k - 1] < QP[k] <= (4 * k - 1) * QP[k - 1], "ratio window")
    if QP[k].bit_length() + QP[k + 1].bit_length() < EB.bit_length() - 64:
        lo, hi = lin_enclosure(QP[k], EP[k])
        check(same_sign(lo, hi) and (lo > 0) == (k % 2 == 0), "sign of eps_k")
        check(max(abs(lo), abs(hi)) * QP[k + 1] < 2 * EB, "|eps_k| < 2/Q_{k+1}")
emit("P Pade columns k <=", KMAX, ": determinant 2(-1)^k, odd, units mod 3 and 5,",
     "ratio in (4k-2,4k-1], sign (-1)^k and |eps_k| < 2/Q_{k+1}")


def balanced_index(target_sq):
    """Largest k with Q_k^2 <= target_sq (so Q_{k+1}^2 > target_sq)."""
    lo, hi = 0, KMAX
    check(QP[KMAX] ** 2 > target_sq, "Pade table large enough")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if QP[mid] * QP[mid] <= target_sq:
            lo = mid
        else:
            hi = mid - 1
    check(QP[lo] ** 2 <= target_sq < QP[lo + 1] ** 2, "balanced index")
    return lo


def pade_coords(k, q, P):
    sgn = 1 if k % 2 == 0 else -1
    al = sgn * (q * EP[k + 1] - P * QP[k + 1])
    be = sgn * (P * QP[k] - q * EP[k])
    check(al * QP[k] + be * QP[k + 1] == 2 * q, "denominator equation")
    check(al * EP[k] + be * EP[k + 1] == 2 * P, "numerator equation")
    return al, be


# ---------------------------------------------------------------------------
# Digits and literal changes
# ---------------------------------------------------------------------------

def frac_digits_e(b, n):
    F = floor_be(b, n) - 2 * b ** n
    check(0 <= F < b ** n, "fractional part")
    ds = []
    for _ in range(n):
        F, r = divmod(F, b)
        ds.append(r)
    ds.reverse()
    return [None] + ds


def changes(d):
    n = len(d) - 1
    return [i for i in range(1, n) if d[i] != d[i + 1]]


NB = {2: 4096, 3: 2560, 5: 1760, 7: 1450, 10: 1220}
DIG = {b: frac_digits_e(b, NB[b]) for b in (2, 3, 5, 7, 10)}
TS = {b: changes(DIG[b]) for b in DIG}
FLOORS = {}


def F_of(b, t):
    key = (b, t)
    if key not in FLOORS:
        FLOORS[key] = floor_be(b, t)
    return FLOORS[key]


# ---------------------------------------------------------------------------
# L. Literal changes: identities and bounds
# ---------------------------------------------------------------------------

def literal_rows(b):
    d = DIG[b]
    ts = TS[b]
    rows = []
    for j in range(len(ts) - 1):
        t, t2 = ts[j], ts[j + 1]
        if t2 + 1 > NB[b]:
            break
        g = t2 - t
        a = d[t + 1]
        a2 = d[t2 + 1]
        q = (b - 1) * b ** t
        P = (b - 1) * F_of(b, t) + a
        rows.append((t, g, a, a2, q, P))
    return rows


ROWS = {}
for b in (2, 3, 10, 5, 7):
    rows = literal_rows(b)
    ROWS[b] = rows
    d = DIG[b]
    near_fail_g1 = 0
    g1 = 0
    for idx, (t, g, a, a2, q, P) in enumerate(rows):
        # constant block t+1..t+g equals a, next digit differs
        check(all(d[i] == a for i in range(t + 1, t + g + 1)) and a2 != a, "constant block")
        # b^g P_j = (b-1) floor(b^{t_{j+1}} e) + a_j  (equivalent to the R identity)
        check(b ** g * P == (b - 1) * F_of(b, t + g) + a, "R identity in integer form")
        if idx + 1 < len(rows):
            P2 = rows[idx + 1][5]
            check(P2 == b ** g * P + a2 - a, "P_{j+1} = b^g P_j + a_{j+1} - a_j")
        check((P - (a - d[t])) % b == 0 and (a - d[t]) % b != 0, "P_j = a_j - d_t mod b, b does not divide P_j")
        lo, hi = lin_enclosure(q, P)
        check(same_sign(lo, hi), "sign of R_j certified")
        check((lo > 0) == (a2 > a), "sgn R_j = sgn(a_{j+1} - a_j)")
        mn, mx = min(abs(lo), abs(hi)), max(abs(lo), abs(hi))
        check(mn * b ** (g + 1) > EB, "|R_j| > b^(-g-1)")
        check(mx * b ** g < max(a, b - 1 - a) * EB, "|R_j| < max(a,b-1-a) b^(-g)")
        w = (b - 1 - a) if a2 > a else a  # weight w_j: |R_j| b^g in (w_j / b, w_j)
        check(w >= 1 and mn * b ** (g + 1) > w * EB and mx * b ** g < w * EB, "|R_j| b^g in (w_j/b, w_j)")
        if g >= 2:
            check(2 * mx < EB, "nearest numerator when g >= 2")
        else:
            g1 += 1
            if 2 * mn > EB:
                near_fail_g1 += 1
            else:
                check(2 * mx < EB, "nearestness decided")
        if b == 2:
            check(P % 2 == 1 and a2 - a == (1 if a == 0 else -1), "binary odd and unit correction")
            check(mx * 2 ** g < EB, "|R_j| < 2^-g")
    emit("L base", b, ": changes checked", len(rows), "; gaps g=1:", g1,
         "; numerator not nearest (all with g=1):", near_fail_g1)
    if b == 2:
        check(near_fail_g1 == 0, "binary always nearest")

# first nearestness failures in base 3 and 10, listed explicitly
for b in (3, 10):
    shown = []
    for (t, g, a, a2, q, P) in ROWS[b]:
        lo, hi = lin_enclosure(q, P)
        if g == 1 and 2 * min(abs(lo), abs(hi)) > EB:
            shown.append((t, a, a2))
        if len(shown) == 4:
            break
    emit("L base", b, ": first non-nearest literal numerators (t, a_j, a_{j+1}):", shown)

# ---------------------------------------------------------------------------
# S. Run-distance sandwich for every start n whose run ends inside the range
# ---------------------------------------------------------------------------

for b in (2, 3, 10):
    d = DIG[b]
    N = NB[b]
    count = 0
    blockmin_ok = 0
    H = [0] * (N + 2)
    # H[n] = length of the constant run starting at position n+1
    H[N - 1] = 1
    for n in range(N - 2, -1, -1):
        H[n] = H[n + 1] + 1 if d[n + 1] == d[n + 2] else 1
    for n in range(0, N - 1):
        if n + H[n] + 1 > N:
            continue
        m = (b - 1) * b ** n
        lo = m * EA
        hi = lo + m
        r_lo = (lo + EB // 2) // EB
        r_hi = (hi + EB // 2) // EB
        check(r_lo == r_hi, "nearest integer certified")
        dl = abs(lo - r_lo * EB)
        dh = abs(hi - r_lo * EB)
        fmin, fmax = min(dl, dh), max(dl, dh)
        if (lo - r_lo * EB) * (hi - r_lo * EB) < 0:
            raise ArithmeticError("distance enclosure straddles zero")
        check(fmin * b ** (H[n] + 1) > EB, "f_n > b^(-H-1)")
        check(fmax * b ** H[n] < (b - 1) * EB, "f_n < (b-1) b^(-H)")
        count += 1
    for (t, g, a, a2, q, P) in ROWS[b]:
        if t + g + 2 > N:
            break
        # block minimum of b^n f_n over t <= n < t+g lies in (b^(t-g-1), (b-1) b^(t-g))
        best = None
        for n in range(t, t + g):
            m = (b - 1) * b ** n
            lo = m * EA
            r = (lo + EB // 2) // EB
            dist = min(abs(lo - r * EB), abs(lo + m - r * EB))
            val = (b ** n) * dist
            if best is None or val < best:
                best = val
        check(best * b ** (g + 1) > EB * b ** t, "block min lower bound")
        lo, hi = lin_enclosure(q, P)
        check(max(abs(lo), abs(hi)) * b ** g < (b - 1) * EB, "value at t_j below (b-1) b^(t-g)")
        blockmin_ok += 1
    emit("S base", b, ": sandwich at", count, "starts; block minima at", blockmin_ok, "changes")

# T(N) conventions on binary data: T(t_m) = m - 1 and T(N) = m on (t_m, t_{m+1}]
ts2 = TS[2]
for m in range(1, 200):
    tm, tm1 = ts2[m - 1], ts2[m]
    check(sum(1 for t in ts2 if t < tm) == m - 1, "T(t_m) = m-1")
    for N in (tm + 1, tm1):
        check(sum(1 for t in ts2 if t < N) == m, "T(N) = m between changes")
emit("T endpoint conventions verified for m < 200 (binary)")

# ---------------------------------------------------------------------------
# V. Averaging lemma, exhaustive for small m
# ---------------------------------------------------------------------------

def ceil_div(a, b):
    return -((-a) // b)


def pair_count(S, M):
    good = [i for i in range(len(S) - 1) if S[i + 1] - S[i] <= M]
    # maximum set of pairwise nonconsecutive good indices, greedy left to right
    chosen = 0
    last = -2
    for i in good:
        if i > last + 1:
            chosen += 1
            last = i
    return chosen, len(good)


def cluster_count(S, k, span):
    groups = [S[i * k:(i + 1) * k] for i in range(len(S) // k)]
    return sum(1 for grp in groups if grp[-1] - grp[0] <= span)


cases = 0
for m in range(1, 15):
    for mask in range(1, 1 << m):
        S = [i + 1 for i in range(m) if mask >> i & 1]
        K = len(S)
        for (rn, rd) in ((1, 2), (1, 3), (1, 4), (2, 5)):
            if K * rd < rn * m:
                continue
            M = ceil_div(4 * rd, rn)
            pairs, good = pair_count(S, M)
            bound_good = K - 1 - (m - 1) // (M + 1)
            check(good >= bound_good, "good consecutive pairs")
            check(pairs >= ceil_div(max(bound_good, 0), 2), "disjoint pairs")
            check(8 * pairs * rd > 3 * rn * m - 4 * rd, "pairs > 3 rho m/8 - 1/2")
            for kk in (2, 3):
                span = ceil_div(2 * kk * rd, rn)
                cl = cluster_count(S, kk, span)
                check(cl >= K // kk - (m - 1) // (span + 1), "k-clusters")
            cases += 1
emit("V averaging lemma: exhaustive cases", cases, "(m <= 14, rho in {1/2,1/3,1/4,2/5}, k in {2,3})")

# ---------------------------------------------------------------------------
# D. Pade coordinates at the balanced index
# ---------------------------------------------------------------------------

half_rigid = {}
for b in (2, 3, 10):
    nrow = 0
    small_delta = 0
    max_d_small = None
    min_ratio_num, min_ratio_den = None, None
    for (t, g, a, a2, q, P) in ROWS[b]:
        k = balanced_index(b ** (t + g))
        al, be = pade_coords(k, q, P)
        if b == 2:
            check(al % 2 == 1 and be % 2 == 1, "binary coordinates odd")
        check(al % 2 == be % 2 and al != 0, "equal parity, alpha nonzero")
        if QP[k] > 1:
            check(be != 0, "no coincidence with a Pade fraction (gcd(Q_k, 30) = 1)")
        s2 = (b - 1) ** 2 * b ** (t - g) if t >= g else None
        if t >= g:
            check(be * be < 9 * s2, "beta^2 < 9 (b-1)^2 b^(t-g)")
            check(al * al < (4 * k + 4) ** 2 * s2, "alpha^2 < (4k+4)^2 (b-1)^2 b^(t-g)")
            if 4 * k + 6 > 2 * b * (b - 1):
                check(al * al * b * b * (4 * k + 6) ** 2 > (4 * k + 6 - 2 * b * (b - 1)) ** 2 * b ** (t - g),
                      "alpha^2 > (1/b - 2(b-1)/(4k+6))^2 b^(t-g)")
        else:
            gg = b ** (g - t)
            check(be * be * gg < 9 * (b - 1) ** 2, "beta bound, t < g")
            check(al * al * gg < (4 * k + 4) ** 2 * (b - 1) ** 2, "alpha bound, t < g")
        lo, hi = lin_enclosure(q, P)
        Cmax = q * max(abs(lo), abs(hi))  # C(q) < Cmax / B
        for kk in range(max(0, k - 3), min(KMAX - 1, k + 3) + 1):
            a3, b3 = pade_coords(kk, q, P)
            check(7 * max(a3 * a3, b3 * b3) * EB > 6 * Cmax, "basis-independent floor 7 max^2 > 6 C")
        # half-integer remainder Delta_k = 4 q R - 2 (-1)^k alpha beta, enclosed in units 1/B
        sgn = 1 if k % 2 == 0 else -1
        D_lo = 4 * q * lo - 2 * sgn * al * be * EB
        D_hi = 4 * q * hi - 2 * sgn * al * be * EB
        if max(abs(D_lo), abs(D_hi)) < EB:
            small_delta += 1
            dd = t - g
            if max_d_small is None or dd > max_d_small:
                max_d_small = dd
        nrow += 1
    half_rigid[b] = (small_delta, max_d_small)
    emit("D base", b, ": coordinates at", nrow, "changes; |Delta_k| < 1 at", small_delta,
         "changes, largest t-g among them", max_d_small)

# Size of the first coordinate against the defect t - g (binary, t >= 64):
# bit_length(alpha^2) - (t - g) is bounded below by the proved lower bound.
lows = []
for (t, g, a, a2, q, P) in ROWS[2]:
    if t < 64:
        continue
    k = balanced_index(2 ** (t + g))
    al, be = pade_coords(k, q, P)
    lows.append((al * al).bit_length() - (t - g))
emit("D binary, t >= 64: bit_length(alpha^2) - (t-g) ranges over", min(lows), "..", max(lows),
     "; changes", len(lows))
check(min(lows) >= -2, "alpha^2 >= 2^(t-g-3)")

# ---------------------------------------------------------------------------
# X. Transfer matrices, cross determinants, sparse corrections, shadow
# ---------------------------------------------------------------------------

def step_matrix(i):
    return ((0, 1), (1, 4 * i + 2))


def matmul(X, Y):
    return ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]),
            (X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]))


def transfer(k, k2):
    T = ((1, 0), (0, 1))
    for i in range(k + 1, k2 + 1):
        T = matmul(step_matrix(i), T)
    return T


shadow_window = {}
for b in (2, 3, 10):
    rows = ROWS[b]
    tested = 0
    window = 0
    for r in (1, 2, 3, 4):
        for j in range(0, min(len(rows) - r, 260)):
            t, g, a, a2, q, P = rows[j]
            t2, g2, a_2, a2_2, q2, P2 = rows[j + r]
            u, v = t, t2
            c = P2 - b ** (v - u) * P
            # sparse form: sum_{s<r} (a_{j+s+1} - a_{j+s}) b^(v - t_{j+s+1})
            sp = 0
            for s in range(r):
                ts_ = rows[j + s + 1][0]
                sp += (rows[j + s + 1][2] - rows[j + s][2]) * b ** (v - ts_)
            check(c == sp, "sparse correction formula")
            if b == 2:
                check(c % 2 == 1, "binary correction odd")
            # c = b^(v-u) R_j - R_{j+r}: certified via enclosures
            lo1, hi1 = lin_enclosure(q, P)
            lo2, hi2 = lin_enclosure(q2, P2)
            check(b ** (v - u) * lo1 - hi2 < c * EB < b ** (v - u) * hi1 - lo2, "c = b^(v-u) R_j - R_{j+r}")
            k = balanced_index(b ** (u + g))
            k2 = balanced_index(b ** (v + g2))
            check(k2 >= k, "k' >= k")
            al, be = pade_coords(k, q, P)
            al2, be2 = pade_coords(k2, q2, P2)
            sg = 1 if k % 2 == 0 else -1
            all_ = b ** (v - u) * al - sg * c * QP[k + 1]
            bel_ = b ** (v - u) * be + sg * c * QP[k]
            check(all_ * QP[k] + bel_ * QP[k + 1] == 2 * q2, "second point, first basis (den)")
            check(all_ * EP[k] + bel_ * EP[k + 1] == 2 * P2, "second point, first basis (num)")
            check(al * bel_ - all_ * be == 2 * sg * q * c, "cross determinant 2(-1)^k q_j c")
            check(P2 * q - P * q2 == q * c, "P_{j+r} q_j - P_j q_{j+r} = q_j c")
            T = transfer(k, k2)
            check(T[0][0] * T[1][1] - T[0][1] * T[1][0] == (1 if (k2 - k) % 2 == 0 else -1), "det T")
            check(T[0][0] * QP[k] + T[0][1] * QP[k + 1] == QP[k2] and
                  T[1][0] * QP[k] + T[1][1] * QP[k + 1] == QP[k2 + 1], "T maps Q columns")
            check(T[0][0] * EP[k] + T[0][1] * EP[k + 1] == EP[k2] and
                  T[1][0] * EP[k] + T[1][1] * EP[k + 1] == EP[k2 + 1], "T maps E columns")
            check(al2 * T[0][0] + be2 * T[1][0] == all_ and al2 * T[0][1] + be2 * T[1][1] == bel_,
                  "(alpha', beta') T = coordinates in the first basis")
            sg2 = 1 if k2 % 2 == 0 else -1
            mod = b ** (v - u)
            check((be2 - sg2 * c * QP[k2]) % mod == 0, "shadow: beta' = (-1)^k' c Q_k' mod b^(v-u)")
            check((al2 + sg2 * c * QP[k2 + 1]) % mod == 0, "shadow: alpha' = -(-1)^k' c Q_{k'+1} mod b^(v-u)")
            if mod > 2 * abs(be2):
                res = (sg2 * c * QP[k2]) % mod
                if res > mod // 2:
                    res -= mod
                check(res == be2, "beta' is the centered residue")
                window += 1
            tested += 1
    shadow_window[b] = window
    emit("X base", b, ": pairs tested", tested, "(r <= 4); pairs where b^(v-u) > 2|beta'|:", window)

# ---------------------------------------------------------------------------
# F. Factorial integers N_s = q A_s - P s!
# ---------------------------------------------------------------------------

SMAX = 420
FACT = [1]
AS = [1]
for s in range(1, SMAX + 1):
    FACT.append(FACT[-1] * s)
    AS.append(s * AS[-1] + 1)
TAU = []
for s in range(SMAX + 1):
    lo = FACT[s] * EA - AS[s] * EB
    TAU.append((lo, lo + FACT[s]))  # tau_s in (lo/B, hi/B)
for s in range(1, SMAX + 1):
    lo, hi = TAU[s]
    check(lo * (s + 1) > EB and hi * s < EB, "1/(s+1) < tau_s < 1/s")

f_rows = 0
neg_floor = 0
cross_small = 0
win_checks = 0
for (t, g, a, a2, q, P) in ROWS[2][:220]:
    N = [q * AS[s] - P * FACT[s] for s in range(SMAX + 1)]
    check(N[0] == q - P, "N_0")
    for s in range(SMAX):
        check(N[s + 1] == (s + 1) * N[s] + q, "N_{s+1} = (s+1) N_s + q")
    for s in (1, 2, 5, 17, 60, 200, SMAX):
        check((N[s] - q * AS[s]) % FACT[s] == 0, "N_s = q A_s mod s!")
    sigma = 1 if a2 > a else -1
    if sigma < 0:
        for s in range(1, SMAX + 1):
            check(abs(N[s]) * (s + 1) > q, "negative orientation: |N_s| > q/(s+1)")
        neg_floor += 1
    else:
        for s in range(1, SMAX):
            if N[s] < 0 < N[s + 1]:
                check(abs(N[s]) * (s + 1) < q, "crossing: |N_s| < q/(s+1)")
                if abs(N[s]) * (s + 1) * 8 < q:
                    cross_small += 1
    # window equivalence: integers n = q A_s mod s! with (n + q tau_s)/s! in the band of R_j
    for s in (3, 30, 150, SMAX):
        # band for R_j (binary): sigma * (2^(-g-1), 2^(-g)); outer window for n using tau enclosure
        tl, th = TAU[s]
        if sigma > 0:
            nlo = Fraction(FACT[s], 2 ** (g + 1)) - Fraction(q * th, EB)
            nhi = Fraction(FACT[s], 2 ** g) - Fraction(q * tl, EB)
        else:
            nlo = -Fraction(FACT[s], 2 ** g) - Fraction(q * th, EB)
            nhi = -Fraction(FACT[s], 2 ** (g + 1)) - Fraction(q * tl, EB)
        res = (q * AS[s]) % FACT[s]
        # smallest n >= nlo with n = res mod s!
        base = (nlo.__ceil__() - res) // FACT[s]
        cand = []
        for z in (base - 1, base, base + 1, base + 2):
            n = res + z * FACT[s]
            if nlo < n < nhi:
                cand.append(n)
        check(cand == [N[s]], "factorial window has exactly one admissible integer, N_s(P_j)")
        win_checks += 1
    f_rows += 1
emit("F factorial integers: changes", f_rows, "; negative-orientation floors", neg_floor,
     "; crossings with |N_s| < q/(8(s+1)):", cross_small, "; window equivalences", win_checks)

# ---------------------------------------------------------------------------
# C. Synthetic controls (binary)
# ---------------------------------------------------------------------------

def stream_geometric(num, den, n, prefix=None):
    """Alternating runs with t_{j+1} = t_j + max(1, ceil(num t_j / den))."""
    if prefix is None:
        d = [None, 1]
    else:
        d = list(prefix)
    t = len(d) - 1
    a = 1 - d[-1]
    while len(d) <= n + 1:
        g = max(1, ceil_div(num * t, den))
        d += [a] * g
        t += g
        a = 1 - a
    return d[:n + 2]


def stream_long_short(num, den, n):
    d = [None, 1]
    t = 1
    a = 0
    long_turn = True
    while len(d) <= n + 1:
        g = max(1, ceil_div(num * t, den)) if long_turn else 1
        d += [a] * g
        t += g
        a = 1 - a
        long_turn = not long_turn
    return d[:n + 2]


def stream_kempner(A, K, n):
    d = [None] + [0] * (n + 1)
    i = 0
    while A * 2 ** i + K <= n + 1:
        d[A * 2 ** i + K] = 1
        i += 1
    return d


def stream_sparse_long(K, n):
    """Alternating unit gaps, except a run of length t - K at changes with index a power of 2."""
    d = [None, 1]
    t = 1
    a = 0
    j = 1
    while len(d) <= n + 1:
        if j & (j - 1) == 0 and t > 2 * K:
            g = t - K
        else:
            g = 1
        d += [a] * g
        t += g
        a = 1 - a
        j += 1
    return d[:n + 2]


def stream_value(d, n):
    v = 0
    for i in range(1, n + 1):
        v = 2 * v + d[i]
    return v  # truncated value v / 2^n, true value in (v/2^n, (v+1)/2^n)


def cf_max(v, n, bits):
    p, q = v, 2 ** n
    q0, q1 = 0, 1
    mx = 0
    cnt = 0
    while q:
        a_ = p // q
        p, q = q, p - a_ * q
        q0, q1 = q1, a_ * q1 + q0
        if q1.bit_length() > bits:
            break
        if cnt > 0:
            mx = max(mx, a_)
        cnt += 1
    return cnt, mx


def fixed_cost_min(v, n, nmax, n0, s):
    """min over n0 <= m <= nmax of floor(s 2^m ||s 2^m x||), x in (v/2^n,(v+1)/2^n)."""
    best = None
    for m in range(n0, nmax + 1):
        num = s * v * 2 ** m  # s 2^m x in (num, num + s 2^m) / 2^n
        den = 2 ** n
        lo_r = (2 * num + den) // (2 * den)
        hi_r = (2 * (num + s * 2 ** m) + den) // (2 * den)
        check(lo_r == hi_r, "control rounding certified")
        check((num - lo_r * den) * (num + s * 2 ** m - lo_r * den) > 0, "control distance certified")
        dist = min(abs(num - lo_r * den), abs(num + s * 2 ** m - lo_r * den))
        val = s * 2 ** m * dist // den
        if best is None or val < best:
            best = val
    return best


NC = 3000
controls = [
    ("S1(1/2)", stream_geometric(1, 2, NC)),
    ("S1(3/4)", stream_geometric(3, 4, NC)),
    ("S2 long/short(1/2)", stream_long_short(1, 2, NC)),
    ("S3 2^-8 sum 16^-2^k", stream_kempner(4, 8, NC)),
    ("S4 sparse super-long", stream_sparse_long(8, NC)),
]
for name, d in controls:
    ts = changes(d)
    v = stream_value(d, NC)
    rows = []
    for j in range(len(ts) - 1):
        t, t2 = ts[j], ts[j + 1]
        if t2 + 1 > NC:
            break
        g = t2 - t
        a = d[t + 1]
        a2 = d[t2 + 1]
        Ft = v >> (NC - t)
        P = Ft + a
        Ft2 = v >> (NC - t2)
        check(2 ** g * P == Ft2 + a, "control: R identity (integer form)")
        check(P % 2 == 1 and a2 - a == (1 if a == 0 else -1), "control: odd numerator, unit correction")
        rows.append((t, g))
    for j in range(len(rows) - 1):
        check(rows[j][0] + rows[j][1] == rows[j + 1][0], "control: consecutive changes")
    ratio_ok = all(rows[j + 1][0] <= 3 * rows[j][0] for j in range(len(rows) - 1) if rows[j][0] >= 8)
    late = [r for r in rows if r[0] >= 64]
    mk_half = sum(1 for r in late if 2 * r[1] >= r[0])
    mk_quarter = sum(1 for r in late if 4 * r[1] >= r[0])
    adj = sum(1 for j in range(len(late) - 1) if 4 * late[j][1] >= late[j][0] and 4 * late[j + 1][1] >= late[j + 1][0])
    maxgt = max(Fraction(r[1], r[0]) for r in late) if late else Fraction(0)
    defect = min(r[0] - r[1] for r in late) if late else None
    cnt, mx = cf_max(v, NC, NC // 2 - 16)
    costs = [fixed_cost_min(v, NC, 1200, 200, s).bit_length() for s in (1, 3, 5, 7, 9, 11, 13, 15)]
    emit("C", name, ": changes below", NC, "=", len(ts), "; ratio <= 3:", ratio_ok,
         "; late changes", len(late), "; marked g>=t/2:", mk_half, "; g>=t/4:", mk_quarter,
         "; adjacent g>=t/4 pairs:", adj)
    emit("C", name, ": max g/t (t>=64) =", frac_str(maxgt), "; min t-g =", defect,
         "; CF partial quotients", cnt, "max", mx,
         "; bit lengths of min floor C(s 2^n), 200<=n<=1200, s odd<=15:", costs)
    if name.startswith("S1") or name.startswith("S2"):
        check(ratio_ok and len(ts) < 64, "logarithmic number of changes")
    if name.startswith("S2"):
        check(adj == 0 and 3 * mk_quarter >= len(late) - 2, "no adjacent marked pair, positive marked share")

# period-(M+1) controls: one gap ceil(t/2), then M unit gaps; marked changes are exactly
# every (M+1)-th change, so pairs at change-index distance <= M never both carry marks.
for Mp in (1, 2, 3, 5):
    d = [None, 1]
    t = 1
    a = 0
    turn = 0
    while len(d) <= NC + 1:
        g = max(1, ceil_div(t, 2)) if turn == 0 else 1
        d += [a] * g
        t += g
        a = 1 - a
        turn = (turn + 1) % (Mp + 1)
    d = d[:NC + 2]
    ts = changes(d)
    gaps = [(ts[j], ts[j + 1] - ts[j]) for j in range(len(ts) - 1)]
    marked = [j for j, (tt, gg) in enumerate(gaps) if tt >= 64 and 4 * gg >= tt]
    check(all(marked[i + 1] - marked[i] == Mp + 1 for i in range(len(marked) - 1)), "period-(M+1) marks")
    check(len(marked) >= 3, "marks present")
    emit("C period", Mp + 1, "control: changes below", NC, "=", len(ts),
         "; late marked changes", len(marked), "; consecutive marks at index distance", Mp + 1)

# Kempner-type numbers sum u^(-2^k) (External input: bounded partial quotients); finite data
for (Ak, lab) in ((1, "u=2"), (4, "u=16")):
    dk = stream_kempner(Ak, 0, NC)
    cnt, mx = cf_max(stream_value(dk, NC), NC, NC // 2 - 16)
    emit("C Kempner", lab, ": partial quotients", cnt, "max", mx)
    check(mx <= 2 ** Ak + 4, "bounded partial quotients in range")

# e itself: fixed-multiplier costs on the same range (finite measurement)
ve = F_of(2, NC) - 2 * 2 ** NC
coste = [fixed_cost_min(ve, NC, 1200, 200, s).bit_length() for s in (1, 3, 5, 7, 9, 11, 13, 15)]
emit("C e : bit lengths of min floor C(s 2^n), 200<=n<=1200, s odd<=15:", coste)

# hybrid control: e's first 400 bits, then geometric runs (lambda = 1/2)
dh = stream_geometric(1, 2, NC, prefix=DIG[2][:401])
check(dh[:401] == DIG[2][:401], "hybrid prefix")
vh = stream_value(dh, NC)
tsh = changes(dh)
first_fail = None
last_ok = None
for j in range(len(tsh) - 1):
    t, t2 = tsh[j], tsh[j + 1]
    if t2 + 1 > NC or t > 1400:
        break
    g = t2 - t
    a = dh[t + 1]
    P = 2 * 2 ** t + (vh >> (NC - t)) + a  # hybrid has integer part 2, like e
    q = 2 ** t
    k = balanced_index(2 ** (t + g))
    al, be = pade_coords(k, q, P)
    inbox = be * be < 9 * 2 ** (t - g) and al * al < (4 * k + 4) ** 2 * 2 ** (t - g) if t >= g else True
    if inbox:
        last_ok = (t, g)
    elif first_fail is None:
        first_fail = (t, g, k)
emit("C hybrid (e bits 1..400 then runs): last change inside the e-Pade box", last_ok,
     "; first change outside (t, g, k):", first_fail)
check(first_fail is not None and first_fail[0] + first_fail[1] >= 380, "hybrid fails only after the prefix")

# ---------------------------------------------------------------------------
# G. Near-doubling defects t_j - g_j (finite data)
# ---------------------------------------------------------------------------

for b in (2, 3, 5, 7, 10):
    rows = [r for r in ROWS[b] if r[0] >= 32]
    dmin = min(r[0] - r[1] for r in rows)
    small = sum(1 for r in rows if r[0] - r[1] <= 16)
    emit("G base", b, ": changes with t >= 32:", len(rows), "; min t-g =", dmin, "; with t-g <= 16:", small)

# ---------------------------------------------------------------------------
# K. Finite marked-gap counts for binary e (finite measurement only)
# ---------------------------------------------------------------------------

late = [(t, g) for (t, g, a, a2, q, P) in ROWS[2] if t >= 16]
for (ln, ld) in ((1, 16), (1, 8), (1, 4), (1, 2)):
    cnt = sum(1 for (t, g) in late if ld * g >= ln * t)
    emit("K binary e, t >= 16:", len(late), "changes; g >= (" + str(ln) + "/" + str(ld) + ") t at", cnt)
mx = max(Fraction(g, t) for (t, g) in late if t >= 64)
emit("K binary e: max g/t over t >= 64 is", frac_str(mx), "; changes below 4096:", len(TS[2]))

emit("TOTAL exact checks", COUNT[0])
sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("ascii"))
sys.stdout.buffer.flush()
