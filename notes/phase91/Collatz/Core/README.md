# Phase 91 · Collatz Transfer Core: Affine Cut Mechanics, Two-Sided Conditional-Bit Joint Normality, and Short-Block Editing Interface

## Scope and Evidence Separation

This directory establishes the self-contained mathematical core and frozen interfaces for Phase 91's shortcut Collatz transfer results:

- **`Kernel-verified` (Lean 4 finite core):** Finite integer and `List Bool` theorems in [`NormalityChecker/Phase91CollatzCut.lean`](../../../../NormalityChecker/Phase91CollatzCut.lean) — exact affine cut lifting (`shortcutTIter_lift`), elementwise parity agreement (`encodePrefix_getElem_eq_parity`, `encodePrefix_getElem_eq_parity_zero`), slope formula (`encodePrefix_slope`, `odd_slope_preserved`), two-sided prefix bijection (`decodePrefix_encodePrefix`, `encodePrefix_decodePrefix`), integer state bounds (`cutState_bounds`, `cutState_bounds_zero_one`), simultaneous word-count reversal equivariance (`wordWindowCount_reverse`, `jointWindowCount_reverse`), and equivalence of the fast observed-window discrepancy check with exhaustive brute-force counting (`observedBlockPasses_eq_bruteForceBlockPasses`). Replay metadata and axiom audit live in [`LeanReplay.md`](LeanReplay.md).
- **`Paper proof` (self-contained analytic probability and complexity arguments):** Complete reconstruction and adversarial audit of the two-sided conditional-bit joint normality theorem (§2), edge-case and adversarial counterexample audit (§2.5), and the frozen `C2` short-block editor, role-swapped parity-prescribed editor, causal online certificate search (`C2.4`), and multi-affine complexity distinction (`C2.5`) (§3). Zero unproved theorems are imported into any result labeled `Paper proof`.
- **`Finite certificate` (exact integer/rational Python suite):** [`check.py`](check.py), [`c2_reference.py`](c2_reference.py), [`c2_oracle.py`](c2_oracle.py), and [`expected.txt`](expected.txt) (zero `assert`, zero floating-point operations). Finite computations serve exclusively as finite sanity diagnostics and exact finite witnesses; they never establish asymptotic normality.
- **Peer-review disclaimer:** All verification and adversarial review recorded in this research package is internal and cross-model review; it is **not** independent human peer review. Source provenance and shared-mechanism credit are recorded in [`Provenance.md`](Provenance.md).

---

## 1. Exact Affine Cut Mechanics, Prefix Bijection, and Reversal Equivariance

### 1.1 Definitions and Notation

Let $T : \mathbb{Z}_2 \to \mathbb{Z}_2$ denote the shortcut Collatz map on $2$-adic integers (restricting to $\mathbb{Z} \subset \mathbb{Z}_2$ as the ordinary shortcut Collatz map):

```math
T(y) := \begin{cases} y/2, & y \equiv 0 \pmod 2, \\ (3y + 1)/2, & y \equiv 1 \pmod 2. \end{cases}
```

To prevent symbol collisions across downstream prime, continuing-carry, and editing packages, we use uniform row symbols throughout Phase 91:

- $B = (B_0, B_1, \dots) \in \{0,1\}^{\mathbb{N}}$ (or $B^n = (B_0, \dots, B_{n-1}) \in \{0,1\}^n$): the **low-to-high binary digit stream**, with finite integer prefixes $X_i := \sum_{h<i} 2^h B_h \in \{0, \dots, 2^i - 1\}$ ($X_0 = 0$) and $2$-adic value $d(B) := \sum_{i=0}^\infty 2^i B_i \in \mathbb{Z}_2$.
- $E = (E_0, E_1, \dots) \in \{0,1\}^{\mathbb{N}}$ (or $E^n = (E_0, \dots, E_{n-1}) \in \{0,1\}^n$): the **shortcut parity stream** attached to an offset $c \in \mathbb{Z}_2$ and an odd slope $m \in \mathbb{Z}_2^\times = 1 + 2\mathbb{Z}_2$, defined on finite prefixes by $E_i := T^i(c + m X_n) \bmod 2$ ($0 \le i < n$) and on infinite streams by $E_i := T^i(c + m d(B)) \bmod 2$ ($i \ge 0$).
- $P_i := (B_i, E_i) \in \{0,1\}^2$: the aligned digit-parity pair at coordinate $i$, with prefix $P^r := (P_0, \dots, P_{r-1})$.
- $(R, W) \in \{(B, E), (E, B)\}$: the designated **sampled (or edited) row** $R$ and its **coupled partner row** $W$.
- $[x]_{2^r} \in \{0, \dots, 2^r - 1\}$: the least nonnegative residue of $x \in \mathbb{Z}_2$ modulo $2^r$.

For equal-length binary words $u, v \in \{0,1\}^\ell$ and block length $n \ge \ell$, the overlapping complete-window counts and empirical proportions are

```math
N_R(u) := \#\{0 \le i \le n - \ell : R_{i:i+\ell} = u\}, \qquad f_n(R; u) := \frac{N_R(u)}{n - \ell + 1},
```

```math
N_{R,W}(u, v) := \#\{0 \le i \le n - \ell : R_{i:i+\ell} = u,\ W_{i:i+\ell} = v\}, \qquad f_n(R, W; u, v) := \frac{N_{R,W}(u, v)}{n - \ell + 1}.
```

When $|u| = \ell_1$ and $|v| = \ell_2$ have unequal lengths, joint normality of $(R, W) \in (\{0,1\}^2)^{\mathbb{N}}$ in base $4$ is equivalent to $f_n(R, W; u, v) \to 4^{-\ell}$ for all equal-length pairs of length $\ell = \max(\ell_1, \ell_2)$, obtained by summing over the $2^{\ell - \min(\ell_1, \ell_2)}$ completions of the shorter word (differing from $n - \ell + 1$ aligned starts by at most $\frac{\ell - 1}{n - \ell + 1} \to 0$).

### 1.2 Theorem 1.1 (Exact Affine Cut Recurrence, Precision Survival, Prefix Bijection, and State Bounds)

**Status:** Finite integer specializations `Kernel-verified` in `NormalityChecker.Phase91CollatzCut`; $2$-adic boundary extension `Paper proof`.

Let $c \in \mathbb{Z}_2$, $m \in \mathbb{Z}_2^\times$, and $B = (B_0, B_1, \dots) \in \{0,1\}^{\mathbb{N}}$. Define $C_0 := c$, $M_0 := m$, $J_0 := 0$, and for $i \ge 0$:

```math
E_i := (C_i + M_i B_i) \bmod 2, \qquad 2 C_{i+1} := 3^{E_i}(C_i + M_i B_i) + E_i, \qquad M_{i+1} := 3^{E_i} M_i, \qquad J_{i+1} := J_i + E_i.
```

Then for every $i \ge 0$ and every suffix $z \in \mathbb{Z}_2$ (in particular every $z \in \mathbb{Z}$):

1. **Affine lifting identity and suffix independence of parities (`shortcutTIter_lift`, `encodePrefix_getElem_eq_parity`):**
   ```math
   T^i\bigl(c + m(X_i + 2^i z)\bigr) = C_i + M_i z, \qquad C_i = T^i(c + m X_i), \qquad M_i = m 3^{J_i} \in \mathbb{Z}_2^\times,
   ```
   and for every $n > i$, $T^i\bigl(c + m(X_n + 2^n z)\bigr) \bmod 2 = E_i$, independent of future digits $B_{i+1}, \dots, B_{n-1}$ and suffix $z$.
2. **Exact $2$-adic precision survival:** For every $r \ge 1$, the residues $([C_i]_{2^r}, [M_i]_{2^r})$ and $B_i$ uniquely determine $E_i$, $[M_{i+1}]_{2^r}$, and $[C_{i+1}]_{2^{r-1}}$ (losing at most $1$ bit of offset precision per step). Hence $(E_i, \dots, E_{i+L-1})$ depends solely on $([C_i]_{2^L}, [M_i]_{2^L})$ and $(B_i, \dots, B_{i+L-1})$.
3. **Compatible prefix bijection (`decodePrefix_encodePrefix`, `encodePrefix_decodePrefix`):** Because $M_i = m 3^{J_i}$ is odd, $M_i \equiv 1 \pmod 2$ and
   ```math
   E_i = (C_i + B_i) \bmod 2 = (C_i \bmod 2) \oplus B_i, \qquad B_i = (C_i \bmod 2) \oplus E_i.
   ```
   For every $n \ge 1$, the prefix map $\Psi_{c,m}^{(n)} : \{0,1\}^n \to \{0,1\}^n$, $B^n \mapsto E^n$, is a bijection compatible with prefix truncation. Passing to the projective limit over $n \ge 1$, $\Psi_{c,m}^{(\infty)} : \{0,1\}^{\mathbb{N}} \to \{0,1\}^{\mathbb{N}}$ is a homeomorphism. Writing $w_\infty := \Psi_{0,1}^{(\infty)} \circ d^{-1} : \mathbb{Z}_2 \to \{0,1\}^{\mathbb{N}}$ and $q := w_\infty^{-1} : \{0,1\}^{\mathbb{N}} \to \mathbb{Z}_2$ (with finite truncation $q_r : \{0,1\}^r \to \mathbb{Z}/2^r\mathbb{Z}$ given by $q_r(v) := d_r\bigl((\Psi_{0,1}^{(r)})^{-1}(v)\bigr)$, where $d_r(u) := \sum_{j<r} 2^j u_j \bmod 2^r$), every cut $i \ge 0$ satisfies
   ```math
   q(\mathsf{s}^i E) = C_i + M_i d(\mathsf{s}^i B), \qquad q_r(E_{i:i+r}) \equiv C_i + M_i d_r(B_{i:i+r}) \pmod{2^r}.
   ```
