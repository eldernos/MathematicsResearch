# Phase 46 Wave IV synthesis and registry integration blueprint

Integrate from `43f65841a75375bf73e9c6879d45400633bd1a2e` on `research/phase-46-digit-recurrence`. Reservations are GF-402–GF-441 and BA-185–BA-215. The two execution tracks start at the same pin plus this blueprint. Cross-provider AI review is not independent human peer review.

The research sources are the repaired Wave I–III notes cited with their records. [S0 reconstruction](s0-audit-phase45-sol.md) repairs the interpretation of the Phase 45 chain theorem. [Track L1](w1-l1-lean-stoneham-sol.md), [Track L2](w1-l2-lean-consolidation-sol.md) and [R5](r5-review-lean-sonnet.md) set the kernel boundary. [P1](w1-p1-manuscripts-sonnet.md) and [R7](r7-review-p1-manuscripts-sol.md) supply manuscript scope and attribution. [P2](w1-p2-benchmarks-glossary-site-sonnet.md) and [R2](r2-review-p2-w2-sol.md) supply the benchmark and site baseline. [W2 replay](w2-t234-occurrence-adapters-sol.md) and [R6](r6-review-t234-sonnet.md) supply finite adapter evidence, including claimed-versus-computed coverage. The [R1](r1-review-abcdew1-sonnet.md), [R3](r3-review-fgos0-sonnet.md), [R4](r4-review-aalt-sol.md) and [R8](r8-review-w3-sonnet.md) findings govern the repaired mathematical scopes below.

## 1. Existing registry entries

Use the actual [registry schema](../../docs/registry/SCHEMA.md). In `[[result]]` the proof paths are `proof`, the theorem citations are `lean`, and classification is one existing `topic`. The GF schema has no `tags`, `notes`, `evidence` or `lean_declarations` field. `lean_declarations` is the formalization coverage field. Machine statuses `lean`, `lean+paper`, `paper` and `computation` correspond to Kernel-verified, Lean-supported paper proof, Paper proof and Finite certificate. For a proved implication using an unverified arithmetic hypothesis, use `status = "paper"` for the written implication and start `scope` with `Conditional.` Keep its target conclusion Conditional in prose and its external premise under `inputs`. An Open question or an External input alone gets no new GF entry.

Replace the scalar fields shown below inside their existing records. Append only the listed proof and related paths, preserving existing ones. Use the theorem-only Lean arrays defined in §4. The existing GF-365 statement stays verbatim. GF-384 keeps machine status `lean` and extends its theorem scope to all strict chains.

### GF-385 · Lean-supported paper proof

```toml
status = "lean+paper"
statement = "For b ≥ 2 and every strict divisibility chain beginning at a₁ ≥ 2, the reciprocal Lambert sum has exact limiting word-frequency formulas and fails simple normality in the defining radix. The formulas compute the frequencies relative to an oracle for the chain and give ordinary computability when the chain is computable. The ordinary reciprocal chain limit is atomless, has convergent extreme discrepancy strictly between zero and one, and has exact arbitrary-prefix counts with O_L(log N) word-count error for each fixed chain. The orbit-law and discrepancy convergence extend to the stated nonconstant integral polynomial weights on the ruler function."
scope = "Lean-supported paper proof. The written limit deduction uses the GF-384 greedy-prefix and digit-recursion identities. GF-384 contains the kernel theorem lambert_chain_simply_nonnormal, including the binary first-period-two case, and the kernel bias bound. Some noneffective chains have noncomputable frequencies. The reflected geometric case overlaps Sude's 2026 release, whose external Lean package was not replayed here. GF-387 gives the finite numerical enclosure."
```

Append these paths to `proof`.

- `notes/phase46/s0-audit-phase45-sol.md`
- `notes/phase46/r3-review-fgos0-sonnet.md`
- `notes/phase46/r5-review-lean-sonnet.md`
- `NormalityChecker/DigitRecurrenceConsolidation.lean#L581`

BA-204 is the noncomputability example, cited from the atlas or prose. Preserve `related = ["GF-342", "GF-384", "GF-387"]` in the registry.

### GF-384 · Kernel-verified

```toml
status = "lean"
statement = "Let b ≥ 2 and let a be strictly increasing with a₀ ≥ 2 and aⱼ dividing aⱼ₊₁. The real sum Σⱼ≥0 1/(b^(aⱼ)−1) has the greedy-prefix, zero-carry reflection, digit-recursion and low-counter identities, and is simply nonnormal in radix b. In binary with a₀ = 2 its ones frequency through a_(4+4m) is at least 1/2+37/(225a₄) for every m ≥ 0."
scope = "Kernel-verified. The source indexes periods from zero. The kernel establishes simple nonnormality for every chain in the statement, including the binary initial-period-two case. GF-385 supplies limiting word laws and discrepancy by written deduction."
```

Append to `proof`:

- `NormalityChecker/DigitRecurrenceConsolidation.lean#L581`
- `notes/phase46/w1-l2-lean-consolidation-sol.md`
- `notes/phase46/r5-review-lean-sonnet.md`

Append GF-385 and GF-432 to `related`.

### GF-365 · Lean-supported paper proof

```toml
status = "lean+paper"
scope = "Lean-supported paper proof. Lean proves the qualitative cleared-window interval theorem with a supplied clearance threshold, and the classical limsup discrepancy and positive lower greedy word bounds. The classical kernel theorem permits any divisor u > 1 of c coprime to B = bᵖr, with r > 0 and r < b^(p(c−1)). It includes both named instances. Written deductions supply the all-prefix power saving, quantitative interval completion and cycle-grid bias, the general valuation-threshold specialization and the upper word-frequency coefficient. The separate time-Fourier exponential-sum bound supplies only part of the paper completion argument."
```

Append to `proof`:

- `NormalityChecker/CrossRadixStoneham.lean`
- `notes/phase46/w1-l1-lean-stoneham-sol.md`
- `notes/phase46/r5-review-lean-sonnet.md`
- `papers/candidate-n-cross-radix-stoneham-v1/paper.tex`

Append GF-413, GF-414 and GF-415 to `related`. In §4 the four time-cycle and completion theorems are supporting kernel results. The qualitative interval and classical conclusions use the separate fixed-support argument.

### GF-364 · Lean-supported paper proof

```toml
status = "lean+paper"
statement = "Stitch the ternary digits of the kth rational α(2,3) section on positions ⌊log₃ dₖ⌋+1 through ⌊log₃ dₖ₊₁⌋. The stitched sequence differs in o(N) digits through N and has the same fixed-word frequency behavior and limiting discrepancy extrema. For every real x, strict ternary upper discrepancy holds exactly when the lower frequencies of pairs outside {00,22} and outside {11} are both positive. Its D⁺ is at most one minus the minimum of 1/30 and those two lower frequencies."
scope = "Lean-supported paper proof. The kernel verifies the exact ternary split, the general real Hamming and pair theorems, and the symbolic-stream transfer with its stated hypotheses. The Stoneham-specific density-zero mismatch uses the written stitch deduction and the ST-10 pure-power separation via the Schmidt–Schlickewei Subspace Theorem as External input. Positivity of both lower defect densities for the actual ternary orbit remains Open."
```

Append to `proof`:

- `NormalityChecker/DigitRecurrenceConsolidation.lean#L1062`
- `notes/phase46/w1-l2-lean-consolidation-sol.md`
- `notes/phase46/r5-review-lean-sonnet.md`
- `papers/candidate-n-cross-radix-stoneham-v1/paper.tex`

Append GF-416 and GF-417 to `related`. Retain the existing ST-10 input.

### GF-322 · Lean-supported paper proof

```toml
status = "lean+paper"
statement = "For every real x, strict binary upper discrepancy D⁺ < 1 is equivalent to positive lower density of overlapping digit changes. It is also equivalent to a positive lower mean of the distance of the doubling phases to the nearest integer. Guarded rational windows of comparable successive lengths with negligible clearing give the stated positivity test."
scope = "Lean-supported paper proof. Lean verifies the transition equivalence, with the new declaration using the reverse orientation of the existing theorem. The nearest-integer and guarded-window equivalences are written deductions. The explicit logarithm odd-residue density estimate and resulting named-constant discrepancy bounds remain Open."
```

Append to `proof`:

- `NormalityChecker/DigitRecurrenceConsolidation.lean#L172`
- `notes/phase46/w1-l2-lean-consolidation-sol.md`
- `notes/phase46/r5-review-lean-sonnet.md`

Append GF-419 and GF-421 to `related`. Include the original binary equivalence and its new orientation in `lean`.

### Publication wording for R3 M-1

Use these two sentences in both historical survey bullets and wherever the unconditional phrase recurs in house prose. “Every strict divisibility chain in this theorem has exact limiting word-frequency formulas. Those formulas compute the frequencies relative to an oracle for the chain, and give ordinary computability when the chain itself is computable.” Follow with “Lean verifies simple nonnormality in every radix covered by the theorem, including binary with first period two.” Link the new declaration and Candidate L v2. The manuscript uses one-based a₁, a₅ and Lean uses zero-based a₀, a₄. GF-385's reference to the new theorem is a proof link and a GF-384 cross-reference, preserving the one-owner declaration partition.

## 2. New permanent result records

Paste these 40 tables after GF-401. The comments identify the standing evidence label and the Phase 38 inventory category. They can be omitted from `GF.toml`. For every row, `proof` names its notes and any Lean source. The last two rows extend the Euler and restricted-denominator families with distinct conclusions. The earlier two-radix law is included in GF-415, the earlier ternary defects in GF-416, and the earlier base-9 and mixed-word counts in GF-408 and GF-407, respectively, so each theorem family has one new headline. W2 adapter receipts, P1 manuscript packaging and P2 metadata are evidence and context for the corresponding rows, with their existing evidence labels.

