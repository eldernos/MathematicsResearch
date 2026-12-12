# Phase 44 dependency-aware verification

**Cross-provider AI review is not independent human peer review.**

## Architecture

The [graph](../../scripts/verification/graph.py) reads Lean import headers and resolves Python imports and literal module names to repository sources. It also inventories registries, benchmarks, documentation, workflows, figures, manuscript sources and test fixtures. The [planner](../../scripts/verification/planner.py) uses Git changes and the graph to select checks and their prerequisites. The [runner](../../scripts/verification/runner.py) executes this directed acyclic graph with a memory-aware worker limit, reports failures and skips, and publishes receipts for successful checks when inputs are stable.

A dev run schedules replays and targeted axiom probes for changed library modules. Each probe reports how many declarations it audited against the imported module's declaration count. The audit accepts only `propext`, `Classical.choice` and `Quot.sound`, and requires a complete, nonempty targeted sweep and parseable axiom dependency messages. Integration schedules reverse dependents and their upstream dependencies, plus the root replay and full audit when library Lean inputs change. Full runs the release checks with receipt reads disabled. [Verification guide](../../docs/verification.md) · [Infrastructure review](r1-review-infra-sonnet.md)

## Dependency manifest

The manifest records paths, direct and transitive imports, reverse dependents, artifact groups, external requirements and conservative fallback triggers. It inventories **302** library modules, **317** Lean sources, **342** Python sources, **32** unit-test modules, **234** phase verifiers (2 core and 232 optional) and **13** manuscript verifiers, including the release verifier. There are **zero** stray library modules. The graph has **1,024** direct Lean import edges, **686** of them to repository modules, and **321** direct Python dependency edges.

The manifest SHA-256 is `e4060c3c2b2a487c64557f6f671e3320cf7fc99c9fd6ac42d36ee45cb3e6a38b`. The digest covers canonical JSON with the digest field omitted. The manifest inventories paths and dependencies. Per-check keys separately hash file contents.

## Duplicate-work audit

The default full plan has 338 distinct check IDs. Unit tests run in one discovery process, and the planner consolidates Lean build requests into one `lake build`. Each replay passes one module to Lean's `replayFromImports`. The legacy gate's prefix selection could replay children again when a module was also a prefix. Full schedules 303 exact replays (302 library modules and the aggregate root), 8 numbered-manuscript Lean checks, the source-coverage check, the full axiom audit, the declaration-index check, the localized-joint check and 21 Python checks in addition to the discovery and build steps. The planner counts 315 duplicate requests for checks already in the full DAG. The full axiom audit and root replay run exclusively.

Registry, benchmark, paper and other shared documentation changes select all unit-test modules. Root Markdown files are portal inputs alongside the documentation and license directories. Python module-name strings such as `phase16_adaptive_log` connect import-by-name consumers to their source files. These edges affect selection and receipt keys.

## Cache keys and baseline trust

The [receipt implementation](../../scripts/verification/cache.py) hashes canonical JSON with the schema, check ID and kind, target, command, working directory, explicit environment, stdin, prerequisites, timeout and exclusivity. It includes hashes of direct and transitive files, Lean and Python versions, platform, toolchain configuration, verifier implementation and selected process-environment variables. Git-sensitive checks also include the current commit, tags, shallow history marker and resolved `pdfinfo` fingerprint. Declared external requirements contribute their installed distribution versions. The Phase 18 algebra verifier requires NumPy. Missing declared packages are reported as skips and produce no pass receipt. With `--require-external`, they fail the run.

A receipt is a local claim about a prior successful check with the same key. If a Lean consumer must run, the runner invokes Lake to provide current outputs even if a build receipt exists. Rechecking source hashes and inventories before publication detects input changes during the run. A trusted baseline requires an explicitly requested full pass on an unchanged, clean Git worktree. Integration verifies the baseline's commit and tree and compares the toolchain and verifier fingerprints. A dirty worktree with stable inputs can produce individual receipts for a warm repeat. Keep `.verification-cache/` local and never restore it from an untrusted CI cache. The pinned Mathlib revision comes from the manifest. Keep the local Mathlib checkout at that revision when relying on receipts.

