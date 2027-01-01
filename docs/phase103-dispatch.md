# Phase 103 · Proof of the Fourier law, sharper thresholds and local lifting

**Future research assignment.** Begin on owner dispatch only. The central question is how much Fourier decay actually forces the usual exponential growth rate of passing base ranges. The formal goal is to derive the missing probabilities from the measure hypothesis, starting with the adaptive flag estimate. The discovery goal is a theorem about the dependence on tolerance that goes beyond optimizing a number at one half.

[Phase 102 decisions](../notes/phase102/Results.md) · [Challenge and repairs](../reviews/phase102/Challenge.md) · [Verification](../reviews/phase102/Verification.md) · [Replay](../notes/phase102/OwnerReplay/README.md) · [Directions](research-directions.md) · [Objectives](research-objectives.md) · [Registry](registry/SCHEMA.md) · [Benchmarks](benchmarks/SCHEMA.md)

## 1. Priorities and authority

| Track | Share of research effort | Main deliverable | Decision point |
|---|---:|---|---|
| A · Lean probability proof | 40% protected | Prove the actual adaptive flag estimate and join as much of GF-729 as possible to GF-732 | Does the model identify the mass of the actual weighted leaves, with the necessary relative precision? |
| B · Critical thresholds | 30% | Check smaller constants independently, then bound the threshold functions as tolerance decreases | Does the coefficient stay fixed as rate slack goes to zero? What still depends on tolerance? |
| C · Arithmetic of √7 | 20% | Test exact cancellation with additional lags, or prove a new obstruction to it | What exact identity survives where every finite-precision test can be fooled? |
| D · Transfer to a named number | 10% maximum | Identify an arithmetic substitute for averaging, or stop with a precise missing estimate | Does any proposed mechanism use the true initial state in a way a reset cannot imitate? |

These shares govern mathematical work. Protect independent challenge, owner replay, integration and cleanup separately. Spend at most the first third of B on numerical constants before testing tolerance dependence. If D stops early, return the unused effort to A and B. Do not measure success by the number of registrations. A genuine flaw in an existing result takes precedence over extending it.

Read AGENTS.md, runtime instructions and this complete brief. When dispatched, verify the full SHA and tree in the launch prompt on the local branch `research/phase-103-dispatch`. Preserve the cleanup policy in its history. Create or safely resume `research/phase-103-fourier-thresholds` from the dispatch commit. Do not use an older main checkout or reset other work.

| Previous object | Commit | Tree |
|---|---|---|
| S102 | `3b78ee7909fc67e48b60cd2a23fb1879cdb3a61a` | `d0ec8165160db350f685e09a9e1b23dec8712f02` |
| C102 | `0ece1e227de5822ee619d1220a7cc0321c441ed0` | `6ddbd0f9333edb9e6f9d05228d8dcef6c54dc8db` |
| R102 | `7092aa64d80455f2d21942386bca24053ff9cf22` | `49783584d0ed4e77a340949a43d3a182b3673c66` |

Confirm S102 → C102 is the documented lock delta and C102 → R102 adds only `reviews/phase102/Verification.md`. Confirm the dispatch has parent R102. Record fresh refs, worktrees, free storage, toolchain, warnings, source fingerprints and public state before starting. Baseline is 1,039 statements, 387 barriers, 499 Lean modules in seven units and 7,637 indexed declarations. The permanent rosters have 50 BC, 27 BF, 15 EOP and 28 OB identities. Preserve the historical audit, earlier proof locks and receipts.

**Research only.** The only authorized external write under the execution brief is the final Phase 103 research branch push, after the complete verification and privacy gate. No publisher or account action, contact, upload, submission, preprint edit, publication dispatch, PR operation, merge, main change, tag, release, deployment, automation or Phase 104. Preserve all private editions, earlier handovers, live databases, certificate stores and standalone investigations. A private recommendation about possible future publication is requested in §H. No manuscript edits or release packet.

### Execution and independent review

Follow the current project and provider instructions. Before multi-child waves and after rate limits read the routing guide and run the prescribed subscription check. Check orchestrator capabilities before the first delegation. Disjoint implementation work in prepared worktrees and independent review assignments are authorized for execution. Prefer a reviewer from a different provider. Use Claude 5.6 for Claude assignments where available, never via Cursor. Respect refusals and current tool constraints. No nested waves or polling loops. Await completion notifications. Use Hail over SSH for Lean, Linux verification and any TeX. Check scratch capacity, quotas and peak concurrency before starting large builds. Serialize memory- or disk-intensive jobs when necessary.

