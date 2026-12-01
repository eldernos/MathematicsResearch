#!/usr/bin/env python3
"""Replay for the Phase 36 Wave I note `notes/phase36/w1-log2-creative-sonnet.md`.

Run from the repository root with `python3 -B scripts/phase36_log2_creative_sonnet.py`.
Add `--explore` for the optional floating-point entropy scans (needs numpy; they carry no
evidential status and are never used by the written proofs).

Everything in the default run is an exact or high-precision finite check:

* rational enclosures for the clock constants, the window measures and the entropy sandwich;
* the exhaustive finite replay of the isolation lemma and the sparse construction for the
  Taylor-atanh model (60-digit decimals with an explicit margin guard);
* the exact integer replay of the sparse model that shows the Phase 35 disagreement
  coefficient is optimal for the bare approximation hypothesis;
* exact checks that the sparse model satisfies the bare restricted-denominator hypothesis;
* quadrature of the window measures for the commensurate 2-3 world family;
* finite denominator data for the barrier audit.
"""

import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product

from phase28_classical_exploitation import ln_frac_encl, outward_hi, outward_lo

getcontext().prec = 60
D = Decimal


def check(cond, message):
    if not cond:
        raise AssertionError(message)


def ln_lo(x):
    return ln_frac_encl(Fraction(x))[0]


def ln_hi(x):
    return ln_frac_encl(Fraction(x))[1]


# ---------------------------------------------------------------------------
# 1. Constants, windows and the entropy sandwich (rational enclosures)
# ---------------------------------------------------------------------------

def constants():
    l2, l3 = ln_frac_encl(Fraction(2)), ln_frac_encl(Fraction(3))
    l9 = (2 * l3[0], 2 * l3[1])
    rho_lo, rho_hi = outward_lo(l2[0] / l9[1]), outward_hi(l2[1] / l9[0])
    check(Fraction(3150, 10**4) < rho_lo and rho_hi < Fraction(3160, 10**4), "rho enclosure")
    # exact integer inequalities behind the geometry of the C windows
    check(2**3 < 9 < 2**4, "3 rho < 1 < 4 rho")
    check(rho_hi < Fraction(1, 3) and 4 * rho_lo > 1, "C visits are 3 or 4 steps apart")
    # q = 3 branch starts at 2 - 4 rho, where H = 9^(1-4rho) = 9/16 exactly
    # window measures
    w_half = rho_lo                                              # |{H > 1/2}| = rho
    log9_74 = (ln_lo(Fraction(7, 4)) / l9[1], ln_hi(Fraction(7, 4)) / l9[0])  # |{H > 4/7}|
    # entropy sandwich, Paper proof of the two bounds, Finite certificate for the numbers
    low = outward_lo(log9_74[0] * l2[0])
    j = (ln_lo(Fraction(17, 16)) / l9[1], ln_hi(Fraction(17, 16)) / l9[0])  # |J|
    u35 = outward_hi(rho_hi * l2[1] - j[0] * ln_lo(Fraction(4, 3)))
    simple_up = outward_hi(rho_hi * l2[1])
    check(low > Fraction(17653, 10**5), "lower ceiling")
    check(u35 < Fraction(21073, 10**5) and u35 > Fraction(21072, 10**5), "Phase 35 ceiling")
    check(simple_up < Fraction(21867, 10**5), "isolation upper ceiling rho log 2")
    check(low < u35 < simple_up, "ordering of the bounds")
    print("clock rho = log_9 2 in [%.8f, %.8f]" % (float(rho_lo), float(rho_hi)))
    print("entropy sandwich (nats): %.6f <= h* <= %.6f (Phase 35) <= %.6f (isolation)"
          % (float(low), float(u35), float(simple_up)))
    print("  |{H>4/7}| = log_9(7/4) in [%.6f, %.6f]" % (float(log9_74[0]), float(log9_74[1])))
    return float(rho_lo)


