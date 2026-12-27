# Genuine Joint Normality for Coupled Continuing Parity Records

## Scope, Evidence Separation, and Non-Conflation

This directory resolves Phase 92 Package B (`docs/phase92-dispatch.md` §B): **genuine joint normality and observed-input triple product laws for two distinct continuing $2$-adic affine parity transducers $(E^{(1)}, E^{(2)})$ driven by one common binary input stream $B$**, starting from the concrete fixed pair $(a_1, c_1, c_{0,1}, m_1) = (3, 1, 0, 1)$ and $(a_2, c_2, c_{0,2}, m_2) = (5, 1, 0, 1)$ and extending to a sharp parameter-pair dichotomy.

- **`Paper proof` (self-contained analytic, algebraic, and ergodic-entropy proofs):**
  - **Two-partner affine cuts, mixed Walsh reduction, and coordinated flip information (§1):** Exact two-slope / two-intercept cut lifting, three-way causal prefix bijections, decomposition into marginal versus $(2^\ell - 1)^2$ genuinely mixed Walsh characters, conditional state-uncertainty rank, relative slope recovery, and why one coordinated flip recovers all $2r - 2$ bits of conditional state uncertainty while a single-slope bound ($r$ bits) can never be counted twice to claim $2r$.
  - **State-uniform joint exponential concentration for $(3, 1)$ and $(5, 1)$ (§2, Theorem 2.1):** Uniform over **all** predetermined incoming $2$-adic joint states $(C_{0,1}, M_{0,1}, C_{0,2}, M_{0,2}) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$, **all** three sampling directions $R \in \{B, E^{(3)}, E^{(5)}\}$, and **all** two-sided conditional-bit laws $\Pr(R_i = b' \mid C_{0,1}, M_{0,1}, C_{0,2}, M_{0,2}, R_{-i}) \ge \alpha \in (0, 1/2]$, both the paired partner discrepancies $|f_N(W^{(1)}, W^{(2)}; v, w) - 4^{-\ell}|$ and the triple discrepancies $|f_N(R, W^{(1)}, W^{(2)}; u, v, w) - 4^{-\ell} f_N(R; u)|$ exceed $\varepsilon$ with probability at most $e^{-b N}$ for all $N \ge N_0(\alpha, \ell, \varepsilon)$. This establishes invariant joining rigidity, fixed-lag independence at every lag $\tau \in \mathbb{Z}$, and equidistribution of every non-source $\mathbb{F}_2$-additive window relation (Corollary 2.7).
  - **General distinct-multiplier theorem and opposite-coset same-multiplier theorem (§3, Theorem 3.2):** Via midpoint-convexity collinearity descent ($Z_{k+1} \subseteq Z_k$, Lemma 3.1) and exact $2$-adic equivalence/complementation classification ([`Controls.md`](Controls.md) §§1–2), full all-state joint exponential concentration holds for **every** pair of distinct odd multipliers $a_1 \ne a_2$ with $|a_1|, |a_2| \ge 3$ and odd $c_1, c_2$, while for equal multipliers $a_1 = a_2 = a$ ($|a| \ge 3$) with disjoint slope cosets $(m_2 m_1^{-1})(c_2 c_1^{-1})^{-1} \notin \overline{\langle a \rangle}$ (including reflected inputs $+X$ vs $-X$ under $T_{3,1}$), all-state uniformity fails on an explicit anti-diagonal locus $\mathcal{D}_{a, c_1, c_2}$ whereas **reachable-coset uniformity** holds on the compact invariant closure $\mathcal{K}_{\mathrm{reach}}$.
  - **Deterministic joint-test sparse editing and single-record forced-header recovery ([`Editing.md`](Editing.md)):** One deterministic logarithmic-lookahead polynomial-prefix-time editor modifies $o(N)$ bits of an arbitrary source $A$ so that $(E^{(3)}, E^{(5)})$ is base-$4$ normal, $(D, E^{(3)}, E^{(5)})$ satisfies the triple product law for $D \in \{A, B\}$, and unedited $A_{0:N}$ is losslessly recovered from $N + o(N)$ bits of either record whenever the exact required decoder parameters are supplied.
- **`Finite certificate` (exact zero-float stdlib Python suite):** [`verify.py`](verify.py) and [`expected.txt`](expected.txt) certify finite algebraic tables (including the $1,024$-state mod-$8$ determinant table of Lemma 2.3 and the $16,384$-state universal joint tile certificate $\mathrm{Cert}_{\mathrm{joint}}(4, 2)$ in [`Editing.md`](Editing.md)), mixed Walsh identities, state carries, and positive/negative controls. Finite computations never establish asymptotic normality by themselves.
- **Formalization and review boundaries:** No new Lean 4 formalization is claimed in this package (finite single-partner cut mechanics were formalized in [`NormalityChecker/Phase91CollatzCut.lean`](../../../NormalityChecker/Phase91CollatzCut.lean)). All internal and automated verification is internal / cross-model review; **cross-model review is not independent human peer review**. Nothing here makes any claim about the Collatz conjecture, single positive-integer orbits, cryptographic randomness, or mutual independence without hypotheses.

### Four Strictly Distinct Regimes (Never Conflated)

| Regime | Maps & Inputs | Target Law at Width $\ell$ | Mechanism & Obstruction Boundary |
| --- | --- | --- | --- |
| **1. Single-map digit-parity** ([`GF-651`](../../phase91/Collatz/Core/README.md), [`GF-655` D1](../../phase91/Transducers/README.md), Plasma `joint_digits.tex`) | One map $T_{a,c}$ ($|a| \ge 3$) on one input $B \mapsto E$ | $f_N(E; v) \to 2^{-\ell}$ and $f_N(B, E; u, v) - 2^{-\ell} f_N(B; u) \to 0$ | 1D slope orbit $\langle a \bmod 2^r \rangle$ of size $2^{r - h + 1}$ gives $r - O(1)$ bits of slope entropy. Says **nothing** about a second parity record. |
| **2. Two inputs to one map** (same multiplier $a_1 = a_2 = a$, e.g. $X$ vs $X+1$ or reflected $X$ vs $-X$; Plasma `reflected_words.tex`) | Same multiplier $a$ on $c_{0,1} + m_1 X$ and $c_{0,2} + m_2 X$ | Paired $(E^{(1)}, E^{(2)}) \to 4^{-\ell}$ (when non-coalescing) | **All-state uniformity always fails** on $\mathcal{D}_{a, c_1, c_2}$. Same-coset $(3,1,0,1)$ vs $(3,1,1,1)$ coalesces on $X = 8z + 4$ (measure $1/8$); opposite-coset $(3,1,0,1)$ vs $(3,-1,0,1)$ succeeds on $\mathcal{K}_{\mathrm{reach}}$ ([`Controls.md`](Controls.md) §2). |
| **3. Separate multi-partner marginals** ([`GF-655` D3](../../phase91/Transducers/Editing.md)) | Family $\{(a_q, c_q, c_{0,q}, m_q)\}$ on one edited input $B$ | Separate $f_N(D, E^{(q)}; u, v) - 2^{-\ell} f_N(D; u) \to 0$ per $q$ | Union bound over single-partner bad sets; controls **zero** mixed Walsh characters. Scaled duplicates $(5,1,0,1)$ and $(5,-1,0,-1)$ are each normal yet satisfy $E^{(1)} = E^{(2)}$ everywhere. |
| **4. Genuine coupled multi-map joint normality** (**This package**) | Distinct maps $T_{a_1, c_1}, T_{a_2, c_2}$ ($a_1 \ne a_2$, e.g. $(3,1)$ and $(5,1)$) on one input $B$ | $f_N(E^{(1)}, E^{(2)}; v, w) \to 4^{-\ell}$ and $f_N(B, E^{(1)}, E^{(2)}; u, v, w) - 4^{-\ell} f_N(B; u) \to 0$ | Requires $2r - o(r)$ **joint** conditional slope entropy across $(M_{0,1}, M_{0,2}) \bmod 2^r$, controlling all $(2^\ell - 1)^2$ mixed Walsh characters uniformly across **all** $2$-adic joint states. |

---

## 1. Two-Partner Affine Cuts, Mixed Walsh Characters, and Flip Information

### 1.1 Definitions and True Two-Slope, Two-Intercept Recurrences

For odd $2$-adic units $a, c \in \mathbb{Z}_2^\times = 1 + 2\mathbb{Z}_2$ (in particular odd integers $a, c$), define $T_{a,c} : \mathbb{Z}_2 \to \mathbb{Z}_2$ by

```math
T_{a,c}(y) := \begin{cases} y / 2, & y \equiv 0 \pmod 2, \\ (a y + c) / 2, & y \equiv 1 \pmod 2. \end{cases}
```

Read a binary digit stream $B = (B_0, B_1, \dots) \in \{0, 1\}^{\mathbb{N}}$ chronologically, least significant bit first, with integer prefixes $X_n := \sum_{i<n} 2^i B_i$ ($X_0 = 0$) and $2$-adic value $d(B) := \sum_{i=0}^\infty 2^i B_i \in \mathbb{Z}_2$. Given two parameter quadruples $Q_1 = (a_1, c_1, c_{0,1}, m_1)$ and $Q_2 = (a_2, c_2, c_{0,2}, m_2)$ with $a_j, c_j, m_j \in \mathbb{Z}_2^\times$ and $c_{0,j} \in \mathbb{Z}_2$, form the two continuing parity records

```math
E^{(j)}_i := T_{a_j, c_j}^i\bigl(c_{0,j} + m_j X_n\bigr) \bmod 2 \quad (0 \le i < n,\; j \in \{1, 2\}),
```

which by suffix independence below equal $T_{a_j, c_j}^i(c_{0,j} + m_j d(B)) \bmod 2$ for every $n > i$. For our primary fixed pair (**B1**), $Q_1 = (3, 1, 0, 1)$ and $Q_2 = (5, 1, 0, 1)$, and we write $E^{(3)} := E^{(1)}$ and $E^{(5)} := E^{(2)}$.

### 1.2 Theorem 1.1 (Coupled Two-Slope / Two-Intercept Cut Lifting, Three-Way Prefix Bijection, and Precision Survival)

**Status:** `Paper proof`.

Initialize $C_{0,j} := c_{0,j}$, $M_{0,j} := m_j$, $J_{0,j} := 0$ for $j \in \{1, 2\}$. At each site $i \ge 0$, feed the **same** common source bit $B_i \in \{0, 1\}$ to both updates:

```math
E^{(j)}_i := (C_{i,j} + M_{i,j} B_i) \bmod 2 = (C_{i,j} \bmod 2) \oplus B_i,
```

```math
2 C_{i+1, j} := a_j^{E^{(j)}_i}(C_{i,j} + M_{i,j} B_i) + c_j E^{(j)}_i, \qquad M_{i+1, j} := a_j^{E^{(j)}_i} M_{i,j}, \qquad J_{i+1, j} := J_{i,j} + E^{(j)}_i.
```

Then for every $i \ge 0$ and every $z \in \mathbb{Z}_2$:

1. **Simultaneous affine cut lifting and unequal odd-step counts:** For each $j \in \{1, 2\}$,
   ```math
   T_{a_j, c_j}^i\bigl(c_{0,j} + m_j(X_i + 2^i z)\bigr) = C_{i,j} + M_{i,j} z, \qquad C_{i,j} = T_{a_j, c_j}^i(c_{0,j} + m_j X_i), \qquad M_{i,j} = m_j a_j^{J_{i,j}} \in \mathbb{Z}_2^\times.
   ```
   At every step $i$, the instantaneous parity difference satisfies the exact source-free congruence
   ```math
   E^{(1)}_i \oplus E^{(2)}_i = (C_{i,1} \bmod 2) \oplus (C_{i,2} \bmod 2).
   ```
   In particular, the cumulative odd-step counts $J_{i,1}$ and $J_{i,2}$ need **not** be equal: already at $(3,1,0,1)$ and $(5,1,0,1)$ on $B_{0:2} = \texttt{10}$ ($X_2 = 1$), step $0$ yields $(E^{(3)}_0, E^{(5)}_0) = (1, 1)$ and $(C_{1,1}, M_{1,1}, C_{1,2}, M_{1,2}) = (2, 3, 3, 5)$, after which step $1$ yields $(E^{(3)}_1, E^{(5)}_1) = (0, 1)$ and $(J_{2,1}, J_{2,2}) = (1, 2)$ with $J_{2,1} \ne J_{2,2}$.
2. **Joint $2$-adic precision survival:** For every $r \ge 1$, the four incoming residues $([C_{i,1}]_{2^r}, [M_{i,1}]_{2^r}, [C_{i,2}]_{2^r}, [M_{i,2}]_{2^r}) \in \bigl((\mathbb{Z}/2^r\mathbb{Z}) \times (\mathbb{Z}/2^r\mathbb{Z})^\times\bigr)^2$ (a finite state set of cardinality $2^{4r - 2}$) and $(B_i, \dots, B_{i+r-1})$ uniquely determine $(E^{(1)}_{i:i+r}, E^{(2)}_{i:i+r})$.
3. **Three-way causal prefix bijection and $2$-adic inverse system:** For every $n \ge 1$, each coordinate map $\Psi_j^{(n)} := \Psi_{a_j, c_j; c_{0,j}, m_j}^{(n)} : B^n \mapsto (E^{(j)})^n$ is a prefix-compatible bijection $\{0,1\}^n \to \{0,1\}^n$ with causal inverse $B_i = E^{(j)}_i \oplus (C_{i,j} \bmod 2)$, inducing causal prefix bijections $(E^{(1)})^n \leftrightarrow B^n \leftrightarrow (E^{(2)})^n$ whenever both parameter quadruples are known. Writing $d_r(u) := \sum_{t<r} 2^t u_t \bmod 2^r$ and, for $v \in \{0,1\}^r$ with ones at $0 \le d_0 < \dots < d_{k-1} < r$,
   ```math
   q_r^{(j)}(v) := -c_j \sum_{t=0}^{k-1} 2^{d_t} a_j^{-t-1} \bmod 2^r \qquad \bigl(q^{(j)}(E) := \lim_{r \to \infty} q_r^{(j)}(E_{0:r}) \in \mathbb{Z}_2\bigr),
   ```
   every cut $i \ge 0$ and length $r \ge 1$ satisfy the coupled modular system
   ```math
   q_r^{(1)}\bigl(E^{(1)}_{i:i+r}\bigr) \equiv C_{i,1} + M_{i,1} d_r(B_{i:i+r}) \pmod{2^r}, \qquad q_r^{(2)}\bigl(E^{(2)}_{i:i+r}\bigr) \equiv C_{i,2} + M_{i,2} d_r(B_{i:i+r}) \pmod{2^r},
   ```
   and eliminating the common source block $d_r(B_{i:i+r})$ yields the direct partner coupling
   ```math
   M_{i,2} q_r^{(1)}\bigl(E^{(1)}_{i:i+r}\bigr) - M_{i,1} q_r^{(2)}\bigl(E^{(2)}_{i:i+r}\bigr) \equiv M_{i,2} C_{i,1} - M_{i,1} C_{i,2} \pmod{2^r}.
   ```
4. **Integer carry bounds:** For integer parameters with $A_j := |a_j| \ge 1$, $|M_{i,j}| \le |m_j| A_j^i$ and $|C_{i,j}| \le (|c_{0,j}| + |m_j| + |c_j|) A_j^i$ for all $i \ge 0$.

*Proof.* Apply the single-transducer cut recurrence and inverse unfolding ([`Transducers/README.md`](../../phase91/Transducers/README.md) §"Exact cuts and the inverse") simultaneously to $Q_1$ and $Q_2$ on the same input $B$. Since $M_{i,1}$ and $M_{i,2}$ remain odd at every step, $E^{(j)}_i = (C_{i,j} \bmod 2) \oplus B_i$, so $B_i$ cancels in $E^{(1)}_i \oplus E^{(2)}_i$. Multiplying the first modular inverse congruence by $M_{i,2}$ and the second by $M_{i,1}$ and subtracting eliminates $M_{i,1} M_{i,2} d_r(B_{i:i+r})$. $\square$

### 1.3 Reduction to Mixed Walsh Characters and Seam Accounting

For aligned streams $X, Y, Z$ of length $n \ge \ell$ and equal-length binary words $u, v, w \in \{0, 1\}^\ell$, write $z := n - \ell + 1$ for the count of complete windows and

```math
f_n(Y, Z; v, w) := \frac{1}{z} \#\bigl\{0 \le i < z : Y_{i:i+\ell} = v,\; Z_{i:i+\ell} = w\bigr\},
```

```math
f_n(X, Y, Z; u, v, w) := \frac{1}{z} \#\bigl\{0 \le i < z : X_{i:i+\ell} = u,\; Y_{i:i+\ell} = v,\; Z_{i:i+\ell} = w\bigr\}.
```

For masks $\alpha_0, \beta, \gamma \in \{0, 1\}^\ell$, set $\langle \beta, v \rangle := \sum_{t=0}^{\ell-1} \beta_t v_t \bmod 2$ and define the paired and triple Walsh characters

```math
\chi_{\beta, \gamma}(v, w) := (-1)^{\langle \beta, v \rangle + \langle \gamma, w \rangle}, \qquad \chi_{\alpha_0, \beta, \gamma}(u, v, w) := (-1)^{\langle \alpha_0, u \rangle + \langle \beta, v \rangle + \langle \gamma, w \rangle},
```

with empirical window averages $\overline{\chi}_{n; \beta, \gamma}(Y, Z) := \frac{1}{z} \sum_{i=0}^{z-1} \chi_{\beta, \gamma}(Y_{i:i+\ell}, Z_{i:i+\ell})$ and $\overline{\chi}_{n; \alpha_0, \beta, \gamma}(X, Y, Z) := \frac{1}{z} \sum_{i=0}^{z-1} \chi_{\alpha_0, \beta, \gamma}(X_{i:i+\ell}, Y_{i:i+\ell}, Z_{i:i+\ell})$.

- **Exact decomposition of the $4^\ell$ paired characters:**
  1. $(\beta, \gamma) = (0^\ell, 0^\ell)$ ($1$ trivial character $\equiv 1$).
  2. $\beta \ne 0^\ell, \gamma = 0^\ell$ ($2^\ell - 1$ marginal characters on $E^{(1)}$ alone) and $\beta = 0^\ell, \gamma \ne 0^\ell$ ($2^\ell - 1$ marginal characters on $E^{(2)}$ alone) — these $2(2^\ell - 1)$ characters are controlled by [`GF-655`](../../phase91/Transducers/README.md).
  3. **$\beta \ne 0^\ell$ and $\gamma \ne 0^\ell$: $(2^\ell - 1)^2$ genuinely mixed Walsh characters with nonempty masks on both partner rows** ($1$ character $(-1)^{E^{(1)}_i + E^{(2)}_i}$ at $\ell = 1$; $9$ mixed characters at $\ell = 2$; $49$ mixed characters at $\ell = 3$). In the triple system $(B, E^{(1)}, E^{(2)})$, multiplying each of these $(2^\ell - 1)^2$ mixed partner masks by any of the $2^\ell$ input masks $\alpha_0 \in \{0, 1\}^\ell$ gives $2^\ell (2^\ell - 1)^2$ mixed triple characters ($2$ at $\ell = 1$, $36$ at $\ell = 2$, $392$ at $\ell = 3$).
- **Equivalence with block discrepancies:** By Walsh–Fourier inversion on $\mathbb{F}_2^{2\ell}$ and $\mathbb{F}_2^{3\ell}$, for all $u, v, w \in \{0, 1\}^\ell$,
  ```math
  f_n(Y, Z; v, w) - 4^{-\ell} = 4^{-\ell} \sum_{(\beta, \gamma) \ne (0^\ell, 0^\ell)} (-1)^{\langle \beta, v \rangle + \langle \gamma, w \rangle}\, \overline{\chi}_{n; \beta, \gamma}(Y, Z),
  ```
  ```math
  f_n(X, Y, Z; u, v, w) - 4^{-\ell} f_n(X; u) = 8^{-\ell} \sum_{\alpha_0 \in \{0,1\}^\ell} \sum_{(\beta, \gamma) \ne (0^\ell, 0^\ell)} (-1)^{\langle \alpha_0, u \rangle + \langle \beta, v \rangle + \langle \gamma, w \rangle}\, \overline{\chi}_{n; \alpha_0, \beta, \gamma}(X, Y, Z).
  ```
  Consequently,
  ```math
  \max_{v, w \in \{0,1\}^\ell} \bigl|f_n(Y, Z; v, w) - 4^{-\ell}\bigr| \le \max_{(\beta, \gamma) \ne (0^\ell, 0^\ell)} \bigl|\overline{\chi}_{n; \beta, \gamma}(Y, Z)\bigr| \le 4^\ell \max_{v, w \in \{0,1\}^\ell} \bigl|f_n(Y, Z; v, w) - 4^{-\ell}\bigr|,
  ```
  and similarly $\max_{u,v,w} |f_n(X, Y, Z; u, v, w) - 4^{-\ell} f_n(X; u)|$ is bounded above by $\max_{\alpha_0,\, (\beta,\gamma) \ne (0^\ell,0^\ell)} |\overline{\chi}_{n; \alpha_0, \beta, \gamma}|$ and below by $8^{-\ell}$ times that maximum. Vanishing of all $2(2^\ell - 1)$ single-partner marginal characters leaves all $(2^\ell - 1)^2$ mixed characters completely free: for the scaled pair $(5,1,0,1)$ and $(5,-1,0,-1)$, $E^{(1)} = E^{(2)}$ forces $\overline{\chi}_{n; \beta, \beta} \equiv +1$ for every $\beta \ne 0^\ell$ even when $E^{(1)}$ is binary normal.
- **One-block, two-block, and $k$-subblock seam accounting:** Splitting $[0, n)$ at a two-block cut $n = n_1 + n_2$ ($n_1, n_2 \ge \ell$) omits exactly $\ell - 1$ seam-crossing window starts, shifting any $[-1, 1]$-valued Walsh average (or $[0, 1]$-valued indicator average) by at most $\frac{2(\ell - 1)}{n - \ell + 1}$ (respectively $\frac{\ell - 1}{n - \ell + 1}$). Splitting $[0, n)$ into $k = \lfloor n / L \rfloor$ subblocks of length $L \ge \ell$ plus a remainder $< L$ omits $(n - \ell + 1) - k(L - \ell + 1)$ starts, whose convex-combination weight is $\theta := 1 - \frac{k(L - \ell + 1)}{n - \ell + 1} \le \frac{L}{n} + \frac{\ell - 1}{L}$.

### 1.4 Proposition 1.2 (Conditional State Rank, Relative Slope, and Information from Coordinated Flips)

**Status:** `Paper proof`.

Fix precision $r \ge 1$ and write $(V_{r,j}, U_{r,j}) := ([C_{0,j}]_{2^r}, [M_{0,j}]_{2^r}) \in (\mathbb{Z}/2^r\mathbb{Z}) \times (\mathbb{Z}/2^r\mathbb{Z})^\times$ ($j = 1, 2$) and $P^r := (B^r, (E^{(1)})^r, (E^{(2)})^r) \in (\{0,1\}^3)^r$.

1. **Exact conditional state rank ($2r - 2$ bits maximum, carried entirely by the two slopes):** Given $P^r$, Theorem 1.1(3) fixes both intercept residues deterministically from the two slope residues via
   ```math
   V_{r,1} \equiv q_r^{(1)}\bigl((E^{(1)})^r\bigr) - U_{r,1} d_r(B^r) \pmod{2^r}, \qquad V_{r,2} \equiv q_r^{(2)}\bigl((E^{(2)})^r\bigr) - U_{r,2} d_r(B^r) \pmod{2^r}.
   ```
   Hence $H(V_{r,1}, U_{r,1}, V_{r,2}, U_{r,2} \mid P^r) = H(U_{r,1}, U_{r,2} \mid P^r) \le 2r - 2$.
2. **One coordinated flip recovers both slopes; extra flips inside $[0, r)$ learn zero additional modular bits:** Choose **any** one of the three rows $R \in \{B, E^{(1)}, E^{(2)}\}$ as the sampled row and write $W$ for the pair of remaining rows. Form $R' := (1 - R_0, R_1, \dots, R_{r-1}) \in \{0, 1\}^r$ by flipping coordinate $0$ of $R^r$, and recompute $W' \in (\{0, 1\}^r)^2$ from $R'$ at the **same** state $(V_{r,1}, U_{r,1}, V_{r,2}, U_{r,2})$. Writing $(B', E^{(1)\prime}, E^{(2)\prime})$ for $(R', W')$ reordered as $(B, E^{(1)}, E^{(2)})$, subtracting the Theorem 1.1(3) congruences at $(V_{r,j}, U_{r,j})$ gives
   ```math
   q_r^{(1)}\bigl(E^{(1)\prime}\bigr) - q_r^{(1)}\bigl((E^{(1)})^r\bigr) \equiv U_{r,1} \Delta B \pmod{2^r}, \qquad q_r^{(2)}\bigl(E^{(2)\prime}\bigr) - q_r^{(2)}\bigl((E^{(2)})^r\bigr) \equiv U_{r,2} \Delta B \pmod{2^r},
   ```
   where $\Delta B := d_r(B') - d_r(B^r)$. If $R = B$, $\Delta B = 1 - 2 B_0 \in \{+1, -1\} \subseteq (\mathbb{Z}/2^r\mathbb{Z})^\times$. If $R = E^{(j)}$ ($j \in \{1, 2\}$), $q_r^{(j)}(v) \bmod 2 = v_0$ makes the left-hand side of equation $j$ odd, and since $U_{r,j}$ is odd, $\Delta B$ is again odd, hence invertible modulo $2^r$. Therefore $(P^r, W')$ uniquely determines **both** $U_{r,1}$ and $U_{r,2}$ (and the flip-sign-independent **relative slope** $U_{r,2} U_{r,1}^{-1} \equiv (q_r^{(2)}(E^{(2)\prime}) - q_r^{(2)}((E^{(2)})^r))(q_r^{(1)}(E^{(1)\prime}) - q_r^{(1)}((E^{(1)})^r))^{-1} \pmod{2^r}$). Because $(P^r, U_{r,1}, U_{r,2})$ already fixes $(V_{r,1}, V_{r,2})$ by (1) and thus determines the recomputed outputs for **every** perturbed word $R'' \in \{0, 1\}^r$, performing two or more coordinated flips inside $[0, r)$ reveals $0$ additional bits beyond the single flip at coordinate $0$.
