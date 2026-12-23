# Phase 79 D · From aligned Lambert words to every binary start

**Kernel-verified implication, conditional arithmetic application.** Fix a real *x*, integers *k*, *n* ≥ 1 and a binary word of length *n* with code 0 ≤ *v* < 2ⁿ (leading zeros allowed). Put *B* = 2ᵏ. Choose any integer *L* with *kL* ≥ *k* − 1 + *n*. For 0 ≤ *w* < *Bᴸ*, write *w* as exactly *kL* bits. Let *s*(*w*) be the fraction of offsets 0 through *k* − 1 reading *v* in this string.

Assume just that for each *w* with nonzero score its frequency among the first *M* base-*B* starts tends to *p*(*w*) as *M* → ∞. Then the frequency of *v* among the first *N* overlapping binary starts tends to

```math
\sum_{w=0}^{B^L-1} p(w)s(w).
```

If every offset has marginal *a* under the table *p*, this limit is *a*. The statement covers any fixed test, with no uniformity as the parameters change. It applies to the five positive sums of CC-51 and separately to CC-69 **conditional on** the indicated aligned limits. It provides no new unconditional digit law.

**Strongest prior result.** [Phase 69, steps 1–7](../../phase69/lambert/README.md) already gives the five applications on paper with external input, including the binary offset argument. Its separate Lean development proves aligned positive laws from Ringer's release. [Phase 71 §2](../../phase71/Words.md) also handles fixed rational phases using total ergodicity. Within this repository's Lean kernel, `DigitMassTransfer.popcount_word_identity` and `ExpansionArchitecture.tendsto_blockWeight_average` already establish aligned-to-bit transfers for weighted bit counts on complete blocks. The advance here is a direct [project-toolchain proof](../../../NormalityChecker/Phase79LambertTransfer.lean) (promoted from [the Wave 1 draft](Phase79LambertInterface.lean)) for arbitrary overlapping binary words with read-ahead on the existing [wordFreq](../../../NormalityChecker/SimpleNormalityKernel.lean) observable, including incomplete blocks, together with a sufficient formal finite estimate for CC-68 below. No priority claim.

## Finite proof and the interface

Use half-open cylinders and zero-based starts. The word at start *i* is the floor of 2ⁿ times the fractional part of 2ⁱ*x*. For alignment, replace 2 by *B* and *n* by *L*. For *i* = *kj* + *r* with 0 ≤ *r* < *k*, the aligned word *w* at *j* determines the binary word exactly by

```math
\left\lfloor\frac{w}{2^{kL-r-n}}\right\rfloor\bmod 2^n.
```

In [Phase79LambertTransfer.lean](../../../NormalityChecker/Phase79LambertTransfer.lean) (namespace `NormalityChecker.Phase79LambertTransfer`, promoted from [the Wave 1 draft](Phase79LambertInterface.lean)), `read_offset` combines [wordAt_two_pow_eq, wordAt_prefix and wordAt_suffix](../../../NormalityChecker/LambertDisjunctivity.lean). Counting complete groups and applying [sum_wordFreq_mul_eq_avg](../../../NormalityChecker/ConstraintSynthesis.lean) proves `complete_blocks`. For *N* = *kM* it gives the displayed sum exactly with the empirical table in place of *p*. Starts near the right edge still read ahead. For *N* = *kM* + *R*, *M* ≥ 1 and 0 ≤ *R* < *k*, adding *R* indicators changes a mean by at most *R/N* (`remainder_bound`).

