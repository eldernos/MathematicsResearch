# Phase 36 Wave I: exact cyclotomic spectra and quantitative arithmetic transfer (Tracks H and I)

Baseline `4f395ec6d521132d9c0a890c9ed2c083138691c0` (repaired per [R2 review](reviews/r2-spectra-transfer-sol.md)). Author: Claude Sonnet 5.5 (High), research sub-agent. Cross-model review is not independent human peer review. Nothing in `docs/registry/`, `docs/benchmarks/`, `README.md` or `site/` was edited, so every statement below is a proposal for later registration.

Evidence labels follow `AGENTS.md`. **Lean-supported paper proof** means the cell, orbit and classification inputs are kernel-verified (`NormalityChecker/CyclotomicCell.lean`, `CyclotomicFourier.lean`, `CyclotomicClassification.lean`) and the assembly is written here. **Finite certificate** means an exact check in [the script](../../scripts/phase36_spectra_transfer_sonnet.py) of a finite instance. No asymptotic claim is inferred from a computation. `S1`–`S12` below name script sections.

## Summary of results

| Id | Result | Label |
| --- | --- | --- |
| H1 | Exact all-prefix word law for every signed integer-weight cyclotomic combination at an odd prime *p*, with one-sided canonical tails at **both** atoms 0^∞ and (*b*−1)^∞ | Lean-supported paper proof |
| H2 | Exact cutoff curve, dimension pair, digit-frequency intervals and discrepancy spectrum; rigidity *α* < *β*; sharp inequality *β*/(1−*β*) ≤ *p*·*α*/(1−*α*) with equality iff the resonant cells form one cyclic run | Paper proof; exhaustive finite check of 8772 patterns (S3) |
| H3 | **Complete classification** of the attainable pairs: for fixed *p*, exactly {(1,1)} ∪ {rational 0 < *α* < *β* < 1 : *β*/(1−*β*) ≤ *p* *α*/(1−*α*)}; every rational pair occurs for some *p* | Paper proof; 98 constructed instances verified exactly (S4, S5) |
| H4 | Rational-affine images (*h*/*d*)*U* + *r* have limit laws *c*λ + (multiple periodic atoms), with explicit eventually periodic atom data; explicit order-2-normal non-normal number | Paper proof (kernel orbit lemma in base *b*^ℓ); S6, S12 |
| H5 | Invariance of Haar mass, entropy, finite-state dimensions and the uniform floor under *qE*ₐ-type translations and power radices (digit/discrepancy spectra depend on the translated atoms); non-power radices open | Paper proof |
| I2.1 | Quantitative translation inequality with √*d* in place of *d*, for any finite invariant rigid set Γ | Paper proof; constants S8 |
| I2.2 | Sparse-remainder class on prefixes (Euler, Jacobi cube, theta, twisted theta, lacunary) with explicit exceptional counts and rate (log *N*)^(−1/2); plus qualitative prefix grid concentration for *E*ₐ² via Landau–Ramanujan | Paper proof; S9 |
| I2.3 | Barrier: the full-language union bound in I2.1 cannot decay for any irrational remainder (Morse–Hedlund) | Paper proof |
| I2.4 | Lebesgue-mass spectrum and entropy spectrum of every cluster set (on any fixed window family where *z* has zero-entropy clusters) are invariant under adding *z* | Paper proof (entropy affineness + maximal-entropy uniqueness) |
| I3.1 | **Lossless** transfer of the uniform Bernoulli floor under rational-affine maps and grid-concentrated translation | Paper proof (elementary) |
| I3.2 | Explicit infinite families with a uniform floor, with explicit rational floor values and the bound *α* ≥ 1/(*p*(*p*−1)*S*) | Paper proof |
| I3.3 | Floor dichotomy: for these families the normalized floors stabilize once *b*^L > 2*D* (where *D* = lcm(*Q*, *S*₀, *D*_Γ) uses the reduced support denominators), excluding de Bruijn mixtures with infinitely many order weights | Paper proof; S10 |
| I1.1 | Affine witness spacing improved from ℓ + ⌈log_b 4⌉ to ℓ + 1 (source length 17 → 13 in the Phase 35 example) | Paper proof; 60 certificates (S10) |

## 1. Setting and kernel inputs

Fix an odd prime *p*, an integer *b* ≥ 2 with *p* ∤ *b*, and *o* = ord_p(*b*). Let ℰ ⊂ ℕ₊ be finite and **p-independent** (no two elements have ratio a power of *p*), with integer weights *c*ₘ ≠ 0, and *S* = max ℰ. Define

```math
U=(p-1)\sum_{m\in \mathcal{E}}c_m\sum_{j\ge0}p^{-j}b^{-mp^{j}} .
```

Weights may have either sign. Rational weights reduce to this form by clearing denominators, and a *p*-dependent ℰ reduces to a *p*-independent one with initial rational corrections (Section 4 treats rational translation). For a cell index *u* in [*S*, *pS*) put *d*ₘ(*u*) = max{*d* : *m*·*p*^*d* ≤ *u*}, the cell polynomial *P*ᵤ(*X*) = Σₘ *c*ₘ *p*^(−*d*ₘ(*u*)) *X*^*m*, and call *u* **resonant** when the cyclotomic polynomial Φₒ divides *P*ᵤ. Let *R* be the set of resonant cells, ρ = |*R*|, and let *R*₊, *R*₋ be the classes with positive and negative tail sign defined next. For *u* put σ(*u*) = min{*m**p*^(*d*ₘ+1)} and Λ(*u*) = Σ over the *m* attaining the minimum of *c*ₘ *p*^(−*d*ₘ−1). By *p*-independence the minimum is attained once, so Λ(*u*) ≠ 0.

**Kernel inputs.** (K1) For *n* = *u**p*^*k* + *i*, *i* < *p*^*k*, the completed prefix is *Z*/*p*^(*k*+*E*) for an integer *Z*, and *Z* ≡ *A* *b*^*i* modulo *p*^(*k*+*E*) with *A* the lift of −*b*^(*u**p*^*k*)·(cell value) (proved inside the proof of `CyclotomicCell.model`, lines 66–85). The cell value vanishes exactly when Φₒ | *P*ᵤ. (K2) On a cell with nonvanishing value, every nonzero Fourier character has partial sums *o*(*p*^*k*) over every initial segment, uniformly in the segment length (`CyclotomicFourier.character`, from `stoneham_orbit_small`). That lemma holds for every base *b*′ > 1 coprime to *p*. (K3) All of this holds for signed integer weights.

## 2. Track H: exact distribution laws

### H1. Cell law with signed tails

**Theorem H1 (Lean-supported paper proof).** There is *k*₀ such that for every resonant cell *u*, every *k* ≥ *k*₀ and every *n* in [*u**p*^*k*, (*u*+1)*p*^*k*):

```math
b^nU=P_n+\tau_n,\qquad P_n\in\mathbb Z,\qquad \operatorname{sign}\tau_n=\operatorname{sign}\Lambda(u),\qquad 0<|\tau_n|\le C\,p^{-k}.
```

Here *P*ₙ is the completed prefix (terms with *m* *p*^*j* ≤ *n*) and τₙ the omitted tail. Consequently the first *L* digits of {*b*^*n* *U*} are 0^*L* when Λ(*u*) > 0 and (*b*−1)^*L* when Λ(*u*) < 0, for all *k* ≥ *k*₀(*L*). On nonresonant cells every fixed word has empirical frequency *b*^(−*L*) up to *o*(*p*^*k*) over every initial segment. Writing *Z*±(*N*) for the number of positions *n* < *N* in resonant cells of sign ±, and ζ = (*Z*₊+*Z*₋)/*N*, for each fixed nonempty word *w* of length *L*,

```math
f_w(N)=(1-\zeta(N))\,b^{-L}+\frac{Z_+(N)}N1_{w=0^L}+\frac{Z_-(N)}N1_{w=(b-1)^L}+o(1),
```

uniformly in the cutoff *N*.

**Proof.** (K1) with A ≡ 0 gives *P*ₙ = *Z*/*p*^(*k*+*E*) ∈ ℤ, because the completed terms for *m* in the cell are exactly those with *j* ≤ *k* + *d*ₘ(*u*), by the definition of depth and *n* < (*u*+1)*p*^*k* ≤ *m**p*^(*k*+*d*ₘ+1). The omitted tail is τₙ = (*p*−1) Σₘ *c*ₘ Σ_{*j*>*k*+*d*ₘ} *p*^(−*j*) *b*^(*n*−*m**p*^*j*). All indices in it satisfy *m* *p*^*j* ≥ σ(*u*)*p*^*k* ≥ (*u*+1)*p*^*k* ≥ *n*+1. The leading value σ(*u*)*p*^*k* is attained by a single pair. Every other value is a distinct multiple of *p*^*k*, so it is at least σ(*u*)*p*^*k* + *p*^*k*. Hence

```math
\tau_n=(p-1)\,p^{-k}\Lambda(u)\,b^{\,n-\sigma(u)p^k}\,(1+O(b^{-p^k})),
```

and the relative error is uniform in *n*, since *n* ≤ σ(*u*)*p*^*k*. This gives the sign and |τₙ| ≤ *C**p*^(−*k*). A point at distance less than *b*^(−*L*) above an integer begins 0^*L*; a point below an integer by less than *b*^(−*L*) has fractional part in (1−*b*^(−*L*), 1) and begins (*b*−1)^*L*. This is the side-of-approach convention required for the canonical expansion.

On a nonresonant cell, (K2) bounds every fixed nonzero character sum by *o*(*p*^*k*) uniformly in the partial length. Continuous upper and lower approximants of a cylinder indicator then give count − *T*·*b*^(−*L*) = *o*(*p*^*k*) for the first *T* ≤ *p*^*k* positions; Lebesgue measure has no atoms, so zero endpoints cause no loss. A scale has at most (*p*−1)*S* cells, and the cumulative error through any cutoff is *o*(*N*) by geometric summation over scales. Counting complete words instead of starts changes the count by at most *L* − 1. The finitely many early scales *k* < *k*₀(*L*) contribute *O*(1). ∎

**Scope.** The statement is for prime *p*. For a prime power *c* = *p*^*a* the same proof applies with cells *u**c*^*k*, depth taken in base *c*, cell polynomial Σ *c*ₘ *c*^(−*d*ₘ) *X*^*m*, test Φₒ with *o* = ord_p(*b*), clearing factor *c* − 1, and (K2) applied at scale *k*′ = *a**k*. **Paper proof (reduction), not formalized.** Instance check S11: for *c* = 9, *b* = 2, weights (9, 1) on exponents (2, 3), the cells 18, …, 26 are classified resonant and the predicted positive tails are confirmed at *k* = 3. For a composite *c* with two or more prime factors the criterion should be simultaneous vanishing at every prime, but the mixed-modulus orbit estimate is not available: **Open**.

### H2. Spectrum, rigidity and the sharp inequality

For *t* in [*S*, *pS*] put *f*(*t*) = ρ/(*p*−1) + |*R* ∩ [*S*,*t*)|-measure (the Lebesgue measure of the resonant cells below *t*), ζ(*t*) = *f*(*t*)/*t*, and similarly ζ±(*t*) with ρ± and the sign class. Extend *f* by *f*(*pt*) = *p* *f*(*t*).

**Theorem H2 (paper proof).**

1. The set of accumulation points of (*Z*₊(*N*)/*N*, *Z*₋(*N*)/*N*) is exactly the closed curve {(ζ₊(*t*), ζ₋(*t*)) : *t* ∈ [*S*, *pS*]}. This follows from *N* = ⌊*t**p*^*k*⌋: scales before *k* contribute ρ±(*p*^*k*−1)/(*p*−1) and the current scale contributes *p*^*k* times the resonant measure below *t*.
2. ζ′ = (1_R − ζ)/*t*. Hence ζ increases inside resonant cells (where ζ < 1), decreases inside nonresonant cells (where ζ > 0), and its extrema occur at integers: the maximum at the right end of a resonant run, the minimum at its left end.
3. Every cluster is (1−ζ)β + ζ₊δ_(0^∞) + ζ₋δ_((b−1)^∞), of entropy exactly (1−ζ) log *b*. By the entropy characterization of finite-state dimensions (Phase 32), with *m* = min ζ and *M* = max ζ,

```math
(\dim_{FS},\operatorname{Dim}_{FS})=(1-M,\;1-m).
```

4. The limit set of the frequency of digit 0 is the interval image of *t* ↦ (1−ζ(*t*))/*b* + ζ₊(*t*), that of digit *b*−1 uses ζ₋, and that of any other digit is [(1−*M*)/*b*, (1−*m*)/*b*]. For the Phase 35 triple (*b* = 2, ζ₋ = 0) the digit-1 interval is [1/6, 7/18]. The limsup and liminf of the interval discrepancy of the prefix orbit are *D*⁺ = *M* and *D*⁻ = *m*. A split into the two atoms does not matter: the interval discrepancy of (1−ζ)λ + ζ₊δ₀ + ζ₋δ₁ is ζ₊ + ζ₋, and the discrepancy is continuous under perturbations tending to zero (`CircleDiscrepancy.lean`, which depends only on the circle position). Thus dim_FS = 1 − *D*⁺ and Dim_FS = 1 − *D*⁻ for every member.
5. **Rigidity.** If ℰ has at least two elements, a resonant run cannot cross a depth-switch boundary: if cells *u* and *u*+1 are both resonant then no exponent switches depth at *u*+1, because a single *m* changes *P*ᵤ(ζ) by the nonzero amount −(1−1/*p*) *c*ₘ *p*^(−*d*) ζ^*m* (ζ a primitive *o*-th root of unity, |ζ| = 1; by *p*-independence at most one *m* switches at a given cell). Every *m* < *S* has exactly one switch value *m* *p*^*e* in (*S*, *pS*), so some boundary inside the scale is not crossed and not all cells are resonant. Hence the maximum of ζ is below 1 and the pair is either (1,1) (ρ = 0, the combination is normal; this also covers |ℰ| = 1) or satisfies 0 < *α* < *β* < 1 with *α* = 1−*M*, *β* = 1−*m*. In particular **no member has dim_FS = Dim_FS in (0,1)**.
6. **Sharp inequality.** Write θ(*x*) = *x*/(1−*x*). Then θ(*β*) ≤ *p* θ(*α*), with equality iff the resonant cells form a single run in the cyclic order of scales.

**Proof of 6.** *f* is nondecreasing with slopes in {0,1}, and ζ = *f*/*t* is invariant under *t* ↦ *pt*. Let ζ(*t*ₘ) = *m*, and let *t*_M ∈ [*t*ₘ, *p**t*ₘ] be a point with ζ(*t*_M) = *M*. Slope at most one gives *M* *t*_M − *m* *t*ₘ ≤ *t*_M − *t*ₘ, i.e. *t*_M ≥ *t*ₘ(1−*m*)/(1−*M*). Monotonicity of *f* on [*t*_M, *p**t*ₘ] gives *m* *p* *t*ₘ = *f*(*p**t*ₘ) ≥ *f*(*t*_M) = *M* *t*_M ≥ *M* *t*ₘ(1−*m*)/(1−*M*). Dividing by *m* *t*ₘ yields *p* ≥ *M*(1−*m*)/(*m*(1−*M*)) = θ(*β*)/θ(*α*). Equality forces both inequalities to be tight, which is exactly one resonant run followed by one nonresonant run. Finite check S3: all 8772 nonempty proper resonance patterns for (*p*,*S*) ∈ {(3,2),(3,3),(3,4),(5,2),(5,3),(7,2)} satisfy strict *α* < *β* and the inequality; the 418 equality cases are single cyclic runs. ∎

For the Phase 35 triple: *p* = 7 and θ(7/9) = 7/2 = 7·θ(1/3), the equality case; *R* = {3,4,5,6} is one run (S1).

### H3. Which pairs occur

**Theorem H3 (paper proof, with exact verified instances).** Let *p* be an odd prime. The set of pairs (dim_FS, Dim_FS) realized by members of the family at *p*, over all bases *b* coprime to *p* and all weights, equals

```math
\{(1,1)\}\ \cup\ \Bigl\{(\alpha,\beta)\in\mathbb Q^2:\ 0<\alpha<\beta<1,\ \tfrac{\beta}{1-\beta}\le p\,\tfrac{\alpha}{1-\alpha}\Bigr\}.
```

Every rational pair 0 < *α* < *β* < 1 is realized for every sufficiently large prime *p*, in particular for the least odd prime *p* ≥ θ(*β*)/θ(*α*). Both tail signs and any prescribed sign pattern on the runs except one forced final sign (flipped by *c* ↦ −*c*) are realized.

*Necessity* is H2 (items 5 and 6), and ζ is rational. *Sufficiency* is a construction.

**Staircase lemma.** Let *M* = {*m*₁ < … < *m*_K} ⊂ (*S*/*p*, *S*]. This set is *p*-independent. For *u* in [*S*, *pS*), *d*ₘ(*u*) = 1 exactly when *p**m* ≤ *u*, otherwise 0. The cells split into stages *j* = 0, …, *K*: stage *j* = [*p**m*ⱼ, *p**m*ⱼ₊₁) with the conventions *p**m*₀ = *S* and *p**m*_{K+1} = *pS*. Suppose also *o* | *m*ᵢ for all *i*. Then *X*^(*m*ᵢ) ≡ 1 modulo *X*^*o* − 1, so Φₒ | *P*ᵤ iff Σ *c*ₘ *p*^(−*d*ₘ(*u*)) = 0. With *Q*ⱼ = *c*₁ + … + *c*ⱼ and *Q* = *Q*_K, stage *j* is resonant iff (*p*−1)*Q*ⱼ = *p**Q*. For a resonant stage *j* < *K*, σ(*u*) = *p**m*ⱼ₊₁ (the smallest unswitched exponent beats every *m* *p*², since *m*₁ > *S*/*p*), so Λ(*u*) = *c*ⱼ₊₁/*p* and the tail sign is sign *c*ⱼ₊₁ = sign(*Q*ⱼ₊₁ − *Q*ⱼ).

**Path lemma.** Fix *q*′ = ±1 and take *K* = 2*n* with *Q*₀ = 0, *Q*ⱼ = *p**q*′ for odd *j*, *Q*ⱼ = *p**q*′ + *s*ⱼ *q*′ for even 2 ≤ *j* ≤ 2*n*−2 (signs *s*ⱼ = ±1 free), and *Q*₂ₙ = (*p*−1)*q*′. All steps *c*ⱼ = *Q*ⱼ − *Q*ⱼ₋₁ are nonzero integers. Resonance holds exactly at the odd stages, since *Q*ⱼ = *p**q*′ only there. The tail sign of the run at stage 2*i*−1 is *s*₂ᵢ *q*′ for *i* < *n*, and −*q*′ for the last run.

**Geometry.** Let *m* = 1 − *β*, *M* = 1 − *α*, ρ₀ = θ(*β*)/θ(*α*) = *M*(1−*m*)/(*m*(1−*M*)) > 1, and *p* ≥ ρ₀. Put *n* = 1 if *p* = ρ₀, otherwise the least *n* ≥ 2 with *p* ≤ ρ₀^*n*. For a scale parameter *G* set run starts *a*ᵢ = *G*ρ₀^(*i*−1)/*m*, tight run ends *b*ᵢ = *G*ρ₀^*i*/*M* for *i* < *n*, and *b*ₙ = *G*(ρ₀^(*n*−1)/*m* + *p* − ρ₀^(*n*−1)). The runs [*a*ᵢ, *b*ᵢ) are resonant. Their lengths are *G*ρ₀^(*i*−1)(ρ₀−1) for *i* < *n* and *G*(*p* − ρ₀^(*n*−1)) for the last, so the total is ρ = (*p*−1)*G*. The identity ρ₀*m* − *M* = *M*(*M*−*m*)/(1−*M*) gives *b*ᵢ − *a*ᵢ = *G*ρ₀^(*i*−1)(ρ₀−1) and the following values of ζ(*i*) = (ρ/(*p*−1) + resonant cells before *i*)/*i*:

- ζ(*a*ᵢ) = *G*ρ₀^(*i*−1)/*a*ᵢ = *m* for every *i* (minimum);
- ζ(*b*ᵢ) = *G*ρ₀^*i*/*b*ᵢ = *M* for *i* < *n* (maximum);
- ζ(*b*ₙ) = *p*/(ρ₀^(*n*−1)(1−*m*)/*m* + *p*) ≤ *M*, which is equivalent to *p* ≤ ρ₀^*n*;
- the gaps between runs have length *G*ρ₀^*i*(1/*m* − 1/*M*) > 0.

Choose *G* so that every *a*ᵢ, *b*ᵢ is a multiple of *p*·*o*, and set *S* = *b*ₙ/*p* (which satisfies *S* < *a*₁ since *a*₁ − *b*ₙ/*p* = *G*(1−*m*)(*p*−ρ₀^(*n*−1))/(*p**m*) > 0 grows linearly in *G*). Set *m*₂ᵢ₋₁ = *a*ᵢ/*p* and *m*₂ᵢ = *b*ᵢ/*p*, with the weights of the path lemma. These exponents lie in (*S*/*p*, *S*], are multiples of *o*, and the resonant stages are exactly the odd ones, i.e. the runs. ζ is monotone between the run endpoints, so its extrema are *m* and *M* (the value ζ(*S*) = *G*/*S* lies between ζ(*a*₁) and ζ(*b*ₙ)). ∎

**Verification (S4, S5).** The script runs this recipe for 98 triples (pair, *p*, *b*) with *p* ∈ {3,5,7,11} and *b* ∈ {2,3,4}, including multi-run cases, and checks exactly that the resonant intervals computed from the cyclotomic divisibility test equal the predicted runs and that the extrema of ζ equal (*m*, *M*). It also checks that a pair violating *p* ≥ ρ₀ is refused, and that mixed tail signs are produced by the inner steps. A direct big-integer simulation of the digits of the realized number for the pair (1/2, 2/3) at *p* = 3 (exponents 6, 8, 12, 14, weights 3, 1, −1, −1) confirms the atoms on every resonant cell at scale *k* = 2.

**Explicit small realizations.** (*p*,*b*) = (3,2), weights *c*₂ = 3, *c*₃ = 1:

```math
U=2\Bigl(3\sum_{j\ge0}3^{-j}4^{-3^j}+\sum_{j\ge0}3^{-j}8^{-3^j}\Bigr),
```

with *S* = 3, resonant cells 6, 7, 8, ζ ∈ [1/4, 1/2] and pair (1/2, 3/4); the equality θ(3/4) = 3 = 3·θ(1/2) holds. Negating both weights gives (1/2, 3/4) with all tails negative, so every resonant position carries the atom 1^∞ (S1). With weights (3, 1) on exponents (1, 2): resonant cells 3, 4, 5, pair (1/4, 1/2).

**Mixing the two fixed atoms.** Any *n* ≥ 2 pattern with run-sign choices *s*ⱼ realizes limit laws that are convex combinations of Haar, δ_(0^∞) and δ_((b−1)^∞) with the weight curves ζ±(*t*) of H2.

### H4. Rational-affine images and multiple periodic atoms

Let *x* = (*h*/*d*)*U* + *r*, with *h* ≠ 0 an integer, *d* ≥ 1 an integer coprime to *p* (it may share factors with *b*), and *r* rational. For a resonant cell (*u*,*k*) put *n*₀ = *u**p*^*k*, ρ(*u*,*k*) = *P*ₙ₀ mod *d*, and

```math
z(u,k)=\Bigl\{\tfrac{h\,\rho(u,k)}{d}+b^{n_0}r\Bigr\}.
```

**Theorem H4 (paper proof).** (a) For *n* in the cell, *b*^*n* *x* ≡ *T*^(*n*−*n*₀) *z*(*u*,*k*) + (*h*/*d*)τₙ (mod 1) with the tail of H1, so every position in a resonant cell stays within *O*(*p*^(−*k*)) of the orbit of *z*(*u*,*k*), on the side sign(*h*Λ(*u*)). The side matters only for the fixed point 0. (b) On nonresonant cells the empirical law is Haar up to *o*(*p*^*k*). (c) The map (*u*,*k*) ↦ *z*(*u*,*k*) depends only on *k* mod Λ for *k* ≥ *k*₁ and a period Λ. Consequently every cluster is

```math
\bigl(1-\zeta(t)\bigr)\lambda+\sum_{c}w_c(t,\kappa)\,\nu_c ,
```

where ν_c ranges over the finitely many periodic orbit measures (uniform on the periodic part of the orbit of *z*, with its symbolic lift; for the cycle {0} the lift is 0^∞ or (*b*−1)^∞ by the side), κ = *k* mod Λ and *t* ∈ [*S*, *pS*], with (writing *c*(*u*, κ) for the **eventual** labelled symbolic cycle entered by *z*(*u*, κ) with its signed tail, covering strictly preperiodic seeds such as 1/2 → 0 and distinguishing both symbolic lifts of {0})

```math
w_c(t,\kappa)=\frac1t\Bigl[\sum_{u\in R,\,c(u,\kappa)=c}\min\bigl(1,(t-u)^+\bigr)+\sum_{i\ge1}p^{-i}\,\#\{u\in R:\,c(u,\kappa-i)=c\}\Bigr].
```

The Haar weight 1 − ζ(*t*) and hence (dim_FS, Dim_FS) = (*α*, *β*) are exactly those of *U*. The discrepancy spectrum is the extrema over the cluster set of the exact discrepancy of the finite mixture.

**Proof.** (a) On a resonant cell *P*ₙ₊₁ = *b**P*ₙ whenever *n* and *n*+1 lie in the cell, because the set of completed terms (those with *m* *p*^*j* ≤ *n*) is the same for all positions of the cell; hence *P*ₙ = *b*^(*n*−*n*₀)*P*ₙ₀ exactly. Then *b*^*n* *x* = (*h*/*d*)(*P*ₙ+τₙ) + *b*^*n* *r* = *b*^(*n*−*n*₀)(*h**P*ₙ₀/*d* + *b*^(*n*₀)*r*) + (*h*/*d*)τₙ.

(b) Put $t_k = k + E$ and take $Z_k = p^{t_k} P_{u p^k}$ as the *actual* integer numerator at the cell start (not a chosen residue representative modulo $p^{t_k}$, since dividing a residue representative by $d$ can shift the affine orbit by a nonintegral amount). Every subsequent completed prefix on the same cell is $Z_k b^i / p^{t_k}$. The internal congruence in `CyclotomicCell.model` shows $Z_k$ is the reduction of a fixed nonzero cell value multiplied by a $p$-adic unit, so $v_p(Z_k) = V$ is fixed once $t_k > V$ (including for signed numerators). Write $d = p^a d_0$ with $\gcd(d_0, p) = 1$, and set $e = t_k + a - V$. For $k$ sufficiently large, the main affine term is $h (Z_k / p^V) b^i / (d_0 p^e)$. Choose $A_k, D_k \in \mathbb{Z}$ with $d_0 A_k + p^e D_k = 1$. Every fixed nonzero Fourier character splits into a part modulo $p^e$ with $p$-adic unit numerator $A_k Z_k / p^V$ and a part modulo $d_0$. Both the mod-$d_0$ factor and the rational-translation phase from $b^{u p^k + i} r$ are eventually periodic in $i$ with a common period $L_d$ independent of $k$. Discard the bounded transient arising from prime factors shared with $b$. On each remaining congruence class modulo $L_d$, the first factor runs over the orbit of $b^{L_d}$ modulo $p^e$ with a $p$-adic unit initial residue and fixed character frequency multiplied by $h$. Apply `stoneham_orbit_small` (K2) uniformly in that initial residue (splitting into $O(1)$ chunks of length at most $p^e$ with unit-updated initial residue if the progression length exceeds $p^e$). Since $p^e \asymp p^k$, the character sum is $o(p^k)$ uniformly in the cell cutoff, and the tail in the affine orbit costs $O(p^{-k})$ per point for each fixed character. This proves Haar cancellation on nonresonant cells (and covers $p \mid d$ as well for part (b), though not the resonant-cell residue period when $p \mid d$).

(c) ρ(*u*,*k*) is computed by the modular formula (*p*−1) Σₘ *c*ₘ Σ_{*j*≤*k*+*d*ₘ} *p*^(−*j*) *b*^(*u**p*^*k*−*m**p*^*j*) mod *d*, which is valid because *d* is invertible against *p*, the integer prefix is the sum of rational terms in ℤ[1/*p*], and ℤ[1/*p*]/*d* = ℤ/*d*. Split *d* into a part coprime to *b* and a *b*-smooth part. Modulo the first part the sum is *b*^(*u**p*^*k*) times a partial sum in *J* of a sequence that is eventually periodic in *j*, so the pair (partial sums, *p*^(−*J*), *p*^*J* mod ord) is a finite-state recurrence and everything is eventually periodic in *k*. Modulo the *b*-smooth part only boundary terms with *u* = *m**p*^(*d*ₘ) survive, and they are periodic in *k*. The cutoff formula is H1 (2) with each resonant cell contributing the measure of its atom. ∎

**Remark (p | d).** If *p* divides *d* the residue of the integer prefix modulo *p*-powers needs a finer *p*-adic expansion than the model gives; the Haar mass is unchanged but the atoms are not determined here: **Open**.

**The clearing factor.** The prefix *P*ₙ is divisible by *p* − 1, because *P*ₙ/(*p*−1) ∈ ℤ[1/*p*] ∩ ℤ. Hence for *unshifted* multiples *hU*/*d*, every divisor *d* of *p* − 1 gives only the circle atom at 0 (a rational shift *r* contributes its own periodic orbit). For the Phase 35 triple (*p* − 1 = 6), *d* = 2, 3, 6 give residue 0 in every resonant cell (S6), which shows that *U*/3 is *not* a source of nontrivial periodic atoms.

**Worked multi-atom example (S6).** The triple divided by 5: the residues (ρ(3,*k*), …, ρ(6,*k*)) are (2,1,3,4), (1,2,4,3), (0,0,0,0), (2,4,3,1) for *k* ≡ 1, 2, 3, 0 (mod 4) (period 4; the modular formula equals the exact integer prefix mod 5 at *k* ≤ 3, and U/5 follows the predicted orbit of ρ/5 on every resonant cell at *k* = 2). The cycle of a nonzero residue is {1/5, 2/5, 4/5, 3/5} = (0011)^∞ rotated, and the residue 0 gives the atom 0^∞. At *t* = 7 the atom weights along κ = *k* mod 4 are

```math
w_0=\frac47\cdot\frac{2401}{2400}\,7^{-s},\quad w_{\nu}=\frac23-w_0,\qquad s=(\kappa-3)\bmod 4 .
```

These four cluster measures differ: the weight of the atom 0^∞ takes the values ≈ 0.5717, 0.0817, 0.0117, 0.0017. The formula agrees with exact counts on 20 cutoffs (S6). So one explicit number has limit laws mixing Haar with **two** distinct periodic atoms (0^∞ and the orbit of 1/5), with oscillating weights. The one-digit frequency of 1 in these clusters is 1/2 − *w*₀/2, so *U*/5 is simply nonnormal.

**A non-normal number whose short words are balanced (S12).** Let *U* = 2(3*A*₁ + *A*₂) with *A*ₘ = Σⱼ 3^(−*j*) 2^(−*m*3^*j*) (*p* = 3, *b* = 2, weights (3, 1) on exponents (1, 2); resonant cells 3, 4, 5; pair (1/4, 1/2)). Take *d* = 13. The recurrence state for the residue table repeats from *J* = 1 with period 6, so the table is eventually periodic, and ρ(*u*,*k*) ≠ 0 for all resonant *u* and 1 ≤ *k* ≤ 60. Since 2 is a primitive root modulo 13, every nonzero residue gives the **same** orbit, the 12-cycle of 1/13, with period word 000100111011. Its one-letter and two-letter frequencies are exactly 1/2 and 1/4, while its triple frequencies are 1/12 (for 000, 010, 101, 111) and 1/6 (for the others). By H4 every cluster of *x* = *U*/13 is (1−ζ)β + ζν₁₃. Therefore every word of length at most 2 has limiting frequency exactly 2^(−*L*), while every cluster has triple frequency (1−ζ)/8 + ζ/12 for 000, which equals 1/8 − ζ/24 and is bounded away from 1/8 (ζ ∈ [1/2, 3/4]). So *x* is normal of order 2 (all one- and two-letter words), fails order-3 normality in base 2 (and hence full normality), and has dim_FS = 1/4, Dim_FS = 1/2. This separates simple normality (and order-2 normality) from full normality for an explicit rational-affine image of a cyclotomic sum, with the evidence labels: asymptotics **Paper proof**, residue table and orbit check **Finite certificate**.

### H5. Stability: translations, power radices, non-power radices

**Theorem H5 (paper proof).** Let *x* be as in H4 and let *z* be a remainder in the class of I2.2 on prefixes (for example *q**E*_b with *q* rational, or *q* *E*_b³, or *q* θ₃(1/*b*)), or more generally any remainder in I2.4 on a fixed growing-window family. Then in base *b* and in every power radix *b*^*s* (for aligned/scaled windows): (i) the Lebesgue (Haar) weight of every cluster of *x* + *z* equals that of the corresponding cluster of *x* on that window family; (ii) the cluster entropy spectrum and uniform floor on that family are unchanged, and on **prefixes** (dim_FS, Dim_FS) = (*α*, *β*) and the uniform floor *α* are unchanged (note that arbitrary moving windows supported solely on whole resonant or nonresonant cells yield extreme entropies 0 and 1, so the numerical pair (*α*, *β*) and positive floor *α* apply to prefixes or families with controlled local resonant proportions); (iii) whenever ρ > 0, *x* + *z* is not *b*^*s*-normal, is prefix-disjunctive with positive lower frequencies of all words (by H1 and I3.1), and has prefix uniform floor *α*; (iv) digit-frequency and arc-discrepancy spectra are NOT invariant in general (e.g., adding *z* = 1/3 to the positive-tail binary pair with *p* = 3, exponents 2, 3, weights 3, 1 turns the atom 0^∞ into the {1/3, 2/3} two-cycle, changing digit-1 frequency from (1−ζ)/2 to 1/2 and discrepancy from ζ to 2ζ/3) and must be computed from the resulting translated cluster measures.

*Proof.* For power radices *b*^*s*, use the exact Phase 35 alignment identity: a base-*b*^*s* cluster ν is *T*^*s*-invariant, and its corresponding base-*b* cluster is *s*⁻¹ Σ_{j<s} (*T*ʲ)_*ν (extending every base-*b* prefix cluster to an aligned cluster after trimming fewer than *s* final shifts). Multiplication by *b*ʲ preserves absolute continuity, singularity, and *T*^*s*-entropy (by factor inequalities using *T*ʲ and *T*^{s−j}); affineness and *h*_μ(*T*^*s*) = *s* *h*_μ(*T*) preserve entropy per digit normalized by log(radix) and propagate the zero-entropy remainder hypothesis to *b*^*s*. The remaining claims follow from I3.1 and I2.4. ∎

**Non-power radices.** The proofs fail in a radix *B* multiplicatively independent of *b*, since the digits of *U* in base *B* have no cell structure; no statement about *U* itself in base *B* is made here (**Open**), and by the same token no statement about *U* + *q**E*₂ in base 3.

**Simple versus full nonnormality, summarized.** (i) *U* itself is simply nonnormal exactly when ζ₊ or ζ₋ is nonzero along some cutoff, in particular at every member with a resonant run (digit 0 or *b*−1 has frequency (1−ζ)/*b* + ζ±). (ii) A rational multiple *U*/*d* can have balanced letter and pair frequencies (S12) while remaining nonnormal, since H4 only constrains the Lebesgue weight, not the atoms. (iii) Disjunctivity, the uniform floor *α* and the dimension pair are invariant under every rational-affine map and every grid-concentrated or zero-entropy translation.

## 3. Track I: quantitative transfer, deterministic remainders and floors

### I2. A sharper translation inequality

Notation as in the Phase 35 note: *T* is multiplication by *b* on the circle, *D*ₙ(*y*;*b*) is the extreme arc discrepancy of {*T*^*n* *y* : *n* < *N*}. Let Γ be a finite set with *T*Γ ⊆ Γ, |Γ| = *d*, minimum pairwise circle distance *s*, and 0 < ε < *s*/(*b*+1). Put *B* = #{*n* < *N* + *M* : dist(*T*^*n* *z*, Γ) > ε}.

**Theorem I2.1 (paper proof).** For all integers *M*, *N* ≥ 1,

```math
D_N(y+z;b)\le 2\varepsilon+\sqrt{\frac dM}\Bigl(\sqrt{C_b}+2b^{M/2}\sqrt{\frac{D_N(y;b)}{b-1}}\Bigr)+\frac{M(B+1)}{N},\qquad C_b=\frac14+\frac4{b-1}.
```

Compared with Phase 35, the grid size enters as √*d* instead of *d*, and the finite grid of mesh 1/*d* is replaced by any finite invariant rigid set (for example a single periodic orbit of size *k* ≪ *d*).

**Proof.** *Rigidity.* If dist(*T*^(*n*+*j*)*z*, Γ) ≤ ε for all *j* < *M*, let *g*ⱼ be the nearest points (unique, ε < *s*/2). Then |*g*ⱼ₊₁ − *T**g*ⱼ| ≤ (*b*+1)ε < *s* and both are in Γ, so *g*ⱼ₊₁ = *T**g*ⱼ and *g*ⱼ = *T*ʲ*g* with *g* = *g*₀. Offset errors are at most ε at every *j*. (S8b checks the nearest-grid-point chain.)

*Block bound.* On a good start *n* with representative *g*, for every arc *I*,

```math
|I^{-\varepsilon}|+F_{g,I^{-\varepsilon}}(u_n)\le\frac1M\#\{j<M:\ T^{n+j}(y+z)\in I\}\le |I^{+\varepsilon}|+F_{g,I^{+\varepsilon}}(u_n),
```

with *u*ₙ = *T*ⁿ*y*, *F*_{g,J}(*u*) = *M*⁻¹ Σ_{*j*<*M*}(1_J(*T*ʲ(*u*+*g*)) − |*J*|), and arcs enlarged or shrunk by ε at both ends, using that *T* is additive on the circle. Starts with a bad offset number at most *M**B*. Averaging the block counts over *n* < *N* changes the prefix count by at most *M* − 1.

*Second moment.* For an arc *J* the covariance γ(*r*) = ∫ 1_J(*w*)1_J(*T*^*r* *w*) *dw* − |*J*|² satisfies |γ(*r*)| ≤ 2*b*^(−*r*) (all but two radix cells of length *b*^(−*r*) are either contained in *J* or disjoint from it, and on each *T*^*r* maps onto the circle) and γ(0) ≤ 1/4. Hence ∫ *F*² ≤ *C*_b/*M*. The variation of *F* is at most 2(*b*^*M*−1)/((*b*−1)*M*), so that of *F*² is at most 4(*b*^*M*−1)/((*b*−1)*M*) as |*F*| ≤ 1; the Koksma inequality for bounded variation on the circle bounds the empirical mean of *F*² by *C*_b/*M* + 4*b*^*M* *D*ₙ/((*b*−1)*M*).

*Cauchy–Schwarz over representatives.* |*F*_{g(n),J}(*u*ₙ)| ≤ (Σ_{*g*∈Γ} *F*_{g,J}(*u*ₙ)²)^(1/2), and Jensen gives

```math
\frac1N\sum_{n<N}\Bigl(\sum_{g\in\Gamma}F_{g,J}(u_n)^2\Bigr)^{1/2}\le\Bigl(d\Bigl(\tfrac{C_b}M+\tfrac{4b^MD_N(y;b)}{(b-1)M}\Bigr)\Bigr)^{1/2}.
```

Applying the upper bound to the arc *I*^(+ε) and the lower bound to *I*^(−ε), and adding the length changes 2ε, the bad-start fraction and the overlap error, gives the displayed inequality. ∎

Constants are checked exactly in S8: ∫*F*² ≤ *C*_b/*M* and the variation bound on 54 random arcs (the largest observed ratio of ∫*F*²·*M* to *C*_b is 0.13), and |γ(*r*)| ≤ 2*b*^(−*r*) on 36 sample arcs. The order *M*^(−1/2) cannot be improved by this block method: for *b* = 2 and the half circle *J* the successive indicators are independent binary digits, so ∫*F*² = 1/(4*M*) exactly.

**Corollary I2.1b (rate; paper proof).** If *D*ₙ(*y*;*b*) ≤ *K**N*^(−κ) with κ > 0, *d* is fixed and *M* = ⌊(κ/2) log_b *N*⌋, then the middle term is *O*(√(*d*/(κ log *N*))). Thus **slowly growing grids are allowed up to *d*(*N*) = *o*(log *N*)** (instead of *o*(√log *N*)); the total is *D*ₙ(*y*+*z*) = *O*(√(*d*/(κ log *N*))) + 2ε + *M*(*B*+1)/*N*.

**Theorem I2.2 (sparse remainders; paper proof).** Let *z* = ξ + δ⁻¹ Σᵢ aᵢ *b*^(−eᵢ), with ξ rational, δ ≥ 1 an integer, integers aᵢ with |aᵢ| ≤ *A* eᵢ^γ, strictly increasing integers eᵢ ≥ 1, and *E*(*X*) = #{i : eᵢ ≤ *X*}. Let *d* = lcm(δ, den ξ) and Γ = *d*⁻¹ℤ/ℤ (mesh *s* = 1/*d*). Then for *R* = ⌈(γ+2) log_b *N*⌉ + *O*(1) every *n* < *N* with no exponent in (*n*, *n*+*R*) has dist(*T*ⁿ*z*, Γ) ≤ ε_N = *O*(1/*N*), and

```math
B_N(z,\varepsilon_N)\le R\cdot E(N+R).
```

*Proof.* For *n* ≥ 0 the completed terms *a*ᵢ *b*^(*n*−eᵢ) with eᵢ ≤ *n* are integers, so *T*ⁿ*z* ≡ *T*ⁿξ + δ⁻¹(integer) + δ⁻¹τₙ with τₙ = Σ_{eᵢ>n} aᵢ *b*^(*n*−eᵢ), and *T*ⁿξ + δ⁻¹ℤ ⊂ *d*⁻¹ℤ. If no exponent lies in (*n*, *n*+*R*) then |τₙ| ≤ Σ_{e≥n+R} *A* e^γ *b*^(*n*−*e*) ≤ *C*_{b,γ}(*n*+*R*)^γ *b*^(−*R*) = *O*(1/*N*). Each exponent excludes at most *R* values of *n*. ∎

**Applications.** (S9 verifies the series identities and exceptional counts.)

- *E*_b = ∏(1−*b*^(−j)): ξ = 0, aᵢ = ±1, γ = 0, *E*(*X*) = *O*(√*X*) (pentagonal exponents).
- *E*_b³ = Σᵢ (−1)ⁱ(2*i*+1) *b*^(−*i*(*i*+1)/2) (Jacobi, **External input**; checked to *x*¹²⁰): γ = 1/2, *E*(*X*) = *O*(√*X*).
- θ₃(1/*b*) = 1 + 2Σ_{n≥1} *b*^(−n²); twisted values Σ χ₄(*n*) *b*^(−n²); all Σ *b*^(−n^k) with *k* ≥ 2; and Liouville-type series Σ *b*^(−n!), for which *E*(*X*) = *O*(log *X*) and *B*_N = *O*(log² *N*).

For every such *z* and rational *q*, every *y* with a power-saving discrepancy (for instance every nonconstant rational polynomial in a Stoneham value α(*b*,*c*), *c* > 2 coprime to *b*, by ST-28) gives

```math
D_N(y+qz;b)=O\bigl((\log N)^{-1/2}\bigr),
```

since *q**z* is again in the class and *B*_N = *O*(√*N* log *N*) (or *O*(log² *N*)) makes the last term of I2.1 polynomially small. Finite checks (S9): in the first 12000 shifts of *E*₂³ at most 3289 positions lie within 24 of an exponent, and 2723 positions are farther than 2⁻¹² from an integer; for θ₃(1/2) the counts are 2375 and 1271, consistent with the bound.

**Euler's square and other series.** The exponent support of *E*_b² = ∏(1−*b*^(−j))² actually has **zero density**: *a*_n ≠ 0 forces 24*n* + 2 = (6*r* − 1)² + (6*s* − 1)², giving *O*(*X*/√log *X*) supported indices through *X* by Landau–Ramanujan, with Σ_{n≤X} |*a*_n| = *O*(*X* + 1). This is too dense for I2.2's *O*((log *N*)^(−1/2)) rate, but still yields **qualitative prefix grid concentration** (taking *R* = ⌈2 log_b log *N*⌉ and grid tolerance 1/log *N* gives exceptional fraction *O*(*R*/√log *N* + 1/log *N*) by Markov's inequality, transferring prefix Haar/entropy/dimension invariants to *y* + *q**E*_b²). Dirichlet series with periodic coefficients, Σ χ(*n*) *b*^(−n), are rational and are the exact rational case of Phase 35. Special values such as *L*(1, χ₄) = π/4 carry no cell or sparsity structure here.

