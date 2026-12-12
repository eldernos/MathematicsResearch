# Phase 45 · Arithmetic discovery integration

Phase 45 proves exact finite orders for new polynomial phase families, simple nonnormality for divisibility-chain Lambert series, and power-saving discrepancy bounds for Stoneham numbers in new observation radices. It also narrows the unresolved arithmetic estimates for ln 2 and the original ternary Stoneham and factorial questions. The [Wave IV blueprint](w4-synthesis-registry-blueprint-sol.md) specifies 55 new results (GF-347–GF-401), 25 new barriers (BA-160–BA-184), and 12 external problem records (EOP-01–EOP-12). The [formal map](formal-phase45.md), [research ledger](research-ledger.md), [assignment manifest](assignment-manifest.toml), and [wildcard ledger](opportunistic-ledger.md) give the underlying evidence.

The evidence labels distinguish **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, **Conditional**, **External input**, and **Open** claims. Finite digit statistics are finite measurements only. Cross-provider AI review is not independent human peer review.

## Classical arithmetic balance

### Q1. Did any previously unresolved classical constant acquire first-order normality in any radix?

No. Normality of individual native Stoneham rays is inherited from known Stoneham and affine results. The complete logarithm still requires a collective carry or joint phase estimate. [Native families](w1-c-collective-carry-sol.md)

### Q2. Did any acquire higher finite-order normality?

No. The new exact orders concern constructed arithmetic values and polynomial phase sequences. [Order lifts](w1-de-order-classical-sol.md) · [Polynomial phases](w3-escalation-named-targets-sol.md)

### Q3. Did any acquire a new intrinsic nonnormality theorem?

No previously unresolved classical benchmark received that classification. The new intrinsic simple-nonnormality theorem applies to strict divisibility-chain Lambert sums, including the reciprocal Fermat example whose nonnormality was already known in-project. The Stoneham radix results quantify new partial distributions. [Chain laws](w1-hj-phases-chains-sol.md) · [Stoneham windows](w3-escalation-named-targets-sol.md)

### Q4. Did we bound total wrap duration, rather than only episode starts?

Yes. Each maximal marked run has one sign, recovered from its exit carry with terminal lookahead. Clipped run lengths give the signed durations and exact digit counts. For binary ln 2, the lower bound is (1/(2 ln 2 ln K)−o(1))(ln N)² unwrapped shifts. GF-182 uses the prime number theorem and gives K = 3.376664, with coefficient about 0.5928. Marcovecchio's published exponent gives the fallback coefficient about 0.5663. Sublinear total duration remains open. [Wrap bounds](w1-ab-wrap-recurrence-sol.md) · [R1](r1-review-abcde-sonnet.md)

### Q5. Did the corrected logarithm-state mean advance?

