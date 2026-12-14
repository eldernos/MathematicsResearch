# Referee D — exact base-4 one-step Markov parity ceiling

**Referee:** Claude Opus 5.5, acting as a hostile review sub-agent. This is cross-model AI review. It is not independent human peer review.
**Date:** 2026-12-13.

## Files reviewed

The author edited these files while I was reviewing them. I read an earlier one-theorem Lean draft and a three-checkpoint draft of `D-proof.md`, then re-audited the versions below.

| File | SHA-256 |
|---|---|
| `D-proof.md` | `8f958e841959e7992b79d89a04b2a650d2daeae5418c6e929095e5c5685e8eb8` |
| `D-Markov.lean` | `5445fce1eed6f2c2bb006a6a4eb14dc5cf3ac2464b57304d4b62de3639a0a5e8` |
| `D-certificate.py` | `77a535fe0fbd24ed1c4a075a0dfcbd8f53ad6b810497d38bbc4e47cb585c731c` |
| `D-axioms.log`, `D-certificate.log`, `D-check.txt`, `D-manifest.json` | as on disk at 14:49 |

The reference is Phase 65 W2-Ex-WLP §4 at commit `5a7a92ca`, `notes/phase65/w2-ex-wlp-astra.md` L153–193.

## Verdict

**Accept the mathematics, with minor revisions to labels and documentation.**

Among base-4 laws whose greedy digits form a stationary one-step Markov chain with *p* > 0 and *D* = *p*/4, the maximum of *p* is the unique positive root ρ of

```math
Q(p) = 23265p^4 + 59734p^3 + 41985p^2 - 2496p - 5096,
```

with ρ = 0.306303494012352870990782… The maximum is attained, and not by a unique chain.

I found no mathematical gap in the upper bound, the elimination, the attainment certificate, the extension to every interval, or the forced-entry (uniqueness) claims. Every issue below concerns labels, reproducibility or wording.

The theorem is stronger than Phase 65 Theorem 4. That theorem gives 63*p*² + 85*p* ≤ 32, so *p* ≤ 0.306739. At ρ, 63ρ² + 85ρ − 32 ≈ −0.053.

## 1. Deriving the strengthened upper condition

I derived this before reading the author's §2.

**Conventions.** Write *a* = 1 + *p*, *c* = 1 − *p* and *w* = (*a*, *c*, *a*, *c*). Let *T* be the transition matrix, with rows indexed by the current digit, and *B* = diag(*w*)*T*. Let *F*<sub>*i*</sub>(*t*) be the conditional mass of [0, *t*) for the tail after digit *i*, and *U*<sub>*i*</sub>(*t*) = 1 − *F*<sub>*i*</sub>(1 − *t*).

*D* = *p*/4 forces the stationary vector *w*/4. The forward error lies in [0, *p*/4]. Hence *t* ≤ *aF*<sub>*i*</sub>(*t*) ≤ *t* + *p* on even rows, and *t* − *p* ≤ *cF*<sub>*i*</sub>(*t*) ≤ *t* on odd rows.

The forward error also implies *T*<sub>00</sub> = *T*<sub>33</sub> = 1/4, *b* + *d* ≥ *L* = (2 − *p*)/4, *z* ≥ 1/4 and *u* + *z* ≤ 3*c*/4. Here *x* = *T*<sub>03</sub>, *u* = *ax*, *v* = *B*<sub>23</sub>, *z* = min(*u*, *v*), *b* = *B*<sub>10</sub> and *d* = *B*<sub>30</sub>.

**Row 1 at .03 = 3/16.** We have *F*<sub>1</sub>(.03) = *T*<sub>10</sub>*F*<sub>0</sub>(3/4) = *T*<sub>10</sub>(1 − *x*). The odd-row bound *cF*<sub>1</sub> ≤ *t* gives

```math
b(1 - x) \le 3/16.
```

