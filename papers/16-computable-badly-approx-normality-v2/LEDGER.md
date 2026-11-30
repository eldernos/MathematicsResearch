# Claim-to-source novelty ledger: Computable Badly Approximable Normal Numbers at Continued-Fraction Cap Two (v2.0, candidate)

A search cannot prove novelty. "Not located in the sources examined" means only that the sources listed here, read as described, did not contain the statement. A failed search is recorded as a failed search and never as evidence of novelty. Every written proof, finite certificate and literature comparison below has been checked only by AI models. **Cross-model review is not independent human peer review.** No human specialist has read the proofs, and **a formal MathSciNet or zbMATH database search has not been performed by a human**.

Reading labels: **[R]** primary text read in this pass or in the cited audit; **[A]** abstract or bibliographic record only; **[S]** stated by a secondary source that was read; **[M]** our own deduction; **[B]** blocked (paywall, HTTP refusal or no database subscription); **[U]** unverified.

## Scope

This ledger covers Candidate Paper XVI, version 2.0 (unreleased). It assembles:

1. the cap-two theory of Part I: `GF-94` (`notes/phase30/arithmetic-applications.md` F5, reviewed in `notes/phase30/reviews/cap-two-normality.md`), `GF-101` (`notes/phase31/cap-two-fields.md`, reviewed in `notes/phase31/reviews/relative-selection.md` and `field-tower.md`), `GF-102` (same note, D3 and D4; Lean `NormalityChecker/CapTwoJointWeyl.lean`) and `GF-126` (`notes/phase33/cap-two.md`, reviewed in `notes/phase33/reviews/classical-and-cap-two.md`), with the primary-source audit `notes/phase29/paper16-end-to-end-audit.md` §4–§6;
2. Part II, the v1.0 elementary route (`GF-46`, `GF-54`; ledger of v1.0 retained below in condensed form).

The repository's research commit is `40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5` and the parent checkout merge is `aff2b535d7d122d1c813bff94d0929f539bded94`. No Lean 4 declaration states a normality theorem of this paper; Lean checks the finite fair-capital arithmetic and the scalar-to-joint transfer. No statement changes the status of any entry of the fixed roster `BC-01`…`BC-50`.

## What was checked in this pass

