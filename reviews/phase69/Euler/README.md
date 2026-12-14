# Euler's number in base 3: the middle trit of *e* and 2*e*

**Phase 69 · Research §9.2 · 14 December 2026 · Status: paper proof with an exact finite certificate. No benchmark change (delta 0).**

This note concerns the actual number *e* = 2.71828… and its double 2*e*, in base 3. It does **not** prove that the trit 1 occurs infinitely often in *e*, or in 2*e*. That question stays `Open` for BC-16. Here is what the note does prove.

1. An exact digit-level dictionary links the middle trit of *e*, the outer trits of *e*/2 and the balanced-ternary digits of the initialized Padé quantity (*e* − 1)/2. It also links the middle trit of 2*e* to the outer trits of *e*. Theorem 1 and Corollary 3 replay and sharpen the kernel-verified Phase 56 equivalence.
2. Theorem 4 is an unconditional, explicit and effective lower bound for a combined count:

```math
2 C_1(e; N) + C_1(2e; N) \ge \lfloor \log_2 N - \log_2 \log_2 N \rfloor - 2 \qquad (N \ge 4),
```

and the same bound holds with the pair (*e*/2, *e*) in place of (*e*, 2*e*). Here *C*₁(*z*; *N*) is the number of places 1, …, *N* after the ternary point where *z* has the digit 1.

3. Theorem 5 is a limitation for one method. Any argument that uses only the irrationality-measure (run-length) information about *e* cannot prove that 1 recurs in *e*, and cannot prove it for 2*e* either. For that method the leading constant 1 in front of log₂ *N* is optimal.

Evidence labels follow the project's convention. Theorems 1, 4 and 5 and Corollaries 2 and 3 are `Paper proof`. [`euler_check.py`](euler_check.py) is a `Finite certificate` and checks finitely many places only. The qualitative parts of Theorem 1 and Corollary 2 are already `Kernel-verified` as `ternary_outer_recurrence_iff` and `ternary_full_alphabet_iff` in `NormalityChecker/Phase56ClassicalRecurrence.lean` (pin `5a7a92ca`). This note has had no independent human or cross-model review. Cross-model AI review would not be independent human peer review either.

## Notation

For a real number *z* and an integer *i* ≥ 1, the *i*-th ternary digit after the point is

```math
d_i(z) = \lfloor 3 \{ 3^{i-1} z \} \rfloor \in \{0, 1, 2\},
```

where {·} is the fractional part. This is the reader `wordAt 3 1 z (i−1)` of the benchmark. The integer part plays no role. *C*₁(*z*; *N*) is the number of places *i* ≤ *N* with *d*ᵢ(*z*) = 1. A *run* is a maximal block of equal consecutive digits. *D*(*z*; *N*) is the number of places *i* < *N* with *d*ᵢ(*z*) ≠ *d*ᵢ₊₁(*z*), which is the number of runs that meet places 1…*N*, minus one. The digits 0 and 2 are called *outer*.

## 1. The doubling rule (exact)

**Theorem 1.** Let *z* be irrational and *i* ≥ 1. Then *d*ᵢ(2*z*) = 1 exactly when *d*ᵢ(*z*) is outer and the first outer digit of *z* after place *i* is the other outer digit, 2 − *d*ᵢ(*z*).

*Proof.* Put *f* = {3^(i−1) *z*}, which lies in (0, 1) and is irrational. Since {3^(i−1)·2*z*} = {2*f*}, we have *d*ᵢ(2*z*) = 1 if and only if {2*f*} lies in (1/3, 2/3), that is, if and only if *f* lies in (1/6, 1/3) ∪ (2/3, 5/6). The endpoints are excluded because *f* is irrational. Write τ = {3*f*}, so that *f* = (*d*ᵢ(*z*) + τ)/3. The digits of τ are *d*ᵢ₊₁(*z*), *d*ᵢ₊₂(*z*), …, and τ ≠ 1/2 = 0.111…₃.

* *f* lies in (1/6, 1/3) exactly when *d*ᵢ(*z*) = 0 and τ > 1/2. Because τ differs from 0.111…₃, τ > 1/2 means that the first digit of τ different from 1 is a 2.
* *f* lies in (2/3, 5/6) exactly when *d*ᵢ(*z*) = 2 and τ < 1/2. This means that the first digit of τ different from 1 is a 0.
* If *d*ᵢ(*z*) = 1, then *f* lies in [1/3, 2/3), which meets neither interval. ∎

