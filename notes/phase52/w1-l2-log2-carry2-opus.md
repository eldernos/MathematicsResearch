# Phase 52 · Lane W1-L2 · Base-4 zeros of ln 2 = α<sub>2,3</sub> + *R*: the two-digit carry overlap test (*L* = 2)

**Assignment.** Phase 52 Lane `W1-L2` (`claude-opus-5-5`), Campaign III-B. Companion verifier: [`scripts/phase52_l2_log2_carry2_opus.py`](../../scripts/phase52_l2_log2_carry2_opus.py). It is standard-library Python and uses exact `int`/`Fraction` arithmetic only. It contains no float, no `float()`, no `assert` and **no true division at all**, which its embedded AST audit confirms. It makes 2,018,539 checks, and its stdout is byte-identical under `python -I -B` and `python -I -B -O` (§10).

**Status.** `OB-12` (infinitely many base-4 zeros of ln 2) remains **Open**. No benchmark status changes. The Two-Digit Carry Overlap Deduction is **correct**: it is a clean lemma with no wrap-around subtlety, and it is ready for Lean. But this audit proves that its pointwise form is **exactly equivalent to `OB-12`** (Theorem 3.1). A protected shift at unbounded *k* is a base-4 zero of ln 2 at unbounded position, rewritten in carry-free coordinates. Its window forms (Paths 1–3) are genuine sufficient criteria and strictly weaker requirements than Phase 51's C1. Paths 1, 2 and the Shannon form of Path 3 hold on every computed window from *m* = 7 on, and the Rényi form from the *m* = 7 full window on. Every zero-avoiding countermodel fails all of them. Proving any one of them on infinitely many levels needs a joint (core, remainder) law, which is exactly the `BA-227` bypass condition. No such law is proved here.

**Evidence labels.** New statements are **Paper proof** unless marked otherwise. **Finite certificate** means a bounded exact computation in the verifier and never a statement about an infinite expansion. **Conditional** names its unproved hypothesis. **External input** marks a published theorem used without proof. Kernel-verified inputs are cited, not rebuilt. They are binary normality of α<sub>2,3</sub> (`binary_power_normal`, [StonehamPolynomial.lean](../../NormalityChecker/StonehamPolynomial.lean)) and rational affine invariance of normality (`normal_affine_rat_iff`, [ExpansionArchitecture.lean](../../NormalityChecker/ExpansionArchitecture.lean)). External input: base 2 → base 4 transfer of normality (standard; Pillai). Inherited **Paper proof** inputs: Phase 51 Lemma W, Theorem 3.4 (C1), Theorem 3.2 (Taylor-subsum barrier, `BA-234`) and Proposition 4.1 (depth barrier, `BA-234`), and Phase 50 Theorems A–D (`BA-227`). This lane kernel-verified nothing, ran no `lake build` and did not use Hail. Cross-model review, if any occurs, is not independent human peer review.

## Opening block

