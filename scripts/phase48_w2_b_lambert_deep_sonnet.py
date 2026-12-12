#!/usr/bin/env python3
"""Phase 48 Wave 2 Lane W2-B-Inf (Sonnet) -- Lambert deep discovery push.

Exact integer / Fraction verifier.  ZERO floats, ZERO `assert` statements (every
check is an explicit `raise RuntimeError`), so the output is byte-identical under
`python` and `python -O`.  The only `/` operators in this file act on Fraction
objects (exact); all integer arithmetic uses `//` and `%`.

Question attacked: is  E := ((1/2, 5/8) cap Q) \\ S  finite or infinite, where S is
the GF-432 binary divisibility-chain Lambert 1-frequency spectrum?

What this file verifies (sections V1..V9, V11, V12; `--full` adds V10):

  V1  Engine sanity: complete partition of reduced f = P/q in (1/2, 5/8), q <= 200:
      1512 Included / 18 Excluded / 0 Undecided (Wave-1 certified partition).
  V2  Second-implementation agreement: every f with q <= 400 gets the same status
      from this file's engine and from the Wave-1 Neon classifier; every Neon
      INCLUDED witness is replayed exactly (Neon `replay_rational_chain`).
  V3  Complete partition q <= 600 (depth budget 6).
  V4  Multiplicative block lemma (exact identity M*U - U' = m3(p+1) - c) on every
      child of every state with B <= 40, c <= 4.
  V5  First-block barrier theorem E^(0): elementary lemmas, the explicit bound
      q <= 1872, and the exhaustive list (exactly 12 fractions, all with q | 192).
  V6  Certificate-depth profile of the 42 Wave-1 exclusions and of the NEW
      exclusions found in this lane; Neon classifier cross-check (never INCLUDED).
  V7  Death profiles (leaf denominators) of the five hint exclusions
      199/336, 997/1680, 1329/2240, 1577/2688, 2279/3840.
  V8  Denominator rows q = 3*2^n (1536..49152 in --full) and q = 2^n.
  V9  Evidence-label summary printed as a scope statement.
  V10 (--full) q <= 1200 partition (depth 8) and the complete 7-smooth sweep
      1201 <= q <= 8192.
  V11 forced-window (Neon Pullback Laws 1, 2) dead-state census and pull-back to f.
  V12 union roster of certified excluded rationals and its depth/denominator profile.

Reproduction of the larger runs quoted in the note:
  python phase48_w2_b_lambert_deep_sonnet.py --sweep all 5 1201 2400
  python phase48_w2_b_lambert_deep_sonnet.py --sweep s7 5 8193 16384
  python phase48_w2_b_lambert_deep_sonnet.py --sweep s13only 5 1201 8192
  python phase48_w2_b_lambert_deep_sonnet.py --window 7 3001 3500      (m3 = 7;  --window 6 ... for m3 = 6)

Evidence labels used in the output: `Finite certificate` for engine runs.  The
Included/Excluded statuses are finite certificates of the stated engine, never a
statement about finite digit statistics.  Cross-model review is NOT independent
human peer review.
"""

import importlib.util
import os
import sys
from fractions import Fraction
from math import gcd

# ---------------------------------------------------------------------------
# basic helpers
# ---------------------------------------------------------------------------

NB = 64                 # 2-adic precision for the ruler-law class Y mod 2^64
LIM = 100000            # sieve limit (denominators B <= LIM-1)


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


SPF = list(range(LIM + 1))
_i = 2
while _i * _i <= LIM:
    if SPF[_i] == _i:
        for _j in range(_i * _i, LIM + 1, _i):
            if SPF[_j] == _j:
                SPF[_j] = _i
    _i += 1
COMP = [False] * (LIM + 1)
for _n in range(4, LIM + 1):
    COMP[_n] = SPF[_n] != _n


