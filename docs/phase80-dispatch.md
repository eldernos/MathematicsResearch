# Phase 80 dispatch · Arithmetic selection, representation and distribution transfer

*Prepared after Phase 79. The new claims are Open at dispatch. This document assigns work and does not register results.*

## Coordinator prompt

Copy the following paragraph into the coordinating thread when ready.

> Execute Phase 80 from the commit containing docs/phase80-dispatch.md and docs/phase80-selector.md on research/phase-80-dispatch. Read AGENTS.md, both files and the Phase 79 handoff. Create or resume research/phase-80-selection-and-transfer from that commit. Dispatch A–F in isolated T3 Code worktrees with cross-provider reviews. Prioritize A and a separate challenge before sharing the builder’s proof. Integrate supported claims, finish Hail verification, commit the receipt and push only the phase branch to origin. Report evidence and Phase 81 choices. Leave main and earlier phases untouched. No merge, external submission or Phase 81 launch.

[Roadmap](research-roadmap.md) · [Phase 79 results](../notes/phase79/Results.md) · [Hail receipt](../reviews/phase79/Verification.md) · [Selector proof packet](phase80-selector.md) · [Evidence rules](guide-contributors.md#evidence)

## Phase decisions

1. **Can each compact set of upper box dimension zero have its own zero-density selector?** [LS-23](results.md#ls-23) defeats every fixed sublinear budget. A and B must check the reversed quantifiers.
2. **What survives conversion?** C changes prime order, D the base and E the generating function. Hold the other variables fixed.
3. **What can a finite sample certify?** F must distinguish an effective rate on the actual Lambert expansion from model precision.
4. **Recurrence stays paused.** See [GF-592](results.md#gf-592) and [BA-312](barriers.md#ba-312). Reopening requires a new estimate coupling the initialized Pell numerator and neighboring denominator or equally decisive arithmetic input.

## Dispatch and ownership

Start from the dispatch commit descending from Phase 79 receipt `1defa34cb4faeb59f2e35f62fb6f84089a69fcf7`. Record ancestry, SHAs, trees, worktrees, toolchain and baseline warnings. Preserve unrelated work. Confirm isolated Hail checkouts with tags, full history and pinned dependencies. Use private commit transfer before the final push.

Before each multi-child wave and after a rate limit, read `C:/Users/chaos/.agents/model-routing-guide.md` and run `node C:/Users/chaos/.agents/tools/check-subscription-usage.mjs --brief`. Check `orchestrator_capabilities` before delegating. Use `delegate_task` with `isolation: "worktree"`. Provide each child the base SHA, prompt, section, inputs and exclusive path. Verify its prepared base. Follow completion notifications and returned wait instructions. No polling loops or sleeps.

| Package | Preferred builder | Independent challenge | Exclusive folder under notes/phase80/ |
| --- | --- | --- | --- |
| A · Zero-density selector | OpenAI Astra | Anthropic Opus, plus Antigravity Carbon reconstruction | Selector/ |
| B · Selection costs | Anthropic Opus | OpenAI Astra | Costs/ |
| C · Prime permutations | Antigravity Carbon | OpenAI Astra | Primes/ |
| D · Algebraic bases | Anthropic Sonnet | Antigravity Neon | Bases/ |
| E · Analytic representations | OpenAI Astra or Sol | Anthropic Opus | Analytic/ |
| F · Lambert statistics | Antigravity Carbon or Neon | OpenAI Sol or Anthropic Sonnet | Lambert/ |

Match the live quotas and availability. Use a different family and subscription pool for each builder and reviewer pair. Use Copilot for bounded inventories or exact replay and Cursor Grok 4.7 with fast mode off or Antigravity Neon/Argon for routine checks where appropriate. Never route Claude through Cursor.

| Wave | Work | Required return |
| --- | --- | --- |
| 1 · Independent attempts | Launch A and the independent A challenge from the same dispatch commit. Begin B's fixed-zero and covering studies and C, then D–F as capacity permits. | Six committed notes and an independent A report. Keep the challenge separate from A's draft until both are recorded. |
| 2 · Adversarial review | Integrate candidate commits on the phase branch before assigning dependent worktrees. Give B the surviving exact A statement. Have a fresh reviewer check each committed package, including A's finished argument. | Verdict per claim, prior-art comparison, earliest gap, hostile example and repair obligations. |
| 3 · Repair and formalize | Resolve minor issues centrally. Rework substantive gaps, formalize stable statements, test types against claims and request fresh rechecks of material changes. | A claim-to-proof map, verified finite evidence, formal scope and outstanding dependencies. |
| 4 · Integration | Coordinator owns shared edits, verification, receipt and phase publication. | Clean verified content, receipt-only final commit, remote tip and recommendations. |

Start a new task for each review or recheck. Record reviewed SHAs, objections and resolutions. An inconclusive A leaves B’s independent work and C–F active.

### Common builder prompt

> Verify the base SHA and read AGENTS.md and the assigned sources. Work only in your folder. No children or pushes. Write README.md with quantifiers, prior work, proof or counterexample, evidence per claim, decisive control and the first remaining gap. Commit the note, exact checkers, inputs and expected outputs. Return base and head SHAs, paths, claims, commands, results and next test. Leave shared files and historical records to the coordinator.

Verify primary theorem numbers, versions, locators and hypotheses. Unavailable sources remain unverified. Use exact or certified arithmetic with edge cases and negative controls. Replay plain and optimized Python on Hail. Explain differences.

## A · One selector for a fixed compact set

Read the entire [selector packet](phase80-selector.md), [LS-12](../NormalityChecker/Phase75Normal.lean#L27), [Phase 75 selector proof](../notes/phase75/Results.md) and [Phase 79 counterexamples and positive controls](../notes/phase79/Selection/README.md).

**Primary target.** Given any compact *C* of upper box dimension zero, find one infinite set *D* of positive odd indices excluding 1 with *d*<sub>*D*</sub>(*X*) = *o*(*X*) such that for every *y* in *C* the number

~~~math
y-U(D),\qquad U(D)=\sum_{m\in D}\frac{2}{m3^m}
~~~

is normal in base three. Audit separately the proposed uniform Weyl limit, almost-sure proof, explicit cost and possible extension to powers of three.

1. Establish one law depending only on *C*, the all-prefix count and conditioning on old choices.
2. Audit parity, discretization, martingale cuts and the final concentration exponent.
3. Prove summability over nets and partial prefixes. Justify extension to the entire compact set on one event.
4. If a step fails, try a sharper entropy restriction, specific background or denser selector. Return the exact surviving inequality to B.

**Separate challenge.** Reconstruct A1–A4 before seeing the builder’s output. Audit irregular schedules, both parity meshes, shared histories, incomplete prefixes and LS-23. Derive independent probability and covering bounds. Commit only `reviews/phase80/A-independent.md`. A fresh review of the finished proof still follows.

## B · What determines selection cost?

[LS-23 and LS-24](../notes/phase79/Selection/README.md) · [LS-22 grouped image](../notes/phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out) · [Earlier manuscript](../papers/public-2612/normal-subsums/source/Iterated.tex#L141)

**B1 · Resolve the fixed zero case independently.** Check [Bailey–Crandall, Corollary 4.9(v)](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf#page=16) and compare [Korobov](https://www.mathnet.ru/eng/mzm3165). For any nonnegative nondecreasing budget tending to infinity, choose increasing positive integer exponents *f*(*i*) with nondecreasing increments and budget at 5<sup>*f*(*i*)</sup> at least *i*. Check the full-prefix count for *D* = {5<sup>*f*(*i*)</sup>}. Verify the exact series, sign, doubling and normality in base 3, and the bounded-budget rational obstruction. Reconcile [Phase 79 §5.1](../notes/phase79/Selection/README.md#51-the-fixed-zero-background) if the citation applies. Keep simultaneous translations and bases divisible by three separate. Credit a direct classical corollary accordingly.

**B2 · Quantitative comparison.** Independently compute covering bounds at the net precision of A for the terminating rapid-decay set and the actual grouped image Ψ. Check whether the A schedule would supply O(*X* log log *X*/log *X*) for the former, and quantify a valid sublinear rate for the latter. Prove the count for a single outcome on all prefixes, including changes between shells. Compare to the LS-23 log-log lower bound without claiming optimality. If A remains open, state the exact conditional corollary and retain the independent entropy estimates.

**B3 · Return to partitions.** Distinguish a selector for fixed Ψ from one simultaneously disjoint from its groups, satisfying log-star cost, or part of a coupled partition. Test the circular dependence of the residual image. Try a new radix or an oscillating union. State the obstruction to all-thin partitions.

## C · Prime order and the full binary gap

[Prime-order design](prime-representations.md#change-only-the-order) · [Phase 78 finite blocks](../notes/phase78/Primes/README.md) · [Phase 79 tail transfer](../notes/phase79/Tails/README.md)

Fix an integer construction base *b* ≥ 2. Concatenate the length classes of primes in increasing digit length, permuting within each class. Let *kⱼ* be the length of the prime in slot *j* and *Sⱼ* the cumulative length, starting at zero. Retain all tails in

~~~math
U_b=\sum_{j\ge1} b^{-S_{j-1}}\frac{b^{k_j-1}}{p_j}.
~~~

1. Prove the reduced denominator of the shifted partial sum is the product of primes already used and coprime to *b*. Check primes dividing *b*, especially *p* = *b*. Compare growth with GF-10 and GF-33. Distinguish this ordered series from the fixed-index prime sum and its remainder.
2. With independent uniform permutations within length classes, condition on a realized input prefix. Bound the number of next primes compatible with one specified output prefix, uniformly in the incoming offset. Charge all future terms, wraparound and carries. Count compatible histories and compare with falling factorials for sampling without replacement. Include partial classes, the final unfinished block and small pools.
3. Target a maximum length-*n* cylinder probability of *b*<sup>−*n*+*o*(*n*)</sup>. Transfer to other integer radices at comparable resolution. Combine atypical-word counts with summability and a countable intersection to test almost-sure absolute normality for the same random real. Then restrict permutations to groups sharing ⌊√*k*⌋ leading digits. Prove the entropy loss, including sparse groups. Increasing order is a separate deterministic question.
4. Independently express the full-length binary uncovered proportion in terms of the positive excess of consecutive gaps above the extended block length. Handle neighboring length changes and the last gap. Compare the exact threshold near (log *X*)/log 2 against [positive-proportion empty intervals](https://arxiv.org/abs/0809.2967) and later literature. A record gap or a small cluster alone supplies no positive lower density. Distinguish absent estimates from a proven obstruction.

**Deliver.** Separate verdicts on full and restricted permutations, natural order and binary transfer. Check small pools with carries. Keep the original Copeland–Erdős decimal separate.

## D · Algebraic families, powers and the golden mean

[GF-594, family counts and separation](../notes/phase79/Bases/README.md) · [GF-589, integer-base common cut](../NormalityChecker/Phase78Multipliers.lean#L63) · [Near-miss definitions](representation-geometry.md#algebraic-bases)

**Height experiment.** Work first with β = √(*p*/*q*) > 1 for coprime positive integers with nonsquare ratio. On a fixed compact interval with nonempty interior in (1,∞), prove density, multiplicity, primitive polynomial height and the counting exponent. Target exponent 2, compared with 1 for the Phase 79 translates. Factor the error using *x*² − *p*/*q*. Define a restricted irrationality exponent before comparing it with μ(*x*²). Test whether consecutive convergents can both be rational squares and whether an exceptional subsequence of square convergents carries the best exponent. Check rational *x*² and the exact-match exclusion separately.

For higher roots check irreducibility of *qX*ᵏ − *p*, height after reduction and repeated representations. Use the working base in the zero-run score. When reflecting upper approximants, say if the admissible family is enlarged. Compare algebraic controls √2 and ∛2, a designed Liouville example and a named transcendental input without assuming any unknown exponent. Finite approximations yield finite evidence.

**Golden mean experiment.** At β = φ define the greedy map, admissible words, endpoint convention and Parry cylinder masses. Specify the initial space and treatment of multiplication by *m*. Orbit iteration and reduction after multiplication need separate definitions. First try to refute the naive integer theorem using terminating and eventually periodic controls, including elements of the quadratic field that are irrational over the rationals. Then state a precise restricted analogue or prove which implication fails. Measure frequency relative to the correct invariant law. Neither the rational-base separation lemma nor a raw power orbit supplies a greedy β-shift theorem.

**Deliver.** A matched-height comparison and a separation theorem or obstruction. Identify inherited results. Leave joint tails to Phase 81.

## E · Which information belongs to the formula for π/e?

[Analytic controls](representation-geometry.md#analytic-representations) · [Phase 65 evidence boundary](../notes/phase65/w1-add-schanuel-joint-opus.md)

Use *aₙ* = *n*!/(2*n*+1)!!, *F*(*z*) = Σ *aₙzⁿ* and the rational-parameter family

~~~math
B_t(z)=e^{-z}+t(z-1)(1-e^{-z}),\qquad t\in\mathbb Q.
~~~

1. Derive *F*(1) = π/2 by a justified interchange in the Wallis integral. Prove the Cauchy product identity at 1 and the exact rational recurrence or convolution for the coefficients of *BₜF*. Track the factor of two needed for π/*e*.
2. Test whether the coefficient of degree *n* divided by *aₙ* tends to *Bₜ*(2), while the value at 1 stays π/(2*e*). Bound all moving summands, including the shifted exponential. Compare *t* = 0 and 1. Generalize only with a stated sufficient summability hypothesis.
3. As a stronger control, add *s*(*z*−1)(*z*−2) for rational *s*. This preserves both evaluation points. Test whether the first correction, *n* times the ratio error, detects the derivative of the multiplier at 2. Check the scaling on monomials first and prove the interchange or restrict the conclusion. Ask which differential or arithmetic restrictions make any observable invariant.
4. Audit reduced denominators, approximation error and certified digits separately. Check [Fischler–Rivoal's E-operator results](https://arxiv.org/abs/1406.5995) and [mixed-value work](https://doi.org/10.1016/j.jnt.2024.02.016) at the exact applicable hypotheses. Distinguish G-functions, E-functions and their products. Keep the elementary analysis independent of any claim about algebraic independence of π and *e*. Verify external statements and current status separately before using them.

**Deliver.** A deformation theorem or counterexample with exact hypotheses. Separate endpoint invariants from representation-dependent limits and check priority.

## F · Effective Lambert observables

[Phase 79 quantitative test](../notes/phase79/Lambert/README.md#a-sufficient-quantitative-input-still-open) · [CC-71 interface](../NormalityChecker/Phase79LambertTransfer.lean) · [CC-68 crossings](../notes/phase72/Crossing.md) · [CC-69 signed law](../notes/phase74/Results.md) · [External dependency register](external-inputs.md#ringer-2026)

Start with the unshifted ordinary series at *k* = 1000, the translation 1/3¹⁰⁰ and the five crossing tests of CC-68. Recompute the BA-314 support lower bound for the modulus 3⁹⁹ and the available margin 0.00159613. Separate the combined model calculation from a guarantee on every sufficiently long actual prefix.

1. Replace the joint residue total variation demand with an explicitly defined test such as a smoothed word observable, a bounded-Lipschitz distance or a coarser modulus. Derive the cost of undoing smoothing, discarded residues, endpoint mass, all offsets, read-ahead, the incomplete last block and model truncation. Sum errors before comparing to the smallest crossing margin.
2. Check the support lower bound again for the new observable. In particular test whether a direct empirical law on long binary words recreates an infeasible sample requirement. Compare two measures agreeing under the proposed statistic but separated by the desired event. If all crossings are out of reach, choose one named statistic and give a nontrivial finite inequality.
3. Require an explicit computable onset for any claimed effective arithmetic rate. A conditional transfer should expose the exact missing bound and its dependence on the input. Reuse the omitted-offset, sign, progression and delayed-convergence controls. Keep Ringer's Theorem 3.6 explicit and distinguish it from classification and support results.
4. Audit the sixth signed family outside the original five. Determine whether its aligned and progression premises suffice for a CC-71 specialization. Formalize an actual additional deduction if justified. Keep external toolchains isolated and state unresolved hypotheses as arguments.

**Deliver.** An error ledger for at least one observable, a cost bound or demonstrated obstruction, and the sixth-case dependency verdict. Do not change provisional Lambert statuses solely because a conditional implication was verified.

## Review and formalization

### Independent reviewer prompt

> Independently reconstruct the claim at the supplied SHA. Verify sources, types, quantifiers, limits and constants. Try to refute it with the assigned controls. Replay consequential checks on Hail. Return a verdict, location, first gap, proof or witness, surviving claim and next test. Commit only the assigned review file and report both SHAs. No pushes or children.

Use unique paths under `reviews/phase80/`. Resolve small issues centrally. Recheck substantive changes at their revised commits. Record unresolved objections. Cross-model review is not independent human peer review.

**Lean priorities.** Start with A’s finite window, C’s branching bound and F’s offset transfer. Consider B’s budget, D’s height and E’s control lemmas where they change the evidence. One owner per new NormalityChecker module. Reuse existing interfaces. Audit types and premises. No new axioms or proof gaps. Coordinator alone edits shared and generated records via the prescribed workflow.

**Search support.** Record the [engine](engine/README.md) or [proof index](engine/proof/README.md) query, domain, certificate, control and replay. If no adapter fits, supply a local checker and describe the gap. No production jobs or shared store changes.

## Integration and close

Follow the [live phase checklist](../AGENTS.md#closing-a-phase), [phase folder convention](guide-contributors.md#phase-folders) and [review procedure](../review/README.md). From Windows run Lean, manuscript builds and Linux verification on Hail over SSH, never WSL. Record every command and exit status. Stop at a failed prerequisite, fix it and replay affected gates.

1. Integrate reviewed work on the phase branch. Write `notes/phase80/Results.md` linking all six notes, the independent A report and subsequent reviews. Assign permanent IDs only at integration. Check statements against evidence, register results and proved limitations, and complete `docs/data/phases.toml` including modules, folders, review and receipt. Apply the [benchmark schema](benchmarks/SCHEMA.md) and keep the 50-constant roster fixed.
2. Choose one label per claim from Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input and Open. Separate finite formal lemmas from analytic conclusions. Claims about selected sums, reordered primes, typical parameters and external implications cannot automatically promote an original constant.
3. Assign each new module to one build unit. Update imports and Audit.lean. Inspect phase-range validators and update justified inventories without weakening checks. After Lean changes run on Hail, repeating sync after any audit edits. Never hand-edit generated files.

~~~sh
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
~~~

4. Update research directions, affected counts and the README survey when warranted. Inspect changed README formulas in rendered GitHub Markdown. Compare any new publication with the cited version before changing its review status. Check generated outputs, site behavior and warnings against baseline.

~~~sh
python3 scripts/check_external_inputs.py --online
python3 scripts/portal.py build
python3 scripts/portal.py check --strict
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
~~~

5. Commit the integrated sources. Append missing reachable commits to `review/commits.tsv`, including the prior receipt and planning commits where applicable. Add `review/phases/80.html`, update affected sections and rebuild. Commit the review before pinning source snapshot **S**.

~~~sh
python3 review/build.py --pdf
python3 review/build.py --check
~~~

6. Refresh the proof index. Inspect the diff, including any inventory-test update made by the refresh tool. Commit only the intended lock changes as **C**. Check that the pin still matches S. Any later source repair needs a new S, lock commit and affected checks.

~~~sh
S=$(git rev-parse HEAD)
python3 scripts/refresh_proof_sources.py apply . "$S" --write
# After inspecting and committing the lock
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
~~~

7. On a clean full-history Hail checkout of **C**, verify required tags and pinned dependencies. Run the two gates below and replay every new checker. Record skip counts, optional verifier coverage, axiom reports, hashes, precise environment and clean status before and after.

~~~sh
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
~~~

8. Commit only `reviews/phase80/Verification.md` with dispatch, S and C commit and tree IDs, actual commands, outcomes, log digests, warnings, scope and unresolved items. Cross-check identifiers against the registry and the evidence credited. Verify the receipt-only diff, the full diff against dispatch and a clean tree. Push the Phase 80 branch alone to origin, then verify the remote SHA.

**Final report.** Give claims, evidence, paths and open steps per package. State the selector budget, background, uniformity and radix. Separate natural and permuted primes, effective and conditional rates, and endpoint and coefficient results. Record benchmark changes and Phase 81 recommendations.
