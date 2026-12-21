# Phase 81 · Wave 1 · Independent adversarial reconstruction of Package A

*Independent challenge for [the block packet](../../docs/phase81-blocks.md) (Package A) and [the dispatch](../../docs/phase81-dispatch.md#a--one-selection-per-block). I wrote it at base commit `9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a` (tree `0076eecae3c80de586a741cadef2c5a9de17d09a`) **before seeing any builder output**. Inputs: `AGENTS.md`, the two Phase 81 documents, [Phase 80 Selector](../../notes/phase80/Selector/README.md) (LS-25/LS-26), [Phase 80 Costs](../../notes/phase80/Costs/README.md) (LS-27) and [Phase80SelectorWindow.lean](../../NormalityChecker/Phase80SelectorWindow.lean). The reviewer was Anthropic Opus 5.5 running in Claude Code. **Cross-model review is not independent human peer review.** None of the reasoning below is kernel-verified. The Hail replay in §9 is a **Finite certificate** of finite identities and inequalities only. It certifies no limit, no almost-sure event and no normality statement. No benchmark status changes.*

## 0. Verdict

**Overall: the main claim of Package A survives reconstruction.** The claim is that one uniform slot per full block gives a single selector *D* with *y* − *U*(*D*) absolutely normal for every *y* in a fixed compact *C* of upper box dimension zero, at the packet's cost. On the rapid-decay set *C*<sub>γ</sub> the cost is Θ(*X*/log *X*) at **every** real cutoff, **for every outcome**, in every integer base. The count is deterministic up to ±1. I found no obstruction to the main theorem. I did find five traps or gaps that the builder must handle explicitly (§8). Two of them are genuine gaps in the packet's wording: the A–B coupling sums differ by a deterministic set, and the Ψ cost needs an extra monotonicity hypothesis on *g*. The cost Θ(*X*/log *X*) is also a **floor of the block method**. This method cannot reach anything smaller, in particular not LS-23's log-log lower bound.

| # | Claim (packet locator) | Verdict | Earliest issue / strongest surviving form | Evidence here |
|---|---|---|---|---|
| A-1 | Cuts *B*<sub>*n*</sub>, *l*<sub>*n*</sub> = *B*<sub>*n*</sub> − 2*K*, *u*<sub>*n*</sub> = *B*<sub>*n*</sub> + *K*, θ<sub>*n*</sub> ∈ [0,2); removal of boundary starts, O<sub>*b*</sub>(*r*+*K*+1) (Moving block, item 1) | **PASS** | Every removed start has floor(*x*) ≤ *N*+*r*+2*K*. The top remainder is never inside (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] once *K*+2*w* < *r*+3 | Paper proof; Finite certificate §2 |
| A-2 | Taylor truncation at *u*<sub>*n*</sub> costs O<sub>*h*</sub>(3<sup>−*K*</sup>) | **PASS** | The scaled tail is at most 18·3<sup>−*K*</sup>, uniformly in *b* | Paper proof |
| A-3 | The window holds a whole fresh block for *w* = max(1,⌊*K*/3⌋) (item 2) | **PASS** | Every alignment works iff *K* ≥ 2*w* − 1, so ⌊*K*/3⌋ has a factor 3/2 to spare. There are at least 2 full blocks once *K* ≥ 6 | Paper proof; Finite certificate §1 |
| A-4 | 1/*m* → 1/*x* costs *o*(1) and the factor is 6*hd* (item 3) | **PASS (eventual)** | The total error is ≤ (44/7)·54|*hd*|(9<sup>*K*</sup>/8)(*r*+2*K*+2)/*N*. This needs the start removal (else *m* ≥ *N*/2 doubles the constant). It is **not** small at *r* = 12 (bound 1.16) | Paper proof; Finite certificate §3 |
| A-5 | Fixed-*I* second moment ≪ *NK*<sup>3/2</sup> | **PASS, uniform in *I*** | The constant is *C*<sub>*b*</sub>(*NK*<sup>3/2</sup> + \|*hd*\|*KN*), by the absolute-exponent derivative bound and 9<sup>*K*</sup> ≤ √*N* | Paper proof; mesh parameters Finite certificate §8 |
| A-6 | Moving interval by *J*-grid rounding, *r* → ∞ before *J* | **PASS; strengthened** | Since A-5 is uniform in *I*, *J*<sub>*r*</sub> = ⌈*K*<sup>1/8</sup>⌉ is allowed. This gives Σ\|*M*<sub>*n*</sub>(*d*)\| = O<sub>*b,h,d*</sub>(*NK*<sup>−1/8</sup>) explicitly. No double limit is needed | Paper proof; Finite certificate §4 |
| A-7a | One uniform slot per block | **PASS** | The conditional block factor is exactly *M*<sub>*n*</sub>(−1) | Paper proof; Finite certificate §6 |
| A-7b | First slot chosen deterministically | **OBSTRUCTION (to the method and to the universal rule)** | \|E *Z*<sub>*n*</sub>\| = 1. A diagonal singleton {*U*(*D*<sub>first</sub>)} defeats the rule (§3.2) | Paper proof |
| A-7c | One Bernoulli(1/*w*) draw per block in expectation | **OBSTRUCTION (to the method)** | Every conditional mean has modulus ≥ (1−2/*w*)<sup>⌊3*K*/2⌋+1</sup>, which tends to e<sup>−9</sup>. Exact example: uniform mean 0, Bernoulli modulus 5/16 | Paper proof; Finite certificate §7 |
| A-8 | Block filtration ℱ<sub>*t*</sub>: measurability, conditional independence, factorization | **PASS** | Only under **whole-block** revelation. An index-wise filtration with a slotwise 1/*w* product is false (exact control) | Paper proof; Finite certificate §6 |
| A-9 | *u*<sub>*n*−8*K*</sub> ≤ *l*<sub>*n*</sub> from α ≥ log<sub>3</sub> 2 | **PASS, every *b* ≥ 2 and every *K* ≥ 1** | The gap is > 8*K*α − 2 ≥ 5.04*K* − 2 ≥ 3*K*. **Trap:** in base 3 with the even *B* convention, spacing 3*K* fails for odd *K* at an odd overlap index. 3*K*+1 works | Paper proof; Finite certificate §2 |
| A-10 | Azuma–Hoeffding all-prefix bound, base 3 and all *b* including 2 | **PASS** | P ≤ 4(2*N*/α+1)·exp(*H*<sub>*r*</sub> − ε²*N*/(1024*K*)). The prefactor O(*N*) suffices, so the packet's O<sub>*b*</sub>(*NK*) is harmless | Paper proof |
| A-11 | Net extension, tail restoration, Borel–Cantelli, incomplete prefixes | **PASS** | The result is uniform in *y* ∈ *C* for each fixed (*b*,*h*). There is **no** uniform rate in *b* or *h* (§4.4) | Paper proof |
| A-12 | Theorem A for the block law (target A) | **PASS (reconstructed)** | §5 states it with all hypotheses | Paper proof (reconstruction; awaiting Wave 2) |
| A-13 | All-prefix count for A | **PASS, deterministic** | *d*<sub>*D*</sub>(*X*) ≤ (3/2)√*X* + *X*/(2*w*<sub>⌊*r*/2⌋</sub>) + 2 and *d*<sub>*D*</sub>(*X*) ≥ *X*/(9*w*<sub>*r*−1</sub>) − 1, for **every** outcome. The packet's "+*r*" is not needed for A | Paper proof; Finite certificate §5 |
| A-14 | O(*X*/log *X*) on *C*<sub>γ</sub>, every prefix, every base | **PASS; sharp for the method** | Θ(*X*/log *X*) surely for the count, with normality almost surely. Any schedule of this method costs ≥ *c**X*/log *X* (§6.3) | Paper proof; Finite certificate §5 |
| A-15 | Ψ and carry-over Ψ with *K*<sub>*r*</sub> ≍ *L*/*g*(*L*) | **PASS with GAP** | The cost is O(*X*·*g*(*L*(*X*)−1)/*L*(*X*)). To write it as O(*X**g*(*L*)/*L*), **add "*g* nondecreasing"**: *t*/*g*(*t*) nondecreasing alone points the wrong way. The method never gives O(*X*/*L*) | Paper proof |
| A-16 | Coupling: A = position of label 0 in B | **GAP** | The sums are **not** identical. *U*(*D*<sub>0</sub><sup>B</sup>) = *U*(*D*<sub>A</sub>) + 2/3 + Σ<sub>*r*</sub> *a*<sub>ρ<sub>*r*</sub></sub>, a deterministic set. Repair: apply A to *C* ∪ (*C* − δ<sub>0</sub>) | Paper proof |
| A-17 | Effectiveness (dispatch A.4) | **Not assessed beyond scope** | Rapid-decay schedule: explicit. Conditional-mean rate: explicit. Existence: almost sure only. No deterministic extraction was checked | — |

## 1. Notation and the law, as reconstructed

𝒪 is the set of positive odd integers, *a*<sub>*m*</sub> = 2/(*m*·3<sup>*m*</sup>), *U*(*D*) = Σ<sub>*m*∈*D*</sub> *a*<sub>*m*</sub> and *e*(*t*) = exp(2π*it*). Index shell *r* ≥ 1 is [*N*, 3*N*) with *N* = 3<sup>*r*</sup>. It holds exactly *N* odd integers, *m* = *N* + 2*s* for 0 ≤ *s* < *N*. Write *K* = *K*<sub>*r*</sub> (nondecreasing integers tending to infinity, ≤ *r*/4 eventually) and *w* = *w*<sub>*r*</sub> = max(1, ⌊*K*/3⌋). Then *w*<sub>*r*</sub> is nondecreasing, and checker §5 checks this for the rapid-decay schedule. Full block *j* of shell *r*, for 0 ≤ *j* < ⌊*N*/*w*⌋, is the set of slots *s* ∈ [*jw*, (*j*+1)*w*). The remainder consists of the top *N* mod *w* slots.

**A law.** For each shell *r* ≥ 1 and each full block, one slot is chosen uniformly, independently over all blocks of all shells. Remainders and *m* = 1 are never chosen (1 lies in no shell *r* ≥ 1). For a shell with *w* = 1 every slot is chosen deterministically. On *C*<sub>γ</sub> with *K*<sub>*r*</sub> = max(3,⌊*r*/4⌋) this holds for every *r* ≤ 23. That is a finite initial segment and adds only a rational to *U*(*D*).

