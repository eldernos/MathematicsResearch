"""Phase 82, Package A (transcendence and algebraic independence of class sums):
exact checker for notes/phase82/Independence/README.md.

Standard library only.  Every quantity that bears on a claim is an integer or a
fractions.Fraction.  No float is created: a self-check parses this file and fails
if it contains an assert statement, a float literal or a call to float(), and the
inputs are parsed with a JSON hook that rejects non-integer numbers.  Every check
is an explicit call to check(), so `python3 -O` performs the same checks.

The statements tested are finite.  Permutations are enumerated exhaustively or
produced by a fixed deterministic rule; no probability of the random partition is
estimated, and no finite computation here establishes the transcendence or the
algebraic independence of any real number.

Sections
  A  Binary uniqueness of subsums of a_m = 2/(m 3^m): the ratio a_(m+2) <= a_m/9,
     the tail constant 1/8, the first-mismatch gap 7/8 on all pairs of subsets of
     the first odd slots, the smallest index; control: bounded integer
     coefficients collide (a_9 = 11 a_11)
  B  Full-block placement: P(u in E, v not in E) = s(w-s)/(w(w-1)) on whole
     permutation spaces, the chain <= w/(4(w-1)) <= 1/2, w = 2 with s = 0,1,2,
     ties of s(w-s), w = 1, and the exact product over independent blocks
  C  The block law on real shells with artificial widths: partition, labels of
     shells <= r below the running maximum width (initial labels, remainders,
     index 1, oversized first width), the wholly-inside count in [N,2N)
  D  Unordered pair plus fair bit: pi <-> (exposure g, bit b) is a bijection, the
     bit is fair and independent of g
  E  A2 product structure on four blocks of real slots with a spare: coordinates
     unchanged by the other coordinate's swaps, exact product law, injectivity
     and mass <= 2^-m; a second spare (superfluous choice); controls: spare inside
     the tuple, repeated label, marginal non-atomicity with an exact sum relation
  F  The zero-set induction in a finite analogue: vanishing leading coefficient,
     a fibre on which every coefficient vanishes
  G  A3 buffered orientation count at r = 3 (N = 27): line parallel to z, exact
     spacing >= 7 a_m / 8 >= 7 a_(2N-1) / 8, distinct values, the regular zero
     attained by exactly one orientation, the completion error versus spacing;
     controls: a polynomial constant along z, tied coefficients z = 0; the
     unbuffered ratio stays bounded while the buffered ratio grows like 3^N
  H  Costs: (2H+1)^(d w_r) * 2^margin < 2^(n_r) at LS-29 scale for
     K_r = max(3, floor(r/4)); control with w ~ sqrt(N)
  I  Ranks: dim V for complements, exhaustive tuples, binary pairs (rank 2 iff
     distinct, nonempty, proper and not complementary), repeated label, constant
     patterns; the affine upper-bound identity on truncated sums; the l-free
     dichotomy span{v_i} versus span{v_i - v_0}
  J  Path patterns: breadth-first labels of binary strings, unique and zero
     columns, rank d, tail labels for continuity, distinct label sets
Finite computations certify only their finite statements.
"""

import ast
import json
import sys
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb, isqrt
from pathlib import Path

CHECKS = 0
FAILS = 0


def out(s):
    sys.stdout.write(s + "\n")


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        out("FAIL " + label)
    else:
        out("ok   " + label)


# ---------------------------------------------------------------- self-check
def _scan_source():
    try:
        with open(__file__, encoding="utf-8") as fh:
            tree = ast.parse(fh.read())
    except (OSError, NameError, SyntaxError):
        return None
    n_assert = n_float = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            n_assert += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_float += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            n_float += 1
    return n_assert, n_float


_SCAN = _scan_source()
check(_SCAN == (0, 0), "checker contains no assert, no float literal and no float() call")


def _reject_float(text):
    raise ValueError("non-integer number in inputs.json: " + text)


INPUTS = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf-8"),
                    parse_float=_reject_float)


def a_(m):
    return Fr(2, m * 3 ** m)


def rank(vectors):
    """Rank over Q of a list of integer or Fraction vectors (Gaussian elimination)."""
    rows = [[Fr(x) for x in v] for v in vectors]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def diff_rank(columns):
    """dim_Q V, V = span{v_i - v_0}."""
    v0 = columns[0]
    return rank([[x - y for x, y in zip(v, v0)] for v in columns[1:]]) if len(columns) > 1 else 0