1. **Scope freeze.** Open `notes/phase103/Results.md` with current decisions, assumptions and dated chronology. Give independent readers A0, B0, B1, C0 and F0 only their individual questions and permitted inputs at R102. Collect their first answers before sharing the draft routes, numerical proposals, private notes or other verdicts. A0 is particularly important because the Phase 102 lower first pass was unavailable. Label exposure honestly. If a reviewer is unavailable, continue independent work and disclose the missing coverage.
2. **Parallel development.** A owns `notes/phase103/Flags/` and Phase103Flag modules. B owns `notes/phase103/Thresholds/` and Phase103Threshold modules. C owns `notes/phase103/Lifts/` and Phase103Lift modules. D owns `notes/phase103/Transfer/`. F owns independent consumers and `notes/phase103/OwnerReplay/`. Agree shared theorem types before writing dependent code. The coordinator alone integrates common imports, build units, chronology, registries, tests and generated products.
3. **First decision.** Return a short progress report identifying the strongest instantiated Lean type, which coefficient margins survived, the first unresolved tolerance-dependent loss, and each C/D decision. Redirect time from failed mechanisms. Continue authorized work without waiting for routine approval.
4. **Challenge.** Freeze exact candidate revisions. Assign a fresh challenge for each consequential result and a separate semantic review of Lean claims. Supply the actual source via reachable pins or complete authorized changes. Give substantive rechecks the original brief, prior objections and repaired pin. Seek counterexamples, missing constants, wrong probability spaces, incorrect proof scope and prior results implying the claim. Record blockers, majors, minors, repairs and independent recheck status. Narrow or withdraw any claim with an unresolved major defect.
5. **Close.** Complete F–H, including anonymous reproduction and the final two-host inventory. At every handoff preserve reachable commits and compact evidence before retiring finished temporary checkouts. Keep private inputs and administrative records out of Git. Provide standalone public proofs even when the initial idea came from a private note.

## 2. Mathematical contract

For an integer base $b\ge2$, take the fractional parts of $b^ix$ at $0\le i<N$. Use terminating expansions and half-open intervals. Extreme discrepancy tests all intervals and star discrepancy tests initial intervals. Prove the circular-arc conversion by complements, with wrapping and boundary conventions. Equality at the tolerance passes. The first failing trial of an injective list starts at index one, with infinity allowed. Natural order uses $L(j)=j+1$. At N the persistent test requires passage at every later length, including N, at the original tolerance. Distinguish ordinary and persistent extreme and star indices. All logarithms are natural unless marked otherwise.

For $0<\epsilon<1$, let

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\rm KL}(p+\epsilon\Vert p),\qquad
T_\mu(H)=\sup_{h\in\mathbb Z,\ |h|\ge H}|\widehat\mu(h)|.
~~~

Use Borel probabilities with $T_\mu(H)\le C_\mu\exp(-c\sqrt{\log H})$ for all sufficiently large H. The prefactor and onset may depend on the law. A proposed c must precede the measure, every rate slack and the almost-everywhere point. State whether c depends on the tolerance. Keep the big-O, eventual unit-prefactor and global unit-prefactor classes distinct. For a predetermined countable collection of injective lists the exceptional set can depend on the collection. A list chosen after seeing x is outside this contract.

For each natural scan R distinguish the infimum of sufficient c for the lower rate at least I, the upper rate at most I, and the full limit I. Call the first and third $c^-_R(\epsilon)$ and $c^{=}_R(\epsilon)$. Treat attainment at an infimum as an additional theorem. Preserve ordering between tests and separate any statement for an individual list, for every predetermined list, or for natural order. Lebesgue measure witnesses the tight typical rate. A lower-rate counterexample for natural order does not establish failure of the upper-rate assertion.

**Starting evidence.** [GF-729 lower](../notes/phase102/Lower/README.md) and [upper](../notes/phase102/Upper/README.md) prove the full result at coefficient 13 on paper for tolerance one half. Each other fixed tolerance has a finite coefficient of its own. [GF-730–732](../notes/phase102/OwnerReplay/README.md) verify a partner count, finite budgets and layers, and conditional transfers. [GF-733](../notes/phase102/Sharpness/README.md) rules out combining the stated early-selection and all-base negative-part assumptions at any positive uniform decay coefficient. The earlier variational inequality remains valid. Review [GF-689](../notes/phase95/Critical/README.md), [GF-699](../notes/phase96/Saturation/README.md), [GF-707](../notes/phase97/Fluctuations/README.md) and [GF-711](../notes/phase97/Structural/README.md) before optimizing or reusing a barrier.

