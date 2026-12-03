# Phase 44 final checkpoint

Phase 44 gives exact first-order balance criteria, native decompositions of the logarithm, finite-order digit laws and new discrepancy results for arithmetic families. **Cross-provider AI review is not independent human peer review.** The scope of each claim follows its evidence. **Kernel-verified** covers the precise Lean statement. A **Lean-supported paper proof** uses a kernel-verified ingredient and a written deduction. **Paper proof** covers the written argument. A **Finite certificate** covers a specified exact computation, regression or numerical enclosure. **Conditional** identifies additional hypotheses. **External input** credits a result proved outside this project. **Open** marks an unresolved assertion. Finite digit statistics are measurements of the tested prefix.

[Theorem map](formal-phase44.md) · [Assignment manifest](assignment-manifest.toml) · [Research ledger](research-ledger.md) · [Opportunistic ledger](opportunistic-ledger.md) · [Registry and benchmark blueprint](w3-synthesis-registry-blueprint-sol.md)

## Executive summary

The Phase 43 baseline `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` was merged to `main`. The Phase 44 column gives the integrated inventory and the cited scoped receipts. The final end-to-end receipt is recorded separately in `notes/phase44/verification.md` after Hail and CI complete. [Phase 43 receipt](../phase43/verification.md) · [Phase 44 audit trail](research-ledger.md)

| Measurement | Phase 43 at `9a22456` | Phase 44 |
| --- | ---: | ---: |
| Registered results | 479 | 526 (+47, GF-300–GF-346) |
| Permanent barriers | 143 | 159 (+16, BA-144–BA-159) |
| Indexed Lean public theorems | 2,974 | 3,051 (+77 authored) |
| Audited public declarations | 3,725 | 3,827 (+77 authored and +25 generated equations) |
| Audited private/internal declarations | 191 | 191 |
| Representation graph | 411 nodes / 516 edges | 477 nodes / 542 edges |
| Permanent benchmarks | 50 BC / 27 BF | 50 BC / 27 BF, zero status changes |
| Engine surface | 25 adapters | 35 capabilities / 34 replayable checkers |
| Arithmetic suite on Hail | Included in 470-test full suite | 112/112 arithmetic tests, zero skips |
| Verification tiers | Full gate | Dev, integration and full, with 26 tier regressions |
| Public glossary | 75 entries | 85 entries |
| Archived / compiled candidate packages | 15 / 6 | 15 / 7, with rebuilt A–D and new ten-page Candidate L |

## First-order normality

### Q1. Did any previously unresolved classical constant acquire first-order normality in any radix?