**Corollary 2 (Phase 56 replay).** For irrational *z*, the digit 1 recurs in 2*z* if and only if both 0 and 2 recur in *z*. All three trits recur in *z* if and only if 1 recurs in both *z* and 2*z*.

*Proof.* By Theorem 1, each occurrence of 1 in 2*z* marks an outer digit of *z* whose next outer digit is the other one. Infinitely many such places therefore force infinitely many 0s and infinitely many 2s. Conversely, if 0 and 2 both recur, then the outer subsequence switches value infinitely often. The second statement follows from the first. ∎

**Corollary 3 (initialized quantity).** Let *x* = (*e* − 1)/2 and let β₁, β₂, … in {−1, 0, 1} be its balanced-ternary digits, with *R*ⱼ the nearest integer to 3^j *x* and βⱼ₊₁ = *R*ⱼ₊₁ − 3*R*ⱼ. Then βᵢ = *d*ᵢ(*e*/2) − 1 for every *i*. Consequently:

* *d*ᵢ(*e*) = 1 exactly when βᵢ ≠ 0 and the next nonzero β after place *i* has the opposite sign;
* **1 recurs in *e* if and only if both −1 and +1 recur among the balanced digits of (*e* − 1)/2.**

*Proof.* We have *e*/2 = *x* + 1/2 and 1/2 = Σ 3^(−j). Adding 1/2 to the balanced expansion of *x* raises every digit by one and gives an ordinary expansion with digits in {0, 1, 2}. It is the expansion of *e*/2 because *x* is irrational. Then apply Theorem 1 with *z* = *e*/2. ∎

So the middle-trit question for *e* is exactly a sign-recurrence question for the quantity whose Padé convergents are the initialized rows *a*ₖ/*Q*ₖ, with *a*ₖ = (*P*ₖ − *Q*ₖ)/2. Section 4 checks that identification. The middle-trit question for 2*e* is the same question for *e*/2 = *x* + 1/2 shifted one doubling up.

## 2. A combined count that must grow

**Lemma A (charging).** For irrational *z* and *N* ≥ 1,

```math
D(z; N) \le 2 C_1(z; N) + C_1(2z; N).
```

*Proof.* Take a boundary *i* < *N* with *d*ᵢ ≠ *d*ᵢ₊₁. If one of the two digits is 1, charge the boundary to that run of 1s. The run has at least one 1 among places 1…*N* and at most two boundaries, which accounts for the term 2*C*₁(*z*; *N*). Otherwise {*d*ᵢ, *d*ᵢ₊₁} = {0, 2}, and Theorem 1 gives *d*ᵢ(2*z*) = 1 at a place *i* ≤ *N*. Different boundaries give different places. ∎

**Lemma B (Diophantine input for *e*).** For all integers *p* and *q* ≥ 1,

```math
\left| e - \frac{p}{q} \right| > \frac{1}{(4 + \log_2 q)\, q^2}.
```

*Proof.* Reduce *p*/*q*, which can only increase the right side. If *p*/*q* is not a convergent of *e*, Legendre's theorem gives |*e* − *p*/*q*| ≥ 1/(2*q*²). If it is the convergent *p*ₙ/*q*ₙ, then |*e* − *p*ₙ/*q*ₙ| > 1/((*a*ₙ₊₁ + 2)*q*ₙ²). Hurwitz's expansion *e* = [2; 1, 2, 1, 1, 4, 1, 1, 6, …] gives *a*ₙ₊₁ ≤ 2(*n* + 2)/3, and *q*ₙ ≥ *F*ₙ₊₁ ≥ φ^(n−1). Therefore *a*ₙ₊₁ + 2 ≤ 4 + (2/3)·log₂ *q*ₙ / log₂ φ ≤ 4 + log₂ *q*ₙ (strict if *q*ₙ > 1). ∎

**Lemma C (runs).** Suppose a run of *e*, or of *e*/2, occupies places *n* + 1, …, *n* + *L*. Then

```math
L < n + \log_3 (20 + 6.34\, n).
```

*Proof.* If the run has digit *c*, then |3^n *z* − (*I* + *c*/2)| < 3^(−L) for some integer *I*. For *z* = *e* this gives |*e* − *p*/(2·3^n)| < 3^(−n−L). Lemma B with *q* = 2·3^n then gives 3^(L−n) < 4(5 + *n* log₂ 3). For *z* = *e*/2 the denominator is 3^n, and the bound 3^(L−n) < 2(4 + *n* log₂ 3) is smaller. ∎

