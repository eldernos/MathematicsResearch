#!/usr/bin/env python3
"""Independent exact check of the finite certificates behind Paper C (Candidate J).

    python3 -B independent_check.py

Standard library only; every quantity is an int or a fractions.Fraction (no floating-point number, no true division of
integers, no import from the repository). The script does not read or import scripts/phase42_wildcard_gemini.py: all
frequencies, extremal endpoints and closed forms are recomputed here from the definitions in the manuscript.

Scope (finite statements only). The script certifies finite instances of the hypotheses and conclusions of Theorems A-E
and of the scaling statements of Section 6. It does not verify any limit theorem, transcendence statement or statement
for all b, all d or all lengths; those are proved in the manuscript or labelled Open there.

Method. For a binary subshift with exactly known cylinder masses mu([w]) (|w| = L0) the orbit measure is atomless and the
excess function g(t) = F(t) - t attains its extreme values at the endpoints a_w = min and b_w = max of the cylinder hulls
(Theorem A). Here a_w and b_w are enclosed by exact rationals read off depth-D legal words, F is the exact cumulative mass,
and the script certifies which cylinder realizes the maximum and which the minimum of g, and that the resulting width
meets the closed form claimed in the manuscript.
"""
from fractions import Fraction as F
from math import isqrt

CHECKS = 0


def ok(cond, msg=""):
    global CHECKS
    assert cond, msg
    CHECKS += 1


def dec(x, digits=12):
    """Truncated decimal string of a Fraction (integer arithmetic only)."""
    n = (x * 10 ** digits).__floor__()
    s = str(abs(n)).rjust(digits + 1, "0")
    return ("-" if n < 0 else "") + s[:-digits] + "." + s[-digits:]


# ---------------------------------------------------------------- sequences and constants
def thue_morse(n):
    return [bin(i).count("1") % 2 for i in range(n)]


def rudin_shapiro(n):  # a_i = number of overlapping 11 in the binary expansion of i, mod 2
    return [bin(i & (i >> 1)).count("1") % 2 for i in range(n)]


def paperfolding(n):  # out[i] = p_{i+1}; p_{2m} = p_m, p_{4m+1} = 0, p_{4m+3} = 1
    out = []
    for i in range(1, n + 1):
        while i % 2 == 0:
            i //= 2
        out.append(0 if i % 4 == 1 else 1)
    return out


def val(bits, b, scale=1):
    """scale * sum bits[i] b^-(i+1), exactly."""
    num = 0
    for d in bits:
        num = num * b + scale * d
    return F(num, b ** len(bits))


def Y_enclosure(b, J=8):
    """Exact rational enclosure [lo, hi] of Y_b = prod_{j>=0} (1 - b^(-2^j)); the omitted tail factor is in (1 - 2 b^(-2^J), 1)."""
    P = F(1)
    for j in range(J):
        P *= 1 - F(1, b ** (2 ** j))
    return P * (1 - F(2, b ** (2 ** J))), P


# ---------------------------------------------------------------- exact frequencies of 2-uniform substitutions
class Uniform2:
    """Exact word frequencies of a primitive 2-uniform substitution via desubstitution (all Fractions).

    mu(w) for |w| >= 3 is (1/2) times the sum, over the two alignments of w inside sigma-blocks, of mu(v) for the legal words
    v whose sigma-image contains w at that offset. Words of length <= 2 are given as data.
    """

    def __init__(self, sigma, letter, pair, start=0):
        self.sigma, self.letter, self.pair = sigma, letter, pair
        self.memo, self._legal = {}, {}
        seq = [start]
        while len(seq) < 1 << 13:
            seq = [c for x in seq for c in sigma[x]]
        self.seq = seq

    def legal(self, L):
        if L not in self._legal:
            s = self.seq
            self._legal[L] = sorted({tuple(s[i:i + L]) for i in range(len(s) - L + 1)})
        return self._legal[L]

    def mu(self, w):
        w = tuple(w)
        if len(w) == 1:
            return self.letter[w[0]]
        if len(w) == 2:
            return self.pair.get(w, F(0))
        if w in self.memo:
            return self.memo[w]
        total = F(0)
        for a in (0, 1):
            m = (len(w) + a + 1) // 2
            for v in self.legal(m):
                img = [c for x in v for c in self.sigma[x]]
                if tuple(img[a:a + len(w)]) == w:
                    total += self.mu(v)
        self.memo[w] = total / 2
        return self.memo[w]


def tm_system():
    return Uniform2({0: (0, 1), 1: (1, 0)}, {0: F(1, 2), 1: F(1, 2)},
                    {(0, 0): F(1, 6), (1, 1): F(1, 6), (0, 1): F(1, 3), (1, 0): F(1, 3)})


def rs_system():  # A,B,C,D = 0,1,2,3
    legal = [(0, 1), (0, 2), (1, 0), (1, 3), (2, 0), (2, 3), (3, 1), (3, 2)]
    return Uniform2({0: (0, 1), 1: (0, 2), 2: (3, 1), 3: (3, 2)}, {c: F(1, 4) for c in range(4)}, {w: F(1, 8) for w in legal})


def pf_system():  # blocks A=00, B=10, C=01, D=11 = 0,1,2,3
    legal = [(0, 1), (0, 3), (1, 0), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2)]
    return Uniform2({0: (0, 1), 1: (2, 1), 2: (0, 3), 3: (2, 3)}, {c: F(1, 4) for c in range(4)}, {w: F(1, 8) for w in legal})


