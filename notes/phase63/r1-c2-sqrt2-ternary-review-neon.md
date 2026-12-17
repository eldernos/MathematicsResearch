# Phase 63 Wave I Cross-Provider Skeptical Audit (`R1-C2-Sqrt2Ternary-Neon`)

> Cross-provider AI review is internal review, not independent human peer review.

## Audit Metadata and Verdict

- **Verdict:** **Accept** (0 Critical, 0 Major, 1 Minor, 4 Nit).
- **Review ID:** `R1-C2-Sqrt2Ternary-Neon`
- **Reviewer model / harness:** Gemini 4 Neon (XHigh) via Antigravity / T3 Code
- **Audit date:** 2026-12-12
- **Repository & branch:** `eldernos/MathematicsResearch`, branch `research/phase-63-classical-digit-distribution`
- **Base revision (`git rev-parse HEAD`):** `03e83e6d96c58511c3ecadd76b2fac546b3adad3` (matches note §7)
- **Audited targets (read-only; unmodified):**
  1. `notes/phase63/w1-c2-sqrt2-ternary-astra.md`
  2. `scripts/phase63_w1_c2_sqrt2_ternary_astra.py`

| Source Artifact | Bytes | CR bytes | LF bytes | Ends LF | SHA-256 of raw bytes |
|---|---:|---:|---:|---|---|
| `notes/phase63/w1-c2-sqrt2-ternary-astra.md` | 37,589 | 0 | 331 | Yes | `f13dadbaf76b47a967f078976f9072b60c6932cec83de9b645852bb17cae1bcc` |
| `scripts/phase63_w1_c2_sqrt2_ternary_astra.py` | 12,038 | 0 | 327 | Yes | `f376fb5d3561e74ac3817d19d3b7fc9ce9d9c22c59c2727c597d61f3e294d5c0` |

Both audited files use pure LF line endings (`0` CR bytes) and end with a trailing LF. The script byte count and SHA-256 match §7 of the note identically.

---

## 1. Independent Mathematical Rederivation & Perturbation Audit

All claims were rederived from raw inputs $x = \sqrt{2}$, $Q_i = 3^i$, $P_i = \lfloor Q_i \sqrt{2} \rfloor$, $u_i = Q_i x - P_i \in (0, 1)$, $F_i = 2 Q_i^2 - P_i^2$, $\lambda = 2\sqrt{2}$, and $d_i = P_i - 3 P_{i-1}$ ($i \ge 1$).

### 1.1 Section 1 — Initialized squares, transport, and partner check