* `AlignedLaw x k L n v p` asks only for the indicated contributing base-*B* cells at this one length (`alignedLaw_of_all_cells` derives it from an all-cells limit). This is the weakest cellwise specialization used here. It asks for neither all lengths, joint source counts, positivity, atomlessness, nor progression limits. A single weighted convergence premise would already encode the desired complete-block answer.
* `overlapping` takes that premise explicitly and proves the finite-sum limit for arbitrary real tables. Zero-score terms vanish identically. The last block costs at most *k/N* and ⌊*N/k*⌋ tends to infinity.
* `overlapping_of_offsetMass` takes a separate `OffsetMass` argument for the per-offset marginals of the finite table `p` (a purely finite sum interchange; nothing in Lean ties `OffsetMass` to doubling invariance of a measure, which remains a Paper proof). Neither the identification of *p* with a random series nor the arithmetic convergence has been postulated as an axiom. In particular the theorem does not assert that such a table exists for any Lambert sum. `wordFreq_shift_one_bound` additionally bounds the one-start index shift between starts `1..M` and `0..M-1` by `1/M`.

## Source audit on 20 December 2026

Stefan Ringer, [*The Erdős–Borwein constant and the digits of Lambert series*](https://hexagonmath.org/2612.01141v1), Hexagon **2612.01141v1**, 10 December 2026. The [current record](https://hexagonmath.org/2612.01141) pointed to v1. The [repository](https://github.com/StefanRinger/erdos-borwein-lambert-digits/tree/c71cbfc0124c4b0a50bb669d94f092af56ac11f6) HEAD matched [LOCK.toml](../../phase69/lambert/LOCK.toml). Title/author web and Crossref checks identified no journal version. This is a bounded check. Retain the provisional preprint status in [the register](../../../docs/external-inputs.md#ringer-2026) and [its 17 December data](../../../docs/data/external-inputs.toml).

The [PDF](https://hexagonmath.org/pdf/2612.01141v1) was retrieved and its text extracted. SHA-256 was `06c876abc267bcca5d74d520fce421464077db5432a3253a829be6d61201711c`, matching Hail's earlier v1 copy. The Git PDF differs in bytes. The [Hexagon source](https://hexagonmath.org/src/2612.01141v1) member `sections/binary_digit_laws.tex` and the [pinned Git section](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/binary_digit_laws.tex) both hash to `ed64c49ef0283b58ea5408b53a17392d898f501e8af63e2d7328071133967000`. Source and translation checked at statement level. The analytic proof was not independently re-proved.

| Printed pages in v1 | Exact role and applicability |
|---|---|
| 9–11, §2, (2.1), Definition 3.1, (3.2)–(3.3) | Set *c* = 2, *r* = *k*, *t* = 1, *a* = 2, exceptional set {2}. Every odd prime is active. The prime reciprocal sum has coefficient κ₀ = 1 by Mertens, since deleting 2 changes only a constant. The phase period *t*/gcd(*r*,*t*) is 1. |
| 11–14, Lemma 3.2, Propositions 3.3(ii) and 3.4 | Mark densities and finite first moment. At each fixed resolution the joint Poisson conclusion requires vanishing collision excess. Proposition 3.4 gives it at all scales since κ₀ ≠ 1/2. The distance condition of E.16(i) at half activity is irrelevant even when coefficient support has density below one. The proof uses the counting and correlation inputs including Theorem E.1 (p. 84), not a hypothesis of independent arithmetic shifts. |
| 15–16, (3.12), Lemma 3.5, Theorem 3.6 | (i) Weak circle convergence over *Y* < *m* ≤ 2*Y* in each prescribed phase. (ii) No atoms and nonzero first Fourier coefficient, hence matching-base nonnormality. (iii) Natural word frequencies for the absolute value, with reflection for a negative total. Only (iii) at period one is needed for the finite proof. Neither arbitrary time progressions nor a modulus of convergence is supplied. |
| 16, Lemma 3.7 | Positive mass on every open arc via suitably small positive-rate jumps. Gives positive word probabilities. The local proof below also suffices. |
| 2, 17–18, 20–21, 80–83 | Theorem A and Corollary 3.9 give the ordinary endpoint, 3.9 also gives the squarefree endpoint via 2^ω. Corollary 3.14 includes this latter law at *t* = 1. Corollary 3.15 and its proof on p. 83 give the plus word law and nonnormality at 2. They supply no strict one-bit inequality for plus. |
| 19–21, 28–29, 34–35 | **Corollary** 3.13 (called Theorem 3.13 in the dispatch) classifies all-active coefficients in the one-value class of §2, with primitive *c*. It uses 5.1, 6.2 and 3.11. Our odd-prime factors are nonnegative and ≤ 2ᵛ, and the exceptional absolute values are ≤ 2ᵛ. Thus for every integer *B* ≥ 2 the matching-base sum is normal in *B* iff *B* is not a power of two. Corollaries 9.1–9.2 cover ordinary, 2^ω and plus directly. Corollary 3.16 concerns ordinary Pisot parameters. Corollary 9.4 filters expanded exponents and cannot substitute for the odd or squarefree divisor restrictions here. |

### What actually crosses the toolchain boundary

The [six files](../../phase69/lambert/lean) use Lean 4.34.1 and Mathlib `d13f23b7`. On Hail I imported the prebuilt `Bridge` and `Controls` with **4.34.1** and ran `#check @Five.…` for the eight names below. Their six source files agreed with the committed copies up to one final blank line in each of Five and Rearrangement. I also checked the release definitions and the Phase 69 export log. This was a type check against existing objects, separate from the earlier kernel replay.

* `named_eq` identifies the sum with `value` for *B* ≥ 2. `scale` targets `uniformPhaseEmpirical B 1 0 (value s B)` and `pureModelProbability`. `atomless` is a `NullSingletonClass` instance statement for `pureCircleMeasure`.
* `named_positiveLaw` takes a case, *k* ≥ 1 and *L*, *w* with *w* < *Bᴸ*. It pairs positivity of `pureWordMass` at phase zero with convergence of `wordNaturalFrequency` to that mass. The bridge uses `poisson_circle_full_support` here. The convergence alone is also in `pure_resonance_digit_laws`. `plus_named_law` specializes to the release's plus constant at 2.
* `named_phaseDiagram` is the matching-base iff above. `ordinary_endpoint` and `squarefree_endpoint` each pair convergence of `natWordFrequencyReal 2 1 … 0` with two bounds on the named probability. [Controls](../../phase69/lambert/lean/Controls.lean) supplies `theoremAS_fullyActive` to the two endpoint lemmas.
* The [release's natural frequency](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/lean/LambertDigits/Foundations/Canonical/Binary/NaturalWordSequences.lean) divides by a real *X* and counts 1 through ⌊*X*⌋ on |*x*|. Its floor word code agrees with the project code. Here *x* > 0. Restrict to integer *X* = *M* and exchange the last start for start zero, costing at most 1/*M*. This gives the required premise on paper. The new module imports no external release. No binary compatibility or formal transport between versions is assumed.

## Dependency table for the five sums

Fix *k* ≥ 1. Sum 1/(*Bᵈ* + σ) over the indicated positive *d*. For each exponent *m* ≥ 1, the coefficient of *B*⁻ᵐ is the sum over allowed divisors *d* of *m* of 1 for σ = −1 and (−1) raised to *m/d* − 1 for σ = +1. Absolute rearrangement follows by comparison with the sum of 1/(*Bᵈ* − 1) over all *d*. The divisor filter and the sign function of the quotient are multiplicative, so their convolution is multiplicative. At odd prime powers all quotients are odd. At 2 only the full exponent divisor gives a positive sign in a plus expansion. The original index restrictions then give the following table.

For *v* ≥ 0 let *f*(*v*) be 1 at zero and 2 otherwise. Let *o* retain the signed odd part, with *o*(0) = 0. Draw independent valuations *Vₚ* with mass (1 − 1/*p*)/*pᵛ* at *v*. Write *W* for the product of *o*(1 + *Vₚ*) over odd primes, *V* = *V₂*, and δ for the probability of a nonzero mark. The last column gives the CC-52 zero interval at *k* = 1.

| Row and σ | At 2ᵛ | At odd *pᵛ* | Mark *U* | δ | Endpoint and evidence |
|---|---|---|---|---|---|
| All − | 1 + *v* | 1 + *v* | *o*(1 + *V*) *W* | 1 | [0.50754291, 0.50754579], External input (external Lean release) |
| Odd − | 1 | 1 + *v* | *W* | 1 | [0.510826248421, 0.510826610768], Paper proof + Finite certificate + External input |
| Squarefree − | *f*(*v*) | *f*(*v*) | 1 | 1 | [0.5140071734829, 0.5140071734830], External input (external Lean release) |
| All + | 1 − *v* | 1 + *v* | *o*(1 − *V*) *W* | 3/4 | [0.522164474511, 0.522166157499], Paper proof + Finite certificate + External input |
| Squarefree + | 1, 0, −2 at 0, 1, ≥ 2 | *f*(*v*) | sign(1 − *V*) | 3/4 | [0.532339118328, 0.532339118470], Paper proof + Finite certificate + External input |

The following dependencies apply separately to **each** row.

| Step | Hypotheses and conclusion | Evidence |
|---|---|---|
| Local data | At nonzero *z* take *e* = valuation of abs(*z*) at 2 and *u* = *o*(*z*) (the 2-exponent *e* is absorbed into the height *h*(*n*) = *n* − ⌊κ(*n*)/*k*⌋ of Ringer's Definition 3.1). At zero set both to zero. A zero kills the whole mark, while the other local exponents are still summed. Only the plus rows vanish, exactly at *v* = 1 at 2. Every local absolute value is ≤ *v* + 1. Thus *e* ≤ *v* and the unit growth bound holds. Initial factors are 1 and ordinary first powers give 2. | [Five](../../phase69/lambert/lean/Five.lean), [Expansion](../../phase69/lambert/lean/Expansion.lean), [Rearrangement](../../phase69/lambert/lean/Rearrangement.lean), Kernel-verified with pinned imports in Phase 69. |
| Model | For each nonzero odd *u* the independent arrival count at (*j*,ρ) has mean Pr(*U* = *u*)/*k*. In (3.12) the weight is *u* times 2 raised to ρ − *kj*. The indices *kj* − ρ for *j* ≥ 1, 0 ≤ ρ < *k*, cover the positive integers once. Equivalently use Poisson(1/*k*) with all marks, or Poisson(δ/*k*) with marks conditioned nonzero. | External input for the model formula, Paper proof for reindexing and thinning. |
| Aligned law | The base-*B* frequency of each fixed length-*L* code *w* tends to the mass of [*w/Bᴸ*, (*w* + 1)/*Bᴸ*) under the law μ below. | Theorem 3.6(iii), [Bridge](../../phase69/lambert/lean/Bridge.lean), External input. |
| Atomlessness and support | Every depth-*n* dyadic cell has mass between *qⁿ* and (1 − *q*)ⁿ below. | Paper proof below, independently of 3.6(ii) and 3.7. |
| Offsets | Each of the *k* marginals equals the binary cylinder mass by doubling invariance. Every fixed overlapping binary word therefore has positive limiting frequency (CC-51). | Paper proof for model invariance, Kernel-verified implication from explicit arguments. |
| Bias | For each fixed *k* ≥ 1 the limiting zero mass exceeds 1/2. Simple normality in any 2^ℓ, ℓ ≥ 1, would give ℓ/2 expected zeros per aligned ℓ-bit block by uniformity, a contradiction. | [CC-52 proof and certificates](../../phase69/lambert/README.md), Paper proof with External input and Finite certificate. Only the two direct endpoints above have closed external Lean proofs. |

**Model proof.** The signed series is positive as an original sum. Independent valuations give the mark densities by the Chinese remainder theorem for finitely many capped valuations, then removal of the caps and the summable tail of 1/*p*². Valuation one outside 2 contributes unit 1. The odd-prime expected absolute factors are 1 + O(1/*p*²), so the product stabilizes almost surely and has finite first moment. With independent identically distributed integer column sums *Sᵢ* as above put

```math
T=\sum_{i\ge1}2^{-i}S_i,\qquad \mu=\mathcal L(\{T\}),\qquad
q=\frac{1-e^{-2\delta/k}}2 .
```

Absolute convergence holds almost surely by summing expectations. Doubling modulo one drops the first column even when it is negative. This proves invariance and, as a factor of the independent shift, mixing for every positive power.

**Independent re-derivation of atomlessness and full support.** Ringer's Corollary 3.9 (p. 17) already uses successive column integration at *k* = 1, δ = 1, and Theorem 3.6(ii) with Lemma 3.7 already cover atomlessness and full support for all pure data of Definition 3.1. The argument below gives an independent local re-derivation with explicit cell bounds [*qⁿ*, (1 − *q*)ⁿ] uniformly for all six models (including CC-69, which Ringer does not state), without removing the arithmetic dependency on Theorem 3.6. Nonzero marks are odd, so a fresh column is odd with probability *q* by Poisson parity. Condition on all columns after *n*. The incoming carry is the floor of the rescaled tail, including for negative tails. Read the requested bits from right to left. With the carry fixed, either prescribed parity of the next column plus carry has probability between *q* and 1 − *q*. Update the carry by floor division by 2. Iterated conditioning gives the two cell bounds in the table (compare the residue estimate in [Phase 69](../../phase69/entropy/Separation.md)). Thus every open arc has positive mass and every point has mass zero. **The remaining external step** is identification of the arithmetic aligned frequencies, specifically 3.6(iii) or the weak convergence in (i). The formal argument does not establish the collision estimate of 3.4 or the marked Poisson limit of 3.3(ii).

Parity alone does not determine the direction of bias. Writing *C* for the floor of an independent copy of *T*, the zero excess is exp(−2δ/*k*) times (Pr(*C* even) − 1/2). CC-52 uses the [95 comparisons](../../phase69/lambert/data/comparisons.csv) through *k* = 19 and the [large-stretch estimate](../../phase69/lambert/README.md#proof-map) thereafter. [SignedWitness.bias](../../phase69/lambert/lean/SignedWitness.lean) still requires mass, domination, even-carry and parity hypotheses. No full bias proof in Lean is claimed.

## Reach and exclusions

| Target | Actual dependency |
|---|---|
| [BC-37](../../../docs/constants/bc-37.md), [EOP-06](../../../docs/benchmarks/open-problems.toml#L170) | Ordinary at 2. Theorem A and 3.9 give ones in [0.49245421, 0.49245709], so both binary normality and one-density 1/2 fail provisionally. The old CC-49 model interval alone cannot settle either. |
| [BC-38](../../../docs/constants/bc-38.md) | Odd at 2. CC-51 and the odd CC-52 comparison give the word law and simple nonnormality. |
| [BC-39](../../../docs/constants/bc-39.md) | Plus at 2. Corollary 3.15 gives nonnormality and positive frequencies. CC-52 adds strict bias. [GF-57](../../../NormalityChecker/LambertDisjunctivity.lean) already supplies independent disjunctivity for all three benchmarks. No [roster](../../../docs/benchmarks/classical-constants.toml#L921) change. |
| [CC-59 and CC-60](../../phase70/Laws.md) | The continuous limiting CDF permits uniform convergence by a finite monotone mesh. The five discrepancy enclosures at *k* = 1 use separate computations. Monotonicity in stretch uses convolution and entropy estimates after the digit limit. |
| [CC-61](../../phase70/Shifts.md), [CC-66 §§2–3](../../phase71/Words.md) | Rational translations require time residues, then an independent phase mixture. Bounds varying the denominator, stretch or word length concern the limiting laws. |
| [CC-67](../../../NormalityChecker/Phase72Mixture.lean), [CC-68](../../phase72/Crossing.md) | CC-67 bounds finite group TV by the centered zero/one-arrival norm with error at most the remaining weight times one-jump TV. Its contraction, submass and cyclic grid results use no Ringer premise. CC-68 adds the ordinary *k* = 1000 law, shift 3⁻¹⁰⁰, phase mixing, continuous mesh and tail estimates and an exact sweep. The five **limiting** first crossings of 10, 25, 50, 70 and 80 percent occur at 158, 159, 160, 161 and 163. |

**Progression argument (Paper proof).** All fixed binary cylinder limits give weak convergence by approximation of continuous circle functions. For a fixed stride *d* ≥ 1 take simultaneous subsequential limits on all *d* residue classes. Their equal mixture is μ. Each is invariant under the *d*th power of doubling by telescoping. Since μ is ergodic for that power it is extreme, so each equals μ. This extra argument is needed even though the source phase period is one. For a shift by a unit divided by 3ʲ, *j* ≥ 1, the unshifted law on each time residue is therefore μ, and the translation phase cycles over all units. The order is 2·3ʲ⁻¹ by cubing starting from 4 − 1. On a progression of shifted starts one must use its actual subcycle.

**CC-69 is a sixth specialization.** In [Phase 74 §6](../../phase74/Results.md#6-a-signed-lambert-sum-with-balanced-bits) restrict the plus denominator to **odd squarefree** divisors. At *m* = 2ᵛ*b* with *b* odd every allowed divisor gives the same sign. Hence the factor at 2 is +1 for *v* = 0 and −1 otherwise, and the odd-prime factor is *f*. There is no zero. The minus-denominator rewrite gives weight −2 on even squarefree indices, distinct from the expanded coefficient −1 at 2. These data satisfy Definition 3.1 with the same parameters, but lie outside `Five.Case`. The marks are equiprobable ±1, giving independent positive and negative Poisson counts of mean 1/(2*k*) in every column.

With λ = 1/*k*, symmetry and atomlessness give fair bits. If *p* is the 00 mass, reflection gives the four masses (*p*, 1/2 − *p*, 1/2 − *p*, *p*). The §6.2 sign-of-cosine calculation conditions on two columns, giving 4*p* − 1 = exp(−3λ)(1 − 2 Pr(cos(π*T*/2) < 0)). The event requires |*T*| > 1 and E[*T*²] = λ/3, so *p* > 1/4. This Paper proof applies at every *k*. The [finite enclosures](../../phase74/certificates/lambert_signed_enclosure.py) cover *k* = 1 through 4 only. Conditional on the sixth aligned law the same offset and progression proofs apply, so uniform aligned ℓ-bit blocks for ℓ ≥ 2 are impossible by their first two bits. No inference to any benchmark follows.

## Negative controls and a Phase 80 test

* **Omitted offset.** For the periodic bits 01 at *k* = 2, the offset-zero sample gives zero frequency 1 and the full orbit gives 1/2. This tests the finite identity without model invariance. For an invariant model a renormalized omission can accidentally preserve the limit.
* **Changed sign.** At *m* = 4 the squarefree plus divisors 1 and 2 both contribute −1. Replacing −2 by +2 fails. The sixth row already rejects the positive sign at *m* = 2.
* **Unsupported progression.** For the shift 1/3 the phases are 1/3 and 2/3. Even starts see only 1/3. The full grid cannot be asserted on that stride, even if the background has the same law on both residues.
* **No onset from model precision.** Prepend any *H* zeros to the infinite periodic 01 string. Every limiting word probability stays fixed and known exactly. At *N* = *H* the zero-frequency error is 1/2. More generally finite prefixes preserve an entire limiting word law while delaying any test it fails on that prefix. This refutes a deduction from qualitative convergence plus even zero model error. It does not rule out an arithmetic rate for the particular CC-68 number.

### A sufficient quantitative input, still open

Here is one concrete finite test that would suffice. Put *k* = 1000, *x* the **unshifted** ordinary sum, *Q* = 3¹⁰⁰, *P* = 2·3⁹⁹ and *d* = *P*/gcd(*P*,*k*). Write *D* = 10000 and *M* = ⌊*N/k*⌋. For 0 ≤ *j* < *M* record the pair

```math
\left(j\bmod d,\ \left\lfloor 2^D\{2^{kj}x\}\right\rfloor\right).
```

**Needed estimate.** Give a computable *M₀* such that for every *M* ≥ *M₀* the empirical distribution of these pairs is within 1/1000 in total variation of the uniform residue law times the depth-*D* cell table of μ. This is a joint estimate on ten aligned base-*B* digits and the block-time residue. Marginal accuracy alone does not control a coupling. For arbitrary sampling precision one would need adjustable tolerances and depths.

**Why sufficient (Paper proof, conditional).** Couple these finite pairs with mismatch probability at most 1/1000. Draw a common uniform offset *r* < *k*. On a match the translation phase is identical and the two unshifted points belong to the same depth-*D* cell. On the model side the phase is uniform over the whole cycle since *kj* + *r* runs over *kd* consecutive times and *P* divides *kd*. Doubling invariance gives the required independent background.

For a fixed residue and offset, a translated length-*n* word can differ on a matched cell only if a boundary passes through its interior. In the aligned coordinate these boundaries are spaced by 2 raised to −(*r* + *n*) and share one translated origin. Multiplication modulo one by 2 raised to *r* + *n* maps all such straddling cells to **one** depth-(*D* − *r* − *n*) cell. A boundary on a grid edge incurs no error. Thus by invariance the unconditional model mass charged per residue and offset is at most (1 − *q*) raised to *D* − *r* − *n*. We bound the event under the model before restricting to matches.

For *n* ≤ 163 there are at least 8838 residual bits. Since exp(1/500) ≥ 501/500, the upper parity probability is at most 1001/1002. The exact checker verifies

```math
(1001/1002)^{8838}<1/4000,\qquad
1/1000+2/4000=3/2000<159613/10^8 .
```

For *N* ≥ max(4000000, 1000*M₀*) the incomplete block costs at most another 1/4000. By coupling and the reverse triangle inequality this controls the change in TV from uniform. The smallest certified gap at the five crossings and their predecessors is 0.8 − 0.79840387 = 0.00159613. Projection makes TV nondecreasing in length for the same *N* starts. Thus the estimate would certify all five sampled crossings, reading ahead through the last word. The 1/1000 hypothesis is **unproved** and is strictly a formal sufficient condition: because the residue coordinate alone has *d* = 3⁹⁹ classes, an empirical distribution of *M* pairs has TV ≥ 1 − *M*/*d* from the uniform residue law, so the hypothesis cannot hold for any *M* < 0.999·3⁹⁹ ≈ 1.7·10⁴⁷ (hence *N* ≥ 1.7·10⁵⁰), well beyond any computable sample size. A practically targetable Phase 80 estimate will therefore require a coarser statistic (such as a bounded-Lipschitz or smoothed cell distance with a coarser modulus, or a direct estimate on the word law itself). Refining the limiting sweep alone cannot supply it.

## Replay and evidence limits

On Hail, copy [the draft](Phase79LambertInterface.lean), [check.py](check.py) and [expected_output.txt](expected_output.txt) to a fresh temporary directory and run there with a prebuilt project.

```bash
set -e
work=$PWD
python3 -I -B check.py > plain
python3 -I -B -O check.py > opt
cmp expected_output.txt plain
cmp expected_output.txt opt
(cd ~/phase78-hail && ~/.elan/bin/lake env lean "$work/Phase79LambertInterface.lean")
```

On 20 December 2026 both comparisons passed with Python 3.14.4. The **Finite certificate** checks six divisor expansions through 4096, a regrouping check of scaled truncated sums through exponent 24 at *k* = 1, 2, 5, all 1114 test blocks for *k*, *n* from 1 to 4 at minimal aligned width, the negative controls and the rational budget using the copied outward bounds in [Crossing](../../phase72/Crossing.md). It does not rerun the earlier Poisson enclosures. The checker is self-contained. Lean 4.36.0 (`611c117b`) accepted all proofs in the promoted module [NormalityChecker/Phase79LambertTransfer.lean](../../../NormalityChecker/Phase79LambertTransfer.lean) (assigned to `NormalityGeneral`) with only `propext`, `Classical.choice`, `Quot.sound`. Cross-model review is not independent human peer review.