## A · Formal probability proof at coefficient 13

### A1 · Freeze the proof gap

Begin at [Phase102Transfer](../NormalityChecker/Phase102Transfer.lean). Write out `LowerInput` and `UpperInput` with their exact trial sets, floor versus ceiling conventions and extended-real measure sums. Work backwards to the missing single-arc bound, single and good-pair forcing comparisons, and the separate small-base summability estimate. Work forwards from [Phase102Budget](../NormalityChecker/Phase102Budget.lean), [Phase102Sharp](../NormalityChecker/Phase102Sharp.lean) and [Phase102Partners](../NormalityChecker/Phase102Partners.lean). At each interface list the exact formal input, its intended producer and residual paper step. Check whether each imported result needs all positive decay coefficients. A single fixed coefficient cannot instantiate such a hypothesis.

Aim for one theorem over the actual probability space at c=13 implying all four limits for a fixed admissible list. Include natural order and the countable intersection if reached. **Protected formal milestone** if the complete law remains out of reach is an instantiated bound on the integrated mass of actual flagged leaves of the Phase 102 construction, with a proved comparison relative to the independent binomial probability. An abstract lemma assuming the desired flag probability, a fresh numerical layer estimate or a transfer assuming analytic summability is insufficient to claim this milestone. Keep the original constants until the main formal proof is secure.

### A2 · Finite path model and its meaning

1. Set $n=N-2$, omit times zero and one in auxiliary tests only, and handle sufficiently large N explicitly. At tolerance one half use grid rounding at mesh $1/N$ and a covering threshold $\lceil N(v+1/2)-4\rceil$ for each fixed arc length v. For forcing use the minimizing p, $q=p+1/2$, $h=\lfloor Nq\rfloor+1$ and $a_N=\Pr(\operatorname{Bin}(n,p)\ge h)$. Show the direction back to the original tests. Include impossible counts, empty and whole arcs and finite exceptions.
2. Formalize the translated dyadic grids through $l_f=\lceil10\log_2 N\rceil$ with $\delta=N^{-12}$. Prove existence of a common translation avoiding both endpoints by more than δ at every level for the given arc. Translation is fixed before the random point. Establish partition of unity, mass, nesting and the three-child identity for triangular hats. Keep repeated paths and their scalar weights.
3. Pre-sample independent coordinate paths to the last level. The initial center is uniform. At each refinement use probabilities $1/2,1/4,1/4$ for the central and neighboring children. Prove consistency of the marginal uniform center distribution and the product law at each deterministic level. A finite sum proof on complete path spaces is acceptable. Show that revealing only selected coordinates gives precisely the integrated mass of each leaf, despite adaptive stopping. Account for the descendants of inactive coordinates and early termination.
4. Keep the stop order explicit. A node with impossible or certain count stops. An unresolved node at the terminal level receives possible and certain labels. Earlier, if active count exceeds $D(N2^{-l}+\log N)$ it is flagged. Otherwise refine every active coordinate. The covering schedule starts at level 7 with D=100, the forcing schedule at 5 with D=25. Show inactive coordinates keep their membership and verify the prefix cost through every retained time, including flagged branches.
5. Freeze the two probability spaces separately. Product length and the independent center experiment establish flag costs. The original coordinates share a single x under μ, with independent smoothing noise. A proof transferring independence of the centers directly to the original orbit is invalid.

### A3 · Relative probability and composition

For $r=2^{-l}$, show the enlarged-center probability w lies between v and $\min(1,v+3r)$, and at most $4r$ of center mass is active. Check the two δ slivers, closed support, wraparound and saturation. Derive the binomial tilt using the supporting inequality, including $0<\tau<7/3$ and $e^\tau<10$. On completed paths at each flag level combine the inflated hit count and the active count. Verify the two strict margins $27+40(e-1)<100$ and $7+(52/5)(e-1)<25$.