- **Transport (2) & discriminant:** From $h = 3^{i-M}$ and $v = P_i - h P_M$, direct substitution verifies $u_M^2 + 2 P_M u_M = (Q_M x)^2 - P_M^2 = F_M$ (discriminant $4 P_M^2 + 4 F_M = 8 Q_M^2 = \Delta Q_M^2$ with $b = 0, c = 2, \Delta = 8$), $u_i = h u_M - v$, $F_i = 2(h Q_M)^2 - (h P_M + v)^2 = h^2 F_M - 2 h P_M v - v^2$, and $2 P_i = 2 h P_M + 2 v$. Under digit-1 avoidance after $M$, $v$ is even and $h$ is odd, so $P_i \bmod 2$ is constant for $i \ge M$.
- **Exact floor and middle-digit brackets (3):** For nonnegative integers $P_i$, irrationality of $Q_i \sqrt{2}$ gives $P_i = \lfloor Q_i x \rfloor \iff P_i^2 < 2 Q_i^2 < (P_i + 1)^2 \iff 0 < F_i < 2 P_i + 1$. On the genuine branch, $d_{i+1} = 1 \iff 3 P_i + 1 < 3 Q_i x < 3 P_i + 2 \iff (3 P_i + 1)^2 < 18 Q_i^2 < (3 P_i + 2)^2 \iff 6 P_i + 1 < 9 F_i < 12 P_i + 4$, with boundary equalities excluded by irrationality.
- **Prior-square decomposition $T_i - S_i = F_i / Q_i$:** Writing $P_i = \sum_{a=0}^i d_a 3^{i-a}$ ($d_0 = 1$), splitting $P_i^2 / Q_i = \sum_{a,b} d_a d_b 3^{i-a-b}$ into $a + b \le i$ and $a + b > i$ yields $S_i = \sum_{a=1}^i d_a 3^{-a} (P_i \bmod 3^a)$ for the $a + b > i$ part and the exact carry recurrence $T_0 = 1$, $T_i = 3 T_{i-1} - 2 d_i - \sum_{j=1}^{i-1} d_j d_{i-j}$ for $2 \cdot 3^i$ minus the $a + b \le i$ part.
- **Bin rounding (4):** $Z_i = F_i/Q_i = \lambda u_i - u_i^2/Q_i$, so $\lambda u_i - z_i = u_i^2/Q_i + (Z_i - z_i) \in (0, 2 \cdot 3^{-\ell})$ for $i \ge \ell$.
- **Local prime structure:** At any post-2 cut $i > M$ (so $i \ge 1$, $3 \mid Q_i$), $v \equiv P_i \equiv 2 \pmod 3$ and $F_i \equiv -4 \equiv 2 \pmod 3$, so $v_3(F_i) = 0$. Since $2 Q_i^2 \equiv 2 \pmod 4$, $F_i \equiv 2 - P_i^2 \pmod 4$ gives $v_2(F_i) = 0$ for odd $P_i$ and $v_2(F_i) = 1$ for even $P_i$; thus the $6\Delta = 48$-supported part is exactly $t_i \in \{1, 2\}$. For any odd prime $p \ne 3$ dividing $F_i$, $(P_i Q_i^{-1})^2 \equiv 2 \pmod p$, excluding $p = 5$ (and all $p \equiv \pm 3 \pmod 8$).
- **Near-doubling transport (5)–(6):** For $m < n \le 2m$, $B = 3^{n-m}$, $A = 3^{2m-n}$ ($AB = Q_m$, $A \mid Q_m^2$), $w = P_n - B P_m$, $r = P_m^2 \bmod A$, all three identities of (5) hold identically, and they also remain valid at the equal-cut degenerate second test $m + 1 = n$ ($B = 1, A = Q_n, w = 0$). In (6), the exact integer is $(F_m + r)/A = \lambda(w + u_n) + (r - u_m^2)/A$, and the rounding error $\lambda(a_n - u_n) + (u_m^2 - a_m^2)/A$ lies strictly inside $(-\lambda/81, 2/(81A)) \subset (-1/27, 1/27)$ since $\lambda = \sqrt{8} < 3$ and $A \ge 1$.
- **Partner check & initialization discipline:** With $c_i = \lfloor 2 u_i \rfloor$, $\lfloor 2 Q_i x \rfloor = 2 P_i + c_i$, norm $4 F_i - 4 P_i c_i - c_i^2$, next trit $2 d_{i+1} + c_{i+1} - 3 c_i$. On consecutive outer trits, $c_i = d_{i+1}/2$ and $c_{i+1} = d_{i+2}/2$, making the companion trit $c_i + c_{i+1} = 1$ precisely on an outer switch. Crucially, the note explicitly stops there ("No cut is transferred from $\sqrt{8}$ to $\sqrt{2}$"), and no argument swaps $\sqrt{2}$ with $2\sqrt{2}$ or discards the initialized $(P_M, F_M)$ anchor.

### 1.2 Section 2 — Independent Subspace Theorem derivation

- **External input:** Schlickewei's $p$-adic Subspace Theorem is explicitly labeled **External input** with exact references to Bilu (arXiv:0907.2098v1, Theorem 2.3) and Evertse (May 2011, Theorem 1.1) and clear scope disclaimers (no proof of the external theorem, no effective onset, no priority claim). Normalization ($|\cdot|_\infty$, $|p|_p = p^{-1}$, nonzero integer vectors in $\mathbb{Z}^N$ with $N \ge 2$, fixed linearly independent forms algebraic at $\infty$ and rational at finite places) matches the external theorem exactly.
- **Minimal subsequence & graded kernel (§2.1):** For fixed degree $D \ge 1$, the evaluation span dimension in $\mathcal{R}^*$ is minimized along an infinite subsequence $I_0$, giving common kernel $K \subset \mathcal{R}$ and $H = \mathcal{R}/K$ with $R = \dim H \ge 2$ (via $1, Y_1$, since $r_1/\ell \to \theta_1 > 0$). Rationality of all evaluations guarantees $K_{K_0} = K \otimes_{\mathbb{Q}} K_0$ for $K_0 = \mathbb{Q}(\sqrt{2})$.
  - Monomial upper bounds $|E^\alpha Y^\beta V^\gamma|_\infty \le 3^{\ell(\theta\cdot\beta + o(1))}$ and $|X^\alpha Y^\beta V^\gamma|_3 \le 3^{\ell(-\theta\cdot\beta + o(1))}$ require only upper bounds on $|E_j|_\infty < 1$, $|X_j|_3 \le 1$, and the $3^{o(\ell)}$ numerators/denominators of $V \subset \mathbb{Z}[1/3]$.
  - Both $X_j = E_j + x Y_j$ and $E_j = X_j - x Y_j$ preserve the high subspace $U_a = \mathrm{span}_{K_0}\{\theta\cdot\beta > a\}$ because $\theta_j > 0$.
  - Greedy basis weight counting at each inter-grade threshold $a$ gives exact excess $\dim \overline{U} - (R - \dim \overline{L}) = \dim K - \dim(K \cap U) - \dim(K \cap L) \ge 0$, so $W_3 \ge W_\infty$ with equality iff $K_{K_0}$ splits into its weight-homogeneous components in the $E, Y, V$ grading.
  - Clearing denominators of a fixed rational monomial basis (including $1$) by a common $3^{m_n} = 3^{o(\ell)}$ produces nonzero integer vectors $v(n) \in \mathbb{Z}^R$ with $1 \le \|v(n)\|_\infty \le 3^{O(\ell)}$; the $3^{\pm R m_n}$ factors cancel between $\infty$ and $3$, leaving product $\le 3^{(W_\infty - W_3)\ell + o(\ell)}$. Any $W_3 > W_\infty$ triggers Schlickewei's theorem and forces a new rational relation on an infinite subsequence, contradicting minimality. Hence $W_3 = W_\infty$ and $K_{K_0}$ is graded.