**Theorem 4.** For *z* = *e* and for *z* = *e*/2, and every *N* ≥ 4,

```math
2 C_1(z; N) + C_1(2z; N) \ge D(z; N) \ge \lfloor \log_2 N - \log_2 \log_2 N \rfloor - 2 .
```

*Proof.* Let *t*ᵣ be the number of places before the *r*-th run, so *t*₁ = 0. Let *g*(*t*) = log₃(20 + 6.34*t*). Lemma C gives *t*ᵣ₊₁ < 2*t*ᵣ + *g*(*t*ᵣ). By induction *t*ᵣ ≤ *r*·2^r, because *g*(*r*·2^r) ≤ 2^(r+1) for every *r* ≥ 1. The certificate checks this inequality exactly for *r* ≤ 6, and it is clear beyond that. So every *r* with *r*·2^r < *N* indexes a run that meets places 1…*N*.

If the claimed right side is nonpositive there is nothing to prove. Otherwise take *r*₀ = ⌊log₂ *N* − log₂ log₂ *N*⌋ and *r* = *r*₀ − 1. Then *r*·2^r < log₂ *N* · (*N*/log₂ *N*)/2 < *N*. Hence at least *r*₀ − 1 runs meet places 1…*N*, and *D* ≥ *r*₀ − 2. Lemma A gives the first inequality. ∎

**Strengthening.** In fact $D(z; N)>\log_2(N/12)$ for both inputs. For every $r\ge1$, $20+6.34r2^r\le 9^{r+1}$ by induction (the left side grows by at most four). Thus $g(t_r)\le2r+2$ once $t_r\le r2^r$, and $2r+2\le2^{r+1}$ proves that preliminary induction too. Divide the recursion by $2^{r+1}$ and sum. Since $\sum_{r\ge1}(2r+2)2^{-r-1}=3$, one has $t_j<3\cdot 2^j$. The run containing place $N$ is number $D+1$, hence $N\le t_{D+2}<12\cdot2^D$. This improves the additive loss without choosing between the two multipliers.

**Consequences (exact quantifiers).**

* If the trit 1 occurs only finitely often in *e*, then *C*₁(2*e*; *N*) ≥ log₂ *N* − log₂ log₂ *N* − *O*(1). Here 2*e* has its middle trit recurring at least logarithmically.
* If the trit 1 occurs only finitely often in 2*e*, then *C*₁(*e*; *N*) ≥ ½ log₂ *N* − *O*(log log *N*).
* The pair (*e*/2, *e*) gives the same alternative with *e* in the second slot.

Each statement is a disjunction over two named numbers in one base. **It does not exhibit one fixed digit of *e*.** Under Brief §9 it does not meet the primary target. It quantifies the trivial irrationality dichotomy, and that dichotomy was the strongest valid implication before this note.

## 3. Limitation of the run-length method (Theorem 5)

Call an argument *run-length only* if the sole arithmetic input it uses about *z* is irrationality together with the conclusion of Lemma C. Two explicit irrational digit sequences satisfy that input with room to spare (*L* ≤ *n* + 2, including the first two ones in model 01).

* **Model 02.** Runs of 2, 0, 2, 0, … with lengths 1, 2, 4, 8, …, so *t*ᵣ = 2^(r−1) − 1. Then *C*₁(*z*; *N*) = 0 for all *N* and *C*₁(2*z*; *N*) = ⌊log₂ (*N* + 1)⌋, since the boundaries are exactly 2^r − 1 for r ≥ 1.
* **Model 01.** The digit 1 at places 2^r and 0 elsewhere. Then *C*₁(2*z*; *N*) = 0 and *C*₁(*z*; *N*) = ⌊log₂ *N*⌋ + 1.

**Theorem 5.** A run-length-only argument cannot prove that 1 recurs in *z*, because of model 02. It cannot prove that 1 recurs in 2*z*, because of model 01. It cannot improve the constant 1 in Theorem 4 to anything larger, because of model 02 and the deliberate-failure test with constant 1.5. Any fixed-digit result for *e* or 2*e* therefore needs arithmetic input about *e* beyond this run bound. Examples are the signed Padé remainder, overlapping-row parity or the actual Hurwitz quotients in the gaps. ∎

This is a statement about one method only. A model does not show that *e* behaves like it.

## 4. Challenge to the Phase 66–68 surrogates