Yes as an exact reduction. The centered rational-state sum minus positive wrap duration must be o(N) for binary simple normality. Constant-block escape would make each signed wrap duration o(N), reducing the mean question to the rational head. Both the arithmetic escape and the needed balance remain open. [Corrected mean](w1-ab-wrap-recurrence-sol.md#4-conservation-and-exact-lifts-a2-a3) · [Constant-block test](w1-abc-alternative-sonnet.md)

### Q6. Did a telescoping or conservation-law certificate succeed?

Yes. GF-349 is a kernel-verified radix-forcing digit-sum identity. The signed wrap count and weighted packet tag conservation give exact accounting with their stated hypotheses. They isolate the all-scale cancellation needed for ln 2. [Lean theorem](../../NormalityChecker/DiscoveryIntegration.lean#L45) · [Conservation proofs](w1-ab-wrap-recurrence-sol.md) · [Weighted resets](w1-c-collective-carry-sol.md)

### Q7. Did the odd-denominator recurrence yield a positive-density actual digit event?

No. The exact cutoff and modular recurrence give outward guards for actual words and word weights. Interior guard ambiguities are sparse under the tail-width hypothesis. Protected residues alone still permit every short binary word on a complementary grid, and positivity of the lower transition count remains open. [Odd-state guards and obstruction](w1-ab-wrap-recurrence-sol.md#5-odd-state-dynamics-guards-and-protected-primes-a4-b1-b2)

### Q8. Did we establish strict upper discrepancy below one for a classical target?

Yes for the actual binary Stoneham number in radices B = 5·2ᵖ, p ≥ 2, and for α(3,5) in radix 6. The latter bound is (5/4) log₆ 2 < 1/2. The ordinary Lambert value E(4) gained a sharper existing strict binary bound. Strict upper discrepancy of binary ln 2 and ternary α(2,3) remains open. [Stoneham bounds](w3-escalation-named-targets-sol.md) · [Lambert bounds](w1-fg-partitions-lambert-sol.md)

### Q9. What are the strongest actual digit-frequency bounds now available?

For the Stoneham windows of GF-365, each length-L word has lower frequency at least ρ/Bᴸ and upper frequency at least (λρ/θ)/Bᴸ, with ρ the certified uniform component and λ and θ the clearance and growth rates. In full-clearance windows GF-396 gives separate lower and upper frequency bounds for 0ᴸ. The binary lower and upper one-frequencies of E(4) lie in [0.023688991226154, 0.669557212045131]. The factorial-period Lambert example has a limiting binary one-frequency in (0.173, 0.175). For binary ln 2 neither individual digit has a proved positive lower frequency. [Cross-radix windows](w3-escalation-named-targets-sol.md) · [Full-clearance bounds](w1-o1-open-problems-sol.md) · [Lambert frequencies](w1-fg-partitions-lambert-sol.md) · [Logarithm scope](w1-ab-wrap-recurrence-sol.md)

## Finite-family decomposition

### Q10. Did the four-family logarithm decomposition acquire stronger component laws?

Yes. Common-cutoff prime stripping is exact in bases 2 and 3. Each isolated ray is normal in its defining radix. The specified ternary smooth remainder satisfies D⁺ ≤ 5/6, and fixed-scale positive reset packets with a whole-layer gap are nonnormal. [Component laws](w1-c-collective-carry-sol.md)

### Q11. Did the complete remainder acquire a useful collective carry law?

Yes. The joint core/remainder threshold gives an exact shifted-window digit and mass transfer. A limiting product law with a uniform core would settle balance and full normality. The required native joint law is open. [Collective threshold](w1-c-collective-carry-sol.md#2-collective-carry-and-threshold-balance-c2) · [Lean carry](../../NormalityChecker/DiscoveryIntegration.lean#L402)

### Q12. Did weighted or wider reset groups overcome the prime-seed obstruction?

Yes at the individual ray level. Weighted conserving packets cover all binary prime rays q ≥ 5 and sufficiently large ternary prime rays in the specified spreads. The local cyclotomic criterion includes startup valuation tests for rational weights. Local q-integrality with bounded offsets and small spread still imposes residue cancellation, while the positive construction may use q in the weight denominators. A full partition with a useful digit law is open. [Reset classification](w1-c-collective-carry-sol.md#3-weighted-and-composite-reset-criteria-c3)

### Q13. Did the rough-seed remainder receive a new intrinsic classification?

No. Explicit arrival, clearance and tail budgets quantify the rough remainder. Controlling its rational head heights and signed seam terms is still required. [Rough-seed estimates](w1-c-collective-carry-sol.md#4-large-primes-sparse-arrivals-and-phase-errors-c4)

### Q14. Did the ternary decomposition prove more tractable than the binary one?

For an isolated ray, yes. The ternary component 2/3 + 2α(3,5) has the exact zero-wrap reflection and digit mass N+O(1) along N = 5ʲ−1. The complete ternary logarithm retains a collective seam problem. [Ternary comparison](w1-c-collective-carry-sol.md#5-direct-ternary-comparison-c5) · [Zero-wrap proof](w1-abc-alternative-sonnet.md)

### Q15. Did a countable aggregation theorem resolve a previously obstructed step?

Yes at fixed shifts and under explicit uniform-window hypotheses. Absolute summability guarantees convergence of the signed fractional lifts. If scaled error exceeds δ on at most a fraction f of a window, discrepancy transfer costs at most 2δ+f and the signed-seam corrected phase mean costs at most δ+f. The growing native cutoff needs those uniform estimates independently. [Aggregation proof](w1-c-collective-carry-sol.md#6-countable-aggregation-and-lean-4-targets-c6) · [Lean carry](../../NormalityChecker/DiscoveryIntegration.lean#L472)

## Order extension and classical transfer

### Q16. Did an arithmetic value advance from one established normality order to another?

Yes. For one explicit irrational X of exact binary order two, 5X has exact order three, including failure at order four. The rational templates have numerators 1499 and 7495 over 2¹⁶−1. Sparse perturbations also give rational-affine and polynomial lifts with the stated template hypotheses. [Lean witness](../../NormalityChecker/DiscoveryIntegration.lean#L673) · [Written constructions](w1-de-order-classical-sol.md#3-arithmetic-maps-that-lift-order--d3)

### Q17. Did we establish a new arithmetic correlation-cancellation mechanism?

Yes. Reflection cancels all odd Walsh masks on complete rational periods of binary α(2,3). Fixed-width nonempty masks have O(N¹⁵⁄¹⁶) actual prefix sums with width-dependent constants. Even-mask obstructions survive in other balanced reflected or polynomial models. [Walsh proof](w1-de-order-classical-sol.md#2-arithmetic-walsh-cancellation--d2)

### Q18. Did the order-extension solver produce useful minimal obligations?

Yes. Once order k holds, the (b−1)² endpoint contrasts for each length-(k−1) middle word give linearly minimal tests for order k+1. Binary order one to two requires the adjacent Walsh test. Order two to three requires masks 101 and 111, or just 101 if independent symmetry cancels 111. The Lean kernels handle supplied arrays and the written proof instantiates actual empirical word laws. [Obligation sheets](w1-de-order-classical-sol.md#6-proof-obligation-sheets-and-lean-targets--d4-and-e4) · [Formal scope](formal-phase45.md)

### Q19. Did Legendre, Padé or alternative approximation families yield new intrinsic conclusions?

They yielded guarded digit windows and an at-most-one error in the transition count from a sufficiently narrow rational box. The Padé and Euler continued-fraction centers for e and 1/e agree and give ratio-one safe depths. Four-term intersected Machin and BBP boxes certify 23 binary fractional places of π. The latter is a finite certificate. Positive lower transition density and first-order balance for the unresolved targets remain open. [Approximation proofs](w1-de-order-classical-sol.md#4-intrinsic-windows-and-coupling--e1e2) · [Lean transition count](../../NormalityChecker/DiscoveryIntegration.lean#L1442)

### Q20. Did the growing-head mechanism improve?

The transfer obstruction sharpened. In the positive native binary logarithm sum, the first omitted seed alone implies that a cutoff S must reach N−O(log N) to keep the absolute scaled error bounded near shift N. A polylogarithmic head can still model the head distribution. Extending that model to the full orbit requires modular cancellation of the omitted phases. [Growing heads](w1-de-order-classical-sol.md#5-growing-heads-and-accessible-balance-tests--e3e4)

### Q21. Which classical representation now has the most accessible sufficient theorem?

For binary first-order balance, the Padé representation of e and 1/e gives shared odd integral columns, zero clearing and ratio-one safe depths n log₂ n+O(n). The missing test is a half-density popcount on those certified prefixes. For strict binary discrepancy, ln 3 has the shortest native logarithm recurrence in the comparison, with 2m+log₂ m+O(1) observable shifts and one rational interval test. [Comparison and sufficient tests](w1-de-order-classical-sol.md#5-growing-heads-and-accessible-balance-tests--e3e4)

## Named external problems

### Q22. Which external problems were added to the OP registry?

EOP-01 ternary α(2,3), EOP-02 Stoneham radices, EOP-03 Erdős #68, EOP-04 the factorial part of #264, EOP-05 #406, EOP-06 binary Erdős–Borwein, EOP-07 Borel's conjecture, EOP-08 ln 2, EOP-09 π, EOP-10 e, EOP-11 normal numbers with bounded partial quotients, and EOP-12 reciprocal Fermat and divisibility-chain Lambert laws. [Registry](../../docs/benchmarks/open-problems.toml) · [Scope and status schema](../../docs/benchmarks/OP-SCHEMA.md)

### Q23. Which original problem statements and primary sources were checked?

Track O compared Bailey–Borwein's ternary question and radix theorem, the Erdős tracker statements for #68, #264 and #406, and their upstream Formal Conjectures formulations. It checked Kovač–Tao on irrationality sequences, Cook on factorial linear forms, and the #406 work of Lagarias, Saye, Dimitrov–Howe and Han Yu. The implications and priority audits also document comparisons to Montgomery, Kaufman, Queffélec–Ramaré, Erdős's 1948 paper, Tao–Teräväinen, Golomb and Sude's pinned release. The registry records the checked basis and limits for each card. [Original statement comparisons](w1-o1-open-problems-sol.md) · [R4 sources](r4-review-o2-site-sol.md) · [Manuscript and priority audit](w1-p-manuscripts-priority-sonnet.md)

### Q24. Which existing internal theorems imply externally recognizable results?

ST-10 gives superlinear complexity and aperiodicity for the exact ternary Stoneham target. GF-101 gives a computable cap-two absolutely normal number, strengthening the classical published existence statement. GF-342 implies irrationality for the strict divisibility-chain subfamily of Erdős #257. GF-106 gives strict binary upper discrepancy for its multiples-of-two support. [Exact implication audit](w1-o1-open-problems-sol.md#6-o9--implication-audit-for-q24q25)

### Q25. Which proposed equivalences were rejected after exact comparison?

Binary normality, base-6 nonnormality and binary Stoneham product results do not transfer to ternary normality of α(2,3). Superlinear ternary complexity allows a missing digit. Restricted Lambert supports, ordinary divisor counts, unitary counts and prime-divisor counts must be matched by actual equality to a named sum. A logarithm head's law does not settle the full logarithm, and effective cap-two normal selection does not address Borel's algebraic-number conjecture. The #264 factorial assertion implies #68 by the all-minus-one tail and a valid first term. [Rejected equivalences and exact implications](w1-o1-open-problems-sol.md#6-o9--implication-audit-for-q24q25) · [R4](r4-review-o2-site-sol.md)

### Q26. Did the ternary Stoneham question advance?

Yes. Lean verifies the actual prefix split with ternary carry. Stitching rational sections reproduces the actual digits outside a set of density zero, using ST-10's pure-power separation with the Subspace Theorem. Strict D⁺ < 1 is equivalent to positive lower frequencies of pairs outside {00,22} and outside {11}. Those lower bounds and ternary normality are open. [Lean split](../../NormalityChecker/DiscoveryIntegration.lean#L1629) · [Stitching and pair criterion](w3-escalation-named-targets-sol.md#2-ternary-digits-of-the-binary-stoneham-number)

### Q27. Did the nonnormal radix catalogue improve?

The full-clearance theorem gives an explicit sufficient simple-nonnormality region via frozen zero windows and their upper density. Wave III added quantitative results in radices outside the Bailey–Borwein theorem's divisibility hypothesis. Its new positive uniform components prove disjunctivity and strict upper discrepancy there. The normality verdict in those new radices remains open. [Full-clearance catalogue](w1-o1-open-problems-sol.md#2-o5--valuation-windows-across-radices) · [Partial-clearance power saving](w3-escalation-named-targets-sol.md#1-effective-uniform-components-in-cross-radix-stoneham-orbits)

### Q28. Did Erdős #68 advance?

Yes. Rationality of the unaltered sum is equivalent to an eventual one-sided factorial carry corridor. Adjustable lookahead yields sparser schedule tests, and fixed prime poles and divergent factorial-lattice tails exclude specific positive partition and truncation methods. An infinite sequence of corridor failures for the literal sum remains open. [Factorial carries](w1-o1-open-problems-sol.md#3-o6--erdős-68-and-factorial-carries) · [Lookahead](w3-escalation-named-targets-sol.md#3-factorial-reciprocal-series) · [Partition obstruction](w1-fg-partitions-lambert-sol.md)

### Q29. Did the factorial case of #264 advance?

Yes. Bounded shift sequences have an eventual exact decoder, separation and a Hausdorff-dimension-zero value set at fixed bound. An explicit computable family of algebraically independent sums uses signs ±1 with the minus sign off a prescribed sparse set. The universal factorial assertion remains open. The published powers-of-two counterexample is a different instance. [Bounded perturbations](w1-o1-open-problems-sol.md#4-o7--erdős-264-and-bounded-factorial-perturbations) · [Independent examples](w3-escalation-named-targets-sol.md#3-factorial-reciprocal-series)

### Q30. Did #406 acquire a meaningful new theorem or limitation?

Yes. For each k ≥ 0, one of `2^n`, `2^(n+2·3^k)` and `2^(n+4·3^k)` has ternary digit 2 at place k+1, with units numbered zero. Also, when 2ⁿ has only digits 0 and 1, multiplication by four preserves that property exactly when the word has no adjacent ones. The finite certificate through n = 100,000 leaves 0, 2 and 8. The finiteness problem is open. [Lean lag theorem](../../NormalityChecker/DiscoveryIntegration.lean#L1493) · [Whole-word rule and finite replay](w1-o1-open-problems-sol.md#5-o8--erdős-406-and-the-carry-restriction-on-powers-of-two)

### Q31. Did any additional externally documented problem prove more tractable?

The strict divisibility-chain subfamily of #257 admits a direct irrationality proof from exact rational denominators and a vanishing positive cleared tail. The prime-support identity reduces #69 to an exact #257 instance whose irrationality is external work of Tao–Teräväinen. The cap-two normal selection also has a clean specialization of GF-101 and a separate published existence precedent. [Implication audit](w1-o1-open-problems-sol.md#6-o9--implication-audit-for-q24q25) · [Priority audit](w1-p-manuscripts-priority-sonnet.md#p5-gf-101-priority-audit-the-question-labelled-phase-45-q70)

### Q32. Did any named problem receive a complete solution?

No. The phase gives quantitative partial results and exact reformulations for named questions. The EOP cards retain their recorded project statuses. [External status assessment](w3-escalation-named-targets-sol.md#5-external-status-and-formal-statements)

### Q33. If so, what is the exact original proposition?

No new complete solution triggers that condition. The original propositions are recorded in the EOP registry, including normality of α(2,3) in radix 3, irrationality of the reciprocal factorial-minus-one sum and finiteness of the powers of two with ternary digits in {0,1}. [Exact statements](../../docs/benchmarks/open-problems.toml) · [Formal Conjectures comparison](w1-o1-open-problems-sol.md#7-o10--formal-conjectures-compatibility-and-lean-priorities)

### Q34. What mathematical, formal and review evidence supports its resolution?

There is no new complete named resolution to support. The partial results have written proofs, kernel-checked carry and lift statements, and scoped exact finite replays. R2, R4, R8 and R9 document the mathematical, source, verifier and formal reviews. [Formal map](formal-phase45.md) · [Review and repair ledger](research-ledger.md#reviews-and-repairs)

### Q35. What historical-priority uncertainty remains?

Sude's pinned work overlaps the reciprocal Fermat integer reflection and weighted geometric calculation. Candidate L v2 identifies that overlap and records broader chain statements for specialist review. Cook's eventual successor criterion overlaps the #68 corridor, while the sparse lookahead extensions require comparison. Bracket-word sources establish prior art for polynomial phase laws. GF-101's uniform relative selection and field tower have provisional priority pending a human literature search. [Track P priority audit](w1-p-manuscripts-priority-sonnet.md) · [Named-problem source audit](w1-o1-open-problems-sol.md)

## Partitions and Lambert

### Q36. Did elementary or analytic bank widths improve?

The elementary jointly quantized banks reach helper cofactor O((log p)⁶(log log p)⁴), saving one log-log factor. The best unconditional analytic width remains GF-287. A uniform positive log-Mahler gap would give an analytic improvement under the stated inverse-theorem argument. [Bank proof and analytic comparison](w1-fg-partitions-lambert-sol.md)

### Q37. Did global partition deadlines approach N log N?

The elementary deadline improves to O(N(log N)⁶(log log N)⁴). The inherited analytic O(N(log N)⁴(log log N)¹⁴/(log log log N)⁹) remains stronger. O(N log N) and an unconditional log exponent below four remain open. [Global schedule](w1-fg-partitions-lambert-sol.md)

### Q38. Did improved packet structure yield actual digit laws?

It gave an exact accounting of positive native partition packets and nonnormality for fixed-scale reset packets with a whole-layer gap. The improved global ln 2 partition leaves its digit law open. Separately, the reflection and terminal-increment packets for factorial-period Lambert sums yield computable frequencies for every fixed word. [Native packets](w1-c-collective-carry-sol.md) · [Factorial-period laws](w1-fg-partitions-lambert-sol.md)

### Q39. Did weighted boundary flux settle a Lambert carry mean?

No. Ordered signed flux recovers the exact floor carries. Matched finite-window flux, raw and displacement laws and all unweighted block-sum laws can still give carry means 7/8 and 1/8. The critical squarefree carry mean remains open. [Flux theorem and counterexample](w1-fg-partitions-lambert-sol.md)

### Q40. Did the signed thresholds descend?

No. Ordinary stretch 15 and squarefree stretch 14 remain open. Phase-blind Fourier data lose the carry sign, and the source-disjoint full-packet magnitude budget cannot close the specified gaps. The exact 512-bit prefix counts are finite measurements. [Signed thresholds and budgets](w1-fg-partitions-lambert-sol.md)

### Q41. Did raw collision estimates yield a useful intrinsic theorem?

They yielded a rigorous limitation. Stationary binary transport laws can match all joint observations on at most W columns and all unweighted block sums while having packed raw collision-entropy rates zero and one. A new intrinsic digit classification for the critical Lambert orbit remains open. [Collision obstruction](w1-fg-partitions-lambert-sol.md)

### Q42. Did factorial cross-applications produce genuinely new irrationality results?

Yes for constructed families. Arbitrarily large absorbing factorial cuts imply irrationality under the stated lower bound on denominators. An effective perturbation with upper density one realizes this criterion. The factorial-period Lambert sum is Liouville transcendental, and Wave III gives algebraic independence for computable full-support sign variants of the factorial reciprocal series. Erdős #68 itself remains open. [Factorial cross-applications](w1-fg-partitions-lambert-sol.md) · [Full-support construction](w3-escalation-named-targets-sol.md#32-computable-transcendental-examples)

## General discovery and wildcards

### Q43. Did polynomial-phase exact normality classifications advance?

Yes. Binary quadratics with irrational leading coefficient α have exact order three except at fractional part {4α} = 1/√12 or 1−1/√12, where the order is four. Ternary irrational-leading cubics have exact order four. In odd prime radix p, degree ps with s ≥ 1 and s+1 dividing p−1 has exact order ps+(ps+1)/(s+1)−1. A finite progression mixture handles rational coefficients above the highest irrational degree. [Phase laws](w1-hj-phases-chains-sol.md) · [Prime-radix proof](w3-escalation-named-targets-sol.md#4-an-exact-order-family-for-polynomial-phase-digits) · [Candidate M](../../papers/candidate-m-polynomial-phase-v1/README.md)

### Q44. Did mixed-clock frequency fields acquire stronger structure?

Yes. For the oriented mixed-clock laws with rational masses on grid sites, the zero-site split may be algebraic irrational. It shifts the one-sided CDF deviations by a common amount, so their spread and the limiting extreme discrepancy are rational. [Mixed-clock proof](w1-hj-phases-chains-sol.md#2-mixed-clocks-theta-and-euler-operators)

### Q45. Did a new undilated theta core or order-three witness emerge?

No new order-two core or order-three witness was certified. Stable cores of 5m for m dividing 2³⁵−1 give exact binary order one, and a repetition valuation test gives a further order-three exclusion. The production census recorded 2,046 order-one tables and two unevaluated inputs, 1001155 and 1001755. [Theta proof](w1-hj-phases-chains-sol.md#2-mixed-clocks-theta-and-euler-operators) · [Bounded census](w2-t6-agent-workflow-demo-sonnet.md#6-read-only-check-of-production-copies-on-hail)

### Q46. Did Euler-square or higher modular-power balance advance?

Yes. For the actual binary Euler square, 1−D_N = O(log log N/(log N)³⁄⁴). For the binary denominator-three Euler cube with a nonzero integer polynomial differential operator P of positive leading coefficient, the two-word law is (1/2,0,0,1/2) if 3 divides P(0), and (1/6,5/12,5/12,0) otherwise. [Euler proofs](w1-hj-phases-chains-sol.md#2-mixed-clocks-theta-and-euler-operators)

### Q47. Did the divisibility-chain theorem receive broader applications?

Yes. All strict chains with initial period at least two give simple nonnormality in their defining radix, including binary initial period two by the written proof. Atomlessness, exact arbitrary-prefix counts and discrepancy convergence extend the orbit description. The stated nonconstant polynomial ruler weights also admit a convergent orbit law. The factorial-period case gives computable word frequencies and Liouville transcendence. [Chain laws](w1-hj-phases-chains-sol.md#3-divisibility-chain-orbit-laws-and-exact-counts) · [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md) · [Formal scope](formal-phase45.md)

### Q48. Did reciprocal Fermat frequencies or discrepancies acquire new exact arithmetic descriptions?

Yes. Reflection gives exact counts at arbitrary cutoffs, computable limiting word frequencies and logarithmic count error. The common discrepancy limit is enclosed in [0.211806683357029269532497753, 0.211806683357029269532497755] by GF-387. GF-385 supplies the convergence proof. [Reciprocal Fermat arithmetic](w1-hj-phases-chains-sol.md#4-reciprocal-fermat-arithmetic-and-priority) · [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md)

### Q49. Which genuinely unexpected wildcard results were established?

The rational Markov cycle criterion gives rational discrepancy and rational maximizing endpoints. For a biased rational binary Bernoulli law, the unique maximizing endpoint is irrational and computable with a dyadic error budget. In binary digit space, D⁺ < 1 and D⁻ > 0 are Σ⁰₂-complete and K₂ is Π⁰₃-complete. The discrepancy limits fail uniform limit computability even on the stated two-value promises. [Markov and Bernoulli proofs](w1-wildcard-sol.md) · [Complexity proofs](w1-wildcard-sonnet.md) · [Wildcard ledger](opportunistic-ledger.md)

### Q50. Which new infinite mathematical problems can now be computed exactly?

For supported phase parameters, limiting word frequencies reduce to exact cylinder volumes and primitive relation tests. For strict chains with computable periods, reflection gives arbitrary-prefix word counts and effective limiting frequencies. Finite Markov Bellman certificates give rational limiting discrepancies under the cycle hypotheses. The Bernoulli digit rule computes the irrational endpoint and yields rational enclosures of its discrepancy. [Phase algorithm](w1-hj-phases-chains-sol.md) · [Chain manuscript](../../papers/candidate-l-divisibility-chain-v2/README.md) · [Markov and Bernoulli proofs](w1-wildcard-sol.md)

## Agent research capability

### Q51. Is the Arithmetic Search Engine skill discoverable by the intended agent harnesses?

Yes. The repo-local `.agents/skills` and `.claude/skills` manifests were found with identical contents, valid frontmatter and working documented commands. The T6 agent walked both locations directly. [Skill setup](../../docs/engine/agent-skill.md) · [T6 discovery](w2-t6-agent-workflow-demo-sonnet.md#1-skill-discovery-q51)

### Q52. Which research agents actually used it?

The Sonnet 5.5 high T6 research agent ran catalogue, query, card, frontier, export, replay and opt-in request workflows. The R3 Sonnet reviewer independently exercised the skill commands against scratch fixtures. The records establish these observed uses. [T6 workflow](w2-t6-agent-workflow-demo-sonnet.md) · [R3 audit](r3-review-t-skill-api-sonnet.md)

### Q53. Which mathematical assignments benefited from existing certificates?

T6 used ln 2 certificates to identify the centered-state and wrap-duration proof obligation. Theta period receipts identified two unresolved cap hits. The mixed-clock width-two records led to a width-three contrast for both d = 5 clocks and established their exact order within the checker scope. [T6 research use](w2-t6-agent-workflow-demo-sonnet.md#7-how-retrieval-informed-three-phase-45-questions-q53)

### Q54. Which new bounded searches were requested by agents?

T6 queued three proposals in opt-in scratch state: four odd theta denominators 1004097 through 1004103, a two-node ln 2 calculation at N = 8 and 16, and width three for the two denominator-five mixed clocks. They remained queued. [Request receipts](w2-t6-agent-workflow-demo-sonnet.md#8-bounded-requests-and-permission-separation-q54-q59)

### Q55. Does the permanent data directory configuration work across hosts?

The configuration supports explicit data and state directories on Windows and Linux. Windows scratch reads preserved the database hash and directory listing, and two Hail production copies were indexed locally with separate state. Hail also exercised isolated fixtures. The receipts cover those configurations and copies. [Configuration](../../docs/engine/agent-skill.md) · [Data and state isolation](../../docs/engine/query-api.md#source-and-state-isolation) · [Hail copies](w2-t6-agent-workflow-demo-sonnet.md#6-read-only-check-of-production-copies-on-hail)

### Q56. Does the query API support exact mathematical filtering?

Yes. The API uses exact rational margin and integer denominator comparisons, with theorem, constant, order, evidence, status and replay filters. T6 reproduced combined filters by independent Fraction arithmetic, including the inclusive threshold beyond binary floating-point precision. [Exact API](../../docs/engine/query-api.md#exact-search) · [T6 retrieval](w2-t6-agent-workflow-demo-sonnet.md#3-retrieval-q52)

### Q57. Can certificates be retrieved by theorem, constant and external problem?

Yes when the relevant metadata is recorded. Theorem or adapter and constant name or BC ID worked in T6. Its original EOP lookup exposed a prefix defect. Repair fe82224 accepts EOP IDs and exposes registry cards with zero matches. A certificate is retrieved by EOP only when its metadata links it to that problem. [Repaired API contract](../../docs/engine/query-api.md#exact-search) · [Original T6 finding](w2-t6-agent-workflow-demo-sonnet.md#9-friction-and-gap-log)

### Q58. Are incomplete evaluations and missing hypotheses visible?

Yes. Cards and frontiers list missing mathematical hypotheses. Jobs retain incomplete evaluations, exact input and resource reasons where recorded, and legacy aggregate counts where input rows are unavailable. Unevaluated theta inputs therefore remain open in the capped census. [T6 frontiers and receipts](w2-t6-agent-workflow-demo-sonnet.md#4-cards-frontiers-missing-hypotheses-and-incomplete-evaluations-q58) · [Explorer demonstrations](w2-u-explorer-impl-sol.md)

### Q59. Are query and execution permissions properly separated?

Yes. Query and export are read-only. Proposals require opt-in, bounded allowlisted inputs and a separate queue, with deduplication. Queueing records a receipt. Admission and execution remain owner operations. [Request permissions](../../docs/engine/query-api.md#requests) · [T6 rejection and opt-in tests](w2-t6-agent-workflow-demo-sonnet.md#8-bounded-requests-and-permission-separation-q54-q59)

### Q60. Can results be exported and independently replayed?

Yes. Six T6 exports replayed, CLI and HTTP exports agreed, and tampering was rejected. Three cases were rederived with independent integer and Fraction arithmetic. For the three theta cases the independent check covered the recorded count arithmetic. Checker provenance bounds replay compatibility. [T6 replay receipts](w2-t6-agent-workflow-demo-sonnet.md#5-export-and-independent-replay-q60) · [API contract](../../docs/engine/query-api.md)

## User interface and production engine

### Q61. Is the improved dashboard usable for research exploration?

Yes in the documented fixtures and browser sessions. Six routes support filtering, provenance, exact cards, unresolved inputs and export. Desktop and narrow layouts, keyboard drawers and partial catalogue recovery were exercised. Full screen-reader and concurrent-load performance acceptance remain open. [Explorer acceptance](w2-u-explorer-impl-sol.md)

### Q62. Can the owner inspect actual formulas and exact digit laws?

Yes where certificates record them. The drawer exposes formulas, exact word laws, hypotheses, scope and provenance, preserving integers outside JavaScript's safe range. Synthetic UI fixtures test display. Arithmetic receipts provide the evidence for the values. [Explorer exact data](w2-u-explorer-impl-sol.md#api-and-exact-data)

### Q63. Can compatible Pareto frontiers be compared clearly?

Yes. Comparison requires agreement on target, radix, metrics, units and directions, definition, scope, evidence and model. Separate panels retain incompatible data without plotting it against the reference. The positive-window and 24-node GF-265 fixtures checked exact comparator behavior. [Frontier demonstration](w2-u-explorer-impl-sol.md#demonstrations)

### Q64. Can all production databases be inspected without disruption?

The catalogue supports read-only multi-database inspection. For pending WAL frames it reads a private copy, and locked sources can yield a partial catalogue while other sources stay available. The production receipt covers copies of two small Hail databases. A complete production census is unverified. [Source policy](../../docs/engine/query-api.md#source-and-state-isolation) · [Hail observations](w2-t6-agent-workflow-demo-sonnet.md#6-read-only-check-of-production-copies-on-hail) · [Lock test](w2-u-explorer-impl-sol.md#demonstrations)

### Q65. Which existing production results were successfully ingested or reconstructed?

T6 indexed 800 existing mixed-clock width-two certificates and 2,046 existing exact-order-one theta tables from two schema-2 copies. One card from each family replayed with a compatible checker. The missing theta denominators 1001155 and 1001755 were reconstructed from the enumerated domain and certificate set as unevaluated inputs. [Production copy receipts](w2-t6-agent-workflow-demo-sonnet.md#6-read-only-check-of-production-copies-on-hail)

### Q66. Which new overnight search suites are available?

Track S supplies a bounded scratch suite with a baseline and one adaptive pass over six adapters: polynomial phase, divisibility-chain Lambert, logarithm and collective carry, Stoneham observation windows, factorial reciprocals and weighted logarithms. Each invocation has explicit resource caps and preserves limit receipts. [Suite and limits](../../docs/engine/phase45-suites.md)

### Q67. Can old jobs be resumed safely under their compatible checker source?

Yes for jobs whose recorded provenance and source match the resumption path. The Phase 45 suite binds checker fingerprint, Git revision and execution hash, checkpoints transactionally, and fails before opening a writer on source mismatch. Catalogue read compatibility and checker replay compatibility are separate from permission to resume a producing job. [Scratch resume contract](../../docs/engine/phase45-suites.md#scratch-execution-and-resume) · [Engine operations](../../docs/engine/README.md)

## Publication and overall assessment

### Q68. Which manuscripts received meaningful new mathematical material?

Candidate L v2 adds strict-chain simple nonnormality, including the binary period-two case, and the strengthened word-count and limit-law exposition. Candidate M v1 develops exact finite normality orders for polynomial phases, including the binary quadratic exceptional phases and ternary cubic calculation. [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md) · [Candidate M](../../papers/candidate-m-polynomial-phase-v1/README.md)

### Q69. Which papers are recommended for publication or specialist review?

Track P's specialist-reading order is L v2, Paper A, Paper C, Paper D, M, Paper B's elementary part, the many-source manuscript after a PDF and explicit constants, and Paper E. L v2 needs a digit-expansion specialist and a Sude priority check. M needs a bracket-word or uniform-distribution specialist. No candidate was promoted for submission. [Readiness assessment](w1-p-manuscripts-priority-sonnet.md#p1-reassessment-of-the-candidate-batch) · [Candidate inventory](../../papers/CANDIDATES.md)

### Q70. Did historical-priority investigations resolve important uncertainties?

They established concrete overlap with Sude's geometric formulas and confirmed cap-two existence in Queffélec–Ramaré's primary text. A scalar effective selection is deducible from published ingredients with a fixed decay bound. GF-101's uniform relative choice over a computable field and its resulting field tower remain distinct, with priority provisional. Candidate M credits bracket-word frequency and complexity precedents. [Priority comparisons](w1-p-manuscripts-priority-sonnet.md) · [R6](r6-review-p-manuscripts-sol.md)

### Q71. Does the public Open Problems section accurately represent our progress?

Yes in the R4-repaired source. It displays the twelve public problems with source basis, evidence and remaining assertions. The Wave IV blueprint attaches new scoped results and barriers while retaining the project statuses. The public build is separate from the local Explorer's production catalogue. [Public prose](../../docs/open-problems.md) · [EOP registry](../../docs/benchmarks/open-problems.toml) · [R4 review](r4-review-o2-site-sol.md)

### Q72. Which new results are fully kernel-verified?

The blueprint labels GF-349 (radix forcing sums), GF-358 (actual binary order lift), GF-360 (transition enclosure), GF-363 (actual ternary Stoneham split) and GF-384 (Lambert reflection and the stated nonnormality cases) **Kernel-verified**. In total `DiscoveryIntegration` contributes 61 authored public theorems with 72 audited public declarations including definitions and equations. [Formal map](formal-phase45.md) · [Blueprint registry](w4-synthesis-registry-blueprint-sol.md#result-registry)

### Q73. Which are written proofs, supporting formal results or finite certificates?

The signed wrap classification, collective transfer, minimal order-extension tests, factorial corridor and selected phase, chain and Markov laws are **Lean-supported paper proofs** with the kernel scopes in the formal map. The prime-radix phase family, Stoneham power-saving and stitching, factorial independence, and Bernoulli and complexity results are **Paper proofs**. GF-361, GF-371, GF-387, GF-393 and GF-394 are **Finite certificates** for the stated enclosures or workflows. Missing whole-orbit estimates remain **Open**. [Complete result scopes](w4-synthesis-registry-blueprint-sol.md#result-registry) · [Formal scope](formal-phase45.md)

### Q74. Did any permanent BC or BF benchmark classification change?

No. The 50 classical constants and 27 arithmetic-family benchmark classifications were preserved. The blueprint's Hail validation records both benchmark files byte-for-byte unchanged. [BC roster](../../docs/benchmarks/classical-constants.toml) · [BF roster](../../docs/benchmarks/arithmetic-families.toml) · [Hail validation](w4-synthesis-registry-blueprint-sol.md#blueprint-validation)

### Q75. Did an OP classification change?

No after initial registration. EOP-01 through EOP-12 retain their assigned statuses. Wave III and Wave IV add scope-specific evidence and references. The registry has no problem marked resolved. [EOP registry](../../docs/benchmarks/open-problems.toml) · [Status assessment](w3-escalation-named-targets-sol.md#5-external-status-and-formal-statements)

### Q76. Were all new and affected verification checks completed?

The track and repair receipts cover their exact verifiers, engine tests and manuscript checks. R9 passed the Hail build, axiom audit and kernel replay. The blueprint passed an isolated post-repair Hail build, index regeneration, strict portal, inventory, barrier and EOP checks. The subsequent combined-branch verification belongs in `notes/phase45/verification.md`. [Formal receipts](formal-phase45.md#hail-audit-receipts) · [Blueprint receipts](w4-synthesis-registry-blueprint-sol.md#blueprint-validation) · [Research ledger](research-ledger.md)

### Q77. How did Phase 45 advance each of the four permanent research objectives?

1. **Normality.** The multiplier-five witness raises exact binary order from two to three. Prime-radix polynomial phases give infinite exact-order families. Three new retained-degree families preserve normality of odd-radix Stoneham numbers. [Order lifts](w1-de-order-classical-sol.md) · [Prime phases](w3-escalation-named-targets-sol.md) · [Retention](w1-hj-phases-chains-sol.md)
2. **Nonnormality.** Divisibility-chain Lambert sums are simply nonnormal in the defining radix. Full-clearance Stoneham windows give a quantitative nonnormality criterion and fixed reset packets give intrinsic nonnormality under their gap hypothesis. [Chain proof](w1-hj-phases-chains-sol.md) · [Stoneham clearance](w1-o1-open-problems-sol.md) · [Reset packets](w1-c-collective-carry-sol.md)
3. **Digit distributions.** Cross-radix Stoneham windows yield power-saving discrepancy and positive lower word frequencies. Chain, Markov, Bernoulli and selected Lambert models give computable exact laws, limiting discrepancies or effective enclosures. [Wave III bounds](w3-escalation-named-targets-sol.md) · [Chain laws](w1-hj-phases-chains-sol.md) · [Discrepancy constructions](w1-wildcard-sol.md)
4. **Limitations.** The phase gives 25 new barriers, including protected-residue freedom, carry and collision indistinguishability, factorial pole and truncation obstructions, and sharp descriptive and arithmetical complexity for discrepancy classes. [Barrier inventory](w4-synthesis-registry-blueprint-sol.md#barrier-atlas) · [Complexity proof](w1-wildcard-sonnet.md)
