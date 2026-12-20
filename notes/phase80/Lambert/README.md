# Phase 80 · Package F · Effective Lambert observables, support obstructions and the sixth signed family

**Scope and headline.** Starting from the unshifted ordinary Lambert series $x_0 = \sum_{r \ge 1}(2^{1000r} - 1)^{-1}$ ($k = 1000$), its rational translate $x = x_0 + 3^{-100}$ and the five limiting first crossings of [CC-68](../../phase72/Crossing.md), we analyze whether replacing the Phase 79 joint residue total-variation hypothesis ([BA-314](../../../docs/atlas/barriers.toml)) by a smoothed binary-word observable, a bounded-Lipschitz / 1-Wasserstein ($W_1$) metric, or a coarser residue modulus $d_0 \mid 3^{99}$ yields a practically certifiable finite-sample test. It does not: **all five empirical `CC-68` crossing tests are unconditionally uncertifiable from any feasible prefix $N \ll 10^{47}$**, for four independent structural reasons proved below, while every proper coarsening $d_0 = 3^s$ ($0 \le s \le 98$) admits an explicit zero-observable-distance measure pair breaking the 80% crossing at $n = 162$ (and breaking all five crossings at $s \le 94$). We derive a complete seven-source error ledger (a)–(g) for two replacement observables, give a nontrivial feasible finite-sample inequality for short-word $W_1$-to-TV transfer ($n = 10$) and for unshifted finite `CC-71` transfer, delineate Ringer's Theorem 3.6 against classification and support statements, and complete a rigorous audit of the sixth signed family ([CC-69](../../phase74/Results.md#6-a-signed-lambert-sum-with-balanced-bits)) showing that `CC-71` covers its overlapping binary words directly while aligned base-$2^\ell$ simple nonnormality ($\ell \nmid k$) genuinely requires a strided `CC-71` extension.

