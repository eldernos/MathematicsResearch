# Phase 88 · External-inputs verification

Reviewed `3eded17a86fab231b9e115c29b23410103874863` (tree `9466084e7545cb20926ef8f7d45ecae3c2882d5a`) on 23 December 2026, about 07:40–08:10 UTC, under H2 of [the dispatch](../../docs/phase88-dispatch.md), against [the Phase 87 report](../phase87/ExternalInputs.md). Only external inputs and the external bibliography are in scope. No register entry, status, registry record or benchmark is changed. Public, unauthenticated sources only. Cross-model review is not independent human peer review.

## Verdict

- **No `review_status` change is supported.** No unsettled source was found newly published, withdrawn or retracted.
- **Register defect:** the DOI of `gpy-2011` belongs to a different paper (§2).
- **Unrecorded correction:** the source behind `ggpy-2006` has a published corrigendum to the proof of its Theorem 1 (§3). Its text was not read.
- A second correction, to the Polymath paper cited by GF-622 to GF-624, changes reference identifiers only (§4).
- The checker queries only unsettled sources, so it cannot report either of the first two items. Both predate Phase 87, whose report did not recheck sources marked `published`.

## 0 · Reviewed commit

`3eded17a` descends from the dispatch commit `bfd69d25` and changes three notes: Phase 87 `Frequency.md` and `RationalLogs.md`, and the Phase 88 `PriorArt/README.md`. It changes no register, script or registry file. The working `AGENTS.md` matches the committed blob `86538053`. The register and the checker are unchanged since the Phase 87 reviewed commit `01cc8df8`.

The citation locators it adds are where it says: Darling π, Theorem D (p. 1) and Lemma 2 (§3, p. 3); Darling lemniscate, Theorem 1 (p. 1); Krisman, Corollary 1.4 (p. 2) and Lemma 3.1 (p. 7); Liu–Jiang–Zhang, Lemma 7, (19) (p. 12). This checks locations, not the mathematical comparison.

## 1 · Checker replay on Hail

`git -c core.autocrlf=false archive` of the reviewed commit, limited to `scripts/check_external_inputs.py`, `docs/data/external-inputs.toml` and `docs/registry/`, was unpacked in a fresh `mktemp -d` directory on Hail, removed afterwards.

```sh
python3 -I -B scripts/check_external_inputs.py --online --json report.json
```

Python 3.14.4, **exit 0**, 07:40 UTC. SHA-256: script `fabb3f48c1d8b1c42143ad6968e7922a8f0c1f3b66fb45d4b4f2979a142a4a71`, register `a223c421f2b27e228dfc9c9dab18b981a5a40c59ad1276b532d1fd4b3c5897f2` (both as in Phase 87), report `99fe5d056713bf9245dda4e570ef7177ca770e8914cc6f9f8d28b90474a708ec`.

- 41 registered sources, 24 not published after refereeing, none unused.
- 12 unsettled arXiv entries returned, at the Phase 87 versions. Eleven have no journal reference, DOI or withdrawal flag.
- The twelfth gives the one publication alert, `borwein-bradley-zeta21`. The other 12 rows are "check by hand".

Additional queries covered all registered arXiv identifiers, published ones included; their metadata and comments showed no withdrawal or retraction wording. Crossref showed no update record on 18 queried DOI records, and OpenAlex marked none retracted. A missing update record is weak evidence: the corrigendum in §3 is not linked this way.

## 2 · `gpy-2011`: wrong DOI

