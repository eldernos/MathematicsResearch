# Verification map: Computable Badly Approximable Normal Numbers at Continued-Fraction Cap Two (v2.0, candidate draft)

This file maps every numbered statement of Candidate Paper XVI, version 2.0, to its evidence label: **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, **External input**, **Open** (labels of `papers/WAVE2-CONTRACT.md`). **No result in this manuscript is kernel-verified as a whole.** Lean checks only the finite fair-capital arithmetic used in the selection lemma and the transfer from scalar normality to joint box frequencies. The floating-point eigenvalue estimates of the Part II table are **finite measurements only** and are never used as proof certificates.

**Cross-model review is not independent human peer review.** The written proofs, the exact scripts, the primary-source reading and the literature comparisons were produced and checked only by AI models, across the original research notes, their independent model reviews, and this assembly. No independent human specialist has read the proofs or performed a formal MathSciNet/zbMATH search.

**Status.** Unreleased candidate. It has no entry in `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml` or `docs/registry/papers.toml`, and no `submission/` directory. `paper.pdf` is not committed (see "Reproduce"). Pinned research commit: `40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5`. Parent checkout (merge of Phase 33 with main ancestry): `aff2b535d7d122d1c813bff94d0929f539bded94`.

## Statement map

Numbers are those of the compiled 45-page PDF (read from its `.aux` file). "GF-n" are registry results; notes are under `notes/`. "Lean" links are at the pinned commit.

### Part I

