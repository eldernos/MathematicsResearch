# Phase 35 design review: README and research site redesign

This is the durable record of the Track M public-presentation assignment (M1 to M10). The work is on branch `t3/phase-35-public-design`, built from the verified Phase 34 head `29eb2f6`. It has not been pushed, deployed or merged.

The Sonnet design commit was recovered after Antigravity reported a third-party quota limit during the final capture and reporting pass. The screenshots below show Sonnet's implementation before the Phase 35 mathematical data were refreshed. The integrated branch keeps the layout and adds the upgraded E(4) statement, historical README anchor links, the fifth affine utility and links between the tools and the constraint inventory. [Integrated phase checkpoint](README.md) · [Tool commands](toolbox-cli.md)

## Direct Sonnet signoff

The owner authorized a final pass by Claude Sonnet 5.5 at high reasoning through direct Anthropic. The review began at `910a8f8` and signed off with the mobile repair in `a9ce69a`. The Tools routing, Progress objective and Papers manuscript tables display as stacked records below 40em, with their detail labels visible. The CLI descriptions now match sample runs of all five commands. The affine example returns source length 17, index 8968 and charge three.

Sonnet checked internal navigation across all eight destinations, manuscript archive links and digests, the strict 35-file build, the generated tools document and the site tests. It rendered the page types at 360 pixels. The remaining checks include screen readers, forced colours, physical devices and external alphaXiv resolution. [Tool commands](toolbox-cli.md) · [Verification](verification.md)

## Configuration actually used