**Proposition I2.3 (barrier for the full-language union bound; paper proof, External input: Morse–Hedlund).** Let *z* have a non-eventually-periodic digit expansion and let the representative set 𝒢 of I2.1 be built by taking one representative per actual digit block of length *M* + *K* (so ε = *b*^(−*K*)). Then |𝒢| = *P*_z(*M*+*K*) ≥ *M* + *K* + 1, so the middle term of I2.1 with *d* replaced by |𝒢| is at least √(*C*_b)·√((*M*+*K*+1)/*M*) > 1/2 (bounded and nondecaying at linear complexity, and diverging whenever *P*_z(*M*+*K*)/*M* → ∞). Thus the full-language substitution in I2.1 yields no decaying bound for any irrational remainder, including Sturmian numbers (complexity *L*+1, S9 finite illustration up to *L* = 29) and automatic numbers (complexity *O*(*L*)). This obstructs the full-language union-bound method; it leaves open compressed approximate representatives, occurrence-weighted estimates, and density-zero exceptional start sets (as already used in I2.2).

*Proof.* A non-eventually-periodic sequence has at least *L*+1 factors of each length *L* (Morse–Hedlund), and distinct representatives are needed for distinct blocks. ∎

**Theorem I2.4 (zero-entropy remainders; paper proof; External inputs: uniqueness of the measure of maximal entropy, the Phase 32 prefix entropy characterization).** Fix a window family (such as prefixes, or a specific moving-window family) and call *z* *window-deterministic* on that family when every cluster of its circle orbit along that family has zero entropy. (Note: sparse coefficient support in I2.2 guarantees zero-entropy clusters on **prefixes**, NOT on arbitrary moving windows; indeed the binary Jacobi cube *E*₂³ has the full block language, so moving windows can realize Haar clusters.) For any *y* on that same window family:

1. {Lebesgue mass of μ : μ cluster of *y*} = {Lebesgue mass of μ : μ cluster of *y* + *z*}, where the Lebesgue mass of an invariant measure is the mass of its Lebesgue ergodic component (equivalently its absolutely continuous mass).
2. The set of cluster entropies is the same for *y* and *y* + *z*; hence on prefixes dim_FS(*y*+*z*) = dim_FS(*y*) and Dim_FS(*y*+*z*) = Dim_FS(*y*), and on general moving windows the extrema of normalized cluster entropies coincide.

*Proof.* Take a joint cluster μ of the orbit (*T*ⁿ*y*, *T*ⁿ*z*) on the torus along the chosen window family and let *s*(*u*,*g*) = *u* + *g*. Both marginals are *T*-invariant and *s*∘(*T*×*T*) = *T*∘*s*. Decompose μ into ergodic components ν; nonnegativity and entropy affineness give *h*(π₂ν) = 0 a.e. Because (π₁, π₂) and (*s*, π₂) are invertibly conjugate via *u* = *s* − *g*, the factor entropy inequalities give *h*(*s*_*ν) = *h*(π₁ν) a.e. By uniqueness of Haar λ as the unique maximal-entropy invariant measure for *T*, *s*_*ν = λ iff π₁ν = λ, pairing the Haar components by mass without requiring a separate disjointness input. Compactness extends every marginal cluster to a common cluster, proving (1) and (2). ∎

This is the qualitative form of Rauzy's additive classification refined to the full Lebesgue-mass and entropy spectra; it contains no rate and no claim about non-deterministic remainders. Priority relative to Rauzy, Bergelson–Downarowicz and Doty–Lutz–Nandakumar is not settled here.

### I3. The uniform floor and the entropy lower bound

For a stationary law μ let *a*(μ) = sup{*a* : μ ≥ *a*λ} (its normalized floor *a*_L → *a*). For a *T*-invariant circle measure this is its absolutely continuous mass: the absolutely continuous part of an invariant measure is invariant because *T* is a local diffeomorphism, and the invariant absolutely continuous measures are the multiples of λ by exactness.

**Theorem I3.1 (lossless floor transfer; paper proof, elementary).** Let *x* have clusters μ along a window family, and let *x*′ = *r**x* + *s* with *r* ≠ 0 and *s* rational. Then {*a*(μ′)} = {*a*(μ)} (the sets of floors over all clusters coincide), and likewise {*a*(μ)} is unchanged for *x* + *z* if every cluster of *z* is supported on a finite set (grid-concentration). In particular the infimum floor *a*_∞(*x*) is invariant.

*Proof.* Write *r* = *p*/*q*. Then *q* *v*ₙ = *p* *u*ₙ + *c*ₙ mod 1 with *c*ₙ eventually periodic of period *d*₀. Along a subsequence, *q*_*μ′ = *d*₀⁻¹ Σⱼ (*p*·+γⱼ)_*μ⁽ʲ⁾, where μ⁽ʲ⁾ is the cluster along the residue class *j* and *d*₀⁻¹Σμ⁽ʲ⁾ = μ. The maps *t* ↦ *p**t* + γ and *t* ↦ *q**t* are finite-to-one local diffeomorphisms; they carry absolutely continuous measures to absolutely continuous ones and singular measures to singular ones. So the absolutely continuous mass is preserved: ac(μ′) = ac(*q*_*μ′) = ac(μ). For the grid-concentrated case, the joint cluster splits into finitely many pieces by the value of the second coordinate; on each piece the sum is a translation of the first marginal, which preserves absolutely continuous mass, and the sum marginal is invariant, so its floor equals its absolutely continuous mass. ∎

This is **lossless**: it shows that the loss factor *R* of the finite affine certificate (and of the Phase 35 inequality *C*(v;x) ≤ *R* *C*(w;*r**x*+*s*)) is a feature of finite witnesses, not of the limit floors. When the floor is positive, every word *w* has frequency at least *a*_∞ *b*^(−|w|) − *o*(1) in every rational-affine image and every grid-concentrated or zero-entropy translate (I2.4 gives the same for translates with zero-entropy clusters).

**Theorem I3.2 (explicit families with a uniform Bernoulli floor; paper proof).** On **prefixes** (and on any aligned power-radix prefix family), for every member *U* of the family of Section 1 with ρ > 0, every rational *r* ≠ 0, integers *h*, *d* as in H4, rational *s*, and every remainder *z* that is grid-concentrated (I2.2) or prefix-deterministic (I2.4), the number *x* = *r*·(*h*/*d*)*U* + *s* + *z* has uniform prefix floor

```math
a_\infty(x)=\alpha(U)=1-\max_{i}\frac{\rho/(p-1)+|R\cap[S,i)|}{i}\ \ge\ \frac1{p(p-1)S},
```

and the entropy of every cluster is exactly the Haar weight times log *b*, in particular at least *α*(*U*) log *b*. For *x* of the form with *z* = *q**E*_b the clusters are exactly (1−ζ)λ + atoms (H5). The lower bound follows from *t* − *f*(*t*) = (Lebesgue measure of nonresonant cells in [*S*,*t*)) + ν/(*p*−1) ≥ 1/(*p*−1) with ν ≥ 1 the number of nonresonant cells, and *t* ≤ *pS*.

Examples: (1/2, 3/4) with floor 1/2 at *p* = 3 (Section 2); the Phase 35 triple with floor 1/3 (S1); (1/4, 1/2) with floor 1/4 (S12); every rational pair of H3. **Entropy lower bound.** In these families *h* ≥ *a*_∞ log *b* is not an inequality from an unknown floor sequence but is exact, and is explicit from the combinatorial data (ρ, *p*, *S*).

**Proposition I3.3 (floor dichotomy; excludes infinite-order de Bruijn mixtures; paper proof).** Write the combined reduced slope as *P*/*Q* = *rh*/*d*, let *S*₀ = den(*s*), and let μ be a cluster of *x* = (*P*/*Q*)*U* + *s* + *z* arising from a common cluster on which *z* is supported on a finite forward-invariant set Γ (whose points are necessarily rational). Let *D*_Γ be the lcm of the reduced denominators of all points in Γ, and set *D* = lcm(*Q*, *S*₀, *D*_Γ) (chosen per cluster if Γ is not fixed across clusters). Then μ = *a*β + ν with ν supported on at most *K* ≤ 2*D* periodic symbolic points (all circle atoms lie in (1/*D*)ℤ/ℤ, including when *p* | *Q*, and each circle point has at most two symbolic lifts). Consequently the normalized floors *a*_L = min_w *b*^L μ[w] satisfy *a*_L = *a*(μ) for every *L* with *b*^L > *K*. In particular *a*_L is eventually constant.

*Proof.* In a joint cluster of (*U*, *v* = (*P*/*Q*)*U* + *s*, *z*) with shift phase marked, the residual part of *U* is supported at 0, where *Q* *T*ⁿ*v* = *P* *T*ⁿ*U* + *Q* *T*ⁿ*s* places the affine residue in lcm(*Q*, *S*₀)⁻¹ℤ/ℤ. On the Haar part, conditioning on the finite marks and values in Γ preserves absolute continuity via the finite covering relation and translation. Thus the invariant sum marginal is Haar plus atoms in (1/*D*)ℤ/ℤ, giving at most *K* ≤ 2*D* symbolic residual points. For *b*^L > *K*, some length-*L* cylinder misses the residual support and achieves *b*^L μ[w] = *a* exactly. ∎

*Exclusion.* The Phase 35 de Bruijn mixture with infinitely many positive order weights and floors *a*_L strictly decreasing infinitely often to *a* has remainder supported on infinitely many points, so it is **not** a cluster of any number in the classes of I3.2 and I3.3 under the finite-support remainder hypothesis (a single de Bruijn cycle, such as the order-2 cycle `0011` in H4, is compatible with the theorem). S10 checks the pattern exactly for a mixture of (2/5)β with three periodic atoms: the floors are 4/5, 2/5, 2/5, … , constant from *L* = 2.

*What does not work.* (i) Collision (Rényi-2) bounds: for a mixture with an atom of weight ζ the collision probability stays ≥ ζ², so the Rényi-2 rate is 0 although the Shannon rate is (1−ζ) log *b*. (ii) Supermultiplicativity μ[*uv*] ≥ κ μ[*u*] μ[*v*]: atoms violate it (take *u* = 0^a, *v* = 1). (iii) A Frostman bound μ[*w*] ≤ *C**b*^(−θ|w|) excludes de Bruijn mixtures but also excludes every atom, hence every resonant example. (iv) Any bound using only the floor sequence is sharp by Phase 35: the entropy rate is exactly (lim *a*_L) log *b* and is zero for slowly decaying *a*_L.

### I1. Affine certificates

**Theorem I1.1 (spacing 1 per ℓ; paper proof).** In the Phase 35 nested construction replace the middle half of the target cylinder by the closed subinterval [*m*/*b*^ℓ + 1/(16*b*^ℓ), *m*/*b*^ℓ + 15/(16*b*^ℓ)] of width η = (7/8)*b*^(−ℓ), and require only that each image of the retained interval have length ≥ 1 + η (instead of ≥ 2). Then the first delay is the least *h*₀ with *b*^(h₀)|*p*| ≥ *q*(1+η), the spacing is *d* = ℓ + 1 for every *b* ≥ 2 (since *b*·(7/8) ≥ 1 + (7/8)*b*^(−ℓ)), and the final cylinder depth is *L* = *h*_{R−1} + ℓ + *t* with the smallest *t* ≥ 0 such that (hi − lo)*b*^L ≥ 2. The charge is unchanged (at most *R* preimages per target start).

*Proof.* An image interval of length ≥ 1 + η contains *m* + [lo, hi] for *m* = ⌈*A* − lo⌉ where *A* is its left end, since *m* + lo < *A* + 1 and *m* + hi < *A* + 1 + η. The retained inverse image has length η*q*/(*b*^(hᵢ₋₁)|*p*|), so the next image has length at least *b*^d η ≥ 1 + η. Closed cells map into the interior of the cylinder because 15/16 < 1. ∎

S10 verifies 60 certificates exactly (closed source cell maps into the target interior at every row, for bases 2, 3, 4, shifts such as 1/3, 1/7, 1/6, and slopes *p*/*q* ∈ {1/3, 3, 2/5, 5/3, 1/3}). In the Phase 35 example (*b* = 2, *x*/3, target 001) the source length drops from 17 to **13**. The improvement is *at most one digit per row*, so it is a constant-factor refinement, not an order change. The independent finite cover of Phase 35 has length of order ℓ *b*^ℓ ln *R*, so the nested bound remains the better one when *R* ≲ *b*^ℓ ln *R*/(1+1/ℓ).

**Not done.** (i) Simultaneous coordinates and joint windows are covered by the exact joint-orbit criterion of Phase 35; I3.1 adds that the Lebesgue-floor spectrum is invariant coordinate by coordinate, but I found no improvement of the joint witness. (ii) **Piecewise-affine or nonlinear maps.** For *f*(*x*) = *r**x* + *s* the relation *q*{*b*ⁿ*f*(*x*)} = *p*{*b*ⁿ*x*} + *c*ₙ mod 1 depends on the orbit point *u*ₙ alone only because *f* is globally affine; for a map that is affine only on pieces, the integer part ⌊*b*ⁿ*x*⌋ decides the piece and is not a function of *u*ₙ. No transfer theorem of this form is available for nonlinear maps, and I did not find a counterexample either: **Open**.

## 4. Countermodels, failed approaches and the weakest missing inputs

**Countermodels eliminated.**

- Equal finite-state dimensions in (0,1) for this family: eliminated by H2 (5). More generally every pair violating θ(*β*) ≤ *p*θ(*α*) is eliminated at the given *p* (H2 (6), H3); for example the pair (1/4, 3/4) has odds ratio 9 and cannot occur at *p* = 3, 5 or 7, but occurs at *p* ≥ 11 by H3 (the least admissible prime is 11).
- Positive-weight (normal) combinations never carry an atom when *o* = 1, and the family is closed under rational-affine images with the same Lebesgue weight; disjunctivity of every such image is I3.1 plus the word law.
- Block-complexity Rauzy theorem with *P*_z(*M*) = *o*(√*M*) for irrational *z*: eliminated by I2.3.
- De Bruijn zero-entropy mixtures as clusters of H4 numbers: eliminated by I3.3.
- A simple-normality hope for *U*/3 or any *U*/*d* with *d* | *p* − 1: eliminated by the clearing factor (only the atom 0 appears).

**Countermodels surviving.**

- The de Bruijn construction of Phase 35 remains a valid stationary law with zero entropy and any slowly decaying floor; nothing here ties a given real number to it.
- The full-support simply-normal countermodel (Phase 35) is untouched.
- A non-eventually-periodic digit sequence of subexponential complexity can still be a translation of a normal number without a rate (qualitative I2.4 only).

**Failed approaches.**

1. Union bound over a block language for irrational remainders (barrier I2.3).
2. Entropy, collision-probability, supermultiplicativity or Frostman hypotheses to rule out zero entropy from a decaying floor (I3.3, "What does not work").
3. Improving the rate beyond (log *N*)^(−1/2): sharp for the block method (exact variance 1/(4*M*) on the half circle).
4. Prime powers with two primes and composite *c*: needs mixed-modulus orbit estimates.
5. *E*_b² as a remainder: its exponent support has zero density *O*(*X*/√log *X*) by Landau–Ramanujan, which yields qualitative prefix grid concentration (not I2.2's (log *N*)^(−1/2) rate).
6. A single-run family for every pair: one run forces θ(*β*) = *p*θ(*α*); the extra freedom comes only from multi-run patterns whose run lengths are multiples of *p*.

**Weakest missing inputs.**

- Composite *c* with at least two prime factors, and a formalization of the prime-power reduction (Lean currently covers the prime case).
- Atoms for *d* divisible by *p* in H4.
- Radices not powers of *b*.
- A rate better than (log *N*)^(−1/2); a quantitative form of I2.4 (the zero-entropy hypothesis has no modulus in this note).
- Exact attainment of the pair-set for families beyond one prime (sums of cyclotomic parts at different primes would need a joint orbit estimate for different moduli).
- Registry-level priority checks for I3.1, I2.4 and H3.

## 5. Reproduction

```text
python3 -B scripts/phase36_spectra_transfer_sonnet.py          # all sections, about 15 s
python3 -B scripts/phase36_spectra_transfer_sonnet.py S4 S12   # selected sections
```

Section map: S1 classification and sign checks (Phase 35 triple, signed pair); S2 cutoff curve versus exact counts; S3 exhaustive spectral-inequality check; S4–S5 constructive realization and digit simulation; S6 residues, periodic atoms and the cutoff formula; S7 discrepancy of atomic mixtures; S8 and S8b constants and rigidity of the translation inequality; S9 sparse remainders; S10 refined affine certificates and floors of an atomic mixture; S11 prime-power instance; S12 the order-2-normal example. All arithmetic is exact (`Fraction`, big integers). The script audits finite instances; the asymptotic statements rest on the written proofs and the kernel inputs named in Section 1.
