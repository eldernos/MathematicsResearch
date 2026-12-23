# Phase 79 · Arithmetic dependence and information persistence verification receipt

20 December 2026 UTC. Hail Linux (`Linux Hail 7.0.0-43-generic x86_64`), Python 3.14.4, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Lake 5.0.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Node v24.22.1, TeX Live 2026 (`pdfTeX 3.141592653-2.6-1.40.29`).

| Revision | Git commit | Git tree |
|---|---|---|
| Published `main` (untouched) | `7823139193cb44a1836ba78dd343b43c3e3334b5` | `27855d0b2796e97a54e2f8633c52cca2116d53e7` |
| Published Phase 78 receipt (untouched) | `dbdae4f4422ea2e60f9607dedef20b5b2356a18d` | `f1c4836d9c26579de4544d3117832f897d019523` |
| Phase 79 dispatch base | `465e90843362190854bb282c257bd6ea241ce7fe` | `b8ae2ea16782e04a538ca97e42c375d6d9d8c7dd` |
| Indexed source snapshot S | `64d317cf98794dee3607b72d3dda45b22d81cc55` | `094adee9085e5c6722db9777b6bf90c2f7a0ab9a` |
| Verified content C | `cfb4c86b52ef8ead9cd91e5c1ef1dab18c1ca245` | `d5c80c47848dd4e21b5bed9d618d85f8314551b5` |

From the Phase 79 dispatch base (`465e9084`, descending directly from Phase 78 receipt `dbdae4f4`) to S (`64d317cf`) there are 25 commits changing 78 files (+8,201/−89). C (`cfb4c86b`) adds one commit to S changing only the five proof-index lock files (`docs/engine/proof/README.md`, `docs/engine/proof/rules.json`, `docs/engine/proof/sources.json`, `scripts/arithmetic_engine/proof_index.py`, `scripts/test_proof_index.py`, +18/−18). The present commit adds only this receipt. Every gate below ran on Hail in a clean full-history clone (`~/phase79-verify-C`) with all 21 tags and the pinned Mathlib packages; `git status --porcelain` was empty before and after every gate.

## Commands and outcomes at C