3. **Why single-slope uncertainty cannot be double-counted:** By the chain rule,
   ```math
   H(U_{r,1}, U_{r,2} \mid P^r) = H(U_{r,1} \mid P^r) + H(U_{r,2} \mid U_{r,1}, P^r) = H(U_{r,1} \mid P^r) + H(U_{r,2} \mid P^r) - I(U_{r,1}; U_{r,2} \mid P^r).
   ```
   Single-partner arguments supply $H(U_{r,1} \mid P^r) = r - o(r)$ and $H(U_{r,2} \mid P^r) = r - o(r)$ separately, which is compatible with $I(U_{r,1}; U_{r,2} \mid P^r) = r - O(1)$ and $H(U_{r,1}, U_{r,2} \mid P^r) = r - O(1)$ (realized verbatim by odd-unit scaled pairs, where $U_{r,2} \equiv \lambda U_{r,1} \pmod{2^r}$ makes $H(U_{r,2} \mid U_{r,1}, P^r) = 0$). Proving joint normality requires an independent two-dimensional decorrelation mechanism forcing $H(U_{r,2} \mid U_{r,1}, P^r) = r - o(r)$.

---

## 2. State-Uniform Joint Exponential Concentration for $(3, 1)$ and $(5, 1)$

### 2.1 Theorem 2.1 (Two-Sided Conditional-Bit Joint Exponential Concentration for $(3, 1)$ and $(5, 1)$)