4. **Exact integer state bounds (`cutState_bounds`, `cutState_bounds_zero_one`):** If $(c, m) \in \mathbb{Z}^2$ satisfies $0 \le c < 2m$ and $m \ge 1$, then $0 \le C_i < 2 M_i$ and $M_i \ge 1$ for all $i \ge 0$. In particular, at $(c, m) = (0, 1)$, $0 \le C_i < 2 \cdot 3^{J_i}$ for all $i \ge 0$. For arbitrary $(c, m) \in \mathbb{Z}^2$ with $m$ odd, $|C_i| \le (|c| + 2|m|) 3^i$ and $|M_i| \le |m| 3^i$.

*Proof.*
(1) Induction on $i$. At $i = 0$, $X_0 = 0$, $C_0 = c$, $M_0 = m = m 3^0$, and $T^0(c + m z) = c + m z$. Assuming the identity at $i$, write $X_{i+1} + 2^{i+1} z = X_i + 2^i(B_i + 2z)$. Applying the hypothesis at $z' = B_i + 2z$ yields

```math
T^i\bigl(c + m(X_{i+1} + 2^{i+1} z)\bigr) = C_i + M_i(B_i + 2z) = (C_i + M_i B_i) + 2 M_i z.
```

Reducing modulo $2$ gives parity $(C_i + M_i B_i) \bmod 2 = E_i$, independent of $z$. If $E_i = 0$, $C_i + M_i B_i \in 2\mathbb{Z}_2$ and $T$ divides by $2$, giving $\frac{C_i + M_i B_i}{2} + M_i z = C_{i+1} + M_{i+1} z$. If $E_i = 1$, $C_i + M_i B_i \in 1 + 2\mathbb{Z}_2$ and $T(y) = (3y+1)/2$, giving $\frac{3(C_i + M_i B_i) + 1}{2} + 3 M_i z = C_{i+1} + M_{i+1} z$. Setting $z = 0$ gives $C_{i+1} = T^{i+1}(c + m X_{i+1})$, and $M_{i+1} = 3^{E_i} M_i = m 3^{J_{i+1}} \in \mathbb{Z}_2^\times$. For $n > i$, writing $X_n + 2^n z = X_{i+1} + 2^{i+1}(\sum_{h=i+1}^{n-1} 2^{h-i-1} B_h + 2^{n-i-1} z)$ shows $T^i(c + m(X_n + 2^n z)) \bmod 2 = E_i$.

(2) Since $2 C_{i+1} = 3^{E_i}(C_i + M_i B_i) + E_i$ is even, knowing $(C_i, M_i) \pmod{2^r}$ and $B_i$ fixes $E_i$, fixes $2 C_{i+1} \pmod{2^r}$ and hence $C_{i+1} \pmod{2^{r-1}}$, and fixes $M_{i+1} = 3^{E_i} M_i \pmod{2^r}$. Iterating $L$ steps from $r = L$ down to $r = 1$ proves (2).

(3) Since $M_i \equiv 1 \pmod 2$, $E_i \equiv C_i + B_i \pmod 2$. Given $(c, m)$ and $E^n$, induction over $i = 0, \dots, n - 1$ recovers $B_i = (C_i \bmod 2) \oplus E_i$ and then $(C_{i+1}, M_{i+1})$ uniquely, inverting $\Psi_{c,m}^{(n)}$. Taking $z = d(\mathsf{s}^i B)$ in (1) gives $T^i(c + m d(B)) = C_i + M_i d(\mathsf{s}^i B)$, whose parity stream is $\mathsf{s}^i E$, so $q(\mathsf{s}^i E) = C_i + M_i d(\mathsf{s}^i B)$; reducing modulo $2^r$ and using (2) at $(0,1)$ gives $q_r(E_{i:i+r}) \equiv C_i + M_i d_r(B_{i:i+r}) \pmod{2^r}$.

(4) Suppose $0 \le C_i \le 2 M_i - 1$ and $M_i \ge 1$ in $\mathbb{Z}$. Put $V_i := C_i + M_i B_i \in [0, 3 M_i - 1]$. If $E_i = 0$, $C_{i+1} = V_i / 2 \le (3 M_i - 1)/2 < 2 M_i = 2 M_{i+1}$. If $E_i = 1$, $C_{i+1} = (3 V_i + 1)/2 \le (9 M_i - 2)/2 < 6 M_i = 2(3 M_i) = 2 M_{i+1}$. In both cases $0 \le C_{i+1} < 2 M_{i+1}$ and $M_{i+1} \ge M_i \ge 1$. The general bound $|C_i| \le (|c| + 2|m|) 3^i$ follows immediately by triangle inequality. $\square$

**Worked checks (verified in `check.py` Check 1):**
- **$B = 0^\infty$ at $(0, 1)$ ($d(B) = 0$):** $C_i = 0$, $M_i = 1$, and $E = 0^\infty$ (missing `1`).
- **$B = 110^\infty$ at $(0, 1)$ ($d(B) = 3$):** $X_i = 3$ for all $i \ge 2$. The shortcut orbit of $3$ is $3\ (1) \to 5\ (1) \to 8\ (0) \to 4\ (0) \to 2\ (0) \to 1\ (1) \to 2\ (0) \to 1\ (1) \to \dots$, so $E = 11000(10)^\infty$, where $f_N(E; 1) \to 1/2$ and $f_N(E; 11) = 1/(N-1) > 0$ for every $N \ge 2$, yet $f_N(E; 11) \to 0 \ne 1/4$!
- **Asymmetric finite checks:** At $(0,1)$, $x = 5$ ($B^3 = \texttt{101}$) gives $5 \to 8 \to 4$, $E^3 = \texttt{100} \ne (E^3)^{\mathrm{rev}}$; at $(-7, 5)$, $x = 6$ ($B^5 = \texttt{01100}$, $c + m x = 23$) gives $23 \to 35 \to 53 \to 80 \to 40$, $E^5 = \texttt{11100}$, and at cut $i = 2$ ($X_2 = 2, J_2 = 2$), $C_2 = 8, M_2 = 45, z = 1$ gives $C_2 + M_2 z = 53 = T^2(23)$.

### 1.3 Proposition 1.2 (Simultaneous Reversal Equivariance and Block Concatenation Accounting)

**Status:** (1) `Kernel-verified` (`wordWindowCount_reverse`, `jointWindowCount_reverse`); (2) `Paper proof`.

1. **Exact reversal equivariance:** For any equal-length binary words $R, W \in \{0,1\}^n$ and equal-length query words $u, v \in \{0,1\}^\ell$, write $x^{\mathrm{rev}} := (x_{|x|-1}, \dots, x_0)$. Then
   ```math
   N_{R^{\mathrm{rev}}}(u) = N_R(u^{\mathrm{rev}}), \qquad N_{R^{\mathrm{rev}}, W^{\mathrm{rev}}}(u, v) = N_{R, W}(u^{\mathrm{rev}}, v^{\mathrm{rev}}).
   ```
2. **Concatenated block discrepancy accounting:** Suppose $(R, W) = (R^{(1)} R^{(2)} \cdots, W^{(1)} W^{(2)} \cdots)$ concatenates aligned blocks of lengths $m_1, m_2, \dots \ge \ell$. At prefix cut $N = \sum_{t=1}^{K-1} m_t + r$ ($0 \le r < m_K$), any $\{0,1\}$-valued width-$\ell$ window observable $\psi$ with prefix average $\bar{\psi}_N$ over the $N - \ell + 1$ complete windows and block-internal averages $\bar{\psi}^{(t)}$ satisfies
   ```math
   \left|\bar{\psi}_N - \frac{1}{N - \ell + 1}\sum_{t=1}^{K-1} (m_t - \ell + 1)\bar{\psi}^{(t)}\right| \le \frac{K(\ell - 1) + m_K}{N - \ell + 1}.
   ```

*Proof.* (1) Reflection $j \mapsto n - \ell - j$ bijects $\{0, \dots, n - \ell\}$ onto itself and maps $(R^{\mathrm{rev}})_{j:j+\ell}$ to $(R_{n-\ell-j : n-j})^{\mathrm{rev}}$ (`slice_reverse`). (2) The $(N - \ell + 1) - \sum_{t=1}^{K-1} (m_t - \ell + 1) = (K - 1)(\ell - 1) + r \le K(\ell - 1) + m_K$ omitted window starts cross block seams or lie in the incomplete $K$-th block, each bounded by $|\psi| \le 1$. $\square$

---

## 2. The Two-Sided Conditional-Bit Joint Normality Theorem and Edge-Case Audit

### 2.1 Logical Hierarchy of the Bad-Block Bounds

Fix width $\ell \ge 1$ and tolerance $\varepsilon > 0$. For block length $N \ge \ell$, incoming state $(c_N, m_N) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$, and sampled/partner assignment $(R, W) \in \{(B, E), (E, B)\}$ coupled via $E^N = \Psi_{c_N, m_N}^{(N)}(B^N)$, define the bad-block event

```math
\mathcal{B}_{N, \ell, \varepsilon}(c_N, m_N; R) := \Bigl\{\exists u, v \in \{0,1\}^\ell : \bigl|f_N(W; v) - 2^{-\ell}\bigr| > \varepsilon \;\text{ or }\; \bigl|f_N(R, W; u, v) - 2^{-\ell} f_N(R; u)\bigr| > \varepsilon\Bigr\}.
```