**(a) Desired conclusion.** `OB-12`: ln 2 has infinitely many base-4 digits 0. In the language of this lane, the target is infinitely many shifts *k* with (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 16 ∈ {0, 1, 2, 3}, where *u*<sub>*k*</sub> and *v*<sub>*k*</sub> are the aligned 2-digit base-4 words of *S* = α<sub>2,3</sub> and *R* = ln 2 − *S*.

**(b) Strongest established input.** Three inputs are available:

- binary (hence base-4) normality of *S* (kernel-verified);
- Lemma W of Phase 51, which makes the *S*-words on the cleared Stoneham window *J*<sub>*m*</sub> an explicit 3-adic clock: *u*<sub>*n*</sub> = ⌊16·*x*<sub>*n*</sub>/3<sup>*m*</sup>⌋ with *x*<sub>*n*</sub> = 4<sup>*n*−*n*<sub>0</sub></sup>*c*<sub>0</sub> mod 3<sup>*m*</sup>, running once per period over the residues ≡ 2 (mod 3);
- the exact carry identity *w*<sub>*k*</sub> = (*u*<sub>*k*</sub> + *v*<sub>*k*</sub> + *c*<sub>*k*</sub>) mod 16, together with the window criterion C1 (Phase 51 Theorem 3.4).

**(c) First missing implication.** Fix a level *m* and a remainder class *v*, and let *N*<sub>*v*</sub>(*m*) = {*n* ∈ *J*<sub>*m*</sub> : *v*<sub>*n*</sub> = *v*}. The missing step is to show that, for infinitely many *m*, some *N*<sub>*v*</sub>(*m*) meets all four clock cells *a*, *a*+4, *a*+8, *a*+12 (this is Path 1, the weakest of the three window criteria by Theorem 4.2). No available input implies this. Its pointwise strengthening, a protected shift, is equivalent to a zero of ln 2 (Theorem 3.1).

**(d) Proposed new arithmetic input.** A *twisted pair-correlation (energy) bound* on infinitely many cleared windows:

```math
\sum_{h=1}^{15}\ \sum_{g=0}^{15}\ \Bigl|\sum_{n\in J_m} e\Bigl(\frac{h\,u_n+g\,v_n}{16}\Bigr)\Bigr|^2\ <\ \frac{16}{3}\,N_m\,\min_v n_v .
```

It asks only for a constant-factor saving (720 on average, against the trivial bound 240·*N*<sup>2</sup>). The saving is needed in correlations between the base-4 digit pairs of ln 2 and the explicit 3-adic clock of period 3<sup>*m*−1</sup> ≍ *N*<sub>*m*</sub>/3. By Proposition 6.4 this implies `OB-12`. Equivalently, on the BBP side, it asks for equidistribution of the residue sums ∑<sub>*i*≤2*n*</sub>(2<sup>2*n*−*i*</sup> mod *i*)/*i* across discrete-log cells. This input is **Open**.

**(e) Smaller result worth keeping.** Five results are worth keeping:

- the carry-overlap lemma for every *L* (Theorem 2.1);
- the sharpened window criterion **C1′**, which lowers Phase 51's threshold log(2·3<sup>*L*</sup>) to log(4·3<sup>*L*−1</sup>). This makes *L* = 2 usable at all, and it moves the first passing Stoneham level at *L* = 3 from *m* = 9 down to *m* = 8;
- the exact equivalence "protected shifts infinite ⟺ `OB-12`";
- the hierarchy Path 2 ⇒ Path 1 ⇐ Path 3, with Path 1 ⇒ protected shift;
- an explicit finite Taylor subsum with the exact head that has no protected shift at any of 3,264 shifts.

**(f) Closest previous attempt and the countermodel it admits.** The closest attempt is Phase 51 criterion C1 (Theorem 3.4 / Corollary 3.5, frontier item U1) with the Phase 51 information-rate Theorem 3.3. Both are cited in `BA-234` and sharpened from `BA-227`. Every zero-avoider *y* gives the countermodel *R*′ = *y* − *S*. For example, take *y* = 2/5 = 0.(12)<sup>∞</sup><sub>4</sub>. Then *w*<sub>*k*</sub> ∈ {6, 9}, so (*u*<sub>*k*</sub> + *v*′<sub>*k*</sub>) mod 16 ∈ {5, 6, 8, 9} at every shift. Every remainder class then sees at most 4 core cells, and all three paths fail on every window (Finite certificate: all 88,598 shifts, all 12 windows). The `BA-234` countermodels fail likewise: the mixed-*L* avoider of the dim<sub>FS</sub> endpoint, and the explicit finite Taylor subsum of §5.3.

## 0. Results at a glance

| # | Result | Label |
|---|---|---|
| 1 | **Carry-overlap lemma.** \|*W*<sub>*L*</sub> ∪ (*W*<sub>*L*</sub> − 1)\| = 4·3<sup>*L*−1</sup>. The complement consists of the words with a 0 among their first *L* − 1 digits, which is also {*s* : *s* ∉ *W*<sub>*L*</sub> and *s* + 1 ∉ *W*<sub>*L*</sub>}. At *L* = 2 the protected classes are exactly {0, 1, 2, 3}. *L* = 1 is vacuous. There is no wrap-around subtlety. | Paper proof + Finite certificate (*L* ≤ 8; 435,200 real-addition cases) |
| 2 | **Exact equivalence.** A protected shift *k* gives a zero at position *k*+1 or *k*+2. The last zero of every zero run gives a protected shift. Hence {protected shifts} is infinite ⟺ `OB-12`. | Paper proof + Finite certificate (21,991 protected shifts, 16,607 run ends, 22,116 zeros below 88,599) |
| 3 | **Window criterion C1′ (all *L*).** If H<sub>*J*</sub>(*u* ∣ *v*) > log(4·3<sup>*L*−1</sup>), or if the collision quantity Q<sub>*J*</sub> < 1/(4·3<sup>*L*−1</sup>), then a zero lies in *J* + [1, *L*]. This improves Phase 51 C1 by the factor 3/2 inside the logarithm. The asymptotic rate threshold log(4/3) of `BA-227` is unchanged. | Paper proof |
| 4 | **Hierarchy at *L* = 2.** Path 2 (some class has ≥ 13 cores) ⇒ Path 1 (some class contains a full residue class mod 4). Also Q<sub>*J*</sub> < 1/12 ⇒ Path 1 and H(*u*∣*v*) > log 12 ⇒ Path 1. Path 1 ⇒ protected shift ⇒ zero. | Paper proof + Finite certificate |
| 5 | **Reproduction (*L* = 2, full windows).** Max cores per class 14, 16, 16 and ⌊10<sup>8</sup>Q<sub>*J*</sub>⌋ = 12140130, 8570513, 6935564 at *m* = 5, 6, 7; Q<sub>*J*</sub> < 1/12 first at *m* = 7. The first passing windows are *m* = 5 (full) for Path 2 (it fails again on the *m* = 6 period window), *m* = 6 (full) for Shannon and *m* = 7 (full) for Rényi. From the *m* = 7 **full** window through *m* = 10, all of them (and the Parseval energy test) hold on every window, and the bias-corrected excess is below 10<sup>−3</sup> in absolute value (about 10<sup>−4</sup> at *m* = 10; on the *m* = 7 *period* window excess·10<sup>6</sup> is 2521 and Parseval fails). | Finite certificate |
| 6 | **Countermodels.** All five avoiders of `BA-227`/`BA-234` (2/5, 3/7, block-L3, iid-123, mixed-*L*) have no protected shift among 88,598 shifts and fail all criteria on all 12 windows: support ≤ 12, min Q<sub>*J*</sub> ≥ 0.0948 > 1/12, negative Shannon margins, and no C1′ at *L* = 3. | Paper proof (necessary) + Finite certificate |
| 7 | **Explicit finite Taylor-subsum countermodel.** *R*″ = ∑<sub>*n*∈*E*′</sub>1/(*n*2<sup>*n*</sup>) with *E*′ ⊇ *E*<sub>0</sub> ∩ [1, 40], *E*′ ⊂ *E*<sub>0</sub> finite. *S* + *R*″ has no digit 0 at positions 25..3290, so no protected shift in [24, 3287]. | Finite certificate (instance of `BA-234` Theorem 3.2 shape) |
| 8 | **Non-necessity.** For *y* = 2*S* (base-4 normal, so it has infinitely many zeros), *R* = *S* fails Paths 1–3 on every window at every level. | Paper proof (kernel + External input) + Finite certificate |
| 9 | **Path analysis.** Path 1 is solved on the *S*-side (all 16 cells occupied for *m* ≥ 4). Every period has κ<sub>*m*</sub>(*a*) = 3<sup>*m*−1</sup>/16 + O(1) shifts in each cell. The *R*-side is equivalent to prescribing four carry-reduced digit pairs of ln 2. Path 2 is a joint clock-versus-digit statement. For Path 3, the mixed Fourier energy of item (d) is a **sufficient** (one-way) criterion for Q<sub>*J*</sub> < 1/12 (not equivalent: on the actual subwindow [1094, 1853] of *J*<sub>7</sub>, Q<sub>*J*</sub> < 1/12 holds while the unweighted energy test fails, per `r1-tl2w2-review-astra.md`). All three are **Open**. Each is implied by joint normality of (α<sub>2,3</sub>, ln 2), which is **Conditional**. | Paper proof / Conditional / Open |
| 10 | **Head determination.** The 2-word *v*<sub>*n*</sub> is determined by the Taylor head through index *T* whenever 16 times the head's fractional part clears the rounding boundary by > 16·2<sup>2*n*−*T*</sup>/(*T*+1); the fixed 40-term margin *T* = 2*n* + 40 certifies all 968 window shifts at *m* = 5, 6. Any control of *v*<sub>*n*</sub> by heads needs the full diagonal *i* ≤ 2*n* + O(1), as `BA-234` predicts. | Paper proof + Finite certificate |

## 1. Conventions

For a real *z* ∈ [0, 1), the base-4 digits are greedy, and *z*<sub>*k*</sub> = {4<sup>*k*</sup>*z*}. The **L-word of z at shift k** is ⌊4<sup>*L*</sup>*z*<sub>*k*</sub>⌋ ∈ [0, 4<sup>*L*</sup>). It encodes the digits at positions *k*+1, …, *k*+*L*. Throughout:

- *S* = α<sub>2,3</sub> = ∑<sub>*j*≥1</sub> 1/(3<sup>*j*</sup>2<sup>3<sup>*j*</sup></sup>);
- *R* = ln 2 − *S* = ∑<sub>*n*∈*E*<sub>0</sub></sub> 1/(*n*2<sup>*n*</sup>) with *E*<sub>0</sub> = ℕ ∖ {3, 9, 27, …};
- *X* = ln 2;
- *u*<sub>*k*</sub>, *v*<sub>*k*</sub>, *w*<sub>*k*</sub> are the 2-words of *S*, *R*, *X* at *k*.

*W*<sub>*L*</sub> ⊂ ℤ/4<sup>*L*</sup> is the set of *L*-words with no digit 0, so \|*W*<sub>*L*</sub>\| = 3<sup>*L*</sup>. Put *V*<sub>*L*</sub> = *W*<sub>*L*</sub> ∪ (*W*<sub>*L*</sub> − 1). A shift *k* is **protected** (at length *L*) when (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 4<sup>*L*</sup> ∉ *V*<sub>*L*</sub>. At *L* = 2 this means (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 16 ∈ {0, 1, 2, 3}.

The cleared Stoneham window at level *m* (with *L* = 2) is *J*<sub>*m*</sub> = [(3<sup>*m*</sup>+1)/2, (3<sup>*m*+1</sup>−1)/2 − 2], with *N*<sub>*m*</sub> = 3<sup>*m*</sup> − 2 starts. The "period" sub-window consists of its first 3<sup>*m*−1</sup> starts. For a window *J*, let *n*<sub>*uv*</sub> = #{*n* ∈ *J* : (*u*<sub>*n*</sub>, *v*<sub>*n*</sub>) = (*u*, *v*)} and *n*<sub>*v*</sub> = ∑<sub>*u*</sub>*n*<sub>*uv*</sub>. Define

```math
Q_J=\frac{1}{|J|}\sum_{v}\ \frac{1}{n_v}\sum_{u} n_{uv}^2 ,
```

the *n*<sub>*v*</sub>-weighted mean of the conditional collision probabilities ∑<sub>*u*</sub> *p*(*u* ∣ *v*)<sup>2</sup>.

## 2. The carry-overlap lemma (independent audit)

**Theorem 2.1.** Let *L* ≥ 1.

1. *(Carry identity.)* For reals *s*, *r* and every *k*, let *u*, *v*, *w* be the *L*-words of *s*, *r*, *x* = *s* + *r* at *k*, and put *c* = ⌊{4<sup>*L*</sup>*s*<sub>*k*</sub>} + {4<sup>*L*</sup>*r*<sub>*k*</sub>}⌋. Then *c* ∈ {0, 1} and *w* = (*u* + *v* + *c*) mod 4<sup>*L*</sup>.
2. *(Overlap count.)* *W*<sub>*L*</sub> − 1 = {words whose first *L* − 1 digits are nonzero and whose last digit is 0, 1 or 2}. Hence *V*<sub>*L*</sub> = {words whose first *L* − 1 digits are nonzero}, and \|*V*<sub>*L*</sub>\| = 4·3<sup>*L*−1</sup>.
3. *(Complement.)* ℤ/4<sup>*L*</sup> ∖ *V*<sub>*L*</sub> = {*s* : *s* ∉ *W*<sub>*L*</sub> and *s* + 1 mod 4<sup>*L*</sup> ∉ *W*<sub>*L*</sub>}. These are the words with a 0 among their first *L* − 1 digits; there are 4<sup>*L*</sup> − 4·3<sup>*L*−1</sup> of them.
4. *(Protection.)* If (*u* + *v*) mod 4<sup>*L*</sup> ∉ *V*<sub>*L*</sub>, then *w* has a digit 0, so *x* has a base-4 zero at one of the positions *k*+1, …, *k*+*L*. This holds whichever *c* ∈ {0, 1} enters.

*Proof.* (1) Let σ = *s*<sub>*k*</sub> and ρ = *r*<sub>*k*</sub>. Then *x*<sub>*k*</sub> = σ + ρ − *e* with *e* = [σ + ρ ≥ 1]. Write 4<sup>*L*</sup>σ = *u* + *f* and 4<sup>*L*</sup>ρ = *v* + *g* with *f*, *g* ∈ [0, 1). Then 4<sup>*L*</sup>*x*<sub>*k*</sub> = *u* + *v* + (*f* + *g*) − 4<sup>*L*</sup>*e*. Its floor is *u* + *v* + *c* − 4<sup>*L*</sup>*e* with *c* = ⌊*f* + *g*⌋ ∈ {0, 1}, and this floor lies in [0, 4<sup>*L*</sup>) because *x*<sub>*k*</sub> ∈ [0, 1). Since 0 ≤ *u* + *v* + *c* ≤ 2·4<sup>*L*</sup> − 1, reduction mod 4<sup>*L*</sup> subtracts exactly 4<sup>*L*</sup>*e*, so at most one wrap occurs.

(2) 0 ∉ *W*<sub>*L*</sub>, so *W*<sub>*L*</sub> − 1 never wraps. Take *w* ∈ *W*<sub>*L*</sub> with last digit *d* ∈ {1, 2, 3}. Then *w* − 1 keeps the prefix and has last digit *d* − 1 ∈ {0, 1, 2}. Taking the union with *W*<sub>*L*</sub> frees the last digit.

(3) *s* ∈ *W*<sub>*L*</sub> − 1 ⟺ *s* + 1 ∈ *W*<sub>*L*</sub>, where *s* + 1 is taken mod 4<sup>*L*</sup>. For *s* = 4<sup>*L*</sup> − 1 = 33…3 we have *s* + 1 ≡ 0 ∉ *W*<sub>*L*</sub>, but *s* ∈ *W*<sub>*L*</sub>, so the identity is unaffected.

(4) *w* ∈ {*s*, *s* + 1 mod 4<sup>*L*</sup>} with *s* = (*u* + *v*) mod 4<sup>*L*</sup>. By (3) neither lies in *W*<sub>*L*</sub>. □

**Audit of the edge cases.**

- **Wrap-around.** When *u* + *v* + *c* ≥ 4<sup>*L*</sup>, the identity in (1) still gives the genuine digits at *k*+1, …, *k*+*L*. Example at *L* = 2: *u* + *v* = 16 gives *s* = 0 and *w* ∈ {0, 1} = "00", "01". Both are genuine digits of *x*, because the subtracted 16 is exactly the integer part *e* of σ + ρ. The single real subtlety is *s* = 15 with *c* = 1. Then *w* = 0 = "00" is a zero that the criterion does **not** detect, because 15 ∈ *V*<sub>2</sub>. This is a loss of sensitivity, not of soundness. Theorem 3.1 shows that it costs nothing in the infinite statement.
- **Boundary f + g = 1.** Here *c* = 1, and *x*<sub>*k*</sub> has 4<sup>*L*</sup>*x*<sub>*k*</sub> an integer. The greedy digits are then those of *u* + *v* + 1. The real-addition audit includes 1,792 (*L* = 2) and 28,672 (*L* = 3) such cases.
- **Greedy versus non-greedy digits.** The lemma uses floors only, so it holds for the greedy digits of any reals. ln 2 is irrational, so its expansion is unique.
- **L = 1.** *V*<sub>1</sub> is everything, so the single-digit version is vacuous: every uncarried sum admits at least one **nonzero** outcome (e.g., sum 1 yields 1 or 2). *L* = 2 is the first useful length.
- **Both carries.** The protected classes {0, 1, 2, 3} are exactly the *s* with *s* ∉ *W*<sub>2</sub> and *s* + 1 ∉ *W*<sub>2</sub>. Explicitly, *w* = *s* or *s* + 1 lies in {0, 1, 2, 3, 4} = {00, 01, 02, 03, 10}.

**Finite certificate (B).** The verifier checks the following:

- (2) and (3) as exact set identities for *L* = 1..8, with \|*V*<sub>*L*</sub>\| = 4, 12, 36, 108, 324, 972, 2916, 8748.
- The real-addition identity (1) and the protection implication (4) at *L* = 2 and *L* = 3, for every (*u*, *v*) and every pair of fractional parts *f*, *g* in a 10-point grid. The grid contains 0, the points 1/1000 and 999/1000 near the ends, and pairs with *f* + *g* = 1 exactly. This gives 25,600 and 409,600 cases, of which 12,688 and 204,352 wrap.
- Unprotected cases do sometimes produce a zero: 4,800 and 57,600 of them. This is the expected loss of sensitivity.
- On the certified digits, *w*<sub>*k*</sub> = (*u*<sub>*k*</sub> + *v*<sub>*k*</sub> + *c*<sub>*k*</sub>) mod 16 holds at all 88,599 shifts, with *c*<sub>*k*</sub> taken from the right-to-left carry chain. 44,418 of those shifts wrap.

## 3. The exact equivalence with `OB-12`

**Theorem 3.1.** Let 𝒫 = {*k* ≥ 0 : (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 16 ∈ {0, 1, 2, 3}} and 𝒵 = {*p* ≥ 1 : the *p*-th base-4 digit of ln 2 is 0}.

1. *k* ∈ 𝒫 ⇒ *k* + 1 ∈ 𝒵 or *k* + 2 ∈ 𝒵.
2. *p* ∈ 𝒵 and *p* + 1 ∉ 𝒵 ⇒ *p* − 1 ∈ 𝒫.
3. Consequently #(𝒫 ∩ [0, *N*)) is at least the number of zero runs of ln 2 ending at positions ≤ *N*, and at most 2·#(𝒵 ∩ [1, *N*+1]). In particular 𝒫 is infinite ⟺ 𝒵 is infinite ⟺ `OB-12`.

*Proof.* (1) is Theorem 2.1(4). For (2), the 2-word of *X* at *k* = *p* − 1 is *w* = 4·0 + *d* with *d* ∈ {1, 2, 3}. Hence (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 16 = *w* − *c*<sub>*k*</sub> ∈ {*d*, *d* − 1} ⊂ {0, 1, 2, 3}. For (3), ln 2 is irrational, so every zero run is finite and has a last element *p*, and (2) applies. Each protected *k* is charged to a zero at *k*+1 or *k*+2, and each zero is charged at most twice. □

**Finite certificate.** On the shifts *k* < 88,599: |𝒫| = 21,991, there are 16,607 run ends (each verified to yield a protected shift), and |𝒵| = 22,116. Every protected shift has a zero at *k*+1 or *k*+2.

**Reading.** The deduction "protected shifts at unbounded *k* prove `OB-12`" is correct. By Theorem 3.1, however, it is the same statement as `OB-12`, rewritten in coordinates where the carry has been absorbed. The rewriting does gain something. The predicate depends only on the 2-digit truncations of *S* and *R*, with no dependence on future carries, so it can be counted on windows (§4). It does not make any single protected shift easier to locate than a single zero.

## 4. Window criteria and their hierarchy

Define the window conditions at level *m* (*L* = 2):

- **Path 1.** Some *v* has {*u* : *n*<sub>*uv*</sub> > 0} ⊇ {*a*, *a*+4, *a*+8, *a*+12} for some *a*.
- **Path 2.** Some *v* has #{*u* : *n*<sub>*uv*</sub> > 0} ≥ 13.
- **Path 3.** Q<sub>*J*</sub> < 1/12 (Rényi-2 form), or H<sub>*J*</sub>(*u* ∣ *v*) > log 12 (Shannon form).

**Theorem 4.1 (C1′, every L).** Let *x* = *s* + *r* be any reals, *L* ≥ 2, and *J* a nonempty finite set of shifts. Let *p* be the empirical law of the pair (*s*-word, *r*-word) over *J*. Suppose that

```math
H_p(\text{s-word}\mid\text{r-word})\ >\ \log\bigl(4\cdot 3^{L-1}\bigr)
\quad\text{or}\quad
\sum_{v}p(v)\sum_{u}p(u\mid v)^2\ <\ \frac{1}{4\cdot 3^{L-1}} .
```

Then some *n* ∈ *J* is protected, and *x* has a base-4 zero in *J* + [1, *L*].

*Proof.* If no *n* ∈ *J* is protected, then for every *v* the conditional support of *u* lies in *V*<sub>*L*</sub> − *v*, which has 4·3<sup>*L*−1</sup> elements. On that support *H*(*u* ∣ *v* = *v*) ≤ log(4·3<sup>*L*−1</sup>), and by Cauchy–Schwarz ∑<sub>*u*</sub> *p*(*u*∣*v*)<sup>2</sup> ≥ 1/(4·3<sup>*L*−1</sup>). Averaging over *v* contradicts either hypothesis. □

*Comparison with Phase 51.* Phase 51 Theorem 3.4 used *H*(*s* ∣ *r*) ≤ *H*(*x*-word) + log 2 ≤ log(2·3<sup>*L*</sup>). C1′ replaces 2·3<sup>*L*</sup> by 4·3<sup>*L*−1</sup>, a factor of 3/2 inside the logarithm. At *L* = 2 the old threshold log 18 exceeded log 16 = max *H*, so the old criterion could never hold there. The new one is log 12. At *L* = 3 the threshold drops from log 54 to log 36. The per-digit rate (1/*L*) log(4·3<sup>*L*−1</sup>) → log 3 is unchanged. So the sharp information threshold *i*(λ) < log(4/3) of Phase 51 Theorem 3.3 / `BA-227` is unaffected, and the gain is a finite-*L* constant.

**Theorem 4.2 (hierarchy at L = 2).** Path 2 ⇒ Path 1. Each form of Path 3 ⇒ Path 1. Path 1 ⇒ some *n* ∈ *J* is protected.

*Proof.* The residues mod 4 split ℤ/16 into four classes of size 4. A set of 13 elements meets some class in 4 elements. If no class *v* contains a full residue class, each support has at most 12 elements, so H(*u*∣*v*) ≤ log 12 and Q<sub>*J*</sub> ≥ 1/12. The protected set for *v* is *P*<sub>*v*</sub> = {−*v*, 1−*v*, 2−*v*, 3−*v*}, which contains exactly one element of each residue class mod 4. A full class therefore meets *P*<sub>*v*</sub>. □

Path 1 is the weakest window criterion. It is "*v*-oblivious": it needs only that four shifts share an *R*-word, not which word they share. **Finite certificate:** all 560 13-subsets of ℤ/16 contain a full class, and every class meets every *P*<sub>*v*</sub> exactly once. The implications are rechecked on every window the verifier computes.

**Proposition 4.3 (non-necessity).** Take *y* = 2*S*. It is base-4 normal by `binary_power_normal`, `normal_affine_rat_iff` and base 2 → 4 transfer (External input), so it has infinitely many zeros. Its remainder is *R* = *y* − *S* = *S*, so *v*<sub>*n*</sub> = *u*<sub>*n*</sub>. Every class then has exactly one core, Q<sub>*J*</sub> = 1 and H = 0, and Paths 1–3 fail on every window. Protected shifts nevertheless occur, namely whenever *u* ∈ {0, 1, 8, 9}. **Finite certificate:** for *m* = 5..10 there are 60, …, 14,762 protected shifts and 60, …, 14,763 zeros, while all three paths fail.

So Paths 1–3 are strictly stronger than `OB-12`. They are joint-law hypotheses and say nothing about the marginal law of *R*: *R* = *S* is normal and still fails them.

**Proposition 4.4 (Conditional on joint normality).** Suppose (α<sub>2,3</sub>, ln 2) is jointly base-4 normal. Then for all large *m*, every pair (*u*, *v*) occurs on *J*<sub>*m*</sub>, and Paths 1–3 hold.

*Proof.* (*S*<sub>*n*</sub>, *X*<sub>*n*</sub>) ↦ (*u*<sub>*n*</sub>, *v*<sub>*n*</sub>) is continuous off a Lebesgue-null set, so prefix frequencies tend to 1/256. The ratio of the endpoints of *J*<sub>*m*</sub> tends to 3, so window frequencies are differences of prefix frequencies and tend to 1/256 as well. Then Q<sub>*J*</sub> → 1/16 and H → log 16. □

## 5. Finite certificates

### 5.1 Cleared windows, *L* = 2 (actual *R*)

Lemma W is re-verified at *L* = 2 on all starts of every window *m* = 5..10. That is, *u*<sub>*n*</sub> = ⌊16·*x*<sub>*n*</sub>/3<sup>*m*</sup>⌋ with *x*<sub>*n*</sub> ≡ 2 (mod 3). The *S*-words have period 3<sup>*m*−1</sup> on each window.

"Path 1" in the table counts the pairs (*v*, residue class) that are full. "Excess" is Q<sub>*J*</sub> − [1/16 + (15/16)·#*v*/*N*]. The bracket is the exact mean of Q<sub>*J*</sub> when, given the *v*-counts, *u* is independent and uniform.

