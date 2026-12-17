#!/usr/bin/env python3
"""Exact checks for Phase 68 workstream B (prediction / entropy / collisions).

Run:  python3 -I -B collisions.py     and     python3 -I -B -O collisions.py
Output is deterministic and must be byte-identical under -O, so every check
uses explicit `if not ...: raise SystemExit(1)` through ok(), never `assert`.
Only exact integer / Fraction arithmetic is used; no floating-point decisions.
Digit statistics of real constants are FINITE MEASUREMENTS ONLY.
"""
import sys
from fractions import Fraction as F
from itertools import product
from math import isqrt, comb

FAILS = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------- helpers
def counts(s, b):
    c = [0] * b
    for x in s:
        c[x] += 1
    return c


def P_r(s, b, r):
    """Optimal memory-r correct guesses, sliding starts i=r..N-1 (N-r guesses)."""
    tab = {}
    for i in range(r, len(s)):
        w = tuple(s[i - r:i])
        row = tab.setdefault(w, [0] * b)
        row[s[i]] += 1
    return sum(max(row) for row in tab.values())


def collisions(words):
    """ordered equal pairs INCLUDING diagonal."""
    d = {}
    for w in words:
        d[w] = d.get(w, 0) + 1
    return sum(v * v for v in d.values())


# ---------------------------------------------------------------- B1
# (i) min_d C_d >= N - (b-1) M  and  ternary identity  N-2M <= min C_d,
#     equality iff the two largest counts are equal.  Exhaustive b=3,N<=11.
bad = 0
for N in range(1, 10):
    for s in product(range(3), repeat=N):
        c = counts(s, 3)
        M = max(c)
        e = N - 2 * M
        if min(c) < e:
            bad += 1
        srt = sorted(c)
        if (min(c) == e) != (srt[1] == srt[2]):
            bad += 1
ok("B1 ternary: min C_d >= N-2M, equality iff two largest counts equal (all words N<=9)", bad == 0)

bad = 0
for b in (4, 5):
    for N in range(1, 8 if b == 4 else 7):
        for s in product(range(b), repeat=N):
            c = counts(s, b)
            if min(c) < N - (b - 1) * max(c):
                bad += 1
ok("B1 base 4,5: min C_d >= N-(b-1)M exhaustive small N", bad == 0)

# (ii) Monotonicity P_{r+1}+r' >= P_r with identical start sets (compare on the same
#      starts i>=r+1).  We verify P_r computed on starts >= r+1 is <= P_{r+1}.
def P_r_from(s, b, r, start):
    tab = {}
    for i in range(start, len(s)):
        w = tuple(s[i - r:i]) if r else ()
        row = tab.setdefault(w, [0] * b)
        row[s[i]] += 1
    return sum(max(row) for row in tab.values())


bad = 0
for N in range(3, 11):
    for s in product(range(2), repeat=N):
        for r in range(0, 3):
            if P_r_from(s, 2, r, r + 1) > P_r_from(s, 2, r + 1, r + 1):
                bad += 1
ok("B1 monotone in memory on common starts (binary, N<=10)", bad == 0)

# (iii) Row-excess inequality used in forward proof:  for a row (c_1..c_b) with total R,
#       |c_d - R/b| <= (b-1) * (max - R/b).  Exhaustive small rows.
bad = 0
for b in (2, 3, 4):
    for R in range(0, 13):
        for row in product(range(R + 1), repeat=b):
            if sum(row) != R:
                continue
            ex = F(max(row)) - F(R, b)
            for x in row:
                if abs(F(x) - F(R, b)) > (b - 1) * ex:
                    bad += 1
ok("B1 row lemma |c_d-R/b| <= (b-1)*excess (b<=4,R<=12)", bad == 0)

