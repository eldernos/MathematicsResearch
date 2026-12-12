# Phase 50 · Lane A2 · The decomposition ln 2 = α<sub>2,3</sub> + R

**Assignment.** `W1-A2-Log2Decomp-Opus` (`claude-opus-5-5`), Phase 50 §A.2–§A.3, branch `research/phase-50-classical-digits`, base `33879f4`. Companion verifier: [`scripts/phase50_a2_log2_decomp_opus.py`](../../scripts/phase50_a2_log2_decomp_opus.py). It uses exact `int`/`Fraction` arithmetic only and makes 95,639 checks. Its output is byte-identical under `python -B` and `python -B -O`.

**Status.** OB-12 (infinite occurrence of a prescribed base-4 digit of ln 2) remains **Open**. This lane changes no benchmark status. The decomposition is a translation by a fixed known number, so by itself it carries no information about the digits of ln 2. The lane proves this precisely and isolates what a successful use of it would need.

**Evidence labels.** New statements are **Paper proof** unless marked **Finite certificate** (a bounded exact computation in the verifier, never a statement about the infinite expansion), **Conditional**, **External input** or **Open**. Kernel-verified inputs used: binary normality of α<sub>2,3</sub> (`binary_power_normal`, [StonehamPolynomial.lean](../../NormalityChecker/StonehamPolynomial.lean)) and rational affine invariance of normality (`normal_affine_rat_iff`, [ExpansionArchitecture.lean](../../NormalityChecker/ExpansionArchitecture.lean)). External inputs: passage from base-2 to base-4<sup>L</sup> normality (Pillai, Maxfield), standard Kolmogorov–Sinai entropy theory, uniqueness of the measure of maximal entropy for ×4, Kolmogorov's strong law and Nair's bound lcm(1,…,*n*) ≥ 2<sup>*n*</sup>. This lane kernel-verified nothing. Cross-model review is not independent human peer review.

## 0. Results at a glance

| # | Result | Label |
|---|---|---|
| A | **Entropy budget.** Every pair of empirical limit measures ρ of *R* and κ of ln 2 taken along a common subsequence satisfies *h*(ρ) + *h*(κ) ≥ log 4. Hence a single limit measure of *R* with entropy < log(4/3) forces base-4 digit 0 in ln 2 with positive upper density. If all limit measures of *R* have entropy 0, ln 2 is normal. | Paper proof |
| C | **Sharpness.** For every ε > 0 there is *y* with all base-4 digits in {1,2,3} such that every limit measure of *y* − α<sub>2,3</sub> has entropy ≤ log(4/3) + ε. No weaker entropy hypothesis on *R* can force a zero. | Paper proof |
| D | **Window form of the sliding-window idea.** On every full Stoneham period *J* (3<sup>*m*−1</sup> consecutive positions inside the cleared window), \|*B*<sub>*L*</sub>(α<sub>2,3</sub>)\| ≤ 2\|*B*<sub>*L*</sub>(ln 2)\|·\|*B*<sub>*L*</sub>(*R*)\|. A zero-free window therefore forces *R* to have ≥ 4<sup>*L*</sup>/(2·3<sup>*L*</sup>) distinct *L*-words there. This covers *R*-runs, *R* near a rational orbit, and low *R*-complexity. | Paper proof + Finite certificate |
| B | **Normal countermodels.** The number *R*′ = *y*<sub>*J*</sub> − α<sub>2,3</sub> is binary normal, where *y*<sub>*J*</sub> copies the first *J* digits of ln 2 and then repeats (12). Generic *y* in the {1,2}-Cantor set give *R*′ normal with μ(*R*′) = 2, μ<sub>2</sub>(*R*′) = 1, transcendental and with *R*-type heads on linear windows. In both cases α<sub>2,3</sub> + *R*′ omits base-4 digit 0. | Paper proof (B(i) from kernel-verified inputs) |
| F | **Degree-4 single-digit Fourier threshold**, with mean *c*<sub>0</sub> = 738271/8000000 ≈ 0.0923 and threshold > 1/8 after merging *h* = 1, 4. | Paper proof + Finite certificate (Sturm) |
| I | **Irrationality of *R* is not established.** *R* ∈ ℚ would make ln 2 normal. It would also give ‖*b*·*n*·2<sup>*n*</sup> ln 2‖ < (*b*/3)(1+2<sup>−4*n*</sup>)2<sup>−2*n*</sup> along *n* = 3<sup>*j*</sup>, which no known bound excludes. *R* ≠ *a*/*b* for all *b* < 2<sup>1999</sup>. | Paper proof + Finite certificate |
| U | **First unresolved inequality.** It is the Phase 47 residue criterion in split form. The decomposition helps only if ln 2 and α<sub>2,3</sub> are statistically dependent (Proposition 8.1). | Open |

## 1. Notation, the strip and the box

Write *T*(*x*) = {4*x*} on 𝕋 = ℝ/ℤ, *z*<sub>*n*</sub> = {4<sup>*n*</sup>*z*} and *d*<sub>*n*+1</sub>(*z*) = ⌊4*z*<sub>*n*</sub>⌋ for the base-4 digits (greedy convention). Put δ<sub>*N*</sub>(*z*) = *N*<sup>−1</sup>∑<sub>*n*<*N*</sub>δ<sub>*z*<sub>*n*</sub></sub>, and let 𝓛(*z*) be its set of weak-* limit points. These are *T*-invariant. *h*(μ) is Kolmogorov–Sinai entropy in nats, and ℙ = {[*j*/4,(*j*+1)/4)} is the digit partition, a one-sided generator. For pairs, δ<sub>*N*</sub>(*z*,*w*) is the empirical measure of (*z*<sub>*n*</sub>,*w*<sub>*n*</sub>) on 𝕋².

Throughout, *S* = α<sub>2,3</sub> = ∑<sub>*j*≥1</sub>1/(3<sup>*j*</sup>2<sup>3<sup>*j*</sup></sup>). *R* = ln 2 − *S* = ∑<sub>*n*≥1, *n*∉{3,9,27,…}</sub>1/(*n*2<sup>*n*</sup>), which includes the term 1/2 at *n* = 1. *X* = ln 2. *S* is binary normal (kernel-verified), hence base-4<sup>*L*</sup> normal for every *L* (External input), so δ<sub>*N*</sub>(*S*) → Leb. The certified prefixes are *R* = 0.22122321031012201221…<sub>4</sub> and *S* = 0.00222320320320331220…<sub>4</sub> (**Finite certificate**).

