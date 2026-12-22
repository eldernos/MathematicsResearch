# Phase 85 · External-inputs verification

Reviewed `ece79b113dec8b4cbd5252928e448159fb7d6b60`, checked on 22 December 2026 under [`docs/phase85-dispatch.md`](../../docs/phase85-dispatch.md) (closeout block) and the closing-a-phase step 6 of [AGENTS.md](../../AGENTS.md). The scope is external inputs only. The report changes no register entry, registry record or benchmark. Cross-model review is not independent human peer review. This report is not a receipt for any other closeout step.

**Rule applied.** A `review_status` is recommended to change only on evidence beyond bibliographic metadata, as the task required. [`docs/external-inputs.md`](../../docs/external-inputs.md) states a laxer policy for `published` (identification from journal, arXiv or Crossref metadata plus a note when numbering is uncompared). The single case where the two differ is `borwein-bradley-zeta21`, below.

## Summary of verdicts

| Source | Result | Recommended status |
| --- | --- | --- |
| `borwein-bradley-zeta21` | Publication identified by arXiv and Crossref metadata. Published page **inaccessible**. The 672 ζ(3) row is identical on two author-hosted copies and the coefficients reproduce ζ(3) to 60 digits. | Keep `preprint`; sharpen the note. Alternative: `published` under the register policy with the numbering note. |
| `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout` | Hexagon pages confirm the cited versions are current. No later version. PDF hash recorded for all four. | Keep `preprint`. |
| `openai-prime-gaps-2026` | Primary PDF reproduces the registered SHA-256 and is unchanged on `main`. | Keep `preprint`. |
| `openai-euler-pi-2026` | Declaration present at the pinned commit and on `main`. Third-party verification page consistent with the register note. | Keep `unrefereed-claim`. |
| `openai-math-2026`, `grh-lean-2026`, `cult-claim-0002` | Pinned commits resolve in public repositories. | Keep `unrefereed-claim`; record repository URLs. |
| `yaroshevskaya-2026a`, `yaroshevskaya-2026b` | DOIs resolve in DataCite. Titles recovered. DOI registration date of `b` contradicts the register. Landing pages inaccessible. | Keep `preprint`; correct title and date fields. |
| `anderson-2026` | No public locator. Not verifiable here. | Keep `preprint`. |
| 11 arXiv-hosted preprints | arXiv API shows no journal reference, DOI or withdrawal. No version change from the registered one. | No change. |

No registered source reached the evidence needed to move to `published` by this review. No source is withdrawn.

## 1 · Checker replay on Hail

`scripts/check_external_inputs.py --online` was run on Hail from a private exact transfer. `git archive` of `ece79b11` contained only `scripts/check_external_inputs.py`, `docs/data/external-inputs.toml` and `docs/registry/`. It was sent by `scp` to a scratch directory, with no push and no public host. Both files matched the worktree by SHA-256: the register is `49225f97112b9a6ed42a22d5d339a9347a6700a2cecf6581d3de73c3aed89f2f` and the script is `5074d2bd0352a595a41d52c91d6a544de91428544ff9d5ef3b1533f57cfc3b04`. The command was `python3 -I -B scripts/check_external_inputs.py --online --json …` under Python 3.14.4. It **exited 0**. The scratch files on Hail were deleted afterwards.

- 41 registered sources, 24 not yet published after refereeing, and no registered source unused.
- Twelve arXiv-hosted unsettled sources were queried. Eleven returned no journal reference, no DOI, no withdrawal and the registered latest version: `bugeaud-2022` v1, `matomaki-radziwill-2020` v1, `tao-teravainen-2025` v2, `kalisch-2026` v1, `bergelson-downarowicz-2025` v1, `broadhurst-1998` v1, `dusart-2010` v1, `arndt-2012` v3, `yu-2026-arxiv` v1, `yu-2026-ridout` v1 and `ding-li-zhang-2026` v2.
- One returned publication data. `borwein-bradley-zeta21` (arXiv `math/0502034`, latest v2) carries journal reference `International Journal of Number Theory, Vol. 2, No. 1 (2006), pp. 65--103. MR2217795 (2007e:11109)` and DOI `10.1142/S1793042106000383`.
- Twelve non-arXiv sources were flagged "check by hand": `ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026` and `openai-euler-pi-2026`. Section 3 covers each of them, except `anderson-2026`, which cannot be located. The script cannot check a source outside arXiv, so its silence on those rows is not evidence.

