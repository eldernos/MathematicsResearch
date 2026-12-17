# Phase 77 · Consolidation verification receipt

16–17 December 2026 UTC. Hail Linux, Python 3.14.4 and 3.11.18, Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Node 26.15.0.

| Revision | Git commit | Git tree |
|---|---|---|
| Published `main` | `0d3d79ae960faf15d0d405b69c10f8a70c760d14` | `037b3961c10cd9b04cc60e4d8c36492d4afac469` |
| Phase 72 receipt | `f3c918df551a53ad221ca4aa9fee6b76b19eb032` | `40bd6b4ff8c59d6db43c918098c188c993dde937` |
| Indexed source snapshot S | `be81c54757a547a7c55ec2361d5673be800a8f87` | `5677e8abd9d59dd8171cd6668ffbcec526259083` |
| Verified content C | `8786b5dc233e0d8f48bf4b361754045d15cc2be3` | `a1caedc4658db84b394b8f8b331c48db521a1ccb` |

From `main` to the Phase 72 receipt there are 39 inherited commits, changing 622 files (+148,550/−232). From the receipt to S there are 20 commits, changing 197 files (+32,405/−267). C adds one commit to S, which changes only the four proof-index lock files. The present commit adds only this receipt. Every gate ran in an isolated full-history checkout with all 19 tags and the pinned packages. The checkout was clean after every gate.

## Results at C

* `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache --include-verifiers` passed all 935 executed checks after eliminating 393 duplicates. These were 380 Lean module replays, the library build, axiom audit, theorem index, source coverage and localized-joint checks, 40 manuscript checks, 8 documentation checks, the unit-test discovery and **all 501 optional historical verifiers**. The run took 2,566 seconds. SHA-256 of the log is `6a46e8b9da81419aea3aeb7ce7bc4aa6fe96a3eb446aaee2de6444ccbc81e72d`.
* `NormalityChecker.lean` imports the 30 new Phase 73–77 modules, and `Audit.lean` checks every declaration in each one. A separate `lake env lean Audit.lean` reported 2,302 declarations in those modules. No axiom other than `propext`, `Classical.choice` and `Quot.sound` appears in the audit output. The audit also instantiates the list, union and computable-pattern theorems and equates the independent log-star and Taylor definitions.
* The registry has 797 results (715 on `main` and 777 at the Phase 72 receipt), with 309 barriers, 5,336 indexed declarations and 1,320 notes. There are 20 new results (CC-69, CC-70, GF-580 to GF-587 and LS-11 to LS-20) and one new barrier. The 50 constants, 27 families, 28 occurrence targets and 15 problem records keep their membership and order.
* The only benchmark changes after the Phase 72 receipt are `BC-47.registry_ids` (GF-564) and `BC-48.external_sources` (the first-order discrepancy preprint, with author and year). No status changed. The changes inherited from `main` to the receipt, including BC-37, BC-38, BC-39, BC-43 and EOP-06, were already recorded in [Phase 72](../phase72/Verification.md).
* `scripts/refresh_proof_sources.py check . --snapshot S --baseline S --only-lock-diff` verified 17 pinned sources, the notes and linked-evidence digests, the counts and the public rulebook. Under Python 3.11.18 and 3.14.4, plain and `-O`, the 164 proof-index tests passed. In a disposable clone without user configuration, the command-line replay ran 51 tasks serially, then with three workers, and then interrupted and resumed. It accepted 47 and rejected the four held-out tasks. It also rejected a private dataset, a changed rulebook, a source-pin mismatch, an unlisted note, a changed linked file and a rehashed witness.
* `portal.py check --strict`, `occurrence_benchmarks.py check`, `phase29_constraint_synthesis.py`, `phase38_validate_inventory.py`, `phase38_classical_scan_sonnet.py` and `test_classical_snapshot.py` passed. The scripts were run plain and with `-O` where applicable, with identical output. The classical scan passed 184 of 184 checks. Figures, portal and site documents regenerated without changes. The [prime first-order certificates](../../notes/phase76/prime-first-order/README.md) matched their `SHA256SUMS`.
* The Pages test suites passed, including the Node-dependent tests. `site.py build --strict` produced a site below the 100 MiB limit. `papers/check_release.py --require-reviews` passed `--verify-history` and `--verify-pins` for 15 manuscripts. `papers/` and `.github/` are identical to integration commit `ecbf4bd6`, where `papers/build.sh` gave identical PDF hashes in two clean builds.

## Historical verifiers and external compositions

Earlier optional runs found 23 failures. Three stale checks still asserted pre-Phase 38 or pre-Phase 46 inventories. They now check the original snapshots and the exact later transitions explicitly. Altered rows and reverted fields are still rejected. The other 20 programs needed command-line inputs, which are now supplied with bounded replays. The external π, logarithm and *abc* compositions were rebuilt with their own pinned toolchains and replayed with `leanchecker`. They are external formal inputs. They are not part of the repository's kernel checks.

## Retained warnings

* `git diff --check origin/main...HEAD` reports 48 findings in 13 files, all inherited from Phases 62–65. Five are final blank lines in hash-pinned Lean and checker sources. Fourteen are in review subjects pinned by hash, six are in a verbatim captured build log and 23 are Markdown hard breaks in phase receipts. They are kept byte for byte. `git diff --check f3c918d...HEAD` reports no findings.
* The strict portal check retains eight inherited warnings: seven `lean+paper` entries without `inputs`, and the GF-526 audit pointer.

## Scope

CC-69 depends on Stefan Ringer's external transfer theorem ([v1](https://hexagonmath.org/pdf/2612.01141v1)), which is not verified here. Finite computations are finite measurements. None of these results proves recurrence of a specified ternary digit of log 2, √2 or *e*. Cross-model review is not independent human peer review. These results apply to the revisions listed above. Hosted workflows triggered by this receipt are subsequent evidence.

## Provisional-status revision

17 December 2026 UTC. Same host and toolchains.

| Revision | Git commit | Git tree |
|---|---|---|
| Indexed source snapshot S₂ | `f3de0637e461c7c514d6131e80ac80c96b9224f4` | `d1292384ea307ddd9693db7611afa8d6034bbc34` |
| Verified content C₂ | `64a2198a3c8159b8c828a992af8334201060e194` | `40197679577d945894ac35656c8e1deb53c1aea8` |

S₂ follows the receipt above and changes five files. BC-37, BC-38, BC-39 and EOP-06 keep their inherited statuses, but now state that Ringer (2026) is an unrefereed preprint, so the statuses that rest on it are provisional. The same caveat appears in the README survey row and the generated [benchmark progress page](../../docs/benchmarks/progress.md). C₂ refreshes only the four proof-index lock files at S₂. Two indexed sources changed digest, the two benchmark files. The counts are unchanged.

At C₂ the same checks passed as at C. The full gate passed 935 of 935 checks, including all 501 optional historical verifiers, and ran in 2,455 seconds. SHA-256 of the log is `8f41548f8b95f786d4ce321d4cafcedcf4e82314475808d5215332675eaa0ea4`. The proof-index lock, the 164 proof-index tests on Python 3.11.18 and 3.14.4, the fresh-clone replay (51 tasks, 47 accepted) and all rejection controls passed. The strict portal check, the benchmark and inventory scripts and the manuscript release checks passed. The Pages tests passed, and regeneration produced no changes. The benchmark field changes after the Phase 72 receipt are the two listed above plus `notes` for BC-37, BC-38 and BC-39 and `status_basis` for EOP-06. No status changed. The commit that adds this section changes only this receipt.
