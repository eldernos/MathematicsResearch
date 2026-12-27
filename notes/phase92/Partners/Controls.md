# Equivalence Classification, Failure Controls, and Literature Boundaries

**Status:** `Paper proof` (Propositions 1.1–1.3 and §2–§3 controls) + `Finite certificate` ([`verify.py`](verify.py) / [`expected.txt`](expected.txt)). Cross-model review is not independent human peer review.

---

## 1. Exact Parameter-Pair Equivalence, Complementation, and Conjugacy Classification

Throughout this section, $Q_j = (a_j, c_j, c_{0,j}, m_j)$ ($j \in \{1, 2\}$) satisfy $a_j, c_j, m_j \in \mathbb{Z}_2^\times$ and $c_{0,j} \in \mathbb{Z}_2$, producing continuing parity streams $E^{(j)}(B) = \Psi_{a_j, c_j; c_{0,j}, m_j}^{(\infty)}(B) \in \{0, 1\}^{\mathbb{N}}$.

### 1.1 Proposition 1.1 (Exact Necessary and Sufficient Condition for Identical Parity Records)

Two transducers $Q_1$ and $Q_2$ satisfy $E^{(1)}(B) = E^{(2)}(B)$ for **every** $B \in \{0, 1\}^{\mathbb{N}}$ **if and only if** $a_1 = a_2$ and there exists a (necessarily unique) $2$-adic unit $\lambda \in \mathbb{Z}_2^\times$ such that

```math
(c_2,\; c_{0,2},\; m_2) = (\lambda c_1,\; \lambda c_{0,1},\; \lambda m_1).
```

For integer quadruples, $\lambda = m_2 / m_1 = c_2 / c_1 \in \mathbb{Q} \cap \mathbb{Z}_2^\times$ is a reduced fraction of odd integers (an odd integer $\pm 1, \pm 3, \dots$ whenever $m_1 = \pm 1$).

*Proof.*
(*Sufficiency.*) If $a_2 = a_1$ and $(c_2, c_{0,2}, m_2) = \lambda(c_1, c_{0,1}, m_1)$ with $\lambda \in \mathbb{Z}_2^\times$, then $\lambda y \equiv y \pmod 2$ for all $y \in \mathbb{Z}_2$, so $T_{a_1, \lambda c_1}(\lambda y) = \lambda T_{a_1, c_1}(y)$ by induction and $T_{a_1, \lambda c_1}^i(\lambda(c_{0,1} + m_1 d(B))) = \lambda T_{a_1, c_1}^i(c_{0,1} + m_1 d(B))$ has the same parity at every site $i \ge 0$.

(*Necessity.*) Suppose $E^{(1)}(B) = E^{(2)}(B)$ for all $B \in \{0, 1\}^{\mathbb{N}}$. Because $B \mapsto E^{(1)}(B)$ is a bijection $\{0, 1\}^{\mathbb{N}} \to \{0, 1\}^{\mathbb{N}}$, as $B$ varies over $\{0, 1\}^{\mathbb{N}}$ the common output $E = E^{(1)}(B) = E^{(2)}(B)$ ranges over **all** of $\{0, 1\}^{\mathbb{N}}$, and Theorem 1.1(3) gives

```math
m_1^{-1}\bigl(q^{(1)}(E) - c_{0,1}\bigr) = d(B) = m_2^{-1}\bigl(q^{(2)}(E) - c_{0,2}\bigr) \qquad \forall E \in \{0, 1\}^{\mathbb{N}}.
```