| No. | Statement (short) | Evidence | Lean | External inputs | Source and finite checks |
| --- | --- | --- | --- | --- | --- |
| Thm A | Relative effective selection at cap two; $x\notin K$; every $y\notin K$ algebraic over $K(x)$ is normal in every base; presentation of $\mathrm{rc}(K(x))$ | **Paper proof** + **External input** | selection arithmetic (see Lemma 3.5) | Baker–Banaji Thm 1.2 | GF-94 (`phase30/arithmetic-applications.md` F5, review `phase30/reviews/cap-two-normality.md`), GF-101 D1–D2, D5 (`phase31/cap-two-fields.md`); `phase30_frontier_applications.py` F5, `phase31_cap_two_fields.py` |
| Thm B | Tower $K_i$, $K_\infty$; decidable membership in $\Ralg$; every transcendental element absolutely normal; joint uniformity and monomials | **Paper proof** + **External input**; joint transfer **Lean-supported paper proof** | `jointUniform_of_independentModAlgebraic`, `independentModAlgebraic_monomials`, `jointUniform_monomials`, `jointUniform_powers`, `rectangle_of_scalar_normal` | Baker–Banaji Thm 1.2 | GF-101 D2, GF-102 D3 (`phase31/cap-two-fields.md`; reviews `relative-selection.md`, `field-tower.md`); `phase31_cap_two_fields.py` |
| Thm C | Sharp paired constants $c_0=2/(4+\sqrt5)$, $c_\infty=2/(1+\sqrt5+2\sqrt2)$; extremizer; liminf and sharpness for the generators | **Paper proof** + **Finite certificate** | none | none (classical convergent facts; Legendre) | GF-102 D4; `check_sharp_constants.py` (this directory), `phase31_cap_two_fields.py` |
| Thm D | Joint rectangle discrepancy $o(N^{-1/2}(\log2N)^{d+3/2+\epsilon})$ for tuples independent mod $\Ralg$ | **Paper proof** + **External input** | none | Baker–Banaji Thm 1.2; Li Thm 1.5; Erdős–Turán–Koksma (KN Ch. 2, Thm 2.5) | GF-126 (`phase33/cap-two.md`; review `phase33/reviews/classical-and-cap-two.md`); `phase33_cap_two.py`, `phase31_cap_two_fields.py` |
| Thm E | Limitations (i) tail moduli, (ii) Liouville starting field, (iii) no uniform chart constants, (iv) no all-analytic selection | **Paper proof** | none | none | GF-101 D5 (counterexample), D7 and its Liouville section (`phase31/cap-two-fields.md`); `phase33/cap-two.md` §5 |
| 2.1 | Basic properties of the paired system; Frostman bound $\mu(J)\le g^{-s}\lvert J\rvert^s$ | **Paper proof** | none | none | GF-101 D1 (measure); `phase33/cap-two.md` §1; `phase33_cap_two.py` (depth-8 separation), `phase31_cap_two_fields.py` |
| 2.2 | Baker–Banaji Thm 1.2 as quoted | **External input** | none | Baker–Banaji, Math. Ann. 392 (2025), Thm 1.2, p. 212 (arXiv:2401.01241v2, p. 4) | read in this pass (arXiv v2) |
| 2.3 | Li Thm 1.5 as quoted ($\mathrm{SL}_2(\R)$ case) | **External input** | none | Li, Ann. Sci. ÉNS 55 (2022), Thm 1.5 (preprint pp. 4–5) | read in this pass (author preprint); quantifier reading flagged (Remark 2.4) |
| 2.4 | Reading of "for all $\xi$ large enough" in Thm 2.3 | Scope remark | none | Li Thm 1.5 | point for specialist review |
| 2.5 | $\frac12(\delta_A+\delta_B)$ is Zariski dense in $\mathrm{SL}_2(\R)$; $\mu$ is its stationary measure | **Paper proof** | none | Furstenberg uniqueness (classical) | GF-101 D1, `phase33/cap-two.md` §1; `phase33_cap_two.py` (commutator) |
| 2.6 | Non-affine conjugates: the grouped systems satisfy the hypotheses of Thm 2.2 | **Paper proof** | none | none | GF-94 F5 step 1, GF-101 D1; `phase31_cap_two_fields.py` (trace gap, 64 power pairs) |
| 2.7 | Polynomial Fourier decay of $g_*\mu$ for analytic $g$ with $g'\ne0$ | **Paper proof** + **External input** | none | Baker–Banaji Thm 1.2 | GF-94, GF-101 D1 |
| 2.8 | The scalar case also follows from Li (remark) | Exposition; **Paper proof**, not separately reviewed | none | Li Thm 1.5 | deduction of this assembly |
| 3.1–3.3 | Charts; decidability and computability; coverage by regular charts | **Paper proof** | none | effective QE for RCF (Basu–Pollack–Roy Ch. 2, 14) | GF-101 D1 (chart tests, coverage); `phase31_cap_two_fields.py` (2 resultants, 2 shared roots, 3 isolators) |
| 3.4 | Computability of tests; existence of a valid guess | **Paper proof** + **External input** | none | Baker–Banaji Thm 1.2 (through Prop 2.7) | GF-94 F5 step 2, GF-101 D1; `phase30_frontier_applications.py` F5 |
| 3.5 | Fair selection lemma | **Lean-supported paper proof** | `split_fair`, `split_ge_of_approx`, `pool_fair`, `pool_truncation`, `selectChild_capital_le`, `selectPrefix_capital_le` | none | GF-101 D5 (stated here for the binary fair code space); `phase31_cap_two_fields.py` (363 fair splits) |
| 3.6, 3.7 | Order of limits; augmented selection (remarks) | Exposition | none | none | |
| 4.1–4.3 | Adjoining a computable transcendental; real closure of an embedded presented ordered field; presenting $\mathrm{rc}(K(x))$, decidable membership in $K$ | **Paper proof** | none | none (Sturm; Cayley–Hamilton) | GF-101 D2; `phase31_cap_two_fields.py` (3 descent checks) |
| 5.1, 5.2 | Scalar-to-joint transfer; monomials independent mod $\Ralg$ | **Lean-supported paper proof** | as for Thm B | multidimensional Weyl criterion (KN Ch. 1, Thm 6.2) | GF-102 |
| 5.3 | Independence cannot be dropped (remark) | Exposition | none | none | |
| 6.1–6.4 | Tails, reciprocal formula, bounds on convergent products, reduction to all denominators | **Paper proof** | none | Cassels Ch. I; Legendre's theorem | GF-102 D4; `check_sharp_constants.py`, `phase31_cap_two_fields.py` (16,384 bounds, 8,192 identities) |
| 6.5 | Recurrence tests | **Paper proof** | none | none | GF-102 D4 |
| 6.6 | Cap one (remark) | Exposition | none | none | |
| 7.1, 7.2 | Finite linear-form type (L); $\Ralg$ has (L) | **Paper proof** | none | none (norm of an algebraic integer) | GF-126 §2 |
| 7.3 | Small values of a finite-dimensional analytic space | **Paper proof** | none | none (Rolle; divided differences) | GF-126 §1 (1); `phase33_cap_two.py` (moment-curve determinants, dimensions 1–8) |
| 7.4 | Direction-uniform Fourier decay | **Paper proof** + **External input** | none | Li Thm 1.5 | GF-126 §1 (2) |
| 7.5, 7.6 | Tuples of $\mathrm{rc}(K(x))$ are tuple charts; lower bounds along a chart | **Paper proof** | none | none | GF-126 §2, §4; `phase33_cap_two.py` |
| 7.7 | Height strategies; (L) passes to $\mathrm{rc}(K(x))$ | **Paper proof** | none | none | GF-126 §2 |
| 7.8 | Maximal inequality | **Paper proof** + **External input** | none | Li Thm 1.5 (through 7.4) | GF-126 §3 (5); `phase33_cap_two.py` (256 cutoff inequalities), `phase31_cap_two_fields.py` (256 dyadic maxima, 2,176 cyclic moments) |
| 7.9 | Rate strategies | **Paper proof** + **External input** | none | Li Thm 1.5 | GF-126 §3 (6) |
| 7.10 | Propagation of finiteness over constant directions | **Paper proof** + **External input** | none | Li Thm 1.5, Baker–Banaji | GF-126 §4; `phase33_cap_two.py` (60 inherited directions) |
| 7.11 | What the proof does not give (remark) | Exposition | none | none | |
| 8.1 | Tail moduli are necessary | **Paper proof** | none | none | GF-101 D5 |
| 8.2 | Arbitrary starting fields defeat every rate | **Paper proof** | none | Liouville's theorem | GF-126 §5; review `phase33/reviews/classical-and-cap-two.md` |
| 8.3 | No uniform chart constants | **Paper proof** | none | none | GF-101 D7 |
| 8.4 | What is and is not claimed (remark) | Exposition | none | none | |

