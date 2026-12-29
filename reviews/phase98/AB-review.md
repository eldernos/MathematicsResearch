# Phase 98 Wave 3 · Independent Tracks A1–A4 and B review

**ACCEPT WITH MINOR NOTES** · 0 Blocker · 0 Major · 3 Minor

**Claim read before the source.** Fix a real tolerance *ε* with 0 < *ε* < 1, and write *I*(*ε*) for the infimum of the Bernoulli divergence *D*(*p* + *ε* ‖ *p*) over 0 < *p* < 1 − *ε*. If *I*(*ε*) < *λ*′ < *λ*, there exist a cut fraction *δ* ∈ (0, 1), a degree *K* ≥ 1 and an onset *N*₀, independent of the later horizon, base and point, such that every *N* ≥ *N*₀ admits one coefficient function on integer rows of length *r* = *N* − ⌊*δN*⌋ with the Phase 95 upper-test bounds: the retained polynomial is real and in [0, 1], the sum of absolute coefficients is at most (6*K*)^*N*, star discrepancy at most *ε* forces the polynomial to be at most exp(−2*λN*), and the zero-row coefficient is real and between exp(−*λ*′*N*) and 1. The same coefficient function serves every integer base larger than *K*. Applying that test removes the assumed upper test from the two-sided order and description-cost laws. In natural order *bⱼ* = *j* + 1, the first failing index equals the matching contiguous base range, including the values 1 and ∞. Lebesgue measure on [0, 1) is a probability with vanishing nonzero integer Fourier coefficients, so the four-range law holds for almost every *x* in [0, 1) with no remaining hypothesis. None of these statements names a constant, shrinks the tolerance with *N*, or asserts that an abstract description machine is a Turing machine.

I checked [the dispatch brief](../../docs/phase98-dispatch.md) §§ A4, B3 and B4, then translated every printed claim and Lean type from the four modules and the owner notes at clean base `b8f3ac8e69fba6b96159c0698ff18ffd3b469b8d`. Below, T, B, U and H denote `Phase98UpperTaper.lean`, `Phase98BinomialTensor.lean`, `Phase98UpperTest.lean` and `Phase98HeadlineClosures.lean`. Other Lean filenames are relative to `NormalityChecker`. Notes are relative to `notes/phase98/UpperTest`.

| Component | Verdict | Decisive check |
|---|---|---|
| A12-UpperTaper | ACCEPT | Strict parameters, real [0, 1] taper, passing-orbit leakage with equality counted as passage |
| A3-BinomialTensor | ACCEPT | Mode mass ≥ 1/(*r*+1), exact KL transfer, base-independent tensor, (6*K*)^*N* bound |
| A4-UpperTest | ACCEPT | Exact Phase 95 structure from 0 < *ε* < 1 and *I*(*ε*) < *λ*′ < *λ* |
| B12-Headlines | ACCEPT | `htaper` removed; natural-order conversion; Lebesgue law with no remaining hypothesis |
| B3-ControlsAndScope | ACCEPT | Vacuous domains, invalid lists, star versus extreme, persistence, clocks and non-claims |
| B4-OwnerReplay | ACCEPT WITH MINOR NOTES | Output hash matches; three documentation notes below |
| HailReplay | ACCEPT | Isolated LF compile, four kernel replays, exhaustive axiom audit, fail-closed negative fixture |

## Independent translation of the printed claims and Lean types

The translations below use the repository definitions, not the theorem names.

**Observations and discrepancies.** For integer *b* and real *x*, the *i*-th sample is the fractional part of *b*ⁱ *x* (`Basic.lean:15–16`). The frequency of a half-open interval [*a*, *c*) is the fraction of the first *N* samples in that interval (`Basic.lean:18–19`). Extreme discrepancy is the supremum of the absolute frequency error over 0 ≤ *a* < *c* ≤ 1 (`BinaryDiscrepancy.lean:11–13`). Star discrepancy restricts to anchored intervals [0, *c*) (`Phase93RangeCore.lean:65–66`). Star never exceeds extreme, and extreme never exceeds twice star (`Phase93RangeCore.lean:154–160`). Absolute normality means overlapping-word normality in every integer base at least 2 (`Phase93RangeCore.lean:69–70`).