Recall that for $E$ with ones at $d_0 < d_1 < \cdots$, $q^{(j)}(E) = -c_j \sum_{t \ge 0} 2^{d_t} a_j^{-t-1} \in \mathbb{Z}_2$. Evaluating at three explicit parity streams yields:
1. **$E = 0^\infty$ ($q^{(1)}(0^\infty) = 0 = q^{(2)}(0^\infty)$):** $-m_1^{-1} c_{0,1} = -m_2^{-1} c_{0,2}$, leaving $m_1^{-1} q^{(1)}(E) = m_2^{-1} q^{(2)}(E)$ for all $E$.
2. **$E = 10^\infty$ ($d_0 = 0$):** $-c_1 m_1^{-1} a_1^{-1} = -c_2 m_2^{-1} a_2^{-1}$.
3. **$E = 110^\infty$ ($d_0 = 0, d_1 = 1$):** Subtracting the $10^\infty$ identity leaves $-2 c_1 m_1^{-1} a_1^{-2} = -2 c_2 m_2^{-1} a_2^{-2}$.

Because $2 \ne 0$ in $\mathbb{Z}_2$ and $a_j, c_j, m_j \in \mathbb{Z}_2^\times$, dividing (2) by (3) forces $a_1 = a_2$. Setting $\lambda := m_2 m_1^{-1} \in \mathbb{Z}_2^\times$, (2) gives $c_2 = \lambda c_1$ and (1) gives $c_{0,2} = \lambda c_{0,1}$. $\square$

### 1.2 Proposition 1.2 (Impossibility of Global Bitwise Complementation for $|a| \ge 3$)

Write $\overline{E} := (1 - E_0, 1 - E_1, \dots)$. The global complementation identity $E^{(2)}(B) = \overline{E^{(1)}(B)}$ holds for **every** $B \in \{0, 1\}^{\mathbb{N}}$ **if and only if** $a_1 = a_2 = 1$ and there exists $\lambda \in \mathbb{Z}_2^\times$ such that $c_2 = -\lambda c_1$, $m_2 = \lambda m_1$, and $c_{0,2} = \lambda(c_{0,1} + c_1)$ (concretely realized by $(1, -1, 0, 1)$ and $(1, 1, 1, 1)$ at $\lambda = 1$). In particular, **global bitwise complementation never occurs when $a_1 \ne 1$ or $a_2 \ne 1$**.

*Proof.* For $E^{(2)} = 1^\infty$ ($d_t = t$ for all $t \ge 0$), the $2$-adic geometric series converges to $q^{(2)}(1^\infty) = -c_2 \sum_{t=0}^\infty 2^t a_2^{-t-1} = -\frac{c_2}{a_2 - 2} \in \mathbb{Z}_2$. Suppose $E^{(2)}(B) = \overline{E^{(1)}(B)}$ for all $B \in \{0, 1\}^{\mathbb{N}}$, so $m_1^{-1}(q^{(1)}(E) - q^{(1)}(0^\infty)) = m_2^{-1}(q^{(2)}(\overline{E}) - q^{(2)}(1^\infty))$ for all $E$:
- At $E = 10^\infty$ ($\overline{E} = 01^\infty$, ones at $t + 1$ for $t \ge 0$, so $q^{(2)}(01^\infty) = 2 q^{(2)}(1^\infty)$): $\Delta_1 := q^{(1)}(10^\infty) - 0 = -c_1 a_1^{-1}$ pairs with $\Delta_2 := q^{(2)}(01^\infty) - q^{(2)}(1^\infty) = -\frac{c_2}{a_2 - 2}$.
- At $E = 010^\infty$ ($\overline{E} = 101^\infty$, ones at $0$ and $t + 1$ for $t \ge 1$): $\Delta'_1 := q^{(1)}(010^\infty) = -2 c_1 a_1^{-1} = 2 \Delta_1$, whereas
  ```math
  q^{(2)}(101^\infty) = -c_2\left(a_2^{-1} + \sum_{t=1}^\infty 2^{t+1} a_2^{-t-1}\right) = -c_2\left(a_2^{-1} + \frac{4 a_2^{-2}}{1 - 2 a_2^{-1}}\right) = -\frac{c_2(a_2 + 2)}{a_2(a_2 - 2)},
  ```
  giving $\Delta'_2 := q^{(2)}(101^\infty) - q^{(2)}(1^\infty) = -\frac{2 c_2}{a_2(a_2 - 2)} = \frac{2}{a_2} \Delta_2$.

