# Expansion atlas format

The expansion atlas is a machine-readable catalogue of explicit representations of real numbers. Each record names one representation, the constant it represents, its position on the structural axes of the [Phase 27 classification](../../notes/phase27/expansion-atlas-and-equivalence.md#2-a1-a-common-classification-language), the repository theorems that apply to it, the barriers it meets and a reproducible exact certificate. The atlas lives in one TOML file in this directory:

| File | Table | Identifiers | Content |
| --- | --- | --- | --- |
| [expansions.toml](expansions.toml) | `[[expansion]]` | `EA-01`, `EA-02`, … | Representative records of the thirteen surveyed expansion families |

The validator is [`scripts/phase27_expansion_atlas.py`](../../scripts/phase27_expansion_atlas.py). It reads the two tables below directly from this file, so the tables are the specification: a field added here without a matching record field, or the reverse, makes the run fail.

## Permanence and scope

- Identifiers are permanent. New records take the next free number. A record is never deleted or renumbered; if its content proves wrong, the record keeps its identifier and its `distribution` or `barriers` field says so.
- The atlas never changes a benchmark status. Its `benchmarks` field only points to `BC-` and `BF-` identifiers in [docs/benchmarks](../benchmarks/). A status in the benchmark files changes only under the rules of [docs/benchmarks/SCHEMA.md](../benchmarks/SCHEMA.md).
- The `check` certificate of a record verifies the record's formula against an independent enclosure of its target, or an exact identity stated in the record. It is a finite certificate of correct transcription. It is never evidence for a distributional property.
- Cross-model review is not independent human peer review.

## Meta fields

The file begins with a `[meta]` table with exactly these keys.

| Key | Type | Values | Meaning |
| --- | --- | --- | --- |
| `schema_version` | `int` | `1` | Version of this format. |
| `status_as_of` | `string` | `Phase 27`, `Phase 28`, `Phase 35` | The research phase whose results the records reflect. |
| `family_count` | `int` | — | Number of values of the `family` enum below; currently 13. |
| `record_count` | `int` | — | Number of `[[expansion]]` tables. |

## Record fields

Every field is required and no other field is allowed. The fifteen fields required by the Phase 27 directive (H5) are marked H5; the five structural fields `name`, `family`, `benchmarks`, `distribution` and `check` make the records navigable and verifiable.

| Field | Type | Values | Meaning |
| --- | --- | --- | --- |
| `id` | `id` | — | H5. `EA-01`, `EA-02`, … in file order, each exactly once. |
| `name` | `string` | — | A short unique name of the representation. |
| `family` | `enum` | `taylor`, `bbp`, `hypergeometric`, `binomial_catalan`, `moment_integral`, `lambert_divisor`, `euler_partition`, `theta_modular`, `mahler_automatic`, `continued_fraction`, `multivariate_diagonal`, `lacunary`, `hybrid` | The expansion family, in the order of the survey (A2 of the note). |
| `formula` | `string` | — | H5. The exact formula in plain Unicode. |
| `target` | `string` | — | H5. The constant or family represented. Records related by an equivalence must have identical targets. |
| `benchmarks` | `list:benchmark` | — | `BC-` or `BF-` identifiers of the benchmark suite that concern the target. May be empty. |
| `radix_compatibility` | `prefixed` | `single_radix`, `every_radix`, `foreign_radix`, `radix_free` | H5. Whether a geometric factor fixes one radix (and its powers), the family is defined uniformly in the radix, the geometric factor is incompatible with the benchmark radix, or there is no geometric factor at all. |
| `coefficient_type` | `enum` | `integer_bounded`, `integer_unbounded`, `rational_bounded_denominator`, `rational_unbounded_denominator`, `partial_quotients` | H5. Arithmetic type of the coefficients in the insertion form (Definition A1.1 of the note). |
| `insertion_schedule` | `prefixed` | `linear`, `polynomial`, `geometric`, `super_geometric`, `factorial`, `sparse` | H5. Growth class of the insertion positions, followed by the explicit schedule. |
| `denominator_structure` | `prefixed` | `R1_single_axis`, `R2_compatible_axes`, `R3_interfering_axes`, `R4_dense_all_prime`, `R5_integer_only` | H5. The arithmetic-axis regime of Definition A4.7, followed by the explicit denominators. |
| `convergence_rate` | `prefixed` | `geometric`, `super_geometric`, `factorial`, `sub_geometric`, `finite` | H5. Decay class of the truncation error, followed by an explicit bound. |
| `carry_properties` | `prefixed` | `none`, `bounded`, `polynomial`, `subexponential`, `exponential`, `rational_periodic` | H5. Size of the carries in base *b* (Definition A1.3, axis 6), followed by details. |
| `equivalence_class` | `list:equivalence` | `termwise`, `regrouping`, `evaluation_point`, `prefix`, `value`, `digit_oracle` | H5. Entries `relation:EA-NN` naming records of the same target and the strongest equivalence of Definition A3.1 that relates them. The relation must be listed symmetrically in both records, and every other record with the same target must be listed (the records of one target form a complete clique). Empty when no other record has the same target. |
| `transfer_theorems` | `list:registry` | — | H5. Registry identifiers (`docs/registry/*.toml`) of transfer theorems or structural results that apply to the representation. |
| `barriers` | `list:barrier` | — | H5. Each entry begins with a registry identifier followed by a colon, with a theorem label `A1.n`–`A5.n` of the Phase 27 note followed by a colon (the label must be stated in the note), or with `EXT:` for a published limitation. |
| `distribution` | `string` | — | What is proved about the distribution of the digits of the target, with registry identifiers, and what is open. |
| `evidence_level` | `enum` | `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open` | H5. The evidence label of the strongest proved statement among normality, nonnormality, membership or non-membership in *K*<sub>*b*</sub>, *D*⁺ < 1, an exact digit law and disjunctivity for the target in the stated radix; `Open` when none is proved. It describes the target, not the record: a record whose own content is a proved construction that says nothing about the digits of its target (a digit-oracle gauge, for example) still carries `Open` when the target is open. Records with the same target carry the same label, and a record that points to a `BC-` benchmark carries `Open` exactly when that benchmark's entry-level `evidence` is `open`. |
| `sources` | `list:source` | — | H5. Historical and current references, each with a four-digit year. At least one. |
| `reproduction` | `reproduction` | — | H5. How to reproduce the record's certificate. Must name `scripts/phase27_expansion_atlas.py` and the record's `check` key; every script path it mentions must exist. |
| `check` | `check` | — | Key of the record's exact or enclosure certificate in `scripts/phase27_expansion_atlas.py`. |

## Mechanical checks

`python -B scripts/phase27_expansion_atlas.py` exits with status 0 only if all of the following hold, in addition to every mathematical certificate of the note:

1. The `[meta]` table has exactly the meta keys, with the stated types and values, and `record_count` equals the number of records.
2. Every record has exactly the record fields; enums and prefixes take listed values; identifiers are sequential.
3. Names are unique; every registry and benchmark identifier exists; every theorem label in `barriers` is stated in the note as a bold theorem, lemma, proposition, corollary or definition.
4. Equivalence entries point to existing records with the same `target` and are symmetric, and the records of each target form a complete clique.
5. Each of the thirteen families has at least two records, and `family_count` equals the size of the family enum.
6. Every `check` key is implemented, every implemented record certificate is attached to a record, and every record certificate passes when run.
7. Records with the same `target` carry the same `evidence_level`, and for every `BC-` identifier in `benchmarks` the record's `evidence_level` is `Open` if and only if the entry-level `evidence` of that benchmark in [classical-constants.toml](../benchmarks/classical-constants.toml) is `open`.