def nullspace_rows(vectors, dim):
    """A basis over Q of the annihilator {phi : phi.v = 0 for v in vectors}."""
    rows = [[Fr(x) for x in v] for v in vectors]
    pivots = []
    rk = 0
    for c in range(dim):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][c]
        rows[rk] = [x / p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        pivots.append(c)
        rk += 1
    free = [c for c in range(dim) if c not in pivots]
    basis = []
    for fc in free:
        phi = [Fr(0)] * dim
        phi[fc] = Fr(1)
        for r_i, pc in enumerate(pivots):
            phi[pc] = -rows[r_i][fc]
        basis.append(phi)
    return basis


def dot(x, y):
    return sum((Fr(a) * Fr(b) for a, b in zip(x, y)), Fr(0))


# ================================================================ A. uniqueness
out("A. Binary uniqueness of subsums of a_m = 2/(m 3^m) over odd m")
LIM = INPUTS["ratio_limit"]
okA1 = all(9 * a_(m + 2) < a_(m) and a_(m + 2) / a_(m) == Fr(m, 9 * (m + 2)) for m in range(1, LIM, 2))
check(okA1, "A.1 a_(m+2)/a_m = m/(9(m+2)) < 1/9 for odd m < %d" % LIM)
# tail after m: sum_{i>=1} a_(m+2i) <= a_m sum 9^-i = a_m/8; finite partial sums are strictly below
okA2 = True
for m in (1, 3, 5, 9, 27, 81, 243):
    part = sum((a_(m + 2 * i) for i in range(1, 40)), Fr(0))
    okA2 = okA2 and part < a_(m) / 8 and sum((Fr(1, 9 ** i) for i in range(1, 40)), Fr(0)) < Fr(1, 8)
check(okA2, "A.2 39-term tails after m in {1,3,5,9,27,81,243} lie below a_m/8")
check(Fr(9, 8) * a_(3) == Fr(1, 36) and Fr(1, 36) < a_(1) / 8 and a_(1) == Fr(2, 3),
      "A.3 smallest index: l - a_1 = sum_{m>=3} a_m <= (9/8) a_3 = 1/36 < a_1/8 = 1/12")
k = INPUTS["uniqueness_slots"]
slots = [2 * i + 1 for i in range(k)]
vals = {}
for mask in range(1 << k):
    vals[mask] = sum((a_(slots[i]) for i in range(k) if mask >> i & 1), Fr(0))
check(len(set(vals.values())) == 1 << k, "A.4 the %d subsums of {a_1,...,a_%d} are distinct" % (1 << k, slots[-1]))
worst = None
okA5 = True
for x, y in combinations(range(1 << k), 2):
    dlt = x ^ y
    i0 = (dlt & -dlt).bit_length() - 1
    m0 = slots[i0]
    big, small = (x, y) if x >> i0 & 1 else (y, x)
    gap = vals[big] - vals[small]
    ratio = gap / a_(m0)
    if not (ratio >= Fr(7, 8) and ratio <= Fr(9, 8)):
        okA5 = False
    if worst is None or ratio < worst:
        worst = ratio
check(okA5, "A.5 at the first mismatch m: 7 a_m/8 <= U(E) - U(E') <= 9 a_m/8 on all %d pairs" % comb(1 << k, 2))
check(worst > Fr(7, 8) and worst < 1, "A.6 the least normalized gap lies strictly between 7/8 and 1")
out("    least normalized gap on %d pairs: %s > 7/8" % (comb(1 << k, 2), str(worst)[:40]))
# control: bounded integer coefficients collide; a_m/a_(m+2) = 9(m+2)/m is an integer exactly for m | 18
ints = [m for m in range(1, 200, 2) if (9 * (m + 2)) % m == 0]
check(ints == [1, 3, 9] and a_(9) == 11 * a_(11) and a_(3) == 15 * a_(5) and a_(1) == 27 * a_(3),
      "A.7 control: a_9 = 11 a_11, a_3 = 15 a_5, a_1 = 27 a_3 (coefficient bound 11 already collides)")
out("    collisions a_m = (9(m+2)/m) a_(m+2) for m in %s" % ints)

# ================================================================ B. placement
out("B. Full-block placement of an ordered pair (u, v)")
okB1 = True
okB2 = True
maxima = []
for w in INPUTS["placement_widths"]:
    perms = list(permutations(range(w)))  # perm[label] = slot
    best = Fr(0)
    for s in range(w + 1):
        for E in combinations(range(w), s):
            Es = set(E)
            for u in range(w):
                for v in range(w):
                    if u == v:
                        continue
                    hits = sum(1 for p in perms if p[u] in Es and p[v] not in Es)
                    pr = Fr(hits, len(perms))
                    if pr != Fr(s * (w - s), w * (w - 1)):
                        okB1 = False
        val = Fr(s * (w - s), w * (w - 1))
        if not (val <= Fr(w, 4 * (w - 1)) and Fr(w, 4 * (w - 1)) <= Fr(1, 2)):
            okB2 = False
        best = max(best, val)
    argmax = [s for s in range(w + 1) if Fr(s * (w - s), w * (w - 1)) == best]
    maxima.append((w, best, argmax))
check(okB1, "B.1 P(slot(u) in E, slot(v) not in E) = s(w-s)/(w(w-1)) for every E, u != v, w in %s"
      % INPUTS["placement_widths"])
check(okB2, "B.2 s(w-s)/(w(w-1)) <= w/(4(w-1)) <= 1/2")
w2 = [Fr(s * (2 - s), 2) for s in range(3)]
check(w2 == [Fr(0), Fr(1, 2), Fr(0)], "B.3 w = 2: probabilities 0, 1/2, 0 for s = 0, 1, 2 (bound 1/2 attained)")
check(all((w % 2 == 0 and am == [w // 2]) or (w % 2 == 1 and am == [w // 2, w // 2 + 1]) for w, _, am in maxima),
      "B.4 ties: the maximum of s(w-s) is at s = w/2, or at the two middle values for odd w")
for w, b, am in maxima:
    out("    w = %d: max probability %s at s = %s; w/(4(w-1)) = %s" % (w, b, am, Fr(w, 4 * (w - 1))))
# independent blocks: exact product
widths = INPUTS["multi_blocks"]
Es = [set(range(1)), set(range(1, 2)), set(range(2))]  # s = 1, 1, 2
spaces = [list(permutations(range(w))) for w in widths]
tot = 0
good = 0
for combo in product(*spaces):
    tot += 1
    if all(p[0] in E and p[1] not in E for p, E in zip(combo, Es)):
        good += 1
prod_formula = Fr(1)
for w, E in zip(widths, Es):
    s = len(E)
    prod_formula *= Fr(s * (w - s), w * (w - 1))
check(Fr(good, tot) == prod_formula and prod_formula <= Fr(1, 2 ** len(widths)),
      "B.5 three independent blocks of widths %s: P(all pass) = product = %s <= 2^-3" % (widths, prod_formula))

# ================================================================ C. the block law
out("C. Block law on shells 1..%d with artificial widths" % INPUTS["partition_shells"])
R = INPUTS["partition_shells"]


def build_law(wlist, rule, r_max):
    """labels lam[m] for odd m < 3^(r_max+1); wlist[t-1] = width of shell t."""
    lam = {1: 0}
    blocks = {}
    for t in range(1, r_max + 1):
        N = 3 ** t
        w = wlist[t - 1]
        q = N // w
        for j in range(q):
            sl = [N + 2 * kk for kk in range(j * w, (j + 1) * w)]
            perm = rule(t, j, w)
            for lab in range(w):
                lam[sl[perm[lab]]] = lab
            blocks[(t, j)] = sl
        for kk in range(N - q * w):
            lam[N + 2 * (q * w + kk)] = kk
    return lam, blocks


def rule_rot(t, j, w):
    return [(lab + 3 * j + t) % w for lab in range(w)]


def rule_rev(t, j, w):
    return [(w - 1 - lab + j) % w for lab in range(w)]


okC1 = okC2 = okC3 = okC4 = True
for wl in INPUTS["partition_widths"]:
    for rule in (rule_rot, rule_rev):
        lam, blocks = build_law(wl, rule, R)
        okC1 = okC1 and sorted(lam) == list(range(1, 3 ** (R + 1), 2))
        for r in range(1, R + 1):
            N = 3 ** r
            wmax = max(wl[:r])
            # every slot below 3N carries a label below the running maximum width
            okC2 = okC2 and all(lam[m] < wmax for m in lam if m < 3 * N)
            w = wl[r - 1]
            inside = [j for j in range(N // w) if blocks[(r, j)][-1] < 2 * N]
            okC3 = okC3 and len(inside) == (N + 1) // (2 * w)
            okC4 = okC4 and all(sorted(lam[m] for m in blocks[(r, j)]) == list(range(w)) for j in inside)
check(okC1, "C.1 every odd m < 3^%d receives exactly one label (index 1 in class 0)" % (R + 1))
check(okC2, "C.2 labels of shells <= r are below max_{t<=r} w_t (remainders, initial labels, w_1 = 4 > 3)")
check(okC3, "C.3 full blocks wholly inside [N, 2N): exactly floor((N+1)/(2 w_r))")
check(okC4, "C.4 each of them carries every label below w_r exactly once")
nondec = [wl for wl in INPUTS["partition_widths"] if all(wl[i] <= wl[i + 1] for i in range(len(wl) - 1))]
lam_b, _ = build_law([4, 2, 2, 3, 3], rule_rot, R)
check(max(lam_b[m] for m in lam_b if m < 3 ** 3) == 2 and min(4, 3) - 1 == 2 and [4, 2, 2, 3, 3] not in nondec,
      "C.5 non-monotone widths 4,2: label 2 (from the oversized shell 1) occurs below 3N = 27 although w_2 = 2;"
      " charge max_{t<=r} min(w_t, 3^t)")

# ================================================================ D. pair + bit
out("D. Unordered pair plus fair bit")
okD = True
for w in (2, 3, 4, 5):
    for x, y in ((0, 1), (w - 1, 0)):
        if x == y:
            continue
        seen = {}
        for p in permutations(range(w)):
            g = tuple((lab, p[lab]) for lab in range(w) if lab not in (x, y))
            b = 1 if p[x] < p[y] else 0
            seen.setdefault(g, []).append(b)
        nperm = 1
        for i in range(2, w + 1):
            nperm *= i
        okD = okD and all(sorted(bs) == [0, 1] for bs in seen.values()) and len(seen) * 2 == nperm
check(okD, "D.1 pi <-> (positions of the other labels, orientation bit) is a bijection; each exposure has bits 0 and 1 once")

# ================================================================ E. A2 product structure
out("E. A2 conditional product structure on real slots")
PM = INPUTS["product_model"]


def block_slots(first, w, j):
    return [first + 2 * (j * w + i) for i in range(w)]


def run_product(first, w, nblk, coords, spare, alloc):
    """For every exposure (positions of all labels except the coordinate label and the
    spare in each block), enumerate orientation bits; return list of (exposure, table)."""
    others = []
    for j in range(nblk):
        x = coords[alloc[j]]
        others.append([lab for lab in range(w) if lab not in (x, spare)])
    results = []
    expo_spaces = []
    for j in range(nblk):
        sl = block_slots(first, w, j)
        # injections of the exposed labels into the slots
        expo_spaces.append(list(permutations(sl, len(others[j]))))
    for expo in product(*expo_spaces):
        table = {}
        for bits in product((0, 1), repeat=nblk):
            sums = {lab: Fr(0) for lab in range(w)}
            for j in range(nblk):
                sl = block_slots(first, w, j)
                used = set(expo[j])
                for lab, m in zip(others[j], expo[j]):
                    sums[lab] += a_(m)
                p, q = sorted(m for m in sl if m not in used)
                x = coords[alloc[j]]
                if bits[j]:
                    sums[x] += a_(p)
                    sums[spare] += a_(q)
                else:
                    sums[x] += a_(q)
                    sums[spare] += a_(p)
            table[bits] = sums
        results.append((expo, table))
    return results


def product_law_holds(table, coords, nblk, alloc):
    joint = {}
    marg = [dict() for _ in coords]
    for bits, sums in table.items():
        key = tuple(sums[c] for c in coords)
        joint[key] = joint.get(key, 0) + 1
        for i, c in enumerate(coords):
            marg[i][sums[c]] = marg[i].get(sums[c], 0) + 1
    tot = len(table)
    for key, cnt in joint.items():
        pr = Fr(1)
        for i in range(len(coords)):
            pr *= Fr(marg[i][key[i]], tot)
        if Fr(cnt, tot) != pr:
            return False
    # also every pair of marginal values must occur
    n_all = 1
    for mg in marg:
        n_all *= len(mg)
    return n_all == len(joint)


first, w, nblk = PM["first"], PM["width"], PM["blocks"]
coords = PM["tuple"]
spare = PM["spare"]
alloc = [j % len(coords) for j in range(nblk)]
res = run_product(first, w, nblk, coords, spare, alloc)
okE1 = okE2 = okE3 = okE4 = True
for expo, table in res:
    for bits, sums in table.items():
        for j in range(nblk):
            flipped = tuple(1 - bits[i] if i == j else bits[i] for i in range(nblk))
            s2 = table[flipped]
            for ci, c in enumerate(coords):
                if alloc[j] != ci and s2[c] != sums[c]:
                    okE1 = False
    okE2 = okE2 and product_law_holds(table, coords, nblk, alloc)
    for ci, c in enumerate(coords):
        own = [j for j in range(nblk) if alloc[j] == ci]
        valset = {}
        for bits, sums in table.items():
            valset.setdefault(sums[c], set()).add(tuple(bits[j] for j in own))
        okE3 = okE3 and all(len(v) == 1 for v in valset.values()) and len(valset) == 2 ** len(own)
        okE4 = okE4 and max(sum(1 for bb, ss in table.items() if ss[c] == val) for val in valset) * 2 ** len(own) == len(table)
nexpo = len(res)
nfull = 1
for _ in range(nblk):
    nfull *= 6
check(nexpo * 2 ** nblk == nfull, "E.0 %d exposures x 2^%d bits = %d = |S_3|^%d permutation tuples" % (nexpo, nblk, nfull, nblk))
check(okE1, "E.1 a swap in a block allocated to one coordinate leaves the other coordinate unchanged")
check(okE2, "E.2 conditional on each of the %d exposures the tuple law is the exact product of its marginals" % nexpo)
check(okE3, "E.3 each coordinate is an injective function of its own bits (binary uniqueness)")
check(okE4, "E.4 every value of a coordinate has conditional mass exactly 2^-m with m own blocks")
# a superfluous, different spare in width-4 blocks
okE5 = True
w4 = PM["alt_width"]
for sp in PM["alt_spares"]:
    res4 = run_product(first, w4, 2, coords, sp, [0, 1])
    okE5 = okE5 and all(product_law_holds(t, coords, 2, [0, 1]) for _, t in res4)
    # the spare's own sum moves with the bits, the tuple coordinates are the only constraint
    okE5 = okE5 and any(len(set(t[bb][sp] for bb in t)) > 1 for _, t in res4)
check(okE5, "E.5 width 4, spares %s: product law holds for each choice; the spare's own sum absorbs the swaps" % PM["alt_spares"])
# control: spare inside the tuple (spare = coordinate 2's label)
resc = run_product(first, w, nblk, coords, coords[1], [0] * nblk)
fails = sum(1 for _, t in resc if not product_law_holds(t, coords, nblk, [0] * nblk))
inv = all(len(set(t[bb][coords[0]] + t[bb][coords[1]] for bb in t)) == 1 for _, t in resc)
check(fails == len(resc) and inv,
      "E.6 control: spare inside the tuple: product law fails for all %d exposures; W_0 + W_1 is invariant" % len(resc))
# control: repeated label
check(diff_rank([[1, 1], [0, 0], [0, 0]]) == 1 and diff_rank([[1, 0], [0, 1], [0, 0]]) == 2,
      "E.7 control: repeated label (W_0, W_0) has dim V = 1 < 2 and the relation x_1 - x_2 = 0")
# control: marginal non-atomicity alone (W_0 and the rest of the model)
tot_const = True
vals0 = set()
for combo in product(*[list(permutations(range(w))) for _ in range(nblk)]):
    s0 = Fr(0)
    srest = Fr(0)
    for j, p in enumerate(combo):
        sl = block_slots(first, w, j)
        for lab in range(w):
            if lab == 0:
                s0 += a_(sl[p[lab]])
            else:
                srest += a_(sl[p[lab]])
    vals0.add(s0)
    tot_const = tot_const and s0 + srest == sum((a_(m) for j in range(nblk) for m in block_slots(first, w, j)), Fr(0))
check(tot_const and len(vals0) == 3 ** nblk,
      "E.8 control: W_0 takes %d values and its complement as many, yet W_0 + W_rest is constant" % len(vals0))

# ================================================================ F. zero sets
out("F. Zero-set induction, finite analogue")
A1 = list(range(6))
A2 = list(range(6))


def mass_zero(P):
    return Fr(sum(1 for x in A1 for y in A2 if P(x, y) == 0), len(A1) * len(A2))


P1 = lambda x, y: x * (y - 2)                # leading coefficient x in y vanishes at x = 0
P2 = lambda x, y: x * y * y + x * y          # every coefficient in y vanishes at x = 0
P3 = lambda x, y: (y - 1) * (y - 4)          # monic in y
okF = (mass_zero(P1) == Fr(1, 6) + Fr(5, 36) and mass_zero(P1) <= Fr(1, 6) + Fr(1, 6)
       and mass_zero(P2) == Fr(1, 6) + Fr(5, 36) and mass_zero(P2) <= Fr(1, 6) + Fr(2, 6)
       and mass_zero(P3) == Fr(2, 6))
check(okF, "F.1 mass(P = 0) <= mass(P_D = 0) + D/|A_2| for P = x(y-2), xy^2 + xy, (y-1)(y-4)")

# ================================================================ G. A3 orientations
out("G. A3 buffered orientation count")
OR = INPUTS["orientation"]
r = OR["r"]
N = 3 ** r
w = OR["width"]
u, v, ex = OR["u"], OR["v"], OR["exposed"]
H = OR["H"]
inside = [block_slots(N, w, j) for j in range((N + 1) // (2 * w))]
check(len(inside) == 4 and inside[-1][-1] < 2 * N and N + 2 * len(inside) * w + 2 * w - 2 >= 2 * N,
      "G.0 r = 3: four full width-3 blocks lie wholly in [27, 54); the next one crosses 54")
inside_set = set(m for b in inside for m in b)
# deterministic revealed labels elsewhere below 3N (an arbitrary fixed outcome)
fixed = {1: 0}
for m in range(3, 3 * N, 2):
    if m not in inside_set:
        fixed[m] = ((m - 1) // 2) % w
expo_pos = [b[(j * 2) % w] for j, b in enumerate(inside)]  # slot of the exposed label in block j


def tvec(columns, bits):
    lab = dict(fixed)
    for j, b in enumerate(inside):
        lab[expo_pos[j]] = ex
        p, q = sorted(m for m in b if m != expo_pos[j])
        lab[p], lab[q] = (u, v) if bits[j] else (v, u)
    d = len(columns[0])
    return [sum((columns[lab[m]][c] * a_(m) for m in lab), Fr(0)) for c in range(d)]


cols = OR["columns"]
z = [cols[u][c] - cols[v][c] for c in range(2)]
nb = len(inside)
T = {bits: tvec(cols, bits) for bits in product((0, 1), repeat=nb)}
base = T[(0,) * nb]
okG1 = True
for bits, t in T.items():
    dv = [t[c] - base[c] for c in range(2)]
    okG1 = okG1 and dv[0] * z[1] == dv[1] * z[0]
check(okG1, "G.1 for a fixed restriction every orientation vector lies on base + R z, z = v_u - v_v = %s" % z)


def scalar(t):
    return (t[0] - base[0]) / z[0]


Delta = Fr(7, 8) * a_(2 * N - 1)
eps = H * Fr(9, 8) * a_(3 * N)
check(eps == Fr(3 * H, 4 * N) / 3 ** (3 * N) and Delta == Fr(21, 4) / ((2 * N - 1) * 3 ** (2 * N)),
      "G.2 completion error eps = (3H/(4N)) 3^-3N and spacing Delta = 7 a_(2N-1)/8 = (21/4)/((2N-1) 3^(2N))")
okG3 = True
minsp = None
for b1, b2 in combinations(T, 2):
    j0 = min(j for j in range(nb) if b1[j] != b2[j])
    p0 = min(m for m in inside[j0] if m != expo_pos[j0])
    sp = abs(scalar(T[b1]) - scalar(T[b2]))
    okG3 = okG3 and sp >= Fr(7, 8) * a_(p0) and sp >= Delta
    minsp = sp if minsp is None else min(minsp, sp)
check(okG3 and len(set(scalar(t) for t in T.values())) == 2 ** nb,
      "G.3 all 2^%d orientations distinct; spacing >= 7 a_m/8 at the first differing slot m, hence >= Delta" % nb)
# regular zero: P(x) = x1 x2 - c through T(b*); box B = bounding box enlarged by kappa
bstar = tuple(OR["bstar"])
c0 = T[bstar][0] * T[bstar][1]
kap = Fr(1, OR["kappa_den"])
lo = [min(t[c] for t in T.values()) - kap for c in range(2)]
hi = [max(t[c] for t in T.values()) + kap for c in range(2)]
verts = list(product(*[(lo[c], hi[c]) for c in range(2)]))
DzP = lambda x: z[0] * x[1] + z[1] * x[0]
dvals = [DzP(x) for x in verts]
sign = 1 if min(dvals) > 0 else (-1 if max(dvals) < 0 else 0)
eta = min(sign * dv for dv in dvals)
G = max(abs(x[1]) + abs(x[0]) for x in verts)
check(sign != 0 and eta > 0, "G.4 D_z P = %d x_2 + %d x_1 has constant sign %d on B with eta = min |D_z P| > 0 (linear, vertices)" % (z[0], z[1], sign))
check(2 * G * eps < eta * Delta, "G.5 2 G eps < eta Delta: two orientations cannot both meet |P| <= G eps")
hits = [bits for bits, t in T.items() if abs(t[0] * t[1] - c0) <= G * eps
        and all(lo[c] <= t[c] <= hi[c] for c in range(2))]
check(hits == [bstar], "G.6 the regular zero through T(b*) is met by exactly one of %d orientations" % (2 ** nb))
thr = next(rr for rr in range(1, 50) if 3 ** (3 ** rr) * 7 * eta > 4 * G * H)
check(thr <= r, "G.7 the sufficient condition 3^N > 4GH/(7 eta) already holds from r = %d" % thr)
# controls
Q = lambda x: z[1] * x[0] - z[0] * x[1]
qv = set(Q(t) for t in T.values())
check(len(qv) == 1, "G.8 control: Q = z_2 x_1 - z_1 x_2 - Q(T(b*)) has D_z Q = 0 and vanishes at all %d orientations" % (2 ** nb))
Tt = {bits: tvec(OR["tied_columns"], bits) for bits in product((0, 1), repeat=nb)}
check(len(set(tuple(t) for t in Tt.values())) == 1, "G.9 control: tied coefficients (z = 0) give one vector for all orientations")
# buffer: spacing of the last full block below 3N versus the completion error
out("    r   floor(buffered Delta/(eps/H))   floor(unbuffered spacing/(eps/H))")
okG10 = True
prev = None
for rr in INPUTS["buffer_shells"]:
    NN = 3 ** rr
    eh = Fr(9, 8) * a_(3 * NN)
    buf = Fr(7, 8) * a_(2 * NN - 1) / eh
    unb = (a_(3 * NN - 4) - a_(3 * NN - 2)) / eh
    okG10 = okG10 and unb < 85 and buf > 3 ** NN // NN and (prev is None or buf > 3 * prev)
    prev = buf
    out("    %d   %s   %d" % (rr, ("%d" % (buf.numerator // buf.denominator))[:12] + ("..." if buf > 10 ** 12 else ""),
                             unb.numerator // unb.denominator))
check(okG10, "G.10 the unbuffered ratio stays below 85, the buffered ratio exceeds 3^N/N and triples at least")

# ================================================================ H. costs
out("H. Costs at LS-29 scale, K_r = max(3, floor(r/4)), w_r = max(1, floor(K_r/3))")
CS = INPUTS["costs"]
okH = True
for rr in CS["shells"]:
    NN = 3 ** rr
    Kr = max(3, rr // 4)
    wr = max(1, Kr // 3)
    nr = (NN + 1) // (2 * wr)
    worst_bits = 0
    for d in CS["d"]:
        for HH in CS["H"]:
            bits = ((2 * HH + 1) ** (d * wr)).bit_length()
            worst_bits = max(worst_bits, bits)
            okH = okH and bits + CS["margin_bits"] <= nr
    out("    r = %d: w_r = %d, n_r has %d decimal digits, largest restriction count < 2^%d"
        % (rr, wr, len(str(nr)), worst_bits))
check(okH, "H.1 (2H+1)^(d w_r) 2^%d < 2^(n_r) for r in %s, d in %s, H in %s" % (CS["margin_bits"], CS["shells"], CS["d"], CS["H"]))
NN = 3 ** 12
wr = isqrt(NN)
nr = (NN + 1) // (2 * wr)
check(((2 * 1 + 1) ** (1 * wr)).bit_length() > nr,
      "H.2 control: w = sqrt(N) at r = 12 gives 3^w > 2^(n_r); the count needs w_r = o(sqrt N)")

# ================================================================ I. ranks
out("I. Ranks of difference spans")
okI1 = True
lab_n = 6
full = set(range(lab_n))
for sz in range(lab_n + 1):
    for S in combinations(range(lab_n), sz):
        Sset = set(S)
        cols1 = [[1 if i in Sset else 0] for i in range(lab_n)]
        rk = diff_rank(cols1)
        okI1 = okI1 and rk == (1 if 0 < len(Sset) < lab_n else 0)
check(okI1, "I.1 binary pattern on 6 labels: dim V = 1 iff S nonempty proper, else 0")
okI2 = True
subsets = [set(c) for sz in range(lab_n + 1) for c in combinations(range(lab_n), sz)]
for S in subsets:
    for Tset in subsets:
        cols2 = [[1 if i in S else 0, 1 if i in Tset else 0] for i in range(lab_n)]
        rk = diff_rank(cols2)
        good = (S != Tset and 0 < len(S) < lab_n and 0 < len(Tset) < lab_n and S != full - Tset)
        types = len(set(tuple(cc) for cc in cols2))
        okI2 = okI2 and ((rk == 2) == good) and ((rk == 2) == (types >= 3))
check(okI2, "I.2 all %d pairs (S, T): rank 2 iff distinct, nonempty, proper, not complementary iff >= 3 column types" % (len(subsets) ** 2))
okI3 = True
for d in (2, 3, 4):
    parts = [list(range(j, lab_n, d)) for j in range(d)]
    cols3 = [[1 if i in parts[j] else 0 for j in range(d)] for i in range(lab_n)]
    okI3 = okI3 and diff_rank(cols3) == d - 1 and rank(cols3) == d
check(okI3, "I.3 disjoint exhaustive d-tuples (d = 2,3,4): dim V = d - 1, dim span{v_i} = d")
check(diff_rank([[3, -2]] * lab_n) == 0 and rank([[3, -2]] * lab_n) == 1,
      "I.4 constant pattern tuple: dim V = 0 and X = l v_0 (rank 0 case)")
# affine upper bound on truncated sums: phi(X_trunc) = phi(v_0) U_trunc for phi in V-annihilator
lam_m, _ = build_law([1, 2, 3, 3, 4], rule_rot, 5)
Mtr = 3 ** 6
okI5 = True
fixtures = [
    [[1, 0, 2], [0, 1, 2], [1, 1, 3], [0, 0, 1]],
    [[2, -1], [1, 0], [0, 1], [-1, 2]],
    [[1, 1, 0], [1, 0, 1], [1, 1, 0], [1, 0, 1]],
]
for colsf in fixtures:
    dd = len(colsf[0])
    diffs = [[x - y for x, y in zip(vv, colsf[0])] for vv in colsf[1:]]
    ann = nullspace_rows(diffs, dd)
    okI5 = okI5 and len(ann) == dd - diff_rank(colsf)
    X = [sum((colsf[lam_m[m]][c] * a_(m) for m in lam_m if m < Mtr and lam_m[m] < len(colsf)), Fr(0))
         for c in range(dd)]
    Utr = sum((a_(m) for m in lam_m if m < Mtr and lam_m[m] < len(colsf)), Fr(0))
    okI5 = okI5 and all(dot(phi, X) == dot(phi, colsf[0]) * Utr for phi in ann)
    okI5 = okI5 and all(dot(phi, dv) == 0 for phi in ann for dv in diffs)
check(okI5, "I.5 truncated sums satisfy phi(X) = phi(v_0) U exactly for a rational annihilator basis of V")
okI6 = True
for colsf in fixtures + [[[1, 0], [0, 1], [0, 0]], [[1, 1], [1, 0], [0, 1]]]:
    v0 = colsf[0]
    diffs = [[x - y for x, y in zip(vv, v0)] for vv in colsf[1:]]
    in_V = rank(diffs + [v0]) == rank(diffs)
    okI6 = okI6 and rank(colsf) == diff_rank(colsf) + (0 if in_V else 1)
check(okI6, "I.6 dim span{v_i} = dim V + [v_0 not in V] (the l-free value of the formula)")

# ================================================================ J. path patterns
out("J. Path patterns on binary strings")
depth = INPUTS["path_depth"]


def label_of(s):
    return (1 << len(s)) - 1 + (int(s, 2) if s else 0)


strings = [""] + ["".join(t) for L in range(1, depth + 1) for t in product("01", repeat=L)]
labs = [label_of(s) for s in strings]
check(sorted(labs) == list(range(len(strings))), "J.1 breadth-first labels are a bijection onto 0..%d" % (len(strings) - 1))
check(all(label_of(s) >= (1 << (n + 1)) - 1 for n in range(depth) for s in strings if len(s) > n),
      "J.2 every string longer than n has label >= 2^(n+1) - 1 (tails for continuity)")
okJ = True
for fam in INPUTS["path_families"]:
    dd = len(fam)
    colsj = [[1 if p.startswith(s) else 0 for p in fam] for s in strings]
    types = set(tuple(cc) for cc in colsj)
    unit_ok = all(tuple(1 if jj == j else 0 for jj in range(dd)) in types for j in range(dd))
    zero_ok = tuple([0] * dd) in types
    okJ = okJ and unit_ok and zero_ok and diff_rank(colsj) == dd and len(set(fam)) == dd
    sets = [frozenset(label_of(p[:L]) for L in range(depth + 1)) for p in fam]
    okJ = okJ and len(set(sets)) == dd
    out("    d = %d: unique columns e_j and the zero column present; dim V = %d" % (dd, diff_rank(colsj)))
check(okJ, "J.3 distinct paths: a column unique to each path, a column off all paths, dim V = d")

out("")
out("checks: %d  failures: %d" % (CHECKS, FAILS))
if FAILS:
    out("SOME CHECKS FAILED")
    sys.exit(1)
out("ALL CHECKS PASSED")