- **Conjugation sign & differential extraction (§2.2):** Let $\sigma(\sqrt{2}) = -\sqrt{2}$. Under $E_j = X_j - x Y_j$ ($X_j = E_j + x Y_j$), for $P \in K$, $Q(E, Y, V) = P(E + x Y, Y, V)$ satisfies
  $$Q^\sigma(E, Y, V) = P(E - x Y, Y, V) = Q(E - 2 x Y, Y, V),$$
  confirming the sign $-2 x Y_j$ (explicitly cross-checked on $P = X^2 - 2 Y^2$). Since $K_{K_0}$ is defined over $\mathbb{Q}$, $K_E^\sigma = T(K_E)$ where $(T f)(E, Y, V) = f(E - 2 x Y, Y, V)$. Both $K_E$ and $K_E^\sigma$ are graded by weight. For weight-homogeneous $Q \in K_E$, Taylor expansion of $T(Q)$ in $E$ yields $Q$ plus strictly higher-weight terms (since every $\theta_j > 0$), so $Q \in K_E^\sigma$. Equal finite dimensions yield $K_E = T(K_E) = T^k(K_E)$ for all $k \ge 0$. Vandermonde interpolation across $k = 0, \dots, D$ shows $\mathcal{D} = \sum_j Y_j \partial_{E_j}$ preserves $K_E$ (and total degree $\le D$). Because the $\theta_j$ are pairwise distinct, on any homogeneous $Q \in K_E$ the summands $Y_j \partial_{E_j} Q$ occupy distinct weight grades $w + \theta_j$, so each $Y_j \partial_{E_j}$ preserves $K_E$ individually. Commutativity of $Y_j \partial_{E_j}$, characteristic $0$, and pointwise nonvanishing of $Y_j = 3^{r_j}$ then force every $c_\alpha(Y, V)$ in $\sum_\alpha c_\alpha(Y, V) E^\alpha \in K_E$ (and by translation in $X$ coordinates) to vanish at all evaluation points.
- **Moving subexponential coefficients (§2.3):** Including $a_\alpha, b_\alpha$ as auxiliary variables $V_{\alpha,0}, V_{\alpha,1}$ and setting $D = d + 1$ puts $F = \sum_{|\alpha| \le d} (V_{\alpha,0} + x V_{\alpha,1}) (-E)^\alpha$ in weight $0$ of degree $\le D$. Its class in $H_{K_0}$ is nonzero by §2.2 and irrationality of $\sqrt{2}$, so it lies in the span of the weight-zero elements of the greedy archimedean basis and replaces one such element via Steinitz exchange, creating a forbidden $3^{-\eta\ell + o(\ell)}$ saving. The consequences $u_i, 1 - u_i > 3^{-\epsilon i}$, outer run lengths $o(i)$, and $F_i = 3^{i + o(i)}$ follow immediately.

### 1.3 Section 3 — Equal-scale grouping, multiplicities, and energies

