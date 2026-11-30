# Challenge Packet 03 — Pell–Ostrowski Return Frequencies for $\sqrt{2}$ (and Breaking $D^+(\sqrt{2}; 2) = 1$)

**Audience:** Combinatorics on words, Diophantine dynamics, numeration systems (Ostrowski/transducers), and algebraic number theory\
**Repository Anchors:** `CC-04`, `CC-07`, `GF-40`, `GF-47`, `GF-58`, `GF-62`, `GF-68`, `GF-73`\
**Target Difficulty:** Classical algebraic-normality frontier (`BC-01`) reduced cleanly to a concrete, kernel-verified symbolic-dynamical return problem\

---

## 1. Self-Contained Notation & Exact Open Problem

Let $(P_j)_{j \ge 0}$ be the Pell sequence $P_0 = 0$, $P_1 = 1$, $P_{j+1} = 2 P_j + P_{j-1}$ ($1, 2, 5, 12, 29, 70, \dots$). Every integer $M \ge 1$ has a unique **canonical Pell–Ostrowski representation**
$$M = \sum_{j \ge 1} c_j(M)\, P_j, \qquad c_j \in \{0, 1, 2\}, \qquad c_1 \in \{0, 1\}, \qquad (c_j = 2 \implies c_{j-1} = 0).$$
Define the **1-based least nonzero Pell–Ostrowski index**
$$k_{\mathrm{Pell}}(M) := \min\{j \ge 1 : c_j(M) \ne 0\}.$$
For $x \in \mathbb{R}$, write $D_N(x; 2)$ for the extreme interval discrepancy of $(\{2^n x\})_{0 \le n < N}$ on $\mathbb{T}$, $D^+(x; 2) := \limsup_N D_N(x; 2)$, $\chi_N(x) := \#\{1 \le m < N : d_m(x; 2) \ne d_{m+1}(x; 2)\}$ for adjacent binary digit transitions, and $\sigma_1(x; N)$ for the minimal signed-binary weight among $\{0, \pm 1\}$ expansions of $x$ up to $2^{-N}$.

In `NormalityChecker/PellOstrowskiOrbit.lean` (`GF-68`, **kernel-verified in Lean 4 with zero external inputs**), we prove the sharp ground-index equivalence (`sqrtTwo_discrepancy_iff_ground_density` / `sqrtTwo_discrepancy_iff_k_one`):
$$D^+(\sqrt{2}; 2) < 1 \iff \liminf_{N \to \infty} \frac{1}{N} \#\bigl\{0 \le n < N : k_{\mathrm{Pell}}(2^n) = 1\bigr\} > 0.$$
Moreover, the doubling dynamics $k_{\mathrm{Pell}}(2^n) \mapsto k_{\mathrm{Pell}}(2^{n+1})$ obey **kernel-verified exact laws** (`GF-68`):
- Whenever $k_{\mathrm{Pell}}(M) \ge 3$, $k_{\mathrm{Pell}}(2M) \in \{k - 2, k\}$ (strictly $k - 2$ if $c_k = 2$); whenever $k_{\mathrm{Pell}}(M) = 2$, $k_{\mathrm{Pell}}(2M) \in \{1, 2\}$ (strictly $1$ if $c_2 = 2$).
- No trajectory can dwell at any fixed $k \ge 2$ for more than **3 consecutive doublings** (`pell_doubling_max_dwell_three`).
- **Upward jumps occur exclusively from the ground state $k_{\mathrm{Pell}} = 1$**, and have unbounded heights when the starting positive integer is free. On the prescribed orbit the verified transition $64\mapsto128$ has height $1\to5$.

Writing $0 = n_0 < n_1 < n_2 < \cdots$ for the return times to $k_{\mathrm{Pell}}(2^{n_r}) = 1$ and $J_r := k_{\mathrm{Pell}}(2^{n_r + 1})$ for the jump height launched from $n_r$, every excursion lasts $\Theta(J_r)$ steps, so $D^+(\sqrt{2}; 2) < 1$ holds **if and only if the empirical mean excursion height stays bounded**:
$$\limsup_{R \to \infty} \frac{1}{R} \sum_{r = 0}^{R - 1} k_{\mathrm{Pell}}(2^{n_r + 1}) < \infty.$$

