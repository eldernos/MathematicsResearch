# Phase 43 Wave I, Track U: glossary and accessibility audit receipt (`W1-U-Glossary-Sonnet`)

Branch `t3/phase-43-glossary-site`, from `428e434`. Implementation sub-agent: Claude Sonnet 5.5. This receipt records what was audited, what was built, what is deliberately not touched, and the verification evidence. It changes no registry result, evidence label, benchmark status, atlas record, manuscript or README.

## Scope and ownership

The track adds one authoritative glossary source, a validated renderer, a standalone searchable glossary page on the public site, a repository view and unobtrusive first-use links. Files created or changed:

- Created: `docs/data/glossary.toml` (source), `docs/glossary.md` (generated view), `scripts/site_glossary.py` (loader, validator, page, script, Markdown), `notes/phase43/w1-glossary-audit-sonnet.md` (this receipt).
- Changed: `scripts/site.py` (glossary build step, sitemap section, `glossary-doc` command, strict integrity check), `scripts/site_theme.py` (navigation entry, stylesheet rules, footer wording, `gl()` and `gl_links()` helpers, optional link on evidence marks), `scripts/site_pages.py` (first-use links), `scripts/test_site.py` (tests), `docs/site.md` and `docs/README.md` (maintenance documentation).
- Not touched, as instructed: `docs/registry/*`, `docs/atlas/*`, `docs/benchmarks/*.toml`, `docs/data/tools.toml`, `docs/tools.md`, `scripts/representation_synthesis.py`, `papers/*`, `README.md`, and `.github/workflows/pages.yml`.

## Audit of the site generator (before any change)

- `scripts/site_theme.py` holds the stylesheet (`STYLE`, light and dark variables under `prefers-color-scheme`), the navigation tuple `NAV`, the page shell `page()` and the inline helpers. `scripts/site_pages.py` renders the overview, results, progress, tools, framework, verification and open-problem pages and owns the pattern used here for a TOML-sourced page (`load_tools`, `validate_tools`, `tools_markdown`). `scripts/site.py` renders manuscript pages and the bibliography, writes the sitemap, and exposes `build`, `bib` and `tools-doc`.
- Existing tests required: no script other than JSON-LD on any page, one `h1` and one `main`, every navigation label on every page with exactly one `aria-current`, no external URL or font in the stylesheet, the review statement on every page, and a sitemap of exactly the landing page, the section pages and the manuscripts. The glossary respects each of these. The single changed expectation is the script rule: `glossary.js` is the only script on the site, it is loaded by `glossary/index.html` alone, and the page is complete without it.
- `scripts/portal.py` result-identifier recognition covers ST, LS, MW, CR, DS, AC, CC, SY, OP and GF only. The glossary therefore has its own recognizer for BA, BC, BF, EA and TPL identifiers, validated against `docs/atlas/barriers.toml`, `docs/benchmarks/classical-constants.toml`, `docs/benchmarks/arithmetic-families.toml`, `docs/atlas/expansions.toml` and `notes/phase38/representation-graph.json`.
- `.github/workflows/pages.yml` runs `test_site.py`, `site.py bib --check`, `site.py tools-doc --check` and the strict build. It has no `glossary-doc --check` step. The workflow file was outside this track's ownership, so the step is recommended but not added. `GlossaryTests.test_markdown_view_is_current_and_anchored` runs the same check inside `test_site.py`, which the workflow does run.

## Terminology audit

The terms were gathered from the repository itself, not from memory: `docs/research-objectives.md`, `docs/framework.md`, `docs/principal-results.md`, `docs/survey.md`, the registry (`docs/results.md`), the expansion, barrier and convergence atlases, the benchmark records and their schemas, `docs/tools.md`, the manuscripts' verification vocabulary, and the Phase 38 to Phase 42 notes and ledgers. Selection rule: a term is included when the project introduces it, specializes a standard term, fixes a notation or convention a reader needs to read a statement correctly, or names a workflow or evidence concept. Elementary mathematics is excluded. Where one symbol carries several meanings, the glossary says so rather than choosing one. For example *M*<sub>*b*</sub> names a zero-orbit subgroup in some results and a multiplier subring in others, and *M*<sub>*N*</sub> is the largest atom index of a block, not a digit count. Definitions of *K*<sub>*b*</sub>, *M*<sub>*b*</sub> and *D*<sub>*b*</sub> copy the established statements and introduce no equivalent.

Classification follows the five classes required by the brief. A term that mathematicians already use (for example normal number, disjunctive sequence, discrepancy, finite-state dimension) is classed as standard terminology and records only the convention the project relies on. No entry claims that the project invented a standard term.

### Entries by topic

