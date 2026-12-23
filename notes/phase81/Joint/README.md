# Joint digit tails and a ternary Stoneham test

[Dispatch D](../../../docs/phase81-dispatch.md#d--joint-digit-tails-and-the-ternary-stoneham-problem) · [Joint-tail question](../../../docs/representation-geometry.md#joint-tails) · [Finite replay](check.py)

**D1 · Paper proof.** The equivalence holds. For fixed base, dimension and resolution, the proportion of failures in *any* interval of *M* consecutive multipliers is O((log *M*)<sup>−1/d</sup>), uniformly in the independent tuple. Exactly *d* summands can be necessary, even with algebraic independence.

**D2 · Paper proof of a reduction. Open for the required estimate.** The real part of mode 1 gives two separate finite inequalities, one for each pair family. A gap from the relevant endpoint in at least one section of every bounded run of complete sections is necessary and sufficient for positive lower density. Shifting the start within the same dyadic cycle can destroy cancellation on a half-length prefix. No benchmark or [EOP-01](../../../docs/benchmarks/open-problems.toml) status changes.

## D1. What independent tail choices give

Fix integers *b* ≥ 2 and *d* ≥ 1. Give the circle T = ℝ/ℤ its nearest-integer metric and Tᵈ the maximum metric. For *X* ∈ ℝᵈ let *K* consist of all subsequential limits of *bⁿX* modulo one as *n* → ∞. Let *Sᵣ* be the set of all sums in Tᵈ of *r* points of *K*, with repetitions allowed. A set is ε-dense if every point lies at distance strictly less than ε from it.

**Theorem (Paper proof).** The following are equivalent.

1. The numbers 1, *X*₁, …, *X*<sub>*d*</sub> are ℚ-linearly independent.
2. Every nonzero *h* ∈ ℤᵈ has infinite image *h*·*K* in T.
3. For every ε > 0, the positive integers *m* for which *mS*<sub>*d*</sub> is ε-dense have natural density one.

The multiplier is shared by all summands. Their tail indices may be chosen separately, arbitrarily late, by continuity and the strict inequalities. The resolution is fixed before the multiplier limit. There is no conclusion of simultaneous coverage at every resolution by one integer.

### Two coordinates and the common obstruction

For *d* = 2 take any nonempty finite list of nonzero test frequencies. Under (2), pick points of *K* distinct in one projection. Thin this sequence for each of the other tests until each projection is constant or injective. Either some fiber is infinite or one can pick infinitely many distinct values. The original projection remains injective. Two linearly independent constant rows would confine the sequence to a finite fiber of a nonsingular integer matrix. Its adjugate puts all differences in the kernel of multiplication by its nonzero determinant. Thus the remaining constant tests lie on one rational line. Start afresh in *K* with one of them injective. After thinning, none on that line can be constant, since a nonzero multiple of the chosen projection would then be constant and have only finitely many preimages per value. The two samples below suffice, even when frequencies are proportional and torsion occurs.

In every dimension, a dependence clears to *h*·*X* ∈ ℤ for a nonzero integer row *h*, possibly nonprimitive. All tails, all sums and all integer dilations lie in its kernel. A point with projection 1/2 has distance at least 1/(2‖*h*‖₁) from that kernel. This one resolution fails for every *m*. For instance, for (*x*, *x* + 1/3) the row (−3,3) works even when the primitive difference cycles through different residues. This proves (3) ⇒ (1) and explains why retaining the denominator matters.

For (1) ⇒ (2), projection of the limit set equals the limit set of the projection by compactness. A finite scalar limit set *P* satisfies *bP* = *P* by taking successors and subsequences of predecessors. Hence it consists of periodic, rational points. The distance of the orbit to *P* tends to zero. Eventually the nearest point is unique and its successor is the next nearest point, since the error multiplied by *b* is smaller than half the minimal spacing and smaller than 1/2 (use spacing 1 for a singleton). Thus the distance multiplies exactly by *b* at every late step and must be zero. This would give *h*·*X* rational. In particular *K* can be finite exactly for a rational tuple.

### Thinning, Fourier means and the mesh

Assume (2). The qualitative argument works for any set with these infinite projections. Write *e*(*t*) = exp(2πi*t*). Choose a finite ε/3-net and at each center a continuous nonnegative tent supported in the closed ball of radius ε/3 with positive Haar integral. Approximate each uniformly by a real trigonometric polynomial within one quarter of that integral. For example, convolve with products of the kernels

~~~math
J_L(t)=\frac1L\left|\sum_{j=0}^{L-1}e(jt)\right|^2 .
~~~

Each factor has integral one by orthogonality and tends uniformly to zero off every neighborhood of 0 by the geometric sum. Uniform continuity gives the approximation. Fix the union *F* of the nonzero frequencies and choose τ > 0 so that τ times each polynomial's sum of absolute nonconstant coefficients is less than one quarter of the corresponding tent integral. Every probability measure whose Fourier coefficients on *F* have modulus ≤ τ integrates all tents positively, by the two approximation errors and the frequency bound. Its support is ε-dense. Empty *F* is immediate.

Starting with *H* = *F*, choose *h* ∈ *H* and thin as in dimension two. Replace *H* by the constant rows of this sequence. Their rational span omits *h*. Otherwise for some integer *q* > 0, *qh* is an integral combination of constant rows, impossible since multiplication by *q* on T has fibers of size *q*. Thus the rank falls strictly, and at most *d* sequences cover every test by injectivity on at least one sequence. Pad with point masses from *K* if necessary.

Use the uniform law on the first *n* points of each sequence, dilate by the **same** *m*, then convolve. Call the result μₘ. Its support lies in *mS*<sub>*d*</sub>. At *h*, its Fourier coefficient is a product of averages of modulus ≤ 1. Keep only the factor with distinct projected points *t*₁,…,*tₙ*. For any *M* consecutive integers *I* and minimum circle separation Δ > 0 when *n* ≥ 2,

~~~math
\frac1M\sum_{m\in I}|\widehat\mu_m(h)|^2
\le \frac1M\sum_{m\in I}\left|\frac1n\sum_{j=1}^n e(mt_j)\right|^2
\le \frac1n+\frac1{2M\Delta}.
~~~

The diagonal gives 1/*n*. Each off-diagonal geometric mean is bounded by 1/(2*M*‖*tᵢ*−*tⱼ*‖), including nonzero torsion differences. No averaging of a product as if the factors were independent is used. For fixed samples take the limsup as *M* grows, uniformly over interval starts. By a union bound the bad proportion has limsup ≤ |*F*|/(*n*τ²). Now send *n* to infinity. This proves (2) ⇒ (3), even with upper Banach density zero for the failures. A finite subgroup alone fails (2), since its exponent kills it. Even on distinct points of order dividing 6 the frequency 2 can have collisions. Injectivity is checked after projection.

### Uniform finite bound for tail limit sets

**Paper proof.** Here we use forward invariance of *K*. Every infinite projection *P* = *h*·*K* meets at least *k*+1 half-open base-*b* cells of length *b*<sup>−k</sup>. Indeed the greedy prefix counts start at 1 for length zero and increase strictly. Equality at two successive lengths would give a unique next digit for each realized prefix. Forward invariance allows the rule to be reapplied after shifting, leaving finitely many sequences. Greedily keeping a cell and deleting its two cyclic neighbors gives at least (*k*+1)/3 points separated by *b*<sup>−k</sup>.

Keep the same *F*, τ. Put *k* = ⌊(log<sub>*b*</sub> *M*)/3⌋ and δ = *M*<sup>−1/2</sup>. Here are details to avoid relying on uniform separation in infinite thinning. For each *h* ∈ *F* and independent subset *G* ⊆ *F* spanning it over ℚ, fix a relation

~~~math
q h=\sum_{g\in G} a_g g,\qquad q\ge1,\quad a_g\in\mathbb Z .
~~~

Take *B* ≥ 1 at least all such *q* and all sums of |*a*<sub>*g*</sub>|. For sufficiently large *M*, 2*B*δ < *b*<sup>−k</sup>. Choose an integer *n* ≥ 2 of order *k*<sup>1/d</sup> small enough that

~~~math
(k+1)/3 > B (|F| n)^d.
~~~

At each stage take a remaining set *H* of rank *s* ≥ 1, select *h* ∈ *H*, and start with lifts of the separated points just obtained for *h*. Initially *G* is empty. Maintain a pool in which each row of *G* varies within a fixed circle ball of radius δ. Seek *n* points simultaneously δ-separated in **every** row of *H* outside span(*G*).

* If a greedy maximal selection has fewer than *n* points, the pool is covered by at most |*F*|*n* slabs. Each slab fixes one outside projection within δ of a selected value. Keep a largest slab and adjoin its row to *G*. This increases rank by one.
* If *h* is now spanned, the relation confines *qh* on the pool to a ball of radius *B*δ. Its inverse image for *h* lies in *q* arcs each of length ≤ 2*B*δ, hence contains at most *B* pool points in total. But even after *s* selections of slabs the pool has size at least (*k*+1)/(3(|*F*|*n*)<sup>*s*</sup>) > *B*. This includes the last possible selection. Thus *h* never becomes spanned.
* Success therefore occurs with rank(*G*) < *s*. Keep the sample and continue with *H* ∩ span(*G*), starting a new pool from *K*. At most *d* samples suffice.

The mean-square bound with Δ ≥ δ gives exceptional fraction at most

~~~math
\frac{|F|}{\tau^2}\left(\frac1n+\frac1{2\sqrt M}\right).
~~~

This proves the stated rate. The pool argument applies also to a finite observed set if each required projection has the stated packing. Such finite evidence does not prove independence. For instance if an ε-dense observed sum uses shifts through *T* and multiplier *m*, every nonzero integer row *h* satisfies

~~~math
m d b^T\|h\cdot X\|+\varepsilon\|h\|_1\ge 1/2
~~~

by testing the point with projection 1/2. This excludes small residuals for bounded rows at an observed horizon. There is no uniform horizon to see coverage from independence alone. Independent tuples can start with arbitrarily many zero digits, by rational scaling, delaying even the first spread for any bounded set of multipliers.

### Sharpness and scope

[GF-560](../../../docs/results.md#gf-560) is **Kernel-verified** for recurrent **columns**. The [construction inside sparse_sharp](../../../NormalityChecker/Phase65JointDigits.lean#L1708) uses ones only at positions 2<sup>*dk*+*j*+1</sup> for coordinate 0 ≤ *j* < *d* and selected *k* ≥ 0. The algebraically independent choice uses infinitely many positions per coordinate. To see existence directly, each coordinate has uncountably many choices by the distinct greedy strings, and one can avoid the countable algebraic closure of the field generated by the preceding choices.

For this construction the following description is a **Paper proof**. Consecutive occupied positions have gaps tending to infinity. Along any sequence of shifts, pass to a subsequence where the distance to the next occupied digit tends to infinity or is a fixed positive integer *l* with fixed coordinate *j*. All later contributions vanish in the limit by the geometric tail bound. Each case occurs, giving exactly

~~~math
K=\{0\}\cup\{b^{-l}e_j:l\ge1,\ 0\le j<d\}.
~~~

Thus the *d*+1 columns correspond to a countably infinite disconnected limit set. The original finite-time tails can have every coordinate nonzero. Every sum of fewer than *d* limit points misses at least one coordinate, even after dilation, so the all-halves target stays at distance 1/2. Even *S*<sub>*d*</sub> is countable and compact, hence no fixed dilation of it is dense at all resolutions. Fixed offsets of one common time give images of *K* by diagonal powers of *b*, still supported on the axes. Summing several fixed time translates of the same tail likewise preserves the axis of that tail.

For (*x*, …, *xᵈ*) the exact hypothesis is absence of a nonzero rational polynomial of degree ≤ *d* vanishing at *x*. This holds for transcendental *x* or algebraic degree greater than *d*. For distinct nonconstant monomials in a tuple, require linear independence of their values together with 1. Algebraic independence of the inputs suffices, and testing every such finite list characterizes it by collecting monomials. No unproved independence of named constants is assumed.

**Open here.** This argument gives no matching lower bound on the exceptional fraction. A next test in dimension two is to seek a simultaneous separated sample of size proportional to *k* by improving the slab selection step.

### Comparison with primary statements

**External input for comparison only.** The proofs above do not require these theorems.

* [Alon and Peres, Uniform dilations, GAFA 2 (1992), Corollary 4.2, p. 14](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Uniform%20dilations.pdf#page=14) bounds upper Banach density of large discrepancy for sufficiently large samples of distinct circle points. Taking fixed exponents 0 < δ < γ < 1/2 and growing the sample gives the one-dimensional fixed-resolution result for infinite sets. Their ε measures interval length. [Corollary 7.2 and the following remark, pp. 26–27](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Uniform%20dilations.pdf#page=26) treat an irrational scalar and integer base greater than one, with density one for recurrence of every digit in the remark. Separate marginal density does not give joint coverage.
* [Kelly and Lê, arXiv:1210.2083v1, Theorems 1–3, pp. 2–4](https://arxiv.org/pdf/1210.2083v1#page=2) allow a general homomorphism in Theorem 1. For *A*(*x*) = *xI*<sub>*d*</sub>, the nonconstant columns are ℚ-independent and the zero constant term satisfies Theorem 2(2b). For infinite input its guarantee is existence of a multiplier at each resolution in a translate of a possibly proper positive-dimensional subtorus. Theorem 3 bounds a finite cardinality threshold for that translated-subtorus problem. On the product input, the matrix *x*[*I*<sub>*d*</sub> … *I*<sub>*d*</sub>] has repeated columns for *d* > 1 and fails (2a). [Proposition 3, pp. 8–9](https://arxiv.org/pdf/1210.2083v1#page=8) for full row rank of the nonconstant part and failure at every integer finds infinitely many points in a hyperplane. An infinite fiber is compatible with (2), as the axes illustrate. These statements leave the shared scalar, full-torus and exceptional-count steps to the argument above. No priority claim is intended.

## D2. Mode 1 on the prescribed ternary orbit

Write α = Σ<sub>*j*≥1</sub> 1/(3ʲ 2<sup>3ʲ</sup>), *xₙ* = {3ⁿα}. Use greedy digits and count the pair at positions *n*+1 and *n*+2 for **every** 0 ≤ *n* < *N*, including the final lookahead digit. The outer defect *D*₊ counts pairs outside {00,22}. The middle defect *D*₋ counts pairs outside {11}. We study the signed real part of **one** frequency, *h* = 1.

[ST-10](../../../docs/results.md#st-10) gives shift separation and complexity. [GF-416](../../../docs/results.md#gf-416) gives superlogarithmic counts for both families with the Subspace Theorem as external input. [GF-417](../../../docs/results.md#gf-417) keeps the signed suffix in word transfer. The [Phase 45 first-harmonic criterion, Corollary 1.5](../../phase45/w1-o1-open-problems-sol.md#1-o4--the-ternary-orbit-of-the-binary-stoneham-constant) already treats the modulus of the first harmonic and strict upper discrepancy, with ceiling cuts. [GF-364, Corollary 4](../../phase45/w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number) gives the pair criterion. The following finite comparison separates the signs, works on individual intervals and gives a bounded-gap section test. It uses no separation theorem.

### A finite conversion with an endpoint term

**Paper proof.** For σ = +1 or −1 set *cₙ* = σ cos(2π*xₙ*), *Vₙ* = 1−*cₙ*. Let *D* count the corresponding defects in [*u*,*v*) and *W* sum *Vₙ* there. Then

~~~math
D/20\le W,\qquad
5W\le (5+3\sqrt3)D+V_v-V_u.
~~~

Indeed *V* is one minus the cosine of 2π times the distance to 0 or 1/2 respectively. On allowed pairs this distance is ≤ 1/9 or ≤ 1/18. On defects it is ≥ 1/9 or ≥ 1/18. These weak inequalities include both half-open cylinder endpoints. We have cos(2π/9) > 3/4 and cos(π/9) < 19/20 by monotonicity of 4*t*³−3*t* on [1/2,1] and comparison with −1/2 and 1/2 respectively. This proves the lower estimate. For the other direction, tripling fixes both centers modulo one. Thus

~~~math
V_{n+1}=V_n(1+2c_n)^2,\qquad
6V_n-V_{n+1}=5-9c_n+4c_n^3 .
~~~

On allowed pairs the first identity gives *Vₙ₊₁* ≥ 6*Vₙ*. The cubic on [−1,1] has maximum 5+3√3 at −√3/2, by differentiation and checking both endpoints. Sum the resulting pointwise bound and telescope. This argument also applies to any real input, without irrationality. A bound on the **unsigned magnitude** of mode 1 away from the maximal length suffices for both signs, but each family requires only its own one-sided real estimate.

### Exact starts, cuts and transfer

Let *tₖ* = 3ᵏ, *Qₖ* = 2<sup>*tₖ*</sup>, *dₖ* = 3ᵏ*Qₖ*, *Pₖ* = *Aₖ*/*dₖ* be the partial sum through *k*. Then *A*₁ = 1 and *Aₖ₊₁* = 1 + 3*Qₖ*²*Aₖ*. Put *rₖ* = ⌊log₃ *dₖ*⌋, *Lₖ* = *rₖ₊₁*−*rₖ* and define

~~~math
R_k=3^{r_k-k} A_k\bmod Q_k,\qquad
C_k(j)=\sum_{i=0}^{j-1}\cos(2\pi 3^i R_k/Q_k)
\quad(0\le j\le L_k).
~~~

For each *N*, use *jₖ* = min(*Lₖ*,max(0,*N*−*rₖ*)) and *J* = #{*k* ≥ 1 : *rₖ* < *N*}. Include the true first min(*N*,*r*₁) cosine terms plus Σ *Cₖ*(*jₖ*) in *C*(*N*). These rational phases restart at the exact prescribed residues. They need not be the numerical tails of the concatenated digit string.

**Paper proof.** On section *k*, the true phase adds 3ⁿ(α−*Pₖ*) modulo one. The omitted tail is positive and less than 2/*dₖ₊₁* by decreasing term ratios. Its total scaled size even on the full section is less than 3<sup>*rₖ₊₁*</sup>/*dₖ₊₁* ≤ 1 by geometric summation. Thus any clipped section costs at most 2π in cosine sum, including wraparound. In particular

~~~math
\frac{5(N-\sigma C(N)-2\pi J)-2}{5+3\sqrt3}
\le D_\sigma(N)
\le 20(N-\sigma C(N)+2\pi J).
~~~

Here *J* = O(1+log *N*). The exact missing asymptotic condition for the outer family is limsup *C*(*N*)/*N* < 1, and for the middle family it is liminf *C*(*N*)/*N* > −1. A gap η > 0 in the corresponding limit yields lower density at least 5η/(5+3√3). No claim of a gap follows from a single measured prefix.

**Signed digit check (Paper proof).** Use the true first *r*₁ digits and then the digits of *Pₖ* in positions *rₖ*+1 through *s* = *rₖ₊₁*. At the right end set *U* = ⌊3ˢ*Pₖ*⌋. The actual prefix integer is exactly

~~~math
U+\mathbf{1}_{\{3^s P_k\}+3^s/d_{k+1}\,\ge\,1}.
~~~

In this formula the inner braces mean fractional part. Indeed 3ˢ*Pₖ₊₁* is on the grid of step 1/*Qₖ₊₁* since *s* ≥ *k*+1, and its positive omitted tail is less than 2*dₖ₊₁*/*dₖ₊₂* < 1/*Qₖ₊₁*. A unit carry turns the last *v*₃(*U*+1) twos to zeros and changes at most one pivot. Intersect that switched suffix first with the section and then with digit positions 1 through *N*. Sum these lengths as *Z*(*N*), using the **full** section carry even when the observed prefix stops early.

For actual minus stitched overlapping pair counts the main terms are +*Z* for 00, −*Z* for 22, zero otherwise. To see the error directly, assign starts by their first digit. When both digits are switched in the section, the signed replacement is exact. Outside the changes both digits agree away from seams. Per section at most two starts touch the pivot, one can enter the switched interval and one can cross the seam. At a seam the first switched digit, if any at that start, was already charged in *Z*. The error per word there is at most one, since the stitched first digit is 2 and the true one is 0 in that case. Thus the error per pair type is ≤ 4(*J*+1), allowing the initial seam. This also covers a last pair ending at *N*+1. The two signs cancel for the outer family. The analytic estimate above instead uses true pairs throughout and directly pays for the phase perturbation.

### A weaker target than cancellation on every section

**Paper proof.** For each fixed sign, positive lower defect density is equivalent to existence of an integer *H* ≥ 1 and η > 0 such that **every sufficiently late run of H consecutive levels contains some k** with

~~~math
L_k-\sigma C_k(L_k)\ge\eta L_k.
~~~

Indeed these section losses are nonnegative and bounded by twice their lengths. We have *rₖ₊₁*/*rₖ* → 3 and *Lₖ*/*rₖ* → 2. If *rₗ* ≤ *N* < *rₗ₊₁*, use the preceding *H* complete sections. The shortest has length bounded below by a positive constant depending on *H* times *N*, and even an unfinished current section contributes nonnegative loss. Conversely, failure gives arbitrarily late runs of length *H* with every loss below length divided by *H*, for each *H*. At the right endpoint *N* of such a run the earlier prefix costs at most 2·2<sup>−H</sup>*N* once all endpoint ratios exceed 2. Let *H* grow. This forces lower density zero by the finite comparison. A lower bound on every complete section suffices but is stronger than the stated test. The two signs may use different witnesses. If both tests hold, [the finite pair inequality](../../../NormalityChecker/DigitRecurrenceConsolidation.lean#L840) gives strict upper discrepancy. This implication is **Conditional** for α and would still leave ternary normality undecided.

The next arithmetic test can use only integers. With *a* = 0 or 1/2 according to sign, put *zᵢ* = ‖3ⁱ*Rₖ*/*Qₖ*−*a*‖. Since 8*zᵢ*² ≤ 1−cos(2π*zᵢ*) ≤ 2π²*zᵢ*² by the chord and tangent bounds for sine, the same existential test is equivalent to a positive lower bound on the section mean of *zᵢ*² at bounded level gaps. This retains the actual numerator recurrence.

### Shifted-start negative control

**Paper proof.** For *k* ≥ 3 let *u* = *Rₖ* mod 8 ∈ {1,3}. The starts *u* and *Qₖ*/2+*u* belong to the very same cycle as *Rₖ*, even in the same mod-8 class. Indeed *Aₖ* ≡ 1 mod 8. For an odd exponent *l*, 3ˡ−1 has 2-adic valuation 1, and for even *l* it has valuation 2+*v*₂(*l*) by starting with 3²−1 and successively squaring. Thus the powers of 3 have order *Qₖ*/4 and exhaust those two classes by cardinality.

Take *j* = ⌊log₃ *Qₖ*⌋−3, with *j*/*Lₖ* → 1/2. At the corresponding center the first *j* distances are 3ⁱ*u*/*Qₖ* < 1/27 for 0 ≤ *i* < *j*. All *j* model pairs are allowed, including the pair using the next digit. The entire relevant loss is at most 2π² times the sum of the squared distances, less than 1 by geometric summation. Even adding the true omitted positive phase perturbation to these artificial starts changes the distances by at most 2·3<sup>*j*−*Lₖ*</sup> on this prefix, preserving the allowed pairs for all large levels. This refutes a uniform saving on all macroscopic clipped prefixes from cycle membership and residue class alone. It leaves the complete-section bounded-gap estimate for the actual starts **Open**. There is no change of multiplier, random start or independent tail in that estimate.

## Wave 3 interfaces

**Open formalization targets.** These are candidate Lean 4 signatures, uncompiled. The first isolates finite torsion after clearing the rank relation. Take the point type to be the torus and use additive characters with values in AddCircle. The second isolates the telescope with arbitrary cut values. The last targets the existing [outer pair rate](../../../NormalityChecker/DigitRecurrenceConsolidation.lean#L822) with no normalization ambiguity for positive lengths.

~~~lean
open Finset
open NormalityChecker.DigitRecurrenceConsolidation

theorem finite_projection_of_scaled_constant
    {ι : Type*} (p : ι → AddCircle (1 : ℝ)) (s : Set ι)
    (q : ℕ) (hq : 0 < q) (c : AddCircle (1 : ℝ))
    (hc : ∀ x ∈ s, q • p x = c) :
    (p '' s).Finite

theorem ternary_loss_telescope (V D : ℕ → ℝ) (N : ℕ)
    (step : ∀ i < N, 6 * V i - V (i+1) ≤
      (5 + 3 * Real.sqrt 3) * D i) :
    5 * (∑ i ∈ range N, V i) ≤
      (5 + 3 * Real.sqrt 3) * (∑ i ∈ range N, D i) + V N - V 0

theorem ternary_outer_mode_one (x : ℝ) (N : ℕ) (hN : 0 < N) :
    5 * ((N : ℝ) - ∑ i ∈ range N,
      Real.cos (2 * Real.pi * (3 : ℝ)^i * x)) ≤
    (5 + 3 * Real.sqrt 3) * N * ternaryOuterPairRate x N + 2
~~~

For the first statement, representatives in [0,1) differ after scaling from the representative of *c* by an integer between 0 and *q*−1. For the third, shift the input to begin at any interior cut. The middle version changes the minus before the sum to plus and uses `ternaryMiddlePairRate`.

## Finite certificate and replay

[Checker](check.py) · [Inputs](inputs.json) · [LF reference](expected_output.txt)

**Finite certificate.** In dimensions 2 and 3 the depth-six binary axis sets have 13 and 19 points. Their respective two- and three-fold sums have 79 and 988 points. For 52 of the first 64 multipliers the included Cartesian grid has covering radius strictly below 1/4. On the order-six control the frequency (2,0) has mean square 1/3 on the horizontal sample and (6,0) has mean square 1 on the product. Full-period means here are computed by exact collision counts.

The checker encloses the true digits by rational partial sums with a positive tail bound, independently of the section recurrence. It checks all 12,427 prefixes through level 8, including a cut at 8,287 inside the last section, every seam and the lookahead (using conservative checker tolerances `4*(joins+1)` and `7*(joins+1)` where `joins = #{k ≤ 9 : r_k ≤ N} ≥ J`; the sharper paper bounds `4*(J+1)` and `2π*J` also hold across all prefixes). Switched positions are 158 and 12,427. For the last prefix the actual outer and middle counts are 9,712 and 11,051, and the true mode-1 cosine sum lies between −44.381 and −44.380. The section rows give **model** sums, the prefix rows **true** sums. Integer endpoints are scaled by 10¹². Cosines use Machin's identity with alternating arctangent bounds, outward integer rounding and degree-30 Taylor expansion with remainder ≤ 4³¹/31!. The true phase truncation uses 40 ternary digits and adds one unit at this scale on either side. For the shifted-start control the three-digit buffer matters. With only two digits of buffer at level 3, the shifted middle numerator 81,457,771 over 134,217,728 gives pair code 5 at the last tested start.

Hail replay via `ssh -o BatchMode=yes hail` (streaming committed LF blobs via `git -c core.autocrlf=false archive` on Windows checkouts), Python 3.14.4, in a private temporary directory with exit cleanup. All commands below exited 0. The SHA-256 of each output was `da707f2fe2abffe88bc9b27db7096d0ad525b1d20de1d5d0b6cd7c4e6a5972e5`.

~~~sh
python3 -I -B check.py >plain
python3 -I -B -O check.py >optimized
cmp plain optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
~~~

The arithmetic engine reported its data root missing, so catalogue coverage is unknown. These standalone checks verify finite instances only. Cross-model review is not independent human peer review.