- Extracting limiting ratios in $[1, C]$, grouping equal limits around the least cut $r_g$ per group ($h_j = i_j - r_g = o(\ell)$, $0 \le w_j < 3^{h_j} = 3^{o(\ell)}$), replacing $z_{i_j}$ by $\lambda u_{i_j}$ with error $3^{-\ell + o(\ell)}$, and applying §2.3 with exponent below $\min(1, \tau)$ rigorously yields the formal identity (7).
- **Additive multiplicity $\le 2$ vs multiplicity $3$:** After canceling common cuts, surviving coefficients satisfy $0 < |c_j| \le 2$; factoring out $3^{h_{j_0}}$ for the least offset $h_{j_0}$ in a surviving group leaves a unit modulo $3$, forcing the $U_g$ coefficient to be nonzero. At multiplicity $3$, independent replay confirmed `d[7:9] == [2, 2]` and `d[10:12] == [2, 2]`, so all four cuts $7, 8, 10, 11$ are genuinely post-2 cuts and satisfy the exact identity $3 u_7 + u_{11} = 3 u_{10} + u_8$ (since $3 u_i - u_{i+1} = d_{i+1} = 2$).
- **Multiplicative post-2 separation & stripping:** Within each group, the roots $w_j / 3^{h_j}$ are $0$ at $r_g$ and reduced fractions with exact denominator $3^{h_j}$ for $i_j > r_g$ (since $d_{i_j} = 2 \implies 3 \nmid w_j$), hence pairwise distinct; unique factorization in $K_0[U_1, \dots, U_t]$ forces equal multiplicities. Stripping $t_i \in \{1, 2\}$ or any fixed finite prime set $S_0$ (using $3 \nmid s_i$ and $s_i = 3^{o(\ell)}$ from §4) preserves both arguments after clearing $M_S = 3^{o(\ell)}$.
- **Exact ordered energy:** Absence of nontrivial pair collisions (including duplicates and diagonals) forces exact ordered energy $s + 2s(s-1) = 2s^2 - s$ uniformly for any subset of $[\ell, C\ell]$.

### 1.4 Section 4 — Subexponential common-divisor bound (1) & perturbations

- **Fixed finite prime sets (§4.0):** Single cut, $D = 2$, $V = \emptyset$; adding fixed primes $p \ne 3$ to $S$ with a rational basis of $H$ containing $[2 Y^2 - X^2]$ (nonzero since $F_i > 0$) and integer-polynomial complements gives factor $p^{-v_p(F_i)}$ with all other finite-place factors $\le 1$, forcing $\prod_{p \in S_0} p^{v_p(F_i)} = 3^{o(i)}$. At $p = 3$, trailing zero runs of length $k$ start at $m = i - k \to \infty$ (by irrationality of $\sqrt{2}$), so $k = o(m) = o(i)$ and $3^{v_3(F_i)} = 3^{2k} = 3^{o(i)}$.
- **Divisibility cost on $W \subset H$ (§4.1):** Intersecting $W_{K_0}$ with the increasing $\mathcal{B}_\infty$-quotient filtration and $W$ with the decreasing $\mathcal{B}_3$-quotient filtration injects successive quotients into those of $H$. Thus $W_\infty(W) \le W_\infty$ and $W_3(W) \ge W_3 - b D C$ (all weights lie in $[0, D C]$ since $\theta_a \in [1, C]$ and $|\beta| \le D$). Dividing the cleared integral evaluation vector of $W$'s basis by $g_0$ ($3 \nmid g_0$) preserves integrality, saves $g_0^s$ at $\infty$, costs $|g_0|_3^{-s} = 1$ at $p = 3$, cancels the clearing power of $3$, and remains nonzero eventually by minimality of $I_0$, with height $\le 3^{O_D(\ell)}$. No linear form depends on the moving primes dividing $g_0$. Thus $b D C < s \epsilon$ (with $s \ge 2$) contradicts Schlickewei's theorem.
- **Distinct limiting ratios (§4.2):** With $D = 4L$, $V = \emptyset$:
  - $R \ge (L+1)^2 B(2L)$: the $(L+1)^2 B(2L)$ products $X_1^a X_2^c M(Y_1, Y_2)$ ($0 \le a, c \le L$, $\deg M \le 2L$) have total degree $\le 4L$ and are independent in $H$ by §2.2.
  - $b \le 4 B(4L)$: reducing $X_1^2 \equiv 2 Y_1^2$ and $X_2^2 \equiv 2 Y_2^2 \pmod W$ preserves total degree $\le 4L$ (multipliers have degree $\le 4L - 2$), leaving $X_1^{a'} X_2^{c'} Y_1^{e_1} Y_2^{e_2}$ with $a', c' \in \{0, 1\}$ and $e_1 + e_2 \le 4L - a' - c'$. Expanding each $Y$-monomial in a basis of degree $\le 4L - a' - c'$ keeps all relations inside total degree $\le 4L$ and yields $b \le B(4L) + 2 B(4L-1) + B(4L-2) \le 4 B(4L)$ (see Minor Finding 1).
  - $B(4L) \le 16 B(2L)$: Euclidean division of $e_1, e_2$ by $L+1$ yields remainders $r_1 + r_2 \le 2L$ and quotient pairs $(q_1, q_2)$ with $q_1 + q_2 \le 3$ (at most $10 \le 16$ pairs); multiplying by $Y_1^{q_1(L+1)} Y_2^{q_2(L+1)}$ is injective on evaluations, so $B(4L) \le 10 B(2L) \le 16 B(2L)$.
  - Combining gives $b/R \le 64/(L+1)^2$; since $D = 4L$ grows linearly while $b/R = O(L^{-2})$, choosing $L$ sufficiently large in terms of $C, \epsilon$ *prior* to selecting $I_0$ guarantees $b D C < (R - b)\epsilon$ and $s = R - b \ge 2$ uniformly (including exact doubling $Y_2 = Y_1^2$).
