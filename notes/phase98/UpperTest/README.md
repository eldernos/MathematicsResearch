# The upper test and the two-sided laws, proved in Lean

**Phase 98 tracks A4 and B · Kernel-verified.** Let *I*(*ε*) be the infimum of the Bernoulli divergence *D*(*p* + *ε* ‖ *p*) over 0 < *p* < 1 − *ε*. For almost every *x* in [0, 1), and for all real *ε* in (0, 1) at once, let *R*(*N*, *ε*) be the largest *B* such that every integer base from 2 to *B* has discrepancy at most *ε* on the first *N* shifts of *x*. Then

~~~math
\lim_{N\to\infty}\frac{\log R(N,\varepsilon)}{N}=I(\varepsilon).
~~~

The same limit holds for extreme and star discrepancy, and for the persistent ranges that require passage at every length from *N* onward. The Lean statement is `ae_lebesgue_naturalOrder_twoSided_law` in [`Phase98HeadlineClosures.lean`](../../../NormalityChecker/Phase98HeadlineClosures.lean). It has no hypotheses.

Phases 95 and 96 proved such laws in Lean from an assumed test, `UpperTaperTestHypothesis`. [`Phase98UpperTest.lean`](../../../NormalityChecker/Phase98UpperTest.lean) now proves that structure from 0 < *ε* < 1 and *I*(*ε*) < *λ*′ < *λ*. Its Phase 95 definition is unchanged.

[How to replay the proofs](Replay.md) · [Short consumer file](OwnerReplay.lean) · [Independent proof plan](../../../reviews/phase98/A0-blind.md) · [Taper](../../../NormalityChecker/Phase98UpperTaper.lean) · [Binomial and tensor part](../../../NormalityChecker/Phase98BinomialTensor.lean)

These theorems concern almost every point. They name no number, change no benchmark status, and give no rate for √2, π or any other constant. Kernel checking and cross-model review are not independent human peer review.

## 1. What each theorem assumes

Names in the first two rows are in `NormalityChecker.Phase98Upper`. The others are in `NormalityChecker.Phase98Headlines`.

| Lean theorem | Hypotheses that remain | Conclusion |
|---|---|---|
| `upperTaperTestHypothesis_of_lt` | 0 < *ε* < 1 and *I*(*ε*) < *λ*′ < *λ* | The Phase 95 structure, as defined there |
| `upperTaperTestHypothesis_rat` | The same, for rational triples | The exact `htaper` argument of both older laws |
| `ae_subexponential_orderFree_twoSided_trialIndex_law_uncond` | Probability measure *μ*, decay (D), list *L* injective with entries at least 2 for *j* ≥ 1 | Four trial-index limits equal *I*(*ε*) |
| `ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond` | Probability measure *μ*, decay (D) | Four contiguous base-range limits equal *I*(*ε*) |
| `ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond` | Probability measure *μ*, decay (D), a `LiteralBranch U`; for timed costs, an adequate clock | Four plain and four timed cost limits equal *I*(*ε*)/ln 2 |
| `ae_polyDecay_twoSided_laws` | Probability measure with polynomial Fourier decay | All three laws |
| `ae_lebesgue_orderFree_twoSided_law` | List as above | Order-free law on [0, 1) |
| `ae_lebesgue_naturalOrder_twoSided_law` | None | Four-range law on [0, 1) |
| `ae_lebesgue_descCost_twoSided_law` | `LiteralBranch U`, adequate clock for timed costs | Description-cost law on [0, 1) |

Decay (D) says that for every *A* > 0 there is *H* ≥ 1 with the bound below for all integers |*h*| ≥ *H*. One fixed *A* does not suffice for these theorems.

~~~math
|\widehat\mu(h)|\le \exp\left(-A\sqrt{\log |h|}\right)
~~~

The suffix `uncond` means that the upper-test hypothesis is gone. It does not mean that a theorem has no hypotheses.

## 2. Order of the quantifiers

- **Upper test.** The cut fraction *δ*, the degree *K* and the onset *N*₀ are chosen before *N*. The coefficients may depend on *N*, but one coefficient function serves every base *b* > *K* and every real *x*. Equality in the passage condition counts as passing.
- **Order law.** The measure and the list are fixed first. One full-measure set then serves all four indices and all real *ε* in (0, 1). A list chosen after *x* is not covered.
- **Prefixes, not shells.** The upper half finds a failing base among the first ⌈exp(*qN*)⌉ entries of the fixed list. It does not assert a failing base in every late shell [*H*, 2*H*), nor the count in such a shell.
- **Fixed tolerance.** The limit is taken in *N* at each fixed *ε*. Tolerances that shrink with *N* are not covered.
- **Clocks.** One set of points serves every clock *t* satisfying the clock premise at that *x* and *ε*. The premise says that, for all large *N*, *t*(*N*) is at least the machine's literal-copy bound at the first base failing the star test.

## 3. From trial indices to base ranges

In natural order the *j*-th base is *j* + 1. If base *F* is the first to fail, its trial index is *F* − 1, which is also the largest passing base. Lean proves this equality in the extended naturals for every array of discrepancies, every *N* and every *ε*:

- `baseRange_eq_trialIndex_naturalBaseList` for the ranges at length *N*;
- `persistentBaseRange_eq_persistentTrialIndex_naturalBaseList` for the ranges at all lengths from *N* onward;
- `four_baseRanges_eq_naturalOrder_trialIndices` for the four named ranges;
- `naturalOrder_endpoints` for the ends: the value is 1 exactly when base 2 fails, and infinite exactly when every base passes.

## 4. Decay and the measure