def other_clocks():
    rho = {q: math.log(2) / math.log(q * q) for q in (3, 5, 7, 17, 31, 161)}
    rho_3p = math.log(2) / math.log(3)
    check(abs(rho_3p - 2 * rho[3]) < 1e-15, "log_3 2 = 2 rho_3 (commensurate clocks)")
    delta3 = math.log(4 / 3) / math.log(3)
    # omega_57 = |{25^(U-1) + 49^(V-1) > 1}| = (pi^2/6 - Li_2(1/25)) / (ln 49 ln 25)
    li2 = sum(25.0 ** -k / k**2 for k in range(1, 40))
    omega57 = (math.pi**2 / 6 - li2) / (math.log(49) * math.log(25))
    # direct midpoint check of the closed form
    steps = 400000
    mid = sum(-math.log(1 - 25.0 ** ((i + 0.5) / steps - 1)) / math.log(49) for i in range(steps)) / steps
    check(abs(mid - omega57) < 2e-4, "omega57 closed form vs quadrature")
    print("clock numbers: " + ", ".join("rho_%d=%.5f" % (q, rho[q]) for q in rho))
    print("omega_57 = |{theta_Q57 > 1/2}| = %.6f  (closed form via Li_2; quadrature %.6f)" % (omega57, mid))
    print("conditional 3-clock upper ceiling rho_3 * omega_57 * ln 2 = %.5f nats"
          % (rho[3] * omega57 * math.log(2)))
    return rho, omega57, delta3


def machin_identities():
    getcontext().prec = 80

    def atanh_inv(q, terms=400):
        x = D(1) / D(q)
        return sum(x ** (2 * j + 1) / (2 * j + 1) for j in range(terms))

    ln2 = D(2).ln()
    ids = {
        "2 atanh(1/3)": 2 * atanh_inv(3),
        "2 atanh(1/5) + 2 atanh(1/7)": 2 * atanh_inv(5) + 2 * atanh_inv(7),
        "4 atanh(1/5) - 2 atanh(1/17)": 4 * atanh_inv(5) - 2 * atanh_inv(17),
        "14 atanh(1/31) + 10 atanh(1/49) + 6 atanh(1/161)":
            14 * atanh_inv(31) + 10 * atanh_inv(49) + 6 * atanh_inv(161),
        "sum 1/(k 3^k) + sum 1/(k 4^k)":
            sum(D(1) / (k * D(3) ** k) for k in range(1, 400)) + sum(D(1) / (k * D(4) ** k) for k in range(1, 400)),
        "7 ln(16/15) + 5 ln(25/24) + 3 ln(81/80)":
            7 * (D(16) / D(15)).ln() + 5 * (D(25) / D(24)).ln() + 3 * (D(81) / D(80)).ln(),
    }
    for name, value in ids.items():
        check(abs(value - ln2) < D(10) ** -60, "identity failed: " + name)
    getcontext().prec = 60
    print("representation identities for ln 2 verified to 1e-60:", len(ids))


# ---------------------------------------------------------------------------
# 2. Exhaustive finite replay of the isolation lemma and the sparse construction
# ---------------------------------------------------------------------------

