# Phase 78 · Recurrence, thin partitions and prime placement verification receipt

20 December 2026 UTC. Hail Linux (`Linux Hail 7.0.0-43-generic x86_64`), Python 3.14.4, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Lake 5.0.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Node v24.22.1, TeX Live 2026 (`pdfTeX 3.141592653-2.6-1.40.29`).

| Revision | Git commit | Git tree |
|---|---|---|
| Published `main` | `7823139193cb44a1836ba78dd343b43c3e3334b5` | `27855d0b2796e97a54e2f8633c52cca2116d53e7` |
| Phase 78 dispatch base | `498a81b98052169757379039b8c4cbbb1c572985` | `fb57c6e372a263d0eba0d1f20bc1ebecb4afa7f4` |
| Indexed source snapshot S | `87bae676a022fd9fd457ae646ed7084337e08861` | `b7a7d23047fa1bae47ec567998007c761b1ae843` |
| Verified content C | `56abb28f5eac862a49a4b9871cafaf3f30a5ae93` | `9389fc3d7718ebf9d32a04fc8b6e0d65b7c7a129` |

From `main` to the Phase 78 dispatch base there are 2 planning commits (`71c73534`, `498a81b9`). From the dispatch base to S there are 27 commits, changing 71 files (+6,429/−99). An earlier lock candidate (`6c2ce70b`, pinned to `92b7100b`) ran `verify.sh --tier full --no-cache` on Hail and flagged three metadata/validator mismatches (`docs/atlas/barriers.toml` `record_count` and `BARRIERS_SCHEMA.md` `status_as_of`, the Phase 38 inventory manifest/graph count `797 -> 803` and `BA-310`/`BA-311`, and the 30-vs-32 module Phase 73–78 audit check in `scripts/verification/runner.py`). Those three mismatches were fixed (`169f064e`), the running review was rebuilt and committed as S (`87bae676`), and C (`56abb28f`) adds one commit to S modifying only the four proof-index lock files (`docs/engine/proof/README.md`, `docs/engine/proof/rules.json`, `docs/engine/proof/sources.json`, `scripts/arithmetic_engine/proof_index.py`, +7/−7). The present commit adds only this receipt. Every gate below ran on Hail in a clean full-history clone (`~/phase78-verify-C2`) with all 21 tags and the pinned Mathlib packages; `git status --porcelain` was empty before and after every gate.

## Commands and outcomes at C

* `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` — **exit 0**, passed all **436** executed checks after eliminating **395** duplicates (fallback: no; worker limit: 6). Breakdown: 382 Lean module replays (`NormalityChecker` and 381 module/unit replays), `lean:build`, `lean:audit`, `lean:theorem-index`, `lean:source-coverage`, `lean:localized-joint`, 40 manuscript checks (9 `lean-paper`, 30 `papers:python`, `papers:release`), 8 documentation checks (`docs:barriers`, `docs:bib`, `docs:citation`, `docs:glossary-doc`, `docs:inventory`, `docs:portal`, `docs:site`, `docs:tools-doc`), and `python:unittest` (646.513s). Log: `~/phase78-verify-C2.log` (1,351 lines), SHA-256 `4b6c6a3204071ea690696c09b5701aefa1b5886af15aba5e05bc32a3fbfa2a5f`.
* **Skipped checks:** `verify.sh --tier full --no-cache` excluded the **501** optional historical phase verifiers (which require `--include-verifiers`); no required check was skipped.
* `python3 -B -m unittest discover -s scripts -p "test_*.py"` — **exit 0**, **1,005** tests ran in 659.244s (`OK`). Log: `~/phase78-unittest-C2.log` (282 lines), SHA-256 `013890c5b7ab1e29bc3e60ca70db1c7acc6620cdca9f822ddd5e5e22da493438`.
* `python3 scripts/refresh_proof_sources.py check . --snapshot 87bae676a022fd9fd457ae646ed7084337e08861 --baseline 87bae676a022fd9fd457ae646ed7084337e08861 --only-lock-diff` — **exit 0**, `"state": "verified"` (17 pinned sources, 803 results, 311 barriers, 5,365 declarations, 1,346 notes, 50 constants, 27 families, 28 occurrences, 15 problems; only the four proof-index lock files changed between S and C).
* `python3 scripts/lean_units.py check` — **exit 0** (`381 modules in 7 acyclic units; lakefile.toml, the entry modules and the unit audits are current, and the unit audits divide Audit.lean exactly`).
* `lake env lean Audit.lean` — **exit 0**, audited all 32 Phase 73–78 modules (including `NormalityChecker.Phase78Multipliers` and `NormalityChecker.Phase78PrimeBlocks`) and reported `Phases 73–78: 2508 declarations including generated names`. No axiom other than `propext`, `Classical.choice` and `Quot.sound` appears in the audit output.
* `python3 scripts/portal.py check --strict` — **exit 0** (`803 registered results, 577 Markdown files, links, anchors, identifiers, topics and figures`), with 8 inherited warnings (see Retained warnings).
* `python3 scripts/site.py build --strict --out /tmp/p78-site-C2 && python3 scripts/site_acceptance.py /tmp/p78-site-C2` — **exit 0**, wrote 2,309 files; all seven acceptance checks (`coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`) reported `ok`.
* `python3 review/build.py --check` — **exit 0** (`review is current`) at snapshot S (`87bae676`); at C (`56abb28f`) reports only the single expected lock commit `56abb28f5eac862a49a4b9871cafaf3f30a5ae93` added after S.
* `python3 scripts/check_external_inputs.py --online` — ran during closeout (38 registered external sources, 21 not yet published; no arXiv preprint status changed since 17 December 2026). Added published source `gpy-2011` (`docs/data/external-inputs.toml`).

