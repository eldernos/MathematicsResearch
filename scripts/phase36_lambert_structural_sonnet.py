#!/usr/bin/env python3
"""Phase 36 Wave I (Sonnet), Tracks B and D: exact structural certificates.

Companion to notes/phase36/w1-lambert-structural-sonnet.md.  Everything that is
labelled a certificate uses exact integers or fractions.Fraction.  Floating
point appears only in lines printed as "finite measurement" and never in an
assertion about a limit.  Run from the repository root:

    python -B scripts/phase36_lambert_structural_sonnet.py

Sections
  A  exact E(4) prefix: carry identities, cut points, zero-run decomposition
  B  Phase 35 coverage optimisation and the transition-floor barrier
  C  packet (balanced) control: exact local laws and window-carry means
  D  zero-entropy raw control (rotation coding)
  E  signed trio X=E(8), Y=2E(64), Z=E_+(8): alignment, borrow, transducer
  F  joint extensions of the two GF-145 controls (exact finite-state checks)
  G  entropy bridge constants
"""

import collections
import itertools
import math
import sys
import time
from fractions import Fraction as Fr

T0 = time.time()
CHECKS = collections.Counter()


def ok(section, condition, message=""):
    assert condition, f"[{section}] {message}"
    CHECKS[section] += 1


# --------------------------------------------------------------------------
# shared exact machinery
# --------------------------------------------------------------------------

def tau_sieve(limit):
    tau = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for m in range(d, limit + 1, d):
            tau[m] += 1
    return tau


def place_bits(length, items):
    """Raw column array: weight w at column col puts one unit at col - e for every set bit e."""
    raw = [0] * (length + 2)
    for col, weight in items:
        e = 0
        while weight:
            if weight & 1:
                raw[col - e] += 1
            weight >>= 1
            e += 1
    return raw


def raw_to_int(raw, length):
    """A = sum_{j=1}^{length} raw[j] 2^(length-j), built layer by layer."""
    total, layer = 0, 1
    while True:
        bits = "".join("1" if raw[j] >= layer else "0" for j in range(1, length + 1))
        if "1" not in bits:
            return total
        total += int(bits, 2)
        layer += 1


def digit_prefix(value_int, length, n):
    """Bits 1..n of value/2^length as a list indexed from 1, and the integer prefix."""
    prefix = value_int >> (length - n)
    bits = bin(prefix)[2:].zfill(n)
    return [0] + [int(ch) for ch in bits], prefix


# --------------------------------------------------------------------------
# A. exact E(4) prefix
# --------------------------------------------------------------------------

