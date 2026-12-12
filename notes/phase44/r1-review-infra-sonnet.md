# Phase 44 R1 review: dependency-aware verification infrastructure

Reviewer: `P44-Infra-Review-Sonnet` (Claude Sonnet 5.5)
Target: `04f4050` "Phase 44: add dependency-aware verification tiers" (worktree branched from `research/phase-44-dependency-aware-verification`)
Files audited: `scripts/verification/{__init__,cache,graph,planner,runner}.py`, `scripts/verify_tiers.py`, `scripts/verify.sh`, `scripts/test_verification_tiers.py`, `.gitignore`.

> **Cross-provider AI review is not independent human peer review.** This is one model's adversarial reading plus a handful of mechanical experiments. It does not replace human review of the soundness argument.

## Verdict

**The `full` tier, which is what `scripts/verify.sh` runs by default, is sound and no weaker than the pre-`04f4050` gate.** I found no Critical defect (nothing that can make the release gate pass a corrupt kernel replay, a non-allowlisted axiom, or a skipped legacy check).

**The `dev` and `integration` tiers are not yet sound enough to be used as a merge gate.** There are five Moderate selection/cache-soundness gaps (M1–M5) where an input change can silently skip the check that guards it. Each has a small drop-in fix below. Until M1, M2 and M3 are fixed, any "integration passed" claim should be read as advisory, with `full` as the only authoritative result.

| Severity | Count | IDs |
|---|---|---|
| Critical | 0 | none |
| Moderate | 8 | M1–M8 |
| Minor | 11 | N1–N11 |

## What I ran

| Command | Result |
|---|---|
| `python -B -m unittest scripts/test_verification_tiers.py` | 10 tests OK (2.6 s). Also OK under `unittest discover -s scripts -p test_verification_tiers.py`, the gate's own mode. |
| `python -B scripts/verify_tiers.py manifest` | OK, 16 s. 302 library modules, 317 Lean sources, 342 Python sources, 32 tests, 234 phase verifiers (2 core, 232 optional), 13 manuscript verifiers, no stray modules. |
| `run --tier full --dry-run --json` | 338 checks, 0 duplicates, 303 `lean:replay:*` (302 modules plus root), 8 `lean-paper`, 21 `python`, build, audit, index, localized-joint, coverage, unittest. `cache_read` false everywhere. `fallback_triggered` false. |
| Mutation plans on a `git archive` copy of the tree (deleted/renamed/new `.lean`, `.py`, `.sh`, `.toml`, `.md`, workflow, stray module) | Results quoted in the findings. |
| Hail (`ssh hail`), toolchain `v4.36.0`, read-only against `~/phase36-gate/.lake`: CLI `leanchecker` vs `#eval replayFromImports`, exit codes, corrupt `.olean`, probe cross-check, max RSS | See section 1 and finding M6. Hail is shared with other agents, so I ran only small single-module probes and did not run `Audit.lean` or `lake build` there. |

## 1. Kernel replay equivalence

Verified equivalent: **yes, for the invariant checked per module.**

Evidence from the toolchain source (`~/.elan/toolchains/leanprover--lean4---v4.36.0/src/lean/LeanChecker.lean`):

- The `leanchecker` CLI (`checkOlean`) selects every `.olean` on the search path whose module name has the argument as a name-prefix, then calls `replayFromImports m` on each. Without `--fresh` that is the whole check. `runner.py` via `planner._replay` (`planner.py:194-199`) calls the same `replayFromImports` function directly for exactly one module at a time, using `import LeanChecker` and `#eval`. The old script called the CLI once per source file plus one explicit `#eval` for the root, so the per-module semantics are identical.
- Corrupt-input behaviour on Hail was identical for both paths: missing module gives exit 1 for the stdin path and the CLI alike. Random byte flips in a one-theorem `.olean` gave the same result in both paths (three flips in non-constant regions passed in both; one flip near the end segfaulted in both, exit 139). A passing flip in a non-semantic region is expected: replay validates constants, not every byte. There is no loophole peculiar to the new path.
- Coverage: the `full` plan has `lean:replay:NormalityChecker` plus 302 `lean:replay:NormalityChecker.*`, matching `find NormalityChecker -name '*.lean'` = 302 files and the root. Any stray library module is caught by `lean:source-coverage` (`planner.py:157`, `runner.py:66-69`), which is the old script's `leanchecker` "no oleans" failure moved earlier.
- Every plan check that fails with a non-zero exit is reported as failed (`runner.py:79-80`) and blocks dependants (`runner.py:112-116`).