| Topic | Entries |
| --- | --- |
| Representation and approximation | 17 |
| Arithmetic grouping | 10 |
| Digit formation | 11 |
| Distributional theory | 20 |
| Verification and navigation | 17 |
| **Total** | **75** |

### Entries by terminology class

| Class | Entries |
| --- | --- |
| Project-specific terminology | 37 |
| Project-specific notation | 6 |
| Specialized project convention | 9 |
| Standard terminology | 6 |
| Workflow and evidence terminology | 17 |

### Entry directory

| Term | Slug | Topic | Class |
| --- | --- | --- | --- |
| Adelic masking | `adelic-masking` | Representation and approximation | Project-specific terminology |
| Arithmetic frontier | `arithmetic-frontier` | Representation and approximation | Specialized project convention |
| Arithmetic representation | `arithmetic-representation` | Representation and approximation | Specialized project convention |
| Barrier and barrier atlas (BA identifiers) | `barrier-identifiers` | Verification and navigation | Workflow and evidence terminology |
| Benchmark constants (BC identifiers) | `benchmark-constants` | Verification and navigation | Workflow and evidence terminology |
| Benchmark families (BF identifiers) | `benchmark-families` | Verification and navigation | Workflow and evidence terminology |
| Boundary-flux transport | `boundary-flux-transport` | Digit formation | Project-specific terminology |
| Cap-two and cap-M constructions | `cap-two-and-cap-m` | Distributional theory | Project-specific terminology |
| Carry seam | `carry-seam` | Digit formation | Project-specific terminology |
| Cellwise annihilator lattice | `cellwise-annihilator-lattice` | Distributional theory | Project-specific terminology |
| Chronological rewrite and non-chronological transformation | `chronological-rewrite` | Representation and approximation | Project-specific terminology |
| Collective remainder | `collective-remainder` | Distributional theory | Project-specific terminology |
| Completed packet | `completed-packet` | Arithmetic grouping | Project-specific terminology |
| Completion deadline | `completion-deadline` | Arithmetic grouping | Project-specific notation |
| Conditional | `conditional` | Verification and navigation | Workflow and evidence terminology |
| Control and initially unresolved cohorts | `control-and-unresolved-cohorts` | Verification and navigation | Workflow and evidence terminology |
| Correlated normal heads | `correlated-normal-heads` | Distributional theory | Project-specific terminology |
| Coupled recoding | `coupled-recoding` | Digit formation | Project-specific terminology |
| Cross-provider adversarial review | `cross-provider-adversarial-review` | Verification and navigation | Workflow and evidence terminology |
| Cyclotomic resonance and cells | `cyclotomic-resonance-cell` | Distributional theory | Project-specific terminology |
| Denominator rate | `denominator-rate` | Representation and approximation | Specialized project convention |
| Disjunctive | `disjunctive` | Distributional theory | Standard terminology |
| Displaced arrival | `displaced-arrival` | Digit formation | Project-specific terminology |
| Dither barrier | `dither-barrier` | Digit formation | Project-specific terminology |
| Exact normality order | `exact-normality-order` | Distributional theory | Specialized project convention |
| Expansion atlas (EA identifiers) | `expansion-atlas` | Verification and navigation | Workflow and evidence terminology |
| External input | `external-input` | Verification and navigation | Workflow and evidence terminology |
| Extreme interval discrepancy | `discrepancy` | Distributional theory | Standard terminology |
| Finite certificate | `finite-certificate` | Verification and navigation | Workflow and evidence terminology |
| Finite-depth extremal-endpoint principle | `extremal-endpoint-principle` | Distributional theory | Project-specific terminology |
| Finite digit statistics | `finite-digit-statistics` | Verification and navigation | Workflow and evidence terminology |
| Finite-state dimension | `finite-state-dimension` | Distributional theory | Standard terminology |
| Finite-state information distance | `information-distance` | Distributional theory | Project-specific terminology |
| Hail verification gate | `hail-verification-gate` | Verification and navigation | Workflow and evidence terminology |
| Kernel-verified | `kernel-verified` | Verification and navigation | Workflow and evidence terminology |
| Lambert value and stretch | `lambert-stretch` | Digit formation | Project-specific notation |
| Lean-supported paper proof | `lean-supported-paper-proof` | Verification and navigation | Workflow and evidence terminology |
| Moment cancellation | `moment-cancellation` | Representation and approximation | Specialized project convention |
| Native clock and native row | `native-clock-and-row` | Representation and approximation | Specialized project convention |
| Normal, L-normal and simply normal | `normal-and-simply-normal` | Distributional theory | Standard terminology |
| Numerical translation kernel | `translation-kernel` | Distributional theory | Project-specific notation |
| Open | `open-evidence` | Verification and navigation | Workflow and evidence terminology |
| Open group | `open-group` | Arithmetic grouping | Project-specific terminology |
| Oriented residue automaton | `oriented-residue-automaton` | Distributional theory | Project-specific terminology |
| Overlapping and aligned words | `overlapping-and-aligned-words` | Distributional theory | Specialized project convention |
| Packed raw residue | `packed-raw-residue` | Digit formation | Project-specific terminology |
| Packet support and packet overlap | `packet-support-overlap` | Arithmetic grouping | Project-specific terminology |
| Paper proof | `paper-proof` | Verification and navigation | Workflow and evidence terminology |
| Pareto frontier of representations | `pareto-frontier` | Representation and approximation | Standard terminology |
| Positive arithmetic partition | `positive-arithmetic-partition` | Arithmetic grouping | Project-specific terminology |
| Positive uniform coverage and upper discrepancy bound | `coverage-and-upper-bound` | Distributional theory | Specialized project convention |
| Pre-clearing and post-clearing orbit | `pre-and-post-clearing-orbit` | Representation and approximation | Project-specific terminology |
| Precision budget | `precision-budget` | Representation and approximation | Project-specific notation |
| Prime-band cancellation | `prime-band-cancellation` | Representation and approximation | Project-specific terminology |
| Protected prime | `protected-prime` | Representation and approximation | Project-specific terminology |
| Quadratic arithmetic clock | `quadratic-arithmetic-clock` | Distributional theory | Project-specific terminology |
| Radix-supported denominator depth | `radix-supported-denominator-depth` | Representation and approximation | Project-specific terminology |
| Rational radix-orbit model | `rational-orbit-model` | Representation and approximation | Specialized project convention |
| Rauzy-deterministic numbers | `rauzy-deterministic-numbers` | Distributional theory | Standard terminology |
| Raw arrivals | `raw-arrivals` | Digit formation | Project-specific terminology |
| Reduced dyadic depth | `reduced-dyadic-depth` | Arithmetic grouping | Project-specific notation |
| Representation template | `representation-template` | Representation and approximation | Project-specific terminology |
| Reset and reset defect | `reset-and-reset-defect` | Arithmetic grouping | Project-specific terminology |
| Result identifiers (GF, CC, ST, …) | `result-identifiers` | Verification and navigation | Workflow and evidence terminology |
| Selective localization | `selective-localization` | Arithmetic grouping | Project-specific terminology |
| Shifted denominator depth | `shifted-denominator-depth` | Representation and approximation | Project-specific terminology |
| Signed-digit pricing | `signed-digit-pricing` | Digit formation | Project-specific terminology |
| Source-disjoint matching | `source-disjoint-matching` | Digit formation | Project-specific terminology |
| Subset-sum bank | `subset-sum-bank` | Arithmetic grouping | Project-specific terminology |
| Template identifiers (TPL) | `tpl-identifiers` | Verification and navigation | Workflow and evidence terminology |
| Terminal carry | `terminal-carry` | Digit formation | Project-specific terminology |
| Unfinished aggregate | `unfinished-aggregate` | Arithmetic grouping | Project-specific terminology |
| Uniform head cutoff | `uniform-head-cutoff` | Distributional theory | Project-specific terminology |
| Usable observation window | `usable-observation-window` | Representation and approximation | Project-specific terminology |
| Zero-orbit subgroup | `zero-orbit-subgroup` | Distributional theory | Project-specific notation |