| *m* | window | *N* | max cores | Path 1 | ⌊10<sup>8</sup>Q<sub>*J*</sub>⌋ | Q<1/12 | H>log 12 | ⌊log<sub>2</sub> margin⌋ | excess·10<sup>6</sup> | Parseval | protected | zeros |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | period | 81 | 7 | 0 | 21810699 | no | no | −105 | −29578 | no | 14 | 14 |
| 5 | full | 241 | **14** | 11 | **12140130** | no | no | −95 | −3339 | no | 60 | 57 |
| 6 | period | 243 | 12 | 12 | 11931341 | no | no | −93 | −4914 | no | 58 | 53 |
| 6 | full | 727 | **16** | 48 | **8570513** | no | yes | 86 | 2572 | no | 178 | 176 |
| 7 | period | 729 | 16 | 49 | 8559775 | no | yes | 92 | 2521 | no | 211 | 198 |
| 7 | full | 2185 | **16** | 64 | **6935564** | **yes** | yes | 732 | −9 | yes | 587 | 570 |
| 8 | period | 2187 | 16 | 64 | 7008316 | yes | yes | 707 | 724 | yes | 508 | 538 |
| 8 | full | 6559 | 16 | 64 | 6446154 | yes | yes | 2570 | −325 | yes | 1598 | 1616 |
| 9 | period | 6561 | 16 | 64 | 6436016 | yes | yes | 2580 | −426 | yes | 1632 | 1628 |
| 9 | full | 19681 | 16 | 64 | 6322944 | yes | yes | 8002 | −32 | yes | 4949 | 5001 |
| 10 | period | 19683 | 16 | 64 | 6313592 | yes | yes | 8024 | −126 | yes | 4836 | 4865 |
| 10 | full | 59047 | 16 | 64 | 6266042 | yes | yes | 24397 | −93 | yes | 14586 | 14663 |

