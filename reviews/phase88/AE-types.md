# Phase 88 A and E · Lean statement and dependency audit

**Verdict.** Both formal packages prove what their main notes claim. No mathematical defect was found.

- **E, unconditional.** One label function `jointLabels` defines one real number *X*. For that *X*, every integer base *b* ≥ 2 and every choice of words, the joint word frequencies of (*X*, *X*²) and (*X*, *X*², *X*³) are the products *b*⁻⁽ᵏ⁺ˡ⁾ and *b*⁻⁽ᵏ⁺ˡ⁺ᵐ⁾. The Fourier input covers every nonzero integer pair or triple, of any sign. No Fourier, irrationality or separation hypothesis is left in the final types.
- **A, an implication.** The finite and asymptotic discrepancy theorems have the hypotheses listed in [Lean.md](../../notes/phase88/Discrepancy/Lean.md). They do **not** mention ln 2. No Lean declaration proves the excess budget for any named constant, so the exponent 9/4 for rational logarithms remains a paper proof that uses a kernel-verified transfer.

Four documentation defects and several scope limits are listed below. One of them should be stated wherever *X* is presented: *X* agrees with ln 2 up to an error smaller than 3 to the power −3²¹⁶.

This is an AI review by source reading. Cross-model review is not independent human peer review. No Lean build, axiom print or `leanchecker` replay was run here. Those belong to the coordinator, and the kernel status above is conditional on them.

## Source pin

Commit `8c12f53f884974a9c68f0afeeef5a591ea976265`, tree `2d416302b49b42e71f6e47de6ee0d6087651d6d8`, Lean 4.36.0. All eleven modules were read in full.

| Module in `NormalityChecker/` | Blob |
| --- | --- |
| `Phase88Boxes.lean` | `3e8e41b1494f4991f61505fb3a3de6ec8a2ff252` |
| `Phase88BoxesWords.lean` | `bf870cbd8b6ed75de57da845a50d8e4668b2f45d` |
| `Phase88Discrepancy.lean` | `6e7dbbadae48267e3be89c7358eb1138af07d473` |
| `Phase88DiscrepancyControls.lean` | `15262cbfc4675989e4b56e814a8e34a6c1695d88` |
| `Phase88DiscrepancyExtraction.lean` | `948b5ddaec8329bf4e4262a52c65a301bab1ea31` |
| `Phase88DiscrepancyRate.lean` | `baeb31ba40c82956c7a61c4b8005918d74a6e173` |
| `Phase88DiscrepancyTransfer.lean` | `baa356b0bd6ac5383948cc120a7768da8a202d65` |
| `Phase88JointBin.lean` | `d8509af51a70b0481ea30c0a7f65117732628244` |
| `Phase88JointNormal.lean` | `f28fe5a9c160dc6779629757686f194f309cb797` |
| `Phase88JointResidual.lean` | `807ea96c26855a0b4bd9c266d3d648f4f8e72abd` |
| `Phase88JointWords.lean` | `5eb76a079561ea1be3d55873864cb58e139eb3ce` |

The six blobs quoted in [Assembly.md](../../notes/phase88/Joint/Assembly.md) and the three SHA-256 values quoted in the [selector note](../../notes/phase88/Joint/README.md) match these files.

## E · The computed stream

### Is it the same stream throughout?

Yes. `jointLabels : ℕ → ℕ` takes only an index. `jointLabels m` is `jointState (Nat.log 3 m + 1) m`, and `jointStable` shows that every later state keeps the label. `X` is `value jointLabels (singleLabel 0)`, with no base, frequency, box or word parameter. Every later theorem refers to this constant. `selector_words` quantifies over a real *x* only with the premise that *x* equals the displayed series, which `X_series` discharges. The Phase 87 `sqLabels` value is never substituted: the borrowed Phase 87 lemmas (`tangent_mean`, `real_mesh_small`, `cuts`, `tail_coarse`) are stated for an arbitrary past, path, label function or real slope.

The infinite sum is not a default value. `summable_oddTerm` gives summability, and `X_lower` gives *X* ≥ 2/3.

### Order of the argument

The dependency chain is acyclic.

1. `linear_fourier` has slope *c*, a nonzero integer, so |slope| ≥ 1 without any irrationality premise.
2. `linear_normal`, then `X_irrational` through `not_normalIn_rat`.
3. `slope_ne` excludes *c* + 2*dX* = 0, with *d* = 0 treated separately. `amplify` and a fixed shift give `joint_fourier`.
4. `quadratic_normal` and `quadratic_irrational` for every nonzero pair.
5. `cubic_slope_ne` applies step 4 to (2*d*, 3*e*). This gives `triple_fourier`. Irrationality of *X* alone would not suffice, as the note says.