**Status:** `Paper proof` (self-contained from Theorem 1.1, sequential weak* compactness, the finite $1,024$-state mod-$8$ determinant table of Lemma 2.3, finite-group Fourier inversion, Shannon entropy subadditivity, and Azuma–Hoeffding).

Fix $(a_1, c_1) = (3, 1)$ and $(a_2, c_2) = (5, 1)$. For any choice of sampled row $R \in \{B, E^{(3)}, E^{(5)}\}$, write $W = (W^{(1)}, W^{(2)})$ for the remaining two rows coupled to $R$ on $[0, N)$ from incoming joint state $S_0 = (C_{0,1}, M_{0,1}, C_{0,2}, M_{0,2}) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$. Define the joint bad-block event at width $\ell \ge 1$ and tolerance $\varepsilon > 0$:

```math
\mathcal{B}_{N, \ell, \varepsilon}^{(3,5)}(S_0; R) := \Bigl\{\exists u, v, w \in \{0,1\}^\ell : \bigl|f_N(W^{(1)}, W^{(2)}; v, w) - 4^{-\ell}\bigr| > \varepsilon \;\text{ or }\; \bigl|f_N(R, W^{(1)}, W^{(2)}; u, v, w) - 4^{-\ell} f_N(R; u)\bigr| > \varepsilon\Bigr\}.
```