**No benchmark status changes.** Nothing here alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-37`, `BC-38`, `BC-39`) or `EOP-06`. Verifying conditional implications or finite inequalities never promotes provisional Lambert benchmarks. Cross-model review is not independent human peer review.

---

## Summary of claims, quantifiers and evidence

| Claim | Statement (with quantifiers) | Evidence label | Witness / verification |
|---|---|---|---|
| **F0** | For $x = \sum_{r \ge 1}(2^{1000r}-1)^{-1} + 3^{-100}$, $\operatorname{ord}_{3^{100}}(2) = 2\cdot 3^{99}$, block modulus $d = 3^{99}$, `BA-314` TV $\le 1/1000$ forces $M \ge \lceil 0.999\cdot 3^{99}\rceil \ge 1.71620 \times 10^{47}$ ($N \ge 1.71620 \times 10^{50}$), and the binding `CC-68` crossing margin is $\Delta_* = 159613/10^8 = 0.00159613$ ($n = 162 < 80\%$). | Paper proof + Finite certificate | §1, [check_observables.py](check_observables.py) §0 |
| **F1-A** | For aligned-block smoothed / $\eta$-BL observable A at $d_0 = 3^{99}$, $D = 11000$, $\eta = 2^{-11000}$, $N \ge 4 \times 10^6$, summing all seven error sources (a)–(g) gives total error $\le 0.00146646 < \Delta_*$ (atomless) and $\le 0.00152064 < \Delta_*$ (without atomlessness), conditional on $\delta_{\mathrm{BL},\eta}(\hat{\eta}_M, U_{3^{99}}\otimes\mu) \le 1/1000$ (or standard $d_{\mathrm{BL}}^{\mathrm{fiber}} \le 4.677 \times 10^{-3315}$). | Conditional (Paper proof + Finite certificate) | §2.1, [check_observables.py](check_observables.py) §1 |
| **F1-B** | For every $n \ge 1$, $N \ge 1$ and $\eta \in (0, 2^{-(n+1)})$, the direct shifted-circle empirical law $\hat{\lambda}_N$ satisfies $\mathrm{TV}(\hat{p}_{n,N}, p_n) \le \eta^{-1} W_1(\hat{\lambda}_N, \lambda) + 2^{n+1}\eta + 2\cdot 3^{-100}$ (unconditionally on $x$, without atomlessness of $\mu$). Uniformly for $n \le 163$, $W_1 \le 1.900 \times 10^{-56}$ certifies all five crossings (error $\le 0.00133334 < \Delta_*$); at optimal $\eta$, $n = 162$ requires $W_1 < 5.448 \times 10^{-56}$. | Paper proof + Finite certificate (application to actual prefix: Conditional) | §2.2, [check_observables.py](check_observables.py) §1 |
| **F2-1** | **Universal empirical word-TV obstruction:** for *every* real $x$ and *every* $n, N \ge 1$, $\mathrm{TV}(\hat{p}_{n,N}, U_{2^n}) \ge 1 - N/2^n$. Certifying the predecessor half of the five `CC-68` crossings forces $N \ge 1.64418 \times 10^{47}$ ($n=157$), $2.74031 \times 10^{47}$ ($158$), $3.65375 \times 10^{47}$ ($159$), $4.38450 \times 10^{47}$ ($160$) and $1.16920 \times 10^{48}$ ($162$, over $6.8\times 3^{99}$). | Paper proof + Finite certificate | §3.1, [check_observables.py](check_observables.py) §2.1 |
| **F2-2** | **Limiting-law TV and $W_1$ quantization floors:** for $n \ge 159$, $\max_w p_n(w) \le 1/(2\cdot 3^{99})$, so $\mathrm{TV}(\hat{p}_{n,N}, p_n) \le \Delta_*$ forces $N \ge 3.43036 \times 10^{47}$. For *every* $N$-point measure $\hat{\lambda}_N$ with $1 \le N < 3^{100}/2$, $W_1(\hat{\lambda}_N, \lambda) \ge (1 - 2N/3^{100})^2/(8N)$, forcing $N > 2.57431 \times 10^{47}$ for $W_1 \le W_{1,\mathrm{opt}}(162)$. Moreover $W_1(\lambda, U_{\mathbb{T}}) \le 5/(12\cdot 3^{100}) \le 8.085 \times 10^{-49}$ (Lipschitz blindness of shifted law), whereas unshifted $W_1(\mu, U_{\mathbb{T}}) \ge 0.155090$. | Paper proof + Finite certificate | §3.2–3.3, [check_observables.py](check_observables.py) §2.2–2.4 |
| **F2-3** | **Explicit measure-separation witnesses:** (i) for *every* proper coarse modulus $d_0 = 3^s$ ($0 \le s \le 98$), an explicit joint law $\Pi_1^{(s)}$ on $(\mathbb{Z}/3^{99}\mathbb{Z}) \times \mathbb{T}$ agrees identically with $\Pi_0 = U_{3^{99}} \otimes \mu$ on $(\mathbb{Z}/3^s\mathbb{Z}) \times \mathbb{T}$ (distance $0$), yet forces $\mathrm{TV}(p_{162}(\Pi_1^{(98)}), U_{2^{162}}) \ge 0.808710 > 0.80$ (separation $\ge 0.010306 > 6.4\,\Delta_*$), and at $s \le 94$ breaks all five crossings at $n = 157$ ($\mathrm{TV} \ge 0.836662 > 0.80$ vs $\le 0.04740865$); (ii) the $c$-bit collapse pair $(\lambda_0, \lambda_1)$ satisfies $W_1 \le 1.198 \times 10^{-48}$ at $n=162, c=3$ yet jumps TV from $\le 0.79840387$ to $\ge 0.875$ (and $W_1 \le 5.474 \times 10^{-48}$ at $n=157, c=1$ jumps TV from $\le 0.04740865$ to $\ge 0.50$). | Paper proof + Finite certificate | §3.4–3.5, [check_observables.py](check_observables.py) §2.5–2.6 |
| **F2-4** | **Feasible named observable inequalities:** (i) at short length $n = 10$, $W_1(\hat{\lambda}_N, \lambda) \le 1.220 \times 10^{-8}$ certifies $|V_{10}(\hat{p}_{10,N}) - V_{10}(p_{10})| \le 0.010001$ (with $V_{10}(p_{10}) \le 7.480 \times 10^{-46}$ and quantization floor $N \ge 10{,}240{,}000$); (ii) for any $x \in \mathbb{R}$, $k \ge 1$, $k - 1 + n \le kL$ and $N \ge k$, finite `CC-71` TV transfer gives $\mathrm{TV}(\hat{p}_{n,N}, \mathrm{Push}_{k,L,n}(p)) \le \mathrm{TV}(\hat{q}_{L,\lfloor N/k\rfloor}, p) + (N \bmod k)/N$. | Paper proof + Finite certificate | §3.6 & §4.1, [check_observables.py](check_observables.py) §2.7, §3.1 |
| **F3** | Explicit computable onset $N_0 = \max(k M_0(\varepsilon_1), \lceil (k-1)/\varepsilon_2\rceil)$ transfers effective aligned rates to all prefixes $N \ge N_0$; Ringer (2026) v1 Theorem 3.6 supplies no onset, no uniformity and no progression limits, and is strictly distinct from Corollary 3.13 (classification) and Lemma 3.7 / Corollary 3.9 (support/atomlessness). All four Phase 79 negative controls are re-verified, with delayed $x_H = 2^{-H}/3$ simultaneously forcing bit error $1/2$, $W_1 \ge 1/4$ and $d_{\mathrm{BL}} \ge 3/16$ at $N = H$. | Paper proof + External input + Finite certificate | §4, [check_observables.py](check_observables.py) §3 |
| **F4** | For the sixth signed family $X_k = \sum_{d\text{ odd sqfree}}(2^{kd}+1)^{-1}$ (`CC-69`), $0 < X_k < 1/2$ for all $k \ge 1$ (no sign reflection), $g(n) = (-1)^{[2\mid n]}2^{\omega(q)}$ satisfies Ringer Definition 3.1 (zero-free, $\delta = 1$) outside `Five.Case`, and `CC-71` specializes directly to all overlapping binary words (minimal $L = 1$ for $n = 1$, $L = 2$ for $n = 2$). However, overlapping pair bias $(p, 1/2-p, 1/2-p, p)$ with $p > 1/4$ does **not** imply non-simple-normality in base $2^\ell$ ($\ell \ge 2$), refuted by $(00011110)^\infty$ (fair bits, $(3/8,1/8,1/8,3/8)$ overlapping pairs, uniform base-4 digits). A strided `CC-71` transfer on super-blocks of width $\mathrm{lcm}(k, \ell)$ closes this using only the single residue class $j \equiv 0 \pmod{\ell/\gcd(k, \ell)}$. | Paper proof + Finite certificate (arithmetic aligned/progression limit: External input / Conditional) | §5, [check_observables.py](check_observables.py) §4 |

**Prior art.** [Phase 71 §2–3](../../phase71/Words.md) (`CC-66`) derived the rational-shift integral representation $2^n p_n(i) = F_{\rho,u}(im/2^n)$ and mesh bound $1/(2m)$. [Phase 72](../../phase72/Crossing.md) (`CC-67`, `CC-68`) proved the one-jump mixture contraction and the five limiting crossing enclosures. [Phase 74 §6](../../phase74/Results.md#6-a-signed-lambert-sum-with-balanced-bits) (`CC-69`) introduced the sixth signed family and its pair-bias proof. [Phase 79 Package D](../../phase79/Lambert/README.md) (`CC-71`, [NormalityChecker/Phase79LambertTransfer.lean](../../../NormalityChecker/Phase79LambertTransfer.lean)) formalized the finite aligned-to-overlapping transfer, audited Ringer v1, and noted the `BA-314` $3^{99}$ residue support floor ([reviews/phase79/D-review.md](../../../reviews/phase79/D-review.md) §D-6). The new contributions here are the complete seven-source error ledgers for smoothed/BL and direct $W_1$ observables, the universal empirical word-TV and $W_1$-quantization obstructions, the sharp Lipschitz-blindness inequality, the exact measure-separation witnesses $\Pi_1^{(s)}$ (covering every proper divisor $3^s \mid 3^{99}$ up to $s = 98$) and $c$-bit collapse witnesses, the feasible $n = 10$ finite inequality, the $W_1/d_{\mathrm{BL}}$ delayed-convergence control, the $(00011110)^\infty$ counterexample to unstrided `CC-69` base-4 deduction, and the strided super-block `CC-71` formulation with concrete Wave 3 Lean signatures.

---

## 1. Baseline: `BA-314` support floor, `CC-68` margins, and model vs prefix separation

Fix $k = 1000$, $B = 2^{1000}$, $Q = 3^{100}$, $m = 3^{99}$, and
```math
x_0 = \sum_{r \ge 1}\frac{1}{2^{1000r} - 1},\qquad x = x_0 + \frac{1}{3^{100}}.
```
By lifting-the-exponent from $v_3(2^2 - 1) = 1$ (verified directly modulo $3^{100}$ in [check_observables.py](check_observables.py)), $\operatorname{ord}_{3^{100}}(2) = P = 2\cdot 3^{99}$ and $v_3(2^{1000}-1) = 1$. Hence the aligned block period is
```math
d = \frac{P}{\gcd(P, k)} = \frac{2\cdot 3^{99}}{\gcd(2\cdot 3^{99}, 1000)} = 3^{99} = 171792506910670443678820376588540424234035840667.
```
Since $2^{1000} \equiv 1 \pmod 3$, the aligned phases $2^{kj}\bmod 3^{100}$ cycle over all $3^{99}$ residues $\equiv 1 \pmod 3$, while $r \in \{0, \dots, 999\}$ splits evenly into $500$ even offsets ($2^r \equiv 1 \pmod 3$) and $500$ odd offsets ($2^r \equiv 2 \pmod 3$), generating the uniform law $\nu_Q$ on all $P = 2\cdot 3^{99}$ units modulo $3^{100}$.

**Independent recomputation of the `BA-314` floor.** Any empirical distribution $\hat{\eta}_M$ of $M$ points on $(\mathbb{Z}/d\mathbb{Z}) \times \{0,1\}^D$ projects onto a measure $\hat{\eta}_{M,1}$ supported on at most $M$ residues in $\mathbb{Z}/d\mathbb{Z}$. By TV data processing,
```math
\mathrm{TV}(\hat{\eta}_M, U_d \otimes \mu^{(D)}) \ge \mathrm{TV}(\hat{\eta}_{M,1}, U_d) \ge 1 - \frac{M}{d}.
```
Thus $\mathrm{TV} \le 1/1000$ forces
```math
M \ge \lceil 0.999\cdot 3^{99}\rceil = 171620714403759773235141556211951883809801804827 \ge 1.71620\times 10^{47},
```
and $N = 1000 M \ge 1.71620\times 10^{50}$.

**All five `CC-68` crossing margins.** Using the certified outward-rounded enclosures of [notes/phase72/Crossing.md](../../phase72/Crossing.md) (in units of $10^{-8}$):

| Threshold $\alpha$ | Crossing $n$ | Predecessor upper $V_{n-1}^{\mathrm{hi}}$ | Crossing lower $V_n^{\mathrm{lo}}$ | Predecessor gap $\alpha - V_{n-1}^{\mathrm{hi}}$ | Crossing gap $V_n^{\mathrm{lo}} - \alpha$ | Margin $\Delta(\alpha)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 10% | 158 | 0.04740865 | 0.16691751 | 0.05259135 | 0.06691751 | 0.05259135 |
| 25% | 159 | 0.16728649 | 0.44991976 | 0.08271351 | 0.19991976 | 0.08271351 |
| 50% | 160 | 0.45052095 | 0.64792517 | 0.04947905 | 0.14792517 | 0.04947905 |
| 70% | 161 | 0.64882934 | 0.74695927 | 0.05117066 | 0.04695927 | 0.04695927 |
| **80%** | **163** | **0.79840387** | **0.82042313** | **0.00159613** | **0.02042313** | **0.00159613** |

The binding margin is $\Delta_* = 159613/10^8 = 0.00159613$ (at $n = 162 < 80\%$). All four lower crossings enjoy margins $\ge 0.04695927$.

**Strict separation of model precision from finite-prefix guarantees.** The table above encloses $V_n = \mathrm{TV}(p_n, U_{2^n})$ for the *limiting* compound-Poisson-plus-phase law $\lambda = \mu * \nu_Q$ (where $\mu = \mathcal{L}(\{T\})$, $T = \sum_{i \ge 1} 2^{-i} S_i$, $S_i = \sum_{\ell=1}^{P_i} U_{i\ell}$, $P_i \sim \mathrm{Pois}(1/k)$, $\mathbb{E}[T] < 4/k$). Tightening the `CC-68` model enclosures further (e.g. raising guard $g > 5$ or prime cutoff $> 4000$) narrows $[V_n^{\mathrm{lo}}, V_n^{\mathrm{hi}}]$ for the *model*, but produces **zero** guarantee on any actual finite prefix $\hat{p}_{n,N}$ of $x$ — because qualitative convergence $p_{n,N} \to p_n$ supplies no onset (§4.3).

---

## 2. F1 · Alternative observables and complete seven-source error ledgers

Write $N = kM + R$ with $M = \lfloor N/k\rfloor \ge 1$, $0 \le R < k$, and let $\hat{p}_{n,N}$ denote the empirical distribution of the first $N$ overlapping $n$-bit words of $x = x_0 + 3^{-100}$. By the triangle inequality for TV,
```math
\big|\mathrm{TV}(\hat{p}_{n,N}, U_{2^n}) - V_n\big| \le \mathrm{TV}(\hat{p}_{n,N}, p_n) = \sup_{A \subseteq \{0,1\}^n} \big|\hat{p}_{n,N}(A) - p_n(A)\big|.
```
Any upper bound $\mathrm{TV}(\hat{p}_{n,N}, p_n) < \Delta_*$ across $n \in \{157, \dots, 163\}$ simultaneously certifies all five empirical crossings (since $\hat{p}_{n,N}$ projection makes empirical TV nondecreasing in $n$ for fixed $N$).

We replace the Phase 79 joint TV demand on $(\mathbb{Z}/3^{99}\mathbb{Z}) \times \{0,1\}^{10000}$ by **two** explicit observables and compare all three side by side.

### 2.1 Observable A · Aligned-block smoothed / $\eta$-bounded-Lipschitz observable

Fix modulus $d_0 \mid 3^{99}$, truncation depth $D = k L_{\mathrm{carry}}$ ($L_{\mathrm{carry}} = 11$, $D = 11000$), and smoothing scale $\eta = 2^{-D}$. For each aligned block $0 \le j < M$, let $y_j = \{2^{kj} x_0\} \in \mathbb{T}$, let $\tilde{y}_j = 2^{-D}\lfloor 2^D y_j\rfloor$ be its depth-$D$ truncation ($0 \le y_j - \tilde{y}_j < 2^{-D}$), and let $\hat{\eta}_M^{(D)}$ be the empirical distribution of $(j \bmod d_0, \tilde{y}_j)$ on $(\mathbb{Z}/d_0\mathbb{Z}) \times \mathbb{T}$. Define the **fiber $\eta$-Lipschitz distance**
```math
\delta_{\mathrm{BL},\eta}(\nu_1, \nu_2) := \sup_{\substack{F : (\mathbb{Z}/d_0\mathbb{Z}) \times \mathbb{T} \to [0,1] \\ \operatorname{Lip}_{\mathbb{T}}(F(a,\cdot)) \le \eta^{-1}\ \forall a}} \left|\int F\,d\nu_1 - \int F\,d\nu_2\right|.
```
Clearly $\delta_{\mathrm{BL},\eta} \le \mathrm{TV}_{\mathrm{joint}}$, and in terms of the standard bounded-Lipschitz metric $d_{\mathrm{BL}}^{\mathrm{fiber}}$ ($\|F\|_\infty + \operatorname{Lip}_{\mathbb{T}}(F(a,\cdot)) \le 1$), $\delta_{\mathrm{BL},\eta} \le (1 + \eta^{-1})\,d_{\mathrm{BL}}^{\mathrm{fiber}}$.

For $d_0 = d = 3^{99}$, fixed $n \le 163$, and any word set $A \subseteq \{0,1\}^n$, set $S_{A,j,r} = \{y \in \mathbb{T} : \mathrm{wordAt}(2,n, y + c_j, r) \in A\}$ where $c_j = (2^{kj}\bmod 3^{100})/3^{100}$. Its boundary lies in the shifted dyadic grid $G_{r+n}(c_j) = \{2^{-(r+n)}\ell - c_j \bmod 1\}$. To absorb the carry shift $|y_j - \tilde{y}_j| < 2^{-D}$, define carry-safe $\eta$-Lipschitz envelopes $\psi_{A,j,r,\eta}^{\pm}$ on $\mathbb{T}$ by thickening/shrinking $S_{A,j,r}$ by $2^{-D}$ and ramping linearly over distance $\eta = 2^{-D}$, and average over all $k = 1000$ offsets:
```math
\Psi_{A,\eta}^{\pm}(j \bmod d,\, z) := \frac{1}{k}\sum_{r=0}^{k-1} \psi_{A,j,r,\eta}^{\pm}(z).
```
Then $\Psi_{A,\eta}^-(j \bmod d, \tilde{y}_j) \le \frac{1}{k}\sum_{r=0}^{k-1} \mathbf{1}_{S_{A,j,r}}(y_j) \le \Psi_{A,\eta}^+(j \bmod d, \tilde{y}_j)$ pointwise, $\operatorname{Lip}_{\mathbb{T}}(\Psi_{A,\eta}^{\pm}(a,\cdot)) \le \eta^{-1}$, and on the model side $(j, y) \sim U_d \otimes \mu$:
- Every discrepancy between $\psi_{A,j,r,\eta}^{\pm}(\tilde{y})$ and $\mathbf{1}_{S_{A,j,r}}(y)$ occurs only when $d_{\mathbb{T}}(y, G_{r+n}(c_j)) \le \eta + 2^{-D} = 2\cdot 2^{-D}$, equivalently $d_{\mathbb{T}}(2^{r+n}(y + c_j), 0) \le 2\cdot 2^{r+n-D}$.
- By doubling invariance of $\mu$ and the exact parity-conditioning cell bound $\mu(I) \le (1 - q)^m$ on every depth-$m$ dyadic cell, with $q = (1 - e^{-1/500})/2 > 1/1002$ ($1 - q \le 1001/1002$, certified in `check_observables.py`) and residual depth $m = D - r - n \ge 11000 - 999 - 163 = 9838$, each depth-$m$ cell has mass at most $(1001/1002)^{9838} \le 0.00005418$.

**Complete seven-source error ledger for Observable A** ($d_0 = 3^{99}$, $D = 11000$, $\eta = 2^{-11000}$, $\varepsilon_{\mathrm{obs}} = 1/1000$, $N \ge 4\times 10^6$):

| Source | Exact formula / mechanism | Certified upper bound |
|---|---|---:|
| Input tolerance $\varepsilon_{\mathrm{obs}}$ | $\delta_{\mathrm{BL},\eta}(\hat{\eta}_M^{(D)}, U_d \otimes \mu) \le 1/1000$ | `0.00100000` |
| **(a) Undoing smoothing** | Open $\eta$-collar ($2$ depth-$m$ cells) $\le 2(1001/1002)^{9838}$ | `0.00010836` |
| **(b) Modulus aliasing** | Full modulus $d_0 = 3^{99}$ retained (for $d_0 = 3^s$, $s \le 98$, see §3.4: $\ge 0.010306$) | `0.00000000` |
| **(c) Endpoint mass** | $0$ by atomlessness of $\mu$; conservatively $\le (1001/1002)^{9838}$ without atomlessness | `0.00000000` (or `0.00005418`) |
| **(d) Phase offsets** | All $k = 1000$ offsets included ($0$); omitting odd offsets shifts $G(u_{162})$ by $\ge 0.02938630$ | `0.00000000` |
| **(e) Read-ahead / carry** | $L = 2$ covers bit read-ahead exactly ($k - 1 + 163 = 1162 \le 2000$); depth-$D$ carry collar ($2$ depth-$m$ cells) $\le 2(1001/1002)^{9838}$ | `0.00010836` |
| **(f) Incomplete last block** | $\mathrm{TV}(\hat{p}_{n,N}, \hat{p}_{n,kM}) \le R/N \le 999 / 4{,}000{,}000$ | `0.00024975` |
| **(g) Model truncation** | `CC-68` enclosure width at $n = 162$ is $0.00197687$ (guard tail $4/(k 2^5) = 0.00012500$, mesh $1/(2\cdot 3^{99}) \le 2.911\times 10^{-48}$, mark deficit $1-b$, Taylor deg 14/15); **already pre-charged** inside $V_{162}^{\mathrm{hi}} = 0.79840387$ leaving $\Delta_* = 0.00159613$ | pre-charged in $\Delta_*$ |
| **TOTAL (atomless)** | $\varepsilon_{\mathrm{obs}} + 4(1001/1002)^{9838} + 999/4{,}000{,}000$ | **`0.00146646` $< 0.00159613$** |
| **TOTAL (conservative)** | $\varepsilon_{\mathrm{obs}} + 5(1001/1002)^{9838} + 999/4{,}000{,}000$ | **`0.00152064` $< 0.00159613$** |

Notice that to achieve $\delta_{\mathrm{BL},\eta} \le 1/1000$ via standard $d_{\mathrm{BL}}^{\mathrm{fiber}}$ requires $d_{\mathrm{BL}}^{\mathrm{fiber}} \le 10^{-3}/(1 + 2^{11000}) \le 4.677 \times 10^{-3315}$, and keeping $d_0 = 3^{99}$ still inherits the `BA-314` residue floor $M \ge 1.71620\times 10^{47}$.

### 2.2 Observable B · Direct shifted-circle $W_1$ / bounded-Lipschitz distance

To eliminate the aligned block decomposition, the modulus $3^{99}$, the offset average, carry truncation, and the incomplete-block remainder altogether, work directly with the empirical circle measure $\hat{\lambda}_N = \frac{1}{N}\sum_{i=0}^{N-1} \delta_{\{2^i x\}}$ on $(\mathbb{T}, d_{\mathbb{T}})$ against $\lambda = \mu * \nu_Q$.

**Proposition 2.1 (Unconditional $W_1$-to-TV transfer for $\lambda = \mu * \nu_Q$; Paper proof).** *For every real $x$, every $n, N \ge 1$, and every smoothing radius $\eta \in (0, 2^{-(n+1)})$,*
```math
\mathrm{TV}(\hat{p}_{n,N}, p_n) \le \frac{1}{\eta} W_1(\hat{\lambda}_N, \lambda) + 2^{n+1}\eta + \frac{2}{3^{100}}.
```
*In particular, whenever $W_1(\hat{\lambda}_N, \lambda) < 2^{-(n+1)}$, choosing $\eta = \sqrt{W_1(\hat{\lambda}_N, \lambda)/2^{n+1}}$ gives*
```math
\mathrm{TV}(\hat{p}_{n,N}, p_n) \le 2^{(n+3)/2}\sqrt{W_1(\hat{\lambda}_N, \lambda)} + \frac{2}{3^{100}}.
```
*(Replacing $W_1$ by $d_{\mathrm{BL}}$ replaces $\eta^{-1}$ by $1 + \eta^{-1}$.)*

*Proof.* Fix any $A \subseteq \{0,1\}^n$ and let $S_A = \bigcup_{v \in A}[v 2^{-n}, (v+1)2^{-n}) \subset \mathbb{T}$. Define the $\eta^{-1}$-Lipschitz envelopes $\phi_+(y) = \max(0, 1 - d_{\mathbb{T}}(y, S_A)/\eta)$ and $\phi_-(y) = \min(1, d_{\mathbb{T}}(y, S_A^c)/\eta)$. Then $0 \le \phi_- \le \mathbf{1}_{S_A} \le \phi_+ \le 1$, and both $\phi_+ - \mathbf{1}_{S_A}$ and $\mathbf{1}_{S_A} - \phi_-$ vanish outside $B_\eta := \{y \in \mathbb{T} : d_{\mathbb{T}}(2^n y, 0) \le 2^n \eta\}$. Thus
```math
|\hat{\lambda}_N(S_A) - \lambda(S_A)| \le \frac{1}{\eta} W_1(\hat{\lambda}_N, \lambda) + \lambda(B_\eta).
```
For the arc $J = [-2^n\eta, 2^n\eta] \bmod 1$ of length $L = 2^{n+1}\eta < 1$, any translate $J - 2^n z$ contains at most $K \le \lfloor QL\rfloor + 1$ multiples of $1/Q$. Among any $K$ consecutive integers, at most $\frac{2}{3}K + \frac{2}{3}$ are coprime to $3$ (verified by checking $K \bmod 3 \in \{0,1,2\}$). Since $P = \frac{2}{3}Q$, dividing by $P$ gives $\nu_Q(J - 2^n z) \le L + 2/Q$. Because $\gcd(2^n, Q) = 1$, multiplication by $2^n$ preserves $\nu_Q$, so integrating over $z \sim \mu$ yields $\lambda(B_\eta) \le 2^{n+1}\eta + 2/3^{100}$ (requiring no atomlessness of $\mu$). Taking $\sup_A$ completes the proof. ∎

**Complete seven-source error ledger for Observable B** (uniformly for all $n \le 163$, with $\eta = \frac{1}{1500 \cdot 2^{164}}$):
- **(a) Undoing smoothing:** $\eta^{-1} W_1 + 2^{164}\eta \le \frac{1}{1500} + \frac{1}{1500} = 0.00133334$ whenever $W_1(\hat{\lambda}_N, \lambda) \le \frac{1}{2.25\times 10^6 \cdot 2^{164}} \approx 1.900\times 10^{-56}$.
- **(b) Modulus aliasing:** $0$ (no residue coordinate).
- **(c) Endpoint / mesh mass:** $\le 2/3^{100} \le 3.881\times 10^{-48}$ (independent of atomlessness of $\mu$).
- **(d) Phase offsets:** $0$ (averages directly over all consecutive starts $0 \le i < N$).
- **(e) Read-ahead / carry:** $0$ (operates on shifted points $\{2^i x\}$ directly).
- **(f) Incomplete last block:** $0$ (no block grouping).
- **(g) Model truncation:** pre-charged in $\Delta_* = 0.00159613$.
- **TOTAL B ($n \le 163$):** $\le 0.00133334 < 0.00159613$. At the binding length $n = 162$ with optimal $\eta$, the exact threshold is $W_{1,\mathrm{opt}}(162) = (\Delta_* - 2\cdot 3^{-100})^2 / 2^{165} \in [5.447\times 10^{-56}, 5.448\times 10^{-56}]$.

### 2.3 Quantitative comparison of all three observables for `CC-68`

| Observable | Required input accuracy | Total ledger error ($< \Delta_*$) | Sample-size floor ($N$) | Eliminates `BA-314`? |
|---|---|---|---|---|
| Phase 79 joint TV ($D=10000$, $d=3^{99}$) | $\mathrm{TV}_{\mathrm{joint}} \le 10^{-3}$ | $\le 0.00139680$ | $N \ge 1.71620 \times 10^{50}$ | Baseline |
| Observable A (aligned $\eta$-BL, $D=11000$, $d=3^{99}$) | $\delta_{\mathrm{BL},\eta} \le 10^{-3}$ ($d_{\mathrm{BL}}^{\mathrm{fiber}} \le 4.677\times 10^{-3315}$) | $\le 0.00146646$ (cons. $0.00152064$) | $N \ge 1.71620 \times 10^{50}$ | **No** (needs $d_0 = 3^{99}$) |
| Observable B (direct shifted-circle $W_1$) | $W_1 \le 1.900\times 10^{-56}$ (opt. $5.447\times 10^{-56}$) | $\le 0.00133334$ | $N > 2.57431 \times 10^{47}$ | **No** ($W_1$ quantization floor) |
| Direct empirical word TV $\hat{p}_{n,N}$ (any method) | $\mathrm{TV}(\hat{p}_{162,N}, U_{2^{162}}) < 0.80$ | — | $N \ge 1.16920 \times 10^{48}$ | **No** (target itself!) |

---

## 3. F2 · Support lower bounds, measure-separation witnesses, and a feasible finite inequality

### 3.1 Universal empirical word-TV obstruction (all five `CC-68` crossings are infeasible)

**Theorem 3.1 (Universal word-TV support floor; Paper proof).** *For every real number $x$, every word length $n \ge 1$, and every sample size $N \ge 1$, the empirical overlapping $n$-word law $\hat{p}_{n,N}$ is supported on at most $N$ words in $\{0,1\}^n$, hence*
```math
\mathrm{TV}(\hat{p}_{n,N}, U_{2^n}) \ge \hat{p}_{n,N}\big(\operatorname{supp}(\hat{p}_{n,N})\big) - U_{2^n}\big(\operatorname{supp}(\hat{p}_{n,N})\big) \ge 1 - \frac{N}{2^n}.
```
*Consequently, certifying $\mathrm{TV}(\hat{p}_{n,N}, U_{2^n}) < \alpha$ is mathematically impossible for any real $x$ unless $N > (1 - \alpha)\,2^n$.*

Evaluating Theorem 3.1 on the five predecessor lengths of `CC-68` (certified in [check_observables.py](check_observables.py) §2.1):

| Crossing test | Predecessor $(n, \alpha)$ | Universal minimum sample $N$ | Ratio $N / 3^{99}$ |
|---|---|---:|---:|
| 10% at $n = 158$ | $n = 157$, $\alpha = 0.10$ | $\ge 1.64418 \times 10^{47}$ | $\ge 0.9570$ |
| 25% at $n = 159$ | $n = 158$, $\alpha = 0.25$ | $\ge 2.74031 \times 10^{47}$ | $\ge 1.5951$ |
| 50% at $n = 160$ | $n = 159$, $\alpha = 0.50$ | $\ge 3.65375 \times 10^{47}$ | $\ge 2.1268$ |
| 70% at $n = 161$ | $n = 160$, $\alpha = 0.70$ | $\ge 4.38450 \times 10^{47}$ | $\ge 2.5522$ |
| **80% at $n = 163$** | **$n = 162$, $\alpha = 0.80$** | **$\ge 1.16920 \times 10^{48}$** | **$\ge 6.8058$** |

**Decisive conclusion:** A direct empirical law on $n$-bit words does **not** escape the `BA-314` $3^{99}$ sample barrier — it **recreates and exceeds it** ($1.169 \times 10^{48} > 6.8 \cdot 3^{99}$ at $n = 162$) purely because `CC-68`'s transition occurs at $n \approx \log_2(3^{100}) \approx 158.5$.

### 3.2 Limiting-law TV floor and $W_1$ quantization floor

1. **Limiting-law TV floor ($n \ge 159$).** By `CC-66` ([notes/phase71/Words.md](../../phase71/Words.md) §3), $p_n(w) = \rho([wm/2^n, wm/2^n + u))/m$ where $u = m/2^n = 3^{99}/2^n$ and $\rho = \nu * \mathcal{L}(mT \bmod 1)$ with $\nu = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$. For every $n \ge 159$, $u < 1/3$, so every half-open arc of length $u$ covers at most one atom of $\nu$, giving $\rho([y, y+u)) \le 1/2$ and hence $\max_w p_n(w) \le \frac{1}{2m} = \frac{1}{2\cdot 3^{99}}$. Thus for every $n \ge 159$,
```math
\mathrm{TV}(\hat{p}_{n,N}, p_n) \ge 1 - \frac{N}{2\cdot 3^{99}},
```
forcing $N \ge \lceil(1 - \Delta_*)\cdot 2\cdot 3^{99}\rceil \ge 3.43036 \times 10^{47}$ to bound $\mathrm{TV}(\hat{p}_{162,N}, p_{162}) \le \Delta_*$.

2. **$W_1$ quantization floor (6-line elementary proof).** Let $\hat{\lambda}_N$ be any probability measure on $\mathbb{T}$ supported on a set $S$ of at most $N$ points, and let $1 \le N < Q/2$ ($Q = 3^{100}$). For any $\varepsilon \in (0, 1/2)$, $f(v) = \min(\varepsilon, d_{\mathbb{T}}(v, S))$ is $1$-Lipschitz and vanishes on $S$, so
```math
W_1(\hat{\lambda}_N, \lambda) \ge \int_{\mathbb{T}} f\,d\lambda \ge \varepsilon\left(1 - \sum_{z \in S}\lambda(B_{\mathbb{T}}(z, \varepsilon))\right) \ge \varepsilon\left(1 - 2N\varepsilon - \frac{2N}{Q}\right),
```
using the arc bound $\lambda(B_{\mathbb{T}}(z,\varepsilon)) \le 2\varepsilon + 2/Q$ from Proposition 2.1. Setting $\varepsilon = (1 - 2N/Q)/(4N) \in (0, 1/4)$ gives
```math
W_1(\hat{\lambda}_N, \lambda) \ge \frac{(1 - 2N/3^{100})^2}{8N}\qquad (1 \le N < 3^{100}/2).
```
Since the right-hand side is strictly decreasing on $[1, Q/2)$ and exceeds $4.855\times 10^{-55} > 5.448\times 10^{-56} \ge W_{1,\mathrm{opt}}(162)$ at $N = \lfloor 0.4995\cdot 3^{100}\rfloor \ge 2.57431\times 10^{47}$ (`check_observables.py` §2.3), Observable B also forces $N > 2.57431\times 10^{47}$.

### 3.3 Lipschitz blindness of the shifted law vs the unshifted background

Why does $W_1$ fail so dramatically on $x = x_0 + 3^{-100}$? Pair the $P = 2\cdot 3^{99}$ unit points $(3t+1)/Q, (3t+2)/Q$ with the uniform partition of each block $[3t/Q, (3t+3)/Q)$ into two halves of length $3/(2Q)$. The average transport distance on $[0, 3/(2Q))$ to $1/Q$ is $\frac{2Q}{3}(\frac{1}{2Q^2} + \frac{1}{8Q^2}) = \frac{5}{12Q}$, so by convolution contraction of $W_1$,
```math
W_1(\lambda, U_{\mathbb{T}}) \le W_1(\nu_Q, U_{\mathbb{T}}) \le \frac{5}{12\cdot 3^{100}} \le 8.085\times 10^{-49}.
```
Consequently, for **every** $L$-Lipschitz observable $f : \mathbb{T} \to \mathbb{R}$,
```math
\left|\int_{\mathbb{T}} f\,d\lambda - \int_{\mathbb{T}} f\,dU_{\mathbb{T}}\right| \le \frac{5 L}{12\cdot 3^{100}}.
```
By sharp contrast, for the **unshifted** ordinary series $x_0$ ($k = 1000$), using $1 - \cos(2\pi T) \le 2\pi T$, $\mathbb{E}[T] < 4/1000$, and $\pi < 22/7$, the $2\pi$-Lipschitz observable $\cos(2\pi y)$ satisfies $\int \cos(2\pi y)\,d\mu \ge 1 - 8\pi/1000 > 0.974$, hence
```math
W_1(\mu, U_{\mathbb{T}}) \ge \frac{1 - 8\pi/1000}{2\pi} \ge 0.155090.
```
The shift $3^{-100}$ makes the circle law $W_1$-indistinguishable from uniform to $10^{-48}$, hiding all non-uniformity exclusively at scales $\le 3^{-100}$.

### 3.4 Explicit measure-separation witness 1: every proper coarse modulus $d_0 = 3^s$ ($0 \le s \le 98$) fails

**Theorem 3.2 (Coarse-modulus aliasing obstruction; Paper proof + Finite certificate).** *Fix any $s \in \{0, 1, \dots, 98\}$ and set $d_0 = 3^s$. There exists an explicit joint probability measure $\Pi_1^{(s)}$ on $(\mathbb{Z}/3^{99}\mathbb{Z}) \times \mathbb{T}$ whose pushforward under $(j, y) \mapsto (j \bmod 3^s, y)$ is **identically equal** to that of $\Pi_0 = U_{3^{99}} \otimes \mu$ (zero distance in TV, $W_1$, $d_{\mathrm{BL}}$ and every coarse statistic on $(\mathbb{Z}/3^s\mathbb{Z}) \times \mathbb{T}$), yet whose induced overlapping $n$-word law satisfies (for any integer guard $g \ge 0$)*
```math
\mathrm{TV}\big(p_n(\Pi_1^{(s)}),\, U_{2^n}\big) \ge e^{-(n+g)/1000}\left(1 - \frac{4}{1000\cdot 2^g}\right) - \frac{4\cdot 3^s + 1996}{2^n}.
```

*Proof.* Since $\gcd(500, 3^{99}) = 1$, let $u = 500^{-1} \bmod 3^{99}$. For each $j_0 \in \{0, \dots, 3^s - 1\}$, put $m(j_0) = (500 j_0) \bmod 3^s \in [0, 3^s)$ and $j^*(j_0) = (u\cdot m(j_0)) \bmod 3^{99}$. Then $j^*(j_0) \equiv j_0 \pmod{3^s}$ and $500 j^*(j_0) \bmod 3^{99} = m(j_0)$, so for every $r \in \{0, \dots, 999\}$,
```math
k j^*(j_0) + r = 2\cdot 500 j^*(j_0) + r \equiv 2 m(j_0) + r \pmod{2\cdot 3^{99}}.
```
Define $\Pi_1^{(s)}$ by sampling $(j_0, y) \sim U_{3^s} \otimes \mu$ and setting $j = j^*(j_0)$. Its coarse marginal $(j \bmod 3^s, y) = (j_0, y)$ has law $U_{3^s} \otimes \mu$, identical to $\Pi_0$. However, the total phase exponent $2m(j_0) + r$ takes values only in $\{0, 1, \dots, 2\cdot 3^s + 997\}$, so the phase $Z = \{2^{kj+r}/3^{100}\}$ is supported on a deterministic set $S_s$ of size at most $2\cdot 3^s + 998$. For each $(j_0, r)$, by doubling invariance $\{2^r y\} \stackrel{d}{=} \{T\}$. On the event $E_{n,g}$ that $T$ has zero arrivals in its first $n + g$ columns and rescaled tail $T' < 2^g$ (which has probability $\ge e^{-(n+g)/1000}(1 - 4/(1000\cdot 2^g))$ since $T \ge 0$ and $\mathbb{E}[T'] < 4/1000$), we have $0 \le \{2^r y\} < 2^{-n}$, so $\{2^r y + Z\}$ lands in the set $A_s$ of at most $2|S_s| \le 4\cdot 3^s + 1996$ words consisting of $\lfloor 2^n z\rfloor$ and $(\lfloor 2^n z\rfloor + 1) \bmod 2^n$ for $z \in S_s$. Thus $\mathrm{TV}(p_n(\Pi_1^{(s)}), U_{2^n}) \ge p_n(\Pi_1^{(s)})(A_s) - |A_s|/2^n$, giving the claimed bound. ∎

Evaluating Theorem 3.2 with $g = 1$ (exact rational bounds in [check_observables.py](check_observables.py) §2.5):

| Coarse modulus $d_0 = 3^s$ | Tested length $n$ | True $\mathrm{TV}(p_n(\Pi_0), U_{2^n})$ | Witness $\mathrm{TV}(p_n(\Pi_1^{(s)}), U_{2^n})$ | Certified separation | Crossings destroyed |
|---|---:|---:|---:|---:|---|
| **$s = 98$ ($3^{98}$, dropping one factor of $3$)** | **162** | $\le 0.79840387 < 80\%$ | **$\ge 0.808710 > 80\%$** | **$\ge 0.010306$ ($> 6.4\,\Delta_*$)** | **80% crossing** |
| $s = 97$ ($3^{97}$) | 160 | $\le 0.64882934 < 70\%$ | $\ge 0.797347 > 70\%$ | $\ge 0.148517$ | 70%, 80% |
| $s = 96$ ($3^{96}$) | 159 | $\le 0.45052095 < 50\%$ | $\ge 0.815611 > 50\%$ | $\ge 0.365090$ | 50%, 70%, 80% |
| $s = 95$ ($3^{95}$) | 158 | $\le 0.16728649 < 25\%$ | $\ge 0.828071 > 25\%$ | $\ge 0.660785$ | 25%, 50%, 70%, 80% |
| **$s \le 94$ ($\le 3^{94}$)** | **157** | $\le 0.04740865 < 10\%$ | **$\ge 0.836662 > 80\%$** | **$\ge 0.789254$** | **All five (10%–80%)** |

Thus **no proper coarsening of $3^{99}$** can certify the `CC-68` crossings.

### 3.5 Explicit measure-separation witness 2: $W_1 / d_{\mathrm{BL}}$ $c$-bit collapse pair

Fix $n \ge 1$ and $1 \le c \le n$. Let $\lambda_0 = \lambda = \mu * \nu_Q$, and let $\lambda_1 = (T_{n,c})_* \lambda_0$ where $T_{n,c}(y) = y - (\lfloor 2^n y\rfloor \bmod 2^c)\cdot 2^{-n}$ collapses every block of $2^c$ consecutive $n$-bit cells onto its first cell. Then:
- $d_{\mathbb{T}}(y, T_{n,c}(y)) \le (2^c - 1)\cdot 2^{-n}$ pointwise, so $W_1(\lambda_0, \lambda_1) \le (2^c - 1) 2^{-n}$ and $d_{\mathrm{BL}}(\lambda_0, \lambda_1) \le (2^c - 1) 2^{-n}$;
- $\lambda_1$ assigns zero mass to $1 - 2^{-c}$ of all $2^n$ words, so $\mathrm{TV}(p_n(\lambda_1), U_{2^n}) \ge 1 - 2^{-c}$.

Specifically (`check_observables.py` §2.6):
- At $n = 162, c = 3$: $W_1(\lambda_0, \lambda_1) \le 7\cdot 2^{-162} \le 1.198 \times 10^{-48}$, yet $\mathrm{TV}$ jumps from $\le 0.79840387 < 0.80$ to $\ge 0.875 > 0.80$.
- At $n = 157, c = 1$: $W_1(\lambda_0, \lambda_1) \le 2^{-157} \le 5.474 \times 10^{-48}$, yet $\mathrm{TV}$ jumps from $\le 0.04740865 < 0.10$ to $\ge 0.50 > 0.10$.

This confirms that the $2^{-n}$ exponential sensitivity of Proposition 2.1 is sharp up to polynomial factors.

### 3.6 A genuinely feasible named statistic and nontrivial finite inequality

Because all five `CC-68` crossings ($n \in [157, 163]$) are unconditionally infeasible for any $N \ll 10^{47}$, we select **two explicit named observables** that admit sharp, nontrivial, finite-sample inequalities at feasible scales:

1. **Short-word shifted TV observable $V_{10}(\hat{p}_{10,N})$ via $W_1(\hat{\lambda}_N, \lambda)$ ($n = 10$, $1024$ words).**
   By `CC-66` Theorem A.1 ([notes/phase71/Words.md](../../phase71/Words.md)), $V_{10}(p_{10}) \le \frac{3\cdot 2^{10}}{8\cdot 3^{100}} + \frac{1}{2\cdot 3^{99}} \le 7.480\times 10^{-46}$. Applying Proposition 2.1 at $n = 10$ with $\eta = \frac{1}{200\cdot 2^{11}}$ yields the certified finite-sample inequality:
   ```math
   W_1(\hat{\lambda}_N, \lambda) \le 1.220\times 10^{-8} \implies \big|V_{10}(\hat{p}_{10,N}) - V_{10}(p_{10})\big| \le 0.010001
   ```
   (and hence $V_{10}(\hat{p}_{10,N}) \le 0.010001$). Its exact quantization floor from §3.2 is $N \ge 10{,}240{,}000$ (verified at $N = 10{,}239{,}999$ in `check_observables.py` §2.7) — 40 orders of magnitude below `BA-314` and completely feasible. (Whether an effective arithmetic proof establishes $W_1(\hat{\lambda}_N, \lambda) \le 1.220\times 10^{-8}$ for $x = x_0 + 3^{-100}$ at some computable $N_0$ remains **Open**.)

2. **Exact finite-sample unshifted `CC-71` TV contraction (valid for every real $x$, $k \ge 1$, $k - 1 + n \le kL$, $N \ge k$).**
   Write $\hat{q}_{L,M}$ for the empirical aligned base-$2^k$ length-$L$ word law on starts $0 \dots M-1$, and for any probability table $p$ on $\mathrm{Fin}((2^k)^L)$ write $\mathrm{Push}_{k,L,n}(p)(v) = \sum_w p(w)\,\mathrm{score}(k,L,n,v,w)$. Because `complete_blocks` gives $\hat{p}_{n,kM} = \mathrm{Push}_{k,L,n}(\hat{q}_{L,M})$ and $\mathrm{Push}_{k,L,n}$ is a Markov kernel (each $\mathrm{score}_A(w) = \sum_{v \in A}\mathrm{score}(k,L,n,v,w) \in [0,1]$), TV contraction plus `remainder_bound` yields
   ```math
   \mathrm{TV}\big(\hat{p}_{n,N},\, \mathrm{Push}_{k,L,n}(p)\big) \le \mathrm{TV}\big(\hat{q}_{L,\lfloor N/k\rfloor},\, p\big) + \frac{N \bmod k}{N}.
   ```

---

## 4. F3 · Effective rate onset, Ringer Theorem 3.6 boundary, and negative controls

### 4.1 Explicit computable onset $N_0$ and exact parameter dependence

Every conditional effective transfer here exposes the exact missing quantitative input and its explicit computable onset $N_0$:

1. **Unshifted aligned-to-overlapping TV transfer (§3.6):**
   - *Missing quantitative input:* a computable $M_0(\varepsilon_1) \ge 1$ such that $\mathrm{TV}(\hat{q}_{L,M}, p) \le \varepsilon_1$ for all $M \ge M_0(\varepsilon_1)$.
   - *Computable onset:* for any $\varepsilon_2 > 0$,
     ```math
     N_0(\varepsilon_1, \varepsilon_2; k) = \max\!\left(k\, M_0(\varepsilon_1),\; \left\lceil \frac{k - 1}{\varepsilon_2} \right\rceil\right).
     ```
   - *Guarantee:* $\mathrm{TV}(\hat{p}_{n,N}, \mathrm{Push}_{k,L,n}(p)) \le \varepsilon_1 + \varepsilon_2$ for **all** $N \ge N_0$. (At $k = 1000$, $\varepsilon_2 = 1/4000$, the remainder threshold is $\lceil 999 \cdot 4000\rceil = 3{,}996{,}000$.)
2. **Shifted `CC-68` Observable A (§2.1):**
   - *Missing quantitative input:* a computable $M_0^{\mathrm{BL}}(D, \varepsilon_1)$ such that $\delta_{\mathrm{BL}, 2^{-D}}(\hat{\eta}_M^{(D)}, U_{3^{99}} \otimes \mu) \le \varepsilon_1$ for all $M \ge M_0^{\mathrm{BL}}$.
   - *Computable onset:* $N_0 = \max(1000\, M_0^{\mathrm{BL}}, \lceil 999/\varepsilon_2\rceil)$, certifying all five crossings when $\varepsilon_1 + 4(1001/1002)^{D - 1162} + \varepsilon_2 < \Delta_*$ (e.g. $D = 11000, \varepsilon_1 = 10^{-3}, \varepsilon_2 = 1/4000$), with necessary floor $M_0^{\mathrm{BL}} \ge \lceil (1 - \varepsilon_1) 3^{99}\rceil$.
3. **Shifted `CC-68` Observable B (§2.2):**
   - *Missing quantitative input:* a computable $N_0^{W_1}(\varepsilon_W)$ such that $W_1(\hat{\lambda}_N, \lambda) \le \varepsilon_W$ for all $N \ge N_0^{W_1}$.
   - *Computable onset:* $N_0 = N_0^{W_1}(\varepsilon_W)$ directly, certifying all crossings up to $n$ whenever $2^{(n+3)/2}\sqrt{\varepsilon_W} + 2\cdot 3^{-100} < \Delta_*$, with necessary floor $N_0^{W_1} > 2.57431\times 10^{47}$ at $n = 162$.

### 4.2 Sharp boundary of Ringer (2026) Hexagon `2612.01141v1`

We keep the three distinct result groups of Stefan Ringer, *The Erdős–Borwein constant and the digits of Lambert series*, Hexagon `2612.01141v1` (unrefereed preprint; [docs/external-inputs.md](../../../docs/external-inputs.md#ringer-2026)), strictly separated:

| Ringer v1 statement (pages) | Exact mathematical content | What it **does NOT** supply |
|---|---|---|
| **Theorem 3.6** (pp. 15–16) | **(i)** Weak convergence on $\mathbb{T}$ of dyadic averages over $Y < m \le 2Y$ in each phase mod $t'$ ($t' = 1$ here); **(ii)** atomlessness and nonzero first Fourier mode of $\mu$; **(iii)** qualitative convergence of natural aligned word frequencies $\lim_{X \to \infty} \mathrm{wordNaturalFrequency}(B, L, |x|, w, X) = \mu(I_w)$ for each fixed $L, w$. | **No** computable onset $M_0$ or quantitative rate; **no** uniformity in $L$ or modulus; **no** arithmetic-progression limits along strides $d > 1$ (those require the separate ergodicity-extremality paper proof of Phase 71 §2 / Phase 79). |
| **Corollary 3.13** (p. 20; also Corollaries 9.1–9.2, p. 34) | Matching-base normality classification for one-value multiplicative data in $\mathcal{M}_a$: normal in $B \ge 2$ iff $B \ne 2^k$. | Separate from Theorem 3.6(iii) (uses §§5.1, 6.2, 3.11); gives no binary word frequencies at $B = 2^k$, no crossings, no rates. |
| **Theorem 3.6(ii), Lemma 3.7, Corollary 3.9** (pp. 15–17) | Atomlessness and positive mass on every open arc (full support); Corollary 3.9 derives cell bounds by successive column integration at $k = 1, \delta = 1$ (independently extended in Phase 79 to $[q^n, (1-q)^n]$ for all six models). | Purely properties of the limiting measure $\mu$; supply **zero** rate or onset information for any finite prefix of $x_0$ or $x$. |

### 4.3 Four decisive negative controls (re-verified and strengthened)

All four Phase 79 controls are re-verified in [check_observables.py](check_observables.py) (§1, §3, §4):
1. **Omitted offset:** On periodic `0101…` ($k = 2$), offset $0$ gives zero-frequency $1$ vs full-orbit $1/2$. On `CC-68` itself ($k = 1000$, $n = 162$), restricting to even offsets collapses $\nu = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ to $\delta_{1/3}$ and increases the pure-grid norm $G(u_{162})$ from $1 - 2u_{162}$ to $1 - u_{162}$, a jump of $u_{162} \ge 0.02938630 > 18\,\Delta_*$.
2. **Changed sign (with active mutation rejection):** In `CC-69`, replacing the minus-denominator weight $-2$ on even squarefree divisors by $-1$, or replacing the alternating plus sign by $+1$, is actively rejected at $n = 2$ ($g(2) = -1$); filtering by squarefree exponent rather than divisor is rejected at $n = 9$ ($g(9) = 2$ while $9$ is not squarefree).
3. **Unsupported progression:** For shift $1/3$, stride $2$ visits only $\{1\} \bmod 3$ instead of $\{1, 2\}$. For `CC-68` ($Q = 3^{100}$), stride $2$ omits all residues $\equiv 2 \pmod 3$, and stride $3$ generates a proper subgroup of index $3$ (order $2\cdot 3^{98}$).
4. **Delayed convergence defeats TV, $W_1$ and $d_{\mathrm{BL}}$ simultaneously:** For any $H \ge 1$, let $x_H = 2^{-H}/3$. Its limiting orbit law is $\nu = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ with **zero** model error. Yet at $N = H$, all $H$ iterates $2^i x_H = 2^{i-H}/3$ lie in $(0, 1/6]$, so the zero-bit frequency error is $1/2$, and testing against the $1$-Lipschitz function $f(y) = d_{\mathbb{T}}(y, [0, 1/6])$ ($\|f\|_\infty = 1/3$, $f(1/3) = 1/6$, $f(2/3) = 1/3$) proves
   ```math
   W_1(\hat{\lambda}_H, \nu) \ge \frac{1}{4},\qquad d_{\mathrm{BL}}(\hat{\lambda}_H, \nu) \ge \frac{3}{16}
   ```
   at arbitrarily large $N = H$.

---

## 5. F4 · Audit of the sixth signed family (`CC-69`) and `CC-71` specialization

For each integer $k \ge 1$ ($B = 2^k$), the sixth signed family ([notes/phase74/Results.md](../../phase74/Results.md#6-a-signed-lambert-sum-with-balanced-bits)) is
```math
X_k = \sum_{\substack{d \ge 1 \\ d\text{ odd, squarefree}}} \frac{1}{B^d + 1} = \sum_{n \ge 1} g(n) B^{-n},\qquad g(n) = (-1)^{[2\mid n]}\,2^{\omega(q)}\quad (n = 2^v q,\ q\text{ odd}).
```

### 5.1 Positivity, Definition 3.1, signed-term carries and read-ahead

1. **Strict positivity (eliminates sign reflection).** Every summand is positive, and for $k = 1$, $X_1 < \frac{1}{3} + \sum_{j \ge 1} 2^{-(2j+1)} = \frac{1}{3} + \frac{1}{6} = \frac{1}{2}$. Hence $0 < X_k < \frac{1}{2} < 1$ for every $k \ge 1$ (`check_observables.py` §4.2 gives $0.483140 < X_1 < 0.5$). Therefore $X_k = |X_k| = \mathrm{Int.fract}(X_k)$, so Ringer Theorem 3.6(iii)'s digits of $|X_k|$ coincide with `SimpleNormalityKernel.wordAt`'s `Int.fract` digits with **no reflection**.
2. **Ringer Definition 3.1 and `Five.Case` gap.** At $p = 2$, $H_2(0) = +1$ and $H_2(v) = -1$ ($v \ge 1$), so $|H_2(v)| = 1 \le 2^v$. At odd $p$, $G_p(0) = 1$ and $G_p(v) = 2 \le 2^v$ ($v \ge 1$). Every $g(n)$ is nonzero ($\delta = 1$, verified for $1 \le n \le 4096$), every odd prime is active ($\kappa_0 = 1$), and the odd-part mark $U$ is equiprobable $\pm 1$. Thus `CC-69` satisfies Definition 3.1 on paper with $c = 2, r = k, t = 1, a = 2, S_0 = \{2\}$, **but lies outside the 5-constructor inductive type `Five.Case`** of the external Phase 69 Lean 4.34.1 bridge.
3. **Signed-term carries.** Alternating coefficients ($g(2) = -1, g(4) = -1, \dots$) do **not** obstruct `CC-71`: `Phase79LambertTransfer` reads binary and base-$2^k$ words of the real sum $X_k \in (0, 1/2)$ after all carries are resolved. On the limiting model side $T = \sum_{i \ge 1} 2^{-i}(P_i^+ - P_i^-)$, negative tails are handled by floor-toward-$-\infty$ carry propagation (Phase 74 §6.2; Phase 79 parity conditioning).
4. **Minimal read-ahead.** The `CC-71` condition $k - 1 + n \le kL$ gives minimal $L = 1$ for $n = 1$ (single bits), and **$L = 2$ for $n = 2$ (pairs) for every $k \ge 1$**, because $k - 1 + 2 = k + 1 > k$.

### 5.2 Exact sufficiency verdict for `CC-71` specialization

We split the verdict into two sharply distinct parts:

- **Part A · Full overlapping binary word laws of $X_k$: SUFFICIENT (direct `CC-71` specialization).**
  Applying `NormalityChecker.Phase79LambertTransfer.overlapping_of_offsetMass` with $L = \lceil (k - 1 + n)/k\rceil$ (specifically $L = 1$ for $n = 1$ and $L = 2$ for $n = 2$) yields:
  - `wordFreq 2 1 X_k 0 → 1/2` and `wordFreq 2 1 X_k 1 → 1/2` (simple normality in base $2$),
  - `wordFreq 2 2 X_k 0 → p_k`, `wordFreq 2 2 X_k 3 → p_k`, `wordFreq 2 2 X_k 1 → 1/2 - p_k`, `wordFreq 2 2 X_k 2 → 1/2 - p_k` with $p_k \ge (1 + e^{-3/k}(1 - 2/(3k)))/4 > 1/4$ (nonnormality in base $2$),
  **conditional on** the explicit arguments `AlignedLaw X_k k L n v p` (from Ringer Theorem 3.6(iii) plus `wordFreq_shift_one_bound`) and `OffsetMass k L n v p a` (from doubling invariance and symmetry/cosine bias of $\mu_k$). No progression premise is needed here.

- **Part B · Non-simple-normality in base $2^\ell$ ($\ell \ge 2$) and progression laws: `CC-71` ALONE IS INSUFFICIENT when $\ell \nmid k$.**
  Simple nonnormality in base $2^\ell$ requires the aligned $\ell$-bit blocks starting at $i = \ell t$ ($t = 0, 1, \dots$) to deviate from uniform — an **arithmetic progression of stride $\ell$, residue $0$**. That does **not** follow from `CC-71`'s overlapping 2-bit law alone:
  - **Decisive counterexample (`check_observables.py` §4.4):** Consider the periodic binary sequence $(00011110)^\infty$ (period $8$).
    - Single bits: four `0`s, four `1`s $\implies$ exact frequency $(1/2, 1/2)$ (simply normal in base $2$).
    - Overlapping 2-bit words (starts $0 \dots 7$): `00` (starts $0, 1, 7$), `01` ($2$), `11` ($3, 4, 5$), `10` ($6$) $\implies$ exact `CC-69` pattern $(3/8, 1/8, 1/8, 3/8)$ with $p = 3/8 > 1/4$.
    - Aligned base-$4$ digits (even starts $0, 2, 4, 6$): `00`, `01`, `11`, `10` $\implies$ **exact frequency $(1/4, 1/4, 1/4, 1/4)$ (simply normal in base $4$!)**.

### 5.3 Strided `CC-71` extension and exact Wave 3 Lean 4 signatures

To derive `CC-69`'s progression law along stride $d \ge 1$, residue $0 \le a < d$ (in particular $d = \ell, a = 0$ for base $2^\ell$):
Set $g = \gcd(k, d)$, $m = d/g$, $s = k/g$, so $\mathrm{lcm}(k, d) = km = ds$. Writing $t = su + q$ ($0 \le q < s$), every start $dt + a = km\cdot u + (dq + a)$ has offset $dq + a \in [0, km - 1]$ inside the single **super-block** $u$ of width $km$ bits.
- When **$d \mid k$** ($m = 1$): no progression restriction on base-$2^k$ blocks is needed at all — only a strided offset score on `AlignedLaw`!
- When **$d \nmid k$** ($m > 1$, e.g. $k = 1, \ell = 2$): the **exact** minimal aligned premise is cellwise convergence of base-$2^{km}$ length-$L'$ words (equivalently, base-$2^k$ length-$mL'$ words along the **single** residue class $j \equiv 0 \pmod m$), where $L'$ satisfies $d(s-1) + a + n \le km L'$.

For Wave 3 (`NormalityChecker/Phase80LambertObservables.lean`, placed in `NormalityGeneral`, importing `NormalityChecker.Phase79LambertTransfer`, **not created in Wave 1**), we propose five clean, zero-axiom-addition Lean 4 theorems (all arithmetic checked across 80 $(k,d,a,n)$ cases in `check_observables.py` §4.5):

```lean
namespace NormalityChecker.Phase80LambertObservables
open Finset Filter SimpleNormalityKernel Phase79LambertTransfer
open scoped Topology