### Clause-by-clause checks

| Item | Finding |
| --- | --- |
| Signs | `c d e : ℤ`, with the exact exclusion "some entry nonzero". The menu offsets give every value from −*K* to *K*. |
| Fixed row, all large shells | A fixed base and row enter the menu once *K* exceeds them. Multiplying the row by *b*ᵏ gives another fixed integer row, so the same argument covers small nonzero slopes. |
| Zero row | `zero_score` contributes 0 and `zero_pair` has mean tending to 1. The final hypotheses exclude it. |
| Score budget | Two forecasts of size at most 1 on at most 8*K* starts give 16*K*. The comparison with the Phase 86 budget needs width at least 3, supplied by *K* ≥ 20. |
| Tangent identities | Re-derived by hand. The true phase minus the tangent is *bⁿD*(*X* − *u*). The remainder is (*d* + *e*(*u* + 2*X*))(*u* − *X*)². |
| Replacements | `replaced_tail` holds for every pivot replacement, since both sums agree through the lower cut. No assumption on later choices is made. |
| Replacement mean | It is retained and bounded by `real_mass`, not discarded. |
| Prefixes | Grid rounding, discarded starts and the incomplete top shell are all charged. The limit runs over all *N*. |
| Words | `wordAt b k x n` reads positions *n* + 1 to *n* + *k*. Starts are 0 ≤ *n* < *N*, common to all coordinates, and overlapping occurrences count. |
| Lengths | Different lengths and length zero are allowed. Word values satisfy *v* < *b*ᵏ, with leading zeros. |
| Boxes | Half-open, 0 ≤ *a* ≤ *c* ≤ 1, degenerate boxes included. |
| Vector exclusion | `t ≠ 0` for a function on `Fin 3` is converted to "some entry nonzero" before `triple_fourier` is used. |

`Phase88Boxes` is correctly conditional: its Fourier premise is explicit, and `Phase88JointWords` supplies it. `not_pairNormalIn_self` is a valid control showing that normal marginals do not suffice.

### What "computed" means

`jointLabels` is an executable, structurally terminating `def`, and `value_tail` gives an explicit truncation bound. There is no Lean theorem stating that *X* is a computable real, and no running time. The notes say this.

**The selector makes no real choice before shell 216.** The width is max(3, ⌊∛*r*⌋)/3 rounded down, so it equals 1 for *r* < 216, where every label is 0. The finite estimates require *K* ≥ 20, that is *r* ≥ 8000. Since ln 2 is the sum of 2/(*m*3ᵐ) over all positive odd *m*, we get

```math
0 < \log 2 - X < \frac{1}{3^{216}\,3^{3^{216}-1}}.
```

The inequality on the left is strict because each full block of width at least 2 has exactly one label 0. All feasible digit calculations for *X* therefore reproduce those of ln 2 and give no evidence for the theorem. In the other direction the theorem says nothing about ln 2, because the tail that differs carries the whole construction. The note's finite certificate replaces the schedule by *K* = 4, *w* = 2, and says so, but no note states the consequence above.

## A · The discrepancy transfer

### Finite theorem

`radix_deficit_of_spaced_hits` assumes *b* ≥ 2, *N* > 0, *c* > 0, spacing at least *K*, windows [*s*(*i*), *s*(*i*) + *K*) inside the first *N* indices for *i* < *J*, and displacement at least *c* at *s*(*i*) + *K*. It concludes

```math
N(1-D_N)\ge \min\{Nc/(2b^K),\ J\lfloor K/2\rfloor\}.
```

- `radixDiscrepancy` is the two-sided supremum over 0 ≤ *a* < *c* ≤ 1. `interval_eq_arc_excess` turns either sign into a positive arc excess before the supremum is taken, so both signs are covered.
- `displacement` is the distance from (*b* − 1)*bⁿx* to the nearest integer. `displacement_eq_step` identifies it with the step from *n* to *n* + 1.
- The hit may lie at index *N* itself, because only the preceding window must be sampled. *K* = 0, *K* = 1 and *J* = 0 are allowed and give the trivial bound 0.
- Lean asks for spacing at every index of an infinite sequence *s*, although only *i* < *J* is used. A finite spaced family extends arithmetically, so the note's finite wording loses nothing.
- For *c* > 1/2 there are no hits, and the statement has content only for *J* = 0.

### Extraction and transfer

`gapExcess n e j` sums the first *j* gaps, from *n*(0) to *n*(*j*). `exists_spaced_of_gapExcess` keeps the gap that crosses *N*, allows an empty selection, and counts only hits strictly below *N*. Charged gaps are distinct because the search index increases strictly. The factor 4*C* in `radix_deficit_of_budget` follows from *E* + *C*/*d* ≤ *T*/2 and *K*/*P* ≤ *C*/*d*, with *T* = log *N* − log *P*.

