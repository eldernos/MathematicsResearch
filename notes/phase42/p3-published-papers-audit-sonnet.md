# Phase 42 W1-P3, Part 2: update audit of the four externally published papers

Author role: implementation sub-agent `W1-P3-Manuscript-CandA-PubAudit-Sonnet` (Claude Sonnet 5.5). Date: 2 December 2026. Baseline: Phase 41 research commit `b4c8865f9730b58d84492848d8964e804d87f74b`, receipt `343979cae3cd25d5fc50e4895a34ef37505b59a2`.

**Scope and rules.** This is a read-only audit. No archived manuscript directory, `papers/manifest.toml`, release tag or `main` was changed, and nothing was submitted, posted or sent to anyone. Recommendations are for the owner. **Cross-model review is not independent human peer review**; every "current strongest" statement below carries the evidence label of its registry entry, and none of them has been refereed by a human specialist. I did not re-prove any theorem. I read the archived metadata and abstracts, the registry entries, the principal-results scope text, and grepped the archived sources for citations; where a claim below rests on a grep or on a registry entry rather than on a reading of the proof, it says so.

## 1. Which papers are the first four

The first four externally published papers come from `papers/alphaxiv-records.toml`, not from the archive count. All four were published by the owner through the alphaXiv web form on 26 November 2026 and belong to release `manuscripts-v2.0.0` (tag `manuscripts-v2.0.0`, commit `83b19741a2caae1f1c0fdbcd48646524ba99b788`). The Lean links in each archive point at `e4809cf561573aef588e6ffc491a35cdb79fd9ec` (research-checkpoint-18). The PDF digests below were recomputed in this worktree and match `papers/RELEASES.md`.

| Paper | Record id | Archived revision (directory) | alphaXiv record (as recorded) | PDF SHA-256 |
|---|---|---|---|---|
| VI | `VI` | v1.0, `papers/06-multiplicative-lambert/` | `2611.disjunctive-nonnormal-multiplicative-lambert-series` | `69f91163…15d7b5` |
| I | `I` | **v2.0**, `papers/01-stoneham-polynomials-v2/` | `2611.polynomial-images-of-stoneham-numbers` | `51a6769c…24f2d` |
| VII | `VII` | v1.0, `papers/07-synthetic-expansions/` | `2611.synthetic-arithmetic-expansions-prescribed-discrepancy` | `703fb39a…b5b` |
| X | `X` | v1.0, `papers/10-discrepancy-arithmetic/` | `2611.arithmetic-of-extreme-discrepancy` | `79c045a4…b4f74` |

Paper I is recorded at **v2.0**. The superseded v1.1 archive (`papers/01-stoneham-polynomials/`, release `manuscripts-v1.1.0`) has no alphaXiv record. Papers II to V, VIII, IX and III are archived but have no alphaXiv record and are not covered here.

## 2. Paper VI, Disjunctive but Nonnormal Multiplicative Lambert Series (v1.0)

**1. Original principal theorem and revision.** Registry `CC-48`, `CC-46`, `SY-24`; Lean-supported paper proof. For a nonnegative multiplicative `c` with `c(p^e) ≤ e+1`, `c(p) = 2` on a prime set of reciprocal-sum density `δ ∈ (0,1)` containing a reduced residue class and `c(p) = 0` elsewhere off a fixed modulus, put `L = Σ c(n) 2^{-n}`. For every `a > 7/12`, each fixed binary word containing a one occurs `≍ H/(log N)^{1-δ}` times in `[N,N+H)` uniformly for `N^a ≤ H ≤ N`; the all-zero word occurs `H − Θ(H/(log N)^{1-δ})` times; so `L` is disjunctive with one-frequency zero and `1 − D_N(L) ≍ (log log N)/(log N)^{1-δ}`. Odd characters give transcendental `L` (Hamieh–Murty, extended to imprimitive characters). The body also extends the lower bounds to `a > 0.53` (Paper proof, Kumchev 2002 as external input); the abstract states only `a > 7/12`.