## What each entry contains

Every entry has a term (and notation where it has one), a one-sentence plain explanation (`short`), a precise definition, why it matters, a distinction or common misunderstanding, related terms, identifiers of registry, atlas, benchmark or graph records, repository links with their anchors, and its terminology class. A small example is present where it clarifies (8 entries have one). Machine validation (`validate_glossary`) rejects an empty required field, an unknown group or class, a duplicate slug or term, a related slug that does not exist, an identifier that does not exist in its family's source, a repository link whose file or Markdown anchor does not exist, and any inline HTML other than `<sub>` and `<sup>`.

## Site integration

- **Navigation.** A "Glossary" entry after Framework on every page, with `aria-current` on the glossary page; "Glossary" is also in the overview's "Explore the site" list and the 404 page.
- **Page.** `/glossary/` has an A to Z jump bar (letters with no term are shown as inert dashed boxes), a collapsible topic index, the terminology-class key, and the entries grouped by initial letter. Each entry is an `article` with the stable anchor `#term-<slug>`, a topic pill, a class pill, a concise statement and an expandable section for the definition, example, distinction, related terms and sources.
- **Search and filters.** Instant text search (all words must match, accent-insensitive, aliases and notation included) plus topic and terminology-class filters, a clear button, a live result count (`role="status"`) and a shareable `?q=`, `?topic=` and `?class=` state. Following a `#term-` link to a hidden entry clears the filters and opens it. The controls are `hidden` in the markup and revealed by the script, so a reader without JavaScript sees a complete alphabetical glossary and no inert widgets.
- **First-use links.** Links with a dotted underline from the overview (representative result, framework steps, flagship summaries), results (notation, evidence labels, flagship statements), progress (benchmark, cohorts, K<sub>b</sub>, families, barriers), framework, tools, verification, the papers index and each manuscript page's evidence-label list. Evidence labels on results and verification pages link to their glossary definitions. Registry, benchmark, README and principal-results sources are untouched.
- **Accessibility.** The colour tokens are the existing ones; the new rules reuse them. `GlossaryTests.test_glossary_colours_meet_contrast_in_light_and_dark` checks WCAG contrast of text, muted text, links and visited links on both surfaces, in the light and the dark scheme (at least 4.5:1). Controls have visible labels, at least 2.5rem height, visible focus rings, and the result count is announced politely. Letters and anchors are links with accessible names, the target entry is highlighted by tint and outline (not colour alone), and print hides the controls.
- **Sitemap.** `glossary/` is in `SECTION_PAGES`, so `sitemap.xml` lists it.
- **Strict build.** `site.py build --strict` fails when the source is invalid or when the built output has a duplicate or missing term anchor, no sitemap entry, no `glossary.js`, or a first-use link naming an unknown term or with a wrong relative prefix. A non-strict build still refuses an invalid source.