## Conservative fallback

| Change or baseline state | Dev | Integration |
| --- | --- | --- |
| Lean toolchain or Lake configuration, verification scripts, declaration-index script, Git attributes or ignore file, any workflow file | Full | Full |
| Direct edit to `Audit.lean` | Full axiom audit | Full |
| Unmapped input or deleted or renamed Lean or Python source | Full | Full |
| Explicit base cannot resolve | Full | Full |
| Missing or incompatible baseline with no explicit base | Compare with `HEAD` and show advisory | Full |
| Baseline older than `--max-baseline-age-days N`, or explicit base combined with that age limit | Age option applies to integration | Full |
| Resolved explicit base without age limit | Advisory comparison | Advisory comparison |

## Commands

```sh
python3 -B scripts/verify_tiers.py plan --tier dev --json
python3 -B scripts/verify_tiers.py run --tier dev --base HEAD
python3 -B scripts/verify_tiers.py run --tier integration --max-baseline-age-days 7
python3 -B scripts/verify_tiers.py run --tier full --no-cache
python3 -B scripts/verify_tiers.py manifest --out /tmp/phase44-manifest.json
python3 -B scripts/verify_tiers.py cache-status
python3 -B scripts/verify_tiers.py cache-clear
scripts/verify.sh
VERIFY_JOBS=8 scripts/verify.sh
```

## Hail benchmarks

On 2026-12-03, Hail ran Lean v4.36.0 and Python 3.14.4 on a shared Linux x86-64 host with 16 logical CPUs. The clean throwaway clone reused compiled Lake dependencies and started each full-gate trial with an empty receipt cache. GNU `time` measured command wall time, including planning, reporting and receipt writes. The full gate used four workers when `VERIFY_JOBS` was unset.

The dev trials used a trailing blank-line edit to `NormalityChecker/IntrinsicDiscovery.lean`, an explicit comparison against `HEAD` and a dedicated receipt cache. The integration trial used a trailing blank-line edit to `NormalityChecker/ArithmeticOptimization.lean` and the preceding full run's trusted receipt. It replayed `ArithmeticOptimization`, its dependent `IntrinsicDiscovery` and the aggregate root, and ran the full axiom and declaration-index audits. The 47 reusable checks were upstream replays.

| Hail trial | Workers | Wall time (s) | Executed checks | Reused receipts |
| --- | ---: | ---: | ---: | ---: |
| Dev, cold | 4 | 23.19 | 10 | 0 |
| Dev, warm repeat | 4 | 3.95 | 0 | 10 |
| Integration, trusted baseline | 4 | 83.58 | 13 | 47 |
| Full `scripts/verify.sh`, memory-aware default | 4 | 450.12 | 338 | 0 |
| Full `scripts/verify.sh`, `VERIFY_JOBS=4` | 4 | 412.60 | 338 | 0 |

The default trial ran on Hail snapshot `4496dd4`. The remaining trials in the table ran on normalized snapshot `0bf161a`, which includes the Windows manuscript-path correction and Linux process-group timeout cleanup. Both snapshots produced the same manifest digest.

The historical sequential gate took about 37 minutes. The recorded Phase 39 hosted workflow window was 36 minutes 43 seconds, including CI setup on a different host and revision. The Hail full runs took 7 minutes 30.12 seconds and 6 minutes 52.60 seconds. [Phase 39 verification receipt](../phase39/verification.md#3-github-actions-ci-correspondence)

Hail's standalone discovery suite passed 496 tests in 49.717 seconds, and the strict portal check passed with zero errors and warnings. A live timeout smoke test verified that the runner terminated a spawned child when its parent check timed out.