**Proposition 1.1 (strip, boxes, relaxations).**

1. For every *n* ≥ 0, *d*<sub>*n*+1</sub>(ln 2) = 0 exactly when (*S*<sub>*n*</sub>,*R*<sub>*n*</sub>) lies in the strip Δ = {(*s*,*r*) : {*s*+*r*} ∈ [0,1/4)}, because *X*<sub>*n*</sub> = {*S*<sub>*n*</sub>+*R*<sub>*n*</sub>}. Infinitely many zeros is equivalent to infinitely many visits to {{*s*+*r*} ∈ [1/16,1/4)} (Phase 47 §1).
2. For closed arcs *I* = [α,α+*i*] and *J* = [β,β+*j*], *I*×*J* ⊂ Δ exactly when [α+β, α+β+*i*+*j*] ⊂ [0,1/4) mod 1. In particular *i*+*j* < 1/4. The largest area is 1/64, at *i* = *j* = 1/8. Chris's box *B* = [1/16,3/16]×[−1/32,1/32] has *I*+*J* = [1/32,7/32] and area 1/128.
3. Every point of the open strip lies in such a box. "Relaxed, carry-inclusive" joint regions therefore exhaust the strip. No relaxation is weaker than the target itself.

**Proposition 1.2 (the box is strictly stronger).** For every base-4 normal *S* there is a real *y* whose base-4 digit 0 has density 7/16, while (*S*<sub>*n*</sub>, *y*<sub>*n*</sub>−*S*<sub>*n*</sub>) ∉ *B* for every *n*.

*Proof.* Let *d*<sub>*n*+1</sub>(*y*) = 0 when *n* is even and *S*<sub>*n*</sub> ∉ [1/16,3/16]. Otherwise let *d*<sub>*n*+1</sub>(*y*) = 1. If *S*<sub>*n*</sub> ∈ [1/16,3/16], then *y*<sub>*n*</sub> ≥ 1/4, so *y*<sub>*n*</sub>−*S*<sub>*n*</sub> ∈ [1/16,15/16) and ‖*y*<sub>*n*</sub>−*S*<sub>*n*</sub>‖ ≥ 1/16 > 1/32. Base-16 normality gives density 7/8 of even *n* = 2*k* with {16<sup>*k*</sup>*S*} ∉ [1/16,3/16]. □

**Proposition 1.3 (joint law and Fourier factorization).** Put *F*<sub>*h*</sub>(*N*;*x*) = *N*<sup>−1</sup>∑<sub>*n*<*N*</sub>e(*h*4<sup>*n*</sup>*x*). Then

```math
F_h(N;\ln 2)=\frac1N\sum_{n<N}e(hS_n)\,e(hR_n).
```

Along any *N*<sub>*i*</sub> with δ<sub>*N*<sub>*i*</sub></sub>(*S*,*R*) → λ, the first marginal of λ is Leb and *F*<sub>*h*</sub>(*N*<sub>*i*</sub>; ln 2) → λ̂(*h*,*h*). If every joint limit is a product Leb⊗ρ, then λ̂(*h*,*h*) = 0 for *h* ≠ 0 and ln 2 is base-4 normal. *Proof.* Use weak-* continuity of the projections and of (*s*,*r*) ↦ e(*h*(*s*+*r*)). □

## 2. The countermodel principle

**Lemma 2.1 (translation neutrality).** Let 𝒜 be the set of reals whose base-4 expansion eventually omits 0. This is the union over *J* of 4<sup>−*J*</sup>(ℤ + *K*), where *K* is the {1,2,3}-Cantor set, of Hausdorff dimension log 3/log 4 and Lebesgue measure 0. For a fixed *S*, the number *S* + *R* eventually omits 0 exactly when *R* ∈ 𝒜 − *S*. Thus a proof of OB-12 from properties of the pair (*S*,*R*) must use a property that fails for **every** *R*′ = *y* − *S* with *y* ∈ 𝒜. This holds because *S* + (*y*−*S*) = *y* for every real *y*. □

**Theorem B (normal two-component countermodels).**

(i) **Explicit.** For *J* ≥ 0 put *y*<sub>*J*</sub> = (⌊4<sup>*J*</sup> ln 2⌋ + 2/5)/4<sup>*J*</sup>. Its first *J* base-4 digits are those of ln 2, and its later digits repeat (12). It never has digit 0 after position *J*. The number *R*′<sub>*J*</sub> = *y*<sub>*J*</sub> − α<sub>2,3</sub> is binary normal (and base-4 normal) and irrational. It agrees with *R* to within 4<sup>−*J*</sup>. The joint orbit (*S*<sub>*n*</sub>, *R*′<sub>*n*</sub>), *n* ≥ *J*, lies on the two lines *s*+*r* ≡ 2/5, 3/5. The joint limit is the average of the uniform measures on these lines, and both of its marginals are Lebesgue.

