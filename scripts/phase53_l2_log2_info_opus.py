#!/usr/bin/env python3
"""Phase 53 . Lane W1-L2 . ln 2 = S + R: information, Renyi, bias and two-digit-tail
thresholds, and alternative finite decompositions (Route B).

Companion verifier for notes/phase53/w1-l2-log2-info-opus.md.

Exact arithmetic only: Python int and fractions.Fraction.  The source contains no
float literal, no float() call, no true-division operator and no assert statement
(Section H audits this file's own AST).  Every check raises SystemExit on failure,
so stdout is byte-identical under python -I -B and python -I -B -O.  Output is
ASCII with LF line endings.  Every digit statistic printed here is a finite
measurement of a finite prefix; none is a statement about an infinite expansion.

Notation.  S = alpha_{2,3} = sum_j 1/(3^j 2^(3^j)), R = ln 2 - S, X = ln 2,
S_p = alpha_{2,p} = sum_j 1/(p^j 2^(p^j)).  Base 4, greedy digits; position i >= 1.
For a target digit set A, V_L(A) = A^L u (A^L - 1) inside Z/4^L.

Sections
  A  certified enclosures and base-4 digits of ln 2, S_3, S_5, S_7, R
  B  word-capacity (min-entropy) bound: |V_L(A)| for every A with |A| in {2,3},
     the pigeonhole inequality n_v <= sum_{u in V_L(A)-v} N_u on avoiders, the
     zero-filling code R_0 = sum [s_i = 0] 4^-i (h_inf = log(4/3) exactly)
  C  exact bias thresholds: lumped carry-difference chains for every (A, e),
     lumpability, uniqueness of the stationary law, synchronizing words, brute-force
     agreement on short blocks, the e = 0 injection lemma (exhaustive), and an
     explicit DP-optimal remainder on a prefix of the actual S for every (A, e)
  D  two-digit tails: digit-set transducers S + e_1 = X + Z for all six pairs,
     window criteria C1'(A) at L = 1, 2 on cleared Stoneham windows of ln 2
  E  Taylor-subsum search: positive subsums with the exact head through n = 40
     whose sum with S has base-4 digits in {a,b} (all six pairs), and a zero-free
     sum for the three-ray split S_3 + S_5 + S_7 + R_357; thickness ratios
  F  shared Stoneham windows of S_3 and S_5: exact clock identities, joint tables,
     the square-root barrier N^2 <= 4 Q, and the joint clock period 2Q/15
  G  k-summand carry overlap counts
  H  self-audit of this file's AST
"""

import ast
import sys
from fractions import Fraction

CHECKS = [0]


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise SystemExit("CHECK FAILED: " + msg)


def out(line):
    sys.stdout.buffer.write((line + "\n").encode("ascii"))


def frac_inv(fr):
    """1/fr for a nonzero Fraction, without the true-division operator."""
    return Fraction(fr.denominator, fr.numerator)


def floor_log2_ratio(num, den):
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
    else:
        if (num << (-k)) < den:
            k -= 1
    return k


def plogp_product(counts):
    r = 1
    for c in counts:
        if c > 1:
            r *= c ** c
    return r


# ---------------------------------------------------------------------------
# A. Enclosures and certified digits
# ---------------------------------------------------------------------------

def ln2_interval(P):
    """Integers lo <= 2^P ln 2 <= hi, via ln 2 = sum 2/((2k+1) 3^(2k+1))."""
    g = 32
    Q = P + g
    x = (1 << (Q + 1)) // 3
    s = 0
    k = 0
    while x:
        s += x // (2 * k + 1)
        x //= 9
        k += 1
    return s >> g, ((s + 2 * k + 2) >> g) + 1


def stoneham_interval(p, P):
    """Integers lo <= 2^P alpha_{2,p} <= hi."""
    s = 0
    k = 1
    cnt = 0
    while p ** k <= P:
        s += (1 << (P - p ** k)) // (p ** k)
        cnt += 1
        k += 1
    return s, s + cnt + 1