These reproduce the requested values exactly: max cores 14, 16, 16, and ⌊10<sup>8</sup>Q<sub>*J*</sub>⌋ = 12140130, 8570513, 6935564, with Q<sub>*J*</sub> < 1/12 at *m* = 7. The Shannon margin is log<sub>2</sub> of the exact integer ratio ∏*n*<sub>*v*</sub><sup>*n*<sub>*v*</sub></sup> / (12<sup>*N*</sup>∏*n*<sub>*uv*</sub><sup>*n*<sub>*uv*</sub></sup>).

**What the numbers say (heuristic, not claimed).** The excess reaches 3·10<sup>−2</sup> in absolute value at *m* ≤ 6 (and 2.52·10<sup>−3</sup> on the *m* = 7 period window). From the *m* = 7 **full** window on, it stays below 10<sup>−3</sup>, and it is about 10<sup>−4</sup> at *m* = 10. Q<sub>*J*</sub> therefore matches the plug-in mean 1/16 + 15/*N* of the marginal-independent sampling model (treating draws as independent; overlapping digit pairs need not be independent across times) to within sampling noise. The failure of Q<sub>*J*</sub> < 1/12 at *m* ≤ 6 is consistent with sample size, since 15/*N* < 1/48 needs *N* > 720. At *m* = 6, *N* = 727 passes that bound only barely, and the observed Q<sub>*J*</sub> misses 1/12 by 2.4·10<sup>−3</sup>. The window data show no sign of the core–remainder dependence that the avoiders exhibit. These are finite measurements and imply nothing about larger *m*.

### 5.2 C1′ at *L* = 3 (full windows)

| *m* | *N* | C1′: H > log 36 | ⌊log<sub>2</sub> margin⌋ | Phase 51 C1: H > log 54 | Q<sub>3</sub> < 1/36 | ⌊10<sup>8</sup>Q<sub>3</sub>⌋ | protected (*L* = 3) |
|---|---|---|---|---|---|---|---|
| 5 | 240 | no | −752 | no | no | 27281084 | 102 |
| 6 | 726 | no | −1302 | no | no | 10405276 | 320 |
| 7 | 2184 | no | −1111 | no | no | 4334585 | 1020 |
| 8 | 6558 | **yes** | 2160 | no | yes | 2476443 | 2800 |
| 9 | 19680 | yes | 13368 | yes | yes | 1871953 | 8701 |
| 10 | 59046 | yes | 46255 | yes | yes | 1662811 | 25640 |

The C1 column agrees with Phase 51's table, which first passes at *m* = 9 (full). C1′ passes one level earlier.

### 5.3 Countermodels

**`BA-227` / `BA-234` avoiders.** The five avoiders are:

- *y* = 2/5;
- *y* = 3/7;
- the *L* = 3 block code of Phase 50 Theorem C;
- i.i.d. digits from {1, 2, 3} (deterministic LCG);
- the `BA-234` mixed-*L* avoider of the lower-dimension endpoint, with segments *L* = 1, 2, 3, 1, 2, 3 over 18,900 digits followed by the 2/5 tail. The exact identity *y* − *S* = ∑ *d*<sub>β</sub>4<sup>−end(β)</sup> is re-verified.

For each avoider, all 88,598 shifts are pointwise unprotected, as Theorem 2.1(4) requires. On all 12 windows:

| model | max cores | min Q<sub>*J*</sub> | max Shannon margin | Path 1 | C1′ (*L* = 3) |
|---|---|---|---|---|---|
| 2/5 | 4 | 0.2597 | −150 | none | fails |
| 3/7 | 6 | 0.2062 | −121 | none | fails |
| block-L3 | 12 | 0.1257 | −85 | none | fails |
| iid-123 | 12 | 0.0948 | −118 | none | fails |
| mixed-*L* | 12 | 0.1257 | −98 | none | fails |

**Explicit finite Taylor subsum (`BA-234` Theorem 3.2 shape).** A depth-first search over the indices *n* ∈ *E*<sub>0</sub> ∩ (40, 6620] finds a finite set *G* with \|*G*\| = 3,362 and 0 backtracks. The search is steered toward a generic zero-free target and prunes only branches that are exactly infeasible. Then

```math
R''=\sum_{n\in E_0,\ n\le 40}\frac{1}{n2^n}+\sum_{n\in G}\frac{1}{n2^n}
```

is a positive Taylor subsum over a subset of *E*<sub>0</sub>, with the exact head through 40. The verifier recomputes it from *G* independently and finds:

- *S* + *R*″ = 0.230113020113331331013021113332…<sub>4</sub> has no digit 0 at positions 25..3290;
- the digits 1, 2, 3 occur there 1,425, 498 and 1,343 times;
- *S* + *R*″ shares 22 leading digits with ln 2, and *R*″ shares 20 with *R*;
- all 3,264 shifts in [24, 3287] are unprotected;
- on the full windows *m* = 4..7, the max cores are 7, 10, 12, 12 and Q<sub>*J*</sub> = 0.309, 0.204, 0.140, 0.144.

This is a finite-depth explicit instance of the `BA-234` barrier: the subsum shape together with the head does not force a protected shift.

## 6. The three infinite paths

### 6.1 Path 1 (four prescribed shifts)

**Proposition 6.1 (S-side, solved).** On *J*<sub>*m*</sub>, let κ<sub>*m*</sub>(*a*) = #{*x* ∈ [0, 3<sup>*m*</sup>) : *x* ≡ 2 (mod 3), ⌊16*x*/3<sup>*m*</sup>⌋ = *a*}. Then each period of *J*<sub>*m*</sub> contains exactly κ<sub>*m*</sub>(*a*) shifts with *u*<sub>*n*</sub> = *a*, and κ<sub>*m*</sub>(*a*) = 3<sup>*m*−1</sup>/16 + O(1). These shifts are explicit: they are the discrete logarithms base 4 of the points of the cell [*a*·3<sup>*m*</sup>/16, (*a*+1)·3<sup>*m*</sup>/16) in the coset 2 + 3ℤ, relative to *c*<sub>0</sub>. In particular, for every sufficiently large level (*m* ≥ 4 suffices; *m* = 3 has period 9 < 16), every cell *a* ∈ ℤ/16 is occupied and the *S*-side supplies ≍ 3<sup>*m*−1</sup>/16 explicit shifts in each of the cells *a*, *a*+4, *a*+8, *a*+12.