`subexponential_fourier_of_poly_decay` derives (D) from a bound *C*|*h*|^(−*σ*) with *σ* > 0 at all nonzero integers. `subexponential_fourier_of_eventual_poly_decay` needs the bound only beyond some frequency.

The Lebesgue measure used here is `volume.restrict (Set.Ico 0 1)`. `lebesgue_unitInterval_fourier_zero` proves that it is a probability measure and that its nonzero integer Fourier coefficients vanish. Lebesgue measure on the whole line is not a probability measure and is not used.

## 5. Description costs and machines

`DescriptionMachine` is an arbitrary partial Lean function returning a base and a step count. `LiteralBranch U` supplies a code of length at most a constant more than the bit length for each base, with a declared step bound. Neither notion asserts that *U* is a Turing machine, universal, or computable in the declared time.

`ae_lebesgue_referenceLiteralMachine_starCost_law` shows that the premises can be met. It treats a Lean function whose only programs are literal copies, and every clock with *t*(*N*)/*N* → ∞. It says nothing about a universal machine.

## 6. Why the premises are there

| Removed premise | Lean control | What happens |
|---|---|---|
| *ε* < 1 in the upper test | `not_upperTaperTestHypothesis_of_one_le` | For *ε* ≥ 1 the structure is false whenever *λ*′ < 2*λ* |
| *ε* < 1, with the other inequalities kept | `rate_inequalities_alone_insufficient` | At *ε* = 1, *λ*′ = 1, *λ* = 3/2 the rate inequalities hold and the structure is false |
| *ε* < 1 in the law | `tolerance_one_fails` | Every trial passes, the index is infinite, and the formal rate is 0 |
| Injectivity | `constant_list_fails`, `constant_list_law_false` | Along a constant list the star index is eventually infinite at every absolutely normal point |
| Entries at least 2 | `base_one_list_fails` | The injective list 1, 2, 3, … has star index 1 for every *ε* < 1/2, so the rate is 0 |

For *ε* ≥ 1 the infimum defining *I* runs over the empty set, and Lean assigns it the value 0. The condition *I*(*ε*) < *λ*′ is then nearly empty, which is why *ε* < 1 must be stated separately. The value *L*(0) is unrestricted because trials start at *j* = 1.

## 7. What can change in the registry

This package edits no registry entry. The table separates what the new theorems support from what they do not.

| Result | Now supported by a Lean theorem | Still outside Lean |
|---|---|---|
| [GF-663](../../phase93/Frontier/README.md) | Clause (2): the four-range law for almost every *x* in [0, 1) and all fixed *ε*. The upper bound under polynomial decay in clause (4), here as part of a two-sided law | The parametric formula and series for *I*, clause (3) on shrinking tolerances and the iterated-logarithm examples, the mixture obstruction in clause (4), the effective statements, and the original Lebesgue proof with its explicit pair bound |
| [GF-674](../../phase94/Fourier/Upper/README.md) | Clause (1): the two-sided four-range law under polynomial decay and under (D) | The explicit Fejér taper, its mean and degree formulas, failure in every late shell, and the almost-sure count there. The lower bound at one fixed decay constant was already in Lean |
| [GF-684](../../phase95/Index/README.md) | Clause (1) for one predetermined list, under Lebesgue measure and under (D). The upper half is no longer conditional | One set for countably many lists (a short countable intersection, not stated in Lean), the scaling for lists with repetitions, and the nonnested and adaptive menus |
| [GF-694](../../phase96/Description/README.md) | Clause (1): both cost limits for every abstract machine with a literal branch, without the upper-test hypothesis | A universal machine, bounded cost at computable reals, the Lebesgue windows of clause (2), prefix-free codes, and the certification bounds of clause (3) |

GF-663 is currently labelled a paper proof. GF-674, GF-684 and GF-694 are already labelled Lean-supported paper proofs, and each keeps clauses that only the paper proves. None of the four can be relabelled as wholly kernel-verified.

**Active papers.** The private drafts were not opened for this package. A draft may cite the Lean theorems for a statement that matches a row of §1, with its fixed tolerance, fixed list and measure. Claims about shrinking tolerances, entropy formulas, computable witnesses, singular examples, universal machines or running times need their own evidence. Comparing each printed theorem with its Lean type is still to be done.

## 8. How the upper test is proved

1. `exists_upper_taper_params` chooses the arc length *p*, the thresholds, the leakage level and the onset, using *I*(*ε*) < *λ*′.
2. `exists_real_trig_taper` supplies a real trigonometric polynomial with values in [0, 1], small off the arc, with mean near *p*.
3. `tailTensorCoeffs` expands the event of at least *k* successes among the retained times. The expansion is exact at every base, and `retainedUpperL1_tailTensorCoeffs_le` bounds the coefficients by (6*K*)^*N*.
4. `bernoulliTail_real_bounds_and_passing_leakage` bounds the test at every passing orbit, without any probability assumption on the orbit.
5. `binomTail_ge_inv_succ_mul_exp_neg_kl` bounds the constant coefficient from below.

The polynomial comes from density of trigonometric polynomials. The proof therefore gives existence, not a usable value of *K* or *N*₀, and it supports no computable selector.

## 9. Evidence

| Module | Public declarations | All declarations | Axioms used |
|---|---|---|---|
| `NormalityChecker.Phase98UpperTest` | 8 | 10 | `propext`, `Classical.choice`, `Quot.sound` |
| `NormalityChecker.Phase98HeadlineClosures` | 20 | 30 | The same three |

Both modules compile with warnings as errors, and `leanchecker` replays each one. Neither is registered in a build unit yet, so the repository-wide audit does not include them until integration. The commands, the transcript and the negative tests are in [Replay.md](Replay.md).