## Phase 78 package replays and cross-provider reviews

All four Phase 78 Python checkers replayed on Hail under Python 3.14.4 in both plain (`-I -B`) and optimized (`-I -B -O`) modes:

* **Package A** ([Pell README](../../notes/phase78/Pell/README.md)): `python3 -I -B check.py` and `python3 -I -B -O check.py` exited 0 and matched `notes/phase78/Pell/expected.txt` byte-for-byte. Review: [A-review.md](A-review.md).
* **Package B** ([Partitions README](../../notes/phase78/Partitions/README.md)): `python3 -I -B checker.py` and `python3 -I -B -O checker.py` exited 0 and matched `notes/phase78/Partitions/expected_output.txt` byte-for-byte. Reviews: [B-review.md](B-review.md), [B-recheck-1.md](B-recheck-1.md).
* **Package C** ([Multipliers README](../../notes/phase78/Multipliers/README.md), [Phase78Multipliers.lean](../../NormalityChecker/Phase78Multipliers.lean)): `python3 -I -B check.py` and `python3 -I -B -O check.py` exited 0 with identical stdout (SHA-256 `e267589b5fc4c1f12a5b405da144a58b1288a19847eea2693fbcb17c5a3c2a8b`). Reviews: [C-review.md](C-review.md), [C-lean-review.md](C-lean-review.md).
* **Package D** ([Primes README](../../notes/phase78/Primes/README.md), [Phase78PrimeBlocks.lean](../../NormalityChecker/Phase78PrimeBlocks.lean)): `python3 -I -B check_prime_blocks.py` and `python3 -I -B -O check_prime_blocks.py` exited 0 and matched `notes/phase78/Primes/expected_output.txt` byte-for-byte. Reviews: [D-review.md](D-review.md), [D-recheck-1.md](D-recheck-1.md), [D-lean-review.md](D-lean-review.md).

## Registry, barriers, Lean modules and benchmarks

* **Registry (`803` total, +6):** `GF-588` (exceptional multipliers avoiding forbidden words, `Lean-supported paper proof`), `GF-589` (reciprocal-prime concatenation normality and exponential-cap converse, `Lean-supported paper proof`), `GF-590` (shifted reciprocal-prime sum carry isolation and full nonnormality for every base `b >= 3`, `Lean-supported paper proof`), `GF-591` (joint Pell countermodel, common-tape two-offset incompatibility and limiting-mean criterion, `Paper proof`), `LS-21` (binary steering obstruction in base `3^k` and refutation of LS-16/LS-19 single-repair partitions at `x = 0` in base 729, `Paper proof`), `LS-22` (grouped growing-gap thin repair with compact upper-box-dimension-zero binary residual image, `Paper proof`).
* **Barriers (`311` total, +2):** `BA-310` (simultaneous Pell grid countermodel / common-tape obstruction), `BA-311` (random-weight zero-density barrier and two-radius Phase 76 charging disparity for thin logarithm partitions).
* **Lean 4 (`381` modules, `5,365` indexed declarations, +29):** `NormalityChecker/Phase78Multipliers.lean` (21 public theorems + 3 definitions) and `NormalityChecker/Phase78PrimeBlocks.lean` (8 public theorems), both in `NormalityGeneral`.
* **Benchmarks:** The 50-constant roster (`BC-01`–`BC-50`), 27 arithmetic families, 28 occurrence targets and 15 problem records keep their fixed membership and order. Only `BC-01.registry_ids` was updated (adding `GF-588`); **no benchmark status changed**.

## Retained warnings and hygiene

* `git diff --check main...HEAD` and `git diff --check origin/main...HEAD` report **0** findings.
* `portal.py check --strict` retains the **8** inherited warnings from earlier phases: seven `lean+paper` entries (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559`) without `inputs`, and the `GF-526` audit pointer (`NormalityChecker.Phase60Bridges.companion_floor_carry`).

## Unresolved claims and scope

* **Recurrence stop rule (Package A):** Phase 78 produced no unconditional late success on ternary recurrence of `log 2` (`BC-08`), `sqrt(2)` (`BC-02`), or `e` (`BC-04`). Under the two-phase roadmap rule, the formal continue-or-retire decision is due after Phase 79.
* **Thin logarithm partitions (Package B):** The target of making every nonempty proper binary union `x + U(E_S)` normal in every admissible base remains `Open`; `Q79` (fixed compact upper-box-dimension-zero backgrounds at `log*` cost, concrete subcase `g(k) = 2k`) is handed off to Phase 79.
* **Reciprocal-prime placements (Package D):** Simple ternary normality of `T_3` and simple/full binary normality of `T_2` remain `Open`. The discarded-tail remainder `R_b = P_b - T_b` is isolated for Phase 79; nothing in Package D settles normality of the full prime reciprocal subseries `P_b`, `ln 2`, or transcendence of the Copeland–Erdős constant.
* **External dependency:** `CC-69` and the provisional Lambert statuses (`BC-37`, `BC-38`, `BC-39`, `EOP-06`) continue to depend on Stefan Ringer's unrefereed preprint (`2612.01141v1`); isolating Ringer Theorem 3.6 is scheduled for Phase 79.
* **Evidence discipline:** Finite Python checks verify finite instances and bounds only and do not verify asymptotic conclusions. Lean statements verify their exact formal hypotheses and conclusions only. **Cross-model review is not independent human peer review.** These results apply to the revisions listed above; hosted workflows triggered by pushing this branch are subsequent evidence.