Fix $\alpha \in (0, 1/2]$, $\ell \ge 1$, and $\varepsilon > 0$. There exist constants $b = b(\alpha, \ell, \varepsilon) > 0$ and $N_0 = N_0(\alpha, \ell, \varepsilon) \ge \ell$ depending **only** on $(\alpha, \ell, \varepsilon)$ such that for every $N \ge N_0$, every $R \in \{B, E^{(3)}, E^{(5)}\}$, every predetermined random incoming joint state $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ (in particular every deterministic $S_0 = (c_{0,1}, m_1, c_{0,2}, m_2)$, including $(0, 1, 0, 1)$ and all jointly reachable later states), and every joint law of $(S_0, R^N)$ satisfying

```math
\Pr\bigl(R_i = b' \;\middle|\; S_0, R_{-i}\bigr) \ge \alpha \qquad \text{almost surely for all } 0 \le i < N \text{ and } b' \in \{0, 1\},
```

we have

```math
\Pr\Bigl(\mathcal{B}_{N, \ell, \varepsilon}^{(3,5)}(S_0; R)\Bigr) \le e^{-b N}.
```

Moreover, for rational $\alpha \in (0, 1/2]$ and rational $\varepsilon \in (0, 1]$, a valid triple $(L, b, N_0)$ can be certified by a terminating finite rational linear-programming search over the $2^{4L - 2}$ residue states in $\bigl((\mathbb{Z}/2^L\mathbb{Z}) \times (\mathbb{Z}/2^L\mathbb{Z})^\times\bigr)^2$.

