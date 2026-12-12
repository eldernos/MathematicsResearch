# Phase 51 · Lane W1-C2 · Remainder information, the finite-state-dimension endpoint and growing heads for ln 2 = α<sub>2,3</sub> + R

**Assignment.** `W1-C2` (`claude-opus-5-5`), Campaign III Tracks C3–C5, branch `research/phase-51-global-arithmetic-constraints`, base `e1c35de`. Companion verifier: [`scripts/phase51_c2_log2_remainder_heads_opus.py`](../../scripts/phase51_c2_log2_remainder_heads_opus.py). It uses exact `int`/`Fraction` arithmetic only, contains no float, no `float()`, no `assert` and no true division except two `Fraction / Fraction` (self-audited), and makes 210,935 checks. Its output is byte-identical under `python -B` and `python -B -O` (§7).

**Status.** `OB-12` (infinitely many base-4 zeros of ln 2) remains **Open**. No benchmark status changes. This lane proves no new infinite digit statement for ln 2, ln 3, ternary ln 2 or ln(1 + 1/m). It sharpens exactly where the decomposition ln 2 = α<sub>2,3</sub> + *R* can and cannot help, closes the finite-state-dimension endpoint, adds two new barriers, and isolates one natural sufficient criterion that the actual remainder is *observed* to satisfy at the two largest accessible Stoneham scales.

**Evidence labels.** New statements are **Paper proof** unless marked otherwise. **Finite certificate** means a bounded exact computation in the verifier, never a statement about an infinite expansion. **Conditional** marks a statement that depends on an unproved hypothesis named next to it. **External input** marks a published theorem used without proof here. Kernel-verified inputs cited (not rebuilt): binary normality of α<sub>2,3</sub> (`binary_power_normal`, [StonehamPolynomial.lean](../../NormalityChecker/StonehamPolynomial.lean)) and rational affine invariance of normality (`normal_affine_rat_iff`, [ExpansionArchitecture.lean](../../NormalityChecker/ExpansionArchitecture.lean)). External inputs: Kolmogorov–Sinai entropy theory with natural extensions, the conditional-entropy (Abramov–Rokhlin) formula, the Rokhlin–Sinai identification of the remote past with a zero-entropy (Pinsker) factor, Furstenberg's disjointness of K-systems from zero-entropy systems (1967), uniqueness of the measure of maximal entropy of a full shift, the Newhouse gap lemma (1979; Astels 2000), base-2 → base-4 normality (Pillai), and normality of α<sub>*b*,*c*</sub> for coprime *b*, *c* (Stoneham 1973; Bailey–Crandall 2002) where a core other than α<sub>2,3</sub> is used. Inherited **Paper proof** inputs: Phase 38 Lemma 1.2 (finite-state dimension = entropy of limit measures, `GF-197`), and Phase 50 Theorems A, B, C and Lemmas 2.2, W (`GF-463`, `BA-227`). This lane kernel-verified nothing. Cross-model review, when it occurs, is not independent human peer review.

## 0. Results at a glance

Throughout, θ<sub>*b*</sub> = log(*b*/(*b*−1)), so θ<sub>4</sub> = log(4/3) ≈ 0.28768 nats, and log<sub>4</sub>(4/3) ≈ 0.20752.

| # | Result | Label |
|---|---|---|
| 1 | **Closed endpoint for upper dimension.** For *b* ≥ 3, *S* base-*b* normal and *X* = *S* + *R*: Dim<sub>FS</sub>(*R*; *b*) **≤** log<sub>*b*</sub>(*b*/(*b*−1)) forces every base-*b* digit of *X* to have positive lower frequency. The equality case is new: Phase 50 had only the strict inequality. The theorem fails for *b* = 2. | Paper proof (+ External inputs) |
| 2 | **Lower dimension.** dim<sub>FS</sub>(*R*; *b*) < log<sub>*b*</sub>(*b*/(*b*−1)), or equality with the infimum attained by a limit measure, forces positive upper frequency of every digit. **Equality with the infimum not attained permits total omission**: there is *y* with no base-4 digit 0 at all and dim<sub>FS</sub>(*y* − α<sub>2,3</sub>; 4) = log<sub>4</sub>(4/3) exactly. | Paper proof |
| 3 | **Sharp frontier table** (§2.6), including avoiders with Dim<sub>FS</sub>(*R*′) ∈ (log<sub>4</sub>(4/3), log<sub>4</sub>(4/3) + ε], the closed single-digit bias threshold *p*\* ∈ (0.9413, 0.9414], and a cyclotomic Fourier lemma. | Paper proof + Finite certificate |
| 4 | **Taylor-subsum barrier.** For every *n*<sub>0</sub> ≥ 40 there is *E*′ ⊂ ℕ ∖ {3, 9, 27, …} that contains every index ≤ *n*<sub>0</sub> of that set, differs from it, and has α<sub>2,3</sub> + ∑<sub>*n*∈*E*′</sub> 1/(*n*2<sup>*n*</sup>) with all base-4 digits beyond position *J*(*n*<sub>0</sub>) in {1,2,3}. The arithmetic shape of *R* (a positive Taylor subsum with the correct head) is therefore insufficient. The proof is independent of the core. | Paper proof (Newhouse gap lemma, External input) + Finite certificate |
| 5 | **Information-rate form of the budget.** If some joint limit of (*S*, *R*) has mutual-information rate < log(4/3), every digit of *X* has positive upper frequency. The threshold is attained, not exceeded, by the independent generic countermodel, so the closed version is false. | Paper proof |
| 6 | **Window conditional-entropy criterion C1.** On any window *J*, H<sub>*J*</sub>(*S*-word ∣ *R*-word) > log(2·3<sup>*L*</sup>) forces a base-4 zero of *X* in *J* + [1, *L*]. With *L* = 3 on cleared Stoneham windows, C1 for infinitely many *m* proves `OB-12`, and joint normality of (α<sub>2,3</sub>, ln 2) implies C1 for all large *m*. **Finite certificate:** the actual *R* satisfies C1 on the *m* = 9 full window and on both *m* = 10 windows. It fails on every window with *m* ≤ 8 and on the first *m* = 9 period, where the plug-in bias dominates. Every zero-avoiding countermodel fails C1, as required. | Paper proof + Finite certificate |
| 7 | **Multi-core collective information.** If *X* = *A*<sub>*i*</sub> + *R*<sub>*i*</sub> with (*A*<sub>1</sub>, …, *A*<sub>*m*</sub>) jointly normal, then ∑ Dim<sub>FS</sub>(*R*<sub>*i*</sub>; 4) ≤ *m* − log<sub>4</sub> 3 (closed) forces positive lower frequency of all digits. The sum threshold is sharp. For actual Stoneham cores it is **Conditional** on their joint normality, which is not registered. | Paper proof / Conditional |
| 8 | **Multi-component and multi-core barriers.** In the generic countermodel for *X* = *A*<sub>1</sub> + … + *A*<sub>*m*</sub> + *R*′, the remainder *R*′ is jointly normal with every proper sub-family of the components, and the conclusion lives only on the diagonal Fourier family. Per-digit or synchronized choices among countably many cores are defeated by one simultaneous generic countermodel per digit. Collective carry balance holds exactly for the 2/5 avoider. | Paper proof + Finite certificate |
| 9 | **Growing-head depth barrier.** 1/(*q*\*2<sup>*q*\*</sup>) ≤ ln 2 − *F*<sub>*S*</sub> ≤ 1/((*S*+1)2<sup>*S*</sup>). Heads with *S* seeds fix only ⌈(*S* + 2 + log<sub>2</sub>(*S*+1))/2⌉ base-4 digits. In the `GF-285` range, uniform growing-head theorems therefore constrain only *O*(log *N* (log log *N*)<sup>2</sup>) leading digits of ln 2. Sparse schedules, conditional head means and digit-interval bounds all need the full diagonal *S* ≥ 2*N* − log<sub>2</sub>*N* − *O*(1). | Paper proof + Finite certificate |
| 10 | **Other logarithms.** ln 3 = 1 + 2α<sub>2,3</sub> + *R*<sup>(3)</sup> (base 4), ln 2 = 2/3 + 2α<sub>3,5</sub> + *R*<sup>tern</sup> (base 3), ln(1 + 1/*m*) = 2/*b* + 2α<sub>*b*,*p*</sub> + … (base *b* = 2*m*+1). Results 1–8 transfer with threshold log<sub>*b*</sub>(*b*/(*b*−1)). The Taylor-subsum barrier does **not** transfer: for ternary ln 2 the subsum set and the digit-avoiding set have dimensions summing to 0.946 < 1. | Paper proof; transfer of 4 Open |

## 1. Conventions

For a real *z*, write *z*<sub>*n*</sub> = {*b*<sup>*n*</sup>*z*} and *d*<sub>*n*+1</sub>(*z*) = ⌊*b z*<sub>*n*</sub>⌋ (greedy digits). Let *T*(*x*) = {*bx*}, let Σ<sub>*b*</sub> = {0, …, *b*−1}<sup>ℕ</sup> with shift σ, and let π : Σ<sub>*b*</sub> → 𝕋 be the coding map. π is continuous, at most 2-to-1, and injective off the countable set of sequences ending in 0<sup>∞</sup> or (*b*−1)<sup>∞</sup>. Hence π<sub>\*</sub> preserves Kolmogorov–Sinai entropy (bounded-to-one factor).

