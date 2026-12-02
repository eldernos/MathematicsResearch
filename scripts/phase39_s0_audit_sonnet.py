#!/usr/bin/env python3
"""Zero-float independent checks for the Phase 39 Stage 0 audit of GF-209, GF-210, GF-211.

Written by S0-Audit-Sonnet.  Nothing here imports the Phase 38 replay modules: every
quantity is recomputed from the statements in the notes with Fraction/integer arithmetic.
Cross-provider AI review is not independent human peer review.

Run:  python3 -B scripts/phase39_s0_audit_sonnet.py [--measure] [--ablate]
  --measure  finite (non-certificate) odd-part weight means for odd r <= 2^20 (about 30 s)
  --ablate   ablation replay of the GF-209 thresholds (needs scripts/phase38_*.py; about 20 s)
"""

from fractions import Fraction as F
from math import comb, factorial
import random

# ----------------------------------------------------------------------------------
# A. Free-end two-state NAF block floors, recomputed by brute force per word.
# ----------------------------------------------------------------------------------


def block_cost(bits):
    """Minimum total |unit| over two-state carry paths with both ends free.

    A unit at a position is bit + e_next - 2 e_prev, which must lie in {-1,0,1}.
    """
    cost = {0: 0, 1: 0}
    for bit in bits:
        nxt = {}
        for e1 in (0, 1):
            best = None
            for e0 in (0, 1):
                u = bit + e1 - 2 * e0
                if abs(u) <= 1:
                    c = cost[e0] + abs(u)
                    best = c if best is None else min(best, c)
            nxt[e1] = best
        cost = nxt
    return min(cost.values())


def kappa(length):
    total = 0
    for n in range(1 << length):
        total += block_cost([(n >> i) & 1 for i in range(length)])
    return F(total, length << length)


def check_floors():
    expected = {2: F(1, 4), 3: F(1, 4), 4: F(9, 32), 5: F(23, 80), 6: F(19, 64),
                7: F(135, 448), 8: F(313, 1024), 12: F(2579, 8192)}
    k = {}
    for length in range(2, 17):
        k[length] = kappa(length)
    for length, value in expected.items():
        assert k[length] == value, (length, k[length], value)
    budget = F(303977546, 10**9)          # Wave I upper termwise budget for E_+(8) (rounded up)
    assert all(k[l] > budget for l in range(8, 17))
    assert k[7] < budget and k[6] < budget
    assert all(k[l] > F(1, 4) for l in range(4, 17))   # squarefree E_+*(8): density 1/4 < kappa(l), l >= 4
    assert k[2] == k[3] == F(1, 4)
    # superadditivity of S(l) = l*kappa(l) (free-end relaxation argument)
    for a in range(2, 9):
        for b in range(2, 9):
            assert (a + b) * k[a + b] >= a * k[a] + b * k[b]
    # sufficient savings quoted in the note
    assert F(7102546, 10**9) <= budget - k[6] < F(7102547, 10**9)
    assert F(2638260, 10**9) <= budget - k[7] < F(2638261, 10**9) + F(1, 10**9)
    print("A  block floors kappa(2..16) recomputed independently; thresholds and superadditivity OK")
    return k


# ----------------------------------------------------------------------------------
# B. Stress test of the repaired short-arc lemma (GF-210 section 4.2).
# ----------------------------------------------------------------------------------