*Proof.* By Lemma W, *x*<sub>*n*</sub> runs once per period over the residues ≡ 2 (mod 3), because 4 generates 1 + 3ℤ/3<sup>*m*</sup>. A cell of length 3<sup>*m*</sup>/16 contains 3<sup>*m*−1</sup>/16 ± 1 such residues. **Finite certificate:** κ<sub>*m*</sub> is checked against direct counts for *m* = 5..10. Its range is [5, 6] at *m* = 5 and [1230, 1231] at *m* = 10. □

**Proposition 6.2 (R-side reformulation).** Shifts *n*<sub>0</sub>, …, *n*<sub>3</sub> with *u*<sub>*n*<sub>*j*</sub></sub> = *a* + 4*j* share the *R*-word *v* if and only if

```math
w_{n_j}-c_{n_j}\equiv v+a+4j\pmod{16}\qquad(j=0,1,2,3).
```

*Proof.* This is *v*<sub>*n*</sub> = (*w*<sub>*n*</sub> − *u*<sub>*n*</sub> − *c*<sub>*n*</sub>) mod 16. □

So Path 1 asks for four carry-reduced digit pairs of ln 2, at four shifts drawn from four explicit clock cells, that fill a full residue class mod 4. One of the four is then necessarily < 4, which is a zero. Choosing the shifts cleverly on the *S*-side does not help, because the condition is entirely on the digits of ln 2.