Dividing $m_1^{-1} \Delta'_1 = m_2^{-1} \Delta'_2$ by $m_1^{-1} \Delta_1 = m_2^{-1} \Delta_2$ forces $2 = \frac{2}{a_2}$, hence $a_2 = 1$; symmetrically $a_1 = 1$. Conversely, at $a_1 = a_2 = 1$, $q^{(j)}(E) = -c_j d(E)$ and $d(\overline{E}) = -1 - d(E)$ in $\mathbb{Z}_2$, so $-m_2^{-1}(c_2(-1 - d(E)) + c_{0,2}) = -m_1^{-1}(c_1 d(E) + c_{0,1})$ holds for all $E$ iff $c_2 / m_2 = -c_1 / m_1$ and $(c_2 - c_{0,2}) / m_2 = -c_{0,1} / m_1$. $\square$

### 1.3 Proposition 1.3 (Affine vs Non-Affine $2$-Adic Conjugacies)

1. **Classification of affine $2$-adic conjugacies:** An affine bijection $h : \mathbb{Z}_2 \to \mathbb{Z}_2$, $h(y) = \lambda y + \beta$ ($\lambda \in \mathbb{Z}_2^\times, \beta \in \mathbb{Z}_2$), satisfies $h \circ T_{a_1, c_1} = T_{a_2, c_2} \circ h$ on $\mathbb{Z}_2$ **if and only if** either:
   - $\beta = 0$, $a_1 = a_2$, and $c_2 = \lambda c_1$ (parity-preserving odd-unit scaling); or
   - $\beta \equiv 1 \pmod 2$, $a_1 = a_2 = 1$, and $\beta = c_2 = -\lambda c_1$ (parity-reversing degenerate shift/negation).
2. **Why Bernstein–Lagarias topological conjugacy creates no affine obstruction:** Every map $T_{a,c}$ ($a, c \in \mathbb{Z}_2^\times$) is topologically conjugate on $\mathbb{Z}_2$ to the one-sided shift $\mathsf{s}$ on $\{0, 1\}^{\mathbb{N}}$ via $\Phi_{a,c} := \Psi_{a,c; 0,1}^{(\infty)} \circ d^{-1}$, so $h_{3 \to 5} := \Phi_{5,1}^{-1} \circ \Phi_{3,1} : \mathbb{Z}_2 \to \mathbb{Z}_2$ is a homeomorphism satisfying $h_{3 \to 5} \circ T_{3,1} = T_{5,1} \circ h_{3 \to 5}$ and $E^{(5)}(h_{3 \to 5}(x)) = E^{(3)}(x)$. However, coupling both transducers to one common input $B$ restricts $(y_1, y_2) = (c_{0,1} + m_1 d(B),\, c_{0,2} + m_2 d(B))$ to the **affine** graph $y_2 = (m_2 m_1^{-1}) y_1 + (c_{0,2} - m_2 m_1^{-1} c_{0,1})$. By Proposition 1.1 applied after any $k$-bit prefix cut $(C_{k,1}, M_{k,1}, C_{k,2}, M_{k,2})$, $h_{3 \to 5}$ cannot agree with **any** affine function on **any** nonempty $2$-adic cylinder $x_0 + 2^k \mathbb{Z}_2$.

