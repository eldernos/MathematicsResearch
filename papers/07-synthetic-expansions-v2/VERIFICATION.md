# Verification map: Synthetic Arithmetic Expansions and Prescribed Discrepancy (v2.0, candidate draft)

This file maps every numbered statement of version 2.0 to one evidence label: **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate** or **External input**. Two further labels qualify statements: **Conditional** (a proved implication whose hypothesis is open) and **Open**. A Lean-supported label means only that the named finite step is a Lean declaration. Every exponential-sum estimate, every measure-theoretic step, every normality conclusion, every rate and every Diophantine statement in this paper is a written proof. Finite computations quoted as illustrations are finite measurements, not evidence for asymptotic statements.

**Cross-model review is not independent human peer review.** The written proofs of this version, and the arguments in the repository notes they come from, have been checked only by AI models from different providers. No human specialist has read them.

Version 1.0 is archived unchanged in [`papers/07-synthetic-expansions/`](../07-synthetic-expansions/), with its own [verification map](../07-synthetic-expansions/VERIFICATION.md). The changes are listed in [CHANGES.md](CHANGES.md) and the literature comparison is in [LEDGER.md](LEDGER.md).

**Split (27 November 2026).** The former §9 (all-prime polynomial normality and irrationality exponents) is now the companion candidate draft [Paper XII](../12-all-prime-normality-exponents/), whose own [verification map](../12-all-prime-normality-exponents/VERIFICATION.md) covers it. The boundary section is now §9, the questions §10, formal verification §11 and the AI disclosure §12. **Typeset (3 December 2026).** The draft was compiled on the Linux build server `hail` (TinyTeX under `~/.TinyTeX`; see "Typesetting receipt" below): 48 pages, 0 undefined references or citations, 0 BibTeX warnings, 0 overfull boxes. The statement numbers below come from a structural count of `paper.tex` and agree with the typeset numbering.

## Pinned commits

Lean links in the manuscript use three commits:

- **E** = `e4809cf561573aef588e6ffc491a35cdb79fd9ec` (research checkpoint 18): `RetirementDenominator`, `Phase18Synthetic`, `SharpTranslation`, `SmoothOrbit`, `PositiveSummation`.
- **P** = `c2c9da683666b3b9368e5d4b5cb858caccf528f5` (Phase 19): `SurvivingGrid`, `PrimePowerGrid`.
- **R** = `347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8` (Phase 21): `PowerSumPeeling`. After the split, `ProtectedPole` (also at R) is cited only by Paper XII. The line numbers below were read from the files at R on 26 November 2026; each is the declaration line of the named theorem.

Build records at the pinned commits:

- E and P: as in the [v1.0 map](../07-synthetic-expansions/VERIFICATION.md).
- R: as in [`notes/phase21/verification.md`](../../notes/phase21/verification.md). Lean 4.36.0; `lake build` of 8,776 jobs with zero warnings and zero `sorry`; an axiom audit of 1,873 public declarations accepting only `propext`, `Classical.choice` and `Quot.sound`; a `leanchecker` replay of `ProtectedPole` and `PowerSumPeeling`.

This draft did not rerun `lake build` and adds no Lean declaration.

## Exact scope of `PowerSumPeeling.lean` (at R)

| Declaration | Line | What it states | Used in |
| --- | --- | --- | --- |
| `card_pow_diff_eq_le_divisors` | 79 | For $d\ge2$, $M>0$: the pairs $(a,c)$ with $c<a$ and $a^d-c^d=M$ number at most the number of divisors of $M$. | Lemma 7.16 (rows with $B=0$), Theorem 7.20 and Lemma 7.23 (peeling) |
| `phiPoly_natDegree`, `phiPoly_leadingCoeff`, `phiPoly_ne_zero` | 232, 242, 222 | $\Phi_q\in(\mathbb Z[B])[X]$ has $X$-degree $q-2$ and leading coefficient $(-1)^q\prod_{j=1}^{q-2}(d+j)\ne0$. | Lemma 7.14 |
| `dominant_loss_unique_top_coord` | 372 | For equal sums of $d$-th powers of rationals with a unique top loss $h_{\rm top}\ge1$, a unit top numerator and $\sum g_i<2h_{\rm top}$, exactly one $w_i$ has loss $h_{\rm top}$. | Lemma 7.16, Theorem 7.20, Lemma 7.23 (peeling steps) |
| `truncMass_sub`, `truncMass_jump_of_isolated` | 446, 483 | The truncated mass jumps by exactly $r!\,p^{sH}$ across an isolated centre with distinct coordinates. | Lemma 7.12 (one order only; the weighted jump of Lemma 7.23 is written) |