- **Equal limiting ratios (§4.3):** Here $h = j - i = o(\ell)$, $B = 3^h$, $0 < w < B$, $V = w/B \in \mathbb{Z}[1/3]$ (numerator and denominator $3^{o(\ell)}$). Transport gives $g \mid w(2 B P_i + w)$, hence $g_0 = g/\gcd(g, w) \mid 2 B P_i + w$, $g_0 \mid 8 Q_j^2 - w^2$, $3 \nmid g_0$, and $g_0 \ge 3^{\epsilon\ell - o(\ell)}$.
  - Clearing generator evaluations of $(2 X + V) M_1$ ($\deg M_1 \le D - 1$) and $(2 Y^2 - X^2) M_2$ ($\deg M_2 \le D - 2$) by $B^D = 3^{D h}$ yields integers divisible by $g_0$.
  - Extracting constant or pairwise distinct $V$ beforehand fixes $B_V(k) \in \{1, k + 1\}$ uniformly. Independence of $X$ (§2.2) plus gradedness separating $Y$-powers and pointwise cancellation of $Y \ne 0$ yield $R \ge (L+1)^2 B_V(2L)$.
  - Modulo $W$, $X \equiv -V/2$ via $(2X + V)$ and $Y^2 \equiv V^2/8$ via $8 Y^2 - V^2 = 4(2 Y^2 - X^2) + (2 X - V)(2 X + V)$ both preserve total degree $\le D$, yielding $b \le B_V(4L) + B_V(4L - 1) \le 2 B_V(4L)$ and $b/R \le 4/(L+1)^2$, uniformly independent of the minimal subsequence.
- **Perturbation checks:**
  - *Prime $2$:* Independent check across all 5,253 post-2 pairs in $[96, 384]$ found 1,485 pairs with even $g$, and in all 1,485 cases $g_0$ is strictly odd (proved generally: $2 \mid g \implies 2 \mid P_i, P_j \implies 2 \mid w \implies 2 \mid \gcd(g, w)$, and $v_2(g) \le 1$). Even if $2 \mid g_0$, $p = 2 \notin S = \{\infty, 3\}$, so $|2|_3 = 1$ causes zero loss.
  - *Prime $3$ & intervening zeros:* Removing trailing zero runs from arbitrary comparable cuts $i < j$ with at least one nonzero trit in $d_{i+1}, \dots, d_j$ leaves distinct comparable cuts after nonzero trits with $3 \nmid F_{i'}, F_{j'}$ and subexponential lost 3-parts. Conversely, on a pure zero step (e.g., $i = 1, d_2 = 0$), $F_{i+1} = 9 F_i$ and $\gcd(F_i, F_{i+1}) = F_i$, confirming necessity of the nonzero intervening trit.
  - *Conditional LCM consequence:* Verified the prime-valuation inequality $\mathrm{lcm}(a_1, \dots, a_k) \ge \prod a_r / \prod_{r < s} \gcd(a_r, a_s)$ via $e_1 \ge e_1 - \sum_{s=2}^k (s - 2) e_s$ for sorted valuations $e_1 \ge \dots \ge e_k \ge 0$.

### 1.5 Section 5 — Countermodel and probability-one projections

