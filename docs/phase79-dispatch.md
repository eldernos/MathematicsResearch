# Phase 79 dispatch · Arithmetic dependence and information persistence

*20 December 2026. Future work. New claims remain Open pending proof and review.*

## Coordinator prompt

Copy this paragraph into the coordinating thread when ready.

> Execute Phase 79 from the commit containing docs/phase79-dispatch.md and docs/phase79-q79.md on research/phase-79-dispatch. Read AGENTS.md and both documents. Create or safely resume research/phase-79-arithmetic-dependence from that dispatch commit, with the Phase 78 receipt in its ancestry. Leave main and the published Phase 78 branch untouched. Dispatch A–E to isolated T3 Code worktrees, independently challenge the Q79 constructions, resolve objections and formalize supported results. Apply the recurrence stop rule. Complete the phase checklist on Hail, commit the verification receipt and push only the Phase 79 branch to origin. Report the verified revisions, evidence by claim, the recurrence decision and Phase 80 choices. Do not merge, post manuscripts or start Phase 80.

[Roadmap](research-roadmap.md) · [Phase 78 results](../notes/phase78/Results.md) · [Q79 proof packet](phase79-q79.md) · [Evidence and objectives](research-objectives.md) · [Contributor guide](guide-contributors.md)

## Starting point and corrections

