# Phase 83 · Wave 2 · Independent Adversarial Review of Package F4

Reviewed commit `855f775c4058d20d6e806911054f09beee22ed11` (tree `c7523e28240cb7f3cd3260815f7011aaa55c6d3b`), verified with `git rev-parse HEAD` and `git rev-parse HEAD^{tree}` on a clean worktree before writing this file. Exclusive write scope: `reviews/phase83/F4-review.md` only. No child agents, no push.

**Notice.** This is an independent cross-model adversarial review of [notes/phase83/Sources/README.md](../../notes/phase83/Sources/README.md), [check_sources.py](../../notes/phase83/Sources/check_sources.py), [inputs.json](../../notes/phase83/Sources/inputs.json) and [expected_output.txt](../../notes/phase83/Sources/expected_output.txt) against [docs/phase83-dispatch.md](../../docs/phase83-dispatch.md) (§F4 and §Independent review), [CC-74](../../notes/phase82/Sources/README.md), the four classical dossiers in [notes/phase82/Bases/README.md](../../notes/phase82/Bases/README.md#3-f1c--primary-source-dossiers), [docs/external-inputs.md](../../docs/external-inputs.md) and [docs/benchmarks/classical-constants.toml](../../docs/benchmarks/classical-constants.toml). **Cross-model review is not independent human peer review.** No benchmark status changes. Nothing in Package F4 or this review proves normality or nonnormality of any classical benchmark constant.

**Overall verdict: ACCEPT WITH MINOR REVISIONS.** The primary-source claims that this review re-read are accurate, the π/*e* deduction stays qualitative, synthetic Lambert onsets stay separated from true arithmetic rates, and the three-way disambiguation is exact. One live locator is stale: the Matomäki publication-list citation “item 16”. Earliest faulty step: **that locator**. No mathematical gap and no premature benchmark promotion.

---

## 0. Claim-by-claim verdicts

| # | Claim and locator in `notes/phase83/Sources/README.md` | Evidence label | Verdict | Earliest faulty step | Key check |
| --- | --- | --- | --- | --- | --- |
| F4.1 | Ringer, Hexagon 2612.01141v1, 10 Dec 2026; v2 HTTP 404; PDF 1,735,615 bytes, SHA-256 `06c876abc267bcca5d74d520fce421464077db5432a3253a829be6d61201711c`; Proposition 3.4, Theorem 3.6, E.2 scale, F.19 failure at prime value 2 and base 2¹⁰⁰⁰; keep `preprint` (table row 1; §CC-74) | External input (`preprint`) | **ACCEPT** | None | Independent Hail download of the versioned PDF reproduced the byte count and hash. v2 returned HTTP 404. Theorem 3.6 states that no effective rate of convergence is proved. F.19 requires multiplicative independence of *a* and *B*; 2 and 2¹⁰⁰⁰ are dependent. Proposition E.2 uses progression modulus ℓ ≤ *L*¹ᐟ¹⁰⁰ and *L*^(*A*₀) ≤ log *x* with *A*₀ ≥ 1000. |
| F4.2 | Ding–Li–Zhang, arXiv:2612.11137v2, 14 Dec 2026; middle author Huixi Li; Theorem 1.4 on both consecutive gaps in dyadic shells; Lemma 3.3, §7.3, §4.2, Lemma 5.1, Proposition 5.2, Corollary 5.1; Bombieri–Vinogradov for support strictly below 1/2; τ = 1/16; *v2.tex* 130,040 bytes, SHA-256 `1ca6cf343f833ef5db3f710dc595d14ae4b457f8aab9e5bcd3be2aa2c3aa1bb2`; keep `preprint` (table row 2) | External input (`preprint`) | **ACCEPT** | None | arXiv API returned v2, authors Yuchen Ding, Huixi Li, Zihan Zhang, and empty journal/DOI fields. Independent extract of the e-print reproduced the `v2.tex` byte count and hash. Theorem 1.4 counts *p*ₙ in (*X*, 2*X*] with both adjacent gaps > *C* log *p*ₙ. Corollary 5.1 records 4τ = 1/4 < 1/2 at τ = 1/16. Lemma 3.3 supplies the proof constant 1/(4*M*) with *M* ≥ 1, hence *c*(2) ≤ 1/4. |
| F4.3 | OpenAI, *Positive lower density of large prime gaps*, 25 Sep 2026, folder PDF at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`; Theorem 1.1 on prime indices; Lemmas 5.2–5.3; PDF 434,255 bytes, SHA-256 `7a4a37fa92b30f4e9749ed16a6e8d715eb98ab0c0332cc5061ac6b2a067009ed`; give the manuscript its own source key (table row 3) | External input (`unrefereed-claim` / repository preprint) | **ACCEPT** | None | Theorem 1.1: for each fixed *C* > 0, a positive proportion of indices *n* ≤ *N* satisfy *p*ₙ₊₁ − *p*ₙ > *C* log *p*ₙ on every sufficiently large initial segment of prime indices. Lemma 5.2 derives the squarefree weighted estimate from ordinary Bombieri–Vinogradov and a Cauchy–Schwarz second moment. Independent Hail downloads of the pinned and current `main` PDFs matched the recorded size and hash. The live register key `openai-math-2026` still names the Lean snapshot `0a7d702b`, so a separate prime-gap key is the right Wave 4 repair. |
| F4.4 | OpenAI family 382 at `0a7d702ba75db81ba09de7600adeefcd637588c1`; `EulerPi.lean` proves `AlgebraicIndependent ℚ ![Real.exp 1, Real.pi]`; Sutherland 19 Dec report; qualitative transcendence of π/*e* with no quantitative approximation bound (table row 4; §π/*e*) | External input (`unrefereed-claim`) plus paper deduction | **ACCEPT** | None | The pinned solution module states and proves that declaration. The comparator file states the same target. Sutherland’s page records per-target passes, a supplementary single-process Lean replay that ran out of memory, and a passing lean4lean full-closure replay. Algebraic independence of *e* and π excludes a rational polynomial relation for the ratio, hence transcendence of π/*e*. The declaration supplies no irrationality measure, digit rate, or normality statement. F4 keeps that limitation explicit and does not change any benchmark status. |
| F4.5 | Bugeaud, *B′*, arXiv:2209.00275v1 and Publ. Math. Debrecen 103 (2023), 499–533, DOI `10.5486/PMD.2023.9661`; arXiv journal fields blank; journal full text not compared; do not promote yet (table row 5) | External input (`preprint` at the pinned register; published journal record identified) | **ACCEPT** | None | The official Debrecen page confirms the title *B′*, the author, the DOI, and pages 499–533. arXiv API still shows v1 with no journal reference. This review likewise did not obtain a comparable journal PDF, so F4 is right to replace the stale “no journal version” note only after a clause-by-clause comparison. CC-64 and CC-66 still depend on Ringer. |
| F4.6 | Borwein–Bradley, *Thirty-two Goldbach Variations*; carma PDF and arXiv:math/0502034v2 §1.4; cubic row with base 2¹², period 24, factor 1/672, leading numerators (2048, −11264, −1024, 11776), zero 24th slot; published as Int. J. Number Theory 2 (2006), 65–103, DOI `10.1142/S1793042106000383`; publisher PDF unverified (table row 6) | External input | **ACCEPT** | None | Both the carma Published-InPress PDF and arXiv v2 print that cubic row and credit Broadhurst. The 24-term display ends at (24*k*+23), so the 24th slot is absent. World Scientific and arXiv metadata confirm the 2006 journal publication and page range. F4 correctly withholds promotion until the published row is compared. |
| F4.7 | Bruiltet 2002 / Waldschmidt 1978 dossier check; Bruiltet DOI, p. 244 corollary, B′ coefficients 10³²⁶ and 10³³⁰, §5.4 powers 10¹⁴³ and 10¹⁵¹; Waldschmidt title, pages 445–465, DOI, §4.1, C₂₂ on p. 458, Theorem 4.6 on p. 459; GF-608 citation repair (table rows 9–10; dossier table) | External input | **ACCEPT** | None | The publisher Bruiltet PDF states the p. 244-style corollary with logarithmic-height thresholds 10⁷⁵ and 10⁷⁹ and the displayed B′ coefficients; §5.4 ends with the 10¹⁴³ and 10¹⁵¹ comparisons. Cambridge Core records Waldschmidt, *Transcendence measures for exponentials and logarithms*, J. Austral. Math. Soc. 25 (1978), 445–465, DOI `10.1017/S1446788700021431`. The PDF gives the §4.1 bound exp{−2⁶⁰ (log *q*)(log log *q*)}, the continued fraction [23, 7, 9, 3, 1, 1, 591, …] for 3 ≤ *q* < 583, C₂₂ on the page preceding 459, and Theorem 4.6 on p. 459. GF-608 currently cites the next article’s title, *Simultaneous approximation of numbers connected with the exponential function*, pages 466–478, and places Theorem 4.6 on p. 458. |
| F4.8 | Zeilberger–Zudilin 2020: published bound strictly between 7.103205334137 and 7.103205334138; reject inward μ(π) ≤ 7.1032; outward replacements 7.103205334138 and 7.1033; Bai v2 is a separate comparison (table last rows; §π/*e*, π, *e* and ln 2) | External input (published) | **ACCEPT** | None | The published Moscow paper and arXiv:1912.06345 print 7.10320533413700172750577342281…. The literal inequality μ(π) ≤ 7.1032 is therefore false as a citation of that theorem, while μ(π) < 7.103205334138 and the coarser 7.1033 are valid outward bounds. The exclusion of insertion ratios ≥ 8 survives. Bai arXiv:2609.11276v2 claims the stricter 7.101862832357 and does not repair the 2020 attribution. Live inward citations remain in BC-08, the generated constant page, the expansion and barrier atlases, and GF registry input text; F4’s Wave 4 rounding list matches those sites. |
| F4.9 | No overstatement of external evidence: qualitative π/*e* transcendence is not a measure or a normality theorem; synthetic i.i.d. onsets stay separate from arithmetic rates; no benchmark status change (§Consequences) | Paper proof / Conditional / Open as labelled | **ACCEPT** | None | F4 states that π/*e* is transcendental only as a paper deduction from the external family 382 input, and that the quotient has no numerical approximation or digit rate from that declaration. The 5·10¹⁰ onset, 0.00959641 error and 2.396·10⁻¹⁶⁹ failure bound are kept on the synthetic model; the true arithmetic onset still depends on EffPush. T₂ conclusions remain conditional on the unrefereed gap preprints; simple binary nonnormality of T₂ and normality of the two GF-596 summands remain Open. The package writes only `notes/phase83/Sources/` and changes no roster status. |
| F4.10 | Three-way disambiguation of *P*₂<sup>prime</sup>, BC-24 = π/(3√3) and BC-32 = 1/*E*₂; recommended Wave 4 register and prose actions (CC-74 bullets 3–4) | Finite certificate + register audit | **ACCEPT WITH MINOR REVISIONS** | Matomäki locator, not this claim | Independent Hail replay enclosed the three constants in the stated intervals with adjacent gaps exceeding 0.43051271 and 2.85814683. Live CC-73, CC-74, BA-324, the roster and the source page already separate the identities. Remaining Wave 4 actions are exact: prime superscript in CC-73, link the Phase 82 erratum, leave the three Phase 81 historical files untouched, and update the stale pending-cleanup sentence in the Phase 82 Sources note. The Matomäki “item 16” locator is the revision recorded in §3. |
| F4.11 | Exact replay of `check_sources.py` against the pinned base (§Exact replay) | Finite certificate | **ACCEPT** | None | Independent Hail replay under `python3 -I -B` and `python3 -I -B -O` exited 0, wrote empty stderr, and matched `expected_output.txt` byte-for-byte. Offline replay does not re-fetch sources; this review re-fetched the named primary artifacts separately. |

---

## 1. Primary-source audit

### 1.1 Ringer, Ding–Li–Zhang, and the two OpenAI inputs

The Ringer Hexagon page lists Version 1, 10 December 2026. The versioned PDF downloaded on Hail is 1,735,615 bytes with SHA-256 `06c876abc267bcca5d74d520fce421464077db5432a3253a829be6d61201711c`. The v2 PDF URL returned HTTP 404. Theorem 3.6 of the v1 text states that no effective rate of convergence is proved. The companion `two_point_estimate.tex` at commit `c71cbfc0124c4b0a50bb669d94f092af56ac11f6` distinguishes the progression modulus ℓ, called *W* in Theorem E.1, from the graph parameter, requires ℓ ≤ *L*¹ᐟ¹⁰⁰, and records that Siegel–Walfisz leaves an ineffective threshold. Direct substitution of ℓ = 729 therefore still forces the Phase 82 scale log *X* ≥ 3⁶⁰⁰⁰⁰⁰ > 10²⁸⁶²⁷². F.19 applies only when the prime value *a* and the base *B* are multiplicatively independent; *a* = 2 and *B* = 2¹⁰⁰⁰ fail that hypothesis. F4 keeps `preprint` and does not extract an effective resonant digit rate.

arXiv:2612.11137v2 is dated 14 December 2026. The API lists Yuchen Ding, Huixi Li and Zihan Zhang, with empty journal and DOI fields. The e-print contains `v2.tex` of 130,040 bytes and SHA-256 `1ca6cf343f833ef5db3f710dc595d14ae4b457f8aab9e5bcd3be2aa2c3aa1bb2`. Theorem 1.4 treats both consecutive gaps about a central prime in every sufficiently large dyadic shell, with constants depending only on fixed *C*. Proposition 5.2 invokes Bombieri–Vinogradov for total support strictly below 1/2. The twice-squared detectors in Corollary 5.1 have four factors, and the proof of Theorem 1.4 uses τ = 1/16. F4 keeps `preprint`.

The OpenAI prime-gap manuscript dated 25 September 2026 states Theorem 1.1 as a positive lower proportion of prime indices with right gap > *C* log *p*ₙ on every sufficiently large initial segment. Lemma 5.2 obtains the squarefree weighted estimate from ordinary Bombieri–Vinogradov and Cauchy–Schwarz. The pinned raw PDF, and the current `main` copy, are each 434,255 bytes with SHA-256 `7a4a37fa92b30f4e9749ed16a6e8d715eb98ab0c0332cc5061ac6b2a067009ed`. The live register still stores this gap audit under `openai-math-2026`, whose identifier is the later Lean commit `0a7d702b`. F4’s recommendation to give the gap manuscript its own key is therefore exact.

Family 382 is a different artifact. At the pinned commit, `EulerPi.lean` proves algebraic independence of *e* and π over ℚ, and the comparator file states the same target. Sutherland’s 19 December 2026 report records that AlgebraicIndependenceEPi passed the per-target checks, that the supplementary single-process Lean fresh replay ran out of memory, and that the lean4lean full-closure replay passed. F4 reads that distinction correctly: unrefereed status and externally kernel-checked evidence are different facts.

### 1.2 Publication status of Bugeaud 2023 and Borwein–Bradley 2006

The Debrecen journal page for Bugeaud, *B′*, confirms Publ. Math. Debrecen 103 (2023), 499–533, DOI `10.5486/PMD.2023.9661`. arXiv:2209.00275 remains v1 with blank journal fields. The register note “Neither arXiv nor Crossref shows a journal version (checked 17 December 2026)” is stale. F4 does not promote the entry, because the journal full text was not compared with the cited preprint clause. This review likewise could not open a journal PDF from the public Debrecen paths tried here. The Wave 4 instruction to compare the cited clause before any `published` update matches the phase rule.

Borwein–Bradley, *Thirty-two Goldbach Variations*, is the published Int. J. Number Theory 2 (2006), 65–103 paper, DOI `10.1142/S1793042106000383`. The carma author PDF and arXiv:math/0502034v2 both give the cubic row used by GF-261. The World Scientific PDF was not available to this review either, so F4 is right to fill title, URL and arXiv ID while comparing the published row before promotion. GF-261’s separate Broadhurst input remains in place.

### 1.3 Bruiltet 2002 and Waldschmidt 1978

The Bruiltet publisher PDF states Theorem B′ with coefficients 10³²⁶ for (π, Γ(1/4)) and 10³³⁰ for (π, Γ(1/3)), and the corollary

*h*(*p*/*q*) ≥ 10⁷⁵ ⇒ |Γ(1/4) − *p*/*q*| > (*qe*)^(−10¹⁴³),

*h*(*p*/*q*) ≥ 10⁷⁹ ⇒ |Γ(1/3) − *p*/*q*| > (*qe*)^(−10¹⁵¹).

Section 5.4 records the final comparisons with 10¹⁴³ log(*qe*) and 10¹⁵¹ log(*qe*). The DOI `10.4064/aa104-3-3` matches Acta Arith. 104 (2002), 243–281. Degree-one specialisation of B′ is uniform; the sharper corollary is threshold-only. F4’s dossier table uses those bounds and keeps positive transition density open.

Waldschmidt 1978 is the article *Transcendence measures for exponentials and logarithms*, pages 445–465. Section 4.1 derives |*e*^π − *p*/*q*| > exp{−2⁶⁰ (log *q*)(log log *q*)} and extends the range 3 ≤ *q* < 583 by the continued fraction [23, 7, 9, 3, 1, 1, 591, …]. C₂₂ is defined immediately before printed p. 459, and Theorem 4.6 is printed on p. 459. GF-608’s input line currently gives the companion article’s title, the page range 466–478, and Theorem 4.6 on p. 458. F4’s correction of title, pages, DOI and theorem locator is required.

