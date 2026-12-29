# Phase 97 · Prior Art and Literature Audit

**Scope.** This note records the primary-source literature context for Phase 97 (`GF-703`–`GF-711`, `BA-376`–`BA-380`) across six areas: time-bounded Kolmogorov complexity and computational depth, total NP search and complexity reductions, effective normality and discrepancy, Fourier decay and metric transfer, Borel determinacy and inner model theory, and classical irrationality / Padé approximations. It separates standard definitions, previously published theorems, method-specific obstructions, and Phase 97's new claims. Cross-model review and automated verification are not independent human peer review; no external manuscript is promoted on the basis of an announcement alone.

---

## 1. Time-Bounded Description Complexity and Computational Depth (`GF-703`, `GF-704`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 (`GF-703`, `GF-704`) |
| --- | --- | --- |
| C. H. Bennett (1988), *Logical Depth and Physical Complexity*, in *The Universal Turing Machine: A Half-Century Survey* | Introduces logical depth: objects with short unrestricted descriptions whose reconstruction requires long computation time. | Phase 97 instantiates a concrete discrepancy-theoretic depth phenomenon on **one** computable absolutely normal real across three distinct computational scales ($a(1/2)$ fast, $1/16$ at $2^N$, $O(1)$ unclocked) and separates output-magnitude caps $B(N)$ from step budgets $t(N)$ on equal caps (`Phase97DepthBounds.lean`). |
| L. A. Levin (1984), *Randomness conservation inequalities; information and independence in mathematical theories*, Inform. and Control 61, 15–37 | Defines time-bounded complexity $Kt(x) = \min\{|p| + \log t : U(p) = x \text{ in } t \text{ steps}\}$. | `GF-703` and `GF-704` study hard-clock plain description cost $C_x^t(N,\varepsilon; B)$ for *naming any failing base* rather than printing a fixed string $x$, separating cap availability from clock depth across all four discrepancy scans. |
| L. Antunes, L. Fortnow, D. van Melkebeek, N. V. Vinodchandran (2006), *Computational depth: concept and applications*, Theor. Comput. Sci. 354(3), 391–404 | Studies sophistication and time-bounded depth hierarchies for strings and sequences. | `GF-704` proves a countable uniformly computable rate hierarchy under **one common polynomial output cap** $B(N) = (A+4)N^{32}$ and separates fair-coin prefix-complexity rate $1$ from cheap $B(N) = 2N$ failure. |

---

## 2. Total NP Search and Complexity Reductions (`GF-705`, `BA-376`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 (`GF-705`, `BA-376`) |
| --- | --- | --- |
| S. A. Cook (1971), *The complexity of theorem-proving procedures*, STOC 1971, 151–158; L. A. Levin (1973), *Universal sequential search problems*, Probl. Peredachi Inf. 9(3), 115–116 | Establishes NP-completeness and polynomial-time search-to-decision reductions for FNP relations. | `GF-705` uses direct prefix-completion search (`1` nonemptiness + `N+1` bit-extension queries, kernel-verified in `Phase97Complexity.lean`) without claiming NP-completeness of the base-search prefix language $L_x^{\mathrm{gap}}$ or reverse lower bounds from $\mathrm{P} \ne \mathrm{NP}$. |
| N. Megiddo, C. H. Papadimitriou (1991), *On total functions, existence theorems and computational complexity*, Theor. Comput. Sci. 81(2), 317–324 | Defines `TFNP` and proves that a polynomial-time search reduction from SAT search to a total search problem implies $\mathrm{NP} = \mathrm{coNP}$. | `GF-705` distinguishes partial unary availability (infinitely many feasible horizons giving $\mathrm{P} \ne \mathrm{NP}$ under resistance) from eventual availability (yielding a `TFNP` relation outside `FP`), while leaving unconditional $\mathrm{P}$ vs. $\mathrm{NP}$ and existence of a resistant poly-time real **Open**. |

---

## 3. Effective Normality and Discrepancy (`GF-703`, `GF-706`, `GF-708`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 |
| --- | --- | --- |
| L. Kuipers, H. Niederreiter (1974), *Uniform Distribution of Sequences*, Wiley | Standard definitions and basic inequalities for extreme discrepancy $D_N$, star discrepancy $D_N^\star$, and Erdős–Turán bounds. | `GF-705` and `Phase97Complexity.lean` prove the $2\delta$ circular perturbation stability of $D_N$ versus the $1/3$ wrap-around instability of $D_N^\star$ at $0 = 1$, eliminating Diophantine grid-separation hypotheses. |
| V. Becher, P. A. Heiber, T. A. Slaman (2013), *A polynomial-time algorithm for computing absolutely normal numbers*, Information and Computation 232, 1–9 | Constructs a polynomial-time computable absolutely normal number. | Does not decide whether any polynomial-time computable real satisfies positive-rate permutation resistance at $\varepsilon = 1/4$ (`BA-376`); Phase 97's three-rate (`GF-703`) and equal-cap (`GF-704`) witnesses are computable (not polynomial-time) diagonal constructions. |