## Maintenance

`docs/site.md` has a "Maintaining the glossary" section: the field list, the rule for adding a term, never renaming a published slug, regenerating `docs/glossary.md` with `python3 scripts/site.py glossary-doc` and verifying with `--check`.

## Verification

Run on the Windows worktree with Python (the site generator and the portal are standard-library Python; no Lean build is involved because no Lean statement changed, so the Hail gate was not required for this track).

| Check | Result |
| --- | --- |
| `python -B scripts/site.py build --strict --out <tmp>` | exit 0, 37 files. Inspected: glossary navigation entry with `aria-current`, 75 unique `term-` anchors, search field, topic and class filters, sitemap entry for `glossary/`, light and dark CSS rules. Output directory deleted afterwards. |
| `python -B scripts/site.py glossary-doc --check` | `docs/glossary.md is current` |
| `python -B -m unittest discover -s scripts -p "test_*.py"` | 419 tests, all pass, including the 18 new `GlossaryTests` and the updated design-system and page tests |
| `python -B scripts/portal.py check --strict` | `Portal verified: 461 registered results, 327 Markdown files, links, anchors, identifiers, topics and figures.` |
| `python -B scripts/site.py tools-doc --check` and `bib --check` | both current |
| `git diff --check` | exit 0 (only the repository's usual LF to CRLF working-copy warning) |

Not run: a browser rendering of the page. The search script was checked by its markup contract and a static scan, not by driving it in a browser, so its behaviour in a real browser is untested here.


## Limits of this review

The glossary states what the repository's own records say. Its link, anchor and identifier checks are mechanical. The mathematical wording of each definition was derived from the registry statements, the atlases and the notes cited in the entry by one AI model and has not been independently re-derived by a second model or by a human. Cross-model review is not independent human peer review. A reader who finds a definition that differs from the linked statement should treat the linked statement as authoritative and open an issue. The deployed workflow lacks a `glossary-doc --check` step (recommended addition for the integrating phase).

## Repair pass (Phase 43 Wave I, R5 Campaign VIII)

Repairs from `notes/phase43/r5-review-u-p1-p3-gemini.md` §1, all applied:

- `discrepancy` and `rauzy-deterministic-numbers` reclassified from project-specific notation to standard terminology (class counts above updated: notation 8 to 6, standard 4 to 6).
- `finite-state-dimension`: rates are normalized by log *b* (bits per digit only in base 2), and normality is equivalent to lower dimension dim<sub>FS</sub> = 1, not to strong dimension 1.
- `zero-orbit-subgroup`: Fix<sub>*b*</sub> = {*x* ∈ ℝ : (*b* − 1)*x* ∈ ℤ} = ℤ/(*b* − 1).
- Italics and superscript fixes in `exact-normality-order`, `finite-state-dimension` and the `carry-seam` link label; `notation` benchmark values added to `external-input` and `open-evidence`; mutable corpus totals (135 barrier records, 45 expansion records, 27 families) removed from the barrier atlas entry, `expansion-atlas` and the arithmetic-family benchmark aliases.
- `GLOSSARY_JS`: `decodeURIComponent` is wrapped in `safeDecode`, and an A–Z jump link into a letter section hidden by an active filter clears the filters.
- Wave IV sync points (m1.5) remain open by design: refresh `boundary-flux-transport` after `GF-273` is updated, mention the S0 elementary bank in `subset-sum-bank`, and add `glossary-doc --check` to `.github/workflows/pages.yml`.