𝓛<sub>sym</sub>(*z*) is the set of weak-\* limits of *N*<sup>−1</sup>∑<sub>*n*<*N*</sub>δ<sub>σ<sup>*n*</sup>*d*(*z*)</sub> on Σ<sub>*b*</sub>. Cylinders are clopen there, so word frequencies converge exactly along a convergent subsequence and no boundary-atom issue arises. The circle limit set is 𝓛(*z*) = π<sub>\*</sub>𝓛<sub>sym</sub>(*z*). Joint limits of several digit sequences are taken on products of Σ<sub>*b*</sub>, along common subsequences.

Finite-state dimension follows the repository convention of Phase 38 §1 (sliding windows *H*<sup>*L*</sup><sub>[0,*N*)</sub>, with the aligned-block characterization equivalent by EXT-1 there):

```math
\dim_{\mathrm{FS}}(z;b)=\lim_{L\to\infty}\liminf_{N\to\infty}\frac{H^L_{[0,N)}(z)}{L\log b},\qquad
\operatorname{Dim}_{\mathrm{FS}}(z;b)=\lim_{L\to\infty}\limsup_{N\to\infty}\frac{H^L_{[0,N)}(z)}{L\log b}.
```

*S* = α<sub>2,3</sub> = ∑<sub>*j*≥1</sub>1/(3<sup>*j*</sup>2<sup>3<sup>*j*</sup></sup>), *R* = ln 2 − *S* = ∑<sub>*n*∈*E*<sub>0</sub></sub>1/(*n*2<sup>*n*</sup>) with *E*<sub>0</sub> = ℕ ∖ {3, 9, 27, …} (so *n* = 1 is included), *X* = ln 2. 𝒜<sub>*d*</sub> is the set of reals whose base-4 expansion eventually omits digit *d*.

## 2. Track C3·1: the exact dimension–entropy bridge and the endpoint

### 2.1 The bridge (inherited)

**Proposition 2.1 (Phase 38 Lemma 1.2, `GF-197`).** dim<sub>FS</sub>(*z*; *b*) log *b* = inf<sub>ν∈𝓛<sub>sym</sub>(*z*)</sub> *h*(ν) and Dim<sub>FS</sub>(*z*; *b*) log *b* = max<sub>ν∈𝓛<sub>sym</sub>(*z*)</sub> *h*(ν). The maximum is attained. The infimum need not be.

*Proof.* Inherited (Paper proof). The infimum statement interchanges two infima: inf<sub>*L*</sub> min<sub>ν</sub> *H*<sub>ν</sub>(ℙ<sup>*L*</sup>)/*L* = inf<sub>ν</sub> *h*(ν). The maximum statement uses a Dini argument on the non-increasing continuous functions *H*<sub>ν</sub>(ℙ<sup>2<sup>*k*</sup></sup>)/2<sup>*k*</sup>. □

So "Dim<sub>FS</sub>(*R*; 4) < log<sub>4</sub>(4/3)" says that **every** ν ∈ 𝓛<sub>sym</sub>(*R*) has *h*(ν) < log(4/3). "dim<sub>FS</sub>(*R*; 4) < log<sub>4</sub>(4/3)" says that **some** ν does. With Phase 50 Theorem A (*h*(ρ) + *h*(κ) ≥ log 4 for paired limits) this gives the strict implications to positive lower and upper digit frequency. The new content of §2 is the equality case.

### 2.2 Two lemmas

**Lemma 2.2 (Fourier nonvanishing).** Let *b* ≥ 3, *d* ∈ {0, …, *b*−1}, *A* = {0, …, *b*−1} ∖ {*d*}, and κ<sub>*A*</sub> = π<sub>\*</sub>(uniform Bernoulli on *A*<sup>ℕ</sup>). Then κ̂<sub>*A*</sub>(*h*) ≠ 0 for every *h* ∈ ℤ.

*Proof.* κ̂<sub>*A*</sub>(*h*) = ∏<sub>*k*≥1</sub>φ(*h*/*b*<sup>*k*</sup>) with φ(*t*) = (*b*−1)<sup>−1</sup>∑<sub>*j*∈*A*</sub>e(*jt*). The product converges absolutely because \|1 − φ(*t*)\| ≤ 2π*b*\|*t*\|. It is therefore nonzero if every factor is. If *t* ∈ ℤ then φ(*t*) = 1. Otherwise *t* = *a*/*D* in lowest terms with 1 < *D* \| *b*<sup>*k*</sup>, and ζ = e(*t*) ≠ 1.

Suppose ∑<sub>*j*∈*A*</sub>ζ<sup>*j*</sup> = 0. Then (ζ<sup>*b*</sup> − 1)/(ζ − 1) = ζ<sup>*d*</sup>. If *D* \| *b*, the left side is 0 ≠ ζ<sup>*d*</sup>. Otherwise taking moduli gives \|sin π*bt*\| = \|sin π*t*\|, hence *bt* ≡ ±*t* (mod 1). So *D* \| *b* ∓ 1, which is impossible because gcd(*D*, *b* ∓ 1) = 1 and *D* > 1. □

**Finite certificate (B).** For *b* = 3, …, 12, every omitted digit and every *D* > 1 dividing *b*<sup>2</sup>, the polynomial ∑<sub>*j*∈*A*</sub>*x*<sup>*j*</sup> is not divisible by Φ<sub>*D*</sub>(*x*). This gives 448 exact cyclotomic remainders.

For *b* = 2 the lemma holds (φ is a single exponential), but it is useless, as Remark 2.5 shows.

**Lemma 2.3 (entropy additivity with a K-factor forces independence).** Let (*Y*<sub>*n*</sub>, *Z*<sub>*n*</sub>)<sub>*n*∈ℤ</sub> be a jointly stationary finite-alphabet process. Suppose the *Y*-process is a K-process and *h*(*Y* ∨ *Z*) = *h*(*Y*) + *h*(*Z*) < ∞. Then σ(*Y*) and σ(*Z*) are independent.

*Proof.* We use *h*(*Y* ∨ *Z*) = *h*(*Y*) + *H*(*Z*<sub>0</sub> ∣ *Z*<sub><0</sub> ∨ σ(*Y*)) (External input). Equality gives *H*(*Z*<sub>0</sub> ∣ *Z*<sub><0</sub> ∨ σ(*Y*)) = *H*(*Z*<sub>0</sub> ∣ *Z*<sub><0</sub>), so *Z*<sub>0</sub> ⊥ σ(*Y*) given *Z*<sub><0</sub>. By stationarity *Z*<sub>*k*</sub> ⊥ σ(*Y*) given *Z*<sub><*k*</sub>. Multiplying conditionals gives σ(*Z*<sub>[−*m*,*k*]</sub>) ⊥ σ(*Y*) given *Z*<sub><−*m*</sub> for all *k*.

Take bounded *F* ∈ σ(*Z*<sub>[−*k*,*k*]</sub>) and *G* ∈ σ(*Y*), and let *m* → ∞. The reverse martingale theorem gives E[*FG* ∣ 𝒯] = E[*F* ∣ 𝒯]E[*G* ∣ 𝒯] for the remote past 𝒯 = ∩<sub>*m*</sub>σ(*Z*<sub><−*m*</sub>). By density this holds for all *F* ∈ σ(*Z*).

𝒯 is shift-invariant and generates a zero-entropy factor (Rokhlin–Sinai, External input). The *Y*-factor is K, so Furstenberg disjointness (External input) gives 𝒯 ⊥ σ(*Y*). Hence E[*FG*] = E[E[*F* ∣ 𝒯]E[*G*]] = E[*F*]E[*G*]. □

### 2.3 The endpoint theorem

**Theorem 2.4 (closed entropy endpoint).** Let *b* ≥ 3, *S* base-*b* normal, *R* real, *X* = *S* + *R*, θ<sub>*b*</sub> = log(*b*/(*b*−1)).

- (a) If *h*(ν) ≤ θ<sub>*b*</sub> for every ν ∈ 𝓛<sub>sym</sub>(*R*), every base-*b* digit of *X* has positive lower frequency.
- (b) If *h*(ν) ≤ θ<sub>*b*</sub> for some ν ∈ 𝓛<sub>sym</sub>(*R*), every base-*b* digit of *X* has positive upper frequency.

*Proof.* Fix a digit *d* and a subsequence *N*<sub>*i*</sub> along which the frequency of *d* in *X* tends to 0. For (a), such a subsequence exists when the lower frequency is 0. For (b), start from the subsequence realizing ν; if the upper frequency of *d* is 0, the frequency tends to 0 along it as well. Refine so that the triple of digit sequences of (*S*, *R*, *X*) has a joint limit Λ on Σ<sub>*b*</sub><sup>3</sup> with marginals ν<sub>*S*</sub>, ν<sub>*R*</sub>, ν<sub>*X*</sub>. Here ν<sub>*R*</sub> ∈ 𝓛<sub>sym</sub>(*R*), and in case (b), ν<sub>*R*</sub> = ν.

