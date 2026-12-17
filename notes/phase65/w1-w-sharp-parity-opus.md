# Phase 65 Wave I: Team W (Opus). Appendix D, the sharp parity law above the threshold

**Branch** `research/phase-65-classical-repetitions` · **base** `250deaca` · **companion script** [`scripts/phase65_w1_w_sharp_parity_opus.py`](../../scripts/phase65_w1_w_sharp_parity_opus.py)

**Scope.** This is a hostile, independent check of Appendix D of the Phase 65 brief (revised following the cross-provider internal audit [`r1-w-sharp-parity-review-astra.md`](r1-w-sharp-parity-review-astra.md)). Appendix D is the candidate resolution of [Phase 64 Question 4.4](../phase64/w1-w-parity-opus.md) for every even base *b* = 2*m* ≥ 4. Every step of D1–D4 was re-derived before the construction was trusted. The lower bound is proved for every *T*<sub>*b*</sub>-invariant Borel probability measure on [0, 1). Atoms are allowed, and no Markov, ergodicity or equal-cell hypothesis is used. Both this note and the cross-provider AI audit are internal reviews; **neither is independent human peer review.** No classical constant is involved, so **no benchmark status changes**.

## Verdict

**Appendix D is accepted without repair.** No rational failing state exists in any tested configuration, and every line of D1–D4 has a paper proof below. Phase 64 Question 4.4 is resolved. The order of the sharp excess is δ/log(1/δ), and the leading constant is 1/(*bm*) = 1/(2*m*²).

