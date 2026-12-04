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
| `domain` | string | One of `classical_constants`, `stoneham`, `lambert`, `irrationality`, `power_digits`, `continued_fractions`, `digit_occurrence`. |
| `statement` | string | The exact mathematical question in plain prose, with every object defined. |
| `tracker_status` | string | What the tracker or the primary source says about the status, in its own terms. |
| `project_status` | string | One of the six values above. |
| `status_basis` | string | The published theorem or registered result that fixes `project_status`, or the reason that none exists. |
| `resolved_part` | string | The decided part, stated exactly and attributed. Nonempty for `Partially resolved` and for the two resolved statuses, and empty for the other three. |
| `open_part` | string | The undecided part, stated exactly. Nonempty unless the status is resolved. |
| `internal_progress` | string | What this repository has proved or computed, kept apart from the external status. |
| `internal_evidence` | string | The evidence label of the repository's principal relevant result: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open`. |
| `sources` | list of strings | Primary published sources, each with a four-digit year. At least one. |
| `links` | list of tables | `{ label, url }` with an https link to an arXiv abstract or PDF, a DOI, the tracker page of a problem in `tracker_ids`, the Formal Conjectures library, this repository, or one of the pinned third-party pages of rule 8. |
| `tracker_ids` | list of strings | Identifiers in external trackers, such as `Erdős Problems #68`. An Erdős Problems identifier needs a matching link. |
| `formal_conjectures` | string | Empty, or `FormalConjectures/ErdosProblems/N.lean`, the compatibility reference into the Formal Conjectures library. |
| `status_checked` | string | The date and manner of the last check of the external status, including what was not read. |
| `bc_ids`, `bf_ids` | lists | Linked constants of the fixed roster and families of the arithmetic benchmark. |
| `registry_ids` | list | Linked registered results. |
| `barrier_ids` | list | Linked entries of the [barrier atlas](../atlas/barriers.toml). |
| `manuscripts` | list | Names of directories under `papers/` that are listed in `papers/manifest.toml` or in `papers/CANDIDATES.md`. |
| `notes` | list | Tracked repository files with the proofs or audits, under `notes/`, `docs/` or `papers/`, with a Markdown, TeX, TOML or text suffix. |

## Mechanical checks

`scripts/open_problems.py check` enforces the following, and `scripts/test_open_problems.py` tests each rule. The Pages workflow runs these tests before the site build.

1. The `[meta]` table has `schema_version = 1`, a `status_as_of` string and `id_prefix = "EOP"`. Each entry has exactly the fields above, with the right types.
2. Identifiers are consecutive and titles are unique. Required text fields are nonempty.
3. `project_status`, `domain` and `internal_evidence` come from their fixed vocabularies.
4. No string, including those of the `[meta]` table such as `status_as_of`, contains a character from the forbidden set, an unknown inline identifier (`BC-`, `BF-`, `BA-`, registry or `EOP-` identifier), or a private path, host or address. The scanner recognizes known tokens only: a bare `/home/` prefix, the port 8764, loopback addresses including the bracketed IPv6 form, database files, build hosts, `engine dump` and quoted run, job or certificate keys of an engine run record. It is a safety net, and the content itself must be sourced public material.
5. Every `bc_ids`, `bf_ids`, `registry_ids`, `barrier_ids`, manuscript and note resolves. A withdrawn or pending registry result is not linked. A note is a tracked file under `notes/`, `docs/` or `papers/`: it must be added to git before the check accepts it.
6. `internal_evidence` is no stronger than the strongest linked registry result, using the mapping `lean` to Kernel-verified, `lean+paper` to Lean-supported paper proof, `paper` to Paper proof and `computation` to Finite certificate.
7. `Partially resolved` and both resolved statuses have a nonempty `resolved_part`. `Open`, `Conditional` and `Internal analogue only` have an empty `resolved_part`: a conditional theorem decides nothing. `Internal analogue only` links at least one registered result. A resolved status has an empty `open_part`.
8. A decided part needs a named, scoped source, and a bare year never suffices. Either `resolved_part` cites a linked registry result whose status is `lean`, `lean+paper` or `paper`, and `internal_evidence` is a proof-level label (`Kernel-verified`, `Lean-supported paper proof` or `Paper proof`), or `resolved_part` names a source listed in `sources` by an author and its year. A `Finite certificate`, `Conditional` or `External input` label alone never decides a part. `Resolved with formal proof` requires `Kernel-verified` evidence and a cited `lean` registry result, and `External input` alone does not satisfy it. `Resolved in written proof` accepts the proof-level labels or `External input` with a named source. Whether the cited result proves the stated claim is a mathematical review, which no mechanical check replaces.
9. Every link is parsed, not matched as text: https, a permitted public host, no credentials, port or query, and no relative path segment. An Erdős Problems link is the tracker page `/N` of a number `N` in `tracker_ids`. A Formal Conjectures link or `formal_conjectures` file names a problem number that appears in `tracker_ids`. GitHub paths are compared by whole segments, so only the repositories `google-deepmind/formal-conjectures` and `eldernos/MathematicsResearch` and an explicit pinned allowlist are accepted. The allowlist in `scripts/open_problems.py` holds exact paths: the Sude reciprocal-Fermat release `v1.0.0` and its pinned source commit.
10. A malformed value (a non-string identifier, URL or tracker identifier, a bad port, a registry file that is missing or is not TOML) is a validation error, never an exception. `scripts/portal.py check` fails when the registry file is missing.

## Public and private separation

The registry and every page built from it are public. They never name the private search directories, database files, build hosts, loopback addresses, engine logs or unverified production engine dumps. Rule 4 enforces this for the registry and its metadata, and `scripts/test_site.py` repeats the scan on the generated HTML with its own literal list of prohibited forms. Finite digit statistics from any engine are finite measurements and never set a status.

## How to add or change an entry

Append a new `[[problem]]` with the next identifier. Never renumber or delete an entry. To change a status, cite the registered result or the named published theorem in `status_basis`, update `resolved_part` and `open_part`, and run `python3 scripts/portal.py check`. The [research objectives](../research-objectives.md) and the [benchmark schema](SCHEMA.md) govern the surrounding evidence labels.