**Rate.** The Bernoulli divergence is *q* log(*q*/*p*) + (1 − *q*) log((1 − *q*)/(1 − *p*)) (`Phase94FourierLower.lean:1394–1395`). The rate *I*(*r*) is the real infimum of that divergence at *q* = *p* + *r* over 0 < *p* < 1 − *r* (`Phase94FourierLower.lean:1398–1399`). For *r* ≥ 1 the index set is empty and Lean assigns the infimum the value 0 (`Phase98UpperTest.lean:101–104`).

**Upper-test structure.** `UpperTaperTestHypothesis ε lam lam'` is a single existential (`Phase95OrderIndex.lean:2578–2597`). There exist *δ* ∈ (0, 1), *K* ≥ 1 and *N*₀ such that every *N* ≥ *N*₀, with *s* = ⌊*δN*⌋ and *r* = *N* − *s*, has 1 ≤ *s*, 1 ≤ *r* and a coefficient function *α* on rows in {−*K*, …, *K*}ʳ satisfying: for every integer base *b* > *K* and every real *x*, the retained polynomial is real and in [0, 1]; the sum of absolute coefficients is at most (6*K*)^*N*; if star discrepancy at horizon *N* is at most *ε*, the real part of the polynomial is at most exp(−2 *lam* *N*); and the zero row of *α* is real, at most 1, and at least exp(−*lam*′ *N*). The retained polynomial is the finite sum of *α*(*h*) times the character of the shifted radix frequency ∑ *hᵢ b*ˢ⁺ⁱ (`Phase95OrderIndex.lean:1470–1471`, `Phase94FourierLower.lean:84–85`). The coefficient *ℓ*¹ norm sums those absolute values (`Phase95OrderIndex.lean:1474–1475`). Equality in the passage test counts as passing. The structure mentions neither a list, a measure, nor a machine.

**A1–A2, taper and leakage (`Phase98UpperTaper.lean`).** From 0 < *ε* < 1 and *I*(*ε*) < *λ*′, the parameters *p*, *τ*, *σ*, *δ*, a mean window and a leakage level *η* are chosen before the horizon (T:406–420). A continuous trapezoid on the arc [0, *p*) is compressed into [*h*, 1 − *h*] and approximated by a real trigonometric polynomial of some degree *K* ≥ 1, with values in [0, 1], mean in the chosen window, and real part at most *η* whenever the fractional part is at least *p* (T:123–193). The Bernoulli success tail on a fixed orbit sums, over retained subsets of size at least *k*, the products of the taper or its complement (T:206–209). No probability assumption is placed on the orbit. If star discrepancy is at most *ε* and *N*(*p* + *ε*) ≤ *r*(*τ* − *σ*), every admissible success pattern has at least ⌈*σr*⌉ successes outside the arc, counting equality at the cut as outside (T:240–264). Charging those successes by *η* bounds the tail by 2ʳ *η*^⌈*σr*⌉ (T:269–315).

**A3, binomial tail and tensor (`Phase98BinomialTensor.lean`).** The binomial tail is the same subset sum with success probability *p* (B:56–58). For 1 ≤ *k* < *r*, the atom at parameter *k*/*r* is maximal, hence at least 1/(*r* + 1) (B:315–383). The exact likelihood ratio transfers that atom from *k*/*r* to a mean *p*₀ ∈ (0, 1) at cost exp(−*r D*(*k*/*r* ‖ *p*₀)) (B:388–456). The zero row of the tensor coefficients equals that tail at the constant coefficient of the one-coordinate polynomial (B:835–871). The tensor expansion recovers the success tail at every integer base, including bases at most *K* (B:738–761). The row *ℓ*¹ sum is at most (2(2*K* + 1))ʳ, hence at most (6*K*)^*N* when 1 ≤ *K* and *r* ≤ *N* (B:950–972). Frequency collisions do not inflate that row bound (B:1093–1141).