Pursue the written $O(e^{-NI}N^{-24})$ total flagged mass. Do not drop $e^{-NI}$. For forcing, derive a lower bound on $a_N$ of order $N^{-1/2}e^{-NI}$ or prove a sufficient explicit polynomial substitute with the downstream exponents recomputed. A direct binomial mode bound with a polynomial loss is a valid alternative to formalizing Stirling. Compare the terminal eroded and enlarged tails by **relative** likelihood ratios at the same integer threshold. Charge the flags only once. No additive $N^{-k}$ error can replace a relative bound for this event.

Advance to the normalized finite noise density, its polynomial bandwidth $N(N^{14}-1)$, leakage negligible even relative to $a_N^2$, positive bracket sandwich, last occupied Fourier layer and integration. Check the time change $T=d-1$ and zero coefficients after d. Sum leaf errors using positivity and zero-mode factors. Prove the small-base progression estimate independently of the large-base analysis. Compose the single and pair bounds into a normalized variance inequality with the diagonal and exceptions charged at single-event cost, then summability. Retain arbitrary nonmonotone lists and infinite-index cases where proved.

**Stop and narrow** if the only formal result models independent trials, assumes an unidentified map from leaves to events, replaces the original point by two independent points, or omits the relative comparison. Return the exact proved theorem, minimal missing lemma, dependency graph and next executable check. Where an analytic step is inaccessible, work on independent downstream implications under named hypotheses without promoting them to the full law.

## B · Smaller coefficients and the threshold as tolerance decreases

### B1 · Audit the half-tolerance proposals independently

After the unaided passes, reconstruct the private coefficient note from the Phase 102 definitions. Do not assume either candidate. Give separate decisions for 10 as a sufficient lower-rate coefficient and 25/2 for the full limit. Check the second even if the first fails by testing the lower argument at 25/2 itself. Keep a separate record of the upper-only result. Never replace 13 in a frozen proof.

**Lower at 10.** Keep $s=\lfloor N/64\rfloor$, $t=\log b$, $u=t+6\log N$, the original majorants and the step-20 exception. Try the cutoff $\gamma=9/25$, split length $\lceil14u/5\rceil$ and last block with absorbed remainder. Audit the following.

- Intact and split constant rows require separate sums. Check $9/25<(3/8)(63/64)$ and $(3/8)(14/5)>1$. Treat the finitely many small bases with the actual progression length.
- Bound the convex exponent $4j-10\sqrt{(s-2+j)t}$ at zero and at $(28/5)u+2$. Justify $u^2/t\le (9/25)N+o(N)$ and all flooring and onset losses uniformly over the range. Verify $100/64>9/25$ and $10\sqrt{28/5}>1+4(28/5)$. Retain the additive 8 until it can be absorbed. Confirm the harmonic sum remains summable.
- At the covering cutoff test $10\sqrt{9/25}-(43/5)\log 2>1/40$. Confirm all geometric lower bounds and the changeover between the two base ranges.

**Full limit at 25/2.** Rebuild the forcing prefix from the finite increments, rather than rounding an already rounded bound. For $T=d-1$, $R=\sqrt{NT}$, test

~~~math
5T+(25/16)T+(63/10)(R-T)+O(\log^2 N)
\le (657/100)R .
~~~

Check the uniform remainder against $(3/400)\sqrt N$. Use forcing cutoff $\gamma=133/250$ and prove $\gamma<I(1/2)$ independently. Verify the pair count under the new cutoff, with the same d convention and no upper magnitude bound. Recheck

~~~math
(25/2)\sqrt{133/250}-2(657/100)\log 2>1/200.
~~~

Use the smaller decay margin in all layer sums. Check the necessary fixed inverse powers and independence of the rate slack. Certify scalar bounds by two genuinely different methods where feasible. Audit the proof wherever 13, 6/25, 1/2, 43/5, 33/5 or the old margins entered. Distinguish a finite arithmetic check from proof of an asymptotic theorem. If successful, parameterize the Lean layer instead of introducing many independent numerical variants.

**Structural follow-up.** Find the worst prefix ratio over the entire range of T and the exact limiting block endpoint costs. Test whether the forcing cutoff can be I itself, since the supercritical trial exponent exceeds I. Identify the remaining restriction on this particular proof method. A minimum over chosen schedules cannot certify the true threshold. Stop local decimal tuning once the dominant inequality is located.

### B2 · The more valuable question