Residual notes (not defects): replay checks `.olean` constants against the kernel, not the source; it equals the old gate's assurance. Receipts attest source plus toolchain, not the bytes of `.lake/build` (see N6).

### Legacy `verify.sh` check inventory (full tier)

Every legacy command is present and executed fresh, in the same environment:

| Legacy command | New check |
|---|---|
| `unittest discover -s scripts -p 'test_*.py'` | `python:unittest` (same argv) |
| `lake build` | `lean:build` (`lake build`, no targets) |
| `lake env lean Audit.lean` | `lean:audit` (`axioms-full`, stricter, see section 2) |
| `lake env lean scripts/test_localized_joint.lean` | `lean:localized-joint` |
| `papers/NN-*/check.sh` / `Check.lean` / `check.lean` precedence | `papers:lean:papers/NN-*` (8 checks; both `check.sh` are mode 100755 with `#!/usr/bin/env bash`, so `bash check.sh` equals direct exec) |
| `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` | `lean:theorem-index` (env override applied after `os.environ`, `runner.py:76`) |
| `portal.py check --strict` | `docs:portal` |
| `check_citation.py` | `docs:citation` |
| `site.py bib --check` | `docs:bib` |
| `site.py build --strict --out $(mktemp -d)` | `docs:site` (temp dir, cleaned) |
| `leanchecker` per module + root `replayFromImports` | `lean:replay:*` (303) |

Added by `04f4050` that the old gate did not run: `docs:tools-doc`, `docs:glossary-doc` (both subcommands exist in `site.py:644-647`), `docs:barriers`, `docs:inventory`, `papers:release` (`--require-all --verify-history --verify-pins`), 13 `papers:python:*` verifiers, any extra `scripts/*.lean`, and `lean:source-coverage`. These can only make the gate stricter, but they are new CI failure modes (see M7).

Run-order and failure semantics are stricter than before in one respect (all independent checks run and are reported rather than aborting at the first failure) and equal in the other (exit status 1 on any failure, `verify_tiers.py:157`).

## 2. Axiom restrictions

`full`: `execute_check` runs `lake env lean Audit.lean`, requires exit 0, then `validate_axiom_output(mode="axioms-full")` (`runner.py:79-82`).

- The allowlist is exactly `{propext, Classical.choice, Quot.sound}` (`runner.py:19`), the same set as `Audit.lean`'s `permitted`.
- The validator fails closed in the cases I tried: `sorryAx`, `Lean.ofReduceBool`, `trustCompiler` (explicit regex, `runner.py:20`), `Lean.ofReduceNat` (rejected by the allowlist even though it is not in the forbidden regex), and any custom axiom. Missing `Auditing N public declarations.` or `…private or internal ArithmeticOptimization…` lines, or a sweep whose count differs from public + private, are rejected (`runner.py:39-42`). This is stricter than the legacy gate, where `#print axioms` lines never affected the exit code and only the final sweep `throwError` did.

`dev`: for each changed library module, `lean:axioms:<module>` runs `_AXIOM_PROBE` (`planner.py:22-39`): `import all <module>`, then `collectAxioms` over every constant whose defining module is that module, `throwError` on any axiom outside the same allowlist, and a completion line checked by `runner.py:43`.

- This is a **superset** of `Audit.lean` for that module: `Audit.lean` audits theorems in all `NormalityChecker` modules and definitions only in `ArithmeticOptimization`/`ArithmeticSynthesis`; the probe audits every constant including definitions, private and internal declarations, instances, and auxiliary declarations.
- On Hail the probe's count equals `moduleData.constNames.size` for three modules (4, 39, 23), so it is not vacuous in practice.
- Weakening risks: dev audits only the changed module (M4) and the "completion" check does not require a non-zero count (N1).

## 3. Dependency graph and reverse-import closure

Strengths (tested):

