# Guide for contributors and agents

This page says where each kind of change goes and which checks it must pass. The rules themselves are in [AGENTS.md](../AGENTS.md) and [CONTRIBUTING.md](../CONTRIBUTING.md); the formats are in [the registry schema](registry/SCHEMA.md) and [the benchmark schema](benchmarks/SCHEMA.md). To report a mathematical error or a reference, open an issue as [CONTRIBUTING.md](../CONTRIBUTING.md) describes; nothing below is needed for that.

## Where things live

| Change | Source to edit | Generated from it |
| --- | --- | --- |
| A written proof or research note | `notes/phaseNN/` | Proof index (after a lock refresh) |
| A Lean theorem | `NormalityChecker/`, with the module in one unit of [`data/lean-units.toml`](data/lean-units.toml) | `lakefile.toml` unit libraries, [declaration manifest](data/declarations.json), [theorems by topic](theorems.md) and [by module](theorems-by-module.md) |
| A major result | `docs/registry/<FAMILY>.toml` | [Result index](results.md), [subjects](groups.md), [state of the project](state.md), constant pages, site pages |
| A subject group or its leading results | [`data/groups.toml`](data/groups.toml) | [Subjects](groups.md), [state of the project](state.md) |
| A phase | [`data/phases.toml`](data/phases.toml) | [Chronology](chronology.md), the phase card `notes/phaseNN/README.md` when the folder has no hand-written one |
| A barrier | [`atlas/barriers.toml`](atlas/barriers.toml) | [Barrier atlas](barriers.md) |
| A benchmark status or open problem | [`benchmarks/`](benchmarks) | [Constant pages](constants.md), the open-problems block of [research directions](research-directions.md) |
| An outside source | [`data/external-inputs.toml`](data/external-inputs.toml) | [External sources](external-inputs.md) |
| A figure | `scripts/figures/build.py` | `assets/figures/`, [figures](figures.md) |

## Phase folders

A phase keeps its research in `notes/phaseNN/`: an entry file (`README.md` or `Results.md`), the notes, and the scripts and expected outputs that check them, beside the notes they check. Its verification receipt is `reviews/phaseNN/Verification.md`. Phases through 65 kept their scripts in `scripts/phaseNN_*`, and Phases 66–68 kept their research in `reviews/phase66`–`reviews/phase68`, each sealed by its `SHA256SUMS` and replayed by commands that name those paths. Neither is moved: a move would break the seals or the replay commands of closed receipts. Superseded manuscript directories also stay, each with a notice naming its newest version; [the manuscript directories](../papers/DIRECTORIES.md#cleanup) list what must be updated before one is removed. The [chronology](chronology.md) records each phase's folders, and the [scripts index](../scripts/README.md) and [manuscript directories](../papers/DIRECTORIES.md) list what the folders hold.

Never edit a generated page: each begins with a note naming its sources, and `python3 scripts/portal.py check` rejects a page that differs from what its sources produce.

## Registering a result

1. Give it the next free identifier in its family. Identifiers and anchors are permanent: never renumber, reuse or delete one; withdraw a result by its status.
2. Fill the required fields of [the schema](registry/SCHEMA.md), including its subject `group` and its `quantifiers`.
3. Add a typed relation (`improves`, `specializes`, `formalizes`, `depends_on`) only where the two statements make it evident; otherwise use `related`. One relation per pair.
4. List the result, and any new Lean module, under its phase in [`data/phases.toml`](data/phases.toml).
5. Run `python3 scripts/portal.py build`, then `python3 scripts/portal.py check`.

## Evidence

Use exactly one evidence label per claim: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open` ([research objectives](research-objectives.md)). Finite digit statistics are finite measurements, never evidence of normality. A benchmark status changes only when a registered result or a named published theorem establishes it; the 50-constant roster never changes. Cross-model review is not independent human peer review, and every page that reports one says so.

## Closing a phase

1. Commit the notes, Lean modules and registry entries, then refresh the proof-index lock against that commit: `python3 scripts/refresh_proof_sources.py apply . <commit> --write`, and commit the lock.
2. After changing Lean statements: `python3 scripts/lean_units.py sync` and `check`, `lake build`, then `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`.
3. Run `scripts/verify.sh` and the full test suite, `python3 -B -m unittest discover -s scripts -p "test_*.py"`. Lean, LaTeX and the Linux test runs go to the Linux build host, not a local subsystem ([verification](verification.md)).
4. Commit the verification receipt (`notes/phaseNN/verification.md`), push the phase branch and leave `main` untouched unless a merge is requested.
