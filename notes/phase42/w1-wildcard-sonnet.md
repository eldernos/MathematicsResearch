# Mahler–Kempner quotients: block-statistics polygons, a zero-avoidance phase transition and a reciprocity barrier

**Assignment `W1-W-Wildcard-Sonnet` (Phase 42, Campaign VII, Track W, `claude-sonnet-5-5`).** Branch `t3/phase-42-wildcard-w1-sonnet` from `eb33c18`. Replay: `python -B scripts/phase42_wildcard_sonnet.py` (exact integers and `Fraction` only; the script embeds an AST audit that rejects float/complex literals, true division, `math` imports and float calls). Cross-model review is not independent human peer review.

## Headline

Let *K* = Σ<sub>*n*≥0</sub> *b*<sup>−*c*<sup>*n*</sup></sup> (*b*, *c* ≥ 2), the Kempner–Mahler constant. Divide it by an integer *d* coprime to *b*.

1. **Polygon theorem.** The cluster set of the length-*L* word statistics of *mK/d* is an explicit closed polygon whose vertices obey μ<sub>*j*+1</sub> = μ<sub>*j*</sub>/*c* + (1 − 1/*c*)ν<sub>*j*</sub>. The exact liminf and limsup of every word frequency are the extreme vertex values. Finite-state dimension is 0 for every *d*.
2. **Surprise (a falsified expectation).** I expected division by every *d* ≥ 2 to destroy digit frequencies, so that *d* = 1 versus *d* ≥ 2 would be the only phase transition. That is **false**. For primes *d* with *b* a primitive root, there is a sharp dichotomy decided by whether one explicit residue orbit avoids 0. In the zero-avoiding case **all block frequencies exist and equal those of the full-reptend cyclic word of 1/*d***. Examples:
   * Σ 2<sup>−2<sup>*n*</sup></sup> / 37 is **exactly 2-normal in base 2** (every 2-bit word has frequency 1/4; 3-bit words have frequencies 4/36 or 5/36), with limiting extreme discrepancy **2/37** and finite-state dimension 0.
   * Σ 3<sup>−2<sup>*n*</sup></sup> / 163 has **exact ternary normality order 4**, and Σ 3<sup>−4<sup>*n*</sup></sup> / 1459 has **exact ternary normality order 6**.
3. **Barrier.** Quadratic reciprocity bounds the full-reptend mechanism (*d* prime, *b* a primitive root, *b* | *d* − 1). In every even base the arithmetic condition *b*<sup>*k*</sup> | *d* − 1 forces *k* ≤ 2, and none holds unless *b* ≡ 2 (mod 4); in the zero-free branch of Theorem 2 this is the exact normality order. In every odd base it requires *b* ≡ *d* ≡ 3 (mod 4).
4. **Separation of invariants.** Σ 2<sup>−2<sup>*n*</sup></sup> / 57 is **simply normal in base 2 (digit frequency exactly 1/2) while the frequencies of two-bit words do not exist**. Exact values: liminf/limsup of the word `00` are 68/567 and 166/567.

## §6 research header

* **Exact mathematical target.** Determine the exact word statistics, discrepancy and finite-state dimension of *mK/d* for the Kempner–Mahler constants, and decide when block frequencies exist, when they are uniform to a given order, and what limits that.
* **Established inputs.** The residue-automaton method for quadratic-exponent series (GF-254, GF-255, `BA-124`, [Phase 41 Wildcard Q note](../phase41/w1-qseries-automata-wildcard-astra.md)); cluster sets of Mahler reciprocals (GF-37); *D*⁺ < 1 and *D*⁻ > 0 as standing objective (3) in [research objectives](../../docs/research-objectives.md). External input: finite-state dimension as aligned block entropy (Bourke–Hitchcock–Vinodchandran, as used in the Phase 41 note), and Jacobi/Gauss quadratic reciprocity.
* **Current decisive obstruction.** Geometric row lengths *c*<sup>*n*</sup> destroy the equal row weights that the quadratic-exponent theorem uses, so limits need not exist. The proof must replace equidistribution by an exact geometric mixture of row laws.
* **Proposed method.** Write the shifted fractional part as a residue grid point plus a super-exponentially small positive tail. The row law is the orbit of the head under multiplication by *b*; the row weights are geometric.
* **Independent alternative.** Digit-level check: extract the first *T* digits by exact integers and compare every length-*L* word with the residue prediction, allowing exceptions only in the last λ shifts of each row. The script does this for ten parameter sets.
* **Weakest sufficient new theorem.** Theorem 1 (polygon) plus Theorem 2 (zero avoidance for primitive roots). Theorem 3 (barrier) is independent and fully elementary.
* **Evidence classification.** Theorems 1–3: **Paper proof** (with External input noted above). Tables in §5: **Finite certificate**. Infinitude and odd-base unboundedness: **Open**. No Lean declaration is added. No benchmark status changes.

## §W3 opportunity-selection record

The assignment text reached this worktree only as the task message, so the eight questions are recorded in the template of the Phase 41 §2.4 ledger, which asks what was observed, which tools connected, why it matters, what is sharpest, what was falsified, what it changes, what the evidence is, and where it goes next.

1. **What was observed?** Applying the residue-head bookkeeping of GF-255 to a classical lacunary series with *geometric* gaps (Kempner–Mahler) gives row laws with geometric weights. The empirical measure then circulates on a polygon, and for special *d* the polygon degenerates to a point.
2. **Which repository tools connected?** The oriented residue-grid laws and discrepancy formula of the Phase 41 Q note; the cluster-set philosophy of GF-37; the denominator bound `BA-124` (here *b*<sup>*k*</sup> ≤ *d* + 1 is far from sharp, e.g. 81 ≤ 164); I searched the registry, atlas and benchmark files for Kempner, Mahler and 2^n and found no treatment of rational quotients of the Kempner–Mahler constants.
3. **Why interesting?** A classical constant with density-zero digits becomes simply normal, then 2-normal, then order-4 and order-6 normal after one integer division, without becoming normal. The obstruction to higher order is a reciprocity law, not a growth estimate.
4. **Sharpest question.** For which (*b*, *c*, *d*) do all block frequencies exist, and how large can the exact order be? Weakest sufficient theorem: the polygon theorem plus the zero-avoidance criterion.
5. **Falsification tests and outcomes.** Digit-level exactness test (passed, §5). Hypothesis "frequencies never exist for *d* ≥ 2" (falsified by *d* = 37). Hypothesis "binary order is unbounded in this family" (falsified for prime reptend *d* by Theorem 3; open for other *d*). Hypothesis "frequency of digits implies frequency of 2-blocks" (falsified by *d* = 57). See §6.
6. **Effect on the four objectives.** (1) Normality: new exact orders at Dim<sub>FS</sub> = 0, no full normality. (2) Nonnormality: Dim<sub>FS</sub> = 0 for every *d*, hence non-normality of every quotient; exact oscillation. (3) Distributions: exact discrepancy 2/*d*, exact *D*⁺, *D*⁻ polygons. (4) Limitations: Theorem 3. No benchmark status changes and no roster entry is touched.
7. **Evidence labels.** As in §6 header above; scope in §7.
8. **Disposition and next question.** Proposed `GF-264` for the coordinator (not registered here); next question is whether ternary orders are unbounded (Open, §7).

## 1. Setup and the row lemma

Fix integers *b*, *c* ≥ 2, *m* ≥ 1, *d* ≥ 1 with gcd(*b*, *d*) = 1. Put *K* = Σ<sub>*n*≥0</sub> *b*<sup>−*c*<sup>*n*</sup></sup>, *Y* = *mK*/*d*, *x* = {*Y*}, and *x*<sub>*t*</sub> = {*b*<sup>*t*</sup>*x*}. The digits *t* + 1, …, *t* + *L* of *x* spell the integer ⌊*b*<sup>*L*</sup>*x*<sub>*t*</sub>⌋. Let *o* be the multiplicative order of *b* modulo *d* (*o* = 1 for *d* = 1), *b*<sup>−1</sup> the inverse of *b* modulo *d*, and

