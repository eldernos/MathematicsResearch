# Research roadmap for Phases 78–83

**Next programme** · [Phase 85 dispatch](phase85-dispatch.md) · [Phase 84 results](../notes/phase84/Results.md) · [Phase 84 dispatch](phase84-dispatch.md) · [Assessment of the unchanged logarithm](phase84-logarithm.md) · [Phases 84–89 proposal](../notes/phase83/Consolidation/proposed_roadmap.md)

*Proposed programme · 19 December 2026 · Starting point [78231391](https://github.com/eldernos/MathematicsResearch/commit/7823139193cb44a1836ba78dd343b43c3e3334b5) on main, after Phase 77 and the documentation audit.*

**[Phase 83 results and handoff](../notes/phase83/Results.md)** · [Phase 83 dispatch instructions](phase83-dispatch.md) · [Second programme review & Phase 84–89 proposed roadmap](../notes/phase83/Consolidation/proposed_roadmap.md) · [Manuscript status](../reviews/phase83/Publication.md)

The Phases 78–83 programme completed at Phase 83 close. The [second programme review](../review/Review.html#roadmap) and [proposed Phases 84–89 roadmap](../notes/phase83/Consolidation/proposed_roadmap.md) record the track dispositions (keeping the initialized recurrence route `GF-592`/`BA-312` paused) and the five ranked Phase 84+ starting priorities.

[Phase 82 results and handoff](../notes/phase82/Results.md) · [Phase 82 instructions](phase82-dispatch.md) · [Manuscript status](../reviews/phase82/Publication.md)

[Phase 81 results and handoff](../notes/phase81/Results.md) · [Phase 81 instructions](phase81-dispatch.md) · [Block-permutation packet](phase81-blocks.md)

[Phase 80 results and handoff](../notes/phase80/Results.md) · [Phase 80 instructions](phase80-dispatch.md) · [Original selector packet](phase80-selector.md)

[Phase 79 results and handoff](../notes/phase79/Results.md) · [Phase 79 instructions](phase79-dispatch.md) · [Original Q79 packet](phase79-q79.md)

[Phase 78 results and handoff](../notes/phase78/Results.md) · [Original Phase 78 instructions](phase78-dispatch.md)

**What can be learned about a number by changing its representation?** Keep a named digit of an unchanged classical constant as a demanding test. Also pursue results on irrationality, transcendence, algebraic independence and the information needed to recover them. For instance, changing the positions of reciprocal-prime blocks can change their digit law. Changing the degree of the allowed bases may instead reveal the algebraic degree of the same target.

This is the working plan following the [review's six tracks](../review/sections/60-roadmap.html). The review records the earlier recommendation. The [research directions](research-directions.md) give the precise tests on the original numbers. The [state page](state.md) and [registry](results.md) record what has been established. **All proposed claims and experiments below and in the two accompanying notes are Open unless a result or external source is cited for that precise claim.** Phase numbers indicate order of work.

## Decisions after the audit

- **Keep the recurrence stop rule.** Separate marginal information has already failed. The first question is whether the *same* counterexample survives all the proposed observations together. Only a new constraint on the initialized arithmetic justifies extending the chain of implications.
- **Start the partition problem one step further on.** The [posted source, Theorems 2–3](../papers/public-2612/normal-partitions/source/partition.txt) and [comparison](../papers/public-2612/README.md#post-posting-check) are now in the repository. [LS-19](results.md#ls-19) is a subsequent alternative. The remaining gap is the order of the quantifiers on thin classes and infinite unions.
- **Retire completed organization work.** Use the existing build units, source inventory and drift checks. Replace the old cleanup milestones with mathematical checks. For example, [GF-322](results.md#gf-322) already has the [binary transition equivalence in Lean](../NormalityChecker/DigitRecurrenceConsolidation.lean#L172). Its nearest-integer and guarded-window deductions are the remaining targets.
- **Use the same examples across tracks.** Logarithm partitions test whether information about selected parts survives addition. [Prime representations](prime-representations.md) isolate placement, infinite tails and ordering. [Representation geometry](representation-geometry.md) asks which observations survive a change of base or formula. A result on intrinsic arithmetic is a separate research outcome. Apply the [four standing objectives](research-objectives.md) to its digit consequences and limitations.

## Sequence and decisions

The first mathematical question in each row has priority. The paired study can proceed independently unless it names an input from an earlier phase. At each review carry forward a proved statement, a counterexample, or the precise missing implication. A failed attempt alone leaves a question open.

| Phase | Primary question from the review | Paired study | Decision at close |
| --- | --- | --- | --- |
| 78 | Which combinations of Pell observations still permit avoidance? Can the thin-partition quantifiers be strengthened? | Bound exceptional multipliers and compare the first two [prime constructions](prime-representations.md#one-block-two-placements). | Specify the largest data class actually excluded, or the constraint that defeats the model. Select one partition conjecture and one audited counting lemma for reuse. |
| 79 | Attack growing gaps and cost at zero background. Isolate the Lambert transfer in Lean. | Restore [reciprocal tails](prime-representations.md#restore-the-tails) and test [nearby algebraic bases](representation-geometry.md#algebraic-bases). | Decide which tail or approximation statements hold uniformly. Apply the two-phase recurrence rule. |
| 80 | Test one [zero-density selector](phase80-selector.md) per compact background, quantify its cost and seek an effective Lambert observable. | Study [prime order](prime-representations.md#change-only-the-order), [algebraic bases](representation-geometry.md#algebraic-bases) and [analytic deformations of π/e](representation-geometry.md#analytic-representations). | Which budgets and radices are proved? Which observable survives changing the formula? |
| 81 | Test [block selection and partitions](phase81-blocks.md), one ternary Stoneham mode and [joint tail coverage](representation-geometry.md#joint-tails). | Vary prime order, extend the base and analytic studies, begin four constant dossiers and audit rate inputs. | Which class costs and simultaneous unions survive? What connects coverage to independence and a mode to a digit count? Assess manuscript readiness. |
| 82 | Test transcendence, nonlinear normality and improved costs on the Phase 81 partition. Draft the sequel in parallel. | Connect approximation to joint tails. Test prime order, Stoneham sections, arithmetic inputs and the [conversion question](representation-geometry.md#conversion-and-the-search-engine). | Which statements hold for the same partition? Which classical bounds and formal proofs survive? What is ready for human review? |
| 83 | Test the field corollaries, analytic and real closure, and factorizations. Reconstruct held-out claims. | Advance Lean coverage, revise the local sequel for review and audit the programme since Phase 77. | Deliver the second review and a proposed next agenda. What can be stated in a preprint, and what specifically needs independent review? |

## Phase 78 starting work

### 1. Test exactly what the Pell observations determine

Start with the [initialized reader](../notes/phase71/Pell/README.md), [two controls](../notes/phase71/Pell/Controls.md), [projection theorem](../notes/phase71/Projection.md) and [BA-308](barriers.md#ba-308). Fix the event before choosing statistics. [GF-571](results.md#gf-571) reads the middle trit of **2√2** and transfers unbounded hits to the two outer trits of **√2**. A middle trit of √2 needs its own reader. The folded sufficient inequality can fail even when the true event occurs.

1. Write a table with one row per observation. Specify the index set, initial values, parity, scale windows, residue mesh, collision statistic and error tolerance. Preserve the exclusion of the slope 1/2 in GF-573. Distinguish exact finite constraints from weak limits and all late windows from a subsequence.
2. Check each existing control against that table. Try a **single** surrogate satisfying the joint list while avoiding the target on every sufficiently late tested row. A control that changes the initial point must say so. Failure of one sufficient test proves only a limitation of that test.
3. If a constraint rules the surrogate out, exhibit the violated equality or inequality and prove it for the actual rows. Try [GF-519](results.md#gf-519) and [GF-574](results.md#gf-574) on one sign in [GF-576](results.md#gf-576) or [GF-583](results.md#gf-583). Identify exactly where the initialized numerator enters. Compare with the [half-scale log 2 test](research-directions.md#1-test-the-original-logarithm) and [GF-587](results.md#gf-587) at the same cuts.

**Stop after Phases 78 and 79** if neither yields an unconditional, arbitrarily late success for one sign or coordinate on a genuine orbit. Write up whatever limitation was proved, pause this route and name the additional arithmetic input that would reopen it. A finite hit, another conditional reader or success for an unspecified multiple does not reset the clock. An unconditional success on a Pell or Padé coordinate advances this track immediately.

### 2. Determine which infinite unions can be controlled

Use the odd terms 2/(*m*·3ᵐ) of ln 2. Fix the translations before the partition, including zero for the unshifted conclusion. Keep the bases divisible by three. Thin means at most max(1, log-star *X*) indices through *X* per class, with the binary iteration of [LS-12](results.md#ls-12).

| Available input | What one partition provides | Remaining freedom |
| --- | --- | --- |
| [LS-15](results.md#ls-15) | All bounded nonconstant integer patterns, hence every nonempty proper union | Class zero can be large |
| [LS-16](results.md#ls-16) | Every class thin, all nonzero finite integer forms | Infinite unions unrestricted by this theorem |
| [LS-19](../notes/phase77/Results.md#4-repairing-a-thin-partition) | Every class thin, prescribed countable lists and patterns stabilizing along a chosen infinite subsequence | Arbitrary oscillation on that subsequence remains |

First try **one all-thin partition for every nonempty proper binary union**. Test a pattern alternating on the residual subsequence, then a family selected after seeing the partition. Keep translations fixed by [BA-309](barriers.md#ba-309). [LS-18](results.md#ls-18) allows signed coefficients depending on a gap bound. A binary obstruction must work with coefficients zero and one. If uniform control fails, specify the largest pattern family covered or give an adversary for a stated gap regime.

For Phases 79–80, quantify growing gaps, compare [LS-14](results.md#ls-14) with the fixed background zero, and change radix using native logarithm or polylogarithm series. Track the full sum separately via [LS-13](results.md#ls-13). Equal coefficients recover ln 2. Theorems about unequal coefficients leave that diagonal open.

### Counting studies ready alongside Tracks 1 and 2

- [Exceptional multipliers](representation-geometry.md#exceptional-multipliers) give a uniform counting target, a sparse sharpness example and a check against mistaking typical multiples for a named one.
- [Reciprocal primes](prime-representations.md) give a positive and a negative control using identical blocks. Settle multiplicity, arbitrary prefixes, carries and the counting constant before restoring any tail.

**Phase 78 handoff.** Prepare four independent notes covering the Pell constraints, partition quantifiers, multiplier counts and prime placements. Each should give the exact statement, a proof attempt, a source comparison and the strongest adversarial example. Test existing results first. Explore Mauduit–Rivat digit estimates for primes, Davenport–Erdős–LeVeque for the random orders and sum-product estimates for short orbits only after matching their averaging variables to the target. Record the first failed hypothesis when a transfer breaks.

At review, separate the strongest proved part from the next conjecture in each note. Move a result into the registry only with its evidence. For Phase 79 choose the surviving partition or cost question, the Lambert dependency and whichever of the two counting studies has a justified extension. No later phase depends on a successful proof of named-digit recurrence.

## Continuing commitments from the review

### 3. Stoneham across bases

For [EOP-01](benchmarks/open-problems.toml), pass from the superlogarithmic counts in [GF-416](results.md#gf-416) and [GF-417](results.md#gf-417) to positive lower density of one specified ternary pair-defect family of α₂,₃. Test a nonzero Fourier mode with the true start, incomplete last section and signed suffix correction. Require an explicit inequality connecting that mode to the chosen count. Compare a shifted-start counterexample. For BC-50 use [ST-35](results.md#st-35) and [GF-276](results.md#gf-276) to attack the exact plateau-residue bound at 4/11. A small numerical gap still needs a sign proof.

### 4. Lambert laws and their arithmetic inputs

State exactly the needed part of Ringer's Theorem 3.6 as a Lean hypothesis. Trace the five dyadic families through the [external dependency list](external-inputs.md) and [CC-67](results.md#cc-67). Seek an independent derivation. Separately bound the finite-prefix sampling error in [CC-68](results.md#cc-68) and identify an extremizing interval and exact discrepancy for the ordinary Erdős–Borwein law in [CC-59](results.md#cc-59). An enclosure for the limiting measure supplies no convergence rate. If the source changes or is refuted, reassess dependent results immediately.

### 5. Uncovered constants and families

For [*e*<sup>π</sup>](constants/bc-14.md), [2<sup>√2</sup>](constants/bc-15.md), [Γ(1/4)](constants/bc-19.md) and [Γ(1/3)](constants/bc-20.md), record the exact effective lower bound available for each linear form, its exceptional set and the resulting transition count. Qualitative transcendence alone supplies no numerical exponent. If the search fails, distinguish missing literature from a proved obstruction. For BF-13 and BF-14 test whether the support-width estimates near *N*√(log *N*) suffice for membership in *K*₂ of E₂⁴ or P₂. Check [GF-17](results.md#gf-17) and [BA-115](barriers.md#ba-115) for their actual scope. Keep simple normality and disjunctivity of [BC-29](constants/bc-29.md) separate.

### 6. Formalization and review

Compare each headline with the [current declarations](theorems.md) before choosing a proof. In order, check the remaining GF-322 implications, the ±1/2 oscillation and 1/8 and 1/5 density endpoints of [GF-442](results.md#gf-442), the specific [729-edge table](../notes/phase73/Results.md) for GF-581, then GF-575, GF-566, GF-578 and GF-579. Reconcile the [historical coverage inventory](atlas/formalization-coverage.toml) with the registry. A formal implication still needs its premises.

At phase close use the [eight-step checklist](../AGENTS.md#closing-a-phase), including Hail verification and the receipt before pushing the phase branch. Keep [benchmark statuses](benchmarks/SCHEMA.md) and [evidence labels](verification.md) separate from conjectures and finite measurements. Track manuscript readiness against the [current inventory](../papers/README.md), including P, O and Paper II. Obtain human priority searches for selection, Euler-cube coverage, the Schiffer comparison, cap-two constructions and the new proposals. Seek specialist review for OP-01, Euler's cube, partitions and Lambert transfer. A substantive referee objection takes precedence over new work. Cross-model review is not independent human peer review.