### Part II (v1.0 Theorems A, B, C; text unchanged)

| No. | Statement (short) | Evidence | Lean | External inputs | Source and finite checks |
| --- | --- | --- | --- | --- | --- |
| Thm F | Computable $x\in F_M$ with $P(x)$ absolutely normal for every nonconstant $P\in\Q[X]$: (i) $M=100$; (ii) $M=14$ (and $M=42$, $L=4$); (iii) $M=8$ (and $M=14$, $L=4$; $M=30$, $L=2$) | (i) **Paper proof**; (ii) **Paper proof + Finite certificate**; (iii) **Paper proof + Finite certificate + External input** | none | (iii) Weil 1948, Estermann 1961 | GF-46 (`phase25/nonlinear-and-badly-approx.md` §2); `phase25_nonlinear_approx.py`, `phase26_constructive_spectra.py` |
| Thm G (proof: 11.5) | Barriers $\mathcal H^{9/10}(F_7)=\mathcal H^{17/18}(F_{12})=\mathcal H^{5/6}(F_4)=0$; no cap $M\le7$ (W–E), $M\le12$ (elementary), $M\le4$ (any $\rho_{\mathrm{Klo}}\ge0$) in the two-block system | **Paper proof + Finite certificate** | none | none | GF-54; `phase26_constructive_spectra.py` |
| Thm H | Positivity repair $D^Q\ge B_{M,L}^P$; complexity accounting; representation lemma and all-prime series | (i)–(ii) **Paper proof + Finite certificate**; (iii) **Paper proof**, inheriting Thm F | none | as Thm F | GF-46; `phase26_constructive_spectra.py` |
| 9.1 | Scope of Part II relative to later results (remark) | Exposition | none | none | refers to the closing of $M=13$ in GF-63, not reproduced |
| 10.1 | Kloosterman and log-free modular-hyperbola rectangle bounds | (1)–(2) **Paper proof**; (3) **Paper proof + External input** | none | (3) Weil, Estermann | `phase25_nonlinear_approx.py` |
| 11.1–11.4 | Block measures; analytic certificate at $M=100$; transfer-operator identity and certificates; exact finite certificates | **Paper proof**; 11.4 **Paper proof + Finite certificate** | none | none | `phase25_nonlinear_approx.py`, `phase26_constructive_spectra.py` |
| 11.5 | Barrier theorem | **Paper proof + Finite certificate** | none | none | `phase26_constructive_spectra.py` |
| 12.1 | Effective polynomial Fourier decay with explicit rational constants (Regime A, Regime B) | A: **Paper proof**; B: **Paper proof + External input** | none | B: Weil, Estermann | `phase25_nonlinear_approx.py`, `phase26_constructive_spectra.py` |
| 13.1–13.5 | Rational nested-cylinder selection; zero-weight regression; complexity; all-prime series | as Thm F/H | none | as Thm F | `phase26_constructive_spectra.py` |
| Tables | Part II regimes; descriptive eigenvalues (**Finite measurement only**); exponent triples | as above | none | as above | |
| 15.1–15.5 | Open questions | **Open** | none | none | |