| | |
| --- | --- |
| Register | `10.5486/PMD.2011.5092` |
| What that DOI is | Niederreiter, *Discrepancy bounds for hybrid sequences involving matrix-method pseudorandom vectors*, pp. 589–603 |
| Correct DOI | [`10.5486/PMD.2011.5140`](https://doi.org/10.5486/PMD.2011.5140): Goldston, Pintz, Yıldırım, *Publ. Math. Debrecen* 79 (2011), 433–444 |

The publisher's PDF (SHA-256 `c1d946ace62a0c0ec4bee1990a5cc733170fb467ae4ca85edc6a458bda060772`) prints the correct DOI. Its Theorem 1, p. 434, reads "For any fixed *η* > 0, we have *P*(*x*, *η*) ≫<sub>*η*</sub> 1, as *x* → ∞." with (1.3), the same as [arXiv v1](https://arxiv.org/pdf/1103.3986v1). GF-591 uses it at *η* = 1/2. The status `published`, the reference and GF-591 are unaffected.

**Proposed edit, not applied:** replace the `doi` value, then run `python3 scripts/portal.py build`, which regenerates [`docs/external-inputs.md`](../../docs/external-inputs.md).

## 3 · `ggpy-2006`: corrigendum not recorded

Goldston, Graham, Pintz and Yıldırım, *Corrigendum: Small gaps between products of two primes*, *Proc. London Math. Soc.* 106, issue 2, 477–480, [`10.1112/plms/pds053`](https://doi.org/10.1112/plms/pds053). Crossref dates it 11 September 2012. The abstract in OpenAlex's record reads: "We correct a mistake in the proof of Theorem 1 of the paper in the title."

**Not compared.** The publisher's pages returned HTTP 403 and no other copy was obtained. It is unknown whether the statement or the constant *C*<sub>1</sub>(*ν*) changes. The register cites the arXiv version, whose only version is from 2006.

| Use | Exposure |
| --- | --- |
| GF-196 (BA-78), the only record listing `ggpy-2006` | The [literature note](../../notes/phase37/w1-literature-priority-sonnet.md), row H4, quotes Theorem 1's threshold *k* ≥ *C*<sub>1</sub>(*ν*). The record claims that printed hypotheses do not cover a transfer. Recheck that row against the corrigendum. |
| GF-51, C3.3 | Uses the three-form statement at *k* = 3, Theorem 2 in arXiv v1, not Theorem 1. No effect identified. |

No conclusion is shown to be wrong. **Proposed edit, not applied:** add the corrigendum DOI and "not compared" to the `notes` field.

## 4 · Published inputs cited by Phase 87 records

GF-622 to GF-624 cite D. H. J. Polymath, Theorem 4(ii), with `input_sources = []`. The [published paper](https://doi.org/10.1186/s40687-014-0012-7), p. 3, states "Unconditionally, we have the following bounds:" including "(ii) H2 ≤ 398, 130". Here H<sub>2</sub> is the lower limit of *p*<sub>*n*+2</sub> − *p*<sub>*n*</sub>. The number agrees with Theorem 1.4(ii) of [arXiv:1407.4897](https://arxiv.org/abs/1407.4897). The [2015 erratum](https://doi.org/10.1186/s40687-015-0033-x) adds arXiv identifiers to the reference list and notes one publication. It does not affect the clause.

A title search for Marcovecchio, *The Rhin–Viola method for log 2*, showed no corrigendum. The other published bounds named in Phase 87 `inputs` fields were not checked for corrections.

CC-85 is new since the Phase 87 check and cites two unrefereed clauses. Both match the sources:

- [Krisman 2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1#page=2), Theorem 1.1: |*x* − *p*/*q*| > s<sub>*D*</sub>(*q*)/*q*<sup>2+*ε*</sup> for finite prime set *D*, all large *q* and every integer *p*.
- [Yu 2612.11441v1](https://arxiv.org/pdf/2612.11441v1), Theorem 1.1 (PDF SHA-256 `2f79d198080d6fffb56d371ea080641553daa33e219715cf5244cb9d142d9aab`): the same form for π with numerator factor s<sub>*P*</sub>(|*p*|) and nonzero *p*.

The [proof note](../../notes/phase87/Transfer/ShortDenominator.md) takes *D* = {2} and, for π, empty *P*. CC-85 stays conditional. Its proof was not re-derived.

## 5 · Other sources against Phase 87

| Source | State now | Change |
| --- | --- | --- |
| `borwein-bradley-zeta21` | DOI record names the 2006 journal article. World Scientific article and PDF URLs return 403, not circumvented. arXiv v2 and carma hashes `3721ce6b…f8b90`, `410d5575…041f9`. | Published row still not compared. Keep `preprint`. |
| `bugeaud-2022` | Publisher redirects to "no subscription". | Published Theorem 1.1(1.2) still not compared. |
| `dusart-2010` | Springer serves a subscription preview. | Published paper still not checked for Prop. 6.8. |
| `matomaki-radziwill-2020` | Author's list still marks it "Pre-print". | None. |
| `yaroshevskaya-2026a`, `-2026b` | Landing pages 403. DataCite titles and dates as recorded, no related identifiers. | None. Content not inspected. |
| `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout` | PDF hashes match; next version URL 404; no withdrawal wording found on the record pages. | None. |
| `anderson-2026` | PDF hash `db3d5faa…ffb8e5`, as archived. | None. |
| Repository heads | `openai/math` `25d68c07`, `grh-lean` `72fead10`, Mira-Cult `85b63806`, Yu base-*b* `d8a209a2`, Krisman `7c531763`. | All as in Phase 87. |
| `openai-euler-pi-2026` | Sutherland's page still reads 19 December 20:13 UTC. | None. |

### Unregistered sources in the Phase 88 bibliography

| Source | State now |
| --- | --- |
| Darling, π and lemniscate, [2612.03143v1](https://hexagonmath.org/pdf/2612.03143v1) and [2612.05088v1](https://hexagonmath.org/pdf/2612.05088v1) | Hashes match [PriorArt](../../notes/phase88/PriorArt/README.md); v2 URLs return 404; no journal version in a Crossref title search. Zenodo latest is v1 for π and v1.0.1 for the lemniscate. |
| Darling, linear forms, [Zenodo 25309684](https://zenodo.org/records/25309684) | Latest is v1. |
| Liu–Jiang–Zhang, [2610.10192v3](https://arxiv.org/abs/2610.10192v3) | v3 of 5 November is latest; no journal reference or DOI. |
| aiXiv [2612.02568](https://aixiv.online/abs/2612.02568) | Page retrievable. Content not audited. |

No registry record names the Darling papers or 2610.10192. Before a Phase 88 result uses one as an input, register it as `preprint`.

## Limits

- Live pages can change after the check. Title searches can miss renamed publications and corrections.
- No theorem was re-proved and no Lean source was rebuilt.
- Matching hashes show that bytes are unchanged, not that their mathematics is correct.
