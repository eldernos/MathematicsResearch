# Phase 85 · Merge-readiness audit skeleton (`research/phase-85-efficient-partitions` vs `origin/main`)

*Skeleton prepared 22 December 2026 by Package H, Wave 1, from base `dcde1c9b`. Read-only; `main` was not modified, nothing was merged, no PR was opened. The coordinator creates `reviews/phase85/MergeReadiness.md`. Cross-model review is not independent human peer review. No CI status is claimed.*

Cells marked **pending** are gates that have not been run. Cells with a value were recomputed at the base by `notes/phase85/Integration/baseline_audit.py` and replayed on Hail.

## 1. Ancestry, range and read-only mergeability

| Item | Value at base `dcde1c9b` | At final lock C and receipt |
| --- | --- | --- |
| Candidate branch | `research/phase-85-efficient-partitions` (local; not on `origin`) | pending |
| `origin/main` | `7823139193cb44a1836ba78dd343b43c3e3334b5` | re-read at close |
| Merge base | `7823139193cb44a1836ba78dd343b43c3e3334b5` (fast-forward ancestry) | pending |
| Range at baseline | `7823139193cb44a1836ba78dd343b43c3e3334b5..dcde1c9b03b48c7392775475128fd01a527c7ad1` has 285 commits and zero in reverse | recompute against current main |
| Competing changes on `origin/main` | none | re-check at close |
| `git merge-tree --write-tree 78231391 dcde1c9b` | exit 0, tree `81dae210ece594f944c87769b5c52e0122e94411` equal to the baseline tree | pending |
| Phase 84 ancestry | receipt `3bec1c92`, lock C `9465e689`, snapshot S `e9b3fd23` (trees `f19dcd1d`, `bc1cb29a` match the receipt) | — |
| Dispatch commit | `3d467564d4fb0f0c97474da0f6aac20b8861fbaa`, tree `9bc3fb37f42dc7d8dd09a9cdca339ccb58b43a5f` | — |
| Phase 85 snapshot S and lock C | not yet frozen | pending |

## 2. Registry, barrier, Lean and benchmark comparison

| Record | `origin/main` | Phase 85 base | Phase 85 close | Missing or duplicated |
| --- | ---: | ---: | ---: | --- |
| Registered results | 797 | 853 | pending | 0 missing, 0 duplicated at base |
| Barriers | 309 | 336 | pending | 0 duplicated at base |
| Lean modules | 379 | 398 (7 units) | pending | 0 duplicated at base; each module in one unit |
| Manifest theorems and lemmas | 5,336 | 5,685 | pending | names unique at base |
| `BC-01`…`BC-50` | 50 | 50 | pending | roster fixed; 0 label changes |
| `BF-01`…`BF-27` | 27 | 27 | pending | 0 label changes, 0 link changes |
| `EOP-01`…`EOP-15` | 15 | 15 | pending | 0 label changes; 4 links added on `EOP-01` |
| `OB-01`…`OB-28` | 28 | 28 | pending | 0 label changes, 0 link changes |

- New IDs relative to `origin/main` at base: 56 (Phases 78–84: 6, 6, 9, 8, 9, 11, 7). Phase 85 additions: none registered yet; list each ID, its `phases.toml` membership and its `docs/results.md` summary row at close.
- The Phase 84 metadata snapshot is dated 21 December 2026. Status and evidence fields retained their Phase 77 values throughout the checked history. Dating an underlying evidence review requires a separate record. Report link changes and other edits separately. See the [BC-08 source](https://arxiv.org/abs/1912.06345).
- Phase 85 modules: record each new module, its unit, the root import and the `Audit.lean` entry; confirm generated files were regenerated, not edited.

## 3. Independent review coverage

| Package | Builder | Reviewer (different family and pool) | Reviewed SHA | Review SHA | Verdict | Recheck | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | pending | pending | | | | | Open |
| A independent reconstruction | pending | — | | | | | Open |
| B | pending | pending | | | | | Open |
| C | pending | pending | | | | | Open |
| D | pending | pending | | | | | Open |
| E | pending | pending | | | | | Open |
| F | pending | pending | | | | | Open |
| G (separate private lineage) | pending | pending | | | | | Independent of research merge |
| H | Anthropic Sonnet (Wave 1) | pending | | | | | Open |

Also record the combined A/B verdict and the C/D and A/E interface audits. Reviewer unavailability is stated, not covered by a substitute claim.

## 4. Release isolation, lock and warnings

- **Release isolation.** Confirm commit by commit over `origin/main..HEAD` that no manuscript source, `notes/phase82/Manuscript/`, `local/*` content, recipient data, raw API responses or credential appears, and that `papers/public-2612/`, `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `.github/workflows/alphaxiv.yml` and the release tags are untouched. At the base, the 21 tags on `origin` equal the local tags. State the G disposition separately: released, in platform review, or held with a named reason.
- **Proof-index lock and running review.** At the base, `review/commits.tsv` ends at `866152bb` (1,267 rows) and lacks four post-snapshot commits: `9465e689`, `3bec1c92`, `3d467564`, `dcde1c9b`. Nine other missing commits are review-only and exempt. `review/phases/85.html` does not exist. Close: append the phase's commits, write the phase page, rebuild, check, freeze S, apply and check the lock, and record every commit after S as pending.
- **Receipt registration.** `reviews/phase85/Verification.md` cannot be linked as passed until the file exists. Register it in `phases.toml` and `docs/chronology.md` after it exists, as the Phase 84 convention did at the following dispatch, and verify with `portal.py build` and `check --strict`.
- **Known warnings at the base.** `portal.py check --strict` prints eight legacy `GF.toml` warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` without `inputs`; `GF-526` declaration not in `Audit.lean`) and nothing else. Any further warning at close is a Phase 85 introduction.
- **External inputs.** `check_external_inputs.py --online` was not run at the base. Run it at close and compare any newly published source with the cited version before changing a `review_status`.

## 5. Verification gates (all pending at the base)

| Gate | Command | Status |
| --- | --- | --- |
| Units | `python3 scripts/lean_units.py sync` then `check` | pending (only after Lean changes) |
| Build and audit | `lake build`; `lake env lean Audit.lean` | pending |
| Theorem index | `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | pending |
| Portal and site | `portal.py build`, `check --strict`; `site.py build --strict --out site`; `site_acceptance.py site` | pending |
| Running review | `review/build.py --pdf`; `--check` | pending |
| Lock | `refresh_proof_sources.py apply`, then `check --only-lock-diff` | pending |
| Full verification on Hail | `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache`; `unittest discover` | pending |
| Package checkers on Hail | each Phase 85 checker under `python3 -I -B` and `-I -B -O` against its committed expected output | pending |
| Receipt | `reviews/phase85/Verification.md` as a receipt-only commit on lock C | pending |

## 6. Blockers

1. Human merge review and explicit merge authorization. The dispatch forbids modifying `main`, merging and opening a PR.
2. Phase 85 results, review coverage, lock and receipt do not exist yet.
3. The G release disposition is independent of research merge readiness and must be reported separately.
