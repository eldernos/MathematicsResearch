"""Phase 81, Package B (one partition for every proper union and bounded pattern):
exact checker for notes/phase81/Partitions/README.md.

Standard library only.  Every quantity that bears on a claim is an integer, a
fractions.Fraction, or an exact Gaussian rational (a pair of Fractions).  Natural
logarithms enter only through certified brackets lo < ln(k) < hi obtained from
decimal.Decimal.ln (correctly rounded at 80 significant digits) widened by 10^-70.
Every check is an explicit call to check(), never `assert`, so `python3 -O`
performs the same checks; a self-check parses this file and fails if it contains an
assert statement.  Permutations used below are explicit enumerations or a fixed
deterministic generator: the statements they test are deterministic (they hold for
every outcome of the law), so no probability is estimated anywhere.

Sections
  A  The sampling identity without replacement: exact subset-coefficient counts,
     the normalized identity as a polynomial identity, exact unit Gaussian vectors
     (s = w, tied and repeated values, negative values, mu = 0, |mu| = 1), and
     mutation controls (wrong normalization, a deterministic subset bound)
  B  The most-frequent-value and distinguished-slot lemma on whole permutation
     spaces: uniformity of the remaining set S, the conditional mean given the
     exposure, the averaged second moment, the final modulus bound, a lone
     exceptional label, tied modes; control showing that the bound fails for the
     worst exposure (no averaging back)
  C  The partition on real ternary shells 3 <= m < 3^9 with artificial block
     widths: partition of the odd integers, labels per block, remainders, index 1,
     births, every-label-in-every-block (infinite classes), the all-prefix class
     bound at every odd cutoff (natural-number and square-root forms), exact
     complement identity of truncated unions, active labels
  D  The moving block at actual scale (r = 24..48, bases 2,3,5,9,10,16) with
     certified floors: shell ends, excluded starts, the distinguished block,
     cuts in the shell, no remainder, nesting at spacing 8K; the room lemma
     for all K <= 300 and all alignments
  E  Costs: the C_gamma schedule (two-sided per-class constants on 40 <= r <= 400),
     the entropy-plus-pattern ratio and the Azuma exponent at sample shells,
     births versus LS-21, entry shells of differing pairs, union-bound counts,
     the chain (w-s)/(s(w-1)) <= 1/s < (2H+1)/w, the natural-number split shell sum
  F  ln 2: certified agreement of the odd series with sum 1/(k 2^k); excluded
     empty and full unions; the diagonal control (a late single class and its
     complement) with exact rational bounds
  G  Joint normality: zero-padded integer vectors give nonconstant patterns; the
     exhausting tuple with equal entries gives the all-ones control
  H  Boundary fixtures from the Wave 2 review (reviews/phase81/B-review.md):
     an oversized initial width (q_1 = 0) with the exact birth rule
     min(w_t, 3^t) > i; an early-shell width jump where a B-retained start has
     u_n >= 3N; the jump-label witness against the single-birth premise of the
     original Prop. 7.2(3)
Finite computations certify only their finite statements.
"""

import ast
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb, isqrt

CHECKS = 0
FAILS = 0


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL " + label)


def out(s):
    sys.stdout.write(s + "\n")