* `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` — **exit 0**, passed all **439** executed checks after eliminating **398** duplicates (fallback: no; worker limit: 6; failures: 0). Breakdown: 385 Lean module replays (`NormalityChecker` and 384 module/unit replays), `lean:build`, `lean:audit`, `lean:theorem-index`, `lean:source-coverage`, `lean:localized-joint`, 40 manuscript checks (9 `lean-paper`, 30 `papers:python`, `papers:release`), 8 documentation checks (`docs:barriers`, `docs:bib`, `docs:citation`, `docs:glossary-doc`, `docs:inventory`, `docs:portal`, `docs:site`, `docs:tools-doc`), and `python:unittest`. Log: `~/phase79-verify-C.log` (1,360 lines), SHA-256 `eadbb4cd54c96b591dd7d29d947e8df871eff5420d43a1b3946bc7e2faca5750`.
* **Skipped checks:** `verify.sh --tier full --no-cache` excluded the **501** optional historical phase verifiers (which require `--include-verifiers`); no required check was skipped.
* `python3 -B -m unittest discover -s scripts -p "test_*.py"` — **exit 0**, **1,005** tests ran in 653.841s (`OK`). Log: `~/phase79-unittest-C.log` (282 lines), SHA-256 `69a493bb3fe21493a9b24cf520d8d201f7c74e117004931fd633135de06aad5c`.
* `lake env lean Audit.lean` — **exit 0**, audited all 35 Phase 73–79 modules (`Checked 24 declarations in NormalityChecker.Phase79GridRuns`, `Checked 28 declarations in NormalityChecker.Phase79LambertTransfer`, `Checked 48 declarations in NormalityChecker.Phase79TailsTransfer`) and reported `Phases 73–79: 2608 declarations including generated names`. No axiom other than `propext`, `Classical.choice` and `Quot.sound` appears in the audit output.
* `python3 scripts/refresh_proof_sources.py check . --snapshot 64d317cf98794dee3607b72d3dda45b22d81cc55 --baseline 64d317cf98794dee3607b72d3dda45b22d81cc55 --only-lock-diff` — **exit 0**, `"state": "verified"` (17 pinned sources, 809 results, 314 barriers, 5,399 declarations, 1,352 notes, 50 constants, 27 families, 28 occurrences, 15 problems; only the five proof-index lock files changed between S and C).
* `python3 scripts/lean_units.py check` — **exit 0** (`384 modules in 7 acyclic units; lakefile.toml, the entry modules and the unit audits are current, and the unit audits divide Audit.lean exactly`).
* `python3 scripts/portal.py check --strict` — **exit 0** (`809 registered results, 579 Markdown files, links, anchors, identifiers, topics and figures`), with 8 inherited warnings (see Retained warnings).
* `python3 scripts/site.py build --strict --out /tmp/p79-site-C && python3 scripts/site_acceptance.py /tmp/p79-site-C` — **exit 0**, wrote 2,324 files; all seven acceptance checks (`coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) reported `ok`.
* `python3 review/build.py --check` — **exit 0** (`review is current`) at snapshot S (`64d317cf`).
* `python3 scripts/check_external_inputs.py --online` — **exit 0** during closeout (38 registered external sources, 21 not yet published; no arXiv status changed since 17 December 2026; Package D independently re-verified Ringer `2612.01141v1` on 20 December 2026 as sole unrefereed version).

## Phase 79 package replays and cross-provider reviews

All five Phase 79 Python checkers replayed on Hail under Python 3.14.4 in both plain (`-I -B`) and optimized (`-I -B -O`) modes, matching their committed `expected_output.txt` files byte-for-byte:

* **Package A** ([Pell README](../../notes/phase79/Pell/README.md), `GF-592`, `BA-312`): `notes/phase79/Pell/check.py` exited 0 in both modes, SHA-256 `882c457097336abdc45cb0c9f11bd98035b1c8f4baffc75b2c6802edc18cdd1c`. Review: [A-review.md](A-review.md).
* **Package B** ([Selection README](../../notes/phase79/Selection/README.md), [Phase79GridRuns.lean](../../NormalityChecker/Phase79GridRuns.lean), `LS-23`, `LS-24`, `BA-313`): `notes/phase79/Selection/checker.py` (3,575 checks) exited 0 in both modes, SHA-256 `50ed4710b942f18f9173d8b3782eb02f1ee3c7fd1db17e7b5b497d50cf680e2b`. Audits: [B2-independent.md](B2-independent.md), [B-review.md](B-review.md), [B-lean-review.md](B-lean-review.md), [B-recheck-1.md](B-recheck-1.md).
* **Package C** ([Tails README](../../notes/phase79/Tails/README.md), [Phase79TailsTransfer.lean](../../NormalityChecker/Phase79TailsTransfer.lean), `GF-593`): `notes/phase79/Tails/check_tails_transfer.py` exited 0 in both modes, SHA-256 `2c657727afbf8b08f3929bbb6c476ba0847b9701c7b9c5a42ff16b4a348d60ea`. Reviews: [C-review.md](C-review.md), [C-lean-review.md](C-lean-review.md), [C-recheck-1.md](C-recheck-1.md).
* **Package D** ([Lambert README](../../notes/phase79/Lambert/README.md), [Phase79LambertTransfer.lean](../../NormalityChecker/Phase79LambertTransfer.lean), `CC-71`, `BA-314`): `notes/phase79/Lambert/check.py` exited 0 in both modes, SHA-256 `44b3b3237436fdcf5e7e62e1430b8ee67fb2064a3df58442072926327c751eae`. Review: [D-review.md](D-review.md).
* **Package E** ([Bases README](../../notes/phase79/Bases/README.md), `GF-594`, `BA-314`): `notes/phase79/Bases/check_bases.py` exited 0 in both modes, SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790`. Reviews: [E-review.md](E-review.md), [E-recheck-1.md](E-recheck-1.md).

## Registry, barriers, Lean modules and benchmarks (cross-checked)

* **Registry (`809` total, +6):**
  * `GF-592` (`docs/registry/GF.toml`, Package A): shifted-Pell adjacent-row gaps, nine-trit finite digit-2 form, and `1/(12q)` grid rigidity (`Paper proof` + `Finite certificate`).
  * `LS-23` (`docs/registry/LS.toml`, Package B): Q79 refutation via universal admissible image (B1) and terminating rapid-decay construction (B2), with `Ω(log log X)` selection cost (`Lean-supported paper proof` + `Finite certificate`).
  * `LS-24` (`docs/registry/LS.toml`, Package B): uniform normality under sparse ternary perturbations (B3) and `M(X) = o(X)` digit-mass criterion (B3′) (`Lean-supported paper proof` + `Finite certificate`).
  * `GF-593` (`docs/registry/GF.toml`, Package C): symmetric conditional transfer between reciprocal-prime sum `P_b` and discarded tails `R_b`, plus shortened binary `(P_2, R_{2,α})` (`Lean-supported paper proof`, `Conditional` standalone, + `Finite certificate`).
  * `CC-71` (`docs/registry/CC.toml`, Package D): explicit cellwise aligned-to-overlapping binary word transfer interface for Lambert series (`Kernel-verified` implication; `Paper proof` + `External input` for arithmetic application).
  * `GF-594` (`docs/registry/GF.toml`, Package E): greedy `β`-expansion zero-run window, sharp reflection height factor `K(d, A)`, quadratic-unit local finiteness, rational-translate cost 2, and non-integer failure of `GF-589` (`Paper proof` + `Finite certificate`; Koksma translation labeled classical reformulation).
* **Barriers (`314` total, +3):** `BA-312` (Package A: Pell grid rigidity and update-only controls supply no signed upper bound), `BA-313` (Package B: pre-committed compact zero-box-dimension backgrounds refute uniform `log*` selection and force `Ω(log log X)` cost), `BA-314` (Packages D & E: qualitative Lambert convergence gives no computable sampling onset; integer-base multiplier separation fails at irrational bases).
* **Lean 4 (`384` modules, `5,399` indexed declarations, +34):** `NormalityChecker/Phase79GridRuns.lean` (16 public theorems), `NormalityChecker/Phase79LambertTransfer.lean` (6 public theorems + 3 definitions), and `NormalityChecker/Phase79TailsTransfer.lean` (12 public theorems + 5 definitions), all in `NormalityGeneral`.
* **Benchmarks:** The 50-constant roster (`BC-01`–`BC-50`), 27 arithmetic families, 28 occurrence targets and 15 problem records keep their fixed membership and order. Only `BC-01.registry_ids` (`√2`) was updated (adding `GF-592`); **no benchmark status changed**. Errata for the Phase 78 receipt's ID mapping (`GF-588`–`GF-591`, `BC-01` = `√2`, `BC-09` = `ln 2`, `BC-16` = `e`) are recorded in [notes/phase79/Results.md](../../notes/phase79/Results.md#errata-to-the-phase-78-verification-receipt) while preserving the historical Phase 78 receipt unchanged.

## Retained warnings and hygiene

* `git diff --check 465e9084..HEAD` and `git diff --check 78231391..HEAD` report **0** findings.
* `portal.py check --strict` retains the **8** inherited warnings from earlier phases: seven `lean+paper` entries (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559`) without `inputs`, and the `GF-526` audit pointer (`NormalityChecker.Phase60Bridges.companion_floor_carry`).

## Decisions, unresolved claims and scope

* **Recurrence stop rule (Package A):** **Paused at Phase 79 close.** Neither Phase 78 nor Phase 79 produced an unconditional arbitrarily late success for a genuine Pell, logarithm (`BC-09`), or Padé (`BC-16`) sign/coordinate. Reopening requires new arithmetic input coupling `u = 3^{j-3} p mod q` jointly to `q' = p + q`. This pause affects Package A only.
* **Q79 and thin partitions (Package B):** Unrestricted Q79 and its rapid-decay subcase are refuted (`LS-23`), while `M(X) = o(X)` yields a positive uniform theorem (`LS-24`). Existence of any selector serving `C_γ`, optimal selection cost for `{0}`, Q79 for the `LS-22` residual image `Ψ`, and the all-thin partition target remain `Open`.
* **Discarded prime tails (Package C):** Neither normality premise (`P_b`, `R_b`, or `R_{2,α}`) is discharged; full-length binary uncovered density (`α = 1`), prime permutations, and composite non-cancellation for `ln 2` (`BC-09`) remain `Open`.
* **Lambert external dependency (Package D):** `BC-37`, `BC-38`, `BC-39`, `EOP-06`, `CC-51`–`CC-69` continue to depend on Stefan Ringer's unrefereed preprint (`2612.01141v1`, Corollary 3.13 / Lemma 3.7 / Theorem 3.6). `CC-71` isolates the cellwise aligned-to-overlapping step in Lean without discharging the arithmetic limit; the formal `1/1000` joint TV budget on modulus `3^{99}` requires `M ≥ 0.999·3^{99} ≈ 1.7·10^{47}`.
* **Evidence discipline:** Finite Python checks verify finite instances only and do not establish asymptotic claims. Lean theorems verify their exact formal hypotheses and conclusions only. **Cross-model review is not independent human peer review.** These results apply to the revisions listed above; hosted workflows triggered by pushing this branch are subsequent evidence.
