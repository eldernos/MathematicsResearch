# Integration map

The review branch stores Phase 67 as a standalone package. It does not integrate either phase into the production Lean library, index, registry, benchmark tables, website or manuscript archive.

## Phase 66 as a separate prior input

Obtain the earlier Phase66.zip from the owner's local Phase66-Review folder or the Phase 66 handoff. Its SHA-256 is `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`. The internal directory is Phase66. Its SHA256SUMS digest is `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`. Verify the 65 entries, then read Report.md, Checks-and-corrections.md, Verification.md and Review-guide.md ahead of working notes. There is no public permalink for that separate archive.

If approved later, integrate R1 → AllBases → Density → Limit in that order. TwoLags is independent. D-Markov is the separate one-step algebraic reduction. Keep Euler.md, Controls.md, Ternary.md, Support.md, Signed-sums.md, Parity.md and their corrected proofs with their own certificate sources. Preserve the distinction between the formal density theorem for Euler's number, generic hypotheses, and the paper measure argument. Do not re-credit these as new Phase 67 work.

## Phase 67

All four Lean files compile directly against the Phase 65 environment. They do not import standalone Phase 66 modules.

| Current file | Proposed destination in NormalityChecker | Coupling and review |
|---|---|---|
| R/General.lean | Phase67GeneralRepetition.lean | Mathlib only. Its finite-alphabet definition of the word and earliest offset needs an explicit equality bridge to the Phase 66 wordAt presentation before replacing any prior API. Preserve both density statements. |
| A/Suffix.lean | Phase67EulerSuffix.lean | Uses ClassicalDigitObstructions and Phase56ClassicalRecurrence, including private imports. Expose only needed helpers and retain the multiplier quantifier. |
| R4/Peeling.lean | Phase67EarliestDenominator.lean | ConvergenceDynamics and LambertDisjunctivity. Bridge Earliest to both word representations. Formalizing the primitive denominator and multiplicative order conclusion is a further step. |
| V/Memory.lean | Phase67MemoryEndpoint.lean | Mathlib only. Add the measure-to-recursion bridge before calling the full probability statement kernel-verified. Keep the older unrestricted law and one-step ceiling separate. |

Move theorem audit commands to the project audit and add root imports, coverage entries and replay jobs. Keep the exact Python witnesses with their inputs, opt-mode comparisons and output digests. Preserve the correction ledger beside the papers. The scripts with the generic name check.py need distinct paths.

Candidate registry families, with identifiers to be allocated only at integration, are the general word theorem, the two norm-based run bounds, signed Padé transfer, earliest-denominator rigidity, lag-sensitive density, separated matching, and finite-memory parity. Candidate barriers are the two-anchor rigidity and separated-window family, the high-coordinate binary limitation, the two-head denominator obstruction, and canonical finite-memory approximation failure. The claim on each should inherit its exact dependencies. There are **no proposed permanent benchmark status promotions**.

## Later production gate

Use a clean isolated research checkout. On Hail rebuild with the pinned toolchain, run lake build, refresh the declarations using NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean, then run Audit.lean and leanchecker on all affected modules. Refresh the portal, validate it, review rendered GitHub equations at desktop and narrow widths if they change, check occurrence benchmarks, barrier atlas, inventory, paper history, source pins, site tests and strict build. Run the full verification suite and reverify the frozen mathematical commit. Keep any receipt-only update separate and distinguish Hail results from GitHub Actions. No merge, archive edit or external publication is part of the present review.
