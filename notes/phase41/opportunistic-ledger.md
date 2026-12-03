# Phase 41 Opportunistic Discovery Ledger (§2.4)

Standing ledger of mathematical opportunities, new research branches, and cross-applications discovered during Phase 41 outside the initial assigned targets.
**Cross-provider AI review is not independent human peer review.**

## Opportunity Q1 (Coordinator-initiated Wildcard Track Q) — Sparse Quadratic-Exponent $q$-Series Residue Automata, Ramanujan False Theta Functions & Universal Finite-Order Normality

- **What was observed:** Phase 40 (`GF-238`) revealed that dividing sparse quadratic-exponent $q$-series ($D\mathcal{E}$, $D\mathcal{E}^3$) by an integer $d$ coprime to $b$ produces exact finite-state residue automata whose stationary distributions are governed by quadratic Gauss/character sums modulo $d$.
- **Why it appears mathematically interesting:** The same sparse quadratic-exponent geometry governs **Ramanujan's false theta functions** ($\Psi(q) = \sum_{n \ge 0} (-1)^n q^{n(n+1)/2}$, Rogers–Fine pentagonal false theta), **Jacobi's $\psi(1/b)$ and $\phi(-1/b)$**, and **coupled pairs** evaluated at the same $q = 1/b$, raising the fundamental question of whether finite-order normality has a universal ceiling inside quadratic-exponent automata.
- **Outcome in Phase 41 (`GF-254`, `GF-255`, `GF-257`, `BA-124`, `ArithmeticSynthesis.lean`):**
  - Proved an exact finite oriented residue-automaton procedure computing every word frequency and establishing $\operatorname{Dim}_{FS} = 0$ for integral quadratic-exponent $q$-series with quasipolynomial coefficients.
  - Proved the **kernel-verified sharp denominator bound $b^k \le d + 1$** (`BA-124`), attained at $d = b^k - 1$.
  - Proved **there is no universal ceiling on finite-order normality:** rational scalings of dilations of Jacobi's $\phi$ realize **every exact normality order $k \ge 1$** with $\operatorname{Dim}_{FS} = 0$ (explicit binary order-2 witness $\phi(-2^{-4})/5$ with discrepancy $2/5$; Wave III explicit binary order-3 witness $\phi(-2^{-4})/15$).
  - Proved exact same-$q$ coupled joint laws for triangular and Rogers–Fine pentagonal false thetas (pair law $(2,3,1,2)/8$, rectangle discrepancy $9/16$, kernel-verified finite tables) and for the $q = 1/2$ Euler-derivative / false-theta pair (rectangle discrepancy $5/9$, positive one-digit mutual information).
- **Disposition:** Opened as **Standalone Manuscript Candidate I** in `papers/CANDIDATES.md`.

## Opportunity Q2 (Emerged from Stage 0 Cap-Two Dual Audits) — Unpaired Cap-$M$ Continued-Fraction Fourier Decay via $\mu * \mu$

- **What was observed:** Both `S0-CapTwo-Sol` and `S0-CapTwo-CrossApp-Sonnet` independently noticed while verifying Li's Theorem 1.5 (`arXiv:1811.06484 v2`) on the paired-digit generators (`11`, `22`) that replacing the one-step measure $\mu$ by its two-step convolution $\mu * \mu$ (a 4-branch / $M^2$-branch walk in $\mathrm{SL}_2(\mathbb{R})$) removes the determinant-$-1$ obstacle without requiring paired digits!
- **Outcome in Phase 41 (`GF-262`, `W3-Exploitation-Astra`):** Proved direction-uniform Fourier decay and Track N prescribed-window computable real closed fields for **unpaired** Bernoulli continued-fraction digits on **every** bounded alphabet $A \subset \mathbb{Z}_{\ge 1}$ with at least two positive-weight digits (External input: Li Theorem 1.5, non-effective).
- **Next question (Phase 42 `P42-13`):** Human specialist verification of Li's hypotheses for the cap-two measure and pursuit of an effective version of Theorem 1.5.

## Opportunity Q3 (Emerged from §7.1 Cross-Application Matrix) — Prime-Band Cancellation & Positive Partitions for Previously Untouched Classical Benchmarks `BC-24` ($L(1,\chi_{-3})$) and `BC-25` ($L(1,\chi_8)$)

- **What was observed:** `S0-CapTwo-CrossApp-Sonnet`'s cross-application matrix spotted that 12 classical benchmark constants had empty `registry_ids`, and that `BC-24`, `BC-25`, and `BC-10` ($\ln 3$) admit explicit rational-coefficient series amenable to `W1-A-Astra`'s subpower bank and `W1-GH-Astra`'s prime-band cancellation.
- **Outcome in Phase 41 (`GF-245`, `GF-251`, `W3-Exploitation-Astra`):** Cancelled native prime bands via addition formulas to cut $\log \operatorname{den}$ outside $\{2,3,7\}$ from $X + o(X)$ down to **$X/3 + o(X)$** for both `BC-24` and `BC-25` (506 polar congruences certified from $p = 5$), and established native radix-6 partitions with $N^{1+o(1)}$ deadline for `BC-10` and `BC-25` plus positive dissections for `BC-24`, `BC-25`, and `BC-11` ($\ln 10$).
- **Next question (Phase 42 `P42-1`, `P42-2`, `P42-6`):** Apply the same addition-formula cancellation to `BC-23` ($\pi/4$) and `BC-26` ($L(1,\chi_{12})$), and test unsplit native dyadic partitions for `BC-10` and `BC-25` and paired-term partitions for `BC-13` ($\arctan(1/2)$).

## Opportunity Q4 (Emerged from Track K Euler-Derivative Automata) — Exact Irrational Binary Digit Frequency in Linear Combinations of Euler Derivatives

- **What was observed:** While classifying arbitrary odd denominators and linear combinations of Euler derivatives `P(D)F(1/b)/d`, `W1-KL-Astra` discovered that mixing distinct quadratic schedules (`DE` pentagonal vs `D(E³)` triangular) yields overlapping gap ratios controlled by $\sqrt{3}$.
- **Outcome in Phase 41 (`GF-256`, `W1-KL-Astra`):** Proved that for $Y = (D\mathcal{E} + D(\mathcal{E}^3))(1/2)/3 < 0$, the binary one-frequency of $\{Y\}$ equals the **exact irrational number $5/12 + \sqrt{3}/72$** (and $|Y|$ has exact binary one-frequency $7/12 - \sqrt{3}/72$), replayed in exact $\mathbb{Q}(\sqrt{3})$ integer/Fraction arithmetic with zero floats.
- **Next question (Phase 42 `P42-9`):** Classify higher algebraic degrees of exact digit frequencies obtainable from finite linear combinations of $q$-series with distinct quadratic exponent leading coefficients.