For $\epsilon\downarrow0$, the established construction floor for natural lower and full saturation is
~~~math
c^-_R(\epsilon)\ge \sqrt{I(\epsilon)/\epsilon}\sim\sqrt{2\epsilon}.
~~~
Check its quantifiers in the original proof. Determine whether a matching order is possible. Make a serious attempt to disprove the proposed scale. Distinguish a bound on each scan from bounds on their maximum. A common constant for all sufficiently small **fixed** ε is a separate target from shrinking $\epsilon_N$.

Run three distinct tests, with a written loss table before any computational work.

1. **Track the inherited construction.** Starting from GF-729's other-tolerances section, extract an explicit asymptotic upper estimate with constants independent of ε in a specified interval. Account for tilt, grid size, smoothing, degree, small-base split, large-base cutoffs, prefix cost and any power of ε lost in comparing binomial masses. Establish a rigorous baseline before claiming an improvement. Decide whether it follows directly from the existing proof.
2. **Reduce the number of observed coordinates in the proof.** For a fixed arc of length v, n retained observations, S hits and a threshold h, test the factorial statistic $\binom S k/\binom h k$ with $k/n$ near $(h/n-v)/(1-v)$. Prove its independent-trial rate including rounding. Check whether restricting to sufficiently spread subsets preserves enough of the majorant for every possible arrangement of h hits. Bound each prefix of selected times and rederive the adaptive product comparison for them. A separate, more speculative tilted statistic for the upper law is in the private research memo. Test its variance and diagonal cost before using it. No iid assumption on x and no choice of subset for free after observing x.
3. **Seek an opposing mechanism.** Test a different construction of a measure with exceptional small-tolerance behavior. Identify precisely how it escapes GF-733. Prove positivity, frequency bounds through all stages, control of low-frequency leakage, and persistent exceptional mass for a single limit law at each fixed tolerance. A numerical optimum or finite stage cannot establish failure of a class-wide rate.

The best possible outcome would identify a sharp scale or refute it. Useful progress includes an explicit smaller asymptotic upper bound, an improved lower construction, or a uniform result on a specified range of arc lengths with the missing arcs quantified. If the new argument handles only one inequality, state which. A divergent cost in our chosen majorant does not imply divergence of the true threshold. Do not infer endpoint behavior by taking limits in sufficient constants.

## C · Additional lags over the quadratic field generated by √7

Read [the four-term obstruction](../notes/phase101/TraceSeven/README.md), [GF-734 and GF-735](../notes/phase102/TraceSeven/README.md), [the characteristic-seven Lean proof](../NormalityChecker/Phase102Trace.lean) and their challenge records. Use $K=\mathbb Q(\sqrt7)$, conjugation denoted by a bar, uniformizer $\pi=\sqrt7$ and normalized minimum valuation zero. Put

~~~math
A(Y)=g(Y)\bar g(Y^{-1}),\qquad M_n(A)=[Y^0]A^n.
~~~

The five-term residue example is $h=1+2Y+2Y^2-2Y^3+Y^4$. Its autocorrelation reduces to $Y^4+Y^{-4}$ in the residue field. The compatible lifts at all finite precisions and the impossibility of that exact two-lag support over K must both survive the new proof. A local solution is different from a point in K. Require a new identity or obstruction before increasing any precision.

1. **Restrict first to width four.** After translation and scaling, let g have degrees 0 through 4, with residue h. Write $A=U+B$ with $U=eY^4+\bar eY^{-4}$ carrying the actual extremes. The first moment forces the constant lag to vanish. Every additional lag in B vanishes on reduction. Retain relations from being an autocorrelation. Independent formal lag variables relax this condition. State the direction in which such a relaxation can be used.
2. **Test the first new constraints.** Expand $M_{2s+1}(U+B)$ by order in B. At width four the linear term cannot see lags ±1, ±2, ±3. Test the quadratic modes ±4, conjugation, equal versus unequal valuations and the next nonzero order. Keep the odd-order binomial coefficients, including divisibility by seven. Distinguish a tangent solution from an exact lift. Challenge the special relation among the additional lags by direct expansion.
3. **Seek global rigidity or an exact witness.** Try eliminating spurious components of the first moment equations with nonzero extreme coefficient and at least one genuine extra lag. Alternatively seek an exact symmetry or an algebraic generating function for every odd coefficient. If claiming all moment zeros, give an all-orders certificate and verify factorization by conjugate reversal over K. If a symmetry exchanges the extremes, derive its field-of-definition constraints. Local solvability alone is insufficient.
4. **Scope and lift.** At any larger width distinguish five surviving residues with additional higher-valuation terms, arbitrary dilations, and unrelated residue solutions. Do not translate a width-four obstruction into a field-wide claim. An exact autocorrelation solution still needs nonaliasing substitution, a genuine integer base and tail and discrepancy estimates. Do not conflate a changing base with fixed-base information.

