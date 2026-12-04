# Phase 46 W1-P2: occurrence benchmarks, nine glossary terms, EOP-13 to EOP-15 and site

Agent: `W1-P2-BenchmarksGlossarySite-Sonnet` (`claude-sonnet-5-5 high`). Campaign XII Track P (`P1`, `P2`) and the Campaign VI `EOP` expansion.

Cross-provider AI review is not independent human peer review. This note records what was added and how it was checked. It proves no theorem and changes no evidence label of any registered result.

## What changed

| Area | Files |
| --- | --- |
| Occurrence registry and schema | [occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml), [OCCURRENCE-SCHEMA.md](../../docs/benchmarks/OCCURRENCE-SCHEMA.md), [occurrence_benchmarks.py](../../scripts/occurrence_benchmarks.py), [test_occurrence_benchmarks.py](../../scripts/test_occurrence_benchmarks.py) |
| External open problems | [open-problems.toml](../../docs/benchmarks/open-problems.toml), [OP-SCHEMA.md](../../docs/benchmarks/OP-SCHEMA.md), [open_problems.py](../../scripts/open_problems.py), [test_open_problems.py](../../scripts/test_open_problems.py) |
| Glossary | [glossary.toml](../../docs/data/glossary.toml), [glossary.md](../../docs/glossary.md) (regenerated) |
| Public site | [site_occurrence.py](../../scripts/site_occurrence.py), [site_pages.py](../../scripts/site_pages.py), [site_open_problems.py](../../scripts/site_open_problems.py), [site.py](../../scripts/site.py), [test_site.py](../../scripts/test_site.py) |
| Wiring | [portal.py](../../scripts/portal.py) (`check_occurrence_benchmarks` in `portal.py check`), [pages.yml](../../.github/workflows/pages.yml) (new test step) |

The 50-constant roster, the 27 families, `docs/registry/`, `papers/`, `NormalityChecker/` and `scripts/arithmetic_engine/` were not touched. `test_arithmetic_api_skill.py` expected twelve `EOP` rows and now expects fifteen. That is the only change outside the stated scope.

## P1: the occurrence registry

Each row is a triple (constant, radix, target digit or word) with the five questions of the schema kept apart: `known_infinite_occurrence`, `strongest_lower_count`, `positive_lower_frequency`, `exact_limiting_frequency` and `gap_bounds`. It also records `alignment_scope`, a `source`, one of the seven evidence labels and a `strength_class` (`elementary`, `literature`, `repository` or `open`) that stops a trivial consequence of irrationality from reading as a result about a constant. The validator links each row to the roster (`BC`), the families (`BF`), the external problems (`EOP`) and registered results, and enforces the evidence mapping used by the open-problems registry.

The baseline has 28 rows over eight targets of the Phase 46 list. 11 rows prove something and 17 are open.

| Constant | Bases | What the rows record |
| --- | --- | --- |
| √2 (`BC-01`) | 2, 3, 10 | Binary: infinite occurrence from irrationality and the power count of Bailey, Borwein, Crandall and Pomerance 2004 (External input). Bases 3 and 10, and every word: open (EOP-14, EOP-13). |
| π (`BC-08`) | 2, 3, 4, 10 | Binary logarithmic count from a finite irrationality exponent (External input). Everything else open. |
| ln 2 (`BC-09`) | 2, 3, 4, 10 | Binary logarithmic count from CC-05 (Kernel-verified). Everything else open. |
| e (`BC-16`) | 2, 3, 4, 10 | Binary logarithmic count from the irrationality exponent 2 (External input). Everything else open. |
| α₂,₃ (`BC-49`) | 2, 3, 6, 20, 40 | Base 2: normal, so occurrence, positive lower frequency and exact frequency are proved (Kernel-verified, ST-01, ST-08, ST-11). Base 3: open (EOP-01). Base 6: digit 0 has positive lower frequency (GF-396), the other words are open. Bases 20 and 40: every word has positive lower frequency (GF-365, Paper proof), exact frequency open. |
| α₃,₅ | 6 | Every word has positive lower frequency (GF-365). |
| E(2) (`BC-37`) | 2 | Every word has positive lower frequency (GF-134, Lean-supported paper proof), with moving-window gap information. Exact frequency and bounded gaps open. |
| Reciprocal Fermat F | 2 | Exact limiting word laws, positive limiting frequency of every word and a geometric gap bound (GF-298, Paper proof). The laws are nonuniform, so this is not normality. |

Honesty rules that the tests enforce:

- No row for π, ln 2, e or √2 claims a positive lower frequency or an exact frequency, matching the roster, where all five properties are open.
- Infinite occurrence of a binary digit of an irrational number is stated in `notes` as elementary, never as a breakthrough.
- A finite certificate or a conditional theorem never decides a status field. The registry has no such row.
- Base 6 for α₂,₃ is the one place where a lower frequency is proved and normality is excluded (upper frequency of the digit 0 at least about 0.2075, above 1/6). Whether that frequency exists is recorded as open.

