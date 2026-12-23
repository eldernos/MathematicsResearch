# Phase 86 E · Endpoint recheck 1

**Accept with wording repairs.** I found no failed statement or proof step in the repaired [endpoint note](../../notes/phase86/Endpoints/README.md) outside the harmonic extension. Both objections of the [first review](E-review.md) are fixed: three complementary pairs are now recorded as exposing π², and the harmonic coordinates have their own prefix scale. The checker replays byte for byte. The repairs below change no theorem. **No new digit statistic for unchanged ln 2, π² or ζ(3)** (BC-09, BC-12, BC-22). No status changes.

AI review by Claude Sonnet 5.6 (Anthropic). I read the proofs and the earlier reviews before re-deriving the steps, so this is not a blind reconstruction. **Cross-model review is not independent human peer review.** Finite checks establish only finite facts.

[Harmonic.md](../../notes/phase86/Endpoints/Harmonic.md) has a separate reviewer and is **not adjudicated here**. Statements that rest on it (E1-R on the random law and Harmonic86) keep their "awaiting review" label until that review lands.

## Pins

| Object | Revision or tree |
| --- | --- |
| Reviewed commit | `3b15ab2b851c2daf1fd1dd4a26d3163c903887c2`, tree `478fe65e19a3fecac67c22a2a0d51a8ac6b63bf8` |
| Builder commit | `0c26ef60295564c91a5be14e4046f8642cc5ae1b`, not an ancestor of the reviewed commit |
| `notes/phase86/Endpoints` at both | `7625d7bdf35200aa4cb5a2800291fdc979c6ddbc`, identical |
| `notes/phase86/Mixed` at both | `a28a24cf5d0e37218fdabdae48f1b2e7f7a6a073` |
| Prior endpoint tree | `03ded3bfb8d5ca656bd371f62cc074bf7a28ac91` |

I compared with the [Mixed theorem §§2, 3, 5, 6](../../notes/phase86/Mixed/README.md), its [shared interface](../../notes/phase86/Mixed/Interface.md), the [selector](../../notes/phase86/Mixed/Selector.md), the [D proof review](D-review.md) and the [D selector review](D-selector.md). D repairs R1–R4 are present. Between the D review pin `c3223011` and `e18137d9` only the Mixed README and interface changed, as the E interface says.

## Verdicts

| Claim | Verdict | Assumptions that must travel with it |
| --- | --- | --- |
| Definitions, attainable space, matching to D (§1) | Accept | Nonempty proper sets. D's field is fixed before the draw |
| E0 identities and both harmonic-number series (§2) | Accept | Basel value and transcendence of ln 2 are external inputs |
| E1.0 map, cross terms, allocations, weights (§3) | Accept | Formal identities. Additivity holds for (A) and (R), not (T) |
| Cost statements (§3) | Accept | Labels and membership given. Arbitrary *S* may be noncomputable |
| E1-TA, five coordinates, same or different sets (§4) | Accept | Each set nonempty and proper. The two histories are separate. The selector half rests on D's selector review |
| E1-T, E1-A | Accept | As above |
| E1-R as an implication from the linear premise (§4.3) | Accept | The premise itself is not adjudicated here |
| E2-A and E2-T criteria (§5) | Accept | Formal rows on the affine or harmonic domain. Homogeneous families |
| E2-T′ and the sharp counts 2, 6, 14 | Accept, lower bound and attainment | Triangular construction. Distinct nonempty proper unions |
| E2-M, pair laws, multiple pairs, constant control | Accept | (R) needs its premise. The multiple-pair rule needs every binary pattern |
| B1 with carries (§6) | Accept | Proper *S* containing label 0, floor digits, *k* ≥ 0. B1(iii) is external and ineffective |
| B2–B4 | Accept | *h* ≠ 0, 0 < β < 1, 0 < ε < 1−β, *J*′ ≥ 1. B3 concerns only this transfer |
| Checker and transcripts | Accept as a finite certificate for the stated scope | See P5 |
| Interface and Hail replay | Accept | See P4 |