*Proof of (1).* If $\beta \in 2\mathbb{Z}_2$, evaluating on $y \in 2\mathbb{Z}_2$ gives $\lambda y / 2 + \beta = (\lambda y + \beta)/2 \implies \beta = 0$, and evaluating on $y \in 1 + 2\mathbb{Z}_2$ gives $\lambda(a_1 y + c_1)/2 = (a_2 \lambda y + c_2)/2 \implies a_1 = a_2$ and $c_2 = \lambda c_1$. If $\beta \in 1 + 2\mathbb{Z}_2$, then $h(2\mathbb{Z}_2) = 1 + 2\mathbb{Z}_2$ and $h(1 + 2\mathbb{Z}_2) = 2\mathbb{Z}_2$; comparing $y$-slopes on $2\mathbb{Z}_2$ gives $\lambda / 2 = a_2 \lambda / 2 \implies a_2 = 1$, comparing $y$-slopes on $1 + 2\mathbb{Z}_2$ gives $\lambda a_1 / 2 = \lambda / 2 \implies a_1 = 1$, and comparing constant terms gives $\beta = (\beta + c_2)/2 \iff \beta = c_2$ on $2\mathbb{Z}_2$ and $\lambda c_1 / 2 + \beta = \beta / 2 \iff \beta = -\lambda c_1$ on $1 + 2\mathbb{Z}_2$, hence $\beta = c_2 = -\lambda c_1 \in 1 + 2\mathbb{Z}_2$. $\square$

---

## 2. Four-Tier State-Scope Hierarchy: All States vs Reachable States vs Initial State

Continuing deterministic block editing ([`Editing.md`](Editing.md)) requires block concentration **uniformly across all jointly reachable later states** $(C_{t,1}, M_{t,1}, C_{t,2}, M_{t,2})$, not merely at the startup state $(c_{0,1}, m_1, c_{0,2}, m_2)$. The four regimes below prove that initial-state behavior, reachable-state uniformity, and all-state uniformity are genuinely distinct properties:

| Tier & Canonical Pair | All $2$-Adic States $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ | Jointly Reachable Closure $\mathcal{K}_{\mathrm{reach}}$ | Fixed Initial State (Fair / $\alpha$-Admissible $B$) | Decisive Witness & Mechanism |
| --- | --- | --- | --- | --- |
| **I. Distinct multipliers** $(3, 1, 0, 1)$ & $(5, 1, 0, 1)$ ($a_1 \ne a_2$, $\|a_j\| \ge 3$) | **Holds** (`Theorem 2.1`, `Theorem 3.2(1)`) | **Holds** (subset of all states; $\mathrm{Cert}_{\mathrm{joint}}(4, 2) = \text{True}$) | **Holds** ($e^{-bN}$ tail & a.s. base-$4$/$8$ laws) | $\bigcap_k Z_k = \emptyset$; all $1,024$ mod-$8$ states have $\|\det D\| \in \{1, 2\}$ ($k_* = 3, v_* = 1$). |
| **II. Equal multiplier, disjoint slope cosets** $(3, 1, 0, 1)$ & $(3, -1, 0, 1) \simeq (3, 1, 0, -1)$ ($+X$ vs $-X$ under $T_{3,1}$) | **Fails** on $\mathcal{D}_{3, 1, -1} = \{(C, M, -C, -M)\}$ | **Holds** (`Theorem 3.2(2)` on $(\mathbb{Z}_2 \times \overline{\langle 3 \rangle})^2$) | **Holds** ($e^{-bN}$ tail & continuing joint editing work!) | At $(0, 1, 0, -1)$, $E^{(1)} = E^{(2)}$ everywhere; but reachable slopes stay in $\{1, 3\}^2 \bmod 8$, disjoint from $M_2 \equiv -M_1 \pmod 8$ ($4,096$ mod-$16$ states, $k_* = 4, v_* = 0$). |
| **III. Equal multiplier, same coset, integer coalescence** $(3, 1, 0, 1)$ & $(3, 1, 1, 1)$ ($X$ vs $X + 1$ under $T_{3,1}$) | **Fails** on $\mathcal{D}_{3, 1, 1} = \{(C, M, C, M)\}$ | **Fails** ($(2, 3, 2, 3) \in \mathcal{D}_{3,1,1}$ is reached in $3$ steps!) | **Fails** with probability $\ge \alpha^3$ ($\ge 1/8$ on fair $B$; $3,108 / 8,192$ by step $13$) | At site $0$, $E^{(1)}_0 \ne E^{(2)}_0$ always; yet on $B_{0:3} = \texttt{001}$ ($X = 8z + 4$), $T_{3,1}^3(8z + 4) = 3z + 2 = T_{3,1}^3(8z + 5)$, so $E^{(1)}_i = E^{(2)}_i$ for all $i \ge 3$! |
| **IV. Equal multiplier, same $2$-adic coset, non-power ratio** $(3, 1, 0, 1)$ & $(3, 1, 0, 11)$ ($11 \equiv 3 \pmod 8 \in \overline{\langle 3 \rangle} \setminus 3^{\mathbb{Z}}$) | **Fails** on $\mathcal{D}_{3, 1, 1}$ | **Fails** ($\mathcal{K}_{\mathrm{reach}} \cap \mathcal{D}_{3,1,1} = \mathcal{D}_{3,1,1} \ne \emptyset$; $\mathrm{Cert}_{\mathrm{joint}}(M, 5)$ fails on reachable integer states!) | **Open** (first unsupplied premise; $3^{J_1} \ne 11 \cdot 3^{J_2}$ in $\mathbb{Z}$, yet mod-$2^r$ diagonal is visited!) | $89 / 8,192$ of $13$-bit prefixes hit $(C_1, M_1) \equiv (C_2, M_2) \pmod{16}$ and $48 / 32,768$ of $15$-bit prefixes hit $(C_1, M_1) \equiv (C_2, M_2) \pmod{32}$ (e.g. $X_{15} = 929 \mapsto (188, 6561)$ vs $(6140, 216513) \equiv (28, 1) \pmod{32}$ in [`verify.py`](verify.py) Check 4), forcing $E^{(1)}_{15:20} = E^{(2)}_{15:20}$ and blocking level $j = 5$ ($1/5 < 1/4$) on all $32$ $5$-bit continuations. |