1. *Marginals.* ν<sub>*S*</sub> is uniform Bernoulli by normality. ν<sub>*X*</sub>[*d*] = 0, and shift-invariance gives ν<sub>*X*</sub>(σ<sup>−*k*</sup>[*d*]) = 0 for all *k*. So ν<sub>*X*</sub> lives on *A*<sup>ℕ</sup>, *A* = {0, …, *b*−1} ∖ {*d*}, and *h*(ν<sub>*X*</sub>) ≤ log(*b*−1).
2. *The S-coordinate is a function of the others.* The closed relation π(*s*) = π(*x*) − π(*r*) holds on the orbit, hence Λ-a.s. ν<sub>*S*</sub> gives mass 0 to the countable non-injectivity set of π. Therefore *s* = π<sup>−1</sup>(π(*x*) − π(*r*)) Λ-a.s., and the projection Λ → Λ<sub>*R*,*X*</sub> is an isomorphism. This step absorbs **all carry propagation** in *S* + *R*: the carry *c*<sub>*n*</sub> = ⌊*S*<sub>*n*</sub> + *R*<sub>*n*</sub>⌋ depends on the entire future, but it is a continuous function of the pair of reals, and no finite-state carry model is needed.
3. *Entropy chain.* log *b* = *h*(ν<sub>*S*</sub>) ≤ *h*(Λ) = *h*(Λ<sub>*R*,*X*</sub>) ≤ *h*(ν<sub>*R*</sub>) + *h*(ν<sub>*X*</sub>) ≤ θ<sub>*b*</sub> + log(*b*−1) = log *b*. Every inequality is therefore an equality. In particular *h*(ν<sub>*X*</sub>) = log(*b*−1), so ν<sub>*X*</sub> is the unique measure of maximal entropy on *A*<sup>ℕ</sup>, the uniform Bernoulli measure, which is K. Also *h*(Λ<sub>*R*,*X*</sub>) = *h*(ν<sub>*R*</sub>) + *h*(ν<sub>*X*</sub>).
4. *Independence.* Pass to the natural extension of Λ<sub>*R*,*X*</sub> and apply Lemma 2.3 with *Y* the *X*-digits and *Z* the *R*-digits. The two digit processes are independent, so (π(*r*), π(*x*)) has law ρ ⊗ κ<sub>*A*</sub>, where ρ = π<sub>\*</sub>ν<sub>*R*</sub>.
5. *Fourier.* π(*s*) = π(*x*) − π(*r*) has law Leb, so κ̂<sub>*A*</sub>(*h*)·conj(ρ̂(*h*)) = 0 for *h* ≠ 0. Lemma 2.2 gives ρ̂(*h*) = 0, so ρ = Leb. Then ν<sub>*R*</sub> is uniform Bernoulli and *h*(ν<sub>*R*</sub>) = log *b* > θ<sub>*b*</sub>, because *b* − 1 > 1. This contradicts step 3. □

**Remark 2.5 (b = 2 is a genuine exception).** For *b* = 2, θ<sub>2</sub> = log 2 is the full entropy, so the hypothesis always holds. Yet *R* = −*S* gives *X* = 0. In the proof, step 5 yields ρ = Leb with *h* = log 2 = θ<sub>2</sub>, and there is no contradiction. The theorem genuinely needs *b* ≥ 3.

**Corollary 2.6 (dimension form, base 4).** Let *S* be base-4 normal.

1. Dim<sub>FS</sub>(*R*; 4) ≤ log<sub>4</sub>(4/3) ⇒ all four digits of *S* + *R* have positive lower frequency.
2. dim<sub>FS</sub>(*R*; 4) < log<sub>4</sub>(4/3) ⇒ all four digits have positive upper frequency.
3. dim<sub>FS</sub>(*R*; 4) = log<sub>4</sub>(4/3) with the infimum in Proposition 2.1 attained ⇒ all four digits have positive upper frequency.
4. For words, the strict Phase 50 Corollary A.1 stands. The closed version would need Fourier nonvanishing and the K-property for the Parry measure of each word-avoiding shift, which is not established here (Open).

*Proof.* Proposition 2.1 and Theorem 2.4. □

The quantitative strict bound of Phase 50 Corollary A.3 (lower density ≥ (1 − *h*<sub>0</sub>/log 4)·*f*<sub>\*</sub>(*h*<sub>0</sub>)) applies verbatim to each digit. At the endpoint, positivity holds but no uniform rate is claimed.

**Corollary 2.7 (sharpened bias criterion).** Suppose that along a subsequence the base-4 digit-frequency vector *f* of *R* has a coordinate *f*<sub>max</sub> ≥ *p*\*, where *p*\* is the root of φ(*p*) = −*p* log *p* − (1−*p*) log((1−*p*)/3) = log(4/3) in (1/4, 1). Then all four digits of *X* have positive upper frequency. If the inequality holds for all large *N*, they have positive lower frequency.

*Proof.* *h*(ν) ≤ *H*(*f*) ≤ φ(*f*<sub>max</sub>) ≤ log(4/3), using that φ decreases on [1/4, 1]. Then apply Theorem 2.4. □

**Finite certificate (C).** *p*\* ∈ (0.9413, 0.9414]. This replaces Phase 50's strict 19/20 = 0.95, which is rechecked.

### 2.4 Sharpness at both endpoints

**Theorem 2.8 (endpoint dichotomy, base 4, S = α<sub>2,3</sub> or any base-4 normal S).**

- (i) *Upper dimension is sharp from above.* For every ε > 0 there is *y* eventually omitting digit 0 with log<sub>4</sub>(4/3) < Dim<sub>FS</sub>(*y* − *S*; 4) ≤ log<sub>4</sub>(4/3) + ε.
- (ii) *Lower dimension endpoint permits omission.* There is *y* with **no** base-4 digit 0 and dim<sub>FS</sub>(*y* − *S*; 4) = log<sub>4</sub>(4/3) exactly. The infimum in Proposition 2.1 is not attained for *R*′ = *y* − *S*.

*Proof.* (i) The Phase 50 Theorem C avoider *y*<sub>*L*</sub> has a unique limit ρ<sub>*L*</sub> with *h*(ρ<sub>*L*</sub>) ≤ log(4/3) + *L*<sup>−1</sup>log(2*L* log 4 + 1). All symbolic lifts have the same entropy, so Dim<sub>FS</sub>(*y*<sub>*L*</sub> − *S*) = *h*(ρ<sub>*L*</sub>)/log 4. Strict inequality on the left is Theorem 2.4(a).

(ii) *Construction.* Let (*L*<sub>*j*</sub>) = 1, 1, 2, 1, 2, 3, 1, 2, 3, 4, …, so that every *L* occurs infinitely often. Fix the greedy covers *D*<sub>*L*</sub> and codes *f*<sub>*L*</sub> of Phase 50 Theorem C, with *f*<sub>*L*</sub> not constantly 3…3. Choose 0 = *a*<sub>0</sub> < *a*<sub>1</sub> < … with *L*<sub>*j*</sub> \| *a*<sub>*j*</sub> − *a*<sub>*j*−1</sub>. On [*a*<sub>*j*−1</sub>, *a*<sub>*j*</sub>), let the digits of *y* be *f*<sub>*L*<sub>*j*</sub></sub> applied to the aligned *L*<sub>*j*</sub>-blocks of *S* starting at *a*<sub>*j*−1</sub>. Every output block has digits in {1,2,3}, so *y* has no digit 0, and it does not end in 3<sup>∞</sup>. Write *R*′ = *y* − *S* = ∑<sub>blocks</sub>*d*<sub>*β*</sub>4<sup>−end(*β*)</sup> with *d*<sub>*β*</sub> ∈ *D*<sub>*L*(*β*)</sub>.

*Locality.* A block starting at position *t* changes *R*′<sub>*n*</sub> by less than 4<sup>*n*−*t*</sup>. So the orbit of *R*′ at positions ≤ *a*<sub>*j*</sub> − *K* is determined, up to 2·4<sup>−*K*</sup>, by the blocks before *a*<sub>*j*</sub>.

*Choice of a<sub>j</sub>.* 4<sup>*a*<sub>*j*−1</sub></sup>*S* is base-4<sup>*L*</sup> normal. So, as the segment length grows, the *k*-block statistics of the segment's *d*-sequence tend to those of the Bernoulli law β<sub>*L*</sub> of *f*<sub>*L*</sub>(*U*) − *U*. By the continuity argument of Theorem C, the empirical orbit measure of *R*′ over the segment tends to ρ<sub>*L*<sub>*j*</sub></sub>. Choose *a*<sub>*j*</sub> ≥ *j*·*a*<sub>*j*−1</sub> so large that the empirical measure over [0, *a*<sub>*j*</sub>) is within 1/*j* of ρ<sub>*L*<sub>*j*</sub></sub> in a fixed weak-\* metric. Then ρ<sub>*L*</sub> ∈ 𝓛(*R*′) for every *L*.