| Item | Result | Evidence label |
|---|---|---|
| D1: δ ≤ Φ(*D* − *p*/*b*) for every invariant μ | **Correct.** Atoms are allowed, and no equal-cell hypothesis enters. The passage from the kernel-verified finite-*N* inequality to the infinite sum is exact once *b*<sup>−*N*−2</sup> ≤ η. The same finite inequality forces η > 0. The infimum passes through the increasing homeomorphism Φ (§1). | **Kernel-verified:** finite-*N* inequality `beyond_threshold_excess_lower` (Phase 64). **Paper proof:** the passage *N* → ∞, η > 0 and the infimum. **Finite certificate:** saturation identity (S5). |
| D2–D3: *f*, the branch functions *A*, *O*, *E* and all windows | **Correct in every line**, including all the red-team cases: *b* = 4 first; *t* just above, at and below *b*<sup>−*k*</sup>; collapse of the flat portion; all joins; *u* just right of *r*; the closed endpoint *t* = *b*<sup>−2</sup> (§2). | **Paper proof.** **Finite certificate:** E3 replay (285 cases, 2660 knots, 16471 vertex visits; checks the brief's weaker *u* − *bd* ≤ *A*, *O* ≤ *u* bounds). Also 63 hostile parameter pairs checked for the stronger W1–W6 windows by three distinct point-selection methods sharing `Construction.windows` (S1, S2), plus strip/arrangement checks at the closed endpoint. |
| D4: operator, Banach fixed point, measure | **Correct.** The operator has contraction factor 2/*b*. The fixed point gives an atomless invariant probability with Π = *p* and *D* ≤ *d* (§3). | **Paper proof.** **Finite certificate:** exact iterates 𝒯<sup>*n*</sup>id and exact *b*-adic values of the fixed point (S3, S4). |
| Sandwich Φ<sup>−1</sup>(δ) ≤ η(δ) ≤ Ψ<sup>−1</sup>(δ) | Holds for 0 < δ ≤ (2*m*² − 2*m* + 1)/(2*m*(2*m* − 1)), the closed endpoint included. For *b* = 4 this range is 0 < δ ≤ 5/12. | **Paper proof.** |
| **Q4.4** | η(δ) = δ/(*bm*(*H* + log<sub>*b*</sub>*H* + *O*<sub>*b*</sub>(1))) with *H* = log<sub>*b*</sub>(1/δ). The limit η(δ) log<sub>*b*</sub>(1/δ)/δ equals 1/(*bm*), and the right derivative is η′(0+) = 0. Explicit bracket for the *O*<sub>*b*</sub>(1) term: §4 and Corollary 5.3. | **Paper proof.** **Finite certificate:** exact inverses and κ constants (S5). |
| G-form lower bound Φ̃ (new) | Exact closed form Φ̃(η) = *b*(*m*−1)η + (*b*+*m*−1)*S*(*bm*η/(*b*+*m*−1)), with Ψ < *bmS* ≤ Φ̃ < Φ and Φ̃(*b*<sup>−*K*</sup>) = *bmS*(*b*<sup>−*K*</sup>). Improves the upper end of the second-order bracket: for *b* = 4 the bracket shrinks from [0.1644, 1.3334] to [0.1644, 0.9943], up to the explicit correction of Theorem 4.4 (§5). | **Paper proof.** **Finite certificate:** exact maximization and closed-form match in 48/48 cases (S6). |
| Unequal cell masses vs. nominal Ψ<sup>−1</sup> and actual μ<sub>*t*</sub> at finite δ (new) | Three exact invariant measures for *b* = 4 (Markov orders 5 and 6, at δ ≈ 1/5, 1/10, 1/20). All three strictly beat the **nominal** upper bound *t* = Ψ<sup>−1</sup>(δ) on excess *D* − Π/4 (and nominal discrepancy *d* = Π/4 + *t*), with η<sub>up</sub>/Ψ<sup>−1</sup>(δ) ≤ 0.8726, 0.9413, 0.9179. Against the **actual** Appendix D measure μ<sub>*t*</sub> at matching exact *t* = Ψ<sup>−1</sup>(δ): **A and C strictly beat μ<sub>*t*</sub>**, whereas **B strictly loses to μ<sub>*t*</sub>** (§5.5). | **Finite certificate** (S7). |
| Second-order constant, oscillation, finite-δ optimum value/structure | Not determined (existence of a minimizer for *p* > 0 follows by compactness, §5.7). | **Open.** |
| One-step Markov ceiling (Phase 64 §5) | Untouched. Nothing here is one-step Markov, and nothing here lies at or below the threshold (§5.8). | **Open** (unchanged). |
| Lean 4 | Wave III blueprint L1–L9. It names the exact missing implication if only stage A is done (§6). | Assessment only. Nothing new is kernel-verified. |

---

## 0. Notation

Let *b* = 2*m* ≥ 4, *T*(*y*) = {*by*} on [0, 1), and *C*<sub>*k*</sub> = [*k*/*b*, (*k*+1)/*b*). Let μ be a *T*-invariant Borel probability measure on [0, 1). Atoms are allowed. Define

```math
\Pi(\mu)=\sum_{k=0}^{b-1}(-1)^k\mu(C_k),\qquad
D(\mu)=\sup_{0\le s<t\le 1}\bigl|\mu([s,t))-(t-s)\bigr| .
```

Write *P* = (*m*−1)/(*b*−1), *c* = 1 − *P* = *m*/(*b*−1) and *r* = 1/*b*. For *p* = *P* + δ with 0 < δ ≤ *c* = 1 − *P* (so *p* ∈ (*P*, 1] and the admissible set is nonempty), let η(δ) = inf{*D*(μ) : Π(μ) = *p*} − *p*/*b*, the finite real infimum over invariant μ (with the convention inf ∅ = +∞ if δ > *c*). For a single μ we also write η = *D*(μ) − Π(μ)/*b*. The three comparison functions are defined for *t* ≥ 0 by

```math
S(t)=\sum_{n\ge1}\min\bigl(b^{-n-1},t\bigr),\qquad
\Phi(t)=b(m-1)t+bmS(t),\qquad
\Psi(t)=bmS(t)-bt \qquad (t\ge 0).
```

Throughout, Ψ is inverted on [0, *b*<sup>−2</sup>] only (its strictly increasing branch, with range [0, *c* − *r*]).

The reverse distribution function is *M*(*u*) = μ([1 − *u*, 1)) for *u* ∈ [0, 1]. Put *G*(*u*) = *M*(*u*) − *u*. Two exact facts are used throughout. Neither needs any endpoint convention, because only additivity over disjoint half-open intervals is used.

* **(F1)** μ([*s*, *t*)) = *M*(1−*s*) − *M*(1−*t*), so μ([*s*, *t*)) − (*t* − *s*) = *G*(1−*s*) − *G*(1−*t*). The pairs (1−*t*, 1−*s*) run over all pairs *v* < *u* in [0, 1], and *G*(0) = *G*(1) = 0. Hence *D* = sup *G* − inf *G*.
* **(F2)** *T*<sup>−1</sup>[1−*u*, 1) is the disjoint union of [(*k*+1−*u*)/*b*, (*k*+1)/*b*) over 0 ≤ *k* < *b*. Number the cells from the right, so branch *j* is digit *k* = *b*−1−*j*. Invariance then reads *M*(*u*) = Σ<sub>*j*</sub> φ<sub>*j*</sub>(*u*), where φ<sub>*j*</sub>(*u*) = *M*((*j*+*u*)/*b*) − *M*(*j*/*b*). In particular φ<sub>0</sub>(*u*) = *M*(*u*/*b*).

## 1. D1: the lower bound, reconstructed independently

**Theorem 1** (Phase 64 Theorem 4.2, re-derived). Let μ be invariant with Π(μ) = *P* + δ and δ > 0, and let η = *D*(μ) − Π/*b*. Then η > 0 and δ ≤ Φ(η). Consequently η(δ) ≥ Φ<sup>−1</sup>(δ) for every 0 < δ ≤ *c* = 1 − *P* (and vacuously for δ > *c* under the convention inf ∅ = +∞).

*Proof.* Write *x*<sub>*k*</sub> = μ(*C*<sub>*k*</sub>) and *p* = Π.

1. **Cells.** We have Σ<sub>odd</sub> *x*<sub>*k*</sub> = (1−*p*)/2. Each of the *m*−1 odd cells other than the last has *x*<sub>*k*</sub> ≥ 1/*b* − *D*, by the discrepancy of the cell itself. Since 1/2 − (*m*−1)/*b* = 1/*b*, it follows that *x*<sub>*b*−1</sub> ≤ (1−*p*)/*b* + (*m*−1)η.
2. **Tails.** Fix *u* ∈ [0, 1] and an even digit *k*. The final segment seg<sub>*k*</sub>(*u*) = [(*k*+1−*u*)/*b*, (*k*+1)/*b*) has measure at least *x*<sub>*k*</sub> − (1−*u*)/*b* − *D*. This uses the discrepancy of the complementary half-open initial piece of the cell. Summing over the *m* even digits with Σ<sub>even</sub> *x*<sub>*k*</sub> = (1+*p*)/2 gives a total of at least *m*(*u*/*b* − η). The total is also ≥ 0. These segments and the final segment [1−*u*/*b*, 1) of the last cell are disjoint pieces of *T*<sup>−1</sup>[1−*u*, 1) (F2). Hence *M*(*u*) ≥ *m*(*u*/*b* − η)<sub>+</sub> + *M*(*u*/*b*).
3. **Finite chain.** Start at *u* = 1/*b*, iterate *N* times and drop *M*(*b*<sup>−*N*−1</sup>) ≥ 0. With *M*(1/*b*) = *x*<sub>*b*−1</sub> and Step 1 this is exactly the kernel-verified inequality

   ```math
   \delta\le\Phi_N(\eta):=b(m-1)\eta+bm\Bigl(\sum_{n=1}^{N}\min\bigl(b^{-n-1},\eta\bigr)+\frac{b^{-N-1}}{b-1}\Bigr)\qquad(N\ge1).
   ```

4. **Passage to the infinite sum.** This is the step that a finite truncation does not settle by itself.
   * If η ≤ 0, then min(*b*<sup>−*n*−1</sup>, η) = η ≤ 0 for all *n*, so Φ<sub>*N*</sub>(η) ≤ *bm b*<sup>−*N*−1</sup>/(*b*−1), which tends to 0 as *N* → ∞. That gives δ ≤ 0, a contradiction. Hence η > 0, without evaluating Φ on negative arguments and without appeal to any other theorem.
   * For η > 0, the difference is Φ<sub>*N*</sub>(η) − Φ(η) = *bm* Σ<sub>*n*>*N*</sub> (*b*<sup>−*n*−1</sup> − η)<sub>+</sub>. Every term vanishes once *b*<sup>−*N*−2</sup> ≤ η. Then Φ<sub>*N*</sub>(η) = Φ(η) *exactly*, so δ ≤ Φ(η) is one instance of the finite statement and no limit is taken.
5. **Infimum.** Φ is continuous on [0, ∞) with Φ(0) = 0 and Φ(*t*) → ∞. It is strictly increasing, with slope ≥ *b*(*m*−1) > 0 on every piece. So Φ is an increasing homeomorphism of [0, ∞), and δ ≤ Φ(η(μ)) is equivalent to η(μ) ≥ Φ<sup>−1</sup>(δ). This holds for every admissible μ, so it holds for the infimum. The admissible set is nonempty for every *p* ∈ [−1, 1] (in particular for 0 < δ ≤ *c* = 1 − *P*): the point masses at the fixed points 0 and 1/(*b*−1) have Π = +1 and −1, and convex combinations interpolate. ∎

**No equal-cell hypothesis.** Step 1 uses only the per-cell discrepancy of *m*−1 odd cells. Step 2 uses only the parity sum over the even cells. No two cell masses are ever compared. **Atoms.** Every set used is half-open, and every identity is additivity over disjoint half-open pieces, so no continuity of *M* is used.

**Evidence.** Steps 1–3 are **Kernel-verified** as `beyond_threshold_excess_lower` in `NormalityChecker/Phase64ParityThreshold.lean`. Its hypotheses are `MeasurePreserving (Tb b) μ μ`, `μ (Ico 0 1) = 1` and `HasDiscrepancyBound μ (Π/b + η)`, for every real η and every *N*. Steps 4–5 are a **Paper proof**. **Finite certificate (S5):** Φ<sub>*N*</sub>(η) = Φ(η) exactly when *b*<sup>−*N*−2</sup> ≤ η, and Φ<sub>*N*</sub>(η) > Φ(η) otherwise. This is checked for *b* ∈ {4, 6, 8, 10, 16}, η ∈ {1/100, 10<sup>−5</sup>, 3·4<sup>−9</sup>, *b*<sup>−7</sup>} and 1 ≤ *N* ≤ 24.

## 2. D2–D3: hostile line-by-line audit

Fix 0 < *t* < *b*<sup>−2</sup>. Set *p* = *P* + Ψ(*t*), *d* = *p*/*b* + *t*, *L* = *p* − *d* and *f*(*u*) = *m* Σ<sub>*n*≥1</sub>(*ub*<sup>−*n*</sup> − *t*)<sub>+</sub>. Every assertion of this section is a **Paper proof**. The script verifies the full W1–W6 windows exactly on the S2 parameter pairs of §2.5 (**Finite certificate**, families `C` and `W`; the E3-only parameter pairs such as (40, 40<sup>−3</sup>) check construction facts and the weaker E3 bounds *u* − *bd* ≤ *A*, *O* ≤ *u*).

### 2.1 The function *f*

On [0, 1] only the terms with *b*<sup>−*n*</sup> > *t* survive, so the sum is finite. Each term is convex and nondecreasing, so *f* is too. *f* vanishes exactly on [0, *bt*], and its knots are *b*<sup>*k*</sup>*t* for *k* ≥ 1. On (*b*<sup>*k*</sup>*t*, *b*<sup>*k*+1</sup>*t*) the slope is *m*(1 − *b*<sup>−*k*</sup>)/(*b*−1). This lies in [*m*/*b*, *c*) = [1/2, *c*), and *c* < 1.

The recursion *bf*(*u*) − *bf*(*u*/*b*) = *bm*(*u*/*b* − *t*)<sub>+</sub> = *m*(*u* − *bt*)<sub>+</sub> holds termwise. Direct summation gives *f*(*r*) = *m*(Σ*b*<sup>−*n*−1</sup> − *S*(*t*)) = *c*/*b* − *mS*(*t*). Substituting *p* = *P* + *bmS* − *bt* shows *r* − *d* equals the same value, so *z*<sub>0</sub> := *f*(*r*) = *r* − *d*.

**Range.** On (*b*<sup>−*K*−2</sup>, *b*<sup>−*K*−1</sup>] we have Ψ = *t*(*bmK* − *b*) + *bm b*<sup>−*K*−1</sup>/(*b*−1). Its slope is ≥ *b*(*m*−1) > 0, with Ψ(0+) = 0. At the top, Ψ(*b*<sup>−2</sup>) = *c* − *r* = (2*m*² − 2*m* + 1)/(2*m*(2*m*−1)), which is 5/12 for *b* = 4 and is checked exactly in S5. Hence *P* < *p* < 1 − *r*.
* *z*<sub>0</sub> > 0 if and only if *r* > *bt*, that is *t* < *b*<sup>−2</sup>.
* *L* − *z*<sub>0</sub> = *p* − *r* > *P* − *r* > 0, because *P* > *r* is equivalent to 2*m*² − 4*m* + 1 > 0, which holds for *m* ≥ 2.
* *L* + 1 − *p* = 1 − *d*.

**Lower boundary.** *f* − (*u* − *d*) is convex with slope < *c* − 1 < 0, and it vanishes at *r*. So *h* = max(*f*, *u* − *d*) equals *f* on [0, *r*] and *u* − *d* on [*r*, 1].

### 2.2 *A* on [0, *z*<sub>0</sub>]: single-valuedness and slopes

The graph {(*f*(*u*), *bf*(*u*/*b*)) : 0 ≤ *u* ≤ *r*} is the graph of a function of *z*.
* On the flat portion [0, *bt*] both coordinates vanish (*u*/*b* ≤ *t*). The whole flat portion collapses to the single point (0, 0).
* On [*bt*, *r*], *f* is strictly increasing.

On the piece (*b*<sup>*k*</sup>*t*, *b*<sup>*k*+1</sup>*t*) ⊂ [*bt*, *r*], the recursion gives *bf*′(*u*) = *m* + *f*′(*u*/*b*). Hence

```math
\frac{dA}{dz}=\frac{f'(u/b)}{f'(u)}=b-\frac{m}{f'(u)}=\frac{1-b^{1-k}}{1-b^{-k}}\in[0,1).
```

The first nonflat piece (*k* = 1) has slope 0. *A* is continuous, so these piece slopes control it everywhere. If *b*<sup>−3</sup> ≤ *t* < *b*<sup>−2</sup> there is only one nonflat piece, and *A* ≡ 0 on [0, *z*<sub>0</sub>]. For *b* = 4 this is every *t* ∈ [1/64, 1/16). Put *g* = *z*<sub>0</sub> − *A*(*z*<sub>0</sub>). Since *A*(0) = 0 and the slope is ≤ 1, 0 ≤ *g* ≤ *z*<sub>0</sub> < *L* < *p*.

### 2.3 Joins, *O*, *E*, terminal values

Above *z*<sub>0</sub>, *A*(*z*) = min(1−*p*, *z* − *g*).
* **Join at *z*<sub>0</sub>.** The uncapped value *z*<sub>0</sub> − *g* equals *A*(*z*<sub>0</sub>). The cap is inactive there because *A*(*z*<sub>0</sub>) ≤ *z*<sub>0</sub> < *r* < 1 − *p* (relaxing to *r* ≤ 1 − *p* at the closed endpoint *t* = *b*<sup>−2</sup>, where *z*<sub>0</sub> = 0 < *r* ≤ 1 − *p* remains strict).
* **Second join at *z*<sub>c</sub> = *g* + 1 − *p*.** It lies in (*z*<sub>0</sub>, 1): *z*<sub>c</sub> > *z*<sub>0</sub> because 1 − *p* > *A*(*z*<sub>0</sub>), and *z*<sub>c</sub> < 1 because *g* < *p*.
* **Joins of *O* = min(1−*p*, (*z* − *L*)<sub>+</sub>).** They are at *L* and 1 − *d*, both in (0, 1).

*A* and *O* are nondecreasing and 1-Lipschitz. So *E* = (*bz* − *A* − (*m*−1)*O*)/*m* has slopes in [(*b* − 1 − (*m*−1))/*m*, *b*/*m*] = [1, 2], and *E* − id is nondecreasing.

The terminal values are *A*(1) = 1−*p* (since *g* < *p*) and *O*(1) = 1−*p* (since *L* < *p*). Then *E*(1) = (*b* − *m*(1−*p*))/*m* = 1 + *p*. The sum *A* + (*m*−1)*O* + *mE* = *bz* holds by definition. On [0, *r*], *O*(*f*(*u*)) = 0 because *f*(*u*) ≤ *z*<sub>0</sub> < *L*. With the recursion this gives *E*(*f*(*u*)) = (*bf*(*u*) − *bf*(*u*/*b*))/*m* = (*u* − *bt*)<sub>+</sub>, so *E*(*z*<sub>0</sub>) = *r* − *bt*.

### 2.4 The six windows (D3) on the state set *h*(*u*) ≤ *z* ≤ *u*

| Window | Proof |
|---|---|
| W1: *A* ≤ *z*, *O* ≤ *z* | *A*(0) = 0 with slope ≤ 1 on [0, *z*<sub>0</sub>], *z* − *g* ≤ *z* above *z*<sub>0</sub>, and (*z* − *L*)<sub>+</sub> ≤ *z*. |
| W2: *O* ≥ *u* − *p* | *z* − *L* ≥ *u* − *d* − *L* = *u* − *p* and 1 − *p* ≥ *u* − *p*. |
| W3: *A* ≥ *u* − *bd* | If *z* ≤ *z*<sub>0</sub>, then *u* ≤ *r*, since otherwise *h*(*u*) = *u* − *d* > *z*<sub>0</sub>. Then *u* − *bd* < 0 because *bd* = *p* + *bt* > *r*. If *z* ≥ *z*<sub>0</sub>, then *z* − *g* ≥ *u* − *d* − *z*<sub>0</sub> = *u* − *r* ≥ *u* − *bd*, and 1 − *p* ≥ 1 − *bd* ≥ *u* − *bd*. |
| W4: *E* ≤ *u* + *p* | *E* − id is nondecreasing and *E*(1) − 1 = *p*. |
| W5: *E* ≥ *u* − *bt* | If *u* ≤ *r*: *E*(*z*) ≥ *E*(*f*(*u*)) = (*u* − *bt*)<sub>+</sub>. If *u* ≥ *r*: *z* ≥ *u* − *d* ≥ *z*<sub>0</sub>, and slope ≥ 1 gives *E*(*z*) ≥ *r* − *bt* + (*u* − *d* − *z*<sub>0</sub>) = *u* − *bt*. |
| W6: *A* ≥ *bf*(*u*/*b*) | If *u* ≤ *r*: *A*(*z*) ≥ *A*(*f*(*u*)) = *bf*(*u*/*b*). If *u* ≥ *r*: *A*(*z*) ≥ min(1−*p*, *A*(*z*<sub>0</sub>) + *u* − *r*). Here *bf*(*u*/*b*) ≤ *A*(*z*<sub>0</sub>) + *c*(*u* − *r*), and *bf*(*u*/*b*) ≤ *bf*(*r*) = 1 − *p* − *bt*. |

**u just right of *r*.** At *u* = *r* + ε the state set is [*z*<sub>0</sub> + ε, *r* + ε]. The *u* ≥ *r* halves of W3, W5 and W6 apply uniformly. Both sides of *r* are also probed at distance 10<sup>−30</sup> in S2(c).

### 2.5 Red-team parameter sets and what was found

* **E3 replay (S1).** This is a division-free rewrite of Appendix E3 with identical logic and counting. It covers *b* = 4, 6, …, 40 and *t* = *s b*<sup>−*k*</sup> with *s* ∈ {1, 3/2, 1/2} and *k* ∈ {3, 4, 6, 10, 17}, checking the brief's weaker *u* − *bd* ≤ *A*, *O* ≤ *u* inequalities alongside *u* − *bt* ≤ *E* ≤ *u* + *p*, *A* ≥ *bf*(*u*/*b*) and the sum identity (whereas S2 checks the stronger W1–W6 bounds *A*, *O* ≤ *z* and *O* ≥ *u* − *p*). It reproduces exactly **285 cases, 2660 A-knots and 16471 vertex visits**, the counts asserted in the brief.
* **Hostile extension (S2).** 63 open-range parameter pairs.
  * *b* = 4 (29 pairs):
    * *t* = 1/16 − ε for ε ∈ {4<sup>−3</sup>, 4<sup>−5</sup>, 4<sup>−8</sup>, 4<sup>−12</sup>, 2<sup>−60</sup>, 10<sup>−6</sup>};
    * *t* = 1/17, 1/20, 1/63, 1/64, 1/65;
    * 1/64 ± 4<sup>−10</sup> and 1/64 ± 10<sup>−12</sup>;
    * 1/255, 1/256, 1/257 and 1/256 ± 4<sup>−12</sup>;
    * 4<sup>−5</sup>, 4<sup>−6</sup> ± 4<sup>−14</sup>, 4<sup>−8</sup>, 4<sup>−12</sup>, 4<sup>−20</sup>;
    * 3/1000, 7/100000 and 10<sup>−9</sup>.
  * *b* = 6 (9 pairs total): eight values at and around 6<sup>−2</sup>, 6<sup>−3</sup> and 6<sup>−4</sup>, together with 6<sup>−10</sup>.
  * *b* ∈ {8, 10, 12, 16, 64} (25 pairs): *b*<sup>−2</sup> − *b*<sup>−6</sup>, *b*<sup>−3</sup>, *b*<sup>−3</sup> ± *b*<sup>−9</sup> and *b*<sup>−5</sup>.
  
  Each open-range case is checked by three distinct point-selection methods sharing the single `Construction.windows` evaluator (which checks the full W1–W6 inequalities):
  * (a) strip vertices (2,391 visits);
  * (b) the full line arrangement, with every pairwise intersection that lies in the state set (1,250 points);
  * (c) explicit probes perturbing *u*-knots and *r* by ±10<sup>−30</sup>, evaluating at vertical boundaries, midpoint, ±10<sup>−30</sup> from the vertical boundaries, and admissible horizontal cuts in `zcuts`, without systematically perturbing *z* around each horizontal cut (5,189 points).
  
  The minimum window slacks from (a) and (b) agree exactly in all 63 cases.
* **Finding: the construction is rigid.** Six windows are attained with zero slack in all 63 cases: *A* ≤ *z*, *A* ≥ *bf*(*u*/*b*), *E* ≤ *u* + *p*, *E* ≥ *u* − *bt*, *O* ≤ *z* and *O* ≥ *u* − *p*. Only *A* ≥ *u* − *bd* has room. In every *b* = 4 case its minimum slack is exactly *bt*, attained where *A* is capped at 1 − *p* near *u* = 1.
* **The closed endpoint *t* = *b*<sup>−2</sup>** (outside the brief's open range). Here *z*<sub>0</sub> = 0, *f* ≡ 0 on [0, *r*], *g* = 0, and the graph part of *A* is the single point (0, 0). At the cap join *r* < 1 − *p* relaxes to *r* ≤ 1 − *p* (since *p* = 1 − 1/*b*), while *A*(*z*<sub>0</sub>) = *z*<sub>0</sub> = 0 < *r* ≤ 1 − *p* stays strict; all other proofs above go through verbatim, giving *p* = 1 − 1/*b* and *d* = 1/*b*. The windows were checked via strip vertices and the full line arrangement (methods (a) and (b)) for *b* = 4, 6 and 10. So the sandwich holds on the closed range 0 < δ ≤ *c* − *r*.

### 2.6 Why vertex checks are complete for a fixed (*b*, *t*)

Every window slack is affine in (*u*, *z*) on each cell of an arrangement cut out of the state polygon {0 ≤ *u* ≤ 1, *h*(*u*) ≤ *z* ≤ *u*}. The arrangement has three kinds of lines:
* vertical lines at the knots of *f*, *f*(·/*b*) and *h*, all in {0, *r*, 1} ∪ {*b*<sup>*k*</sup>*t*};
* horizontal lines at the knots of *A*, *O* and *E*, all in knots(*A*) ∪ {*L*, 1 − *d*};
* the boundary lines *z* = *u*, *z* = *u* − *d* and the lines through the pieces of *f* on [0, *r*].

The cells are convex polygons. An affine function attains its minimum over a convex polygon at a vertex, and every vertex is an intersection of two arrangement lines inside the polygon.
* E3 and S2(a) enumerate all such vertices strip by strip (E3 checking the weaker *u* − *bd* ≤ *A*, *O* ≤ *u* bounds; S2(a) checking the full W1–W6 windows through `Construction.windows`).
* S2(b) enumerates every pairwise intersection outright and passes each admissible point to `Construction.windows`.
* S2(c) samples *u*-knot perturbations and admissible horizontal cuts through `Construction.windows` without relying on the vertex-completeness argument.

So for each tested S2 pair (*b*, *t*) (the 63 open-range pairs strictly below *b*<sup>−2</sup> with two-sided probes around smaller powers, plus strips and arrangements at the 3 closed-endpoint cases *t* = *b*<sup>−2</sup>) the vertex checks S2(a) and S2(b) give a complete exact proof of every window W1–W6 (**Finite certificate**). They do not prove untested *t*, which is what §2.4 provides. (Note: the top-of-file docstring summary in the companion script briefly mentions `b^-2` alongside three methods; as verified by lines 285–288 and 1165–1215, all *t* > *b*<sup>−2</sup> are rejected and the closed endpoint runs strips and arrangements.)

## 3. D4: operator, fixed point and measure

All statements below are **Paper proofs**. Their finite instances are **Finite certificates** S3 and S4.

1. **The space.** *X* is the set of continuous nondecreasing *M* on [0, 1] with *M*(0) = 0, *M*(1) = 1 and *h* ≤ *M* ≤ id. It is a closed subset of *C*[0, 1], hence complete. It contains id, since *f*(*u*) ≤ *cu* ≤ *u* (strict for *u* > 0).
2. **The operator.** Put *S*<sub>0</sub> = *A*, *S*<sub>*j*</sub> = *O* for even *j* > 0 and *S*<sub>*j*</sub> = *E* for odd *j*. Define (𝒯*M*)((*j*+*u*)/*b*) = (*j* − *p*(*j* mod 2) + *S*<sub>*j*</sub>(*M*(*u*)))/*b*.
   * **Junctions.** At *v* = (*j*+1)/*b*, branch *j* at *u* = 1 gives *j* + 1 − *p* if *j* is even, since *S*<sub>*j*</sub>(1) = 1 − *p*. It gives *j* + 1 if *j* is odd, since *E*(1) = 1 + *p*. This equals branch *j*+1 at *u* = 0, because *S*<sub>*j*+1</sub>(0) = 0.
   * **Endpoints.** (𝒯*M*)(0) = 0 and (𝒯*M*)(1) = (*b* − 1 − *p* + 1 + *p*)/*b* = 1.
   * Continuity and monotonicity follow branch by branch.
3. **Cone.** For *v* = (*j*+*u*)/*b* and *z* = *M*(*u*) ∈ [*h*(*u*), *u*]:
   * 𝒯*M* ≤ id is W1 and W4.
   * 𝒯*M* ≥ *v* − *d* is W3 for *A*. For *O* it is W2 with *p* ≤ *bd*. For *E* it is W5 with *bd* − *p* = *bt*.
   * On branch 0, *v* ≤ *r* and *h*(*v*) = *f*(*v*) = *f*(*u*/*b*). The missing condition *A*(*M*(*u*))/*b* ≥ *f*(*u*/*b*) is exactly W6.