def frac(x):
    return x - (x.numerator // x.denominator)


def check_short_arc(trials=4000, seed=1):
    """For arcs of length l < 1/4 (including wrapping arcs) any H >= 3 consecutive orbit points
    inside the arc have constant leading binary digit.  Orbits are exact dyadic rationals with
    a large odd denominator, so no float enters."""
    rnd = random.Random(seed)
    checked = chains = 0
    for _ in range(trials):
        den = (1 << rnd.randrange(60, 90)) + rnd.randrange(1, 1 << 40) * 2 + 1
        x = F(rnd.randrange(1, den), den)
        orbit = []
        v = x
        for _ in range(60):
            orbit.append(v)
            v = frac(2 * v)
        ell = F(rnd.randrange(1, 1 << 20), 1 << 22) * F(99, 100)      # < 1/4
        # place the arc so it contains a prescribed orbit point and may wrap the seam
        centre = orbit[rnd.randrange(len(orbit))]
        t0 = frac(centre - F(rnd.randrange(0, 1 << 20), 1 << 20) * ell)
        inside = [frac(w - t0) < ell for w in orbit]          # half-open arc [t0, t0+ell) mod 1
        i = 0
        while i < len(orbit):
            if not inside[i]:
                i += 1
                continue
            j = i
            while j < len(orbit) and inside[j]:
                j += 1
            if j - i >= 3:
                digits = {int(2 * orbit[s]) for s in range(i, j)}
                assert len(digits) == 1, (x, t0, ell, i, j)
                chains += 1
            checked += 1
            i = j
    print(f"B  short-arc lemma: {chains} chains (H>=3) of {checked} runs, all with constant digit")


def check_short_arc_sharpness():
    # The threshold 1/4 cannot be raised past 1/3: the orbit of 1/3 alternates 1/3,2/3 inside an arc of
    # length 1/3 yet has digits 0,1.
    x = F(1, 3)
    assert int(2 * x) == 0 and int(2 * frac(2 * x)) == 1
    print("B  sharpness: arc of length 1/3 around {1/3,2/3} violates constant digits (threshold < 1/4 is needed)")


# ----------------------------------------------------------------------------------
# C. Critical E*(2) constants: independent exact evaluation via central Poisson moments.
# ----------------------------------------------------------------------------------


def poisson_raw_moment_poly(lam, degree):
    """E[X^j] for X ~ Poisson(lam) via Touchard/Stirling numbers."""
    stirling = [[0] * (degree + 1) for _ in range(degree + 1)]
    stirling[0][0] = 1
    for n in range(1, degree + 1):
        for k in range(1, n + 1):
            stirling[n][k] = k * stirling[n - 1][k] + stirling[n - 1][k - 1]
    return [sum(stirling[j][k] * lam**k for k in range(j + 1)) for j in range(degree + 1)]


def check_critical():
    v, M, J = 1 << 30, 512, 1 << 12
    s = 1 << 15
    lam = F(v)
    mom = poisson_raw_moment_poly(lam, 6)

    def expect(coeffs):          # coeffs[i] = coefficient of Z^i
        return sum(c * mom[i] for i, c in enumerate(coeffs))

    # g(Z) = -x (x-1)^2 with x = (Z - v + M + J)/s, expanded in powers of Z
    def poly_mul(a, b):
        out = [F(0)] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                out[i + j] += ai * bj
        return out
    x = [F(-v + M + J, s), F(1, s)]
    xm1 = [F(-v + M + J, s) - 1, F(1, s)]
    g = poly_mul(x, poly_mul(xm1, xm1))
    g = [-c for c in g]
    eg = expect(g)
    eg2 = expect(poly_mul(g, g))
    assert eg > 0
    deficit = eg * eg / eg2
    var = expect([F(v * v), F(-2 * v), F(1)])
    assert var == v
    guard = 4 * var / v**2 + F(2 * 225, v)
    mixed = deficit - F(225, J) - F(1, M) - guard
    # The replay allows a relative moment error 2^-140; its effect is far below 1e-30 here.
    assert mixed > F(28, 1000)
    lower = F(28744339, 10**9)
    assert mixed >= lower, (float(mixed),)
    width = 2 * v
    gap = min(F(1, 4), mixed / width)
    assert gap >= F(13, 10**12)
    assert F(13385, 10**15) <= gap, float(gap)
    # transport constant: 2*160*ln2 < 225 (ln 2 < 0.693148)
    assert 2 * 160 * F(693148, 10**6) < 225
    print(f"C  E*(2): P(nonconstant) >= {float(mixed):.9f}  gap/width = {float(gap):.4e} >= 1.3e-11  (E g = {float(eg):.6f})")


# ----------------------------------------------------------------------------------
# D. Periodic single-one orbits against the three ordinary discrepancy bounds.
# ----------------------------------------------------------------------------------


def periodic_discrepancy(period):
    den = (1 << period) - 1
    best = F(0)
    for start in range(period):
        for count in range(1, period + 1):
            end = (start + count - 1) % period
            length = ((1 << end) - (1 << start)) % den
            best = max(best, F(count, period) - F(length, den))
    return best


def check_periodic():
    bounds = {4: (F(878996330, 10**9), 44, 45), 8: (F(821966245, 10**9), 25, 26),
              16: (F(805660805, 10**9), 22, 23)}
    for q, (bound, lo, hi) in bounds.items():
        assert periodic_discrepancy(lo) < bound < periodic_discrepancy(hi), q
    print("D  each claimed D+ bound lies strictly between D_{n-1} and D_n of single-one orbits (E(4):45, E(8):26, E(16):23)")


# ----------------------------------------------------------------------------------
# E. Capped-run ratio inequality used in section 3 of the Lambert note.
# ----------------------------------------------------------------------------------


def check_run_ratio():
    for G in range(3, 30):
        for r in range(1, 12):
            for m in range(1, 3 * G):
                lhs = min(m, r) + 1
                rhs = F(min(r, G - 1) + 1, G - 1) * min(m, G - 1)
                assert lhs >= rhs, (G, r, m)
    # raw-occupancy minus C/k  ->  normalized capped run mass
    C = F(1339116, 10**6)
    for k, G, occ in ((2, 13, F(938819010, 10**9)), (3, 11, F(831490876, 10**9)), (4, 10, F(730319476, 10**9))):
        t0 = (occ - C / k) / (G - 1)
        assert t0 > 0
    print("E  run-ratio inequality (min(m,r)+1 >= (min(r,G-1)+1) min(m,G-1)/(G-1)) holds on the grid; occupancy>C/k")


# ----------------------------------------------------------------------------------
# F. Falling-factorial overlap identity used for the NAF compression (GF-209 section 2.2).
# ----------------------------------------------------------------------------------


def check_overlap():
    for m in range(1, 9):
        for lam in (F(1, 4), F(1, 7)):
            lhs = sum(comb(m, i) ** 2 * factorial(i) * lam ** (2 * m - i) for i in range(m + 1))
            assert lhs <= factorial(m) * lam**m * (1 + lam) ** m
    # Paley-Zygmund style lower bound at lambda = 1/4: lam^m/(8 m!(1+lam)^m) >= 1/(8^(m+1) m!)
    for m in range(1, 12):
        lam = F(1, 4)
        assert lam**m / (8 * factorial(m) * (1 + lam) ** m) >= F(1, 8 ** (m + 1) * factorial(m))
    m = 1 << 40
    L = 3 * m // 2
    assert 30 * L >= 43 * m + 4
    assert (L + m.bit_length() + 1 + 1) // 2 < m
    print("F  overlap identity bound, Paley-Zygmund constant and the NAF length bound for m = 2^40 verified")


# ----------------------------------------------------------------------------------
# G. GF-211: realizable (alpha, beta) region of the resonant-fraction curve.
# ----------------------------------------------------------------------------------


def zeta_extremes(runs, p, samples=4000):
    """Exact extremes of zeta_R(t) = (|R|/(p-1) + |R cap [1,t)|)/t on [1,p] for a finite union of runs."""
    total = sum(b - a for a, b in runs)
    pts = {F(1), F(p)}
    for a, b in runs:
        pts.add(a)
        pts.add(b)
    best_hi = F(0)
    best_lo = F(10)
    for t in pts:
        covered = sum(max(F(0), min(b, t) - a) for a, b in runs)
        z = (total / (p - 1) + covered) / t
        best_hi, best_lo = max(best_hi, z), min(best_lo, z)
    return best_hi, best_lo


def check_cyclotomic_region():
    rnd = random.Random(7)
    for p in (3, 5, 7):
        worst = None
        for _ in range(3000):
            nruns = rnd.choice((1, 1, 2, 3))
            cuts = sorted(F(1) + (p - 1) * F(rnd.randrange(1, 10**6), 10**6) for _ in range(2 * nruns))
            if len(set(cuts)) < 2 * nruns:
                continue
            runs = list(zip(cuts[::2], cuts[1::2]))
            hi, lo = zeta_extremes(runs, p)
            alpha, beta = 1 - hi, 1 - lo           # dimensions (lower, upper)
            if not (0 < alpha < beta < 1):
                continue
            slack = p * alpha / (1 - alpha) - beta / (1 - beta)
            worst = slack if worst is None else min(worst, slack)
            assert slack >= 0, (p, runs, float(alpha), float(beta))
        print(f"G  p={p}: all sampled runs obey beta/(1-beta) <= p*alpha/(1-alpha) (min slack {float(worst):.2e})")
    # tightness for a single run: sup of beta/(1-beta) over p*alpha/(1-alpha) tends to 1
    p = 3
    best = F(0)
    for i in range(1, 400):
        a = F(1)
        c = F(1) + (p - 1) * F(i, 400)
        hi, lo = zeta_extremes([(a, c)], p)
        alpha, beta = 1 - hi, 1 - lo
        if 0 < alpha < beta < 1:
            best = max(best, (beta / (1 - beta)) / (p * alpha / (1 - alpha)))
    print(f"G  single run [1,c) at p=3: max (odds ratio)/p = {float(best):.6f} (<= 1 as required)")


# ----------------------------------------------------------------------------------
# H. Small exact facts used by GF-209, plus a finite (non-certificate) measurement of the
#    odd-part weight means that explains the popcount/NAF labelling finding.
# ----------------------------------------------------------------------------------


def naf_weight(n):
    w = 0
    while n:
        if n & 1:
            n -= 2 - n % 4
            w += 1
        n //= 2
    return w


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def check_small_facts():
    # sum_{p>97} p^-2 <= sum_{m>=49} (2m+1)^-2 < sum_{m>=49} 1/(4 m (m+1)) = 1/196 < 1/192  (telescoping)
    for m in range(49, 2000):
        assert F(1, (2 * m + 1) ** 2) < F(1, 4 * m * (m + 1))
    assert F(1, 4 * 49) == F(1, 196) < F(1, 192)
    # pair inequality of section 1.2: 4*sum_{i<i'} x x' + 3 z >= 1 whenever sum x >= 1 - z, x_i <= 1/2, z < 1/3
    for zn in range(0, 33):
        z = F(zn, 100)
        S = 1 - z
        worst = 2 * S * (S - F(1, 2)) + 3 * z          # = 2(1-z)(1/2-z)+3z = 1 + 2 z^2
        assert worst == 1 + 2 * z * z and worst >= 1
    print("H1 prime-square tail < 1/196 (telescoping) and the 1+2z^2 >= 1 pair inequality verified")


def finite_measurement(limit=1 << 20):
    """FINITE MEASUREMENT ONLY.  Mean of w(odd(tau(r))) over odd r <= limit for w = popcount and w = NAF weight."""
    tau = [1] * (limit + 1)
    cnt = [0] * (limit + 1)
    # multiplicative tau by sieve of smallest prime factor
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    pop = nafw = 0
    n_odd = 0
    for r in range(1, limit + 1, 2):
        t, x = 1, r
        while x > 1:
            p = spf[x]
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            t *= e + 1
        o = odd_part(t)
        pop += bin(o).count("1")
        nafw += naf_weight(o)
        n_odd += 1
    print(f"H2 [finite measurement] odd r <= 2^20: mean popcount(odd tau) = {pop / n_odd:.6f}, mean NAF weight = {nafw / n_odd:.6f}"
          "  (certified majorants in the replay: 1.164184413 and 1.161692607)")


# ----------------------------------------------------------------------------------
# I. Optional ablation replay (needs scripts/phase38_*.py on sys.path; run with --ablate).
# ----------------------------------------------------------------------------------


def ablation_replay():
    import sys
    import types
    from pathlib import Path
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    src = (here / "phase38_lambert_exploitation_sol.py").read_text(encoding="utf-8")

    def build(name, replacements):
        text = src
        for old, new in replacements:
            assert old in text, old
            text = text.replace(old, new)
        mod = types.ModuleType(name)
        mod.__file__ = str(here / "phase38_lambert_exploitation_sol.py")
        exec(compile(text, name, "exec"), mod.__dict__)
        return mod

    full = build("full", [])
    ablations = {
        "full": full,
        "no spacing/f=3/core-companion": build("a1", [
            ("for floor in (1, 2, 3):", "for floor in (1, 2):"),
            ("spaced = spaced_charge(mark, buffer + 2 + floor, h, low)", "spaced = paired"),
            ("credit = companion(k, o, case.raw_opponent, high, factors, log_upper)",
             "credit = wave1.companion(k, o, case.raw_opponent, high, factors, log_upper)")]),
        "no bad-source spacing": build("a2", [("bad_spacing = F(1 << (h - 1), (1 << h) - 1)", "bad_spacing = F(1)")]),
        "no exact odd marks": build("a3", [(
            "    groups = small_mark_masses(case.opponent == F(1, 4))",
            "    return ((case.opponent, case.opponent_magnitude / case.opponent, False),)\n"
            "    groups = small_mark_masses(case.opponent == F(1, 4))")]),
    }
    first = full
    gamma = F(1, 24)
    single, factors = first.cutoff_factors(first.SIGNED_CUTOFF, gamma)
    cdfs = first.signed_cdfs()
    log = first.analytic.rat_log_upper(F(first.SIGNED_CUTOFF))
    lower_grids, upper_grids = first.signed_grids(factors)
    triples = first.triple_grids(first.SIGNED_CUTOFF, gamma, single)
    raw = first.wave1.local_popcounts(int.bit_count)
    for name, ordinary, k in (("E_+", True, 17), ("E_+*", False, 15)):
        case = first.arithmetic.packet_case(ordinary, True, 5, 4, *raw)
        active = () if ordinary else triples
        row = []
        for label, mod in ablations.items():
            mod.group_loss.cache_clear() if hasattr(mod.group_loss, "cache_clear") else None
            # the ablated modules have their own caches and module-level helpers
            z, _ = mod.signed_bound(k, case, cdfs, single, factors, log, lower_grids, upper_grids, active)
            row.append(f"{label}: f0>={float(z):.6f} ({'>' if z > F(1, 2) else '<='}1/2)")
        print(f"I  {name} k={k}: " + "; ".join(row))
    # metric attribution for the E_+(8) length-8 floor (finding M1)
    w1 = first.wave1
    res = {}
    for metric_name, metric in (("NAF", w1.naf_weight), ("popcount", int.bit_count)):
        rp, rn = w1.local_popcounts(metric)
        res[metric_name] = (rp + rn) / 3
    floor8 = F(313, 1024)
    assert res["NAF"] < floor8 < res["popcount"]
    print(f"J  E_+(8) budget (raw+ + raw-)/3: NAF {float(res['NAF']):.9f} < 313/1024 = {float(floor8):.9f} "
          f"< popcount {float(res['popcount']):.9f}  (popcount metric does NOT clear the length-8 floor)")


def main():
    check_floors()
    check_short_arc()
    check_short_arc_sharpness()
    check_critical()
    check_periodic()
    check_run_ratio()
    check_overlap()
    check_cyclotomic_region()
    check_small_facts()
    import sys
    if "--measure" in sys.argv:
        finite_measurement()
    if "--ablate" in sys.argv:
        ablation_replay()
    print("PASS: S0-Audit-Sonnet independent checks (zero floats in certificates; float only in progress prints)")


if __name__ == "__main__":
    main()