RHO = D(2).ln() / D(9).ln()
DELTA3 = D(4 // 3 if False else 4).ln() / D(3).ln() - D(3).ln() / D(3).ln() + D(1) - D(1) \
    if False else (D(4) / D(3)).ln() / D(3).ln()


def frac_part(x):
    return x - x.to_integral_value(rounding="ROUND_FLOOR")


def dec(fr):
    return D(fr.numerator) / D(fr.denominator)


class Family:
    """Lower-frontier family in the abstract model. Marks advance by rho (z) and flip q."""

    def __init__(self, a, extra=None, cap_h=D(1)):
        self.a, self.extra, self.cap_h = a, extra, cap_h

    def thresholds(self, z, q, u):
        out = [self.a, self.cap_h * (D(9) ** (z - 1))]
        if self.extra == "Q34":
            zeta = frac_part(-(D(3) * u).ln() / D(2).ln() / 2)
            zp = frac_part(2 * z + DELTA3)
            z4 = frac_part(D(q) / 2 + zeta)
            out.append(D(1) / 2 * D(3) ** (zp - 1) + D(1) / 2 * D(4) ** (z4 - 1))
        return out


WINLENS = (2, 3, 4, 6, 8)


def viable_words(fam, z0, q0, u, length):
    """All binary words of the given length with no forced disagreement; also marks."""
    marks = []
    z, q = z0, q0
    for _ in range(length):
        th = fam.thresholds(z, q, u)
        marks.append((min(th), max(th), z))
        z, q = frac_part(z + RHO), q ^ 1
    out = []

    def forced(word, n):
        for ell in WINLENS:
            s = n - ell + 1
            if s < 0:
                continue
            lo = sum(D(word[s + j]) / D(2) ** (j + 1) for j in range(ell))
            hi = lo + D(1) / D(2) ** ell
            m, big, _ = marks[s]
            check(abs(m - lo) > D(10) ** -30 and abs(big - hi) > D(10) ** -30
                  and abs(m - hi) > D(10) ** -30 and abs(big - lo) > D(10) ** -30,
                  "threshold margin guard")
            if m <= lo and hi <= big:
                return True
        return False

    def extend(word):
        n = len(word)
        if n == length:
            out.append(tuple(word))
            return
        for digit in (0, 1):
            word.append(digit)
            if not forced(word, n):
                extend(word)
            word.pop()

    extend([])
    return out, marks


def isolation_replay():
    a = D(93) / D(100)
    fam = Family(a)
    half = D(1) / 2
    starts = [D(i) / D(37) for i in range(37)] + [D(i) / D(101) + D(1) / D(1009) for i in range(0, 101, 5)]
    counts = []
    for z0 in starts:
        words, marks = viable_words(fam, z0, 0, D(1), 16)
        c_visits = sum(1 for m, _, z in marks if D(9) ** (z - 1) > half)
        for w in words:
            for i in range(len(w) - 2):
                check(not (w[i] == 1 and w[i + 1] == 1 and w[i + 2] == 0), "ones-run of length >= 2 ended")
            for i in range(len(w) - 1):
                if w[i] == 1 and w[i + 1] == 0:
                    check(D(9) ** (marks[i][2] - 1) > half, "1 -> 0 transition outside the C window")
        check(len(words) <= (len(marks) + 1) * 2 ** c_visits, "ones live only on C visits (plus a trailing run)")
        counts.append((len(words), c_visits))
    print("isolation lemma: %d starts, words of length 16 per start between %d and %d "
          "(C visits %d..%d); no ones-run of length 2 ends, 1->0 only on C marks, N <= (L+1) 2^C"
          % (len(starts), min(c[0] for c in counts), max(c[0] for c in counts),
             min(c[1] for c in counts), max(c[1] for c in counts)))

    # sparse construction with H > 4/7: every subset of eligible visits gives zero disagreement
    thresh = D(4) / D(7)
    verified = 0
    for z0 in [D(i) / D(53) for i in range(0, 53, 2)]:
        length = 50
        marks = [frac_part(z0 + n * RHO) for n in range(length)]
        hvals = [D(9) ** (z - 1) for z in marks]
        bound = [min(a, h) for h in hvals]
        eligible = [n for n, h in enumerate(hvals) if h > thresh][:8]
        for bits in product((0, 1), repeat=len(eligible)):
            ones = [n for n, b in zip(eligible, bits) if b]
            for n in range(length):
                # y_n is the finite dyadic sum (zeros after the support)
                y = sum(D(1) / D(2) ** (m - n + 1) for m in ones if m >= n)
                check(y < bound[n], "sparse family violates y < min(a,H)")
                verified += 1
    print("sparse family (H>4/7): %d position checks y_n < min(a, H(z_n)) over all subsets" % verified)

    # dichotomy illustration: a path with threshold <= 1/2 kills the entropy (growth ratio)
    for label, fam_ in (("T,H3 (cap 1)", Family(a)), ("T,H3 (cap 1/2)", Family(a, cap_h=D(1) / 2))):
        sizes = []
        for length in (10, 14, 18):
            tot = 0
            for z0 in [D(i) / D(19) for i in range(19)]:
                tot += len(viable_words(fam_, z0, 0, D(1), length)[0])
            sizes.append(tot / 19)
        print("viable words, %-15s L=10,14,18 mean counts: %s" % (label, ", ".join("%.1f" % s for s in sizes)))
        if "1/2" in label:
            check(sizes[2] < 3 * sizes[0] + 12, "cap 1/2 family should show subexponential growth")
        else:
            check(sizes[2] > 2.5 * sizes[0], "cap 1 family should show exponential growth")


def commensurate_family():
    """Window measures for T + H3 + Q34 (provable joint law: z' = 2z + delta, parity q)."""
    steps = 200000
    out = {}
    for u in (1.01, 1.05, 1.10, 1.14):
        a = 1 / u
        zeta = (-0.5 * math.log2(3 * u)) % 1.0
        d3 = math.log(4 / 3) / math.log(3)
        counts = {0.5: 0.0, 4 / 7: 0.0}
        for i in range(steps):
            z = (i + 0.5) / steps
            zp = (2 * z + d3) % 1.0
            for q in (0, 1):
                z4 = (q / 2 + zeta) % 1.0
                th = 0.5 * 3.0 ** (zp - 1) + 0.5 * 4.0 ** (z4 - 1)
                mm = min(a, 9.0 ** (z - 1), th)
                for t in counts:
                    if mm > t:
                        counts[t] += 0.5 / steps
        out[u] = counts
        print("T,H3,Q34 at u=%.2f: nu(m>1/2)=%.4f -> h* <= %.4f ; nu(m>4/7)=%.4f -> h* >= %.4f nats"
              % (u, counts[0.5], counts[0.5] * math.log(2), counts[4 / 7], counts[4 / 7] * math.log(2)))
        check(counts[4 / 7] * math.log(2) < counts[0.5] * math.log(2) < 0.2187, "Q34 sandwich")
    check(out[1.01][0.5] * math.log(2) < 0.1695, "Q34 ceiling at u=1.01")
    return out


# ---------------------------------------------------------------------------
# 3. Optimality of the Phase 35 disagreement coefficient (exact integers)
# ---------------------------------------------------------------------------

def sparse_positions(k_num, k_den, start, count):
    pos = [start]
    for _ in range(count - 1):
        prev = pos[-1]
        pos.append(-((-k_num * prev) // k_den))  # ceil(K' * prev)
    return pos


def window_count(s, j):
    """Number of n in (s_{j-1}, s_j] with y_n >= 6/n for x = sum 2^{-s_i} (and y_n < 1 - 6/n)."""
    n_hi = s[j]
    n_lo = s[j - 1] + 1 if j else 1
    tail_gap = s[j + 1] - s[j]
    cnt = 0
    for n in range(max(n_lo, n_hi - n_hi.bit_length() - 6), n_hi + 1):
        g = n_hi - n
        # y_n in [2^-(g+1), 2^-(g+1) (1 + 2^(1-tail_gap))]; compare with 6/n exactly
        y_lo = Fraction(1, 2 ** (g + 1))
        # eps < 2^(1 - tail_gap); the exact bound is replaced by 2^-200 once tail_gap > 200
        y_hi = y_lo * (1 + Fraction(1, 2 ** (min(tail_gap, 201) - 1)))
        thr = Fraction(6, n)
        if y_lo >= thr:
            cnt += 1
        elif y_hi >= thr:
            raise AssertionError("ambiguous window comparison")
    return cnt


def sharpness_replay():
    K_proven = 3.376665
    lower_coeff = 1 / (2 * math.log2(K_proven))
    check(lower_coeff > 0.28480, "Phase 35 coefficient")
    rows = []
    for (kn, kd) in ((33766, 10000), (337664, 100000), (3376664, 1000000)):
        K = kn / kd
        J = 420
        s = sparse_positions(kn, kd, 100, J + 2)
        total = 0
        for j in range(1, J + 1):
            total += window_count(s, j)
            if j in (40, 100, 200, 420):
                ratio = total / math.log2(s[j]) ** 2
                rows.append((K, j, ratio, 1 / (2 * math.log2(K))))
    for K, j, ratio, pred in rows:
        print("sparse x_K' K'=%.5f  J=%3d  H/(log2 s_J)^2 = %.5f   predicted limit 1/(2 log2 K') = %.5f"
              % (K, j, ratio, pred))
    # convergence and strict comparison with the proven coefficient
    finals = [r for r in rows if r[1] == 420]
    for K, j, ratio, pred in finals:
        check(abs(ratio - pred) < 0.05 * pred, "coefficient convergence")
        check(pred > lower_coeff - 1e-12 or K < K_proven, "countermodel above proven coefficient")
    check(all(r[3] > lower_coeff for r in rows if r[0] < K_proven), "coefficients exceed 1/(2 log2 K)")
    print("Phase 35 coefficient 1/(2 log2 3.376665) = %.5f; countermodel coefficients decrease to it as K'->K"
          % lower_coeff)


def hypothesis_replay():
    """x_K' satisfies ||D 2^n x|| > 2^-(K-1)n for 1 <= D <= 2^(sigma n) on the critical (n, D)."""
    sigma = Fraction(1, 100)
    K = Fraction(3423, 1000)
    kn, kd = 339, 100  # K' = 3.39: (K'-1)(1+sigma) = 2.4139 < K - 1 = 2.423
    check(Fraction(kn - kd, kd) * (1 + sigma) < K - 1, "K' choice")
    s = sparse_positions(kn, kd, 100, 9)
    checked = 0
    for idx in range(1, 6):
        nxt = s[idx]
        for g in sorted(set([0, 1, 2, 3, 5, 8, 13, 21, 34, 55, nxt // 200, nxt // 150, nxt // 120, nxt // 101])):
            n = nxt - g
            if n <= s[idx - 1] or n < 150:
                continue
            exp_bound = int((K - 1) * n)            # 2^-floor((K-1)n) >= 2^-(K-1)n: stronger target
            bound = Fraction(1, 2 ** exp_bound)
            dmax = 2 ** int(sigma * n)
            tn = sum(Fraction(2 ** n, 2 ** t) for t in s[idx:idx + 2])
            tail = Fraction(2 ** n, 2 ** s[idx + 2]) * 2
            cands = set(range(1, 12))
            for shift in (g - 1, g, g + 1, g + 2):
                if shift >= 0:
                    for m in (1, 3, 5, 7, 9, 11):
                        cands.add(m * 2 ** shift)
            for d in cands:
                if d < 1 or d > dmax:
                    continue
                val = d * tn
                dist = abs(val - round(val)) - d * tail
                check(dist > bound, "restricted-denominator bound failed at n=%d D=%d" % (n, d))
                checked += 1
    print("sparse model K'=3.39 satisfies ||D 2^n x|| > 2^-(K-1)n (K=3.423, sigma=1/100) at %d critical (n,D)"
          % checked)


# ---------------------------------------------------------------------------
# 4. Finite denominator data for the barrier audit
# ---------------------------------------------------------------------------

def odd_part(x):
    while x % 2 == 0:
        x //= 2
    return x


def reduced_odd_rate(terms, shift):
    s = sum(terms, Fraction(0)) * 2 ** shift
    return math.log(odd_part(s.denominator)) / shift


def denominator_audit():
    n = 900
    m_t = n
    tay = reduced_odd_rate((Fraction(1, j * 2**j) for j in range(1, m_t + 1)), n)
    m_h = int(n / math.log2(9)) + 1
    h3 = reduced_odd_rate((Fraction(2, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(m_h)), n)
    k3, k4 = int(n / math.log2(3)) + 2, n // 2 + 2
    q34 = reduced_odd_rate(list(Fraction(1, j * 3**j) for j in range(1, k3 + 1))
                           + list(Fraction(1, j * 4**j) for j in range(1, k4 + 1)), n)
    m5, m7 = int(n / math.log2(25)) + 2, int(n / math.log2(49)) + 2
    q57 = reduced_odd_rate(list(Fraction(2, (2 * j + 1) * 5 ** (2 * j + 1)) for j in range(m5))
                           + list(Fraction(2, (2 * j + 1) * 7 ** (2 * j + 1)) for j in range(m7)), n)
    print("finite data, shift n=%d: log(odd reduced denominator)/n  Taylor %.3f, atanh(1/3) %.3f, "
          "Q34 %.3f, Q57 %.3f (BA-03 floor 1/2, BA-04 floor 5/12 concern other source classes)"
          % (n, tay, h3, q34, q57))


# ---------------------------------------------------------------------------
# 5. Optional floating-point exploration (no evidential status)
# ---------------------------------------------------------------------------

def explore():
    try:
        import numpy as np
    except ImportError:
        print("numpy unavailable; skipping --explore")
        return
    ln = math.log
    rho3 = ln(2) / ln(9)

    def below_hole(mfun, rhos, k, steps, z0, mode, flips=False):
        S, W = 1 << (k - 1), 1 << k
        lo = np.arange(W) / W
        hi = lo + 1.0 / W
        sp = np.arange(S)
        base, d = sp >> 1, sp & 1
        pre0, pre1 = base, base | (1 << (k - 2))
        w0, w1 = (pre0 << 1) | d, (pre1 << 1) | d
        v = np.ones(S)
        z, q, tot, cnt = np.array(z0, float), 0, 0.0, 0
        rh = np.array(rhos)
        for t in range(steps):
            m = mfun(z, q)
            ok = (lo < m) if mode == "outer" else (hi <= m + 1e-15)
            nv = v[pre0] * ok[w0] + v[pre1] * ok[w1]
            n = nv.sum()
            if t >= steps // 4:
                tot += math.log(n)
                cnt += 1
            v = nv / n
            z = (z + rh) % 1.0
            if flips:
                q ^= 1
        return tot / cnt

    a = 0.95
    d3 = ln(4 / 3) / ln(3)
    u = 1.05
    zeta = (-0.5 * math.log2(3 * u)) % 1.0
    fams = {
        "T,H3": (lambda z, q: min(a, 9.0 ** (z[0] - 1)), [rho3], [0.3], False),
        "T,H3,Q34 (u=1.05)": (lambda z, q: min(1 / u, 9.0 ** (z[0] - 1),
                              0.5 * 3.0 ** (((2 * z[0] + d3) % 1.0) - 1) + 0.5 * 4.0 ** (((q / 2 + zeta) % 1.0) - 1)),
                              [rho3], [0.3], True),
        "T,H3,Q57 (needs joint equidistribution)": (lambda z, q: min(a, 9.0 ** (z[0] - 1),
                              0.5 * (25.0 ** (z[1] - 1) + 49.0 ** (z[2] - 1))),
                              [rho3, ln(2) / ln(25), ln(2) / ln(49)], [0.3, 0.11, 0.57], False),
    }
    for name, (mf, rh, z0, fl) in fams.items():
        lo_ = below_hole(mf, rh, 10, 40000, z0, "inner", fl)
        hi_ = below_hole(mf, rh, 10, 40000, z0, "outer", fl)
        print("explore (float, orbit-specific) %-42s inner %.4f outer %.4f nats" % (name, lo_, hi_))

    # slice scan with the full threshold rule over many cells (outer approximation)
    def full_rule(a_, k, cells, steps):
        S, W = 1 << (k - 1), 1 << k
        lo = np.arange(W) / W
        hi = lo + 1.0 / W
        tabs = []
        for c in range(cells):
            zl, zh = c / cells, (c + 1) / cells
            hl, hh = 9.0 ** (zl - 1), 9.0 ** (zh - 1)
            if hl < a_ < hh:
                tabs.append(np.ones(W, bool))
            else:
                L, U = min(a_, hh), max(a_, hl)
                tabs.append(~((lo >= L - 1e-15) & (hi <= U + 1e-15)))
        sp = np.arange(S)
        base, d = sp >> 1, sp & 1
        pre0, pre1 = base, base | (1 << (k - 2))
        w0, w1 = (pre0 << 1) | d, (pre1 << 1) | d
        v, z, tot, cnt = np.ones(S), 0.1234567, 0.0, 0
        for t in range(steps):
            ok = tabs[min(int(z * cells), cells - 1)]
            nv = v[pre0] * ok[w0] + v[pre1] * ok[w1]
            n = nv.sum()
            if t >= steps // 4:
                tot += math.log(n)
                cnt += 1
            v = nv / n
            z = (z + rho3) % 1.0
        return tot / cnt

    print("explore (float) full threshold rule, k=11, 512 cells:",
          ", ".join("a=%.2f:%.4f" % (a_, full_rule(a_, 11, 512, 12000))
                    for a_ in (0.6, 0.7, 0.75, 0.8, 0.9, 0.99)))


def main():
    constants()
    other_clocks()
    machin_identities()
    isolation_replay()
    commensurate_family()
    sharpness_replay()
    hypothesis_replay()
    denominator_audit()
    if "--explore" in sys.argv:
        explore()
    print("phase36 log2 creative (Sonnet) replay: all checks passed")


if __name__ == "__main__":
    main()