**Proposition 6.3 (head determination, rigorous).** For *T* > 2*n*,

```math
\{4^nR\}\equiv\sum_{i\in E_0,\ i\le 2n}\frac{2^{2n-i}\bmod i}{i}+\sum_{i\in E_0,\ 2n<i\le T}\frac{2^{2n-i}}{i}+\theta,
\qquad 0<\theta<\frac{2^{2n-T}}{T+1}\pmod 1 .
```

The tail is positive, so *v*<sub>*n*</sub> = ⌊16{4<sup>*n*</sup>*R*}⌋ is determined by the head through *T* whenever 16 times the head's fractional part lies at distance > 16·2<sup>2*n*−*T*</sup>/(*T*+1) below an integer. Rounding errors of the floors are added explicitly. Below an integer is the only direction in which the tail can carry. The *S*-part (*i* = 3<sup>*j*</sup>) and the *X*-word admit the same control. **Finite certificate:** with *T* = 2*n* + 40 and 64-bit floors, all 968 shifts of the *m* = 5, 6 windows are determined and agree with the certified *R*-words.

**Barrier for "Taylor control of v" (from `BA-234`).** Proposition 6.3 is BBP digit extraction. Controlling *v*<sub>*n*</sub> at a shift *n* ∈ *J*<sub>*m*</sub> needs every index *i* ≤ 2*n* + O(1), which is the full diagonal of `BA-234` Proposition 4.1. Theorem 3.2 of `BA-234`, made explicit in §5.3, shows something more. Any argument that uses only (i) *S* = α<sub>2,3</sub>, (ii) positivity and the subsum shape, and (iii) the exact head through 40 is defeated at every shift in [24, 3287]. Here a concrete *R*″ with those properties has no protected shift there. A proof must therefore exploit the completeness of the index set *E*<sub>0</sub> ∩ (40, 2*n* + O(1)]. In digit terms, it must say something about the four residue sums ∑<sub>*i*≤2*n*<sub>*j*</sub></sub>(2<sup>2*n*<sub>*j*</sub>−*i*</sup> mod *i*)/*i* at the four prescribed shifts. No such statement is known.

**Verdict.** Path 1: the *S*-side is a Paper proof, and the *R*-side is **Open**. It is equivalent to joint control of four digit pairs of ln 2 at explicit positions.

### 6.2 Path 2 (support ≥ 13 for one remainder class)

By Lemma W, Path 2 at level *m* says that the level set *N*<sub>*v*</sub>(*m*) = {*n* ∈ *J*<sub>*m*</sub> : ⌊16*R*<sub>*n*</sub>⌋ = *v*} meets at least 13 of the 16 discrete-log cells of the clock *n* ↦ 4<sup>*n*</sup>*c*<sub>0</sub> mod 3<sup>*m*</sup>.

- *Counting cannot give it.* Each cell holds 3·κ<sub>*m*</sub>(*a*) ≈ *N*/16 shifts. Every avoider realizes a configuration with all 16 cells populated, all 16 remainder classes populated, and every class confined to at most 12 cells: block-L3, iid-123 and mixed-*L* reach exactly 12. So no inequality on cell sizes or class sizes alone forces 13.
- *Marginal properties of R cannot give it.* Proposition 4.3 (*R* = *S* normal, support 1) and `BA-227` Proposition 3.7 show this. In the latter, the generic avoider makes (*S*, *y*) jointly generic for Leb ⊗ κ<sub>{1,2,3}</sub>, so *R*′ is normal, has full entropy, and still has support ≤ 12 per class.
- *What it needs.* It needs a statement that the base-4 digit pairs of ln 2 on *J*<sub>*m*</sub> are not determined, modulo a 12-element set, by the 3-adic clock. This is implied by joint normality (Proposition 4.4, **Conditional**) and is otherwise **Open**.