4. **Contraction.** |𝒯*M* − 𝒯*N*| at (*j*+*u*)/*b* is |*S*<sub>*j*</sub>(*M*(*u*)) − *S*<sub>*j*</sub>(*N*(*u*))|/*b*. Lip *E* ≤ 2 and Lip *A* = Lip *O* = 1 bound this by 2‖*M* − *N*‖/*b*. For *b* = 4 the factor is 1/2. By Banach there is a unique fixed point *M*\*.
5. **Measure.** *F*(*x*) = 1 − *M*\*(1 − *x*) is continuous and nondecreasing with *F*(0) = 0 and *F*(1) = 1. Its Lebesgue–Stieltjes measure μ<sub>*t*</sub> is an atomless probability on [0, 1) with μ<sub>*t*</sub>({1}) = 0. Moreover μ<sub>*t*</sub>([*a*, *c*)) = *F*(*c*) − *F*(*a*) for every convention, and μ<sub>*t*</sub>([1−*u*, 1)) = *M*\*(*u*).
6. **Invariance.** By the fixed-point equation and *S*<sub>*j*</sub>(0) = 0, φ<sub>*j*</sub>(*u*) = *S*<sub>*j*</sub>(*M*\*(*u*))/*b*. Their sum is (*A* + (*m*−1)*O* + *mE*)(*M*\*(*u*))/*b* = *M*\*(*u*). By (F2) this says μ<sub>*t*</sub>(*T*<sup>−1</sup>[*s*, 1)) = μ<sub>*t*</sub>([*s*, 1)) for every *s* ∈ [0, 1]. The tails {[*s*, 1)} form a π-system generating the Borel σ-algebra of [0, 1): [*s*, *s*′) = [*s*, 1) ∖ [*s*′, 1). So by Dynkin μ<sub>*t*</sub> ∘ *T*<sup>−1</sup> = μ<sub>*t*</sub>. The endpoint 1 never enters, because the preimage pieces lie in [0, 1).
7. **Parity and discrepancy.** The cell masses are *S*<sub>*j*</sub>(1)/*b*: (1−*p*)/*b* on the *m* odd digits and (1+*p*)/*b* on the *m* even digits. So Π = *p*. The cone gives *G*\* = *M*\* − id ∈ [−*d*, 0], so by (F1) *D* ≤ 0 − (−*d*) = *d*. The boundary intervals with *a* = 0 or *c* = 1 are included, because *G*(0) = *G*(1) = 0. Hence η(Ψ(*t*)) ≤ *t*, which is η(δ) ≤ Ψ<sup>−1</sup>(δ). The construction is never assumed to be minimal.

**Exact iterates (S3).** These are exact piecewise-linear iterates 𝒯<sup>*n*</sup>id with rational knots:
* *b* = 4, *t* ∈ {1/64, 1/17, 1/256}, *n* ≤ 4, up to 1,469 knots;
* *b* = 6, *t* = 1/216, *n* ≤ 3;
* *b* = 8, *t* = 1/512, *n* ≤ 2.

Each iterate was checked for:
* gluing, monotonicity and the endpoints;
* the cone *h* ≤ 𝒯<sup>*n*</sup>id ≤ id and *G* ∈ [−*d*, 0];
* cell masses *S*<sub>*j*</sub>(1)/*b* and Π = *p*;
* the operator tail identity Σ<sub>*j*</sub> [(𝒯<sup>*n*</sup>id)((*j*+*u*)/*b*) − (𝒯<sup>*n*</sup>id)(*j*/*b*)] = (𝒯<sup>*n*−1</sup>id)(*u*), sampled at the previous iterate's knots plus four rational probes (1/3, 2/7, *r*, *r* + 1/1000) against the previous iterate (only the fixed point *M*\* is invariant);
* the contraction ‖𝒯<sup>*n*+1</sup>id − 𝒯<sup>*n*</sup>id‖ ≤ (2/*b*)‖𝒯<sup>*n*</sup>id − 𝒯<sup>*n*−1</sup>id‖.

For *b* = 4 and *t* = 1/64 the successive sup-differences are 0.1406, 0.0527, 0.0251 and 0.0126. The last ratio is 1/2 to nine printed digits, so the factor 2/*b* is essentially attained.

**Exact fixed-point values (S4).** The functional equation determines *M*\* on *b*<sup>−*K*</sup>ℤ ∩ [0, 1] by a finite recursion from *M*\*(0) = 0 and *M*\*(1) = 1. S4 scans the **full** specified *b*<sup>−*K*</sup> grid for cone, monotonicity and discrepancy enclosures:
* cone and monotonicity across all *b*<sup>*K*</sup> + 1 grid points;
* *M*\*(1/*b*) = (1 − *p*)/*b*;
* the chain slack at *r* is *M*\*(1/*b*) − *z*<sub>0</sub> = *t*;
* the G-form identity of §5.1, with *g*<sub>*i*</sub> = −*p*/*b* for odd *i* and 0 for even *i*;
* agreement with every iterate within (2/*b*)<sup>*n*</sup>*d*, checked at stride `max(1, N // 4096)` (stride 4 on the depth-7 base-4 grids and stride 1 on the smaller grids).

A new observation: the measure μ<sub>*t*</sub> has *D*(μ<sub>*t*</sub>) < *d* strictly. The full-grid enclosures certify this at the following three parameter pairs (*b*-adic grid of mesh *b*<sup>−*K*</sup>, with *K* = 7, 7 and 5; decimal enclosures of *D*(μ<sub>*t*</sub>) and (*d* − *D*)/*t* are rounded outward, while non-terminating decimal approximations of *d* are downward-truncated to 9 places).

| *b*, *t* | *d* (exact / trunc.) | *D*(μ<sub>*t*</sub>) ∈ | (*d* − *D*)/*t* ∈ |
|---|---|---|---|
| 4, 1/64 | 5/32 = 0.156250000 | [0.155059814, 0.155120850] | [0.0722, 0.0762] |
| 4, 1/17 | 33/136 ≈ 0.242647058 | [0.226862290, 0.226923326] | [0.2673, 0.2684] |
| 6, 1/216 | 7/72 ≈ 0.097222222 | [0.097079332, 0.097207934] | [0.0030, 0.0309] |

**Strictness throughout 0 < *t* ≤ *r*² and exact rate (Paper proof; argument from the cross-provider internal audit `R1-W-SharpParity-Astra`, independently verified).** The strict inequality *D*(μ<sub>*t*</sub>) < *d* is not confined to those three points; it holds for **every** 0 < *t* ≤ *r*², so η(δ) < Ψ<sup>−1</sup>(δ) strictly throughout 0 < δ ≤ *c* − *r*. Write *q*(*x*) = *M*\*(*x*) − *f*(*x*) on [0, *r*] and *a* = (1 − *r*)(1 − *c*) = (*m* − 1)/*b* > 0.
1. *Lower bound on q.* For *x* ∈ [max(*bt*, *r*/*b*), *r*], set *v* = *bx* ∈ [*r*, 1]. Monotonicity from *M*\*(*r*) = *z*<sub>0</sub> + *t* and the cone give *M*\*(*v*) ≥ *z*<sub>0</sub> + max(*t*, *v* − *r*), while *bf*(*x*) ≤ *A*(*z*<sub>0</sub>) + *c*(*v* − *r*) and *bf*(*x*) ≤ *bf*(*r*) = 1 − *p* − *bt*. Subtracting on both the uncapped and capped pieces of *A* gives *bq*(*x*) ≥ (1 − *c*)*t* (since *bt* > (1 − *c*)*t* and max(*t*, *s*) − *cs* ≥ (1 − *c*)*t* for *s* ≥ 0), hence *q*(*x*) ≥ *r*(1 − *c*)*t* ≥ (1 − *c*)*xt* > *axt*. For *bt* ≤ *x* < *r*/*b*, pick *j* ≥ 1 with *b*<sup>*j*</sup>*x* ∈ [*r*/*b*, *r*). At each step *i* = 1, …, *j*, we have *b*<sup>*i*</sup>*x* ≥ *b*<sup>*i*+1</sup>*t* and *M*\*(*b*<sup>*i*</sup>*x*) ≤ *b*<sup>*i*</sup>*x* < *r* < *z*<sub>*c*</sub>, so every piece of *A* on [*f*(*b*<sup>*i*</sup>*x*), *M*\*(*b*<sup>*i*</sup>*x*)] has slope ≥ (1 − *b*<sup>−*i*</sup>)/(1 − *b*<sup>−*i*−1</sup>) (and slope 1 above *z*<sub>0</sub>). Telescoping the product gives *b*<sup>*j*</sup>*q*(*x*) ≥ (1 − *r*)*q*(*b*<sup>*j*</sup>*x*) ≥ (1 − *r*)*r*(1 − *c*)*t*, and using *r*/*b*<sup>*j*</sup> > *x* yields *q*(*x*) ≥ *axt* on all of [*bt*, *r*].
2. *Strictness on all branches.* For *v* = (*j* + *u*)/*b*, on even *j* (branches *A* and *O*) window W2 and strengthened W3 (*A*(*z*) ≥ *u* − *p*, proved identically to W3 since *r* < *p*) give *M*\*(*v*) − *v* + *d* ≥ *t* > 0. On odd *j* (branch *E*), *b*(*M*\*(*v*) − *v* + *d*) = *E*(*M*\*(*u*)) − *u* + *bt*. This is ≥ *bt* − *u* > 0 for *u* < *bt*, and ≥ *q*(*u*) ≥ *aut* > 0 for *bt* ≤ *u* ≤ *r* (since *E*′ ≥ 1 and *E*(*f*(*u*)) = *u* − *bt*). For *u* ≥ *r*, *M*\*(*u*) ≥ *z*<sub>0</sub> + max(*t*, *u* − *r*); because *L* − *z*<sub>0</sub> = *p* − *r* > *P* − *r* > *r*² ≥ *t*, *O* vanishes on [*z*<sub>0</sub>, *z*<sub>0</sub> + *t*], so *E*′ ≥ 2 − 1/*m* there and *E*′ ≥ 1 thereafter, giving *E*(*M*\*(*u*)) − *u* + *bt* ≥ (1 − 1/*m*)*t* > 0. By continuity of *M*\* − id + *d* on compact [0, 1], *D*(μ<sub>*t*</sub>) < *d* for every 0 < *t* ≤ *r*².
3. *Exact rate and two scales (0 < t ≤ r³).* On the remaining odd-branch range *t* ≤ *u* < *bt*, we have *bt* ≤ *bu* < *b*²*t* ≤ *r*; since *A* vanishes up to *f*(*b*²*t*) and has slope ≥ 1 − *r* on [*f*(*b*²*t*), *r*], *M*\*(*u*) ≥ (1 − *r*)(*aut* − *c*(*bt* − *u*)), and *E*(*z*) ≥ *z* together with (1 − *r*)*c* = 1/2 gives *E*(*M*\*(*u*)) + *bt* − *u* ≥ (1 − *r*)*at*². Combining all branches gives *d* − *D*(μ<sub>*t*</sub>) ≥ (1 − *r*)*at*²/*b*. Conversely, choosing *x* = *b*<sup>−*k*</sup> ∈ [*bt*, *b*²*t*) and propagating Lip(*A*) = 1 downward from *q*(*r*) = *t* gives *q*(*x*) ≤ *bxt*, so on an odd branch at *u* = *x*, *d* − *D*(μ<sub>*t*</sub>) ≤ 2*q*(*x*)/*b* ≤ 2*b*²*t*². Thus *d* − *D*(μ<sub>*t*</sub>) = Θ<sub>*b*</sub>(*t*²).
   * The **relative excess saving** (*d* − *D*(μ<sub>*t*</sub>))/*t* is **Θ<sub>*b*</sub>(*t*)**.
   * The **change in normalized second-order κ-units** δ/(*bm*η<sub>*t*</sub>) − δ/(*bmt*) (with η<sub>*t*</sub> = *D*(μ<sub>*t*</sub>) − *p*/*b* and δ = Ψ(*t*) = Θ<sub>*b*</sub>(*t* log<sub>*b*</sub>(1/*t*))) is **Θ<sub>*b*</sub>(*t* log<sub>*b*</sub>(1/*t*))**, while the logarithm term log<sub>*b*</sub>(1/η<sub>*t*</sub>) in κ shifts by only *O*<sub>*b*</sub>(*t*).

Both scales vanish as *t* ↓ 0, so the sharp first-order constant and second-order bracket of §4 are unaffected.

## 4. Asymptotics: resolution of Question 4.4

**Lemma 4.1 (log-periodic form).** Let 0 < *t* ≤ *b*<sup>−2</sup>, λ = log<sub>*b*</sub>(1/*t*) and *K* = ⌊λ⌋ − 1, so *t* ∈ (*b*<sup>−*K*−2</sup>, *b*<sup>−*K*−1</sup>]. Put θ = λ − *K* − 1 = λ − ⌊λ⌋ ∈ [0, 1). Then

```math
S(t)=Kt+\frac{b^{-K-1}}{b-1}=t\bigl(\lambda+\omega(\theta)\bigr),\qquad
\omega(\theta)=\frac{b^{\theta}}{b-1}-1-\theta .
```

ω is strictly convex with ω(0) = ω(1) = ω<sup>+</sup> := −(*b*−2)/(*b*−1), so ω(θ(*t*)) is continuous in *t*. Its minimum is ω<sup>−</sup> = 1/ln *b* − 1 − log<sub>*b*</sub>((*b*−1)/ln *b*). With κ<sub>*X*</sub>(*t*) := *X*(*t*)/(*bmt*) − λ,

```math
\kappa_\Phi=\omega(\theta)+\frac{m-1}{m},\qquad \kappa_\Psi=\omega(\theta)-\frac1m,\qquad \kappa_\Phi-\kappa_\Psi=1 .
```

**Paper proof** (summation and calculus). **Finite certificate (S5):**
* the piecewise and periodic formulas for *K* = 1…30 at five points per piece;
* κ<sub>Φ</sub>(*b*<sup>−*K*</sup>) = ω<sup>+</sup> + (*m*−1)/*m* and κ<sub>Ψ</sub>(*b*<sup>−*K*</sup>) = ω<sup>+</sup> − 1/*m* exactly, for *K* = 2…39 and *b* ∈ {4, 6, 8, 10, 16}.

**Lemma 4.2 (inversion identity).** Let *X* be any of Φ, Ψ, Φ̃ (§5), and δ = *X*(*t*) with *H* = log<sub>*b*</sub>(1/δ) and *Y* = δ/(*bmt*). Then *Y* − log<sub>*b*</sub>*Y* = *H* + log<sub>*b*</sub>(*bm*) + κ<sub>*X*</sub>(*t*). *Proof:* *Y* = λ + κ<sub>*X*</sub>, and λ = log<sub>*b*</sub>(*bmY*/δ). ∎

**Lemma 4.3 (solving).** Let *g*(*Y*) = *Y* − log<sub>*b*</sub>*Y*, which increases on [1/ln *b*, ∞). Let *Y* ≥ 1/ln *b*, *H* ≥ 1, *H* ln *b* > 1 and log<sub>*b*</sub>*H* + *C* ≥ 0.
* (a) If *g*(*Y*) ≥ *H* + *C*, then *Y* ≥ *H* + log<sub>*b*</sub>*H* + *C*.
* (b) If *g*(*Y*) ≤ *H* + *C*, then *Y* ≤ *H* + log<sub>*b*</sub>*H* + *C* + (log<sub>*b*</sub>*H* + *C*)/(*H* ln *b* − 1).

*Proof.* Let *Y*<sub>0</sub> = *H* + log<sub>*b*</sub>*H* + *C* ≥ *H* ≥ 1 > 1/ln *b*. Then *g*(*Y*<sub>0</sub>) = *H* + *C* − log<sub>*b*</sub>(*Y*<sub>0</sub>/*H*) ≤ *H* + *C*, which gives (a). For (b), let *Y*<sub>1</sub> = *Y*<sub>0</sub> + ε with ε the stated correction. Since ln(1+*x*) ≤ *x*,
*g*(*Y*<sub>1</sub>) ≥ *H* + *C* + ε − (log<sub>*b*</sub>*H* + *C* + ε)/(*H* ln *b*) = *H* + *C*. ∎

**Theorem 4.4 (sharp first-order law; resolves Q4.4).** Let *b* = 2*m* ≥ 4.
* For 0 < δ ≤ (2*m*² − 2*m* + 1)/(2*m*(2*m*−1)) we have Φ<sup>−1</sup>(δ) ≤ η(δ) ≤ Ψ<sup>−1</sup>(δ). The lower bound holds for every 0 < δ ≤ *c* = 1 − *P* (and vacuously for δ > *c* under the convention inf ∅ = +∞).
* For 0 < δ ≤ Ψ(*b*<sup>−3</sup>) = (*b* − 1 + *m*/(*b*−1))/*b*², with *H* = log<sub>*b*</sub>(1/δ):

```math
H+\log_b H+C^- \;\le\; \frac{\delta}{bm\,\eta(\delta)} \;\le\; H+\log_b H+C^+ +\frac{\log_b H+C^+}{H\ln b-1},
```

where *C*<sup>−</sup> = log<sub>*b*</sub>(*bm*) + ω<sup>−</sup> − 1/*m* > 0. For *C*<sup>+</sup> one may take *C*<sup>+</sup><sub>Φ</sub> = log<sub>*b*</sub>(*bm*) + ω<sup>+</sup> + (*m*−1)/*m*, or the smaller C̃<sup>+</sup> of Corollary 5.3. Consequently

```math
\eta(\delta)=\frac{\delta}{bm\bigl(H+\log_b H+O_b(1)\bigr)},\qquad
\lim_{\delta\downarrow0}\frac{\eta(\delta)\log_b(1/\delta)}{\delta}=\frac1{bm}=\frac1{2m^2},\qquad \eta'(0+)=0 .
```

*Proof.* The sandwich is §1 together with §3, with the closed endpoint from §2.5.
* **Lower end of the display.** *Y*(δ) := δ/(*bm*η) ≥ *Y*<sub>Ψ</sub> := δ/(*bmt*<sub>Ψ</sub>). If δ ≤ Ψ(*b*<sup>−3</sup>), then *t*<sub>Ψ</sub> ≤ *b*<sup>−3</sup>. So *S*/*t* ≥ 2 and *Y*<sub>Ψ</sub> ≥ 2 − 1/*m* > 1/ln *b*. Also δ < 1/*b*, so *H* ≥ 1 and *H* ln *b* > 1. Lemma 4.2 with κ<sub>Ψ</sub> ≥ ω<sup>−</sup> − 1/*m* and Lemma 4.3(a) give the lower bound.
* **Upper end.** *Y*(δ) ≤ *Y*<sub>Φ</sub>, and also ≤ *Y*<sub>Φ̃</sub> by Theorem 5.2. Both are ≥ *S*(*t*)/*t* ≥ 1 > 1/ln *b*. For Φ̃, Corollary 5.3 applies because *t*<sub>Φ̃</sub> ≤ η(δ) ≤ *t*<sub>Ψ</sub> ≤ *b*<sup>−3</sup> ≤ *b*<sup>−2</sup>/*m*. Lemma 4.2 with κ ≤ *C*<sup>+</sup> − log<sub>*b*</sub>(*bm*) and Lemma 4.3(b) give the upper bound.
* ***C*<sup>−</sup> > 0.** For *b* ≥ 8 it follows from *m* ln *b*/(*b*−1) > 1 and 1/ln *b* > 2/*b*. For *b* = 4 and 6, see the table.
* **Limit.** *Y* = *H* + *O*(log *H*), so the limit follows, and η(δ)/δ = 1/(*bmY*) → 0. ∎

**Evidence.** **Paper proof.** **Finite certificate (S5):** exact inverses *t*<sub>Φ</sub> and *t*<sub>Ψ</sub>, solved on the correct piece and verified by Φ(*t*<sub>Φ</sub>) = δ, for δ = 10<sup>−*e*</sup>, *e* ∈ {1, 2, 3, 6, 9, 12, 30}, *b* ∈ {4, 6, 10}. Also integer brackets of the κ values, with logs bracketed to 1/1000 by exact integer powers, consistent with the bounds above. For *b* = 4 and δ = 10<sup>−30</sup> the ratio *t*<sub>Ψ</sub>/*t*<sub>Φ</sub> is 1.0190.

**Constants.** These are closed forms, evaluated with 40-digit arithmetic and rounded outward.

| *b* | ω<sup>+</sup> | ω<sup>−</sup> | *C*<sup>−</sup> > | *C*<sup>+</sup><sub>Φ</sub> | C̃<sup>+</sup> < |
|---|---|---|---|---|---|
| 4 | −2/3 | −0.835517 | 0.164483 | 4/3 | 0.994298 |
| 6 | −4/5 | −1.014645 | 0.265169 | 1.479814 | 1.027226 |
| 8 | −6/7 | −1.102822 | 0.313845 | 1.559524 | 1.046002 |
| 10 | −8/9 | −1.157733 | 0.341237 | 1.610082 | 1.057240 |
| 16 | −14/15 | −1.248241 | 0.376759 | 1.691667 | 1.072558 |

**Remark (Lean route).** *D*<sub>min</sub> is convex in Π, since mixtures of invariant measures are invariant and the discrepancy is a supremum of absolute affine functionals. Hence η(δ)/δ is nondecreasing, and the limit needs only the sequence δ = Ψ(*b*<sup>−*k*</sup>), where everything has a closed form. The direct proof above needs only crude κ bounds, and it is the shorter route in Lean (§6).

## 5. Beyond first order: unequal slacks and unequal cells

### 5.1 The G-form identity

Let *g*<sub>*i*</sub> = *G*(*i*/*b*) for 0 ≤ *i* ≤ *b*, so *g*<sub>0</sub> = *g*<sub>*b*</sub> = 0. Then μ(*C*<sub>*b*−*i*</sub>) = 1/*b* + *g*<sub>*i*</sub> − *g*<sub>*i*−1</sub>. Since *b* is even,

```math
\Pi=2\sum_{i=1}^{b-1}(-1)^i g_i .
```

Let α = −inf *G* ≥ 0 and β = sup *G* ≥ 0, so *D* = α + β. Define **interior** slacks for 1 ≤ *i* < *b* by *s*<sub>*i*</sub> = *g*<sub>*i*</sub> + α ≥ 0 for odd *i* and *s*<sub>*i*</sub> = β − *g*<sub>*i*</sub> ≥ 0 for even *i* (never including the endpoints *i* = 0, *b*, where *g*<sub>0</sub> = *g*<sub>*b*</sub> = 0; counting endpoints would add 2β and break the budget whenever β > 0, e.g. for the invariant atom at 2/3 in base 4). Solving the two linear equations over the *m* odd and *m* − 1 even interior indices gives

```math
\beta=m\eta-\sum_{i=1}^{b-1} s_i,\qquad \alpha=\frac{\Pi}{b}-(m-1)\eta+\sum_{i=1}^{b-1} s_i,\qquad \sum_{i=1}^{b-1} s_i\le m\eta .
```

**Paper proof.** **Finite certificate (S4):** the identity on the exact fixed-point data, with *g*<sub>*i*</sub> = −*p*/*b* for odd *i* and 0 for even *i*. Since sup *G*\* = 0, the Appendix D measure therefore has every interior odd slack equal to η(μ<sub>*t*</sub>) = *D*(μ<sub>*t*</sub>) − *p*/*b* < *t* (§3) and every interior even slack equal to 0. This is the equal split.

### 5.2 A sharper lower bound

For odd 1 ≤ *j* < *b*, φ<sub>*j*</sub>(*u*) = *G*((*j*+*u*)/*b*) − *g*<sub>*j*</sub> + *u*/*b* ≥ *u*/*b* − *s*<sub>*j*</sub>, and φ<sub>*j*</sub> ≥ 0. With φ<sub>0</sub>(*u*) = *M*(*u*/*b*), (F2) gives *M*(*u*) ≥ Σ<sub>*j* odd</sub>(*u*/*b* − *s*<sub>*j*</sub>)<sub>+</sub> + *M*(*u*/*b*). This chain is per branch, whereas Phase 64 aggregates the branches. Iterating from 1/*b* gives *M*(1/*b*) = *c*/*b* − Σ<sub>*j* odd</sub>*S*(*s*<sub>*j*</sub>) + ε with ε ≥ 0, where *S*(0) = 0. Comparing with the exact value *M*(1/*b*) = 1/*b* + *g*<sub>1</sub> = (1 − Π)/*b* + (*m*−1)η − Σ<sub>1≤*i*<*b*, *i*≠1</sub>*s*<sub>*i*</sub> yields the **exact identity** (with all sums over interior indices 1 ≤ *i*, *j* < *b*)

```math
\delta=R(s)-b\varepsilon,\qquad R(s)=b(m-1)\eta+b\sum_{\substack{1\le j<b\\ j\ \mathrm{odd}}}S(s_j)-b\sum_{\substack{1\le i<b\\ i\ne 1}}s_i .
```

**Theorem 5.2 (G-form bound).** For every invariant μ with Π = *P* + δ, δ > 0, we have δ ≤ Φ̃(η), where

```math
\tilde\Phi(\eta)=b(m-1)\eta+b\max\bigl\{S(x)+(m-1)\bigl(S(y)-y\bigr):\ x,y\ge0,\ x+(m-1)y=m\eta\bigr\}.
```

Equivalently, with *w* = *bm*η/(*b* + *m* − 1),

```math
\tilde\Phi(\eta)=b(m-1)\eta+(b+m-1)S(w)\qquad(\eta\ge 0).
```

Moreover Ψ(η) < *bmS*(η) ≤ Φ̃(η) < Φ(η) for η > 0. Φ̃ is continuous, strictly increasing and unbounded on [0, ∞), and Φ̃(*b*<sup>−*K*</sup>) = *bmS*(*b*<sup>−*K*</sup>) for *K* ≥ 2.

*Proof.* δ ≤ *R*(*s*) for the true interior slack vector *s* = (*s*<sub>1</sub>, …, *s*<sub>*b*−1</sub>) of μ, so it suffices to maximize *R* over {*s*<sub>*i*</sub> ≥ 0 for 1 ≤ *i* < *b*, Σ<sub>*i*=1</sub><sup>*b*−1</sup> *s*<sub>*i*</sub> ≤ *m*η}.
1. Interior even slacks only lower *R*, so set them to 0.
2. *s*<sub>1</sub> enters only through *S*(*s*<sub>1</sub>), which is nondecreasing, so the budget is saturated.
3. For fixed *s*<sub>1</sub> = *x*, the concave sum Σ<sub>3≤*j*<*b* odd</sub>(*S*(*s*<sub>*j*</sub>) − *s*<sub>*j*</sub>) is maximized at equal shares *y*, giving the variational formula for Φ̃(η).

*Exact closed form, continuity and strict increase.* Reindexing the series for *S* gives *S*(*y*) − *y* = *S*(*by*)/*b* − (*y* − *b*<sup>−2</sup>)<sub>+</sub> for all *y* ≥ 0. Hence for *x*, *y* ≥ 0 with *x* + (*m*−1)*y* = *m*η, weighted Jensen for the concave *S* (weights 1 and (*m*−1)/*b*, total weight (*b*+*m*−1)/*b*, weighted argument sum *x* + (*m*−1)*y* = *m*η) gives

```math
S(x)+(m-1)\bigl(S(y)-y\bigr)=S(x)+\frac{m-1}{b}S(by)-(m-1)(y-b^{-2})_+\le\frac{b+m-1}{b}S(w),
```

where *w* = *bm*η/(*b*+*m*−1). Equality is attained for every η ≥ 0: if *w* ≤ 1/*b*, choose *x* = *w*, *y* = *w*/*b* ≤ *b*<sup>−2</sup>; if *w* > 1/*b*, choose *y* = *b*<sup>−2</sup> and *x* = *m*η − (*m*−1)*b*<sup>−2</sup> > *w* > *b*<sup>−1</sup> > *b*<sup>−2</sup>, so both *x* and *by* = *b*<sup>−1</sup> lie on the plateau of *S*. Multiplying by *b* and adding *b*(*m*−1)η proves Φ̃(η) = *b*(*m*−1)η + (*b*+*m*−1)*S*(*w*). Since *S* is continuous and nondecreasing on [0, ∞) and *b*(*m*−1) > 0, Φ̃ is continuous, strictly increasing (with slope ≥ *b*(*m*−1) > 0), and unbounded on [0, ∞).

The equal split *x* = *y* = η gives Φ̃ ≥ *bmS*(η). For η > 0, *w* > η and *S*(*s*)/*s* is strictly decreasing in *s* > 0 (terms with *b*<sup>−*n*−1</sup> < *w* are strictly smaller at *w* than at η), so (*b*+*m*−1)*S*(*w*) < *bmS*(η), giving Φ̃(η) < Φ(η).

Write *J*(*y*) for the maximized function. At η = *b*<sup>−*K*</sup> (*K* ≥ 2) the one-sided slopes of *J* at *y* = η are (*m*−1)[(*K*−1) − 1 − (*K*−2)] = 0 on the left and (*m*−1)[(*K*−2) − 1 − (*K*−1)] < 0 on the right, so the equal split is optimal (equivalently *S* is affine on [η, *b*η]). ∎

**Corollary 5.3 (improved upper bracket).** For 0 < η ≤ *b*<sup>−2</sup>/*m*, we have κ<sub>Φ̃</sub>(η) ≤ κ̃<sup>+</sup> := ω<sup>+</sup> − 1/*m* + log<sub>*b*</sub>(3 − 1/*m*). Hence Theorem 4.4 holds with C̃<sup>+</sup> = log<sub>*b*</sub>(*bm*) + κ̃<sup>+</sup>, which is strictly smaller than *C*<sup>+</sup><sub>Φ</sub> because 3 − 1/*m* < *b*.

*Proof.* For 0 < η ≤ *b*<sup>−2</sup>/*m*, *w* = *bm*η/(*b*+*m*−1) ≤ *b*<sup>−1</sup>/(*b*+*m*−1) < *b*<sup>−2</sup>. Applying Lemma 4.1 to *S*(*w*) in Φ̃(η) = *b*(*m*−1)η + (*b*+*m*−1)*S*(*w*) with (*b*+*m*−1)*w* = *bm*η and log<sub>*b*</sub>(1/*w*) = log<sub>*b*</sub>(1/η) − 1 + log<sub>*b*</sub>(3 − 1/*m*) yields the exact identity

```math
\kappa_{\tilde\Phi}(\eta)=\omega\bigl(\{\log_b(1/w)\}\bigr)-\frac{1}{m}+\log_b\Bigl(3-\frac{1}{m}\Bigr)\le\omega^+-\frac{1}{m}+\log_b\Bigl(3-\frac{1}{m}\Bigr)=\tilde\kappa^+ .
```

Equivalently, using the smooth majorant *S*(*s*) ≤ *s*(log<sub>*b*</sub>(1/*s*) + ω<sup>+</sup>) in the variational formula keeps the constant term *m*ηω<sup>+</sup> and maximizes *x* log<sub>*b*</sub>(1/*x*) + (*m*−1)*y*(log<sub>*b*</sub>(1/*y*) − 1) at *x* = *by*, (3*m*−1)*y* = *m*η, giving total maximized value *m*η(log<sub>*b*</sub>(1/η) + ω<sup>+</sup> + log<sub>*b*</sub>(3 − 1/*m*) − 1) and the same upper bound on κ<sub>Φ̃</sub>. ∎

For *b* = 4 the combined second-order bracket is

```math
0.164483 \;<\; C(\delta):=\frac{\delta}{8\,\eta(\delta)}-H-\log_4H \;\le\; 0.994298+\frac{\log_4H+0.994298}{H\ln4-1}\qquad(0<\delta\le 11/48).
```

**Evidence.** **Paper proof** for Theorem 5.2 and Corollary 5.3. **Finite certificate (S6):** exact evaluation of Φ̃ by enumerating the breakpoints of the concave *J* (each maximizer certified by its one-sided slopes) and exact match with the closed form *b*(*m*−1)η + (*b*+*m*−1)*S*(*bm*η/(*b*+*m*−1)) in all **48/48** cases. Checked: Ψ < *bmS* ≤ Φ̃ < Φ for *b* ∈ {4, 6, 10}, η = σ*b*<sup>−*K*</sup>, *K* ∈ {4, 6, 8, 12} and σ ∈ {1, 3/4, 1/2, 3/10}, together with Φ̃ = *bmS* at σ = 1.
* At η = *b*<sup>−*K*</sup>, κ<sub>Φ̃</sub> = ω<sup>+</sup>: −2/3, −4/5 and −8/9 for *b* = 4, 6, 10. Φ̃ closes the fraction (*m*−1)/*m* of the gap Φ − Ψ: 1/2, 2/3 and 4/5.
* Away from *b*-adic points the optimizer is unequal. For example, at η = (3/4)·4<sup>−8</sup> the optimum is *s*<sub>1</sub> = (5/3)η, *s*<sub>3</sub> = (1/3)η.

### 5.3 A further refinement: non-tightness when *s*<sub>1</sub> > 0 and ρ > 0 (Paper proof; numbers are exploration)

Let *f̃*(*u*) = Σ<sub>*n*≥1</sub>Σ<sub>*j* odd</sub>(*ub*<sup>−*n*</sup> − *s*<sub>*j*</sub>)<sub>+</sub>. This is convex and *M* ≥ *f̃*. Let ρ = Σ<sub>*j* odd</sub>Σ<sub>*n*: *b*<sup>−*n*−1</sup>>*s*<sub>*j*</sub></sub> *b*<sup>−*n*−1</sup>. Then φ<sub>1</sub>(*w*) ≥ *f̃*((1+*w*)/*b*) − *M*(1/*b*) ≥ *w*ρ − ε. Feeding the better branch-1 bound back into the chain gives ε ≥ Λ<sub>*s*</sub>(ε), where Λ<sub>*s*</sub>(ε) = Σ<sub>*n*≥1</sub>(*b*<sup>−*n*</sup>ρ − ε − (*b*<sup>−*n*−1</sup> − *s*<sub>1</sub>)<sub>+</sub>)<sub>+</sub> is nonincreasing. Hence ε ≥ ε\*(*s*), the fixed point, and

```math
\delta\le R(s)-b\,\varepsilon^*(s).
```

If *s*<sub>1</sub> > 0 and ρ > 0, then ε\* > 0, so the chain of Theorem 5.2 is not tight; the hypothesis ρ > 0 cannot be dropped (the invariant atom at 0 has *s*<sub>*j*</sub> ≥ 1/*b* > *b*<sup>−2</sup> for all odd *j*, giving ρ = ε = 0). For the Appendix D measure μ<sub>*t*</sub>, the **actual** interior slacks form the equal split with value η(μ<sub>*t*</sub>) = *D*(μ<sub>*t*</sub>) − *p*/*b* < *t* (§3), so *R* = *bmS*(η(μ<sub>*t*</sub>)) and δ = *bmS*(η(μ<sub>*t*</sub>)) − *b*ε. Separately, in the **nominal** calculation using the allowed bound *d* = *p*/*b* + *t* (nominal slack *t*), the nominal chain defect at *r* is *M*\*(1/*b*) − *f*(*r*) = *t* (checked in S4), which recovers δ = *bmS*(*t*) − *bt* = Ψ(*t*). **Paper proof** for the inequality. A floating-point exploration over budget-saturated slack vectors suggests the bound reaches κ ≈ −0.79 to −0.83 for *b* = 4. That exploration did not maximize over all *s*, so it is **not a bound and no claim is made**.

### 5.4 What unequal cell masses do

The interior slack vector translates into cell masses: *x*<sub>*b*−1</sub> = 1/*b* − α + *s*<sub>1</sub>, *x*<sub>*b*−2</sub> = 1/*b* + β + α − *s*<sub>1</sub> − *s*<sub>2</sub>, and so on. Unequal odd slacks therefore mean unequal cells within a parity class.
* **Lower side.** The optimizer of Φ̃ is unequal away from *b*-adic η.
* **Upper side.** The Appendix D measure μ<sub>*t*</sub> has equal masses within each parity class. All three certificates below break that symmetry and strictly beat the **nominal** upper bound *t* = Ψ<sup>−1</sup>(δ) on excess *D* − Π/4 (and nominal discrepancy *d* = Π/4 + *t*). Against the **actual** Appendix D measure μ<sub>*t*</sub> at the exact matching *t* = Ψ<sup>−1</sup>(δ), certificates **A** and **C** strictly beat μ<sub>*t*</sub>, whereas certificate **B** has strictly larger discrepancy than μ<sub>*t*</sub>.

So unequal cell masses can strictly beat both the nominal bound and the actual equal-cell Appendix D measure at finite δ (as in A and C), though beating the nominal bound Ψ<sup>−1</sup>(δ) alone does not guarantee beating μ<sub>*t*</sub> (as B demonstrates).

### 5.5 Exact Markov certificates (b = 4)

Integer counts *c*(*w*) > 0 on words *w* of length *K* satisfy exact Kirchhoff balance, so *c*/*C* is shift-stationary. The order-(*K*−1) Markov chain with transitions *c*(*w*′*a*)/out(*w*′) is then shift-invariant. The top state's self-loop has probability < 1, so no mass sits on sequences ending in (*b*−1)<sup>∞</sup>. Hence the base-*b* map is injective almost everywhere and conjugates the shift to *T*, giving a *T*-invariant Borel probability on [0, 1).

Π is exact. *D* is bounded above by (F1) at depth 9: cylinder masses are scaled by 2<sup>256</sup> with floor and ceiling, and *G* is enclosed on each grid cell by monotonicity. The script checks Ψ(η<sub>up</sub>) < δ and *D*<sub>up</sub> < Π/4 + Ψ<sup>−1</sup>(δ) exactly, proving that all three certificates strictly beat the **nominal** upper bound *t* = Ψ<sup>−1</sup>(δ) on excess *D* − Π/4 (and nominal discrepancy *d* = Π/4 + Ψ<sup>−1</sup>(δ)). As consistency checks it also verifies Φ(η<sub>up</sub>) ≥ δ and Φ̃(η<sub>up</sub>) ≥ δ. In the table below, the decimal bounds in `η ≤` and `η_up/Ψ^{-1} ≤` are outward (upward-rounded) upper bounds, while the decimal values of Ψ<sup>−1</sup>(δ) and Φ<sup>−1</sup>(δ) are downward-truncated approximations to 9 places.

| Cert. | *K* | support | δ (exact) | η ≤ | Ψ<sup>−1</sup>(δ) (trunc.) | Φ<sup>−1</sup>(δ) (trunc.) | η<sub>up</sub>/Ψ<sup>−1</sup> ≤ | cell masses, digits 0–3 |
|---|---|---|---|---|---|---|---|---|
| A | 6 | 334 | 143165577/715827889 ≈ 0.2000 | 0.011513435 | ≈ 0.013194444 | ≈ 0.007916666 | 0.872598 | 0.3889, 0.1111, 0.3778, 0.1222 |
| B | 6 | 262 | 322122551/3221225499 ≈ 0.1000 | 0.004575297 | ≈ 0.004861111 | ≈ 0.003199404 | 0.941204 | 0.3615, 0.1385, 0.3551, 0.1449 |
| C | 7 | 721 | 644245088/12884902095 ≈ 0.0500 | 0.001816661 | ≈ 0.001979166 | ≈ 0.001413690 | 0.917892 | 0.3466, 0.1534, 0.3451, 0.1549 |

**Exact comparison against the actual Appendix D measure μ<sub>*t*</sub> at matching exact *t* = Ψ<sup>−1</sup>(δ) (Finite certificate, S7).** Because *D*(μ<sub>*t*</sub>) < *d* strictly (§3), beating the nominal bound Ψ<sup>−1</sup>(δ) does not decide whether a certificate beats the actual measure μ<sub>*t*</sub> at the same parity. Evaluating μ<sub>*t*</sub> directly at each exact *t* = Ψ<sup>−1</sup>(δ) separates the three cases:

* **A wins against μ<sub>*t*</sub>** (*t*<sub>A</sub> = 2720145959/206158432032): at the exact 4-adic witness *u* = 49/64,
  ```math
  u - M_A(u) = \frac{238943348753}{1649267456256} \approx 0.144878471 \;>\; 0.144846768 \;\ge\; D_A^{\mathrm{upper}} \;\ge\; D_A .
  ```
  Since *G*<sub>A</sub>(0) = 0, *D*(μ<sub>*t*<sub>A</sub></sub>) ≥ *u* − *M*<sub>A</sub>(*u*) > *D*<sub>A</sub> (`S7: A_beats_actual_mu_t`).
* **C wins against μ<sub>*t*</sub>** (*t*<sub>C</sub> = 5440291817/2748779113600): at the exact 4-adic witness *u* = 193/256,
  ```math
  u - M_C(u) = \frac{10749157947263}{109951164544000} \approx 0.097763020 \;>\; 0.097649994 \;\ge\; D_C^{\mathrm{upper}} \;\ge\; D_C .
  ```
  Thus *D*(μ<sub>*t*<sub>C</sub></sub>) ≥ *u* − *M*<sub>C</sub>(*u*) > *D*<sub>C</sub> (`S7: C_beats_actual_mu_t`).
* **B loses to μ<sub>*t*</sub>** (*t*<sub>B</sub> = 501079525/103079215968): at mesh *N* = 4<sup>8</sup> = 65536, certificate B assigns [41/*N*, 12705/*N*) exact mass 1314788485/4294967332 (the full positive mass of 6-digit words 2 through 794, since the only positive 2-digit continuations of word 2 are 9, 10, 14 and of word 794 is 0). Subtracting its length 12664/65536 gives the exact lower bound *D*<sub>B</sub> ≥ 992953495641/8796093095936 ≈ 0.112885741. For the Appendix D measure μ<sub>*t*<sub>B</sub></sub> (whose low graph simplifies to *A*(*z*) = 4(*z* − 6*t*<sub>B</sub>)<sub>+</sub>/5 on [0, *z*<sub>0</sub>]), the exact 8-step recursion attains max<sub>0≤*i*≤*N*</sub>(*i*/*N* − *M*<sub>B</sub>(*i*/*N*)) = 23822537409739/211106234302464 at *i* = 50193 (and symmetrically at *i* = 17425). Since sup *G*\* = 0 and *M*\* is nondecreasing, adding one mesh step 1/*N* gives *D*(μ<sub>*t*<sub>B</sub></sub>) ≤ 11912879317619/105553117151232 ≈ 0.112861464. Hence
  ```math
  D_B - D(\mu_{t_B}) \;\ge\; \frac{2562630073}{105553117151232} \;>\; 0
  ```
  (`S7: B_loses_to_actual_mu_t`). At the exact same parity, μ<sub>*t*<sub>B</sub></sub> strictly beats B.

The Appendix D cell masses would be (1 ± *p*)/4. For A these are ≈ 0.3833 and ≈ 0.1167. In every certificate the extreme digits 0 and 3 are heavier than 2 and 1. This matches the slack structure of §5.4.

**Evidence. Finite certificate (S7).** The integer data are embedded in the script, and S7 checks both comparisons (against the nominal Ψ<sup>−1</sup> bound and against the actual μ<sub>*t*</sub>) and all exact rational bounds used to prove them (checking attainment at *i* = 50193 and summing the depth-8 mass directly; the symmetric second maximizer *i* = 17425 and the 6-digit word-continuation breakdown in the prose above are separately verified consequences).

**Provenance (not evidence).** The flows came from rounding a floating-point LP optimum to multiples of 2<sup>−32</sup>. Exact balance was restored by routing along cycles: 35, 39 and 65 units for A, B, C.

**Orientation (not certificate).** Evaluating the logarithms at 30 digits from the certified rationals gives *C*(δ) ≥ 0.902, 0.705 and 0.723 at δ ≈ 0.2, 0.1 and 0.05, rounded down. Ψ<sup>−1</sup> alone gives *C*(δ) ≥ about 0.626, 0.544 and 0.441. These are finite-δ values, not the asymptotic constant.

### 5.6 Exploration only (floating point, not evidence)

The minimum depth-*K* *b*-adic grid discrepancy **minus *p*/*b*** over shift-invariant *K*-word distributions with parity *p* is a relaxation, and it would be a lower bound for η = *D* − *p*/*b* if certified by an exact dual (raw grid discrepancy bounds *D*, not η). No dual was certified. For *b* = 4 and *K* = 7, the LP values (grid discrepancy minus *p*/4) and the order-6 Markov extensions of the LP optima are as follows.

| δ | Φ<sup>−1</sup> | LP (grid *D* − *p*/4) | Markov extension | Ψ<sup>−1</sup> |
|---|---|---|---|---|
| 0.05 | 0.001414 | 0.001698 | 0.001817 | 0.001979 |
| 0.10 | 0.003199 | 0.004198 | 0.004298 | 0.004861 |
| 0.02 | 0.000483 | 0.000569 | 0.000687 | 0.000621 |

At δ = 0.02 the extension does **not** beat Ψ<sup>−1</sup>. Deeper words appear necessary as δ decreases, consistent with the scale *t* of the construction. In κ-units the LP values sit near −0.92 to −1.0, closer to the Ψ side (−1.27 to −1.33) than to the Φ̃ side. This suggests the lower bound is the weaker half of the bracket, but it is not evidence.

### 5.7 What remains open (and compactness attainment)

* **The exact second-order term.** Both inverse functions carry a log-periodic term ω(θ). The certified bracket [*C*<sup>−</sup>, C̃<sup>+</sup>] has width about 0.83 for *b* = 4. That is wider than the oscillation amplitude ω<sup>+</sup> − ω<sup>−</sup> ≈ 0.169. So neither the existence nor the absence of an oscillatory second-order term for η itself is established.
* **Strictness vs. second-order improvement over Ψ<sup>−1</sup>.** Strict inequality η(δ) < Ψ<sup>−1</sup>(δ) holds throughout 0 < δ ≤ *c* − *r* (Paper proof in §3, attributed to `R1-W-SharpParity-Astra` and independently verified), with A and C also strictly beating the actual measure μ<sub>*t*</sub> at finite δ. Whether η(δ) improves on Ψ<sup>−1</sup>(δ) at second order (beyond the Θ<sub>*b*</sub>(*t* log<sub>*b*</sub>(1/*t*)) shift in κ-units of μ<sub>*t*</sub>) remains **Open**.
* **Existence of a minimizer by compactness (Paper proof; attributed to `R1-W-SharpParity-Astra`, independently verified).** For every prescribed *p* > 0, mere existence of an invariant minimizer attaining *D*<sub>min</sub>(*p*) follows by compactness. Take an optimizing sequence on [0, 1) pushed to the full shift Σ<sub>*b*</sub> and pass to a diagonal limit μ̃ of all cylinder probabilities. Consistency gives a shift-invariant probability μ̃ on Σ<sub>*b*</sub> with parity *p* and supremum of grid discrepancies ≤ *D*<sub>min</sub>(*p*) (each grid interval uses finitely many clopen cylinders). By shift-invariance, all μ̃-mass on eventually-all-(*b*−1) sequences sits at the constant sequence (*b*−1)<sup>∞</sup> with some mass *q* ≥ 0. Coding modulo 1 sends (*b*−1)<sup>∞</sup> to 0 and yields a *T*<sub>*b*</sub>-invariant probability ν on [0, 1) with parity *p* + 2*q*. At every interior *b*-adic endpoint the forward prefix error *e*<sub>ν</sub>(*x*) = ν([0, *x*)) − *x* increases by *q*; before the move the interior errors have limit −*q* approaching 1 from below, so the new endpoint error 0 lies within the shifted oscillation, giving grid discrepancy of ν at most *D*<sub>min</sub>(*p*). Approximating arbitrary endpoints from below by *b*-adic points recovers *D*(ν) ≤ *D*<sub>min</sub>(*p*) (including at atoms, since ν([0, *x*)) is left-continuous). If *q* > 0, mixing ν with Lebesgue measure in proportion *p*/(*p* + 2*q*) produces parity *p* with discrepancy strictly below *D*<sub>min</sub>(*p*) (since *D*<sub>min</sub>(*p*) ≥ *p*/*b* > 0), a contradiction. Hence *q* = 0 and ν attains the minimum.
* **The finite-δ optimum value and structure, ergodicity and uniqueness.** All **Open** (the compactness argument establishes existence only).

### 5.8 Separation from the Markov conjecture

The Phase 64 §5 conjecture concerns *one-step* Markov measures attaining the equality *D* = Π/*b* at or below the threshold. Its suggested ceiling is Π<sub>Markov</sub>(4) ∈ [0.30, 0.31] < *P*(4) = 1/3.

Everything in §§1–5 concerns general invariant measures above the threshold, where *D* > Π/*b* necessarily. The certificates of §5.5 are Markov of order 5 and 6 at Π > *P*. They neither support nor refute the one-step conjecture, and the Appendix D measures are not used as Markov examples. The conjecture's status is unchanged: **Open**.

## 6. Lean 4 blueprint for Wave III (assessment only; nothing below is kernel-verified)

Create a new file, `NormalityChecker/Phase65SharpParity.lean`, importing `Phase64ParityThreshold`.

**Stage A (lower bound and asymptotics, about 500–800 lines; feasible in Wave III).** Require `b > 1`, `t ≥ 0`, and `m ≥ 2` (for `b = 2m ≥ 4` in the sharp result).

* **L1 `Sb`.** Define `Sb b t := ∑' n : ℕ, min (((b : ℝ) ^ (n + 2))⁻¹) t` on `t ≥ 0` (matching the natural reciprocal powers of the Phase 64 finite theorem; negative `t` makes the series nonsummable), with summability. Prove `Sb_eq_partial`: if `((b : ℝ) ^ (N + 2))⁻¹ ≤ t`, then `Sb b t` equals the Phase 64 finite expression with `Finset.Icc 1 N` plus `1 / (b ^ (N + 1) * (b - 1))`. Use `sum_add_tsum_nat_add` and `tsum_geometric_of_lt_one`.
* **L2 `excess_pos_and_lower`.** From `beyond_threshold_excess_lower`, derive `0 < δ → 0 < η ∧ δ ≤ Phi b m η`.
  * Handle the case `η ≤ 0` via the finite theorem alone (without invoking `Sb` on negative arguments), taking `N → ∞` via `tendsto_pow_atTop_nhds_zero_of_lt_one` and `le_of_tendsto'`.
  * Handle the case `η > 0` by picking `N` with `((b : ℝ) ^ (N + 2))⁻¹ ≤ η` using `exists_pow_lt_of_lt_one`, then applying L1.
* **L3 `Phi_strictMono`.** Avoid inverses for pointwise bounds: `eta_lower : Phi b m t < δ → t < η` follows from L2 and monotonicity (noting that on taking the infimum over admissible μ this becomes a weak inequality `t ≤ η(δ)`). Use the same form for Φ̃ if Corollary 5.3 is wanted.
* **L4 `Sb_bounds`.** For `0 < t ≤ b^(-2)`: `(logb b (1/t) - 2) * t ≤ Sb b t ≤ (logb b (1/t) + 1) * t`. Also the closed form `Sb b (b^(-k)) = (k - 1) * b^(-k) + b^(-k) / (b - 1)` requiring `k ≥ 1`. Crude κ bounds suffice for the limit; Lemma 4.3 needs none of the ω calculus.
* **L9a `sharp_lower_asymptotic`.** For every ε > 0 there is δ₀ > 0 such that every invariant μ with Π = P + δ and 0 < δ < δ₀ satisfies `D - p/b ≥ (1 - ε) * δ / (b * m * logb b (1 / δ))`. This is pure real analysis from L2–L4 (giving only the lower asymptotic).

**Stage B (the Appendix D measure, about 2,000–3,000 lines; a later phase unless staffed).**

* **L5 construction algebra.** Define *f* by a finite sum over `Finset.Icc 1 Nt`. Generalize Part B `capA`/`capO`/`capE` to the *t*-dependent knots. Define *A* on [0, *z*<sub>0</sub>] either by the explicit knot list (*f*(*b*<sup>*i*</sup>*t*), *bf*(*b*<sup>*i*−1</sup>*t*)) — including *r* as the final knot even when off the power grid {*b*<sup>*k*</sup>*t*} — or via `StrictMonoOn.orderIso` with *f*<sup>−1</sup> restricted to [*bt*, *r*] (where *f* is strictly increasing); handle the singleton closed endpoint *t* = *r*² (where [*bt*, *r*] = {*r*} and *z*<sub>0</sub> = 0) separately. Then prove the windows W1–W6 abstractly from the slope facts of §2.1–2.3, mirroring `d2_window_A/O/E`.
* **L6 Banach.** Take the subtype of `C(Icc 0 1, ℝ)` cut out by monotonicity, endpoints and the cone; supply both the nonempty instance (via `id`) and closedness/completeness of the subtype for `ContractingWith.fixedPoint`. Define the branch index by `j = min (Nat.floor (b * v)) (b - 1)` and local coordinate `u = b * v - j` so that `v = 1` is handled cleanly, with gluing as in `d2_gluing`. Obtain `ContractingWith (2/b)` from `LipschitzWith` of min/max compositions, then take `ContractingWith.fixedPoint`.
* **L7 measure.** Extend `F x = 1 - M*(1 - x)` constantly by 0 on (−∞, 0] and 1 on [1, ∞) to a continuous `StieltjesFunction` on ℝ, and use `StieltjesFunction.measure_Ico` together with continuity (since `measure_Ico` involves left limits) to recover `μ*(Ico a c) = F c - F a`. Work in the ambient space ℝ (matching `Phase64ParityThreshold.lean`), where the unrestricted preimage `Tb⁻¹ [1 - u, 1)` at `u = 1` would be all of ℝ; instead prove the supported restriction
  ```math
  [0, 1) \cap T_b^{-1}[1 - u, 1) = \bigsqcup_{0 \le k < b} \mathrm{seg}(b, k, u),
  ```
  upgrading `seg_subset_preimage` on `[0, 1)`. Show both `μ*` and `μ*.map (Tb b)` are supported on `[0, 1)`, verify the tail identity from the fixed-point equation and sum identity, and deduce `μ*.map (Tb b) = μ*` on ℝ via `MeasureTheory.Measure.ext_of_Ici` (using all half-lines `Ici s`, since `{Ico s 1}` alone cannot separate points above 1; or equivalently work on the subtype `[0, 1)`).
* **L8 parity and discrepancy.** Prove `parityContrast b μ* = p` from the cell masses, and `HasDiscrepancyBound μ* (p/b + t)` from `G ∈ [-d, 0]` and `μ*(Ico s t) = M*(1 - s) - M*(1 - t)`.
* **L9b `sharp_parity_law`.** Combine L9a with L5–L8 and the upper asymptotic of Ψ⁻¹ from L4.

**Exact missing implication if only Stage A is formalized.** For every even `b = 2m ≥ 4` and `0 < t ≤ b^(-2)`:

```text
∃ μ : Measure ℝ, IsFiniteMeasure μ ∧ MeasurePreserving (Tb b) μ μ ∧ μ (Ico 0 1) = 1 ∧
  parityContrast b μ = P + Psi b m t ∧ HasDiscrepancyBound μ ((P + Psi b m t) / b + t)
```

This is the Appendix D upper construction (§§2–3). With it, L9b is real analysis only. The G-form identity of §5.1 and Theorem 5.2 would be a further roughly 300 lines on top of Stage A: rather than applying `tail_chain_finite` separately per branch (which would count *M*(*r*) *m* times), generalize `tail_chain_finite`'s forcing term to a function of *u* (summing (*u*/*b* − *s*<sub>*j*</sub>)<sub>+</sub> over odd *j*) and telescope the sum of positive parts **once**.

## 7. Reproduction and receipts

```sh
python -I -B    scripts/phase65_w1_w_sharp_parity_opus.py
python -I -B -O scripts/phase65_w1_w_sharp_parity_opus.py
```

The script uses stdlib `int` and `fractions.Fraction` only. An embedded AST self-audit runs first. It rejects float and complex literals and constructors (`float`, `complex`, `round`, `pow`, `math`, `decimal`, …), float-bearing attributes, `ast.Div`, `assert`, negative literal exponents, imports other than `ast`/`sys`/`bisect`/`fractions`/`itertools`, and CR bytes in the source. No `assert` is used, so `-O` removes nothing. Output is written as LF bytes.

| Run | Exit | stderr | stdout bytes | stdout SHA-256 |
|---|---|---|---|---|
| Windows 11, Python 3.13.13, `-I -B` (post-repair) | 0 | empty | 13,629 (124 LF / 0 CR) | `5eb570e275cf871605717aabaf28cc6b23e8767151ec3c049c8120271c0bd06b` |
| Windows 11, Python 3.13.13, `-I -B -O` (post-repair) | 0 | empty | 13,629 (124 LF / 0 CR) | identical |
| Hail (Linux 7.0), Python 3.14.4, `-I -B` / `-O` (pre-repair, **superseded**) | 0 | empty | 12,789 | `8bcd253ba773be6b4cde70b52a5fa0c3759ec44a32906b30c267a3e5070de020` (pre-repair script `7d17fcf39ec83365c41e1b1c426b50663e7be6adfff067935da067d1b2734d52`; superseded by the post-repair verification above; no files were written to Hail during this repair pass) |

* Post-repair script SHA-256 (LF only, 1,349 lines, 66,511 bytes, zero CR bytes, no BOM): `e8f63638c78994ce2c00ec0a457485626f1b14c3d3e92f6b75d2d6662a60738a`
* Independent AST scan on post-repair script: **13,406 nodes**, 0 float literals, 0 complex literals, 0 float/complex names or attributes, 0 `ast.Div`, 0 `ast.Assert`, 0 CR bytes.
* Post-repair runtime on Windows 11: ~29.3 s (`-I -B`) and ~31.8 s (`-I -B -O`), including the exact 8-step recursion at mesh *N* = 65536 for certificate B.
* There are 11 check families and **434,850 exact checks**: `S0` 18,294 · `S1` 69,115 · `S2` 696 · `S3` 22,221 · `S4` 227,077 · `S5` 9,273 · `S6` 211 · `S7` 2,465 · `C` 5,378 · `W` 80,046 · `TYPE` 74.

Section map:
* S0: AST audit.
* S1: Appendix E3 replay, 285 / 2660 / 16471.
* S2: 63 open-range hostile pairs checked for W1–W6 by three distinct point-selection methods sharing `Construction.windows` (2,391 strip visits, 1,250 arrangement points, 5,189 *u*-knot/cut probes), plus strip and arrangement checks at the closed endpoint for *b* = 4, 6, 10.
* S3: exact iterates (with sampled operator tail identity against the previous iterate).
* S4: exact *b*-adic fixed-point values (full-grid cone/monotonicity/discrepancy scan; iterate comparisons at stride `max(1, N // 4096)`).
* S5: *S*, Φ, Ψ, the saturation identity, exact inverses and κ brackets.
* S6: Φ̃ (variational optimizer and exact closed form in 48/48 cases).
* S7: certificates A, B, C (nominal Ψ<sup>−1</sup> bound comparison and exact comparison against the actual Appendix D measure μ<sub>*t*</sub>).

Families `C` and `W` are the construction and window checks shared by S2–S4 and S7.

## 8. Evidence discipline and non-claims

* **Kernel-verified:** only the pre-existing Phase 64 finite-*N* inequality `beyond_threshold_excess_lower`, which is Steps 1–3 of Theorem 1. Nothing new is kernel-verified. The Phase 64 Part B algebra concerns the threshold and linear-frontier constructions, not the Appendix D construction of this phase.
* **Paper proofs (this note):**
  * Theorem 1, Steps 4–5;
  * the Appendix D re-derivation of §§2–3, including the closed endpoint and the vertex-completeness argument;
  * strictness *D*(μ<sub>*t*</sub>) < *d* for every 0 < *t* ≤ *r*² and exact rate *d* − *D*(μ<sub>*t*</sub>) = Θ<sub>*b*</sub>(*t*²) (§3; argument from `R1-W-SharpParity-Astra`, independently verified);
  * Lemmas 4.1–4.3 and Theorem 4.4;
  * the interior-index identity of §5.1, Theorem 5.2 (including the exact closed form for Φ̃) and Corollary 5.3;
  * the inequality of §5.3 (non-tightness when *s*<sub>1</sub> > 0 and ρ > 0);
  * compactness attainment of *D*<sub>min</sub>(*p*) for *p* > 0 (§5.7; argument from `R1-W-SharpParity-Astra`, independently verified).
* **Finite certificates:** every script section S0–S7. In particular *D*(μ<sub>*t*</sub>) < *d* at three parameter pairs, the 48/48 closed-form checks for Φ̃, and certificates A, B, C (all three beating the nominal Ψ<sup>−1</sup>(δ) bound; A and C beating the actual μ<sub>*t*</sub>; B losing to the actual μ<sub>*t*</sub>).
* **Exploration (not evidence):** the LP relaxations, the floating-point cone-refinement values, the certificate-generation step and the orientation values of *C*(δ).
* **Open:**
  * the exact second-order constant and any oscillation of η;
  * whether η(δ) improves on Ψ<sup>−1</sup>(δ) at second order;
  * the value and structure of finite-δ minimizers (existence follows by compactness, §5.7);
  * the binary case *b* = 2, for which no claim is made;
  * the one-step Markov ceiling;
  * ergodicity and uniqueness of extremal measures.
* Nothing here concerns a classical constant. **No benchmark status changes.** No claim of historical priority is made.
* Cross-provider AI review (including both this note and `R1-W-SharpParity-Astra`) is internal review and **not** independent human peer review.

## 9. Repair ledger (`W1-W-Repair-Neon`, closing `R1-W-SharpParity-Astra`)

Every finding in [`r1-w-sharp-parity-review-astra.md`](r1-w-sharp-parity-review-astra.md) is closed as follows (line locators refer to the post-repair files):

| Finding | Severity | Note locators | Script locators & checks | Resolution summary |
|---|---|---|---|---|
| **M1** | Major | Verdict L19; §5.4 L375–377; §5.5 L383–408; §8 L520 | Docstring L34–40; `markov_certificate` L1071–1072 (`S7: beats_nominal_Psi_inv_bound`, `S7: beats_nominal_discrepancy_d`); `compare_actual_mu_t` L1087–1146 (`S7: A_beats_actual_mu_t`, `S7: C_beats_actual_mu_t`, `S7: B_loses_to_actual_mu_t`) | Separated beating the nominal upper bound *t* = Ψ<sup>−1</sup>(δ) (all three A, B, C) from exact comparison against the actual Appendix D measure μ<sub>*t*</sub> at matching exact *t*: A wins (*u* = 49/64), C wins (*u* = 193/256), B loses (*N* = 65536, margin ≥ 2562630073/105553117151232 > 0). |
| **m1** | Minor | §3 L212–219; §5.7 L432–434; §8 L515, L519, L524–525 | — | Separated the two scales: relative excess saving (*d* − *D*(μ<sub>*t*</sub>))/*t* = Θ<sub>*b*</sub>(*t*), while normalized κ-unit shift is Θ<sub>*b*</sub>(*t* log<sub>*b*</sub>(1/*t*)) (log term shifts by *O*<sub>*b*</sub>(*t*)). Recorded independently verified universal strictness *D*(μ<sub>*t*</sub>) < *d* on 0 < *t* ≤ *r*² and compactness attainment for *p* > 0, both attributed to `R1-W-SharpParity-Astra`. |
| **m2** | Minor | Verdict L18; §5.1 L294–300; §5.2 L302–359 | `main` L1315–1331 (`S6: closed form b(m-1)eta + (b+m-1)S(bm eta/(b+m-1))`, `S6: 48 optimizer cases verified against closed form`) | Restricted all slack sums to interior indices 1 ≤ *i* < *b*. Proved continuity and strict increase via the exact closed form Φ̃(η) = *b*(*m*−1)η + (*b*+*m*−1)*S*(*bm*η/(*b*+*m*−1)), restored *m*ηω<sup>+</sup> in the smooth-majorant derivation, and verified the closed form on all 48/48 S6 cases. |
| **m3** | Minor | §6 L442–475 | — | Corrected Lean 4 blueprint: ambient ℝ with supported preimage `[0,1) ∩ Tb⁻¹[1-u,1) = ⊔ seg(b,k,u)`, `MeasureTheory.Measure.ext_of_Ici` on `[0,1)`-supported measures, `StieltjesFunction.measure_Ico` with continuity, L5 inverse restricted to [*bt*, *r*] with *r* included and singleton *t* = *r*² separate, L6 `min (Nat.floor (b*v)) (b-1)` with nonempty/complete subtype instances, §5.2 generalized forcing function telescoped once, `k ≥ 1`, `b > 1, t ≥ 0, m ≥ 2`, and `η ≤ 0` handled by the finite theorem alone. |
| **m4** | Minor | Verdict L14; §2.5–2.6 L130–163; §3 L192–203; §7 L500–502 | Docstring L18–29; `e3_replay` L222; `verify_hostile_points` L482–484; `iterate_checks` L584–585; `grid_checks` L647; `main` L1162, L1174 | Narrowed finite coverage wording: E3 checks weaker *u* − *bd* ≤ *A*, *O* ≤ *u* bounds (S2 checks W1–W6); S2 methods share `Construction.windows`; 9 base-6 pairs include 6<sup>−10</sup>; probes perturb *u*-knots and include admissible horizontal cuts without systematically perturbing *z* around each cut; S3 samples the tail identity against the previous iterate; S4 scans the full grid for discrepancy and uses stride `max(1, N // 4096)` for iterate comparisons. |
| **n1** | Nit | §0 L35–43; §1 L52, L64–69; §2.3 L107; §2.5 L149; §3 L169; §4 L250 | — | Stated 0 < δ ≤ *c* = 1 − *P* (with inf ∅ = +∞); defined *S*, Φ, Ψ on [0, ∞) and inverted Ψ on [0, *b*<sup>−2</sup>] only; proved η > 0 before evaluating Φ(η); relaxed cap join to *r* ≤ 1 − *p* at *t* = *b*<sup>−2</sup>; used *cu* ≤ *u* at 0. |
| **n2** | Nit | §5.3 L361, L369; §5.6 L419–421 | — | Retained explicit *s*<sub>1</sub> > 0, ρ > 0 in §5.3 heading (noting atom at 0 gives ρ = ε = 0); separated nominal slack calculation (allowed bound *d*) from actual slack vector of μ<sub>*t*</sub>; relabeled LP column in §5.6 as `LP (grid D − p/4)`. |
| **n3** | Nit | §3 L206–210; §5.5 L383–389 | `markov_certificate` L1081; `main` L1233, L1300 | Marked downward-truncated decimal values of *d*, Ψ<sup>−1</sup>(δ), Φ<sup>−1</sup>(δ) with `≈` in the note and `~` in ASCII script output while preserving exact outward upper bounds. |
