# Package G · Unified selection manuscript and formal companion

[Phase 82 dispatch](phase82-dispatch.md) · [Phase 81 publication assessment](../reviews/phase81/Publication.md) · [Posted sources and comparison](../papers/public-2612/README.md)

**Start G alongside A and B.** Deliver a complete internal mathematical manuscript and a reproducible PDF in this phase. The manuscript must stand on the established results if all new conjectures fail. A priority report and an outline alone do not complete G. The Phase 81 hold on public posting, submission and outreach remains in force. Cross-model review is not independent human peer review.

## G0 · Editors' starting text

**Working title** — *Absolutely normal subsums and partitions of the logarithm series*

**Draft opening for verification.** Write ln 2 as the sum of 2/(*m*·3ᵐ) over positive odd integers *m*. We partition these terms into infinitely many infinite classes. Each class occupies a vanishing fraction of the indices, uniformly in the class label. Once the partition is fixed, every nonempty proper union has a sum normal in every integer base. The same partition works after translation by any member of a prescribed compact set of upper box dimension zero. The construction gives no conclusion about the sum of all classes.

The underlying question is how much choice is needed to obtain this distribution. Each such compact set admits one selector of asymptotic density zero. Yet for every prescribed sublinear counting budget there is a compact set of upper box dimension zero defeating all selectors within that budget. We compare two families of coefficients with the same leading decay, one supported at square positions and the other carrying corrections far beyond those positions.