- **Model.** Claude Sonnet 5.5 with high reasoning, run through the Antigravity harness inside T3 Code. No other model produced any design decision, copy or code in this assignment. No subagent was used.
- **Design skill.** The installed Impeccable skill, version 4.3.1, read from `C:/Users/chaos/.codex/plugins/cache/openai-curated-remote/impeccable/4.3.1/skills/impeccable/SKILL.md`. Applied: the skill's modes (Read for the documents, Operate for the benchmark and tools tables), `reference/new-work.md`, `reference/operate.md` and `reference/craft-floor.md`. `impeccable context` ran through the skill's launcher and reported no `PRODUCT.md` or `DESIGN.md`. `impeccable detect` ran once on the built pages.
- **Substitutions, stated because the skill expects otherwise.** The skill asks for an init interview, a concept-seed decision board and a finish-review subagent. The directive supplied the brief (Track M2 to M8) and authorized implementation, the requester was not available to answer, and the assignment forbids delegation. So the work took the code-led path, with the brief as the direction contract, and the finish review was an in-thread pass. No `PRODUCT.md` or `DESIGN.md` was written. The design decisions are recorded in this file and in [docs/site.md](../../docs/site.md#design-system).

## Problems in the existing presentation

Measured on the live-equivalent build of the Phase 34 head (before screenshots below).

| Problem | Evidence |
| --- | --- |
| The landing page opens with four dense theorem paragraphs before it says what the project is | Home page: 5,607 px tall, about 1,500 words, 74 links, seven sections. The four standing objectives do not appear on it |
| Navigation does not name destinations | The five header links were "Theorems", "Browse results", "Benchmarks", "Manuscripts" and the repository. Three scrolled the same page, and "Benchmarks" led to four constants. The 50-constant progress record existed only as a 49 KB generated Markdown file on GitHub. There was no current-page marker |
| One page served every purpose | Theorems, framework, benchmark summary, manuscript table, process statement and collaboration all sat on the home page |
| Source links were noisy | Each flagship ended in a run of repeated identifiers, for example "GF-116 · Lean-supported paper proof · GF-116 proof · GF-117 · …" |
| The README repeated results and mixed purposes | 706 lines, of which 415 are prose before the collapsed declaration index. The ordinary *E*(4) bound 1989/2000 appears five times on the front page, and the stronger Phase 34 bound once. GF-116 is cited five times in it |
| The README did not lead with a self-contained theorem | It opened with a badge, a general sentence and a 12-item link line, then "Phase 34 results" |
| No place for the tools | No tools page, no route from a researcher's starting point to a method |
| The result browser was a flat scroll | All 336 results, open, in one list |

## Information architecture

Eight destinations, each with one purpose, in the same order in the header on every page, with the current page marked.

| Destination | Purpose | Replaces |
| --- | --- | --- |
| Overview (`/`) | What the project studies, one theorem, the four objectives, how the pieces fit, six flagships, what remains open | The old home page |
| Results (`/results/`) | Six Phase 34 flagships with scope and sources, five earlier theorems, notation, evidence labels, browser by objective and family | "Principal theorems" and the old result browser |
| Progress (`/progress/`) | The fixed benchmark: progress by objective with controls kept apart from unresolved targets, new classifications, quantitative gains, 27 families, barriers, the 50 constants | A four-constant summary and a GitHub-only document |
| Tools (`/tools/`) | A routing table from what a researcher has to a method, four runnable utilities, 13 proof mechanisms with their limits | Nothing |
| Framework (`/framework/`) | The chain of ideas, the rules for combining results, what the conclusions distinguish | "From arithmetic to intrinsic digits" |
| Papers (`/papers/`) | Manuscript table, release and candidate links, how the work was done | The manuscript table and process text on the home page |
| Verification (`/verification/`) | Evidence labels, what Lean checks, how to reproduce | Scattered across README and site footers |
| Open problems (`/open/`) | What is not proved, classical constants, collaboration | "Corrections and collaboration" |

Manuscript pages keep their address, content, metadata, Highwire tags and JSON-LD. Only the shell and the "All manuscripts" link changed. `check_live.py` still finds `headline-results` on the home page, `objectives`, `families` and `evidence` on the results page, and now checks all eight destinations.

## Design decisions

- **Direction.** A reading room for mathematics, not a dashboard: a calm page, a single reading column of about 70 characters, evidence shown as a small typographic mark, no cards, badges or hero metrics. The overview puts the project statement, one complete theorem with its display equations and the route list into the first 900 px at a desktop width.
- **Type.** System serif stack for body text with lining numerals, because mathematical text needs both. System sans for navigation, labels and tables, and system monospace for code. Nothing is downloaded.
- **Colour.** Restrained: a cool neutral ground, near-black ink, one ink-blue accent for links and the current page. Light and dark come from `prefers-color-scheme`. The figure colour convention of the repository is kept for the figures and is not reused for the interface.
- **Evidence labels.** A square mark beside the label text: filled for Kernel-verified, half filled for Lean-supported paper proof, outlined for Paper proof, dotted for Finite certificate, a diamond for External input, dashed for Conditional and Open. The label always carries the meaning. Labels appear beside the statement, not in badges.
- **Theorems.** A statement and sources layout. The statement and its display math are on the left. One line per registry entry (identifier, proof link, evidence label), the Lean declaration and the exact computation are in a narrow right column. Scope, inputs and limits are one collapsed section. Equations are native MathML in blocks that scroll horizontally if needed.
- **Tables.** Hairline rules, tabular numerals and labelled scroll regions. The 50-constant tables become labelled records below 40em, so nothing needs sideways scrolling on a phone.
- **Motion.** None beyond hover colour.

## Before and after

| View | Before | After |
| --- | --- | --- |
| Home, desktop, dark | ![Before: home desktop](design/before-home-desktop.png) | ![After: home desktop](design/after-home-desktop-dark.png) |
| Home, desktop, light | not captured | ![After: home desktop light](design/after-home-desktop-light.png) |
| Home, 375 px | ![Before: home mobile](design/before-home-mobile.png) | ![After: home mobile](design/after-home-mobile.png) |
| Results, desktop | text only: no theorem browser layout | ![After: results desktop](design/after-results-desktop.png) |
| Results, 375 px | text only | ![After: results mobile](design/after-results-mobile.png) |
| Progress, desktop | not on the site | ![After: progress desktop](design/after-progress-desktop.png) |
| Progress records, 375 px | not on the site | ![After: progress mobile](design/after-progress-mobile.png) |
| Tools, desktop | not on the site | ![After: tools desktop](design/after-tools-desktop.png) |

Overview size: 970 words, 23 links in the main region, six sections (before: about 1,500 words, 74 links, seven sections). The detail did not disappear. It moved to the destination that owns it.

## README changes

- **Length.** 476 lines (before 706). Prose before the collapsed declaration index fell from 415 lines and about 8,100 words to 185 lines and about 2,600 words.
- **Lead.** Notation first, then two self-contained statements with their evidence labels, scope, Lean link and proof link: ordinary *E*(4) (GF-144) and the two-frontier theorem (GF-87). Displays are fenced `math` blocks in elementary TeX (`\sum`, `\frac`, `\le`).
- **Kept.** Project identity, the four objectives, the generated family table (`FAMILIES` block), the generated manuscript table (inside a collapsed section), open problems, reading paths, how the research was done, corrections and collaboration, reproduction, attribution and licences, terminology, and the generated declaration index with its markers. The three generated blocks are byte-identical to the Phase 34 head, which `scripts/readme_theorems.lean` and `scripts/portal.py` both depend on.
- **Moved, unchanged.** Phase 34 results, results through Phase 33, the flagship statements, Theorems I to V, the classical-targets table, the five-layer survey with the one-sentence family list, the long open-problem list and the reading paths now live in [docs/principal-results.md](../../docs/principal-results.md). Links were rewritten and every one resolves under `portal.py check`.
- **Anchors.** The README anchors that other documents link to are kept: `research-papers`, `how-the-research-was-done`, `complete-declaration-directory`, `reproduce-and-review`. The README anchors that named individual flagship statements (for example `#a-fixed-binary-digit-deficit`) now exist in docs/principal-results.md. An external link to the old README anchor would land at the top of the README.
- **Superseded bound.** The moved text keeps the weaker 1989/2000 bound for *E*(4), with a reading note that the Phase 34 bound supersedes it.
- **Not checked.** GitHub's renderer. The environment has no way to render GitHub Markdown, so the displays were not seen typeset. They use only constructs the earlier README used, and braces are balanced. AGENTS.md asks for a rendered check, so this remains for the coordinator or owner.

## Tools-page capabilities

Source of truth: [docs/data/tools.toml](../../docs/data/tools.toml). `python3 scripts/site.py tools-doc` writes [docs/tools.md](../../docs/tools.md) from it, and the same file builds `/tools/`. `tools-doc --check` fails when the Markdown is stale, and it validates every cited registry identifier and repository file. The page contains:

- A boundary notice: no tool decides whether a given constant is normal.
- A "Find a method" table: six starting points, the method, what it can give and where it stops.
- Four runnable utilities with the exact commands from the implementation contract (`digits`, `stationary`, `frontier`, `arrivals`), each with input, what it reports, guarantee, where it fails and an example, linking `scripts/research_tools.py` and `notes/phase35/toolbox-cli.md`.
- Thirteen proof mechanisms, each with problem, inputs, assumptions, guarantee, applicable families, a worked example, known limits, registry evidence labels, written proofs, Lean declarations (resolved from the manifest) and exact computations.

## Responsive and accessibility checks

Run on the final build served locally (not persisted):

- **Overflow.** All nine page types at 320, 375 and 390 px: no element extends past the viewport outside its own scroll container.
- **Contrast.** Every text node on all eight destinations, computed against its real composited background, in light and dark: none below WCAG AA (4.5:1, or 3:1 for large text). Body text is above 15:1 and secondary text above 7:1.
- **Keyboard.** The skip link is the first stop and has a visible 2 px focus ring. Navigation and the table-of-contents lists are ordinary links in document order. Scroll regions are focusable.
- **Structure.** One `h1` and one `main` per page, `aria-current="page"` on the current destination, a labelled navigation landmark, table header scope attributes, and no information carried by colour alone. These are asserted in `scripts/test_site.py` on every page.
- **Detector.** `impeccable detect` reported 224 contrast warnings and one padding warning. The contrast warnings come from the detector reading the dark-scheme text colours against a default white background, since it does not resolve `prefers-color-scheme`; the audit above measured the real values. The padding warning concerns the route list, whose links carry their own padding.
- **Not checked.** Screen readers, forced-colours mode and physical devices.

## Generator and test changes

- New `scripts/site_theme.py` (stylesheet, shell, evidence marks, MathML-safe inline helpers) and `scripts/site_pages.py` (the seven new pages and the tools Markdown). `scripts/site.py` keeps the manuscript pages, bibliography and build, and gains `tools-doc`.
- `scripts/portal.py`: the "principal results" note in the generated `docs/results.md` now names both the README and the principal results page, and the generated `docs/benchmarks/progress.md` gains a contents line. No counting rule, benchmark status or registry content changed.
- `scripts/test_site.py`: 32 tests (12 new) covering destinations and navigation, well-formedness, internal links and anchors, privacy and accessibility properties of the stylesheet, table regions, the progress page, overview length, the tools boundary, the tools source and the generated Markdown, and the review statement on every page. `scripts/test_portal.py` passes unchanged (18 tests).
- `.github/workflows/pages.yml` gains a `tools-doc --check` step. `scripts/check_live.py` checks all eight destinations.

## Remaining design limitations

- The tools page describes the four utilities as the implementation contract specifies. Its statements about validation and the absence of expression evaluation, the control examples of `frontier` (`cycle` as a periodic nonnormal control and `champernowne` as a normal control) and the field lists under "It reports" must be reconciled with the implemented CLI and `notes/phase35/toolbox-cli.md`.
- The constraint inventory is not yet connected: the tools page cannot yet go from a constant to its tools through the Phase 35 inventory (Track L5). The routing table is the interim route.
- Flagship statements on the site are curated summaries that duplicate registry text. They are validated by the registry identifiers they cite, not generated from them.
- Manuscript pages still show abstracts as the plain TeX-like text of `metadata.toml`; typesetting them would need a change to that metadata.
- The site has no manual light and dark switch and no search.
- The progress page is long (about 10,000 px on a desktop) because it carries the full constant and family records.
- The site was not deployed or checked on a hosted URL.

## For the coordinator

- **Files the public docs expect from the coordinator**: `scripts/research_tools.py` and `notes/phase35/toolbox-cli.md`. `python3 scripts/portal.py check` currently reports exactly four errors, all missing targets for those two files (from README.md and docs/tools.md). Nothing else fails. Once they exist the check passes.
- **Statements to validate**: the lead *E*(4) statement and its Lean attribution (Lean checks the short-arc confinement of GF-118, reused here for GF-144, as the earlier README did); the six flagship summaries in `scripts/site_pages.py`; the 13 mechanism records in `docs/data/tools.toml`.
- **Verification not run here**: `lake build`, `scripts/readme_theorems.lean`, `scripts/verify.sh` and the Hail gate, as AGENTS.md requires them on `hail`. The declaration index block of the README is byte-identical to the Phase 34 head, so the freshness check should pass.
- **Ledger entry** for `notes/phase35/research-ledger.md`: Assignment 16, Sonnet design workstream. Model: Claude Sonnet 5.5, high. Objective: Track M and L1 to L2 presentation. Status: Proved is not applicable; artifacts delivered, preview and tests passing, GitHub README render and Hail gate outstanding. Location: branch `t3/phase-35-public-design`.

## Preview and build

```sh
python3 scripts/site.py build --out site      # writes the eight destinations and the manuscript pages
python3 -m http.server 8000 --directory site  # then open http://127.0.0.1:8000/
```

Open `site/index.html` directly for a quick look. The site was built from this branch and served on a local port for the screenshots above. The built output is git-ignored and was not committed.
