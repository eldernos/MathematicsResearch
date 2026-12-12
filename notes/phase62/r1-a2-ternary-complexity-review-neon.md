# Phase 62 Cross-Provider Skeptical Referee Audit · R1-A2-TernaryComplexity-Neon

- **Audit ID:** `R1-A2-TernaryComplexity-Neon`
- **Audited work:** `W1-A2-TernaryComplexity` (authored by Astra xhigh)
- **Branch:** `research/phase-62-classical-digit-distribution` (base revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`)
- **Audited targets:**
  - `notes/phase62/w1-a2-ternary-complexity-astra.md` (238 lines, 26,501 bytes, full SHA-256 `149dcd7e439a6ea8d68b747d44dfb0c03a996442eb2692f2e21c72142b5b18ca`, pre-receipt prefix 26,326 bytes SHA-256 `49f8e2f2704fc069996f45fbb776d01c65a3787b841ba48e4d38e2a241b621eb`, pure LF)
  - `scripts/phase62_w1_a2_ternary_complexity_astra.py` (382 lines, 14,141 bytes, SHA-256 `28c6fa2527345adf18b4be0db3149ad937401002bcda40d56056e02fc08f8027`, pure LF)
- **Verdict:** **Accept with minor fixes**
- **Finding counts:** `0 Critical`, `0 Major`, `2 Minor`, `3 Nit`
- **Provenance notice:** Cross-provider AI review is not independent human peer review.

---

## 1. Executive Summary

Independent mathematical re-derivation of every identity, inequality, net approximation, automaton transition, eigenvector, factor-complexity count, control construction, and conditional reduction in `notes/phase62/w1-a2-ternary-complexity-astra.md`, paired with independent Windows CPython 3.13.13 replay (`python -I -B` and `python -I -B -O`), SHA-256/LF verification, and independent AST inspection of `scripts/phase62_w1_a2_ternary_complexity_astra.py`, confirms all core proofs and finite certificates. No blocking mathematical, computational, or evidence-labeling defects were found. Two minor quantifier/expository tightenings (lines 144 and 207) and three nits are recorded below.

---

## 2. Independent Mathematical Re-derivation

### 2.1 Exact arithmetic identities, old-square carry, and Wave II reduction to Adamczewski–Bugeaud (§1, lines 14–69; §4, lines 209–214)

1. **Row data, floor bracket, and exact identities (lines 16–30).**
   For $x^2 + b x = c$, $\Delta = b^2 + 4c$, $\lambda = \sqrt{\Delta} = 2x + b$, all four rows $(b, c, \Delta)$ — $\varphi: (-1, 1, 5)$, $\sqrt{5}: (0, 5, 20)$, $\sqrt{2}: (0, 2, 8)$, $\sqrt{8}: (0, 8, 32)$ — have prime supports of $6\Delta$ equal to $\{2, 3, 5\}$ (first two) and $\{2, 3\}$ (last two). Direct substitution confirms $B_i^2 + 4 D_i = \Delta Q_i^2$, $D_{i+1} = 9 D_i - 3 B_i a_{i+1} - a_{i+1}^2$, and shifted equation $t^2 + B_M t = D_M$ for $t = u_M$ with discriminant $\Delta Q_M^2$. Moreover, $0 < D_i < B_i + 1$ forces $B_i \ge 0$ (hence $P_i \ge -b Q_i / 2$, on the strictly increasing branch of $P^2 + b Q_i P - c Q_i^2$) and uniquely selects $P_i = \lfloor Q_i x \rfloor$ without an extra sign hypothesis.

2. **Old-square carry decomposition (1) and two-cut error variable (2) (lines 32–53).**
   Writing $P_i = P_0 Q_i + z_i$ with $z_i = \sum_{j=1}^i a_j 3^{i-j}$ yields $D_i / Q_i = D_0 Q_i - B_0 z_i - z_i^2 / Q_i$. Splitting $z_i^2 / Q_i = \sum_{s=1}^i R_s 3^{i-s} + S_i$ gives $T_i - S_i = D_i / Q_i$ by induction on $T_i = 3 T_{i-1} - B_0 a_i - R_i$. In $S_i$, each offset $k \ge 1$ has at most $i$ ordered pairs with $a_j a_r \le 4$, so $0 \le S_i \le \sum_{k \ge 1} 4i \cdot 3^{-k} = 2i$. Under avoidance after $M$, for $i > 2M$, every off-diagonal pair $\{j, k\}$ has $\max(j, k) > M$ so $2 a_j a_k \in 4\mathbb{Z}$ (even when $\min(j, k) \le M$ has trit `1`), and any diagonal $j = k = i/2 > M$ has $a_j^2 \in \{0, 4\}$, proving $4 \mid R_i$. Direct substitution with $P_m = Q_m y - u_m$, $Q_m = A L$, $Q_n = A L^2$, $L u_m = w + u_n$ verifies all identities in (2):
   $$
   \eta_m = \frac{D_m + u_m^2}{Q_m} - \lambda u_m = Q_m(c - by - y^2) + 2(y - x) u_m, \qquad L\eta_m = \frac{D_m + u_m^2}{A} - \lambda(w + u_n),
   $$
   and $\eta_{m+1} = 3\eta_m - 2(y-x) a_{m+1}$, plus $D_m \equiv -P_m^2 \pmod A$ since $A \mid Q_m$.

3. **Conditional Wave II reduction to Adamczewski–Bugeaud, eq. (3) (lines 55–66) — prefix-vs-all-positions check.**
   - **Representative equality $Z_i = D_i / Q_i$:** On the genuine irrational expansion, $0 < u_i < 1$ and $\lambda \in [\sqrt{5}, \sqrt{32}] \subset (2, 6)$, so $0 < D_i / Q_i = \lambda u_i - u_i^2 / Q_i < 6 < 8$ for all $i \ge 0$. By (1), $(T_i \bmod 8) - S_i \equiv D_i / Q_i \pmod 8$, so its least nonnegative real representative modulo $8$ is $Z_i = D_i / Q_i$ identically.
   - **Cylinder separation and bin spread:** Let $p_M(\ell)$ count all distinct length-$\ell$ factors $a_{i+1}\cdots a_{i+\ell}$ over **all** cuts $i \ge M$. Restricting to $i \ge \max(M, \ell)$ discards at most $\max(0, \ell - M) \le \ell$ starts. For two distinct outer words $w, w' \in \{0, 2\}^\ell$ with $[w] < [w']$ differing first at position $r \in \{1, \dots, \ell\}$, we have $w_r = 0$, $w'_r = 2$, so every $u_i$ in cylinder $w$ and $u_j$ in cylinder $w'$ satisfy $u_j - u_i > [w'] - ([w] + 3^{-\ell}) \ge 3^{-r} \ge 3^{-\ell}$. For $i, j \ge \ell$, $0 < u_i^2/Q_i, u_j^2/Q_j < 3^{-\ell}$, hence $|u_j^2/Q_j - u_i^2/Q_i| < 3^{-\ell}$ and
     $$
     3^\ell(Z_j - Z_i) > (\lambda - 1) > 2 - 1 = 1,
     $$
     forcing $\lfloor 3^\ell Z_j \rfloor > \lfloor 3^\ell Z_i \rfloor$. Distinct outer $\ell$-words at cuts $i \ge \max(M, \ell)$ therefore map to disjoint nonempty sets of bins, proving $H_\ell \ge p_M(\ell) - \ell$. Conversely, a single outer $\ell$-word puts $3^\ell Z_i$ in an open interval of length $(\lambda + 1) < 7$, which meets at most $8$ integer floors, proving $H_\ell \le 8 p_M(\ell)$.
   - **No prefix-vs-all-positions error:** Because $u_M = 3^M x - P_M \in (0, 1)$ is algebraic irrational with fractional ternary digits $(a_{M+1}, a_{M+2}, \dots)$, its subword complexity over all starting positions is precisely $p_M(\ell)$. Adamczewski–Bugeaud (2007), Theorem 1 (p. 549), gives $\lim_{\ell \to \infty} p_M(\ell)/\ell = +\infty$. Thus $H_{\ell_j} \le C \ell_j$ along any unbounded sequence $\ell_j \to \infty$ implies $p_M(\ell_j) \le (C + 1)\ell_j$, yielding an immediate contradiction. Both §1 (line 64, 66) and §4 (line 211) correctly emphasize that $H_\ell$ ranges over all $i \ge \max(M, \ell)$ with no upper bound on $i - M$.
   - **GF-535 pair inequality (line 68) and §4 diagnostics (line 213):** On outer trits, $d_j(2x) = (d_j(x) + d_{j+1}(x))/2$ holds carry-free (since $2 u_{j+1} < 2 < 3$), so every outer digit change produces trit `1` in $2x$ ($2\varphi = 1 + \sqrt{5}$, $2\sqrt{2} = \sqrt{8}$). In §4 (line 213), if $\|\eta_i\|_8, \|\eta_{i+1}\|_8 \to 0$ along edges with $a_{i+1} = 2$, eq. (2) gives $\|4(y - x)\|_8 \le \|\eta_{i+1}\|_8 + 3\|\eta_i\|_8 \to 0$, so $y - x \in 2\mathbb{Z}$; staying in the same integer cell ($|y - x| < 1$) forces $y = x$. Likewise $T_i / Q_i = D_i / Q_i^2 + S_i / Q_i \to c - by - y^2$, so $T_{i_k} = O(i_k)$ on any cofinal subsequence forces $c - by - y^2 = 0$, hence $y = x$ in the positive integer cell.

### 2.2 Finite window with the whole earlier square and Controls 1 & 3 (§2, lines 70–112)

1. **Construction and digit-range disjointness (lines 86–91).**
   With $R = 3^e r$ ($3 \nmid r$), $r \mid (3^k - 1)$, $U = 3^e(3^k - 1)$ (outer trits only, $R \le U$), $k \mid t$, $h = 8t$, $N = 2h = 16t$, $d_1 = 2t$, $d_2 = 5t$: in $s = U(3^{2t} + 3^{5t}) + s_0$, the three blocks occupy $[0, |s_0|)$, $[2t, 2t + e + k)$, $[5t, 5t + e + k)$; in $V$, the terms occupy $[t, 3t)$, $[4t, 6t)$, and $[8t - H, \infty)$. All ranges are pairwise disjoint once $t > \max(H, e + k, |s_0|)$. Because $v_j 3^t + 3^t - 1 - v_j = (3^t - 1)(v_j + 1)$ and $k \mid t$, $e < t$, we have $R = 3^e r \mid 3^t(3^t - 1) \mid (V - V_0)$.

2. **Residue approximation and Cantor sum (lines 93–102).**
   Expanding $\Omega(V) - \Omega(V_0)$ gives integer terms $(V - V_0)(-b 3^h - V - V_0) \in R\mathbb{Z}$ plus $-2(s + \theta)(V - V_0)/3^h = -2(U 3^{2t} + U 3^{5t} + s_0 + \theta)(3^{-2t}\beta_1 + 3^{-5t}\beta_2)$ where $0 \le \beta_j - v_j 3^{-t} < 3^{-t}$ and $0 \le \beta_j < 1$. The cross term $-2 U 3^{3t} \beta_1$ is an integer multiple of $R$, and the remaining non-matching errors are bounded by $4 U 3^{-t} + 2 U 3^{-3t} + 4(s_0 + 1) 3^{-2t}$, matching lines 95–96 verbatim. Decomposing each trit of $j \in [0, 3^t)$ into two doubled bits yields $v_1 + v_2 = 2j$. With $j = \lfloor (\Omega(V_0) \bmod R) 3^t / (4U) \rfloor < 3^t/4$, the discretization error is $< 4 U 3^{-t}$, giving $|\Omega(V) - K| \le (8U + 2U 3^{-2t} + 4(s_0 + 1) 3^{-t}) 3^{-t} \le 20(U + s_0 + 1) 3^{-t}$ for the nearest $K \in R\mathbb{Z}$.

3. **Perturbed root $x^*$, carry bounds, and eq. (4) (lines 74–84, 104–109).**
   For $g(t) = t^2 + b t - (c - K/Q)$, $g(Y) = (K - \Omega(V))/Q$ and $g(Y) = (Y - x^*)(Y + x^* + b)$ with $Y + x^* + b \to \lambda > 2$, so $Q|x^* - Y| < |\Omega(V) - K|/2 < 2|\Omega(V) - K|$. Because $\theta = ([W]_3 + 1/4)/3^l$ gives boundary clearance $\ge 3^{-(l-j)}/4$ at cut $N + j$ ($0 \le j \le l$), $Q|x^* - Y| < 3^{-l}/4$ ensures $P_i < Q_i x^* < P_i + 1$ strictly for every $N \le i \le N + l$ (even if $x^*$ were rational). Hence $0 < D_i^* < B_i + 1$, $T_i^* - S_i = D_i^*/Q_i$, $0 < T_i^* \le 2i + 6$ (since $K > 0 \implies \lambda^* < \lambda < 6$), exact internal carry recurrence, exact two-cut polynomial transport on $D_i^*$, and eq. (4) $3^{n-m}\eta_m - 3^{n-N}K = 3^{n-N}(\Omega(V) - K) + 2(Y - x) 3^{n-m} u_m$ all hold.

4. **Controls 1 and 3 verification (line 111, 220; script lines 212–305).**
   All 8 window fixtures (4 rows $\times$ 2 anchors: genuine depth-96 anchor and depth-96 anchor ending in `1` after 24 genuine trits) start at $N = 2048$ with length $74$ (containing all $16$ outer 4-trit words) and modulus $R = 40 \cdot 3^{16} = 1,721,868,840$. Across all $8 \times 74 = 592$ window steps, `column(p, i) != column(p, j)` confirms that deleting earlier digits alters $R_i$ in **592 of 592** steps while full prehistory, lift bounds, formal/lift discriminants, and amplified phase errors hold. On the two $\varphi$ windows, independent inspection confirms 6 positive cuts at offsets `[2, 5, 15, 18, 29, 44]` within the 74-trit word, giving $2 \times \binom{6}{2} = 30$ rotation pairs passing (6).

### 2.3 Infinite middle-free countermodel, Control 2, and factor complexity (§3, lines 113–208)

1. **Positive-exit classification (5), rotation inequality (6), and Control 2 (lines 115–132).**
   Since $f_Q(u) = \sqrt{5} u - u^2/Q$ is strictly increasing in $u \in [0, 1]$ and $Q \ge 81$: for outer tails, `0020000...` satisfies $u \le 163/2187$ with $5(163/2187)^2 = 132845/2187^2 < 132860.25/2187^2 = (1/6)^2$; `0020002...` satisfies $u \ge 164/2187$ with $f_{81}(164/2187) > 1/6 + 1/3000$; `00202...` satisfies $u \le 7/81$ with $\sqrt{5}(7/81) < 5/24 - 1/3000$; and all non-`0020` outer prefixes have $u \le 1/27$ or $u \ge 8/81$ (where $f_{81}(8/81) > 5/24$). Thus (5) characterizes positive outer cuts at $i \ge 4$ with $> 1/3000$ clearance. By (2), $\lambda w + (P_m^2 \bmod A)/A \equiv -f_{Q_n}(u_n) + (u_m^2/A - u_n^2/Q_n) - L\eta_m \pmod 1$; using $0 \le u_m^2/A - u_n^2/Q_n < 1/(100 A)$ and $\|L\eta_m\|_1 < 1/4000 < 1/3000$ places the fractional part strictly in $(19/24, 5/6 + 1/(100 A))$, proving (6). For **Control 2**, all 4 joins of `02002` (56) and `00202` (20) contain a unique marker per block with source gaps $3, 5, 7$; concatenating all $256$ length-8 block words yields $256$ distinct aligned length-40 factors, and the Phase 61 census at $(m, n) = (40, 80)$ gives exactly $7/128$ passes.

2. **Fourier net lemma (lines 147–151).**
   For $v \in \mathbb{R}^d$ ($d \in \{1, 2\}$) with $z = m \cdot v \notin \mathbb{Q}$ for all $m \in \mathbb{Z}^d \setminus \{0\}$, the i.i.d. uniform bit sum $X_K = \sum_{k=0}^{K-1} e_k 243^k v \pmod{\mathbb{Z}^d}$ has $|\widehat{\mu_K}(m)| = \prod_{k < K} |\cos(\pi 243^k z)| \to 0$ (otherwise $\|243^k z\|_1 \to 0$, forcing exact signed-remainder multiplication $\delta_{k+1} = 243 \delta_k$ and eventually $\delta_k = 0$, contradicting $z \notin \mathbb{Q}$). Testing against the centered kernel $\prod_{r=1}^d ((1 + \cos(2\pi(t_r - c_r)))/2)^J$, whose mean is $(4^{-J}\binom{2J}{J})^d \ge (2J+1)^{-d}$ and whose supremum outside the $\delta$-box is $\le (\cos^2(\pi\delta))^J$, gives a uniform $\delta$-net modulo $1$ for all large $K$.

3. **Infinite construction, marker isolation, error budget, and bounded carry windows (lines 136–182).**
   - **No unintended markers in the controlled outer tail:** The safe blocks `02022` (62) and `02222` (80), pads of `2`s, and $Z = \text{22}(\text{02})^{h_0+2}\text{22}$ contain zero occurrences of `00` and end in `22` (which matches no proper prefix of BAD). Checking all 6 nonempty proper prefixes of BAD (`0`, `00`, `002`, `0020`, `00200`, `002000`) confirms that `000022` prevents any marker from forming across $U \mid 000022$, $V \mid 000022$, or inside $000022$. Hence the late positive cuts are **exactly** $\{m_j, n_j : j \ge 1\}$.
   - **All eligible late pairs pass (6):** Because $n_j = 2 m_j - d_j \ge 3 m_j / 2$ ($d_j \ge 0$) and $m_{j+1} > 2 n_j$, every cross-stage pair $(p, q)$ satisfies $q > 2p$; the eligible pairs among late positive cuts are precisely $\{(m_j, n_j) : j \ge 1\}$, with every $d \ge 0$ recurring infinitely often.
   - **Stage-$j$ error budget for (7):** With $1, \lambda, y_0$ rationally independent, both linear directions $-(2y_0 - 1) \cdot 18 \cdot 3^{|U|+6}/R_j$ (at $m$) and $(-18(2y_0 - 1)/R_j, -18\lambda/R_j)$ (at $n$) satisfy the Fourier net hypothesis. Freezing $y_0$'s prefix before choosing Net 1 keeps $|2 P_i / Q_i - 2 y_0| S < \epsilon_j/10$ at both $m$ and $n$. Summing all error sources (net mesh $< 0.10\epsilon_j$, linearization $< 0.10\epsilon_j$, quadratic $S^2/Q_i < 0.10\epsilon_j$, Net 2 perturbation $|\Delta u_m| \le S/3^{n-m} < 0.01\epsilon_j$ contributing $< 0.02\epsilon_j$ in $L\eta_m$ and $< 0.05\epsilon_j$ in $\eta_m$, and future stages $|\Delta u_n| < 0.01\epsilon_j$ locked by the post-$n_j$ fixed pad contributing $< 0.05\epsilon_j$) bounds all three residuals in (7) by $< 0.40 \epsilon_j < \epsilon_j$, preserving all earlier stages unconditionally.
   - **Radius-$h_0$ bounded carry windows at late markers:** At $i \in \{m_j, n_j\}$, $00202\,Z$ places both `0` and `2` within positions $[i + h_0 + 1, i + h_0 + 6]$ for every $h_0 \ge 0$ (checked explicitly for $h_0 = 0, \dots, 6$, and inside $(\text{02})^{h_0+2}$ for $h_0 \ge 7$), giving boundary clearance $> 3^{-6}$ at cut $i + h_0$. Since $2 \cdot 3^{h_0}(\epsilon_j + 2|y - \varphi|) < 3^{-6}$, the perturbed root $y^*$ of $t^2 - t = 1 - K_i/Q_i$ agrees strictly in floor with $y$ at $i + h_0$, hence at all $k \le i + h_0$ (including $[i - h_0, i + h_0]$). Because $R \cdot 3^{h_0} \mid R_j \mid K_i$, $K_i 3^{k-i} \in R\mathbb{Z}$ for all $k \in [i - h_0, i + h_0]$, giving bounded carry windows with exact earlier columns and initialized residues modulo $R$. (See **Minor Finding 1** regarding the omitted word "late" on line 144.)

4. **Safe-word automaton, Perron-Frobenius root $\rho$, and all-positions factor complexity (lines 183–208).**
   - All 14 transitions of the 7-state Aho-Corasick automaton on `("", "0", "00", "002", "0020", "00200", "002000")` were verified by hand and independently in Python; exact matrix powers reproduce $s_5 = 31$, $s_{10} = 743$, $s_{20} = 415{,}880$, $s_{30} = 232{,}544{,}134$, and marked split count $9{,}359$ at total free length $10$.
   - Expanding $(\rho^4(\rho - 1) - 1)(\rho^2 - \rho - 1) - \rho^3$ gives $\rho^7 - 2\rho^6 + \rho^4 - \rho^3 - \rho^2 + \rho + 1 = 0$, matching recurrence vector `(1, 1, -1, -1, 1, 0, -2, 1)`. On $[15/8, 19/10]$, $(\rho(\rho - 1) - \rho^{-3})(\rho^2 - \rho - 1)$ is strictly increasing from $\approx 0.9538 < 1$ to $\approx 1.1106 > 1$, yielding a unique root $\rho \approx 1.882580 \in (15/8, 19/10)$ with $a = \rho^2 - \rho - 1 > 0$. Direct row-by-row multiplication confirms $M v = \rho v$ for the strictly positive right eigenvector $v = (1, \rho - 1, a, (\rho - 1)a, a/\rho^3, a/\rho^2, a/\rho)$, proving $s_l = \Theta(\rho^l)$.
   - **All-positions factor count:** Lower bound: each $U\,000022\,00202\,Z\,V$ with $|U| + |V| = \ell - 11 - |Z|$ contains a unique BAD marker at index $|U| + 6$, giving injectivity across splits and $\ge \sum_{i=0}^{\ell - 11 - |Z|} s_i s_{\ell - 11 - |Z| - i} \gg \ell \rho^\ell$. Upper bound: let $M_0$ be the start of the controlled outer tail. Starts $p < M_0$ contribute $\le M_0 = O(1)$ factors. Any factor starting at $p \ge M_0$ with two complete markers at late cuts $r_1 < r_2$ satisfies $p/2 \le r_1/2 \le r_2 - r_1 < \ell$, hence $p < 2\ell$. Remaining factors start at $p \ge M_0$ (so are outer) and have $0$ or $1$ complete marker (whose leading trit is always `0`), giving at most $s_\ell + \sum_{i=0}^{\ell-1} s_i s_{\ell-1-i} = O(\ell \rho^\ell)$ factors. Thus $p_y(\ell) = \Theta(\ell \rho^\ell)$ over all starting positions. (See **Minor Finding 2** on the phrasing of the $p < M_0$ case at line 207.)

### 2.4 Evidence Labels Audit

Every claim in `notes/phase62/w1-a2-ternary-complexity-astra.md` carries an accurate repository label (`Paper proof`, `Paper proof (prior result)`, `Conditional`, `External input`, `Finite certificate`, `Open`) aligned with `docs/research-objectives.md`. Line 3 and line 211 keep ternary `1`-recurrence and the linear $H_\ell$ bound explicitly `Open`; line 221 restricts the finite checks to illustrating the constructions; line 236 states no new `Kernel-verified` or `Lean-supported paper proof` claim is made, no benchmark status changes, and cross-model review is not independent human peer review. All local relative links resolve to existing files in the repository.

---

## 3. Independent Verifier Replay & AST Audit

### 3.1 Replay Parity (Windows CPython 3.13.13)

Both required commands were executed independently from `C:\Users\chaos\MathematicsResearch`:

| Check | `python -I -B` | `python -I -B -O` | Note receipt (lines 230–238) | Parity |
|---|---|---|---|---|
| Exit code | `0` | `0` | `0` | Match |
| Script bytes / CR bytes | `14141` / `0` (trailing LF) | `14141` / `0` (trailing LF) | `14141` / LF only | Match |
| Script SHA-256 | `28c6fa2527345adf18b4be0db3149ad937401002bcda40d56056e02fc08f8027` | same | `28c6fa2527345adf18b4be0db3149ad937401002bcda40d56056e02fc08f8027` | Match |
| Stdout bytes / CR bytes | `401` / `0` (trailing LF) | `401` / `0` (trailing LF) | `401` / LF only | Match |
| Stdout SHA-256 | `f7d037673e940d85d9f145a7a38d22dc5832916cbd6e4d6706870b3a517b66e8` | `f7d037673e940d85d9f145a7a38d22dc5832916cbd6e4d6706870b3a517b66e8` | `f7d037673e940d85d9f145a7a38d22dc5832916cbd6e4d6706870b3a517b66e8` | Byte-identical |
| Stderr bytes / SHA-256 | `0` / `e3b0c442...7852b855` | `0` / `e3b0c442...7852b855` | `0` / `e3b0c442...7852b855` | Match |
| Note pre-receipt SHA-256 | — | — | `49f8e2f2704fc069996f45fbb776d01c65a3787b841ba48e4d38e2a241b621eb` | Match (`26326` bytes, `0` CR) |

All five stdout lines match every numerical count in §5 (lines 219–221): `484` true cuts, `5232` shifted edges, `14400` two-cut identities, `875` outer bin checks, `128` cells, safe counts `(31, 743, 415880, 232544134)`, `9359` marked words, `256` length-40 factors, `7/128` Phase 61 replay, `8` panels of length `74` with modulus `1721868840`, `592` old-column changes, `30` rotations, and paired markers `(360, 720, 1580, 3157)` (independently verified to be the exact set of all positive cuts $\ge 4$ in the 3,174-trit fixture, including cuts $4 \dots 7$).

### 3.2 Independent AST & Algorithmic Audit

Independent AST inspection of `scripts/phase62_w1_a2_ternary_complexity_astra.py` confirmed:

- **Imports:** Only `ast`, `fractions.Fraction`, `itertools.product`, `math.floor`, `math.isqrt`, `pathlib.Path`, `sys`. Independent check verified `math.floor(Fraction)` invokes exact `Fraction.__floor__` returning `int` even on multi-thousand-digit rationals.
- **Forbidden constructs & silent skips:** Zero `ast.Assert` nodes (all checks route through `check()` and remain active under `-O`), zero `ast.Div` nodes, zero `try/except` blocks, zero `float`/`complex` constants, zero calls to `float`, `complex`, `eval`, `exec`, `compile`, `__import__`, or floating-point math functions. The names `float` and `complex` occur only on line 374 inside the embedded `isinstance` AST check.
- **Exponent audit:** All 56 `ast.Pow` (`**`) nodes were inspected individually; every exponent is a nonnegative integer (`0`, `2`, `3`, `4`, `5`, `7`, `8`, `16`, `24`, `2*m - n >= 0`, `len(word) - i >= 0`, etc.), guaranteeing zero implicit conversion to `float`.
- **Two-cut radical comparison and exact `rotation()`:** `arithmetic()` lines 135–136 accurately compare both $\mathbb{Q}(\sqrt{\Delta})$ coefficients of $4 A$ times the two-cut identity; `rotation()` lines 59–63 compute $j = \lfloor \sqrt{5} w + r/A \rfloor = (\mathrm{isqrt}(5 w^2 A^2) + r)//A$ exactly and verify strict inclusion by exact rational squaring.

---

## 4. Classified Findings

### Critical (0)

None.

### Major (0)

None.

### Minor (2)

1. **[Minor] Omitted "late" quantifier in the §3 infinite-construction bullet** (`notes/phase62/w1-a2-ternary-complexity-astra.md:144`, contrasting with lines `8`, `138`, `175`, `177–181`).
   - *Detail:* Line 144 states "Thus (6) holds at every eligible pair, and the rounding at exact doubling holds modulo $R_j$. All positive cuts admit bounded integer carry windows of radius $h_0$ with the actual earlier columns and the actual initialized residues modulo $R$." When preserving an arbitrary genuine prefix of $\varphi$ (lines 136, 157), the proof on lines 177–181 constructs radius-$h_0$ carry windows only at the late controlled markers $m_j, n_j$, and does not cover a positive cut inside the genuine prefix within $h_0$ of the point where $y$ deviates below $\varphi$ (where $K = 0$ no longer preserves the genuine floors through $i + h_0$). Lines 8, 138, 175, and 177 already restrict cleanly to late positive sources/markers.
   - *Fix:* Change line 144 to "Thus (6) holds at every eligible late pair, ... All late positive cuts admit bounded integer carry windows of radius $h_0$...".

2. **[Minor] Unmentioned $O(1)$ initial-prefix starts in the all-positions factor upper bound** (`notes/phase62/w1-a2-ternary-complexity-astra.md:207`).
   - *Detail:* Line 207 writes: "For the upper bound, a factor containing two complete markers must start within the first $2\ell + O(1)$ cuts, since successive late sources are separated by at least half the first index. The remaining factors are safe or have one complete marker." Factors starting before the controlled outer tail (at cuts $p < M_0$, inside the initial genuine prefix) may contain trit `1` and zero complete markers, so they are not outer safe words. Because there are only $M_0 = O(1)$ such starts, they are already absorbed into the $2\ell + O(1)$ early-start allowance and do not affect the $O(\ell \rho^\ell)$ bound.
   - *Fix:* State explicitly that any factor starting before the controlled outer tail or containing two complete markers starts within the first $2\ell + O(1)$ cuts, and that the remaining factors (starting in the outer tail with at most one complete marker) are safe or split into two safe pieces.

### Nit (3)

1. **[Nit] Implicit direct perturbation bound on $\eta_m$ from the second net** (`notes/phase62/w1-a2-ternary-complexity-astra.md:175`).
   - Line 175 bounds the second net's shift $|\Delta u_m| \le S / 3^{n-m} < \epsilon_j / 100$ and checks its quadratic impact on $3^{n-m}\eta_m$, leaving the direct shift on $\eta_m$ itself implicit. Re-derivation confirms $|\Delta \eta_m| \le (\lambda + 2/Q_m) S / 3^{n-m} < 0.05 \epsilon_j$, keeping $\|\eta_m\|_{R_j} < 0.40 \epsilon_j < \epsilon_j$.

2. **[Nit] Implicit $C > k$ requirement in the growing-exponent remark** (`notes/phase62/w1-a2-ternary-complexity-astra.md:102`).
   - Line 102 notes that $e = t - C$ works with $r$ fixed and a sufficiently large fixed $C$; disjointness of digit ranges (line 91, $t > e + k$) specifically requires $C > k$ in addition to the tolerance bound.

3. **[Nit] Scope of embedded AST audit and `start`-cut checks in `check_segment`** (`scripts/phase62_w1_a2_ternary_complexity_astra.py:217-238, 371-374`).
   - The embedded AST audit checks `ast.Assert`, `ast.Div`, and `float`/`complex` constants without blacklisting `eval`/`exec`/`compile`/`__import__`, `float`/`complex` calls, `try`/`except`, or negative exponents; independent AST audit confirmed none are present. In `check_segment()`, `bracket` is checked at `j = 0` (`start`) while `0 < small <= 2*i + 6`, `correction % modulus == 0`, and discriminant checks run for `j = 1..len(word)`; all hold at `j = 0` by construction in `bridge()` and `paired()`.

---

## 5. Verdict

**Accept with minor fixes.** All mathematical proofs, countermodels, controls, Wave II reduction logic, evidence labels, and exact verifier replays are verified with zero critical or major defects. Applying the two minor wording fixes on lines 144 and 207 (and updating the note receipt hash accordingly) makes every stated quantifier match its proof verbatim.
