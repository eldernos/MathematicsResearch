# Phase 43 final checkpoint

**Cross-provider AI review is not independent human peer review.** The checkpoint uses **Kernel-verified** for the stated Lean declarations, **Lean-supported paper proof** for written deductions with formal ingredients, **Paper proof** for written arguments, **Finite certificate** for exact bounded checks, **Conditional** for deductions requiring an unproved hypothesis, **External input** for invoked mathematical results, and **Open** for unresolved claims. Digit counts without a transfer theorem describe only their tested prefixes. [Research objectives and evidence classes](../../docs/research-objectives.md)

## Executive summary

| Area | Phase 43 closeout |
| --- | --- |
| Research and adversarial review | Stage 0 initialization and source audit, 13 Wave I assignments (including the cross-listed Stage 0 audit), 3 Wave II assignments, 2 Wave III assignments, 8 cross-provider reviews (R1–R8) and 11 repair commits. |
| Formal mathematics | 67 new authored public theorems, 82 new audit entries including 15 generated declarations, 2,974 indexed theorems after regeneration and 3,725 audited public declarations. |
| Registry and graph | Wave IV inventory of 479 results (GF-01–GF-299 within the GF family), 143 barriers (BA-01–BA-143), 411 nodes and 516 edges. The synthesis blueprint specifies the registry and graph delta from the 461-result baseline. |
| Permanent benchmarks | 50 classical constants and 27 arithmetic families. Zero status changes. |
| Research software and site | Offline arithmetic research engine with 25 adapters and 470 tests passed on Hail after the R7 repair. Searchable 75-entry `/glossary/`. |
| Campaign IX | Six Hail-compiled manuscript packages and consolidated publication and main-release readiness guides. Human review, external acceptance and deployment have their own gates. |

The closeout counts include the Wave IV integration inventory. The final integrated Hail and CI receipt belongs in `notes/phase43/verification.md`. [Assignment manifest](assignment-manifest.toml) · [Research ledger](research-ledger.md) · [Registry and benchmark blueprint](w3-synthesis-registry-blueprint-gemini.md) · [Formal theorem map](formal-phase43.md) · [Publication batch](publication-batch.md)

## Intrinsic transfer

### Q1. Did any classical constant receive a new intrinsic digit theorem?