HEX4 = str.maketrans({format(h, "x"): str(h // 4) + str(h % 4) for h in range(16)})


def int_to_digits4(a, D):
    s = format(a, "x").zfill(D // 2).translate(HEX4)
    check(len(s) == D, "digit string length")
    return s


def digits4(lo, hi, P, D):
    check(P >= 2 * D and D % 2 == 0, "precision for digit extraction")
    check(0 <= lo <= hi < (1 << P), "enclosure inside [0,1)")
    a = lo >> (P - 2 * D)
    b = hi >> (P - 2 * D)
    check(a == b, "digit certification (no carry ambiguity)")
    return int_to_digits4(a, D)


def digits_to_int(dig):
    v = 0
    for d in dig:
        v = 4 * v + d
    return v


D_MAX = 29600
PB = 2 * D_MAX + 96
L2_LO, L2_HI = ln2_interval(PB)
A3_LO, A3_HI = stoneham_interval(3, PB)
A5_LO, A5_HI = stoneham_interval(5, PB)
A7_LO, A7_HI = stoneham_interval(7, PB)
R_LO, R_HI = L2_LO - A3_HI, L2_HI - A3_LO
X_DIG = digits4(L2_LO, L2_HI, PB, D_MAX)
S_DIG = digits4(A3_LO, A3_HI, PB, D_MAX)
S5_DIG = digits4(A5_LO, A5_HI, PB, D_MAX)
S7_DIG = digits4(A7_LO, A7_HI, PB, D_MAX)
R_DIG = digits4(R_LO, R_HI, PB, D_MAX)
check(R_DIG[:20] == "22122321031012201221", "R prefix matches Phase 50-52 certificate")
check(S_DIG[:20] == "00222320320320331220", "S prefix matches Phase 50-52 certificate")
XI = [int(ch) for ch in X_DIG]
SI = [int(ch) for ch in S_DIG]
S5I = [int(ch) for ch in S5_DIG]
RI = [int(ch) for ch in R_DIG]
out("A. enclosures: %d bits; certified base-4 digits of ln 2, S_3, S_5, S_7, R: %d each"
    % (PB, D_MAX))
out("   ln 2 = 0.%s..._4   S_3 = 0.%s..._4" % (X_DIG[:20], S_DIG[:20]))
out("   S_5  = 0.%s..._4   S_7 = 0.%s..._4" % (S5_DIG[:20], S7_DIG[:20]))
cnt_x = [XI.count(d) for d in range(4)]
out("   digit counts of ln 2 on positions 1..%d: %s (finite measurement)" % (D_MAX, cnt_x))


def wd(s, L):
    return [(s >> (2 * (L - 1 - i))) & 3 for i in range(L)]


def word(dig, k, L):
    v = 0
    for i in range(L):
        v = 4 * v + dig[k + i]
    return v


def words_over(A, L):
    return set(s for s in range(4 ** L) if all(d in A for d in wd(s, L)))


def V_set(A, L):
    Qd = 4 ** L
    W = words_over(A, L)
    return W | set((s - 1) % Qd for s in W)


# ---------------------------------------------------------------------------
# B. Word capacity bound
# ---------------------------------------------------------------------------
out("B. word capacity: in any joint law with S-words uniform and X-words in A^L,")
out("   every R-word v has mass <= |V_L(A)| 4^-L; |V_L(A)| for |A| = 3 and |A| = 2:")
TRIPLES = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
for A in TRIPLES + PAIRS:
    sizes = []
    for L in range(1, 8):
        n = len(V_set(A, L))
        sizes.append(n)
        if A in ((1, 2, 3), (0, 1, 2)):
            check(n == 4 * 3 ** (L - 1), "|V_L| = 4*3^(L-1) for %s" % (A,))
        elif len(A) == 3:
            check(2 * n == 3 ** (L + 1) - 1, "|V_L| = (3^(L+1)-1)/2 for %s" % (A,))
        elif A[1] - A[0] == 1:
            check(2 * n == 3 * 2 ** L, "|V_L| = 3*2^(L-1) for adjacent %s" % (A,))
        elif A == (0, 3):
            check(n == 2 ** (L + 1) - 1, "|V_L| = 2^(L+1)-1 for (0,3)")
        else:
            check(n == 2 ** (L + 1), "|V_L| = 2^(L+1) for gap-2 %s" % (A,))
        check(n <= 2 * len(A) ** L, "|V_L| <= 2 |A|^L")
    prot = [4 ** L - sizes[L - 1] for L in range(1, 8)]
    out("   A=%s  |V_L| L=1..7: %s  protected residues: %s" % (A, sizes, prot))

# avoiders on the actual S
R0 = [1 if s == 0 else 0 for s in SI]                     # zero-filling code
X0 = [s + r for s, r in zip(SI, R0)]
check(all(1 <= x <= 3 for x in X0), "zero-filling code: X_0 digits in {1,2,3}, no carries")
check(all(s + r <= 3 for s, r in zip(SI, R0)), "zero-filling code is carry-free")
n0 = R0.count(1)
out("   zero-filling code R_0 = sum [s_i=0] 4^-i: X_0 = S + R_0 has digits in {1,2,3} at all %d"
    % D_MAX)
out("   positions (carry-free); R_0 digit 1 occurs %d times (finite measurement)" % n0)
# exact Renyi data of Bernoulli(3/4, 1/4): max word mass (3/4)^L, collision (5/8)^L
check(Fraction(3, 4) * Fraction(3, 4) + Fraction(1, 4) * Fraction(1, 4) == Fraction(5, 8),
      "collision of Bernoulli(3/4,1/4) is 5/8")
check(Fraction(8, 5) > Fraction(4, 3), "h_2 = log(8/5) > log(4/3) for R_0")
out("   R_0 limit law Bernoulli(3/4,1/4): h_inf = log(4/3) exactly, h_2 = log(8/5), h_1 = H(1/4);")
out("   min-entropy endpoint is attained; Renyi-2 and Shannon rates of R_0 exceed log(4/3)")


def capacity_check(sdig, rdig, xdig, A, L, starts):
    """n_v <= #{n: u_n in V_L(A) - v} whenever X-words lie in A^L on the window."""
    Qd = 4 ** L
    VA = V_set(A, L)
    Nu = [0] * Qd
    nv = {}
    for k in starts:
        u = word(sdig, k, L)
        v = word(rdig, k, L)
        Nu[u] += 1
        nv[v] = nv.get(v, 0) + 1
        check((u + v) % Qd in VA, "no protected shift on an avoider window")
    worst = None
    for v, c in nv.items():
        cap = sum(Nu[(t - v) % Qd] for t in VA)
        check(c <= cap, "capacity inequality n_v <= cap_v")
        q = Fraction(c, cap)
        if worst is None or q > worst:
            worst = q
    return worst


def int_digits_of(val, D):
    """Base-4 digit list (length D) of an integer 0 <= val < 4^D."""
    return [int(ch) for ch in int_to_digits4(val, D)]


def sub_remainder(xd, sd):
    """Digits of the finite remainder (X_D - S_D) mod 4^D (D even)."""
    D = len(xd)
    check(D % 2 == 0, "even prefix length")
    return int_digits_of((digits_to_int(xd) - digits_to_int(sd)) % (4 ** D), D)


DB = 6000
starts_B = range(0, DB - 8)
w0 = capacity_check(SI[:DB], R0[:DB], X0[:DB], (1, 2, 3), 3, starts_B)
out("   capacity inequality verified for R_0 at L = 3 on %d shifts; max n_v/cap_v = %d/%d"
    % (len(starts_B), w0.numerator, w0.denominator))
# rational avoiders 2/5 = 0.(12)_4 and 3/7 = 0.(123)_4 with their exact remainders
for name, period in (("2/5", [1, 2]), ("3/7", [1, 2, 3])):
    xd = [period[i % len(period)] for i in range(DB)]
    rd = sub_remainder(xd, SI[:DB])
    for L in (2, 3, 4):
        w = capacity_check(SI[:DB], rd, xd, (1, 2, 3), L, range(0, DB - 40))
    out("   capacity inequality verified for y = %s at L = 2, 3, 4 (last max ratio %d/%d)"
        % (name, w.numerator, w.denominator))

# ---------------------------------------------------------------------------
# C. Exact bias thresholds
# ---------------------------------------------------------------------------


def dp_step(F, s, A, e):
    """F[c]: min cost so far given carry c INTO this position (from the right).
    Returns G[co]: min cost after this position given carry co OUT of it."""
    G = [None, None]
    for c in (0, 1):
        if F[c] is None:
            continue
        for r in range(4):
            t = s + r + c
            if t % 4 not in A:
                continue
            co = 1 if t >= 4 else 0
            v = F[c] + (0 if r == e else 1)
            if G[co] is None or v < G[co]:
                G[co] = v
    return G


def normalize(G):
    m = min(g for g in G if g is not None)
    return tuple(None if g is None else g - m for g in G), m


KCAP = 4


def make_cap(c1, c0):
    def cap(st):
        a, b = st
        if b is None:
            return ("B1",) if c1 else ("N1",)
        if a is None:
            return ("B0",) if c0 else ("N0",)
        if c1 and b - a > KCAP:
            return ("B1",)
        if c0 and a - b > KCAP:
            return ("B0",)
        return (b - a,)
    return cap


def representatives(cst):
    if cst == ("B1",):
        return [(0, None), (0, KCAP + 1), (0, KCAP + 2), (0, KCAP + 9), (0, KCAP + 40)]
    if cst == ("B0",):
        return [(None, 0), (KCAP + 1, 0), (KCAP + 2, 0), (KCAP + 9, 0), (KCAP + 40, 0)]
    if cst == ("N1",):
        return [(0, None)]
    if cst == ("N0",):
        return [(None, 0)]
    d = cst[0]
    return [(0, d)] if d >= 0 else [(-d, 0)]


def affine_threshold_ok(cst, s, A, e):
    """For a lumped big state, check that every D >= KCAP+1 lies past the breakpoint
    of G[co] = min(alpha_co, D + beta_co), so all such D act alike up to capping."""
    if cst not in (("B1",), ("B0",)):
        return True
    big = 1 if cst == ("B1",) else 0
    alpha = [None, None]
    beta = [None, None]
    for c in (0, 1):
        for r in range(4):
            t = s + r + c
            if t % 4 not in A:
                continue
            co = 1 if t >= 4 else 0
            v = 0 if r == e else 1
            if c == big:
                if beta[co] is None or v < beta[co]:
                    beta[co] = v
            else:
                if alpha[co] is None or v < alpha[co]:
                    alpha[co] = v
    for co in (0, 1):
        if alpha[co] is not None and beta[co] is not None:
            if KCAP + 1 + beta[co] <= alpha[co]:
                return False
    return True


def solve_stationary(P, n):
    """Exact stationary vector; returns (pi, rank)."""
    rows = [[P[j][i] - (1 if i == j else 0) for j in range(n)] + [Fraction(0)] for i in range(n)]
    rows.append([Fraction(1)] * n + [Fraction(1)])
    piv = []
    r = 0
    for col in range(n):
        p = None
        for k in range(r, len(rows)):
            if rows[k][col] != 0:
                p = k
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = frac_inv(rows[r][col])
        rows[r] = [x * inv for x in rows[r]]
        for k in range(len(rows)):
            if k != r and rows[k][col] != 0:
                f = rows[k][col]
                rows[k] = [a - f * bb for a, bb in zip(rows[k], rows[r])]
        piv.append(col)
        r += 1
    for k in range(r, len(rows)):
        check(rows[k][n] == 0, "stationary system consistent")
    pi = [Fraction(0)] * n
    for k, col in enumerate(piv):
        pi[col] = rows[k][n]
    return pi, len(piv)


def lumped_chain(A, e, c1, c0):
    cap = make_cap(c1, c0)
    start = cap((0, 0))
    states = [start]
    idx = {start: 0}
    trans = {}
    i = 0
    while i < len(states):
        cs = states[i]
        for s in range(4):
            if not affine_threshold_ok(cs, s, A, e):
                return None
            outs = set()
            for rep in representatives(cs):
                G = dp_step(list(rep), s, A, e)
                if G[0] is None and G[1] is None:
                    return None
                ns, m = normalize(G)
                outs.add((cap(ns), m))
            if len(outs) != 1:
                return None
            ((ns, m),) = tuple(outs)
            if ns not in idx:
                idx[ns] = len(states)
                states.append(ns)
            trans[(i, s)] = (idx[ns], m)
        i += 1
        if len(states) > 60:
            return None
    n = len(states)
    P = [[Fraction(0)] * n for _ in range(n)]
    for (a, s), (b, m) in trans.items():
        P[a][b] += Fraction(1, 4)
    pi, rank = solve_stationary(P, n)
    cost = Fraction(0)
    for (a, s), (b, m) in trans.items():
        cost += pi[a] * Fraction(m, 4)
    return states, pi, rank, cost, trans


def synchronizing(states, trans, maxlen=6):
    """Shortest word (length <= maxlen) mapping every state to one state."""
    n = len(states)
    frontier = [((), tuple(range(n)))]
    seen = set()
    for _ in range(maxlen):
        nxt = []
        for w, S_ in frontier:
            for s in range(4):
                T_ = tuple(sorted(set(trans[(a, s)][0] for a in S_)))
                if len(T_) == 1:
                    return w + (s,)
                if T_ not in seen:
                    seen.add(T_)
                    nxt.append((w + (s,), T_))
        frontier = nxt
    return None


def brute_min_cost(sd, A, e):
    """min #(r_i != e) over r in {0..3}^B and carry-in c with all x digits in A."""
    B = len(sd)
    best = None
    for code in range(4 ** B):
        r = wd(code, B)
        cost = sum(1 for d in r if d != e)
        if best is not None and cost >= best:
            continue
        for cin in (0, 1):
            c = cin
            ok = True
            for i in range(B - 1, -1, -1):
                t = sd[i] + r[i] + c
                if t % 4 not in A:
                    ok = False
                    break
                c = 1 if t >= 4 else 0
            if ok:
                best = cost
                break
    return best


def dp_min_cost(sd, A, e):
    F = [0, 0]
    for i in range(len(sd) - 1, -1, -1):
        F = dp_step(F, sd[i], A, e)
    return min(g for g in F if g is not None)


def dp_policy(sd, A, e):
    """Exact DP over a finite prefix; backtrack an optimal r. Returns (r, c_in, co_1, cost)."""
    N = len(sd)
    Fs = [None] * (N + 1)
    Fs[N] = [0, 0]
    for i in range(N - 1, -1, -1):
        Fs[i] = dp_step(Fs[i + 1], sd[i], A, e)
    best = min(g for g in Fs[0] if g is not None)
    co = 0 if Fs[0][0] == best else 1
    r = []
    for i in range(N):
        target = Fs[i][co]
        found = None
        for c in (0, 1):
            if Fs[i + 1][c] is None:
                continue
            for rr in range(4):
                t = sd[i] + rr + c
                if t % 4 not in A or (1 if t >= 4 else 0) != co:
                    continue
                if Fs[i + 1][c] + (0 if rr == e else 1) == target:
                    found = (rr, c)
                    break
            if found is not None:
                break
        check(found is not None, "DP backtrack step")
        r.append(found[0])
        co = found[1]
    return r, co, best


out("C. exact bias thresholds beta_e(A) = sup over A-avoiders of the frequency of digit e in R")
out("   (lumped carry-difference chain, cap K = %d; stationary law unique; synchronizing word)" % KCAP)
BETA = {}
for A in TRIPLES + PAIRS:
    row = []
    for e in range(4):
        res = None
        for c1, c0 in ((True, True), (True, False), (False, True), (False, False)):
            res = lumped_chain(set(A), e, c1, c0)
            if res is not None:
                break
        check(res is not None, "lumped chain exists for A=%s e=%d" % (A, e))
        states, pi, rank, cost, trans = res
        check(rank == len(states), "unique stationary law (full rank) A=%s e=%d" % (A, e))
        check(all(x >= 0 for x in pi) and sum(pi) == 1, "stationary law is a probability")
        sw = synchronizing(states, trans)
        check(sw is not None, "synchronizing word exists A=%s e=%d" % (A, e))
        BETA[(A, e)] = 1 - cost
        row.append("%s" % (1 - cost))
    out("   A=%s: beta_0..3 = %s" % (A, ", ".join(row)))
check([BETA[((1, 2, 3), e)] for e in range(4)] ==
      [Fraction(3, 4), Fraction(4, 5), Fraction(4, 5), Fraction(3, 4)], "zero-avoidance thresholds")
uni3 = max(BETA[((1, 2, 3), e)] for e in range(4))
uni2 = [max(BETA[(A, e)] for A in PAIRS) for e in range(4)]
check(uni3 == Fraction(4, 5), "uniform single-digit (digit 0) bias threshold 4/5")
check(uni2 == [Fraction(5, 8), Fraction(3, 5), Fraction(3, 5), Fraction(5, 8)], "pair thresholds")
check(Fraction(4, 5) < Fraction(9413, 10000), "4/5 < Phase 51 p* lower bracket 0.9413")
out("   zero avoidance: f_e(R) > beta_e({1,2,3}) forces infinitely many base-4 zeros of X;")
out("   uniform threshold max_e = 4/5 (Phase 51 one-symbol entropy bound: p* in (0.9413, 0.9414])")
out("   third recurrent digit: f_e(R) > max over pairs = 5/8, 3/5, 3/5, 5/8 (e = 0..3)")

# brute force agreement on all blocks of length <= 3, every A and e
nbf = 0
for A in TRIPLES + PAIRS:
    for e in range(4):
        for B in (1, 2, 3):
            for code in range(4 ** B):
                sd = wd(code, B)
                check(brute_min_cost(sd, set(A), e) == dp_min_cost(sd, set(A), e),
                      "DP = brute force A=%s e=%d" % (A, e))
                nbf += 1
out("   DP minimum agrees with brute force on all %d short blocks (lengths 1..3, all A, e)" % nbf)

# e = 0 injection lemma, exhaustive on blocks of length 4 with both carry-ins
ninj = 0
for scode in range(256):
    sd = wd(scode, 4)
    for rcode in range(256):
        rd = wd(rcode, 4)
        for cin in (0, 1):
            c = cin
            xd = [0] * 4
            for i in range(3, -1, -1):
                t = sd[i] + rd[i] + c
                xd[i] = t % 4
                c = 1 if t >= 4 else 0
            zs = sum(1 for i in range(3) if sd[i] == 0)
            nr = sum(1 for i in range(4) if rd[i] != 0)
            zx = sum(1 for i in range(4) if xd[i] == 0)
            if zx == 0:
                check(zs <= nr, "injection lemma: zeros of s <= nonzero digits of r")
            check(zs <= nr + 2 * zx, "quantitative injection lemma")
            ninj += 1
out("   e = 0 injection lemma #{i<B: s_i=0} <= #{i<=B: r_i!=0} + 2 #{i<=B: x_i=0}: %d cases" % ninj)

# DP minimum and explicit optimal remainders on a prefix of the actual S
NPOL = 4000
SP = SI[:NPOL]
out("   explicit DP-optimal remainders on positions 1..%d of the actual S (finite certificate):" % NPOL)
for A in TRIPLES + PAIRS:
    row = []
    for e in range(4):
        r, cin, best = dp_policy(SP, set(A), e)
        tot = digits_to_int(SP) + digits_to_int(r) + cin
        q, rem = divmod(tot, 4 ** NPOL)
        check(q in (0, 1), "integer overflow at most 1")
        xd = int_digits_of(rem, NPOL)
        check(all(d in A for d in xd), "X digits in A on the prefix")
        check(sum(1 for d in r if d != e) == best, "policy cost equals DP minimum")
        row.append("%d" % (NPOL - best))
    out("   A=%s: #{r_i = e}, e=0..3: %s" % (A, ", ".join(row)))

# ---------------------------------------------------------------------------
# D. Two-digit tails
# ---------------------------------------------------------------------------
out("D. two-digit tails: S + e_1 = X + Z with X digits in A, Z digits in B, D = A + B a")
out("   complete residue system mod 4; R = X - S = e_1 - Z has Dim_FS = dim_FS = 1/2")
PAIR_B = {(0, 1): (0, 2), (0, 2): (0, 1), (0, 3): (0, 2), (1, 2): (0, 2), (1, 3): (0, 1),
          (2, 3): (0, 2)}


def transducer_table(A, B):
    Dset = sorted(a + b for a in A for b in B)
    check(len(set(Dset)) == 4 and sorted(d % 4 for d in Dset) == [0, 1, 2, 3],
          "A + B is a complete residue system mod 4")
    check(all(0 <= d <= 7 for d in Dset), "digit set range")
    split = {}
    for a in A:
        for b in B:
            split[a + b] = (a, b)
    tab = {}
    for sig in range(4):
        for ein in (0, 1):
            cands = [(d, (d - sig + ein) // 4) for d in Dset
                     if (d - sig + ein) % 4 == 0 and (d - sig + ein) // 4 in (0, 1)]
            check(len(cands) == 1, "unique digit and borrow")
            tab[(sig, ein)] = cands[0]
    forcing = [sig for sig in range(4) if tab[(sig, 0)][1] == tab[(sig, 1)][1]]
    check(len(forcing) >= 1, "some S-digit forces the borrow (finite lookahead)")
    return tab, split, forcing


DD = 20000
for A in PAIRS:
    B = PAIR_B[A]
    tab, split, forcing = transducer_table(A, B)
    sd = SI[:DD]
    e_next = 0
    dlist = [0] * DD
    elist = [0] * (DD + 1)
    for i in range(DD - 1, -1, -1):
        d, eo = tab[(sd[i], e_next)]
        dlist[i] = d
        elist[i] = eo
        e_next = eo
    xd = [split[d][0] for d in dlist]
    zd = [split[d][1] for d in dlist]
    # exact identity  S_prefix + e_1 4^D = X_prefix + Z_prefix  (boundary e_{D+1} = 0)
    lhs = digits_to_int(sd) + elist[0] * 4 ** DD
    rhs = digits_to_int(xd) + digits_to_int(zd)
    check(lhs == rhs, "transducer identity for A=%s" % (A,))
    check(all(x in A for x in xd), "X digits in A")
    # the borrow at position i is determined by the digits up to the next forcing digit
    last_force = max(i for i in range(DD) if sd[i] in forcing)
    zc = [zd[:last_force].count(b) for b in B]
    xc = [xd[:last_force].count(a) for a in A]
    rdig = sorted(set(3 - z for z in zd[:last_force]))
    out("   A=%s B=%s forcing S-digits %s: X counts %s, Z counts %s; R = e_1 - Z has digits %s"
        % (A, B, forcing, xc, zc, rdig))

# Fourier zeros of kappa_A for every pair: phi_A(h/4) = 0 iff (b-a) h = 2 mod 4
for A in PAIRS:
    hs = [h for h in (1, 2, 3) if ((A[1] - A[0]) * h) % 4 == 2]
    check(len(hs) >= 1, "kappa_A has a Fourier zero for pair %s" % (A,))
out("   every pair A has kappa_A^(h) = 0 for some h in {1,2,3}: Lemma 2.2 of Phase 51 fails")


def cond_entropy_margin(sdig, rdig, starts, L, K):
    """log2 of prod n_v^n_v / (K^N prod n_uv^n_uv), floor; positive iff H(u|v) > log K."""
    nuv = {}
    nv = {}
    for k in starts:
        u = word(sdig, k, L)
        v = word(rdig, k, L)
        nuv[(u, v)] = nuv.get((u, v), 0) + 1
        nv[v] = nv.get(v, 0) + 1
    N = len(starts)
    num = plogp_product(nv.values())
    den = (K ** N) * plogp_product(nuv.values())
    return floor_log2_ratio(num, den), num > den


out("   window criterion C1'(A): H_J(u|v) > log|V_L(A)| forces a digit outside A in J+[1,L];")
out("   actual ln 2 on cleared Stoneham windows (log2 margins; finite measurement):")
for m in range(3, 10):
    lo = (3 ** m + 1) // 2
    hi = (3 ** (m + 1) - 1) // 2 - 2
    starts = range(lo, hi + 1)
    cells = []
    for A in ((1, 2), (0, 3), (0, 2)):
        for L in (1, 2):
            K = len(V_set(A, L))
            if K >= 4 ** L:
                cells.append("-")
                continue
            mg, ok = cond_entropy_margin(SI, RI, starts, L, K)
            cells.append("%s%d" % ("+" if ok else "", mg))
    out("   m=%d N=%d  {1,2}:L1,L2 %s %s  {0,3}: %s %s  {0,2}: %s %s"
        % (m, len(starts), cells[0], cells[1], cells[2], cells[3], cells[4], cells[5]))

# ---------------------------------------------------------------------------
# E. Taylor-subsum search
# ---------------------------------------------------------------------------


def taylor_search(A, J, M, NMAX, excl, core_lo, core_hi, P, n0=40, budget=400000):
    one = 1 << P
    Aset = set(A)

    def term(n):
        return (one >> n) // n

    head = [n for n in range(1, n0 + 1) if n not in excl]
    H = sum(term(n) for n in head)
    free = [n for n in range(n0 + 1, NMAX + 1) if n not in excl]
    T = [term(n) for n in free]
    beyond = (one >> NMAX) // NMAX + 2
    Rt = [0] * (len(free) + 1)
    Rt[len(free)] = beyond
    for i in range(len(free) - 1, -1, -1):
        Rt[i] = Rt[i + 1] + T[i] + 1

    def rec(q, k, lo, hi):
        if k >= M:
            return True
        sh = P - 2 * (k + 1)
        for d in range(4):
            if k + 1 > J and d not in Aset:
                continue
            q2 = 4 * q + d
            a = q2 << sh
            b = (q2 + 1) << sh
            if b <= lo or a > hi:
                continue
            if a >= lo and b - 1 <= hi:
                return True
            if rec(q2, k + 1, lo, hi):
                return True
        return False

    def feasible(lo, hi):
        for q in range(lo >> P, (hi >> P) + 1):
            if rec(q, 0, lo, hi):
                return True
        return False

    chosen = []
    nodes = 0
    backs = 0
    path = []
    i, lo, hi, so = 0, core_lo + H, core_hi + H + len(head) + 1, 0
    while i < len(free):
        nodes += 1
        check(nodes <= budget, "Taylor search budget")
        order = (1, 0) if (i % 2 == 0) else (0, 1)
        moved = False
        for oi in range(so, 2):
            inc = order[oi]
            nlo = lo + (T[i] if inc else 0)
            nhi = hi + (T[i] + 1 if inc else 0)
            if feasible(nlo, nhi + Rt[i + 1]):
                path.append((i, lo, hi, oi, inc))
                if inc:
                    chosen.append(free[i])
                i, lo, hi, so = i + 1, nlo, nhi, 0
                moved = True
                break
        if not moved:
            check(len(path) > 0, "Taylor search exhausted")
            pi_, plo, phi, poi, pinc = path.pop()
            if pinc:
                chosen.pop()
            backs += 1
            i, lo, hi, so = pi_, plo, phi, poi + 1
    return chosen, head, nodes, backs


def certify_subsum(A, J, M, core_name, core_parts, head, chosen):
    """Independent exact recomputation: core enclosure + exact rational subsum."""
    P2 = 2 * M + 80
    clo = 0
    chi = 0
    for p in core_parts:
        a, b = stoneham_interval(p, P2)
        clo += a
        chi += b
    idx = sorted(head + chosen)
    num = 0
    lcm_den = 1 << idx[-1]
    # exact: sum 1/(n 2^n) as fraction via Fraction accumulation in blocks
    tot = Fraction(0)
    for n in idx:
        tot += Fraction(1, n << n)
    zlo = clo + (tot.numerator << P2) // tot.denominator
    zhi = chi + ((tot.numerator << P2) // tot.denominator) + 1
    check(zhi < (1 << P2), "sum below 1")
    dg = digits4(zlo, zhi, P2, M if M % 2 == 0 else M + 1)
    zd = [int(ch) for ch in dg[:M]]
    check(all(zd[i] in A for i in range(J, M)), "certified digits %d..%d in A=%s" % (J + 1, M, A))
    agree = 0
    while agree < M and zd[agree] == XI[agree]:
        agree += 1
    return zd, agree


out("E. Taylor-subsum countermodels with the exact head through n = 40 (positive subsums of")
out("   sum 1/(n 2^n) over subsets of the remainder index set):")
ME = 900
PE = 2 * ME + 64
excl3 = set(3 ** k for k in range(1, 14))
c3lo, c3hi = stoneham_interval(3, PE)
for A in PAIRS:
    chosen, head, nodes, backs = taylor_search(A, 24, ME, 2 * ME + 120, excl3, c3lo, c3hi, PE)
    zd, agree = certify_subsum(A, 24, ME, "S3", [3], head, chosen)
    cnts = [zd[24:].count(a) for a in A]
    out("   A=%s: |G| = %d indices in (40, %d], %d nodes, %d backtracks; S + R'' has digits in A"
        % (A, len(chosen), 2 * ME + 120, nodes, backs))
    out("        at positions 25..%d (counts %s); agrees with ln 2 on %d leading digits"
        % (ME, cnts, agree))
excl357 = set()
for p in (3, 5, 7):
    k = 1
    while p ** k < 4 * ME:
        excl357.add(p ** k)
        k += 1
clo = 0
chi = 0
for p in (3, 5, 7):
    a, b = stoneham_interval(p, PE)
    clo += a
    chi += b
chosen, head, nodes, backs = taylor_search((1, 2, 3), 24, ME, 2 * ME + 120, excl357, clo, chi, PE)
zd, agree = certify_subsum((1, 2, 3), 24, ME, "S357", [3, 5, 7], head, chosen)
out("   three-ray split S_3+S_5+S_7+R_357: |G| = %d, %d backtracks; no digit 0 at positions"
    % (len(chosen), backs))
out("        25..%d; agrees with ln 2 on %d leading digits" % (ME, agree))


def thickness_ratios(excl, n_lo, n_hi):
    """min over n in (n_lo, n_hi], n not excluded, of r_n / a_n (exact, truncated tail
    below; the omitted tail beyond n_hi + 60 only increases r_n)."""
    best = None
    arg = None
    for n in range(n_lo + 1, n_hi + 1):
        if n in excl:
            continue
        r = Fraction(0)
        for mm in range(n + 1, n + 61):
            if mm not in excl:
                r += Fraction(1, mm << (mm - n))
        q = r * n
        if best is None or q < best:
            best = q
            arg = n
    return best, arg


for name, excl in (("E_0 (rays {3})", excl3), ("E_357 (rays {3,5,7})", excl357)):
    b1, a1 = thickness_ratios(excl, 3, 40)
    b2, a2 = thickness_ratios(excl, 40, 400)
    out("   %s: min r_n/a_n on (3,40] is %d/10^4.. at n=%d; on (40,400] is %d/10^4.. at n=%d"
        % (name, (b1.numerator * 10000) // b1.denominator, a1,
           (b2.numerator * 10000) // b2.denominator, a2))
    if name.startswith("E_357"):
        check(b1 + Fraction(a1, (a1 + 61) << 60) < Fraction(7, 15),
              "three-ray remainder: thickness dip below 7/15 for n <= 40 (with tail bound)")
        check(b2 >= Fraction(7, 15), "three-ray remainder: r_n/a_n >= 7/15 on (40,400]")
    if name.startswith("E_0"):
        bu = b2 + Fraction(a2, (a2 + 61) << 60)          # rigorous upper bound for r_80/a_80
        tau80 = bu * frac_inv(1 - bu)
        check(a2 == 80 and Fraction(1, 2) * tau80 < 1, "pair targets: tau(C_ab) * (r/g at n=80) < 1")
        out("   pair targets: tau(C_ab) = 1/2 and the E_0 bridge/gap ratio at n = 80 is %d/10^4..;"
            " product < 1 (gap lemma inapplicable)" % ((tau80.numerator * 10000) // tau80.denominator))


# ---------------------------------------------------------------------------
# F. Shared Stoneham windows of S_3 and S_5
# ---------------------------------------------------------------------------


def clock_word(p, m, n):
    """Exact 2-word of 4^n alpha_{2,p} when p^m <= 2n <= p^(m+1) - 5."""
    Mod = p ** m
    y = sum(p ** (m - i) * pow(2, 2 * n - p ** i, Mod) for i in range(1, m + 1)) % Mod
    return (16 * y) // Mod, y


out("F. shared cleared windows of S_3 and S_5: 3^m <= 2n <= 3^(m+1)-5 and 5^k <= 2n <= 5^(k+1)-5;")
out("   on them (u3, u5) = (floor(16 x_n/3^m), floor(16 y_n/5^k)), Q = 3^m 5^k")
nshared = 0
for m in range(2, 10):
    for kk in range(1, 7):
        lo = max(3 ** m, 5 ** kk)
        hi = min(3 ** (m + 1) - 5, 5 ** (kk + 1) - 5)
        ns = [n for n in range((lo + 1) // 2, hi // 2 + 1) if 2 * n >= lo and 2 * n <= hi
              and n + 2 <= D_MAX]
        if len(ns) < 2:
            continue
        Qm = 3 ** m * 5 ** kk
        N = len(ns)
        check(N * N <= 4 * Qm, "square-root barrier N^2 <= 4Q")
        tab = {}
        sumtab = {}
        for n in ns:
            u3, y3 = clock_word(3, m, n)
            u5, y5 = clock_word(5, kk, n)
            check(u3 == word(SI, n, 2), "S_3 clock word on shared window")
            check(u5 == word(S5I, n, 2), "S_5 clock word on shared window")
            check(y3 % 3 != 0 and y5 % 5 != 0, "clock residues are units")
            tab[(u3, u5)] = tab.get((u3, u5), 0) + 1
            nshared += 1
        occ = len(tab)
        coll = sum(c * c for c in tab.values())
        out("   m=%d k=%d window 2n in [%d,%d]: N=%d, N^2/Q=%d/%d.., occupied (u3,u5) cells %d/256,"
            " N*collision*256/N^2 = %d/100"
            % (m, kk, lo, hi, N, N * N, Qm, occ, (coll * 256 * 100) // (N * N)))
# joint clock period 2*3^(m-1)*5^(k-1)
for m in range(1, 6):
    for kk in range(1, 5):
        Qm = 3 ** m * 5 ** kk
        o = 1
        v = 4 % Qm
        while v != 1:
            v = (v * 4) % Qm
            o += 1
        check(15 * o == 2 * Qm, "ord_Q(4) = 2Q/15 for m=%d k=%d" % (m, kk))
out("   ord_Q(4) = 2Q/15 verified for 1 <= m <= 5, 1 <= k <= 4; %d shared-shift clock identities"
    % nshared)

# ---------------------------------------------------------------------------
# G. k-summand carry overlap
# ---------------------------------------------------------------------------
out("G. k-summand carry overlap: protected words P_L^(k) = {s : s+c not in W_L for 0 <= c < k}")
for L in range(1, 7):
    Qd = 4 ** L
    W = words_over((1, 2, 3), L)
    row = []
    for k in range(1, 8):
        n = sum(1 for s in range(Qd) if all(((s + c) % Qd) not in W for c in range(k)))
        row.append(n)
        if k == 1:
            check(n == Qd - 3 ** L, "k=1 count")
        if 2 <= k <= 6 and L >= 2:
            check(n == Qd - 4 * 3 ** (L - 1) - (k - 2) * 3 ** (L - 2), "2<=k<=6 formula L=%d" % L)
    out("   L=%d: |P_L^(k)| k=1..7: %s" % (L, row))

# ---------------------------------------------------------------------------
# H. Self-audit
# ---------------------------------------------------------------------------
with open(__file__, "rb") as fh:
    src = fh.read().decode("utf-8")
tree = ast.parse(src)
n_assert = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Assert))
n_float = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Constant) and isinstance(nd.value, float))
n_cplx = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Constant) and isinstance(nd.value, complex))
n_div = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.BinOp) and isinstance(nd.op, ast.Div))
n_adiv = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.AugAssign) and isinstance(nd.op, ast.Div))
n_fcall = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name)
              and nd.func.id in ("float", "complex"))
banned = ("math", "cmath", "decimal", "random", "time", "numpy")
n_imp = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Import)
            and any(al.name in banned for al in nd.names))
n_impf = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.ImportFrom) and nd.module in banned)
check(n_assert == 0, "no assert statements")
check(n_float + n_cplx == 0, "no float or complex literals")
check(n_fcall == 0, "no float()/complex() calls")
check(n_div + n_adiv == 0, "no true division")
check(n_imp + n_impf == 0, "no math/cmath/decimal/random/time/numpy imports")
out("H. self-audit: assert=%d float/complex-literals=%d float()/complex()=%d true-div=%d"
    " banned-imports=%d" % (n_assert, n_float + n_cplx, n_fcall, n_div + n_adiv, n_imp + n_impf))
out("ALL CHECKS PASSED: %d checks" % CHECKS[0])