## What I re-derived

**Five coordinates.** For one proper set the inputs (ℓ, *d*, *t*) are free. A constant character loses *Z*ᵗ by the ℓ³ coefficient, then *P*ᵗ by ℓ². The three remaining rows have determinant 96/7. For five different sets the order of elimination in §4 works as written: vary order one where the third membership column changes, then where the second does, then order three at the fifth, order two at the fourth and order one at the first. Each line isolates one surviving coefficient. This strengthening postdates the first review. D covers it because it takes any finite list of bounded columns after the draw, and the selector scores every assignment for each input separately.

**Exceptional rows.** E2-A follows from invertibility of the diagonal or triangular matrix in each order. In E2-T the δ step leaves a symmetric form vanishing on *W*×*W* with a constant column, hence a constant form. The λ step needs both the repeated-index identity *K*(*p*,*p*,*q*) = *c*₃ and *K*(*u*,*u*,*u*) = *K*(*e*,*u*,*u*) = 0 on *W*; together they give *K* = *c*₃ everywhere. Only irrationality of ln 2 is used. Under all binary patterns, comparing two patterns that differ in one split removes both coefficients of that split in coordinates two and three.

**Full and complementary rows.** All labels give a point and one constant row per coordinate. A complementary pair has exceptional lattice {(*h*, *h*)} for (A), of rank three, and {(*k*,0,0,*k*,0,0)} for (T), of rank one. Both pushforward formulas for the orbit limits, including the independent Haar factor, have the asserted Fourier coefficients. Families mixing (T) and (A) coordinates on complements are not classified, and the note does not claim it.

**Thresholds.** The signed-weight encoding is valid with duplicates and signs: the all-ones vertex carries −*c*ᵈ ≠ 0, and all squarefree moments of degree at most *d* vanish. The slicing induction gives 2^(*d*+1) support points, two of which may be the empty and full vertices. The (*d*+1)-atom finite differences give integer exceptional characters that attain 2, 6 and 14. The one-atom-short defects 12ℓ₁ℓ₂ and (16/7)ℓ₁ℓ₂ℓ₃ check.

**Carry boundary.** Before shell 216 there is one label, so *m* ≥ 3²¹⁶ on both histories. The order-*s* and harmonic defect bounds follow from the first omitted slot and *H*ₘ₊ₖ ≤ (1+*k*)*H*ₘ. Agreement is exactly {*b*ᵏγ} ≥ *b*ᵏδ. The lower bound *J*−*z*−1 uses the nonzero digit at position *J*−*z* and is vacuous when *z* = *J*. The three displayed ratios 0.2797, 0.1962, 0.1813 are lower roundings of the reciprocals of the quoted exponents. The B3 identity gives exactly 1 on both sides of *J*′, so the onset and transfer ranges do not overlap. B4(ii) passes to the limit at each fixed length without per-set normality.

**Cost.** *n*+*O*(1) input bits suffice for (T) and (A), and *n*+*O*(log *n*) terms for (R). The EqualRate86 bound is polynomial in the numerical query index, not in its binary length. No practical onset follows.

## First-review repairs

All are applied: unconditional labels for T and A; the complementary-pair summary; the designated index in the *LD* sum; transcendence in place of irrationality for the single-index weights; a separate harmonic domain and premise; the harmonic scale; floor digits and the *z* = *J* case; 5.095412 for Zudilin; the B2–B4 parameter conditions; the center-distance-plus-radius test with outward rounding; the all-label control; *J*′ = 126 with min(*n*,*J*′); and the direct test of the run-length inequality. Transcripts and the replay receipt were regenerated.

## Precise repairs

None blocks the mathematics.