### 6.3 Path 3 (collision bound Q<sub>*J*</sub> < 1/12, or entropy > log 12)

**Proposition 6.4 (exact expansion and one-way Fourier sufficient test).** Summing over occupied classes (*n*<sub>*v*</sub> > 0) with ∑<sub>*u*</sub>*n*<sub>*uv*</sub> = *n*<sub>*v*</sub>,

```math
Q_J-\frac1{16}=\frac1N\sum_{v:\,n_v>0}\frac{1}{n_v}\Bigl(\sum_u n_{uv}^2-\frac{n_v^2}{16}\Bigr)
=\sum_{v:\,n_v>0}\frac{n_v}{N}\sum_u\Bigl(\frac{n_{uv}}{n_v}-\frac1{16}\Bigr)^2 ,
```

and each bracket is ≥ 0. Write *F*(*h*, *g*) = ∑<sub>*n*∈*J*</sub> e((*h u*<sub>*n*</sub> + *g v*<sub>*n*</sub>)/16). Parseval on (ℤ/16)<sup>2</sup> and on ℤ/16 gives

```math
\sum_{h\ne 0}\ \sum_{g}|F(h,g)|^2=256\sum_{u,v}n_{uv}^2-16\sum_v n_v^2 .
```

Hence, whenever every remainder class is occupied (min<sub>*v*</sub> *n*<sub>*v*</sub> > 0),

```math
Q_J-\frac1{16}\ \le\ \frac{1}{256\,N\,\min_v n_v}\ \sum_{h\ne 0}\ \sum_{g}|F(h,g)|^2 ,
```

and Q<sub>*J*</sub> < 1/12 (the permissible excess is 1/48) is **implied by** (one-way sufficient condition) the energy bound of item (d):

```math
\sum_{h\ne 0}\ \sum_g |F(h,g)|^2\ <\ \frac{16}{3}\,N\,\min_v n_v
\quad\Longleftrightarrow\quad
48\sum n_{uv}^2-3\sum n_v^2\ <\ N\min_v n_v .
```

*Proof.* Expand the square and apply Cauchy–Schwarz to each class. The second display is Parseval. The verifier checks the first identity exactly on every window. The integer form of the energy criterion ("Parseval" column) holds at every window from the *m* = 7 **full** window on (failing on the *m* = 7 period window) and fails for every avoider. Note that this Fourier energy test is **sufficient, not equivalent**, for Q<sub>*J*</sub> < 1/12: on the actual subwindow [1094, 1853] of *J*<sub>7</sub> (*N* = 760, min *n*<sub>*v*</sub> = 28), Q<sub>*J*</sub> < 1/12 holds while the unweighted energy inequality reads 35892 < 21280 and fails (`r1-tl2w2-review-astra.md`). The required constant-factor saving depends on (min<sub>*v*</sub> *n*<sub>*v*</sub>)/*N*. □

**Structure of the energy.**

- The pure-*R* column *h* = 0 is excluded, so the marginal law of *R* plays no role, in line with `BA-227`.
- The pure-*S* row *g* = 0 is explicit: *F*(*h*, 0) = ∑<sub>*a*</sub>(3κ<sub>*m*</sub>(*a*) − *O*(1)) e(*ha*/16) = O(1), since κ<sub>*m*</sub>(*a*) is constant up to ±1.
- The content is the 225 mixed sums with *h*, *g* ≠ 0. Each correlates an explicit sequence of period 3<sup>*m*−1</sup> ≍ *N*/3 (a function of the clock) with e(*g v*<sub>*n*</sub>/16), a step function of the ×4 orbit of ln 2 − α<sub>2,3</sub>.
- Square-root cancellation, E|*F*|<sup>2</sup> ≈ *N*, gives a total ≈ 240*N*. This is below *N*<sup>2</sup>/3 once *N* > 720, which is consistent with the threshold observed in §5.1.
- In pair-correlation form, with balanced classes the bound reads #{(*n*, *n*′) ∈ *J*<sup>2</sup> : *u*<sub>*n*</sub> = *u*<sub>*n*′</sub>, *v*<sub>*n*</sub> = *v*<sub>*n*′</sub>} < *N*<sup>2</sup>/192 + O(*N*).
- Even base-4 normality of ln 2 would not supply this bound. The twist has period proportional to *N*, which takes it beyond fixed-frequency Weyl sums. A twisted (joint) equidistribution statement is required.

**Verdict.** The mixed Fourier energy bound of item (d) is a **sufficient** one-way route to Path 3 (and hence to `OB-12`), not an equivalent reformulation. That bound is **Open**, and **Conditional** on joint normality.

## 7. What distinguishes the actual remainder