- Lean header parsing (`graph.py:45-76`) handles nested block comments, `--` comments, doc comments, `module`/`prelude`/`public`/`private`/`meta`/`import all`, multi-line `import`, «quoted» components, and ignores `import` text inside `def` bodies or strings. I also confirmed `/-! … -/`, `/-- … -/` between imports and comment-then-import on one line.
- Transitive reverse closure is computed over the full `lean` graph including `Audit`, `scripts.*` and `papers.*` (the Basic module has 287 dependents; a diamond is covered by the unit test).
- Deletion and rename are conservative: any changed `.lean`/`.py`/`.sh`/`.toml`/other path not present in the current graph produces `Unmapped changed input` and falls back to `full` (deleted `NormalityChecker/*.lean`, renamed scripts, `Makefile`, `LICENSE`, `requirements.txt`, `papers/build.sh`, new `scripts/*.sh`/`*.toml` all verified).
- A new unimported `NormalityChecker/ZStray.lean` selects `lean:source-coverage`, which fails with the module name.
- Python AST parsing resolves absolute, relative, sibling, package-`__init__` and `sys.path` (`scripts`) imports, including imports inside functions, plus literal `*.py` path strings for `subprocess`/`spec_from_file_location` (`graph.py:188-194`). `portal.py → figures/build.py`, `site.py → {portal, site_glossary, site_pages, site_theme}`, `test_site.py → {portal, research_tools, site}` and the `fig_*` fan-out are in the manifest.

Defects:

### M1 (Moderate) Registry-guard tests are skipped in dev/integration

`planner.py:231-235`: when a data file or a doc changes, only five hard-coded tests are added (`test_portal`, `test_site`, `test_benchmarks`, `test_citation`, `test_alphaxiv_publish`). I confirmed with the planner that changing `docs/registry/GF.toml`, `docs/benchmarks/classical-constants.toml`, `docs/research-objectives.md`, `notes/phase28/publication-ledger.md` or `papers/11-generating-functions-digits/paper.tex` selects exactly those five. But other tests read those files directly (grep): `GF.toml` is read by `test_phase21…29_corrections` (8 modules), `classical-constants` by 5, `arithmetic-families` by `test_phase24/26`, `CC.toml` by `test_phase26`, `publication-ledger` by `test_phase29`, `paper.tex` by `test_phase22`, `research-objectives.md` by `test_phase24`. These are the tests that pin registry and benchmark conclusions (`AGENTS.md` forbids silent benchmark-status changes), and the planner would not run them. The `python:unittest` receipt key also lists only the selected tests as sources, so a "pass" receipt does not cover them.

Fix (drop-in, `planner.py:233-235`):

```python
    if changed & shared_data or any(_is_doc(path) for path in changed):
        # Tests read registry, benchmark, ledger and paper files directly; an
        # allowlist is unsound. Select every test module.
        selected_tests |= set(graph.tests)
```

(If runtime matters, replace by an AST scan for string constants that name an artifact path or basename, but the unconditional form is the only one that is obviously sound.)

### M2 (Moderate) `CONTRIBUTING.md` and other root docs are not inputs of `docs:portal`

`scripts/portal.py:1396` reads `README.md` **and `CONTRIBUTING.md`**; `ARTIFACT_PATTERNS["documentation"]` (`graph.py:24`) includes only `README.md`. Verified: `CONTRIBUTING.md` is absent from the `docs:portal` payload, and a dev plan for a changed `CONTRIBUTING.md` (also `AGENTS.md`, `LICENSE-MANUSCRIPTS.md`) selects **only** `python:unittest`; `docs:portal` is neither selected nor key-invalidated, so a stale `docs:portal` receipt is reused after a link/anchor/math edit to `CONTRIBUTING.md`. `_is_doc` classifies it as a document so there is no fallback.

Fix (`graph.py:24`):

```python
    "documentation": ("docs/**/*", "*.md", "LICENSES/**/*", "notes/**/*.md", ".github/**/*.md"),
```

and add a test: a dev plan for `CONTRIBUTING.md` must contain `docs:portal`.

### M3 (Moderate) Non-literal dynamic imports are missed

