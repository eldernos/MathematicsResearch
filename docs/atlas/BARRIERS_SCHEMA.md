# Barrier atlas format

The barrier atlas is a machine-readable catalogue of rigorous mathematical limitations, impossibility theorems, counterexamples, sharp method ceilings and algebraic collapses established in the repository (plus named external limitation results clearly separated under `External input`). Each record classifies one barrier theorem into the five structural categories of [Phase 29 Track A (Section A2)](../../notes/phase29/distributional-constraint-synthesis.md#2-a2-systematic-barrier-atlas), links it to the result registry (`docs/registry/*.toml`), the expansion atlas ([expansions.toml](expansions.toml)) and the benchmark suite ([docs/benchmarks](../benchmarks/)), states its exact mathematical scope and Lean 4 formalization boundary, and records what new input would be required to bypass it.

| File | Table | Identifiers | Content |
| --- | --- | --- | --- |
| [barriers.toml](barriers.toml) | `[[barrier]]` | `BA-01`, `BA-02`, … | Systematic classification of repository and external distributional barriers |

The validator is [`scripts/phase29_constraint_synthesis.py`](../../scripts/phase29_constraint_synthesis.py). It parses the two specification tables below directly from this file, so any mismatch between this schema and `barriers.toml` causes validation to fail.

## Permanence and scope

- Identifiers are permanent. New barrier records take the next free sequential identifier `BA-NN`. A record is never deleted or renumbered; if a limitation is later bypassed by a new mechanism (for example, a rectangle cap superseded by a slanted-strip lemma), the original record remains intact and its `bypass_conditions` field records how and where the earlier mechanism was bypassed.
- The barrier atlas never changes any benchmark status in `BC-01`–`BC-50` or `BF-01`–`BF-27`. Its `benchmarks` field only points to existing benchmark identifiers.
- Evidence labels strictly follow [docs/research-objectives.md](../research-objectives.md#evidence-labels). External results — including unrefereed preprints such as Ralf Stephan's `arXiv:2610.21899` — are always labeled `External input` and explicitly state whether they are peer-reviewed and whether any claimed Lean 4 verification lives outside this repository's kernel.
- Cross-model review is not independent human peer review.

## The five barrier categories

| Category | Meaning |
| --- | --- |
| `proof_mechanism_limitation` | A specific proof method, relaxation, sieve, determinant, transducer or analytic mechanism provably stops short of a target distributional property, while the property itself may still hold or remain open. |
| `information_limitation` | A specific class of arithmetic data or observables (irrationality exponents, bounded-window statistics, denominator support, fixed-distance collisions, finite-order correlations, or computability on digit-oracle codes) is provably compatible with opposite distributional outcomes, so no method using only that data can settle the target property. |
| `transfer_counterexample` | A structural closure, invariance, monotonicity or transfer principle fails via an explicit counterexample (such as failure of multiplication/inversion closure in *K*<sub>*b*</sub>, strict inclusion *K*<sub>*b*</sub> ⊊ *K*<sub>*b*<sup>*k*</sup></sub>, nonnormality of a sum of two normal numbers, or failure of Isaac's Condition (TU)). |
| `actual_restriction` | A proved restriction on the digit distribution, denominator growth rate, rational period, carry volume, insertion ratio or analytic boundary of an explicit constant or arithmetic family. |
| `equivalence_reformulation` | An exact equivalence, algebraic collapse or dichotomy showing that a proposed stronger-looking invariant, determinant or dynamical criterion reduces to another known criterion without supplying independent distributional leverage. |

## Meta fields

The file begins with a `[meta]` table with exactly these keys.

| Key | Type | Values | Meaning |
| --- | --- | --- | --- |
| `schema_version` | `int` | `1` | Version of this format. |
| `status_as_of` | `string` | `Phase 101` | The research phase whose barrier theorems the records reflect. |
| `category_count` | `int` | `5` | Number of values of the `category` enum below. |
| `record_count` | `int` | — | Number of `[[barrier]]` tables in `barriers.toml`. |

## Record fields

Every field below is required in every `[[barrier]]` table and no extra field is permitted.

| Field | Type | Values | Meaning |
| --- | --- | --- | --- |
| `id` | `id` | — | Sequential permanent identifier `BA-01`, `BA-02`, … in file order, each exactly once. |
| `name` | `string` | — | Short unique descriptive name of the barrier theorem or family of obstructions. |
| `category` | `enum` | `proof_mechanism_limitation`, `information_limitation`, `transfer_counterexample`, `actual_restriction`, `equivalence_reformulation` | Primary structural category in the 5-way taxonomy above. |
| `registry_ids` | `list:registry` | — | Existing registry identifiers (`docs/registry/*.toml`, e.g. `CC-02`, `GF-49`, `OP-11`, `ST-11`). Must be nonempty unless `evidence_level` is `External input`. |
| `expansion_ids` | `list:expansion` | — | Existing expansion-atlas identifiers (`EA-01`…`EA-45` in `docs/atlas/expansions.toml`) directly affected by or illustrating this barrier. May be empty only for representation-independent meta-barriers. |
| `benchmarks` | `list:benchmark` | — | Existing `BC-` or `BF-` identifiers in `docs/benchmarks/`. May be empty. |
| `target_property` | `string` | — | The distributional or representation property blocked, limited, separated or reformulated. |
| `blocked_mechanism` | `string` | — | The exact proof method, observable class, transfer claim or representation class to which the barrier applies. |
| `statement` | `string` | — | Precise mathematical statement of the barrier in plain Unicode. |
| `witness_or_bound` | `string` | — | Explicit quantitative constant, threshold, counterexample or separation witness proving sharpness or failure. |
| `bypass_conditions` | `string` | — | What new information, structural change or stronger hypothesis is required to bypass the barrier (or how a later result bypassed an earlier mechanism), or `none` for an intrinsic impossibility. |
| `evidence_level` | `enum` | `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open` | Evidence label of the barrier proof itself under [docs/research-objectives.md](../research-objectives.md#evidence-labels). |
| `lean_scope` | `string` | — | Exact Lean 4 formalization scope: repository module/declaration names when kernel-checked or partially kernel-checked, `none (paper proof only)` when written-only, or explicit external Lean 4 scope and hypotheses for external preprints. |
| `sources` | `list:source` | — | Repository proof paths (`notes/...`, `NormalityChecker/...`, `scripts/...`) and/or literature citations carrying a four-digit year. At least one entry; every cited repository file path must exist on disk. |

## Mechanical checks

`python -B scripts/phase29_constraint_synthesis.py` exits with status 0 only if all of the following barrier-atlas checks pass, alongside the AST zero-float audit and every LP/Farkas certificate of the Phase 29 Track A note:

1. `[meta]` has exactly the meta keys with the stated types and values, `category_count == 5`, and `record_count` equals the number of `[[barrier]]` records.
2. Every `[[barrier]]` record has exactly the fourteen schema fields; `id` values are sequential `BA-01`, `BA-02`, …; `name` values are unique; `category` and `evidence_level` belong to their listed enums.
3. Every identifier in `registry_ids` exists in `docs/registry/*.toml`; records with empty `registry_ids` must have `evidence_level = "External input"`.
4. Every identifier in `expansion_ids` exists in `docs/atlas/expansions.toml`.
5. Every identifier in `benchmarks` exists in `docs/benchmarks/classical-constants.toml` or `docs/benchmarks/arithmetic-families.toml`.
6. Every repository file path (`notes/...`, `NormalityChecker/...`, `scripts/...`) cited in `sources` exists on disk, and every source string either cites an existing repository path or carries a four-digit publication/preprint year.
7. Every one of the five categories has at least five records.
8. Every landmark barrier family listed in Phase 29 Track A Section A2 is represented in `barriers.toml`.