/-- Frequency of binary `n`-word `v` along progression `d * t + a` (`t < T`). -/
def progWordFreq (n d a : ℕ) (x : ℝ) (v T : ℕ) : ℝ :=
  (((range T).filter fun t => wordAt 2 n x (d * t + a) = v).card : ℝ) / T

/-- Fraction of the `s` progression offsets `d * q + a` (`q < s`) reading `v`
inside a base-`2^(k * m)` super-block word of length `L'`. -/
def progScore (k m d a L' n v : ℕ) (w : Fin ((2 ^ (k * m)) ^ L')) : ℝ :=
  (∑ q ∈ range (k / Nat.gcd k d),
    if w.val / 2 ^ (k * m * L' - (d * q + a + n)) % 2 ^ n = v then (1 : ℝ) else 0)
  / (k / Nat.gcd k d)

/-- Exact strided complete-super-block identity (generalizes `complete_blocks`). -/
theorem strided_complete_blocks (x : ℝ) {k d a L' n : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L') (v U : ℕ) :
    progWordFreq n d a x v (k / Nat.gcd k d * U) =
      ∑ w : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L'),
        wordFreq (2 ^ (k * (d / Nat.gcd k d))) L' x w.val U *
          progScore k (d / Nat.gcd k d) d a L' n v w

/-- Strided aligned-to-progression transfer from cellwise super-block `AlignedLaw`
and per-offset marginal `a₀` (generalizes `overlapping_of_offsetMass`). -/
theorem strided_overlapping_of_offsetMass {x a₀ : ℝ} {k d a L' n v : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L')
    {p : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L') → ℝ}
    (law : ∀ w, progScore k (d / Nat.gcd k d) d a L' n v w ≠ 0 →
      Tendsto (wordFreq (2 ^ (k * (d / Nat.gcd k d))) L' x w.val) atTop (𝓝 (p w)))
    (model : ∀ q < k / Nat.gcd k d,
      (∑ w, p w * (if w.val / 2 ^ (k * (d / Nat.gcd k d) * L' - (d * q + a + n)) % 2 ^ n = v
        then (1 : ℝ) else 0)) = a₀) :
    Tendsto (progWordFreq n d a x v) atTop (𝓝 a₀)

/-- Non-simple-normality in base `2^ℓ` (`ℓ ≥ 2`) from `progWordFreq 2 ℓ 0 x 0 → p₀ ≠ 1/4`. -/
theorem not_simplyNormal_two_pow_of_prog_pair {x p₀ : ℝ} {ℓ : ℕ}
    (hℓ : 2 ≤ ℓ) (hp : p₀ ≠ 1 / 4)
    (hlim : Tendsto (progWordFreq 2 ℓ 0 x 0) atTop (𝓝 p₀)) :
    ¬ (∀ u < 2 ^ ℓ, Tendsto (wordFreq (2 ^ ℓ) 1 x u) atTop (𝓝 ((2 ^ ℓ : ℝ)⁻¹)))

/-- Universal empirical word-TV support lower bound (Theorem 3.1). -/
theorem empirical_wordTV_ge_one_sub (x : ℝ) (n N : ℕ) (hN : 0 < N) :
    1 - (N : ℝ) / (2 ^ n : ℝ) ≤
      (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v N - (2 ^ n : ℝ)⁻¹|

/-- Finite-sample `CC-71` TV transfer with explicit computable onset `N₀`. -/
theorem finite_cc71_tv_transfer (x : ℝ) {k L n : ℕ} (hk : 0 < k)
    (h : k - 1 + n ≤ k * L) (p : Fin ((2 ^ k) ^ L) → ℝ)
    (hp_sum : ∑ w, p w = 1) (N : ℕ) (hN : k ≤ N) :
    (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
      |wordFreq 2 n x v N - ∑ w, p w * score k L n v w| ≤
      (1 / 2 : ℝ) * ∑ w : Fin ((2 ^ k) ^ L),
        |wordFreq (2 ^ k) L x w.val (N / k) - p w| + ((N % k : ℕ) : ℝ) / N
```

---

## 6. First remaining gap and Hail replay

**First remaining gap (Open).** Producing any effective quantitative rate (with explicit computable onset $N_0$) for the aligned base-$2^k$ word distribution or circle $W_1$-discrepancy of an actual Lambert series $x_0$ or $x = x_0 + 3^{-100}$ — even at a feasible word length such as $n = 10$ — remains completely **Open** (Ringer's Theorem 3.6 is qualitative, and all five `CC-68` crossings at $n \in [157, 163]$ remain unconditionally blocked below $N \approx 10^{47}$ even if an optimal rate existed). Separately, bridging `CC-69` inside the external Lean 4.34.1 release requires adding a sixth constructor beyond `Five.Case`.

**Certified checker and Hail replay.** [check_observables.py](check_observables.py) uses strictly exact integer/`Fraction` arithmetic, zero `assert` statements (enforced by AST self-audit), and strict outward decimal rounding (`ROUND_FLOOR` / `ROUND_CEILING`) verified back against exact rationals. Replay on Hail over SSH in an isolated temporary directory cleaned by `trap ... EXIT`:

```bash
python3 -I -B check_observables.py > plain.txt
python3 -I -B -O check_observables.py > opt.txt
cmp expected_output.txt plain.txt
cmp expected_output.txt opt.txt
```

Both `python3 -I -B` and `python3 -I -B -O` exit `0` with byte-identical LF output matching [expected_output.txt](expected_output.txt). Verified on Hail over SSH on 20 December 2026 under Python 3.14.4 (`expected_output.txt` SHA-256 `3beec66ea43864fea0ca86036167dd9515f5ce5163bad9989bbe602fcf00d1af`, `check_observables.py` SHA-256 `2a3a769096272003fcdf7e3362ec0333d20dcda974d61765c08ca99fe708caa2`; both `cmp` checks clean; isolated `/tmp/p80f-*` directory removed via `trap ... EXIT`). Cross-model review is not independent human peer review.
