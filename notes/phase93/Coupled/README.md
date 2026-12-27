# Full Two-Partner Slope Entropy for Fair Inputs and Sharp Obstructions for Biased Laws

## Verdict, Scope, Evidence Separation, and Non-Conflation

This directory resolves Phase 93 Package F (`docs/phase93-dispatch.md` §F), attacking `Open` Premise $\mathrm{Hyp}_{\mathrm{ent}}$ from Phase 92 [`GF-659` / `BA-358`](../../phase92/Partners/README.md) on the coupled $2$-adic affine parity transducers $(a_1, c_1, c_{0,1}, m_1) = (3, 1, 0, 1)$ and $(a_2, c_2, c_{0,2}, m_2) = (5, 1, 0, 1)$ (as well as general distinct odd multipliers $a_1 \ne a_2$, $|a_j| \ge 3$, and disjoint-coset equal multipliers on $\mathcal{K}_{\mathrm{coset}}$).

- **Exact Verdict:**
  - **Fair i.i.d. inputs ($\alpha = 1/2$, across arbitrary incoming states $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ and all three sampling directions $R \in \{B, E^{(1)}, E^{(2)}\}$):** **`FULL_ENTROPY` (`Paper proof`, unconditional).** We prove $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge H_2(p) \ge 2r - O_{a_1, c_1, a_2, c_2}(1)$ — explicitly **$H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge 2r - 26$ for all $r \ge 4$** for $(3, 1)$ and $(5, 1)$ — unconditionally establishing `Open` Premise $\mathrm{Hyp}_{\mathrm{ent}}$ for fair i.i.d. inputs (Regime 1 of Phase 92 Theorem 2.1). By Phase 92 Lemmas 2.5–2.6, this promotes state-uniform $e^{-bN}$ all-width joint concentration, almost-sure base-$4$ joint normality of $(E^{(3)}, E^{(5)})$, almost-sure base-$8$ triple normality of $(B, E^{(3)}, E^{(5)})$, exact product joining rigidity, all-lag asymptotic independence, and $\mathbb{F}_2$-additive window equidistribution for fair i.i.d. inputs from `Conditional` to unconditional **`Paper proof`**.
  - **1-step stationary balance constraints (even at $\alpha = 1/2$):** **`OBSTRUCTION_PROVED` (`Paper proof`).** The 1-step 2D balance equation **alone** (even with uniform $X_1, X_2$-marginals and fixed $p_1 = t$) does **not** force $\frac{3}{2} r - O(1)$ (e.g., $q_0(x, z) = (1 - t)\mathbf{1}_{z = 0}/M$, $q_1(x, z) = t/M^2$ has $H(X, Z) \le (1 + t)\log_2 M + h_2(t)$). Adding the **aggregate $Z$-marginal bound** $\Pr(Z = z) \le C/M$ (derived from $k_*$-step escape in Lemma 1.1) forces $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge \frac{3}{2} r - O(1)$ (Theorem 2.1). Conversely, an explicit closed-form linear-ramp travelling wave (Theorem 2.2, not offered as a cut limit) satisfies 1-step balance and exact uniform $X_1, X_2, Z$-marginals: with no fixed lower bound on $p_1$, choosing $L = \lfloor \sqrt{M \log_2 M} \rfloor$ gives $p_1 \to 0$ and $H(X_1, X_2) \le \frac{3}{2} r + O(\log r)$ (sharp at coefficient $\frac{3}{2}$); with the **aggregate** Lemma 1.1 bound and $p_1 \ge 1/12$, choosing $L = \lfloor \sqrt{5 M} \rfloor$ gives $p_1 > 1/12$ (tending to $1/12$ from above) and $H(X_1, X_2) \le \frac{19}{12} r + O(1)$, still excluding full entropy $2r - o(r)$ for that aggregate-marginal class without claiming sharpness for it. The ramp does **not** satisfy **statewise** $3$-step escape. Passing to the $k_*$-step iterate $\Phi_{1,2}^{k_*}$ ($k_* = 3$ for $(3, 1)$ & $(5, 1)$) uses the statewise escape uniformly to reach $2r - O(1)$ via a self-contained Discrete Parabolic Aleksandrov–Bakelman–Pucci (ABP) inequality and martingale Gambler's Ruin (Theorem 3.4).
  - **Biased independent bits ($p_i \in [\alpha, 1 - \alpha]$, $\alpha < 1/2$, needed for `Editing.md` Theorem 1.1(2)) and two-sided $\mathcal{A}_\alpha$ ($\alpha < 1/2$):** **`OBSTRUCTION_PROVED` / `OPEN_DIAGNOSED` (`Open` for the actual coupled dynamics; `Paper proof` for the marginalized balance obstructions).** For every $\alpha \in (0, 1/2)$, the 1-step marginalized $(X_1, X_2)$ balance equation admits an explicit inward-drifting stationary distribution with exact uniform $X_1, X_2$-marginals and single-partner conditional fairness, while separately the 3-step marginalized balance equation admits a **slope-residue-compatible** inward-drifting stationary distribution (valid for every limiting initial slope pair $(m_{\infty, 1}, m_{\infty, 2})$, including the standard start $(1, 1)$, respecting $(M_1, M_2) \equiv (m_{\infty, 1} 3^x, m_{\infty, 2} 5^{x - z}) \pmod 8$ at every site, with $2$-periodic full-entropy marginals $p_{X_j}(x) \le 2/M$ and Foster–Lyapunov exponential localization in $Z = X_1 - X_2$, while leaving intercept residues $(C_1, C_2) \bmod 8$ unconstrained by multi-step carry dynamics); each collapses joint entropy to **$r + O_\alpha(1)$** (Theorem 4.1). Establishing $\mathrm{Hyp}_{\mathrm{ent}}$ for the actual coupled dynamics at $\alpha < 1/2$ remains **`Open`** (§4.2).

