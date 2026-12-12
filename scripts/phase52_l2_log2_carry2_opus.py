#!/usr/bin/env python3
"""Phase 52 . Lane W1-L2 . ln 2 = alpha_{2,3} + R: two-digit carry overlap test (L = 2).

Companion verifier for notes/phase52/w1-l2-log2-carry2-opus.md.

Exact arithmetic only: Python int and fractions.Fraction.  The source contains
no float literal, no float() call, no true-division operator and no assert
statement (Section H audits this file's own AST).  Every check raises
SystemExit on failure, so stdout is byte-identical under python -I -B and
python -I -B -O.  Output is written as ASCII bytes with LF line endings.
Every digit statistic printed here is a finite measurement of a finite
prefix; none is a statement about an infinite expansion.

Notation.  S = alpha_{2,3} = sum_j 1/(3^j 2^(3^j)),  R = ln 2 - S,  X = ln 2.
For a real z and shift k, the L-word of z at k is floor(4^L {4^k z}), i.e. the
base-4 digits at positions k+1..k+L (string indices k..k+L-1 below).
u_k, v_k, w_k are the 2-words of S, R, X; c_k = [{16 S_k} + {16 R_k} >= 1].
W_L = L-words with no digit 0.  A shift k is PROTECTED when
(u_k + v_k) mod 16 is in {0,1,2,3}.

Sections
  A  certified enclosures, 88,600 base-4 digits of ln 2, S, R; carry chain;
     2-word identity w_k = (u_k + v_k + c_k) mod 16 at every shift
  B  the carry-overlap lemma for L = 1..8 (set identities), an exhaustive
     real-addition audit at L = 2, 3 including the wrap u+v+c >= 4^L and the
     boundary {16 S}+{16 R} = 1, the pigeonhole facts, and the exact
     equivalence  {protected shifts} infinite <=> OB-12  on the certified digits
  C  cleared Stoneham windows m = 5..10: Lemma W at L = 2, explicit S-side
     cell counts (Path 1), support / Path 1 / Q_J / Shannon / Parseval data
     for L = 2, the improved window criterion C1' at L = 3
  D  rigorous head determination of the R-words on the m = 5, 6 windows
     from the truncated Taylor series (shifted tail bounded explicitly)
  E  countermodels: BA-227 (2/5, 3/7, block-L3, iid-123), BA-234 (mixed-L
     avoider; an explicit finite Taylor subsum with the exact head through
     n = 40 whose sum with S has no digit 0 at positions 25..3290), and the
     normal non-avoider y = 2S (R = S) showing Paths 1-3 are not necessary
  F  hierarchy  Path 2 => Path 1,  Q_J < 1/12 => Path 1,  H > log 12 => Path 1,
     Path 1 => protected shift, checked on every window computed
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


def floor_scaled(fr, scale):
    """floor(scale * fr) for a nonnegative Fraction (display only)."""
    return (fr.numerator * scale) // fr.denominator


def floor_log2_ratio(num, den):
    """Exact floor(log2(num/den)) for positive integers."""
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
    else:
        if (num << (-k)) < den:
            k -= 1
    return k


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


def alpha23_interval(P):
    """Integers lo <= 2^P alpha_{2,3} <= hi."""
    s = 0
    k = 1
    cnt = 0
    while 3 ** k <= P:
        s += (1 << (P - 3 ** k)) // (3 ** k)
        cnt += 1
        k += 1
    return s, s + cnt + 1


def rat_interval(p, q, P):
    v = (p << P) // q
    return v, v + 1


HEX4 = str.maketrans({format(h, "x"): str(h // 4) + str(h % 4) for h in range(16)})


def int_to_digits4(a, D):
    """The D base-4 digits of an integer 0 <= a < 4^D (D even)."""
    s = format(a, "x").zfill(D // 2).translate(HEX4)
    check(len(s) == D, "digit string length")
    return s


def digits4(lo, hi, P, D):
    """Certified first D base-4 digits of a number in [lo/2^P, hi/2^P] subset [0,1)."""
    check(P >= 2 * D and D % 2 == 0, "precision for digit extraction")
    check(0 <= lo <= hi < (1 << P), "enclosure inside [0,1)")
    a = lo >> (P - 2 * D)
    b = hi >> (P - 2 * D)
    check(a == b, "digit certification (no carry ambiguity)")
    return int_to_digits4(a, D)


def digits_to_int(dstr):
    v = 0
    step = 4096
    for i in range(0, len(dstr), step):
        chunk = dstr[i:i + step]
        v = (v << (2 * len(chunk))) | int(chunk, 4)
    return v


D_MAX = 88600
PB = 2 * D_MAX + 96
L2_LO, L2_HI = ln2_interval(PB)
A_LO, A_HI = alpha23_interval(PB)
R_LO, R_HI = L2_LO - A_HI, L2_HI - A_LO
X_DIG = digits4(L2_LO, L2_HI, PB, D_MAX)
S_DIG = digits4(A_LO, A_HI, PB, D_MAX)
R_DIG = digits4(R_LO, R_HI, PB, D_MAX)
check(R_DIG[:20] == "22122321031012201221", "R prefix matches Phase 50/51 certificate")
check(S_DIG[:20] == "00222320320320331220", "S prefix matches Phase 50/51 certificate")
XI = [int(ch) for ch in X_DIG]
SI = [int(ch) for ch in S_DIG]
RI = [int(ch) for ch in R_DIG]

out("A. enclosures: %d bits; certified base-4 digits of ln 2, S, R: %d each" % (PB, D_MAX))
out("   ln 2 = 0.%s..._4" % X_DIG[:24])
out("   S    = 0.%s..._4" % S_DIG[:24])
out("   R    = 0.%s..._4" % R_DIG[:24])

# carry chain: CO[n] = carry produced at string index n (into index n-1);
# CO[D] is forced by the certified last digits.
seed = (XI[D_MAX - 1] - SI[D_MAX - 1] - RI[D_MAX - 1]) % 4
check(seed in (0, 1), "seed carry in {0,1}")
CO = [0] * (D_MAX + 1)
CO[D_MAX] = seed
for n in range(D_MAX - 1, -1, -1):
    t = SI[n] + RI[n] + CO[n + 1]
    check(t % 4 == XI[n], "digitwise carry identity at %d" % n)
    CO[n] = 1 if t >= 4 else 0
check(CO[0] == 0, "no carry out of the integer part")


def word2(dig, k):
    return 4 * dig[k] + dig[k + 1]


n_word = 0
n_wrap = 0
for k in range(D_MAX - 1):
    u = word2(SI, k)
    v = word2(RI, k)
    c = CO[k + 2]
    w = word2(XI, k)
    check(w == (u + v + c) % 16, "2-word identity w = (u+v+c) mod 16 at k=%d" % k)
    if u + v + c >= 16:
        n_wrap += 1
    n_word += 1
out("   2-word identity w_k = (u_k + v_k + c_k) mod 16, c_k in {0,1}, holds at all %d shifts" % n_word)
out("   (wrap-around u_k + v_k + c_k >= 16 occurs at %d of them; finite measurement)" % n_wrap)

# ---------------------------------------------------------------------------
# B. The carry-overlap lemma
# ---------------------------------------------------------------------------


def word_digits(s, L):
    d = []
    for _ in range(L):
        d.append(s % 4)
        s //= 4
    d.reverse()
    return d


def zero_free_set(L):
    return set(s for s in range(4 ** L) if 0 not in word_digits(s, L))


out("B. carry-overlap lemma: |W_L u (W_L - 1)| = 4*3^(L-1); complement = words with a 0")
out("   among the first L-1 digits = {s : s not in W_L and s+1 mod 4^L not in W_L}")
for L in range(1, 9):
    Qd = 4 ** L
    W = zero_free_set(L)
    Wm1 = set((s - 1) % Qd for s in W)
    U = W | Wm1
    check(len(W) == 3 ** L, "|W_L| = 3^L at L=%d" % L)
    check(len(U) == 4 * 3 ** (L - 1), "|W_L u (W_L-1)| = 4*3^(L-1) at L=%d" % L)
    check(0 not in W, "0 not in W_L (no wrap in W_L - 1)")
    comp = set(range(Qd)) - U
    comp_a = set(s for s in range(Qd) if 0 in word_digits(s, L)[:L - 1])
    comp_b = set(s for s in range(Qd) if s not in W and (s + 1) % Qd not in W)
    check(comp == comp_a and comp == comp_b, "complement characterizations at L=%d" % L)
    if L == 1:
        check(len(comp) == 0, "L = 1 gives no protected class")
    if L == 2:
        check(comp == set([0, 1, 2, 3]) and U == set(range(4, 16)), "L = 2: union = {4..15}")
    out("   L=%d: |W|=%d  |W u (W-1)|=%d  protected classes=%d" % (L, len(W), len(U), len(comp)))

# exhaustive real-addition audit: s = (u+f)/4^L, r = (v+g)/4^L with f = a/DN, g = b/DN
DN = 1000
GRID = [0, 1, 2, 333, 499, 500, 501, 666, 998, 999]
for L in (2, 3):
    Qd = 4 ** L
    W = zero_free_set(L)
    PROT = set(s for s in range(Qd) if 0 in word_digits(s, L)[:L - 1])
    n_aud = 0
    n_bd = 0
    n_wr = 0
    n_missed = 0
    for u in range(Qd):
        for v in range(Qd):
            for a in GRID:
                for b in GRID:
                    total = (u + v) * DN + a + b              # = 4^L DN (s + r)
                    xs = total % (Qd * DN)                     # = 4^L DN {s + r}
                    w_real = xs // DN                          # first L digits of {s+r}
                    c = (a + b) // DN
                    check(c in (0, 1), "carry in {0,1}")
                    check(w_real == (u + v + c) % Qd, "real addition identity")
                    if (u + v) % Qd in PROT:
                        check(w_real not in W, "protected => zero digit in output word")
                    else:
                        if w_real not in W:
                            n_missed += 1
                    if a + b == DN:
                        n_bd += 1
                    if u + v + c >= Qd:
                        n_wr += 1
                    n_aud += 1
    out("   real-addition audit L=%d: %d cases (%d with {4^L s}+{4^L r} = 1 exactly, %d wraps"
        " u+v+c >= 4^L); protected => zero in every case; unprotected cases with a zero: %d"
        % (L, n_aud, n_bd, n_wr, n_missed))

# pigeonhole facts for L = 2
U2 = set(range(4, 16))
for v in range(16):
    Pv = set(u for u in range(16) if (u + v) % 16 < 4)
    Uv = set(u for u in range(16) if (u + v) % 16 in U2)
    check(len(Pv) == 4 and len(Uv) == 12, "|P_v| = 4, |U_v| = 12")
    for a0 in range(4):
        cls = set((a0 + 4 * j) % 16 for j in range(4))
        check(len(cls & Pv) == 1, "every full class mod 4 meets P_v exactly once")
n13 = 0


def subsets_of_size(n, k, start=0, acc=()):
    if len(acc) == k:
        yield acc
        return
    for i in range(start, n):
        yield from subsets_of_size(n, k, i + 1, acc + (i,))


for sub in subsets_of_size(16, 13):
    cls_counts = [0, 0, 0, 0]
    for x in sub:
        cls_counts[x % 4] += 1
    check(4 in cls_counts, "13-subset contains a full class mod 4")
    n13 += 1
out("   pigeonhole: |P_v| = 4 and |U_v| = 12 for all v; each class {a,a+4,a+8,a+12} meets P_v")
out("   exactly once; all %d 13-subsets of Z/16 contain a full class mod 4" % n13)

# exact equivalence on the certified digits of ln 2
prot = [k for k in range(D_MAX - 1) if (word2(SI, k) + word2(RI, k)) % 16 < 4]
for k in prot:
    check(XI[k] == 0 or XI[k + 1] == 0, "protected shift k=%d => zero at k+1 or k+2" % k)
prot_set = set(prot)
run_ends = [q for q in range(D_MAX - 2) if XI[q] == 0 and XI[q + 1] != 0]
for q in run_ends:
    check(q in prot_set, "zero-run end at index q=%d => shift q protected" % q)
n_zero = X_DIG[:D_MAX - 1].count("0")
check(len(prot) >= len(run_ends) and len(prot) <= 2 * n_zero, "counting sandwich")
out("   equivalence on ln 2 (shifts k < %d): protected shifts %d; zero-run ends %d (each gives a"
    % (D_MAX - 1, len(prot), len(run_ends)))
out("   protected shift); zeros %d; every protected shift has a zero at k+1 or k+2" % n_zero)

# ---------------------------------------------------------------------------
# C. Cleared Stoneham windows
# ---------------------------------------------------------------------------


def stoneham_A_mod(m):
    M = 3 ** m
    return sum(3 ** (m - i) * pow(2, 3 ** m - 3 ** i, M) for i in range(1, m + 1)) % M


def plogp_product(counts):
    r = 1
    for c in counts:
        if c > 1:
            r *= c ** c
    return r


def window_data(sdig, rdig, xdig, starts, L):
    """Joint L-word statistics of (core, remainder) on a window."""
    Qd = 4 ** L
    W = ZF[L]
    PROT = PROTSET[L]
    nuv = {}
    nv = {}
    hits = 0
    for n in starts:
        u = int(sdig[n:n + L], 4)
        v = int(rdig[n:n + L], 4)
        nuv[(u, v)] = nuv.get((u, v), 0) + 1
        nv[v] = nv.get(v, 0) + 1
        if (u + v) % Qd in PROT:
            hits += 1
    N = len(starts)
    supp = {}
    for (u, v) in nuv:
        supp.setdefault(v, set()).add(u)
    maxsupp = max(len(sv) for sv in supp.values())
    n_big = sum(1 for sv in supp.values() if len(sv) > Qd - len(PROT))
    K = Qd - len(PROT)                                   # = 4 * 3^(L-1)
    sq = {}
    for (u, v), c in nuv.items():
        sq[v] = sq.get(v, 0) + c * c
    Qj = Fraction(sum(Fraction(sq[v], nv[v]) for v in nv), N)
    shannon = plogp_product(nv.values()) > (K ** N) * plogp_product(nuv.values())
    margin = floor_log2_ratio(plogp_product(nv.values()), (K ** N) * plogp_product(nuv.values()))
    zeros = xdig[starts[0]:starts[-1] + L].count("0") if xdig is not None else -1
    res = {"N": N, "maxsupp": maxsupp, "nbig": n_big, "Q": Qj, "shannon": shannon,
           "margin": margin, "hits": hits, "zeros": zeros, "nv": nv, "nuv": nuv, "sq": sq,
           "occ": len(nv), "K": K}
    if L == 2:
        p1 = 0
        for v, sv in supp.items():
            for a0 in range(4):
                if all(((a0 + 4 * j) % 16) in sv for j in range(4)):
                    p1 += 1
        res["path1"] = p1
        # exact identity Q - 1/16 = sum_v (n_v/N) sum_u (n_uv/n_v - 1/16)^2
        rhs = Fraction(0)
        for v in nv:
            inner = sum((Fraction(nuv.get((u, v), 0), nv[v]) - Fraction(1, 16)) ** 2
                        for u in range(16))
            rhs += Fraction(nv[v], N) * inner
        check(Qj - Fraction(1, 16) == rhs, "collision expansion identity")
        # Parseval sufficient criterion: 48 sum n_uv^2 - 3 sum n_v^2 < N * min n_v
        s_uv = sum(c * c for c in nuv.values())
        s_v = sum(c * c for c in nv.values())
        nmin = min(nv.values()) if len(nv) == 16 else 0
        res["parseval"] = 48 * s_uv - 3 * s_v < N * nmin
        res["fourier_energy"] = 256 * s_uv - 16 * s_v      # = sum_{h!=0,g} |F(h,g)|^2
        # hierarchy (Section F)
        if maxsupp >= 13:
            check(p1 > 0, "Path 2 => Path 1")
        if Qj < Fraction(1, 12):
            check(p1 > 0, "Q_J < 1/12 => Path 1")
        if shannon:
            check(p1 > 0, "H(u|v) > log 12 => Path 1")
        if res["parseval"]:
            check(Qj < Fraction(1, 12), "Parseval criterion => Q_J < 1/12")
        if p1 > 0:
            check(hits > 0, "Path 1 => protected shift")
    if Qj < Fraction(1, K) or shannon or maxsupp > K:
        check(hits > 0, "window criterion => protected shift")
    if hits > 0 and xdig is not None:
        check(zeros > 0, "protected shift => zero in window")
    # a window with no protected shift: every remainder class is supported in <= K cores
    if hits == 0:
        check(maxsupp <= K and Qj >= Fraction(1, K) and not shannon, "no-hit window bounds")
    return res


ZF = {L: zero_free_set(L) for L in (2, 3)}
PROTSET = {L: set(s for s in range(4 ** L) if 0 in word_digits(s, L)[:L - 1]) for L in (2, 3)}


def window_bounds(m, L):
    M = 3 ** m
    return (M + 1) // 2, (3 * M - 1) // 2 - L


out("C. cleared Stoneham windows J_m = [(3^m+1)/2, (3^(m+1)-1)/2 - L], L = 2 (3^m - 2 starts)")
# Lemma W at L = 2 and explicit S-side cell counts
for m in range(5, 11):
    M = 3 ** m
    P_ = 3 ** (m - 1)
    n_lo, n_hi = window_bounds(m, 2)
    check(n_hi + 2 <= D_MAX, "window inside certified prefix")
    Am = stoneham_A_mod(m)
    c = (pow(2, 2 * n_lo - M, M) * Am) % M
    cell_period = [0] * 16
    for n in range(n_lo, n_hi + 1):
        w = (c * 16) // M
        check(int(S_DIG[n:n + 2], 4) == w, "Lemma W (L=2) m=%d n=%d" % (m, n))
        check(c % 3 == 2, "grid coset 2 mod 3")
        if n < n_lo + P_:
            cell_period[w] += 1
        if n + P_ <= n_hi:
            check(S_DIG[n:n + 2] == S_DIG[n + P_:n + P_ + 2], "S-words periodic with period 3^(m-1)")
        c = (c * 4) % M
    kappa = [0] * 16
    for x in range(2, M, 3):
        kappa[(16 * x) // M] += 1
    check(kappa == cell_period, "period cell counts = kappa_m(a)")
    check(min(kappa) >= 1, "every core cell occupied in each period (Path 1 S-side)")
    check(min(kappa) >= P_ // 16 - 1 and max(kappa) <= P_ // 16 + 2, "kappa_m(a) = 3^(m-1)/16 + O(1)")
    if m in (5, 10):
        out("   m=%d: Lemma W at L=2 on all %d starts; S-words periodic (period %d); cell counts per"
            " period kappa_m(a) in [%d, %d]" % (m, n_hi - n_lo + 1, P_, min(kappa), max(kappa)))
out("   (Lemma W at L=2, periodicity and cell counts verified for every m = 5..10)")

out("   L=2 table (Path 2: max distinct cores per remainder class; Path 1: number of (v, class mod 4)")
out("   with all four cores a, a+4, a+8, a+12 present; Q_J = N^-1 sum_v sum_u n_uv^2/n_v; Shannon:")
out("   H(u|v) > log 12; excess = Q_J - [1/16 + (15/16) #v/N] (independence plug-in mean))")
out("   m  window      N  maxsupp Path1  floor(1e8 Q_J) Q<1/12 Shannon  floor log2 margin  excess*1e6"
    "  Parseval  protected  zeros")
EXPECT = {5: (14, 12140130), 6: (16, 8570513), 7: (16, 6935564)}
ACTUAL = {}
for m in range(5, 11):
    n_lo, n_hi = window_bounds(m, 2)
    P_ = 3 ** (m - 1)
    for label, starts in (("period", list(range(n_lo, n_lo + P_))),
                          ("full", list(range(n_lo, n_hi + 1)))):
        d = window_data(S_DIG, R_DIG, X_DIG, starts, 2)
        Qj = d["Q"]
        excess = Qj - (Fraction(1, 16) + Fraction(15 * d["occ"], 16 * d["N"]))
        exc6 = excess.numerator * 10 ** 6
        exc6 = exc6 // excess.denominator if exc6 >= 0 else -((-exc6) // excess.denominator)
        out("   %-2d %-7s %6d %5d %6d %14d     %-4s  %-4s  %10d          %7d       %-4s %7d %7d"
            % (m, label, d["N"], d["maxsupp"], d["path1"], floor_scaled(Qj, 10 ** 8),
               "yes" if Qj < Fraction(1, 12) else "no", "yes" if d["shannon"] else "no",
               d["margin"], exc6, "yes" if d["parseval"] else "no", d["hits"], d["zeros"]))
        if label == "full":
            ACTUAL[m] = d
            if m in EXPECT:
                check(d["maxsupp"] == EXPECT[m][0], "reproduced max support m=%d" % m)
                check(floor_scaled(Qj, 10 ** 8) == EXPECT[m][1], "reproduced floor(1e8 Q_J) m=%d" % m)
check(not (ACTUAL[5]["Q"] < Fraction(1, 12)) and not (ACTUAL[6]["Q"] < Fraction(1, 12)),
      "Q_J >= 1/12 at m = 5, 6 (full)")
check(ACTUAL[7]["Q"] < Fraction(1, 12), "Q_J < 1/12 at m = 7 (full)")
out("   reproduced: max support 14, 16, 16 and floor(1e8 Q_J) = 12140130, 8570513, 6935564 at m = 5, 6, 7;")
out("   Q_J < 1/12 first at m = 7 (full window).  Finite certificate only.")

# improved window criterion C1' at L = 3 versus Phase 51 C1
out("   L=3, full windows: C1' H(u|v) > log 36 (this note) vs Phase 51 C1 H > log 54; Renyi Q3 < 1/36")
out("   m       N   C1'(log 36)  floor log2 margin   C1(log 54)   Q3 < 1/36   floor(1e8 Q3)  protected")
for m in range(5, 11):
    n_lo, n_hi = window_bounds(m, 3)
    starts = list(range(n_lo, n_hi + 1))
    d3 = window_data(S_DIG, R_DIG, X_DIG, starts, 3)
    check(d3["K"] == 36, "L=3 threshold 4*3^2 = 36")
    c54 = plogp_product(d3["nv"].values()) > (54 ** d3["N"]) * plogp_product(d3["nuv"].values())
    if c54:
        check(d3["shannon"], "C1 (log 54) => C1' (log 36)")
    out("   %-2d %7d      %-4s       %10d          %-4s        %-4s    %10d   %7d"
        % (m, d3["N"], "yes" if d3["shannon"] else "no", d3["margin"], "yes" if c54 else "no",
           "yes" if d3["Q"] < Fraction(1, 36) else "no", floor_scaled(d3["Q"], 10 ** 8), d3["hits"]))

# ---------------------------------------------------------------------------
# D. Rigorous head determination of R-words from the Taylor series
# ---------------------------------------------------------------------------
POW3 = set(3 ** k for k in range(1, 25))


def in_E0(n):
    return n >= 1 and n not in POW3


QB = 64
TX = 40
m_lo_D, m_hi_D = 5, 6
n_first = window_bounds(m_lo_D, 2)[0]
n_last = window_bounds(m_hi_D, 2)[1]
want = set()
for m in range(m_lo_D, m_hi_D + 1):
    a_, b_ = window_bounds(m, 2)
    want |= set(range(a_, b_ + 1))
res_mod = {}
for i in range(1, 2 * n_first + 1):
    if in_E0(i):
        res_mod[i] = pow(2, 2 * n_first - i, i)
n_det = 0
n_und = 0
for n in range(n_first, n_last + 1):
    if n > n_first:
        for i in res_mod:
            res_mod[i] = (4 * res_mod[i]) % i
        for i in (2 * n - 1, 2 * n):
            if in_E0(i):
                res_mod[i] = pow(2, 2 * n - i, i)
    if n not in want:
        continue
    T = 2 * n + TX
    s = 0
    nterms = 0
    for i, r in res_mod.items():                  # i <= 2n: {2^(2n-i)/i} = (2^(2n-i) mod i)/i
        s += (r << QB) // i
        nterms += 1
    for i in range(2 * n + 1, T + 1):             # 2n < i <= T: exact 2^(2n-i)/i < 1
        if in_E0(i):
            s += (1 << (QB + 2 * n - i)) // i
            nterms += 1
    tail = ((1 << (QB + 2 * n - T)) // (T + 1)) + 1   # sum_{i>T} 2^(2n-i)/i < 2^(2n-T)/(T+1)
    lo = s
    hi = s + nterms + tail
    if (lo >> QB) == (hi >> QB) and ((lo >> (QB - 4)) & 15) == ((hi >> (QB - 4)) & 15):
        v_head = (lo >> (QB - 4)) & 15
        check(v_head == int(R_DIG[n:n + 2], 4), "head-determined R-word at n=%d" % n)
        n_det += 1
    else:
        n_und += 1
check(n_det + n_und == len(want), "all window shifts processed")
out("D. head determination: v_n = floor(16 {4^n R}) from sum_{i in E0, i <= 2n+%d} 2^(2n-i)/i (mod 1)" % TX)
out("   with shifted tail < 2^(-%d)/(2n+%d) and %d-bit floors: %d of %d shifts on the m=5,6 windows"
    % (TX, TX + 1, QB, n_det, len(want)))
out("   determined and equal to the certified R-word; %d undetermined (finite certificate)" % n_und)

# ---------------------------------------------------------------------------
# E. Countermodels
# ---------------------------------------------------------------------------


def greedy_cover(L):
    Qd = 4 ** L
    Y = sorted(zero_free_set(L))
    Yset = set(Y)
    uncovered = set(range(Qd))
    chosen = []
    while uncovered:
        best = None
        bestc = -1
        for dlt in range(-Qd + 1, Qd):
            cnt = sum(1 for x in uncovered if (x + dlt) in Yset)
            if cnt > bestc:
                bestc = cnt
                best = dlt
        chosen.append(best)
        uncovered = set(x for x in uncovered if (x + best) not in Yset)
    f = {}
    for x in range(Qd):
        for dlt in chosen:
            if (x + dlt) in Yset:
                f[x] = x + dlt
                break
    check(len(f) == Qd, "cover complete")
    return chosen, f


COVERS = {Lc: greedy_cover(Lc) for Lc in (1, 2, 3)}
check([len(COVERS[Lc][0]) for Lc in (1, 2, 3)] == [2, 3, 5], "greedy cover sizes 2,3,5 (Phase 50)")


def block_code_digits(sdig, segs):
    parts = []
    pos = 0
    for Ls, length in segs:
        check(length % Ls == 0, "segment aligned")
        chosen, f = COVERS[Ls]
        for b0 in range(pos, pos + length, Ls):
            parts.append(int_to_digits4(f[int(sdig[b0:b0 + Ls], 4)], 2 * Ls)[Ls:])
        pos += length
    return "".join(parts)


def lcg_digits(D, seed=20261205):
    st = seed
    res = []
    for _ in range(D):
        st = (st * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        res.append("123"[(st >> 33) % 3])
    return "".join(res)


def y_from_digits(dstr, P):
    """y = 0.dstr (base 4) followed by the tail (2/5) 4^-D; enclosure at P bits."""
    D = len(dstr)
    base = digits_to_int(dstr) << (P - 2 * D)
    tail = (2 << (P - 2 * D)) // 5
    return base + tail, base + tail + 1


def remainder_digits(ylo, yhi, alo, ahi, P, D):
    lo = ylo - ahi
    hi = yhi - alo
    if hi < 0:
        lo += 1 << P
        hi += 1 << P
    check(lo >= 0, "remainder enclosure does not straddle 0")
    return digits4(lo, hi, P, D)


def pointwise_no_hit(sdig, rdig, ydig, k0, k1):
    """Every shift k0 <= k < k1 of a zero-free stretch is unprotected."""
    for k in range(k0, k1):
        u = int(sdig[k:k + 2], 4)
        v = int(rdig[k:k + 2], 4)
        check((u + v) % 16 >= 4, "avoider shift unprotected at k=%d" % k)
    check("0" not in ydig[k0:k1 + 1], "avoider zero-free on the stretch")
    return k1 - k0


segs_mix = [(1, 300), (2, 600), (3, 1200), (1, 2400), (2, 4800), (3, 9600)]
ymix = block_code_digits(S_DIG, segs_mix)
check(len(ymix) == 18900 and "0" not in ymix, "mixed-L avoider (BA-234) has no zero on 18,900 digits")
ymix_int = digits_to_int(ymix)
dsum = 0
pos = 0
for Ls, length in segs_mix:
    chosen, f = COVERS[Ls]
    for b0 in range(pos, pos + length, Ls):
        sv = int(S_DIG[b0:b0 + Ls], 4)
        check((f[sv] - sv) in chosen, "difference in cover set")
        dsum += (f[sv] - sv) * 4 ** (18900 - b0 - Ls)
    pos += length
check(ymix_int - digits_to_int(S_DIG[:18900]) == dsum, "y - S = sum d_b 4^(-end_b) on the prefix")

models = []
for name, (ylo, yhi) in (("2/5", rat_interval(2, 5, PB)), ("3/7", rat_interval(3, 7, PB)),
                         ("block-L3", y_from_digits(block_code_digits(S_DIG, [(3, D_MAX - D_MAX % 3)]), PB)),
                         ("iid-123", y_from_digits(lcg_digits(D_MAX), PB)),
                         ("mixed-L", y_from_digits(ymix, PB))):
    ydig = digits4(ylo, yhi, PB, D_MAX)
    rdig = remainder_digits(ylo, yhi, A_LO, A_HI, PB, D_MAX)
    check("0" not in ydig, "countermodel %s has no base-4 zero" % name)
    models.append((name, ydig, rdig))

out("E. countermodels R' = y - S with y zero-avoiding (BA-227: 2/5, 3/7, block-L3, iid-123;")
out("   BA-234: mixed-L avoider, 18,900 block-coded digits then the 2/5 tail)")
for name, ydig, rdig in models:
    npt = pointwise_no_hit(S_DIG, rdig, ydig, 0, D_MAX - 2)
    worst_q = None
    worst_supp = 0
    best_margin = None
    nwin = 0
    for m in range(5, 11):
        n_lo, n_hi = window_bounds(m, 2)
        for starts in (list(range(n_lo, n_lo + 3 ** (m - 1))), list(range(n_lo, n_hi + 1))):
            d = window_data(S_DIG, rdig, ydig, starts, 2)
            check(d["hits"] == 0 and d["path1"] == 0 and d["maxsupp"] <= 12, "avoider fails Paths 1, 2")
            check(d["Q"] >= Fraction(1, 12) and not d["shannon"], "avoider fails Path 3")
            check(not d["parseval"], "avoider fails Parseval criterion")
            if worst_q is None or d["Q"] < worst_q:
                worst_q = d["Q"]
            worst_supp = max(worst_supp, d["maxsupp"])
            if best_margin is None or d["margin"] > best_margin:
                best_margin = d["margin"]
            nwin += 1
        d3 = window_data(S_DIG, rdig, ydig, list(range(*window_bounds(m, 3))) + [window_bounds(m, 3)[1]], 3)
        check(d3["hits"] == 0 and not d3["shannon"], "avoider fails C1' at L=3")
    out("   %-8s: %d shifts unprotected pointwise; on %d windows max support %d, min Q_J = %d/1e8 >= 1/12,"
        % (name, npt, nwin, worst_supp, floor_scaled(worst_q, 10 ** 8)))
    out("             max floor log2 Shannon margin %d < 0; no Path 1 configuration; C1' fails at L=3"
        % best_margin)

# explicit finite Taylor subsum (BA-234 Theorem 3.2 shape), built by depth-first search
DT = 3290
PT = 2 * DT + 64
JT = 24
ATLO, ATHI = alpha23_interval(PT)


def fl_a(n):
    return (1 << PT) // (n << n)


H_lo = sum(fl_a(n) for n in range(1, 41) if in_E0(n))
H_hi = H_lo + 40
IDX = [n for n in range(41, 2 * DT + 41) if in_E0(n)]
SUF = [0] * (len(IDX) + 1)
for i in range(len(IDX) - 1, -1, -1):
    SUF[i] = SUF[i + 1] + fl_a(IDX[i]) + 1
SHT = PT - 2 * DT


def feasible(lo, hi):
    """Does [lo, hi] 2^-PT contain a real whose base-4 digits JT+1..DT are all nonzero?"""
    d = int_to_digits4(lo >> SHT, DT)
    p = d.find("0", JT)
    if p < 0:
        return True
    nxt = int(d[:p] + "1" * (DT - p), 4)
    return (nxt << SHT) <= hi


LCG_T = lcg_digits(DT)
slo = [ATLO + H_lo]
shi = [ATHI + H_hi]
choice = []
tried = [0] * (len(IDX) + 1)
pref = [0] * (len(IDX) + 1)
i = 0
backtracks = 0
while True:
    if i == len(IDX):
        a_ = slo[-1] >> SHT
        if a_ == (shi[-1] >> SHT) and int_to_digits4(a_, DT).find("0", JT) < 0:
            break
    else:
        if tried[i] == 0:
            # steer toward a generic zero-free target: keep the resolved digits of the
            # current partial sum and continue with pseudo-random digits in {1,2,3}
            pn = max(JT, (IDX[i] - 8) // 2)
            tgt = int(int_to_digits4(slo[-1] >> SHT, DT)[:pn] + LCG_T[pn:], 4) << SHT
            pref[i] = 0 if slo[-1] + fl_a(IDX[i]) <= tgt else 1
        moved = False
        while tried[i] < 2:
            opt = pref[i] if tried[i] == 0 else 1 - pref[i]
            tried[i] += 1
            add_lo = fl_a(IDX[i]) if opt == 0 else 0
            add_hi = fl_a(IDX[i]) + 1 if opt == 0 else 0
            if feasible(slo[-1] + add_lo, shi[-1] + add_hi + SUF[i + 1]):
                slo.append(slo[-1] + add_lo)
                shi.append(shi[-1] + add_hi)
                choice.append(opt)
                i += 1
                moved = True
                break
        if moved:
            continue
    backtracks += 1
    check(i > 0, "depth-first search exhausted")
    tried[i] = 0
    i -= 1
    slo.pop()
    shi.pop()
    choice.pop()
G = [IDX[j] for j in range(len(IDX)) if choice[j] == 0]
# independent recomputation of the finite Taylor subsum and its digits
Rt_lo = H_lo + sum(fl_a(n) for n in G)
Rt_hi = H_hi + sum(fl_a(n) + 1 for n in G)
zt_dig = digits4(ATLO + Rt_lo, ATHI + Rt_hi, PT, DT)
rt_dig = digits4(Rt_lo, Rt_hi, PT, DT)
check("0" not in zt_dig[JT:], "finite Taylor subsum: S + R'' has no digit 0 at positions 25..%d" % DT)
agree_x = 0
while zt_dig[agree_x] == X_DIG[agree_x]:
    agree_x += 1
check(agree_x >= 20, "S + R'' agrees with ln 2 on at least 20 leading digits")
check(zt_dig.count("2", JT) > 0 and zt_dig.count("1", JT) > 0, "non-degenerate digit string")
agree = 0
while rt_dig[agree] == R_DIG[agree]:
    agree += 1
G_SET = set(G)
first_diff = None
for n in IDX:
    if n not in G_SET:
        first_diff = n
        break
npt = pointwise_no_hit(S_DIG, rt_dig, zt_dig, JT, DT - 2)
out("   finite Taylor subsum R'' = sum_{n in E'} 1/(n 2^n), E' = (E0 n [1,40]) u G, G subset E0 n (40, %d]," % IDX[-1])
out("   |G| = %d, found by depth-first search with %d backtracks; first index of E0 n (40,oo) omitted"
    " from G: %s" % (len(G), backtracks, first_diff))
out("   S + R'' = 0.%s..._4 has no digit 0 at positions %d..%d (digits 1/2/3 there: %d/%d/%d);"
    % (zt_dig[:30], JT + 1, DT, zt_dig.count("1", JT), zt_dig.count("2", JT), zt_dig.count("3", JT)))
out("   S + R'' shares %d leading digits with ln 2 and R'' shares %d with R;" % (agree_x, agree))
out("   all %d shifts k in [%d, %d] are unprotected" % (npt, JT, DT - 3))
for m in range(4, 8):
    n_lo, n_hi = window_bounds(m, 2)
    check(n_lo >= JT and n_hi + 2 <= DT, "window inside the zero-free stretch")
    d = window_data(S_DIG, rt_dig, zt_dig, list(range(n_lo, n_hi + 1)), 2)
    check(d["hits"] == 0 and d["path1"] == 0 and d["maxsupp"] <= 12 and d["Q"] >= Fraction(1, 12),
          "finite Taylor subsum fails all L = 2 criteria at m=%d" % m)
    out("   m=%d full window: max support %d, floor(1e8 Q_J) = %d, protected shifts 0"
        % (m, d["maxsupp"], floor_scaled(d["Q"], 10 ** 8)))

# normal non-avoider y = 2S: R = S
y2lo, y2hi = 2 * A_LO, 2 * A_HI
y2dig = digits4(y2lo, y2hi, PB, D_MAX)
out("   non-necessity witness y = 2S (base-4 normal), R = S:")
for m in range(5, 11):
    n_lo, n_hi = window_bounds(m, 2)
    d = window_data(S_DIG, S_DIG, y2dig, list(range(n_lo, n_hi + 1)), 2)
    check(d["maxsupp"] == 1 and d["Q"] == 1 and d["path1"] == 0 and not d["shannon"],
          "y = 2S fails Paths 1-3 at m=%d" % m)
    check(d["hits"] > 0 and d["zeros"] > 0, "y = 2S has protected shifts and zeros at m=%d" % m)
    if m in (5, 10):
        out("   m=%d: max support 1, Q_J = 1, no Path 1 configuration, yet %d protected shifts and %d zeros"
            % (m, d["hits"], d["zeros"]))
out("   (checked for every m = 5..10): Paths 1-3 are sufficient, not necessary, for zeros")

out("F. hierarchy Path 2 => Path 1, Q_J < 1/12 => Path 1, H(u|v) > log 12 => Path 1, Parseval => Q_J < 1/12,")
out("   Path 1 => protected shift => zero: checked on every window above")

# ---------------------------------------------------------------------------
# H. Self-audit
# ---------------------------------------------------------------------------
with open(__file__, "rb") as fh:
    src = fh.read().decode("utf-8")
tree = ast.parse(src)
n_assert = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Assert))
n_float = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Constant) and isinstance(nd.value, float))
n_div = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.BinOp) and isinstance(nd.op, ast.Div))
n_adiv = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.AugAssign) and isinstance(nd.op, ast.Div))
n_fcall = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name)
              and nd.func.id == "float")
banned = ("math", "cmath", "decimal", "random", "time", "numpy")
n_imp = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.Import)
            and any(al.name in banned for al in nd.names))
n_impf = sum(1 for nd in ast.walk(tree) if isinstance(nd, ast.ImportFrom) and nd.module in banned)
check(n_assert == 0, "no assert statements")
check(n_float == 0, "no float literals")
check(n_fcall == 0, "no float() calls")
check(n_div + n_adiv == 0, "no true division")
check(n_imp + n_impf == 0, "no math/decimal/random/time/numpy imports")
out("H. self-audit: assert=%d float-literals=%d float()=%d true-div=%d banned-imports=%d"
    % (n_assert, n_float, n_fcall, n_div + n_adiv, n_imp + n_impf))
out("ALL CHECKS PASSED: %d checks" % CHECKS[0])
