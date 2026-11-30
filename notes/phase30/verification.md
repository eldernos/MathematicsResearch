# Phase 30 verification and review

The research checkpoint is on `research/phase-30-convergence-dynamics`. Its baseline is `5dc155fc65edccaddb3241b575fa5f83b9f99379`. The integrated research sources and final Stage 0 scope corrections are in [739bfe8](https://github.com/eldernos/MathematicsResearch/commit/739bfe8b53acb517e794a97ea7816c524e1038a9).

## Clean-checkout verification

On Hail the clean checkout of `739bfe8b53acb517e794a97ea7816c524e1038a9` passed **224/224 regression tests**, `lake build` (**8,830 jobs**), the axiom audit, localized joint tests, manuscript companion checks, and the declaration-index check. Each of the **283** source modules passed a separate `leanchecker` replay, followed by a successful root replay. The per-module checks were scheduled six at a time. The strict portal check reported **274 registered results** and 270 portal Markdown files. Citation, bibliography, the 26-file strict site build and all 18 figure variants passed. Archive verification checked source companions, SHA-256 and history for all 15 archived manuscripts.

All seven Phase 30 research scripts and the unchanged original probe passed on the clean checkout. Their complete default transcripts also matched the native Windows runs line for line. The Phase 27 expansion validator, Phase 29 barrier validator, Phase 29 classical and finite-distribution checks, and the Phase 26 mesoscopic carry checks passed. The updated barrier atlas passed its 8,121 exact checks together with the Phase 29 synthesis cases. The research commit’s hosted manuscript job also succeeded. [Hosted manuscript verification](https://github.com/eldernos/MathematicsResearch/actions/runs/46298884013) · [Hosted Lean verification](https://github.com/eldernos/MathematicsResearch/actions/runs/46298883994)

## Proof and certificate inventory

The declaration index has 2,537 named theorems and lemmas, up from 2,470. The new entries comprise 47 in [ConvergenceDynamics](../../NormalityChecker/ConvergenceDynamics.lean), 11 in [ConvergenceRuns](../../NormalityChecker/ConvergenceRuns.lean) and nine in [CoupledInnovationCertificate](../../NormalityChecker/CoupledInnovationCertificate.lean). The global axiom audit examines 3,102 public declarations, up from 3,015. Its accepted axioms are `propext`, `Classical.choice` and `Quot.sound`. The finite proofs connect to the actual radix expansion through the calibrated-frontier hypotheses. The operator `wordFreq 2 3 x 4` in the joint theorem counts the binary word 100.

- **Supplied experiment.** Replaying the original bytes and independently checking its rational enclosures gives the natural counts 725, 768, 680, 296, 0, 1,030 and 0, in probe order. The two logarithm series disagree on 742 natural prefixes and 386 half-place prefixes among 2,048 starts. [Probe audit](probe-and-controls.md) · [Control script](../../scripts/phase30_control_comparison.py)
- **Finite-word theorem.** The solver realized 1,438 four-edge paths and enumerated 158 common-output binary three-edge paths. The separate minima for the frequency of 100 are both zero. The joint minimum and maximum are both 1/5. [Certificates](../../scripts/phase30_convergence_certificates.py) · [Independent reconstruction](reviews/decoder-certificates.md)
- **One-symbol theorem.** Independent of the solver, the arithmetic checks enumerate 46,368 ten-edge paths and 6,944 rational threshold triples, including equality endpoints. Paired arithmetic sources are checked against their original positive partial sums at 8,192 shifts each. [Exact checks](../../scripts/phase30_binary_runs.py) · [Review](reviews/binary-low-innovations.md)
- **Logarithm and coupled expansions.** The six logarithm paths give fifteen pairs. The replay covers 55,234 exact checks and eight rational optimization bounds, and distinguishes the subdivided-Taylor estimate from the finite measurement on the original Taylor–atanh pair. [Coupled checks](../../scripts/phase30_coupled_frontiers.py) · [Taylor checks](../../scripts/phase30_log_two_innovations.py) · [Review and strengthened coefficient](reviews/log-two-coupling.md)
- **Classical applications.** Tests cover the two-radix factorial suffixes, BBP brackets and decimal cells, 136, 182 and 116 completed returns through shift 320 for √2, √3 and φ, the Lambert inequality and a finite split in the cap-two construction. The latter finite integration illustrates one stage of a countably infinite proof. [Classical checks](../../scripts/phase30_classical_frontiers.py) · [Applications checks](../../scripts/phase30_frontier_applications.py) · [Classical review](reviews/classical-applications.md) · [Cap-two review](reviews/cap-two-normality.md)

The registry adds GF-84 through GF-94. The new convergence atlas has 15 frontier records and the expanded barrier atlas has 52. BF-18 and BF-26 now reference the ordinary E(64) four-zero estimate. BF-20 references the separate one-generator cap-two theorem and records its remaining quantitative and countable-generator questions. The categorical statuses and the 50-constant and 27-family rosters are preserved. No manuscript source or release record changed.

## Independent review and repairs

The Stage 0 review rederived GF-77 and the precisely stated GF-79 through GF-82 results. It identified three ancillary errors involving the BBP pole center and admissible ranks, the dependence of a product bound on actual maximal runs of a single orbit, and the treatment of repeated assigned primes in the triple sieve. The follow-up review accepted those theorem-body repairs. Its remaining comments on the reset summaries, missing-digit dimension argument and two-sided slack enclosures were addressed at the research checkpoint. The two finite slack intervals still reproduce as [578.63,578.64] and [531.85,531.86] bits. Paper XV’s endpoint growth and stage initialization remain on the expressly requested pending ledger. [Baseline audit](reviews/phase29-baseline.md) · [Post-repair review](reviews/phase29-repair-disposition.md)

For the new proofs the repairs include signed terminal-state compatibility, separate endpoint marks in the finite exceptional count, an enclosure check for the reset numerator, the distinction between forced and allowed window frequencies, scale and truncation conventions for external results, and the domain of the enumerated algebraic branches. The logarithm reviewer also sharpened the square-logarithmic coefficient to 1/(2 log₂ 34). The cap-two proof depends on the published Baker–Banaji theorem and is a paper proof. Its human review and historical priority have not been established. All delegated work used Codex models in separate worktrees. Cross-model review is not independent human peer review.

## Disposition after the final review

The final independent reviewer accepted the integrated GF-87 theorem, the cap-two construction at its one-generator scope, and the other principal results. For E4 it identified one remaining finite-prefix defect. A length-*L* window can consist of neutral innovations and still fail to certify an output word if one of its *L*+1 residual marks falls outside the calibration. The repaired display subtracts *B*ₙ,ₗ/*N*, where *B*ₙ,ₗ counts complete starts touching an exceptional mark, including the mark at *N*. At fixed *L*, finitely many exceptions give a vanishing proportion as *N* grows. Both directions of the asymptotic equivalence retain their stated hypotheses. [Final independent review](reviews/final-disposition.md) · [Repaired inequality](probe-and-controls.md#e4-maximal-discrepancy-and-the-sharp-role-of-calibration)

The coordinator checked the revised inequality against the reviewer's example: at *x* = 4/3, *N* = 16, and *L* = 4, the discrepancy is 2/3 while the superseded lower bound gives 11/16. A second example at *N* = 64 and *L* = 5 gives 2/3 against 7/8. The revised inequality passes both and all 2,200 additional rational cases in the reproducible regression. This last check is a coordinator disposition after the independent review. The phase used 17 Codex child assignments, including eight research or formalization assignments and nine review or recheck assignments. [Regression test](../../scripts/test_phase30_frontiers.py)

The corrected research head [0150881](https://github.com/eldernos/MathematicsResearch/commit/0150881a6e19a81224f6b1976aba282b746bd74a) passed **225/225** tests on both Windows and Hail. On a clean checkout at this SHA, Hail also repeated the 8,830-job build, 3,102-declaration axiom audit, 2,537-entry index verification, root kernel replay, coupled certificate, strict portal and site checks, figures and archive integrity. A Git comparison verified byte-identical Lean sources and toolchain inputs to the 283 individual module replays at `739bfe8`. The final note edits were checked for local link and section-anchor integrity across all 18 Phase 30 notes.

## Reproduction

From the repository root on Hail, use the pinned Lean toolchain and run `bash scripts/verify.sh`. This runs regression tests, the root build, axiom audit, localized joint tests, manuscript companion checks, theorem-index and portal checks, citation and site checks, each Lean module replay and the separate root replay. The independent module replays can be scheduled in parallel.

```sh
python3 -B scripts/phase29_convergence_dynamics_probe.py
python3 -B scripts/phase30_control_comparison.py --json
python3 -B scripts/phase30_convergence_certificates.py
python3 -B scripts/phase30_binary_runs.py
python3 -B scripts/phase30_log_two_innovations.py
python3 -B scripts/phase30_coupled_frontiers.py
python3 -B scripts/phase30_classical_frontiers.py
python3 -B scripts/phase30_frontier_applications.py
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history
```
