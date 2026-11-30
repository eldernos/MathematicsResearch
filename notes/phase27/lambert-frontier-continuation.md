# Preserving Momentum on the Classical Lambert Frontier

Phase 27, Track E (Analytic `E2`–`E6`). Companion verification script: `scripts/phase27_lambert_frontier.py`. *(Track E1 Lean 4 formalization of `GF-52` is executed separately.)*

**Reproduction & verification summary.** Running `python -B scripts/phase27_lambert_frontier.py` directly on Windows (Python standard library only, CPython 3.13; no WSL; completes in ~23–34 s depending on hardware) executes **`15,326 [exact] + 8,939 [encl] = 24,265` zero-float theorem checks** (plus **`3 [finite]`** prefix checks, counted separately) and exits with code `0`. Every `[exact]` and `[encl]` check uses exact integers, `fractions.Fraction`, or directed-rounded fixed-point integer arithmetic at scale $2^{-100}$; an embedded AST self-audit verifies **zero floating-point literals, zero `float()` casts, and zero floating-point `math.*` calls anywhere in the script**. Every decimal interval or endpoint quoted in this note is the outward rounding (floor for lower endpoints, ceiling for upper endpoints) of a certified `Fraction` bound and is explicitly checked/printed in `scripts/phase27_lambert_frontier.py`.

**Scope, evidence discipline, and benchmark stability.** Evidence labels strictly follow `docs/research-objectives.md`: `Paper proof`, `Finite certificate`, `External input`, `Conditional`, `Finite measurement`, and `Open`. Finite prefix checks (`[finite]`) are finite measurements only and are never treated as evidence for asymptotic statements. Informal structural remarks and proof sketches are explicitly labeled as such and are strictly separated from `Paper proof` theorems. No registry file (`docs/registry/`), no benchmark file (`docs/benchmarks/classical-constants.toml`, fixed 50-constant roster `BC-01`–`BC-50`, or `docs/benchmarks/arithmetic-families.toml`), and no archived note is modified here; in particular, nothing in this note changes the recorded benchmark status of any constant in `BC-01`–`BC-50`. **Cross-model review is not independent human peer review.**

---

## Results at a Glance