`SurvivingGrid.stride_order` (P L43) and `PrimePowerGrid.crt_period_count` (P L337) are used in Lemma 2.4. The following are **not** in Lean: the derivative identity for $f_B^{(q)}$ (checked exactly by `scripts/phase20_normality.py`), Titchmarsh's test, the Erdős–Turán inequality, the isolation counts, the small-ball recursions, the measure theory, every rate, and everything in §9 beyond the sharp translation identity.

## Statement map

| No. | Statement (short) | Evidence | Lean declarations | External inputs | Reproduction / finite checks |
| --- | --- | --- | --- | --- | --- |
| A | Normality switch on schedules $n_k\ge k^2$ | Kernel-verified (= 4.5) | see 4.5 | — | `lake build` at E |
| B | Rate for $d\ge s+2$; $D_N(\xi)\le200N^{-1/3}$ | Lean-supported paper proof (= 4.7, 3.1) | see 4.2 | — | v1.0 `checks/xi_discrepancy.py` |
| C | Prescribed limits, pairs, limit sets | Lean-supported paper proof (= 5.3, 6.1, 6.4) | see 5.1 | Colebrook, Sigmund (comparison only) | `scripts/phase18_programming.py` at E |
| D | Total degree $r<d$ in distinct orders normal, with rate $(\log\log N)^{-d/(d-1)}$; $N^{-\eta}$ for a single linear maximizer; $\xi^2$ rate $(\log\log N)^{-3/2}$ | Lean-supported paper proof (= 7.1, 7.19, 7.20; rates 7.21, 7.22, 7.24 are paper proofs) | see 7.12, 7.14, 7.16, 7.23 | see 7.13, 7.16 | see 7.16–7.24 |
| E | All-odd-prime normal Liouville sum; finite joint normality; rational totals | Lean-supported paper proof (= 8.2–8.4) | see 2.4, 8.4 | KN Ch. 1 Thms 2.1, 6.2 | `scripts/phase19_grids.py` at P |
| F | Boundary $d=r$: depth tight; barrier; retirement at $d=2$; cubic conditional; (v) irrational squares; (vi) innovation law; (vii) packet barrier | Paper proof, with External inputs (= 9.1–9.18) | (sharp translation via 9.8) | Landau, Hooley, Bambah–Chowla, Selberg–Delange, Wooley, DHL, **DEKKM Thm 1**, Ghidelli | `scripts/phase22_nonlinear_boundary.py`, `scripts/phase23_nonlinear_short_orbits.py` |
| 2.1–2.6 | Arcs; finite comparison; block certificate; grids; prime-power orbits; sharp translation (quoted) | as in the 26 Nov map: 2.1–2.3, 2.5 Paper proof; 2.4 Lean-supported; 2.6 Kernel-verified (proved in manuscript H) | `discrepancy_transfer` (E L583); `stride_order` (P L43); `crt_period_count` (P L337); `sharp_translation` (E L343), `sharp_translation_isGreatest` (E L386) | Manuscript H, Thm 3.1 | `phase19_grids.py`, `phase18_programming.py` |
| 2.7 | Uniform short orbits; sharpness $\lvert S\rvert/M\ge\sin(\pi/10)/(\pi/10)>0.983$ (**Audit 2 repair**) | Paper proof | — | — | `scripts/phase22_short_orbits.py`: LTE (31,840 cases); complete-orbit vanishing (41); stride identity; sharpness example. The complex sums and the sine bound are floating-point checks. |
| 2.8 | Splitting off a coprime modulus; standing bound via $\ord_{M'}b\le M'$ (**weak** inequality, Audit 2) | Paper proof | — | — | same script: CRT factorization on 53 prefixes; identity on all 243 divisors |
| 3.1 | $D_N(\xi;2)\le200N^{-1/3}$ | Paper proof | — | — | v1.0 finite certificate |
| 4.1–4.7, 4.8 (Remark) | as in v1.0; Remark 4.8 points to 7.21 | as in v1.0 | as in v1.0 | as in v1.0 | as in v1.0 |
| 5.1–5.3, 6.1–6.5 | as in v1.0 | as in v1.0 | as in v1.0 | as in v1.0 | `phase18_programming.py` |
| 7.1–7.9 | Quadratic images (model case) | as in v1.0 (Paper proof; 7.9 Remark) | none | GK91; KN | `phase19_nonlinear.py` at P |
| 7.10–7.11 | Freezing in degree $r$; reduction to the mass | Paper proof; Lean-supported paper proof (via 4.3) | as 4.3 | — | `phase21_nonlinear.py` |
| 7.12–7.16 | Jumps; $q$-th derivative test; derivatives of $f_B$; margins; averaged isolation | 7.12, 7.14, 7.16 Lean-supported; 7.13 External input; 7.15 Paper proof | see the table above | Titchmarsh Thm 5.13; Erdős–Turán | `phase20_normality.py`, `phase21_nonlinear.py` |
| 7.17 | Uniform isolation fails ($p=3$, $d=4$, $r=3$, $H\ge6$) | Paper proof; **finite certificate** | — | — | `phase21_nonlinear.py` ($H\in\{6,10,100,1000,4000\}$) |
| 7.18 | Small balls | Lean-supported paper proof (via 7.12, 7.16) | as 7.12, 7.16 | — | — |
| 7.19 | One order, every degree $r<d$ | Lean-supported paper proof | via 7.12, 7.14, 7.16, 4.3 | as 7.16 | — |
| 7.20 | Several orders; freezing threshold $J_1(L)=\max(L,\lceil L/s_1\rceil+\lceil L/d\rceil)$ (**Phase 23 fix**) | Lean-supported paper proof | `dominant_loss_unique_top_coord`, `card_pow_diff_eq_le_divisors` | as 7.16; Lebesgue differentiation | `phase21_nonlinear.py`; `phase23_nonlinear_short_orbits.py`: weight-gap fixture $L=2$, $J=1$, $u=1$; full freezing window |
| 7.21 | Effective rates for every $d\ge r+1$ (one order); run conventions as repaired in Audit 2 | Paper proof | — | Erdős–Turán | `phase22_short_orbits.py` ($\delta$ table) |
| 7.22 | $D_N(\xi^2)\ll(\log\log N)^{-3/2}$; $C(2,3,1,4)^{1,2,3}$ | Paper proof | — | — | — |
| 7.23 | **New.** Weighted averaged isolation for several orders, explicit parameter order | Lean-supported paper proof (peeling and divisor-bound steps only) | `dominant_loss_unique_top_coord` (R L372), `card_pow_diff_eq_le_divisors` (R L79) | Titchmarsh Thm 5.13 and the margins of 7.15 (via 7.16); divisor bound | `phase23_nonlinear_short_orbits.py`: tied-order residues $2,41,15,15,60\bmod81$; 5,042 regular-row bounds (illustrations only) |
| 7.24 | **New.** Rates for several orders: $(\log\log N)^{-d/(d-1)}$; $N^{-\eta}$ for a single linear maximizer | Paper proof | — | Erdős–Turán | — |
| 8.1–8.5 | Infinite sums | as in v1.0 | as in v1.0 | as in v1.0 | `phase19_grids.py` at P |
| 9.1–9.10 | Former 10.1–10.10 (depth tight; barrier; no uniform cancellation; level filtration; sparse integer series; absorption; integer dilation; fixed-depth retirement; runs; fractional jumps) | unchanged from the 26 Nov map: Paper proofs, with External inputs Landau (9.6, 9.9), Hooley and Bambah–Chowla (9.9), Selberg–Delange (9.10); 9.8 Lean-supported (step 2.6) | as 2.6 for 9.8 | as listed | `phase21_nonlinear.py`, `phase22_nonlinear_boundary.py` |
| 9.11 | **New.** Long gaps between sums of two squares, $\limsup(\sigma_{n+1}-\sigma_n)/\log\sigma_n\ge390/449$ | **External input** | — | Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard, **Theorem 1** (accepted manuscript; typeset numbering to be confirmed) | — |
| 9.12 | **New.** $C(b,p,s,2)^2$ irrational for $s<(390/449)t\log b$, including every $s=1$ | Paper proof using an **External input** (9.11) | — | 9.11 | — |
| 9.13 | **New.** Innovation law, both residue classes of $p$ modulo 4 | Paper proof using an **External input** | — | Selberg–Delange (Tenenbaum II.5); Landau | `phase23_nonlinear_short_orbits.py`: innovation counts for $n\le400$, $H=1$ (finite measurement, far from the limit law, **not** evidence for it); independent recount of ordered representations including retired levels |
| 9.14 | **New.** Aggregate denominator law | Paper proof | — | Landau; 7.18 | same script: 643 / 479 / 164 arrivals; 1,871 / 1,200 / 427 packets with surviving pole, exact recurrence and denominators (finite measurement) |
| 9.15 | **New.** Packet lemma | Paper proof | — | — | same script: $q=81$, $b=2$ realizes all 32 words of length 5 (**finite certificate** of the example) |
| 9.16 | **New.** Eligible packets at density one, $d=r\ge2$ | Paper proof | — | — | — |
| 9.17 | **New.** The cube modulo 9 | Paper proof | — | — | same script (cubic residues) |
| 9.18 | **New.** Conditional cubic irrationality criterion (threshold $2/(3\log2)$) | Paper proof; **Conditional** (the hypothesis is open) | — | Ghidelli Thm 1.1 (shown insufficient) | — |
| 9.19 (Remark) | Finite measurements | Finite measurement (not a claim) | — | — | `phase22_nonlinear_boundary.py`, `phase23_nonlinear_short_orbits.py` |
| §9.6 text | Cubic boundary: absorption conditional on density zero of sums of three cubes | Conditional; no claim | — | Wooley (2015); DHL (2006) | `phase22_nonlinear_boundary.py` |
| 10.1–10.4 | Questions | **Open** | — | — | — |

**Moved to Paper XII:** former Theorem F and statements 2.9 and 9.1–9.12 of the 26 November draft. See the [Paper XII map](../12-all-prime-normality-exponents/VERIFICATION.md) and the correspondence in [CHANGES.md](CHANGES.md).

**Registry correspondence.**

- Theorems A–C, E and Sections 2–8 carry the v1.0 identifiers [SY-01](../../docs/results.md#sy-01), [SY-02](../../docs/results.md#sy-02), [SY-03](../../docs/results.md#sy-03), SY-06, SY-07, SY-11, SY-13, SY-16, SY-19, [OP-08](../../docs/results.md#op-08), [OP-09](../../docs/results.md#op-09) and [OP-14](../../docs/results.md#op-14).
- [GF-11](../../docs/results.md#gf-11) is Theorem 7.19. [GF-14](../../docs/results.md#gf-14) covers Proposition 7.17, Lemma 7.16, Theorems 7.18 and 7.20, Proposition 9.1 and Lemma 9.2. [GF-25](../../docs/results.md#gf-25) covers Lemma 2.7, Corollary 2.8 and Theorem 7.21. [GF-24](../../docs/results.md#gf-24) covers 9.3–9.10. ([GF-10](../../docs/results.md#gf-10) and [GF-15](../../docs/results.md#gf-15), all-prime polynomial normality, moved to Paper XII with the split and are not registry identifiers of this paper.)
- The Phase 23 material (Lemma 7.23, Theorem 7.24, Theorems 9.11–9.13, Propositions 9.14, 9.16–9.18, Lemma 9.15) comes from [`notes/phase23/nonlinear-multivariate-and-denser-mu.md`](../../notes/phase23/nonlinear-multivariate-and-denser-mu.md) and is registered as [GF-33](../../docs/results.md#gf-33): the irrationality of $C_s(2)^2$ with the innovation and packet-barrier laws, and the full-range multivariate effective rate for $d\ge r+1$. The all-prime $\mu=2$ constructions that GF-33 also lists belong to Paper XII and are not used here. [GF-25](../../docs/results.md#gf-25) and GF-33 are therefore shared with Paper XII.

**Tracked files (resolved on 3 December 2026).**

- `NormalityChecker/Phase22Cores.lean` is tracked (commit `8ca4309`). The manuscript still does not link it, so Lemma 9.7 and Proposition 9.4 keep the label *Paper proof*.
- `scripts/phase23_nonlinear_short_orbits.py` and `scripts/phase22_short_orbits.py` (including its Audit 2 repair `even_support_orders()`, which concerns Paper XII) are both tracked and committed. Nothing in this package depends on an untracked or uncommitted file.

## Sources and model reviews

| Material | Source note | Model review (not human peer review) |
| --- | --- | --- |
| 7.10–7.19 | Phase 20 `cubic-power-schedule.md`, Phase 21 `nonlinear-boundary.md` §§1–4 | Phase 20 and Phase 21 Track C reviews (repaired; post-repair ACCEPT) |
| 7.20 | Phase 21 `multivariate-and-dense-allprime.md` §§1–3; freezing fix from Phase 23 Track C3 | Phase 21 Track C; [Phase 23 Track C](../../notes/phase23/reviews/track-c-review.md) (m6 erratum, closed) |
| 2.7–2.8, 7.21 | [`short-orbits-and-irrationality.md`](../../notes/phase22/short-orbits-and-irrationality.md) | [Phase 22 Track C3–C4](../../notes/phase22/reviews/track-c34-review.md); [Phase 23 Audit 2](../../notes/phase23/reviews/phase22-analytic-audit-shortorbits-reciprocals.md), **SOUND / ACCEPT** after repair (sharpness constant, weak inequality, run conventions) |
| 7.23–7.24 | [`nonlinear-multivariate-and-denser-mu.md`](../../notes/phase23/nonlinear-multivariate-and-denser-mu.md) §§3–4 | Phase 23 Track C: C3 **ACCEPT**. The review's m7 asked for a standalone multivariate Lemma I with explicit parameters, which Lemma 7.23 supplies. The Titchmarsh 5.13 row exponents are imported from Lemmas 7.15–7.16 and were not re-derived by that review. |
| 9.1–9.10 | Phase 21 `nonlinear-boundary.md` §7; Phase 22 `nonlinear-equality-boundary.md` | Phase 21 Track C; [Phase 22 Track C1–C2](../../notes/phase22/reviews/track-c12-review.md) |
| 9.11–9.18 | [`nonlinear-multivariate-and-denser-mu.md`](../../notes/phase23/nonlinear-multivariate-and-denser-mu.md) §§1–2 | Phase 23 Track C: C1 and C2 **ACCEPT** after repair. Major M1 (wrong DEKKM theorem number) is closed: the manuscript cites **Theorem 1**. |

Changes made in writing the manuscript, relative to the sources:

1. Lemma 7.23 packages the weighted isolation estimate of Track C3 as a standalone lemma, with the parameter order in its statement. Its free-loss boxes use the concrete scale $\beta_j=\lambda H(24s_m)^{j-1}$ in place of the note's unspecified boxes.
2. Proposition 9.16 is stated for every $d=r\ge2$; the note uses $d\in\{2,3\}$, and its counting argument is general.
3. Proposition 9.17(iv) is stated for every $s\ge1$; the note states $s=1$, and the same argument gives $9\mid3^{1+s(3a-\ell)}$.
4. The conditional packet-discrepancy statement of the note appears as a sentence, not as a numbered result.

No statement was strengthened in its hypotheses or conclusions beyond what the source proves.

## Exact checks run for this draft (27 November 2026)

From the repository root, native Windows Python 3.13 with bytecode disabled:

| Command | Exit | Notes |
| --- | --- | --- |
| `python -B scripts/phase23_nonlinear_short_orbits.py` | 0 | about 1 s; "All exact checks passed."; every number quoted in Remark 9.19 and above matches the output |
| `python -B scripts/phase22_short_orbits.py` | 0 | "All Phase 22 C3-C4 checks passed." |

The checks of 26 November 2026 (`phase20_normality.py`, `phase21_nonlinear.py`, `phase22_nonlinear_boundary.py`, all exit 0) were not rerun on 27 November. The supplementary check for Proposition 7.17 ($4\le H\le12$) stands as recorded in the previous version of this file.

### Rerun on 3 December 2026 (Phase 43, agent W1-P3-PaperE-P2-Sonnet)

Native Windows Python, from the repository root of the Phase 43 branch at `428e434`, bytecode disabled. Each script was run once and the exit code recorded; output was not diffed against earlier runs beyond the printed "passed" lines.

| Command | Exit | Final line |
| --- | --- | --- |
| `python -B scripts/phase22_short_orbits.py` | 0 | "All Phase 22 C3-C4 checks passed." (about 12 s) |
| `python -B scripts/phase22_nonlinear_boundary.py` | 0 | "All Phase 22 Track C checks passed in 9.4 s." |
| `python -B scripts/phase23_nonlinear_short_orbits.py` | 0 | "All exact checks passed." (about 1.6 s) |
| `python -B scripts/phase19_grids.py` | 0 | certified $D_N<1/8$ lines for the three tested $N$ |
| `python -B scripts/phase20_normality.py` | 0 | "phase20 checks passed" (about 2 min 23 s) |

These are finite certificates and exact identities on finite ranges; they are not evidence for any asymptotic statement.

### Lean pins

Every `\leanP`, `\leanR` and `\lean` annotation in `paper.tex` (31 in all) was resolved against the pinned commits by `git show <commit>:NormalityChecker/<File>.lean`: the cited line contains the named declaration in **31 / 31** cases. This checks that a declaration of that name stands at that line, not that the informal statement matches the formal one. `lake build`, `Audit.lean` and `leanchecker` were not rerun for this candidate; `NormalityChecker/` is unchanged between the Phase 42 full-gate commit `20df915` and the Phase 43 baseline `428e434`.

## Manuscript checks run for this draft

- **Structural check** (scratch Python script, 27 November 2026) of `paper.tex` against `references.bib`. **PASS.**
  - `\begin`/`\end` environments match; braces are balanced in both files; inline `$` is balanced in every paragraph.
  - All 107 labels are distinct. Every one of the 96 distinct `\ref`/`\cref`/`\Cref`/`\eqref` targets is defined.
  - Every one of the 36 `\cite` keys is in `references.bib`. All 36 entries are cited, and there are no duplicate keys.
  - **Zero** occurrences remain of the 18 labels removed with the split: `sec:allprime`, `eq:gridcount`, `lem:poledom`, `thm:allprime`, `thm:protected`, `lem:Ax`, `cor:dense`, `rem:algebras`, `thm:hybrid`, `lem:truncation`, `eq:separation`, `prop:ratioone`, `thm:geometric`, `thm:stoneham`, `rem:quasipoly`, `thm:F`, `thm:G`, `lem:largestprime`.
  - Every control sequence used is standard LaTeX/AMS or is defined in `../common/preamble.tex` or the paper preamble.
- **Done on 3 December 2026:** the typesetting receipt below; the Lean pin check; the rerun of the five finite-check scripts. The two scripts `scripts/phase22_short_orbits.py` and `scripts/phase23_nonlinear_short_orbits.py` are tracked in the repository.
- **Still pending before release:** an independent human read (no human specialist has read any proof); the `python3 scripts/portal.py check` and `papers/check_release.py --require-all` gates, which **already pass** on the current candidate state (3 December 2026; this package is not in the manifest and the registry is untouched) and need to be rerun only after the owner's manifest and registry updates; the primary-source checks listed under "Outstanding checks" in [LEDGER.md](LEDGER.md).

The 26 November scratch build (48 pages, TinyTeX) predated the split and the Phase 23 additions; the receipt below supersedes it.

### Typesetting receipt (3 December 2026)

`paper.pdf` was compiled on `hail` (no WSL) from `paper.tex`, `references.bib` and `../common/` in a clean directory `/tmp/phase43-p3-vii` (deleted after the copy-back), with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`, `SOURCE_DATE_EPOCH=1795547923` and `TZ=UTC`.

| Check | Result |
|---|---|
| Pages | **48** (US Letter) |
| Undefined references / citations | **0 / 0**; no `??` in the extracted text |
| BibTeX warnings | **0** (36 entries; the DEKKM and Ghidelli entries now carry Crossref volume, issue and pages) |
| Overfull boxes | **0** |
| Underfull boxes | 3, cosmetic |
| SHA-256 of the committed `paper.pdf` | `309dddb605ff766a941a75f7fc5b9061ea4971e3405737467512c21077684f4f` (identical on `hail` and after `scp`) |

The PDF was not rebuilt twice to compare hashes, so byte-for-byte reproducibility is not claimed. The only edits to `paper.tex` since the 27 November draft are the removal of the stale `ProtectedPole` comment (line 13) and the byline date (3 December 2026); the bibliography gained Crossref volume, issue and page data.
