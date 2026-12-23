# Phase 87 · External-inputs verification

Reviewed `01cc8df8` against [the Phase 86 report](../phase86/ExternalInputs.md) on 23 December 2026, about 03:37–04:00 UTC (22 December, US time), under H3–H4 of [the dispatch](../../docs/phase87-dispatch.md). Only external inputs are in scope. No register entry, status, registry record or benchmark is changed. Public, unauthenticated sources only. Cross-model review is not independent human peer review.

## Verdict

- No `review_status` change is supported. No publication or withdrawal of an unsettled source was found that Phase 86 had not recorded.
- No newly published clause became available, so none was compared. Published text that was inaccessible remains so and counts as unverified.
- Since Phase 86 the register changed in one line, the `anderson-2026` note that its report asked for. The one added registry record has `input_sources = []`.
- One source named in the dispatch is not registered: Liu–Jiang–Zhang (§4).

## 1 · Checker replay on Hail

`git -c core.autocrlf=false archive` of the reviewed commit, limited to `scripts/check_external_inputs.py`, `docs/data/external-inputs.toml` and `docs/registry/`, was sent to a fresh `mktemp -d` directory on Hail, which was removed afterwards.

```sh
python3 -I -B scripts/check_external_inputs.py --online --json report.json
```

Python 3.14.4, **exit 0**, 03:37 UTC. SHA-256: script `fabb3f48c1d8b1c42143ad6968e7922a8f0c1f3b66fb45d4b4f2979a142a4a71`, register `a223c421f2b27e228dfc9c9dab18b981a5a40c59ad1276b532d1fd4b3c5897f2` (LF bytes, so not comparable with the Phase 86 CRLF hashes).

- 41 registered sources, 24 not published after refereeing, none unused. Same counts as Phase 86.
- 12 arXiv entries returned. The checker reports the same latest versions as Phase 86. Eleven have no journal reference, DOI or withdrawal flag, and a separate read of their comment fields found no retraction or publication notice.
- The one publication alert is again `borwein-bradley-zeta21`.
- The other 12 rows are flagged "check by hand" (§3).

A Crossref title and first-author search (five results) was made for every unsettled source. The only title similarities above 0.8 were for `matomaki-radziwill-2020`, and they are different works: the 2016 *Annals* paper (part I) and an EMS Newsletter article. A missing hit does not prove that nothing is published. Web searches on the logarithm and π preprints, the two OpenAI claims, `bugeaud-2022` and `matomaki-radziwill-2020` showed no journal version or withdrawal; these rest on search snippets.

## 2 · Publications, inaccessible text and update notices

| Source | State now | Against Phase 86 |
| --- | --- | --- |
| `borwein-bradley-zeta21` | Published in *Int. J. Number Theory* 2 (2006), 65–103. The DOI and publisher PDF URLs return 403; not circumvented. Crossref shows no update record; OpenAlex `is_retracted` false, open copy is the submitted version only. arXiv v2 and carma PDF hashes are `3721ce6b…f8b90` and `410d5575…041f9`. | Unchanged. Published row still not compared. Keep `preprint`; the checker's "set published" action is again left unapplied. |
| `bugeaud-2022` | Crossref: *Publ. Math. Debrecen* 103, 499–533, no update record. The publisher redirects to "No subscription". OpenAlex: closed, not retracted. | Published Theorem 1.1(1.2) still not compared. |
| `dusart-2010` | Crossref: *Ramanujan J.* 45, 227–251, no update record. Springer serves a subscription preview only. OpenAlex: closed, not retracted. | Published paper still not checked for Prop. 6.8. It has a different title and is described in the register as a revised publication. |
| `matomaki-radziwill-2020` | The author's list still marks it "Pre-print". | None. |
| `yaroshevskaya-2026a`, `-2026b` | Landing pages 403. DataCite titles and registration dates (3 and 11 December) as recorded, no related identifiers. | None. Content not inspected. |

## 3 · Sources not on arXiv

| Source | Live state | Against Phase 86 |
| --- | --- | --- |
| `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout` | All four PDF hashes match the recorded values; the next version URL returns 404. Record pages show one current version and no withdrawal wording. | None. |
| `yu-2026` repository | `HEAD` `d8a209a2`, six commits past pin `96ae451c`; only `CITATION.cff`, two READMEs, `paper/main.html` and `scripts/export_paper.py` differ. | None. |
| `krisman-2026` repository | `HEAD` is the pin `7c531763`. | None. |
| `anderson-2026` | Record page retrieved; its PDF and the archived copy are both `db3d5faaae1c604884ff866b66d5552b9dd70577592083441e4627a370ffb8e5`. | None. |
| `openai-prime-gaps-2026` | PDF at pin and `main` match the register hash. The preprint folder is unchanged from the pin to `HEAD` `25d68c07`. | None. |
| `openai-euler-pi-2026` | `EulerPi.lean` identical at pin and `main` (SHA-256 `6ab14e7d…045b1`). Sutherland's page still reads 19 December 20:13 UTC. | None. |
| `openai-math-2026` | `ABC/Main.lean` is not among the files modified or deleted between pin and `HEAD`. The root README diff showed no withdrawal or correction line on a keyword search. | **Newly inspected:** Phase 86 checked only that the pin existed. Lean not rebuilt. |
| `grh-lean-2026` | Pinned commit is still `HEAD`. | None. |
| `cult-claim-0002` | `HEAD` `85b63806`. The claim's folder `notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/` is unchanged from the pin, and its theorem still reads as GF-127 cites it. | **Newly inspected:** the later commits do not withdraw or alter the claim. |

## 4 · Unregistered input

The dispatch asks for Liu–Jiang–Zhang, [arXiv:2610.10192v3](https://arxiv.org/abs/2610.10192v3), *Irrationality exponents of logarithms of positive rational numbers*, as a separate source-audited row. It has no entry in the register. On arXiv, v3 (5 November 2026) is the latest, with no journal reference, DOI or withdrawal notice. This check did not audit Theorem 1. If a Phase 87 registry result uses it, add it to the register as `preprint` before the result cites it, so that the result is marked provisional.

## Limits

- Live pages can change after the check.
- No theorem was re-proved and no Lean source was rebuilt.
- Matching hashes show that bytes are unchanged, not that their mathematics is correct.
- Sources already marked `published` were not rechecked for later errata or retractions.
