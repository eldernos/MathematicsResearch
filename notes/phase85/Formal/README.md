# Phase 85 B · Absolute normality under the permutation law

**Kernel-verified on Hail.** With probability one, **every bounded nonconstant integer pattern on the labels gives an absolutely normal real number**. The base, the bound and the entire pattern may be chosen after seeing the permutations. In particular, this holds for every single label and every nonempty proper union, including infinite unions. It also holds for the exact Phase 84 real `Ureal ω`. The underlying law is unchanged.

## Statement and scope

Use the [Phase 84 product measure](../../../NormalityChecker/Phase84ConcreteMean.lean#L255) on independent uniform permutations indexed by pairs of natural numbers. For shell *r* ≥ 0 let *N* = 3ʳ, *K* = max(1, ⌊*r*/4⌋), *w* = max(1, ⌊*K*/3⌋) and *q* = ⌊*N*/*w*⌋. Label the *N* odd indices *N* + 2*k*, 0 ≤ *k* < *N*, as follows.

* Each full block *j* < *q* uses permutation ω(*r*, *j*) of the *w* labels. It sends a label to a slot. At slot *t* the label λω is therefore the inverse permutation applied to *t*.
* Give *N* + 2(*qw* + *i*) label *i* for 0 ≤ *i* < *N* − *qw*. Extra coordinates of the product play no role. The slot at 1 has label zero.

For a pattern *c* from the natural numbers to the integers define

~~~math
X_c(\omega)=\sum_{m\ge1,\ m\ \mathrm{odd}} \frac{2c(\lambda_\omega(m))}{m3^m}.
~~~

The exact statements in [Phase85Patterns](../../../NormalityChecker/Phase85Patterns.lean#L653) use `series c ω` for this sum and `bounded H c` for ∀ *i*, |*c*(*i*)| ≤ *H*. All names below are under `NormalityChecker`.

~~~lean
Phase85Patterns.ae_patterns :
  ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ H : ℕ, ∀ c : ℕ → ℤ, bounded H c →
    (∃ i j, c i ≠ c j) → NormalIn b (series c ω)

Phase85Patterns.ae_proper_unions :
  ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ S : Set ℕ, S.Nonempty → Sᶜ.Nonempty →
    NormalIn b (series (S.indicator (fun _ => (1 : ℤ))) ω)

Phase85Patterns.ae_all_labels :
  ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → ∀ i : ℕ, NormalIn b (series (singleLabel i) ω)

Phase85Patterns.ae_absolute_Ureal :
  ∀ᵐ ω ∂law, ∀ b : ℕ, 2 ≤ b → NormalIn b (Ureal ω)
~~~

[NormalIn](../../../NormalityChecker/Basic.lean#L23) counts every overlapping start. For each positive length *k* and 0 ≤ *m* < *b*ᵏ, the first *M* shifts visit the half-open interval [*m*/*b*ᵏ, (*m*+1)/*b*ᵏ) with limiting frequency 1/*b*ᵏ. This includes leading zeroes. The [Weyl bridge](../../../NormalityChecker/Correlations.lean#L113) handles the fractional part and integer characters.

[LS-40](../../../NormalityChecker/Phase84ConcreteMean.lean#L1167) gave one Fourier limit at −1 in base 3. The [direct ternary proof](../../../NormalityChecker/Phase85Normality.lean#L477) also permits each fixed real translation, with this order of quantifiers.

~~~lean
Phase85Normality.ae_all_frequencies (x : ℝ) :
  ∀ᵐ ω ∂law, ∀ D : ℤ, D ≠ 0 →
    Tendsto (mean (fun n => phase ((D : ℝ) * ((3 : ℝ) ^ n * (Ureal ω + x))))) atTop (𝓝 0)
Phase85Normality.ae_normal_add (x : ℝ) :
  ∀ᵐ ω ∂law, NormalIn 3 (Ureal ω + x)
Phase85Normality.ae_normal_Ureal :
  ∀ᵐ ω ∂law, NormalIn 3 (Ureal ω)
~~~

One cannot interchange the real translation with the almost-sure quantifier. Taking *x* = −*Ureal*(ω) would give zero. Constant patterns are also essential exclusions. The zero pattern gives zero and the all-ones pattern restores the original odd series for ln 2. Its normality remains **Open**. No conclusion about an unchanged classical constant or a particular deterministic output follows from this law.

## Proof

**Make room for the frequency.** The old oscillatory hypothesis |*D*|9ᴷ ≤ √*N* fails for |*D*| > 1 whenever *r* is a positive multiple of four. Keep the physical blocks and both filtration cuts. For cancellation use [the inner window](../../../NormalityChecker/Phase85Normality.lean#L15) of length *L* = 2*w*. For *r* ≥ 12 we have 6*L* ≤ *r*. Eventually |*D*| ≤ 3ᴸ for each fixed integer *D*. Thus (|*D*|9ᴸ)² ≤ 3^(6*L*) ≤ *N*. For example, at *r* = 24 and *D* = 2 the old squared ratio is 4 and the new one is 4/6561. This argument covers signs and all factors of 3, with no uniform threshold in *D* asserted.

**Keep the true clock.** For radix *b* ≥ 2 use α = log(*b*)/log(3) ≥ 1/2, *y* = α*n* and *s* = ⌊*y*⌋. The [mesh lemmas](../../../NormalityChecker/Phase85Mesh.lean) put *n* in [⌈*N*/α⌉, ⌈3*N*/α⌉) exactly when *N* ≤ *s* < 3*N*. The even center *B* = 2⌊(*y* − *r*)/2⌋ agrees with the center computed from *s* in the shell. The phase uses *b*ⁿ = 3ʸ. Only the cut arithmetic uses *s*. At the lower cut max(0, *B* − 2*K*) a permutation has been exposed exactly when its first slot is at or below the cut. The upper cut *u* = *B* + *K* determines the truncated observation. Advancing 8*K* starts increases *s* by at least 4*K*, giving the requisite nesting.

On safe starts *s* ≥ *N* + *r* + 2*L* + 1, put κ = ⌊(*B* − *N*)/2⌋. The full block numbered ⌊(κ + *w* − *L*)/*w*⌋ is still fresh and all its slots are included. Its reversed indices κ − *wj* − *t* fill a length-*w* interval in [0,*L*). The slot value at each such index is exactly the physical index. The [shell estimate](../../../NormalityChecker/Phase83ShellAssembly.lean#L842) now bounds the sum of the block character moduli, charging one on excluded starts, by o(*N*) for each nonzero frequency.

**Control conditional means.** [Decomposition](../../../NormalityChecker/Phase85Patterns.lean#L102) uses injectivity of the physical slots and includes partial blocks only through *u*. The phase factors across blocks. The Phase 84 coordinate-product identity leaves the known factors fixed and averages independent unseen ones. Each factor has modulus at most one after averaging. On a safe start it suffices to bound the fresh block. For label zero the slot is uniform. For general patterns [sampling](../../../NormalityChecker/Phase85Patterns.lean#L283) converts turns to radians and applies the [permutation lemma](../../../NormalityChecker/Phase82ExposureMartingale.lean#L754). When the first *w* coefficients vary, the bound is one single-slot modulus at some 0 < |*D*| ≤ 2*H* plus √((2*H*+1)/*w*). Sum over all possible frequencies to avoid choosing a common witness across starts. Include frequency 1 so excluded starts always cost at least one in this majorant. The sum is o(*N*) by finiteness and *w* → ∞. For a fixed *D* the activation threshold may depend on |*D*|. For a fixed pattern the two unequal indices may appear arbitrarily late.

**Allow adaptive patterns.** For each *H* and *r* the finite family consists of all (2*H*+1)ʷ lists of length *w*. Every label before 3*N* is below *w*. On the large shells *u* ≤ *s*, so the decoded list gives the exact truncated observation. [Azuma concentration](../../../NormalityChecker/Phase83ShellAssembly.lean#L551) controls the centered sums for every list and every shell prefix at once. Take the countable intersections over shells, finite lists and starts for conditional means. On this event any nonconstant infinite pattern has two unequal entries, both visible eventually. The [prefix proof](../../../NormalityChecker/Phase85Patterns.lean#L454) adds the means back and stitches the shells. There is no uncountable intersection of probability-one events.

**Pass to the infinite sum.** Absolute convergence and the [tail estimate](../../../NormalityChecker/Phase85Patterns.lean#L519) use the retained factor 1/*m*. The omitted sum has modulus at most *H*/((*u*+1)3ᵘ). Since *b*ⁿ ≤ 3·3ˢ, the phase error is at most 36π*H*/3ᴷ on shells *r* ≥ 4. In the direct ternary proof it is 12π|*D*|/3ᴷ. Cesàro averaging removes these errors. The identity *M*⁻¹Σ = Σ/*M* matches the repository mean. For each nonzero integer character *D* apply the result to the pattern *Dc*, bounded by |*D*|*H* and still nonconstant. Its sum is exactly *D* times the original sum. Intersect over all natural bounds and integer bases. Finally [label_zero_iff and series_zero](../../../NormalityChecker/Phase85Patterns.lean#L703) identify the old class, including every early slot and the first slot of each nonempty remainder, term by term.

## Deterministic interface and remaining work

The separate [cube-root transfer](Deterministic.md) now treats A's actual cuts for any labelling, assuming cancellation of the true uncentered retained phases through every prefix. The following comparison concerns the earlier theorem in `Phase85Patterns`.

[normal_of_truncated](../../../NormalityChecker/Phase85Patterns.lean#L633) applies to placements on the LS-39 and Phase 84 block widths. It can be used for the LS-39 partition underlying [the field construction](../Field/README.md), subject to the limit below. Choose the mesh `radix b hb` and an outcome ω encoding those placements. For a bounded pattern, the exact remaining premise is

~~~lean
∀ D : ℤ, D ≠ 0 → Tendsto (fun M : ℕ => (M : ℂ)⁻¹ *
  ∑ n ∈ range M, stitched B (fun i => D * c i) n ω) atTop (𝓝 0)
~~~

Here `stitched` uses the raw upper cut and the shell of the integer clock. In comparing with [LS-39](../../phase84/Computable/README.md#1-schedule-and-observation-cuts), invert permutation lists written in slot order. Physical widths agree, including the first 24 shells of width one. For *r* ≥ 12 the original *K* agrees too. Writing ρ = *N* mod *w*, we have *u* ≤ 3*N* − 1 − *r* + *K* < 3*N* − 2ρ, so the upper clamp is inactive. Charge excluded starts trivially. Earlier differences are finite, including the shell-zero ternary start *n* = 2 where the raw upper cut is 3 and the clamped one is 2. The deterministic premise requires the restored actual phases through **all** prefixes. A concentration statement almost everywhere supplies no evidence for an individually selected path.

The [Phase 85 deterministic algorithm](../Efficient/README.md) has a different schedule. At shell 216 its cube-root rule gives width 2. The Phase 84 rule gives width 18, so the first block contains every label from 0 to 17. Only 0 and 1 occur anywhere in the corresponding deterministic shell. No outcome in `Om` encodes that partition. This mismatch arises before the limit premise. The deterministic selection theorem remains a **Paper proof**. See the [combined review](../../../reviews/phase85/B-review.md).

[Phase85Potential](../../../NormalityChecker/Phase85Potential.lean#L40) verifies a finite step independently. For a finite nonempty candidate set *S*, finite test set *T*, current forecasts *f* and increments *d* with sum zero over candidates for each test, define Φ(*f*) as the sum of squared moduli. Expanding real and imaginary parts cancels the linear terms. Thus

~~~math
\sum_{a\in S}\Phi(f+d_a)=|S|\Phi(f)+\sum_{a\in S}\Phi(d_a).
~~~

If each increment has modulus at most *L*, a minimizing child has potential at most Φ(*f*) + |*T*|*L*². In the notation of A, take *L* = 32*K* and one test per prefix and restriction. The increase is at most 1024 times the number of tests times *K* squared. All minimizers attain the same value, so the bound applies to the lexicographically first one. The first open integration step is to instantiate the zero-sum and increment hypotheses with the actual finite completion forecasts. The module proves neither the bit complexity nor lexicographic implementation of that search. Nonlinear images and the computable field also require separate arguments.

## Replay and provenance

The clean local dispatch was `dcde1c9b03b48c7392775475128fd01a527c7ad1`, tree `81dae210ece594f944c87769b5c52e0122e94411`, descended from receipt `3bec1c922f526f21020ea46b145328014f00f31d`. The prepared Hail checkout was `335284c8543d3f46557824cc12e7908a93dbe31f`. Both had the same original `NormalityChecker` tree `1a911d5f4c33951940d7af8b1cb8203e01c631a8`, manifest, toolchain and Lake configuration. The inherited generated documentation edits on Hail were left alone. The first ternary checkpoint was `a7377f7ee7b13791bed207be1fc878495f1e8441`.

On Hail with the Phase 84 dependencies built, run the [replay](replay.sh) from the repository root.

~~~sh
lake env bash notes/phase85/Formal/replay.sh
~~~

The script builds fresh Phase 85 objects in a temporary directory with warnings fatal and audits every imported declaration of the four modules, including generated names. Expected counts in order are 73, 59, 119 and 4. Only `propext`, `Classical.choice` and `Quot.sound` are permitted. Lean 4.36.0 on Hail passed with 255 checked and zero rejected. The replay includes explicit characters −6, −2, 2, 3 and 5, a signed pattern in base 5, the original sum in bases 2 and 10, the first slot, the shell 24 remainder, the failed old cutoff at frequency 2 and a bound-zero negative control.

The independent review replayed the four modules and checked them with `leanchecker`. The reviewed Git blob IDs at `49900a7d` are listed below.

| Module | Git blob |
| --- | --- |
| Phase85Normality | `3682e4e47f4800d00c00d5f2158012e817bf7c82` |
| Phase85Mesh | `9110f835ad395119f9f6cd3178e76c0a8283b704` |
| Phase85Patterns | `8ccfa65fcf32e186112d92afe2d6f34c068da870` |
| Phase85Potential | `ff1e8e1c5e41594609aef94f37ecaa7c32140508` |

The integrated Hail build at `6c6be766` included all four in `NormalityLogSeries` and passed the full axiom audit. The regenerated index records 92 new public theorems and lemmas. Cross-model review is not independent human peer review.
