# Phase 86 · External-inputs verification

Reviewed `043f1d06d681a393a67b6020563a7d1e86d9e00e` on 22 December 2026, under [`docs/phase86-dispatch.md`](../../docs/phase86-dispatch.md) J1 and step 6 of *Closing a Phase* in [AGENTS.md](../../AGENTS.md). Only external inputs are in scope. No register entry, registry record or benchmark is changed. Public, unauthenticated sources only. Cross-model review is not independent human peer review.

## Verdict

- No `review_status` change is supported. No source was found withdrawn or newly refereed.
- The two Phase 86 results with external sources, CC-77 and LS-59, cite theorems that say what the project uses, at the recorded locators. Both carry the provisional mark.
- One register note is stale: `anderson-2026` (§4).

## 1 · Checker replay on Hail

`git archive` of the reviewed commit, limited to `scripts/check_external_inputs.py`, `docs/data/external-inputs.toml` and `docs/registry/`, was sent by `scp` to a fresh `mktemp -d` directory on Hail, which was removed afterwards.

```sh
python3 -I -B scripts/check_external_inputs.py --online --json report.json
```

Python 3.14.4, **exit 0**, 20:32 UTC. The archive was made on a Windows checkout, so the transferred files have CRLF endings: script SHA-256 `5074d2bd0352a595a41d52c91d6a544de91428544ff9d5ef3b1533f57cfc3b04`, register `d700d295bc678bf01b95fe748b9c70a5d9ac9ed36d8e628780bdad73a4cddae7`.

- 41 registered sources, 24 not published after refereeing, none unused.
- 12 arXiv sources queried. 11 have no journal reference, DOI or withdrawal flag and no new version: `bugeaud-2022` v1, `matomaki-radziwill-2020` v1, `tao-teravainen-2025` v2, `kalisch-2026` v1, `bergelson-downarowicz-2025` v1, `broadhurst-1998` v1, `dusart-2010` v1, `arndt-2012` v3, `yu-2026-arxiv` v1, `yu-2026-ridout` v1, `ding-li-zhang-2026` v2. Their arXiv comment fields carry no retraction or publication notice.
- The one publication alert is `borwein-bradley-zeta21` (§3).
- The other 12 rows are not on arXiv and are only flagged "check by hand"; see §4.

A Crossref title and first-author search for every `preprint` entry (five results each, title similarity above 0.8) returned no match. This is absence of a hit, not proof that nothing is published.

## 2 · Krisman inputs for CC-77 and LS-59

Both abstract pages show version 1, both `v2` URLs return 404, and both PDFs reproduce the pinned hashes. The pages read "Primarily AI-generated text · Human understanding: no parts". Both sources remain unrefereed.

