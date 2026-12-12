# Verification and reproducibility

Everything in the repository that claims to be verified can be re-checked from a clean clone with one script. This page lists what the script does, how to run each step alone, and how to cite an exact version.

## Toolchain

| Component | Version | Where it is fixed |
| --- | --- | --- |
| Lean | v4.36.0 | [lean-toolchain](../lean-toolchain) |
| Mathlib | v4.36.0 (exact commit in the manifest) | [lakefile.toml](../lakefile.toml), [lake-manifest.json](../lake-manifest.json) |
| Python | 3.11 or later, standard library only | exact-arithmetic tests, figures, documentation checks |
| LaTeX | latexmk with pdfLaTeX | manuscripts only, [papers/build.sh](../papers/build.sh) |

## Full verification

From the repository root, with [Elan](https://github.com/leanprover/elan) installed:

```sh
export PATH="$HOME/.elan/bin:$PATH"
lake exe cache get $(sed -nE 's/^(public )?import (Mathlib\.[A-Za-z0-9_.]+)$/\2/p' NormalityChecker/*.lean NormalityChecker/Analysis/*.lean | sort -u)
scripts/verify.sh
```

The same script runs in [Lean continuous integration](../.github/workflows/lean.yml) on every push. The separate [manuscript workflow](../.github/workflows/manuscripts.yml) checks the archived PDFs and the pinned source lines embedded in them, then rebuilds the archived versions from LaTeX and compares two outputs. The Phase 33 consolidation receipt also lists the arithmetic and atlas replays, candidate manuscript checks and exact Pages deployment. [Phase 33 verification](../notes/consolidation-phase33/README.md) · [Workflow runs](https://github.com/eldernos/MathematicsResearch/actions/workflows/lean.yml)

## Verification tiers

- **Dev** selects checks affected by the working-tree diff. For a changed library module it requests a Lake build, exact-module kernel replay and targeted axiom audit. The report lists reverse dependents for inspection. Use integration before merging and full for releases and CI.
- **Integration** selects affected checks, builds the library when its Lean sources change, and schedules the affected reverse-import closure, the necessary upstream replays, the root replay, the full axiom audit and the theorem-index check. A compatible full-gate receipt supplies the comparison commit. An explicit `--base` gives an advisory comparison. The report identifies whether the baseline is trusted.
- **Full** runs the release gate with receipt reads disabled. It builds the library, replays every library module and the aggregate root, runs the complete axiom and theorem-index audits, discovers every unit test and checks the portal, site, manuscript statements, certificates and release metadata. The report gives the number of optional phase verifiers excluded by default.

```sh
python3 -B scripts/verify_tiers.py plan --tier dev --json
python3 -B scripts/verify_tiers.py run --tier dev
python3 -B scripts/verify_tiers.py run --tier integration --max-baseline-age-days 7
python3 -B scripts/verify_tiers.py run --tier full --no-cache
python3 -B scripts/verify_tiers.py run --tier full --include-verifiers --require-external
python3 -B scripts/verify_tiers.py manifest --out /tmp/verification-manifest.json
python3 -B scripts/verify_tiers.py cache-status
python3 -B scripts/verify_tiers.py cache-clear
scripts/verify.sh
VERIFY_JOBS=8 scripts/verify.sh
scripts/verify.sh --tier integration --dry-run --report-out /tmp/verification.md
```

`plan` and `run --dry-run` show the selected, reused and skipped checks. Use `--report-out` for the run report and `--timing-out` or `VERIFY_TIMING_OUT` for timings. A `.md` suffix selects Markdown. JSON retains individual records for large groups that text and Markdown summarize. With no arguments, the shell wrapper runs `--tier full --no-cache`. With arguments, it forwards them to `run`.

The default worker limit is one per 6 GiB of available memory, capped at four and at the number of logical CPUs. Platforms without a memory reading use one worker. `VERIFY_JOBS` sets a positive integer limit and `--jobs` takes precedence. The full audit and aggregate root replay run alone. Lean commands have a one-hour timeout and Python commands a 15-minute timeout. On Linux, a timeout terminates the check's process group, including children launched by Lake. Release history and manuscript pin checks need complete Git history, release tags and `pdfinfo` from Poppler. The default GitHub Actions invocation fetches missing history and installs Poppler on hosted runners when needed. On Windows, run Lean builds and verification tests that require Linux on Hail over SSH.

In incremental tiers an optional phase verifier can be selected by a source or dependency change. `--include-verifiers` includes all optional verifiers in a full run and makes the optional verifiers eligible for shared-input changes in incremental runs. A selected verifier with a missing declared package is reported as skipped and receives no pass receipt. `--require-external` makes these skips fail the run. The Phase 18 algebra verifier declares NumPy.

### Receipts and fallback

The local `.verification-cache/` holds content-addressed pass receipts. Keys include command and check settings, source and transitive input contents, the toolchain and verifier implementation, the relevant environment, installed versions of declared external packages and Git history for checks that need it. An existing Lean build artifact alone satisfies no replay check. Lake runs again when a selected Lean consumer needs artifacts and has no matching receipt. A documentation or shared-data edit selects all unit tests. Failures and skips receive no pass receipt, and changing inputs during a run prevents receipt publication. An explicit successful full run on an unchanged, clean Git worktree publishes the baseline.

**Never restore `.verification-cache/` from an untrusted CI cache.** Receipt checksums detect corruption. Anyone who controls the cache can recompute them.

Incremental requests fall back to a fresh full run for global verification edits, unmapped changes such as deleted or renamed Lean or Python sources, and unresolved explicit refs. Global inputs include the Lean toolchain files, verification implementation, theorem-index script, Git attributes and ignore file, and every file under `.github/workflows/`. A direct edit to `Audit.lean` selects the full audit in dev and triggers full fallback in integration. Integration without an explicit base falls back when its receipt is missing or incompatible. `--max-baseline-age-days N` additionally requires a trusted baseline at most *N* days old. Combining that age limit with an explicit base falls back to full. Dev can compare against `HEAD` when no trusted baseline is usable and reports that comparison as advisory.

The dependency manifest, cache specification and Hail measurements are recorded in the [Phase 44 verification note](../notes/phase44/dependency-aware-verification.md).

## What each step establishes

| Step | Command | What it checks |
| --- | --- | --- |
| Exact-arithmetic tests | `python3 -B -m unittest discover -s scripts -p 'test_*.py'` | The finite computations quoted in the notes, with rational arithmetic, and the portal's own checks |
| Build | `lake build` | Every module elaborates; every proof is accepted by Lean's elaborator |
| Independent paper statements | The paper-specific shell or Lean check in each numbered manuscript folder | The library theorems inhabit the public statement types in the two principal papers at the specified radix and indexing conventions |
| Axiom audit | `lake env lean Audit.lean` | The listed theorems depend only on `propext`, `Classical.choice` and `Quot.sound`; no `sorry` and no added axioms |
| Declaration directory | `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` | The README directory and [declarations.json](data/declarations.json) list exactly the public theorems and lemmas of the compiled library, at their actual source lines |
| Documentation | `python3 -B scripts/portal.py check --strict` | Registry entries name existing declarations and files; every relative link and anchor resolves; every result identifier mentioned is registered; every module has a topic; generated pages, figures and data are current |
| Kernel replay | `replayFromImports` once per library module and once on the root | The compiled declarations are re-checked by the Lean kernel, independently of the elaborator |

The axiom audit covers the theorems listed in [Audit.lean](../Audit.lean), which include every principal result. The kernel replay covers every module.

For a numbered manuscript, the gate checks for `check.sh` first, followed by `Check.lean` and `check.lean`. The gate invokes `check.sh` through Bash, so the script also runs when its executable bit is absent.

## Regenerating derived files

```sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean   # directory, manifest, derived pages
python3 scripts/portal.py build          # after editing docs/registry/*.toml or docs/data/topics.toml
python3 scripts/figures/build.py --pdf   # after editing a figure generator (PDFs need Chrome or Chromium)
python3 scripts/portal.py check --strict # also fail on links to manuscript files that are not yet committed
```

The PDF figures are printed from the light SVGs by a headless browser and are not byte-reproducible; the SVGs and data files are, and the check compares them byte for byte.

## Exact versions and permanent links

Links in the README and the indexes point to the current files, so they follow the code as it changes. A manuscript should instead cite a fixed commit.

- **Checkpoint 11**, the mathematical baseline of the manuscripts, is commit [`a09e011720bc74396a27f4cb3ce2d8a5b3ce5035`](https://github.com/eldernos/MathematicsResearch/commit/a09e011720bc74396a27f4cb3ce2d8a5b3ce5035), tagged `research-checkpoint-11`. The [result index](results.md) gives a Checkpoint 11 permalink for each registered declaration that existed then.
- For any commit, `python3 scripts/portal.py link ST-01 --commit <sha>` prints permanent links to the declarations of a result. Run it in a checkout of that commit so the line numbers match.
- Released manuscripts are tagged and archived as described in [papers/ARCHIVING.md](../papers/ARCHIVING.md).
- Earlier checkpoints are listed in the [research history](history.md).

## What verification does not establish

Lean checks that each formal statement follows from the definitions in the library. It does not check that a definition means what the prose says, that a written proof outside Lean is complete, or that a result is new. The [guide for Lean reviewers](guide-formal-review.md) lists the definitions to inspect, and results that depend on written deductions or published theorems are marked as such in the [result index](results.md).