def divisors(n):
    ds = [1]
    while n > 1:
        p = SPF[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds


def v2(n):
    return (n & -n).bit_length() - 1


def is_smooth(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def add_Y(Y, a):
    """Y := Y + sum_{i>=1, i*a < NB} 2^{i a}  (2-adic expansion of 2^a/(1-2^a), mod 2^NB, sign handled by c_of)."""
    if a >= NB:
        return Y
    i = 1
    while i * a < NB:
        Y += 1 << (i * a)
        i += 1
    return Y


def cap(a):
    return a if a < NB else NB


def c_of(r, Y):
    """c_r = t_{4r+3} - 1 with the ruler law t_k = v_2(3k-1+3Y)  (Opus Theorem B1.1)."""
    if r % 2 == 1:
        return 1
    if r % 4 == 0:
        return 2
    z = (3 * (4 * r + 3) - 1 + 3 * Y) % (1 << NB)
    if z == 0:
        raise RuntimeError("c_of: 2-adic class not resolved at precision 2^%d" % NB)
    c = v2(z) - 1
    if c < 1:
        raise RuntimeError("c_of: nonpositive c")
    return c


# ---------------------------------------------------------------------------
# exact branch-and-bound engine
# ---------------------------------------------------------------------------
# State: reduced U = A/B in (0, 5/8) at level r (U = U_{4r}).  Block recursion
#   U_{4r} = F_{b0,b1,b2,b3;c}(U_{4r+4}),
#   F = 1/b0 + (1/(b0 p)) (1 - (c - u)/b3),  p = b1 b2 composite,
# equivalently U' = U_{4r+4} = (cB - b3 H)/B  with  H = B - p (b0 A - B)  (> 0).
# Leaves: (i) no admissible child (range failure 0 < U' < 5/8),
#         (ii) den(U) | 24  (24-Divisor Completeness, Neon B3.1; dead).
# Included: U reaches a generalised universal fixed point (Sol B2.1 / Neon B4.1).

_GOOD = {}


def is_good(A, B):
    """Universal fixed point: B>=5, B-A>=2, 8A<5B, exists q | B-1, A | B+q, b=(B+q)/A>=2, p=(B-1)/q composite."""
    key = (A, B)
    got = _GOOD.get(key)
    if got is not None:
        return got
    res = False
    if B >= 5 and B - A >= 2 and 8 * A < 5 * B:
        for q in divisors(B - 1):
            if (B + q) % A == 0 and (B + q) // A >= 2:
                p = (B - 1) // q
                if p >= 4 and COMP[p]:
                    res = True
                    break
    _GOOD[key] = res
    return res


def ofacts(p):
    return [(d, p // d) for d in range(2, p // 2 + 1) if p % d == 0]


def children(A, B, c, Y, a):
    """All admissible blocks from U=A/B at class c: list of ((m0,d1,d2,m3), A', B', Y', a')."""
    out = []
    m0max = (5 * B - 1) // (4 * A)
    for m0 in range(2, m0max + 1):
        z = m0 * A - B
        if z == 0:
            continue
        if z > 0:
            pmax = (B - 1) // z
        else:
            if c <= 2:
                continue
            pmax = ((c - 2) * B - 1) // (2 * (-z))
        for p in range(4, pmax + 1):
            if not COMP[p]:
                continue
            H = B - p * z
            lo = (8 * c * B - 5 * B) // (8 * H) + 1
            hi = (c * B - 1) // H
            if lo < 2:
                lo = 2
            for m3 in range(lo, hi + 1):
                C = c * B - m3 * H
                g = gcd(C, B)
                Cn, Bn = C // g, B // g
                A1 = cap(a * m0) if a < NB else NB
                if A1 < NB:
                    facs = ofacts(p)
                else:
                    facs = [ofacts(p)[0]]
                for (d1, d2) in facs:
                    A2 = cap(A1 * d1) if A1 < NB else NB
                    A3 = cap(A2 * d2) if A2 < NB else NB
                    A4 = cap(A3 * m3) if A3 < NB else NB
                    Yn = add_Y(add_Y(add_Y(add_Y(Y, A1), A2), A3), A4)
                    out.append(((m0, d1, d2, m3), Cn, Bn, Yn, A4))
    return out


def initial_children(P, q):
    """First block for f = P/q: f = 1/2 + 1/(2 p0) - (2-U4)/(2 p0 m3), U4 = 2 - m3 d, d = (q - p0 s)/q, s = 2P - q."""
    s = 2 * P - q
    out = []
    p0 = 4
    while p0 * s < q:
        if COMP[p0]:
            N = q - p0 * s
            lo = (11 * q) // (8 * N) + 1
            hi = (2 * q - 1) // N
            if lo < 2:
                lo = 2
            for m3 in range(lo, hi + 1):
                C = 2 * q - m3 * N
                g = gcd(C, q)
                Cn, Bn = C // g, q // g
                for (m1, m2) in ofacts(p0):
                    A2 = cap(2 * m1)
                    A3 = cap(A2 * m2) if A2 < NB else NB
                    A4 = cap(A3 * m3) if A3 < NB else NB
                    Y = add_Y(add_Y(add_Y(0, A2), A3), A4)
                    out.append(((m1, m2, m3), Cn, Bn, Y, A4))
        p0 += 1
    return out


class Engine:
    """status in {'I','E','U'} with depth budget D (levels r <= D are expanded; r = 1 is U_4)."""

    def __init__(self, D):
        self.D = D
        self.memo = {}

    def status(self, A, B, r, Y, a):
        if is_good(A, B):
            return "I"
        if 24 % B == 0:
            return "E"
        if r > self.D:
            return "U"
        key = (A, B, r, Y, a)
        m = self.memo.get(key)
        if m is not None:
            return m
        res = "E"
        c = c_of(r, Y)
        for (tup, Cn, Bn, Yn, an) in children(A, B, c, Y, a):
            s = self.status(Cn, Bn, r + 1, Yn, an)
            if s == "I":
                res = "I"
                break
            if s == "U":
                res = "U"
        self.memo[key] = res
        return res

    def classify(self, P, q):
        res = "E"
        for (tup, Cn, Bn, Y, a) in initial_children(P, q):
            s = self.status(Cn, Bn, 1, Y, a)
            if s == "I":
                return "I"
            if s == "U":
                res = "U"
        return res


def fractions_with_den(q):
    for P in range(q // 2 + 1, (5 * q + 7) // 8 + 1):
        if gcd(P, q) == 1 and 2 * P > q and 8 * P < 5 * q:
            yield P


def partition(D, qlo, qhi, keep=None):
    """(included, excluded list, undecided list) over all reduced P/q, qlo <= q <= qhi."""
    eng = Engine(D)
    inc = 0
    exc = []
    und = []
    for q in range(qlo, qhi + 1):
        if keep is not None and not keep(q):
            continue
        for P in fractions_with_den(q):
            s = eng.classify(P, q)
            if s == "E":
                exc.append((P, q))
            elif s == "U":
                und.append((P, q))
            else:
                inc += 1
    return inc, exc, und


def fstr(x):
    return "%d/%d" % x


def fl(lst):
    return "[" + ", ".join(fstr(x) for x in lst) + "]"


def parse(s):
    a, b = s.split("/")
    return (int(a), int(b))


# ---------------------------------------------------------------------------
# data fixed by earlier lanes / this lane
# ---------------------------------------------------------------------------

EXPECTED_LE200 = ["7/12", "9/16", "13/24", "19/32", "25/48", "29/48", "39/64", "55/96", "59/96",
                  "73/128", "75/128", "77/128", "103/192", "107/192", "109/192", "113/192",
                  "115/192", "119/192"]

# Wave-1 certified larger exclusions (Opus 20 + Neon/Sol-new 4 hint fractions)
WAVE1_LARGE = ["155/256", "169/288", "199/336", "227/384", "229/384", "233/384", "303/512",
               "337/576", "451/768", "457/768", "531/896", "917/1536", "1349/2304", "1375/2304",
               "1385/2304", "1801/3072", "2701/4608", "2707/4608", "3667/6144", "7285/12288",
               "997/1680", "1329/2240", "1577/2688", "2279/3840"]

# NEW exclusions of this lane (7-smooth denominators q in (1200, 16384]; see V10 / note)
NEW_EXCLUSIONS = ['797/1344', '1015/1728', '1129/1920', '1153/1920', '1195/2016', '1595/2688', '1857/3136', '1993/3360', '2029/3456', '2293/3840', '2389/4032', '2659/4480', '3187/5376', '3191/5376', '3989/6720', '4519/7680', '4559/7680', '2977/4928', '5319/8960', '7979/13440', '8119/13824', '9463/16128', '9559/16128']

# First-block barrier list E^(0): exactly these 12 (Theorem W2.2)
D0_LIST = ["7/12", "9/16", "13/24", "19/32", "25/48", "29/48", "39/64", "55/96", "59/96",
           "113/192", "115/192", "119/192"]

HINT_FIVE = ["199/336", "997/1680", "1329/2240", "1577/2688", "2279/3840"]

_NEON = None


def neon_module():
    global _NEON
    if _NEON is None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "phase48_b3_lambert_landscape_neon.py")
        spec = importlib.util.spec_from_file_location("phase48_w1_b3_neon", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _NEON = mod
    return _NEON


# ---------------------------------------------------------------------------
# V1 / V2 / V3: partitions and independent agreement
# ---------------------------------------------------------------------------

def section_v1():
    inc, exc, und = partition(6, 2, 200)
    require(inc == 1512 and len(exc) == 18 and len(und) == 0,
            "V1 partition q<=200 mismatch: %d/%d/%d" % (inc, len(exc), len(und)))
    require([fstr(x) for x in exc] == EXPECTED_LE200, "V1 exclusion list differs from Wave-1 list")
    print("[V1] q<=200 (depth budget 6): Included %d / Excluded %d / Undecided %d; "
          "excluded list = Wave-1 certified 18  [Finite certificate]" % (inc, len(exc), len(und)))


def section_v2():
    neon = neon_module()
    eng = Engine(6)
    total = 0
    replayed = 0
    n_exc = 0
    for q in range(2, 401):
        for P in fractions_with_den(q):
            mine = eng.classify(P, q)
            res = neon.classify_rational_sound(Fraction(P, q), max_depth=4)
            theirs = {"INCLUDED": "I", "EXCLUDED": "E", "UNDECIDED": "U"}[res[0]]
            require(mine == theirs, "V2 status disagreement at %d/%d: %s vs %s" % (P, q, mine, theirs))
            if res[0] == "INCLUDED":
                init_prefix, extra, fp = res[1]
                neon.replay_rational_chain(Fraction(P, q), init_prefix, extra, fp)
                replayed += 1
            if mine == "E":
                n_exc += 1
            total += 1
    print("[V2] q<=400: %d fractions, engine == Neon classifier on all; %d Included witnesses replayed exactly "
          "(telescoping f = sum), %d Excluded  [Finite certificate; second implementation]"
          % (total, replayed, n_exc))


def section_v3():
    inc, exc, und = partition(6, 2, 600)
    require(len(und) == 0, "V3 undecided present")
    require(len(exc) == 26, "V3 excluded count changed")
    require(inc == 13661, "V3 included count changed")
    large = [fstr(x) for x in exc if x[1] > 200]
    print("[V3] q<=600 (depth budget 6): Included %d / Excluded %d / Undecided %d; new vs q<=200: %s"
          % (inc, len(exc), len(und), large))


# ---------------------------------------------------------------------------
# V4: multiplicative block lemma
# ---------------------------------------------------------------------------

def section_v4():
    checked = 0
    for B in range(2, 41):
        for A in range(1, B):
            if gcd(A, B) != 1 or 8 * A >= 5 * B:
                continue
            u = Fraction(A, B)
            for c in (1, 2, 3, 4):
                for (tup, Cn, Bn, Yn, an) in children(A, B, c, 0, 2):
                    m0, d1, d2, m3 = tup
                    p = d1 * d2
                    M = m0 * d1 * d2 * m3
                    up = Fraction(Cn, Bn)
                    require(0 < up < Fraction(5, 8), "V4 child out of range")
                    # block equation  u = F(u') exactly
                    Fu = Fraction(1, m0) + Fraction(1, m0 * p) * (1 - (c - up) / m3)
                    require(Fu == u, "V4 block equation fails")
                    # multiplicative lemma:  M*u - u' = m3 (p+1) - c  (an integer)
                    K = M * u - up
                    require(K == m3 * (p + 1) - c and K.denominator == 1, "V4 multiplicative identity fails")
                    # equivalently u' = frac(M u) because 0 < u' < 1
                    Mu = M * u
                    require(up == Mu - (Mu.numerator // Mu.denominator), "V4 frac(M u) identity fails")
                    checked += 1
    require(checked > 0, "V4 vacuous")
    print("[V4] multiplicative block lemma U_{4r+4} = frac(M_r U_{4r}), M_r = b0 b1 b2 b3, "
          "K = b3(b1 b2 + 1) - c integer: verified on %d (state, c, block) triples (B<=40, c<=4)  "
          "[Paper proof + Finite certificate]" % checked)


# ---------------------------------------------------------------------------
# V5: first-block barrier theorem
# ---------------------------------------------------------------------------

def depth0_dead(P, q):
    """f=P/q dead at budget 0: every admissible first-block child U_4 has den | 24 (or none exists).

    Admissible child: composite p0 with p0*s < q, integer m3 with 0 < U_4 < 5/8,
    U_4 = (2q - m3 N)/q, N = q - p0 s.
    """
    s = 2 * P - q
    p0 = 4
    while p0 * s < q:
        if COMP[p0]:
            N = q - p0 * s
            lo = (11 * q) // (8 * N) + 1
            hi = (2 * q - 1) // N
            m3 = lo if lo > 2 else 2
            while m3 <= hi:
                g = gcd(q, m3 * N)
                if 24 % (q // g) != 0:
                    return False
                m3 += 1
        p0 += 1
    return True


def section_v5():
    # --- elementary lemma checks used in the proof -----------------------------
    # (a) among any 6 consecutive integers >= 8 there are two consecutive composites
    for n in range(8, 30001):
        ok = False
        for i in range(5):
            if COMP[n + i] and COMP[n + i + 1]:
                ok = True
                break
        require(ok, "V5(a) six-window lemma fails at %d" % n)
    # (b) two consecutive admissible m  =>  q | 24 gcd(q, N)   (brute force, q <= 400)
    for q in range(2, 401):
        for N in range(1, q):
            for m in range(1, 61):
                g1 = gcd(q, m * N)
                g2 = gcd(q, (m + 1) * N)
                if (24 * g1) % q == 0 and (24 * g2) % q == 0:
                    require((24 * gcd(q, N)) % q == 0, "V5(b) consecutive-m lemma fails")
    # (c) gcd(q, p0 s) | 2 gcd(q, p0) whenever gcd(s, q) | 2
    for q in range(2, 301):
        for s in range(1, q):
            if gcd(s, q) in (1, 2):
                for p0 in range(4, 60):
                    require((2 * gcd(q, p0)) % gcd(q, p0 * s) == 0, "V5(c) gcd lemma fails")
    # (d) case B3 (x = q/s in [64/11, 6]): m3 = 5 is admissible for p0 = 4
    for q in range(5, 4001):
        for s in range(1, (q - 1) // 4 + 1):
            if 4 * s < q and 16 * 4 * s <= 11 * q and 6 * s >= q:
                N = q - 4 * s
                require(11 * q < 40 * N and 5 * N < 2 * q, "V5(d) m3=5 admissibility fails")
    # (e) open-interval length: N < 5q/16  <=>  p0 s > 11q/16 gives length 5q/(8N) > 2
    for q in range(2, 401):
        for N in range(1, q):
            if 16 * N < 5 * q:
                ms = [m for m in range(1, 2 * q // N + 2) if 8 * N * m > 11 * q and N * m < 2 * q]
                require(len(ms) >= 2 and ms[1] == ms[0] + 1, "V5(e) two-consecutive-m lemma fails")

    # --- the proven bound and the exhaustive finite check ---------------------------
    BOUND = 1872
    found = []
    for q in range(2, 2001):
        for P in fractions_with_den(q):
            if depth0_dead(P, q):
                found.append((P, q))
    require([fstr(x) for x in found] == D0_LIST, "V5 first-block barrier list changed: %s" % fl(found))
    require(max(x[1] for x in found) <= BOUND, "V5 bound violated")
    for (P, q) in found:
        require(192 % q == 0, "V5 q | 192 fails for %d/%d" % (P, q))
    # agreement with the engine at budget 0 (q <= 300)
    eng0 = Engine(0)
    for q in range(2, 301):
        for P in fractions_with_den(q):
            require((eng0.classify(P, q) == "E") == ((P, q) in found), "V5 engine/independent mismatch")
    print("[V5] first-block barrier E^(0): proven bound q <= %d; exhaustive over q <= 2000 gives exactly %d fractions "
          "%s (all q | 192); engine budget-0 agrees for q <= 300  [Paper proof for the bound; Finite certificate "
          "for the list]" % (BOUND, len(found), fl(found)))


# ---------------------------------------------------------------------------
# V6: certificate depth profile + Neon recertification
# ---------------------------------------------------------------------------

def cert_depth(P, q, dmax=8):
    """delta(f) = min D with engine status E (D = number of expansions beyond U_4)."""
    for D in range(0, dmax + 1):
        s = Engine(D).classify(P, q)
        if s == "E":
            return D
        require(s == "U", "cert_depth: %d/%d unexpectedly Included at D=%d" % (P, q, D))
    raise RuntimeError("cert_depth: %d/%d not excluded within D<=%d" % (P, q, dmax))


def section_v6():
    neon = neon_module()
    wave1 = [parse(s) for s in EXPECTED_LE200 + WAVE1_LARGE]
    new = [parse(s) for s in NEW_EXCLUSIONS]
    require(len(set(wave1)) == 42, "V6 Wave-1 roster must have 42 distinct entries")
    require(len(set(new)) == len(new) and not (set(new) & set(wave1)), "V6 new roster not disjoint")
    prof = {}
    rows = []
    neon_ex = 0
    for (P, q) in sorted(wave1 + new, key=lambda t: (t[1], t[0])):
        d = cert_depth(P, q)
        res = neon.classify_rational_sound(Fraction(P, q), max_depth=5)
        require(res[0] != "INCLUDED", "V6 Neon classifies %d/%d as INCLUDED" % (P, q))
        if res[0] == "EXCLUDED":
            neon_ex += 1
        tag = "W1" if (P, q) in set(wave1) else "NEW"
        prof.setdefault((tag, d), []).append((P, q))
        rows.append((P, q, d, tag))
    for tag in ("W1", "NEW"):
        for d in range(0, 6):
            lst = prof.get((tag, d), [])
            if lst:
                print("[V6] %-3s delta=%d : %2d fractions" % (tag, d, len(lst)))
    print("[V6] %d exclusions (42 Wave-1 + %d NEW): the independent Neon classifier (depth <= 3 only) certifies "
          "EXCLUDED for %d and never INCLUDED; the remaining %d need depth > 3 beyond Neon's classifier"
          % (len(rows), len(new), neon_ex, len(rows) - neon_ex))
    for tag in ("W1", "NEW"):
        big = [r for r in rows if r[3] == tag and r[2] >= 2]
        print("[V6] %s fractions with delta >= 2: %s" % (tag, [(fstr((r[0], r[1])), r[2]) for r in big]))
    return rows


# ---------------------------------------------------------------------------
# V7: death profiles of the five hint fractions
# ---------------------------------------------------------------------------

def death_profile(P, q):
    leaves = {}
    nodes = [0]
    range_leaves = [0]
    maxdepth = [0]

    def rec(A, B, r, Y, a):
        nodes[0] += 1
        if r > maxdepth[0]:
            maxdepth[0] = r
        require(not is_good(A, B), "death_profile hit an included state")
        if 24 % B == 0:
            leaves[B] = leaves.get(B, 0) + 1
            return
        kids = children(A, B, c_of(r, Y), Y, a)
        if not kids:
            range_leaves[0] += 1
            return
        for (tup, Cn, Bn, Yn, an) in kids:
            rec(Cn, Bn, r + 1, Yn, an)

    roots = initial_children(P, q)
    for (tup, Cn, Bn, Y, a) in roots:
        rec(Cn, Bn, 1, Y, a)
    return len(roots), nodes[0], range_leaves[0], sorted(leaves.items()), maxdepth[0]


def section_v7():
    for s in HINT_FIVE:
        P, q = parse(s)
        nroots, nodes, rl, lv, md = death_profile(P, q)
        print("[V7] %-10s first-block children %d, tree nodes %d, range-failure leaves %d, "
              "den|24 leaves (den:count) %s, deepest level %d" % (s, nroots, nodes, rl, lv, md))


# ---------------------------------------------------------------------------
# V8: denominator rows
# ---------------------------------------------------------------------------

def row(q, D=4):
    eng = Engine(D)
    exc = []
    und = []
    inc = 0
    for P in fractions_with_den(q):
        s = eng.classify(P, q)
        if s == "E":
            exc.append(P)
        elif s == "U":
            und.append(P)
        else:
            inc += 1
    return inc, exc, und


def section_v8(full):
    rows = [1024, 1536, 2048, 3072, 4096, 6144, 8192, 12288, 16384, 24576]
    if full:
        rows += [32768, 49152]
    expect_exc = {1536: [917], 3072: [1801], 6144: [3667], 12288: [7285]}
    for q in rows:
        inc, exc, und = row(q)
        require(len(und) == 0, "V8 undecided at q=%d" % q)
        require(exc == expect_exc.get(q, []), "V8 row q=%d exclusions changed: %s" % (q, exc))
        print("[V8] q=%-6d Included %4d  Excluded %d %s  Undecided 0" % (q, inc, len(exc), exc))


# ---------------------------------------------------------------------------
# Forced-window pullbacks (Neon Pullback Laws 1 and 2, re-derived and re-checked here)
# ---------------------------------------------------------------------------
# f in W6 = [281/480, 47/80]  : the only live first block is (p0, m3) = (4, 6),  f = 7/12 + w/48,  w in [1/10, 1/5]
# f in W7 = (341/576, 19/32)  : the only live first block is (p0, m3) = (4, 7),  f = 33/56 + w/56, w in (11/72, 1/4)
# Hence f in S  <=>  the level-1 state w (prefix (2,2,m3)) is alive.  A dead rational state w gives an excluded f.

WINDOWS = {
    6: (Fraction(1, 10), Fraction(1, 5), True, Fraction(7, 12), 48),
    7: (Fraction(11, 72), Fraction(1, 4), False, Fraction(33, 56), 56),
}


def window_f(m3, w):
    lo, hi, closed, base, den = WINDOWS[m3]
    return base + w / den


def prefix_state(m3):
    a = 2
    Y = 0
    for m in (2, 2, m3):
        a *= m
        Y = add_Y(Y, a)
    return Y, cap(a)


def window_dead(m3, Blo, Bhi, D=6):
    """Dead rational level-1 states w = A/B (Blo <= B <= Bhi) in the forced window of prefix (2,2,m3)."""
    lo, hi, closed, base, den = WINDOWS[m3]
    Y, a = prefix_state(m3)
    eng = Engine(D)
    dead = []
    for B in range(Blo, Bhi + 1):
        for A in range(1, B):
            w = Fraction(A, B)
            if gcd(A, B) != 1:
                continue
            inside = (lo <= w <= hi) if closed else (lo < w < hi)
            if not inside:
                continue
            s = eng.status(A, B, 1, Y, a)
            if s == "E":
                dead.append((A, B))
            elif s == "U":
                raise RuntimeError("window_dead: undecided state %d/%d" % (A, B))
    return dead


def in_zone(A, B):
    """U = A/B lies in the allowed zone G_0 = union_{b0>=2} (1/b0, 5/(4 b0)) (odd r, c = 1)."""
    lo = B // A + 1
    hi = (5 * B - 1) // (4 * A)
    return max(2, lo) <= hi


def pulled_back_ok(m3, A, B):
    """Direct re-certification of the pulled-back f: engine status E, Neon EXCLUDED, and f in the forced window."""
    lo, hi, closed, base, den = WINDOWS[m3]
    f = window_f(m3, Fraction(A, B))
    P, q = f.numerator, f.denominator
    require(2 * P > q and 8 * P < 5 * q, "pullback f out of range")
    fw_lo = base + lo / den
    fw_hi = base + hi / den
    require((fw_lo <= f <= fw_hi) if closed else (fw_lo < f < fw_hi), "pullback f outside forced window")
    # the forced-block claim: exactly one live-range first block (p0, m3) = (4, m3)
    live = []
    for (tup, Cn, Bn, Y, a) in initial_children(P, q):
        if in_zone(Cn, Bn):
            live.append(tup)
    require(len(live) >= 1 and all(t[2] == m3 and t[0] * t[1] == 4 for t in live),
            "forced-block structure fails for %d/%d: %s" % (P, q, live))
    require(Engine(6).classify(P, q) == "E", "pullback f not excluded by engine: %d/%d" % (P, q))
    res = neon_module().classify_rational_sound(f, max_depth=6)
    require(res[0] != "INCLUDED", "pullback f classified INCLUDED by Neon: %d/%d" % (P, q))
    return (P, q, res[0] == "EXCLUDED")


WINDOW_DEAD_6 = ['1/6', '1/8', '3/16', '7/36', '5/48', '9/56', '9/64', '13/72', '13/96', '19/96', '55/288', '55/336', '103/576', '113/576', '115/576', '169/864', '227/1152', '229/1152', '307/1536', '337/1728', '457/2304']
WINDOW_DEAD_7 = ['1/6', '3/16', '5/24', '7/30', '7/36', '9/40', '11/48', '9/56', '13/60', '13/72', '19/80', '19/96', '23/96', '29/120', '39/160', '59/240', '55/288', '55/336', '103/480', '113/480', '119/480', '103/576', '113/576', '115/576', '169/720', '169/864', '227/960', '229/960', '233/960', '227/1152', '229/1152', '307/1280', '337/1440', '307/1536', '337/1728', '457/1920', '457/2304', '677/2880', '677/3456', '911/3840', '911/4608']
WINDOW_BMAX = {6: 3000, 7: 6000}   # complete census bound for the stored lists, per window


def section_v11(full):
    bcheck = 1600 if full else 800
    pulled = []
    for m3, stored in ((6, WINDOW_DEAD_6), (7, WINDOW_DEAD_7)):
        st = [parse(s) for s in stored]
        census = window_dead(m3, 2, bcheck)
        expect = [x for x in st if x[1] <= bcheck]
        require(sorted(census, key=lambda t: (t[1], t[0])) == sorted(expect, key=lambda t: (t[1], t[0])),
                "V11 window census mismatch for m3=%d: %s" % (m3, fl(census)))
        for (A, B) in st:
            eng_d = Engine(6)
            Y, a = prefix_state(m3)
            require(eng_d.status(A, B, 1, Y, a) == "E", "V11 stored dead state not dead: %d/%d" % (A, B))
            pulled.append((m3, A, B, pulled_back_ok(m3, A, B)))
    big = max(p[3][1] for p in pulled)
    neon_ex = sum(1 for p in pulled if p[3][2])
    print("[V11] forced windows W6=[281/480,47/80] (m3=6), W7=(341/576,19/32) (m3=7): complete level-1 census B<=%d "
          "equals the stored lists; %d dead states in total (complete to B<=%s), each re-certified through the pulled-back f "
          "(engine EXCLUDED, forced first block, Neon never INCLUDED and EXCLUDED for %d); largest pulled-back "
          "denominator q = %d" % (bcheck, len(pulled), "6:%d,7:%d" % (WINDOW_BMAX[6], WINDOW_BMAX[7]), neon_ex, big))
    for m3 in (6, 7):
        L = [(A, B) for (m, A, B, f) in pulled if m == m3]
        print("[V11]  m3=%d dead w (%d): %s" % (m3, len(L), fl(L)))
    new_pulled = sorted(set((p[3][0], p[3][1]) for p in pulled) - set(parse(s) for s in EXPECTED_LE200 + WAVE1_LARGE),
                        key=lambda t: (t[1], t[0]))
    print("[V11]  pulled-back excluded f not in the Wave-1 roster: %d" % len(new_pulled))
    # budget profile of the dead states (delta = least D with engine status E at level 1)
    prof = {}
    for (m3, A, B, f) in pulled:
        Y, a = prefix_state(m3)
        d = None
        for D in range(0, 9):
            if Engine(D).status(A, B, 1, Y, a) == "E":
                d = D
                break
        require(d is not None, "V11 budget profile: state %d/%d not dead within D<=8" % (A, B))
        prof[(m3, d)] = prof.get((m3, d), 0) + 1
    print("[V11]  budget profile (m3, delta) -> #dead states: %s" % sorted(prof.items()))
    return pulled


def section_v12(pulled):
    """Union roster of certified excluded rationals and its certificate-depth profile."""
    wave1 = set(parse(s) for s in EXPECTED_LE200 + WAVE1_LARGE)
    scan_new = set(parse(s) for s in NEW_EXCLUSIONS)
    win = set((p[3][0], p[3][1]) for p in pulled)
    union = wave1 | scan_new | win
    prof = {}
    for (P, q) in sorted(union, key=lambda t: (t[1], t[0])):
        d = cert_depth(P, q)
        prof[d] = prof.get(d, 0) + 1
    maxq = max(q for (P, q) in union)
    print("[V12] roster: Wave-1 %d, full-sweep NEW %d, window-pulled %d (of which %d outside Wave-1 and %d outside "
          "both Wave-1 and the sweep list); distinct union %d; largest denominator %d"
          % (len(wave1), len(scan_new), len(win), len(win - wave1), len(win - wave1 - scan_new), len(union), maxq))
    print("[V12] certificate-budget profile of the union (delta -> count): %s" % sorted(prof.items()))
    pv2 = {}
    for (P, q) in union:
        key = 0
        n = q
        for pr in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            if n % pr == 0:
                key += 1
        pv2[v2(q)] = pv2.get(v2(q), 0) + 1
    print("[V12] 2-adic valuation profile of the denominators (v2 -> count): %s" % sorted(pv2.items()))
    odd_parts = {}
    for (P, q) in union:
        m = q
        while m % 2 == 0:
            m //= 2
        odd_parts[m] = odd_parts.get(m, 0) + 1
    print("[V12] odd parts of the denominators (odd part -> count): %s" % sorted(odd_parts.items()))


# ---------------------------------------------------------------------------
# V10 (--full)
# ---------------------------------------------------------------------------

def section_v10():
    inc, exc, und = partition(8, 2, 1200)
    require(inc == 54698 and len(exc) == 29 and len(und) == 0,
            "V10 q<=1200 partition mismatch: %d/%d/%d" % (inc, len(exc), len(und)))
    print("[V10] q<=1200 (depth budget 8): Included %d / Excluded %d / Undecided %d; excluded = %s"
          % (inc, len(exc), len(und), fl(exc)))
    inc2, exc2, und2 = partition(5, 1201, 8192, keep=lambda q: is_smooth(q, (2, 3, 5, 7)))
    require(len(und2) == 0, "V10 smooth sweep has undecided")
    got = set(exc2)
    expect = set(parse(s) for s in WAVE1_LARGE + NEW_EXCLUSIONS
                 if 1200 < parse(s)[1] <= 8192 and is_smooth(parse(s)[1], (2, 3, 5, 7)))
    require(got == expect, "V10 smooth sweep exclusions differ: %s" % fl(sorted(got ^ expect)))
    print("[V10] 7-smooth q in [1201, 8192] (depth budget 5): Included %d / Excluded %d / Undecided 0; "
          "excluded = %s" % (inc2, len(exc2), fl(sorted(exc2, key=lambda t: (t[1], t[0])))))


# ---------------------------------------------------------------------------

def main():
    args = sys.argv[1:]
    if args and args[0] == "--window":
        # reproduce any census block:  --window M LO HI   (M = 6 or 7)
        m3, lo, hi = int(args[1]), int(args[2]), int(args[3])
        L = window_dead(m3, lo, hi)
        print("window m3=%d, %d <= B <= %d: dead states %s" % (m3, lo, hi, fl(L)))
        return
    if args and args[0] == "--sweep":
        # reproduce any denominator sweep:  --sweep MODE D LO HI   (MODE = all | s7 | s13only)
        mode, D, lo, hi = args[1], int(args[2]), int(args[3]), int(args[4])
        if mode == "all":
            keep = None
        elif mode == "s7":
            keep = lambda q: is_smooth(q, (2, 3, 5, 7))
        elif mode == "s13only":
            keep = lambda q: is_smooth(q, (2, 3, 5, 7, 11, 13)) and not is_smooth(q, (2, 3, 5, 7))
        else:
            raise RuntimeError("unknown sweep mode %s" % mode)
        inc, exc, und = partition(D, lo, hi, keep=keep)
        print("sweep mode=%s depth budget %d, %d <= q <= %d: Included %d / Excluded %d / Undecided %d; excluded = %s; "
              "undecided = %s" % (mode, D, lo, hi, inc, len(exc), len(und), fl(exc), fl(und)))
        return
    full = "--full" in args
    section_v1()
    section_v2()
    section_v3()
    section_v4()
    section_v5()
    section_v6()
    section_v7()
    section_v8(full)
    pulled = section_v11(full)
    section_v12(pulled)
    print("[V9] scope: Included = engine reached a universal fixed point (Sol B2.1 / Neon B4.1 criterion); "
          "Excluded = every admissible branch dies by range or by den | 24 (Neon B3.1) within the stated budget; "
          "Undecided = budget exhausted.  These are finite certificates of the stated engines; "
          "cross-model review is not independent human peer review; no digit statistics are used.")
    if full:
        section_v10()
    print("ALL PHASE 48 LANE W2-B-INF CHECKS PASSED (exact int/Fraction only, zero floats, zero asserts).")


if __name__ == "__main__":
    main()