> **Primary Open Problem 3A (`Open`):** Prove that the doubling orbit of $1$ in Pell–Ostrowski numeration has **positive lower return density to $k_{\mathrm{Pell}}(2^n) = 1$** (equivalently, bounded mean excursion height $\frac{1}{R}\sum_{r < R} k_{\mathrm{Pell}}(2^{n_r+1}) = O(1)$), establishing $D^+(\sqrt{2}; 2) < 1$ and $\chi_N(\sqrt{2}) \gg N$.
>
> **Sharp Intermediate Milestone 3B (`Open`):** Break Bugeaud–Evertse (2008)'s polylogarithmic transition floor $\chi_N(\sqrt{2}) \gg (\log N)^{3/2}(\log\log N)^{-1/2}$ — e.g., prove $\chi_N(\sqrt{2}) \gg N^\eta$ (or $\#\{n < N : k_{\mathrm{Pell}}(2^n) = 1\} \gg N^\eta$) for some $\eta > 0$ (even $\eta = 1/2$ directly on $\sqrt{2}$, not merely on non-$\mathbb{Z}[1/2]$-integral scalings $a\sqrt{2}/q$).

---

## 2. Sharpest Proved Results & Barriers in This Repository

| Result & Registry ID | Statement | Evidence Label |
|---|---|---|
| **Kernel-verified Pell–Ostrowski core (`GF-68`)** | `NormalityChecker/PellOstrowskiOrbit.lean` (1,816 lines, 53 public thms, `leanchecker`-replayed, zero external inputs): unique representation (`pellRep_exists`, `pellRep_unique`), exact binary parity readout (`pell_bit_readout`), same-shift transition cutoff $k_{\mathrm{Pell}} \le 2$ (`pell_same_shift_transition_cutoff`), sharp $k_{\mathrm{Pell}} = 1$ equivalence (`sqrtTwo_discrepancy_iff_ground_density`), and exact descent/dwell-3/jump laws (`pell_doubling_descent_ge_three`, `pell_doubling_max_dwell_three`, `pell_doubling_unbounded_jump_from_one`). | `Kernel-verified` |
| **$\mathbb{Q}(\sqrt{D})$ normality equivalence (`GF-58` #7)** | `NormalityChecker/ExpansionArchitecture.lean`: `quadratic_field_all_irrationals_equiv` and `pell_zpow_normal_iff` prove full normality is invariant across all irrationals in $\mathbb{Q}(\sqrt{D})$ — **strictly contrasted** with `GF-62`/`GF-73` proving $D^+$, $\chi_N$, and $\sigma_1$ are NOT rational-affine invariant. | `Kernel-verified` (normality) + `Paper proof` (non-invariance) |
| **Universal 7-carry doubling transducer & $\sqrt{3}/\varphi$ sharpenings (`GF-73` E3)** | Multiplication by $2$ across **every** Ostrowski system uses a universal 7-element carry set; exact 12-state / 25-edge / $(9, 6)$-bimachine for $\sqrt{2}$ (proving neither one-pass direction is sequential), plus NEW sharpenings $D^+(\sqrt{3}; 2) < 1 \iff \underline{d}\{k_{\{\sqrt{3}\}}(2^n) = 1\} > 0$ and $D^+(\varphi; 2) < 1 \iff \underline{d}\{k_{\mathrm{Zeck}}(2^n) = 2\} > 0$ (sharpening `CC-07`). | `Paper proof` + `Finite certificate` |
| **Exact transition–weight sandwich (`GF-73` E5.1)** | For every irrational $x$ and all $N \ge 1$, $\sigma_1(x; N) \le \chi_N(x) \le 2\,\sigma_1(x; N)$ with zero additive constant. | `Paper proof` |
| **Wieferich dichotomy for rational scalings $a\sqrt{2}/q$ (`GF-73` E1) & piecewise grid-switching (`GF-73` E2)** | Non-Wieferich maximum $\max_{P^+(q) \notin \mathcal{W}_2} c(2a^2/q^2) = 5/14$ ($5\sqrt{2}/21 \implies \sqrt{5/7}\sqrt{N}$); Wieferich breakout $71/182$ at $q = 1093, a = 10413$ ($10413\sqrt{2}/1093 \implies \sqrt{71/91}\sqrt{N}$). Exact equivalence $\sigma_1(x; N)/B_q - 1 \le \sigma_1^{\mathrm{pw}}(\Gamma_q; x/q, N) \le \sigma_1(x; N)$ isolates **piecewise grid switching** as the exact barrier preventing transfer to $\sqrt{2}$. | `Paper proof` + `Finite certificate` |

**External Literature Context (explicitly labeled):** Published baseline for $\sqrt{2}$ itself remains BBCP (2004, $\gg \sqrt{N}$ ones, a sublinear lower bound), Adamczewski–Bugeaud (2007, $p(n)/n \to \infty$), Bugeaud–Evertse (2008, $\chi_N \gg (\log N)^{3/2}(\log\log N)^{-1/2}$), and Vandehey (2018). Two recent **unrefereed preprints (`External input`, not independently replayed here)** by Ralf Stephan clarify the boundary:
- **R. Stephan, `arXiv:2610.21899` (Oct 2026, unrefereed preprint, `External input`):** *"Isaac's Condition (TU) is false"* — refutes Richard Isaac (2006)'s reduction of base-2 simple normality of $\sqrt{s}$ ($s$ nonsquare) to "Condition (TU)" (tail-only dependence of the upper binary-1 frequency of $\sqrt{\nu}$), proving Condition (TU) fails even along the full sequence (claims Lean 4 verification).
- **R. Stephan, `arXiv:2610.30937` (Oct 2026, unrefereed preprint, `External input`):** claims block complexity $p(n, \xi, b)/(n(\log n)^\eta)$ unbounded for $\eta < 1/4$ (lifting $1/11 \to 1/4$), which still yields zero improvement on $\chi_N(\sqrt{2})$ or $D^+(\sqrt{2}; 2) < 1$.

---

## 3. Exact Missing Mathematical Input

In Pell–Ostrowski coordinates, every jump $J_r = k_{\mathrm{Pell}}(2^{n_r + 1})$ is one plus the number of initial low-order zero digits produced when doubling the ground-state representation $2^{n_r}$ (i.e., the deepest Pell number $P_J$ such that the low-order carry propagation cancels every Pell digit $c_1, \dots, c_{J-1}$ simultaneously). **The narrowest missing mathematical input is:**

> **Target estimate (open).** Write $H_r=k_{\rm Pell}(2^{n_r+1})$ and $F_R(h)=R^{-1}\#\{0\le r<R:H_r\ge h\}$. The exact requirement is $\sup_{R\ge1}\sum_{h\ge1}F_R(h)<\infty$, by the finite tail-sum identity. A sufficient estimate is $F_R(h)\le\varepsilon(h)$ for **every** $R\ge R_0$ and $h\ge1$, with $\sum_h\varepsilon(h)<\infty$. Uniform integrability, $\lim_{K\to\infty}\limsup_{R\to\infty}R^{-1}\sum_{r<R}H_r\mathbf1_{H_r>K}=0$, also suffices. Either sufficient condition is stronger than bounded means.
>
> A bound on $\limsup_{R\to\infty}F_R(h)$ separately for each $h$ allows mass to escape to increasing heights. For instance, take height 1 except at $r=j^2$, where it is $1+j$. Each fixed tail above 1 tends to zero, yet these means tend to $3/2$ and the family fails uniform integrability. Replacing $j$ by $j^2$ makes the means diverge. Neither sequence is asserted to be a Pell orbit.
>
> Equivalently one can bound the mean signed logarithmic deficit of the actual integer norm defects. GF-73 Theorem E2.4 supplies the alternative piecewise-grid switching criterion for an odd $q\ge3$. [Integer product criterion](../../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1) · [Phase 31 fixed-orbit restrictions](../../phase31/classical-innovation-frontiers.md#fixed-orbit-norm-products-and-height-tails)

---

## 4. Explicit Countermodels & Dead Ends to Avoid

1. **Rational-scaling squaring bounds ($a\sqrt{2}/q$, including Wieferich $71/182$) DO NOT transfer to $\sqrt{2}$ (`GF-62`, `GF-73` E2):** `GF-73` Countermodels A–D construct explicit irrationals $x \in K_2$ with $\sigma_1(x; N) = O(\log N)$ (exact $1 - D_N(x_C; 2) = \Theta((\log N)^2/N)$) while simultaneously achieving **linear** $\sigma_1(x/q_i - j/q_i; N) \gg N$ at every grid translate! Without bounding **piecewise grid switching** between distinct torsion orbits, scaling $\sqrt{2} \mapsto a\sqrt{2}/q$ is completely blind to $D^+(\sqrt{2}; 2)$.
2. **$p$-adic polynomial forcing fails identically on all algebraic integers `BC-01`…`BC-07` (`GF-62` Thm 4.3):** Because $(\sqrt{2})^2 = 2 \in \mathbb{Z}[1/2]$, squaring produces zero non-dyadic residue forcing on $\sqrt{2}$ or $1/\sqrt{2}$ (likewise $2^{1/3}$ and $2^{-1/3}$).
3. **Isaac's Condition (TU) route is dead (`arXiv:2610.21899`, unrefereed preprint):** Do not attempt to prove base-2 simple normality of $\sqrt{2}$ by establishing Condition (TU), which Stephan refutes even along the full sequence.
4. **Arcsine / Chebyshev–Padé Hankel perturbations (`GF-62`, `GF-73` E4):** Every Christoffel, Uvarov, Geronimus, shifted-$\sqrt{2}$, and coupled $(\sqrt{2}, \sqrt{3})$ Hankel matrix has fixed finite denominator primes and obeys the Structured Norm-Form Padé Barrier ($\gcd(P_r, Q_r) = g^{2r} 2^{\varepsilon_2 r}$: Pell collapse at $d_{\mathrm{red}} = 1$, height degradation at $d_{\mathrm{red}} > 1$).
5. **Naive one-pass sequential transducers (`GF-73` E3):** Doubling in Pell–Ostrowski numeration is provably **neither** left-to-right nor right-to-left sequential (requires a 2-pass $(9, 6)$-bimachine), and the finite-state chain alone does not imply mixing of the deterministic orbit $\{2^n\}$.

---

## 5. Exact Verification & Testbench Recipe

- **Kernel-verified Lean 4 core (on Linux `hail`, never WSL):**
  ```bash
  lake build NormalityChecker.PellOstrowskiOrbit NormalityChecker.ExpansionArchitecture
  lake env lean Audit.lean
  lake env leanchecker NormalityChecker.PellOstrowskiOrbit
  ```
- **Zero-float exact Python testbench:**
  ```bash
  python -B scripts/phase28_algebraic_pell.py          # 82,667 exact checks (Wieferich 5/14 & 71/182, 12-state transducer, Countermodels A-D)
  python -B scripts/phase27_algebraic_quadratic.py     # 57,202 exact checks (GF-62 Ostrowski criteria & p-adic forcing barrier)
  ```

---

## Governance Notice

This document is a public/internal research problem packet prepared within the `MathematicsResearch` repository. **No external researcher has been contacted, consulted, or asked to endorse this packet or any result cited herein.** All internal repository audits referenced above are cross-model AI reviews; **cross-model review is not independent human peer review.** Ralf Stephan's `arXiv:2610.21899` and `arXiv:2610.30937` are explicitly classified as **unrefereed preprints (`External input`)**. Nothing in this packet alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-01` $\sqrt{2}$ remains `open`).