```toml
# Evidence: Conditional | inventory: transfer_tool
[[result]]
id = "GF-402"
title = "Restricted approximation forces more than squared-log unwrapped shifts"
topic = "classical"
status = "paper"
statement = "Assume that for every ε > 0, the distance from 2ⁿ ln 2 to the nearest integer is greater than 2^(−εn) for all sufficiently large n. For the GF-348 two-tail wrap count U_N through N, U_N/(ln N)² tends to infinity."
scope = "Conditional. The hypothesis for ln 2 is external preprint input if adopted. The slab argument applies to the actual binary logarithm tails and gives an all-prefix conclusion. The digit-change implication also applies conditionally to π under the corresponding binary hypothesis."
proof = ["notes/phase46/s0-hexagon-preprints-audit-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Krisman's logarithm restricted-denominator preprint, as audited in S0"]
computation = ["scripts/phase46_s0_hexagon_audit_sol.py"]
related = ["GF-348","GF-401"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-403"
title = "Rational return predicates for prescribed words"
topic = "certificates"
status = "paper"
statement = "A rational enclosure classifies each proposed radix-b word start as hit, missed or unresolved at the boundary by the scaled integer floor range. For an irrational real with arbitrarily fine accessible rational enclosures, recurrence of a specified word on a specified phase is equivalent to certified hits at arbitrarily late starts. Signed rational residue guards give sufficient returns and controlled gaps between certified depths permit count interpolation."
scope = "The π, e and ln 2 adapters provide finite predicates. A universal late-return schedule for an individual open digit or pair remains open. The theorem also gives the exact eventual missing-digit Cantor test and finite-width ambiguity bounds for nonextreme words."
proof = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w2-t234-occurrence-adapters-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r6-review-t234-sonnet.md"]
computation = ["scripts/phase46_a_digit_recurrence_sol.py"]
related = ["GF-322"]

# Evidence: Kernel-verified | inventory: transfer_tool
[[result]]
id = "GF-404"
title = "Word counts from disjoint certified windows"
topic = "coverage"
status = "lean"
statement = "Counts of fully contained word starts in disjoint windows sum to a global lower bound. One such hit per window in an infinite disjoint family forces divergent word counts. Local frequency at least p, lower coverage at least ρ and a normalized boundary loss tending to zero imply lower word frequency at least ρp."
scope = "Uses supplied windows and local bounds. At most L−1 boundary starts are charged to each window for a word of length L."
lean = ["NormalityChecker.DigitRecurrenceConsolidation.wordFreq_liminf_ge_of_partial_coverage","NormalityChecker.DigitRecurrenceConsolidation.wordFreq_ge_coverage_sub_boundary","NormalityChecker.DigitRecurrenceConsolidation.wordCount_tendsto_atTop_of_windows","NormalityChecker.DigitRecurrenceConsolidation.wordCount_ge_sum_windows"]
proof = ["notes/phase46/w1-l2-lean-consolidation-sol.md","notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/r5-review-lean-sonnet.md","NormalityChecker/DigitRecurrenceConsolidation.lean"]
related = ["GF-403"]

# Evidence: Kernel-verified | inventory: transfer_tool
[[result]]
id = "GF-405"
title = "Rational stationary certificates for digit lower frequency"
topic = "certificates"
status = "lean"
statement = "A rational pointwise certificate with nonnegative inequality multipliers and a telescoping coboundary forces its positive rational digit lower bound for stationary laws satisfying the rows. If the same rows hold asymptotically on an actual greedy orbit, the corresponding digit liminf satisfies the bound. There are exactly (b−1)ᵏ words of length k over b digits avoiding a given digit."
scope = "Kernel theorem with explicit certificate and row hypotheses. The elementary avoiding-word cardinality supplies no digit-frequency estimate for a classical target."
lean = ["NormalityChecker.DigitRecurrenceConsolidation.digitFreq_liminf_of_certificate","NormalityChecker.DigitRecurrenceConsolidation.stationary_digit_lower_of_certificate","NormalityChecker.DigitRecurrenceConsolidation.card_words_avoiding_digit"]
proof = ["notes/phase46/w1-l2-lean-consolidation-sol.md","notes/phase46/r5-review-lean-sonnet.md","NormalityChecker/DigitRecurrenceConsolidation.lean"]
related = ["GF-406","GF-409"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-406"
title = "Sharp rational duals for recurrence, digit mass and carry laws"
topic = "certificates"
status = "paper"
statement = "Given the stated stationary rows, rational duals give sharp lower bounds 1/8 for each binary staying pair, 1/12, 1/3 and 1/12 for the three ternary digits, and 1/5 for the output-one mass of the specified binary carry polytope. If the avoiding graph of a word family has only simple cyclic components, finite irrationality exponent forces a logarithmic lower count for the union, including binary 00 or 11 in π, e and ln 2."
scope = "The LP rows must be proved for the actual target. The union bound uses the cited finite irrationality measures and does not select a single staying pair or a phase. The algebraic enhancement uses the Bugeaud–Evertse digit-change bound on a fixed multiple."
proof = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r1-review-abcdew1-sonnet.md"]
inputs = ["Published finite irrationality measures for π, e and ln 2","Bugeaud–Evertse algebraic digit-change theorem"]
computation = ["scripts/phase46_a_digit_recurrence_sol.py","scripts/phase46_a_alternative_sonnet.py"]
related = ["GF-403","GF-405","GF-409"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-407"
title = "Sharp mixed and extreme word counts for Euler cubes"
topic = "classical"
status = "paper"
statement = "For E_b = ∏ₙ≥1(1−b^(−n)), a nonextreme length-L word of E_b³ has (b^(−L)/r)√(2N) log_b √(2N)+O(√N) starts below N in each fixed residue class modulo r. In radix B = bʳ put F(N) = √(2rN) log_b √(2rN)/r. Each nonextreme width-w word has count B^(−w)F(N)+O(√N), and each constant extreme word has N/2−(1/2−B^(−w))F(N)+O(√N)."
scope = "Mixed-word maximum gaps have sharp order √N. The limsup of the next gap divided by √n for either constant extreme word starting at n is √(2/r). Includes BC-30 and its aligned power radices. GF-04 retains the earlier limiting law."
proof = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r8-review-w3-sonnet.md"]
inputs = ["Jacobi triangular expansion"]
computation = ["scripts/phase46_a_digit_recurrence_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-04"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-408"
title = "Euler product digit counts in every power of three"
topic = "classical"
status = "paper"
statement = "For BC-28, E₃ in radix 3ʳ, each nonextreme digit d has count (M_d/r)√(rN/6)+O_r(1), where M_d counts the two marker and two cut events across one period of r block indices. Positive M_d gives sharp gap order √N, and M_d = 0 gives at most finitely many initial hits. Each extreme digit has count N/2+O_r(√N)."
scope = "In radix 9 the digits 1, 2, 3, 5, 6 and 7 each have √(N/3)/2+O(1) hits. In radix 27 the codes 1, 2, 3, 8, 9, 17, 18, 23, 24 and 25 recur at √(N/2)/3+O(1), code 15 occurs once, and all other nonextreme codes are absent. Rare recurring radix-27 codes have next-gap ratio tending to 6√2 when divided by √n."
proof = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_a_digit_recurrence_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-03"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-409"
title = "Sharp prefixes of moments forcing a prescribed digit"
topic = "certificates"
status = "paper"
statement = "The minimum mass of a specified digit among laws matching the first k uniform digit-power moments equals the optimal rational polynomial minorant value. The first forcing orders are 2 in radix 3, 2 for endpoints and 3 for interior digits in radix 4, and 4, 6, 8, 8, 9 by distance from the edge in radix 10. Below the threshold a rational zero-mass law realizes the moments."
scope = "Thresholds concern the ordered prefix of moments. For decimal digit 5 the powers 2 through 9 already force mass at least 1/100. The sharp finite values and witnesses are certified by exact primal and dual replay."
proof = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]
computation = ["scripts/phase46_a_alternative_sonnet.py"]
related = ["GF-405","GF-406"]

# Evidence: Paper proof | inventory: limitation
[[result]]
id = "GF-410"
title = "Affine missing-digit intersections and doubling in every base"
topic = "counterexamples"
status = "paper"
statement = "For a radix-b single-digit omission set and positive integer m with rational shift r, the reachable residual graph with arrows t ↦ bt−e+ma classifies strict and eventual affine intersections. Branching cyclic components characterize irrational points and give dimension log_b λ, with λ the largest reachable cyclic spectral radius. With doubling, irrational simultaneous omission is impossible exactly for every ternary digit and the two interior quaternary digits."
scope = "Use all forward phases of r in the eventual graph. The real middle-third translation formula uses the largest period-zero fraction of balanced ternary r/2. The carry graph also distinguishes empty, finite and countably infinite intersections and gives the rational-only conclusions for the cited affine pairs."
proof = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r4-review-aalt-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_a_alternative_sonnet.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-411","GF-428"]

# Evidence: Finite certificate | inventory: limitation
[[result]]
id = "GF-411"
title = "Exact finite carry-graph exclusion censuses"
topic = "counterexamples"
status = "computation"
statement = "Exact finite graphs classify the stated ternary and quaternary cases for 2 ≤ m ≤ 30, the binary same-pair exclusions at m = 3, the stated decimal cases for 2 ≤ m ≤ 8, and the 56 strict real middle-third intersections with 1 ≤ m ≤ 8 and shifts −1/2, −1/3, −1/4, 0, 1/4, 1/3, 1/2."
scope = "The 56-case grid concerns strict real intersections. Read eventual conclusions from their forward-phase graphs. Named-constant consequences can concern pairs of affine images, with individual recurrence still open."
proof = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r4-review-aalt-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_a_alternative_sonnet.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-410"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-412"
title = "Digit-change transfer under localized carries"
topic = "coverage"
status = "paper"
statement = "A change at one digit can affect at most L length-L word starts. Carry absorbers protect entire word windows, and the clipped-run bound controls how a sparse addend can change a normal core. The sharp changed-position costs to kill a digit in a normal radix-b stream for b ≥ 3, or binary 00 or 11 in a normal binary stream, are 1/b and 1/6 respectively."
scope = "Use the clipped right-end convention in the carry bound. The thresholds are Hamming costs. Power-radix word decomposition uses the full span across aligned blocks and keeps phases separate."
proof = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]
computation = ["scripts/phase46_a_alternative_sonnet.py"]
related = ["GF-364","GF-404"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-413"
title = "Quantitative transfer from guarded rational orbit windows"
topic = "stoneham"
status = "paper"
statement = "Clipped disjoint windows transfer word counts after exact seam and directional carry charges. For a fixed prime support coprime to radix B, a consecutive length-M segment of multiplication by B modulo Q has uniform interval-count error O(M/Q+√Q(1+log Q)²), uniformly in the prime-power exponents and starting unit. The general completion theorem separates cycle bias from incomplete-cycle error and treats exceptional factors on time progressions."
scope = "Covers the quantitative completion input behind GF-365 and its stated variable-modulus extensions. Corrections for sums require joint, stratified or merged phase control. Complete-cycle geometry alone gives no ordered short-window law."
proof = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]
computation = ["scripts/phase46_bc_stoneham_transfer_sol.py"]
related = ["GF-365","GF-404"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-414"
title = "Exact pre-clearing Stoneham residues and aggregate digit tests"
topic = "stoneham"
status = "paper"
statement = "For α(2,3) in radices 20 and 40 and α(3,5) in radix 6 the kth pre-clearing gap has exact greedy word counts from the rational section for each fixed width and all sufficiently large k. At shift n its denominator is cᵏb^(max(cᵏ−pn,0)) for B = bᵖr. The transient CRT law and clipped gap counts give a necessary and sufficient uniform gap-prefix digit test for simple normality and upper bounds for nonconstant words. Both simple normality and full normality are equivalent to the respective uniform gap-prefix tests at each fixed digit or each fixed word."
scope = "The gap test is the normalized vanishing of the maximal one-digit imbalance over prefixes of each gap. The digit-mass telescope and residual cycles do not by themselves establish that test."
proof = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_bc_stoneham_transfer_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-365","GF-413","GF-418"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-415"
title = "Joint Stoneham word laws on synchronous cleared windows"
topic = "stoneham"
status = "paper"
statement = "For coprime b,c,q ≥ 2 in the sense that gcd(b,q) = gcd(bq,c) = 1, and distinct B_i = qb^(p_i) with increasing positive p_i, the common same-level cleared windows have positive lower density exactly when the largest B_i is less than b^(cp₁). Simultaneous phases are product uniform on the common windows of positive limiting length, including clipped prefixes and the stated mixed-level intersections. Write A = 1/p₁, θ = log_(B_r)b and C = cθ. The exact same-level lower and upper densities are max(C−A,0)/((c−1)A) and max(C−A,0)/((c−1)θ)."
scope = "Full-prefix joint word counts are bounded below by selected coverage times product cylinder mass up to o(N). Includes (20,40), (40,80,160), and the mixed-level (20,160) example for α(2,3). The full synchronous orbit has additional shifts."
proof = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_bc_stoneham_transfer_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-365","GF-413","GF-414"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-416"
title = "Ternary Stoneham pair recurrence from shift separation"
topic = "stoneham"
status = "paper"
statement = "In the actual and stitched ternary α(2,3), every pair family whose avoidance graph has only simple cyclic strongly connected components has count divided by ln N tending to infinity. Every fixed relative window then contains an unbounded number of hits. This includes both GF-364 pair-defect families and the digit changes, and gives N(1−D_N)/ln N tending to infinity for the actual ternary orbit."
scope = "The graph condition is sharp for inference from the ST-10 shift-separation family alone. Six three-pair sets and twelve four-pair sets of changing pairs are forced, and at least two ordered changing pairs recur, while recurrence of each specified digit and the two positive lower defect densities are open."
proof = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
inputs = ["Schmidt–Schlickewei Subspace Theorem via ST-10"]
computation = ["scripts/phase46_bc_stoneham_transfer_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["ST-10","GF-364","GF-417"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-417"
title = "Logarithmic word-count transfer for the ternary Stoneham stitch"
topic = "stoneham"
status = "paper"
statement = "For each fixed ternary word other than 0ᴸ and 2ᴸ, the actual and stitched α(2,3) prefix counts differ by O_L(1+ln N). For the two extreme words the differences are respectively +Z(N) and −Z(N) to the same precision, where Z(N) counts clipped switched suffix sites from 2 to 0."
scope = "Transfers superlogarithmic counts for digit 1 and seven specified pairs. The signed suffix term is required for 0, 2, 00 and 22. The logarithmic error may absorb an unbounded count of logarithmic or smaller order."
proof = ["notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_w3_escalation_sol.py"]
related = ["GF-363","GF-364","GF-416"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-418"
title = "Pre-clearing Stoneham digit changes in macroscopic subwindows"
topic = "stoneham"
status = "paper"
statement = "In each pre-clearing gap for (b,c,B) = (2,3,20), (2,3,40) or (3,5,6), the number of changing pairs fully contained in any subinterval of length at least δcᵏ tends uniformly to infinity for fixed δ > 0. The same holds for pair families whose avoiding graph has only simple cyclic components."
scope = "Uses the actual one-layer quotient to exclude macroscopic bounded-period segments. Uniform harmonic cancellation and the simple-normality gap test remain open."
proof = ["notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_w3_escalation_sol.py"]
related = ["GF-414","GF-415"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-419"
title = "Corrected binary logarithm means and simultaneous radix boxes"
topic = "classical"
status = "paper"
statement = "The unnormalized corrected binary wrap sum equals the popcount of the indicated N-bit prefix plus u_(N+1)−u₁ minus the sum of the N positive tails. The endpoint term has absolute value at most one and the total tail is O(log N). A common scaled rational box for ln 2 gives both its binary and ternary prefix floor ranges by integer division. An interior union of width-w cylinders has at most w ambiguous starts under the stated box width, and binary transitions have at most one."
scope = "The normalized corrected mean at ln 2 is open. Near agreement of box endpoints alone can leave a long increment carry in the popcount."
proof = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]
computation = ["scripts/phase46_de_log_order_sol.py"]
related = ["GF-322","GF-348","GF-402","GF-403"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-420"
title = "Bounded-denominator logarithm reset packets and signed seams"
topic = "classical"
status = "paper"
statement = "Native binary and ternary logarithms admit fixed rational weights on packet tags, with explicit positive coefficient coverage and whole-layer primary-prime reset intervals. The binary construction with clock 1105 gives simultaneous resets at 5, 13 and 17. Exact digit-sum and word seams express the arithmetic effect of adding the complement."
scope = "The binary and ternary one-axis weights are 2/3 and 3/5 on the corresponding companion rays. Packet coverage leaves off-axis poles and signed joint seams to be controlled on the actual orbit."
proof = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]
computation = ["scripts/phase46_de_log_order_sol.py"]
related = ["GF-353","GF-354","GF-355","GF-356","GF-397"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-421"
title = "Seven certificate tests and their required depth coverage"
topic = "certificates"
status = "paper"
statement = "Guarded certificates supply distinct tests for infinite occurrence, positive lower count, positive lower frequency, strict upper discrepancy, first-order normality, higher-order normality and nonnormality. The stated interpolation bounds distinguish arbitrarily late hits, eventual coverage, bounded depth ratios, depth ratios tending to one and unbounded excursion depths."
scope = "Use the exact seven-row catalog. The paper separates finite prefix readout and infinite coverage for each test and gives directional errors and boundary conventions for the classical adapters."
proof = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/w2-t234-occurrence-adapters-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r6-review-t234-sonnet.md"]
computation = ["scripts/phase46_de_log_order_sol.py"]
related = ["GF-403","GF-404","GF-419"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-422"
title = "Arithmetic lifts of finite order and an explicit integer family"
topic = "discrepancy"
status = "paper"
statement = "For every b ≥ 2 and 1 ≤ k < K, rational-affine and rational-polynomial maps of the stated kind lift exact order k to K on constructed irrational inputs. Cyclic congruences modulo bᴸ−1 test integer multipliers at fixed templates. In binary, an explicit integer multiplier lifts order one to K for every K ≥ 2 using length L = 3·2ᴷ."
scope = "The binary source code is (2ᴸ−1)/3+1 and the destination repeats an order-K de Bruijn cycle three times. A sparse perturbation preserves each template law with O(log N) changes of fixed-word counts. Image extension at order j uses (b−1)²b^(j−2) independent endpoint constraints."
proof = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md","notes/phase46/r8-review-w3-sonnet.md"]
computation = ["scripts/phase46_de_log_order_sol.py","scripts/phase46_w3_escalation_sol.py"]
related = ["GF-358","GF-359"]

# Evidence: Paper proof | inventory: cancellation_rationalization
[[result]]
id = "GF-423"
title = "Higher-order rational corridors for factorial denominators"
topic = "classical"
status = "paper"
statement = "For Erdős #68, higher-order expansion in reciprocal factorial powers extends the rational lattice corridor at a fixed shifted head. Rationality forces eventual successful admissible cuts, and nested successful cuts with the stated vanishing radii and lattice spacing imply rationality. Wilson's theorem gives simultaneous unique protected primes within literal blocks."
scope = "A bounded-length block with any fixed number of protected primes occurs infinitely often using Maynard. The new fixed-head corridor and local primes leave the all-minus-one infinite failure schedule open."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Maynard bounded prime clusters"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-366","GF-367","GF-398"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-424"
title = "Recovering bounded factorial shifts from the sum"
topic = "classical"
status = "paper"
statement = "For bounded admissible integer shifts s_n, the real ∑ₙ≥2 1/(n!+s_n) is computable exactly when the shifts are computable. With the bound and a sufficiently long finite prefix, the real uniformly computes the remaining shifts. A noncomputable shift sequence therefore gives a transcendental sum."
scope = "For eventually nonzero shifts the termwise factorial absorption cut is impossible at every sufficiently large index. The universal factorial branch of Erdős #264 remains open."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-369","GF-398"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-425"
title = "Transcendence for strict Lambert chains and sparse supports"
topic = "classical"
status = "paper"
statement = "For increasing exponents aₖ and D_K = lcm of b^(aₖ)−1 through K, the Lambert sum is transcendental if b^(a_K₊₁) exceeds D_K^(2+η) infinitely often for some η > 0. Every strict divisibility-chain value is transcendental, including eventually ratio-two chains."
scope = "Uses Roth for the large-gap case and Mahler's method for the eventual ratio-two case. The arbitrary infinite-support question Erdős #257 remains open."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Roth's theorem","Mahler's specialization theorem"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-342","GF-385","GF-426"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-426"
title = "Limit laws for reciprocal-summable Lambert supports"
topic = "discrepancy"
status = "paper"
statement = "For positive exponents A with ∑(1/a) finite, the reciprocal Lambert orbit converges weakly to a nonuniform law obtained from Haar measure on the inverse limit of the exponent periods. If liminf m_Kσ_K = 0, where m_K = ⌈log_b D_K⌉ and σ_K is the reciprocal mass beyond K, the law is atomless and cylinder limits and a discrepancy in (0,1) follow."
scope = "The cut bounds give effective approximation when cut searches and vanishing error bounds are effective. The note constructs non-chain transcendental examples with binary digit bias. The unweighted general support may be nonnormal without a proved digit bias."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-385","GF-425"]

# Evidence: Paper proof | inventory: target_constant
[[result]]
id = "GF-427"
title = "Short gaps and suffix arithmetic for ternary powers of two"
topic = "classical"
status = "paper"
statement = "Every admissible exponent in Erdős #406 is even. A gap of two requires the lower power to have no adjacent ternary ones and the higher power to have even-length runs of ones. A gap of four is impossible for positive integers: the nonzero 3-adic multiplier-16 language begins with zeros and 110, followed by a concatenation of 10 and 110. At every fixed ternary suffix depth k, each allowed suffix with units digit 1 occurs on a full exponent residue class modulo 2·3^(k−1)."
scope = "The carry cycle has an infinite 3-adic realization. Fixed suffix depth permits infinitely many exponent representatives. The positive exponent finiteness question remains open."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Abram–Lagarias 3-adic Cantor intersection for multiplier 16"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-370","GF-371"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-428"
title = "Mahler's Cantor question is ternary digit recurrence"
topic = "classical"
status = "paper"
statement = "The absence of irrational algebraic numbers in the middle-thirds Cantor set is equivalent to infinite occurrence of each of the three ternary digits in every irrational algebraic real. The equivalence holds at each fixed algebraic degree at least two."
scope = "Affine digit maps preserve the algebraic degree. The universal recurrence and Mahler questions remain open. Positive frequency and repetition of longer words are separate statements."
proof = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/w1-p2-benchmarks-glossary-site-sonnet.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_o_external_problems_sol.py"]
related = ["GF-94","GF-101","GF-410"]

# Evidence: Paper proof | inventory: cancellation_rationalization
[[result]]
id = "GF-429"
title = "An elementary dyadic partition with an improved index deadline"
topic = "classical"
status = "paper"
statement = "The positive integers can be partitioned into finite groups with dyadic sums of 1/(n2ⁿ) and maximal index M_N = O(N(log N)⁶(log log N)²) over groups meeting [1,N]. With P = 2²⁵⁵, R = 2ᴾ, B = bitlen(RN) and s = bitlen(B), the proof gives M_N ≤ RN max(R,2⁵⁵B⁶s²)."
scope = "The finite exhaustive bank construction is elementary. GF-287 supplies a better analytic asymptotic deadline."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-287"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-430"
title = "Ordered Lambert carry statistics and signed octal recoding"
topic = "classical"
status = "paper"
statement = "Digit and carry means of the squarefree binary Lambert sum are linked by exact conservation, and ordered residue blocks give finite lower and upper estimates for the carry mean with a tail allowance. For the ordinary signed octal packet problem the stated individual sources admit exact signed recodings of lower listed price. A phase-two triple of distinct negative mark-one ordinary octal sources at one exponent needs an index at least 2⁵⁴/9. The recoding of −3 as 1−4 saves seven units on the stated infinite source family."
scope = "The simple-normality test for the binary sum remains conditional on the actual ordered residue statistic. Octal recoding preserves the sum and allows no automatic net saving beyond an already optimized individual-source price."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-209","GF-252","GF-295"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-431"
title = "Finite-order tests and exact chamber laws for polynomial phases"
topic = "discrepancy"
status = "paper"
statement = "The residue multiplicity test gives uniformity through width 14 for the stated irrational-leading degree-nine ternary polynomial phases, and a width-20 marginal fails uniformity. Joint digit laws for the stated algebraic coefficients reduce to rational torus slices, and a one-parameter family has computable piecewise-polynomial cell frequencies."
scope = "Widths 15 through 19 are unresolved in the stated degree-nine case. Candidate M v2 provides the algorithm and its exact hypotheses. Chamber boundaries with constant phases use the greedy convention."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/w1-p1-manuscripts-sonnet.md","notes/phase46/r7-review-p1-manuscripts-sol.md","papers/candidate-m-polynomial-phase-v2/paper.tex"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-341","GF-380"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-432"
title = "Signed periodic Lambert limits and sharp binary period-two frequencies"
topic = "discrepancy"
status = "paper"
statement = "For signed integer layers c_j at periods a_j with ∑|c_j|/a_j finite, the weighted reciprocal Lambert orbit converges weakly to the stated Haar phase law. For binary strict chains with first period 2, the limiting one-frequency is strictly between 1/2 and 5/8. These are the exact infimum and supremum and neither is attained."
scope = "The manuscript and Lean give the positive lower prefix bias. The limiting enclosure, endpoint sharpness and computable chains with Liouville one-frequency are written deductions. The algebraic type of the geometric-chain frequency remains open."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/w1-l2-lean-consolidation-sol.md","notes/phase46/r3-review-fgos0-sonnet.md","papers/candidate-l-divisibility-chain-v2/paper.tex"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-384","GF-385"]

# Evidence: Finite certificate | inventory: target_constant
[[result]]
id = "GF-433"
title = "Exact binary theta order for stable cores of bounded order"
topic = "classical"
status = "computation"
statement = "For the fixed undilated φ(−1/2), among GF-333 stable cores with multiplicative order of 2 dividing 180 or 84 the unique exact-order-two core is 90,040,545. Every other core in the two enumerated families has exact order one. Adjoining powers of two preserves the order."
scope = "The finite certificate classifies the reduced candidate families via GF-333 transfer and exact oriented row counts. It gives no classification for arbitrary stable cores."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-333","GF-382"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-434"
title = "Rational Markov discrepancy with subunit edge multipliers"
topic = "discrepancy"
status = "paper"
statement = "For a finite rational digit system with vanishing maximal cylinder mass and interior support, suppose every positive radix-scaled edge weight is an integral power of one rational q > 1 and the two extremal greedy paths have cycle products at least one. A finite rational policy computes the CDF deviation range and rational extremizers."
scope = "Subunit interior edge multipliers are permitted. Rational initial splits between digit cells are covered. The proof gives grid enclosures without the cycle assumptions under continuous CDFs."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-389","GF-390","GF-435"]

# Evidence: Finite certificate | inventory: target_constant
[[result]]
id = "GF-435"
title = "An exact octal Markov discrepancy of 23/56"
topic = "discrepancy"
status = "computation"
statement = "For octal Bernoulli digit weights (0,8,1,1,4,0,2,0)/16, the maximum of F(x)−x is 15/56 at 13/56 and the minimum is −1/7 at 1/7. Its CDF deviation range is 23/56."
scope = "Exact finite policy with subunit multipliers 1/2 on digits 2 and 3. The range gives the limiting discrepancy for realizations of that law."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-434"]

# Evidence: Paper proof | inventory: transfer_tool
[[result]]
id = "GF-436"
title = "Joint uniformity for mixed clocks on cap-two support"
topic = "classical"
status = "paper"
statement = "For the GF-262 positive Bernoulli continued-fraction measure on digits 1 and 2, real analytic images linearly independent modulo constants have joint uniformity under radices with nondecreasing clocks of bounded multiplicity and at least linear growth. Each fixed nonzero normalized Weyl sum is almost surely O(N^(−1/2+ε)) for every ε > 0."
scope = "The measure and independence hypotheses are essential to the stated scope. This is an almost-everywhere theorem on the specified support."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
related = ["GF-262"]

# Evidence: Paper proof | inventory: limitation
[[result]]
id = "GF-437"
title = "Sharp multiplier threshold for maximal discrepancy"
topic = "discrepancy"
status = "paper"
statement = "The least positive integer multiplier that can send an L-normal real to K_b is bᴸ−1. For any multiplier, split the fixed-phase preimage grid into cycles and solve the stated rational packing problem to obtain sharp small-radius concentration caps and an exact feasibility criterion for D⁺ = 1. At the least multiplier every maximizing subsequence forces the split-grid symbolic law and discrepancy of the source tending to 2/bᴸ."
scope = "The minimum is attained by a computable disjunctive source of exact order L. First strip the multiplier's radix-prime part. Feasibility at larger multipliers is nonmonotone, with binary width-three caps 3/4 and 7/8 at 11 and 13."
proof = ["notes/phase46/w1-wildcard-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]
computation = ["scripts/phase46_wildcard_sol.py"]
related = ["GF-358","GF-359"]

# Evidence: Paper proof | inventory: limitation
[[result]]
id = "GF-438"
title = "Borel completeness of discrepancy thresholds in every radix"
topic = "counterexamples"
status = "paper"
statement = "On digit space and the canonical real interval, D⁺ < θ is Σ⁰₂-complete for 0 < θ ≤ 1 and D⁻ > θ is Σ⁰₂-complete for 0 ≤ θ < 1, with Π⁰₂-complete complements. Convergence to θ is Π⁰₃-complete for every θ ∈ [0,1], as is existence of a limit. The weak and equality limsup tests are Π⁰₃-complete for θ < 1 and their liminf counterparts for θ > 0."
scope = "D⁺ = 1 and D⁻ = 0 are the Π⁰₂ equality endpoints. The opposite trivial tests are empty or full as appropriate. Both functions have exact Baire class two. Completeness uses the source class stated in W1-W2."
proof = ["notes/phase46/w1-wildcard-sonnet.md","notes/phase46/r2-review-p2-w2-sol.md"]
inputs = ["Kechris finite-support and row-finiteness complete sets","Ki–Linton density-zero completeness for the earlier normality context"]
computation = ["scripts/phase46_wildcard_sonnet.py"]
related = ["GF-391","GF-392"]

# Evidence: Paper proof | inventory: limitation
[[result]]
id = "GF-439"
title = "Discrepancy limits on total digit-program indices"
topic = "counterexamples"
status = "paper"
statement = "In every radix and at every rational θ ∈ [0,1], convergence to θ has a Π⁰₃ trace and no Σ⁰₃ separator on valid total digit codes. For rational ρ ∈ [0,1), D⁺ is not uniformly limit-computable on {ρ,1}. For rational ρ ∈ (0,1), D⁻ is not uniformly limit-computable on {0,ρ}."
scope = "The reductions output valid total programs. Arbitrary real thresholds are covered by the topological result GF-438. The effective claim is restricted to rational parameters in the stated ranges."
proof = ["notes/phase46/w1-wildcard-sonnet.md","notes/phase46/r2-review-p2-w2-sol.md"]
inputs = ["Limit lemma and completeness of finite and coinfinite enumeration index sets"]
computation = ["scripts/phase46_wildcard_sonnet.py"]
related = ["GF-392","GF-438"]

# Evidence: Paper proof | inventory: representation_synthesis
[[result]]
id = "GF-440"
title = "Zero-density modular Euler coefficients and a digit law"
topic = "classical"
status = "paper"
statement = "For any prime p, nonnegative r,s and u,v ∈ {1,3}, the least-residue coefficients of E(q)^(upʳ+vpˢ) modulo p have zero-density nonzero support. Read directly as radix-p digits, these residues give limiting frequency one for each fixed all-zero word."
scope = "The formula concerns least-residue coefficients of a formal product. Real digits of the evaluated product require separate carry analysis."
proof = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Euler's pentagonal theorem","Jacobi's triangular identity","Dirichlet's reciprocal-prime theorem in reduced classes"]
computation = ["scripts/phase46_fg_partitions_lambert_general_sol.py"]
related = ["GF-03","GF-04","GF-334"]

# Evidence: Conditional | inventory: transfer_tool
[[result]]
id = "GF-441"
title = "Fixed-support and bounded-period consequences of restricted exponent one"
topic = "certificates"
status = "paper"
statement = "Restricted exponent one in every fixed radix is equivalent to eventual approximation lower bounds q^(−1−ε) on every fixed finite prime support for all ε > 0. In a given radix, with the fixed cofactor estimates where needed, these bounds force every fixed bounded-period run to have length o of its start and give superlogarithmically many digit changes at all prefixes. Under the radix-b exponent-one premise, an error bound b^(−(1+ε)m) preserves the greedy depth-m prefix at every sufficiently large m."
scope = "Conditional. The fixed-period step needs the corresponding fixed multiplier or prime-support estimate when its denominator has an extra cofactor. Keep the proposed arithmetic hypotheses for π and the listed logarithms as external preprint input."
proof = ["notes/phase46/s0-hexagon-preprints-audit-sol.md","notes/phase46/w1-de-log-order-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]
inputs = ["Yu's π restricted-denominator preprint and Krisman's logarithm restricted-denominator preprint, as audited in S0"]
computation = ["scripts/phase46_s0_hexagon_audit_sol.py"]
related = ["GF-401","GF-402","GF-406"]

```