**Row 3 at .0303 = 51/256.** We have *F*<sub>3</sub>(.0303) = *T*<sub>30</sub>*F*<sub>0</sub>(.303), and *F*<sub>0</sub>(.303) = (1 − *x*) + *xF*<sub>3</sub>(.03) = (1 − *x*)(1 + *xd*/*c*). Therefore *cF*<sub>3</sub>(.0303) = *d*(1 − *x*)(1 + *xd*/*c*).

Both even rows satisfy *aU*<sub>*i*</sub>(*t*/4) = *B*<sub>*i*3</sub>*U*<sub>3</sub>(*t*) ≥ *t*/4, so 4*zU*<sub>3</sub>(*t*) ≥ *t*. At *t* = 205/256 this gives

```math
d(1 - x)\left(1 + \frac{xd}{c}\right) \le c - \frac{205c}{1024z}.
```

Multiplying by *c* gives the form *q*(*x*, *d*) + 205*c*²/(1024*z*) ≤ *c*², where *q*(*x*, *d*) = *d*(1 − *x*)(*c* + *xd*). This is the author's (5), and both forms match Checkpoint 2 and Lean `h0303`.

**Comparison with Phase 65.** Phase 65 summed rows 1 and 3 at the shared prefix .03 and subtracted 13*c*/(64*z*) = 208*c*/(1024*z*). The new row-3 test subtracts slightly less, 205*c*/(1024*z*). It gains the factor 1 + *xd*/*c* ≈ 1.07 on the left, and keeping the two rows separate is what makes it sharper.

**Elimination (independent).**
- The left side of the .0303 bound decreases in *u*. Its derivative in *u* has the sign of *d*/*c* − 1 − 2*ud*/(*ac*) < 0, so take *u* = 3*c*/4 − *z*.
- Take *b* = 3/(16(1 − *x*)), the largest allowed value, and *d* = *L* − *b*, since the left side increases in *d*.
- At *z* = 3*c*/8, sympy reduces the left side minus the right side to *Q*(*p*)/(3072(1 + *p*)²(11*p* + 5)) exactly. *Q* is irreducible over ℚ. Its only real roots are −0.4468… and ρ.
- A brute-force grid over *z* ∈ [1/4, 3*c*/8] and *u* ∈ [*z*, 3*c*/4 − *z*], assuming no monotonicity in *z*, puts the feasibility threshold at 0.306303494012. This agrees with ρ, so the optimum is at *u* = *v* = 3*c*/8.

## 2. Line-by-line audit of `D-proof.md`

**Theorem statement. Correct.** *D* is the supremum over half-open intervals [*s*, *t*) ⊂ [0, 1]. The extremal set is a segment of distinct irreducible, aperiodic, atomless laws. Every maximizer has *B*<sub>13</sub> = 0.

**§1, stationary vector. Correct.**
- The even-cell errors sum to *p*/2 and each cell error has magnitude at most *p*/4, which forces *w*/4.
- The recursion *M*(*s*) ≥ *s*/2 + *M*(*s*/4) holds because the rightmost *s*/4 of both even cells, plus the rightmost *s*/4 of cell 3, lie in *T*<sub>4</sub><sup>−1</sup>[1 − *s*, 1).
- This gives *M*(*s*) ≥ 2*s*/3, then *c*/4 ≥ 1/6 and *p* ≤ 1/3.

**§1, atoms. Correct.**
- A path of positive probability eventually uses only transitions of probability one.
- Starting the stationary chain in a state on that deterministic tail gives a single path of mass at least 1/6.
- An atom has mass at most *D* ≤ 1/12 by shrinking [*x*, *x* + ε).

**§1, symbolic versus greedy coding. Correct.**
- The events "constant 3 from position *n* onward" increase in *n* and all have probability *q*.
- Their union therefore also has probability *q*.
- Greedy recoding raises the contrast to *p* + 2*q*. The cell errors then force *p*/4 ≥ (*p* + 2*q*)/4, so *q* = 0.