*Evaluation.* Proposition 2.1 gives dim<sub>FS</sub>(*R*′) log 4 ≤ inf<sub>*L*</sub>*h*(ρ<sub>*L*</sub>) = log(4/3). Conversely, every ν ∈ 𝓛<sub>sym</sub>(*R*′) pairs with a limit of the digits of *y*, which lives on {1,2,3}<sup>ℕ</sup> and has entropy ≤ log 3. Theorem A then gives *h*(ν) ≥ log(4/3). So dim<sub>FS</sub>(*R*′) = log<sub>4</sub>(4/3). If the infimum were attained, Theorem 2.4(b) would give *y* a digit 0. □

**Finite certificate (H).** A mixed avoider with segments *L* = 1, 2, 3, 1, 2, 3 (18,900 digits) has no digit 0, and the integer identity *Y* − ⌊4<sup>*D*</sup>*S*⌋ = ∑*d*<sub>*β*</sub>4<sup>*D*−end(*β*)</sup> holds exactly. Greedy cover sizes are \|*D*<sub>*L*</sub>\| = 2, 3, 5, 8 for *L* ≤ 4.

### 2.5 Edge cases

- **Canonical versus non-canonical expansions.** All definitions use greedy digits. A non-canonical expansion exists only for 4-adic rationals, and it differs only in a tail 3<sup>∞</sup> versus 0<sup>∞</sup>. Both tails have dimension 0. If *X* were a 4-adic rational, then *R* = *X* − *S* would be normal by `normal_affine_rat_iff`, so Dim<sub>FS</sub>(*R*) = 1. Under any hypothesis of Corollary 2.6, *X* is therefore irrational and its expansion is unique.
- **Atom at 0.** On the circle, an invariant κ can carry an atom at 0 coming from long 3-runs (or 0-runs). The symbolic formulation avoids splitting this atom. A 3-run contributes to digit 3, not digit 0, and the frequency hypothesis in Theorem 2.4 is on the symbolic cylinder [*d*].
- **Carries.** The digitwise identity *X*<sub>*n*</sub> = (*S*<sub>*n*</sub> + *R*<sub>*n*</sub> + *c*<sub>*n*</sub>) mod 4 with *c*<sub>*n*</sub> ∈ {0,1} is **Finite certificate (A)** at all 88,600 certified positions, with no carry out of the integer part. The infinite proof never uses a carry model: Φ(*s*, *r*) = (*s* + *r*, *r*) is a conjugacy of 𝕋².
- **Subsequence pairing.** "Some ρ" statements pair ρ with a κ along a refinement of ρ's own subsequence. "Every ρ" statements start from the subsequence on which the digit frequency degenerates.
- **Which digit.** All four digits are covered uniformly by Lemma 2.2. Interior digits 1, 2 need no atom discussion.
- **Upper versus lower dimension.** See Theorem 2.8 and the table below.

### 2.6 The exact frontier for hypotheses on R alone (S base-4 normal)

| Hypothesis on *R* | Conclusion for *X* = *S* + *R* | Sharp? |
|---|---|---|
| Dim<sub>FS</sub>(*R*; 4) ≤ log<sub>4</sub>(4/3) | All 4 digits positive lower frequency | Yes: for every ε, avoiders with Dim<sub>FS</sub> ∈ (log<sub>4</sub>(4/3), log<sub>4</sub>(4/3)+ε] (Theorem 2.8(i)) |
| dim<sub>FS</sub>(*R*; 4) < log<sub>4</sub>(4/3), or = with attained infimum | All 4 digits positive upper frequency | Yes: = with non-attained infimum allows *y* with no 0 at all (Theorem 2.8(ii)) |
| Digit bias *f*<sub>max</sub> ≥ *p*\* ≈ 0.9413 (closed) | As in Corollary 2.7 | Exact for the one-symbol entropy bound |
| *R* normal, irrational, μ = 2, μ<sub>2</sub> = 1, transcendental, *R*-type heads | None | Phase 50 Theorem B (`BA-227`) |

## 3. Track C3·2: what the actual remainder would have to supply

### 3.1 The exact form of translation neutrality

**Proposition 3.1.** Let 𝒫 be a property of reals.

1. For fixed *S*, the implication "𝒫(*R*) ⇒ *S* + *R* has infinitely many digits *d*" holds for all reals exactly when {𝒫} ∩ (𝒜<sub>*d*</sub> − *S*) = ∅.
2. A property of *R* alone works for every normal *S* exactly when {𝒫} ∩ (𝒜<sub>*d*</sub> − 𝒩<sub>4</sub>) = ∅, where 𝒩<sub>4</sub> is the set of base-4 normal numbers.
3. Corollary 2.6 shows {Dim<sub>FS</sub> ≤ log<sub>4</sub>(4/3)} ∪ {dim<sub>FS</sub> < log<sub>4</sub>(4/3)} ⊂ ℝ ∖ (𝒜<sub>*d*</sub> − 𝒩<sub>4</sub>).

*Proof.* (*y* − *S*) + *S* = *y*. □

Whether ℝ ∖ (𝒜<sub>0</sub> − 𝒩<sub>4</sub>) is exactly the union of those two sets, together with the attained-equality case, is **Open (U2)**. Its converse direction asks, for each *r* with all limit entropies > log(4/3), for a normal *S* with *S* + *r* ∈ 𝒜<sub>0</sub>. That is a pointwise realization problem for joinings.

### 3.2 The Taylor-subsum barrier

The most "arithmetic" property of *R* is its shape: a positive subsum of the logarithm series, with exactly the right head. The next theorem shows that this shape is insufficient. Any proof must use that the index set is **all** of *E*<sub>0</sub>, not merely a subset sharing the head.

**Theorem 3.2 (Taylor-subsum countermodels; scoped per R1-BC2W-Astra Findings 3 & 9).** Let *a*<sub>*n*</sub> = 1/(*n*2<sup>*n*</sup>) and *H* = ∑<sub>*n*≤40, *n*∈*E*<sub>0</sub></sub>*a*<sub>*n*</sub>. For every real *c* whose interval [*c* + *H*, *c* + *H* + *r*<sub>40</sub>] satisfies the linking condition below, and in particular for *c* = α<sub>2,3</sub>, there is *G* ⊂ *E*<sub>0</sub> ∩ (40, ∞) such that

```math
z=c+H+\sum_{n\in G}\frac{1}{n2^n}
```

has every base-4 digit after position *J* = 24 in {1,2,3}, and its digit string does not end in 3<sup>∞</sup>. For *c* = α<sub>2,3</sub>, *z* = ∑<sub>*n*∈{3<sup>*j*</sup>}∪*E*′</sub>1/(*n*2<sup>*n*</sup>) with *E*′ = (*E*<sub>0</sub> ∩ [1, 40]) ∪ *G*. At least two distinct such *G* exist, so some *E*′ ≠ *E*<sub>0</sub> works. *(Scope clarification: the unconditional proof here certifies the explicit head *n*<sub>0</sub> = 40, *J* = 24. Extending the same fixed-scale linking rule to arbitrary *n*<sub>0</sub> > 40 is **Conditional** on a uniform linking argument—for example, at *n*<sub>0</sub> = 79, where 80 ∈ *E*<sub>0</sub> and 81 = 3<sup>4</sup> ∉ *E*<sub>0</sub>, the first gap *a*<sub>80</sub> − *r*<sub>80</sub> exceeds one third of *r*<sub>79</sub>, defeating the naive scale rule 5·4<sup>−*J*</sup> ≤ *r*<sub>*n*<sub>0</sub></sub> without passing to a deeper source cylinder.)*

*Proof.*

1. *Cantor structure.* Enumerate *E*<sub>0</sub> ∩ (40, ∞) increasingly and put *r*<sub>*n*</sub> = ∑<sub>*m*>*n*, *m*∈*E*<sub>0</sub></sub>*a*<sub>*m*</sub>. Then *r*<sub>*n*</sub> < ∑<sub>*m*>*n*</sub>2<sup>−*m*</sup>/(*n*+1) < *a*<sub>*n*</sub>. So *C* = {∑<sub>*n*∈*G*</sub>*a*<sub>*n*</sub>} is a Cantor set whose stage-*n* gaps have length *g*<sub>*n*</sub> = *a*<sub>*n*</sub> − *r*<sub>*n*</sub>.
2. *Thickness of C.* By construction-order presentation, removing the stage-*n* gap of length *g*<sub>*n*</sub> leaves two bridges of length *r*<sub>*n*</sub>, giving Newhouse thickness τ(*C*) ≥ inf<sub>*n*>40, *n*∈*E*<sub>0</sub></sub> *r*<sub>*n*</sub>/*g*<sub>*n*</sub>. Now *r*<sub>*n*</sub>/*a*<sub>*n*</sub> ≥ 7/15, which is equivalent to *r*<sub>*n*</sub>/*g*<sub>*n*</sub> ≥ 7/8, for all *n* > 40 in *E*<sub>0</sub> (in fact strictly above 7/8, since min *r*<sub>*n*</sub>/*a*<sub>*n*</sub> ≈ 0.4820 > 7/15):
   - **Finite certificate (E)** for *n* ≤ 3000. The minimum certified ratio is 0.4820, at *n* = 80 = 3<sup>4</sup> − 1.
   - For *n* > 3000: if *n* + 1 ∈ *E*<sub>0</sub>, then *r*<sub>*n*</sub>/*a*<sub>*n*</sub> ≥ *n*/(2(*n*+1)) ≥ 7/15. If *n* + 1 = 3<sup>*k*</sup>, then *n* + 2, …, *n* + 10 ∈ *E*<sub>0</sub> and *r*<sub>*n*</sub>/*a*<sub>*n*</sub> ≥ (*n*/(*n*+10))(1/2 − 2<sup>−10</sup>) ≥ 7/15. Both inequalities are certified at *n* = 3000, and they increase in *n*.