- **Initialization & bracket failure:** The trial real $y$ preserves any genuine prefix through $M$, adds enough zeros to force the closed cylinder strictly below $\sqrt{2}$, fixes $d_i = 0$ at $i \equiv 0 \pmod{25}$ and $d_i = 2$ at $i \equiv 1 \pmod{25}$, and chooses remaining sites i.i.d. uniformly in $\{0, 2\}$. Tails are greedy with runs eventually $\le 24$; $F_i(y)/Q_i^2 \to 2 - y^2 > 0$, so the initialized floor bracket (3) fails eventually while polynomial transport (2) holds.
- **Simultaneous rounded passes (§5.1):** Rederived $R_2 - R_1 = c(d, W) - 2\lambda 3^{m-1}$ at $n = 2m$, the exact open acceptance arc $2/27 - 3641/59049 = 733/59049$, the 81-cell successor peeling counts `[18, 4, 2, 1, 0]` (ruling out any length-5 bad walk), free-site alignment mod 25 ($m \in [25k+6, 25k+10] \implies [m, m+5] \subset [6, 15] \bmod 25$ and $[2m-9, 2m+4] \subset [3, 24] \bmod 25$), strict ordering $37.5 T - 10 < 50 T + 3$ for dyadic $T \le k < 3T/2$, mesh margin $(5250331336 + 2 \cdot 3^{10}) \cdot 59049 = 310033788628266 < 733 \cdot 10^{12}$, and exact $\mathrm{Binomial}(T/2, 2^{-20})$ distribution via sequential conditioning (including prescribing a dummy block when the local match fails). Variance bound and dyadic Borel-Cantelli rigorously establish positive lower density of passing $m$ almost surely.
- **Factor complexity and word collisions (§5.2):** Every window of length $L$ contains at least $L - 2 \lceil L/25 \rceil$ free sites, giving both $p(L) \ge 2^{L - 2\lceil L/25 \rceil}$ and probability $\le 2^{-L + 2\lceil L/25 \rceil}$ for $L$-column pair equalities (revealing by increasing largest-start-plus-column index). For outer digits $\{0, 2\}$, dividing pair sums by $2$ produces trits in $\{0, 1, 2\}$ with no carries, making word-integer sum equality equivalent to columnwise agreement.
- **Formal-bin small values (10) & energies (11) (§5.3):**
  - Lagrange lemma verified: for $D+1$ points in $[0, 8]$ separated by $\ge s$ with values $\le b_0$, every coefficient of $\prod_{j \ne i} (z - x_j)$ is bounded by $\binom{D}{k} 8^{D-k} \le 9^D$, yielding coefficient bound $(D+1) 9^D b_0 s^{-D}$.
  - Base case $t = 0$: outer-digit cylinders of length $n = \lfloor \eta\ell/(4D) \rfloor$ beyond prefix $M_0$ are separated by $\ge 3^{-M_0 - n}$ (Cantor gap from digit difference $2$); $D+1$ violating cylinders contradict integrality.
  - Induction step $t \ge 1$: with $\eta \le 1/2$, $\alpha = \eta/(4(D+1))$, $\gamma < \min(\delta/2, 1/8, \epsilon_0/2)$, $n = \lfloor \gamma\ell \rfloor$, $\epsilon < \min(\epsilon_1, 1/8)$, all exponent checks pass strictly:
    - $y \to y_*$ replacement error: $\epsilon\ell - r + n < (\frac{1}{8} + \frac{1}{8} - 1)\ell = -\frac{3}{4}\ell < -\frac{1}{2}\ell \le -\eta\ell$.
    - Residue linearization error: $-r + 2n < (-1 + \frac{1}{4})\ell = -\frac{3}{4}\ell < -\frac{1}{16}\ell \le -\alpha\ell$.
    - Degree-one height bound: $|2(p - p')|, |8 k| = O(3^{\gamma\ell}) < 3^{\epsilon_0 \ell}$ eventually.
    - Interpolation exponent: $-\eta + D\alpha = -\alpha - \frac{3}{4}\eta < -\alpha$.
    - Conditioning on all outside digits $\omega$ fixes $Z_{r_1}, \dots, Z_{r_{t-1}}$ (since $r_t - n > r_{t-1}$ as $\gamma < \delta/2$) and deterministically caps the number of violating good $n$-site blocks at $\le D$, yielding unconditional probability $\le D \cdot 2^{-n + 2\lceil n/25 \rceil}$ and a summable union bound for sufficiently small $\epsilon$.
  - Transport (11) holds with $|k_i| = O(3^h)$ and error $O(3^{h-r})$, giving zero excess in formal-bin and stripped energies via distinct $Y_*$-slopes $2 w / 3^h$ on post-2 cuts.
- **Formal moving-prime overlap (§5.4):** Divisor bound $d(N) = 3^{o(\ell)}$ for $N \le 3^{O_C(\ell)}$ is exact. With $n = \lfloor \min(1, \epsilon)\ell / 4 \rfloor$:
  - If $j - i \ge \epsilon\ell/2$, leaving the last $n$ sites through $j$ free keeps them strictly after $i$, fixing $F_i(y) > 0$; $P_j(y)^2 \equiv 2 Q_j^2 \pmod g$ has $\le 2^{\omega(g)} \le 3^{o(\ell)}$ roots mod $g$ (odd prime powers have $\le 2$ unit roots, 2-part $\le 2$), and $3^n < g$ gives $\le 1$ block per residue.
  - If $j - i < \epsilon\ell/2$, leaving the last $n$ sites through $i$ free fixes $w \in (0, 3^{\epsilon\ell/2})$ and positive $8 Q_j^2 - w^2$, giving $g_0 > 3^{\epsilon\ell/2} > 3^n$ and $\le 2$ (in fact $\le 1$) residues for $P_i(y) \bmod g_0$ since $3 \nmid g_0$. Both cases sum to a convergent Borel-Cantelli series.

### 1.6 Section 6 — Wave II exchange on initialized squares

- From $F_n = B^2 F_m - w(2 P_n - w)$ and $F_n = (B/3)^2 F_{m+1} - w'(2 P_n - w')$, $\gcd(a, k a - b) = \gcd(a, b)$ gives the exact identity $J_m = \gcd(F_m, F_n)\gcd(F_{m+1}, F_n)$ unconditionally (even if $3 \mid F_m$).
- Since $d_{m+1} = 2$ and zero runs from $m + 1$ have length $o(m)$, both intervening words contain nonzero trits for large $m$, so §4 yields $\log_3 J_m = o(m)$ uniformly for $2m - O(1) \le n \le 2m$. The conditional Track A target (13) is accurately framed as sufficient but unproved.