`graph.py:188-194` follows only string constants that end in `.py`. Verified miss: `scripts/phase17_classical_approximants.py:541` does `importlib.import_module("phase16_adaptive_log")`; the manifest has `direct_imports: []` for phase17, so editing `scripts/phase16_adaptive_log.py` selects only `python:verifier:…phase16…` and never the phase17 verifier, and the phase17 receipt key does not hash phase16 (stale-receipt reuse). My string-constant scan for repo-module stems finds three further real references that are not edges: `test_arithmetic_integration.py:43` (reads `phase43_intrinsic_transfer_sol.py`/`phase43_wildcard_sonnet.py` source via `ast`), and one false positive (`phase38_validate_inventory.py:37`, a category label). `exec(compile(...))` of other scripts (`phase39_s0_audit_*`) is currently caught only because they also import a sibling.

Fix (add to the `ast.Constant` branch of `_python_imports`, `graph.py:188`):

```python
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                if re.fullmatch(r"[\w./-]+\.py", node.value):
                    ...existing...
                elif re.fullmatch(r"[A-Za-z_]\w*(?:\.\w+)*", node.value):
                    # import_module("x.y"), __import__, and tests that read module source by name.
                    for base in search:
                        add((*base, *node.value.split(".")))
```

This only ever adds an edge to a repository file that exists, so it over-approximates safely. Add the phase17 case as a unit test. As a belt-and-braces measure, make every `python:verifier:*` key include a hash of all `scripts/**/*.py` (cost: any script edit re-runs optional verifiers, which are already `--include-verifiers`-only).

### M4 (Moderate) `dev` does not build, replay or audit reverse-closure dependents, though the report lists them

`planner.py:285-297` (integration only) is the sole place `affected_library` is used. In `dev`, `lean_reverse_closure` is printed in the report (`planner.py:366`) but only `changed_lean & published` get a replay and an axiom probe (`planner.py:298-306`), and `lake build` targets are the changed modules (plus whatever selected consumers import). Consequences, all verified on the plan for `NormalityChecker/Basic.lean` (287 dependents): dev runs 1 replay + 1 probe; no dependant is rebuilt, so an API break in a downstream module is invisible in dev; and a downstream module that inherits `Lean.ofReduceBool` through an unchanged macro/tactic defined in the changed module is not audited (the changed module's constants are clean, the dependants' are not). This is a legitimate "fast loop" trade-off, but (a) the report must not imply coverage, and (b) the assignment asks for zero weakening of axiom restrictions, which `dev` cannot claim.

Fix: keep `dev` as is but (1) add `"dev_scope_note": "reverse-closure dependents are not built, replayed or audited in dev; use --tier integration"` to the report and Markdown when `effective == "dev"` and `lean_reverse_closure` is non-empty, (2) never use `dev` output as a gate in documentation or CI (`docs/verification.md`), and (3) optionally add a `--with-dependents` switch that requests `lake build` for `affected_library`'s direct dependents.

### M5 (Moderate) Only `lean.yml` is a global trigger, not `.github/workflows/*`

`graph.py:17` lists `.github/workflows/lean.yml` only. The assignment fallback list says `.github/workflows/*`. Verified: a changed `manuscripts.yml`, `pages.yml` or `alphaxiv.yml` stays in `dev` and selects docs checks. The `ARTIFACT_PATTERNS["workflows"]` group makes them hash inputs, but the verification contract (what CI runs) can change without a conservative re-run.

Fix (`graph.py:17-18`):

```python
GLOBAL_FILES = frozenset((*TOOLCHAIN_FILES, "Audit.lean", "scripts/verify.sh", "scripts/verify_tiers.py",
                          "scripts/readme_theorems.lean", ".gitattributes", ".gitignore"))
GLOBAL_PREFIXES = ("scripts/verification/", ".github/workflows/")
```

(`manifest` emits `prefixes` from the tuple, so the export updates itself.)

### M6 (Moderate) `--jobs` default has no memory guard and no per-check timeout

