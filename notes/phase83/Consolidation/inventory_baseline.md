# Phase 83 Wave 1 · Package H starting-state inventory

**Frozen base:** `eca1a074bcfb61366b5fab529272bad5f64ad726`, tree `074404c384b5f84be40290abbc08c6943f22f9a9`. **Comparison tag:** `research-phase77` = `48c368852ae5cb5ae2f9336eab583d2d94b0880f`. **Phase 78 starting commit:** `7823139193cb44a1836ba78dd343b43c3e3334b5`, the post-documentation-audit revision named by `docs/research-roadmap.md`.

This is a Wave 1 inventory only. It admits no Phase 83 result and proposes no Phase 84 agenda. Counts are computed from Git objects, every `docs/registry/*.toml` except the manuscript table `papers.toml`, `docs/atlas/barriers.toml`, both benchmark TOML files, `docs/data/phases.toml`, and `docs/data/declarations.json`. `check_inventory_baseline.py` verifies every numerical table below; `expected_output.txt` is its complete 148-line report. Registry status `lean`, `lean+paper`, and `paper` are abbreviated **KV**, **LSP**, and **PP** below. No cross-model review is independent human peer review, and no finite statistic is asymptotic evidence.

## 1. Exact starting-state totals

| Measure | `research-phase77` | Phase 78 start `78231391` | Phase 82 close `eca1a074` | Change, Phase 78–82 |
| --- | ---: | ---: | ---: | ---: |
| Registered results | 797 | 797 | 835 | +38 |
| Active / withdrawn results | 797 / 0 | 797 / 0 | 835 / 0 | +38 / 0 |
| Result status: KV | 152 | 152 | 153 | +1 |
| Result status: LSP | 193 | 193 | 214 | +21 |
| Result status: PP | 432 | 432 | 448 | +16 |
| Result status: finite certificate | 20 | 20 | 20 | 0 |
| Barriers | 309 | 309 | 329 | +20 |
| Lean modules under `NormalityChecker/` | 379 | 379 | 394 | +15 |
| Public named theorems/lemmas in `declarations.json` | 5,336 | 5,336 | 5,558 | +222 |

At HEAD, seven Lean build units assign 394 unique modules, exactly matching the Git tree after normalizing `Analysis/Weyl.lean` to `Analysis.Weyl`. The tag predates `docs/data/lean-units.toml`; its 379 modules are therefore counted directly from `git ls-tree`, not inferred from a later manifest. Declaration counts mean the manifest's named public theorem/lemma universe, not source-audit counts discussed in §9.

### Phase 73–77 bridge

The bridge contains **20 results** (16 KV, 1 LSP, 3 PP), **30 Lean modules**, and **BA-309**. It is present at the tag. The after-Phase-77 review covers 26 consolidation commits and no benchmark status move.

| Phase | Registered results | Evidence split | New modules |
| --- | --- | --- | ---: |
| 73 | GF-580, GF-581 | 1 KV, 1 LSP | 7 |
| 74 | LS-11, CC-69, GF-582, GF-583, GF-584 | 4 KV, 1 PP | 5 |
| 75 | LS-12, LS-13, LS-14, GF-585 | 3 KV, 1 PP | 6 |
| 76 | LS-15, LS-16, LS-17, LS-18, CC-70 | 4 KV, 1 PP | 7 |
| 77 | LS-19, LS-20, GF-586, GF-587 | 4 KV | 5 |
| **Total** | **20** | **16 KV, 1 LSP, 3 PP** | **30** |

### Phase 78–82 totals by phase

| Phase | Results | Evidence split | Modules | Manifest declarations | New barriers |
| --- | ---: | --- | ---: | ---: | --- |
| 78 | 6 | 3 LSP, 3 PP | 2 | 29 | BA-310–311 |
| 79 | 6 | 1 KV, 3 LSP, 2 PP | 3 | 34 | BA-312–314 |
| 80 | 9 | 5 LSP, 4 PP | 3 | 45 | BA-315–319 |
| 81 | 8 | 7 LSP, 1 PP | 4 | 34 | BA-320–324 |
| 82 | 9 | 3 LSP, 6 PP | 3 | 80 | BA-325–329 |
| **Total** | **38** | **1 KV, 21 LSP, 16 PP** | **15** | **222** | **20** |

The per-module manifest counts are: Phase78Multipliers 21, Phase78PrimeBlocks 8; Phase79GridRuns 16, Phase79LambertTransfer 6, Phase79TailsTransfer 12; Phase80LambertObservables 5, Phase80PrimeOrder 6, Phase80SelectorWindow 34; Phase81AnalyticDeform 9, Phase81BlockPartitions 17, Phase81JointTails 4, Phase81RatesTransfer 4; Phase82ExposureMartingale 43, Phase82Extensions 16, Phase82MovingWindow 21.

## 2. Complete Phase 78–82 registration and direct dependency table

`depends_on` is reproduced exactly. There are **65 edges**: 43 within the 38 new results and 22 to prior results. Six entries have no `depends_on` field: GF-589, GF-590, GF-591, GF-594, GF-599, CC-71. The graph is acyclic. The new entries carry zero `improves`, `specializes`, or `formalizes` edges; `related` is not treated as a proof dependency. “Lean” counts the declaration links explicitly listed in that result's registry row, not all declarations in its module.