Start from the dispatch commit descending from receipt [dbdae4f4](https://github.com/eldernos/MathematicsResearch/commit/dbdae4f4422ea2e60f9607dedef20b5b2356a18d). Check ancestry. Main alone lacks Phase 78.

**Errata to the [Phase 78 receipt](../reviews/phase78/Verification.md).** Include these corrections in Phase 79 results. Preserve the historical receipt. Follow the [registry](registry/GF.toml) and [roster](benchmarks/classical-constants.toml).

| Phase 78 result | Subject |
| --- | --- |
| [GF-588](results.md#gf-588), [BA-310](barriers.md#ba-310) | Joint Pell controls and limiting-mean criterion |
| [LS-21](results.md#ls-21), [LS-22](results.md#ls-22), [BA-311](barriers.md#ba-311) | Binary steering, grouped repair and limitations |
| [GF-589](results.md#gf-589) | Exceptional multipliers in translated intervals |
| [GF-590](results.md#gf-590) | Concatenated reciprocal-prime blocks in the construction base |
| [GF-591](results.md#gf-591) | Shifted reciprocal-prime blocks and uncovered runs |

√2, ln 2 and *e* are BC-01, BC-09 and BC-16. BC-02, BC-08 and BC-04 denote √3, π and φ. Phase 78 added GF-588 to BC-01 without changing any benchmark status.

## Dispatch sequence

1. Record the dispatch SHA, tree, branch, status, worktrees, toolchain and inherited warnings. Preserve unrelated work. Confirm full history, tags and pinned packages in separate Hail checkouts over SSH. Use Git bundles or the existing private transfer workflow to move exact commits before publication.
2. Before each multi-child wave and after a rate limit, read `C:/Users/chaos/.agents/model-routing-guide.md` and run `node C:/Users/chaos/.agents/tools/check-subscription-usage.mjs --brief`. Check `orchestrator_capabilities` before the first delegation and follow the live routing rules. Match provider choices to actual availability. Never route Claude through Cursor.
3. Use `delegate_task` with `isolation: "worktree"` for disjoint assignments. Give each child its pinned base, role, assigned section, common prompt, inputs and exclusive write paths. Children have no parent history. Verify the prepared revision before edits. Do not create child checkouts manually. Wait for completion notifications and follow returned wait instructions. No polling loops or sleeps.
4. Commit inputs before dependent tasks. Use fresh tasks for reviews and rechecks. Supply exact claims and revisions without the builder’s verdict. Track objections and remedies. Resolve small findings centrally.

| Package | Preferred builder | Cross-provider challenge | Exclusive folder under notes/phase79/ |
| --- | --- | --- | --- |
| A · Final Pell attempt | OpenAI Astra | Anthropic Opus | Pell/ |
| B · Q79 and selection cost | Anthropic Opus | OpenAI Astra, separate Antigravity Carbon check of B2 | Selection/ |
| C · Discarded prime tails | Antigravity Carbon | OpenAI Astra | Tails/ |
| D · Lambert transfer | OpenAI Astra or Sol | Anthropic Sonnet or Opus | Lambert/ |
| E · Algebraic bases | Anthropic Sonnet | Antigravity Neon | Bases/ |

Separate builder and reviewer families and pools. Use Copilot for bounded replay or source checks and Cursor Grok 4.7 with fast mode off or Antigravity Neon/Argon for routine reviews. Adapt to live capacity. Start B and A first, then C and D. E is bounded.

| Wave | Assignments | Deliverable before advancing |
| --- | --- | --- |
| 1 · Reconstruction | A–E, with a separate adversarial derivation of B2 from the dispatch packet before seeing the builder's proof | One committed note per package, exact claim list, proofs or missing steps, controls and sources. Preserve the independent B2 report. |
| 2 · Challenge | Review each package at its committed revision, including B1, B2 and B3 separately. Reconstruct the precise external premise in D. | A verdict per claim, earliest failed implication, proposed correction and regression case. |
| 3 · Repair and Lean | Repair surviving statements. Assign stable Lean targets and independent type-to-claim checks. Recheck substantive revisions. | Hail replays, exact declaration map, written proofs of all residual steps and explicit unresolved claims. |
| 4 · Integration | Coordinator alone integrates, updates shared records and closes. | Verified content, receipt, pushed phase tip and Phase 80 recommendations. |

### Common builder prompt

> Work only in the assigned folder of your prepared worktree. Confirm your base SHA and read AGENTS.md, your assignment and its cited source statements. Do the work yourself. No child agents or pushes. Write README.md containing the exact quantifiers, strongest prior result, proposed advance, proof or obstruction, evidence per claim, negative control, and unresolved step. Compare relevant literature by version, theorem, page and applicability. Keep any exact checker, inputs and expected output beside the note. Commit your files. Return the base and head SHAs, paths, claims, evidence, commands, results, strongest objection and next discriminating test. Leave shared indexes, audits, generated files and publication copies to the coordinator.

Use exact arithmetic or certified intervals. Include ranges and boundary cases. Replay Python evidence normally and with optimization on Hail. Explain differences. Finite prefixes cannot establish infinite claims.

## A · Final test on initialized Pell rows

**Inputs.** [Phase 78 §7](../notes/phase78/Pell/README.md#7-a-genuine-sign-at-the-earlier-cut), [joint controls](../notes/phase78/Pell/README.md), [signed reader](../notes/phase72/Quadratic.md), [neighboring cuts](../notes/phase74/Results.md) and [GF-573 projections](../notes/phase71/Projection.md).

For ℓ ≥ 3 write *p* + *q*√2 = (1+√2)ᶩ, *j* = ⌊log₃(*pq*)⌋, *i* = *j* − 3 and *a*₃ = {3ⁱ*p*/*q*}. Take the residue **after** changing the exponent. Study

~~~math
T_\ell=7\sin(2\pi a_3)+4\cos(4\pi a_3).
~~~

1. Target arbitrarily late strict values below 3, or growing consecutive row intervals with limiting mean at most 3, for this genuine sign. Explain the GF-588 argument at equality. The conclusion is recurring digit 2 of √2 in base three. The two-offset test for digit 1 of 2√2 is separate.
2. Derive the adjacent-row relation retaining the initialized numerator, both denominators, the change of *j* by one or two, and the lift. Seek a signed cancellation estimate, for example by pairing rows with a controlled endpoint error. Test whether any averaging has changed the start, sign, parity, denominator or coordinate.
3. Test the proposed estimate on the grid surrogate and lifted variant of GF-588 and the [changed-initial-point control](../notes/phase71/Pell/Controls.md). Identify exactly where each relevant control is excluded. A putative uniform marginal on the genuine rows needs proof. Check that a lower bound on distance from equality really fixes a sign before using it.
4. Try a transfer to the [logarithm half-scale test](research-directions.md#1-test-the-original-logarithm) or a genuine Padé coordinate only if a new arithmetic input survives at the same cuts.

**Decision required.** Phase 78 earned no unconditional late success. Continue the recurrence route only on an unconditional, arbitrarily late success for one genuine sign or coordinate. Otherwise consolidate the proven limitations, pause this route at Phase 79 close and specify the exact new input needed to reopen it. Neither a finite hit nor another implication resets the clock. This decision does not pause the other packages.

## B · Fixed backgrounds and the cost of selection

**Primary task.** Read [the exact Phase 78 question](../notes/phase78/Partitions/README.md#13-phase-79-handoff-one-fixed-background-test) and the [full Q79 proof packet](phase79-q79.md). Reconstruct the quantifiers before evaluating the proposed counterexamples. Give each row its own proof, independent challenge and verdict.

| Claim to test | Decisive obligation | Strongest useful output |
| --- | --- | --- |
| B1 · Universal image | Fix the compact set before any selector, bound covering numbers at every scale and include all admissible selectors | Refute the unrestricted question or identify the exact missing hypothesis |
| B2 · Rapid decay | Verify one fixed sequence with the required ratio and one point per selector working at infinitely many empty scales | Prove failure of simple normality, then bound the cost of any selector that works |
| B3 · Square positions | Apply LS-12 once at zero and control every perturbation uniformly using the actual fractional orbits | A positive theorem for a class of backgrounds with the same leading scale as B2 |

The independent B2 reviewer must check adjacent ratios, empty scales, truncation, borrowing and both signs. Verify that one point works at infinitely many scales. Review B1 and B3 regardless of B2.

**After adjudication.** Seek a sufficient condition in terms of digit support or total digit mass, with a hostile test allowing long individual tails. Compare the proposed log-log lower bound with [LS-14](../notes/phase75/Results.md#5-theorem-c-the-converse). Test the fixed zero background separately. A lower bound against an entire compact set says nothing by itself about the optimal cost for zero.

Test the [LS-22 residual image](../notes/phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out) and an oscillating union. A hostile compact set alone cannot refute the all-thin partition target. Preserve translation order, disjointness, binary coefficients and admissible bases. LS-21 leaves the posted LS-16 theorem intact.

## C · Transfer between the prime sum and its discarded tails

**Inputs.** [GF-590 and GF-591 proofs, especially Proposition 5.1](../notes/phase78/Primes/README.md), [finite Lean lemmas](../NormalityChecker/Phase78PrimeBlocks.lean), [transfer proposal](prime-representations.md#restore-the-tails) and [OP-01](results.md#op-01).

For each integer base *b* ≥ 2 let *T*<sub>*b*</sub> be the shifted finite blocks of GF-591. Study

~~~math
P_b=\sum_p\frac1{p b^p},\qquad R_b=P_b-T_b,\qquad
\delta_b=\max(0,1-1/\log b).
~~~

The sum ranges over primes and log is natural. The proposed **conditional** law is symmetric. If one member of the pair (*P*<sub>*b*</sub>, *R*<sub>*b*</sub>) is normal in base *b*, every fixed length-*L* word in the other has lower frequency at least δ<sub>*b*</sub>·*b*<sup>−*L*</sup>. Neither normality premise is supplied.

1. Check the exact remainder decomposition including the exceptional term *b*<sup>−(*b*+1)</sup> when *p* = *b* is prime. Reuse `discarded_tail_partial_sum_eq` and `uncovered_zero_run_card_ge`. Separate the finite results from the passage to the infinite series. Retain the one-place left buffer and account for the final incomplete interval.
2. Prove an abstract lemma. For an orbit generic for Lebesgue measure under multiplication by *b*, restrict to sets of starts of positive lower density whose boundary counts are *o*(*N*). Prove the normalized restricted measures converge to Lebesgue. Take subsequences of both restrictions, justify invariance via endpoints and use ergodicity. Handle a complementary mass tending to zero. Test isolated positions chosen by their digit as a negative control.
3. On uncovered intervals trim a fixed margin first. Show the deleted fraction tends to zero, use the circular proximity bound, then let the margin grow. Bound mass near both endpoints of every cylinder, including the cut at zero. Check both transfer directions on **every** prefix. Test whether this also forces an upper discrepancy bound of 1 − δ<sub>*b*</sub> for the other member, with the required uniformity over intervals.
4. Specialize to decimal and ternary. For binary distinguish the vacuous full-length bound from a new shortened-block pair with retained length ⌊α log₂ *p*⌋ for 0 < α < ln 2. Recompute the placement, carry bound and remainder before using any transfer. Do not substitute the shortened remainder for the original one.

**Deliver.** A restriction or coupling theorem, precise prime applications and missing unconditional inputs. Compare with B3. Separate the full logarithm, prime subseries and consecutive construction. Leave prime permutations to Phase 80.

## D · Isolate the Lambert transfer in Lean

**Inputs.** [Dependency register](external-inputs.md#ringer-2026), [Phase 69 proofs and existing Lean bridge](../notes/phase69/lambert/README.md#proof-map), [external release lock](../notes/phase69/lambert/LOCK.toml), [binary orbit](../notes/phase70/Laws.md), [offset argument](../notes/phase71/Words.md), [CC-67](../NormalityChecker/Phase72Mixture.lean), [CC-68](../notes/phase72/Crossing.md) and [CC-69](../notes/phase74/Results.md).

1. Compare the pinned source of Stefan Ringer's Theorem 3.6 with the current publication record. Record definition numbers, version and any hypotheses imported from other statements. Distinguish Theorem 3.13, direct endpoint results and classification claims. The Phase 69 bridge uses a different toolchain. Verify the actual exported types before reusing any part. If the exact source cannot be retrieved, label the translation unverified and continue with a clearly named local premise.
2. Write a table for ordinary, odd, squarefree, plus and squarefree-plus sums at parameter 2ᵏ, *k* ≥ 1. Record the coefficients at 2 and odd prime powers, zero conventions, signed terms, model law, aligned frequencies, lack of atoms, offsets and the downstream conclusion. Trace CC-69's odd squarefree signed sum separately. Check every cited dependency against its actual claim.
3. Specify the **weakest used specialization** as a named Lean proposition on the project toolchain. Pass it as an explicit theorem argument, with no new axiom or hidden assumption. Prove at least one substantive implication from the specialization to an existing observable. For example, transfer an aligned law through the *k* offsets to overlapping binary word counts. Keep any unproved analytic or measure premise separate. A restatement of the desired conclusion is insufficient.
4. Try to remove one external step. If it survives, identify exactly where. Test an omitted offset, a changed sign and an unsupported progression. Explain why a finite model error or an enclosure of a limiting law gives no sampling rate for CC-68. Name the additional quantitative estimate for Phase 80.

**Deliver.** A checked interface, a dependency table reaching [BC-37](constants/bc-37.md), [BC-38](constants/bc-38.md), [BC-39](constants/bc-39.md) and [EOP-06](benchmarks/open-problems.toml), and a precise audit of external versus internal evidence. A formal implication leaves its arithmetic premise outstanding. Escalate any source mismatch to the coordinator before updating a dependent claim.

## E · Algebraic bases and near misses

**Bounded first study.** Follow the [algebraic-base proposal](representation-geometry.md#algebraic-bases). Establish a translation to Diophantine approximation and test one restricted family. Defer broad searches, engine changes and mixed analytic products.

1. For *x* > 1 and β < *x* sufficiently close, check β ≤ *x* < β² and 0 < *x* − β < 1. The greedy expansion begins with 10. Test the initial fractional zero count

   ~~~math
   L=\left\lceil\frac{-\log(x-\beta)}{\log\beta}\right\rceil-1.
   ~~~

   Include exact powers and exclude β = *x*. For upper approximants apply *t* ↦ *A* − *t* to both values for a fixed integer *A* > *x* + 1. Use the working base in the log.
2. With degree at most *d*, prove two-sided comparison of naive primitive polynomial heights under reflection. Take the limsup of *L* log(working base)/log(height) along distinct approximants approaching *x* with height tending to infinity. Audit the expected identity with 1 + Koksma's exponent, including its convention on rational inputs. Separate elementary identities from external algebraic degree and transcendence estimates. Check the source statements linked in the proposal.
3. Use rational, quadratic and cubic controls and one named transcendental input. Test a family fixed independently of *x*. First prove that it has approximants near the target. For instance, real quadratic units of bounded degree have a discreteness issue away from infinity. If a family is locally finite, record that obstruction and try rational translates of a fixed quadratic irrational. Compare their height cost with unrestricted approximation.
4. Inspect [GF-589](../NormalityChecker/Phase78Multipliers.lean#L63) for its first use of integer multiplication modulo one. Provide a valid replacement or a specific failing identity before importing separation into a noninteger base. A finite zero run or an observed plateau cannot certify algebraic degree, transcendence or β-normality.

**Deliver.** A proof with conventions or a corrected formulation, an explicit control and one restriction or conversion result. Label any classical translation as such. Do not claim novelty from a reformulation.

## Review and formalization

### Independent reviewer prompt

> Review only your assigned claims at the supplied SHA. Reconstruct their statements, dependencies and quantifier order from the primary sources. Try to refute the strongest version. Check the exact cases the builder excluded and the claimed implication from each Lean declaration or computation. Replay consequential checks on Hail. For each claim return a verdict, location, first faulty implication if any, proof or counterexample, smallest defensible correction and remaining obligations. Separate prior art from new work. Commit only your assigned review file. Report the reviewed SHA and review commit. No pushes or child agents.

Use separate paths in `reviews/phase79/`, including `B2-independent.md`, package reviews and dated or numbered rechecks. Track blocking objections through the exact revised commit. A reviewer accepting a narrower statement must state what was lost. Cross-model review is not independent human peer review.

**Lean priorities.** First D's explicit hypothesis and nontrivial deduction. Then B's finite grid-to-digit run and sparse perturbation steps, C's boundary or coupling estimates, and proven A or E lemmas that change the evidence. Assign each formalizer an exclusive new module such as `NormalityChecker/Phase79GridRuns.lean` and its audited paper statement. Test negative cases and declaration types. No new axioms, unfinished proofs or edits to historical packages. Only the coordinator edits shared unit definitions, root imports, audits, registries or generated indexes.

## Phase close

Use [the current checklist](../AGENTS.md#closing-a-phase) and [review instructions](../review/README.md). On Windows use Hail over SSH for Lean, manuscript and Linux verification work, never WSL. Run the command groups below in the corresponding clean checkout. Check every exit status and retain logs. Do not run successive groups past a failed prerequisite.

1. Integrate reviewed commits. Write `notes/phase79/Results.md` linking all five packages and reviews, with separate B1–B3 verdicts. Assign permanent IDs only now. Register major results, dependencies, proven barriers and the phase in `docs/data/phases.toml` with review, folders, modules and receipt. Apply one label per claim from [the evidence guide](guide-contributors.md#evidence). Distinguish Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input and Open. Check the [benchmark schema](benchmarks/SCHEMA.md). No roster edits or automatic status promotions.
2. Assign each new Lean module to exactly one unit. Update imports and Audit.lean and check any phase-range assumptions in the verification runner. After Lean edits run the following on Hail. Regenerate after audit changes. Never hand-edit generated files.

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
~~~

3. Update the research directions, affected hand-written totals and README survey where required. Inspect changed README formulas in rendered GitHub Markdown. Check the source report before changing review statuses. Compare warnings with the baseline. Check generated outputs and rerun affected checks after fixes.

~~~sh
python3 scripts/check_external_inputs.py --online
python3 scripts/portal.py build
python3 scripts/portal.py check --strict
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
~~~

4. Commit integrated sources. Append missing reachable commits to `review/commits.tsv`, including planning and prior receipt commits as applicable. Write `review/phases/79.html`, update affected sections and rebuild the review. Commit the review before pinning source snapshot **S**.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
~~~

5. Refresh the proof index on S. Inspect the diff, commit only the lock changes as **C**, and verify the pin. Where a source fix is necessary, create a new S and C and repeat affected validation.

~~~sh
S=$(git rev-parse HEAD)
python3 scripts/refresh_proof_sources.py apply . "$S" --write
# After inspecting and committing the lock
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
~~~

6. On a clean, full-history Hail checkout of **C**, run the final checks and all new package replays. Confirm clean status before and after. Distinguish mandatory checks from historical optional verifiers and report actual skips.

~~~sh
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

7. Write `reviews/phase79/Verification.md` with base, S and C commits and trees, environment, exact commands, exit codes, log hashes, replay results, skips, warnings and scope. Cross-check every GF, LS, CC, BA and BC reference against the registry and the package actually credited. Commit the receipt alone. Check the diff against the dispatch base and push the phase branch to origin only after verification. Confirm the remote receipt SHA. Leave main and Phase 78 untouched.

**Report back.** Give claims and evidence by package, Q79 verdicts, cost comparison, recurrence decision, Lambert dependencies, benchmark changes and verified revisions. Recommend Phase 80 work without starting it.
