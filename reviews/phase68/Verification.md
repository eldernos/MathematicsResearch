# Standalone verification receipt · 14 December 2026

**Result.** Six Lean compilation and checker passes, including the aggregate audit. Thirteen Python programs each passed twice with identical standard output. The research tree and the existing Hail project remained clean. There was no repository integration, project-wide verification run or publication. The [claim ledger](Claims.md) takes precedence over provisional labels, hashes and recommendations in individual research notes.

## Frozen comparison inputs

| Input | Identity and check |
|---|---|
| Phase 65 integrated research baseline | Receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`. |
| Phase 66 standalone | ZIP SHA-256 `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`. Manifest `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`. 65 content entries matched. |
| Phase 67 standalone | ZIP SHA-256 `3d2ddf6b438dd4c896bae387070f7f6e5ed4c16c2e77e61bddeb1ee79598a23c`. Manifest `d51312eb7ca9a6d53bf5bdd9ed6f3096334fac0e4efded1267cade9bca1d4cde`. 62 content entries matched. |
| Pinned [Phase 67 review tip](https://github.com/eldernos/MathematicsResearch/tree/2637db3b8255e4ab45e32ef093d5310ae35d345d) | `2637db3b8255e4ab45e32ef093d5310ae35d345d`, tree `115d2c56494636da5c507a0ca8addbcc575c5f34`. Origin's Phase 67 branch was unmerged at intake. The merge base with origin/main was `0d3d79ae960faf15d0d405b69c10f8a70c760d14`. |
| Hail prebuilt read-only project | `cf0518968661cce579c2099689fb2188149928b0`, tree `b810759d845e99e1511571f842082cf6946c457c`. The difference to the pin is confined to two Phase 67 review documents. Lean sources and dependencies are identical. |
| Hail Linux over SSH | x86-64, Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Python 3.14.4. Fresh scratch for new modules and outputs. No WSL. |

## Replay from this directory

Use the built project at either matching revision above. Set `BASE` to its absolute root. Confirm the printed revision before accepting a rerun. The shell scripts use temporary output directories.

~~~bash
sha256sum -c SHA256SUMS
bash Verification/lean.sh "$BASE"
bash Verification/python.sh A/*.py B/*.py C/*.py D/*.py
bash Verification/python.sh E/*.py F/*.py G/*.py
bash Verification/python.sh Verification/reference.py
~~~

[Lean driver](Verification/lean.sh) · [Transcript](Verification/lean-final.log) · [Aggregate declarations](Verification/Audit68.lean)

The driver hashes the actual Lean input, scans for bypasses and unfinished proofs, records dependency resolution, compiles an object and runs `leanchecker` on each module. It verifies the project import resolves under the pinned build. The isolated output directory precedes existing search paths. Five research modules and the audit all returned 0 at both steps. The 227 axiom reports cover 185 distinct declaration names with repetitions across files. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. There were 23 deprecation warnings, no failed proofs or new axioms. The final run includes both the repaired support module and the later ordinary-change extension.

| Module | Scope of kernel verification |
|---|---|
| [Sign](B/Sign.lean) | Sine signs and recurrence, finite bands and the two-harmonic sufficient condition. Uses the project digit reader. |
| [Support](B/Support.lean) | S2 on bands and prefixes, sufficient support excess. Uses its own definitions. The paper sharpness examples were excluded. |
| [Ramification](C/Ramification.lean) | Formal series inequality using ordered tuples. |
| [Golden](C/Golden.lean) | Real nearest-integer corrections for φ and a finite sixth-power inequality. |
| [Changes](C/Changes.lean) | Ordinary fractional ternary changes of φ and nearest-integer corrections of 2φ. |

The sharper constants, multiplier descent, general algebraic projections, prediction and discrepancy estimates remain paper results. Neither a recurrence premise for an individual constant nor a new external theorem was replayed in this gate.

## Computational evidence

[Python driver](Verification/python.sh) · [A through D](Verification/run1.log) · [E through G](Verification/run2.log) · [Independent checks](Verification/extra1.log)

For each input these logs give its SHA-256, command, exit code, both output hashes, empty error stream hashes and the normal output. Each normal and optimized invocation returned 0. Byte comparisons passed. The archived Python sources have no assertion statements. The final transcripts govern where early diagnostics or scripts changed, including the collision indexing and exact comparisons in the quadratic, orbit and order tests.

* A and B test actual initialized rows, signs, thresholds and controls. The [separate reconstruction](Verification/reference.py) tests residue packing for both multipliers through row 96, widths up to eight, and checks the finite-lag formulas. An upper limit on the widths tested is not a proof of the maximum possible width.
* C uses exact arithmetic for the lift, Ostrowski expansions, and genuine quadratic digits. Sign decisions use integer parity or certified bounds. The reference run checks both roots through 8,192 places. It does not prove the sign of the excess along unbounded cuts.
* D through G include cancellation controls, joint entropy examples, rational tails, support and gap calculations, plateau denominators and order sieves. The recorded finite ranges do not certify conjectured limiting distributions, optimal sieve costs or absence of later coincidences.

The content manifest covers the portable files except itself. The archive is external to it. For an integrity check after extraction compare the set of paths as well as every digest. The archive digest is supplied separately. All evaluations by other models were internal AI checks. There has been no independent human peer review.