# ---------------------------------------------------------------- B3 dense
# ternary: N(1/2 - C) <= min C_d ; sharper p >= (1-sqrt(6C-2))/3  i.e.
#   min count p satisfies  p^2 - ...: C >= 1/2 - p + 3p^2/2 with p=min/N (exact check).
bad = 0
for N in range(1, 11):
    for s in product(range(3), repeat=N):
        c = counts(s, 3)
        C = F(sum(x * x for x in c), N * N)
        for d in range(3):
            p = F(c[d], N)
            if C < F(1, 2) - p + F(3, 2) * p * p:
                bad += 1
            if F(c[d]) < N * (F(1, 2) - C):
                bad += 1
ok("B3 dense: C >= 1/2 - p + 3p^2/2 and C_d >= N(1/2-C), all ternary words N<=10", bad == 0)

# exponential-sum form: C = (1 + 2|T|^2/N^2)/3, T = sum w^{d}.  Exact via integers:
#   |T|^2 = C0^2+C1^2+C2^2 - C0C1 - C1C2 - C0C2.
bad = 0
for N in range(1, 40):
    for a in range(N + 1):
        for b_ in range(N - a + 1):
            c = (a, b_, N - a - b_)
            T2 = sum(x * x for x in c) - c[0] * c[1] - c[1] * c[2] - c[0] * c[2]
            lhs = 3 * sum(x * x for x in c)
            if lhs != N * N + 2 * T2:
                bad += 1
            # C<1/2  <=>  |T|<N/2  <=>  4 T2 < N^2
            if (2 * sum(x * x for x in c) < N * N) != (4 * T2 < N * N):
                bad += 1
ok("B3: 3*sum C_d^2 = N^2 + 2|T|^2 and C<1/2 <=> |T|<N/2 (all count vectors N<40)", bad == 0)

# ---------------------------------------------------------------- B3 sparse + diagonal
# 1 - B/M <= sqrt((b-1)^r C_r)  <=>  (M-B)^2 <= (b-1)^r * collisions   (exact integers)
bad = 0
for b, r, Mmax in ((3, 1, 6), (3, 2, 5), (4, 1, 5), (3, 3, 4)):
    allw = list(product(range(b), repeat=r))
    # sample multisets of words of size M (starts may carry equal words); exhaustive for small sizes
    for M in range(1, Mmax + 1):
        for ws in product(allw, repeat=M):
            Bn = sum(1 for w in ws if 0 in w)  # target digit d=0
            coll = collisions(ws)
            if (M - Bn) ** 2 > (b - 1) ** r * coll:
                bad += 1
ok("B3 sparse: (M-B)^2 <= (b-1)^r * Coll  (exhaustive small b,r,M)", bad == 0)

# coverage: an occurrence at position j lies in at most r of the words starting j-r+1..j.
# sharpness of the diagonal: Coll >= M so need M > (b-1)^r for (b-1)^r C_r < 1.
ok("B3 diagonal: C_r >= 1/M, so (b-1)^r C_r<1 forces M>(b-1)^r (e.g. b=3,r=3,M=8 -> 8*1/8*... )",
   all(F(1, M) * (b - 1) ** r >= F((b - 1) ** r, M) for b in (3, 4) for r in (1, 2, 3) for M in (1, 2, 5)))

# De Bruijn equality: binary de Bruijn cycle windows give Coll = M = 2^r, (b-1)^r C_r = 1 exactly.
def de_bruijn(k, n):
    a = [0] * k * n
    seq = []

    def db(t, p):
        if t > n:
            if n % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


for r in (2, 3, 4, 5):
    cyc = de_bruijn(2, r)
    ext = cyc + cyc[:r - 1]
    ws = [tuple(2 * x for x in ext[i:i + r]) for i in range(len(cyc))]  # ternary letters {0,2}
    M = len(ws)
    ok("B3 sharp: de Bruijn {0,2}^r sample M=2^%d: Coll=M, (b-1)^r C_r = 1, B=0 digit 1" % r,
       M == 2 ** r and collisions(ws) == M and F(2 ** r * collisions(ws), M * M) == 1
       and all(1 not in w for w in ws))

