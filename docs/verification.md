# Verification and reproducibility

Everything in the repository that claims to be verified can be re-checked from a clean clone with one script. This page lists what the script does, how to run each step alone, and how to cite an exact version.

## Toolchain

| Component | Version | Where it is fixed |
| --- | --- | --- |
| Lean | v4.36.0 | [lean-toolchain](../lean-toolchain) |
| Mathlib | v4.36.0 (exact commit in the manifest) | [lakefile.toml](../lakefile.toml), [lake-manifest.json](../lake-manifest.json) |
| Python | 3.11 or later, standard library only | exact-arithmetic tests, figures, documentation checks |
| LaTeX | latexmk with pdfLaTeX | manuscripts only, [papers/build.sh](../papers/build.sh) |

## Build units

The library is also declared as seven Lake libraries, listed in [lean-units.toml](data/lean-units.toml). Each module belongs to exactly one unit, so `lake build NormalityStoneham` builds the Stoneham modules and the core they import, and nothing else. `NormalityChecker` remains the union: `lake build` and `import NormalityChecker` are unchanged, and no module or declaration was renamed.

| Unit | Modules | Contents | Clean build on Hail |
| --- | --- | --- | --- |
| `NormalityCore` | 124 | Modules used by results of two or more registry families | 139 s |
| `NormalityStoneham` | 64 | Family ST, manuscript I | 93 s after the core |
| `NormalityLogSeries` | 18 | Families LS and MW, manuscript II | 17 s after the core |
| `NormalityResonance` | 10 | Families CR, DS and AC, manuscripts III and IV | 10 s after the core |
| `NormalityClassical` | 39 | Family CC, manuscript V | 40 s after the core |
| `NormalityGeneral` | 106 | Families GF, SY and OP | 1,507 s after the units above |
| `NormalitySupplement` | 18 | Modules that no registered result uses yet | 16 s after the units it imports |

Timings are from Phase 77 on Hail (16 cores, Mathlib from the cache), building the units in the order shown from an empty project build directory. A clean build of the whole library took 1,728 s. It is bounded by one import chain of 1,646 s, in which four `NormalityGeneral` modules take 1,227 s: `Phase54ArithmeticCertificates` (628 s), `ClassicalDigitObstructions` (255 s), `Phase55ClassicalRecurrence` (173 s) and `Phase56Quadratic2320` (171 s). Building the units does not shorten a clean build of everything; it lets work on one family build only what that family needs.

Every import between units goes into `NormalityCore`, except that `NormalitySupplement` also imports three family units. `python3 scripts/lean_units.py check` (also run by `portal.py check`) fails if a module belongs to no unit or to two, if an import crosses into a unit not listed in the importing unit's `imports`, if the unit graph has a cycle, or if `lakefile.toml` differs from the generated blocks. A new module is added to a unit in `lean-units.toml`, after which `python3 scripts/lean_units.py sync` regenerates the lakefile; `python3 scripts/lean_units.py propose` suggests a unit from the registry. A crossing import is resolved by moving a module to another unit, never by editing a proof.

### Entry modules