**First theorem to write out.** Define *aₘ*, *U*, absolute normality, upper box dimension, class counts and the empty and full union conventions on page one. Fix *C* before choosing the partition. State [LS-29](results.md#ls-29) in full with the bounded nonconstant pattern conclusion, its fixed disagreement pair uniformity and the precise unshifted joint-normality corollary. Include zero in the background set. State exactly which proof components are formal. Check this opening against the final integrated theorem before using it. Keep the algebraic and nonlinear claims out of the baseline abstract until admitted under G4.

## Parallel assignments and products

Use a dedicated local draft worktree prepared by T3. The draft editor owns the files under **notes/phase82/Manuscript/** in that worktree. Preserve the draft in a named local branch or equivalent retained local commit. Keep its source, compiled PDF and referee files off all remote branches until explicit release authorization. Supply the user with durable local paths to the source and PDF, the local revision and PDF hash. Ensure the checkout will remain accessible after the child finishes. If worktrees are ephemeral, export the source, PDF and build log to a checked local delivery directory before releasing the worktree.

Keep the draft as a side branch throughout. Bring reviewed mathematical inputs into the draft at recorded revisions. Never merge the draft branch into the phase branch. Only mathematical work, formalizations, review evidence, a short manuscript status report and a reference to its local revision belong on the normal phase branch. Do not add public-facing links to unavailable files. Do not allocate a candidate letter, upload any file or change the historical release inventory.

| Owner | Start and dependencies | Required artifacts |
| --- | --- | --- |
| G1 · Lead editor | Dispatch base, then reviewed results only | Local paper.tex, included section sources, bibliography, build instructions, compiled paper.pdf and revision log |
| G2 · Priority investigator | Immediately from the dispatch base | notes/phase82/Priority/README.md with source ledger, overlap matrix, precise credit and remaining human searches |
| G3 · Lean owners | Immediately on stable Phase 81 statements, then accepted Phase 82 statements | One new module per assigned scope, theorem-to-prose table in notes/phase82/Formal/README.md assembled by the coordinator |
| G4 · Mathematical editor | After baseline draft and again after any extension | Local claim ledger and dependency diagram, revision-by-revision admission decisions |
| G5 · Fresh referees | Each receives a pinned complete draft and the mathematical source commits | Separate local analytic and adversarial reader reports, disposition and recheck on revised draft |
| Coordinator | At integration | reviews/phase82/Publication.md with scope, evidence, local draft SHA, PDF digest, review outcomes and remaining hold conditions |

Use the [dispatch workflow](phase82-dispatch.md#dispatch-and-ownership) for each task. One writer owns the manuscript sources. If capacity is limited, start G1 immediately and stage the other jobs without making baseline drafting dependent on new discoveries. Keep independent referee tasks on the local draft lineage.

## G1 · The baseline paper

**Editor prompt**

> Begin writing the complete sequel from the established results immediately. Work only on the designated local draft lineage. Read the Phase 81 publication assessment, the two posted logarithm papers and the actual proofs in Phases 79–81. Reconstruct the shared estimates once, give the full all-prefix argument, maintain a claim ledger and compile on Hail. Return a first complete draft for review before depending on any Phase 82 result. After review, admit only approved extensions, resolve the referees' findings and deliver the revised sources, PDF, log and hashes. No pushes, publication, outreach or child agents.

Aim for one coherent argument for a mathematician encountering the construction for the first time. Use mathematical names in the text and a crosswalk to repository IDs in an appendix. Write proofs with the relevant hypotheses visible. Avoid referring the reader to a project note for a necessary new mathematical step.

1. **Problem and comparisons.** Contrast the [countable-list selector](../notes/phase75/Results.md), [two distinct partition theorems](../notes/phase76/Results.md), [stabilizing patterns](../notes/phase77/Results.md) and [grouped repair](../notes/phase78/Partitions/README.md). Give columns for radix, cost, translations, order of choice, residual class and evidence. A dense countable set need not lie in a compact zero-dimensional set. Uniform density zero does not imply log-star thinness.
2. **Two cost obstructions.** Present [LS-23 and LS-24](../notes/phase79/Selection/README.md) with all-scale covering, empty intervals, the single fixed witness, signs, terminating conventions, sparse perturbations and the exact dependence of cost constants. Compare prescribed-budget failure with per-background existence.
3. **Choice of schedule.** Define one notation for the ternary index shells, net entropy, active window, complete blocks, deterministic remainders, label births and filtration. Explain [LS-25–LS-27](../notes/phase80/Results.md) and give the independent-bit construction or a rigorous derivation of the claimed parts. Do not confuse its method floor with a universal lower bound.
4. **One common analytic lemma.** Merge [Selector §§2–3](../notes/phase81/Selector/README.md#3-common-moving-block-lemma) with [Partitions §4](../notes/phase81/Partitions/README.md#4-the-imported-hypothesis-h_a). Use one safe convention for the lower cut and explicitly account for the exceptional endpoint, early jumps and partial prefixes. Prove the residue mesh estimates, stationary contribution, resets, variation, moving endpoints and quantitative frequency range. A fixed-frequency estimate cannot silently become a pointwise maximum over growing frequencies.
5. **One selector and all patterns.** Explain the coupling of a selector to label zero on complete blocks. Record what happens at index 1 and on remainders. Derive the exact sampling identity, identify what the conditional history reveals, average back the internal exposure and only then bound the modulus. Write the martingale and net argument through all prefixes. Treat independently chosen translations, nonconstant bounded sequences, proper binary unions and the joint Weyl conclusion separately.
6. **Sharper cost and worked examples.** Include the [slower-width improvement](../notes/phase81/Selector/README.md#5-a-stronger-concentration-bound-for-slower-widths). Distinguish a second moment conditioned on history from a theorem conditional on an unproved premise. Give explicit results for the rapid-decay example, the grouped image and its carry-over variant. Include the selector-only scope unless Package C passes. Explain which Θ estimates describe a construction rather than an optimum.
7. **Limits, effectiveness and formal scope.** Include late singletons, complements, constant coefficients, post-selected translations, and varying frequency or radix. Disclose which selectors need effective covers and which are only almost-sure or existential. Include both [Phase 81 wording repairs](../reviews/phase81/B-recheck-1.md#remaining-minor-wording-issues). A fixed label appears in full blocks only once the width exceeds it. LS-19 and LS-22 pattern assertions require nonconstancy.

## G2 · Priority audit

**Literature.** Search primary statements, citations and alternative terminology for absolutely normal sets, simultaneous translations, normal subsums and partitions, sparse selectors, zero box dimension, polynomial normality, algebraically independent sets, and arithmetic series. Compare existing polynomial constructions in [GF-10](results.md#gf-10) and [GF-33](results.md#gf-33) and the two posted December preprints. Record dates, editions, page and theorem numbers, precise containment of hypotheses and conclusions, source gaps and unsupported priority claims. Check standard inputs individually, including multidimensional Weyl, Azuma–Hoeffding, Borel–Cantelli, Korobov and Bailey–Crandall. Distinguish a non-novel theorem from a new proof or a new specialization. Flag unresolved MathSciNet and zbMATH searches for human follow-up. Do not imply human review has occurred.

## G3 · Lean work

Produce checked new proofs. First inspect the interfaces in [Phase79GridRuns](../NormalityChecker/Phase79GridRuns.lean), [Phase80SelectorWindow](../NormalityChecker/Phase80SelectorWindow.lean) and [Phase81BlockPartitions](../NormalityChecker/Phase81BlockPartitions.lean). Sequence the following disjoint assignments by imports. Work on both the deterministic and probabilistic sides.

- Deterministic estimates: target the moving-endpoint rounding and summation inequality from the fixed-interval second moment. Then attempt the actual fixed-interval estimate, including the stationary region and reset errors. Record each surviving premise.
- Probability: inventory Mathlib's concentration results. Target the finite permutation exposure law over injections, a progression martingale inequality and the union over prefixes and active labels. Connect a checked theorem to the actual filtration. A hypothesis named after the desired conclusion is not progress.
- New claims: prioritize A's countable reduction or buffered orientation bound, B's finite Taylor error or projected-label inequality, and C's chunk second moment. Check zero denominators, boundary slots, constant patterns and sign controls.
- For every theorem give the manuscript number, exact Lean declaration, assumptions, which downstream step uses it, and what remains on paper. If the full analytic chain cannot be completed, integrate the strongest useful verified reductions and name the first unformalized estimate. No unfinished module may enter the build.

## G4 · Promotion rules for the exceptional results

Keep one working manuscript. Maintain a private extension section and a separate claim ledger while A–C are under review. For each entry record the proof SHA, reviewer SHA, remaining objection, benchmark effect and exact evidence. Promote only after independent reconstruction, substantive repairs and review of the combined implication.

| Available result | Maximum permissible claim |
| --- | --- |
| A1 only | Every nonempty proper union can simultaneously avoid algebraic dependence on a fixed countable field in the scalar sense. No tuple assertion. |
| A2 | Algebraic independence of the countable class sequence over a fixed countable field. Its infinite sum is still ln 2. |
| A3 | The proved rank formula for the precise pattern family and base field. State the relation from exhaustive unions explicitly. |
| B1 regular case | Only polynomials at points satisfying the proved nondegeneracy condition, with the actual radix and pattern quantifiers. |
| B plus removal of critical points | Only the audited class of nonconstant restrictions, with the countability and shared-event argument written out. |
| C | Only the proven schedule, backgrounds and bounds for the same permutation law. A nonlinear extension at that cost needs a separate check. |

No unsupported claim in the title, abstract, theorem list, conclusion or publication metadata. If an extension cannot be included cleanly, preserve it as a phase note and state why. Log omissions rather than leaving placeholders. The baseline draft must still be complete.

## G5 · Independent review and delivery

1. Ask one referee to reconstruct the entire moving-window and concentration argument, checking constants and the exact cut conventions. Ask another to try to falsify the headlines using quantifier swaps, the all-ones diagonal, late singletons, complementary outputs and nonconstant polynomials constant on the attainable affine space. Require their strongest surviving versions.
2. Compare every citation and dependency against the source revision, including the prior preprints. Verify that no revised proof or coefficient normalization has drifted across the documents. Separate cross-model review from human review on every page reporting it. Never infer that human approval or priority follows from positive automated checks.
3. Build the LaTeX manuscript on Hail with a reproducible command from a clean checkout of the local draft commit. Check bibliography and references, unresolved warnings, displayed equations, page breaks, clipping, tables and theorem numbering in the resulting PDF. Compare the abstract line by line to the claim ledger. Retain build command, log, tool versions, hash, source revision and rendered-page inspection record.
4. Return the stable local paths and status in the final report. Before the phase push check the remote-bound diff and commit ancestry for draft leakage. Keep the hold explicit, list the remaining human decisions, and do not publish, contact a referee, merge or start Phase 83.