Reproduce the old exact example, the finite lift and a failure of the original integer lift. Preserve known controls where additional lags disappear on reduction. Use independent Laurent multiplication and an exact certificate for any decisive elimination. If feasible, formalize a structural lemma that closes a real implication in characteristic zero. Stop if the only remaining result is more digits of the already compatible lift or another bounded support scan unrelated to a theorem.

## D · Can the proof methods help a fixed input?

Give this effort one bounded pass. Start with [the initialized logarithm comparison](../notes/phase101/LogGrid/README.md), [Phase 102 screens](../notes/phase102/Screens.md) and [CC-90](../notes/phase88/Radices/SharedFibre.md). Choose the most promising of adaptive resolution, relative error estimates or exceptional-pair counting. Identify exactly which object replaces the measure, which arithmetic input forces the required bound, which quantities remain fixed, and how the resulting estimate returns to ordinary digit positions of the same x. A point mass has Fourier coefficient magnitude one. There is no direct metric specialization.

For binary ln 2, retain the Taylor state determined from zero. Test any claimed estimate against both independent resets and the one-free-rational-start comparison. A failed attempt to reset a window does not establish a gain. Any pair count must also bound the nonexceptional contributions and their signs with no uncharged averaging across initial values. Count overlap and compare the final rate to CC-90 at the same horizons. An unchanged-constant theorem earns a separate independent reconstruction before any benchmark edit.

If the route assumes the missing cancellation, merely replaces it by another equivalent statement or needs changing the number or the base, issue a short stop decision. Do not spend the balance on prefix counts. Keep scattered-query complexity, P versus NP, further steering-exponent optimization, natural prime-order work, Champernowne searches, and the independent A007846 project paused in this assignment.

## E · Proof audit and source control

At the start of each serious candidate, perform a bounded search for earlier theorems and methods, using precise primary-source statements where accessible. In particular compare lacunary large deviations, Fourier decay for singular measures, threshold-event factorial bounds, finite adaptive partitions, and odd constant-term problems. Check current versions and exact hypotheses before using an external result. Record search dates, scope and unavailable sources. A failed literature search gives no priority claim. Do not infer that a tool limitation is a mathematical objection.

Builders return a pinned claim, proof dependency map, evidence label, smallest reproducer and first unverified inference. Challenge readers reconstruct load-bearing steps independently and test the strongest possible counterexample. Maintain the seven project evidence labels. Any substantial written bridge stays a paper proof with named Lean dependencies. Independent model review, a kernel replay and human peer review are distinct. Document reviewer access and unavailable assignments. Preserve failed arguments and corrections with exact scope rather than counts of rejected proposals.

For finite claims, require certified integer or rational arithmetic, interval enclosures for transcendental comparisons, expected outputs, alternate derivations and deliberate invalid inputs. Run isolated checkers with `python3 -I -B` and `python3 -I -B -O` on Hail. Compare bytes, exit status and stderr. Use outward-rounded bounds at all strict endpoints. Include at least one readable worked example for each successful research track. A numerical scan has no authority over an eventual or infinite claim.

## F · Independent statement checks and owner replay

Start with the [Phase 102 manifest](../notes/phase102/OwnerReplay/manifest.json) and [consumer](../notes/phase102/OwnerReplay/OwnerReplay.lean). Extend the one-command replay in a versioned consumer or additive runner, preserving the prior command at C102. Carry forward 63 headlines, four controls, 66 distinct propositions, 46 definition comparisons and 43 negative mutations in 39 groups. The inherited import closure is 135 project modules. Compute the new closure and counts directly. Retain the original conditional status of the steering and Schanuel controls and of the summability transfers. A separately proved premise does not change an older declaration's type.