`verify_tiers.py:20` and `verify.sh:17` use 4 jobs everywhere. Measured on Hail (old tree, `v4.36.0`): `#eval replayFromImports` max RSS is **3.7 GB** (`NormalityChecker.Distribution`) and **4.8 GB** (root), most of it file-backed mmap of Mathlib `.olean`. Four concurrent replays plus the first wave (lake build runs concurrently with `unittest`, `docs:site`, `papers:python:*`) can reach 15–19 GB of *nominal* RSS on an `ubuntu-latest` runner (4 vCPU, 16 GiB). Shared pages make real use lower, but I could not measure peak on Actions and I did not run `Audit.lean` (its `env.constants.toList` sweep is the heaviest single process; the old gate ran it alone). On Hail (16 vCPU, ~24 GiB available) four jobs is safe but leaves the box mostly idle. `subprocess.run` (`runner.py:76`) has no `timeout=`, so one hung Lean or Python check hangs the whole run until the 6-hour Actions limit.

Fix:

```python
# verify_tiers.py
def _default_jobs():
    cpus = os.cpu_count() or 1
    try:
        mem_gib = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_AVPHYS_PAGES") / 2**30
    except (ValueError, OSError, AttributeError):
        mem_gib = 4 * 6
    return max(1, min(4, cpus, int(mem_gib // 6)))
```

Run `Audit.lean` (and optionally `lean:replay:NormalityChecker`) as an exclusive resource (do not start other checks while it runs), add `timeout=check.timeout` (e.g. 3600 s for Lean, 900 s for Python) to `subprocess.run`, and record `/usr/bin/time -v` max RSS per check in the timing report. Document `VERIFY_JOBS=8` as a Hail setting.

### M7 (Moderate, unverified) New CI failure modes were not exercised on GitHub Actions

`verify.sh:5-18` adds `git fetch --unshallow --tags origin` and a `sudo -n apt-get update/install poppler-utils` step that did not exist at `HEAD~1`, and the full gate now runs `papers:release --verify-history --verify-pins`, `docs:barriers`, `docs:inventory` and 13 paper verifiers that the previous Actions run (Phase 43 receipt) did not. The commit message and tests do not record an Actions run. These steps need network and a writable apt on `ubuntu-latest`; `pdfinfo` presence is also hashed into receipt keys. Run `lean.yml` on a PR before claiming parity, and make the apt step `|| true`-free but conditional on `pdfinfo` absence (already done) plus an explicit failure message.

### M8 (Moderate) `--include-verifiers` and optional external dependencies (Phase 18 NumPy)

`python:verifier:*` checks run `python -B <script>` with no dependency preflight. `scripts/phase18_review_algebra.py:143` imports `numpy` unconditionally inside `check_gauss_sums()`; with `numpy` blocked I reproduced `ModuleNotFoundError: import of numpy halted` after the first sections printed. On a numpy-less host (the stock Actions runner) the verifier reports `fail … command exited with status 1`, indistinguishable from a mathematical failure, and numpy's version is not hashed into the receipt key. Other scripts mention numpy/mpmath/sympy but guard them with `try/except` (`phase26`, `phase36`, `phase37`), and `papers/09-erdos-borwein-note/crosscheck.py` imports numpy at top level but is correctly not a selected verifier.

Recommended clean handling: a small registry in `graph.py`

```python
EXTERNAL_REQUIREMENTS = {"scripts/phase18_review_algebra.py": ("numpy",)}
```

and in `planner._fixed_checks`/`runner.execute_check`: if any required distribution is missing (`importlib.util.find_spec`), emit `status: "skipped"`, reason `requires numpy (not installed)` (never a receipt, and non-fatal only for `--include-verifiers` unless `--require-external` is set); when present, hash `importlib.metadata.version(name)` into `check.env`/payload. Keep stdlib-only exact verifiers as the default `--include-verifiers` set, and put numpy-dependent ones behind `--include-external-verifiers`.

## 4. Cache soundness

What is hashed (`cache.py:113-126`): schema version, check id/spec (kind, target, argv, env, stdin, cwd, requires), direct source bytes, the complete transitive input set, toolchain config (`lean-toolchain`, `lake-manifest.json`, `lakefile.toml` contents, `lean --version`, Python version/implementation, OS, machine), verifier files (`Audit.lean`, `scripts/readme_theorems.lean`, `scripts/verify.sh`, `scripts/verify_tiers.py`, all `scripts/verification/*.py`), a hash of selected environment variables (`PATH`, `LANG`, `TZ`, `LEAN*`, `LAKE*`, `ELAN*`, `PYTHON*`, `NORMALITY_*`, `LC_*`, `GIT_*`), and Git history for Git-sensitive checks. Missing files hash to `null`, so deleting a dependency changes the key.

