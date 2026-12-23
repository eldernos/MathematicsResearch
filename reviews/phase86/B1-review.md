# Phase 86 B1/B3 · Challenge review of Seed and Early

**Verdict: accept with one required repair.** The theorem, the reassignment lemma, the restart lemma, the stage-two decisions and the certificate hold. One citation in §5 of the note imports statements that are false for both partitions.

This is a mathematical review by a different run of an AI model (Claude Sonnet 5.6). It is **not independent human peer review**. It was not blind: I read the proof before writing my controls. The implementation review is separate and is not replaced by the replay below.

## Pin and scope

* Reviewed commit `bb2e15c87e42a8b4333e76c8505af31daf4e732f`, folder [notes/phase86/Selection/Early](../../notes/phase86/Selection/Early/README.md).
* The `notes/phase86/Selection` tree is `14dd3fe64cca68505c604d45167e5411522fc06b` both there and at `02d7a63bfd4eadfa49100bad764a1c1d6dafa4ee`.
* The certificate reports a replay from `d736817e`. Its `selector.py`, `replay.py` and `expected.txt` blobs equal the reviewed ones. That revision did not yet contain the README or the certificate.
* Read against [AGENTS.md](../../AGENTS.md), [dispatch B1, B3 and the review rules](../../docs/phase86-dispatch.md), [LS-44](../../notes/phase85/Efficient/README.md), and the cited parts of [LS-47](../../notes/phase85/Mixed/README.md), [LS-49](../../notes/phase85/Field/README.md) and [LS-50](../../notes/phase85/Common/README.md).
* Not reviewed: the wider-block proposal (B2), the publisher changes in `bb2e15c8`, and the proofs of LS-47, LS-49 and LS-50 themselves. LS-44 is used as a paper proof with cross-model review. I checked that its hypotheses survive the changes made here, but did not re-derive its real-frequency mesh estimate.

## Verdict by claim

| # | Claim | Verdict | Basis |
| --- | --- | --- | --- |
| 1 | Seed and Early are computable partitions into infinite classes with total ln 2 | **Accept** (paper proof, using LS-44) | Births are unchanged apart from early ones; every slot has one label |
| 2 | Finite reassignment gives a rational displacement in the column-difference space, per source and for sums | **Accept** | Unchanged terms cancel; v_a − v_b lies in V; 600 random exact checks |
| 3 | Affine restrictions, algebraic independence, identically zero and constant restrictions, and poles are preserved | **Accept** | X ↦ X + Δ with Δ in V is an automorphism of A; translate the input, not the output |
| 4 | Direct proof that rational output shifts preserve joint normality | **Accept** | Residue classes, Cauchy–Schwarz and nonzero rows (b^(jk) − b^(ik))h |
| 5 | Edit table for ln 3, ln 2 and π on the LS-47 and LS-50 partitions | **Accept** (arithmetic and hypotheses) | Weights match; slots 1, 3, 5 carry label 0 there because width is one before stage 216. Locator note R2 |
| 6 | Stage-two cuts, the tie in block one, strict winners 120 and 102, and 021 after the forced middle block | **Accept** (finite certificate) | Confirmed with exact phases and separate code |
| 7 | Every width-two shell ties in blocks one and two | **Accept** | s ≥ 1 on each retained start; two children of a zero forecast are negatives |
| 8 | Whether LS-44 is strict at block three of stage 216 | **Open**, correctly stated | No computation reaches it |
| 9 | Restart from any history, including Early's old label 2 | **Accept** | See below |
| 10 | Independence, nonvanishing and normality of rational images on Early's trajectory | **Accept** | Descent repeats with the intercept taken on the new past |
| 11 | Prefix bound, its cutoff and the word-frequency cutoff | **Accept** | Matches LS-44 §6 with 2/r, 10r/N and 9^K/N ≤ 1; O(r^(−1/24)) |
| 12 | Separated-stratum bound on Seed through a finite list of translated templates | **Accept** | Value and gradient agree on the outer, inner and seam cases |
| 13 | Six class sums at 64 and 128 bits and the decimal prefixes | **Accept** (finite certificate) | Hex strings recomputed separately; decimals by the committed replay |
| 14 | Field generation, unit columns, E ∩ F = ℚ, decisions and tuple criterion for expressions without ln 2 | Conclusions **accept**; citation **repair** | R1 |
| 15 | Cost bounds N^(7+o(1)) per stage, the cold, streaming, space and expression bounds, and class counts | **Accept** as upper bounds resting on LS-44 §4 | No implementation measurement supports the exponents |
| 16 | Comparison with LS-47 and LS-50 | **Accept what is stated**; incomplete against B3 | R3 |
| 17 | Constant rows, complementary pairs and the limits paragraph | **Accept** | The all-ones row is exactly ln 2; equal rows reduce to the open case |

