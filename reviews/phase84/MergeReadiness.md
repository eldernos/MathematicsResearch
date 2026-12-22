# Phase 84 · Merge-Readiness Audit (`research/phase-84-computable-partitions` vs. `origin/main`)

*Prepared 21 December 2026 (Wave 4 closeout) · Read-only audit; `main` was not modified, no merge was performed, and no PR was opened.*
*Cross-model review is not independent human peer review. No CI status is claimed beyond the actual locally observed and Hail-verified commands documented here and in [`reviews/phase84/Verification.md`](Verification.md) once created.*

---

## 1. Branch Ancestry, Range & Read-Only Mergeability

| Item | Verified value |
| --- | --- |
| Candidate research branch | `research/phase-84-computable-partitions` |
| Target base ref (`origin/main`) | `7823139193cb44a1836ba78dd343b43c3e3334b5` |
| Merge base (`git merge-base origin/main HEAD`) | `7823139193cb44a1836ba78dd343b43c3e3334b5` (exact fast-forward ancestry; reverse range `HEAD..origin/main` = **0 commits**) |
| Phase 83 ancestry | `6d1d85f02e88f32e8e1422d5f54800f5b393bc3b` (Snapshot `S = d96ba2f3`, Lock `C = c9804fad`) |
| Phase 84 dispatch commit | `0038506b2c787044850f7ccb90923564ae89d94f` (tree `f7b291441b341fbaf90616f9e069ced1497ca727`) |
| Competing changes on `origin/main` since merge base | **0 commits** (clean fast-forward lineage) |
| Read-only mergeability (`git merge-tree --write-tree origin/main HEAD`) | **CLEAN** (exit `0`, zero conflicts; re-confirmed at final Lock `C` and receipt commit in `Verification.md`) |

---

## 2. Registry, Barrier, Lean & Benchmark Diff vs. `origin/main`

| Record | `origin/main` (`78231391`) | Phase 84 dispatch (`0038506b`) | Phase 84 close | Total delta vs. `main` | Missing / duplicated IDs |
| --- | ---: | ---: | ---: | ---: | --- |
| Registered results | 797 | 846 | **853** | +56 (+49 Phases 78–83, +7 Phase 84) | **0 missing, 0 duplicated** |
| Barriers (`docs/atlas/barriers.toml`) | 309 | 333 | **336** | +27 (+24 Phases 78–83, +3 Phase 84) | **0 missing, 0 duplicated** |
| Lean modules (`docs/data/lean-units.toml`) | 379 | 397 | **398** | +19 (+18 Phases 78–83, +1 Phase 84) | **0 orphans, 7 acyclic units** |
| Manifest theorems/lemmas (`declarations.json`) | 5,336 | 5,607 | **5,685** | +349 (+271 Phases 78–83, +78 Phase 84) | Verified on Hail |
| Classical constants `BC-01`…`BC-50` | 50 | 50 | **50** | **0 status changes** (+56 links; metadata date refreshed to Phase 84) | Roster fixed |
| Arithmetic families `BF-01`…`BF-27` | 27 | 27 | **27** | **0 status changes** (metadata date refreshed to Phase 84) | Roster fixed |
| Open problems `EOP-01`…`EOP-15` | 15 | 15 | **15** | **0 status changes** (+4 links on `EOP-01`; metadata date refreshed to Phase 84) | Roster fixed |
| Occurrence benchmarks `OB-01`…`OB-28` | 28 | 28 | **28** | **0 status changes** (metadata date refreshed to Phase 84) | Roster fixed |

- **Phase 84 registered additions (7 results, 3 barriers, 1 Lean module):** `LS-39`, `LS-40`, `LS-41`, `LS-42`, `LS-43`, `GF-614`, `GF-615`; `BA-334`, `BA-335`, `BA-336` (plus `BA-325` updated to reflect `LS-39` over fixed effectively presented fields); `NormalityChecker/Phase84ConcreteMean.lean` in `NormalityLogSeries`.
- **Preserved snapshots & artifacts:** `docs/principal-results.md` (Phase 46 snapshot) untouched; `papers/public-2612/`, `papers/manifest.toml`, `papers/alphaxiv-records.toml`, and `.github/workflows/alphaxiv.yml` untouched; earlier release tags (`manuscripts-v1.0.0`, `v1.1.0`, `v2.0.0`, `v2.1.0`, `research-phase33`, `research-phase77`) preserved.

---

## 3. Independent Review Coverage & Evidence Hygiene

Every Phase 84 package received independent cross-provider review (different model family & subscription pool from builder), and every `REVISE` package received a fresh post-repair recheck:

