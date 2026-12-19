# Research landing site

The opening theorem links to [OP-01](https://eldernos.github.io/MathematicsResearch/results/op-01/), its proof and its Lean statement. Results leads to progress, the complete catalogue and the declaration directory. Tools starts with a choice of input. Learn links to the glossary and framework. Papers separates public postings from archive releases and drafts. Open questions distinguishes project targets from the external registry. Search and Verify remain in the masthead.

[Research site](https://eldernos.github.io/MathematicsResearch/) · [Results](https://eldernos.github.io/MathematicsResearch/results/) · [Progress](https://eldernos.github.io/MathematicsResearch/progress/) · [Tools](https://eldernos.github.io/MathematicsResearch/tools/)

## Deployment

The [Research site workflow](../.github/workflows/pages.yml) runs on pushes to `main` and can also run manually. It checks the generator and bibliography, builds in strict mode and deploys using GitHub Pages' GitHub Actions source. Its live check matches the homepage build SHA to the workflow head, checks research navigation and compares the served manuscript PDF digests to the archive records.

## Design system

The design follows a reading brief: calm, scannable, credible to mathematicians, and clear about what is proved.

- **Type.** Body text uses a system serif stack for sustained reading and lining numerals. Navigation, labels and tables use the system sans stack. Code uses the system monospace stack. No font is downloaded.
- **Colour.** A paper ground, near-black ink, blue links and a teal addition spectrum with a marked segment. Light and dark schemes follow `prefers-color-scheme`. Body text has a contrast ratio above 15:1 and secondary text above 7:1.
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
python3 -B scripts/site_acceptance.py site  # acceptance checks on the built pages (below)
python3 -B scripts/test_site.py          # unit tests
python3 -B scripts/check_live.py         # read-only check of the deployed pages, PDFs and alphaXiv records
```

Open `site/index.html` for the static version. All pages use native MathML and local styles. Five optional scripts enhance the corresponding pages. The home page uses `assets/spectrum.js`, the search page uses `assets/search.js`, Tools uses `assets/copy.js`, and the glossary and external problem registry use `glossary.js` and `open-problems.js`. For full text search use HTTP. The title and declaration index loads on the first query or filter. Queries other than exact identifiers can request a separate statement index. If either request fails the directories remain available. No query goes to an external service.

## Acceptance checks

[`scripts/site_acceptance.py`](../scripts/site_acceptance.py) reads the built pages, not the generator, and fails on what a reader would see. The Pages workflow runs it after every build, and `test_site.py` runs it on its own build.

| Check | Fails when |
| --- | --- |
| coverage | a benchmark constant, arithmetic family, subject group, registry result, Lean module or cited proof note has no page, or a barrier has no anchor on the atlas index or no entry on its category page |
| reach | a page cannot be reached from the home page by links, a result page is more than three links from it, or a constant page more than two |
| constants | a per-radix record on a constant's page does not show its base, or does not link the registry results it cites together with their proof cards and Lean declarations; a record citing no result must be outside work that names its source |
| tex | a page shows TeX source (a backslash command, `$…$` or `\(…\)`) outside code, preformatted text and MathML |
| weight | an HTML page exceeds 512 KiB; the barrier atlas is split by category for this reason |
| sources | a link into the repository at a revision names a file or directory that does not exist there (`main` is read as the built revision), or a proof card does not link its note |
| counts | the home, About or Start page states a count of results, Lean declarations, constants or preprints, a latest phase or a benchmark date that differs from the data, or a generated page family lacks a page for a record |

Note titles, proof-card headings and Lean docstrings render their formulas through `scripts/catalogue_math.py`. A formula the converter cannot typeset is shown as a plain-text reading, never as source, and a proof card omits an opening paragraph that would still show source.

## Adding the next result

1. Register the permanent identifier, precise statement, scope, main evidence label and supporting files in the [registry](registry/SCHEMA.md). For Lean changes rebuild and refresh the compiled directory as directed in [AGENTS.md](../AGENTS.md). Run `python3 -B scripts/portal.py build`. The catalogue, detail page, search records and sitemap follow automatically.
2. Add reviewed introductions only for highlighted results in [site_features.py](../scripts/site_features.py). Check the referenced revision, definitions and proof line numbers. Update the [claim ledger](reference/claims.md), constant associations in [site_catalogue.py](../scripts/site_catalogue.py), the dated results on Progress and the README survey when the conclusions change. Put the chronological account in [history](history.md). Keep the theorem first and all three generated README regions intact.
3. For a posted-only edition record the canonical URL and verified public PDF identity in [postings.toml](data/postings.toml). A release requires its own author decision. The [submission tool](../scripts/alphaxiv_publish.py) still relies exclusively on the [posting ledger](../papers/alphaxiv-records.toml) and tagged archive checks. A public version cannot replace a tagged PDF. S has a separate manuscript ID, public PDF and internal draft. The release workflow, manifest and SHA256SUMS do not consume the site supplement.
4. Run the commands above, plus `python3 -B scripts/test_reference.py`, `python3 -B scripts/test_catalogue.py` and `python3 -B scripts/test_site_learn.py`. Use Node for the search and spectrum tests. Check a clean strict build under the full project path, run `scripts/check_live.py` with the matching base URL and commit, and inspect desktop, mobile and print output. Check the GitHub-rendered README after an authorized push.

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
| Posted-only record S | [Public observation and internal draft reference](data/postings.toml), checked by [site_postings.py](../scripts/site_postings.py) |
| PDF | a byte-identical copy of `<dir>/paper.pdf` served beside each page (`papers/<slug>/paper.pdf`; in `--strict` mode its SHA-256 must equal the entry in `papers/SHA256SUMS`), the immutable file at the release tag `https://raw.githubusercontent.com/eldernos/MathematicsResearch/<tag>/<dir>/paper.pdf`, the alphaXiv-hosted PDF where a record exists, and the file on the `main` branch as a fallback |
| Version history | the release tags `manuscripts-v1.0.0`, `manuscripts-v1.1.0` and `manuscripts-v2.0.0`; earlier PDFs stay unchanged at their tags |
| Dates | `date` in `metadata.toml` if present, else the **UTC** date of the last commit that touched the manuscript directory (the release `manuscripts-v2.0.0` is 26 November 2026 in UTC and on alphaXiv) |
| alphaXiv link, `sameAs` | `papers/alphaxiv-records.toml`, keyed by the manuscript's permanent id |

## Maintaining the glossary

[data/glossary.toml](data/glossary.toml) is the single source. Each `[[term]]` has a unique lowercase hyphenated `slug` (the stable anchor `#term-<slug>`, so never rename a published slug), a `term`, an optional `notation`, one of the five topic groups and one of the five terminology classes (project-specific terminology, project-specific notation, specialized convention, standard terminology, workflow and evidence terminology), a one-sentence `short`, a precise `definition`, `why` it matters, an optional `example`, the `distinction` that readers most often get wrong, `related` slugs, registry, atlas, benchmark or graph identifiers in `results`, and `links` as `[label, repository path]` pairs. Registry identifiers in the text are linked automatically. Only `<sub>`, `<sup>`, `*italic*` and `code` marks are allowed.

A term is added only when the project introduces it, gives it a specific meaning or relies on a precise convention for it. A term that mathematicians already use is classed as standard terminology and records only the convention the project depends on. The glossary defines terms; it never changes an evidence label or a benchmark status. After editing, run `python3 scripts/site.py glossary-doc` and commit the regenerated [glossary.md](glossary.md). Every site build validates the source, and `build --strict` additionally checks the built page: one anchor per term, the sitemap entry, `glossary.js` and that every first-use link from the other pages names an existing term. First-use links in the page templates are written `[[slug|label]]` in `scripts/site_pages.py` or with the `gl()` helper of `scripts/site_theme.py`. The Pages workflow runs `glossary-doc --check`.

## Author information

The v2 manuscripts and their pages show "Christopher Anderson · Independent Researcher". No ORCID, email address or other affiliation appears, and the issue tracker is the only contact route. The archived v1.1 PDFs carry no author line. Paper III now has a separate v1.2 edition. A named-author edition of the v1.1 papers would need a new version identifier ([licensing-proposal.md](licensing-proposal.md)).

## Indexing

Each released manuscript page carries Highwire Press `citation_*` meta tags (`citation_title`, `citation_author`, `citation_publication_date`, `citation_pdf_url`, `citation_abstract_html_url`, `citation_keywords`), a canonical link and schema.org `ScholarlyArticle` JSON-LD (with `sameAs` for the alphaXiv record and the licence where recorded, and `creativeWorkStatus` "Preprint draft, not peer reviewed"). `citation_pdf_url` points to the copy of the PDF served in the same directory as the abstract page, because Google Scholar's inclusion guidelines require that file to be "in the same subdirectory as the HTML abstract". `sitemap.xml` lists the landing page, the manuscript pages and the PDFs. `robots.txt` is written beside it but is only authoritative at a host root; on this project site (`/MathematicsResearch/`) crawlers do not read it, so the sitemap is not advertised through it to them. **Nothing here submits the site anywhere, and nothing guarantees that Google Scholar, any other index or any search engine will list it.** Services apply their own inclusion rules, and a page that is only a landing page for a PDF may not qualify. Do not describe the manuscripts as indexed unless a search service actually lists them.

All pages state that the manuscripts are preprint drafts, that cross-model review is not independent human peer review, and that the Lean kernel checks only the declarations listed in each verification map.
