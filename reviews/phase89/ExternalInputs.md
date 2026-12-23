# Phase 89 · External-input publication alerts

Source pin: `c9b19060754c4fe1436b71ab12265e9acb5e1b9c` (tree `a541aeed35ac6eec225d45c3da961eb504ca5da4`). Checked on 23 December 2026, from about 10:34 UTC, under J of [the dispatch](../../docs/phase89-dispatch.md), against [the Phase 88 report](../phase88/ExternalInputs.md). Public, unauthenticated sources only. Scope is the existing register: no entry, status, registry record or benchmark is changed, and no new prior art was searched. Cross-model review is not independent human peer review.

## Verdict

- **One publication alert**, `borwein-bradley-zeta21`, the same as at Phase 88. The published row was not compared.
- **GGPY corrigendum:** it exists and the register records it. Its text is still unread.
- **No `review_status` change is required by new evidence.** No withdrawal or new version was found among the items checked below.
- The two register edits proposed at Phase 88 (the `gpy-2011` DOI and the `ggpy-2006` note) are present at the pin.

## Checker run

`git -c core.autocrlf=false archive` of the pin, limited to the checker, the register and `docs/registry/`, was unpacked in a fresh `mktemp -d` directory on Hail and removed afterwards.

```sh
python3 -I -B scripts/check_external_inputs.py --online --json report.json
```

Python 3.14.4, exit 0, 10:34 UTC. SHA-256: script `fabb3f48c1d8b1c42143ad6968e7922a8f0c1f3b66fb45d4b4f2979a142a4a71`, register `1351f7cdebb010064425d24e5d53e0650ed1902fcc84b08b8feb1245fa87f4d9`, report `fa7989019845b89cd4ef1529537598e4cd2dfb623be30ca2748a932175f5572c`.

- 42 sources, 25 not published after refereeing, none reported unused. The one added since Phase 88 is `darling-2026-pi`.
- 12 unsettled arXiv entries returned at the Phase 88 versions, none flagged withdrawn. Eleven have no journal reference or DOI.
- This run does not replace the coordinator's final run. The checker does not query sources already marked `published`, so it cannot report a correction to them.

## Borwein–Bradley (`borwein-bradley-zeta21`, used by GF-261)

arXiv reports *Int. J. Number Theory* 2 (2006), and Crossref confirms *Thirty-two Goldbach variations*, vol. 2, issue 1, pp. 65–103, [`10.1142/S1793042106000383`](https://doi.org/10.1142/S1793042106000383). Crossref shows no update record and OpenAlex does not mark it retracted. A title-and-author query of Crossref returned no corrigendum.

| Version | State |
| --- | --- |
| World Scientific article and PDF | HTTP 403. **Unavailable; not compared.** |
| [arXiv v2](https://arxiv.org/pdf/math/0502034v2), PDF p. 6 | Fetched. SHA-256 `3721ce6b1eebe50ff9234d2f5e1e13dc97b0e7966b0df99f21ca8277dbdf8b90`. v3 returns 404. |
| [carma preprint](https://carmamaths.org/resources/jon/Preprints/Papers/Published-InPress/Zeta21/z21.pdf#page=6), PDF p. 6 | Fetched. SHA-256 `410d5575e791071b0a4aa0d5c852af62fe83de1d01fceb46ea6a50667f5041f9`. |
| Other repository copies listed by OpenAlex | Listed as submitted versions. Not fetched. |

The text extracted from the two preprints gives the same 672 ζ(3) row (factor 1/672, base 2<sup>12</sup>, period 24, same signs and coefficients). Both hashes match Phase 88. This confirms transcription between preprints only.

**Policy point for the coordinator.** The register header and the checker's instructions allow `published` once a refereed publication is identified, with an uncompared numbering recorded in `notes`. Several entries are treated that way. This entry is held at `preprint` under the stricter Phase 83 F4 decision. Keeping it leaves GF-261 marked provisional and the alert recurring. This report makes no change.

## GGPY correction (`ggpy-2006`, used by GF-196)

Goldston, Graham, Pintz, Yıldırım, *Corrigendum: Small gaps between products of two primes*, *Proc. London Math. Soc.* 106(2), 477–480, [`10.1112/plms/pds053`](https://doi.org/10.1112/plms/pds053). Crossref dates publication 11 September 2012. The abstract in OpenAlex's record reads: "We correct a mistake in the proof of Theorem 1 of the paper in the title."

| Version | State |
| --- | --- |
| Corrigendum, Wiley page, PDF and `pdfdirect` link; OUP lookup | HTTP 403, although OpenAlex and Semantic Scholar label the Wiley PDF free to read. **Unavailable; not read.** |
| Corrected version on arXiv | None found. v2 of `math/0609615` returns 404, and an arXiv title-and-author query returned only v1. |
| [arXiv v1](https://arxiv.org/pdf/math/0609615) of the original | Fetched. SHA-256 `411a638e959e6fa41d9f489477b26a8abe6550f3a61e5f2058ccdc88a6461680`. It dates from 2006, before the corrigendum. |
| [MTA repository copy](https://real.mtak.hu/61545/1/0609615.pdf) | Fetched. SHA-256 `80deb2805742248b42ea2c1f284303a00f9f835c385de1128aa2bbc17bb34ef2`. OpenAlex calls it an accepted version, but it carries the arXiv v1 stamp and a text search finds no "corrig". Not treated as a corrected text. |
| Published original, `10.1112/plms/pdn046` | Not read in this check. |

It remains unknown whether the statement of Theorem 1 or the constant *C*<sub>1</sub>(*ν*) changes. The exposure is as at Phase 88: row H4 of [the Phase 37 literature note](../../notes/phase37/w1-literature-priority-sonnet.md) quotes the Theorem 1 threshold within a non-transfer argument recorded by GF-196 (BA-78). Any use of that threshold should say it is quoted from the uncorrected arXiv v1. No conclusion is shown to be wrong.

## Other existing citations

| Source | State at this check |
| --- | --- |
| `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `darling-2026-pi` | PDF hashes match the recorded ones; the next version URL returns 404. |
| `openai-prime-gaps-2026` | PDF hash matches (`7a4a37fa…9ed`). |
| `openai-math-2026`, `cult-claim-0002` | Pinned commit pages resolve. |
| Repository heads | `openai/math` `25d68c07`, `grh-lean` `72fead10`, `Mira-Cult/math` `85b63806`, Krisman `7c531763`, as at Phase 88. |
| `openai-euler-pi-2026` | Sutherland's page still reads 19 December 20:13 UTC. |
| `bugeaud-2022` | DOI record confirmed (103, 499–533). Publisher shows a subscription notice. Published Theorem 1.1 not compared. |
| `dusart-2010` | *Ramanujan J.* 45 record confirmed. Its Prop. 6.8 correspondence remains unchecked. |
| `matomaki-radziwill-2020` | Author's list still says "Pre-print". |
| `yaroshevskaya-2026a`, `-2026b` | DOI landing pages 403. DataCite titles and registration dates as recorded, no related identifiers. Content not inspected. |
| `anderson-2026` | Record page resolves. **PDF not re-fetched** (no working download URL found); the archived copy has the recorded hash `db3d5faa…ffb8e5`. |
| `gpy-2011` (published) | Crossref gives `10.5486/PMD.2011.5140` the registered title and pages. |

## Limits

- Live pages can change. A negative title search or a missing Crossref update record is weak evidence.
- Published sources other than those named above were not rechecked for corrections.
- No theorem was re-proved and no tests or Lean builds were run.