**A4, constructor (`Phase98UpperTest.lean`).** From 0 < *ε* < 1 and *I*(*ε*) < *λ*′ < *λ*, the theorem returns `Phase95Order.UpperTaperTestHypothesis ε lam lam'` itself (U:42–76). The rational-triple form is the same statement after coercion (U:79–82). For *ε* ≥ 1 and *λ*′ < 2*λ* the structure is false (U:109–126). The inequalities *I*(*ε*) < *λ*′ < *λ* alone do not suffice (U:129–134).

**Trial indices, ranges and costs.** The first failing index along a list *L* is the least *j* ≥ 1 with discrepancy of *Lⱼ* strictly above *ε*, or ∞ if every trial passes (`Phase95OrderIndex.lean:82–83`). Persistence asks for failure at some length *M* ≥ *N* (`Phase95OrderIndex.lean:87–88`). The natural list is *Lⱼ* = *j* + 1 (`Phase95OrderIndex.lean:111–112`). The contiguous range is the largest *B* ≥ 1 such that every base from 2 through *B* passes, with value 1 when base 2 fails and ∞ when every base passes (`Phase93RangeCore.lean:915–916`). Persistence requires passage at every length from *N* onward (`Phase93RangeCore.lean:923–924`). The scaled observable is (log *R*(*N*))/*N*, with log ∞ = ∞ (`Phase94FourierRange.lean:477–480`). An abstract description machine is a partial function from a horizon and a bit string to a base and a step count (`Phase96DescriptionCost.lean:247–248`). A literal branch supplies a code of length bit-length plus a constant and a declared step bound (`Phase96DescriptionCost.lean:560–566`). Plain cost is the shortest program naming a failing base; timed cost also requires the declared steps to fit in the clock (`Phase96DescriptionCost.lean:416–424`, 830–864). The binary rate is *I*(*ε*) / ln 2 (`Phase96DescriptionCost.lean:1018–1019`).

**B, headline laws (`Phase98HeadlineClosures.lean`).** After the constructor, the Phase 95 trial-index law and the Phase 96 description-cost law no longer take an upper-test hypothesis (H:41–62, 68–98). The remaining premises are a probability measure, Fourier decay beating exp(−*A* √(log |*h*|)) for every *A* > 0, an injective list of bases at least 2 fixed before the full-measure set, and, for costs, a literal branch. In natural order the four ranges equal the four trial indices for every discrepancy array (H:109–128). Polynomial decay implies the subexponential hypothesis (H:185–233). Lebesgue measure restricted to [0, 1) is a probability whose nonzero integer Fourier coefficients vanish (U:87–97, H:302–310). The natural-order Lebesgue law therefore has no remaining hypothesis (H:334–348): there is one measurable set of restricted measure 1 on which every point is absolutely normal and, for every *ε* ∈ (0, 1) at once, all four ranges have scaled logarithm tending to *I*(*ε*). The timed cost conclusion is simultaneous in every clock that eventually pays for the literal copy of the first star-failing base (H:86–97). The reference machine is a Lean function whose only programs are literal copies (H:382–403).

**Quantifier order.** The list or machine is fixed first. One full-measure set then serves every point of that set and every real *ε* in (0, 1). The same point and the same set appear in all four conclusions. A list chosen after the point is outside the theorem. The limit is taken in *N* at each fixed *ε*.

## Findings and resolution tests

All three notes concern the owner documents. The Lean results are proved as written.

1. **Minor · UpperTest/README.md:109–114.** The evidence table records declaration counts only for `Phase98UpperTest` and `Phase98HeadlineClosures`. The same package also contains `Phase98UpperTaper` and `Phase98BinomialTensor`. Test: add those two modules, with public and total counts matching an exhaustive module audit.
2. **Minor · UpperTest/A3-notes.md:29.** The A3 note still describes the upper-test assembly as a later glue step. At this pin, `upperTaperTestHypothesis_of_lt` already performs that assembly. Test: rewrite the boundary paragraph so that it cites the constructor rather than a pending combination.
3. **Minor · UpperTest/Replay.md:21–27, 64–90, 402.** The replay guide builds and audits the two headline modules, and its receipt names an earlier base. The four modules under this review include the taper and tensor files, whose blobs are absent from that receipt. Test: record the current base and, if the guide is meant to cover A1–A3 as well, compile and audit those two modules by the same commands.

## Adversarial vacuity and boundary checks

**Exact constructor.** `upperTaperTestHypothesis_of_lt` returns the Phase 95 structure with its original field `exists_test`. There is no wrapper predicate, extra type class, taper oracle or discrepancy-convention change (U:42–76). The printed type in the owner replay is that structure. The rational form matches the `htaper` argument of both older laws (`Phase95OrderIndex.lean:2985–2988`, `Phase96DescriptionCost.lean:1563–1566`).

**Lebesgue law with no remaining hypothesis.** `ae_lebesgue_naturalOrder_twoSided_law` takes no argument (H:334–348). The proof installs the probability instance for `volume.restrict (Set.Ico 0 1)` (U:87–89, H:347). Restricted Lebesgue measure on [0, 1) has total mass 1. Lebesgue measure on the whole line is not a probability measure and is not used (README.md:62).

**Empty or non-probability domain.** Every decay law requires `IsProbabilityMeasure μ` (H:42, 69, 161, 238). A zero measure cannot satisfy *μ Ω* = 1. The constant-list control likewise needs a set of measure 1, hence a nonempty set on a probability (H:439–449).

**Constant or invalid list.** Along a constant list of bases at least 2, every absolutely normal point has eventual infinite star index, so the two-sided limit fails (H:425–436). No measure of total mass 1 supports the order-free star law along such a list (H:439–449). The injective list *Lⱼ* = *j* starts with base 1. In base 1 every sample equals {*x*}, star discrepancy is at least 1/2 for *N* ≥ 1, the star index is 1 whenever *ε* < 1/2, and the rate is 0 rather than *I*(*ε*) > 0 (H:452–487). The value *L*₀ is unrestricted because trials start at *j* = 1 (README.md:80).

**Noncanonical initial index.** Natural order uses *j* ≥ 1 and bases 2, 3, 4, …. The conversion theorems identify the first failing index with the contiguous range for every discrepancy array, including the endpoints 1 and ∞ (H:109–156).

**Star versus extreme.** Star discrepancy never exceeds extreme discrepancy, so a star range is at least as large as the matching extreme range (`Phase93RangeCore.lean:154–157`, 1209–1214). The four-range law states both limits separately and does not identify the two ranges (H:168–175, 339–346). The upper test itself uses star discrepancy, matching the Phase 95 field (U:67–70, `Phase95OrderIndex.lean:2593–2595`).

**Failing at *N* versus some later *M*.** Instantaneous indices and ranges use length *N*. Persistent indices and ranges require failure, or passage, at some or every length *M* ≥ *N* (`Phase95OrderIndex.lean:87–88`, `Phase93RangeCore.lean:923–924`). Both forms appear in every two-sided conclusion.

**Omitted clock charge.** The timed cost limits are asserted only after the clock eventually pays for the literal copy of the first star-failing base (H:86–97). A superlinear clock meets that premise for the reference literal machine (H:387–403). Omitting the clock premise leaves only the plain-cost limits.

**Quantifier order.** In the order-free law the list is an argument, then the set *Ω*, then the point, then every *ε* ∈ (0, 1) (H:46–52). The Lebesgue natural-order law has the same set and the same point for all four ranges and all such *ε* (H:335–346). The printed owner translation matches that order (README.md:41–47).

**Strict separation from unformalized machine claims.** `DescriptionMachine` is an arbitrary partial Lean function. `LiteralBranch` records a code length and a declared step bound. Neither asserts Turing-machine semantics, universality, or running time in the declared bound (`Phase96DescriptionCost.lean:241–246`, H:64–67, 379–381). Shrinking tolerances, late-shell counts, parametric formulae for *I*, and computable witnesses remain outside these theorems (README.md:43–47, 86–95). The taper proof gives existence of *K* and *N*₀, not a usable selector (README.md:105).

**Further controls already in Lean.** Equality at the discrepancy threshold counts as passing, matching the structure. The pre-onset witness at *N* = 5 shows that the constant-coefficient lower bound can fail before the onset (B:1182–1195). Degree *K* = 0 can violate the (6*K*)^*N* bound (B:1146–1176). For *ε* ≥ 1 every trial passes, the star index is infinite, and the formal rate is 0 (H:491–501).

## Proof-root audit

**Kernel-verified.** I read the four modules and the definitions on which their interpretation depends.

- **Taper, T:23–193.** Density of trigonometric polynomials supplies a complex approximation. Conjugate symmetrisation makes the polynomial real. Compression into [*h*, 1 − *h*] keeps the values in [0, 1] after an error of size *h*. The mean stays within the requested window of *p*. Orthogonality bounds every coefficient of the taper and of its complement by 1.
- **Leakage, T:196–315.** The full Bernoulli mass is 1. A passing star discrepancy bounds the number of retained samples inside [0, *p*) by (*p* + *ε*)*N*. The gap *N*(*p* + *ε*) ≤ *r*(*τ* − *σ*) then forces enough outside successes. Each such success contributes a factor at most *η*.
- **Parameters, T:321–478.** Continuity of the divergence produces a closed window of means and rounded thresholds still strictly below *λ*′. Leakage is chosen so that 2ʳ *η*^⌈*σr*⌉ ≤ exp(−2*λN*) once *N* ≤ 2*r*. The quadratic term of the exponential absorbs the prefactor *r* + 1.
- **Binomial transfer, B:56–681.** Adjacent binomial ratios give maximality at *k*/*r*. The mode mass is at least 1/(*r* + 1). The likelihood ratio is exact. Ceiling rounding of ⌈*τr*⌉ is absorbed by continuity in the first argument of the divergence.
- **Tensor, B:686–1085.** Complement coefficients represent 1 − *Q*. Expanding the success-tail products over the frequency box yields the retained polynomial at every base. The zero row is the binomial tail at the constant coefficient. Unit bounds on the one-coordinate coefficients give the (6*K*)^*N* estimate.
- **Assembly, U:42–82.** The constructor chooses parameters, then one taper, then the tensor coefficients at each later horizon. Those coefficients depend on *N*, and not on the base or the point. Each of the seven structure fields is filled by a named lemma from T or B.
- **Headlines, H:41–501.** The two older laws are applied to the rational constructor. Natural-order conversion uses the existing identities `trialIndex + 1 = firstBadBase` and `baseRange = firstBadBase − 1`. Polynomial decay is compared with exp(−*A* √(log |*h*|)) after a frequency threshold. Lebesgue decay is the vanishing of nonzero coefficients. The controls instantiate the omitted premises.

