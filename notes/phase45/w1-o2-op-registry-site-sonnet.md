# Phase 45 W1-O2: external open-problems registry and `/open-problems/` site section

Agent: `claude-sonnet-5-5` (Campaign IV `O1`–`O3`, Campaign XII `R1`–`R4`). Cross-provider AI review is not independent human peer review, and nothing below was checked by a human specialist.

## What was built

| Item | File |
| --- | --- |
| Registry (12 problems, `schema_version = 1`) | [`docs/benchmarks/open-problems.toml`](../../docs/benchmarks/open-problems.toml) |
| Format, status vocabulary and mechanical checks | [`docs/benchmarks/OP-SCHEMA.md`](../../docs/benchmarks/OP-SCHEMA.md) |
| Loader, validator, summary and Markdown helpers | [`scripts/open_problems.py`](../../scripts/open_problems.py) |
| Portal wiring (`check_open_problems`) | [`scripts/portal.py`](../../scripts/portal.py) |
| Site page and filter script | [`scripts/site_open_problems.py`](../../scripts/site_open_problems.py) |
| Site integration (build, sitemap, navigation, homepage, styles, footer) | `scripts/site.py`, `scripts/site_theme.py`, `scripts/site_pages.py`, `docs/site.md` |
| Tests | [`scripts/test_open_problems.py`](../../scripts/test_open_problems.py) (31 tests), `scripts/test_site.py` (64 tests, 12 new) |

`docs/benchmarks/classical-constants.toml`, `docs/benchmarks/arithmetic-families.toml`, `docs/registry/`, `papers/` and `scripts/arithmetic_engine/` are unchanged.

## Deviations from the assignment brief (please review)

1. **Identifier prefix `EOP`, not `OP`.** The result registry already has the family `OP` (`OP-01` to `OP-22`, see `docs/registry/OP.toml` and `portal.FAMILIES`). Reusing `OP-01`… would make every mention of a registry result ambiguous, would be rewritten into a link to the wrong result by `site_theme.md_inline`, and would be silently accepted by `portal.check_id_mentions`. The registry therefore uses `EOP-01`… (external open problem). The file name, schema name and `/open-problems/` URL are as requested. A unit test asserts that no `EOP` identifier matches the portal result pattern.
2. **Benchmark links corrected.** The brief links ln 2, π and *e* to `BC-01`, `BC-02` and `BC-03`. In the fixed roster these are √2, √3 and √5; ln 2 is `BC-09`, π is `BC-08` and *e* is `BC-16`. The registry uses the true identifiers, and a test checks the names.
3. **Barrier atlas path.** Barriers are in `docs/atlas/barriers.toml`, not `docs/registry/barriers.toml`. The validator reads the former.
4. **Single status field.** The brief allows `external_status` or `project_status`. The registry uses `project_status` (what published theorems and registered results establish) and a separate free-text `tracker_status` (what the tracker or source says), plus `internal_progress` and `internal_evidence`. This keeps the external verdict, the project status and the repository's own work apart.
5. **Build flag.** `scripts/site.py` takes `--out`, not `--output`.

## Schema and status vocabulary

Exactly six `project_status` values: `Open`, `Partially resolved`, `Conditional`, `Internal analogue only`, `Resolved with formal proof`, `Resolved in written proof`. The validator enforces: fixed field set and types; consecutive permanent identifiers; unique titles; the forbidden-character set of the benchmark schema (backslash, dollar, asterisk, backtick, vertical bar); every `BC`, `BF`, `BA`, registry and `EOP` identifier resolving, inline and in link lists; manuscripts present in `papers/manifest.toml` or `papers/CANDIDATES.md`; notes existing; sources with a year; tracker identifiers for Erdős Problems needing a matching link; https links to a fixed list of public hosts only; `internal_evidence` no stronger than the strongest linked registry result; `Partially resolved` needing both a decided and a remaining part; `Internal analogue only` needing linked registered results and no decided part; and resolved statuses needing a published source or registry id and proof-level evidence. A test confirms that an analogue cannot be promoted to a resolution.

## Initial portfolio and baseline statuses