Write $R_{-i} := (R_0, \dots, R_{i-1}, R_{i+1}, \dots, R_{N-1})$ for all sampled bits **except** bit $i$. Downstream consumers use three nested specializations of Theorem 2.2:

1. **A2(i) · Fair counting ($\alpha = 1/2$, $R = B$ uniform on $\{0,1\}^N$):** $\#\mathcal{B}_{N, \ell, \varepsilon}(c_N, m_N; B) \le C(\ell, \varepsilon) 2^N e^{-b(\ell, \varepsilon) N}$ uniformly in $(c_N, m_N) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$. Consumed by reset prime/reciprocal companions (`../Primes/README.md` Part I) and continuing reciprocal-prime transfer (`../Primes/README.md` Part II), both at $(0, 1)$, with **zero** prime-bit independence assumption.
2. **A2(ii) · Independent biased bits ($R \in \{B, E\}$, $R_0, \dots, R_{N-1}$ independent with $\Pr(R_i = 1) = p_i \in [\alpha, 1 - \alpha]$):** Independence gives $\Pr(R_i = 1 \mid R_{-i}) = p_i \in [\alpha, 1 - \alpha]$ immediately. Notice that the polynomial-time short-block editor `C2` (§3) uses **only the in-probability form A2(ii)(a)** ($\sup \Pr(\mathcal{B}_{N, \ell, \varepsilon}) \to 0$), whereas dyadic long-block editing (`C1`) uses the exponential form **A2(ii)(b)** ($\le e^{-bN}$).
3. **A2(iii) · Full two-sided conditional-bit theorem ($R \in \{B, E\}$, correlated laws with $\Pr(R_i = b' \mid C_0, M_0, R_{-i}) \ge \alpha$ a.s.):** Proved in Theorem 2.2 below, requiring **no** limiting-frequency or ergodicity assumption on $R$ and uniform over all predetermined incoming state distributions $(C_0, M_0) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$.

### 2.2 Theorem 2.2 (Two-Sided Conditional-Bit Block Concentration, Uniform in Incoming State)

**Status:** `Paper proof` (self-contained from Theorem 1.1, sequential weak* compactness on a compact metric space, finite-alphabet Shannon entropy, $\operatorname{ord}_{2^r}(3) = 2^{r-2}$, and Azuma–Hoeffding).

Fix $\alpha \in (0, 1/2]$, $\ell \ge 1$, and $\varepsilon > 0$. There exist constants $b = b(\alpha, \ell, \varepsilon) > 0$ and $N_0 = N_0(\alpha, \ell, \varepsilon) \ge \ell$ depending **only** on $(\alpha, \ell, \varepsilon)$ such that for every $N \ge N_0$, either choice of sampled row $R \in \{B, E\}$, every predetermined random incoming state $(C_0, M_0) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$ (in particular every deterministic $(c_N, m_N) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$), and every joint law of $(C_0, M_0, R^N)$ satisfying

```math
\Pr(R_i = b' \mid C_0, M_0, R_{-i}) \ge \alpha \quad \text{almost surely for all } 0 \le i < N \text{ and } b' \in \{0, 1\},
```

the coupled partner row $W^N$ satisfies

```math
\Pr\bigl(\mathcal{B}_{N, \ell, \varepsilon}(C_0, M_0; R)\bigr) \le e^{-b N}.
```

Moreover, for any rational $\alpha \in (0, 1/2]$ and rational $\varepsilon \in (0, 1]$, a valid triple $(L, b, N_0)$ can be certified by a terminating finite rational linear-programming search (reducing to exact finite enumeration at $\alpha = 1/2$), although compactness yields no closed-form upper bound on $L(\alpha, \ell, \varepsilon)$.

### 2.3 Complete Reconstructed Proof of Theorem 2.2

Conditioning on $(C_0, M_0) = (c_N, m_N)$ and integrating against the marginal distribution of $(C_0, M_0)$ reduces the random-state statement immediately to uniformity over all deterministic states $(c_N, m_N) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$. We establish the theorem via four self-contained lemmas (Lemmas 2.3–2.6) and block Azuma–Hoeffding concentration.

#### Lemma 2.3 (Compactness and Shift Invariance at a Uniform Random Cut)

Define the compact metrizable $2$-adic cut space

```math
\mathcal{S} := \bigl\{(B, E, C, M) \in \{0,1\}^{\mathbb{N}} \times \{0,1\}^{\mathbb{N}} \times \mathbb{Z}_2 \times \mathbb{Z}_2^\times : q(E) = C + M d(B)\bigr\}
```

and the continuous shift-carry map $\Phi : \mathcal{S} \to \mathcal{S}$,

```math
\Phi(B, E, C, M) := \left(\mathsf{s} B,\; \mathsf{s} E,\; \frac{3^{E_0}(C + M B_0) + E_0}{2},\; 3^{E_0} M\right).
```

Given any lengths $N_k \to \infty$, deterministic states $(c_k, m_k) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$, row choice $R \in \{B, E\}$, and random words $R^{(k)} \in \{0,1\}^{N_k}$: extend $R^{(k)}$ by zeros beyond index $N_k - 1$ to $\tilde{R}^{(k)} \in \{0,1\}^{\mathbb{N}}$, set $\tilde{E}^{(k)} := \Psi_{c_k, m_k}^{(\infty)}(\tilde{B}^{(k)})$ if $R = B$ or $\tilde{B}^{(k)} := (\Psi_{c_k, m_k}^{(\infty)})^{-1}(\tilde{E}^{(k)})$ if $R = E$, so that $Z_k := (\tilde{B}^{(k)}, \tilde{E}^{(k)}, c_k, m_k) \in \mathcal{S}$ in both directions and agrees with $(B^{(k)}, E^{(k)})$ on coordinates $0, \dots, N_k - 1$ by Theorem 1.1(2)–(3). Draw $\iota_k \sim \mathrm{Unif}\{0, \dots, N_k - 1\}$ independently of $R^{(k)}$, and set $\nu_k := \mathcal{L}(\Phi^{\iota_k}(Z_k)) \in \mathcal{P}(\mathcal{S})$. Then $(\nu_k)$ has a weakly convergent subsequence $\nu_{k_j} \Rightarrow \nu_\infty$, and every weak subsequential limit $\nu_\infty$ is $\Phi$-invariant.

*Proof.* $\{0,1\}^{\mathbb{N}}$, $\mathbb{Z}_2$, and $\mathbb{Z}_2^\times = 1 + 2\mathbb{Z}_2$ are compact metrizable spaces, and $d, q : \{0,1\}^{\mathbb{N}} \to \mathbb{Z}_2$ and $2$-adic ring operations are continuous, so $\mathcal{S}$ is closed in a compact metrizable space, hence compact metrizable. On $\mathcal{S}$, reducing $q(E) = C + M d(B) \pmod 2$ gives $E_0 \equiv C + M B_0 \pmod 2$, so $3^{E_0}(C + M B_0) + E_0 \in 2\mathbb{Z}_2$, where division by $2$ is continuous into $\mathbb{Z}_2$; Theorem 1.1(1),(3) gives $\Phi(\mathcal{S}) \subseteq \mathcal{S}$. By sequential weak* compactness on the compact metric space $\mathcal{S}$, $(\nu_k)$ has a weakly convergent subsequence $\nu_{k_j} \Rightarrow \nu_\infty$. For any $F \in C(\mathcal{S})$, telescoping over $\iota_k \in \{0, \dots, N_k - 1\}$ gives

```math
\left|\int_{\mathcal{S}} (F \circ \Phi)\, d\nu_k - \int_{\mathcal{S}} F\, d\nu_k\right| = \frac{1}{N_k}\left|\mathbb{E}\bigl[F(\Phi^{N_k}(Z_k)) - F(Z_k)\bigr]\right| \le \frac{2\|F\|_\infty}{N_k} \longrightarrow 0.
```

Passing to the limit along $k_j$ gives $\int (F \circ \Phi)\, d\nu_\infty = \int F\, d\nu_\infty$ for every $F \in C(\mathcal{S})$, proving $\Phi$-invariance. $\square$

#### Lemma 2.4 (Asymptotic Full Slope Entropy at a Stationary Cut)

Let $(P_i, M_i)_{i \ge 0}$ be a stationary process with $P_i = (B_i, E_i) \in \{0,1\}^2$, $M_i \in \mathbb{Z}_2^\times$, and $M_{i+1} = 3^{E_i} M_i$. Put $U_r := [M_0]_{2^r} \in (\mathbb{Z}/2^r\mathbb{Z})^\times$ and $P^r := (P_0, \dots, P_{r-1})$ (all Shannon entropies $H(\cdot)$ in bits, base $2$).

1. **Vanishing mutual-information rate:** $H(U_r) - H(U_r \mid P^r) = o(r)$ as $r \to \infty$.
2. **Odd-step orbit bound:** For every $r \ge 3$ and every $t \in (\mathbb{Z}/2^r\mathbb{Z})^\times$, $\Pr(U_r = t,\ E_0 = 1) \le 4 \cdot 2^{-r}$.
3. **Full conditional slope entropy:** If $\Pr(E = 0^\infty) = 0$, then $H(U_r \mid P^r) = r - o(r)$ as $r \to \infty$.

*Proof.*
(1) By subadditivity $H(P^{r+s}) \le H(P^r) + H(P^s)$, the entropy rate $h := \lim_{r \to \infty} \frac{1}{r} H(P^r) = \inf_{r \ge 1} \frac{1}{r} H(P^r) \in [0, 2]$ exists. Fix any precision $k \ge 1$. Since $3$ is invertible modulo $2^k$ and $M_i = 3^{E_0 + \dots + E_{i-1}} M_0$, $(P^i, U_k)$ and $(P^i, [M_i]_{2^k})$ determine one another bijectively for every $i \ge 0$, so

```math
a_i^{(k)} := H(P_i \mid P^i, U_k) = H\bigl(P_i \mid P^i, [M_i]_{2^k}\bigr).
```

For $i \ge 1$, dropping $P_0$ from the conditioning cannot decrease conditional entropy, and stationarity shifts indices down by $1$:

```math
a_i^{(k)} = H\bigl(P_i \mid P_0, P_1, \dots, P_{i-1}, [M_i]_{2^k}\bigr) \le H\bigl(P_i \mid P_1, \dots, P_{i-1}, [M_i]_{2^k}\bigr) = H\bigl(P_{i-1} \mid P^{i-1}, [M_{i-1}]_{2^k}\bigr) = a_{i-1}^{(k)}.
```

Thus $(a_i^{(k)})_{i \ge 0}$ is nonincreasing, and its Cesàro mean $\frac{1}{r} H(P^r \mid U_k) = \frac{1}{r}\sum_{i=0}^{r-1} a_i^{(k)}$ converges as $r \to \infty$ (with $k$ fixed) to $\inf_{i \ge 0} a_i^{(k)}$. Since $H(P^r) - k \le H(P^r) - H(U_k) \le H(P^r \mid U_k) \le H(P^r)$, dividing by $r$ and letting $r \to \infty$ gives $\inf_{i \ge 0} a_i^{(k)} = h$, so $a_i^{(k)} \ge h$ for **all** $i \ge 0$ and $k \ge 1$. Setting $k = r$ and summing over $0 \le i < r$ gives $H(P^r \mid U_r) = \sum_{i=0}^{r-1} a_i^{(r)} \ge r h$, so

```math
0 \le H(U_r) - H(U_r \mid P^r) = H(P^r) - H(P^r \mid U_r) \le H(P^r) - r h = o(r).
```

(2) By stationarity of $M_0$ and $M_1 = 3^{E_0} M_0$, for every $t \in (\mathbb{Z}/2^r\mathbb{Z})^\times$,

```math
\Pr(U_r = t, E_0 = 0) + \Pr(U_r = t, E_0 = 1) = \Pr([M_0]_{2^r} = t) = \Pr([M_1]_{2^r} = t) = \Pr(U_r = t, E_0 = 0) + \Pr([3 M_0]_{2^r} = t, E_0 = 1).
```

Cancelling $\Pr(U_r = t, E_0 = 0)$ gives $\Pr(U_r = t, E_0 = 1) = \Pr(U_r = [3^{-1} t]_{2^r}, E_0 = 1)$, so $t \mapsto \Pr(U_r = t, E_0 = 1)$ is constant on each multiplicative orbit of $3$ in $(\mathbb{Z}/2^r\mathbb{Z})^\times$. At $r = 3$, $3^1 \equiv 3 \not\equiv 1 \pmod 8$ and $3^2 = 9 \equiv 1 \pmod 8$, so $\operatorname{ord}_8(3) = 2 = 2^{3-2}$. By induction on $j \ge 1$, $3^{2^j} \equiv 1 + 2^{j+2} \pmod{2^{j+3}}$ (base $j = 1$: $3^2 = 1 + 8$; step: $(1 + 2^{j+2} + 2^{j+3} s)^2 \equiv 1 + 2^{j+3} \pmod{2^{j+4}}$), so $\operatorname{ord}_{2^r}(3) = 2^{r-2}$ for all $r \ge 3$. Every orbit of $3$ in $(\mathbb{Z}/2^r\mathbb{Z})^\times$ therefore has size $2^{r-2}$, and since $\sum_t \Pr(U_r = t, E_0 = 1) = \Pr(E_0 = 1) \le 1$, each atom has mass at most $2^{-(r-2)} = 4 \cdot 2^{-r}$.

(3) Set $A_L := \{\exists i < L : E_i = 1\}$ and $p_L := \Pr(A_L) \to 1$ as $L \to \infty$. On $A_L$, the first index $i < L$ with $E_i = 1$ satisfies $M_i = M_0$, so $[M_i]_{2^r} = U_r$ and $E_i = 1$. By union bound, stationarity, and (2), for $r \ge 3$,

```math
\Pr(U_r = t, A_L) \le \sum_{i=0}^{L-1} \Pr([M_i]_{2^r} = t, E_i = 1) = L \Pr(U_r = t, E_0 = 1) \le 4 L \cdot 2^{-r}.
```

Whenever $p_L > 0$, $\Pr(U_r = t \mid A_L) \le \frac{4L}{p_L} 2^{-r}$, so $H(U_r) \ge H(U_r \mid \mathbf{1}_{A_L}) \ge p_L(r - \log_2(4L / p_L))$. Dividing by $r$, letting $r \to \infty$, and then $L \to \infty$ gives $\liminf_{r \to \infty} H(U_r)/r \ge 1$. Since $|(\mathbb{Z}/2^r\mathbb{Z})^\times| = 2^{r-1}$, $H(U_r) \le r - 1 < r$, giving $H(U_r) = r - o(r)$ and hence $H(U_r \mid P^r) = r - o(r)$ by (1). $\square$

#### Lemma 2.5 (First-Bit Flip Domination Implies Exact Conditional Product Rigidity)

Let $(B, E, C_0, M_0)$ be a $\Phi$-invariant random element of $\mathcal{S}$ with $\Pr(E = 0^\infty) = 0$, and fix $(R, W) \in \{(B, E), (E, B)\}$. For each $r \ge 1$, form $(R', W') \in \{0,1\}^r \times \{0,1\}^r$ by flipping coordinate $0$ of $R^r$ ($R'_0 := 1 - R_0$, $R'_j := R_j$ for $1 \le j < r$) and computing $W'$ from $R'$ under the **same** residues $(V_r, U_r) := ([C_0]_{2^r}, [M_0]_{2^r})$ via $\Psi_{V_r, U_r}^{(r)}$ or $(\Psi_{V_r, U_r}^{(r)})^{-1}$. If there exists $a \in (0, 1]$ independent of $r$ such that

```math
\mathcal{L}(R', W') \ge a \, \mathcal{L}(R^r, W^r) \qquad \text{pointwise on } \{0,1\}^r \times \{0,1\}^r \text{ for all } r \ge 1,
```

then for **every** $r \ge 1$ and all $u, v \in \{0,1\}^r$,

```math
\Pr(R^r = u,\ W^r = v) = \Pr(R^r = u) \cdot 2^{-r}, \qquad \Pr(W^r = v) = 2^{-r}.
```

*Proof.* Write $(B', E')$ for $(R', W')$ ordered as (digits, parities). By Theorem 1.1(3), subtracting $q_r(E^r) \equiv V_r + U_r d_r(B^r) \pmod{2^r}$ from $q_r(E') \equiv V_r + U_r d_r(B') \pmod{2^r}$ gives

```math
q_r(E') - q_r(E^r) \equiv U_r \bigl(d_r(B') - d_r(B^r)\bigr) \pmod{2^r}.
```

If $R = B$, $d_r(B') - d_r(B^r) \equiv \pm 1 \pmod{2^r} \in (\mathbb{Z}/2^r\mathbb{Z})^\times$. If $R = E$, $(q_r(v) \bmod 2) = v_0$ gives $q_r(E') - q_r(E^r) \equiv 1 \pmod 2$, and since $U_r$ is odd, $d_r(B') - d_r(B^r)$ is also odd, hence in $(\mathbb{Z}/2^r\mathbb{Z})^\times$. Thus $(P^r, W')$ uniquely determines $R'$ and $U_r \equiv (q_r(E') - q_r(E^r))(d_r(B') - d_r(B^r))^{-1} \pmod{2^r}$. Since $R'$ is a function of $P^r$, Lemma 2.4(3) gives

```math
H(W' \mid R') \ge H(W' \mid P^r) = H(W', U_r \mid P^r) \ge H(U_r \mid P^r) = r - o(r).
```

Conversely, writing $\mathcal{L}(R', W') = a \, \mathcal{L}(R^r, W^r) + (1 - a)\lambda$ via an auxiliary coin $Z \sim \mathrm{Bernoulli}(a)$ yields

```math
H(W' \mid R') \le H(W', Z \mid R') = H(Z \mid R') + H(W' \mid R', Z) \le 1 + a H(W^r \mid R^r) + (1 - a) r,
```

so $a(r - H(W^r \mid R^r)) \le 1 + o(r)$ and $H(W^r \mid R^r) = r - o(r)$. By shift invariance of $(R, W)$, $f(r) := H(W^r \mid R^r)$ satisfies $f(r + s) \le f(r) + f(s)$, so $\frac{f(kr)}{kr} \le \frac{f(r)}{r} \le 1$ for every $k \ge 1$; sending $k \to \infty$ forces **exact equality** $H(W^r \mid R^r) = r$ for every $r \ge 1$. Strict concavity of Shannon entropy forces $\Pr(W^r = v \mid R^r = u) = 2^{-r}$ whenever $\Pr(R^r = u) > 0$, and summing over $u$ yields $\Pr(W^r = v) = 2^{-r}$. $\square$

#### Lemma 2.6 (Uniform Convergence of Expected Signed Discrepancies)

Fix $\alpha \in (0, 1/2]$ and $\ell \ge 1$. As $N \to \infty$,

```math
\sup \max_{u, v \in \{0,1\}^\ell} \Bigl(\bigl|\mathbb{E}[f_N(W; v)] - 2^{-\ell}\bigr|,\; \bigl|\mathbb{E}[f_N(R, W; u, v) - 2^{-\ell} f_N(R; u)]\bigr|\Bigr) \longrightarrow 0,
```

where the supremum runs over $R \in \{B, E\}$, $(c_N, m_N) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$, and all laws on $R^N$ satisfying $\Pr(R_i = b' \mid R_{-i}) \ge \alpha$ a.s. ($\forall i < N, b' \in \{0, 1\}$).

*Proof.* If the limit failed by $\delta > 0$ along $N_k \to \infty$, pass to a subsequence fixing $R \in \{B, E\}$, $(u, v) \in \{0,1\}^\ell \times \{0,1\}^\ell$, and $\nu_k \Rightarrow \nu_\infty$ ($\Phi$-invariant by Lemma 2.3). Fix $r \ge 1$ and $N_k \ge r$. For any cut $\iota \le N_k - r$, condition on $\iota$ and $R^\iota = x$, which fixes $(C_\iota, M_\iota)$ and $(V_r, U_r) = ([C_\iota]_{2^r}, [M_\iota]_{2^r})$:
1. For $0 \le t < r$, $\sigma(R^{\iota+t}) \subseteq \sigma(R_{-(\iota+t)})$ gives $\Pr(R_{\iota+t} = b' \mid R^{\iota+t}) \ge \alpha$ a.s., so $\Pr(R_{\iota:\iota+r} = w \mid R^\iota = x) \le (1 - \alpha)^r$ for every $w \in \{0,1\}^r$. Since $E_{\iota:\iota+r} = 0^r$ selects a unique $w$ given $(C_\iota, M_\iota)$, averaging over $x, \iota$ and letting $k \to \infty$ gives $\Pr_{\nu_\infty}(E^r = 0^r) \le (1 - \alpha)^r$ for all $r \ge 1$, so $\Pr_{\nu_\infty}(E = 0^\infty) = 0$.
2. Given $R^\iota = x$ and $R_{\iota+1:\iota+r} = y_{1:r}$, averaging $\Pr(R_\iota = b' \mid R_{-\iota}) \ge \alpha$ over $R_{\iota+r:N_k}$ gives $\Pr(R_{\iota:\iota+r} = \tilde{y} \mid R^\iota = x) \ge a \, \Pr(R_{\iota:\iota+r} = y \mid R^\iota = x)$ with $a := \alpha / (1 - \alpha) > 0$ and $\tilde{y} = (1 - y_0, y_1, \dots, y_{r-1})$. Since $x$ fixes the bijection $f_{V_r, U_r} : y \mapsto W_{\iota:\iota+r}$, averaging over $x, \iota$ (boundary cost $\le (r-1)/N_k$) and letting $k \to \infty$ verifies Lemma 2.5 for $\nu_\infty$.

Lemma 2.5 at $r = \ell$ gives $\Pr_{\nu_\infty}(W^\ell = v) = 2^{-\ell}$ and $\Pr_{\nu_\infty}(R^\ell = u, W^\ell = v) = 2^{-\ell} \Pr_{\nu_\infty}(R^\ell = u)$; complete windows in $[0, N_k)$ differ from all $N_k$ cuts by at most $(\ell - 1)/N_k \to 0$, contradicting $\delta > 0$. $\square$

#### Completion of the Proof of Theorem 2.2 (Block Martingale Concentration and LP Searchability)

Assume $\varepsilon \in (0, 1]$. Let $F : (\{0,1\}^2)^\ell \to [-2^{-\ell}, 1 - 2^{-\ell}]^d$ ($d := 2^\ell + 4^\ell$) collect $\mathbf{1}_{w = v} - 2^{-\ell}$ and $\mathbf{1}_{r = u}(\mathbf{1}_{w = v} - 2^{-\ell})$. Choose $L = L(\alpha, \ell, \varepsilon) \ge \lceil 8\ell / \varepsilon \rceil$ by Lemma 2.6 so the supremum at length $L$ is $\le \varepsilon / 4$. For $N \ge \lceil 8L / \varepsilon \rceil$, put $k := \lfloor N / L \rfloor \ge 8$, subblocks $I_m = [mL, (m+1)L)$ ($0 \le m < k$), $\mathcal{F}_m := \sigma(C_0, M_0, R_{0:mL})$, and subblock-internal window averages $Y_m$.

1. Since $(C_{mL}, M_{mL})$ is $\mathcal{F}_m$-measurable and $\mathcal{F}_m \vee \sigma(R_{I_m \setminus \{i\}}) \subseteq \sigma(C_0, M_0, R_{-i})$ for $i \in I_m$, the conditional law of $R_{I_m}$ given $\mathcal{F}_m$ satisfies the two-sided $\alpha$-bound a.s., so $\|\mathbb{E}[Y_m \mid \mathcal{F}_m]\|_\infty \le \varepsilon / 4$ a.s.
2. Omitted seam and tail windows satisfy $\|Z_N - \frac{1}{k}\sum_{m=0}^{k-1} Y_m\|_\infty \le 1 - \frac{k(L - \ell + 1)}{N - \ell + 1} \le \frac{L}{N} + \frac{\ell - 1}{L} \le \frac{\varepsilon}{4}$.
3. By Hoeffding's lemma on $D_m := Y_m - \mathbb{E}[Y_m \mid \mathcal{F}_m]$ (range length $1$, $t = \pm 2\varepsilon$, $k \ge N / (2L)$),
   ```math
   \Pr(\|Z_N\|_\infty > \varepsilon) \le 2(2^\ell + 4^\ell)\exp\!\left(-\frac{N \varepsilon^2}{4 L}\right).
   ```
   Since $e^{2 + 2\ell} > 7^{\ell+1} > 2(2^\ell + 4^\ell)$ for all $\ell \ge 1$, setting $b := \frac{\varepsilon^2}{8 L}$ and $N_0 := \max\bigl(\lceil 8L/\varepsilon \rceil,\; \lceil 8L(2 + 2\ell)/\varepsilon^2 \rceil\bigr)$ yields $\Pr(\mathcal{B}_{N, \ell, \varepsilon}) \le e^{-b N}$ for all $N \ge N_0$.
4. For rational $\alpha, \varepsilon$ and candidate $L$, Theorem 1.1(2) restricts states to $(\mathbb{Z}/2^L\mathbb{Z}) \times (\mathbb{Z}/2^L\mathbb{Z})^\times$ ($2^{2L-1}$ states per row choice), over each of which the admissible laws form the finite rational polytope $\{p \in \mathbb{R}_{\ge 0}^{2^L} : \sum_w p_w = 1,\; (1-\alpha)p_w \ge \alpha p_{w^{\oplus i}}\}$; finite rational LP maximization certifies whether the supremum is $\le \varepsilon / 4$, and Lemma 2.6 guarantees termination. $\square$

### 2.4 Why Direct Finite-Graph Counting Fails Early Steps

At fixed $(c, m)$, $\Psi_{c,m}^{(N)} : \{0,1\}^N \to \{0,1\}^N$ is a degree-$1$ bijection (a single matching), not an expander. Even for fair $B^N \sim \mathrm{Unif}(\{0,1\}^N)$ at $(0, 1)$, $C_0 = 0$ forces $E_0 = B_0$ with probability $1$, $C_1 \in \{0, 2\}$ forces $E_1 = B_1$ with probability $1$, and $C_2 \in \{0, 2, 1, 8\}$ is odd with probability only $1/4$; moreover $(C_i \bmod 2^r, M_i \bmod 2^r)$ is not Markovian at fixed $r$. Compactness + slope-entropy avoids quantitative $2$-adic Fourier bounds while establishing uniform exponential block concentration, and none of the Phase 91 applications require closed-form constants $(L, b, N_0)$.

### 2.5 Edge-Case and Adversarial Counterexample Audit (`check.py` Check 5)

| Control | Setup | Violated Hypothesis | Outcome & Sharpness Lesson |
| --- | --- | --- | --- |
| **1. Constant / fixed integer** | $B = 0^\infty$, $B = 110^\infty$ ($x = 3$), or fixed $x \in \mathbb{N}$ at $(0, 1)$ | $\alpha > 0$ (positive conditional entropy) | $0^\infty \mapsto 0^\infty$; $110^\infty \mapsto 11000(10)^\infty$ ($f_N(E; 11) \to 0 \ne 1/4$). Theorem 2.2 makes no claim about single integer orbits or the Collatz conjecture. |
| **2. Even slopes ($m = 2$ vs $m = 0$ vs $m = 2^N$)** | $c = 0$ with $m = 2$, $m = 0$, or $m = 2^N$ on fair $B^N$ | Odd unit slope $m \in \mathbb{Z}_2^\times$ | Fixed $m = 2$ forces $E_0 = 0$ and shifts $E_{i+1}(0,2; X) = E_i(0,1; X)$, **breaking the prefix bijection** while shifting any fixed-width empirical frequency deterministically by at most $O_\ell(1/N)$ relative to the $(0, 1)$ prefix of length $N - 1$ (distinct from the $\Theta(N^{-1/2})$ random frequency error of fair $B^N$); $m = 0$ and $m = 2^N$ force **$E^N = 0^N$ identically for all $2^N$ inputs**! |
| **3. Vanishing bias** | $B_i \sim \mathrm{Bernoulli}(1/N)$ i.i.d. at $(0, 1)$ | Fixed $\alpha > 0$ independent of $N$ | $\Pr(B^N = 0^N) = (1 - 1/N)^N \to e^{-1} > 0$, forcing $\Pr(E^N = 0^N) \ge e^{-1} + o(1)$. |
| **4. Post-word state choice** | $c_N := -m_N X_N$ chosen after observing fair $B^N$ | Predetermined $(C_0, M_0)$ | $c_N + m_N X_N = 0 \implies E^N = 0^N$ identically on every realization. |
| **5. Past-only conditioning** | Draw $W^N \sim \mathrm{Bernoulli}(p)^N$ ($p \ne 1/2$), set $R^N := (\Psi_{0,1}^{(N)})^{-1}(W^N)$ | Two-sided $R_{-i}$ (only $\Pr(R_i = 1 \mid R_{0:i}) \in \{p, 1-p\}$ holds!) | $f_N(W; 1) \to p \ne 1/2$ exponentially fast! **Refutes** weakening $\Pr(R_i = b' \mid R_{-i}) \ge \alpha$ to past-only $\Pr(R_i = b' \mid R_{0:i}) \ge \alpha$. |
| **6. Oscillating sampled stream** | Independent $B_i \sim \mathrm{Bernoulli}(p_i)$ alternating $1/3$ and $2/3$ on dyadic blocks | *(None — satisfies $\alpha = 1/3$!)* | $f_N(B; 1)$ has no limit, yet Theorem 2.2 still forces $f_N(E; v) \to 2^{-\ell}$ and $f_N(B, E; u, v) - 2^{-\ell} f_N(B; u) \to 0$ a.s. |
| **7. Positive ergodic entropy without $\alpha > 0$, or mixtures** | Stationary renewal zero runs (fresh run $K$ with $\Pr(K \ge j) = (j+1)^{-2}$); or $\frac{1}{2}\delta_{0^\infty} + \frac{1}{2}\mathrm{Unif}$ | Two-sided bit bound $\alpha > 0$ (and ergodicity for mixtures) | Stationary renewal law has $h > 0$ yet $\Pr(E^N = 0^N) \asymp 1/N$ from its stationary residual run (whereas a fresh run starting at index $0$ has tail $(N+1)^{-2} \asymp 1/N^2$, neither $e^{-bN}$); the half-atom, half-fair mixture at $(0, 1)$ has $H(B^N) \ge N/2$ yet $\Pr(E^N = 0^N) = \frac{1}{2} + 2^{-N-1}$. |

---

## 3. Frozen Short-Block Editor (`C2`) and Role-Swapped Parity Editing Interface

This section freezes the exact definitions, sharpness witnesses, non-invertibility collision, causal certificate search (`C2.4`), and multi-affine complexity distinction (`C2.5`) implemented in [`c2_reference.py`](c2_reference.py) and cross-checked against [`c2_oracle.py`](c2_oracle.py) for downstream consumption by Package B2 (`notes/phase91/Collatz/Edits/`) and [`../Primes/README.md`](../Primes/README.md).

### 3.1 Exact Block Schedule, Observed-Window Selection Rule, $B = 110^\infty$ Check, and Non-Invertibility Witness

Fix integer initial state $(c, m)$ with $m$ odd (default $(0, 1)$) and locked prefix length $P \ge 0$. Copy the first $P$ bits unchanged and carry the exact integer state $(C_P, M_P)$, then partition $[P, \infty)$ into blocks $I_t = [s_t, s_{t+1})$ ($t = 0, 1, \dots$):

```math
s_0 := P, \qquad M_t := \max\bigl(1,\; \lfloor \log_2(s_t + 2) \rfloor\bigr), \qquad s_{t+1} := s_t + M_t.
```

On block $I_t$ of length $M = M_t \ge 2$ with incoming exact state $(C_{s_t}, M_{s_t})$ (reduced modulo $2^M$ via Theorem 1.1(2) during candidate search, then updated in **exact unbounded integers** across the winning block):

1. **Cleared-denominator discrepancy test (`passes_complete_block_tests`):** For candidate sampled word $R_{\mathrm{blk}} \in \{0,1\}^M$ and coupled partner $W_{\mathrm{blk}} \in \{0,1\}^M$ (where $W_{\mathrm{blk}} = \Psi_{C_{s_t}, M_{s_t}}^{(M)}(R_{\mathrm{blk}})$ in forward digit mode `run_c2_stream`, or $W_{\mathrm{blk}} = (\Psi_{C_{s_t}, M_{s_t}}^{(M)})^{-1}(R_{\mathrm{blk}})$ in role-swapped parity-prescribed mode `run_c2_reverse_stream`), level $j \in \{2, \dots, M\}$ passes iff for every $1 \le \ell \le j$ ($n_{\mathrm{win}} := M - \ell + 1$) and all $u, v \in \{0,1\}^\ell$:
   ```math
   \bigl|2^\ell \cdot j \cdot N_{W_{\mathrm{blk}}}(v) - j \cdot n_{\mathrm{win}}\bigr| \le 2^\ell \cdot n_{\mathrm{win}}, \qquad \bigl|2^\ell \cdot j \cdot N_{R_{\mathrm{blk}}, W_{\mathrm{blk}}}(u, v) - j \cdot N_{R_{\mathrm{blk}}}(u)\bigr| \le 2^\ell \cdot n_{\mathrm{win}}.
   ```
   By the kernel-verified theorem `NormalityChecker.Phase91CollatzCut.observedBlockPasses_eq_bruteForceBlockPasses`, checking only observed words/pairs plus the two closed-form missing-word conditions ($|\mathrm{Obs}_\ell(W_{\mathrm{blk}})| < 2^\ell \implies j \le 2^\ell$ and $|\mathrm{Part}_\ell(u)| < 2^\ell \implies j \cdot N_{R_{\mathrm{blk}}}(u) \le 2^\ell n_{\mathrm{win}}$) is Boolean-identical to $4^\ell$ brute-force enumeration (`check.py` Check 3 verifies 1,792 block/level pairs against `c2_oracle.py`).
2. **Deterministic level and tie-break rule (`choose_block_c2`):** Test $j = M, M-1, \dots, 2$ in descending order subject to edit budget $d_H(R_{\mathrm{blk}}, A_{I_t}) \le \lfloor M / j \rfloor$; at the largest feasible $j_t \ge 2$, choose the **tuple-lexicographically first** feasible word $(R_0, \dots, R_{M-1}) \in \{0,1\}^M$ (falling back to $j_t = 0, R_{\mathrm{blk}} = A_{I_t}$ if none passes). By A2(ii)(a) alone (flipping each bit of $A_{I_t}$ independently with probability $\frac{1}{2j}$ and applying Chebyshev's inequality $\Pr(H > \lfloor M/j \rfloor) \le 8j/M \to 0$), $j_t \to \infty$ unconditionally, forcing zero edit density $\frac{1}{N}\#\{i < N : R_i \ne A_i\} \to 0$, partner normality $f_N(W; v) \to 2^{-\ell}$, and joint product convergence $f_N(R, W; u, v) - 2^{-\ell} f_N(R; u) \to 0$ (and $f_N(A, W; u, v) - 2^{-\ell} f_N(A; u) \to 0$) along **every** prefix $N \to \infty$, without assuming $f_N(A; u)$ converges.
3. **Sharpness of $B = 110^\infty$ (both for multi-width testing and eventual non-vanishing):** At $(0, 1)$, $B = 110^\infty$ ($y_0 = 3$) produces $3 \to 5 \to 8 \to 4 \to 2 \to 1 \to 2 \to \dots$, hence $E = 11000(10)^\infty$ with a single `11` at index $0$. Notice first that $f_N(E; 1) \to 1/2$ and $f_N(E; 11) = 1/(N-1) > 0$ for **every** $N \ge 2$! Combining the positive limsup requirement $\limsup_{N \to \infty} f_N(E; 11) > 0$ with limiting `1`-frequency $f_N(E; 1) \to 1/2$ suffices to exclude eventually zero input (whereas $f_N(E; 11) > 0$ infinitely often alone does not): if $B_i = 0$ for $i \ge K$, then $y_0 = c + m \sum_{i<K} 2^i B_i \in \mathbb{Z}$; $y_0 = 0$ gives $E = 0^\infty$ ($f_N(E; 1) = 0$); for $y_0 \ge 1$ avoiding $1$, $y_N \le y_0 (5/3)^{J_N} 2^{-(N - J_N)}$ with $J_N / N \to 1/2$ forces $y_N \le y_0 (\sqrt{5/6} + o(1))^N \to 0$ (contradiction, so $y_n$ hits $1 \leftrightarrow 2$ and $f_N(E; 11) \to 0$); while for $y_0 \le -1$ avoiding $-1$, $|y_N| \le |y_0| 3^{J_N} 2^{-N} = |y_0|(\sqrt{3}/2 + o(1))^N \to 0$ (contradiction, so $y_n$ hits $-1 \leftrightarrow -1$ and $f_N(E; 1) \to 1 \ne 1/2$). Second, on any subblock of length $d \ge 1$ inside the alternating tail $(0^\infty, (10)^\infty)$, width $\ell = 1$ satisfies $f_d(E; 1) = 1/2$ and $f_d(B, E; 0, 1) = 1/2 = \frac{1}{2} f_d(B; 0)$ **exactly when $d$ is even**, and has absolute error $\frac{1}{2d}$ **when $d$ is odd** (already within tolerance $1/j$ whenever $j \le 2d$, in particular for every $2 \le j \le d$) — only widths $\ell \ge 2$ uniformly detect that `00` and `11` are absent from $(10)^\infty$!
4. **Explicit 9-bit non-invertibility witness (`check.py` Check 3):** Forward `C2` ($A \mapsto (B, E)$) is **many-to-one (non-invertible)**, which is why role-swapped editing (`run_c2_reverse_stream`) is never termed "reversible" or "invertible". At $(c, m) = (0, 1)$ and $P = 0$, the first five block lengths are $1, 1, 2, 2, 3$ ($[0,1), [1,2), [2,4), [4,6), [6,9)$). On $[0, 6)$, `000000` emits $B_{0:6} = E_{0:6} = \texttt{000000}$ and carry $(0, 1)$. On block 4 ($[6, 9)$, $M_4 = 3$), level $j = 2$ allows $\lfloor 3/2 \rfloor = 1$ edit, and **both** $A^{(0)} = \texttt{000000000}$ ($1$ edit on `000`) and $A^{(1)} = \texttt{000000001}$ ($0$ edits on `001`) choose tuple-lex-first passing word `001`, producing **identical** outputs $B_{0:9} = E_{0:9} = \texttt{000000001}$ and **identical** outgoing carry state $(C_9, M_9) = (2, 3)$ — erasing bit $A_8$ permanently across every common continuation $A_{9:\infty}$.
5. **Role-swapped (parity-prescribed) editing (`run_c2_reverse_stream`):** Because Theorem 2.2 is symmetric in $R \in \{B, E\}$, running `C2` with $R = E, W = B$ on any prescribed parity target $E^{\mathrm{in}} \in \{0,1\}^{\mathbb{N}}$ modifies $o(N)$ bits of $E^{\mathrm{in}}$ into an emitted parity stream $E$ whose unique $2$-adic preimage $B = (\Psi_{c,m}^{(\infty)})^{-1}(E)$ is normal in base $2$ and satisfies $f_N(E, B; u, v) - 2^{-\ell} f_N(E; u) \to 0$ (and $d(B) \in \mathbb{Z}_2 \setminus \mathbb{Q}$ whenever $E^{\mathrm{in}}$ has a limiting `1`-frequency $\notin \{1/2, 1\}$ or is edited to make $B$ base-$2$ normal, since rational $2$-adic expansions are eventually periodic!).

### 3.2 Certified Tiles, Causal Online Search (`C2.4`), and Optimized vs Reference Complexity

1. **Complete optimized per-candidate test vs `c2_reference.py` outer-$j$ loop, and data-structure cost bounds:** For a fixed candidate $(R_{\mathrm{blk}}, W_{\mathrm{blk}})$ of length $M_t \ge 2$, Hamming distance $h := d_H(R_{\mathrm{blk}}, A_{I_t})$, and width $\ell \in \{1, \dots, M_t\}$ ($n_{\mathrm{win}} := M_t - \ell + 1$), let $G_\ell \in \mathbb{N}$ be the maximum of $|2^\ell N_{W_{\mathrm{blk}}}(v) - n_{\mathrm{win}}|$ (over observed $v$, plus $n_{\mathrm{win}}$ if $|\mathrm{Obs}_\ell(W_{\mathrm{blk}})| < 2^\ell$) and $|2^\ell N_{R_{\mathrm{blk}}, W_{\mathrm{blk}}}(u, v) - N_{R_{\mathrm{blk}}}(u)|$ (over observed $(u, v)$, plus $N_{R_{\mathrm{blk}}}(u)$ if $|\mathrm{Part}_\ell(u)| < 2^\ell$). Note that $G_\ell$ can vanish — for example at $(c, m) = (2, 1)$ and $M_t = 2$, $B_{\mathrm{blk}} = \texttt{00}$ gives $E_{\mathrm{blk}} = \texttt{01}$ and $G_1 = 0$! Set the width-$\ell$ level cap to $U_\ell := M_t$ (no restriction on $j \le M_t$) when $G_\ell = 0$ and $U_\ell := \lfloor 2^\ell n_{\mathrm{win}} / G_\ell \rfloor$ when $G_\ell > 0$, and intersect with the Hamming edit cap $U_{\mathrm{edit}} := M_t$ (unrestricted) when $h = 0$ and $U_{\mathrm{edit}} := \lfloor M_t / h \rfloor$ when $h > 0$. Defining the nonincreasing prefix minima $P_j := \min(U_{\mathrm{edit}}, \min_{1 \le \ell \le j} U_\ell)$ ($1 \le j \le M_t$), level $j \in \{2, \dots, M_t\}$ is feasible iff $j \le P_j$, so taking the largest $j \in \{2, \dots, M_t\}$ with $j \le P_j$ (or $0$ if none exists) determines the candidate's exact maximal feasible level in one pass:
   - *Deterministic balanced-sorting bound:* Sorting the $n_{\mathrm{win}} \le M_t$ observed window keys of $O(M_t)$ bits per width $\ell$ via merge/balanced sort takes $O(M_t^2 \log M_t)$ bit operations per width ($O(M_t^3 \log M_t)$ **per candidate** across $1 \le \ell \le M_t$, including $O(M_t)$-bit shifts and divisions). Enumerating up to $2^{M_t} \le s_t + 2$ candidates per block costs **$O(2^{M_t} M_t^3 \log M_t)$ per block** and **$O(N^2 \log^2 N \log\log N)$** deterministic bit operations through prefix $N$ (across $\Theta(N / \log N)$ blocks plus $O(N^2)$ exact carry updates). Running an explicit outer level loop over $j = M_t, \dots, 2$ adds up to a factor of $M_t$, costing **$O(M_t^4 \log M_t)$ per candidate**, **$O(2^{M_t} M_t^4 \log M_t)$ per block**, and **$O(N^2 \log^3 N \log\log N)$** total bit operations under balanced sorting.
   - *Hash-table qualification and conservative scan bound:* [`c2_reference.py`](c2_reference.py) uses Python dictionaries with an explicit outer-$j$ loop; Python dictionaries achieve expected $O(1)$ lookups under a uniform-hashing assumption but do not by themselves certify a deterministic worst-case lookup bound. Without balanced sorting or any hash assumption, charging naive linear scans over $O(M_t)$ observed entries of $O(M_t)$ bits and schoolbook arithmetic bounds each `(candidate, j)` test by $O(M_t^5)$ deterministic bit operations ($O(M_t^6)$ per candidate, $O(2^{M_t} M_t^6)$ per block, and $O(N^2 \log^6 N)$ over at most $N$ blocks, matching Package B2's conservative resource accounting).
2. **Universal tile certificates $\mathrm{Cert}(M, j)$, causal online epoch transitions (`C2.4`), and exact certified modulus:** Say $\mathrm{Cert}(M, j)$ holds (`check_universal_tile_cert`) if $M \ge j^2$ and for **every** residue state $(c_0, m_0) \in (\mathbb{Z}/2^M\mathbb{Z}) \times (\mathbb{Z}/2^M\mathbb{Z})^\times$ and **every** $X \in \{0,1\}^M$, there exists $W \in \{0,1\}^M$ with $d_H(W, X) \le \lfloor M / j \rfloor$ passing level $j$. By A2(ii)(a), $L^*(j) := \min\{M \ge j^2 : \mathrm{Cert}(M, j)\}$ is a total computable function of $j \ge 2$ (`check.py` Check 3 verifies exhaustively that `Cert(4, 2) = True`, so **$L^*(2) = 4$** across all $128$ states mod $16$ and $16$ input words!).
   - *Causal online trigger and paper-vs-code scope:* [`c2_reference.py`](c2_reference.py) implements `check_universal_tile_cert` for individual finite tile certificates; the causal online schedule below is a **paper algorithm** (not executed inside `run_c2_stream`). Let $T_{\mathrm{cert}}(r)$ be the cumulative deterministic bit-operation count required by upward search to certify $L^*(2), \dots, L^*(r)$. Execute a fixed constant $c_0 \ge 2$ bit operations of the background upward certificate search **per emitted bit** (so at stream cut $s$, cumulative search work is $c_0 s \ge s$, adding $O(N)$ search steps — or $O(N^2)$ bit work including sequential table scans — through prefix $N$). Copy $A$ unchanged until the first cut $S_2 \ge \max(P, 1)$ at which $T_{\mathrm{cert}}(2) \le c_0 S_2$ has **already terminated** and $S_2 \ge \max(4 L^*(2), 2^{L^*(2)})$. During epoch $j \ge 2$ (starting at $S_j$), repeat **only exact certified tiles of length $L^*(j)$** (carrying exact integer state $(C_s, M_s)$); at each tile boundary $s > S_j$, **first** check causally whether $T_{\mathrm{cert}}(j+1) \le c_0 s$ has already completed within the $c_0 s$ budget, and **only after completion** read $L^*(j+1)$ and test $s \ge \max((j+1)S_j, (j+1)^2 L^*(j+1), 2^{L^*(j+1)})$, advancing to epoch $j+1$ at the first such tile boundary $S_{j+1}$ (each tile search costing $O(2^{L^*(j)} \operatorname{poly}(L^*(j))) = O(s \operatorname{polylog} s)$ bit operations).
   - *Exact errors controlled by the modulus:* Fix width $\ell \ge 1$ and $0 < \varepsilon \le 1$, set $j := \max(\ell, \lceil 8 / \varepsilon \rceil) \ge 8$, and define the $A$-uniform computable modulus $N_{\mathrm{mod}}(P, \ell, \varepsilon) := S_{j+1}$. For every $N \ge S_{j+1}$ (lying in some epoch $r \ge j + 1$, so $N \ge S_r \ge r^2 L^*(r) > 2\ell$ and denominator $N - \ell + 1 \ge N / 2$): (i) sites before $S_j$ number at most $S_j \le \frac{N}{j+1}$; (ii) completed certified tiles in $[S_j, N)$ (each at level $q \ge j$ of exact length $L^*(q) \ge q^2 \ge j^2$) contribute at most $\frac{N}{j}$ edits and at most $\frac{N}{j}$ to internal signed discrepancy sums; (iii) tile-crossing seams in $[S_j, N)$ contribute at most $\frac{(\ell - 1) N}{j^2}$ window starts; and (iv) the single unfinished tile at cut $N$ has length $< L^*(r) \le \frac{N}{r^2} < \frac{N}{j^2}$. Hence $N \ge N_{\mathrm{mod}}(P, \ell, \varepsilon)$ guarantees **edit density** $\frac{1}{N} d_H(B_{0:N}, A_{0:N}) \le \frac{1}{j+1} + \frac{1}{j} + \frac{1}{j^2} < \frac{3}{j} < \varepsilon$ and **emitted-pair discrepancies** $|f_N(E; v) - 2^{-\ell}| < \frac{2}{N}(\frac{N}{j+1} + \frac{N}{j} + \frac{\ell N}{j^2}) < \frac{6}{j} \le \frac{3}{4}\varepsilon < \varepsilon$ and $|f_N(B, E; u, v) - 2^{-\ell} f_N(B; u)| < \frac{6}{j} < \varepsilon$ for all $u, v \in \{0,1\}^\ell$. Because each edited coordinate alters at most $\ell$ width-$\ell$ window starts in the **original source $A$** (adding at most $\ell \cdot d_H(B_{0:N}, A_{0:N})$ to the signed numerator), evaluating the same modulus at $\varepsilon / (1 + \ell)$, namely $N_{\mathrm{mod}}^{\mathrm{src}}(P, \ell, \varepsilon) := N_{\mathrm{mod}}(P, \ell, \varepsilon / (1 + \ell))$, simultaneously ensures $|f_N(A, E; u, v) - 2^{-\ell} f_N(A; u)| < \varepsilon$. (For $j \ge 3$, $L^*(j)$ is computable via compactness termination but has no closed-form upper bound.)

### 3.3 Multi-Affine Complexity Distinction (`C2.5`) and Frozen Transducer Checklist

- **Simultaneous growing list of odd-slope affine pairs $\mathcal{A} = ((c^{(q)}, m^{(q)}))_{q \ge 1}$ (`C2.5`):** Requiring level-$j$ candidates on block $I_t$ to pass simultaneously across the active initialized states $q \in \{1, \dots, \min(j, Q_{\mathrm{adm}}(s_t))\}$ succeeds at every fixed level $j$ by a finite union bound of at most $j^2$ in-probability failure terms in A2(ii)(a):
  1. *Size-bounded pair family with explicit generation cost* ($|c^{(q)}| + |m^{(q)}| \le 2^{c_1 q}$, where pair $q$ is generated in $T_{\mathrm{gen}}(q)$ bit operations): admitting pair $q$ at the first block start $s_t$ with $M_t \ge q$ (so $s_t \asymp 2^q$ and at most $M(N) := \max(1, \lfloor \log_2(N + 2) \rfloor) = O(\log N)$ pairs enter through prefix $N$) and replaying $B_{0:s_t}$ once on $O(c_1 q + s_t) = O(s_t)$-bit operands costs $O(s_t^2)$ replay bit operations per admission ($\sum_{q \le M(N)} O(4^q) = O(N^2)$ total replay work) and $O(N^2 \log N)$ carry-update work across the $\le M_t$ admitted states. Because the size bound controls replay rather than pair generation (e.g., $T_{\mathrm{gen}}(q) = \Theta(2^{3q})$ satisfies $T_{\mathrm{gen}}(q) \le \operatorname{poly}(2^q)$ yet already costs $\Theta(s_t^3)$ at admission), total prefix-$N$ deterministic work is **$\sum_{q=1}^{M(N)} T_{\mathrm{gen}}(q) + O(N^2 \log^3 N \log\log N)$** under balanced sorting (or $+ O(N^2 \log^4 N \log\log N)$ with the outer-$j$ loop, $+ O(N^2 \log^7 N)$ under conservative linear scans). This is $\operatorname{poly}(N)$ whenever $T_{\mathrm{gen}}(q) \le \operatorname{poly}(2^q)$, and achieves the near-quadratic $\widetilde{O}(N^2)$ bound whenever cumulative generation satisfies $\sum_{q=1}^{M(N)} T_{\mathrm{gen}}(q) \le O(N^2 \operatorname{polylog} N)$.
  2. *Arbitrary computable pair sequence via prefix-capped persistent schedule:* A generation budget and a size test alone do not prevent $\Omega(N)$ tiny pairs from entering early and forcing $\Omega(N)$ replays and carry updates. Instead, run one background enumerator generating $(c^{(1)}, m^{(1)}), (c^{(2)}, m^{(2)}), \dots$ **in index order** on a persistent budget of $c_0 \ge 1$ simulated transitions per emitted site ($O(N)$ transitions, or $O(N^2)$ bit operations including sequential tape storage, through prefix $N$). At block start $s_t$ (length $M_t = \max(1, \lfloor \log_2(s_t + 2) \rfloor)$), let $Q_{\mathrm{elig}}(s_t)$ be the length of the longest contiguous prefix $1, \dots, Q$ of pairs that have **completed generation** by site $s_t$ and all satisfy $\lceil \log_2(|c^{(r)}| + |m^{(r)}| + 2) \rceil \le s_t$ ($1 \le r \le Q$), and initialize **only** the first $Q_{\mathrm{adm}}(s_t) := \min(Q_{\mathrm{elig}}(s_t), M_t)$ pairs — replaying $B_{0:s_t}$ **once** for each newly admitted index $q \in (Q_{\mathrm{adm}}(s_{t-1}), Q_{\mathrm{adm}}(s_t)]$ and updating **only** the $Q_{\mathrm{adm}}(s_t)$ initialized carries across blocks. Since $Q_{\mathrm{adm}}(s_t)$ is nondecreasing and bounded by $M(N) = O(\log N)$, at most $O(\log N)$ admissions occur through $N$, each replaying $s_t \le N$ steps on $O(s_t)$-bit integers in $O(N^2)$ bit operations ($O(N^2 \log N)$ total replay work), while at most $O(\log N)$ states are updated per site or tested per candidate, keeping total prefix-$N$ time **$\widetilde{O}(N^2)$**. Every fixed index $q_0 \ge 1$ eventually finishes generation and satisfies the size cap alongside $1, \dots, q_0$, so $Q_{\mathrm{adm}}(s_t) \ge q_0$ for all large $s_t$, forcing base-$2$ normality of every $E^{(q_0)}$ and joint product convergence with $B$. (*Code-scope note:* [`c2_reference.py`](c2_reference.py)'s `run_c2_stream` takes a finite supplied list `init_states`, tests the first `min(j, len(init_states))` states at level $j$, and advances **every** supplied state in `init_states`; the background schedule above is a paper algorithm.)
  3. *Non-independence across partners (duplicate pairs vs finite-prefix couplings):* Simultaneous per-pair normality never implies asymptotic mutual independence among $(E^{(1)}, E^{(2)}, \dots)$ — **duplicate pairs** $(c, m), (c, m)$ (such as $(0, 1), (0, 1)$) force global stream equality $E^{(1)} = E^{(2)}$ at every coordinate, so $f_N(E^{(1)}, E^{(2)}; v, v) \to 2^{-\ell} \ne 4^{-\ell}$. Distinct pairs can also enforce deterministic finite-prefix relations relative to $(0, 1)$: opposite pair $(-1, -1)$ forces complemented first parity $E_0^{(-1,-1)} = 1 - E_0^{(0,1)}$, negated-slope $(0, -1)$ forces equal first parity $E_0^{(0,-1)} = E_0^{(0,1)}$, and dyadically shifted $(2^k, 1)$ forces $E_{0:k}^{(2^k, 1)} = E_{0:k}^{(0, 1)}$ (`check.py` Check 3 tests `[(0, 1), (0, 1), (-1, -1), (4, 1)]`; note that fixed-prefix agreements or complements affect only finitely many initial sites and do not by themselves settle asymptotic sliding-window dependence, whereas duplicate pairs do).
- **Frozen abstract transducer interface for downstream packages (B2 & D):** Any downstream consumer needs only: (i) Theorem 1.1 (exact cut recurrence, $M$-bit residue sufficiency, prefix bijection, $O(s)$-bit integer carry bounds); (ii) Proposition 1.2 (reversal equivariance and seam-loss bound); (iii) Theorem 2.2 at $\alpha = 1/2$ (fair counting for primes and continuing `GF-595`/`GF-600`) or $\alpha = \frac{1}{2j}$ (in-probability A2(ii)(a) for `C2` / exponential A2(ii)(b) for `C1`, in either direction $R \in \{B, E\}$); and (iv) [`c2_reference.py`](c2_reference.py)'s frozen entry points (`run_c2_stream`, `run_c2_reverse_stream`, `check_universal_tile_cert`).