| Phase | ID and registered title | Evidence | Lean | Direct `depends_on` |
| --- | --- | --- | ---: | --- |
| 78 | GF-588 · Joint Pell grid countermodel, two-cut incompatibility and shifted-cut mean test | PP | 0 | GF-571, GF-573, GF-574, GF-576 |
| 78 | GF-589 · Uniform count of exceptional multipliers in every translated interval | LSP | 8 | — |
| 78 | GF-590 · Normality of concatenated reciprocal-prime blocks and exponential-collision converse | LSP | 5 | — |
| 78 | GF-591 · Shifted reciprocal-prime blocks: nonnormality in every base at least three | LSP | 3 | — |
| 78 | LS-21 · Binary steering obstruction for thin logarithm partitions | PP | 0 | LS-16, LS-19 |
| 78 | LS-22 · Growing-gap thin repair and limitation of size-only obstructions | PP | 0 | LS-19 |
| 79 | GF-592 · Adjacent shifted-Pell gaps, nine-trit finite digit-2 form, and 1/(12q) grid rigidity | PP | 0 | GF-576, GF-588 |
| 79 | GF-593 · Symmetric conditional transfer between the reciprocal-prime sum and discarded tails, and shortened binary transfer | LSP | 12 | GF-591 |
| 79 | GF-594 · Greedy β-expansion zero-run window, sharp reflection height factor, family obstructions and non-integer failure of GF-589 | PP | 0 | — |
| 79 | LS-23 · Refutation of Q79 via universal admissible image and terminating rapid-decay counterexample, with Ω(log log X) selection cost | LSP | 8 | LS-12, LS-22 |
| 79 | LS-24 · Uniform normality under sparse ternary perturbations and o(X) digit-mass criterion | LSP | 8 | LS-12 |
| 79 | CC-71 · Explicit cellwise aligned-to-overlapping binary word transfer interface for Lambert series | KV | 6 | — |
| 80 | LS-25 · Uniform base-3 and powers-of-3 normality over any compact zero-box-dimension background via one zero-density selector | LSP | 8 | LS-12, LS-23 |
| 80 | LS-26 · All-integer-bases moving-window uniform zero-density selector and effectivity dichotomy for compact zero-box-dimension backgrounds | LSP | 5 | LS-25 |
| 80 | LS-27 · Selection-cost laws for {0}, Q + Z, C_gamma and the LS-22 residual image, A-route floors, and carry-over thin grouping | PP | 0 | LS-22, LS-23, LS-24, LS-25, LS-26 |
| 80 | GF-595 · Almost-sure absolute normality of continuing reciprocal-prime sums under full and sqrt-prefix intra-class permutations | LSP | 5 | GF-590 |
| 80 | GF-596 · Full-length binary prime-block gap-excess identity, 1/log 2 threshold audit, and conditional binary nonnormality of T_2 | LSP | 1 | GF-591, GF-593 |
| 80 | GF-597 · Matched-height radical bases: counting exponent 2, Farey-neighbour impossibility for powers, Liouville separation and reflection disambiguation | PP | 0 | GF-594 |
| 80 | GF-598 · Golden-mean greedy shift: exact Parry cylinder masses, non-commutation, naive GF-589 refutation and restricted separation analogues | PP | 0 | GF-594 |
| 80 | GF-599 · Wallis–exponential Cauchy-product deformation for pi/e: sharp coefficient laws, super-exponential reduced denominators and infinite-monodromy exclusion | PP | 0 | — |
| 80 | CC-72 · Effective Lambert observable ledgers, universal word-TV and W_1 floors, coarse-modulus aliasing, and strided CC-71 transfer for CC-69 | LSP | 5 | CC-68, CC-69, CC-71 |
| 81 | LS-28 · One-slot-per-block moving-window selector: Θ(X/log X) cost on C_gamma and o(X/L) conditional second-moment cost on Psi in all bases | LSP | 4 | LS-25, LS-26, LS-27 |
| 81 | LS-29 · Uniform-density-zero block-permutation partition normal on every proper union, bounded nonconstant pattern, and finite joint tuple in all bases | LSP | 11 | LS-28 |
| 81 | GF-600 · Prefix-pool prime permutations: exact 1 − α cylinder and dimension collapse, multi-radix finite-state lower bound, and classwise Haar skew | LSP | 5 | GF-595 |
| 81 | GF-601 · Joint base-b digit tails: equivalence of Q-linear independence, infinite torus projections, and density-one d-fold sumset dilations | LSP | 1 | GF-560 |
| 81 | GF-602 · Ternary Stoneham α(2, 3) (EOP-01): mode-1 finite pair-defect inequalities, bounded-gap section criterion, and shifted-start control | LSP | 3 | GF-416, GF-417, ST-10 |
| 81 | GF-603 · Exact nonsquare Liouville exponent 3, Tribonacci Pisot shift separation T1–T3, golden-mean 1/(7Q³) upgrade, and dossiers for BC-14, BC-15, BC-19, BC-20 | PP | 0 | GF-501, GF-597, GF-598 |
| 81 | GF-604 · Arbitrary-order Wallis–exponential deformations of pi/e: falling-factorial diagonal, sharp r + 1/2 weight exponent, differential order, and 2/3-adic branches | LSP | 9 | GF-599 |
| 81 | CC-73 · Feasible synthetic Lambert onset below 10¹² via pushed score-TV transfer and primary-source Ding–Li–Zhang prime-gap doubling | LSP | 4 | CC-72, GF-596 |
| 82 | LS-30 · Simultaneous transcendence, class-sum algebraic independence, and exact affine-rank classification of adaptive bounded patterns on one log-2 partition | LSP | 5 | LS-29 |
| 82 | LS-31 · Simultaneous all-base absolute normality of polynomials, rational functions off poles, and joint tuples on one log-2 partition under schedule (S) | LSP | 9 | LS-28, LS-29 |
| 82 | LS-32 · Sub-(X/L) linear partition costs O(X/(L(ln L)^theta)) on grouped images via chunk-variance exponential-moment concentration under slower-width schedule (S') | LSP | 6 | LS-22, LS-28, LS-29 |
| 82 | GF-605 · Explicit finite-horizon joint torus coverage, cubic power-tuple window theorem, and O(1/log M) exceptional multiplier density in every fixed dimension | PP | 0 | GF-601 |
| 82 | GF-606 · Balanced ternary weight equivalence, O(3^(-L/96)) free-antecedent rarity, and fixed-depth shifted-start obstruction for ternary Stoneham outer pairs | PP | 0 | GF-417, GF-602, ST-10 |
| 82 | GF-607 · Eventual half-prefix prime-pool Fourier contraction, K(1/2) escape, decoupled dimension-1/2 control, and conditional base-2 normality of permuted prime reciprocals | PP | 0 | GF-595, GF-600 |
| 82 | GF-608 · General degree-d Pisot-free greedy-orbit separation 1/(C Q^(2d-1)), exact cubic Liouville exponent 3, and primary-source dossiers for BC-14, BC-15, BC-19, BC-20 | PP | 0 | GF-501, GF-597, GF-598, GF-603 |
| 82 | GF-609 · Exact 3-adic partial-sum branch hitting criterion and low-degree Padé approximation audit for pi/e and Wallis-exponential deformations | PP | 0 | GF-599, GF-604 |
| 82 | CC-74 · Primary-source verification of Ringer v1, Ding-Li-Zhang v2, and OpenAI2026, two-point barrier for pushed Lambert onsets, and prime-subseries notation audit | PP | 0 | CC-73, GF-36, GF-596 |

### Barrier registrations

| Phase | Barrier | Evidence | Registered result links |
| --- | --- | --- | --- |
| 78 | BA-310 · Joint Pell grid marginals, fixed projections and two-coefficient separation still permit offset-0 avoidance | PP | GF-588 |
| 78 | BA-311 · Birth positions and the three steering size inequalities cannot refute thin normal partitions at density zero | PP | LS-21, LS-22 |
| 79 | BA-312 · Grid rigidity and update-only Pell controls supply no signed upper bound for ternary recurrence | PP | GF-592 |
| 79 | BA-313 · Pre-committed compact zero-box-dimension backgrounds refute uniform log* selection and force Ω(log log X) cost | LSP | LS-23, LS-24 |
| 79 | BA-314 · Qualitative Lambert convergence gives no computable sampling onset and integer-base multiplier separation fails at irrational bases | PP | CC-71, GF-594 |
| 80 | BA-315 · Effectivity obstruction, A-route selection-cost floors, and thin-layout entropy/circularity barriers | PP | LS-26, LS-27 |
| 80 | BA-316 · Decoupled moving-offset obstruction for natural prime order and zero-density limit of bounded record-gap clusters and single primorial progressions | LSP | GF-595, GF-596 |
| 80 | BA-317 · Farey-neighbour impossibility for positive powers, Liouville square-approximation separation, and golden-mean failure of naive GF-589 | PP | GF-597, GF-598 |
| 80 | BA-318 · Representation-dependent coefficient asymptotics, super-exponential reduced denominators and infinite monodromy for pi/e | PP | GF-599 |
| 80 | BA-319 · Universal word-TV and W_1 sample-size floors, coarse-modulus aliasing, c-bit collapse and non-divisor stride obstructions for Lambert crossings | LSP | CC-72 |
| 81 | BA-320 · B-law Ω(X/ln X) method floor, diagonal ln 2 obstruction to pattern-uniform convergence, and wider-block cancellation failure outside W_n | LSP | LS-28, LS-29 |
| 81 | BA-321 · Exact 1 − α prime-prefix dimension collapse, high-dimension nonnormal witnesses, and full-sequence midpoint skew (2/3 ≠ 1/2) of classwise Haar offsets | LSP | GF-600 |
| 81 | BA-322 · d-summand sharpness for joint digit tails and shifted-start cancellation collapse on ternary Stoneham sections | LSP | GF-601, GF-602 |
| 81 | BA-323 · Tribonacci 4-cycle linear-threshold refutation, threshold-only run-transfer counterexample, and Waldschmidt log log q finite-μ obstruction for e^π and 2^(√2) | PP | GF-603 |
| 81 | BA-324 · Raw cell-TV (≥ 0.050679) and calibrated W_1 obstructions below 10¹², delayed-orbit onset barrier, Ringer v1 non-effective resonant scope, and ½δ₀ + ½λ refutation of D⁻(T₂; 2) = 1 | LSP | CC-73 |
| 82 | BA-325 · Non-effectivity of almost-sure algebraic-independence partitions, adaptive post-sampled field obstruction, and P(R) frozen-intercept failure | LSP | LS-30, LS-31 |
| 82 | BA-326 · Slower-width (S') endpoint floor ω(X/(L ln L)) at θ = 1, (S)-vs-(S') incompatibility on Ψ, and C_γ non-improvement under (S') | PP | LS-32 |
| 82 | BA-327 · Zero-prefix obstruction to uniform joint-tail horizons, sparse-axis d-summand necessity, and fixed-depth shifted-start clipped-prefix failure for ternary Stoneham | PP | GF-605, GF-606 |
| 82 | BA-328 · K(1/2) escape witness, decoupled pool-boundary-uniform Control A2 (dim_FS = 1/2), and finite-lag near-cancellation for half-prefix permuted prime reciprocals | PP | GF-607 |
| 82 | BA-329 · Height-parameter log log q obstruction for e^π and 2^√2, Bruiltet threshold gap for Γ(1/4) and Γ(1/3), and one-point additive 1/1458 / two-point barrier for pushed Lambert onsets | PP | GF-608, GF-609, CC-74 |

### Withdrawals, evidence changes, and the Phase 82 erratum

There are **zero withdrawals and zero registry evidence-label changes**, whether measured from the tag or from the Phase 78 start. No pre-existing result registered at `78231391` changed status through `eca1a074`.

The sole active-registry cleanup is the Phase 82 `BC-24` erratum. Comparing Phase 81 registration commit `2fd07ee0d856aaa616aa06da14f5667692593eb5` with HEAD:

- **CC-73:** only `scope` changed. It now distinguishes the auxiliary reciprocal-prime subseries P₂^prime = Σ 1/(p·2ᵖ), which is not in BC-01–BC-50, from BC-24 = π/(3√3) and BC-32 = Σ p(n)2⁻ⁿ. Evidence stays LSP.
- **BA-324:** only `benchmarks` changed, deleting the erroneous BC-24 link and retaining BC-37, BC-38, BC-39. Evidence stays “Lean-supported paper proof.”
- `notes/phase81/Rates/README.md`, `notes/phase81/Results.md`, and `reviews/phase81/Verification.md` are preserved historical records, with the correction recorded in `notes/phase82/Results.md` §2. This is not a withdrawal and changes no benchmark status.

## 3. Exact benchmark diff

The checked status/evidence fields are `full_normality`, `simple_normality`, `disjunctivity`, `discrepancy_status`, `digit_frequency_status`, `barrier_status`, and `evidence`. A `registry_ids` addition is only a link.

### Phase 78–82: zero status changes

From `78231391` to `eca1a074`, **all 50 constants and all 27 arithmetic families have identical values in every status/evidence field**. Arithmetic-family TOML is completely unchanged. Exactly 15 classical rows gained the following links:

| Constant | Added `registry_ids` | Status consequence |
| --- | --- | --- |
| BC-01 | GF-588, GF-592 | none |
| BC-04 | GF-598, GF-603, GF-608 | none |
| BC-05 | GF-605 | none |
| BC-06 | GF-608 | none |
| BC-08 | GF-599, GF-604, GF-609 | none |
| BC-09 | LS-29, LS-30, LS-31, LS-32 | none |
| BC-14 | GF-603, GF-608 | none |
| BC-15 | GF-603, GF-608 | none |
| BC-16 | GF-599, GF-604, GF-609 | none |
| BC-19 | GF-603, GF-608 | none |
| BC-20 | GF-603, GF-608 | none |
| BC-37 | CC-74 | none |
| BC-38 | CC-74 | none |
| BC-39 | CC-74 | none |
| BC-49 | GF-602, GF-606 | none |

In particular, BC-24 itself did not change at all. The Phase 81 cleanup removed a wrong barrier cross-reference; it did not edit BC-24's benchmark row or any status.

### Full tag-to-HEAD separation

The wider tag-to-HEAD interval includes the documentation audit before Phase 78. Only two status fields changed in that wider interval, both **before** the Phase 78 start:

- BC-12 `barrier_status`: `no_barrier_recorded` → `barrier_proved` (BA-116/GF-243, with a notes clarification).
- BC-36 `barrier_status`: `no_barrier_recorded` → `barrier_proved` (with a notes clarification).

No full-normality, simple-normality, disjunctivity, discrepancy, digit-frequency, or evidence value changed anywhere in BC-01–BC-50. Six further rows changed notes: BC-10, BC-11, BC-13, BC-17, BC-24, BC-26. Of the 50 rows, 34 had link-only edits, eight were byte-for-byte unchanged, two had the barrier changes just named, and six had notes/link edits. The following table partitions all added links between that pre-Phase-78 documentation backfill and Phase 78–82. The checker recomputes each partition from the three snapshots.

| ID | Documentation links | Phase 78–82 links | Other changed fields | ID | Documentation links | Phase 78–82 links | Other changed fields |
| --- | ---: | ---: | --- | --- | ---: | ---: | --- |
| BC-01 | 42 | 2 | — | BC-26 | 3 | 0 | notes |
| BC-02 | 10 | 0 | — | BC-27 | 2 | 0 | — |
| BC-03 | 19 | 0 | — | BC-28 | 1 | 0 | — |
| BC-04 | 39 | 3 | — | BC-29 | 1 | 0 | — |
| BC-05 | 6 | 1 | — | BC-30 | 3 | 0 | — |
| BC-06 | 5 | 1 | — | BC-33 | 4 | 0 | — |
| BC-07 | 6 | 0 | — | BC-34 | 2 | 0 | — |
| BC-08 | 25 | 3 | — | BC-36 | 0 | 0 | notes, barrier_status |
| BC-09 | 30 | 4 | — | BC-37 | 0 | 1 | — |
| BC-10 | 3 | 0 | notes | BC-38 | 0 | 1 | — |
| BC-11 | 1 | 0 | notes | BC-39 | 0 | 1 | — |
| BC-12 | 0 | 0 | notes, barrier_status | BC-40 | 2 | 0 | — |
| BC-13 | 0 | 0 | notes | BC-41 | 2 | 0 | — |
| BC-14 | 0 | 2 | — | BC-42 | 1 | 0 | — |
| BC-15 | 0 | 2 | — | BC-44 | 1 | 0 | — |
| BC-16 | 29 | 3 | — | BC-45 | 5 | 0 | — |
| BC-17 | 0 | 0 | notes | BC-46 | 2 | 0 | — |
| BC-19 | 0 | 2 | — | BC-48 | 1 | 0 | — |
| BC-20 | 0 | 2 | — | BC-49 | 9 | 2 | — |
| BC-22 | 1 | 0 | — | BC-50 | 1 | 0 | — |
| BC-24 | 2 | 0 | notes |  |  |  |  |
| BC-25 | 2 | 0 | — |  |  |  |  |

BC-18, BC-21, BC-23, BC-31, BC-32, BC-35, BC-43, BC-47 are the eight unchanged rows. For arithmetic families, the only tag-to-HEAD edits are documentation links: BF-01 +10, BF-03 +1, BF-04 +1, BF-06 +11, BF-08 +4, BF-18 +2, BF-21 +5, BF-22 +50, BF-23 +31, BF-24 +15, BF-26 +2. The other 16 families are unchanged. Every family status is identical at both endpoints and at the Phase 78 start.

### Controls versus intrinsic classical inputs

The 38 registrations are not 38 advances on the fixed classical roster. LS-21–LS-32 construct selected subsums/partitions of the logarithm terms, not digit laws of unchanged ln 2. GF-590–GF-596, GF-600, and GF-607 concern constructed reciprocal-prime concatenations/permutations and explicit controls, not the Copeland–Erdős decimal. CC-73's onset N₀ = 5×10¹⁰ is for a synthetic i.i.d.-block model; no unconditional arithmetic onset follows. GF-596, CC-73, and CC-74 have strictly conditional consequences on unrefereed inputs. GF-602/GF-606 reduce the ternary Stoneham problem to section-energy or balanced-weight conditions and analyze free antecedents; EOP-01 remains Open.

Intrinsic arithmetic is instead present in GF-588/GF-592 (limitations for the actual Pell route to √2), GF-599/GF-604/GF-609 (representation and approximation limitations for π/e), GF-601/GF-605 (general joint-tail bounds, including the cubic tuple of BC-05), and GF-603/GF-608 (explicit transition/run/dossier bounds for BC-04, BC-06, BC-14, BC-15, BC-19, BC-20). These outcomes justify links and limitations, not normality promotions. The benchmark histogram confirms that 34 of the 50 constants still have open entry-level full normality and 33 still have open entry-level discrepancy at HEAD.

## 4. Progression ledger for the six tracks and dormant lines

| Track or line | Phase 78 | Phase 79 | Phase 80 | Phase 81 | Phase 82 | State at `eca1a074` |
| --- | --- | --- | --- | --- | --- | --- |
| **1 · Recurrence wall** | GF-588/BA-310 gives the joint Pell countermodel and two-cut incompatibility; no late genuine-orbit success. | GF-592/BA-312 proves grid rigidity and the adjacent-gap limitation. The two-phase stop rule fires. | No new registration; pause retained. | Pause retained. | Pause retained. | **Paused, not solved.** Reopen only with new initialized arithmetic giving an unconditional arbitrarily late sign/coordinate success. |
| **2 · Selection and partitions** | LS-21 steering obstruction; LS-22 growing-gap repair and size-only barrier. | LS-23 refutes Q79 and forces Ω(log log X); LS-24 proves the o(X) digit-mass criterion. | LS-25/26 one zero-density selector for compact zero-box backgrounds; LS-27 cost laws and effectivity floors. | LS-28 one-slot moving-block selector; LS-29 one density-zero partition for proper unions, bounded patterns, and finite joint tuples. | LS-30 algebraic independence/rank; LS-31 polynomial/rational normality; LS-32 slower-width costs. | **Main momentum line.** All-base simultaneous results are proved for constructed sums; all-thin log* all-unions and unchanged ln 2 remain open. |
| **3 · Stoneham beyond base 2** | No registration. | No registration. | No registration. | GF-602/BA-322 gives mode-1 inequalities, a bounded-gap section criterion, and shifted-start failure. | GF-606/BA-327 gives balanced-weight equivalence and free-antecedent rarity; the initialized seed is still missing. | **Active reduction, unresolved target.** Ternary α₂,₃ normality (EOP-01) remains open. |
| **3 dormant · Stoneham product BC-50** | No registration on ST-35/GF-276 plateau residues. | None. | None. | None. | None. | **Dormant.** The exact 4/11 zero-slack plateau-residue question is untouched in Phases 78–82. |
| **4 · Lambert dependency and rates** | — | CC-71 formalizes the aligned/overlapping interface; BA-314 blocks a computable onset from qualitative convergence. | CC-72/BA-319 adds effective observable ledgers, TV/W₁ floors, aliasing controls, and strided transfer. | CC-73/BA-324 gets a synthetic onset and conditional DLZ doubling. | CC-74/BA-329 verifies primary versions and gives the 1/1458 and progression-scale barriers; BC-24 cleanup. | **Consolidate conditionally.** Ringer and DLZ remain provisional; no unconditional finite arithmetic onset. |
| **5 · Coverage, primes, bases, analytic images** | GF-589 multiplier counts; GF-590/591 normal versus nonnormal reciprocal-prime placements. | GF-593 conditional tail transfer; GF-594 algebraic-base study. | GF-595/596 prime order and full binary gap; GF-597/598 radical/Parry bases; GF-599 π/e exclusion. | GF-600 prefix-pool collapse; GF-601 joint tails; GF-603 exact μ_sq and four dossiers; GF-604 higher-order deformations. | GF-605 O(1/log M) joint-tail coverage; GF-607 half-prefix contraction/control; GF-608 degree-d and cubic exponents plus primary dossiers; GF-609 3-adic branches. | **Broad intrinsic/support progress, no roster status promotion.** Natural prime order, unconditional U₂ dimension >1/2, and several classical finite-μ questions remain open. |
| **5 dormant · Modular BF-13/BF-14** | No registration. | None. | None. | None. | None. | **Dormant.** No K₂ decision for E₂⁴ or P₂ and no resolution of the N√(log N) support-width obstacle. |
| **6 · Formalization where labels change** | 2 modules, 29 manifest declarations. | 3 modules, 34 declarations; CC-71 is the only new KV result. | 3 modules, 45 declarations. | 4 modules, 34 declarations. | 3 modules, 80 declarations. | **Consolidate and reconcile counts.** No new registrations for GF-322, GF-442, GF-575, GF-566, GF-578, GF-579, or the 729-edge GF-581 table. The Phase 46 coverage inventory remains historical. |

## 5. Selection lineage: posted results through LS-23–LS-32

The December posted corpus establishes LS-12/13/14 (log* selection, unequal forms, and an adversarial-background converse) and LS-15/16 (one partition for all proper unions and a separate all-thin partition for finite forms). LS-19 is a later alternative, not an erratum: every class is thin, but arbitrary oscillation on the residual label subsequence is not covered. LS-21/22 then supplies the steering obstruction and growing-gap repair. The following progression uses exact registry quantifiers and budgets.

| Result | Simultaneous parameters and conclusion | Budget or cost | Formal coverage versus paper assembly |
| --- | --- | --- | --- |
| LS-23 | Universal admissible image and a fixed rapid-decay binary subsum set defeat Q79; one selector cannot serve every compact zero-box set at log* cost. | Ω(log log X) on the exhibited C_γ. | 8 registry Lean links: grid digits, frequency, scale/slot bounds. Compactness, infinite cancellation, and cost lower bound are on paper. |
| LS-24 | One LS-12 selector serves ℚ + 𝒵 uniformly in every base 3ᵗ, including zero-o(X)-digit-mass backgrounds with overlaps and carries. | log* selector; cumulative digit mass o(X), shown sufficient not necessary and not weakenable to liminf 0. | 8 Lean links for finite Weyl/turn/mass bounds; infinite-series and rational-shift passage on paper. |
| LS-25 | One selector, fixed after a nonempty compact upper-box-dimension-zero C, gives uniform normality over C in base 3 and every 3ᵗ. | d_D(X) = o(X). | 8 Lean links for cuts, retained indices, tail/product/net estimates; Azuma–Hoeffding, net union bounds, Borel–Cantelli on paper. |
| LS-26 | The same compact-background quantifier extends to every integer base; effective small covers give computability, while a diagonal compact counterexample defeats universal computability. | d_D(X) = o(X). | 5 Lean links for moving windows and base changes; multi-base probabilistic union bound and effectivity on paper. |
| LS-27 | Power-of-5 selectors serve ℚ + 𝒵; exact net entropies yield C_γ and Ψ costs and separate thin-layout obstacles. | Below every unbounded budget at {0}; C_γ Θ(X(ln ln X)^θ/ln X); Ψ variants Θ(X ln L/√L), Θ(X(ln L)²/L), Θ(X(ln L)^(3/4)/L). | PP with exact finite checks; classical Korobov/Bailey–Crandall inputs. No registry Lean links. |
| LS-28 | One-slot-per-block selector serves every compact zero-box C in every base; common moving-block lemma supports the later partition. | C_γ Θ(X/ln X); conditional (S′) Θ(X/(L√(log L))) = o(X/L) on Ψ and carry-over. | 4 Lean links for slot/retention/grid/prefix facts; moving-block analysis, concentration, and extraction on paper. |
| LS-29 | One probability-one event serves every proper binary union, bounded nonconstant integer pattern, and fixed finite tuple, in every base, after every C ∪ {0} background. | Uniform density zero; C_γ Θ(X/ln X), Ψ Θ(Xg(L)/L); all-thin log* remains open. | 11 Lean links for sampling-without-replacement and deterministic block facts; filtration, Azuma, joint Weyl, and diagonal controls on paper. |
| LS-30 | On one LS-29 event and prescribed countable F: proper-union transcendence, class-sum algebraic independence, exact adaptive affine rank for every post-selected bounded-pattern tuple, and an independent normal Cantor family. | Widths w_r → ∞, w_r² = o(3ʳ); non-effective. | 5 registry Lean links (scope names 9 Part A declarations); algebraic-independence and adaptive-rank assembly on paper. No use of Package B normality. |
| LS-31 | Under schedule (S), independently of A3: polynomial and rational images, joint tuples, and least-degree descent are simultaneously normal on one LS-29 event. | Schedule (S); exact moving-block and entropy hypotheses. | 9 registry Lean links across three modules (scope names 24+54+5 source declarations); analytic assembly on paper. The F(C) extension is held out of the manuscript. |
| LS-32 | Under (S′), linear bounded-pattern and finite-tuple normality survives on Ψ, Ψ^co, and their union; a joint (S)+(S′) event exists but loses the Ψ gain. | O(X/(L(ln L)^θ)), per-class Θ_i of the same order, 0<θ<1; sharp θ=1 floor ω(X/(L ln L)). | 6 Lean links for sampling and chunk decompositions; nine-progression exponential moments and entropy brackets on paper. B+C nonlinear stretch held out. |

The posted joint-uniformity boundary survives every extension: an exhaustive tuple has a constant coefficient direction summing to ln 2, so unrestricted joint uniformity would settle the unchanged logarithm and is not claimed. Complements of late singletons and unrestricted post-selected translation remain controls against overstatement.

## 6. Four standing objectives: exact non-exclusive result counts

To avoid inflating progress, this ledger uses a **strict direct-outcome rule**: count a new registry result under an objective only when its own statement establishes a property of that objective for an explicit number, family, or control. Conditional-only transfers are listed separately. Objective 4 counts proved method limitations/counterexamples, not failed attempts. Counts are non-exclusive. Non-integer-base approximation is retained as intrinsic support unless the same row also proves an integer-radix digit conclusion.

| Objective | Strict count | Exact IDs |
| --- | ---: | --- |
| **1 · Establish normality** | **12** | GF-590, GF-595, LS-22, LS-24, LS-25, LS-26, LS-27, LS-28, LS-29, LS-30, LS-31, LS-32 |
| **2 · Establish nonnormality** | **6** | GF-590, GF-591, GF-600, GF-607, LS-21, LS-23 |
| **3 · Quantify digit distributions** | **10** | GF-589, GF-591, GF-596, GF-600, GF-601, GF-603, GF-605, GF-606, GF-607, GF-608 |
| **4 · Establish rigorous limitations** | **34** | The 32 results linked to BA-310–329 in §2, plus GF-589 (sharpness/binary lower-bound obstruction) and GF-604 (minimal differential order and no Padé/finite-monodromy rescue) |

GF-593 is the only new result with no strict direct-outcome assignment: its normality premise is undischarged. The conditional supplement, also non-exclusive and never a benchmark promotion, is:

- Objective 1 (3): CC-71, CC-72, GF-607.
- Objective 2 (3): GF-596, CC-72, CC-73.
- Objective 3 (3): GF-593, CC-72, CC-73.

Objective 2 includes explicit nonnormal controls such as GF-607 Control A2; it does not assert the conditional U₂ conclusion. Objective 3 includes GF-596's unconditional gap-excess and zero-density laws, not its conditional DLZ consequence, and GF-606's free-antecedent law, not the initialized Stoneham seed. Intrinsic classical-input contributions within this table are principally GF-601/GF-603/GF-605/GF-608; the other counts are predominantly constructed or selected controls.

## 7. Provisional dependencies and unresolved source work

### External-input register

At HEAD the register has **39 sources**: 19 preprints, three public unrefereed claims, 17 published sources, and zero withdrawn sources. Respectively these touch 49, five, 22, and zero unique registered results.

| Provisional source | Dependent results | Provisional source | Dependent results |
| --- | ---: | --- | ---: |
| ringer-2026 | 19 | yu-2026 | 5 |
| bugeaud-2022 | 2 | yu-2026-arxiv | 1 |
| anderson-2026 | 1 | yu-2026-ridout | 2 |
| matomaki-radziwill-2020 | 6 | krisman-2026 | 7 |
| tao-teravainen-2025 | 1 | krisman-2026-ridout | 3 |
| kalisch-2026 | 1 | borwein-bradley-zeta21 | 1 |
| bergelson-downarowicz-2025 | 3 | yaroshevskaya-2026a | 2 |
| broadhurst-1998 | 3 | yaroshevskaya-2026b | 2 |
| dusart-2010 | 1 | ding-li-zhang-2026 | 3 |
| arndt-2012 | 1 | cult-claim-0002 (claim) | 1 |
| openai-math-2026 (claim) | 3 | grh-lean-2026 (claim) | 1 |

Only three Phase 78–82 results rest on these provisional sources: **GF-596** (DLZ), **CC-73** (Ringer and DLZ), and **CC-74** (Ringer, DLZ, OpenAI2026). Ringer's 19 dependent results are CC-51–CC-62, CC-64–CC-66, CC-68, CC-69, CC-73, CC-74. Its benchmark consequences remain provisional. DLZ touches exactly GF-596, CC-73, CC-74; OpenAI2026 touches GF-555, GF-560, CC-74. GF-588's Bilu/Corvaja–Zannier inputs and GF-591's GPY input are published, not provisional.

### Pending and UNVERIFIED primary texts

There are zero registry `pending` results and zero withdrawn external inputs. `notes/phase82/Priority/README.md` has **17 table rows containing UNVERIFIED**:

1. Azuma 1967 original theorem locator.
2. Korobov 1990 English text and the 1972 inputs to its proof.
3. Borel 1909 original theorem page.
4. Cassels 1959 exact original statement/page.
5. Becher–Slaman journal page for Theorem 5.
6. Madritsch–Scheerer–Tichy journal pagination.
7. Bugeaud Theorem 7.23's cited original proofs.
8. Dayan–Ganguly–Weiss final journal pagination.
9. Stoneham 1973 original theorem/page.
10. Brown–Moran–Pearce exact decomposition statement/locator.
11. Levin's original issue and precise theorem/page.
12. Wall's thesis, Rauzy's 1976 article locator, and Kamae's original locator.
13. Manai's publication status beyond the checked preprint.
14. Temur's authoritative version/date/venue.
15. von Neumann and Schmidt original locators; the suggested Kneser attribution remains unidentified.
16. Mycielski 1967 exact statement and arities.
17. Kakeya's original 1914 text.

In addition, GF-603 records that Bruiltet 2002 and Waldschmidt 2000 Ch. 9 were not read in full; GF-608 explicitly leaves Cijsouw, Waldschmidt 2000 Ch. 9, and Matveev UNVERIFIED and excludes arXiv:2611.01711 from its claims.

### Phase 82 manuscript hold

`reviews/phase82/Publication.md` keeps v0.2.1 local-only and lists five human-decision hold items:

1. Independent human mathematical refereeing of the analytic, concentration, independence, nonlinear-normality, and slower-width arguments.
2. Human MathSciNet/zbMATH priority searches, especially A3, B0, and C, plus the unread historical originals.
3. A self-contained editorial decision on the imported marks count (M) from LS-22.
4. Disposition of held-out HO-1 (uncountable F(C)) and HO-2 (B+C nonlinear (S′)).
5. Authorship, venue, and release authorization; the public preprint directories remain frozen.

## 8. Starting open problems that the inventory does not confuse with results

- Unchanged ln 2, √2, φ, and e gained no named-digit recurrence or normality theorem in Phases 78–82. The recurrence route is paused under GF-592/BA-312.
- The all-thin log* partition serving every nonempty proper union remains open. LS-29 is uniform density zero, not all-thin.
- Optimal C_γ cost remains between Ω(log log X) and Θ(X/ln X); log* admissibility on Ψ remains open.
- Natural prime order remains separate and open. Shortened-block or conditional results do not settle full-length binary simple normality or the natural-order Copeland–Erdős questions.
- Ternary α₂,₃ remains open. Section-energy and balanced-weight equivalences leave the actual initialized seed as the first missing inference.
- Ringer's transfer, DLZ's correlation input, effective Siegel–Walfisz replacement, and effective fixed-height/pair-collision estimates remain the precise Lambert dependencies. Synthetic onsets do not discharge them.
- BF-13/BF-14 modular coverage, the Stoneham-product plateau question, and the named Track 6 formalization targets are untouched by new registrations.

## 9. Discrepancies and count ambiguities in existing documents

1. **Source-audit counts differ from the public manifest.** The running review/source scopes claim 56 Phase 80 declarations (41 selector + 8 prime + 7 Lambert), 41 Phase 81 declarations, and 98 Phase 82 declarations (24 moving-window + 54 exposure + 20 extensions). `declarations.json` indexes respectively **45, 34, and 80**. For Phase 82 the exact manifest split is 21 + 43 + 16, not 24 + 54 + 20. Since `scripts/readme_theorems.lean` defines the manifest as every named public theorem/lemma, these are not interchangeable counts. Endpoint and phase tables here use the manifest; the review claims are retained only as source-audit claims pending reconciliation.
2. **A separate arithmetic inconsistency occurs in `reviews/phase82/Publication.md`.** Its formal-companion paragraph says “75 earlier declarations” across Phase79GridRuns (16), Phase80SelectorWindow (21 selected of 41), and Phase81BlockPartitions (18). Those displayed components sum to **55**, not 75. The corresponding manifest counts are 16, 34, and 17 (or 16 + 21 + 17 = 54 when using the stated selected subset).
3. **External-register dates are not the latest dated audit.** `docs/external-inputs.md` still says Ringer and most sources were last checked 17 December and DLZ 20 December, while `notes/phase82/Sources/README.md` records a live 21 December audit. This is a freshness issue, not a publication-status change: all remain unrefereed.
4. **The benchmark summaries are nevertheless correct for Phases 78–82.** Their “zero benchmark statuses changed” statements refer to the phase interval. The BC-12/BC-36 barrier edits occur only in the wider tag-to-HEAD diff, before `78231391`, and do not contradict those phase summaries.

## 10. Replay receipt

Local isolated replay passed under both `python -I -B` and `python -I -B -O`. Hail replay used `ssh -o BatchMode=yes hail`, streamed the checker into a private `mktemp -d /tmp/p83_H.XXXXXX` cleaned by `trap`, and pointed it read-only at `~/phase83-hail`; no WSL and no `~/wave3b-timing` access occurred. Hail reported the required HEAD and tree and passed:

```text
HAIL_REPLAY_PASS plain_and_optimized_match_expected
13813 bytes, 148 LF lines
SHA-256 44ae8542f376d8bf7c59ad2475a3f20dfb03101089273666913c3979adafaa3a
INVENTORY_OK all counts verified directly from Git/TOML/JSON; zero floating-point operations
```

The checker uses only the Python standard library, performs no writes to the research repository, uses no floating-point operations, and verifies rather than assumes the frozen HEAD/tree and all comparison sets.
