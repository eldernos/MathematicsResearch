# Phase 29 Track F1: Phase 30 Integration & Consolidation Plan

**Prepared on branch:** `research/phase-29-constraint-synthesis` (branched from verified Phase 28 commit `7b08a1f143bee4d59c719e5a96cf8c575901a128`)\
**Governance rule:** This document is a preparation and audit plan ONLY. **No merge to `main`, no pull request creation, no manuscript release, no archive modification, and no external submission or researcher contact is performed in Phase 29.** Every release or `main`-branch integration action in Phase 30 requires explicit repository-owner authorization.

---

## 1. Branch Ancestry, Divergence, and Open Pull Requests

Forensic inspection of the git graph against `origin/main` establishes an exceptionally clean integration topology:

- **Open Pull Requests:** `0` open PRs on `eldernos/MathematicsResearch` (checked via `pull_request_list`).
- **Exact merge-base (`git merge-base origin/main HEAD`):** `22e40fe007561436c7d68cfcf52fd6854c768b25` (*"Record the four alphaXiv publications"*).
- **Commits on `origin/main` not in `HEAD` (`1` commit):** `062e66cfa698de194f8276a67e43133c560ced4f` (*"Merge pull request #3 from eldernos/release-followup"*, merging `22e40fe` into `83b1974`). Because `22e40fe` is already an ancestor of our research chain (`be4a160`…`7b08a1f`…Phase 29), **every single file change from PR #3 is already present on the research branch!**
- **Commits on research chain ahead of `22e40fe` (`10` commits as of Phase 28 + Phase 29 commit):**
  1. `be4a160` — Phase 20: arithmetic generating functions, coefficient transfer, Lean proofs, and reviews
  2. `347ec3f` — Phase 21: radix dependence, nonlinear boundaries, normal reciprocals, and classical barriers
  3. `8ca4309` — Phase 22: digit-frequency classification, general class groups, short-orbit rates, non-Liouville all-prime normality, 50-constant benchmarks, and candidate drafts (Paper XI, Paper VII v2.0)
  4. `0342f1f` — Document Hail SSH build/test environment preference in `AGENTS.md`
  5. `cb39515` — Phase 23: higher-order digit laws, dense arithmetic transfer, Lean 4 modules, Benchmark Schema v2 and candidate manuscripts
  6. `04969b9` — Phase 24: dense digit-mass transfer, $E(2^k)$ simple nonnormality, $E_2^2$ $1/26$, and Candidate Paper XIV
  7. `c06c97d` — Phase 25: NAF geometric transfer (Lean 4), carry correlations, Euler square $1/(3\pi)$, and distributional classification
  8. `28a9785` — Phase 26: auxiliary determinants, arithmetic amplification, and quantitative uniformity
  9. `89856dd` — Phase 27: expansion architecture, representation discovery, algebraic transformations, and Lean 4 Lambert disjunctivity
  10. `7b08a1f` — Phase 28: exploiting arithmetic structure, effective algebraic normality, and classical boundaries (`GF-66`…`GF-75`)
  11. Phase 29 commit — Distributional constraint synthesis, mathematical consolidation, Lean 4 verifications, and publication readiness (`GF-76` onward)