| ID | Problem | Project status | Basis |
| --- | --- | --- | --- |
| EOP-01 | Ternary normality of Stoneham `α₂,₃` | Open | Bailey–Borwein 2012: not 6-normal; base 3 stated as unknown. Repository: ST-10 superlinear ternary complexity (Paper proof). |
| EOP-02 | Radix classification of Stoneham numbers | Partially resolved | Normal in base b, not in base bc (published). Other bases open. |
| EOP-03 | Erdős #68, irrationality of the sum of 1/(n! − 1) | Open | Open per Kovač–Tao and mirrors; no repository result. |
| EOP-04 | Erdős #264, irrationality sequences | Partially resolved | Kovač–Tao 2025: `2^n` is not one. Open: `n!`, which contains EOP-03 (b_n = −1). |
| EOP-05 | Erdős #406, powers of 2 with ternary digits 0 and 1 | Open | Open; Saye's range is a finite computation. No repository result. |
| EOP-06 | Binary normality of the Erdős–Borwein constant | Open | Only irrationality is published; GF-127 gives positive lower word frequency (Paper proof). |
| EOP-07 | Borel's conjecture (irrational algebraic numbers) | Internal analogue only | GF-101 and GF-94 treat algebraic numbers over a transcendental field, not over the rationals. |
| EOP-08 | Normality of ln 2 (`BC-09`) | Internal analogue only | GF-216 treats ordered protected-prime heads, not ln 2. |
| EOP-09 | Normality of π (`BC-08`) | Open | Finite certificate (GF-130) only. |
| EOP-10 | Normality of *e* (`BC-16`) | Internal analogue only | GF-110 and GF-121 are information-rate and count results, not digit frequencies. |
| EOP-11 | Explicit normal numbers with bounded partial quotients | Partially resolved | Existence is published (Kaufman, Queffélec–Ramaré); explicit named constants open. GF-46, GF-101 and GF-126 are computable selections. |
| EOP-12 | Reciprocal Fermat constant and divisibility chains | Partially resolved | Repository results only (GF-298 Paper proof, GF-342 Lean-supported, GF-343 finite enclosure); no external classification located, priority audit against Sude pending (Campaign VII `J2`). |

No entry is `Conditional` or resolved. The `status_checked` field of each card records how its external status was checked. None was verified by reading a tracker page or a primary paper in this phase: statuses come from arXiv listings, secondary mirrors of the trackers and the repository's own literature audit. They should be re-verified against the primary sources, in particular the exact tracker wording of the `EOP-04` definition. Only `EOP-03` and `EOP-04` carry a `FormalConjectures` reference, and the file names follow the library's `ErdosProblems/N.lean` convention without having been fetched.

## Cross-link checks

Every `bc_ids`, `bf_ids`, `registry_ids`, `barrier_ids`, `manuscripts` and `notes` entry is resolved by `scripts/open_problems.py check`, which `python scripts/portal.py check --strict` runs. On the site, constants and families link to the Progress page anchors `#roster` and `#families`, registered results to `docs/results.md`, barriers to the atlas, current manuscripts to their site pages (others to the repository tree) and notes to the repository. The test suite resolves every on-site link and anchor of the new page.

## Public and private separation

The registry source and the generated page contain no private search directories, database files, build hosts, loopback addresses, engine logs or engine dumps. Three layers enforce this: `open_problems.validate` rejects the patterns in every string of the registry; `build_site` rejects them in the generated page and script before writing; and `scripts/test_site.py` scans every generated HTML, script, stylesheet, sitemap and robots file for the same patterns. The host-name pattern is checked on the new page and script only, because the existing public glossary legitimately defines the term "Hail verification gate". No finite digit statistic from any engine is used to set a status.

## Design and accessibility

One `h1` and one `main`, a skip link, a table of contents, an overview table that becomes labelled records below 40em, cards with `aria-labelledby`, status shown as text plus a distinct typographic mark (not colour alone), light and dark schemes through the existing tokens, and keyboard-reachable scroll regions. The filters (status, domain, text) are a hidden form that `open-problems.js` reveals; without JavaScript the page is complete and a `noscript` note says so. The script reads and writes only the URL query. The site still loads no external fonts or trackers, and now has exactly two optional scripts, which the existing script test was extended to allow by page. A phone-width render (390 px) was inspected.

## Receipts (Windows, `PYTHONUTF8=1`, 2026-12-04)

- `python -m unittest test_open_problems test_site` (run from `scripts/`): 95 tests, OK (31 + 64).
- `python scripts/portal.py check --strict`: `Portal verified: 526 registered results, 390 Markdown files, links, anchors, identifiers, topics and figures.`
- `python scripts/open_problems.py check`: `12 problems verified.`
- `python scripts/site.py build --strict --out <temp>`: 39 files written, `open-problems/index.html` and `open-problems.js` present; temporary directory removed.
- `python scripts/site.py glossary-doc --check`, `tools-doc --check` and `bib --check`: current.
- Lean builds and the Linux verification gate were not run: no Lean or paper file changed.