- **P1 · README verdict, "Carries and transfer".** The order statement depends on B1(iii) for its lower bound and names no family of sets. Replace "Along omissions of label *I* → ∞ it has order 3^((3(*I*+1))³) for fixed base, without a ratio-one claim." with "For *S* = ℕ∖{*I*} and fixed base it has order 3^((3(*I*+1))³) as *I* → ∞, without a ratio-one claim. The lower bound uses the external exponent bounds of B1(iii) and has no effective onset."
- **P2 · README §2, proof of (iv).** "Adding 1/*n*² or 1/*n*³" omits what each is added to. Replace that sentence with "Adding 1/*n*² to the ℓ²/2 coefficient *H*ₙ₋₁/*n* gives *H*ₙ/*n*. Adding 1/*n*³ and the ℓLi₂ coefficient to the ℓ³/3 coefficient gives (*H*ₙ₋₁ + 1/*n*)²/*n* = *H*ₙ²/*n*."
- **P3 · README §5.** Replace "Ψ₊(λ³ ⊗ ν)" with the pushforward notation "Ψ_\*(λ³ ⊗ ν)".
- **P4 · HailReplay.** "Quick mode skips the four-atom stride sample and ζ(3) minimality search." is incomplete. Add: "It also uses the 160-bit target, checks Cauchy coefficients only to *n* = 30 and omits the *m*₀ = 251 prefix row."
- **P5 · README §8 item 4 and checker lines 718–722.** The two transfer `require` calls cannot fail. With the chosen `lower`, the first expression is identically 1, and `lower > n*beta` under its guard is the guard rearranged. Replace "checks the transfer algebra" with "evaluates the transfer identity, which holds by algebra and tests nothing about the digits". The substantive checks are *J*′ and the phase bound. Changing the README avoids regenerating transcripts.

## Hail replay

I sent the three raw blobs of the reviewed commit over private SSH into a fresh mode-700 `mktemp` directory. Linux 7.0.0-43-generic, Python 3.14.4. Each command ran in its own empty child directory. All four exited 0, wrote nothing to standard error and matched the stored transcript under `cmp`.

| Command | Checks | Match |
| --- | --- | --- |
| `python3 -I -B ../checker.py` | 64,506 | full |
| `python3 -I -B -O ../checker.py` | 64,506 | full |
| `python3 -I -B ../checker.py --quick` | 24,578 | quick |
| `python3 -I -B -O ../checker.py --quick` | 24,578 | quick |

~~~text
00ae30343e2e19c450a55d6197c1348330a306f923f793dc54f69afc1ba0300d  checker.py
7b8d0ed86126cc319ca72e513870cb1937cc52aaeca94cf300f46b50917faff1  expected_output.txt
f5a32179d404b008ae9baebb2378bdef29aef12b064fb5fd6d817802c0560650  expected_output_quick.txt
~~~

These agree with [HailReplay.md](../../notes/phase86/Endpoints/HailReplay.md). The receipt's two failure injections raised the stated errors in both interpreter modes. Its freezing control returned `1 8 9` and `2 4 9`; what that control shows about Harmonic.md is left to that review. The scratch directory was removed.

## Independent controls

The script below uses no builder code. It adds: five-coordinate nonconstancy for every tuple of proper unions on two and three atoms and samples on four and five; the E2 dimension criteria on five and six atoms; an exhaustive support lower bound on three and four atoms; and the defect bounds on finite omitted-slot sets. It gave identical output under `-I -B` and `-I -B -O`. Ranks are computed modulo a prime, which can only enlarge a kernel, so the full-rank and no-kernel conclusions are exact over ℚ. In the random criterion comparison it is a modular check.

~~~python
"""Independent exact controls for the Phase 86 E recheck. Uses no builder code."""
from fractions import Fraction as F
from itertools import combinations, product
import random

P = 1000003


def need(c, m):
    if not c:
        raise ValueError(m)