Attacks that I tried and that failed (good):

- `.olean`-only satisfaction: no check consumes `.olean` as an input; a planted `.lake/build/.../Leaf.olean` leaves the replay unsatisfied (unit test confirms).
- Tampered receipts: wrong status, key, payload hash, mutated payload, boolean `schema_version`, forged timestamp, truncated JSON are all rejected (`ReceiptStore.get`, `cache.py:180-189`).
- `--tier full` never reads receipts: `cache_read = effective != "full" and …` (`planner.py:349`) and any fallback sets `effective = "full"`.
- A new transitive import (`Left.lean` gains `NewDependency`) changes the key and the unit test confirms the new file appears in `transitive_dependencies`.
- Inputs changed during execution: `fingerprints.unchanged()` and `graph.same_inventory()` re-check before any receipt or baseline is written (`runner.py:134-155`); the baseline is written only on an unchanged, clean worktree after a fully passing `full` run.
- `BUILD` reuse: the planner clears the build receipt whenever a consumer must run (`planner.py:355-359`), so a deleted `.lake/build` cannot satisfy `lake env lean` consumers.

Weaknesses (beyond M1–M3):

- N6 `.lake/packages/mathlib` state is not hashed (only the `lake-manifest.json` rev). A locally modified or different-commit Mathlib checkout with the same manifest produces the same key.
- N7 Python third-party package versions (numpy, mpmath, sympy) are not part of any key (see M8).
- N8 Receipts and the baseline are SHA-256 self-checksums with no secret (`cache.py:160-169`). They detect accident and naive edits but a local writer can recompute a valid hash. This is acceptable for a local cache directory, but the cache directory must never be restored from an untrusted CI cache; add that to `docs/verification.md`.
- N9 Receipts never expire. Content-addressing makes that sound, but add an optional `--max-receipt-age` for the baseline so a months-old green run does not anchor `integration`.

## 5. Conservative fallback and incremental reporting

Fallback triggers I exercised on `dev` (the `integration` tier takes the same path, and a missing/invalid baseline is an additional trigger):

| Trigger | Result |
|---|---|
| `lean-toolchain`, `lake-manifest.json`, `lakefile.toml` (hashed; `lean-toolchain` run explicitly) | full, "Global verification input changed" |
| `scripts/verify.sh`, `scripts/verify_tiers.py`, `scripts/verification/*`, `scripts/readme_theorems.lean`, `.github/workflows/lean.yml`, `.gitattributes`, `.gitignore` | full |
| `Audit.lean` | `dev`: runs `lean:audit` only (not a fallback, by design); `integration`: full (unit test) |
| unknown `.py`, `.sh`, `.toml`, `.lean`, `Makefile`, `LICENSE`, `requirements.txt`, `papers/build.sh` | full, "Unmapped changed input" |
| deleted/renamed `.lean` or `.py` | full |
| missing baseline (`integration`) | full, "No trusted full-gate baseline receipt is available" |
| baseline toolchain/verifier fingerprint mismatch, unresolvable commit/tree, unresolvable explicit `--base` | full (unit test) |
| `.github/workflows/{manuscripts,pages,alphaxiv}.yml` | **not a fallback** (M5) |

Report completeness: the JSON report always carries `baseline`, `changed_files`, `lean_reverse_closure`, `fallback_triggered`/`fallback_reasons`, `eliminated_duplicates`, `reused_receipts` (with key prefix, baseline commit, timestamp), `skipped` (every skipped check with a reason string), and `would_execute` (dry run) or `executed` (run). Plans are keyed by `check_id` in a dict, so a duplicate check cannot appear (my full plan: 338 unique ids, 0 duplicates; `request()` counts the eliminated 315 re-requests). Plans and reports in all my cases were disjoint between executed/reused/skipped.

Reporting defects:

- N3 For an explicit `--base`, the report says `baseline.source: explicit` but nothing is verified about that ref. `--tier integration --base HEAD` on a clean tree yields a green run that executed zero checks and listed 601 skipped entries. Skipped checks are labelled "no selected input affects this check", which reads as a verification claim. Add `baseline.trusted: false` and a banner "unselected checks are assumed unchanged since <ref>; no trusted baseline backs this" whenever `source != "trusted"` and `tier != "full"`.
- N4 In `dev` with no baseline the planner silently compares against `HEAD` (`planner.py:130-133`), so committed-but-never-verified work is invisible to dev. State this in the report.
- N5 The skipped list enumerates every `lean:replay:*` (hundreds of lines). Collapse by prefix: `"lean:replay:* (303 modules): no selected input affects them"`.

