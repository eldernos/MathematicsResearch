# Phase 52 Wave I — Lane W1-W2 (Campaign VII: Protected Wildcard #2): Coprime Word-Partition & Walsh–Kubert Laws, Sharp Pairwise Transition–Discrepancy Bounds, Universal Linear-Functional Monicity Barrier, and Power-Law $\Omega(N^{1/D})$ Upgrades Across `BC-01`–`BC-07`

- **Lane:** `W1-W2` (`Neon`, native `self`), Campaign VII (Protected Wildcard #2), branch `research/phase-52-classical-digit-obstructions`.
- **Owned Verifier:** [`scripts/phase52_w2_wildcard_neon.py`](../../scripts/phase52_w2_wildcard_neon.py) (standard library only; exact `int`/`Fraction` arithmetic; zero floats, zero `ast.Div`, zero `assert`; passes both embedded AST audit and `scripts/research_tools.py:audit_zero_float(..., checked_powers=True)`; byte-identical stdout under `python -I -B` and `python -I -B -O`; `23,516` exact checks).
- **Evidence Discipline & Scope:** Every result below carries an explicit repository evidence label (`Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). **No single-constant benchmark status changes:** all unresolved classical normality, discrepancy, and single-constant digit-occurrence benchmarks (`BC-01`–`BC-50`, `OB-01`–`OB-19`, `EOP-01`–`EOP-15`) remain unchanged. Finite digit prefix checks are finite measurements only. Cross-model / AI review is not independent human peer review.

---

## Mandatory Opening Block

- **(a) Desired conclusion:** Establish new unconditional quantitative digit, word, transition, and discrepancy theorems for **single named classical constants** (especially $\sqrt{2}$ `BC-01`, $\varphi$ `BC-04`, $\sqrt[3]{2}$ `BC-05`, $\rho$ `BC-06`, $\sqrt{2}+\sqrt{3}$ `BC-07`, $\ln 2$ `BC-09`, $\pi$ `BC-08`, $e$ `BC-16`) — in particular breaking `BA-231` to prove $T_2(N; \sqrt{2}) = \Omega(\sqrt{N})$, or proving $D^+(x; 2) < 1$ / ternary `1` / base-4 `0` / decimal `7` recurrence on a single named constant.
- **(b) Strongest established input:**
  - `GF-470` (`Lean+Paper`, Phase 51): Universal exact single-digit partition identity $\sum_{k=0}^{b-2} C_d(N; x + \frac{k}{b-1}) + C_{b-1-d}(N; (b-1)x) = N$ ($m = b - 1, L = 1$) and linear-state Farey carry automata yielding pointwise transition-to-digit bounds $T_b(N; x) \le (T_{\max}+2) K(N) + T_{\max}$ across bases $3, 4, 5, 10$ (polylogarithmic $\Omega((\log N)^{3/2}/\sqrt{\log\log N})$ simultaneous digit counts via Bugeaud–Evertse 2008).
  - `GF-466` (`Lean+Paper`) & `GF-467` (`Paper`, Phase 51): Degree-$D$ ordered-sum interval domination ($\beta_2 > 110369/100000$, $\beta_3 > 1107/1000$, $\beta_D > 223/200$ for $D \ge 4$), yielding $\Omega(N^{1/D})$ binary digits for real algebraic integers, $\Omega(\sqrt{N})$ binary transitions and equal-pair sums for the non-monic quadratic $1/\sqrt{5}$, and $\Omega(\sqrt{N})$ ternary `1`s for the reciprocal pair $(1/\sqrt{5}, \sqrt{5})$.
  - `CC-04` (`Lean`) / `GF-322`: $D^+(x; 2) < 1 \iff \liminf_N T_2(N; x)/N > 0$.
  - `BA-231` (`Paper`, Phase 51): Genuine zero signed carries at ordinary cuts (`U_17 = 0` for $\sqrt{2}$, `U_5 = 0` for $\varphi$) and Gauss's lemma blocking Kaneko's unit-congruence method directly on monic quadratics.
- **(c) First missing implication:**
  1. For single-constant monic binary transitions $T_2(N; \sqrt{2}) = \Omega(\sqrt{N})$: either average (non-pointwise) nonvanishing of signed carries on $\sqrt{2}$ itself, or a transfer mechanism from a non-monic rational-affine image $z = (r\alpha + s)/q$ back to $\alpha$ alone.
  2. For single-constant $D^+(x; 2) < 1$: upgrading exact pair/tuple transition conservation from all-$N$ $\min(D_N(x; b), D_N(x + \frac{1}{b+1}; b)) \le 1 - 1/b^2$ to a single stream without alternating-block oscillation.
  3. For single-constant ternary `1`, base-4 `0`, or decimal `7`: breaking tuple symmetry to isolate one individual stream inside $(\alpha/q, \dots, \alpha)$.
- **(d) Proposed new arithmetic input (four coupled results proved here):**
  1. **Universal Coprime-$m$ Overlapping Word-Partition & Walsh–Kubert Theorem (Theorem 1):** Generalize `GF-470` F2.1 to **every** base $b \ge 2$, **every** overlapping word length $L \ge 1$, and **every** coprime integer $m = q b^L + r$ ($\gcd(m, b) = 1$), yielding zero-reflection pure-translation linear laws at $m = b^L + 1$, exact all-odd-$m$ binary Rademacher ($R_1$) and adjacent-bit Walsh ($R_1 R_2$) Kubert identities, exact binary transition conservation $\sum_{k=0}^{m-1} T_2(N+1; x + k/m) \pm T_2(N+1; mx) = \frac{m \pm 1}{2} N$, and the exact classification of Kubert-eigenfunction anchored Walsh characters ($L \le 2$ universal across all odd $m$; $L \ge 3$ iff $m \equiv \pm 1 \pmod{2^L}$, with sign $(-1)^{|S|+1}$ at $-1$).
  2. **Sharp 2-Stream Markov Transition & Universal All-$N$ Pair Discrepancy Theorem (Theorem 2):** Prove via an explicit 1-bit coboundary on the 24-state $\mathbb{Z}/12\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ doubling automaton the **sharp** all-$N$ binary inequalities $2 T_2(N+1; x) + T_2(N+1; x+1/3) \ge N - 1$ (equivalently $E_2(N; x+1/3) \le 2 T_2(N+1; x) + 1$) and $T_2(N+1; x) + T_2(N+1; x+1/3) \ge \frac{2N-2}{3}$ (constraining simultaneous accumulation points $(t_x, t_{x+1/3})$ along a common subsequence to the lower supporting lines $2t_x + t_y \ge 1$ and $t_x + 2t_y \ge 1$, attained at $x = 0$, $x = 2/3$, and the period-6 orbit $x \in \{1/9, 4/9\}$); prove the **zero-loss pointwise** inequality $T_b(N+1; x) + T_b(N+1; x + \frac{1}{b+1}) \ge N$ for every base $b \ge 3$; and combine both with the exact circular-displacement lemma $d_{\mathbb{T}}(u, \{bu\}) \ge 1/b^2$ on $E_b^c$ to prove the **universal all-$N$ pair discrepancy bound** $\min(D^-(x; b), D^-(x + \frac{1}{b+1}; b)) \le 1 - 1/b^2$ for **every** base $b \ge 2$ and **every** real $x \in \mathbb{R}$ (with explicit finite-$N$ bounds $\le 3/4 + 2/(3N)$ for all $N \ge 1$ at $b=2$ and $\le 1 - 1/b^2$ for all $N \ge 4$ at $b \ge 3$).
  3. **Universal Rational-Affine Linear-Functional Monicity Barrier (Theorem 3 — Sharp Extension of `BA-231`):** Prove that under either of two natural periodic-vanishing hypotheses on a rational-affine image $z = (r\alpha + s)/q$ ($\gcd(q, b) = 1$) of an algebraic integer $\alpha$ paired with an integer-coefficient linear digit functional $w_i = \sum_{j=0}^L c_j d_{i+j}(z) + c_*$, the value $y = \sum_{i\ge 1} w_i b^{-i}$ collapses into $\mathbb{Z}[\alpha]$ and is **always an algebraic integer**, blocking Kaneko's unit-congruence method.
  4. **Universal Power-Law $\Omega(N^{1/D})$ Upgrade of `GF-470` Across All Seven Algebraic Benchmarks `BC-01`–`BC-07` (Theorem 4 — Coupling `GF-467` $\times$ `GF-470`):** Prove that for every real algebraic integer $\alpha$ of degree $D \ge 2$ with constant term $a_0$ and every $q > 1$ with $\gcd(q, b(b^\ell - 1)a_0) = 1$, $z = \alpha / q$ automatically satisfies `GF-467` Case 2 for lag-$\ell$ differences (and binary equal pairs when $\gcd(q, 6a_0) = 1$), with exact primitive polynomial $P(Y)$ and computable rational cycle mean $m$. Plugging $z = \alpha / q$ into `GF-470` F2.2's carry automata with $q \in M$ upgrades **all seven algebraic benchmarks** `BC-01`–`BC-07` ($\sqrt{2}, \sqrt{3}, \sqrt{5}, \varphi, \sqrt[3]{2}, \rho, \sqrt{2}+\sqrt{3}$) from $(\log N)^{3/2}/\sqrt{\log\log N}$ to **explicit power-law lower bounds $\Omega(N^{1/D})$** across bases $2, 3, 4, 10$ (ternary `1` pairs $(\alpha/5, \alpha)$ beating `GF-467`'s $(1/\sqrt{5}, \sqrt{5})$ constant for `BC-01, 02, 04`; base-4 outer-digit pure-positive triples $(\alpha/7, 5\alpha/7, \alpha)$; base-10 decimal-`7` pure-positive 14-tuples containing $\alpha$; and single-constant binary $T_2(N; \alpha/3)$ and $E_2(N; \alpha/5), E_2(N; \alpha/7)$).
- **(e) Smaller result worth keeping:** All four theorems are self-contained, sharp, and immediately registrable — including the explicit 1-bit coboundary proof for $(x, x+1/3)$, the exact universal discrepancy bound $1 - 1/b^2$, the exact alternating-block countermodel for $D^+ = 1$, the sharp linear-functional monicity barrier extending `BA-231`, and all 21 exact rational cycle constants for `BC-01`–`BC-07`.
- **(f) Closest previous attempt + exact countermodel it admits:**
  - `GF-470` (Phase 51 `W1-F`): established only $(m = b-1, L = 1)$ (requiring reflection $b-1-d$ and the multiplied stream $(b-1)x$ for linear counts; giving only polylogarithmic $(\log N)^{3/2}$ counts for F2.2 tuples) and had no pairwise transition or discrepancy bound.
  - `GF-467` / `BA-231` (Phase 51 `W1-A2` / `W2-Exchange`): established $\Omega(\sqrt{N})$ binary transitions/equal-pairs and ternary-`1` pair counts only for $1/\sqrt{5}$, and refuted pointwise signed-carry nonvanishing for monic $\sqrt{2}, \varphi$ without settling whether rational-affine shifts/quotients could bypass `BA-231`. Here Theorem 3 exhibits the universal monicity collapse for all linear functionals, while Theorem 2 exhibits the explicit alternating-block countermodel achieving $D^+(x; 2) = D^+(x + 1/3; 2) = 1$ simultaneously despite $\min(D_N(x; 2), D_N(x + 1/3; 2)) \le 3/4 + 2/(3N)$ at every $N$.

---

## 1. Theorem 1 — Universal Coprime-$m$ Overlapping Word-Partition & Walsh–Kubert Distribution Laws

Let $b \ge 2$ be an integer base and $L \ge 1$ an integer word length. For any real $y \in \mathbb{R}$ and $n \ge 1$, let $d_n(y) = \lfloor b \{b^{n-1} y\} \rfloor \in \{0, \dots, b-1\}$ denote the $n$-th canonical base-$b$ fractional digit of $y$, and let
$$w_n^{(L)}(y) = \left\lfloor b^L \{b^{n-1} y\} \right\rfloor = \sum_{j=0}^{L-1} d_{n+j}(y)\, b^{L-1-j} \in \{0, \dots, b^L - 1\}$$
denote the length-$L$ overlapping base-$b$ word starting at position $n$. Write $C_W^{\mathrm{ov}}(N; y) = \#\{1 \le n \le N : w_n^{(L)}(y) = W\}$ and $\overline{W} = b^L - 1 - W$ for the digitwise complement.

**Theorem 1 (`Paper proof` + `Finite certificate`).** *Fix integers $b \ge 2$, $L \ge 1$, and $m \ge 1$ with $\gcd(m, b) = 1$. Write $m = q b^L + r$ with $q = \lfloor m / b^L \rfloor \ge 0$ and $1 \le r \le b^L - 1$.*

1. *(Universal Coprime-$m$ Overlapping Word-Partition Identity)* *For **every** real number $x \in \mathbb{R}$ (including all rational boundaries), every word $W \in \{0, \dots, b^L - 1\}$, and every $N \ge 1$,*
   $$\sum_{k=0}^{m-1} C_W^{\mathrm{ov}}\!\left(N;\, x + \frac{k}{m}\right) \;=\; q N + \sum_{j=0}^{r-1} C_{(mW + j) \bmod b^L}^{\mathrm{ov}}\big(N;\, m x\big).$$
2. *(Minus-One Overlapping Conservation & Plus-One Zero-Reflection Pure-Translation Laws)*
   - *When $m = q b^L - 1$ ($q \ge 1$):*
     $$\sum_{k=0}^{q b^L - 2} C_W^{\mathrm{ov}}\!\left(N;\, x + \frac{k}{q b^L - 1}\right) + C_{\overline{W}}^{\mathrm{ov}}\!\big(N;\, (q b^L - 1)x\big) \;=\; q N.$$
     *(At $q = 1, L = 1$, this recovers `GF-470` F2.1; at $q = 1, L \ge 2$, it extends F2.1 to **overlapping** length-$L$ words across all $L$ alignments simultaneously.)*
   - *When $m = q b^L + 1$ ($q \ge 1$):*
     $$\sum_{k=0}^{q b^L} C_W^{\mathrm{ov}}\!\left(N;\, x + \frac{k}{q b^L + 1}\right) - C_W^{\mathrm{ov}}\!\big(N;\, (q b^L + 1)x\big) \;=\; q N.$$
     *In particular, the exact plus-one identity retains the single multiplied stream $C_W^{\mathrm{ov}}(N; (b^L+1)x) \ge 0$, so dropping it gives the zero-reflection pure-translate **lower bound** $\sum_{k=0}^{b^L} C_W^{\mathrm{ov}}(N; x + \frac{k}{b^L+1}) \ge N$ identically at every prefix $N \ge 1$ (forcing upper overlapping word-$W$ frequency $\ge \frac{1}{b^L + 1}$ among the $b^L + 1$ pure translates alone).*
3. *(All-Odd-$m$ Binary Rademacher, Adjacent-Bit Walsh, and Transition Conservation Laws)* *In base $b = 2$, write $s_n(y) = (-1)^{d_n(y)}$ and $\sigma_n(y) = (-1)^{d_n(y) + d_{n+1}(y)}$, and let $T_2(N+1; y) = \#\{1 \le n \le N : d_n(y) \ne d_{n+1}(y)\} = C_{01}^{\mathrm{ov}}(N; y) + C_{10}^{\mathrm{ov}}(N; y)$. For **every odd integer $m \ge 1$**, **every real $x \in \mathbb{R}$**, and **every $n, N \ge 1$**:*
   $$\sum_{k=0}^{m-1} s_n\!\left(x + \frac{k}{m}\right) \;=\; s_n(mx), \qquad \sum_{k=0}^{m-1} \sigma_n\!\left(x + \frac{k}{m}\right) \;=\; (-1)^{(m-1)/2}\, \sigma_n(mx).$$
   *Equivalently, binary transitions obey exact conservation:*
   $$\sum_{k=0}^{m-1} T_2\!\left(N+1;\, x + \frac{k}{m}\right) + T_2(N+1;\, mx) \;=\; \frac{m + 1}{2}\, N \qquad (m \equiv 3 \bmod 4),$$
   $$\sum_{k=0}^{m-1} T_2\!\left(N+1;\, x + \frac{k}{m}\right) - T_2(N+1;\, mx) \;=\; \frac{m - 1}{2}\, N \qquad (m \equiv 1 \bmod 4).$$
   *(In particular, at $m = 3$, $\sum_{k=0}^2 \sigma_n(x+k/3) + \sigma_n(3x) = 0$ pointwise at every index $n$, and $T_2(N+1; x) + T_2(N+1; x+1/3) + T_2(N+1; x+2/3) + T_2(N+1; 3x) = 2N$.)*
4. *(Exact Classification of Binary Anchored Walsh–Kubert Eigenfunctions)* *For any nonempty subset $S \subset \{1, \dots, L\}$ with $1, L \in S$, let $W_S(u) = \prod_{j \in S} (-1)^{d_j(u)}$ be the anchored Walsh character (`GF-313`). Then for an odd integer $m \ge 1$, $W_S$ satisfies a pointwise Kubert eigenrelation $\sum_{k=0}^{m-1} W_S(u + k/m) = \varepsilon_S(m) W_S(mu)$ (on interior points $u \notin \frac{1}{2^L m}\mathbb{Z}$) with $\varepsilon_S(m) \in \{\pm 1\}$ **if and only if** $m \equiv \pm 1 \pmod{2^L}$, with exact eigenvalues $\varepsilon_S(m) = +1$ for $m \equiv +1 \pmod{2^L}$ and $\varepsilon_S(m) = (-1)^{|S|+1}$ for $m \equiv -1 \pmod{2^L}$. Consequently, $W_S$ is a Kubert eigenfunction for **all odd $m \ge 1$** if and only if $L \le 2$ (namely $R_1$ with $\varepsilon = +1$ and $R_1 R_2$ with $\varepsilon = (-1)^{(m-1)/2}$).*

*Proof.* (1) Fix $n \ge 1$, put $u = \{b^{n-1} x\} \in [0, 1)$, and write $w = \{mu\} = \{m b^{n-1} x\} \in [0, 1)$. Because $\gcd(m, b) = 1$, multiplication by $b^{n-1}$ permutes $\mathbb{Z}/m\mathbb{Z}$ bijectively, so as $k$ runs over $\{0, \dots, m-1\}$ the shifted fractional parts $\{b^{n-1}(x + k/m)\} = \{u + b^{n-1} k / m\}$ coincide as a set with $\{(a + w)/m : 0 \le a \le m-1\}$. An index $a \in \{0, \dots, m-1\}$ lands in the half-open cylinder $[W/b^L, (W+1)/b^L)$ iff
$$\frac{m W}{b^L} - w \;\le\; a \;<\; \frac{m(W+1)}{b^L} - w.$$
Write $mW = Q_0 b^L + R_0$ and $m(W+1) = Q_1 b^L + R_1$ with $0 \le R_0, R_1 < b^L$. Since $0 \le w < 1$ and $0 \le R_i/b^L < 1$, we have $\frac{R_i}{b^L} - w \in (-1, 1)$, and the smallest integer $\ge Q_i + \frac{R_i}{b^L} - w$ is $Q_i + \mathbf{1}_{w < R_i/b^L}$ identically (including when $w = R_i/b^L$). Subtracting gives
$$\#\left\{0 \le k < m : w_n^{(L)}(x + k/m) = W\right\} = (Q_1 - Q_0) + \mathbf{1}_{w < R_1/b^L} - \mathbf{1}_{w < R_0/b^L}.$$
Since $m(W+1) - mW = q b^L + r$:
- If $R_0 + r < b^L$: $Q_1 - Q_0 = q$ and $R_1 = R_0 + r > R_0$, so the indicator difference is $\mathbf{1}_{R_0/b^L \le w < R_1/b^L} = \sum_{j=0}^{r-1} \mathbf{1}_{w_n^{(L)}(mx) = R_0 + j}$.
- If $R_0 + r \ge b^L$: $Q_1 - Q_0 = q + 1$ and $R_1 = R_0 + r - b^L < R_0$, so $1 + \mathbf{1}_{w < R_1/b^L} - \mathbf{1}_{w < R_0/b^L} = \mathbf{1}_{w \ge R_0/b^L} + \mathbf{1}_{w < R_1/b^L} = \sum_{j=0}^{r-1} \mathbf{1}_{w_n^{(L)}(mx) = (R_0 + j) \bmod b^L}$.

Summing over $1 \le n \le N$ yields (1) with zero boundary exceptions.

(2) For $m = q b^L - 1 = (q-1) b^L + (b^L - 1)$, the $b^L - 1$ residues $((q b^L - 1)W + j) \bmod b^L$ ($0 \le j \le b^L - 2$) omit precisely the single residue $(-W - 1) \bmod b^L = b^L - 1 - W = \overline{W}$, giving $(q-1)N + (N - C_{\overline{W}}^{\mathrm{ov}}(N; mx)) = qN - C_{\overline{W}}^{\mathrm{ov}}(N; mx)$. For $m = q b^L + 1$, $r = 1$ and $mW \equiv W \pmod{b^L}$, giving $qN + C_W^{\mathrm{ov}}(N; mx)$ immediately.

(3) For $b = 2, L = 1$, every odd $m$ writes $m = 2q + 1$, so (2) gives $\sum_{k=0}^{m-1} C_1(N; x + k/m) = \frac{m-1}{2} N + C_1(N; mx)$, which rearranges to $\sum_{k=0}^{m-1} s_n(x + k/m) = s_n(mx)$. For $b = 2, L = 2$, every odd $m$ satisfies either $m = 4q + 1$ (giving $\sum_{k=0}^{m-1} C_W^{\mathrm{ov}}(x+k/m) = qN + C_W^{\mathrm{ov}}(mx)$ for each $W \in \{01, 10\}$; summing over $W \in \{01, 10\}$ gives $\sum T_2(x+k/m) = 2qN + T_2(mx) = \frac{m-1}{2}N + T_2(mx)$) or $m = 4q - 1$ (giving $\sum_{k=0}^{m-1} C_W^{\mathrm{ov}}(x+k/m) + C_{\overline{W}}^{\mathrm{ov}}(mx) = qN$; since $\overline{01} = 10$ and $\overline{10} = 01$, summing over $W \in \{01, 10\}$ gives $\sum T_2(x+k/m) + T_2(mx) = 2qN = \frac{m+1}{2}N$). Using $\sigma_n = 1 - 2\mathbf{1}_{\mathrm{trans}}$ yields the adjacent-bit Walsh identity.

(4) Because $W_S$ is constant on each $2^L$-cylinder $W$ with mean $0$ ($\sum_{W=0}^{2^L-1} W_S(W) = 0$) and reflection parity $W_S(\overline{W}) = (-1)^{|S|} W_S(W)$, summing (2) against $W_S(W)$ yields:
- for $m = q 2^L + 1$: $\sum_{k=0}^{m-1} W_S(u + k/m) = \sum_W W_S(W)(q + \mathbf{1}_{w_1^{(L)}(mu) = W}) = W_S(mu)$;
- for $m = q 2^L - 1$: $\sum_{k=0}^{m-1} W_S(u + k/m) = \sum_W W_S(W)(q - \mathbf{1}_{w_1^{(L)}(mu) = \overline{W}}) = - W_S(\overline{w_1^{(L)}(mu)}) = (-1)^{|S|+1} W_S(mu)$.
Conversely, for $L \le 2$, every odd $m$ satisfies $m \equiv \pm 1 \pmod{2^L}$. Now let $L \ge 3$ and put $M = 2^L$, $f_j = W_S(j/M)$ ($j \in \mathbb{Z}/M\mathbb{Z}$), and $\Delta_j = f_j - f_{j-1}$ for the cyclic jump across $u = j/M$. Because $\gcd(m, M) = 1$, for each $j$ the shifted point $j/M + k/m$ ($0 \le k < m$) lies in $\frac{1}{M}\mathbb{Z}$ only at $k = 0$; hence as $u$ increases past $j/M$, the left-hand sum $\sum_{k=0}^{m-1} W_S(u + k/m)$ jumps by $\Delta_j$ while $\varepsilon W_S(mu)$ jumps by $\varepsilon \Delta_{mj}$. An eigenrelation therefore forces $\Delta_{mj} = \varepsilon \Delta_j$ for all $j \in \mathbb{Z}/M\mathbb{Z}$. Let $G \le (\mathbb{Z}/M\mathbb{Z})^\times$ be the subgroup of odd residues $m$ admitting a sign $\varepsilon(m) \in \{\pm 1\}$ with $\Delta_{mj} = \varepsilon(m)\Delta_j$ for all $j$; we already proved $-1 \in G$. Suppose $m \in G$ with $m \not\equiv \pm 1 \pmod M$. Replacing $m$ by $-m \in G$ if necessary, assume $m \equiv 1 \pmod 4$ and write $t = v_2(m - 1) \in \{2, \dots, L - 1\}$. Because $(1 + 2^t u)^2 = 1 + 2^{t+1} u(1 + 2^{t-1} u)$ has $2$-adic valuation $t + 1$ for odd $u$ and $t \ge 2$, squaring $L - 1 - t$ times produces $h = m^{2^{L-1-t}} \equiv 1 + M/2 \pmod M$ inside $G$. Since $L \in S$ (last-bit anchor), $f_{2r+1} = -f_{2r}$ so $\Delta_{2r+1} = 2 f_{2r+1} \ne 0$; since $1 \in S$ (first-bit anchor), $f_{j + M/2} = -f_j$ and $\Delta_{j + M/2} = -\Delta_j$. Evaluating $\Delta_{hj} = \varepsilon(h)\Delta_j$ at $j = 1$ gives $-\Delta_1 = \Delta_{1+M/2} = \varepsilon(h)\Delta_1$, forcing $\varepsilon(h) = -1$. Evaluating at every even $j$ (where $hj \equiv j \pmod M$) then forces $\Delta_j = -\Delta_j$, hence $\Delta_{2r} = 0$ and $f_{2r} = f_{2r-1}$ for all $r$. Together with $f_{2r+1} = -f_{2r}$ this yields $f_{2r+2} = f_{2r+1} = -f_{2r}$, so $f_{j+4} = f_j$ has period $4$; since $L \ge 3$, $4 \mid M/2$, giving $f_{j+M/2} = f_j$ and contradicting $f_{j+M/2} = -f_j \ne 0$. Thus $G = \{\pm 1 \bmod 2^L\}$ for every $L \ge 3$ and every anchored $S$ (also checked directly at $L = 3$ in the finite certificate). $\square$

**Named Classical Consequences (`Paper proof` + `Finite certificate`):**
- **Overlapping binary 2-bit word & transition conservation ($m = 3$):** For $\varphi$ ($\{-3\varphi\} = \{\varphi^{-4}\}$) and every binary 2-bit word $W \in \{00, 01, 10, 11\}$, $C_W^{\mathrm{ov}}(N; \varphi) + C_W^{\mathrm{ov}}(N; \varphi + \frac{1}{3}) + C_W^{\mathrm{ov}}(N; \varphi + \frac{2}{3}) + C_W^{\mathrm{ov}}(N; \varphi^{-4}) = N$, and $T_2(N+1; \varphi) + T_2(N+1; \varphi + \frac{1}{3}) + T_2(N+1; \varphi + \frac{2}{3}) + T_2(N+1; \varphi^{-4}) = 2N$ (simultaneously over all alignments, strictly upgrading `GF-470`'s aligned base-4 identity). Likewise for $\ln 2$ ($3\ln 2 = \ln 8$): $T_2(N+1; \ln 2) + T_2(N+1; \ln 2 + \frac{1}{3}) + T_2(N+1; \ln 2 + \frac{2}{3}) + T_2(N+1; \ln 8) = 2N$.
- **Zero-reflection pure-translation linear counts ($m = b + 1$):** For $\pi$ in base 10, $\sum_{k=0}^{10} C_7(N; \pi + \frac{k}{11}) = N + C_7(N; 11\pi) \ge N$ (no negative multiple $-9\pi$ needed); for $\sqrt{2}, \varphi, \ln 2$ in base 3, $\sum_{k=0}^3 C_1(N; x + \frac{k}{4}) = N + C_1(N; 4x) \ge N$.

*Finite certificate:* `10,904` rational-grid boundary & interior checks across `17` triples $(b, L, m)$, `3,690` certified prefix checks on $\sqrt{2}, \varphi, \ln 2, \pi, e$, and `32` Walsh eigenfunction checks.

---

## 2. Theorem 2 — Sharp Pairwise Markov Transition Bounds and Universal All-$N$ Pair Discrepancy Bound

Write $D_N(y; b) = \sup_{0 \le a < c \le 1} \left| \frac{1}{N} \#\{0 \le n < N : \{b^n y\} \in [a, c)\} - (c - a) \right|$ for the base-$b$ discrepancy of $y$, $D^-(y; b) = \liminf_{N\to\infty} D_N(y; b)$, and $D^+(y; b) = \limsup_{N\to\infty} D_N(y; b)$. Let $E_b = \bigcup_{d=0}^{b-1} \left[\frac{d(b+1)}{b^2}, \frac{d(b+1)+1}{b^2}\right)$ be the set of non-transition phases ($d_1(u) = d_2(u)$).

**Theorem 2 (`Paper proof` + `Finite certificate`).** *For **every** real number $x \in \mathbb{R}$ and **every** $N \ge 1$:*

1. *(Sharp Base-2 Pairwise Transition Inequalities for $(x, x + 1/3)$)*
   $$2\, T_2(N+1;\, x) + T_2\!\left(N+1;\, x + \tfrac{1}{3}\right) \;\ge\; N - 1, \qquad T_2(N+1;\, x) + 2\, T_2\!\left(N+1;\, x + \tfrac{1}{3}\right) \;\ge\; N - 1,$$
   $$T_2(N+1;\, x) + T_2\!\left(N+1;\, x + \tfrac{1}{3}\right) \;\ge\; \frac{2N - 2}{3}.$$
   *Equivalently, in terms of equal adjacent binary pairs $E_2(N; y) = N - T_2(N+1; y)$, $E_2(N; x + 1/3) \le 2\, T_2(N+1; x) + 1$. Consequently, every **simultaneous accumulation point** (and every common limit) $(t_x, t_{x+1/3}) = \lim_{m\to\infty}(T_2(N_m+1; x)/N_m,\, T_2(N_m+1; x+1/3)/N_m)$ along a single subsequence satisfies the two supporting lower inequalities $2t_x + t_{x+1/3} \ge 1$ and $t_x + 2t_{x+1/3} \ge 1$, whose lower boundary segments meet at $(1/3, 1/3)$ and are attained at $x = 0$ ($(0, 1)$), $x = 2/3$ ($(1, 0)$), and along the period-6 orbit $x \in \{1/9, 4/9\}$ ($1/9 = 0.\overline{000111}_2$, $4/9 = 0.\overline{011100}_2$, $7/9 = 0.\overline{110001}_2$, each giving $(1/3, 1/3)$). Note that these inequalities do **not** bound separate coordinatewise liminfs $(\liminf T_2(x)/N, \liminf T_2(x+1/3)/N)$ (which can be $(0, 0)$ by (5) below), nor do the three witnesses by themselves constitute a full characterization of the attainable region.*
2. *(Zero-Loss Pointwise Pairwise Transition Bound for All Bases $b \ge 3$)* *For every integer base $b \ge 3$, the closed non-transition set $\overline{E_b}$ is strictly disjoint from $\overline{E_b + \frac{1}{b+1}}$ and $\overline{E_b + \frac{b}{b+1}}$ (with positive gap $\ge \frac{\min(b,\, b^2 - 2b - 2)}{b^2(b+1)} > 0$; at $b = 3$ the gap is $1/36$, at $b = 4$ it is $4/80$). Hence at **every** position $n \ge 1$ and for **every** real $x \in \mathbb{R}$:*
   $$\mathbf{1}_{d_n(x) \ne d_{n+1}(x)} + \mathbf{1}_{d_n(x + \frac{1}{b+1}) \ne d_{n+1}(x + \frac{1}{b+1})} \;\ge\; 1 \quad \Longrightarrow \quad T_b(N+1;\, x) + T_b\!\left(N+1;\, x + \frac{1}{b+1}\right) \;\ge\; N.$$
3. *(Exact Circular-Displacement Discrepancy Bound)* *For every integer base $b \ge 2$ and every $u \in [0, 1) \setminus E_b$, the circular displacement obeys $d_{\mathbb{T}}(u, \{bu\}) = \|(b-1)u\| \ge \frac{1}{b^2}$. Consequently, for every real $y \in \mathbb{R}$, writing $t = T_b(N+1; y)/N$:*
   $$D_N(y;\, b) \;\le\; \max\!\left(1 - \frac{1}{b^2},\; 1 - \frac{t}{2} + \frac{1}{2N}\right) \;\; (b \ge 3,\; N \ge 1), \qquad D_N(y;\, 2) \;\le\; \max\!\left(\frac{3}{4},\; 1 - t,\; \frac{11}{12} - \frac{t}{2} + \frac{1}{2N}\right) \;\; (b = 2,\; N \ge 2).$$
   *(For $b = 2$ and $N = 1$, $D_1(y; 2) = 1$, e.g. at $y = 1/4$ where $t = 1$ and $11/12 - t/2 + 1/2 = 11/12 < 1$; the binary pair bound in (4) still holds at $N = 1$ since $3/4 + 2/3 > 1$.)*
4. *(Universal All-$N$ Pair Discrepancy Bound Across All Bases $b \ge 2$)* *For **every** integer base $b \ge 2$ and **every** real number $x \in \mathbb{R}$:*
   $$\min\!\left(D_N(x;\, 2),\; D_N\!\left(x + \tfrac{1}{3};\, 2\right)\right) \;\le\; \frac{3}{4} + \frac{2}{3N} \;\; (\forall N \ge 1),$$
   $$\min\!\left(D_N(x;\, b),\; D_N\!\left(x + \frac{1}{b+1};\, b\right)\right) \;\le\; 1 - \frac{1}{b^2} \;\; (\forall b \ge 3,\; \forall N \ge 4),$$
   *and hence unconditionally across every base $b \ge 2$ and every real $x$ (zero external inputs):*
   $$\min\!\left(D^-(x;\, b),\; D^-\!\left(x + \frac{1}{b+1};\, b\right)\right) \;\le\; 1 - \frac{1}{b^2}.$$
   *In particular, $K_b \cap (K_b - \frac{1}{b+1}) = \varnothing$ quantitatively, and for any $x$ whose binary transition density $\lim_N T_2(N; x)/N$ exists (even if equal to $0$), at least one of $x$ and $x + 1/3$ has $D^+(y; 2) \le 3/4$.*
5. *(Sharp Negative Countermodel for $D^+$)* *The upper discrepancy $D^+$ cannot replace $D^-$ in (4) without a transition-stability hypothesis: an explicit irrational $x$ built from alternating blocks $0^{L_k}$ and $(10)^{L_k/2}$ (with $L_k$ even and $L_{k+1}/L_k \to \infty$) achieves $D^+(x; 2) = 1$ and $D^+(x + 1/3; 2) = 1$ simultaneously, while obeying (1) and (4) at every $N$.*

*Proof.* (1) Partition $[0, 1)$ into the $12$ half-open bins $I_j = [j/12, (j+1)/12)$ ($0 \le j \le 11$). Because $2 I_j \bmod 1 = I_{2j \bmod 12} \cup I_{(2j+1) \bmod 12}$ and the shift $2^{n-1}/3 \bmod 1$ alternates between $4/12$ ($p = (n-1) \bmod 2 = 0$) and $8/12$ ($p = 1$), the bin-parity state $(j_n, p_n)$ evolves along the $48$ directed edges of a $24$-state Markov automaton, with $w_x(j) = \mathbf{1}_{3 \le j < 9}$ and $w_y(j, p) = \mathbf{1}_{3 \le (j + 4(p+1)) \bmod 12 < 9}$. Define the explicit 1-bit coboundary potential $\phi(j, p) \in \{0, 1\}$ by
$$\phi(j, 0) = \mathbf{1}_{j \in \{0, 1, 8, 9, 10, 11\}}, \qquad \phi(j, 1) = \mathbf{1}_{j \in \{0, 1, 2, 3, 10, 11\}}.$$
Direct inspection of all $48$ directed edges $(j, p) \to (j', 1-p)$ verifies
$$2 w_x(j) + w_y(j, p) - 1 \;\ge\; \phi(j', 1 - p) - \phi(j, p)$$
(indeed, $w_x = w_y = 0$ occurs only at $(j, p) \in \{(9, 0), (10, 0), (1, 1), (2, 1)\}$, where $\phi = 1$ at $(9,0),(10,0),(1,1),(2,1)$ and every outgoing edge lands in $\phi = 0$, giving $-1 \ge 0 - 1$; at all edges with $\phi(j,p) = 0$ and $\phi(j',1-p) = 1$, $j \in \{5, 6, 7\}$ at $p = 0$ or $j \in \{4, 5, 6\}$ at $p = 1$ gives $w_x = 1$ so $2w_x + w_y - 1 \ge 1 = 1 - 0$; at all other edges $2w_x + w_y - 1 \ge 0$). Summing over $n = 1, \dots, N$ telescopes to $2 T_2(N+1; x) + T_2(N+1; x+1/3) - N \ge \phi(j_{N+1}, p_{N+1}) - \phi(j_1, p_1) \ge -1$. Applying the same inequality to $y = x + 1/3$ (using $y + 2/3 \equiv x \pmod 1$, which merely swaps $p = 0$ and $p = 1$) gives $T_2(N+1; x) + 2 T_2(N+1; x+1/3) \ge N - 1$. Adding both and dividing by $3$ gives $T_2(N+1; x) + T_2(N+1; x+1/3) \ge \frac{2N-2}{3}$.

(2) Scale $[0, 1)$ by $b^2(b+1)$. The $d$-th component of $E_b$ ($0 \le d \le b-1$) is $[d(b+1)^2, d(b+1)^2 + b + 1)$, and shifting by $+\frac{1}{b+1}$ adds $b^2 \bmod b^2(b+1)$. For $0 \le d \le b-2$, the shifted interval $[d(b+1)^2 + b^2, d(b+1)^2 + b^2 + b + 1)$ clears the $d$-th component on the left by $b^2 - b - 1 > 0$ and the $(d+1)$-st component on the right by $(b+1)^2 - (b^2 + b + 1) = b > 0$. For $d = b-1$, $(b-1)(b+1)^2 + b^2 \equiv b^2 - b - 1 \pmod{b^2(b+1)}$, so the shifted interval $[b^2 - b - 1, b^2)$ clears the $0$-th component $[0, b+1)$ by $(b^2 - b - 1) - (b + 1) = b^2 - 2b - 2 \ge 1$ for every $b \ge 3$ and clears the $1$-st component $[(b+1)^2, (b+1)^2 + b + 1)$ by $2b + 1 > 0$. Since $(E_b - \frac{1}{b+1}) \cap E_b = \varnothing \iff (E_b + \frac{1}{b+1}) \cap E_b = \varnothing$, both shifts $\frac{1}{b+1}$ and $\frac{b}{b+1}$ avoid $E_b$ completely. Since $b^{n-1}/(b+1) \bmod 1 \in \{\frac{1}{b+1}, \frac{b}{b+1}\}$, at least one of $x$ and $x + \frac{1}{b+1}$ lies outside $E_b$ at every position $n \ge 1$.

(3) On $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $d_{\mathbb{T}}(u, \{bu\}) = \|bu - u\| = \|(b-1)u\|$. If $\|(b-1)u\| < 1/b^2$, there exists $d \in \{0, \dots, b-1\}$ with $|u - \frac{d}{b-1}| < \frac{1}{b^2(b-1)}$: for $d = 0$ this gives $u \in [0, 1/b^2) \subset E_b$; for $d = b-1$ this gives $u \in (1 - 1/b^2, 1) \subset E_b$; for $1 \le d \le b-2$, checking $(db^2 - 1) - d(b+1)(b-1) = d - 1 \ge 0$ and $(d(b+1)+1)(b-1) - (db^2 + 1) = b - d - 2 \ge 0$ places $u \in (\frac{d(b+1)}{b^2}, \frac{d(b+1)+1}{b^2}) \subset E_b$. Contrapositively, every $u \notin E_b$ satisfies $d_{\mathbb{T}}(u, \{bu\}) \ge 1/b^2$.

Now let $A \subset \mathbb{T}$ be any single half-open circular arc (so both $I = [a, c)$ and $\mathbb{T} \setminus I = [c, 1) \cup [0, a)$ qualify). If $|A| \ge 1/b^2$, then $\mu_N(A) - |A| \le 1 - 1/b^2$. If $|A| < 1/b^2$, then for every $0 \le n < N - 1$ with $u_n \in A \setminus E_b$, $d_{\mathbb{T}}(u_n, u_{n+1}) \ge 1/b^2 > |A|$ forces $u_{n+1} \notin A$. Putting $r = \mu_N(A \setminus E_b)$ and $s = \mu_N(A \cap E_b)$, injectivity of $n \mapsto n+1$ gives $r \le (1 - \mu_N(A)) + 1/N = 1 - r - s + 1/N$, while $s \le \mu_N(E_b) = 1 - t$. Adding $2r + s \le 1 + 1/N$ and $s \le 1 - t$ yields $\mu_N(A) = r + s \le 1 - t/2 + 1/(2N)$. This proves the general $b \ge 3$ bound on $D_N(y; b)$.

For $b = 2$, refine $\mu_N([a, c)) - (c - a)$ using $C_{01}(N) + C_{10}(N) = T_2(N+1; y)$ and $|C_{01}(N) - C_{10}(N)| \le 1$, so $C_{01}, C_{10} \ge (T_2 - 1)/2$:
- $c \le 1/4$ or $a \ge 3/4$: disjoint from $[1/4, 3/4)$, so $\mu_N \le 1 - t$.
- $1/4 \le a < c \le 1/2$ or $1/2 \le a < c \le 3/4$: contained in $[1/4, 1/2)$ or $[1/2, 3/4)$, each disjoint from its $\times 2$-image, so $\mu_N \le \frac{1}{2} + \frac{1}{2N} \le \frac{3}{4}$ for all $N \ge 2$.
- $a < 1/4 < c \le 1/2$: if $c - a < 1/12$, then $[a, c) \subset (1/6, 1/3)$, which is strictly disjoint from $2(1/6, 1/3) = (1/3, 2/3)$, so $\mu_N \le \frac{1}{2} + \frac{1}{2N} \le \frac{3}{4}$ ($N \ge 2$); if $c - a \ge 1/12$, $[a, c)$ is disjoint from $[1/2, 3/4)$, so $\mu_N - (c - a) \le (1 - C_{10}/N) - 1/12 \le \frac{11}{12} - \frac{t}{2} + \frac{1}{2N}$.
- $1/2 \le a < 3/4 < c$: symmetric via $(2/3, 5/6)$ (strictly disjoint from its $\times 2$-image $(1/3, 2/3)$) and $[1/4, 1/2)$, giving the identical bound $\le \max(\frac{3}{4}, \frac{11}{12} - \frac{t}{2} + \frac{1}{2N})$ for $N \ge 2$.
- $a < 1/2 < c$: if $c - a \ge 1/4$, $\mu_N - (c - a) \le 3/4$; if $c - a < 1/4$, then $[a, c) \subset (1/4, 3/4) = E_2^c$, where $d_{\mathbb{T}}(u, \{2u\}) \ge 1/4 > c - a$, so no two consecutive orbit points lie in $[a, c)$, giving $\mu_N \le \frac{1}{2} + \frac{1}{2N} \le \frac{3}{4}$ ($N \ge 2$).
- Lower side $(c - a) - \mu_N([a, c))$: if $a \ge 1/4$ or $c \le 3/4$, $c - a \le 3/4$; if $a < 1/4$ and $c > 3/4$, then $[1/4, 3/4) \subset [a, c)$, so $(c - a) - \mu_N \le 1 - t$.

This proves the refined $b = 2$ single-stream bound for all $N \ge 2$.

(4) At $b = 2$ and $N \ge 2$, (1) gives $\max(t_x, t_y) \ge \frac{1}{3} - \frac{1}{3N}$; plugging into (3) yields $1 - t \le \frac{2}{3} + \frac{1}{3N}$ and $\frac{11}{12} - \frac{t}{2} + \frac{1}{2N} \le \frac{3}{4} + \frac{2}{3N}$. At $N = 1$, $D_1 \le 1 < \frac{3}{4} + \frac{2}{3}$, so the binary pair bound holds for all $N \ge 1$. At $b \ge 3$, (2) gives $\max(t_x, t_y) \ge \frac{1}{2}$; plugging into (3) yields $1 - \frac{t}{2} + \frac{1}{2N} \le \frac{3}{4} + \frac{1}{2N} \le \frac{7}{8} < \frac{8}{9} \le 1 - \frac{1}{b^2}$ for every $N \ge 4$. Taking $\liminf_{N\to\infty}$ yields $\min(D^-(x; b), D^-(x + \frac{1}{b+1}; b)) \le 1 - 1/b^2$ for all $b \ge 2$.

(5) Choosing even block lengths $L_1 \ll L_2 \ll \dots$ with $L_{k+1}/L_k \to \infty$, let $x$ alternate $0^{L_{2m-1}}$ and $(10)^{L_{2m}/2}$ (perturbing one isolated bit per block if irrationality is desired). Because $1/3 = 0.\overline{01}_2$ aligns identically at even offsets, adding $1/3$ maps $0^{L_{2m-1}}$ to $(01)^{L_{2m-1}/2}$ and maps $(10)^{L_{2m}/2}$ to $1^{L_{2m}}$ (zero transitions in the interior). Thus $T_2(N; x)/N \to 0$ at the ends of odd blocks (giving $D^+(x; 2) = 1$ by `CC-04`) and $T_2(N; x+1/3)/N \to 0$ at the ends of even blocks (giving $D^+(x+1/3; 2) = 1$). $\square$

**Comparative Exact Markov Minima (`Finite certificate`):** Beyond $r/q = 1/(b+1)$, Karp's exact algorithm on the $b^2 q \cdot \mathrm{ord}_q(b)$-state Markov automaton certifies exact transition-sum minima $c_b(r/q)$ for:

| Base $b$ | Shift $r/q$ | Automaton States | Period $\mathrm{ord}_q(b)$ | Exact Min Mean $T_b(x) + T_b(x+r/q)$ |
| --- | --- | --- | --- | --- |
| **2** | `1/3` | 24 | 2 | **`2/3`** (sharp at $x = 1/9$) |
| **2** | `1/5` | 80 | 4 | **`1/2`** |
| **2** | `1/7` | 84 | 3 | **`2/3`** |
| **2** | `3/7` | 84 | 3 | **`2/3`** |
| **3** | `1/4` | 72 | 2 | **`1`** (zero-loss pointwise) |
| **3** | `1/5` | 180 | 4 | **`1/2`** |

*Finite certificate:* `8,339` checks covering all 48 directed edges of the 1-bit coboundary (both orientations), all 6 Markov automata above, sharp transition-rate witnesses $1/9, 0, 2/3$ (which certify sharp transition rates rather than optimality of the universal discrepancy constant $1 - 1/b^2$), zero-loss disjointness for $3 \le b \le 20$, circular-displacement grids across $b \in \{2,3,4,5,10\}$, exact rational-orbit discrepancy checks at $N \in \{4, 8, 12, 24\}$, classical-prefix transition checks at $N = 40$ on $\sqrt{2}, \varphi, \ln 2, \pi, e$, and the alternating-block countermodel prefix (`N=336: Tx/N = 65/336, Ty/N = 271/336`; `N=1359: Tx/N = 1088/1359, Ty/N = 271/1359`).

---

## 3. Theorem 3 — Universal Rational-Affine Linear-Functional Monicity Barrier (Sharp Extension of `BA-231`)

A natural attempt to bypass `BA-231` and prove $T_2(N; \sqrt{2}) = \Omega(\sqrt{N})$ (using Theorem 2's $E_2(N; x+1/3) \le 2 T_2(N+1; x) + 1$ or a quotient $z = \alpha / q$) is to pass from a monic algebraic integer $\alpha$ to a non-monic rational-affine image $z = (r\alpha + s)/q$ ($\gcd(q, b) = 1$) whose minimal polynomial has non-monic leading coefficient divisible by $q$, and apply Kaneko's / `GF-467` Case 2 unit-congruence method to a linear digit functional $w_i(z)$ whose support is charged to transitions of $\alpha$. Theorem 3 proves that **every such linear-functional transfer collapses back to an algebraic integer**.

**Theorem 3 (`Paper proof` + `Finite certificate`).** *Let $\alpha$ be any real algebraic integer of degree $D \ge 2$, let $b \ge 2$ be any integer base, and let $z = \frac{r\alpha + s}{q}$ ($r, s \in \mathbb{Z}$, $q \ge 1$, $\gcd(q, b) = 1$) be any rational-affine image of $\alpha$. Let*
$$w_i(z) \;=\; \sum_{j=0}^{L} c_j\, d_{i+j}(z) + c_* \qquad (c_0, \dots, c_L, c_* \in \mathbb{Z})$$
*be any integer-coefficient linear digit functional of $z$, and put $P(t) = \sum_{j=0}^{L} c_j t^j \in \mathbb{Z}[t]$ and $y(z) = \sum_{i \ge 1} w_i(z) b^{-i}$.*

1. *(Pure-Translate Collapse, $r = q$, $z = \alpha + s/q$ with $\gcd(s, q) = 1$)* *If $w_i$ vanishes identically on the purely periodic base-$b$ expansion of $\{s/q\}$ (the condition ensuring that long `0`-runs of $\alpha$ produce zero values of $w_i(\alpha + s/q)$), then $P(b)\frac{s}{q} + \frac{c_*}{b-1} \in \mathbb{Z}$, and hence*
   $$y(z) \;=\; P(b)\,\alpha + \left(P(b)\frac{s}{q} + \frac{c_*}{b-1}\right) - J_z \;\in\; \mathbb{Z}[\alpha]$$
   *is an **algebraic integer** (monic minimal polynomial over $\mathbb{Z}$).*
2. *(General Quotient Collapse, arbitrary $r \in \mathbb{Z}$)* *If $w_i$ vanishes identically on the periodic base-$b$ expansion of $k/q$ for every residue class $k \in \{0, 1, \dots, q-1\}$ (sufficient whenever long `0`-runs of $\alpha$ are required to produce zero values of $w_i((r\alpha + s)/q)$ uniformly across all residues modulo $q$), then $c_* = 0$, $q \mid P(b)$, and hence*
   $$y(z) \;=\; \frac{P(b)}{q}(r\alpha + s) - J_z \;\in\; \mathbb{Z}[\alpha]$$
   *is again an **algebraic integer**.*
3. *(Consequence for `BA-231` and Scope)* *In both cases, by Gauss's lemma, **no** nonzero integer polynomial multiple of the minimal polynomial of $y(z)$ can satisfy Kaneko's / `GF-467` Case 2 unit-congruence hypothesis ($p \mid A_h$ for all $h \ge 1$ and $p \nmid A_0$). Explicit concrete instances include $(z = \alpha + 1/3, w_i = a_i + a_{i+1} - 1)$ where $P(2) = 3$ cancels $q = 3$, $(z = \alpha + 1/5, w_i = a_i + a_{i+2} - 1)$ where $P(2) = 5$ cancels $q = 5$, and $(z = \alpha/3, w_i = a_{i+2} - a_i)$ where $P(2) = 3$ cancels $q = 3$. Note the scope of hypothesis (2): vanishing on all $k/q$ is not necessary for every individual affine image (for example, $b = 2$, $z = (6\alpha + 1)/3 = 2\alpha + 1/3$ has zero-run phases $1/3, 2/3$ where $d_i + d_{i+1} - 1$ vanishes while taking value $-1$ at $0$, yet it still falls under (1) with $2\alpha$ in place of $\alpha$, yielding $y \in \mathbb{Z}[\alpha]$).*

*Proof.* For any real $v$, absolute convergence gives
$$y(v) = \sum_{i \ge 1} \left(\sum_{j=0}^{L} c_j d_{i+j}(v) + c_*\right) b^{-i} = P(b)\{v\} + \frac{c_*}{b - 1} - \sum_{j=1}^{L} c_j \sum_{m=1}^{j} d_m(v) b^{j-m} = P(b)\,v + \frac{c_*}{b - 1} - J_v$$
with $J_v \in \mathbb{Z}$.
(1) Evaluating at $v = \{s/q\}$, where $w_i(v) = 0$ for all $i \ge 1$, yields $0 = y(\{s/q\}) = P(b)\{s/q\} + \frac{c_*}{b-1} - J_{\{s/q\}}$, so $P(b)\{s/q\} + \frac{c_*}{b-1} = J_{\{s/q\}} \in \mathbb{Z}$; adding $P(b)\lfloor s/q \rfloor \in \mathbb{Z}$ gives $P(b)\frac{s}{q} + \frac{c_*}{b-1} \in \mathbb{Z}$ for arbitrary $s \in \mathbb{Z}$. Substituting $z = \alpha + s/q$ gives $y(z) \in \mathbb{Z}[\alpha]$.
(2) Evaluating at $v = 0$ ($d_i(0) = 0$ for all $i$) gives $c_* = 0$. If $q = 1$ then $1 \mid P(b)$ directly; if $q > 1$, evaluating at $v = 1/q \in (0, 1)$ gives $0 = y(1/q) = P(b)/q - J_{1/q}$, so $q \mid P(b)$ and $y(z) = (P(b)/q)(r\alpha + s) - J_z \in \mathbb{Z}[\alpha]$.
(3) Every element of $\mathbb{Z}[\alpha]$ is an algebraic integer whose minimal polynomial $f_y \in \mathbb{Z}[X]$ is monic; if $P = Q \cdot f_y \in \mathbb{Z}[X]$ has $p \mid A_h$ for all $h \ge 1$, then reducing modulo $p$ gives $\overline{Q}(X)\overline{f_y}(X) = \overline{A_0} \in \mathbb{F}_p$, which forces $\overline{Q} = 0$ (since $\deg \overline{f_y} = \deg f_y \ge 1$) and hence $p \mid A_0$, contradicting $\gcd(p, A_0) = 1$. $\square$

**Exact Bypass Condition:** Proving $T_2(N; \sqrt{2}) = \Omega(\sqrt{N})$ requires either (i) average (rather than pointwise) nonvanishing of signed carries on $\sqrt{2}$ itself, or (ii) a genuinely **nonlinear** or non-Kaneko mechanism beyond rational-affine linear digit encodings. Conversely, if one drops the requirement that $w_i$ vanish on $k/q$ (charging $w_i(z) \ne 0$ to a **coupled tuple** containing $\alpha$ via `GF-470` F2.2 instead of $\alpha$ alone), the obstruction disappears completely — yielding Theorem 4 below.

*Finite certificate:* `214` exact polynomial and periodic-orbit checks across all `7` benchmarks `BC-01`–`BC-07` and `10` linear-functional families across bases $2, 3, 4, 10$.

---

## 4. Theorem 4 — Universal Power-Law $\Omega(N^{1/D})$ Upgrade of `GF-470` Across All Seven Algebraic Benchmarks `BC-01`–`BC-07`

While Theorem 3 blocks transferring $T_b^{(\ell)}(N; \alpha/q) = \Omega(N^{1/D})$ to $\alpha$ alone, coupling `GF-467` Case 2 directly with `GF-470` F2.2's carry automata (choosing $q \in M$ so $qz = \alpha$) upgrades **all seven algebraic benchmark constants** `BC-01`–`BC-07` from Bugeaud–Evertse's polylogarithmic $(\log N)^{3/2}/\sqrt{\log\log N}$ to **explicit power-law lower bounds $\Omega(N^{1/D})$** across bases $2, 3, 4, 10$ — including ternary `1` (`OB-02` / `EOP-13`), base-4 outer digits `0, 3`, and decimal digit `7`!

**Theorem 4 (`Paper proof` + `Finite certificate` + `External input` Ridout 1957 via `GF-466`/`GF-467`).** *Let $\alpha$ be any real algebraic integer of degree $D \ge 2$ with monic minimal polynomial $f(X) = \sum_{r=0}^D a_r X^r \in \mathbb{Z}[X]$ ($a_D = 1$, $a_0 \ne 0$). Write $B_2 = \frac{110369}{100000}$ (`GF-466`), $B_3 = \frac{1107}{1000}$ (`GF-467`), and $B_D = \frac{223}{200}$ for $D \ge 4$ (`GF-467`).*

1. *(Universal Non-Monic Quotient Interval Law)* *Fix an integer base $b \ge 2$, lag $\ell \ge 1$, and integer $q > 1$ with $\gcd(q, b(b^\ell - 1) a_0) = 1$. Put $z = \alpha / q$, and let $m = m(b, q, D)$ be the minimum periodic cycle average of $\min(r, L - r)$ under $r \mapsto br \bmod L$ on residues coprime to $q$ modulo $L = q^D D!$. Then the lag-$\ell$ mismatch count $T_b^{(\ell)}(N; z) = \#\{1 \le i \le N : d_{i+\ell}(z) \ne d_i(z)\}$ satisfies*
   $$\liminf_{N \to \infty} \frac{T_b^{(\ell)}(N;\, \alpha/q)}{N^{1/D}} \;>\; (\kappa B_D)^{1/D}, \qquad \limsup_{N \to \infty} \frac{T_b^{(\ell)}(N;\, \alpha/q)}{N^{1/D}} \;\ge\; \frac{\kappa^{1/D}}{\Gamma(1 + 1/D)}, \qquad \kappa = \frac{(b - 1)\, m}{q^D (b - 1)^D}.$$
   *Similarly, for $b = 2$ and $\gcd(q, 6 a_0) = 1$, the binary equal-pair sum $E_2(N; \alpha/q) = C_{00}^{\mathrm{ov}}(N; \alpha/q) + C_{11}^{\mathrm{ov}}(N; \alpha/q)$ satisfies the same bounds with $M = 1$, $\kappa = m / q^D$.*
2. *(Power-Law $\Omega(N^{1/D})$ Simultaneous Digit Counts for All Seven Algebraic Benchmarks `BC-01`–`BC-07`)* *Substituting $z = \alpha / q$ into `GF-470` F2.2's certified carry automata yields:*
   - **(Ternary digit `1`, 2-element pair $(\alpha/5, \alpha)$):** Since $T_3^{(2)}(N-2; z) \le 3(C_1(N; z) + C_1(N; 5z))$, every $\alpha \in \{\sqrt{2}, \sqrt{3}, \varphi, \sqrt[3]{2}, \rho, \sqrt{2}+\sqrt{3}\}$ (`BC-01, 02, 04, 05, 06, 07`; complementing `GF-467`'s $(1/\sqrt{5}, \sqrt{5})$ for `BC-03`) obeys
     $$\liminf_{N \to \infty} \frac{C_1(N;\, \alpha/5) + C_1(N;\, \alpha)}{N^{1/D}} \;>\; \frac{1}{3} (\kappa_{3,5,D} B_D)^{1/D}.$$
     *(For `BC-01, 02, 04`, $\kappa_{3,5,2} = \frac{31}{125} = 0.248 > \frac{1}{5}$, giving `> 0.17439` — strictly exceeding `GF-467`'s `0.15660` for $(1/\sqrt{5}, \sqrt{5})$!)*
   - **(Base-4 outer digits `0` and `3`, pure-positive triple $(\alpha/7, 5\alpha/7, \alpha)$):** Since $T_4(N; z) \le 5(C_d(N; z) + C_d(N; 5z) + C_d(N; 7z)) + 3$ ($d \in \{0, 3\}$), **all seven** benchmarks `BC-01`–`BC-07` obey $\liminf K_d(N)/N^{1/D} > \frac{1}{5}(\kappa_{4,7,D} B_D)^{1/D}$ (and similarly on $(\alpha/5, \alpha, 7\alpha/5)$ for $\alpha \ne \sqrt{5}$).
   - **(Base-10 decimal digits `7` and `2`, pure-positive 14-tuple containing $\alpha$):** With $M_{14} = \{1,2,3,4,5,6,7,9,11,12,18,24,33,35\}$ ($T_{10}(N; z) \le 6 \sum_{m \in M_{14}} C_d(N; mz) + 4$), **all seven** benchmarks `BC-01`–`BC-07` satisfy $\liminf \big(\sum_{m \in M_{14}} C_d(N; m\alpha/7)\big) / N^{1/D} > \frac{1}{6}(\kappa_{10,7,D} B_D)^{1/D}$ for $d \in \{2, 7\}$.
   - **(Single-constant base-2 transitions and equal pairs):** $T_2(N; \alpha/3)$ (`BC-01, 03, 04, 05, 06, 07`), $T_2(N; \alpha/5)$ (`BC-01, 02, 04, 05, 06, 07`), $E_2(N; \alpha/5)$ (`BC-01, 02, 04, 05, 06, 07`), and $E_2(N; \alpha/7)$ (**all seven** `BC-01`–`BC-07`) all satisfy explicit $\Omega(N^{1/D})$ bounds.

*Proof.* (1) For lag-$\ell$ differences $w_i = d_{i+\ell}(z) - d_i(z) \in \{-(b-1), \dots, b-1\}$ ($M = b - 1$), we have $y = \sum_{i \ge 1} w_i b^{-i} = (b^\ell - 1)\{z\} - J_0 = (b^\ell - 1)z - J$ with $J \in \mathbb{Z}$, so $\alpha = \frac{q(y + J)}{b^\ell - 1}$. Clearing denominators in $f(\alpha) = 0$ produces the integer polynomial
$$P(Y) \;=\; \sum_{r=0}^{D} a_r (b^\ell - 1)^{D - r} q^r (Y + J)^r \;=\; \sum_{h=0}^{D} A_h Y^h \;\in\; \mathbb{Z}[Y].$$
Then $P(y) = 0$, $A_D = q^D > 0$, every $A_h$ ($1 \le h \le D$) is a sum of terms with $r \ge h \ge 1$ and hence divisible by $q$, and $A_0 = P(0) \equiv a_0 (b^\ell - 1)^D \pmod q$, so $\gcd(q, A_0) = 1$ (which also makes $P$ primitive since $\gcd(A_0, A_D) = \gcd(A_0, q^D) = 1$). Since $\gcd(q, b) = 1$, every hypothesis of `GF-467` Case 2 (`w1-a2-quadratics-words-deg-astra.md` §1 & `w2-exchange-quadratics-degree-d-astra.md` §3) holds with $A = q^D$ and $M = b - 1$. The binary equal-pair case $w_i = d_i(z) + d_{i+1}(z) - 1 \in \{-1, 0, 1\}$ ($M = 1$) gives $y = 3z - J$ and replaces $b^\ell - 1$ by $3$, yielding $A_0 \equiv 3^D a_0 \pmod q$ with $\gcd(q, 6 a_0) = 1$.

(2) Immediate substitution of (1) into the certified carry-automaton inequalities of `GF-470` F2.2 (and `w2-exchange-quadratics-degree-d-astra.md` §4 for $M = \{1, 5\}$, re-certified exhaustively across all 6 three-edge avoiding walks of the 5-state carry graph). Because $T_3^{(2)}(N-2; z) = S(N-2)$ and $T_b(N; z) = S(N-1)$, $(N - O(1))^{1/D}/N^{1/D} \to 1$ preserves the exact asymptotic constants. $\square$

### Certified Exact Constants Table for Theorem 4 (`Finite certificate`, 21 Exact Cycle Minima)

All lower bounds below are certified by **exact integer/Fraction powering** `(div_c * floor)^D < kappa * B_D < (div_c * (floor + 10^-5))^D` (tight to $10^{-5}$, zero floats):

| Family & Target Benchmarks (`BC-*`) | Degree $D$ | Modulus $L = q^D D!$ | Exact Min Cycle Mean $m$ (len) | Exact $\kappa$ | Certified $\liminf / N^{1/D} >$ |
| --- | --- | --- | --- | --- | --- |
| **Base 2, $T_2(N; \alpha/3)$** (`BC-01,03,04`) | 2 | 18 | `14/3` (6) | `14/27` | **`0.75649`** |
| **Base 2, $T_2(N; \alpha/3)$** (`BC-05,06`) | 3 | 162 | `1094/27` (54) | `1094/729` | **`1.18434`** |
| **Base 2, $T_2(N; \alpha/3)$** (`BC-07`) | 4 | 1,944 | `39368/81` (162) | `39368/6561` | **`1.60828`** |
| **Base 2, $T_2 / E_2(\alpha/5)$** (`BC-01,02,04`) | 2 | 50 | `63/5` (20) | `63/125` | **`0.74582`** |
| **Base 2, $T_2 / E_2(\alpha/5)$** (`BC-05,06`) | 3 | 750 | `4687/25` (100) | `4687/3125` | **`1.18412`** |
| **Base 2, $T_2 / E_2(\alpha/5)$** (`BC-07`) | 4 | 15,000 | `468748/125` (500) | `468748/78125` | **`1.60825`** |
| **Base 2, $E_2(N; \alpha/7)$** (`BC-01..04`) | 2 | 98 | `172/7` (21) | `172/343` | **`0.74394`** |
| **Base 2, $E_2(N; \alpha/7)$** (`BC-05,06`) | 3 | 2,058 | `25210/49` (294) | `25210/16807` | **`1.18415`** |
| **Base 2, $E_2(N; \alpha/7)$** (`BC-07`) | 4 | 57,624 | `4941256/343` (2058) | `4941256/823543` | **`1.60826`** |
| **Base 3 `d=1`, $(\alpha/5, \alpha)$** (`BC-01,02,04`) | 2 | 50 | `62/5` (20) | `31/125` | **`0.17439`** |
| **Base 3 `d=1`, $(\alpha/5, \alpha)$** (`BC-05,06`) | 3 | 750 | `4686/25` (100) | `2343/6250` | **`0.24863`** |
| **Base 3 `d=1`, $(\alpha/5, \alpha)$** (`BC-07`) | 4 | 15,000 | `937479/250` (500) | `937479/1250000` | **`0.31875`** |
| **Base 4 `d=0,3`, $(\alpha/7, 5\alpha/7, \alpha)$** (`BC-01..04`) | 2 | 98 | `172/7` (21) | `172/1029` | **`0.08590`** |
| **Base 4 `d=0,3`, $(\alpha/7, 5\alpha/7, \alpha)$** (`BC-05,06`) | 3 | 2,058 | `75620/147` (147) | `75620/453789` | **`0.11385`** |
| **Base 4 `d=0,3`, $(\alpha/7, 5\alpha/7, \alpha)$** (`BC-07`) | 4 | 57,624 | `14823728/1029` (1029) | `14823728/66706983` | **`0.14110`** |
| **Base 10 `d=2,7`, 14-tuple $\{m\alpha/7\}$** (`BC-01..04`) | 2 | 98 | `172/7` (42) | `172/3087` | **`0.04133`** |
| **Base 10 `d=2,7`, 14-tuple $\{m\alpha/7\}$** (`BC-05,06`) | 3 | 2,058 | `25210/49` (294) | `25210/1361367` | **`0.04561`** |
| **Base 10 `d=2,7`, 14-tuple $\{m\alpha/7\}$** (`BC-07`) | 4 | 57,624 | `4941256/343` (2058) | `4941256/600362847` | **`0.05158`** |

*(The verifier also certifies the $q = 5$ base-4 triple $(\alpha/5, \alpha, 7\alpha/5)$ for `BC-01, 02, 04, 05, 06, 07`: `> 0.08543` at $D=2$, `> 0.11383` at $D=3$, `> 0.14110` at $D=4$.)*

---

## 5. Exact Replay Receipt & Reproduction

Run [`scripts/phase52_w2_wildcard_neon.py`](../../scripts/phase52_w2_wildcard_neon.py) from the repository root under both isolated standard and optimized modes:

```sh
python -I -B scripts/phase52_w2_wildcard_neon.py
python -I -B -O scripts/phase52_w2_wildcard_neon.py
```

- **Environment & Zero-Float Audits:** Windows local Python 3.13; embedded AST self-audit (`9,661` AST nodes, `zero_float=True`, `zero_div=True`, `zero_assert=True`) = **`PASS`**; `scripts/research_tools.py:audit_zero_float(..., checked_powers=True)` with explicit stdlib allowlist (`ast, fractions.Fraction, hashlib, math, pathlib.Path, sys`) = **`PASS`**.
- **Byte-Identical Execution:** Both `python -I -B` and `python -I -B -O` exited with code `0`, empty stderr, and byte-identical stdout (`2,916` bytes CRLF raw / `2,880` bytes LF-normalized):
  - **Script SHA-256** (`46,701` bytes, LF/raw identical): `b581dc3a13c31e72ada1b8c1b0528f2ae917da398e1037ea1b3c9b8f2e418838`
  - **Stdout SHA-256 (LF, `2,880` bytes):** `b0c685491b35207f5c0e6efb7fbb3a311d2029eef22ac89c29fb901bda92bb42`
  - **Stdout SHA-256 (CRLF raw, `2,916` bytes):** `ea247b7af70449ad5eb0f1fd38bd1f8ab69fd98423278317e38fa4242aba99ab`
- **Summary of Verified Counts (`23,516` total exact checks):**
  - **Theorem 1:** `10,904` rational-grid checks (boundaries + interiors across 17 `(b, L, m)` configs) + `3,690` classical prefix checks ($\sqrt{2}, \varphi, \ln 2, \pi, e$) + `32` Walsh–Kubert eigenfunction classification checks.
  - **Theorem 2:** `8,339` checks (all 48 edges of the 1-bit coboundary in both orientations, 6 exact Karp Markov automata, sharp witnesses $1/9, 0, 2/3$, zero-loss disjointness for $3 \le b \le 20$, circular-displacement grids across $b \in \{2,3,4,5,10\}$, rational and classical all-$N$ pair discrepancy bounds, and the alternating-block $D^+ = 1$ countermodel prefix).
  - **Theorem 3:** `214` exact polynomial-monicity and periodic-orbit vanishing checks across all 7 algebraic benchmarks `BC-01`–`BC-07`.
  - **Theorem 4:** `337` exact checks (`285` primitive-polynomial Case-2 checks across `BC-01`–`BC-07`, 3 carry automata including `b3_m5` 6-walk check, `b4_m157` 11-state $T_{\max}=3$, `b10_m14` 100-state $T_{\max}=4$, and `42` tight integer-powering checks across all `21` exact periodic-cycle constants).
