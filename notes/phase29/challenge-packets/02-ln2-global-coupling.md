# Challenge Packet 02 — Breaking Single-Block Reset Countermodels for $\ln 2$: Toward $D^+(\ln 2; 2) < 1$

**Audience:** Diophantine approximation, Padé/hypergeometric linear forms, and $p$-adic / Cartier-operator specialists\
**Repository Anchors:** `CC-01`, `CC-02`, `CC-05`, `CC-43`, `CC-50`, `GF-47`, `GF-49`, `GF-50`, `GF-55`, `GF-60`, `GF-64`, `GF-72`\
**Target Difficulty:** Major classical frontier (`BC-09`) isolated down to an exact multi-block coupling bottleneck\

---

## 1. Self-Contained Notation & Exact Open Problem

Consider $\ln 2 = \sum_{n \ge 1} \frac{1}{n 2^n} \in (0, 1)$ (`BC-09`). Write $\{x\} = x - \lfloor x \rfloor$, $\|x\| = \min_{m \in \mathbb{Z}} |x - m|$, $L_M := \operatorname{lcm}(1, 2, \dots, M)$, and $s_M := \sum_{n=1}^M \frac{2^{M-n}}{n}$ for the exact BBP prefix ($2^M \ln 2 = s_M + T_M$, with tail $T_M = \sum_{j \ge 1} \frac{2^{-j}}{M+j} \in (0, \frac{1}{M+1})$ and $\operatorname{den}(s_M) \mid L_M$). Let $D_N(x; 2)$ denote the extreme interval discrepancy of $(\{2^n x\})_{0 \le n < N}$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $D^+(x; 2) := \limsup_{N \to \infty} D_N(x; 2)$, $K_2 := \{x : D_N(x; 2) \to 1\}$, and $\chi_N(x) := \#\{1 \le m < N : d_m(x; 2) \ne d_{m+1}(x; 2)\}$ the binary digit-transition count.

By `CC-04` (kernel-verified), $D^+(\ln 2; 2) < 1$ is equivalent to a **positive lower density** of binary transitions ($\liminf_N \chi_N(\ln 2)/N > 0$), whereas every known unconditional irrationality or linear-form measure yields only $\chi_N(\ln 2) \gg \log N$ transitions — leaving even $D^+(\ln 2; 2) \le 0.9999$ and $\ln 2 \notin K_2$ completely open.

To diagnose why linear-form bounds stall at $O(\log N)$, `GF-47` / `GF-55` define the **uniform denominator-preserving reset countermodel class**: sequences of binary shifts $n_1 < n_2 < \cdots$ and rational approximates $x_i \in \mathbb{Q}$ with $\operatorname{den}(x_i) \mid L_{n_i}$ such that $\|2^n \ln 2 - \tilde{x}_n\| < 1/4$ (uniform concentration on long blocks $[n_i, n_{i+1})$) resets only at $n_{i+1} \approx \rho n_i$. A **translate-robust dyadic measure** $\mu_2$ means $|2^M \ln 2 - x| \ge 2^{-(\mu_2 - 1 + o(1)) M}$ uniformly across **every** rational $x$ with $\operatorname{den}(x) \mid L_M$.

> **Primary Open Problem 2A (`Open`):** Prove $D^+(\ln 2; 2) < 1$ (equivalently, $\liminf_N \chi_N(\ln 2)/N > 0$, or even break the single-block logarithmic barrier $\chi_N(\ln 2)/\log N \to \infty$).
>
> **Sharp Intermediate Milestones (`Open`):**
> - **2B (Closing the uniform translate-robust reset bracket `[2.442695, 3.527898]`):** Either lower the translate-robust dyadic measure $\mu_2$ across $\operatorname{den}(x) \mid L_M$ below `GF-72`'s `3.527898` toward the information-theoretic floor $1 + 1/\ln 2 \approx 2.442695$, or prove a **two-block / multi-block non-degeneracy theorem** coupling consecutive reset blocks $[M_1, M_2]$ and $[M_2, M_3]$ simultaneously.
> - **2C (Adaptive `CC-50` `(H2)` boundary):** Determine whether any adaptive shifted rational approximation sequence $p_N / q_N^{\mathrm{sh}}$ to $\ln 2$ with $|2^N \ln 2 - p_N/q_N^{\mathrm{sh}}| \ll 2^{-\delta N}$ can beat `GF-72`'s $\log q_N^{\mathrm{sh}} = O(N/\log N)$ down to `CC-50` `(H2)`'s threshold $\log q_N^{\mathrm{sh}} = O(\log N)$ — or prove an unconditional lower bound ruling out adaptive `(H2)`.

---

## 2. Sharpest Proved Results & Barriers in This Repository