**Moving window** (fixed *b* ≥ 2, *h* ≠ 0). α = log<sub>3</sub> *b* ≥ log<sub>3</sub> 2 > 0.6309, *x* = α*n*, and the observation shell is *N* ≤ *x* < 3*N*. It contains at most 2*N*/α + 1 ≤ 3.17*N* + 1 integers *n*. *B*<sub>*n*</sub> = 2⌊(*x*−*r*)/2⌋ is even, θ<sub>*n*</sub> = *x* − *r* − *B*<sub>*n*</sub> ∈ [0,2), *l*<sub>*n*</sub> = *B*<sub>*n*</sub> − 2*K* and *u*<sub>*n*</sub> = *B*<sub>*n*</sub> + *K*. Exact arithmetic: ⌊(*x*−*r*)/2⌋ = ⌊(⌊*x*⌋−*r*)/2⌋, and ⌊*x*⌋ = max{*k* : 3<sup>*k*</sup> ≤ *b*<sup>*n*</sup>}. So *B*<sub>*n*</sub> + *r* ≤ ⌊*x*⌋ ≤ *B*<sub>*n*</sub> + *r* + 1, and the checker uses only integer comparisons. Phase80SelectorWindow.lean uses the same *B* (`windowBase`) and proves `windowBase_cut_nesting` (gap ≥ 3*K* at step 8*K*α for α > 1/2).

## 2. The moving block (packet, *The moving block*)

### 2.1 Cuts, removals and remainders (A-1, A-2)

* **Cut ranges.** *l*<sub>*n*</sub> > *x* − *r* − 2 − 2*K* ≥ *N* − *r* − 2*K* − 2 ≥ *N*/2 once *N* ≥ 2(*r*+2*K*+2). *u*<sub>*n*</sub> ≤ *x* − *r* + *K* < 3*N* − *r* + *K* ≤ 3*N* for *K* ≤ *r*. Both are checked exactly for every observation in checker §2.
* **Retained slots.** These are *m* = *B*<sub>*n*</sub> − (2*i*+1) for 0 ≤ *i* < *K*. They are exactly the *K* odd integers in (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>), because *l*<sub>*n*</sub> is even (Lean `retained_of_even`, `card_retained_windowBase`).
* **Removed starts.** Remove *n* when the lowest retained slot *B*<sub>*n*</sub> − 2*K* + 1 is below *N*. Since *B*<sub>*n*</sub> > *x* − *r* − 2, this forces *x* < *N* + *r* + 2*K* + 1, so at most (*r*+2*K*+1)/α + 1 starts are removed. checker §2 checks the ratio exactly: at most 1.4118·(*r*+2*K*+1) over all tested (*r*, *b*, *K*). Charge each removed start with modulus 1 in **every** prefix sum. Over shells 1…*R* the total is O(*R*²) = *o*(*M*), and the last incomplete shell is included.
* **The top boundary is never crossed.** Retained slots are < *B*<sub>*n*</sub> ≤ *x* − *r* < 3*N* − *r*. The remainder starts at index ≥ 3*N* − 2*w* + 2. Then *u*<sub>*n*</sub> ≤ 3*N* − 1 − *r* + *K* < 3*N* − 2*w* + 2 whenever *K* + 2*w* < *r* + 3, which holds for *K* ≤ *r*/4. So the window (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] never meets a remainder of shell *r*. The remainder of shell *r*−1 can only be met by removed starts. Remainders are never chosen anyway, but this matters for B.
* **Truncation.** The scaled tail satisfies *b*<sup>*n*</sup>·Σ<sub>*m*>*u*</sub> *a*<sub>*m*</sub> ≤ 3<sup>*x*−*u*</sup>/(*u*+1) (Lean `tailSum_bounds`). With *x* − *u*<sub>*n*</sub> = *r* + θ − *K* < *r* + 2 − *K* and *u*<sub>*n*</sub> + 1 ≥ *N*/2, this is ≤ 18·3<sup>−*K*</sup>. The phase error is ≤ 36π\|*h*\|3<sup>−*K*</sup>, uniformly in *b*, *y* and history. It is O(*N*3<sup>−*K*</sup>) = *o*(*N*) per shell **only because *K* → ∞**. Bounded *K* fails.

### 2.2 Room for a fresh block (A-3)

Take a run of *K* consecutive odd slots and the block grid of width *w*. If the run starts *o* slots after a block start (0 ≤ *o* < *w*), the first block inside it starts at relative position *w* − *o* (or 0 when *o* = 0). The worst case *o* = 1 needs *K* ≥ (*w*−1) + *w*. So **every alignment contains a full block iff *K* ≥ 2*w* − 1**. checker §1 checks this iff exactly for all *K* ≤ 400 and *w* ≤ *K*+1. As a negative control, *w* = ⌊(*K*+3)/2⌋ fails for all 399 values *K* = 2…400. With *w* = max(1,⌊*K*/3⌋) we get 2*w* − 1 ≤ 2*K*/3 − 1 < *K*, and the run contains at least 2 full blocks once *K* ≥ 6. The chosen block lies inside the retained run. So it starts strictly above *l*<sub>*n*</sub> and ends at *B*<sub>*n*</sub> − 1 < *u*<sub>*n*</sub>, and it is a full block of shell *r* (not the remainder). Its *i*-values *I*<sub>*n*</sub> form an interval of *w* consecutive integers in [0, *K*). The deterministic rule "smallest first index" corresponds to the largest *i*-values. checker §2 checks all of this on 534,109 retained observations. **Why ⌊*K*/3⌋ rather than ⌊(*K*+1)/2⌋:** only for the constants (*w* ≥ *K*/6 is used in §2.5). Containment alone would allow *w* ≤ (*K*+1)/2.

### 2.3 Model frequency, factor 6 and the 1/*m* error (A-4)

For *m* = *B* − (2*i*+1) we have *b*<sup>*n*</sup>/3<sup>*m*</sup> = 3<sup>2*i*+1</sup>·3<sup>*r*+θ</sup>. Hence

~~~math
\frac{2hd\,b^n}{m\,3^m}=\frac{6hd\,9^i\,3^{\theta}N}{m},\qquad
\frac{6hd\,9^i\,3^{\theta}N}{x}=6hd\,9^i\,t_n,\quad t_n=3^{\theta_n}/v_n .
~~~

The factor 6 is 2 (Taylor) × 3 (odd exponent 2*i*+1). checker §3 checks the identity exactly on nine terms. After start removal, *m*, *x* ≥ *N* and \|*x* − *m*\| ≤ *r* + 2*K* + 2. So the error per term is ≤ 2π·54\|*hd*\|9<sup>*i*</sup>(*r*+2*K*+2)/*N*, and summed over *i* < *K*

~~~math
\sum_{i<K}\bigl|e(\cdot/m)-e(\cdot/x)\bigr|\le \tfrac{44}{7}\cdot 54\,|hd|\,\frac{9^K}{8}\cdot\frac{r+2K+2}{N}\le C|hd|\,\frac{r+2K+2}{\sqrt N}
~~~

using 9<sup>*K*</sup> ≤ √*N* ⇔ 4*K* ≤ *r*. This bounds even the *undivided* sum, so after division by *w* it is uniform over starts, over *I*<sub>*n*</sub> and over any finite set of *d*. **Edge:** with *K* = max(3,⌊*r*/4⌋) the bound is 1.16 at *r* = 12, 0.023 at *r* = 20 and 7.5·10<sup>−7</sup> at *r* = 40 (checker §3). The claim is eventual. Without start removal one only has *m* ≥ *N*/2, which doubles the bound but remains valid.

### 2.4 Fixed-interval second moment (A-5)

Write *c* = 6*hd* ≠ 0 and *F*<sub>*I*</sub>(*T*) = Σ<sub>*i*∈*I*</sub> *e*(*c*9<sup>*i*</sup>*T*) for an interval *I* ⊆ [0, *K*). The frequencies *c*9<sup>*i*</sup> are distinct nonzero integers, so ∫ over any unit interval of \|*F*<sub>*I*</sub>\|² equals \|*I*\|. The range of *t* is (1/3, 9), so ∫<sub>1/3</sub><sup>9</sup> \|*F*<sub>*I*</sub>\|² ≤ 9\|*I*\|.

*Residue mesh.* Let *Q* = ⌊√*N*⌋. Dirichlet's theorem gives 1 ≤ *q* ≤ *Q* and *a* ∈ ℤ with \|*q*α − 2*a*\| ≤ 2/*Q*. On *n* = *d*<sub>0</sub> + *qk* the *v*-step is Δ = α*q*/*N*. θ is the representative in [0,2) of *c*<sub>0</sub> + *Av*, with *A* = (α − 2*a*/*q*)*N*/α (exact: *c*<sub>0</sub> + *Av* = *x* − *r* − 2*ak*). Hence *q*\|*A*\| ≤ 2*N*/(*Q*α) and *q*(1+\|*A*\|) ≤ (1 + 2√*N*/(α*Q*))√*N* = O<sub>*b*</sub>(√*N*). checker §8 certifies this with 120-digit arithmetic for *b* ∈ {2,5,6,7,10,12} and 4 ≤ *r* ≤ 40, using convergents of α/2. The largest normalized value is 3.13, at *b* = 2. For *b* a power of 3, α is an integer, *A* = 0 and θ is constant, so no stationary point occurs.