**Yes, locally.** GF-284 proves distinct words of the actual values of ln 2 and BC-24, *L*(1, χ₋₃) = π/(3√3), on post-clearing Legendre windows. Let *q* be the radix-coprime part of the reduced denominator, *a* its clearing shift and ε the approximation error. For *u* ≥ *a*, *b*<sup>*v*−*u*</sup> ≤ *q*, 4*q*ε*b*<sup>*v*</sup> ≤ 1 and *b*<sup>*k*</sup> ≥ 2*q*, shifts *u* through *v* have distinct length-*k* words. **Paper proof** with the **Kernel-verified** spacing ingredient `post_clearing_word_distinct`. Whole-value word frequencies and bounds separating upper discrepancy from one are **Open**. [Proof and classical variants](w1-intrinsic-transfer-sol.md) · [Lean statement](../../NormalityChecker/IntrinsicDiscovery.lean#L378)

### Q2. Did the pre-clearing numerator problem advance?

**Yes.** GF-283 writes a common-denominator numerator as Σ *c* 2<sup>*M*−*e*</sup>(*L*/*d*) for terms *c*/(2<sup>*e*</sup>*d*) with *d* odd. On advancing the cutoff, multiply the old numerator by 2<sup>*M′*−*M*</sup>(*L′*/*L*), then add the new terms at that denominator. The modular floor formula and the CRT coordinates retain the actual pre-clearing phase and its carry. GF-283 bounds the upper density of twenty-four-node cutoffs of reduced depth below 22*n* − 22 by 2⁻²⁰ + 2⁻³¹ + 2/(2⁴⁵ − 2) < 10⁻⁶. BA-136 gives a common dyadic translation preserving all rational differences while varying the initial word. **Paper proof** and **Finite certificate**, with **Kernel-verified** `numerator_rescale`, `numerator_update_mod` and `numerator_floor_residue`. Cancellation in the actual joint pre-clearing harmonic sum remains **Open**. [Track A/C](w1-intrinsic-transfer-sol.md) · [Lean recurrence](../../NormalityChecker/IntrinsicDiscovery.lean#L317)

### Q3. Did any favorable representation produce a useful actual observation window?

**Yes.** GF-284 proves post-clearing slack greater than 1.27 log₂ *q* for ln 2 and 1.136 log₂ *q* for BC-24 in binary. For each prime-power radix the BC-24 clearing schedule has logarithmic depth, using indices *p*ʲ for *p* ≠ 5 and 2·5ʲ for *p* = 5. The binary windows give linearly many distinct words of linear length in the Legendre index. At index 18 the replay gives 28 consecutive words of length 61 for ln 2 and 33 of length 100 for BC-24. Quadratic reciprocal-Fibonacci approximants give another family of local windows. **Paper proof**, **External input** (PNT for the asymptotic comparisons), **Finite certificate** for the examples, and **Kernel-verified** `shifted_legendre_binary` and `bc24_coefficient_odd`. [Classical windows](w1-intrinsic-transfer-sol.md) · [Engine replay](w2-engine-feedback-sol.md)

### Q4. Did simultaneous representations constrain the same intrinsic orbit?

**Yes, at certified shifts.** GF-283 intersects the simultaneous real error intervals from seven representations of ln 2. Floor-only constraints at each shift use at most two defining endpoints. Across shifts the allowed floors satisfy *F*<sub>*j*+1</sub> ∈ {2*F*<sub>*j*</sub>, 2*F*<sub>*j*</sub> + 1}. A **Finite certificate** records 97 transition shifts in [16, 360], with cumulative menu counts 56, 94, 94, 94, 94, 94, 97, and a separate common 115-bit prefix. **Conditional:** lower density δ > 0 of such transition certificates gives *D*⁺ ≤ 1 − min(1/4, δ/2). The lower density and whole-orbit coupling are **Open**. [Intersection argument and replay](w1-intrinsic-transfer-sol.md) · [Cross-track transfer](w3-cross-track-exploitation-sol.md)

### Q5. Did the growing-head cutoff improve beyond the current super-logarithmic scale?

**Yes.** GF-285 gives power saving for full heads up to *C* (log *N*)(log log *N*)/log log log *N* for every fixed *C* > 0, a PNT-only uniformity range of order (log *N*)(log log *N*), and a sieve range *S* ≤ *c*<sub>*b*</sub>(log *N*)(log log *N*)²/log log log *N*, with discrepancy O((log *N*)<sup>−δ</sup>) in the last range. Smooth sub-heads extend to every fixed (log *N*)<sup>*A*</sup>, *A* > 1, within the hypotheses of B1.3. **Paper proof**, with **External input** from PNT and, in the relevant ranges, sieve or smooth-number estimates. `binary_active_prefix_zero_valuation` and `ternary_active_prefix_zero_valuation` give **Kernel-verified** local nondivisibility and valuation zero. This bypasses the global-modulus requirement BA-128. BA-137 bounds the complete-elimination differencing method. [B1.1–B1.4](w1-rays-remainders-gemini.md) · [Lean active-prefix lemmas](../../NormalityChecker/IntrinsicDiscovery.lean#L1241)

### Q6. Did correlated arithmetic rays produce a useful collective remainder?

**Yes, for selected groups.** GF-286 packs {70, 85, 119, 170} at density 3072/354025, and phase-aligned groups cancel the 3-adic pole on shared gaps. Their remaining odd denominator has log height Ω(*n*) in the positive-density construction. Countably many suitably scaled groups can be fully binary normal with scalings 19<sup>*a*</sup>, or exhibit simple nonnormality after the fixed multiplier *D*₀ with synchronized Mersenne scalings and limsup zero frequency > 2/3 − ε. BA-141 captures the failure of finite-stage dimension bounds to determine the countable sum. **Lean-supported paper proof** for the normal case, **Paper proof** for the Mersenne digit conclusion, and **Kernel-verified** `mersenne_synchronization_compatible` for the repaired CRT input. Native ternary four-ray groups also give strict discrepancy separation and positive lower word frequencies. [Ray proofs and repaired synchronization](w1-rays-remainders-gemini.md) · [R3](r3-review-campaign1-sonnet.md)

## Positive partitions

### Q7. Did the scalar or joint bank theorem improve?

**Yes, in both settings.** GF-282 obtains simultaneous subset-sum coverage of (ℤ/*p*<sup>*A*</sup>ℤ)<sup>*S*</sup> by the indexed vectors (*B*ᵐ/*m*, …, *B*ᵐ/*m*<sup>*S*</sup>) for *H* ≤ *m* < 2*H*, with *B* a unit and *H* of order (log *p*)<sup>4*S*+3</sup>(log log *p*)² for fixed positive *S*, *A* and sufficiently large *p*. One common subset meets all coordinates. The elementary scalar specialization gives width O((log *p*)⁷(log log *p*)²) and the same factor in the closing deadline times *N*. GF-287 also gives a small-order width (log *p*)<sup>3+θ</sup> under its order hypothesis and a joint prime-power width O((log *Q*)<sup>4*S*+4</sup>). **Paper proof.** GF-282 uses elementary Chebyshev bounds. The analytic GF-287 route invokes Breuillard–Varjú and Dobrowolski as **External input**. [Elementary bank and citation audit](s0-audit-banks-automata-cm-sol.md) · [Analytic banks](w1-partitions-sol.md)

### Q8. Did the global deadline approach *N* log *N*?

**The upper deadline improved; the near-optimal order is open.** GF-287 gives *M*<sub>*N*</sub> ≪ *N*(log *N*)⁴(log log *N*)¹⁴/(log log log *N*)⁹ for positive dyadic partitions of ln 2. The BA-129 lower bound remains *N*(log₂ *N* − 2 log₂ log₂ *N* − O(1)). An O(*N* log *N*) construction would close the order gap. **Paper proof** with **External input** for the prime estimates. [Global scheduling](w1-partitions-sol.md) · [Barrier atlas](../../docs/atlas/barriers.toml)

### Q9. Did controlled-overlap partitions acquire stronger bounds?

**Yes.** GF-287 and BA-138 give chronological and support overlap at most *K* ≥ 2, carry at most *K* − 1, and deadline O(*N U*(*N*)<sup>*K*/(*K*−1)</sup>) with *U* the bank width. With fixed dyadic support, the necessary deadline has limsup at least one after normalization by *N*(log₂ *N*)<sup>*K*/(*K*−1)</sup>. With the analytic scalar bank at cap two the upper log power is eight. The elementary common schedule gives log power (4*S* + 3)*K*/(*K* − 1) and iterated-log power 2*K*/(*K* − 1). **Lean-supported paper proof** for the cap argument using `cap_record_spacing`, `cap_step_telescoping` and `cap_exponent_threshold`. A staged cap-two construction retaining the stated minima and helper floors incurs the product of consecutive widths. [Schedules and lower bound](w1-partitions-sol.md) · [Elementary variant and cap-two persistence](w3-cross-track-exploitation-sol.md)

### Q10. Did reduced-depth cancellation improve?

**Yes.** GF-288 constructs positive dyadic groups with depth drop *M*<sub>*G*</sub> − *R*<sub>*G*</sub> = log₂ *M*<sub>*G*</sub> − 8 log₂ log₂ *M*<sub>*G*</sub> − 28 log₂ log₂ log₂ *M*<sub>*G*</sub> + O(1). The leading coefficient one is optimal with two deepest atoms under the stated depth conditions. The 29-atom packet of maximal depth 699051 has reduced denominator 2<sup>699031</sup>. **Paper proof** for the family, **Kernel-verified** `partition_packet_atoms`, `partition_packet_reduced_depth` and `partition_packet_drop` for the packet. Coefficient above one with three or more deep atoms is **Open**. [Reduced-depth construction](w1-partitions-sol.md) · [Lean packet](../../NormalityChecker/IntrinsicDiscovery.lean#L533)

### Q11. Did additional classical series admit useful partitions?

**Yes.** GF-288 localizes the original odd Taylor rows of BC-10 and BC-25 in radix 6 and BC-26 in radix 3, with deadline O(*N*(log *N*)⁵(log log *N*)³). Positive dissections preserve the represented values of harmonic differences, BBP rows, BC-24 pairs and BC-25 rows. A synchronized dissection of five coordinates including BC-26, retaining the primes of 6*b*, has deadline O(*N*(log *N*)²⁴ log log *N*); character-period blocks for BC-24–BC-26 give a common dyadic deadline O(*N*(log *N*)¹⁶ log log *N*). **Paper proof**. Standalone whole-row localization for the mixed BBP and related alphabets requires an additional bank theorem and remains **Open**. [Series localization](w1-partitions-sol.md)

### Q12. Did a partition theorem produce an intrinsic distributional consequence?

**Carry bounds follow, and whole-value distribution remains open.** GF-287 gives incoming carry ≤ *K* − 1 for the cap-*K* constructions. Carry at most one at cap two leaves an unresolved carry-state process and supplies no limiting ln 2 digit frequency. The cap-two width product in the actual staged model explains one cost of controlling overlap. **Paper proof** for the support and carry statements. [Chronology, digit support and carry](w1-partitions-sol.md) · [Width-product argument](w3-cross-track-exploitation-sol.md)

## Exact arithmetic distributions

### Q13. Did the multi-clock theorem extend beyond quadratic exponents?

**Yes.** GF-289 handles mixtures of polynomial-exponent clocks of different degrees with the paper's eventual activity, integer-exponent and coefficient hypotheses. Preserve the finite head, cancel identical active tails on their common residue classes, then compute the lowest surviving degree *r* and its waiting-time race. A stride law gives exact algebraic word frequencies in the field generated by the degree-*r* slope radicals. If every tail cancels, the rational orbit gives the law. **Paper proof** with **External input** for the cited radical independence argument, and **Finite certificates** for exact examples. R4's cancellation and indexing errors were repaired in `3e8fde5`. [Theorems E1.1–E1.2 and repair scope](w1-automata-discrepancy-gemini.md) · [R4 findings](r4-review-ef-sol.md)

### Q14. Did new exact algebraic digit-frequency laws emerge?

**Yes.** GF-289 realizes each degree *r* ≥ 2 with two clocks, using the frequency 1 − 1/(2·2<sup>1/*r*</sup>) in the binary construction. Nonextreme words have rational frequencies in the theorem's setup. **Kernel-verified** `clock_eisenstein`, `clock_root_minpoly` and `clock_frequency_minpoly` cover the exact algebra. The identification with a clock's actual word law is a **Lean-supported paper proof**. [Theorem E2.2](w1-automata-discrepancy-gemini.md) · [Lean minimal polynomials](../../NormalityChecker/IntrinsicDiscovery.lean#L765)

### Q15. Did higher finite normality orders occur within a fixed function?

**Yes, to exact order two for undilated theta.** GF-290 gives *d*<sub>min</sub>(2) = 164,365 = 5·71·463 for φ(−1/2)/*d*. The infinite family has denominators 2<sup>*j*</sup>5<sup>*a*</sup>·71·463·*M* for *j* ≥ 0, *a* ≥ 1, with *M* supported on primes ≥ 13 at which 2 has even order. At the minimum the half period is 2,310, all four cyclic two-bit counts are 2,668,050, and the three-bit counts take two unequal values, 1,334,385 and 1,333,665. BA-143 gives the peeled-core valuation bound *v*₂(ord<sub>*d*</sub>(2)) ≥ max(2, ⌈(*k*+1)/2⌉) and excludes binary order three through 10⁶. **Kernel-verified** `theta_factorization`, `theta_multiplicative_order`, `theta_half_period_power` and `theta_half_period_drift` cover arithmetic. The order conclusion uses **Paper proof** and **Finite certificate**. Existence beyond 10⁶ is **Open**. [Theta theorem](w1-automata-discrepancy-gemini.md) · [Scan, parity and scope](w3-cross-track-exploitation-sol.md)

### Q16. Did the Euler-square or higher-power classification advance?

**Yes for the general operator obstruction; the square sign problem persists.** GF-290 and BA-139 give universal positive zero-row weight for polynomial Euler operators on *E* and *E*³ at the stated coprime denominators, at least 1/(3*L*) and 1/*L* with *L* = 2 lcm(*d*, ord<sub>*d*</sub>(*b*)). At *b* = 2, *d* = 5 this forces frequency of 01 strictly below 1/4 for every nonzero polynomial operator in these two families. **Lean-supported paper proof** using `euler_zero_row`, `five_order_two_excluded` and `euler_five_order_two_excluded`. Stage 0 (GF-282) keeps the square's weighted sign **Open** and the CM fourth-power completed-digit implication **Conditional** on density-one carry control. [Euler classification](w1-automata-discrepancy-gemini.md) · [CM audit](s0-audit-banks-automata-cm-sol.md)

### Q17. Did new automatic or morphic constants receive exact discrepancy laws?

**Yes.** GF-291 applies the finite-depth endpoint criterion to Period-Doubling (binary discrepancy in [0.407904180793, 0.407904180794]), Mephisto Waltz (exact binary order two and a Mahler discrepancy formula), Tribonacci (exact 1 − 2/*b* for *b* ≥ 7 and separate hybrid values for 3 ≤ *b* ≤ 6), Baum–Sweet (one), and Sturmian controls (strict plateau inclusion *P*₂ ⊊ *P*₃). GF-292 adds rational scaling laws via fiber holonomy, for example discrepancy divided by *d* for Mephisto Waltz at odd *d* dividing *b* + 1, including *M*₂/3. **Paper proof** and **Finite certificate** for enclosures and finite graph checks. `rudin_shapiro_constant_run_carry` and `rudin_shapiro_forbidden_scaled_runs` are **Kernel-verified** run ingredients. [Automatic and morphic proofs](w1-automata-discrepancy-gemini.md) · [Mephisto Waltz extension](w3-cross-track-exploitation-sol.md)

### Q18. Did Stern or Kempner arithmetic yield new general classifications?

**Yes.** GF-293 combines a de Bruijn head and two Kempner–Mahler clocks to realize every exact order *k* ≥ 1 in every integer radix *b* ≥ 2, with word-count error O(log *N*) at fixed word length. Primitive-root lifting gives discrepancy 2/*p*<sup>*e*</sup> at qualifying odd prime powers and order max{*k* : *b*<sup>*k*</sup> divides *p* − 1}. Signed Stern clock quotients in the stated binary family have exact order one and discrepancy 1/*d* if 3 ∤ *d*, or 5/(4*d*) if 3 | *d*. Gould's prefix-sum residue densities exist for all moduli with power saving. At an odd modulus 3<sup>*e*</sup>*m* with 3 ∤ *m*, the density is uniform on the mod-*m* factor and has mass 2<sup>−*e*</sup> at 0 on the mod-3<sup>*e*</sup> factor, with mass 1/(2<sup>*t*+2</sup>3<sup>*e*−1−*t*</sup>) at any residue of valuation *t* < *e*. **Paper proof** with **Finite certificate** examples, **External input** for the cited dimension and Stern results, and **Kernel-verified** Gould recurrences and valuation, including `gould_commutator` and `gould_valuation`. [Kempner–Mahler, Stern and Gould laws](w1-automata-discrepancy-gemini.md)

## Lambert and other general frontiers

### Q19. Did critical squarefree discrepancy cross a further meaningful milestone?

**The bound improved below 0.9942; 0.99 remains open.** GF-273 gave 0.994447110 in Phase 42. GF-282 independently replayed the same forward certificate to give 0.994440814 and directed frequency floor 0.387486349. GF-294 uses directed shorter-path transfer to give *D*⁺(*E*∗(2); 2) ≤ 0.994137369. **Paper proof** with **Finite certificates** for the directed rational bounds. The exact discrepancy is **Open**. [Stage 0 replay](s0-audit-banks-automata-cm-sol.md) · [Directed discrepancy proof](w1-lambert-frontiers-sol.md)

### Q20. Did the critical or ordinary carry comparison cross its decisive threshold?

**The decisive comparisons remain open.** The mean critical carry relative to 1/2 and the ordinary carry thresholds for simple normality were unresolved. GF-294 gives reflected stationary controls with identical unweighted block-sum laws at every width, identical raw cylinder laws through any prescribed width and mean carries 1/8 and 7/8. For ordinary *E*(4) the carry threshold is *m* − 1/2 at raw intensity *m*. Uniform marginal controls also give comparison probabilities 1/*u* and 1 − 1/*u* on *u* phases. These are **Paper proof** controls with **Finite certificate** examples. The required arithmetic coupling is **Open**. [Carry and comparison controls](w1-lambert-frontiers-sol.md)

### Q21. Did positive intrinsic entropy advance?

**Yes at the transfer step.** GF-294 gives a factor O(*w* + 1) comparison in both directions between packed-raw and completed-block collision probabilities, uniformly over stationary prefix limits. Their unnormalized collision entropies differ by O(log(*w* + 2)), giving equal rates. **Lean-supported paper proof** using `collision_slice_bound`. A positive raw collision-entropy rate remains **Open**. [Collision-entropy proof](w1-lambert-frontiers-sol.md) · [Lean slice bound](../../NormalityChecker/IntrinsicDiscovery.lean#L1097)

### Q22. Did an individual multiple-one word receive a positive lower frequency?

**No individual new multi-one word has a proved positive lower frequency at critical stretch.** GF-294 constructs a single upper interval testing a family of two or three short words and gives plateau limitations. It does not isolate a particular word 10<sup>*g*</sup>1. **Paper proof** and **Finite certificate** for the family tests; the individual positive lower frequency is **Open**. [Short-word interval tests](w1-lambert-frontiers-sol.md)

### Q23. Did the signed simple-nonnormality thresholds descend?

**The thresholds stayed at 16 for ordinary signed binary and 15 for squarefree signed binary.** The first open ceilings remain 0.502541799 and 0.506904887 respectively. The phase convergence and joint comparison controls clarify the further estimate needed to cross 1/2. **Paper proof** for the controls, **External input** for the inherited phase law where invoked, and **Open** at the first smaller stretches. [Signed comparison and phase limits](w1-lambert-frontiers-sol.md) · [Paper D](../../papers/candidate-a-signed-lambert-v2/README.md)

### Q24. Did octal classification of ordinary *E*₊(8) advance?

**Yes for pricing; classification remains open.** GF-295 and BA-140 give packets of *L* + 4 negative sources spanning 3*L* + 2 octal digits, saving exactly seven jointly and zero for every proper subset. Arbitrarily large packets can escape every fixed source-count budget. **Kernel-verified** `octal_subset_cost_state`, `octal_packet_saving` and `octal_full_packet_saves_seven` prove the finite packet claim. Achieving the sufficient margin > 0.118194622 per digit by seven-unit groups would require source-disjoint density > 0.016884946 per digit, which is **Open** for *E*₊(8). [Octal construction and arithmetic gap](w1-lambert-frontiers-sol.md) · [Lean pricing](../../NormalityChecker/IntrinsicDiscovery.lean#L983)

### Q25. Did Stoneham, reciprocal, cubic or cap-\(M\) research produce substantial new results?

**Yes for cap-*M*.** GF-294 proves a mixed-radix block-law total-variation bound min(1, *C*(*Q D*<sup>−η</sup>)<sup>1/(*r*+1)</sup>) for *r* analytic functions with real-linearly independent derivatives, product alphabet size *Q* and minimal start scale *D*. The distribution comes from an unpaired cap-*M* continued-fraction Bernoulli measure with strictly positive weights on at least two digits. Starting positions may differ arbitrarily. The cap-set covering bound gives a complementary lower bound 1 − *C′ V*<sup>*d*</sup>/*Q* for maximal endpoint scale *V* and dimension *d*. **Paper proof** with Li's Fourier decay as **External input**. Target exceptions for Stoneham powers, actual mixed-prime Stoneham discrepancy, prescribed-start reciprocal cancellation and unbounded cubic Lambert cancellation remain **Open**. [Cap-M window theorem and open branches](w1-lambert-frontiers-sol.md)

## Wildcards

### Q26. What genuinely unexpected mathematical opportunities were identified?

GF-296 arose from counting the positions covered by the first significant coefficient in a lacunary power, which revealed a second discrepancy term sensitive to coefficient positions. GF-297 arose from the reciprocal-minus series *R*<sub>*b,c*</sub> = Σ<sub>*n*≥1</sub> 1/(*b*<sup>*c*ⁿ</sup> − 1), whose prefix repeats with a final increment. GF-298 turns aligned prefix copies and the modular counter into positive-frequency disjunctivity and quotient tiling. **Paper proof**, with **Finite certificates** for exact instances and **Kernel-verified** `prefix_numerator` and `prefix_counter` for the underlying recurrence and congruence. [Lacunary opportunity](w1-wildcard-sol.md) · [Increment-doubling opportunity](w1-wildcard-sonnet.md) · [Quotient development](w3-cross-track-exploitation-sol.md)

### Q27. Which became complete theorems?

GF-296 proves the two-term lacunary-power gap. With *T* = log *N*, the numerator of the expression for 1 − *D*<sub>*N*</sub> is *T*<sup>*k*+1</sup> − 2*k T*<sup>*k*</sup> log *T* + O(*T*<sup>*k*</sup>), with denominator *N k*! (log λ)<sup>*k*</sup> log *b* for exponent growth ratio λ and the fixed power *k*. GF-297 proves that the length-*c*<sup>*k*+1</sup> prefix is *c* − 1 copies of the length-*c*<sup>*k*</sup> word followed by that word plus one, and establishes all word-frequency limits, with error O(log *N*/√*N*) at each fixed width. At *b* = *c* = 2 the one frequency is 1 − ½ Σ<sub>*k*≥1</sub> *v*₂(*w*<sub>*k*</sub> + 1)/2<sup>*k*</sup>, where *w*<sub>*k*</sub> is the length-2<sup>*k*</sup> binary prefix read as an integer. It begins 0.53701074643456627472. GF-298 proves positive limiting frequency for every word, an atomless limiting orbit measure, strong finite-state dimension zero and simple nonnormality of *R*<sub>*b,c*</sub>, with reflection giving one frequency 0.46298925356543372528… for the reciprocal Fermat constant 1 − *R*<sub>2,2</sub>. For every positive *d* coprime to *b*, the quotient's limit measure is the equal mixture of the *d* translated copies compressed by *d*, giving discrepancy *D*∞/*d*. **Paper proof** with **Kernel-verified** prefix, carry and finite complement identities including `fermat_reciprocal_finite` and `binary_fermat_complement_finite`. **Finite certificate** encloses the common binary discrepancy in [3725803421895/17592186044416, 3726468153145/17592186044416] ⊂ (0.211787, 0.211826). [Lacunary gap proof](w1-wildcard-sol.md) · [Prefix and frequency laws](w1-wildcard-sonnet.md) · [Orbit and quotient laws](w3-cross-track-exploitation-sol.md)

### Q28. Which established new limitations?

BA-142 shows that exactly preserving the coefficient multiset in each dyadic shell can change the second-order discrepancy coefficient from −4 to −2. `shell_coefficient_multiset` certifies the structural rearrangement, and the coefficients follow by **Paper proof**. GF-298 separates disjunctivity, even with every limiting word frequency positive, from positive strong finite-state dimension and from simple normality. The three conclusions hold simultaneously for the reciprocal Fermat constant. [Shell-rearrangement proof](w1-wildcard-sol.md) · [Disjunctivity and dimensions](w3-cross-track-exploitation-sol.md)

### Q29. Which warrant further exploitation or manuscript preparation?

GF-296's recurrence and geometric power families and BA-142's shell counterexample form one manuscript candidate. GF-297–GF-298's exact recurrence, ruler frequency, reflected Fermat law and quotient tiling form another. Promising **Open** extensions include a sharper symbolic form for the discrepancy, classifications of signed increment words and extensions to new clock families. R1 and R8 audited their source arguments and recorded repair findings. [Lacunary follow-up](w1-wildcard-sol.md) · [Increment-word escalation hooks](w1-wildcard-sonnet.md) · [R8 review](r8-review-w3-exploitation-gemini.md)

## Arithmetic research engine

### Q30. Which existing engine components were integrated?

GF-299 integrates the committed engine source at `40df7d5`, including the CLI, adapter package, certificate verifier, SQLite store and dashboard, along with deterministic work-unit indexing, bounded multiprocessing, durable checkpoints and frontier reporting. It reconciles the eight Phase 42 adapters with the repository's 32-action synthesis CLI. The separate live engine worktree and database were outside the import scope. **Finite certificate** and engineering verification. [Track T handoff](w1-engine-integration-sol.md) · [Engine architecture](../../docs/engine/architecture.md)

### Q31. Which new mathematical adapters and exact verifiers were added?

GF-299 comprises 25 adapters. Wave II added seven checkers for mixed-degree word laws, undilated theta order, polynomial Euler operators, increment-doubling, Legendre windows, the ln 2 transition menu and the twelve-node endpoint. Their envelopes use integer or rational values or exact radical coordinates, cite hypotheses and distinguish the paper input from bounded checks. The 10-input example demonstrates these routes. **Finite certificate** for the replay and **Paper proof** for the cited underlying transfer laws. [Capabilities and bounds](../../docs/engine/capabilities.md) · [Example inputs](../../docs/engine/examples/phase43-discovery.json) · [R7 adapter audit](r7-review-lean-engine-sonnet.md)

### Q32. Which computational search results were imported?

A sealed schema-1 snapshot from an isolated run of `40df7d5` imported and reissued all 14 regression certificates. The integrated fixtures include the twenty-four-node and crossing thirteen-node identities, the height-342 and height-264 variants, chamber and dual certificates, and clock controls. No production overnight-search database was imported. The 10 new example work units form a distinct replay. **Finite certificate**. [Import and verification receipt](../../docs/engine/verification.md) · [Wave II outputs](w2-engine-feedback-sol.md)

### Q33. Which imported candidates represented genuine certified discoveries?

The imported certificates reissue known fixtures. The new adapter runs reproduce mathematical discoveries established in the research tracks, such as GF-290's denominator-164365 order-two result and GF-297's packed level-four prefix 26472 with counter residue 100 modulo 256. Other outputs certify bounded results, such as GF-284's 28 and 33 Legendre words, and the ln 2 menu's 97 transitions. **Finite certificate** for these outputs. The order and frequency laws require the **Paper proof** cited by the engine. The integration discovered no new benchmark classification. [Track T provenance](w1-engine-integration-sol.md) · [Discovery example results](w2-engine-feedback-sol.md)

### Q34. Which search objectives and mathematical exclusions improved?

The search now retains odd denominator rate, supported depth, combined rate, actual error, post-clearing slack, overhang, numerator and denominator heights, retained-prime arithmetic and template compatibility as distinct objectives. It checks the *D* = 191 dual full-alphabet exclusion, finite prime-depth and endpoint constraints, and pre-clearing masking. New explicit model exclusions include Euler order two at binary denominator five (BA-139) and theta order three through 10⁶ (BA-143). **Finite certificate** for optimizer and search outputs. The latter exclusions use **Paper proof** alongside exact arithmetic, with `euler_zero_row` and related formal ingredients for BA-139. [Search objectives](w1-engine-integration-sol.md) · [Theta scan](w3-cross-track-exploitation-sol.md) · [Barrier blueprint](w3-synthesis-registry-blueprint-gemini.md)

### Q35. Can the engine continue operating without LLM calls?

**Yes.** The offline CLI submits exact JSON work units, executes local integer and rational arithmetic, checkpoints coverage, exports certificates and replays them without an LLM. A deterministic smoke benchmark compared candidate IDs, frontiers and counters with one and two workers in seven configurations. **Finite certificate** for the mechanical behavior. [Running the engine](../../docs/engine/README.md) · [Track T benchmark](w1-engine-integration-sol.md)

### Q36. Are existing search runs and databases compatible with the proposed upgrade?

**Yes, through the documented versioned paths.** Schema 1 migrates transactionally to schema 2, and the supported legacy checker certificates can be reissued from sealed snapshots. Original jobs resume with their recorded checker and scheduler. The snapshot importer replays results, deduplicates and updates the frontier with provenance; rollback refuses to discard accepted provenance. Migration, replay and atomic-failure cases have exact regression tests. **Finite certificate**. [Migration and rollback](../../docs/engine/migration-and-rollback.md) · [Source and replay verification](../../docs/engine/verification.md)

### Q37. What new conventional computational research capabilities are available?

Exact grids can now search multiple rational logarithm representations, Gaussian arctangents and logs, real quadratic-field logs, BBP/polylogarithm identities, mixed polynomial clocks and fixed-function denominator families. The tool can compare multidimensional frontiers, ingest results from a sealed snapshot, and report unsupported hypotheses directly for a candidate. **Finite certificate** for the supported outputs and test runs. The underlying asymptotic laws retain their proof labels. [Engine capability guide](../../docs/engine/capabilities.md) · [Examples](../../docs/engine/README.md)

## Glossary and website

### Q38. Is the new glossary complete, navigable and mathematically accurate?

The glossary has 75 entries across representation (17), grouping (10), digit formation (11), distribution (20) and verification/navigation (17). Its A–Z index, topic jump list, search, class filters, stable anchors and JavaScript-free entry list are implemented. R5 wording repairs cover finite-state dimension, zero-orbit notation and source links. **Finite certificate** for validation of the source, generated page and identifier links. Mathematical definitions follow the cited repository statements and carry the sources' evidence status. [Glossary](../../docs/glossary.md) · [Track U audit](w1-glossary-audit-sonnet.md) · [R5 review](r5-review-u-p1-p3-gemini.md)

### Q39. Which project-specific terms and conventions are now documented?

The glossary defines pre- and post-clearing orbits, numerator masking, precision budgets, native clocks, usable observation windows, subset-sum banks, completion deadlines, reduced dyadic depth, carry seams, boundary flux, collective remainders, exact normality order, and several meanings of zero-orbit notation. It records 37 project-specific terms, six notation entries, nine specialized conventions, six standard terms, and 17 workflow or evidence entries. **Finite certificate** for the entry inventory. [Glossary source and exact definitions](../../docs/data/glossary.toml)

### Q40. Are glossary definitions linked appropriately from public research material?

**Yes.** Public first-use links point to stable `term-` anchors from the overview, results and evidence labels, framework, progress, tools, verification, paper index and manuscript pages. Every entry links back to relevant proof, registry, atlas or benchmark sources. **Finite certificate:** the strict generator checks the anchors and first-use prefixes. [Site maintenance and link policy](../../docs/site.md) · [Track U site integration](w1-glossary-audit-sonnet.md)

### Q41. Does the complete site pass strict build and accessibility checks?

**The recorded strict build and automated accessibility checks passed.** The readiness run at `ea74ba4` generated 37 files. Glossary checks cover 75 unique term anchors, sitemap, keyboard focus and labelled controls in the markup, result announcements, and at least 4.5:1 contrast for light and dark text/link tokens. **Finite certificate** for the checked properties. Runtime assistive-technology testing and post-merge Pages verification remain **Open**. The owner guide recorded a 404 on the undeployed glossary route at its snapshot. [Readiness build receipt](main-release-readiness.md) · [Glossary accessibility audit](w1-glossary-audit-sonnet.md)

## Publication

### Q42. Which complete manuscript packages are available?

Six Phase 43 Campaign IX packages were compiled on Hail. Page counts and PDF digests identify the deliverables. Paper II v2 is an already released seventh option, considered separately from the six new packages. **Finite certificate** for pages, pinned PDF bytes and package checks. [Master publication table](publication-batch.md) · [Additional manuscript assessment](p2-additional-manuscripts-sonnet.md)

| Phase 43 package | Pages | SHA-256 |
| --- | ---: | --- |
| [A · Quadratic q-series v2](../../papers/candidate-i-qseries-automata-v2/README.md) | 16 | `9d84ee5d2cfdacfa1a59a3e93faf019c647d28045ec465653b24373010959155` |
| [B · Positive partitions v2](../../papers/candidate-h-positive-partitions-v2/README.md) | 16 | `a6c398a7d0cb22f0f30cacbbdb631cabb81cd5b0cc31ffe5f866550d09d9699e` |
| [C · Automatic and morphic discrepancies](../../papers/candidate-j-automatic-discrepancies-v1/README.md) | 18 | `271636448c15b37d18199fb22d0680325d9b5a8421eb59d1ec7cd67bcd8def11` |
| [D · Signed Lambert v2](../../papers/candidate-a-signed-lambert-v2/README.md) | 19 | `56a68c74964f4a28183642f2f2019357ed517e11623fe5d08179da249e74ada9` |
| [E · Multiplicative Lambert sequel](../../papers/candidate-k-multiplicative-lambert-sequel-v1/README.md) | 21 | `2df4a26811d4b86b0330191381d91e3cf9b5959393c0a462017de9d05ab5048e` |
| [VII v2 · Synthetic expansions](../../papers/07-synthetic-expansions-v2/CHANGES.md) | 48 | `309dddb605ff766a941a75f7fc5b9061ea4971e3405737467512c21077684f4f` |

### Q43. Which principal proofs were independently reconstructed?

Stage 0 reconstructed the scalar and joint bank proofs, the GF-272 quadratic transfer and the GF-273 forward certificate. R5 audited A's clock claims, B's bank and deadline arguments, E's discrepancy claims and VII's rewritten chapters. R6 reconstructed C's endpoint argument and checked D's carry and pricing reductions. The R5 verdicts on B and E were **Revise before release**. The subsequent repairs have author replays and retain human-review gates. C's repaired replay delivered 160,360 exact assertions, a **Finite certificate** supporting its **Paper proof**. [Audit status and independent checks by paper](publication-batch.md) · [R5 report](r5-review-u-p1-p3-gemini.md) · [R6 report](r6-review-papercd-gemini.md)

### Q44. Which Phase 42 and Phase 43 findings were incorporated?

A incorporates the Phase 42 GF-272 multi-clock algorithm and algebraic frequencies and cites the Phase 43 undilated theta witness in a remark. B incorporates the Phase 42 positive partition framework and elementary Phase 43 bank. C develops the GF-279 finite-depth endpoint method and Phase 43 automatic and morphic laws. D consolidates the signed binary and octal bounds with explicit phase-law dependencies. E states the proved radix-dependence and discrepancy theorems of the sequel; the R5 repair moved five route statements out of its headline theorem list. VII v2 incorporates prescribed-discrepancy, rational insertion and nonlinear orbit results from the intervening phases. Evidence spans **Kernel-verified** statements, **Paper proof**, **Finite certificates** and explicitly cited **External input**; the manuscript ledgers identify each theorem's scope. [Package summaries and ledgers](publication-batch.md)

### Q45. Which historical-priority questions were resolved?

The scalar bank citation was fixed to Breuillard–Varjú, *Irreducibility of random polynomials of large degree*, Proposition 24, and the CM references were separated by weight in Serre. Paper II credits prior or overlapping public work by Mira, Mira Cult and Captain Sude for the *s* = 1 headline normality and limits its priority claim to the documented generalizations and formalization. Those source checks are **External input** and a bibliographic audit. Priority for the new automatic, theta, Stern and Gould laws remains **Open** pending a broader human literature review. [Source audit](s0-audit-banks-automata-cm-sol.md) · [Paper II priority assessment](p2-additional-manuscripts-sonnet.md) · [Track E/F literature context](w1-automata-discrepancy-gemini.md)

### Q46. Which papers are recommended for the next alphaXiv batch?

The guide recommends **A → C → D → B** for the primary alphaXiv batch after the gates in Q47. The already released Paper II v2 may be added after the owner reviews the overlap and byline. Its 18-page PDF has SHA-256 `e95d55e42b0b463cec0e3508faa19c158fc10bd60b710d97bc18b88f7551f1f3`. The sequencing is an editorial decision; package integrity is a **Finite certificate** and external acceptance is **Open**. [Recommended order and publication categories](publication-batch.md)

### Q47. Which remain gated, and precisely why?

All four primary candidates retain submission gates. A requires a human read of the one- and multi-clock reductions, priority and normalization checks. C requires a human read of Theorem A and §6, priority and bibliography review, and a decision about its rational-scaling section. D requires mathematical reading and a publisher check of Granville–Soundararajan Corollary 1, whose direct dependency was narrowed to Theorem C(a) for 4 ≤ ℓ ≤ 7. B requires re-reading the rewritten small-order and elementary joint-bank proofs and checking priority and classical references. E still requires the specialist read of §§3–5, remaining publisher checks and a sequel decision. VII v2 still requires a human read of §§7.5–7.9, primary-source checks and a decision about the Paper XII split. Paper II still requires overlap and owner review. These are **Open** gates; packet replay and the cited **External input** do not close them. [Gate matrix](publication-batch.md) · [Candidate decisions](p2-additional-manuscripts-sonnet.md)

### Q48. Which previous publications warrant revision or a sequel?

VII v2 is a proposed revision of record VII using its existing record URL. E is a separate sequel to VI and requires its own record if submitted. The §P2 assessment documents a proposed Paper I v3 and confirms a distinct information-and-discrepancy sequel to Paper X; neither is a Phase 43 submission. It also assesses an Euler candidate and a standalone Kempner–Mahler manuscript. These are editorial decisions with human-review and priority checks still **Open**. [§P2 assessment](p2-additional-manuscripts-sonnet.md) · [Batch decision guide](publication-batch.md)

### Q49. Are all recommended alphaXiv submission packets complete?

**Draft packets are present; final submission authorization is open.** The four primary packets have PDFs, source, metadata, abstracts, verification and readiness files, and setup sheets for the web form. Their leading draft-marker line must be removed when copying the abstract. The repository publishing script accepts only the released Paper II among the seven package options in the dry run; its owner confirmation remains false. Candidate packets use the web form after owner review of AI Track ratings, authorship, licensing and pinned links. **Finite certificate** for artifacts and dry-run behavior. [Packet links, hashes and dry run](publication-batch.md)

### Q50. Are the repository release and proposed main-merge preparations complete?

The owner-facing release checklist and protected-release inventory are complete. At the guide's snapshot `ea74ba4`, remote `main` was `8a24992de91233bd61a7badc9ec9b1374fbc6367`, a conflict-free ancestor, and all 15 released manuscripts passed the Hail pin verifier. **Finite certificate** for that tree and the local checks. The guide predates the final Lean and portal integration; the final-tip Hail gate, remote CI, owner approval, push, merge and live deployment are distinct checkpoints. This documentation slice has scoped Hail receipts; the combined gate belongs in `notes/phase43/verification.md`. [Main-release readiness checklist](main-release-readiness.md) · [Publication release rules](publication-batch.md)

## Overall

### Q51. Which results are fully kernel-verified?

The 67 named statements in the [formal theorem map](formal-phase43.md) are **Kernel-verified** in scope. They include the modular numerator formulas, grid and word-spacing lemmas, active-prefix nondivisibility, Mersenne CRT compatibility, 29-atom depth certificate, cap inequalities, theta and Euler arithmetic, clock minimal polynomials, Gould recurrences, octal optimal costs, run and collision bounds, increment recursion, and finite Fermat identities. Hail built the repaired module and root library from `1b58ada` and replayed the repaired module with the kernel checker. `Audit.lean` reported 3,725 public and 191 internal/private declarations in its respective sweeps, with 82 new module entries. [Lean source](../../NormalityChecker/IntrinsicDiscovery.lean) · [Root audit](../../Audit.lean) · [R7 baseline replay](r7-review-lean-engine-sonnet.md) · [Repair audit trail](research-ledger.md)

### Q52. Which are Lean-supported written proofs or other evidence classes?

**Lean-supported paper proof** includes the cap-*K* asymptotics using `cap_record_spacing`, the Euler zero-row digit consequence using `euler_zero_row`, the collision-entropy rate transfer using `collision_slice_bound`, and the unconditional binary increment frequency established with the paper's run bound and `binary_increment_frequency_enclosure`. **Paper proof** includes the mixed-clock transfer, exact morphic discrepancies, shell-gap asymptotics and quotient tiling. **Finite certificates** include the theta search, decimal enclosures and engine replay. The common-window transfer and CM fourth-power carry implication are **Conditional**. PNT, sieve estimates and Fourier decay used as theorems are **External input**. Whole-orbit classical classifications are **Open**. [Per-declaration scope](formal-phase43.md) · [Evidence ledger](research-ledger.md)

### Q53. Which previously established barriers were overcome?

GF-285 bypasses BA-128's full global-modulus completion by retaining an active prefix and using stride differencing and large-prime cluster packing. GF-282 removes the PNT and analytic small-order inputs from the elementary joint banking route. GF-284 obtains usable Legendre post-clearing windows despite the negative slack of the fixed flagship node schedules. GF-295 supplies arbitrarily high-arity collective savings beyond separate-source pricing and fixed-size subset tests. **Paper proof** with the indicated **External input** on the analytic route and **Kernel-verified** pricing ingredients; the previous limitations remain valid in their respective models. [Growing heads](w1-rays-remainders-gemini.md) · [Elementary bank](s0-audit-banks-automata-cm-sol.md) · [Legendre windows](w1-intrinsic-transfer-sol.md) · [Octal pricing](w1-lambert-frontiers-sol.md)

### Q54. Which new mathematical limitations were established?

BA-136 preserves simultaneous difference data under common translation while varying leading digits. BA-137 bounds complete-elimination stride differencing. BA-138 gives the necessary cap-*K* log exponent *K*/(*K*−1). BA-139 forces Euler zero rows and excludes binary order two at denominator five. BA-140 shows every bounded-arity subset pricing rule can miss collective saving. BA-141 shows low-dimensional finite sums with shared pole clearance admit opposite countable limits and a positive-density packing can have linear odd-denominator height. BA-142 shows that shell loads and coefficient multisets do not determine the second discrepancy coefficient. BA-143 excludes order four on peeled cores with *v*₂(ord<sub>*d*</sub>(2)) = 2, and order three through 10⁶. **Paper proof** or **Lean-supported paper proof** as mapped per barrier, with a **Finite certificate** for the theta range and **External input** for the prime and sieve estimates where invoked. [Barrier statements and scope](w3-synthesis-registry-blueprint-gemini.md) · [Atlas source](../../docs/atlas/barriers.toml) · [Formal ingredients](formal-phase43.md)

### Q55. Did any permanent benchmark classification change?

**No.** The audit examined all 50 BC and 27 BF records. Twelve receive evidence links or metadata in the Wave IV blueprint. The status of every record, the roster, its ordering, and all cohort counts stay fixed. The Legendre and transition results are local, the whole-orbit coupling is **Open**, and the exact laws for constructed subseries or quotients apply only to their stated families. This check of the records is a **Finite certificate**. [Benchmark audit](w3-synthesis-registry-blueprint-gemini.md) · [Classical roster](../../docs/benchmarks/classical-constants.toml) · [Arithmetic families](../../docs/benchmarks/arithmetic-families.toml)

### Q56. How did Phase 43 advance each of the four permanent research objectives?

- **Normality.** GF-285 improves growing-head uniformity, GF-286 proves a full-normality branch for a constructed countable sum, and GF-289–GF-293 give exact word laws and finite normality orders. **Paper proof**, **Lean-supported paper proof**, and **Finite certificate** within the stated families. [Growing heads and countable sums](w1-rays-remainders-gemini.md) · [Clock laws](w1-automata-discrepancy-gemini.md)
- **Nonnormality.** GF-296 gives irrational members of *K*<sub>*b*</sub> with frequency one for each all-zero word. GF-297–GF-298 give explicit, disjunctive, simply nonnormal examples including the reciprocal Fermat constant, with exact bias. **Paper proof** with **Kernel-verified** finite recurrence and complement ingredients. [Lacunary powers](w1-wildcard-sol.md) · [Increment-doubling and quotients](w3-cross-track-exploitation-sol.md)
- **Digit distributions.** GF-291–GF-294 give exact morphic and arithmetic laws and improve the critical squarefree bound to 0.994137369. GF-296 and GF-298 quantify lacunary gap asymptotics and quotient orbit measures. **Paper proof** with **Finite certificates** for numerical enclosures. [Lambert discrepancy](w1-lambert-frontiers-sol.md) · [Automata and morphic distributions](w1-automata-discrepancy-gemini.md)
- **Rigorous limitations.** BA-136–BA-143 furnish translation, differencing, overlap, zero-row, pricing, countable-sum, shell and theta barriers. GF-284's classical coupling problem remains **Open**, and the permanent classifications are unchanged. [Barrier scope](w3-synthesis-registry-blueprint-gemini.md) · [Classical transfer gap](w3-cross-track-exploitation-sol.md)