**2. Current strongest related repository theorems.**
- `GF-05` (lean+paper): `1 − D_N(L_{χ₄};2) ∼ [K/(2 log 2)] (log log N)/√(log N)`, with `K` the Landau–Ramanujan constant, equal to the sharp worst translation change. Written proof with external inputs; relative error `O(log log log N / log log N)`.
- `GF-12`: exact radix-dependent leading constants for all real nonprincipal `χ` and for the sub-threshold multiplicative class, with a sharp radix-`2^k` discontinuity. Lean checks only finite radix-gap, Markov-tail and first-moment steps; the width law is a written proof.
- `GF-48`, `GF-56`: window discrepancy gap for `a > 0.53` and `a > 7/12`; unconditional moving-window word counts for every `7/12 < a ≤ 1`; almost-all-window versions for `1/6 < a ≤ 1`; a conditional extension to `a > 1/2` under Dirichlet GRH (strictly **Conditional**). Written proofs with published external inputs.
- `GF-22`, `GF-07`, `GF-06`: disjunctivity in every radix for odd-order characters (cubic character mod 7), residue-class transfers, and binary quadratic-form theta values in the translation kernel `K_b`.

**3. Corrections or clarified scopes.** No erratum affecting a Paper VI statement is recorded in the registry or notes that I searched. Clarifications: (a) Paper VI proves the order `≍` in base 2 only; exact constants and radix dependence are in `GF-05` and `GF-12`, and the former warns that finite numerical ratios (about 1.48 at `N = 2^18`) are not evidence for the constant. (b) The `a > 0.53` and `a > 7/12` ranges are lower-bound and window-gap statements, not a claim about all `a > 1/2`; the `1/2` extension is conditional. (c) `GF-48` records that additivity of the map `Φ` cannot be dropped in `GF-22`, a limit on generalizing the Paper VI mechanism to non-additive indicators; it does not touch the Paper VI hypotheses.

**4. New Lean 4 formalization.** The archive's finite transfer (`Phase17DiscrepancyBounds.one_sub_discrepancy_le_one_bits`, `one_sub_discrepancy_ge_of_separated_mass`, `SharpTranslation.sharp_translation_isGreatest`) is unchanged. Added since: the sparse linear-mass transfer, composite-radix factorization and two-sided circle-separation lemma (`GF-01`, kernel-verified); `RadixWidthLaw.lean` finite steps (`GF-12`); mod-8 character identities (`GF-07`). The analytic window counts, the exact constants and the transcendence step remain written proofs.

**5. New historical-priority information.** The archive already cites Bailey–Borwein–Crandall–Pomerance (2004, Thm 9.4), Mira Cult, Captain Sude and Campbell (grep: Cult 8, Sude 14, Campbell 5 occurrences in `paper.tex` and `references.bib`). New in later phases: Thorner–Zaman 2024, Huxley, Jutila and Khale 2024 as external inputs for unconditional all-window ranges (`GF-56`); Kumchev 2002 is already in the archive. The Phase 40 literature audit records Campbell as unrefereed and AI-assisted and finds no prior art for the signed series (not a Paper VI matter). A human priority search is still outstanding.

**6. Recommendation.** **No claim correction or withdrawal.** The principal theorem stands as archived. **New paper preferable** to a revision: the exact leading constants (`GF-05`, `GF-12`), the all-window and almost-all-window theorems (`GF-48`, `GF-56`) and the odd-order character class (`GF-22`) form a coherent sequel that would be too large to fold into v1.0. A v1.1 limited to pointers to the sequel is optional. Either route needs a human specialist's read of the sieve steps first.

## 3. Paper I, Polynomial Images of Stoneham Numbers (v2.0)

**1. Original principal theorem and revision.** Registry `ST-01`, `ST-02`, `ST-03`, `ST-04`, `ST-05`, `ST-11`, `ST-12`, `ST-13`, `ST-17`, `ST-18`, `ST-19`, `ST-20`, `ST-23`, `ST-24`, `ST-28`, `ST-30`, `ST-31`, `ST-33`. For coprime `b ≥ 2`, `c ≥ 2` and `α(b,c) = Σ c^{-j} b^{-c^j}`: for `c > 2` every nonconstant rational polynomial in `α(b,c)` is normal in base `b` and distinct powers are jointly normal. This is Mira Cult's S08 Theorem 1.1 and Corollaries 1.2 to 1.3 in the case `q = c`; the contribution is the complete **Kernel-verified** Lean proof (`ST-11`, `PeriodicPolynomialNormal.coprime_polynomial_statement_checked`, L166 in the principal-results record) and the explicit exponent `δ_d = 1/(2(2^{d+1} − 2))`. At `c = 2` and odd `b ≥ 3`: the prefix denominators and normality of `α(b,2)²`, a denominator criterion for quadratics, and a written transfer from exact finite certificates for degrees 3 to 120, 128, and degree `e p^r` for sixteen pairs `(e,p)`. Normality of `α(b,2)² − 2α(b,2)` for odd `b ≥ 3` is open.