*Integral, uniformly in the offset.* *T*(*v*) = 3<sup>θ(*v*)</sup>/*v* and *T*′ = *T*·*g* with *g* = *A*ln 3 − 1/*v*, *g*′ = 1/*v*² ≥ 1/9. There are at most \|*A*\| + 2 resets.
* If \|*A*\| ≥ 2, then \|*g*\| ≥ 1.0986\|*A*\| − 1 ≥ \|*A*\|/2. Each monotone piece costs ≤ (6/\|*A*\|)·9\|*I*\|, for a total of O(\|*I*\|).
* If \|*A*\| < 2, the set \|*g*\| < *K*<sup>−1/2</sup> is an interval of length ≤ 18*K*<sup>−1/2</sup> and contributes ≤ 18\|*I*\|²*K*<sup>−1/2</sup>. Off it there are O(1) pieces with \|*T*′\| ≥ *K*<sup>−1/2</sup>/3, contributing O(\|*I*\|*K*<sup>1/2</sup>).
* Either way ∫<sub>1</sub><sup>3</sup> *G* ≤ *C*(\|*I*\|*K*<sup>1/2</sup> + \|*I*\|²*K*<sup>−1/2</sup>) ≤ *C**K*<sup>3/2</sup>, with *C* absolute and **independent of *I***.

*Variation.* On smooth pieces, \|*G*′\| ≤ 2\|*F*<sub>*I*</sub>\|·2π\|*c*\|\|*T*′\|Σ<sub>*i*∈*I*</sub> 9<sup>*i*</sup> ≤ *C*\|*c*\|*K*(1+\|*A*\|)9<sup>*K*</sup>. Here **max *I* ≤ *K* − 1 is used, not the length of *I***. Rewriting *F*<sub>*I*</sub>(*T*) = *F*<sub>[0,\|*I*\|)</sub>(9<sup>min *I*</sup>*T*) and bounding by the relative exponent would hide a factor 9<sup>min *I*</sup> in the frequency. That factor depends on the moving left endpoint, which is exactly what the packet forbids. Each reset adds ≤ \|*I*\|² ≤ *K*².

*Sum over residues.* Σ<sub>*k*</sub> *G*(*v*<sub>*k*</sub>) ≤ Δ<sup>−1</sup>∫*G* + Var(*G*) + 3*K*². Summing over the *q* residues uses *q*/Δ = *N*/α:

~~~math
\sum_{N\le\alpha n<3N}|F_I(t_n)|^2\le \frac{C N K^{3/2}}{\alpha}+C|c|K9^K q(1+|A|)+3qK^2(1+|A|)
\le C_b\bigl(NK^{3/2}+|hd|\,KN\bigr),
~~~

using 9<sup>*K*</sup> ≤ √*N*. This is ≪<sub>*b,h,d*</sub> *NK*<sup>3/2</sup>, **uniformly over all intervals *I* ⊆ [0,*K*)**, as the packet asks. The dependence on *b* is mild (through 1/α and 2/α). The variation error is O(*K*·9<sup>*K*</sup>/√*N*) per normalized mesh, as stated in the packet. Checker §9 gives a floating-point illustration at *r* = 12, which is **not** a certificate. The normalized maxima there are 0.39–1.83, and the full-window sum is ≈ (2/α)·*NK*, matching the orthogonality heuristic.

### 2.5 Cancellation for the moving block (A-6)

Fix *J* ≥ 1. Use the grid *g*<sub>*j*</sub> = ⌊*jK*/*J*⌋ for 0 ≤ *j* ≤ *J*, whose step is ≤ ⌈*K*/*J*⌉. Round *I*<sub>*n*</sub> = [*a*, *a*+*w*) **inward** to Ĩ<sub>*n*</sub> = [min grid ≥ *a*, max grid ≤ *a*+*w*), and take Ĩ<sub>*n*</sub> = ∅ if that is empty. The loss \|*I*<sub>*n*</sub> ∖ Ĩ<sub>*n*</sub>\| is ≤ min(*w*, 2⌈*K*/*J*⌉). The empty case counts as a total loss of *w* ≤ 2⌈*K*/*J*⌉. There are at most (*J*+1)(*J*+2)/2 rounded intervals, including ∅. checker §4 checks all three facts on 234,775 cases with 6 ≤ *K* ≤ 240. By Cauchy–Schwarz and A-5, with #*n* ≤ 4*N* and *w* ≥ *K*/6:

~~~math
\sum_n\Bigl|\frac1w\sum_{i\in I_n}e(c9^it_n)\Bigr|
\le\frac{\sqrt{4N}}{w}\Bigl(\sum_{\tilde I}\sum_n|F_{\tilde I}(t_n)|^2\Bigr)^{1/2}+4N\,\frac{2\lceil K/J\rceil}{w}
\le C_{b,h,d}\bigl(J\,N K^{-1/4}+N/J+N/K\bigr).
~~~

Taking *r* → ∞ first and then *J* → ∞ gives *o*(*N*), as the packet proposes. **Strengthening:** the constant in A-5 does not depend on *I*, so *J* may depend on *r*. With *J*<sub>*r*</sub> = ⌈*K*<sub>*r*</sub><sup>1/8</sup>⌉,

~~~math
\sum_{n\ \text{retained}}|M_n(d)|=O_{b,h,d}\bigl(N K^{-1/8}\bigr)+o(N)\quad(\text{the }o(N)\text{ from §2.3}),
~~~

an explicit rate. It is uniform over the deterministic block rule and over any fixed finite list of nonzero *d*. **Why rounding is needed:** a union over all ≤ *K* positions of *I*<sub>*n*</sub> would give only O(*NK*<sup>1/4</sup>) and fail. A maximal inequality is not needed.

## 3. Three ways to spend one unit of occupancy (A-7)

### 3.1 Uniform slot (the packet's law)

Condition on ℱ<sub>*l*<sub>*n*</sub></sub> (§4). The distinguished block β is independent of that σ-field and uniform, and its contribution is *e*(−*hb*<sup>*n*</sup>*a*<sub>*m*<sub>β</sub></sub>). Its conditional mean is exactly (1/*w*)Σ<sub>*m*∈*J*<sub>*n*</sub></sub> *e*(−2*hb*<sup>*n*</sup>/(*m*3<sup>*m*</sup>)) = *M*<sub>*n*</sub>(−1). The other fresh blocks in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] contribute factors of modulus ≤ 1. So \|E[*Z*<sub>*n*</sub> \| ℱ<sub>*l*<sub>*n*</sub></sub>]\| ≤ \|*M*<sub>*n*</sub>(−1)\| for every history and every *y*. Averaging over the slot averages *w* phases, and the mean of *w* unit vectors can vanish. A single draw suffices.

### 3.2 First slot deterministically: obstruction

Without randomness, *Z*<sub>*n*</sub> is ℱ-measurable and \|E[*Z*<sub>*n*</sub> \| ·]\| = 1, so the cancellation mechanism is void. The rule also fails as a universal rule, by a diagonal argument. The schedule depends on *C* only through *H*<sub>*r*</sub>, and every singleton has *H*<sub>*r*</sub> = 0. So the default schedule, and with it *D*<sub>first</sub>, is the same set for every singleton. For *C* = {*U*(*D*<sub>first</sub>)} the point *y* − *U*(*D*<sub>first</sub>) = 0 is not normal. Whether −*U*(*D*<sub>first</sub>) is normal, i.e. the case *C* = {0}, is a separate deterministic problem that this method does not touch. The uniform law avoids the diagonal because, for any fixed *y*, the event "*D* is the specific bad set" has probability 0. A random choice is essential and cannot be replaced by a fixed rule.

### 3.3 One Bernoulli(1/*w*) draw per block in expectation: obstruction to the method

With independent bits *p*<sub>*m*</sub> = 1/*w*, each factor obeys \|1 − *p* + *pe*(*z*)\| ≥ 1 − 2*p*. The window (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] has length 3*K* and so at most ⌊3*K*/2⌋+1 odd slots. Hence

~~~math
\bigl|\mathbb E[Z_n\mid\mathcal F_{l_n}]\bigr|\ \ge\ (1-2/w)^{\lfloor 3K/2\rfloor+1}\ \longrightarrow\ e^{-9}\quad(w=\lfloor K/3\rfloor),
~~~

uniformly in *n*. The sum of conditional means can therefore be ≍ *N* for every history, and the method gives nothing. The cause is the empty outcome: it has probability ≈ e<sup>−1</sup> per block and contributes phase 1. Exact example (checker §7): for the phases *k*/4, *k* = 0…3, the uniform mean is 0 but the Bernoulli(1/4) product has modulus exactly 5/16. checker §7 certifies the bound ≥ 1.78·10<sup>−5</sup> for 10 ≤ *w* ≤ 300 and *K* ∈ {3*w*, 3*w*+1, 3*w*+2}. To recover decay, Bernoulli needs *pK* → ∞, i.e. cost *X*·*pK*/*K* with a diverging extra factor. This is the LS-27 / BA-315 floor ω(*X*/ln *X*) for independent-bit laws. Sampling without replacement removes exactly this factor. These are obstructions to methods, not disproofs of any normality statement.

## 4. Filtration, martingale and concentration (A-8 – A-11)

### 4.1 The block filtration

ℱ<sub>*t*</sub> = σ(the entire draw of every block whose first index is ≤ *t*), with *t* ∈ ℤ, over all shells. It increases in *t*. All blocks are independent, so blocks with first index > *t* are jointly independent of ℱ<sub>*t*</sub>.

* *Measurability.* *Z*<sub>*n*</sub>(*y*) = *e*(*hb*<sup>*n*</sup>(*y* − *U*<sub>*u*<sub>*n*</sub></sub>(*D*))) is ℱ<sub>*u*<sub>*n*</sub></sub>-measurable, because each chosen *m* ≤ *u*<sub>*n*</sub> lies in a block with first index ≤ *m* ≤ *u*<sub>*n*</sub>.
* *Factorization.* The blocks with first index ≤ *l*<sub>*n*</sub>, including one that straddles *l*<sub>*n*</sub>, are known. The blocks with first index in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] are independent, and a block that straddles *u*<sub>*n*</sub> enters only through its slots ≤ *u*<sub>*n*</sub>. By Fubini,