## 3. New permanent barrier records

Append the following 31 tables to [barriers.toml](../../docs/atlas/barriers.toml) after BA-184. Set `[meta].status_as_of = "Phase 46"` and `record_count = 215`, retaining `schema_version = 1` and `category_count = 5`. Update the allowed phase literal on the `status_as_of` row of [BARRIERS_SCHEMA.md](../../docs/atlas/BARRIERS_SCHEMA.md). The validator reads that row as schema. Each table below contains the 14 [schema fields](../../docs/atlas/BARRIERS_SCHEMA.md#record-fields). A graph target comment is an integration instruction and may be omitted from the atlas input.

```toml
# Graph target: GF-403
[[barrier]]
id = "BA-185"
name = "Soft digit statistics permit a missing symbol"
category = "information_limitation"
registry_ids = ["GF-403","GF-410"]
expansion_ids = []
benchmarks = ["BC-01","BC-08","BC-09","BC-16"]
target_property = "Recurrence of an individually specified digit or staying pair."
blocked_mechanism = "Transcendence, finite prefix observations, an unrestricted irrationality exponent, or large complexity within a subalphabet."
statement = "Every finite prefix admits transcendental extensions both with eventual omission and with recurrence of every word. A typical point of a missing-digit subshift can have maximal complexity there and finite irrationality exponent."
witness_or_bound = "Two allowed symbols give continuum many avoiding extensions. The exponent-two strengthening uses the named extremality theorem."
bypass_conditions = "Supply an estimate about the specified arithmetic orbit or digit."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]

# Graph target: GF-410
[[barrier]]
id = "BA-186"
name = "Sum and difference sets fill the missing-digit hulls"
category = "information_limitation"
registry_ids = ["GF-410"]
expansion_ids = []
benchmarks = []
target_property = "Exclude simultaneous digit avoidance from additive set membership."
blocked_mechanism = "Checking a shift in K_d−K_d or a value in K_d+K_d."
statement = "For every single omitted digit in base b ≥ 3 the sum and difference of its missing-digit Cantor set fill their convex hulls."
witness_or_bound = "For allowed minimum u and maximum v of the real Cantor set, the intervals are [2u,2v] and [u−v,v−u]."
bypass_conditions = "Test the actual intersection fiber with the affine carry graph."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/w3-escalation-sol.md"]

# Graph target: GF-412
[[barrier]]
id = "BA-187"
name = "Remainder support density does not bound digit destruction"
category = "transfer_counterexample"
registry_ids = ["GF-412"]
expansion_ids = []
benchmarks = []
target_property = "Transfer digit recurrence from a core to its sum with a sparse addend."
blocked_mechanism = "Substituting the support density of the addend for changed-position density or dropping run control."
statement = "A normal decimal core can lose all threes with support density 19/200, less than 1/10. A nonnormal core with positive lower nine-frequency can lose all nines with a zero-density addend."
witness_or_bound = "Use aligned 33 + 07 = 40, or insert one carry at the end of each run in 0 followed by 9ⁱ 0 1ⁱ for i ≥ 1."
bypass_conditions = "Use changed-position bounds or the localized carry and absorber assumptions."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]

# Graph target: GF-413
[[barrier]]
id = "BA-188"
name = "Normal summands can have an arbitrary fractional sum"
category = "transfer_counterexample"
registry_ids = ["GF-412","GF-413","GF-420"]
expansion_ids = []
benchmarks = []
target_property = "Distribution of a sum of arithmetic or arbitrary digit streams."
blocked_mechanism = "Marginal normality or uniform marginal cylinder frequencies."
statement = "For every real y, some pair of absolutely normal reals has sum congruent to y modulo one."
witness_or_bound = "Choose A in the intersection of the two full-measure normality sets for A and {y−A}."
bypass_conditions = "Prove joint laws, signed carry control or an exact merged approximation on the specified windows."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w1-de-log-order-sol.md"]

# Graph target: GF-409
[[barrier]]
id = "BA-189"
name = "Short prefixes of uniform moments leave a digit absent"
category = "information_limitation"
registry_ids = ["GF-409"]
expansion_ids = []
benchmarks = []
target_property = "Positive lower frequency of a prescribed digit."
blocked_mechanism = "Matching fewer than the sharp prefix of uniform digit-power moments."
statement = "For k below the first forcing index, some rational digit law matches the first k uniform moments and omits the digit."
witness_or_bound = "For decimal digit 5 a rational witness matches the first eight moments. The separate powers 2 to 9 give a positive dual bound of 1/100."
bypass_conditions = "Use a certificate for the available moment rows. Prefix thresholds apply to prefixes only."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]

# Graph target: GF-413
[[barrier]]
id = "BA-190"
name = "Complete rational cycles leave shorter visits undetermined"
category = "information_limitation"
registry_ids = ["GF-413","GF-414"]
expansion_ids = ["EA-33"]
benchmarks = ["BC-49","BF-01"]
target_property = "A uniform hit or lower count on prescribed incomplete cyclic intervals."
blocked_mechanism = "Complete-cycle grids, symmetry, and unordered membership data."
statement = "With only the complete grid and its unordered hits specified, a shorter segment can avoid the target whenever its complement has enough residues."
witness_or_bound = "A full cycle with m hits gives at least m⌊M/P⌋ hits over M consecutive shifts of a known period P. Below one period this bound may vanish."
bypass_conditions = "Prove a cyclic hit-gap bound or an ordered incomplete-cycle estimate."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-414
[[barrier]]
id = "BA-191"
name = "Cleared Stoneham phases forget the transient gap coordinate"
category = "information_limitation"
registry_ids = ["GF-414","GF-418"]
expansion_ids = ["EA-33"]
benchmarks = ["BC-49","BF-01"]
target_property = "Uniform aggregate pre-clearing word or digit counts."
blocked_mechanism = "Inference from a cleared residual orbit alone."
statement = "Different unit numerators with the same residual coordinate have identical entire cleared orbits and different possible transient words. An arbitrary fixed-width word or a macroscopic constant run can occur in the alternate transient data at an interior gap shift."
witness_or_bound = "The grid spacing of the unused coordinate is at most rad(b)/bᵉ with e = cᵏ−pn, exponentially small deep in the gap."
bypass_conditions = "Use the actual one-layer numerator and prove the clipped gap harmonic cancellation or uniform prefix count."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]

# Graph target: GF-416
[[barrier]]
id = "BA-192"
name = "ST-10 separation alone permits permanent single-digit omission"
category = "information_limitation"
registry_ids = ["GF-364","GF-416","GF-417"]
expansion_ids = ["EA-33"]
benchmarks = ["BC-49"]
target_property = "All specified ternary digits or pairs recurring, or strict ternary upper discrepancy."
blocked_mechanism = "ST-10 shift separation, superlinear word complexity, and superlogarithmic aggregate defects on their own."
statement = "Branching avoidance languages support irrationals satisfying the stated ST-10 separation family and avoiding the associated pairs. This includes omission of a ternary digit. Both defect counts growing superlogarithmically also permit lower density zero as a counting condition."
witness_or_bound = "Use a Perron Markov law on a branching component, with the cylinder decay and Borel–Cantelli bound. Square-index starts demonstrate the counting gap."
bypass_conditions = "Obtain ordered dyadic-segment estimates for the actual number and linear counts for both pair defects when targeting strict discrepancy."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-bc-stoneham-transfer-sol.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r8-review-w3-sonnet.md"]

# Graph target: GF-423
[[barrier]]
id = "BA-193"
name = "Factorial block protection is weaker than corridor exclusion"
category = "proof_mechanism_limitation"
registry_ids = ["GF-423"]
expansion_ids = ["EA-02"]
benchmarks = []
target_property = "Exclude rationality for the literal reciprocal factorial-minus-one sum."
blocked_mechanism = "Using uniquely protected primes of a finite block without controlling the rest of the corridor."
statement = "Block-level valuation protection need not be global. Even global residue information modulo P excludes no class when the scaled positive corridor has width larger than P."
witness_or_bound = "For the common denominator D and corridor width R, every residue class has a positive representative in (0,DR) when DR > P."
bypass_conditions = "Control competing global valuations and force a least positive residue at least DR at infinitely many cuts."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-424
[[barrier]]
id = "BA-194"
name = "Bounded nonzero factorial shifts defeat termwise absorption"
category = "actual_restriction"
registry_ids = ["GF-398","GF-424"]
expansion_ids = ["EA-02"]
benchmarks = []
target_property = "Use a termwise absorbing factorial cut for bounded nonzero shifts."
blocked_mechanism = "Divisibility of each shifted denominator by the unshifted factorial at the cut."
statement = "For fixed |s_N| ≤ C with s_N ≠ 0 and sufficiently large N, the part of N!+s_N supported on primes up through N divides |s_N|. The denominator has a prime factor larger than N and cannot divide N!."
witness_or_bound = "Small-prime valuations agree with those of s_N, and primes C < p ≤ N divide N! but not N!+s_N."
bypass_conditions = "Study reduced denominators of sums with cancellations, or allow zero shifts on the required cut schedule."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-427
[[barrier]]
id = "BA-195"
name = "Fixed ternary suffixes and arbitrary dyadic residues coexist"
category = "information_limitation"
registry_ids = ["GF-427"]
expansion_ids = []
benchmarks = []
target_property = "Finiteness of exponents in Erdős #406."
blocked_mechanism = "Combining any fixed ternary suffix with a fixed dyadic congruence on a candidate integer."
statement = "Every admissible suffix with units digit one occurs along a full power-of-two exponent class at its depth. Every finite admissible ternary suffix is also extendible to a positive integer in any prescribed class modulo 2ʳ for r ≥ 3."
witness_or_bound = "At most eight isolated additional ternary ones suffice and can be placed arbitrarily high, preserving nonadjacency when present."
bypass_conditions = "Use growing depth with global constraints from equality to the power of two."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-429
[[barrier]]
id = "BA-196"
name = "Reused one-colour helper banks collide across stages"
category = "proof_mechanism_limitation"
registry_ids = ["GF-429"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Disjoint full helper banks for the constructive dyadic partition."
blocked_mechanism = "Reusing a single colour in the stated fixed-stage-ratio full-bank schedule."
statement = "At one ordinary prime-power label, stages at distance h sharing a bank prime have overlapping full offers exactly when 2^(hP) ≤ r. A cyclic rotation of C nonempty colours makes the full banks disjoint exactly when CP > ⌊log₂ r⌋."
witness_or_bound = "At consecutive stages, the duplicate helper has indices F_i k R and F_(i+1)k as soon as r ≥ R = 2ᴾ."
bypass_conditions = "Rotate the balanced bank colours or change the offer schedule."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-438
[[barrier]]
id = "BA-197"
name = "All-radix strict discrepancy gaps require the second Borel level"
category = "information_limitation"
registry_ids = ["GF-438"]
expansion_ids = []
benchmarks = []
target_property = "Recognition of a nontrivial strict upper or lower discrepancy gap."
blocked_mechanism = "A Π⁰₂ recognition rule on digit space or the canonical real interval."
statement = "D⁺ < θ for 0 < θ ≤ 1 and D⁻ > θ for 0 ≤ θ < 1 are Σ⁰₂-complete in every radix."
witness_or_bound = "Continuous finite-firing reductions give the claimed completeness, extending the binary scope of BA-181."
bypass_conditions = "Restrict the domain or use the corresponding second-level Borel class."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-wildcard-sonnet.md","notes/phase46/r2-review-p2-w2-sol.md"]

# Graph target: GF-438
[[barrier]]
id = "BA-198"
name = "Every discrepancy limit level requires the third Borel level"
category = "information_limitation"
registry_ids = ["GF-438","GF-439"]
expansion_ids = []
benchmarks = []
target_property = "Lower-complexity recognition of convergence to a prescribed discrepancy."
blocked_mechanism = "Σ⁰₃ recognition on arbitrary digit streams or canonical reals."
statement = "Convergence to every θ in [0,1] and existence of the discrepancy limit are Π⁰₃-complete in every radix. The corresponding rational-limit predicates on total digit codes have no Σ⁰₃ separator."
witness_or_bound = "Row-finiteness reductions yield separated excursion levels. Normality and maximal discrepancy are the endpoint convergence cases."
bypass_conditions = "Restrict the input class or use stronger descriptive or oracle information."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-wildcard-sonnet.md","notes/phase46/r2-review-p2-w2-sol.md"]

# Graph target: GF-439
[[barrier]]
id = "BA-199"
name = "Two-value discrepancy promises prevent limit computation in every radix"
category = "information_limitation"
registry_ids = ["GF-439"]
expansion_ids = []
benchmarks = []
target_property = "Uniform limit approximation of D⁺ or D⁻ on valid total digit programs."
blocked_mechanism = "Computable approximants with fixed two-value promises."
statement = "In every base, uniform limit approximation fails for D⁺ on {ρ,1}, rational ρ ∈ [0,1), and for D⁻ on {0,ρ}, rational ρ ∈ (0,1)."
witness_or_bound = "Threshold separation would make the finite-enumeration predicate decidable in the limit."
bypass_conditions = "Use stronger effective information or restrict the promise to a suitable subfamily."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-wildcard-sonnet.md","notes/phase46/r2-review-p2-w2-sol.md"]

# Graph target: GF-437
[[barrier]]
id = "BA-200"
name = "Multipliers below bᴸ−1 cannot reach maximal discrepancy"
category = "actual_restriction"
registry_ids = ["GF-437"]
expansion_ids = []
benchmarks = []
target_property = "Map an L-normal real into K_b by integer multiplication."
blocked_mechanism = "Concentration on the fixed-point preimage grid for a subthreshold multiplier."
statement = "For 1 ≤ m < bᴸ−1 the split-grid caps force a uniform upper discrepancy bound strictly below one over L-normal inputs."
witness_or_bound = "After removing the radix-supported factor the grid size d is below bᴸ−1 and its largest packing cap is (d+1)/bᴸ."
bypass_conditions = "Use a multiplier passing the exact grid-feasibility test. The minimum is bᴸ−1."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-wildcard-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-441
[[barrier]]
id = "BA-201"
name = "Exponent-one run bounds permit maximal upper discrepancy"
category = "information_limitation"
registry_ids = ["GF-401","GF-402","GF-441"]
expansion_ids = []
benchmarks = []
target_property = "Infer positive transition or unwrapped density from the dyadic restricted exponent."
blocked_mechanism = "Using the restricted exponent-one conclusion alone."
statement = "A binary irrational with run blocks 0^(k²)1^(k²) has dyadic restricted exponent one, maximal upper discrepancy and sublinear unwrapped mass in the stated endpoint model."
witness_or_bound = "Runs have length O(k²) at start Θ(k³), and all but O(log k) sites per run are wrapped at the model scales."
bypass_conditions = "Prove linear-scale digit or tail-dependent recurrence for the actual orbit."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/s0-hexagon-preprints-audit-sol.md"]

# Graph target: GF-419
[[barrier]]
id = "BA-202"
name = "Positive logarithm cutoffs need almost full seed depth"
category = "proof_mechanism_limitation"
registry_ids = ["GF-419","GF-420"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Small absolute scaled error near prefix depth N."
blocked_mechanism = "A positive complete seed cutoff of polylogarithmic size."
statement = "The first omitted admissible seed is within a bounded distance of cutoff S and already contributes a scaled term of order b^(N−S)/S."
witness_or_bound = "Small absolute scaled error in this model needs S ≥ N−O(log N)."
bypass_conditions = "Prove a modular omitted-phase estimate or use a different representation."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-421
[[barrier]]
id = "BA-203"
name = "Guarded post-clearing windows permit very few transitions"
category = "information_limitation"
registry_ids = ["GF-403","GF-421"]
expansion_ids = []
benchmarks = []
target_property = "A growing transition count inside a certified window."
blocked_mechanism = "A long guarded window, odd denominator and absence of half-turn symmetry."
statement = "There are certified windows of length proportional to an unbounded period with a bounded transition count even without the complementary orbit phase."
witness_or_bound = "Use 1/(2ʳ−1) for odd r and its word 0^(r−1)1. Small irrational perturbations preserve the window."
bypass_conditions = "Prove an arithmetic visit bound for the actual numerator and window."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-385
[[barrier]]
id = "BA-204"
name = "Exact chain frequencies may be noncomputable"
category = "information_limitation"
registry_ids = ["GF-385","GF-432"]
expansion_ids = []
benchmarks = []
target_property = "Compute limiting strict-chain word frequencies without effective chain input."
blocked_mechanism = "Treating the existence of an exact convergent formula as an unconditional computability statement."
statement = "Some binary strict divisibility chains have noncomputable one-frequency, despite the exact identities and uniform layer error modulus."
witness_or_bound = "Start with 3,6 and branch at successive even stages by doubling or quadrupling, then take the stated large padding layer. Frequency intervals for the two branches are disjoint, giving uncountably many values."
bypass_conditions = "Supply effective access to the chain for the uniform relative algorithm."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/s0-audit-phase45-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-410
[[barrier]]
id = "BA-205"
name = "Affine strict exclusion may permit eventual simultaneous avoidance"
category = "transfer_counterexample"
registry_ids = ["GF-410","GF-411"]
expansion_ids = []
benchmarks = []
target_property = "Transfer strict Cantor intersection exclusion to eventual tails."
blocked_mechanism = "Using the strict initial phase graph only."
statement = "The middle-third intersection with real shift 1/3 is rational-only, yet the eventual avoidance set has full Cantor dimension because the phase reaches zero."
witness_or_bound = "For m = 1 and r = 1/3 the forward phase is zero after one step."
bypass_conditions = "Use every reachable rational shift phase with the appropriate fractional-part carry."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/w3-escalation-sol.md","notes/phase46/r4-review-aalt-sol.md","notes/phase46/r8-review-w3-sonnet.md"]

# Graph target: GF-428
[[barrier]]
id = "BA-206"
name = "Cap-two field normality leaves Mahler's algebraic intersection"
category = "equivalence_reformulation"
registry_ids = ["GF-101","GF-428"]
expansion_ids = []
benchmarks = ["BC-01","BF-22"]
target_property = "Exclude all irrational algebraic points of the middle-thirds Cantor set."
blocked_mechanism = "Using absolute normality of the transcendental elements in the GF-101 real closed field."
statement = "The GF-101 field F satisfies F ∩ C = ℝ_alg ∩ C. Thus showing that F ∩ C contains only rational points is equivalent to Mahler's original question."
witness_or_bound = "Every real closed subfield of ℝ contains ℝ_alg, and absolutely normal elements have ternary digit one."
bypass_conditions = "Prove an algebraic digit-occurrence or separation statement for the right-hand intersection."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-o-external-problems-sol.md","notes/phase46/w1-p1-manuscripts-sonnet.md","notes/phase46/r7-review-p1-manuscripts-sol.md"]

# Graph target: GF-420
[[barrier]]
id = "BA-207"
name = "Single-axis logarithm reset packets retain off-axis poles"
category = "proof_mechanism_limitation"
registry_ids = ["GF-397","GF-420"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09"]
target_property = "Control the complete rational aggregate using reset-packet coverage."
blocked_mechanism = "Using weighted coefficient tags as uniform all-prime denominator or phase control."
statement = "The explicit packet resets control their designated primes, while an off-axis prime seed can give a pole at startup."
witness_or_bound = "A prime seed m introduces its own m-pole before further terms can cancel it."
bypass_conditions = "Supply off-axis cancellation and actual signed phase seam or joint bounds."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-403
[[barrier]]
id = "BA-208"
name = "Finite enclosures leave extreme word boundaries shared"
category = "information_limitation"
registry_ids = ["GF-403","GF-419"]
expansion_ids = []
benchmarks = []
target_property = "Automatically certify every start from an arbitrarily narrow common enclosure."
blocked_mechanism = "Applying a bounded interior-boundary ambiguity rule to an extreme word."
statement = "An extreme cylinder boundary can be shared at all prefix shifts and cause an unbounded ambiguity count."
witness_or_bound = "A binary rational enclosure about zero of width below 2^(−N−1) can leave all N starts of 00 ambiguous."
bypass_conditions = "Split at the shared boundary or prove a signed error margin."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w1-de-log-order-sol.md"]

# Graph target: GF-437
[[barrier]]
id = "BA-209"
name = "Larger multipliers need not pass the concentration test"
category = "actual_restriction"
registry_ids = ["GF-437"]
expansion_ids = []
benchmarks = []
target_property = "Infer membership of a multiplied L-normal input in K_b from multiplier size alone."
blocked_mechanism = "Treating the sharp minimum as an upper-tail classification of all multipliers."
statement = "In binary at L = 3 the exact grid caps at multipliers 11 and 13 are 3/4 and 7/8, while 7 and 17 pass the test."
witness_or_bound = "The primitive-root prime case has one nonzero grid cycle, fixing its common per-state weight."
bypass_conditions = "Check the exact rational grid packing for the chosen multiplier."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-wildcard-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-412
[[barrier]]
id = "BA-210"
name = "Aligned power-radix absence leaves other phases unrestricted"
category = "transfer_counterexample"
registry_ids = ["GF-403","GF-412"]
expansion_ids = []
benchmarks = []
target_property = "Infer overlapping recurrence or absence from one alignment."
blocked_mechanism = "Identifying a power-radix digit with occurrences on all source phases."
statement = "An aligned bᵏ digit only tracks starts in one residue class modulo k. The full overlapping word law needs the sum over all k offsets."
witness_or_bound = "A width-L source word at offset j can meet ⌈(j+L)/k⌉ grouped digits, which can exceed two."
bypass_conditions = "Use the full phase decomposition and the appropriate bounded prefix end loss."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/w1-a-alternative-sonnet.md","notes/phase46/r4-review-aalt-sol.md"]

# Graph target: GF-422
[[barrier]]
id = "BA-211"
name = "Exact bounded-order source marginals omit multiplier carry information"
category = "information_limitation"
registry_ids = ["GF-422"]
expansion_ids = []
benchmarks = []
target_property = "Certify a proposed higher exact order after applying an integer or affine multiplier."
blocked_mechanism = "Using only the available low-order word marginals of the input."
statement = "The image extension equations involve source words jointly with their carry paths and any rational forcing phase. Source marginals alone leave those joint weights unspecified."
witness_or_bound = "The image digit is m d_(n+1)+c_(n+1)−bc_n with carry c_n from the fractional orbit. The endpoint constraints have (b−1)²b^(j−2) independent rows at extension j."
bypass_conditions = "Establish the joint projections used by the image endpoint equations."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-de-log-order-sol.md","notes/phase46/w3-escalation-sol.md"]

# Graph target: GF-403
[[barrier]]
id = "BA-212"
name = "Fixed protected poles leave the location of a late cylinder free"
category = "information_limitation"
registry_ids = ["GF-403"]
expansion_ids = []
benchmarks = ["BC-08","BC-09","BC-16"]
target_property = "Exclude omission using only pole location or numerator-unit protection."
blocked_mechanism = "Fixed congruence on numerators of prime-power rational models and raw determinant spacing."
statement = "Every open interval contains such protected rationals for all sufficiently large denominator exponents. A nonzero determinant only controls separation between rival rationals."
witness_or_bound = "Numerators in a fixed nonzero class modulo p give spacing p^(1−h) at denominator pʰ."
bypass_conditions = "Prove a feasible-prefix bound or an actual interval location or orbit estimate."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-digit-recurrence-sol.md","notes/phase46/r1-review-abcdew1-sonnet.md"]

# Graph target: GF-421
[[barrier]]
id = "BA-213"
name = "Linear lower count permits unbounded waiting gaps"
category = "information_limitation"
registry_ids = ["GF-403","GF-421"]
expansion_ids = []
benchmarks = []
target_property = "Syndetic occurrence of a chosen digit or word."
blocked_mechanism = "Replacing a uniform moving-window estimate by a linear prefix count."
statement = "An eventual linear lower prefix count for a digit can hold while its waiting gaps grow without bound."
witness_or_bound = "Insert zero runs of length k between one runs of length k². The ones have density one and unbounded gaps."
bypass_conditions = "Bound counts uniformly on moving windows at fixed length when claiming syndeticity."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-a-digit-recurrence-sol.md"]

# Graph target: GF-430
[[barrier]]
id = "BA-214"
name = "The prescribed octal triple requires a large source index"
category = "actual_restriction"
registry_ids = ["GF-295","GF-430"]
expansion_ids = []
benchmarks = ["BC-39","BF-26"]
target_property = "Realize the complete GF-295 phase-two packet on actual nearby octal sources."
blocked_mechanism = "Deriving a full multi-source packet from available isolated savings."
statement = "A phase-two triple of distinct negative mark-one sources at a common exponent needs an index at least 2⁵⁴/9 for the ordinary signed series. The squarefree analogue needs at least 4 times the product of the first 25 odd primes."
witness_or_bound = "Successive valuations are at least twelve apart, and the largest is at least 26. The squarefree cutoff is 465724728716994721800126633761014726140."
bypass_conditions = "Prove actual correlations of consecutive source valuations above the cutoff."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase46/w1-fg-partitions-lambert-general-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

# Graph target: GF-441
[[barrier]]
id = "BA-215"
name = "Restricted exponent one excludes better-than-inverse smooth approximants"
category = "proof_mechanism_limitation"
registry_ids = ["GF-441"]
expansion_ids = []
benchmarks = ["BC-08","BC-09"]
target_property = "Construct arbitrarily precise rational models with excess precision over denominator size."
blocked_mechanism = "Any fixed finite prime support for denominators under the stated restricted approximation hypothesis."
statement = "If the fixed-support exponent-one bound holds for x, every infinite sequence with q tending to infinity and error at most q^(−1−δ), δ > 0, eventually uses a prime beyond each fixed bound."
witness_or_bound = "For fixed-support error b^(−M), the admissible depth is at most (1+o(1))log_b q along such a sequence."
bypass_conditions = "Vary the prime support or use the permitted precision regime. The named-constant hypothesis stays Conditional."
evidence_level = "Conditional"
lean_scope = "none (written implication under the stated hypothesis)"
sources = ["notes/phase46/s0-hexagon-preprints-audit-sol.md","notes/phase46/r3-review-fgos0-sonnet.md"]

```

## 4. Lean declaration partition and formalization coverage

The map assigns each authored public declaration from the two source modules to one canonical result. The record with that result ID owns the full list in `docs/atlas/formalization-coverage.toml`. The `lean` registry array gets the theorems in the same order and omits the names marked as definitions. `scripts/readme_theorems.lean` emits named theorem and lemma declarations only, and `scripts/portal.py`'s source fallback also recognizes only those commands. Citing a definition in the registry `lean` field would therefore fail portal validation. File proof links and coverage names give the definitions their source trace.

There are **19 authored public declarations in CrossRadixStoneham** (16 theorems, 3 definitions) and **28 in DigitRecurrenceConsolidation** (19 theorems, 9 definitions). The [R5 audit](r5-review-lean-sonnet.md) and the [origin and namespace sweep in Audit.lean](../../Audit.lean#L1803) count 21 and 30 public names including two generated equations per module, plus 80 and 158 private or internal names respectively. The generated equations and the five additional imported-definition receipts discussed in R5 m3 carry no registry assignment. The full audit checks the kernel axiom boundary and generated brecOn guard. The partition accounts for 47 authored declarations and three different counts for authored public declarations, audited names and theorem-directory entries.

### GF-365 · `CrossRadixStoneham`

[Lean source](../../NormalityChecker/CrossRadixStoneham.lean#L897)

- `NormalityChecker.CrossRadixStoneham.classical_of_coprime_divisor`
- `NormalityChecker.CrossRadixStoneham.classical`
- `NormalityChecker.CrossRadixStoneham.stoneham_23`
- `NormalityChecker.CrossRadixStoneham.stoneham_35_radix6`
- `NormalityChecker.CrossRadixStoneham.discrepancy_and_interval_frequencies`
- `NormalityChecker.CrossRadixStoneham.geometric_uniform_component`
- `NormalityChecker.CrossRadixStoneham.window_interval_estimate`
- `NormalityChecker.CrossRadixStoneham.reduced_prefix`
- `NormalityChecker.CrossRadixStoneham.tail_bound`
- `NormalityChecker.CrossRadixStoneham.shifted_prefix_den`
- `NormalityChecker.CrossRadixStoneham.residual_factor`
- `NormalityChecker.CrossRadixStoneham.series_classical`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_energy_bound`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_unit_bound`
- `NormalityChecker.CrossRadixStoneham.twisted_cycle_reduced_bound`
- `NormalityChecker.CrossRadixStoneham.incomplete_exponential_sum_bound`
- `NormalityChecker.CrossRadixStoneham.series` (definition)
- `NormalityChecker.CrossRadixStoneham.rationalPrefix` (definition)
- `NormalityChecker.CrossRadixStoneham.classicalDefect` (definition)

### GF-322 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L172)

- `NormalityChecker.DigitRecurrenceConsolidation.binary_positive_lower_transition_iff_strict_upper_discrepancy`

Retain these earlier declarations in the same coverage record and append them after the newly assigned declarations in the registry theorem list:

- `NormalityChecker.discrepancy_lt_one_iff_transitions`

### GF-364 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L1062)

- `NormalityChecker.DigitRecurrenceConsolidation.ternary_strict_upper_discrepancy_iff_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_discrepancy_le_pair_rates`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_upper_discrepancy_le_pair_liminfs`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_strict_upper_discrepancy_of_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_sub_tendsto_zero_of_hamming`
- `NormalityChecker.DigitRecurrenceConsolidation.discrepancy_sub_tendsto_zero_of_hamming`
- `NormalityChecker.DigitRecurrenceConsolidation.hamming_preserves_limits`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_stream_hamming_preserves_limits`
- `NormalityChecker.DigitRecurrenceConsolidation.ternary_stream_strict_upper_discrepancy_of_pairs`
- `NormalityChecker.DigitRecurrenceConsolidation.hammingRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryOuterPairRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryMiddlePairRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamValue` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamHammingRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamWordRate` (definition)
- `NormalityChecker.DigitRecurrenceConsolidation.ternaryStreamPairRate` (definition)

Retain these earlier declarations in the same coverage record and append them after the newly assigned declarations in the registry theorem list:

- `NormalityChecker.DiscoveryIntegration.stoneham_23_actual_ternary_split`

### GF-384 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L581)

- `NormalityChecker.DigitRecurrenceConsolidation.lambert_chain_simply_nonnormal`
- `NormalityChecker.DigitRecurrenceConsolidation.binary_lambert_initial_two_prefix_bias`

Retain these earlier declarations in the same coverage record and append them after the newly assigned declarations in the registry theorem list:

- `NormalityChecker.DiscoveryIntegration.lambert_chain_simply_nonnormal_of_radix_or_initial_period`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_greedy_prefix`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_zero_carry_reflection`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion`
- `NormalityChecker.DiscoveryIntegration.lambert_chain_low_counter`

### GF-404 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L145)

- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_liminf_ge_of_partial_coverage`
- `NormalityChecker.DigitRecurrenceConsolidation.wordFreq_ge_coverage_sub_boundary`
- `NormalityChecker.DigitRecurrenceConsolidation.wordCount_tendsto_atTop_of_windows`
- `NormalityChecker.DigitRecurrenceConsolidation.wordCount_ge_sum_windows`
- `NormalityChecker.DigitRecurrenceConsolidation.startsInside` (definition)

### GF-405 · `DigitRecurrenceConsolidation`

[Lean source](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L236)

- `NormalityChecker.DigitRecurrenceConsolidation.digitFreq_liminf_of_certificate`
- `NormalityChecker.DigitRecurrenceConsolidation.stationary_digit_lower_of_certificate`
- `NormalityChecker.DigitRecurrenceConsolidation.card_words_avoiding_digit`
- `NormalityChecker.DigitRecurrenceConsolidation.checkDigitLowerCertificate` (definition)

### Coverage records

Replace the header checkpoint text with “Formalization at the Phase 46 Wave IV integration checkpoint.” For every altered or added record set `headline_statement` to the exact registry statement, maintaining one `[[result]]` table per ID. The seven coverage keys are `id`, `headline_statement`, `coverage_status`, `lean_declarations`, `missing_infinite_deductions`, `external_analytic_dependencies` and `remaining_obligations`. `lean_declarations` uses the complete full-name partitions above, including definitions and the earlier names listed for GF-322, GF-364 and GF-384.

- **GF-385** retains `NormalityChecker.DiscoveryIntegration.lambert_chain_digit_recursion`, `NormalityChecker.DiscoveryIntegration.lambert_chain_greedy_prefix` and `NormalityChecker.DiscoveryIntegration.lambert_chain_simply_nonnormal_of_radix_or_initial_period` in its coverage array. Its registry theorem references remain unchanged. Its new source link and GF-384 reference give the full-range theorem without assigning it to two records.
- **GF-404 and GF-405** set `coverage_status = "complete"` and the final three arrays to `[]`. Their actual-window or feasible-row hypotheses are part of the verified theorems.
- **The other 38 new GF IDs** set `coverage_status = "unformalized"` and `lean_declarations = []`. Use `external_analytic_dependencies` equal to the registry `inputs` array if supplied and `[]` otherwise. For `missing_infinite_deductions` use `[]` for the finite certificates and `["Formalize the headline theorem at the stated hypotheses."]` for the other records. Use `remaining_obligations = ["Formalize the exact finite certificate and its stated scope."]` for the finite certificates and `[]` for the other records. These arrays describe formalization tasks, with mathematical open inputs recorded in the registry scope.
- After the five edits and forty additions, expect **104 records** with **11 complete, 20 partial and 73 unformalized**. In the declaration manifest and README theorem index, expect the 35 authored theorems and zero authored definitions from the two modules.

Use these exact coverage fields for the five existing records in addition to their headline and declaration arrays:

```toml
# GF-322
coverage_status = "partial"
missing_infinite_deductions = ["Formalize the lower mean distance equivalence and the guarded rational window criterion."]
external_analytic_dependencies = []
remaining_obligations = ["The actual logarithm odd-residue density estimate is a separate open input."]

# GF-364
coverage_status = "partial"
missing_infinite_deductions = ["Formalize the Stoneham-specific density-zero stitch mismatch from exact carry and ST-10 separation, then instantiate the general Hamming and pair bridges."]
external_analytic_dependencies = ["Schmidt–Schlickewei Subspace Theorem via ST-10 for ternary pure-power separation."]
remaining_obligations = ["Prove positive lower densities of both defect families for the actual ternary orbit if targeting strict upper discrepancy."]

# GF-365
coverage_status = "partial"
missing_infinite_deductions = ["Formalize the quantitative all-prefix error, incomplete interval-count rate, general exact valuation threshold and the quantitative upper word-frequency specialization."]
external_analytic_dependencies = []
remaining_obligations = ["Formalize cycle-grid bias, weighted divisor-harmonic interval completion and matched endpoint perturbation. The kernel time-Fourier theorem is an exponential-sum bound."]

# GF-384
coverage_status = "complete"
missing_infinite_deductions = []
external_analytic_dependencies = []
remaining_obligations = []

# GF-385
coverage_status = "partial"
missing_infinite_deductions = ["Formalize the strict-chain limiting word laws, effective chain-relative error control, arbitrary-prefix counts and the ordinary and polynomial-weight discrepancy convergence."]
external_analytic_dependencies = []
remaining_obligations = ["Formalize the increment and truncation estimates connecting reflection to limiting orbit statistics."]

```

## 5. Topics, benchmarks and Phase 38 inventory

### Topic map

Append `"CrossRadixStoneham"` to the existing `[stoneham].modules` array and `"DigitRecurrenceConsolidation"` to `[certificates].modules` in [topics.toml](../../docs/data/topics.toml). Keep all existing assignments. The GF records use the existing topic keys shown in §2. `counterexamples` is a portal result topic and does not need a module-topic table. Keep manuscript releases, paper metadata, glossary and site source as currently recorded. Link Candidate N for GF-364/365 and Candidate M v2 for GF-431 where relevant.

### External open-problem cross-links

In [open-problems.toml](../../docs/benchmarks/open-problems.toml), append the following values to the named arrays in order, skipping a value already present. `notes` paths are repository-relative plain files, with no anchors. Keep `tracker_status`, `project_status`, `resolved_part`, `open_part` and `internal_evidence` as recorded. These are progress cross-links.

- **EOP-01** — `registry_ids` GF-416, GF-417 · `barrier_ids` BA-192 · `notes` `notes/phase46/w1-bc-stoneham-transfer-sol.md`, `notes/phase46/w3-escalation-sol.md`. The proven growth applies to aggregate pair families. Individual digits, strict ternary discrepancy and normality remain open.
- **EOP-02** — `registry_ids` GF-413, GF-414, GF-415, GF-418 · `barrier_ids` BA-190, BA-191 · `notes` `notes/phase46/w1-bc-stoneham-transfer-sol.md`, `notes/phase46/w3-escalation-sol.md`, `notes/phase46/w1-l1-lean-stoneham-sol.md`. The joint law concerns selected starts. Aggregate gap uniformity and the target radix classifications remain open.
- **EOP-03** — `registry_ids` GF-423 · `barrier_ids` BA-193 · `notes` `notes/phase46/w1-o-external-problems-sol.md`. The infinite corridor failure schedule remains open.
- **EOP-04** — `registry_ids` GF-424 · `barrier_ids` BA-194 · `notes` `notes/phase46/w1-o-external-problems-sol.md`. The universal factorial branch remains open.
- **EOP-05** — `registry_ids` GF-427 · `barrier_ids` BA-195 · `notes` `notes/phase46/w1-o-external-problems-sol.md`. The residue and short-gap restrictions leave the finiteness question open.
- **EOP-06** — no additions. GF-430 concerns other Lambert inputs. The E(2) occurrence evidence is already linked.
- **EOP-07** — `registry_ids` GF-428 · `barrier_ids` BA-206 · `notes` `notes/phase46/w1-o-external-problems-sol.md`. The equivalence concerns the weak ternary consequence.
- **EOP-08** — `registry_ids` GF-402, GF-403, GF-406, GF-419, GF-420, GF-421, GF-429, GF-441 · `barrier_ids` BA-185, BA-196, BA-201, BA-202, BA-203, BA-207, BA-208, BA-212, BA-215 · `notes` `notes/phase46/s0-hexagon-preprints-audit-sol.md`, `notes/phase46/w1-a-digit-recurrence-sol.md`, `notes/phase46/w1-de-log-order-sol.md`, `notes/phase46/w1-fg-partitions-lambert-general-sol.md`. The squared-log upgrade retains its named premise.
- **EOP-09** — `registry_ids` GF-403, GF-406, GF-421, GF-441 · `barrier_ids` BA-185, BA-203, BA-208, BA-212, BA-215 · `notes` `notes/phase46/w1-a-digit-recurrence-sol.md`, `notes/phase46/s0-hexagon-preprints-audit-sol.md`.
- **EOP-10** — `registry_ids` GF-403, GF-406, GF-421 · `barrier_ids` BA-185, BA-203, BA-208, BA-212 · `notes` `notes/phase46/w1-a-digit-recurrence-sol.md`, `notes/phase46/w1-de-log-order-sol.md`.
- **EOP-11** — `registry_ids` GF-436 · `notes` `notes/phase46/w1-fg-partitions-lambert-general-sol.md`. This is almost-everywhere cap-two joint uniformity. The named example or closed-form question remains open at the registry's stated scope.
- **EOP-12** — `registry_ids` GF-426, GF-432 · `barrier_ids` BA-204 · `notes` `notes/phase46/s0-audit-phase45-sol.md`, `notes/phase46/w1-fg-partitions-lambert-general-sol.md`, `notes/phase46/w1-l2-lean-consolidation-sol.md`, `notes/phase46/w1-o-external-problems-sol.md`. The exact enclosure is for chains beginning at binary period two. The non-chain result covers reciprocal-summable supports, and its individual word laws use the stronger cut hypothesis. Preserve the status and published sources for the Fermat value.
- **EOP-13** — `registry_ids` GF-410, GF-428 · `barrier_ids` BA-186, BA-205, BA-206 · `notes` `notes/phase46/w1-o-external-problems-sol.md`, `notes/phase46/w3-escalation-sol.md`.
- **EOP-14** — `registry_ids` GF-428 · `barrier_ids` BA-185, BA-206 · `notes` `notes/phase46/w1-a-alternative-sonnet.md`, `notes/phase46/w1-o-external-problems-sol.md`. The equivalence resolves no unconditional all-digit question.
- **EOP-15** — `registry_ids` GF-425, GF-426 · `barrier_ids` BA-204 · `notes` `notes/phase46/w1-o-external-problems-sol.md`, `notes/phase46/s0-audit-phase45-sol.md`. Keep the published and prior proper-support attributions already in the record. The arbitrary-support irrationality assertion remains open.

### Occurrence benchmark cross-links

In [occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml) append to `registry_ids` only. Preserve the measured target, alignment, frequencies, gaps, sources, evidence and status in each row. For OB-24–OB-26, the existing GF-365 cross-link picks up the new Lean citations in the portal. Its existing paper source remains valid for the quantitative row wording.

- **OB-01, OB-05, OB-10, OB-15** — no additions. Binary individual digits are already tracked separately from staying pairs. The source notes already distinguish conditional superlogarithmic bounds where applicable.
- **OB-02** — GF-410, GF-428. The affine comparison and universal equivalence leave √2 in radix 3 open.
- **OB-03** — GF-403, GF-409. Conditional certificate methods for specified decimal digits.
- **OB-04, OB-09, OB-14, OB-19** — GF-403, GF-404, GF-406. The union bound for staying pairs leaves each individual word and every-word recurrence separate.
- **OB-06, OB-11, OB-16** — GF-403, GF-410. Guarded returns and the affine comparison for ternary digit one.
- **OB-07, OB-12, OB-17** — GF-403, GF-410, GF-412. Keep alignment with each individual quaternary digit.
- **OB-08, OB-13, OB-18** — GF-403, GF-409. Guarded returns and the sharp conditional decimal moment test.
- **OB-20, OB-22, OB-23, OB-27** — no additions. The new Stoneham papers concern other observation radices or different targets, and the E(2) bound is already credited.
- **OB-21** — GF-416, GF-417. Aggregate recurrence and logarithmic stitch comparison leave the every-word target open.
- **OB-24, OB-25** — GF-414, GF-415, GF-418. Gap and joint comparisons preserve the prior all-word lower bound.
- **OB-26** — GF-414, GF-418. This row is α(3,5) in radix 6, distinct from OB-22–OB-23.
- **OB-28** — GF-384, GF-385, GF-432. These concern the dyadic-chain underlying the reflected Fermat value. Keep GF-298 as the direct occurrence theorem.

**Freeze BC-01–BC-50 and BF-01–BF-27 byte for byte.** This includes rosters, statuses, summaries and records' own links. Phase 46 settles zero classical normality benchmark statuses. BC-28 and BC-30 are cited from their new results with their existing identities. The occurrence roster remains OB-01–OB-28 and the external problem roster remains EOP-01–EOP-15.

### Phase 38 inventory

The Phase 38 validator reads [coverage-manifest.toml](../phase38/coverage-manifest.toml) and [representation-graph.json](../phase38/representation-graph.json) under `notes/phase38/`. The similarly named paths under `docs/atlas/` and `docs/data/` do not exist at the pin. Its other inputs are `docs/registry/*.toml`, `docs/atlas/barriers.toml`, `docs/atlas/expansions.toml` and the fixed BC and BF rosters. All are read-only to the validator.

1. Append one `[[entry]]` per GF-402–GF-441 to the manifest in numeric order. Use the `inventory` comment value in §2 for `category` and use the literal title followed by “. ” and the literal registry statement for `reason`. Update the existing GF-322, GF-364, GF-365, GF-384 and GF-385 reasons using the same rule with their revised statement and a sentence giving the relevant kernel/written scope from §1. Preserve their categories. Set `total = 621`, `count_representation_synthesis = 170`, `count_transfer_tool = 130`, `count_cancellation_rationalization = 72`, `count_limitation = 93`, `count_target_constant = 151` and `count_not_presently_relevant = 5`. Keep the original Phase 38 provenance fields.
2. Append one node per new result, ID `TT-P46-NNN` with NNN equal to the GF suffix, `kind = "transfer_theorem"`, `registry_ids = ["GF-NNN"]`, `label` equal to the title, `statement` equal to the registry statement and `evidence_level` equal to the standing label in §2. `transfer_theorem` is the existing typed result-node kind used by the Phase 45 addition. Use `benchmarks = ["BC-30"]` on 407, `["BC-28"]` on 408, `["BC-49"]` on 414–418, and an empty array otherwise. Add `K-P46-EULER-E3` with `kind = "classical_constant"`, `label = "Euler's product E₃"` and `benchmarks = ["BC-28"]`.
3. Append one node per barrier, ID equal to its BA identifier, `kind = "barrier"`, `label` from `name`, and copy `category`, `registry_ids`, `expansion_ids`, `benchmarks`, `target_property`, `statement`, `witness_or_bound`, `bypass_conditions` and `evidence_level`. Append one obstruction edge per barrier, E-0590–E-0620, pairing BA-185 with E-0590 and incrementing both by one. The source is the new BA node, the target is the graph target in the comment above its row in §3. A bare new result ID in that comment is `TT-P46-NNN`, while GF-385 is `TT-P45-385`. Use `property = "any"`, `edge_type = "obstruction"`, `status = "blocked"`, both hypothesis arrays empty, `source_ids` equal to the registry IDs followed by the BA ID, `evidence_level` copied from the barrier, `description` equal to the barrier name and `blocked_property` equal to its `target_property`. BA-215 blocks a route only under its stated premise.
4. Append the following four nodes with `kind = "hypothesis"`, `status = "open"`, and use the displayed prose for both label and statement if a short label is needed. The IDs identify gaps.

   - `H-P46-HEXAGON-LN2`, `registry_ids = ["GF-402","GF-441"]`: Verify the binary restricted exponent-one bound for ln 2 independently of the cited external preprint.
   - `H-P46-LATE-RETURNS`, `registry_ids = ["GF-403","GF-421"]`: Prove the target-specific arbitrarily late guarded return in the prescribed radix, word and phase for the chosen named constant.
   - `H-P46-GAP-DIGITS`, `registry_ids = ["GF-414","GF-418"]`: Prove the normalized maximal clipped-gap one-digit imbalance tends to zero in the specified observation radix.
   - `H-P46-GAP-WORDS`, `registry_ids = ["GF-414","GF-418"]`: Prove the normalized maximal clipped-gap imbalance tends to zero at every fixed word width in the specified observation radix.

5. Append the exact edges below. All begin with empty `required_hypotheses`. A displayed hypothesis is the single `missing_hypotheses` value and makes the edge `conditional_implication`, `route_gap`, `Open`. The others have an empty missing array and use `sufficient_implication`, `established`, `Paper proof`. `source_ids` contains the single GF ID of the new target. Use the final phrase as `description`.

   - **E-0621** `K-LN2 → TT-P46-402`, `effective_rate`, `H-P46-HEXAGON-LN2`. All-prefix unwrapped mass above the squared-logarithmic scale.
   - **E-0622** `K-LN2 → TT-P46-403`, `any`, `H-P46-LATE-RETURNS`. Recurrence by certified late returns for the specified logarithm word.
   - **E-0623** `K-PI → TT-P46-403`, `any`, `H-P46-LATE-RETURNS`. Recurrence by certified late returns for the specified π word.
   - **E-0624** `K-E → TT-P46-403`, `any`, `H-P46-LATE-RETURNS`. Recurrence by certified late returns for the specified e word.
   - **E-0625** `EA-33 → TT-P46-416`, `effective_rate`. Superlogarithmic ternary counts for the proved pair families.
   - **E-0626** `EA-33 → TT-P46-415`, `joint_uniformity`. Product uniformity on positive-length synchronous cleared windows.
   - **E-0627** `EA-33 → TT-P46-414`, `normality`, `H-P46-GAP-WORDS`. Normality at radix 20 or 40 requires the corresponding uniform clipped-gap word test.
   - **E-0628** `EA-33 → TT-P46-414`, `simple_normality`, `H-P46-GAP-DIGITS`. Simple normality at radix 20 or 40 requires the corresponding uniform clipped-gap digit test.
   - **E-0629** `K-EULER-CUBE → TT-P46-407`, `word_frequency`. Mixed and extreme word laws for BC-30 and its aligned power radices.
   - **E-0630** `K-P46-EULER-E3 → TT-P46-408`, `word_frequency`. Digit and gap laws for BC-28 in all ternary power radices.
   - **E-0631** `EA-33 → TT-P46-417`, `effective_rate`. Logarithmic stitch errors and the signed extreme-word adjustment.
   - **E-0632** `EA-33 → TT-P46-418`, `effective_rate`. Unbounded changing-pair counts on macroscopic pre-clearing subwindows at radix 20 or 40.

6. Refresh the statement and evidence for `TT-P44-322`, `TT-P45-364`, `TT-P45-365`, `TT-P45-384` and `TT-P45-385` from §1, labeling the whole records respectively Lean-supported paper proof, Lean-supported paper proof, Lean-supported paper proof, Kernel-verified and Lean-supported paper proof. For `H-P45-CHAIN-BINARY-TWO`, keep status `established`, change the label to “Kernel-verified binary first-period-two bias”, use the GF-384 indexed prefix bound for the statement and set `registry_ids = ["GF-384"]`. For E-0557 set `source_ids = ["GF-384"]`, clear `required_hypotheses`, set `evidence_level = "Kernel-verified"` and set `description` to “Lean proves simple nonnormality for every strict chain with first period at least two, including the binary first-period-two case.” For E-0553 change `evidence_level` to `"Lean-supported paper proof"` and keep its quantitative scope. Keep E-0552 `route_gap` and its missing positive lower defect densities. Existing compositions and graph root constants retain their IDs.
7. After the change expect 621 manifest rows, 638 graph nodes, 632 graph edges and seven existing compositions. In `scripts/phase38_validate_inventory.py`, change the hard-coded checkpoint test in `main()` from `len(reg) != 581` to `len(reg) != 621`, and change its diagnostic from “the Phase 45 inventory expects 581” to “the Phase 46 inventory expects 621”. Keep the dynamic coverage and reference checks. Run `python3 -B scripts/phase38_validate_inventory.py`. There is no module node kind in the graph, so the two module additions belong in the topic map, theorem index and formalization coverage. Do not substitute a graph module node or add a second manifest.

## 6. File ownership and integration order

### W4-A · Registry, atlas and inventory sources

W4-A owns exactly these ten paths:

- `docs/registry/GF.toml`
- `docs/atlas/barriers.toml`
- `docs/atlas/BARRIERS_SCHEMA.md`
- `docs/atlas/formalization-coverage.toml`
- `docs/data/topics.toml`
- `docs/benchmarks/open-problems.toml`
- `docs/benchmarks/occurrence-benchmarks.toml`
- `notes/phase38/coverage-manifest.toml`
- `notes/phase38/representation-graph.json`
- `scripts/phase38_validate_inventory.py`

Change `status_as_of` to Phase 46 in the barrier schema's value cell as well as in the atlas meta table. The validator reads allowed values from the schema itself. W4-A can check its complete source patch on Hail in a disposable verification copy by generating the declaration index and portal there. Return only the ten listed paths in the W4-A change.

### W4-B · Surveys and generated outputs

W4-B owns the four prose files `README.md`, `docs/principal-results.md`, `docs/open-problems.md` and `docs/survey.md`. It also owns the entire generator output allowlist below, including `docs/framework.md` and `docs/guide-newcomers.md` if their generated blocks ever differ. Their prose is outside this wave's edit list. W4-B authors the four prose files in parallel with W4-A, then generates derived output once on the combined sources. The generator step can be a second W4-B commit made on a tip that contains both tracks, or captured in the single integration commit if combining the tracks before commit. It must not be based on W4-B's parallel tip alone, because its new links target W4-A result anchors. W4-A never publishes changes to any file in the W4-B allowlist.

- `scripts/readme_theorems.lean` with `NORMALITY_UPDATE_THEOREM_INDEX=1` rewrites `docs/data/declarations.json` and the README's LEAN THEOREM INDEX block. It then runs `scripts/portal.py build`. The index generation at the pin starts from 3,112 entries and must add the 16 CrossRadixStoneham theorems and 19 DigitRecurrenceConsolidation theorems, for 3,147 in total. The 12 authored definitions are tracked by the formalization coverage map.
- `scripts/portal.py build` wholly generates `docs/results.md`, `docs/theorems.md`, `docs/figures.md`, `docs/data/checkpoint.json` and `docs/benchmarks/progress.md`. The checkpoint cache may stay byte-identical because it resolves at its existing pinned commit. The benchmark progress file is generated from the frozen BC/BF rosters and may also stay byte-identical.
- The portal updates PAPERS and FAMILIES markers in `README.md` and existing FIGURE markers in `README.md`, `docs/survey.md`, `docs/framework.md`, `docs/guide-newcomers.md` and `docs/open-problems.md`. The portal reads and writes whole files when generated blocks differ. The prose outside those markers and all of `docs/principal-results.md` are hand-maintained.
- The figure generator owns `assets/figures/figures.json`, `assets/figures/data/*` and the paired `assets/figures/<slug>-light.svg` and `assets/figures/<slug>-dark.svg` files. With `--pdf` it also owns `assets/figures/pdf/<slug>.pdf`. These are separate from the portal's Markdown output. At the pin the figure generator's computed text outputs equal the committed files. This wave adds no figure, slug or generator input, so expect zero figure changes and run its read-only check. Any deliberately authorized later figure change goes through its generator and W4-B's derived path ownership.
- The site build is separate from the portal. Use its existing deployment workflow after the integration if asked, with any local verification build written outside the source checkout. This blueprint assigns no site source, Lean source, manuscript or fixed-roster edits to either track.

### W4-B prose anchors

1. **README.md** — add “Phase 46 results across the four research objectives” under “Two statements to begin with” immediately before “Phase 45 results across the four research objectives”. Lead the new section with the all-chain Lambert theorem or the classical cross-radix Stoneham specialization, define its notation and link a Lean declaration and a written proof. Use one compact paragraph or bullet for each group below, with direct evidence links. In the historical Phase 45 “Lambert chains and digit laws” bullet at pinned line 32, replace the computability and binary-exception wording with §1. In the adjacent “Stoneham and factorial problems” bullet add the kernel citation for the strict cross-radix bound, preserving the paper rate and ternary qualification. Update “Open problems and limitations” and “Reading paths” to point to the new survey section and the existing benchmark registries.
2. **docs/principal-results.md** — add “Phase 46 results” above “Phase 45 results” and an entry in “Contents”. Present the statements below with their exact evidence. At pinned line 10, update the historical “Lambert chains and discrepancy” bullet with §1. In “Phase 45 results”, update “Stoneham and factorial transfers” to distinguish the kernel qualitative conclusions and written deduction. In “Open problems and limitations”, add the exact remaining aggregate and named problems, and link the new Phase 46 section from “Reading paths”.
3. **docs/open-problems.md** — extend “Phase 46 additions to the external registry” with EOP-01/02 pair deficiency and the three gap tests, EOP-03–05 factorial and powers-of-two restrictions, EOP-08–10 conditional or guarded progress, EOP-12 exact/effective chain wording, and EOP-13–15 equivalence and proper-support progress. Link the relevant EOP registry and BA records. Update “Stoneham-type numbers” with the actual and stitched scope and distinct joint/individual statements, and “Classical constants” with the intended status wording where those items appear. Update the historical “Phase 45 open problems and proved limitations” Stoneham item to use the newer Lean citations. Preserve published attributions and existing open statuses.
4. **docs/survey.md** — add “Phase 46 additions” before “Phase 45 additions”. Use one paragraph per mathematical group below. In “Results by topic”, add links under “Stoneham polynomial images and products”, “Exact discrepancy and symbolic spectra”, “Rational-orbit certificates”, “Complementary coverage and rigidity” and “Classical constant arithmetic”. In “Open problems and limitations”, link the barrier atlas and the two Phase 46 benchmark registries. Preserve the Phase 45 summary while correcting any unconditional chain computability phrasing. Generated FIGURE blocks remain generator-owned.

The exact survey groups and citations are:

- **Finite-order uniformity and occurrence** — GF-403–GF-411, GF-421–GF-422, GF-431 and GF-436. Highlight the exact mixed and extreme counts for BC-30 and the marked-position law for BC-28, plus the explicit integer lift in binary. Summarize which occurrence deductions require named-target return estimates or stationary rows.
- **Nonnormality and digit distributions** — GF-384, GF-385, GF-414–GF-420, GF-425–GF-426, GF-429–GF-430, GF-432–GF-435 and GF-440. State the all-chain bias at its kernel scope, the sharp open-interval one-frequency enclosure in writing, and the finite theta and Markov certificates with the exact hypotheses. Give the improved elementary positive partition deadline and keep the existing analytic comparison.
- **Cross-radix Stoneham** — GF-364, GF-365 and GF-413–GF-418. Include α(3,5) in base 6 and α(2,3) in bases 5·2ᵖ for p ≥ 2. The kernel bounds the limsup and lower word frequencies. The written quantitative estimate supplies the all-prefix power saving. State the selected-window joint law, actual pre-clearing digit changes, ternary pair-language recurrence and signed extreme-word stitch correction. Leave ternary normality, individual ternary recurrence and the gap aggregate tests open.
- **Limitations, elementary obstructions and named open questions** — GF-402, GF-423–GF-424, GF-427–GF-428, GF-437–GF-439, GF-441 and BA-185–BA-215. Include the sharp multiplier threshold, the all-base discrepancy atlas at real thresholds and its effective rational-threshold limit, and the structural Erdős and Mahler reductions. Keep the prospective π/logarithm preprint implications Conditional. Link the existing P1/P2 notes for manuscript and benchmark provenance where useful.

Link checked-in proof notes and relevant Lean source lines. Before adding a Phase 46 verification link, check that `notes/phase46/verification.md` actually exists and is committed. It is absent at the blueprint pin. W4-B can cite the existing [R5](r5-review-lean-sonnet.md), [R8](r8-review-w3-sonnet.md) and replay notes for their measured scopes. Carry the cross-provider/human-review distinction into the new survey sections.

### Integration gate

Use Hail over SSH for the Linux gate from a checkout containing both tracks. Run `lake build`, `lake env lean Audit.lean`, `lake env leanchecker NormalityChecker.CrossRadixStoneham` and `lake env leanchecker NormalityChecker.DigitRecurrenceConsolidation`. Run `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` and `python3 -B scripts/portal.py build`. Run the read-only checks `python3 -B scripts/portal.py check`, `python3 -B scripts/phase29_constraint_synthesis.py` and `python3 -B scripts/phase38_validate_inventory.py`. The portal check includes the figure freshness check and both benchmark validators. Where available, run the repo's full `scripts/verify.sh` gate on Hail. Inspect the rendered GitHub Markdown for changed or added formula content including narrow-width rendering. Compare generated files to their ownership allowlist, test that each added result and proof anchor resolves, and run `git diff --check` and `git status --short`. The blueprint's own commit is documentation only. These commands belong to the subsequent integration unless stated otherwise.