### Asymptotic theorem

`eventually_radix_deficit_log_squared` has these premises and no others.

| Premise | Exact form |
| --- | --- |
| Constants | *b* ≥ 2, *c* > 0, *C* > 0, all fixed before *N* |
| Hits | An infinite strictly increasing *n* with *n*(0) > 0 and displacement at least *c* at every *n*(*j*). It need not list all hits. |
| Parameter | Eventually 0 < *d*(*N*) ≤ *N*^(1/4) |
| Budget | Eventually in *N*, for **every** *j*, the excess over *C*/*d*(*N*) is at most *E*(*d*(*N*)) |
| Cost | Eventually *E*(*d*(*N*)) + *C*/*d*(*N*) ≤ (log *N*)/4 |

The conclusion is *d*(*N*)(log *N*)²/(96*C* log *b*) ≤ *N*(1 − *D_N*) for all large *N*. This is the list in Lean.md. The constant 96 was recomputed. The onset depends on *b*, *c*, *C*, *n* and the onsets in the premises, so there is no uniformity in *b*. The more general `eventually_radix_deficit_of_budget` keeps its seven eventual conditions explicit.

The premises are not hidden forms of the conclusion, but they are substantial. The infinite hit sequence and the all-prefix budget must both come from arithmetic. [CC-79 (14)](../../notes/phase87/Visits/Frequency.md#5-packing-disjoint-waits-and-deriving-1) is stated uniformly in the prefix, for all large *d*, with *C* = 17, which is the required quantifier order. It is a paper result and was not re-proved here. The choice of *d*(*N*) giving 9/4 and 3/4 is correct and is labelled a paper deduction.

## Transitive dependencies

A source scan followed the imports of the eleven modules through 89 project modules. It found no `sorry`, `admit`, `native_decide`, `axiom` declaration, `unsafe`, `opaque`, `extern` or `implemented_by`. Word matches occurred only in comments. This is a text check, not a substitute for the axiom output.

`Phase88DiscrepancyRate` uses `import all` to reach two **private** lemmas of `Phase56ClassicalRecurrence`: `eventually_log_pow_lt_rpow` and `floor_log_bounds`. Both are elementary real estimates with no arithmetic premise. The use is sound but will break if those private names change.

## Defects

None affects a theorem.

1. **Broken display.** The first formula in the [selector note](../../notes/phase88/Joint/README.md) opens with a single dollar sign and closes with two. The definition of *X* will not render. Use a fenced `math` block.
2. **Stale scope text.** The same note still calls the simultaneous-word conversion a paper deduction, and [Boxes.md](../../notes/phase88/Joint/Boxes.md) still lists the Fourier input as remaining. `Phase88JointWords` proves both for the joint selector. Add a link to Assembly.md at each place.
3. **Unpinned replay and missing link.** Lean.md gives a hash of its audit output but not of its five sources, so the recorded replay cannot be tied to the blobs above from the note alone. The [discrepancy paper note](../../notes/phase88/Discrepancy/README.md) says it adds no Lean declarations and does not link to Lean.md.
4. **Overstated control.** The docstring of `binary_single_spike_control` says the window contributes one counted pair. The bound 1/4 it proves is the long-arc term, 8 · (1/2)/(2 · 2³). The pair term is 1 and is not the minimum. Similarly `parity_control` counts odd integers in a range, and `empty_extraction_control` states only that log 4 − log 2 ≤ log 5. These are illustrations; the general theorems carry the proof.

## Limitations and integration

- State the comparison of *X* with ln 2 next to every public description of *X*.
- The word laws are qualitative. There is no rate, no uniformity in base or length, no joint law for different bases, and nothing for *X*⁴.
- The discrepancy result bounds the gap from **maximal** discrepancy. It gives neither *D_N* → 0 nor lim sup *D_N* < 1, and no normality or benchmark change follows.
- A registry entry for A should separate the kernel-verified implication from the `Paper proof` for ln 2 and other rational logarithms. For E, `Kernel-verified` fits the pair and triple laws once the coordinator's replay passes.
- None of the eleven modules is yet in `docs/data/lean-units.toml`. `Phase56ClassicalRecurrence` sits in `NormalityGeneral`, which `NormalityClassical` does not import, so the unit for `Phase88DiscrepancyRate` needs a deliberate choice.

## Checks run here

Both finite checkers were run locally with Python in isolated mode, ordinary and `-O`. After line-ending normalization all four outputs matched the committed transcripts. The ordinary `--omit-history` control reported the expected error. The four checker and transcript hashes match the notes. These finite checks do not support any limiting claim.