```math
H_n = m\sum_{i=0}^{n} b^{-c^i} \pmod d,\qquad e_n = c^n \bmod o .
```

*Row n* is the set of shifts *c*<sup>*n*</sup> ≤ *t* < *c*<sup>*n*+1</sup>, of length (*c* − 1)*c*<sup>*n*</sup>. Let ℓ be least with *b*<sup>ℓ</sup> > 2*m* and λ<sub>*L*</sub> = *L* + ℓ.

**Lemma 1 (row lemma; Paper proof).** For *c*<sup>*n*</sup> ≤ *t* ≤ *c*<sup>*n*+1</sup> − λ<sub>*L*</sub>, let *r* = *b*<sup>*t*</sup>*H*<sub>*n*</sub> mod *d*. Then *x*<sub>*t*</sub> lies in [*r*/*d*, *r*/*d* + 1/(*d b*<sup>*L*</sup>)) and the length-*L* word at shift *t* equals ⌊*b*<sup>*L*</sup>*r*/*d*⌋.

*Proof.* For *i* ≤ *n* the exponent *t* − *c*<sup>*i*</sup> is nonnegative, so the integer *S* = *m*Σ<sub>*i*≤*n*</sub> *b*<sup>*t*−*c*<sup>*i*</sup></sup> satisfies *S* ≡ *b*<sup>*t*</sup>*H*<sub>*n*</sub> (mod *d*). The remaining terms give

```math
\tau=\frac{m}{d}\sum_{i>n} b^{\,t-c^i}\in\Bigl(0,\ \frac{2m}{d}\,b^{\,t-c^{n+1}}\Bigr].
```

Indeed *c*<sup>*i*</sup> − *c*<sup>*n*+1</sup> ≥ *i* − *n* − 1, so Σ<sub>*i*≥*n*+2</sub> *b*<sup>*c*<sup>*n*+1</sup>−*c*<sup>*i*</sup></sup> ≤ Σ<sub>*j*≥1</sub> *b*<sup>−*j*</sup> ≤ 1. Since *c*<sup>*n*+1</sup> − *t* ≥ λ<sub>*L*</sub>, we have *b*<sup>*c*<sup>*n*+1</sup>−*t*</sup> > 2*m b*<sup>*L*</sup>, so τ < 1/(*d b*<sup>*L*</sup>), i.e. *b*<sup>*L*</sup>τ < 1/*d*. With *r*/*d* ≤ (*d* − 1)/*d* the sum *r*/*d* + τ is below 1, so *x*<sub>*t*</sub> = *r*/*d* + τ. Because *b* is a unit modulo *d*, *b*<sup>*L*</sup>*r* is not divisible by *d* when 1 ≤ *r* ≤ *d* − 1, so the fractional part of *b*<sup>*L*</sup>*r*/*d* is at most (*d* − 1)/*d*: the scaled grid point lies at least 1/*d* below the next integer, and the scaled tail, which is smaller than 1/*d*, cannot cross that boundary (no carry). For *r* = 0 the scaled point is the integer 0, the scaled tail is below 1/*d* < 1, and the word is 0<sup>*L*</sup>. A row shorter than λ<sub>*L*</sub> (for example the initial row *n* = 0 when *c* = 2, which has the single shift *t* = 1) contains no good shift and is entirely exceptional; this fits the budget below, which charges each row at most *o* + λ<sub>*L*</sub> misplaced shifts. ∎

For *n* ≥ 0 the pair (*e*<sub>*n*</sub>, *H*<sub>*n*</sub>) is eventually periodic (finitely many values, deterministic update). Let it be periodic of length *q* from row *n*<sub>0</sub>, and put *H*′<sub>*j*</sub> = *H*<sub>*n*₀+*j*</sub>. The **row law** ν<sub>*j*</sub> is the probability vector on residues *r* ∈ {0, …, *d* − 1} given by the multiset {*b*<sup>*u*</sup>*H*′<sub>*j*</sub> mod *d* : *u* ∈ ℤ/*o*}, each of the *o* values having weight 1/*o*. Define the **vertices**

```math
\mu_j=\sum_{i=1}^{q}\frac{(c-1)\,c^{\,q-i}}{c^{q}-1}\ \nu_{j-i}\qquad(\text{indices mod }q).
```

The weights are positive and sum to 1. A direct computation gives

```math
\mu_{j+1}=\frac{1}{c}\,\mu_j+\Bigl(1-\frac1c\Bigr)\nu_j. \tag{1}
```

For a word length *L* push every site measure forward along *r* ↦ ⌊*b*<sup>*L*</sup>*r*/*d*⌋ (a linear map). Relation (1) persists.