---

## 3. Explicit Failure Controls: Positive-Density vs Fixed-Lag vs Boundary Artifacts

1. **Identical and odd-unit scaled pairs (lag-$0$ positive-density failure with vanishing marginal errors):** For $(5, 1, 0, 1)$ and $(5, -1, 0, -1)$ ($\lambda = -1$), or $(3, 1, 0, 1)$ and $(3, 3, 0, 3)$ ($\lambda = 3$), Theorem 2.1's single-partner marginals hold ($f_N(E^{(j)}; v) \to 2^{-\ell}$), yet $E^{(1)} = E^{(2)}$ everywhere forces $f_N(E^{(1)}, E^{(2)}; 0, 1) = 0 \ne 1/4$ and mixed Walsh average $\overline{\chi}_{N; 1, 1} \equiv +1 \ne 0$.
2. **Delayed even-slope shift-conjugate pair (passes all width-$1$ lag-$0$ mixed tests, fails width-$2$ lag-$0$ and width-$1$ lag-$1$ with positive density):** Pair $Q_1 = (3, 1, 0, 1)$ ($m_1 = 1$) with $Q_2 = (3, 1, 0, 2)$ ($m_2 = 2$, violating $m_2 \in \mathbb{Z}_2^\times$). On every input $B$, $2 X_n$ is even at step $0$, so $E^{(2)}_0 = 0$ and $T_{3,1}(2 X_n) = X_n$, forcing the exact lag-$1$ shift identity
   ```math
   E^{(2)}_{i+1} = E^{(1)}_i \qquad \text{for all } i \ge 0.
   ```
   Under fair input $B$, $E^{(1)}$ is base-$2$ normal, so **at width $\ell = 1$ and lag $0$**, $(E^{(1)}_i, E^{(2)}_i) = (E^{(1)}_i, E^{(1)}_{i-1})$ for $i \ge 1$ has empirical pair frequency $f_N(E^{(1)}, E^{(2)}; b_1, b_0) = f_N(E^{(1)}; b_0 b_1) + O(1/N) \to 1/4$ — **every width-$1$ lag-$0$ mixed character vanishes asymptotically!** Yet **at width $\ell = 2$** (or lag $1$ at width $1$), $(E^{(1)}_{i:i+2}, E^{(2)}_{i:i+2}) = ((E^{(1)}_i, E^{(1)}_{i+1}), (E^{(1)}_{i-1}, E^{(1)}_i))$ forces the second bit of $E^{(2)}_{i:i+2}$ to equal the first bit of $E^{(1)}_{i:i+2}$ for every $i \ge 1$, so $f_N(E^{(1)}, E^{(2)}; \texttt{00}, \texttt{01}) = 0 \ne 1/16$ and the width-$2$ mixed Walsh character $\chi_{\texttt{10}, \texttt{01}}$ satisfies $\overline{\chi}_{N; \texttt{10}, \texttt{01}} \to +1 \ne 0$.