Each unit has an entry module named after it at the repository root ([NormalityCore.lean](../NormalityCore.lean), [NormalityStoneham.lean](../NormalityStoneham.lean) and so on) that imports every module of the unit and nothing else. `import NormalityStoneham` brings the Stoneham modules and the core into scope, and a project that requires this repository compiles only what that import needs. The README section [Using one part of the library](../README.md#using-one-part-of-the-library) gives the `require` block. The entry modules are not imported by `NormalityChecker.lean` and declare nothing, so the declaration manifest and the module replays are unchanged.

### Unit audits

[Audit.lean](../Audit.lean) remains the axiom audit of the whole library. [Audit/](../Audit) holds one audit per unit, generated from it by `python3 scripts/lean_units.py sync`. Each `#print axioms` line of Audit.lean, and each name its final sweep lists, goes to the unit whose module declares the name. The unit audits together contain every such line and name exactly once, which `lean_units.py check` (and so `portal.py check`) enforces. Each unit audit imports only its entry module, and its sweep checks every constant declared in a module of the unit, public, private or generated, against the standard axioms `propext`, `Classical.choice` and `Quot.sound`. That sweep is wider than the one in Audit.lean, which checks the public theorems of every module but the definitions and private declarations of only some modules. `python3 scripts/lean_units.py audit [UNIT ...]` builds each unit and runs its audit. Lean continuous integration runs it for all seven units after the full verification, and for the affected units on other branch pushes.

| Unit | Names listed in Audit.lean | Constants swept | Modules |
| --- | --- | --- | --- |
| `NormalityCore` | 523 | 4,812 | 124 |
| `NormalityStoneham` | 49 | 3,185 | 64 |
| `NormalityLogSeries` | 20 | 857 | 18 |
| `NormalityResonance` | 37 | 270 | 10 |
| `NormalityClassical` | 89 | 1,383 | 39 |
| `NormalityGeneral` | 504 | 21,360 | 106 |
| `NormalitySupplement` | 54 | 313 | 18 |

At the first run (Hail, Phase 77 sources, units already built) every unit audit passed, the seven together took 46 s, and the 1,695 `#print axioms` results of the unit audits were identical, line for line, to those of Audit.lean. The 1,276 listed names and 1,695 printed names of Audit.lean are divided among the units; the 32,180 swept constants include private, auxiliary and generated declarations.

### Build cache in continuous integration

The Lean workflow restores `.lake/build` from the previous run with the same toolchain and dependencies. Lake recompiles every module whose source, imports or toolchain differ from the restored trace, and the kernel replay re-checks every compiled declaration whatever its origin, so the cache saves compilation time without changing what is verified. A pull request's cache is visible only to that pull request.

## Full verification

From the repository root, with [Elan](https://github.com/leanprover/elan) installed:

```sh
export PATH="$HOME/.elan/bin:$PATH"
lake exe cache get $(sed -nE 's/^(public )?import (Mathlib\.[A-Za-z0-9_.]+)$/\2/p' NormalityChecker/*.lean NormalityChecker/Analysis/*.lean | sort -u)
scripts/verify.sh
```

The same script runs in [Lean continuous integration](../.github/workflows/lean.yml) on every pull request, on every push to `main`, on tags and on manual runs. A push to any other branch runs the quicker unit check instead: `python3 scripts/lean_units.py quick --base origin/main` builds and audits the units the branch changes since its merge base with `main`, together with every unit that imports one of them, and replays the changed modules in the kernel. A change to the toolchain, the lakefile, Audit.lean or the unit files selects every unit, and a change outside the Lean sources selects none. The full verification still runs when the branch's pull request opens or updates, before anything reaches `main`. The separate [manuscript workflow](../.github/workflows/manuscripts.yml) checks the archived PDFs and the pinned source lines embedded in them, then rebuilds the archived versions from LaTeX and compares two outputs. The Phase 33 consolidation receipt also lists the arithmetic and atlas replays, candidate manuscript checks and exact Pages deployment. [Phase 33 verification](../notes/consolidation-phase33/README.md) · [Workflow runs](https://github.com/eldernos/MathematicsResearch/actions/workflows/lean.yml)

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

The default worker limit is one per 6 GiB of available memory, capped at four and at the number of logical CPUs. Platforms without a memory reading use one worker. `VERIFY_JOBS` sets a positive integer limit and `--jobs` takes precedence. The full audit and aggregate root replay run alone. Lean commands have a one-hour timeout. Individual Python checks have 15 minutes each. The combined unittest process has 30 minutes because it runs the selected cases together. On Linux, a timeout terminates the check's process group, including children launched by Lake. Release history and manuscript pin checks need complete Git history, release tags and `pdfinfo` from Poppler. The default GitHub Actions invocation fetches missing history and installs Poppler on hosted runners when needed. On Windows, run Lean builds and verification tests that require Linux on Hail over SSH.

In incremental tiers an optional phase verifier can be selected by a source or dependency change. `--include-verifiers` includes all optional verifiers in a full run and makes the optional verifiers eligible for shared-input changes in incremental runs. A selected verifier with a missing declared package is reported as skipped and receives no pass receipt. `--require-external` makes these skips fail the run. The Phase 18 algebra verifier declares NumPy.

### Historical command-line inputs

The full historical selection retains one check ID for each phase script. Programs with a no-argument verifier still run directly. For tools requiring a checkout, job directory or packet, the [planner](../scripts/verification/planner.py) names the program and an isolated driver. The driver reconstructs bounded inputs in temporary storage and checks the arithmetic or its replay. These checks exercise the specified fixtures. They do not claim to reconstruct all earlier long searches or rely on a pre-existing research database.

The [54–56 driver](../scripts/verification/replay54.py) checks bounded stages and source pins, using the declared historical revision where required. The [57–60 driver](../scripts/verification/replay57.py) checks packet hashes before replay. For Phase 58 the recorded CRLF presentation is reconstructed in temporary storage and accepted only after a digest match. The [61–63 driver](../scripts/verification/replay61.py) uses isolated temporary homes. Use Linux with the logical CPUs required by the original Phase 63 worker. See each driver for its exact job list, minimum inputs and negative controls. The default Phase 61 replay checks the first four logarithm stages and the full carry overlap. The fifth logarithm stage is expensive. It has a 145 CPU-second cap in the original worker. The extended logarithm-anchor check resumes before that last stage and can be requested from the repository root. A limit failure is not a successful certificate.

~~~sh
REPLAY61_HEAVY=1 python3 -I -B scripts/verification/replay61.py scripts/phase61_hail_checks.py
~~~

The core proof index uses only the standard library. Optional historical experiments have additional requirements. In Phase 54, SciPy enables generating new Jensen candidates as well as checking the supplied exact witnesses. The driver states when it only verifies the existing witnesses. These searches are separate from the finite acceptance tests.

The [Phase 64 check](../scripts/verification/replay_composition.py) tests the closure generator on the actual imported logarithm modules. It checks the declaration order and the 28 [axiom records](../scripts/verification/phase64_abc.json) against the composition source and exercises missing, duplicate and unexpected-axiom controls. The fixture was extracted from a fresh [external composition](../scripts/phase64_lean_compositions/abc_composition/README.md) using the pinned OpenAI and Mathlib revisions. The portable check verifies the transcript and parser, while the linked procedure rebuilds the external proofs.

The [Phase 61 definition comparison](../scripts/phase61_lean_compositions/README.md) uses the logarithm driver supplied in this tree. Its separate full external compositions require two other projects and their respective toolchains. Comparing definitions does not replay those external proofs.

The [Phase 38 roster check](../scripts/phase38_classical_scan_sonnet.py) retains its original 50 rows and verifies the exact field transitions inherited through the Phase 72 receipt. The [regression tests](../scripts/test_classical_snapshot.py) reject a reverted transition or any additional changed status. The [Phase 45 audit](../scripts/phase45_s0_audit_sol.py) checks the Phase 44 and 45 projections separately from the expanded adapter catalogue.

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
| Declaration directory | `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` | [declarations.json](data/declarations.json), from which the [directories](theorems.md) are generated, lists exactly the public theorems and lemmas of the compiled library, at their actual source lines |
| Documentation | `python3 -B scripts/portal.py check --strict` | Registry entries name existing declarations and files; every relative link and anchor resolves; every result identifier mentioned is registered; every module has a topic; generated pages, figures and data are current |
| Kernel replay | `replayFromImports` once per library module and once on the root | The compiled declarations are re-checked by the Lean kernel, independently of the elaborator |

The axiom audit covers the theorems listed in [Audit.lean](../Audit.lean), which include every principal result. The kernel replay covers every module.

For a numbered manuscript, the gate checks for `check.sh` first, followed by `Check.lean` and `check.lean`. The gate invokes `check.sh` through Bash, so the script also runs when its executable bit is absent.

## Regenerating derived files

```sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean   # manifest and the pages derived from it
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
