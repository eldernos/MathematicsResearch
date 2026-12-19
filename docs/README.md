# Documentation

This directory holds reader guides, the result indexes and the verification documentation. The mathematics itself is in the [research notes](../notes), the [manuscripts](../papers/README.md) and the [Lean library](../NormalityChecker).

The pages fall into four tiers: the living pages that say where the research stands, guides for particular readers, generated reference indexes, and the record of earlier overviews.

## Start here

- [State of the project](state.md): what is proved, by subject, strongest statement first with the results it improves beneath it. Generated from the registry.
- [Research directions](research-directions.md): open questions and proposed tests, with the benchmark open problems generated beneath them.
- [Offline proof search](engine/proof/README.md): the proof-index engine and its source lock.

## Guides

| If you want to | Read |
| --- | --- |
| understand what was proved, without prerequisites | [Guide for newcomers](guide-newcomers.md) |
| check a particular theorem and its literature | [Guide for mathematicians](guide-mathematicians.md) |
| audit a formal statement and reproduce the build | [Guide for Lean reviewers](guide-formal-review.md) |
| see what is proved in one subject, strongest first | [State of the project](state.md) |
| add a result, a Lean module or a phase | [Contributor and agent guide](guide-contributors.md) |
| apply a proof mechanism or run a utility on your own data | [Mathematical tools](tools.md) |
| look up a term, a notation or an evidence label | [Glossary](glossary.md) |

## Reference

Every page in this tier is generated; edit its source, never the page.

- [Curated result index](results.md): every major result with a permanent identifier, statement, scope, Lean declaration, proof, paper and kind of evidence. Generated from the [registry](registry/SCHEMA.md).
- [Results by subject](groups.md): every registered result under one of 25 subject groups, with its evidence and the shape of what it asserts (every prefix, eventually, infinitely often, …). Generated from [`data/groups.toml`](data/groups.toml) and the registry.
- [The 50 benchmark constants](constants.md): one page per constant with its statuses, the registered results that name it, the barriers aimed at it and its open problems. Generated from the [benchmark suite](benchmarks/classical-constants.toml).
- [Barrier atlas](barriers.md): every registered limitation, by kind, with the mechanism it blocks, the witness and what a proof would need to bypass it. Generated from [`atlas/barriers.toml`](atlas/barriers.toml).
- [Research chronology](chronology.md): one entry per checkpoint, phase and interval, with its headline, dates, commits, receipts, results and Lean modules. Generated from [`data/phases.toml`](data/phases.toml); phase folders without a hand-written entry file get a generated card from the same data.
- [External sources](external-inputs.md): every outside preprint or paper that a registered result uses, its refereeing status, and the results marked provisional because they rest on an unrefereed source. Generated from [`data/external-inputs.toml`](data/external-inputs.toml); `python3 scripts/check_external_inputs.py --online` reports when a source is published.
- [Complete declaration directory](theorems.md): every public theorem and lemma, by topic with docstring summaries, and [by module](theorems-by-module.md). Generated from the [manifest](data/declarations.json).
- [Mathematical tools](tools.md): reusable proof mechanisms with their inputs, assumptions, guarantees and limits, and four runnable utilities. Generated from [data/tools.toml](data/tools.toml) by `python3 scripts/site.py tools-doc`.
- [Glossary](glossary.md): the terms, notation and evidence labels that the project introduces or specializes, each with a plain explanation, the precise definition, a distinction that is easy to get wrong and links to where it is proved. Generated from [data/glossary.toml](data/glossary.toml) by `python3 scripts/site.py glossary-doc`; the site has a searchable [glossary page](https://eldernos.github.io/MathematicsResearch/glossary/).
- [Figures](figures.md): the nine scientific figures with captions, provenance, data and generators.

## The record

The [record](archive.md) lists the earlier overviews, each kept unchanged where it was written so that links into it stay valid: the [Phase 77 reading guide](phase77.md) and [research frontier](research-frontier.md), the [phase-by-phase chronicle](history-phases.md), the Phase 46 [survey](survey.md), [principal results](principal-results.md), [open problems](open-problems.md) and [history](history.md), and the Phase 18 [framework](framework.md) and [publication roadmap](publication-roadmap.md).

## Context

- [Research objectives](research-objectives.md): the four standing objectives, the evidence labels and the benchmark suite.
- [Contributor and agent guide](guide-contributors.md): how a phase adds results, Lean modules and pages, and which checks must pass.
- [Research purpose, applications, and scope](RESEARCH_PURPOSE_AND_APPLICATIONS.md): why the research exists, what the four objectives and benchmarks measure, proven vs. finite applications, and explicit non-claims.
- [Certified randomness diagnostic corpus](benchmarks/diagnostic-corpus.md): nine-category binary ground-truth benchmark suite exposing finite-test false positives and false negatives.
- [Verification and reproducibility](verification.md): toolchain, build, tests, axiom audit, kernel replay, generated indexes and exact-commit links.
- [Attribution and citation](attribution.md): how the work was done, what Lean verification covers, how to cite, license.
- [Research landing site](site.md): the Pages site, its eight destinations and design system, and deployment verification.
- [Contributing](../CONTRIBUTING.md): how to report a correction or a literature reference.

## Repository layout

| Path | Contents |
| --- | --- |
| [README.md](../README.md) | Short entry point: one self-contained theorem, objectives, family table, tools, manuscripts and verification |
| [papers/](../papers/README.md) | Manuscripts, publication status, notation and archiving; [every manuscript directory](../papers/DIRECTORIES.md) with its earlier versions |
| [notes/](../notes) | Complete written proofs and research notes, one folder per phase ([chronology](chronology.md)) |
| [docs/](README.md) | Guides, indexes, verification documentation |
| [assets/](../assets/figures) | Figures and their data |
| [scripts/](../scripts/README.md) | Verification, exact-arithmetic checks and generators, [indexed](../scripts/README.md) by kind and phase |
| [NormalityChecker/](../NormalityChecker) | The Lean library |

## Maintaining the derived pages

`docs/state.md`, `docs/results.md`, `docs/groups.md`, `docs/constants.md` and `docs/constants/`, `docs/barriers.md`, `docs/chronology.md`, `docs/external-inputs.md`, `docs/theorems.md`, `docs/theorems-by-module.md`, `docs/figures.md`, the open-problems block of `docs/research-directions.md`, generated phase cards, the manuscript, result-family and status blocks of the README, and the figure blocks of `docs/survey.md` are generated by `python3 scripts/portal.py build`. The declaration manifest `docs/data/declarations.json` is maintained by `scripts/readme_theorems.lean`. `papers/BIBLIOGRAPHY.bib` is generated by `python3 scripts/site.py bib`, `docs/tools.md` by `python3 scripts/site.py tools-doc` and `docs/glossary.md` by `python3 scripts/site.py glossary-doc` (`--check` verifies each). After changing Lean statements, run `lake build`, then `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`, which also runs `python3 scripts/portal.py build`. After editing the registry, run `python3 scripts/portal.py build`. After editing a figure generator, run `python3 scripts/figures/build.py --pdf`. `python3 scripts/portal.py check` verifies all of it and runs as part of `scripts/verify.sh`.
