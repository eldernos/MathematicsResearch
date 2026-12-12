# Research landing site

The static site is organised as ten destinations, each with one purpose. The overview tells a first-time visitor what the project studies, shows one self-contained theorem and routes to the rest. Results holds the principal theorems with notation, scope and sources, and a browser of every registered result. Progress shows the fixed benchmark. Tools explains the proof mechanisms and five runnable utilities. Framework explains how the ideas fit together. Glossary defines the project's terms, notation and evidence labels, with search and filters. Papers lists the manuscripts, whose pages keep their abstracts, version histories, BibTeX entries, downloads and verification maps. Verification explains evidence labels and reproduction. Open problems records what is not proved. The problem registry at `/open-problems/` renders [`docs/benchmarks/open-problems.toml`](benchmarks/open-problems.toml), the external open-problems registry ([format](benchmarks/OP-SCHEMA.md)), with the published or tracker status of each named problem kept apart from the project status and from the repository's own results. Unreleased sources have a separate [candidate index](../papers/CANDIDATES.md).

[Research site](https://eldernos.github.io/MathematicsResearch/) · [Results](https://eldernos.github.io/MathematicsResearch/results/) · [Progress](https://eldernos.github.io/MathematicsResearch/progress/) · [Tools](https://eldernos.github.io/MathematicsResearch/tools/)

## Deployment

The [Research site workflow](../.github/workflows/pages.yml) runs on pushes to `main` and can also run manually. It checks the generator and bibliography, builds in strict mode and deploys using GitHub Pages' GitHub Actions source. Its live check matches the homepage build SHA to the workflow head, checks research navigation and compares the served manuscript PDF digests to the archive records.

## Design system

The design follows a reading brief: calm, scannable, credible to mathematicians, and clear about what is proved.

- **Type.** Body text uses a system serif stack for sustained reading and lining numerals. Navigation, labels and tables use the system sans stack. Code uses the system monospace stack. No font is downloaded.
- **Colour.** A cool neutral ground, near-black ink and one ink-blue accent for links and the current page. Light and dark schemes follow `prefers-color-scheme`. Body text has a contrast ratio above 15:1 and secondary text above 7:1.
- **Evidence labels.** A small typographic mark beside the label text: a filled square for Kernel-verified, half filled for Lean-supported paper proof, outlined for Paper proof, dotted for Finite certificate, a diamond for External input and dashed for Conditional or Open. The label text always carries the meaning.
- **Layout.** A reading column of about 70 characters, a sticky "On this page" list from 62em, and a statement-and-sources layout for theorems. Tables scroll inside labelled regions, and the benchmark tables become labelled records below 40em. Long equations scroll inside their own block.
- **Accessibility.** One `h1` and one `main` per page, a skip link, visible focus rings, `aria-current` on the current destination and no information carried by colour alone. `scripts/test_site.py` checks these properties on every page.

## Build it locally

```sh
python3 scripts/site.py build            # writes site/ (git-ignored)
python3 scripts/site.py build --strict   # also fails if a manuscript lacks metadata.toml or paper.pdf
python3 scripts/site.py bib              # regenerates papers/BIBLIOGRAPHY.bib
python3 scripts/site.py tools-doc        # regenerates docs/tools.md from docs/data/tools.toml
python3 scripts/site.py tools-doc --check  # fails when docs/tools.md is stale
python3 scripts/site.py glossary-doc     # regenerates docs/glossary.md from docs/data/glossary.toml
python3 scripts/site.py glossary-doc --check  # validates the glossary and fails when docs/glossary.md is stale
python3 -B scripts/test_site.py          # unit tests
python3 -B scripts/check_live.py         # read-only check of the deployed pages, PDFs and alphaXiv records
```

Open `site/index.html` in a browser. The pages use native MathML for displayed equations and load no external fonts, analytics or trackers. The only scripts on the whole site are `glossary.js`, loaded by the glossary page alone, which adds instant search and filters to a glossary that is complete without it, and `open-problems.js`, loaded by the problem registry page alone, which adds status, domain and text filters to a registry that is complete without it. The layout supports narrow screens, keyboard navigation and dark colour schemes. The generator is split into `scripts/site_theme.py` (stylesheet, page shell, evidence marks), `scripts/site_pages.py` (the overview, results, progress, tools, framework, verification and open-problems pages), `scripts/site_glossary.py` (the glossary source, its validation, the glossary page, its script and `docs/glossary.md`), `scripts/site_open_problems.py` (the problem registry page and its filter script; the data are validated by `scripts/open_problems.py` on every build and by `scripts/portal.py check`) and `scripts/site.py` (manuscript pages, bibliography, sitemap and the build). For a local HTTP check, set `--base-url` on both the build and live-check commands to the same address.

For a research-branch preview, pass `--source-ref` with the pushed branch or commit. This points theorem, proof and tool links to that revision. Archive downloads still use the recorded manuscript versions.

## Where the data come from

| Page content | Source |
| --- | --- |
| Flagship statements, notation and evidence guide | [scripts/site_pages.py](../scripts/site_pages.py), with proof, Lean and computation links drawn from the registry |
| Result families, statuses and Lean counts | [Result registry](registry/) and [declaration manifests](data/) via [scripts/portal.py](../scripts/portal.py) |
| Progress page: objectives, cohorts, the 50 constants and 27 families | [Permanent benchmark records](benchmarks/) using the portal's counting functions, never recounted by the site |
| Tools page and [docs/tools.md](tools.md) | [data/tools.toml](data/tools.toml), checked against the registry and the repository files it cites |
| Glossary page and [docs/glossary.md](glossary.md) | [data/glossary.toml](data/glossary.toml), checked against the registry, atlas, benchmark and graph identifiers and the repository files it cites (see [Maintaining the glossary](#maintaining-the-glossary)) |
| Manuscript list, versions, status, supersession | [docs/registry/papers.toml](registry/papers.toml) |
| Title, abstract, keywords, MSC2020 codes, registry identifiers | `metadata.toml` in each manuscript directory, validated by `python3 scripts/portal.py check` |
| Paper III (version 1.1, retained) | `papers.toml`, because its archived directory is never edited |
| PDF | a byte-identical copy of `<dir>/paper.pdf` served beside each page (`papers/<slug>/paper.pdf`; in `--strict` mode its SHA-256 must equal the entry in `papers/SHA256SUMS`), the immutable file at the release tag `https://raw.githubusercontent.com/eldernos/MathematicsResearch/<tag>/<dir>/paper.pdf`, the alphaXiv-hosted PDF where a record exists, and the file on the `main` branch as a fallback |
| Version history | the release tags `manuscripts-v1.0.0`, `manuscripts-v1.1.0` and `manuscripts-v2.0.0`; earlier PDFs stay unchanged at their tags |
| Dates | `date` in `metadata.toml` if present, else the **UTC** date of the last commit that touched the manuscript directory (the release `manuscripts-v2.0.0` is 26 November 2026 in UTC and on alphaXiv) |
| alphaXiv link, `sameAs` | `papers/alphaxiv-records.toml`, keyed by the manuscript's permanent id |

## Maintaining the glossary

[data/glossary.toml](data/glossary.toml) is the single source. Each `[[term]]` has a unique lowercase hyphenated `slug` (the stable anchor `#term-<slug>`, so never rename a published slug), a `term`, an optional `notation`, one of the five topic groups and one of the five terminology classes (project-specific terminology, project-specific notation, specialized convention, standard terminology, workflow and evidence terminology), a one-sentence `short`, a precise `definition`, `why` it matters, an optional `example`, the `distinction` that readers most often get wrong, `related` slugs, registry, atlas, benchmark or graph identifiers in `results`, and `links` as `[label, repository path]` pairs. Registry identifiers in the text are linked automatically. Only `<sub>`, `<sup>`, `*italic*` and `code` marks are allowed.

A term is added only when the project introduces it, gives it a specific meaning or relies on a precise convention for it. A term that mathematicians already use is classed as standard terminology and records only the convention the project depends on. The glossary defines terms; it never changes an evidence label or a benchmark status. After editing, run `python3 scripts/site.py glossary-doc` and commit the regenerated [glossary.md](glossary.md). Every site build validates the source, and `build --strict` additionally checks the built page: one anchor per term, the sitemap entry, `glossary.js` and that every first-use link from the other pages names an existing term. First-use links in the page templates are written `[[slug|label]]` in `scripts/site_pages.py` or with the `gl()` helper of `scripts/site_theme.py`. The Pages workflow does not yet run `glossary-doc --check`, because the workflow file is outside the glossary's scope; `scripts/test_site.py` runs the same check.

## Author information

The v2 manuscripts and their pages show "Christopher Anderson · Independent Researcher". No ORCID, email address or other affiliation appears, and the issue tracker is the only contact route. The archived v1.1 PDFs carry no author line, so the page of Paper III (retained at version 1.1) says so and emits no author metadata. A named-author edition of the v1.1 papers would need a new version identifier ([licensing-proposal.md](licensing-proposal.md)).

## Indexing

Each manuscript page carries Highwire Press `citation_*` meta tags (`citation_title`, `citation_author`, `citation_publication_date`, `citation_pdf_url`, `citation_abstract_html_url`, `citation_keywords`), a canonical link and schema.org `ScholarlyArticle` JSON-LD (with `sameAs` for the alphaXiv record and the licence where recorded, and `creativeWorkStatus` "Preprint draft, not peer reviewed"). `citation_pdf_url` points to the copy of the PDF served in the same directory as the abstract page, because Google Scholar's inclusion guidelines require that file to be "in the same subdirectory as the HTML abstract". `sitemap.xml` lists the landing page, the manuscript pages and the PDFs. `robots.txt` is written beside it but is only authoritative at a host root; on this project site (`/MathematicsResearch/`) crawlers do not read it, so the sitemap is not advertised through it to them. **Nothing here submits the site anywhere, and nothing guarantees that Google Scholar, any other index or any search engine will list it.** Services apply their own inclusion rules, and a page that is only a landing page for a PDF may not qualify. Do not describe the manuscripts as indexed unless a search service actually lists them.

All pages state that the manuscripts are preprint drafts, that cross-model review is not independent human peer review, and that the Lean kernel checks only the declarations listed in each verification map.