(ii) **Generic.** Let ν be the uniform Bernoulli measure on base-4 digits {1,2}, and put *y* = (⌊4<sup>*J*</sup> ln 2⌋ + ξ)/4<sup>*J*</sup>. For ν-almost every ξ the following hold.
- (a) *R*′ = *y* − *S* is base-4 normal.
- (b) μ(*R*′) = μ(*y*) = 2.
- (c) μ<sub>2</sub>(*R*′) = μ<sub>2</sub>(*y*) = 1, where μ<sub>2</sub>(*x*) = 1 + limsup(−log<sub>2</sub>‖2<sup>*a*</sup>*x*‖)/*a*.
- (d) *R*′ and *y* are transcendental.
- (e) *R*′ has *R*-type heads on linear windows (Lemma 2.4).

In both cases *S* + *R*′ = *y* omits base-4 digit 0 (and 3) after position *J*.

*Proof of (i).* `binary_power_normal` with *d* = 1 gives binary normality of α<sub>2,3</sub>. The map *x* ↦ *y*<sub>*J*</sub> − *x* is rational affine, so `normal_affine_rat_iff` gives binary normality of *R*′<sub>*J*</sub>. The orbit of 2/5 under ×4 is {2/5, 3/5}. Along each parity class, *S* is equidistributed by base-16 normality. □

**Lemma 2.2 (normality of generic translates).** Let *t* be base-4 normal and let *y* have i.i.d. base-4 digits from ν on {1,2}. Then for ν-a.e. *y*, {*y*+*t*} is base-4 normal.

*Proof.* Write *a*<sub>*i*</sub> = *y*<sub>*i*</sub>+*t*<sub>*i*</sub> ∈ {1,…,5} and *V*<sub>*k*</sub> = ∑<sub>*i*>*k*</sub>*a*<sub>*i*</sub>4<sup>*k*−*i*</sup> ∈ (0,5/3]. The digits of {*y*+*t*} are *z*<sub>*k*</sub> = (*a*<sub>*k*</sub>+*c*<sub>*k*</sub>) mod 4 with carry *c*<sub>*k*</sub> = ⌊*V*<sub>*k*</sub>⌋ ∈ {0,1}. The carry rule is: *a*<sub>*k*+1</sub> ≥ 4 forces *c*<sub>*k*</sub> = 1, *a*<sub>*k*+1</sub> ≤ 2 forces *c*<sub>*k*</sub> = 0, and *a*<sub>*k*+1</sub> = 3 propagates *c*<sub>*k*</sub> = *c*<sub>*k*+1</sub>.

Fix a block length ℓ and words *u* ∈ {0,…,3}<sup>ℓ</sup>, *v* ∈ {1,2}<sup>ℓ</sup>. Along each residue class of *k* mod ℓ, the indicators that the *y*-block at *k* equals *v* are independent. Kolmogorov's strong law with the bounded deterministic weights 1[the *t*-block at *k* equals *u*] then shows that the joint frequency of (*u*,*v*) equals 4<sup>−ℓ</sup>2<sup>−ℓ</sup> almost surely. Countably many (*u*,*v*,ℓ) remain.

An *L*-word of *z* at *k* is a function of *a*<sub>*k*+1..*k*+*L*+*M*</sub>, except when *a*<sub>*k*+*L*+1..*k*+*L*+*M*</sub> are all 3. Under the product of uniform *t* and ν, P(*a* = 3) = 1/4, and (*y*+*t*) mod 1 is uniform. So every *L*-word has frequency within 2·4<sup>−*M*</sup> of 4<sup>−*L*</sup>. Let *M* → ∞. □

**Lemma 2.3 (exponents).** For every fixed real *t*, ν-a.e. ξ has μ(ξ−*t*) = 2 and μ<sub>2</sub>(ξ−*t*) = 1.

*Proof.* The depth-*h* hulls of supp ν are 4<sup>−*h*</sup>[*v*+1/3, *v*+2/3], separated by gaps ≥ (2/3)4<sup>−*h*</sup>. An interval of length ≤ 4<sup>−*h*</sup>/3 meets one hull, so ν(*B*(*c*,*r*)) ≤ 2√(6*r*) < 5√*r*.

For exponent 2+ε, take the band *q* ∈ [2<sup>*j*</sup>,2<sup>*j*+1</sup>) with radius *r*<sub>*j*</sub> = 2<sup>−*j*(2+ε)</sup> and centers *t*+*p*/*q*. The centers are spaced > 4<sup>−*j*−1</sup>. Each enlarged depth-(*j*+2) hull contains at most one center, so at most 2<sup>*j*+2</sup> centers are relevant. The band has ν-mass ≤ 20·2<sup>−ε*j*/2</sup>, and Borel–Cantelli finishes this part.

For μ<sub>2</sub>, the centers *t*+*p*/2<sup>*a*</sup> with radius 2<sup>−*a*(1+ε)</sup> and hulls at depth ⌈*a*/2⌉+1 give mass ≤ 20·2<sup>−ε*a*/2</sup>. Dirichlet's theorem supplies μ ≥ 2 for the almost surely irrational ξ−*t*. Nonsingular rational affine maps preserve μ, while integer shifts and division by powers of 4 (which are the only transformations applied below) preserve μ<sub>2</sub> by reindexing the powers of 2 (note per `r-a2d-log2-e-review-astra.md` that general rational translations do not preserve μ<sub>2</sub>: adding 1/3 to ∑<sub>*j*≥3</sub>2<sup>−(*j*!+1)</sup> drops μ<sub>2</sub> from ∞ to 1). □

*Proof of (ii).* Apply Lemma 2.2 with *t* = 1 − {4<sup>*J*</sup>*S*}, which is normal. Apply Lemma 2.3 with *t* = {4<sup>*J*</sup>*S*} and with *t* = 0. For (d), the algebraic numbers are countable and ν is atomless. Lemma 2.4 below gives (e). A countable intersection of full-measure sets has full measure. □