| Item | Check | Result |
| --- | --- | --- |
| Baker–Banaji, Theorem 1.2 | The arXiv v2 text (arXiv:2401.01241v2) was downloaded and read: the definitions of contraction, IFS, non-triviality, stationary and self-conformal measure, real analyticity (footnote 2), and the statement of Theorem 1.2 (p. 4 of the arXiv numbering; p. 212 of the journal per the earlier audit). **[R]** | The statement used in §2.2 of the paper is verbatim in content. The theorem requires $\varphi_a:[0,1]\to[0,1]$ analytic contractions, a non-affine map, positive weights; it does not require separation. The grouped systems of Lemma 2.6 satisfy the hypotheses (contraction by $D4^{-\ell}<1$; analytic on a neighborhood of $[0,1]$; images in $(0,1)$; non-trivial by distinct fixed points). Not checked: the journal pagination. |
| Li, Theorem 1.5 | The author's preprint (`sl3r_final.pdf`, 65 pages) was downloaded and Theorem 1.5, Remark 1.6 and Theorem 1.7 read. **[R]** | The quantifier order in [arXiv:1811.06484v2](https://arxiv.org/abs/1811.06484v2), Theorem 1.5, confirms a threshold for fixed measure and Hölder exponent before choosing the phase and amplitude. Proposition 7.4 uses that order for uniformity over directions. The article's journal pagination is 1613–1686. |
| DOIs and bibliographic records | Crossref was queried for Li (10.24033/asens.2525; vol. 55, no. 6, pp. 1613–1686, 2022), Baker–Banaji (10.1007/s00208-025-03091-z; vol. 392, no. 1, pp. 209–261, 2025), Figueira–Nies (10.1007/s00224-013-9507-7; *Theory Comput. Syst.* 56 (2015), 439–464, online 2013), Weyl (10.1007/BF01475864), Kaufman (10.1112/S0025579300010147), Hochman–Shmerkin (10.1007/s00222-014-0573-5) and Basu–Pollack–Roy (10.1007/3-540-33099-2). **[A]** | All matched the entries in `references.bib`. |
| Sharp constants | `check_sharp_constants.py`: 120-digit decimal check of $c_0$, $c_\infty$, the minimum of $q\|qx\|$ over all paired prefixes of at most seven pairs with constant tails ($q\le1500$), the extremizer $[0;2,2,\bar1]$, and $1^{2k}2^{2k}$ transition products for $k\le12$. **Finite measurements**. The script also checks the convergent identity on 50 finite continued fractions using exact rationals. | All assertions hold (minimum $0.32071491318\ldots=c_0$; over first pair $11$, $0.3297884\ldots>c_\infty=0.3297883774\ldots$). |
| Finite scripts of the notes | `phase30_frontier_applications.py`, `phase31_cap_two_fields.py`, `phase33_cap_two.py`, `phase25_nonlinear_approx.py`, `phase26_constructive_spectra.py` rerun on Hail from a clean extraction of `HEAD`. **Finite certificate** | All exit 0 (see `VERIFICATION.md`). |
| Proof reconstruction | The proofs of §2–§8 were rewritten from the notes and re-derived step by step by the drafting model: the trace identity, the three tail cases of Proposition 6.3, the fair-selection constants, the sublevel lemma, the maximal inequality constants, the dyadic decomposition and the Erdős–Turán–Koksma step. **[M]** | No error found in the arithmetic of the constants. The fair selection lemma was restated for the binary fair code space (the notes treat general trees); the proof was redone for that case. Cross-model review only. |
| Searches | Two general web searches (computable normal numbers with bounded partial quotients; Queffélec's remark with Baker–Banaji) returned only AI-generated summaries without citations to a relevant construction. **[B]** for any conclusion. | Recorded as inconclusive. They do not support a priority claim. |

## Bibliography verification

| Key | Status |
| --- | --- |
| `KN` | L. Kuipers and H. Niederreiter, *Uniform Distribution of Sequences* (Wiley, 1974). Weyl's criterion (Ch. 1, Thm 6.2 and 8.1) and the Erdős–Turán–Koksma inequality (Ch. 2, Thm 2.5, p. 112, per the review `notes/phase31/reviews/relative-selection.md`). **[S]** The multidimensional theorem number was not independently re-checked here. |
| `Kaufman1980` | *Mathematika* 27 (1980), 262–267. DOI record matched. Full text not read; statements taken from Queffélec 2006 Thm 4.3, Hochman–Shmerkin §1.3.3 and Jordan–Sahlsten, which agree. **[A/S]**, **[B]** for the article. |
| `QueffelecRamare2003` | *Enseign. Math.* 49 (2003), 335–356. Landing page only; the PDF was refused (HTTP 403) in the Phase 29 audit. The statement is taken from Queffélec 2006 Thm 4.4, Hochman–Shmerkin and Jordan–Sahlsten. **[A/S]**, **[B]** for the article. |
| `Montgomery1994` | CBMS 84, Appendix Problem 45, p. 204. Via Queffélec 2006 and Hochman–Shmerkin §1.3.3. **[S]**, **[B]** for the printed book. |
| `Queffelec2006` | arXiv:math/0608249, pp. 232–233 and Theorems 4.3, 4.4 read in the Phase 29 audit. **[R]** |
| `DEL1963` | Bibliographic record only, as in v1.0. Davenport–Erdős–LeVeque is cited for Baker's observation. `Jarnik1928`, cited in v1.0, is no longer cited and was removed from the bibliography. **[A]** |
| `JordanSahlsten2016` | Author manuscript read in the Phase 29 audit: Theorem 1.3, Corollary 1.4. **[R]** |
| `HochmanShmerkin2015` | arXiv:1302.5792 statements Theorems 1.4, 1.5, 1.7, 1.12 and §1.3.3 read in the Phase 29 audit; journal pagination not compared. **[R]** |
| `SahlstenStevens2024` | Preprint PDF read in the Phase 29 audit (Theorem 1.1). **[R]** |
| `BakerBanaji2025` | arXiv v2 read here and in the Phase 29 audit; journal metadata by Crossref. **[R]** |
| `ARHW2026` | arXiv:2306.01275 Theorem 1.1 read in the Phase 29 audit; journal version not compared. **[R]/[A]** |
| `Li2022` | Author preprint read here; journal metadata by Crossref. **[R]/[A]** |
| `Hensley1992`, `JenkinsonPollicott2018` | $\dim_H F_2\approx0.5312805$; records only. **[A]** |
| `Sierpinski1917`, `BecherFigueira2002`, `BecherFigueiraPicchi2007`, `BecherHeiberSlaman2013`, `BecherHeiberSlaman2015`, `Levin1999`, `AlvarezBecher2017`, `ABSS2017`, `LutzMayordomo2021` | Records only, as in v1.0. `BecherHeiberSlaman2013` and `LutzMayordomo2021` were read in the Phase 29 audit. **[A]/[R]** |
| `FigueiraNies2015` | Author PDF read in the Phase 29 audit: polynomial-time randomness is base invariant; $n^4$-randomness implies absolute normality. No continued-fraction content. Crossref confirms the record. **[R]** |
| `Scheerer2017`, `BecherYuhjtman2019` | Read in the Phase 29 audit: continued-fraction normal, hence unbounded partial quotients (Scheerer: $a_i\le A2^i-2$). **[R]** |
| `BecherBugeaudSlaman2016` | Portion returned by the DOI page read in the Phase 29 audit (Theorem 1). DOI not queried here. **[R]/[U]** for the DOI |
| `Weil1948`, `Estermann1961`, `Kloosterman1926`, `Salie1931`, `Gallagher1970` | Records only, as in v1.0; used in Part II. Weil and Estermann not opened. **[A]** |
| `BasuPollackRoy2006` | Effective quantifier elimination and Sturm counts (Chapters 2, 10, 14). The theorem numbers 2.77, 2.80 and §14.3 cited in the review were not re-opened. **[A/S]** |
| `Cassels1957` | Convergent error formula and Legendre's criterion, Ch. I. Classical. **[S]** |
| `LeanCapTwo` | Repository files at the pinned commit; declarations listed in `VERIFICATION.md`. |
| `Bugeaud2012` | Background only. **[A]** |

---

### Theorem A: Relative effective selection at cap two (§3; GF-94, GF-101)

- **Statement and hypotheses:** For a computably presented real closed field $K\subset\R$ with real embedding, one algorithm computes $x$ with partial quotients in aligned pairs $11$, $22$, transcendental over $K$, such that every real $y\notin K$ algebraic over $K(x)$ is normal in every base, and presents $\rc{K(x)}$. For $K=\Ralg$: $x$ and all its algebraic-function values that are transcendental are absolutely normal.
- **Evidence:** **Paper proof** with Baker–Banaji Theorem 1.2 as **External input**; the finite fair-capital arithmetic of Lemma 3.5 is Lean-checked (`split_fair`, `split_ge_of_approx`, `pool_fair`, `pool_truncation`, `selectChild_capital_le`, `selectPrefix_capital_le`). Finite controls: `phase30_frontier_applications.py` F5, `phase31_cap_two_fields.py`.
- **Earliest relevant literature:** Kaufman 1980 (M ≥ 3), Queffélec–Ramaré 2003 (M = 2): existence of normal numbers in $F_M$. Hochman–Shmerkin 2015: pointwise normality for quasi-product measures and $C^1$ images, non-computable. Baker–Banaji 2025 Theorem 1.2 and Algom–Rodriguez Hertz–Wang: polynomial Fourier decay for analytic images (non-effective). Sierpiński 1917 to Lutz–Mayordomo 2021: computable normal numbers, unbounded partial quotients.
- **Closest published results:** Queffélec–Ramaré 2003 give existence of normal numbers with partial quotients in $\{1,2\}$ **[S]**; Baker–Banaji give the decay of $g_*\mu$ for the paired measure for each analytic $g$ with no constants, and state in §2.4 that $\nu$-almost every point is normal in every base for every self-conformal measure of an analytic system with a non-affine map (metric, non-computable) **[R]**; Baker and Banaji also state that for a given system one could in principle make $\eta$ explicit but give no general formula and do not pursue it (p. 8 of the arXiv numbering) **[R]**. Hochman–Shmerkin imply that for every nonconstant polynomial $P$ almost every $x$ in the paired measure has $P(x)$ absolutely normal (restricting $P$ away from its critical points), non-constructively **[S/R]**. Scheerer, Becher–Yuhjtman and Becher–Madritsch give computable absolutely normal numbers that are continued-fraction normal, hence unbounded **[R]**.
- **Closest unpublished or public-repository results:** none located for the selection by betting. The cap-two cylinder measure and chart system were developed in the repository (GF-94, 2026-11-29).
- **Relation:** *Different method / apparently new in the sources examined.* The existence of normal numbers in $F_2$ is classical and is not claimed. The new content is the computable selection, uniform over charts and bases, that avoids deciding Fourier constants (Lemma 3.5), together with the algebraic-function closure (Lemma 3.3).
- **Search record:** formulations "computable/explicit normal number bounded partial quotients", "normal number in BAD", "effective Fourier decay stationary measure continued fractions"; arXiv and web only (and Phase 29 reading list); MathSciNet and zbMATH **[B]**. Reference trails: citations of Queffélec 2006 §4 and of Baker–Banaji.
- **Dependencies and outstanding review:** (1) Application of Theorem 1.2 to the grouped systems $\{HT_uH^{-1}\}$ including decreasing charts and charts with vanishing second derivative (Lemma 2.6); (2) the order of limits in Lemma 3.5; (3) the equivalence "the sentence holds over $\R$ iff over $K$" for chart acceptance; (4) coverage Lemma 3.3 (resultant argument).

### Theorem B: Computable real closed field tower and joint uniformity (§4–§5; GF-101 D2, GF-102)

- **Statement and hypotheses:** $K_0=\Ralg$, $K_i=\rc{K_{i-1}(x_i)}$ with uniformly computable cap-two generators beginning with pair $11$; $K_\infty$ is a computably presented real closed field of infinite transcendence degree, membership in $\Ralg$ decidable, every transcendental element absolutely normal; tuples independent mod $\Ralg$ are jointly uniform in every base; distinct nonconstant monomials qualify.
- **Evidence:** **Paper proof** with Baker–Banaji as **External input** (tower, normality). Joint transfer and monomials: **Lean-supported paper proof** (`rectangle_of_scalar_normal`, `jointUniform_of_independentModAlgebraic`, `independentModAlgebraic_monomials`, `jointUniform_monomials`, `jointUniform_powers`, at `40fb4ef`).
- **Earliest relevant literature:** computable ordered fields and real closures are classical (Rabin 1960; Madison; effective real algebraic geometry, Basu–Pollack–Roy). Weyl's criterion (multidimensional) for the joint transfer. No source located for a computable field of bounded-type reals all of whose transcendental elements are normal.
- **Closest published results:** Phase 29 audit §5 records that nothing in the sources read produces, inside a fixed $F_M$, a computable transcendental whose algebraic functions are all normal, or a computable real closed field of such numbers **[R/M]**.
- **Closest unpublished or public-repository results:** GF-70 (caps 11 and 7, a countable-transcendence product at those caps with no external input at 11); not reproduced here.
- **Relation:** *Apparently new in the sources examined*; the algebra of §4 is routine computable algebra, which we do not present as new.
- **Search record:** as for Theorem A; "computable real closed field normal numbers" searched in the Phase 29 audit.
- **Dependencies and outstanding review:** the effective presentation of $\rc{K(x)}$ (Lemmas 4.1, 4.2, Proposition 4.3) and the direct limit; the elementary-substructure step.

### Theorem C: Sharp paired-shift constants (§6; GF-102 D4)

- **Statement and hypotheses:** every $x\in\Lambda$ has $q\|qx\|\ge2/(4+\sqrt5)$ with equality at $q=2$ for $[0;2,2,\bar1]$; with first pair $11$, $q\|qx\|>2/(1+\sqrt5+2\sqrt2)$ for all $q$; the generators attain this as liminf; the constant is sharp on the cylinder.
- **Evidence:** **Paper proof** with finite certificates in `phase31_cap_two_fields.py` and decimal measurements plus exact rational identity checks in `check_sharp_constants.py`. Classical convergent facts (Cassels Ch. I; Legendre's criterion).
- **Earliest relevant literature:** Markov–Lagrange theory (Cusick–Flahive). Perron's formula for the product $q_n|q_nx-p_n|$.
- **Closest published results:** the paired shift is not a classical Markov or Lagrange subshift; the formulas for the two constants follow from the standard convergent identity. We did not locate these constants in the literature **[B]**; because the argument is elementary, a prior appearance is plausible.
- **Relation:** *Elementary computation; novelty not claimed beyond bookkeeping for this shift.* Phase 29 audit §2.1 records the analogous (different) bounds for the full shifts $F_M$ at $M=4,7,11$.
- **Dependencies and outstanding review:** the case analysis of Proposition 6.3 and the reduction to all denominators (Lemma 6.4).

### Theorem D: Quantitative joint discrepancy (§7; GF-126)

- **Statement and hypotheses:** the tower can be chosen so that eligible tuples have $D_N=o(N^{-1/2}(\log2N)^{d+3/2+\epsilon})$ in every base.
- **Evidence:** **Paper proof** with Baker–Banaji (tower) and Li Theorem 1.5 (direction-uniform decay) as **External input**; Erdős–Turán–Koksma (KN Ch. 2). Finite controls: `phase33_cap_two.py`, `phase31_cap_two_fields.py`.
- **Earliest relevant literature:** Erdős–Turán–Koksma inequality; the use of Fourier decay of a measure to bound discrepancy of $\{b^nx\}$ for $\mu$-typical $x$ is classical; rates for computable normal numbers (Levin, Alvarez–Becher, Aistleitner–Becher–Scheerer–Slaman) are in the unbounded setting.
- **Closest published results:** no rate for a bounded-type normal number was located. Hochman–Shmerkin is qualitative.
- **Relation:** *Apparently new in the sources examined*, with the caveats that the rate is pointwise, nonconstructive in the onset, and rests on two external theorems whose constants are not explicit.
- **Dependencies and outstanding review:** Li's uniformity in the phase and amplitude (Remark 2.4); the sublevel Lemma 7.3; the linear-form arguments (Lemmas 7.6 and 7.7) and the propagation of the finiteness over constant directions (Proposition 7.10).

### Theorem E: Precise limitations (§8)

- **Evidence:** **Paper proof.** Items (i)–(iii) are rigorous and elementary; (iv) is the translation observation.
- **Literature:** none claimed; Remark 8.4 delimits what is not claimed.

### Theorems F, G, H (Part II; v1.0 Theorems A, B, C; GF-46, GF-54)

- **Evidence:** as in v1.0: **Paper proof** (cap 100; zero external inputs, zero computer certificates), **Paper proof + Finite certificate** (cap 14, and block-4 variants), **Paper proof + Finite certificate + External input** (Weil 1948, Estermann 1961; cap 8), barriers **Paper proof + Finite certificate**. Scripts `phase25_nonlinear_approx.py` (pinned in v1.0 at `c06c97dd7d942bdf46d727aa58309869af88d5e7`) and `phase26_constructive_spectra.py` (`28a97851d8ed12a8874080a2bf0caca010f75a06`), rerun here.
- **Closest results:** see v1.0 ledger (retained in `papers/16-computable-badly-approx-normality/LEDGER.md`): Kaufman, Queffélec–Ramaré, Jordan–Sahlsten, Hochman–Shmerkin for existence; Becher et al. for computability.
- **Relation:** *Different method; provisional.* The explicit rational Fourier-decay constants for polynomial images and the exact barriers were not located in the sources examined. The cap $M=13$ gap of v1.0 has since been closed in the repository (`GF-63`), not reproduced here.

## Outstanding checks before release

1. **Independent human specialist review and a formal MathSciNet/zbMATH search** (2006–2026; Becher, Slaman, Bugeaud, Scheerer, Madritsch, Yuhjtman, Levin, Kristensen, Figueira, Nies, Lutz, Mayordomo, Hochman, Shmerkin, Sahlsten, Stevens, Baker, Banaji, Algom, Rodriguez Hertz, Wang, Li, Queffélec, Ramaré).
2. **Primary-text inspection** of Kaufman 1980, Queffélec–Ramaré 2003 (the dimension hypotheses and whether any constant is effective), Montgomery 1994 p. 204, and Weil 1948 and Estermann 1961 (Part II).
3. **A human reading of the new proofs**, in particular §3.3 (fair selection) and §7.
4. **Owner decisions:** whether to fold the Phase 27–28 results (GF-63, GF-61, GF-70) into this manuscript; the release value of `lean_commit`; `paper.pdf`, `submission/`, `papers/manifest.toml` and registry entries.