**Inequality (1). Correct.** The oscillation of *E*(*x*) = μ([0, *x*)) − *x* on [0, 1] equals the stated *D*. Its quarter-point values are 0, *p*/4, 0, *p*/4, 0, which gives the strips. The certificate's `strip` test encodes exactly these strips.

**Recursion (2). Correct.** The half-open conventions agree, and *F*<sub>*j*</sub>(1) = 1 because no tail ends in 3<sup>∞</sup>.

**Relations (3). Correct.** I re-derived each item:
- *bF*, *dF* ≤ *t*/4 from rows 1 and 3 at *t*/4.
- 4*zU* ≥ *t* from both even rows.
- *F*(1 − *t*/4) = 1 − *xU*(*t*).
- *c*(1 − *U*(1 − *t*/4)) = *cF*<sub>3</sub>(*t*/4) = *dF*(*t*).

The scaling argument for *T*<sub>00</sub> = *T*<sub>33</sub> = 1/4 needs *b* + *d* ≥ 1/2 − *p* > 0 and *z* ≥ 1/4 > 0. Both are established.

**Constraints (4). Correct.** These follow from the column balances for columns 0 and 3. *B*<sub>13</sub> ≥ 0 is dropped.

**§2, bound (5). Correct.** It matches §1 of this report.

**§2, comparison bullets. All correct.** I checked each identity by hand.
- *q*(*x*, *d*) − *q*(*X*, *d*) = *d*(*X* − *x*)(*c* − *d* + (*x* + *X*)*d*).
- *d*(1 − *X*) ≥ *D*<sub>0</sub>(1 − *y*) − *L*(*X* − *y*).
- (*Xd* − *yD*<sub>0</sub>)(1 − *X*) ≥ (*X* − *y*)(*D*<sub>0</sub> − *LX*) ≥ 0.
- The penalty above 205*c*/384 is 205*ce*/(384*z*). It is at least *e*/2 because *z* ≤ 3*c*/8 < 205*c*/192.

The bound *X* ≤ 1/4 is where *p* ≥ 1/4 is needed. The bound *D*<sub>0</sub> ≥ 1/6 follows from *L* − *D*<sub>0</sub> ≤ 1/4, as in Lean `hB'`.

**§2, identity and root. Correct.** Sympy confirms the identity with zero residual. *Q*(*p*)/*p* is a sum of increasing terms, so the positive root is unique.

**§2, forced transitions. Correct.**
1. *Q*(ρ) = 0 with strict inequality for *e* > 0 forces *e* = 0.
2. Hence *u* = *v* = 3*c*/8 and *B*<sub>13</sub> = 0.
3. Next *b* ≤ *L* − *D*<sub>0</sub>, so *d* ≥ *D*<sub>0</sub>.
4. *q*(*y*, ·) is strictly increasing, with derivative (1 − *y*)(*c* + 2*yd*) > 0, so *d* = *D*<sub>0</sub>.
5. Then *b* = *L* − *D*<sub>0</sub> and *B*<sub>20</sub> = 1/4 + *p*.

Columns 0 and 3 are therefore forced and the middle columns are not. This is the correct uniqueness statement: *p* and the stationary vector are unique, and the matrix is not.

**§3, margins. Correct.** All four column sums equal *w*. Entries are affine in *h*.

**§3, cylinder bound, irreducibility and aperiodicity. Correct.** Every *T*<sub>*ij*</sub> < 1/2, so each length-*n* cylinder has mass at most 2<sup>1−*n*</sup>. Column 0 and row 0 are positive and *T*<sub>00</sub> > 0.

**§3, enclosure logic. Correct, and cleaner than a contraction argument.**
- Concavity follows from the support tests, so the upper wall is the minimum of its edge lines.
- The upper wall meets the upper strip at every vertex, so it meets it everywhere.
- Nonnegative *T*<sub>*ij*</sub> preserve the vertical order, so each map 𝒜<sub>*ij*</sub> sends the region between the row-*j* walls into the region between the row-*i* walls.
- Induction on word length from (0, 0) puts every graph point at a base-4 fraction inside the walls.
- Continuity, which follows from the absence of atoms, extends this to every point.