~~~math
\mathbb E[Z_n\mid\mathcal F_{l_n}]=e\bigl(hb^n(y-U^{\rm known})\bigr)\prod_{\beta:\ l_n<\min\beta\le u_n}\frac1{|\beta|}\sum_{m\in\beta}e\bigl(-hb^na_m\mathbf 1[m\le u_n]\bigr),
~~~

a version defined for all histories and all *y*. checker §6 checks this identity exactly with formal characters (rational phases mod 1) in a straddling fixture: base 2, *n* = 60, *h* = 1, *y* = 1/7, blocks {11,13,15}, …, {29,31,33}, *l* = 14, *u* = 26. It holds on all histories.
* **Negative control 1 (index filtration).** Reveal σ(1[*m* chosen] : *m* ≤ *l*) instead, and treat the remaining slots as independent Bernoulli(1/*w*). The predicted conditional mean is then wrong on 3/3 histories. Inside a straddling block, the revealed part determines whether the upper part can still be chosen. **Use whole-block revelation.**
* **Negative control 2 (overlapping cuts).** If *u*<sub>prev</sub> > *l*<sub>*n*</sub> and some block starts in (*l*<sub>*n*</sub>, *u*<sub>prev</sub>], then ℱ<sub>*u*<sub>prev</sub></sub> reveals part of the fresh randomness of *n*. *W*<sub>*n*</sub> = *Z*<sub>*n*</sub> − E[*Z*<sub>*n*</sub> \| ℱ<sub>*l*<sub>*n*</sub></sub>] is then not centered given ℱ<sub>*u*<sub>prev</sub></sub>. The fixture with *u*<sub>prev</sub> = 18 changes the conditional mean on 9/9 histories.

### 4.2 Nesting (A-9)

*B*<sub>*n*+*s*</sub> − *B*<sub>*n*</sub> > α*s* − 2. At *s* = 8*K* and α ≥ log<sub>3</sub> 2 this exceeds 5.047*K* − 2 ≥ 3*K* for every *K* ≥ 1, so *u*<sub>*n*</sub> ≤ *l*<sub>*n*+8*K*</sub> and ℱ<sub>*u*<sub>*n*</sub></sub> ⊆ ℱ<sub>*l*<sub>*n*+8*K*</sub></sub>. This holds for **every** *b* ≥ 2, including *b* = 2, with no "eventually". The smallest exact gap ratio observed is 4 (checker §2). **Trap:** in base 3 with the even *B* convention, spacing 3*K* is **not** enough. For odd *K* the gap can be 3*K* − 1, and the overlap index *u*<sub>*n*</sub> = *l*<sub>*n*+3*K*</sub> + 1 is then odd. checker §2 finds 18,935 such failures, all at odd overlap indices. LS-25 used the odd center *n* − *r* with spacing 3*K*, and that equality *u*<sub>*n*−3*K*</sub> = *l*<sub>*n*</sub> does not survive the change to even *B*. Spacing 3*K*+1 never fails, and 8*K* is safe.

### 4.3 Probability bound (A-10)

Fix a net point *y*<sub>0</sub>, (*b*, *h*) and a shell. Along each of the 8*K* residue progressions mod 8*K*, use the σ-fields 𝒢<sub>0</sub> = ℱ<sub>*l*<sub>*n*<sub>0</sub></sub></sub> and then 𝒢<sub>*k*</sub> = ℱ<sub>*u*<sub>*n*<sub>*k*−1</sub></sub></sub> ⊆ ℱ<sub>*l*<sub>*n*<sub>*k*</sub></sub></sub>. The tower property centers each *W*<sub>*n*<sub>*k*</sub></sub>, including the first, and \|Re *W*\|, \|Im *W*\| ≤ 2. Removed starts are omitted deterministically. The progressions need not be independent. Each progression has length *j* ≤ (2*N*/α+1)/(8*K*) + 1 ≤ *N*/*K*, which holds as soon as 8*K* ≤ *N*, for every α ≥ log<sub>3</sub> 2. A prefix sum > ε*N* forces some progression prefix and signed component to exceed *a* = ε*N*/(8√2*K*). Azuma gives exp(−*a*²/(8*j*)) ≤ exp(−ε²*N*/(1024*K*)). A union over ≤ 2*N*/α + 1 progression prefixes, 2 components, 2 signs and the net gives

~~~math
\Pr\Bigl(\max_{t}\max_{y_0}\Bigl|\sum_{N\le\alpha n<t,\ n\ \text{retained}}W_n(y_0)\Bigr|>\varepsilon N\Bigr)\le 4\Bigl(\frac{2N}{\alpha}+1\Bigr)\exp\Bigl(H_r-\frac{\varepsilon^2N}{1024K}\Bigr).
~~~

This holds for base 3 (α = 1) and for every integer *b* ≥ 2. In base 3 alone, spacing 3*K*+1 improves the constant to about ε²*N*/(96*K*+32). A has no pattern cost. *K*(*H*<sub>*r*</sub> + ln *N* + 1)/*N* → 0 gives *H*<sub>*r*</sub> ≤ ε²*N*/(2048*K*) eventually, and *N*/*K* ≥ 4·3<sup>*r*</sup>/*r*, so the bound is summable in *r*. *K*² = *o*(*N*) is automatic from *K* ≤ *r*/4. Borel–Cantelli needs no independence between shells.

### 4.4 Passage to all points, all prefixes (A-11)

Take the countable intersection over *b* ≥ 2, *h* ≠ 0 and rational ε > 0. On that event, for every *y* ∈ *C*, decompose Σ *e*(*hb*<sup>*n*</sup>(*y* − *U*(*D*))) over a shell prefix as follows.

1. Removed starts contribute O<sub>*b*</sub>(*r*+*K*+1).
2. The net comparison costs ≤ 2π\|*h*\|·3<sup>3*N*</sup>·3<sup>−4*N*</sup> per term, since *b*<sup>*n*</sup> = 3<sup>*x*</sup> < 3<sup>3*N*</sup>. It is applied to the original phase directly.
3. Restoring the discarded tail costs O<sub>*h*</sub>(*N*3<sup>−*K*</sup>).
4. The centered sum is ≤ ε*N*.
5. The conditional means sum to O(*NK*<sup>−1/8</sup>) + *o*(*N*) by §2.5 with *d* = −1.

Summing complete shells and the last partial one gives (3/2)δα*M* plus a fixed initial segment. **Uniformities:** the result is uniform in *y* ∈ *C* for each fixed (*b*, *h*), i.e. it is uniform over this background, not beyond *C*. The tail and variation constants grow with \|*h*\|. The shell sum normalized by *M* carries the factor α. So **there is no uniform rate across unbounded *b* or *h***, and none should be claimed. The constants of §§2.4 and 4.3 are, however, uniform over α ≥ log<sub>3</sub> 2. That is what the Phase 80 effective variant needs on 2 ≤ *b* ≤ *r*.

## 5. Reconstructed statement (A-12)

**Theorem (block law; reconstruction, Paper proof candidate).** Let *C* ⊂ ℝ be nonempty and compact with upper box dimension 0. Let *H*<sub>*r*</sub> be the natural log of the least net size in *C* at closed radius 3<sup>−4*N*</sup> (or any upper bound). Let *K*<sub>*r*</sub> be nondecreasing integers with *K*<sub>*r*</sub> → ∞, *K*<sub>*r*</sub> ≤ *r*/4 eventually and *K*<sub>*r*</sub>(*H*<sub>*r*</sub> + ln *N* + 1)/*N* → 0. Put *w*<sub>*r*</sub> = max(1,⌊*K*<sub>*r*</sub>/3⌋), and choose one uniform slot in every full block, independently.

1. **Surely:** *D* ⊆ 𝒪 ∖ {1} is infinite. For 3<sup>*r*</sup> ≤ *X* < 3<sup>*r*+1</sup>, *d*<sub>*D*</sub>(*X*) = Σ<sub>*s*<*r*</sub>⌊3<sup>*s*</sup>/*w*<sub>*s*</sub>⌋ + β<sub>*r*</sub>(*X*) + ι, where β<sub>*r*</sub>(*X*) is the number of full blocks of shell *r* lying entirely at or below *X* and ι ∈ {0,1}. Moreover (3/2)√*X* + *X*/(2*w*<sub>⌊*r*/2⌋</sub>) + 2 ≥ *d*<sub>*D*</sub>(*X*) ≥ *X*/(9*w*<sub>*r*−1</sub>) − 1, and *d*<sub>*D*</sub>(*X*) = *o*(*X*).
2. **Almost surely:** for every integer *b* ≥ 2 and every *h* ≠ 0, sup<sub>*y*∈*C*</sub>\|*M*<sup>−1</sup>Σ<sub>*n*<*M*</sub> *e*(*hb*<sup>*n*</sup>(*y* − *U*(*D*)))\| → 0. Hence every *y* − *U*(*D*) is absolutely normal, with uniform word frequencies for each fixed base and word, as in LS-25.

