# Proposed Phase 84 Results baseline — 21 December 2026

> **Proposal only.** The coordinator owns `notes/phase84/Results.md`; this file is a dated starting draft, not a live claim ledger. All new mathematical proposals remain **Open**. Cross-model review is not independent human peer review, and finite computations establish only their stated finite facts.

## Dispatch identity

| Item | Verified starting value |
| --- | --- |
| Dispatch commit | `0038506b2c787044850f7ccb90923564ae89d94f` |
| Dispatch tree | `f7b291441b341fbaf90616f9e069ced1497ca727` |
| Comparison ref | `origin/main` = `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| Merge base | `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| Exact range | `origin/main..0038506b` = **245 commits**; reverse range = **0** |
| Phase 83 review snapshot *S* | `d96ba2f39aa8354d05529cef57077e4227454fd9` |
| Phase 83 verified proof-index lock *C* | `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` |
| Read-only mergeability | `git merge-tree --write-tree origin/main 0038506b` exited **0**, tree `f7b291441b341fbaf90616f9e069ced1497ca727`; no ref changed |

## Exact starting-state inventory

| Record | `origin/main` | Dispatch | Change |
| --- | ---: | ---: | ---: |
| Registered results / generated result-index rows | 797 | 846 | +49 |
| Barriers | 309 | 333 | +24 |
| Lean modules | 379 | 397 | +18 |
| Manifest declarations | 5,336 | 5,607 | +271 |
| Classical constants `BC-01`…`BC-50` | 50 | 50 | 0 |
| Arithmetic families `BF-01`…`BF-27` | 27 | 27 | 0 |
| Open problems `EOP-01`…`EOP-15` | 15 | 15 | 0 |
| Occurrence benchmarks `OB-01`…`OB-28` | 28 | 28 | 0 |
| Running-review ledger rows | — | 1,231 through `ddc29ae6` | 3 required post-snapshot additions pending |

There are zero missing main IDs, unexpected new IDs, duplicated registry IDs, or duplicated phase memberships. The registry, phase membership and generated result summary all contain the same 846 IDs. Family deltas are `CC +5`, `GF +26`, `LS +18`, and zero for `AC`, `CR`, `DS`, `MW`, `OP`, `ST`, `SY`.

| Phase | Count | Exact additions |
| --- | ---: | --- |
| 78 | 6 | `GF-588`, `GF-589`, `GF-590`, `GF-591`, `LS-21`, `LS-22` |
| 79 | 6 | `GF-592`, `GF-593`, `GF-594`, `LS-23`, `LS-24`, `CC-71` |
| 80 | 9 | `LS-25`, `LS-26`, `LS-27`, `GF-595`, `GF-596`, `GF-597`, `GF-598`, `GF-599`, `CC-72` |
| 81 | 8 | `LS-28`, `LS-29`, `GF-600`, `GF-601`, `GF-602`, `GF-603`, `GF-604`, `CC-73` |
| 82 | 9 | `LS-30`, `LS-31`, `LS-32`, `GF-605`, `GF-606`, `GF-607`, `GF-608`, `GF-609`, `CC-74` |
| 83 | 11 | `LS-33`, `LS-34`, `LS-35`, `LS-36`, `LS-37`, `LS-38`, `GF-610`, `GF-611`, `GF-612`, `GF-613`, `CC-75` |

All six chronology links to `reviews/phase78/Verification.md` through `reviews/phase83/Verification.md` exist and resolve. `docs/principal-results.md` retains its Phase 46 marker and is byte-identical to `origin/main`.

## Benchmark evidence-date audit

The last genuine evidence review recorded at dispatch is Phase 77. All four metadata dates remain `17 December 2026 (Phase 77)`, six phases behind the receipt. Comparing dispatch with `origin/main` gives **zero evidence-label changes and zero removed links**. New `registry_ids` links are not label upgrades.