The phrase "They enclose the diagonal since their endpoints are fixed" is imprecise. The upper wall is concave and the lower wall convex with the same endpoints. Nothing uses this remark.

**§3, "both endpoint computations suffice". Correct.** I checked it word by word and then mechanically:
- Every upper vertex uses only rows 1 and 3, column 0, column 3, or *T*<sub>20</sub>.
- Row 1 at the knot 3 has ordinate 1 − *T*<sub>13</sub> = 1.
- Row 1 at the knot 21 uses *T*<sub>12</sub>*T*<sub>20</sub>.
- The only *h*-dependent vertex is the lower vertex .2 in row 0. Its images use column 0.
- Every abscissa is fixed, so each slack is linear in the ordinates.

**§3, distinct laws. Correct.** The mass of the cylinder 01 is *h*/4.

**§4 evidence table.** The labels need hedging; see G1 below.

**§4, the "Remaining scope" example. Correct.**
- The constant paths 0 and 1 project to the points 0 and 1/3, giving *D* = 2/3.
- The alternating paths 0101… and 1010… project to 1/15 and 4/15, giving *D* = 1 − 1/5 = 4/5.

## 3. Certificate audit (`D-certificate.py`)

**Arithmetic in ℚ[*P*]/(*Q*). Sound.**
- Reduction is correct.
- Each inverse is checked by multiplication.
- A sign of zero is reported only for an exact zero remainder, which is sound without irreducibility.
- Nonzero signs use interval evaluation on [lo, hi] with lo > 0, which is valid termwise.
- The isolation check combined with the unique positive root pins ρ.

`check()` survives `-O`. A singular pivot raises `StopIteration`, so it cannot pass silently. `T` and the `lru_cache` are rebuilt for each *k*.

**Orientation. Correct.** `branch(i,j,·)` uses row *i* prefix sums. Stationarity checks column sums Σ<sub>*j*</sub>*w*<sub>*j*</sub>*T*<sub>*ji*</sub>. The upper slack is ≥ 0 exactly when a point lies on or below the edge line, given *x*<sub>1</sub> < *x*<sub>2</sub> from `ordered`. The lower slack uses the reversed sign. The two exact contacts, at row 1 .03 and row 3 .0303, cross-check the recursion orientation.

**Coverage. Correct.** The upper tests number 17 edges × 21 vertices = 357 and the lower tests 6 × 10 = 60. Every source row is included, as is the zero transition 1→3; the knot 3 in row 1 makes that test tight. Endpoints are included.

**Replay.** I reran it locally under Python 3 with `-I -B` and with `-I -B -O`. Both exited 0 with empty stderr, identical output and 1,330 checks. My output hash differs from the logged hash only because of Windows line endings.

## 4. Lean audit (`D-Markov.lean`)

**Compilation.** I compiled hash `5445fce1…` myself on Hail with Lean 4.36.0, using the `~/phase38-full-gate` environment at HEAD `3d6cdd17`. It exited 0. All four theorems (`quartic_of_short_words`, `scale`, `quartic_of_outer_branches`, `strict_ceiling`) depend only on `propext`, `Classical.choice` and `Quot.sound`. The file contains no `sorry`, `admit`, `native_decide`, `axiom` or `unsafe`.

**Hypotheses match the paper.**
- `hcol0` is the column-0 identity.
- `hcol3` is the column-3 inequality with *B*<sub>13</sub> ≥ 0 dropped.
- `hfx` and `hud` are the outer branches of (2).
- `hF` and `hU` are (3).
- The .0303 derivation goes through *A* = 3/4, *C* = 13/16, *J* = 51/64, *H* = 205/256, and these are correct.

**Scope.** The kernel check covers the algebraic and functional reductions only. The translation from the measure to the function hypotheses, the forced-equality argument and the attainment are paper or certificate steps. The file states this.

## 5. Independent checks

These were run outside the repository, in the session scratchpad. They are supporting evidence only, not a replacement for the exact certificate.

