# Phase 78 dispatch · Recurrence, thin partitions and prime placement

*Prepared 20 December 2026. Instructions for a future run. No Phase 78 result is claimed here.*

## Start the phase

Copy the following into the coordinating thread when ready to run.

> Execute Phase 78 from the commit containing this brief on research/roadmap-78-83. Read AGENTS.md, docs/phase78-dispatch.md and the linked roadmap. Create or resume research/phase-78-recurrence-and-representations with the roadmap and dispatch in its ancestry. Leave main untouched. Coordinate all four packages A–D with isolated T3 Code worktrees and independent cross-provider review. Pursue proofs and counterexamples, resolve objections and integrate only supported claims. Follow the phase-close checklist on Hail, commit the verification receipt and push the phase branch to origin. Report the verified revisions, results by evidence, open implications and Phase 79 choices. Do not merge, post a manuscript or start Phase 79.

**Purpose.** Test which observations force a digit, which unions one thin partition controls, how often multiplier recurrence fails and what changes when identical prime blocks move.

[Roadmap](research-roadmap.md) · [Original-number tests](research-directions.md) · [Representation geometry](representation-geometry.md) · [Prime constructions](prime-representations.md) · [Evidence rules](research-objectives.md) · [Phase folders](guide-contributors.md#phase-folders)

## Coordinator instructions

### Before assigning work

1. Inspect status, branch, worktrees and history. Record the dispatch commit and tree, each child base and toolchain. Start from this brief's commit after roadmap `71c73534` and audit `78231391`. Resume an existing phase branch safely. Preserve unrelated changes.
2. Check the [Phase 77 notes](../notes/phase77/Results.md) and [receipt](../reviews/phase77/Verification.md). Record baseline warnings. Confirm SSH to Hail, isolated checkouts, history and packages. Transfer commits by Git bundle if needed before publication.
3. Before **each multi-child wave** and after a rate limit, read `C:/Users/chaos/.agents/model-routing-guide.md` and run `node C:/Users/chaos/.agents/tools/check-subscription-usage.mjs --brief`. Check T3 capabilities once before the first delegation, then follow its refresh rules. Use the live provider inventory and quotas. Never route Claude through Cursor.
4. Use `delegate_task` with `isolation: "worktree"`. Give each child its exact base SHA, common instructions, assigned section and output path. Require a base check before edits. Batch disjoint tasks within capacity. Follow returned wait instructions and completion notifications. No polling loops or sleeps.

### Assignment plan

| Package | First choice of builder | Independent review | Exclusive research folder |
| --- | --- | --- | --- |
| A · Joint Pell controls | OpenAI Astra | Anthropic Opus | notes/phase78/Pell/ |
| B · Thin logarithm partitions | Anthropic Opus | OpenAI Astra | notes/phase78/Partitions/ |
| C · Exceptional multipliers | OpenAI Sol or Astra | Antigravity Neon | notes/phase78/Multipliers/ |
| D · Reciprocal primes | Antigravity Carbon | OpenAI Astra or Anthropic Sonnet | notes/phase78/Primes/ |

These are routing preferences. Match reviewer and builder to different model families and subscription pools. Use Copilot for bounded source or replay checks and Cursor Grok 4.7 with fast mode off or Antigravity Neon/Argon for routine reviews when available. If capacity is tight, start A and B first. Do not let a stalled package block the others.

| Wave | Work | Exit condition |
| --- | --- | --- |
| 1 · Mathematics | A–D in parallel. Each builder checks prior work, attempts both directions and writes a note with a precise claim and strongest control. | Four committed handoffs, including partial or negative findings. Coordinator identifies the exact surviving statements. |
| 2 · Challenge | Give a fresh reviewer each exact claim, proof, sources and checker at a commit containing that work. Ask for reconstruction before verdict. | Findings by claim with a witness or missing step for each objection. Reconcile contradictory reports mathematically. |
| 3 · Repair and formalize | Repair supported claims. Assign Lean work only for statements whose types and hypotheses are stable. Independent packages may proceed together. | New proofs and finite evidence replayed, scope checked, material changes re-reviewed on their new commits. |
| 4 · Integration | Coordinator incorporates accepted commits, records open questions, updates the review, checks the combined tree and closes the phase. | Receipt for the verified content commit, pushed phase tip and a Phase 79 decision record. |

Commit accepted work on the coordinator branch before dispatching dependent worktrees. A fresh review or re-check is a new task. Include the exact revision and relevant prior objections. Do not make a reviewer reconstruct uncommitted changes.

### Common instructions for every builder

> Work only in the assigned folder in your prepared worktree. Read the phase brief and the sources named in your section. Do the work yourself. Start no children. Do not modify shared indexes, benchmarks, root imports, audits, the running review, published copies or generated files. Do not push. Write a proof or research note as README.md in the assigned folder. If a calculation matters, put its exact checker, inputs and expected output alongside it. Commit your files. Return the base and head SHAs, file list, exact claims, evidence and dependencies, replay commands and outcomes, strongest objection, unresolved step and suggested next test. Report a blocker promptly and continue independent work.

For each claim give the domain, quantifier order, conventions, constants and boundary cases. Compare the strongest prior result by theorem and section. Identify which implications are inherited, proved here or still assumed. For outside results give authors, version, theorem or page, stable URL and a check of applicability. Test the strongest claim against a deliberately hostile example. A failed search is neither a proof of novelty nor a barrier.

Use exact integers, rationals or certified intervals for consequential decisions. Include ordinary and boundary cases, at least one negative control and an independent check of the crucial identity. A finite prefix cannot certify eventual avoidance or infinite occurrence. Record an inconclusive computation as such.

## A · Can one surrogate pass the combined Pell tests?

**Inputs.** [Initialized Pell reader](../notes/phase71/Pell/README.md), [two controls](../notes/phase71/Pell/Controls.md), [projections](../notes/phase71/Projection.md), [separation §4](../notes/phase71/Pell/Separation.md), [BA-308](barriers.md#ba-308), [Lean reader](../NormalityChecker/Phase71Pell.lean), [signed tests](../notes/phase72/Quadratic.md) and [paired cuts](../notes/phase74/Results.md).

**Event.** At row ℓ ≥ 2 let *p* + *q*√2 = (1 + √2)ᶩ, *P* = *pq*, *j* = ⌊log₃ *P*⌋, *t* = 3ʲ, ε = (−1)ᶩ, *a* = {*tp*/*q*} and τ = *t*/*P*. Test whether {*2a* − ετ} lies in [1/3, 2/3). Check this against the exact integer reader. Its digit is at position *j*+1 of **2√2**. Infinitely many such hits imply both outer trits recur in √2. Treat a middle trit of √2 as a separate event.

1. Build a table with columns for the true rows, each old control and the proposed joint model. For each cell give a proof, counterexample or explicit gap. Separate the actual scale and parity law, uniform residue marginal if assumed, fixed congruences, exact denominator, within-row shifts, consecutive updates, initial value, and each of the next two constraints. Mark conjectured inputs on true rows.
2. Demand the GF-573 law for every **fixed** slope *c* ≠ 1/2 on growing consecutive blocks with its allowed parity and scale restrictions. Every weak limit must give zero mass to sets of Hausdorff dimension below one. Uniform distribution is a different assertion. For GF-574 §4 check the maximum common prefix is *o*(*j*) among distinct coordinate-offset pairs for *a*, τ and the corrected double, including overlaps and complements through each fixed multiple of *j*. Separate this consequence from the full multiplicative lower bound.
3. First test the analytic marginal model in Controls §1 under the nonexceptional projections. Audit critical points, conditioning and any grid perturbation. Then test whether the changed-initial-point model of §2 supplies the missing marginal and projection laws. Try to combine the constraints on **one** sequence. Require eventual avoidance of the event itself. For a stronger statement about all cuts, include offsets 0 and 1 with their correct lifts.
4. If a model breaks, isolate the first incompatible condition. Check the full pair of congruences before assuming any freedom to choose a numerator. Try [GF-519](results.md#gf-519) and [GF-574](results.md#gf-574) on one genuine sign of GF-576 or GF-583. Compare with [the ln 2 half-scale test](research-directions.md#1-test-the-original-logarithm) only if the same new input survives at the required cuts.

**Accept** a precisely delimited simultaneous countermodel, an incompatibility theorem, or an unconditional arbitrarily late success on a genuine coordinate. A partial result must name the subset of constraints and what it adds to BA-308. Neither stitching together different controls nor missing a sufficient minorant proves the target limitation. Record whether Phase 78 earned an unconditional late success. The two-phase decision is due after Phase 79.

## B · Can every class be thin for all proper unions?

**Inputs.** [Posted Theorems 2–3](../papers/public-2612/normal-partitions/source/partition.txt), [post-posting comparison](../papers/public-2612/README.md#post-posting-check), [Phase 76 proofs](../notes/phase76/Results.md), [Phase 77 §4](../notes/phase77/Results.md#4-repairing-a-thin-partition), [repair](../NormalityChecker/Phase77Repair.lean), [adversary](../NormalityChecker/Phase76Adversary.lean) and [BA-309](barriers.md#ba-309).

**Target.** For every countable list of real translations containing zero, seek one partition of the positive odd integers into infinitely many infinite classes. Each class must have at most max(1, log-star *X*) members through every *X* ≥ 1, using the binary iteration of LS-12. For every nonempty proper subset of labels, every listed translation and every integer base divisible by three, the translation plus the sum of 2/(*m*·3ᵐ) over that union must be normal in that base.

1. Tabulate LS-15, LS-16, LS-18 and LS-19 against this statement. Reproduce the role of the residual set and the infinite subsequence *J*. Distinguish finite forms, prescribed countable lists, eventually constant restrictions and arbitrary unions. The posted partitions and LS-19 are alternatives.
2. Test an indicator alternating along the chosen *J*, then an arbitrary subset selected after the partition. Locate the exact term in the repair proof that ceases to be a finite rational correction. Try uniform block estimates over all binary choices, charging the number of patterns against the actual error bound. Check all prefixes, infinite extensions and small values of log-star.
3. For a negative answer, fix a permissible translation list first. For **every** admissible partition exhibit a nonempty proper binary union, a listed translation and an allowed base witnessing failure. Check if LS-18 can be made binary without losing the gap hypothesis. A growing-gap construction is a required stress test for any proposed universal obstruction.

**Accept** a theorem for the target or its negation, a larger explicitly described family for one all-thin partition, or a sharp obstruction for a stated class of partitions. A post-selected translation, signed coefficients outside {0,1}, or failure of one construction cannot refute the target. Leave the all-ones diagonal and normality of ln 2 separate. Hand off one precise residual-pattern or fixed-background cost question.

## C · Count exceptional multipliers in every interval

**Inputs.** [Counting proposal](representation-geometry.md#exceptional-multipliers), [Phase 55 source comparison](../notes/phase55/w1-q-allbase-priority-astra.md), [Phase 57 priority audit](../notes/phase57/w1-e1-farey-lit-audit-sonnet.md), [GF-505](results.md#gf-505) and [the Farey witness in Lean](../NormalityChecker/Phase56ClassicalRecurrence.lean#L827).

**Target.** Fix *b* ≥ 2, irrational *x*, *M* ≥ 1, an interval of *M* consecutive positive integers and a finite list of nonempty forbidden base-*b* words. Let *E* count multipliers *m* in that interval for which the expansion of *mx* eventually avoids **all** listed words. Let *A*(*k*) count length-*k* strings containing none of them. Include leading zeros and overlapping starts. Prove or refute

~~~math
E\le A(k),\qquad k=1+\lfloor\log_b((b+1)M)\rfloor.
~~~

1. Seek arbitrarily late common cuts *n* where every 1 ≤ *q* ≤ *M* has ‖*qbⁿx*‖ ≥ 1/((*b*+1)*M*), with distance to the nearest integer. Compare consecutive approximations using their actual two denominators. Test coincident centers, wraparound, equality and *M* = 1. Explain why indefinitely tracking exact successors forces rationality.
2. Choose a common cut beyond all relevant last occurrences. Separate the selected points modulo one using **differences** of multipliers. Inject them into distinct allowed cylinders. Test *k* shorter than a forbidden word and intervals starting far above *M*. Give the separate union bound for missing at least one word.
3. For one digit, derive an explicit constant at exponent log base *b* of (*b*−1). For *b* ≥ 3 check sharpness on the number with ones at factorial positions *j*! for *j* ≥ 3. Count positive multipliers below powers of *b*, justify absence of late carries for each fixed multiplier and handle the missing zero by complementation. In binary every irrational has both digits recurrent.
4. Derive the finite-language growth consequence with the correct polynomial or subexponential factors. Check boundary words across isolated copies before asserting sharpness for longer words. Compare the uniform finite count to the density-one result of Alon–Peres and the bounded single-word witness of GF-505. Keep word length fixed in any density assertion unless uniform dependence is proved.

**Accept** the interval bound with exact hypotheses, a corrected bound with a separating example, or a proved limitation. Prioritize the common-cut and finite injection lemmas for Lean. The exceptional property concerns infinite tails. A checker may verify finite separation and string counts but must not infer which multiples of π eventually avoid a word.

## D · Hold the reciprocal blocks fixed and move them

**Inputs.** [Construction and notation](prime-representations.md#one-block-two-placements), [prime profile](../notes/phase76/Results.md#5-the-prime-decimal-first-order-profile), [BC-48](constants/bc-48.md), [Copeland–Erdős](https://users.renyi.hu/~p_erdos/1946-01.pdf) and [Pollack–Vandehey](https://arxiv.org/abs/1309.7386).

**Target.** For each prime *p* let *k* be its length in integer base *b* ≥ 2. Use the least nonnegative residue of ⌊*b*<sup>2*k*−1</sup>/*p*⌋ modulo *b*ᵏ, padded to exactly *k* places. Compare concatenation in increasing prime order with the sum placing each block at fractional places *p*+*k* through *p*+2*k*−1. Normalize the sum with all carries. Seek normality for the first and the following lower limit on the zero count *Z*<sub>*N*</sub> for the second, with natural log.

~~~math
\liminf_{N\to\infty} Z_N/N\ \ge\ \max(0,1-1/\log b).
~~~

1. Check the convention for *p* = *b* in prime bases and other terminating reciprocals. In decimal verify 11 → 90, 13 → 76 and 17 → 58. The 76 occupies places 7–8 versus 15–16. Check base powers and leading zero padding by exact arithmetic.
2. Bound the number of prime preimages per block within each length using the derivative before flooring. Rebuild the atypical-word count and compare it with the prime count. Include overlapping words, arbitrary partial length classes, incomplete final blocks and crossing starts. Identify the weakest multiplicity assumption used. Cite the precise outside inputs separately.
3. For the shifted sum, distinguish the union of occupied sites from the total length with multiplicity. Prove the carry bound at a position outside every block extended by one place on the left. Sum the geometric bound for distinct later starts and check strictness at *b* = 2. Bound end effects at arbitrary prefixes. Use the prime number theorem to justify the asymptotic constant.
4. Check the decimal lower bound against 1/10. Determine exactly which bases the bound alone settles. Test ternary and binary separately. Varying retained length is secondary. A nominal coverage of one is not a normality transition.

**Accept** the two placement laws separately, with corrected hypotheses if needed. Provide a reproducible small exact comparison with overlapping blocks, deliberate collisions and the effect of carries. Isolate the remainder from discarded tails for Phase 79. No conclusion about the complete prime subseries, the full logarithm or transcendence of the Copeland–Erdős decimal follows just from this pair.

## Review and formalization

Send this request with each assigned section and its exact builder revision.

> Independently reconstruct the claim from the definitions. Verify the prior results at their actual hypotheses, then attack the strongest statement and its boundary cases. Check that the program or Lean statement matches the paper claim. Replay consequential outputs on Hail. Report each finding with a claim identifier, path, location, failed implication, witness or proof and smallest defensible correction. Distinguish a false statement, an incomplete proof, an inapplicable citation and a finite-only observation. Return a verdict per claim and the strongest surviving version. Write only your assigned review file. Commit it and report both the reviewed SHA and your commit. No child agents or pushes.

Assign unique paths under **reviews/phase78/**, for example A-review.md and A-recheck-1.md. Record objections, remedies, remaining qualifications and the exact revision rechecked. Resolve minor corrections centrally. For changed theorem statements or load-bearing arguments request a fresh check. Cross-model review is not independent human peer review.

- **Lean ownership.** Give each formalizer one fresh module under NormalityChecker, for example Phase78Multipliers.lean or Phase78PrimeBlocks.lean. Start with C's separation and injection, then D's finite block or carry estimates. Formalize A or B where the proof removes an assumption or resolves a precise implication. Check existing declarations first. State external premises explicitly. No new axioms, unfinished proofs or silent weakening. Only the coordinator edits shared unit membership, root imports, audits and generated indexes.
- **Scope.** A verified finite inequality does not verify its asymptotic application. A Lean implication with a hypothesis records exactly that implication. Assign one evidence label per claim from [the contributor guide](guide-contributors.md#evidence). Use distinct labels for different parts. Document any disagreement rather than averaging verdicts.
- **Handoff.** The coordinator writes notes/phase78/Results.md linking the four package notes and relevant reviews. For each claim record what was established, what remains open, evidence, dependencies, prior comparison and the next discriminating test. Only integration assigns permanent identifiers. Do not register an unproved conjecture as a barrier.

## Integration and close

Use the live [phase checklist](../AGENTS.md#closing-a-phase) and [review procedure](../review/README.md). On Windows run Lean, manuscript builds and Linux verification on **Hail via SSH**, never WSL. Use separate checkouts for concurrent writers. Keep the exact code and expected outputs with the notes. Do not use a shared mutable build as evidence for a different commit.

1. Integrate each reviewed change on its tested base. Register accepted results, justified relations and actual barriers. Update phase 78 in docs/data/phases.toml with modules, review, folders and receipt. Link eligible results to benchmark rows under the [schema](benchmarks/SCHEMA.md). Keep all 50 roster identifiers fixed. A result on a modified number or multiplier family does not upgrade the original. No benchmark promotion is assumed.
2. Assign each added Lean module to one build unit. Update root imports and Audit.lean, then run the regeneration and build sequence below on Hail. Repeat sync after audit edits. Never edit generated files. If no Lean changes, record that fact.
3. Update research directions, the README survey where warranted and any stale hand-written counts. Build and check the portal, strict site and acceptance tests. Check changed README formulas in rendered GitHub Markdown where applicable. Review the online external-input report, comparing versions before changing any status.

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/portal.py build
python3 scripts/portal.py check
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 scripts/check_external_inputs.py --online
~~~

4. Commit the integrated sources. Append the missing reachable commits to review/commits.tsv, including prior planning commits as needed. Write review/phases/78.html and update the affected sections. Run the review build and check. Commit review changes. Pin the proof index to the resulting source snapshot **S** and commit the refreshed lock as **C**. Verify that only intended lock files changed between S and C.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
# After committing the review, from the repository root
S=$(git rev-parse HEAD)
python3 scripts/refresh_proof_sources.py apply . "$S" --write
# After committing the lock
python3 scripts/refresh_proof_sources.py check . --snapshot "$S"
~~~

5. Verify **C** in a clean full-history checkout on Hail with the required tags and pinned dependencies. Check the exit status of each command. Retain logs and record skipped or failed checks explicitly. Fix failures, repin changed sources and repeat affected checks before claiming success.

~~~sh
bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

6. Commit **reviews/phase78/Verification.md** following the [previous receipt](../reviews/phase77/Verification.md) with source and verified commit and tree IDs, environment, exact commands, outcomes, warnings, skips, log digests, replay results and any unresolved claims. Confirm the final commit adds only the receipt. Push the phase branch to origin and compare the remote tip with the receipt commit. Leave main unchanged.

**Final report.** Give each package's strongest claim, evidence, location and decisive control. Record the recurrence stop rule, one partition or cost question, any reusable counting lemma, the next study and the Lambert dependency. Defer restored tails, permutations, algebraic bases and π/e to later phases.