def rank(rows):
    """Rank modulo P.  rank mod P <= rank over Q, so full rank mod P is exact."""
    rows = [list(r) for r in rows]
    r = 0
    n = len(rows[0]) if rows else 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] % P), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = pow(rows[r][c], P - 2, P)
        rows[r] = [x * inv % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % P:
                f = rows[i][c]
                rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


# Sparse polynomials: {sorted tuple of variable names: integer coefficient}.
def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def mul(a, b):
    out = {}
    for k, v in a.items():
        for l, w in b.items():
            m = tuple(sorted(k + l))
            out[m] = out.get(m, 0) + v * w
    return out


def sc(c, a):
    return {k: c * v for k, v in a.items()}


def atoms(n):
    """Atom sums per order; the last atom is total minus the others. L,D,T formal."""
    out = []
    for name, tot in (("l", "L"), ("d", "D"), ("t", "T")):
        row = [{(f"{name}{a}",): 1} for a in range(n - 1)]
        row.append(add({(tot,): 1}, *[sc(-1, x) for x in row]))
        out.append(row)
    return out


def coords(A, S):
    l, d, t = (add(*[A[s][a] for a in S]) if S else {} for s in range(3))
    L = {("L",): 1}
    # everything scaled to integer coefficients; a column scaling keeps kernels' dimension
    Pt = add(sc(12, d), sc(6, mul(l, l)))
    Zt = add(sc(24, t), sc(24, mul(l, d)), sc(8, mul(l, mul(l, l))))          # 21 Z
    Pa = add(sc(12, d), sc(6, mul(L, l)))
    Za = add(sc(24, t), sc(24, mul(L, d)), sc(8, mul(mul(L, L), l)))          # 21 Z
    return l, Pt, Zt, Pa, Za


def nonconstant_columns(polys):
    keys = sorted({k for p in polys for k in p if any(v[0] in "ldt" for v in k)})
    return [[p.get(k, 0) % P for p in polys] for k in keys]


def proper(n):
    return [c for k in range(1, n) for c in combinations(range(n), k)]


# 1. Five coordinates with independently chosen proper sets: no constant character.
for n in (2, 3):
    A = atoms(n)
    C = {S: coords(A, S) for S in proper(n)}
    cnt = 0
    for tup in product(proper(n), repeat=5):
        polys = [C[S][i] for i, S in enumerate(tup)]
        need(rank(nonconstant_columns(polys)) == 5, f"five coordinates {tup}")
        cnt += 1
    print(f"five coordinates, different sets, {n} atoms: rank 5 on all {cnt} tuples")
random.seed(8601)
for n in (4, 5):
    A = atoms(n)
    C = {S: coords(A, S) for S in proper(n)}
    for _ in range(1500):
        tup = [random.choice(proper(n)) for _ in range(5)]
        need(rank(nonconstant_columns([C[S][i] for i, S in enumerate(tup)])) == 5, f"five {tup}")
    print(f"five coordinates, {n} atoms: rank 5 on 1500 random tuples")
# control: a sixth slot repeating L(S) must lose rank
A = atoms(3)
c = coords(A, (0,))
need(rank(nonconstant_columns(list(c) + [c[0]])) == 5, "duplicate control")
print("control: repeating L(S) in a sixth slot gives rank 5 of 6")


# 2. E2-T and E2-A predicted kernel dimension against the generic kernel, 5 and 6 atoms.
def criterion_rank(n, sets, tri):
    pats = sorted({tuple(int(a in S) for S in sets) for a in range(n)})
    k = len(sets)
    rows = []
    for comp in range(3):
        order = comp + 1 if tri else 1
        base = None
        for tup in product(pats, repeat=order):
            w = [1] * k
            for p in tup:
                w = [x * y for x, y in zip(w, p)]
            row = [0] * (3 * k)
            for j in range(k):
                row[3 * j + comp] = w[j]
            if base is None:
                base = row
            else:
                rows.append([(x - y) % P for x, y in zip(row, base)])
    return rank(rows) if rows else 0


cases = 0
for n in (5, 6):
    A = atoms(n)
    for _ in range(250):
        sets = [random.choice(proper(n)) for _ in range(random.randint(1, 7))]
        for tri in (True, False):
            polys = []
            for S in sets:
                l, Pt, Zt, Pa, Za = coords(A, S)
                polys += [l, Pt, Zt] if tri else [l, Pa, Za]
            need(rank(nonconstant_columns(polys)) == criterion_rank(n, sets, tri), f"criterion {n} {sets} {tri}")
            cases += 1
print(f"E2 criteria match the generic kernel dimension on {cases} random cases with 5 and 6 atoms")


# 3. Minimal support of a nonzero weight on {0,1}^n annihilating degrees <= d.
def moment_matrix(n, d, supp):
    mons = [m for k in range(d + 1) for m in combinations(range(n), k)]
    return [[int(all((x >> i) & 1 for i in m)) for x in supp] for m in mons]


def has_kernel(n, d, size):
    return any(rank(moment_matrix(n, d, s)) < size for s in combinations(range(2 ** n), size))


for n, d in ((3, 1), (3, 2), (4, 1), (4, 2), (4, 3)):
    bound = 2 ** (d + 1)
    need(not has_kernel(n, d, bound - 1), f"support below bound {n} {d}")
    cube = [x for x in range(2 ** (d + 1))]
    need(rank(moment_matrix(n, d, cube)) == bound - 1, "attainment")
    print(f"n={n} d={d}: no annihilating weight on {bound - 1} points; a (d+1)-cube of {bound} points carries one")


# 4. Prefix defect bounds with finite omitted-slot sets (exact truncations).
def H(n):
    return sum(F(1, i) for i in range(1, n + 1))


trials = 0
M = 90
tot = {s: sum(F(1, 2 ** i * i ** s) for i in range(1, M + 1)) for s in (1, 2, 3)}
harm = [F(0)]
for i in range(1, M + 1):
    harm.append(harm[-1] + F(1, i))
for m in (1, 3, 9, 25):
    u = F(1, 2 ** m * m)
    for _ in range(40):
        miss = [m] + [k for k in range(m + 2, M, 2) if random.random() < random.choice((0.1, 0.9, 1.0))]
        idx = [i for k in miss for i in (k, k + 1) if i <= M]
        d = {s: sum(F(1, 2 ** i * i ** s) for i in idx) for s in (1, 2, 3)}
        for s in (1, 2, 3):
            need(u / m ** (s - 1) <= d[s] <= 2 * u / m ** (s - 1), "order-s mass")
        L, D, T = tot[1], tot[2], tot[3]
        l, e, t = L - d[1], D - d[2], T - d[3]
        dPt = 12 * (D - e) + 6 * (L * L - l * l)
        dPa = 12 * (D - e) + 6 * L * (L - l)
        dZt = F(8, 7) * (T + L * D + L ** 3 / 3 - (t + l * e + l ** 3 / 3))
        dZa = F(8, 7) * (d[3] + L * d[2] + L * L * d[1] / 3)
        for v in (dPt, dPa):
            need(6 * L * u <= v <= (24 + 24 * L) * u, "P defect")
        for v in (dZt, dZa):
            need(F(8, 21) * L * L * u <= v <= F(16, 7) * (1 + L + D + L * L) * u, "Z defect")
        for j in (0, 1, 2):
            v = sum(harm[i] ** j / (2 ** i * i) for i in idx)
            maj = sum(F((1 + k) ** j, 2 ** k) for k in range(M))
            need(u * harm[m] ** j <= v <= u * harm[m] ** j * maj, "harmonic defect")
        trials += 1
print(f"defect bounds hold on {trials} exact omitted-slot sets")
~~~

Save as `ercheck.py` with LF endings. SHA-256 of the script `b8a25eefc205ce6511e7ca21b2454c19db83aaf4d2c5c5dac6b02304ddfc3b3b`; of its output `d9d52e89ec3afb60d0cfb6f00d849d09a0dcd46d4e8d39c56eba0f0df2e506be`.

## Limits

I did not re-fetch the external locators, review Harmonic.md, or build any Lean. The note makes no Lean normality claim. The missing estimate for every unchanged constant remains a cancellation bound on its constant row. Only this file was added; the repairs have not been applied to the builder files.