| Result & Registry ID | Statement | Evidence Label |
|---|---|---|
| **Prime-centered BBP Hankel foundation (`GF-50`)** | `NormalityChecker/HankelDeterminants.lean` (1,088 lines, 36 audited decls): for every prime $p$, $1 \le r \le p$, $M = p - r + 1$, and $p$-integral shift matrix $m$, $H_{i,j} = s_{M+i+j} - m_{i,j}$ satisfies exact pole $v_p(\det H) = -r$ (`bbpHankel_det_padicValRat`) and unconditional $\det H \ne 0$ (`bbpHankel_det_ne_zero`), depth-1 rank clearing (`ratMatrix_det_padicValRat_ge_neg_rank`), Loewner sandwich $\frac{1}{2}C \prec K \prec C$ (`tailMatrix_det_bounds`), and clean decomposition $H_c = \varepsilon v v^T - K$ (`bbpHankel_clean_decomposition`). On paper: exact Uvarov–Christoffel collapse to a 1-D Jacobi Padé form ($\mu_2^{\mathrm{Hankel}} = 6.178813$). | `Kernel-verified` (Lean core) + `Paper proof` (collapse) |
| **Uniform reset-ratio bracket & decoupled Rukhadze–Hata breakthrough (`GF-55`, `GF-64`, `GF-72` D3)** | `GF-55` proves $\Theta(\log N)$ is the exact reset order in the uniform $\operatorname{den} \mid L_{n_i}$ countermodel regime with information lower floor $\rho_{\mathrm{info}} = 1 + 1/\ln 2 \in [2.442695, 2.442696]$. `GF-72` D3 decouples $M_0 = a - c < M < p = \lambda M + o(M)$ in prime-centered Rukhadze–Hata integrals, preserving one-shot $v_p = -1$ nonvanishing and full $\operatorname{den}(x) \mid L_M$ translate-robustness while slashing $\mu_2$ from `6.178813` (`GF-50`) $\to$ `4.764573` (`GF-64`) $\to$ **`3.527898`** at `(45, 45, 28; 62)` ($\ge 0.549810\log_2 N$ forced resets — **beating even the naive $\mu = 2$ translate floor $2 + 2/\ln 2 \approx 4.885390$** and beating Marcovecchio's `3.574554` while remaining uniformly translate-robust!), and certifies bare dyadic **`μ_2^{bare} ≤ 3.377684`** at `(3, 3, 2; 4)`, $\lambda = 9167/10000$ ($\ge 0.569465\log_2 N$ bare transitions). | `Paper proof` + `External input` (PNT) + `Finite certificate` |
| **Universal Frobenius Quiet-Band Law & unconditional `CC-50` blocking (`GF-60`, `GF-72` D1)** | For every contracting integer polynomial kernel $P \in \mathbb{Z}[t]$ ($\deg P = d$, $P(a) = c \ne 0$, $p \nmid c$, $p^2 > dM$), quiet-band primes ($d(M \bmod p) < p$) satisfy $p S_M(P; a) \equiv S_{\lfloor M/p \rfloor}(P; a) \pmod p$, proving unconditionally $\rho_{\mathrm{low}}(P) \ge C_{\mathrm{quiet}}(d)/R(P) > 0$ and blocking `CC-50` across ALL fixed single-pole ($P_2, P_{3d}, P_{4,\mathrm{sym}}, P_4$, Chebyshev $P_{99}$), multipole, and unary multivariate kernels. | `Paper proof` + `External input` (PNT) + `Finite certificate` |
| **Adaptive shifted telescoping vs. unshifted impossibility (`GF-72` D2)** | Unshifted $\log q_N = o(N)$ is impossible ($\liminf \ge 0.193911$), whereas an aligned oracle-free shifted telescoping multipole family ($M_a = 1$) achieves $\log q_N^{\mathrm{sh}} = O(N/\log N) = o(N)$ in polynomial time (and $(2\sqrt{\ln 2} + o(1))\sqrt{N}$ global clearing), leaving the gap between $O(N/\log N)$ and `CC-50` `(H2)`'s $O(\log N)$ open. | `Paper proof` + `Finite certificate` |
| **Translate-Robustness Dichotomy (`GF-72` D3.2)** | Any linear form $I_n = A_n \ln 2 - B_n$ forcing nonvanishing against all $x$ with $\operatorname{den}(x) \mid L_M$ requires $v_q(A_n) \ge 1 + v_q(L_M) - v_q(L_{N_n})$ at the witnessing prime $q$, separating **numerator-dividing** savings (valid) from **denominator-only** Rhin–Viola permutation savings (which fail on $x = 1/L_M$). | `Paper proof` + `Finite certificate` |

---

## 3. Exact Missing Mathematical Input

1. **Why single-block measures can NEVER cross $D^+(\ln 2; 2) < 1$:** Even if one proved the sharp conjecture $\mu(\ln 2) = 2$ with optimal translate-robust ratio $\rho = 1 + 1/\ln 2 \approx 2.442695$, a single-block linear-run bound only rules out runs longer than $(\rho - 1) N$ after position $N$, which is compatible with $O(\log N)$ total resets and $D^+(\ln 2; 2) = 1$ (`GF-28`, `GF-47`, `GF-55`).
2. **Exact structural input needed for Problem 2A:** A **genuine multi-block / global coupling mechanism** — i.e., a simultaneous Diophantine or analytic obstruction showing that **many** shifts $M_1 < M_2 < \cdots < M_k \le N$ cannot *all* simultaneously satisfy $\|2^{M_i} \ln 2\| < 2^{-c M_i / k}$ (or $\|2^{M_i}\ln 2 - s_{M_i}\| \approx 0$ with $s_{M_i}$ matching a low-complexity carry state), OR an adaptive shifted rational-orbit approximation reaching `CC-50` `(H2)` ($\log q_N^{\mathrm{sh}} = O(\log N)$) where `GF-72` D2 currently stalls at $O(N/\log N)$.
3. **Exact arithmetic input needed for Problem 2B:** Multi-variable **numerator-dividing** hypergeometric/Beukers–Rhin–Viola integrals satisfying `GF-72` D3.2's criterion $v_q(A_n) \ge 1 + v_q(L_M) - v_q(L_{N_n})$ (so the permutation-group savings divide $A_n$ itself rather than merely clearing $B_n$), pushing $\mu_2$ below `3.527898` toward `2.442695`.

---

## 4. Explicit Countermodels & Dead Ends to Avoid

1. **Single-block irrationality measures ($\mu = 2$ included) and `GF-47` / `GF-55` reset countermodels:** Explicit full-denominator geometric reset countermodels exist for every $\rho < 1 + 1/\ln 2 \approx 2.442695$ (certified on $[1000, 2000)$ at $\rho = 2$ in `GF-55`) matching all BBP Hankel and band-indexed CRT data while keeping $D^+ = 1$ (`GF-50` Thm 5.1, `GF-55` F1).
2. **Hankel / Uvarov–Christoffel perturbations & Toeplitz separation cost (`GF-49`, `GF-50`, `GF-64`):** Prime-centered BBP Hankel determinants collapse algebraically via Uvarov–Christoffel to 1-D Jacobi Padé forms (`GF-50`); disjoint two-window Hankel $H_{2W}$ hits explicit nonvanishing counterexamples and gapped Uvarov–Christoffel collapse; mixed $(\ln 2, \ln(3/2))$ collapses to $\det \equiv 0$; $(\ln 2, \mathrm{Li}_2(1/2))$ loses $\ge p^r$ of its pole (`GF-64` G1); and Toeplitz Gram separation costs $r(r-1)\log(Q/4)$, leaving only $r = 1$ (`GF-49`).
3. **Fixed polynomial, integer-Chebyshev, or multipole BBP kernels for `CC-50` (`GF-60`, `GF-72` D1):** Although fixed multipole clearing upper bounds can be made arbitrarily small ($< 0.174 \to 0$), `GF-72` D1 proves **every** fixed kernel has unconditional $\rho_{\mathrm{low}} > 0$ via quiet-band Frobenius congruences, blocking `CC-50` completely.
4. **Denominator-only Rhin–Viola permutation savings for translate-robust $\mu_2$ (`GF-72` D3.2):** Any permutation factor cancelling only $B_n$ fails at equal LCM depth $q \le M$ against the adversary $x = 1/L_M$.

---

## 5. Exact Verification & Testbench Recipe

- **Zero-float exact Python testbench:**
  ```bash
  python -B scripts/phase28_classical_exploitation.py  # 9,532 zero-float checks (Frobenius laws, D2 O(N/log N), D3 3.527898 / 3.377684)
  python -B scripts/phase27_determinants_analytic.py   # 5,086 zero-float checks (GF-64 Rukhadze-Hata 4.764573, H_{2W} counterexamples)
  python -B scripts/phase26_hankel_ln2.py              # 67,877 checks (GF-50 Uvarov-Christoffel collapse & reset barrier)
  ```
- **Kernel-verified Lean 4 modules (on Linux `hail`, never WSL):**
  `lake build NormalityChecker.HankelDeterminants NormalityChecker.ToeplitzDeterminants NormalityChecker.LogTwoTransitions` and `lake env leanchecker NormalityChecker.HankelDeterminants`.

---

## Governance Notice

This document is a public/internal research problem packet prepared within the `MathematicsResearch` repository. **No external researcher has been contacted, consulted, or asked to endorse this packet or any result cited herein.** All internal repository audits referenced above are cross-model AI reviews; **cross-model review is not independent human peer review.** Nothing in this packet alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-01`…`BC-50`; `BC-09` $\ln 2$ remains `open` for normality, simple normality, disjunctivity, and $D^+ < 1$).