**Lemma 2.4 (R-type heads on linear windows; transfer of BA-221).** Put *D*′<sub>*k*</sub> = lcm{*j* ≤ *k* : *j* ∉ {3,9,27,…}}. Put *H*<sup>*R*</sup><sub>*k*</sub> = ∑<sub>*j*≤*k*, *j*∉3<sup>ℕ</sup></sub>2<sup>*k*−*j*</sup>/*j*. The actual tails are τ<sub>*k*</sub> = 2<sup>*k*</sup>*R* − *H*<sup>*R*</sup><sub>*k*</sub> = ∑<sub>*h*≥1, *k*+*h*∉3<sup>ℕ</sup></sub>2<sup>−*h*</sup>/(*k*+*h*).

For every real *R*′ and every *n*, set *H*′<sub>*n*</sub> = ⌊*D*′<sub>*n*</sub>(2<sup>*n*</sup>*R*′−τ<sub>*n*</sub>)⌋/*D*′<sub>*n*</sub> and *H*′<sub>*k*+1</sub> = 2*H*′<sub>*k*</sub> + [*k*+1∉3<sup>ℕ</sup>]/(*k*+1). This gives heads in *D*′<sub>*k*</sub><sup>−1</sup>ℤ with the exact *R*-recurrence and

```math
2^kR'-H'_k=\tau_k+2^{k-n}\varepsilon,\qquad 0\le\varepsilon<1/D'_n .
```

Since *D*′<sub>*k*</sub> ≥ lcm(1,…,*k*)/3 ≥ 2<sup>*k*</sup>/3 for *k* ≥ 7 (Nair, External input; replayed for *k* ≤ 250), the tails of *R*′ agree with the actual tails of *R* to within 3·2<sup>*L*−*n*</sup> across [*n*, *n*+*L*]. This holds for every real *R*′, including every countermodel. The BA-221 gauge shift *H*<sup>*R*</sup><sub>*k*</sub> + 2<sup>*k*−*n*</sup>ρ, with ρ ∈ *D*′<sub>*n*</sub><sup>−1</sup>ℤ, transfers verbatim. *Proof.* Use *D*′<sub>*k*</sub> \| *D*′<sub>*k*+1</sub> and (*k*+1) \| *D*′<sub>*k*+1</sub> when *k*+1 ∉ 3<sup>ℕ</sup>. The 3-part of *D*′<sub>*k*</sub> comes from 2·3<sup>*a*</sup> ≤ *k* and is at least 3<sup>⌊log<sub>3</sub>*k*⌋−1</sup>. □

**Consequence.** Separate properties of *S* and *R* cannot prove OB-12. This covers normality at any rate, irrationality exponents, transcendence, head lattices, recurrences and tail windows, and also uniform joint marginals.

## 3. The entropy budget

**Theorem A (entropy budget).** Let *S* be base-4 normal, *R* real and *X* = *S*+*R*. Suppose δ<sub>*N*<sub>*i*</sub></sub>(*R*) → ρ and δ<sub>*N*<sub>*i*</sub></sub>(*X*) → κ along a common subsequence. Then

```math
h(\rho)+h(\kappa)\ \ge\ \log 4 .
```

*Proof.* Pass to a further subsequence with δ<sub>*N*<sub>*i*</sub></sub>(*S*,*R*) → λ. Then λ is (*T*×*T*)-invariant with marginals Leb and ρ. The map Φ(*s*,*r*) = (*s*+*r*,*r*) is a homeomorphism of 𝕋² commuting with *T*×*T*, and Φ<sub>\*</sub>δ<sub>*N*</sub>(*S*,*R*) = δ<sub>*N*</sub>(*X*,*R*). So Φ<sub>\*</sub>λ has marginals κ and ρ.

Three facts combine. First, *h*(λ) ≥ *h*(Leb) = log 4, because the projection is a factor map. Second, *h*(λ) = *h*(Φ<sub>\*</sub>λ), because Φ is a conjugacy. Third, *H*(ℙ<sup>*n*</sup>×ℙ<sup>*n*</sup>) ≤ *H*<sub>κ</sub>(ℙ<sup>*n*</sup>) + *H*<sub>ρ</sub>(ℙ<sup>*n*</sup>) for the generator ℙ×ℙ, which gives *h*(Φ<sub>\*</sub>λ) ≤ *h*(κ)+*h*(ρ). □

The inequality is symmetric in *R* and *X*. It is an elementary joining argument with no novelty claimed. What is new here is the threshold, its sharpness (Theorem C) and the window form (Theorem D). The zero-entropy endpoint is Rauzy's normality-preserving class, already used in [Phase 18 §F4](../phase18/classical.md).

**Corollary A.1 (forced words).** Let *w* be a base-4 word and θ<sub>*w*</sub> = exp *h*<sub>top</sub>(Σ<sub>*w*</sub>) < 4, where Σ<sub>*w*</sub> is the *w*-avoiding shift. For a single digit, θ = 3.
- If **some** ρ ∈ 𝓛(*R*) has *h*(ρ) < log(4/θ<sub>*w*</sub>), then *w* occurs in ln 2 with positive upper density.
- If **every** ρ ∈ 𝓛(*R*) does, then *w* occurs with positive lower density.

For base-4 digit 0 the threshold is log(4/3) ≈ 0.28768 nats, or 0.41504 bits per base-4 digit.

*Proof.* Suppose the frequency of *w* tends to 0 along a subsequence, and take κ there. Then κ(int *C*<sub>*w*</sub>) = 0. For invariant κ, μ(*T*<sup>−*k*</sup>{0}) = μ({0}) shows that the only 4-adic rational that can carry an atom is 0. So κ = *a*δ<sub>0</sub> + (1−*a*)κ′, where κ′ charges no 4-adic rational and κ′(*C*<sub>*w*</sub>) = 0. Hence κ′ lives on the coding of Σ<sub>*w*</sub>, and *h*(κ) = (1−*a*)*h*(κ′) ≤ log θ<sub>*w*</sub>. Theorem A gives *h*(ρ) ≥ log(4/θ<sub>*w*</sub>) for every ρ along that subsequence. For the "some" form, start from the subsequence of ρ and refine. □

**Corollary A.2 (zero entropy; Rauzy, Phase 18 F4).** If every ρ ∈ 𝓛(*R*) has entropy 0, then every κ ∈ 𝓛(ln 2) has entropy log 4. So κ = Leb, and ln 2 is normal in base 4, and hence in base 2 (`normalIn_of_normalIn_pow`). In particular, ln 2 would be normal if *R* were rational or automatic, or had subexponential base-4 subword complexity.

**Corollary A.3 (quantitative).** Suppose sup<sub>ρ∈𝓛(*R*)</sub>*h*(ρ) ≤ *h*<sub>0</sub> < log(4/3). Let φ(*f*) = −*f* log *f* − (1−*f*)log(1−*f*) + (1−*f*)log 3, and let *f*<sub>\*</sub>(*h*<sub>0</sub>) ∈ (0,1/4] be the smaller root of φ = log 4 − *h*<sub>0</sub>. Then the lower density of digit 0 in ln 2 is at least (1 − *h*<sub>0</sub>/log 4)·*f*<sub>\*</sub>(*h*<sub>0</sub>), which tends to 1/4 as *h*<sub>0</sub> → 0. *Proof.* Use *h*(κ′) ≤ *H*<sub>κ′</sub>(ℙ) ≤ φ(κ′[0,1/4)) and *h*(κ) = (1−*a*)*h*(κ′) ≥ log 4 − *h*<sub>0</sub>, together with φ ≤ log 4. □

**Corollary A.4 (bias criterion).** Suppose that along some subsequence *R*'s base-4 digit 1, or digit 2, has limiting frequency ≥ 19/20. Then every base-4 digit of ln 2 has positive upper density. *Proof.* These digit intervals have atomless endpoints, so ρ gives them mass ≥ 19/20. Then *h*(ρ) ≤ *H*<sub>2</sub>(1/20) + (1/20)log 3 < log(4/3). The last inequality is equivalent to 60·20<sup>19</sup>·3<sup>20</sup> < 4<sup>20</sup>·19<sup>19</sup> (**Finite certificate**). □

**Corollary A.5 (uniqueness inside normal-difference families; quantitative Phase 18 F4.2).** Let 𝓕 be a set of reals with pairwise base-4-normal differences, for example {*c*α<sub>2,3</sub> : *c* ∈ ℚ<sup>×</sup>}. Then at most one *A* ∈ 𝓕 has sup<sub>ρ∈𝓛(ln 2 − *A*)</sub>*h*(ρ) < log 2. So at most one member of 𝓕 can meet the second hypothesis of Corollary A.1 for any single digit. *Proof.* For *A*<sub>1</sub> − *A*<sub>2</sub> = *R*<sub>2</sub> − *R*<sub>1</sub>, every limit measure is a factor of a joining of ρ<sub>1</sub> and ρ<sub>2</sub>. Its entropy is therefore < log 4, so it is not Lebesgue. □

**Theorem C (log(4/3) is sharp).** For every *L* ≥ 1 there is *y*<sub>*L*</sub> with all base-4 digits in {1,2,3} such that every ρ ∈ 𝓛(*y*<sub>*L*</sub> − *S*) satisfies

```math
\log\tfrac43\ \le\ h(\rho)\ \le\ \tfrac1L\log|D_L|\ \le\ \log\tfrac43+\tfrac1L\log(2L\log 4+1).
```

Here *D*<sub>*L*</sub> ⊂ (−4<sup>*L*</sup>,4<sup>*L*</sup>) is a covering set with *Y*<sub>*L*</sub> − *D*<sub>*L*</sub> ⊇ {0,…,4<sup>*L*</sup>−1}, where *Y*<sub>*L*</sub> is the set of *L*-digit integers with digits in {1,2,3}. The construction can copy any finite prefix of ln 2 first.

*Proof.* **Covering.** Draw *k* = ⌊2*L* log 4·(4/3)<sup>*L*</sup>⌋+1 shifts uniformly from (−4<sup>*L*</sup>,4<sup>*L*</sup>). A fixed *s* is missed with probability < exp(−*k*3<sup>*L*</sup>/(2·4<sup>*L*</sup>)) < 4<sup>−*L*</sup>, so a covering of size ≤ *k* exists. Fix *f*(*s*) ∈ *Y*<sub>*L*</sub> with *f*(*s*) − *s* ∈ *D*<sub>*L*</sub>.

**Coding.** Let *s*<sub>*b*</sub> be the aligned *L*-blocks of *S*. Put *y* = ∑<sub>*b*</sub>*f*(*s*<sub>*b*</sub>)4<sup>−*L*(*b*+1)</sup>. Then *y*−*S* = Ψ(*d*), where *d*<sub>*b*</sub> = *f*(*s*<sub>*b*</sub>)−*s*<sub>*b*</sub> ∈ *D*<sub>*L*</sub> and Ψ(*e*) = ∑*e*<sub>*b*</sub>4<sup>−*L*(*b*+1)</sup> mod 1. Ψ is continuous with Ψ∘σ = *T*<sup>*L*</sup>∘Ψ.

**Entropy.** Base-4<sup>*L*</sup> normality of *S* makes the shift-empirical measures of *d* converge to the Bernoulli measure β of *f*(*U*)−*U*, with *U* uniform. So 𝓛(*y*−*S*) = {ρ}, where ρ = *L*<sup>−1</sup>∑<sub>*r*<*L*</sub>*T*<sup>*r*</sup><sub>\*</sub>Ψ<sub>\*</sub>β. Affinity of entropy, factor monotonicity and *h*(ρ,*T*) = *h*(ρ,*T*<sup>*L*</sup>)/*L* give *h*(ρ) ≤ *H*(*f*(*U*)−*U*)/*L* ≤ log\|*D*<sub>*L*</sub>\|/*L*. The lower bound is Corollary A.1. □

**Finite certificate.** Greedy coverings have \|*D*<sub>*L*</sub>\| = 2, 3, 5, 8, 14 for *L* = 1,…,5. The lower bounds are (4/3)<sup>*L*</sup>, and the probabilistic bounds are 4, 10, 20, 36, 59. For *L* = 3 the verifier builds the block-coded avoider from 9,783 certified digits of *S*. It confirms that the result has no zero and that *y*−*S* = ∑*d*<sub>*b*</sub>4<sup>−3(*b*+1)</sup> on the prefix.

## 4. Stoneham windows and the finitary transfer

Put *A*<sub>*m*</sub> = ∑<sub>*i*=1</sub><sup>*m*</sup>3<sup>*m*−*i*</sup>2<sup>3<sup>*m*</sup>−3<sup>*i*</sup></sup>. It is odd and *A*<sub>*m*</sub> ≡ 1 mod 3.

**Lemma W (cleared windows).** For 3<sup>*m*</sup> ≤ 2*n*,

```math
4^nS=\text{integer}+\sigma_n+\tau_{2n},\qquad \sigma_n=\Bigl\{\frac{2^{2n-3^m}A_m}{3^m}\Bigr\},\qquad 0<\tau_{2n}<\frac{2^{1+2n-3^{m+1}}}{3^{m+1}} .
```

If moreover *n*+*L* ≤ (3<sup>*m*+1</sup>−1)/2, the base-4 *L*-word of *S* at *n* equals that of σ<sub>*n*</sub>. The order of 4 modulo 3<sup>*m*</sup> is exactly *P* = 3<sup>*m*−1</sup> (lifting the exponent: *v*<sub>3</sub>(4<sup>*k*</sup>−1) = 1 + *v*<sub>3</sub>(*k*)). Over any *P* consecutive *n* in the cleared range, σ<sub>*n*</sub> runs exactly once over the grid {(3*j*+2)/3<sup>*m*</sup> : 0 ≤ *j* < *P*}, which has mesh 1/*P*. The cleared window holds exactly 3*P* positions, so three full periods.

*Proof.* The head identity is exact summation. 2<sup>odd</sup> ≡ 2 mod 3 fixes the coset. Since 3 ∤ 4<sup>*L*</sup>*c*, we have {4<sup>*L*</sup>σ<sub>*n*</sub>} ≤ 1 − 3<sup>−*m*</sup>, and 4<sup>*L*</sup>τ<sub>2*n*</sub> < 3<sup>−*m*</sup> once 2*n*+2*L* ≤ 3<sup>*m*+1</sup>. □ **Finite certificate:** 64,240 word identities across *m* = 2,…,8 and *L* ≤ *L*<sub>max</sub>+2.

**Theorem D (window counting transfer).** Let *m* ≥ 2, *P* = 3<sup>*m*−1</sup> and *L* ≥ 1, with (3<sup>*m*</sup>+1)/2 ≤ *n*<sub>0</sub> and *n*<sub>0</sub>+*P*−1+*L* ≤ (3<sup>*m*+1</sup>−1)/2. Put *J* = {*n*<sub>0</sub>,…,*n*<sub>0</sub>+*P*−1}. Let *B*<sub>*L*</sub>(*z*;*J*) = {⌊4<sup>*L*</sup>*z*<sub>*n*</sub>⌋ : *n* ∈ *J*}, the set of *L*-words of *z* starting at positions in *J*.

- **(a)** Every word value of *S* on *J* occurs ⌊*P*/4<sup>*L*</sup>⌋ or ⌈*P*/4<sup>*L*</sup>⌉ times. So *B*<sub>*L*</sub>(*S*;*J*) contains all 4<sup>*L*</sup> words when 4<sup>*L*</sup> ≤ *P*.
- **(b)** For every real *R* and *X* = *S*+*R*, \|*B*<sub>*L*</sub>(*S*;*J*)\| ≤ 2\|*B*<sub>*L*</sub>(*X*;*J*)\|·\|*B*<sub>*L*</sub>(*R*;*J*)\|.
- **(c)** Suppose 4<sup>*L*</sup> ≤ *P* and *X* has no base-4 digit 0 at positions *n*<sub>0</sub>+1,…,*n*<sub>0</sub>+*P*+*L*−1. Then \|*B*<sub>*L*</sub>(*R*;*J*)\| ≥ 4<sup>*L*</sup>/(2·3<sup>*L*</sup>).
- **(d)** Let *p*<sub>*Z*</sub> be the empirical *L*-word distributions on *J*, and let *f̄* be the mean digit-0 frequency of *X* over the *L* coordinates. Then

