# Phase 37 Wave I: arbitrary-order normality with prescribed cyclotomic spectra, and weighted deterministic transfer (Tracks I and K)

Base commit `2a17ac2`. Author: Claude Sonnet 5.5 (High), research sub-agent. Cross-model review is not independent human peer review. Nothing in `docs/registry/`, `docs/benchmarks/`, `README.md` or `site/` was edited, so every statement below is a proposal for later registration.

Evidence labels follow `AGENTS.md`. **Lean-supported paper proof** means the cell and Fourier inputs K1–K2 of [Phase 36 §1](../phase36/w1-spectra-transfer-sonnet.md) (`CyclotomicCell.lean`, `CyclotomicFourier.lean`, `StonehamOrbit.lean`) are kernel-verified and the assembly is written here. **Finite certificate** means an exact check in [the script](../../scripts/phase37_cyclotomic_transfer_sonnet.py) of a finite instance; no asymptotic claim is inferred from a computation. Sections *C1*–*C9* name script sections. Statements marked **finite measurement** in the script assert only loose stated tolerances.

## Summary of results

| Id | Result | Label |
| --- | --- | --- |
| I1 | For every radix *b* ≥ 2, odd prime *p* ∤ *b*, order *L* ≥ 1 and rational pair 0 < *α* < *β* < 1 with θ(*β*) ≤ *p*θ(*α*) (θ(*x*) = *x*/(1−*x*)), the number *x* = *U* + *r*_L (*U* a cyclotomic combination with pair (*α*,*β*), *r*_L a de Bruijn rational) is overlapping normal of order exactly *L*, **every** word of length *L*+1 has a cluster interval avoiding *b*^−(*L*+1) (explicit), and (dim_FS, Dim_FS) = (*α*, *β*). Plain de Bruijn cycles give power-radix normality only for gcd(*s*,*b*) = 1; an aligned variant fixes this | Lean-supported paper proof; C1, C2, C4 |
| I2 | Exact discrepancy spectrum *D*⁺ = (1−*α*)*D*(ν), *D*⁻ = (1−*β*)*D*(ν) for *x* = *U* + *r*, with *D*(ν) = 1/*k* + max *g* − min *g* explicit; complete description of the simultaneously realizable tuples; discrepancy never converges when ρ > 0; order-*L* normality forces *D*(ν) ≤ 2*b*^−*L* (matches GF-34's universal 2/*b*^L) | Paper proof; C1, C3, C4 |
| I3.1 | Freezing lemma: valuation separation decouples lacunary blocks (resonance of a union = intersection) | Paper proof; C5 |
| I3.2 | Infinite lacunary combinations: exact resonant sets on frozen windows; rigidity of limiting resonance curves (no equal pair, θ-bound persists); every **real** admissible pair is the limit pair of a frozen resonance-density curve | Paper proof for the combinatorics; C5 |
| I3.3 | Irrational pairs and equal pairs as **finite-state dimensions**: reduced to two named hypotheses (UH, TW). **Not proved.** Equal dimensions in (0,1): open | Conditional / Open |
| I4.1 | Prime power *c* = *p*^a: pair set {θ(*β*) ≤ *c*θ(*α*)}; I1 inherits Phase 36 H1's prime-power reduction | Paper proof (inherits); C9 instance |
| I4.2 | Two primes: exact classification of positions in four classes, rigorous entropy bracket; exact dimensions need a mixed-modulus orbit estimate | Paper proof for the bracket; Open for the pair; C9 |
| I4.3 | *p*-divisible denominators: the atom residue P_{*u**p*^k} mod *p*^a is **affine in k**, with explicit p-adic constants, so atoms are eventually periodic in *k* (resolves the Phase 36 *p* ∣ *d* gap for atom data) | Paper proof (p-adic expansion); 195 exact residues, C8 |
| K1 | Weighted (occurrence-weighted) block translation bound: Σ_{g∈G}√π(g) replaces √*d*; covers sparse nonzero windows of arbitrary length; barrier persists for near-uniform block frequencies | Paper proof; C6 |
| K2 | Exact floor profile 1,…,1 (ℓ ≤ *L*), *α* (ℓ > *L*): the Phase 36 stabilization threshold is sharp | Paper proof; C4 |
| K3 | Convergence of finite cap-with-overflow hierarchies with explicit geometric rates under stationary conservation + finite first moment + geometric overflow domination + seam-run decay; the seam hypothesis is necessary | Paper proof (uses GF-180 window inequality); C7 |

Not done: finite-state dimension pairs that are irrational or equal (I3.3), the mixed-modulus estimate (I4.2), a rate better than (log *N*)^(−1/2) (K1), and any statement about radices multiplicatively independent of *b*.

## 0. Inputs and conventions

Fix an odd prime *p*, *b* ≥ 2 with *p* ∤ *b*, *o* = ord_p(*b*), and a *p*-independent finite ℰ with nonzero integer weights *c*ₘ and *U* = (*p*−1) Σ *c*ₘ Σⱼ *p*^−j *b*^(−*m**p*^j), exactly as in Phase 36 §1; *S* = max ℰ; *R* ⊂ [*S*, *pS*) is the set of resonant cells (Φₒ divides the cell polynomial), ρ = |*R*|, and ζ(*t*) is the cutoff curve of Phase 36 H2 with *m* = min ζ, *M* = max ζ, (*α*, *β*) = (1−*M*, 1−*m*).

* **H1** (Phase 36). There is *k*₀ such that for every resonant cell (*u*,*k*), *k* ≥ *k*₀, and *n* in it, *b*^n *U* = *P*ₙ + τₙ with *P*ₙ an **integer** and 0 < |τₙ| ≤ *C**p*^−k.
* **K1–K2** (Phase 36). On a nonresonant cell *u*, with *Z* the integer numerator at the cell start, *Z* ≡ *A* *b*^i modulo *p*^(k+E) and every nonzero character has partial sums *o*(*p*^k) over every initial segment, uniformly in the length, for **every** base *b*′ > 1 coprime to *p* (`CyclotomicFourier.orbit`, which is stated for an arbitrary base *b* with 1 < *b* and gcd(*b*,*p*) = 1).
* The accumulation set of the pair (ζ(*N*)) over cutoffs is [*m*, *M*] (Phase 36 H2.1), and clusters of *U* have entropy (1−ζ)·log *b* (H2.3).

**Order of normality.** A word *w* has limiting frequency *c* if its overlapping frequency *f*_w(*N*) → *c*. *x* is *overlapping normal of order L* if this holds with *c* = *b*^−|w| for all words of length ≤ *L*. For a periodic orbit measure ν write ν_ℓ[*w*] for the frequency of *w* along one period.

**De Bruijn rationals.** For *L* ≥ 1 let *c* be a de Bruijn cycle of order *L* over {0,…,*b*−1} (length π = *b*^L, every *L*-word once cyclically) and *r*_L = 0.(*c*)^∞ = *N*_c/(*b*^π − 1). Its orbit *O* = {*T*^i *r*_L : *i* < π} has exactly π points, ν = π^−1 Σ δ_y is its uniform measure.

**Lemma 0 (orbit geometry).** (a) Each cylinder of length *L* contains exactly one point of *O*. (b) ν_ℓ[*w*] = *b*^−ℓ for ℓ ≤ *L*; for ℓ = *L*+1 exactly *b*^L words occur, each with ν_ℓ[*w*] = *b*^−*L*, and the other *b*^(L+1) − *b*^L words have ν_ℓ[*w*] = 0. (c) No point of *O* is a *b*-adic rational, and every point of *O* lies in [1/(*b*^π−1), 1 − 1/(*b*^π−1)]. (d) *b*^−*L* ≤ *D*(ν) ≤ 2*b*^−*L*.

*Proof.* (a),(b): each *L*-word occurs once, and the next letter after an *L*-word is determined. (c): the points are *j*/(*b*^π − 1) with *b*^π − 1 coprime to *b*, so a *b*-adic point is an integer, i.e. 0 or 1, i.e. its expansion is 0^∞ or (*b*−1)^∞, impossible because every letter occurs (ℓ = 1). (d): a single atom is a closed arc with ν − |*I*| = *b*^−*L*; for an arc, all cylinders of length *L* inside it carry exact mass, and at most two cylinders meet the boundary, each contributing error at most *b*^−*L* (this is the arc bound; it also holds for every ν with ν_L uniform). ∎