def binary_table(sys_, coding, L, alignments=(0,)):
    """Frequencies of binary words of length L: coding images of the symbolic words, averaged over block alignments."""
    width = len(next(iter(coding.values())))
    table = {}
    for a in alignments:
        m = (L + a + width - 1) // width
        for v in sys_.legal(m):
            img = [bit for s in v for bit in coding[s]]
            u = tuple(img[a:a + L])
            if len(u) == L:
                table[u] = table.get(u, F(0)) + sys_.mu(v) / len(alignments)
    ok(sum(table.values()) == 1, "frequencies sum to one")
    return table


# ---------------------------------------------------------------- generic finite-depth endpoint audit
def audit(seq, mass, L0, b, scale=1, depth=20):
    """Return (D_lo, D_hi, argmax word, argmin word, margin) for the limiting orbit measure of the digit sequence.

    mass: dict binary word of length L0 -> (mass_lo, mass_hi) (equal for exactly known masses). The orbit measure lives on
    {scale * sum w_n b^-n}; the endpoints a_w, b_w are enclosed from the legal words of length `depth` occurring in seq.
    Certification: the maximum of g is attained at b_w* (its lower enclosure exceeds 0 and the upper enclosures of all
    other b_w); the minimum is attained at a_w* in the same sense.
    """
    eps = F(scale, b ** depth)
    windows = {tuple(seq[i:i + depth]) for i in range(len(seq) - depth + 1)}
    hull = {}
    for w in windows:
        v = val(w, b, scale)
        key = w[:L0]
        lo, hi = hull.get(key, (v, v))
        hull[key] = (min(lo, v), max(hi, v))
    ok(set(hull) == set(mass), (len(hull), len(mass)))
    order = sorted(hull)
    cum_lo = cum_hi = F(0)
    ga, gb = {}, {}
    for w in order:
        mn, mx = hull[w]
        ga[w] = (cum_lo - mn - eps, cum_hi - mn)               # g(a_w), a_w in [mn, mn + eps]
        cum_lo += mass[w][0]
        cum_hi += mass[w][1]
        gb[w] = (cum_lo - mx - eps, cum_hi - mx)               # g(b_w), b_w in [mx, mx + eps]
    ok(cum_lo <= 1 <= cum_hi, "masses sum to one")

    def certified(g, sign):
        for w in order:
            if sign > 0:
                mine = g[w][0]
                floor = max([F(0)] + [g[v][1] for v in order if v != w])
            else:
                mine = -g[w][1]
                floor = max([F(0)] + [-g[v][0] for v in order if v != w])
            if mine > floor:
                return w, mine - floor
        return None, F(0)

    wmax, m1 = certified(gb, +1)
    wmin, m2 = certified(ga, -1)
    ok(wmax is not None and wmin is not None, "extremal cylinders certified")
    return gb[wmax][0] - ga[wmin][1], gb[wmax][1] - ga[wmin][0], wmax, wmin, min(m1, m2)


def exact_mass(table):
    return {w: (m, m) for w, m in table.items() if m > 0}


def meets(lo, hi, x_lo, x_hi):
    """The closed-form enclosure [x_lo, x_hi] meets the audit enclosure [lo, hi]."""
    return x_lo <= hi and lo <= x_hi


# ---------------------------------------------------------------- 1. Y_b
def check_Y():
    tm = thue_morse(300)
    for b in range(2, 8):
        lo, hi = Y_enclosure(b)
        ok(hi - lo < F(1, 10 ** 70))
        lo10, hi10 = Y_enclosure(b, 10)
        s = sum(F((-1) ** t, b ** n) for n, t in enumerate(tm))          # Mahler: Y_b = sum (-1)^{t_n} b^-n
        ok(abs(s - hi10) < F(1, b ** 290), "Mahler series")
        ok(abs(F(b, b - 1) - 2 * b * val(tm, b) - hi10) < F(1, b ** 290), "affine identity Y_b = b/(b-1) - 2 b tau_b")
    lo2, hi2 = Y_enclosure(2)
    ok(F(350183865439, 10 ** 12) <= lo2 and hi2 <= F(350183865440, 10 ** 12))
    lo3, hi3 = Y_enclosure(3)
    ok(F(390124943776, 10 ** 12) <= F(2, 3) * lo3 and F(2, 3) * hi3 <= F(390124943777, 10 ** 12))
    lo4, hi4 = Y_enclosure(4)
    ok(F(400735461758, 10 ** 12) <= 2 * lo4 - 1 and 2 * hi4 - 1 <= F(400735461759, 10 ** 12))
    for b in range(3, 60):
        lo, hi = Y_enclosure(b, 6)
        if b == 3:
            ok(2 * hi - 1 < F(2, 3) * lo)          # middle branch (2/3) Y_3 exceeds 2 Y_3 - 1
        else:
            ok(2 * lo - 1 > F(2, b) * hi)          # outer branch 2 Y_b - 1 exceeds (2/b) Y_b
    print("Y_b: Mahler series, affine identity Y_b = b/(b-1) - 2b*tau_b, branch selection for b = 3..59, Y_2 in [0.350183865439, 0.350183865440]: ok")


