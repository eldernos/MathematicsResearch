# Verification map: Synthetic Arithmetic Expansions and Prescribed Discrepancy (v2.0, candidate draft)

This file maps every numbered statement (and Theorems A–F, remarks, and open questions) of version 2.0 to the project's seven official evidence labels: **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, **Conditional**, **External input**, and **Open**. A **Lean-supported paper proof** label means only that the named finite step is a Lean 4 declaration at a pinned commit. In the upgraded §7 analysis and §§2.1, 9, every exponential-sum estimate, every measure-theoretic step, every polynomial normality conclusion, every rate and every Diophantine statement is a written proof (the linear switch Theorem A / 4.5 and the fixed-support short-orbit bound Lemma 4.3 are kernel-verified at commit E). Finite computations quoted as illustrations are finite measurements only, not evidence for asymptotic statements.

**Cross-model review is not independent human peer review.** The written proofs of this version, and the arguments in the repository notes they come from, have been checked only by AI models from different providers. No human specialist has read them (gate G3 is **Open (unscheduled)**).

Version 1.0 is archived unchanged in [`papers/07-synthetic-expansions/`](../07-synthetic-expansions/), with its own [verification map](../07-synthetic-expansions/VERIFICATION.md). Notably, v1.0's archived Freezing Lemma (`lem:freeze`, `papers/07-synthetic-expansions/paper.tex` L921) already hypothesized $J(n)\ge L+L/d\ge L$ and was **unaffected** by the Phase 21 multivariate-note freezing omission. The changes are listed in [CHANGES.md](CHANGES.md) and the literature comparison is in [LEDGER.md](LEDGER.md).

**Split (27 November 2026).** The former §9 (all-prime polynomial normality and irrationality exponents) moved to the companion candidate draft [Paper XII](../12-all-prime-normality-exponents/), whose own [verification map](../12-all-prime-normality-exponents/VERIFICATION.md) covers it. The boundary section is §9 (Theorem F), questions are §10, formal verification is §11, and the AI disclosure is §12.

**Publication-pass audit and rebuild (12 December 2026).** Following a line-by-line mathematical audit of Theorem D and §§7.5–7.9, the manuscript was repaired (unambiguous "unique maximizing monomial of ordinary degree one" statement in Theorem D and Theorem 7.24 with proof in Theorem 7.20; explicit parameter order in Lemma 7.23 fixing missing $\kappa\le 1/(2r)$, $\kappa\le c/(2d)$, $\mu_0<\sigma_r/8$ and $\mu_0<c/d-\kappa$ guards; quantifier fix in Theorem 7.24 restricting the $r_*=1$ empty-set remark to $w=0$ and simplifying the discarded residue condition to $M_Y(u)\equiv0\pmod{p^L}$; Wall 1949 citation and verified DOIs; trimmed abstract of 247 words) and recompiled twice from fresh disposable copies on `hail` (see "Typesetting receipt" below).

## Pinned commits

Lean links in the manuscript use three immutable commits:

- **E** = `e4809cf561573aef588e6ffc491a35cdb79fd9ec` (research checkpoint 18): `RetirementDenominator`, `Phase18Synthetic`, `SharpTranslation`, `SmoothOrbit`, `PositiveSummation`.
- **P** = `c2c9da683666b3b9368e5d4b5cb858caccf528f5` (Phase 19): `SurvivingGrid`, `PrimePowerGrid`.
- **R** = `347ec3fe631a3e7ab2ae25d53508a3a4c9ea9fa8` (Phase 21): `PowerSumPeeling`. After the split, `ProtectedPole` (also at R) is cited only by Paper XII.

Build records at the pinned commits:

- E and P: as in the [v1.0 map](../07-synthetic-expansions/VERIFICATION.md).
- R: as in [`notes/phase21/verification.md`](../../notes/phase21/verification.md). Lean 4.36.0; `lake build` of 8,776 jobs with zero warnings and zero `sorry`; an axiom audit of 1,873 public declarations accepting only `propext`, `Classical.choice` and `Quot.sound`; a `leanchecker` replay of `ProtectedPole` and `PowerSumPeeling`.

