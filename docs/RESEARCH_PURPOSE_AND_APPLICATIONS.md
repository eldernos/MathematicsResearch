# Research Purpose, Applications, and Scope

This document explains why this repository exists, what mathematical questions and standing objectives it pursues, what proven and finite computational applications it supports, what it explicitly does **not** claim, and how different readers can use its proofs, formal library, and exact-arithmetic tools. It complements — without duplicating — the [Guide for newcomers](guide-newcomers.md), the [Guide for mathematicians](guide-mathematicians.md), and the [Guide for Lean reviewers](guide-formal-review.md).

---

## 1. Why This Research Exists

Almost every real number is normal in every integer base (Borel, 1909), yet for virtually every classical mathematical constant — including $\ln 2$, $\pi$, $e$, $\sqrt{2}$, $\varphi$, $\zeta(3)$, and the Erdős–Borwein constant $E$ — not even simple normality or an upper discrepancy bound $D^+ < 1$ is known in any integer base. As of 14 December 2026 the Erdős–Borwein constant is a partial exception: using Stefan Ringer's preprint (Hexagon 2612.01141v1) as an external input, $E(2)$ is not simply normal in any base $2^\ell$ (`CC-51`, `CC-52`), while normality in other bases remains unknown.

The core scientific purpose of this program is twofold:

1. **Extend the boundary of provable digit-distribution theorems** for explicit arithmetic constants and structured families (Stoneham numbers and their polynomials/products, localized polylogarithms, arithmetic generating functions, dense and sparse Lambert series, modular/theta values, reciprocal spectra, and computable badly approximable normal numbers).
2. **Map the exact mathematical architecture of what stops existing methods** on classical targets — turning vague intuitions about why $\ln 2$, $\pi$, $\sqrt{2}$, or $E$ resist proof into sharp, countermodel-certified mathematical barrier theorems and distributional-constraint syntheses.

---

## 2. The Four Standing Research Objectives

As codified in [docs/research-objectives.md](research-objectives.md), the repository treats four distinct outcomes as independently valuable:

1. **Establish normality:** full normality, simple normality, exact digit or word frequencies, joint uniformity, and effective discrepancy rates for explicit constants and families.
2. **Establish nonnormality:** simple nonnormality, disjunctive nonnormality (every finite word occurs, yet the number is not normal), membership in the maximal-discrepancy class $K_b$ ($D_N \to 1$), and exact digit-frequency biases.
3. **Quantify digit distributions:** exact asymptotic discrepancy, sharp gap orders for $1 - D_N$, limit measures, prescribed discrepancy spectra, and nontrivial bounds $D^+ < 1$ or $D^- > 0$.
4. **Establish rigorous mathematical limitations:** exact barrier theorems, sharpness countermodels, excluded proof architectures, and computability/undecidability obstructions isolating the precise analytic or arithmetic input needed next.

---

## 3. What the Benchmarks Actually Measure

Progress is tracked mechanically against a permanent, non-moving benchmark suite ([docs/benchmarks/SCHEMA.md](benchmarks/SCHEMA.md), [docs/benchmarks/progress.md](benchmarks/progress.md)):

- **50 fixed classical constants (`BC-01`–`BC-50`):** permanently partitioned into **8 pre-program control constants** (settled in published literature or directly by explicit lacunary 0–1 digits before this program: $\Theta_3(1/2)$, $\Theta_3(1/2)^2$, $L_{\chi_4}(2)$, Kempner–Fredholm, Liouville, Champernowne, Copeland–Erdős, and $\alpha(2, 3)$) and **42 initially unresolved targets** (including $\sqrt{2}, \pi, \ln 2, e, \zeta(3), E_2, E_2^2, E_2^3, E_2^4, P_2, E, E_{\mathrm{odd}}, E_+, \alpha(2, 3)\alpha(2, 5)$). Constants are never added, removed, replaced, or renumbered.
- **27 arithmetic families (`BF-01`–`BF-27`):** tracking progress across structured parametric families alongside the open frontier of each family.
- **Strict promotion rule:** A benchmark status changes **only** when a registered repository proof or named published theorem establishes that property — never from finite digit statistics, heuristics, unrefereed preprints, or cross-model AI reviews.

---

## 4. Provenance: What Is New vs. Classical or External

Priority across the repository is explicitly **provisional** pending independent human specialist review and formal MathSciNet/zbMATH database searches. Classical foundations and external work are credited directly in the registry and manuscript ledgers:

- **Classical and external foundations:** Borel (1909), Champernowne (1933), Copeland–Erdős (1946), Erdős (1948), Stoneham (1973), Kaufman (1980, non-constructive Rajchman measures on $F_M$ for $\dim_H(F_M) > 2/3$, reaching $M \ge 3$), Bailey–Crandall (2001, 2002), Queffélec–Ramaré (2003, lowering the non-constructive cap to $\dim_H > 1/2$, reaching $M = 2$), Bailey–Borwein–Crandall–Pomerance (2004), Adamczewski–Bugeaud (2007), Bugeaud–Evertse (2008), Marcovecchio (2009), Iwaniec (1980, $\beta$-sieve), and recent external/public developments including **Captain Sude (Sept 2026)** (external Lean 4 base-2 disjunctivity of $E(2)$), **Mira Cult (Oct–Nov 2026)** (public notes on polynomial Stoneham normality and $E(2)$ short-window word density), **Tao–Teräväinen (`arXiv:2512.01739v2`)** (strictly isolated as an unrefereed preprint external input), and **Ralf Stephan (`arXiv:2610.21899`)** (Lean-verified refutation of Isaac's Condition (TU) for $\sqrt{s}$).
- **Principal repository contributions (provisional novelty):**
  - Kernel-verified polynomial normality and joint uniformity of Stoneham numbers and localized polylogarithms (`ST-11`, `LS-01`, `MW-01`), cyclotomic resonance tests (`CR-01`), sharp translation and addition discrepancy spectra (`SY-04`, `OP-01`), and the valuation-weighted normality switch (`SY-02`).
  - Dense arithmetic Lambert classifications, including kernel-verified base-2 and base-$2^s$ disjunctivity of $E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)$ (`GF-57`), kernel-verified base-256 simple nonnormality of $E_+(8)$ (`GF-66`), double-sided $0 < D^- \le D^+ < 1$ for $E_+(2^k)$ ($k \ge 16$, `GF-69`), and moving-window/single-source optimal disjunctivity rates (`GF-64`, `GF-65`, `GF-69`).
  - Quantitative digit bounds and exact barriers for modular/theta constants (including the unconditional $\beta$-sieve lower binary digit frequency $c_* > 0.114825295084$ for Euler's square $E_2^2$, `GF-74`), complete reciprocal discrepancy spectra $A_{\mathrm{conv}}(b) = [0, 1]$ (`GF-45`), kernel-verified exact reciprocal Stoneham prime-power eventual periodicity (`GF-67`), kernel-verified Pell–Ostrowski doubling dynamics (`GF-68`), decoupled translate-robust Rukhadze–Hata bounds for $\ln 2$ (`GF-72`), computable badly approximable algebraic-function normality caps (`GF-63`, `GF-70`), and distributional constraint synthesis & barrier atlases (Phase 29).

---

## 5. Proven Mathematical Applications and Finite Computational Tools

Following the four-tier discipline established in `GF-75` ([notes/phase28/applications-and-demonstrations.md](../notes/phase28/applications-and-demonstrations.md)):

### Tier 1 — Proven Mathematical Applications
- **Deterministic quadrature via Koksma and Koksma–Hlawka inequalities:** Effective scalar discrepancy bounds (`ST-28`, `SY-16`, `GF-33`) translate directly into rigorous 1D bounded-variation integration guarantees. Genuine multidimensional quadrature requires proved **joint** box uniformity (`ST-05`, `ST-11`, `LS-09`, `OP-18`) — marginal normality alone fails on the diagonal.
- **Ground-truth benchmark corpus for randomness diagnostics:** Proved normal, simply normal nonnormal, disjunctive nonnormal, maximal-$K_2$, strictly intermediate, oscillating, prescribed-reciprocal, infinite-support singular, and positive-uniform-component sequences provide mathematically certified test cases for statistical randomness suites — documented in [docs/benchmarks/diagnostic-corpus.md](benchmarks/diagnostic-corpus.md).
- **Reusable Lean 4 formal-verification infrastructure:** Self-contained, kernel-checked Lean 4 modules for carry arithmetic, NAF signed weights, carry gauges, word planting, extreme discrepancy geometry, Toeplitz/Hankel prime-local determinant valuations, finite-ring Hensel lifting, Pell–Ostrowski dynamics, modular-hyperbola bijections, transfer-operator certificates, and rational LP Farkas dual soundness — catalogued in [notes/phase29/reusable-lean-library.md](../notes/phase29/reusable-lean-library.md).

### Tier 2 — Demonstrated Finite Computational Tools
- **Certified constant computation (`scripts/phase28_applications_demo.py`):** Exact zero-float integer/rational interval enclosures for 100-, 500-, and 2,000-bit evaluations of $\ln 2$, $\pi$, $1/\alpha(2, 3)$, and $C_{3,2}$ across 15 independent solver routes, serving as reproducible arithmetic cross-checks.
- **Empirical quadrature benchmarks (honest comparison):** At $N = 2048$ on smooth integrands, classical Gray-code Sobol and Halton sequences substantially outperform binary Stoneham orbits (`0.000244` / `0.000166` vs. `0.002335` / `0.005329` in 1D / 2D). The Stoneham niche is **not** beating Sobol/Halton in raw QMC convergence speed, but providing an arithmetically specified constant whose radix-shift samples carry direct rigorous enclosures.
- **Scoped toy cryptographic distinguisher models (Phase 29 Track E3):** Strictly bounded-seed algebraic/modular toy distinguisher analyses demonstrating how exact carry/word-frequency barriers operate on finite algebraic generators without making claims about real-world cryptographic primitives.

### Tier 3 — Plausible Untested Directions
- Upstream extraction of general Lean 4 components (carry-sum identities, NAF representations, prime-local matrix rank-valuation bounds, rational Farkas LP certificates) into Mathlib-idiomatic packages.
- Effective multidimensional discrepancy rates for Stoneham tuples $(\alpha(b, c), \alpha(b, c)^2)$ via uniform character-height bounds.
- Streaming / random-access certified digit generators for selected arithmetic expansions.

---

## 6. What This Research Explicitly Does NOT Claim

To avoid misinterpretation, the repository enforces the following hard negative boundaries:

1. **Normality does NOT imply cryptographic security or PRNG quality.** Normality is an asymptotic limiting-frequency property of an infinite deterministic sequence. It guarantees neither unpredictability, nor computational indistinguishability, nor key-recovery hardness, nor safe use as a CSPRNG (for example, Champernowne's constant is normal yet trivially predictable).
2. **Classical digit questions.** The normality questions for $\ln 2$, $\pi$, $e$, $\sqrt{2}$ and $\varphi$ in integer bases remain open. The ordinary, odd-index and plus-denominator Lambert sums at parameter 2 each have positive limiting frequencies for all binary words, an excess of zeros and a strict upper discrepancy bound. See [CC-51](results.md#cc-51), [CC-52](results.md#cc-52) and [GF-134](results.md#gf-134) for their distinct hypotheses and credit.
3. **Finite computations never establish asymptotic properties.** Every `[finite]` or `[bench]` output certifies only the explicitly named finite prefix or finite parameter set. As [docs/benchmarks/diagnostic-corpus.md](benchmarks/diagnostic-corpus.md) illustrates, a finite prefix can pass standard statistical tests while converging to $D_N \to 1$, and a genuinely normal sequence can fail a finite chi-square test.
4. **Cross-model AI review is NOT independent human peer review.** Automated and cross-provider AI reviews catch real mathematical and coding defects, but they do not replace human specialist refereeing or formal historical priority verification.

---

## 7. How Different Readers Should Use This Repository

| Reader profile | Recommended entry points |
| --- | --- |
| **Pure mathematician checking a specific theorem** | [Guide for mathematicians](guide-mathematicians.md) · [Curated result index](results.md) · [Detailed survey](survey.md) · `VERIFICATION.md` and `LEDGER.md` inside each manuscript in [papers/](../papers/README.md) |
| **Specialist looking for concrete open problems** | [Open problems](open-problems.md) · [50-constant benchmark progress](benchmarks/progress.md) · Five standalone challenge packets in [notes/phase29/challenge-packets/](../notes/phase29/challenge-packets/) |
| **Lean 4 formalizer or auditor** | [Guide for Lean reviewers](guide-formal-review.md) · [Declaration directory](theorems.md) · [Reusable Lean 4 library map](../notes/phase29/reusable-lean-library.md) · [Audit.lean](../Audit.lean) |
| **Randomness-test / QMC practitioner** | [Certified diagnostic corpus](benchmarks/diagnostic-corpus.md) · [Applications & demonstrations](../notes/phase28/applications-and-demonstrations.md) · `python -B scripts/phase28_applications_demo.py` |
| **Newcomer to normal numbers** | [Guide for newcomers](guide-newcomers.md) · [How the results fit together](framework.md) |

---

## 8. Research Process, Verification, and Governance

The project uses a transparent AI-assisted workflow directed by the repository owner ([docs/attribution.md](attribution.md)):

- **Strict evidence separation:** Every registered result carries exactly one evidence label (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, or `Open`).
- **Mechanical verification:** The Lean 4 library (pinned to `v4.36.0`) is compiled, axiom-audited (`propext`, `Classical.choice`, `Quot.sound` only), independently replayed through `leanchecker`, and cross-checked against the declaration manifest. Python proof-support scripts enforce exact integer/rational arithmetic (`Fraction`, outward-rounded integer enclosures) with zero floating-point leakage in certified zones, verified by AST audits and `unittest`.
- **Immutable archives and owner gates:** Archived manuscript releases (`papers/01`–`10`, `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml`, `docs/registry/papers.toml`) are never modified retroactively. Branch merges to `main`, manuscript releases, and any external submission or researcher contact occur strictly under explicit owner authorization.
