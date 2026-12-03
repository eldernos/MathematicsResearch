# §8 — Main-branch release preparation checklist (Phase 43)

**Agent `W2-PubBatch-Sonnet` (`claude-sonnet-5-5`), 3 December 2026.** Evidence gathered on `ea74ba4` (tip of `research/phase-43-intrinsic-discovery-release`; this note's own branch is `t3/phase43-pub-batch-guide`). Companion: [`publication-batch.md`](publication-batch.md).

**Nothing was merged, pushed, tagged, submitted or posted.** This checklist changes no tag, `main`, `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/RELEASES.md`, `papers/SHA256SUMS`, archived manuscript, registry entry or benchmark status. The merge and every outward step in §5 and §6 are the owner's.

**Cross-provider AI review is not independent human peer review.** A clean merge, a green mechanical gate and a live site show that the repository is consistent. They say nothing about whether any proof is correct. Evidence labels are those of [`docs/research-objectives.md`](../../docs/research-objectives.md); every command result below is a **finite repository check** of the state it names.

## 0. Summary

| Question | Answer |
|---|---|
| Is `main` a clean fast-forward to the Phase 43 branch? | **Yes**, against both refs below. `git merge-base --is-ancestor` returns 0 and `git merge-tree --write-tree` returns the branch's own tree (no conflicts, no new tree). |
| Is `main` still `944e0c4`? | **Only the local branch ref is.** The remote default branch is **`8a24992`** (PR #4, merged 30 November 2026). Local `main` is 296 commits stale. Fast-forward from `origin/main`, not from local `main`. |
| Are the release tags, manifest, records and the 15 archived and current manuscripts intact? | **Yes** (§3). `check_release.py --require-all --verify-history --verify-pins` exits 0 (on Hail, because `--verify-pins` needs Poppler). |
| Has the Phase 43 branch been pushed or tested by remote CI? | **No.** `origin` has no `research/phase-43-*` branch. The last remote Lean CI success is Phase 42 (`20df915`, `b25ee4f`). Lean sources are unchanged since `20df915` (§2). Pushing the branch is the first owner step. |
| Is `/glossary/` live? | **No, not yet.** Read-only GET on 3 December 2026: `/` 200, `/glossary/` 404, `/tools/` 404. A local `--strict` build of `ea74ba4` produces `glossary/index.html` (§4). |

## 1. `main` head and fast-forward cleanliness

All commands from the repository root on `ea74ba4`.

| Check | Command | Result |
|---|---|---|
| Local `main` | `git rev-parse main` | `944e0c466978dc636f348552058a4ef65c9ed8be`; this is also the commit that `manuscripts-v1.1.0` points to |
| Remote `main` | `git ls-remote origin main` (read-only) | `8a24992de91233bd61a7badc9ec9b1374fbc6367`, *Merge pull request #4 from eldernos/release/phase33-consolidation*. `git rev-parse origin/main` agrees |
| Branch tip | `git rev-parse research/phase-43-intrinsic-discovery-release` | `ea74ba41ee83b4b057ee0f4e8d2af34d8461f3e4` (same as `HEAD` of this worktree before the note commit) |
| Ancestry, local | `git merge-base --is-ancestor main HEAD` | exit 0 |
| Ancestry, remote | `git merge-base --is-ancestor origin/main HEAD` | exit 0; `git merge-base origin/main HEAD` = `8a24992…` |
| Divergence | `git rev-list --left-right --count main...HEAD` | `0 622` |
| | `git rev-list --left-right --count origin/main...HEAD` | `0 296` (no commit on `main` that the branch lacks) |
| Conflicts | `git merge-tree --write-tree origin/main HEAD` and `… main HEAD` | both print tree `65fd2b75e77c4d50a228bb028f8971ba21896392`, which is `HEAD^{tree}`: no conflicts and nothing to resolve |
| Release tags on `main` | `git merge-base --is-ancestor manuscripts-v2.0.0 origin/main` | exit 0 (the v2.0.0 manuscripts are already on remote `main`; they were not on the stale local ref) |

**Consequence.** The merge is conflict-free and can be done as a fast-forward, with or without a pull request. The previous merges (#2, #3, #4) were pull-request merge commits; such a merge produces the same tree. **If the owner wants zero risk of a surprise, run the gate in §5 step 2 again at the final tip.** Other Phase 43 waves may still add commits to the release branch, and this evidence is for `ea74ba4` only. The assignment brief named `944e0c4` as the head of `main`; the stale local ref is the reason, and the guard in §5 step 3 catches the same mismatch in future.

**Local clean-up (optional, owner).** After `git fetch origin`, `git branch -f main origin/main` (or `git switch main && git merge --ff-only origin/main`) brings the local ref in line. This changes only the local ref.

## 2. What the merge brings in (`origin/main..HEAD`)

296 commits, 591 files, 177,221 insertions and 2,588 deletions relative to `origin/main` (`git diff --stat origin/main HEAD`). Relative to the stale local `main` the branch has 622 commits, of which 326 are already on `origin/main`.

| Area | Content (files changed relative to `origin/main`) |
|---|---|
| Research notes | `notes/phase34` to `notes/phase43` (20 to 30 files per phase; 20 for Phase 43) |
| Lean | 13 **new** files in `NormalityChecker/` (for example `ArithmeticOptimization.lean`, `ArithmeticSynthesis.lean`, `CarryClosure.lean`, `CyclotomicSpectra.lean`, `FrontierEscape.lean`, `JointArithmeticFrontiers.lean`, `MarkedListCapacity.lean`), plus `Audit.lean`. **No Lean source, `lakefile`, `lean-toolchain` or `lake-manifest.json` differs between `20df915` and `HEAD`** (`git diff --stat 20df915 HEAD -- NormalityChecker NormalityChecker.lean Audit.lean lakefile* lean-toolchain lake-manifest.json` is empty), so the Lean CI successes on `20df915` and `b25ee4f` apply to this Lean tree |
| Registry, atlas, benchmarks | `docs/registry/GF.toml` (+2,445 −162 across the four files of `docs/registry`, `docs/benchmarks`), `docs/atlas/*`, `docs/benchmarks/{classical-constants,arithmetic-families}.toml`, `progress.md`, `docs/data/declarations.json`, `topics.toml`; the strict portal gate reports **461 registered results** |
| Website | `docs/data/glossary.toml`, `docs/data/tools.toml` (new), `docs/glossary.md`, `scripts/site*.py`, `scripts/test_site.py`, `glossary.js` |
| Arithmetic research engine | §2.1 |
| Manuscript candidates (new directories, none in `papers/manifest.toml`) | `candidate-a-signed-lambert-v1`, `-v2`; `candidate-h-positive-partitions-v1`, `-v2`; `candidate-i-qseries-automata-v1`, `-v2`; `candidate-j-automatic-discrepancies-v1`; `candidate-k-multiplicative-lambert-sequel-v1`; `07-synthetic-expansions-v2` (10 new files plus 5 modified); `papers/CANDIDATES.md` updated. (Directories `11` to `16`, not in the manifest, changed after the `manuscripts-v2.0.0` tag but are already identical on `origin/main`.) |
| Protected release state | **No difference** from `origin/main` in `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/RELEASES.md`, `papers/SHA256SUMS` or any of the 15 manifest directories (§3) |

### 2.1 Arithmetic research engine inventory

Source: [`w1-engine-integration-sol.md`](w1-engine-integration-sol.md) (Track T, GPT-6.2 Sol, commits `6e73342` and the repair `e781b02`) and the engine guide [`docs/engine/README.md`](../../docs/engine/README.md).

* **Provenance, stated precisely.** Engine branch `development/arithmetic-research-engine` is still at `40df7d5b62bc0e35ad3baac6015496947431386f`, and its live checkout `C:/Users/chaos/MathematicsResearch-arithmetic-engine` is a separate worktree that this task did not open or modify. **`40df7d5` is not an ancestor of `HEAD`** (`git merge-base --is-ancestor 40df7d5 HEAD` returns 1). The integration recovered the committed engine *source* into the Phase 43 line as new files and reconciled it with the Phase 42 results, so no engine history is merged and no engine commit appears in the log. "Integrated cleanly" therefore means a clean file-level import with no conflict on the merge to `main`.
* **Files in `HEAD`.** `scripts/arithmetic_research_engine.py` (CLI); package `scripts/arithmetic_engine/` (16 files: `cli.py`, `search.py`, `verifier.py`, `store.py`, `schema.sql`, `workers.py`, `math_adapters.py`, `discovery.py`, `ingest.py`, `migration.py`, `resources.py`, and the dashboard files); `scripts/benchmark_arithmetic_engine.py`; `scripts/test_arithmetic_engine.py`; `scripts/test_arithmetic_dashboard.py`; guide set `docs/engine/` (13 files: README, architecture, capabilities, migration and rollback, verification, eight example JSON inputs). These differ from `40df7d5` by 10 files and 790 insertions in the engine sources (Phase 43 adaptation).
* **Phase 42/43 adapters and tracks (T1 to T9 in the note).** All eight Phase 42 adapters in certificate generation and replay; the 24-node and crossing 13-node fixtures and height variants; rational logarithm, Gaussian, real quadratic and BBP/polylogarithm checkers; multi-clock quadratic, Euler, Jacobi, false theta, Kempner–Mahler and Stern clock evaluation; `snapshot` and `ingest-snapshot`; deterministic multiprocessing with checkpoints; schema version 2 with migration and rollback.
* **Tools page.** The note specifies a `docs/data/tools.toml` block for the engine; the generated page is checked by `site.py tools-doc --check` (current).
* **Re-run for this note (Windows host, Python 3.13.13):** `python -B scripts/test_arithmetic_engine.py` → `Ran 18 tests … OK (skipped=2)`, exit 0, 7 s; `python -B scripts/test_arithmetic_dashboard.py` → `Ran 3 tests … OK`, exit 0. **The 433-test discovery suite and the smoke benchmark** quoted in the engine note and `docs/engine/verification.md` run through `scripts/verify.sh` on Hail; they were **not** re-run here.
* **Scope reminder.** The engine reports finite certificates and checks theorem hypotheses. The note states that no discovery or benchmark reclassification is attributed to the integration, and that classical-constant digit laws stay open.

## 3. Immutable releases and protected files

| Check | Command or source | Result |
|---|---|---|
| Local tags | `git rev-parse manuscripts-v1.0.0^{commit} manuscripts-v1.1.0^{commit} manuscripts-v2.0.0^{commit}` | `a29515ba5469a9626dfdfb699f5899aa70ad632f`, `944e0c466978dc636f348552058a4ef65c9ed8be`, `83b19741a2caae1f1c0fdbcd48646524ba99b788` |
| Remote tags | `git ls-remote --tags origin 'manuscripts-*'` | the same three commits (annotated tag objects `c773add`, `7fd208b`, `85f6633`) |
| Match to manifest | `[[history]]` in `papers/manifest.toml` | v1.0.0 and v1.1.0 commits equal; `release = "manuscripts-v2.0.0"` |
| Ancestry | `git merge-base --is-ancestor <tag> HEAD` | all three tags are ancestors of `HEAD`; none is moved by the merge |
| Release checker, Windows host | `python -B papers/check_release.py --require-all --verify-history` and `… --require-all --require-reviews` | both: *Verified source companions and SHA-256 for 15 manuscripts.* exit 0 |
| Release checker with pins | `python -B papers/check_release.py --require-all --verify-history --verify-pins` | Windows host: refuses (`--verify-pins requires Poppler pdfinfo`, exit 2). **On Hail**, from a scratch clone of a git bundle of `ea74ba4` (Python 3.14.4, directory under `/tmp`, removed afterwards): *Verified source companions and SHA-256 for 15 manuscripts.* **exit 0** |
| Archived and current directories | for each of the 15 `dir` entries in the manifest: `git diff --quiet manuscripts-v2.0.0 HEAD -- papers/<dir>` and the same against `origin/main` | **all 15 identical to both** (the five archived v1.1 directories and ten v2 directories) |
| Protected files vs `origin/main` | `git diff --quiet origin/main HEAD -- <file>` | `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/RELEASES.md`, `papers/SHA256SUMS`: all identical |
| Protected files vs the tag | same, against `manuscripts-v2.0.0` | `manifest.toml` and `SHA256SUMS` identical. `alphaxiv-records.toml` and `RELEASES.md` differ from the tag because of post-tag updates (records of 26 November, merged by PR #3), and are identical to `origin/main`; the merge does not touch them |
| Records content | `papers/alphaxiv-records.toml` | four records: VI v1.0, I v2.0, VII v1.0, X v1.0, all posted by web form on 2026-11-26 |

## 4. Site, glossary and other mechanical gates on `ea74ba4`

| Gate | Command | Result |
|---|---|---|
| Portal | `python -B scripts/portal.py check` | *Portal verified: 461 registered results, 385 Markdown files, links, anchors, identifiers, topics and figures.* exit 0 |
| Whitespace | `git diff --check` | clean |
| Site generator tests | `python -B scripts/test_site.py` | `OK` |
| Bibliography, tools page, glossary doc | `python -B scripts/site.py bib --check`, `tools-doc --check`, `glossary-doc --check` | `papers/BIBLIOGRAPHY.bib is current`, `docs/tools.md is current`, `docs/glossary.md is current` |
| Strict site build | `python -B scripts/site.py build --strict --out <scratch directory>` | exit 0, *Wrote 37 files*, including `glossary/index.html`, `glossary.js`, `tools/`, `papers/`, `framework/`, `verification/`, `404.html`, `sitemap.xml` (scratch output, not committed) |
| Live site today (before the merge) | one read-only GET each | `https://eldernos.github.io/MathematicsResearch/` 200; `…/glossary/` **404**; `…/tools/` **404** |
| Last Pages deployment on `main` | `gh run list --workflow pages.yml` | success on `8a24992` (30 November 2026) |
| Remote CI on Phase 43 | `gh run list`, `git ls-remote origin 'refs/heads/research/phase-43*'` | none: the branch is not on `origin`. Last Lean verification: success on `20df915` and `b25ee4f` (Phase 42) |

The workflow [`pages.yml`](../../.github/workflows/pages.yml) runs on every push to `main`: tests the generator, checks the bibliography and tools page, builds with `--strict`, guards the artifact size (< 100 MiB), deploys with GitHub Pages, then runs `scripts/check_live.py --no-alphaxiv --expect-commit "$GITHUB_SHA"` against the deployed pages and PDFs.

## 5. Owner checklist: merge to `main` and verify the live site

Every box is the owner's action. None was taken.

**Before the merge**

1. ☐ **Freeze the release tip.** Decide that no further Phase 43 commit will land, or accept re-running step 2 at the final tip. Record it: `git rev-parse research/phase-43-intrinsic-discovery-release`.
2. ☐ **Re-run the gate at that tip** (from a clean checkout of it):
   ```text
   python -B scripts/portal.py check
   git diff --check origin/main..HEAD
   python -B scripts/test_site.py
   python -B scripts/site.py build --strict --out <empty scratch directory>
   python3 -B papers/check_release.py --require-all --verify-history --verify-pins   # on Hail, which has pdfinfo
   scripts/verify.sh                                                                  # on Hail: Lean build, axiom audit, tests
   ```
   Use Hail over SSH for the last two, not WSL (`AGENTS.md`). Expected: every command exits 0.
3. ☐ **Check that `main` has not moved.** `git fetch origin && git ls-remote origin main` must print `8a24992de91233bd61a7badc9ec9b1374fbc6367`. If it prints anything else, run `git merge-base --is-ancestor origin/main <tip>`; if that fails, merge `origin/main` into the release branch and repeat step 2.
4. ☐ **Push the branch.** `git push origin research/phase-43-intrinsic-discovery-release` (first time it reaches `origin`). Wait for `Lean verification` and `Manuscript verification` to succeed on the pushed tip. Lean sources are unchanged since `20df915`, but the workflow has never run on the Phase 43 commits. Do not merge on a red or missing run.
5. ☐ **Owner review of what is public.** `git diff --stat origin/main..<tip>` shows 591 files in this evidence. Confirm that the notes, candidate directories (`papers/candidate-*`, with their `submission/` drafts and unsent outreach text marked NOT SENT) and engine source may be public. Merging to `main` publishes them; it does not post anything to alphaXiv.
6. ☐ **Confirm the protected files are untouched in the final diff:** `git diff --stat origin/main..<tip> -- papers/manifest.toml papers/alphaxiv-records.toml papers/RELEASES.md papers/SHA256SUMS` must print nothing. Confirm that no tag is created or moved.

**The merge** (choose one)

7. ☐ **Option A, pull request** (the pattern of #2, #3 and #4): open a PR from `research/phase-43-intrinsic-discovery-release` to `main`, review, and merge. A merge commit has the same tree as the branch.
   **Option B, fast-forward:** `git switch main && git merge --ff-only origin/research/phase-43-intrinsic-discovery-release && git push origin main` (after step 4 so that the ref exists). The local `main` first needs `git merge --ff-only origin/main`.
8. ☐ **Record the new `main` SHA:** `git rev-parse origin/main`. This is the "merge commit" pin for links to files other than the PDFs ([`publication-batch.md`](publication-batch.md) §5, item 6).

**After the merge: Pages and the glossary**

9. ☐ **Watch the workflow.** `gh run list --workflow pages.yml --limit 3`, or the Actions tab: `Research site` must show `build`, `deploy` and `verify-live` all green for the new `main` SHA. If `deploy` fails with a Pages error, the owner enables **Settings → Pages → Build and deployment → Source: GitHub Actions** (it has been working since PR #2) and re-runs the workflow.
10. ☐ **Check the live pages** (a browser or `curl -s -o /dev/null -w "%{http_code}"`): <https://eldernos.github.io/MathematicsResearch/> (200), <https://eldernos.github.io/MathematicsResearch/glossary/> (**200**, with a term list; the search box needs `glossary.js`), <https://eldernos.github.io/MathematicsResearch/tools/> (200). Today the last two return 404.
11. ☐ **Run the live checker locally** against the new SHA: `python -B scripts/check_live.py --retries 4 --expect-commit <new main SHA>`. Without `--no-alphaxiv` it also fetches the four alphaXiv records and compares titles and PDF digests; alphaXiv serves a 403 to bots, so a failure there is read by hand. A differing licence on a record is a warning for the owner to settle on alphaXiv.
12. ☐ **Spot-check a PDF on the site.** Download the paper PDF of one current manuscript from its page and compare `sha256sum` with `papers/SHA256SUMS`. `verify-live` does this for every current manuscript.
13. ☐ **Do not** create or move a `manuscripts-v*` tag as part of this merge. A new manuscripts release is a separate owner decision (manifest, `SHA256SUMS`, `RELEASES.md` and a tag together, per `docs/publishing-pipeline.md`).

## 6. Owner checklist: updating `papers/alphaxiv-records.toml` after alphaXiv accepts a paper

The file is read by `scripts/alphaxiv_publish.py`, `scripts/check_live.py`, `scripts/portal.py` and `scripts/site.py`. Its header says to add an entry **after alphaXiv accepts a submission**, and that the script refuses to resubmit a recorded version. Do not edit it earlier, and do not edit it as part of the `main` merge.

1. ☐ **Wait for acceptance.** The submission must have passed alphaXiv's screening and have a public URL. Screening is not peer review. A "pending" or "in review" status is not acceptance.
2. ☐ **Verify the live record.** Open the alphaXiv URL; check the title, abstract, byline, version label, licence and that the displayed PDF is the intended one: download it and compare `sha256sum` with the hash in [`publication-batch.md`](publication-batch.md) §2.1.
3. ☐ **Make a separate branch and an owner-approved change** (not the merge branch). Add exactly one block per accepted paper, following the template in the file's header, and nothing else:
   * **New record** (Papers A, B, C, D, E and II): `[[record]]` with `id` (the permanent manuscript number the owner assigns; the candidates have no Roman-numeral id yet, which is an owner decision), `alphaxiv = "https://www.alphaxiv.org/abs/<id as shown>"` and `versions = [{ version = "<2.0 or 1.0>", release = "<tag or commit the owner pins>", dir = "<directory>", published = "YYYY-MM-DD", route = "web form" }]`.
   * **New version of an existing record** (Paper VII v2): append to the `versions` list of the **existing** `[[record]]` with `id = "VII"`; do not add a second record and do not change its `alphaxiv` URL.
   * `route = "web form"` for a manual submission, as for the four existing records. Use the date alphaXiv shows.
4. ☐ **Check the owner decisions that the record forces:** the permanent identifiers and the `release` value for papers that are not in any release; whether the paper must first be added to `papers/manifest.toml` (the current pipeline and site read manuscripts from the manifest, and the file `papers/alphaxiv-records.toml` is keyed by the `id` in `metadata.toml`). Do not edit the manifest in the same change unless the owner approves a release.
5. ☐ **Run the gates:** `python -B scripts/portal.py check`, `python3 -B papers/check_release.py --require-all --verify-history` (and `--verify-pins` on Hail), `python -B scripts/site.py build --strict --out <scratch>`, `git diff --check`.
6. ☐ **Merge** by the owner's usual route, then repeat §5 steps 9 to 11 (the Pages workflow picks up the new record; `check_live.py` without `--no-alphaxiv` compares the record's title and PDF digest).
7. ☐ **If alphaXiv rejects or withdraws a paper,** record nothing. If a paper is later revised, add a new `versions` entry; never edit an existing version entry.

## 7. Limits of this checklist

* It describes `ea74ba4`. It does not cover later commits on the release branch.
* No GitHub setting (branch protection, required checks, Pages source, environment reviewers) was read except the public Actions history. The owner's own settings decide whether Option A or B is allowed.
* `scripts/verify.sh` (Lean build, axiom audit, `leanchecker`, the 433-test suite), `Audit.lean` and `scripts/readme_theorems.lean` were **not** run for this note; no Lean statement changed since `20df915`, so `lake build` is not required for this change set, and the declaration directory in the README is untouched by it.
* A copy of a git bundle of this commit was placed on the owner's Hail build host and deleted after `check_release.py --verify-pins` ran. Network use was otherwise read-only (`git ls-remote`, `gh run list`, three GETs of public pages).
