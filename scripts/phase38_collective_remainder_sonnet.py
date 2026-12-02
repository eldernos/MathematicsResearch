#!/usr/bin/env python3
"""Phase 38 / Wave I / Track E (Sonnet): exact certificates for the collective-remainder note.

Standard library only.  No floating-point literals, no ``float()``, no ``math`` import: every
proof-relevant comparison is an exact integer / ``Fraction`` comparison.  Shannon entropies are
never evaluated; instead every entropy inequality H(A) <= H(B) + log m is checked in its
*exponentiated* integer form  E(A) <= m^N E(B)  with  E(counts) = N^N / prod(n_w^n_w)
(= exp(N * empirical entropy) for N samples).

Evidence labels used in the output (see notes/phase38/w1-collective-remainder-sonnet.md):
  [exact]   exhaustive or exact-arithmetic verification of a finite statement that the note
            uses as a lemma (e.g. the carry-reconstruction map is a function).
  [finite]  a finite measurement / certificate on an explicit prefix; NOT an asymptotic claim.
  [encl]    exact rational enclosure.

Cross-model review is not independent human peer review.  Run:  python -B scripts/phase38_collective_remainder_sonnet.py
"""
from fractions import Fraction
import itertools
import sys

COUNT = {"exact": 0, "finite": 0, "encl": 0}


def ok(kind, cond, msg):
    COUNT[kind] += 1
    if not cond:
        print("FAIL [%s] %s" % (kind, msg))
        sys.exit(1)


def banner(s):
    print("\n== %s ==" % s)


# ---------------------------------------------------------------------------------------------
# basic exact digit machinery
# ---------------------------------------------------------------------------------------------

def frac(x):
    """Fractional part of a Fraction (floor convention)."""
    return x - (x.numerator // x.denominator)


def digits(x, b, n):
    """First n base-b digits of frac(x), x a Fraction (greedy / floor convention)."""
    t = frac(x)
    out = []
    for _ in range(n):
        t *= b
        d = t.numerator // t.denominator
        out.append(d)
        t -= d
    return out


class Lcg:
    """Deterministic pseudo-random integers (no random module state, reproducible)."""

    def __init__(self, seed):
        self.s = seed

    def nxt(self, m):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 20) % m