**2. Current strongest related repository theorems.**
- `ST-33` (lean+paper), already in the archive's list: least orbit order `G(d) = Σ⌊log₂ k⌋`, 2-adic valuation of the leading mass, `p`-adic cyclic descent, degree 128 and sixteen families.
- `GF-241` (Lean-supported paper proof, **Finite certificate**): degree 129 at parameter two. The registry itself says only degree 129 is new beyond `ST-31`.
- `GF-260` (**Paper proof** with **External input**, Tao–Teräväinen, Algebra Number Theory 13 (2019), Cor. 1.8; not kernel-checked): three further infinite families, degrees `3·2731^r`, `4·43691^r`, `4·262657^r`; a third-order residue obstruction excludes the remaining shapes from this method; the all-degree classification (including `2^r`, `r ≥ 8`) is **Open**.
- Mixed products of different generators (`ST-32`, `ST-35`, Paper VIII; `GF-241` gives `D⁺(α(2,3)α(2,5);2) ≤ 4/11 + 2.85·10⁻³⁰`): ordinary normality open.

**3. Corrections or clarified scopes.** No erratum found for Paper I. Clarifications: (a) `docs/principal-results.md` states that Paper I's contribution is the kernel-checked proof of a case contained in S08 and that no priority is claimed; (b) the parameter-two degree list is a certificate-based result, not a theorem for all degrees; the corrected count is that `GF-241` adds a single degree (129) beyond the archive's range; (c) `GF-260` must not be quoted as a kernel-verified extension.

**4. New Lean 4 formalization.** `ST-33`: `jointUniform_of_echelon_degrees`, `jointUniform_of_established_degrees` and the 57-vector closed-orbit certificate `descent31_all_words_nonzero` for `(3,31)` (already in the archive's evidence). Since the archive: none beyond what `GF-241` reuses from the Phase 16 to 17 transfers; the `GF-260` families are not formalized.

**5. New historical-priority information.** Manai, arXiv:2508.09319 (August 2025), constructs an explicit number `ξ` such that `p(ξ)` is normal for every nonconstant `p ∈ ℤ[X]`; the Phase 37 audit flags it as overlapping the "polynomial images are normal in every base" half of `GF-94` (a different result from Paper I) and calls it the highest priority risk of that candidate set. **None of the four archived papers cites Manai** (grep of `paper.tex` and `references.bib`). Manai's number is not a Stoneham number, so the overlap concerns the headline phrase rather than the theorem, but a revision should cite it. Mira Cult's S08 is already credited. A human priority search is outstanding.

**6. Recommendation.** **No claim correction or withdrawal.** **Revision warranted, minor** (a v2.1 or v3.0 in a new directory): add Manai to the priority paragraph, add degree 129 as a labelled finite certificate, and state `GF-260` only as an AI-reviewed Paper proof with an external input, or leave it for the paper on products and parameter two. A new paper is not warranted unless the all-degree parameter-two classification is completed.

## 4. Paper VII, Synthetic Arithmetic Expansions and Prescribed Discrepancy (v1.0)

**1. Original principal theorem and revision.** Registry `SY-01`, `SY-02`, `SY-03`, `SY-06`, `SY-07`, `SY-11`, `SY-13`, `SY-16`, `SY-19`, `OP-08`, `OP-09`, `OP-14`. For `b ≥ 2`, a prime `p ∤ b`, `t = ord_p(b)`, `d ≥ 2`, insert `p^{-s v_p(k)}` at position `t k^d`: for `s = 0` the extreme discrepancy tends to 1; for every `s ≥ 1` the number is normal (**Kernel-verified** switch and shifted-prefix denominators, `RetirementDenominator.discrepancy_switch` L436). Explicit rates for odd `p`, `d ≥ s+2` (Paper proof; `D_N ≤ 200 N^{-1/3}` for `ξ = Σ 3^{-v_3(k)} 2^{-2k³}`); prescribed limiting discrepancy in `[0,1]` with error `O(N^{-1/3})` and prescribed limit sets of invariant measures (Paper proof); all rational polynomials of total degree at most two in distinct orders are normal for `d ≥ 3` (`OP-14`, Paper proof, no rate); a normal Liouville series using every odd prime with `D_N = O(1/log N)`.

**2. Current strongest related repository theorems.**
- `GF-14`, `GF-25` (Paper proof, cross-provider reviewed): every rational polynomial of total degree `r ≤ d − 1` in the numbers `C(b,p,s,d)` is normal; effective rate `D_N ≪ (log log N)^{-d/(d−1)}` for `d ≥ r+1`, including `D_N(C(2,3,1,3)²;2) ≪ (log log N)^{-3/2}`; several distinct orders. Uniform multiscale isolation is false in general (explicit counterexample at `p=3`, `d=4`, `r=3`), and only averaged isolation holds.
- `GF-33`: boundary `d = r`: `C_s(2)²` irrational for `s < (390/449) ord_p(b) log b`; the cubic obstruction at `d = r`. `GF-24` for the retirement filtration.
- `GF-10`, `GF-15`, `GF-25`: universal all-prime polynomial normality, denser schedules, non-Liouville all-prime normal numbers with exact finite irrationality exponents.

**3. Corrections or clarified scopes.** (a) The archived statement for degree at most two, no rate, `d ≥ 3` is true as archived but **superseded in strength** by `GF-14` and `GF-25`; the principal-results text "the analogous statement for higher powers is open" is out of date for total degree `r ≤ d − 1`. `ξ³` and `C(b,p,s,2)²` (the boundary `d = r`) remain open. (b) The Phase 21 erratum recorded in `notes/phase23/nonlinear-multivariate-and-denser-mu.md` (the freezing display in the original Theorem M omitted `J ≥ L`) does **not** affect the archive: I read the archived Freezing Lemma (`lem:freeze`, `paper.tex` L921), which hypothesizes `J(n) ≥ L + L/d` and therefore includes `J ≥ L`. (c) The archive's remark "no rate outside `d ≥ s+2`" is superseded: a power saving with a very small exponent holds for every `s ≥ 1`, `d ≥ 2` (the draft's Remark 4.8, from `GF-14` item for `r = 1`).