Checked exactly in *C1* for (*b*,*L*) ∈ {(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(4,2),(5,1)}. Worked example: *b* = 2, *L* = 2, cycle 0011, *r* = 1/5, orbit {1/5, 2/5, 4/5, 3/5}, *D*(ν) = 2/5.

## 1. Track I1: arbitrary-order normality with prescribed cyclotomic dimension pair

**Theorem I1 (Lean-supported paper proof).** Let *b* ≥ 2, *p* an odd prime with *p* ∤ *b*, *L* ≥ 1, and (*α*,*β*) ∈ ℚ² with 0 < *α* < *β* < 1 and θ(*β*) ≤ *p*θ(*α*). Take *U* from the Phase 36 H3 construction with dim pair (*α*,*β*) in radix *b* at *p*, and let *x* = *U* + *r*_L. Then:

1. **(Order *L*.)** For every word *w* with |*w*| = ℓ ≤ *L*, *f*_w(*N*) → *b*^−ℓ. In fact, with ζ(*N*) = *Z*(*N*)/*N* the resonant fraction, *f*_w(*N*) = (1−ζ(*N*))*b*^−ℓ + ζ(*N*)ν_ℓ[*w*] + *o*(1) uniformly in *N* for every ℓ ≥ 1.
2. **(Failure at *L*+1.)** For every word *w* of length *L*+1 the set of limit points of *f*_w(*N*) is an interval that does not contain *b*^−(L+1): for the *b*^(L+1) − *b*^L words that do not occur in the cycle it is [*α*, *β*]·*b*^−(L+1), and for the *b*^L words that occur it is [1+(*b*−1)(1−*β*), 1+(*b*−1)(1−*α*)]·*b*^−(L+1). So *x* is not overlapping normal of order *L*+1 (hence not normal), every one of the *b*^(L+1) words deviates, and the deviation is exactly of relative size between 1−*β* and 1−*α* (non-occurring words) or (*b*−1)(1−*β*) and (*b*−1)(1−*α*) (occurring words).
3. **(Spectrum.)** Every cluster of the orbit of *x* is (1−ζ)λ + ζν̃ with ζ ∈ [1−β, 1−α] and ν̃ the symbolic lift of ν; its entropy is (1−ζ)log *b*; and (dim_FS(*x*), Dim_FS(*x*)) = (*α*, *β*).
4. *x* is irrational, and its canonical expansion involves no carry or borrow ambiguity: no orbit point of *x* approaches 0 or 1 along resonant cells.

*Proof.* **Step 1 (resonant cells).** Let (*u*,*k*) be resonant, *k* ≥ *k*₀, *n* in the cell. By H1, *b*^n *x* = *P*ₙ + τₙ + *b*^n *r*_L with *P*ₙ ∈ ℤ, so {*b*^n *x*} = {*T*^n *r*_L + τₙ}. Fix ℓ and let δ_ℓ > 0 be the minimum distance from points of *O* to the points *j*/*b*^ℓ (positive by Lemma 0c, since *O* is finite and contains no *b*-adic point). For *k* with *C**p*^−k < min(δ_ℓ, 1/(*b*^π − 1)) the point *T*^n *r*_L + τₙ lies in the same cylinder of length ℓ as *T*^n *r*_L and does not cross 0 or 1. Hence the first ℓ digits of {*b*^n *x*} are those of {*b*^n *r*_L}, whatever the sign of τₙ (item 4). Over any initial segment of length *T* of the cell the number of *n* whose ℓ-prefix is *w* is *T*ν_ℓ[*w*] + *O*(π), by periodicity of the orbit of *r*_L with period π.

**Step 2 (nonresonant cells).** Fix a nonresonant cell, a word *w* of length ℓ and a nonzero frequency *h*. For *n* = *u**p*^k + *i*,

```math
e(h\,b^{n}x)=e(h\,b^{n}U)\cdot e(h\,T^{n}r_L),
```

and the second factor is periodic in *i* with period π. On each residue class *i* = *i*₁ + π*j*, the second factor is a constant of modulus 1 and the first is, up to *O*(*p*^−k), e(*h* *A* *b*^(i₁) (*b*^π)^j / *p*^(k+E)) with *A* the numerator of K1. Apply K2 with the base *b*′ = *b*^π (coprime to *p*) and initial residue *A* *b*^(i₁): each class contributes *o*(*p*^k) uniformly in the length. Summing π classes gives *o*(*p*^k). This is exactly the argument of Phase 36 H4(b) for *h*/*d* = 1, with the translation phase *b*^n *r* eventually periodic; here the period is π and there is no integer *d*. Continuous approximants of the cylinder indicator (Lebesgue measure has no atoms) give: the number of *n* in any initial segment of length *T* ≤ *p*^k with ℓ-prefix *w* is *T**b*^−ℓ + *o*(*p*^k).

**Step 3 (assembly).** Sum over cells: there are at most (*p*−1)*S* cells per scale, the early scales *k* < *k*₀ and the 2ℓ positions per cell boundary contribute *O*(1) per scale, nonresonant errors sum geometrically over scales, and resonant errors *O*(π) per cell sum to *O*(log *N*). This gives the displayed formula of item 1 uniformly in *N*; for ℓ ≤ *L* it equals *b*^−ℓ + *o*(1) by Lemma 0b.

**Step 4 (item 2).** For ℓ = *L*+1 Lemma 0b gives ν_ℓ[*w*] ∈ {0, *b*^−*L*}; the accumulation set of ζ(*N*) is [1−*β*, 1−*α*] (Phase 36 H2.1), a compact interval, and *f*_w(*N*) − [(1−ζ)*b*^−ℓ + ζν_ℓ[*w*]] → 0. Substituting the endpoints gives the stated intervals; *β* < 1 and *α* > 0 show that *b*^−ℓ is excluded in both cases.

**Step 5 (item 3).** The same formula for every ℓ identifies the cluster measures as (1−ζ)λ + ζν̃. Entropy is affine on ergodic decompositions and ν̃ has zero entropy, so the cluster entropy is (1−ζ)log *b*. By the Phase 32 entropy characterization, dim_FS = min over clusters of *h*/log *b* = 1−*M* = *α* and Dim_FS = 1−*m* = *β* (as in Phase 36 H2.3). **Step 6 (item 4).** *x* is not eventually periodic since its clusters have Haar mass ≥ *α* > 0. ∎

*Checks.* *C2* simulates *x* = *U* + 1/5 for *p* = 3, *b* = 2, weights (3,1) on exponents (1,2) (pair (1/4,1/2), *L* = 2): at *k* = 5 all three resonant cells carry the first 8 digits of the de Bruijn orbit at every position, and finite prefix frequencies of words of length 1, 2, 3 stay within 0.011, 0.023, 0.021 of the cluster formula (**finite measurement**, *N* ≤ 1458). *C4* sweeps 186 combinations of (*b*,*p*,pair,*L*) with *b* ∈ {2,…,6}, *p* ∈ {3,5,7}, *L* ≤ 3 and checks exactly that the realized pair equals (*α*,*β*), that words of length ≤ *L* are exactly *b*^−ℓ for every ζ in [1−*β*, 1−*α*], and that all *b*^(L+1) words of length *L*+1 deviate for every ζ > 0.

**Relation to GF-34.** GF-34 (Phase 23) already constructs, for every base and every *L*, irrational L-normal numbers (reciprocals) that are not normal, and proves that the maximal limiting discrepancy over all *b*-ary L-normal numbers is exactly 2/*b*^L. Those numbers are built by reciprocal/Markov schedules and carry no prescription of the finite-state dimension spectrum. The new content of Theorem I1 is the **simultaneous** prescription: arbitrary rational (dim_FS, Dim_FS) = (*α*,*β*) admissible for the prime *p*, *exact* order of normality *L*, exact cluster intervals for the first failing words, all for a single explicit number whose digit law is a closed formula (clusters (1−ζ)λ + ζν). Positive finite-state dimension *α* > 0 with arbitrary order of normality is, in the numbers of GF-34, not determined by the construction. Priority against the literature beyond GF-34 is not settled here.

### I1.2 Power radices and alignment

Digits in radix *b*^s are the blocks of *s* base-*b* digits at positions ≡ 0 (mod *s*). On resonant cells the aligned positions *n* = multiples of *s* visit the orbit of *r*_L along a coset of (gcd(*s*,π)ℤ)/πℤ, so the aligned cluster is again (1−ζ)λ + ζν_s with ν_s the aligned orbit measure.

**Proposition I1.2 (paper proof; C1).** (i) For the plain de Bruijn rational *r*_L: if gcd(*s*,*b*) = 1 and *s**q* ≤ *L*, then *x* is normal of order *q* in radix *b*^s (aligned, overlapping); the script checks the converse on all (*b*,*L*) ∈ {(2,3),(3,2),(2,4)}, *s* ≤ *L*, *s**q* ≤ *L*: uniformity holds exactly when gcd(*s*,*b*) = 1. If gcd(*s*,*b*) > 1 the aligned measure is in general not uniform: *b* = 2, *L* = 2, *s* = 2 gives radix-4 digit frequencies (1−ζ)/4 + ζ/2 for the digits 0 and 3 and (1−ζ)/4 for 1 and 2, so *x* is simply nonnormal in radix 4 although overlapping normal of order 2 in radix 2. (ii) **Aligned variant.** Let *B* = *b*^s, take a de Bruijn cycle of order *q* over the alphabet of size *B*, write each letter as *s* base-*b* digits and let *r* be the resulting rational (period π = *s*·*B*^q). Then *x* = *U* + *r* is normal of order *q* in radix *B* at aligned positions and overlapping normal of order *s*(*q*−1)+1 in radix *b*; it fails radix-*B* order *q*+1 (only *B*^q of the *B*^(q+1) words occur) for every admissible pair (*α*,*β*), and it fails radix-*b* order for some length ≤ *s**q* + ⌈log_b *s*⌉ + 1 (at most π < *b*^ℓ distinct windows). Verified in *C1* for (*b*,*s*,*q*) ∈ {(2,2,2),(2,2,3),(2,3,2),(3,2,2)}.

One rational cannot be simultaneously aligned for all *s*, since its aligned measure for *s* is determined by its orbit under *T*^s.

## 2. Track I2: exact discrepancy spectra and realizable tuples

For a periodic-orbit measure ν let

```math
D(\nu)=\max\bigl(S_+,\ S_-\bigr),\qquad S_+=\sup_{I}\bigl(\nu(I)-|I|\bigr),\quad S_-=\sup_{I}\bigl(|I|-\nu(I)\bigr),
```

where *S*₊ is taken over closed arcs *I* and *S*₋ over open arcs *I*.

If ν is the uniform measure on *k* points *y*₀ ≤ … ≤ *y*_{k−1} and *g*ᵢ = *y*ᵢ − *i*/*k*, then *D*(ν) = 1/*k* + max *g* − min *g* (the classical formula, used for all finite point sets in the script; for the 1/5 orbit it gives 2/5). The interval discrepancy of the repository definition (half-open intervals [*u*,*v*)) equals the arc discrepancy for finite point sets, since closed and open arcs are approached by half-open ones and complementary arcs have equal |count − length|.

**Theorem I2.1 (paper proof).** Let *U* be as in §0 with ρ > 0, *r* ∈ ℚ, ν the uniform measure on the periodic orbit of *r*, *x* = *U* + *r*. Then *D*_N(*x*;*b*) − ζ(*N*)*D*(ν) → 0, hence

```math
D^{+}(x)=(1-\alpha)\,D(\nu),\qquad D^{-}(x)=(1-\beta)\,D(\nu),\qquad \alpha=1-\frac{D^{+}}{D(\nu)},\quad \beta=1-\frac{D^{-}}{D(\nu)} ,
```

that is, dim_FS = 1 − *D*⁺/*D*(ν) and Dim_FS = 1 − *D*⁻/*D*(ν).

*Proof.* As in Steps 1–3 above, for every arc *I* the count of positions *n* < *N* with {*b*^n *x*} ∈ *I* is the sum of a nonresonant count (1−ζ(*N*))*N*|*I*| + *o*(*N*), uniform in *I* because cylinders of depth ℓ control arcs up to 2*b*^−ℓ, and a resonant count of points *y* + τₙ with *y* ∈ *O*(*r*) (the periodic orbit) and |τₙ| ≤ *C**p*^−k. Fix η > 0; for *k* with *C**p*^−k < η, a point *y* + τ lies in *I* only if *y* lies in the η-enlargement of *I*, and lies in *I* whenever *y* lies in its η-shrinkage. Hence the resonant count is between ζ(*N*)ν(*I*^−η) − *o*(1) and ζ(*N*)ν(*I*^+η) + *o*(1), so |*I*_count − |*I*|| ≤ ζ(*N*)(*D*(ν) + 2η) + *o*(1) uniformly in *I*. For the reverse inequality take an arc *J* realizing (up to η) the supremum defining *D*(ν): for a closed *J* use *I* = *J*^+η (count ≥ ζν(*J*), length |*J*| + 2η) and for an open *J* use *I* = *J*^−2η (count ≤ ζν(*J*), length |*J*| − 4η). Letting η → 0 gives *D*_N → ζ(*N*)*D*(ν). The limit set of ζ(*N*) is [1−*β*, 1−*α*] (H2.1), giving the stated limsup and liminf. ∎

*Signed and boundary atoms.* The only rational periodic orbit containing a *b*-adic point or an integer is {0}. For *r* ∈ ℤ (ν = δ₀) the discrepancy is 1·ζ and recovers Phase 36 H2.4 (D⁺ = *M*, D⁻ = *m*); the *symbolic* lift (0^∞ versus (*b*−1)^∞, the tail sign sign Λ(*u*)) changes digit and word statistics but not the circle discrepancy, because an arc endpoint can be placed on either side of the shifted atoms. For every other *r* the signs are irrelevant for all statistics (Step 1 above).

**Corollary I2.2 (locking).** For every *x* = *U* + *r* with ρ > 0: *D*⁻ < *D*⁺ and *D*⁺ − *D*⁻ = (*β*−*α*)*D*(ν) > 0; the interval discrepancy does not converge. If ν is order-*L* uniform (ν_ℓ uniform for ℓ ≤ *L*) then *D*(ν) ≤ 2*b*^−*L* and so *D*⁺ ≤ 2(1−*α*)*b*^−*L* (the arc bound of Lemma 0d), consistent with the GF-34 universal bound 2/*b*^L; for the de Bruijn orbit *b*^−*L* ≤ *D*(ν) ≤ 2*b*^−*L*.

**Theorem I2.3 (realizable tuples; paper proof, C3, C4).** Fix *b* and an odd prime *p* ∤ *b*. Within the non-$b$-adic family 𝔉′ = {*U* + *r*: ρ > 0, *r* ∈ ℚ \ ℤ[1/*b*]} (where the periodic orbit *O*(*r*) ≠ {0} has no sign ambiguity; per [R4 review](reviews/r4-cyclotomic-transfer-gemini.md), $b$-adic shifts *r* ∈ ℤ[1/*b*] with mixed resonant tail signs yield separate two-sign intervals parametrized by (ζ₊, ζ₋)), the map

```text
(U, r)  ->  (dim_FS, Dim_FS, L(x), D-, D+, I_0, ..., I_{b-1})
```

(*L*(*x*) the maximal order of overlapping normality, *I*ₐ the limit set of the frequency of digit *a*) has image exactly the set of tuples (*α*, *β*, *L*(ν), (1−*β*)*D*(ν), (1−*α*)*D*(ν), {*I*ₐ}) with (*α*,*β*) in the admissible set {(*α*,*β*) ∈ ℚ² : 0 < *α* < *β* < 1, θ(*β*) ≤ *p*θ(*α*)} and ν the uniform measure of a rational periodic orbit *O*(*r*) ≠ {0}, where *L*(ν) = max{ℓ : ν_ℓ uniform} and *I*ₐ is the interval with endpoints (1−ζ)/*b* + ζν[*a*], ζ ∈ {1−*β*, 1−*α*}. In particular the dimension coordinates and the atom coordinates are independent, and the only coupling is through *D*: (*D*⁻, *D*⁺) = (1−*β*, 1−*α*)·*D*(ν). Necessary relations inside 𝔉′: (R1) *D*⁻/*D*⁺ = (1−*β*)/(1−*α*) ∈ (0,1); (R2) dim_FS = 1 − *D*⁺/*D*(ν) and Dim_FS = 1 − *D*⁻/*D*(ν); (R3) *L*(ν) = *L* ⇒ *D*(ν) ≤ 2*b*^−*L* and ν has at least *b*^L atoms; (R4) *L*(*x*) < ∞ since ν is atomic and ρ > 0; the exact order *L* is realized for every *L* ≥ 1 by Theorem I1. Outside 𝔉′ (including mixed-sign *b*-adic shifts *r* ∈ ℤ[1/*b*], which are described separately by (ζ₊, ζ₋)) no single-orbit classification is claimed.

*Proof.* Image ⊂: Theorems I1 (cluster law) and I2.1. Image ⊃: Phase 36 H3 gives any admissible rational pair, *r* is arbitrary, and the coordinates are read off from the cluster formula. Independence follows because the construction of *U* does not depend on *r*. ∎

*Checks.* *C3*: exact table (*b*,*p*,*L*,*α*,*β*) ↦ (*D*(ν), *D*⁻, *D*⁺), for example (2,3,2,1/4,1/2) ↦ (2/5, 1/5, 3/10) and (2,7,3,1/3,7/9) ↦ (229/1020, 229/4590, 229/1530); *D*⁻/*D*⁺ = (1−*β*)/(1−*α*) and *D*⁺ ≤ 2(1−*α*)*b*^−*L* verified in all rows. **Finite measurement** (*k* = 6, *N* ≤ 4300): max over six cutoffs |*D*_N(*x*) − ζ(*N*)*D*(ν)| = 0.026.

## 3. Track I3: infinite combinations, irrational pairs and equal pairs

**Why finite combinations cannot do it.** For a finite combination the resonant set is a union of cells in [*S*, *pS*) and ζ is *p*-self-similar, ζ(*pt*) = ζ(*t*). This forces α < β and θ(β) ≤ pθ(α) (Phase 36 H2.5–H2.6) and rational extremes. An infinite combination can break self-similarity only if blocks switch on at ever larger scales. Every exponent *m* persists at all scales *m**p*^j, so a new block never disappears; the only freedom is *which cells it adds as nonresonant*, unless the new block interacts with the old ones through exact cancellation. Lemma I3.1 shows that this interaction is impossible for lacunary blocks.

### I3.1 The freezing lemma

Weights are integers throughout. For a finite ℰ₀ ⊂ [1, *S*₀] and a finite ℰ₁ let ℰ = ℰ₀ ∪ ℰ₁ and let *u* be a cell index of ℰ in which every *m* ∈ ℰ₁ has depth *d*_m(*u*) ≤ *D*₁. Let *k* be the integer with *u*₀ = ⌊*u*/*p*^k⌋ ∈ [*S*₀, *pS*₀).

**Lemma I3.1 (paper proof; C5).** There is *k*_* = *k*_*(ℰ₀, *D*₁), depending only on ℰ₀ and *D*₁, such that if *k* ≥ *k*_* then the cell polynomial of ℰ at *u* is divisible by Φₒ **iff** both cell polynomials *P*^(1)_u (of ℰ₁ at *u*) and *P*^(0)_{u₀} (of ℰ₀ at *u*₀) are divisible by Φₒ. For every *k* the "if" direction holds.

*Proof.* For *m* ∈ ℰ₀ one has *d*_m(*u*) = *k* + *d*_m(*u*₀) (because ⌊*u*/*p*^k⌋ = *u*₀ ≥ *S*₀ ≥ *m* and floors of floors compose), so *P*_u = *P*^(1)_u + *p*^−k *P*^(0)_{u₀}. Let ζ = *e*^(2π*i*/*o*). Then Φₒ | *P*_u iff *x* + *p*^−k *y* = 0 for *x* = *P*^(1)_u(ζ) ∈ *p*^−*D*₁ ℤ[ζ] and *y* = *P*^(0)_{u₀}(ζ). The value *y* takes finitely many values (one per *u*₀). If *y* ≠ 0 write *y* = *p*^−*D*₀ *y*′ with *y*′ ∈ ℤ[ζ] a fixed nonzero integer; from *y* = −*p*^k *x* we get *y*′ ∈ *p*^(k−*D*₁+*D*₀) ℤ[ζ], so *p*^(φ(o)(k−*D*₁+*D*₀)) divides the norm of *y*′, impossible once *k* exceeds *D*₁ − *D*₀ + log_p |N(*y*′)|/φ(*o*). Take *k*_* above this bound for all values *y* ≠ 0. Then resonance forces *y* = 0, hence *x* = 0. ∎

*Check (C5).* ℰ₀ = {2:3, 3:1}, *p* = 3, *b* = 2 (resonant cells 6,7,8) with block 2 = {1:3, 2:1} scaled by 401 (exponents 401 and 802, *S* = 802): the union is resonant exactly on the intersection on all 1604 cells. With block 2 = {5:−1, 10:−1} (*k* ≈ 1) the cells 15, 16, 17 are resonant jointly but for neither block: coupling when *k* is small.

### I3.2 Frozen lacunary combinations: exact resonant sets and rigidity

Let blocks ℰ_i ⊂ (*S*_i/*p*, *S*_i], *i* ≥ 1, be chosen so that ⋃_i ℰ_i is *p*-independent, with integer weights |*c*_m| ≤ *b*^(m/2) (so the series converges absolutely) and *S*_{i+1} ≥ 3 *p*^(k_*(i)+2) *S*_i, where *k*_*(i) = *k*_*(ℰ_{≤i}, 1) from Lemma I3.1 (members of the next block have depth ≤ 1 at every cell, since they lie in (*S*/*p*, *S*]). Call this a **frozen lacunary combination**. Let *A*_j ⊂ [*S*_j, *pS*_j) be the union of the unit cells [*u*, *u*+1) of block *j* alone that are resonant for ℰ_j alone, Ψ_j = frac(log_p *A*_j) ⊂ ℝ/ℤ, and Ψ^(i) = ∩_{j≤i} Ψ_j. Put *W*_i = [*p*^(k₀ + k_*(i) + 1) *S*_i, *S*_{i+1}/(3*p*)) (the **frozen window** of regime *i*; the factor 1/(3*p*) ensures *m* − *n* ≥ *m*/2 + *S*_{i+1}/(6*p*) for every future-block exponent *m* > *S*_{i+1}/*p*, so the future-block tail in *b*^n *U* decays exponentially as *O*(*b*^(−*S*_{i+1}/(6*p*))), repairing R4 Finding F3).

**Theorem I3.2 (paper proof for (a)–(c); C5).**

(a) **Exact resonant set.** For *n* in the window *W*_i, after the Phase 36 H1 scale threshold, the position *n* lies in a resonant cell of the full combination iff frac(log_p *n*) ∈ Ψ^(i). (Induction on *i* with Lemma I3.1, the future blocks contributing only tails since their exponents exceed *n*.) In particular, on resonant positions of a frozen window H1 holds with an integer prefix, so the cluster of any cutoff in a deep frozen window has a zero-entropy atomic part of mass ζ and an unknown remainder of mass 1−ζ unless the Fourier input is extended (see (d)).

(b) **Rigidity.** Let *R* ⊂ [1, *p*) be any measurable set, ζ_R(*t*) = (|*R*|/(*p*−1) + |*R* ∩ [1,*t*)|)/*t*, *m* = min ζ_R, *M* = max ζ_R, (α, β) = (1−*M*, 1−*m*). Then either |*R*| = 0, or |*R*| = *p*−1, or 0 < α < β < 1 and θ(β) ≤ *p*θ(α). In particular **equal pair α = β ∈ (0,1) is impossible for the limiting resonance-density curve of any frozen lacunary combination, whatever the limit set *R*_∞ = lim *p*^(Ψ^(i)) is**, and the p-odds bound persists.
*Proof.* ζ_R′ = (1_R − ζ_R)/*t* a.e. and ζ_R(*pt*) = ζ_R(*t*); ζ constant on an interval forces 1_R = ζ there, so ζ ∈ {0,1} unless 1_R is a.e. constant; thus 0 < |R| < *p*−1 gives *m* < *M*. The odds inequality is the proof of Phase 36 H2.6, which uses only that *f*(*t*) = |*R*|/(*p*−1) + |*R* ∩ [1,*t*)| is nondecreasing with slopes in {0,1} and *f*(*pt*) = *p**f*(*t*). ∎

(c) **Realizability of real pairs by the resonance pattern.** For every **real** (α, β) with 0 < α < β < 1 and θ(β) < *p*θ(α) there is a frozen lacunary combination whose limiting resonance curve ζ_{R_∞} has extrema exactly (1−β, 1−α); the pair may be irrational.
*Proof.* Run the geometry formula of Phase 36 H3 over ℝ with ρ₀ = θ(β)/θ(α) < *p*: this gives a finite union *R*_∞ ⊂ [1,*p*) of runs with real endpoints, pairwise separated, away from the right end, and with extrema exactly (*m*, *M*). Choose lacunary *S*_j → ∞ and unions of unit cells *A*_j ⊂ [*S*_j, *pS*_j) (integer endpoints) whose normalized sets *A*_j/*p*^k ⊂ [1,*p*) contain *R*_∞ and decrease to it (round each run endpoint outward at resolution 1/*S*_j); for large *j* the runs stay separated and the strict inequality persists. Each block is realized by the Phase 36 path lemma (resonant stages are single stages separated by nonresonant stages, first and last stage nonresonant). By (a), the intersection pattern in the frozen windows is *p*^(Ψ^(i)) ↓ *R*_∞, and ζ_{R^{(i)}} → ζ_{R_∞} uniformly. ∎

*Equality θ(β) = *p*θ(α) is not claimed in (c)*: outer approximation perturbs the single tight run.

(d) **From resonance density to finite-state dimensions: not proved.** To conclude (dim_FS, Dim_FS) = (α, β) for such an *x* one needs, besides (a)–(c): **(TW)** control of the positions in transition windows [*S*_i/*p*, *p*^(k₀+k_*(i)+1)*S*_i), where the new block has small depth and K1–K2 are not available, at *every* cutoff, not only deep inside frozen windows; and **(AG)** *aggregated cancellation*: on a nonresonant cell of an old block (length *p*^(k_j)) the numerator of K1 is a unit times *p*^V with an effective modulus *p*^(k_j − v) far larger than the length *p*^k of the current top cell, and the successive top cells inside it change depth. The per-cell short-segment estimate Σ_{i<T} *e*(*h* *z* *b*^i/*p*^t) = *o*(*T*) for T ≪ *p*^t is **false** in general (take *z* = 1: the sum is ≈ *T* when *b*^T < *p*^t), so a proof must show cancellation **across** top-level cells inside the old cell, uniformly in the number of blocks (the dependence of Phase 36's `orbit` threshold on *E*, the maximal depth, is qualitative). Neither (TW) nor (AG) is available; I3.3 below records the outcome.

### I3.3 Outcome for irrational and equal dimension pairs

* **Irrational pairs (α, β) ∈ (0,1)², θ(β) < *p*θ(α):** the resonance-density side is realized exactly and rigorously by Theorem I3.2 (a)–(c). The finite-state dimension pair is *conditional* on (TW) and (AG) (and on carrying the exact word law of Theorem I1 through transition windows). **Conditional.**
* **Equal pairs α = β ∈ (0,1):** impossible for the limiting resonance pattern of any frozen lacunary combination (Theorem I3.2(b)); for a finite combination it is impossible by Phase 36 H2.5. The only remaining mechanism is *coupled* blocks (Lemma I3.1 fails at small *k*, as in the C5 example), which forces unbounded numerator valuations and exactly the regime where (AG) and (TW) are unavailable. **Open.** I did not find a countermodel or a proof.
* **Pairs violating θ(β) ≤ *p*θ(α):** excluded for the limiting resonance curves of frozen combinations by Theorem I3.2(b); no claim for coupled infinite combinations.

## 4. Track I4: prime powers, several primes, composite moduli, *p*-divisible denominators

### I4.1 Prime powers *c* = *p*^a

The Phase 36 scope remark states the cell law H1 for *c* = *p*^a (cells *u**c*^k, depth in base *c*, polynomial Σ *c*_m *c*^−d_m *X*^m, test Φₒ with *o* = ord_p(*b*), clearing factor *c*−1, K2 at scale *a**k*) as a paper reduction, not formalized. **Under that reduction:**

* the cutoff curve satisfies ζ(*ct*) = ζ(*t*); the proof of the odds inequality gives θ(β) ≤ *c*θ(α) with equality iff the resonant cells form one cyclic run, and α < β strictly;
* the staircase and path lemmas hold verbatim with the resonance equation (*c*−1)*Q*_j = *c**Q* in place of (*p*−1)*Q*_j = *p**Q* (stage *j* is resonant iff *Q*_j/*c* + (*Q*−*Q*_j) = 0), so every rational pair with θ(β) ≤ *c*θ(α) is realized;
* Theorem I1 holds with *p* replaced by *c* (same proof).

Since *c* > *p*, the pair set for *c* strictly contains that for *p*; for example (1/4, 3/4) has odds ratio 9 and is admissible for *c* = 9 and for every prime *p* ≥ 11 but for no *p* ≤ 7. **Paper proof inheriting the H1 prime-power reduction.** *C9* verifies the equality instance *c* = 9, *b* = 2, weights (9, 1) on (2, 3): resonant cells 18,…,26 of [3, 27), extremes ζ ∈ [1/16, 3/8], pair (5/8, 15/16), and θ(15/16) = 15 = 9·θ(5/8) exactly; the atoms and tail signs on these cells are re-confirmed by the Phase 36 section S11 (positive tails below 2^−6 at *k* = 3).

### I4.2 Two primes (and composite moduli)

Let *p* ≠ *q* be odd primes not dividing *b*, *U*_p and *U*_q members at *p* and *q*, *x* = *U*_p + *U*_q + *r*. Classify positions *n* by (resonant or not for the *p*-part, resonant or not for the *q*-part): classes RR, RN, NR, NN.

**Theorem I4.2 (paper proof for the bracket).** Along cutoffs, with class densities ζ_RR, ζ_RN, ζ_NR, ζ_NN: (i) on RR, {*b*^n *x*} = {*T*^n *r* + O(*p*^−k + *q*^−k′)} (both parts are integer plus tail); (ii) on RN and NR the sum is Haar: the resonant part is an integer plus tail and the nonresonant part satisfies K2 on every subinterval of a nonresonant cell (differences of initial segments), and a cell of one prime contains a bounded number (depending on the exponent data) of cells of the other; (iii) on NN nothing is proved. Every cluster is ζ_RR·ν̃ + (ζ_RN + ζ_NR)λ + ζ_NN μ_NN with μ_NN an unknown invariant measure, so its entropy satisfies (ζ_RN + ζ_NR) log *b* ≤ *h* ≤ (1 − ζ_RR) log *b*. The class densities converge along the line (log_p *N*, log_q *N*) mod 1, which is equidistributed in the torus since log *p*/log *q* is irrational, so the limit sets are the images of continuous functions on 𝕋²; consequently ∃ explicit continuous *ℓ*, *u* on 𝕋² with min *ℓ* ≤ dim_FS ≤ min *u* and max *ℓ* ≤ Dim_FS ≤ max *u*.
*The pair (dim_FS, Dim_FS) is not determined:* NN has positive density at some cutoffs for any two nonconstant resonance patterns (the torus line is dense), and its distribution needs a joint equidistribution of (*b*^n *U*_p, *b*^n *U*_q), i.e. a mixed-modulus orbit estimate. **Open** for the exact pair, as in Phase 36 §4. *C9* classifies 700000 positions for *p* = 3 (pair (1/4,1/2)) and *q* = 7 (pair (1/3,7/9)): NN densities 0.320, 0.152, 0.251, 0.108 at *N* = 50000, 120000, 300000, 700000; at *N* = 700000 the bracket is 0.556 ≤ *h*/log *b* ≤ 0.664 (**finite measurement**, one cutoff). Composite moduli with two prime factors reduce to this case and are open.

### I4.3 *p*-divisible denominators: the atom residues

For *x* = (*h*/*d*)*U* + *r* with *d* = *p*^a *d*₀, *p* ∤ *d*₀, the atom of a resonant cell (*u*,*k*) needs ρ(*u*,*k*) = *P*_{u p^k} mod *d*. Phase 36 H4(c) gives the residue modulo *d*₀ (eventually periodic in *k*) and left the residue modulo *p*^a open. Let ω ∈ ℤ_p be the Teichmüller representative of *b* (ω^{p−1} = 1, ω ≡ *b*), ⟨*b*⟩ = *b*/ω ≡ 1 (mod *p*), *L* = log_p⟨*b*⟩ = log_p(*b*^{p−1})/(*p*−1) ∈ *p*ℤ_p, and

```math
E_m=\sum_{j\ge 0}p^{-j}\bigl(e^{-mp^{j}L}-1+m\,p^{j}L\bigr)\in p^{2}\mathbb Z_p,\qquad S_0=\sum_m c_m\omega^{-m},\qquad S_1=\sum_m c_m\,m\,\omega^{-m}.
```

**Theorem I4.3 (paper proof, p-adic expansion; C8).** For every resonant cell *u* and every *k* ≥ *a*,

```math
P_{up^k}\equiv C_u+k\,B_u \pmod{p^{a}},\qquad B_u=-(p-1)\,L\,\omega^{u}S_1,
```

```math
C_u=\omega^{u}\Bigl[p\,S_0-(p-1)L\sum_m c_m\omega^{-m}\,m\,(d_m(u)+1)+(p-1)\sum_m c_m\omega^{-m}E_m\Bigr].
```

So the residue is an arithmetic progression in *k*; for *a* = 1 it is constant in *k* (*L* ≡ 0 mod *p*); in general it is periodic in *k* with period dividing *p*^a. By CRT ρ(*u*,*k*) mod *d* is eventually periodic in *k* with period dividing lcm(Λ₀, *p*^a), Λ₀ the Phase 36 period, hence so is the atom *z*(*u*,*k*) = {*h*ρ/*d* + *b*^(up^k)*r*}, and every cluster is (1−ζ)λ + Σ_c *w*_c ν_c with finitely many periodic orbits ν_c exactly as in H4. Haar mass and the dimension pair are those of *U* (Phase 36 H4(b) already covers *p* | *d* on nonresonant cells).

*Proof.* The completed terms are *m**p*^j ≤ *u**p*^k, i.e. *j* ≤ *K*_m = *k* + *d*_m(*u*), so *Q*_k := *P*_{u p^k} = (*p*−1) *b*^(up^k) Σ_m *c*_m Σ_{j≤K_m} *p*^−j *b*^(−*m**p*^j) in ℚ_p. Since ω^{p^j} = ω, *b*^(up^k) = ω^u e^{u p^k L} and *b*^(−*m**p*^j) = ω^{−m} e^{−*m**p*^j *L*}. Expand e^{−y} = 1 − y + (e^{−y} − 1 + y) in the inner sum: Σ_{j≤K} *p*^−j e^{−*m**p*^j *L*} = *G*_K − (*K*+1)*m**L* + *E*_m(*K*), *G*_K = (*p* − *p*^−K)/(*p*−1), *E*_m(*K*) ≡ *E*_m (mod *p*^{K+2}). Then (*p*−1)Σ_m *c*_m ω^{−m} *G*_{K_m} = *p**S*₀ − *p*^−k *P*_u(ω^{−1}), and *P*_u(ω^{−1}) = 0 because ω^{−1} is the image of ζₒ under an embedding ℤ[ζₒ] → ℤ_p and Φₒ | *P*_u. Hence

```math
Q_k=\omega^{u}e^{up^{k}L}\Bigl[pS_0-(p-1)L\sum_m c_m\omega^{-m}m(k+d_m+1)+(p-1)\sum_m c_m\omega^{-m}E_m(K_m)\Bigr].
```

The bracket is a *p*-adic integer, e^{*u**p*^k *L*} ≡ 1 (mod *p*^{k+1}) and *E*_m(*K*_m) ≡ *E*_m (mod *p*^{k+2}), so for *k* ≥ *a* the congruence modulo *p*^a follows with the displayed constants. ∎

*Check (C8).* 195 exact residues *P*_{u p^k} mod *p*^a (*a* ≤ 3, 4 ≤ *k* ≤ *k*max with *k*max = 5 to 8 depending on the family; the proof gives *k* ≥ *a*) for the families (*p*,*b*,weights) = (3,2,{1:3,2:1}), (3,2,{2:3,3:1}), (7,2,{1:1,2:1,3:1}), (3,2,{2:−3,3:−1}), (3,5,{1:3,2:1}) equal *C*_u + *k**B*_u from the closed form (with *L*, ω, *E*_m computed to 30 *p*-adic digits). For *U*/9 (*p* = 3, weights (3,1) on (1,2)) the three resonant cells have residues mod 9 that are 3-periodic in *k* with slopes (6, 3, 6); for *d* = 45 = 9·5 the residues are 12-periodic in *k* (CRT of the period 3 and the Phase 36 period 4).

## 5. Track K: weighted deterministic transfer, floors and carry hierarchies

### K1. Beating the full-language union bound by occurrence weights

Notation as Phase 36 I2: *T* is multiplication by *b* on the circle, *D*_N(*y*;*b*) the interval (arc) discrepancy of the first *N* orbit points, *C*_b = 1/4 + 4/(*b*−1). For integers *M*, *K*, *N* ≥ 1 put *W* = *M* + *K*, ε = *b*^−*K*. For *z* ∈ ℝ/ℤ let β_n ∈ {0,…,*b*−1}^W be the digits *n*+1,…,*n*+*W* of *z* (canonical expansion) and π(*g*) = #{*n* < *N* : β_n = *g*}/*N* the empirical distribution of *W*-blocks of *z* along [0,*N*).

**Theorem K1.1 (weighted block bound; paper proof; C6).** For every set *G* of words of length *W*,

```math
D_N(y+z;b)\ \le\ 2\varepsilon+\Bigl(\sum_{g\in G}\sqrt{\pi(g)}\Bigr)\sqrt{\frac{C_b}{M}+\frac{4\,b^{M}D_N(y;b)}{(b-1)M}}+\pi(G^{c})+\frac MN .
```

*Proof.* For a start *n* let *g*(*n*) be the point with digits β_n followed by zeros and *e*_j = *T*^(n+j)*z* − *T*^j *g*(*n*) ∈ [0, ε) for *j* < *M* (the two numbers share the first *K*+1 digits after *T*^j). For an arc *I* and *u*ₙ = *T*^n *y*, because *T* is additive on the circle,

```math
T^{n+j}(y+z)=T^{j}\bigl(u_n+g(n)\bigr)+e_j .
```

Hence *x* + *e* ∈ *I* implies *x* ∈ *I*^(+ε) and *x* ∈ *I*^(−ε) implies *x* + *e* ∈ *I* (arcs enlarged or shrunk by ε at both ends; the shrunk arc is empty if |*I*| ≤ 2ε). With *F*_{g,J}(*u*) = *M*^−1 Σ_{j<M}(1_J(*T*^j(*u*+*g*)) − |*J*|), the block average *A*ₙ(*I*) = *M*^−1 #{*j* < *M* : *T*^(n+j)(*y*+*z*) ∈ *I*} satisfies

```math
|I^{-\varepsilon}|+F_{g(n),I^{-\varepsilon}}(u_n)\ \le\ A_n(I)\ \le\ |I^{+\varepsilon}|+F_{g(n),I^{+\varepsilon}}(u_n).
```

Averaging over *n* < *N* changes the prefix count by at most *M* (each position lies in at most *M* windows), starts with β_n ∉ *G* contribute at most 1 each, so one side of |count − |*I*|| (the upper one, using *J* = *I*^(+ε), and separately the lower one, using *J* = *I*^(−ε)) is at most 2ε + (1/*N*) Σ_{n: β_n∈G} |*F*_{g(n),J}(*u*ₙ)| + π(*G*^c) + *M*/*N*. Group the starts by block *g* and apply Cauchy–Schwarz inside each group: (1/*N*) Σ_{n: β_n=g}|*F*_{g,J}(*u*ₙ)| ≤ √π(*g*) · ((1/*N*) Σ_{n<N} *F*_{g,J}(*u*ₙ)²)^(1/2). For every fixed *g* the function *u* ↦ *F*_{g,J}(*u*)² is a translate of *F*_{0,J}², so ∫ *F*² ≤ *C*_b/*M* (Phase 36 I2.1) and its variation is at most 4(*b*^M−1)/((*b*−1)*M*); Koksma's inequality bounds the empirical mean by ∫ *F*² + Var·*D*_N(*y*). Summing over *g* ∈ *G* gives the claim. ∎

Phase 36 I2.1 is the special case where *G* is the block set of a finite invariant rigid set Γ (so Σ√π ≤ √*d*) and π(*G*^c) is replaced by the cruder *M*·*B*/*N*, *B* the number of exceptional **positions**: a bad position spoils at most *M* starts, but a run of consecutive bad positions of length λ spoils at most λ + *W* starts. The new form counts bad **starts** directly and drops the factor *M* from the exceptional term, and it needs neither invariance nor rigidity of *G*. For *G* = all words, Σ√π = exp(*H*_{1/2}(π)/2) with *H*_{1/2} the Rényi entropy of order 1/2 of the *W*-block distribution.

*Checks (C6).* Exact audit with *b* = 2, *M* = 6, *K* = 7, *N* = 140 on a 2400-bit *y* and a sparse *z* with four digit windows: the representative property 0 ≤ *T*^(n+j)*z* − *T*^j*g* < ε, the sandwich for six arcs × 140 starts, and the per-representative Cauchy–Schwarz inequality (squared, in exact rationals) all hold. For this *z*, Σ_g √π(*g*) ≤ 4.80 against √*d* = 6.78 (*d* = 46 distinct blocks). For run-structured *z* (run *i* periodic with period *i*, length 40·2^(i−1)), (smax, *d*, Σ√π, √*d*) = (4, 42, 4.35, 6.48), (8, 91, 5.92, 9.54), (12, 109, 5.39, 10.44).

**Corollary K1.2 (rates and classes; paper proof).** Assume *D*_N(*y*;*b*) ≤ *K*₀ *N*^−κ, κ > 0, and take *M* = *K* = ⌊(κ/2) log_b *N*⌋, so that the *D*_N(*y*) term is *O*(*N*^(−κ/2)). Then *D*_N(*y*+*z*;*b*) ≤ *O*(*b*^−M) + Σ_{G}√π · *O*((log *N*)^(−1/2)) + π(*G*^c) + *O*(log *N*/*N*).

* **(a) Digit-sparse remainders.** Let Ω be the set of positions of nonzero digits of *z* with counting function ω(*X*) = #(Ω ∩ [1,*X*]). Take *G* = {0^W} (Σ√π ≤ 1): then on the prefix [0, *N*), π(*G*^c) ≤ *W* ω(*N*+*W*)/*N* and *D*_N(*y*+*z*) = *O*((log *N*)^(−1/2) + (log *N*) ω(2*N*)/*N*). In particular global prefix sparsity ω(*X*) = *O*(*X*/(log *X*)^(1+η)) gives *D*_N(*y*+*z*) = *O*((log *N*)^(−min(1/2, η))) on **prefixes** with no arithmetic hypothesis on *z* and allows sparse nonzero digit intervals of arbitrary length with arbitrary digits (for example nonzero intervals of length ⌊√*e*⌋ starting at *e* = *i*³, ω(*X*) ≲ *X*^(5/6)). On a **moving window** [*n*₀, *n*₀+*N*), the general finite-window inequality K1.1 applies identically with the local exceptional-start frequency π_{n₀,N}(*G*^c) ≤ *W*·#(Ω ∩ [*n*₀+1, *n*₀+*N*+*W*])/*N*; global prefix sparsity alone does not bound π_{n₀,N}(*G*^c) uniformly across arbitrary moving windows, because a short moving window may sit inside a dense nonzero interval unless a uniform local sparsity estimate holds. This strictly enlarges Phase 36 I2.2, which needs integer coefficients with |*a*_i| ≤ *A* *e*_i^γ, and it removes the factor *M* in the exceptional term of I2.1.
* **(b) Near-grid remainders.** With *G* the blocks of the periodic orbits of the finite grid Γ of Phase 36 I2.2 (including both symbolic lifts of 0; at most 2*d* blocks, so Σ√π ≤ √(2*d*)) the theorem recovers I2.2 (*E*_b, *E*_b³, θ₃(1/*b*), Σ *b*^(−n!), …) with the same (log *N*)^(−1/2) rate, the exceptional starts being those near the sparse exponents.
* **(c) Typical-language class.** If for some *M*(*N*) ≤ (κ/2)log_b *N* with *M* → ∞ there are sets *G*_N with Σ_{g∈G_N}√π(*g*) = *o*(√*M*) and π(*G*_N^c) → 0, then *D*_N(*y*+*z*) → 0 for every power-saving *y*. Heavy-tailed block distributions qualify without being finite rigid sets: a block distribution with masses ∝ *j*^−2 on *d* = *M*² blocks has Σ√π ≈ log *M*.

**Proposition K1.3 (the barrier persists for near-uniform block frequencies; paper proof).** For every *G*, Σ_{g∈G}√π(*g*) ≥ π(*G*)/√(π_max). If π_max ≤ *C*/*M* then the main term of K1.1 is at least (1 − π(*G*^c))√(*C*_b/*C*), which does not decay unless π(*G*^c) is close to 1. In particular for every *z* with M-block frequencies ≤ *C*/*M* (Sturmian numbers with bounded partial quotients, automatic numbers with near-uniform factor frequencies) the weighted method gives no decaying bound, matching Proposition I2.3 (Morse–Hedlund) of Phase 36. What K1.1 changes is the accounting for non-uniformly recurrent and sparse *z*; what it does not do is bypass complexity ≥ *M*+1 when the mass is spread. *Entropy-sensitive conditional variances*, i.e. improving *C*_b/*M* by conditioning on the block type, were not pursued: for *b* = 2 and the half circle the variance is exactly 1/(4*M*) (Phase 36), so the (log *N*)^(−1/2) rate is sharp for this method.

### K2. Lossless floors: the exact floor profile

For a cluster μ put *a*_ℓ(μ) = min_{|w|=ℓ} *b*^ℓ μ[*w*] (normalized floor) and for a number *x* let *a*_ℓ(*x*) be the infimum over its clusters.

**Theorem K2.1 (paper proof; C4).** For *x* = *U* + *r*_L as in Theorem I1 and ζ ∈ [1−β, 1−α],

```math
a_\ell(\mu_\zeta)=1\ (\ell\le L),\qquad a_\ell(\mu_\zeta)=1-\zeta\ (\ell>L),\qquad a_\ell(x)=1\ (\ell\le L),\quad a_\ell(x)=\alpha\ (\ell>L).
```

*Proof.* μ_ζ[*w*] = (1−ζ)*b*^−ℓ + ζν_ℓ[*w*]; for ℓ ≤ *L* ν_ℓ is uniform, and for ℓ > *L* some *w* has ν_ℓ[*w*] = 0 because ν has *b*^L < *b*^ℓ atoms. ∎

Consequences. (i) The stabilization threshold of Phase 36 I3.3 ("*a*_ℓ constant once *b*^ℓ > *K*", *K* the number of atoms) is **sharp** for single orbits: here *K* = *b*^L and the floor is still 1 at ℓ = *L* = log_b *K* and equals α from ℓ = *L*+1. (ii) The stabilized infimum floor *a*_∞(*x*) = α does not depend on *r*, *L*, or the rational translation, and by Phase 36 I3.1 it is invariant under all rational affine maps (the proof there places no condition on the denominator); the **single-step** floor profile (*a*_ℓ = 1 for ℓ ≤ *L*, *a*_ℓ = α for ℓ > *L*) applies specifically to *r*_L (and more generally to any *L*-uniform rational orbit that omits at least one (*L*+1)-word), whereas general rational shifts such as *r* = 1/7 or *r* = 1/13 can have intermediate steps before stabilizing at α (per [R4 review](reviews/r4-cyclotomic-transfer-gemini.md), F4). (iii) The Phase 36 exclusion of de Bruijn mixtures with infinitely many order weights is unchanged: a single de Bruijn atom of any order is allowed (the case above), an infinite mixture is not a cluster of any member. *C4* verifies the profile for 186 (*b*, *p*, pair, *L*) combinations.

### K3. Convergence of finite cap-with-overflow hierarchies

Setting (GF-180 / `CarryClosure.lean`). Columns *i* = 1,…,*J* with raw sums *R*_i ∈ ℕ, digits *d*_i ∈ [0,*b*−1] and carries *c*_i ∈ ℕ satisfying *R*_{i+1} + *c*_{i+1} = *d*_{i+1} + *b* *c*_i (the carry out of column *i*+1 into column *i*); the window system **with zero incoming carry** on columns *j*+1,…,*j*+*w* is the same recursion started with 0 at column *j*+*w*, with output carry *c*⁰_j and digits *d*⁰_{j+i}. The **level-(*M*_R, *M*, *w*) digit** is *d*^{(M_R,M,w)}_i = (min(*R*_i, *M*_R) + min(*c*⁰_i, *M*)) mod *b*, a function of a finite window and a finite state, i.e. the finite-state relaxation of the problem. Define the sandwich defect *G*_j^{(w)} = *c*_j − *c*⁰_j.

**Lemma K3.1 (exact, paper proof; C7).** (i) 0 ≤ *G*_j^{(w)} ≤ ⌈*c*_{j+w}/*b*^w⌉. (ii) If *G*_j^{(w)} ≥ 1 then *c*_{j+w} ≥ 1 and *d*⁰_{j+i} = *b*−1 for all 1 ≤ *i* ≤ *w* − *t*₀, where *t*₀ = ⌈log_b *c*_{j+w}⌉. (iii) (Conservation) (*b*−1) Σ_{j=1}^{N−1} *c*_j = Σ_{i≤N} *R*_i − Σ_{i≤N} *d*_i + *c*_N − *b* *c*₀.

*Proof.* Write *G*_{j+i} for the defect of the window system at column *j*+*i*, with *G*_{j+w} = *c*_{j+w}; with *a*_i = *R*_{j+i} + *c*⁰_{j+i}, *G*_{j+i−1} = ⌊(*a*_i + *G*_{j+i})/*b*⌋ − ⌊*a*_i/*b*⌋ ≥ 0, and ⌊*x* + *s*⌋ − ⌊*x*⌋ ≤ ⌈*s*⌉ for real *x* and *s* ≥ 0 (applied with *x* = *a*_i/*b*, *s* = *G*_{j+i}/*b*) gives *G*_{j+w−t} ≤ ⌈*c*_{j+w}/*b*^t⌉, hence (i), and *G* = 0 propagates to the left. If *G*_{j+i−1} ≥ 1 and *G*_{j+i} = 1 (which holds for *i* ≤ *w* − *t*₀ by (i) and the chain), then ⌊(*a*_i+1)/*b*⌋ > ⌊*a*_i/*b*⌋ forces *a*_i ≡ −1 (mod *b*), i.e. *d*⁰_{j+i} = *b*−1. (iii) is the telescoping sum of the identity. ∎

**Hypotheses (stationary conservation / transversality, overflow, seam).** (F) sup_N *N*^−1 Σ_{i≤N} *R*_i ≤ *R̄* < ∞ **and** boundary carry transversality *c*_N / *N* → 0 as *N* → ∞ (required per [R4 review](reviews/r4-cyclotomic-transfer-gemini.md), F1, to exclude ghost-carry solutions such as *b* = 2, *R*_i ≡ 0, *d*_i ≡ 1, *c*_i = 2^i − 1; combined with (iii), (F) yields limsup_N *N*^−1 Σ_{j<N} *c*_j ≤ *R̄*/(*b* − 1)). (G) *geometric overflow domination*: limsup_N *N*^−1 Σ_{i≤N}(*R*_i − *t*)₊ ≤ *C*κ^t for all *t*, with κ < 1. (Σ) *seam-run decay*: for each fixed *w* and *s* ≤ *w*, the upper density of {*j* : *d*⁰_{j+1} = … = *d*⁰_{j+s} = *b*−1} is ≤ *C*′ρ^s, ρ < 1 (the zero-incoming window digits have no positive-density runs of *b*−1).

**Theorem K3.2 (convergence of the hierarchy; paper proof, uses `CarryClosure.carry_window_overflow`; C7).** Under (F), (G), (Σ), for every fixed (*M*_R, *M*, *w*) with *w* ≥ 2 (or *w* = 1 under the empty-run convention *s* = 0 in (Σ), which forces *C*′ ≥ 1; where *d*^{(M_R,M,w)}_i uses the uncapped window carry *c*⁰_i — or, if all *w* window raw inputs are also capped at *M*_R, multiplying the *C*κ^{M_R} term by *w*+1 as noted in R4 Finding F5), taking limsup_{N→∞} at a fixed auxiliary window *t* and then letting *t* → ∞ yields that the upper density of positions *i* with *d*_i ≠ *d*^{(M_R,M,w)}_i is at most

```math
C\kappa^{M_R}+\frac{C}{b-1}\,\kappa^{(b-1)M}+\frac{\bar R}{b-1}\,b^{-\lceil w/2\rceil}+C'\rho^{\lfloor w/2\rfloor},
```

which tends to 0 geometrically in each of *M*_R, *M*, *w* (when all window inputs are capped at *M*_R, along any path with (*w*+1)κ^{M_R} → 0). Consequently every fixed-length-*s* digit-window statistic of the true trajectory is approximated with error ≤ *s* times this upper-density bound by the corresponding statistic of the level-(*M*_R, *M*, *w*) trajectory. (Passing from trajectory-level approximation to convergence of optimal values of a hierarchy of LP relaxations requires specifying nested nonempty compact feasible sets and continuous objectives in a common topology, which is outside K3.2; per Phase 38 `S0-Audit-Sol` Finding 2.)

*Proof.* A mismatch at column *i* requires *R*_i > *M*_R, or *c*_i > *M*, or *G*_i^{(w)} ≥ 1 (otherwise *c*⁰_i = *c*_i and no cap acts). Upper densities: (a) *R*_i > *M*_R means (*R*_i − *M*_R)₊ ≥ 1 for an integer, so limsup_N *N*^−1 #{*R*_i > *M*_R} ≤ limsup_N *N*^−1 Σ(*R*_i − *M*_R)₊ ≤ *C*κ^{M_R} by (G); (b) summing the GF-180 window inequality (*c*_j − *M*)₊ ≤ Σ_{i<t} (*R*_{j+i+1} − (*b*−1)*M*)₊ *b*^−(i+1) + (*c*_{j+t} − *M*)₊ *b*^−t over *j* < *N* at a fixed auxiliary window *t*, taking limsup_{N→∞} using (G) and forward-shift conservation (giving limsup_N *N*^−1 Σ(*c*_j − *M*)₊ ≤ (*C*/(*b*−1)) κ^{(b−1)M} + *b*^−t *R̄*/(*b*−1)), and then letting *t* → ∞ gives limsup_N *N*^−1 #{*c*_j > *M*} ≤ (*C*/(*b*−1)) κ^{(b−1)M}; (c) by Lemma K3.1(ii), *G*_i^{(w)} ≥ 1 implies *c*_{i+w} > *b*^(⌈w/2⌉) (upper density ≤ *R̄**b*^−⌈w/2⌉/(*b*−1) by Markov) or a run of *b*−1 of length *w* − ⌈w/2⌉ = ⌊*w*/2⌋ in the zero-incoming digits (upper density ≤ *C*′ρ^⌊w/2⌋ by (Σ), using *w* ≥ 2 or the empty-run convention *s* = 0 with *C*′ ≥ 1 at *w* = 1). ∎

*Checks (C7).* 1680 exact instances: the GF-180 window inequality, conservation, the sandwich 0 ≤ *G* ≤ ⌈*c*/*b*^w⌉ and Lemma K3.1(ii) for *b* ∈ {2,3,5}. For *b* = 2, *J* = 6000 random sums, the density of {*G*^{(w)} ≥ 1} for *w* = 2,4,…,12 is 0.2472, 0.0566, 0.0117, 0.0026, 0.0007, 0.0002, each below the sampled union-bound proxy of Theorem K3.2(c). The averaged overflow bound and the Markov bound are verified for *M* = 0..5 on exponentially distributed sums. (**finite measurements** only for the densities.)

**Proposition K3.3 ((F) and (G) alone are insufficient without seam control; paper proof; C7).** There is a single bounded infinite sequence *R* (satisfying (F) and (G)) for which the finite-window hierarchy fails to converge at every fixed width *w*. For any radix *b* ≥ 2, take the constant stream *R*_i = *b*−1, *c*_i = 1, and *d*_i = 0 for all *i* ≥ 1 (exact recurrence and canonical carries, since Σ_{j≥1} *b*^−j (*b*−1) = 1; *c*_N/*N* = 1/*N* → 0, and *R*_i is bounded so (F) and (G) hold). For every finite window width *w* ≥ 1, the zero-incoming sum is 1 − *b*^−w, its output carry is 0, and every level digit with *M*_R ≥ *b*−1 equals *b*−1 ≠ 0 = *d*_i, giving asymptotic mismatch density **1** for every fixed *w* on this single infinite stream (per Phase 38 `S0-Audit-Sol` Finding 1). Thus (F) and (G) alone do not imply hierarchy convergence, though exponential seam decay (Σ) is sufficient rather than logically necessary for every convergent stream (the alternate lift *c*_i = 0, *d*_i = *b*−1 on the same raw input has mismatch density 0). On a finite truncated prefix of length ℓ (*R*_i = *b*−1 for 1 ≤ *i* ≤ ℓ, *R*_{ℓ+1} = *b*, 0 afterwards; *b* = 2, 3, ℓ = 200, *w* = 20 in C7), the same critical seam produces 181 carry mismatches over carry indices 0..200 (180 digit mismatches over columns 1..200).

## 6. Negative results and weakest missing inputs

* **Equal finite-state dimensions in (0,1):** impossible for finite combinations (Phase 36), impossible for the limiting resonance curve of every frozen lacunary combination (Theorem I3.2(b)); the coupled regime is open.
* **The per-cell short-segment estimate (UH):** false (Section I3.2(d)); any proof for infinite combinations needs aggregated cancellation across cells.
* **Plain de Bruijn alignment:** fails in radix *b*^s when gcd(*s*, *b*) > 1 (Prop. I1.2); one rational cannot be aligned for all *s*.
* **Full-language union bound for near-uniform *z*:** unchanged barrier (Prop. K1.3).
* **Seam-free carry hierarchy:** false (Prop. K3.3).
* **Missing:** mixed-modulus orbit estimate for NN positions (I4.2); (TW) and (AG) for I3.3; formalization of the prime-power reduction; radices multiplicatively independent of *b*; a Lean statement of Theorem I1 (the Fourier step needs `CyclotomicFourier.orbit` for the base *b*^π, which exists in the file as a private lemma with arbitrary base).

## 7. Proposed registry material (not written)

* **GF-177 extension / new GF entry (Theorem I1 + I2.1 + I2.3 + K2.1):** arbitrary-order normal numbers with prescribed cyclotomic dimension pair, exact cluster law (1−ζ)λ + ζν, exact discrepancy spectrum (1−α)*D*(ν), (1−β)*D*(ν); status `lean+paper`; related GF-34, GF-177, GF-181. Scope: single prime, prime power under the Phase 36 reduction; irrational/equal pairs open.
* **New GF entry (Theorem I4.3):** affine-in-*k* *p*-adic atom residues (closes the *p* ∣ *d* atom gap of GF-177); status `paper`, finite certificate 195 residues.
* **New GF entry (Theorem K1.1):** occurrence-weighted block translation bound; refines the translation inequality of GF-181 (which is the special case *G* = Γ with the cruder exceptional term).
* **GF-180 extension (Theorem K3.2 and Prop. K3.3):** convergence of the capped hierarchy with explicit rates and the necessity of seam-run decay.
* No benchmark status is changed: nothing here establishes a status of a fixed benchmark constant.

## 8. Reproduction

```text
python3 -B scripts/phase37_cyclotomic_transfer_sonnet.py            # all sections, about 8 s
python3 -B scripts/phase37_cyclotomic_transfer_sonnet.py C1 C4 C8   # selected sections
```

Section map: C1 de Bruijn orbit geometry, window laws and alignment; C2 direct simulation of *U* + 1/5 (exact cell digits plus finite measurements); C3 discrepancy spectrum (exact table and one finite measurement); C4 sweep over (*b*, *p*, pair, *L*) of cluster laws, floors and tuples; C5 freezing lemma and near-equal pairs; C6 weighted block bound audit; C7 carry hierarchy; C8 *p*-adic atom residues; C9 prime-power instance and two-prime classification. The script imports the Phase 36 module `phase36_spectra_transfer_sonnet.py`. All arithmetic is exact (`Fraction`, big integers) except display and the explicitly labelled finite measurements; the asymptotic statements rest on the written proofs and the kernel inputs named in §0. Cross-model review is not independent human peer review.