3. *Thickness of the target.* Let *K*′ = {∑*c*<sub>*k*</sub>16<sup>−*k*</sup> : *c*<sub>*k*</sub> ∈ {5,6,7,9,10,11,13,14}}, whose base-4 digit pairs are {1,2,3}<sup>2</sup> ∖ {33}. Its elements have base-4 digits in {1,2,3} and never end in 3<sup>∞</sup>, so they are not 4-adic rationals and their greedy digits are these. τ(*K*′) = 8/7 exactly (Finite certificate). For comparison, τ(*K*<sub>123</sub>) = 2 but *K*<sub>123</sub> contains 4-adic rationals, and τ(*K*<sub>12</sub>) = 1/2 is too thin. So τ(*K*′)·τ(*C*) > (8/7)(7/8) = 1 (and also meets Astels's inclusive gap lemma at product ≥ 1).
4. *Linking.* Put *K*′<sub>*J*</sub> = 4<sup>−*J*</sup>(*N* + *K*′). The verifier certifies, with exact enclosures, that for *J* = 24 and *N* ∈ {195103586505162, 195103586505163} the hull 4<sup>−*J*</sup>(*N* + [1/3, 14/15]) lies strictly inside hull(*c* + *H* + *C*) = [α<sub>2,3</sub> + *H*, ln 2]. Its length (3/5)4<sup>−*J*</sup> exceeds every gap of *C*: the largest gap is < 0.1421·4<sup>−*J*</sup>. So neither set lies in a gap of the other.
5. *Gap lemma (External input, Newhouse / Astels).* Each of the two disjoint copies meets *c* + *H* + *C*. The intersection points have distinct *G*. At most one *G* equals *E*<sub>0</sub> ∩ (40, ∞), and if one did, `OB-12` would be false. □

**Scope.** This is a barrier, not a digit theorem. It shows that positivity, the subsum shape, the exact head through *n*<sub>0</sub> = 40, the lattice and recurrence data (Phase 50 Lemma 2.4), and the core do not exclude omission. Only the completeness *E* = *E*<sub>0</sub> distinguishes *R*. The argument never uses normality of the core. (Reviewed and repaired per [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md); note also that in §2.5 only circle subtraction—not the discontinuous integer carry—enters the entropy proof, in §3.4 C1 applies to windows wholly beyond an avoider's last zero and requires *L* ≥ 3 since 4<sup>*L*</sup> > 2·3<sup>*L*</sup>, and §4.1 quantifies head-and-scalar-tail information rather than excluding all head-tail correlations.)

### 3.3 Information rate: the sharp joint form of the budget

For a joint limit λ of (*S*, *R*) with *R*-marginal ρ, define the mutual-information rate

```math
i(\lambda)=h(\rho)+\log 4-h(\lambda)=\log 4-h_\lambda(S\mid R).
```

**Theorem 3.3.** Let *S* be base-4 normal.

- (a) If some joint limit λ of (*S*, *R*) has *i*(λ) < log(4/3), all four digits of *X* = *S* + *R* have positive upper frequency. If every λ does, all four have positive lower frequency.
- (b) The threshold is attained by an avoider. For a.e. *y* with i.i.d. uniform digits in {1,2,3}, the pair (*S*, *y*) is generic for Leb ⊗ κ<sub>{1,2,3}</sub> (Phase 50 Lemma 2.2 argument). *R*′ = *y* − *S* is normal, and *i*(λ) = log 4 + log 4 − (log 4 + log 3) = log(4/3). So the closed version of (a) is false.

*Proof.* (a) *i*(λ) < log(4/3) means *h*(*X* ∣ *R*) = *h*(*S* ∣ *R*) > log 3. The first equality holds because Φ is a conjugacy. Hence *h*(κ) > log 3, and the X-digit frequency cannot degenerate along that subsequence. (b) is a direct computation. □

Theorem 3.3 is elementary, and no depth is claimed for it. It sharpens the `BA-227` bypass clause "nontrivial joint distribution law" to a number: **the remainder must carry less than log(4/3) nats per base-4 digit of information about the normal core.** Since *i* ≤ *h*(ρ), Phase 50 Theorem A is the special case that ignores the core. Every zero-avoider carries at least log(4/3).

### 3.4 Window conditional entropy on cleared Stoneham windows

**Theorem 3.4 (criterion C1).** Let *x* = *s* + *r* be any reals, *L* ≥ 1, and *J* a nonempty finite set of starts. Let *p* be the empirical law of (*s*-word, *r*-word) of length *L* over *n* ∈ *J*. If

```math
H_p(\text{$s$-word}\mid\text{$r$-word})\ >\ \log\bigl(2\cdot 3^L\bigr),
```

then *x* has base-4 digit 0 at some position in ∪<sub>*n*∈*J*</sub>{*n*+1, …, *n*+*L*}.

*Proof.* The *s*-word is (*x*-word − *r*-word − β) mod 4<sup>*L*</sup> with β = [{4<sup>*L*</sup>*x*<sub>*n*</sub>} < {4<sup>*L*</sup>*r*<sub>*n*</sub>}] ∈ {0,1} (Phase 50 Theorem D(b)). So *H*(*s* ∣ *r*) ≤ *H*(*x*-word) + log 2, and a zero-free window gives *H*(*x*-word) ≤ *L* log 3. □

**Corollary 3.5 (Stoneham form).** Let *J*<sub>*m*</sub> be the full cleared window *n* ∈ [(3<sup>*m*</sup>+1)/2, (3<sup>*m*+1</sup>−1)/2 − *L*], with 3<sup>*m*</sup> − *L* starts. By Lemma W the *S*-words there are the words of σ<sub>*n*</sub> = {4<sup>*n*</sup>*a*<sub>*m*</sub>/3<sup>*m*</sup>}, where *a*<sub>*m*</sub> ≡ 2<sup>−3<sup>*m*</sup></sup>*A*<sub>*m*</sub> (mod 3<sup>*m*</sup>). Each value occurs at most 3⌈3<sup>*m*−1</sup>/4<sup>*L*</sup>⌉ times, so *H*<sub>*J*<sub>*m*</sub></sub>(*S*) = *L* log 4 − *o*(1). C1 then reads

```math
I_{J_m}(S;R)\ <\ H_{J_m}(S)-\log(2\cdot 3^L),\qquad\text{for }L=3:\ \ I_{J_m}(S;R)<\log\tfrac{64}{54}-o(1)\approx 0.170\ \text{nats}.
```

Consequently:

1. If this holds for infinitely many *m* (at *L* = 3), `OB-12` holds. This is **Open (U1)**.
2. If (α<sub>2,3</sub>, ln 2) is jointly normal, then for fixed *L* the window frequencies converge to the product law, because the window length is a fixed multiple of its starting index. So *I*<sub>*J*<sub>*m*</sub></sub> → 0 and C1 holds for all large *m*. This is consistent with Phase 50 Proposition 8.1 and the Astra repair A2-1: C1 is a fixed-length criterion.
3. *Fourier reading.* Up to the clearance error τ, the joint orbit (*S*<sub>*n*</sub>, *X*<sub>*n*</sub>) on *J*<sub>*m*</sub> is the ×4 orbit of the pair (*a*<sub>*m*</sub>/3<sup>*m*</sup>, ln 2). Its joint Fourier coefficients are window Weyl sums of the reals *k a*<sub>*m*</sub>/3<sup>*m*</sup> + *h* ln 2. C1 therefore asks that the base-4 orbit of ln 2 decorrelate, at resolution 4<sup>−3</sup>, from the 3-adic clock *n* mod 3<sup>*m*−1</sup> on infinitely many windows. It does not ask for ln 2 to be equidistributed.

**Finite certificate (D), L = 3, actual R and four avoiders.**

| *m* | window | *N*<sub>*J*</sub> | C1 for actual *R* | ⌊log<sub>2</sub> margin⌋ | ⌊log<sub>2</sub> e<sup>*N·I*</sup>⌋ | zeros of ln 2 in window |
|---|---|---|---|---|---|---|
| 5 | period / full | 81 / 240 | no / no | −399 / −893 | 411 / 933 | 15 / 57 |
| 6 | period / full | 243 / 726 | no / no | −897 / −1726 | 953 / 1897 | 53 / 176 |
| 7 | period / full | 729 / 2184 | no / no | −1716 / −2388 | 1893 / 2920 | 198 / 570 |
| 8 | period / full | 2187 / 6558 | no / no | −2373 / −1676 | 2908 / 3282 | 538 / 1616 |
| 9 | period / full | 6561 / 19680 | no / **yes** | −1668 / **1856** | 3275 / 2967 | 1628 / 5001 |
| 10 | period / full | 19683 / 59046 | **yes / yes** | **1800 / 11715** | 3024 / 2757 | 4866 / 14663 |

"Margin" is log<sub>2</sub> of the exact integer ratio ∏*n*<sub>*b*</sub><sup>*n*<sub>*b*</sub></sup> / ((2·3<sup>*L*</sup>)<sup>*N*</sup>∏*n*<sub>*ab*</sub><sup>*n*<sub>*ab*</sub></sup>). C1 holds exactly when it is positive.

- At *m* = 10 (full window), e<sup>*NI*</sup> ≈ 2<sup>2757</sup> gives *I* ≈ 0.032 nats. This matches the plug-in bias (63·63)/(2*N*) ≈ 0.034 nats of an independent pair. For *m* ≤ 8, that bias alone exceeds the threshold.
- Lemma W word identities were re-verified at 88,434 window starts.
- The avoiders *y* ∈ {2/5, 3/7, the *L* = 3 block code of Phase 50 Theorem C, i.i.d. {1,2,3}} fail C1 on all 12 windows, as Theorem 3.4 requires. At *m* = 10 the log<sub>2</sub> margins are −223,419, −198,197, −74,223 and −42,587.
- For *L* = 2 the criterion cannot hold (*H*(*S*) ≤ log 16 < log 18). *L* = 4 and *L* = 5 fail at *m* = 10 by sample bias.

All these numbers are finite measurements on finite windows. A window satisfying C1 visibly contains thousands of zeros anyway. The value of the table is comparative. Phase 50 Theorem D(c) asked for fewer than (4/3)<sup>*L*</sup>/2 distinct *R*-words, which is 2 or 3, against 903 observed. C1 is the first sufficient criterion in this decomposition family that the actual remainder is observed to meet, and it is met at the two largest scales computed, in the direction that the independence heuristic predicts for all larger *m*. This is a heuristic statement, not a claim.

### 3.5 Carry balance, several cores, several components

**Proposition 3.6 (collective carry balance is insufficient).** For the Phase 50 B(i) avoider *X* = *y*<sub>*J*</sub> (digits 1212… after *J*), the means of *S*<sub>*n*</sub>, *R*′<sub>*n*</sub> and *X*<sub>*n*</sub> all equal 1/2. So the mean collective carry is exactly mean(*R*′) = 1/2, the balanced value, and every statistic of the triple determined by the joint (*S*, *X*) law equals that of a two-line measure.

**Finite certificate (G).** For the 2/5 model, there are 4,533 carries among *n* < 9,000. The exact identity ∑*c*<sub>*n*</sub> = ∑*S*<sub>*n*</sub> + ∑*R*′<sub>*n*</sub> − ∑*X*<sub>*n*</sub> is checked to below 1/2.

**Proposition 3.7 (per-digit and synchronized cores).** Let *A*<sub>1</sub>, *A*<sub>2</sub>, … be countably many base-4 normal cores and *d* a digit. For a.e. *y* with i.i.d. uniform digits in *A* = {0..3} ∖ {*d*}:

1. *y* omits *d*.
2. For every *i*, (*A*<sub>*i*</sub>, *y*) is generic for Leb ⊗ κ<sub>*A*</sub>. Hence *R*′<sub>*i*</sub> = *y* − *A*<sub>*i*</sub> is normal and *i*(λ<sub>*i*</sub>) = log(4/3) exactly.
3. If *A*<sub>1</sub>, …, *A*<sub>*m*</sub> are jointly normal, then (*A*<sub>1</sub>, …, *A*<sub>*m*</sub>, *y*) is generic for Leb<sup>*m*</sup> ⊗ κ<sub>*A*</sub>.

So using a different core for each target digit, or requiring synchronized visits of several pairs (*A*<sub>*i*,*n*</sub>, *R*<sub>*i*,*n*</sub>) to sets of positive (law of the cores) ⊗ κ<sub>*A*</sub> measure, gains nothing. The only surviving per-core hypotheses are strict information bounds (Theorem 3.3).

*Proof.* This is the weighted strong-law argument of Phase 50 Lemma 2.2, with weights given by joint words of the cores, followed by a countable intersection. □

**Theorem 3.8 (multi-component splits X = A<sub>1</sub> + … + A<sub>m</sub> + R).** Suppose (*A*<sub>1</sub>, …, *A*<sub>*m*</sub>) is jointly normal.

- (a) *S* = ∑*A*<sub>*i*</sub> is normal. Every result above applies with this *S* and the same thresholds. The split into components lowers no threshold.
- (b) In the generic avoider of Proposition 3.7(3), *R*′ = *y* − ∑*A*<sub>*i*</sub> is jointly normal with (*A*<sub>*i*</sub>)<sub>*i*∈*I*</sub> for every proper subset *I* ⊊ [*m*], while *S* + *R*′ = *y* omits *d*.

*Proof.* (b) E e(∑*h*<sub>*i*</sub>*A*<sub>*i*</sub> + *kR*′) = E e(∑(*h*<sub>*i*</sub> − *k*)*A*<sub>*i*</sub>)·κ̂<sub>*A*</sub>(*k*) = [*h*<sub>1</sub> = … = *h*<sub>*m*</sub> = *k*]κ̂<sub>*A*</sub>(*k*). With *h*<sub>*j*</sub> = 0 for some *j* ∉ *I*, this forces *k* = 0. □

The conclusion lives entirely on the diagonal Fourier family (*k*, …, *k*; *k*), whose value is the Weyl coefficient of *X* itself. Joint normality of *R* with all but one component is therefore no closer to `OB-12` than nothing.

**Theorem 3.9 (multi-core collective remainder information).** Let *X* = *A*<sub>*i*</sub> + *R*<sub>*i*</sub> for *i* = 1, …, *m*, with (*A*<sub>1</sub>, …, *A*<sub>*m*</sub>) jointly base-4 normal.

- (a) Every joint limit satisfies ∑<sub>*i*</sub>*h*(ρ<sub>*i*</sub>) + *h*(κ) ≥ *m* log 4.
- (b) **Closed endpoint.** If ∑<sub>*i*</sub>Dim<sub>FS</sub>(*R*<sub>*i*</sub>; 4) ≤ *m* − log<sub>4</sub> 3, all four digits of *X* have positive lower frequency. In particular, Dim<sub>FS</sub>(*R*<sub>*i*</sub>; 4) ≤ 1 − (log<sub>4</sub> 3)/*m* for each *i* suffices, which is ≈ 0.604 for *m* = 2.
- (c) The sum threshold is sharp: take the Theorem C avoider for *A*<sub>1</sub>, with the other remainders arbitrary.

*Proof.* (a) The core tuple is a function of (*X*, *R*<sub>1</sub>, …, *R*<sub>*m*</sub>), by π-injectivity for each uniform ν<sub>*A*<sub>*i*</sub></sub>. Its entropy is *m* log 4, and subadditivity finishes. (b) Equality forces ν<sub>*X*</sub> to be Bernoulli and *h*(*X* ∨ *Z*) = *h*(*X*) + *h*(*Z*) with *Z* = (*R*<sub>1</sub>, …, *R*<sub>*m*</sub>). Lemma 2.3 makes *X* ⊥ *Z*. Lemma 2.2 then gives ρ<sub>*i*</sub> = Leb for every *i*, and so ∑*h*(ρ<sub>*i*</sub>) = *m* log 4, a contradiction. □

Inequality (a) is the "include *x*" variant of the `GF-217` entropy-rank framework, and no novelty is claimed for it. The closed endpoint and the sharpness are new here. Whether the balanced per-remainder threshold 1 − (log<sub>4</sub> 3)/*m* is sharp is **Open (U3)**. For ln 2 with cores α<sub>2,3</sub> and α<sub>2,5</sub>, both sub-sums of the Taylor series, the theorem is **Conditional** on their joint normality, which is not registered. It is also expected to be inapplicable: heuristically every *R*<sub>*i*</sub> has full entropy, so the hypothesis fails by log 3.

### 3.6 Test of every candidate against BA-227

| Candidate (structure of *R* or of (*S*, *R*)) | Holds for some avoider *R*′ = *y* − *S*? | Verdict |
|---|---|---|
| Marginal normality, exponents, transcendence, heads, lattices, gauge (Phase 50) | Yes (B(i), B(ii), Lemma 2.4) | Insufficient |
| **Positive Taylor subsum over a subset of *E*<sub>0</sub> with the exact head** | **Yes** (Theorem 3.2) | **Insufficient (new)** |
| Dim<sub>FS</sub>(*R*) ≤ log<sub>4</sub>(4/3) (closed) | No (Theorem 2.4) | Sufficient; sharp |
| dim<sub>FS</sub>(*R*) = log<sub>4</sub>(4/3), infimum not attained | Yes (Theorem 2.8(ii)) | Insufficient (new) |
| Partial remainder determinism *h*(*R* ∣ *S*) = 0, even with *R* normal | Yes (B(i), Theorem C) | Insufficient |
| Collective carry balance | Yes (Proposition 3.6) | Insufficient |
| Per-digit or synchronized choice of cores | Yes, simultaneously for all cores (Proposition 3.7) | Insufficient |
| Joint normality of *R* with every proper sub-family of jointly normal components | Yes (Theorem 3.8(b)) | Insufficient (new) |
| Information rate *i*(λ) ≤ log(4/3) (closed) | Yes, with equality (Theorem 3.3(b)) | Insufficient |
| Information rate *i*(λ) < log(4/3) | No | Sufficient; sharp |
| Window C1 at *L* = 3 on infinitely many cleared windows | No (Theorem 3.4) | Sufficient. Implied by joint normality. **Observed at *m* = 9, 10** (finite measurement) |
| ∑ Dim<sub>FS</sub>(*R*<sub>*i*</sub>) ≤ *m* − log<sub>4</sub> 3 for jointly normal cores | No (Theorem 3.9) | Sufficient; sum-sharp; Conditional for actual cores |

## 4. Tracks C4–C5: growing heads and other logarithms

### 4.1 The depth barrier

Write *n* = *q*·3<sup>*k*</sup> with 3 ∤ *q*. Then ln 2 = ∑<sub>3∤*q*</sub>*U*<sub>*q*</sub>/*q* with *U*<sub>*q*</sub> = ∑<sub>*k*≥0</sub>3<sup>−*k*</sup>2<sup>−*q*3<sup>*k*</sup></sup>. Note *U*<sub>1</sub> = 1/2 + α<sub>2,3</sub>. The full head is *F*<sub>*S*</sub> = ∑<sub>*q*≤*S*, 3∤*q*</sub>*U*<sub>*q*</sub>/*q* (`GF-285`), and the tail is *T*<sub>*S*</sub> = ln 2 − *F*<sub>*S*</sub>. Let *q*\* ≤ *S* + 2 be the least integer > *S* that is prime to 3.

**Proposition 4.1 (exact depth).** For every *S* ≥ 1:

1. 1/(*q*\*2<sup>*q*\*</sup>) ≤ *T*<sub>*S*</sub> ≤ 1/((*S*+1)2<sup>*S*</sup>).
2. The first *a*(*S*) base-4 digits of *F*<sub>*S*</sub> and ln 2 agree, with *a*(*S*) ≤ *a*<sub>0</sub>(*S*) := ⌈(*S* + 2 + bitlen(*S*+2))/2⌉.
3. The interval [*F*<sub>*S*</sub> + 1/(*q*\*2<sup>*q*\*</sup>), *F*<sub>*S*</sub> + 1/((*S*+1)2<sup>*S*</sup>)], which encodes the heads together with both tail bounds, contains a full base-4 cylinder of depth *a*<sub>1</sub>(*S*) = ⌈(*S* + 2 + log<sub>2</sub>(*S*+1))/2⌉. So it contains reals with arbitrary digits beyond *a*<sub>1</sub>(*S*), for example reals avoiding any prescribed digit.

*Proof.* (1) *T*<sub>*S*</sub> is a sub-sum of ∑<sub>*n*>*S*</sub>1/(*n*2<sup>*n*</sup>) < 1/((*S*+1)2<sup>*S*</sup>) and contains the term *n* = *q*\*. (2) 4<sup>*a*<sub>0</sub>+1</sup>*T*<sub>*S*</sub> ≥ 4. (3) The interval has length ≥ 2<sup>−*S*−1</sup>/(*S*+1). □

**Finite certificate (F).** Both tail bounds hold for 1 ≤ *S* ≤ 200. The pairs *a*(*S*) ≤ *a*<sub>0</sub>(*S*) are: 5 ≤ 8 (*S* = 10), 12 ≤ 14, 22 ≤ 24, 43 ≤ 45, 63 ≤ 65, 83 ≤ 85, 103 ≤ 105 (*S* = 200).

**Corollary 4.2.** In the `GF-285` range *S* ≤ *c*<sub>*b*</sub> log *N* (log log *N*)<sup>2</sup>/log log log *N*, the heads and tail sizes determine only *O*(log *N* (log log *N*)<sup>2</sup>) leading digits of ln 2, a vanishing fraction of the first *N*. A digit conclusion about any position *n* ≤ *N* obtained from heads alone needs *S* ≥ 2*n* − log<sub>2</sub>*n* − *O*(1). That is the full diagonal *S* ≍ *N* that `GF-285` lists as Open, and `BA-137` caps stride differencing at *m* ≤ log<sub>2</sub> log *N* + *O*(1) steps.

### 4.2 The three weaker conclusions requested

- **Sparse observation schedules.** Locality in Proposition 4.1 is pointwise. Each observed position *n* needs its own head with *S* ≥ 2*n* − *O*(log *n*), so sparsity removes nothing. A schedule only lowers the number of positions, not the head size each one requires.
- **Conditional means of truncated ray heads.** Any statistic of digit *d* of *X* conditioned on the digit window of *F*<sub>*S*</sub> at positions > *a*<sub>1</sub>(*S*) is a joint statistic of (*F*<sub>*S*</sub>, *T*<sub>*S*</sub>). For fixed *S*, *X* ↦ *T*<sub>*S*</sub> is a translation by a fixed number, so Proposition 3.1 applies with core *F*<sub>*S*</sub>. *F*<sub>*S*</sub> is normal for fixed *S* (`GF-285`(2) with *S* constant, plus base 2 → 4). The avoiders of Proposition 3.7 then defeat every conditional-mean hypothesis except a strict information bound.
- **Digit-interval bounds** (lower frequency of the interval [0, 1/4), or *D*<sup>+</sup> < 1). These concern the orbit of *X*, which growing-head theorems touch only below *a*<sub>1</sub>(*S*). For fixed *S* they are statements about *F*<sub>*S*</sub>. Such statements are true, *F*<sub>*S*</sub> being normal, but they are **fixed-head statements and not properties of ln 2**.

**Verdict.** No weaker digit-specific conclusion about the infinite sum follows from `GF-283`–`GF-286` with `GF-397`, for any of the three relaxations.

### 4.3 Ray packets and the dimension discontinuity

**Proposition 4.3.**

1. Dim<sub>FS</sub> is invariant under *z* ↦ 4<sup>*a*</sup>*z* + *integer*, so the size \|*T*<sub>*S*</sub>\| → 0 of tails carries no dimension information.
2. `GF-286`(2a) gives countably many four-ray packet groups with sup<sub>*K*</sub>Dim<sub>FS</sub>(partial sums) < 2ε whose infinite sum is normal (Dim<sub>FS</sub> = 1). So Dim<sub>FS</sub>(*R*) ≤ log<sub>4</sub>(4/3) cannot be obtained by approximating *R* with finite unions of low-dimension packets, even if the native seeds could be covered, which `GF-286` lists as Open.
3. With a nonnormal core, such as the fixed reset packets of `GF-397`, Theorem A becomes *h*(ρ) + *h*(κ) ≥ *h*(γ), where γ is the core's limit measure, and the threshold falls to *h*(ρ) < *h*(γ) − log 3. That is vacuous when *h*(γ) ≤ log 3.

*Proof.* (1) Scaling and shifting reindex windows. (2) Inherited. (3) In the proof of Theorem A, replace *h*(Leb) by *h*(γ). □

**Proposition 4.4 (heads as cores).** For each fixed *S*, ln 2 = *F*<sub>*S*</sub> + *T*<sub>*S*</sub> is a normal-core decomposition, so §§2–3 apply to every *S*. If the head differences *F*<sub>*S*′</sub> − *F*<sub>*S*</sub> are normal, Phase 50 Corollary A.5 shows that at most one *S* has sup *h*(*T*<sub>*S*</sub>) < log 2, and Theorem 3.9 applies to jointly normal heads. Both statements are **Conditional**: `GF-258` shows that rational combinations of normal rays can be nonnormal, so normality of head differences is not automatic.

**Theorem 4.5 (core-uniform window criterion).** Let *C* be any core, *X* = *C* + *T*, and *J* a window with *N*<sub>*J*</sub> starts on which the *L*-word law of *C* has maximum multiplicity ≤ (1+δ)*N*<sub>*J*</sub>4<sup>−*L*</sup>. If *X* has no zero in *J* + [1, *L*], then *I*<sub>*J*</sub>(*C*; *T*) ≥ *L* log(4/3) − log 2 − log(1+δ).

*Proof.* Theorem 3.4 combined with *H*<sub>*J*</sub>(*C*) ≥ *L* log 4 − log(1+δ). □

With *C* = *F*<sub>*S*(*N*)</sub>, this would supply windows at every scale [*N*/2, *N*] rather than only on cleared Stoneham windows. It needs base-4 window uniformity of growing heads, while `GF-285` is a binary prefix-discrepancy statement. So this application is **Conditional (U5)**. Its hypothesis is still a joint information bound for (*F*<sub>*S*</sub>, *T*<sub>*S*</sub>), as `BA-227` predicts.

### 4.4 Other logarithms

Each related logarithm has a native Stoneham-type normal core inside its own series. Let *b* = 2*m*+1 and let *p* be an odd prime with *p* ∤ *b*.

| Constant | Native series | Core (sub-sum) | Base | Threshold log<sub>*b*</sub>(*b*/(*b*−1)) |
|---|---|---|---|---|
| ln 2 | ∑ 1/(*n*2<sup>*n*</sup>) | α<sub>2,3</sub> (kernel-verified binary normal) | 4 | 0.2075 |
| ln 3 | ∑<sub>*k*≥0</sub> 1/((2*k*+1)4<sup>*k*</sup>) | 1 + 2α<sub>2,3</sub> (the terms with 2*k*+1 = 3<sup>*j*</sup>) | 4 | 0.2075 |
| ln 2, ternary | 2∑ 1/((2*k*+1)3<sup>2*k*+1</sup>) | 2/3 + 2α<sub>3,5</sub> (`GF-356`, normal in radix 3) | 3 | 0.3691 |
| ln(1 + 1/*m*) | 2∑ 1/((2*k*+1)*b*<sup>2*k*+1</sup>) | 2/*b* + 2α<sub>*b*,*p*</sub> (Stoneham / Bailey–Crandall, External input) | *b* | log<sub>*b*</sub>(*b*/(*b*−1)) |

The ln 3 core comes from 2*k*+1 = 3<sup>*j*</sup>, which gives terms 1/(3<sup>*j*</sup>4<sup>(3<sup>*j*</sup>−1)/2</sup>) = 2/(3<sup>*j*</sup>2<sup>3<sup>*j*</sup></sup>), and from the *j* = 0 term 1. Theorems 2.4, 2.8, 3.3, 3.4 and 3.9 and Propositions 3.6–3.7 transfer verbatim with *b* ≥ 3 (Lemma 2.2 covers every *b* ≥ 3). Proposition 4.1 transfers with the native tail bounds.

**The Taylor-subsum barrier is specific to binary ln 2.**

- *Ratio of the binary series.* For binary ln 2, *r*<sub>*n*</sub>/*g*<sub>*n*</sub> → ∞ off the skipped indices, so the subsum set is very thick.
- *ln 3 in base 4.* *r*<sub>*k*</sub>/*a*<sub>*k*</sub> < 1/3, so τ(*C*) < 1/2. Since τ(*K*<sub>123</sub>) = 2, the product is below 1 and the gap lemma does not apply. Whether a finer intersection argument works is **Open (U4)**.
- *Ternary ln 2.* The subsum set has dimension ≤ log 2/log 9 ≈ 0.315 and 𝒜<sub>*d*</sub> has dimension log<sub>3</sub> 2 ≈ 0.631, which sum to 0.946 < 1. Hence the set of core shifts *c* for which some *c* + ∑<sub>*E*</sub>2/((2*k*+1)3<sup>2*k*+1</sup>) meets 𝒜<sub>*d*</sub> has Hausdorff dimension ≤ 0.946 and is Lebesgue-null (Paper proof, using the standard bound dim<sub>H</sub>(*A* × *C*) ≤ dim<sub>H</sub>*A* + upper-box-dim *C* as External input). So for ternary ln 2 the subsum shape plus a *generic* core is not neutralized. Whether the actual core 2/3 + 2α<sub>3,5</sub> avoids the exceptional null set is **Open (U4)**.

None of this yields a digit theorem for the infinite sums.

**Fixed heads versus infinite sums.** These are fixed-head or fixed-family statements and must not be read as properties of ln 2: the normality of *F*<sub>*S*</sub>, of each ray *U*<sub>*q*</sub>, of α<sub>2,3</sub> and its relatives; every `GF-285` discrepancy rate; the nonnormality of `GF-397` packets; and every `GF-286` packet law. The only statements in this note about the infinite expansions are the implications of §§2–3 (hypothesis ⇒ digits), the barriers, and the depth bounds of Proposition 4.1.

## 5. Frontier

- **(U1)** For infinitely many *m*, *I*<sub>*J*<sub>*m*</sub></sub>(α<sub>2,3</sub>; *R*) < log(64/54) − *o*(1) at *L* = 3. This would give `OB-12`. It is implied by joint normality, observed at *m* = 9 and 10, and Open.
- **(U2)** Characterize ℝ ∖ (𝒜<sub>0</sub> − 𝒩<sub>4</sub>), the remainders that work for every normal core.
- **(U3)** Sharpness of the balanced multi-core threshold 1 − (log<sub>4</sub> 3)/*m*.
- **(U4)** The Taylor-subsum barrier for ln 3, and the rigidity question for ternary ln 2.
- **(U5)** Base-4 window uniformity of growing heads, a base-4 analogue of `GF-285`.
- **(U6)** The closed endpoint for avoided words, which needs Fourier nonvanishing and the K-property for Parry measures of word-avoiding shifts.

The first unresolved inequality for `OB-12` itself is unchanged from Phase 50 §8, the Taylor residue criterion. Each sufficient criterion here is a joint statement about (α<sub>2,3</sub>, ln 2), in line with `BA-227`.

**Suggested registry text (suggestions only; this lane edits no registry, atlas or benchmark file).**

- *GF candidate:* "Closed log(*b*/(*b*−1)) endpoint for normal-plus-remainder decompositions; lower-dimension endpoint omission; window conditional-entropy criterion; multi-core collective information." This covers Theorems 2.4, 2.8, 3.3, 3.4 and 3.9 and Corollaries 2.6, 2.7 and 3.5.
- *BA candidates:*
  - "Taylor-subsum thickness barrier": positive subsums of ∑1/(*n*2<sup>*n*</sup>) over subsets of *E*<sub>0</sub> with the exact head can omit base-4 digit 0 (Theorem 3.2).
  - "Growing-head depth barrier": heads with *S* seeds and both tail bounds leave every base-4 digit beyond ⌈(*S* + 2 + log<sub>2</sub>(*S*+1))/2⌉ free (Proposition 4.1 and §4.2).
  - "Proper-subfamily joint normality is insufficient" (Theorem 3.8).

