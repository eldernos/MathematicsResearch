# Phase 46 · Digit recurrence, partial distribution and formal consolidation

Phase 46 proved quantitative recurrence for Euler-product digits and Stoneham pair families, established new transfer and limitation theorems, and closed the binary initial-period-two gap in the Lean proof for strict Lambert chains. It also deployed the read-only Explorer, added exact occurrence checks and prepared two specialist manuscripts. The [research ledger](research-ledger.md), [assignment manifest](assignment-manifest.toml), [formal map](formal-phase46.md) and [wildcard ledger](opportunistic-ledger.md) give the provenance.

The Wave IV results span GF-402–GF-441 and barriers BA-185–BA-215. The [registry blueprint](w4-synthesis-registry-blueprint-sol.md) supplies their exact statements and scope. No classical normality benchmark (BC-01–BC-50) or arithmetic-family benchmark (BF-01–BF-27) was upgraded. The [occurrence registry](../../docs/benchmarks/occurrence-benchmarks.toml) tracks weaker digit and word questions separately. Cross-provider AI review is not independent human peer review. Finite digit statistics measure only their stated prefixes.

The file `notes/phase46/verification.md` will be added only after the final Hail release gate and GitHub Actions CI run. Existing evidence comes from the [R5 kernel audit](r5-review-lean-sonnet.md), [R8 mathematical audit](r8-review-w3-sonnet.md), [Hail deployment receipt](t0-hail-deployment-receipt.md) and [live Explorer replay](w2-t1-live-explorer-sonnet.md).

# Final checkpoint questions


## Classical digit recurrence

### Q1. Did any previously unresolved classical digit acquire a proof of infinite occurrence?

**Paper proof / Open.** BC-28 gains a proof for the specified nonextreme digits in aligned power radices, including six in base 9 and ten in base 27 (GF-408). New individual-digit recurrence for π, e, ln 2 or the unresolved ternary Stoneham digits remains open. The binary staying-pair result concerns the union {00, 11} (GF-406, BA-185). [Euler counts](w3-escalation-sol.md) · [Occurrence registry](../../docs/benchmarks/occurrence-benchmarks.toml)

### Q2. Did any target acquire three or more recurring digits in a radix above two?

**Paper proof.** BC-28 in base 9 has six recurring nonextreme digits (1, 2, 3, 5, 6, 7) and two extreme digits with frequency 1/2. In base 27 it has ten recurring nonextreme digits and both extremes. GF-407 gives every fixed word in the base-3 Euler cube BC-30 and its power radices. [Power-radix laws](w3-escalation-sol.md)

### Q3. Did any target acquire full-alphabet recurrence?

**Paper proof / Open.** GF-407 gives growing counts for every fixed word in BC-30 and its aligned power radices, refining the existing disjunctivity theorem. GF-408 leaves digit 4 absent from the recurring base-9 alphabet of BC-28. Full-alphabet recurrence for the unresolved named targets in OB-01–OB-28 remains at the scope recorded in the [occurrence registry](../../docs/benchmarks/occurrence-benchmarks.toml). [Euler counts](w3-escalation-sol.md)

### Q4. Did any individual digit or word acquire a new quantitative growing lower count?

**Paper proof.** For each nonextreme length-L word of BC-30, GF-407 gives (3⁻ᴸ/r)√(2N) log₃ √(2N) + O(√N) starts below N in each residue class modulo r. Its aligned power-radix law gives a corresponding exact main term for every extreme word and a sharp gap scale. GF-408 gives √(N/3)/2 + O(1) hits for each of the six listed base-9 digits of BC-28. GF-406 gives an Ω(log N) count of the union {00, 11} for π, e and ln 2 in binary using their finite irrationality exponents. [Recurrence proof](w1-a-digit-recurrence-sol.md) · [Power-radix extensions](w3-escalation-sol.md)

### Q5. Did any acquire a positive lower frequency?