**4. New Lean 4 formalization.** `PowerSumPeeling.lean` (`GF-14`): `card_pow_diff_eq_le_divisors`, `phiPoly_natDegree`, `phiPoly_leadingCoeff`, `phiPoly_ne_zero`, `dominant_loss_unique_top_coord`, `truncMass_sub`, `truncMass_jump_of_isolated`; `ProtectedPole` (commit `347ec3f`, per the draft's CHANGES.md); `Phase23Cores.rat_det_folding_step` and `ratBadness_folding_step` (`GF-33`); the finite valuation steps of `GF-10`. These are finite algebraic and combinatorial cores; the analytic estimates are written proofs.

**5. New historical-priority information.** The archive cites Mira Cult (5 occurrences), Captain Sude (4), Colebrook and Sigmund; it does not cite Manai. The draft v2's CHANGES.md records that it adds comparisons with Manai (arXiv:2508.09319), Titchmarsh, Hooley, Landau, Bambah–Chowla, Selberg–Delange, Wooley, and Deshouillers–Hennecart–Landreau, and states that no priority is claimed for normal numbers with a prescribed irrationality exponent as such.

**6. Recommendation.** **No claim correction or withdrawal; revision warranted, and already drafted.** The repository contains an unreleased candidate directory `papers/07-synthetic-expansions-v2/` (`CHANGES.md`, `LEDGER.md`, `VERIFICATION.md`, `paper.tex`, `references.bib`; no `metadata.toml`, no PDF, no manifest entry). Its own CHANGES.md says that the 27 November draft has not been typeset, that the new material rests on source arguments with one cross-provider review each, and that the assembled manuscript has not been reviewed as a whole. The Phase 29 matrix classified it "Hold for Wave 2 / later". I recommend that the owner treat it as the v2.0 to publish **after** typesetting and an independent human read of Sections 7.5 to 7.9, with the all-prime material kept in the companion candidate `papers/12-all-prime-normality-exponents/`. I did not modify that directory.

## 5. Paper X, The Arithmetic of Extreme Discrepancy: Translation, Addition Spectra and Rational Operations (v1.0)

**1. Original principal theorem and revision.** Registry `SY-04`, `SY-12`, `OP-01`, `OP-02`, `OP-03`, `OP-05`, `OP-06`, `OP-07`, `OP-12`. For every real `z`, radix `b ≥ 2` and `N ≥ 1`: `sup_x |D_N(x+z) − D_N(x)| = 1 − D_N(z)`, attained at `x = 0` (**Kernel-verified**, `SharpTranslation.sharp_translation` L343). The limits of `D_N(x), D_N(y), D_N(x+y)` are exactly the triples with `max(0, α+β−1) ≤ γ ≤ 1 − |α−β|` (**Kernel-verified**, `AdditionSpectrum.exact_addition_spectrum` L1486), realized by positive rational expansions on a cubic schedule with error `O(N^{-1/3})` (Paper proof, `OP-02`); `1 − D_N(x−y)` is a pseudometric (Kernel-verified, `OP-05`); the rational scalars preserving its kernel are exactly `ℤ[1/b]` and on the boundary the attainable limits form `[1/m₀, 1]` (Paper proof, `OP-06`, `OP-07`).

**2. Current strongest related repository theorems.** The theorems of the archive stand as the foundation; later results build on them rather than strengthen them.
- `GF-198` (Lean 4 for six abstract statements; the instantiation is a written proof): the information pseudometric `d_b` with kernel `D_b` (Rauzy-deterministic numbers) satisfies `K_b ⊊ D_b`, and there is no converse modulus; irrational scaling is not well defined on `ℝ/D_b`.
- `GF-200` (eight finite budget theorems kernel-verified): moving-cutoff and fixed-cutoff normality criteria from the translation deficit `τ_N = 1 − D_N`, with a sharpness counterexample.
- `GF-08`: `K_b` is not closed under squaring; a radix-primary rational `A/b^j` has reciprocal in `K_b` iff its `b`-coprime part divides `b − 1`. `GF-218` and `GF-163`: related spaces and rational-grid remainders.
- Applications of the identity: `GF-05` and `GF-48` (the exact worst translation change of Lambert series, also for windows).

**3. Corrections or clarified scopes.** No erratum found. Clarifications recorded in `docs/principal-results.md`: `D_N` is the extreme discrepancy over half-open intervals, unanchored; the addition inequalities hold at every positive finite prefix; complementation and rotation permit atoms at zero. Do not conflate the pseudometric `1 − D_N(x−y)` of Paper X (kernel `K_b`) with `d_b` of `GF-198` (kernel `D_b`).

**4. New Lean 4 formalization.** The archive's declarations are unchanged. Since then: `RepresentationSynthesis.lean` holds the six `GF-198` and eight `GF-200` finite statements; the finite sparse transfer and circle-separation lemma of `GF-01`.

**5. New historical-priority information.** The archive cites Bergelson–Downarowicz (5 occurrences), Ky Fan (5) and Sigmund (4) and does not cite Mira Cult, Sude, Campbell or Manai, none of which bears on the translation identity. I found no later note that records an earlier statement of the sharp translation identity or the addition spectrum. That is a statement about what I searched (the registry, principal-results, the Phase 37 to 41 literature dossiers by grep), not evidence of novelty.

**6. Recommendation.** **No revision needed for correctness; no withdrawal.** **New paper preferable** for the follow-up material (`GF-198`, `GF-200`, `GF-218`, `GF-08`): an "information and discrepancy pseudometrics" paper would cite Paper X rather than amend it. An optional v1.1 would only add pointers to `GF-05` and `GF-48` as applications.

## 6. Summary

| Paper | Archived principal theorem still correct as stated? | Strongest later result | Recommendation |
|---|---|---|---|
| VI v1.0 | Yes (no erratum found) | `GF-05`, `GF-12` exact constants; `GF-48`, `GF-56` windows | New paper preferable; optional pointer-only v1.1 |
| I v2.0 | Yes | `GF-241` degree 129; `GF-260` three families (Paper proof, external input) | Minor revision warranted (cite Manai; add degree 129 as certificate) |
| VII v1.0 | Yes (Phase 21 erratum does not apply) | `GF-14`, `GF-25`, `GF-33`: degree `r ≤ d−1` with rates | Revision warranted; v2.0 already drafted, not typeset, needs human read |
| X v1.0 | Yes | `GF-198`, `GF-200`, `GF-08`: `K_b` versus `D_b` and budgets | New paper preferable for follow-ups; no revision needed |

No claim correction or withdrawal is recommended for any of the four. I did not locate any claim in these four archives that the repository now contradicts. This is a consistency audit against the repository's own records and a grep of the archives, not a referee report and not an independent proof check.

## 7. What was not done

No published archive, manifest entry, tag or release was modified. Nothing was submitted to alphaXiv, arXiv or a journal, and no mathematician was contacted. The alphaXiv pages themselves were not visited (the audit rests on `alphaxiv-records.toml`, which records slugs). No literature search beyond the repository's recorded dossiers was run, so "new priority information" means information recorded there.