```math
L\,\varphi(\bar f)\ \ge\ L\log4-\log\bigl(1+4^L/P\bigr)-H(p_R)-\log2 .
```

*Proof.* (a) follows from Lemma W and grid counting. (b) The word of *S* is (word of *X* − word of *R* − β) mod 4<sup>*L*</sup>, where β = [{4<sup>*L*</sup>*X*<sub>*n*</sub>} < {4<sup>*L*</sup>*R*<sub>*n*</sub>}] ∈ {0,1}. This is the *L*-word form of the Phase 45 collective-carry identity. (c) follows from (a) and (b) with \|*B*<sub>*L*</sub>(*X*;*J*)\| ≤ 3<sup>*L*</sup>. (d) Combine *H*(*p*<sub>*S*</sub>) ≤ *H*(*p*<sub>*X*</sub>) + *H*(*p*<sub>*R*</sub>) + log 2 with the min-entropy bound *H*(*p*<sub>*S*</sub>) ≥ *L* log 4 − log(1+4<sup>*L*</sup>/*P*), and with *H*(*p*<sub>*X*</sub>) ≤ ∑<sub>*i*</sub>φ(*f*<sub>*i*</sub>) ≤ *L*φ(*f̄*) by concavity. □

The progression *n*<sub>0</sub>, *n*<sub>0</sub>+2, …, *n*<sub>0</sub>+2(*P*−1) also works, because 16 also has order *P* mod 3<sup>*m*</sup>.

**Corollary D.1 (exact scale of the sliding-window idea).** Suppose that for infinitely many *m* ≥ 5, *R*'s digit string on some full period *J* has fewer than 4<sup>*L*</sup>/(2·3<sup>*L*</sup>) distinct *L*-words for some *L* with 4<sup>*L*</sup> ≤ 3<sup>*m*−1</sup>. Then OB-12 holds, with a zero in each such window. Two special cases suffice:
- a constant run of *R* of length *P*+2 inside the cleared window (*L* = 3, since 64/54 > 1);
- agreement of *R*, on *J* plus *L* further positions, with a purely periodic word of period π < 4<sup>*L*</sup>/(2·3<sup>*L*</sup>) ≈ *P*<sup>0.2075</sup>/2.

**Quantitative scales.** The required run length is *P* = 3<sup>*m*−1</sup>, between 2*n*/7 and 2*n*/3 at position *n*. A random-like *R* has runs of length about log<sub>4</sub>*n*. A run of length *P* at position *a* would put ln 2 within 4<sup>−*a*−*P*</sup> of a rational with denominator 3<sup>*m*+1</sup>4<sup>*a*</sup>. That is restricted exponent at most 1 + 2/3 < 2, which neither Marcovecchio's μ(ln 2) < 3.5746 nor GF-182 excludes. Sub-period windows would need short-segment equidistribution for 4<sup>*n*</sup> mod 3<sup>*m*</sup> (Korobov-type exponential sums), which is not supplied here. The hypothesis on *R* would remain of the same kind.

**Finite certificate (actual *R*, first full period of each window).**

| *m* | *P* | *L* | \|*B*<sub>*L*</sub>(*R*;*J*)\| | \|*B*<sub>*L*</sub>(ln 2;*J*)\| | threshold | zeros of ln 2 on *J* | longest *R*-run in window |
|---|---|---|---|---|---|---|---|
| 5 | 81 | 3 | 50 | 44 | 2 | 14 | 6 |
| 6 | 243 | 3 | 64 | 62 | 2 | 53 | 5 |
| 7 | 729 | 4 | 243 | 241 | 2 | 197 | 5 |
| 8 | 2187 | 5 | 903 | 907 | 3 | 537 | 6 |

The value 903 is the random-model expectation 1024(1−e<sup>−2187/1024</sup>) ≈ 903. *R* is far from the criterion. The borrow identity β ∈ {0,1} is checked at every (*n*,*L*). The countermodels give 972 (*R*′ = 2/5−*S*) and 1024 (3/7−*S*) at *m* = 8, *L* = 5. These are above the forced bound, as Theorem D requires.

## 5. Single-digit Fourier threshold

**Proposition F.** Put *a* = 7072/10000, so *a*² > 1/2. Let *p*(*u*) = ∑<sub>*k*≤4</sub>*c*<sub>*k*</sub>*u*<sup>*k*</sup> with

```math
(c_0,\dots,c_4)=\Bigl(-\tfrac{3297}{40000},\,-\tfrac{432011}{10^6},\,-\tfrac{174787}{500000},\,\tfrac{932011}{10^6},\,\tfrac{931989}{10^6}\Bigr).
```

Sturm sequences show *p* < 0 on [−1,*a*] and *p* < 1 on [*a*,1] (**Finite certificate**). Hence *P*(*t*) = *p*(cos 2π(*t*−1/8)) ≤ 1<sub>[0,1/4)</sub>({*t*}). Its expansion is *P*(*t*) = *c̄*<sub>0</sub> + ∑<sub>*h*=1</sub><sup>4</sup>*a*<sub>*h*</sub>cos 2π*h*(*t*−1/8), with

```math
\bar c_0=\tfrac{738271}{8000000},\quad (a_1,a_2,a_3,a_4)=\Bigl(\tfrac{1067989}{4000000},\tfrac{116483}{400000},\tfrac{932011}{4000000},\tfrac{931989}{8000000}\Bigr).
```

For every real *x* and every *N* ≥ 1,

```math
\#\{n<N:\ d_{n+1}(x)=0\}\ \ge\ \bar c_0N-\sum_{h=1}^{4}|a_h|\,\Bigl|\sum_{n<N}e(h4^nx)\Bigr| .
```

So digit 0 has lower density ≥ *c̄*<sub>0</sub> − limsup ∑\|*a*<sub>*h*</sub>\|\|*F*<sub>*h*</sub>(*N*;*x*)\|. The threshold is *c̄*<sub>0</sub>/∑\|*a*<sub>*h*</sub>\| = 738271/7261649 > 1/10.

The sums for *h* = 1 and *h* = 4 differ by at most 2, since e(4*x*<sub>*n*</sub>) = e(*x*<sub>*n*+1</sub>). Merging them gives the coefficient \|*a*<sub>1</sub>e(−1/8) − *a*<sub>4</sub>\| < 0.2025, and the threshold becomes > 1/8.

For comparison, the Selberg minorant gives 1/4 − 1/5 = 0.05. A floating-point linear program over degree-4 minorants returns ≈ 0.09235 (numerical observation, not certified).

**Decomposition test.** By Proposition 1.3, normality of *S* removes *N*<sup>−1</sup>∑e(*hS*<sub>*n*</sub>) but places no constraint on the product with e(*hR*<sub>*n*</sub>). For the normal countermodel *R*′<sub>*J*</sub>, *F*<sub>*h*</sub>(*N*;*y*<sub>*J*</sub>) → (e(2*h*/5)+e(3*h*/5))/2. The moduli are cos(π/5), cos(2π/5), cos(2π/5), cos(π/5), so ∑\|*a*<sub>*h*</sub>\|\|*F*<sub>*h*</sub>\| ≈ 0.47 > *c̄*<sub>0</sub>, as the theorem requires for an avoider. Bounding *F*<sub>*h*</sub>(*N*; ln 2) below the threshold is a joint statement about (*S*,*R*).

## 6. The irrationality status of R

**Proposition I.**

1. If *R* ∈ ℚ, then ln 2 = α<sub>2,3</sub> + *R* is binary normal (`binary_power_normal` and `normal_affine_rat_iff`). It is then base-4 normal, so OB-12 holds. The degenerate case of the decomposition is the favorable one.
2. Suppose *R* = *a*/*b*. For *n* = 3<sup>*j*</sup>,

```math
\|b\,n\,2^n\ln 2\|=\Bigl\|b\sum_{i>j}3^{j-i}2^{3^j-3^i}\Bigr\|<\frac b3\bigl(1+2^{-4n}\bigr)2^{-2n}.
```

So *R* ∉ ℚ would follow from ‖*D*2<sup>*n*</sup> ln 2‖ > 2<sup>−(2−δ)*n*</sup> with *D* = *bn* along *n* = 3<sup>*j*</sup>. GF-182 supplies exponent 2.376664 > 2, which is not enough. Marcovecchio's μ(ln 2) < 3.5746 is not enough either: the Stoneham truncations would give ln 2 approximations of quality *Q*<sup>−3+*o*(1)</sup>, so μ < 3 would be needed. This lane does not establish irrationality of *R*. A published transcendence result might imply it (algebraic independence of Mahler values and logarithms), but none was verified here.
3. **Finite certificate.** The least-denominator rational in a width-2<sup>−3999</sup> enclosure of *R* has a 2,000-bit denominator. So *R* ≠ *a*/*b* for every *b* < 2<sup>1999</sup>. The two-sided size bound in item 2 is checked exactly for *j* = 1,…,4.

## 7. Mechanisms against the countermodel

| Mechanism | Holds for some *R*′ = *y* − α<sub>2,3</sub> with *y* avoiding 0? | Verdict |
|---|---|---|
| *S* normal at any rate, including exact full-period uniformity on cleared windows | Yes, for every *R*′ (*S* is fixed) | Insufficient |
| *R* binary or base-4 normal | Yes, B(i) explicitly and B(ii) generically | Insufficient |
| *R* irrational, transcendental, μ = 2, μ<sub>2</sub> = 1 | Yes, B(ii) | Insufficient |
| *R*-head lattice *D*′<sub>*k*</sub>, exact recurrence, tail windows, gauge | Yes on linear windows for every real (Lemma 2.4); unbounded chains are gauge-invariant (BA-221) | Insufficient |
| Uniform marginals of the joint orbit | Yes, B(i): joint law on two lines | Insufficient |
| Bounds on *F*<sub>*h*</sub>(*N*; ln 2) from *S*-normality and \|e(*hR*<sub>*n*</sub>)\| = 1 | Yes, B(i): limits of modulus up to cos(π/5) | Insufficient |
| Chris's box visits | No (they force zeros) | Stronger than the target (Proposition 1.2) |
| Relaxed carry-inclusive joint regions | No | Their union is the strip, which is equivalent to the target |
| *R*-runs ≥ *P*+2, *R* near a short-period rational orbit, low window complexity, entropy < log(4/3), digit bias ≥ 19/20 | **No, for every avoider** (Theorems A and D) | Sufficient. Sharp at log(4/3) (Theorem C). Expected false for the actual *R* (§8 and the table in §4) |
| Multi-ray or multi-prime splits | Theorems A and C hold for any normal piece | No lowering of the threshold. Corollary A.5 allows at most one low-entropy remainder per normal-difference family |

## 8. The frontier

**Proposition 8.1 (fixed-length & limiting structure under joint normality).** If (α<sub>2,3</sub>, ln 2) is jointly normal, meaning δ<sub>*N*</sub>(*S*,*X*) → Leb on 𝕋², then 𝓛(*R*) = {Leb}. In that case every limiting/fixed-length sufficient hypothesis on *R* in §3 (low entropy < log(4/3), digit bias ≥ 19/20, and constant runs occupying a fixed prefix proportion) fails, as does any fixed-length *L* word-deficiency test on full Stoneham periods. *Scope repair per `r-a2d-log2-e-review-astra.md` (Major A2-1):* joint normality does **not** by itself exclude the growing-word-length window criterion Corollary D.1 with *L* = *L*(*m*) → ∞ (which Astra illustrates with a jointly normal splice using cyclic de Bruijn words on sparse late Stoneham periods), nor is statistical dependence necessary for every proof using the decomposition (an independent product joining of (*S*,*R*) itself forces normality of *S*+*R*). *Proof.* (*s*,*x*) ↦ (*s*,*x*−*s*) is a Lebesgue-preserving automorphism of 𝕋². □

Cross-provider AI review (`notes/phase50/r-a2d-log2-e-review-astra.md`) is not independent human peer review.

Joint normality of (α<sub>2,3</sub>, ln 2) is the natural heuristic expectation. This is stated as heuristic only, with no claim attached.

**First unresolved arithmetic inequality (Open).** Write *m* = ⌊log<sub>3</sub>(2*n*)⌋ and

```math
\rho_n=\Bigl\{\sum_{j\le2n,\ j\notin\{3,9,27,\dots\}}\frac{2^{2n-j}}{j}\ +\ \frac{2^{2n-3^m}A_m}{3^m}\Bigr\}.
```

The target is that for every *N* some *n* ≥ *N* has 1/32 ≤ ρ<sub>*n*</sub> < 1/4.

The bracket is exactly the Taylor head *R*<sub>2*n*</sub>, so this is equivalent to OB-12 by the Phase 47 residue criterion. The verifier checks the split identity for 6 ≤ *n* ≤ 120. In that range it finds 25 hits, and for each hit ln 2 has a base-4 zero among digits *n*+1,…,*n*+6 (finite lookahead check).

The decomposition only rewrites the residue as an explicit periodic 3-power part plus the complementary head *H*<sup>*R*</sup><sub>2*n*</sub>. The 3-power part runs over the grid once per period, and the complementary head carries all of the BA-221 gauge freedom. Any proof must locate the numerator of *H*<sup>*R*</sup><sub>2*n*</sub> modulo *D*′<sub>2*n*</sub> relative to the moving target [1/32 − σ<sub>*n*</sub>, 1/4 − σ<sub>*n*</sub>). An equivalent route is to prove one of the §3–§4 structure hypotheses on *R*, which by Proposition 8.1 would require dependence between ln 2 and α<sub>2,3</sub>.

## 9. Replay receipts

`python -B scripts/phase50_a2_log2_decomp_opus.py` and `python -B -O scripts/phase50_a2_log2_decomp_opus.py` both exit 0 in about 2.0 s on the Windows host. Each prints 64 lines ending `ALL CHECKS PASSED: 95639 checks`, and `cmp` reports the two outputs byte-identical. The stdout SHA-256 (CRLF) is `479ea725cb4d3744ad7941cb148dadb58c25723d125a1b9f049e901c348e8971`, and the script SHA-256 is `f6c6b559416429ab907745cd4fc821c5b34614acdd6331bdcd9a5e9191d934b8`.

The verifier contents:
- 19,794-bit enclosures and 9,849 certified base-4 digits each of ln 2, *S* and *R*.
- Lemma W: *A*<sub>*m*</sub> congruences, exact orders, the grid, and 64,240 word identities.
- Theorem D (a)–(c) on the actual decomposition and on four rational avoiders, including *y*<sub>20</sub>.
- *R*-run lengths.
- Covering sets for Theorem C and the *L* = 3 block-coded avoider.
- The Sturm certificate, Chebyshev identity and thresholds of Proposition F.
- The denominator certificate for *R* and the size bounds of Proposition I.
- The split-residue identity, the *R*-head lattice and *D*′<sub>*k*</sub> ≥ 2<sup>*k*</sup>/3 for 7 ≤ *k* ≤ 250.
- Box visits: 66 among 2,447 zeros of ln 2 for *n* < 9,841, all of them zeros.
- The bias inequality.

All digit counts are finite measurements only.

## 10. Suggested registry entries and Lean targets

These are suggestions only; this lane edits no registry or benchmark file.
- **GF candidate:** "Entropy budget for normal-plus-remainder decompositions." This covers Theorem A, Corollaries A.1–A.5, sharpness (Theorem C) and the window counting transfer (Theorem D) for ln 2 = α<sub>2,3</sub> + *R*.
- **BA candidate:** "Translation neutrality of ln 2 = α<sub>2,3</sub> + *R*: normal, μ = 2, gauge-compatible remainders permit base-4 zero omission." This covers Theorem B and Lemma 2.4, with bypass condition Proposition 8.1 or (U).

Lean targets, in rough order of difficulty:
1. Theorem D(b), a pure floor and counting statement.
2. Lemma W: the *A*<sub>*m*</sub> congruences, the order of 4 mod 3<sup>*m*</sup> and the grid.
3. B(i), from `binary_power_normal`, `normal_affine_rat_iff` and the digits of 2/5.
4. Proposition F's polynomial inequality, by interval or Sturm arithmetic.

Theorem A needs Kolmogorov–Sinai entropy, which is not currently available in this codebase.
