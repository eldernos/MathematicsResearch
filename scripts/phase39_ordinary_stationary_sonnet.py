#!/usr/bin/env python3
"""Phase 39 Wave I, Track B (independent): exact stationary LP and witness verifier.

Pure standard library.  ALL certificate calculations use exact integer and Fraction arithmetic;
the only clock reading is an integer nanosecond counter used for the final timing line.  The script
(0) audits its own AST for floats, (1) replays the Phase 37 short-arc test from the embedded
Phase 38 certificate CERT, (2) proves by finite extreme-ray checks that the Phase 38 radial floors
are the exact optimum of the multi-width stationary LP, (3) exhibits explicit invariant digit-level
measures with verified primal feasibility that bracket the Phase 38 discrepancy bounds from below,
(4) solves exact rational LPs for carry-exact stationary lifts and turns each optimum into a genuine
periodic SUPERPERIOD witness (every ergodic component has raw mean exactly rho) with an epsilon-mix of
a zero-void 001 carry model (B-C1), (5) checks the B3 and B4 countermodels, the full-information-set
witnesses, and the cycle-decomposition proof of Theorem 10 (B-C4).

The certified occupancy floors in CERT are the Phase 38 certificate (External input, rounded DOWN to
twelve decimals, so each is still a valid lower bound).  This script REPLAYS the arc test from that
embedded table; it does not independently re-establish the arithmetic floors.  Theorem 2 below is
tested for 20 <= n <= 60 only.  Nothing here is a finite digit statistic of an actual series.
Cross-model review is not independent human peer review.
"""

import ast
import bisect
import sys
import time
from fractions import Fraction as F
from pathlib import Path

SCALE = 10**12
C_UPPER = F(1339116, 10**6)   # Phase 37/38: mean ordinary bit cost, upper rational
C_LOWER = F(1339103, 10**6)   # Phase 37 section 4 safe-comparison thresholds
TARGETS = (F(85, 100), F(80, 100))

# k -> ((width G, certified lower raw occupancy numerator over 10**12), ...)
CERT = {
    2: ((7, 679985855881), (8, 750654895964), (9, 813964889875), (10, 856823615630),
        (11, 884995024202), (12, 912832810983), (13, 938819010665), (14, 954560646027),
        (15, 965311695310), (16, 974813910467), (17, 980498526499), (18, 984979467900),
        (19, 988654212284), (20, 991954515881), (21, 993794607499), (22, 994914312589),
        (23, 995856577657), (24, 996233692121), (25, 996539867390), (26, 996615454358),
        (27, 996632393651), (28, 996468278960), (29, 995123872283), (30, 991055179890)),
    3: ((6, 536528536077), (7, 620208669587), (8, 684866707695), (9, 742955865655),
        (10, 789284213597), (11, 831490876203), (12, 864684834070), (13, 888466490153),
        (14, 907247429201), (15, 925805953722), (16, 942841437076), (17, 955040449297),
        (18, 963765804033), (19, 970933170223), (20, 977159976549), (21, 981595895934),
        (22, 984706641518), (23, 987693935786), (24, 990143765376), (25, 992296330809),
        (26, 993803565541), (27, 994719576482), (28, 995466046542), (29, 996089644595),
        (30, 996499429797), (31, 996703546643), (32, 996785676885), (33, 996836068197),
        (34, 996847361059), (35, 996685528281), (36, 995987710071), (37, 994410033163),
        (38, 991272429210)),
    4: ((5, 403445734194), (6, 493410491439), (7, 566419264722), (8, 629179364855),
        (9, 686038256885), (10, 730319476160), (11, 773886344629), (12, 808371882350),
        (13, 840026879305), (14, 866883277034), (15, 887797703596), (16, 904083829013),
        (17, 918169533299), (18, 932088426689), (19, 944769060993), (20, 954640875806),
        (21, 962322354314), (22, 968292532170), (23, 973668056812), (24, 978301906343),
        (25, 981899677704), (26, 984672695756), (27, 986913166457), (28, 989020152245),
        (29, 990857524437), (30, 992454943282), (31, 993696786843), (32, 994591535623),
        (33, 995164547482), (34, 995724400026), (35, 996200231161), (36, 996565719849),
        (37, 996743427989), (38, 996896515624), (39, 996934309107), (40, 996946527929),
        (41, 996954997576), (42, 996794152941), (43, 996335538192), (44, 995449746264),
        (45, 993917545712), (46, 991381053871)),
}
PUBLISHED = {2: F(878996330, 10**9), 3: F(821966245, 10**9), 4: F(805660805, 10**9)}

# Explicit search data: orbit-period range and the anchored arc (n0, j) whose right end is
# the j-th phase 2^j/(2^n0-1) of the period-n0 single-one orbit.
DIGIT_DATA = {2: (30, 70, 44, 39), 3: (12, 60, 25, 21), 4: (10, 50, 22, 18)}
LIFT_DATA = {2: (30, 62, 34, 29), 3: (14, 42, 18, 14), 4: (10, 36, 12, 8)}


# ----------------------------------------------------------------------------- utilities

def dec(x, digits=9, up=False):
    """Decimal string of x truncated (or rounded up) at the given digits, via integers only."""
    x = F(x)
    sign = '-' if x < 0 else ''
    x = abs(x)
    scaled = x * 10**digits
    n = scaled.numerator // scaled.denominator
    if up and n != scaled:
        n += 1
    whole, frac = divmod(n, 10**digits)
    return f"{sign}{whole}.{frac:0{digits}d}"