def isqrt(n):
    """Exact integer square root (Newton), no math import."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def expent(counts):
    """(num, den) with exp(N*H) = num/den, N = sum(counts)."""
    n = sum(counts)
    num = n ** n
    den = 1
    for c in counts:
        den *= c ** c
    return num, den


def window_counts(ds, L, starts):
    cnt = {}
    for i in starts:
        w = tuple(ds[i:i + L])
        cnt[w] = cnt.get(w, 0) + 1
    return list(cnt.values())


def ent_le(cA, cB, m, N):
    """exp(N H(A)) <= m^N * exp(N H(B)) for count lists cA, cB (both of total N)."""
    nA, dA = expent(cA)
    nB, dB = expent(cB)
    return nA * dB <= (m ** N) * nB * dA


# ---------------------------------------------------------------------------------------------
# Section A. Carry reconstruction (Lemma 2.1 / 2.2 of the note)
# ---------------------------------------------------------------------------------------------

def add_window(y, z, c, b):
    """Add digit windows y+z (+ carry c entering at the right end) -> (x window, carry out left)."""
    L = len(y)
    x = [0] * L
    for n in range(L - 1, -1, -1):
        s = y[n] + z[n] + c
        x[n] = s % b
        c = s // b
    return tuple(x), c


def recon_y(x, z, c, b):
    """Recover y window from (x, z, carry-in at the right end)."""
    L = len(x)
    y = [0] * L
    for n in range(L - 1, -1, -1):
        y[n] = (x[n] - z[n] - c) % b
        c = (y[n] + z[n] + c) // b
    return tuple(y)


def section_A():
    banner("A. finite-state addition: carry reconstruction")
    # A1: exhaustive: y-window is a function of (x-window, z-window, one carry bit)
    for b, L in ((2, 7), (3, 4), (4, 3), (5, 3)):
        words = list(itertools.product(range(b), repeat=L))
        n_checked = 0
        for y in words:
            for z in words:
                for c in (0, 1):
                    x, _ = add_window(y, z, c, b)
                    ok("exact", recon_y(x, z, c, b) == y, "reconstruction b=%d L=%d" % (b, L))
                    n_checked += 1
        print("  A1  b=%d L=%d: reconstructed y from (x,z,carry bit) for all %d triples" % (b, L, n_checked))
    # A2: multi-operand: m=3 operands (y, z1, z2, z3): carry in [0,m]
    for b, L in ((2, 4), (3, 3)):
        words = list(itertools.product(range(b), repeat=L))
        m = 3
        for y in words:
            for zs in itertools.product(words, repeat=m):
                for c in range(m + 1):
                    cc = c
                    x = [0] * L
                    for n in range(L - 1, -1, -1):
                        s = y[n] + sum(zz[n] for zz in zs) + cc
                        x[n] = s % b
                        cc = s // b
                        ok("exact", 0 <= cc <= m, "carry bound m")
                    # reconstruct y
                    cc = c
                    yy = [0] * L
                    for n in range(L - 1, -1, -1):
                        yy[n] = (x[n] - sum(zz[n] for zz in zs) - cc) % b
                        cc = (yy[n] + sum(zz[n] for zz in zs) + cc) // b
                    ok("exact", tuple(yy) == y, "multi-operand reconstruction")
        print("  A2  b=%d L=%d m=3: y recovered from (x, z1..z3, carry in [0,3]); carries stay in [0,3]" % (b, L))
    # A3: the carry of the *real* sum equals the transducer carry (exact Fractions)
    rng = Lcg(20381201)
    tested = 0
    for _ in range(60):
        b = (2, 3, 5)[rng.nxt(3)]
        dy, dz = 1 + rng.nxt(180), 1 + rng.nxt(180)
        y = Fraction(rng.nxt(dy * 3), dy)
        z = Fraction(rng.nxt(dz * 3), dz)
        x = y + z
        n = 70
        yd, zd, xd = digits(y, b, n + 2), digits(z, b, n + 2), digits(x, b, n + 2)
        for k in range(n):
            ty, tz = frac(y * b ** (k + 1)), frac(z * b ** (k + 1))
            eps_next = 1 if ty + tz >= 1 else 0
            ty0, tz0 = frac(y * b ** k), frac(z * b ** k)
            eps = 1 if ty0 + tz0 >= 1 else 0
            s = yd[k] + zd[k] + eps_next
            ok("exact", xd[k] == s % b and eps == (1 if s >= b else 0), "real carry = transducer carry")
            tested += 1
    print("  A3  real-number carry eps_n=[{b^n y}+{b^n z}>=1] matches digit recursion at %d positions" % tested)
    # A4: borrow encoding for x-y: window determined by (mismatch pattern, nonzero values, borrow bit)
    for b, L in ((2, 6), (3, 4)):
        words = list(itertools.product(range(b), repeat=L))
        seen = {}
        for x in words:
            for y in words:
                for beta in (0, 1):
                    d = []
                    bb = beta
                    for n in range(L - 1, -1, -1):
                        u = x[n] - y[n]
                        d.append((u - bb) % b)
                        bb = 1 if (u - bb) < 0 else 0
                    d = tuple(reversed(d))
                    key = (tuple(1 if x[n] != y[n] else 0 for n in range(L)),
                           tuple(x[n] - y[n] for n in range(L) if x[n] != y[n]), beta)
                    if key in seen:
                        ok("exact", seen[key] == d, "difference window function of (pattern, values, borrow)")
                    seen[key] = d
        print("  A4  b=%d L=%d: window of x-y is a function of (mismatch pattern, mismatch values, borrow bit)" % (b, L))


# ---------------------------------------------------------------------------------------------
# Section B. exponentiated entropy inequality on explicit rationals (Theorem 3.1 finite form)
# ---------------------------------------------------------------------------------------------

def section_B():
    banner("B. exponentiated block-entropy inequalities on explicit sums (all roles, moving windows)")
    rng = Lcg(77)
    checks = 0
    for trial in range(40):
        b = (2, 2, 3, 4)[rng.nxt(4)]
        dy, dz = 1 + rng.nxt(400), 1 + rng.nxt(400)
        y = Fraction(rng.nxt(dy), dy)
        z = Fraction(rng.nxt(dz), dz)
        x = y + z
        D = 140
        yd, zd, xd = digits(y, b, D), digits(z, b, D), digits(x, b, D)
        for L in (1, 2, 3, 4):
            for (M, N) in ((0, 60), (0, 100), (25, 60), (40, 90)):
                starts = range(M, M + N)
                cx = window_counts(xd, L, starts)
                cy = window_counts(yd, L, starts)
                cz = window_counts(zd, L, starts)
                # H(y) <= H(x)+H(z)+log 2 : exp(N H(y)) <= 2^N exp(N H(x)) exp(N H(z)).
                nx, dx = expent(cx)
                ny, dyy = expent(cy)
                nz, dz2 = expent(cz)
                for (A, B, C) in (((ny, dyy), (nx, dx), (nz, dz2)),
                                  ((nx, dx), (ny, dyy), (nz, dz2)),
                                  ((nz, dz2), (nx, dx), (ny, dyy))):
                    ok("exact", A[0] * B[1] * C[1] <= (2 ** N) * B[0] * C[0] * A[1],
                       "triangle b=%d L=%d window=(%d,%d)" % (b, L, M, N))
                    checks += 1
    print("  B1  %d exact triangle checks  E(a) <= 2^N E(b) E(c)  for x=y+z in all three roles" % checks)
    # multi-operand: x = y + z1 + z2 ; H(y) <= H(x) + H(z1,z2) + log 3
    checks = 0
    for trial in range(25):
        b = (2, 3)[rng.nxt(2)]
        parts = []
        for _ in range(3):
            d = 1 + rng.nxt(300)
            parts.append(Fraction(rng.nxt(d), d))
        y, z1, z2 = parts
        x = y + z1 + z2
        D = 120
        yd, xd, z1d, z2d = (digits(t, b, D) for t in (y, x, z1, z2))
        for L in (1, 2, 3):
            N = 70
            starts = range(0, N)
            cx = window_counts(xd, L, starts)
            cy = window_counts(yd, L, starts)
            joint = {}
            for i in starts:
                w = (tuple(z1d[i:i + L]), tuple(z2d[i:i + L]))
                joint[w] = joint.get(w, 0) + 1
            cj = list(joint.values())
            nx, dx = expent(cx)
            ny, dyy = expent(cy)
            nj, dj = expent(cj)
            ok("exact", ny * dx * dj <= (3 ** N) * nx * nj * dyy, "multi-operand entropy")
            ok("exact", nx * dyy * dj <= (3 ** N) * ny * nj * dx, "multi-operand entropy (x from y)")
            checks += 2
    print("  B2  %d exact multi-operand checks  E(y) <= 3^N E(x) E(z1,z2)  (carry alphabet {0,1,2})" % checks)
    # rational-affine conditional bound (Lemma 2.3): group by z-window, count distinct z'-windows
    def orbit_data(r, b):
        t, seen, i = frac(r), {}, 0
        while t not in seen:
            seen[t] = i
            t = frac(t * b)
            i += 1
        pre = seen[t]
        return pre, i - pre

    cases = [(2, 3, 1, Fraction(0)), (2, 1, 3, Fraction(0)), (2, 2, 3, Fraction(1, 3)),
             (2, 1, 1, Fraction(1, 3)), (2, 5, 2, Fraction(1, 5)), (3, 2, 1, Fraction(1, 4))]
    for (b, p, d, r) in cases:
        pre, per = orbit_data(r, b)
        K = p * d * 2 * (per + pre + 1)
        M = 13 if b == 2 else 9
        L = 4
        groups = {}
        for k in range(b ** M):
            z = Fraction(k, b ** M)
            zp = frac(Fraction(p, d) * z + r)
            zd, zpd = digits(z, b, M), digits(zp, b, M)
            for i in range(0, M - L - 1):
                groups.setdefault((tuple(zd[i:i + L]), ), set()).add(tuple(zpd[i:i + L]))
        worst = max(len(v) for v in groups.values())
        ok("exact", worst <= K, "affine conditional bound b=%d p/d=%d/%d r=%s" % (b, p, d, r))
        print("  B3  b=%d z'=(%d/%d)z+%s: max #z'-windows per z-window = %d <= K = %d" % (b, p, d, r, worst, K))


# ---------------------------------------------------------------------------------------------
# Section C. discrepancy vs cylinder total variation  D_N <= TV(P^q_N, U_q) + 2 b^{-q}
# ---------------------------------------------------------------------------------------------

def extreme_discrepancy(pts, N):
    cand = sorted(set(pts) | {Fraction(0), Fraction(1)})
    best = Fraction(0)
    for a in cand:
        for c in cand:
            if c < a:
                continue
            for lo_closed in (True, False):
                for hi_closed in (True, False):
                    if a == c and not (lo_closed and hi_closed):
                        continue
                    cnt = 0
                    for t in pts:
                        if (t > a or (lo_closed and t == a)) and (t < c or (hi_closed and t == c)):
                            cnt += 1
                    diff = abs(Fraction(cnt, N) - (c - a))
                    if diff > best:
                        best = diff
    return best


def section_C():
    banner("C. extreme discrepancy <= cylinder TV + 2 b^-q (exact)")
    rng = Lcg(4242)
    done = 0
    for trial in range(18):
        b = (2, 3)[rng.nxt(2)]
        d = 3 + rng.nxt(60)
        z = Fraction(1 + rng.nxt(d - 1), d)
        N = 26
        pts = [frac(z * b ** i) for i in range(N)]
        D = extreme_discrepancy(pts, N)
        dz = digits(z, b, N + 6)
        for q in (1, 2, 3):
            cnt = {}
            for i in range(N):
                cnt[tuple(dz[i:i + q])] = cnt.get(tuple(dz[i:i + q]), 0) + 1
            tv = Fraction(0)
            for w in itertools.product(range(b), repeat=q):
                tv += abs(Fraction(cnt.get(w, 0), N) - Fraction(1, b ** q))
            tv /= 2
            ok("exact", D <= tv + Fraction(2, b ** q), "D <= TV + 2b^-q (b=%d z=%s q=%d)" % (b, z, q))
            done += 1
    print("  C1  %d exact checks of D_N(z) <= TV(P_N^q, U_q) + 2 b^{-q}" % done)


# ---------------------------------------------------------------------------------------------
# Section D. nested normal decompositions (E7)
# ---------------------------------------------------------------------------------------------

def cr06_zero_cells(M):
    """CR-06 test (b=2, p=3).  M: dict m -> rational coefficient.  Returns zero cells u in [S,3S)."""
    S = max(M)
    zero = []
    for u in range(S, 3 * S):
        H = Fraction(0)
        for m, a in M.items():
            j = 0
            while m * 3 ** (j + 1) <= u:
                j += 1
            H += Fraction(a * (-1) ** m, m * 3 ** j)
        if H == 0:
            zero.append(u)
    return zero


def section_D():
    banner("D. nested decompositions: CR-07 blocks, SY-08 rational-target tails, packing")
    # D1: CR-06 on the three-resonance
    zc = cr06_zero_cells({20: 1, 28: 1, 35: 1})
    ok("exact", 84 in zc, "T20+T28+T35 has zero cell u=84 (CR-06)")
    ok("exact", len(zc) == 21 and zc[0] == 84 and zc[-1] == 104, "zero cells are exactly u=84..104")
    print("  D1  T20+T28+T35: zero cells u=84..104 (%d of 70); CR-04 atom weight R/((p-1)S) = %s"
          % (len(zc), Fraction(len(zc), 2 * 35)))
    # D2: consecutive CR-07 blocks (3 does not divide m): all pass the exact CR-06 normality test
    total = bad = 0
    for K in range(0, 22):
        for K2 in range(K + 1, 38):
            M = {m: 1 for m in range(K + 1, K2 + 1) if m % 3}
            if not M:
                continue
            total += 1
            if cr06_zero_cells(M):
                bad += 1
    ok("finite", bad == 0, "a consecutive CR-07 block failed the CR-06 test")
    print("  D2  CR-07 consecutive blocks sum_{K<m<=K', 3 !| m} T_m, 0<=K<22, K<K'<38: %d blocks, %d fail CR-06" % (total, bad))
    # D2b: ordered partial sums (CR-07 as stated)
    for K in range(1, 40):
        M = {m: 1 for m in range(1, K + 1) if m % 3}
        if M:
            ok("exact", not cr06_zero_cells(M), "ordered partial sum")
    # D3: SY-08 style rational target R=1, b=2: interval arithmetic for e_m = R - sum c_i alpha_i
    def alpha_enc(b, p, terms=2):
        s = Fraction(0)
        for k in range(1, terms + 1):
            s += Fraction(1, p ** k * b ** (p ** k))
        tail = 2 * Fraction(1, p ** (terms + 1) * b ** (p ** (terms + 1)))
        return s, s + tail

    primes = [3, 5, 7, 11, 13, 17, 19, 23]
    e_lo = e_hi = Fraction(1)
    for i, p in enumerate(primes, 1):
        a_lo, a_hi = alpha_enc(2, p)
        e_mid = (e_lo + e_hi) / 2
        c = e_mid / (2 * (a_lo + a_hi) / 2)  # about e/(2 alpha): strictly inside (e/(3a), 2e/(3a))
        # new remainder e' = e - c alpha ; interval arithmetic with c fixed rational
        n_lo, n_hi = e_lo - c * a_hi, e_hi - c * a_lo
        ok("encl", n_lo > 0 and n_hi < e_hi, "remainder positive and decreasing")
        e_lo, e_hi = n_lo, n_hi
        ok("encl", e_hi < Fraction(2, 3) ** i * 2, "remainder bound (2/3)^m")
    print("  D3  rational-target decomposition 1 = sum c_i alpha_{2,p_i} (p_i = 3..23): after 8 stages the exact enclosure gives 0 < e_8 < 2(2/3)^8,")
    print("      so |R_m| -> 0 geometrically while (theory) every R_m is binary normal: size is not entropy")
    # D4: support-locked packing: max number of pairwise disjoint subsets of [L] of size >= s is L//s
    L = 8
    best = {}
    for s in (2, 3, 4, 5):
        subs = [mask for mask in range(1 << L) if bin(mask).count("1") >= s]
        memo = {}

        def dfs(used):
            if used in memo:
                return memo[used]
            m = 0
            for mk in subs:
                if mk & used == 0:
                    m = max(m, 1 + dfs(used | mk))
            memo[used] = m
            return m

        best[s] = dfs(0)
        ok("exact", best[s] == L // s, "support-locked packing bound")
    print("  D4  support-locked packing: max #pairwise-disjoint complements of size >= s in [8] = floor(8/s) for s=2..5 (%s)" % best)
    # D5: complementary halves: u=w|even, v=-(w|odd): u-v=w exactly; windows of u have <= b^ceil(L/2) values
    b, D = 3, 400
    rng = Lcg(5)
    w = [rng.nxt(b) for _ in range(D)]
    W = sum(Fraction(w[n], b ** (n + 1)) for n in range(D))
    U = sum(Fraction(w[n], b ** (n + 1)) for n in range(D) if n % 2 == 1)  # digit positions 2,4,..
    V = sum(Fraction(w[n], b ** (n + 1)) for n in range(D) if n % 2 == 0)
    ok("exact", U + V == W, "u + (w|odd) = w exactly")
    ud = digits(U, b, D)
    for L in (2, 4, 6):
        ok("exact", len(set(tuple(ud[i:i + L]) for i in range(0, D - L))) <= b ** ((L + 1) // 2) * 2, "support size of half-support number")
    print("  D5  pair with Dim(u)=Dim(-v)=1/2 and u-v=w: exact identity checked; half-support windows have <= 2 b^ceil(L/2) values")


# ---------------------------------------------------------------------------------------------
# Section E. dense-support zero-entropy constants (E8)
# ---------------------------------------------------------------------------------------------

def smallest_root_bound(num, den, N):
    """smallest integer m>=1 with num/den <= m^N  (i.e. H <= log m)."""
    lo, hi = 1, 2
    while hi ** N * den < num:
        hi *= 2
    lo = 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** N * den >= num:
            hi = mid
        else:
            lo = mid + 1
    return lo


def section_E():
    banner("E. dense-support constants with zero entropy")
    # E1 squarefree constant
    Nmax = 40000
    sf = [1] * (Nmax + 100)
    sf[0] = 0
    q = 2
    while q * q < len(sf):
        for m in range(q * q, len(sf), q * q):
            sf[m] = 0
        q += 1
    seq = sf[1:]
    # sanity: density of squarefree numbers up to Nmax as exact fraction compared to 6/pi^2 bracket 0.6
    dens = Fraction(sum(seq[:Nmax]), Nmax)
    ok("finite", Fraction(3, 5) < dens < Fraction(31, 50), "squarefree density near 6/pi^2")
    N = 30000
    rows = []
    for L in (2, 4, 6, 8, 10, 12, 14):
        cnt = window_counts(seq, L, range(N))
        num, den = expent(cnt)
        m = smallest_root_bound(num, den, N)  # H <= log m
        bits = m.bit_length()
        rows.append((L, len(cnt), m, bits))
    print("  E1  squarefree constant sum_{n sqfree} 2^-n  (digit string = indicator; density %s)" % dens)
    print("      L : distinct words : smallest m with H_L <= log m : bit_length(m)/L  (uniform would be m ~ 2^L)")
    for (L, dist, m, bits) in rows:
        print("      %2d : %5d : %5d : %s" % (L, dist, m, Fraction(bits, L)))
    ok("finite", all(r[3] < r[0] for r in rows[2:]), "squarefree windows have entropy below uniform")
    # normal-like control: de Bruijn-style pseudo-random digits
    rng = Lcg(31337)
    ctrl = [rng.nxt(2) for _ in range(N + 40)]
    cnt = window_counts(ctrl, 12, range(N))
    num, den = expent(cnt)
    m = smallest_root_bound(num, den, N)
    ok("finite", m.bit_length() >= 11, "random control is near-uniform")
    print("      control (pseudo-random bits) L=12: m = %d, bit_length/L = %s" % (m, Fraction(m.bit_length(), 12)))
    # E1b: structural lemma: pattern of the window is determined by the hit residues of squares of primes
    primes = [p for p in range(2, 200) if all(p % r for r in range(2, p) if r * r <= p)]
    L = 10
    for n0 in range(1, 3000):
        pat = tuple(seq[n0 - 1 + i] for i in range(L))
        pat2 = tuple(0 if any((n0 + i) % (p * p) == 0 for p in primes if p * p <= 3000 + L) else 1 for i in range(L))
        ok("exact", pat == pat2, "squarefree window = function of square-of-prime hits")
    print("  E1b window pattern at n is exactly the set of positions hit by prime squares (3000 starts, L=10)")
    # E2 Thue-Morse constant
    tm = [bin(n).count("1") % 2 for n in range(1 << 16)]
    for L in (1, 2, 3, 4, 8, 16, 32):
        pL = len(set(tuple(tm[i:i + L]) for i in range(0, (1 << 16) - L)))
        ok("exact", pL <= 4 * L if L > 1 else pL == 2, "Thue-Morse complexity p(L) <= 4L")
    print("  E2  Thue-Morse constant: factor complexity p(L) <= 4L for L in {2,3,4,8,16,32} on a 2^16 prefix")
    # E3 Sturmian (Fibonacci word)
    a, bw = [0], [0, 1]
    while len(bw) < 120000:
        a, bw = bw, bw + a
    for L in (1, 2, 5, 10, 21, 34):
        pL = len(set(tuple(bw[i:i + L]) for i in range(0, 100000)))
        ok("exact", pL == L + 1, "Sturmian complexity L+1")
    print("  E3  Fibonacci (Sturmian) constant: p(L) = L+1 for L in {1,2,5,10,21,34} (dense support, zero entropy)")
    # E4 bounded-coefficient carry transducer: digit_n = (c_n + carry_n) mod b, carry_n in [0, C]
    rng = Lcg(9)
    for (b, C) in ((2, 5), (3, 7), (10, 12)):
        n = 120
        c = [rng.nxt(C + 1) for _ in range(n)]
        total = sum(Fraction(c[k], b ** (k + 1)) for k in range(n))
        dg = digits(total, b, n + 8)
        carry = 0
        for k in range(n - 1, -1, -1):
            s = c[k] + carry
            ok("exact", 0 <= carry <= C, "carry in [0,C]")
            carry = s // b
        # compare digits: transducer output vs exact digits
        carry = 0
        out = [0] * n
        for k in range(n - 1, -1, -1):
            s = c[k] + carry
            out[k] = s % b
            carry = s // b
        # integer part picks up final carry; fractional digits equal transducer output
        ok("exact", out == dg[:n], "transducer digits = exact digits b=%d C=%d" % (b, C))
    print("  E4  bounded-coefficient series: digits of sum c_n b^-n are produced by a carry transducer with carries in [0,C] (3 radices)")


# ---------------------------------------------------------------------------------------------
# Section F. collective cancellation examples (E9)
# ---------------------------------------------------------------------------------------------

def mobius_upto(n):
    mu = [1] * (n + 1)
    isp = [True] * (n + 1)
    for p in range(2, n + 1):
        if isp[p]:
            for m in range(p, n + 1, p):
                if m > p:
                    isp[m] = False
                mu[m] *= -1
            for m in range(p * p, n + 1, p * p):
                mu[m] = 0
    mu[0] = 0
    return mu


def section_F():
    banner("F. cancellation mechanisms")
    # F1 Moebius-Lambert: sum_n mu(n)/(b^n-1) = 1/b ; split by sign of mu
    n_max = 20000
    mu = mobius_upto(n_max)
    cp = [0] * (n_max + 1)
    cm = [0] * (n_max + 1)
    for d in range(1, n_max + 1):
        if mu[d]:
            for m in range(d, n_max + 1, d):
                if mu[d] == 1:
                    cp[m] += 1
                else:
                    cm[m] += 1
    ok("exact", all(cp[m] - cm[m] == (1 if m == 1 else 0) for m in range(1, n_max + 1)), "c+ - c- = [m=1]")
    for b in (2, 3, 10):
        Np = 40
        S = sum(Fraction(mu[n], b ** n - 1) for n in range(1, Np + 1))
        tail_bound = Fraction(2, (b - 1) * b ** Np)
        ok("encl", abs(S - Fraction(1, b)) <= tail_bound, "Moebius-Lambert enclosure b=%d" % b)
    print("  F1  Moebius-Lambert: coefficient identity #{d|m: mu(d)=1} - #{d|m: mu(d)=-1} = [m=1] for m<=%d; sum mu(n)/(b^n-1) = 1/b enclosed (b=2,3,10)" % n_max)
    # F2 Stoneham pair: U = sum 3^-k 2^(-3^k), V = sum (1-3^-k) 2^(-3^k); U+V = lambda (sparse)
    K = 8
    D = 6000
    U = sum(Fraction(1, 3 ** k * 2 ** (3 ** k)) for k in range(1, K + 1))
    lam = sum(Fraction(1, 2 ** (3 ** k)) for k in range(1, K + 1))
    V = sum(Fraction(3 ** k - 1, 3 ** k * 2 ** (3 ** k)) for k in range(1, K + 1))
    ok("exact", U + V == lam, "Stoneham coefficient identity")
    tail_exp = 3 ** (K + 1)
    ok("encl", tail_exp > D + 100, "truncation beyond prefix")
    ud, vd, ld = digits(U, 2, D), digits(V, 2, D), digits(lam, 2, D)
    ones_lam = sum(ld)
    ok("exact", ones_lam <= K, "lambda has <= K ones in the prefix")
    for L in (1, 2, 3, 4, 5, 6):
        for name, ds in (("U", ud), ("V", vd)):
            cnt = window_counts(ds, L, range(0, D - L))
            tot = D - L
            # all 2^L words occur and none deviates from uniform by more than 1/2 of its mass
            ok("finite", len(cnt) == 2 ** L, "all words occur in %s L=%d" % (name, L))
            mx, mn = max(cnt), min(cnt)
            ok("finite", Fraction(mx, tot) < Fraction(3, 2) * Fraction(1, 2 ** L), "no word overrepresented in %s L=%d" % (name, L))
    # V = lambda - U forces V to be the digit complement of U up to the ones of lambda (Prop E9.1):
    # cancellation of high-entropy components is information-theoretically a complement relation.
    disagree = sum(1 for i in range(D) if ud[i] != vd[i])
    ok("finite", Fraction(disagree, D) > Fraction(9, 10), "V is (nearly) the digit complement of U")
    print("  F2  Stoneham pair (b=2,c=3): U+V = lambda exactly (coefficients 3^-k and 1-3^-k); prefix %d digits: lambda has %d ones, U,V windows (L<=6) all present, within 3/2 of uniform;"
          % (D, ones_lam))
    print("      digits of U and V disagree at a fraction %s of positions: the cancellation IS a digit-complement relation (as it must be, Prop E9.1).  Finite measurement only." % Fraction(disagree, D))
    # F3 Beatty partition: exact complement of Sturmian supports (components deterministic)
    # phi = (1+sqrt5)/2 : floor(n*phi), floor(n*phi^2) via integer arithmetic with isqrt
    A = {(n + isqrt(5 * n * n)) // 2 for n in range(1, 5000)}
    Bs = {(n + isqrt(5 * n * n)) // 2 + n for n in range(1, 5000)}
    top = 4000
    ok("exact", all(((m in A) != (m in Bs)) for m in range(1, top)), "Beatty sets partition the positive integers")
    print("  F3  Beatty partition floor(n phi), floor(n phi^2): disjoint, covering 1..%d (carry-free complementary supports => no cancellation unless components are deterministic)" % (top - 1))


def main():
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    print("\nSUMMARY: %d [exact] + %d [finite] + %d [encl] checks passed; zero floats; exit 0" % (COUNT["exact"], COUNT["finite"], COUNT["encl"]))
    print("Cross-model review is not independent human peer review; finite measurements are not asymptotic claims.")


if __name__ == "__main__":
    main()