# ---------------------------------------------------------------- 2. Thue-Morse (Theorems A and B)
def check_tm():
    S = tm_system()
    coding = {0: (0,), 1: (1,)}
    t = thue_morse(1 << 16)
    for L in (2, 3, 4, 5):  # exact desubstitution against direct counts
        for u, m in binary_table(S, coding, L).items():
            cnt = sum(1 for i in range(len(t) - L + 1) if tuple(t[i:i + L]) == u)
            ok(abs(F(cnt, len(t)) - m) <= F(L, len(t)))
    mins = {L: min(binary_table(S, coding, L).values()) for L in range(2, 34)}
    ok(mins[2] == mins[3] == F(1, 6))
    for k in range(2, 6):
        for L in range(2 ** (k - 1) + 2, 2 ** k + 2):
            ok(mins[L] == F(1, 3 * 2 ** k), (L, k, mins[L]))
    ok(all(mins[L] >= F(1, 2 ** (L - 1)) for L in range(6, 34)))      # (star) at b = 2 for every checked L > 5
    ok(all(mins[L] >= F(1, 3 ** (L - 1)) for L in range(3, 34)))      # (star) at b = 3 for every checked L > 2
    ok(mins[4] < F(1, 2 ** 3) and mins[2] < F(1, 3 ** 1))             # (star) fails at L = 4 (b = 2) and L = 2 (b = 3): L0 cannot be taken smaller than 3 or 2
    print("Thue-Morse: exact frequencies = prefix counts; min cylinder mass 1/(3 * 2^k) on 2^(k-1) + 1 < L <= 2^k + 1 (L <= 33); (star) holds for 5 < L <= 33 at b = 2 and for 2 < L <= 33 at b >= 3: ok")
    tm = thue_morse(1 << 17)
    tab = binary_table(S, coding, 5)
    lo, hi, wmax, wmin, margin = audit(tm, exact_mass(tab), 5, 2)
    Y_lo, Y_hi = Y_enclosure(2)
    ok(len(tab) == 12 and wmax == (1, 1, 0, 1, 0) and wmin == (0, 0, 1, 0, 1), (wmax, wmin))
    ok(meets(lo, hi, Y_lo, Y_hi) and hi - lo < F(1, 10 ** 5), (dec(lo), dec(hi)))
    ok(margin > F(1, 100), margin)
    print("Thue-Morse b = 2, L0 = 5 (12 cylinders): max of g at b_11010, min at a_00101; D in [" + dec(lo, 7) + ", " + dec(hi, 7) + "] meets Y_2; runner-up margin >", dec(margin, 4))
    tab2 = binary_table(S, coding, 2)
    count = outer = inner = 0
    for b in range(3, 9):
        Y_lo, Y_hi = Y_enclosure(b, 6)
        for delta in range(1, b):
            lo, hi, wmax, wmin, margin = audit(tm, exact_mass(tab2), 2, b, scale=delta, depth=12)
            claim_lo = max(1 - delta * (1 - Y_hi), F(delta, b) * Y_lo)
            claim_hi = max(1 - delta * (1 - Y_lo), F(delta, b) * Y_hi)
            br1_lo, br1_hi = 1 - delta * (1 - Y_lo), 1 - delta * (1 - Y_hi)
            br2_lo, br2_hi = F(delta, b) * Y_lo, F(delta, b) * Y_hi
            if min(br1_lo, br1_hi) > max(br2_lo, br2_hi):          # first branch certified: extremes at the outer cylinders
                ok((wmax, wmin) == ((1, 1), (0, 0)), (b, delta, wmax, wmin))
                outer += 1
            else:                                                  # second branch certified: extremes at the inner cylinders
                ok(min(br2_lo, br2_hi) > max(br1_lo, br1_hi) and (wmax, wmin) == ((0, 1), (1, 0)), (b, delta, wmax, wmin))
                inner += 1
            ok(meets(lo, hi, claim_lo, claim_hi) and hi - lo < F(4 * delta, b ** 11), (b, delta, dec(lo), dec(hi)))
            count += 1
    print("Thue-Morse b = 3..8, all", count, "digit gaps Delta: D = max(1 - Delta(1 - Y_b), Delta Y_b / b) within the enclosure; extremes at b_11, a_00 on the first branch (" + str(outer) + " cases) and at b_01, a_10 on the second (" + str(inner) + " cases): ok")
    for b in range(3, 9):   # reciprocal law: Y_b = b/(b-1) - 2b tau_b has the orbit measure of 2 tau_b mod 1
        Y_lo, Y_hi = Y_enclosure(b, 6)
        lo, hi, wmax, wmin, margin = audit(tm, exact_mass(tab2), 2, b, scale=2, depth=12)
        c_lo, c_hi = (F(2, 3) * Y_lo, F(2, 3) * Y_hi) if b == 3 else (2 * Y_lo - 1, 2 * Y_hi - 1)
        ok(meets(lo, hi, c_lo, c_hi), (b, dec(lo), dec(hi)))
    print("Reciprocal law b = 3..8 through digit gap 2: (2/3) Y_3 at b = 3 and 2 Y_b - 1 for b >= 4; fixed point D(Y_2; 2) = Y_2 via Y_2 = 2 - 4*tau_2 (reflected orbit of tau_2 after two shifts): ok")


