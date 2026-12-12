# Phase 45 Wave IV integration blueprint

Baseline `d6b53a0` has 526 registered results through GF-346, 159 barriers through BA-159, and 477 representation-graph nodes with 542 edges. This blueprint reserves **GF-347–GF-401**, **BA-160–BA-184**, and **E-0543–E-0589**. The integrated counts are 581 results, 184 barriers, 562 nodes and 589 edges. Cross-provider AI review is not independent human peer review.

The source tables below are ready for a subsequent integration. The [application block](#apply-and-verify) consumes the exact fenced data from this file. It checks the Phase 44 boundaries before writing. The Lean census gives both the baseline and the R9-repaired source positions.

## Source and review ledger

- Stage 0 recovered the Phase 44 proof hypotheses and identified two scope repairs and one affine-dimension clarification. [Stage 0](s0-audit-phase44-sol.md)
- W1-AB, W1-C and W1-DE supply wrap duration, odd-state guards, collective carries and order/approximation transfers. R1's repairs are in `d6d9586`. The two squared-logarithmic constants have separate provenance, weighted packet windows require startup integrality, and a finite enclosure stays a finite statement. [W1-AB](w1-ab-wrap-recurrence-sol.md) · [W1-C](w1-c-collective-carry-sol.md) · [W1-DE](w1-de-order-classical-sol.md) · [R1](r1-review-abcde-sonnet.md)
- W1-O1, W1-FG, W1-HJ and the first wildcard supply the Stoneham and Erdős analyses, partitions, Lambert and phase laws, and Markov and Bernoulli constructions. R2's repairs are in `d7d83cb`. Preserve its separate full-clearance versus partial-uniformity claims and the exact small E(4) carry credit. [W1-O1](w1-o1-open-problems-sol.md) · [W1-FG](w1-fg-partitions-lambert-sol.md) · [W1-HJ](w1-hj-phases-chains-sol.md) · [W1-W1](w1-wildcard-sol.md) · [R2](r2-review-ofghjw1-sonnet.md)
- W1-T documents the skill and API. R3's margin, bounded-queue and permission repairs are in `fe82224`. Replay is scoped to the recorded checker and input. Requests and search frontiers preserve incomplete states. [W1-T](w1-t-engine-skill-api-sol.md) · [R3](r3-review-t-skill-api-sonnet.md)
- W1-O2 implemented the public problem registry and site. Use the R4-corrected records at `be09282` as the additive baseline, including their privacy and source rules. [W1-O2](w1-o2-op-registry-site-sonnet.md) · [R4](r4-review-o2-site-sol.md)
- W1-ABC and W1-W2 provide the constant-block and Fourier equivalences, the isolated ternary zero-wrap model, and the descriptive and computability classifications. R5's repairs are in `a3d6c3e`. Carry implications require decaying tails, run errors are clipped, B1 uses a common absolute correlation bound, and program completeness is relative to the valid-output promise. [W1-ABC](w1-abc-alternative-sonnet.md) · [W1-W2](w1-wildcard-sonnet.md) · [R5](r5-review-abc-w2-sol.md)
- W1-P registers the two drafts in the candidate inventory. R6's repairs are in `8467b58`. Candidate L v2 covers binary first period two by a written deduction. Candidate M distinguishes rational leading coefficients, the binary quadratic exceptional phases, and bracket-word precedents. Sude's pinned geometric reflection overlaps the repository result. GF-101 relative selection priority remains provisional. [W1-P](w1-p-manuscripts-priority-sonnet.md) · [R6](r6-review-p-manuscripts-sol.md) · [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md) · [Candidate M](../../papers/candidate-m-polynomial-phase-v1/README.md)
- W1-U specified the Explorer. W2-U implemented it and W2-S supplied six adapter families. R7's repairs are in `267c815`. Keep compatible comparison passports, exact boundary conditions and incomplete receipts. W2-T6 demonstrates read-only retrieval, export and replay and records the capped production θ census. [W1-U](w1-u-explorer-design-sonnet.md) · [W2-U](w2-u-explorer-impl-sol.md) · [W2-S](w2-s-search-adapters-sol.md) · [W2-T6](w2-t6-agent-workflow-demo-sonnet.md) · [R7](r7-review-us-sonnet.md)
- W3-Escalation adds power-saving Stoneham windows, ternary reproduction and the two-pair test, adjustable factorial lookahead, algebraic independence and the prime-radix phase family. R8 found two verifier-level Moderate issues. The `c2de099` repair addresses independent replay and fail-closed checks under optimization. [W3-Escalation](w3-escalation-named-targets-sol.md) · [R8](r8-review-w3-escalation-sonnet.md)
- W3-Lean introduced the DiscoveryIntegration module at `86559eb`. R9 reproduced Hail build, audit and kernel replay, with 72 public and 161 private/internal declarations and zero occurrences of the excluded axioms and recursion artifact. R9 M1 limits `wordFreq` order-extension claims to the abstract kernels plus a written instantiation. R9 M2 treats the identification of displayed polynomials with cylinder volumes as a written proof. The independent multiplier-five witness is a direct theorem about greedy word frequencies. Keep the auxiliary wrappers subordinate to their owning results. [W3-Lean](../../NormalityChecker/DiscoveryIntegration.lean) · [R9](r9-review-lean-sonnet.md)

## Stage 0 registry and evidence repairs

Apply these field edits to the identified records. A JSON null deletes the field. The additional proof note is appended when supplied. GF-303 becomes Paper proof and moves the reusable odd-order reflection lemma to GF-318. GF-308 keeps Lean-supported paper proof for the exact factorial-cleared integer lemma and its written local reductions. GF-312 retains its status and distinguishes the affine space from the probability polytope. BA-144, BA-147 and the existing graph mirror receive the corresponding evidence corrections without new IDs. For whole-file Unicode hygiene, replace only the six legacy set-difference slashes on five prose lines of GF-18, GF-23 and GF-29 with ∖. [Audit](s0-audit-phase44-sol.md) · [Result registry](../../docs/registry/GF.toml) · [Barrier atlas](../../docs/atlas/barriers.toml)

<!-- stage-zero -->
```json
{
  "GF-303": {
    "status": "paper",
    "scope": "Paper proof for the scaled Taylor congruence and its nonvanishing. The protected odd-order reflection lemma applies to the D1 rational orbit in GF-318. Approximate and digit-only pairings remain open under this obstruction. The Padé and Pell examples and their guarded prefixes are finite certificates.",
    "lean": null,
    "proof": [
      "notes/phase44/w1-arithmetic-balance-sol.md",
      "notes/phase44/w1-classical-intrinsic-sol.md",
      "notes/phase44/r3-review-abc-w1-sonnet.md",
      "notes/phase44/r7-review-lean-sonnet.md",
      "notes/phase45/s0-audit-phase44-sol.md"
    ]
  },
  "GF-308": {
    "statement": "A fixed layer-offset cap and normalized spread strictly below three exclude all sufficiently large prime seeds q from exact unweighted binary logarithm reset packets. A pole at 3 inside the q-part proves that this subsum is nonzero.",
    "scope": "Lean-supported paper proof. Kernel-verified nondivisibility of a nonzero factorial-cleared alternating sum on [1,K] at q > K K!, including composite q. The written deduction gives the geometric reduction, 3-local nonvanishing and q-local prime-seed obstruction. Weighted and wider-offset schemes lie outside these hypotheses.",
    "add_proof": "notes/phase45/s0-audit-phase44-sol.md"
  },
  "GF-312": {
    "statement": "The two sliding lower marginals differ by at most an endpoint term. For k ≥ 2 and fixed compatible lower marginals the signed affine extension space has dimension b^(k−2)(b−1)^2. At uniform lower marginals the nonnegative probability polytope has the same dimension. Degenerate lower laws can yield smaller dimension. The nonlast endpoint cells reconstruct the entire table with explicit error amplification.",
    "scope": "Lean-supported paper proof. Lean verifies the finite identities, unique zero-marginal completion, dimension count and stability. The deduction identifies the signed stationary-law extension space and the nonnegative polytope at uniform lower marginals. A binary marginal concentrated at zero has only the extension supported on 00.",
    "add_proof": "notes/phase45/s0-audit-phase44-sol.md"
  },
  "GF-318": {
    "lean": [
      "NormalityChecker.ArithmeticBalance.protected_grid_word_step",
      "NormalityChecker.ArithmeticBalance.protected_prime_excludes_reflection"
    ]
  },
  "BA-144": {
    "evidence_level": "Paper proof",
    "lean_scope": "none (paper proof only)",
    "sources": [
      "notes/phase44/w1-arithmetic-balance-sol.md",
      "notes/phase44/w1-classical-intrinsic-sol.md",
      "notes/phase44/r3-review-abc-w1-sonnet.md",
      "notes/phase45/s0-audit-phase44-sol.md"
    ]
  },
  "BA-147": {
    "witness_or_bound": "The 3-local pole inside the binary q-part proves nonvanishing. With zero binary offset every q ≥ 5 is excluded.",
    "lean_scope": "NormalityChecker.ArithmeticBalance.large_prime_seed_obstruction gives nondivisibility for a supplied nonzero factorial-cleared sum. The q-local reduction and 3-local nonvanishing are written deductions.",
    "sources": [
      "notes/phase44/w1-finite-family-sol.md",
      "notes/phase44/r3-review-abc-w1-sonnet.md",
      "NormalityChecker/ArithmeticBalance.lean",
      "notes/phase45/s0-audit-phase44-sol.md"
    ]
  }
}
```

## Result registry

Append these records in order to [GF.toml](../../docs/registry/GF.toml). The schema statuses `lean`, `lean+paper`, `paper` and `computation` map to **Kernel-verified**, **Lean-supported paper proof**, **Paper proof** and **Finite certificate**. **Conditional**, **External input** and **Open** appear in scope where they apply. Scope text uses Unicode with zero raw LaTeX backslashes. The prior GF-343 enclosure remains the original numerical result. GF-387 is the separate finite replay, paired with GF-385 for the convergence argument. [Registry schema](../../docs/registry/SCHEMA.md)

<!-- new-results -->
```toml
[[result]]
id = "GF-347"
title = "Exit carries recover signed logarithm wrap durations"
topic = "classical"
status = "lean+paper"
statement = "Mark the native binary Taylor state rₙ when rₙ > 1−1/(n+1). Each maximal marked interval has one wrap sign. The last rational carry is 2 for a positive interval and 1 for a negative interval. Summing the lengths gives both durations and the exact signed-wrap digit counts."
scope = "Lean-supported paper proof. The kernel recovers the positive duration from a supplied first nonneutral carry at n > 0 and gives the floor identity. The written deduction proves the signed marked-episode classification and handles terminal lookahead."
lean = ["NormalityChecker.DiscoveryIntegration.floor_with_tail","NormalityChecker.DiscoveryIntegration.positive_wrap_duration_from_exit"]
proof = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_ab_wrap_recurrence_sol.py"]
related = ["GF-301","GF-302"]

[[result]]
id = "GF-348"
title = "Squared-logarithmic unwrapped mass for the binary logarithm"
topic = "classical"
status = "lean+paper"
statement = "If every sufficiently late constant run starting at a ends by Ka+O(1), K > 1, the two logarithmic tails leave at least (1/(2 ln 2 ln K)−o(1))(ln N)² unwrapped shifts through N. For ln 2 this gives approximately 0.5928 using K = 3.376664, or approximately 0.5663 with the published limiting K = 3.57455391."
scope = "Lean-supported paper proof. The kernel gives a finite clipped run lower bound. The deduction sums clipped runs and proves sharpness within the run-end model. The stronger coefficient uses GF-182 and its prime number theorem input. The published fallback follows from Marcovecchio's irrationality exponent. The bound concerns a count of unwrapped shifts."
lean = ["NormalityChecker.DiscoveryIntegration.wrap_run_lower_bound"]
proof = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
inputs = ["Marcovecchio, Theorem 1.1 (2009)","Prime number theorem, as used in GF-182"]
computation = ["scripts/phase45_ab_wrap_recurrence_sol.py"]
related = ["GF-182","GF-302"]

[[result]]
id = "GF-349"
title = "Exact digit sums for radix forcings"
topic = "certificates"
status = "lean"
statement = "Let 0 ≤ x < 1, s₀ = 0, sₙ₊₁ = b sₙ + gₙ₊₁ and bⁿx = sₙ + tₙ. Set rₙ = {sₙ} and cₙ = ⌊rₙ+tₙ⌋. The first N digits have total mass (b−1) Σ₁≤n≤N(rₙ−cₙ) + Σ₁≤n≤N gₙ + b(c_N−r_N)."
scope = "Kernel-verified for the hypotheses and indices of forced_digit_sum. A digit interpretation uses integer radix b ≥ 2. Signed forcing is permitted by the real-valued interface."
lean = ["NormalityChecker.DiscoveryIntegration.forced_digit_sum"]
proof = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_ab_wrap_recurrence_sol.py"]
related = ["GF-300"]

[[result]]
id = "GF-350"
title = "Constant-block escape and the Wiener–Fejér atom test"
topic = "discrepancy"
status = "paper"
statement = "In base 2, (Z) requires the upper frequencies of constant k-blocks to tend to zero as k grows. It is equivalent to zero mass at 0 for every empirical orbit limit measure and to vanishing normalized Fejér projection at 0 for each such measure. Doubling invariance groups the Fourier weights by odd part."
scope = "Paper proof. For upper constant-block frequency Zₖ < 1 the discrepancy bound is 1−min(1/4,(1−Zₖ)/(2(k−1))). For the two native logarithmic tails, or the stated dominated native pieces, (Z) would give o(N) wrap duration for each sign. For ln 2 it would identify the corresponding lower and upper digit and rational-head means. Establishing (Z) and balance for ln 2 remains Open. The test uses the stated order of limits."
proof = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
computation = ["scripts/phase45_abc_alternative_sonnet.py"]
related = ["GF-322","GF-347"]

[[result]]
id = "GF-351"
title = "Odd-denominator Taylor recurrence and guarded digit words"
topic = "classical"
status = "lean+paper"
statement = "The positive cutoff j−⌊log₂ j⌋ visits every positive integer once or twice, repeating precisely at 2ᵏ−k for k > 0. Odd-lcm numerator states update by doubling and adding the entering atom on the enlarged denominator. Outward floors give word and weighted-count guards, including order-three tail-moment enclosures and integer-seam crossings. Prime-power poles follow the exact reduced residue sum described in Theorem 5.5 of W1-AB."
scope = "Lean-supported paper proof. Lean verifies the cutoff schedule, abstract residue update and interval and weight-sum rules. The deduction identifies the native Taylor state and proves the moment bounds and interior-boundary sparsity. The four-radix comparisons use their own prime-to-radix clearance."
lean = ["NormalityChecker.DiscoveryIntegration.odd_cutoff_step","NormalityChecker.DiscoveryIntegration.odd_cutoff_surjective_positive","NormalityChecker.DiscoveryIntegration.odd_cutoff_repeated_iff","NormalityChecker.DiscoveryIntegration.odd_cutoff_fibre_at_most_two","NormalityChecker.DiscoveryIntegration.odd_residue_update","NormalityChecker.DiscoveryIntegration.guarded_word_interval","NormalityChecker.DiscoveryIntegration.guarded_word_weight_sum"]
proof = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/w2-s-search-adapters-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_ab_wrap_recurrence_sol.py"]
related = ["GF-319","GF-322"]

[[result]]
id = "GF-352"
title = "Protected odd residues permit every short cylinder"
topic = "counterexamples"
status = "paper"
statement = "For the binary Taylor odd-state update at large cutoff m, all primes remaining protected through H = ⌊m/3⌋ shifts can retain their prescribed residues while the starting state realizes any binary word of length H. The generic Lean residue exclusion is an auxiliary identity; the same-state realization is written only."
scope = "Paper proof. It uses the complementary odd-lcm grid of size greater than 2ᴴ and retains the same inhomogeneous recurrence and tail corrections. The translated states vary the numerator away from the protected factors."
proof = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_ab_wrap_recurrence_sol.py"]
related = ["GF-303","GF-318","GF-351"]

[[result]]
id = "GF-353"
title = "Finite and countable collective carry transfer"
topic = "certificates"
status = "lean+paper"
statement = "Collective floor carries transfer digits and digit mass on shifted windows. For absolutely summable signed components the sum of their signed fractional lifts is absolutely convergent at every fixed shift. If the scaled truncation error has size at most δ except on a fraction f of a window, the discrepancy error is at most 2δ+f and the mean phase error after signed seam correction is at most δ+f."
scope = "Lean-supported paper proof. The kernel proves the finite and countable carry identities, including the binary balance interface. The deduction supplies word transfers and uniform-window truncation budgets. For arbitrary positive normal heads, absolute convergence alone still permits a terminating total."
lean = ["NormalityChecker.DiscoveryIntegration.collective_threshold","NormalityChecker.DiscoveryIntegration.collective_digit_transfer","NormalityChecker.DiscoveryIntegration.finite_collective_carry","NormalityChecker.DiscoveryIntegration.countable_collective_carry","NormalityChecker.DiscoveryIntegration.binary_collective_balance_iff"]
proof = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_c_collective_carry_sol.py"]
related = ["GF-307"]

[[result]]
id = "GF-354"
title = "Weighted finite-ray reset classification"
topic = "resonance"
status = "paper"
statement = "For a normalized weighted packet on axis h and each prime r dividing h, r-integrality of a completed diagonal k is tested by the r-adic cyclotomic sum of weighted reciprocal coefficients. With r-integral weights the cutoff is valuation at least k vᵣ(h). Arbitrary rational weights require the stated finite startup tests in addition to the vanishing sums. Positive conserving packets cover all binary prime rays q ≥ 5 and all sufficiently large ternary prime rays in the specified spreads."
scope = "Paper proof. The axis h is coprime to b, has odd prime factors and each local order dᵣ divides h−1. Includes composite-axis and ternary axis-seven tests, and weighted tag conservation. The Lean finite accounting lemma is an auxiliary conservation identity. It carries no claim about the r-adic reduction."
proof = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md"]
computation = ["scripts/phase45_c_collective_carry_sol.py"]
related = ["GF-308"]

[[result]]
id = "GF-355"
title = "Large-prime interference and rough-seed window budgets"
topic = "resonance"
status = "paper"
statement = "For normalized spread ratio below the axis prime, q-integral weights and q > p^(d+1)−1, exact reset imposes the local q-residue cancellation at a prime seed q of offset d. Bounded denominator and weight catalogues give exact local constraints, with sharp zero-offset coverage ceilings 1/2 on the binary 3-axis, 1/3 on the ternary 5-axis and 1/5 on the ternary 7-axis. Rough-seed families admit explicit arrival, clearance and tail-window bounds, including the binary residual arrival profile."
scope = "Paper proof. A bound on arrival or scaled-tail size leaves rational head height and the signed integer-seam term as separate arithmetic obligations. The positive packets in GF-354 use weights whose denominators can contain q."
proof = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_c_collective_carry_sol.py"]
related = ["GF-308","GF-354"]

[[result]]
id = "GF-356"
title = "Exact ternary zero-wrap reflection for a Stoneham core"
topic = "stoneham"
status = "paper"
statement = "The ternary native ray U₁ = 2/3 + 2α(3,5) has an exact rational reflection pairing and zero wrap at every positive shift. Its accumulated digit mass is N+O(1) along the complete-gap endpoints 5ʲ−1. Inherited Stoneham and affine results give full normality in radix 3."
scope = "Paper proof. The exact reflection and vanishing wrap concern the isolated ray. Other native rays in the full logarithm carry their own collective seam obligations."
proof = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
inputs = ["Stoneham normality and rational-affine invariance"]
computation = ["scripts/phase45_abc_alternative_sonnet.py"]
related = ["GF-306","GF-353"]

[[result]]
id = "GF-357"
title = "Minimal endpoint obligations for extending a digit law"
topic = "discrepancy"
status = "lean+paper"
statement = "Given order k, testing (b−1)² endpoint cells for each middle word of length k−1 is sufficient and linearly minimal for order k+1. In binary the tests may instead be the Walsh masks containing both endpoints. The written proof includes explicit boundary errors and finite-law realizations."
scope = "Lean-supported paper proof. R9 M1. Kernel-verified ingredients are abstract zero-margin completion, limit and Walsh equivalence for supplied arrays. The deduction instantiates them on empirical word-frequency defects, proves the linear minimality claim and uses the paper radix b where the Lean alphabet is Fin (b+1)."
lean = ["NormalityChecker.DiscoveryIntegration.endpoint_order_extension","NormalityChecker.DiscoveryIntegration.walsh_order_extension","NormalityChecker.DiscoveryIntegration.endpoint_order_extension_limit"]
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-312","GF-313","GF-314"]

[[result]]
id = "GF-358"
title = "Irrational binary order lift by multiplication by five"
topic = "discrepancy"
status = "lean"
statement = "There is an irrational real X of exact binary normality order two such that 5X has exact order three. The rational templates have numerators 1499 and 7495 over 2¹⁶−1, and the perturbation lies in the radix zero-orbit subgroup."
scope = "Kernel-verified for the actual real greedy word frequencies. The source fails order three and the image fails order four."
lean = ["NormalityChecker.DiscoveryIntegration.binary_multiplier_five_witness"]
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-316","GF-357"]

[[result]]
id = "GF-359"
title = "Sparse periodic templates give nonlinear exact-order lifts"
topic = "discrepancy"
status = "paper"
statement = "Cyclic source and target templates of exact orders k and k+1 lift through sparse radix perturbations. Given suitable rational-affine template data, integer polynomials of every degree d ≥ 2 give irrational witnesses. Rational polynomial maps with suitable template constants cover every radix and source order."
scope = "Paper proof. Uses the coefficientwise no-carry or zero-density carry guards in W1-DE. Includes the obstruction that an integer translation or multiplication by a radix power preserves order."
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-317","GF-358"]

[[result]]
id = "GF-360"
title = "Narrow binary enclosures lose at most one transition"
topic = "certificates"
status = "lean"
statement = "A closed enclosure of width less than 2^(−a−N−1) for x leaves at most one ambiguous binary transition among shifts a through a+N−1. The true count differs from the outward-floor certified count by at most one."
scope = "Kernel-verified for the enclosure, grid-index parity and counting statements. The sharpness example and the classical schedules in W1-DE are written deductions."
lean = ["NormalityChecker.DiscoveryIntegration.narrow_enclosure_transition_count","NormalityChecker.DiscoveryIntegration.narrow_enclosure_unique_transition","NormalityChecker.DiscoveryIntegration.binary_transition_iff_odd_index"]
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-322","GF-351"]

[[result]]
id = "GF-361"
title = "Joint Machin and BBP certificate for 23 binary places of π"
topic = "classical"
status = "computation"
statement = "At four terms in both constructions, the intersection of the outward Machin and BBP rational boxes certifies 23 binary fractional places of π. Each individual box fails to certify 19 places at that truncation."
scope = "Finite certificate for the indicated enclosures and depths, using the signed Machin and positive BBP tails. The eventual containment result is a separate written argument."
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
inputs = ["Machin's formula and the Bailey–Borwein–Plouffe formula for π"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-130","GF-360"]

[[result]]
id = "GF-362"
title = "Protected approximation windows and rational mean transfer"
topic = "classical"
status = "paper"
statement = "Reduced rational sections give guarded digit windows after radix clearing, with zero and reflection exclusions under explicit rational-grid hypotheses. Two exact boxes can be intersected before testing digits. For increasing, comparable prefix lengths and a vanishing scaled enclosure width, a positive lower rational mean distance to integers is equivalent to strict binary upper discrepancy."
scope = "Paper proof. Includes the Padé and Euler continued-fraction center identity, the Machin–BBP containment schedule and the protected classical examples. Guarded local windows alone permit O(1) transitions over length proportional to the odd period."
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-318","GF-320","GF-322","GF-360","GF-361"]

[[result]]
id = "GF-363"
title = "Exact ternary carry formula for the binary Stoneham number"
topic = "stoneham"
status = "lean"
statement = "At k ≥ 1 the reduced numerator of the kth α(2,3) prefix is 1 modulo 8 and modulo 3. For n ≥ k the radix-3 phase splits into the residue of the shifted numerator over 2^(3ᵏ) and the positively scaled tail, with the exact ternary word carry given by a floor difference."
scope = "Kernel-verified for the specialized actual Stoneham split and the general prefix, clearance and floor interfaces. The formula supplies a tail input for finite certificates."
lean = ["NormalityChecker.DiscoveryIntegration.stoneham_23_actual_ternary_split","NormalityChecker.DiscoveryIntegration.stoneham_23_prefix_numerator","NormalityChecker.DiscoveryIntegration.stoneham_23_ternary_split","NormalityChecker.DiscoveryIntegration.reciprocal_prefix_step","NormalityChecker.DiscoveryIntegration.stoneham_den_step","NormalityChecker.DiscoveryIntegration.cross_radix_clearance","NormalityChecker.DiscoveryIntegration.cross_radix_word_carry"]
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]
related = ["ST-10","GF-351"]

[[result]]
id = "GF-364"
title = "Density-one ternary Stoneham reproduction and a two-pair test"
topic = "stoneham"
status = "paper"
statement = "Stitch the ternary digits of the kth rational α(2,3) section on positions ⌊log₃ dₖ⌋+1 through ⌊log₃ dₖ₊₁⌋. The stitched sequence differs in o(N) digits through N and has the same fixed-word frequency behavior. Strict upper discrepancy holds exactly when the lower frequencies of pairs outside {00,22} and outside {11} are both positive, with D⁺ at most one minus the minimum of 1/30 and these two lower frequencies."
scope = "Paper proof. The pure-power separation of ST-10 uses the Subspace Theorem. Positivity of both lower frequencies for the actual ternary expansion remains Open."
proof = ["notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]
inputs = ["Schmidt–Schlickewei Subspace Theorem via ST-10"]
computation = ["scripts/phase45_w3_escalation_sol.py"]
related = ["ST-10","GF-363"]

[[result]]
id = "GF-365"
title = "Power-saving discrepancy in cross-radix Stoneham windows"
topic = "stoneham"
status = "paper"
statement = "For X = Σₖ≥1 1/(cᵏ b^(s gᵏ)), let λ = s maxₚ vₚ(b)/vₚ(B) over p dividing b, θ = s log_B b, and u be the part of c supported outside B. For coprime b and c, b,c,g ≥ 2, s ≥ 1 and every prime of b dividing B, 1 < u < g² and λ < gθ give D_N ≤ 1−ρ+O(N^(−η)(1+log N)²), where ρ = (gθ−λ)/((g−1)λ) and η = min(log_g u, 1−log_g u/2). For α(3,5) at B = 6, D⁺ ≤ (5/4)log₆2 < 1/2. For α(2,3) at B = 5·2ᵖ, p ≥ 2, D⁺ ≤ (3/2)log_B 5 < 1. Both have η = 1/2. Each radix-B word of length L has lower frequency at least ρ/Bᴸ and upper frequency at least (λρ/θ)/Bᴸ."
scope = "Paper proof. The kernel geometric tail bound and GF-363 give auxiliary floor and clearance tools. The paper's incomplete-cycle estimate is the core of the power saving. The listed radices lack the parameter divisibility required in Bailey–Borwein Theorem 2."
proof = ["notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_w3_escalation_sol.py"]
related = ["GF-363","ST-08","ST-11"]

[[result]]
id = "GF-366"
title = "One-sided factorial carry corridor for Erdős problem 68"
topic = "classical"
status = "lean+paper"
statement = "For q_N = N!, S_N = Σ₂≤n≤N 1/(n!−1), a_N = {q_N S_N}, scaled shifted tail T_N and scaled unshifted tail E_N, one has 0 < E_N < T_N < 1 and T_N−E_N ≤ 2/(q_N((N+1)²−1)). Rationality is equivalent to eventual a_N+T_N = 1 and to eventual membership in the one-sided corridor 0 < 1−a_N−E_N ≤ 2/(q_N((N+1)²−1)). The same corridor on a schedule with limiting upper consecutive ratio below two suffices."
scope = "Lean-supported paper proof. Lean checks the tail budget, mixed-radix digit carry and finite corridor ingredients. The deduction supplies the factorial lattice and eventual and sparse propagation arguments. Cook's eventual successor criterion overlaps. The fixed all-minus-one sum remains Open."
lean = ["NormalityChecker.DiscoveryIntegration.factorial_tail_budget","NormalityChecker.DiscoveryIntegration.factorial_reciprocal_correction","NormalityChecker.DiscoveryIntegration.mixed_radix_carry","NormalityChecker.DiscoveryIntegration.factorial_head_step","NormalityChecker.DiscoveryIntegration.factorial_digit_carry","NormalityChecker.DiscoveryIntegration.factorial_carry_corridor"]
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]
related = ["GF-247"]

[[result]]
id = "GF-367"
title = "Adjustable factorial lookahead characterizes rationality"
topic = "classical"
status = "paper"
statement = "For |bₙ| ≤ C, form S_H = Σ₂≤n≤H 1/(n!+bₙ), Y_H = S_H+Σ_H<n≤3H 1/n!, R_H = (2C+1)/((H!)²((H+1)²−1)), and Z_N = ⌊N! S_N⌋+1. For any κ ≥ 1 on an increasing schedule with limsup Nᵢ₊₁/Nᵢ < 2κ, rationality is equivalent to eventual |Y_H−Z_N/N!| ≤ R_H at H = ⌈κN⌉. An arbitrary schedule works with Hᵢ ≥ Nᵢ and 4 Nᵢ₊₁! R_Hᵢ < 1."
scope = "Paper proof. Admissible initial denominators are nonzero, and the tests use N > 2 and N! ≥ 2C. Consecutive successful tests identify the same lattice point when 2 M! (R_H+R_J) < 1. No infinite failure schedule is supplied for the literal problem 68."
proof = ["notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]
computation = ["scripts/phase45_w3_escalation_sol.py"]
related = ["GF-366"]

[[result]]
id = "GF-368"
title = "Full-support factorial sums with computable independent signs"
topic = "classical"
status = "paper"
statement = "There are computable, algebraically independent sums Σₙ≥2 1/(n!+bᵢ,ₙ), with each bᵢ,ₙ in {−1,1}, equal to −1 away from nⱼ = 2^(2^(j−1)) and any prescribed finite prefixes for finitely many rows. Distinct constructed values have Liouville differences and the transcendental examples are dense in the sign-family value set."
scope = "Paper proof. The same avoidance construction with shifts from {0,−1} gives a transcendental sum with perturbed indices of lower density zero and upper density one and factorial digit 1 of upper frequency one. Earlier W1-FG gives an effective everywhere-shifted example and irrationality by absorbing cuts. The universal factorial perturbation question remains Open."
proof = ["notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]
computation = ["scripts/phase45_w3_escalation_sol.py","scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-367","GF-369"]

[[result]]
id = "GF-369"
title = "Signed factorial perturbation decoding and separation"
topic = "classical"
status = "paper"
statement = "For bounded integer shifts, rounding −(n!)² times the signed reciprocal-correction tail determines the next shift once n is sufficiently large. First disagreement gives separation at least 2/(9(n!)²) for large n. The value set at each fixed bound has Hausdorff dimension zero. Infinite disagreements on the specified sparse schedules give Liouville differences."
scope = "Paper proof. Valid shifts have nonzero denominators. Separation is eventual for a fixed initial prefix. The conclusion leaves the existence of even one rational admissible factorial perturbation Open."
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]
related = ["GF-247","GF-368"]

[[result]]
id = "GF-370"
title = "Ternary lifting and lag constraints for powers of two"
topic = "classical"
status = "lean+paper"
statement = "For every k ≥ 0, among n, n+2·3ᵏ and n+4·3ᵏ one power of two has digit 2 at ternary place k+1, counting the units place as zero. If 2ⁿ uses only 0 and 1, then 2^(n+2) does so exactly when the ternary word of 2ⁿ has no adjacent ones."
scope = "Lean-supported paper proof. Lean verifies the multiplier congruence, the three candidate digits and the unconditional lag exclusion. The deduction supplies the whole-word lag-two criterion. The global finiteness question remains Open."
lean = ["NormalityChecker.DiscoveryIntegration.erdos406_ternary_lag","NormalityChecker.DiscoveryIntegration.ternary_lift_multiplier","NormalityChecker.DiscoveryIntegration.ternary_lift_digit","NormalityChecker.DiscoveryIntegration.ternary_three_lifts_excluded"]
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]

[[result]]
id = "GF-371"
title = "Exhaustive ternary exclusion through exponent one hundred thousand"
topic = "certificates"
status = "computation"
statement = "For 0 ≤ n ≤ 100000, exactly n in {0,2,8} have no digit 2 in the ternary expansion of 2ⁿ. Depth eleven leaves 1024 residue classes modulo 118098 before full-integer testing."
scope = "Finite certificate. An unsieved check through 4096 calibrates the lifting enumeration. The Lean finite-filter implication is an auxiliary lemma. The enumeration and its endpoints are supplied by the Python replay."
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r9-review-lean-sonnet.md"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]
related = ["GF-370"]

[[result]]
id = "GF-372"
title = "Elementary colored partition banks and positive dyadic deadlines"
topic = "resonance"
status = "paper"
statement = "For the original positive atoms 1/(n2ⁿ), jointly quantized colored subset-sum banks reduce the maximum helper cofactor to O((log p)⁶ log log p). There is one partition of all native atoms into finite dyadic groups whose groups meeting the first N close by O(N(log N)⁶(log log N)⁴)."
scope = "Paper proof. Colored scheduling and exceptional banks cover all native atoms exactly once. Uniform separate-label banks still need ⌈log₂ p⌉ distinct multiples of p for full residue coverage."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-323","GF-324"]

[[result]]
id = "GF-373"
title = "Factorial Lambert periods have computable word frequencies"
topic = "discrepancy"
status = "paper"
statement = "For b ≥ 2 the factorial-period Lambert sum Σₙ≥3 1/(b^(n!)−1) is Liouville transcendental and has computable limiting frequencies for all fixed words. Integer prefix blocks evolve by repeated copies of the preceding block with one terminal digit update and a computable error. In binary the ones frequency is strictly between 173/1000 and 175/1000."
scope = "Paper proof. This factorial-period Lambert sum and the reciprocal factorial denominators of Erdős problems 68 and 264 are separate series."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-342","GF-385"]

[[result]]
id = "GF-374"
title = "A fixed-pole and lattice-truncation obstruction for problem 68"
topic = "counterexamples"
status = "paper"
statement = "For n!−1, a prime p has active terms only at n < p. At p = 5 only n = 3 contributes, so the native positive atoms cannot be partitioned into finite dyadic packets. In the positive geometric expansion of the same reciprocals, even retaining every term whose denominator divides N! leaves a tail that diverges in factorial lattice units."
scope = "Paper proof. Wilson's theorem supplies activation at n = p−2 for p ≥ 5. The lattice obstruction persists after deletion of any fixed number of initial rows. Recombined tails and irrationality via other mechanisms remain open."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py","scripts/phase45_o1_open_problems_sol.py"]
related = ["GF-366","GF-372"]

[[result]]
id = "GF-375"
title = "Ordered flux in completed binary Lambert carries"
topic = "counterexamples"
status = "paper"
statement = "Exact weighted boundary flux gives the true floor carries for the stated ordinary and squarefree Lambert sources. For each finite short-window width W there are positive bounded-displacement periodic constructions with matching flux, raw and displacement window laws and all unweighted block-sum laws, but carry means 7/8 and 1/8."
scope = "Paper proof. The witness separates a signed carry decision from the specified profile and transport data. The actual critical squarefree one-frequency remains Open."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-328","GF-326"]

[[result]]
id = "GF-376"
title = "Sharper strict upper discrepancy for ordinary E(4)"
topic = "discrepancy"
status = "paper"
statement = "In binary the ordinary Lambert value E(4) has D⁺ ≤ 40323763451149019791161558151/46137344000000000000000000000 ≤ 0.8739940350954971. Its lower and upper asymptotic one-frequencies lie between 0.023688991226154 and 0.669557212045131."
scope = "Paper proof. The finite rational arc sweep uses inherited raw occupancy, mean, and immediate and strict carry credits. Holding the arc tests fixed, the strict credit improves the gap by exactly 4Δ/11, approximately 7.1·10⁻¹⁴."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-328"]

[[result]]
id = "GF-377"
title = "Signed scalar recoding and phase-blind spectral obstruction"
topic = "counterexamples"
status = "paper"
statement = "The mean of the binary phase gives digit balance by telescoping, and the sawtooth Fejér projection gives the same test for stationary cluster laws without an atom at zero. Reflected periodic orbits of 1/7 and 6/7 agree in every Fourier modulus and real part, yet their one-means are 1/3 and 2/3. The seven-unit negative octal packet has the stated binary popcount and source-density budget. At stretch k and length parameter at least L the source-disjoint full-packet binary credit is at most 1/(4k(L+4)) per column."
scope = "Paper proof. The Fourier obstruction applies to phase-blind observables. The signed recoding bounds keep the actual phase mean and distinguish a binary source-budget estimate from an asymptotic digit law."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-329","GF-330"]

[[result]]
id = "GF-378"
title = "Identical local transport data at collision rates zero and one"
topic = "counterexamples"
status = "paper"
statement = "For each W ≥ 1, two stationary binary transport laws have the same transport, flux and raw joint laws on any set of at most W columns and the same unweighted sum law at every width. Their packed raw collision-entropy rates are zero and one."
scope = "Paper proof. The positive displacement cap is one. The two laws separate finite-dimensional data from unbounded-width packed collision behavior."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-331"]

[[result]]
id = "GF-379"
title = "Polynomial-phase orders in quadratic and ternary cubic cases"
topic = "discrepancy"
status = "lean+paper"
statement = "For a binary phase quadratic with irrational leading coefficient α and τ = {4α}, the exact order is four at τ = 1/√12 and 1−1/√12, and three otherwise. Ternary cubics with irrational leading coefficient have exact order four. Rational higher coefficients can be handled by a finite progression mixture over the highest irrational degree. Interleaved rationally independent rotations also realize every fixed exact order."
scope = "Lean-supported paper proof. R9 M2. Lean proves algebraic visibility, closed polynomial identities and nonvanishing. Identification of those expressions with cylinder volumes and the digit-law and exact-order deductions are Paper proof. The binary phase parameter is restricted to [0,1). The ternary cubic conclusion has predecessor GF-341."
lean = ["NormalityChecker.DiscoveryIntegration.quadratic_phase_difference","NormalityChecker.DiscoveryIntegration.cubic_phase_difference","NormalityChecker.DiscoveryIntegration.quadratic_relation_visible_iff","NormalityChecker.DiscoveryIntegration.cubic_relation_visible_iff","NormalityChecker.DiscoveryIntegration.ternary_cubic_visible_relation","NormalityChecker.DiscoveryIntegration.binary_quadratic_exceptional_phases","NormalityChecker.DiscoveryIntegration.binary_quadratic_five_obstruction","NormalityChecker.DiscoveryIntegration.ternary_cubic_chamber_obstruction"]
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/w1-p-manuscripts-priority-sonnet.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r6-review-p-manuscripts-sol.md","notes/phase45/r9-review-lean-sonnet.md","papers/candidate-m-polynomial-phase-v1/paper.tex","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-341"]

[[result]]
id = "GF-380"
title = "Exact prime-radix orders for an infinite polynomial degree family"
topic = "discrepancy"
status = "paper"
statement = "For odd prime p and s ≥ 1 with s+1 dividing p−1, a degree d = ps phase with irrational leading coefficient has exact radix-p order d+(d+1)/(s+1)−1. In particular degree p has exact order (3p−1)/2."
scope = "Paper proof. The first visible primitive relation and preceding invisibility prove both sides. The case p = 3 and s = 1 recovers ternary cubic order four. The general family is separate from the finite algebraic Lean interfaces."
proof = ["notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]
computation = ["scripts/phase45_w3_escalation_sol.py"]
related = ["GF-341","GF-379"]

[[result]]
id = "GF-381"
title = "Rational discrepancy for oriented mixed-clock laws"
topic = "discrepancy"
status = "paper"
statement = "For the mixed-clock laws with rational site masses, even when the zero-site split is algebraic and irrational, the full discrepancy limit is the rational spread of the one-sided CDF grid deviations. Shifting the signed deviations by the split changes neither their spread nor the limit."
scope = "Paper proof. The conclusion concerns the GF-289 and GF-332 site model. The one-sided bounds account for exact atom positions and the two boundary orientations."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-289","GF-332"]

[[result]]
id = "GF-382"
title = "Theta order-one exclusion for a family of stable cores"
topic = "classical"
status = "paper"
statement = "For the fixed undilated θ series φ(−1/2), every denominator whose GF-333 stable core is that of 5m for m dividing 2³⁵−1 gives exact binary order one. Adjoining arbitrary powers of two preserves the result. A repetition valuation test also excludes order three when the count is forced to have valuation above the uniform target."
scope = "Paper proof. Fourteen non-peeling core tables supply finite exact inputs, with 01 excess from −262 through −10. The GF-333 tiling theorem extends the exclusion beyond those tables."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-333","GF-345"]

[[result]]
id = "GF-383"
title = "Euler cube quotient orders and an Euler-square discrepancy rate"
topic = "discrepancy"
status = "paper"
statement = "For the binary denominator-three Euler cube with a nonzero integer polynomial differential operator P of positive leading coefficient, the two-word law is (1/2,0,0,1/2) when 3 divides P(0), and (1/6,5/12,5/12,0) otherwise. For the actual binary Euler square, 1−D_N = O(log log N/(log N)^(3/4))."
scope = "Paper proof. Includes the characteristic-p power identity for coefficient-reduced Euler products, which is distinct from completed actual digits. First-order balance of the actual Euler square remains Open."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-334"]

[[result]]
id = "GF-384"
title = "Greedy Lambert reflection and kernel-verified simple nonnormality"
topic = "discrepancy"
status = "lean"
statement = "For strictly increasing a with a₀ ≥ 2 and aⱼ dividing aⱼ₊₁, the real Lambert sum Σⱼ≥0 1/(b^aⱼ−1) has the kernel greedy-prefix, zero-carry reflection and digit-recursion identities in radix b ≥ 2. The sum fails simple normality if b ≥ 3 or a₀ ≥ 3."
scope = "Kernel-verified. The source is indexed from zero. The binary a₀ = 2 case is covered by the separate Candidate L v2 written deduction in GF-385."
lean = ["NormalityChecker.DiscoveryIntegration.lambert_chain_simply_nonnormal_of_radix_or_initial_period","NormalityChecker.DiscoveryIntegration.lambert_chain_greedy_prefix","NormalityChecker.DiscoveryIntegration.lambert_chain_zero_carry_reflection","NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion","NormalityChecker.DiscoveryIntegration.lambert_chain_low_counter"]
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/w1-p-manuscripts-priority-sonnet.md","notes/phase45/r6-review-p-manuscripts-sol.md","notes/phase45/r9-review-lean-sonnet.md","papers/candidate-l-divisibility-chain-v2/paper.tex","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-342"]

[[result]]
id = "GF-385"
title = "Strict-chain Lambert word laws and simple nonnormality in every radix"
topic = "discrepancy"
status = "lean+paper"
statement = "For b ≥ 2 and every strict divisibility chain beginning at a₁ ≥ 2, the reciprocal Lambert sum has exact computable word frequencies and fails simple normality in the defining radix. The ordinary reciprocal chain limit is atomless, has convergent positive extreme discrepancy strictly below one, and has exact arbitrary-prefix counts and O_L(log N) word-count error. The orbit-law and discrepancy convergence also extend to the stated nonconstant integral polynomial weights on the ruler function."
scope = "Lean-supported paper proof. The deduction uses GF-384 finite reflection and digit identities, including a written binary a₁ = 2 bias proof. The reflected geometric case overlaps Sude's 2026 release, whose external Lean package was not replayed here. Use GF-387 for the finite numerical enclosure."
lean = ["NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion"]
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/w1-p-manuscripts-priority-sonnet.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r6-review-p-manuscripts-sol.md","notes/phase45/r9-review-lean-sonnet.md","papers/candidate-l-divisibility-chain-v2/paper.tex","NormalityChecker/DiscoveryIntegration.lean"]
inputs = ["Golomb (1963) for the Fermat–Lambert transform"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-342","GF-384","GF-387"]

[[result]]
id = "GF-386"
title = "Collapsed Stern and Gould clocks and aligned Kempner limit segments"
topic = "discrepancy"
status = "paper"
statement = "In the specified base-four modulus-five clock with parity weights, Stern and Gould have limiting discrepancies 7/30 and 1/2. For geometric Kempner clocks in aligned power radices the exact cluster measures are the line segments between consecutive vectors on the eventual finite state cycle."
scope = "Paper proof. The finite orbit is computed with the stated denominator coprimality and positive zero orientation. The two examples only constrain their specified weights and radix."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-336","GF-337"]

[[result]]
id = "GF-387"
title = "Outward 27-digit reciprocal Fermat discrepancy replay"
topic = "certificates"
status = "computation"
statement = "The common limit D⁻ = D⁺ for the binary reciprocal Fermat constant lies in [0.211806683357029269532497753, 0.211806683357029269532497755]. Exact arithmetic evaluates the residue and prefix enclosure for the corresponding reflected chain."
scope = "Finite certificate for the enclosure. Convergence and reflection follow from the written deduction in GF-385 and the prior GF-298 and GF-343 results. This is an independent replay of the existing enclosure, with exact extremizers still Open."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/w1-p-manuscripts-priority-sonnet.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r6-review-p-manuscripts-sol.md","papers/candidate-l-divisibility-chain-v2/paper.tex"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-298","GF-343","GF-385"]

[[result]]
id = "GF-388"
title = "Three infinite families of dyadic Stoneham retention degrees"
topic = "stoneham"
status = "paper"
statement = "For every odd radix b ≥ 3, every r ≥ 0 and p in {1103,2089,178481}, rational polynomials of degree 3pʳ evaluated at α(b,2) are normal in radix b. For G = ⟨2⟩ in the units modulo p, the two structural tests are nonvanishing of −8+48(1−C) and 32−24B+48B²(1−C) modulo p for B in G and C in G ∪ {0}."
scope = "Paper proof. The new cycle congruence and uniform valuation loss are written, with finite subgroup orders 29, 29 and 23. The inherited kernel transfer is NormalityChecker.StonehamPolynomial.rational_sum_normal_of_retention. All-degree retention remains Open."
proof = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","NormalityChecker/StonehamPolynomialRetention.lean"]
computation = ["scripts/phase45_hj_phases_chains_sol.py"]
related = ["GF-338"]

[[result]]
id = "GF-389"
title = "Finite-cycle rational Markov discrepancy and exact-order disjunctivity"
topic = "discrepancy"
status = "lean+paper"
statement = "For a stationary rational finite-state radix-b Markov law, assume each positive cycle has product of edge multipliers b·p at least one and contains an edge of probability p < 1. A finite Bellman certificate then gives rational limiting extreme discrepancy and rational extremizing endpoints. In every radix b ≥ 2 and at each k ≥ 2 there is a computable disjunctive real of exact order k with discrepancy b^(−k)(1−2/b²+(b−1+r)/b), where r = 1/(2^(k+1)−1) if b = 2 and r = (b−1)/(bᵏ−1) otherwise. In particular order two gives 15/56 in binary and 55/324 in ternary."
scope = "Lean-supported paper proof. The deduction reduces the Markov CDF optimization to finitely many slopes and supplies the explicit realizations. The kernel proves Bellman uniqueness and rationality interfaces for the finite system."
lean = ["NormalityChecker.DiscoveryIntegration.finite_markov_policy_rational","NormalityChecker.DiscoveryIntegration.finite_markov_optimum_unique","NormalityChecker.DiscoveryIntegration.rational_cycle_value","NormalityChecker.DiscoveryIntegration.rational_discrepancy_from_extrema"]
proof = ["notes/phase45/w1-wildcard-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r9-review-lean-sonnet.md","NormalityChecker/DiscoveryIntegration.lean"]
computation = ["scripts/phase45_wildcard_sol.py"]

[[result]]
id = "GF-390"
title = "Irrational Bernoulli discrepancy maximizers and effective enclosures"
topic = "discrepancy"
status = "paper"
statement = "For rational binary Bernoulli zero-weight 1/2 < p < 1, the unique maximizer of F(x)−x is irrational. It is generated by the slope threshold 4p(1−p). After m maximizing digits, the limiting discrepancy has a rational enclosure of width at most 2⁻ᵐ. Every attaining interval uses an irrational endpoint."
scope = "Paper proof. The rational-grid replay checks selected Bernoulli weights. The theorem concerns exact attainment and still gives effective approximation."
proof = ["notes/phase45/w1-wildcard-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_wildcard_sol.py"]
related = ["GF-389"]

[[result]]
id = "GF-391"
title = "Borel completeness of binary discrepancy classes"
topic = "discrepancy"
status = "paper"
statement = "On binary digit space {D⁺ < 1} and {D⁻ > 0} are Σ⁰₂-complete, and K₂ = {D_N → 1} is Π⁰₃-complete under continuous reductions. Computable reductions admit non-eventually-constant outputs. Every strict threshold {D⁺ < c} for 0 < c ≤ 1 is Σ⁰₂-hard."
scope = "Paper proof. Kechris supplies the complete source sets. The K₂ level also follows from the Ki–Linton density-zero theorem and the binary transition criterion. The explicit reduction gives quantitative deficits."
proof = ["notes/phase45/w1-wildcard-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
inputs = ["Kechris, Classical Descriptive Set Theory, Section 23.A (1995)","Ki–Linton, Normal numbers and subsets of N with given densities (1994)"]
computation = ["scripts/phase45_wildcard_sonnet.py"]
related = ["GF-322"]

[[result]]
id = "GF-392"
title = "Effective limits of discrepancy on valid digit-program indices"
topic = "counterexamples"
status = "paper"
statement = "On the promise of total binary-output programs, the strict-gap predicates are Σ⁰₂-complete and K₂ is Π⁰₃-complete, with no Σ⁰₃ separator for K₂. No uniform limit computation of D⁺ works on values {2/3,1}, and none of D⁻ works on {0,2/3}."
scope = "Paper proof. Totality is a promise. The ordinary strict-gap index sets are Π⁰₂-hard, and the ordinary K₂ index set is Π⁰₃-complete. This concerns uniform procedures across valid programs."
proof = ["notes/phase45/w1-wildcard-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
inputs = ["Shoenfield limit lemma"]
computation = ["scripts/phase45_wildcard_sonnet.py"]
related = ["GF-391"]

[[result]]
id = "GF-393"
title = "Replayable arithmetic discovery interfaces and bounded adapters"
topic = "certificates"
status = "computation"
statement = "The shared skill, catalogue and API, Explorer, bounded proof-driven adapters and read-only agent workflow were exercised by the documented finite fixtures. Replay binds checker and input provenance, with unavailable or unevaluated states represented explicitly."
scope = "Finite certificate for the recorded replay, regression and UI checks. The Explorer, public Open Problems page and private engine serve different data scopes. Remaining browser performance and screen-reader checks are recorded in the implementation note."
proof = ["notes/phase45/w1-t-engine-skill-api-sol.md","notes/phase45/w1-u-explorer-design-sonnet.md","notes/phase45/w2-u-explorer-impl-sol.md","notes/phase45/w2-s-search-adapters-sol.md","notes/phase45/w2-t6-agent-workflow-demo-sonnet.md","notes/phase45/w1-o2-op-registry-site-sonnet.md","notes/phase45/r3-review-t-skill-api-sonnet.md","notes/phase45/r4-review-o2-site-sol.md","notes/phase45/r7-review-us-sonnet.md"]
computation = ["scripts/test_arithmetic_phase45_adapters.py","scripts/phase45_t6_workflow_demo_sonnet.py"]
related = ["GF-344","GF-346"]

[[result]]
id = "GF-394"
title = "Production theta census at a fixed half-period cap"
topic = "certificates"
status = "computation"
statement = "The 2048 odd inputs from 1000001 through 1004095 were enumerated. At half-period cap 200000, 2046 recorded exact tables have order one via the cited transfer, and d = 1001155 and 1001755 were unevaluated in that production census."
scope = "Finite certificate for that production snapshot. GF-345 records a targeted higher-cap retry for precisely those two inputs. The census alone leaves both inputs unresolved, and the retry supplies no wider exhaustive bound."
proof = ["notes/phase45/w2-t6-agent-workflow-demo-sonnet.md","notes/phase45/r7-review-us-sonnet.md"]
computation = ["scripts/phase45_t6_workflow_demo_sonnet.py"]
related = ["GF-345","GF-382","GF-393"]

[[result]]
id = "GF-395"
title = "Walsh cancellation for Stoneham and stationary exact-order models"
topic = "stoneham"
status = "paper"
statement = "For the binary Stoneham α(2,3), each nonempty fixed width-w Walsh sum through N is O_w(N^(15/16)), with exact odd-mask cancellation on complete rational periods. Reflection, increment clocks and polynomial phases give explicit cancellations and remaining endpoint obstructions."
scope = "Paper proof. The width is fixed. Cancellation beyond the proven arithmetic hypotheses remains an open obligation."
proof = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_de_order_classical_sol.py"]
related = ["GF-313","GF-357","ST-08"]

[[result]]
id = "GF-396"
title = "Full-clearance Stoneham zero windows with discrepancy lower bounds"
topic = "stoneham"
status = "paper"
statement = "In the Stoneham-type setting of W1-O1, when every prime of bc divides B and λ < gθ, the lower and upper 0ᴸ frequencies are at least ρ and σ for every fixed L, where ρ = (gθ−λ)/((g−1)λ) and σ = (gθ−λ)/((g−1)θ). Hence D⁻ ≥ ρ, D⁺ ≥ σ and simple nonnormality follows if σ > 1/B."
scope = "Paper proof. For the coprime classical case the full-clearance catalogue is Bailey–Borwein Theorem 2 closed under positive radix powers. The generalized clocks can be nonclassical or noncoprime. Strict inequality λ > gθ removes the long fully cleared windows."
proof = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]
computation = ["scripts/phase45_o1_open_problems_sol.py"]
related = ["ST-08","GF-363","GF-365"]

[[result]]
id = "GF-397"
title = "Native logarithm rays and nonnormal fixed reset packets"
topic = "resonance"
status = "paper"
statement = "Primary-prime stripping gives exact common-cutoff native logarithm partitions in radices 2 and 3. Every single ray is normal in its defining radix. The ternary smooth remainder on the stated seeds has D⁺ ≤ 5/6. In contrast, each fixed-scale positive reset packet with the specified exact reset and whole-layer gap is nonnormal."
scope = "Paper proof. Includes the binary seven-ray example, three disjoint normal residual subseries and the exact Möbius change of Taylor coordinates. The full moving partition retains the signed carry and uniform-tail obligations."
proof = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
computation = ["scripts/phase45_c_collective_carry_sol.py"]
related = ["GF-306","GF-353","GF-354","GF-356"]

[[result]]
id = "GF-398"
title = "Absorbing cuts for positively perturbed factorial sums"
topic = "classical"
status = "paper"
statement = "If dₙ ≥ n!/2 and all d₂ through d_N divide N! at arbitrarily large N, then Σₙ≥2 1/dₙ is irrational. A computable factorial-minus-indicator example with perturbation set of upper natural density one meets this condition and has factorial-digit one frequency tending to one along selected prefixes."
scope = "Paper proof. The uniform every-index shift in Erdős problem 68 has no termwise absorbing cut at N ≥ 3. The transcendental variant with arbitrarily sparse and dense perturbed prefixes is in GF-368."
proof = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]
computation = ["scripts/phase45_fg_partitions_lambert_sol.py"]
related = ["GF-366","GF-368","GF-374"]

[[result]]
id = "GF-399"
title = "Common-bound Weyl differencing cannot improve its supplied saving"
topic = "counterexamples"
status = "paper"
statement = "For a doubling orbit and lag k, the correlation at frequency h is the shortened Weyl sum at h(2ᵏ−1), up to conjugation. The absolute-value van der Corput substitution of one shared bound ε yields a limiting squared bound ε+(1−ε)/H ≥ ε². The doubling relation itself admits the fixed orbit at zero."
scope = "Paper proof. The obstruction concerns that specific common-bound substitution and the use of doubling alone. Signed, unequal or independent arithmetic bounds have separate scope."
proof = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
computation = ["scripts/phase45_abc_alternative_sonnet.py"]
related = ["GF-350"]

[[result]]
id = "GF-400"
title = "Transfer mixing does not resolve a prescribed cylinder before its depth"
topic = "counterexamples"
status = "paper"
statement = "The binary Perron–Frobenius operator halves periodic variation. A uniform density on one depth-N cylinder nevertheless has height 2^(N−n) on its image after n < N steps, giving exact essential sup-norm error 2^(N−n)−1. It becomes uniform at n = N."
scope = "Paper proof. This sharp family constrains uniform pre-depth L∞ transfer from these starting densities. Lebesgue counting of typical prefixes supplies no identification of the prefix of ln 2."
proof = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]
computation = ["scripts/phase45_abc_alternative_sonnet.py"]
related = ["GF-350"]

[[result]]
id = "GF-401"
title = "Run-length constraints force only logarithmic transition order"
topic = "counterexamples"
status = "paper"
statement = "If successive transition positions obey pᵢ₊₁ ≤ νpᵢ+C with ν > 1, then T(N) ≥ log_ν N−O(1). The word with ones only at powers of three satisfies such a bound with ν = 3, has Θ(log N) transitions and has maximal binary upper discrepancy."
scope = "Paper proof. The example establishes sharp order. It obeys the stated dyadic run constraint, and the proof asserts no nondyadic irrationality-exponent bound for it. Start-count information alone also permits order-N wrap duration in the separate Track A model."
proof = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/r5-review-abc-w2-sol.md"]
computation = ["scripts/phase45_abc_alternative_sonnet.py"]
related = ["GF-322","GF-348","GF-350"]
```

## Lean ownership census

Each row gives the source line at `d6b53a0`, followed by the source line after the R9 docstring repair at `31b2dbb`. The linked first line opens the source in the blueprint checkout. Sections in the file are lexically scoped but do not add namespace components. The four generated equations use their defining source line. Each of the 61 authored theorems has exactly one owner. The other 11 rows are seven definitions and four generated equations. The qualified names match the 72 lines in [Audit.lean](../../Audit.lean#L5-L76).

Four auxiliary declarations are assigned in the census without publication as proof-level statements in their owners' TOML `lean` arrays. They are `protected_residue_exclusion` (GF-352), `weighted_reset_conservation` (GF-354), `geometric_tail_window` (GF-365), and `finite_certificate_excludes` (GF-371). GF-385 references one earlier owner's declaration as a proof ingredient. This citation shares no ownership. R9 M1 and M2 apply to GF-357 and GF-379 respectively.

- GF-347 · Theorem · [L26](../../NormalityChecker/DiscoveryIntegration.lean#L26) → L26 · `NormalityChecker.DiscoveryIntegration.floor_with_tail`
- GF-349 · Theorem · [L45](../../NormalityChecker/DiscoveryIntegration.lean#L45) → L45 · `NormalityChecker.DiscoveryIntegration.forced_digit_sum`
- GF-347 · Theorem · [L81](../../NormalityChecker/DiscoveryIntegration.lean#L81) → L81 · `NormalityChecker.DiscoveryIntegration.positive_wrap_duration_from_exit`
- GF-348 · Theorem · [L101](../../NormalityChecker/DiscoveryIntegration.lean#L101) → L101 · `NormalityChecker.DiscoveryIntegration.wrap_run_lower_bound`
- GF-351 · Theorem · [L127](../../NormalityChecker/DiscoveryIntegration.lean#L127) → L127 · `NormalityChecker.DiscoveryIntegration.guarded_word_interval`
- GF-351 · Definition · [L151](../../NormalityChecker/DiscoveryIntegration.lean#L151) → L151 · `NormalityChecker.DiscoveryIntegration.oddCutoff`
- GF-351 · Generated · [L151](../../NormalityChecker/DiscoveryIntegration.lean#L151) → L151 · `NormalityChecker.DiscoveryIntegration.oddCutoff.eq_1`
- GF-351 · Theorem · [L177](../../NormalityChecker/DiscoveryIntegration.lean#L177) → L179 · `NormalityChecker.DiscoveryIntegration.odd_cutoff_step`
- GF-351 · Theorem · [L218](../../NormalityChecker/DiscoveryIntegration.lean#L218) → L220 · `NormalityChecker.DiscoveryIntegration.odd_cutoff_surjective_positive`
- GF-351 · Theorem · [L247](../../NormalityChecker/DiscoveryIntegration.lean#L247) → L249 · `NormalityChecker.DiscoveryIntegration.odd_cutoff_repeated_iff`
- GF-351 · Theorem · [L279](../../NormalityChecker/DiscoveryIntegration.lean#L279) → L283 · `NormalityChecker.DiscoveryIntegration.odd_cutoff_fibre_at_most_two`
- GF-351 · Theorem · [L284](../../NormalityChecker/DiscoveryIntegration.lean#L284) → L288 · `NormalityChecker.DiscoveryIntegration.odd_residue_update`
- GF-360 · Definition · [L298](../../NormalityChecker/DiscoveryIntegration.lean#L298) → L302 · `NormalityChecker.DiscoveryIntegration.binaryTransitionIndex`
- GF-360 · Theorem · [L301](../../NormalityChecker/DiscoveryIntegration.lean#L301) → L307 · `NormalityChecker.DiscoveryIntegration.binary_transition_iff_odd_index`
- GF-360 · Theorem · [L333](../../NormalityChecker/DiscoveryIntegration.lean#L333) → L339 · `NormalityChecker.DiscoveryIntegration.narrow_enclosure_unique_transition`
- GF-353 · Theorem · [L396](../../NormalityChecker/DiscoveryIntegration.lean#L396) → L402 · `NormalityChecker.DiscoveryIntegration.collective_threshold`
- GF-353 · Theorem · [L417](../../NormalityChecker/DiscoveryIntegration.lean#L417) → L425 · `NormalityChecker.DiscoveryIntegration.collective_digit_transfer`
- GF-353 · Theorem · [L425](../../NormalityChecker/DiscoveryIntegration.lean#L425) → L435 · `NormalityChecker.DiscoveryIntegration.finite_collective_carry`
- GF-353 · Definition · [L440](../../NormalityChecker/DiscoveryIntegration.lean#L440) → L450 · `NormalityChecker.DiscoveryIntegration.signedPhase`
- GF-353 · Generated · [L440](../../NormalityChecker/DiscoveryIntegration.lean#L440) → L450 · `NormalityChecker.DiscoveryIntegration.signedPhase.eq_1`
- GF-353 · Theorem · [L462](../../NormalityChecker/DiscoveryIntegration.lean#L462) → L472 · `NormalityChecker.DiscoveryIntegration.countable_collective_carry`
- GF-353 · Theorem · [L501](../../NormalityChecker/DiscoveryIntegration.lean#L501) → L511 · `NormalityChecker.DiscoveryIntegration.binary_collective_balance_iff`
- GF-354 · Theorem · [L519](../../NormalityChecker/DiscoveryIntegration.lean#L519) → L529 · `NormalityChecker.DiscoveryIntegration.weighted_reset_conservation`
- GF-371 · Theorem · [L532](../../NormalityChecker/DiscoveryIntegration.lean#L532) → L542 · `NormalityChecker.DiscoveryIntegration.finite_certificate_excludes`
- GF-352 · Theorem · [L546](../../NormalityChecker/DiscoveryIntegration.lean#L546) → L556 · `NormalityChecker.DiscoveryIntegration.protected_residue_exclusion`
- GF-370 · Theorem · [L554](../../NormalityChecker/DiscoveryIntegration.lean#L554) → L564 · `NormalityChecker.DiscoveryIntegration.ternary_lift_multiplier`
- GF-370 · Theorem · [L575](../../NormalityChecker/DiscoveryIntegration.lean#L575) → L585 · `NormalityChecker.DiscoveryIntegration.ternary_lift_digit`
- GF-370 · Theorem · [L579](../../NormalityChecker/DiscoveryIntegration.lean#L579) → L591 · `NormalityChecker.DiscoveryIntegration.ternary_three_lifts_excluded`
- GF-357 · Theorem · [L607](../../NormalityChecker/DiscoveryIntegration.lean#L607) → L622 · `NormalityChecker.DiscoveryIntegration.endpoint_order_extension`
- GF-357 · Theorem · [L626](../../NormalityChecker/DiscoveryIntegration.lean#L626) → L641 · `NormalityChecker.DiscoveryIntegration.walsh_order_extension`
- GF-358 · Theorem · [L657](../../NormalityChecker/DiscoveryIntegration.lean#L657) → L673 · `NormalityChecker.DiscoveryIntegration.binary_multiplier_five_witness`
- GF-363 · Definition · [L700](../../NormalityChecker/DiscoveryIntegration.lean#L700) → L716 · `NormalityChecker.DiscoveryIntegration.stonehamDen`
- GF-363 · Generated · [L700](../../NormalityChecker/DiscoveryIntegration.lean#L700) → L716 · `NormalityChecker.DiscoveryIntegration.stonehamDen.eq_1`
- GF-363 · Theorem · [L703](../../NormalityChecker/DiscoveryIntegration.lean#L703) → L719 · `NormalityChecker.DiscoveryIntegration.reciprocal_prefix_step`
- GF-363 · Theorem · [L712](../../NormalityChecker/DiscoveryIntegration.lean#L712) → L730 · `NormalityChecker.DiscoveryIntegration.stoneham_den_step`
- GF-363 · Theorem · [L722](../../NormalityChecker/DiscoveryIntegration.lean#L722) → L740 · `NormalityChecker.DiscoveryIntegration.cross_radix_clearance`
- GF-363 · Theorem · [L732](../../NormalityChecker/DiscoveryIntegration.lean#L732) → L750 · `NormalityChecker.DiscoveryIntegration.cross_radix_word_carry`
- GF-363 · Theorem · [L754](../../NormalityChecker/DiscoveryIntegration.lean#L754) → L773 · `NormalityChecker.DiscoveryIntegration.stoneham_23_ternary_split`
- GF-365 · Theorem · [L779](../../NormalityChecker/DiscoveryIntegration.lean#L779) → L798 · `NormalityChecker.DiscoveryIntegration.geometric_tail_window`
- GF-366 · Theorem · [L804](../../NormalityChecker/DiscoveryIntegration.lean#L804) → L823 · `NormalityChecker.DiscoveryIntegration.factorial_reciprocal_correction`
- GF-366 · Theorem · [L815](../../NormalityChecker/DiscoveryIntegration.lean#L815) → L834 · `NormalityChecker.DiscoveryIntegration.mixed_radix_carry`
- GF-366 · Definition · [L830](../../NormalityChecker/DiscoveryIntegration.lean#L830) → L849 · `NormalityChecker.DiscoveryIntegration.factorialHead`
- GF-366 · Theorem · [L833](../../NormalityChecker/DiscoveryIntegration.lean#L833) → L854 · `NormalityChecker.DiscoveryIntegration.factorial_head_step`
- GF-366 · Theorem · [L851](../../NormalityChecker/DiscoveryIntegration.lean#L851) → L875 · `NormalityChecker.DiscoveryIntegration.factorial_digit_carry`
- GF-366 · Theorem · [L870](../../NormalityChecker/DiscoveryIntegration.lean#L870) → L894 · `NormalityChecker.DiscoveryIntegration.factorial_carry_corridor`
- GF-384 · Definition · [L889](../../NormalityChecker/DiscoveryIntegration.lean#L889) → L913 · `NormalityChecker.DiscoveryIntegration.chainLambert`
- GF-384 · Generated · [L889](../../NormalityChecker/DiscoveryIntegration.lean#L889) → L913 · `NormalityChecker.DiscoveryIntegration.chainLambert.eq_1`
- GF-384 · Theorem · [L955](../../NormalityChecker/DiscoveryIntegration.lean#L955) → L979 · `NormalityChecker.DiscoveryIntegration.lambert_chain_greedy_prefix`
- GF-384 · Theorem · [L1043](../../NormalityChecker/DiscoveryIntegration.lean#L1043) → L1067 · `NormalityChecker.DiscoveryIntegration.lambert_chain_zero_carry_reflection`
- GF-384 · Theorem · [L1051](../../NormalityChecker/DiscoveryIntegration.lean#L1051) → L1075 · `NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion`
- GF-379 · Theorem · [L1079](../../NormalityChecker/DiscoveryIntegration.lean#L1079) → L1103 · `NormalityChecker.DiscoveryIntegration.quadratic_phase_difference`
- GF-379 · Theorem · [L1085](../../NormalityChecker/DiscoveryIntegration.lean#L1085) → L1110 · `NormalityChecker.DiscoveryIntegration.cubic_phase_difference`
- GF-379 · Theorem · [L1092](../../NormalityChecker/DiscoveryIntegration.lean#L1092) → L1117 · `NormalityChecker.DiscoveryIntegration.quadratic_relation_visible_iff`
- GF-379 · Theorem · [L1104](../../NormalityChecker/DiscoveryIntegration.lean#L1104) → L1131 · `NormalityChecker.DiscoveryIntegration.cubic_relation_visible_iff`
- GF-379 · Theorem · [L1120](../../NormalityChecker/DiscoveryIntegration.lean#L1120) → L1149 · `NormalityChecker.DiscoveryIntegration.ternary_cubic_visible_relation`
- GF-379 · Definition · [L1132](../../NormalityChecker/DiscoveryIntegration.lean#L1132) → L1164 · `NormalityChecker.DiscoveryIntegration.quadraticFourExcess`
- GF-379 · Theorem · [L1136](../../NormalityChecker/DiscoveryIntegration.lean#L1136) → L1170 · `NormalityChecker.DiscoveryIntegration.binary_quadratic_exceptional_phases`
- GF-379 · Theorem · [L1176](../../NormalityChecker/DiscoveryIntegration.lean#L1176) → L1212 · `NormalityChecker.DiscoveryIntegration.binary_quadratic_five_obstruction`
- GF-379 · Theorem · [L1183](../../NormalityChecker/DiscoveryIntegration.lean#L1183) → L1222 · `NormalityChecker.DiscoveryIntegration.ternary_cubic_chamber_obstruction`
- GF-389 · Theorem · [L1194](../../NormalityChecker/DiscoveryIntegration.lean#L1194) → L1233 · `NormalityChecker.DiscoveryIntegration.rational_cycle_value`
- GF-389 · Theorem · [L1236](../../NormalityChecker/DiscoveryIntegration.lean#L1236) → L1275 · `NormalityChecker.DiscoveryIntegration.finite_markov_optimum_unique`
- GF-389 · Theorem · [L1260](../../NormalityChecker/DiscoveryIntegration.lean#L1260) → L1299 · `NormalityChecker.DiscoveryIntegration.rational_discrepancy_from_extrema`
- GF-366 · Theorem · [L1289](../../NormalityChecker/DiscoveryIntegration.lean#L1289) → L1328 · `NormalityChecker.DiscoveryIntegration.factorial_tail_budget`
- GF-351 · Theorem · [L1382](../../NormalityChecker/DiscoveryIntegration.lean#L1382) → L1421 · `NormalityChecker.DiscoveryIntegration.guarded_word_weight_sum`
- GF-360 · Theorem · [L1403](../../NormalityChecker/DiscoveryIntegration.lean#L1403) → L1442 · `NormalityChecker.DiscoveryIntegration.narrow_enclosure_transition_count`
- GF-370 · Theorem · [L1454](../../NormalityChecker/DiscoveryIntegration.lean#L1454) → L1493 · `NormalityChecker.DiscoveryIntegration.erdos406_ternary_lag`
- GF-363 · Theorem · [L1500](../../NormalityChecker/DiscoveryIntegration.lean#L1500) → L1539 · `NormalityChecker.DiscoveryIntegration.stoneham_23_prefix_numerator`
- GF-357 · Theorem · [L1534](../../NormalityChecker/DiscoveryIntegration.lean#L1534) → L1575 · `NormalityChecker.DiscoveryIntegration.endpoint_order_extension_limit`
- GF-384 · Theorem · [L1561](../../NormalityChecker/DiscoveryIntegration.lean#L1561) → L1602 · `NormalityChecker.DiscoveryIntegration.lambert_chain_low_counter`
- GF-363 · Theorem · [L1588](../../NormalityChecker/DiscoveryIntegration.lean#L1588) → L1629 · `NormalityChecker.DiscoveryIntegration.stoneham_23_actual_ternary_split`
- GF-389 · Theorem · [L1605](../../NormalityChecker/DiscoveryIntegration.lean#L1605) → L1646 · `NormalityChecker.DiscoveryIntegration.finite_markov_policy_rational`
- GF-384 · Theorem · [L1828](../../NormalityChecker/DiscoveryIntegration.lean#L1828) → L1871 · `NormalityChecker.DiscoveryIntegration.lambert_chain_simply_nonnormal_of_radix_or_initial_period`

## Barrier atlas

Append these 25 records. Set `record_count = 184` and `status_as_of = "Phase 45"` in `[meta]`. Replace the allowed `status_as_of` value in the schema's Meta fields table too, since the validator parses that table. Preserve the five categories. The new obstruction records carry Paper proof at the strength stated. In BA-173, the arithmetic input has Lean support and the conclusion about infinitely many exponent representatives at fixed depth is the written implication. [Barrier schema](../../docs/atlas/BARRIERS_SCHEMA.md)

<!-- new-barriers -->
```toml
[[barrier]]
id = "BA-160"
name = "Protected odd residues leave all short cylinders available"
category = "information_limitation"
registry_ids = ["GF-352"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "Forcing digits from protected Taylor residues."
blocked_mechanism = "Observing only primes protected throughout the next H shifts at large cutoff m."
statement = "All binary words of length H = ⌊m/3⌋ can occur among translated states with identical protected residues and forcing."
witness_or_bound = "The odd lcm of indices through ⌊m/2⌋ exceeds 2ᴴ and is prime to every protected prime."
bypass_conditions = "Couple the protected residues to the complementary numerator factors."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]

[[barrier]]
id = "BA-161"
name = "Common-bound Weyl differencing has no automatic gain"
category = "proof_mechanism_limitation"
registry_ids = ["GF-399"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "A smaller Weyl mean from a uniform correlation bound."
blocked_mechanism = "Absolute-value van der Corput on doubling with one shared correlation bound."
statement = "The lag k correlation is a shortened Weyl sum at h(2ᵏ−1), up to conjugation. Substituting a common ε returns the squared bound ε+(1−ε)/H ≥ ε²."
witness_or_bound = "The origin is fixed and the k = 1 correlation returns the original frequency."
bypass_conditions = "Use arithmetic cancellation, signed correlations or nonuniform correlation bounds."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-162"
name = "Binary transfer mixing has a cylinder-depth obstruction"
category = "proof_mechanism_limitation"
registry_ids = ["GF-400"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "Uniform mixing of initial data localized to a prescribed digit cylinder."
blocked_mechanism = "Periodic bounded-variation transfer bounds applied at times below cylinder depth."
statement = "The binary transfer operator halves variation, but after n < N steps the depth-N cylinder density has essential maximum deviation 2^(N−n)−1."
witness_or_bound = "A uniform density on any one depth-N dyadic cylinder; it becomes uniform after N steps."
bypass_conditions = "Use an arithmetic estimate identifying the target cylinder or initial information at a coarser scale."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-163"
name = "Irrationality-style run bounds allow logarithmically many transitions"
category = "information_limitation"
registry_ids = ["GF-401","GF-348"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "Positive lower binary transition density from a run-end bound."
blocked_mechanism = "Use of pᵢ₊₁ ≤ νpᵢ+C alone."
statement = "The recurrence yields T(N) ≥ log_ν N−O(1), and logarithmic order is sharp in the class of words satisfying such a bound."
witness_or_bound = "Ones at powers of three give 2 log₃ N+O(1) transitions and D⁺ = 1."
bypass_conditions = "Supply arithmetic control beyond dyadic run lengths."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-abc-alternative-sonnet.md","notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-164"
name = "Sparse wrap starts permit macroscopic total duration"
category = "information_limitation"
registry_ids = ["GF-348","GF-401"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "Vanishing wrap duration from sparse starts."
blocked_mechanism = "Counting the beginnings of wrap episodes."
statement = "In the changed-initial-state run model, sparse starts coexist with a positive limiting wrapped proportion on the indicated prefixes."
witness_or_bound = "Alternating long runs can leave wrapped duration of order N. The exact native logarithm is a separate orbit."
bypass_conditions = "Bound the lengths or the excess of long runs, or recover exit marks and sum the lengths."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-ab-wrap-recurrence-sol.md","notes/phase45/s0-audit-phase44-sol.md"]

[[barrier]]
id = "BA-165"
name = "Bounded prime-ray weights impose exact coverage ceilings"
category = "proof_mechanism_limitation"
registry_ids = ["GF-355","GF-354"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "Full prime-ray coverage by bounded-catalogue exact resets."
blocked_mechanism = "Nonnegative conserving packets with fixed denominator and weight bounds and zero offset at the large prime seed."
statement = "The local q-residue must vanish rationally once q exceeds the explicit catalogue threshold. The maximum covered fraction is 1/2 on the binary 3-axis, 1/3 on the odd ternary 5-axis and 1/5 on the odd ternary 7-axis."
witness_or_bound = "At zero offset the companions are respectively 2q, 3q, and 3q with 5q."
bypass_conditions = "Permit seed-dependent denominators, altered spreads or different offsets."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]

[[barrier]]
id = "BA-166"
name = "Absolute convergence and normal finite heads do not transfer normality"
category = "transfer_counterexample"
registry_ids = ["GF-353"]
expansion_ids = []
benchmarks = []
target_property = "Normality of a countable sum from normality of every finite head."
blocked_mechanism = "Pointwise convergence of finite heads with no uniform scaled-tail control."
statement = "Positive absolutely summable components can have normal nonempty finite heads while their full sum is a given positive terminating number. For infinitely many negative components the ordinary fractional lifts even diverge at every fixed shift."
witness_or_bound = "Choose successively normal heads strictly increasing to the prescribed endpoint. The signed lift restores convergence at fixed shifts."
bypass_conditions = "Supply a moving-head uniform window bound and the required signed seam estimates."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-c-collective-carry-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]

[[barrier]]
id = "BA-167"
name = "Rational reflection exclusion allows sparse local transitions"
category = "information_limitation"
registry_ids = ["GF-362"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "A high transition count inside a long certified rational-approximation window."
blocked_mechanism = "Using high precision and an odd no-reflection period alone."
statement = "Arbitrarily long protected local windows may contain only boundedly many transitions even with arbitrarily small approximation error."
witness_or_bound = "For odd r the periodic word of 1/(2ʳ−1) is 0^(r−1)1. Its first ⌈Cr⌉ digits have O_C(1) transitions; a suitable irrational perturbation shares that prefix."
bypass_conditions = "Use information on the arrangement of orbit points within each window."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]

[[barrier]]
id = "BA-168"
name = "Complete dyadic grids do not control short ternary Stoneham blocks"
category = "information_limitation"
registry_ids = ["GF-363","GF-364"]
expansion_ids = ["EA-33"]
benchmarks = []
target_property = "Ternary normality or strict discrepancy via complete-cycle averages."
blocked_mechanism = "Transfer from a complete enumeration to a prescribed exponentially shorter orbit segment without ordering estimates."
statement = "The full cycle modulo 2ᵐ has length 2^(m−2) and consists of the classes 1 and 3 modulo 8. The conventional block has length 2m for the relevant m."
witness_or_bound = "Ignoring order, the same complete grid contains 2m points entirely in any fixed nonempty interval once m is large."
bypass_conditions = "Estimate the prescribed-start incomplete orbit or the two defect-pair lower densities."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/w3-escalation-named-targets-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md","notes/phase45/r8-review-w3-escalation-sonnet.md"]

[[barrier]]
id = "BA-169"
name = "Full Stoneham clearance has a valuation deadline"
category = "proof_mechanism_limitation"
registry_ids = ["GF-396"]
expansion_ids = ["EA-33"]
benchmarks = ["BF-02"]
target_property = "Long small-phase windows from fully clearing a Stoneham prefix."
blocked_mechanism = "Full radix clearance before the next Stoneham term becomes visible."
statement = "If λ > gθ, the exact clearing time exceeds the next tail onset by a positive multiple of gᵏ."
witness_or_bound = "The competing leading scales are λgᵏ and gθgᵏ."
bypass_conditions = "Retain a nontrivial prime-to-radix denominator or find estimates on other windows."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-170"
name = "A fixed factorial pole cannot be replenished"
category = "proof_mechanism_limitation"
registry_ids = ["GF-374"]
expansion_ids = ["EA-02"]
benchmarks = []
target_property = "A positive dyadic grouping of the native reciprocal factorial-minus-one atoms."
blocked_mechanism = "Finite packet cancellation at a fixed odd prime."
statement = "Every p-active index has n < p. A nonintegral full p-active subsum prevents a partition into p-integral finite packets."
witness_or_bound = "For p = 5 the only active atom is 1/(3!−1) = 1/5."
bypass_conditions = "Use a different representation or a method that does not require termwise finite resetting."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-171"
name = "The factorial lattice does not absorb raw positive geometric rows"
category = "proof_mechanism_limitation"
registry_ids = ["GF-374","GF-366"]
expansion_ids = ["EA-02"]
benchmarks = []
target_property = "Irrationality by a positive omitted tail smaller than one factorial lattice unit."
blocked_mechanism = "Truncating the geometric expansion of 1/(n!−1) only where denominators divide N!."
statement = "Even the maximal such truncation leaves a residual tail whose product with N! tends to infinity."
witness_or_bound = "After any fixed deletion of rows, the first omitted term in a remaining fixed row n₀ costs at least N!/(n₀!)^(N+1) lattice units."
bypass_conditions = "Recombine the rows or bound the tail modulo one."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-172"
name = "Bounded factorial perturbations cannot fill an interval"
category = "proof_mechanism_limitation"
registry_ids = ["GF-369"]
expansion_ids = ["EA-02"]
benchmarks = []
target_property = "Finding a rational perturbation from a positive-length interval of attainable values."
blocked_mechanism = "An interval-filling argument on bounded shifts about n!."
statement = "Each bounded-shift value set has Hausdorff dimension zero and eventual fixed-prefix tail injectivity."
witness_or_bound = "There are at most (2C+1)ᴺ prefixes and correction-tail diameter O_C(((N+1)!)⁻²)."
bypass_conditions = "Use arithmetic existence beyond interval filling. Value-set dimension does not decide rational membership."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-173"
name = "Fixed ternary suffix depth leaves infinitely many powers of two"
category = "information_limitation"
registry_ids = ["GF-370","GF-371"]
expansion_ids = []
benchmarks = []
target_property = "Finiteness of the ternary 0–1 powers of two."
blocked_mechanism = "Excluding exponents using only a fixed depth of ternary suffix digits."
statement = "For depth k there are precisely 2^(k−1) survivor classes modulo 2·3^(k−1), each with infinitely many exponents."
witness_or_bound = "Each valid class has two valid lifts in the next ternary place."
bypass_conditions = "Increase the depth with the exponent or prove an independent whole-word bound."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-o1-open-problems-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-174"
name = "A uniform partition label needs logarithmically many helpers"
category = "proof_mechanism_limitation"
registry_ids = ["GF-372"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09","BF-23"]
target_property = "A short positive dyadic packet deadline using separate uniform bank labels."
blocked_mechanism = "Representing every residue at prime p by subsets of distinct helpers in (T,Y]."
statement = "At least ⌈log₂ p⌉ helpers are needed, so Y ≥ p(⌊T/p⌋+⌈log₂ p⌉)."
witness_or_bound = "A bank with m helpers has at most 2ᵐ subsets. Powers of two show sharp cardinality for abstract entries."
bypass_conditions = "Exploit prescribed rather than uniform residues or combine labels."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-175"
name = "Short flux profiles do not determine the carry sign"
category = "information_limitation"
registry_ids = ["GF-375"]
expansion_ids = ["EA-15","EA-17"]
benchmarks = ["BF-18"]
target_property = "Determining the sign of binary digit bias from local transport."
blocked_mechanism = "Fixed-width flux and displacement laws together with every unweighted block-sum law."
statement = "Positive displacement-at-most-two periodic rows with identical stated observations have opposite completed biases."
witness_or_bound = "The two carry means are 7/8 and 1/8."
bypass_conditions = "Use ordered weighted tails and control their seam crossing."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-176"
name = "Phase-blind Fourier vectors cannot certify binary bias direction"
category = "information_limitation"
registry_ids = ["GF-377"]
expansion_ids = ["EA-15","EA-16"]
benchmarks = ["BF-18","BF-26"]
target_property = "The sign of a digit-frequency bias."
blocked_mechanism = "Knowing every Fourier modulus and real part but no orientation-sensitive quantity."
statement = "Reflection preserves all these data while interchanging the one-mean with its complement."
witness_or_bound = "The periodic rational orbits 1/7 and 6/7 have one-means 1/3 and 2/3."
bypass_conditions = "Include imaginary coefficients, a signed phase average or other orientation-sensitive information."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-177"
name = "Full seven-unit signed recoding has a binary source budget"
category = "proof_mechanism_limitation"
registry_ids = ["GF-377"]
expansion_ids = ["EA-15","EA-16"]
benchmarks = ["BF-18","BF-26"]
target_property = "Closing the known signed Lambert one-frequency margins by full-packet credit."
blocked_mechanism = "Source-disjoint use of the full seven-unit octal packet."
statement = "The optimal binary magnitude credit per packet is one. The available credit per binary column at stretch k is at most 1/(4k(L+4)) for full packets of length parameter at least L."
witness_or_bound = "The budget falls below the squarefree-14 margin and the ordinary-15 margin for L ≥ 3."
bypass_conditions = "Use other packings or a sign-sensitive digit transfer with stronger arithmetic input."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-178"
name = "Finite transport probes do not determine collision-entropy rate"
category = "information_limitation"
registry_ids = ["GF-378"]
expansion_ids = ["EA-15","EA-17"]
benchmarks = ["BF-18"]
target_property = "Identifying the packed raw collision-entropy rate."
blocked_mechanism = "All fixed-cardinality transport observations up to W and all unweighted block-sum laws."
statement = "For each W these observations agree on two stationary displacement-at-most-one laws of collision rates zero and one."
witness_or_bound = "The paper compares a repeated de Bruijn cycle with an independent process via a two-slice transport construction."
bypass_conditions = "Use packed laws at unbounded widths or a structural relation specific to the target."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-fg-partitions-lambert-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-179"
name = "Theta stable cores in the divisor family exclude order two"
category = "actual_restriction"
registry_ids = ["GF-382"]
expansion_ids = ["EA-21"]
benchmarks = ["BF-11"]
target_property = "Binary order two or higher for undilated theta quotients in the specified divisor family."
blocked_mechanism = "Stable cores of 5m with m dividing 2³⁵−1, and radix-power lifts of their denominators."
statement = "Every eligible quotient has exact order one; admissible contributing-orbit valuations can also exclude order three beyond the direct count test."
witness_or_bound = "Fourteen non-peeling core tables give negative 01 excess between −262 and −10. Peeling and tiling supply the extension."
bypass_conditions = "Search outside these stable cores for a new exact order-two or order-three core."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-hj-phases-chains-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-180"
name = "Rational endpoints can miss the Bernoulli discrepancy maximum"
category = "proof_mechanism_limitation"
registry_ids = ["GF-390"]
expansion_ids = []
benchmarks = []
target_property = "Attainment of exact limiting discrepancy over rational endpoints."
blocked_mechanism = "Finite search over rational endpoints under a rational word law."
statement = "For a rational binary Bernoulli weight p strictly between 1/2 and 1, every attaining interval uses the unique irrational maximizing point."
witness_or_bound = "The slope rotation supplies maximizing digits and a 2⁻ᵐ enclosure, while the rational unit-product obstruction precludes periodic maximizing digits."
bypass_conditions = "Use the digit recursion for approximation or allow irrational endpoints."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-wildcard-sol.md","notes/phase45/r2-review-ofghjw1-sonnet.md"]

[[barrier]]
id = "BA-181"
name = "Strict discrepancy gaps are Borel-complete at the second level"
category = "information_limitation"
registry_ids = ["GF-391"]
expansion_ids = []
benchmarks = []
target_property = "A simpler topological recognition rule for strict discrepancy gaps."
blocked_mechanism = "A Gδ rule on arbitrary binary digit sequences."
statement = "The sets D⁺ < 1 and D⁻ > 0 are Σ⁰₂-complete and therefore fail to be Π⁰₂."
witness_or_bound = "The computable reductions compare the eventual-periodic discrepancy 2/3 with endpoint values 1 or 0."
bypass_conditions = "Restrict the input class or use the stated higher Borel level."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-wildcard-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-182"
name = "The binary discrepancy kernel is complete at the third level"
category = "information_limitation"
registry_ids = ["GF-391","GF-392"]
expansion_ids = []
benchmarks = []
target_property = "Low-complexity recognition of the binary translation kernel."
blocked_mechanism = "Σ⁰₃ recognition, including a Σ⁰₃ separator on valid program codes."
statement = "K₂ is Π⁰₃-complete on binary digit space, and no Σ⁰₃ separator decides K₂ on the stated total-program promise."
witness_or_bound = "A computable row-finiteness reduction gives a deficit at least 2^(−m−2) if row m has infinitely many ones."
bypass_conditions = "Restrict the class of input programs or use stronger oracle information."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-wildcard-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-183"
name = "Two-value discrepancy promises still prevent limit computation"
category = "information_limitation"
registry_ids = ["GF-392"]
expansion_ids = []
benchmarks = []
target_property = "Uniform approximation in the limit of an asymptotic discrepancy."
blocked_mechanism = "A computable sequence of approximants on all valid programs satisfying a fixed two-value promise."
statement = "Neither D⁺ on {2/3,1} nor D⁻ on {0,2/3} is uniformly limit-computable."
witness_or_bound = "Threshold at 5/6 or 1/3 and apply the limit lemma to the total reduction from the Σ⁰₂-complete finite-enumeration predicate."
bypass_conditions = "Restrict input to a family with additional effective discrepancy information."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-wildcard-sonnet.md","notes/phase45/r5-review-abc-w2-sol.md"]

[[barrier]]
id = "BA-184"
name = "Radix shifts preserve finite digit order"
category = "transfer_counterexample"
registry_ids = ["GF-359","GF-358"]
expansion_ids = []
benchmarks = []
target_property = "Increasing a finite exact digit order by an arithmetic map."
blocked_mechanism = "Integer translation or multiplication by a nonnegative integral power of the observation radix."
statement = "Integer translation preserves the fractional orbit and a radix power only deletes a finite starting segment. Both preserve exact finite order."
witness_or_bound = "The genuine multiplier-five witness gives a different operation that can raise exact order."
bypass_conditions = "Use an operation with a different image law and prove carry control there."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase45/w1-de-order-classical-sol.md","notes/phase45/r1-review-abcde-sonnet.md"]
```

## Benchmarks and external open problems

The BC-01–BC-50 and BF-01–BF-27 roster files remain byte-for-byte unchanged. There are zero benchmark status changes and zero EOP project-status changes. Each patch below appends the indicated identifiers, manuscript slugs and proof paths. The progress text also replaces stale baseline language about absent registry records. Three internal evidence labels are updated to match the new progress on EOP-03, EOP-04 and EOP-05. The literal #68 question, the universal factorial branch of #264 and global #406 finiteness remain open.

The Candidate M cross-link on EOP-07 is a scoped analogue. The Candidate L v2 link on EOP-12 records the arbitrary-radix simple-nonnormality deduction and counts. Keep both packages in the candidate inventory. [Open-problems schema](../../docs/benchmarks/OP-SCHEMA.md) · [Open-problems records](../../docs/benchmarks/open-problems.toml) · [Candidate inventory](../../papers/CANDIDATES.md)

<!-- open-problems -->
```json
[
  {
    "id": "EOP-01",
    "project_status": "Open",
    "registry_ids": [
      "GF-363",
      "GF-364"
    ],
    "barrier_ids": [
      "BA-168"
    ],
    "notes": [
      "notes/phase45/w3-escalation-named-targets-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-363 gives the exact specialized ternary carry. GF-364 reduces the fixed-word laws to a stitched rational orbit and strict upper discrepancy to two pair frequencies. Both positive lower bounds are open for this ternary orbit."
  },
  {
    "id": "EOP-02",
    "project_status": "Partially resolved",
    "registry_ids": [
      "GF-365",
      "GF-388",
      "GF-396"
    ],
    "barrier_ids": [
      "BA-169"
    ],
    "notes": [
      "notes/phase45/w3-escalation-named-targets-sol.md",
      "notes/phase45/w1-hj-phases-chains-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-365 gives strict upper discrepancy with a power-saving error term for the stated selected windows and radices, including α(3,5) in base 6 and α(2,3) in base 5·2ᵖ for every p ≥ 2. GF-396 distinguishes full-clearance qualitative conclusions from partial uniform components. GF-388 concerns polynomial images at degrees retained in the construction radix. These results leave normality in the displayed incomplete-clearance radices open."
  },
  {
    "id": "EOP-03",
    "project_status": "Open",
    "internal_evidence": "Lean-supported paper proof",
    "registry_ids": [
      "GF-366",
      "GF-367",
      "GF-368",
      "GF-374",
      "GF-398"
    ],
    "barrier_ids": [
      "BA-170",
      "BA-171"
    ],
    "notes": [
      "notes/phase45/w3-escalation-named-targets-sol.md",
      "notes/phase45/w1-fg-partitions-lambert-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-366 and GF-367 give exact rationality tests and a bounded carry corridor. GF-368 and GF-398 establish other factorial perturbation examples. BA-170 and BA-171 explain the prime-reset and factorial-lattice limits for the literal series. The literal every-index minus-one sum is undecided.",
    "remove": [
      "W1-O1 Section 3 gives direct progress on this sum through an exact carry corridor and results on sparse subseries; these leave the full sum open, and the note is not a registered result."
    ]
  },
  {
    "id": "EOP-04",
    "project_status": "Partially resolved",
    "internal_evidence": "Paper proof",
    "registry_ids": [
      "GF-366",
      "GF-367",
      "GF-368",
      "GF-369",
      "GF-398"
    ],
    "barrier_ids": [
      "BA-172"
    ],
    "notes": [
      "notes/phase45/w3-escalation-named-targets-sol.md",
      "notes/phase45/w1-fg-partitions-lambert-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-369 decodes bounded signed factorial perturbations and proves separation. GF-368 gives an algebraically independent subfamily of admissible everywhere-shifted sums. GF-398 treats perturbations that can vanish. The universal assertion for n! remains open.",
    "remove": [
      "W1-O1 Section 4 gives direct results on bounded factorial perturbations: uniform tail decoding of the shifts, a Hausdorff-dimension-zero barrier for the set of values at each fixed bound, and Liouville differences for sparse disagreements. None decides irrationality of a perturbed factorial sum, and the note is not a registered result."
    ]
  },
  {
    "id": "EOP-05",
    "project_status": "Open",
    "internal_evidence": "Finite certificate",
    "registry_ids": [
      "GF-370",
      "GF-371"
    ],
    "barrier_ids": [
      "BA-173"
    ],
    "notes": [],
    "manuscripts": [],
    "append": "GF-370 proves exact ternary lifting and lag restrictions: there are 2^(k−1) residue classes modulo 2·3^(k−1) surviving depth k. GF-371 exhausts 0 ≤ n ≤ 100000 and finds 0, 2 and 8. BA-173 records why any fixed suffix depth leaves infinitely many candidates. Global finiteness is open.",
    "remove": [
      "W1-O1 Section 5 proves exact suffix and spacing constraints: for each depth k exactly 2^(k−1) residue classes modulo 2 · 3^(k−1) survive, and three exponents n, n + 2 · 3^s and n + 4 · 3^s cannot all survive depth s + 2. It also replays a finite prefix, which returns exactly 0, 2 and 8 for 0 ≤ n ≤ 100000. These are constraints and a finite check, not finiteness, and the note is not a registered result."
    ]
  },
  {
    "id": "EOP-06",
    "project_status": "Open",
    "registry_ids": [
      "GF-375",
      "GF-376",
      "GF-378"
    ],
    "barrier_ids": [
      "BA-175",
      "BA-178"
    ],
    "notes": [
      "notes/phase45/w1-fg-partitions-lambert-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-375 and GF-378 limit carry and collision inferences from transport observations. GF-376 improves a bound for the separate ordinary value E(4). The normality and binary digit density questions on this card concern E(2)."
  },
  {
    "id": "EOP-07",
    "project_status": "Internal analogue only",
    "registry_ids": [
      "GF-379",
      "GF-380"
    ],
    "barrier_ids": [],
    "notes": [
      "notes/phase45/w3-escalation-named-targets-sol.md",
      "papers/candidate-m-polynomial-phase-v1/README.md"
    ],
    "manuscripts": [
      "candidate-m-polynomial-phase-v1"
    ],
    "append": "GF-379 and GF-380 concern digit strings generated from polynomial phases, even when an input coefficient is algebraic. Their exact finite orders concern those generated strings. They give no digit law for the original algebraic input in Borel's conjecture."
  },
  {
    "id": "EOP-08",
    "project_status": "Internal analogue only",
    "registry_ids": [
      "GF-347",
      "GF-348",
      "GF-349",
      "GF-350",
      "GF-351",
      "GF-352",
      "GF-353",
      "GF-354",
      "GF-355",
      "GF-356",
      "GF-357",
      "GF-397",
      "GF-399",
      "GF-400",
      "GF-401"
    ],
    "barrier_ids": [
      "BA-160",
      "BA-161",
      "BA-162",
      "BA-163",
      "BA-164",
      "BA-165",
      "BA-166",
      "BA-167"
    ],
    "notes": [
      "notes/phase45/w1-ab-wrap-recurrence-sol.md",
      "notes/phase45/w1-abc-alternative-sonnet.md",
      "notes/phase45/w1-c-collective-carry-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-347 through GF-356 give exact carry and guard reductions, a squared-logarithmic unwrapped lower bound, and sufficient hypotheses for balance or strict upper discrepancy. GF-397 gives results on native components and fixed packets. The full logarithm still requires a mean, transition-density or escape estimate."
  },
  {
    "id": "EOP-09",
    "project_status": "Open",
    "registry_ids": [
      "GF-360",
      "GF-361",
      "GF-362"
    ],
    "barrier_ids": [
      "BA-167"
    ],
    "notes": [
      "notes/phase45/w1-de-order-classical-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-361 is the finite joint Machin and BBP certificate for 23 binary fractional places. GF-360 and GF-362 supply the enclosure and transition mechanisms. No asymptotic digit distribution of π follows."
  },
  {
    "id": "EOP-10",
    "project_status": "Internal analogue only",
    "registry_ids": [
      "GF-360",
      "GF-362",
      "GF-366",
      "GF-369"
    ],
    "barrier_ids": [
      "BA-172"
    ],
    "notes": [
      "notes/phase45/w1-de-order-classical-sol.md",
      "notes/phase45/w3-escalation-named-targets-sol.md"
    ],
    "manuscripts": [],
    "append": "GF-362 identifies the equal Padé and continued-fraction centers in the stated e and reciprocal e schedules. GF-366 and GF-369 use the unshifted exponential tail as a reference for shifted factorial sums. These analogues give no asymptotic radix digit frequency of e."
  },
  {
    "id": "EOP-11",
    "project_status": "Partially resolved",
    "registry_ids": [],
    "barrier_ids": [],
    "notes": [
      "notes/phase45/w1-p-manuscripts-priority-sonnet.md"
    ],
    "manuscripts": [],
    "append": "The Track P priority audit distinguishes a computable relative cap-two generator from a named bounded-type constant and from statements of human priority."
  },
  {
    "id": "EOP-12",
    "project_status": "Partially resolved",
    "registry_ids": [
      "GF-373",
      "GF-384",
      "GF-385",
      "GF-387"
    ],
    "barrier_ids": [],
    "notes": [
      "papers/candidate-l-divisibility-chain-v2/README.md",
      "notes/phase45/w1-p-manuscripts-priority-sonnet.md"
    ],
    "manuscripts": [
      "candidate-l-divisibility-chain-v2"
    ],
    "append": "GF-384 verifies the greedy reflection and the simple-nonnormality cases b ≥ 3 or first period at least 3. GF-385 adds the written binary first-period-two case, exact word counts and discrepancy convergence. GF-387 replays the 27-digit enclosure. GF-373 is a factorial-period Lambert specialization. The exact extremizers and the other questions in the open part remain. Candidate L v2 is the direct updated draft; the earlier draft remains linked for provenance.",
    "remove": [
      "W1-HJ adds a computable expression for the limiting discrepancy and exact prefix counts; those notes were added without creating registry entries.",
      "The manuscript candidate-l-reciprocal-fermat-v1 is the direct manuscript; Phase 45 Candidate L v2 will be linked in Wave IV once merged."
    ]
  }
]
```

## Phase 38 inventory and graph additions

The authoritative coverage file is [coverage-manifest.toml](../phase38/coverage-manifest.toml), and the graph is [representation-graph.json](../phase38/representation-graph.json). Add the count replacements and exact inventory rows below. The validator's Phase 44 cardinality guard changes from 526 to 581. Its original graph semantics, existing compositions and negative normality reachability checks continue to apply. [Inventory validator](../../scripts/phase38_validate_inventory.py)

For each result, append the node `TT-P45-NNN` of kind `transfer_theorem` with the title as its label, the exact statement and one registry ID. Each new barrier is also an atlas-backed node with its exact atlas label, statement and cross-links. Five additional hypothesis nodes and all new routes are specified below. E-0543–E-0564 are the explicit route records. E-0565–E-0589 are the obstruction edges. For an obstruction, take the stated source, target and property, copy the barrier's evidence and exact name, and use the barrier's target property as `blocked_property`. The script below constructs the full records.

The established chain hypothesis is required only on the edge using the written bridge. The binary logarithm carries open hypotheses on its conditional paths. The terse GF-393 node inventories the software evidence and carries no graph path that asserts a digit law from the API.

<!-- inventory-totals -->
```toml
total = 581
count_representation_synthesis = 162
count_transfer_tool = 115
count_cancellation_rationalization = 70
count_limitation = 88
count_target_constant = 141
count_not_presently_relevant = 5
```

<!-- new-inventory -->
```toml
[[entry]]
id = "GF-347"
category = "transfer_tool"
reason = "Exit carries recover signed logarithm wrap durations. Mark the native binary Taylor state rₙ when rₙ > 1−1/(n+1). Each maximal marked interval has one wrap sign. The last rational carry is 2 for a positive interval and 1 for a negative interval. Summing the lengths gives both durations and the exact signed-wrap digit counts."

[[entry]]
id = "GF-348"
category = "target_constant"
reason = "Squared-logarithmic unwrapped mass for the binary logarithm. If every sufficiently late constant run starting at a ends by Ka+O(1), K > 1, the two logarithmic tails leave at least (1/(2 ln 2 ln K)−o(1))(ln N)² unwrapped shifts through N. For ln 2 this gives approximately 0.5928 using K = 3.376664, or approximately 0.5663 with the published limiting K = 3.57455391."

[[entry]]
id = "GF-349"
category = "transfer_tool"
reason = "Exact digit sums for radix forcings. A floor correction and telescoping give the complete finite digit mass."

[[entry]]
id = "GF-350"
category = "transfer_tool"
reason = "Constant-block escape and the Wiener–Fejér atom test. In base 2, (Z) requires the upper frequencies of constant k-blocks to tend to zero as k grows. It is equivalent to zero mass at 0 for every empirical orbit limit measure and to vanishing normalized Fejér projection at 0 for each such measure. Doubling invariance groups the Fourier weights by odd part."

[[entry]]
id = "GF-351"
category = "transfer_tool"
reason = "Odd-denominator Taylor recurrence and guarded digit words. The positive cutoff j−⌊log₂ j⌋ visits every positive integer once or twice, repeating precisely at 2ᵏ−k for k > 0. Odd-lcm numerator states update by doubling and adding the entering atom on the enlarged denominator. Outward floors give word and weighted-count guards, including order-three tail-moment enclosures and integer-seam crossings. Prime-power poles follow the exact reduced residue sum described in Theorem 5.5 of W1-AB."

[[entry]]
id = "GF-352"
category = "limitation"
reason = "Protected odd residues permit every short cylinder. For the binary Taylor odd-state update at large cutoff m, all primes remaining protected through H = ⌊m/3⌋ shifts can retain their prescribed residues while the starting state realizes any binary word of length H. The generic Lean residue exclusion is an auxiliary identity; the same-state realization is written only."

[[entry]]
id = "GF-353"
category = "transfer_tool"
reason = "Finite and countable collective carry transfer. Collective floor carries transfer digits and digit mass on shifted windows. For absolutely summable signed components the sum of their signed fractional lifts is absolutely convergent at every fixed shift. If the scaled truncation error has size at most δ except on a fraction f of a window, the discrepancy error is at most 2δ+f and the mean phase error after signed seam correction is at most δ+f."

[[entry]]
id = "GF-354"
category = "cancellation_rationalization"
reason = "Weighted finite-ray reset classification. For a normalized weighted packet on axis h and each prime r dividing h, r-integrality of a completed diagonal k is tested by the r-adic cyclotomic sum of weighted reciprocal coefficients. With r-integral weights the cutoff is valuation at least k vᵣ(h). Arbitrary rational weights require the stated finite startup tests in addition to the vanishing sums. Positive conserving packets cover all binary prime rays q ≥ 5 and all sufficiently large ternary prime rays in the specified spreads."

[[entry]]
id = "GF-355"
category = "cancellation_rationalization"
reason = "Large-prime interference and rough-seed window budgets. For normalized spread ratio below the axis prime, q-integral weights and q > p^(d+1)−1, exact reset imposes the local q-residue cancellation at a prime seed q of offset d. Bounded denominator and weight catalogues give exact local constraints, with sharp zero-offset coverage ceilings 1/2 on the binary 3-axis, 1/3 on the ternary 5-axis and 1/5 on the ternary 7-axis. Rough-seed families admit explicit arrival, clearance and tail-window bounds, including the binary residual arrival profile."

[[entry]]
id = "GF-356"
category = "representation_synthesis"
reason = "Exact ternary zero-wrap reflection for a Stoneham core. The ternary native ray U₁ = 2/3 + 2α(3,5) has an exact rational reflection pairing and zero wrap at every positive shift. Its accumulated digit mass is N+O(1) along the complete-gap endpoints 5ʲ−1. Inherited Stoneham and affine results give full normality in radix 3."

[[entry]]
id = "GF-357"
category = "transfer_tool"
reason = "Minimal endpoint obligations for extending a digit law. Given order k, testing (b−1)² endpoint cells for each middle word of length k−1 is sufficient and linearly minimal for order k+1. In binary the tests may instead be the Walsh masks containing both endpoints. The written proof includes explicit boundary errors and finite-law realizations."

[[entry]]
id = "GF-358"
category = "representation_synthesis"
reason = "Irrational binary order lift by multiplication by five. There is an irrational real X of exact binary normality order two such that 5X has exact order three. The rational templates have numerators 1499 and 7495 over 2¹⁶−1, and the perturbation lies in the radix zero-orbit subgroup."

[[entry]]
id = "GF-359"
category = "representation_synthesis"
reason = "Sparse periodic templates give nonlinear exact-order lifts. Cyclic source and target templates of exact orders k and k+1 lift through sparse radix perturbations. Given suitable rational-affine template data, integer polynomials of every degree d ≥ 2 give irrational witnesses. Rational polynomial maps with suitable template constants cover every radix and source order."

[[entry]]
id = "GF-360"
category = "transfer_tool"
reason = "Narrow binary enclosures lose at most one transition. A closed enclosure of width less than 2^(−a−N−1) for x leaves at most one ambiguous binary transition among shifts a through a+N−1. The true count differs from the outward-floor certified count by at most one."

[[entry]]
id = "GF-361"
category = "target_constant"
reason = "Joint Machin and BBP certificate for 23 binary places of π. At four terms in both constructions, the intersection of the outward Machin and BBP rational boxes certifies 23 binary fractional places of π. Each individual box fails to certify 19 places at that truncation."

[[entry]]
id = "GF-362"
category = "transfer_tool"
reason = "Protected approximation windows and rational mean transfer. Reduced rational sections give guarded digit windows after radix clearing, with zero and reflection exclusions under explicit rational-grid hypotheses. Two exact boxes can be intersected before testing digits. For increasing, comparable prefix lengths and a vanishing scaled enclosure width, a positive lower rational mean distance to integers is equivalent to strict binary upper discrepancy."

[[entry]]
id = "GF-363"
category = "transfer_tool"
reason = "Exact ternary carry formula for the binary Stoneham number. At k ≥ 1 the reduced numerator of the kth α(2,3) prefix is 1 modulo 8 and modulo 3. For n ≥ k the radix-3 phase splits into the residue of the shifted numerator over 2^(3ᵏ) and the positively scaled tail, with the exact ternary word carry given by a floor difference."

[[entry]]
id = "GF-364"
category = "target_constant"
reason = "Density-one ternary Stoneham reproduction and a two-pair test. Stitch the ternary digits of the kth rational α(2,3) section on positions ⌊log₃ dₖ⌋+1 through ⌊log₃ dₖ₊₁⌋. The stitched sequence differs in o(N) digits through N and has the same fixed-word frequency behavior. Strict upper discrepancy holds exactly when the lower frequencies of pairs outside {00,22} and outside {11} are both positive, with D⁺ at most one minus the minimum of 1/30 and these two lower frequencies."

[[entry]]
id = "GF-365"
category = "target_constant"
reason = "Power-saving discrepancy in cross-radix Stoneham windows. For X = Σₖ≥1 1/(cᵏ b^(s gᵏ)), let λ = s maxₚ vₚ(b)/vₚ(B) over p dividing b, θ = s log_B b, and u be the part of c supported outside B. For coprime b and c, b,c,g ≥ 2, s ≥ 1 and every prime of b dividing B, 1 < u < g² and λ < gθ give D_N ≤ 1−ρ+O(N^(−η)(1+log N)²), where ρ = (gθ−λ)/((g−1)λ) and η = min(log_g u, 1−log_g u/2). For α(3,5) at B = 6, D⁺ ≤ (5/4)log₆2 < 1/2. For α(2,3) at B = 5·2ᵖ, p ≥ 2, D⁺ ≤ (3/2)log_B 5 < 1. Both have η = 1/2. Each radix-B word of length L has lower frequency at least ρ/Bᴸ and upper frequency at least (λρ/θ)/Bᴸ."

[[entry]]
id = "GF-366"
category = "target_constant"
reason = "One-sided factorial carry corridor for Erdős problem 68. Exact shifted and unshifted factorial tails constrain carry decisions and characterize rationality."

[[entry]]
id = "GF-367"
category = "target_constant"
reason = "Adjustable factorial lookahead characterizes rationality. For |bₙ| ≤ C, form S_H = Σ₂≤n≤H 1/(n!+bₙ), Y_H = S_H+Σ_H<n≤3H 1/n!, R_H = (2C+1)/((H!)²((H+1)²−1)), and Z_N = ⌊N! S_N⌋+1. For any κ ≥ 1 on an increasing schedule with limsup Nᵢ₊₁/Nᵢ < 2κ, rationality is equivalent to eventual |Y_H−Z_N/N!| ≤ R_H at H = ⌈κN⌉. An arbitrary schedule works with Hᵢ ≥ Nᵢ and 4 Nᵢ₊₁! R_Hᵢ < 1."

[[entry]]
id = "GF-368"
category = "representation_synthesis"
reason = "Full-support factorial sums with computable independent signs. There are computable, algebraically independent sums Σₙ≥2 1/(n!+bᵢ,ₙ), with each bᵢ,ₙ in {−1,1}, equal to −1 away from nⱼ = 2^(2^(j−1)) and any prescribed finite prefixes for finitely many rows. Distinct constructed values have Liouville differences and the transcendental examples are dense in the sign-family value set."

[[entry]]
id = "GF-369"
category = "transfer_tool"
reason = "Signed factorial perturbation decoding and separation. For bounded integer shifts, rounding −(n!)² times the signed reciprocal-correction tail determines the next shift once n is sufficiently large. First disagreement gives separation at least 2/(9(n!)²) for large n. The value set at each fixed bound has Hausdorff dimension zero. Infinite disagreements on the specified sparse schedules give Liouville differences."

[[entry]]
id = "GF-370"
category = "target_constant"
reason = "Ternary lifting and lag constraints for powers of two. For every k ≥ 0, among n, n+2·3ᵏ and n+4·3ᵏ one power of two has digit 2 at ternary place k+1, counting the units place as zero. If 2ⁿ uses only 0 and 1, then 2^(n+2) does so exactly when the ternary word of 2ⁿ has no adjacent ones."

[[entry]]
id = "GF-371"
category = "target_constant"
reason = "Exhaustive ternary exclusion through exponent one hundred thousand. For 0 ≤ n ≤ 100000, exactly n in {0,2,8} have no digit 2 in the ternary expansion of 2ⁿ. Depth eleven leaves 1024 residue classes modulo 118098 before full-integer testing."

[[entry]]
id = "GF-372"
category = "representation_synthesis"
reason = "Elementary colored partition banks and positive dyadic deadlines. For the original positive atoms 1/(n2ⁿ), jointly quantized colored subset-sum banks reduce the maximum helper cofactor to O((log p)⁶ log log p). There is one partition of all native atoms into finite dyadic groups whose groups meeting the first N close by O(N(log N)⁶(log log N)⁴)."

[[entry]]
id = "GF-373"
category = "representation_synthesis"
reason = "Factorial Lambert periods have computable word frequencies. For b ≥ 2 the factorial-period Lambert sum Σₙ≥3 1/(b^(n!)−1) is Liouville transcendental and has computable limiting frequencies for all fixed words. Integer prefix blocks evolve by repeated copies of the preceding block with one terminal digit update and a computable error. In binary the ones frequency is strictly between 173/1000 and 175/1000."

[[entry]]
id = "GF-374"
category = "limitation"
reason = "A fixed-pole and lattice-truncation obstruction for problem 68. For n!−1, a prime p has active terms only at n < p. At p = 5 only n = 3 contributes, so the native positive atoms cannot be partitioned into finite dyadic packets. In the positive geometric expansion of the same reciprocals, even retaining every term whose denominator divides N! leaves a tail that diverges in factorial lattice units."

[[entry]]
id = "GF-375"
category = "limitation"
reason = "Ordered flux in completed binary Lambert carries. Exact weighted boundary flux gives the true floor carries for the stated ordinary and squarefree Lambert sources. For each finite short-window width W there are positive bounded-displacement periodic constructions with matching flux, raw and displacement window laws and all unweighted block-sum laws, but carry means 7/8 and 1/8."

[[entry]]
id = "GF-376"
category = "target_constant"
reason = "Sharper strict upper discrepancy for ordinary E(4). In binary the ordinary Lambert value E(4) has D⁺ ≤ 40323763451149019791161558151/46137344000000000000000000000 ≤ 0.8739940350954971. Its lower and upper asymptotic one-frequencies lie between 0.023688991226154 and 0.669557212045131."

[[entry]]
id = "GF-377"
category = "limitation"
reason = "Signed scalar recoding and phase-blind spectral obstruction. The mean of the binary phase gives digit balance by telescoping, and the sawtooth Fejér projection gives the same test for stationary cluster laws without an atom at zero. Reflected periodic orbits of 1/7 and 6/7 agree in every Fourier modulus and real part, yet their one-means are 1/3 and 2/3. The seven-unit negative octal packet has the stated binary popcount and source-density budget. At stretch k and length parameter at least L the source-disjoint full-packet binary credit is at most 1/(4k(L+4)) per column."

[[entry]]
id = "GF-378"
category = "limitation"
reason = "Identical local transport data at collision rates zero and one. For each W ≥ 1, two stationary binary transport laws have the same transport, flux and raw joint laws on any set of at most W columns and the same unweighted sum law at every width. Their packed raw collision-entropy rates are zero and one."

[[entry]]
id = "GF-379"
category = "representation_synthesis"
reason = "Polynomial-phase orders in quadratic and ternary cubic cases. For a binary phase quadratic with irrational leading coefficient α and τ = {4α}, the exact order is four at τ = 1/√12 and 1−1/√12, and three otherwise. Ternary cubics with irrational leading coefficient have exact order four. Rational higher coefficients can be handled by a finite progression mixture over the highest irrational degree. Interleaved rationally independent rotations also realize every fixed exact order."

[[entry]]
id = "GF-380"
category = "representation_synthesis"
reason = "Exact prime-radix orders for an infinite polynomial degree family. For odd prime p and s ≥ 1 with s+1 dividing p−1, a degree d = ps phase with irrational leading coefficient has exact radix-p order d+(d+1)/(s+1)−1. In particular degree p has exact order (3p−1)/2."

[[entry]]
id = "GF-381"
category = "representation_synthesis"
reason = "Rational discrepancy for oriented mixed-clock laws. For the mixed-clock laws with rational site masses, even when the zero-site split is algebraic and irrational, the full discrepancy limit is the rational spread of the one-sided CDF grid deviations. Shifting the signed deviations by the split changes neither their spread nor the limit."

[[entry]]
id = "GF-382"
category = "target_constant"
reason = "Theta order-one exclusion for a family of stable cores. For the fixed undilated θ series φ(−1/2), every denominator whose GF-333 stable core is that of 5m for m dividing 2³⁵−1 gives exact binary order one. Adjoining arbitrary powers of two preserves the result. A repetition valuation test also excludes order three when the count is forced to have valuation above the uniform target."

[[entry]]
id = "GF-383"
category = "target_constant"
reason = "Euler cube quotient orders and an Euler-square discrepancy rate. For the binary denominator-three Euler cube with a nonzero integer polynomial differential operator P of positive leading coefficient, the two-word law is (1/2,0,0,1/2) when 3 divides P(0), and (1/6,5/12,5/12,0) otherwise. For the actual binary Euler square, 1−D_N = O(log log N/(log N)^(3/4))."

[[entry]]
id = "GF-384"
category = "representation_synthesis"
reason = "Greedy Lambert reflection and kernel-verified simple nonnormality. For strictly increasing a with a₀ ≥ 2 and aⱼ dividing aⱼ₊₁, the real Lambert sum Σⱼ≥0 1/(b^aⱼ−1) has the kernel greedy-prefix, zero-carry reflection and digit-recursion identities in radix b ≥ 2. The sum fails simple normality if b ≥ 3 or a₀ ≥ 3."

[[entry]]
id = "GF-385"
category = "representation_synthesis"
reason = "Strict-chain Lambert word laws and simple nonnormality in every radix. For b ≥ 2 and every strict divisibility chain beginning at a₁ ≥ 2, the reciprocal Lambert sum has exact computable word frequencies and fails simple normality in the defining radix. The ordinary reciprocal chain limit is atomless, has convergent positive extreme discrepancy strictly below one, and has exact arbitrary-prefix counts and O_L(log N) word-count error. The orbit-law and discrepancy convergence also extend to the stated nonconstant integral polynomial weights on the ruler function."

[[entry]]
id = "GF-386"
category = "representation_synthesis"
reason = "Collapsed Stern and Gould clocks and aligned Kempner limit segments. In the specified base-four modulus-five clock with parity weights, Stern and Gould have limiting discrepancies 7/30 and 1/2. For geometric Kempner clocks in aligned power radices the exact cluster measures are the line segments between consecutive vectors on the eventual finite state cycle."

[[entry]]
id = "GF-387"
category = "target_constant"
reason = "Outward 27-digit reciprocal Fermat discrepancy replay. The common limit D⁻ = D⁺ for the binary reciprocal Fermat constant lies in [0.211806683357029269532497753, 0.211806683357029269532497755]. Exact arithmetic evaluates the residue and prefix enclosure for the corresponding reflected chain."

[[entry]]
id = "GF-388"
category = "representation_synthesis"
reason = "Three infinite families of dyadic Stoneham retention degrees. For every odd radix b ≥ 3, every r ≥ 0 and p in {1103,2089,178481}, rational polynomials of degree 3pʳ evaluated at α(b,2) are normal in radix b. Two cyclic subgroup conditions characterize the required cubic mass nonvanishing throughout the dyadic octave."

[[entry]]
id = "GF-389"
category = "representation_synthesis"
reason = "Finite-cycle rational Markov discrepancy and exact-order disjunctivity. For a rational finite-state radix Markov law whose positive probabilities are at least 1/b and with no deterministic cycle in the positive-probability graph, a finite Bellman certificate gives rational limiting extreme discrepancy. In every radix b ≥ 2 and at each k ≥ 2 there is a computable disjunctive real of exact order k with such a rational discrepancy."

[[entry]]
id = "GF-390"
category = "limitation"
reason = "Irrational Bernoulli discrepancy maximizers and effective enclosures. For rational binary Bernoulli zero-weight 1/2 < p < 1, the unique maximizer of F(x)−x is irrational. It is generated by the slope threshold 4p(1−p). After m maximizing digits, the limiting discrepancy has a rational enclosure of width at most 2⁻ᵐ. Every attaining interval uses an irrational endpoint."

[[entry]]
id = "GF-391"
category = "limitation"
reason = "Borel completeness of binary discrepancy classes. On binary digit space {D⁺ < 1} and {D⁻ > 0} are Σ⁰₂-complete, and K₂ = {D_N → 1} is Π⁰₃-complete under continuous reductions. Computable reductions admit non-eventually-constant outputs. Every strict threshold {D⁺ < c} for 0 < c ≤ 1 is Σ⁰₂-hard."

[[entry]]
id = "GF-392"
category = "limitation"
reason = "Effective limits of discrepancy on valid digit-program indices. On the promise of total binary-output programs, the strict-gap predicates are Σ⁰₂-complete and K₂ is Π⁰₃-complete, with no Σ⁰₃ separator for K₂. No uniform limit computation of D⁺ works on values {2/3,1}, and none of D⁻ works on {0,2/3}."

[[entry]]
id = "GF-393"
category = "not_presently_relevant"
reason = "Replayable arithmetic discovery interfaces and bounded adapters. The shared skill, catalogue and API, Explorer, bounded proof-driven adapters and read-only agent workflow were exercised by the documented finite fixtures. Replay binds checker and input provenance, with unavailable or unevaluated states represented explicitly."

[[entry]]
id = "GF-394"
category = "target_constant"
reason = "Production theta census at a fixed half-period cap. The 2048 odd inputs from 1000001 through 1004095 were enumerated. At half-period cap 200000, 2046 recorded exact tables have order one via the cited transfer, and d = 1001155 and 1001755 were unevaluated in that production census."

[[entry]]
id = "GF-395"
category = "transfer_tool"
reason = "Walsh cancellation for Stoneham and stationary exact-order models. For the binary Stoneham α(2,3), each nonempty fixed width-w Walsh sum through N is O_w(N^(15/16)), with exact odd-mask cancellation on complete rational periods. Reflection, increment clocks and polynomial phases give explicit cancellations and remaining endpoint obstructions."

[[entry]]
id = "GF-396"
category = "target_constant"
reason = "Full-clearance Stoneham zero windows with discrepancy lower bounds. In the Stoneham-type setting of W1-O1, when every prime of bc divides B and λ < gθ, the lower and upper 0ᴸ frequencies are at least ρ and σ for every fixed L, where ρ = (gθ−λ)/((g−1)λ) and σ = (gθ−λ)/((g−1)θ). Hence D⁻ ≥ ρ, D⁺ ≥ σ and simple nonnormality follows if σ > 1/B."

[[entry]]
id = "GF-397"
category = "representation_synthesis"
reason = "Native logarithm rays and nonnormal fixed reset packets. Primary-prime stripping gives exact common-cutoff native logarithm partitions in radices 2 and 3. Every single ray is normal in its defining radix. The ternary smooth remainder on the stated seeds has D⁺ ≤ 5/6. In contrast, each fixed-scale positive reset packet with the specified exact reset and whole-layer gap is nonnormal."

[[entry]]
id = "GF-398"
category = "representation_synthesis"
reason = "Absorbing cuts for positively perturbed factorial sums. If dₙ ≥ n!/2 and all d₂ through d_N divide N! at arbitrarily large N, then Σₙ≥2 1/dₙ is irrational. A computable factorial-minus-indicator example with perturbation set of upper natural density one meets this condition and has factorial-digit one frequency tending to one along selected prefixes."

[[entry]]
id = "GF-399"
category = "limitation"
reason = "Common-bound Weyl differencing cannot improve its supplied saving. For a doubling orbit and lag k, the correlation at frequency h is the shortened Weyl sum at h(2ᵏ−1), up to conjugation. The absolute-value van der Corput substitution of one shared bound ε yields a limiting squared bound ε+(1−ε)/H ≥ ε². The doubling relation itself admits the fixed orbit at zero."

[[entry]]
id = "GF-400"
category = "limitation"
reason = "Transfer mixing does not resolve a prescribed cylinder before its depth. The binary Perron–Frobenius operator halves periodic variation. A uniform density on one depth-N cylinder nevertheless has height 2^(N−n) on its image after n < N steps, giving exact essential sup-norm error 2^(N−n)−1. It becomes uniform at n = N."

[[entry]]
id = "GF-401"
category = "limitation"
reason = "Run-length constraints force only logarithmic transition order. If successive transition positions obey pᵢ₊₁ ≤ νpᵢ+C with ν > 1, then T(N) ≥ log_ν N−O(1). The word with ones only at powers of three satisfies such a bound with ν = 3, has Θ(log N) transitions and has maximal binary upper discrepancy."
```

<!-- new-graph -->
```json
{
  "hypotheses": [
    {
      "id": "H-P45-LN2-Z",
      "kind": "hypothesis",
      "status": "open",
      "label": "Constant-block escape for ln 2",
      "statement": "Show that the upper density of constant k-blocks of the binary logarithm tends to zero with k.",
      "registry_ids": [
        "GF-350"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ]
    },
    {
      "id": "H-P45-LN2-CARRY",
      "kind": "hypothesis",
      "status": "open",
      "label": "Signed collective balance for ln 2",
      "statement": "Prove convergence to zero of the native binary aggregate phase defect, or supply the specified threshold bounds.",
      "registry_ids": [
        "GF-353",
        "GF-397"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ]
    },
    {
      "id": "H-P45-STONEHAM-PAIR",
      "kind": "hypothesis",
      "status": "open",
      "label": "Positive lower ternary defect-pair frequencies",
      "statement": "Prove that the stitched orbit has positive lower density of pairs outside {00,22} and outside {11}.",
      "registry_ids": [
        "GF-364"
      ],
      "expansion_ids": [
        "EA-33"
      ],
      "benchmarks": []
    },
    {
      "id": "H-P45-FACTORIAL-FAIL",
      "kind": "hypothesis",
      "status": "open",
      "label": "Infinitely many native factorial corridor failures",
      "statement": "Find an admissible schedule with infinitely many failed finite lookahead tests for the all-minus-one shift.",
      "registry_ids": [
        "GF-366",
        "GF-367"
      ],
      "expansion_ids": [],
      "benchmarks": []
    },
    {
      "id": "H-P45-CHAIN-BINARY-TWO",
      "kind": "hypothesis",
      "status": "established",
      "label": "Written digit bias in the binary first-period-two chain",
      "statement": "Candidate L v2 proves the additional binary a₁ = 2 case with the one-frequency at least 1/2+37/(225a₅).",
      "registry_ids": [
        "GF-385"
      ],
      "expansion_ids": [],
      "benchmarks": []
    }
  ],
  "edges": [
    {
      "id": "E-0543",
      "source": "EA-01",
      "target": "TT-P45-347",
      "edge_type": "exact_identity",
      "property": "any",
      "source_ids": [
        "GF-347"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "Native Taylor marks with the stated lookahead encode both signed wrap durations."
    },
    {
      "id": "E-0544",
      "source": "EA-01",
      "target": "TT-P45-348",
      "edge_type": "asymptotic_comparison",
      "property": "effective_rate",
      "source_ids": [
        "GF-348"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "The actual logarithm has the squared-logarithmic unwrapped-position lower bound."
    },
    {
      "id": "E-0545",
      "source": "TT-P45-347",
      "target": "TT-P45-349",
      "edge_type": "exact_identity",
      "property": "word_frequency",
      "source_ids": [
        "GF-347",
        "GF-349"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "The signed duration ledger supplies the carry correction in the forced digit mass."
    },
    {
      "id": "E-0546",
      "source": "EA-01",
      "target": "TT-P45-351",
      "edge_type": "exact_identity",
      "property": "any",
      "source_ids": [
        "GF-351"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "Native Taylor states use the odd-denominator recurrence and guarded floor range."
    },
    {
      "id": "E-0547",
      "source": "EA-01",
      "target": "TT-P45-350",
      "edge_type": "conditional_implication",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-350"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-P45-LN2-Z"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "The binary constant-block escape estimate would give the full logarithm strict upper discrepancy."
    },
    {
      "id": "E-0548",
      "source": "EA-01",
      "target": "TT-P45-353",
      "edge_type": "conditional_implication",
      "property": "simple_normality",
      "source_ids": [
        "GF-353",
        "GF-397"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-P45-LN2-CARRY"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "The full binary logarithm balance can use the signed collective carry mean."
    },
    {
      "id": "E-0549",
      "source": "TT-P45-397",
      "target": "TT-P45-356",
      "edge_type": "exact_identity",
      "property": "any",
      "source_ids": [
        "GF-356",
        "GF-397"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The isolated seed-one ternary component is the exact zero-wrap model."
    },
    {
      "id": "E-0550",
      "source": "EA-04",
      "target": "TT-P45-361",
      "edge_type": "exact_identity",
      "property": "any",
      "source_ids": [
        "GF-361"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Finite certificate",
      "description": "Intersecting the BBP and independent Machin boxes certifies the 23-bit fractional prefix."
    },
    {
      "id": "E-0551",
      "source": "EA-33",
      "target": "TT-P45-363",
      "edge_type": "exact_identity",
      "property": "any",
      "source_ids": [
        "GF-363"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Kernel-verified",
      "description": "Stoneham prefix residues and the scaled positive tail give the actual ternary phase."
    },
    {
      "id": "E-0552",
      "source": "EA-33",
      "target": "TT-P45-364",
      "edge_type": "conditional_implication",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-364"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-P45-STONEHAM-PAIR"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "The two stitched ternary defect-pair frequencies must both be positive in lower limit."
    },
    {
      "id": "E-0553",
      "source": "EA-33",
      "target": "TT-P45-365",
      "edge_type": "sufficient_implication",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-365"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "For the radices 5·2ᵖ with p ≥ 2, the theorem gives a strict upper bound with a power-saving error."
    },
    {
      "id": "E-0554",
      "source": "EA-33",
      "target": "TT-P45-396",
      "edge_type": "sufficient_implication",
      "property": "nonnormality",
      "source_ids": [
        "GF-396"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "In radix 6 the fully cleared binary Stoneham sections force positive lower discrepancy."
    },
    {
      "id": "E-0555",
      "source": "TT-P45-366",
      "target": "TT-P45-367",
      "edge_type": "distributional_equivalence",
      "property": "irrationality",
      "source_ids": [
        "GF-366",
        "GF-367"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "On the native all-minus-one shift, the eventual signed lookahead test characterizes rationality."
    },
    {
      "id": "E-0556",
      "source": "TT-P45-366",
      "target": "H-P45-FACTORIAL-FAIL",
      "edge_type": "conditional_implication",
      "property": "irrationality",
      "source_ids": [
        "GF-366",
        "GF-367"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-P45-FACTORIAL-FAIL"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "Infinitely many lookahead failures on an admissible schedule would settle the literal factorial-minus-one sum."
    },
    {
      "id": "E-0557",
      "source": "TT-P45-385",
      "target": "TT-P45-384",
      "edge_type": "sufficient_implication",
      "property": "simple_nonnormality",
      "source_ids": [
        "GF-384",
        "GF-385"
      ],
      "required_hypotheses": [
        "H-P45-CHAIN-BINARY-TWO"
      ],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "The kernel covers the other cases and the binary first-period-two case uses a written deduction."
    },
    {
      "id": "E-0558",
      "source": "TT-P45-385",
      "target": "TT-P45-387",
      "edge_type": "asymptotic_comparison",
      "property": "effective_rate",
      "source_ids": [
        "GF-385",
        "GF-387"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Finite certificate",
      "description": "For the binary geometric chain, convergence and reflection justify the finite reciprocal Fermat enclosure."
    },
    {
      "id": "E-0559",
      "source": "TT-P45-379",
      "target": "TT-P45-380",
      "edge_type": "asymptotic_comparison",
      "property": "word_frequency",
      "source_ids": [
        "GF-379",
        "GF-380"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The odd-prime family recovers exact ternary cubic order four and treats higher degrees."
    },
    {
      "id": "E-0560",
      "source": "TT-P45-388",
      "target": "T-N-STONEHAM-POLY",
      "edge_type": "sufficient_implication",
      "property": "normality",
      "source_ids": [
        "GF-388"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The three stated cubic descent families satisfy the polynomial retention template."
    },
    {
      "id": "E-0561",
      "source": "TT-P45-389",
      "target": "T-X-DISC-SPECTRUM",
      "edge_type": "asymptotic_comparison",
      "property": "word_frequency",
      "source_ids": [
        "GF-389"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "The finite Markov law has rational extreme discrepancy and realizes new explicit exact finite orders."
    },
    {
      "id": "E-0562",
      "source": "TT-P45-392",
      "target": "TT-P45-391",
      "edge_type": "asymptotic_comparison",
      "property": "any",
      "source_ids": [
        "GF-391",
        "GF-392"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The computable continuous reductions provide the corresponding valid-index hardness reductions."
    },
    {
      "id": "E-0563",
      "source": "K-E4",
      "target": "TT-P45-376",
      "edge_type": "sufficient_implication",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-376"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The rational carry-and-arc analysis improves the ordinary binary E(4) upper bound."
    },
    {
      "id": "E-0564",
      "source": "TT-P45-394",
      "target": "TT-P45-382",
      "edge_type": "asymptotic_comparison",
      "property": "any",
      "source_ids": [
        "GF-382",
        "GF-394"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Finite certificate",
      "description": "Both records concern exact order-one certificates in the undilated theta model. The production window and the stable-core theorem have separate scopes."
    }
  ],
  "obstruction_edges": [
    {
      "id": "E-0565",
      "source": "BA-160",
      "target": "TT-P45-352",
      "property": "word_frequency"
    },
    {
      "id": "E-0566",
      "source": "BA-161",
      "target": "TT-P45-399",
      "property": "effective_rate"
    },
    {
      "id": "E-0567",
      "source": "BA-162",
      "target": "TT-P45-400",
      "property": "effective_rate"
    },
    {
      "id": "E-0568",
      "source": "BA-163",
      "target": "TT-P45-401",
      "property": "transition_density"
    },
    {
      "id": "E-0569",
      "source": "BA-164",
      "target": "TT-P45-348",
      "property": "discrepancy_lt1"
    },
    {
      "id": "E-0570",
      "source": "BA-165",
      "target": "TT-P45-355",
      "property": "any"
    },
    {
      "id": "E-0571",
      "source": "BA-166",
      "target": "TT-P45-353",
      "property": "normality"
    },
    {
      "id": "E-0572",
      "source": "BA-167",
      "target": "TT-P45-362",
      "property": "transition_density"
    },
    {
      "id": "E-0573",
      "source": "BA-168",
      "target": "TT-P45-364",
      "property": "normality"
    },
    {
      "id": "E-0574",
      "source": "BA-169",
      "target": "TT-P45-396",
      "property": "denominator_rate"
    },
    {
      "id": "E-0575",
      "source": "BA-170",
      "target": "TT-P45-374",
      "property": "irrationality"
    },
    {
      "id": "E-0576",
      "source": "BA-171",
      "target": "TT-P45-374",
      "property": "irrationality"
    },
    {
      "id": "E-0577",
      "source": "BA-172",
      "target": "TT-P45-369",
      "property": "irrationality"
    },
    {
      "id": "E-0578",
      "source": "BA-173",
      "target": "TT-P45-370",
      "property": "any"
    },
    {
      "id": "E-0579",
      "source": "BA-174",
      "target": "TT-P45-372",
      "property": "effective_rate"
    },
    {
      "id": "E-0580",
      "source": "BA-175",
      "target": "TT-P45-375",
      "property": "simple_normality"
    },
    {
      "id": "E-0581",
      "source": "BA-176",
      "target": "TT-P45-377",
      "property": "simple_normality"
    },
    {
      "id": "E-0582",
      "source": "BA-177",
      "target": "TT-P45-377",
      "property": "simple_normality"
    },
    {
      "id": "E-0583",
      "source": "BA-178",
      "target": "TT-P45-378",
      "property": "entropy_rate"
    },
    {
      "id": "E-0584",
      "source": "BA-179",
      "target": "TT-P45-382",
      "property": "word_frequency"
    },
    {
      "id": "E-0585",
      "source": "BA-180",
      "target": "TT-P45-390",
      "property": "discrepancy_lt1"
    },
    {
      "id": "E-0586",
      "source": "BA-181",
      "target": "TT-P45-391",
      "property": "discrepancy_lt1"
    },
    {
      "id": "E-0587",
      "source": "BA-182",
      "target": "TT-P45-392",
      "property": "any"
    },
    {
      "id": "E-0588",
      "source": "BA-183",
      "target": "TT-P45-392",
      "property": "discrepancy_lt1"
    },
    {
      "id": "E-0589",
      "source": "BA-184",
      "target": "TT-P45-359",
      "property": "word_frequency"
    }
  ]
}
```

## Apply and verify

The following stdlib Python block applies the proposed records from the repository root. It intentionally updates only the source data, the barrier meta enum in its schema, the Phase 38 validator count and the discovery module's topic. Apply it in the integration checkout. It changes eight tracked source files prior to generated output. Keep the prose README survey and the theorem index work in that integration step.

```python
from pathlib import Path
import json
import re
import tomllib

root = Path.cwd()
blueprint = root / "notes/phase45/w4-synthesis-registry-blueprint-sol.md"
source = blueprint.read_text(encoding="utf-8")
changes = {}

def block(name, language):
    opener = f"<!-- {name} -->\n" + chr(96) * 3 + language + "\n"
    return source.split(opener, 1)[1].split("\n" + chr(96) * 3, 1)[0] + "\n"

def read(path):
    return changes.get(path, (root / path).read_text(encoding="utf-8"))

def literal(value):
    return json.dumps(value, ensure_ascii=False)

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return text.replace(old, new, 1)

def set_field(table, key, value):
    line = rf"(?m)^{re.escape(key)} = [^\n]*\n"
    replacement = "" if value is None else f"{key} = {literal(value)}\n"
    updated, count = re.subn(line, lambda _: replacement, table)
    if count != 1:
        raise ValueError(f"Expected a single-line field {key}")
    return updated

def edit_table(text, kind, key, patch):
    tables = text.split(f"[[{kind}]]\n")
    matching = [i for i, table in enumerate(tables)
                if table.startswith(f'id = "{key}"\n')]
    if len(matching) != 1:
        raise ValueError(f"Expected exactly one {key}")
    i = matching[0]
    for field, value in patch.items():
        tables[i] = set_field(tables[i], field, value)
    return f"[[{kind}]]\n".join(tables)

def append_records(path, fragment):
    changes[path] = read(path).rstrip() + "\n\n" + fragment

registry = "docs/registry/GF.toml"
atlas = "docs/atlas/barriers.toml"
coverage = "notes/phase38/coverage-manifest.toml"
graph_path = "notes/phase38/representation-graph.json"
problems = "docs/benchmarks/open-problems.toml"
assert tomllib.loads(read(registry))["result"][-1]["id"] == "GF-346"
assert tomllib.loads(read(atlas))["barrier"][-1]["id"] == "BA-159"

stage = json.loads(block("stage-zero", "json"))
for key, fields in stage.items():
    path, kind = (registry, "result") if key.startswith("GF-") else (atlas, "barrier")
    if "add_proof" in fields:
        record = next(r for r in tomllib.loads(read(path))[kind] if r["id"] == key)
        fields["proof"] = [*record["proof"], fields.pop("add_proof")]
    changes[path] = edit_table(read(path), kind, key, fields)

legacy_difference = " " + chr(92) * 2 + " "
assert read(registry).count(legacy_difference) == 6
changes[registry] = read(registry).replace(legacy_difference, " ∖ ")
results_toml = block("new-results", "toml")
barriers_toml = block("new-barriers", "toml")
assert chr(92) not in results_toml and chr(92) not in barriers_toml
results = tomllib.loads(results_toml)["result"]
barriers = tomllib.loads(barriers_toml)["barrier"]
assert [r["id"] for r in results] == [f"GF-{i}" for i in range(347, 402)]
assert [r["id"] for r in barriers] == [f"BA-{i}" for i in range(160, 185)]
append_records(registry, results_toml)
changes[atlas] = set_field(set_field(read(atlas), "status_as_of", "Phase 45"), "record_count", 184)
append_records(atlas, barriers_toml)
assert all(chr(92) not in changes[path] for path in (registry, atlas))
schema = "docs/atlas/BARRIERS_SCHEMA.md"
changes[schema] = replace_once(read(schema), '| `Phase 44` | The research phase', '| `Phase 45` | The research phase')

for entry in json.loads(block("open-problems", "json")):
    key = entry["id"]
    original = next(p for p in tomllib.loads(read(problems))["problem"] if p["id"] == key)
    assert original["project_status"] == entry["project_status"]
    patch = {}
    for field in ("registry_ids", "barrier_ids", "notes", "manuscripts"):
        assert not set(original[field]).intersection(entry[field])
        if entry[field]:
            patch[field] = original[field] + entry[field]
    progress = original["internal_progress"]
    for obsolete in entry.get("remove", []):
        progress = replace_once(progress, obsolete, "")
    patch["internal_progress"] = " ".join((" ".join(progress.split()), entry["append"])).strip()
    if "internal_evidence" in entry:
        patch["internal_evidence"] = entry["internal_evidence"]
    changes[problems] = edit_table(read(problems), "problem", key, patch)

for key, value in tomllib.loads(block("inventory-totals", "toml")).items():
    changes[coverage] = set_field(read(coverage), key, value)
append_records(coverage, block("new-inventory", "toml"))
validator = "scripts/phase38_validate_inventory.py"
changes[validator] = replace_once(
    read(validator),
    '    if len(reg) != 526:\n        err("registry holds %d results; the Phase 44 inventory expects 526" % len(reg))',
    '    if len(reg) != 581:\n        err("registry holds %d results; the Phase 45 inventory expects 581" % len(reg))',
)
topics = "docs/data/topics.toml"
changes[topics] = replace_once(
    read(topics), '  "IntrinsicDiscovery", "ArithmeticBalance",\n',
    '  "IntrinsicDiscovery", "ArithmeticBalance", "DiscoveryIntegration",\n',
)

graph = json.loads(read(graph_path))
assert len(graph["nodes"]) == 477 and len(graph["edges"]) == 542
assert graph["edges"][-1]["id"] == "E-0542"
package = json.loads(block("new-graph", "json"))
patched_results = {r["id"]: r for r in tomllib.loads(changes[registry])["result"]}
by_node = {n["id"]: n for n in graph["nodes"]}
for i in (303, 308, 312):
    by_node[f"TT-P44-{i}"]["statement"] = patched_results[f"GF-{i}"]["statement"]
by_edge = {e["id"]: e for e in graph["edges"]}
by_edge["E-0527"]["evidence_level"] = "Paper proof"
for result in results:
    graph["nodes"].append({
        "id": "TT-P45-" + result["id"].split("-")[1],
        "kind": "transfer_theorem",
        "label": result["title"],
        "registry_ids": [result["id"]],
        "statement": result["statement"],
    })
by_barrier = {b["id"]: b for b in barriers}
for item in barriers:
    graph["nodes"].append({
        "id": item["id"], "kind": "barrier", "atlas_id": item["id"],
        "label": item["name"], "registry_ids": item["registry_ids"],
        "expansion_ids": item["expansion_ids"], "benchmarks": item["benchmarks"],
        "statement": item["statement"],
    })
graph["nodes"].extend(package["hypotheses"])
graph["edges"].extend(package["edges"])
for edge in package["obstruction_edges"]:
    item = by_barrier[edge["source"]]
    graph["edges"].append({
        **edge, "edge_type": "obstruction",
        "source_ids": [*item["registry_ids"], item["id"]],
        "required_hypotheses": [], "missing_hypotheses": [],
        "status": "blocked", "evidence_level": item["evidence_level"],
        "description": item["name"], "blocked_property": item["target_property"],
    })
assert len({n["id"] for n in graph["nodes"]}) == len(graph["nodes"]) == 562
assert [e["id"] for e in graph["edges"]] == [f"E-{i:04d}" for i in range(1, 590)]
changes[graph_path] = json.dumps(graph, ensure_ascii=False, indent=2) + "\n"

for path, text in changes.items():
    (root / path).write_text(text, encoding="utf-8")
print(f"Applied Phase 45 data to {len(changes)} files.")

```

On Hail, after the Lean docstring repair is integrated, run the full Lean build and the theorem index generation before the portal build. The module belongs under the existing discrepancy topic. The audit should still report 61 authored theorems, seven definitions and four generated equations, and the module should pass kernel replay.

```sh
lake build
lake env lean Audit.lean
lake env leanchecker NormalityChecker.DiscoveryIntegration
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/figures/build.py
python3 scripts/portal.py build
python3 scripts/portal.py check --strict
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/phase38_validate_inventory.py
python3 -B scripts/open_problems.py check
git diff --exit-code -- docs/benchmarks/classical-constants.toml docs/benchmarks/arithmetic-families.toml
git diff --check
```

The portal strict flag also checks manuscript file contracts, figures and links. Regenerate the dependency-map data after the new Lean import. The barrier and representation validators are separate commands. Regenerate the portal before checking its derived files. Before publication, update the README survey to cover the new result families and link the theorem statements to the written proofs. Check narrow-width rendered math for any new README formula.

## Blueprint validation

The application block was run in an isolated Hail checkout with the Lean source from `31b2dbb`. The full Lean build completed 8,876 jobs. `Audit.lean` and `leanchecker` passed, and the regenerated theorem index contained 3,112 named public theorems and lemmas. After figure and portal regeneration, the strict portal check verified 581 results, and the inventory check covered all 581 results, 184 barriers and 45 expansions in the 562-node, 589-edge graph. The barrier verifier reported 13,613 exact assertions with zero failures. The open-problem check passed for all 12 cards, both benchmark roster files were byte-for-byte unchanged, and `git diff --check` passed. These checks verify the integration data and Lean declarations at their stated scope.