**Open.** No previously unresolved classical constant acquired simple normality in a new radix. The normal Stoneham cores in the binary and ternary decompositions are subseries, and GF-300 characterizes balance by a limit that remains open for ln 2. [Classical windows](w1-classical-intrinsic-sol.md) · [`binary_simply_normal_iff_mean`](../../NormalityChecker/ArithmeticBalance.lean#L131)

### Q2. Did any classical constant acquire an exact limiting individual digit frequency?

**Open** for the unresolved classical roster. Exact one-frequencies were proved in explicit arithmetic families, including 1/3 for the square-index octal construction (GF-304) and 0.46298925356543373… for the reciprocal Fermat complement (GF-335 and GF-342). **Lean-supported paper proof** for the former using the mass bounds, and **Paper proof** for the increment law. [Mass-budget examples](w1-arithmetic-balance-sol.md#4-two-independent-digit-mass-budgets-a4) · [Increment law](w1-general-discovery-sol.md#3-increment-clocks-affine-maps-and-substitutions) · [`two_sided_digit_mass`](../../NormalityChecker/ArithmeticBalance.lean#L910)

### Q3. Did any classical constant acquire a new first-order nonnormality theorem?

**Open** for the previously unresolved classical cases studied here. GF-309 gives an odd-period bias of at least 1/(2T) for period T, **Kernel-verified** for the finite digit sum. GF-334 gives a **Paper proof** obstruction for specified Euler polynomial-operator quotients. The actual Euler-square balance remains open. [Euler criteria](w1-general-discovery-sol.md#22-euler-prime-power-obstruction) · [`odd_period_bias`](../../NormalityChecker/ArithmeticBalance.lean#L947)

### Q4. Did the rational-state mean problem for ln 2 advance?

**Kernel-verified** (GF-300–GF-301) for the mean criterion and exact Taylor carry. With rational state rₙ, tail tₙ and positive wrap cₙ, the true phase is rₙ + tₙ − cₙ, so binary simple normality of ln 2 is equivalent to the corrected mean of rₙ − cₙ tending to 1/2. The tail contributes O(log N) to N shifts. **Conditional.** If the two-wrap proxy has sublinear count, the rational mean alone suffices. The corrected mean is **Open**. [Taylor orbit proof](w1-arithmetic-balance-sol.md#2-the-taylor-orbit-and-the-two-wrap-processes-a2) · [`log_wrap_identity`](../../NormalityChecker/ArithmeticBalance.lean#L217)

### Q5. Did the wrap-event problem advance?

**Kernel-verified** (GF-301–GF-302) for positive wraps: the next bit is zero, starts beyond M are separated by at least H+1 if 2<sup>H</sup> ≤ M+1, and the non-neutral carry symbol resolves the preceding run of neutral symbols. The **Lean-supported paper proof** for both signs gives E⁺ + 2E⁻ ≤ (1+o(1))N/log₂ N for episode starts. Duration-weighted occupancy is **Open**. [Episode and duration arguments](w1-arithmetic-balance-sol.md#22-entries-exits-and-integer-carries) · [`positive_wrap_starts_separated`](../../NormalityChecker/ArithmeticBalance.lean#L1546) · [`log_carry_run_recovery`](../../NormalityChecker/ArithmeticBalance.lean#L309)

### Q6. Did an arithmetic complement involution produce a new intrinsic theorem?

**Kernel-verified** (GF-307, GF-309 and GF-310). Aligned complementary pairs in an actual greedy binary expansion force simple normality. For odd q, the modular half-turn 2<sup>h</sup> ≡ −1 mod q on a nonzero orbit of a/q pairs the greedy bits h shifts apart and gives h ones per 2h digits. The **Lean-supported paper proof** extends the test to reduced-denominator Midy criteria and gives a protected-prime obstruction (GF-303, BA-144). The signed-digit orbit model also charges one zero and one one to each nonadjacent event. An involution for the complete ln 2 orbit is **Open**. [Periodic models](w1-balance-families-sonnet.md#6-cyclotomic-balance-criterion-for-periodic-models-sb-07) · [`pair_complement_simply_normal`](../../NormalityChecker/ArithmeticBalance.lean#L401) · [`cyclotomic_half_turn`](../../NormalityChecker/ArithmeticBalance.lean#L997) · [`protected_prime_excludes_reflection`](../../NormalityChecker/ArithmeticBalance.lean#L1456) · [`naf_digit_charges`](../../NormalityChecker/ArithmeticBalance.lean#L1148)

### Q7. Did two-sided digit-mass certificates establish a new classification?

**Lean-supported paper proof** (GF-304). If U⁺ and U⁻ bound the completed N-bit masses of x and 1−x, the one-frequency lies in [1−U⁻/N,U⁺/N]. Two asymptotic half budgets give simple normality. The factorial base-four example is irrational, simply normal and nondisjunctive, while the square-index octal example has binary one-frequency 1/3. Both uncompressed Taylor mass budgets for ln 2 diverge after division by N (BA-145). [Mass budgets and constructions](w1-arithmetic-balance-sol.md#4-two-independent-digit-mass-budgets-a4) · [`binary_simply_normal_of_two_mass_budgets`](../../NormalityChecker/ArithmeticBalance.lean#L925)

### Q8. Did balanced local models provide useful actual digit coverage?

**Lean-supported paper proof** (GF-305, GF-311, GF-318–GF-319 and BA-146). For covered length C, balance budget B and mismatch budget E, the count is between C/b−B−E and C/b+B+E+N−C. A guard on visits near the digit boundaries converts circle error into mismatch control. Legendre and Taylor models certify moving windows of actual digits, with 1,044 of 1,049 reference transitions recovered on the specified finite test. Coverage or error at the density needed for whole-orbit balance is **Open**. [Transfer proof](w1-arithmetic-balance-sol.md#5-transfer-from-balanced-local-models-a5) · [Classical windows](w1-classical-intrinsic-sol.md) · [`local_model_frequency_bounds`](../../NormalityChecker/ArithmeticBalance.lean#L553)

## Finite-family decomposition

### Q9. Did we construct new finite-family decompositions of classical expansions?

**Lean-supported paper proof** (GF-306). Binary ln 2 is partitioned by 3-free seed into the seed 1 ray, seeds 8·5ᵃ, a staggered seven-ray family and the remaining seeds. The ternary odd-index series has seed 1, nontrivial {7,11}-smooth seeds, and the two residual classes mod 4 on the 5-free axis. [Native partitions](w1-finite-family-sol.md#1-native-rays-and-finite-partitions-b1b2) · [`binary_three_free_rays`](../../NormalityChecker/ArithmeticBalance.lean#L455) · [`ternary_odd_five_free_rays`](../../NormalityChecker/ArithmeticBalance.lean#L459)

### Q10. Were the decompositions exhaustive and exact?

**Lean-supported paper proof** (GF-306). Unique ray factorization, disjoint membership tests and the final complement give coverage and exact equality at each common native cutoff. Every family contains infinitely many native terms. Absolute convergence gives equality of the regrouped series. Tagged rational splits recover the original coefficient when their weights sum to one. [Coverage and weighted tags](w1-finite-family-sol.md#1-native-rays-and-finite-partitions-b1b2) · [`prime_ray_unique`](../../NormalityChecker/ArithmeticBalance.lean#L442)

### Q11. Did we isolate a known normal Stoneham-compatible core?

**Lean-supported paper proof** (GF-306). The binary core is 1/2 + α(2,3) and the ternary core is 2/3 + 2α(3,5), with α the repository’s Stoneham series starting at the first positive prime power. Both are normal in their stated radices by Stoneham and rational affine transfer. The separate binary smooth family uses the finite-prime-support result, with the full base-power equivalence as an **External input**. [Normal cores](w1-finite-family-sol.md#1-native-rays-and-finite-partitions-b1b2) · [Stoneham theorems](../../NormalityChecker/StonehamPolynomial.lean)

### Q12. Did the complete complementary remainder acquire a new collective law?

**Lean-supported paper proof** (GF-307, BA-158). For binary core phase uₙ and component remainder phases summing to zₙ, the carry is Cₙ = ⌊uₙ+zₙ⌋. The summed digit difference from the core is the sum of zₙ−Cₙ plus a bounded endpoint correction. Under reflection invariance the **Conditional** seam test tracks the signed mass on both sides of zero. The law of the complete native remainder and its defect mean remain **Open**. [Collective carry and seam](w1-finite-family-sol.md#2-exact-collective-carry-and-seam-conditions-b3b4) · [`collective_binary_digit_balance`](../../NormalityChecker/ArithmeticBalance.lean#L345) · [`reflected_carry_defect`](../../NormalityChecker/ArithmeticBalance.lean#L367)

### Q13. Did a mean-carry balance theorem establish intrinsic first-order normality?

**Lean-supported paper proof** (GF-307) for exact carry-balance examples. A normal binary core plus 1/7 and 2/7 has carry mean 2/3, canceling the remainder phase mean by core uniformity on progressions. An irrational sparse component and its complement give pointwise cancellation. Mean-carry balance for the native decomposition of ln 2 remains **Open**. [Collective examples](w1-finite-family-sol.md#2-exact-collective-carry-and-seam-conditions-b3b4) · [`collective_carry_state`](../../NormalityChecker/ArithmeticBalance.lean#L329)

### Q14. Did the positive-density reset packing improve?

**Lean-supported paper proof** (GF-306). Staggering the layers of seven rays permits a packet containing seeds 5 and 7 to share a reset interval. The disjoint seed families have positive lower density through an explicit coprimality and shell count. The resets concern a 3-adic prefix pole. Positive density of covered completed digits is **Open**. [Reset packing](w1-finite-family-sol.md#4-staggered-reset-packing-and-the-prime-obstruction-b6) · [`seven_ray_diagonal`](../../NormalityChecker/ArithmeticBalance.lean#L470) · [`seven_ray_pole_clearing`](../../NormalityChecker/ArithmeticBalance.lean#L522)

### Q15. Which countable aggregation barriers were overcome or sharpened?

**Lean-supported paper proof** (GF-306–GF-308). Finite native ownership replaces an uncontrolled countable regrouping with finitely many component phases and an exact carry. BA-158 sharpens the residual obstruction: even a reflection-invariant joint circle law with no exact seam hits can have mean defect −1/2. Positive seed resets and individually normal subseries provide neither the missing signed seam estimate nor the complete carry mean. [Aggregation and seam examples](w1-finite-family-sol.md) · [`reflected_carry_defect`](../../NormalityChecker/ArithmeticBalance.lean#L367)

### Q16. Which finite-family decomposition grammars were rigorously excluded?

**Lean-supported paper proof** (GF-308, BA-147) excludes unweighted reset schemes with bounded layer offsets and normalized spread below three at all sufficiently large prime seeds. **Paper proof** (GF-327, BA-148 and BA-153) excludes a fixed finite prime-axis catalogue with only smooth seeds from covering all native prime indices, and excludes same-index integer-radix lanes of rational slope for the BC-26 row of rate 3/4. The rate 1/3 admits such a representation. [Grammar limitations](w1-finite-family-sol.md#5-other-native-rows-and-grammar-exclusions-b7) · [Localization and BC-26](w1-partitions-lambert-sol.md) · [`large_prime_seed_obstruction`](../../NormalityChecker/ArithmeticBalance.lean#L477)

## Incremental normality

### Q17. Was the independent constraint-count theorem established?

**Lean-supported paper proof** (GF-312). With compatible stationary lower marginals at order k−1 fixed, each of the b<sup>k−2</sup> interior words has a b×b endpoint slice with (b−1)² free cells. The extension space has affine dimension b<sup>k−2</sup>(b−1)², and this is the independent linear count for uniform lower marginals. The Lean rational tables use radix b+1. [Dimension proof](w1-order-extension-sol.md#1-stationary-marginals-and-the-dimension-c1) · [`independent_order_extension_dimension`](../../NormalityChecker/ArithmeticBalance.lean#L700) · [`complete_table_unique`](../../NormalityChecker/ArithmeticBalance.lean#L660)

### Q18. Were minimal binary order-extension correlation criteria established?

**Kernel-verified** (GF-313) for the Walsh inversion and reconstruction on rational tables. With both lower marginals fixed, the 2<sup>k−2</sup> masks containing both endpoints form a minimal test in binary. At k=2 the lone test is equality of the pair transition frequency to 1/2, equivalently zero endpoint correlation, under uniform one-bit marginals. [Binary Walsh criterion](w1-order-extension-sol.md#2-binary-walsh-reconstruction-c2) · [`anchored_walsh_reconstruction`](../../NormalityChecker/ArithmeticBalance.lean#L788) · [`binary_correlation_zero_iff`](../../NormalityChecker/ArithmeticBalance.lean#L810)

### Q19. Did the general-radix contrast theory advance?

**Lean-supported paper proof** (GF-314). Tensor products of a basis of b−1 centered digit contrasts at the endpoints, conditioned on each interior word, determine the remaining cells. The lower marginals cancel from these tests and vanish in the contrast expansion of the residual. [General-radix contrasts](w1-order-extension-sol.md#3-rational-conditional-contrasts-c3) · [`zero_mean_contrast_reconstruction`](../../NormalityChecker/ArithmeticBalance.lean#L828) · [`contrast_eliminates_marginals`](../../NormalityChecker/ArithmeticBalance.lean#L842)

### Q20. Did an actual arithmetic value advance from a lower order to a higher order?

**Lean-supported paper proof** (GF-316). Select twelve-bit blocks of value 63 or 126 using the Thue–Morse sequence. The irrational number X has pair counts (5,1,1,5) per block of starts and exact binary order one. Then 13X has blocks 819 or 1638, with counts (3,3,3,3) and no 111, giving exact binary order two. Lean checks block arithmetic and pair counts. GF-317 supplies separate exact-order de Bruijn controls by **Paper proof**. [Multiplier construction](w1-order-extension-sol.md#q20-an-explicit-automatic-witness-upgraded-by-a-multiplier) · [`multiplier_thirteen_block`](../../NormalityChecker/ArithmeticBalance.lean#L1413) · [`multiplier_thirteen_pairs`](../../NormalityChecker/ArithmeticBalance.lean#L1418)

### Q21. Did we establish new rational-affine finite-order transfer laws?

**Paper proof** (GF-315, BA-155). Radix bᵐ order k gives uniform overlapping base-b words through (k−1)m+1, sharply. The reverse uses the aligned starting phase. After removing shifts, input order k+s suffices for multiplication by a divisor of bˢ, with a corresponding divisor transfer. Uniform d-fold quotient tiling gives exact order preservation for gcd(d,b)=1. Applying this tiling criterion is **Conditional** on its joint lift law. [Finite-order transfers](w1-order-extension-sol.md#4-finite-order-transfer-c4)

### Q22. Can the constraint solver identify the weakest remaining order-extension obligations?

**Paper proof** (GF-317) for exact stationary-law decision by rational feasibility and affine-hull reduction. The solver returns a minimal remaining independent basis modulo universally tight rows, rational countermodels or dual witnesses. **Finite certificate** (GF-344) for replay of the submitted constraints and witness. The arithmetic proof of the constraints on a target remains a separate obligation. [Decision and scope](w1-order-extension-sol.md#7-exact-lp-and-campaign-x-track-t3-integration-c6) · [Solver implementation](w1-engine-proof-accessibility-sol.md#t3--exact-finite-order-tests)

## Classical intrinsic transfer

### Q23. Did Legendre or recurrence-based approximants yield new actual digit laws?

**Lean-supported paper proof** (GF-318, GF-320). Protected prime Legendre sections give linearly many in log₂ q pairwise distinct and noncomplementary actual words after denominator clearing for ln 2 and L(1,χ₋₃), with q the remaining odd denominator. Other recurrence controls give local guarded windows. Their densities over the entire expansions remain **Open**. [Legendre and recurrence proofs](w1-classical-intrinsic-sol.md) · [`protected_grid_word_step`](../../NormalityChecker/ArithmeticBalance.lean#L1473)

### Q24. Did the pre-clearing numerator problem advance?

**Lean-supported paper proof** (GF-319). The odd-state recurrence doubles the old cleared residue and adds the next Taylor term in the new denominator. A signed enclosure supplies an infinite transition schedule on bounded multiplicative scales and absolute restrictions on the pre-clearing residues. The density lower bound is **Open**. **Finite certificate.** The short rule certified 1,044 of 1,049 independently enclosed transitions at shifts 2–2049. [Taylor recurrence and absolute bounds](w1-classical-intrinsic-sol.md) · [`odd_taylor_residue_update`](../../NormalityChecker/ArithmeticBalance.lean#L1430) · [`taylor_transition_cylinder`](../../NormalityChecker/ArithmeticBalance.lean#L1443)

### Q25. Did simultaneous representations establish positive-density events?

**Paper proof** (GF-319–GF-320) for simultaneous arithmetic and absolute-enclosure constraints on local events. Using distinct representations gives protected windows and bounds on high pre-clearing residues. Positive lower density of simultaneous events is **Open**. For ln 2, bounded ratios between successive certified scales still leave a positive fraction of starts to be proved. [Absolute residue constraints](w1-classical-intrinsic-sol.md#d3--absolute-constraints-on-the-pre-clearing-residue-q25)

### Q26. Did the growing-head theory improve when restricted to first-order observables?

**Paper proof** (GF-321). The admissible consecutive head can include any set of eligible smooth seeds through (log N)ᴬ for fixed A>1, with discrepancy O((log N)<sup>−δ</sup>) for δ<1/4. A translated half-interval estimate uniform in the endpoint suffices by doubling invariance. Extending the full consecutive head or transferring the estimate to the completed logarithm is **Open**. [Growing heads](w1-classical-intrinsic-sol.md#d5--first-order-growing-heads-q27)

### Q27. Did additional radices or classical constants become tractable?

**Paper proof** (GF-320, GF-327). Radix three gives logarithmic clearing for the BC-26 schedule, and the quadratic and Gaussian log combinations protect local residues. The Padé precision-to-log-denominator ratio tends to two. Apéry, Cahen, Pell and reciprocal Fibonacci give further protected or guarded schedules. Global digit laws for those targets remain **Open**. [Other targets and assumptions](w1-classical-intrinsic-sol.md)

### Q28. What is the weakest remaining sufficient theorem for the best classical candidate?

**Paper proof** (GF-322) for the equivalence of D⁺(x;2)<1 with positive lower transition density, or positive lower mean distance of 2ʲx to the nearest integer. For binary ln 2 it suffices to prove a positive lower density of odd-rational states Cⱼ/Lₘ+E in the translated intervals [z+1/4+W,z+3/4), with E=2ᵏ/(m+1) and W=2ᵏ/(m+1)² as defined by the recurrence. This **Conditional** application is an exact transition test with **Open** arithmetic input. [Necessary and sufficient moving-interval test](w1-classical-intrinsic-sol.md#a-single-explicit-arithmetic-theorem-suffices-for-strict-discrepancy) · [`taylor_transition_cylinder`](../../NormalityChecker/ArithmeticBalance.lean#L1443)

## Partitions and Lambert

### Q29. Did elementary or analytic bank widths improve?

**Paper proof** (GF-323). The trimmed extrapolation gives broad twisted scalar subset-sum banks with maximum cofactor O((log p)⁶(log log p)²), uniformly in the twist, and a colored variant for allocation. The narrower [H,2H) exponent below seven is **Open**. [Elementary bank construction](w1-partitions-lambert-sol.md)

### Q30. Did positive partition deadlines approach the logarithmic lower bound?

**Paper proof** (GF-323–GF-324, BA-156). The elementary positive dyadic partition closes by O(N(log N)⁶(log log N)⁵). The inherited stronger analytic bound is O(N(log N)⁴(log log N)¹⁴/(log log log N)⁹). An O(N log N) deadline would force growing overlap, of order at least log log N under the stated record bound. Such a deadline is **Open**. [Deadline and overlap](w1-partitions-lambert-sol.md#e2e3-global-deadlines-and-variable-overlap) · [`variable_overlap_record_bound`](../../NormalityChecker/ArithmeticBalance.lean#L1087)

### Q31. Did controlled-overlap partitions yield actual digit-mean conclusions?

**Lean-supported paper proof** (GF-326, BA-149) for the opposite-bias controls. Positive cap-two patterns (2,1ᵃ,0,1ᵇ) with a+b fixed have identical interval profiles and packet popcounts, but completed one-frequency (a+1)/(a+b+2). Swapping a and b reverses the bias. The carry telescope identifies the needed actual average, which is **Open** for the native positive partition. [Cap-two controls](w1-partitions-lambert-sol.md) · [`cap_two_popcounts_insufficient`](../../NormalityChecker/ArithmeticBalance.lean#L1077)

### Q32. Did packet cancellation produce a useful intrinsic theorem?

**Lean-supported paper proof** (GF-325) for prescribed depth drops with any fixed even number of deepest atoms, simultaneously in any fixed number of disjoint completed packets. Lean checks two four-atom seeds and one 17-atom packet with native depth 2059 and reduced depth 2058. The general CRT and completion argument is written. The resulting packets supply no intrinsic frequency law of the entire logarithm. [Depth-drop proof](w1-partitions-lambert-sol.md) · [`four_tied_atoms_depth_drop`](../../NormalityChecker/ArithmeticBalance.lean#L1040) · [`simultaneous_four_atom_seed_drop`](../../NormalityChecker/ArithmeticBalance.lean#L1055)

### Q33. Did critical squarefree Lambert receive a decisive carry classification?

**Paper proof** (GF-328, GF-331) gives the exact critical E∗(2) carry in terms of weighted boundary flux, finite floor brackets under a flux envelope, and a two-way collision-entropy comparison for stationary cluster laws. The arithmetic mean carry and hypotheses needed for the full-rate collision criterion remain **Open**. [Flux and collision proofs](w1-partitions-lambert-sol.md)

### Q34. Did ordinary E(4) receive a first-order classification?

**Paper proof** (GF-328) reduces ordinary E(4) to a comparison of its mean carry against (Cτ−1)/2, where Cτ is the inherited mean divisor-count popcount per source. The threshold lies in [0.169556073382,0.169557212050]. Equality would give simple normality. A uniform strict comparison would give bias. All three outcomes remain **Open**. [Ordinary Lambert carry criterion](w1-partitions-lambert-sol.md)

### Q35. Did the signed thresholds descend?

**Open** for descent of the signed binary thresholds at stretches 15 and 14. The **Paper proof** (GF-329, BA-150) gives the necessary displacement spread 4k(L+3)−(3L+2) and the upper supply bound 7/60 per octal digit for source-disjoint long packets with L≥11 at stretch three. The **Conditional** first-order projection test (GF-330) still needs an arithmetic estimate. [Signed packet and projection proofs](w1-partitions-lambert-sol.md)

### Q36. Did actual multi-source arithmetic realize the unbounded coupling mechanism?

**Open** for native arithmetic realization at sufficient density. The inherited GF-295 coupling shows arbitrarily many sources can be needed in the octal model. The **Paper proof** (GF-329, BA-150) tightens the physical displacement and supply conditions, while a **Finite certificate** calculates the sharp single-source displacement thresholds. A supply bound for complete arithmetic packets and a binary carry-credit transfer remain open. [Physical displacement and packet supply](w1-partitions-lambert-sol.md)

### Q37. Did any fixed Lambert value acquire an exact limiting frequency?

**Lean-supported paper proof** (GF-342) gives exact limiting frequencies for fixed strict divisibility-chain Lambert series, including the geometric binary increment-doubling case with one-frequency 0.53701074643456627…. For critical squarefree E∗(2), ordinary E(4) and the unresolved signed stretches, GF-328 and GF-330–GF-331 reduce the question to arithmetic estimates that remain **Open**. [Divisibility-chain word laws](w1-wildcard-sonnet.md#4-the-local-recursion-and-exact-word-frequencies) · [Carry and projection reductions](w1-partitions-lambert-sol.md) · [`lambert_chain_prefix_from_tail`](../../NormalityChecker/ArithmeticBalance.lean#L1365)

## General discovery

### Q38. Did mixed-degree polynomial clocks acquire stronger exact laws?

**Paper proof** (GF-332). Exact linear dependence in a number field computes the minimal polynomial of every mixed-clock word frequency. Rationality of one oriented zero-site mass tests rationality of all word frequencies, and the same law decides simple normality within the stated class. Explicit two-clock sign densities with an independent higher-degree head realize further algebraic laws. [Mixed-clock proof](w1-general-discovery-sol.md#1-mixed-degrees-algebraic-realization-and-joint-laws)

### Q39. Did higher finite normality orders occur in fixed undilated functions?

**Paper proof** (GF-333). A descending prime-power pass computes the undilated theta drift core, with zero local drift at 3ᵃ for a≥2, and gives the order-preserving lifts of the known order-two core 164,365. GF-345 supplies **Finite certificates** of order-one tables at 1,001,155 and 1,001,755. Order three and a second order-two core remain **Open**. [Drift-core proof](w1-general-discovery-sol.md#21-exact-local-theta-drift-and-a-closed-core-formula) · [Theta replay](computational-research-handoff.md#theta-extension)

### Q40. Did Euler square or higher modular powers receive new digit laws?

**Paper proof** (GF-334, BA-157). Primitive-root odd prime powers give a mixture of the uniform law and oriented constant-word mass for the specified Euler and Euler-cube operators when bᵏ divides p−1. Equality of the two oriented zero masses is the binary balance test. An actual Euler-square tail transfer reduces its balance to a signed preceding-gap limit. First-order balance for that square and higher CM powers is **Open**. [Euler and completed-tail proofs](w1-general-discovery-sol.md#2-undilated-theta-and-euler-operators)

### Q41. Did reciprocal Fermat or increment-doubling theory advance?

**Paper proof** (GF-335) gives local histogram edits for all word frequencies, affine and joint laws under the stated clock conditions, and a substitution test for extremal endpoints. A **Finite certificate** places the common binary discrepancy of increment-doubling and its reciprocal Fermat complement in [0.211806683357029269532497,0.211806683357029269532498]. GF-343 tightens the enclosure to [0.211806683357029269532497753,0.211806683357029269532497755]. [Increment and substitution laws](w1-general-discovery-sol.md#3-increment-clocks-affine-maps-and-substitutions) · [Outward discrepancy enclosure](w1-wildcard-sonnet.md)

### Q42. Did automatic, morphic, Stern, Gould or Kempner families yield new general classifications?

**Paper proof** (GF-336) gives exact ternary order four for K<sub>3,2</sub>/(2·163ᵃ) and exact order five in base 3 and one in base 243 for K<sub>3,8</sub>/(2·487ᵃ), a≥1, with **Finite certificates** for the core tables. The same result classifies periodic dyadic Stern and Gould weights at moduli coprime to six. For odd d=3ᵉm, 3∤m, GF-337 gives exact positive Gould discrepancy 1/(2ᵉm) by **Lean-supported paper proof**. [Kempner and recurrence weights](w1-general-discovery-sol.md#4-a-composite-kempner-ladder-and-periodic-recurrence-weights) · [`gould_height_divisibility`](../../NormalityChecker/ArithmeticBalance.lean#L1384) · [`gould_discrepancy_cell`](../../NormalityChecker/ArithmeticBalance.lean#L1399)

### Q43. Did remaining Stoneham, reciprocal or constructive normality research advance?

**Lean-supported paper proof** (GF-338) gives normality of every rational polynomial of degree 256 or 4pʳ, r≥0 and p∈{616318177,164511353}, at α(b,2) for odd b. Its **Finite certificates** are a 582-cell partition and two closed orbits. **Paper proof** (GF-339, BA-151) shows distinct reciprocal packet residues alone permit Weyl mean tending to one. GF-340 proves rationally related cap-M clock laws with almost-sure O(N<sup>−1/2+ε</sup>) decay of fixed nonzero Weyl modes under its hypotheses. The explicit construction rate and remaining degree and reciprocal cases are **Open**. [Stoneham, reciprocal and cap-M proofs](w1-general-discovery-sol.md#5-stoneham-reciprocal-obstructions-and-mixed-radix-cap-sets) · [Lean retention transfer](../../NormalityChecker/StonehamPolynomialRetention.lean#L161)

## Wildcards

### Q44. Which unexpected mathematical structures were discovered?

**Lean-supported paper proof** (GF-341–GF-342). A degree-d irrational polynomial phase concentrates its joint law on a translated subtorus, and Fourier inversion turns a primitive relation among d+1 positions into a divisibility test for uniform digits. Independently, the reflected ruler columns of a strictly divisible Lambert chain converge b-adically to the dual Lambert value, which controls local corrections to greedy words. [Polynomial phases](w1-wildcard-sol.md) · [Lambert reflection](w1-wildcard-sonnet.md) · [`polynomial_phase_relation`](../../NormalityChecker/ArithmeticBalance.lean#L1216) · [`lambert_chain_reflection`](../../NormalityChecker/ArithmeticBalance.lean#L1280)

### Q45. Which became complete theorems?

**Lean-supported paper proof** (GF-341–GF-342). The one-relation test is exact, degree pᵃ in radix p is uniform through at least d+⌊d/2⌋, and a ternary cubic with irrational leading coefficient has exact order four. Divisibility-chain Lambert numbers have exact word laws, O<sub>L</sub>(log² N) counting error, an orbit measure carried by a set of Hausdorff dimension zero, and universal finite-order caps in their defining bases (BA-152). [Polynomial theorem](w1-wildcard-sol.md) · [Lambert word and measure theorems](w1-wildcard-sonnet.md) · [`relation_fourier_divisibility`](../../NormalityChecker/ArithmeticBalance.lean#L1262) · [`lambert_chain_cleared_prefix`](../../NormalityChecker/ArithmeticBalance.lean#L1348)

### Q46. Which can be converted into new computational decision procedures?

**Paper proof** (GF-341) for finite polytope integration and a terminating exact order decision for algebraic translated phase. **Lean-supported paper proof** (GF-342) gives an effective correction series for chain word laws and an explicit order cap. **Finite certificate** (GF-343–GF-344) for rational enclosures and standalone replay. The O(K+L) figure is a count of correction digits for K terms of an L-word law. Initialization and integer bit costs are separate. [Polynomial algorithm](w1-wildcard-sol.md#4-exact-finite-algorithm-and-a-cutoff) · [Lambert algorithm](w1-wildcard-sonnet.md) · [Adapters](w1-engine-proof-accessibility-sol.md)

### Q47. Which merit standalone publication?

**Lean-supported paper proof** (GF-341–GF-342). The primitive-relation criterion and exact ternary cubic order form a self-contained polynomial-phase candidate. Lambert reflection and exact digit laws across arbitrary strict divisibility chains form a separate candidate. The reciprocal Fermat special case already has the compiled ten-page Candidate L (GF-335, GF-343). Priority, specialist review and owner release approval remain open. [Polynomial priority note](w1-wildcard-sol.md#6-historical-priority) · [Lambert priority note](w1-wildcard-sonnet.md) · [Candidate L](../../papers/candidate-l-reciprocal-fermat-v1/README.md)

### Q48. Which exploratory limitations were established?

**Paper proof** (GF-341) bounds the exact polynomial order via the sparse relation geometry, and the prime-power sufficient bound can be strict. **Lean-supported paper proof** (GF-342, BA-152) gives universal failure by L=10, 6, 5 and 3 for b=2, 3, 4 and 10, respectively, and a doubly exponential lower bound for seeing all L-words. A closed form for the geometric binary one-frequency or the discrepancy-minimizer identification remains **Open**. [Polynomial cutoff](w1-wildcard-sol.md#4-exact-finite-algorithm-and-a-cutoff) · [Lambert limits](w1-wildcard-sonnet.md)

## Search engine

### Q49. Which actual owner-provided search results were imported?

**Finite certificate** (GF-344–GF-345). The handoff records owner-supplied observations: ln2-grind at 226,464/1,071,612 units, log-multi at 27,520/691,866, theta-order3 at 2,048/2,048 enumerated with 2,046 evaluated, and mixed-clocks at 800/800. The owner’s original theta replay files were absent from the checkout. The repository carries a zero-float reconstruction and private checkpoint fixtures. [Production findings and replay provenance](computational-research-handoff.md)

### Q50. Which were genuinely new mathematical discoveries?

**Finite certificate** (GF-345) for new exact tables at 1,001,155 and 1,001,755. The two half-periods are 200,230 and 200,350, with zero drift, equal one-bit counts and unequal pair counts. The **Paper proof** GF-290 turns the tables into exact binary order one. The broader mixed-clock settings and recovery fixtures are engineering advances. The exact replay covers these two denominators beyond one million. [Theta reconstruction](computational-research-handoff.md#theta-extension) · [Exact receipt](theta-extension-receipt.json)

### Q51. Which new first-order and order-extension search modes were implemented?

**Finite certificate** (GF-344) for the balance, complement and phase tests, rational order-extension solver with replayable duals, aligned-radix transfer checks, and the short Taylor-transition recurrence. Accurately labeled finite observations and submitted assumptions appear in the report. Limiting arithmetic requires its own proof. [First-order and order-extension adapters](w1-engine-proof-accessibility-sol.md)

### Q52. Was a useful proof-accessibility frontier established?

**Finite certificate** (GF-344). The frontier compares verified conditions and supported conclusions by inclusion, and missing conditions and named arithmetic obligations by reverse inclusion, for matching target, radix, scope, objective and evidence class. It reports multiplicity and original cost units. R6’s attribution repairs preserve the distinction between verified arithmetic and assumptions supplied by a certificate. [Frontier and R6 repairs](w1-engine-proof-accessibility-sol.md)

### Q53. Which finite-family arithmetic search capabilities were added?

**Finite certificate** (GF-344) for the native ownership sieve, tagged coefficient and Lambert pair replay, finite carry models and exact orbit or denominator checks. The sieve recognizes the binary and ternary native families of GF-306 and exports bounded evidence for their decompositions. Aggregate carry for ln 2 remains **Open**. [Native family adapters](w1-engine-proof-accessibility-sol.md#t4-and-t5--balance-identities-and-native-families) · [`prime_ray_unique`](../../NormalityChecker/ArithmeticBalance.lean#L442)

### Q54. Did broader representation searches improve the strongest useful candidates?

**Finite certificate** (GF-344). Exact nullspace enumeration and schedule-separated caching agree with exhaustive search on the replayed domains. Reports use the whole stored population, track positive usable windows and signed precision-minus-clearing margins, and support broader mixed-degree options. These improve search coverage and attribution, with no proved stronger whole-orbit law for ln 2. [Broader representations](w1-engine-proof-accessibility-sol.md#t6--broader-representations) · [Whole-database rankings](computational-research-handoff.md#reports-and-evidence)

### Q55. Which formerly theoretical classifications can now be searched without LLM calls?

**Finite certificate** (GF-344–GF-345). The offline catalog has 35 capabilities and 34 replayable checkers. Wave II added divisibility-chain reflection and word laws, Gould discrepancy, multi-radix Kempner order, theta drift cores and finite Taylor transition checks. Each result is interpreted under its documented theorem and arithmetic hypotheses. [Wave II checkers](w1-engine-proof-accessibility-sol.md#t7--wave-ii-discovery-and-r6-resolution)

### Q56. Can the owner safely upgrade and resume Ubuntu search workloads?

**Finite certificate** (GF-344). The tested upgrade uses a sealed snapshot, writable-copy schema migration, pinned checker revisions for old cursors, and explicit reissuance of historical certificates for a new checker. Byte-limit subdivision checkpoints and targeted retry preserve committed progress. The Hail suite passed 112/112, including Linux process-identity and signal paths plus current-checker launch and restart. The fixture receipts cover private database copies. [Upgrade and rollback](computational-research-handoff.md#upgrade-from-an-existing-checkpoint) · [Linux receipts](w1-engine-proof-accessibility-sol.md#t8-and-t9--deployment-and-verification)

## Verification performance

### Q57. Which stages consumed the most verification time?

**Finite certificate** (GF-346). The full gate’s heavier stages are Lean builds when artifacts need refreshing, exact kernel replays across the library and the exclusive full axiom audit and root replay. The isolated discovery run took 49.717 s. The recorded full wall times include planning, reporting and receipt writes. The published table gives total times for each tier and no numerical ranking of every stage. [Verification architecture and benchmarks](dependency-aware-verification.md)

### Q58. Which duplicate checks were eliminated?

**Finite certificate** (GF-346). One discovery process runs the unit suite, one Lake request supplies Lean outputs, and exact-module replay avoids the legacy prefix match replaying child modules a second time. The full planner coalesced 315 duplicate requests into a DAG of 338 distinct checks at the measured snapshot. [Duplicate-work audit](dependency-aware-verification.md#duplicate-work-audit)

### Q59. Is the dependency-aware planner conservative and reproducible?

**Finite certificate** (GF-346). The graph derives Lean imports, Python dependencies and shared inputs. Integration fills the reverse closure and prerequisite replays. Keys include command, inputs, transitive content, fingerprinted tools, environment and relevant Git state. Global, unmapped, deleted or renamed inputs and incompatible baselines trigger full fallback under the documented rules. An explicit base is advisory. [Dependencies and fallback](dependency-aware-verification.md) · [R1](r1-review-infra-sonnet.md)

### Q60. Did adversarial cache-invalidation tests pass?

**Finite certificate** (GF-346). The repaired suite has 26 tests, including adverse input and cache cases. Content and toolchain changes invalidate reuse, corrupt or failed receipts yield no pass, mid-run input changes prevent receipt publication, and stale or unsuitable baseline cases select fallback as documented. Hail also verified timeout cleanup of a spawned Linux child. [Cache trust and Hail smoke test](dependency-aware-verification.md) · [Verification-tier tests](../../scripts/test_verification_tiers.py)

### Q61. What measured speed improvements were achieved?

**Finite certificate** (GF-346). Hail dev ran 10 checks in 23.19 s cold and reused all 10 in 3.95 s warm, about 5.9× for that repeat. Trusted integration ran 13 and reused 47 in 83.58 s. Full ran all 338 without reuse in 450.12 s and 412.60 s on two snapshots. The historical sequential gate took about 37 minutes on a different host and revision. [Hail trial conditions and timings](dependency-aware-verification.md#hail-benchmarks)

### Q62. Can subsequent phases safely use incremental verification closeouts?

**Finite certificate** (GF-346) for this workflow. Dev is for local changed-module feedback. Integration can close incremental work against a compatible trusted full receipt and falls back when the documented trust conditions fail. The release and CI gate remains full and uncached. The Phase 44 closeout receipt belongs in `notes/phase44/verification.md` after Hail and CI complete. [Verification tiers](../../docs/verification.md#verification-tiers)

## Publication and overall assessment

### Q63. Which repaired manuscripts received successful independent reconstruction?

**Paper proof** reconstruction in P1 covered Paper A’s frequency transfers, B’s scalar banks and all-cutoff assembly, and C’s endpoint and fiber formulas. For D, reconstruction verified the cited Granville–Soundararajan Corollary 1 as **External input**, signed floors, finite replays and Lean anchors. Explicit analytic bridges remained to be written. P1 verdicts were A–C “Sound with minor repairs” and D “Revise before release”. Wave II commit `6219ed4` repaired and rebuilt all four. [P1 copy hashes, reconstructions and verdicts](w1-p1-manuscript-rereview-sol.md)

### Q64. Which manuscript gates remain unresolved?

**Open.** Human specialist review, priority and venue or AI-use policy gates remain, alongside owner approval. Paper D still merits specialist reading of the signed comparison, radix transfer and strengthened analytic bridges. Candidate L has an unresolved priority comparison and an outlined coprime-quotient extension. Package pins and final author/disclosure choices depend on the release workflow. [Specialist gates](w1-p1-manuscript-rereview-sol.md#phase-43-gate-reconciliation) · [Publication packets and decisions](w1-publication-glossary-sonnet.md)

### Q65. Which papers are ready for owner-approved publication or targeted specialist review?

Seven candidate packages have compiled PDFs. A–D have repaired Hail builds (16, 17, 19 and 23 pages), and the new Candidate L is ten pages with 11,334 replay assertions. The repaired primary batch A–D and Candidate L are available for targeted specialist review, with B the clearest repaired bank reconstruction. E remains a conditional sequel, and VII v2 is a revision of the existing record. Publication readiness remains **Open** pending the respective gates and owner decision. [P1 verdicts](w1-p1-manuscript-rereview-sol.md) · [Candidate inventory](../../papers/CANDIDATES.md) · [Candidate L packet](../../papers/candidate-l-reciprocal-fermat-v1/README.md)

### Q66. Were publication records and external instructions reconciled?

The alphaXiv setup audit reconciled the five-part AI disclosure fields and license options, added missing candidate keywords, and recorded source-pin, model-version and description gaps. No alphaXiv record or submission was created. Verified source inputs such as D’s journal corollary are **External input**. The owner controls final identifiers, metadata and publication decisions. [Setup audit and release process](w1-publication-glossary-sonnet.md#3-audit-of-the-alphaxiv-packets-against-the-11-items-of-section-p3) · [Submission policies](../../papers/submission/POLICIES.md)

### Q67. Which new results are fully kernel-verified?

**Kernel-verified** for the exact 77 public statements under their Lean hypotheses. GF-300–GF-302 and GF-313 are kernel-verified registry results. The other mapped GF entries use finite identities or conditional criteria with written deductions, including exact-order and asymptotic claims. The audit counts 25 additional generated equations for this module. [Full declaration, line and result map](formal-phase44.md) · [`binary_simply_normal_iff_mean`](../../NormalityChecker/ArithmeticBalance.lean#L131) · [`cyclotomic_period_balance`](../../NormalityChecker/ArithmeticBalance.lean#L1015)

### Q68. Which new mathematical limitations were established?

The following 16 limitations received permanent IDs. [Registry blueprint and evidence](w3-synthesis-registry-blueprint-sol.md)

- **BA-144** · **Lean-supported paper proof**. Protected short-offset prime poles prevent exact Taylor-head reflection (GF-303). [Proof](w1-arithmetic-balance-sol.md)
- **BA-145** · **Paper proof**. Raw Taylor digit-mass budgets diverge on both complement sides (GF-304). [Proof](w1-arithmetic-balance-sol.md)
- **BA-146** · **Paper proof**. Vanishing circle error can coexist with persistent digit mismatch (GF-305, GF-311). [Proof](w1-balance-families-sonnet.md)
- **BA-147** · **Lean-supported paper proof**. Bounded-offset unweighted reset packets miss large prime seeds (GF-308). [Proof](w1-finite-family-sol.md)
- **BA-148** · **Paper proof**. The BC-26 rate 3/4 cannot match same-index integer-radix lanes (GF-327). [Proof](w1-partitions-lambert-sol.md)
- **BA-149** · **Lean-supported paper proof**. Cap-two interval profiles and popcounts permit opposite completed bias (GF-326). [Proof](w1-partitions-lambert-sol.md)
- **BA-150** · **Paper proof**. Seven-unit octal packets require wide physical displacement (GF-329). [Proof](w1-partitions-lambert-sol.md)
- **BA-151** · **Paper proof**. Distinct reciprocal residues can have Weyl mean tending to one (GF-339). [Proof](w1-general-discovery-sol.md)
- **BA-152** · **Paper proof**. Strict divisibility-chain Lambert constants have radix-uniform finite-order caps (GF-342). [Proof](w1-wildcard-sonnet.md)
- **BA-153** · **Paper proof**. Finite catalogues with fixed prime axes and smooth seeds miss new primes (GF-306). [Proof](w1-finite-family-sol.md)
- **BA-154** · **Paper proof**. The first-order Stoneham cyclic descent vanishes at some degree-two cuts (GF-338). [Proof](w1-general-discovery-sol.md)
- **BA-155** · **Paper proof**. Finite-order radix-power transfer requires phase information (GF-315). [Proof](w1-order-extension-sol.md)
- **BA-156** · **Lean-supported paper proof**. Near-logarithmic dyadic deadlines force growing open-group overlap (GF-324). [Proof](w1-partitions-lambert-sol.md)
- **BA-157** · **Paper proof**. Primitive-root Euler prime-power operators have deficient word laws in the stated regime (GF-334). [Proof](w1-general-discovery-sol.md)
- **BA-158** · **Paper proof**. A reflection-invariant circle law can retain a seam defect without exact seam hits (GF-307). [Proof](w1-finite-family-sol.md)
- **BA-159** · **Kernel-verified**. Complement-invariant data cannot identify the sign of binary bias (GF-311). [Proof](w1-balance-families-sonnet.md)

### Q69. Did any permanent benchmark status change?

**None.** The 50 fixed classical constants and 27 arithmetic families retain all benchmark status fields. New proof and obstruction pointers record their exact scopes. Existing **External input** stays attributed to its named source, **Finite certificates** retain their bounded or replay scope, and unresolved statuses remain **Open**. [Benchmark audit and unchanged status fields](w3-synthesis-registry-blueprint-sol.md#3-benchmark-audit) · [Progress](../../docs/benchmarks/progress.md)

### Q70. How did Phase 44 advance each of the four permanent research objectives?

All four objectives advanced. **Normality** gained finite-order transitions (GF-312–GF-317, GF-336, GF-341) and Stoneham retention (GF-338, **Lean-supported paper proof**). **Nonnormality** gained exact-order failures, universal strict-chain caps and Euler prime-power restrictions (GF-334, GF-341–GF-342, **Paper proof** or **Lean-supported paper proof** as mapped). **Digit distributions** gained exact increment, Gould and Lambert-chain word or discrepancy laws (GF-335, GF-337, GF-342) and outward **Finite certificates** (GF-343), plus classical-window criteria (GF-318–GF-322). **Limitations** gained BA-144–BA-159, including seam defects, prime-reset obstructions, phase restrictions and supply bounds. Intrinsic first-order classifications of the unresolved classical targets are **Open**. [Standing objectives](../../docs/research-objectives.md) · [Principal results](../../docs/principal-results.md) · [Formal map](formal-phase44.md)