| Benchmark TOML | Records | Metadata date | Label changes | New links | Other record/prose changes |
| --- | ---: | --- | ---: | ---: | --- |
| `classical-constants.toml` | 50 | 17 December 2026 (Phase 77) | 0 | 48 | 2 (`BC-01`, `BC-08`) |
| `arithmetic-families.toml` | 27 | 17 December 2026 (Phase 77) | 0 | 0 | 0 |
| `open-problems.toml` | 15 | 17 December 2026 (Phase 77) | 0 | 3 (`EOP-01`) | 1 (`EOP-01`) |
| `occurrence-benchmarks.toml` | 28 | 17 December 2026 (Phase 77) | 0 | 0 | 0 |

The coordinator should refresh a metadata date only after checking the actual statements and last genuine evidence review; no evidence label may change silently.

## Active worktree, tag and toolchain ledger

Replace every placeholder from observed coordinator/Hail state; do not infer success from this baseline.

| Item | Active value | Source / verification |
| --- | --- | --- |
| Integration research branch and worktree | **PENDING coordinator** | `git branch --show-current`; `git worktree list --porcelain` |
| Package worktrees A, A-blind, B, C1, C2, D, E, F, G, H | **PENDING coordinator** | exact path, branch, base and head per package |
| Dispatch / release tags | **PENDING coordinator** | full tag names and peeled commits; preserve earlier tags |
| Phase 84 review snapshot *S* | **PENDING** | coordinator commit and tree |
| Phase 84 proof-index lock *C* | **PENDING** | lock command, commit and tree |
| Hail host / isolated checkout | **PENDING** | private temporary checkout; never WSL |
| Lean / Lake versions | **PENDING** | `lake --version`; `lean --version` |
| Python / Node versions and pinned packages | **PENDING** | observed clean-checkout environment |
| Baseline warnings | **PENDING Phase 84 rerun** | Phase 83 carried 8 legacy portal warnings and 3 intentional Markdown hard-break whitespace reports |
| Verification / CI | **NOT RUN FOR PHASE 84** | record commands, logs, exits and receipt only after completion |

## Package claim ledger at dispatch

`0038506b` in the Source SHA column identifies the dispatch baseline, not evidence for a new theorem. “Strongest prior result” is a comparison anchor, not an endorsement of a Phase 84 claim.