**Kernel-verified / Paper proof / Open.** GF-365 gives a positive lower greedy frequency for every word of α(3,5) in base 6 and α(2,3) in every base 5·2ᵖ with p ≥ 2. GF-415 supplies joint positive lower word counts where selected-window coverage is positive. The rare digits of BC-28 have frequency zero. Individual new lower frequencies for the open logarithm, π and e targets still need actual rows or return schedules (GF-404–GF-405, BA-185, BA-203). [Classical Stoneham theorem](../../NormalityChecker/CrossRadixStoneham.lean#L897) · [Joint windows](w3-escalation-sol.md)

### Q6. Did any acquire a new disjunctivity theorem?

**Kernel-verified / Paper proof / Open.** The classical GF-365 Stoneham specializations imply disjunctivity in the stated observation radices and now have kernel support. GF-407 strengthens the previously established disjunctivity of BC-30 with word counts and gaps. π, e and ln 2 remain open. [Lean theorem](../../NormalityChecker/CrossRadixStoneham.lean#L897) · [Euler counts](w3-escalation-sol.md)

### Q7. Did any acquire exact digit frequencies, simple normality or higher finite-order normality?

**Paper proof / Open.** Exact Euler power-radix frequencies follow from GF-407–GF-408 (extreme symbols or words have frequency 1/2, the others zero). GF-422 constructs exact finite-order lifts and GF-431 gives width-14 uniformity for the stated ternary degree-nine phases with failure at width 20. No BC-01–BC-50 or BF-01–BF-27 normality classification was upgraded. [Order lifts](w3-escalation-sol.md) · [Polynomial phases](w1-fg-partitions-lambert-general-sol.md)

### Q8. Which weaker occurrence mechanisms proved more accessible than normality?

**Paper proof / Kernel-verified.** Guarded late hits on a phase, disjoint actual windows, and avoidance languages with only simple cyclic components give recurrence or growing counts under weaker inputs than equidistribution (GF-403–GF-406, GF-416, GF-421). Rational stationary duals and moment thresholds isolate sufficient actual-orbit rows (GF-405, GF-409). Affine carry exclusions give collective tests (GF-410–GF-411). [Occurrence proof](w1-a-digit-recurrence-sol.md) · [Lean windows and certificates](../../NormalityChecker/DigitRecurrenceConsolidation.lean)

## Stoneham and partial transfer

### Q9. Was GF-365 generalized?

**Lean-supported paper proof / Paper proof.** GF-413 separates incomplete-cycle error and cycle bias on variable moduli, including time progressions. GF-415 extends cleared-window uniformity to simultaneous and mixed-level intersections. Lean's classical specializations permit any divisor u > 1 of c coprime to B = bᵖr under the stated size bound. [Transfer proof](w1-bc-stoneham-transfer-sol.md) · [Lean theorem](../../NormalityChecker/CrossRadixStoneham.lean#L897) · [Joint law](w3-escalation-sol.md)

### Q10. Did its techniques transfer to another arithmetic or classical family?

**Paper proof.** GF-403, GF-412–GF-413 and GF-421 transfer guarded interval and word methods to rational approximation boxes, localized carries and disjoint partial coverage. The π, e and ln 2 finite readouts still need named-target visit bounds. Addition needs joint, stratified or merged phase control (BA-187–BA-190). [Transfer note](w1-bc-stoneham-transfer-sol.md) · [Classical tests](w1-de-log-order-sol.md)

### Q11. Did sparse interval-hitting models prove useful intrinsic results?

**Kernel-verified / Paper proof.** GF-404 shows that one enclosed hit per disjoint window suffices for an unbounded count, even at zero coverage, and that lower coverage ρ with local frequency p and vanishing seam loss gives liminf ≥ ρp. GF-403 gives the exact guarded-return predicate and GF-407 applies sparse schedules to actual Euler words. [Lean window statements](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L145) · [Sparse returns](w1-a-digit-recurrence-sol.md)

### Q12. Did a previously unclassified Stoneham radix receive a definitive normality verdict?

**Open.** GF-365 bounds discrepancies and lower word frequencies at the observation radices, GF-415 proves a selected-start joint law and GF-414 gives gap tests for simple and full normality. The tests at bases 20, 40 and 6 remain unresolved (EOP-02, BA-190–BA-191). [Gap classification and joint law](w3-escalation-sol.md)

### Q13. Did the ternary Stoneham two-pair estimates advance?

**Paper proof / Open.** Counts in both GF-364 defect families are superlogarithmic in the actual and stitched streams. GF-416 gives unbounded hits in every fixed relative window and N(1−D_N)/ln N → ∞. GF-417 gives O_L(1+ln N) stitch error for nonextreme words and a signed switched-suffix correction for the two extremes. Positive lower defect densities, individual digit recurrence and ternary normality remain open (EOP-01, BA-192). [Ternary proof](w3-escalation-sol.md)

### Q14. Did the pre-clearing gaps receive a new classification?

**Paper proof / Open.** GF-414 identifies exact greedy residues and fixed-width counts in the pre-clearing gaps at (α(2,3),20), (α(2,3),40) and (α(3,5),6). GF-418 proves uniformly diverging digit changes in every subwindow of length at least δcᵏ for fixed δ > 0. Aggregate uniform gap-prefix counts and harmonic cancellation remain open (BA-191). [Gap proofs](w1-bc-stoneham-transfer-sol.md) · [Actual changes](w3-escalation-sol.md)

## Logarithms and arithmetic balance

### Q15. Were the new external restricted-denominator results independently validated?

**External input / Conditional.** S0.3 checked Yin-Kai Yu's π v3 and Shawn Krisman's logarithm v1, reconstructing the written reductions at their cited dependencies and inspecting the available Lean statements. Independent end-to-end replay of the external proof packages was still outstanding. GF-402 and GF-441 retain the explicit premises (BA-201, BA-215). [Preprint audit](s0-hexagon-preprints-audit-sol.md) · [R3](r3-review-fgos0-sonnet.md)

### Q16. Which new consequences follow for actual logarithm and \u03c0 digits?

**Conditional / Paper proof.** Under the corresponding radix or fixed-support bounds, GF-441 gives sublinear fixed-period runs, superlogarithmic digit changes and eventual greedy-prefix preservation from sufficiently strong enclosures. Unconditionally, GF-406 gives the logarithmic staying-pair union count, and GF-419 gives exact simultaneous binary/ternary ln 2 floor boxes. Individual recurrence and positive lower density are open (BA-185, BA-208, BA-215). [Preprint deductions](s0-hexagon-preprints-audit-sol.md) · [Logarithm boxes](w1-de-log-order-sol.md)

### Q17. Did GF-348 acquire a stronger bound?

**Conditional.** GF-402 proves U_N/(ln N)² → ∞ for the GF-348 count of unwrapped shifts through N if for every ε > 0 the binary distance of 2ⁿ ln 2 to the nearest integer eventually exceeds 2^(−εn). This is an all-prefix deduction. [Slab argument](s0-hexagon-preprints-audit-sol.md)

### Q18. Did constant-block escape or total wrap duration advance?

**Conditional / Open.** GF-441 bounds each fixed bounded-period block by o of its starting index, with a fixed-cofactor estimate when needed. GF-402 strengthens the unwrapped count conditionally. The finite-exponent argument in Track DE gives an unconditional positive constant times (ln N)². Run bounds still permit maximal upper discrepancy, and an actual linear-scale wrap or transition density estimate is open (BA-201–BA-203). [Run and duration deductions](s0-hexagon-preprints-audit-sol.md) · [Wrap analysis](w1-de-log-order-sol.md)

### Q19. Did the corrected rational-state mean advance?

**Paper proof / Open.** GF-419 identifies the corrected wrap sum with a binary prefix popcount, an endpoint term of absolute value at most one and a subtracted O(log N) positive-tail sum. The normalized corrected mean at ln 2 remains open. [Corrected identity](w1-de-log-order-sol.md)

### Q20. Did weighted finite-family decomposition achieve collective occurrence or balance?

**Paper proof / Open.** GF-420 gives fixed rational packet weights, positive coefficient coverage and synchronized primary-prime resets, including the binary clock 1105 at 5, 13 and 17. Actual collective digit occurrence or balance still needs off-axis cancellation and joint control of signed seams (BA-207, BA-212). [Reset and seam proofs](w1-de-log-order-sol.md)

### Q21. Did the ternary logarithm offer a more tractable route?

**Paper proof / Open.** GF-419 computes binary and ternary prefix floors from one exact box. GF-420 gives a native ternary reset construction with companion-ray weight 3/5. It leaves actual ternary balance and recurrence open under the same off-axis and seam obligations (EOP-08, BA-207). [Native ternary route](w1-de-log-order-sol.md)

## Other mathematical frontiers

### Q22. Did elementary partition banks improve?

**Paper proof.** GF-429 gives the elementary all-positive dyadic deadline M_N = O(N(log N)⁶(log log N)²) for groups meeting [1,N]. Its rotating banks address reuse collisions (BA-196). The analytic GF-287 deadline remains stronger. [Partition proof](w1-fg-partitions-lambert-general-sol.md)

### Q23. Did partitions yield actual occurrence or frequency theorems?

**Open.** GF-429 gives an elementary representation by finite dyadic groups. An actual digit theorem from that representation still requires the combined carry or orbit estimates (BA-196, BA-207). [Partition and carry analysis](w1-fg-partitions-lambert-general-sol.md)

### Q24. Did Erd\u0151s\u2013Borwein, critical squarefree or signed Lambert acquire new intrinsic classifications?

**Paper proof / Open.** GF-430 gives critical squarefree carry conservation and ordered finite bounds, plus exact signed octal recodings and the 2⁵⁴/9 lower source-index threshold for the stated triple (BA-214). The actual ordered carry statistic, the critical simple-normality question and the open Erdős–Borwein or signed cases keep their benchmark scopes. [Lambert analysis](w1-fg-partitions-lambert-general-sol.md)

### Q25. Did polynomial-phase or mixed-clock exact laws advance?

**Paper proof / Finite certificate.** GF-431 gives rational torus slices, computable piecewise-polynomial chamber laws and the ternary width-14/width-20 bracket. GF-436 gives almost-sure joint uniformity for eligible analytic images and mixed bounded-multiplicity clocks on cap-two support, with fixed-mode rate O(N^(−1/2+ε)). GF-433 classifies the stated bounded theta orders by exact replay. [Exact laws](w1-fg-partitions-lambert-general-sol.md) · [Candidate M v2](../../papers/candidate-m-polynomial-phase-v2/README.md)

### Q26. Did divisibility-chain, Markov, Bernoulli or automatic-constant classifications advance?

**Kernel-verified / Paper proof / Finite certificate.** GF-384 covers every strict chain with a₀ ≥ 2. GF-425–GF-426 give transcendence and Haar limit laws on specified supports, and GF-432 gives the sharp open interval (1/2, 5/8) for binary first-period-two limits. GF-434 permits subunit Markov edge multipliers under its cycle conditions, and GF-435 gives exact octal Bernoulli discrepancy 23/56. GF-422 constructs an explicit integer order lift. [Lambert Lean theorem](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L581) · [Written laws](w1-fg-partitions-lambert-general-sol.md) · [Order lifts](w3-escalation-sol.md)

### Q27. Did other Stoneham or constructive-normality frontiers advance?

**Paper proof.** GF-415 advances multi-radix Stoneham joint laws, GF-416–GF-418 refine ternary and gap recurrence, and GF-436 gives almost-everywhere mixed-clock uniformity on cap-two support. GF-422 gives constructive exact-order lifts. An explicit named cap-two mixed-clock example at the stated scope remains open (EOP-11). [Escalations](w3-escalation-sol.md) · [Cap-two scope](w1-fg-partitions-lambert-general-sol.md)

### Q28. Which unexpected wildcard discoveries warrant exploitation?

**Paper proof / Finite certificate.** GF-437 gives the sharp multiplier bᴸ−1 and exact nonmonotone feasibility (BA-200, BA-209). GF-438–GF-439 give all-radix discrepancy classifications at real thresholds and effective rational-threshold barriers (BA-197–BA-199). GF-410–GF-411 advance affine omission graphs and the 56-case strict Cantor grid (BA-186, BA-205). [Multiplier proof](w1-wildcard-sol.md) · [Discrepancy atlas](w1-wildcard-sonnet.md) · [Wildcard ledger](opportunistic-ledger.md)

## External named problems

### Q29. Which external problems were added?

**Open.** EOP-13 adds Mahler's middle-thirds Cantor question, EOP-14 the weak Borel digit-occurrence question, and EOP-15 Erdős #257 on infinite-support reciprocal Lambert sums. [Named-problem registry](../../docs/benchmarks/open-problems.toml) · [P2 evidence](w1-p2-benchmarks-glossary-site-sonnet.md)

### Q30. Which received genuinely new partial results?

**Paper proof / Conditional.** EOP-01–02 gain pair-family counts, joint laws and gap reductions (GF-413–GF-418). EOP-03–05 gain factorial corridors, shift reconstruction and powers-of-two restrictions (GF-423–GF-424, GF-427). EOP-07/13/14 gain Mahler's ternary equivalence (GF-428), EOP-08–10 gain guarded and conditional progress (GF-402–GF-403, GF-406, GF-419–GF-421, GF-441), EOP-11 gains GF-436 and EOP-12/15 gain chain or proper-support laws (GF-425–GF-426, GF-432). EOP-06 retains its existing E(2) evidence. [Registry cross-links](w4-synthesis-registry-blueprint-sol.md#external-open-problem-cross-links)

### Q31. Did any receive a complete answer to the original proposition?

**Open.** None of EOP-01–EOP-15 received a complete answer to its original proposition. The GF-428 equivalence and GF-425 strict-chain transcendence resolve precise reductions or subclasses. [Open parts](../../docs/benchmarks/open-problems.toml)

### Q32. Which prior-art and priority questions were resolved?

**External input / Open.** Candidate N locates Bailey–Borwein's nonnormal zero-run regime and the known Stoneham defining-radix theorem. Candidate M v2 documents bracket-word and Euler–Frobenius precedents. Candidate L's geometric overlap credits Sude. P1 and R7 record substantive overlap with Manai v4 on effective polynomial-image normality and distinguish GF-101's relative field construction from GF-126's joint rate. Historical novelty remains provisional. [Priority and reconstruction](w1-p1-manuscripts-sonnet.md) · [R7](r7-review-p1-manuscripts-sol.md)

### Q33. What exact mathematical obligations remain?

**Open.** Prove lower densities of both ternary defects and prescribed ternary digits (BA-192), and uniform gap-prefix tests in the three Stoneham observation radices (BA-190–BA-191). Force infinitely many corridor failures for #68, settle the universal #264 factorial branch and bound the admissible exponents in #406 (BA-193–BA-195). Establish actual late guarded hits, stationary rows, off-axis cancellation and signed seam control for named constants (BA-185, BA-201–BA-203, BA-207–BA-208, BA-212, BA-215). Resolve Mahler, weak Borel and unrestricted #257 (BA-205–BA-206); use effective chain access for uniform computation (BA-204). [Exact open parts](../../docs/benchmarks/open-problems.toml) · [Barrier atlas](../../docs/atlas/barriers.toml)

## Formalization

### Q34. Which headline propositions received complete kernel verification?

**Kernel-verified.** GF-384's full chain headline uses `lambert_chain_simply_nonnormal` and `binary_lambert_initial_two_prefix_bias`. GF-404's disjoint-window count and liminf transfer and GF-405's stationary dual and actual-orbit liminf transfer have complete kernel coverage under their stated hypotheses. [Lean consolidation](../../NormalityChecker/DigitRecurrenceConsolidation.lean) · [R5](r5-review-lean-sonnet.md)

### Q35. Which supporting proof gaps were closed?

**Kernel-verified.** The binary transition equivalence for GF-322, GF-364's ternary two-pair and Hamming transfers, and GF-365's exact prefix, residual-factor, cleared-window and qualitative classical conclusions are checked. Separate kernel bounds cover time-twisted cycles and incomplete exponential sums. [Formal map](formal-phase46.md)

### Q36. Which external hypotheses remain?

**External input / Conditional / Open.** GF-364/GF-416 use ST-10 pure-power separation via the Schmidt–Schlickewei Subspace Theorem. GF-402/GF-441 require the stated restricted exponent-one and relevant fixed-cofactor inputs. GF-425 uses Roth and Mahler's method, GF-423 uses Maynard for its protected-prime consequence, and GF-406 uses finite irrationality measures. Actual-orbit window and row hypotheses in GF-404/GF-405 still require target-specific proof. [Formal boundaries](formal-phase46.md) · [Preprint audit](s0-hexagon-preprints-audit-sol.md) · [Named problems](w1-o-external-problems-sol.md)

### Q37. What portion of the strongest existing results has complete formal coverage?

**Kernel-verified / Lean-supported paper proof.** The Wave IV map specifies 104 tracked results with 11 complete, 20 partial and 73 unformalized. The two new modules contribute 47 authored public declarations, including 35 theorem-directory entries. GF-384, GF-404 and GF-405 are complete at their stated scope; GF-322, GF-364, GF-365 and GF-385 are partial. [Coverage map](../../docs/atlas/formalization-coverage.toml) · [Declaration partition](formal-phase46.md)

### Q38. Did GF-365 or another major theorem progress toward full formal verification?

**Lean-supported paper proof.** `classical_of_coprime_divisor`, `stoneham_23` and `stoneham_35_radix6` verify the qualitative GF-365 limsup and lower greedy word bounds. All-prefix power saving, quantitative interval completion and cycle-grid bias, valuation thresholds and the quantitative upper-frequency coefficient remain written. GF-384 reached full coverage. [Lean Stoneham](../../NormalityChecker/CrossRadixStoneham.lean#L897) · [R5](r5-review-lean-sonnet.md)

## Explorer and computational research

### Q39. Is the Explorer actually running on Hail?

**Operational receipt.** Yes as of T0.7 and T1. The detached Phase 45 pin `ea21382` served real databases via a persistent user service. T1 found it active with no restarts and verified read-only API access. The Wave IV research checkout and the production pin are distinct. [T0 deployment](t0-hail-deployment-receipt.md) · [T1 live check](w2-t1-live-explorer-sonnet.md)

### Q40. What is its tested access URL?

**Operational receipt.** The tested browser URL was `http://127.0.0.1:8764/` through the owner-side SSH forward documented in T0.4–T0.5. [Tested tunnel](t0-hail-deployment-receipt.md#t04t05--service-and-access)

### Q41. Which permanent databases are available?

**Operational receipt.** `ln2-grind.sqlite`, `log-multi.sqlite`, `mixed-clocks.sqlite`, `smoke.sqlite` and `theta-order3.sqlite` were readable. T0 recorded 61,065 projected certificate rows across the five sources. `log-multi` was interrupted by a byte budget and the theta domain enumeration had unfinished evaluations. [Production catalogue](t0-hail-deployment-receipt.md#t07--production-smoke-tests)

### Q42. Is the agent configuration operational in both principal harnesses?

**Operational receipt.** T0 verified Codex on both the SSH and tunneled CLI routes. T1 invoked the skill in the Claude Agent harness and queried and replayed the live catalogue over the working route. The owner's interactive Claude Code workspace-trust prompt is still pending. [Codex receipt](t0-hail-deployment-receipt.md) · [Claude Agent receipt](w2-t1-live-explorer-sonnet.md)

### Q43. Which research assignments used existing certificates?

**Finite certificate.** Campaign XI T1 retrieved and replayed existing rows for Tracks A and D (BC-09, Legendre and rational-log windows) and G (theta order and mixed clocks). T0 replayed the exported GF-235 rational-log card. The principal DE proof track used checked-in proof records when its own data root was unavailable. [Live research uses](w2-t1-live-explorer-sonnet.md) · [Logarithm proof provenance](w1-de-log-order-sol.md)

### Q44. Which new occurrence and proof-search adapters were implemented?

**Finite certificate.** T2 added guarded word hits and Euler schedules, stationary rational duals, clipped-window seams, cyclic order lifts and multiplier concentration, and forbidden-word countermodels. T3 added objective and obligation filters, including separation of asserted and computed coverage. T4 added bounded isolated scratch replay with pinned checkers, exact thresholds and claim handling. [Adapter source](../../scripts/arithmetic_engine/phase46_occurrence.py) · [Operational reference](../../docs/engine/phase46-occurrence-search.md) · [R6](r6-review-t234-sonnet.md)

### Q45. Which computational discoveries supported genuine infinite theorems?

**Finite certificate / Paper proof.** Exact stationary duals and witnesses certify the finite optimization behind GF-406 and GF-409; graph replays check examples for GF-410, with the bounded census separately registered as GF-411. Euler schedules, Stoneham residue checks and cyclic word identities supported the written GF-407–GF-408, GF-415–GF-418 and GF-422 proofs. The live classical prefix measurements, GF-433 and GF-435 retain their finite certificate scopes. [Wave III exact replay](../../scripts/phase46_w3_escalation_sol.py) · [R8](r8-review-w3-sonnet.md)

### Q46. Can the owner safely inspect, restart and upgrade the service?

**Operational receipt.** T0.8 records service inspection, logs, restart, a pinned-clean-source upgrade, smoke checks and rollback to the previous revision. The production source is read-only, scratch state is separate and requests were disabled in the deployed service. [Owner operations](t0-hail-deployment-receipt.md#t08--operations) · [Deployment guide](../../docs/engine/hail-deployment.md)

## Publication and delivery

### Q47. Which complete manuscripts are available?

**Lean-supported paper proof / Paper proof.** Candidate N v1 and Candidate M v2 are complete Phase 46 manuscript packages, with source, bibliography, exact or bounded replay and verification notes. The complexity manuscript has an assessment and a proposed structure. Earlier packages are indexed separately. [Candidate N](../../papers/candidate-n-cross-radix-stoneham-v1/README.md) · [Candidate M v2](../../papers/candidate-m-polynomial-phase-v2/README.md) · [Candidate index](../../papers/CANDIDATES.md)

### Q48. Was the cross-radix Stoneham manuscript prepared?

**Lean-supported paper proof.** Yes. Candidate N, *Positive Word Frequencies and Discrepancy Bounds for Stoneham Numbers in Cross-Radix Expansions*, presents GF-365 and GF-364 with its separate kernel and Subspace-Theorem scopes, and was revised after R7. [Manuscript](../../papers/candidate-n-cross-radix-stoneham-v1/paper.tex) · [Verification](../../papers/candidate-n-cross-radix-stoneham-v1/VERIFICATION.md)

### Q49. Which papers received exact repaired-text reconstruction?

**Paper proof / Finite certificate.** R7 reconstructed Candidate N's window-rate and ternary constants and Candidate M v2's critical relations, chamber conditions and Euler–Frobenius coefficient recursion. Repair `e9bb4bd` revised both papers and their checkers. S0.2 separately reconstructed the affected Phase 45 result families and their R8 repairs. [R7](r7-review-p1-manuscripts-sol.md) · [P1 repair record](w1-p1-manuscripts-sonnet.md) · [S0 reconstruction](s0-audit-phase45-sol.md)

### Q50. Which historical-priority and specialist gates remain?

**Open.** Candidate N needs specialist review of subgroup exponential sums, Stoneham priority and the ST-10 input. Candidate M v2 needs a specialist in bracket-polynomial and torus-slice laws. GF-101 needs the human MathSciNet and zbMATH search and current Manai comparison before a priority claim. A focused complexity paper still needs specialist and priority review. [Remaining manuscript gates](w1-p1-manuscripts-sonnet.md) · [Candidate index](../../papers/CANDIDATES.md)

### Q51. Are occurrence benchmarks and glossary entries accurate?

**Finite verification receipt.** P2 added 28 occurrence rows (OB-01–OB-28) and nine glossary terms. R2 and repair `74ee4a5` corrected scopes and verified the registries and privacy scan, keeping infinite occurrence, counts, frequencies and gaps distinct. The BC and BF rosters and their statuses are unchanged. [Occurrence registry](../../docs/benchmarks/occurrence-benchmarks.toml) · [Glossary](../../docs/glossary.md) · [P2 repair](w1-p2-benchmarks-glossary-site-sonnet.md)

### Q52. Were all new and affected verification checks completed?

**Verification status.** R5 completed the two-module Hail build, axiom audit and both leanchecker runs. R8 replayed the Wave III verifier and tested mutations, and the repair replay agreed under ordinary and optimized Python. T0/T1 have live receipts and R7 records the source reconstruction and exact checker runs. P1 records the repaired Hail manuscript builds. The combined W4-A/W4-B generated checks, final Hail release gate and corresponding GitHub Actions CI receipt remain a later integration step. [R5](r5-review-lean-sonnet.md) · [R8](r8-review-w3-sonnet.md) · [R7](r7-review-p1-manuscripts-sol.md) · [Manuscript rebuilds](w1-p1-manuscripts-sonnet.md) · [Release gate](w4-synthesis-registry-blueprint-sol.md#integration-gate)

### Q53. How did the phase advance each of the four permanent objectives?

**Four objectives.** (1) **Normality and uniformity:** GF-415, GF-422, GF-431 and GF-436 give selected-window, finite-order or almost-everywhere uniformity at exact hypotheses; GF-407–GF-408 improve intrinsic occurrence. (2) **Nonnormality:** GF-384 verifies the full strict-chain result, and GF-426/GF-432 give nonuniform limits and explicit bias. (3) **Quantification:** GF-365 and GF-413–GF-418 give cross-radix bounds, joint coverage and sharp recurrence scales; GF-434–GF-435 give rational discrepancy. (4) **Limitations:** BA-185–BA-215 and GF-437–GF-441 identify arithmetic, descriptive and effective barriers. [Standing objectives](../../docs/research-objectives.md) · [Proof survey](../../docs/survey.md#phase-46-additions)