| Check | Result |
|---|---|
| Sympy re-derivation of the balanced equation | Exactly *Q*/(3072(1 + *p*)²(11*p* + 5)). *Q* is irreducible. The Lean `idn` residual is 0. |
| Grid elimination over (*z*, *u*), with no monotonicity assumed in *z* | Threshold 0.306303494012, equal to ρ |
| CDF of the candidate on all 4<sup>8</sup> words of length 8 in each cell, at 40 digits, for *h* = 0.22, 0.225, 0.23 | min *E* = 0 and max *E* = *p*/4 + 6·10<sup>−42</sup> (rounding). Stationarity error is at most 6·10<sup>−42</sup>. Entries lie in [0.115, 0.426]. |
| Affinity in *h* of every slack, strip and ordinate, at 60 digits | Deviation from affine is at most 8·10<sup>−62</sup>. Only the lower vertex (0, .2) varies with *h*. |
| Numerical scan of *h* with the same walls | The tests pass for *h* ∈ [0.214, 0.264] on a 0.001 grid. The certified [0.22, 0.23] is a conservative sub-segment. This is informative only. |

No literature reference was found or needed. The problem is internal to the project.

## 6. Gaps and requested changes

All of these are minor. None affects the result.

**G1 — Evidence labels.** The §4 checkpoint table labels three rows "Kernel-verified". Under AGENTS.md that label should mean a repository-gated module with a `leanchecker` replay. This is a standalone `lean` run outside the gate.
- Suggested wording: "kernel-checked by standalone `lean` 4.36.0, not in the repository gate, no `leanchecker`".
- Keep the headline "Lean-supported paper proof" for the upper bound and "Paper proof + Finite certificate" for attainment.
- When the result is registered, use **Lean-supported paper proof + Finite certificate**.

**G2 — Reproducibility of the Lean log.** `D-axioms.log` records the file hash and Lean version but not the environment. Add the gate HEAD `3d6cdd17` and the Mathlib revision from its `lake-manifest.json`. Note that `Mathlib.Basic.Real.Basic` exists in that Mathlib.

**G3 — Make the affinity claim mechanical.** The "inspection of the displayed suffixes" in §3 is correct, but it is a manual step. Add an exact assertion to the certificate:
- every upper vertex, and every lower vertex except (0, '2'), is identical for *k* = 22 and *k* = 23;
- or run *h* symbolically as a linear parameter.

This would make the segment claim fully certificate-backed.

**G4 — Wording.**
- Replace "They enclose the diagonal since their endpoints are fixed" with the concave/convex statement.
- "This also covers *p* < 1/4" should read "for *p* < 1/4 the conclusion *p* < ρ is immediate".
- Checkpoint 3 in the earlier draft said "Exact verification pending". It is now superseded, so make sure no stale copy is propagated.

**G5 — Note on optimality.** Optimality of ρ uses only rows 1 and 3 at two words together with the column balances. This is worth stating as a remark, since it shows which constraints bind:
- the row-1 contact at .03 and the row-3 contact at .0303;
- the row-2 upper contact at .1, from *B*<sub>20</sub> = 1/4 + *p*;
- the column-3 contacts *u* = *v* = 3*c*/8.

**G6 — Separation of claims (already correct; keep it).** Keep this result separate from the unrestricted invariant-measure ceiling of 1/3 and from any orbit or constant. It changes no benchmark status.

## 7. Conclusion

| Claim | Verdict | Label |
|---|---|---|
| Upper bound *Q*(*p*) ≤ 0, so *p* ≤ ρ | Accept | Lean-supported paper proof |
| Attainment at ρ, including every interval, by the certified segment *h* ∈ [0.22, 0.23] | Accept | Paper proof + Finite certificate |
| At the maximum, *T*<sub>13</sub> = 0, columns 0 and 3 forced, middle columns not unique | Accept | Paper proof |
| Exact maximum ρ ≈ 0.3063034940123529 | Established, subject to G1–G4 | — |