---

## 4. Fourier Decay and First-Failure Fluctuations (`GF-707`, `GF-711`, `BA-380`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 |
| --- | --- | --- |
| H. Davenport, P. Erdős, W. J. LeVeque (1963), *On Weyl's criterion for uniform distribution*, Michigan Math. J. 10, 311–314; R. Lyons (1986), *The measure of non-normal sets*, Invent. Math. 83, 605–616 | Links Fourier decay of circle measures to almost-sure normality in fixed bases (Rajchman / log-decay criteria). | `GF-707` goes beyond fixed-base normality and beyond `GF-700`'s polynomial Fourier decay to transfer all six prefactor-level `GF-690` natural-order first-failure distribution laws all the way to the universal $\forall A > 0$, $T(H) \le e^{-A\sqrt{\log H}}$ envelope via an adaptive triangular-hat refinement. `GF-711` probes the fixed-$c$ critical $\beta = 1/2$ boundary ($c = 1.01$ singular witness vs. $\sqrt{2I(1/2)}$ full-cube obstruction). |

---

## 5. Borel Determinacy and Inner Model Theory (`GF-706`, `BA-377`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 |
| --- | --- | --- |
| D. A. Martin (1975), *Borel determinacy*, Annals of Mathematics 102(2), 363–371 | Proves every Borel Gale–Stewart game is determined in ZFC. | Used in `GF-706` solely to deduce a non-algorithmic Player I winning strategy in the subcritical perfect-information prefix game once measure-theoretic failure is established. |
| G. Goldberg, *A Canonical Model of Large Cardinals* (`CanonicalModel.pdf`); Berkeley Inner Model Theory Group (`DetCon.pdf`, `AI_statement.pdf`) | Unrefereed preprints / position statement on large-cardinal inner models, extendible cardinals, HOD hypothesis, and determinacy consistency. | Audited directly against live verified PDF downloads in [`notes/phase97/PrefixGame/BerkeleyAudit.md`](../PrefixGame/BerkeleyAudit.md): **zero direct dependencies** on any repository theorem (arithmetic/Borel absoluteness separates all repository claims from large-cardinal/HOD axioms; two manuscripts remain unrefereed preprints). |

---

## 6. Classical Irrationality, Padé Forms, and Coupled / Champernowne Frontiers (`GF-708`, `GF-709`, `GF-710`)

| Primary Source | Standard Definition / Result | Boundary vs. Phase 97 |
| --- | --- | --- |
| C. Hermite (1873), *Sur la fonction exponentielle*; K. Mahler (1932/1953) & R. Marcovecchio (2009), irrationality measures for $e$, $\pi$, $\ln 2$ | Classical Padé approximants for $e$ and effective irrationality measures for $\ln 2$ and $\pi$. | `GF-708` proves a self-contained all-denominator Wronskian bound $\|q e\| > (192(\ell(q)+2)(\ell(q)+3)q)^{-1} > 2^{-12}q^{-2}$ for all $q \ge 1$ to establish single-quality explosion past $N = 15$ for $e$ (alongside $N = 5$ for $\sqrt{2}, \varphi$ and $N = 69$ for $\ln 2$), while proving single-candidate Lucas-trace polynomial-time defeat below $1/2$ for every real quadratic irrational. Zero fixed-base normality conclusions or benchmark status changes follow. |

---

## 7. Unresolved Priority & Access Limitations

- Historical 1971–1991 journal articles (Cook 1971, Levin 1973/1984, Martin 1975, Megiddo–Papadimitriou 1991, Bennett 1988, Davenport–Erdős–LeVeque 1963) are cited for standard textbook definitions and frameworks; full paywalled PDFs were not retrieved during Phase 97.
- All three Berkeley PDFs (`CanonicalModel.pdf`, `DetCon.pdf`, `AI_statement.pdf`) and all `20/20` public alphaXiv records were retrieved live and hash-verified during Phase 97.
- Cross-model review and Lean kernel verification are not independent human peer review.