No theorem in this chain takes a user-supplied taper, an assumed binomial asymptotic, or an unrestricted oracle.

## Independent replay

I used a fresh isolated Linux tree on Hail, with Lean 4.36.0 at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The source was the git archive of the base commit, converted to LF so that the reviewed blobs matched the repository. Mathlib oleans were copied from an earlier checkout with the same manifest. Project modules were rebuilt from source. The four modules are not yet registered in a build unit; Lake still elaborated them as ordinary library modules.

```sh
lake build --wfail \
  NormalityChecker.Phase98UpperTaper \
  NormalityChecker.Phase98BinomialTensor \
  NormalityChecker.Phase98UpperTest \
  NormalityChecker.Phase98HeadlineClosures
lake env lean -DwarningAsError=true NormalityChecker/Phase98UpperTaper.lean
lake env lean -DwarningAsError=true NormalityChecker/Phase98BinomialTensor.lean
lake env lean -DwarningAsError=true NormalityChecker/Phase98UpperTest.lean
lake env lean -DwarningAsError=true NormalityChecker/Phase98HeadlineClosures.lean
lake env leanchecker -v NormalityChecker.Phase98UpperTaper
lake env leanchecker -v NormalityChecker.Phase98BinomialTensor
lake env leanchecker -v NormalityChecker.Phase98UpperTest
lake env leanchecker -v NormalityChecker.Phase98HeadlineClosures
```