---

## 2. Independent Dual-Mode Replay & AST Audit

### 2.1 Dual-mode execution

Ran both commands directly under CPython `3.13.13` (Windows AMD64) with in-memory stream capture and a 60-second timeout:

| Mode | Exit code | Stdout bytes | Stdout CR | Stdout SHA-256 | Stderr bytes | Stderr SHA-256 |
|---|---:|---:|---:|---|---:|---|
| `python -I -B` | 0 | 407 | 0 | `076a16fa8a681c1f99fab06f164274b2f46a0a66d8b428dd9d97e6f5b5fcb60a` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `python -I -B -O` | 0 | 407 | 0 | `076a16fa8a681c1f99fab06f164274b2f46a0a66d8b428dd9d97e6f5b5fcb60a` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

- Byte-identical stdout across normal and `-O` modes: **True**.
- Exact match to the note's §7 receipt (script bytes/SHA-256, stdout bytes/SHA-256, stderr bytes/SHA-256, and every reported count): **True**.
- Exact captured stdout:
  ```text
  AST negatives=12 active failures=2
  anchors, ones, outer switches, post-2 counts=(74305, 124, 80, [39, 73, 103])
  pairs, paired, max overlap, exact doubling, gcd pairs, max gcd=(18528, 7243, (3772, 27, 53), (833, 9), 5253, (1282, 168, 233))
  uncovered=[18, 4, 2, 1, 0] mesh gap numerator=5250331336
  trial checkpoints, length-8 factors, post-2 count=([156, 181, 207, 231, 256], 256, 88)
  Finite certificate only
  ```

### 2.2 Independent AST & code audit

Independent AST traversal of `scripts/phase63_w1_c2_sqrt2_ternary_astra.py` verified:
- **Zero** `float` or `complex` constants (`ast.Constant`).
- **Zero** `ast.Div`, `ast.Assert`, or `ast.Pow` nodes (including augmented assignments).
- **Zero** dynamic execution or reflection names (`float`, `complex`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `globals`, `locals`, `vars`).
- **Exact stdlib imports only:** `ast`, `sys`, `collections.Counter`, `fractions.Fraction`, `hashlib.sha256`, `itertools.product`, `math.gcd`, `math.isqrt`, `pathlib.Path`.
- **Exact arithmetic verification:** Audited `near_integer(a, b, denom, radius)` (lines 94–99) across both `a > 0` and `a == 0`, as well as negative `b`; floor division guarantees $k\cdot\mathrm{denom} < a\sqrt{2} + b < (k+1)\cdot\mathrm{denom}$ for $a > 0$ (and $k\cdot\mathrm{denom} \le b < (k+1)\cdot\mathrm{denom}$ for $a = 0$), and `denom // 27` is exact since `denom = 81 * 81 * a`.
- **Self-test fixtures:** All 12 negative AST fixtures and both active failure paths (`check(False, "probe")` and `integer_power(3, -1)`) raise `ValueError` identically with and without `-O`.

---

## 3. Evidence Discipline Audit