| ID | Statement | Evidence | External inputs | Standing Objectives |
| :--- | :--- | :--- | :--- | :--- |
| **E2.1** | **Super-exponential upgrade of `GF-52` base-2 disjunctivity.** For every $k \ge 1$, every finite binary word $w \in \{0, 1\}^\ell$, every $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$ (including `BC-37`, `BC-38`, `BC-39`), and every $\varepsilon > 0$, $\#_w(N; F, 2) \ge N \exp\!\bigl(-\frac{1 + \varepsilon}{k} (\log\log N)^2 \log\log\log N\bigr)$ for all large $N$. Shatters the $(\log\log N)^3$ exponent of `GF-52` ($\frac{37}{k}(\log\log N)^3$) and Captain Sude's Lean release ($70{,}000(\log\log N)^3$) by an unbounded factor $\frac{\log\log N}{\log\log\log N} \to \infty$, via linear squarefree moduli, truncated Turán–Kubilius, and a 3-zone tail split. | Paper proof (with finite sanity checks) | **None** | 2, 3 |
| **E2.2** | **Unconditional positive lower word density $\liminf_N \#_w(N)/N > 0$ for every finite binary word $w$ at $k \ge k_0(w)$.** For every finite word $w \in \{0, 1\}^\ell$ and all three series $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$, fixed-modulus odd-target planting + valuation-displacement isolation yields $\liminf_N \#_w(N; F, 2)/N \ge \delta_W / (4k) > 0$ for all $k \ge k_0(w)$. Explicitly certified small thresholds giving $\liminf_N \#_w(N; F, 2)/N > 0$: **`010`** for $E_{\mathrm{odd}}(2^k)$ ($k \ge 92$, $k_{\mathrm{req}} \le 91.0839$) and $E(2^k)$ ($k \ge 98$, $\le 97.0533$); **`0110`** for $E_{\mathrm{odd}}(2^k)$ ($k \ge 168$, $\le 167.8120$) and $E(2^k)$ ($k \ge 176$, $\le 175.6997$). | Paper proof; Finite certificate; External input | 2-D Selberg upper-bound sieve (Halberstam–Richert Ch. 7 Thm 7.1; `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2) | 2, 3 |
| **E2.3** | **Small-$k$ positive lower density of `0^r 1` and `1 0^r` starting at $E_{\mathrm{odd}}(8), E^*(8), E(16), E(32)$.** Whenever $k > C_U + (r - 1) C_{\mathrm{pop}}$ ($r \ge 2$), dead-run counting + `GF-42` Thm B1.3(1) proves $\liminf \#_{\mathtt{0}^r\mathtt{1}}(N)/N > 0$ and $\liminf \#_{\mathtt{1}\mathtt{0}^r}(N)/N > 0$. Immediately gives **`001` & `100`** on **$E_{\mathrm{odd}}(8)$** ($\le 2.580260 < 3$), **$E^*(8)$** ($2 < 3$), **$E(16)$** ($\le 3.480492 < 4$), and **`0001` & `1000`** on **$E_{\mathrm{odd}}(16)$** ($\le 3.757799 < 4$), **$E^*(16)$** ($3 < 4$), **$E(32)$** ($\le 4.884268 < 5$). | Paper proof; Finite certificate; External input | 2-D Fundamental Lemma (`GF-42` Thm B1.3(1)) | 2, 3 |
| **E2.4** | **Triangular CRT modulus lower bound & fixed-$k$ structural remarks (Objective 4).** Proposition E2.4 proves $\log M_0 \ge \frac{1 - o(1)}{k} R^2 \log R$ ($R \to \infty$) for every single-source triangular CRT left-isolation modulus $(M_0, m_*)$ at height $R$ (elementary Chebyshev only, exact leading constant $1/k$). Structural Remarks E2.4a–b compare $R \sim \log\log N$ with E2.1 and diagnose the union-bound Bonferroni threshold $1 - L_{\mathrm{win}}/k \le 0$ in E2.2. | Paper proof (Prop E2.4); Structural / heuristic remarks (Remarks E2.4a–b) | **None** | 4 |
| **E3.1** | **Unconditional $\gg N / (\log N)^6$ bounded-shift collisions for $E^*(4)$ (44 powers of $\log N$ stronger than `GF-51`, ZERO Bombieri–Vinogradov / Maynard–Tao).** Admissible $6$-tuple CRT planting ($B_6 = 30$, shifts $d \in \{30, 60, 90, 120, 150\}$) + convex Richert weight $\Phi_\gamma(m) = \max(0, m - 1/\gamma)$ + Sum-Pigeonhole + $6$-D Selberg / 1-step Buchstab at trivial polynomial level $\theta = 1$, certified via zero-wrapping Dickman $6$-fold convolution ($f_6(23) \ge 0.995668$, $\mathrm{LHS} \le 1.775494 < 1.871345 < \frac{320}{171}$, margin $\ge 0.095851$), yields $\#\{n \le N : \exists d \in \{30, 60, 90, 120, 150\},\, q(n + d) = q(n)\} \gg N / (\log N)^6$. | Paper proof; Finite certificate (zero-float); External input | $6$-D Selberg upper-bound sieve at polynomial level $\theta = 1$ (Halberstam–Richert Ch. 7 Thm 7.1; `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2) & Fundamental Lemma (Halberstam–Richert Thm 2.5) | 3 |
| **E3.2** | **Weaker (averaged, single-subsequence) sufficient `LLB` criterion & parity-blind structural diagnosis for $E^*(4)$.** Combining `GF-51` C3.1 (`PUB(C)`) with Paley–Zygmund reduces $\liminf f_{1, N}(E^*(4); 2) < \frac{1}{2}$ to a single weighted shift-averaged collision lower bound along **one** unbounded subsequence of scales $x_j \to \infty$, formulated as a bilinear Fourier–Chowla integral $\frac{1}{2\pi}\int_{-\pi}^\pi \Phi_{L_j}(\vartheta)\, d\vartheta$. Remark E3.2a constructs a randomized-parity $(H+1)$-tuple model (satisfying marginal Halász parity $\mathbb{E}[(-1)^{X_j}] = 0$, coarse Gaussianity, and `PUB(C)`) with zero collisions, diagnosing the two-point parity bottleneck (Objective 4). | Paper proof (parts 1–2); Structural / heuristic diagnosis (Remark E3.2a); External input (`GF-51` C3.1 `PUB(C)`) | 3-D Fundamental Lemma (`GF-51` C3.1) for part (1) | 2, 3, 4 |
| **E4.1** | **Narrowing `GF-51` OQ2 from $r \le 7$ to $r \le 6$ for $E(4)$ ($W = 3$, 2-column moments only).** Decomposing the `GF-51` C1.1 majorant into 1-column marginals ($\lambda = \frac{1}{2}$) plus nonpositive 2-column interaction residuals ($R_2 \le 0, R_3 \le 0$ verified exhaustively) yields a global degree-$6$ polynomial $P_6^{\mathrm{dec}}$ with $\mathbb{E}[P_6^{\mathrm{dec}}] \le 0.367237 < 0.370205 \le t_3$, establishing **$4 \le r_{\min}^{\mathrm{marked}}(E(4); W = 3) \le 6$**. | Paper proof; Finite certificate (zero-float) | **None** | 3, 4 |
| **E4.2** | **Lowering $E(2)$ ($W = 8$) global Bonferroni order from $r = 46$ to $r = 45$.** Exact 1-column + interaction split $R_8/256 = \frac{1}{2}\mathbf{1}[a_1=1] + R_{2..8}/256 - \mathbf{1}[a_1=1, R_{2..8} \ge 128]$ + total-variation-controlled $\tilde{\nu}_{256}$ ($p \le 10{,}000$) certifies $\mathbb{E}[P_{45}^{\mathrm{dec}}] \le 0.491463 < 0.491887 \le t_8$. | Paper proof; Finite certificate (zero-float) | **None** | 3 |
| **E4.3** | **Unconditional lattice-scale second-moment constant slashed $> 6.6\times$ ($C_{\mathrm{lat}} = 180 \to C_{\mathrm{lat}} = 27$), $r$-th lattice moments [Proof sketch], & shift-averaging limit vs mixing Markov barrier.** Tightened dyadic shells ($w_0 = 12, \beta_0 = \frac{7}{10}$, 20-shell Abel sum on $I_0 \le 23.9190$, tail $\le 2.5222$) certify $C_{\mathrm{lat}} \le 26.4411 < 27$. Part (2) sketches the $r$-th moment generalization ($\le C_{\mathrm{lat}}(r)/k^r$, $D_0 = \lceil (2^{r+1}L + \max h_i)/k \rceil$). Part (3) proves shift-averaged marked second moments recover exact $\nu(r_1)\nu(r_2)/k^2$, and constructs an explicit 2-state exponentially mixing marked-count Markov chain matching the exact 1-column law $\mathrm{Pois}(\boldsymbol{\lambda})$ and all long-range/shift-averaged pair limits yet certifying $\mathbb{E}[R_3/8] \ge 0.372802 > 0.370232 \ge t_3$ and $\mathbb{E}[\Psi_{2,\mathrm{adj}}] \ge 0.402440 > t_3$. | Paper proof & Finite certificate (parts 1, 3); Proof sketch (part 2); External input | 2-D Selberg sieve (1); $r$-D Fundamental Lemma (2, sketch); 2-D Fundamental Lemma (3, limit); **None** for (3) Markov barrier | 3, 4 |
| **E5.1** | **Adaptive-Run + Unit-Slack Signed Carry Conservation.** Exact slack identity $\sum (\Delta_j + |q_j|) = \sum |C_k(j)| + A_N + 2(|q_N| - |q_0|)$ + disjoint adaptive zero-runs $[n, n + R(n)]$ + $+2$ unit-slack bonus at $|C_k(n)| = 1$ with $C_k(n-1)$ even yield $(2^{t+1} + 4) A_N \ge \sum_{n \in \mathcal{O}(N)} (2^{R(n)+1} - 1 + 2 I_{\mathrm{unit}}(n)) - \sum |C_k| - 2(|q_N| - |q_0|)$, verified identically on truncated 1200-bit prefixes of $E_+(8), E_+(16), E_+(32)$. | Paper proof; Finite certificate (zero-float) | **None** | 3 |
| **E5.2** | **Unconditional $k_0 = 17$ for $D^+(E_+(2^k); 2) < 1$ and $E_+(2^k) \notin K_2$, PLUS conditional $E_+(8)$ threshold widened to $C < 1.44756$ ($1.46042$ with NAF-split).** Slashes `GF-51`'s $k_0 = 25$ by **8 full steps** via E5.1 ($t = 1$), exact 3-term Pascal Bonferroni $p_W^{\mathrm{Bonf3}}(23/2, 4) \le 0.02520$, asymptotic independence of $U_+(m)$, 64-shell split-midpoint 2-D Selberg ($\mathrm{eff}_{\sigma_2} \le 1.05393$), and optional NAF-splitting of $|U_+(m)| > 8 w_\pm(U_+(m)) - 7$ (justified by representation-independence of $a'_n$, saving $\ge 0.01968$): certifies $k_{\mathrm{req}} \le 16.82466 < 17$ ($16.99075 < 17$ without NAF-split) and $1 - D^+(E_+(2^{17}); 2) \ge 3.8 \times 10^{-5}$. Conditional $E_+(8)$ threshold rises from `1.02341` to **$1.44756$** ($> 19\times$ wider margin above $C = 1$). | Paper proof; Finite certificate (zero-float); External input | 2-D Selberg upper-bound sieve (Halberstam–Richert Ch. 7 Thm 7.1; `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2) | 2, 3 |
| **E5.3** | **Asymmetric Base-128 Limitation Theorem ($L = 7$) for $E_+(8)$ across all $(c_+, c_-) \ne (0, 0)$ & $E_+(4)$ asymmetric deficit (Objective 4).** Pure-`Fraction` adaptive bisection (92 certified intervals over $[\frac{2}{5}, 4]$, two analytic tails, and explicit $(0, c_-)$ endpoint $0 < \frac{1}{12}$) proves $m_{c_+, c_-}^{(128)} < F_{(c_+, c_-)}$ for **every** $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$ (closest approach at $\lambda = \frac{4}{3}$: $0.331846 < 0.332159$): the termwise subadditive $(c_+, c_-)$ signed-digit bound against $m_{c_+, c_-}^{(128)}$ cannot prove base-$128$ simple nonnormality of $E_+(8)$ without inter-term cancellations. For $E_+(4)$, asymmetric weighting worsens the deficit ($\ge 0.120348, 0.158570, 0.249123, 0.356930$ for $m = 1, 2, 3, 4$). | Paper proof; Finite certificate (zero-float) | **None** | 3, 4 |
| **E6.1** | **Asymmetric $(1, m)$ Transfer Theorem & five unconditional signed higher-divisor results on $F_{2^k, +}(\tau_r) = \sum_{n \ge 1} \tau_{r-1}(n)/(2^{kn} + 1)$.** Exact $(m+2)$-state carry automaton gives $A_\infty(1, m) = \frac{2^m - 1}{2^{m+1} - 1}$ ($m = 1..8$ certified) and canonical-free $D^-(x; 2) \ge 1 - 2^{-\ell} - 2^{-\ell m} - \ell \bar{w}_{1, m}(x)$. Resolves **four previously open `GF-44` cases** and breaks `GF-44`'s symmetric order-3 barrier for $F_{16,+}(\tau_4)$ with **zero external inputs**: **$F_{8, +}(\tau_4)$** ($\bar{w}_{1,3} \le 0.463097 < 0.463444 \le m_{1,3}^{(2^{80})}(1) \implies$ base-$2^{80}$ simple nonnormal & $D^- > 0$); **$F_{16, +}(\tau_4)$** ($\le 0.347323 < \frac{3}{8} \implies$ **NEW base-8 simple nonnormal & NEW non-3-normal in base 2**, with asymmetric $D^- \ge 0.02767$ weaker than `GF-44`'s $0.048572$); **$F_{32, +}(\tau_8)$** ($\le 0.423404 < \frac{7}{16} \implies$ **base-16 simple nonnormal**, **non-4-normal**, $D^- \ge 0.06097$); **$F_{64, +}(\tau_{16})$** ($\le 0.478088 < 0.488769 \implies$ **base-256 simple nonnormal**, $D^- \ge 0.01800$); **$F_{128, +}(\tau_{16})$** ($\le 0.409790 < \frac{7}{16} \implies$ **base-16 simple nonnormal**, **non-4-normal**, $D^- \ge 0.08630$). | Paper proof; Finite certificate (zero-float) | **None** | 2, 3 |
| **E6.2** | **Complete all-base classification of $\tau_r * \chi_D$, NEW base-3 family $F_{3^k}(\tau_2 * \chi_D)$, & disjunctive nonnormality of $F_{2^k}(\tau_3 * \chi_D)$.** Classifies all $(r, b)$: $r = 1$ ($\in K_b$); **$r = 2, b = 3^t$ (NEW base-3 family)** — for all five $D \in \{-3, -4, 5, 8, 13\}$, certified $C_{s_3}(D) < 2$ and $\frac{C_{u_3}(D) + C_{s_3}(D)}{2} < 2$ give unconditional base-3 simple nonnormality (zero external inputs) AND $0 < D^-(3) \le D^+(3) < 1$, $\notin K_3$, $D^-(3^k) \to 1$ **for every $k \ge 2$** (via self-contained split-prime 2-D Fundamental Lemma + Halász); **$r = 3, b = 2^t$** — unconditional base-2 disjunctivity ($\ge N \exp(-\frac{4 + \varepsilon}{k} L^2 \log L)$ with **zero external inputs**, sharpened to $\frac{9/8 + \varepsilon}{k}$ via Dirichlet's theorem in progressions) giving **unconditional disjunctive nonnormality** for $k \ge 3$ ($D = 5$) and $k \ge 4$ ($D \in \{-3, -4, 8\}$); all other $(r, b)$ with $r \ge 2$ have $r \pm 1$ multiplicatively independent of $b$ and diverge via Evertse (1984) + Halász (1968). | Paper proof; Finite certificate; External input (for $9/8$ constant, $D^+ < 1$, $D^-(3^k) \to 1$, $r = 1$, divergence) | None for base-3 SN & $F_{2^k}(\tau_3 * \chi_D)$ disjunctivity ($\frac{4+\varepsilon}{k}$); Dirichlet's theorem for $\frac{9/8+\varepsilon}{k}$; 2-D Fundamental Lemma, Dirichlet, Halász for $D^+ < 1$ & $D^-(3^k) \to 1$; `GF-13` for $r = 1$; Evertse (1984) & Halász (1968) for divergence | 2, 3, 4 |
| **E6.3** | **General structural trichotomy for multiplicative ring-projected Lambert series & algebraic consequences.** Under $\Lambda|_{K_f} \not\equiv 0$ ($K_f = \mathbb{Q}(\alpha_1, \ldots, \alpha_M)$), proves the **disjoint, exhaustive** rank-mod-$\langle b \rangle$ trichotomy (Class I precedence: some $\alpha_j = 0 \implies \in K_b$; Class II: no zero $\alpha_j$, all $\alpha_j \in \mu_K \cdot b^{\mathbb{Q}_{\ge 0}} \implies$ bounded $w_{b, \pm}$ and base-$b$ nonnormality for large $k$ with zero external inputs; Class III: no zero $\alpha_j$, some $\alpha_{j^*} \notin \mu_K \cdot b^{\mathbb{Q}_{\ge 0}} \implies$ divergence $\to +\infty$ via $\sim$-mod-$\mu_L$ grouping, Evertse 1984 Thm 1, Kronecker's theorem, and Fejér–Halász), plus unitary alternating-divisor collapse to $E_{\mathrm{odd}}^*(2^k)$ and linear-combination / periodic-twist stability. Signed $D^+ < 1$ extensions ($L_{-, +}(2^k)$, signed unitary series) are separated into Remark E6.3a (proof sketch). | Paper proof (trichotomy & algebraic consequences); Remark / Proof sketch (Remark E6.3a); External input (Class I, Class III, rational scaling) | **None** for Class II nonnormality & integer linear combinations; `GF-13` (Class I); Evertse (1984), Halász (1968), non-vanishing of Dirichlet/Hecke $L$-functions (Class III); Wall (1949) for rational scaling | 2, 3, 4 |

---

## 0. Notation, Certified Shared Constants, and Evidence Discipline

We maintain full compatibility with `GF-41` (`notes/phase25/e4-carry-correlations.md`), `GF-42` (`notes/phase25/generalized-lambert-and-eplus.md`), `GF-44` (`notes/phase25/naf-geometric-transfer.md`), and `GF-51` / `GF-52` (`notes/phase26/mesoscopic-carry-correlations.md`).

- **Classical Lambert series ($b = 2, k \ge 1$):**
  ```math
  E(2^k) = \sum_{m \ge 1} \tau(m) 2^{-km}, \qquad
  E_{\mathrm{odd}}(2^k) = \sum_{m \ge 1} \tau_{\mathrm{odd}}(m) 2^{-km}, \qquad
  E^*(2^k) = \sum_{m \ge 1} 2^{\omega(m)} 2^{-km}, \qquad
  E_+(2^k) = \sum_{m \ge 1} a_+(m) 2^{-km},
  ```
  where $\tau(m) = 2^{v(m)} o(m)$ with $o(m) = \mathrm{odd}(\tau(m))$, $a_+(2^e u) = (1 - e) \tau(u)$ for odd $u$ ($a_+(m) = 0 \iff m \equiv 2 \pmod 4$), and $|a_+(m)| = 2^{V_+(m)} U_+(m)$ for $m \not\equiv 2 \pmod 4$ with $U_+(m)$ odd.
- **Asymmetric $(1, \lambda)$ signed-digit weight.** For any integer $n \in \mathbb{Z}$ and any $\lambda \ge 0$, define
  ```math
  w_{1, \lambda}(n) := \min\left\{\sum_{i \ge 0} \bigl(\mathbf{1}[s_i = +1] + \lambda\,\mathbf{1}[s_i = -1]\bigr) : n = \sum_{i \ge 0} s_i 2^i,\; s_i \in \{-1, 0, 1\}\right\},
  ```
  so $w_{1, 1}(n) = w_\pm(n)$ is the standard NAF weight and $w_{1, \lambda}(-n) = \lambda\, w_{1, 1/\lambda}(n)$ for $\lambda > 0$. For $x \in \mathbb{R}$, define $\sigma_{1, \lambda}(x; N) := \min\{\sum_{n=1}^N (\mathbf{1}[s_n = +1] + \lambda\,\mathbf{1}[s_n = -1]) : x = \sum_{n \ge 1} s_n 2^{-n},\, s_n \in \{-1, 0, 1\}\}$ and $\overline{w}_{1, \lambda}(x) := \limsup_{N \to \infty} \sigma_{1, \lambda}(x; N)/N$.
- **Certified shared arithmetic constants (`scripts/phase27_lambert_frontier.py`, Euler products over primes $\le 15{,}000$ with outward-rounded prime and exponent tails):**
  ```math
  C_U = \mu \in [2.076295,\; 2.076715], \qquad
  C_{U, \mathrm{odd}} \in [1.402435,\; 1.402720],
  ```
  ```math
  C_{U, +} \in [1.220291,\; 1.220539], \qquad
  \delta_{\mathrm{unit}} := \Pr(|U_+(m)| = 1) \in [0.593166,\; 0.593206].
  ```
  Here $\delta_{\mathrm{unit}} = P_e \cdot P_u$ factors explicitly as $P_e = \frac{1}{2} + \sum_{j \ge 0} 2^{-(2 + 2^j)}$ (matching $e = 0$ and $e = 1 + 2^j$ where $|1 - e|$ is a power of $2$) times $P_u = \prod_{p \ge 3}(1 - \frac{1}{p}) \sum_{j \ge 0} p^{-(2^j - 1)}$ (where $\tau(u)$ is a power of $2$).

---

## 1. Track E2: Strengthening `GF-52` Disjunctivity Toward Positive Lower Word Density

`GF-52` (`notes/phase26/mesoscopic-carry-correlations.md`, Theorem C5.3) proved $\#_w(N; F, 2) \ge N \exp(-\frac{37}{k} (\log\log N)^3)$ for every $k \ge 1$, every $w \in \{0, 1\}^\ell$, and $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$ with zero external inputs. We now attack Track E2 along four fronts: (1) shattering the $(\log\log N)^3$ barrier down to $\frac{1 + \varepsilon}{k} (\log\log N)^2 \log\log\log N$ with zero external inputs; (2) establishing **unconditional positive lower word density** $\liminf_N \#_w(N)/N > 0$ for **every** finite binary word $w$ at $k \ge k_0(w)$ (with explicit small $k_0$ for `010` and `0110`); (3) establishing positive lower density for `0^r 1` and `1 0^r` starting right at $E_{\mathrm{odd}}(8), E^*(8), E(16), E(32)$; and (4) proving a sharp modulus lower bound for triangular CRT left-isolation schemes alongside structural remarks on fixed-$k$ barriers.

### 1.1 Super-exponential upgrade of `GF-52` disjunctivity (zero external inputs)

**Theorem E2.1 (Sharp $(\log\log N)^2 \log\log\log N$ base-2 disjunctivity; Paper proof [with finite sanity checks], zero external inputs).**
Let $k \ge 1$, $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$, $w \in \{0, 1\}^\ell$ ($\ell \ge 1$) be any finite binary word, and $\varepsilon \in (0, \frac{1}{10})$. Then for all sufficiently large $N$ (depending on $k, w, \varepsilon$),
```math
\#\bigl\{0 \le n \le N - \ell : d_{n+1}(F; 2) \cdots d_{n+\ell}(F; 2) = w\bigr\}
  \ge N \exp\!\left(-\frac{1 + \varepsilon}{k} (\log\log N)^2 \log\log\log N\right).
```
In particular, this improves `GF-52`'s $\frac{37}{k}(\log\log N)^3$ (and Captain Sude's external Lean-verified $70{,}000(\log\log N)^3$ for $E(2)$) by an unbounded multiplicative factor $\frac{\log\log N}{\log\log\log N} \to \infty$ inside the exponent, using **zero external inputs**.

*Proof.* Fix $k \ge 1$, $w \in \{0, 1\}^\ell$, and $\delta \in (0, \frac{\varepsilon}{100})$. Encode $w$ as the odd integer $W := 2^{\ell + 1} + 2\,\mathrm{val}_2(w) + 1 \in [2^{\ell+1} + 1, 2^{\ell+2} - 1]$ (`1` $\cdot w \cdot$ `1`). Recall the **Odd-Target Guard-Bit Lemma** (`GF-52` Step 1): for **every** $\eta \in (-1, 1)$ (positive or negative), $\lfloor W + \eta \rfloor \in \{W - 1, W\}$ has middle $\ell$ bits identically equal to $w$.

Set $X := \lfloor (N - \ell - 2)/k \rfloor$ and $L := \log\log X$. Define the three parameters:
```math
J_0 := \left\lceil \frac{2 \log_2 \log X}{k} \right\rceil, \qquad
r := \lceil 4 \delta L \rceil, \qquad
R := \lfloor (1 + 5 \delta) L \rfloor + \ell + 4, \qquad
S := \left\lfloor \frac{R - 1}{k} \right\rfloor.
```
Notice that as $N \to \infty$, $R = (1 + 5\delta + o(1)) L$ and $S = \frac{1 + 5\delta + o(1)}{k} L$. Define the triangular prime counts $c_0 := r$ and $c_s := R - k s$ for $1 \le s \le S$, so the total number of planted primes is
```math
T_{\mathrm{pr}} := r + \sum_{s = 1}^{S} (R - k s)
  \le r + \frac{R^2}{2 k}
  = \frac{(1 + 5\delta)^2 + o(1)}{2 k} L^2.
```
Set the lower prime cutoff $P_{\min} := \lceil L^2 \log L \rceil$ and the upper cutoff $Y_{\mathrm{pr}} := \lceil 10 L^2 (\log L)^2 \rceil$. By elementary Chebyshev bounds ($\pi(y) \ge \frac{y}{2 \log y}$ for large $y$ and the trivial bound $\pi(P_{\min}) \le P_{\min}$), since $10 (\log L)^2 < L$ analytically for all sufficiently large $L$ (sanity-checked at $L \in \{2000, 10000, 100000\}$ in `scripts/phase27_lambert_frontier.py` Section 1.1) we have $\log Y_{\mathrm{pr}} \le 3 \log L$, hence
```math
\pi(Y_{\mathrm{pr}}) - \pi(P_{\min})
  \ge \frac{10 L^2 (\log L)^2}{6 \log L} - L^2 \log L - 1
  = \frac{2}{3} L^2 \log L - 1 > T_{\mathrm{pr}}
```
for all sufficiently large $N$. Select $T_{\mathrm{pr}}$ distinct primes strictly inside $(P_{\min}, Y_{\mathrm{pr}}]$ and partition them into pairwise disjoint sets $\mathcal{P}_0$ ($|\mathcal{P}_0| = r$) and $\mathcal{Q}_1, \ldots, \mathcal{Q}_S$ ($|\mathcal{Q}_s| = R - ks$). Set $P_0 := \prod_{p \in \mathcal{P}_0} p$ and $Q_s := \prod_{p \in \mathcal{Q}_s} p$.

**Innovation 1 (Linear squarefree planting modulus $M_0$).** Instead of squaring $P_0$ and $Q_s$ as in `GF-52`, form the **linear** modulus
```math
M_0 := 2 \cdot 3^W \cdot P_0 \prod_{s = 1}^{S} Q_s.
```
Since every planted prime $p \le Y_{\mathrm{pr}} = 10 L^2 (\log L)^2$ satisfies $\log p \le (2 + o(1)) \log L$,
```math
\log M_0
  = O_W(1) + \sum_{p \mid P_0 \prod Q_s} \log p
  \le T_{\mathrm{pr}} \cdot (2 + o(1)) \log L
  \le \frac{(1 + 5\delta)^2 + o(1)}{k} L^2 \log L.
```
By the Chinese Remainder Theorem, pick the unique residue $m_* \in [1, M_0]$ solving
```math
m_* \equiv 1 \pmod 2, \qquad
m_* \equiv 3^{W - 1} \pmod{3^W}, \qquad
m_* \equiv 0 \pmod{P_0}, \qquad
m_* \equiv +s \pmod{Q_s} \quad (1 \le s \le S),
```
and consider the progression $m_0(t) := m_* + M_0 t$ for $1 \le t \le T' := \lfloor (X - m_* - S_2)/M_0 \rfloor$, where $S_2 := \lceil (2 \log_2 X)/k \rceil$. Since $T' \asymp X / M_0 \ge N \exp(-\frac{(1+5\delta)^2 + o(1)}{k} L^2 \log L)$ while $\log T' = (1 - o(1)) \log X$, we have $\log\log T' = L + o(1)$. For every $t \le T'$, define the cofactor $u(t) := m_0(t) / (3^{W - 1} P_0)$ (coprime to $6$).

Because $M_0$ is linear in each planted prime $p \in \mathcal{P}_0 \cup \bigcup_{s=1}^S \mathcal{Q}_s$, exact divisibility $p \parallel (m_0(t) - s)$ (with $s = 0$ for $p \in \mathcal{P}_0$) fails for at most $\lceil T'/p \rceil \le T'/p + 1$ values of $t \le T'$. Summing over all $T_{\mathrm{pr}}$ planted primes (each $> P_{\min} = \lceil L^2 \log L \rceil$), the number of $t \le T'$ violating exact divisibility at *any* planted prime is at most
```math
\sum_{p} \left(\frac{T'}{p} + 1\right)
  \le \frac{T_{\mathrm{pr}}}{P_{\min}} T' + T_{\mathrm{pr}}
  = O\!\left(\frac{T'}{\log L}\right) = o(T').
```
Similarly, the number of $t \le T'$ for which $u(t)$ is divisible by $p^2$ for some prime $p \ge 5$ with $p \nmid M_0$ is at most $\sum_{5 \le p \le \sqrt{X}} \left(\frac{T'}{p^2} + 1\right) \le T' \sum_{p \ge 5} \frac{1}{p^2} + \sqrt{X} \le (0.0912 + o(1)) T' < 0.092 T'$ (since $\sum_{p \ge 5} p^{-2} = 0.091137\ldots < 0.0912$ and $\sqrt{X} = o(T')$, leaving $\ge 0.90 T' - o(T') > \frac{4}{5} T'$ survivors). Whenever $u(t)$ is squarefree and $p \parallel m_0(t)$ for all $p \in \mathcal{P}_0$, $m_0(t)$ is **odd**, $3^{W-1} \parallel m_0(t)$, and $m_0(t)/3^{W-1}$ is **squarefree**, whence for **all three** series $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$ (since $a_+(m) = \tau_{\mathrm{odd}}(m) = \tau(m)$ on odd $m$),
```math
a_F(m_0(t)) = W \cdot 2^{r + \omega(u(t))} \qquad \bigl(U_F(m_0(t)) = W,\quad V_F(m_0(t)) = r + \omega(u(t))\bigr).
```

**Innovation 2 (Elementary truncated Turán–Kubilius on $u(t)$ and $v_j(t)$ for $1 \le j \le J_0$).** Put $Y := T'^{1/4}$. For every integer $1 \le j \le J_0 = \lceil \frac{2\log_2 \log X}{k} \rceil$, write $g_j := \gcd(m_* + j, M_0)$ and $m_0(t) + j = g_j \cdot \tilde{v}_j(t)$ where $\gcd(\tilde{v}_j(t), M_0/g_j) = 1$, and split $\tilde{v}_j(t) = s_j(t) \cdot v_j(t)$ where $s_j(t)$ is the squarefull part of $\tilde{v}_j(t)$ and $v_j(t)$ is squarefree. Notice that since $P_{\min} > S + J_0 + 10$ for large $N$ and $m_* \equiv +s \pmod{Q_s}$, every prime $p \mid P_0 \prod_{s=1}^S Q_s$ divides $m_* - s_p$ for a unique $s_p \in \{0, \ldots, S\}$, so $p \mid (m_* + j)$ would force $p \mid (j + s_p) \in [1, S + J_0] < P_{\min}$, which is impossible; hence $g_j \mid 2 \cdot 3^W$ for every $1 \le j \le J_0$. Furthermore, because $T' = X^{1 - o(1)}$ gives $\frac{\log X}{\log Y} = 4 + o(1) < 5$ for all large $X$, any integer $n \le X$ has at most $5$ prime divisors exceeding $Y$; in particular $\omega_Y^*(u(t)) \le \omega(u(t)) \le \omega_Y^*(u(t)) + 5$ and $\omega(v_j(t)) \le \omega_Y^*(v_j(t)) + 5$ identically for every $1 \le j \le J_0$.

For any affine linear form $A t + B$ ($1 \le t \le T'$) with $\gcd(A, B) = 1$ and $Y = T'^{1/4}$, put $\omega_Y^*(n) := \sum_{p \le Y,\, p \nmid A,\, p \mid n} 1$. Direct expansion of the second central moment (4 elementary lines: $\sum_{t \le T'} \mathbf{1}_{p \mid (At+B)} = \frac{T'}{p} + O(1)$ and $\sum_{t \le T'} \mathbf{1}_{pq \mid (At+B)} = \frac{T'}{pq} + O(1)$ for distinct $p, q \le Y$ with $\sum_{p, q \le Y} 1 \le Y^2 = T'^{1/2} = o(T')$) gives:
```math
\mathbb{E}_{t \le T'}[\omega_Y^*(A t + B)] = E_Y + O(1), \qquad
\mathrm{Var}_{t \le T'}(\omega_Y^*(A t + B)) \le E_Y + O(1),
```
where $E_Y := \sum_{p \le Y,\, p \nmid A} \frac{1}{p} = \log\log Y + O(1) - \sum_{p \mid A,\, p \le Y} \frac{1}{p} = L + O(1)$ (since $\sum_{p \mid M_0} \frac{1}{p} \le \frac{1}{2} + \frac{1}{3} + \frac{T_{\mathrm{pr}}}{P_{\min}} = O(1)$!).
- Carrying the $+5$ large-prime offset explicitly ($\omega_Y^*(u(t)) \le \omega(u(t)) \le \omega_Y^*(u(t)) + 5$), $|\omega(u(t)) - L| > \delta L$ implies $|\omega_Y^*(u(t)) - E_Y| > \delta L - O(1)$; Chebyshev gives $\#\{t \le T' : |\omega(u(t)) - L| > \delta L\} \le \frac{L + O(1)}{(\delta L - O(1))^2} T' = O_\delta(T'/L) = o(T')$.
- Similarly, since $\omega(v_j(t)) \le \omega_Y^*(v_j(t)) + 5$, $\omega(v_j(t)) > (1 + \delta) L$ implies $\omega_Y^*(v_j(t)) - E_Y > \delta L - O(1)$; applying Chebyshev to each $\omega_Y^*(v_j(t))$ ($1 \le j \le J_0$) and summing over $1 \le j \le J_0 = O(\log L)$ yields
  ```math
  \#\bigl\{t \le T' : \exists j \in [1, J_0],\; \omega(v_j(t)) > (1 + \delta) L\bigr\}
    \le J_0 \cdot \frac{L + O(1)}{(\delta L - O(1))^2} T'
    = O_\delta\!\left(\frac{\log L}{L} T'\right) = o(T').
  ```
- For the squarefull parts $s_j(t)$ ($1 \le j \le J_0$), since $\sum_{s\text{ sqfull}} \frac{\log_2 \tau(s)}{s} < \infty$, Markov's inequality bounds $\mathbb{E}_{t \le T'}[\sum_{j=1}^{J_0} \log_2 \tau(s_j(t))] = O(J_0) = O(\log L)$, whence $\#\{t \le T' : \exists j \in [1, J_0],\, \log_2 \tau(s_j(t)) > \delta L\} \le O(\frac{\log L}{\delta L} T') = o(T')$.

**Innovation 3 (Three-zone right-tail split & left-isolation verification).** Take any $t \le T'$ outside the above $o(T') + 0.092 T'$ exceptions (leaving at least $\frac{4}{5} T'$ surviving indices $t$!). Let $n_0(t) := k m_0(t) - V_F(m_0(t)) = k m_0(t) - r - \omega(u(t))$, so $a_F(m_0(t)) 2^{-k m_0(t)} = W \cdot 2^{-n_0(t)}$.
1. *Left isolation ($1 \le s \le S$):* Because $m_* \equiv +s \pmod{Q_s}$, exact divisibility $Q_s \parallel (m_0(t) - s)$ holds for every $1 \le s \le S$, giving $2^{R - ks} \mid a_F(m_0(t) - s)$ and therefore
   ```math
   a_F(m_0(t) - s) 2^{n_0(t) - k(m_0(t) - s)}
     = \frac{a_F(m_0(t) - s)}{2^{R - ks}} \cdot 2^{R - r - \omega(u(t))} \in 2^{\ell + 2} \mathbb{Z},
   ```
   because $R - r - \omega(u(t)) \ge (1 + 5\delta) L + \ell + 4 - 4\delta L - (1 + \delta) L - 1 \ge \ell + 2$. For $s > S$, $k s \ge R$, so $a_F(m_0(t) - s) 2^{n_0(t) - k(m_0(t) - s)} = a_F(m_0(t) - s) 2^{k s - r - \omega(u(t))} \in 2^{\ell + 2} \mathbb{Z}$ automatically (with no prime planting needed). Thus every term $m < m_0(t)$ contributes an exact integer multiple of $2^{\ell + 2}$ to $2^{n_0(t)} F$ and leaves the $\ell + 2$ bits of $W$ completely untouched.
2. *Right tail $\eta(t) := \sum_{j \ge 1} a_F(m_0(t) + j) 2^{n_0(t) - k(m_0(t) + j)} = \sum_{j \ge 1} a_F(m_0(t) + j) 2^{-k j - r - \omega(u(t))}$ split into 3 zones:*
   - *Zone 1 ($1 \le j \le J_0 = \lceil \frac{2\log_2 \log X}{k} \rceil$):* Since $P_{\min} > S + J_0 + 10$ and $m_* \equiv +s \pmod{Q_s}$ ($s \ge 1$), NO prime $p \mid P_0 \prod_{s=1}^S Q_s$ divides $m_0(t) + j$ for any $1 \le j \le J_0$ (for $p \mid (m_* - s_p)$ and $p \mid (m_* + j)$ forces $p \mid (j + s_p) \in [1, S + J_0] < P_{\min}$!). Hence $g_j \mid 2 \cdot 3^W$, so $|a_F(m_0(t) + j)| \le \tau(m_0(t) + j) \le 2(W + 1) \tau(s_j(t)) 2^{\omega(v_j(t)) + 5} \le 64(W + 1) 2^{(1 + 2\delta) L}$. Meanwhile $r + \omega(u(t)) \ge 4\delta L + (1 - \delta) L = (1 + 3\delta) L$. Therefore Zone 1 is bounded deterministically on all surviving $t$ by
     ```math
     \sum_{j = 1}^{J_0} 64 (W + 1) 2^{-kj - \delta L} \le 64(W + 1) 2^{-\delta L} < \frac{1}{4}.
     ```
   - *Zone 2 ($J_0 < j \le J_1 := \lceil R^2 / k^2 \rceil$):* For large $N$, $P_{\min} = \lceil L^2 \log L \rceil > S + J_1 + 10$, so STILL no prime $p \mid P_0 \prod Q_s$ divides $m_0(t) + j$, whence $g_j \mid 2 \cdot 3^W$ and $\mathbb{E}_{t \le T'}[\tau(m_0(t) + j)] \le 2(W + 1) \mathbb{E}_{t \le T'}[\tau(\tilde{v}_j(t))] \ll_W \log X$ (by the elementary Dirichlet hyperbola bound on the progression $A t + B$ of length $T'$, $\sum_{t \le T'} \tau(At + B) \ll T' \log X$). Hence the average of Zone 2 over $t \le T'$ is at most
     ```math
     O_W(\log X) \sum_{j = J_0 + 1}^{J_1} 2^{-kj}
       \ll_W (\log X) \cdot 2^{-k J_0}
       \le (\log X) \cdot (\log X)^{-2}
       = O_W\!\left(\frac{1}{\log X}\right) = o(1).
     ```
   - *Zone 3 ($J_1 < j \le S_2 = \lceil \frac{2\log_2 X}{k} \rceil$):* Even if a prime of $P_0 \prod Q_s$ divides $m_0(t) + j$, because $M_0 / (2 \cdot 3^W)$ is **squarefree**, we have the deterministic bound $\tau(g_j) \le 2(W + 1) 2^{T_{\mathrm{pr}}}$. Meanwhile $k J_1 \ge R^2/k$ while $T_{\mathrm{pr}} \le \frac{R^2}{2k} + r$, so $k J_1 - T_{\mathrm{pr}} \ge \frac{R^2}{2k} - r > \frac{L^2}{3k}$ (verified algebraically in `scripts/phase27_lambert_frontier.py` Section 1.1). Thus the average of Zone 3 over $t \le T'$ is at most
     ```math
     O_W(\log X) \cdot 2^{T_{\mathrm{pr}} - k J_1}
       \ll_W (\log X) \cdot 2^{-L^2 / (3k)} = o(1).
     ```
   - *Far tail ($j > S_2$):* Deterministic bound $\tau(m) \le 2\sqrt{m}$ gives $\sum_{j > S_2} \tau(m_0(t) + j) 2^{-kj} = O(X^{-1/2}) < \frac{1}{4}$.

By Markov's inequality, Zones 2 and 3 exceed $\frac{1}{4}$ on $o(T')$ values of $t \le T'$. Hence at least $\frac{3}{4} T'$ values of $t \le T'$ satisfy $|\eta(t)| < \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = \frac{3}{4} < 1$, and the Odd-Target Guard-Bit Lemma produces an exact occurrence of $w$ at position $n_0(t) - \ell - 1 \in [0, N - \ell]$. Distinct $t \le T'$ produce strictly distinct indices $n_0(t)$ (since $m_0(t + 1) - m_0(t) = M_0 \gg \log X > V_F(m_0(t + 1))$). Choosing $\delta = \frac{\varepsilon}{15}$ yields $(1 + 5\delta)^2 < 1 + \varepsilon$, proving the stated lower count. $\square$

---

### 1.2 Unconditional positive lower word density for every finite binary word $w$ at $k \ge k_0(w)$

**Theorem E2.2 (Positive lower word density for every finite binary word at $k \ge k_0(w)$; Paper proof + Finite certificate; External input: 2-D Selberg upper-bound sieve, Halberstam–Richert Ch. 7 Thm 7.1 / `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2).**
1. *(General word theorem.)* For **every** finite binary word $w \in \{0, 1\}^\ell$ ($\ell \ge 1$) and **every** $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$, there exists an explicit threshold $k_0(w)$ such that for all integers $k \ge k_0(w)$,
   ```math
   \liminf_{N \to \infty} \frac{\#_w(N; F, 2)}{N} \ge \frac{\delta_W}{4 k} > 0,
   ```
   where $W = 2^{\ell + 1} + 2\,\mathrm{val}_2(w) + 1$ and $\delta_W > 0$ is the asymptotic density of odd integers $m$ with $U_F(m) = W$ realized by fixed-modulus prime-power planting (specifically $\delta_W \ge \frac{9}{\pi^2 3^W}$ via $3^{W-1} \parallel m$, or sharper composite factorizations such as $\delta_9 = \frac{1}{90 \pi^2}$ for $W = 9 = 3 \cdot 3$ via $3^2 5^2 \parallel m$ and $\delta_{15} = \frac{1}{2250 \pi^2}$ for $W = 15 = 3 \cdot 5$ via $3^2 5^4 \parallel m$).
2. *(Explicit small-$k_0$ certificates for natural words on $E_{\mathrm{odd}}(2^k)$ and $E(2^k)$.)* Certifying strict positivity of the survival bracket in the proof below (hence $\liminf_{N \to \infty} \#_w(N; F, 2)/N > 0$, without asserting the explicit rate $\delta_W/(4k)$ of part (1)) via the 20-shell 2-D Selberg sieve, 3-term Bonferroni $p_W$, and disjointness bad-source counting (`scripts/phase27_lambert_frontier.py` Section 1.2):
   - **`w = 010`** ($W = 1$, target set $\mathcal{P}_1 = \{m \ge 1 : \gcd(m, 6) = 1,\; p^2 \nmid m\ (\forall p \ge 5)\}$ of density $\delta_1 = \frac{3}{\pi^2}$): $\liminf_N \#_{\mathtt{010}}(N; F, 2)/N > 0$ unconditionally for all **$k \ge 92$** on $E_{\mathrm{odd}}(2^k)$ ($k_{\mathrm{req}} \le 91.0839$) and all **$k \ge 98$** on $E(2^k)$ ($k_{\mathrm{req}} \le 97.0533$).
   - **`w = 0110`** ($W = 3$, target set $\mathcal{P}_3$ with $3^2 \parallel m$ of density $\delta_3 = \frac{1}{3\pi^2}$): $\liminf_N \#_{\mathtt{0110}}(N; F, 2)/N > 0$ unconditionally for all **$k \ge 168$** on $E_{\mathrm{odd}}(2^k)$ ($k_{\mathrm{req}} \le 167.8120$) and all **$k \ge 176$** on $E(2^k)$ ($k_{\mathrm{req}} \le 175.6997$).

*Proof.*
(1) For $W \ge 3$, write $W = \prod_{i=1}^s q_i$ as a product of odd integers $q_i \ge 3$ ($s \ge 1$) and pick the first $s$ odd primes $p_1 = 3, p_2 = 5, \ldots, p_s$; for $W = 1$ (used in part (2)), set $s = 1, p_1 = 3, q_1 = 1$ (i.e. $3^0 \parallel m$, meaning $3 \nmid m$). Define the fixed-modulus target set
```math
\mathcal{P}_W := \Bigl\{m \ge 1 : m \text{ odd},\ p_i^{q_i - 1} \parallel m\ (1 \le i \le s),\ \text{and } p^2 \nmid m\ (\forall p > p_s)\Bigr\}.
```
Every $m \in \mathcal{P}_W$ is odd and satisfies $\tau(m) = W \cdot 2^{\omega_{> p_s}(m)}$, hence $U_F(m) = W$ and $V_F(m) = \omega_{> p_s}(m)$ identically for all three series $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$. The asymptotic density of $\mathcal{P}_W$ is strictly positive:
```math
\delta_W = \frac{1}{2} \left(\prod_{i = 1}^{s} \frac{p_i - 1}{p_i^{q_i}}\right) \prod_{p > p_s} \left(1 - \frac{1}{p^2}\right)
  = \frac{4}{\pi^2} \prod_{i = 1}^{s} \frac{p_i - 1}{p_i^{q_i} (1 - p_i^{-2})} > 0
```
(which evaluates to $\frac{3}{\pi^2}$ for $W = 1$ via $q_1 = 1$, $\frac{1}{3\pi^2}$ for $W = 3$, $\frac{9}{\pi^2 3^W}$ for $s = 1$, $\frac{1}{90 \pi^2}$ for $W = 9 = 3 \cdot 3$, and $\frac{1}{2250 \pi^2}$ for $W = 15 = 3 \cdot 5$; note that taking all odd squarefree integers for $W = 1$, i.e. $s = 0$, gives density $\frac{4}{\pi^2} > \frac{3}{\pi^2}$ and slightly lower thresholds, while $\mathcal{P}_1$ keeps a uniform $p_1 = 3$ specification and conservative valid thresholds).

Let $n(m) := k m - V_F(m)$ be the displaced arrival column of $m$. Fix a far-tail cutoff $j_0 := \lceil \log_2(8 C_{U, F} / \delta_W) \rceil$ (independent of $k$!) and left clearance $L_{\mathrm{left}} := \ell + 1$ (for general odd-target guard-bit words, or $L_{\mathrm{left}} = 1$ for `010`, $L_{\mathrm{left}} = 2$ for `0110` on the positive series $E(2^k), E_{\mathrm{odd}}(2^k)$). Observe the **Valuation-Displacement Isolation Principle**:
- Every active source $m' \ne m$ landing at $n(m') \le n(m) - (L_{\mathrm{left}} + 1)$ contributes $a_F(m') 2^{n(m) - k m'} = \pm U_F(m') 2^{n(m) - n(m')} \in 2^{L_{\mathrm{left}} + 1} \mathbb{Z}$, regardless of its sign, its size, or even whether $m' > m$!
- If **no** active source $m' \ne m$ lands in the window $[n(m) - L_{\mathrm{left}},\, n(m) + j_0]$ (length $L_{\mathrm{win}} := L_{\mathrm{left}} + j_0 + 1$), AND the far right tail $\eta(m) := \sum_{r > j_0} C_k(n(m) + r) 2^{-r}$ satisfies $|\eta(m)| < 1$ (or $< \frac{1}{2}$ for `010`/`0110` without bottom guard bit), then the Odd-Target Guard-Bit Lemma guarantees an exact occurrence of $w$ at position $n(m) - \ell - 1$!

Now bound the three failure events over $M = \lfloor N/k \rfloor$:
1. *Far-tail Markov bound:* $\sum_{n = 1}^N \sum_{r > j_0} |C_k(n + r)| 2^{-r} \le 2^{-j_0} \sum_{j = 1}^{N + j_0} |C_k(j)| = (2^{-j_0} C_{U, F} + o(1)) M$. By Markov's inequality, the number of columns $n \le N$ with $|\sum_{r > j_0} C_k(n + r) 2^{-r}| \ge \frac{1}{2}$ (hence also $\ge 1$) is at most $(2 \cdot 2^{-j_0} C_{U, F} + o(1)) M \le (\frac{\delta_W}{4} + o(1)) M$ — **with $k$ cancelling out completely!**
2. *Dyadic-block good set $\mathcal{G}$, truncation independence, and disjointness bad-source penalty:* Fix $\varepsilon > 0$ small, choose $p_1 > p_s$ with $\sum_{p > p_1} p^{-2} < \varepsilon$, and choose $u = u(\delta_W)$ and $B = B(\delta_W)$ large enough (using $p_W(u, B) \le \frac{(\ln u)^{B+1}}{(B+1)!} \to 0$ super-exponentially in $B$ and $p_{\mathrm{sm}}(u, \frac{9}{20}) \to 0$ exponentially in $u$) so that $(L_{\mathrm{left}} + 1)(p_{\mathrm{sm}} + p_W) < \frac{\delta_W}{4}$. Replace $\mathcal{P}_W$ by its $p \le p_1$ truncation $\widetilde{\mathcal{P}}_W := \{m \ge 1 : m \text{ odd},\, p_i^{q_i - 1} \parallel m\ (1 \le i \le s),\, p^2 \nmid m\ (\forall p \in (p_s, p_1])\}$ of density $\tilde{\delta}_W = \delta_W(1 + O(1/p_1))$. Because every $m \in \mathcal{G}$ already satisfies $p^2 \nmid m$ for all $p > p_1$, we have $\mathcal{P}_W \cap \mathcal{G} = \widetilde{\mathcal{P}}_W \cap \mathcal{G}$ identically; moreover, $\widetilde{\mathcal{P}}_W$ depends exclusively on primes $\le p_1$, whereas the bad events $u_\ell(m) > M_\ell^\alpha$ and $W_\ell(m) \ge B + 1$ depend exclusively on primes $> p_1$ (coprime to $\prod_{p \le p_1} p$), yielding $|\mathcal{P}_W \cap \mathcal{G}| = |\widetilde{\mathcal{P}}_W \cap \mathcal{G}| \ge \delta_W (1 - p_{\mathrm{sm}} - p_W - O(\varepsilon)) M$. Let $\mathcal{P}_W^{\mathrm{iso}} := \{m \in \mathcal{P}_W \cap \mathcal{G} : \text{no } m' \in \mathcal{G} \setminus \{m\} \text{ lands in } [n(m) - L_{\mathrm{left}},\, n(m) + j_0]\}$. Because the forward intervals $\{[n(m), n(m) + j_0] : m \in \mathcal{P}_W^{\mathrm{iso}}\}$ are **pairwise disjoint** and the left shifts $\{n(m) - i\}$ ($1 \le i \le L_{\mathrm{left}}$) are pairwise distinct for each $i$, **each bad source $m'' \in \mathrm{Bad}$ hits at most $L_{\mathrm{left}} + 1$ elements of $\mathcal{P}_W^{\mathrm{iso}}$** (a valid conservative upper bound; in fact at most $2$ whenever $j_0 \ge L_{\mathrm{left}}$, since isolated targets are then separated by $> j_0 \ge L_{\mathrm{left}}$).
3. *2-D Selberg collision bound:* Exactly as in `GF-51` Theorem C4.2 (using the 2-D Selberg upper-bound sieve, Halberstam–Richert Ch. 7 Thm 7.1 / `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2; note that excluded primes $p \mid d u_1 u_2$ only *increase* the probabilistic normalization $G(\sqrt{D}, z) V(z) = \Pr(\prod_{\text{chosen}} p < \sqrt{D})$ by monotone coupling, so the upper multiplier $1/\sigma_2(s)$ holds uniformly in the excluded primes), summing over the $L_{\mathrm{win}}$ shifts $j \in \{-L_{\mathrm{left}}, \ldots, j_0\}$ and $(2B - 1)$ values of $\Delta_W \in \{-(B-1), \ldots, B-1\}$ bounds the number of pairs $(m, m') \in (\mathcal{P}_W \cap \mathcal{G}) \times \mathcal{G}$ with $n(m') - n(m) = j$ by
   ```math
   \left(\frac{\delta_W \cdot L_{\mathrm{win}} \cdot (2B - 1) \cdot \mathrm{eff}_{\sigma_2}(u, \alpha)}{k} + O(\varepsilon) + o(1)\right) M.
   ```
Combining (1)–(3) and letting $N \to \infty$ followed by $\varepsilon \to 0$, the surviving good isolated target count satisfies
```math
\liminf_{N \to \infty} \frac{\#_w(N; F, 2)}{M}
  \ge \delta_W (1 - p_{\mathrm{sm}} - p_W) - (L_{\mathrm{left}} + 1)(p_{\mathrm{sm}} + p_W) - 2 \cdot 2^{-j_0} C_{U, F} - \frac{\delta_W L_{\mathrm{win}} (2B - 1) \mathrm{eff}_{\sigma_2}}{k}.
```
Choosing $k \ge k_0(w)$ large enough makes the RHS exceed $\frac{\delta_W}{4}$, yielding $\liminf_N \#_w(N; F, 2)/N \ge \frac{\delta_W}{4 k} > 0$.

(2) Applying the exact positivity condition $\mathrm{RHS} > 0$ above (giving $\liminf_N \#_w(N; F, 2)/N > 0$) with $u = 11, B = 4$ (3-term Bonferroni $p_W$ on $n_{\mathrm{grid}} = 220$) for $W = 1$ ($\delta_1 = \frac{3}{\pi^2}$, $j_0 = 6$ for $E_{\mathrm{odd}}$, $j_0 = 7$ for $E$) and $u = 13, B = 6$ (union $I_7$ on $n_{\mathrm{grid}} = 208$) for $W = 3$ ($\delta_3 = \frac{1}{3\pi^2}$, $j_0 = 10$), `scripts/phase27_lambert_frontier.py` Section 1.2 certifies the stated pure-`Fraction` thresholds $k_{\mathrm{req}} \le 91.0839, 97.0533, 167.8120, 175.6997$. $\square$

---

### 1.3 Small-$k$ positive lower density of `0^r 1` and `1 0^r` starting at $E_{\mathrm{odd}}(8), E^*(8), E(16), E(32)$

**Theorem E2.3 (Small-$k$ positive lower density of `0^r 1` and `1 0^r`; Paper proof + Finite certificate; External input: `GF-42` Thm B1.3(1) / 2-D Fundamental Lemma).**
Let $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E^*(2^k)\}$ with odd-part mean $C_U$ and binary digit-sum mean $C_{\mathrm{pop}}$ ($C_U = C_{\mathrm{pop}} = 1$ for $E^*$). For every integer $r \ge 2$, whenever
```math
k > C_U + (r - 1) C_{\mathrm{pop}},
```
both binary words $\mathtt{0}^r\mathtt{1}$ and $\mathtt{1}\mathtt{0}^r$ (length $r + 1$) occur with **strictly positive lower asymptotic density** in $F$:
```math
\liminf_{N \to \infty} \frac{\#_{\mathtt{0}^r\mathtt{1}}(N; F, 2)}{N} > 0, \qquad
\liminf_{N \to \infty} \frac{\#_{\mathtt{1}\mathtt{0}^r}(N; F, 2)}{N} > 0.
```
In particular (`scripts/phase27_lambert_frontier.py` Section 1.3):
- **`001` and `100` ($r = 2$):** unconditional positive lower density on **$E_{\mathrm{odd}}(8)$** ($k \ge 3$, $C_{U,\mathrm{odd}} + C_{\mathrm{pop,odd}} \le 2.580260 < 3$), **$E^*(8)$** ($k \ge 3$, $1 + 1 = 2 < 3$), and **$E(16)$** ($k \ge 4$, $C_U + C_{\mathrm{pop}} \le 3.480492 < 4$).
- **`0001` and `1000` ($r = 3$):** unconditional positive lower density on **$E_{\mathrm{odd}}(16)$** ($k \ge 4$, $\le 3.757799 < 4$), **$E^*(16)$** ($k \ge 4$, $1 + 2 = 3 < 4$), and **$E(32)$** ($k \ge 5$, $\le 4.884268 < 5$).

*Proof.* Recall from `GF-42` Lemma B1.2 that the set of dead positions $\mathcal{D}_N := \{1 \le j \le N : C_k(j) = 0 \text{ and } c_j = 0\}$ satisfies $d_j(F; 2) = 0$ on $\mathcal{D}_N$ and $|\mathcal{D}_N| \ge (1 - C_U/k - o(1)) N$, while the total count of `1`-bits satisfies $N_1 := \#\{1 \le j \le N : d_j(F; 2) = 1\} \le (C_{\mathrm{pop}}/k + o(1)) N$. Partition the set of `0`-bits $\{1 \le j \le N : d_j = 0\}$ into maximal contiguous runs of `0`s; there are at most $N_1 + 1$ such runs, so *short* runs (length $\le r - 1$) cover at most $(r - 1)(N_1 + 1) \le \bigl((r - 1) C_{\mathrm{pop}}/k + o(1)\bigr) N$ positions in total.

Now fix a large integer $G \ge 1$ and observe the following deterministic carry-vanishing property: suppose $j \in \mathcal{D}_N$ (so $c_j = 0$) and $d_{j + 1} = \cdots = d_{j + G} = 0$. Summing the binary carry recurrence $2 c_{i - 1} = C_k(i) + c_i$ over $i = j + 1, \ldots, j + G$ yields
```math
0 = 2^G c_j = c_{j + G} + \sum_{s = 1}^{G} 2^{G - s} C_k(j + s).
```
Because $c_{j + G} \ge 0$ and $C_k(j + s) \ge 0$ for every $s$, this forces $C_k(j + 1) = \cdots = C_k(j + G) = 0$ identically! Therefore every $j \in \mathcal{D}_N$ whose `0`-run continues for at least $G$ steps to the right generates an **empty $G$-window** $[j + 1, j + G]$ with $Z_{j + 1, G} = 0$.

By `GF-42` Theorem B1.3(1) (2-D Fundamental Lemma), the fraction of $j \le N$ with $Z_{j+1, G} = 0$ is $\le \varepsilon(G) + o(1)$ where $\varepsilon(G) \to 0$ as $G \to \infty$! Choose $G$ large enough that $\varepsilon(G) < \frac{1}{2}\delta_r$, where $\delta_r := (1 - \frac{C_U + (r - 1) C_{\mathrm{pop}}}{k}) > 0$. Then:
- At least $(1 - C_U/k - \varepsilon(G) - o(1)) N$ positions $j \in \mathcal{D}_N$ have a `1`-bit within distance $\le G$ to their right (i.e. lie in a `0`-run whose remaining suffix to the right has length $\le G$);
- At most $((r - 1) C_{\mathrm{pop}}/k + o(1)) N$ of these lie in a short `0`-run of total length $\le r - 1$;
- All remaining $\ge (\delta_r - \varepsilon(G) - o(1)) N \ge (\frac{1}{2}\delta_r - o(1)) N$ positions lie inside the last $G$ entries of maximal `0`-runs of total length $\ge r$!
- Since each maximal `0`-run of length $\ge r$ contributes at most $G$ such positions, there are at least $\frac{\delta_r}{2 G} N - o(N)$ distinct maximal `0`-runs of length $\ge r$ inside $[1, N]$. Each such run ends with an exact occurrence of $\mathtt{0}^r\mathtt{1}$ and (except possibly the first run) begins with an exact occurrence of $\mathtt{1}\mathtt{0}^r$. $\square$

---

### 1.4 Triangular CRT modulus lower bound & fixed-$k$ structural remarks (Objective 4)

**Proposition E2.4 (Sharp modulus lower bound for single-source triangular CRT left-isolation; Paper proof, zero external inputs, Objective 4).**
Fix an integer $k \ge 1$. For any integer height $R \ge k + 1$, put $S := \lfloor (R - 1)/k \rfloor$. Call a pair $(M_0, m_*)$ ($M_0 \in \mathbb{Z}_{\ge 1}$, $m_* \in \mathbb{Z}$) a **single-source triangular CRT left-isolation scheme at height $R$** if the generic prime-power divisibilities forced by $M_0$ at $m_* - s$ — namely $a_p(s) := \min(v_p(M_0), v_p(m_* - s))$ (with $v_p(0) = \infty$) — supply at least $R - ks$ powers of $2$ in $\tau(m - s)$ for every $1 \le s \le S$:
```math
\sum_{p \mid M_0} v_2\bigl(a_p(s) + 1\bigr) \ge R - k s \qquad (1 \le s \le S).
```
Then as $R \to \infty$ (with $k$ fixed), every such scheme satisfies
```math
\log M_0 \ge \frac{1 - o(1)}{k} R^2 \log R.
```

*Proof.* For each prime $p \mid M_0$, pick an offset $s_p^* \in \{1, \ldots, S\}$ maximizing $a_p(s)$, and put $b_p := v_2(a_p(s_p^*) + 1) \ge 0$. For any $s \in \{1, \ldots, S\} \setminus \{s_p^*\}$ and any integer $b \ge 1$, having $v_2(a_p(s) + 1) \ge b$ implies $a_p(s_p^*) \ge a_p(s) \ge 2^b - 1$, hence $p^{2^b - 1} \mid \gcd(m_* - s, m_* - s_p^*) \mid (s - s_p^*)$. In $\{1, \ldots, S\} \setminus \{s_p^*\}$, the number of $s \equiv s_p^* \pmod{p^{2^b - 1}}$ is at most $\lfloor (S - 1) / p^{2^b - 1} \rfloor$ (which vanishes whenever $p > S$!). Summing over all $p \mid M_0$ and all $s \ne s_p^*$ gives
```math
\sum_{p \mid M_0} \sum_{\substack{1 \le s \le S \\ s \ne s_p^*}} v_2\bigl(a_p(s) + 1\bigr)
  \le \sum_{p \le S} \sum_{b \ge 1} \left\lfloor \frac{S - 1}{p^{2^b - 1}} \right\rfloor
  \le S \sum_{p \le S} \left(\frac{1}{p} + \frac{2}{p^3}\right)
  = O(S \log\log S).
```
Consequently,
```math
T_0 := \sum_{p \mid M_0} b_p
  \ge \sum_{s = 1}^{S} (R - k s) - O(S \log\log S)
  = \frac{1 - o(1)}{2 k} R^2.
```
Now $2^{b_p} \mid (a_p(s_p^*) + 1)$ implies $v_p(M_0) \ge a_p(s_p^*) \ge 2^{b_p} - 1 = \sum_{j = 0}^{b_p - 1} 2^j$ for every $p \mid M_0$ with $b_p \ge 1$, so
```math
\log M_0 \ge \sum_{p \mid M_0} \sum_{j = 0}^{b_p - 1} 2^j \log p.
```
Fix any $\delta \in (0, \frac{1}{2})$ and let $C_{\mathrm{Ch}} > 0$ be an elementary Chebyshev constant with $\pi(y) \le C_{\mathrm{Ch}} y / \log y$ for all $y \ge 2$. Set $Y_\delta := \frac{\delta}{2 C_{\mathrm{Ch}}} T_0 \log T_0$. The number of pairs $(p, j)$ ($p$ prime, $j \ge 0$) satisfying $2^j \log p \le \log Y_\delta$ is at most $\pi(Y_\delta) + \sum_{j \ge 1} \pi(Y_\delta^{2^{-j}}) \le (\frac{\delta}{2} + o(1)) T_0 < \delta T_0$ for all large $R$. Hence at least $(1 - \delta) T_0$ of the $T_0$ pairs $(p, j)$ ($p \mid M_0$, $0 \le j < b_p$) satisfy $2^j \log p > \log Y_\delta = \log T_0 + O_\delta(\log\log T_0) = (2 - o(1)) \log R$, giving $\log M_0 \ge (1 - \delta - o(1)) \frac{1}{k} R^2 \log R$. Since $\delta > 0$ is arbitrary, $\log M_0 \ge \frac{1 - o(1)}{k} R^2 \log R$. $\square$

**Remarks E2.4a–E2.4b (Structural / heuristic diagnosis — NOT `Paper proof`; excluded from registry `Paper proof` scope).**
- **Remark E2.4a (Comparison with Theorem E2.1):** In single-source CRT word planting where the left-isolation height $R$ is set at the typical valuation scale $R = (1 + o(1))\log\log N$ (to keep the Zone-1 right tail controlled against $2^{v_2(\tau(m_0))}$), Proposition E2.4 gives $\log M_0 \ge \frac{1 - o(1)}{k} (\log\log N)^2 \log\log\log N$, matching Theorem E2.1's exact leading constant $\frac{1}{k}$. This does not prove that every conceivable non-CRT word-finding method must take height $R \sim \log\log N$.
- **Remark E2.4b (First-moment Bonferroni diagnosis for fixed-$k$ isolation):** In Theorem E2.2's union-bound survival estimate, clearing a displacement window $[n(m) - L_{\mathrm{left}}, n(m) + j_0]$ of length $L_{\mathrm{win}} = L_{\mathrm{left}} + j_0 + 1$ against mean intensity $1/k$ yields a first-moment factor $1 - \frac{L_{\mathrm{win}}}{k} \le 0$ whenever $L_{\mathrm{win}} \ge k$. In a Poisson($1/k$) comparison model, the void probability $e^{-L_{\mathrm{win}}/k}$ remains strictly positive for every $L_{\mathrm{win}}$. Structurally, this diagnoses why union-bound pair-correlation arguments of the Theorem E2.2 form cannot reach arbitrarily long words at fixed small $k$ (e.g. $E(8)$ or $E(2)$) without lower bounds on all-order mesoscopic void probabilities.

---

## 2. Track E3: The $E^*(4)$ Boundary — Unconditional $\gg N / (\log N)^6$ Collisions & Weaker Sufficient `LLB` Criterion

Recall that `GF-51` Theorem C3.1 proved `PUB(C)` unconditionally (via the 3-D Fundamental Lemma), leaving `LLB(c)` as the sole missing input in `GF-41` Theorem 4.3 for simple nonnormality of $E^*(4)$, while `GF-51` Theorem C3.3 proved $\gg N / (\log N)^{50}$ collisions using general linear-forms Maynard–Tao / Polymath8b at $k = 50$ (relying on Bombieri–Vinogradov). We now slash the exponent from $50$ down to **$6$** while **completely eliminating Bombieri–Vinogradov, Maynard–Tao, and Polymath8b**, establish a weaker (averaged, single-subsequence) sufficient `LLB` criterion, and diagnose the two-point parity bottleneck.

### 2.1 Unconditional $\gg N / (\log N)^6$ bounded-shift collisions for $E^*(4)$ (zero Bombieri–Vinogradov)

**Theorem E3.1 (Unconditional $\gg N / (\log N)^6$ bounded-shift collisions for $E^*(4)$; Paper proof + Finite certificate; External inputs: $6$-D Selberg upper-bound sieve at polynomial level $\theta = 1$ [Halberstam–Richert Ch. 7 Thm 7.1; `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2] and Fundamental Lemma [Halberstam–Richert Thm 2.5]).**
For all sufficiently large $N$,
```math
\#\bigl\{n \le N : \exists d \in \{30, 60, 90, 120, 150\},\; q(n + d) = q(n)\bigr\}
  \gg \frac{N}{(\log N)^6},
```
where $q(n) = 2n - \omega(n)$. This beats `GF-51` Theorem C3.3's $N / (\log N)^{50}$ by **44 powers of $\log N$**, uses shifts $d \le 150$, and requires **only** the classical $6$-dimensional Selberg upper-bound sieve and Fundamental Lemma at trivial polynomial level $\theta = 1$ (no Bombieri–Vinogradov, no Maynard–Tao, no Polymath8b).

*Proof.*
**Step 1 (Admissible $6$-tuple CRT planting with shifts $30 i$, $0 \le i \le 5$).** Put $k = 6$ and $B_6 = 2 \cdot 3 \cdot 5 = 30$. Choose $0 + 60 + 120 + 180 + 240 + 300 = 900$ distinct primes strictly exceeding $5 B_6 = 150$ and partition them into pairwise disjoint sets $S_0 = \emptyset, S_1, \ldots, S_5$ with $|S_i| = 2 i B_6 = 60 i$ ($0 \le i \le 5$; `scripts/phase27_lambert_frontier.py` Section 2.2 verifies $> 900$ such primes exist below $10{,}000$). Set $P_i := \prod_{p \in S_i} p$ ($P_0 = 1$), $Q := \prod_{i=1}^5 P_i^2$, and pick $m_0 \in [1, B_6 Q]$ satisfying $m_0 \equiv 1 \pmod{30}$ and $m_0 \equiv P_i - 30 i \pmod{P_i^2}$ ($1 \le i \le 5$). For $m = m_0 + 30 Q t$, the six affine linear forms $L_i(t) := a_i t + b_i$ with $a_i := \frac{30 Q}{P_i}$ and $b_i := \frac{m_0 + 30 i}{P_i}$ ($0 \le i \le 5$) satisfy:
- $\gcd(a_i, b_i) = 1$ and pairwise linear independence $a_i b_j - a_j b_i = \frac{900 Q (j - i)}{P_i P_j} \ne 0$ ($i \ne j$);
- **Admissibility:** for $p \in \{2, 3, 5\}$, $p \mid a_i$ and $b_i = (m_0 + 30 i)/P_i \equiv P_i^{-1} \not\equiv 0 \pmod p$ (since $m_0 \equiv 1 \pmod{30}$ and $\gcd(P_i, 30) = 1$, giving zero roots); for $p \mid P_j$, $p \mid a_i$ ($i \ne j$) and $P_i b_i = m_0 + 30 i \equiv P_j + 30(i - j) \equiv 30(i - j) \not\equiv 0 \pmod p$ because $p > 150 \ge 30 |i - j|$ (zero degenerate roots); for every other prime $p \ge 7$, $\prod_{i=0}^5 L_i(t)$ has at most $6 < p$ roots modulo $p$ (this algebraic argument holds for all primes $p$, and Section 2.2 additionally checks admissibility across all $p \le 200$ on a scaled structural $6$-tuple realization with $|S_i| = i$);
- Exact collision identity: since $30 i \equiv 0 \pmod{30}$, $m + 30 i$ is coprime to $30$ and $P_i \parallel (m + 30 i)$, giving $\omega(m + 30 i) = 60 i + \omega(L_i(t))$ and hence
  ```math
  q(m + 30 i) = 2(m + 30 i) - \omega(m + 30 i) = 2 m - \omega(L_i(t)) \qquad (0 \le i \le 5,\ t \ge 0).
  ```

**Step 2 (Convex Richert prime weight & Sum-Pigeonhole Principle).** Set $T := \lfloor (N - 150 - m_0)/(30 Q) \rfloor \asymp N$, $u = 23$, $z := T^{1/23}$, and $\gamma := \frac{57}{100}$. Define the sifted set
```math
\mathcal{S} := \left\{1 \le t \le T : \gcd\!\left(\prod_{i = 0}^{5} L_i(t),\; P(z)\right) = 1\right\}, \qquad
P(z) := \prod_{p < z} p.
```
For every positive integer $n \le C_0 T$ (with $C_0 = \max_i (a_i + b_i) = O(1)$) and every prime $p \mid n$: $1 - \frac{\log p}{\gamma \log T} < 0$ whenever $p > T^\gamma$. Dropping all primes $p > T^\gamma$ only increases the sum, so defining the nonnegative Richert linear weight
```math
W_\gamma(n) := \sum_{\substack{p \mid n \\ p \le T^\gamma}} \left(1 - \frac{\log p}{\gamma \log T}\right) \ge 0,
```
we have simultaneously $W_\gamma(n) \ge 0$ AND
```math
W_\gamma(n) \ge \sum_{p \mid n} \left(1 - \frac{\log p}{\gamma \log T}\right)
  = \omega(n) - \frac{\log \mathrm{rad}(n)}{\gamma \log T}
  \ge \omega(n) - \frac{1}{\gamma} - O\!\left(\frac{1}{\log T}\right).
```
Combining both lower bounds yields the **convex piecewise-linear bound**
```math
W_\gamma(n) \ge \Phi_\gamma(\omega(n)) - O\!\left(\frac{1}{\log T}\right), \qquad
\Phi_\gamma(m) := \max\!\left(0,\; m - \frac{1}{\gamma}\right).
```
Now suppose $t \in \mathcal{S}$ has **no** collision among $q(m + 30 i)$ ($0 \le i \le 5$). Then $\omega(L_0(t)), \ldots, \omega(L_5(t))$ are six **pairwise distinct** positive integers ($\ge 1$ since $L_i(t) \ge 2$ for $t \ge 1$). Because $\Phi_\gamma(m)$ is non-decreasing in $m$,
```math
\frac{1}{6} \sum_{i = 0}^{5} W_\gamma(L_i(t))
  \ge \frac{1}{6} \sum_{m = 1}^{6} \max\!\left(0,\; m - \frac{100}{57}\right) - O\!\left(\frac{1}{\log T}\right)
  = \frac{320}{171} - O\!\left(\frac{1}{\log T}\right)
  \ge 1.871345 - o(1).
```

**Step 3 ($6$-D Selberg upper-bound sieve + 1-step elementary Buchstab lower bound at polynomial level $\theta = 1$).** Let $V(z) := \prod_{p < z}(1 - \frac{\nu(p)}{p}) \asymp (\log T)^{-6}$, where $\nu(p) < p$ is the number of roots of $\prod_{i=0}^5 L_i(t) \equiv 0 \pmod p$ ($\nu(p) = 6$ for all $p > C_1$).
1. *Upper bound on $\sum_{t \in \mathcal{S}} W_\gamma(L_i(t))$:* Fix $i \in \{0, \ldots, 5\}$ and a prime $p \in [z, T^\gamma]$ (automatically $p \nmid P(z)$ and $p \nmid a_i$ for large $T$). On the progression $\{t \le T : p \mid L_i(t)\}$ of length $T/p + O(1)$, every prime $q < z$ is coprime to $p$, so the local density $\nu(q)/q$ is unchanged. Applying the **$6$-dimensional Selberg upper-bound sieve** (Halberstam–Richert, *Sieve Methods*, Academic Press, 1974, Ch. 6–7, Theorem 7.1; Friedlander–Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57, 2010, Ch. 7, Theorem 7.1 & §7.2; *External input*) at level $D_p := \frac{T}{p (\log T)^{30}}$ gives total remainder (since $\nu(d) \le 6^{\omega(d)}$) $\sum_{d \le D_p} 3^{\omega(d)} \nu(d) \le \sum_{d \le D_p} 18^{\omega(d)} \ll D_p (\log D_p)^{17} \le \frac{T}{p (\log T)^{13}}$ (summing over $p \in [z, T^\gamma]$ yields $O(T \log\log T / (\log T)^{13}) = o(T V(z))$!) and sifting parameter $s_p := \frac{\log D_p}{\log z} = (1 - \alpha) u - o(1)$ where $\alpha := \frac{\log p}{\log T} \in [1/u, \gamma]$. Summing over $p \in [z, T^\gamma]$ by elementary partial summation against Mertens' theorem $\sum_{p \le x} \frac{1}{p} = \log\log x + M + O(1/\log x)$ yields
   ```math
   \sum_{t \in \mathcal{S}} W_\gamma(L_i(t))
     \le T V(z) \left(\int_{1/u}^{\gamma} \left(1 - \frac{\alpha}{\gamma}\right) \frac{1}{\sigma_6((1 - \alpha) u)} \frac{d\alpha}{\alpha} + o(1)\right).
   ```
2. *1-step elementary Buchstab lower bound on $|\mathcal{S}|$:* Write $|\mathcal{S}| = S(\mathcal{A}, z)$ with $z = T^{1/u}$. Applying the exact Buchstab identity $S(\mathcal{A}, z) = S(\mathcal{A}, z_0) - \sum_{z_0 \le p < z} S(\mathcal{A}_p, p)$ with $z_0 = T^{1/(\log\log T)^2}$ (where the **Fundamental Lemma of the Combinatorial Sieve**, Halberstam–Richert Theorem 2.5, *External input*, gives $S(\mathcal{A}, z_0) = (1 + o(1)) T V(z_0)$) and bounding each $S(\mathcal{A}_p, p)$ from above by the $6$-D Selberg sieve at level $D_p = \frac{T}{p (\log T)^{30}}$ (parameter $\frac{\log D_p}{\log p} = t - 1 - o(1)$ where $p = T^{1/t}$, $t > u$, and total remainder $O(T \log\log T / (\log T)^{13}) = o(T V(z))$), partial summation against Mertens' theorem ($V(p) \sim (t/u)^6 V(z)$ and $d(\sum_{p \le T^{1/t}} \frac{1}{p}) = -\frac{dt}{t}$) yields
   ```math
   |\mathcal{S}| \ge T V(z) \bigl(f_6^{\mathrm{Buch}}(u) - o(1)\bigr), \qquad
   f_6^{\mathrm{Buch}}(u) := 1 - 6 u^{-6} \int_{u}^{\infty} t^5 \left(\frac{1}{\sigma_6(t - 1)} - 1\right) dt.
   ```

**Step 4 (Zero-wrapping pure-integer certification of $\sigma_6(s)$, $f_6^{\mathrm{Buch}}(23)$, and the Richert integral).** To avoid the $s^{12}$ wrapping amplification of forward ODE interval stepping on $s^{-6} \sigma_6(s)$, `scripts/phase27_lambert_frontier.py` Section 2 exploits two exact analytical identities:
1. *Exact $6$-fold Dickman convolution (`build_sigma_k_lo_conv`):* Because $\mathcal{L}[\sigma_k](z) = \frac{1}{z}\exp(-k \int_0^{2z} \frac{1 - e^{-u}}{u}\, du) = \frac{1}{z} (\mathcal{L}[\sigma_1'](z))^k$ where $\sigma_1'(2v) = \frac{e^{-\gamma}}{2}\rho(v)$ (with $\rho$ the Dickman function satisfying $v \rho'(v) = -\rho(v - 1)$), $\sigma_6(s)$ is the **exact $6$-fold probability convolution CDF** of $p_1(s) = \frac{e^{-\gamma}}{2}\rho(s/2) \ge 0$. Moreover, $\rho$ is $C^1$ and strictly **convex** on $[1, \infty)$ ($\rho''(v) = 1/v^2 > 0$ on $(1, 2)$, $\rho'(2^-) = \rho'(2^+) = -\frac{1}{2}$, and $v\rho''(v) = -\rho'(v - 1) - \rho'(v) > 0$ on $(2, \infty)$). Hence Jensen's midpoint inequality on $v \rho(v) = \int_{v-1}^v \rho(t)\, dt$ and on bin masses $q_i = e^{-\gamma} \int_{ih}^{(i+1)h} \rho(v)\, dv$ (placed at right endpoints $(i + 1)h$ and convolved $6$ times in pure nonnegative fixed-point arithmetic, $v_{\mathrm{steps}} = 64$) yields a 100% rigorous, zero-wrapping lower bound $\sigma_6^{\mathrm{lo}}(s)$ on $[0, 38]$ with $\sigma_6^{\mathrm{lo}}(36) > 0.999$.
2. *Two-line exact tail contraction:* Put $g(x) := 1 - \sigma_k(x) \ge 0$ (non-increasing, $\to 0$). Integrating $\sigma_k'(t) = \frac{k}{t}(g(t - 2) - g(t))$ on $[x, X]$ ($X > x \ge 2$) and changing variables gives
   ```math
   g(x) - g(X) = k \int_{x - 2}^{x} \frac{g(u)}{u + 2}\, du - k \int_{X - 2}^{X} \frac{g(u)}{u}\, du - k \int_{x}^{X - 2} \frac{2 g(u)}{u(u + 2)}\, du
     \le k\, g(x - 2) \ln\!\left(1 + \frac{2}{x}\right) \le \frac{2 k}{x}\, g(x - 2).
   ```
   Letting $X \to \infty$ gives $1 - \sigma_k(x) \le \frac{2 k}{x}(1 - \sigma_k(x - 2))$ for every $x \ge 2$. In Section 2.1, on the initial block $x = t - 1 \in [36, 38]$ ($j = 0$) plain monotonicity gives $1 - \sigma_6(x) \le 1 - \sigma_6(36)$, while for every subsequent block $x \in [36 + 2j, 38 + 2j]$ ($j \ge 1$) the contraction is applied only at $x = 36 + 2j \ge 38$, where $\frac{2k}{x} \le \frac{12}{38} = \frac{6}{19} < \frac{1}{3}$ per step of length $2$, bounding $\int_{37}^\infty t^5 (\frac{1}{\sigma_6(t-1)} - 1)\, dt$ rigorously in pure `Fraction` arithmetic.

Evaluating the finite Buchstab integral and the $200$-bin Richert upper Riemann sum in pure `Fraction` arithmetic (Section 2.1) certifies at $u = 23, \gamma = \frac{57}{100}$:
```math
f_6^{\mathrm{Buch}}(23) \ge 0.995668, \qquad
\frac{1}{|\mathcal{S}|} \sum_{t \in \mathcal{S}} \frac{1}{6} \sum_{i = 0}^{5} W_\gamma(L_i(t))
  \le 1.775494 + o(1) < 1.871345 < \frac{320}{171},
```
with a strict margin $\ge 0.095851 > 0$! Because $W_\gamma(L_i(t)) \le 23$ deterministically on $\mathcal{S}$, reverse Markov yields at least $\frac{0.095}{23} |\mathcal{S}| \gg T / (\log T)^6 \asymp N / (\log N)^6$ integers $t \in \mathcal{S}$ where $\omega(L_i(t)) = \omega(L_j(t))$ for some $0 \le i < j \le 5$, producing $q(m + 30 i) = q(m + 30 j)$ with shift $d = 30(j - i) \in \{30, 60, 90, 120, 150\}$. Distinct $t$ yield disjoint blocks $\{m + 30 i : 0 \le i \le 5\}$, proving the theorem. $\square$

---

### 2.2 Weaker (averaged, single-subsequence) sufficient `LLB` criterion and parity-blind structural diagnosis

**Theorem E3.2 (Weaker averaged single-subsequence sufficient `LLB` criterion & Fourier–Chowla identity; Paper proof; External input: `GF-51` C3.1 `PUB(C)` / 3-D Fundamental Lemma for part (1); zero external inputs for part (2)).**
1. *(Weaker averaged, single-subsequence `LLB` suffices for $\liminf f_1(E^*(4); 2) < \frac{1}{2}$.)* Let $I_j = (x_j / 2, x_j]$ ($x_j \to \infty$) be **any single unbounded subsequence of dyadic scales**, and put $L_j := \log\log x_j$. Suppose there exist constants $c_0, W_{\max} > 0$ and nonnegative weights $w_d \in [0, W_{\max}]$ on $1 \le d \le \lfloor \sqrt{L_j} \rfloor$ such that
   ```math
   \liminf_{j \to \infty} \frac{1}{|I_j|} \sum_{1 \le d \le \sqrt{L_j}} w_d\, \#\bigl\{n \in I_j : \omega(n + d) - \omega(n) = 2 d\bigr\} \ge c_0 > 0.
   ```
   Then unconditionally (combining with `GF-51` Theorem C3.1 `PUB(C)`),
   ```math
   \limsup_{j \to \infty} \frac{\#\bigl\{n \in I_j : \exists d \in [1, \sqrt{L_j}],\; q(n + d) = q(n)\bigr\}}{|I_j|}
     \ge \frac{c_0^2}{C W_{\max}^2 + c_0 W_{\max}} > 0,
   ```
   and consequently $\liminf_{N \to \infty} f_{1, N}(E^*(4); 2) < \frac{1}{2}$ (establishing unconditional simple nonnormality of $E^*(4)$).
2. *(Bilinear Fourier–Chowla representation.)* The weighted collision count equals the exact 1-D trigonometric integral
   ```math
   \frac{1}{|I_j|} \sum_{1 \le d \le \sqrt{L_j}} w_d\, \#\bigl\{n \in I_j : \omega(n + d) - \omega(n) = 2 d\bigr\}
     = \frac{1}{2\pi} \int_{-\pi}^{\pi} \Phi_{L_j}(\vartheta)\, d\vartheta,
   ```
   where $\Phi_{L_j}(\vartheta) := \frac{1}{|I_j|} \sum_{n \in I_j} \sum_{1 \le d \le \sqrt{L_j}} w_d\, e^{-2 i d \vartheta} e^{i \vartheta (\omega(n + d) - \omega(n))}$. At $\vartheta = 0$ the integrand equals $\sum_d w_d \asymp \sqrt{L_j}$ (whose local Gaussian peak on $|\vartheta| \le L_j^{-1/2}$ integrates to $\Theta(1)$); at $\vartheta = \pi$, $\Phi_{L_j}(\pi) = \sum_{1 \le d \le \sqrt{L_j}} w_d \cdot \frac{1}{|I_j|} \sum_{n \in I_j} (-1)^{\omega(n + d) + \omega(n)}$ is the weighted shift-averaged two-point **Chowla correlation** of $(-1)^{\omega(n)}$.

*Proof.*
(1) Define $Y(n) := \sum_{1 \le d \le \sqrt{L_j}} w_d\, \mathbf{1}\{\omega(n + d) - \omega(n) = 2d\} \ge 0$ for $n \in I_j$. By hypothesis, $\mathbb{E}_{I_j}[Y] \ge c_0 - o(1)$. Expanding $Y(n)^2$:
```math
\mathbb{E}_{I_j}[Y^2]
  = \frac{1}{|I_j|} \sum_{1 \le d \le \sqrt{L_j}} w_d^2 \#\{n \in I_j : \Delta_d = 2d\}
    + \frac{2}{|I_j|} \sum_{1 \le d < d' \le \sqrt{L_j}} w_d w_{d'} \#\{n \in I_j : \Delta_d = 2d,\, \Delta_{d'} = 2d'\}.
```
The diagonal term is bounded by $W_{\max} \mathbb{E}_{I_j}[Y]$; by `GF-51` Theorem C3.1 (`PUB(C)`), each off-diagonal term is $\le W_{\max}^2 \cdot C / L_j$, and summing over $\binom{\lfloor \sqrt{L_j} \rfloor}{2} \le \frac{1}{2} L_j$ pairs gives $\le C W_{\max}^2$. By Paley–Zygmund,
```math
\Pr_{I_j}(Y > 0) \ge \frac{(\mathbb{E}_{I_j}[Y])^2}{\mathbb{E}_{I_j}[Y^2]}
  \ge \frac{(c_0 - o(1))^2}{C W_{\max}^2 + W_{\max} \mathbb{E}_{I_j}[Y]}.
```
Because $t \mapsto t^2 / (C W_{\max}^2 + W_{\max} t)$ is strictly increasing on $t > 0$, this yields $\Pr_{I_j}(Y > 0) \ge \frac{c_0^2}{C W_{\max}^2 + c_0 W_{\max}} - o(1)$ in both regimes $\mathbb{E}_{I_j}[Y] \le c_0$ and $\mathbb{E}_{I_j}[Y] > c_0$. To pass from $\Pr_{I_j}(Y > 0)$ to $f_{1, N_j}(E^*(4); 2)$ at $N_j := 2 x_j$ while accounting for collision-column multiplicity, restrict to $\widetilde{I}_j := (x_j/2, x_j - \sqrt{L_j}]$ (omitting $o(|I_j|)$ indices) and set $\mathcal{C}_j := \{n \in \widetilde{I}_j : Y(n) > 0\}$. Every $n \in \mathcal{C}_j$ has a strictly larger partner $n' = n + d \in (x_j/2, x_j]$ with $q(n') = q(n) \in [1, N_j]$ (for large $x_j$). At any collision column $c \in [1, N_j]$ receiving $r^*_c \ge 2$ arrivals from $[1, x_j]$, the largest arrival landing at column $c$ cannot belong to $\mathcal{C}_j$, so $\#\{n \in \mathcal{C}_j : q(n) = c\} \le r^*_c - 1$. By the carry lower bound $c^*_{c-1} = \lfloor (r^*_c + c^*_c)/2 \rfloor \ge \frac{1}{2}(r^*_c - 1)_+$ (`GF-41` Theorem 4.1(d) proof), summing over $1 \le c \le N_j$ yields
```math
2 K^*(N_j) \ge \sum_{c = 1}^{N_j} (r^*_c - 1)_+ \ge |\mathcal{C}_j| = |I_j|\, \Pr_{I_j}(Y > 0) - o(x_j) = \frac{N_j}{4} \Pr_{I_j}(Y > 0) - o(N_j),
```
and `GF-41` Theorem 4.1(a) ($f_{1, N}(E^*(4); 2) = \frac{1}{2} - K^*(N)/N + O(\log N / N)$) immediately gives $f_{1, N_j}(E^*(4); 2) \le \frac{1}{2} - \frac{1}{8}\Pr_{I_j}(Y > 0) + o(1) < \frac{1}{2}$. Part (2) follows directly from Fourier orthogonality $\mathbf{1}_{m = 0} = \frac{1}{2\pi} \int_{-\pi}^\pi e^{i m \vartheta}\, d\vartheta$. $\square$

**Remark E3.2a (Randomized-parity tuple model & parity-blind structural diagnosis — Structural / heuristic diagnosis, NOT `Paper proof`; Objective 4).**
For every scale $L \ge 1$ and $H = \lfloor \sqrt{L} \rfloor$, let $(Z_0, Z_1, \ldots, Z_H)$ be i.i.d. $\mathcal{N}(L, L)$ variables and let $\eta \in \{0, 1\}$ be an independent fair coin ($\Pr(\eta = 0) = \Pr(\eta = 1) = \frac{1}{2}$). Define the synthetic $(H + 1)$-tuple
```math
X_0 := 2\lfloor Z_0 / 2 \rfloor + \eta, \qquad X_d := 2\lfloor Z_d / 2 \rfloor + (1 - \eta) \quad (1 \le d \le H).
```
This model strictly improves on a deterministic-even $X_0$ (which would contradict Halász's theorem $\sum_{n \le x}(-1)^{\omega(n)} = o(x)$):
1. Every coordinate $X_j$ ($0 \le j \le H$) obeys **exact marginal parity equidistribution** $\Pr(X_j \text{ even}) = \Pr(X_j \text{ odd}) = \frac{1}{2}$ ($\mathbb{E}[(-1)^{X_j}] = 0$);
2. Because $|X_j - Z_j| \le 2$, $((X_0 - L)/\sqrt{L}, \ldots, (X_H - L)/\sqrt{L})$ matches the multivariate Erdős–Kac Gaussian law on every coarse scale $\Delta \gg 1$;
3. Deterministically for both $\eta \in \{0, 1\}$, $X_d - X_0 \equiv 1 - 2\eta \equiv 1 \pmod 2$ for every $1 \le d \le H$ (verified in Section 2.3), so `PUB(C)` holds trivially ($0 \le C/L$) while $X_d - X_0 = 2d$ has **zero** solutions across all $1 \le d \le H$ (equivalently $\Phi_L(\pi) = -\sum_d w_d$ cancels the $\vartheta = 0$ peak completely).

*Model-vs-true-arithmetic distinction:* The tuple $(X_0, \ldots, X_H)$ models only the root-referenced increments at a single random basepoint and is **not** a stationary integer process over all $n \in \mathbb{Z}$ (in any stationary sequence, $X_{n + d_1 + d_2} - X_n = (X_{n + d_1 + d_2} - X_{n + d_1}) + (X_{n + d_1} - X_n)$ precludes simultaneous odd increments at all shifts; note, however, that the stationary sequence $X_n := 2\lfloor Z_n / 2 \rfloor + ((n + \eta) \bmod 2)$ still satisfies exact stationarity, marginal Halász parity $\mathbb{E}[(-1)^{X_n}] = 0$, coarse Gaussianity, and zero solutions to $X_{n + d} - X_n = 2d$ across all odd shifts $d$). As a **structural / heuristic diagnosis** (not a formal impossibility theorem), this illustrates why coarse Erdős–Kac laws, marginal parity equidistribution, and `PUB(C)` alone do not force Theorem E3.2(1): genuine control of the two-point parity correlations $\frac{1}{|I_j|} \sum_{n \in I_j} (-1)^{\omega(n + d) + \omega(n)}$ (i.e. $\Phi_{L_j}(\pi)$) is required.

*(External-literature note: establishing $\int_{-\pi}^\pi \Phi_{L_j}(\vartheta)\, d\vartheta \gg 1$ along almost all scales $x_j$ via averaged Matomäki–Radziwiłł / Tao–Teräväinen multiplicative correlations—specifically controlling $\mathbb{E}_{n \in I_j}[e^{i\vartheta(\omega(n+d) - \omega(n))}]$ uniformly over $|\vartheta| \in [L_j^{-1/2}, \pi]$ averaged over $d \le \sqrt{L_j}$—remains a concrete, open analytic bridge and is NOT assumed as an external input here.)*

---

## 3. Track E4: $E(4)$ and $E(2)$ — Narrowing `GF-51` OQ2, Lowering $E(2)$ Bonferroni Order, and Slashing $C_{\mathrm{lat}}$

We advance all three quantitative fronts of `GF-51` Tracks C1–C2 on $E(4)$ and $E(2)$.

### 3.1 Narrowing `GF-51` OQ2 from $r \le 7$ to $r \le 6$ for $E(4)$ ($W = 3$, 2-column moments only)

**Theorem E4.1 (Global degree-$6$ 2-column polynomial for $E(4)$ at $W = 3$; Paper proof + Finite certificate, zero external inputs).**
In the general 7-variable marked arrival-count model $\mathbf{N} = (N_1; N_{2,1}, N_{2,3}; N_{3,1}, N_{3,3}, N_{3,5}, N_{3,7}) \in \mathbb{Z}_{\ge 0}^7$ for $E(4)$ at $W = 3$, there exists an explicit **degree-$6$** polynomial $P_6^{\mathrm{dec}}(\mathbf{N})$ using **2-column moments only** (zero 3-column cross-terms) satisfying $P_6^{\mathrm{dec}}(\mathbf{x}) \ge R_3(\mathbf{x})/8$ identically for all $\mathbf{x} \in \mathbb{Z}_{\ge 0}^7$ and
```math
\mathbb{E}_{\mathrm{Pois}(\boldsymbol{\lambda})}[P_6^{\mathrm{dec}}(\mathbf{N})]
  \le 0.367237 < 0.370205 \le t_3 := \frac{1}{2} - \frac{\mu}{16}.
```
Combined with `GF-51` Theorem C1.2(1)'s $r = 3$ lower bound, this narrows `GF-51` Open Question 2 to
```math
4 \le r_{\min}^{\mathrm{marked}}(E(4); W = 3) \le 6.
```

*Proof.* Recall from `GF-51` Theorem C1.1(1) that on all $64$ triples $(a_1, a_2, a_3) \in \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$,
```math
\frac{(4 a_1 + 2 a_2 + a_3) \bmod 8}{8} \le \frac{1}{2}\mathbf{1}[a_1 = 1] + w(a_1, a_2) + v'(a_2, a_3).
```
In `GF-51` Theorem C1.2(1), applying Split-Bonferroni directly to $w(a_1, a_2)$ ($\Lambda = 1, U = \frac{1}{2}$) and $v'(a_2, a_3)$ ($\Lambda = 1, U = \frac{7}{8}$) failed at $r = 6$ ($\approx 0.4012$) because both 2-column pieces carried full 1-column mass at $\Lambda = 1$. We eliminate this waste by **separating the 1-column marginals ($\lambda = \frac{1}{2}$) from strictly nonpositive 2-column interaction residuals**:
1. $w(a_1, a_2) = \frac{1}{2}\mathbf{1}[a_2 \in \{2, 3\}] + R_2(a_1, a_2)$, where $R_2(a_1, a_2) := -\mathbf{1}[a_1 = 1,\, a_2 \in \{2, 3\}] \le 0$ vanishes whenever $a_1 = 0$ or $a_2 = 0$ ($U_{R_2} = 0$, shrinking $U - \mathbb{E}$ by $\sim 8\times$!).
2. $v'(a_2, a_3) = v'(a_2, 0) + v'(0, a_3) + R_3(a_2, a_3)$, where $R_3(a_2, a_3) := v'(a_2, a_3) - v'(a_2, 0) - v'(0, a_3) \le 0$ **identically on all $32$ pairs** $(a_2, a_3) \in \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$ and vanishes whenever $a_2 = 0$ or $a_3 = 0$ ($U_{R_3} = 0$, exhaustively verified alongside the $64$-triple majorant in `scripts/phase27_lambert_frontier.py` Section 3.1!).

Applying `GF-51`'s global Shifted Split-Bonferroni polynomial at degree $r = 6$ separately to the four 1-column pieces ($\lambda = \frac{1}{2}$, where $e^{-1/2}$ truncations at $r = 6$ have negligible excess!) and the two strictly nonpositive 2-column residuals $R_2, R_3$ ($\Lambda = 1, U = 0$) yields a degree-$6$ 2-column global majorant $P_6^{\mathrm{dec}}(\mathbf{N}) \ge R_3(\mathbf{N})/8$. Because every odd-$K$ coefficient $\frac{\Lambda^s}{s!} \sum_{j=0}^{K(s)} \frac{(-\Lambda)^j}{j!} \ge 0$ for $\Lambda \in \{\frac{1}{2}, 1\}$ and every term satisfies $g - U \le 0$, propagating certified lower bounds on $\nu \bmod 8$ (`cert_nu_mod(8, 5000)`) certifies $\mathbb{E}[P_6^{\mathrm{dec}}] \le 0.367237 < 0.370205 \le t_3$ in pure `Fraction` arithmetic (margin $> 0.00296$). *(Note: the same decomposition at $r = 5$ gives $\approx 0.3843 > t_3$, leaving $r \in \{4, 5, 6\}$ as the remaining range for `GF-51` OQ2.)* $\square$

---

### 3.2 Lowering $E(2)$ ($W = 8$) global Bonferroni order from $r = 46$ to $r = 45$

**Theorem E4.2 (Decomposed degree-$45$ Bonferroni polynomial for $E(2)$ at $W = 8$; Paper proof + Finite certificate, zero external inputs).**
For $E(2)$ ($k = 1$) at $W = 8$, decomposing $R_8/256$ via the exact identity (verified on all $512$ pairs $(a_1, r_{2..8}) \in \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/256\mathbb{Z}$)
```math
\frac{(128 a_1 + r_{2..8}) \bmod 256}{256}
  = \frac{1}{2}\mathbf{1}[a_1 = 1] + \frac{r_{2..8}}{256} - \mathbf{1}[a_1 = 1,\; r_{2..8} \ge 128]
```
produces a global degree-$45$ Split-Bonferroni majorant $P_{45}^{\mathrm{dec}}$ on $\mathbb{Z}_{\ge 0}^{255}$ satisfying
```math
\mathbb{E}_{Q_8^{(1)}}[P_{45}^{\mathrm{dec}}]
  \le 0.491463 < 0.491887 \le t_8 := \frac{1}{2} - \frac{\mu}{256},
```
improving `GF-51` Theorem C1.3(3)'s $r = 46$ (and `CC-49`'s $r = 92$) down to **$r = 45$**.

*Proof.* Write $\mathbb{E}[P_{45}^{\mathrm{dec}}] = \mathbb{E}[R_8/256] + \mathrm{exc}_A + \mathrm{exc}_B + \mathrm{exc}_C$, where for any bounded piece $g \le U$ of intensity $\Lambda$ every odd-$K(s)$ term in the Split-Bonferroni excess
```math
\mathrm{exc}^{(g)}_r
  = \sum_{s = 0}^{r - 1} \bigl(U - \mathbb{E}[g \mid S = s]\bigr) \frac{\Lambda^s}{s!} \left(e^{-\Lambda} - \sum_{j = 0}^{K(s)} \frac{(-\Lambda)^j}{j!}\right)
    + \sum_{s \ge r} \bigl(U - \mathbb{E}[g \mid S = s]\bigr) \frac{\Lambda^s e^{-\Lambda}}{s!}
```
is strictly nonnegative! Using a single exact truncated probability measure $\tilde{\nu}_{256}$ ($p \le 10{,}000$) with certified total-variation error $\varepsilon_{\mathrm{TV}} < 2 \times 10^{-4}$ (avoiding interval blow-up under $44$-fold convolution via the exact TV triangle inequality $\|\nu^{*s} - \tilde{\nu}^{*s}\|_1 \le s \varepsilon_{\mathrm{TV}}$), `scripts/phase27_lambert_frontier.py` Section 3.2 certifies:
- Main term $\mathbb{E}_{Q_8^{(1)}}[R_8 / 256] \le 0.489848$;
- Piece A ($\Lambda = 1, U - E_s \le \frac{1}{2}$): $\mathrm{exc}_A < 10^{-30}$;
- Piece B ($\Lambda = 7, U - E_s \le 1$): $\mathrm{exc}_B \le 0.000016$;
- Piece C ($\Lambda = 8, U = 0$, $U - E_s = \Pr(s_1 \text{ odd},\, r_{2..8} \ge 128 \mid S = s) \approx \frac{1}{4}$ instead of $\frac{1}{2}$, cutting the $\Lambda = 8$ excess nearly in half!): $\mathrm{exc}_C \le 0.001600$.

Summing gives $\mathbb{E}[P_{45}^{\mathrm{dec}}] \le 0.491463 < 0.491887 \le t_8$. *(Exploratory remark: peeling $2$ columns off $W = 9$ to reach a $7$-column criterion for $E(2)$ leaves wrap slack $\approx 0.00729$, pushing $B \approx 0.50193 > \frac{1}{2}$, so reducing $E(2)$'s column width below $W = 8$ requires non-local carry-state coupling rather than $W = 9$ peeling.)* $\square$

---

### 3.3 Slashing $C_{\mathrm{lat}}$ from $180$ to $27$, $r$-th lattice moments, and the shift-averaging limit vs mixing Markov barrier

**Theorem E4.3 (Sharpened unconditional lattice-scale constant $C_{\mathrm{lat}} = 27$, higher-order $r$-th lattice moments [Proof sketch], & shift-averaged second moments vs mixing Markov barrier; Paper proof + Finite certificate for (1) & (3); Proof sketch for (2); External inputs: 2-D Selberg sieve for (1), $r$-D Fundamental Lemma for (2), 2-D Fundamental Lemma for (3) limit, None for (3) Markov barrier).**
1. *(Slashing $C_{\mathrm{lat}}$ by $> 6.6\times$: $180 \to 27$; Paper proof + Finite certificate.)* For every $k \ge 1$ and every fixed separation $h \in \mathbb{Z}_{\ge 0}$, the displaced arrival counts $N_j = \#\{m \ge 1 : km - v(m) = j\}$ of $E(2^k)$ satisfy unconditionally
   ```math
   \limsup_{N \to \infty} \frac{1}{N} \sum_{j = 1}^{N} N_j (N_j - 1) \le \frac{26.4411}{k^2} < \frac{27}{k^2}, \qquad
   \limsup_{N \to \infty} \frac{1}{N} \sum_{j = 1}^{N} N_j N_{j + h} \le \frac{27}{k^2} \quad (h \ge 1).
   ```
2. *(Higher-order $r$-th lattice-scale factorial moments; **Proof sketch**.)* For every fixed order $r \ge 2$ and every fixed shift tuple $\mathbf{h} = (h_1, \ldots, h_r) \in \mathbb{Z}_{\ge 0}^r$, there exists an explicit constant $C_{\mathrm{lat}}(r) > 0$ (independent of $k$ and $\mathbf{h}$) such that unconditionally
   ```math
   \limsup_{N \to \infty} \frac{1}{N} \sum_{j = 1}^{N} \sum_{\substack{m_1, \ldots, m_r \ge 1 \text{ distinct} \\ k m_i - v(m_i) = j + h_i}} 1 \le \frac{C_{\mathrm{lat}}(r)}{k^r}.
   ```
3. *(Shift-averaged marked second moment vs explicit mixing Markov-chain barrier; Paper proof + Finite certificate; Objective 4.)* For every modulus $m \ge 1$ and odd residues $r_1, r_2 \bmod m$, averaging over growing shift windows $H \to \infty$ unconditionally recovers the exact Poisson second moment:
   ```math
   \lim_{H \to \infty} \limsup_{N \to \infty} \frac{1}{H} \sum_{h = 1}^{H} \frac{1}{N} \sum_{j = 1}^{N} N_{j, r_1}^{(m)} N_{j + h, r_2}^{(m)}
     = \lim_{H \to \infty} \liminf_{N \to \infty} \frac{1}{H} \sum_{h = 1}^{H} \frac{1}{N} \sum_{j = 1}^{N} N_{j, r_1}^{(m)} N_{j + h, r_2}^{(m)}
     = \frac{\nu(r_1 \bmod m)\, \nu(r_2 \bmod m)}{k^2}.
   ```
   Conversely, for $E(4)$ ($k = 2$), let $(S_j)_{j \in \mathbb{Z}}$ be the stationary 2-state Markov chain on $\{\mathtt{0}, \mathtt{A}\}$ with transitions $P(\mathtt{A} \to \mathtt{0}) = 1$, $P(\mathtt{0} \to \mathtt{A}) = (1 - e^{-1/2})/e^{-1/2}$, and $P(\mathtt{0} \to \mathtt{0}) = (2 e^{-1/2} - 1)/e^{-1/2} > 0$, stationary law $\pi(\mathtt{0}) = e^{-1/2}, \pi(\mathtt{A}) = 1 - e^{-1/2}$, and independent marked column vectors $\mathbf{N}_j \sim \mathrm{Pois}(\boldsymbol{\lambda}) \mid \{N_j \ge 1\}$ at every active column $S_j = \mathtt{A}$ ($\mathbf{N}_j = \mathbf{0}$ when $S_j = \mathtt{0}$). Then:
   - Every single column has exact marked marginal law $\mathbf{N}_j \sim \mathrm{Pois}(\boldsymbol{\lambda})$ (hence exact residue marginal $J_j \bmod 8 \sim p_J$);
   - The chain is irreducible, aperiodic, and exponentially mixing (second eigenvalue $\lambda_2 = 1 - e^{1/2} \in (-1, 0)$), so for every $m \ge 1$ and odd $r_1, r_2 \bmod m$, $\lim_{h \to \infty} \mathbb{E}[N_{j, r_1}^{(m)} N_{j+h, r_2}^{(m)}] = \lim_{H \to \infty} \frac{1}{H} \sum_{h=1}^H \mathbb{E}[N_{j, r_1}^{(m)} N_{j+h, r_2}^{(m)}] = \frac{\nu(r_1 \bmod m)\, \nu(r_2 \bmod m)}{4}$ **identically**;
   - Yet $N_j N_{j+1} = 0$ deterministically, and pure-`Fraction` certification in `scripts/phase27_lambert_frontier.py` Section 3.3 proves
     ```math
     \mathbb{E}\!\left[\frac{R_3}{8}\right] \ge 0.372802 > 0.370232 \ge t_3, \qquad
     \mathbb{E}\bigl[\Psi_{2, \mathrm{adj}}\bigr] \ge 0.402440 > 0.370232 \ge t_3.
     ```
   Hence no stationary marked-arrival hypothesis determined solely by the exact 1-column marginal law $\mathrm{Pois}(\boldsymbol{\lambda})$ and long-range / shift-averaged pair limits can force $\mathbb{E}[R_3/8] < t_3$ or $H_2^{\mathrm{adj}}$.

*Proof.*
(1) Follow `GF-51` Theorem C1.4(2) verbatim with three sharper parameter choices (applying the 2-D Selberg upper-bound sieve of Halberstam–Richert Ch. 7 Thm 7.1 / `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2, whose multiplier $1/\sigma_2(s)$ holds uniformly in excluded primes $p \mid d u_1 u_2$ by monotone coupling on $G(\sqrt{D}, z) V(z)$):
- Start the dyadic cutoffs at **$w_0 = 12$** (instead of $w_0 = 24$), with $w_j = 12 \cdot 2^j$ ($0 \le j \le J$) and smooth-product threshold $\beta_0 = \frac{7}{10}$ ($U_d(m; z_0) \le M^{7/10}$).
- Note that every integer $m \le M$ has **strictly fewer than $w_j$** prime factors $> M^{1/w_j}$ (since $M \ge m > (M^{1/w_j})^{\omega_{> z_j}(m)}$), so $\omega_{> z_j}(m) \in \{0, \ldots, w_j - 1\}$ and $\Delta_{> z_j} = \omega_{> z_j}(m+d) - \omega_{> z_j}(m)$ takes at most **$2 w_j - 1$** values ($23$ on $I_0$, instead of $49$!).
- On $I_0$, replace the single worst-case $1/\sigma_2(10)$ by **20-shell Abel summation** up to $M^{7/10}$ (`eff_sig2_certified(w_0 = 12, alpha = 7/20, n_shells = 20)` using our 2nd-order split-midpoint `sigma_2` table), giving $I_0 \le 23 \cdot \mathrm{eff}_{\sigma_2} \le 23.9190$.
- On each shell $I_j$ ($j \ge 1$), split at $M^{\beta_0/2} = M^{7/20}$:
  - *Subshell $I_j^{(a)}$ ($M^{7/20} < U_d(z_j) \le M^{7/10}$):* 2-D Selberg at $s_a = \frac{3}{10} w_j$ times Rankin $R_2(\frac{7}{20} w_j)$;
  - *Subshell $I_j^{(b)}$ ($U_d(z_j) \le M^{7/20}$ and $V_j = U_d(z_{j-1})/U_d(z_j) > M^{7/20}$):* every prime in $V_j$ is $\le M^{2/w_j}$, forcing $\omega(V_j) \ge \lceil \frac{7}{40} w_j \rceil$ ($\ge 5$ at $j = 1$ since $\frac{4}{12} < \frac{7}{20}$; $\ge 9$ at $j = 2$ since $\frac{8}{24} < \frac{7}{20}$; $\ge 2^{j+1}$ for all $j \ge 3$ since $\frac{1}{6} < \frac{7}{40}$). Extracting $r_j$ distinct primes ($r_1 = 5, r_2 = 9, r_j = 2^{j+1}$ for $j \ge 3$) gives $s_b = (1 - \frac{7}{20} - \frac{2 r_j}{w_j}) w_j \ge 5.6$ and factor $\sigma_2(s_b)^{-1} (2 \ln 2)^{r_j} / r_j!$.
Summing $1 \le j \le 7$ plus the $< 10^{-6}$ tail for $j \ge 8$ in pure `Fraction` arithmetic (Section 3.3) certifies $I_0 \le 23.9190$, tail $\le 2.5222$, and $C_{\mathrm{lat}} \le 26.4411 < 27$.

(2) *(Proof sketch.)* Fix $r \ge 2$ and $\mathbf{h} = (h_1, \ldots, h_r)$. Parameterize distinct $m_1, \ldots, m_r \in [1, M]$ by $m_1 = m$ and nonzero pairwise distinct shifts $d_a := m_{a+1} - m_1$ ($1 \le a \le r - 1$). Take $D_0 := \lceil (2^{r + 1} L + \max_i h_i)/k \rceil$. For the tail $\max_a |d_a| > D_0$: letting $m_* \in \{m_1, \ldots, m_r\}$ maximize $v(m_i)$, we have $v(m_*) > k D_0 - \max_i h_i \ge 2^{r + 1} L$; once $m_*$ fixes $j = k m_* - v(m_*) - h_*$, each of the remaining $r - 1$ indices $m_i$ satisfies $k m_i \in [j + h_i, j + h_i + \log_2(2M)]$, giving multiplicity at most $O_r((\frac{\log M}{k})^{r - 1})$. Using $2^{v(m)} \le \tau(m)$ and $\sum_{m \le M} \tau(m) \ll M \log M$, Markov's inequality bounds the tail tuple count by $O_r(M (\log M)^{r - 2^{r+1} \ln 2}) = o(M)$ for **every** $r \ge 2$ (since $2^{r+1} \ln 2 > 2^r \ge 2r > r$ for all $r \ge 2$). On $1 \le |d_a| \le D_0$, condition on $p \le p_1$ and squarefull parts $\le L^{2r}$, apply the dyadic-shell **$r$-D Fundamental Lemma** (Halberstam–Richert Thm 2.5; level $D = M^{1/2}$, $U_{\mathbf{d}}(m; z_j) \le M^{1/4}$, $w_0 = 20 r$), and evaluate the resulting $(r - 1)$-dimensional independent $(r + 1)$-nomial model via $(r - 1)$-D contour-shifted Fourier inversion. The real part of the Euler phase at $p \nmid \prod d_a \prod (d_a - d_b)$ is
```math
r + 1 - \cos(\theta_1 + \cdots + \theta_{r-1}) - \sum_{a = 1}^{r - 1} \cos \theta_a - 1
  = 2 \sin^2\!\left(\frac{\theta_1 + \cdots + \theta_{r-1}}{2}\right) + 2 \sum_{a = 1}^{r - 1} \sin^2\!\frac{\theta_a}{2}
  \ge \frac{2}{\pi^2} \sum_{a = 1}^{r - 1} \theta_a^2
```
for $(\theta_1, \ldots, \theta_{r-1}) \in [-\pi, \pi]^{r-1}$, with contour shift $\boldsymbol{\lambda} = \Sigma^{-1} \boldsymbol{\Delta}$ (where $\Sigma = E_d (I_{r-1} + \mathbf{1}\mathbf{1}^T)$ has determinant $r E_d^{r-1}$) yielding the $(r-1)$-D Gaussian local bound $\ll (2\pi E_d)^{-(r-1)/2} r^{-1/2} \exp(-\frac{1}{2} \boldsymbol{\Delta}^T \Sigma^{-1} \boldsymbol{\Delta})$. Summing over $(d_1, \ldots, d_{r-1}) \in \mathbb{Z}^{r-1}$ integrates $\int_{\mathbb{R}^{r-1}} \frac{\exp(-\frac{1}{2} \mathbf{u}^T \Sigma^{-1} \mathbf{u})}{(2\pi)^{(r-1)/2} \sqrt{\det \Sigma}}\, d\mathbf{u} = 1$ divided by $k^{r-1}$; dividing by $N = k M + O(\log N)$ yields $\le C_{\mathrm{lat}}(r) / k^r$.

(3) Put $Z_{a, H}^{(r)} := \sum_{i = 0}^{H - 1} N_{a + i, r}^{(m)}$. Fix $\varepsilon > 0$ and take $p_1$ large enough that $\sum_{p > p_1} p^{-2} < \varepsilon$. On the good set $\mathcal{G}$ of `GF-42` Theorem B1.3 ($p^2 \nmid m$ for all $p > p_1$), $o(m) = o(s_{\le p_1}(m))$ depends exclusively on primes $\le p_1$, so the congruence $o(m) \equiv r_2 \pmod m$ is a finite union of residue classes modulo $Q_0 = Q_0(p_1, K_0)$ of density $\nu(r_2 \bmod m) + O(\varepsilon)$. Restricting `GF-42` Theorem B1.3 Steps 1–4 to this congruence set (averaging over shifts $d \bmod Q_0$ exactly as in `GF-51` Theorem C4.2) yields $\limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N (Z_{j, H}^{(r_2)})^2 \le \frac{\nu(r_2) H}{k} + (1 + O(\varepsilon))\frac{(\nu(r_2) H + O_{B_0}(1))^2}{k^2}$ (and the bad-source contribution is $O(\varepsilon H^2)$ via Theorem E4.3(1) + Cauchy–Schwarz). Since $\frac{1}{N} \sum_{j=1}^N Z_{j, H}^{(r_2)} = \frac{\nu(r_2) H}{k} + o(1)$, expanding the variance and letting $\varepsilon \to 0$ gives the $L^2$-concentration
```math
\lim_{H \to \infty} \limsup_{N \to \infty} \frac{1}{N} \sum_{j = 1}^{N} \left(\frac{Z_{j + 1, H}^{(r_2)}}{H} - \frac{\nu(r_2 \bmod m)}{k}\right)^2 = 0.
```
Now write $\frac{1}{H}\sum_{h=1}^H \frac{1}{N}\sum_{j=1}^N N_{j, r_1}^{(m)} N_{j + h, r_2}^{(m)} = \frac{1}{N}\sum_{j=1}^N N_{j, r_1}^{(m)} \frac{Z_{j + 1, H}^{(r_2)}}{H}$ and apply Cauchy–Schwarz to the difference against $\frac{\nu(r_2 \bmod m)}{k} \cdot \frac{1}{N}\sum_{j=1}^N N_{j, r_1}^{(m)}$:
```math
\left|\frac{1}{H} \sum_{h = 1}^{H} \frac{1}{N} \sum_{j = 1}^{N} N_{j, r_1}^{(m)} N_{j + h, r_2}^{(m)} - \frac{\nu(r_2)}{k} \cdot \frac{1}{N} \sum_{j = 1}^{N} N_{j, r_1}^{(m)}\right|
  \le \left(\frac{1}{N} \sum_{j = 1}^{N} \bigl(N_{j, r_1}^{(m)}\bigr)^2\right)^{1/2}
      \left(\frac{1}{N} \sum_{j = 1}^{N} \left(\frac{Z_{j + 1, H}^{(r_2)}}{H} - \frac{\nu(r_2)}{k}\right)^2\right)^{1/2}.
```
The first factor is uniformly bounded by $(\frac{1}{k} + \frac{27}{k^2})^{1/2}$ by part (1), the second factor tends to $0$ as $H \to \infty$, and $\frac{1}{N}\sum_{j=1}^N N_{j, r_1}^{(m)} \to \frac{\nu(r_1 \bmod m)}{k}$, proving both the $\limsup$ and $\liminf$ identities simultaneously!

For the mixing Markov-chain barrier, let $p_{\mathrm{act}} := 1 - e^{-1/2}$ and $q(a) := \Pr_{\mathrm{Pois}(\boldsymbol{\lambda})}(J \equiv a \pmod 8 \mid N \ge 1)$ ($a \in \mathbb{Z}/8\mathbb{Z}$), so $p_{\mathrm{act}} q(a) = \sum_{s \ge 1} e^{-1/2} \frac{(1/2)^s}{s!} \nu^{*s}(a)$. Since $P(\mathtt{A} \to \mathtt{0}) = 1$, $\pi P = \pi$ holds identically, and the only 3-step state patterns with nonzero probability are $(\mathtt{0}, \mathtt{0}, \mathtt{0})$, $(\mathtt{0}, \mathtt{0}, \mathtt{A})$, $(\mathtt{0}, \mathtt{A}, \mathtt{0})$, $(\mathtt{A}, \mathtt{0}, \mathtt{0})$, and $(\mathtt{A}, \mathtt{0}, \mathtt{A})$, giving the exact nonnegative sum
```math
\mathbb{E}\!\left[\frac{R_3}{8}\right]
  = (2 - e^{1/2}) \sum_{a = 0}^{7} \bigl(p_{\mathrm{act}} q(a)\bigr) \frac{a + (4a \bmod 8)}{8}
    + \sum_{a = 0}^{7} \bigl(p_{\mathrm{act}} q(a)\bigr) \frac{2a \bmod 8}{8}
    + e^{1/2} \sum_{a, b = 0}^{7} \bigl(p_{\mathrm{act}} q(a)\bigr)\bigl(p_{\mathrm{act}} q(b)\bigr) \frac{(4a + b) \bmod 8}{8},
```
and similarly $\mathbb{E}[\Psi_{2, \mathrm{adj}}] = \sum_{a=0}^7 (p_{\mathrm{act}} q(a)) \bigl(\Psi_{2, \mathrm{adj}}(a, 0) + \Psi_{2, \mathrm{adj}}(0, a)\bigr)$ where every coefficient $S(a) := \Psi_{2, \mathrm{adj}}(a, 0) + \Psi_{2, \mathrm{adj}}(0, a) \ge 0$ (verified for all $0 \le a \le 7$ in Section 3.3). Propagating certified lower bounds on `nu8` in pure `Fraction` arithmetic (Section 3.3) certifies $\mathbb{E}[R_3/8] \ge 0.372802 > 0.370232 \ge t_3$ and $\mathbb{E}[\Psi_{2, \mathrm{adj}}] \ge 0.402440 > 0.370232 \ge t_3$. $\square$

---

## 4. Track E5: $E_+(2^k)$, $E_+(8)$, and $E_+(4)$ — Pushing $k_0 = 25 \to 17$, Widening Conditional $E_+(8)$, and Sharp Asymmetric Base-128 Barrier

### 4.1 Adaptive-Run + Unit-Slack Signed Carry Conservation (zero external inputs)

`GF-51` Theorem C4.1 dropped the exact slack $\Delta_j := |C_k(j)| + |q_j| + |a'_j| - 2 |q_{j-1}| \ge 0$ and required a fixed gap length $t = 2$ (charging $(t + 1) \cdot (2^{t+1} - 1) = 21$ to every active source). Retaining $\Delta_j$ and using adaptive run lengths + unit-source parity gives a strictly sharper universal carry law.

**Theorem E5.1 (Adaptive-Run + Unit-Slack Signed Carry Conservation; Paper proof + Finite certificate, zero external inputs).**
Let $x = \sum_{n \ge 1} C_k(n) 2^{-n}$ with $C_k(n) \in \mathbb{Z}$, $Y_n = \sum_{j \ge 1} C_k(n + j) 2^{-j}$ converging absolutely, nearest-integer carry $q_n = \lfloor Y_n + \frac{1}{2} \rfloor \in \mathbb{Z}$, signed digit $a'_n = C_k(n) + q_n - 2 q_{n-1} \in \{-1, 0, 1\}$, $A_N = \sum_{n=1}^N |a'_n|$, and nonnegative conservation slack
```math
\Delta_n := |C_k(n)| + |q_n| + |a'_n| - 2 |q_{n - 1}| \ge 0 \qquad (n \ge 1).
```
1. *(Exact slack-carry identity.)* For every $N \ge 1$,
   ```math
   \sum_{n = 1}^{N} \bigl(\Delta_n + |q_n|\bigr)
     = \sum_{n = 1}^{N} |C_k(n)| + A_N + 2\bigl(|q_N| - |q_0|\bigr).
   ```
2. *(Adaptive-Run + Unit-Slack bound.)* Fix any integer cap $t \ge 0$, let $\mathcal{O}(N) := \{2 \le n \le N - t : C_k(n) \text{ is odd}\}$, let $R(n) \in \{0, \ldots, t\}$ be the largest integer $\le t$ such that $C_k(n + 1) = \cdots = C_k(n + R(n)) = 0$, and put $I_{\mathrm{unit}}(n) := \mathbf{1}\{|C_k(n)| = 1 \text{ and } C_k(n - 1) \text{ is even}\}$. Then the intervals $\{[n, n + R(n)] : n \in \mathcal{O}(N)\}$ are **pairwise disjoint**, every $n \in \mathcal{O}(N)$ obeys the pointwise inequality
   ```math
   \Delta_n + \sum_{r = 0}^{R(n)} |q_{n + r}| + \bigl(2^{t + 1} + 1\bigr) \sum_{r = 0}^{R(n)} |a'_{n + r}| + 2 I_{\mathrm{unit}}(n) |a'_{n - 1}|
     \ge \bigl(2^{R(n) + 1} - 1\bigr) + 2 I_{\mathrm{unit}}(n),
   ```
   and summing over all $n \in \mathcal{O}(N)$ yields
   ```math
   \bigl(2^{t + 1} + 4\bigr) A_N
     \ge \sum_{n \in \mathcal{O}(N)} \bigl(2^{R(n) + 1} - 1 + 2 I_{\mathrm{unit}}(n)\bigr)
         - \sum_{n = 1}^{N} |C_k(n)| - 2\bigl(|q_N| - |q_0|\bigr).
   ```

*Proof.*
(1) Immediate from $\Delta_n + |q_n| = |C_k(n)| + |a'_n| + 2(|q_n| - |q_{n-1}|)$ telescoped over $1 \le n \le N$.
(2) *Disjointness:* If $n < n' \le n + R(n)$ with $n \in \mathcal{O}(N)$, then $C_k(n') = 0$ is even, so $n' \notin \mathcal{O}(N)$.
*Pointwise bound:* Fix $n \in \mathcal{O}(N)$ and put $R := R(n) \le t$.
- *Case A ($\sum_{r=0}^R |a'_{n+r}| \ge 1$):* Then $(2^{t+1} + 1)\sum_{r=0}^R |a'_{n+r}| \ge 2^{t+1} + 1 \ge (2^{R+1} - 1) + 2 I_{\mathrm{unit}}(n)$.
- *Case B ($a'_n = \cdots = a'_{n+R} = 0$, and either $I_{\mathrm{unit}}(n) = 0$ or $|a'_{n-1}| = 1$):* As in `GF-51` C4.1, $q_n = 2 q_{n-1} - C_k(n)$ is odd ($|q_n| \ge 1$) and $q_{n+r} = 2^r q_n$ ($0 \le r \le R$), so $\sum_{r=0}^R |q_{n+r}| \ge 2^{R+1} - 1$, while $2 I_{\mathrm{unit}}(n) |a'_{n-1}| = 2 I_{\mathrm{unit}}(n)$ whenever $I_{\mathrm{unit}}(n) = 1, |a'_{n-1}| = 1$ (and $0$ when $I_{\mathrm{unit}}(n) = 0$).
- *Case C ($a'_{n-1} = a'_n = \cdots = a'_{n+R} = 0$ and $I_{\mathrm{unit}}(n) = 1$):* From $2 q_{n-2} = C_k(n - 1) + q_{n-1} - a'_{n-1}$ with $C_k(n - 1)$ even and $a'_{n-1} = 0$, **$q_{n-1}$ MUST BE EVEN**.
  - If $q_{n-1} = 0$, then $q_n = -C_k(n) = \mp 1$ gives $|q_n| = 1$ AND $\Delta_n = |C_k(n)| + |q_n| + 0 - 0 = 2$, hence $\Delta_n + \sum_{r=0}^R |q_{n+r}| = 2 + (2^{R+1} - 1) = 2^{R+1} + 1$.
  - If $|q_{n-1}| \ge 2$, then $|q_n| = |2 q_{n-1} - C_k(n)| \ge 2|q_{n-1}| - 1 \ge 3$ and $\Delta_n \ge 0$, hence $\Delta_n + \sum_{r=0}^R |q_{n+r}| \ge 3(2^{R+1} - 1) = 2^{R+1} + 1 + 2(2^{R+1} - 2) \ge 2^{R+1} + 1$ for every $R \ge 0$!

Summing the pointwise bound over $n \in \mathcal{O}(N)$: since $\{[n, n + R(n)]\}$ are pairwise disjoint and $\{n - 1\}$ are pairwise distinct, $\sum_{n \in \mathcal{O}(N)} (\Delta_n + \sum_{r=0}^{R(n)} |q_{n+r}|) \le \sum_{j=1}^N (\Delta_j + |q_j|)$ while every $|a'_j|$ receives total coefficient at most $(2^{t+1} + 1) + 2 = 2^{t+1} + 3$. Substituting (1) adds $+A_N$, giving $(2^{t+1} + 4) A_N$ on the LHS. *(Both the exact conservation identity and the pointwise/global inequalities for $t = 1, 2$ are verified identically on the truncated series whose first $1200$ binary digits match $E_+(8), E_+(16), E_+(32)$ in `scripts/phase27_lambert_frontier.py` Section 4.1.)* $\square$

---

### 4.2 Unconditional $k_0 = 17$ for $D^+(E_+(2^k); 2) < 1$ and widened conditional $E_+(8)$ threshold $C < 1.44756$

**Theorem E5.2 (Unconditional $k_0 = 17$ for $D^+(E_+(2^k); 2) < 1$ and $E_+(2^k) \notin K_2$, & widened conditional $E_+(8)$ criterion; Paper proof + Finite certificate; External input: 2-D Selberg upper-bound sieve, Halberstam–Richert Ch. 7 Thm 7.1 / `Opera de Cribro` Ch. 7 Thm 7.1 & §7.2).**
1. *(Unconditional explicit $k_0 = 17$ — slashing `GF-51`'s $k_0 = 25$ by 8 full steps.)* For **every integer $k \ge 17$**,
   ```math
   0 < D^-(E_+(2^k); 2) \le D^+(E_+(2^k); 2) < 1, \qquad E_+(2^k) \notin K_2.
   ```
   Specifically, `scripts/phase27_lambert_frontier.py` Section 4.2 certifies $k_{\mathrm{req}} \le 16.82466 < 17$ (and even **without** NAF-splitting, $k_{\mathrm{req}} \le 16.99075 < 17$, a thin factor-$1.0005$ margin that NAF-splitting widens cleanly), with certified pre-limit gap $1 - D^+(E_+(2^{17}); 2) \ge 3.8 \times 10^{-5} > 0$.
2. *(Conditional $E_+(8)$ threshold jumped $> 19\times$ wider above Poisson $C = 1$.)* If the short-range ($j \in \{-1, 0, 1\}$) 2-point lattice collision density of $V_+$ satisfies $\sum_{d \ne 0} \#\{m \le M : m \in \mathcal{C},\, m + d \not\equiv 2(4),\, V_+(m+d) - V_+(m) = 3d - j\} \le C \cdot \delta_{\mathcal{C}} \cdot \frac{3}{4} \cdot \frac{M}{3} + o(M)$ (for $\mathcal{C} \in \{\mathcal{U}_+, \mathcal{A}_+ \setminus \mathcal{U}_+\}$) with **$C < 1.44756$** (or **$C < 1.46042$** with NAF-splitting), then Theorem E5.1 ($t = 1$) implies $D^+(E_+(8); 2) < 1$ and $E_+(8) \notin K_2$ (raising `GF-51`'s $C < 1.02341$ nearly halfway to the sieve parity barrier $C = 2$!).

*Proof.*
(1) Apply Theorem E5.1 at **$t = 1$** ($2^{t+1} + 4 = 8$), with dyadic-block parameters $u = \frac{23}{2} = 11.5$, $\alpha = \frac{12}{25} = 0.48$, $B = 4$ (and limit order $\varepsilon \to 0$ after $N \to \infty$, exactly as in `GF-51` Theorem C4.2). Five refinements combine cleanly:
1. *Exact 3-term Pascal Bonferroni bound on $W_\ell(m) \ge 5$ (zero Dickman machinery):* Define $F_3(W) := \binom{W}{5} - 5\binom{W}{6} + 15\binom{W}{7}$. By Pascal's identity,
   ```math
   F_3(W + 1) - F_3(W) = \binom{W}{4} - 5\binom{W}{5} + 15\binom{W}{6} = \frac{1}{2}\binom{W}{4} (W - 5)(W - 6) \ge 0 \qquad (\forall W \ge 5).
   ```
   Since $F_3(5) = 1$, we have $F_3(W) \ge \mathbf{1}\{W \ge 5\}$ for **every** integer $W \ge 0$ (verified for $0 \le W \le 30$). On the set $\{m \in I_\ell : m \not\equiv 2(4),\, p^2 \nmid m\ (\forall p > p_1)\}$, $W_\ell(m) \le 11$ deterministically ($\binom{W_\ell(m)}{6} \le 462$), so removing $p^2 \mid m$ ($p > p_1$) perturbs the $-5 \binom{W_\ell}{6}$ term by at most $462 \varepsilon |I_\ell|$. Evaluating $\sum \binom{W_\ell(m)}{r}$ via Mertens' theorem gives $p_W^{\mathrm{Bonf3}}(23/2, 4) = I_5(\frac{23}{2}) - 5 I_6(\frac{23}{2}) + 15 I_7(\frac{23}{2})$. Using exact outward-rounded convolutions on $n_{\mathrm{grid}} = 690$ ($690 / (23/2) = 60$ exact, upper bounds on $I_5, I_7$ and lower bound on $I_6$!) certifies $p_W^{\mathrm{Bonf3}} \le 0.02520$ (nearly halving `GF-51`'s union bound $0.047083$!).
2. *Asymptotic independence of $U_+(m)$ on good/bad sources:* Because $p^2 \nmid m$ for all $p > p_1$ forces $\tau(p) = 2$ (a power of $2$) for every prime $p > p_1$ dividing $m$, $U_+(m) = U_+(s_{\le p_1}(m))$ depends **exclusively** on primes $\le p_1$, whereas $u_\ell(m) > M_\ell^\alpha$ and $W_\ell(m) \ge 5$ depend exclusively on primes $> p_1$ (coprime to $\prod_{p \le p_1} p$). Hence the unit-source set $\mathcal{U}_+ := \{m : |U_+(m)| = 1\}$ and non-unit active set $\mathcal{A}_+ \setminus \mathcal{U}_+$ split $|\mathcal{G}_+|$ with exact densities $\delta_{\mathrm{unit}} (1 - p_{\mathrm{sm}} - p_W - O(\varepsilon + \delta))$ and $(\frac{3}{4} - \delta_{\mathrm{unit}})(1 - p_{\mathrm{sm}} - p_W - O(\varepsilon + \delta))$, respectively.
3. *Adaptive-Run + Unit-Slack collision weights at $t = 1$:* Let $\mathcal{G}_+^{\mathrm{clean}}$ be the set of good sources $m \in \mathcal{G}_+$ having no other $m' \in \mathcal{G}_+ \setminus \{m\}$ at $n(m') = n(m)$, with pure-$\mathcal{G}_+$ adaptive run $R^{\mathcal{G}}(m) \in \{0, 1\}$ and unit flag $I_{\mathrm{unit}}^{\mathcal{G}}(m)$. Pointwise for every $m \in \mathcal{G}_+$:
   - If $m \in \mathcal{U}_+$ (base gain $g_u(1) = 5$): collision at $j = -1$ loses $\le 2$, at $j = 0$ loses $\le 5$, at $j = +1$ drops $R$ from $1$ to $0$ (loses $\le 2$) $\implies$ total weight **$W_u(1) = 9$**;
   - If $m \in \mathcal{A}_+ \setminus \mathcal{U}_+$ (base gain $g_{nu}(1) = 3$): collision at $j = 0$ loses $\le 3$, at $j = +1$ loses $\le 2$ $\implies$ total weight **$W_{nu}(1) = 5$**.
   Because the pure-$\mathcal{G}_+$ intervals $\{[n(m), n(m) + R^{\mathcal{G}}(m)] : m \in \mathcal{G}_+^{\mathrm{clean}}\}$ are **pairwise disjoint** and the backward neighbors $\{n(m) - 1\}$ are **pairwise distinct**, every bad source $m'' \in \mathrm{Bad}_+$ hits at most one forward interval (loss $\le 5$) AND at most one backward neighbor (loss $\le 2$), giving worst-case bad penalty **$7 |\mathrm{Bad}_+|$**!
4. *Exact NAF-splitting of large odd parts ($|U_+(m)| > 8 w_\pm(U_+(m)) - 7$) via representation-independence of $a'_n$:* Observe first that $a'_n$, and hence $A_N = \sum_{n=1}^N |a'_n|$, is **strictly representation-independent**: for any integer arrival sequence $C_k(n)$ representing $x = \sum_{n \ge 1} C_k(n) 2^{-n}$, the tail $Y_n = \sum_{j \ge 1} C_k(n + j) 2^{-j} \equiv 2^n x \pmod 1$ determines $\varepsilon_n := Y_n - q_n = Y_n - \lfloor Y_n + \frac{1}{2} \rfloor \in [-\frac{1}{2}, \frac{1}{2})$ and therefore $a'_n = 2 \varepsilon_{n-1} - \varepsilon_n = C_k(n) + q_n - 2 q_{n-1}$ purely from $x$ itself. Consequently, whenever an active integer $m$ satisfies $|U_+(m)| > 8 w_\pm(U_+(m)) - 7$ (specifically $|U_+(m)| \in \{15, 17, 19, 21, 23, 25, 27, 29, 31, \ldots\}$), we may rewrite $\pm U_+(m) 2^{-n(m)}$ in a modified integer arrival sequence $C'_k$ using the exact NAF expansion of $U_+(m)$: its bottom $\pm 1$ digit stays at column $n(m)$ (preserving parity and the exact real value $E_+(2^k)$, hence preserving every $a'_n$ and $A_N$ identically!), while its remaining $w_\pm(U_+(m)) - 1$ shifted $\pm 1$ digits are treated conservatively as extra bad arrivals (each costing at most $7$!). Meanwhile $\sum |C'_k|$ drops by $|U_+(m)| - w_\pm(U_+(m))$, producing a net nonnegative gain of $|U_+(m)| - (8 w_\pm(U_+(m)) - 7) > 0$. Summing over the disjoint event $\{p^2 \nmid m\ (\forall p > 11)\}$ (exact density $\frac{6}{\pi^2} \prod_{p \le 11}(1 - p^{-2})^{-1}$) in pure `Fraction` arithmetic certifies $\mathrm{sav}_{\mathrm{NAF}} \ge 0.01968$.
5. *64-shell split-midpoint 2-D Selberg bound:* For any class $\mathcal{C} \subseteq \mathbb{Z}/Q_0 \mathbb{Z}$ of density $\delta_{\mathcal{C}}$ and $\mathcal{A}_+ = \{m \not\equiv 2 (4)\}$ of density $\frac{3}{4}$, the shift-averaged local density satisfies $\frac{1}{Q_0} \sum_{r \bmod Q_0} \Pr(m \in \mathcal{C},\, m + r \in \mathcal{A}_+) = \delta_{\mathcal{C}} \cdot \frac{3}{4}$ identically. Applying 64-shell Abel summation with our 2nd-order split-midpoint `sigma_2` table (whose $1/\sigma_2(s)$ multiplier holds uniformly in excluded primes $p \mid d u_1 u_2$ by monotone coupling) certifies $\mathrm{eff}_{\sigma_2} \le 1.05393$ and $p_{\mathrm{sm}} \le 0.00024$.

Substituting into Theorem E5.1 ($t = 1$, $2B - 1 = 7$; note that the boundary term satisfies $|q_N| \le |Y_N| + \frac{1}{2} = N^{o(1)} = o(N)$ since each column $n$ receives $O(\frac{\log n}{k})$ sources with $|U_+(m)| \le \tau(m) = n^{o(1)}$, so $2(|q_N| - |q_0|)/N \to 0$) yields:
```math
k_{\mathrm{req}}
  \le \frac{\bigl(\frac{15}{4} + 4 \delta_{\mathrm{unit}}\bigr) \cdot \frac{3}{4} \cdot 7 \cdot \mathrm{eff}_{\sigma_2}}{\bigl(\frac{9}{4} + 2 \delta_{\mathrm{unit}}\bigr)(1 - p_{\mathrm{sm}} - p_W^{\mathrm{Bonf3}}) - \frac{21}{4}(p_{\mathrm{sm}} + p_W^{\mathrm{Bonf3}}) - (C_{U, +} - \mathrm{sav}_{\mathrm{NAF}})}
  \le 16.82466 < 17
```
(and $16.99075 < 17$ even with $\mathrm{sav}_{\mathrm{NAF}} = 0$!). At $k = 17$, Theorem C4.1(3) gives $1 - D^+(E_+(2^{17}); 2) \ge \frac{A_N}{4 N} - o(1) \ge \frac{\mathrm{lhs} - \mathrm{coll}/17}{32 \cdot 17} \ge 3.8 \times 10^{-5} > 0$, while `GF-40` / `GF-44` supply $D^- > 0$.

(2) Setting $k = 3, t = 1, p_{\mathrm{sm}} = p_W = 0$ and replacing $(2B - 1)\mathrm{eff}_{\sigma_2}$ by $C$ gives $\frac{9}{4} + 2\delta_{\mathrm{unit}} - C \cdot \frac{3}{4}(\frac{15}{4} + 4\delta_{\mathrm{unit}})/3 > C_{U, +} - \mathrm{sav}_{\mathrm{NAF}}$, i.e.,
```math
C < \frac{4\bigl(\frac{9}{4} + 2 \delta_{\mathrm{unit}} - (C_{U, +} - \mathrm{sav}_{\mathrm{NAF}})\bigr)}{\frac{15}{4} + 4 \delta_{\mathrm{unit}}},
```
certified $\ge 1.44756$ without NAF-split and $\ge 1.46042$ with NAF-split. $\square$

---

### 4.3 Asymmetric Base-128 Limitation Theorem ($L = 7$) for $E_+(8)$ and $E_+(4)$ Asymmetric Deficit

In `GF-51` Theorem C4.3, symmetric NAF weight ($\lambda = 1$) proved base-$256$ ($L = 8$) simple nonnormality of $E_+(8)$ and showed that $L = 7$ (base $128$) fails for $\lambda = 1$ ($0.301339 < 0.302688$). Because $E_+(8)$ has twice as many positive terms ($e = 0$, density $\frac{1}{2}$) as negative terms ($e \ge 2$, density $\frac{1}{4}$), a natural attack is to weight `+1` vs `-1` asymmetrically by any nonnegative pair $(c_+, c_-) \ne (0, 0)$. Remarkably, while $\lambda = c_-/c_+ \approx \frac{4}{3}$ cuts the base-$128$ deficit by more than half, the termwise subadditive $(c_+, c_-)$ bound **never beats the potential-shifted base-$128$ floor $m_{c_+, c_-}^{(128)}$ for any $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$**.

**Theorem E5.3 (Asymmetric Base-128 Limitation Theorem [$L = 7$] for $E_+(8)$ & $E_+(4)$ Asymmetric Deficit; Paper proof + Finite certificate, zero external inputs, Objective 4).**
1. *(Exact potential-shifted $(c_+, c_-)$ base-$2^L$ floor.)* For every integer $L \ge 1$ and every nonnegative weight pair $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$, every non-dyadic real $x$ simply normal in base $2^L$ satisfies
   ```math
   \overline{w}_{c_+, c_-}(x) \ge m_{c_+, c_-}^{(2^L)} := \max_{\phi \in \mathbb{R}} \frac{1}{L \cdot 2^L} \sum_{w = 0}^{2^L - 1} \min_{c_0, c_L \in \{0, 1\}} \bigl(d_L^{(c_+, c_-)}(w, c_0, c_L) + \phi(c_L - c_0)\bigr),
   ```
   where $d_L^{(c_+, c_-)}(w, c_0, c_L)$ is the minimum $(c_+, c_-)$-weighted path cost from carry state $c_0$ to $c_L$ along the $L$-bit block $w$.
2. *(Asymmetric Base-128 Limitation for $E_+(8)$ across ALL $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$.)* Let $F_{(c_+, c_-)} := \frac{1}{3} \lim_{M \to \infty} \frac{1}{M} \sum_{m \le M} w_{c_+, c_-}(a_+(m))$ be the termwise $(c_+, c_-)$ signed-digit rate of $E_+(8)$ (writing $F(\lambda) := F_{(1, \lambda)}$ when $c_+ = 1, c_- = \lambda \ge 0$). Then for **EVERY** nonnegative weight pair $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$,
   ```math
   m_{c_+, c_-}^{(128)} < F_{(c_+, c_-)}
   ```
   strictly! At the closest normalized approach $(1, \frac{4}{3})$, $m_{1, 4/3}^{(128)} \le 0.331846 < 0.332159 \le F_{\mathrm{lo}}(\frac{4}{3})$; at the $(0, 1)$ endpoint, $m_{0, 1}^{(128)} = 0 < \frac{1}{12} \le F_{(0, 1)}$. Consequently, **the termwise subadditive $(c_+, c_-)$ signed-digit bound against the potential-shifted floor $m_{c_+, c_-}^{(128)}$ cannot prove base-$128$ ($L = 7$) simple nonnormality of $E_+(8)$ for any $(c_+, c_-) \ne (0, 0)$ without exploiting inter-term cancellations**. *(Note: $L \le 6$ is not separately certified across all $\lambda$, and exact attainment of the floor is proved at $\lambda = 1$ in `GF-51` Theorem C4.3; at $L = 8$, $\lambda = \frac{7}{5}$ widens the base-$256$ floor to $m_{1, 7/5}^{(256)} \ge 0.342382$.)*
3. *($E_+(4)$ asymmetric $(1, m)$ deficit.)* At $k = 2$, asymmetric weighting strictly worsens the cancellation deficit $\frac{1}{2}\mu_{1, m}(a_+) - A_\infty(1, m)$: certified lower bounds are $\ge 0.120348$ ($m = 1$), $\ge 0.158570$ ($m = 2$), $\ge 0.249123$ ($m = 3$), and $\ge 0.356930$ ($m = 4$).

*Proof.*
(1) Identical to `GF-51` Theorem C4.3(1): for any non-dyadic $x \in (0, 1)$ and any signed representation $x = \sum s_n 2^{-n}$, the carry $c_n = Y_n - Z_n \in \{0, 1\}$ obeys $s_n = b_n + c_n - 2 c_{n-1}$, so adding the telescoping coboundary $\phi(c_{n+L} - c_n)$ across disjoint $L$-bit blocks and averaging over $M$ blocks proves $\overline{w}_{c_+, c_-}(x) \ge m_{c_+, c_-}^{(2^L)}$.

(2) First treat the endpoint **$c_+ = 0, c_- > 0$**: normalizing by $c_-$ to $(0, 1)$, ordinary binary expansions use zero `-1` digits ($c_+ = 0$ makes `+1` digits free), so $d_L^{(0, 1)}(w, 0, 0) = 0$ for every $w \in \{0, 1\}^L$ and hence $m_{0, 1}^{(128)} = 0$; meanwhile every negative term $a_+(m) < 0$ ($m \equiv 0 \pmod 4$, density $\frac{1}{4}$) forces at least one `-1` digit, giving $F_{(0, 1)} \ge \frac{1}{3} \cdot \frac{1}{4} = \frac{1}{12} > 0 = m_{0, 1}^{(128)}$.

For **$c_+ > 0$**, divide by $c_+$ to normalize to $(1, \lambda)$ with $\lambda := c_-/c_+ \in [0, \infty)$, and write $G(\lambda) := m_{1, \lambda}^{(128)}$ and $F(\lambda) := F_{(1, \lambda)}$. Observe three structural properties:
- $G(\lambda)$ is **non-decreasing** in $\lambda$ (increasing `-1` cost cannot decrease minimum path cost), and $G(\lambda)/\lambda = m_{1/\lambda, 1}^{(128)}$ is **non-increasing** in $\lambda > 0$ (decreasing `+1` cost cannot increase minimum path cost). Therefore, on every subinterval $[\lambda_a, \lambda_b] \subset (0, \infty)$,
  ```math
  G(\lambda) \le \min\!\left(G(\lambda_b),\; \frac{\lambda}{\lambda_a} G(\lambda_a)\right) \qquad (\forall \lambda \in [\lambda_a, \lambda_b]).
  ```
- $F(\lambda)$ is **non-decreasing** and **concave** in $\lambda$ (as an average of minima of affine functions $n_+ + \lambda n_-$). To obtain a rigorous, computable, concave lower bound $F_{\mathrm{lo}}(\lambda) \le F(\lambda)$, restrict to the disjoint event $E_{\mathrm{sqf}}(151) := \{m : p^2 \nmid m\ (\forall p > 151)\}$ (exact density $p_{\mathrm{sqf}} = \frac{6}{\pi^2} \prod_{p \le 151}(1 - p^{-2})^{-1}$): on $E_{\mathrm{sqf}}(151)$, $U_+(m) = U_+(s_{\le 151}(m))$ is exact (tracked up to $|U_+| \le 256$, with overflow bounded below by $1$ for positive terms and $\lambda$ for negative terms), while on the complement $E_{\mathrm{sqf}}(151)^c$, every positive $a_+(m) > 0$ (density $\frac{1}{2}$) has $w_{1, \lambda} \ge 1$ and every negative $a_+(m) < 0$ (density $\frac{1}{4}$) has $w_{1, \lambda} \ge \lambda$. Because $F_{\mathrm{lo}}(\lambda)$ is a positive linear combination of exact minima $w_{1, \lambda}(v)$ plus linear terms, $F_{\mathrm{lo}}(\lambda)$ is **concave** on $[0, \infty)$, so on every $[\lambda_a, \lambda_b]$ it lies above its linear chord $L_{a, b}(\lambda)$.
- *Analytic tails:* For $\lambda \in [0, \frac{2}{5}]$, $G(\lambda) \le G(\frac{2}{5}) = \frac{73}{448} < \frac{1}{6} \le F(0) \le F(\lambda)$ (since every positive $a_+(m) > 0$, density $\frac{1}{2}$, forces $n_+ \ge 1$). For $\lambda \in [4, \infty)$, forbidding `-1` digits altogether (pure ordinary binary, weight pair $(1, \infty)$) gives $G(\lambda) \le G_{\mathrm{bin}} = \frac{1}{2}$ (mean binary digit weight), while $F(\lambda) \ge F_{\mathrm{lo}}(4) > 0.56 > \frac{1}{2}$!
- *Pure-`Fraction` adaptive bisection on $[\frac{2}{5}, 4]$:* On each subinterval $[\lambda_a, \lambda_b]$, $L_{a, b}(\lambda) - \min(G(\lambda_b), \frac{\lambda}{\lambda_a} G(\lambda_a))$ achieves its minimum at $\lambda_a$, $\lambda_b$, or the single interior corner $\lambda^* = \lambda_a G(\lambda_b) / G(\lambda_a)$. `scripts/phase27_lambert_frontier.py` Section 4.3 executes exact adaptive bisection over $[\frac{2}{5}, 4]$ and certifies strict positivity on all **92 covering subintervals** (minimum corner gap $\ge 4 \times 10^{-6}$ on $[\frac{115}{96}, \frac{29}{24}]$), proving $G(\lambda) < F(\lambda)$ for **every** $\lambda \in [0, \infty)$ and hence $m_{c_+, c_-}^{(128)} < F_{(c_+, c_-)}$ for every $(c_+, c_-) \in \mathbb{R}_{\ge 0}^2 \setminus \{(0, 0)\}$!

(3) Immediate from $\frac{1}{2} \mu_{1, m}(a_+) \ge \frac{3}{2} F_{\mathrm{lo}}(m)$ evaluated at $m = 1, 2, 3, 4$ in Section 4.3. *(Mesoscopic $E_+(4)$ note: since asymmetric weighting strictly increases the deficit at $k = 2$ and `GF-42` Thm B4.1 / `GF-51` §3.3 Remark prove that $B$-block cancellations vanish up to $B(M) = o((\log\log M)^{1/4}/\log\log\log M)$, breaking $E_+(4)$ requires signed-arrival cancellations at the mesoscopic lattice collision scale $B \asymp \sqrt{\log\log M}$, facing the same 2-point correlation barrier as $E(4)$ and $E^*(4)$.)* $\square$

---

## 5. Track E6: Broader Lambert Families — Asymmetric $(1, m)$ Transfer, Base-3 $\tau_2 * \chi_D$, Disjunctive $\tau_3 * \chi_D$, and General Trichotomy

### 5.1 Exact Asymmetric $(1, m)$ Transfer Theorem & five signed higher-divisor results (zero external inputs)

Symmetric NAF ($\lambda = 1$, ceiling $A_\infty(1, 1) = \frac{1}{3}$) failed in `GF-44` on the signed higher-divisor series $F_{2^k, +}(\tau_r) := \sum_{n \ge 1} \frac{\tau_{r - 1}(n)}{2^{kn} + 1}$ at $(r, k) \in \{(4, 3), (8, 5), (16, 6), (16, 7)\}$ because these series are **overwhelmingly positive** (e.g., for $r = 4$, $a_{\tau_4, +}(2^e) = \binom{e+2}{2} - \mathbf{1}_{e \ge 1}\binom{e+2}{3}$ is negative ONLY for $e \ge 4$, density $\frac{1}{16}$!). Asymmetric $(1, m)$ weighting raises the normality ceiling from $\frac{1}{3}$ up to $A_\infty(1, m) = \frac{2^m - 1}{2^{m+1} - 1} \to \frac{1}{2}$ while barely increasing the series weight — resolving ALL FOUR open `GF-44` cases and breaking `GF-44`'s symmetric order-3 barrier for $F_{16, +}(\tau_4)$ with **zero external inputs**!

**Theorem E6.1 (Asymmetric $(1, m)$ Transfer Theorem & Signed Higher-Divisor Results; Paper proof + Finite certificate, zero external inputs).**
1. *(Exact $(m + 2)$-state carry automaton and stationary rate.)* For every integer $m \ge 1$, the determinized 2-state carry automaton with digit costs $(1, m)$ (tracking normalized difference $\Delta = v_1 - v_0$ after subtracting $\min(v_0, v_1)$) closes on **exactly $m + 2$ states** $\Delta \in \{-m, -(m - 1), \ldots, 0, +1\}$, and its unique stationary rate under i.i.d. uniform bits is
   ```math
   A_\infty(1, m) := \lim_{L \to \infty} m_{1, m}^{(2^L)} = \frac{2^m - 1}{2^{m + 1} - 1}
   ```
   (verified by exact `Fraction` solution of $\boldsymbol{\pi} P = \boldsymbol{\pi}$ for all $1 \le m \le 8$).
2. *(Canonical-free Geometric Transfer & Base-$2^L$ Transfer.)* For every real $x \in \mathbb{R}$ and every $m, \ell \ge 1$,
   ```math
   D^-(x; 2) \ge 1 - 2^{-\ell} - 2^{-\ell m} - \ell\, \overline{w}_{1, m}(x)
   ```
   (at $\ell = 1$: $D^-(x; 2) \ge \frac{1}{2} - 2^{-m} - \overline{w}_{1, m}(x)$, excluding $\{2^n x\}$ from $(2^{-1}, 1 - 2^{-m})$!). Moreover, for every non-dyadic $x$ and every $L \ge 1, \phi \in [0, m]$, $\overline{w}_{1, m}(x) < m_{1, m}^{(2^L)}(\phi)$ implies both **base-$2^L$ simple nonnormality** and
   ```math
   D^-(x; 2) \ge \frac{m_{1, m}^{(2^L)}(\phi) - \overline{w}_{1, m}(x)}{2^L m_{1, m}^{(2^L)}(\phi)} > 0.
   ```
3. *(Exact subadditivity and submultiplicativity.)* For every $\lambda > 0$ and $A, B \in \mathbb{Z}$, $w_{1, \lambda}(A + B) \le w_{1, \lambda}(A) + w_{1, \lambda}(B)$; and for every $m \ge 1$ (indeed every $\lambda \ge 1$) and every $a, b \in \mathbb{Z}$, $w_{1, m}(a b) \le w_{1, m}(a)\, w_{1, m}(b)$.
4. *(Five unconditional results on signed higher-divisor Lambert series — ZERO external inputs.)* Put $F_{2^k, +}(\tau_r) := \sum_{n \ge 1} \frac{\tau_{r - 1}(n)}{2^{kn} + 1} = \sum_{m \ge 1} a_{\tau_r, +}(m) 2^{-km}$ (matching `GF-44` Theorem C.3(3)), where $a_{\tau_r, +}(p^e) = \binom{e + r - 1}{r - 1}$ for odd $p$ and $a_{\tau_r, +}(2^e) = \binom{e + r - 2}{r - 2} - \mathbf{1}_{e \ge 1} \binom{e + r - 2}{r - 1}$. Certified in `scripts/phase27_lambert_frontier.py` Section 5.1:
   - **$F_{8, +}(\tau_4)$ ($k = 3$, PREVIOUSLY OPEN in `GF-44`):** Exact joint $P \le 13$ DP $\times L_{p > 13}$ at $m = 3$ certifies $\overline{w}_{1, 3}(F_{8, +}(\tau_4)) \le 0.463097 < 0.463444 \le m_{1, 3}^{(2^{80})}(1) < \frac{7}{15} \implies$ **unconditionally simply nonnormal in base $2^{80}$ and base-2 nonnormal ($D^- > 0$)**!
   - **$F_{16, +}(\tau_4)$ ($k = 4$, BREAKS `GF-44`'s sharp symmetric order-3 barrier):** $\overline{w}_{1, 3} \le 0.347323 < \frac{3}{8} = m_{1, 3}^{(8)}(1) \implies$ **NEW unconditional base-$8$ simple nonnormality** and **NEW non-$3$-normality in base $2$** (via $(\frac{1}{2}, \frac{7}{8})$). *(Note: the resulting asymmetric discrepancy bound $D^-(F_{16, +}(\tau_4); 2) \ge 0.02767$ is weaker than `GF-44` Theorem C.3(3)'s symmetric NAF bound $D^- \ge 0.048572$, which remains the sharpest discrepancy bound; the new achievements here are base-$8$ simple nonnormality and binary order-$3$ nonnormality.)*
   - **$F_{32, +}(\tau_8)$ ($k = 5$, PREVIOUSLY OPEN in `GF-44`):** At $m = 6$, $\overline{w}_{1, 6} \le 0.423404 < \frac{7}{16} = m_{1, 6}^{(16)}(5/2) \implies$ **unconditionally simply nonnormal in base $16$**, **NOT $4$-normal in base $2$** (via $(\frac{1}{2}, \frac{15}{16})$), and **$D^-(F_{32, +}(\tau_8); 2) \ge 0.06097$**!
   - **$F_{64, +}(\tau_{16})$ ($k = 6$, PREVIOUSLY OPEN in `GF-44`):** At $m = 8$, $\overline{w}_{1, 8} \le 0.478088 < 0.488769 \le m_{1, 8}^{(256)}(7/2) \implies$ **unconditionally simply nonnormal in base $256$** and **$D^-(F_{64, +}(\tau_{16}); 2) \ge 0.01800$**!
   - **$F_{128, +}(\tau_{16})$ ($k = 7$, PREVIOUSLY OPEN in `GF-44`):** At $m = 8$, $\overline{w}_{1, 8} \le 0.409790 < \frac{7}{16} = m_{1, 8}^{(16)}(7/2) \implies$ **unconditionally simply nonnormal in base $16$**, **NOT $4$-normal in base $2$**, and **$D^-(F_{128, +}(\tau_{16}); 2) \ge 0.08630$**!

*Proof.*
(1) From normalized $(v_0, v_1)$ with $\min(v_0, v_1) = 0$ and $\Delta = v_1 - v_0 \in \{-m, \ldots, 0, +1\}$, tracing $b = 0$ ($v'_0 = v_0, v'_1 = \min(v_0 + 1, v_1 + m)$) and $b = 1$ ($v'_0 = \min(v_0 + 1, v_1 + m), v'_1 = v_1$) yields exact transitions:
- From $\Delta = +1$ ($v_0 = 0, v_1 = 1$): $b = 0 \to \Delta' = +1$ (cost $0$); $b = 1 \to \Delta' = 0$ (cost $+1$).
- From $\Delta = 0$ ($v_0 = v_1 = 0$): $b = 0 \to \Delta' = +1$ (cost $0$); $b = 1 \to \Delta' = -1$ (cost $0$).
- From $\Delta = -j$ ($1 \le j \le m - 1$, $v_0 = j, v_1 = 0$): $b = 0 \to \Delta' = +1$ (cost $+j$); $b = 1 \to \Delta' = -(j + 1)$ (cost $0$).
- From $\Delta = -m$ ($v_0 = m, v_1 = 0$): $b = 0 \to \Delta' = 0$ (cost $+m$); $b = 1 \to \Delta' = -m$ (cost $0$).
Direct verification shows the unique stationary vector is $\pi_{+1} = \frac{2^m - 1}{2^{m+1} - 1}$, $\pi_0 = \frac{2^{m-1}}{2^{m+1} - 1}$, $\pi_{-j} = \frac{2^{m-1-j}}{2^{m+1} - 1}$ ($1 \le j \le m - 1$), and $\pi_{-m} = \frac{1}{2^{m+1} - 1}$! The expected step cost is therefore
```math
A_\infty(1, m)
  = \frac{1}{2}\pi_{+1} + \frac{1}{2}\sum_{j = 1}^{m - 1} j \pi_{-j} + \frac{1}{2} m \pi_{-m}
  = \frac{(2^m - 1) + \sum_{j = 1}^{m - 1} j 2^{m - 1 - j} + m}{2(2^{m + 1} - 1)}
  = \frac{2(2^m - 1)}{2(2^{m + 1} - 1)}
  = \frac{2^m - 1}{2^{m + 1} - 1},
```
using the elementary identity $\sum_{j=1}^{m-1} j 2^{m-1-j} + m = 2^m - 1$!

(2) *Canonical-free 3-line geometric transfer:* Take any signed representation $x = \sum_{n \ge 1} s_n 2^{-n}$ ($s_n \in \{-1, 0, 1\}$) and put $Z_n := \sum_{r \ge 1} s_{n + r} 2^{-r} \equiv 2^n x \pmod 1$. Whenever $s_{n+1}, \ldots, s_{n+\ell} \ne +1$ AND $s_{n+1}, \ldots, s_{n + \ell m} \ne -1$, we have $Z_n \le \sum_{r > \ell} 2^{-r} = 2^{-\ell}$ AND $Z_n \ge -\sum_{r > \ell m} 2^{-r} = -2^{-\ell m}$, whence $\{2^n x\} \notin (2^{-\ell}, 1 - 2^{-\ell m})$! By union bound, the failure count over $0 \le n < N$ is at most $\ell \#\{n \le N + \ell : s_n = +1\} + \ell m \#\{n \le N + \ell m : s_n = -1\} \le \ell \sigma_{1, m}(x; N) + O(\ell m)$, so $F_N((2^{-\ell}, 1 - 2^{-\ell m})) \le \ell \overline{w}_{1, m}(x) + o(1)$, proving $D^-(x; 2) \ge (1 - 2^{-\ell} - 2^{-\ell m}) - \ell \overline{w}_{1, m}(x)$! (And for $F_{16,+}(\tau_4)$ at $m = 3, \ell = 1$, $(1/2, 7/8) = [\frac{4}{8}, \frac{7}{8})$ is a union of $3$ base-$2$ order-$3$ words `100`, `101`, `110`, proving non-$3$-normality; similarly $(\frac{1}{2}, \frac{15}{16})$ proves non-$4$-normality for $F_{32,+}(\tau_8)$ and $F_{128,+}(\tau_{16})$!)
*Base-$2^L$ discrepancy bound:* Since $|F_N([\frac{w}{2^L}, \frac{w+1}{2^L})) - 2^{-L}| \le D_N(x; 2)$ and $h_L^{(1, m, \phi)}(w) \ge 0$ (for $\phi \in [0, m]$, since any path with $c_L - c_0 = -1$ must include at least one `-1` transition costing $m \ge \phi$, so $d_L + \phi(c_L - c_0) \ge 0$), averaging over overlapping $L$-bit windows gives $\overline{w}_{1, m}(x) \ge \frac{1}{L}\sum_w F_N(I_w) h_L(w) - o(1) \ge (1 - 2^L D_N(x; 2)) m_{1, m}^{(2^L)}(\phi) - o(1)$, yielding $D^-(x; 2) \ge \frac{m_{1, m}^{(2^L)}(\phi) - \overline{w}_{1, m}(x)}{2^L m_{1, m}^{(2^L)}(\phi)}$.

(3) *Carry-merging lemma (subadditivity and submultiplicativity):* Given any finite multiset of signed powers of $2$, $M = \{(\sigma_\alpha, r_\alpha)\}$ ($\sigma_\alpha \in \{-1, +1\}$, $r_\alpha \in \mathbb{Z}_{\ge 0}$) representing an integer $z = \sum_\alpha \sigma_\alpha 2^{r_\alpha}$ with total $(1, \lambda)$-cost $C(M) = \sum_\alpha (\mathbf{1}[\sigma_\alpha = +1] + \lambda \mathbf{1}[\sigma_\alpha = -1])$ ($\lambda > 0$), whenever two elements share the same exponent $r$:
- replacing $(+1, r), (+1, r)$ by $(+1, r + 1)$ reduces $C$ by $1 > 0$;
- replacing $(-1, r), (-1, r)$ by $(-1, r + 1)$ reduces $C$ by $\lambda > 0$;
- cancelling $(+1, r), (-1, r)$ reduces $C$ by $1 + \lambda > 0$.
Because $|M|$ strictly decreases at every merge, iterating terminates in finitely many steps at a valid signed binary representation $z = \sum_{r \ge 0} s_r 2^r$ ($s_r \in \{-1, 0, 1\}$, distinct positions) with cost $\le C(M)$. Taking $M$ to be the multiset union of optimal representations of $A$ and $B$ proves subadditivity $w_{1, \lambda}(A + B) \le w_{1, \lambda}(A) + w_{1, \lambda}(B)$ for every $\lambda > 0$. For submultiplicativity with $\lambda = m \ge 1$, taking optimal representations $a = \sum_i \epsilon_i 2^i$ (cost $n_+(a) + m n_-(a) = w_{1, m}(a)$) and $b = \sum_j \eta_j 2^j$ (cost $n_+(b) + m n_-(b) = w_{1, m}(b)$), expanding $a b = \sum_{i, j} (\epsilon_i \eta_j) 2^{i + j}$ yields a multiset $M$ with $n_+(a) n_+(b) + n_-(a) n_-(b)$ terms of sign $+1$ and $n_+(a) n_-(b) + n_-(a) n_+(b)$ terms of sign $-1$, so carry-merging yields
```math
w_{1, m}(a b)
  \le C(M)
  = n_+(a) n_+(b) + n_-(a) n_-(b) + m\bigl(n_+(a) n_-(b) + n_-(a) n_+(b)\bigr)
  \le \bigl(n_+(a) + m n_-(a)\bigr)\bigl(n_+(b) + m n_-(b)\bigr)
  = w_{1, m}(a)\, w_{1, m}(b),
```
because $1 \le m^2$ for every $m \ge 1$.

(4) For $F_{8, +}(\tau_4)$ and $F_{16, +}(\tau_4)$ ($m = 3$), factoring every $n = s \cdot r$ into its $13$-smooth part $s$ and $13$-rough part $r$ and applying (3) yields $\overline{w}_{1, 3}(F_{2^k, +}(\tau_4)) \le \frac{1}{k} \mathbb{E}[w_{1, 3}(a_{\tau_4, +}(s_{\le 13}))] \cdot \prod_{p > 13} L_p(w_{1, 3})$, certified in pure integers in Section 5.1 (alongside pure submultiplicative Euler bounds for $r = 8, m = 6$ and $r = 16, m = 8$). Non-dyadicity is never required to deduce nonnormality: every dyadic rational is trivially nonnormal (in fact simply nonnormal in every base $2^L$, with $D^-(x; 2) = 1$), while for non-dyadic $x$ the base-$2^L$ transfer bound of part (2) applies. $\square$

---

### 5.2 Complete all-base classification of $\tau_r * \chi_D$, NEW base-3 family $F_{3^k}(\tau_2 * \chi_D)$, & disjunctive nonnormality of $F_{2^k}(\tau_3 * \chi_D)$

**Theorem E6.2 (Complete all-base classification of $\tau_r * \chi_D$, base-3 family $F_{3^k}(\tau_2 * \chi_D)$, & disjunctive nonnormality of $F_{2^k}(\tau_3 * \chi_D)$; Paper proof + Finite certificate; External inputs as itemized).**
Let $\chi_D$ be any primitive real quadratic Dirichlet character, $r \ge 1$, $b \ge 2$, and $F_{b^k}(\tau_r * \chi_D) := \sum_{n \ge 1} (\tau_r * \chi_D)(n) b^{-kn}$.
1. *(Complete $(r, b)$ classification.)*
   - **$r = 1$ (any $b \ge 2, k \ge 1$):** $(\tau_1 * \chi_D)(p) = 0$ on inert primes (Dirichlet density $\frac{1}{2}$), so support has size $O(X / \sqrt{\log X})$ and $F_{b^k}(\tau_1 * \chi_D) \in K_b$ for all $b \ge 2, k \ge 1$ (`GF-13`; *External input*).
   - **$r = 2, b = 3^t$ (NEW full-density base-3 family!):** For every prime $p$ and $e \ge 0$,
     ```math
     (\tau_2 * \chi_D)(p^e) = \begin{cases}
       \binom{e + 2}{2} & \text{if } \chi_D(p) = +1, \\
       e + 1 & \text{if } \chi_D(p) = 0, \\
       \lfloor (e + 2)/2 \rfloor & \text{if } \chi_D(p) = -1,
     \end{cases}
     ```
     so for every **unramified** prime $p \nmid D$, $(\tau_2 * \chi_D)(p) = 2 + \chi_D(p) \in \{1, 3\}$ (both exact powers of $3$; the finitely many ramified primes $p \mid D$ have $(\tau_2 * \chi_D)(p) = 2$, a finite-product factor), and $(\tau_2 * \chi_D)(n) \ge 1$ for every $n \ge 1$.
   - **$r = 3, b = 2^t$:** Full-density base-2 family (`GF-51` Theorem C5.2), upgraded to **unconditional disjunctive nonnormality** in part (3) below.
   - **All other $(r, b)$ with $r \ge 2$:** Writing $b = b_0^t$ with maximal $t \ge 1$ (so $b_0 \ge 2$ is not a proper power), both $r - 1$ and $r + 1$ are rational powers of $b$ iff $r - 1 = b_0^u$ and $r + 1 = b_0^v$ ($0 \le u < v$), i.e. $b_0^u(b_0^{v - u} - 1) = 2$, whose only solutions are $(b_0, u, v) \in \{(3, 0, 1), (2, 1, 2)\}$ (corresponding to $(r, b) = (2, 3^t)$ and $(3, 2^t)$). For every other pair $(r, b)$ with $r \ge 2$, at least one of $r \pm 1$ is $\ge 2$ and **multiplicatively independent of $b$**. By Evertse (1984, Theorem 1) and Halász (1968) (*External inputs*; a special case of Theorem E6.3 Class III below with $K = \mathbb{Q}$), $\lim_{X \to \infty} \frac{1}{X} \sum_{n \le X} w_{b, \pm}((\tau_r * \chi_D)(n)) = +\infty$.
2. *(Base-3 normality & discrepancy breakthroughs for $F_{3^k}(\tau_2 * \chi_D)$ at EVERY $k \ge 2$!)* Write $(\tau_2 * \chi_D)(n) = 3^{v_3(n)} u_3(n)$ with $3 \nmid u_3(n)$, base-$3$ digit-sum mean $C_{s_3}(D) := \lim \frac{1}{X}\sum_{n \le X} s_3(u_3(n))$, and $3$-free mean $C_{u_3}(D) := \lim \frac{1}{X}\sum_{n \le X} u_3(n)$.
   - *Zero external inputs:* Whenever $k > C_{s_3}(D)$, $\limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^N d_j(F_{3^k}(\tau_2 * \chi_D); 3) \le C_{s_3}(D)/k < 1$, proving **unconditional base-3 simple nonnormality and $D^-(F_{3^k}(\tau_2 * \chi_D); 3) > 0$**.
   - *2-D Fundamental Lemma + Dirichlet + Halász:* By the exact base-$3$ carry conservation identity $\sum_{j=1}^N (d_j + 2 q_{j-1}) = \sum_{j=1}^N C_k(j) + q_N - q_0$ (`GF-42` Lemma B1.2(1)), we have $\sum_{j=1}^N (d_j + q_{j-1}) = \frac{1}{2}\sum_{j=1}^N C_k(j) + \frac{1}{2}\sum_{j=1}^N d_j + O(\log N)$, whence dead-position density satisfies $|\mathcal{D}_N|/N \ge 1 - \frac{C_{u_3}(D) + C_{s_3}(D)}{2 k} - o(1) > 0$ whenever $k > \frac{C_{u_3}(D) + C_{s_3}(D)}{2}$, giving **$0 < D^-(F_{3^k}(\tau_2 * \chi_D); 3) \le D^+(F_{3^k}(\tau_2 * \chi_D); 3) < 1$ and $F_{3^k}(\tau_2 * \chi_D) \notin K_3$** (via the self-contained split-prime 2-D Fundamental Lemma proof below), plus $D^-(F_{3^k}(\tau_2 * \chi_D); 3^k) \to 1$ as $k \to \infty$ (via Halász's theorem and `GF-42` Theorem B2.1).
   - *Certified results for ALL FIVE tested discriminants (`scripts/phase27_lambert_frontier.py` Section 5.2):*
     - **$D = -3$:** $C_{s_3} \le 1.68559$, $C_{u_3} \in [1.85781, 1.87168]$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.77864 < 2$;
     - **$D = -4$:** $C_{s_3} \le 1.72333$, $C_{u_3} \in [2.13735, 2.14958]$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.93645 < 2$;
     - **$D = +5$:** $C_{s_3} \le 1.64457$, $C_{u_3} \in [1.71212, 1.72492]$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.68474 < 2$;
     - **$D = +8$:** $C_{s_3} \le 1.71951$, $C_{u_3} \in [2.05943, 2.07121]$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.89536 < 2$;
     - **$D = +13$:** $C_{s_3} \le 1.58665$, $C_{u_3} \in [1.98322, 1.99803]$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.79234 < 2$.
     Thus **ALL FIVE** series $F_{3^k}(\tau_2 * \chi_D)$ ($D \in \{-3, -4, 5, 8, 13\}$) are unconditionally base-$3$ simply nonnormal (zero external inputs) AND satisfy $0 < D^-(3) \le D^+(3) < 1$ and $\notin K_3$ **for every $k \ge 2$** (starting at base $9$)!
3. *(Unconditional base-2 disjunctivity & disjunctive nonnormality of $F_{2^k}(\tau_3 * \chi_D)$.)* For every primitive real quadratic $\chi_D$, every $k \ge 1$, every binary word $w \in \{0, 1\}^\ell$, and every $\varepsilon > 0$, we have for all sufficiently large $N$:
   - **Zero external inputs:**
     ```math
     \#_w\bigl(N;\, F_{2^k}(\tau_3 * \chi_D),\, 2\bigr)
       \ge N \exp\!\left(-\frac{4 + \varepsilon}{k} (\log\log N)^2 \log\log\log N\right);
     ```
   - **With Dirichlet's theorem in progressions (*External input*):**
     ```math
     \#_w\bigl(N;\, F_{2^k}(\tau_3 * \chi_D),\, 2\bigr)
       \ge N \exp\!\left(-\frac{9/8 + \varepsilon}{k} (\log\log N)^2 \log\log\log N\right).
     ```
   Combining the zero-external-input bound with `GF-51` Theorem C5.2(2) establishes **unconditional disjunctive nonnormality in base $2$** (with **zero external inputs**) for **$F_{2^k}(\tau_3 * \chi_5)$ ($k \ge 3$)** and **$F_{2^k}(\tau_3 * \chi_D)$ ($D \in \{-3, -4, 8\},\, k \ge 4$)**!

*Proof.*
(1) Writing $b = b_0^t$ with $t \ge 1$ maximal ($b_0 \ge 2$ not a proper power), an integer $m \ge 1$ is multiplicatively dependent on $b$ iff $m = b_0^e$ for some $e \ge 0$. Checking $b_0^u(b_0^{v - u} - 1) = 2$ for $0 \le u < v$: either $b_0^u = 1, b_0^v - 1 = 2 \implies (b_0, u, v) = (3, 0, 1)$ ($r = 2, b = 3^t$), or $b_0^u = 2, b_0^{v - u} - 1 = 1 \implies (b_0, u, v) = (2, 1, 2)$ ($r = 3, b = 2^t$). For any other $(r, b)$ with $r \ge 2$, at least one of $r \pm 1 \ge 2$ is multiplicatively independent of $b$ (i.e. lies outside $\mu_{\mathbb{Q}} \cdot b^{\mathbb{Q}_{\ge 0}}$), so Theorem E6.3 Class III below (with $K = \mathbb{Q}$, $\Lambda = \mathrm{id}$, and Dirichlet partition $\chi_D(p) \in \{+1, -1\}$) yields $\lim_{X \to \infty} \frac{1}{X} \sum_{n \le X} w_{b, \pm}((\tau_r * \chi_D)(n)) = +\infty$ via Evertse (1984, Theorem 1) and Halász (1968). *(Note: Senge–Straus 1973 and Stewart 1980 establish divergence for unsigned base-$b$ digit sums; signed weights $w_{b, \pm}$ use Evertse's $S$-unit theorem.)*

(2) Subadditivity of $s_3$ gives $\sum_{j=1}^N d_j \le \sum_{m \le N/k + O(\log N)} s_3(u_3(m)) = (C_{s_3}(D)/k + o(1)) N$; since a base-$3$ simply normal number has mean digit $1$, $C_{s_3}(D) / k < 1$ proves base-$3$ simple nonnormality (zero external inputs).

For $D^+ < 1$ and $\notin K_3$: since $a(m) := (\tau_2 * \chi_D)(m) = 3^{v_3(m)} u_3(m) \ge 1$ everywhere, $a(m) \le \tau_3(m) \ll_\varepsilon m^\varepsilon$, and $C_{u_3}(D) < \infty$, `GF-42` Lemma B1.2(1) at $b = 3$ gives $\sum_{j=1}^N (d_j + 2 q_{j-1}) = \sum_{j=1}^N C_k(j) + q_N - q_0 = (C_{u_3}(D)/k + o(1)) N$. Since $\mathbf{1}\{d_j \ge 1 \text{ or } q_{j-1} \ge 1\} \le d_j + q_{j-1} = \frac{1}{2}(d_j + 2 q_{j-1}) + \frac{1}{2} d_j$, dead-position density satisfies $|\mathcal{D}_N|/N \ge 1 - \frac{C_{u_3}(D) + C_{s_3}(D)}{2 k} - o(1) > 0$ whenever $k > \frac{C_{u_3}(D) + C_{s_3}(D)}{2}$. Because $v_3(p) = 0$ on inert primes (so `GF-42` Theorem B1.3's constant-prime-weight hypothesis $V(p) = \alpha \ge 1$ does not apply verbatim), we adapt `GF-42` Theorem B1.3 Steps 1–4 directly to the split-prime valuation $v_3(p) = \mathbf{1}\{\chi_D(p) = +1\}$:
- *Step 1 (Good set $\mathcal{G}$):* Fix $\varepsilon \in (0, \frac{1}{10})$, $p_1 \ge \max(5, |D|, \lceil 200/\varepsilon \rceil)$, $K_0$ with $\#\{m \le M : V_{\le p_1}(m) > K_0\} \le (\varepsilon/4 + o(1)) M$, and $\eta \in (0, \varepsilon/32]$ small enough that the 2-D Fundamental Lemma error factor at $s = \frac{3}{8\eta}$ is $\le 1 + \varepsilon$. Define $\mathcal{G} = \mathcal{G}(M)$ as the $m \in ((\log_3 M)/k, M]$ with $p^2 \nmid m$ ($\forall p > p_1$), $V_{\le p_1}(m) \le K_0$, and $u(m) := \prod_{p_1 < p \le M^\eta, p \mid m} p \le M^{1/8}$. On $\mathcal{G}$, $v_3(m) = \omega_{(p_1, M^\eta]}^{(+)}(m) + V_{\mathrm{bdd}}(m)$ with $0 \le V_{\mathrm{bdd}}(m) \le K_0 + \lfloor 1/\eta \rfloor =: B_0$, where $\omega_{(p_1, M^\eta]}^{(+)}(m) := \#\{p \in (p_1, M^\eta] : \chi_D(p) = +1,\, p \mid m\}$.
- *Step 2 (Tail $d > D_0$):* Put $D_0 := \lceil (10 L + G + B_0)/k \rceil$. Since $v_3(n) \le \omega(n) + K_0$, $k d < v_3(n) + G$ forces $\omega(n) > 10 L$, giving the identical tail bound $O_{G, B_0}(M (\log M)^{3 - 10\ln 2}) = o(M)$.
- *Step 3 (2-D Fundamental Lemma on split primes $\mathcal{P}_d^{(+)} := \{p \in (p_1, M^\eta] : p \nmid d,\, \chi_D(p) = +1\}$):* Fix $1 \le d \le D_0$. Split primes $p \in (p_1, M^\eta]$ dividing $d$ cancel in $\omega^{(+)}(m + d) - \omega^{(+)}(m)$. Writing $u_1 = \prod_{p \in \mathcal{P}_d^{(+)}, p \mid m} p$ and $u_2 = \prod_{p \in \mathcal{P}_d^{(+)}, p \mid (m + d)} p$ ($\gcd(u_1, u_2) = 1$, $u_1 u_2 \le M^{1/4}$), every such $m$ belongs to $A_d^{(+)}(u_1, u_2) := \{m \le M : u_1 \mid m,\, u_2 \mid (m+d),\, \gcd(\frac{m}{u_1}\frac{m+d}{u_2},\, P_d^{(+)}(u_1, u_2)) = 1\}$. The sifting density $g(p) = 2/p$ on $p \mid P_d^{(+)}(u_1, u_2)$ ($g(p) = 0$ elsewhere) obeys $0 \le g(p) \le \frac{2}{p} \le \frac{2}{5}$ and therefore satisfies the $\kappa = 2$ sieve dimension condition $\prod_{w \le p < z}(1 - g(p))^{-1} \le (\frac{\log z}{\log w})^2 (1 + \frac{K}{\log w})$ with an absolute constant $K$, and $|R_q| \le 2^{\omega(q)}$. The 2-D Fundamental Lemma (Halberstam–Richert Thm 2.5) at level $D = M^{3/8}$ and $z = M^\eta$ bounds $|A_d^{(+)}(u_1, u_2)|$ with main-term weights equal identically to the law of the independent trinomial sum $S_d^{(+)} = \sum_{p \in \mathcal{P}_d^{(+)}} \xi_p$ ($\Pr(\xi_p = \pm 1) = \frac{1}{p}$, $\Pr(\xi_p = 0) = 1 - \frac{2}{p}$) and total remainder $O(M^{5/8}(\log M)^3) = o(M)$.
- *Step 4 (Cramér contour shift & Paley–Zygmund):* By Dirichlet's theorem in progressions (Mertens on split primes), $E_d^{(+)} := \sum_{p \in \mathcal{P}_d^{(+)}} \frac{1}{p} = \frac{1}{2} L + O_{\chi_D, \eta, p_1}(1) - O(\log\log\log L)$ uniformly for $1 \le d \le D_0$, so $E_{\min}^{(+)} \to \infty$ and $E_{\max}^{(+)} / E_{\min}^{(+)} \to 1$. Hence `GF-42` Theorem B1.3 Step 4 applies verbatim with $E_d^{(+)}$ in place of $E_d$ and $\alpha = 1$: the Gaussian integral $\int_0^\infty \frac{e^{-u^2/(4 E_{\max}^{(+)})}}{\sqrt{4\pi E_{\min}^{(+)}}}\, du = \frac{1}{2}\sqrt{E_{\max}^{(+)}/E_{\min}^{(+)}} \to \frac{1}{2}$ cancels $E_d^{(+)} \sim \frac{1}{2} L$ identically, giving $\limsup_N \frac{1}{N} \sum_{a=1}^N (Z_a^{\mathcal{G}})^2 \le \frac{G}{k} + (1 + \varepsilon)^4 \frac{(G + B_0)^2}{k^2}$. Paley–Zygmund yields empty-$G$-window upper density $\to 0$ as $G \to \infty$, and `GF-42` Lemma B1.2(2)–(3) yields $D^+(F_{3^k}(\tau_2 * \chi_D); 3) < 1$ and $F_{3^k}(\tau_2 * \chi_D) \notin K_3$.

Finally, for $D^-(F_{3^k}(\tau_2 * \chi_D); 3^k) \to 1$: on $y$-good squarefree-tail integers $r$ ($y > |D|$), $u_3(p) = 1$ for all $p > |D|$, while for every $1 \le u < k$ the 1-bounded multiplicative function $f(r) := \mathbf{1}_{\mathrm{good}}(r) e(u v_3(r)/k)$ takes $f(p) = e(u/k) \ne 1$ on split primes ($\delta = \frac{1}{2}$) and $f(p) = 1$ on inert primes ($\delta = \frac{1}{2}$). By Dirichlet's theorem and non-vanishing of $\zeta(1 + it), L(1 + it, \chi_D)$, $\sum_p \frac{1 - \Re(f(p) p^{-it})}{p} = \infty$ for all $t \in \mathbb{R}$, so Halász's theorem (1968) implies uniform equidistribution of $v_3(n) \bmod k$ ($g = 1$), and `GF-42` Theorem B2.1 at $b = 3, g = 1$ yields $1 - D^-(F_{3^k}(\tau_2 * \chi_D); 3^k) \ll_D \frac{\log k}{k} \to 0$.

(3) Fix an inert prime $p_0$ ($\chi_D(p_0) = -1$). By `GF-51` Theorem C5.2(1), $a_D(p_0^{4m}) = (2m + 1)^2$ is an odd square for every $m \ge 0$. Encode $w \in \{0, 1\}^\ell$ as $T_0 := 2^{\ell + 1} + 2\,\mathrm{val}_2(w) + 1$ and set $s := \ell + 6$. Since $\sqrt{(T_0 + 1) 2^s} - \sqrt{T_0 2^s} > \frac{2^{\ell + 6}}{2 \sqrt{2^{\ell + 2} \cdot 2^{\ell + 6}}} = 2$, there exists an odd integer $2 m_* + 1$ with $T_0 2^s \le W_0 := (2 m_* + 1)^2 < (T_0 + 1) 2^s$ (verified on all $30$ words of length $1 \le \ell \le 4$ in Section 5.2). Because $a_D(n) \ge 1 > 0$ everywhere, any positive right tail $\eta \in (0, 1)$ gives $\lfloor W_0 + \eta \rfloor = W_0$ identically, whose top $\ell + 2$ bits equal $T_0$ (`1` $\cdot w \cdot$ `1`), containing $w$!

Now adapt Theorem E2.1 with $p_0^{4 m_*} \parallel m_0(t)$ ($M_0 := |D| p_0^{4 m_* + 1} P_0 \prod_{s'=1}^S Q_{s'}$, coprime to $u(t) := m_0(t)/(p_0^{4 m_*} P_0)$, bit-length $B_W := \ell + s + 2$) and **re-tuned zones** for $a_D = \tau_3 * \chi_D \le \tau_4$:
- Put $Y := T'^{1/4}$ and define the deterministic truncated mean $\mu_Y := \sum_{p \le Y,\, p \nmid M_0} \frac{V_D(p)}{p}$. Because $V_D(p) \in \{1, 2\}$ for every prime $p \nmid D$, elementary Mertens' theorem gives $\mu_Y \in [L - O(1), 2 L + O(1)]$ with **zero external inputs** (and Dirichlet's theorem in progressions refines this to $\mu_Y = (\frac{3}{2} + o(1)) L$). Set $r := \lceil 4\delta L \rceil$, $R := \lfloor \mu_Y + 5\delta L \rfloor + B_W + 4$, $S := \lfloor (R - 1)/k \rfloor$, $P_{\min} := \lceil L^2 \log L \rceil$, and $Y_{\mathrm{pr}} := \lceil 20 L^2 (\log L)^2 \rceil$:
  - *Zero-external-input planting:* Plant $r$ arbitrary primes in $\mathcal{P}_0$ and $c_{s'} := R - k s'$ arbitrary primes in $\mathcal{Q}_{s'}$ ($q \in (P_{\min}, Y_{\mathrm{pr}}]$, $q \nmid D p_0$; each has $V_D(q) \ge 1$). Then $T_{\mathrm{pr}} \le \frac{R^2}{2k} + O(L) \le \frac{(2 + 5\delta)^2 + o(1)}{2k} L^2$ and $\log M_0 \le T_{\mathrm{pr}} (2 + o(1)) \log L \le \frac{4 + O(\delta)}{k} L^2 \log L$.
  - *Dirichlet-sharpened split-prime planting:* Using Dirichlet's theorem in progressions ($\pi_{\mathrm{split}}(Y_{\mathrm{pr}}) - \pi_{\mathrm{split}}(P_{\min}) \gg L^2 \log L \gg T_{\mathrm{pr}}$ and $\mu_Y = (\frac{3}{2} + o(1)) L$), plant $r' := \lceil 2\delta L \rceil$ split primes in $\mathcal{P}_0$ and $c_{s'} := \lceil (R - k s')/2 \rceil$ split primes in $\mathcal{Q}_{s'}$ ($\chi_D(q) = +1$, $V_D(q) = 2$). Then $T_{\mathrm{pr}} \le \frac{R^2}{4k} + O(L) = \frac{(3/2 + 5\delta)^2 + o(1)}{4k} L^2$ and $\log M_0 \le T_{\mathrm{pr}} (2 + o(1)) \log L = \frac{9/8 + O(\delta)}{k} L^2 \log L$.
- *Truncated Turán–Kubilius & re-tuned 3-zone right tail:* Since $V_D(p) \le 2$, any integer $n \le X$ has at most $5$ primes $> Y$, so $V_{D, Y}^*(n) \le V_D(n) \le V_{D, Y}^*(n) + 10$, while $\mathbb{E}_{t \le T'}[V_{D, Y}^*(A t + B)] = \mu_Y + O(1)$ and $\mathrm{Var}_{t \le T'}(V_{D, Y}^*(A t + B)) \le 4 L + O(1)$.
  - *Zone 1 ($1 \le j \le J_0 := \lceil \frac{4 \log_2 \log X}{k} \rceil$):* No planted prime divides $m_0(t) + j$, so $g_j \mid |D| p_0^{4 m_* + 1}$ ($a_D(g_j) = O_{D, w}(1)$), and on squarefree $v_j(t)$ coprime to $M_0$ we have $a_D(v_j(t)) = 2^{V_D(v_j(t))}$ identically! Chebyshev around $\mu_Y$ (carrying the $+10$ large-prime offset) excludes $O_\delta(\frac{\log L}{L} T') = o(T')$ indices where $V_D(v_j(t)) > \mu_Y + \delta L$ or $V_D(u(t)) < \mu_Y - \delta L$, and Markov on $\sum_{s\text{ sqfull}} \frac{\log_2 \tau_4(s)}{s} < \infty$ excludes $o(T')$ indices where $\log_2 a_D(s_j(t)) > \delta L$. Since $V_D(P_0) + V_D(u(t)) \ge \mu_Y + 3\delta L$, Zone 1 is $\ll_{D, w} 2^{-\delta L} < \frac{1}{4}$ on all surviving $t$.
  - *Zone 2 ($J_0 < j \le J_1 := \lceil \frac{3 R^2}{k^2} \rceil$):* Since $P_{\min} > S + J_1 + 10$ for large $N$, still $a_D(g_j) = O_{D, w}(1)$. Writing $\tau_4(n) \le 4 \sum_{d_1 d_2 d_3 \le n^{3/4},\, d_1 d_2 d_3 \mid n} 1$ and using $T' = X^{1 - o(1)} \gg X^{3/4}$ gives the elementary progression mean $\mathbb{E}_{t \le T'}[a_D(m_0(t) + j)] \le O_{D, w}(1) \mathbb{E}_{t \le T'}[\tau_4(\tilde{v}_j(t))] \ll_{D, w} (\log X)^3$. Multiplying by $2^{-k J_0} \le (\log X)^{-4}$ yields Zone-2 average $O_{D, w}(\frac{1}{\log X}) = o(1)$.
  - *Zone 3 ($J_1 < j \le S_2 := \lceil \frac{3 \log_2 X}{k} \rceil$):* Because $M_0/(|D| p_0^{4 m_* + 1})$ is squarefree and $a_D(p) \le 4$, we have $a_D(g_j) \le O_{D, w}(1) \cdot 4^{T_{\mathrm{pr}}} = O_{D, w}(1) \cdot 2^{2 T_{\mathrm{pr}}}$. In both planting variants, $2 T_{\mathrm{pr}} \le \frac{R^2}{k} + O(L)$, whereas $k J_1 \ge \frac{3 R^2}{k}$, so $k J_1 - 2 T_{\mathrm{pr}} \ge \frac{2 R^2}{k} - O(L) > \frac{L^2}{k}$, giving Zone-3 average $\ll_{D, w} (\log X)^3 2^{-L^2/k} = o(1)$.
  - *Far tail ($j > S_2$):* Elementary $\binom{e+3}{3} \le (e+1)^3$ gives $a_D(m) \le \tau_4(m) \le \tau(m)^3 \le 8 m^{3/2}$, so $\sum_{j > S_2} a_D(m_0(t) + j) 2^{-kj} \ll X^{3/2} \cdot X^{-3} = O(X^{-3/2}) < \frac{1}{4}$.
Markov's inequality on Zones 2 and 3 yields $\ge \frac{3}{4} T'$ occurrences of $w$, proving both bounds! $\square$

---

### 5.3 General Structural Trichotomy for Multiplicative Ring-Projected Lambert Series & Algebraic Consequences

For any integer base $b \ge 2$ and $n \in \mathbb{Z}$, write $w_{b, \pm}(n) := \min\{\#\{i \ge 0 : s_i \ne 0\} : n = \sum_{i \ge 0} s_i b^i,\; s_i \in \{-(b - 1), \ldots, b - 1\}\}$ for the minimum number of nonzero signed base-$b$ digits (matching $w_\pm$ at $b = 2$), and $\overline{w}_{b, \pm}(x) := \limsup_{N \to \infty} \sigma_{b, \pm}(x; N)/N$ where $\sigma_{b, \pm}(x; N) := \min\{\#\{1 \le n \le N : s_n \ne 0\} : x = \sum_{n \ge 1} s_n b^{-n},\, |s_n| < b\}$.

**Theorem E6.3 (General Multiplicative Ring-Projected Lambert Trichotomy & Algebraic Consequences; Paper proof; External inputs as itemized).**
Let $K / \mathbb{Q}$ be a number field with ring of integers $\mathcal{O}_K$, $\Lambda : \mathcal{O}_K \to \mathbb{Z}$ a $\mathbb{Z}$-linear projection, $b \ge 2$ an integer base, and $f : \mathbb{N} \to \mathcal{O}_K$ a multiplicative function whose values at all primes $p$ outside a finite exceptional set $P_{\mathrm{exc}}$ depend only on a finite Dirichlet or Chebotarev partition $\mathcal{P} \setminus P_{\mathrm{exc}} = \bigsqcup_{j=1}^M \mathcal{P}_j$ with positive Dirichlet densities $\delta_j > 0$ (where $f(p) = \alpha_j \in \mathcal{O}_K$ for $p \in \mathcal{P}_j$, with polynomial prime-power growth $\|f(p^e)\| \ll (e + 1)^C$ in a fixed norm on $K$). Put $K_f := \mathbb{Q}(\alpha_1, \ldots, \alpha_M) \subseteq K$, assume the non-degeneracy condition **$\Lambda|_{K_f} \not\equiv 0$**, and set $F(b^k) := \sum_{n \ge 1} \Lambda(f(n)) b^{-kn}$. Under the strict precedence **Class I $\succ$ Class II $\succ$ Class III**, $f$ falls into exactly one of three **disjoint, exhaustive** algebraic classes:
1. **Class I (Sparse zero-prime class; takes precedence; External input: `GF-13` / Wirsing–Selberg–Delange):** $\alpha_j = 0$ for at least one $j \in \{1, \ldots, M\}$. Then $\#\{n \le X : f(n) \ne 0\} = O(X / (\log X)^{\delta_j}) = o(X)$ and $F(b^k) \in K_b$ for **every** $b \ge 2, k \ge 1$ (e.g. $1 * \chi$ for even-order characters, $\tau_1 * \chi_D$).
2. **Class II (Zero non-torsion rank mod $\langle b \rangle$; ZERO external inputs for boundedness & base-$b$ nonnormality):** Every $\alpha_j$ is nonzero and torsion modulo $\langle b \rangle$, i.e., **$\alpha_j \in \mu_K \cdot b^{\mathbb{Q}_{\ge 0}}$** for all $1 \le j \le M$ (equivalently $\alpha_j^{e_j} \in \mu_K \cdot b^{\mathbb{Z}_{\ge 0}}$ for some integer $e_j \ge 1$, i.e. the subgroup $\langle \alpha_1, \ldots, \alpha_M, b \rangle / \langle b \rangle \subset K^\times / \langle b \rangle$ is **finite torsion**). Then $\limsup_{X \to \infty} \frac{1}{X} \sum_{n \le X} w_{b, \pm}(\Lambda(f(n))) \le C_{f, b} < \infty$, and the elementary base-$b$ geometric transfer bound $D^-(x; b) \ge 1 - 2 b^{-2} - 2 \overline{w}_{b, \pm}(x)$ yields unconditional **base-$b$ nonnormality and $D^-(F(b^k); b) > 0$** for every $k > \frac{2 C_{f, b}}{1 - 2 b^{-2}}$ (with **zero external inputs**!).
   - *Rigorous algebraic consequences:*
     - **Unitary alternating-divisor identity:** The unitary alternating-divisor series $\sum_{m \ge 1} \bigl(\sum_{d \parallel m} (-1)^{d-1}\bigr) 2^{-km}$ collapses identically to $E_{\mathrm{odd}}^*(2^k)$ (verified in Section 5.2: for $e \ge 1$, unitary divisors of $2^e u$ pair $d \leftrightarrow 2^e d$ with opposite signs; note this series is distinct from `GF-44`'s $E_{\mathrm{alt}, +}^*(2^k) = \sum_{m \ge 1} \frac{(-1)^{m-1}\mu^2(m)}{2^{km} + 1}$).
     - **Periodic weights & finite linear combinations:** Because $w_{1, m}(A + B) \le w_{1, m}(A) + w_{1, m}(B)$ is subadditive (Theorem E6.1(3)), any finite **integer** linear combination $\sum_{j=1}^r c_j F_j(2^k)$ ($c_j \in \mathbb{Z}$) of Class-II base-$2$ series — and any integer periodic-weighted twist $\sum_{n \ge 1} c(n \bmod Q) a(n) 2^{-kn}$ — retains bounded $(1, m)$ signed-digit rate $\le \frac{1}{k} \sum_{j=1}^r w_{1, m}(c_j) \mu_{1, m}(F_j)$, proving unconditional base-$2$ nonnormality whenever this sum lies below $A_\infty(1, m)$ (**zero external inputs**). For finite **rational** combinations $\sum_{j=1}^r \frac{p_j}{q_j} F_j(2^k)$, clearing the common denominator $D = \mathrm{lcm}(q_j)$ gives nonnormality of $D F$ with zero external inputs, whence $F$ is nonnormal in base $2$ by invariance of normality under nonzero rational multiplication (Wall 1949 / Maxfield 1953; *External input*).
3. **Class III (Positive non-torsion rank mod $\langle b \rangle$; External inputs: Evertse 1984 Thm 1, Halász 1968, non-vanishing of Dirichlet/Hecke $L$-functions on $\Re(s) = 1$):** Every $\alpha_j$ is nonzero, and at least one $\alpha_{j^*} \notin \mu_K \cdot b^{\mathbb{Q}_{\ge 0}}$ (equivalently $\langle \alpha_1, \ldots, \alpha_M, b \rangle / \langle b \rangle$ has positive torsion-free rank — covering unequal archimedean conjugates as in odd cyclotomic orders $m \ge 5$, CM / imaginary-quadratic elements with equal archimedean absolute values such as $1 + 2i \in \mathbb{Z}[i]$, and rational integers multiplicatively independent of $b$). Then
   ```math
   \lim_{X \to \infty} \frac{1}{X} \sum_{n \le X} w_{b, \pm}\bigl(\Lambda(f(n))\bigr) = +\infty,
   ```
   obstructing bounded signed-digit transfer uniformly across every $k \ge 1$.

*Proof.*
**Disjointness and exhaustiveness** are immediate from the precedence rule.

**Class I:** Direct from `GF-13` (Wirsing / Selberg–Delange) on $\mathcal{P}_j$ of density $\delta_j > 0$.

**Class II:** For each $1 \le j \le M$, $\alpha_j^{e_j} = \zeta_j b^{a_j}$ for integers $e_j \ge 1, a_j \ge 0$ and $\zeta_j \in \mu_K$ (nonnegativity $a_j \ge 0$ follows from $\alpha_j \in \mathcal{O}_K$). Put $E := \mathrm{lcm}(e_1, \ldots, e_M)$. Factor any $n \ge 1$ as $n = s \cdot t$ where $t$ is squarefree, coprime to $s$ and $P_{\mathrm{exc}}$, and $s$ is a product of prime powers $p^e$ with $p \in P_{\mathrm{exc}}$ or $e \ge 2$. Writing $k_j(t) := \#\{p \mid t : p \in \mathcal{P}_j\} = E q_j + r_j$ ($0 \le r_j < E$), we have $f(t) = b^{m(t)} \beta(t)$ with $m(t) \in \mathbb{Z}_{\ge 0}$ and $\beta(t) := \prod_{j=1}^M \zeta_j^{(E/e_j) q_j} \alpha_j^{r_j}$ lying in the **finite** set $\mathcal{F} := \mu_K \cdot \{\prod_{j=1}^M \alpha_j^{r_j} : 0 \le r_j < E\} \subset \mathcal{O}_K$. By $b$-scale invariance of $w_{b, \pm}$ and the bound $w_{b, \pm}(z) \le \lceil \log_b(|z| + 1) \rceil + 1$ ($z \in \mathbb{Z}$),
```math
w_{b, \pm}\bigl(\Lambda(f(n))\bigr)
  = w_{b, \pm}\bigl(\Lambda(f(s) \beta(t))\bigr)
  \ll_{K, \Lambda, \mathcal{F}, b} 1 + \log\bigl(1 + \|f(s)\|\bigr)
  \ll 1 + \sum_{p^e \parallel s} \log(e + 1).
```
Since $\sum_{s} \frac{1 + \sum_{p^e \parallel s} \log(e + 1)}{s} < \infty$ (over all $s$ supported on $P_{\mathrm{exc}}$ and squarefull integers), we obtain $\limsup_{X \to \infty} \frac{1}{X} \sum_{n \le X} w_{b, \pm}(\Lambda(f(n))) \le C_{f, b} < \infty$ with zero external inputs. For the base-$b$ discrepancy transfer, take any signed representation $x = \sum_{n \ge 1} s_n b^{-n}$ ($|s_n| < b$) and put $Z_n := \sum_{r \ge 1} s_{n+r} b^{-r} \equiv b^n x \pmod 1$: whenever $s_{n+1} = s_{n+2} = 0$, we have $|Z_n| \le \sum_{r \ge 3} (b - 1) b^{-r} = b^{-2}$, so $\{b^n x\} \notin (b^{-2}, 1 - b^{-2})$. By union bound, $F_N((b^{-2}, 1 - b^{-2})) \le 2 \sigma_{b, \pm}(x; N)/N + O(1/N)$, yielding $D^-(x; b) \ge 1 - 2 b^{-2} - 2 \overline{w}_{b, \pm}(x)$ for every real $x$ (and hence $D^-(F(b^k); b) \ge 1 - 2 b^{-2} - \frac{2 C_{f, b}}{k} > 0$ for all $k > \frac{2 C_{f, b}}{1 - 2 b^{-2}}$).

**Class III:** Let $L / \mathbb{Q}$ be the Galois closure of $K_f = \mathbb{Q}(\alpha_1, \ldots, \alpha_M)$, $\Sigma := \mathrm{Hom}_{\mathbb{Q}}(K_f, L)$, and $N_0 := |\mu_L| < \infty$. Because $\Lambda|_{K_f} : K_f \to \mathbb{Q}$ is nonzero and the trace pairing on $K_f / \mathbb{Q}$ is non-degenerate, there exists a unique $c \in K_f^\times$ such that $\Lambda(x) = \operatorname{Tr}_{K_f/\mathbb{Q}}(c x) = \sum_{\sigma \in \Sigma} c_\sigma \sigma(x)$ for all $x \in \mathcal{O}_K \cap K_f$, with $c_\sigma := \sigma(c) \in L^\times$. For every squarefree $n$ coprime to $P_{\mathrm{exc}}$, writing $\mathbf{k}(n) = (k_1(n), \ldots, k_M(n))$ and $u_\sigma(\mathbf{k}) := \prod_{j=1}^M \sigma(\alpha_j)^{k_j} \in L^\times$, we have $\Lambda(f(n)) = \sum_{\sigma \in \Sigma} c_\sigma u_\sigma(\mathbf{k}(n))$.

1. *Grouping $\Sigma$ modulo roots of unity $\mu_L$:* Define an equivalence relation on $\Sigma$ by $\sigma_1 \sim \sigma_2 \iff \sigma_1(\alpha_j) / \sigma_2(\alpha_j) \in \mu_L$ for every $1 \le j \le M$. Pick one representative $\sigma_{\mathcal{C}} \in \mathcal{C}$ for each equivalence class $\mathcal{C} \in \Sigma / {\sim}$. Then on every congruence class $\mathbf{k} \equiv \mathbf{r} \pmod{N_0}$ ($\mathbf{r} \in (\mathbb{Z}/N_0\mathbb{Z})^M$),
   ```math
   \Lambda\!\left(\prod_{j = 1}^{M} \alpha_j^{k_j}\right)
     = \sum_{\mathcal{C} \in \Sigma/{\sim}} C_{\mathcal{C}}(\mathbf{r})\, u_{\sigma_{\mathcal{C}}}(\mathbf{k}), \qquad
   C_{\mathcal{C}}(\mathbf{r}) := \sum_{\sigma \in \mathcal{C}} c_\sigma \prod_{j = 1}^{M} \left(\frac{\sigma(\alpha_j)}{\sigma_{\mathcal{C}}(\alpha_j)}\right)^{r_j} \in L.
   ```
   Because $\Lambda|_{K_f} \not\equiv 0$ and the monoid $\langle \alpha_1, \ldots, \alpha_M \rangle$ spans $K_f$ over $\mathbb{Q}$, $C_{\mathcal{C}}(\mathbf{r})$ cannot vanish for all $(\mathcal{C}, \mathbf{r})$. Fix $\mathbf{r}^* \in (\mathbb{Z}/N_0\mathbb{Z})^M$ and a class $\mathcal{C}_0$ with $C_{\mathcal{C}_0}(\mathbf{r}^*) \ne 0$, and put $\mathcal{C}_{\mathrm{act}} := \{\mathcal{C} : C_{\mathcal{C}}(\mathbf{r}^*) \ne 0\} \ni \mathcal{C}_0$. Set $\mathcal{E}(\mathbf{r}^*) := \{n \le X : \mu^2(n) = 1,\, \gcd(n, P_{\mathrm{exc}}) = 1,\, \mathbf{k}(n) \equiv \mathbf{r}^* \pmod{N_0}\}$.
2. *Reduction of bounded $w_{b, \pm}$ on $\mathcal{E}(\mathbf{r}^*)$ to finitely many affine hyperplanes (via Evertse 1984 & Kronecker's theorem):* Fix any integer $B \ge 1$ and let $S$ be the finite set of places of $L$ containing all infinite places, all finite places dividing $b$, all places dividing any $\sigma(\alpha_j)$ ($1 \le j \le M, \sigma \in \Sigma$), all places where any $C_{\mathcal{C}}(\mathbf{r}^*)$ has nonzero valuation, and all places dividing any $1 \le d < b$. If $n \in \mathcal{E}(\mathbf{r}^*)$ satisfies $w_{b, \pm}(\Lambda(f(n))) \le B$, then
   ```math
   \sum_{\mathcal{C} \in \mathcal{C}_{\mathrm{act}}} C_{\mathcal{C}}(\mathbf{r}^*)\, u_{\sigma_{\mathcal{C}}}(\mathbf{k}(n)) - \sum_{\ell = 1}^{B'} d_\ell b^{e_\ell} = 0
   ```
   for some $0 \le B' \le B$, $d_\ell \in \{-(b - 1), \ldots, b - 1\} \setminus \{0\}$, and $e_\ell \in \mathbb{Z}_{\ge 0}$ — an $S$-unit equation in $\mathcal{O}_{L, S}^\times$. Take a **minimal** (no proper nonempty vanishing subsum) vanishing subsum $(\mathcal{I}, J)$ containing $\mathcal{C}_0$. Because $C_{\mathcal{C}_0}(\mathbf{r}^*) u_{\sigma_{\mathcal{C}_0}}(\mathbf{k}) \ne 0$, the subsum has at least two terms, yielding two exhaustive cases:
   - *Case A ($\mathcal{I}$ contains some $\mathcal{C}_1 \ne \mathcal{C}_0$):* By **Evertse (1984, *Compos. Math.* 53, Theorem 1)**, the projective ratio $\frac{u_{\sigma_{\mathcal{C}_1}}(\mathbf{k})}{u_{\sigma_{\mathcal{C}_0}}(\mathbf{k})} = \prod_{j=1}^M \beta_j^{k_j}$ ($\beta_j := \sigma_{\mathcal{C}_1}(\alpha_j)/\sigma_{\mathcal{C}_0}(\alpha_j)$) takes only finitely many values $\gamma \in L^\times$. Because $\mathcal{C}_1 \not\sim \mathcal{C}_0$, some $\beta_{j_0}$ is **not a root of unity**; by **Kronecker's theorem**, there exists a place $v \in S$ (finite or infinite) with $\log|\beta_{j_0}|_v \ne 0$. Taking $\log|\cdot|_v$ confines $\mathbf{k}(n)$ to finitely many affine hyperplanes $\sum_{j=1}^M (\log|\beta_j|_v) k_j = \log|\gamma|_v$ with nonzero normal vector.
   - *Case B ($\mathcal{I} = \{\mathcal{C}_0\}$):* Then $J \ne \emptyset$. Pick $\ell_0 \in J$; by **Evertse (1984, Theorem 1)** (and finiteness of $d_{\ell_0}$), the ratio $b^{-e_{\ell_0}} \prod_{j=1}^M \sigma_{\mathcal{C}_0}(\alpha_j)^{k_j}$ takes only finitely many values $\gamma \in L^\times$. Consider the logarithmic place map $\Phi : L^\times \to \mathbb{R}^S$, $\Phi(x) := (\log|x|_v)_{v \in S}$, whose kernel is $\mu_L$ by Kronecker's theorem. For the Class-III index $j^*$ ($\alpha_{j^*} \notin \mu_K \cdot b^{\mathbb{Q}_{\ge 0}}$), the vectors $\Phi(\sigma_{\mathcal{C}_0}(\alpha_{j^*}))$ and $\Phi(b)$ are **$\mathbb{R}$-linearly independent**: indeed, if $\Phi(\sigma_{\mathcal{C}_0}(\alpha_{j^*})) = \lambda \Phi(b)$ for some $\lambda \in \mathbb{R}$, evaluating at any finite place $v \mid b$ (where $\log|b|_v = -e_v \log p_v \ne 0$ and $\log|\sigma_{\mathcal{C}_0}(\alpha_{j^*})|_v = -a_v \log p_v$ with $a_v, e_v \in \mathbb{Z}$) forces $\lambda = a_v / e_v = p / q \in \mathbb{Q}$ ($q \ge 1$), whence $\Phi(\sigma_{\mathcal{C}_0}(\alpha_{j^*})^q / b^p) = \mathbf{0} \implies \sigma_{\mathcal{C}_0}(\alpha_{j^*})^q / b^p \in \mu_L \implies \alpha_{j^*} \in \mu_K \cdot b^{\mathbb{Q}_{\ge 0}}$, contradiction! Pick a linear functional $\psi : \mathbb{R}^S \to \mathbb{R}$ with $\psi(\Phi(b)) = 0$ and $\psi(\Phi(\sigma_{\mathcal{C}_0}(\alpha_{j^*}))) \ne 0$. Applying $\psi \circ \Phi$ eliminates $b^{-e_{\ell_0}}$ identically and confines $\mathbf{k}(n)$ to finitely many affine hyperplanes $\sum_{j=1}^M \psi(\Phi(\sigma_{\mathcal{C}_0}(\alpha_j))) k_j = \psi(\Phi(\gamma))$ with nonzero $j^*$-th coordinate.
3. *Positive density of $\mathcal{E}(\mathbf{r}^*)$ and zero density of every affine hyperplane (via Halász 1968):* For any bounded function $g$ taking constant values $g_j$ on $\mathcal{P}_j$ and any real $t \ne 0$, expressing $\mathbf{1}_{p \in \mathcal{P}_j}$ in terms of Dirichlet characters (or, in the Chebotarev case, characters induced via Brauer's theorem from 1-dimensional Hecke characters) and invoking non-vanishing of Dirichlet / Hecke $L$-functions at $1 + it$ ($t \ne 0$) gives $\sum_{p \in \mathcal{P}_j} p^{-\sigma - it} = O_t(1)$ as $\sigma \to 1^+$, whence $\sum_p \frac{1 - \Re(g(p) p^{-it})}{p^\sigma} = \log\frac{1}{\sigma - 1} + O_t(1) \to \infty$ automatically for every $t \ne 0$.
   - For $\mathcal{E}(\mathbf{r}^*)$, Fourier orthogonality mod $N_0$ expresses $\mathbf{1}_{\mathbf{k}(n) \equiv \mathbf{r}^* (N_0)}$ using $g_{\mathbf{a}}(n) := \mu^2(n) \mathbf{1}_{\gcd(n, P_{\mathrm{exc}})=1} e(\mathbf{a} \cdot \mathbf{k}(n)/N_0)$. For every $\mathbf{a} \ne \mathbf{0}$, some $a_{j^*} \not\equiv 0 \pmod{N_0}$, so $1 - \Re(g_{\mathbf{a}}(p)) > 0$ on $\mathcal{P}_{j^*}$ ($\delta_{j^*} > 0$) gives divergence at $t = 0$ as well; Halász's theorem (1968) yields $|\mathcal{E}(\mathbf{r}^*)|/X \to \delta_{\mathrm{exc}} / N_0^M > 0$.
   - For any nonzero $\mathbf{v} \in \mathbb{R}^M$ ($v_{j^*} \ne 0$) and any $C \in \mathbb{R}$, the Fejér kernel identity $\mathbf{1}_{y = 0} \le (\frac{\sin \pi y}{\pi y})^2 = \int_{-1}^1 (1 - |\theta|) e(\theta y)\, d\theta$ with $g_\theta(n) := e(\theta\, \mathbf{v} \cdot \mathbf{k}(n))$ yields $\frac{1}{X} \#\{n \le X : \mathbf{v} \cdot \mathbf{k}(n) = C\} \le \int_{-1}^1 (1 - |\theta|) e(-\theta C) (\frac{1}{X} \sum_{n \le X} g_\theta(n))\, d\theta \to 0$ by Halász's theorem (at every $\theta \notin \frac{1}{v_{j^*}} \mathbb{Z}$, $g_\theta(p) \ne 1$ on $\mathcal{P}_{j^*}$ handles $t = 0$) and Dominated Convergence.

Combining (1)–(3), for every $B \ge 1$ we have $w_{b, \pm}(\Lambda(f(n))) > B$ on a set of asymptotic density $\delta_{\mathrm{exc}} / N_0^M > 0$, proving $\frac{1}{X} \sum_{n \le X} w_{b, \pm}(\Lambda(f(n))) \to +\infty$. $\square$

**Remark E6.3a (Proof sketches for signed Class-II $D^+ < 1$ extensions — NOT `Paper proof`; excluded from registry `Paper proof` scope).**
Establishing $D^+(F(b^k); b) < 1$ and $F(b^k) \notin K_b$ for general signed Class-II series at large $k$ is **not** proved in Theorem E6.3 above because Theorem E5.1/E5.2's signed isolation machinery assumes base $b = 2$ and odd unit-type marks, whereas $\Lambda(\zeta)$ can be even or zero. Two concrete candidates for future full proofs are:
1. *Alternating cubic $L_{-, +}(2^k)$ ($\chi \bmod M$ cubic with $\chi(2) = 1$, $M \in \{31, 43, 109, 127\}$):* Split primes ($\chi(p) = 1$, density $\frac{1}{3}$) have $c(p) = 2$ ($v_2 = 1$), while inert primes have $1 + \omega = -\omega^2 \in \mu_6$; however, $c_{\mathrm{alt}, -}(m)$ vanishes with positive density (when $(1 * \chi)(u) \in \mathbb{R}$ as well as at $v_2(m) = 1$) and can carry extra factors of $2$, so proving $D^+(L_{-, +}(2^k); 2) < 1$ requires adapting `GF-42` Theorem B1.4's $\kappa = \frac{2}{3}$ Fundamental Lemma (not applying E5.2 verbatim).
2. *Term-alternating unitary series $\widetilde{E}_{\mathrm{alt}}^*(2^k) := \sum_{n \ge 1} (-1)^{n-1} 2^{\omega(n)} 2^{-kn}$:* Distinct from `GF-44`'s $E_{\mathrm{alt}, +}^*(2^k) = \sum_{m \ge 1} \frac{(-1)^{m-1}\mu^2(m)}{2^{km} + 1}$, this series has $|U(n)| \equiv 1$ everywhere ($\delta_{\mathrm{unit}} = 1, C_U = 1$), making it a direct candidate for a future Theorem E5.1/E5.2 adaptation at smaller $k_0$.

---

## 6. Prior Art, Attribution, and External Inputs Verification Table

### 6.1 Prior Art & Attribution
- **Erdős–Borwein disjunctivity (`BC-37`–`BC-39`):** Captain Sude's external Lean 4 release `erdos-borwein-disjunctivity-elementary` (8 September 2026) gave a **Lean-verified** elementary proof of base-2 disjunctivity for $E(2)$ (`BC-37`) with count $\ge N \exp(-70{,}000 (\log\log N)^3)$. `GF-52` (`notes/phase26/mesoscopic-carry-correlations.md` Theorem C5.3) extended the elementary CRT + Markov method via the Odd-Target Guard-Bit Lemma and unified $3^{W-1}$ planting to $E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)$ ($k \ge 1$) with paper constant $37/k$. Theorem E2.1 here breaks the $(\log\log N)^3$ barrier down to $\frac{1 + \varepsilon}{k} (\log\log N)^2 \log\log\log N$ (with zero external inputs), while Theorem E2.2 proves unconditional positive lower word density at $k \ge k_0(w)$ and Theorem E2.3 proves small-$k$ positive lower density for `0^r 1` / `1 0^r` starting at $E_{\mathrm{odd}}(8), E^*(8), E(16), E(32)$.
- **Classical Lambert frontier in this repository:** Builds directly on `GF-36` ($E(2^k)$ simple nonnormality $k \ge 3$), `GF-40` ($E_+(2^k)$ NAF transfer), `GF-41` ($E(4), E(2), E^*(4)$ carry-correlation framework & `PUB(C)`/`LLB(c)`), `GF-42` ($D^+ < 1$, dead-position lemma, $E_+(4)$ block scaling), `GF-44` (NAF geometric transfer & signed higher-divisor barriers), and `GF-51` / `GF-52` (2-column $E(4)$ criterion, factorial-moment & Fourier thresholds, unconditional `PUB(C)`, $k_0 = 25$, base-$256$ $E_+(8)$, cubic & $\tau_3 * \chi_D$ classifications).
- **External analytic number theory inputs:** Strictly isolated in the verification table below. **Cross-model review is not independent human peer review.**

### 6.2 External Inputs Verification Table

| Theorem(s) | External Input Cited | Exact Mathematical Role | Status / Zero-External Subset |
| :--- | :--- | :--- | :--- |
| **E2.1, Prop E2.4, E3.2(2), E4.1, E4.2, E4.3(3) barrier, E5.1, E5.3, E6.1, E6.2(2) base-3 SN, E6.2(3) ($\frac{4+\varepsilon}{k}$), E6.3 Class II (nonnormality & integer combinations)** | **None** | Self-contained elementary / algebraic / pure-integer proofs | **100% zero external inputs** |
| **E2.2, E4.3(1), E5.2** | 2-D Selberg upper-bound sieve (Halberstam–Richert, *Sieve Methods*, 1974, Ch. 6–7, Thm 7.1; Friedlander–Iwaniec, *Opera de Cribro*, AMS 2010, Ch. 7, Thm 7.1 & §7.2) | Uniform upper bound $\le (1/\sigma_2(s) + o(1)) \frac{X}{Q} V_2(z)$ on $2$-dimensional sifted progressions (uniform in excluded primes by monotone coupling) | Standard textbook theorem; `sigma_2` bounds & Abel sums self-certified in pure integers |
| **E2.3, E4.3(3) limit, E6.2(2) ($D^+ < 1$)** | 2-D Fundamental Lemma of the Combinatorial Sieve (Halberstam–Richert Thm 2.5; `GF-42` Thm B1.3 / split-prime adaptation) | Empty $G$-window density $\to 0$ and marked $L^2$-concentration for shift-averaged second moment | Standard textbook theorem; base-3 simple nonnormality in E6.2(2) and the E4.3(3) mixing Markov barrier need **zero** external inputs |
| **E3.1** | $6$-D Selberg upper-bound sieve at trivial polynomial level $\theta = 1$ (Halberstam–Richert Ch. 6–7, Thm 7.1; `Opera de Cribro` Ch. 7, Thm 7.1 & §7.2) **and** Fundamental Lemma of the Combinatorial Sieve (Halberstam–Richert Thm 2.5) | Upper bound $\le (1/\sigma_6(s_p) + o(1)) \frac{T}{p} V(z)$ on $6$-tuple linear forms & 1-step Buchstab (with Fundamental Lemma for $S(\mathcal{A}, z_0)$) | **Eliminates** Bombieri–Vinogradov, Maynard–Tao, & Polymath8b; $\sigma_6$ & tail self-certified in pure integers |
| **E3.2(1)** | 3-D Fundamental Lemma (via `GF-51` Thm C3.1 `PUB(C)`) | Uniform triple-collision upper bound $\le C |I|/L$ | Standard textbook theorem; E3.2(2) uses **zero** external inputs (Remark E3.2a is a structural diagnosis) |
| **E4.3(2) [Proof sketch]** | $r$-D Fundamental Lemma (Halberstam–Richert Thm 2.5) | Higher-order $r$-th lattice-scale factorial moment upper bound ($r \ge 3$) | Proof sketch ($r = 2$ is fully proved in E4.3(1) using only 2-D Selberg) |
| **E6.2(1–3), E6.3 (Class I, Class III, rational scaling)** | Dirichlet's theorem in progressions, Halász (1968), non-vanishing of Dirichlet / Hecke $L$-functions on $\Re(s) = 1$, Wirsing / Selberg–Delange (`GF-13`), Evertse (1984, *Compos. Math.* 53, Thm 1), Wall (1949) / Maxfield (1953) | Split-prime density for E6.2(2) ($D^+ < 1$) and E6.2(3) ($\frac{9/8+\varepsilon}{k}$ constant), equidistribution of $v_3 \bmod k$ ($D^-(3^k) \to 1$), sparse support of Class I ($r = 1$), signed-digit divergence of Class III (via Evertse + Kronecker + Fejér–Halász), and rational-scaling invariance in E6.3(2) | Standard published theorems; $F_{2^k}(\tau_3 * \chi_D)$ disjunctivity with $\frac{4 + \varepsilon}{k}$ (and hence disjunctive nonnormality!), all base-3 simple nonnormality in E6.2(2), and Class II nonnormality / integer combinations in E6.3 need **zero** external inputs |

---

## 7. Exact Reproduction, Certificate Audit, Open Questions, and Proposed Registry Candidates

### 7.1 Exact Reproduction & Certificate Audit (`scripts/phase27_lambert_frontier.py`)

Run directly on Windows (no WSL):
```powershell
python -B scripts/phase27_lambert_frontier.py
```
- **Pure Python standard library only** (`ast`, `math`, `sys`, `fractions`).
- **AST Zero-Float Audit:** Built into `ast_zero_float_audit()` inside `main()` — asserts zero `float` literals, zero `float()` casts, and zero floating-point `math.*` calls across the entire file.
- **Exact Counts:** `15,326 [exact] + 8,939 [encl] = 24,265` zero-float checks passed (`+ 3 [finite]` prefix checks), exit code `0` (`~23–34 s` on Windows, machine-dependent).

| Section | Certified Quantity | Pure-Integer / `Fraction` Result | Outward-Rounded Pin |
| :--- | :--- | :--- | :--- |
| **Shared** | $C_U$, $C_{U,\mathrm{odd}}$, $C_{U,+}$, $\delta_{\mathrm{unit}}$ | Primes $\le 15{,}000$ + tails | $[2.076295, 2.076715]$, $[1.402435, 1.402720]$, $[1.220291, 1.220539]$, $[0.593166, 0.593206]$ |
| **1 (E2)** | `010` / `0110` thresholds $k_0$; `0^r 1` small-$k$ bounds | 20-shell 2-D Selberg + 3-term Bonf; $C_U + (r-1) C_{\mathrm{pop}}$ | `010`: $91.0839$ ($E_{\mathrm{odd}}$), $97.0533$ ($E$); `0110`: $167.8120$, $175.6997$; $2.580260 < 3$, $3.757799 < 4$, $3.480492 < 4$, $4.884268 < 5$ |
| **2 (E3)** | $E^*(4)$ $k = 6$ Richert-Buchstab collision certificate | Zero-wrapping Dickman 6-fold conv + 2-line tail | $f_6(23) \ge 0.995668$, $\mathrm{LHS} \le 1.775494 < 1.871345 < \frac{320}{171}$, margin $\ge 0.095851$ |
| **3 (E4)** | $E(4)$ $r = 6$ (`OQ2`), $E(2)$ $r = 45$, $C_{\mathrm{lat}} < 27$, E4.3(3) mixing Markov | Decomposed Split-Bonf + TV $\tilde{\nu}_{256}$ + 20-shell $I_0$ + 2-state Markov | $0.367237 < 0.370205$; $0.491463 < 0.491887$; $C_{\mathrm{lat}} \le 26.4411 < 27$ ($I_0 \le 23.9190$, tail $\le 2.5222$); Markov $\mathbb{E}[R_3/8] \ge 0.372802$, $\mathbb{E}[\Psi_{2,\mathrm{adj}}] \ge 0.402440 > 0.370232 \ge t_3$ |
| **4 (E5)** | $E_+(2^k)$ $k_0 = 17$, $C^*(E_+(8))$, Base-128 Barrier ($L=7$), $E_+(4)$ deficits | $t = 1$ Unit-Slack + 3-term Bonf ($n_{\mathrm{grid}} = 690$) + 64-shell $\sigma_2$ + 92-interval adaptive bisection | $k_{\mathrm{req}} \le 16.82466 < 17$ (no-split $16.99075$), $\mathrm{gap}_{17} \ge 0.000038$; $C^* \ge 1.44756$ ($1.46042$ split); Base-128 $\lambda = 4/3$: $0.331846 < 0.332159$; $E_+(4)$ $\ge 0.120348, 0.158570, 0.249123, 0.356930$ |
| **5 (E6)** | $F_{2^k,+}(\tau_r)$ ($r = 4, 8, 16$), $F_{3^k}(\tau_2 * \chi_D)$ ($D \in \{-3,-4,5,8,13\}$) | Exact $(m+2)$-state DP + $P \le 13$ joint DP + base-3 Euler | $F_{8,+}(\tau_4) \le 0.463097 < 0.463444$; $F_{16,+}(\tau_4) \le 0.347323 < \frac{3}{8}$ (NEW base-8 SN & non-3-normal; asym. $D^- \ge 0.02767 < 0.048572$ of `GF-44`); $F_{32,+}(\tau_8) \le 0.423404 < \frac{7}{16}$ ($D^- \ge 0.06097$); $F_{64,+}(\tau_{16}) \le 0.478088 < 0.488769$ ($D^- \ge 0.01800$); $F_{128,+}(\tau_{16}) \le 0.409790 < \frac{7}{16}$ ($D^- \ge 0.08630$); all five $\tau_2 * \chi_D$: $C_{s_3} \le 1.72333 < 2$, $\frac{C_{u_3}+C_{s_3}}{2} \le 1.93645 < 2$ |

### 7.2 Open Questions Advancing Directly From Phase 27 Track E

1. **OQ1 (Closing the gap to positive lower word density at fixed small $k$):** Can a multi-source or void-probability lower bound prove $\liminf_N \#_{\mathtt{010}}(N; E(8), 2)/N > 0$ or $\liminf_N \#_{\mathtt{11}}(N; E(8), 2)/N > 0$ below the Theorem E2.2 threshold $k_0(\mathtt{010}) = 98$?
2. **OQ2 (Weighted subsequence `LLB` for $E^*(4)$ via averaged Chowla / multiplicative correlations):** Can Matomäki–Radziwiłł–Tao / Tao–Teräväinen almost-all-scales two-point correlations control $\frac{1}{2\pi} \int_{-\pi}^{\pi} \Phi_{L_j}(\vartheta)\, d\vartheta > 0$ in Theorem E3.2(1), completing the unconditional proof of simple nonnormality of $E^*(4)$? Also, can a multi-step Buchstab lower bound or $2$-variable Selberg weight push Theorem E3.1 from $k = 6$ ($\gg N / (\log N)^6$) down to $k = 5$?
3. **OQ3 (Pinning down $r_{\min}^{\mathrm{marked}}(E(4); W = 3) \in \{4, 5, 6\}$):** Does an LP-optimized degree-$4$ or degree-$5$ bivariate polynomial on $(a_1, a_2)$ and $(a_2, a_3)$ beat $t_3 = 0.370205$, or is $r = 4$ obstructed by an exact 7-variable order-$4$ countermodel?
4. **OQ4 (Closing $k \in \{3, \ldots, 16\}$ for $D^+(E_+(2^k); 2) < 1$):** Now that $k_0 = 17$ is proved unconditionally and $E_+(8)$ requires only $C < 1.46042$, can bilinear/Kloosterman dispersion or a higher-order carry conservation law push $k_0$ below $10$ — or beat the sieve parity barrier $C = 2$ on short-range ($j \in \{-1, 0, 1\}$) lattice collisions of $V_+$ to break $E_+(8)$ unconditionally?
5. **OQ5 (Inter-term cancellations for base-128 $E_+(8)$ and for $E_+(4)$):** Theorem E5.3 proves that no termwise subadditive $(c_+, c_-)$ signed-digit bound against the potential-shifted base-$128$ floor $m_{c_+, c_-}^{(128)}$ can reach base $128$ on $E_+(8)$ or nonnormality on $E_+(4)$. Can local multi-column cancellations (analogous to $E(4)$'s 2-column criterion) breach base $128$ for $E_+(8)$?
6. **OQ6 (Lean 4 formalization candidates):** Theorems E2.1 (super-exponential `GF-52` upgrade), E5.1 (Adaptive-Run + Unit-Slack conservation), E6.1(1)–(3) (Asymmetric $(1, m)$ Transfer Theorem & $F_{16,+}(\tau_4)$ base-$8$ nonnormality), and E6.2(2) (base-$3$ simple nonnormality of $F_{3^k}(\tau_2 * \chi_D)$ at $k \ge 2$) all have **zero external inputs** and are clean next targets for Lean 4 formalization alongside Track E1.

### 7.3 Proposed Registry Candidates (Not Yet Registered; No Registry or Benchmark Files Modified)

For future review and potential registration under `docs/registry/GF.toml` after independent verification (all informal structural remarks and proof sketches — Remarks E2.4a–b, Remark E3.2a, Proof sketch E4.3(2), and Remark E6.3a — are strictly excluded from `Paper proof` registry scope):
- **Candidate A (`E2.1`–`E2.3`, `Prop E2.4`):** Super-exponential $\exp(-\frac{1+\varepsilon}{k} (\log\log N)^2 \log\log\log N)$ disjunctivity upgrade of `GF-52`, unconditional positive lower word density at $k \ge k_0(w)$ (with explicit `010`/`0110` thresholds), small-$k$ `0^r 1`/`1 0^r` positive lower density starting at $E_{\mathrm{odd}}(8), E^*(8), E(16), E(32)$, and the triangular CRT left-isolation modulus lower bound $\log M_0 \ge \frac{1-o(1)}{k} R^2 \log R$.
- **Candidate B (`E3.1`, `E3.2(1)–(2)`, `E4.1`, `E4.2`, `E4.3(1)`, `E4.3(3)`):** Unconditional $\gg N/(\log N)^6$ collisions for $E^*(4)$ without Bombieri–Vinogradov/Maynard–Tao, weaker averaged single-subsequence sufficient `LLB` criterion & Fourier–Chowla identity, $E(4)$ `OQ2` narrowed to $r \le 6$, $E(2)$ Bonferroni order $r = 45$, $C_{\mathrm{lat}} = 27$, and exact shift-averaged marked second moments vs the certified 2-state mixing Markov barrier.
- **Candidate C (`E5.1`–`E5.3`):** Adaptive-Run + Unit-Slack Signed Carry Conservation, unconditional $k_0 = 17$ for $D^+(E_+(2^k); 2) < 1$ and $E_+(2^k) \notin K_2$, conditional $E_+(8)$ threshold $C < 1.44756$ ($1.46042$ split), and Asymmetric Base-128 Limitation Theorem ($L = 7$) across all $(c_+, c_-) \ne (0, 0)$.
- **Candidate D (`E6.1`–`E6.3`):** Asymmetric $(1, m)$ Transfer Theorem, five unconditional signed higher-divisor results on $F_{2^k,+}(\tau_r) = \sum_{n \ge 1} \tau_{r-1}(n)/(2^{kn} + 1)$ (resolving four open `GF-44` cases and proving base-$8$ simple nonnormality / binary order-$3$ nonnormality of $F_{16,+}(\tau_4)$ alongside `GF-44`'s $D^- \ge 0.048572$), new base-$3$ family $F_{3^k}(\tau_2 * \chi_D)$ ($k \ge 2$), disjunctive nonnormality of $F_{2^k}(\tau_3 * \chi_D)$, and the disjoint exhaustive multiplicative ring-projected Lambert trichotomy.