The proof is §§2–4. Every hypothesis is used: *K* → ∞ (§2.1 truncation, §2.5), *K* ≤ *r*/4 (§§2.3–2.4, 9<sup>*K*</sup> ≤ √*N*) and the entropy relation (§4.3). **Comparison with LS-26.** The quantifiers are the same and the theorem is an existence statement. LS-26 obtains it from Bernoulli laws with *K*<sub>*r*</sub>*q*<sub>*r*</sub> → ∞. Here the occupancy is bounded (one per block, about 3/*K* per slot), and the count is deterministic. So the only randomness used is in the Weyl sums.

## 6. Costs (A-13 – A-15)

### 6.1 All prefixes, exact jump tracking

Item 1 of §5 is exact. Only the single block that straddles *X* contributes ι. The shells with *s* ≤ ⌊*r*/2⌋ contribute ≤ (3/2)·3<sup>⌊*r*/2⌋</sup> ≤ (3/2)√*X*. The later complete shells and the current partial shell together hold ≤ *X*/2 odd slots and have width ≥ *w*<sub>⌊*r*/2⌋</sub>, because *w* is nondecreasing. The lower bound uses only the previous complete shell. checker §5 checks both bounds with exact integers at 1,490 cutoffs *X* ∈ [9, 3<sup>300</sup>), including shell boundaries, *N*+1, mid-shell and 3*N* − 1, for the rapid-decay schedule. A needs no "+*r*" term. That term in the packet's candidate is only needed for B's remainders and first appearances.

### 6.2 Rapid-decay set *C*<sub>γ</sub>

Take *H*<sub>*r*</sub> ≤ ⌈2√*N*⌉ln 2 (LS-27 Prop. 3.1) and *K*<sub>*r*</sub> = max(3,⌊*r*/4⌋). Then *K*(*H* + ln *N* + 1)/*N* ≤ 0.00585 at *r* = 12, and it decreases (checker §5). Also *w*<sub>⌊*r*/2⌋</sub> ≥ *r*/24 − 2. Hence, **surely**,

~~~math
(1-o(1))\,\tfrac{4}{3}\ln 3\,\frac{X}{\ln X}\ \le\ d_D(X)\ \le\ (1+o(1))\,12\ln3\,\frac{X}{\ln X}\qquad\text{for all real }X,
~~~

and at *X* = 3<sup>*R*</sup> the exact ratio *d* ln *X*/*X* is 7.12, 6.88, 6.87 and 6.84 at *R* = 50, 100, 200, 299. Its limit is 6 ln 3 ≈ 6.59 (checker §5). Normality in every base holds almost surely on one event for this one selector. **This removes the extra diverging factor** ln ln *X* (LS-27 Cor. 3.5(a)) and beats the independent-bit method floor ω(*X*/ln *X*) of BA-315 / LS-27 Prop. 3.6(a). That is possible because the block law is not an independent-bit law with *K*<sub>*r*</sub>*q*<sub>*r*</sub> → ∞, so the floor's hypothesis fails.

### 6.3 Method floor: Θ(*X*/log *X*) is the end of this route

The route needs a full block inside the window, so *w* ≤ (*K*+1)/2. It needs *K* ≤ *r*/4 + O(log *K*) for the variation term *q*·Var ≈ \|*c*\|*K*9<sup>*K*</sup>√*N* ≤ *NK*<sup>3/2</sup>. Even the cruder constraints, *K* < *r*/2 for the 1/*m* replacement and *K* ≤ *r* for *u*<sub>*n*</sub> < 3*N*, keep *K* = O(*r*). The count lower bound is *d*<sub>*D*</sub>(*X*) ≥ *X*/(9*w*<sub>*r*−1</sub>) − 1 ≥ 2*X*/(9(*K*+1)) − 1 ≥ *cX*/ln *X*. So **no schedule of the block method beats *cX*/log *X*** on any background, including {0}. The gap to LS-23's necessary log<sub>3</sub>(log<sub>2</sub> *X*/4) − O<sub>*D*</sub>(1) stays open. This is a limitation of the method, not a lower bound for selectors.

### 6.4 Grouped residual image Ψ and the carry-over image (A-15)

Here *H*<sub>*r*</sub> = (2ln 2 + *o*(1))*N*/*L*(4*N*) up to the ±1 in *L* (LS-27 §3.3, §5.5). The entropy relation forces *K*<sub>*r*</sub> = *o*(*L*). Take *K*<sub>*r*</sub> = max(3,⌊*u*/*g*(*u*)⌋) with *u* = *L*(4·3<sup>*r*</sup>), where *g* → ∞ and *t*/*g*(*t*) is nondecreasing and tends to infinity. This makes *K* nondecreasing and divergent, and *K**H*/*N* ≈ 2ln 2/*g* → 0. For large *X*, *L*(4·3<sup>⌊*r*/2⌋</sup>) ≥ *L*(*X*) − 1, so

~~~math
d_D(X)\le(3/2)\sqrt X+(3+o(1))\,X\,\frac{g(L(X)-1)}{L(X)-1}+2 .
~~~