Freeze independent mathematical types before reviewing implementation. Compare complete types and the meaning of definitions, including translated grids, path probabilities, leaf weights, stopping rules, ℕ and ℝ casts, count thresholds, strict failure, list hypotheses, prefactors, measure domains and all quantifier orders. Audit every dependency and axiom and replay each module. Permit only subsets of `propext`, `Classical.choice` and `Quot.sound`. No placeholders, unchecked computation, suppressed dependencies or relaxed tests. Reconcile the existing Phase70Cosine warning at line 234 separately.

For delivered claims include appropriate negative controls. Examples include losing a child weight, multiplying by the wrong number of descendants, transferring independence to the original orbit, changing the terminal threshold, using an absolute error in place of a relative one, choosing c after rate slack, merging two different cutoffs, charging a bad pair by a product, and promoting compatible local lifts to one global polynomial. Include the original binomial threshold when comparing an eroded arc. Check a named failure for every mutation. A parser error or unrelated mismatch is not an adequate negative control.

Have a fresh reader reconstruct the proof from public files without the private notes. Deliver a theorem-to-proof table with precise labels for fully replayed, conditional, paper and open links. In particular answer separately whether Fourier decay itself implies `LowerInput` in Lean, whether it implies `UpperInput`, and whether the same list, tolerance and coefficient survive through the actual four-limit conclusion.

## G · Integration, verification and reproducibility

The coordinator owns the final integration. Apply the phase-close rules in AGENTS.md. Keep the public tree focused on mathematics and reproduction. Retain physical logs, private manifests, review administration, private inputs and any publication impact note outside Git.

1. Update the dated results and assumptions ledger, challenge reports and actual evidence labels. Register major results once in the correct family, with permanent IDs, groups, quantifiers, narrowly typed relations and an accurate blurb within 280 Unicode characters. Add genuine barriers only with scope, mechanism, witness and exclusion. Keep proved statements separate from open questions and exploratory attempts. Link relevant nonfinite records to benchmarks. Mathematical status changes require a theorem meeting the exact field, base and quantifiers. Report evidence changes separately.
2. Add the Phase 103 record, modules, folders, review and available receipts using project conventions. Do not create dangling references to the future receipt. Preserve earlier receipts and list all 1,039 baseline results in the fingerprint reconciliation, with a reviewed exception list for genuine corrections. Check all existing 387 barrier IDs, the four rosters and relevant external inputs. Refresh the research directions and affected hand-written counts. Leave the centennial retrospective as a historical document. Update the readable README survey only as needed. Respect actual byte and word caps, inspect any changed formulas at rendered widths and avoid editing generated products by hand.
3. On Hail verify pinned tools, full history, dependencies, noninteractive PATH including Elan and Node, time and disk budgets, clean worktrees and isolated outputs. Integrate new modules into one build unit each. Run sync again after changes to Audit.lean. Prefer the existing toolchain and document any unavoidable difference. Run the following as applicable to the integrated work, with the project instructions taking precedence if commands have evolved.

~~~bash
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 scripts/check_external_inputs.py --online
python3 scripts/figures/build.py
python3 scripts/figures/build.py --check
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
~~~

Compare published statements before changing any review status. Check the actual Lean unit graph, declaration index, atlas, reader schema, site links and evidence paths. Exercise every new module with `lake build --wfail`, `lake env lean -DwarningAsError=true` on the appropriate source or consumer, and `lake env leanchecker -v`. Exercise the full public import closure. Derive counts from actual outputs.

4. Follow [review instructions](../review/README.md). Record the actual integration pin in the review ledger, update `review/commits.tsv`, write `review/phases/103.html`, revise affected sections, build the PDF on Hail and check the generated review. Inspect the changed pages, 320px site with and without JavaScript, search, formulas, links and offline reader. Produce two clean byte-identical reader exports. Compare incremental and cumulative reviewer maps. Check root and phase summaries for overclaims and stale status counts.
5. Run a privacy and scope audit before pinning. Freeze reviewed sources as S. Verify review freshness at S. Run `python3 scripts/refresh_proof_sources.py apply . "$S" --write` and commit only the permitted lock delta as C. Capture actual file names, commit and tree IDs. On a clean detached full-history checkout of that **exact C**, set S and C to the independently recorded full hashes, use fresh writable output locations outside the tree, and run the complete final gate.

~~~bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
test "$(git rev-parse HEAD)" = "$C"
test -z "$(git status --porcelain)"
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
OUT="$(mktemp -d)/replay"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT"
test -z "$(git status --porcelain)"
~~~