## Campaign VI: `EOP-13` to `EOP-15`

`EOP-01` to `EOP-12` are unchanged. A new domain `digit_occurrence` holds the first two.

- **`EOP-13`, Mahler's Cantor-set question.** Source: Mahler, *Some suggestions for further research*, Bull. Austral. Math. Soc. 29 (1984), 101–108 (DOI linked). Status Open. The Mahler text found online was a partly garbled scan and was not read in full, so the entry states the standard formulation and says so. An elementary reduction is recorded as unregistered: an irrational algebraic number with finitely many ternary digits 1 gives an irrational algebraic point of the Cantor set after a shift and rescaling, so the question is the digit-1, base-3 case of `EOP-14`.
- **`EOP-14`, weak Borel occurrence problem.** Sources: Borel 1950, Adamczewski and Bugeaud 2007, Bailey, Borwein, Crandall and Pomerance 2004. Status Open. The statement is for b ≥ 3, so the binary facts that follow from irrationality are not claimed. It asks for no frequency, which separates it from `EOP-07` (full normality).
- **`EOP-15`, Erdős Problems #257.** Tracker page and Formal Conjectures file linked. Status Partially resolved, with the decided part named by source: Erdős 1948 for the set of all positive integers, and the divisibility-chain subclass proved in the repository from the `GF-342` denominator identity (Paper proof, W1-O1 Section 6, no first-in-literature claim). The prime-support case is credited to a 2025 unrefereed Tao–Teräväinen preprint as recorded in W1-O1, and is External input, not a repository result. Borwein 1991 and 1992 and Erdős–Graham 1980 are cited as sources that were not re-read. The general infinite-set question stays in `open_part`.

What was not verified: the `erdosproblems.com/257` page itself (only a mirror and citing papers were read), the Erdős 1948, Erdős–Graham and both Borwein texts, the Mahler text, and the Formal Conjectures file contents. Each entry's `status_checked` says this. The Borwein page ranges and the Zeilberger–Zudilin and Euler references in the occurrence registry come from memory and a search listing and should be checked against the journals before any external citation.

## P2: the nine glossary terms

Eight entries are new and the ninth, disjunctivity, already existed and was enriched (cross-links to the new terms, one more link, new aliases) without a duplicate slug.

| Term | Slug | Class |
| --- | --- | --- |
| Full-alphabet recurrence | `full-alphabet-recurrence` | Specialized project convention |
| Word recurrence | `word-recurrence` | Standard terminology |
| Disjunctivity | `disjunctive` (enriched) | Standard terminology |
| Lower and upper word frequency | `lower-and-upper-word-frequency` | Standard terminology |
| Quantitative occurrence | `quantitative-occurrence` | Specialized project convention |
| Syndetic occurrence | `syndetic-occurrence` | Standard terminology |
| Missing-digit and forbidden-word sets | `missing-digit-and-forbidden-word-sets` | Specialized project convention |
| Uniform-component coverage | `uniform-component-coverage` | Project-specific terminology |
| Formal proof coverage | `formal-proof-coverage` | Workflow and evidence terminology |

The two project-specific terms mark the project-specific part and the established part separately, and `test_site.py` checks that they do. The glossary has 93 terms.

## Public site

The occurrence table is on the Progress page (section `occurrence`) and a count summary with a link is on the Problem registry page. Both are rendered by `site_occurrence.py` from the validated registry. Every status is written as text, open cells are only dimmed, the table sits in a focusable scroll region and stacks at narrow widths through the existing `records` styles. The registry page lists the three new problems and a new domain filter.

Public/private receipts: the registry, the schema, the rendered progress and registry pages and the script are scanned for `/home/`, `NormalitySearch`, `hail`, `127.0.0.1`, `8764`, `.sqlite`, `localhost` and the other literals of `test_site.py`, and `site.py` rescans the rendered section on every build. No Explorer catalogue data, engine record, host or port is read or rendered.

## Verification run (Windows, `PYTHONUTF8=1`)

| Command | Result |
| --- | --- |
| `python -m unittest discover -s scripts -p "test_occurrence_benchmarks.py"` | 31 tests, OK |
| `python -m unittest discover -s scripts -p "test_open_problems.py"` | 57 tests, OK |
| `python -m unittest discover -s scripts -p "test_site.py"` | 72 tests, OK |
| `python -m unittest discover -s scripts -p "test_arithmetic_api_skill.py"` | 23 tests, OK, 15 `EOP` rows load |
| `python scripts/portal.py check --strict` | verified, 581 results |
| `python scripts/site.py build --strict --out <temp>` | built, temp directory removed |
| `python scripts/site.py glossary-doc --check` | current |

No Lean, LaTeX or Hail run was needed, since no Lean statement changed.