3. **Degenerate multipliers $|a| = 1$ (bounded-state obstruction):** For $a_1, a_2 \in \{+1, -1\}$ with integer parameters, $|M_{i,j}| = |m_j|$ and $|C_{i,j}| \le \max(|c_{0,j}|, |m_j| + |c_j|)$ take only $S < \infty$ joint states; for $4^r > S$, each input word $u \in \{0, 1\}^r$ can emit at most $S < 4^r$ partner pairs $(v, w)$, forcing joint discrepancy $\ge 8^{-r}$ on every input stream.
4. **Post-word state choice and past-only conditioning:** Choosing $c_{0,1} = -m_1 X_N$ or $c_{0,2} = -m_2 X_N$ after observing fair $B^N$ forces $E^{(1)N} = 0^N$ or $E^{(2)N} = 0^N$. Sampling $E^{(3)} \sim \mathrm{Ber}(1/3)^N$ i.i.d. and setting $B^N = (\Psi_{3,1; 0,1}^{(N)})^{-1}(E^{(3)N})$ satisfies past-only $\Pr(B_i = b' \mid B_{0:i}) \in \{1/3, 2/3\} \ge 1/3$ while $f_N(E^{(3)}; 1) \to 1/3 \ne 1/2$, refuting any weakening of two-sided $R_{-i}$ conditioning to past-only $R_{0:i}$.

---

## 4. Literature Comparison, Attribution, and First Unsupplied Premises

### 4.1 Exact Comparison with Phase 91, `plasma-ai/collatz`, and rStation

- **`plasma-ai/collatz` `joint_digits.tex` (`356812b5` and `e501190a`) and Phase 91 [`GF-651`](../../phase91/Collatz/Core/Provenance.md):** Audited line-by-line at both commits in [`Phase 91 Provenance §2`](../../phase91/Collatz/Core/Provenance.md). `joint_digits.tex` analyzes **one** map $T_{3,1}$ (`entropy_tests` at `356812b5` L609–L626 / `e501190a` L613–L630; `entropy_affine` at L52–L61 / L56–L65), extracting $r - o(r)$ bits of conditional slope entropy from the single $1$-dimensional orbit $\langle 3 \bmod 2^r \rangle$. We credit `plasma-ai/collatz` and rStation (`collatz_297` v1, `collatz_301` v2, `collatz_393` v1) for the random-cut compactness, first-bit flip domination, and subblock concentration framework without making any priority claim. Neither `joint_digits.tex` nor `collatz_301` v2 / `collatz_393` v1 proves $2r - o(r)$ joint two-slope conditional entropy or joint normality of $(E^{(3)}, E^{(5)})$ on a common input.
- **`plasma-ai/collatz` `reflected_words.tex` (at `356812b5`, access note and scope boundary):** Live network access is disabled under this isolated execution contract, so `paper/parts/p03_long_parity_words/reflected_words.tex` (and any upstream commits after `e501190a`) was not fetched over the network; no line-locator or formal-tier assertion about `reflected_words.tex` is made here. Mathematically, reflected parity words concern **two affinely reflected inputs (such as $+x$ and $-x$, or $x$ and a reflected affine image) fed to the same map $T_{3,1}$**. By odd-unit scaling $T_{3,1}(-x) = -T_{3,-1}(x)$ ($\lambda = -1$), feeding $+X$ and $-X$ to $T_{3,1}$ is identical on every input $B$ to Tier II above: $(3, 1, 0, 1)$ vs $(3, -1, 0, 1)$ ($a_1 = a_2 = 3$), where all-state uniformity fails on $\mathcal{D}_{3, 1, -1}$ while reachable-coset uniformity holds on $(\mathbb{Z}_2 \times \overline{\langle 3 \rangle})^2$. That single-multiplier reflected regime is strictly distinct from Tier I ($a_1 = 3 \ne 5 = a_2$), where $\bigcap_k Z_k = \emptyset$ and full all-state uniformity holds across all $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$.
- **Phase 91 [`GF-655`](../../phase91/Transducers/Editing.md):** `GF-655` established single-partner state-uniform decorrelation for all odd $|a| \ge 3$ and edited one stream $B$ against a finite union of **separate** single-partner tests (allowing scaled duplicates such as $(5,1,0,1)$ and $(5,-1,0,-1)$ in its test family). Package B upgrades separate marginals to simultaneous base-$4$ paired and base-$8$ triple product laws via $(2^\ell - 1)^2$ mixed Walsh control.

### 4.2 First Unsupplied Premises / Open Boundaries

1. **Fixed-initial-state almost-sure law in Tier IV (equal multiplier, same $2$-adic slope coset, non-power slope ratio):** For pairs such as $(3, 1, 0, 1)$ and $(3, 1, 0, 11)$ ($a_1 = a_2 = 3$, $11 \in \overline{\langle 3 \rangle} \setminus 3^{\mathbb{Z}}$), exact integer slope equality $3^{J_{i,1}} = 11 \cdot 3^{J_{i,2}}$ never occurs, yet reachable trajectories enter arbitrary mod-$2^r$ neighborhoods of the diagonal $\mathcal{D}_{3, 1, 1}$ (blocking reachable-state uniformity and $\mathrm{Cert}_{\mathrm{joint}}(M, j)$ for all $j \ge 5$). Deciding whether $(E^{(1)}, E^{(2)})$ is still almost surely base-$4$ normal from the fixed initial state $(0, 1, 0, 11)$ under fair $B$ requires an **unsupplied quantitative non-concentration estimate away from $\mathcal{D}_{a, c_1, c_2}$** along the forward trajectory.
2. **Simultaneous $k \ge 3$ distinct multipliers and closed-form subblock length $L(\alpha, \ell, \varepsilon)$:** Extending Lemma 3.1 from $k = 2$ distinct multipliers to $k \ge 3$ pairwise distinct multipliers $|a_1|, \dots, |a_k| \ge 3$ requires excluding every proper affine hyperplane in $\mathbb{R}^k$ for $w \mapsto (J_{m,1}(w), \dots, J_{m,k}(w))$ across all $k$-tuples of $2$-adic states (an unsupplied $k$-row $2$-adic linear-independence / Wronskian lemma on $q^{(1)}, \dots, q^{(k)}$). Likewise, while $L(\alpha, \ell, \varepsilon)$ and $L^*_{\mathrm{joint}}(j)$ are total computable via rational LP / finite tile search, an explicit elementary upper bound on $L(\alpha, \ell, \varepsilon)$ requires a quantitative joint $2$-adic Fourier decay bound across $(C_1, M_1, C_2, M_2)$.
