# Research landing site

The static site introduces the principal theorems, explains the arithmetic research framework and shows benchmark progress. Its result browser groups the registry by family and provides entry points by research objective. The manuscript pages retain abstracts, version histories, BibTeX entries, downloads and verification maps. Unreleased sources have a separate [candidate index](../papers/CANDIDATES.md).

[Research site](https://eldernos.github.io/MathematicsResearch/) · [Result browser](https://eldernos.github.io/MathematicsResearch/results/)

## Deployment

The [Research site workflow](../.github/workflows/pages.yml) runs on pushes to `main` and can also run manually. It checks the generator and bibliography, builds in strict mode and deploys using GitHub Pages' GitHub Actions source. Its live check matches the homepage build SHA to the workflow head, checks research navigation and compares the served manuscript PDF digests to the archive records.

## Build it locally

```sh
python3 scripts/site.py build            # writes site/ (git-ignored)
python3 scripts/site.py build --strict   # also fails if a manuscript lacks metadata.toml or paper.pdf
python3 scripts/site.py bib              # regenerates papers/BIBLIOGRAPHY.bib
python3 -B scripts/test_site.py          # unit tests
python3 -B scripts/check_live.py         # read-only check of the deployed pages, PDFs and alphaXiv records
```

Open `site/index.html` in a browser. The pages use native MathML for displayed equations and have no JavaScript, external fonts, analytics or trackers. The layout supports narrow screens, keyboard navigation and dark colour schemes. For a local HTTP check, set `--base-url` on both the build and live-check commands to the same address.

## Where the data come from

| Page content | Source |
| --- | --- |
| Flagship statements, research pathways and evidence guide | [scripts/site.py](../scripts/site.py), with proof and evidence links from the registry |
| Result families, statuses and Lean counts | [Result registry](registry/) and [declaration manifests](data/) via [scripts/portal.py](../scripts/portal.py) |
| Benchmark counts | [Permanent benchmark records](benchmarks/) using the portal's counting rules |
| Manuscript list, versions, status, supersession | [docs/registry/papers.toml](registry/papers.toml) |
| Title, abstract, keywords, MSC2020 codes, registry identifiers | `metadata.toml` in each manuscript directory, validated by `python3 scripts/portal.py check` |
| Paper III (version 1.1, retained) | `papers.toml`, because its archived directory is never edited |
| PDF | a byte-identical copy of `<dir>/paper.pdf` served beside each page (`papers/<slug>/paper.pdf`; in `--strict` mode its SHA-256 must equal the entry in `papers/SHA256SUMS`), the immutable file at the release tag `https://raw.githubusercontent.com/eldernos/MathematicsResearch/<tag>/<dir>/paper.pdf`, the alphaXiv-hosted PDF where a record exists, and the file on the `main` branch as a fallback |
| Version history | the release tags `manuscripts-v1.0.0`, `manuscripts-v1.1.0` and `manuscripts-v2.0.0`; earlier PDFs stay unchanged at their tags |
| Dates | `date` in `metadata.toml` if present, else the **UTC** date of the last commit that touched the manuscript directory (the release `manuscripts-v2.0.0` is 26 November 2026 in UTC and on alphaXiv) |
| alphaXiv link, `sameAs` | `papers/alphaxiv-records.toml`, keyed by the manuscript's permanent id |

## Author information

The v2 manuscripts and their pages show "Christopher Anderson · Independent Researcher". No ORCID, email address or other affiliation appears, and the issue tracker is the only contact route. The archived v1.1 PDFs carry no author line, so the page of Paper III (retained at version 1.1) says so and emits no author metadata. A named-author edition of the v1.1 papers would need a new version identifier ([licensing-proposal.md](licensing-proposal.md)).

## Indexing

Each manuscript page carries Highwire Press `citation_*` meta tags (`citation_title`, `citation_author`, `citation_publication_date`, `citation_pdf_url`, `citation_abstract_html_url`, `citation_keywords`), a canonical link and schema.org `ScholarlyArticle` JSON-LD (with `sameAs` for the alphaXiv record and the licence where recorded, and `creativeWorkStatus` "Preprint draft, not peer reviewed"). `citation_pdf_url` points to the copy of the PDF served in the same directory as the abstract page, because Google Scholar's inclusion guidelines require that file to be "in the same subdirectory as the HTML abstract". `sitemap.xml` lists the landing page, the manuscript pages and the PDFs. `robots.txt` is written beside it but is only authoritative at a host root; on this project site (`/MathematicsResearch/`) crawlers do not read it, so the sitemap is not advertised through it to them. **Nothing here submits the site anywhere, and nothing guarantees that Google Scholar, any other index or any search engine will list it.** Services apply their own inclusion rules, and a page that is only a landing page for a PDF may not qualify. Do not describe the manuscripts as indexed unless a search service actually lists them.

All pages state that the manuscripts are preprint drafts, that cross-model review is not independent human peer review, and that the Lean kernel checks only the declarations listed in each verification map.