## 2. The polygon theorem

**Theorem 1 (Paper proof; External input only in part (e)).** With the notation above, let *A*<sub>*N*</sub> be the empirical law of the length-*L* words at shifts 1, …, *N*.

* (a) The cluster set of (*A*<sub>*N*</sub>) is the closed polygon Γ whose edge from μ<sub>*j*</sub> to μ<sub>*j*+1</sub> is the segment {(1 − *s*)ν<sub>*j*</sub> + *s*μ<sub>*j*</sub> : 1/*c* ≤ *s* ≤ 1}. Every point of Γ is a limit point. The limit point with *N* = θ*c*<sup>*M*</sup>, *M* ≡ *n*<sub>0</sub> + *j* (mod *q*), 1 ≤ θ ≤ *c*, is ((θ − 1)ν<sub>*j*</sub> + μ<sub>*j*</sub>)/θ.
* (b) The frequencies of all length-*L* words converge if and only if all pushed-forward row laws ν<sub>*j*</sub> are equal; then the limit is that common law. Otherwise the polygon is nondegenerate.
* (c) For each word *w* the exact limit inferior and superior of its frequency are min<sub>*j*</sub> μ<sub>*j*</sub>(*w*) and max<sub>*j*</sub> μ<sub>*j*</sub>(*w*).
* (d) The limit inferior and superior of the extreme discrepancy are *D*⁺ = max<sub>*j*</sub> *D*(μ<sub>*j*</sub>) and *D*⁻ = min over edges of the minimum of the convex piecewise-linear function *s* ↦ *D*((1 − *s*)ν<sub>*j*</sub> + *s*μ<sub>*j*</sub>) on [1/*c*, 1], where for a measure *w* on the sites 0, …, *d* − 1 (site *r* at *r*/*d*)

```math
D(w)=\max_{0\le i<d,\ 1\le h\le d}\Bigl(\sum_{k=0}^{h-1} w_{(i+k)\bmod d}-\frac{h-1}{d}\Bigr).
```

* (e) For every *d* ≥ 1 the finite-state dimension and the finite-state strong dimension of *x* in base *b* are 0; in particular *x* is not *b*-normal.