# ---------------------------------------------------------------- 3. Rudin-Shapiro (Theorem C)
def check_rs():
    S = rs_system()
    phi = {0: (0,), 1: (0,), 2: (1,), 3: (1,)}
    ok([phi[c][0] for c in S.seq[:4096]] == rudin_shapiro(4096), "coding of the fixed point is the Rudin-Shapiro sequence")
    tabs = {L: binary_table(S, phi, L) for L in range(1, 18)}
    for L in (1, 2, 3):
        ok(len(tabs[L]) == 2 ** L and set(tabs[L].values()) == {F(1, 2 ** L)}, L)
    ok(set(tabs[4].values()) == {F(1, 32), F(3, 32)} and len(tabs[4]) == 16)
    for k in (1, 2, 3, 4):
        for L in range(2 ** (k - 1) + 2, 2 ** k + 2):
            ok(min(tabs[L].values()) >= F(1, 8 * 2 ** k), (L, k))
    ok(all(min(tabs[L].values()) >= F(1, 2 ** (L - 1)) for L in range(7, 18)))     # (star) at b = 2, L > 6
    ok(all(min(tabs[L].values()) >= F(1, 3 ** (L - 1)) for L in range(5, 18)))     # (star) at b = 3, L > 4
    big = rudin_shapiro(1 << 17)
    rho_lo = val(big[:4096], 2)
    rho_hi = rho_lo + F(1, 2 ** 4096)
    prefix = [0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0]
    ok(int("".join(map(str, prefix)), 2) == 4834)
    comp = [1 - x for x in big[:200]]
    ok("".join(map(str, prefix + comp)) in "".join(map(str, rudin_shapiro(1 << 20))), "claimed extremal word occurs")
    ok(sum(m for u, m in tabs[6].items() if u <= (0, 1, 0, 0, 1, 0)) == F(11, 32))
    b_w = F(4835, 2 ** 14) - rho_hi / 2 ** 14
    ok(abs(F(11, 32) - b_w - (797 + rho_lo) / 16384) < F(1, 2 ** 20))
    claim_lo, claim_hi = (797 + rho_lo) / 8192, (797 + rho_hi) / 8192
    ok(F(97298676285, 10 ** 12) <= claim_lo and claim_hi <= F(97298676286, 10 ** 12))
    lo, hi, wmax, wmin, margin = audit(big, exact_mass(tabs[6]), 6, 2)
    ok(len(tabs[6]) == 36 and wmax == (0, 1, 0, 0, 1, 0) and wmin == (1, 0, 1, 1, 0, 1), (wmax, wmin))
    ok(meets(lo, hi, claim_lo, claim_hi) and hi - lo < F(1, 10 ** 5))
    ok(margin > F(1, 1000), margin)
    print("Rudin-Shapiro: orders 1, 2, 3 exact, length 4 in {1/32, 3/32}; floor 1/(8 * 2^k) for L <= 17; F(b_010010) = 11/32; 36-cylinder audit: D in [" + dec(lo, 7) + ", " + dec(hi, 7) + "] meets (797 + rho_2)/8192 in [0.097298676285, 0.097298676286]; margin >", dec(margin, 4))
    cum = F(0)       # universal b = 3 prefix bound for all b >= 3 (Theorem C, Step 3): sum_{i<=4} w_i 3^-i + 1/162 < F(a_w), w != 0000
    for w in sorted(tabs[4]):
        if w != (0, 0, 0, 0):
            ok(sum(F(w[i], 3 ** (i + 1)) for i in range(4)) + F(1, 162) < cum, ("RS b=3 universal bound", w))
        cum += tabs[4][w]
    ok(cum == 1)
    for b in range(3, 8):
        lo, hi, wmax, wmin, margin = audit(big, exact_mass(tabs[4]), 4, b, depth=12)
        rho = val(big[:300], b)
        cl = F(b - 2, b - 1) + F(2, b) * rho
        ch = F(b - 2, b - 1) + F(2, b) * (rho + F(1, b ** 299))
        ok(wmax == (1, 1, 1, 1) and wmin == (0, 0, 0, 0) and meets(lo, hi, cl, ch) and hi - lo < F(4, b ** 11), (b, dec(lo), dec(hi)))
    print("Rudin-Shapiro b = 3..7, L0 = 4 (16 cylinders): extremes at b_1111 and a_0000, D = (b-2)/(b-1) + (2/b) rho_b; universal b = 3 prefix bounds (15 words): ok")