This revision adds no Lean declaration and did not rerun `lake build`. All 31 Lean pin link occurrences (29 distinct targets, since `PowerSumPeeling` L79 and L372 are each cited twice) in `paper.tex` were independently re-verified against `git show <sha>:NormalityChecker/<File>.lean` on 12 December 2026 (**31 / 31** exact line and declaration matches).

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
| A | Normality switch on schedules $n_k\ge k^2$ | **Kernel-verified** (= 4.5) | see 4.5 | — | `lake build` at E |
| B | Rate for $d\ge s+2$; $D_N(\xi)\le200N^{-1/3}$ | **Lean-supported paper proof** (= 4.7, 3.1) | see 4.2 | — | v1.0 `checks/xi_discrepancy.py` |
| C | Prescribed limits, pairs, limit sets | **Lean-supported paper proof** (= 5.3, 6.1, 6.4) | see 5.1 | Colebrook, Sigmund (comparison only) | `scripts/phase18_programming.py` at E |
| D | Total degree $r<d$ in distinct orders normal, with rate $(\log\log N)^{-d/(d-1)}$; $N^{-\eta_P}$ for a unique maximizing monomial of ordinary degree one; $\xi^2$ rate $(\log\log N)^{-3/2}$ | **Lean-supported paper proof** (= 7.1, 7.19, 7.20; rates 7.21, 7.22, 7.24 are **Paper proof**) | see 7.12, 7.14, 7.16, 7.23 | see 7.13, 7.16 | see 7.16–7.24 |
| E | All-odd-prime normal Liouville sum; finite joint normality; rational totals | **Lean-supported paper proof** (= 8.2–8.4) | see 2.4, 8.4 | KN Ch. 1 Thms 2.1, 6.2 | `scripts/phase19_grids.py` at P |
| F | Boundary $d=r$: depth tight; barrier; retirement at $d=2$; cubic conditional; (v) irrational squares; (vi) innovation law; (vii) packet barrier | **Paper proof**, with **External input** and **Conditional** (= 9.1–9.18) | (sharp translation via 9.8) | Landau, Hooley, Bambah–Chowla, Selberg–Delange, Wooley, DHL, **DEKKM Thm 1**, Ghidelli | `scripts/phase22_nonlinear_boundary.py`, `scripts/phase23_nonlinear_short_orbits.py` |
| 2.1–2.6 | Arcs; finite comparison; block certificate; grids; prime-power orbits; sharp translation (quoted) | 2.1–2.3, 2.5 **Paper proof**; 2.4 **Lean-supported paper proof**; 2.6 **Kernel-verified** (proved in Companion H) | `discrepancy_transfer` (E L583); `stride_order` (P L43); `crt_period_count` (P L337); `sharp_translation` (E L343), `sharp_translation_isGreatest` (E L386) | Companion H, Thm 3.1 | `phase19_grids.py`, `phase18_programming.py` |
| 2.7 | Uniform short orbits; sharpness $\lvert S\rvert/M\ge\sin(\pi/10)/(\pi/10)>0.983$ | **Paper proof** | — | — | `scripts/phase22_short_orbits.py`: LTE (31,840 cases); complete-orbit vanishing (41); stride identity; sharpness example (complex sums and sine bound are floating-point checks) |
| 2.8 | Splitting off a coprime modulus; standing bound via $\ord_{M'}b\le M'$ (weak inequality) | **Paper proof** | — | — | same script: CRT factorization on 53 prefixes; identity on all 243 divisors |
| 3.1 | $D_N(\xi;2)\le200N^{-1/3}$ | **Paper proof** | — | — | v1.0 `checks/xi_discrepancy.py` |
| 4.1–4.7, 4.8 (Remark) | Grouped form; exact denominators; short orbits; all-prefix criterion; normality switch; Liouville family; complete-period rate; Remark 4.8 points to 7.21 | 4.1, 4.2, 4.3, 4.5 **Kernel-verified**; 4.4, 4.6, 4.7 **Lean-supported paper proof**; 4.8 (Remark) **Paper proof** | as in v1.0 (11 pins at E) | KN Ch. 1 Thms 2.1, 8.1 | as in v1.0 |
| 5.1–5.3, 5.4 (Remark), 6.1–6.5 | Positive state programming; modelled discrepancy; every discrepancy limit; continuum realizations (Remark 5.4, `paper.tex` L882–L886); pairs; limit sets; qualitative content (Remark 6.5) | 5.1 **Kernel-verified**; 5.2, 5.4 (Remark), 6.2, 6.3, 6.5 (Remark) **Paper proof**; 5.3, 6.1, 6.4 **Lean-supported paper proof** | 5 pins in `Phase18Synthetic` at E | — | `phase18_programming.py` |
| 7.1–7.9 | Quadratic images (model case, $d\ge3$) | **Paper proof** (7.3, 7.9 Remarks) | none | GK91; KN Ch. 2 Thm 2.5 | `phase19_nonlinear.py` at P |
| 7.10–7.11 | Freezing in degree $r$; reduction to the mass | 7.10 **Paper proof**; 7.11 **Lean-supported paper proof** (via 4.3) | as 4.3 | — | `phase21_nonlinear.py` |
| 7.12–7.16 | Jumps; $q$-th derivative test ($q\ge3$); derivatives of $f_B$; margins; averaged isolation | 7.12, 7.14, 7.16 **Lean-supported paper proof**; 7.13 **External input** ($q\ge4$; $q=3$ is 7.6); 7.15 **Paper proof** | see `PowerSumPeeling.lean` table above | Lemma 7.6 ($q=3$); Titchmarsh Thm 5.13, p. 107 ($q\ge4$); KN Ch. 2 Thm 2.5 | `phase20_normality.py`, `phase21_nonlinear.py` |
| 7.17 | Uniform isolation fails ($p=3$, $d=4$, $r=3$, $H\ge6$) | **Paper proof**; **Finite certificate** | — | — | `phase21_nonlinear.py` ($H\in\{6,10,100,1000,4000\}$) |
| 7.18 | Small balls | **Lean-supported paper proof** (via 7.12, 7.16) | as 7.12, 7.16 | — | — |
| 7.19 | One order, every degree $r<d$ | **Lean-supported paper proof** | via 7.12, 7.14, 7.16, 4.3 | as 7.16 | — |
| 7.20 | Several orders; freezing threshold $J_1(L)=\max(L,\lceil L/s_1\rceil+\lceil L/d\rceil)$ (explicit proof of $r_*=1\iff T=\{X_{a_*}\}$) | **Lean-supported paper proof** | `dominant_loss_unique_top_coord`, `card_pow_diff_eq_le_divisors` | as 7.16; Lebesgue differentiation | `phase21_nonlinear.py`; `phase23_nonlinear_short_orbits.py` (weight-gap fixture $L=2,J=1,u=1$; full freezing window) |
| 7.21 | Effective rates for every $d\ge r+1$ (one order) | **Paper proof** | — | KN Ch. 2 Thm 2.5 | `phase22_short_orbits.py` ($\delta$ table) |
| 7.22 | $D_N(\xi^2)\ll(\log\log N)^{-3/2}$; $C(2,3,1,4)^{1,2,3}$ | **Paper proof** | — | — | — |
| 7.23 | Weighted averaged isolation for several orders, repaired explicit parameter order ($c,\kappa,\lambda,\mu_0,A,H_*,\epsilon_0$) | **Lean-supported paper proof** (peeling and divisor-bound steps only) | `dominant_loss_unique_top_coord` (R L372), `card_pow_diff_eq_le_divisors` (R L79) | Lemma 7.6 ($q=3$) and Titchmarsh Thm 5.13, p. 107 ($q\ge4$) with margins of 7.15 (via 7.16); divisor bound | `phase23_nonlinear_short_orbits.py`: tied-order residues $2,41,15,15,60\bmod81$; 5,042 regular-row bounds (illustrations only) |
| 7.24 | Rates for several orders: $(\log\log N)^{-d/(d-1)}$; $N^{-\eta_P}$ for a unique maximizing monomial of ordinary degree one | **Paper proof** | — | KN Ch. 2 Thm 2.5 | — |
| 8.1–8.5 | Infinite sums | 8.1 **Paper proof**; 8.2–8.5 **Lean-supported paper proof** | `stride_order`, `crt_period_count`, `hasSum_positive_rational_multiples` (E L15), `sharp_translation` | KN Ch. 1 Cor. 1.1, Thms 2.1, 6.2 | `phase19_grids.py` at P |
| 9.1–9.10 | Depth tight; barrier; no uniform cancellation; level filtration; sparse integer series; absorption; integer dilation (with Wall 1949 citation for converse); fixed-depth retirement; runs; fractional jumps | **Paper proof**, except 9.8 **Lean-supported paper proof** (via 2.6) | as 2.6 for 9.8 | Landau (9.6, 9.9), Hooley and Bambah–Chowla (9.9), Selberg–Delange (9.10), Wall (after 9.7, proved directly) | `phase21_nonlinear.py`, `phase22_nonlinear_boundary.py` |
| 9.11 | Long gaps between sums of two squares, $\limsup(\sigma_{n+1}-\sigma_n)/\log\sigma_n\ge390/449$ | **External input** | — | Dietmann–Elsholtz–Kalmynin–Konyagin–Maynard, **Theorem 1** (checked in accepted manuscript; Crossref/OUP metadata confirmed; paywalled OUP typeset PDF not visually opened) | — |
| 9.12 | $C(b,p,s,2)^2$ irrational for $s<(390/449)t\log b$, including every $s=1$ | **Paper proof** (using **External input** 9.11) | — | 9.11 | — |
| 9.13 | Innovation law, both residue classes of $p$ modulo 4 | **Paper proof** (using **External input**) | — | Selberg–Delange (Tenenbaum II.5); Landau | `phase23_nonlinear_short_orbits.py`: innovation counts for $n\le400$, $H=1$ (finite measurement only, not evidence for the limit law) |
| 9.14 | Aggregate denominator law | **Paper proof** | — | Landau; 7.18 | same script: 643 / 479 / 164 arrivals; 1,871 / 1,200 / 427 packets (finite measurement) |
| 9.15 | Packet lemma | **Paper proof** | — | — | same script: $q=81$, $b=2$ realizes all 32 words of length 5 (**Finite certificate** of example) |
| 9.16 | Eligible packets at density one, $d=r\ge2$ | **Paper proof** | — | — | — |
| 9.17 | The cube modulo 9 | **Paper proof** | — | — | same script (cubic residues) |
| 9.18 | Conditional cubic irrationality criterion (threshold $2/(3\log2)$) | **Paper proof**; **Conditional** | — | Ghidelli Thm 1.1 (shown insufficient) | — |
| 9.19 (Remark) | Finite measurements | — *(illustration outside the seven-label claim taxonomy)* | — | — | Finite measurements only (not evidence for asymptotic statements): `phase22_nonlinear_boundary.py`, `phase23_nonlinear_short_orbits.py` |
| §9.6 text | Cubic boundary: absorption conditional on density zero of sums of three cubes | **Conditional**; no claim | — | Wooley (2015); DHL (2006) | `phase22_nonlinear_boundary.py` |
| 10.1–10.4 | Questions | **Open** | — | — | — |

**Moved to Paper XII:** former all-prime polynomial normality and irrationality-exponent material (former Theorem F, Lemma 2.9, and §§9.1–9.12 of the 26 November draft). See the [Paper XII map](../12-all-prime-normality-exponents/VERIFICATION.md) and [CHANGES.md](CHANGES.md).

**Registry correspondence.**

- Theorems A–C, E and Sections 2–8 carry the v1.0 identifiers [SY-01](../../docs/results.md#sy-01), [SY-02](../../docs/results.md#sy-02), [SY-03](../../docs/results.md#sy-03), SY-06, SY-07, SY-11, SY-13, SY-16, SY-19, [OP-08](../../docs/results.md#op-08), [OP-09](../../docs/results.md#op-09) and [OP-14](../../docs/results.md#op-14).
- [GF-11](../../docs/results.md#gf-11) is Theorem 7.19. [GF-14](../../docs/results.md#gf-14) covers Proposition 7.17, Lemma 7.16, Theorems 7.18 and 7.20, Proposition 9.1 and Lemma 9.2. [GF-25](../../docs/results.md#gf-25) covers Lemma 2.7, Corollary 2.8 and Theorem 7.21. [GF-24](../../docs/results.md#gf-24) covers 9.3–9.10. ([GF-10](../../docs/results.md#gf-10) and [GF-15](../../docs/results.md#gf-15) moved to Paper XII.)
- The Phase 23 material (Lemma 7.23, Theorem 7.24, Theorems 9.11–9.13, Propositions 9.14, 9.16–9.18, Lemma 9.15) comes from [`notes/phase23/nonlinear-multivariate-and-denser-mu.md`](../../notes/phase23/nonlinear-multivariate-and-denser-mu.md) and is registered as [GF-33](../../docs/results.md#gf-33) (shared with Paper XII, which carries the all-prime $\mu=2$ constructions).

**Tracked files.** `NormalityChecker/Phase22Cores.lean` is tracked (`8ca4309`); the manuscript does not link it, so Lemma 9.7 and Proposition 9.4 keep the label **Paper proof**. All five finite-check scripts (`phase19_grids.py`, `phase20_normality.py`, `phase22_short_orbits.py`, `phase22_nonlinear_boundary.py`, `phase23_nonlinear_short_orbits.py`) are tracked and committed.

## Exact checks and Lean pin verification

- **Lean pins (re-verified 12 December 2026):** All 31 link occurrences — 20 `\lean` at E (3 in §2, 11 in §4, 5 in §§5–6, 1 in §8), 2 `\leanP` at P (§2), and 9 `\leanR` at R (§7) — representing **29 distinct targets** (since `PowerSumPeeling` L79 and L372 each appear twice) in `paper.tex` were resolved against `git show <commit>:NormalityChecker/<File>.lean`. Every cited line contains the exact named declaration (**31 / 31**). This checks declaration presence and line alignment, not semantic equivalence with the informal prose.
- **Finite-check scripts:** All five scripts ran cleanly (exit 0) on 3 December 2026; `python -B scripts/phase23_nonlinear_short_orbits.py` was rerun on 12 December 2026 (exit 0, `"All exact checks passed."`, matching every finite number cited in Remark 9.19 and §7.8–§9). These are finite certificates and finite measurements only, not proofs of asymptotic statements.
- **Structural check (12 December 2026):** 107 distinct labels, 97 distinct referenced targets across `\ref`, `\Cref`, and `\eqref` (0 undefined), 37 bibliography entries, 37 citations (0 missing, 0 unused, 0 duplicates), 0 occurrences of `??` in the extracted PDF text, and 0 occurrences of the 18 labels removed in the Paper XII split.

### Typesetting receipt (12 December 2026)

`paper.pdf` was deterministically double-built on `hail` (no WSL; TinyTeX TeX Live 2026 under `~/.TinyTeX/bin/x86_64-linux`) from `paper.tex`, `references.bib`, and `../common/` in two fresh disposable copies via `bash papers/build.sh 07-synthetic-expansions-v2` with `SOURCE_DATE_EPOCH=1795547923`, `FORCE_SOURCE_DATE=1`, and `TZ=UTC`. Both runs produced byte-identical PDFs.

| Check | Result |
|---|---|
| Pages | **49** (US Letter, 803,632 bytes) |
| Undefined references / citations | **0 / 0**; 0 occurrences of `??` in extracted PDF text |
| BibTeX warnings | **0** (37 entries, including `Wall49` and verified DOIs for `Hooley71`, `Wooley15`, `DHL06`) |
| Overfull boxes | **0** |
| Underfull boxes | 3, cosmetic |
| Byline | `Version 2.0 (preprint draft) · 12 December 2026 · candidate draft, not yet released` / `Release licence pending owner decision.` |
| SHA-256 of `paper.pdf` | `45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91` |