*Proof.* (a) Fix *L*. By Lemma 1, in row *n* every shift outside the last λ<sub>*L*</sub> has word ⌊*b*<sup>*L*</sup>*r*/*d*⌋ with *r* = *b*<sup>*t*</sup>*H*<sub>*n*</sub> mod *d*, which depends only on *t* mod *o*. The residues *t* mod *o* are equidistributed in a row up to ±1 per class, so row *n* contributes (*c* − 1)*c*<sup>*n*</sup>ν<sub>*n*</sub> up to an error of at most *o* + λ<sub>*L*</sub> shifts in each coordinate (this covers short rows, which are then wholly exceptional, and the two row endpoints). For *N* with *c*<sup>*M*</sup> ≤ *N* < *c*<sup>*M*+1</sup>, the complete rows *n* < *M* have total length *c*<sup>*M*</sup> − 1 and row *M* contributes *N* − *c*<sup>*M*</sup> + 1 shifts, so

```math
A_N=\frac1N\Bigl[\sum_{n<M}(c-1)c^{n}\nu_n+(N-c^{M}+1)\nu_M\Bigr]+O\!\Bigl(\frac{(M+1)(o+\lambda_L)}{N}\Bigr).
```

(The rows 0, …, *M* are *M* + 1 in number, each with at most *o* + λ<sub>*L*</sub> misplaced shifts per coordinate, whence the factor *M* + 1.) Put *N* = θ*c*<sup>*M*</sup>, so the error is *O*((*M* + 1)/*c*<sup>*M*</sup>) → 0. Rows *n* < *n*<sub>0</sub> contribute *O*(*c*<sup>*n*₀</sup>/*N*). For rows ≥ *n*<sub>0</sub> the law ν<sub>*n*</sub> depends only on *n* − *n*<sub>0</sub> mod *q*. Substituting *n* = *M* − *i* gives

```math
\frac{1}{N}\sum_{n<M}(c-1)c^n\nu_n=\frac1\theta\sum_{i\ge1}(c-1)c^{-i}\nu_{M-i}+o(1)\to\frac{\mu_j}{\theta},
```

since Σ<sub>*i*≥1</sub>(*c* − 1)*c*<sup>−*i*</sup>ν<sub>*j*−*i*</sub> regroups into blocks of length *q* with total weight (*c* − 1)*c*<sup>*q*−*i*</sup>/(*c*<sup>*q*</sup> − 1) on ν<sub>*j*−*i*</sub>. Hence *A*<sub>*N*</sub> → ((θ − 1)ν<sub>*j*</sub> + μ<sub>*j*</sub>)/θ along *M* ≡ *n*<sub>0</sub> + *j*, uniformly for θ in compact subsets of [1, *c*]. Writing *s* = 1/θ ∈ [1/*c*, 1] this is (1 − *s*)ν<sub>*j*</sub> + *s*μ<sub>*j*</sub>. At *s* = 1/*c* it equals μ<sub>*j*+1</sub> by (1), so the segments join into a closed polygon. Choosing *N*<sub>*k*</sub> = ⌊θ*c*<sup>*M*<sub>*k*</sub></sup>⌋ with *M*<sub>*k*</sub> in a fixed class realizes every point; the right endpoint θ = *c* is realized by *N* = *c*<sup>*M*+1</sup> − 1 (or as the left endpoint of the next phase). Conversely, along any subsequence fix the phase *M* mod *q* (finitely many classes) and pass to a convergent subsequence of *N*/*c*<sup>*M*</sup> ∈ [1, *c*]; every limit point therefore has this form.

(b) If all ν<sub>*j*</sub> are equal to ν then every μ<sub>*j*</sub> = ν (weights sum to 1) and Γ = {ν}. Conversely if Γ is a single point then all μ<sub>*j*</sub> coincide, and (1) gives ν<sub>*j*</sub> = μ<sub>*j*</sub> for every *j*.

(c) A coordinate functional is affine, so on each edge its extremes occur at the endpoints, which are the vertices.

(d) Fix 0 < η < 1/*d*. *Claim:* limsup |*D*<sub>*N*</sub> − *D*(*w*<sub>*N*</sub>)| ≤ η, where *D*<sub>*N*</sub> = sup<sub>*a*<*b*</sub> |#{*t* ≤ *N* : *x*<sub>*t*</sub> ∈ [*a*, *b*)}/*N* − (*b* − *a*)| and *w*<sub>*N*</sub> is the site-level empirical vector. All but *O*((*M* + 1)(*o* + log(1/η))) shifts up to *N* satisfy *x*<sub>*t*</sub> ∈ [*r*/*d*, *r*/*d* + η) by Lemma 1. *Upper bound:* an interval [*a*, *b*) then counts at most the sites in (*a* − η, *b*), which form *h* consecutive sites whose span (*h* − 1)/*d* is at most (*b* − *a*) + η, so its excess is at most *D*(*w*<sub>*N*</sub>) + η + *o*(1). A deficit of [*a*, *b*) is the excess of the complementary cyclic arc, and the same argument on the circle applies. *Lower bound:* for the maximizing arc of *h* consecutive sites, the interval from the first site to the last site plus η has length (*h* − 1)/*d* + η and contains every non-exceptional point at those sites, so *D*<sub>*N*</sub> ≥ *D*(*w*<sub>*N*</sub>) − η − *o*(1); for an arc through 0 use the complementary interval, which has length 1 − (*h* − 1)/*d* − η and mass at most 1 − (arc mass) + *o*(1). Since every non-exceptional point is displaced rightwards by less than η from its grid site, both bounds hold up to η plus the exceptional fraction, which tends to 0. Let η → 0. Now *D* is a maximum of finitely many affine functions of *w*, hence convex and continuous, so its limsup over Γ is attained at vertices and its liminf over each edge is the minimum of a convex piecewise-linear function of *s*. The minimum is attained at an endpoint or at an intersection of two of the affine pieces, which the script enumerates exactly.

(e) For any fixed length *L*, the words occurring at shifts that are multiples of *L* and outside the exceptional shifts lie in a set of at most *d* words, since the word is a function of the residue *r* ∈ {0, …, *d* − 1}. The exceptional shifts have density 0, and so does their share among the aligned starts (multiples of *L*), which is what the strong dimension needs. The empirical entropy of aligned *L*-blocks is therefore at most log *d* + *o*(1). By the aligned block-entropy characterization of finite-state dimension (Bourke, Hitchcock and Vinodchandran, *Entropy rates and finite-state dimension*, Theoret. Comput. Sci. 349 (2005); <https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.shtml>; **External input**), both dimensions are at most log *d*/(*L* log *b*) for every *L*, hence 0. A *b*-normal number has finite-state dimension 1. ∎