Repeat the specific new gates and independent checks on the final sources. Test the advertised owner command with ordinary defaults too. Log versions, timings, actual tests, expected fixtures, excluded optional verifiers, warnings, skips, repaired failures and SHA-256 digests. Require zero unexplained warnings, failures or skips. No weakening tests or hiding phase-specific exclusions. A source or lock change after the gate requires new pins and a fresh full run. Another commit with equivalent files does not substitute.

6. Only after success, add `reviews/phase103/Verification.md` alone as receipt R. Check parent C and the single-file diff. Scan the full outgoing history, commit messages, intermediate blobs and receipt for privacy, credentials, paths and unintended files. Check cumulative and incremental differences and integration feasibility against live main without modifying it. Push only `research/phase-103-fourier-thresholds` at R without force. Confirm the remote identity and immutable anonymous access to C, R, proof files and the receipt. Never publish the dispatch branch separately.
7. A fresh operator uses an unused anonymous public clone detached at C, documented prerequisites and the public command, with no private files or project build products. Record the dependency cache status and compare semantic statements, hypotheses, axioms, definition checks, controls and results with the pre-push run. Store post-push evidence privately and record it as post-push. Report any failure as a reproducibility blocker. Do not backdate the receipt or rewrite a pushed pin. Clean only owned scratch, checking absolute paths and Windows junctions before cleanup.

## H · Cleanup and the owner handover

**Mandatory at the end of each assignment.** Take an initial inventory of worktrees, free storage and owned scratch on Windows and Hail. Maintain an ownership ledger through every wave. Give the coordinator reachable commits or complete verified patches and archive unique evidence privately before retiring a worktree. Every agent retires its own workspace once dependent work is complete. The coordinator cleans up abandoned work after failures or cancellations. Keep only the primary checkout, active work, shared dependencies, essential sources, compact verified receipts and the requested final reader. Respect any earlier unreleased research and manuscript holds.

Inspect the path, repository identity, branch, reachable HEAD, staged, unstaged, ignored and untracked content, nested repositories, jobs, locks, mounts and links before removal. Preserve branch refs. Detach junctions and symlinks link-only. Use `git worktree remove` on finished, verified paths, without force. Safely retire redundant checkout copies, intermediate sites, anonymous replay clones and isolated Hail builds after verification. Never delete a sole copy, another job's work, the primary checkout or a shared cache. Verify the final worktree lists and free space on **both** hosts. Record a finished-tree exception only for exceptionally valuable evidence that cannot be preserved otherwise. Report any safety blocker with precise path, reason, owner and next action. No automatic cleanup jobs. Keep post-push cleanup evidence in the private handover without rewriting C or R.

Deliver a private Phase 103 handover and one offline reader alongside the existing deliveries. Include a short start page, a decision sheet, an assumption and constant ledger, challenge outcomes, exact public proof links, commands, digests, scoped negative results, the post-push comparison and a cleanup receipt. No publication package.

### Final report in this order

1. **What now replays from the Fourier decay assumption?** Show the shortest tested public command, one headline type per main result, all residual assumptions and the decisive signed-off proof map. State whether the complete coefficient-13 theorem is formal, partially formal or still at its previous scope. Include which part of the flag proof actually closed.
2. **How much decay is sufficient?** Tabulate the prior value, verified replacements and best unresolved interval for the lower and full thresholds separately. Include the decisions on 10 and 25/2, the optimality and endpoint questions, the asymptotic bounds as ε tends to zero and the limits of any restricted test. Identify any estimate that deteriorates as slack vanishes.
3. **What happened over the field generated by √7?** Give the exact lag class, moment identity, coefficient field, surviving controls, local-versus-global conclusion and any remaining lifting or discrepancy gap.
4. **Did any method transfer to a fixed input?** State the actual arithmetic result or the precise failure. Show any justified changes to mathematical benchmark status separately from changes to evidence.
5. **Can an independent owner reproduce the result?** Provide the public-clone verdict, G0 observations, Hail commands, success counts, exclusions, inherited warnings, failures and repairs, source/dispatch/S/C/R pins and trees, reader and ledger links, cleanup status and remaining external state. Report whether the new work suggests a future standalone paper, a companion to Information Cost or a hold, with overlap, proof and specialist-review reasons only. Keep the publication freeze intact.
6. End with no more than three next questions. Give the first discriminating test and stop condition for each. No subsequent execution or publishing action.