- **Strict separation verified:**
  - **Open:** Main ternary-1 question for $\sqrt{2}$ and the avoidance-to-contradiction implication (§0, §6 Self-audit). Explicitly states "No benchmark changes."
  - **External input:** Schlickewei's $p$-adic Subspace Theorem (§0, §2), explicitly scoped with no claim of proving it or extracting an effective onset.
  - **Paper proof:** §§1–6 deductions clearly distinguish proved theorems from conditional consequences.
  - **Conditional:** Energy-excess contradiction (§3), unboundedly many post-2 cuts and $\frac{1}{\ell}\log_3\mathrm{lcm} \to \infty$ (§4), and Track A target (13) (§6).
  - **Finite certificate:** §7 replay and §5 graph/mesh inputs, explicitly bounded ("None of these bounds are extrapolated", stdout `"Finite certificate only"`).
  - **No overclaiming:** Explicitly states no new `Kernel-verified` or `Lean-supported paper proof` claim is made, and explicitly notes that cross-model review is not independent human peer review.

---

## 4. Itemized Findings

### Critical
None.

### Major
None.

### Minor
1. **Expository degree-preservation details in §4.2 (line 175) and §4.3 (line 195):**
   - When bounding $b = \dim(H/W) \le 4 B(4L)$ in §4.2 (and $b \le 2 B_V(4L)$ in §4.3), a careful reader checking whether multiplying a $Y$-relation (or $V$-relation) by $X_1^{a'} X_2^{c'}$ (or $Y$) could exceed the ambient degree bound $D = 4L$ needs to observe that the relation is taken inside degree $\le 4L - a' - c'$ (respectively $\le 4L - 1$), giving $b \le B(4L) + 2 B(4L - 1) + B(4L - 2) \le 4 B(4L)$ and $b \le B_V(4L) + B_V(4L - 1) \le 2 B_V(4L)$.
   - Likewise, in §4.3 (line 195), writing out the explicit degree-preserving identity $8 Y^2 - V^2 = 4(2 Y^2 - X^2) + (2 X - V)(2 X + V)$ immediately certifies that reducing $Y^2 \to V^2/8$ stays within the degree-$\le D$ span of the two generators. Neither point affects mathematical validity, as both reductions hold strictly as stated.

### Nit
1. **Implicit $t \ge 1$ in §2.1 (lines 92, 98):** Line 92 writes $1 \le j \le t$ without explicitly noting $t \ge 1$, though line 98 immediately invokes $Y_1$ to establish $R = \dim H \ge 2$ (and every application uses $t \ge 1$).
2. **Explicit $s \ge 2$ check in §4.2–§4.3:** Section 4.1 requires $s = R - b \ge 2$; in §§4.2–4.3 this follows immediately from $B(2L), B_V(2L) \ge 1$ and $b/R \le 64/(L+1)^2$ once $L \ge 8$, and could be noted alongside $b D C < s \epsilon$. (Also in §4.2, $q_1 + q_2 \le 3$ gives at most $10$ quotient pairs, slightly tighter than $16$.)
3. **Countable intersection over $C$ in §5.4 (line 278) and diagonal wording in §3 (line 144):** Line 278 mentions taking a countable sequence of $\epsilon$; to assert (1) simultaneously across all $C > 1$ on one probability-one path, take the countable intersection over integer $C \ge 2$ as well (matching §5.3 line 263). In §3 Bullet 4 (line 144), the text speaks of "Four distinct starts", while line 146 and `minimal(words)` also exclude diagonal word collisions $2 W(i_1) = W(j_1) + W(j_2)$ (already covered by Bullet 1's multiplicity-$\le 2$ bound and the same $2 \cdot 3^{-L}$ truncation estimate).
4. **AST screen coverage of direct `pow` (`scripts/phase63_w1_c2_sqrt2_ternary_astra.py`, lines 18–38):** `audit()` rejects `ast.Pow` (`**`) and `integer_power` validates `type(base) is type(exponent) is int and exponent >= 0`, but `audit()` itself does not forbid direct `pow(...)` calls outside `integer_power`. Independent AST inspection confirmed that `pow` is called solely inside `integer_power`.

---

## 5. Final Verdict

**Accept.** The independent Subspace Theorem derivation (§2), multiplicity-resolved collision exclusions (§3), subexponential moving-prime common-divisor theorem (1) (§4), initialized adversarial countermodel (§5), and two-checkpoint exchange inequality (12) (§6) are mathematically sound under independent rederivation and perturbation testing. Dual-mode exact replay and independent AST verification match §7 byte for byte, and evidence labels strictly separate `Paper proof`, `Finite certificate`, `Conditional`, `External input`, and `Open`.