## What is completely kernel-verified

Nothing is kernel-verified as a whole. The Lean declarations used, all in `NormalityChecker/` at `40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5`:

* `JointWeyl.rectangle_of_scalar_normal` ([JointWeyl.lean#L185](https://github.com/eldernos/MathematicsResearch/blob/40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5/NormalityChecker/JointWeyl.lean#L185)).
* `CapTwoJointWeyl.jointUniform_of_independentModAlgebraic` (L32), `independentModAlgebraic_monomials` (L51), `jointUniform_monomials` (L75), `jointUniform_powers` (L87).
* `CapTwoJointWeyl.FairCapital.split_fair` (L130), `split_ge_of_approx` (L161), `pool_truncation` (L195), `pool_fair` (L213), `selectChild_capital_le` (L243), `selectChild_pool_le` (L266), `selectPrefix_capital_le` (L314), all in [CapTwoJointWeyl.lean](https://github.com/eldernos/MathematicsResearch/blob/40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5/NormalityChecker/CapTwoJointWeyl.lean).

They do not formalize Fourier decay, charts, field algebra, or any statement that a given real number is normal. The Phase 33 verification receipt (`notes/phase33/verification.md`) records the Hail build and `leanchecker` replays of the library at the research commit; this assembly did not rerun the Lean build.

## External analytic dependencies

| Dependency | Where used | Hypotheses checked | Not checked |
| --- | --- | --- | --- |
| Baker–Banaji, Math. Ann. 392 (2025), Thm 1.2 | Prop 2.7 and hence Thm A, B | contraction, IFS, non-triviality, analytic maps $[0,1]\to[0,1]$, positive weights, one non-affine map (Lemma 2.6) | journal pagination; the proof of the theorem |
| Li, Ann. Sci. ÉNS 55 (2022), Thm 1.5 | Prop 7.4, Lemmas 7.8–7.9, Thm D | Zariski density, exponential moment, $\gamma=1$, $C^2$ phase, Lipschitz amplitude, derivative bound (Prop 7.4) | published version; uniformity of "for all $\xi$ large enough" in $(\phi,\rho)$ is an assumed reading |
| Weil 1948; Estermann 1961 | Part II Regime B only | statements as used in v1.0 | primary texts not opened |
| Erdős–Turán–Koksma (KN Ch. 2, Thm 2.5) | Thm D | statement as used | the exact constant $C_d$ |
| Effective QE for real closed fields (Basu–Pollack–Roy) | Lemma 3.2, 7.7, 7.9 | statement as used | theorem numbers |
| Weyl criterion (KN Ch. 1); Cassels Ch. I (convergents, Legendre) | §3, 5, 6 | classical | |

## Reproduce

All commands were run on the remote Linux build server `hail` (SSH alias `hail`; no WSL), on 30 November 2026, from clean copies.

**Build, twice, in isolated output directories.** For each of two runs, copy `papers/common/`, `paper.tex` and `references.bib` of this directory into a fresh `/tmp/p16v2-<tag>-runN/papers/...` and run

```sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH=1795547923 FORCE_SOURCE_DATE=1 TZ=UTC
cd /tmp/p16v2-<tag>-runN/papers/16-computable-badly-approx-normality-v2
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=/tmp/p16v2-<tag>-runN/out paper.tex
```

Toolchain: pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), BibTeX 0.99e, Latexmk 4.90 (TinyTeX in `~/.TinyTeX` on `hail`).

**Finite certificates.** From a clean extraction of `scripts/` at `HEAD` (`git archive`) on `hail`, Python 3.14.4, numpy 2.3.5:

```sh
cd scripts
python3 -B phase30_frontier_applications.py
python3 -B phase31_cap_two_fields.py
python3 -B phase33_cap_two.py
python3 -B phase25_nonlinear_approx.py
python3 -B phase26_constructive_spectra.py
cd ..; python3 -B check_sharp_constants.py   # copy of papers/16-computable-badly-approx-normality-v2/check_sharp_constants.py
```

Exit codes and output digests (SHA-256 of the combined stdout/stderr):

| Script | Exit | Output lines | SHA-256 of output |
| --- | --- | --- | --- |
| `phase30_frontier_applications.py` | 0 | 10 | `9bd7b0b439a458d6b82a65a03a51f2ab55441eff4d62e26895352f70d780faa7` |
| `phase31_cap_two_fields.py` | 0 | 6 | `05fd3272dfc7e242452bde0fae2779b6ab96621578812e053e2c701fc3387d50` |
| `phase33_cap_two.py` | 0 | 1 | `71f3ee14f90d2e42ec901f0304cc9c80d647798c6d09b53d251f0a62f15c306d` |
| `phase25_nonlinear_approx.py` | 0 | 6 | `f882c17f73a2ef9fc5046c6db88e8078ceab95aeeff29ee3211f61e4ff6a91bb` |
| `phase26_constructive_spectra.py` | 0 | 84 | `8caef3e06b7dd8984a5c2a3928ba0b1949361da9eceb292d12153a068cce24bc` (includes the descriptive timing line, so the digest may vary between hosts) |
| `check_sharp_constants.py` | 0 | 6 | `d61b1ee26efd7f060149576e5d11a7f145bd30d181c278fc557f4ca4e2f661c8` |

Key lines: `phase31`: "Sharp constants enclosed in (0.3207149, 0.3207150) and (0.3297883, 0.3297884)", "16384 cylinder-denominator bounds, 8192 pivot identities", "363 fair splits, 220 zero and 36 small positive edges", "256 dyadic maxima, 2176 finite cyclic second moments". `phase33`: "256 depth-eight cylinders, 8 moment-curve determinants, 256 cutoff bounds, 60 inherited directions". `phase30` F5: "64 disjoint-code cylinder paths tested; 63 rational fair splits and telescoping bounds" and first-child moments in $[0.092,0.120]$, $[0.201,0.229]$. `check_sharp_constants.py`: minimum $0.32071491318\ldots=c_0$ over all paired prefixes of at most seven pairs; minimum over first pair $11$ is $0.329788417\ldots>c_\infty=0.329788377\ldots$; $1^{24}2^{24}$ transition product exceeds $c_\infty$ by $8.6\times10^{-12}$.

## Build and inspection record

* **Source checksums (SHA-256).** `paper.tex` `306b823fc46dcd8dc9333f22467c9f37489e59efee0d51b34e65c887b966700b`; `references.bib` `2c6dc8ade3e6426b8b0888083f10b35db324a6c724047f43be12c8e9576df523`; `check_sharp_constants.py` `be8c32fb47a8c49973b8f6ce63fc4f4c8e532da246dda2d16afe1c921c8d3793`; `papers/common/preamble.tex` `c8fccceacbbc34a1038e840ae9246971cce051f5b36d9cf3ef6a9657339e21c9`; `papers/common/byline.tex` `a9544d1aaa6f5f5a8cc11656f882b2988004f2071b3147bd2344149721f2fb15`.
* **PDF checksum.** Run 1 and run 2 both give `paper.pdf` SHA-256 `af5f4596560661d3831865e9d29772e801ffba3dded998f06087e7da05168eb0` (876,635 bytes, 45 pages). This value holds only for the toolchain recorded here; different fonts, engines or package versions can change PDF serialization.
* **Two independent builds** (separate directories, separate output directories, same `SOURCE_DATE_EPOCH`): PDF bytes identical (`cmp`), 45 pages, Letter.
* **Log checks (run 1):** LaTeX errors 0; LaTeX warnings 0; hyperref warnings 0; undefined references or citations 0; overfull `\hbox` 0; underfull `\hbox` 8 (cosmetic); BibTeX warnings 0; `pdftotext` occurrences of `??` 0; 36 `\cite` keys, 36 bibliography entries, 0 uncited.
* **Representative pages inspected as rendered images** (70 dpi, `pdftoppm` on `hail`, from the build immediately preceding two small text edits (one sentence added to §1, one sentence replaced in Question 15.5); the label numbers and label pages in the `.aux` files of the two builds were compared and are identical): p. 1 (title, byline, abstract), p. 3 and 4 (Theorems A–E), p. 5 (Lemma 2.1 and Theorem 2.2), p. 10 (fair selection proof), p. 14 (§6), p. 19 (Lemma 7.8 display, Lemma 7.9, Proposition 7.10), p. 23 (Part II Table 1, Theorem G), p. 39 (Proposition 13.4, §14), p. 41 (§14 calibration list, open questions). Displays were checked for lost braces, literal commands and clipping; none found after splitting three over-wide displays. The text extraction of pp. 1–21 (all of Part I through §8) was read in full; the Part II pages and pp. 41–45 were checked as images and by spot reading, and Part II text is otherwise unchanged from v1.0.
* **Links.** Every external URL in `paper.tex` and `references.bib` (16 DOI links, 3 `\url`s, the pinned GitHub files) was requested. All pinned-commit GitHub links resolve (HTTP 200, two after a transient 503). Li's preprint resolves. Publisher DOIs for Mathematics of Computation, IMRN and Mathematika answer HTTP 403 to non-browser clients; their Crossref records match.
* **Cross-references.** All `\cref` targets resolve (0 undefined references). The numbering used in this file was read from the `.aux` file of the verified build.

## Issues and limits found in this pass

1. **Li's quantifier.** The statement of Theorem 1.5 in the preprint does not say whether the threshold "for all $\xi$ large enough" depends on the pair $(\phi,\rho)$. Uniformity is assumed (Remark 2.4). If the published statement differs, Prop 7.4 and hence Theorem D need a different argument. Theorem A does not depend on this: it uses Baker–Banaji only.
2. **Fair selection is restated.** The research note proves a more general lemma (trees with zero-mass cylinders). The paper states and proves it for the binary fair code space with the constants of this pass; the Lean lemmas apply to arbitrary finite probabilities.
3. **Scope reductions relative to the notes.** GF-101 D6 (prescribed analytic images and critical points) is not included; the paper keeps only the negative observation (Theorem E(iv)). GF-63 and GF-70 (caps 13, 11, 7, 4; countable product at those caps; three-state subshifts) are not included.
4. **Remark 2.8** (Li alone gives the scalar case) is a deduction of this assembly, not separately reviewed.
5. **Part II** is the v1.0 text; the only edits are the lead-in sentences, the replacement of "open case $M=13$" by a pointer to Remark 9.1, and the table caption. The Phase 29 audit's minor items for v1.0 (m2, m4) are repaired in §1 and §14.
6. **Not rerun here:** the Lean library build and `leanchecker` replays; the portal (`scripts/portal.py`); the Phase 25–26 scripts' floating-point sections beyond a clean exit.