| Result | Source and locator | PDF SHA-256 |
| --- | --- | --- |
| CC-77 | [`2612.00426v1`](https://hexagonmath.org/pdf/2612.00426v1#page=2), Theorem 1.2, p. 2 | `07cd587c93d3ac4f8d9ab05e5a5956a231908aa44b0b08fcf0b231988ea1d07f` |
| LS-59 | [`2612.00577v1`](https://hexagonmath.org/pdf/2612.00577v1#page=2), Theorem 1.1, eq. (1.1), p. 2 | `32ca15f27bbeca3a681b3a15ad76a6c177ddc1bd0f7b209878d9dd6a0fa78b1e` |

**Theorem 1.2 (00426).** For *x* = *u* log *s* + *v*, with *s* a positive rational other than 1, *u* a nonzero rational, *v* rational, a finite prime set *S* and ε > 0: |*x* − *p*/*q*| > *q*^(−1−ε) for all integers *p* and all large *S*-smooth *q*.

- CC-77 uses *x* = ln 2 and *q* = *D*·2^*p*, with *D* fixed, so *S* (the primes of 2*D*) is fixed. [Literal.md](../../notes/phase86/Logarithm/Literal.md) takes excess (ν−1)/2, which gives the bound 2^(−ν*p*) for large *p*. The fixed-prime restriction matches the CC-77 scope, which does not extend it to varying depth.
- `StatementB` in [`MuBLog/Statements.lean`](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Statements.lean) states the same clause. The repository `HEAD` is still the pinned commit. The Lean proof was not rebuilt here.

**Theorem 1.1 (00577).** For the same *x*, a finite prime set *D* and ε > 0: |*x* − *p*/*q*| > s_D(*q*)·*q*^(−2−ε) for all large *q* and all *p*, unreduced fractions allowed, where s_D(*q*) is the *D*-part of *q*.

- LS-59 applies it to *x* = *d* − ln 2 with *d* a fixed rational, to denominators built from the literal heads (*D* = {*q*}), and to the reset bound with the empty prime set ([README §§2–3](../../notes/phase86/Logarithm/README.md)). These fall inside the hypotheses. The source gives nothing uniform for a moving origin, and the statement of LS-59 does not ask for it.

This check compares hypotheses and conclusions. It does not re-audit either proof or re-derive CC-77 or LS-59.

## 3 · Borwein–Bradley, 672 ζ(3)

**Published page: still inaccessible, not compared.**

- `doi.org/10.1142/S1793042106000383` leads to World Scientific, HTTP 403. The publisher's PDF URL also returned 403. The block was not circumvented.
- [Crossref](https://api.crossref.org/works/10.1142/S1793042106000383): *Int. J. Number Theory* 2(1), 65–103, March 2006. No update record on the work, and no work recorded as updating it (0 results for `filter=updates:`).
- OpenAlex: `is_retracted` false. The publisher's version has no open copy; the listed full texts are submitted versions.
- [arXiv v2](https://arxiv.org/pdf/math/0502034v2) and the [carma copy](https://carmamaths.org/resources/jon/Preprints/Papers/Published-InPress/Zeta21/z21.pdf) reproduce the Phase 85 hashes `3721ce6b…f8b90` and `410d5575…041f9`, so the Phase 85 row comparison and transcription check still apply. The row is in §1.4, p. 6, under identity family 2 for ζ(3). The register locator is correct.

The only registry user is GF-261. Keep `preprint`. The checker's "ACTION: … set review_status = published" line is left unapplied deliberately. [`docs/external-inputs.md`](../../docs/external-inputs.md) would permit `published` with an uncompared-numbering note; that remains the owner's choice, and the stricter reading is kept here.

Not queried: Unpaywall, which requires a contact email. The institutional repository copies listed by OpenAlex were not opened.

## 4 · Comparison with [the Phase 85 report](../phase85/ExternalInputs.md)

Its register edits (hashes, URLs, Yaroshevskaya titles and date wording, `grh-lean` commit, Borwein–Bradley note) are present at the reviewed commit.

| Source | Live state now | Change since Phase 85 |
| --- | --- | --- |
| `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout` | All four PDF hashes match; the next version URL is 404 for each. | None. |
| `yu-2026` repository | `HEAD` `d8a209a2`, 6 commits ahead of pin `96ae451c`; only `CITATION.cff`, two READMEs, `paper/main.html`, `scripts/export_paper.py` differ. | No Lean file changed. |
| `openai-prime-gaps-2026` | PDF at pin and on `main` both match the register hash. `openai/math` `HEAD` has moved to `25d68c07`. | Cited file unchanged. |
| `openai-euler-pi-2026` | `EulerPi.lean` identical at pin and on `main`. [Sutherland's page](https://math.mit.edu/~drew/schanuel/index.html) still reads last updated 19 Dec 20:13 UTC. | None. |
| `openai-math-2026` | A file at pin `0a7d702b` is served. The `.patch` view of the commit returned 403, so only the pin's existence was rechecked. | None observed. |
| `grh-lean-2026` | Commit resolves and is still `HEAD`. | None. |
| `cult-claim-0002` | Commit resolves; `HEAD` has moved to `85b63806`. | Later commits were not inspected. |
| `yaroshevskaya-2026a`, `-2026b` | DataCite titles and registration dates (3 and 11 Dec) as recorded; landing pages 403. | None. No registry file says "5 Dec". |
| `matomaki-radziwill-2020` | Author's list still marks it "Pre-print". | None. |
| `bugeaud-2022`, `dusart-2010` | Crossref records as before, no update notice. Published clauses not compared. | None. |
| `anderson-2026` | Record page and PDF now retrievable, not marked withdrawn. Downloaded PDF SHA-256 `db3d5faaae1c604884ff866b66d5552b9dd70577592083441e4627a370ffb8e5` equals the archived upload. | **New:** platform bytes now compared. |

### Register correction

`anderson-2026`, `notes`: replace "The individual page was inaccessible during this check." with "The record page was retrieved on 22 December 2026 and its PDF matches the archived SHA-256." Keep `preprint`. No result, benchmark or provisional mark changes. After editing, run `python3 scripts/portal.py build`.

## Limits

- Live pages can change after the check.
- No theorem was re-proved and no Lean source was rebuilt.
- Matching hashes show that bytes are unchanged, not that their mathematics is correct.