### Notes on the load-bearing steps

**Restart and label 2.** At stages 216 to 728 the width is two, but the stored past contains label 2. The unmodified list has no column for it, so the third column is needed for the algorithm to be defined. It enlarges the list to T′ ≤ 66 r⁴ K (2K+1)^(3K). Exact integers give 5120 T′Kr² < 3^r and a centered bound below 2/r at **every** r from 216 to 728; the largest ratio 5120 T′Kr²/N is about 2.0·10⁻⁶³. The proof of normality then restarts at 729, where the width is three and all old labels are covered. It assumes nothing about agreement with the old streams.

**True means on a new past.** LS-44 §5 keeps the intercept at the lower cut exact, takes one gradient per shell and bounds only slots from N onward. The frozen past therefore enters no error term. No estimate needs b^n times the displacement of the old prefix to be small.

**Rational displacement.** The displacement depends on the columns. The note freezes the same columns on both sides and keeps it in V, which is what makes pole conditions transfer. Its two counterexamples (x+y−ℓ, and (x+c)²−x²) are correct.

**Onset.** The cutoff is effective given the fixed data and the separation η. It is ineffective for adaptively chosen columns, and no onset is uniform over patterns, as a late singleton shows. The stage-two optimization improves neither.

## Required repair

**R1. §5, "Consequently LS-49 §§2–4, 7 applies."** Section 7 of LS-49 includes hypothesis H4 (label i first appears at stage (3(i+1))³) and §7.5, which states 0 < Wᵢ < 2^(−3N₁/2) for every i ≥ 1 and 0 < ℓ − W₀ < 2^(−3N₁/2) with N₁ = 3²¹⁶. Both are false here: W₁ ≥ 2/81 in Seed and W₁ ≥ 2/(11·3¹¹) in Early. Proposition 7.2 is also stated under the H4 births. Nothing in the note's theorem depends on these, so the repair is one paragraph. Suggested text:

> Consequently LS-49 §§2–4 applies. So do its interval and digit arguments (§§7.1, 7.3 and Corollary 7.4(1)–(3)), with H1 supplied by the cost bounds below, H2 by the theorem and H3 by §4. The birth hypothesis H4 and the scale statement §7.5 do **not** apply, since classes 1 and 2 are visible early. The explicit-output obstruction of §7.2 still follows from the labels i ≥ 3.

## Optional improvements

* **R2.** §1 cites "LS-47 §1" for partitions on which to make the edits. LS-47 §1 states the random law and weights; its computable selector is §6. Cite both. For the LS-50 §7.4 selector, say that the transfer is of its linear marginal statement, which is all that section establishes for it.
* **R3.** B3 asks for every-prefix guarantees and separated-stratum rates against LS-47 and LS-50. The note gives a rate only for Seed and Early. Add a short table with "not stated" where a predecessor has no rate, and list the inexplicit constants (η for adaptive columns, n₀(e,b), p\*ₑ, Λₑ) together.
* **R4.** B1 asks that a toy demonstration be labelled. Add the word to the stage-two certificate: one test, base 3, frequency 1. The labels it produces are genuine labels of Early; the optimization carries no asymptotic content.
* A fact worth recording, if wanted: under exact phases the greedy leaf has the second-smallest potential among the 216 leaves. A minimizing leaf is 210, 210, 201. This agrees with the note's statement that greedy selection implies no optimality.

