# Result registry format

The curated result index [docs/results.md](../results.md) is generated from the TOML files in this directory by `python3 scripts/portal.py build`. Do not edit `docs/results.md` by hand.

Identifiers are editorial and permanent. The numeric suffix uses at least two digits, with no leading zero above 99. The directory orders results numerically within each family. They stay attached to a mathematical statement when its Lean declaration moves or is renamed. A withdrawn identifier is kept with `status = "withdrawn"` and is never reassigned.

| Prefix | Family | Manuscript |
| --- | --- | --- |
| ST | Stoneham polynomial images and products | [papers/01-stoneham-polynomials](../../papers/01-stoneham-polynomials) |
| LS | Localized logarithms and polylogarithms | [papers/02-localized-normality](../../papers/02-localized-normality) |
| MW | Polynomial weights and masked supports | [papers/02-localized-normality](../../papers/02-localized-normality) |
| CR | Cyclotomic resonance and finite combinations | [papers/03-signed-resonance](../../papers/03-signed-resonance) |
| DS | Exact discrepancy and symbolic spectra | [papers/03-signed-resonance](../../papers/03-signed-resonance) |
| AC | Rational-orbit certificates, coverage and rigidity | [papers/04-arithmetic-certificates](../../papers/04-arithmetic-certificates) |
| CC | Classical constant arithmetic | [papers/05-classical-denominators](../../papers/05-classical-denominators) |
| SY | Synthetic expansions and translations | [papers/07-synthetic-expansions](../../papers/07-synthetic-expansions) (candidate; research record in [Phase 18](../../notes/phase18/README.md)) |
| OP | Arithmetic of discrepancy and unrestricted prime support | [Phase 19 research](../../notes/phase19/README.md) |
| GF | Arithmetic generating functions and transfer | [Phase 20 research](../../notes/phase20/README.md) |