## 6. Test coverage

The 10 unit tests cover: Lean header parsing, diamond closure, stray detection, manifest determinism, Python transitive dependents, dev/integration/full plan shapes, warm-cache reuse, integration fallbacks, receipt invalidation (toolchain, manifest, lakefile, Audit, verifier code, Lean/Python versions, new dependency), forged/truncated receipts, a stale `.olean`, the axiom validator, and runner ordering and baseline publication. This is a good adversarial base. Missing (recommended additions):

1. A golden test that the `full` plan contains exactly the legacy command list (section 1 table) so a future refactor cannot drop a legacy check.
2. M1/M2/M3 regressions above (registry change selects every test; `CONTRIBUTING.md` selects `docs:portal`; `import_module("x")` makes an edge).
3. Runner failure paths: failed prerequisite → dependants skipped with a reason and status `fail`; `inputs_stable` false → no receipts; dirty worktree → no baseline; hung check → timeout (once M6 is fixed).
4. Workflow files other than `lean.yml` as a global trigger (M5).
5. `execute_check` on the targeted probe: output with `Verification audited 0 declarations.` must fail (N1).
6. `verify.sh` smoke test (shell, default args yield `--tier full --no-cache`; arguments are forwarded).
7. A deleted library module in `dev` falls back to full (already behaves correctly, but untested).

## Minor findings

- **N1** `runner.py:43`: the targeted-audit completion regex accepts `Verification audited 0 declarations.` A probe that matched no constants would pass vacuously. Require `count > 0` and compare against the module's `constNames` size (the probe can print both and the validator can require equality): `logInfo m!"Verification audited {count} of {env.header.moduleData[i]!.constNames.size} declarations."`.
- **N2** `runner.py:33-38`: `depends on axioms: […]` lines that do not match `_AXIOM_LIST` (for example an axiom name containing `[`) are silently ignored in the non-sweep section. Count occurrences of the literal `depends on` and fail if any is unparsed. The sweep section is already count-checked, so the realistic exposure is nil.
- **N6, N7, N8, N9, N3, N4, N5** are listed in sections 4 and 5.
- **N10** `verify_tiers.py:47`: `--jobs` default is the raw `VERIFY_JOBS` string; argparse applies `type=` to string defaults, so `VERIFY_JOBS=abc` and `=0` exit with a clear usage error (verified). Fine, but document it.
- **N11** `planner.py:176-180` runs a `check.sh` even if it is not executable; the old script skipped a non-executable `check.sh` and fell through to `Check.lean`. Both existing `check.sh` are executable, so there is no current difference; keep the new behaviour but note it. Also the full gate excludes the 232 optional phase verifiers by default; the name "full" may mislead, so print "232 optional verifiers not run (use --include-verifiers)" in the full report.
- Non-issue checked: `import A.2D` (numeric-leading component) stops the lexer (`lean_imports("import A.2D\nimport B")` returns `{A}`), but that is not valid Lean without «», and the repository uses «» for such names.

## Recommended fix order

1. M1, M2, M3, M5 (each a few lines plus a test).
2. M6 (memory-aware default jobs, exclusive `Audit.lean`, per-check timeout) and M8 (external-requirement registry), then run `lean.yml` on Actions to close M7.
3. M4 documentation/report note; N1; N3–N5 reporting.
4. Add the golden legacy-plan test and the runner failure-path tests.

## Evidence limits

- No `lake build`, `Audit.lean` or full `scripts/verify.sh` run was performed in this review, and I did not run the 232 optional verifiers. The Hail experiments used an older built tree (`~/phase36-gate`, same toolchain `v4.36.0`) and small throwaway modules in `/tmp`, removed afterwards.
- The Actions memory estimate in M6 is derived from Hail RSS numbers, not measured on a hosted runner.
- This review is cross-provider model review only; it is not independent human peer review and does not change any evidence label in the repository.