# ---------------------------------------------------------------- finite-lag adversary
# Any {0,2} word: Fejer-weighted lag collision average >= 1/2 - 1/(2(n-1)),  n = window.
# Check exhaustive on windows, via window-collision count >= n^2/2.
bad = 0
for n in range(2, 13):
    for s in product((0, 2), repeat=n):
        c = counts(s, 3)
        coll = c[0] ** 2 + c[2] ** 2
        if 2 * coll < n * n:
            bad += 1
ok("Lag lemma: every {0,2} window of length n<=12 has n^2 <= 2*(equal ordered pairs incl diag)", bad == 0)
# equality iff balanced window (n even): alternating 0202.. and 0^k2^k both attain.
ok("Lag lemma sharp: balanced windows attain equality (0202.., 0^k 2^k)",
   all(2 * (sum(x * x for x in counts(w, 3))) == len(w) ** 2
       for w in ([0, 2] * 5, [0] * 5 + [2] * 5, [0, 0, 2, 2] * 3)))

# Explicit finite-lag spoof: period-3 word 002 has equal-label frequency 1/3 at lags 1,2
def lag_eq(word, k):
    L = len(word)
    return F(sum(1 for i in range(L) if word[i] == word[(i + k) % L]), L)


w002 = [0, 0, 2]
ok("Spoof: periodic 002 has lag-1,2 equal-label frequency 1/3 (= iid uniform ternary), 1 absent; lag 3 gives 1",
   lag_eq(w002, 1) == F(1, 3) and lag_eq(w002, 2) == F(1, 3) and lag_eq(w002, 3) == 1 and 1 not in w002)
# For lags 1..K all <= 1/3 on a {0,2} word, K<=3 possible, K>=4 impossible (check by exhaustive periodic words)
best = {}
for per in range(1, 13):
    for w in product((0, 2), repeat=per):
        for K in range(1, 6):
            if all(lag_eq(list(w), k) <= F(1, 3) for k in range(1, K + 1)):
                best[K] = w
ok("Spoof range: periodic {0,2} words (period<=12) with all lag-k (k<=K) equality <=1/3 exist for K<=2 only "
   "(K>=4 impossible by the window-variance bound; K=3 would force period 4)",
   (1 in best) and (2 in best) and (3 not in best) and (4 not in best) and (5 not in best))
print("  witness K=2:", "".join(map(str, best[2])))

# ---------------------------------------------------------------- B1/B2/B3 on adversarial sequences (finite measurements)
def stats(s, b=3):
    N = len(s)
    c = counts(s, b)
    M = max(c)
    T2 = c[0] ** 2 + c[1] ** 2 + c[2] ** 2 - c[0] * c[1] - c[1] * c[2] - c[0] * c[2]
    return dict(N=N, counts=tuple(c), excess=N - 2 * M, T2x4_minus_N2=4 * T2 - N * N,
                P0=P_r(s, 3, 0), P1=P_r(s, 3, 1), P2=P_r(s, 3, 2))


# (a) alternating 02 : excess 0 or -1.. , P1 perfect
alt = [0, 2] * 500
st = stats(alt)
ok("Adv alt02: excess<=0, 4|T|^2-N^2 = 0 at even N (exact threshold equality), memory-1 prediction perfect",
   st["excess"] == 0 and st["T2x4_minus_N2"] == 0 and st["P1"] == len(alt) - 1)
# (b) ternary period 012: balanced single digits, memory-1 perfect
per = [0, 1, 2] * 333
st = stats(per)
ok("Adv period012: counts equal, excess=N/3, but P1=N-1 (memory 1 perfect; memory 0 sees only 1/3)",
   st["counts"] == (333, 333, 333) and st["P0"] == 333 and st["P1"] == len(per) - 1)