1. **Translation neutrality is exact at L = 2.** By Theorem 3.1, the predicate "(*S*, *R*) has a protected shift beyond *K*" equals "ln 2 has a zero beyond *K* + 1", up to the run-end shift. So no property of *R* alone, and no pointwise property of (*S*, *R*), can be weaker than a zero statement for ln 2 and still distinguish *R* from every *R*′ = *y* − *S*. This is the `BA-227` translation neutrality, now with no slack.
2. **The only non-neutralized features are joint or completeness features.**
   - *Joint window law of (S, R), equivalently of (S, X).* The avoiders are confined to support ≤ 12 per class and Q<sub>*J*</sub> ≥ 1/12. The actual pair is observed to fill all 16 × 16 cells on every window from the *m* = 7 full window on: the Path 1 count is 64, so every class contains every core. The bias-corrected excess there is below 10<sup>−3</sup>. That is a finite measurement only.
   - *Completeness of the index set E₀ beyond n₀.* §5.3 exhibits a subsum with the right head and the right shape that has no protected shift over 3,264 consecutive shifts.
3. **Growing heads.** Proposition 6.3 controls the shifted tail and the carry rigorously: the tail is positive and < 2<sup>2*n*−*T*</sup>/(*T*+1). It works only with *T* ≥ 2*n* + O(1) terms for the single shift *n*. A head with *S* seeds fixes only ⌈(*S* + 2 + log<sub>2</sub>(*S*+1))/2⌉ digits (`BA-234`). No growing-head argument yields a protected shift beyond the diagonal.

## 8. Lean readiness of the carry-overlap lemma

The lemma is clean and ready for **Wave II/IV** formalization. Suggested decomposition (sketch only; this lane writes no Lean file):

1. **Finite kernel (L = 2), by `decide`:** for `u v : Fin 16` and `c : Fin 2` with `(u.val + v.val) % 16 < 4`, set `w := (u.val + v.val + c.val) % 16`. Then `w / 4 = 0 ∨ w % 4 = 0`. The search space is 512 cases.
2. **Counting (general L):** `card (W L ∪ (W L).image (· - 1)) = 4 * 3^(L-1)` for `L ≥ 1`, by induction on base-4 digit lists (`Nat.digits 4`), using the last-digit description of Theorem 2.1(2). `decide` covers *L* ≤ 4.
3. **Real carry identity:** for `s r : ℝ` and `L k : ℕ`, `⌊4^L * fract (4^k*(s+r))⌋ = (⌊4^L * fract (4^k*s)⌋ + ⌊4^L * fract (4^k*r)⌋ + c) % 4^L` with `c = ⌊fract (4^L*fract(4^k*s)) + fract (4^L*fract(4^k*r))⌋ ∈ {0,1}`. This uses `Int.fract_add`, `Int.floor_add_int` and `Int.emod_emod_of_dvd`. Phase 50 Theorem D(b) is the model.
4. **Equivalence (Theorem 3.1):** pure combinatorics on `ℕ → Fin 4` together with irrationality (no terminal 0-run). It is a short induction on run ends.

None of this needs entropy theory. The window criteria of Theorems 4.1 and 4.2 are finite inequalities over the empirical law, also within reach. Step 1 is the easiest.

## 9. Frontier

- **(L2-U1)** For infinitely many *m*, Path 1 holds on *J*<sub>*m*</sub>, or the stronger Paths 2 or 3. Each gives `OB-12`. All are observed on every window from the *m* = 7 full window through *m* = 10. All are implied by joint normality, and all are **Open**.
- **(L2-U2)** The twisted energy bound of item (d) on infinitely many cleared windows. **Open.** This is the weakest quantitative form found here. It needs a constant-factor saving only.
- **(L2-U3)** Is 4·3<sup>*L*−1</sup> attained in window entropy by some zero-avoider? Equivalently, is C1′ sharp as a window criterion, and not merely as a counting bound? **Open.** The iid-123 avoider reaches min Q<sub>*J*</sub> ≈ 0.0948, against the bound 1/12 ≈ 0.0833.
- `OB-12` itself is unchanged and **Open**.

**Suggested registry text (suggestions only; this lane edits no registry, atlas, benchmark, README or Lean file).**

- *GF candidate:* "Two-digit carry overlap lemma |*W*<sub>*L*</sub> ∪ (*W*<sub>*L*</sub> − 1)| = 4·3<sup>*L*−1</sup>, sharpened window criterion C1′ (threshold log(4·3<sup>*L*−1</sup>)), and the protected-shift hierarchy for normal-plus-remainder decompositions; finite certificates on cleared Stoneham windows *m* = 5..10."
- *BA candidate:* "Protected-shift equivalence: for any nonterminating base-4 expansion *X* = *S* + *R* (with infinitely many finite zero runs, in particular any irrational *X* such as ln 2; false for terminating *X* = 1/2 with *R* = 1/2 − *S*), infinitely many shifts with (*u* + *v*) mod 16 ∈ {0, 1, 2, 3} is equivalent to infinitely many base-4 zeros of *X*, and window criteria (Paths 1–3) are strictly stronger than OB-12 (*y* = 2*S*). Carry-free recoding gives no pointwise gain; a sufficient (one-way) window route is the twisted joint (clock × digit) pair-correlation energy bound." Evidence: Paper proof + Finite certificate. (Repaired after cross-provider review `r1-tl2w2-review-astra.md`.)

## 10. Replay receipts

Both commands below exit 0 on the Windows host (Python 3.13.13) in about 20 s each. Each prints 84 lines (7,719 bytes, ASCII, LF line endings) ending `ALL CHECKS PASSED: 2018539 checks`, and `cmp` reports the two outputs byte-identical.

```
python -I -B  scripts/phase52_l2_log2_carry2_opus.py
python -I -B -O scripts/phase52_l2_log2_carry2_opus.py
```

- Script SHA-256: `bb43f358bec549570fca8b0df3279170f6986df556f8619dde3609594eb36e6f`
- Stdout SHA-256 (both modes): `a781d470e591680728543fab53d6d4bf39ebc2bfb7120551d17c57fe1c65daae`

The verifier's sections are:

- **A.** 177,296-bit enclosures; 88,600 certified base-4 digits each of ln 2, *S*, *R*; the carry chain; the 2-word identity at 88,599 shifts.
- **B.** Set identities for *L* = 1..8; 435,200 real-addition cases; the pigeonhole facts; the exact equivalence on the certified digits.
- **C.** Lemma W at *L* = 2, periodicity and κ<sub>*m*</sub> counts for *m* = 5..10; the *L* = 2 table with reproduction checks; the *L* = 3 C1′/C1 table.
- **D.** Head determination at 968 shifts.
- **E.** Five avoiders (pointwise and all windows), the explicit finite Taylor subsum, and the *y* = 2*S* witness.
- **F.** The hierarchy, checked on every window.
- **H.** AST self-audit: assert 0, float literals 0, `float()` 0, true divisions 0, banned imports 0.

All digit counts are finite measurements only. Cross-model review, if performed, is not independent human peer review.
