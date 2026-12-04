# Occurrence benchmark registry: format and checks

[`occurrence-benchmarks.toml`](occurrence-benchmarks.toml) records, for a constant, a radix and a target digit or word, what is known about how often the target occurs in the expansion. It is a companion to the fixed benchmark. It never adds, removes or changes an entry of the [50-constant roster](classical-constants.toml) or of the [27 arithmetic families](arithmetic-families.toml), and it links to them read-only. It also links to the [external open-problems registry](open-problems.toml) and to the registered results. The registry is validated by [`scripts/occurrence_benchmarks.py`](../../scripts/occurrence_benchmarks.py), which `python3 scripts/portal.py check` runs, and a summary is rendered on the public [progress](../site.md) and open-problems pages by `scripts/site.py`. Cross-provider AI review of any row is not independent human peer review.

Identifiers are `OB-01`, `OB-02`, … and are permanent and consecutive. A row never changes identity. A new row takes the next number.

## Why a separate registry

The roster records normality, simple normality, disjunctivity, discrepancy and digit frequencies for each constant. Those are strong global properties. A weaker question is also of independent interest: does a prescribed digit or word occur infinitely often, how many times among the first *N* digits, with what lower frequency, with what exact limiting frequency, and with what gaps. These questions have their own literature (Borel's weak occurrence problem for algebraic numbers, Mahler's question on the Cantor set) and their own partial results, which a global status cannot express. Keeping them in a companion file leaves the permanent roster untouched.

## The five questions of a row

A row answers five questions about one triple (constant, radix, target). Each is recorded separately, because the answers are logically ordered but strictly different.

| Field | Values | Question |
| --- | --- | --- |
| `known_infinite_occurrence` | `Proved`, `Open`, `Disproved` | Does the target occur infinitely often? |
| `strongest_lower_count` | plain prose | The best proved lower bound on the number of occurrences among the first *N* digits, or `Open`. |
| `positive_lower_frequency` | `Proved`, `Open`, `Disproved` | Is the lower frequency of the target positive? |
| `exact_limiting_frequency` | `Proved`, `Open`, `Nonexistent` | Does the limiting frequency exist with a determined value? `Nonexistent` records a proved nonexistence. |
| `gap_bounds` | plain prose | The best proved waiting time or bound on the gaps between occurrences, or `Open`. A bound that grows with the start position is not bounded gaps. |

The five answers are not a strictly increasing ladder. A positive lower frequency implies infinite occurrence, and the validator enforces that. Infinite occurrence does not give a positive lower frequency. A proved limiting frequency can be zero, and a positive lower frequency need not give convergence. A positive lower frequency does not bound the gaps by itself, but it does give a waiting time that grows with the start position: if the count of occurrences with starts below *M* is at least *cM* for all large *M* and some *c* > 0, then choosing *M* > *N*/*c* forces an occurrence after start *N*, and for a word one adds its length for a complete occurrence. A count *pM* + *o*(*M*) with *p* > 0 gives an occurrence in every window from *N* to ⌊(1 + ε)*N*⌋ for each ε > 0, that is, an *o*(*N*) waiting time. These are waiting times, and the `gap_bounds` field keeps them apart from *bounded gaps* (syndetic occurrence), which means one constant bounds every gap. In every disjunctive expansion and for each nonempty word, arbitrarily long runs of a symbol different from the first letter of the word contain no start of the word, so no word has bounded gaps. Infinite occurrence of a binary digit of any irrational number is elementary: an expansion with finitely many ones or finitely many zeros is rational. A row never presents such a fact as a result about a constant. Where the only proved input is irrationality, the row says so in `notes`.

## Fields

Every row has exactly these keys. Text fields are plain Unicode prose: no backslash, dollar sign, asterisk, backtick or vertical bar, so that the rows read correctly in any renderer and in the tables of the generated pages.

| Field | Type | Content |
| --- | --- | --- |
| `id` | string | `OB-NN`, consecutive from `OB-01`. |
| `constant` | string | Readable name of the constant, for example `π` or `α₂,₃`. |
| `bc_ids`, `bf_ids` | lists | Linked constants of the fixed roster and families of the arithmetic benchmark. May be empty, for example for a constant that is not in the roster. |
| `eop_ids` | list | Linked entries of the external open-problems registry. |
| `registry_ids` | list | Linked registered results. A withdrawn or pending result is not linked. |
| `radix` | integer | The base, at least 2. |
| `target_kind` | string | `digit`, `word`, `every_digit` or `every_word`. |
| `target` | string | The prescribed digit or word, or a short phrase for the `every_` kinds. |
| `known_infinite_occurrence` and the three fields above | see table | As in the table above. |
| `alignment_scope` | string | `individual-digit` for a digit target. `overlapping` or `aligned` for a word target, as in the glossary entry on overlapping and aligned words. |
| `strength_class` | string | How the strongest recorded claim is sourced: `elementary` (irrationality alone), `literature` (a published theorem), `repository` (a registered result) or `open` (nothing proved). |
| `source` | string | The published source or the registered result that fixes the row. For `literature`, a work with a four-digit year. For `repository`, a linked registered result. |
| `evidence` | string | One of the seven evidence labels: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. |
| `notes` | string | The exact scope, what the row does not claim, and the relation to neighbouring rows. |

## Mechanical checks

`scripts/occurrence_benchmarks.py check` enforces the following, and `scripts/test_occurrence_benchmarks.py` tests each rule.

1. The `[meta]` table has `schema_version = 1`, a `status_as_of` string and `id_prefix = "OB"`. Each row has exactly the fields above, with the right types.
2. Identifiers are consecutive. The triple (constant, radix, target) is unique.
3. Every status field, `alignment_scope`, `strength_class`, `target_kind` and `evidence` comes from its fixed vocabulary, and a prescribed digit or word is written with one character per digit (0 to 9 and A to Z), so its radix is at most 36, and every symbol of it is a digit below the radix. A larger radix uses an `every_digit` or `every_word` target.
4. No string, including those of the `[meta]` table, contains a character from the forbidden set, an unknown inline identifier, or a private path, host, address or database, using the scanner of the [open-problems registry](OP-SCHEMA.md). The scanner is a safety net, and the content itself must be public sourced material.
5. Every `bc_ids`, `bf_ids`, `eop_ids` and `registry_ids` entry resolves.
6. A proved positive lower frequency proves infinite occurrence. Disproved infinite occurrence disproves a positive lower frequency.
7. `evidence` is `Open` exactly when every status field is undecided, and then `strength_class` is `open`.
8. A `literature` row carries `External input` and names a source with a year. A `repository` row links a registered result, names one in `source`, carries a proof-level label and is no stronger than the strongest linked result, using the mapping `lean` to Kernel-verified, `lean+paper` to Lean-supported paper proof, `paper` to Paper proof and `computation` to Finite certificate. A finite certificate never decides a status field.
9. A malformed value is a validation error, never an exception. `scripts/portal.py check` fails when the registry file is missing.

## Public and private separation

The registry and every page built from it are public. They never name the private search directories, database files, build hosts, loopback addresses, engine logs or unverified production output of any engine. Finite digit statistics from any engine are finite measurements and never set a status. The status of a row changes only when a registered result or a named published theorem warrants it. A heuristic, a conditional theorem, a finite computation or a cross-model review does not. The [benchmark schema](SCHEMA.md) and the [research objectives](../research-objectives.md) govern the surrounding evidence labels.