## 2 · Borwein–Bradley, 672 ζ(3) row (`borwein-bradley-zeta21`)

The citing record is [`GF-261`](../../docs/registry/GF.toml), which uses the row as the cubic input *T* in the combination *W* = 4*V* − 3*T* with value 672 ζ(3). It cites the row, not a numbered statement.

**Published page: inaccessible.** Every route to the version of record failed.

| Attempt | Result |
| --- | --- |
| [`doi.org/10.1142/S1793042106000383`](https://doi.org/10.1142/S1793042106000383) | Redirects to `worldscientific.com/doi/abs/…`. |
| `worldscientific.com/doi/{abs,pdf,epdf,}10.1142/S1793042106000383` | HTTP 403 with a Cloudflare "Just a moment" challenge. Same from Hail. The challenge was not bypassed. |
| Unpaywall and OpenAlex | `is_oa = true`, status green, the only open copy is the arXiv submitted version. OpenAlex also lists figshare, a University of Newcastle handle and two CiteSeerX records, all labelled submitted version. No open copy of the version of record. |
| Wayback Machine | An abstract-only snapshot of 22 July 2023 exists. It lacks the formula. No PDF snapshot exists. |

**Publication metadata (agreeing).**

- [arXiv abstract page](https://arxiv.org/abs/math/0502034v2) and API: journal reference and DOI as above. Comments: "v1: 34 pages AMSLaTeX. v2: 41 pages AMSLaTeX. … To appear in International Journal of Number Theory. Title changed". Submitted 1 Feb 2005, v2 revised 3 Nov 2005.
- [Crossref](https://api.crossref.org/works/10.1142/S1793042106000383): "THIRTY-TWO GOLDBACH VARIATIONS", Int. J. Number Theory 2(1), pp. 65–103, issued March 2006, authors Borwein and Bradley, 71 references deposited.

**Direct comparison of the cited preprints (verified).**

| File | Locator | SHA-256 |
| --- | --- | --- |
| [arXiv v2 PDF](https://arxiv.org/pdf/math/0502034v2) | §1, item (2), page 6 of 41, displayed equation after "Explicitly," | `3721ce6b1eebe50ff9234d2f5e1e13dc97b0e7966b0df99f21ca8277dbdf8b90` |
| [carma `z21.pdf`](https://carmamaths.org/resources/jon/Preprints/Papers/Published-InPress/Zeta21/z21.pdf) | page 6, same item | `410d5575e791071b0a4aa0d5c852af62fe83de1d01fceb46ea6a50667f5041f9` |

I rendered page 6 of both PDFs and compared the rows visually. They agree term by term. The row is

> ζ(3) = (1/672) Σ_{k≥0} 2^(−12k) [ 2048/(24k+1)³ − 11264/(24k+2)³ − 1024/(24k+3)³ + 11776/(24k+4)³ − 512/(24k+5)³ + 4096/(24k+6)³ + 256/(24k+7)³ + 3456/(24k+8)³ + 128/(24k+9)³ − 704/(24k+10)³ − 64/(24k+11)³ − 128/(24k+12)³ − 32/(24k+13)³ − 176/(24k+14)³ + 16/(24k+15)³ + 216/(24k+16)³ + 8/(24k+17)³ + 64/(24k+18)³ − 4/(24k+19)³ + 46/(24k+20)³ − 2/(24k+21)³ − 11/(24k+22)³ + 1/(24k+23)³ ].

An exact-decimal evaluation of the 23 transcribed coefficients with 40 terms of the sum differs from the 60-digit value of ζ(3) by 1.6 × 10⁻⁶⁰ in magnitude, which is the working precision. This is a **finite certificate** that the transcribed row is a correct identity. It says nothing about the published pagination or typesetting, so it does not satisfy the direct-comparison condition.

**Verdict: unresolved, published page not compared.** The publication of this work in the IJNT is identified beyond doubt. The cited row is correct as an identity and agrees on both accessible preprint hosts. What remains uncompared is the version of record, whose pp. 65–103 (39 pages) differ in length from the 41-page arXiv v2.

**Status recommendation.**

1. Under this review's rule (no change on metadata alone), **keep `preprint`**. Replace the register note with: "Publication identified (arXiv journal reference, Crossref, MR 2217795). Published page not accessible (publisher blocks automated access; no open copy of the version of record). The row for 672 ζ(3) is identical on arXiv v2 and carma `z21.pdf` p. 6 and reproduces ζ(3) to 60 digits (checked 22 December 2026, Phase 85)."
2. If the owner prefers the register's own policy, `published` with `published_ref = "Int. J. Number Theory 2 (2006), 65–103"`, `doi = "10.1142/S1793042106000383"` and a note that the published numbering is uncompared is permitted. The risk is small because `GF-261` cites a row and the row has now been certified numerically. This is the owner's call. I do not make it here.
3. The manual step that would close this: someone with institutional access to World Scientific opens the DOI page and compares the displayed 672 ζ(3) equation in the published §1, item (2), with the row above. Record the page and the row.

## 3 · Manual non-arXiv sources

All requests were public, unauthenticated and rate-limited. Hash and size values are for the bytes fetched on 22 December 2026.

**Hexagon preprints.** Each abstract page (`hexagonmath.org/abs/<id>`) shows the version below as the current one.

| Key | Page | Version and date | PDF SHA-256 (bytes) | Later version |
| --- | --- | --- | --- | --- |
| `ringer-2026` | `2612.01141` | v1, 10 Dec 2026 | `06c876abc267bcca5d74d520fce421464077db5432a3253a829be6d61201711c` (1,735,615). Equals the register hash. | `v2` → HTTP 404 |
| `yu-2026` | `2612.00356` | v3, 3 Dec 2026 | `8d63667b233fac2d3cff16bfa3e868db16e35c690e10e59bfc54549950082f02` (321,957) | `v4` → HTTP 404 |
| `krisman-2026` | `2612.00426` | v1, 4 Dec 2026 | `07cd587c93d3ac4f8d9ab05e5a5956a231908aa44b0b08fcf0b231988ea1d07f` (440,605) | not probed, page shows only v1 |
| `krisman-2026-ridout` | `2612.00577` | v1, 6 Dec 2026 | `32ca15f27bbeca3a681b3a15ad76a6c177ddc1bd0f7b209878d9dd6a0fa78b1e` (411,412) | not probed, page shows only v1 |

Hexagon intermittently answered 503 "temporarily busy" for PDFs. The first Ringer fetch failed and a retry succeeded. The pages label these texts "Primarily AI-generated text" and carry no journal, DOI, withdrawal or supersession notice. I did not re-audit any theorem. Verdict for all four: keep `preprint`, and add the three missing hashes to the notes.

- `yu-2026` pins repository commit `96ae451c6e9d88c68289832334c981ebd6b1bf74`. It resolves in [`YinkaiYu/pi-base-b-irrationality-exponent`](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent) ("Add arXiv:2612.06532 link and citation metadata", 7 Dec 2026). The branch is six commits ahead, and the changes since the pin touch only `CITATION.cff`, `README.md`, `docs/README.md`, `paper/main.html` and `scripts/export_paper.py`. No Lean file changed.
- `krisman-2026` pins `7c531763a45e8d40ad13b902afd3579614e035c6`. It resolves in [`telaviv/log-base-b-irrationality-exponent`](https://github.com/telaviv/log-base-b-irrationality-exponent) ("Lean proof that the base-b irrationality exponent of log r is one", 4 Dec 2026). I found it by GitHub commit-hash search and confirmed it by direct API lookup. The register records no repository URL, so add it.

**OpenAI preprint.** `openai-prime-gaps-2026`: the PDF at the pinned commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a` ("Initial commit", 6 Oct 2026 in [`openai/math`](https://github.com/openai/math)) has 434,255 bytes and SHA-256 `7a4a37fa92b30f4e9749ed16a6e8d715eb98ab0c0332cc5061ac6b2a067009ed`, equal to the register. The copy at `main` is byte-identical. Hash and presence only; the theorem audit recorded in the register was not repeated. Keep `preprint`.

**Lean and repository claims.**

- `openai-euler-pi-2026`: `EulerPi.lean` at `0a7d702b…` declares `theorem algebraicIndependent_e_pi : AlgebraicIndependent ℚ ![Real.exp 1, Real.pi]` at line 19, proved from `EAndPi.assembled`. The file at `main` is byte-identical. Commit `0a7d702b…` is the PR #8 merge of 12 Dec 2026. [Sutherland's page](https://math.mit.edu/~drew/schanuel/index.html#AlgebraicIndependenceEPi) (last updated 19 Dec 2026 20:13 UTC, checks run with Claude Code, source `openai/math` at `0a7d702b`) reports: sandboxed build passes, 14 of 14 theorems depend on exactly `propext`, `Classical.choice`, `Quot.sound`, the challenge files compile against pristine Mathlib with 14 `sorry` warnings (the statements) and 0 errors, whole-closure `lean4lean` replay passes (exit 0, 1 h 5 min), and whole-closure `leanchecker --fresh` **did not complete** (ran out of memory at 24 h 35 min, no declaration rejected, "not a verdict"). The page says that whether the statements say what the papers claim "is a separate question, not settled by these checks". The register note matches. Keep `unrefereed-claim`.
- `openai-math-2026`: commit `0a7d702ba75db81ba09de7600adeefcd637588c1` exists in `openai/math` (PR #8 merge, 12 Dec 2026 17:28 UTC). The repository has been pushed since (20 Dec 2026), so the pin matters. Keep `unrefereed-claim`; record `https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1` as the URL.
- `grh-lean-2026`: [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) exists, default branch `main`, not archived. `72fead10` is `72fead102f663d5c7a407964a13dc0cf9d977207`, "Lean proof of GRH", 25 Nov 2026 20:38 UTC, with the last push at 20:45 UTC the same day. The register's "URL inferred from the repository slug" is now confirmed. Keep `unrefereed-claim`.
- `cult-claim-0002`: commit `149831943806a656c9efaa14cacbd9c915b2a2ba` exists in [`Mira-Cult/math`](https://github.com/Mira-Cult/math) (23 Nov 2026, "Make the Erdős–Borwein theorem the research folder README"). It changes `notes/number-theory/normal-numbers/0002-erdos-borwein-positive-word-density.md`, the `erdos-borwein-positive-word-density/` README and `proof.md`, among others. The register records no URL, so add `https://github.com/Mira-Cult/math/commit/149831943806a656c9efaa14cacbd9c915b2a2ba`. Keep `unrefereed-claim`.

**ResearchGate preprints.** Both DOIs resolve at doi.org, and DataCite returns records with publisher "Unpublished" and resource type Preprint. The landing pages answer 403 to automated clients, so neither body text nor any claim was read.

| Key | DataCite title | DOI registered |
| --- | --- | --- |
| `yaroshevskaya-2026a` (`10.13140/rg.2.2.14607.21924`) | Digit Changes in Several Coprime Bases: Above and at the Critical Ratio | 3 Dec 2026 16:59 UTC |
| `yaroshevskaya-2026b` (`10.13140/rg.2.2.35110.15686`) | Digit Changes at the Critical Ratio | **11 Dec 2026** 03:11 UTC |

The register describes `b` as "5 Dec 2026", gives no titles and says the order of the two dates was not stated. The date for `a` (3 Dec) agrees with DataCite. The DOI for `b` was registered six days after the register's date. The text may have been uploaded earlier and the DOI minted later, which cannot be settled without the landing page. Recommendation: keep `preprint`, fill both titles, and replace "5 Dec 2026" with "DOI registered 11 Dec 2026 (DataCite)" in the title and notes of `yaroshevskaya-2026b`. Check what the cited registry results claim about the date before editing.

**Not verifiable.** `anderson-2026` ("alphaXiv 2612.copeland-erdos-discrepancy, manuscript v1.1") has no URL and is not an arXiv identifier. A Crossref title query found no match. It is the owner's own manuscript, so I did not look for it on any server or upload anything. Keep `preprint` and record a stable URL when one exists.

## 4 · Other preprint-status sources

Two sources with a known published relative were checked beyond the arXiv API, because the register already records them.

- `bugeaud-2022`: Crossref DOI `10.5486/PMD.2023.9661` matches ("B′", Publ. Math. Debrecen 103(3–4), 499–533, 1 Oct 2023, author Bugeaud). Unpaywall reports `closed`. Theorem 1.1 (1.2) cannot be compared on a public copy. Keep `preprint`.
- `dusart-2010`: Crossref `10.1007/s11139-016-9839-4` is "Explicit estimates of some functions over primes", Ramanujan J. 45(1), 227–251, online 27 Oct 2016, a revised work with a different title. Unpaywall reports `closed`. Prop. 6.8 cannot be located there. Keep `preprint`.

I also ran a Crossref bibliographic search by title for the other preprint-status sources (Matomäki–Radziwiłł, Tao–Teräväinen, Kalisch et al., Bergelson–Downarowicz, Broadhurst, Arndt, Yu ×2, Ding–Li–Zhang, Ringer, Krisman, Anderson, Yaroshevskaya ×2). It returned no journal article that matches any title. The search is fuzzy and the matches were noisy, so this is absence of a hit and not evidence that no publication exists. Matomäki and Radziwiłł's author page, read in Phase 83, remains the recorded basis for their entry.

## 5 · Actionable verdicts

| # | Action | Owner |
| --- | --- | --- |
| 1 | Do **not** change any `review_status` on this evidence. | all |
| 2 | `borwein-bradley-zeta21`: replace the note as in §2 (checked 22 Dec 2026). Decide whether to adopt the register policy and set `published`. Optionally compare the printed row via institutional access. | owner |
| 3 | Add PDF SHA-256 to the notes of `yu-2026`, `krisman-2026` and `krisman-2026-ridout` (§3 table). | register editor |
| 4 | Add repository URLs for `krisman-2026` (`telaviv/log-base-b-irrationality-exponent`), `cult-claim-0002`, `openai-math-2026`. Drop "URL inferred" from `grh-lean-2026`. | register editor |
| 5 | Fix the Yaroshevskaya titles and the `b` date (§3). | register editor |
| 6 | Update `checked` to 2026-12-22 only on entries edited for these facts, with the note stating what was verified. | register editor |
| 7 | No benchmark status, registry result or `provisional` mark is affected. After editing the register run `python3 scripts/portal.py build` and `check --strict`. | closeout |

## Limits

- Claims rest on public pages read on 22 December 2026. The Hexagon, GitHub and Crossref states may change.
- No theorem was re-audited here except the 672 ζ(3) row, which was compared and tested numerically.
- Finite computations (hash and the 60-digit evaluation) certify only what they compute.
- The publisher block was not circumvented, and no uploaded or private material was used.