### 1.4 Zeilberger–Zudilin rounding

The published theorem is μ(π) ≤ 7.103205334137…, with the displayed expansion 7.10320533413700172750577342281…. Therefore μ(π) ≤ 7.1032 is an inward rounding and is not implied by the paper. The strict bound μ(π) < 7.103205334138, or the coarser 7.1033, is the outward citation. GF-522 already uses the outward 7.104. Occurrence-benchmark text already uses 7.103205334138. Bai v2 is a later unrefereed comparison and is not a substitute for the 2020 attribution.

---

## 2. Scope, overstatement, and the three-way split

F4 does not convert qualitative transcendence of π/*e* into a quantitative measure, a digit-rate theorem, or a normality claim. The implication is the elementary one: a nonzero rational polynomial vanishing at π/*e* would produce a nonzero rational polynomial vanishing at (*e*, π). Family 382 excludes that relation. Irrationality, measures, denominators and Padé audits for the literal quotient remain on the hypotheses of GF-599, GF-604 and GF-609. Older labels such as “π/e/ζ(3) extensions” in GF-50 refer to three constants; F4’s request to comma-separate those lists is a prose repair, not a new theorem.

The Lambert discussion keeps three regimes apart. The synthetic i.i.d.-block onset 5·10¹⁰, error 0.00959641 and failure bound 2.396·10⁻¹⁶⁹ are model statements. The finite diagnostic at 729,000 bits remains a finite diagnostic. The true arithmetic all-prefix onset still depends on EffPush. Ringer’s Fourier/Poisson and carry limits do not supply that effective rate.

The checker independently enclosed

- *P*₂<sup>prime</sup> = Σₚ 1/(*p* 2<sup>*p*</sup>) in [0.17408707, 0.17408708],
- BC-24 = *L*(1, χ₋₃) = π/(3√3) in [0.60459978, 0.60459979],
- BC-32 = Σ *p*(*n*) 2<sup>−*n*</sup> = 1/*E*₂ in [3.46274661, 3.46274662].

The prime subseries is outside the permanent roster. Live CC-73 scope, CC-74, BA-324 (`benchmarks = ["BC-37", "BC-38", "BC-39"]`), the roster formulae and the source page already keep the three identities apart. The remaining Wave 4 actions named by F4 are exact:

1. Use a prime superscript consistently in CC-73, whose live scope still writes *P*₂ for the reciprocal-prime subseries.
2. Link the applied Phase 82 erratum in living prose.
3. Leave the historical Phase 81 mislabels untouched: Rates lines 22 and 314–315, Results line 95, Verification line 70.
4. Correct the Phase 82 Sources note, which still describes the CC-73 and BA-324 cleanup as pending.

No roster status change is recommended or made.

---

## 3. Defects and scope corrections

**Minor revision F4-R1.** The Matomäki–Radziwiłł row cites “[Author list, item 16]”. On 21 December 2026 the live list at `https://users.utu.fi/ksmato/publications/` marks *Multiplicative functions in short intervals II* as a preprint at item **42**, and lists the multi-author *Higher uniformity of arithmetic functions in short intervals II* as a separate work at item 50. Item 16 is a 2012 cusp-form paper. The preprint-status conclusion stands; the locator should be repaired at integration.

**Non-blocking observations.**

- Offline replay of `check_sources.py` checks fixture hash syntax and pinned register rows; it does not re-fetch primary files. This review re-fetched the named artifacts independently.
- The Bugeaud and Borwein–Bradley journal PDFs remain uncompared here, as F4 already records. Status promotion still requires that comparison.
- F4’s own Hail receipt is superseded, for this review, by the independent replay in §4.

No other locator, hash, theorem statement or Wave 4 action among the assigned checks failed.

---

## 4. Hail replay receipt

Independent replay on Hail, not WSL. `~/wave3b-timing` was not touched; its mtime remained `1797719964` before and after. The pinned checkout `~/phase83-hail` was read-only for this replay: HEAD `eca1a074bcfb61366b5fab529272bad5f64ad726`, tree `074404c384b5f84be40290abbc08c6943f22f9a9`, clean before and after.

- Host: `Linux Hail 7.0.0-43-generic x86_64`
- Python: `3.14.4`
- Time: `2026-12-21T19:02:40Z`
- Scratch: `git archive HEAD notes/phase83/Sources` streamed to Hail and extracted in `/tmp/p83_F4_rev.x30hsd`, created by `mktemp -d /tmp/p83_F4_rev.XXXXXX`, removed by `trap` on exit. After the run, no `/tmp/p83_F4_rev.*` directory remained.
- Command, from the extracted package:

```sh
python3 -I -B check_sources.py --repo "$HOME/phase83-hail" > ordinary
python3 -I -B -O check_sources.py --repo "$HOME/phase83-hail" > optimized
cmp expected_output.txt ordinary
cmp expected_output.txt optimized
cmp ordinary optimized
```

| Run | Exit | stderr | stdout bytes | SHA-256 | `cmp` with `expected_output.txt` |
| --- | --- | --- | --- | --- | --- |
| `python3 -I -B` | 0 | empty | 958 | `b4ab97883a53090da4f043595d86f684ccbf8d969f752fb562900a36a18d1e8d` | identical |
| `python3 -I -B -O` | 0 | empty | 958 | `b4ab97883a53090da4f043595d86f684ccbf8d969f752fb562900a36a18d1e8d` | identical |

The two outputs were also identical to each other. All five package files were LF-only. Package SHA-256 values at replay:

| File | SHA-256 |
| --- | --- |
| `README.md` | `f50fcc573f0d9e072b6b25eeb9cac08f1c29e3e460f52301851567942ae4d40f` |
| `check_sources.py` | `9108c21da2a09676e6eafc0f01426b2902def7a2f7803a9dd9eb75646720322e` |
| `expected_output.txt` | `b4ab97883a53090da4f043595d86f684ccbf8d969f752fb562900a36a18d1e8d` |
| `inputs.json` | `30889de3fc66d630f726d3c2b7c1324004b0df21a010ab92ee2e868ffa721bc1` |

Independent primary-artifact hashes, also on Hail, matched F4: Ringer PDF `06c876ab…`, DLZ `v2.tex` `1ca6cf34…`, OpenAI gap PDF `7a4a37fa…`.

---

## 5. Return

- Reviewed SHA: `855f775c4058d20d6e806911054f09beee22ed11`
- Review commit SHA: the commit that adds this file; reported in the hand-off message
- Overall verdict: **ACCEPT WITH MINOR REVISIONS**
- Cross-model review is not independent human peer review.