## Evidence

### Committed replay

The folder at `bb2e15c8` was exported with `core.autocrlf=false` and streamed over SSH into a private `mktemp` directory on Hail (Linux x86-64, Python 3.14.4), removed on exit. No WSL.

| Command | Result |
| --- | --- |
| `python3 -I -B replay.py` | exit 0, 5.78 s, 14,620 KiB peak |
| `python3 -I -B -O replay.py` | exit 0, 5.11 s, 17,200 KiB peak |
| `cmp` of both with `expected.txt` | identical, 1,737 bytes, SHA-256 `75acb4a8ab07950f70f123e3f31e2f6031f6befdfc1968bbcb4380b02e64c109` |
| `selector.py Seed 25` and `selector.py Early 25`, both modes | labels as printed in the certificate |

SHA-256 of the streamed sources: `selector.py` `ce269a0b21f8c47cc87c1fedfcb30888a1333caf4ac60a3bdf78603fd06120dc`, `replay.py` `8f128843f11498384325d3cb5590eadc294d781ebf23b1e7776c053ce0a54417`.

### Separate controls

The checker in the appendix imports nothing from the reviewed folder. It replaces the Machin, Taylor and grid surrogate by 70-digit decimal phases, so its comparisons are high-precision numerics, not interval proofs. Its largest deviation from the certified table is 3.3/D, against the proved allowance of 150/D.

It was run on Hail in a second private directory, in both modes, each with exit 0 and identical 1,075-byte output, SHA-256 `cf330927ec04aeaa45e5153cea8edbd16740e8001b7b2d92104b1ca9598e6850`. Checker SHA-256 `a5c67d8cd99305fb22ea1fa214cc086b7768dcf1614a090a9fcc964826b4c72d`. A first draft of it failed on its own translated-template control, because an integer cofactor produced floating-point division. That was a defect in my checker, fixed before the run reported here.

```text
col0 all exact potentials below 1e-100 (tie)
col1 winner 120 gap_in_1/D 20489.6 max_dev_from_table_in_1/D 3.291
col2 winner 102 gap_in_1/D 4638.5 max_dev_from_table_in_1/D 1.365
col3 winner 021 gap_in_1/D 5715.0 max_dev_from_table_in_1/D 3.094
greedy leaf rank among 216 exact-phase leaf potentials 1 best 210 210 201
Early three-column budget holds for every 216<=r<=728; worst 5120T'Kr^2/N = 1.956e-63
600 random reassignments: displacement in span of column differences
translated template value and gradient agree {'outer': 1909, 'inner': 1281, 'seam': 810}
ALL CONTROLS PASSED
```

All finite checks establish finite facts only.

## Open steps

1. No strict decision of the unchanged LS-44 construction has been located. Block three of stage 216 is the first candidate.
2. No earlier Fourier onset, no improved exponent and no usable constant follow from Seed or Early.
3. No separation bound for the class sums on these two partitions is stated here. Whether the Phase 86 C bounds transfer under the translation needs its own check of height inflation.
4. Nothing bears on the digits of ln 2, ln 3, π, π² or ζ(3). No benchmark status changes.
5. B2 (wider blocks) is untouched by this review.
6. There is no Lean statement of the reassignment or restart lemma.

## Appendix · Separate checker

Save as `indep.py` with LF line endings and run `python3 -I -B indep.py`.

~~~python
"""Independent B1/B3 controls. Imports nothing from the reviewed subtree. No assert."""
from decimal import Decimal as Dm, getcontext
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt
import random

getcontext().prec = 70


def need(ok, tag):
    if not ok:
        raise SystemExit("FAIL " + tag)


# ---------- 1. Stage 2 greedy with exact phases (no Machin/Taylor/grid surrogate) ----------
def atan_inv(q):
    total, k, power = Dm(0), 0, Dm(1) / q
    while power > Dm(10) ** -75:
        total += (-1) ** k * power / (2 * k + 1)
        power /= q * q
        k += 1
    return total