def dec_up(x, k):
    """Decimal string >= x with k places (outward rounding up)."""
    t = x * 10 ** k
    n = -((-t.numerator) // t.denominator)
    return "%d.%0*d" % (n // 10 ** k, k, n % 10 ** k) if n >= 0 else "-" + dec_down(-x, k)


def dec_down(x, k):
    """Decimal string <= x with k places (outward rounding down), x >= 0."""
    t = x * 10 ** k
    n = t.numerator // t.denominator
    return "%d.%0*d" % (n // 10 ** k, k, n % 10 ** k)


def pow10_below(x):
    """Largest e with x < 10^-e, for 0 < x < 1."""
    e = 0
    while x < Fr(1, 10 ** (e + 1)):
        e += 1
    return e


# ---------------------------------------------------------------- self-check
try:
    with open(__file__, encoding="utf-8") as _fh:
        _TREE = ast.parse(_fh.read())
    _NASSERT = sum(1 for _n in ast.walk(_TREE) if isinstance(_n, ast.Assert))
except (OSError, NameError, SyntaxError):
    _NASSERT = None
check(_NASSERT == 0, "checker contains no assert statement")

# ---------------------------------------------------------------- Gaussian rationals
ZERO = (Fr(0), Fr(0))
ONE = (Fr(1), Fr(0))
I_UNIT = (Fr(0), Fr(1))


def gadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gscale(q, x):
    return (q * x[0], q * x[1])


def gconj(x):
    return (x[0], -x[1])


def gnorm2(x):
    return x[0] * x[0] + x[1] * x[1]


def gpow(x, e):
    """x^e for a unit Gaussian rational x (|x| = 1), e any integer."""
    if e < 0:
        x, e = gconj(x), -e
    r = ONE
    for _ in range(e):
        r = gmul(r, x)
    return r


U3 = (Fr(3, 5), Fr(4, 5))      # (3+4i)/5, a unit that is not a root of unity
U5 = (Fr(5, 13), Fr(12, 13))   # (5+12i)/13
check(gnorm2(U3) == 1 and gnorm2(U5) == 1, "the two Pythagorean units have modulus 1")

_UPOW = {}


def upow(e):
    if e not in _UPOW:
        _UPOW[e] = gpow(U3, e)
    return _UPOW[e]


def ipow(e):
    return [ONE, I_UNIT, (Fr(-1), Fr(0)), (Fr(0), Fr(-1))][e % 4]


def zval(code):
    """code (a, b) encodes the unit i^a u^b with u = (3+4i)/5."""
    return gmul(ipow(code[0]), upow(code[1]))


def zpow_code(code, d):
    return (code[0] * d, code[1] * d)


# ======================================================================
# A. The sampling identity without replacement
# ======================================================================
out("A. Sampling without replacement: E|s^-1 sum_{j in S} z_j|^2 = |mu|^2 + (w-s)/(s(w-1)) (1-|mu|^2)")

# A.1 coefficient counts: the quadratic form sum_S |sum_{j in S} z_j|^2 has diagonal
# coefficient C(w-1,s-1) and off-diagonal coefficient C(w-2,s-2) (zero when s = 1).
ok = True
ncases = 0
for w in range(1, 10):
    for s in range(1, w + 1):
        diag = [0] * w
        off = {}
        for S in combinations(range(w), s):
            for j in S:
                diag[j] += 1
            for j in S:
                for k in S:
                    if j != k:
                        off[(j, k)] = off.get((j, k), 0) + 1
        cd = comb(w - 1, s - 1)
        co = comb(w - 2, s - 2) if s >= 2 else 0
        if any(x != cd for x in diag):
            ok = False
        for j in range(w):
            for k in range(w):
                if j != k and off.get((j, k), 0) != co:
                    ok = False
        if Fr(cd, comb(w, s)) != Fr(s, w):
            ok = False
        if w >= 2 and Fr(co, comb(w, s)) != Fr(s * (s - 1), w * (w - 1)):
            ok = False
        ncases += 1
check(ok, "subset coefficient counts C(w-1,s-1), C(w-2,s-2) and their normalizations, 1<=s<=w<=9")
out("A.1 coefficient counts verified by enumeration for all %d pairs 1 <= s <= w <= 9" % ncases)

# A.2 normalized identity as a polynomial identity in X = |mu|^2 for unit vectors:
# E|sum_S z|^2 = s + s(s-1)/(w(w-1)) (w^2 X - w); divide by s^2 and compare with
# X + (w-s)/(s(w-1)) (1-X).
ok = True
for w in range(2, 61):
    for s in range(1, w + 1):
        lhs_c0 = (Fr(s) + Fr(s * (s - 1), w * (w - 1)) * (-w)) / (s * s)
        lhs_c1 = Fr(s * (s - 1), w * (w - 1)) * w * w / (s * s)
        rhs_c0 = Fr(w - s, s * (w - 1))
        rhs_c1 = 1 - Fr(w - s, s * (w - 1))
        if lhs_c0 != rhs_c0 or lhs_c1 != rhs_c1:
            ok = False
check(ok, "normalized identity holds as a polynomial in |mu|^2, 2 <= w <= 60, 1 <= s <= w")
out("A.2 the normalized identity is an exact polynomial identity in |mu|^2 for 2 <= w <= 60")


def subset_second_moment(zs, s):
    """Exact E over uniform s-subsets of |s^-1 sum_{j in S} z_j|^2."""
    w = len(zs)
    tot = Fr(0)
    cnt = 0
    for S in combinations(range(w), s):
        acc = ZERO
        for j in S:
            acc = gadd(acc, zs[j])
        tot += gnorm2(acc)
        cnt += 1
    return tot / (cnt * s * s)


def mu_of(zs):
    acc = ZERO
    for z in zs:
        acc = gadd(acc, z)
    return gscale(Fr(1, len(zs)), acc)


def identity_rhs(mu2, w, s):
    return mu2 + Fr(w - s, s * (w - 1)) * (1 - mu2)


VECS = {
    "generic":   [(0, 0), (0, 1), (1, 2), (2, 3), (3, 1), (1, 5), (0, -2)],
    "repeated":  [(0, 1), (0, 1), (0, 1), (2, 0), (2, 0), (1, 3), (1, 3)],
    "negative":  [(2, 0), (0, 0), (2, 0), (0, 0), (2, 1), (0, -1), (2, 2)],
    "mu-zero":   [(0, 0), (1, 0), (2, 0), (3, 0), (0, 0), (2, 0)],
    "all-equal": [(1, 2)] * 6,
}
ok = True
ok_eq = True
nchk = 0
for name, codes in VECS.items():
    for w in range(2, len(codes) + 1):
        zs = [zval(c) for c in codes[:w]]
        mu2 = gnorm2(mu_of(zs))
        for s in range(1, w + 1):
            v = subset_second_moment(zs, s)
            if v != identity_rhs(mu2, w, s):
                ok = False
            if s == w and v != mu2:
                ok_eq = False
            nchk += 1
check(ok, "exact unit-vector instances of the sampling identity (%d cases)" % nchk)
check(ok_eq, "s = w gives exactly |mu|^2")
zs = [zval(c) for c in VECS["mu-zero"][:4]]
check(mu_of(zs) == ZERO and subset_second_moment(zs, 2) == Fr(1, 3),
      "mu = 0, w = 4, s = 2: second moment (w-s)/(s(w-1)) = 1/3")
zs = [zval(c) for c in VECS["all-equal"]]
check(all(subset_second_moment(zs, s) == 1 for s in range(1, 7)), "|mu| = 1: every s gives 1")
out("A.3 exact Gaussian-rational instances: %d (prefix length w, size s) cases of 5 unit vectors" % nchk)
out("    (generic, repeated, negative, mu = 0, all equal)")

# A.4 mutation controls
zs = [zval(c) for c in VECS["generic"][:5]]
mu2 = gnorm2(mu_of(zs))
wrong = mu2 + Fr(5 - 2, 2 * 5) * (1 - mu2)
check(subset_second_moment(zs, 2) != wrong, "control: normalization (w-s)/(s w) is rejected")
zs = [ONE, ONE, (Fr(-1), Fr(0)), (Fr(-1), Fr(0))]
best = max(gnorm2(gscale(Fr(1, 2), gadd(zs[a], zs[b]))) for a, b in combinations(range(4), 2))
check(mu_of(zs) == ZERO and best == 1 and best > Fr(1, 2),
      "control: a fixed 2-subset of (1,1,-1,-1) has |avg| = 1 > sqrt(1/2) although mu = 0")
out("A.4 controls: wrong normalization rejected; a deterministic subset can have |avg| = 1 with mu = 0")

# ======================================================================
# B. The most-frequent-value and distinguished-slot lemma
# ======================================================================
out("B. Most-frequent value and distinguished slot, exact over whole permutation spaces")


def mode_data(c, H):
    """Most frequent value a (ties: smallest value), multiplicity f, exceptional
    label (smallest label with value != a), and its value."""
    best = None
    for val in range(-H, H + 1):
        f = sum(1 for x in c if x == val)
        if best is None or f > best[1]:
            best = (val, f)
    a, f = best
    lstar = min(l for l in range(len(c)) if c[l] != a)
    return a, f, lstar, c[lstar]


def lemma_case(c, H, codes):
    """Return a dict of exact quantities for pattern c on one block with slot phases
    z_m = zval(codes[m]); permutation pi maps label l to slot pi[l]."""
    w = len(c)
    a, f, lstar, cex = mode_data(c, H)
    d = cex - a
    T = set(l for l in range(w) if c[l] == a) | {lstar}
    s = len(T)
    others = [l for l in range(w) if l not in T]
    groups = {}
    total = {}
    nperm = 0
    for pi in permutations(range(w)):
        A = 0
        B = 0
        for l in range(w):
            A += codes[pi[l]][0] * c[l]
            B += codes[pi[l]][1] * c[l]
        key = (A % 4, B)
        g = tuple(pi[l] for l in others)
        groups.setdefault(g, {})
        groups[g][key] = groups[g].get(key, 0) + 1
        total[key] = total.get(key, 0) + 1
        nperm += 1

    def to_val(cnts, denom):
        acc = ZERO
        for (A, B), k in cnts.items():
            acc = gadd(acc, gscale(Fr(k), gmul(ipow(A), upow(B))))
        return gscale(Fr(1, denom), acc)

    EPhi = to_val(total, nperm)
    zd = [zval(zpow_code(codes[m], d)) for m in range(w)]
    mu2 = gnorm2(mu_of(zd))
    # conditional means
    cond_ok = True
    second = Fr(0)
    worst = Fr(0)
    Scount = {}
    for g, cnts in groups.items():
        gsize = sum(cnts.values())
        cm = to_val(cnts, gsize)
        S = tuple(sorted(set(range(w)) - set(g)))
        Scount[S] = Scount.get(S, 0) + gsize
        avgS = ZERO
        for j in S:
            avgS = gadd(avgS, zd[j])
        avgS = gscale(Fr(1, len(S)), avgS)
        if gnorm2(cm) != gnorm2(avgS):
            cond_ok = False
        second += Fr(gsize, nperm) * gnorm2(cm)
        worst = max(worst, gnorm2(cm))
    uniformS = (len(Scount) == comb(w, s) and len(set(Scount.values())) == 1)
    return dict(w=w, a=a, f=f, lstar=lstar, d=d, s=s, EPhi2=gnorm2(EPhi), mu2=mu2,
                cond_ok=cond_ok, second=second, worst=worst, uniformS=uniformS)


BCODES = [
    [(0, 0), (0, 1), (1, 2), (2, 3), (3, 1), (1, 5), (0, -2)],
    [(0, 1), (0, 1), (2, 0), (1, 3), (2, 0), (3, 2), (0, 4)],
]
stats = dict(cases=0, mode=0, unif=0, cond=0, ident=0, jensen=0, final=0, chain=0)
ok_all = True


def run_case(c, H, codes):
    global ok_all
    R = lemma_case(c, H, codes)
    w, s, f = R["w"], R["s"], R["f"]
    stats["cases"] += 1
    if f * (2 * H + 1) >= w:
        stats["mode"] += 1
    else:
        ok_all = False
    if R["uniformS"]:
        stats["unif"] += 1
    else:
        ok_all = False
    if R["cond_ok"]:
        stats["cond"] += 1
    else:
        ok_all = False
    if R["second"] == identity_rhs(R["mu2"], w, s):
        stats["ident"] += 1
    else:
        ok_all = False
    if R["EPhi2"] <= R["second"]:
        stats["jensen"] += 1
    else:
        ok_all = False
    if Fr(w - s, s * (w - 1)) < Fr(2 * H + 1, w):
        stats["chain"] += 1
    else:
        ok_all = False
    # |E Phi| <= |mu_d| + sqrt((2H+1)/w) follows from |E Phi|^2 <= |mu_d|^2 + (2H+1)/w
    if R["EPhi2"] <= R["mu2"] + Fr(2 * H + 1, w):
        stats["final"] += 1
    else:
        ok_all = False
    return R


for H in (1, 2):
    for w in range(2, 6 if H == 1 else 5):
        for c in product(range(-H, H + 1), repeat=w):
            if len(set(c)) == 1:
                continue
            for codes in BCODES:
                run_case(list(c), H, codes[:w])
for c in product(range(-2, 3), repeat=5):
    if len(set(c)) == 1:
        continue
    run_case(list(c), 2, BCODES[0][:5])
n_exhaustive = stats["cases"]
SPECIAL = [
    ([0, 0, 0, 0, 0, 1], 1, "single exceptional label, s = w"),
    ([3, 3, 3, -3, 3, 3], 3, "single exceptional negative label, s = w"),
    ([1, 1, -1, -1, 0, 0], 1, "three-way tie of modes, smallest value wins"),
    ([2, 2, 2, -1, -1, 0], 2, "mode 2 with repeated others"),
    ([0, 1, 0, 1, 0, 1, 2], 2, "tie between 0 and 1"),
    ([-2, -2, 0, 0, 0, 1, -2], 2, "tie between -2 and 0, w = 7"),
    ([5, -5, 5, -5, 5, -5, 0], 5, "large H, alternating"),
]
for c, H, _ in SPECIAL:
    for codes in BCODES:
        run_case(c, H, codes[:len(c)])
check(ok_all, "lemma B on every tested pattern and phase vector")
check(stats["cases"] == stats["final"] == stats["ident"] == stats["cond"] == stats["unif"],
      "every lemma-B case passed every step")
out("B.1 %d cases (%d exhaustive: all nonconstant c in [-1,1]^w, w<=5, and in [-2,2]^w, w<=5;"
    % (stats["cases"], n_exhaustive))
out("    plus %d special patterns): mode f >= w/(2H+1); S uniform; |E[Phi|G]| = |avg_S z^d|;"
    % (2 * len(SPECIAL)))
out("    E|E[Phi|G]|^2 equals the identity; |E Phi|^2 <= it <= |mu_d|^2 + (2H+1)/w")
R = lemma_case([0, 0, 0, 0, 0, 1], 1, BCODES[0][:6])
check(R["s"] == 6 and R["EPhi2"] == R["mu2"], "lone exceptional label with s = w: |E Phi| = |mu_d| exactly")
R = lemma_case([1, 1, -1, -1, 0, 0], 1, BCODES[0][:6])
check(R["a"] == -1 and R["lstar"] == 0 and R["d"] == 2 and R["s"] == 3, "tie-break: a = -1, label 0, d = 2, s = 3")
out("B.2 lone exceptional label (s = w) gives |E Phi| = |M(d)| exactly; tie-break by smallest value checked")

# B.3 control: no deterministic bound on the worst exposure
codes = [(0, 0), (0, 0), (0, 0), (2, 0), (2, 0), (2, 0)]     # z = (1,1,1,-1,-1,-1), mu_1 = 0
R = lemma_case([0, 0, 1, 1, -1, -1], 1, codes)
check(R["mu2"] == 0 and R["worst"] == 1 and R["worst"] > Fr(3, 6),
      "control: the worst exposure has |E[Phi|G]| = 1 > sqrt(3/6) while mu_d = 0")
check(R["second"] <= Fr(3, 6) and R["EPhi2"] <= Fr(3, 6), "control: the averaged bound survives in the same case")
out("B.3 control: worst exposure |E[Phi|G]| = 1 exceeds |mu_d| + sqrt((2H+1)/w) = sqrt(1/2);")
out("    the averaged second moment is %s <= 1/2" % R["second"])

# ======================================================================
# C. The partition on real ternary shells with artificial widths
# ======================================================================
out("C. The B law on shells [3^r, 3^(r+1)), 1 <= r <= 8, artificial widths (deterministic claims)")


class LCG:
    def __init__(self, seed):
        self.x = seed

    def below(self, n):
        self.x = (6364136223846793005 * self.x + 1442695040888963407) % (1 << 64)
        return (self.x >> 33) % n


def build(Ks, mode, seed=12345):
    """Ks[r] for r = 1..R.  Returns label dict on odd m < 3^(R+1), widths, block data."""
    R = len(Ks) - 1
    gen = LCG(seed)
    lab = {1: 0}
    widths = {}
    blocks = {}
    for r in range(1, R + 1):
        N = 3 ** r
        K = Ks[r]
        w = max(1, K // 3)
        widths[r] = w
        q, srem = divmod(N, w)
        blocks[r] = (q, srem)
        for j in range(q):
            perm = list(range(w))
            if mode == "random":
                for i in range(w - 1, 0, -1):
                    k = gen.below(i + 1)
                    perm[i], perm[k] = perm[k], perm[i]
            elif mode == "reverse":
                perm.reverse()
            # label l sits at slot perm[l] of the block
            for l in range(w):
                lab[N + 2 * (j * w + perm[l])] = l
        for k in range(srem):
            lab[N + 2 * (q * w + k)] = k
    return lab, widths, blocks


SCHEDULES = {
    "regular": [0, 3, 3, 6, 6, 9, 9, 12, 15],
    "fast":    [0, 6, 9, 9, 15, 15, 15, 24, 39],
    "jump":    [0, 3, 3, 3, 3, 3, 30, 30, 30],
}
R = 8
TOP = 3 ** (R + 1)
for sname, Ks in SCHEDULES.items():
    for mode in ("random", "identity", "reverse"):
        lab, widths, blocks = build(Ks, mode)
        odds = list(range(1, TOP, 2))
        check(sorted(lab) == odds, "%s/%s: every odd m < 3^9 has exactly one label" % (sname, mode))
        # labels inside each full block form a permutation of 0..w-1; remainder 0..s-1
        okb = True
        for r in range(1, R + 1):
            N = 3 ** r
            w = widths[r]
            q, srem = blocks[r]
            for j in range(q):
                labs = sorted(lab[N + 2 * (j * w + k)] for k in range(w))
                if labs != list(range(w)):
                    okb = False
            if [lab[N + 2 * (q * w + k)] for k in range(srem)] != list(range(srem)):
                okb = False
            if any(lab[m] >= w for m in range(N, 3 * N, 2)):
                okb = False
        check(okb, "%s/%s: full blocks carry 0..w-1, remainders 0..s-1 in order, labels < w_r" % (sname, mode))
        check(lab[1] == 0, "%s/%s: index 1 in class 0" % (sname, mode))
        # births: first index of each label
        birth = {}
        for m in odds:
            l = lab[m]
            if l not in birth:
                birth[l] = m
        okbirth = True
        for l, m in birth.items():
            if m == 1:
                continue
            r = 0
            while 3 ** (r + 1) <= m:
                r += 1
            N = 3 ** r
            w = widths[r]
            if not (N <= m < N + 2 * w):     # births lie in the first block of a shell
                okbirth = False
            if not (l < w and (r == 1 or l >= widths[r - 1])):
                okbirth = False
        check(okbirth, "%s/%s: births only at 1 and in the first block of a shell where w grows" % (sname, mode))
        # all-prefix class bound at every odd cutoff X (the count is constant on [m, m+2))
        cnt = {}
        okc = True
        okc_sqrt = True
        maxratio = Fr(0)
        for m in odds:
            l = lab[m]
            cnt[l] = cnt.get(l, 0) + 1
            X = m
            if X < 3:
                if max(cnt.values()) > 1:
                    okc = False
                continue
            r = 0
            while 3 ** (r + 1) <= X:
                r += 1
            t0 = r // 2
            wt = widths[t0 + 1]
            bnat = 1 + r + (3 ** (t0 + 1) - 3) // 2 + (3 ** (r + 1) - 3 ** (t0 + 1)) // (2 * wt)
            mc = max(cnt.values())
            if mc > bnat:
                okc = False
            # square-root form: 3^(2 t0) <= X, so (3/2)3^t0 <= (3/2) sqrt X, and 3^(r+1) <= 3X
            if not (3 ** (2 * t0) <= X and 3 ** (r + 1) <= 3 * X):
                okc_sqrt = False
            ratio = Fr(mc, bnat)
            if ratio > maxratio:
                maxratio = ratio
        check(okc, "%s/%s: sup_i d_i(X) <= 1 + r + (3^(t0+1)-3)/2 + (3^(r+1)-3^(t0+1))/(2 w_(t0+1)) at every odd X < 3^9"
              % (sname, mode))
        check(okc_sqrt, "%s/%s: 3^(2 t0) <= X and 3^(r+1) <= 3X for the square-root form" % (sname, mode))
        # every label < w_t occurs in every full block of shell t (so each class meets every later shell)
        okinf = True
        for r in range(1, R + 1):
            N = 3 ** r
            w = widths[r]
            q, _ = blocks[r]
            seen = [0] * w
            for m in range(N, N + 2 * q * w, 2):
                seen[lab[m]] += 1
            if seen != [q] * w:
                okinf = False
        check(okinf, "%s/%s: each label < w_t occurs exactly once in each of the q_t full blocks" % (sname, mode))
        if mode == "random":
            out("C.1 %-8s widths %s: partition, blocks, births, counts at all %d odd X; max count/bound = %s"
                % (sname, [widths[r] for r in range(1, R + 1)], len(odds), maxratio))
            # exact complement identity of truncated unions at the cutoff 3^6
            labels = sorted(set(l for m, l in lab.items() if m < 3 ** 6))
            part = {l: Fr(0) for l in labels}
            for m, l in lab.items():
                if m < 3 ** 6:
                    part[l] += Fr(2, m * 3 ** m)
            whole = sum(part.values())
            okcomp = True
            nsub = 0
            for bits in range(1 << len(labels)):
                S = [labels[k] for k in range(len(labels)) if bits >> k & 1]
                Sc = [l for l in labels if l not in S]
                if sum(part[l] for l in S) + sum(part[l] for l in Sc) != whole:
                    okcomp = False
                nsub += 1
            check(okcomp, "%s: truncated U(E_S) + U(E_{S^c}) = U(O < 3^6) for all %d label sets" % (sname, nsub))
            out("    complement identity exact for all %d label subsets at the truncation 3^6" % nsub)

# ======================================================================
# D. The moving block at actual scale
# ======================================================================
out("D. The moving block at actual scale, certified floors")

with localcontext() as ctx:
    ctx.prec = 80
    WID = Decimal(10) ** -70
    LN3D = Decimal(3).ln()
    LN = {}
    for k in (2, 3, 5, 9, 10, 16):
        LN[k] = Decimal(k).ln()
    LN3 = (Fr(LN3D - WID), Fr(LN3D + WID))
    LN2 = (Fr(LN[2] - WID), Fr(LN[2] + WID))
    ALPHA = {}
    for b in (2, 5, 10, 16):
        lo = Fr(LN[b] - WID) / LN3[1]
        hi = Fr(LN[b] + WID) / LN3[0]
        ALPHA[b] = (lo, hi)
ALPHA[3] = (Fr(1), Fr(1))
ALPHA[9] = (Fr(2), Fr(2))
check(2 ** 8 > 3 ** 5, "8 log_3 2 > 5 (256 > 243)")
check(ALPHA[2][0] > Fr(1, 2) and 8 * ALPHA[2][0] > 5, "alpha = log_3 2 > 1/2 and 8 alpha > 5 (certified)")


def floor_bracket(lo, hi):
    a = lo.numerator // lo.denominator
    b = hi.numerator // hi.denominator
    return a if a == b else None


def Bn(b, n, r):
    """B_n = 2 floor((alpha n - r)/2), certified; None if the bracket straddles."""
    lo, hi = ALPHA[b]
    k = floor_bracket((lo * n - r) / 2, (hi * n - r) / 2)
    return None if k is None else 2 * k


def first_n_at_least(b, target):
    """Least n with alpha n >= target (certified)."""
    lo, hi = ALPHA[b]
    n = (target / hi).numerator // (target / hi).denominator
    while not (lo * n >= target):
        if hi * n < target:
            n += 1
        else:
            return None
    if not (hi * (n - 1) < target):
        return None
    return n


def window_data(b, n, r, K, w):
    N = 3 ** r
    B = Bn(b, n, r)
    if B is None:
        return None
    q, srem = divmod(N, w)
    if B - 2 * K + 1 < N:
        return ("excluded", B)
    klo = (B - 2 * K + 1 - N) // 2
    khi = (B - 1 - N) // 2
    j = -(-klo // w)
    first = N + 2 * j * w
    last = N + 2 * (j * w + w - 1)
    lcut = B - 2 * K
    ucut = B + K
    good = (khi - klo + 1 == K and j * w + w - 1 <= khi and j < q and khi < q * w
            and lcut < first and last <= B - 1 and ucut < 3 * N and 2 * lcut >= N)
    return ("retained", B, good)


okD = True
nret = 0
nexc_tot = 0
nest = 0
uncert = 0
rows = []
for r in (24, 28, 32, 40, 48):
    K = r // 4
    w = max(1, K // 3)
    N = 3 ** r
    for b in (2, 3, 5, 9, 10, 16):
        lo, hi = ALPHA[b]
        n0 = first_n_at_least(b, Fr(N))
        n1 = first_n_at_least(b, Fr(3 * N))
        if n0 is None or n1 is None:
            uncert += 1
            continue
        if not (n1 - n0 <= 4 * N + 1):
            okD = False
        # exclusion boundary by bisection (B_n is nondecreasing in n)
        a_, z_ = n0, n1
        while a_ < z_:
            mid = (a_ + z_) // 2
            wd = window_data(b, mid, r, K, w)
            if wd is None:
                uncert += 1
                break
            if wd[0] == "excluded":
                a_ = mid + 1
            else:
                z_ = mid
        nstar = a_
        nexc = nstar - n0
        nexc_tot += nexc
        if not (Fr(nexc) <= Fr(r + 2 * K + 1) / lo + 1):
            okD = False
        samples = (list(range(n0, n0 + 40)) + list(range(nstar - 5, nstar + 400))
                   + list(range((n0 + n1) // 2 - 200, (n0 + n1) // 2 + 200)) + list(range(n1 - 300, n1)))
        prevB = None
        for n in samples:
            if not (n0 <= n < n1):
                continue
            wd = window_data(b, n, r, K, w)
            if wd is None:
                uncert += 1
                continue
            if prevB is not None and wd[1] < prevB and n == prev_n + 1:
                okD = False
            prevB, prev_n = wd[1], n
            if (n < nstar) != (wd[0] == "excluded"):
                okD = False
            if wd[0] == "retained":
                nret += 1
                if not wd[2]:
                    okD = False
                if n + 8 * K < n1:
                    B2 = Bn(b, n + 8 * K, r)
                    if B2 is None:
                        uncert += 1
                    elif not (B2 - 2 * K >= wd[1] + K):
                        okD = False
                    else:
                        nest += 1
        rows.append((r, b, K, w, nexc))
check(okD, "moving-block structure at %d retained observations" % nret)
check(uncert == 0, "no certified floor was undecided")
out("D.1 r in {24,28,32,40,48}, K = floor(r/4), w = max(1, floor(K/3)) (r = 28: K = 7, w = 2),")
out("    bases 2,3,5,9,10,16: %d retained sample visits (the sample ranges may overlap);" % nret)
out("    every window holds a full block J_n with l_n < min J_n, max J_n < B_n, u_n < 3N,")
out("    2 l_n >= N, no remainder slot; nesting B(n+8K)-2K >= B(n)+K checked at the %d" % nest)
out("    visits with n + 8K still in the shell")
out("    excluded starts per shell (bound (r+2K+1)/alpha + 1):")
for r in (24, 40, 48):
    out("      r=%d: " % r + ", ".join("b=%d:%d" % (b, e) for (rr, b, K, w, e) in rows if rr == r))

# D.2 the room lemma: K consecutive odd slots contain a full aligned block of w = max(1, K//3)
okroom = True
for K in range(1, 301):
    w = max(1, K // 3)
    for o in range(w):
        start = o
        first_block = -(-start // w)
        nfull = 0
        j = first_block
        while j * w + w - 1 <= start + K - 1:
            nfull += 1
            j += 1
        if nfull < 1 or (K >= 3 and nfull < 2):
            okroom = False
check(okroom, "room lemma: K slots hold >= 1 full block (>= 2 when K >= 3), every alignment, K <= 300")
out("D.2 room lemma: every alignment of K <= 300 consecutive slots holds >= 2 full blocks of w = floor(K/3) (K >= 3)")

# ======================================================================
# E. Costs, births and union-bound arithmetic
# ======================================================================
out("E. Costs: the C_gamma schedule K_r = max(3, floor(r/4)), w_r = max(1, floor(K_r/3))")


def wC(t):
    return max(1, max(3, t // 4) // 3)


up = Fr(0)
updir = Fr(0)
lowc = None
okE = True
for r in range(40, 401):
    t0 = r // 2
    bnat = 1 + r + (3 ** (t0 + 1) - 3) // 2 + (3 ** (r + 1) - 3 ** (t0 + 1)) // (2 * wC(t0 + 1))
    direct = 1 + sum(3 ** t // wC(t) + 1 for t in range(1, r + 1))
    if direct > bnat:
        okE = False
    # X in [3^r, 3^(r+1)): X/ln X >= 3^r/(r ln 3)
    cu = Fr(bnat) * r * LN3[1] / 3 ** r
    cd = Fr(direct) * r * LN3[1] / 3 ** r
    up = max(up, cu)
    updir = max(updir, cd)
    # label 0: count >= sum_{t<r} floor(3^t/w_t) for X >= 3^r; X/ln X < 3^(r+1)/((r+1) ln 3)
    lower = sum(3 ** t // wC(t) for t in range(1, r))
    cl = Fr(lower) * (r + 1) * LN3[0] / 3 ** (r + 1)
    if lowc is None or cl < lowc:
        lowc = cl
check(okE, "C_gamma: the direct shell sum is at most the split bound, 40 <= r <= 400")
check(up < 75 and updir < 26 and lowc > Fr(2, 1),
      "C_gamma: c_lo X/ln X <= d_0(X), sup_i d_i(X) <= c_up X/ln X on [3^40, 3^401)")
out("E.1 deterministic, every outcome, 3^40 <= X < 3^401:")
out("    sup_i d_i(X) <= %s X/ln X (split form), <= %s X/ln X (direct shell sum)"
    % (dec_up(up, 3), dec_up(updir, 3)))
out("    d_0(X) >= %s X/ln X (complete earlier shells)" % dec_down(lowc, 3))
okE = True

# entropy-plus-pattern ratio and Azuma exponent at sample shells (C_gamma with 0 adjoined:
# H_r <= (ceil(2 sqrt N) + 1) ln 2)
for r in (12, 20, 40, 60):
    N = 3 ** r
    K = max(3, r // 4)
    w = max(1, K // 3)
    s2 = isqrt(4 * N)
    c2 = s2 if s2 * s2 == 4 * N else s2 + 1
    Hup = (c2 + 1) * LN2[1]
    line = []
    for Hc in (1, 2, 1000):
        with localcontext() as ctx:
            ctx.prec = 80
            lp = Fr((Decimal(2 * Hc + 1).ln() + WID))
        ratio = Fr(K) * (Hup + w * lp + r * LN3[1] + 1) / N
        line.append("H=%d: < 1e-%d" % (Hc, pow10_below(ratio)))
        if r >= 40:
            # Azuma: with eps = 1/10 the exponent beats the union bound by a factor 2
            # every logarithm, including ln r, is evaluated inside the 80-digit context
            with localcontext() as ctx:
                ctx.prec = 80
                lpre = Fr(Decimal(4 * (4 * N + 1)).ln() + WID)
                lr = Fr(Decimal(r).ln() + WID)
            lhs = Hup + w * lp + lpre + 2 * lr
            rhs = Fr(1, 100) * N / (2048 * K)
            if not (lhs < rhs):
                okE = False
    out("    r=%d K=%d w=%d: K(H_r + w ln(2H+1) + ln N + 1)/N, %s" % (r, K, w, ", ".join(line)))
check(okE, "Azuma exponent eps^2 N/(2048K) exceeds the union-bound entropy at r = 40, 60 (eps = 1/10, H <= 1000)")
out("E.2 at r = 40 and 60 (eps = 1/10, H <= 1000): H_r + w ln(2H+1) + ln(4(4N+1)) + 2 ln r < eps^2 N/(2048 K)")

# births versus LS-21: beta(X) <= w_r(X) + 1 = O(log X)
okb = all(wC(r) <= r // 12 + 1 for r in range(1, 2001))
check(okb, "C_gamma schedule: births through shell r number at most w_r + 1 <= r/12 + 2")
out("E.3 births through shell r are at most w_r + 1 <= r/12 + 2 (r <= 2000): density zero, O(log X)")

# entry shell of a differing pair (u, v): first r with w_r > max(u, v)
entries = []
for (u, v) in ((0, 1), (0, 2), (3, 7), (0, 10), (12, 40)):
    r = 1
    while wC(r) <= max(u, v):
        r += 1
    entries.append("(%d,%d): r=%d" % (u, v, r))
    check(all(wC(t) > max(u, v) for t in range(r, r + 200)), "pair (%d,%d) stays active after entry" % (u, v))
out("E.4 entry shells of a differing pair under C_gamma: " + "; ".join(entries))

# union-bound count and the inequality chain
okU = True
for w in range(2, 9):
    for Hc in (1, 2, 3):
        for (u, v) in ((0, 1), (0, w - 1)):
            n = sum(1 for c in product(range(-Hc, Hc + 1), repeat=w) if c[u] != c[v])
            if n != (2 * Hc + 1) ** w - (2 * Hc + 1) ** (w - 1) or n > (2 * Hc + 1) ** w:
                okU = False
check(okU, "restrictions with c_u != c_v: exactly (2H+1)^w - (2H+1)^(w-1) <= (2H+1)^w")
okchain = True
for w in range(2, 121):
    for Hc in range(1, 8):
        for f in range(-(-w // (2 * Hc + 1)), w):
            s = f + 1
            if not (Fr(w - s, s * (w - 1)) <= Fr(1, s) < Fr(2 * Hc + 1, w)):
                okchain = False
check(okchain, "(w-s)/(s(w-1)) <= 1/s < (2H+1)/w for f >= w/(2H+1), s = f+1 <= w, w <= 120, H <= 7")
out("E.5 union-bound count and the chain (w-s)/(s(w-1)) <= 1/s < (2H+1)/w verified")

# natural-number form of the split shell sum (Lean target shell_sum_le) for several
# nondecreasing positive width sequences
okS = True
SCHED = [lambda t: 1, lambda t: max(1, t // 12), lambda t: max(1, t // 2), lambda t: 1 + t,
         lambda t: 2 ** (t // 5), lambda t: max(1, isqrt(t)), lambda t: 1 if t < 30 else 50]
for wf in SCHED:
    for r in range(1, 81):
        lhs = sum(3 ** t // wf(t) + 1 for t in range(1, r + 1))
        t0 = r // 2
        rhs = r + (3 ** (t0 + 1) - 3) // 2 + (3 ** (r + 1) - 3 ** (t0 + 1)) // (2 * wf(t0 + 1))
        if lhs > rhs:
            okS = False
check(okS, "shell_sum_le in natural numbers for seven width sequences, 1 <= r <= 80")
out("E.6 natural-number split shell sum (Lean target shell_sum_le) for seven width sequences, r <= 80")

# ======================================================================
# F. ln 2, excluded unions, the diagonal control
# ======================================================================
out("F. ln 2 and the diagonal control")
Msum = 200
odd_sum = sum(Fr(2, m * 3 ** m) for m in range(1, 2 * Msum, 2))
u = 2 * Msum - 1
odd_tail = Fr(1, (u + 1) * 3 ** u)            # sum_{m>u} 2/(m 3^m) <= 3^-u/(u+1)
Kl = 400
alt_sum = sum(Fr(1, k * 2 ** k) for k in range(1, Kl + 1))
alt_tail = Fr(1, (Kl + 1) * 2 ** Kl)
lo1, hi1 = odd_sum, odd_sum + odd_tail
lo2, hi2 = alt_sum, alt_sum + alt_tail
check(lo1 < hi2 and lo2 < hi1, "the odd series and sum 1/(k 2^k) give overlapping brackets for ln 2")
check(hi1 - lo1 < Fr(1, 10 ** 150) and hi2 - lo2 < Fr(1, 10 ** 100), "both brackets are narrow")
check(LN2[0] < hi1 and lo1 < LN2[1], "the odd-series bracket meets the Decimal bracket of ln 2")
out("F.1 U(O) = sum_{m odd} 2/(m 3^m) and ln 2 = sum 1/(k 2^k): brackets of width < 1e-150 and < 1e-100 overlap")
check(Fr(0).denominator == 1, "empty union: U = 0 is rational (excluded: the constant pattern 0)")
out("F.2 excluded unions: S empty gives 0 (rational), S = N gives ln 2 (the all-ones diagonal, undecided)")

# diagonal control: base b, horizon M, tolerance eps; a class born at m* or later has
# U(D_L) <= (9/8) a_{m*}, so |b^n U(D_L)| <= eps for n < M and every Weyl mean at y = 0
# is within 2 pi eps of 1 (|e(t) - 1| <= 2 pi |t| and 2 pi < 7).
for (b, Mh) in ((2, 1000), (10, 100), (16, 200)):
    eps = Fr(1, 1000)
    m = 1
    while Fr(9, 8) * Fr(2, m * 3 ** m) * b ** (Mh - 1) > eps:
        m += 2
    check(Fr(9, 8) * Fr(2, m * 3 ** m) * b ** (Mh - 1) <= eps and 1 - 7 * eps > Fr(99, 100),
          "diagonal control b=%d, M=%d" % (b, Mh))
    out("F.3 b=%d M=%d: any class born at m >= %d has |M^-1 sum_{n<M} e(b^n U(D_L))| >= 1 - 7/1000 > 0.99;"
        % (b, Mh, m))
    out("    its complement gives |b^n (ln 2 - U(E_(N minus L)))| <= 1/1000 for all n < M")


def arctan_bracket(x, n):
    """Alternating partial sums: P_(2n+1) < arctan x < P_(2n) for 0 < x < 1."""
    P = Fr(0)
    sums = []
    for k in range(2 * n + 2):
        P += (-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
        sums.append(P)
    return sums[-1], sums[-2]


a5 = arctan_bracket(Fr(1, 5), 10)
a239 = arctan_bracket(Fr(1, 239), 3)
pi_hi = 16 * a5[1] - 4 * a239[0]
pi_lo = 16 * a5[0] - 4 * a239[1]
check(pi_lo < pi_hi and 2 * pi_hi < 7 and pi_hi - pi_lo < Fr(1, 10 ** 12), "Machin bracket: 2 pi < 7")

# ======================================================================
# G. Joint normality: zero padding
# ======================================================================
out("G. Joint normality: zero-padded vectors")
okG = True
nG = 0
for k in (1, 2, 3):
    for labels in combinations(range(6), k):
        for hvec in product(range(-2, 3), repeat=k):
            if all(x == 0 for x in hvec):
                continue
            c = [0] * 7
            for l, x in zip(labels, hvec):
                c[l] = x
            if len(set(c)) == 1:
                okG = False
            nG += 1
check(okG, "every nonzero h on a proper set of labels gives a nonconstant pattern")
c = [3] * 7
check(len(set(c)) == 1, "control: equal entries on all labels give a constant pattern (h ln 2)")
out("G.1 %d zero-padded vectors (k <= 3 labels among 6, entries in [-2,2]) give nonconstant patterns;" % nG)
out("    equal entries on every label give the constant pattern, i.e. h ln 2")

# ======================================================================
# H. Boundary fixtures from the Wave 2 review
# ======================================================================
out("H. Boundary fixtures (reviews/phase81/B-review.md)")


def shell_of(m):
    """r with 3^r <= m < 3^(r+1) for odd m >= 3; 0 for m = 1."""
    r = 0
    while 3 ** (r + 1) <= m:
        r += 1
    return r


# H.1 oversized initial width: C = {0}, K_t = max(12, floor(t/4)) satisfies (S), and
# w_1 = 4 > 3 = 3^1, so q_1 = 0 and shell 1 is a remainder.  The exact birth shell of
# label i >= 1 is the first t with min(w_t, 3^t) > i, in its first full block when
# q_t >= 1 and at 3^t + 2i otherwise; counts and partition stay universal.
KS_BIG = [0] + [max(12, t // 4) for t in range(1, 6)]
RB = len(KS_BIG) - 1
TOPB = 3 ** (RB + 1)
okH1 = True
okH1old = True
for mode in ("random", "identity", "reverse"):
    lab, widths, blocks = build(KS_BIG, mode)
    odds = list(range(1, TOPB, 2))
    if sorted(lab) != odds:
        okH1 = False
    if not (widths[1] == 4 and blocks[1] == (0, 3) and [lab[3], lab[5], lab[7]] == [0, 1, 2]):
        okH1 = False
    birth = {}
    for m in odds:
        birth.setdefault(lab[m], m)
    for l, m in birth.items():
        if l == 0:
            if m != 1:
                okH1 = False
            continue
        t = 1
        while min(widths[t], 3 ** t) <= l:
            t += 1
        N = 3 ** t
        q, _ = blocks[t]
        if shell_of(m) != t:
            okH1 = False
        if q >= 1 and not (N <= m < N + 2 * widths[t]):
            okH1 = False
        if q == 0 and m != N + 2 * l:
            okH1 = False
    if sorted(birth) != list(range(widths[RB])):
        okH1 = False
    # the unqualified clause "births lie in the first full block of shell t_i" fails here
    t1 = min(t for t in range(1, RB + 1) if widths[t] > 1)
    t3 = min(t for t in range(1, RB + 1) if widths[t] > 3)
    if not (t1 == 1 and t3 == 1 and blocks[1][0] == 0 and birth[1] == 5 and shell_of(birth[3]) == 2):
        okH1old = False
    # upper count (3), lower count (4) and beta(X) <= w_r at every odd cutoff
    cnt = {}
    for m in odds:
        cnt[lab[m]] = cnt.get(lab[m], 0) + 1
        if m < 3:
            if max(cnt.values()) > 1:
                okH1 = False
            continue
        r = shell_of(m)
        t0 = r // 2
        bnat = 1 + r + (3 ** (t0 + 1) - 3) // 2 + (3 ** (r + 1) - 3 ** (t0 + 1)) // (2 * widths[t0 + 1])
        if max(cnt.values()) > bnat or len(cnt) > widths[r]:
            okH1 = False
        for i in range(widths[r]):
            ti = min(t for t in range(1, r + 1) if widths[t] > i) if widths[r] > i else None
            if ti is not None and cnt.get(i, 0) < sum(blocks[t][0] for t in range(ti, r)):
                okH1 = False
check(okH1, "H.1 q_1 = 0: partition, exact birth rule min(w_t,3^t) > i, counts (3), (4), beta <= w_r")
check(okH1old, "H.1 control: label 1 is born in a remainder and label 3 is absent from shell t_3 = 1")
out("H.1 K_t = max(12, floor(t/4)), C = {0}: w_1 = 4 > 3, q_1 = 0, shell 1 labels (0,1,2) at 3,5,7;")
out("    births at the first t with min(w_t,3^t) > i (first block, or 3^t + 2i if q_t = 0);")
out("    upper and lower counts and beta(X) <= w_r hold at all %d odd X < 3^%d, 3 permutation rules"
    % (len(odds), RB + 1))

# H.2 early-shell width jump: K_t = 6 for t <= 3, max(9, floor(t/4)) afterwards (C = {0}).
# At r = 3, b = 3 the starts n = 79, 80 are B-retained, (0,1) is active (w_3 = 2), yet
# u_n = 82 >= 3N = 81, and slot 81 opens shell 4 (w_4 = 3), where label 2 = w_3 can sit.
def K_jump(t):
    return 6 if t <= 3 else max(9, t // 4)


r, N = 3, 27
K = K_jump(r)
w3 = max(1, K // 3)
w4 = max(1, K_jump(4) // 3)
bad = []
for n in range(N, 3 * N):                       # b = 3: x = n, N <= x < 3N
    B = 2 * ((n - r) // 2)
    if B - 2 * K + 1 >= N and B + K >= 3 * N:
        bad.append((n, B, B - 2 * K, B + K))
nperm = sum(1 for p in permutations(range(w4)) if p[2] == 0)   # label 2 at slot 0 (m = 81)
check(bad == [(79, 76, 64, 82), (80, 76, 64, 82)] and w3 == 2 and w3 > max(0, 1)
      and w4 == 3 and nperm == 2 and not (K < r) and not (4 * K <= r),
      "H.2 a B-retained start with u_n >= 3N exists on an early shell with a width jump")
r0 = min(t for t in range(1, 400) if K_jump(t) >= 3 and 4 * K_jump(t) <= t
         and max(1, K_jump(t) // 3) > 1)
check(r0 == 36 and all(K_jump(t) >= 3 and 4 * K_jump(t) <= t and K_jump(t) < t
                       for t in range(r0, r0 + 2000)),
      "H.2 section 5 starts at r0 = 36: K >= 3, K <= r/4, w > max(0,1) from r0 on")
out("H.2 K_t = 6 (t <= 3), max(9, floor(t/4)): at r = 3, b = 3 the retained n = 79, 80 have")
out("    B_n = 76, l_n = 64, u_n = 82 >= 3N = 81; label 2 = w_3 sits at 81 in %d of %d" % (nperm, 6))
out("    permutations of shell 4's first block; section 5 starts at r0 = %d" % r0)

# H.3 jump-label witness against the single-birth premise of the original Prop. 7.2(3):
# K_1 = 3, K_t = max(27, floor(t/4)) (t >= 2), C = {0}; shell 2 is one block of width 9
# with label 2 at 9 and label 1 at 25.  L = 1, m* = 25, b = M = 2, eps = (9/4) a_25.
def a_(m):
    return Fr(2, m * 3 ** m)


slot_labels = [2, 0, 3, 4, 5, 6, 7, 8, 1]       # labels of 9, 11, ..., 25
lab3 = {1: 0, 3: 0, 5: 0, 7: 0}
for k, l in enumerate(slot_labels):
    lab3[9 + 2 * k] = l
births3 = {}
for m in sorted(lab3):
    births3.setdefault(lab3[m], m)
mstar, bH, MH = 25, 2, 2
epsH = Fr(9, 8) * a_(mstar) * bH ** (MH - 1)
ok3 = (sorted(slot_labels) == list(range(9)) and births3[1] == 25 and births3[2] == 9
       and epsH == Fr(9, 4) * a_(25))
# x = U(E_[1,oo)) contains a_9 and lies in [a_9, (9/8) a_9] since a_{m+2} <= a_m / 9
ok3 = ok3 and all(a_(m + 2) * 9 <= a_(m) for m in range(9, 200, 2)) and Fr(9, 8) * a_(9) < 1
# |M^-1 sum e(b^n x)| = cos(pi x) <= 1 - 2 x^2 <= 1 - 2 a_9^2 < 1 - 7 eps < 1 - 2 pi eps
ok3 = ok3 and 2 * a_(9) ** 2 > 7 * epsH and 2 * pi_hi < 7
# the repaired premise min_{i >= L} min D_i >= m*: least such L in this schedule is 9
# (labels >= 9 are first born in shell 120, where w first exceeds 9)
born_early = set(l for l, m in births3.items() if m < mstar)
Lmin = max(born_early) + 1
ok3 = ok3 and Lmin == 9 and min(t for t in range(2, 400) if max(1, max(27, t // 4) // 3) > 9) == 120
check(ok3, "H.3 jump witness: min D_1 = 25 >= m* but label 2 at 9 defeats the bound of (1) for [1,oo)")
out("H.3 K_1 = 3, K_t = max(27, floor(t/4)): label 2 at 9, label 1 at 25; L = 1, m* = 25, b = M = 2,")
out("    eps = (9/4) a_25: 1 - cos(pi U(E_[1,oo))) >= 2 a_9^2 > 7 eps, so (1) fails for [1,oo);")
out("    min_{i >= L} min D_i >= 25 first holds at L = %d" % Lmin)

out("")
out("checks: %d  failures: %d" % (CHECKS, FAILS))
if FAILS:
    out("SOME CHECKS FAILED")
    sys.exit(1)
out("ALL CHECKS PASSED")