All of those commands exited zero without warnings. Each `leanchecker` run reported replaying that individual module. Owner replay also needs `Phase98QuadraticTrace`, which was built for that consumer only.

| Module | Git blob | SHA-256 of the LF source | All declarations | Public |
|---|---|---|---:|---:|
| `Phase98UpperTaper` | `9a6f02ece658ddd784fd59fac56ab816b0df67ad` | `8bd48889444bd8833d2e6306819548aeab3b0cdb28cc1ecf68224ec81deeb580` | 25 | 7 |
| `Phase98BinomialTensor` | `b4905189b2b70db9f33c4f46adcf3de9e80adfcd` | `a62ebf5b0458a11c07cd7a6c0a5f3d9dbc047a4418be6b84d7c623f844c201d3` | 91 | 41 |
| `Phase98UpperTest` | `a95556903a98eee179ccda1a17dd7a8980f18646` | `68343cd8f7c04cc4f34d6865e87032653013fc365f8f619b18d40c1ff2fc53ee` | 10 | 8 |
| `Phase98HeadlineClosures` | `9f41d8ac2b7537b471a2f5a0e3406356f383b7ed` | `ae4d326bcf573eb65b3a4efe680782e415b15edbab1c552ac648a6e663a495ae` | 30 | 20 |

A fresh Lean command selected every constant of each module by defining-module index and ran `Lean.collectAxioms` before any visibility filter. The union of axioms was exactly `propext`, `Classical.choice` and `Quot.sound`. No `sorryAx`, `ofReduceBool`, `trustCompiler` or custom axiom occurred. The source scan found no `sorry`, `admit` or `native_decide`. Public counts exclude internal and private names: UpperTaper has 6 theorems and 1 definition; BinomialTensor has 38 theorems and 3 definitions; UpperTest has 8 theorems; HeadlineClosures has 20 theorems. The A3 note’s 41 public and 91 total counts match this audit.

`OwnerReplay.lean` exited 0. Its output SHA-256 was `372e32d851152951f6d9e7d5da6fc51be86bde5bca11e6281c56646319d93524`, matching Replay.md §7. The printed type of `upperTaperTestHypothesis_of_lt` is the Phase 95 structure. The printed type of `ae_lebesgue_naturalOrder_twoSided_law` has no remaining hypothesis and uses restricted Lebesgue measure on [0, 1). A renamed theorem was rejected as an unknown constant. An added axiom `bogus` was visible to `#print axioms` without changing the exit status, while the `#guard_msgs` comparison used in `OwnerReplay.lean` and a `collectAxioms` guard both exited nonzero. The scratch fixture was deleted afterwards.

I removed the staging tree and the negative fixture, and confirmed that both were absent. This was a separate, informed review of the pinned source by Grok 4.7. Cross-model review and Lean kernel replay are not independent human peer review.
