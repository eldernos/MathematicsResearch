# External open-problems registry: format and checks

[`open-problems.toml`](open-problems.toml) records problems that are documented outside this repository: named conjectures, entries of problem trackers and questions posed in the literature. Each entry separates three things that must not be mixed: what the public sources say, what the project status of the problem is, and what this repository has proved. The registry is a companion to the fixed benchmark. It never adds, removes or changes an entry of the [50-constant roster](classical-constants.toml) or of the [27 arithmetic families](arithmetic-families.toml), and it links to them read-only.

Identifiers are `EOP-01`, `EOP-02`, … and are permanent and consecutive. The prefix `EOP` (external open problem) is deliberately different from the result family `OP` of the [result registry](../registry/SCHEMA.md), which holds proved results about discrepancy and unrestricted prime support. The registry is validated by [`scripts/open_problems.py`](../../scripts/open_problems.py), which `python3 scripts/portal.py check` runs together with the benchmark checks, and it is rendered at `/open-problems/` on the [research site](../site.md) by `scripts/site.py`. Cross-provider AI review of any entry is not independent human peer review.

## Project status

`project_status` has exactly six values. It records what a published theorem or a registered result establishes about the stated problem. It is not the verdict of an external tracker; that is recorded separately in `tracker_status`.

| Value | Meaning |
| --- | --- |
| Open | Neither a published theorem nor a registered result decides the problem as stated. |
| Partially resolved | A named published theorem or registered result decides a proper part, and the remaining part is stated in `open_part`. |
| Conditional | The problem is decided only under a stated hypothesis that is itself unproved. |
| Internal analogue only | The problem as stated is undecided. The repository proves only an analogue, a variant or a weaker property, listed in `registry_ids`. |
| Resolved with formal proof | A kernel-checked or otherwise formally verified proof of the exact statement exists. |
| Resolved in written proof | A complete written proof of the exact statement exists, without formal verification. |

An analogue is never promoted to a resolution. A status changes only when a registered result or a named published theorem warrants it. A finite computation, a conditional theorem, a heuristic or a cross-model review does not change a status. At the Phase 45 baseline no entry is `Conditional` or resolved.

## Fields

Every entry has exactly these keys. Text fields are plain Unicode prose: no backslash, dollar sign, asterisk, backtick or vertical bar, so that the entries read correctly in any renderer and in the tables of the generated pages.

| Field | Type | Content |
| --- | --- | --- |
| `id` | string | `EOP-NN`, consecutive from `EOP-01`. |
| `title` | string | A short, unique name of the problem. |
| `domain` | string | One of `classical_constants`, `stoneham`, `lambert`, `irrationality`, `power_digits`, `continued_fractions`. |
| `statement` | string | The exact mathematical question in plain prose, with every object defined. |
| `tracker_status` | string | What the tracker or the primary source says about the status, in its own terms. |
| `project_status` | string | One of the six values above. |
| `status_basis` | string | The published theorem or registered result that fixes `project_status`, or the reason that none exists. |
| `resolved_part` | string | The decided part. Nonempty exactly for `Partially resolved`, and only there. |
| `open_part` | string | The undecided part, stated exactly. Nonempty unless the status is resolved. |
| `internal_progress` | string | What this repository has proved or computed, kept apart from the external status. |
| `internal_evidence` | string | The evidence label of the repository's principal relevant result: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open`. |
| `sources` | list of strings | Primary published sources, each with a four-digit year. At least one. |
| `links` | list of tables | `{ label, url }` with an https link to arXiv, a DOI, the Erdős Problems site, the Formal Conjectures library or this repository. |
| `tracker_ids` | list of strings | Identifiers in external trackers, such as `Erdős Problems #68`. An Erdős Problems identifier needs a matching link. |
| `formal_conjectures` | string | Empty, or `FormalConjectures/ErdosProblems/N.lean`, the compatibility reference into the Formal Conjectures library. |
| `status_checked` | string | The date and manner of the last check of the external status, including what was not read. |
| `bc_ids`, `bf_ids` | lists | Linked constants of the fixed roster and families of the arithmetic benchmark. |
| `registry_ids` | list | Linked registered results. |
| `barrier_ids` | list | Linked entries of the [barrier atlas](../atlas/barriers.toml). |
| `manuscripts` | list | Names of directories under `papers/` that are listed in `papers/manifest.toml` or in `papers/CANDIDATES.md`. |
| `notes` | list | Existing repository files with the proofs or audits. |

## Mechanical checks

`scripts/open_problems.py check` enforces the following, and `scripts/test_open_problems.py` tests each rule.

1. The `[meta]` table has `schema_version = 1`, a `status_as_of` string and `id_prefix = "EOP"`. Each entry has exactly the fields above, with the right types.
2. Identifiers are consecutive and titles are unique. Required text fields are nonempty.
3. `project_status`, `domain` and `internal_evidence` come from their fixed vocabularies.
4. No string contains a character from the forbidden set, an unknown inline identifier (`BC-`, `BF-`, `BA-`, registry or `EOP-` identifier), or a private path, host or address.
5. Every `bc_ids`, `bf_ids`, `registry_ids`, `barrier_ids`, manuscript and note resolves. A withdrawn or pending registry result is not linked.
6. `internal_evidence` is no stronger than the strongest linked registry result, using the mapping `lean` to Kernel-verified, `lean+paper` to Lean-supported paper proof, `paper` to Paper proof and `computation` to Finite certificate.
7. `Partially resolved` has a nonempty `resolved_part`. `Open` and `Internal analogue only` have an empty `resolved_part`. `Internal analogue only` links at least one registered result. A resolved status requires `Kernel-verified` or `External input` evidence (formal proof), or any proof-level label (written proof), and an empty `open_part`.
8. Links are https links to the permitted public hosts only.

## Public and private separation

The registry and every page built from it are public. They never name the private search directories, database files, build hosts, loopback addresses, engine logs or unverified production engine dumps. Rule 4 enforces this for the registry, and `scripts/test_site.py` repeats the scan on the generated HTML. Finite digit statistics from any engine are finite measurements and never set a status.

## How to add or change an entry

Append a new `[[problem]]` with the next identifier. Never renumber or delete an entry. To change a status, cite the registered result or the named published theorem in `status_basis`, update `resolved_part` and `open_part`, and run `python3 scripts/portal.py check`. The [research objectives](../research-objectives.md) and the [benchmark schema](SCHEMA.md) govern the surrounding evidence labels.
