# Phase 84 · H · Independent cross-provider review of the integration baseline

*Wave 2 independent report, written by Cursor Grok 4.7 as an AI reviewer with fast mode off. Reviewed commit `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`, tree `a3dde845a66f7aa6c224757d60237b427c074927`, both checked with `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` on a clean worktree before any edit. Exclusive write scope: this file only. **Cross-model review is not independent human peer review.** Finite checks certify repository metadata snapshots only. They are not asymptotic evidence and they do not prove any normality statement. No benchmark status changes. Nothing in Package H or this review proves normality or nonnormality of any classical benchmark constant.*

[Dispatch §H](../../docs/phase84-dispatch.md#h--incremental-results-and-merge-readiness) · [Package H](../../notes/phase84/Integration/README.md) · [Live Results ledger](../../notes/phase84/Results.md) · [Phase 83 receipt](../phase83/Verification.md)

## 0. Verdict

**Overall verdict: ACCEPT.** The dispatch baseline `0038506b2c787044850f7ccb90923564ae89d94f` against `origin/main` `7823139193cb44a1836ba78dd343b43c3e3334b5` reconstructs independently: **846 = 797 + 49** registered results, zero missing or duplicated IDs, the stated per-phase and per-family counts, **333** barriers, **397** Lean modules, **5,607** manifest declarations, and the fixed rosters **50 / 27 / 15 / 28**. All four benchmark metadata dates remain `17 December 2026 (Phase 77)`, with **0** evidence-label changes and **48** classical plus **3** open-problem `registry_ids` additions. The running-review ledger still omits exactly the three non-exempt commits `c9804fad`, `6d1d85f0` and `0038506b`. Read-only `merge-tree` of `origin/main` with the dispatch commit is clean, and `origin/main..0038506b` contains **245** commits. `notes/phase84/Results.md` records the Wave 1 checkpoint with every unreviewed research claim still **Open**.

The audit script does **not** hardcode `HEAD`. It pins the dispatch commit and `origin/main`, offers `--repo` and no `--rev`, and still reproduced `expected_output.txt` after `HEAD` had advanced eleven commits past `0038506b`. That missing `--rev` is a Wave 4 reuse limitation, not a false baseline figure. No Package H repair is required before the coordinator uses this inventory.

| ID | Severity | Locator | Finding |
| --- | --- | --- | --- |
| H-R1 | Note | `notes/phase84/Integration/baseline_audit.py` | The checker hardcodes dispatch `0038506b` and `origin/main` `78231391`. It does not read `HEAD` as the audit revision, and it has no `--rev`. Replay at the advanced Wave 1 `HEAD` still passed. Wave 4 cannot reuse the script unchanged for a later candidate or a moved `origin/main`. |
| H-R2 | Note | `notes/phase84/Results.md` §1 | The pinned-tag cell writes `research-checkpoint-7`…`18`. Tags `research-checkpoint-12`, `-16` and `-17` are absent. Tags 7–11, 13–15 and 18 exist. This is coordinator wording, not a Package H count error. |
| H-R3 | Note | local replay environment | Windows PowerShell `>` rewrote the checker stdout as UTF-16 with CR bytes. Binary capture of the same commands matched `expected_output.txt`. The package replay recipe is POSIX-safe; a Windows recheck must capture bytes, not `>`. |

No blocking finding. No evidence-label upgrade. No unreviewed Wave 1 theorem was promoted out of **Open**.

---

## 1. Reviewed identity and method

Before any edit:

| Item | Observed value |
| --- | --- |
| Reviewed `HEAD` | `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` |
| Reviewed tree | `a3dde845a66f7aa6c224757d60237b427c074927` |
| Dispatch commit / tree | `0038506b2c787044850f7ccb90923564ae89d94f` / `f7b291441b341fbaf90616f9e069ced1497ca727` |
| `origin/main` | `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| Merge base of `origin/main` and dispatch | `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| `origin/main..0038506b` | 245 commits |
| `0038506b..origin/main` | 0 commits |
| `0038506b..HEAD` | 11 commits; dispatch is an ancestor of the reviewed `HEAD` |
| Worktree | clean; current branch `t3/phase84-package-h-review` |

The independent recount read Git objects at `origin/main`, `0038506b` and the reviewed `HEAD`. It did not trust Package H's printed totals. Registry files, `docs/data/phases.toml`, `docs/results.md`, `docs/atlas/barriers.toml`, `docs/data/lean-units.toml`, `docs/data/declarations.json`, the four benchmark TOML files, `docs/chronology.md`, `docs/principal-results.md`, `review/commits.tsv` and `reviews/phase83/Verification.md` were loaded from those commits. Registry, barrier, module, declaration and benchmark files are byte-identical from dispatch to the reviewed `HEAD`. Phase 84 has registered nothing yet: `docs/data/phases.toml` still ends at Phase 83.

Package H commit `0d0840ba40a64612866fd8415d5719dc8da3b8f4` added only the six files under `notes/phase84/Integration/`. Those files are unchanged at the reviewed `HEAD`. The stored Integration blobs are LF-only. `baseline_audit.py` SHA-256 is `48358889afb1d1935e97d63fab2befcb48627c57a48e3b98d1807d89678c9028`. `expected_output.txt` SHA-256 is `de1ef69c49f99047862a6b78f0f1b6bd61be7456f52cc9d2dda9fa61fe6a0dc2`.

This review replayed the checker locally on Windows with Python 3.13.13. It did not re-run the Hail Git-bundle clone recorded in the Package H README.

---

## 2. Independent reconstruction of the dispatch inventory

### 2.1 Results, phase membership and families

| Measure | `origin/main` | Dispatch `0038506b` | Reviewed `HEAD` |
| --- | ---: | ---: | ---: |
| Registered results | 797 | 846 | 846 |
| Unique registry IDs | 797 | 846 | 846 |
| Missing main IDs | — | 0 | 0 |
| New IDs versus main | — | 49 | 49 |
| Phase-membership entries / unique | — | 846 / 846 | unchanged |
| Generated result-index rows / unique | — | 846 / 846 | unchanged |

The 49 new IDs are exactly the Phase 78–83 membership lists, and those lists equal the registry complement of `origin/main`. Pre-Phase-78 phase membership equals the main registry. The generated summary in `docs/results.md` contains the same 846 IDs.

| Family | Main | Dispatch | Delta |
| --- | ---: | ---: | ---: |
| AC | 11 | 11 | 0 |
| CC | 70 | 75 | +5 |
| CR | 7 | 7 | 0 |
| DS | 11 | 11 | 0 |
| GF | 587 | 613 | +26 |
| LS | 20 | 38 | +18 |
| MW | 10 | 10 | 0 |
| OP | 22 | 22 | 0 |
| ST | 35 | 35 | 0 |
| SY | 24 | 24 | 0 |

The family totals sum to 846, and `5 + 26 + 18 = 49`.

| Phase | Count | Exact additions |
| --- | ---: | --- |
| 78 | 6 | `GF-588`, `GF-589`, `GF-590`, `GF-591`, `LS-21`, `LS-22` |
| 79 | 6 | `GF-592`, `GF-593`, `GF-594`, `LS-23`, `LS-24`, `CC-71` |
| 80 | 9 | `LS-25`, `LS-26`, `LS-27`, `GF-595`, `GF-596`, `GF-597`, `GF-598`, `GF-599`, `CC-72` |
| 81 | 8 | `LS-28`, `LS-29`, `GF-600`, `GF-601`, `GF-602`, `GF-603`, `GF-604`, `CC-73` |
| 82 | 9 | `LS-30`, `LS-31`, `LS-32`, `GF-605`, `GF-606`, `GF-607`, `GF-608`, `GF-609`, `CC-74` |
| 83 | 11 | `LS-33`, `LS-34`, `LS-35`, `LS-36`, `LS-37`, `LS-38`, `GF-610`, `GF-611`, `GF-612`, `GF-613`, `CC-75` |

These six counts sum to 49. Package H's `expected_output.txt`, `proposed_results_baseline.md` and the live `notes/phase84/Results.md` inventory all match this reconstruction.

### 2.2 Barriers, Lean modules and declarations

| Record | `origin/main` | Dispatch | Reviewed `HEAD` |
| --- | ---: | ---: | ---: |
| Barriers / unique / metadata `record_count` | 309 / 309 / 309 | 333 / 333 / 333 | 333 / 333 / 333 |
| Lean modules / unique assignments | 379 / 379 | 397 / 397 | 397 / 397 |
| Manifest declarations / unique names | 5,336 / 5,336 | 5,607 / 5,607 | 5,607 / 5,607 |

The live Results ledger's main-side figures 309, 379 and 5,336 are therefore correct, even though `baseline_audit.py` prints only the dispatch-side 333 / 397 / 5,607. The Phase 83 receipt records the same dispatch-side triple.

### 2.3 Chronology and the Phase 46 snapshot

Each of `reviews/phase78/Verification.md` through `reviews/phase83/Verification.md` exists at the dispatch commit, and `docs/chronology.md` contains the corresponding `../reviews/phaseNN/Verification.md` link. `docs/principal-results.md` still carries `> **Snapshot at Phase 46.**` and is byte-identical to `origin/main`. Its SHA-256 is `90d45a26c69dc4da187ad3622fd0146a570df05fecdff85786be0e392e8239a9`.

### 2.4 Benchmarks

All four TOML files still say `status_as_of = "17 December 2026 (Phase 77)"` at dispatch and at the reviewed `HEAD`. The rosters remain `BC-01`…`BC-50`, `BF-01`…`BF-27`, `EOP-01`…`EOP-15` and `OB-01`…`OB-28`. Comparing dispatch with `origin/main`:

| File | Records | Label changes | Links added | Links removed | Other record changes |
| --- | ---: | ---: | ---: | ---: | --- |
| `classical-constants.toml` | 50 | 0 | 48 | 0 | 2 (`BC-01`, `BC-08`) |
| `arithmetic-families.toml` | 27 | 0 | 0 | 0 | 0 |
| `open-problems.toml` | 15 | 0 | 3 | 0 | 1 (`EOP-01`) |
| `occurrence-benchmarks.toml` | 28 | 0 | 0 | 0 | 0 |

The 48 classical additions are:

- `BC-01`: `GF-588`, `GF-592`, `LS-35`
- `BC-04`: `GF-598`, `GF-603`, `GF-608`, `GF-613`
- `BC-05`: `GF-605`
- `BC-06`: `GF-608`, `GF-613`
- `BC-08`: `CC-75`, `GF-599`, `GF-604`, `GF-609`, `GF-613`, `LS-38`
- `BC-09`: `LS-29`, `LS-30`, `LS-31`, `LS-32`, `LS-33`, `LS-35`, `LS-38`
- `BC-14`, `BC-15`, `BC-19`, `BC-20`: `CC-75`, `GF-603`, `GF-608`
- `BC-16`: `CC-75`, `GF-599`, `GF-604`, `GF-609`, `GF-613`
- `BC-24`, `BC-32`: `CC-75`
- `BC-37`, `BC-38`, `BC-39`: `CC-74`
- `BC-49`: `GF-602`, `GF-606`, `GF-611`

The three open-problem additions are `EOP-01`: `GF-602`, `GF-606`, `GF-611`. The non-label edits are wording and source-precision changes: `BC-01` discrepancy summary, `BC-08` irrationality-exponent summary and Zeilberger–Zudilin source line, and `EOP-01` `barrier_ids` plus notes. None of those edits changes an evidence label. New links are not status upgrades. The Results ledger correctly reports 0 status changes, 48 classical links and 3 `EOP-01` links.

### 2.5 Running-review ledger

At dispatch, `review/commits.tsv` has 1,231 unique contiguous rows and ends at `ddc29ae624b8822d91122ef79ae422a12b4165ea`. Nine commits in `origin/main..0038506b` are absent from that ledger. Six touch only `review/` and are exempt under `review/README.md`:

- `92b7100bc8057b151dd29382f054802c2a872818`
- `87bae676a022fd9fd457ae646ed7084337e08861`
- `64d317cf98794dee3607b72d3dda45b22d81cc55`
- `efeffc841b7f06c536823ab8a59024ec935915dc`
- `4019659d1f5b69070949cca92b0e102d15bb8e52`
- `d96ba2f39aa8354d05529cef57077e4227454fd9`

The three required pending rows are exactly:

| Commit | Changed paths | Subject |
| --- | ---: | --- |
| `c9804fad001386beb1bd73b16a42b1e9e1fe95ab` | 5 | Phase 83 Wave 4: refresh proof-index lock at Phase 83 snapshot d96ba2f3 |
| `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` | 1 | Phase 83: add Hail verification receipt |
| `0038506b2c787044850f7ccb90923564ae89d94f` | 8 | Plan Phase 84 computability, direct logarithm tests and guarded preprint release |

The Phase 83 receipt at dispatch contains snapshot `S = d96ba2f39aa8354d05529cef57077e4227454fd9`, lock `C = c9804fad001386beb1bd73b16a42b1e9e1fe95ab` and lock tree `5d8b01b3ad167c8a9a866f855e3cc18d35b48b85`. Ancestry from `6d1d85f0` through `S` and `C` to the dispatch commit holds.

### 2.6 Read-only mergeability

`git merge-tree --write-tree origin/main 0038506b2c787044850f7ccb90923564ae89d94f` exited 0 and printed tree `f7b291441b341fbaf90616f9e069ced1497ca727`, the dispatch tree itself. `HEAD` and `origin/main` were unchanged. The same read-only check against the reviewed `HEAD` also exited 0 and printed the reviewed tree `a3dde845a66f7aa6c224757d60237b427c074927`; `origin/main..HEAD` then contained 256 commits and the reverse range remained empty. That later check is Wave 1 context only. It is not a Phase 84 merge approval.

---

## 3. Replay of `baseline_audit.py`

The script was inspected before replay. It resolves `BASE = 0038506b2c787044850f7ccb90923564ae89d94f` and `MAIN = origin/main`, then reads Git objects at those revisions. The only `HEAD` lookups are the before/after checks that `merge-tree` did not move a ref. There is no `--rev`. `python -I -B notes/phase84/Integration/baseline_audit.py --rev 0038506b` exited 2 with `unrecognized arguments: --rev 0038506b`. `--help` shows only `--repo`.

Local binary replay at the reviewed `HEAD`, eleven commits after dispatch:

| Mode | Command | Exit | Stdout | Stderr | CR | SHA-256 | Equals `expected_output.txt` |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Normal | `python -I -B notes/phase84/Integration/baseline_audit.py` | 0 | 6,434 | 0 | 0 | `de1ef69c49f99047862a6b78f0f1b6bd61be7456f52cc9d2dda9fa61fe6a0dc2` | yes |
| Optimized | `python -I -B -O notes/phase84/Integration/baseline_audit.py` | 0 | 6,434 | 0 | 0 | `de1ef69c49f99047862a6b78f0f1b6bd61be7456f52cc9d2dda9fa61fe6a0dc2` | yes |

The expected file has 117 LF-terminated lines and zero CR bytes. Because the checker pins `0038506b` rather than `HEAD`, the advanced Wave 1 tree did not change the dispatch inventory. The hardcoded `origin/main` SHA is the correct pin for this baseline: if `origin/main` later moves, the script fails instead of silently comparing against a new tip.

H-R1 remains: Wave 4 needs either a `--rev` / `--main` extension or a successor closeout checker. The present script is a dispatch snapshot, not a live merge-readiness auditor.

---

## 4. Live Results ledger at the Wave 1 checkpoint

`notes/phase84/Results.md` is the coordinator-owned Wave 1 checkpoint at the reviewed `HEAD`. Its stored blob is LF-only. The Windows working tree showed CRLF conversion; that is a checkout artefact, not a stored defect.

The dispatch identity, Phase 83 ancestry, `origin/main` comparison, 245-commit range, clean `merge-tree`, Hail package pins and starting-state inventory match the independent reconstruction. The package source SHAs named in the ledger resolve. Integrated Wave 1 commits `27b8ea61`, `00ece1cc`, `a8f268f6`, `6f957c93`, `0f28cd0c`, `08893f2a`, `3a182510`, `a319f331`, `0d0840ba` and `4d349902` are ancestors of the reviewed `HEAD`. Local-only G1 `7136357b` and G2 review tips `bb822aca`, `049ea10c` and `d2377416` exist on the named local branches and are not ancestors of the research `HEAD`. No Phase 84 `paper.pdf` or manuscript tree is present under the research `HEAD`.

Evidence labels in the Wave 1 claim table:

- A, A-blind, B, C1, C2, D, E and F remain **Open**.
- G4-eng remains **Open**; release remains **BLOCKED**.
- G2 is recorded as a local review status, not as a registered theorem or a benchmark change.
- H is recorded as a baseline **Finite certificate**, with final closeout still **Open**.
- The correction-history line states that zero benchmark statuses changed and zero new registry IDs were assigned before Wave 2 review.

That is the required Wave 1 discipline: unreviewed research claims stay **Open**. The ledger does not promote a finite checker, a Lean compile, or a cross-model report into a registered result. H-R2 is the only Results wording defect found here, and it does not affect the inventory.

`proposed_results_baseline.md` and `proposed_merge_readiness_skeleton.md` match the same dispatch figures, keep every new mathematical proposal **Open**, and mark Wave 4 fields **PENDING**. They correctly refuse to treat this baseline as merge approval.

---

## 5. Wave 4 checklist for `reviews/phase84/MergeReadiness.md`

The coordinator should replace every pending cell from current evidence. Exact items:

1. Restate: **Cross-model review is not independent human peer review.**
2. Record the final candidate SHA and tree, the then-current `origin/main` SHA, and `git merge-base origin/main <candidate>`. If `origin/main` is no longer `7823139193cb44a1836ba78dd343b43c3e3334b5`, do not reuse the dispatch comparison as the live range.
3. Record `git rev-list --count origin/main..<candidate>` and `git rev-list --count <candidate>..origin/main`, with the full commit list or an equivalent coverage table.
4. Rerun `git merge-tree --write-tree origin/main <candidate>` read-only. Record exit, stdout, stderr, conflicts if any, and that `HEAD`, `origin/main` and the worktree did not change. Do not merge, open a PR, or modify `main`.
5. Recount registered results, missing main IDs, unexpected IDs, duplicated registry IDs, phase-membership defects and generated `docs/results.md` coverage. List every accepted Phase 84 ID and family delta. Follow each accepted result to a proof. Leave conjectures in notes.
6. Recount barriers, Lean modules and manifest declarations after any Wave 4 registration or Lean change. Keep `BC-01`…`BC-50`, `BF-01`…`BF-27`, `EOP-01`…`EOP-15` and `OB-01`…`OB-28` fixed.
7. Re-read all four `status_as_of` dates from the TOML sources. Report evidence-label changes separately from new `registry_ids` links and from factual prose. Refresh a metadata date only after a genuine statement audit. Change a status only when a registered result or named published theorem warrants it.
8. Append `review/commits.tsv` rows for `c9804fad`, `6d1d85f0`, `0038506b` and every later Phase 84 commit that is not `review/`-only. Write `review/phases/84.html`, revise affected sections, then run `python3 review/build.py --pdf` and `python3 review/build.py --check`.
9. Do not link `reviews/phase84/Verification.md` until that receipt exists and is registered. Preserve `docs/principal-results.md` and earlier snapshots. Do not hand-edit generated outputs.
10. Pin Phase 84 snapshot `S` and proof-index lock `C` only after those commits exist. Record `python3 scripts/refresh_proof_sources.py check` against that snapshot.
11. On Hail, not WSL, run the prescribed Lean, portal, site, review, lock and exact-checker gates, then `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` and `python3 -B -m unittest discover -s scripts -p "test_*.py"`. Record warnings, skips, logs and exit codes. Do not claim CI without current evidence.
12. Recheck the eight legacy portal warnings and the three historical Markdown hard-break reports from the Phase 83 receipt; do not assume they are unchanged.
13. Record every active package branch, worktree, base, head and exclusive-scope check. Diff any competing change that touches registry, review, lock, README, generated outputs or verification.
14. Confirm that local-only manuscript files, credentials, contact data and private delivery files are absent from the research branch. Keep preprint/release disposition separate from research merge readiness.
15. Keep every unreviewed or unrepaired claim **Open**. Do not upgrade a finite certificate, conditional Lean statement or cross-model review to a stronger evidence label.
16. Do not reuse `notes/phase84/Integration/baseline_audit.py` as the final merge auditor unless it is extended beyond the hardcoded dispatch/`origin/main` pins, or replaced by a closeout checker that accepts the final candidate and the then-current `origin/main`. Capture checker stdout as bytes on Windows.
17. Correct the Results tag cell so it does not imply that `research-checkpoint-12`, `-16` and `-17` exist.
18. Write `reviews/phase84/MergeReadiness.md` only as a coordinator closeout record. This Package H review is not that record and is not a merge approval.

---

## 6. Disposition

Accept Package H as the Phase 84 dispatch baseline. The live comparison `origin/main..0038506b` is accurate, the checker replay is stable after `HEAD` advanced, and the Wave 1 Results ledger has not promoted unreviewed claims out of **Open**. Wave 4 must still rebuild the inventory at the final candidate, append the pending review-ledger rows, and write `MergeReadiness.md` from current evidence.

**Reviewed SHA:** `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`  
**Reviewed tree:** `a3dde845a66f7aa6c224757d60237b427c074927`  
**Dispatch SHA audited:** `0038506b2c787044850f7ccb90923564ae89d94f`  
**Verdict:** ACCEPT