**Lean targets, easiest first.**

1. Theorem 3.4, a counting statement given Phase 50 D(b).
2. Proposition 4.1(1)–(2).
3. The cyclotomic inequality of Lemma 2.2 for fixed *b*.
4. The finite thickness inequalities of Theorem 3.2(2)–(3).

Theorems 2.4 and 3.9 need Kolmogorov–Sinai entropy, Pinsker theory and Furstenberg disjointness, none of which is in the codebase.

## 6. Relation to Sol's C1–C2 lane

This lane does not use the numerator or Fourier machinery of `W1-C1`. The only contact is the Fourier reading of C1 (Corollary 3.5(3)), which concerns Weyl sums of *k a*<sub>*m*</sub>/3<sup>*m*</sup> + *h* ln 2 on Stoneham windows. Those sums are not the rational-phase sums of `GF-463`(1).

## 7. Replay receipts

`python -B scripts/phase51_c2_log2_remainder_heads_opus.py` and `python -B -O scripts/phase51_c2_log2_remainder_heads_opus.py` both exit 0 in about 10 s on the Windows host (Python 3.13.13). Each prints 48 lines ending `ALL CHECKS PASSED: 210935 checks`, and `cmp` reports the two outputs byte-identical.

- Stdout SHA-256 (CRLF, 4,449 bytes): `0242c0b0bde9a5d415707cd35c0073ed2e5935a38840e1d3dd602ca33711ac6d`.
- Script SHA-256: `286dfeea36743568d99a41002cda4fd0ae929c3e20ed63f3b602303191a1fb05`.

The verifier contains:

- **(A)** 177,296-bit enclosures and 88,600 certified base-4 digits each of ln 2, *S* and *R*. Prefixes match Phase 50. The digitwise carry identity holds at every position.
- **(B)** 448 cyclotomic remainders.
- **(C)** The *p*\* bracket and the Phase 50 19/20 inequality.
- **(D)** Lemma W at 88,434 starts, criterion C1 on 12 windows for the actual *R* and four avoiders, and an *L*-sweep.
- **(E)** *r*<sub>*n*</sub>/*a*<sub>*n*</sub> ≥ 7/15 for 40 < *n* ≤ 3000 plus the analytic tail inequalities, exact thicknesses 8/7, 2 and 1/2, and the linking certificate.
- **(F)** Tail bounds and agreement depths for *S* ≤ 200.
- **(G)** Carry balance of the 2/5 avoider.
- **(H)** The mixed-*L* avoider replay.
- **(I)** An AST self-audit: zero `assert`, zero float literals, zero `float()`, no `math`/`decimal`/`random`/`time` imports, and exactly two true divisions, both on `Fraction`s.

All digit counts are finite measurements only. This lane ran no Lean build and did not use Hail. Cross-model review, if performed, is not independent human peer review.