**Three nested input regimes ($R = B$):**
1. **Pure fair input ($\alpha = 1/2$, $B^N \sim \mathrm{Unif}(\{0,1\}^N)$):** Uniformly across all $(c_{0,1}, m_1, c_{0,2}, m_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$, at most $2^N e^{-bN}$ binary $N$-words fail either the paired $4^{-\ell}$ test or the triple $4^{-\ell} f_N(B; u)$ test. For infinite fair $B \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$, Borel–Cantelli over rational $\varepsilon = 1/m$ and all $\ell \ge 1$ gives almost-sure **base-$4$ joint normality** of $(E^{(3)}, E^{(5)})$ and **base-$8$ triple normality** of $(B, E^{(3)}, E^{(5)})$ ($f_N(B, E^{(3)}, E^{(5)}; u, v, w) \to 8^{-\ell}$).
2. **Independent nonidentical bits bounded away from $0, 1$ ($B_i \sim \mathrm{Ber}(p_i)$ independent with $p_i \in [\alpha, 1 - \alpha]$):** Independence gives $\Pr(B_i = b' \mid S_0, B_{-i}) \in \{p_i, 1 - p_i\} \subseteq [\alpha, 1 - \alpha]$ immediately. Even when $p_i$ oscillates on dyadic blocks so that $f_N(B; u)$ has **no** limit (preventing base-$8$ normality of $(B, E^{(3)}, E^{(5)})$), $(E^{(3)}, E^{(5)})$ is still almost surely **base-$4$ normal** ($f_N(E^{(3)}, E^{(5)}; v, w) \to 4^{-\ell}$) and satisfies $f_N(B, E^{(3)}, E^{(5)}; u, v, w) - 4^{-\ell} f_N(B; u) \to 0$ a.s. At $p_i \in \{\frac{1}{2j}, 1 - \frac{1}{2j}\}$, the in-probability specialization drives the deterministic joint-test sparse editor of [`Editing.md`](Editing.md).
3. **Correlated two-sided conditional-bit laws:** Theorem 2.1 requires no stationarity, ergodicity, or marginal convergence of $R$. As shown in [`Controls.md`](Controls.md) §3, weakening two-sided $R_{-i}$ to past-only $R_{0:i}$ fails.

### 2.2 Proof of Theorem 2.1

Conditioning on $S_0 = s_0$ and integrating against the law of $S_0$ reduces Theorem 2.1 to uniformity over deterministic incoming states $s_0 = (c_1, m_1, c_2, m_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$.

#### Lemma 2.2 (Compact Coupled Cut Space, Convergent Slope Cosets, and $\Phi_{1,2}$-Invariant Cut Limits)

Define the compact metrizable coupled cut space

```math
\mathcal{S}_{1,2} := \Bigl\{\bigl(B, E^{(1)}, E^{(2)}, C_1, M_1, C_2, M_2\bigr) \in \{0,1\}^{\mathbb{N}} \times \{0,1\}^{\mathbb{N}} \times \{0,1\}^{\mathbb{N}} \times \mathbb{Z}_2 \times \mathbb{Z}_2^\times \times \mathbb{Z}_2 \times \mathbb{Z}_2^\times : q^{(1)}(E^{(1)}) = C_1 + M_1 d(B),\; q^{(2)}(E^{(2)}) = C_2 + M_2 d(B)\Bigr\}
```

and the continuous coupled shift-carry map $\Phi_{1,2} : \mathcal{S}_{1,2} \to \mathcal{S}_{1,2}$,

```math
\Phi_{1,2}\bigl(B, E^{(1)}, E^{(2)}, C_1, M_1, C_2, M_2\bigr) := \left(\mathsf{s}B,\; \mathsf{s}E^{(1)},\; \mathsf{s}E^{(2)},\; \frac{3^{E^{(1)}_0}(C_1 + M_1 B_0) + E^{(1)}_0}{2},\; 3^{E^{(1)}_0} M_1,\; \frac{5^{E^{(2)}_0}(C_2 + M_2 B_0) + E^{(2)}_0}{2},\; 5^{E^{(2)}_0} M_2\right).
```

Given any $N_n \to \infty$, deterministic states $s_n = (c_{n,1}, m_{n,1}, c_{n,2}, m_{n,2}) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$, fixed direction $R \in \{B, E^{(1)}, E^{(2)}\}$, and random words $R^{(n)} \in \{0, 1\}^{N_n}$: pad $R^{(n)}$ with zeros to $\tilde{R}^{(n)} \in \{0, 1\}^{\mathbb{N}}$, determine the other two infinite rows from $\tilde{R}^{(n)}$ at $s_n$ via Theorem 1.1(3) so that $Z_n := (\tilde{B}^{(n)}, \tilde{E}^{(n,1)}, \tilde{E}^{(n,2)}, c_{n,1}, m_{n,1}, c_{n,2}, m_{n,2}) \in \mathcal{S}_{1,2}$ agrees with the finite triple on $[0, N_n)$, draw $\iota_n \sim \mathrm{Unif}\{0, \dots, N_n - 1\}$ independently of $R^{(n)}$, and set $\nu_n := \mathcal{L}(\Phi_{1,2}^{\iota_n}(Z_n))$. Then there is a subsequence $n_j \to \infty$ along which $(m_{n_j, 1}, m_{n_j, 2}) \to (m_{\infty, 1}, m_{\infty, 2})$ in $(\mathbb{Z}_2^\times)^2$ and $\nu_{n_j} \Rightarrow \nu_\infty$, where $\nu_\infty \in \mathcal{P}(\mathcal{S}_{1,2})$ is $\Phi_{1,2}$-invariant.

*Proof.* Compactness of $\mathcal{S}_{1,2}$ and $(\mathbb{Z}_2^\times)^2$ gives a common subsequence $n_j$ on which $(m_{n_j, 1}, m_{n_j, 2})$ converges $2$-adically and $\nu_{n_j} \Rightarrow \nu_\infty$. For every $F \in C(\mathcal{S}_{1,2})$, $\bigl|\int (F \circ \Phi_{1,2})\, d\nu_n - \int F\, d\nu_n\bigr| = \frac{1}{N_n}\bigl|\mathbb{E}[F(\Phi_{1,2}^{N_n}(Z_n)) - F(Z_n)]\bigr| \le \frac{2\|F\|_\infty}{N_n} \to 0$, proving $\Phi_{1,2}$-invariance of $\nu_\infty$. $\square$

#### Lemma 2.3 (Exact $1,024$-State Mod-$8$ Odd-Step Determinant Certificate for $(3, 1)$ and $(5, 1)$)

For every residue state $\bar{\omega} = (\bar{c}_1, \bar{m}_1, \bar{c}_2, \bar{m}_2) \in \bigl((\mathbb{Z}/8\mathbb{Z}) \times (\mathbb{Z}/8\mathbb{Z})^\times\bigr)^2$ ($8 \times 4 \times 8 \times 4 = 1,024$ states) and every $3$-bit input word $w \in \{0, 1\}^3$, let $\vec{J}_3(\bar{\omega}; w) := (J_{3,1}(w), J_{3,2}(w)) \in \{0, 1, 2, 3\}^2$ denote the pair of odd-step counts of $T_{3,1}$ and $T_{5,1}$ over $3$ steps from $\bar{\omega}$ (well-defined modulo $8$ by Theorem 1.1(2)). Then for **every** one of the $1,024$ states $\bar{\omega}$, there exist three words $w^{(0)}, w^{(1)}, w^{(2)} \in \{0, 1\}^3$ such that

```math
D(\bar{\omega}) := \begin{pmatrix} J_{3,1}(w^{(1)}) - J_{3,1}(w^{(0)}) & J_{3,1}(w^{(2)}) - J_{3,1}(w^{(0)}) \\ J_{3,2}(w^{(1)}) - J_{3,2}(w^{(0)}) & J_{3,2}(w^{(2)}) - J_{3,2}(w^{(0)}) \end{pmatrix} \in \mathbb{Z}^{2 \times 2} \qquad \text{satisfies } \bigl|\det D(\bar{\omega})\bigr| \in \{1, 2\}.
```

Specifically, $896$ of the $1,024$ states attain $|\det D(\bar{\omega})| = 1$, and the remaining $128$ states attain $|\det D(\bar{\omega})| = 2$ ($v_2(\det D(\bar{\omega})) \le 1$ everywhere).

*Proof.* Finite exhaustive check over all $1,024$ elements of $\bigl((\mathbb{Z}/8\mathbb{Z}) \times (\mathbb{Z}/8\mathbb{Z})^\times\bigr)^2$ and all $8$ words in $\{0, 1\}^3$ (certified by exact integer arithmetic in [`verify.py`](verify.py) Check 2; an independent conceptual proof that some finite $k_*$ has nonzero determinants everywhere for all $a_1 \ne a_2$ is given in §3, Lemma 3.1). $\square$

#### Lemma 2.4 (Two-Dimensional Slope-Character Contraction and Full Joint Conditional Slope Entropy)

In the setting of Lemma 2.2, suppose each $R^{(n)}$ satisfies $\Pr(R^{(n)}_i = b' \mid R^{(n)}_{-i}) \ge \alpha \in (0, 1/2]$ a.s. for all $0 \le i < N_n$ and $b' \in \{0, 1\}$. Put $U_{r,j} := [M_{0,j}]_{2^r} \in (\mathbb{Z}/2^r\mathbb{Z})^\times$ ($j = 1, 2$) and $P^r := (B^r, (E^{(1)})^r, (E^{(2)})^r)$. Then under $\nu_\infty$:

1. **Full unconditional joint slope entropy:** For every $r \ge 4$, every atom of $(U_{r,1}, U_{r,2})$ has $\nu_\infty$-probability at most $2^{-(2r - 6)}$, and hence
   ```math
   H(U_{r,1}, U_{r,2}) \ge 2r - 6.
   ```
2. **Vanishing mutual-information rate and full conditional joint slope entropy:** As $r \to \infty$,
   ```math
   0 \le H(U_{r,1}, U_{r,2}) - H(U_{r,1}, U_{r,2} \mid P^r) = o(r), \qquad H(U_{r,1}, U_{r,2} \mid P^r) \ge 2r - 6 - o(r) = 2r - o(r).
   ```

*Proof.*
(1) Fix $r \ge 4$ and set $M := 2^{r-2} \ge 4$. Because $3^2 = 1 + 8$ and $5 = 1 + 4$, standard $2$-adic squaring ([`Transducers/README.md`](../../phase91/Transducers/README.md) §"Exact orders") gives $\operatorname{ord}_{2^r}(3) = \operatorname{ord}_{2^r}(5) = 2^{r-2} = M$. Moreover $-1 \equiv 7 \pmod 8 \notin \{1, 3\} = \langle 3 \bmod 8 \rangle$ and $-1 \equiv 3 \pmod 4 \notin \{1\} = \langle 5 \bmod 4 \rangle$, so $(\mathbb{Z}/2^r\mathbb{Z})^\times = H_{r,1} \sqcup (-H_{r,1}) = H_{r,2} \sqcup (-H_{r,2})$ with $H_{r,1} := \langle 3 \bmod 2^r \rangle$ and $H_{r,2} := \langle 5 \bmod 2^r \rangle$. Along the subsequence $n_j$ of Lemma 2.2, $(m_{n_j, 1}, m_{n_j, 2}) \to (m_{\infty, 1}, m_{\infty, 2})$ in $(\mathbb{Z}_2^\times)^2$, so for all sufficiently large $j$, $[m_{n_j, 1}]_{2^r} = [m_{\infty, 1}]_{2^r}$ and $[m_{n_j, 2}]_{2^r} = [m_{\infty, 2}]_{2^r}$. Thus for every step $i \ge 0$,

```math
[M_{i,1}]_{2^r} \equiv [m_{\infty, 1}]_{2^r} \cdot 3^{x_{i,1}} \pmod{2^r}, \qquad [M_{i,2}]_{2^r} \equiv [m_{\infty, 2}]_{2^r} \cdot 5^{x_{i,2}} \pmod{2^r}
```

defines a **unique** pair $(x_{i,1}, x_{i,2}) \in A := (\mathbb{Z}/M\mathbb{Z})^2$ updating by $(x_{i+1, 1}, x_{i+1, 2}) \equiv (x_{i,1} + E^{(1)}_i,\; x_{i,2} + E^{(2)}_i) \pmod M$.

Fix any character frequency $(k_1, k_2) \in (\mathbb{Z}/M\mathbb{Z})^2 \setminus \{0, M/2\}^2$ and any block count $m \ge 1$. Consider $n = n_j$ with $N_n > 3m$. For any cut $\iota \in \{0, \dots, N_n - 3m - 1\}$ and $s \in \{0, \dots, m - 1\}$, set $\mathcal{F}_{\iota, s} := \sigma(R^{(n)}_{0 : \iota + 3s})$. By Theorem 1.1(3), $R^{(n)}_{0 : \iota + 3s}$ causally determines $B^{(n)}_{0 : \iota + 3s}$, the state $S_{\iota + 3s}$, its mod-$8$ residue $\bar{\omega}_{\iota + 3s}$, and $(x_{\iota + 3s, 1}, x_{\iota + 3s, 2})$. For each $t \in \{0, 1, 2\}$, $\sigma(R^{(n)}_{0 : \iota + 3s + t}) \subseteq \sigma(R^{(n)}_{-(\iota + 3s + t)})$, so the tower property yields $\Pr(R^{(n)}_{\iota + 3s + t} = b' \mid R^{(n)}_{0 : \iota + 3s + t}) \ge \alpha$ a.s. for $b' \in \{0, 1\}$. Since $B^{(n)}_{\iota + 3s + t} = R^{(n)}_{\iota + 3s + t}$ (when $R = B$) or $B^{(n)}_{\iota + 3s + t} = R^{(n)}_{\iota + 3s + t} \oplus (C_{\iota + 3s + t, q} \bmod 2)$ (when $R = E^{(q)}$), the two values of $R^{(n)}_{\iota + 3s + t}$ biject onto the two values of $B^{(n)}_{\iota + 3s + t}$ given $R^{(n)}_{0 : \iota + 3s + t}$. Multiplying over $t = 0, 1, 2$ gives

```math
\Pr\bigl(B^{(n)}_{\iota + 3s : \iota + 3s + 3} = w \;\middle|\; \mathcal{F}_{\iota, s}\bigr) \ge \alpha^3 \qquad \text{almost surely for every } w \in \{0, 1\}^3.
```

Let $D = D(\bar{\omega}_{\iota + 3s})$ and $w^{(0)}, w^{(1)}, w^{(2)} \in \{0, 1\}^3$ be given by Lemma 2.3, so $|\det D| \in \{1, 2\}$. Because $D \cdot \operatorname{adj}(D) = (\det D) I_2$ and $(k_1, k_2) \notin \{0, M/2\}^2$, we cannot have $2(k_1, k_2) \equiv (0, 0) \pmod M$, and hence $(k_1, k_2) \cdot D \not\equiv (0, 0) \pmod M$. Thus at least one $q^* \in \{1, 2\}$ satisfies

```math
\theta_* := \frac{2\pi}{M}\Bigl(k_1\bigl(\Delta J_1(w^{(q^*)}) - \Delta J_1(w^{(0)})\bigr) + k_2\bigl(\Delta J_2(w^{(q^*)}) - \Delta J_2(w^{(0)})\bigr)\Bigr) \not\equiv 0 \pmod{2\pi},
```

so $|\theta_* \bmod 2\pi| \in [2\pi / M, 2\pi - 2\pi / M]$ and $|1 + e^{i\theta_*}| = 2|\cos(\theta_* / 2)| \le 2\cos(\pi / M)$. Pairing conditional mass $\alpha^3$ on $w^{(0)}$ with conditional mass $\alpha^3$ on $w^{(q^*)}$ via the triangle inequality gives

```math
\left|\mathbb{E}\!\left[e^{2\pi i (k_1 \Delta J_1 + k_2 \Delta J_2) / M} \;\middle|\; \mathcal{F}_{\iota, s}\right]\right| \le 2\alpha^3 \cos(\pi / M) + (1 - 2\alpha^3) = 1 - 2\alpha^3\bigl(1 - \cos(\pi / M)\bigr) =: \rho_{M, \alpha} < 1 \quad \text{a.s.}
```

Iterating backward over $s = m - 1, \dots, 0$ by the tower property gives $\bigl|\mathbb{E}[e^{2\pi i (k_1 x_{\iota + 3m, 1} + k_2 x_{\iota + 3m, 2}) / M}]\bigr| \le (\rho_{M, \alpha})^m$ for every $0 \le \iota < N_n - 3m$. Re-indexing $h = \iota + 3m \in \{3m, \dots, N_n - 1\}$ yields

```math
\left|\frac{1}{N_n} \sum_{h=0}^{N_n - 1} \mathbb{E}\!\left[e^{2\pi i (k_1 x_{h,1} + k_2 x_{h,2}) / M}\right]\right| \le \frac{3m}{N_n} + (\rho_{M, \alpha})^m.
```

Letting $j \to \infty$ ($N_{n_j} \to \infty$) with $m$ fixed gives $\bigl|\mathbb{E}_{\nu_\infty}[e^{2\pi i (k_1 x_{0,1} + k_2 x_{0,2}) / M}]\bigr| \le (\rho_{M, \alpha})^m$, and sending $m \to \infty$ forces every Fourier coefficient outside $K := \{0, M/2\}^2$ ($|K| = 4$) to vanish under $\nu_\infty$. By Fourier inversion on $A = (\mathbb{Z}/M\mathbb{Z})^2$, every $(a_1, a_2) \in A$ satisfies

```math
\Pr_{\nu_\infty}\bigl((x_{0,1}, x_{0,2}) = (a_1, a_2)\bigr) = \frac{1}{M^2} \sum_{(k_1, k_2) \in K} \widehat{\mu}(k_1, k_2)\, e^{-2\pi i (k_1 a_1 + k_2 a_2) / M} \le \frac{4}{M^2} = 2^{-(2r - 6)}.
```

Since $(x_{0,1}, x_{0,2}) \mapsto (U_{r,1}, U_{r,2})$ is injective on the deterministic coset, every atom of $(U_{r,1}, U_{r,2})$ has mass $\le 2^{-(2r - 6)}$, giving $H(U_{r,1}, U_{r,2}) \ge 2r - 6$.

(2) By $\Phi_{1,2}$-invariance of $\nu_\infty$, $\rho := \lim_{r \to \infty} \frac{1}{r} H(P^r) = \inf_{r \ge 1} \frac{1}{r} H(P^r) \in [0, 3]$ exists. Fix $k \ge 1$ and put $U^{(k)} := (U_{k,1}, U_{k,2})$, so $H(U^{(k)}) \le 2k - 2 < 2k$. Because $3$ and $5$ are units modulo $2^k$ and $(J_{i,1}, J_{i,2})$ is a function of $P^i$, $(P^i, U^{(k)}) \leftrightarrow (P^i, [M_{i,1}]_{2^k}, [M_{i,2}]_{2^k})$ is a bijection. Thus $a_i^{(k)} := H(P_i \mid P^i, U^{(k)}) = H(P_i \mid P^i, [M_{i,1}]_{2^k}, [M_{i,2}]_{2^k})$ is nonincreasing in $i$ (drop $P_0$, then shift by $\Phi_{1,2}$-invariance), and its Cesàro mean $\frac{1}{r} H(P^r \mid U^{(k)}) \in [\frac{H(P^r) - 2k}{r}, \frac{H(P^r)}{r}]$ converges to $\rho$ as $r \to \infty$. Hence $a_i^{(k)} \ge \rho$ for **all** $i \ge 0$ and $k \ge 1$. Setting $k = r$ gives $H(P^r \mid U_{r,1}, U_{r,2}) = \sum_{i=0}^{r-1} a_i^{(r)} \ge r \rho$, so $0 \le H(U_{r,1}, U_{r,2}) - H(U_{r,1}, U_{r,2} \mid P^r) = H(P^r) - H(P^r \mid U_{r,1}, U_{r,2}) \le H(P^r) - r\rho = o(r)$. $\square$

#### Lemma 2.5 (First-Bit Coordinated Flip Domination Implies Exact Three-Row Conditional Product Rigidity)

Under $\nu_\infty$ from Lemma 2.4, for every $r \ge 1$ and all $u, v, w \in \{0, 1\}^r$,

```math
\Pr_{\nu_\infty}\bigl(R^r = u,\; (W^{(1)})^r = v,\; (W^{(2)})^r = w\bigr) = \Pr_{\nu_\infty}(R^r = u) \cdot 4^{-r}, \qquad \Pr_{\nu_\infty}\bigl((W^{(1)})^r = v,\; (W^{(2)})^r = w\bigr) = 4^{-r}.
```

*Proof.* Fix $r \ge 1$ and put $\gamma := \frac{\alpha}{1 - \alpha} \in (0, 1]$. For $N_n \ge r$ and any complete cut $\iota \in \{0, \dots, N_n - r\}$, conditioning on $R^{(n)}_{0:\iota} = x$ fixes the mod-$2^r$ joint state $\bar{S}_\iota = (V_{r,1}, U_{r,1}, V_{r,2}, U_{r,2})$ and hence the deterministic map $F_{\bar{S}_\iota} : \{0, 1\}^r \to (\{0, 1\}^r)^2$ sending $R^{(n)}_{\iota:\iota+r}$ to $W^{(n)}_{\iota:\iota+r}$. Averaging $\Pr(R^{(n)}_\iota = b' \mid R^{(n)}_{-\iota}) \ge \alpha$ over $R^{(n)}_{\iota+r : N_n}$ while fixing $R^{(n)}_{0:\iota} = x$ and $R^{(n)}_{\iota+1:\iota+r}$ gives $\Pr(R^{(n)}_{\iota:\iota+r} = \tilde{u} \mid R^{(n)}_{0:\iota} = x) \ge \gamma \Pr(R^{(n)}_{\iota:\iota+r} = u \mid R^{(n)}_{0:\iota} = x)$ for $\tilde{u} := (1 - u_0, u_1, \dots, u_{r-1})$. Because $u \mapsto \tilde{u}$ is an involution on $\{0, 1\}^r$, the flipped-and-recomputed pair $(R'_\iota, W'_\iota) := (\widetilde{R^{(n)}_{\iota:\iota+r}}, F_{\bar{S}_\iota}(\widetilde{R^{(n)}_{\iota:\iota+r}}))$ satisfies

```math
\Pr\bigl((R'_\iota, W'_\iota) = (u, v, w) \;\middle|\; R^{(n)}_{0:\iota} = x\bigr) = \mathbf{1}_{F_{\bar{S}_\iota}(u) = (v, w)} \Pr\bigl(R^{(n)}_{\iota:\iota+r} = \tilde{u} \;\middle|\; R^{(n)}_{0:\iota} = x\bigr) \ge \gamma \, \Pr\bigl((R^{(n)}_{\iota:\iota+r}, W^{(n)}_{\iota:\iota+r}) = (u, v, w) \;\middle|\; R^{(n)}_{0:\iota} = x\bigr).
```

Averaging over $x$ and $\iota \in \{0, \dots, N_n - 1\}$ (with $\le \frac{r - 1}{N_n} \to 0$ incomplete terminal cuts) and passing to $\nu_\infty$ yields pointwise domination $\mathcal{L}_{\nu_\infty}(R', W') \ge \gamma \mathcal{L}_{\nu_\infty}(R^r, W^r)$ on $\{0, 1\}^r \times (\{0, 1\}^r)^2$.

By Proposition 1.2(2) and Lemma 2.4(2), since $R'$ is a function of $P^r$ and $(P^r, W')$ uniquely recovers $(U_{r,1}, U_{r,2})$,

```math
H(W' \mid R') \ge H(W' \mid P^r) = H(W', U_{r,1}, U_{r,2} \mid P^r) \ge H(U_{r,1}, U_{r,2} \mid P^r) = 2r - o(r).
```

Writing $\mathcal{L}(R', W') = \gamma \mathcal{L}(R^r, W^r) + (1 - \gamma)\lambda$ via $Z \sim \mathrm{Ber}(\gamma)$ and bounding $H(W' \mid R', Z = 0) \le \log_2(4^r) = 2r$ gives

```math
2r - o(r) \le H(W' \mid R') \le 1 + \gamma H(W^r \mid R^r) + (1 - \gamma)(2r),
```

so $\gamma(2r - H(W^r \mid R^r)) \le 1 + o(r)$ and $H(W^r \mid R^r) = 2r - o(r)$. By $\Phi_{1,2}$-invariance of $(R, W)$, $f(r) := H(W^r \mid R^r)$ is subadditive ($f(r + s) \le f(r) + f(s)$), so $\frac{f(kr)}{kr} \le \frac{f(r)}{r} \le 2$ for all $k \ge 1$; sending $k \to \infty$ forces **exact equality** $H(W^r \mid R^r) = 2r$ at every $r \ge 1$. Strict concavity of Shannon entropy on $\{0, 1\}^r \times \{0, 1\}^r$ forces $\Pr_{\nu_\infty}(W^r = (v, w) \mid R^r = u) = 4^{-r}$ whenever $\Pr_{\nu_\infty}(R^r = u) > 0$, and summing over $u$ gives $\Pr_{\nu_\infty}(W^r = (v, w)) = 4^{-r}$. $\square$

#### Lemma 2.6 (Uniform Expectation Convergence, Subblock Martingale Concentration, and Rational LP Search)

1. **Uniform expectation convergence:** Fix $\alpha \in (0, 1/2]$ and $\ell \ge 1$. As $N \to \infty$,
   ```math
   \sup \max_{u, v, w \in \{0,1\}^\ell} \Bigl(\bigl|\mathbb{E}[f_N(W^{(1)}, W^{(2)}; v, w)] - 4^{-\ell}\bigr|,\; \bigl|\mathbb{E}[f_N(R, W^{(1)}, W^{(2)}; u, v, w) - 4^{-\ell} f_N(R; u)]\bigr|\Bigr) \longrightarrow 0,
   ```
   where the supremum runs over $R \in \{B, E^{(3)}, E^{(5)}\}$, all deterministic $s_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$, and all laws on $R^N$ satisfying $\Pr(R_i = b' \mid R_{-i}) \ge \alpha$ a.s.
2. **Exponential subblock concentration:** Assume $\varepsilon \in (0, 1]$ (for $\varepsilon > 1$, $\mathcal{B}_{N, \ell, \varepsilon}^{(3,5)} = \emptyset$). Choose $L = L(\alpha, \ell, \varepsilon) \ge \lceil 8\ell / \varepsilon \rceil$ by (1) so that the supremum at length $L$ is $\le \varepsilon / 4$. For $N \ge \lceil 8L / \varepsilon \rceil$, partition $[0, kL)$ ($k := \lfloor N / L \rfloor \ge 8$) into $k$ subblocks $I_m = [mL, (m+1)L)$ with filtration $\mathcal{F}_m := \sigma(S_0, R_{0:mL})$. Each of the $d := 4^\ell + 8^\ell$ observables $\mathbf{1}_{(w_1, w_2) = (v, w)} - 4^{-\ell}$ and $\mathbf{1}_{r = u}(\mathbf{1}_{(w_1, w_2) = (v, w)} - 4^{-\ell})$ lies in $[-4^{-\ell}, 1 - 4^{-\ell}]$ (range length $1$). Because $S_{mL}$ is $\mathcal{F}_m$-measurable and $\mathcal{F}_m \vee \sigma(R_{I_m \setminus \{i\}}) \subseteq \sigma(S_0, R_{-i})$ for $i \in I_m$, the conditional law of $R_{I_m}$ given $\mathcal{F}_m$ satisfies the two-sided $\alpha$-bound a.s., so each subblock-internal average $Y_m$ has $\|\mathbb{E}[Y_m \mid \mathcal{F}_m]\|_\infty \le \varepsilon / 4$ a.s. By §1.3, the omitted seam and tail windows shift the full average $Z_N$ from $\frac{1}{k}\sum_{m=0}^{k-1} Y_m$ by at most $\theta \le \frac{L}{N} + \frac{\ell - 1}{L} \le \frac{\varepsilon}{4}$. Applying Azuma–Hoeffding to the $k \ge \frac{N}{2L}$ centered differences $Y_m - \mathbb{E}[Y_m \mid \mathcal{F}_m]$ at threshold $\varepsilon / 2$ yields
   ```math
   \Pr\bigl(\|Z_N\|_\infty > \varepsilon\bigr) \le 2(4^\ell + 8^\ell) \exp\!\left(-\frac{N \varepsilon^2}{4 L}\right).
   ```
   Since $e^{2 + 3\ell} > 2(4^\ell + 8^\ell)$ for every $\ell \ge 1$ ($e^5 > 148 > 24$ and $e^3 > 20 > 8$), setting
   ```math
   b := \frac{\varepsilon^2}{8 L}, \qquad N_0 := \max\Bigl(\lceil 8 L / \varepsilon \rceil,\; \bigl\lceil 8 L (2 + 3\ell) / \varepsilon^2 \bigr\rceil\Bigr)
   ```
   gives $\Pr(\mathcal{B}_{N, \ell, \varepsilon}^{(3,5)}) \le e^{-b N}$ for all $N \ge N_0$.
3. **Finite rational LP certification:** At candidate length $L$ and rational $\alpha, \varepsilon$, Theorem 1.1(2) restricts states to the $2^{4L - 2}$ elements of $\bigl((\mathbb{Z}/2^L\mathbb{Z}) \times (\mathbb{Z}/2^L\mathbb{Z})^\times\bigr)^2$ in each of the $3$ directions $R$. On each residue state, the $\alpha$-admissible laws on $\{0, 1\}^L$ form the rational polytope $\{p \in \mathbb{R}_{\ge 0}^{2^L} : \sum_w p_w = 1,\; (1 - \alpha) p_w \ge \alpha p_{w^{\oplus i}}\; \forall w, i\}$. Exact rational LP maximization of both signs of all $4^\ell + 8^\ell$ linear expectations certifies whether the supremum is $\le \varepsilon / 4$; part (1) guarantees termination.

*Proof of (1).* If (1) failed by $\delta > 0$ along $N_n \to \infty$, fix $R$ and $(u, v, w)$ along a subsequence and extract $\nu_{n_j} \Rightarrow \nu_\infty$ by Lemma 2.2. Complete windows in $[0, N_n)$ differ from all $N_n$ random cuts by at most $\frac{\ell - 1}{N_n} \to 0$, so Lemma 2.5 at $r = \ell$ gives limit discrepancy $0$, contradicting $\delta > 0$. This completes the proof of Theorem 2.1. $\square$

### 2.3 Corollary 2.7 (Invariant Joining Rigidity, Fixed-Lag Independence, and $\mathbb{F}_2$-Additive Relations)

**Status:** `Paper proof`.

1. **Rigidity of invariant cut joinings:** Without positive conditional bit entropy ($\alpha = 0$), $\mathcal{S}_{1,2}$ supports degenerate $\Phi_{1,2}$-invariant joinings, including the four fixed-parity combinations $(E^{(3)}, E^{(5)}) \in \{0^\infty, 1^\infty\}^2$ at $B = 0^\infty$ with $C_1 \in \{0, -1\}$ and $C_2 \in \{0, -1/3\}$ ($T_{3,1}(-1) = -1$, $T_{5,1}(-1/3) = -1/3$, equipping $(M_1, M_2)$ with a $1$-dimensional diagonal Haar joining whenever $(E^{(3)}, E^{(5)}) = (1^\infty, 1^\infty)$). Under any weak* cut limit $\nu_\infty$ of $\alpha$-admissible laws with $\alpha > 0$, Lemma 2.5 forces **exact product joining rigidity**:
   ```math
   \mathrm{proj}_{(R, W^{(1)}, W^{(2)})}(\nu_\infty) = \mathrm{proj}_R(\nu_\infty) \otimes \mathrm{Ber}(1/2)^{\mathbb{N}} \otimes \mathrm{Ber}(1/2)^{\mathbb{N}}.
   ```
2. **Arbitrary fixed-lag asymptotic independence vs initial-site identities:** At $(c_{0,1}, m_1, c_{0,2}, m_2) = (0, 1, 0, 1)$, sites $0$ and $1$ obey the **exact deterministic $\mathbb{F}_2$-additive relations**
   ```math
   E^{(3)}_0 \oplus E^{(5)}_0 = 0, \qquad E^{(3)}_0 \oplus E^{(3)}_1 \oplus E^{(5)}_1 = 0 \qquad \text{for every } B \in \{0, 1\}^{\mathbb{N}}
   ```
   (since $E^{(3)}_0 = E^{(5)}_0 = B_0$, while $B_0 = 0 \implies C_{1,1} = C_{1,2} = 0 \implies E^{(3)}_1 \oplus E^{(5)}_1 = 0$ and $B_0 = 1 \implies (C_{1,1}, C_{1,2}) = (2, 3) \implies E^{(3)}_1 \oplus E^{(5)}_1 = 1 = B_0$). These are purely **initial-site boundary relations** affecting $O(1)$ window starts. For **any** fixed integer lag $\tau \ge 0$, any width $\ell \ge 1$, and any $v, w \in \{0, 1\}^\ell$, summing the aligned width-$(\ell + \tau)$ paired frequency $f_N(E^{(3)}, E^{(5)}; v', w')$ over the $4^\tau$ completions $v' \in v\{0,1\}^\tau$ and $w' \in \{0,1\}^\tau w$ (differing from $N - \ell - \tau + 1$ lagged starts by at most $\tau$ boundary windows) yields exponential concentration of $\bigl|f_{N - \tau}(E^{(3)}, \mathsf{s}^\tau E^{(5)}; v, w) - 4^{-\ell}\bigr|$ (and symmetrically for $\tau < 0$). Likewise, every window $\mathbb{F}_2$-linear combination $\langle \alpha_0, B_{i:i+\ell} \rangle \oplus \langle \beta, E^{(3)}_{i:i+\ell} \rangle \oplus \langle \gamma, E^{(5)}_{i:i+\ell} \rangle$ with $(\beta, \gamma) \ne (0^\ell, 0^\ell)$ takes each value in $\{0, 1\}$ with asymptotic frequency $1/2$.

### 2.4 Comparison of Analytic Approaches

- **Direct $1$-step finite-graph expansion fails:** At fixed $(C_1, M_1, C_2, M_2)$, $B^N \mapsto (E^{(3)N}, E^{(5)N})$ is an injection from $2^N$ inputs into $4^N$ output pairs (image density $2^{-N}$), and whenever $C_{0,1} \equiv C_{0,2} \pmod 2$ the first output pair is restricted to $\{(0, 0), (1, 1)\}$ with probability $1$. Averaging over random cuts is essential.
- **Marginal union bounds fail on mixed characters:** Bounding $\Pr(|f_N(E^{(3)}; v) - 2^{-\ell}| > \varepsilon)$ and $\Pr(|f_N(E^{(5)}; w) - 2^{-\ell}| > \varepsilon)$ separately leaves all $(2^\ell - 1)^2$ mixed Walsh averages untouched.
- **Stationary cut + mod-$8$ determinant character contraction + conditional subblock Hoeffding succeeds:** Our $3$-step mod-$8$ determinant certificate (Lemma 2.3) contracts every non-$2$-torsion character of $(\mathbb{Z}/2^{r-2}\mathbb{Z})^2$ directly at finite $N$ via the past filtration $\mathcal{F}_{\iota, s}$, avoiding unknown multi-dimensional $2$-adic Weyl/Fourier constants while still delivering uniform exponential block tails and LP-computable thresholds $(L, b, N_0)$.

---

## 3. General Distinct Multipliers and the Opposite-Coset Equal-Multiplier Theorem

### 3.1 Lemma 3.1 (Midpoint-Convexity Collinearity Descent and Exact Collinearity Locus)

**Status:** `Paper proof`.

Let $(a_1, c_1), (a_2, c_2) \in (\mathbb{Z}_2^\times)^2$ be odd $2$-adic parameters with $|a_1| \ge 3$ and $|a_2| \ge 3$ (when integer-valued, i.e. $a_j \notin \{+1, -1\}$). For each $k \ge 1$, let $Z_k \subseteq (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ denote the clopen set of joint states $\omega = (C_1, M_1, C_2, M_2)$ for which the $2^k$ odd-step count vectors $\bigl\{\vec{J}_k(\omega; u) = (J_{k,1}(u), J_{k,2}(u)) : u \in \{0, 1\}^k\bigr\} \subset \mathbb{Z}^2$ are collinear.

1. **Monotone descent $Z_{k+1} \subseteq Z_k$:** For every $m \ge 1$ and every prefix $w \in \{0, 1\}^m$, as the next bit $b \in \{0, 1\}$ varies, both $E^{(1)}_m(wb)$ and $E^{(2)}_m(wb)$ take the values $0$ and $1$ once each, giving the exact midpoint identity
   ```math
   \frac{1}{2}\Bigl(\vec{J}_{m+1}(\omega; w0) + \vec{J}_{m+1}(\omega; w1)\Bigr) = \vec{J}_m(\omega; w) + \left(\frac{1}{2},\; \frac{1}{2}\right).
   ```
   Moreover, $\vec{J}_m(\omega; u1) - \vec{J}_m(\omega; u0)$ equals $\pm(1, 1)$ when $C_{m-1, 1}(u) \equiv C_{m-1, 2}(u) \pmod 2$ and $\pm(1, -1)$ when $C_{m-1, 1}(u) \not\equiv C_{m-1, 2}(u) \pmod 2$, so $\{\vec{J}_m(\omega; w) : w \in \{0, 1\}^m\}$ always contains at least two distinct points. Consequently, if $\{\vec{J}_{m+1}(\omega; u)\}$ lies on an affine line $L_{m+1} \subset \mathbb{R}^2$, then $\{\vec{J}_m(\omega; w)\}$ lies on the unique parallel affine line $L_m = L_{m+1} - (\frac{1}{2}, \frac{1}{2})$, proving $Z_{m+1} \subseteq Z_m$.
2. **Exact infinite-horizon collinearity locus:**
   ```math
   \bigcap_{k=1}^\infty Z_k = \begin{cases} \emptyset, & \text{if } a_1 \ne a_2, \\ \mathcal{D}_{a_1, c_1, c_2} := \bigl\{(C_1, M_1, \lambda C_1, \lambda M_1) : C_1 \in \mathbb{Z}_2,\; M_1 \in \mathbb{Z}_2^\times\bigr\}\; (\lambda := c_2 c_1^{-1}), & \text{if } a_1 = a_2. \end{cases}
   ```

*Proof.* (1) is proved above. For (2), if $\omega \in \bigcap_{k=1}^\infty Z_k$, then by (1) all lines $L_1, L_2, \dots$ share one nonzero direction vector $\vec{v}_*$. Since $(1, 1)$ and $(1, -1)$ are linearly independent ($\det = -2 \ne 0$) and $\vec{J}_{i+1}(\omega; w1) - \vec{J}_{i+1}(\omega; w0) \in L_{i+1} - L_{i+1} = \mathbb{R}\vec{v}_*$ for every $i \ge 0$ and $w \in \{0, 1\}^i$:
- Either $\vec{v}_* \parallel (1, 1)$, forcing $C_{i,1}(w) \equiv C_{i,2}(w) \pmod 2$ for all $i, w$ and hence **$E^{(1)}(B) = E^{(2)}(B)$ for all $B \in \{0, 1\}^{\mathbb{N}}$**;
- Or $\vec{v}_* \parallel (1, -1)$, forcing $C_{i,1}(w) \not\equiv C_{i,2}(w) \pmod 2$ for all $i, w$ and hence **$E^{(2)}(B) = \overline{E^{(1)}(B)}$ for all $B \in \{0, 1\}^{\mathbb{N}}$**.

In [`Controls.md`](Controls.md) Propositions 1.1–1.2, we prove purely algebraically from $q^{(j)}$ on $\{0^\infty, 10^\infty, 110^\infty, 010^\infty\}$ that $E^{(2)}(B) = \overline{E^{(1)}(B)}$ ($\forall B$) forces $a_1 = a_2 = 1$ (excluded here), while $E^{(1)}(B) = E^{(2)}(B)$ ($\forall B$) holds if and only if $a_1 = a_2$ and $(c_2, C_2, M_2) = \lambda (c_1, C_1, M_1)$ with $\lambda = c_2 c_1^{-1} \in \mathbb{Z}_2^\times$. $\square$

### 3.2 Theorem 3.2 (General Distinct-Multiplier and Opposite-Coset Equal-Multiplier Joint Concentration)

**Status:** `Paper proof`.

Let $(a_1, c_1), (a_2, c_2)$ be odd integers with $|a_1| \ge 3$ and $|a_2| \ge 3$, and set $h_j := v_2(a_j^2 - 1) \ge 3$.

1. **All distinct multiplier pairs ($a_1 \ne a_2$):** By Lemma 3.1(2) and compactness of $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$, there exists a finite precision $k_* = k_*(a_1, c_1, a_2, c_2) \ge 1$ with $Z_{k_*} = \emptyset$, and hence a finite cap $v_* := \max_{\bar{\omega} \bmod 2^{k_*}} \min_{d \ne 0} v_2(d) < \infty$ on the minimal $2$-adic valuation of nonzero $2 \times 2$ determinants of $\vec{J}_{k_*}(\bar{\omega}; \cdot)$ (for instance $(k_*, v_*) = (3, 1)$ for $(3,1)$ & $(-3,1)$, $(3,1)$ & $(9,1)$, $(5,1)$ & $(7,1)$, and $(k_*, v_*) = (4, 0)$ for $(3,1)$ & $(7,1)$, certified in [`verify.py`](verify.py) Check 2). For $r \ge \max(h_1, h_2) + v_* + 1$, $\operatorname{ord}_{2^r}(a_j) = M_j := 2^{r - h_j + 1}$. Writing characters of $(\mathbb{Z}/M_1\mathbb{Z}) \times (\mathbb{Z}/M_2\mathbb{Z})$ over the common denominator $M := \max(M_1, M_2)$, Cramer's rule annihilates every character outside the $2^{2 v_*}$-element $2^{v_*}$-torsion subgroup in $\nu_\infty$, bounding every joint slope atom by $2^{2 v_*} / (M_1 M_2) = 2^{-(2r - (2 v_* + h_1 + h_2 - 2))}$ and yielding $H(U_{r,1}, U_{r,2} \mid P^r) \ge 2r - (2 v_* + h_1 + h_2 - 2) - o(r)$. Therefore **Theorem 2.1 holds verbatim across all incoming states $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ and all $R \in \{B, E^{(1)}, E^{(2)}\}$ for every distinct pair $a_1 \ne a_2$ with $|a_1|, |a_2| \ge 3$**.
2. **Equal multipliers with disjoint slope cosets ($a_1 = a_2 = a$, $|a| \ge 3$, $(m_2 m_1^{-1})(c_2 c_1^{-1})^{-1} \notin \overline{\langle a \rangle} \subset \mathbb{Z}_2^\times$):** All-state uniformity on $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ **fails** because every state in $\mathcal{D}_{a, c_1, c_2}$ yields $E^{(1)} = E^{(2)}$ identically. However, the compact clopen $\Phi_{1,2}$-invariant reachable-coset cylinder
   ```math
   \mathcal{K}_{\mathrm{reach}}(m_1, m_2) := \bigl\{(C_1, M_1, C_2, M_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2 : M_1 \in m_1 \overline{\langle a \rangle},\; M_2 \in m_2 \overline{\langle a \rangle}\bigr\}
   ```
   contains $(c_{0,1}, m_1, c_{0,2}, m_2)$ and **every** jointly reachable later state, while satisfying $\mathcal{K}_{\mathrm{reach}}(m_1, m_2) \cap \mathcal{D}_{a, c_1, c_2} = \emptyset$. By Lemma 3.1(2) and compactness of $\mathcal{K}_{\mathrm{reach}}(m_1, m_2)$, $Z_{k_*} \cap \mathcal{K}_{\mathrm{reach}}(m_1, m_2) = \emptyset$ for a finite $k_*$ (concretely $(k_*, v_*) = (4, 0)$ across all $4,096$ mod-$16$ states in $\langle 3 \rangle \times \langle 3 \rangle$ for the reflected pair $(3, 1, 0, 1)$ vs $(3, -1, 0, 1) \simeq (3, 1, 0, -1)$), so **Theorem 2.1 holds uniformly over all $S_0 \in \mathcal{K}_{\mathrm{reach}}(m_1, m_2)$**.

---

## 4. Reproducing the Finite Certificate

From `notes/phase92/Partners/`, run with Python 3.10 or later:

```sh
python -I -B verify.py
python -I -B -O verify.py
```

Both standard-output byte streams must match [`expected.txt`](expected.txt) byte-for-byte with LF line endings. The script uses only the Python standard library, zero floating-point operations, and zero `assert` statements. See [`Controls.md`](Controls.md) for the exact equivalence/coalescence classification and source attribution, and [`Editing.md`](Editing.md) for the joint-test sparse editor and single-record forced-header codec.