**Gap:** the packet's hypothesis gives *g*(*L*−1)/(*L*−1) ≥ *g*(*L*)/*L*, which is the wrong direction for replacing *L*−1 by *L*. The function *g* may drop sharply at a step of *L*. To state O(*X**g*(*L*(*X*))/*L*(*X*)), **add "*g* nondecreasing"** (or *g*(*t*−1) = O(*g*(*t*))). With that, Θ(*X**g*(*L*)/*L*) holds surely for the count, using the previous-shell lower bound. This improves LS-27's best Ψ cost, Θ(*X*(ln *L*)<sup>3/4</sup>/*L*), to any *g* → ∞. The method still costs ω(*X*/*L*), because *K* = *o*(*L*) is forced. So *o*(*X*/*L*), let alone log-star, does not follow. The fixed image is fixed before the law and has its own entropy, so translates are separate inputs, each with its own event. An image rebuilt after selection is excluded, as in LS-27 Prop. 5.4. This section does not attempt a sub-*X*/log\* *X* cost: the covering bound has not changed.

## 7. Coupling with B (A-16)

The coupling sets A's slot to the position of label 0 in each full B block, which is uniform and independent across blocks. B's class 0 additionally contains *m* = 1 and, for each shell with a nonempty remainder, its first remainder slot ρ<sub>*r*</sub>. The latter is the remainder slot with label 0. Whenever *w* is not a power of 3, *N* mod *w* ≠ 0, so this is infinitely many slots, while the count stays *O*(log *X*). Hence

~~~math
U(D_0^{B})=U(D_A)+\delta_0,\qquad \delta_0=\tfrac23+\sum_{r:\,N\bmod w_r\ne0}a_{\rho_r},
~~~

where δ<sub>0</sub> is deterministic. **The sums are not identical.** The packet itself says to check this. Repair: δ<sub>0</sub> is fixed before sampling, so apply A to *C* ∪ (*C* − δ<sub>0</sub>), which has entropy ≤ *H*<sub>*r*</sub> + ln 2 and the same schedule. Then *y* − *U*(*D*<sub>0</sub><sup>B</sup>) = (*y* − δ<sub>0</sub>) − *U*(*D*<sub>A</sub>) is covered on the same event. The same applies to any class and its remainder slots. Under this coupling, A's theorem says nothing about the other B classes or about patterns.

## 8. Sharpest traps for Wave 2

1. **Spacing with even *B* in base 3.** 3*K* fails for odd *K* at an odd overlap index (18,935 exact witnesses). Use 3*K*+1 or 8*K*. Do not import LS-25's identity *u*<sub>*n*−3*K*</sub> = *l*<sub>*n*</sub>.
2. **Filtration convention.** Index-wise revelation with independent slot factors is false for block laws (exact control). Every straddling block must be revealed whole, at both cuts.
3. **Uniformity in *I*.** The second-moment constant must use the *absolute* largest exponent. A proof whose constant depends on min *I* breaks the grid argument. If it is uniform, *J* = ⌈*K*<sup>1/8</sup>⌉ gives the explicit rate O(*NK*<sup>−1/8</sup>).
4. **Eventual-only constants.** The 1/*m* bound is 1.16 at *r* = 12. *w* = 1 (no randomness) for *r* ≤ 23 on *C*<sub>γ</sub>. *K* ≤ *r*/4 needs *r* ≥ 12. Each needs an explicit initial segment.
5. **Coupling sums differ** by δ<sub>0</sub> (§7). Any "identical sums" claim is false as stated.
6. **Ψ cost needs *g* nondecreasing** (§6.4). Without it, state the cost with *g*(*L*(*X*) − 1).
7. **Do not over-read the cost.** It is Θ(*X*/log *X*) on *C*<sub>γ</sub>, and that is the method's floor (§6.3). It is ω(*X*/*L*) on Ψ. Neither approaches LS-23's log log or the log-star target.
8. **Deterministic rules fail.** A fixed slot rule is defeated by a diagonal singleton (§3.2). Any derandomization must adapt to *C*, as in LS-26's effective variant.
9. **Bernoulli(1/*w*) is not a substitute.** Its conditional means are bounded below by about e<sup>−9</sup> (§3.3).
10. **No uniform rate in *b* or *h*.** The normalized shell sum carries α and the constants carry \|*h*\| (§4.4).

## 9. Hail receipt (Finite certificate)

The checker `a_independent_check.py` (stdlib only, 528 lines, no `assert`) is reproduced in the appendix, because this review may add only this file. It was streamed as base64 over `ssh -o BatchMode=yes hail` into a private directory created by `set -eu; umask 077; T=$(mktemp -d /tmp/p81a-indep.XXXXXXXX); trap 'rm -rf -- "$T"' EXIT`. `~/wave3b-timing` was not touched. WSL was not used.

~~~sh
sha256sum checker.py
python3 -I -B checker.py > plain 2> err1      # exit 0, 33.35 s wall
python3 -I -B -O checker.py > opt 2> err2     # exit 0, 31.79 s wall
cmp plain opt                                  # identical
wc -lc plain err1 err2                         # 14 lines, 2492 bytes; both stderr empty
sha256sum plain
~~~

Environment: Hail, `Linux 7.0.0-43-generic`, Python 3.14.4, run on 20 December 2026. Afterwards `ls -d /tmp/p81a-indep.*` found no directory.

| Item | SHA-256 |
|---|---|
| checker (as run) | `6df19cda246b3e7de27934edc38d13ee3092a1381431a24b992156a028d2c401` |
| `plain` = `opt` | `b636302a7c8950568a0ae467e09c2020b446b75a71f73916196f451f57d04e8a` |

Output, verbatim, ending `checks: 5674243  failures: 0` and `ALL CHECKS PASSED`:

~~~text
§1 room: K=1..400, w=max(1,floor(K/3)) every alignment holds >=1 full block (>=2 for K>=6); exact threshold K>=2w-1 for all w<=K+1; w=floor((K+3)/2) fails for 399/399 K (K=2..400)
§2 windows: r=6,7,8; b=2..12; K=1..r//2; 534923 observations, 534109 retained: B even, theta in [0,2), l>=N/2, u<3N, K odd retained slots, fresh full block inside (l,B), I_n consecutive, remainder outside (l,u]
   removed starts <= (r+2K+1)/alpha+2; max removed/(r+2K+1) = 1.4118
   spacing 8K: min (B_(n+8K)-B_n)/K = 4 >= 3 (all b incl. 2)
   negative control base 3, even B, spacing 3K: 18935 overlaps, all at an odd index u_n = l_(n+3K)+1; spacing 3K+1: 0 failures
§3 factor-6 identity exact on 9 terms; 1/m->1/x total phase error bound (44/7)*54*(9^K/8)(r+2K+2)/N with K=max(3,r//4): r=12: 1.16, r=20: 0.023, r=40: 7.54e-07, r=100: 8.98e-21, r=400: 9.62e-92
§4 J-grid: 234775 (K,J,start) cases, K=6..240: inward rounding loses <= min(w, 2*ceil(K/J)) slots (empty rounding counted as total loss), <= (J+1)(J+2)/2 intervals
§5 cost (rapid-decay schedule K=max(3,r//4), w=max(1,K//3)): count is deterministic within +1; checked at 1490 cutoffs X in [9,3^300): d(X) <= (3/2)sqrt X + X/(2 w_floor(R/2)) + 2 and d(X) >= X/(9 w_(R-1)) - 1; d(3^R) ln X / X = R=50: 7.1206, R=100: 6.8784, R=200: 6.8664, R=299: 6.8434 (limit 6 ln 3 = 6.5917); K(H+lnN+1)/N at r=12 <= 0.00585
§6 filtration (b=2,n=60,h=1,y=1/7, w=3, blocks 11..33, l=14,u=26): block-reveal conditional law = known x product of independent block laws on all 3 histories (exact formal characters); negative controls: index-reveal with slotwise 1/w product mismatches on 3/3 histories; overlapping cut u1=18>l2 changes the law on 9/9 histories
§7 one slot vs Bernoulli(1/w): phases k/4 give uniform mean 0 but Bernoulli product |.|=5/16 exactly; every window product with p=1/w is >= (1-2/w)^(3K//2+1) >= 1.78e-05 for w=10..300 (limit e^-9 = 0.000123)
§8 mesh (120-digit Decimal, margin 1e-90): best q<=floor(sqrt N) from convergents of alpha/2 has |q alpha-2a|<=2/Q and q(1+|A|)/sqrt N <= 1+2 sqrt N/(alpha Q) for r=4..40; max ratio b=2: 3.130, b=5: 1.988, b=6: 1.949, b=7: 1.850, b=10: 1.700, b=12: 1.606
§9 float illustration only (r=12; K=3 is the r/4 cap, K=6 exceeds it): max over I of sum_n |sum_{i in I} e(6 9^i t_n)|^2/(N K^1.5), and full-window sum/(N K): b=2,K=3: 1.830/3.170, b=2,K=6: 1.294/3.170, b=3,K=3: 1.155/2.000, b=3,K=6: 0.816/1.999, b=10,K=3: 0.551/0.954, b=10,K=6: 0.389/0.953
checks: 5674243  failures: 0
ALL CHECKS PASSED
~~~

**Scope of the replay.**
* Checker §§1, 2, 4 and 5 use exact integer arithmetic. Checker §2 uses artificial shells *r* = 6, 7, 8 with *K* ≤ *r*/2, which is weaker than *r*/4 and so stresses the cuts harder. Checker §5 works at actual scale up to 3<sup>300</sup>.
* Checker §§3 and 6 use exact rationals and formal characters. The two checker §6 negative controls compare conditional means evaluated in floating point with a 10<sup>−6</sup> margin. They are controls, not decisive tests. The printed phrase "changes the law" refers to that mean comparison.
* Checker §7 uses exact rationals. Checker §8 uses certified 120-digit `Decimal` with a margin.
* Checker §9 is a floating-point illustration and certifies nothing.

No check bears on any limit, any almost-sure event or the normality of any constant.

<details><summary>Appendix · checker source (<code>a_independent_check.py</code>, SHA-256 <code>6df19cda…c401</code>)</summary>

~~~python
"""Phase 81 · independent A challenge · exact finite checks (stdlib only).

Finite certificate only: every line checks a finite identity or inequality.
No limit, almost-sure event or normality statement is certified here.
No `assert` is used, so `python3 -O` runs the same checks.
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import math

CHECKS = 0
FAILS = 0


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL", label)


def out(*a):
    print(*a)


# ---------------------------------------------------------------- §1 block room
def full_blocks_in_run(K, w, off):
    """Run of K consecutive slots starting `off` slots after a block start
    (0 <= off < w).  Count full blocks of width w contained in the run."""
    first = 0 if off == 0 else w - off  # first block start inside run, relative to run
    if first + w > K:
        return 0
    return 1 + (K - first - w) // w


def sec1():
    worst_ratio = None
    minblocks = {}
    for K in range(1, 401):
        w = max(1, K // 3)
        mb = min(full_blocks_in_run(K, w, o) for o in range(w))
        check(mb >= 1, f"room K={K}")
        if K >= 6:
            check(mb >= 2, f"two blocks K={K}")
        minblocks[K] = mb
        # threshold: all alignments contain a block iff K >= 2w-1
        for ww in range(1, K + 2):
            ok = min(full_blocks_in_run(K, ww, o) for o in range(ww)) >= 1
            check(ok == (K >= 2 * ww - 1), f"threshold K={K} w={ww}")
    # negative control: w = (K+3)//2 (so 2w-1 > K) fails for some alignment, K >= 2
    neg = sum(1 for K in range(2, 401)
              if min(full_blocks_in_run(K, (K + 3) // 2, o) for o in range((K + 3) // 2)) == 0)
    check(neg == 399, "negative control w=(K+3)//2")
    out("§1 room: K=1..400, w=max(1,floor(K/3)) every alignment holds >=1 full block"
        " (>=2 for K>=6); exact threshold K>=2w-1 for all w<=K+1; w=floor((K+3)/2) fails"
        f" for {neg}/399 K (K=2..400)")


# ------------------------------------------------ §2 moving window, artificial shells
def floor_alpha(b, nmax):
    """k_n = floor(n log_3 b) for 0<=n<=nmax, exactly by integer comparison."""
    ks = [0] * (nmax + 1)
    P = 1
    k = 0
    T = 3  # 3^(k+1)
    for n in range(1, nmax + 1):
        P *= b
        while T <= P:
            k += 1
            T *= 3
        ks[n] = k
    return ks


def sec2():
    tot_obs = 0
    tot_ret = 0
    worst_removed = Fr(0)
    spacing_fail_3K = 0
    spacing_fail_3K_oddoverlap = 0
    spacing_fail_3K1 = 0
    min_gap_ratio = None
    for r in (6, 7, 8):
        N = 3 ** r
        for b in range(2, 13):
            if b in (3, 9):
                pass
            # n range: N <= alpha n < 3N  <=>  N <= k_n <= 3N-1
            nmax = 1
            while True:
                # crude upper bound for n: alpha >= log_3 2 > 0.63
                nmax = int(3 * N / 0.63) + 10
                break
            ks = floor_alpha(b, nmax)
            shell = [n for n in range(nmax + 1) if N <= ks[n] <= 3 * N - 1]
            check(shell == list(range(shell[0], shell[-1] + 1)), "shell contiguous")
            alpha = math.log(b, 3)
            for K in range(1, r // 2 + 1):
                w = max(1, K // 3)
                nblocks = N // w
                rem_lo = N + 2 * nblocks * w  # first remainder index (odd), if any

                def Bn(n):
                    return 2 * ((ks[n] - r) // 2)
                removed = 0
                for n in shell:
                    B = Bn(n)
                    l, u = B - 2 * K, B + K
                    check(B % 2 == 0, "B even")
                    check(2 * l >= N, f"l>=N/2 r={r} b={b} K={K} n={n}")
                    check(u < 3 * N, f"u<3N r={r} b={b} K={K} n={n}")
                    # theta in [0,2): B + r <= k_n <= B + r + 1
                    check(B + r <= ks[n] <= B + r + 1, "theta range")
                    ret = [B - (2 * i + 1) for i in range(K)]
                    check(all(m % 2 == 1 and l < m < B for m in ret), "retained odd in (l,B)")
                    tot_obs += 1
                    if B - 2 * K + 1 < N:
                        removed += 1
                        # removed only if floor(x) <= N + r + 2K
                        check(ks[n] <= N + r + 2 * K, "removed only near N")
                        continue
                    tot_ret += 1
                    s0 = (B - 2 * K + 1 - N) // 2
                    s1 = (B - 1 - N) // 2  # slot range [s0, s1], K slots
                    check(s1 - s0 + 1 == K, "K slots")
                    j = -(-s0 // w)  # smallest block start >= s0
                    ok = (j + 1) * w - 1 <= s1 and j < nblocks
                    check(ok, f"fresh full block r={r} b={b} K={K} n={n}")
                    if ok:
                        first = N + 2 * j * w
                        last = N + 2 * ((j + 1) * w - 1)
                        check(first > l and last <= u and last <= B - 1, "block inside cuts")
                        # its i-interval is consecutive of length w
                        I = sorted((B - 1 - m) // 2 for m in range(first, last + 1, 2))
                        check(I == list(range(I[0], I[0] + w)) and I[-1] < K, "I_n interval")
                    # remainder never inside (l, u]
                    if nblocks * w < N:
                        check(u < rem_lo, f"remainder outside window r={r} b={b} K={K}")
                bound = Fr(r + 2 * K + 1) / Fr(alpha).limit_denominator(10 ** 12) + 2
                check(removed <= bound, f"removed count r={r} b={b} K={K}")
                worst_removed = max(worst_removed, Fr(removed) / (r + 2 * K + 1))
                # nesting along spacing 8K, all n with n+8K in shell
                for n in shell:
                    if n + 8 * K <= shell[-1]:
                        g = Bn(n + 8 * K) - Bn(n)
                        check(g >= 3 * K, f"nesting 8K r={r} b={b} K={K} n={n}")
                        rat = Fr(g, K)
                        min_gap_ratio = rat if min_gap_ratio is None else min(min_gap_ratio, rat)
                if b == 3:
                    for n in shell:
                        if n + 3 * K <= shell[-1]:
                            g = Bn(n + 3 * K) - Bn(n)
                            if g < 3 * K:
                                spacing_fail_3K += 1
                                uprev = Bn(n) + K
                                lnext = Bn(n + 3 * K) - 2 * K
                                if uprev == lnext + 1 and uprev % 2 == 1:
                                    spacing_fail_3K_oddoverlap += 1
                        if n + 3 * K + 1 <= shell[-1]:
                            if Bn(n + 3 * K + 1) - Bn(n) < 3 * K:
                                spacing_fail_3K1 += 1
    check(spacing_fail_3K > 0, "negative control: even-B base 3 spacing 3K fails")
    check(spacing_fail_3K == spacing_fail_3K_oddoverlap, "every 3K failure overlaps an odd index")
    check(spacing_fail_3K1 == 0, "base 3 spacing 3K+1 never fails")
    out(f"§2 windows: r=6,7,8; b=2..12; K=1..r//2; {tot_obs} observations, {tot_ret} retained:"
        " B even, theta in [0,2), l>=N/2, u<3N, K odd retained slots, fresh full block inside"
        " (l,B), I_n consecutive, remainder outside (l,u]")
    out(f"   removed starts <= (r+2K+1)/alpha+2; max removed/(r+2K+1) = {float(worst_removed):.4f}")
    out(f"   spacing 8K: min (B_(n+8K)-B_n)/K = {min_gap_ratio} >= 3 (all b incl. 2)")
    out(f"   negative control base 3, even B, spacing 3K: {spacing_fail_3K} overlaps, all at an odd"
        f" index u_n = l_(n+3K)+1; spacing 3K+1: {spacing_fail_3K1} failures")


# ------------------------------------------- §3 frequency identity and 1/m vs 1/x error
def sec3():
    # exact identity 2 h b^n/(m 3^m) = 6 h 9^i N R / m with R = b^n/3^(B+r)
    cnt = 0
    for (b, r, n, K, h) in [(2, 3, 30, 2, 1), (5, 3, 25, 3, -2), (10, 4, 70, 3, 3), (7, 2, 12, 1, 1)]:
        k = 0
        while 3 ** (k + 1) <= b ** n:
            k += 1
        B = 2 * ((k - r) // 2)
        R = Fr(b ** n, 3 ** (B + r))
        check(1 <= R < 9, "3^theta in [1,9)")
        N = 3 ** r
        for i in range(K):
            m = B - (2 * i + 1)
            if m <= 0:
                continue
            lhs = Fr(2 * h * b ** n, m * 3 ** m)
            rhs = Fr(6 * h * 9 ** i * N, m) * R
            check(lhs == rhs, "factor 6 identity")
            cnt += 1
    # geometric 1/m vs 1/x bound at actual scale, |hd|=1, pi<22/7:
    #  sum_i 2pi*6*9^i*9*(r+2K+2)/N  <= (44/7)*54*(9^K/8)*(r+2K+2)/N
    rows = []
    prev = None
    for r in range(12, 401):
        K = max(3, r // 4)
        N = 3 ** r
        E = Fr(44, 7) * 54 * Fr(9 ** K, 8) * (r + 2 * K + 2) / N
        check(3 ** (2 * K) <= 3 ** r if 4 * K <= r else True, "9^K <= sqrt N")
        check(4 * K <= r, "K<=r/4 for r>=12")
        if r in (12, 20, 40, 100, 400):
            rows.append((r, float(E)))
    check(rows[-1][1] < 1e-90, "error tends to 0")
    out(f"§3 factor-6 identity exact on {cnt} terms; 1/m->1/x total phase error bound"
        " (44/7)*54*(9^K/8)(r+2K+2)/N with K=max(3,r//4): "
        + ", ".join(f"r={a}: {v:.3g}" for a, v in rows))


# ----------------------------------------------------------------- §4 J-grid rounding
def sec4():
    tested = 0
    for K in range(6, 241):
        w = K // 3
        for J in sorted(set([1, 2, 3, 4, 5, 7, 8, 12, 16, K // 2, K, K + 3])):
            if J < 1:
                continue
            grid = sorted(set((j * K) // J for j in range(J + 1)))
            step = max(b - a for a, b in zip(grid, grid[1:])) if len(grid) > 1 else K
            check(step <= -(-K // J), "grid step <= ceil(K/J)")
            seen = set()
            for a in range(0, K - w + 1):
                e = a + w
                lo = next((g for g in grid if g >= a), None)
                hi = max(g for g in grid if g <= e)
                if lo is None or lo >= hi:
                    rounded = None
                    loss = w
                else:
                    rounded = (lo, hi)
                    loss = w - (hi - lo)
                seen.add(rounded)
                check(loss <= min(w, 2 * (-(-K // J))), f"loss K={K} J={J} a={a}")
                tested += 1
            check(len(seen) <= (J + 1) * (J + 2) // 2, "O(J^2) rounded intervals")
    out(f"§4 J-grid: {tested} (K,J,start) cases, K=6..240: inward rounding loses"
        " <= min(w, 2*ceil(K/J)) slots (empty rounding counted as total loss), <= (J+1)(J+2)/2 intervals")


# ------------------------------------------------------------------ §5 all-prefix cost
def sec5():
    def Ksch(s):
        return max(3, s // 4)

    def wsch(s):
        return max(1, Ksch(s) // 3)
    for s in range(1, 600):
        check(wsch(s) <= wsch(s + 1), "w nondecreasing")
    getcontext().prec = 60
    ln3 = Decimal(3).ln()
    shells_full = {}
    acc = 0
    for s in range(1, 302):
        shells_full[s] = acc  # blocks selected in shells < s
        acc += (3 ** s) // wsch(s)

    def dbounds(X):
        R = 0
        while 3 ** (R + 1) <= X:
            R += 1
        N = 3 ** R
        w = wsch(R)
        nb = N // w
        lastslot = (X - N) // 2  # slots 0..lastslot have index <= X
        done = min(nb, (lastslot + 1) // w)
        lo = shells_full[R] + done
        partial = 1 if (done < nb and (lastslot + 1) % w != 0) else 0
        return R, lo, lo + partial
    nX = 0
    ratios = []
    for R in range(2, 300):
        N = 3 ** R
        for X in (N, N + 1, N + 2 * (N // 3) + 1, 2 * N, 3 * N - 1):
            RR, lo, hi = dbounds(X)
            check(RR == R, "shell index")
            ub = Fr(3 * math.isqrt(X), 2) + Fr(X, 2 * wsch(R // 2)) + 2
            check(hi <= ub, f"upper cost bound X=3^{R}")
            check(lo >= Fr(X, 9 * wsch(R - 1)) - 1, f"lower cost bound X=3^{R}")
            nX += 1
        if R in (50, 100, 200, 299):
            X = 3 ** R
            _, lo, hi = dbounds(X)
            lnX = R * ln3
            ratios.append((R, float(Decimal(hi) * lnX / Decimal(X))))
    # rapid-decay schedule hypotheses: K(H+lnN+1)/N -> 0 with H <= ceil(2 sqrt N) ln2 (< 0.7)
    for r in range(12, 301):
        N = 3 ** r
        K = Ksch(r)
        H = Fr(7, 10) * (math.isqrt(4 * N) + 2)
        lnN = Fr(11, 10) * r
        val = K * (H + lnN + 1) / N
        if r == 12:
            v12 = float(val)
        check(val < Fr(1, 100) if r >= 12 else True, "entropy relation r>=12")
    out(f"§5 cost (rapid-decay schedule K=max(3,r//4), w=max(1,K//3)): count is deterministic"
        f" within +1; checked at {nX} cutoffs X in [9,3^300): d(X) <= (3/2)sqrt X + X/(2 w_floor(R/2)) + 2"
        f" and d(X) >= X/(9 w_(R-1)) - 1; d(3^R) ln X / X = "
        + ", ".join(f"R={a}: {v:.4f}" for a, v in ratios)
        + f" (limit 6 ln 3 = {6*math.log(3):.4f}); K(H+lnN+1)/N at r=12 <= {v12:.5f}")


# ------------------------------------------- §6 block filtration, exact formal characters
def conv(d1, d2):
    res = {}
    for p1, w1 in d1.items():
        for p2, w2 in d2.items():
            p = (p1 + p2) % 1
            res[p] = res.get(p, 0) + w1 * w2
    return {p: c for p, c in res.items() if c != 0}


def cmean(law):
    import cmath
    return sum(float(c) * cmath.exp(2j * math.pi * float(p)) for p, c in law.items())


def sec6():
    b, n, h = 2, 60, 1
    y = Fr(1, 7)
    blocks = [[11, 13, 15], [17, 19, 21], [23, 25, 27], [29, 31, 33]]
    w = 3

    def ph(m):  # phase of -h b^n a_m, mod 1
        return Fr(-2 * h * b ** n, m * 3 ** m) % 1
    base = Fr(h * b ** n) * y % 1

    def Zphase(sel, u):
        p = base
        for m in sel:
            if m <= u:
                p += ph(m)
        return p % 1
    import itertools
    outcomes = list(itertools.product(*blocks))  # one slot per block, uniform
    pr = Fr(1, len(outcomes))

    def cond_law(u, key):
        laws = {}
        for o in outcomes:
            k = key(o)
            d = laws.setdefault(k, {})
            p = Zphase(o, u)
            d[p] = d.get(p, 0) + pr
        for k in laws:
            tot = sum(laws[k].values())
            laws[k] = {p: c / tot for p, c in laws[k].items()}
        return laws

    def block_law(blk, u):
        d = {}
        for m in blk:
            p = ph(m) if m <= u else Fr(0)
            d[p % 1] = d.get(p % 1, 0) + Fr(1, w)
        return d
    l, u = 14, 26
    # block-reveal: blocks with first index <= l
    rev = [i for i, bl in enumerate(blocks) if bl[0] <= l]
    laws = cond_law(u, lambda o: tuple(o[i] for i in rev))
    nh = 0
    for hist, law in laws.items():
        known = base
        for i, m in zip(rev, hist):
            if m <= u:
                known += ph(m)
        pred = {known % 1: Fr(1)}
        for i, bl in enumerate(blocks):
            if i not in rev and bl[0] <= u:
                pred = conv(pred, block_law(bl, u))
        check(pred == law, "block-reveal product formula")
        nh += 1
    # negative control 1: index reveal sigma(1[m sel], m<=l) + slotwise Bernoulli(1/w) product
    idx = [m for bl in blocks for m in bl if m <= l]
    laws2 = cond_law(u, lambda o: tuple(m in o for m in idx))
    mism = 0
    for hist, law in laws2.items():
        known = base
        for m, s in zip(idx, hist):
            if s:
                known += ph(m)
        pred = {known % 1: Fr(1)}
        for bl in blocks:
            for m in bl:
                if l < m <= u:
                    pred = conv(pred, {ph(m): Fr(1, w), Fr(0): Fr(w - 1, w)})
        if abs(cmean(pred) - cmean(law)) > 1e-6:
            mism += 1
    check(mism >= 1, "index-reveal slotwise formula fails")
    # negative control 2: overlapping cuts. Observation 2 has l2=14 and its distinguished
    # block is [17,19,21]; observation 1 has u1=18 so F_{u1} reveals that block.
    l2, u2, u1 = 14, 26, 18
    rev_l2 = [i for i, bl in enumerate(blocks) if bl[0] <= l2]
    rev_u1 = [i for i, bl in enumerate(blocks) if bl[0] <= u1]

    def mean(law):
        # formal character mean: keep as phase->weight map (exact)
        return law
    A2 = cond_law(u2, lambda o: tuple(o[i] for i in rev_l2))
    G = cond_law(u2, lambda o: tuple(o[i] for i in rev_u1))
    noncentered = 0
    for hist, law in G.items():
        sub = tuple(hist[rev_u1.index(i)] for i in rev_l2)
        if abs(cmean(law) - cmean(A2[sub])) > 1e-6:
            noncentered += 1
    check(noncentered >= 1, "overlap: W not centered given F_{u1}")
    out(f"§6 filtration (b=2,n=60,h=1,y=1/7, w=3, blocks 11..33, l=14,u=26): block-reveal"
        f" conditional law = known x product of independent block laws on all {nh} histories (exact"
        f" formal characters); negative controls: index-reveal with slotwise 1/w product mismatches"
        f" on {mism}/{len(laws2)} histories; overlapping cut u1=18>l2 changes the law on"
        f" {noncentered}/{len(G)} histories")


# ------------------------------------------------- §7 uniform slot vs Bernoulli(1/w)
def sec7():
    # exact: phases k/4, k=0..3. Uniform mean 0. Bernoulli p=1/4 product.
    # e(k/4) = i^k as Gaussian rationals (re, im)
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    p = Fr(1, 4)
    prod = (Fr(1), Fr(0))
    for (c, s) in units:
        fac = (1 - p + p * c, p * s)
        prod = (prod[0] * fac[0] - prod[1] * fac[1], prod[0] * fac[1] + prod[1] * fac[0])
    mod2 = prod[0] ** 2 + prod[1] ** 2
    umean = (sum(Fr(c) for c, _ in units) / 4, sum(Fr(s) for _, s in units) / 4)
    check(umean == (0, 0), "uniform mean zero")
    check(mod2 == Fr(25, 256), "Bernoulli product modulus 5/16")
    # lower bound (1-2/w)^E over all odd slots of (l,u], E = 3K//2+1, K in {3w,3w+1,3w+2}
    worst = None
    for w in range(10, 301):
        for K in (3 * w, 3 * w + 1, 3 * w + 2):
            E = (3 * K) // 2 + 1
            v = Fr(w - 2, w) ** E
            check(v >= Fr(1, 60000), f"Bernoulli floor w={w}")
            worst = v if worst is None else min(worst, v)
    out(f"§7 one slot vs Bernoulli(1/w): phases k/4 give uniform mean 0 but Bernoulli product"
        f" |.|=5/16 exactly; every window product with p=1/w is >= (1-2/w)^(3K//2+1) >="
        f" {float(worst):.3g} for w=10..300 (limit e^-9 = {math.exp(-9):.3g})")


# ---------------------------------------------------- §8 Dirichlet mesh, certified
def sec8():
    getcontext().prec = 120
    rows = []
    for b in (2, 5, 6, 7, 10, 12):
        alpha = Decimal(b).ln() / Decimal(3).ln()
        worst = Decimal(0)
        for r in range(4, 41):
            N = 3 ** r
            Q = math.isqrt(N)
            # convergents of alpha/2
            x = alpha / 2
            h0, h1, k0, k1 = 0, 1, 1, 0
            best = None
            t = x
            for _ in range(200):
                a = int(t)  # floor (t > 0)
                h0, h1 = h1, a * h1 + h0
                k0, k1 = k1, a * k1 + k0
                if k1 > Q:
                    break
                best = (h1, k1)
                frac = t - a
                if frac < Decimal(10) ** -100:
                    break
                t = 1 / frac
            aa, q = best
            err = abs(q * alpha - 2 * aa)
            check(err <= Decimal(2) / Q - Decimal(10) ** -90, f"Dirichlet b={b} r={r}")
            A = abs(alpha - Decimal(2 * aa) / q) * N / alpha
            ratio = q * (1 + A) / Decimal(N).sqrt()
            bound = 1 + 2 * Decimal(N).sqrt() / (alpha * Q)
            check(ratio <= bound, f"q(1+|A|) b={b} r={r}")
            worst = max(worst, ratio)
        rows.append((b, float(worst)))
    out("§8 mesh (120-digit Decimal, margin 1e-90): best q<=floor(sqrt N) from convergents of"
        " alpha/2 has |q alpha-2a|<=2/Q and q(1+|A|)/sqrt N <= 1+2 sqrt N/(alpha Q) for r=4..40; max ratio "
        + ", ".join(f"b={b}: {v:.3f}" for b, v in rows))


# ----------------------------------- §9 floating-point illustration (NOT a certificate)
def sec9():
    import cmath
    res = []
    r = 12
    N = 3 ** r
    for b in (2, 3, 10):
        alpha = math.log(b, 3)
        n0 = math.ceil(N / alpha)
        n1 = math.ceil(3 * N / alpha)
        Kmax = 6
        S = {}
        for n in range(n0, n1):
            xx = alpha * n
            if not (N <= xx < 3 * N):
                continue
            B = 2 * math.floor((xx - r) / 2)
            th = xx - r - B
            t = 3 ** th / (xx / N)
            z = [cmath.exp(2j * math.pi * ((6 * 9 ** i * t) % 1)) for i in range(Kmax)]
            pre = [0j]
            for v in z:
                pre.append(pre[-1] + v)
            for lo in range(Kmax):
                for hi in range(lo + 1, Kmax + 1):
                    S[(lo, hi)] = S.get((lo, hi), 0.0) + abs(pre[hi] - pre[lo]) ** 2
        for K in (3, 6):
            best = max(v for (lo, hi), v in S.items() if hi <= K) / (N * K ** 1.5)
            full = S[(0, K)] / (N * K)
            res.append((b, K, best, full))
    out("§9 float illustration only (r=12; K=3 is the r/4 cap, K=6 exceeds it): max over I of"
        " sum_n |sum_{i in I} e(6 9^i t_n)|^2/(N K^1.5), and full-window sum/(N K): "
        + ", ".join(f"b={b},K={K}: {v:.3f}/{f:.3f}" for b, K, v, f in res))


if __name__ == "__main__":
    sec1()
    sec2()
    sec3()
    sec4()
    sec5()
    sec6()
    sec7()
    sec8()
    sec9()
    out(f"checks: {CHECKS}  failures: {FAILS}")
    out("ALL CHECKS PASSED" if FAILS == 0 else "SOME CHECKS FAILED")
~~~

</details>
