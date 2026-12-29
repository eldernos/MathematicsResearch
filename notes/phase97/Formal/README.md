# Phase 97 · Finite search, description costs and prefix bounds

Suppose a base *b* between 2 and 2^*N* has extreme discrepancy greater than 1/2 at horizon *N*. Approximate the point to absolute error at most 2 raised to the power −(*N*(*N*−1)+5). With a correct prefix oracle for the approximate test at 3/8, the search returns the **least base passing that test**. Its true discrepancy exceeds 5/16. The transcript contains exactly *N*+2 queries. The least approximate winner need not be the least true failure.

[Phase97Complexity.lean](../../../NormalityChecker/Phase97Complexity.lean) proves this implication and the finite scheduling consequence. [Phase97DepthBounds.lean](../../../NormalityChecker/Phase97DepthBounds.lean) separates a numeric cap from a clock and proves the entropy and mesh inequalities used in the prefix game. [Replay](Replay.md) gives the Hail commands, counts and checksums.

## Evidence and placement

| Subject | Evidence | Boundary |
| --- | --- | --- |
| Circular movement, strict gaps, paired star control, finite search, request deadlines | **Kernel-verified** | Exact real discrepancy and a Boolean oracle with explicit semantics. The supplied exhaustive completion procedure has no efficiency guarantee. |
| Constrained minima, earlier-input union, prefix count and clock control | **Kernel-verified** | The Phase 96 run table records a base and finishing step. Output speed and literal behavior are explicit hypotheses where needed. |
| Bernoulli contraction, nondecreasing normalized infimum, integer and real mesh bounds | **Kernel-verified** | Interior probabilities and positive contraction factor. The mesh result counts integers. |
| [A, Three Rates](../ThreeRates/README.md) and [B, Depth](../Depth/README.md) | **Lean-supported paper proof** | The point constructions, effective exclusions, machine implementations and asymptotic laws remain on paper. |
| [C, Complexity](../Complexity/README.md) | **Conditional** | Computing the input approximation, implementing the predicate and oracle in polynomial bit time, and the hypotheses needed for a complexity-class implication are outside these modules. |
| [D, Prefix Game](../PrefixGame/README.md) | **Lean-supported paper proof** | Strict increase, measurable-event transfer, entropy optimization, game values and limiting rates remain on paper. |
| [Executable examples](Replay.md#executable-examples) | **Finite certificate** | Selected runs check the interface. The general theorems have separate proofs. |

Both modules belong in `NormalityLogSeries`. Their sole direct repository import is `NormalityChecker.Phase96DescriptionCost`. It already reaches the slot scheduler, order index and Phase 93 range core. The depth module additionally imports Mathlib's interval fundamental theorem and logarithm derivative. Neither module imports its sibling or a unit entry module. The two roots and unit imports were added only in the disposable Hail checkout. J2 owns permanent registration, audits and manifest regeneration.

All names below are relative to `NormalityChecker.Phase97Complexity` or `NormalityChecker.Phase97Depth`. The tables cover every public source declaration. The [audit](Replay.md) also covers private helpers and generated declarations. Cross-model review is not independent human peer review.

## C2 · Perturbation and search

For the first *N* observations in [0,1), extreme discrepancy is the supremum of the absolute difference between empirical frequency and interval length over half-open intervals. Star discrepancy restricts the left endpoint to zero. The Phase 93 circular-arc theorem identifies extreme discrepancy with the supremum of positive excess over arcs when *N* ≥ 1.

For each point, choose an integer lift of the movement of absolute value at most δ. Enlarge an arc of length ℓ by moving its start left by δ and increasing its length to ℓ+2δ. Its half-open right endpoint stays strict. When that length exceeds one, use frequency ≤ 1. Otherwise the enlarged arc contains every moved visit. Exchange the samples to bound the absolute difference. At *N* = 0 the two empty frequencies agree directly. There is no legal candidate base at this horizon.

| Paper step | Lean declarations | Conclusion |
| --- | --- | --- |
| [C §2.1](../Complexity/README.md), arc comparison | `circleDist`, `circleDist_fract_le`, `abs_seqDiscrepancy_sub_le_two_mul_of_circleDist` | Circular distance uses the smaller of the fractional difference and its complement. Pairwise distance ≤ δ for δ ≥ 0 gives extreme discrepancy change ≤ 2δ. |
| Precision | `twoGapPrecision`, `twoGap_sample_error_and_circleDist_le` | Every exponent 0 ≤ *i* < *N* satisfies *b*^*i* ≤ 2^(*N*(*N*−1)). Real and circular errors are at most 1/32. |
| Strict threshold | `AcceptsTwoGap`, `twoGap_perturbation_and_separation` | Discrepancy error ≤ 1/16. True > 1/2 gives surrogate > 7/16 > 3/8. Acceptance gives true > 5/16 > 1/4. True ≤ 1/4 gives surrogate ≤ 5/16 < 3/8. Equality at 3/8 fails the test. |
| [C review m2 and m5](../../../reviews/phase97/C-review.md) | `seqStar`, `seqStar_shift`, `triple`, `wrap_control` | Match (1/3, 1/3, 63/64) with (1/3, 1/3, 1/64). Star jumps from 1/3 to 2/3 while extreme changes by at most 1/16. The second star supremum uses cuts approaching 1/3 from above. |
| [C §4.2](../Complexity/README.md), fixed-width codec | `padBits`, `decodePaddedBase`, `decode_reject_iff`, `padBits_spec`, `decodePaddedBase_iff` | Exactly one word of width *N*+1 for each integer in [2,2^*N*]. Wrong widths, 0, 1 and values above the cap are rejected. |
| Feasibility and tuple syntax | `Winner`, `prefixCompletionDecider`, `prefixCompletionDecider_iff`, `decideTuple`, `decideTuple_reject` | Exhaust all suffixes of the remaining width. The tuple wrapper rejects missing unary delimiters, horizon zero and oversized prefixes according to the Phase 96 parser. |
| Adaptive search | `extendPrefixWithLog`, `prefixSearchFromOracle`, `prefixSearchFromOracle_query_bounds` | Query the empty prefix, then the zero child at each level if the root succeeds. The trace has length 1 or *N*+2 and every prefix has length ≤ *N*+1 for any oracle. |
| Exact answer | `prefixSearchFromOracle_spec_and_least_winner`, `search_two_gap` | A correct oracle returns no answer iff no winner exists. Otherwise the answer is the minimum. At the first differing bit the weight of a one exceeds every lower suffix. The discrepancy implication also requires predicate equivalence on the legal range. |
| [C §2.3](../Complexity/README.md), finite requests | `entry`, `ValidList`, `paddedRequests`, `paddedRequests_sparse`, `padding_inactive` | A list of (slot, base) pairs has strictly increasing even slots ≥ 4*u* and bases ≥ 2 at one-based positions *u*. Encode the target as base minus one. After *R* entries with last slot *S* (zero if empty), use (*S*+4(*u*−*R*), 1). These targets are inactive. |
| Deadline | `extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap`, `search_list_rank` | At each listed search hit, predicate soundness and the precision bound give a true failure at 1/4. Phase 96's inverse deadline puts the Phase 95 extreme trial index at or before that slot, allowing repeated targets. |

The search takes a Boolean predicate as input to the reference decider. The sorted-integer surrogate implementation proposed in C §4.1 and its equivalence to real discrepancy are outside this proof. Theorems about the oracle count calls and bound their widths. They do not supply a polynomial-time oracle, a bit-cost bound for the permutation or a separation of P and NP.

## A and B · Resource constraints

The cap in Lean bounds the **integer base**. For a paper allowance of *k* output bits, use cap 2^*k*−1. The program-length cutoff *L*, output cap *B*(*N*) and clock *t*(*N*) are independent. A persistent failure means a discrepancy violation at some later or equal horizon in the same base. The union below ranges over earlier **machine inputs**, each with its own budget.

| Paper step | Lean declarations | Conclusion |
| --- | --- | --- |
| [B §6](../Depth/README.md), model | `Scan`, `fails`, `bit_cap_iff`, `cappedFailure`, `cappedPlainDescCost`, `cappedTimedDescCost` | Reuse the four Phase 96 failures and extended natural minima. An empty feasible set has cost infinity. |
| Minimum comparisons | `constrained_sandwich`, `cappedTimedDescCost_antitone_clock`, `antitone_cap`, `capped_mono_eps` | Plain ≤ capped plain ≤ capped timed and timed ≤ capped timed. Enlarging the clock or cap can only reduce cost. Raising tolerance can only increase it. |
| Scan order | `FourBounds`, `capped_four_scans` | PE ≤ E ≤ S and PE ≤ PS ≤ S for both costs. P denotes persistence, E extreme and S star. |
| Exact finite threshold and literal | `cappedTimedDescCost_le_iff`, `capped_literal` | Cost ≤ *L* iff a program of length ≤ *L* halts by the deadline with a valid capped failing output. A literal meeting both constraints costs at most its binary length plus the branch overhead. |
| Clock control | `insufficient_time`, `underpowered_control` | Output-bit charging excludes all too-long outputs. For the reference literal machine at *x* = 0, *N* = 1, tolerance 1/2 and cap 2, base 2 fails. Plain and capped plain cost ≤ 3. One step gives infinity and four steps suffice at cost ≤ 3. |
| [A §10](../ThreeRates/README.md), earlier inputs | `persistentOutputs`, `persistentOutputs_card`, `persistentOutputs_uniform`, `persistent_failure_mem` | Union cardinality ≤ the sum of 2^(*Lₘ*+1)−1 over 1 ≤ *m* ≤ *N*, or *N*(2^(*L*+1)−1) at constant cutoff. A bounded PE success supplies a union member failing persistently from its starting input. |
| [A §2](../ThreeRates/README.md), finite prefix domination | `clearBits`, `prefix_domination`, `schedule_domination` | The cleared word and the bits on *W* recover the input. For a target set *E* the preimage has size ≤ 2 raised to the size of *W* times the size of *E*. Sum over schedules with at most *H* cleared bits for the uniform bound. |

The clock example isolates output speed. It does not establish a hierarchy between clocks that can already copy all allowed bases. The finite counts require no independence between candidate failures. Passing to probability estimates for a particular source, controlling overlaps and obtaining a common computable point remain paper steps.

## D · Entropy and density

For 0 < *p* < *q* < 1 put *z*(*t*) = (1−*t*)*p* + *tq*. Write *kl*(*q*,*p*) for Bernoulli relative entropy with natural logarithms. A convenient primitive of the Taylor integrand is *q* log *z* + (1−*q*) log(1−*z*). Its endpoint difference is *kl*(*q*,*p*). This gives the integral without a separate second-derivative theorem.

| [Prefix Game §7](../PrefixGame/README.md) | Lean declarations | Conclusion |
| --- | --- | --- |
| Target 1, integral | `kl`, `segment`, `kernel`, `segment_mem`, `kernel_integrable`, `kl_integral` | Integrate (1−*t*)(*q*−*p*)² divided by *z*(1−*z*) on [0,1]. The denominator stays positive. |
| Contraction | `contract`, `contract_mem`, `contract_segment`, `contract_variance`, `kl_contract` | For 0 < *r* ≤ 1 contraction toward 1/2 preserves the open interval and commutes with interpolation. The variance gain is (1−*r*²)(*z*−1/2)². The contracted divergence is at most *r*² times the original. |
| Lower envelope | `values`, `I`, `values_bddBelow`, `I_contract`, `I_dilate`, `I_ratio_monotone` | Take the infimum at displacement *d* over 0 < *p* < 1−*d*. The integral gives a lower bound of zero and the midpoint gives a witness. Thus *I*(*rd*) ≤ *r*²*I*(*d*), *I*(ε) ≤ *r*²*I*(ε/*r*) for 0 < ε < *r* ≤ 1, and *I*(*d*)/*d*² is nondecreasing on (0,1). |
| Target 2, mesh transfer | `meshHits`, `meshHits_bound`, `meshHits_density` | Count *k* in [*jPG*,(*j*+1)*PG*) reducing into *S* modulo *QG*. For count *n*, *Qn* ≤ (*P*+*Q*) times the size of *S*. For positive *P*, *Q*, *G* this gives *n*/(*PG*) ≤ (1+*Q*/*P*) times the size of *S* divided by *QG*. |

The mesh injection stores the quotient relative to the left endpoint and the absolute residue. There are at most ⌊*P*/*Q*⌋+1 possible quotients. This works for any natural *j* and any finite *S*, since entries outside the residue range cannot increase the count. No continuity assertion about the infimum, strict ratio inequality or asymptotic limit is used.