**Remark 1 (the degenerate case *d* = 1).** Then *o* = 1, every row law is the point mass at site 0, and Γ = {δ<sub>0<sup>*L*</sup></sub>}: *K* has digit frequency 0 in every nonzero digit. This is the classical picture, and it is what I wrongly expected for every *d*.

**Remark 2 (denominators not coprime to *b*).** The standing hypothesis gcd(*b*, *d*) = 1 is no loss. Write *d* = *d*<sub>*b*</sub>*d*<sub>0</sub> with every prime factor of *d*<sub>*b*</sub> dividing *b* and gcd(*d*<sub>0</sub>, *b*) = 1, and fix *s* with *d*<sub>*b*</sub> | *b*<sup>*s*</sup>. Deleting the first *s* digits multiplies *Y* by *b*<sup>*s*</sup> and takes the fractional part, so *x*<sub>*s*</sub> = {(*m* *b*<sup>*s*</sup>/*d*<sub>*b*</sub>)*K*/*d*<sub>0</sub>}, which is of the form treated above with *m* replaced by *m*′ = *m* *b*<sup>*s*</sup>/*d*<sub>*b*</sub> and *d* by *d*<sub>0</sub>. Removing finitely many initial digits changes none of the limiting laws, the discrepancy extrema *D*⁺, *D*⁻, or the two finite-state dimensions. The script checks the digit-level row lemma only for gcd(*b*, *d*) = 1.

## 3. Prime denominators with *b* a primitive root: zero avoidance

**Theorem 2 (zero-avoidance dichotomy; Paper proof).** Let *d* be an odd prime with *b* a primitive root modulo *d* (*o* = *d* − 1), *m* ≢ 0 (mod *d*) and *c* ≥ 2. Let *n*<sub>0</sub> and *p* be the preperiod and period of *c*<sup>*n*</sup> mod (*d* − 1), and

```math
h=m\sum_{n=n_0}^{n_0+p-1} b^{-c^n}\pmod d .
```

* (i) If *h* ≢ 0, or if *h* ≡ 0 and some head *H*<sub>*n*</sub> (*n* ≥ *n*<sub>0</sub>) vanishes mod *d*, then the cycle contains the head 0 together with nonzero heads (consecutive heads differ by the unit *mb*<sup>−*c*<sup>*n*</sup></sup>), and the frequency of the digit 0 has liminf < limsup. The limiting extreme discrepancies are then the polygon values *D*⁺ = max<sub>*j*</sub> *D*(μ<sub>*j*</sub>) and *D*⁻ of Theorem 1(d), which satisfy 1/*d* ≤ *D*⁻ ≤ *D*⁺ < 1; they are not the branch-(ii) value 2/*d*.
* (ii) Otherwise every row law equals the uniform law ν\* on the nonzero sites *j*/*d*, 1 ≤ *j* ≤ *d* − 1. All block frequencies exist and the frequency of the length-*L* word *w* is #{1 ≤ *j* ≤ *d* − 1 : ⌊*b*<sup>*L*</sup>*j*/*d*⌋ = *w*}/(*d* − 1). The limiting extreme discrepancy is exactly 2/*d*, and the **exact normality order** (largest *k* with all *k*-words of frequency *b*<sup>−*k*</sup>) is κ = max{*k* : *b*<sup>*k*</sup> | *d* − 1}. In particular *x* is simply normal iff *b* | *d* − 1.

*Proof.* For *n* ≥ *n*<sub>0</sub> the increments *mb*<sup>−*c*<sup>*n*</sup></sup> are *p*-periodic, so *H*<sub>*n*+*p*</sub> = *H*<sub>*n*</sub> + *h*. (i) If *h* ≢ 0 then for each *s* the heads *H*<sub>*n*₀+*s*+*kp*</sub> = *H*<sub>*n*₀+*s*</sub> + *kh* take every residue mod the prime *d*, in particular 0. By the definition of the row law, a zero head has ν = δ<sub>0</sub>, which gives the word 0<sup>*L*</sup> with probability 1, whereas ν\* gives it probability (⌈*d*/*b*<sup>*L*</sup>⌉ − 1)/(*d* − 1) < 1, because the site (*d* − 1)/*d* gives a nonzero word. So the digit-0 coordinate of the row laws is not constant. If the digit-0 coordinate μ<sub>*j*</sub>(0) of the vertices were constant in *j*, then (1) would force ν<sub>*j*</sub>(0) = μ<sub>*j*</sub>(0) for all *j*, which fails; so by Theorem 1(c) the liminf of the digit-0 frequency is less than its limsup. (No claim is made about the other digits: when *b* > *d* only the *d* digits ⌊*b* *r*/*d*⌋ can occur, and the others have frequency 0 in every row law.) For the discrepancy, *D* ≥ 1/*d* for every site measure (take the full cyclic arc, *h* = *d*), so *D*⁻ ≥ 1/*d*; and *D*(μ<sub>*j*</sub>) < 1 because every vertex puts positive mass on at least two sites (it mixes the point mass at 0 with a row law supported on all nonzero sites), whereas *D*(*w*) = 1 needs a single site carrying all the mass. Example (script): for (*b*, *c*, *d*, *m*) = (2, 2, 3, 1) the heads cycle through 0, 1, 2, the digit-0 masses at the vertices are 1/7, 4/7, 2/7, and (*D*⁻, *D*⁺) = (1/3, 4/7). (ii) A nonzero head has orbit {*b*<sup>*u*</sup>*H*} equal to all nonzero residues because *b* is a primitive root, each with weight 1/(*d* − 1). Hence every ν<sub>*j*</sub> = ν\* and Γ = {ν\*}. The word formula follows from ⌊*b*<sup>*L*</sup>*j*/*d*⌋. For the order: the *b*<sup>*k*</sup> counts of units in the cylinders sum to *d* − 1, so they are all equal to (*d* − 1)/*b*<sup>*k*</sup> only if *b*<sup>*k*</sup> | *d* − 1. Conversely if *d* = 1 + *b*<sup>*k*</sup>*t* then the cylinder of *w* contains exactly the integers *j* with *wt* + 1 ≤ *j* ≤ (*w* + 1)*t* (for *w* = *b*<sup>*k*</sup> − 1 the upper bound uses *j* ≤ *d* − 1), which is *t* of them. Uniformity at order *k* implies it at every smaller order. The discrepancy: by Theorem 1(d) the maximum over arcs is attained, for an arc of *h* consecutive nonzero sites, at *h*/(*d* − 1) − (*h* − 1)/*d* = *h*/(*d*(*d* − 1)) + 1/*d*, increasing in *h* up to *h* = *d* − 1 where it equals 2/*d*; arcs through the site 0 contain fewer nonzero sites (and the whole circle gives 1/*d*). ∎

**Corollary 1.** Let *d* be an odd prime, *b* a primitive root modulo *d* and *K* = Σ *b*<sup>−*c*<sup>*n*</sup></sup>.

* If *d* ∤ *m*, exactly one of two cases occurs. In **branch (i)** the frequency of the digit 0 does not converge (liminf < limsup) and the discrepancy is governed by the polygon extrema of Theorem 1(d), with 1/*d* ≤ *D*⁻ ≤ *D*⁺ < 1 (for (2, 2, 3, 1), *D*⁻ = 1/3 and *D*⁺ = 4/7). In **branch (ii)** (the zero-free branch) all block frequencies of every length exist, the exact normality order is κ = max{*k* : *b*<sup>*k*</sup> | *d* − 1}, and the limiting extreme discrepancy is exactly 2/*d*. The value 2/*d* and the exact order are claims about branch (ii) only.
* If *d* | *m*, then *H*<sub>*n*</sub> ≡ 0 for all *n*, every row law is the point mass at site 0, the word statistics converge to the point mass at 0<sup>*L*</sup>, and the limiting discrepancy is 1 (the degenerate case of Remark 1).
* The case *d* = 2 is outside Theorem 2 (*o* = 1 for odd *b*). There the heads alternate 0, 1, 0, 1, … for odd *m* (an oscillating polygon) and are all 0 for even *m* (point mass at 0); the script checks (*b*, *c*, *d*, *m*) = (3, 2, 2, 1) and (3, 2, 2, 2).

Every instance has Dim<sub>FS</sub> = 0, so none is normal. Which branch occurs for *d* ∤ *m* is decided by one explicit congruence (*h* ≡ 0) plus avoidance of 0 by the *p* heads of one period; for fixed (*b*, *c*) the data in §5 show that branch (ii) is a sparse arithmetic condition among the sampled primes.

**Why the example is not an accident.** For *b* = 2, *c* = 2, *d* = 37 the exponent cycle is {4, 8, 16, 32, 28, 20}, and the six values 2<sup>−*e*</sup> mod 37 are 2<sup>−4</sup>, 2<sup>−8</sup>, 2<sup>−16</sup>, 2<sup>4</sup>, 2<sup>8</sup>, 2<sup>16</sup>, because −32, −28, −20 ≡ 4, 8, 16 (mod 36). Their sums in pairs are (7 + 16) + (12 + 34) + (33 + 9) ≡ 23 + 9 + 5 = 37 ≡ 0. The preperiod heads give the offset cycle 17, 29, 25, 4, 1, 10, which avoids 0 (script, `K_2/37`).

## 4. A quadratic-reciprocity barrier

**Theorem 3 (reciprocity barrier; Paper proof, External input: quadratic reciprocity for the Jacobi symbol).** Let *d* be an odd prime, *b* ≥ 2 a primitive root modulo *d*, and suppose *b*<sup>*k*</sup> | *d* − 1 for some *k* ≥ 1.

* (a) If *b* is odd, then *b* ≡ 3 (mod 4) and *d* ≡ 3 (mod 4).
* (b) If *b* is even, then *b* ≡ 2 (mod 4) and *k* ≤ 2. In particular, for *b* = 2 the quantity max{*k* : 2<sup>*k*</sup> | *d* − 1} is at most 2, with value 2 iff *d* ≡ 5 (mod 8) and value 1 iff *d* ≡ 3 (mod 8).

These statements constrain the arithmetic condition *b*<sup>*k*</sup> | *d* − 1. **The exact-order clause is confined to the zero-free case:** only in branch (ii) of Theorem 2 is max{*k* : *b*<sup>*k*</sup> | *d* − 1} the exact normality order κ of *mK*/*d*; in branch (i) no exact order is claimed. Consequently every Mahler–Kempner quotient in the full-reptend regime that is zero-free and *k*-normal has *b*<sup>*k*</sup> | *d* − 1 and the constraints (a), (b); bases ≡ 0 (mod 4) and odd bases ≡ 1 (mod 4) never occur.

*Proof.* A primitive root is a quadratic nonresidue, so the Legendre symbol (*b*/*d*) = −1.

(a) *b* odd, *b* | *d* − 1 gives (*d*/*b*) = 1 for the Jacobi symbol. By Jacobi reciprocity (*b*/*d*) = (*d*/*b*)(−1)<sup>((*b*−1)/2)((*d*−1)/2)</sup>, so the sign must be −1; both exponents are odd, i.e. *b* ≡ *d* ≡ 3 (mod 4).

(b) Write *b* = 2<sup>*a*</sup>*b*′ with *b*′ odd and *a* ≥ 1; then (*b*/*d*) = (2/*d*)<sup>*a*</sup>(*b*′/*d*). Suppose first *a* ≥ 2. Then 4 | *b*<sup>*k*</sup> | *d* − 1, hence (*d* − 1)/2 is even, so reciprocity gives (*b*′/*d*) = (*d*/*b*′) = 1 (when *b*′ > 1; trivial when *b*′ = 1) because *d* ≡ 1 mod *b*′. If *a* is even then (2/*d*)<sup>*a*</sup> = 1, so (*b*/*d*) = 1, a contradiction. If *a* is odd, *a* ≥ 3, then 8 | *b*<sup>*k*</sup> | *d* − 1, so (2/*d*) = 1 and again (*b*/*d*) = 1. Hence *a* = 1. If *k* ≥ 3 then 8 | *d* − 1, so (2/*d*) = 1, and 4 | *d* − 1 gives (*b*′/*d*) = 1, a contradiction; thus *k* ≤ 2. For *b* = 2: (2/*d*) = −1 iff *d* ≡ ±3 (mod 8), and *d* − 1 ≡ 2 or 4 (mod 8). ∎

The script verifies the barrier exhaustively for all primes *d* < 20000 and bases 2 ≤ *b* ≤ 60 (2982 pairs with *b* a primitive root and *b* | *d* − 1).

## 5. Finite certificates (script output)

All items below are **Finite certificates**; they replay exactly from `scripts/phase42_wildcard_sonnet.py`.

**Row lemma at the digit level.** For (*b*, *c*, *d*, *m*) in {(2,2,37,1), (2,3,13,1), (3,2,163,1), (3,2,19,1), (2,2,57,1), (2,2,3,1), (2,2,5,1), (10,2,7,1), (2,2,1,1), (2,2,37,5)} and *L* = 1, 2, 3 the first *T* digits (*T* = 2048 to 4096) were generated by exact integers. Every length-*L* word equals the residue prediction ⌊*b*<sup>*L*</sup>*r*/*d*⌋ except in the last λ<sub>*L*</sub> shifts of a row; the observed exception counts stay below the bound rows·λ<sub>*L*</sub> (for example 2 of 4093 words for (2,2,37)). The digits of *K*<sub>2</sub>/37 at positions 2–8192 contain the two-bit words `00, 01, 10, 11` exactly 2051, 2048, 2047, 2044 times, against the limit 1/4 of 8190.

**Exact orders.**

| (*b*, *c*, *d*) | order of *b* mod *d* | head cycle length | exact normality order κ | discrepancy |
|---|---|---|---|---|
| (2, 2, 37) | 36 | 6 (heads 17, 29, 25, 4, 1, 10; preperiod 2) | 2 | 2/37 |
| (2, 3, 13) | 12 | 2 | 2 | 2/13 |
| (3, 2, 19) | 18 | 6 | 2 | 2/19 |
| (3, 2, 163) | 162 | 54 | 4 (all 81 four-digit words at 1/81; five-digit words not uniform) | 2/163 |
| (3, 4, 1459) | 1458 | 243 (preperiod 1) | 6 (729 six-digit words at 1/729) | 2/1459 |

The three-bit word counts among the 36 units for *d* = 37 are 4, 5, 4, 5, 5, 4, 5, 4 (words 000 to 111), so order 3 fails. A search over primes *d* < 1600 with *b* ∈ {2, 3, 6, 7, 10, 11} and *c* ∈ {2, …, 5} finds the zero-free pairs (e.g. 20 of the 96 primes below 1600 with 2 a primitive root for (*b*, *c*) = (2, 2); 15 of 99 for (3, 2); 7 of 96 for (2, 3); these are finite sample proportions of the scanned primes, not densities). The maximal exact order found per base is 2 (*b* = 2, 6, 7, 10), 1 (*b* = 11) and 6 (*b* = 3). Base 3 orders ≥ 3 occur at *d* = 163 (4), 379 (3), 811 (4), 1459 (6) and 1567 (3). The base-7 order 2 is consistent with Theorem 3(a) (7 ≡ 3 mod 4 and *d* = 491 ≡ 3 mod 4).

**Oscillating polygons (exact).**

| (*b*, *c*, *d*) | liminf – limsup of the digit-1 frequency | *D*⁻ | *D*⁺ |
|---|---|---|---|
| (2, 2, 3) | 3/14 – 3/7 | 1/3 | 4/7 |
| (2, 2, 5) | 15/62 – 15/31 | 1/5 | 16/31 |
| (2, 2, 7) | 4243/16383 – 3391/5461 | 2736/16457 | 2816/5461 |

All values satisfy 0 < *D*⁻ ≤ *D*⁺ < 1, so in these cases the standing bounds *D*⁺ < 1 and *D*⁻ > 0 hold with exact values. The first two rows are branch (i) of Corollary 1 (2 is a primitive root modulo 3 and 5 and the head cycles contain 0). The script asserts all the fractions above, and also (*D*⁻, *D*⁺) = (1/7, 2816/5461) for (10, 2, 7).

**Simply normal, but two-bit frequencies oscillate: *K*<sub>2</sub>/57.** Here *o* = 18, the head cycle has length 6 (15, 40, 38, 42, 1, 29) and the digit law is exactly 1/2 for every vertex. The two-bit words (`00, 01, 10, 11`) have exact limit inferior (68/567, 235/1134, 235/1134, 68/567) and limit superior (166/567, 431/1134, 431/1134, 166/567); *D*⁺ = 202/567, the maximum over the cyclic arcs and vertices of Theorem 1(d) (the script asserts this equality). So frequencies of single digits exist while those of 2-blocks do not.

**No binary 3-normal quotient found among composite denominators.** For *c* ≤ 5, *d* < 200 and *m* = 1, no *K*<sub>2,*c*</sub>/*d* with *d* odd (prime or not) has all 3-bit frequencies equal to 1/8 (script, finite search over 9 ≤ *d* < 200). Odd *d* < 8 needs no search: a vertex measure lives on at most *d* sites, hence on at most *d* words, whereas eight 3-bit words of frequency 1/8 need *d* ≥ 8; the script nevertheless confirms *d* = 1, 3, 5, 7. An earlier unrecorded exploratory run extended this to *d* < 700 and *c* ≤ 7 with the same outcome; only the *d* < 200 search is part of the replay.

## 6. Falsified hypotheses and corrections

1. **"Division of *K* by any *d* ≥ 2 destroys digit frequencies."** False. *d* = 37 (and 13, 19, 163, 1459, …) give existing frequencies. Found by an exhaustive exploratory scan, then proved in Theorem 2.
2. **"The binary order in this family is unbounded, as for Jacobi φ in GF-255."** Not for prime reptend denominators: Theorem 3(b) caps the order at 2 for *b* = 2. For composite *d* with several orbits the question is Open (finite search negative below *d* < 200).
3. **"Existence of digit frequencies implies existence of 2-block frequencies."** False. *K*<sub>2</sub>/57 is a counterexample, with exact liminf/limsup in §5.
4. **An early internal version of Theorem 3** only excluded *k* ≥ 3 for even bases by the condition 8 | *d* − 1. Rechecking the Jacobi symbol shows that *a* = v<sub>2</sub>(*b*) ≥ 2 already forces 4 | *d* − 1 and (*b*/*d*) = 1, so bases divisible by 4 are excluded for every *k* ≥ 1. The corrected statement above is verified for all primes *d* < 20000.

## 7. Scope, relation to the repository, next steps

* **Evidence.** Theorems 1–3 are *Paper proofs* with the *External inputs* named (aligned block entropy for finite-state dimension; Jacobi reciprocity). The tables are *Finite certificates*. The quotients are never normal (Theorem 1(e)); finite digit statistics are reported only as finite measurements. No Lean declaration, no registry edit and no benchmark status change is made by this assignment; the registry change proposed for the coordinator is a candidate `GF-264` and a candidate barrier entry for Theorem 3. Cross-model review is not independent human peer review.
* **Relation.** GF-255/`BA-124` treat quadratic exponents, where equal row weights make limits always exist; Theorem 1 shows what geometric gaps do instead, and Theorem 2 identifies the arithmetic condition under which the oscillation disappears. The bound `BA-124` (*b*<sup>*k*</sup> ≤ *d* + 1) is far from attained here: *d* = 2·3<sup>4</sup> + 1 = 163 realizes *k* = 4.
* **Open.** (O1) Are ternary orders unbounded in this family (all odd *b* ≡ 3 mod 4)? This needs primes *d* ≡ 1 mod 3<sup>*k*</sup> with 3 a primitive root and a zero-free head cycle; it is open whether infinitely many exist. (O2) Is the set of zero-free (*b*, *c*, *d*) infinite for each admissible (*b*, *c*)? The finite sample proportions are roughly 20% (*c* = 2) and 7% (*c* = 3) of the primitive-root primes below 1600; they carry no asymptotic claim. (O3) Is there a binary quotient of Kempner–Mahler type, with a composite *d* or another gap schedule, of exact order ≥ 3? (O4) Replace *c* by a non-integer ratio such as 3/2 (exponents ⌊(3/2)<sup>*n*</sup>⌋); the row lemma holds, but the row weights and the head recursion change. Equidistribution of ⌊(3/2)<sup>*n*</sup>⌋ modulo *o* alone would not identify the limit law: what is missing is a law for the recent residue heads (the last few terms of Σ *b*<sup>−⌊(3/2)<sup>*i*</sup>⌋</sup> modulo *d*) jointly with their weighted phases *t* mod *o* inside each row, and equidistribution of the exponents is not known in any case (the Mahler 3/2 problem).
* **Proposed ledger entry (for the coordinator).** *Observed:* geometric-gap series divided by integers have block statistics circulating on an explicit polygon. *Outcome:* Theorems 1–3 and the table above. *Next question:* classify the zero-free condition for *c* = 2 in terms of the Mahler exponent cycle {2<sup>*n*</sup> mod *d* − 1} and decide whether it holds for infinitely many primes with 3 a primitive root.