* **Initialization.** The certificate confirms the following for every *k* < 120:
  * *P*ₖ*Q*ₖ₋₁ − *P*ₖ₋₁*Q*ₖ = 2(−1)^(k+1);
  * *P*ₖ and *Q*ₖ are both odd;
  * *Q*ₖ mod 3 follows the period (1, 1, 1, 2, 2, 2);
  * *a*ₖ*Q*ₖ₋₁ − *a*ₖ₋₁*Q*ₖ = (−1)^(k+1), and for *k* ≥ 2, *a*ₖ is the least residue of (−1)^(k+1)*Q*ₖ₋₁⁻¹ mod *Q*ₖ (Phase 68 A1);
  * *a*ₖ/*Q*ₖ is exactly the *k*-th convergent of (*e* − 1)/2 = [0; 1, 6, 10, 14, 18, …] for *k* < 38.

  So the rows are the actual convergents of the initialized number. A surrogate that changes the multiplier, the inverse or the offset is a different real number, and by Corollary 3 a different sign question.
* **Phase 67 separated windows and finite-row freedom.** These remain decisive against any proof built only from finitely many rows or density-below-one windows. Theorem 5 is the rigorous form of the same phenomenon at the irrationality-measure level. The models satisfy every run constraint that *e* satisfies, yet omit the target trit.
* **Signed sum.** In `Phase68.Sign.unbounded_iff_recurs`, *V*ₙ − |*S*ₙ| is unbounded exactly when 1 recurs, with *V*ₙ − |*S*ₙ| ≥ √3 ⌊*C*₁(*y*; *N*)/2⌋. For *y* = 2*e* this means: if 1 is eventually absent from *e*, then the minority sign mass for 2*e* is at least (√3/2)(log₂ *N* − log₂ log₂ *N*) − *O*(1). That is a divergent minority mass, as §9.2 asks, but only on that branch of the disjunction.
* **Multiplicative orders (G).** These were not revisited, and the Phase 68 verdict of no gain stands.

## 5. Where the proof stops, and the next lemma

The missing implication is the following. No current argument separates the two branches of Theorem 4 for the actual *e*: one where *e* is eventually in {0, 2}, and one where *e* is eventually in {0, 1} or in {1, 2}.

**Recommended one lemma (Phase 70).** Show that the balanced digits of *x* = (*e* − 1)/2 cannot be eventually nonnegative. Equivalently, show that *e*/2 is not eventually in {1, 2}, and use the symmetric statement for {0, 1}. In row form: show that infinitely many indices *k* have the signed remainder *Q*ₖ*x* − *a*ₖ of opposite sign to the tail predicted by an all-nonnegative continuation, at a depth 2·3^(m+h) ≤ *Q*ₖ*Q*ₖ₊₁ that the alternating determinant certifies.

*Falsification test.* Models 01 and 02 and their (*x* + 1/2)-shifts must fail any proposed lemma. A lemma that holds for model 01 has not used arithmetic of *e*. Then run [`euler_check.py`](euler_check.py) with the lemma's predicate added for all *k* < 120.


## Reproduction

```
python3 -I euler_check.py 20000      # exit 0, prints RESULT: PASS
```

The checker covers:

* Theorem 1 at places 1…20000 for *e*/2 → *e* and *e* → 2*e*, using independent enclosures of each number;
* Corollary 3 at places 1…3000;
* Lemma A and Theorem 4 for every *N* ≤ 20000;
* Lemma C for every complete run, and Lemma B on 299 convergents;
* the Padé identities;
* both models, the induction step and the claim max{*r* : *r*·2^r < *N*} ≥ *r*₀ − 1 for *N* < 2^16.

It also contains two deliberate failures, and both are detected. One corrupts a digit of *e*. The other is the constant-1.5 claim. All of these are finite checks, and none is evidence for an infinite tail.

| File | SHA-256 |
|---|---|
| `euler_check.py` | `76574aa696f8c38ffbb926928e84638665a3e79e622f11af22df68f83f0a5d97` |
| `hail-run20000.log` | `4703b825c515906065ac898bf4d1a84ca18c4e0e78f1cbd8e728749fa6e15f42` |

**Prior art and novelty.** Theorem 1 and Corollary 2 are the repository's Phase 56 results, now with exact per-place form. Lemma B is classical: Hurwitz's continued fraction, and Davis's sharper constant for *e*. The logarithmic run growth for *e* in every base is essentially GF-501's finite-μ corollary. What is new here is the combined middle-trit charge in Lemma A, its explicit form in Theorem 4, the balanced-digit form of Corollary 3 for the Padé initialization, and the optimality and limitation in Theorem 5. These are modest consequences, and none of them changes a benchmark.