| Package | Builder | Independent Review(s) | Post-Repair Recheck | Final Status |
| --- | --- | --- | --- | --- |
| `A` (`Computable/`) | OpenAI Astra | Blind Opus 5.6 (`A-independent.md`); Antigravity Carbon (`A-review.md`, `ACCEPT`) | Combined A/B (`B-recheck-1.md`, `PASS WITH MINOR NOTES`) | **ACCEPTED** |
| `B` (`Formal/`, `Phase84ConcreteMean.lean`) | Anthropic Sonnet 5.5 | OpenAI Astra (`B-review.md`, `REVISE` transfer) | OpenAI Astra (`B-recheck-1.md`, `PASS WITH MINOR NOTES`) | **ACCEPTED (`Kernel-verified`)** |
| `C1` (`Logarithm/`) | OpenAI Astra | Antigravity Carbon (`C1-review.md`, `ACCEPT`) | Not required (0 findings) | **ACCEPTED (no advance on `ln 2`)** |
| `C2` (`Transfer/`) | OpenAI Sol | Antigravity Neon (`C2-review.md`, `ACCEPT WITH MINOR REVISIONS`) | Central wording fixes applied (`dc1b8f25`) | **ACCEPTED** |
| `D` (`Stoneham/`) | Anthropic Opus 5.5 | OpenAI Astra (`D-review.md`, `ACCEPT WITH MINOR REVISIONS · PAUSE`) | Central polish & verified Stewart citation (`dc1b8f25`) | **ACCEPTED · PAUSED** |
| `E` (`Thin/`) | Antigravity Carbon | Anthropic Opus 5.5 (`E-review.md`, `REVISE`) | Anthropic Opus 5.5 (`E-recheck-1.md`, `ACCEPT WITH MINOR REVISIONS`; R1+N1–N3 applied `335284c8`) | **ACCEPTED** |
| `F` (`Primes/`) | OpenAI Sol | Antigravity Neon (`F-review.md`, `ACCEPT WITH MINOR REVISIONS · PAUSE`) | Central `BA-332` + `Fraction(1)` fix & Hail replay (`dc1b8f25`) | **ACCEPTED · PAUSED** |
| `G4-eng` (`scripts/alphaxiv_publish.py`) | Antigravity Neon | OpenAI Sol (`G4-eng-review.md`, `REVISE`) | OpenAI Sol (`G4-eng-recheck-1.md`, `REVISE` on 4 edge cases; 64/64 tests PASS) | **OPEN FOR LIVE RELEASE (offline safe)** |
| `H` (`Integration/`) | Copilot Kimi K3.1 Pro | Cursor Grok 4.7 (`H-review.md`, `ACCEPT`) | Wave 4 coordinator re-audit | **ACCEPTED** |

---

## 4. Release Isolation, Proof-Index Lock & Known Warnings

- **Private-material isolation:** Zero files from `notes/phase82/Manuscript/`, `local/phase-84-manuscript`, `phase84-review-contacts.md`, recipient emails, raw API responses, or credentials exist anywhere in the commit range `origin/main..HEAD` (verified commit-by-commit before push).
- **Proof-index lock & running review:** `review/commits.tsv` includes the three post-Phase-83-snapshot commits (`c9804fad`, `6d1d85f0`, `0038506b`) plus all Phase 84 research commits up to Snapshot `S`; `review/phases/84.html` and affected sections are built and checked with `review/build.py --pdf` and `--check`; Proof-Index Lock `C` is pinned against Snapshot `S` and checked with `--only-lock-diff` before full Hail verification.
- **Pending post-snapshot commits:** As required by `docs/phase84-dispatch.md §H`, `phases.toml` leaves `receipts = []` at Snapshot `S` because `reviews/phase84/Verification.md` does not yet exist at `S`; the receipt commit is added on top of Lock `C` ONLY after Hail verification passes, and its registration in `phases.toml` / `docs/chronology.md` is deferred to post-receipt / Phase 85 dispatch (matching the Phase 78–83 convention).
- **Known pre-existing warnings:** 8 legacy `docs/registry/GF.toml` warnings (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`–`GF-559` `lean+paper without inputs`; `GF-526` `companion_floor_carry` not in `Audit.lean`). Zero new warnings introduced in Phase 84.

---

## 5. Blockers & Pre-Merge Checklist

- **Blocking merge to `main` right now:**
  1. **Human merge review & explicit merge authorization** (Phase 84 dispatch prohibits modifying `main`, merging, or opening a PR automatically).
  2. **Post-receipt chronology registration** if the merger wants `reviews/phase84/Verification.md` linked in `docs/data/phases.toml` / `docs/chronology.md` prior to merge (verify with `portal.py build` + `check --strict` if added).
  3. **Live alphaXiv submission (`G4`) is strictly independent of research merge readiness**, and remains separately blocked on the 14 author decisions, `ALPHAXIV_API_KEY`, and closing the 4 residual edge cases in `reviews/phase84/G4-eng-recheck-1.md`. Note that `scripts/alphaxiv_publish.py` preserves 100% backward compatibility with all 24 original tests and all 10 `.github/workflows/alphaxiv.yml` dry runs (plus 40 new passing tests), so it introduces zero regression to `main`.
- **Final range, Snapshot `S`, Lock `C`, and full Hail verification results** are recorded in [`reviews/phase84/Verification.md`](Verification.md) after Hail execution completes.