def section_a(M=20000):
    sec = "A"
    tau = tau_sieve(M)
    length = 2 * M
    raw = place_bits(length, [(2 * n, tau[n]) for n in range(1, M + 1)])
    n_digits = length - 40
    big = raw_to_int(raw, length)
    low = big >> (length - n_digits)
    high = (big + M) >> (length - n_digits)
    ok(sec, low == high, "enclosure of the digit prefix is unambiguous")
    d, _ = digit_prefix(big, length, n_digits)
    N = n_digits

    # c_N = floor(sum_{i>=1} raw[N+i] 2^-i), exactly, from the retained sources
    tail = 0
    for j in range(N + 1, length + 1):
        tail += raw[j] << (length - j)
    c = [0] * (N + 1)
    c[N] = tail >> (length - N)
    for j in range(N, 0, -1):
        v = raw[j] + c[j] - d[j]
        ok(sec, v >= 0 and v % 2 == 0, f"parity at {j}")
        c[j - 1] = v // 2
        ok(sec, c[j - 1] == (raw[j] + c[j]) // 2 and d[j] == (raw[j] + c[j]) % 2)
    ok(sec, c[0] == 0, "floor E(4) = 0")

    # c_j is the floor of the geometric tail (exact integer arithmetic) at sampled columns
    for j in range(5, N - 5, 997):
        top = length
        s = 0
        for i in range(j + 1, top + 1):
            s += raw[i] << (top - i)
        ok(sec, s >> (top - j) == c[j], f"carry is floor of tail at {j}")

    # interval identity  sum R = sum d + sum_{u<=i<v} c_i + c_u - c_v
    for u, v in ((0, N), (100, 5000), (7, 12345)):
        lhs = sum(raw[u + 1:v + 1])
        rhs = sum(d[u + 1:v + 1]) + sum(c[u:v]) + c[u] - c[v]
        ok(sec, lhs == rhs)

    # Z-block (carry-free cut point) decomposition: digits of a block are the binary
    # expansion of its raw value V = sum 2^(m-i) R_{j+i} < 2^m
    cuts = [j for j in range(N + 1) if c[j] == 0]
    for j, jj in zip(cuts, cuts[1:]):
        m = jj - j
        value = sum(raw[j + i] << (m - i) for i in range(1, m + 1))
        word = int("".join(str(x) for x in d[j + 1:jj + 1]), 2)
        ok(sec, value == word and value < (1 << m), f"block ({j},{jj}]")
    blocks = len(cuts) - 1

    # zero-run structure: after the first carry-free column of a run, raw is empty
    runs_checked = 0
    j = 1
    while j <= N:
        if d[j] == 0:
            k = j
            while k + 1 <= N and d[k + 1] == 0:
                k += 1
            p, m = j - 1, k - j + 1          # run occupies digits p+1..p+m
            if k < N - 2 and p >= 1:
                first = next((i for i in range(p, p + m + 1) if c[i] == 0), None)
                if first is not None:
                    ok(sec, all(raw[i] == 0 for i in range(first + 1, p + m + 1)),
                       "free suffix has empty raw columns")
                else:
                    total = sum(raw[p + 1:p + m + 1])
                    ok(sec, total == sum(c[p:p + m]) + c[p] - c[p + m] and total >= m - c[p + m] + c[p] - c[p] + 0,
                       "carry-active run mass balance")
                runs_checked += 1
            j = k + 1
        else:
            j += 1

    # exact aggregate identity and the refinement P(c=0) = 1 - E c + E (c-1)_+
    total_raw = sum(raw[1:N + 1])
    ok(sec, total_raw == sum(d[1:]) + sum(c[0:N]) - c[N])
    count_c = collections.Counter(c[1:N + 1])
    e_c = Fr(sum(c[1:N + 1]), N)
    excess = Fr(sum(max(x - 1, 0) for x in c[1:N + 1]), N)
    ok(sec, Fr(count_c[0], N) == 1 - e_c + excess)

    # refined accounting: P(c_j=0, d_{j+1}=0) = 1 - rho_N + delta + B exactly on the prefix,
    # with delta = E (c-1)_+ and B = P(c_j >= 1, d_{j+1} = 1)  (rho_N = prefix raw mean)
    Bcount = sum(1 for j in range(1, N) if c[j] >= 1 and d[j + 1] == 1)
    free = sum(1 for j in range(1, N) if c[j] == 0 and d[j + 1] == 0)
    d_total = sum(d[2:N + 1])                      # ones among d_2..d_N
    ok(sec, free + Bcount + sum(1 for j in range(1, N) if c[j] >= 1 and d[j + 1] == 0)
       + sum(1 for j in range(1, N) if c[j] == 0 and d[j + 1] == 1) == N - 1)
    ok(sec, sum(1 for j in range(1, N) if d[j + 1] == 1) == d_total)
    # finite measurements (never used for a limit)
    f1 = sum(d[1:]) / N
    occupied24 = sum(1 for j in range(1, N - 24) if any(raw[j + 1:j + 25])) / (N - 25)
    t01 = sum(1 for j in range(1, N) if d[j] == 0 and d[j + 1] == 1) / N
    print(f"[A] finite measurement E(4), N={N}: f1={f1:.4f}, E c={float(e_c):.4f}, "
          f"P(c>0)={1 - count_c[0] / N:.4f}, max c={max(c)}, max R={max(raw[1:N+1])}")
    print(f"[A] finite measurement: B=P(c>=1,next digit 1)={Bcount / N:.4f}, delta=E(c-1)_+={float(excess):.4f}, "
          f"P(c=0,next digit 0)={free / N:.4f} versus 1-rho+delta+B={1 - total_raw / N + float(excess) + Bcount / N:.4f}")
    print(f"[A] finite measurement: Var R={sum(r*r for r in raw[1:N+1])/N-(total_raw/N)**2:.4f} "
          f"(Poisson comparison {1.339109/2:.4f}), occupied 24-windows={occupied24:.4f}, "
          f"01-frequency={t01:.4f}, blocks={blocks}, runs={runs_checked}")
    return d, raw, c


# --------------------------------------------------------------------------
# B. coverage optimisation and the transition-floor barrier
# --------------------------------------------------------------------------

RHO_UP = Fr(669558, 10**6)           # C/2 enclosure upper endpoint used in Phase 35
KEPT = 1 - Fr(1, 1024) - Fr(8, 2304) - Fr(1, 10**6)
S_FAC = Fr(216, 215)
FLOOR = Fr(37, 5000)


def coverage(width, cap):
    w = [min(2 * i - 1, 2 * (width - i) + 1, cap) for i in range(1, width + 1)]
    for h in range(1, width + 2):                      # displacement loss <= h^2
        ok("B", sum(w[:h]) <= h * h and sum(w[-h:]) <= h * h)
    mass, diag = sum(w), sum(x * x for x in w)
    numerator = KEPT * mass - 8
    if numerator <= 0:
        return Fr(0)
    return numerator * numerator / (2 * diag + S_FAC * mass * mass)


def periodic_discrepancy(n):
    """Exact sup over arcs of (orbit mass - length) for the orbit of 1/(2^n-1), n points."""
    mod = (1 << n) - 1
    best = 0
    for i in range(n):
        for t in range(1, n + 1):
            idx = (i + t - 1) % n
            length = (1 << idx) - (1 << i)
            if idx < i:
                length += mod
            numerator = t * mod - n * length
            if numerator > best:
                best = numerator
    return Fr(best, n * mod)


def section_b():
    sec = "B"
    # (i) the Phase 35 ramp-with-cap family is exhausted at (G, cap) = (24, 20)
    best = max(((coverage(g, cap) - RHO_UP) / (g - 1), g, cap)
               for g in range(8, 80) for cap in range(1, g + 1))
    ok(sec, best[1:] == (24, 20), f"optimum {best}")
    ok(sec, best[0] > FLOOR, "optimum rate exceeds 37/5000")
    print(f"[B] best transition rate in the ramp-with-cap family: {float(best[0]):.7f} at G=24 cap=20 "
          f"(coverage {float(coverage(24, 20)):.5f}); Phase 35 floor 37/5000 = {float(FLOOR):.5f}")

    # (ii) arithmetic ceiling of the whole budget route: even perfect coverage cannot give
    # a floor above (1 - rho)/(G-1)
    ceiling24 = (1 - RHO_UP) / 23
    print(f"[B] budget ceiling (1-rho)/23 = {float(ceiling24):.6f}")

    # (iii) periodic barrier: orbit of x = 1/(2^n - 1) has both transition frequencies 1/n
    disc135 = periodic_discrepancy(135)
    published = Fr(9705969, 10240000)
    ok(sec, Fr(1, 135) >= FLOOR, "floor is met by period 135")
    ok(sec, disc135 <= published, "barrier is consistent with the proved bound")
    ok(sec, disc135 > Fr(94, 100), "the 8-phase arc test is sharp up to 0.0079 for this input")
    gap = published - disc135
    # threshold: largest n with discrepancy <= 9/10 (periodic orbits of period n)
    lo, hi = 10, 400
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if periodic_discrepancy(mid) <= Fr(9, 10):
            lo = mid
        else:
            hi = mid
    ok(sec, periodic_discrepancy(lo) <= Fr(9, 10) < periodic_discrepancy(lo + 1))
    prev = [float(periodic_discrepancy(n)) for n in range(lo - 5, lo + 6)]
    ok(sec, all(a <= b + 1e-12 for a, b in zip(prev, prev[1:])), "monotone near threshold")
    print(f"[B] period-135 orbit discrepancy {float(disc135):.6f} vs proved bound {float(published):.6f} "
          f"(gap {float(gap):.6f}); a floor of c <= 1/{lo + 1} = {1 / (lo + 1):.5f} cannot prove 0.9 "
          f"(period {lo + 1} orbit has discrepancy {float(periodic_discrepancy(lo + 1)):.5f})")
    return lo + 1


# --------------------------------------------------------------------------
# C. packet control, exact local laws (k = 2, lengths in {0, 1})
# --------------------------------------------------------------------------

def section_c():
    sec = "C"
    C = Fr(1339109, 10**6)               # inside [1.339103, 1.339116]
    rho, theta = C / 2, (C - 1) / 2
    l1 = C - 1
    l0 = 1 - l1
    # sources j..j+W matter for the window (j, j+W]; each has digit D and length L in {0,1}
    def source_law():
        return [((0, 0), (1 - Fr(1, 2))), ((1, 0), Fr(1, 2) * l0), ((1, 1), Fr(1, 2) * l1)]

    def window_laws(W):
        mean_cw = Fr(0)
        prob_cw = collections.Counter()
        mean_raw = Fr(0)
        sq = Fr(0)
        for states in itertools.product(source_law(), repeat=W + 1):
            weight = Fr(1)
            for _, pr in states:
                weight *= pr
            raw = [0] * (W + 2)                      # columns j+1 .. j+W (index 1..W)
            for offset, ((digit, length), _) in enumerate(states):   # source j+offset
                if digit:
                    col = offset + length            # column j+col
                    units = 1 << length
                    if 1 <= col <= W:
                        raw[col] += units
            # exact window carry floor(sum raw_i 2^-i)
            num = sum(raw[i] << (W - i) for i in range(1, W + 1))
            carry = num >> W
            mean_cw += weight * carry
            prob_cw[carry > 0] += weight
            mean_raw += weight * raw[1]
            sq += weight * raw[1] ** 2
        return mean_cw, prob_cw[True], mean_raw, sq

    for W in (1, 2, 3, 4):
        m, p, mr, sq = window_laws(W)
        ok(sec, m == theta and p == theta, f"window carry mean at W={W} equals the full carry mean")
        ok(sec, mr == rho)
    var_r = sq - rho ** 2
    ok(sec, var_r > rho + (S_FAC - 1) * rho ** 2,
       "balanced control violates a per-column Poisson second-moment bound")
    empty = lambda g: (1 - l1 / 2) * Fr(1, 2) ** (g - 1) * (1 - l0 / 2)
    ok(sec, 1 - empty(24) > coverage(24, 20) and 1 - empty(1) < 1 - Fr(1, 2))
    # three-column window carry: which raw patterns force c^{(3)} >= 1 (entries capped at 3)
    patterns = [(a, b, e) for a in range(4) for b in range(4) for e in range(4) if 4 * a + 2 * b + e >= 8]
    minimal = [t for t in patterns
               if not any(u != t and all(x <= y for x, y in zip(u, t)) for u in patterns)]
    ok(sec, len(patterns) == 44 and minimal == [(0, 3, 2), (1, 1, 2), (1, 2, 0), (2, 0, 0)],
       f"minimal three-column carry patterns {minimal}")
    print(f"[C] minimal raw patterns (R1,R2,R3) with window carry >= 1: {minimal}")
    print(f"[C] control: E c={float(theta):.5f}=P(c>0), window-carry means m_W={float(theta):.5f} for W=1..4, "
          f"Var R={float(var_r):.4f} (Poisson {float(rho):.4f}), coverage widths 1,2,3: "
          f"{[round(float(1 - empty(g)), 3) for g in (1, 2, 3)]}")


# --------------------------------------------------------------------------
# D. zero-entropy raw control
# --------------------------------------------------------------------------

def section_d():
    sec = "D"
    rho = Fr(1339109, 2 * 10**6)
    lam2 = Fr(1, 10)
    lam1 = rho - 2 * lam2
    alpha = Fr(414213562, 10**9)            # rational approximant of sqrt(2)-1
    beta = Fr(732050807, 10**9)             # rational approximant of sqrt(3)-1
    # analytic fact: from a point of [lam1,1) any 3 consecutive iterates meet [0,lam1)
    ok(sec, 1 - lam1 > alpha and alpha < lam1 and 2 * alpha > Fr(1, 4) and 1 - alpha < 1)
    worst = Fr(0)
    for x in (lam1 + Fr(k, 10**4) * (1 - lam1) for k in range(10001)):
        hit = any(((x + i * alpha) % 1) < lam1 for i in range(3))
        ok(sec, hit)
    # finite certificate on the actual orbit
    n = 30000
    raw = []
    for j in range(n):
        r = (1 if (j * alpha) % 1 < lam1 else 0) + (2 if (j * beta) % 1 < lam2 else 0)
        raw.append(r)
    for j in range(n - 24):
        ok(sec, any(raw[j:j + 24]))
    mean = Fr(sum(raw), n)
    ok(sec, abs(mean - rho) < Fr(1, 100))
    ok(sec, raw.count(2) + raw.count(3) > n // 20)
    longest = max(len(list(g)) for k, g in itertools.groupby(raw) if k == 0)
    print(f"[D] finite measurement: mean R={float(mean):.4f} (target {float(rho):.4f}), "
          f"longest empty run={longest}, collisions R>=2: {(raw.count(2) + raw.count(3)) / n:.3f}")


# --------------------------------------------------------------------------
# E. signed trio
# --------------------------------------------------------------------------

def section_e(M=24000):
    sec = "E"
    tau = tau_sieve(2 * M + 10)
    # alignment of raw sources: tau(2m) = 2 tau(m) for odd m, so X's source 2m is Y's source m
    for m in range(1, M, 2):
        ok(sec, tau[2 * m] == 2 * tau[m])
    # signed coefficient identity  tau(N) - 2 tau(N/2) = (1 - v)tau(odd)
    def coeff(N):
        return tau[N] - (2 * tau[N // 2] if N % 2 == 0 else 0)
    for N in range(1, 2 * M + 1):
        v, odd = 0, N
        while odd % 2 == 0:
            odd //= 2
            v += 1
        ok(sec, coeff(N) == (1 - v) * tau[odd])
        if v == 1:
            ok(sec, coeff(N) == 0)
        if v == 0:
            ok(sec, coeff(N) > 0)
        if v >= 2:
            ok(sec, coeff(N) < 0)

    L = 3 * M
    N = L - 60
    rawX = place_bits(L, [(3 * n, tau[n]) for n in range(1, M + 1)])
    rawY = place_bits(L, [(6 * m, 2 * tau[m]) for m in range(1, M // 2 + 1)])
    AX, AY = raw_to_int(rawX, L), raw_to_int(rawY, L)
    # Z from its own signed coefficients (independent of X - Y)
    AZ = sum(coeff(n) << (3 * (M - n)) for n in range(1, M + 1))
    ok(sec, AZ > 0)
    for name, big, slack in (("X", AX, M), ("Y", AY, M), ("Z", AZ, M)):
        ok(sec, (big - slack) >> (L - N) == (big + slack) >> (L - N), f"{name} prefix unambiguous")
    dX, FX = digit_prefix(AX, L, N)
    dY, FY = digit_prefix(AY, L, N)
    dZ, FZ = digit_prefix(AZ, L, N)
    pre = lambda F, j: F >> (N - j)
    I = [0] * (N + 1)
    for j in range(1, N + 1):
        I[j] = pre(FX, j) - pre(FY, j) - pre(FZ, j)
        ok(sec, I[j] in (0, 1), f"borrow takes values 0,1 at {j}")
    # borrow identity and the 8-state transducer table
    allowed = set()
    for j in range(2, N + 1):
        ok(sec, dZ[j] == dX[j] - dY[j] + 2 * I[j - 1] - I[j])
        allowed.add((I[j - 1], dX[j], dY[j], I[j], dZ[j]))
    table = {(u, a, b, v, a - b + 2 * u - v) for u in (0, 1) for a in (0, 1) for b in (0, 1)
             for v in (0, 1) if a - b + 2 * u - v in (0, 1)}
    ok(sec, len(table) == 8 and allowed == table, "all eight local configurations occur and no other")
    # first-disagreement characterisation of I_j (look ahead until the digits differ)
    for j in range(1, N - 80):
        k = j + 1
        while dX[k] == dY[k]:
            k += 1
        ok(sec, I[j] == (1 if (dX[k], dY[k]) == (0, 1) else 0), f"first disagreement at {j}")
    # exact same-clock decomposition of the one-frequency
    fX, fY, fZ = (sum(d[1:]) for d in (dX, dY, dZ))
    sumI = sum(I[1:])
    ok(sec, fZ - (fX - fY + sumI) in (-1, 0, 1), "f1(Z) = f1(X) - f1(Y) + mean I up to O(1)")
    kx = sum(rawX[1:N + 1]) - fX
    ky = sum(rawY[1:N + 1]) - fY
    # independent enclosure of the first digits of Z from sum 1/(8^n+1)
    m = 220
    S = sum(Fr(1, 8**n + 1) for n in range(1, m + 1))
    low = S + Fr(1, 8**m * 7) - Fr(1, 8**(2 * m) * 63)
    high = S + Fr(1, 8**m * 7)
    depth = 3 * (2 * m) - 3 * 40
    ok(sec, (low.numerator << depth) // low.denominator == (high.numerator << depth) // high.denominator)
    ref = (high.numerator << depth) // high.denominator
    ok(sec, ref == FZ >> (N - depth), "independent rational enclosure matches the Z digits")
    rhoX, rhoY = 1.339109 / 3, 1.339109 / 6
    pp = collections.Counter((dX[j], dY[j]) for j in range(1, N + 1))
    print(f"[E] finite measurement signed trio, N={N}: f1(X)={fX/N:.4f} (<= {rhoX:.4f}), "
          f"f1(Y)={fY/N:.4f} (<= {rhoY:.4f}), f1(Z)={fZ/N:.4f}")
    print(f"[E] finite measurement: mean I={sumI/N:.4f}, (K_Y-K_X)/N={(ky-kx)/N:.4f}, "
          f"(K_Y-K_X)/N+mean I={(ky-kx+sumI)/N:.4f} versus required {0.5-1.339109/6:.4f}; "
          f"pairs (a,b) {dict(pp)}")
    return fX / N, fY / N, fZ / N


# --------------------------------------------------------------------------
# F. joint extensions of the GF-145 controls
# --------------------------------------------------------------------------

def run_end_coupling(z_bits):
    """Y0 puts a unit on the last 1 of every run of >= 2 ones of Z; return X0 = Z + Y0 digits etc.

    z_bits is a tuple indexed 0..n-1 (position 0 most significant) padded with 0 on both sides
    by the caller.  Returns (y, x, I) with I[j] the carry INTO position j from positions > j.
    """
    n = len(z_bits)
    y = [0] * n
    for p in range(1, n - 1):
        if z_bits[p - 1] == 1 and z_bits[p] == 1 and z_bits[p + 1] == 0:
            y[p] = 1
    zi = int("".join(map(str, z_bits)), 2)
    yi = int("".join(map(str, y)), 2)
    xi = zi + yi
    width = n + 1
    x = [int(ch) for ch in bin(xi)[2:].zfill(width)]       # width n+1: extra leading position
    # carries: sum position by position from the right
    carry_into = [0] * (n + 1)                             # carry out of position p+1 into p, positions shifted by 1
    carry = 0
    I = [0] * width
    for p in range(n - 1, -1, -1):
        total = z_bits[p] + y[p] + carry
        carry = total // 2
        I[p] = carry                                       # carry produced by position p goes into p-1
    return y, x, I


def section_f():
    sec = "F"
    # (1) fair component: X0 = Z + Y0 is a sliding-block image with explicit local rules
    n = 14
    pad = (0, 0)
    for core in itertools.product((0, 1), repeat=n):
        z = pad + core + pad
        y, x, carry = run_end_coupling(z)
        # x has one extra leading position; align: x[k+1] is the digit at position k
        for p in range(2, len(z) - 3):
            xp = x[p + 1]
            rule = (z[p - 1] == 0 and z[p] == 1 and z[p + 1] == 0) or \
                   (z[p] == 0 and z[p + 1] == 1 and z[p + 2] == 1)
            ok(sec, xp == int(rule), "local rule for the digits of X0")
            ok(sec, y[p] == int(z[p - 1] == 1 and z[p] == 1 and z[p + 1] == 0))
    # exact densities from the local rules on the fair measure
    p_x = Fr(1, 8) + Fr(1, 8)                    # (010) and (011) at the stated positions
    p_y = Fr(1, 8)                               # (110)
    p_borrow = sum(Fr(m, 2**(m + 2)) for m in range(2, 200))
    ok(sec, abs(p_borrow - Fr(3, 8)) < Fr(1, 10**50))
    ok(sec, Fr(1, 2) == p_x - p_y + Fr(3, 8), "f1(Z) = f1(X) - f1(Y) + mean I on the fair component")
    # (2) carry count of the coupling is exactly the total length of the runs of >= 2 ones
    for core in itertools.product((0, 1), repeat=n):
        z = pad + core + pad
        y, x, carry = run_end_coupling(z)
        runs = [len(list(g)) for k, g in itertools.groupby(z) if k == 1]
        ok(sec, sum(carry) == sum(r for r in runs if r >= 2), "carry total equals run mass")
        ok(sec, sum(x) == sum(z) + sum(y) - sum(carry), "popcount of the sum")
    # (3) common noise: adding the same integer N to X and Y leaves Z = X - Y unchanged,
    # and the borrow identity holds for the shifted pair (exact integers, random N)
    import random
    rng = random.Random(36)
    for _ in range(200):
        core = tuple(rng.randrange(2) for _ in range(40))
        z = pad + core + pad
        y, x, _ = run_end_coupling(z)
        zi = int("".join(map(str, z)), 2)
        yi = int("".join(map(str, y)), 2)
        noise = rng.getrandbits(len(z)) & rng.getrandbits(len(z)) & rng.getrandbits(len(z))
        xi, yj = zi + yi + noise, yi + noise
        ok(sec, xi - yj == zi)
        width = len(z) + 3
        for j in range(1, width):
            ok(sec, ((zi >> (width - 1 - j)) & 1) == (((xi >> (width - 1 - j)) & 1) - ((yj >> (width - 1 - j)) & 1)
               + 2 * ((xi >> (width - j)) - (yj >> (width - j)) - (zi >> (width - j)))
               - ((xi >> (width - 1 - j)) - (yj >> (width - 1 - j)) - (zi >> (width - 1 - j)))))
    # (4) component budgets for the simply normal control: fair theta = 3/4 and atoms 1/8
    C_lo, C_hi = Fr(1339103, 10**6), Fr(1339116, 10**6)
    cap_x, cap_y = C_lo / 3, C_lo / 6
    eps = Fr(1, 50)
    comp = {
        "fair":  (Fr(3, 4), p_x + eps, p_y + eps, Fr(1, 2)),
        "zero":  (Fr(1, 8), Fr(1, 5), Fr(1, 5), Fr(0)),
        "one":   (Fr(1, 8), Fr(1, 5), Fr(1, 5), Fr(1)),
    }
    f1z = sum(w * fz for w, _, _, fz in comp.values())
    ok(sec, f1z == Fr(1, 2))
    for name, (w, fx, fy, fz) in comp.items():
        ok(sec, 0 < fy <= cap_y and 0 < fx <= cap_x, f"{name}: ordinary first-moment budgets")
    # (5) third-order control, theta = 63/100: periodic components with random run-end units
    theta = Fr(63, 100)
    pu = Fr(3, 4)
    q = pu / 4
    f1x_1110 = Fr(3, 4) + q - 3 * pu / 4
    ok(sec, f1x_1110 == Fr(3, 4) - pu / 2 and f1x_1110 + eps <= cap_x, "(1110)^inf component fits the X budget")
    ok(sec, q + eps <= cap_y)
    f1x_0001 = Fr(1, 4) + Fr(1, 10)               # Y sparse iid density 1/10, E I >= 0
    ok(sec, f1x_0001 <= cap_x and Fr(1, 10) <= cap_y)
    f1z3 = theta * Fr(1, 2) + (1 - theta) / 2 * Fr(1, 4) + (1 - theta) / 2 * Fr(3, 4)
    ok(sec, f1z3 == Fr(1, 2))
    print(f"[F] fair component: f1(Z)=1/2 from f1(X)={float(p_x)}, f1(Y)={float(p_y)}, mean I=3/8; "
          f"X budget C/3>={float(cap_x):.5f}, Y budget C/6>={float(cap_y):.5f}")
    print(f"[F] (1110)^inf component with run-end probability 3/4: f1(X)={float(f1x_1110):.4f} within budget")


# --------------------------------------------------------------------------
# G. entropy bridge
# --------------------------------------------------------------------------

def section_g():
    sec = "G"

    def hmax(m):
        return (m + 1) * math.log2(m + 1) - (m * math.log2(m) if m > 0 else 0)

    rows = [(m, hmax(m)) for m in (0.1696, 0.2, 0.27, 0.4, 0.6696)]
    for m, h in rows:
        ok(sec, 0 < h < 1.7)
    print("[G] maximum entropy of an N-valued variable with mean m (bits): "
          + ", ".join(f"{m}:{h:.3f}" for m, h in rows))


def coverage_k(k, width, cap):
    w = [min(2 * i - 1, 2 * (width - i) + 1, cap) for i in range(1, width + 1)]
    mass, diag = sum(w), sum(x * x for x in w)
    numerator = KEPT * mass - 8
    if numerator <= 0:
        return Fr(0)
    return numerator * numerator / (k * diag + S_FAC * mass * mass)


def section_h():
    """Conditional constants: the Phase 35 weighted coverage at stretch k, verbatim extension."""
    sec = "H"
    ok(sec, coverage_k(2, 24, 20) == coverage(24, 20))
    rows = []
    for k in (2, 3, 6):
        rho_up = Fr(1339116, 10**6) / k
        best = max(((coverage_k(k, g, cap) - rho_up) / (g - 1), g, cap)
                   for g in range(8, 160, 2) for cap in range(4, g + 1, 4))
        rows.append((k, float(best[0]), best[1], best[2], float(coverage_k(k, best[1], best[2]))))
        ok(sec, best[0] > 0 or k > 2)
    print("[H] Conditional (verbatim k-extension of the Phase 35 coverage): "
          + "; ".join(f"k={k}: floor>{r:.5f} (G={g}, cap={cap}, coverage {o:.3f})" for k, r, g, cap, o in rows))


def main():
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
    section_f()
    section_g()
    section_h()
    print("checks per section:", dict(CHECKS), "total", sum(CHECKS.values()))
    print(f"all Phase 36 Sonnet certificates passed in {time.time() - T0:.1f}s")


if __name__ == "__main__":
    sys.exit(main())