def ceil_frac(x):
    x = F(x)
    return -((-x.numerator) // x.denominator)


def audit_zero_float():
    """Fail if this very file contains a float or complex literal or a float()/complex() call."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)))
        if isinstance(node, ast.Call):
            name = getattr(node.func, "id", getattr(node.func, "attr", ""))
            assert name not in {"float", "complex"}
    return sum(1 for _ in ast.walk(tree))


def sigma_table(k, c=C_UPPER):
    """Run-mass floors sigma_G = O_G - C/k at the certified widths."""
    return {G: F(n, SCALE) - c / k for G, n in CERT[k]}


def occupancy_table(k):
    return {G: F(n, SCALE) for G, n in CERT[k]}


# ----------------------------------------------------------------------------- exact simplex

def simplex_max(c, a_ub, b_ub, a_eq, b_eq):
    """Maximise c.x, x >= 0, a_ub x <= b_ub, a_eq x = b_eq.  Exact two-phase tableau with
    Bland's rule.  Returns (status, value, x); status is 'optimal' or 'infeasible'."""
    nv = len(c)
    rows = [(list(a), F(b), 'le') for a, b in zip(a_ub, b_ub)]
    rows += [(list(a), F(b), 'eq') for a, b in zip(a_eq, b_eq)]
    m = len(rows)
    norm = []
    for a, b, kind in rows:
        if b < 0:
            a, b = [-x for x in a], -b
            kind = {'le': 'ge', 'eq': 'eq'}[kind]
        norm.append((a, b, kind))
    ncols = nv
    slack, art = {}, {}
    for i, (_, _, kind) in enumerate(norm):
        if kind in ('le', 'ge'):
            slack[i] = ncols
            ncols += 1
    for i, (_, _, kind) in enumerate(norm):
        if kind in ('ge', 'eq'):
            art[i] = ncols
            ncols += 1
    t = [[F(0)] * (ncols + 1) for _ in range(m)]
    basis = []
    for i, (a, b, kind) in enumerate(norm):
        for j, x in enumerate(a):
            t[i][j] = F(x)
        if kind == 'le':
            t[i][slack[i]] = F(1)
            basis.append(slack[i])
        elif kind == 'ge':
            t[i][slack[i]] = F(-1)
            t[i][art[i]] = F(1)
            basis.append(art[i])
        else:
            t[i][art[i]] = F(1)
            basis.append(art[i])
        t[i][ncols] = b

    def pivot(r, col):
        pv = t[r][col]
        t[r] = [x / pv for x in t[r]]
        for i in range(m):
            if i != r and t[i][col] != 0:
                f = t[i][col]
                t[i] = [x - f * y for x, y in zip(t[i], t[r])]
        basis[r] = col

    def run(obj, allowed):
        while True:
            enter = None
            for j in allowed:
                rc = obj[j] - sum(obj[basis[i]] * t[i][j] for i in range(m) if obj[basis[i]] != 0)
                if rc > 0:
                    enter = j
                    break
            if enter is None:
                return
            ratios = [(t[i][ncols] / t[i][enter], basis[i], i) for i in range(m) if t[i][enter] > 0]
            assert ratios, "unbounded"
            pivot(min(ratios, key=lambda q: (q[0], q[1]))[2], enter)

    arts = set(art.values())
    if arts:
        obj1 = [F(0)] * ncols
        for j in arts:
            obj1[j] = F(-1)
        run(obj1, range(ncols))
        if any(basis[i] in arts and t[i][ncols] != 0 for i in range(m)):
            return 'infeasible', None, None
        for i in range(m):
            if basis[i] in arts:
                for j in range(ncols):
                    if j not in arts and t[i][j] != 0:
                        pivot(i, j)
                        break
    obj2 = [F(0)] * ncols
    for j in range(nv):
        obj2[j] = F(c[j])
    run(obj2, [j for j in range(ncols) if j not in arts])
    x = [F(0)] * nv
    for i in range(m):
        if basis[i] < nv:
            x[basis[i]] = t[i][ncols]
    return 'optimal', sum(F(c[j]) * x[j] for j in range(nv)), x


# ----------------------------------------------------------------------------- arc test

def arc_gap(floors):
    """Phase 37 short-arc test, re-derived from its note.  floors[r] is a lower density of phases
    at circle norm >= 2^(-r-1).  Returns the proved lower bound on 1 - D^+ (as a Fraction)."""
    tests = []
    for radius, floor in floors.items():
        for chain in range(2, 65):
            length = F((1 << (chain - 1)) - 1, 1 << (chain + radius))
            exclusion = F(1, chain)
            if radius >= 2:
                exclusion = max(exclusion, min(F(1, 5), F(radius - 1, chain + radius - 2)))
            tests.append((length, min(exclusion, floor)))
    tests.sort()
    lengths = [length for length, _ in tests]
    suffix = [F(0)] * (len(tests) + 1)
    for i in range(len(tests) - 1, -1, -1):
        suffix[i] = max(suffix[i + 1], tests[i][1])
    edges = {F(0), F(1, 4)} | set(lengths)
    return min(e + suffix[bisect.bisect_right(lengths, e)] for e in edges)


def radial_floors(slope):
    """b_r = (r+1)*slope for r = 1..8 (phase-norm floors implied by the run-mass floor of slope)."""
    return {r: (r + 1) * slope for r in range(1, 9)}


def d_upper(floors):
    return 1 - arc_gap(floors)


def phase38_floors(k):
    """Phase 38 construction: floor_r = max over certified widths of ((min(r,G-1)+1)/(G-1)) sigma_G."""
    sg = sigma_table(k)
    return {r: max(F(min(r, G - 1) + 1, G - 1) * s for G, s in sg.items()) for r in range(1, 9)}


def hull_slope(k):
    sg = sigma_table(k)
    star = max(sg, key=lambda G: sg[G] / (G - 1))
    return star, sg[star] / (star - 1)


# ----------------------------------------------------------------------------- periodic digit words

def zero_runs(word):
    i = word.index(1)
    w = word[i + 1:] + word[:i + 1]
    runs, cur = [], 0
    for b in w:
        if b == 0:
            cur += 1
        else:
            if cur:
                runs.append(cur)
            cur = 0
    return runs


class Orbit:
    """Periodic digit word: exact run statistics and doubling-orbit phases in [0, 1)."""

    def __init__(self, word):
        self.word = tuple(word)
        self.n = len(word)
        self.runs = zero_runs(word) if 1 in word else []
        self._s = {}
        m = (1 << self.n) - 1
        phases = []
        for s in range(self.n):
            num = 0
            for i in range(self.n):
                num = (num << 1) | word[(s + i) % self.n]
            q = F(num, m)
            phases.append(F(0) if q == 1 else q)   # 1^infinity sits at the circle point 0
        self.phases = sorted(phases)

    def run_mass(self, G):
        if G not in self._s:
            self._s[G] = F(sum(min(r, G - 1) for r in self.runs), self.n)
        return self._s[G]

    def tail(self, g):
        """N_g: density of zero runs of length >= g."""
        return F(sum(1 for r in self.runs if r >= g), self.n)

    def freq(self, pattern):
        w = self.word + self.word[:len(pattern) - 1]
        return F(sum(1 for i in range(self.n) if w[i:i + len(pattern)] == tuple(pattern)), self.n)

    def count_le(self, y):
        return bisect.bisect_right(self.phases, y)


def single(n):
    return Orbit([0] * (n - 1) + [1])


def periodic_discrepancy(orbit):
    """Exact extreme circular-arc discrepancy of the periodic orbit measure."""
    return mixture_discrepancy([orbit], [F(1)])


def mixture_discrepancy(orbits, weights):
    """max over circular arcs of (mass - length); the sup is approached with endpoints at atoms."""
    mass = {}
    for o, w in zip(orbits, weights):
        if w:
            for p in o.phases:
                mass[p] = mass.get(p, F(0)) + w / o.n
    pts = sorted(mass)
    cum = [F(0)]
    for p in pts:
        cum.append(cum[-1] + mass[p])
    total, best = cum[-1], F(0)
    for i, p in enumerate(pts):
        for j in range(i, len(pts)):
            best = max(best, cum[j + 1] - cum[i] - (pts[j] - p))
            if j > i:
                best = max(best, cum[i + 1] + total - cum[j] - ((1 - pts[j]) + p))
    return best


def anchored_excess(orbits, weights, y):
    return sum(w * F(o.count_le(y), o.n) for o, w in zip(orbits, weights)) - y


# ----------------------------------------------------------------------------- section 1

def check_phase38_reproduction():
    out = {}
    for k in (2, 3, 4):
        d = d_upper(phase38_floors(k))
        assert d <= PUBLISHED[k] and d > PUBLISHED[k] - F(2, 10**9), (k, dec(d, 12))
        out[k] = d
    return out


# ----------------------------------------------------------------------------- section 2

def check_hull_theorem(upper):
    """Theorem 1: the Phase 38 radial floors are the exact minima of the multi-width LP."""
    report = {}
    for k in (2, 3, 4):
        sg = sigma_table(k)
        star, s = hull_slope(k)
        # (a) dual certificate: on every extreme ray e_m = 1[g<=m] of nonincreasing N, the functional
        #     b_r = N_1 + sum_{g<=r} N_g dominates (r+1)/(G*-1) times S_{G*} = sum_{g<G*} N_g.
        for r in range(1, star):
            for m in range(1, star):
                assert 1 + min(r, m) >= F((r + 1) * m, star - 1)
        # (b) the floors used by Phase 38 are exactly (r+1)s*
        floors = phase38_floors(k)
        assert all(floors[r] == (r + 1) * s for r in range(1, 9)), k
        # (c) primal attainment: two single-one orbits that match S_{G*} with equality
        n1 = ceil_frac(1 / s) - 1
        n2 = n1 + 1
        assert F(1, n2) < s < F(1, n1)
        w1 = (s - F(1, n2)) / (F(1, n1) - F(1, n2))
        orbits, weights = [single(n1), single(n2)], [w1, 1 - w1]
        for G, sig in sg.items():
            assert sum(w * o.run_mass(G) for o, w in zip(orbits, weights)) >= sig
        for r in range(1, 9):
            b = sum(w * (o.tail(1) + sum(o.tail(g) for g in range(1, r + 1))) for o, w in zip(orbits, weights))
            assert b == (r + 1) * s
        report[k] = (star, s, n1)
    return report


# ----------------------------------------------------------------------------- section 3

def check_arc_test_sharpness():
    """Theorem 2: with floors (r+1)/n the arc test returns the exact periodic discrepancy of the
    period-n single-one orbit up to an error below 2^(-n/2), TESTED for 20 <= n <= 60 only."""
    worst = F(0)
    for n in range(20, 61):
        up = d_upper(radial_floors(F(1, n)))
        low = periodic_discrepancy(single(n))
        assert low <= up < low + F(1, 1 << (n // 2)), n
        worst = max(worst, up - low)
    return worst


def digit_barrier(k, upper):
    """Theorem 3: witness search by exact LP over mixtures of single-one orbits with periods in a stored range
    (digit-level information only).  The LP maximises the excess at ONE anchored endpoint; the reported D(mu) is the
    exact arc supremum of the resulting measure.  Only the bracket [D(mu), Phase 38 upper bound] is claimed."""
    lo, hi, n0, j = DIGIT_DATA[k]
    sg = sigma_table(k)
    ns = list(range(lo, hi + 1))
    orbits = [single(n) for n in ns]
    y = F(1 << j, (1 << n0) - 1)
    a_ub = [[-o.run_mass(G) for o in orbits] for G in sorted(sg)]
    b_ub = [-sg[G] for G in sorted(sg)]
    status, value, x = simplex_max([F(o.count_le(y), o.n) for o in orbits], a_ub, b_ub, [[F(1)] * len(ns)], [F(1)])
    assert status == 'optimal'
    # B-C2: explicit PRIMAL FEASIBILITY of the reported witness (the value is a witness, not a certified optimum)
    assert sum(x) == 1 and min(x) >= 0
    for G in sorted(sg):
        assert sum(w * o.run_mass(G) for o, w in zip(orbits, x)) >= sg[G], (k, G)
    barrier = value - y
    chosen = [(o, w) for o, w in zip(orbits, x) if w]
    assert anchored_excess([o for o, _ in chosen], [w for _, w in chosen], y) == barrier
    full = mixture_discrepancy([o for o, _ in chosen], [w for _, w in chosen])
    assert barrier <= full <= upper[k], k
    return barrier, full, [(o.n, w) for o, w in chosen]


# ----------------------------------------------------------------------------- section 4



def threshold_slope(target):
    """Exact bisection bracket (lo, hi], width 2^-60, for the critical slope s_crit of the strict test
    'arc test proves D^+ < target': the test fails at lo and passes at hi, and the arc-test bound is continuous in
    the slope, so the verdict is s > s_crit and hi is an UPPER bracket for s_crit."""
    lo, hi = F(0), F(1, 4)
    for _ in range(60):
        mid = (lo + hi) / 2
        if d_upper(radial_floors(mid)) < target:
            hi = mid
        else:
            lo = mid
    assert d_upper(radial_floors(lo)) >= target > d_upper(radial_floors(hi))
    return lo, hi


def necessity_period(target):
    """Largest n with D_n < target; the single-one orbit of period n+1 is then a barrier."""
    n = 6
    while periodic_discrepancy(single(n + 1)) < target:
        n += 1
    return n


def check_thresholds():
    rows = {}
    for target in TARGETS:
        n_t = necessity_period(target)
        s_lo, s_suff = threshold_slope(target)
        # necessity: the orbit of period n_t+1 has D >= target, and every orbit of period 6 <= n <= n_t has D < target
        assert periodic_discrepancy(single(n_t + 1)) >= target
        assert all(periodic_discrepancy(single(n)) < target for n in range(6, n_t + 1))
        # strict verdict: slope hi proves D+ < target, the necessity slope 1/(n_t+1) does not; s_crit lies in (lo, hi]
        assert d_upper(radial_floors(s_suff)) < target <= d_upper(radial_floors(F(1, n_t + 1)))
        assert F(1, n_t + 1) < s_suff
        rows[target] = (n_t, s_suff)
    return rows


# ----------------------------------------------------------------------------- section 5

def check_fixed_run_countermodels():
    """Theorem 4 (necessity side): a measure with exact run mass sigma_G = (G-1)/n for ONE width G has
    D = D_n.  The floors implied by sigma_G alone cannot beat the single-one bottleneck 1/(2^n-1)."""
    out = {}
    for n in (34, 44, 45):
        o = single(n)
        assert o.run_mass(n) == F(n - 1, n)
        out[n] = periodic_discrepancy(o)
    return out


# ----------------------------------------------------------------------------- section 6: raw-level lifts

def carry_vector(n, a):
    """Carry cuts c_j in {0,1} for the word 0^(n-1) 1 (the 1 at index n-1): the active cuts are the a
    cuts n-1, 0, 1, ..., a-2 (a carry turned on at the 1 and carried through a-1 zeros)."""
    c = [0] * n
    for t in range(a):
        c[(n - 1 + t) % n] = 1
    return c


def comp_stats(digits, carry, widths):
    """Raw columns R_j = d_j + 2c_{j-1} - c_j (must be >= 0), mean E R, and the unoccupied-window
    density unocc_G = density of cuts j with R_{j+1} = ... = R_{j+G} = 0 (cyclic)."""
    n = len(digits)
    raw = [digits[j] + 2 * carry[(j - 1) % n] - carry[j] for j in range(n)]
    assert min(raw) >= 0
    zero_after = []
    for j in range(n):
        run = 0
        while run < 4 * n and raw[(j + 1 + run) % n] == 0:
            run += 1
        zero_after.append(run)
    unocc = {G: F(sum(1 for x in zero_after if x >= G), n) for G in widths}
    return F(sum(raw), n), unocc


def single_lift(n, rho, widths):
    """Mix the carry variants a = 0 and a = ceil(rho*n - 1) of 0^(n-1)1 to raw mean exactly rho."""
    digits = [0] * (n - 1) + [1]
    a_hi = max(ceil_frac(rho * n - 1), 1)
    assert a_hi <= n - 1
    er0, un0 = comp_stats(digits, carry_vector(n, 0), widths)
    er1, un1 = comp_stats(digits, carry_vector(n, a_hi), widths)
    theta = (er1 - rho) / (er1 - er0)
    assert 0 <= theta <= 1 and theta * er0 + (1 - theta) * er1 == rho
    return {G: theta * un0[G] + (1 - theta) * un1[G] for G in widths}, theta, a_hi


def check_unocc_monotone():
    """Lemma 5 ingredient: unocc_G(a) = max(0, n-a-G+1) for a >= 1 and n-G for a = 0, so
    the unoccupied density is nonincreasing in the carry length a, hence in rho."""
    for n in (12, 20, 31):
        digits = [0] * (n - 1) + [1]
        for G in (3, 6, 9):
            prev = None
            for a in range(0, n):
                _, un = comp_stats(digits, carry_vector(n, a), [G])
                want = max(0, n - a - G + 1) if a >= 1 else max(0, n - G)
                assert un[G] * n == want, (n, G, a, un[G] * n, want)
                if a >= 1:
                    assert prev is None or un[G] <= prev
                    prev = un[G]
    return True


# Superperiod construction (B-C1).  One digit at offset 0 of each n-cycle; a cycle with `a` carry cuts has
# carry cuts at offsets 0..a-1 and occupied (raw > 0) offsets {0} for a = 0 and {1,...,a} for a >= 1.  The two
# carry variants are laid out as P cycles of a followed by Q cycles of a2 in ONE periodic superperiod, so the
# superperiod is a single ergodic component with raw mean (P(1+a) + Q(1+a2)) / (n (P+Q)).

def variant_gap(n, a, a2):
    """Raw-zero gap from the last occupied column of an a-cycle to the first occupied column of the next cycle (a2)."""
    z = n - 1 if a == 0 else n - 1 - a
    return z + (1 if a2 >= 1 else 0)


def gap_count(g, G):
    return max(0, g - G + 1)


def super_unocc_counts(n, a, a2, P, Q, widths):
    """Exact number of cuts with >= G raw-zero columns after them in the cyclic superperiod (P cycles of a, then
    Q cycles of a2): (P-1) a-a gaps, one a-a2 junction, (Q-1) a2-a2 gaps and one a2-a junction."""
    out = {}
    for G in widths:
        if P == 0:
            tot = Q * gap_count(variant_gap(n, a2, a2), G)
        elif Q == 0:
            tot = P * gap_count(variant_gap(n, a, a), G)
        else:
            tot = ((P - 1) * gap_count(variant_gap(n, a, a), G) + gap_count(variant_gap(n, a, a2), G)
                   + (Q - 1) * gap_count(variant_gap(n, a2, a2), G) + gap_count(variant_gap(n, a2, a), G))
        out[G] = tot
    return out


def explicit_super(n, a, a2, P, Q):
    digits, carry = [], []
    for aa, cnt in ((a, P), (a2, Q)):
        for _ in range(cnt):
            digits += [1] + [0] * (n - 1)
            carry += [1] * aa + [0] * (n - aa)
    return digits, carry


def check_super_formula():
    """The closed-form gap formulas agree with explicit cyclic raw sequences, and each junction changes the
    unoccupied count of the weighted pure variants by at most one."""
    count = 0
    for n in (9, 12, 20):
        for a, a2 in ((0, 3), (0, n - 1), (3, 5), (5, 0), (1, 2), (n - 1, 1), (2, 2), (0, 0)):
            for P, Q in ((1, 1), (2, 3), (3, 1), (1, 0), (0, 2)):
                if P + Q == 0:
                    continue
                digits, carry = explicit_super(n, a, a2, P, Q)
                T = len(digits)
                widths = [2, 3, 6, 9]
                er, un = comp_stats(digits, carry, widths)
                assert er == F(P * (1 + a) + Q * (1 + a2), T)
                tot = super_unocc_counts(n, a, a2, P, Q, widths)
                old = {G: P * gap_count(variant_gap(n, a, a), G) + Q * gap_count(variant_gap(n, a2, a2), G) for G in widths}
                for G in widths:
                    assert un[G] * T == tot[G], (n, a, a2, P, Q, G)
                    assert abs(tot[G] - old[G]) <= 2, (n, a, a2, P, Q, G)
                    count += 1
    return count


def super_component(n, rho):
    """Proportions of the two carry variants a = 0 and a_hi for raw mean exactly rho (as in single_lift)."""
    a_hi = max(ceil_frac(rho * n - 1), 1)
    er0, er1 = F(1, n), F(1 + a_hi, n)
    theta = (er1 - rho) / (er1 - er0)
    assert 0 <= theta <= 1
    return a_hi, theta.numerator, theta.denominator - theta.numerator, theta.denominator   # a_hi, P0, Q0, v


def local_raw(digits, carry):
    n = len(digits)
    raw = [digits[j] + 2 * carry[(j - 1) % n] - carry[j] for j in range(n)]
    assert min(raw) >= 0
    return raw


def max_zero_run(raw):
    n = len(raw)
    best = run = 0
    for j in range(2 * n):
        if raw[j % n] == 0:
            run += 1
            best = max(best, min(run, n))
        else:
            run = 0
    return best


def reduced_block_check(pattern, max_m_cap=3):
    """Local structure of the single-block model: digits = `pattern` repeated, carries turned on at the first one
    for m cuts.  For every T = len(pattern)*M and 1 <= m <= T-6: raw >= 0, mean = f_1 + m/T, and the longest raw
    void is at most 3 (the void straddling the start of the block), independent of T and m."""
    L = len(pattern)
    f1 = F(sum(pattern), L)
    worst = 0
    for M in range(3, 9):
        T = L * M
        digits = list(pattern) * M
        j0 = digits.index(1)
        for m in range(1, T - 5):
            carry = [0] * T
            for t in range(m):
                carry[(j0 + t) % T] = 1
            raw = local_raw(digits, carry)
            assert F(sum(raw), T) == f1 + F(m, T)
            worst = max(worst, max_zero_run(raw))
    assert worst <= max_zero_run_bound(pattern)
    return worst


def max_zero_run_bound(pattern):
    """Longest digit-zero run in the cyclic pattern, plus the one position whose raw value is 0 at the block start."""
    n = len(pattern)
    best = run = 0
    for j in range(2 * n):
        if pattern[j % n] == 0:
            run += 1
            best = max(best, min(run, n))
        else:
            run = 0
    return best + 1


def block_model(pattern, k, rho=None):
    """Exact scale of the single-block model with raw mean rho = C_LOWER/k: T = lcm(len, den(rho - f1)) and
    m = (rho - f1) T active carry cuts.  Returns (T, m, f1, rho)."""
    rho = C_LOWER / k if rho is None else rho
    f1 = F(sum(pattern), len(pattern))
    d = rho - f1
    assert d >= 0
    L = len(pattern)
    den = d.denominator
    T = den * L // gcd_int(den, L)
    m = d * T
    assert m.denominator == 1
    m = m.numerator
    assert 1 <= m <= T - 6
    assert f1 + F(m, T) == rho          # raw mean f_1 + (carry density) is exactly rho
    return T, m, f1, rho


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def lift_barrier(k, eps=F(1, 10**5)):
    """Theorem 6: exact LP over mixtures of single-one lifts with raw mean C_LOWER/k per component (the limit
    value B), converted into genuine superperiod witnesses: every ergodic component has raw mean exactly rho; the
    certified raw occupancy O_G is imposed on the MIXTURE; a rational weight eps of the zero-void 001 carry model
    (digits 001, one block of (rho-1/3)T carry cuts) restores slack for the junction cuts."""
    lo, hi, n0, j = LIFT_DATA[k]
    rho = C_LOWER / k
    occ = occupancy_table(k)
    widths = sorted(occ)
    ns = list(range(lo, hi + 1))
    lifts = [single_lift(n, rho, widths) for n in ns]
    orbits = [single(n) for n in ns]
    y = F(1 << j, (1 << n0) - 1)
    a_ub = [[lifts[i][0][G] for i in range(len(ns))] for G in widths]
    b_ub = [1 - occ[G] for G in widths]
    status, value, x = simplex_max([F(o.count_le(y), o.n) for o in orbits], a_ub, b_ub, [[F(1)] * len(ns)], [F(1)])
    assert status == 'optimal'
    # independent re-verification of the LP primal point
    assert sum(x) == 1 and min(x) >= 0
    for G in widths:
        assert sum(x[i] * lifts[i][0][G] for i in range(len(ns))) <= 1 - occ[G]
    barrier = anchored_excess(orbits, x, y)
    assert barrier == value - y
    chosen = [(o, w) for o, w in zip(orbits, x) if w]
    full = mixture_discrepancy([o for o, _ in chosen], [w for _, w in chosen])
    assert barrier <= full
    # ---- superperiod witness
    minslack = min(1 - occ[G] for G in widths)
    model_T, model_m, model_f1, _ = block_model([0, 0, 1], k)
    comp_unocc = {}
    for i, n in enumerate(ns):
        if not x[i]:
            continue
        a_hi, P0, Q0, v = super_component(n, rho)
        T0 = n * v
        r = max(1, ceil_frac(F(2) / (eps * minslack * T0)))
        P, Q = P0 * r, Q0 * r
        T = n * (P + Q)
        assert F(2, T) <= eps * minslack
        # every superperiod is ONE ergodic component with raw mean exactly rho
        assert F(P * 1 + Q * (1 + a_hi), T) == rho
        cnt = super_unocc_counts(n, 0, a_hi, P, Q, widths)
        comp_unocc[n] = {G: F(cnt[G], T) for G in widths}
        # junctions change the weighted pure-variant count by at most 2 cuts, i.e. at most 2/T in density
        for G in widths:
            assert comp_unocc[n][G] <= lifts[i][0][G] + F(2, T)
    wit_orbits = [single(n) for n in comp_unocc] + [Orbit([0, 0, 1])]
    weights = [(1 - eps) * x[ns.index(n)] for n in comp_unocc] + [eps]
    assert sum(weights) == 1
    for G in widths:
        # the zero-void model contributes 0 unoccupied density at every certified width (all G >= 5 > 4)
        assert G >= 5
        un = sum((1 - eps) * x[ns.index(n)] * comp_unocc[n][G] for n in comp_unocc)
        assert un <= 1 - occ[G], (k, G)
    wit_barrier = anchored_excess(wit_orbits, weights, y)
    assert wit_barrier >= barrier - 2 * eps
    wit_full = mixture_discrepancy(wit_orbits, weights)
    assert wit_barrier <= wit_full
    return barrier, full, [(o.n, w) for o, w in chosen], (wit_barrier, wit_full, eps, model_T, model_m)


def lift_min_digit_density(k):
    """Smallest digit density f_1 reachable by the single-one lift family under the raw constraints
    (B3: gives the largest mean carry c = rho - f_1 compatible with the certified O_G)."""
    lo, hi, _, _ = LIFT_DATA[k]
    rho = C_LOWER / k
    occ = occupancy_table(k)
    widths = sorted(occ)
    ns = list(range(lo, hi + 1))
    lifts = [single_lift(n, rho, widths) for n in ns]
    a_ub = [[lifts[i][0][G] for i in range(len(ns))] for G in widths]
    b_ub = [1 - occ[G] for G in widths]
    status, value, x = simplex_max([F(-1, n) for n in ns], a_ub, b_ub, [[F(1)] * len(ns)], [F(1)])
    assert status == 'optimal'
    return -value, [(n, w) for n, w in zip(ns, x) if w]


# ----------------------------------------------------------------------------- section 7: word-floor necessity

# (k, word, target in percent, floor v, period of single-one orbit A, period of word orbit B,
#  weight w of B, anchor y).  Each is an explicit digit-level invariant measure.
WORD_WITNESS = (
    (2, '110', 85, F(1, 80), 44, 45, F(9, 16), F(549755813888, 17592186044415)),
    (2, '101', 85, F(1, 80), 59, 38, F(19, 40), F(10737418240, 274877906943)),
    (2, '110', 80, F(3, 100), 59, 33, F(99, 100), F(402653184, 8589934591)),
    (2, '101', 80, F(1, 40), 30, 40, F(1), F(8589934592, 219902325555)),
    (3, '110', 80, F(1, 100), 27, 23, F(23, 100), F(8388608, 134217727)),
    (3, '101', 80, F(3, 400), 29, 16, F(3, 25), F(33554432, 536870911)),
    (4, '110', 80, F(1, 400), 22, 35, F(7, 80), F(262144, 4194303)),
    (4, '101', 80, F(989533103, 13 * 88281250000), 23, 13, F(989533103, 88281250000), F(524288, 8388607)),
)


def word_orbit(word, n):
    if word == '110':
        return Orbit([0] * (n - 2) + [1, 1])
    return Orbit([0] * (n - 3) + [1, 0, 1])


def check_word_witnesses():
    """Theorem 7 (necessity): any proof of D+ < target from {S_G >= sigma_G} plus a floor mu[w] >= v'
    must use v' strictly larger than the listed v: an explicit invariant measure satisfies all
    certified run-mass floors and mu[w] >= v yet has an anchored arc excess >= target."""
    rows = []
    for k, word, pct, v, nA, nB, w, y in WORD_WITNESS:
        sg = sigma_table(k)
        a, b = single(nA), word_orbit(word, nB)
        weights = [1 - w, w]
        for G, sig in sg.items():
            assert (1 - w) * a.run_mass(G) + w * b.run_mass(G) >= sig, (k, word, G)
        pattern = (1, 1, 0) if word == '110' else (1, 0, 1)
        assert (1 - w) * a.freq(pattern) + w * b.freq(pattern) >= v
        excess = anchored_excess([a, b], weights, y)
        assert excess >= F(pct, 100), (k, word, pct, dec(excess, 9))
        rows.append((k, word, pct, v, excess))
    return rows


# ----------------------------------------------------------------------------- section 8: B3 carry bounds

def check_b3():
    """B3.  Stationary identity E R = f_1 + cbar.  With the certified floors, cbar <= C_UPPER/k - s* (B-C3: the
    upper bound must use the UPPER end of the mean enclosure; C_LOWER is reserved for constructed models)."""
    rows = {}
    claimed = {2: F(647120, 10**6), 3: F(407861, 10**6), 4: F(290831, 10**6)}
    for k in (2, 3, 4):
        rho_lo = C_LOWER / k
        rho_up = C_UPPER / k
        star, s = hull_slope(k)
        cmax = rho_up - s                     # arithmetic upper bound on cbar (C_UPPER, rounded UP when printed)
        assert cmax <= claimed[k] and claimed[k] - cmax < F(1, 10**6), k
        # raw identity on explicit lifts (identity only; the witnesses are in check_full_I_witnesses)
        n1 = ceil_frac(1 / s) - 1
        for n in (n1, n1 + 1):
            digits = [0] * (n - 1) + [1]
            for a_cuts in (0, 5, n - 1):
                er, _ = comp_stats(digits, carry_vector(n, a_cuts), [3])
                assert er == F(1, n) + F(a_cuts, n)
        rows[k] = (rho_lo, s, cmax, rho_lo - F(1, 2))
    return rows


def check_full_I_witnesses():
    """B-M2: full-information-set witnesses.  Each is a periodic digit pattern with a single block of exactly
    (rho - f_1) T carry cuts started at a one: R >= 0, E R = rho exactly, longest raw void <= 3 < every certified
    width (>= 5), hence unocc_G = 0 for every certified G.  Rows: (k, pattern, f_1)."""
    rows = []
    for k, pattern in ((2, [0, 1, 1]), (2, [0, 1]), (2, [0, 0, 1]), (3, [0, 0, 1]), (4, [0, 0, 1])):
        T, m, f1, rho = block_model(pattern, k)
        reduced_block_check(pattern)
        widths = [G for G, _ in CERT[k]]
        assert min(widths) > max_zero_run_bound(pattern)
        # the digit word has no 000 for the 001 pattern, and no 11 / 101 for the 001 pattern
        o = Orbit(pattern)
        if pattern == [0, 0, 1]:
            assert o.freq((0, 0, 0)) == 0 and o.freq((1, 1)) == 0 and o.freq((1, 0, 1)) == 0
        rows.append((k, pattern, f1, T, m))
    return rows


# ----------------------------------------------------------------------------- Theorem 10 (cycle decomposition)

def window_law_of_cycle(vertices, m):
    """Law of the length-m windows of the periodic orbit that follows the cyclic word `vertices`."""
    n = len(vertices)
    law = {}
    for i in range(n):
        w = tuple(vertices[(i + t) % n] for t in range(m))
        law[w] = law.get(w, F(0)) + F(1, n)
    return law


def decompose_circulation(flow):
    """Cycle decomposition of an integer circulation on a graph with edges (u, v): returns (cycle, multiplicity)."""
    flow = {e: c for e, c in flow.items() if c}
    out = []
    while flow:
        start = next(iter(flow))[0]
        walk, pos, cur = [start], {start: 0}, start
        while True:
            e = next(e for e in flow if e[0] == cur)
            cur = e[1]
            walk.append(cur)
            if cur in pos:
                cyc = walk[pos[cur]:]
                break
            pos[cur] = len(walk) - 1
        edges = [(cyc[i], cyc[i + 1]) for i in range(len(cyc) - 1)]
        mult = min(flow[e] for e in edges)
        for e in edges:
            flow[e] -= mult
            if not flow[e]:
                del flow[e]
        out.append((cyc[:-1], mult))
    return out


def strongly_connected_components(edges):
    verts = sorted({u for u, _ in edges} | {v for _, v in edges})
    reach = {u: {u} for u in verts}
    changed = True
    while changed:
        changed = False
        for u, v in edges:
            for w in list(reach[v]):
                if w not in reach[u]:
                    reach[u].add(w)
                    changed = True
    comps = []
    for u in verts:
        comp = frozenset(w for w in verts if w in reach[u] and u in reach[w])
        if comp not in comps:
            comps.append(comp)
    return comps


def check_theorem10():
    """B-C4.  A shift-invariant rational window law on a FINITE alphabet defines a balanced flow on the de Bruijn
    graph; its support may be disconnected, so one Eulerian circuit need not exist, but the integer circulation
    decomposes into cycles and the mixture of the cycle orbit measures with length-proportional weights reproduces
    the law exactly with entropy zero."""
    tests = []
    third = F(1, 3)
    # (a) the referee example: mixture of the point mass 0^inf and Bernoulli on {1,2}; windows of length 2 and 3
    for m in (2, 3):
        law = {tuple([0] * m): F(1, 2)}
        for w in itertools_product((1, 2), m):
            law[w] = F(1, 2) * F(1, 2 ** m)
        tests.append(('point mass + Bernoulli{1,2}', m, law))
    # (b) point mass 0 mixed with a stationary Markov chain on {1,2}: P = [[1/2,1/2],[1/3,2/3]], pi = (2/5,3/5)
    pi = {1: F(2, 5), 2: F(3, 5)}
    P = {(1, 1): F(1, 2), (1, 2): F(1, 2), (2, 1): F(1, 3), (2, 2): F(2, 3)}
    law = {(0, 0, 0): third}
    for a_ in (1, 2):
        for b_ in (1, 2):
            for c_ in (1, 2):
                law[(a_, b_, c_)] = (1 - third) * pi[a_] * P[(a_, b_)] * P[(b_, c_)]
    tests.append(('point mass 0 + Markov chain', 3, law))
    n_cycles = 0
    for name, m, law in tests:
        assert sum(law.values()) == 1
        # shift invariance: the (m-1)-prefix and (m-1)-suffix marginals agree (balanced flow)
        pre, suf = {}, {}
        for w, pr in law.items():
            pre[w[:-1]] = pre.get(w[:-1], F(0)) + pr
            suf[w[1:]] = suf.get(w[1:], F(0)) + pr
        assert pre == suf
        den = 1
        for pr in law.values():
            den = den * pr.denominator // gcd_int(den, pr.denominator)
        flow = {(w[:-1], w[1:]): int(pr * den) for w, pr in law.items() if pr}
        comps = strongly_connected_components(list(flow))
        assert len(comps) >= 2, name                      # disconnected support: no single Eulerian circuit
        cycles = decompose_circulation(flow)
        total = sum(flow.values())
        mix = {}
        for cyc, mult in cycles:
            word = [v[0] for v in cyc]                    # vertices are (m-1)-words; the first symbols spell the cyclic word
            weight = F(len(cyc) * mult, total)
            for w, pr in window_law_of_cycle(word, m).items():
                mix[w] = mix.get(w, F(0)) + weight * pr
            n_cycles += 1
        assert mix == law, name
        # a single periodic orbit has strongly connected support, so it cannot match this law
        assert len(comps) > 1
    return len(tests), n_cycles


def itertools_product(alphabet, m):
    out = [()]
    for _ in range(m):
        out = [w + (a_,) for w in out for a_ in alphabet]
    return out


# ----------------------------------------------------------------------------- section 9: B4 entropy

def de_bruijn(m):
    """Lexicographically least binary de Bruijn sequence of order m (period 2^m)."""
    a = [0] * (2 * m)
    seq = []

    def db(t, p):
        if t > m:
            if m % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


def check_entropy_countermodels():
    """Theorem 9.  The de Bruijn orbit B(2,m) has every word of length <= m with frequency exactly
    2^-w (the Bernoulli(1/2) value), hence the w-th conditional entropy equals log 2 for w < m, yet it
    has only 2^m distinct blocks of every length >= m, so its entropy is <= m*log2/j for all j: zero."""
    rows = []
    for m in range(1, 11):
        seq = de_bruijn(m)
        n = len(seq)
        assert n == 1 << m
        ext = seq + seq[:m]
        for w in range(1, m + 1):
            counts = {}
            for i in range(n):
                key = tuple(ext[i:i + w])
                counts[key] = counts.get(key, 0) + 1
            assert len(counts) == 1 << w and set(counts.values()) == {n >> w}
        for j in (m, m + 1, 2 * m, 3 * m):
            ext_j = seq * (j // n + 2)
            assert len({tuple(ext_j[i:i + j]) for i in range(n)}) == 1 << m
        rows.append((m, n))
    return rows


def check_xor_bridge_countermodel():
    """The bridge h(d) >= h(R mod 2) - h(c mod 2) is vacuous for periodic stationary models: both
    sides vanish.  Explicit identity check on a de Bruijn digit stream with carries c_j = d_j."""
    seq = de_bruijn(6)
    n = len(seq)
    c = list(seq)
    raw = [seq[j] + 2 * c[(j - 1) % n] - c[j] for j in range(n)]
    assert all(r == 2 * seq[(j - 1) % n] for j, r in enumerate(raw))
    return n


# ----------------------------------------------------------------------------- driver

def main():
    t0 = time.perf_counter_ns()
    nodes = audit_zero_float()
    print(f"[audit] AST of this script: {nodes} nodes, no float or complex literal or call")
    upper = check_phase38_reproduction()
    for k in (2, 3, 4):
        print(f"[phase38] E({1 << k}): arc test from rounded-down floors gives D+ <= {dec(upper[k], 12, up=True)}")
    hull = check_hull_theorem(upper)
    for k, (star, s, n1) in hull.items():
        print(f"[hull] E({1 << k}): binding width G*={star}, slope s*={dec(s, 9)} (n*={dec(1 / s, 4)}); "
              f"floors (r+1)s* are LP-optimal, attained by orbits of periods {n1},{n1 + 1}")
    print(f"[sharp] arc test vs exact single-one orbit discrepancy: max gap {dec(check_arc_test_sharpness(), 18, up=True)} (n=20..60)")
    for k in (2, 3, 4):
        b, full, support = digit_barrier(k, upper)
        print(f"[digit] E({1 << k}): exact barrier {dec(b, 13)} <= D(mu) {dec(full, 13)} <= Phase38 {dec(upper[k], 13, up=True)}; "
              f"gap {dec(upper[k] - full, 13, up=True)}; support periods {[n for n, _ in support]}")
    for target, (n_t, s_suff) in check_thresholds().items():
        print(f"[threshold] D+ < {dec(target, 2)}: the strict test passes for s > s_crit with 1/{n_t + 1} <= s_crit <= {dec(s_suff, 7, up=True)} "
              f"(upper bracket); s=1/n certainly works for n < {dec(1 / s_suff, 3)}")
    fixed = check_fixed_run_countermodels()
    print("[fixed-run] single-one orbits: " + ", ".join(f"D_{n}={dec(d, 9)}" for n, d in fixed.items()))
    check_unocc_monotone()
    print("[lift] unocc_G(a) = max(0,n-a-G+1) (a>=1), n-G (a=0): nonincreasing in carry length verified")
    print(f"[lift] superperiod gap formulas agree with explicit cyclic raw sequences: {check_super_formula()} checks")
    for pat in ([0, 0, 1], [0, 1], [0, 1, 1]):
        print(f"[model] pattern {''.join(map(str, pat))}: longest raw void <= {reduced_block_check(pat)} (bound {max_zero_run_bound(pat)}) "
              f"for every T = {len(pat)}M (3<=M<=8), 1 <= m <= T-6")
    for k in (2, 3, 4):
        b, full, support, wit = lift_barrier(k)
        print(f"[lift] E({1 << k}): LP limit value {dec(b, 9)} <= D(mu_LP) {dec(full, 9)}  (Phase 38: {dec(upper[k], 9, up=True)}); "
              f"support periods {[n for n, _ in support]}")
        print(f"[lift] E({1 << k}): superperiod witness (eps = {wit[2]}, zero-void model T = {wit[3]}, m = {wit[4]}): "
              f"anchored excess {dec(wit[0], 9)} <= D(mu_eps) {dec(wit[1], 9)}; exact per-component raw mean rho, certified O_G on the mixture")
        assert wit[1] > {2: F(85, 100), 3: F(80, 100), 4: F(79, 100)}[k], k   # strict exclusions at 0.85 (E(4)), 0.80 (E(8))
    for k in (2, 3, 4):
        f1, support = lift_min_digit_density(k)
        star, s = hull_slope(k)
        print(f"[B3] E({1 << k}): lift family reaches f_1 = {dec(f1, 9)} (digit-level floor s* = {dec(s, 9)})")
    for k, (rho, s, cmax, kappa) in check_b3().items():
        print(f"[B3] E({1 << k}): rho >= {dec(rho, 6)} (C_LOWER), cbar <= C_UPPER/k - s* = {dec(cmax, 6, up=True)} (rounded up), "
              f"rho - 1/2 >= {dec(kappa, 6)} (constructed models use C_LOWER)")
    for k, pat, f1, T, m in check_full_I_witnesses():
        print(f"[full-I] E({1 << k}): digits {''.join(map(str, pat))}^inf, f_1 = {f1}, one block of m = {m} carry cuts in a period T = {T}: "
              f"E R = rho exactly, unocc_G = 0 at every certified G")
    nt, nc = check_theorem10()
    print(f"[B4] Theorem 10: {nt} disconnected rational window laws reproduced exactly by length-weighted mixtures of {nc} cycle orbit measures (entropy 0)")
    for k, word, pct, v, excess in check_word_witnesses():
        print(f"[word] E({1 << k}) D+<0.{pct}: floor on mu[{word}] must exceed {dec(v, 4)} (witness excess {dec(excess, 6)})")
    rows = check_entropy_countermodels()
    print(f"[B4] de Bruijn orbits B(2,m), m=1..{rows[-1][0]}: all words of length <= m have frequency exactly 2^-w; "
          f"2^m distinct blocks at every length >= m (entropy 0)")
    print(f"[B4] XOR-bridge countermodel period {check_xor_bridge_countermodel()}: identity R_j = 2 d_(j-1) holds")
    print(f"PASS in {(time.perf_counter_ns() - t0) // 10**6} ms (integer clock; certificate arithmetic is exact)")


if __name__ == "__main__":
    main()