- **Merge-conflict forecast:** **ZERO merge conflicts** between `origin/main` (`062e66c`) and the research branch (`22e40fe` is the merge-base, and `062e66c` introduced no extra tree edits beyond `22e40fe`). Only 5 of the 14 files touched in PR #3 differ between `062e66c` and `HEAD` (`README.md`, `docs/attribution.md`, `papers/BIBLIOGRAPHY.bib`, `papers/submission/FIRST-BATCH.md`, `scripts/site.py`), and all 5 differences are intentional forward updates made on top of `22e40fe` during Phases 20–29.
- **Note on `docs/attribution.md` & `papers/submission/FIRST-BATCH.md`:** Verify during Phase 30 pre-merge diff review that the updated `manuscripts-v2.0.0` release date (`26 November 2026`), Paper III v1.2 description, and `owner_confirmed` web-form note are preserved accurately (the research branch already reflects the post-release state, whereas `062e66c`'s parent `83b1974` predated it).

---

## 2. Archived Release Integrity & Candidate Directory Audit

### A. Archived Releases (`papers/01`–`10` — Strictly Immutable)
- All 15 archived manuscript directories (`01`–`05` v1.1 + `01`–`05` v2/v1.2 + `06`–`10` v1.0) contain their compiled `paper.pdf` and `.tex` sources unchanged.
- `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`, and `docs/registry/papers.toml` remain completely untouched by Phases 20–29 and pass `python -B papers/check_release.py --require-all --verify-history` with exit code `0`.

### B. Unreleased Candidate Manuscript Directories (`7` directories, `0` committed `.pdf`s)
All candidate manuscript directories keep compiled `.pdf` outputs out of git (verified by `git ls-files '*.pdf'`, which lists ONLY archived releases `papers/01`–`10` and figure PDFs in `assets/figures/pdf/`):

| Directory | Manuscript | Status | Phase 30 Action |
| --- | --- | --- | --- |
| `papers/07-synthetic-expansions-v2/` | Paper VII v2.0 candidate | Unreleased draft (`GF-11, GF-14, GF-24, GF-33`) | Hold for Phase 30 Wave 2 or merge with valuation-weighted consolidation; never overwrite archived `papers/07-synthetic-expansions/`. |
| `papers/11-generating-functions-digits/` | Candidate Paper XI | Unreleased draft (Phase 22–23) | Keep untouched; lower priority than Flagships XIV/XV/XVI. |
| `papers/12-all-prime-normality-exponents/` | Candidate Paper XII | Unreleased draft (Phase 23) | Keep untouched; evaluate overlap with Paper XVI before release. |
| `papers/13-reciprocals-and-kernel-tower/` | Candidate Paper XIII | Unreleased draft (Phase 23) | Keep untouched; coordinate reciprocal overlap with Paper XV. |
| `papers/14-dense-digit-mass-lambert/` | **Candidate Paper XIV (v1.0)** | **Flagship Wave-1 upgrade target** | Create `14-dense-digit-mass-lambert-v2/` (preserving v1.0 intact) + optional Companion XIV-B per Track C1 audit (`notes/phase29/paper14-synthesis-audit.md`), strictly walling off preprint-conditional `E*(4)`. |
| `papers/15-reciprocal-discrepancy-spectra/` | **Candidate Paper XV** | **Flagship Wave-1 polish target** | Apply targeted Track C3 scope/rigidity refinements (`notes/phase29/paper15-audit.md`) in a v2 directory or approved revision. |
| `papers/16-computable-badly-approx-normality/` | **Candidate Paper XVI (v1.0)** | **Flagship Wave-1 upgrade target** | Create `16-computable-badly-approx-normality-v2/` integrating `GF-70` + Track C2 historical/mathematical audit (`notes/phase29/paper16-end-to-end-audit.md`); gate release on human MathSciNet/zbMATH priority check. |

### C. Duplicate, Obsolete, and Hygiene Check
- **Scripts (`scripts/phase20_*.py` … `scripts/phase29_*.py`):** Every phase script is uniquely named by phase and track (`55+` scripts), linked from `docs/registry/GF.toml`'s `computation` fields, and preserved as historical provenance. None are obsolete or conflicting.
- **Regression test suite (`scripts/test_*.py`):** All unit tests including `test_phase27_corrections.py`, `test_phase28_corrections.py`, and `test_phase29_corrections.py` run cleanly via `python -B -m unittest discover -s scripts -p "test_*.py"`.
- **Untracked / ignored hygiene:** `.serena/` (local IDE metadata), `__pycache__/`, and any temporary `.pdf` builds must NEVER be staged or committed. Consider adding `.serena/` to `.gitignore` only if owner approves a `.gitignore` update in Phase 30.
- **Line-ending normalization:** Windows editing can introduce CRLF in `README.md`; always normalize `README.md` to LF before running `scripts/readme_theorems.lean` on `hail` so the theorem-index check is byte-identical.

---

## 3. Owner-Gated Phase 30 Execution Plan (Step-by-Step)

No step below runs automatically without explicit owner approval where marked **[OWNER GATE]**:

1. **Step 1 — Final Pre-Merge Verification on Research Branch:**
   - Run full `hail` Lean 4 verification (`lake build`, `Audit.lean`, `scripts/test_localized_joint.lean`, `leanchecker` on all Phase 20–29 modules + root `replayFromImports NormalityChecker`, `readme_theorems.lean` check).
   - Run full local Python verification (`portal.py check --strict`, `site.py bib --check`, `site.py build --strict`, `figures/build.py --check`, `check_citation.py`, `papers/check_release.py --require-all --verify-history`, `unittest discover`).
2. **Step 2 — `[OWNER GATE]` Merge Research Chain into `main`:**
   - Open a single clean PR (or fast-forward/merge after syncing the trivial `062e66c` merge-commit ancestor) from `research/phase-29-constraint-synthesis` (or a dedicated `phase-30-consolidation` branch) into `main`, preserving linear commit provenance for Phases 20–29.
   - Confirm GitHub Actions `.github/workflows/lean.yml` passes green on `main`.
3. **Step 3 — `[OWNER GATE]` Phase 30 Wave-1 Manuscript Drafting & Compilation (on `hail` TinyTeX):**
   - Compile only the focused First-Wave publication set recommended in `notes/phase29/publication-readiness-matrix.md` (Papers XIV v2.0, XV, XVI v2.0, plus at most 1–2 top prospective papers such as Paper XVII or Paper XVIII), each in a clean new directory with full `VERIFICATION.md`, `LEDGER.md`, and cross-provider AI referee reports (explicitly labeled as not human peer review).
4. **Step 4 — `[OWNER GATE]` Human Specialist Review & External Priority Gate:**
   - Before any `manuscripts-v3.0.0` release or alphaXiv/arXiv submission, perform human MathSciNet/zbMATH priority verification (especially Paper XVI vs. Figueira–Nies 2015 / Scheerer 2017–2019 / Becher–Heiber–Slaman), print-edition check of `Opera de Cribro` theorem numbering for Paper XIV, and confirm whether Tao–Teräväinen (`arXiv:2512.01739v2`) has been peer-reviewed or remains walled off.
5. **Step 5 — `[OWNER GATE]` Release Manifest & Tagging (`manuscripts-v3.0.0`):**
   - Only after explicit owner sign-off, update `papers/manifest.toml`, `papers/SHA256SUMS`, `docs/registry/papers.toml`, `papers/RELEASES.md`, and `CITATION.cff`, verify `papers/check_release.py --require-all --verify-history`, and publish the tag.