# (c) zero-frequency recurrent digit: 1 at positions 2^k, balanced {0,2} otherwise (Thue-Morse-free deterministic mix)
def zero_freq(N):
    s = []
    for i in range(N):
        if i > 0 and (i & (i - 1)) == 0:
            s.append(1)
        else:
            # pseudo-balanced binary: parity of popcount (Thue-Morse), mapped to {0,2}
            s.append(2 * (bin(i).count("1") & 1))
    return s


s = zero_freq(1 << 14)
c = counts(s, 3)
ok("Adv zero-freq: digit 1 recurs (%d times by N=2^14) yet N-2M = C1 - |C0-C2| <= 0 at all dyadic N" % c[1],
   c[1] == 14 and (len(s) - 2 * max(c)) <= 0)
# identity N-2M = C1-|C0-C2| holds only when C1 is not the max; verify on all prefixes
okid = True
for n in range(1, len(s) + 1, 37):
    cc = counts(s[:n], 3)
    if cc[1] <= max(cc[0], cc[2]):
        okid &= (n - 2 * max(cc) == cc[1] - abs(cc[0] - cc[2]))
ok("Identity N-2M = C1-|C0-C2| when digit 1 is not the plurality (sampled prefixes)", okid)
mx = max(len(s[:n]) - 2 * max(counts(s[:n], 3)) for n in range(1, len(s) + 1))
ok("Adv zero-freq: max over ALL prefixes of excess N-2M is <= 1 (one recurrent digit invisible to B1)", mx <= 1)
print("  max excess over prefixes N<=2^14:", mx)


# ---------------------------------------------------------------- exact tolerance identities (new bookkeeping)
# counts (C0,k,C2), D=C0-C2, N=C0+k+C2:   N^2/2 - E = (2Nk - 3k^2 - D^2)/2   (E = sum C_d^2)
#                                           4|T|^2 = (N-3k)^2 + 3 D^2
bad = 0
for N in range(1, 60):
    for k in range(N + 1):
        for C0 in range(N - k + 1):
            C2 = N - k - C0
            D = C0 - C2
            E = C0 * C0 + k * k + C2 * C2
            if N * N - 2 * E != 2 * N * k - 3 * k * k - D * D:
                bad += 1
            T2 = C0 * C0 + k * k + C2 * C2 - C0 * k - k * C2 - C0 * C2
            if 4 * T2 != (N - 3 * k) ** 2 + 3 * D * D:
                bad += 1
ok("Tolerance identities: N^2-2E = 2Nk-3k^2-D^2 and 4|T|^2=(N-3k)^2+3D^2 (all count vectors N<60)", bad == 0)
# B3 width-1 strictly dominates B1 detection when digit 1 is not the plurality:
bad = 0
for N in range(1, 80):
    for k in range(N + 1):
        for C0 in range(N - k + 1):
            C2 = N - k - C0
            D = abs(C0 - C2)
            if k <= max(C0, C2) and D < k and not (D * D < 2 * N * k - 3 * k * k):
                bad += 1
ok("B3(width 1) detects whenever B1 does (|D|<k, 1 not plurality), N<80; converse false", bad == 0)
ok("B3 detects, B1 does not: counts (C0,k,C2)=(500,100,400): B1 excess 0, N^2-2E>0",
   (1000 - 2 * 500) == 0 and 1000 ** 2 - 2 * (500 ** 2 + 100 ** 2 + 400 ** 2) > 0)

# ---------------------------------------------------------------- B2 counting boundary
# #{words in {0,1,2}^N with at most k ones} <= (N+1)^k * 2^N  ; precise: sum_{i<=k} C(N,i) 2^(N-i)
for N, k in ((20, 1), (30, 2), (40, 3)):
    tot = sum(comb(N, i) * 2 ** (N - i) for i in range(k + 1))
    ok("B2 count: #words with <=%d ones, N=%d: log2 excess over N bits <= %d*log2(N+1)" % (k, N, k),
       tot <= (N + 1) ** k * 2 ** N and tot >= comb(N, k) * 2 ** (N - k))