PI = 16 * atan_inv(5) - 4 * atan_inv(239)
CACHE = {}


def expi(turn):
    turn %= 1
    if turn not in CACHE:
        x = 2 * PI * Dm(turn.numerator) / Dm(turn.denominator)
        re, im, t = Dm(1), Dm(0), Dm(1)
        for k in range(1, 100):
            t = t * x / k
            s = -1 if (k // 2) % 2 else 1
            if k % 2:
                im += s * t
            else:
                re += s * t
        CACHE[turn] = (re, im)
    return CACHE[turn]


PERMS = list(permutations((0, 1, 2)))
# retained ternary starts, derived here from the definition
STARTS = []
for n in range(0, 60):
    if not 9 <= n < 27:
        continue
    B = max(e for e in range(0, 80, 2) if 3 ** (2 + e) <= 3 ** n) if n >= 2 else 0
    lo, up = B - 6, B + 3
    if lo >= 9 and up < 27:
        first = [9, 15, 21]
        STARTS.append((n, up, sum(m <= lo for m in first), sum(m <= up for m in first)))
need([s[0] for s in STARTS] == list(range(18, 26)), "starts")
print("retained (n,u,s,t)", STARTS)


def Z(n, up, blocks):
    labels = [0, 0, 0, 0] + [c for b in blocks for c in b]
    turn = F(0)
    for j, m in enumerate(range(1, up + 1, 2)):
        turn += F(2 * labels[j], m) * F(3) ** (n - m)
    return expi(turn)


def mean(n, up, t, fixed):
    re = im = Dm(0)
    count = 0
    for suffix in product(PERMS, repeat=t - len(fixed)):
        a, b = Z(n, up, list(fixed) + list(suffix))
        re += a
        im += b
        count += 1
    return re / count, im / count


def potential(node):
    j = len(node)
    cr = ci = total = Dm(0)
    for n, up, s, t in STARTS:
        if j > s:
            a = mean(n, up, t, node[:min(j, t)])
            b = mean(n, up, t, node[:s])
            cr += a[0] - b[0]
            ci += a[1] - b[1]
        total += cr * cr + ci * ci
    return total


name = lambda p: "".join(map(str, p))


def decide(prefix):
    values = [(potential(prefix + [p]), p) for p in PERMS]
    ordered = sorted(values)
    gap = ordered[1][0].sqrt() - ordered[0][0].sqrt()
    return values, ordered[0][1], gap


D = 8192
table = {
    0: [0] * 6,
    1: [3433146871175, 3060367203359, 1838357781707, 382179704879, 1909556683583, 5498286681659],
    2: [754232020127, 686938210559, 362122485119, 591046621775, 1745897971751, 1374407128943],
    3: [4275099184871, 2626615695503, 4233722824271, 6288999407183, 3335597501735, 4991345472215],
}
node = []
for col, prefix in enumerate([[], [PERMS[0]], [PERMS[0], PERMS[3]], [PERMS[0], PERMS[0]]]):
    values, winner, gap = decide(prefix)
    worst = max(abs(v.sqrt() - Dm(a).sqrt() / (36 * D)) * D for (v, p), a in zip(values, table[col]))
    need(worst <= 150, "enclosure col %d" % col)
    if col == 0:
        need(max(v for v, p in values) < Dm(10) ** -100, "block1 zero")
        print("col0 all exact potentials below 1e-100 (tie)")
        continue
    print("col%d winner %s gap_in_1/D %.1f max_dev_from_table_in_1/D %.3f"
          % (col, name(winner), gap * D, worst))
    need(winner == {1: PERMS[3], 2: PERMS[2], 3: PERMS[1]}[col], "winner")

# exhaustive leaf potential, to show what greedy selection does not claim
leaves = sorted((potential([a, b, c]), (a, b, c)) for a, b, c in product(PERMS, repeat=3))
greedy = (PERMS[0], PERMS[3], PERMS[2])
rank = [x[1] for x in leaves].index(greedy)
print("greedy leaf rank among 216 exact-phase leaf potentials", rank,
      "best", " ".join(map(name, leaves[0][1])))

# ---------- 2. Six class sums, labels taken from the README table only ----------
certificate = {
    ("Seed", 0): "aab40ae798800aa1e2c083c3d747e023",
    ("Seed", 1): "06522c3f35ba781948b0fcd6e9e06522",
    ("Seed", 2): "006be0d10394f6f09e7232fd42cab168",
    ("Early", 0): "b17204f549cbdd791610568144a2bd9b",
    ("Early", 1): "000011602b8752c986058ac39173baea",
    ("Early", 2): "000001a25c7c49692dcdd2532ddc7e29",
}
LAB = {
    "Seed": {3: 1, 5: 2},
    "Early": dict(zip(range(9, 27, 2), [0, 1, 2, 1, 2, 0, 1, 0, 2])),
}
BITS = 420
unit = 1 << BITS
for scheme, lab in LAB.items():
    low = [0, 0, 0]
    count = 0
    for m in range(1, 242, 2):
        low[lab.get(m, 0)] += (2 * unit) // (m * 3 ** m)
        count += 1
    for i in range(3):
        # labels of slots 27..241 are forced zero, later slots are bounded by the full tail
        hi = low[i] + count + (unit >> 370)
        for p in (64, 128):
            a, b = low[i] >> (BITS - p), hi >> (BITS - p)
            need(a == b == int(certificate[scheme, i][:p // 4], 16), "digits %s %d %d" % (scheme, i, p))
        print(scheme, i, certificate[scheme, i], "confirmed 64/128")

# ---------- 3. Restart budget, exact integers ----------
def cube(r):
    k = 3
    while (k + 1) ** 3 <= r:
        k += 1
    return k


worst = None
for r in range(216, 729):
    K, N = cube(r), 3 ** r
    need(K // 3 == 2 and 6 <= K <= 8, "width")
    S = sum((2 * K + 1) ** (3 * d) for d in range(1, K + 1))
    Tr = 2 * r * (r - 1) * r * S
    Tp = (32 * r + 1) * Tr
    need(Tp <= 66 * r ** 4 * K * (2 * K + 1) ** (3 * K), "Tprime bound")
    lhs = 5120 * Tp * K * r * r
    need(lhs <= 337920 * r ** 6 * 64 * 17 ** 24 < N, "budget %d" % r)
    Dr = 1
    while Dr < 4096 * r:
        Dr *= 2
    # e_r < 2/r with the square root replaced by the integer upper bound
    scale = 10 ** 40
    sq = F(isqrt(5120 * Tp * K * scale * scale // N) + 1, scale)
    e = sq + F(4 * -((-5 * N) // (32 * r)), N) + F(130, Dr)
    need(e < F(2, r), "e_r %d" % r)
    ratio = F(lhs, N)
    worst = max(worst or ratio, ratio)
print("Early three-column budget holds for every 216<=r<=728; worst 5120T'Kr^2/N = %.3e" % float(worst))

# ---------- 4. Displacement lies in the difference space; Machin and log edits ----------
def rank_q(vectors):
    rows = [list(map(F, v)) for v in vectors]
    rk = 0
    width = len(rows[0]) if rows else 0
    for c in range(width):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                m = rows[i][c] / rows[rk][c]
                rows[i] = [x - m * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


weights = {
    2: lambda m: F(2, m * 2 ** m),
    3: lambda m: F(2, m * 3 ** m),
    5: lambda m: (-1) ** ((m - 1) // 2) * (F(16, m * 5 ** m) - F(4, m * 239 ** m)),
}
need(weights[2](3) == F(1, 12) and weights[2](5) == F(1, 80), "ln3 edits")
need(weights[3](3) == F(2, 81) and weights[3](5) == F(2, 1215), "ln2 edits")
need(weights[5](3) == F(-16, 3 * 5 ** 3) + F(4, 3 * 239 ** 3), "pi edit 3")
need(weights[5](5) == F(16, 5 * 5 ** 5) - F(4, 5 * 239 ** 5), "pi edit 5")
rng = random.Random(1)
for trial in range(600):
    d = rng.randint(1, 4)
    k = rng.randint(3, 6)
    cols = [[rng.randint(-2, 2) for _ in range(d)] for _ in range(k)]
    if trial % 7 == 0:
        cols = [cols[0]] * k
    diffs = [[a - b for a, b in zip(c, cols[0])] for c in cols]
    q = rng.choice((2, 3, 5))
    J = rng.sample(range(1, 40, 2), 4)
    delta = [F(0)] * d
    for m in J:
        x, y = rng.randrange(k), rng.randrange(k)
        for c in range(d):
            delta[c] += weights[q](m) * (cols[y][c] - cols[x][c])
    need(rank_q(diffs + [delta]) == rank_q(diffs), "direction space")
    if rank_q(diffs) == 0:
        need(not any(delta), "rank zero")
print("600 random reassignments: displacement in span of column differences")

# ---------- 5. Finite translation list for regularized quotients ----------
def poly(terms, pt):
    # value and gradient of an integer polynomial at (z,x1,x2)
    v, g = F(0), [F(0)] * 3
    for c, e in terms:
        mono = F(c)
        for x, p in zip(pt, e):
            mono *= x ** p
        v += mono
        for i in range(3):
            if e[i]:
                term = F(c) * e[i]
                for j, (x, p) in enumerate(zip(pt, e)):
                    term *= x ** (p - (i == j))
                g[i] += term
    return v, g


def f_reg(P, Q, a, pt):
    p, dp = P
    q, dq = Q
    if abs(q) >= a:
        t, dt = 1 / q, -1 / q ** 2
    else:
        v = q / a
        t = (3 * v - 3 * v ** 3 + v ** 5) / a
        dt = (3 - 9 * v ** 2 + 5 * v ** 4) / a ** 2
    return p * t, [dp[i] * t + p * dt * dq[i] for i in range(3)]


branches = {"outer": 0, "inner": 0, "seam": 0}
for trial in range(4000):
    mk = lambda: [(rng.randint(-3, 3), [rng.randint(0, 2) for _ in range(3)]) for _ in range(rng.randint(1, 3))]
    P, Q = mk(), mk()
    j = rng.randint(0, 3)
    a = F(1, 2 ** j)
    pt = [F(rng.randint(1, 9), 10), F(rng.randint(-9, 9), 7), F(rng.randint(-9, 9), 5)]
    Delta = [F(0), F(rng.randint(-5, 5), 81), F(rng.randint(-5, 5), 1215)]
    if trial % 5 == 0:  # force the seam: Q = x1 - constant with |Q(x+Delta)| = a
        Delta = [F(0), F(1, 81), F(0)]
        pt[1] = a * rng.choice((-1, 1)) - Delta[1]
        Q = [(1, [0, 1, 0])]
    moved = [x + d for x, d in zip(pt, Delta)]
    P1, Q1 = poly(P, moved), poly(Q, moved)
    target = f_reg(P1, Q1, a, moved)
    c = 81 ** 6 * 1215 ** 6
    if abs(Q1[0]) >= a:
        got = f_reg((c * P1[0], [c * x for x in P1[1]]), (c * Q1[0], [c * x for x in Q1[1]]), a, pt)
        branches["seam" if abs(Q1[0]) == a else "outer"] += 1
    else:
        v = Q1[0] / a
        val = P1[0] * (3 * v - 3 * v ** 3 + v ** 5) / a
        grad = [P1[1][i] * (3 * v - 3 * v ** 3 + v ** 5) / a
                + P1[0] * (3 - 9 * v ** 2 + 5 * v ** 4) * Q1[1][i] / a ** 2 for i in range(3)]
        const = (F(c), [F(0)] * 3)
        got = f_reg((c * val, [c * x for x in grad]), const, F(1), pt)
        branches["inner"] += 1
    need(got == target, "translated template %d" % trial)
print("translated template value and gradient agree", branches)
print("ALL CONTROLS PASSED")
~~~