| Package | Claim | Strongest prior result | Change | Quantifiers | Evidence | Source SHA | Objection | Formal declaration | Next missing step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Computable selection for the original partition construction | `LS-29`; Phase 81 extraction analysis | None accepted at dispatch | Target one radix first, then every integer radix and polynomial images; freeze the past once per stage | **Open** | `0038506b` | Conditional estimates may not survive every fixed prior history; ineffective existence is not an algorithm | **PENDING** | Supply a history-free algorithm, finite exhaustive test and correctness proof; isolate the first failed estimate |
| A-blind | Independent reconstruction/attack of A without reading its proof | Same `LS-29` anchor and Phase 81 conventions | None accepted at dispatch | Attack all histories, equality decisions, bad initial stages and arbitrary labels | **Open** | `0038506b` | A shared cut or filtration convention may conceal the same gap | Not applicable until a claim is proposed | Return the first failed implication and smallest repair before comparing with A |
| B | Concrete kernel-verified conditional-mean instance | `Phase83ShellAssembly`; `Phase82ExposureMartingale`; Phase 81 sampling bound | None accepted at dispatch | Base 3, observation scale 1, one designated label on a complete fresh block; all histories or a precise a.e. statement | **Open** | `0038506b` | `hmean`, `hW`, excluded starts and transfer to the real series are separate obligations | **PENDING — no new declaration accepted** | Instantiate one genuine linear test and discharge `hmean` without new axioms or placeholders |
| C1 | Direct arithmetic gain for the unchanged ln 2 | `GF-322`, `LS-38` | None accepted at dispatch | Exact initialized Taylor heads/complementary sums; distinguish every-prefix, asymptotic and subsequence claims | **Open** | `0038506b` | Marginal uniformity, a free phase or a finite average does not improve the original digit law | **PENDING** | Prove the carry/limit-measure identity and the missing estimate on the actual diagonal, or record no advance |
| C2 | Controlled transfer to ln 3 and a paired Machin expansion of π | C1 comparison anchors; no classical endpoint upgrade registered | None accepted at dispatch | Reprove coefficient, frequency, moving-window, error and sampling bounds for each prescribed test | **Open** | `0038506b` | A theorem about selected proper subsums does not settle a classical endpoint | **PENDING** | Test ln 3 first, then paired Machin π; include a contrasting non-copyable example |
| D | Escape the initialized ternary Stoneham two-level obstruction | `GF-611`, `GF-606`; `EOP-01` remains Open | None accepted at dispatch | Prescribed numerator, starting residue, centered carries, complete sections and caps floor(*L*ᵢ/64) | **Open** | `0038506b` | Relaxed-cap, shifted-start or free-seed survivors may invalidate the proposed exclusion | **PENDING** | Check hostile counterexamples, then prove eventual two-level exclusion or the precise weaker full-weight statement |
| E | All-thin partition under the original fixed-translation requirements | `LS-19`; `BA-320`, `BA-311`; Phase 80 entropy floor | None accepted at dispatch | Translations fixed before the partition; every class satisfies max(1, log-star *X*) at all real cutoffs; original bases divisible by 3 | **Open** | `0038506b` | Density zero and signed steering do not settle binary or all-thin behavior | **PENDING** | Test alternating binary patterns and adaptive infinite unions; prove a theorem, adversary, cost floor or exact gap |
| F | Coupled prime-pool revisit estimate, final scheduled attempt | `GF-612` missing lemma and CRT obstruction | None accepted at dispatch | Half-prefix model; 1 ≤ *h* ≤ 8; lags below *k*³; stated macroscopic lengths; coupled average Oₕ(*k*⁻³) | **Open** | `0038506b` | Isolated-pair and terminal-slot averaging face the simultaneous CRT obstruction | **PENDING** | Attempt multi-block or full-permutation averaging; otherwise preserve the reduction and pause |
| G | Corrected preprint and separately guarded release disposition | Phase 83 local-only review-seeking preprint and reader guide | No release or research claim accepted at dispatch | Unchanged headline against Theorem C; independent full-revision review; explicit author/API prerequisites | **Open** | `0038506b` | Editorial readiness, mathematical readiness, author decisions and API readiness are independent | Not applicable | Correct first-page errors/metadata, rebuild and review; report release separately without delaying research |
| H | Exact incremental results, benchmark and merge audit | Phase 83 H inventory and verified lock `c9804fad` | Baseline verified; no Phase 84 integration accepted | Recheck every accepted statement at its exact SHA and reconcile every checkpoint | **Open** for all package claims; baseline audit **PASS** | `0038506b` | New links are not evidence upgrades; a receipt cannot be linked before it exists | Not applicable | Append the 3 required ledger commits when updating the review; rerun the exact range, lock and mergeability checks at close |

## Required post-snapshot running-review additions

The dispatch ledger ends at `ddc29ae624b8822d91122ef79ae422a12b4165ea`. Of nine reachable commits absent from it, six touch only `review/` and are exempt under `review/README.md`. Append these three non-exempt commits, with actual reviewed categories/contributions and ordinals 1232–1234, when Phase 84 updates the running review:

| Ordinal | Commit | Changed paths | Subject |
| ---: | --- | ---: | --- |
| 1232 | `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` | 5 | Phase 83 Wave 4: refresh proof-index lock at Phase 83 snapshot d96ba2f3 |
| 1233 | `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` | 1 | Phase 83: add Hail verification receipt |
| 1234 | `0038506b2c787044850f7ccb90923564ae89d94f` | 8 | Plan Phase 84 computability, direct logarithm tests and guarded preprint release |

## Checkpoint reconciliation rules

1. Reconcile this ledger with actual note revisions at every wave; preserve correction history and remove obsolete proposals only from the headline summary.
2. Pin accepted claims to exact source SHAs, quantifiers, evidence labels, declarations and objections. Do not turn a finite certificate, conditional statement or cross-model review into a stronger label.
3. Rebuild generated outputs from their TOML sources; never hand-edit `docs/results.md`, `docs/chronology.md` or the Phase 46 snapshot.
4. Record actual review, receipt, lock and verification commits only after they exist. Reconfirm the final range and read-only mergeability in the closeout receipt.