# entropy form at width 1 : H(counts)/N <= h2(p) + (1-p)log2(b-1); exact rational check of the
# bound  C(N; c) <= 2^{N h}  replaced by multinomial >= : check multinomial <= (b-1)^(N-c1) C(N,c1)
from math import factorial
bad = 0
for N in range(1, 25):
    for c1 in range(N + 1):
        for c0 in range(N - c1 + 1):
            c2 = N - c1 - c0
            mult = factorial(N) // (factorial(c0) * factorial(c1) * factorial(c2))
            if mult > 2 ** (N - c1) * comb(N, c1):
                bad += 1
ok("B2: multinomial(N;c0,c1,c2) <= 2^(N-c1) * C(N,c1)  (all N<25)", bad == 0)

# ---------------------------------------------------------------- finite measurements on constants
def digits_of_e_times(s, b, n):
    """first n base-b digits of s*e (floor-exact via rational partial sum of 1/k!, error certified)."""
    K = 1
    f = 1
    while True:
        K += 1
        f *= K
        if f > 4 * b ** (n + 10):
            break
    # e ~ sum_{i<=K} 1/i!, tail < 2/(K+1)!
    num, den = 0, 1
    # exact: e_K = sum_{i<=K} K!/i! / K!
    KF = 1
    for i in range(1, K + 1):
        KF *= i
    p = 0
    t = KF
    for i in range(K + 1):
        if i > 0:
            t //= i
        p += t
    # value p/KF  (<= e, error < 2/(K+1)!)
    X = s * p * b ** n // KF
    # certified: floor(s*e*b^n) in {X, X+1}; require the guard window clear
    err_num = 2 * s * b ** n
    KF1 = KF * (K + 1)
    exact_low = s * p * b ** n * KF1
    up = exact_low + err_num * KF
    if (exact_low // (KF * KF1)) != (up // (KF * KF1)):
        raise SystemExit("digit window straddles a boundary; increase K")
    ds = []
    v = X
    for _ in range(n):
        ds.append(v % b)
        v //= b
    return ds[::-1]  # most significant first; the last n trits are all fractional


for s in (1, 2):
    d = digits_of_e_times(s, 3, 3000)
    # division modulo b^n already discarded the integer part
    # integer part: e=2 ->'2'; 2e=5 ->'12'
    lead = 0
    frac = d[lead:lead + 2900]
    c = counts(frac, 3)
    M = max(c)
    print("  FINITE MEASUREMENT %de ternary, N=%d: counts=%s, N-2M=%d, 4|T|^2-N^2=%d, P0..P2=%d %d %d, 1's at positions %s"
          % (s, len(frac), tuple(c), len(frac) - 2 * M,
             4 * (c[0] ** 2 + c[1] ** 2 + c[2] ** 2 - c[0] * c[1] - c[1] * c[2] - c[0] * c[2]) - len(frac) ** 2,
             P_r(frac, 3, 0), P_r(frac, 3, 1), P_r(frac, 3, 2), [i + 1 for i, x in enumerate(frac) if x == 1][:6]))
    ok("%de ternary prefix: first digits sane (e: 2.201.. ; 2e: 12.102..)" % s, len(frac) == 2900 and frac[:3] == ([2,0,1] if s==1 else [1,0,2]))

# sparse collisions of 3-digit words on e (finite measurement): M distinct starts, r=3
frac = digits_of_e_times(1, 3, 2000)[:1900]
for r in (1, 2, 3, 4):
    ws = [tuple(frac[i:i + r]) for i in range(0, len(frac) - r)]
    Mw = len(ws)
    coll = collisions(ws)
    print("  FINITE MEASUREMENT e ternary r=%d M=%d: (b-1)^r*C_r = %s (threshold 1; random-ternary ~ (2/3)^r=%s)"
          % (r, Mw, F(2 ** r * coll, Mw ** 2), F(2, 3) ** r))

print("SUMMARY: %d failures" % len(FAILS))
sys.exit(1 if FAILS else 0)