## Fields of a `[[result]]` table

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Identifier such as `ST-01`. The prefix fixes the family. SY, OP and GF record research preceding a manuscript release. |
| `title` | yes | A short name of the result, readable without notation. |
| `blurb` | by the [coverage ledger](#coverage-and-staged-migration) | A plain-language summary of at most 280 Unicode characters, on one TOML line directly after `title`. Read it as `result["blurb"]`. See [Plain-language blurb](#plain-language-blurb). |
| `topic` | yes | One of the topic keys listed below. |
| `group` | yes | Key of the subject group in `docs/data/groups.toml`. See [Subject groups](#subject-groups). |
| `quantifiers` | yes | Shape of the conclusion, from the tags under [Quantifier tags](#quantifier-tags), in that order; `[]` when none applies. |
| `principal` | no | `true` for results featured in the README. |
| `status` | yes | `lean`, `lean+paper`, `paper`, `computation`, `pending` or `withdrawn`. |
| `statement` | yes | Precise statement in GitHub Markdown. Italic variables, Unicode relations and fenced `math` blocks with elementary TeX only. |
| `scope` | yes | Exact hypotheses, conventions and what the result does not claim. |
| `lean` | if Lean | Fully qualified declaration names. The first is the main declaration. Each must exist in `docs/data/declarations.json` or in a module source. |
| `proof` | yes | Repository paths, optionally with anchors, to human-readable proofs. |
| `inputs` | if any | External theorems used on paper, with the name of the source. |
| `input_sources` | if any | Keys from `docs/data/external-inputs.toml` for the sources named in `inputs`. Required when `inputs` mentions arXiv, a preprint, Hexagon, alphaXiv or an unrefereed or unpublished source; `[]` records that such a mention is not an input (for example a priority comparison). See [External sources](#external-sources). |
| `reconstructs` | if any | Keys from `input_sources` whose main theorem this result reconstructs independently rather than extends. A benchmark status whose recorded evidence cites only such results is labelled as resting on outside work, not as a result of this project. |
| `computation` | if any | Scripts or Lean evaluations that perform a finite computation. |
| `supersedes` | no | Declarations or identifiers of weaker earlier results that this one implies. |
| `improves` | no | Identifiers of results this one strengthens, sharpens or extends on the same question. |
| `specializes` | no | Identifiers of results of which this one is a special case or immediate corollary. |
| `formalizes` | no | Identifiers of results whose statement or core this one's Lean declarations formalize. |
| `depends_on` | no | Identifiers of results this one's proof uses. |
| `related` | no | Other identifiers, connected in some other way. |
| `figures` | no | Figure slugs from `assets/figures/figures.json`. |

### Subject groups

`docs/data/groups.toml` lists the 25 subject groups of the [running review](../../review/Review.html) with a
permanent `key`, a reading-order `number`, a `title` and a one-paragraph `summary`. Every result has one `group`,
chosen by what it is about (the numbers or the mechanism), not by its family prefix or phase. The group is a
reading aid and changes no statement. `docs/groups.md` lists every result under its group. The optional `leading` list of a group names the results the running review cites for that subject, in its order; [`docs/state.md`](../state.md) lists those first among the results no later result improves. Each identifier in it must belong to the group.

### Quantifier tags

`quantifiers` records the shape of what a statement asserts about the position index *N*, so that search can
filter on it. It tags the conclusion, not the hypotheses; for an equivalence it tags the properties related.

| Tag | Meaning |
| --- | --- |
| `every-prefix` | for every *N*, uniformly in *N* |
| `eventually` | for all large *N*, including upper bounds on lim sup and lower bounds on lim inf, and limits equal to a value |
| `infinitely-often` | for infinitely many *N*, including lower bounds on lim sup, upper bounds on lim inf and recurrence |
| `density-one` | on a set of indices of density one, or a density of a set of indices |
| `moving-window` | in windows such as (*n*, 2*n*) or [*N*, *N* + *H*) |
| `limit-law` | a limiting frequency, distribution or measure: normality, exact frequencies, joint uniformity |
| `almost-every` | for almost every real number or parameter |
| `finite-range` | only finitely many *N*, digits or cases |

### Typed relations

A pair of results has at most one typed relation, stored on the result that carries the field, and a typed pair
is not also listed under `related`. `improves`, `specializes` and `depends_on` contain no cycle. The result index
and the site show each relation on both results, with the inverse labels *Improved by*, *Has special case*,
*Formalized by* and *Used by*. A relation records how statements connect; it never supplies a proof premise, and
`supersedes` keeps its own meaning (weaker results this one implies). The relations and the groups were assigned in
December 2026 by reading every statement; a typed relation was used only where the statements, scope, inputs or
`supersedes` make it evident, and everything else stayed under `related`.

### Status values

- `lean`: the statement is a kernel-checked Lean theorem whose axioms are among `propext`, `Classical.choice` and `Quot.sound`.
- `lean+paper`: the core is kernel-checked and the stated conclusion follows by a short written deduction, possibly from a named external theorem in `inputs`.
- `paper`: a written proof in the repository; no corresponding Lean theorem.
- `computation`: an exact finite computation; it establishes only the finite statement given.
- `pending`: a formal proof is in progress; the entry names the intended declaration.

### Topic keys

`stoneham`, `localized`, `weights`, `resonance`, `discrepancy`, `certificates`, `coverage`, `classical`, `counterexamples`.

A result has one topic. Counterexamples and impossibility results keep the identifier of their family and use the `counterexamples` topic.

## Plain-language blurb

Every result may carry one `blurb`: a short account for a first reader, written once here and used by every generated view (the digest, the subject pages, the site and the search index). It is the only source of such text; a view never shortens the statement or composes its own summary. Rules, controls and import are in [`scripts/reader_schema.py`](../../scripts/reader_schema.py); the tests are [`scripts/test_reader_schema.py`](../../scripts/test_reader_schema.py), and `python3 scripts/portal.py check` runs the check on every build. The design, the controls and the migration steps are in [notes/phase86/Reader/Schema](../../notes/phase86/Reader/Schema/README.md).

### Interface

- `result["blurb"]` is a plain string, never a list or table, of at most 280 Unicode characters (code points, counted after the NFC normalization the field requires). Nothing is interpreted as Markdown, HTML or TeX.
- The record stores it as an ordinary one-line TOML basic string on the line **directly after** `title`. The only escape is `\"` for a double quote, and a backslash never occurs in a blurb, so the spelling is unique: `blurb = "…"`. Single-quoted, multi-line, `\u` escaped and relocated forms are rejected, so that a patch can insert or replace the line without touching a byte elsewhere.
- Identifiers, titles, statements, scopes, evidence labels, anchors, topics and groups are unchanged by the field. A blurb never supplies a premise, and it carries no identifier, link or status; the views print those beside it.

### Editorial contract

One or two sentences name the object, state the concrete conclusion and give the decisive qualification. A condition on which the conclusion depends is stated in words; the base or the rate is included when it matters. A result that rests on an unrefereed source says so, a computation says that it is finite, a pending or withdrawn result says that it is pending or withdrawn, and a result without a Lean theorem makes no claim of kernel verification. A blurb is reviewed against the statement and scope of its record by a specialist for the mathematics and by a first reader for clarity; a provisional or benchmark-facing blurb gets one further independent review. Cross-model review is not independent human peer review, and a blurb never says that a model, or anyone, solved a problem.

The mechanical rules below are necessary, not sufficient. Each has a stable code in the messages of `reader_schema.py`.

| Code | Rejects |
| --- | --- |
| `type`, `empty` | a value that is not a string, or only space |
| `length`, `short` | more than 280 characters, or fewer than 40 |
| `unicode-normalization`, `character`, `whitespace` | text not in NFC; control, format, bidirectional, separator, unassigned or non-BMP characters (so that code points and UTF-16 units agree); a combining mark first; a line break; leading, trailing or double space |
| `markup` | a backtick, asterisk, underscore, bracket, brace or angle bracket, backslash, caret, tilde, dollar sign, vertical bar, hash, at sign or ampersand |
| `url` | a link, `doi:` or `arXiv:` identifier (the views print the links) |
| `project-code` | an unexpanded project code such as `LS-44`, `BA-337`, `BC-09` or `Q79`, a phase label, a CamelCase Lean name or `§` |
| `inflation`, `model-claim`, `peer-review` | breakthrough, novel, solves, resolves, first-proof and similar language; an AI system named or credited; any mention of peer review |
| `filler` | text about the entry (*this theorem shows*) instead of the conclusion |
| `truncated`, `tone`, `sentences` | an ellipsis, no closing full stop, a start in lower case, a question or exclamation mark, more than two sentences |
| `status` | a withdrawn, pending or computation result whose blurb does not say so; kernel or machine-verification claimed for a `paper`, `computation`, `pending` or `withdrawn` result (a negated clause such as *not yet checked in Lean* is not a claim) |
| `provisional` | a result with an unrefereed `input_sources` entry whose blurb names no dependence (*depends on*, *relies on*, *if*, *preprint*, …) or calls itself unconditional |
| `copy`, `number` | the title, or a truncated copy of the first sentence of the statement; a number that occurs in none of the title, statement and scope |
| `duplicate` | the same blurb on two results |

### Coverage and staged migration

A blurb that is present is always validated. A blurb is *required* for a result when it lies in a range of `docs/data/blurb-coverage.toml`, when that ledger says `complete = true`, or when `python3 scripts/portal.py check --require-blurbs` is run. Without a ledger nothing is required and a warning says so.

~~~toml
complete = false        # set to true when every result has a blurb: afterwards every new result needs one

[[range]]               # inclusive, per family; the ranges must not overlap
family = "LS"
first = 44
last = 50
~~~

A range may be added only in the commit that imports the blurbs of that range, so a required blurb can never be missing at any commit. A range is never removed. Statuses `pending` and `withdrawn` need a blurb like any other.

### Keyed import

`python3 scripts/reader_schema.py import patch.json` reads a JSON object whose keys are result identifiers and whose values are blurbs, validates every entry against the record it names, and inserts the single `blurb = "…"` line after each title. It is a dry run unless `--write` is given, rejects the whole patch on any error, refuses to replace an existing different blurb unless `--replace` is given, preserves the line ending of each file, and proves before writing that deleting the inserted lines restores every byte of every touched file. `reader_schema.py merge` joins patches over disjoint ranges, `export` writes the current blurbs as a patch, `missing` lists the results still without one, and `fingerprint --check` shows that identifiers and every other field of every baseline record are unchanged.

## External sources

`docs/data/external-inputs.toml` registers each outside paper whose refereeing status matters to a result: every
arXiv, Hexagon, alphaXiv or institutional preprint and every unrefereed public claim cited in `inputs`, and
published papers cited by an arXiv number. One `[[source]]` table per paper:

| Field | Required | Meaning |
| --- | --- | --- |
| `key` | yes | Permanent lowercase key, for example `ringer-2026-erdos-borwein`. |
| `authors` | yes | Author surnames as cited. |
| `title` | yes | Title of the cited version. |
| `identifier` | yes | The identifier as cited, with the version, for example `arXiv:2512.01739v2`. |
| `url` | no | Stable public URL of the cited version. |
| `kind` | yes | `arxiv`, `hexagon`, `alphaxiv`, `repository`, `institutional` or `journal`. |
| `arxiv` | no | Bare arXiv number without version, queried by `scripts/check_external_inputs.py --online`. |
| `review_status` | yes | `preprint`, `published`, `withdrawn` or `unrefereed-claim`. |
| `published_ref`, `doi` | if published | The refereed publication containing the cited statement. |
| `checked` | yes | ISO date on which the status was last confirmed. |
| `notes` | no | What is cited from the source and anything a reader should check. |

**Policy.** A source counts as published when a refereed publication of the cited work has been identified, from
the journal itself or from arXiv or Crossref metadata, and recorded in `published_ref` or `doi`. When the published
numbering has not been compared with the version the registry cites, `notes` says so. A conference talk, a new
preprint version or a cross-model review does not count; cross-model review is not independent human peer review. Each result whose `input_sources` include a source of any other status is *provisional*:
`portal.py` adds a *Provisional* line to `docs/results.md`, and the site adds one to the result page. Both name
the source. The evidence label does not change, because it describes the repository's part of the argument.
`docs/external-inputs.md` lists the sources and the results resting on each one.
`python3 scripts/check_external_inputs.py --online` reports arXiv journal references, DOIs, new versions and
withdrawals for the unpublished sources. It changes nothing; the register is updated after the publication is
identified, and the next `portal.py build` removes the marks.

## Phases

`docs/data/phases.toml` is the research chronology: one `[[phase]]` per checkpoint, phase and unnumbered interval,
in order. `python3 scripts/portal.py check` requires every registered result and every Lean module of
`docs/data/lean-units.toml` to be listed under exactly one record, so a new result or module is added to the record of
the phase that produced it.

| Field | Required | Meaning |
| --- | --- | --- |
| `key` | yes | Permanent key: `checkpoint-N`, `phase-N`, `publication-interval` or `after-phase-N`. |
| `kind` | yes | `checkpoint`, `phase` or `interval`. |
| `number`, `title` | yes | Number used for ordering and the title used in the review. |
| `headline` | yes | One sentence on the main advance, never stronger than the phase record. |
| `start`, `end` | no | Dates of the first and last commit the [commit ledger](../../review/commits.tsv) attributes to the record. |
| `first_commit`, `last_commit`, `commits` | no | Those commits (full hashes) and their number. |
| `tag` | no | The research tag marking the record. |
| `review` | yes | The record's entry in the running review (`review/phases/`). |
| `folders`, `receipts` | yes | Notes and review folders, and verification receipts. |
| `lean_modules` | yes | Modules first added in the record (module names as in `docs/data/lean-units.toml`). |
| `results` | yes | Registry identifiers whose first human-readable proof the record holds. |
| `[[phase.track]]` | no | For phases with parallel branches (69–71): `name`, `notes` and `receipt` of each branch. |

## `[[paper]]` tables (`papers.toml`)

Required: `number`, `dir`, `title`, `status`, `principal` (identifiers), `families` and, for every entry, `version`, `release` and `tags`.

| Field | Meaning |
| --- | --- |
| `number` | Roman numeral. A revision keeps the numeral of the paper it replaces; new papers continue the sequence. |
| `version`, `release`, `tags` | Manuscript version; the release tag that carries this text; every release tag that contains the directory. The v1.1 entries have `release = "manuscripts-v1.1.0"`; the candidate entries have `release = "manuscripts-v2.0.0"`. |
| `supersedes` | Directory of the version this entry replaces, or `""`. The superseded entry stays as the historical record and its files are never edited. An entry that nothing supersedes is *current*. |
| `families`, `results` | Registry prefixes mapped to the manuscript, and extra identifiers that map to it regardless of family. Only current manuscripts are shown as the "Paper" of a result. |
| `abstract`, `summary` | `abstract` for released manuscripts. `summary` is a one-sentence description used only until the manuscript's `metadata.toml` exists. |
| `keywords`, `msc_primary`, `msc_secondary` | Classification of a released manuscript that has no `metadata.toml`. |

Each wave-2 manuscript directory also holds a `metadata.toml` with the keys `id`, `title`, `short_title`, `version`, `status` (`"preprint draft"`), `abstract`, `keywords`, `msc_primary`, `msc_secondary` (MSC2020), `supersedes`, `lean_commit` and `registry_ids`. When the file is present it overrides the title, abstract, keywords and results of the registry entry, and `python3 scripts/portal.py check` validates it: all keys, the version, the pinned Lean commit, MSC code syntax, registry identifiers and the absence of any claim of peer review. `python3 scripts/portal.py check --strict` also requires the files listed by the contract (`paper.pdf`, `VERIFICATION.md`, `LEDGER.md`, `submission/`). The README table, `docs/results.md`, `papers/BIBLIOGRAPHY.bib` and the research site ([docs/site.md](../site.md)) are built from these files.

The `status` of a registry entry is one of `planned`, `draft`, `internally reviewed`, `external review` or `published`. The canonical publication status is [papers/README.md](../../papers/README.md). The registry copy must not claim peer review or acceptance.

An optional positive integer `family_last` limits implicit family coverage to results through that numeric suffix. Explicit result assignments still take precedence. Paper V predates CC-51 and the later Lambert notes.