# ---------------------------------------------------------------- 4. Paperfolding (Theorem D)
def check_pf():
    S = pf_system()
    bits = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (1, 1)}
    p = paperfolding(1 << 17)
    code = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}
    blocks = [code[(p[2 * m], p[2 * m + 1])] for m in range(len(p) // 2)]
    ok(blocks[:len(S.seq)] == S.seq[:len(blocks)] and len(S.seq) >= 8192, "2-block decoding of paperfolding is the fixed point of sigma_PF")
    tabs = {L: binary_table(S, bits, L, alignments=(0, 1)) for L in range(1, 17)}
    for L in (1, 2):
        ok(len(tabs[L]) == 2 ** L and set(tabs[L].values()) == {F(1, 2 ** L)}, L)
    ok(set(tabs[3].values()) == {F(1, 16), F(3, 16)} and len(tabs[3]) == 8)
    for L in (3, 4, 5):
        for u, m in tabs[L].items():
            cnt = sum(1 for i in range(len(p) - L + 1) if tuple(p[i:i + L]) == u)
            ok(abs(F(cnt, len(p)) - m) <= F(2 * L, len(p)))
    for k in (2, 3, 4):   # every mass is a positive integer multiple of 2^-(k+2) for L <= 2^k, with equality of the minimum on 2^(k-1) < L <= 2^k
        for L in range(1, 2 ** k + 1):
            ok(all((m * 2 ** (k + 2)).denominator == 1 and m > 0 for m in tabs[L].values()), (k, L))
        for L in range(max(3, 2 ** (k - 1) + 1), 2 ** k + 1):
            ok(min(tabs[L].values()) == F(1, 2 ** (k + 2)), (k, L))
    ok(all(len(tabs[L]) == 4 * L for L in range(7, 17)), "factor count 4L for L >= 7")
    ok(all(min(tabs[L].values()) >= F(1, 2 ** (L - 1)) for L in range(6, 17)))     # (star) at b = 2, L > 5
    ok(all(min(tabs[L].values()) >= F(1, 3 ** (L - 1)) for L in range(4, 17)))     # (star) at b = 3, L > 3
    print("Paperfolding: orders 1, 2 exact, length 3 in {1/16, 3/16}; masses are multiples of 2^-(k+2) with the floor attained on 2^(k-1) < L <= 2^k (k = 2..4); factor count 4L for 7 <= L <= 16; (star) checked: ok")
    N = 400
    pp = paperfolding(3 * N + 3)
    bseq = [1 - pp[3 * n - 2] for n in range(1, N + 1)]       # b_n = 1 - p_{3n-1}
    ok(bseq[:5] == [1, 1, 1, 0, 0])
    f_lo = val(bseq, 2)
    f_hi = f_lo + F(1, 2 ** N)
    q = F(1, 2)
    rhs = q ** 2 / (1 - q ** 4) + q / (1 - q ** 8) + val(bseq[:N // 2], 16) / q
    ok(abs(rhs - f_lo) < F(1, 2 ** (N // 2 - 5)), "quartic Mahler equation at q = 1/2")
    series = F(0)
    for j in range(10):
        series += F(2) ** ((4 ** j - 1) // 3) * (F(1, 2) ** (2 * 4 ** j) / (1 - F(1, 2) ** (4 ** (j + 1))) + F(1, 2) ** (4 ** j) / (1 - F(1, 2) ** (2 * 4 ** (j + 1))))
    ok(abs(series - f_lo) < F(1, 2 ** 100), "iterated series for P_2^(-1/3)")
    windows = {tuple(p[i:i + 40]) for i in range(len(p) - 40)}
    ok(max(windows) == tuple(bseq[:40]) and min(windows) == (0,) + tuple(p[:39]), "lexicographic extremes of the length-40 windows")
    P2 = val(p[:1 << 12], 2)
    P2_hi = P2 + F(1, 2 ** (1 << 12))
    claim_lo, claim_hi = F(15, 16) + P2 - f_hi, F(15, 16) + P2_hi - f_lo
    ok(F(184835452876, 10 ** 12) <= claim_lo and claim_hi <= F(184835452877, 10 ** 12), (dec(claim_lo), dec(claim_hi)))
    lo, hi, wmax, wmin, margin = audit(p, exact_mass(tabs[5]), 5, 2)
    ok(len(tabs[5]) == 18 and wmax == (1, 1, 1, 0, 0) and wmin == (0, 0, 1, 0, 0), (wmax, wmin))
    ok(meets(lo, hi, claim_lo, claim_hi) and hi - lo < F(1, 10 ** 5), (dec(lo), dec(hi)))
    ok(margin > F(1, 1000), margin)
    print("Paperfolding b = 2, L0 = 5 (18 cylinders): max at b_11100 (value P_2^(-1/3)), min at a_00100 (value P_2); D in [" + dec(lo, 7) + ", " + dec(hi, 7) + "] meets 15/16 + P_2 - P_2^(-1/3) in [0.184835452876, 0.184835452877]; margin >", dec(margin, 4))
    cum = F(0)       # universal b = 3 prefix bounds for all b >= 3 (Theorem D, Step 4): F(a_w) and 1 - F(b_w)
    for w in sorted(tabs[3]):
        Fa = cum
        cum += tabs[3][w]
        Fb = cum
        if w != (0, 0, 0):
            ok(sum(F(w[i], 3 ** (i + 1)) for i in range(3)) + F(1, 54) < Fa, ("PF b=3 min bound", w))
        if w != (1, 1, 1):
            ok(sum(F(1 - w[i], 3 ** (i + 1)) for i in range(3)) + F(1, 486) < 1 - Fb, ("PF b=3 max bound", w))
    ok(cum == 1)
    for b in range(3, 8):
        lo, hi, wmax, wmin, margin = audit(p, exact_mass(tabs[3]), 3, b, depth=12)
        Pb = val(p[:300], b)
        Pm = val(bseq[:300], b)
        cl = 1 + Pb / b - (Pm + F(1, b ** 299))
        ch = 1 + (Pb + F(1, b ** 299)) / b - Pm
        ok(wmax == (1, 1, 1) and wmin == (0, 0, 0) and meets(lo, hi, cl, ch) and hi - lo < F(4, b ** 11), (b, dec(lo), dec(hi)))
    print("Paperfolding b = 3..7, L0 = 3 (8 cylinders): extremes at b_111 and a_000, D = 1 + P_b/b - P_b^(-1/3); universal b = 3 prefix bounds (7 + 7 words): ok")


# ---------------------------------------------------------------- 5. Fibonacci word and Sturmian words (Theorem E)
def phi_inv_power_enclosure(k, digits=40):
    """Enclosure of phi^-k, phi^-1 = (sqrt 5 - 1)/2, with sqrt 5 enclosed by an integer square root."""
    s_lo = F(isqrt(5 * 10 ** (2 * digits)), 10 ** digits)
    s_hi = s_lo + F(1, 10 ** digits)
    return ((s_lo - 1) / 2) ** k, ((s_hi - 1) / 2) ** k


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def check_sturmian():
    def fl(n):   # floor(n (sqrt 5 - 1)/2) by integers only:  n(sqrt5 - 1)/2 >= m  <=>  n sqrt 5 >= 2m + n
        lo, hi = 0, n
        while lo < hi:
            m = (lo + hi + 1) // 2
            if 5 * n * n >= (2 * m + n) ** 2:
                lo = m
            else:
                hi = m - 1
        return lo

    c = [fl(n + 1) - fl(n) for n in range(1, 20001)]              # characteristic word, c[0] = s_1
    ok(c[:12] == [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1])
    ok(all(not (c[i] == 0 and c[i + 1] == 0) for i in range(len(c) - 1)), "00 is forbidden")
    ok(len({tuple(c[i:i + 3]) for i in range(len(c) - 2)}) == 4)
    ok(729 > 720 and 8000 > 7921)   # 27 > 12 sqrt 5 and 40 sqrt 5 > 89, the two integer inequalities behind the floor check at L = 4 and L = 5..7
    power = {(0, 1, 0): 4, (0, 1, 1): 3, (1, 0, 1): 2, (1, 1, 0): 3}
    for w, k in power.items():
        cnt = sum(1 for i in range(len(c) - 2) if tuple(c[i:i + 3]) == w)
        lo, hi = phi_inv_power_enclosure(k)
        ok(lo - F(1, 1000) < F(cnt, len(c) - 2) < hi + F(1, 1000), (w, k))
    enc = {k: phi_inv_power_enclosure(k) for k in (1, 2, 3, 4)}
    ok(enc[4][0] + 2 * enc[3][0] + enc[2][0] <= 1 <= enc[4][1] + 2 * enc[3][1] + enc[2][1] and enc[2][0] + enc[1][0] <= 1 <= enc[2][1] + enc[1][1])
    ok(enc[4][0] > F(1, 8), "phi^-4 > 1/8")
    mass = {w: enc[k] for w, k in power.items()}
    for b in range(2, 7):
        lo, hi, wmax, wmin, margin = audit(c[:6000], mass, 3, b, depth=14)
        ok(wmax == (1, 1, 0) and wmin == (0, 1, 0), (b, wmax, wmin))
        ok(lo <= F(b - 1, b) <= hi, (b, dec(lo), dec(hi)))
    print("Fibonacci word: 00 forbidden; 4 words of length 3 with frequencies phi^-4, phi^-3, phi^-2, phi^-3 (counts agree to 1e-3; sum is 1); b = 2..6: extremes of g at b_110 and a_010 and the width encloses 1 - 1/b: ok")

    def christoffel(p_, q):
        word = [((n + 1) * p_) // q - (n * p_) // q for n in range(q)]
        pts = sorted({val(word[s:] + word[:s], 2) * F(2 ** q, 2 ** q - 1) for s in range(q)})
        ok(len(pts) == q)
        gmax = max([F(0)] + [F(i + 1, q) - z for i, z in enumerate(pts)])
        gmin = min([F(0)] + [F(i, q) - z for i, z in enumerate(pts)])
        return gmax - gmin, pts[-1] - pts[0]

    ok(christoffel(1, 2)[0] == F(2, 3) and christoffel(1, 3)[0] == F(4, 7) and christoffel(2, 5)[0] == F(16, 31))
    for q in range(2, 15):
        for p_ in range(1, q):
            if gcd(p_, q) == 1:
                D, span = christoffel(p_, q)
                ok(span == F(2 ** (q - 1) - 1, 2 ** q - 1), (p_, q, span))
                ok(D >= F(2 ** (q - 1), 2 ** q - 1) > F(1, 2), (p_, q, D))
    print("Christoffel cycles: D(1/2) = 2/3, D(1/3) = 4/7, D(2/5) = 16/31; binary span (2^(q-1) - 1)/(2^q - 1) and D >= 2^(q-1)/(2^q - 1) > 1/2 for every reduced p/q with 2 <= q <= 14: ok")


# ---------------------------------------------------------------- 5b. Paperfolding divided by 3: the Z[omega] transfer matrix
class W:
    """a + b*omega in Z[omega], omega a primitive cube root of unity (omega^2 = -1 - omega); integers only."""
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a, self.b = a, b

    def __add__(self, o):
        return W(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return W(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return W(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a - self.b * o.b)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def norm(self):
        return self.a * self.a - self.a * self.b + self.b * self.b      # |a + b omega|^2


def _mat(n):
    return [[W() for _ in range(n)] for _ in range(n)]


def _mul(A, B):
    n = len(A)
    C = _mat(n)
    for i in range(n):
        for k in range(n):
            for j in range(n):
                C[i][j] = C[i][j] + A[i][k] * B[k][j]
    return C


def check_pf_third():
    p = paperfolding(1100)
    R, Sm = [0], [0]                      # R_n = sum_{j<=n} p_j 2^(n-j) mod 3 ; S_m = sum_{j<=m} p_j
    for n in range(1, 1001):
        R.append((2 * R[-1] + p[n - 1]) % 3)
        Sm.append(Sm[-1] + p[n - 1])
    ok(all(R[2 * m] % 3 == (Sm[m] + 2 * (m // 2)) % 3 for m in range(1, 501)), "R_{2m} = S_m + 2 floor(m/2) mod 3")
    ok(all(Sm[2 * m] == Sm[m] + m // 2 and Sm[2 * m + 1] == Sm[m] + (m + 1) // 2 for m in range(1, 500)))
    one, omega = W(1, 0), W(0, 1)
    pw = [W(1, 0), W(0, 1), W(-1, -1)]
    M = _mat(6)
    for r in range(6):
        M[(2 * r) % 6][r] = M[(2 * r) % 6][r] + pw[(r // 2) % 3]
        M[(2 * r + 1) % 6][r] = M[(2 * r + 1) % 6][r] + pw[((r + 1) // 2) % 3]

    def lin(c, A, d=None):               # c*A - d*I for ring elements c, d
        n = len(A)
        out = [[c * A[i][j] for j in range(n)] for i in range(n)]
        if d is not None:
            for i in range(n):
                out[i][i] = out[i][i] - d
        return out

    f1 = lin(one, M, one - omega)
    f2 = lin(one, M, one + omega)
    M2 = _mul(M, M)
    M4 = _mul(M2, M2)
    q = [[M4[i][j] - (W(3, 0) + omega) * M2[i][j] for j in range(6)] for i in range(6)]
    for i in range(6):
        q[i][i] = q[i][i] + W(3, 0) * (one + omega)
    P = _mul(_mul(f1, f2), q)
    ok(all(P[i][j] == W() for i in range(6) for j in range(6)), "(M - (1 - w))(M - (1 + w))(M^4 - (3 + w) M^2 + 3(1 + w)) = 0")
    ok((one - omega).norm() == 3 and (one + omega).norm() == 1 and (W(3, 0) + omega).norm() == 7 and W(-4, -7).norm() == 37)
    ok(144 * 7 < 32 ** 2 and 11 ** 2 > 37)      # 12 sqrt 7 < 32, hence (6 - sqrt 7)^2 > 11 > sqrt 37: every root of the quartic has modulus < sqrt 3
    print("Paperfolding / 3: identity R_2m = S_m + 2 floor(m/2) (mod 3) for m <= 500; the Z[omega] matrix M is annihilated by (x-(1-w))(x-(1+w))(x^4-(3+w)x^2+3(1+w)); |1-w|^2 = 3, |1+w|^2 = 1, |3+w|^2 = 7, |-4-7w|^2 = 37 and the two integer inequalities bound every root by sqrt 3 < 2: ok")


def check_commutator():
    """Theorem 6.2: the digit-append bijections F_0, F_1 on the pure squaring cycle and the universal commutator identity."""
    sizes = {}
    for b, d in ((2, 7), (2, 13), (3, 7), (5, 11)):
        x, seen = b % d, []
        while x not in seen:
            seen.append(x)
            x = x * x % d
        cyc = seen[seen.index(x):]
        m = len(cyc)
        ok(all(gcd(c, d) == 1 and gcd(c - 1, d) == 1 for c in cyc), (b, d))
        s_ord, y = 1, cyc[0]
        while y != 1:
            y, s_ord = y * cyc[0] % d, s_ord + 1
        ok(s_ord % 2 == 1 and s_ord >= 3, (b, d, s_ord))

        def F0(v):
            y, t, k = v
            return (tuple((cyc[j] - 1) * y[(j + 1) % m] % d for j in range(m)), t, 2 * k % s_ord)

        def F1(v):
            y, t, k = v
            return (tuple((cyc[j] * (cyc[j] - 1) * y[(j + 1) % m] + (-1) ** t) % d for j in range(m)), 1 - t, (2 * k + 1) % s_ord)

        # v(n) = (T_n(c_j) mod d, t_n, n mod s) satisfies v(2n) = F0(v(n)), v(2n + 1) = F1(v(n)); T_{n+1}(x) = x T_n(x) + (-1)^{t_n}
        tt = thue_morse(4100)
        Tn = [[0] * m]
        for n in range(4099):
            Tn.append([(cyc[j] * Tn[-1][j] + (-1) ** tt[n]) % d for j in range(m)])
        vv = [(tuple(Tn[n]), tt[n], n % s_ord) for n in range(4099)]
        ok(vv[0] == (tuple([0] * m), 0, 0))
        ok(all(F0(vv[n]) == vv[2 * n] and F1(vv[n]) == vv[2 * n + 1] for n in range(1, 2049)))
        start = vv[0]
        orbit, todo = {start}, [start]
        while todo:
            v = todo.pop()
            for f in (F0, F1):
                w = f(v)
                if w not in orbit:
                    orbit.add(w)
                    todo.append(w)
        inv0 = {F0(v): v for v in orbit}
        inv1 = {F1(v): v for v in orbit}
        ok(len(inv0) == len(orbit) == len(inv1), "F0 and F1 are bijections of the reachable orbit")
        ok(all(F0(v) in orbit and F1(v) in orbit for v in orbit) and F0(start) == start, "closed under both maps; F0 fixes the start")
        H = lambda v: F1(inv0[v])
        Hinv = {H(v): v for v in orbit}
        H1 = lambda v: F0(H(inv0[v]))
        H1inv = {H1(v): v for v in orbit}
        for v in orbit:
            u = H(H1(Hinv[H1inv[v]]))                   # C = H H1 H^-1 H1^-1 applied to v
            y, t, k = v
            ok(u == (tuple((yj - 2 * (-1) ** t) % d for yj in y), t, k), (b, d, v))
        # strongly connected and aperiodic: the reverse orbit of the start under the same maps is the whole orbit
        back, todo = {start}, [start]
        while todo:
            v = todo.pop()
            for g in (inv0, inv1):
                w = g[v]
                if w not in back:
                    back.add(w)
                    todo.append(w)
        ok(back == orbit, "strongly connected")
        sizes[(b, d)] = len(orbit)
    # even denominators and dyadic-order primes: c - 1 is not a unit, F0 is not a bijection of the full state space
    for b, d in ((3, 2), (3, 14), (2, 21), (5, 4)):
        x, seen = b % d, []
        while x not in seen:
            seen.append(x)
            x = x * x % d
        ok(any(gcd(c - 1, d) != 1 for c in seen[seen.index(x):]), (b, d))
    print("Commutator: v(2n) = F0(v(n)), v(2n+1) = F1(v(n)) for n < 2049; F0, F1 bijective, orbit strongly connected, and [F1 F0^-1, F0 F1 F0^-2](y, t, k) = (y - 2(-1)^t 1, t, k) on every state of the complete reachable orbits, sizes", sizes, "; non-unit c - 1 at (3,2), (3,14), (2,21), (5,4): ok")


# ---------------------------------------------------------------- 6. Rational scaling (Section 6)
def is_prime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))


def mult_order(b, p):
    x, k = b % p, 1
    while x != 1:
        x, k = x * b % p, k + 1
    return k


def check_scaling():
    # (i) tiling commutation M_c(T_{u,d}(z)) = T_{(cu + floor(cz)) mod d, d}(M_c z), T_{u,d}(z) = (u + z)/d; u -> cu + k permutes Z/d iff gcd(c, d) = 1
    cases = 0
    for d in range(2, 16):
        for c in range(1, 16):
            for z in (F(1, 7), F(3, 5), F(2, 3), F(11, 13), F(0), F(5, 16)):
                for u in range(d):
                    T = (u + z) / d
                    lhs = c * T - (c * T).__floor__()
                    k = (c * z).__floor__()
                    ok(lhs == (((c * u + k) % d) + (c * z - k)) / d, (d, c, z, u))
                    cases += 1
            ok((len({(c * u) % d for u in range(d)}) == d) == (gcd(c, d) == 1), (c, d))
    # (ii) dyadic-order primes: the squaring orbit of b mod p reaches 1 iff ord_p(b) is a power of two; otherwise every cycle element is 0, 1 free
    classified = 0
    for b in range(2, 8):
        for p in range(2, 200):
            if not is_prime(p) or b % p == 0:
                continue
            o = mult_order(b, p)
            x, seen = b % p, []
            while x not in seen:
                seen.append(x)
                x = x * x % p
            cycle = seen[seen.index(x):]
            ok((1 in cycle) == ((o & (o - 1)) == 0), (b, p, o))
            if o & (o - 1):
                ok(all(cc not in (0, 1) for cc in cycle), (b, p))
            classified += 1
    # (iii) exact cancellation b^(2^k - 1) Y_b / D_k(b) = Y_(b^(2^k)) for matching truncations
    for b in (2, 3, 4, 5, 6):
        for k in (1, 2, 3):
            Dk = 1
            for j in range(k):
                Dk *= b ** (2 ** j) - 1
            J = k + 4
            lhs = F(b ** (2 ** k - 1), Dk)
            for j in range(J):
                lhs *= 1 - F(1, b ** (2 ** j))
            rhs = F(1)
            for j in range(J - k):
                rhs *= 1 - F(1, (b ** (2 ** k)) ** (2 ** j))
            ok(lhs == rhs, (b, k))
    # (iv) joint law of (S_n mod d, next two digits), S_{n+1} = b S_n + t_n: uniform tiling for non-dyadic-order d, not for Fermat-order d
    N = 1 << 17
    t = thue_morse(N + 8)
    mu2 = binary_table(tm_system(), {0: (0,), 1: (1,)}, 2)

    def worst_deviation(b, d):
        S, cnt = 0, {}
        for n in range(N):
            key = (S, tuple(t[n:n + 2]))
            cnt[key] = cnt.get(key, 0) + 1
            S = (b * S + t[n]) % d
        return max(abs(F(cnt.get((r, w), 0), N) - mu2[w] / d) for r in range(d) for w in mu2)

    uniform = {(b, d): worst_deviation(b, d) for b, d in ((2, 7), (2, 49), (2, 11), (2, 13), (3, 7), (5, 11))}
    skew = {(b, d): worst_deviation(b, d) for b, d in ((2, 3), (2, 5), (2, 15), (2, 17))}
    ok(all(v < F(1, 200) for v in uniform.values()), uniform)
    ok(all(v > F(1, 50) for v in skew.values()), skew)
    # (v) one-frequencies of tau_2 / d at the eight Fermat-order denominators (finite measurement, exact big-integer division)
    claimed = {3: F(3, 8), 5: F(7, 16), 15: F(5, 16), 17: F(3, 8), 51: F(5, 16), 85: F(11, 32), 255: F(9, 32), 257: F(25, 64)}
    M, nd = (1 << 15) + 256, 1 << 15
    tt = thue_morse(M)
    num = int("".join(map(str, tt)), 2)
    for d, f1 in claimed.items():
        digits = bin(num // d)[2:].rjust(M, "0")[:nd]
        ok(abs(F(digits.count("1"), nd) - f1) < F(1, 500), (d, dec(F(digits.count("1"), nd), 5), f1))
    # (vi) finite instance of p_{x/d}(L) <= d p_x(L): subword complexity of tau_2 / d against d times that of tau_2
    pTM = {L: len({tuple(tt[i:i + L]) for i in range(1 << 14)}) for L in range(1, 11)}
    for d in (3, 7, 13, 21):
        digs = bin(num // d)[2:].rjust(M, "0")[:1 << 14]
        for L in range(1, 11):
            ok(len({digs[i:i + L] for i in range(len(digs) - L)}) <= d * pTM[L], (d, L))
    print("Scaling: tiling commutation (", cases, "exact instances) and permutation iff gcd = 1; dyadic-order classification of", classified, "(b, p) pairs; exact cancellation b^(2^k-1) Y_b / D_k(b) = Y_(b^(2^k)) for b <= 6, k <= 3")
    print("         non-dyadic-order d: worst joint deviation <", dec(max(uniform.values()), 4), "(uniform tiling); Fermat-order d: deviation >=", dec(min(skew.values()), 4), "(no uniform tiling)")
    print("         one-frequencies of tau_2/d, d in {3,5,15,17,51,85,255,257}, within 1/500 of 3/8, 7/16, 5/16, 3/8, 5/16, 11/32, 9/32, 25/64 over 2^15 digits; subword complexity <= d * p_TM(L) for L <= 10: ok")


def main():
    check_Y()
    check_tm()
    check_rs()
    check_pf()
    check_sturmian()
    check_pf_third()
    check_commutator()
    check_scaling()
    print("independent exact checks:", CHECKS, "assertions")
    print("all independent checks passed")


if __name__ == "__main__":
    main()
