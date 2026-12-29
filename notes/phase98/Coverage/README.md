# Phase 98 · What the registry evidence covers

At dispatch `41e913791ff21c9ea9ff67cb8a41439a82d9032d`, **all 2,531 references resolve** to 2,456 distinct named theorems or lemmas. A resolved name establishes where to read a theorem. For example, [the two-sided trial-index law](../../../NormalityChecker/Phase95OrderIndex.lean#L2981) takes an upper-test hypothesis. Its [lower bound](../../../NormalityChecker/Phase95OrderIndex.lean#L2380) does not require that hypothesis.

The [schema](../../../docs/registry/SCHEMA.md#status-values) reserves `lean+paper` for a verified core followed by a **short** written deduction. I recommend reviewing the status of all 13 recent mixed entries. Several include independent constructions or new limit laws. The decisions below concern the **whole registered statement**. Keep the supporting references, original IDs, dates and historical receipts. No registry change is made here.

## Census

[Transcript and per-ID index](expected.txt) · [Verifier](check_coverage.py) · [Phase listing](../../../docs/data/phases.toml) · [Declaration index](../../../docs/data/declarations.json)

| Recorded status | Rows | With Lean links | References | Distinct names within status | Principal rows |
| --- | ---: | ---: | ---: | ---: | ---: |
| lean | 177 | 177 | 935 | 927 | 40 |
| lean+paper | 236 | 236 | 1,442 | 1,416 | 100 |
| paper | 579 | 32 | 153 | 152 | 103 |
| computation | 23 | 1 | 1 | 1 | 0 |
| All | 1,015 | 446 | 2,531 | 2,456 | 243 |

Names repeat across statuses. The units here are statements and citations. A count of either says nothing about the proportion of a mathematical argument that is formal.

| Phase | lean | lean+paper | paper | computation |
| --- | ---: | ---: | ---: | ---: |
| 93 | 0 | 1 | 10 | 0 |
| 94 | 0 | 2 | 8 | 0 |
| 95 | 0 | 3 | 7 | 0 |
| 96 | 0 | 3 | 6 | 0 |
| 97 | 0 | 4 | 5 | 0 |
| Total | 0 | 13 | 36 | 0 |

All IDs join exactly once. All listed proof files exist. No missing declaration or stale manifest file, line or label was found among the cited names. File existence does not check section anchors. The 32 paper entries with supporting references are CC-23, CC-28 and GF-245, 247, 248, 252, 253, 258, 266, 267, 269, 270, 272–274, 277, 278, 283–290 and 292–298. Keep them as paper unless the entire result is matched. CC-27 remains a finite computation despite its Lean reference. GF-227 and GF-435 have empty quantifier lists, so counting only `finite-range` tags would miss two computation records.

## Axiom scope and signature risk

The [aggregate audit](../../../Audit.lean#L3222) checks every constant of 127 integrated modules, including generated names. Its [general pass](../../../Audit.lean#L3263) collects public theorems by module origin in addition to the explicitly listed names, with extra checks for selected definitions and internals. The [allowlist check](../../../Audit.lean#L3291) rejects dependencies outside `propext`, `Classical.choice` and `Quot.sound`. Of the 935 citations on lean rows, 200 lie in the 127-module set and 735 fall outside that set but within the public theorem pass. These are static scope checks against the 7,176-name manifest. The historical [verification receipt](../../../reviews/phase97/Verification.md) reports a full 531-check run on the matching pre-scrub code at `15750d10` and affected gates plus 1,184 tests at lock `d8565dd4`. The [module replay](../../phase97/Formal/Replay.md) covers two modules. This audit did not rerun the kernel or certify a later integration.

I screened the leading signatures of the 40 principal lean rows for assumptions, endpoints and whether the cited declaration is only a helper. The remaining 137 lean rows received structural coverage, with targeted checks including ST-11, LS-12, LS-15 and LS-83. No blanket equivalence verdict follows. The following cases illustrate the risk.

* GF-560 explicitly retains [SchanuelStatement](../../../NormalityChecker/Phase65JointDigits.lean#L1515) as an argument. An axiom-clean implication cannot establish the premise. GF-513 starts with a finite conditional lemma but also has [the general endpoint](../../../NormalityChecker/Phase58SaturationEndpoint.lean#L1555) and [binary instantiation](../../../NormalityChecker/Phase58SaturationEndpoint.lean#L1783). Read the defined endpoint predicate before applying it.
* [GF-548](../../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L63) gives a witness beyond every cutoff for the larger irrational root. Do not change this to an eventual bound. [ST-11](../../../NormalityChecker/PeriodicPolynomialNormal.lean#L145) requires coprimality and parameter strictly above two. Its joint statement requires distinct positive powers.
* SY-01 gives the prefix denominator. SY-02 also needs the square lower bound on the schedule for the discrepancy switch. SY-04 needs positive sample length. OP-05 needs at least two observations for the fixed-point description of zero distance.
* The LS-12 selection takes the countable list before choosing the subsum. LS-15 chooses a partition before the nonconstant bounded pattern. LS-83 concerns one specified selector. Substitution of a different selector in a field construction requires a new proof.

## Thirteen statement comparisons

Here *I* is the infimum of Bernoulli relative entropy at displacement ε, in nats, and *a* = *I*/ln 2 is the corresponding rate in bits. The four scans combine star or extreme discrepancy with a test at *N* or at some *M* ≥ *N* in the same base. A failure is strict. References below identify the decisive types. The transcript gives the registry table, first proof and first declaration for every ID. Follow the table’s full `lean` list for the other supporting types.

**Proposed status at this pin** change `lean+paper` to `paper` for GF-666, 674, 680, 684, 685, 694, 695, 697, 703, 704, 705 and 706. For GF-687 correct the empty-set convention first and retain `lean+paper` only for a short application of the named GF-676 and GF-688 inputs as explained below. Otherwise treat the bundle as paper. These are recommendations by one automated reader. Decisions are pending two independent readers and coordinator review. No downstream implication gains a discharged premise from a label change.

### Phases 93 and 94

* **[GF-666](../../phase93/Geometry/README.md)**. [Range divergence](../../../NormalityChecker/Phase93RangeCore.lean#L1518) characterizes absolute normality for every positive tolerance. [Joint uniformity](../../../NormalityChecker/Phase93RangeTransfer.lean#L823) tests every nonzero integer character. The concrete selections with *t*²−*t* and 1/*t* use GF-665. The diagonal computable point defeating every computable modulus, the algorithm converting onset information and the generic exponent-two assertion require separate arguments. Keep the equivalences distinct from those constructions.
* **[GF-674](../../phase94/Fourier/Upper/README.md)**. [Universal decay](../../../NormalityChecker/Phase94FourierRange.lean#L2068) gives the lower law on one full set for all fixed real tolerances. [One constant](../../../NormalityChecker/Phase94FourierRange.lean#L2228) gives a positive lower rate. The upper argument still has to produce a rare-event test with controlled leakage, coefficient budget and constant term after a prefix cut. Neither shrinking tolerances nor singular boundary examples follow. This distinction propagates to GF-684 and GF-694.
* **[GF-680](../../phase94/Periods/README.md)**. For *b*, *N* ≥ 2 the [Hamming inequality](../../../NormalityChecker/Phase94FourierRange.lean#L2664) bounds changes of the difference plus both endpoint mismatches by twice the Hamming count. The disagreement application needs CC-90 for log *q*, *q* positive rational and *q* ≠ 1. The every-rank period claim separately needs local heights, translated integrals and the bordered determinant construction. The digit inequality supplies none of those steps.

### Phase 95

* **[GF-684](../../phase95/Index/README.md)**. The [two-sided theorem](../../../NormalityChecker/Phase95OrderIndex.lean#L2981) assumes `UpperTaperTestHypothesis` for rational 0 < *r* < 1 and *I*(*r*) < *q′* < *q*. The proof needs the test itself. A fixed injective order precedes the full set. Intersect countably many prescribed orders only. In the repeat variant write **liminf** *I*/θ₊ and **limsup** *I*/θ₋ for the upper and lower distinct-count exponents, with division by zero interpreted as infinity. One ordinary exponent gives a common limit. Separate nonnested menus.
* **[GF-685](../../phase95/Order/README.md)**. [The scheduler](../../../NormalityChecker/Phase95Scheduler.lean#L906) takes a fixed natural degree *d* ≥ 1 and valid targets. [The stage bound](../../../NormalityChecker/Phase95Scheduler.lean#L1183) assumes concentrated positive-time samples and charges time zero. The Weyl search, termination and sharp rate remain written. **Fix the degree before choosing the schedule.** At any positive *I*, one sequence cannot converge both to *I*/2 and to *I*/3. The simultaneous assertion concerns rational tolerances with the natural rates for the chosen computable irrational. Keep the pointwise lower bound under a cap separate from computable attainment.
* **[GF-687](../../phase95/Hidden/README.md)**. [The obstruction](../../../NormalityChecker/Phase95Scheduler.lean#L1734) requires an injective tuple, a nonempty excluded subset and failure of normality of its sum. The support equivalence identifies eligibility. **Take minimal exclusions among nonempty subsets**, or adjoin ∅ before complementing. Otherwise ∅ alone is minimal. With no exclusions use an auxiliary exponent outside *V*. Work away from zero for negative powers. Given GF-676, applying it once and projecting the excluded sum is short. Cite [GF-688](../../phase95/Hidden/Extensions/README.md) separately for the one-map omitted cube of volume 1/729. The real selector and box rates are paper inputs.

### Phase 96

* **[GF-694](../../phase96/Description/README.md)**. [Lower rates](../../../NormalityChecker/Phase96DescriptionCost.lean#L1481) hold for the machine model. [Equality](../../../NormalityChecker/Phase96DescriptionCost.lean#L1558) still needs the taper and literal branch, with enough time for the timed upper bound. Even after supplying them, the six Lebesgue windows need small-base exclusion, a uniform one-base estimate without a magnitude cutoff and a second-moment void bound. Prefix-free overhead and advice protocols require additional proofs.
* **[GF-695](../../phase96/Resources/README.md)**. [Slot repair](../../../NormalityChecker/Phase96SlotScheduler.lean#L880) and the [liminf transfer](../../../NormalityChecker/Phase96DescriptionCost.lean#L1196) depend on supplied outputs and an order-rate lower bound. The machine simulation and GF-686 diagonal point remain written. **Require eventual literal fit for equality** in part (2). A uniformly total array can include the zero clock, whose timed cost is infinite on the charged-output machine. The lower bound survives. Preserve the order of choices, array before point.
* **[GF-697](../../phase96/BinarySearch/README.md)**. [The permutation](../../../NormalityChecker/Phase96SlotScheduler.lean#L1965) assumes a sparse request stream. [Cost transfer](../../../NormalityChecker/Phase96DescriptionCost.lean#L756) assumes a compiled decoder. Specify the generator as polynomial in the **value** *N* and the compiled permutation and inverse as polynomial in binary input length. Bounded enumeration, efficient recognition and recovery for the converse, and the conditional search reduction are paper steps. No separation of complexity classes is established.

### Phase 97

* **[GF-703](../../phase97/ThreeRates/README.md)**. [Prefix domination](../../../NormalityChecker/Phase97DepthBounds.lean#L191) counts preimages after clearing a finite set of bits. Earlier-input unions bound finite output counts. Simultaneous summable exclusions, decoder runtime and selecting one point at three scales are substantive. For the tunable version specify rational 0 < β < 1, computably prescribed 0 < ρ < *a*(β), and a new point per choice. The uncapped crossover formula needs liminf log₂ *t*(*N*)/*N* > ρε/β and finite limsup. It does not give every slope on one point.
* **[GF-704](../../phase97/Depth/README.md)**. [Cost feasibility](../../../NormalityChecker/Phase97DepthBounds.lean#L104) bounds the integer output. [Bit conversion](../../../NormalityChecker/Phase97DepthBounds.lean#L30) gives **2 ≤ b ≤ 2ᴮ−1 for B bits**. A polynomial numerical cap can exclude every exponential first winner. Correct this unit throughout. For the endpoint use rational slope above *a* and eventual clock ≥ *B*+2. The hierarchy uses a uniformly computable nonincreasing sequence in [0,*a*]. Reselection, the separate continuum and complexity deficiency remain paper.
* **[GF-705](../../phase97/Complexity/README.md)**. [Search](../../../NormalityChecker/Phase97Complexity.lean#L448) requires a correct completion oracle, equivalence of the Boolean test on [2,2ᴺ], precision *N*(*N*−1)+5 and a true hit above 1/2. The least surrogate winner passes strictly above 3/8 and gives true discrepancy above 5/16. It need not minimize the true predicate. The [query count](../../../NormalityChecker/Phase97Complexity.lean#L405) is one on failure and *N*+2 on success. Sorting equivalence, bit cost and the conditional complexity consequence remain written. Infinitely many hits with resistance suffice for the separation implication. Total search requires eventual availability.
* **[GF-706](../../phase97/PrefixGame/README.md)**. [Dilation](../../../NormalityChecker/Phase97DepthBounds.lean#L345) assumes 0 < ε < *r* ≤ 1. [Mesh density](../../../NormalityChecker/Phase97DepthBounds.lean#L409) requires positive *Q*, *P*, *G*. These do not optimize a strategy. Replace “bounded-rate” in part (1) by **subexponential list size**, log *K* = o(*N*). Each rule is fixed before sampling, with its own full set. At positive rate the written minimization uses *m* ln 2/*N*² and ln *K*/*N* in nats. Retain strict margins. The probability bounds, construction, scattered-query restrictions and determinacy argument remain outside the formal proof.

## Triage of the older mixed entries

The [per-record queue](expected.txt) assigns every mixed ID a route and locators. The 13 entries above received statement comparisons. **All 223 earlier mixed entries remain in the structural queue**, including those with selected clauses inspected below. Read the linked registry scope and inputs alongside the declaration and proof. Validate the missing implication for each clause before removing an ID from the queue. No whole-record sign-off is inferred from a keyword or from the absence of one.

| Cue in scope or inputs | Rows, overlapping | Question for the next reader |
| --- | ---: | --- |
| Finite evidence | 158 | What moves from a tested range or certificate to all parameters? |
| Premise | 108 | Which exact hypothesis must be supplied, and by whom? |
| Limit or analytic estimate | 107 | Where is uniformity, convergence or passage to the limit proved? |
| Construction or algorithm | 47 | Who chooses the witness, with what effectivity and cost? |
| No cue | 19 | Compare the entire statement manually, starting with its quantifiers. |

Of the 236 mixed entries, 180 have a nonempty `inputs` field and 56 do not. The field may explicitly report zero external inputs. The seven inherited warnings for GF-483, 529, 543, 549, 557, 558 and 559 concern missing input descriptions. Their scopes separately mention the tent-kernel argument, cyclotomic classification, continued-fraction and window estimates, invariant-measure construction, sector certificates, Markov ceiling and finite initial cover, respectively. Record those dependencies explicitly. The eighth warning is different. The portal looks for a literal mention of GF-526’s [companion_floor_carry](../../../NormalityChecker/Phase60Bridges.lean#L50) in a named audit or check file. It resolves and lies within the general public theorem pass. Its parity statement cannot supply the external gcd estimate.

Priority comparisons for the next pass, with decisions deferred:

* [CC-48](../../phase17/multiplicative-lambert.md) transfers finite binary counts to discrepancy. The two-sided moving-window estimates, separated mass and transcendence argument need their own evidence. [ST-31](../../phase16/dyadic-stoneham.md) uses retained denominators, written descent and finite nonvanishing tables. Do not extrapolate a bounded degree range.
* [GF-505](../../../NormalityChecker/Phase56ClassicalRecurrence.lean#L827) gives a recurrent multiplier at most *b*ᴸ⁺¹ − *b* − 1 for the chosen word and irrational. Keep the lower construction separate. [GF-524](../../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L284) assumes a smooth approximation bound. Separate compositions import the arithmetic leaves. [GF-530](../../phase61/w1-p1-sharpness-twosided-astra.md) distinguishes the 2 and 16 witness from the written extension.
* [GF-622](../../../NormalityChecker/Phase87ReciprocalPrimes.lean#L125) takes `PrimeTriples` explicitly. Matching the supplied gap theorem is a plausible short deduction. By contrast, [GF-600](../../phase81/Primes/README.md) needs branching, interval prime estimates and limiting dimensions beyond finite tail arithmetic. [LS-31](../../phase82/Nonlinear/README.md) still needs verification of the probabilistic model and nonlinear estimates.
* [GF-549](../../phase64/w1-w-parity-opus.md), [GF-632](../../phase89/Sparse/README.md), [GF-651](../../phase91/Collatz/Core/README.md) and [GF-657](../../phase92/Converse/README.md) deserve early status review. Constructing a measure, placing all sparse windows, proving conditional concentration and passing from finite budgets to infinite streams are each substantive steps.

The 36 recent paper entries have no registry Lean citations. Retain paper status. In particular GF-707 needs the adaptive estimates beyond GF-700, GF-708 uses a varying base and a strict tolerance below one half in its general single-trace conclusion, and GF-709 leaves the exact zero intercept open. GF-710 does not remove all residual tie cases. GF-711 does not determine the saturation threshold. These boundaries are separate from the [formal module scope](../../phase97/Formal/README.md).

## Reproduction

Use Python 3.11 or later. In a checkout with the dispatch inputs run both commands from this directory and compare stdout byte for byte with `expected.txt`. Each should exit zero with empty stderr.

```sh
python3 -I -B check_coverage.py
python3 -I -B -O check_coverage.py
```

After integration pass the path to a clean source snapshot of the dispatch as the sole argument. The script reads no Git metadata and makes no network calls. It checks the input content, so a different commit with identical inputs is indistinguishable. The transcript records SHA-256 hashes with universal newlines normalized to LF. Group digests hash the concatenation, in sorted path order, of each UTF-8 repository path, a zero byte and the raw 32-byte file digest. The full fingerprint covers registry TOML, phases, manifest, audit and the 336 referenced source files. Historical proofs and receipts are evidence to read, outside that fingerprint.

Five in-memory mutations must fail for the specified reason. Remove the taper binder from the GF-694 signature, substitute a different source digest, drop its two-sided declaration, assign a limit law to finite CC-27, and rewrite the conditional GF-694 clause as unconditional. These are targeted regression tests. They cannot detect arbitrary errors in prose or verify Lean semantics. Automated comparison and cross-model review are not independent human peer review.