- **Evidence Separation and Non-Conflation:**
  - **`Paper proof`:** Theorems 2.1, 2.2, 3.4, 4.1, Lemmas 1.1, 3.1, 3.2, 3.3, and Corollary 3.5.
  - **`Finite certificate`:** [`verify.py`](verify.py) and [`expected.txt`](expected.txt) certify exact rational finite tables (the `BA-358` controls, the $1,024$-state mod-$8$ three-step jump laws and general-pair tables, the exact rational constants in Theorem 3.4, the 1-step test function and linear-ramp travelling wave, the $\alpha = 1/3$ 1-step and slope-residue-compatible 3-step obstructions, and an exact rational box ABP + Gambler's Ruin check).
  - **`Finite diagnostic` (never an asymptotic proof):** Check 5b–5c of [`verify.py`](verify.py) compute exact rational finite-modulus spectral gaps of the averaged 3-step chain ($M = 2, 4, 8$) and finite-horizon $n = 10$ collision probabilities from $(0, 1, 0, 1)$. These are finite diagnostics only and do not establish asymptotic limits.
  - **`Open`:** Premise $\mathrm{Hyp}_{\mathrm{ent}}$ for independent biased bits ($\alpha < 1/2$, Regimes 2–3 of Phase 92 Theorem 2.1 and `Editing.md` Theorem 1.1(2)) and Tier IV same-coset non-power pairs ([`Controls.md`](../../phase92/Partners/Controls.md) §2).
  - **Distinct mathematical objects:** We keep strictly separate (i) the fixed initialization $(0, 1, 0, 1)$ vs arbitrary incoming states $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ (required for subblock concentration and editing), (ii) a single input realization $B$ vs the fair product law $\mathrm{Ber}(1/2)^{\mathbb{N}}$ vs $\Phi_{1,2}$-invariant weak* random-cut limits $\nu_\infty \in \mathcal{P}(\mathcal{S}_{1,2})$, and (iii) actual cut limits vs abstract solutions of the marginalized $(X_1, X_2)$ balance equations.
  - **Review and Collatz boundaries:** Cross-model review is not independent human peer review. No Lean 4 formalization is claimed in this package. Zero claims are made about the Collatz conjecture or individual positive-integer orbits.

### Nearest Prior Results and Dependency Map

| Source / Result | Role & Status Before Phase 93 F | Status After Phase 93 F |
| --- | --- | --- |
| Phase 91 [`GF-655`](../../phase91/Transducers/README.md) D1 | Unconditional single-partner $r - O(1)$ slope entropy and $e^{-bN}$ decorrelation for all odd $|a| \ge 3$ (`Paper proof`) | Unchanged; supplies marginal context and single-row causal bijections |
| Phase 92 [`GF-659`](../../phase92/Partners/README.md) Lemma 2.2, Lemma 2.3, Prop. 2.4, Theorem 2.8, Lemma 3.1, Theorem 3.2(1a, 2a) | Unconditional cut limits $\nu_\infty$, $1,024$-state mod-$8$ determinant certificate ($Z_{k_*} = \emptyset$), $I_{\nu_\infty}(U_{r,1}, U_{r,2}; P^r) = o(r)$, and width-$1$ mixed separation (`Paper proof`) | Input to Lemma 1.1 ($Z$-escape) and Lemma 3.1 ($\Pr(\Delta Z \ge 1) \ge 2^{-k_*}$) |
| Phase 92 [`BA-358`](../../phase92/Partners/README.md) Prop. 2.4(2) | Fair non-monotonicity ($\mathbb{E}[Z_2] = 0$, $\mathbb{E}[Z_3] = (1+3i)/128$) and $\alpha = 1/4$ Gibbs-tilt obstruction to multiplying 1-block contractions (`Paper proof`) | Independently reproduced in [`verify.py`](verify.py) Check 1; bypassed at $\alpha = 1/2$ by working directly in $\Phi_{1,2}^{k_*}$-invariant cut limits |
| Phase 92 [`GF-659`](../../phase92/Partners/README.md) Lemmas 2.5–2.6, Theorem 2.1, Corollary 2.7, Theorem 3.2(1b, 2b) — **Regime 1 (fair i.i.d. $\alpha = 1/2$)** | `Conditional` on `Open` Premise $\mathrm{Hyp}_{\mathrm{ent}}$ | **Promoted to unconditional `Paper proof`** (Theorem 3.4 + Corollary 3.5) across all $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ (resp. $\mathcal{K}_{\mathrm{coset}}$) and all three directions $R \in \{B, E^{(1)}, E^{(2)}\}$ |
| Phase 92 [`GF-659`](../../phase92/Partners/README.md) Regimes 2–3 ($\alpha < 1/2$ biased bits & $\mathcal{A}_\alpha$) and [`Editing.md`](../../phase92/Partners/Editing.md) Theorem 1.1(2) | `Conditional` on `Open` Premise $\mathrm{Hyp}_{\mathrm{ent}}$ for $\alpha < 1/2$ | **Remains `Conditional` / `Open`**; sharp marginalized-balance obstruction proved in Theorem 4.1 |
| Phase 92 [`Controls.md`](../../phase92/Partners/Controls.md) §2 Tier IV (same-coset non-power pairs such as $(3,1,0,1)$ & $(3,1,0,11)$) | `Open` | **Remains `Open`** ($Z_k \cap \mathcal{K}_{\mathrm{coset}} \ne \emptyset$ for all $k$) |

---

## 1. Exact Cut-Limit Class, 2D Stationary Balance Equation, and Anti-Diagonal Escape

### 1.1 Compact Coupled Cut Limits for Fair I.I.D. Inputs

Recall from Phase 92 [`Partners/README.md`](../../phase92/Partners/README.md) §1–§2 that for odd integers $(a_1, c_1), (a_2, c_2)$ with $|a_1|, |a_2| \ge 3$ (primarily $(3, 1)$ and $(5, 1)$), the compact metrizable coupled cut space is

```math
\mathcal{S}_{1,2} := \Bigl\{\bigl(B, E^{(1)}, E^{(2)}, C_1, M_1, C_2, M_2\bigr) \in (\{0,1\}^{\mathbb{N}})^3 \times (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2 : q^{(j)}(E^{(j)}) = C_j + M_j d(B)\; (j = 1, 2)\Bigr\}
```

with continuous shift-carry map $\Phi_{1,2} : \mathcal{S}_{1,2} \to \mathcal{S}_{1,2}$ advancing $(B, E^{(1)}, E^{(2)})$ by the left shift $\mathsf{s}$, $C_j \mapsto (a_j^{E^{(j)}_0}(C_j + M_j B_0) + c_j E^{(j)}_0)/2$, and $M_j \mapsto a_j^{E^{(j)}_0} M_j$, where $E^{(j)}_0 = (C_j \bmod 2) \oplus B_0$.

Let $\mathcal{K} := (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ when $a_1 \ne a_2$, or $\mathcal{K} := \mathcal{K}_{\mathrm{coset}}(m_1, m_2)$ when $a_1 = a_2 = a$ with $(m_2 m_1^{-1})(c_2 c_1^{-1})^{-1} \notin \overline{\langle a \rangle}$. Fix a sampling direction $R \in \{B, E^{(1)}, E^{(2)}\}$, any sequence of deterministic incoming states $s_n = (c_{n,1}, m_{n,1}, c_{n,2}, m_{n,2}) \in \mathcal{K}$ (in particular $s_n \equiv (0, 1, 0, 1)$ is one special case, while arbitrary $s_n \in \mathcal{K}$ is required by subblock concentration), lengths $N_n \to \infty$, and fair i.i.d. sampled prefixes $R^{(n)} \sim \mathrm{Unif}(\{0, 1\}^{N_n})$. Pad $R^{(n)}$ with zeros to $\tilde{R}^{(n)}$, build $Z_n \in \mathcal{S}_{1,2}$ at $s_n$, draw $\iota_n \sim \mathrm{Unif}\{0, \dots, N_n - 1\}$ independently of $R^{(n)}$, and extract a weak* limit $\nu_\infty$ of $\nu_{n_j} := \mathcal{L}(\Phi_{1,2}^{\iota_{n_j}}(Z_{n_j}))$ along which $(m_{n_j, 1}, m_{n_j, 2}) \to (m_{\infty, 1}, m_{\infty, 2})$ in $(\mathbb{Z}_2^\times)^2$ (Phase 92 Lemma 2.2).

**Fact 1.1 (Exact independence of $B$ from $S$ under every fair cut limit, in all three directions).** Under every such limit $\nu_\infty$ (for any $R \in \{B, E^{(1)}, E^{(2)}\}$), $\nu_\infty$ is $\Phi_{1,2}$-invariant and the infinite binary input stream $B \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$ is **independent** of the state $S = (C_1, M_1, C_2, M_2)$.

*Proof.* Fix any word length $k \ge 1$ and state precision $r \ge 1$. For $N_n > k$ and every complete cut $\iota \in \{0, \dots, N_n - k\}$, the $k$-bit block $\tilde{R}^{(n)}_{\iota : \iota + k} = R^{(n)}_{\iota : \iota + k} \sim \mathrm{Unif}(\{0, 1\}^k)$ is independent of $R^{(n)}_{0 : \iota}$, hence independent of the state $S_\iota$ (a deterministic function of $(s_n, R^{(n)}_{0 : \iota})$ by the causal prefix bijection of Phase 92 Theorem 1.1(3)). Conditioned on $S_\iota$, the map $R^{(n)}_{\iota : \iota + k} \mapsto B^{(n)}_{\iota : \iota + k}$ is a bijection $\{0, 1\}^k \to \{0, 1\}^k$, so $B^{(n)}_{\iota : \iota + k} \sim \mathrm{Unif}(\{0, 1\}^k)$ is also independent of $S_\iota$. The remaining $k - 1$ terminal cuts have probability $(k - 1)/N_n \to 0$. Since $\{B_{0:k} = w,\; [S]_{2^r} = \bar{s}\}$ is clopen in $\mathcal{S}_{1,2}$, passing to the weak* limit gives $\Pr_{\nu_\infty}(B_{0:k} = w,\; [S]_{2^r} = \bar{s}) = 2^{-k} \Pr_{\nu_\infty}([S]_{2^r} = \bar{s})$ for all $k, r, w, \bar{s}$. $\square$

### 1.2 Exact 2D Balance Equation in Physical, Relative, and Fourier Coordinates

Let $h_j := v_2(a_j^2 - 1) \ge 3$ and $h := \max(h_1, h_2)$ ($h = 3$ for $(3, 1)$ and $(5, 1)$). For every precision $r \ge h + 1$ ($r \ge 4$ for $(3, 1)$ and $(5, 1)$), the multiplicative orders satisfy $o_{r, j} := \operatorname{ord}_{2^r}(a_j) = 2^{r - h_j + 1}$, and we set

```math
M := \min(o_{r, 1}, o_{r, 2}) = 2^{r - h + 1} \ge 4 \qquad \bigl(M = 2^{r - 2} \text{ for } (3, 1) \text{ and } (5, 1)\bigr).
```

Along the convergent subsequence $(m_{n_j, 1}, m_{n_j, 2}) \to (m_{\infty, 1}, m_{\infty, 2})$, for all large $j$ we have $[m_{n_j, t}]_{2^r} = [m_{\infty, t}]_{2^r}$, so under $\nu_\infty$ the slope residues $(U_{r, 1}, U_{r, 2}) := ([M_1]_{2^r}, [M_2]_{2^r})$ lie almost surely in $[m_{\infty, 1}]_{2^r} \langle a_1 \rangle \times [m_{\infty, 2}]_{2^r} \langle a_2 \rangle$. Writing $U_{r, t} \equiv m_{\infty, t} a_t^{\tilde{X}_t} \pmod{2^r}$ ($\tilde{X}_t \in \mathbb{Z}/o_{r, t}\mathbb{Z}$) and reducing modulo $M \mid \gcd(o_{r,1}, o_{r,2})$ defines the exponent pair $(X_1, X_2) := (\tilde{X}_1 \bmod M, \tilde{X}_2 \bmod M) \in (\mathbb{Z}/M\mathbb{Z})^2$ as a deterministic function of $(U_{r, 1}, U_{r, 2})$ (a bijection when $h_1 = h_2$, in particular for $(3, 1)$ & $(5, 1)$). In particular, at precision $r \ge 4$ for $(3, 1)$ and $(5, 1)$ (where $3^2 \equiv 5^2 \equiv 1 \pmod 8$ and $M$ is even), every state carrying positive conditional weight at $(x, z) = (x_1, x_1 - x_2)$ must satisfy the exact mod-$8$ slope-residue congruence $(M_1, M_2) \equiv (m_{\infty, 1} 3^x,\; m_{\infty, 2} 5^{x - z}) \pmod 8$.

Put $D := (C_1 \bmod 2) \oplus (C_2 \bmod 2) = E^{(1)}_0 \oplus E^{(2)}_0 \in \{0, 1\}$. Because $B_0 \sim \mathrm{Ber}(1/2)$ is independent of $S$:
- When $D = 0$: $(E^{(1)}_0, E^{(2)}_0)$ equals $(0, 0)$ or $(1, 1)$ with probability $1/2$ each.
- When $D = 1$: $(E^{(1)}_0, E^{(2)}_0)$ equals $(1, 0)$ or $(0, 1)$ with probability $1/2$ each.

Write $q_d^{\mathrm{phys}}(x_1, x_2) := \Pr_{\nu_\infty}(X_1 = x_1, X_2 = x_2, D = d)$ ($d \in \{0, 1\}$) and $p^{\mathrm{phys}} := q_0^{\mathrm{phys}} + q_1^{\mathrm{phys}}$. Equating $\Pr_{\nu_\infty}(X_1' = x_1, X_2' = x_2) = p^{\mathrm{phys}}(x_1, x_2)$ and multiplying by $2$ yields the **exact 1-step 2D stationary balance equation**:

```math
q_0^{\mathrm{phys}}(x_1, x_2) - q_0^{\mathrm{phys}}(x_1 - 1, x_2 - 1) = q_1^{\mathrm{phys}}(x_1 - 1, x_2) + q_1^{\mathrm{phys}}(x_1, x_2 - 1) - 2 q_1^{\mathrm{phys}}(x_1, x_2).
```

- **2D Fourier coordinates:** For $(k_1, k_2) \in (\mathbb{Z}/M\mathbb{Z})^2$, putting $\omega_j := e^{2\pi i k_j / M}$ and $\hat{q}_d(k_1, k_2) := \sum_{x_1, x_2} q_d^{\mathrm{phys}}(x_1, x_2) \omega_1^{x_1} \omega_2^{x_2}$ transforms the balance equation identically into
  ```math
  (1 - \omega_1 \omega_2)\, \hat{q}_0(k_1, k_2) + (2 - \omega_1 - \omega_2)\, \hat{q}_1(k_1, k_2) = 0.
  ```
  For general $(k_1, k_2)$ off the axes and anti-diagonal ($\omega_1 \ne 1$, $\omega_2 \ne 1$, $\omega_1 \omega_2 \ne 1$), this single linear relation between two complex Fourier transforms $\hat{q}_0$ and $\hat{q}_1$ does **not** force $\hat{p}(k_1, k_2) = \hat{q}_0 + \hat{q}_1 = 0$ (nontrivial divergence-free currents exist and are constructed explicitly in Theorem 2.2 below). On the axes ($\omega_1 = 1 \ne \omega_2$ or $\omega_2 = 1 \ne \omega_1$), the two coefficients coincide and are nonzero, forcing $\hat{p} = 0$ (exact uniformity of both marginals $X_1$ and $X_2$). On the nonzero **anti-diagonal** $k_2 = -k_1 \pmod M$ ($\omega_1 \omega_2 = 1$, $k_1 \not\equiv 0 \pmod M$), the first coefficient vanishes identically while $2 - \omega_1 - \omega_1^{-1} = 2(1 - \cos(2\pi k_1 / M)) > 0$, forcing $\hat{q}_1(k_1, -k_1) = 0$ identically.
- **Relative (shear) coordinates $(X, Z) := (X_1,\; X_1 - X_2) \in (\mathbb{Z}/M\mathbb{Z})^2$:** The bijection $(x_1, x_2) \leftrightarrow (x, z) = (x_1, x_1 - x_2)$ maps $q_d(x, z) := q_d^{\mathrm{phys}}(x, x - z)$, $p(x, z) := q_0(x, z) + q_1(x, z)$, and converts the 2D balance equation into the exact discrete advection–diffusion equation
  ```math
  q_0(x, z) - q_0(x - 1, z) = q_1(x - 1, z - 1) + q_1(x, z + 1) - 2 q_1(x, z),
  ```
  equivalently $\partial_x^-\bigl(q_0(x, z) + q_1(x, z - 1)\bigr) = \Delta_z q_1(x, z)$, where $\partial_x^- F(x, z) := F(x, z) - F(x - 1, z)$ and $\Delta_z F(x, z) := F(x, z + 1) - 2 F(x, z) + F(x, z - 1)$. Summing against any test function $\phi : (\mathbb{Z}/M\mathbb{Z})^2 \to \mathbb{R}$ gives the exact weak balance identity
  ```math
  \sum_{x, z} q_0(x, z)\bigl(\phi(x, z) - \phi(x + 1, z)\bigr) + \sum_{x, z} q_1(x, z)\bigl(2\phi(x, z) - \phi(x + 1, z + 1) - \phi(x, z - 1)\bigr) = 0.
  ```

#### Lemma 1.1 (Exact Anti-Diagonal Uniformity on $D = 1$ and Unconditional $Z$-Marginal Bound)

**Status:** `Paper proof` (unconditional for fair i.i.d. inputs).

Let $k_* \ge 2$ be the finite non-collinearity precision of Phase 92 Lemma 2.3 / Theorem 3.2(1a, 2a) satisfying $Z_{k_*} \cap \mathcal{K} = \emptyset$ ($k_* = 3$ for $(3, 1)$ & $(5, 1)$). Put $\pi_d(z) := \sum_x q_d(x, z) = \Pr_{\nu_\infty}(Z = z, D = d)$ ($d \in \{0, 1\}$) and $p_1 := \Pr_{\nu_\infty}(D = 1)$. Then for every $z \in \mathbb{Z}/M\mathbb{Z}$:

```math
\pi_1(z) = \frac{p_1}{M}, \qquad \Pr_{\nu_\infty}(Z = z) = \pi_0(z) + \pi_1(z) \le \frac{k_* 2^{k_* - 1} p_1}{M} \le \frac{k_* 2^{k_* - 1}}{M}, \qquad \pi_0(z) \le \frac{(k_* 2^{k_* - 1} - 1) p_1}{M}.
```

In particular, for $(3, 1)$ and $(5, 1)$ ($k_* = 3$), $\Pr_{\nu_\infty}(Z = z) \le \frac{12 p_1}{M} \le \frac{12}{M}$ and $\pi_0(z) \le \frac{11 p_1}{M}$ for every $z \in \mathbb{Z}/M\mathbb{Z}$.

*Proof.* Taking $\phi(x, z) = \mathbf{1}_{z = z_0}$ in the weak balance identity gives $2\pi_1(z_0) - \pi_1(z_0 - 1) - \pi_1(z_0 + 1) = 0$ for all $z_0 \in \mathbb{Z}/M\mathbb{Z}$ (the $q_0$ term vanishes identically). A harmonic function on the finite cycle $\mathbb{Z}/M\mathbb{Z}$ is constant (evaluating at a maximizer forces its neighbors to attain the same maximum), so $\pi_1(z) = p_1 / M$ identically.

Next, along the $\Phi_{1,2}$-orbit put $D_t := E^{(1)}_t \oplus E^{(2)}_t$, $Z_t := (X_{t, 1} - X_{t, 2}) \bmod M$, and $\tau := \inf\{t \ge 0 : D_t = 1\}$. By Phase 92 Theorem 3.2, $Z_{k_*} \cap \mathcal{K} = \emptyset$ implies that from every state $S \in \mathcal{K}$, the sequence $(D_0, \dots, D_{k_* - 1})$ depends only on $(B_0, \dots, B_{k_* - 2})$ and cannot be identically $0$ across all $2^{k_* - 1}$ prefixes. Since $(B_0, \dots, B_{k_* - 2}) \sim \mathrm{Unif}(\{0, 1\}^{k_* - 1})$ is independent of $S$ (Fact 1.1), $\Pr_{\nu_\infty}(\tau \le k_* - 1 \mid S) \ge 2^{-(k_* - 1)}$ almost surely. While $0 \le t < \tau$, $D_t = 0$ implies $E^{(1)}_t = E^{(2)}_t$, so $Z_t = Z_0$ for all $0 \le t \le \tau$. Hence, by $\Phi_{1,2}$-invariance,

```math
2^{-(k_* - 1)} \Pr_{\nu_\infty}(Z_0 = z) \le \Pr_{\nu_\infty}(Z_0 = z,\; \tau \le k_* - 1) = \sum_{t = 0}^{k_* - 1} \Pr_{\nu_\infty}(Z_0 = z,\; \tau = t) \le \sum_{t = 0}^{k_* - 1} \Pr_{\nu_\infty}(Z_t = z,\; D_t = 1) = k_* \pi_1(z) = \frac{k_* p_1}{M}.
```

Multiplying by $2^{k_* - 1}$ gives $\Pr_{\nu_\infty}(Z = z) \le k_* 2^{k_* - 1} p_1 / M$ and $\pi_0(z) = \Pr_{\nu_\infty}(Z = z) - \pi_1(z) \le (k_* 2^{k_* - 1} - 1) p_1 / M$. $\square$

---

## 2. Exact Power and Limits of the 1-Step Balance Equation: $\frac{3}{2} r$ Lower Bound and Travelling-Wave Obstruction

Before passing to the $k_*$-step iterate in §3, we separate the exact constraints governing the 1-step 2D balance equation:
- The 1-step 2D balance equation **alone** does **not** force $\frac{3}{2} r - O(1)$, even with exact uniform $X_1, X_2$-marginals and a fixed positive $p_1 = t \in (0, 1)$: taking $q_0(x, z) := (1 - t)\mathbf{1}_{z = 0}/M$ and $q_1(x, z) := t / M^2$ makes both sides of the 1-step balance equation vanish identically, gives uniform $X_1$- and $X_2$-marginals and $p_1 = t$, yet satisfies $H(X, Z) \le (1 + t)\log_2 M + h_2(t)$ (e.g., $\frac{13}{12} \log_2 M + O(1)$ at $t = 1/12$).
- Combining the 1-step balance equation with the **aggregate $Z$-marginal bound** $\Pr(Z = z) \le C / M$ of Lemma 1.1 yields a genuine scaling gain $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge \frac{3}{2} r - O(1)$ (Theorem 2.1, beating the single-partner marginal $r - O(1)$ by $+\frac{1}{2} r$).
- Conversely, Theorem 2.2 shows that **1-step balance plus exact uniform $Z$-marginal** (with no fixed lower bound on $p_1$) is **sharp at coefficient $\frac{3}{2}$**, and that even adding the **aggregate** Lemma 1.1 bound with $p_1 \ge 1/12$ still fails to reach $2r - o(r)$ (coefficient $\frac{19}{12}$). However, the Theorem 2.2 travelling wave is not offered as a cut limit and does **not** satisfy **statewise** $3$-step escape.

### 2.1 Theorem 2.1 (Explicit 1-Step Test-Function Bound: $H_\infty \ge \frac{3}{2} r - O(1)$)

**Status:** `Paper proof` (unconditional).

For $(3, 1)$ and $(5, 1)$ under fair i.i.d. inputs ($R \in \{B, E^{(3)}, E^{(5)}\}$, arbitrary incoming states $s_n \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$), every $r \ge 4$ ($M = 2^{r - 2}$), and every $(x_0, z_0) \in (\mathbb{Z}/M\mathbb{Z})^2$,

```math
p(x_0, z_0) \le \frac{15}{M^{3/2}} = 120 \cdot 2^{-3r/2}, \qquad H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge H_{\infty, \nu_\infty}(U_{r, 1}, U_{r, 2}) \ge \frac{3}{2} r - \log_2 120 > \frac{3}{2} r - 6.91.
```

(For general $k_*$ with $Z_{k_*} \cap \mathcal{K} = \emptyset$, the same proof yields $p(x_0, z_0) \le O_{k_*}(M^{-3/2})$ and $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge \frac{3}{2} r - O_{a_1, c_1, a_2, c_2}(1)$.)

*Proof.* By translation invariance of the 1-step balance equation, assume $(x_0, z_0) = (0, 0)$. For $M = 4$ ($r = 4$), $15 / 4^{3/2} = 15/8 > 1$ is trivial, so assume $M \ge 8$ ($r \ge 5$). Fix any integer $1 \le K \le M/2 - 1$ and define $f : \mathbb{Z}/M\mathbb{Z} \to [0, 1)$ and $w : \mathbb{Z}/M\mathbb{Z} \to [0, 1]$ by

```math
f(x) := \frac{(x - 1) \bmod M}{M}, \qquad w(z) := \max\!\left(0,\; 1 - \frac{\|z\|_M}{K}\right), \qquad \|z\|_M := \min\bigl(z \bmod M,\; (-z) \bmod M\bigr).
```

Direct evaluation gives the exact discrete identities $\sum_z w(z) = K$, $f(x) - f(x + 1) = \mathbf{1}_{x = 0} - \frac{1}{M}$, and (since $K \le M/2 - 1$, so $+K \not\equiv -K \pmod M$) $2w(z) - w(z + 1) - w(z - 1) = \frac{2}{K}\mathbf{1}_{z = 0} - \frac{1}{K}(\mathbf{1}_{z = K} + \mathbf{1}_{z = -K})$. Substitute $\phi(x, z) := w(z) f(x)$ into the weak balance identity of §1.2:
1. $A_0(x, z) := \phi(x, z) - \phi(x + 1, z) = w(z)\mathbf{1}_{x = 0} - \frac{w(z)}{M} \ge \mathbf{1}_{(x, z) = (0, 0)} - \frac{w(z)}{M}$ for all $(x, z)$ (since $w(0) = 1$ and $w \ge 0$).
2. $A_1(x, z) := 2\phi(x, z) - \phi(x + 1, z + 1) - \phi(x, z - 1) = \bigl(2w(z) - w(z + 1) - w(z - 1)\bigr) f(x) + w(z + 1)\bigl(f(x) - f(x + 1)\bigr)$.
   - At $(x, z) = (0, 0)$: $A_1(0, 0) = \left(1 + \frac{1}{K}\right)\left(1 - \frac{1}{M}\right) = 1 - \frac{w(1)}{M} + \frac{M - 2}{K M} \ge 1 - \frac{w(1)}{M}$.
   - At $(x, z) \ne (0, 0)$: since $f(x) \in [0, 1)$ and $w(z + 1)\mathbf{1}_{x = 0} \ge 0$, $A_1(x, z) \ge -\frac{w(z + 1)}{M} - \frac{1}{K}(\mathbf{1}_{z = K} + \mathbf{1}_{z = -K})$.

Multiplying by $q_0(x, z), q_1(x, z) \ge 0$, summing over $(\mathbb{Z}/M\mathbb{Z})^2$, and using $\sum (q_0 A_0 + q_1 A_1) = 0$ yields

```math
p(0, 0) = q_0(0, 0) + q_1(0, 0) \le \frac{1}{M} \sum_z w(z) \pi_0(z) + \frac{1}{M} \sum_z w(z + 1) \pi_1(z) + \frac{1}{K}\bigl(\pi_1(K) + \pi_1(-K)\bigr).
```

Inserting Lemma 1.1 ($\pi_1(z) = p_1 / M$ and $\pi_0(z) \le 11 p_1 / M$) and $\sum_z w(z) = K$ gives $p(0, 0) \le p_1\left(\frac{12 K}{M^2} + \frac{2}{K M}\right) \le \frac{12 K}{M^2} + \frac{2}{K M}$. Choosing $K := \lceil \sqrt{M / 6} \rceil$ (which satisfies $1 \le K \le M/2 - 1$ for all $M \ge 8$) gives $p(0, 0) \le \frac{4\sqrt{6}}{M^{3/2}} + \frac{12}{M^2} \le \frac{4\sqrt{6} + 3\sqrt{2}}{M^{3/2}} < \frac{15}{M^{3/2}}$ (since $4\sqrt{6} < 10$ and $3\sqrt{2} < 5$). $\square$

### 2.2 Theorem 2.2 (Obstruction for 1-Step Balance with Uniform $Z$-Marginal: Explicit Linear-Ramp Travelling Wave)

**Status:** `Paper proof` + `Finite certificate` ([`verify.py`](verify.py) Check 3).

For every even $M \ge 16$ and every integer $2 \le L \le M/2$, set $s := \frac{1}{M(M + L^2 - 2L)}$, $U(y) := s(M - 1 - y)$ for $0 \le y \le M - 1$, and

```math
V(y) := \frac{1}{M} + \sum_{j = 1}^{L - 1} U\bigl((y + j) \bmod M\bigr) - \sum_{j = 0}^{L - 1} U\bigl((y - j) \bmod M\bigr) \qquad (0 \le y \le M - 1),
```

with total 1D profile $P(y) := U(y) + V(y)$. Define $q_0(x, z) := \frac{1}{M} V\bigl((x - L z) \bmod M\bigr)$ and $q_1(x, z) := \frac{1}{M} U\bigl((x - L z) \bmod M\bigr)$ on $(\mathbb{Z}/M\mathbb{Z})^2$, with $p := q_0 + q_1$, and write $Y := (X - L Z) \bmod M$ (so $\Pr(Y = y) = P(y)$). Then:

1. **Exact admissibility for 1-step balance with uniform $Z$-marginal:** $q_0 \ge 0$, $q_1 \ge 0$, $\sum_{x, z} p(x, z) = 1$, $(q_0, q_1)$ satisfies the exact 1-step 2D balance equation of §1.2 at every $(x, z) \in (\mathbb{Z}/M\mathbb{Z})^2$, **all three marginals $X_1$, $X_2$, and $Z = X_1 - X_2$ are exactly uniform** ($\frac{1}{M}$ on $\mathbb{Z}/M\mathbb{Z}$), $\pi_1(z) = p_1 / M$ is exactly constant with $p_1 := \sum_{y = 0}^{M - 1} U(y) = \frac{M - 1}{2(M + L^2 - 2L)}$, and the **aggregate** Lemma 1.1 bound $\Pr(Z = z) = \frac{1}{M} \le \frac{12 p_1}{M}$ holds whenever $p_1 \ge \frac{1}{12}$.
2. **Macroscopic concentration and linear entropy deficit:** Put $I_L := \{0, \dots, L - 2\} \cup \{M - L + 1, \dots, M - 1\}$ ($|I_L| = 2L - 2$). Then
   ```math
   \sum_{y \in I_L} P(y) = \sum_{y \in I_L} \bigl(V(y) + U(y)\bigr) \ge \frac{(L - 1)^2}{M + L^2 - 2L}.
   ```
   Consequently:
   - Choosing $L := \lfloor \sqrt{5 M} \rfloor$ ($\le M/2$ for every even $M \ge 16$) satisfies $p_1 > \frac{1}{12}$ strictly for every even $M \ge 16$ and $p_1 \to \frac{1}{12}$ from above as $M \to \infty$ (equality requires $(L - 1)^2 = 5(M - 1)$, which has no solution for powers of two $M \ge 8$ since $5(M - 1) \equiv 3 \pmod 8$), respecting both the aggregate Lemma 1.1 bound and $p_1 \ge \frac{1}{12}$ while giving $\sum_{y \in I_L} P(y) \to \frac{5}{6}$ and **$H(X_1, X_2) \le \frac{19}{12} \log_2 M + O(1) = \frac{19}{12} r + O(1)$**. This excludes full entropy $2r - o(r)$ under 1-step balance plus the aggregate $Z$-marginal bound with $p_1 \ge 1/12$ (without settling sharpness for that stronger class).
   - Choosing $L := \lfloor \sqrt{M \log_2 M} \rfloor$ gives $p_1 \to 0$, $\sum_{y \in I_L} P(y) = 1 - O(1/\log M)$, and **$H(X_1, X_2) \le \frac{3}{2} \log_2 M + O(\log \log M) = \frac{3}{2} r + O(\log r)$**, proving that **1-step balance with exact uniform $Z$-marginal (and no fixed lower bound on $p_1$)** is sharp at coefficient $\frac{3}{2}$, matching Theorem 2.1 up to $O(\log r)$.

*Proof.*
(1) Direct telescoping shows $V(y) - V(y - 1) = U(y + L - 1) + U(y - L) - 2 U(y)$ modulo $M$, which is identically the 1-step 2D balance equation for $q_0(x, z) = V(x - Lz)/M$, $q_1(x, z) = U(x - Lz)/M$. Evaluating the sums explicitly:
- For $L - 1 \le y \le M - L$ (no wraparound): $U(y + j) - U(y - j) = -2js$ ($1 \le j \le L - 1$), so $V(y) = \frac{1}{M} - s(L(L - 1) + M - 1 - y) = s(y - (L - 1)) \ge 0$, with minimum $V(L - 1) = 0$.
- For $0 \le y \le L - 2$ (backward wraparound on $j > y$, each adding $+sM$): $V(y) = s(y - L + 1) + s M(L - 1 - y) = s(M - 1)(L - 1 - y) \ge 0$.
- For $M - L + 1 \le y \le M - 1$ (forward wraparound on $y + j \ge M$, each adding $+sM$): $V(y) = s(y - L + 1) + s M(y + L - M) \ge s M(y + L - M) > 0$.

Summing $P(y) = V(y) + U(y)$ over $y \in \mathbb{Z}/M\mathbb{Z}$ gives $\sum_y P(y) = 1$ automatically (the $L - 1$ forward shifts cancel $L - 1$ of the $L$ backward shifts). As $x$ varies over $\mathbb{Z}/M\mathbb{Z}$ at fixed $z$, $x - Lz \bmod M$ visits every residue once, so $\pi_0(z) = (1 - p_1)/M$ and $\pi_1(z) = p_1/M$ are constant; summing the 2D balance equation over $x_2$ (resp. $x_1$) gives $p(x_1) = p(x_1 - 1)$ (resp. $p(x_2) = p(x_2 - 1)$), so the $X_1$- and $X_2$-marginals are also exactly $1/M$.

(2) Summing the formulas above over $I_L$: $\sum_{y = 0}^{L - 2} V(y) = s(M - 1)\frac{L(L - 1)}{2}$ and $\sum_{y = M - L + 1}^{M - 1} V(y) \ge s M \frac{L(L - 1)}{2}$, so $\sum_{y \in I_L} V(y) \ge s(M - \frac{1}{2}) L(L - 1) \ge \frac{(L - 1)^2}{M + L^2 - 2L}$. Writing $\theta := \sum_{y \in I_L} P(y)$, conditioning on the indicator $\mathbf{1}_{Y \in I_L}$ yields $H(Y) \le h_2(\theta) + \theta \log_2(2L - 2) + (1 - \theta)\log_2 M$. For $L = \lfloor \sqrt{5 M} \rfloor$, $(L - 1)^2 \le (\sqrt{5 M} - 1)^2 = 5M - 2\sqrt{5M} + 1 < 5(M - 1)$ for all $M \ge 2$, which rearranges identically to $p_1 = \frac{M - 1}{2(M + L^2 - 2L)} > \frac{1}{12}$. Since $(X, Z) \mapsto (Y, Z)$ is a bijection with $Y$ independent of uniform $Z$, $H(X_1, X_2) = H(X, Z) = \log_2 M + H(Y)$ gives both stated bounds immediately. $\square$

*Scope remark (non-realizability under statewise 3-step escape).* Neither ramp in Theorem 2.2 is offered as a cut limit, and neither satisfies **statewise** $3$-step escape. Indeed, for any stationary realization with $\Pr(\tau \le 2 \mid S) \ge \frac{1}{4}$ almost surely (as used in Lemma 1.1 for $(3, 1)$ & $(5, 1)$), conditioning further on the starting site $(X_0, Z_0) = (x, z)$ and stopping at the first disagreement $\tau$ — before which $Z$ stays fixed and $X$ advances by at most $1$ per step — yields the pointwise inequality

```math
\frac{1}{4} p(x, z) \le \sum_{t = 0}^{2} \sum_{j = 0}^{t} q_1(x + j, z).
```

At $M = 64, L = 16$, the ramp has $p_1 = \frac{7}{64} > \frac{1}{12}$ and passes the aggregate Lemma 1.1 bound, yet at any $(x, z)$ with $x - L z \equiv 61 \pmod{64}$ the left side is $\frac{880}{4} \frac{s}{M} = 220 \frac{s}{M}$ while the right side is $(2 + (2 + 1) + (2 + 1 + 0)) \frac{s}{M} = 8 \frac{s}{M}$ (verified in [`verify.py`](verify.py) Check 3).

---

## 3. Full Joint Slope Entropy ($2r - O(1)$) for Fair Inputs via $k_*$-Step Parabolic ABP and Gambler's Ruin

Why did the linear-ramp travelling wave of Theorem 2.2 exist? Because 1-step balance together with only the *aggregate* $Z$-marginal bound permits $q_1 / p \asymp 1/L$ across the strip $I_L$ (with $q_1 = 0$ at $y = M - 1$), violating statewise $3$-step escape. In the actual coupled dynamics, $Z_{k_*} \cap \mathcal{K} = \emptyset$ does not impose a deterministic deadline on $D = 0$ (for example, from $(0, 1, 0, 1)$ the word $0^k$ keeps both intercepts zero and $D_t = 0$ for all $t < k$), but it guarantees a uniform **positive escape probability** $\Pr(\tau \le k_* - 1 \mid S) \ge 2^{-(k_* - 1)}$ from **every** state $S \in \mathcal{K}$. Passing to the $k_*$-step iterate $\Phi_{1,2}^{k_*}$ converts this statewise escape into a **uniformly parabolic** jump system ($\Pr(\Delta Z \ge 1 \mid S), \Pr(\Delta Z \le -1 \mid S) \ge 2^{-k_*}$ everywhere), for which an elementary discrete parabolic ABP inequality plus martingale Gambler's Ruin proves $\|p\|_{L^2} \le C_{k_*} / M$ and hence full joint slope entropy $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge 2r - O_{k_*}(1)$.

### 3.1 Lemma 3.1 (Marginalized $k_*$-Step Jump Kernel and Uniform Parabolic Invariants)

**Status:** `Paper proof` + `Finite certificate` ([`verify.py`](verify.py) Check 2).

Let $(a_1, c_1), (a_2, c_2)$ be odd integers with $|a_1|, |a_2| \ge 3$, $\mathcal{K}$ as in §1.1, and $k_* \ge 2$ such that $Z_{k_*} \cap \mathcal{K} = \emptyset$ ($k_* = 3$ for $(3, 1)$ & $(5, 1)$). Let $\Omega_{k_*} \subseteq \bigl((\mathbb{Z}/2^{k_*}\mathbb{Z}) \times (\mathbb{Z}/2^{k_*}\mathbb{Z})^\times\bigr)^2$ be the finite set of mod-$2^{k_*}$ residues of states in $\mathcal{K}$ ($|\Omega_3| = 1,024$ for $(3, 1)$ & $(5, 1)$). For each $\bar{\omega} \in \Omega_{k_*}$, let $\mu_{\bar{\omega}}$ be the distribution of $(\Delta X, \Delta Z) := \bigl(J_{k_*, 1}(B_{0:k_*}),\; J_{k_*, 1}(B_{0:k_*}) - J_{k_*, 2}(B_{0:k_*})\bigr)$ under $B_{0:k_*} \sim \mathrm{Unif}(\{0, 1\}^{k_*})$. Then:

1. **Universal jump invariants across all $\bar{\omega} \in \Omega_{k_*}$:**
   - $\Delta X \in \{0, 1, \dots, k_*\}$ and $\Pr_{\mu_{\bar{\omega}}}(\Delta X \ge 1) = 1 - 2^{-k_*}$ ($\frac{7}{8}$ for $k_* = 3$).
   - $|\Delta Z| \le k_*$ and $\mathbb{E}_{\mu_{\bar{\omega}}}[\Delta Z] = 0$ identically (exact martingale increment in $Z$).
   - $\Pr_{\mu_{\bar{\omega}}}(\Delta Z \ge 1) \ge 2^{-k_*}$ and $\Pr_{\mu_{\bar{\omega}}}(\Delta Z \le -1) \ge 2^{-k_*}$ ($\ge \frac{1}{8}$ for $k_* = 3$).
2. **Marginalized mimicking Markov kernel on $\mathbb{Z}^2$:** Given any fair cut limit $\nu_\infty$ as in §1.1 and $M = 2^{r - h + 1}$, write $q_{\bar{\omega}}(x, z) := \Pr_{\nu_\infty}(X = x, Z = z, [S]_{2^{k_*}} = \bar{\omega})$ so $p(x, z) = \sum_{\bar{\omega} \in \Omega_{k_*}} q_{\bar{\omega}}(x, z)$ on $(\mathbb{Z}/M\mathbb{Z})^2$, extended $M$-periodically to $\mathbb{Z}^2$ (for $p(x, z) > 0$, $q_{\bar{\omega}}(x, z)$ is automatically supported on mod-$2^{k_*}$ slope-compatible residues). Fix one reference state $\bar{\omega}_* \in \Omega_{k_*}$, set $\lambda_{\bar{\omega}}(x, z) := q_{\bar{\omega}}(x, z) / p(x, z)$ when $p(x, z) > 0$ and $\mathbf{1}_{\bar{\omega} = \bar{\omega}_*}$ when $p(x, z) = 0$ (zero-mass sites do not contribute to $\sum p (L u)$), and define the $M$-periodic Markov kernel on $\mathbb{Z}^2$:
   ```math
   P\bigl((x, z) \to (x + \Delta x, z + \Delta z)\bigr) := \sum_{\bar{\omega} \in \Omega_{k_*}} \lambda_{\bar{\omega}}(x \bmod M,\; z \bmod M)\, \mu_{\bar{\omega}}(\Delta x, \Delta z).
   ```
   Then at **every** $(x, z) \in \mathbb{Z}^2$, $P((x, z) \to \cdot)$ inherits all three jump invariants of (1), and for every finitely supported function $u : \mathbb{Z}^2 \to \mathbb{R}$, writing $(L u)(x, z) := u(x, z) - (P u)(x, z)$,
   ```math
   \sum_{(x, z) \in \mathbb{Z}^2} p(x, z)\, (L u)(x, z) = 0.
   ```

*Proof.*
(1) For fixed $\bar{\omega} \in \Omega_{k_*}$, both $w \mapsto E^{(1)}_{0:k_*}(w)$ and $w \mapsto E^{(2)}_{0:k_*}(w)$ are bijections on $\{0, 1\}^{k_*}$, so $J_{k_*, 1}(w)$ and $J_{k_*, 2}(w)$ each follow $\mathrm{Bin}(k_*, 1/2)$: exactly one word has $J_{k_*, 1}(w) = 0$ (giving $\Pr(\Delta X \ge 1) = 1 - 2^{-k_*}$), and $\mathbb{E}[\Delta Z] = \frac{k_*}{2} - \frac{k_*}{2} = 0$. If $\Delta Z(w) \le 0$ for all $w \in \{0, 1\}^{k_*}$, then $\sum_w \Delta Z(w) = 0$ forces $J_{k_*, 1}(w) = J_{k_*, 2}(w)$ for all $w$, placing $\bar{\omega} \in Z_{k_*}$, contradicting $Z_{k_*} \cap \mathcal{K} = \emptyset$. Thus $\Pr(\Delta Z \ge 1) \ge 2^{-k_*}$, and symmetrically $\Pr(\Delta Z \le -1) \ge 2^{-k_*}$.

(2) Because $P((x, z) \to \cdot)$ is a convex combination of $\{\mu_{\bar{\omega}}\}$, (1) holds pointwise at every $(x, z) \in \mathbb{Z}^2$. For finitely supported $u : \mathbb{Z}^2 \to \mathbb{R}$, re-indexing $(x', z') = (x + \Delta x, z + \Delta z)$ in the finite sum gives

```math
\sum_{(x, z) \in \mathbb{Z}^2} p(x, z) (P u)(x, z) = \sum_{(x', z') \in \mathbb{Z}^2} u(x', z') \sum_{\Delta x, \Delta z} \sum_{\bar{\omega} \in \Omega_{k_*}} q_{\bar{\omega}}\bigl((x' - \Delta x) \bmod M,\; (z' - \Delta z) \bmod M\bigr)\, \mu_{\bar{\omega}}(\Delta x, \Delta z).
```

By Fact 1.1 and $\Phi_{1,2}^{k_*}$-invariance of $\nu_\infty$, the inner double sum equals $\Pr_{\nu_\infty}(X_{k_*} \equiv x' \bmod M,\; Z_{k_*} \equiv z' \bmod M) = p(x' \bmod M, z' \bmod M) = p(x', z')$. Subtracting from $\sum p u$ gives $\sum p (L u) = 0$. $\square$

### 3.2 Lemma 3.2 (Self-Contained Discrete Parabolic ABP Inequality)

**Status:** `Paper proof` (unconditional, purely discrete convex geometry).

Fix integers $M \ge 1$, $L \ge 2 k_*$, $x_0 \in \mathbb{Z}$, and $z_0 \in \mathbb{Z}$. Put $z_{\min} := z_0 - L + k_*$, $z_{\max} := z_0 + 2L - k_* - 1$, $D := \{z_{\min} - k_*, \dots, z_{\max} + k_*\} = \{z_0 - L, \dots, z_0 + 2L - 1\}$ (width $3L - 1$), and

```math
Q_{\mathrm{int}} := \{x_0, \dots, x_0 + M - 1\} \times \{z_{\min}, \dots, z_{\max}\}.
```

Let $P$ be any Markov kernel on $\mathbb{Z}^2$ satisfying Lemma 3.1(1) at every $(x, z) \in \mathbb{Z}^2$, let $(X_n, Z_n)_{n \ge 0}$ be the Markov chain with kernel $P$, and let $\tau := \inf\{n \ge 0 : (X_n, Z_n) \notin Q_{\mathrm{int}}\}$. For any $g : Q_{\mathrm{int}} \to \mathbb{R}_{\ge 0}$, define the killed Green potential $u(x, z) := \mathbb{E}_{(x, z)}\!\left[\sum_{n = 0}^{\tau - 1} g(X_n, Z_n)\right]$ (setting $u(x, z) := 0$ outside $Q_{\mathrm{int}}$). Then $u$ is finite, nonnegative, satisfies $(L u)(x, z) = g(x, z)$ on $Q_{\mathrm{int}}$ and $(L u)(x, z) = -(P u)(x, z) \le 0$ outside $Q_{\mathrm{int}}$, and obeys the exact discrete parabolic ABP bound

```math
M^* := \max_{(x, z) \in Q_{\mathrm{int}}} u(x, z) \le \sqrt{\frac{3 \cdot 2^{k_* - 1}}{1 - 2^{-k_*}} L} \, \|g\|_{L^2(Q_{\mathrm{int}})} \qquad \left(= \sqrt{\frac{96}{7} L}\, \|g\|_{L^2(Q_{\mathrm{int}})} \text{ for } k_* = 3\right).
```

*Proof.* Since $X_n$ is nondecreasing and $\Pr(\Delta X \ge 1) = 1 - 2^{-k_*} > 0$ at every step, $\Pr(\tau > n)$ decays exponentially in $n$, so $\mathbb{E}_{(x, z)}[\tau] < \infty$, $u$ is finite, and $u = g + P u$ on $Q_{\mathrm{int}}$. If $M^* = 0$ the bound is trivial; assume $M^* = u(x_*, z_*) > 0$ at some $(x_*, z_*) \in Q_{\mathrm{int}}$.

1. **Supporting-line cone and exact area lower bound:** Define $\mathcal{C} := \{(\beta, \alpha) \in \mathbb{R}^2 : \alpha + \beta z_* < M^* \text{ and } \alpha + \beta z \ge 0\;\forall z \in D\}$. Writing $a := z_0 - L$ and $b := z_0 + 2L - 1$ ($b - a = 3L - 1 < 3L$) and changing variables $(\beta, \alpha) \mapsto (\beta, h) := (\beta, \alpha + \beta z_*)$ (unit Jacobian), $(\beta, h) \in \mathcal{C}$ iff $0 \le h < M^*$ and $-\frac{h}{b - z_*} \le \beta \le \frac{h}{z_* - a}$ (in particular $(\beta, h) = (0, 0) \in \mathcal{C}$). By AM–GM on $(z_* - a)(b - z_*) \le (b - a)^2 / 4$,
   ```math
   \mathrm{Area}(\mathcal{C}) = \int_0^{M^*} h \left(\frac{1}{z_* - a} + \frac{1}{b - z_*}\right) dh = \frac{(M^*)^2}{2}\frac{b - a}{(z_* - a)(b - z_*)} \ge \frac{2 (M^*)^2}{b - a} > \frac{2 (M^*)^2}{3 L}.
   ```
2. **Disjoint decomposition of $\mathcal{C}$:** For each $(x, z) \in Q_{\mathrm{int}}$, define the supporting-plane region
   ```math
   \chi(x, z) := \Bigl\{(\beta, \alpha) \in \mathbb{R}^2 : \text{(i) } \alpha + \beta z' \ge u(x', z')\;\forall x' > x, \forall z' \in D;\; \text{(ii) } u(x, z) - \beta z > u(x, z') - \beta z'\;\forall z' \in D \setminus \{z\};\; \text{(iii) } \alpha + \beta z < u(x, z)\Bigr\}.
   ```
   - *Pairwise disjointness:* If $(\beta, \alpha) \in \chi(x_1, z_1) \cap \chi(x_2, z_2)$ with $x_1 < x_2$, then (i) for $(x_1, z_1)$ contradicts (iii) for $(x_2, z_2)$; if $x_1 = x_2$ and $z_1 \ne z_2$, then (ii) for $(x_1, z_1)$ and $(x_2, z_2)$ contradict each other.
   - *Almost-everywhere covering of $\mathcal{C}$:* Let $(\beta, \alpha) \in \mathcal{C}$ avoid the finite set of tie slopes $\{(u(x, z_1) - u(x, z_2))/(z_1 - z_2) : x \in [x_0, x_0 + M),\; z_1 \ne z_2 \in D\}$ (measure zero). The set $S(\beta, \alpha) := \{(x, z) \in Q_{\mathrm{int}} : u(x, z) > \alpha + \beta z\}$ contains $(x_*, z_*)$ and is finite. Let $\bar{x} := \max\{x : \exists z,\; (x, z) \in S(\beta, \alpha)\}$ and let $\bar{z} \in D$ be the unique maximizer of $z' \mapsto u(\bar{x}, z') - \beta z'$ over $D$. For any $x' > \bar{x}$ and $z' \in D$, either $(x', z') \in Q_{\mathrm{int}} \setminus S(\beta, \alpha)$ or $u(x', z') = 0 \le \alpha + \beta z'$, proving (i). Moreover $u(\bar{x}, \bar{z}) - \beta \bar{z} > \alpha$, proving (iii), and forcing $u(\bar{x}, \bar{z}) > 0$ (hence $\bar{z} \in [z_{\min}, z_{\max}]$ and $(\bar{x}, \bar{z}) \in Q_{\mathrm{int}}$). Uniqueness of $\bar{z}$ gives (ii), so $(\beta, \alpha) \in \chi(\bar{x}, \bar{z})$.
3. **Exact area upper bound on $\chi(x, z)$:** Fix $(x, z) \in Q_{\mathrm{int}}$ with $\chi(x, z) \ne \emptyset$. For every $(\beta, \alpha) \in \chi(x, z)$ and every jump $(\Delta x, \Delta z)$ in the support of $P((x, z) \to \cdot)$, we have $\Delta x \ge 0$ and $z + \Delta z \in D$, so the quantity $G(\Delta x, \Delta z; \beta) := u(x, z) + \beta \Delta z - u(x + \Delta x, z + \Delta z)$ satisfies $G \ge 0$ everywhere (by $G = 0$ if $\Delta x = \Delta z = 0$; by (ii) if $\Delta x = 0, \Delta z \ne 0$; and by (iii)+(i) if $\Delta x \ge 1$). Because $\mathbb{E}_P[\Delta z] = 0$, $\mathbb{E}_P[G(\Delta x, \Delta z; \beta)] = (L u)(x, z) = g(x, z)$.
   - *Slice height $\Delta \alpha(\beta)$:* By (iii) and (i), for every jump with $\Delta x \ge 1$, $\alpha \in [u(x + \Delta x, z + \Delta z) - \beta(z + \Delta z),\; u(x, z) - \beta z)$, so $\Delta \alpha(\beta) \le G(\Delta x, \Delta z; \beta)$. Averaging over $P$ using $\Pr_P(\Delta x \ge 1) = 1 - 2^{-k_*}$ gives $(1 - 2^{-k_*}) \Delta \alpha(\beta) \le \mathbb{E}_P[G(\cdot; \beta)] = g(x, z)$.
   - *Slope width $\beta_{\sup} - \beta_{\inf}$:* Setting $\beta_{\inf} := \inf\{\beta : \exists \alpha, (\beta, \alpha) \in \chi(x, z)\}$ and $\beta_{\sup} := \sup\{\beta : \exists \alpha, (\beta, \alpha) \in \chi(x, z)\}$ (both finite since $z \pm 1 \in D$ in (ii)), continuity gives $G(\cdot; \beta_{\inf}) \ge 0$ and $G(\cdot; \beta_{\sup}) \ge 0$. For every jump with $\Delta z \ge 1$, $(\beta_{\sup} - \beta_{\inf}) \le (\beta_{\sup} - \beta_{\inf}) \Delta z = G(\Delta x, \Delta z; \beta_{\sup}) - G(\Delta x, \Delta z; \beta_{\inf}) \le G(\Delta x, \Delta z; \beta_{\sup})$. Averaging over $P$ using $\Pr_P(\Delta z \ge 1) \ge 2^{-k_*}$ gives $2^{-k_*}(\beta_{\sup} - \beta_{\inf}) \le g(x, z)$.
   - Multiplying yields $\mathrm{Area}(\chi(x, z)) = \int_{\beta_{\inf}}^{\beta_{\sup}} \Delta \alpha(\beta)\, d\beta \le \frac{2^{k_*}}{1 - 2^{-k_*}} g(x, z)^2$.

Summing $\mathrm{Area}(\chi(x, z))$ over $(x, z) \in Q_{\mathrm{int}}$ and comparing with $\mathrm{Area}(\mathcal{C}) > \frac{2 (M^*)^2}{3 L}$ completes the proof. $\square$

### 3.3 Lemma 3.3 (Martingale Gambler's Ruin on the Top and Bottom Incoming Boundary Faces)

**Status:** `Paper proof` (unconditional).

In the setting of Lemma 3.2, let $Q_0 := \{x_0, \dots, x_0 + M - 1\} \times \{z_0, \dots, z_0 + L - 1\} \subset Q_{\mathrm{int}}$ and suppose $g = f \cdot \mathbf{1}_{Q_0}$ ($f \ge 0$). Then for every point $(x, z)$ on the bottom incoming face $x \in [x_0, x_0 + M - 1]$, $z \in \{z_{\min} - k_*, \dots, z_{\min} - 1\}$ or the top incoming face $x \in [x_0, x_0 + M - 1]$, $z \in \{z_{\max} + 1, \dots, z_{\max} + k_*\}$,

```math
(P u)(x, z) \le \frac{2 k_* - 1}{L} M^* \qquad \left(= \frac{5}{L} M^* \text{ for } k_* = 3\right).
```

*Proof.* Consider the bottom face (the top face follows by symmetry $z \mapsto -z$). After one $P$-step from $(x, z)$ ($z \le z_{\min} - 1$), any point $(x_1, z_1)$ landing inside $Q_{\mathrm{int}}$ satisfies $z_1 \in \{z_{\min}, \dots, z_{\min} + k_* - 1\}$ (since $\Delta z \le k_*$). Because $L \ge 2 k_*$, we have $z_1 \le z_{\min} + k_* - 1 = z_0 - L + 2 k_* - 1 \le z_0 - 1 < z_0$, and since $|\Delta z| \le k_* < L$, the chain cannot jump across $[z_0, z_0 + L - 1]$ in a single step. Let $\sigma := \inf\{n \ge 0 : (X_n, Z_n) \notin Q_{\mathrm{int}} \text{ or } (X_n, Z_n) \in Q_0\} \le \tau$. Before time $\sigma$, $g(X_n, Z_n) = 0$; at time $\sigma$, if $(X_\sigma, Z_\sigma) \in Q_0$ then the strong Markov property gives $\mathbb{E}[\sum_{n = \sigma}^{\tau - 1} g(X_n, Z_n) \mid \mathcal{F}_\sigma] = u(X_\sigma, Z_\sigma) \le M^*$, whereas if $(X_\sigma, Z_\sigma) \notin Q_0$ the remaining sum is $0$. Thus $u(x_1, z_1) \le q M^*$ where $q := \Pr_{(x_1, z_1)}((X_\sigma, Z_\sigma) \in Q_0)$.

By Lemma 3.1(1), $(Z_{n \wedge \sigma})_{n \ge 0}$ is a bounded martingale with $\mathbb{E}[\sigma] < \infty$. At time $\sigma$, on $\{(X_\sigma, Z_\sigma) \in Q_0\}$ we have $Z_\sigma \ge z_0$, while on the complement we have $Z_\sigma \ge z_{\min} - k_*$. Optional stopping gives

```math
z_1 = \mathbb{E}_{(x_1, z_1)}[Z_\sigma] \ge q z_0 + (1 - q)(z_{\min} - k_*) = (z_{\min} - k_*) + q L,
```

since $z_0 - (z_{\min} - k_*) = L$. Therefore $q \le \frac{z_1 - (z_{\min} - k_*)}{L} \le \frac{2 k_* - 1}{L}$. Averaging $u(x_1, z_1) \le \frac{2 k_* - 1}{L} M^*$ over the first $P$-step yields $(P u)(x, z) \le \frac{2 k_* - 1}{L} M^*$. $\square$

### 3.4 Theorem 3.4 (Unconditional Full Joint Slope Entropy $\mathrm{Hyp}_{\mathrm{ent}}$ for Fair I.I.D. Inputs)

**Status:** `Paper proof` (unconditional).

Let $(a_1, c_1), (a_2, c_2)$ be odd integers with $|a_1|, |a_2| \ge 3$, with either $a_1 \ne a_2$ ($\mathcal{K} := (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$) or $a_1 = a_2 = a$ and $(m_2 m_1^{-1})(c_2 c_1^{-1})^{-1} \notin \overline{\langle a \rangle}$ ($\mathcal{K} := \mathcal{K}_{\mathrm{coset}}(m_1, m_2)$). Then for **every** $\Phi_{1,2}$-invariant weak* random-cut limit $\nu_\infty$ of fair i.i.d. inputs $R^{(n)} \sim \mathrm{Unif}(\{0, 1\}^{N_n})$ in any direction $R \in \{B, E^{(1)}, E^{(2)}\}$ from arbitrary deterministic incoming states $s_n \in \mathcal{K}$, the mod-$2^r$ slope pair $(U_{r, 1}, U_{r, 2})$ satisfies

```math
\|p\|_{L^2((\mathbb{Z}/M\mathbb{Z})^2)} \le \frac{C(k_*)}{M}, \qquad H_{\nu_\infty}\bigl(U_{r, 1}, U_{r, 2}\bigr) \ge H_{2, \nu_\infty}(X_1, X_2) \ge 2 r - O_{a_1, c_1, a_2, c_2}(1) \qquad (r \to \infty).
```

Concretely, for $(a_1, c_1) = (3, 1)$ and $(a_2, c_2) = (5, 1)$ ($h = 3$, $k_* = 3$, $M = 2^{r - 2}$), for **every** $r \ge 4$,

```math
\|p\|_{L^2((\mathbb{Z}/2^{r-2}\mathbb{Z})^2)} \le \frac{2^{11}}{2^{r - 2}}, \qquad H_{\nu_\infty}\bigl(U_{r, 1}, U_{r, 2}\bigr) \ge 2 r - 26.
```

*Proof.* Let $f : (\mathbb{Z}/M\mathbb{Z})^2 \to \mathbb{R}_{\ge 0}$ be arbitrary, lifted $M$-periodically to $\mathbb{Z}^2$. Take $r$ large enough that $M = 2^{r - h + 1} \ge 16 k_*^2$ (for $(3, 1)$ & $(5, 1)$, $M = 2^{r - 2} \ge 144$ holds for all $r \ge 10$, while for $4 \le r \le 9$ — indeed through $r = 13$, where $M \le 2^{11}$ — the trivial bounds $\|p\|_{L^2} \le \|p\|_{L^1} = 1 \le 2^{11}/M$ and $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge H_2(p) \ge 0 \ge 2r - 26$ hold directly without constructing boxes), and choose the power of $2$ strip width $L := 2^{\lfloor \frac{1}{2}\log_2 M \rfloor + 1}$ (for $(3, 1)$ & $(5, 1)$ with $r \ge 10$, $L \mid M$, $L \ge 32 \ge 2 k_*$, and $\sqrt{2 M} \le L \le 2\sqrt{M}$; for general $k_*$ with $M \ge 16 k_*^2$, take $L := 2^{\lfloor \frac{1}{2}\log_2 M \rfloor} \in [\sqrt{M/2}, \sqrt{M}]$ dividing $M$ with $L \ge 2 k_*$). Partition $\mathbb{Z}/M\mathbb{Z}$ into $K := M / L$ disjoint intervals $I_j := \{j L, \dots, (j + 1) L - 1\}$ ($0 \le j < K$) and write $Q_0^{(j)} := (\mathbb{Z}/M\mathbb{Z}) \times I_j$.

Fix $j \in \{0, \dots, K - 1\}$ and any shift $x_0 \in \{0, \dots, M - 1\}$. Form $Q_0(x_0, j) = \{x_0, \dots, x_0 + M - 1\} \times I_j$ and $Q_{\mathrm{int}}(x_0, j)$ with $z_0 = j L$, and let $u = u_{x_0, j}$ be the killed Green potential of $g = f \cdot \mathbf{1}_{Q_0(x_0, j)}$ from Lemma 3.2. By Lemma 3.1(2), $\sum_{(x, z) \in \mathbb{Z}^2} p(x, z) (L u)(x, z) = 0$. Splitting $\mathbb{Z}^2$ into $Q_{\mathrm{int}}(x_0, j)$ (where $L u = f \mathbf{1}_{Q_0(x_0, j)}$) and its complement (where $L u = -P u \le 0$, supported only on the incoming boundary $\partial_- Q_{\mathrm{int}}(x_0, j)$) gives

```math
\sum_{(x, z) \in Q_0^{(j)}} p(x, z) f(x, z) = \sum_{(x, z) \in \partial_- Q_{\mathrm{int}}(x_0, j)} p(x, z)\, (P u)(x, z).
```

Because $\Delta x \in \{0, \dots, k_*\}$ and $|\Delta z| \le k_*$, $\partial_- Q_{\mathrm{int}}(x_0, j)$ decomposes disjointly into:
1. The **left face** $\{x_0 - k_*, \dots, x_0 - 1\} \times \{jL - L, \dots, jL + 2L - 1\}$, where $(P u)(x, z) \le M^*$;
2. The **top and bottom faces** $\{x_0, \dots, x_0 + M - 1\} \times B_j$ ($|B_j| = 2 k_*$ rows of $z$), where Lemma 3.3 gives $(P u)(x, z) \le \frac{2 k_* - 1}{L} M^*$.

Writing $C_{\mathrm{ABP}}(k_*) := \sqrt{\frac{3 \cdot 2^{k_* - 1}}{1 - 2^{-k_*}}}$, Lemma 3.2 bounds $M^* \le C_{\mathrm{ABP}}(k_*) \sqrt{L} \|f\|_{L^2(Q_0^{(j)})}$ uniformly in $x_0$. By Lemma 1.1, the top/bottom face $p$-mass is $\sum_{z \in B_j} \Pr(Z = z) \le 2 k_* \cdot \frac{k_* 2^{k_* - 1}}{M} = \frac{k_*^2 2^{k_*}}{M}$, independent of $x_0$. Averaging the resulting inequality over all $x_0 \in \{0, \dots, M - 1\}$ averages the left-face $p$-mass to

```math
\frac{1}{M} \sum_{x_0 = 0}^{M - 1} \sum_{x = x_0 - k_*}^{x_0 - 1} \sum_{z = jL - L}^{jL + 2L - 1} p(x, z) = \frac{k_*}{M} \sum_{z = jL - L}^{jL + 2L - 1} \Pr(Z = z \bmod M) \le \frac{k_*}{M} \cdot (3 L) \cdot \frac{k_* 2^{k_* - 1}}{M} = \frac{3 k_*^2 2^{k_* - 1} L}{M^2}.
```

Hence, for every $j \in \{0, \dots, K - 1\}$,

```math
\sum_{(x, z) \in Q_0^{(j)}} p(x, z) f(x, z) \le C_{\mathrm{ABP}}(k_*) \sqrt{L} \left(\frac{3 k_*^2 2^{k_* - 1} L}{M^2} + \frac{(2 k_* - 1) k_*^2 2^{k_*}}{M L}\right) \|f\|_{L^2(Q_0^{(j)})}.
```

Summing over $j = 0, \dots, K - 1$ and applying Cauchy–Schwarz ($\sum_{j=0}^{K-1} \|f\|_{L^2(Q_0^{(j)})} \le \sqrt{M / L}\, \|f\|_{L^2}$ — cancelling $\sqrt{L}$!) yields

```math
\sum_{(x, z) \in (\mathbb{Z}/M\mathbb{Z})^2} p(x, z) f(x, z) \le C_{\mathrm{ABP}}(k_*) \left(\frac{3 k_*^2 2^{k_* - 1} L}{M^{3/2}} + \frac{(2 k_* - 1) k_*^2 2^{k_*}}{L \sqrt{M}}\right) \|f\|_{L^2}.
```

Since $L \asymp \sqrt{M}$, the parenthesized expression is bounded by $C'(k_*) / M$. Putting $f := p$ yields $\|p\|_{L^2}^2 \le \frac{C(k_*)}{M} \|p\|_{L^2}$, so $\|p\|_{L^2}^2 \le C(k_*)^2 / M^2$. By Jensen's inequality on $\log_2$,

```math
H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge H_{\nu_\infty}(X_1, X_2) \ge H_2(p) = -\log_2 \|p\|_{L^2}^2 \ge 2 \log_2 M - 2 \log_2 C(k_*) = 2r - 2(h - 1) - 2\log_2 C(k_*).
```

For $(3, 1)$ & $(5, 1)$ ($k_* = 3$, $h = 3$, $\sqrt{2 M} \le L \le 2\sqrt{M}$ for $r \ge 10$): $3 k_*^2 2^{k_*-1} = 108$, $(2k_* - 1) k_*^2 2^{k_*} = 360$, so $\frac{108 L}{M^{3/2}} + \frac{360}{L \sqrt{M}} \le \frac{216 + 180\sqrt{2}}{M} < \frac{471}{M}$ (since $180^2 \cdot 2 = 64800 < 255^2$), $C_{\mathrm{ABP}}(3) = \sqrt{96/7} < \frac{15}{4}$ (since $96 \cdot 16 = 1536 < 1575 = 7 \cdot 225$), and $471 \cdot \frac{15}{4} = \frac{7065}{4} < 2048 = 2^{11}$. Thus $C(3) < 2^{11}$, giving $\|p\|_{L^2} \le 2^{11}/2^{r - 2}$ and $H_{\nu_\infty}(U_{r, 1}, U_{r, 2}) \ge 2(r - 2) - 22 = 2r - 26$ for all $r \ge 10$, while the trivial bounds $\|p\|_{L^2} \le 1 \le 2^{11}/2^{r - 2}$ and $H_2(p) \ge 0 \ge 2r - 26$ cover $4 \le r \le 9$ (in fact through $r = 13$). $\square$

### 3.5 Corollary 3.5 (Unconditional All-Width Joint Concentration and Base-$4$/$8$ Normality for Fair Inputs)

**Status:** `Paper proof` (unconditional — promotes Regime 1 of Phase 92 Theorems 2.1 & 3.2 and Corollary 2.7 from `Conditional` to `Paper proof`).

Under the hypotheses of Theorem 3.4, for every width $\ell \ge 1$ and tolerance $\varepsilon > 0$, there exist constants $b = b(a_1, c_1, a_2, c_2, \ell, \varepsilon) > 0$ and $N_0 = N_0(a_1, c_1, a_2, c_2, \ell, \varepsilon) \ge \ell$ such that for every $N \ge N_0$, every direction $R \in \{B, E^{(1)}, E^{(2)}\}$, every predetermined random incoming state $S_0 \in \mathcal{K}$, and fair i.i.d. $R^N \sim \mathrm{Unif}(\{0, 1\}^N)$ independent of $S_0$,

```math
\Pr\Bigl(\mathcal{B}_{N, \ell, \varepsilon}^{(a_1, a_2)}(S_0; R)\Bigr) \le e^{-b N}.
```

In particular, for $(a_1, c_1) = (3, 1)$, $(a_2, c_2) = (5, 1)$, every incoming state $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ (including $(0, 1, 0, 1)$), and infinite fair $B \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$ independent of $S_0$:
1. $(E^{(3)}, E^{(5)})$ is almost surely **base-$4$ normal** and $(B, E^{(3)}, E^{(5)})$ is almost surely **base-$8$ normal**;
2. Every fair cut limit $\nu_\infty$ satisfies exact product joining rigidity $\mathrm{proj}_{(R, W^{(1)}, W^{(2)})}(\nu_\infty) = \mathrm{Ber}(1/2)^{\mathbb{N}} \otimes \mathrm{Ber}(1/2)^{\mathbb{N}} \otimes \mathrm{Ber}(1/2)^{\mathbb{N}}$;
3. For every fixed integer lag $\tau \in \mathbb{Z}$, $(E^{(3)}, \mathsf{s}^\tau E^{(5)})$ (or $(\mathsf{s}^{|\tau|} E^{(3)}, E^{(5)})$ when $\tau < 0$) is almost surely base-$4$ normal with exponential concentration, and every nonzero $\mathbb{F}_2$-linear window combination $\langle \alpha_0, B_{i:i+\ell} \rangle \oplus \langle \beta, E^{(3)}_{i:i+\ell} \rangle \oplus \langle \gamma, E^{(5)}_{i:i+\ell} \rangle$ with $(\beta, \gamma) \ne (0^\ell, 0^\ell)$ has asymptotic frequency $1/2$.

*Proof.* The fair i.i.d. class $\mathcal{A}_{\mathrm{fair}} = \{\mathrm{Unif}(\{0, 1\}^N)\}$ is closed under past-conditioning and satisfies $\Pr(R_i = b' \mid S_0, R_{-i}) = 1/2$ a.s. Theorem 3.4 verifies Premise $\mathrm{Hyp}_{\mathrm{ent}}$ for $\mathcal{A}_{\mathrm{fair}}$ on $\mathcal{K}$ in all three directions. Applying Phase 92 Proposition 2.4(3), Lemma 2.5, Lemma 2.6, Corollary 2.7, and Theorem 3.2(1b, 2b) (all proved unconditionally modulo $\mathrm{Hyp}_{\mathrm{ent}}$) yields every conclusion immediately. $\square$

---

## 4. Sharp Obstruction for Biased Bits ($\alpha < 1/2$) and Exact First Missing Premise

Why does Theorem 3.4 not extend immediately to independent biased bits $B_i \sim \mathrm{Ber}(p_i)$ ($p_i \in [\alpha, 1 - \alpha]$, $\alpha < 1/2$, needed for [`Editing.md`](../../phase92/Partners/Editing.md) Theorem 1.1(2)) or to the general two-sided class $\mathcal{A}_\alpha$?

At $B_0 \sim \mathrm{Ber}(\alpha)$ ($\alpha \in (0, 1/2)$), the four state-conditioned single-step drift vectors $\mathbb{E}[(E^{(1)}_0, E^{(2)}_0) \mid (C_1, C_2) \bmod 2]$ are $(\alpha, \alpha)$, $(1 - \alpha, 1 - \alpha)$, $(1 - \alpha, \alpha)$, and $(\alpha, 1 - \alpha)$ — the four vertices of a non-degenerate square of side $1 - 2\alpha > 0$. Consequently, **no** nonzero linear functional $c_1 X_1 + c_2 X_2$ has constant drift across $(C_1, C_2) \bmod 2$: in particular, $\mathbb{E}[\Delta Z \mid (C_1, C_2) \equiv (1, 0)] = +(1 - 2\alpha) > 0$ while $\mathbb{E}[\Delta Z \mid (C_1, C_2) \equiv (0, 1)] = -(1 - 2\alpha) < 0$. This is not merely a technical artifact of our proof, but a rigorous obstruction to any argument based solely on the marginalized $(X_1, X_2)$ stationary balance equations:

### 4.1 Theorem 4.1 (Inward-Drifting Obstructions to Marginalized $(X_1, X_2)$ Balance at Every $\alpha \in (0, 1/2)$)

**Status:** `Paper proof` + `Finite certificate` ([`verify.py`](verify.py) Check 4).

Fix any $\alpha \in (0, 1/2)$, set $\gamma := \frac{\alpha}{1 - \alpha} \in (0, 1)$ and $t := 1 - 2\alpha \in (0, 1)$, and consider i.i.d. biased input $B \sim \mathrm{Ber}(\alpha)^{\mathbb{N}}$ (which belongs to both Regime 2 and Regime 3). The two constructions below are **separate** stationary distributions (no simultaneous obstruction for a single shared state law is claimed).

1. **1-step marginalized balance obstruction (entropy $r + O_\alpha(1)$, exact uniform $X_1, X_2$-marginals, and exact single-partner conditional fairness):** For every even $M \ge 4$, define $\pi : \mathbb{Z}/M\mathbb{Z} \to (0, 1)$ by $\pi(0) := c$, $\pi(z) = \pi(M - z) := c \frac{1}{2(1 - \alpha)} \gamma^{z - 1}$ for $1 \le z < M/2$, and $\pi(M/2) := c \gamma^{M/2 - 1}$ normalized to $\sum_z \pi(z) = 1$, and set $p^{(1)}(x, z) := \frac{1}{M} \pi(z)$ on $(\mathbb{Z}/M\mathbb{Z})^2$. Assign $(C_1, C_2) \bmod 2$ conditionally on $(X, Z)$ to be $(0, 1)$ when $1 \le z < M/2$, $(1, 0)$ when $M/2 < z < M$, and $\frac{1}{2}\delta_{(0,1)} + \frac{1}{2}\delta_{(1,0)}$ when $z \in \{0, M/2\}$. Then $p^{(1)}$ satisfies:
   - the exact 1-step 2D balance equation for $B \sim \mathrm{Ber}(\alpha)$ at every $(x, z) \in (\mathbb{Z}/M\mathbb{Z})^2$;
   - exact uniform $X_1$- and $X_2$-marginals ($1/M$) and exact single-partner conditional fairness $\Pr(E^{(j)}_0 = 1 \mid X_j) = 1/2$ ($j = 1, 2$);
   - uniform localization $\pi(0) = \frac{1 - 2\alpha}{2(1 - \alpha) - 2\alpha\gamma^{M/2 - 1}} > \frac{1 - 2\alpha}{2(1 - \alpha)}$ and $H(X_1, X_2) = \log_2 M + H(\pi) = r + O_\alpha(1)$ uniformly in $M$ (zero scaling gain over $r$).
2. **Slope-residue-compatible 3-step marginalized balance obstruction using actual $\Omega_3$ jump laws of $(3, 1)$ & $(5, 1)$:** Fix **any** limiting initial slope pair $(m_{\infty, 1}, m_{\infty, 2}) \in (\mathbb{Z}_2^\times)^2$ (in particular the standard start $(1, 1)$) and any even $M \ge 4$. At every site $(x, z) \in (\mathbb{Z}/M\mathbb{Z})^2$, let $(m_1(x), m_2(x - z)) := \bigl(m_{\infty, 1} 3^{x \bmod 2} \bmod 8,\; m_{\infty, 2} 5^{(x - z) \bmod 2} \bmod 8\bigr) \in \{1, 3, 5, 7\}^2$ be the unique mod-$8$ slope pair required by $(M_1, M_2) \equiv (m_{\infty, 1} 3^x,\; m_{\infty, 2} 5^{x - z}) \pmod 8$, and set
   ```math
   \bar{\omega}_-(x, z) := \bigl(0,\; m_1(x),\; 1,\; m_2(x - z)\bigr) \in \Omega_3, \qquad \bar{\omega}_+(x, z) := \bigl(7,\; m_1(x),\; 0,\; m_2(x - z)\bigr) \in \Omega_3.
   ```
   Under $B_{0:3} \sim \mathrm{Ber}(\alpha)^3$, across **all $16$** odd slope pairs $(m_1, m_2) \in \{1, 3, 5, 7\}^2$ and every $t = 1 - 2\alpha \in (0, 1)$,
   ```math
   8\,\mathbb{E}_\alpha\bigl[\Delta Z \mid (0, m_1, 1, m_2)\bigr] \le -4 t < 0, \qquad 8\,\mathbb{E}_\alpha\bigl[\Delta Z \mid (7, m_1, 0, m_2)\bigr] \ge 6 t > 0.
   ```
   Assigning $\bar{\omega}_-(x, z)$ on $1 \le z < M/2$, $\bar{\omega}_+(x, z)$ on $M/2 < z < M$, and the equal mixture $\frac{1}{2}\delta_{\bar{\omega}_-(x, z)} + \frac{1}{2}\delta_{\bar{\omega}_+(x, z)}$ on $z \in \{0, M/2\}$ (where both states carry the **exact same** slope pair $(m_1(x), m_2(x - z))$) defines a $2$-periodic-in-$x$ Markov kernel $P_{\mathrm{compat}}$ on $(\mathbb{Z}/M\mathbb{Z})^2$ whose conditional state law obeys the exact mod-$8$ slope congruence at **every** site. It admits a $2$-periodic stationary distribution $p^{(3)}_{\mathrm{compat}}(x, z) = \frac{2}{M}\tilde{\pi}_3(x \bmod 2, z)$ solving the **exact 3-step marginalized balance equation** with slope-compatible $\Omega_3$ jump laws everywhere, satisfying:
   - full-entropy $2$-periodic single-partner marginals $p_{X_j}(x) \le 2/M$, hence $H(X_j) \ge \log_2 M - 1 = r - 3$ ($j = 1, 2$);
   - uniform Foster–Lyapunov exponential localization $\mathbb{E}_{p^{(3)}_{\mathrm{compat}}}[e^{\theta_* \|Z\|_M}] = O_\alpha(1)$ uniformly in $M$ (explicitly at $\alpha = 1/3$, $e^{\theta_*} = 6/5$ gives $\max_{m_1, m_2} \mathbb{E}[(6/5)^{\Delta Z} \mid (0, m_1, 1, m_2)] = \frac{9992}{10125} < 1$ and $\max_{m_1, m_2} \mathbb{E}[(6/5)^{-\Delta Z} \mid (7, m_1, 0, m_2)] = \frac{178931}{182250} < 1$, and even $e^{\theta_*} = 5/4$ gives $\frac{3599}{3600} < 1$ and $\frac{17939}{18000} < 1$ across all $16$ pairs), forcing $H(Z) = O_\alpha(1)$ and **$H(X_1, X_2) \le H(X) + H(Z) \le \log_2 M + O_\alpha(1) = r + O_\alpha(1)$**.
   - *Relaxation boundary:* $P_{\mathrm{compat}}$ enforces exact 3-step $(X, Z)$ stationarity and exact mod-$8$ slope-residue compatibility at every site, while leaving the intercept residues $(C_1, C_2) \bmod 8$ free to depend on $(X, Z)$ without enforcing consistent multi-step $2$-adic carry dynamics.

*Proof.*
(1) Under $D = 1$, $(C_1, C_2) \equiv (0, 1)$ gives $\Pr(\Delta Z = +1) = \alpha$, $\Pr(\Delta Z = -1) = 1 - \alpha$, while $(1, 0)$ swaps $\alpha$ and $1 - \alpha$. Detailed balance $a_{10}(z) = a_{01}(z + 1)$ holds identically at every $z \in \mathbb{Z}/M\mathbb{Z}$ by construction, giving exact 1-step stationarity of $p^{(1)}(x, z) = \frac{1}{M}\pi(z)$. Since $X$ is uniform and independent of $Z$, both $X_1 = X$ and $X_2 = X - Z$ are uniform and independent of $Z$, hence independent of $(C_1, C_2) \bmod 2$; symmetry $z \leftrightarrow -z$ gives $\Pr(C_j \equiv 1 \bmod 2) = 1/2$, hence $\Pr(E^{(j)}_0 = 1 \mid X_j) = 1/2$. Summing the geometric series gives $\frac{1}{c}\sum_{z=0}^{M-1} \pi(z) = 1 + \frac{1 - \gamma^{M/2 - 1}}{(1 - \alpha)(1 - \gamma)} + \gamma^{M/2 - 1} = \frac{2(1 - \alpha) - 2\alpha \gamma^{M/2 - 1}}{1 - 2\alpha} < \frac{2(1 - \alpha)}{1 - 2\alpha}$, giving the exact value of $\pi(0) > \frac{1 - 2\alpha}{2(1 - \alpha)}$ and $H(\pi) = O_\alpha(1)$.

(2) Direct enumeration over the $8$ words in $\{0, 1\}^3$ for each of the $16$ odd slope pairs $(m_1, m_2) \in \{1, 3, 5, 7\}^2$ (certified in [`verify.py`](verify.py) Check 4) shows that $8\,\mathbb{E}_\alpha[\Delta Z \mid (0, m_1, 1, m_2)] = a_1 t + a_2 t^2 + a_3 t^3$ satisfies $a_1 \le -6$ and $a_1 + \max(0, a_2) + \max(0, a_3) \le -4$ (hence $\le -4 t < 0$ for all $t \in (0, 1)$), while $8\,\mathbb{E}_\alpha[\Delta Z \mid (7, m_1, 0, m_2)] = b_1 t + b_2 t^2 + b_3 t^3$ satisfies $b_1 \ge 6$ and $b_2, b_3 \ge 0$ (hence $\ge 6 t > 0$ for all $t \in (0, 1)$). Because $3^2 \equiv 5^2 \equiv 1 \pmod 8$, the kernel $P_{\mathrm{compat}}$ on the finite torus $(\mathbb{Z}/M\mathbb{Z})^2$ is invariant under $(x, z) \mapsto (x + 2, z)$. Averaging any stationary distribution of $P_{\mathrm{compat}}$ over the $M/2$ even shifts $(x, z) \mapsto (x + 2k, z)$ yields a stationary distribution $p^{(3)}_{\mathrm{compat}}(x, z) = \frac{2}{M}\tilde{\pi}_3(x \bmod 2, z)$ that is $2$-periodic in $x$. Its marginals $p_{X_1}(x_1) = \sum_z p^{(3)}_{\mathrm{compat}}(x_1, z)$ and $p_{X_2}(x_2) = \sum_z p^{(3)}_{\mathrm{compat}}(x_2 + z, z)$ are therefore also $2$-periodic, giving $p_{X_j}(x) \le 2/M$ and $H(X_j) \ge \log_2 M - 1$.

For each of the $16$ slope pairs, $\phi_{-, m_1, m_2}(\theta) := \mathbb{E}_\alpha[e^{\theta \Delta Z} \mid (0, m_1, 1, m_2)]$ and $\phi_{+, m_1, m_2}(\theta) := \mathbb{E}_\alpha[e^{-\theta \Delta Z} \mid (7, m_1, 0, m_2)]$ satisfy $\phi_{\pm, m_1, m_2}(0) = 1$ and $\phi'_{\pm, m_1, m_2}(0) < 0$. Choosing $\theta_* = \theta_*(\alpha) > 0$ small enough yields a common $\delta = \delta(\alpha) > 0$ with $\max_{m_1, m_2} \max(\phi_{-, m_1, m_2}(\theta_*), \phi_{+, m_1, m_2}(\theta_*)) \le 1 - \delta < 1$. Set $V(z) := e^{\theta_* \|z\|_M}$:
- For $3 \le \|z\|_M \le M/2 - 1$: wrapping past $M/2$ can only lower $\|\cdot\|_M$, so $\|z + \Delta z\|_M \le \|z\|_M + \operatorname{sign}(z)\Delta z$ and $(P_{\mathrm{compat}} V)(x, z) \le (1 - \delta) V(z)$.
- At $z = M/2$ (even $M \ge 4$): every nonzero jump lowers $\|z\|_M$ by at least $1$, and since $Z_3 = \emptyset$ every state in $\Omega_3$ has $\Pr_\alpha(\Delta Z \ne 0) \ge \alpha^3 > 0$, giving $(P_{\mathrm{compat}} V)(x, M/2) \le (1 - \delta') V(M/2)$ with $\delta' := \alpha^3(1 - e^{-\theta_*}) > 0$.
- For $s = \|z\|_M \in \{1, 2\}$: writing $J := \operatorname{sign}(z)\Delta Z \in [-3, 3]$, the bound $e^{\theta_* |s + J|} \le e^{\theta_*(s + J)} + e^{3\theta_*}$ gives $(P_{\mathrm{compat}} V)(x, z) \le (1 - \delta) V(z) + e^{3\theta_*}$.
- At $z = 0$: $(P_{\mathrm{compat}} V)(x, 0) \le e^{3\theta_*}$, so $(P_{\mathrm{compat}} V)(x, 0) - V(0) \le -\min(\delta, \delta') V(0) + e^{3\theta_*}$.

Hence $(P_{\mathrm{compat}} V)(x, z) - V(z) \le -\min(\delta, \delta') V(z) + e^{3\theta_*} \mathbf{1}_{\|z\|_M \le 2}$ everywhere on $(\mathbb{Z}/M\mathbb{Z})^2$. Integrating against $p^{(3)}_{\mathrm{compat}}$ gives $\mathbb{E}_{p^{(3)}_{\mathrm{compat}}}[e^{\theta_* \|Z\|_M}] \le e^{3\theta_*} / \min(\delta, \delta') = O_\alpha(1)$ uniformly in $M$. Comparing with the normalized distribution $q(z) \propto e^{-\theta_* \|z\|_M}$ (whose normalizer is at most $1 + \frac{2}{e^{\theta_*} - 1}$) via $0 \le D_{\mathrm{KL}}(\pi_Z \| q)$ bounds $H(Z) \le \log_2\!\bigl(1 + \frac{2}{e^{\theta_*} - 1}\bigr) + \frac{\theta_*}{\ln 2}\mathbb{E}[\|Z\|_M] = O_\alpha(1)$ uniformly in $M$, whence $H(X_1, X_2) = H(X, Z) \le H(X) + H(Z) \le \log_2 M + O_\alpha(1) = r + O_\alpha(1)$. $\square$

### 4.2 Open Dynamical Problem for $\alpha < 1/2$ (`Open`)

The actual biased dynamics ($\alpha < 1/2$, Regimes 2–3 of Phase 92 Theorem 2.1 and [`Editing.md`](../../phase92/Partners/Editing.md) Theorem 1.1(2)) remain **`Open`**. Theorem 4.1 proves a barrier: any proof of $\mathrm{Hyp}_{\mathrm{ent}}$ at $\alpha < 1/2$ must use multi-step $2$-adic carry dynamics beyond marginalized $(X, Z)$ stationarity, even when exact mod-$8$ slope-residue compatibility is enforced at every site.

As a research direction (no equivalence or sufficiency for full entropy is proved): for fixed i.i.d. bias $\alpha$, the 1-step conditional $Z$-drift depends only on $(1 - 2\alpha)$ times the conditional parity difference $\Pr((C_1, C_2) \equiv (1, 0) \mid X, Z) - \Pr((C_1, C_2) \equiv (0, 1) \mid X, Z)$ (shifting conditional mass between $(0, 0)$ and $(1, 1)$ by $\operatorname{sign}(Z)$ is invisible to it, while for nonidentical or correlated inputs the conditional bit weights also enter). Moreover, even ruling out an $O(1)$-scale inward restoring drift does not suffice on its own: already in the 1-step model, mixing $(0, 1)$ and $(1, 0)$ to replace $\alpha$ by $\frac{1}{2}(1 - 1/\log M)$ produces a vanishing restoring drift of order $1/\log M$ that localizes $Z$ on scale $O(\log M)$ with $H(Z) = O(\log \log M)$. Extending $\mathrm{Hyp}_{\mathrm{ent}}$ to $\alpha < 1/2$ therefore requires genuinely quantitative control of the coupled carry dynamics.

---

## 5. Controls, Finite Diagnostics, and Exact Zero-Float Replay

From `notes/phase93/Coupled/`, run with Python 3.10 or later:

```sh
python -I -B verify.py
python -I -B -O verify.py
```

The script [`verify.py`](verify.py) writes pure LF-terminated ASCII bytes directly via `sys.stdout.buffer`, so standard output matches [`expected.txt`](expected.txt) byte-for-byte with LF line endings on both Linux and Windows. It uses only the Python standard library, zero floating-point operations, and zero `assert` statements, and executes six checks (with deliberate corrupted-input rejection across Checks 1–5):
1. **`BA-358` controls:** Independently reproduces $\mathbb{E}[Z_1] = \frac{1 - i}{4}$, $\mathbb{E}[Z_2] = 0$, $\mathbb{E}[Z_3] = \frac{1 + 3i}{128}$ ($|\mathbb{E}[Z_3]|^2 = \frac{5}{8192}$), the $\alpha = 1/4$ Gibbs-tilt integer inequality $6 \cdot 127^{256} < 128^{256}$, and exact rational verification of the Gibbs-tilt two-sided $\alpha = 1/4$ bound and $\mathbb{E}_Q[G] \ge 1/6$ at $m = 2, 3$ (plus rejection of a perturbed weight violating $\alpha = 1/4$).
2. **Exhaustive $k_*$-step jump-law certificate and Theorem 3.4 constants:** Certifies all $1,024$ mod-$8$ states for $(3, 1)$ & $(5, 1)$ ($30$ distinct jump laws, $\Pr(\Delta X \ge 1) = 7/8$, $\mathbb{E}[\Delta Z] = 0$, $\Pr(\Delta Z \ge 1) \ge 1/8$, $|\mathrm{Cov}| \le 5/8$, $\det \Sigma \ge 11/64$), five additional distinct / disjoint-coset pairs, rejection of the collinear scaled pair $(5, 1) \times (5, -1)$, and exact rational verification of $C(3) < 2^{11}$ ($2r - 26$).
3. **1-step test function & linear-ramp wave obstruction:** Certifies the Theorem 2.1 test-function inequalities using the exact ceiling $K = \lceil \sqrt{M / 6} \rceil$ across $5,440$ points ($M \in \{8, 16, 32, 64\}$) together with $M^3 (\frac{12K}{M^2} + \frac{2}{KM})^2 < 225$; constructs the exact rational Theorem 2.2 travelling wave verifying the full 2D grid, 2D balance, and all three uniform marginals for $M \in \{16, 64\}$ and the exact reduced 1D recurrence at $M = 256$ (confirming growing $M^2 \|p\|_2^2$ from $\frac{719}{324}$ at $M = 64, L = 16$ to $\frac{5691}{1444}$ at $M = 256, L = 32$, strict $p_1 > 1/12$ at $L = \lfloor \sqrt{5 M} \rfloor$ for $M \in \{16, 32, 64, 256\}$, the statewise $3$-step escape violation $220 s / M > 8 s / M$ at $M = 64, L = 16, y = 61$, and rejection of a perturbed balance violation).
4. **$\alpha = 1/3$ inward-drifting obstructions (1-step and slope-residue-compatible 3-step):** Certifies across all $16$ odd mod-$8$ slope pairs $(m_1, m_2) \in \{1, 3, 5, 7\}^2$ the uniform drift bounds ($8\mathbb{E}[\Delta Z \mid (0, m_1, 1, m_2)] \le -4 t$, $8\mathbb{E}[\Delta Z \mid (7, m_1, 0, m_2)] \ge 6 t$) and uniform Foster–Lyapunov MGF contraction at $\alpha = 1/3$ ($\le \frac{9992}{10125}, \frac{178931}{182250}$ at $\lambda = 6/5$ and $\le \frac{3599}{3600}, \frac{17939}{18000}$ at $\lambda = 5/4$); verifies the 1-step obstruction at $M \in \{8, 16, 32\}$ (with rejection of a balance perturbation); and solves the slope-residue-compatible 3-step stationary distribution at $M = 16$ for standard start $(1, 1)$, verifying exact 2D 3-step stationarity and mod-$8$ slope compatibility at all $256$ sites, $2$-periodic marginals $\le 2/M$, $Z$-localization, and rejection of the incompatible witness $(0, 5, 5, 5)$.
5. **Exact rational box ABP + Gambler's Ruin & finite diagnostics (strictly finite diagnostics only, NEVER asymptotic proofs):** Solves the killed Green potential exactly over `Fraction` on $M = 8, L = 6$ (satisfying Lemma 3.2/3.3 hypotheses $M \ge 1$, $L \ge 2 k_*$), verifying both Lemma 3.2 and Lemma 3.3 with a SHA-256 digest covering all $96$ interior potential rationals plus face maxima (and rejecting negative $g$); computes exact rational / $\mathbb{Z}[\sqrt{2}]$ spectral gaps of the averaged 3-step chain at $M = 2, 4, 8$ ($|\lambda_2|^2 = 0,\; \frac{1}{8},\; \frac{5}{16} + \frac{7}{32}\sqrt{2} < \frac{3}{4}$) and exact finite-horizon $n = 10$ scaled collision probabilities $M^2 \|p_{10}\|_2^2$ from $(0, 1, 0, 1)$ at $M = 2, 4, 8$ ($\frac{4097}{4096},\; \frac{33051}{32768},\; \frac{16589}{8192}$).
