# Phase 59 Wave II Skeptical Audit · `R2-Ex-TernaryA1C2-Neon`

- **Verdict:** **Accept** (0 Critical, 0 Major, 2 Minor, 2 Nit — non-blocking exposition/precision notes only).
- **Branch:** `research/phase-59-classical-digit-distribution` (math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`).
- **Audited files (read-only; unmodified):**
  - [`notes/phase59/w2-ex-ternary-a1c2-astra.md`](w2-ex-ternary-a1c2-astra.md) (29,710 bytes, SHA-256 `43d03969a5f4d2c0b607225cad9a3c0fa59d21d5b7d3b43348455bf4024d1901`)
  - [`scripts/phase59_w2_ex_ternary_a1c2_astra.py`](../../scripts/phase59_w2_ex_ternary_a1c2_astra.py) (12,340 bytes, SHA-256 `004aee1a2b8bf34f98a2a6ca877766c4b57d2bb9f939da48acb6fff693a96b7a`)
- **Verified Wave I input digests (exact match to §6):**
  - [`notes/phase59/w1-a1-ternary-multicut-sol.md`](w1-a1-ternary-multicut-sol.md) (18,384 bytes, SHA-256 `25d9ecd5d2a5a1e562f0aaa54729a37fc943ae4452160f3297a3ae8defe2ea78`)
  - [`notes/phase59/w1-c-subspace-abc-sol.md`](w1-c-subspace-abc-sol.md) (25,979 bytes, SHA-256 `7ee58639e6dc35c2a020227749f5df56f5b14cfd0036a1067da7b8644385320f`)
- **Review caveat:** This is a cross-provider AI skeptical review (Gemini 4 Neon reviewing Astra's note and verifier). **Cross-provider AI review is not independent human peer review.**

---

## 1. Classified Findings

### Critical (0)
None.

### Major (0)
None.

### Minor (2)

1. **Implicit `External input` pairing in §4's joint-radical summary (`w2-ex-ternary-a1c2-astra.md`, lines 11, 95, 114).**
   - Equation (4) and the linked-difference radical bound in §4 follow from ordinary rational $abc$ alone (and $m/n \to 1$ at returns also follows from (4) via $D_m \ge \operatorname{rad}(D_m) = 3^{m+o(m)}$ and $u_m < 3^{1-j}$). However, the joint-radical bound $\operatorname{rad}(D_m D_n) = 3^{2n+o(n)}$ and $S(D_m D_n) = 3^{o(n)}$ (line 114) rely on Equation (3) ($\gcd(D_m, D_n) = 3^{o(n)}$), which uses the published $p$-adic Subspace Theorem (`External input`).
   - Line 114 cites Equation (3) explicitly and `Conditional` is already strictly weaker than `External input`, so no evidence label is overstated; still, mentioning in line 11 or line 95 that the joint-radical theorem combines `Conditional` ($abc$) with §3's `External input` (Subspace Theorem), whereas (4) uses $abc$ alone, would make the dependency boundary immediately visible at the top level.

2. **Restrictive-clause ambiguity in the additive-shift normalization remark (`w2-ex-ternary-a1c2-astra.md`, line 116).**
   - Line 116 states: *"Even at nonzero cuts where the common normalization factor is bounded, the available upper bound on the radical of the first summand is of order $q_n^2$."*
   - At a nonzero cut $n$, $P_n \equiv \pm 1 \pmod 3$, so $3 \mid (P_n - 2)(P_n + 2)$; specifically at a return to $a = 2$ with gap $j$, $3^j \parallel (P_n - 2)(P_n + 2)$, so $h = \gcd((P_n-2)(P_n+2), d q_n^2)$ has $3$-part $3^j = 3^{o(n)}$, which is bounded only when $j$ is bounded. Read restrictively (focusing on the best-case cuts for $abc$ where $h = O(1)$), the statement is completely correct, and growing $h = 3^j$ only shrinks $C = dq_n^2/h$ while reducing $\operatorname{rad}((P_n-2)(P_n+2)/h)$ by at most $\operatorname{rad}(3d)$, making $abc$ even weaker. Explicitly noting that $h$ has $3$-part $3^j = 3^{o(n)}$ at returns (so bounded $h$ is the most favorable regime for $abc$) avoids any misreading of "where" as descriptive of all nonzero cuts.

### Nit (2)

1. **Explicit $N \ge 2$ condition in §3 (`w2-ex-ternary-a1c2-astra.md`, line 89).**
   - Evertse's Theorem 1.1 (Schlickewei 1977) requires $N \ge 2$. In line 89 (*"fix $k$ large enough that $\eta N > Ck$"*), if $C = 0$ (unit ideal $(F, G) = (1)$, where $\gcd = O(1)$ immediately), $k = 0$ gives $N = 1$ satisfying $\eta \cdot 1 > 0$. Specifying $k \ge 1$ (giving $N \ge 3 \ge 2$) or "$N \ge 2$ and $\eta N > Ck$" closes this trivial boundary case.

2. **Benchmark ID citation and verifier `check_gcd_basis()` scope (`w2-ex-ternary-a1c2-astra.md`, lines 13, 182; `scripts/phase59_w2_ex_ternary_a1c2_astra.py`, lines 175–185).**
   - Line 13 keeps cofinal occurrence of `1` for $\sqrt{2}$ and $\sqrt{5}$ explicitly **Open** (matching `docs/benchmarks/occurrence-benchmarks.toml`, where `OB-02` remains `Open`), though without citing the benchmark ID `OB-02` directly.
   - In the script, `check_gcd_basis()` checks the combinatorial pivot-count and worst-case $j$-weight budget `sum(weights[:-2]) >= sum(weights) - 2*degree`, and `check_genuine()` tests the norm-overlap divisibility at $c = 0$; this matches §6's description accurately (no overclaim). Independent exact-rational RREF verification of the actual ascending-$b$ pivots for $c \in \{0, 4, -4, 7\}$ at $k = 2..6$ passed (see §2 below).

---

## 2. Independent Mathematical Audit

### 2.1 Unconditional return valuations, §2 local-product bounds, and §3 moving-prime gcd

- **Return identities and $v_3(D_n + a^2) = j = o(m)$ (§1):**
  - Re-derived: for $P_n = A P_m + a$ ($A = 3^j$, $a \in \{1, 2\}$) following a nonzero trit at $m$ (even $m = 0$, where $P_0 \in \{1, 2\}$ and $D_0 = 1$), $3 \nmid P_m D_m$, $D_n + a^2 = A K$ with $K = A D_m - 2a P_m \equiv -2a P_m \not\equiv 0 \pmod 3$, hence $v_3(K) = 0$ and $v_3(D_n + a^2) = v_3(P_n - a) = v_3(2a P_m + K) = j$ exactly.
  - Applying C0 to $P_n - a$ (within $a + 1$ of $3^n \alpha$) gives $j = o(n) \iff j = o(m)$. Independently, $D_n + 4 = d 9^n - (P_n - 2)(P_n + 2)$ has $v_3((P_n-2)(P_n+2)) = o(n) < 2n = v_3(d9^n)$ eventually, giving $v_3(D_n + 4) = v_3(P_n-2) + v_3(P_n+2) = o(n)$ at *every* sufficiently large cut (and identically for any fixed square $a^2$).
  - All five §1 accounting bullets verified: exact formula $v_3(D_m) = 2\min(m, v_3(P_m))$ for $d \equiv 2 \pmod 3$; prior-return congruence $3^{\min(h,j)} \mid K + 8$; mod-8 dyadic valuations $v_2(D_m) \in \{0, 2\}$ ($d=5$) and $\{1, 0\}$ ($d=2$); A1 triple-gcd bound $\gcd(3^k + 1, d^k - 1) = 3^{o(z)}$ (verified $\gcd(D_{90}, D_{92}, D_{95}) = 7$ for $\sqrt{2}$); and finiteness of A1's long-gap floor-lock and bounded-$K$ regimes since $j = o(m)$ and $\ell = o(n) = o(m)$.

- **Monomial lift (1) and two-cut repetition bound (2) (§2):**
  - Checked Evertse's May 2011 *The $p$-adic Subspace Theorem*, Theorem 1.1, inequality (1.1) ($r = n \ge 2$ case for primitive vectors in $\mathbb{Z}^n$): matches §2's stated normalization and hypothesis exactly.
  - Step 2.1 (`(P, q, 1)` primitive, forms $X - \alpha Y - \beta Z, Y, Z$ at $\infty$ and coordinates at $3$): product $\le |e - \beta|$, exceptional plane $aP + bq + c = 0 \implies a\alpha + b = 0 \implies a = b = c = 0$. Airtight.
  - Step 2.2 (no nonzero $G \in \mathbb{Q}[X, Y]$ vanishes on infinitely many $(P, q)$): expansion $G(\alpha Y + E, Y) = \sum_{i=0}^h Y^i g_i(E)$ ($g_h \ne 0$) forces $|g_h(e)| = O(q^{-1})$ (or $0$ if $h = 0$), contradicting Step 2.1 at some algebraic root of $g_h$. Airtight.
  - Equation (1) ($[F(P, q)]_T = q^{o(1)}$ for $F(X, 0) \not\equiv 0$): primitive vector of monomials $X^a Y^b$ ($a+b \le k$, height $O(q^k)$, $N \ge 3$ for $k \ge 1$). At $\infty$, triangular basis $(X-\alpha Y)^a Y^b$ gives product $\le q^W$ ($W = \sum b$). At $3$, replacing one pure $X^{a_0}$ ($b = 0$) by $F$ keeps determinant $\pm c_{a_0, 0} \ne 0$ and preserves the full $Y$-weight $W$, giving product $\le q^{-W} |F(P,q)|_3$; at $p \in T \setminus \{3\}$, product $\le |F(P, q)|_p$. Total product $\le [F(P, q)]_T^{-1}$ whether $3 \in T$ or $3 \notin T$. Rational subspace contradiction via Step 2.2. Airtight.
  - Equation (2) ($\log_3[\Delta]_T - \log_3|u_n - u_m| = o(n)$ uniformly as $n \to \infty$): $\Delta \ge \frac{2}{3} 3^n \alpha - 1 > 0$ eventually uniformly in $0 \le m < n$, and $u_n \ne u_m$ by irrationality. Both summands are nonnegative. Primitive scaling by $g = 3^e$ preserves the product over $S = \{\infty, 3\} \cup T$ identically. Both subsequence cases ($n - m \to \infty$ in $\mathbb{Z}^3$ via $a + b \cdot 3^{m-n} + c \Delta/3^n = 0 \implies a = c = 0 \implies b = 0$; fixed $h = n - m$ in $\mathbb{Z}^2$ via slope $(3^h - 1)\alpha$) close cleanly.

- **Moving-prime gcd theorem (3) and return application $\gcd(D_m, D_n + c) = 3^{o(n)}$ (§3):**
  - Re-derived from scratch: coprimality of $F, G \in \mathbb{Z}[X, Y]$ in $\mathbb{Q}[X, Y]$ gives univariate polynomials $r(Y), s(X) \in I = (F, G)_{\mathbb{Q}}$ via Bézout in $\mathbb{Q}(Y)[X]$ and $\mathbb{Q}(X)[Y]$, hence finite codimension $C = \dim_{\mathbb{Q}}(\mathbb{Q}[X, Y]/I)$ and $N = \dim_{\mathbb{Q}}(I \cap \mathbb{Q}[X, Y]_{\le k}) \ge (k+1)(k+2)/2 - C$.
  - Crucially, clearing constant denominators *in the representations* $A_r F + B_r G$ places the basis $w_1, \dots, w_N$ inside the *integer ideal* $(F, G)_{\mathbb{Z}}$, so $\gcd(|F(P, q)|, |G(P, q)|) \mid g := \gcd(z_1, \dots, z_N)$ where $z_r = w_r(P, q)$. By Step 2.2, $F(P,q), G(P,q), z$ are all nonzero eventually.
  - **Only two places $S = \{\infty, 3\}$ are used — no moving primes enter $S$:**
    - At $\infty$, row-reducing the basis of $V \otimes \mathbb{Q}(\alpha)$ in $\{E^a Y^b\}$ with **descending** $b$-order yields $N$ distinct pivots $(a_i, b_i)$ with every term in row $i$ having $b \le b_i$; since $|e| < 1$ and $b_i \ge 0$, $\prod_{i=1}^N |L_{i,\infty}(z)|_\infty \le O_k(q^{\sum b_i}) \le O_k(q^W)$.
    - At $3$, row-reducing in $\{X^a Y^b\}$ with **ascending** $b$-order and clearing fixed denominators gives $v_i \in Y^{b'_i} \mathbb{Z}[X, Y]$, hence $|L_{i,3}(z)|_3 = |v_i(P, q)|_3 \le q^{-b'_i}$. At most $C$ columns are non-pivots, each of weight $\le k$, so $\sum b'_i \ge W - Ck$ and $\prod_{i=1}^N |L_{i,3}(z)|_3 \le q^{-W + Ck}$.
    - **Moving-prime elimination via primitive reduction:** writing $g = 3^e g'$ ($3 \nmid g'$) and $z' = z / g \in \mathbb{Z}^N_{\text{prim}}$, homogeneity gives $|L_{i,\infty}(z')|_\infty = g^{-1} |L_{i,\infty}(z)|_\infty$ and $|L_{i,3}(z')|_3 = 3^e |L_{i,3}(z)|_3$, so the combined product on $z'$ scales by $(3^e / g)^N = (g')^{-N}$! Every moving prime $p \ne 3$ dividing $g$ contributes $p^{-N v_p(g)}$ without adding $p$ to $S$.
    - Since $H(z') \le H(z) = O_k(q^k)$, if $g' \ge q^\eta$ infinitely often, taking $k \ge 1$ with $\eta N > Ck$ (possible since $N = \frac{1}{2}k^2 + O(k)$ while $Ck$ is linear) yields combined product $O_k(q^{Ck - \eta N}) = O_k(H(z')^{-\delta})$ with $\delta = (\eta N - Ck)/k > 0$. Evertse's Theorem 1.1 then forces a nonzero polynomial $\sum c_r w_r \in \mathbb{Q}[X, Y]$ vanishing on infinitely many $(P, q)$, contradicting Step 2.2.
    - Finally, coprimality guarantees $Y$ does not divide both $F$ and $G$, so (1) bounds the $3$-part of the gcd by $q^{o(1)}$.
  - **Verification of hidden assumptions on $j$, $w$, $a$, $c$:**
    - For $P_n = A P_m + a$ ($A = 3^j$), $A^2 D_m - (D_n + c) = a(2P_n - a) - c$, so $\gcd(D_m, |D_n + c|) \mid \gcd(|F(P_n, q_n)|, |G(P_n, q_n)|)$ with $F(X, Y) = dY^2 - X^2 + c$ and $G(X, Y) = 2a X - (a^2 + c)$ evaluated at the *terminal cut* $n$.
    - **No hidden assumption on $j$:** $j$ does not appear in $F$ or $G$ at all; the gcd bound holds for any block of fixed nonzero integer value $a$ regardless of $j$ (even without $j = o(n)$). Conversely, if $w$ varies unboundedly with $n$, $G$ is not fixed and (3) does not apply; and if $a = 0$ (all-zero block) with $c = 0$, $G \equiv 0$ and $\gcd(D_m, D_n) = D_m \asymp 3^m$ (explicitly flagged in line 91).
    - **Explicit check over $c$:** for every fixed $a \ne 0$ and every fixed $c \in \mathbb{Z}$, $G$ is linear in $X$ (irreducible in $\mathbb{Q}[X, Y]$) and $F((a^2+c)/(2a), Y) = dY^2 + c - ((a^2+c)/(2a))^2$ has $Y^2$-coefficient $d \ne 0$, so $G \nmid F$, hence $\gcd_{\mathbb{Q}[X, Y]}(F, G) = 1$:
      - $c = 0, a = 2$: $G = 4(X - 1)$, $F(1, Y) = dY^2 - 1 \not\equiv 0$; odd gcd divides $\gcd(P_n - 1, d 9^n - 1)$, ideal $(X - 1, dY^2 - 1)$ has codimension $2$ with quotient basis $\{1, Y\}$.
      - $c = 4, a = 2$: $G = 4(X - 2)$, $F(2, Y) = dY^2 \not\equiv 0$; ideal $(X - 2, Y^2)$ still has codimension $2$ (and directly $\gcd(D_m, D_n + 4) = \gcd(D_m, K) \mid 4\gcd(D_m, P_m) \mid 4d = O(1)$).
      - $c = -4, a = 2$: $G = 4X$, $F(0, Y) = dY^2 - 4 \not\equiv 0$; coprime, codimension $2$.
      - General fixed $c \in \mathbb{Z}$: coprime, $D_n + c > 0$ eventually, no extra hypothesis required.
    - Independent exact-rational RREF of $(dY^2 - X^2 + c, 4X - (4 + c))$ for $d = 2$, $c \in \{0, 4, -4, 7\}$, $k = 2..6$ verified codimension $C_k = 2$ and ascending-$b$ pivot weight sums $\sum b'_i \ge W - 2k$ in every case (at $k = 6$: $N = 26, W = 56, W - 2k = 44$, actual $\sum b'_i = 45$ for $c \in \{0, -4, 7\}$ and $55$ for $c = 4$).

### 2.2 Conditional `abc` joint radical and additive-shift boundary (§4)

- **Uniform moving-shift bound (4):** for fixed $b \in \mathbb{Z}_{>0}$, $X = bP_n + t_n$ with $1 + |t_n| = q^{o(1)}$, $M = |b^2 d q^2 - X^2|$, eventually $X \asymp q$ and $0 < M \le q^{1+o(1)}$ (nonzero because $d$ is nonsquare). Setting $d' = b^2 d$, $g = \gcd(X, q)$, $x = X/g$, $v = q/g$, $E = M/g^2 \in \mathbb{Z}_{>0}$, $h = \gcd(x^2, d') \mid d'$, the reduced triple from $(x^2, E, d'v^2)/h$ is positive, pairwise coprime, has $C \ge d'v^2/h \ge q^2/g^2$, and has $R \le \operatorname{rad}(3d') \min(xE, \operatorname{rad}(X)\operatorname{rad}(M))$.
  - First bound gives $q^2/g^2 \ll_\varepsilon (q^{2+o(1)}/g^3)^{1+\varepsilon} \implies g^{1+3\varepsilon} \ll_\varepsilon q^{2\varepsilon + o(1)}$, hence $\limsup (\log g / \log q) \le 2\varepsilon/(1+3\varepsilon) \to 0$, so $g = q^{o(1)}$.
  - Second bound then gives $\liminf (\log(\operatorname{rad}(X)\operatorname{rad}(M))/\log q) \ge 2/(1+\varepsilon) \to 2$. Combined with $\operatorname{rad}(X) \le X = O(q)$ and $\operatorname{rad}(M) \le M \le q^{1+o(1)}$, this forces $\operatorname{rad}(X) = q^{1+o(1)}$ and $\operatorname{rad}(M) = q^{1+o(1)}$ (and $M = q^{1+o(1)}$).
  - Prime-by-prime check confirms $S(y) \le |y|/\operatorname{rad}(|y|) \le S(y)^2$ for all $y \ne 0$, giving $S(X), S(M) = q^{o(1)}$.
- **Joint radical $\operatorname{rad}(D_m D_n) = 3^{2n+o(n)}$:**
  - Prime-by-prime identity $\operatorname{rad}(AB) = \operatorname{rad}(A)\operatorname{rad}(B)/\operatorname{rad}(\gcd(A, B))$ is exact.
  - At returns, $m/n \to 1$, so C1 gives $\operatorname{rad}(D_m) = 3^{n+o(n)}$ and $\operatorname{rad}(D_n) = 3^{n+o(n)}$, while §3 Equation (3) bounds $\operatorname{rad}(\gcd(D_m, D_n)) \le \gcd(D_m, D_n) = 3^{o(n)}$. Hence $\operatorname{rad}(D_m D_n) = 3^{2n+o(n)}$ and $S(D_m D_n) \le D_m D_n / \operatorname{rad}(D_m D_n) = 3^{o(n)}$ with unrestricted prime support.
- **Linked difference $3^{2j} D_m - D_n = w(2P_n - w)$:** for $j = o(n)$ and $1 \le w < 3^j$, $1 + |-w| \le 3^j = q_n^{o(1)}$, so (4) with $b = 2, t_n = -w$ gives $\operatorname{rad}(2P_n - w) = q_n^{1+o(1)}$, hence $\operatorname{rad}(w(2P_n - w)) = q_n^{1+o(1)}$ and $S(w(2P_n - w)) = q_n^{o(1)}$ (including $4(AP_m + 1)$).
- **Why $D_n + 4$ escapes the shifted-numerator argument:**
  - In C1 / (4), $(P_n + t)^2 + D_{n,t} = dq_n^2$ has a **square** on the left, capping its radical at $\operatorname{rad}(P_n + t) \le O(q_n^1)$ and leaving a full exponent $1$ from $C \asymp q_n^2$ to force $\operatorname{rad}(D_{n,t}) = q_n^{1+o(1)}$.
  - For the additive shift $D_n + 4$, the split $(P_n - 2)(P_n + 2) + (D_n + 4) = dq_n^2$ breaks the square into two factors with $\gcd(P_n - 2, P_n + 2) \mid 4$. Under (4), both $P_n - 2$ and $P_n + 2$ have radical $q_n^{1+o(1)}$, so $\operatorname{rad}((P_n-2)(P_n+2)/h) = q_n^{2+o(1)}$, which already saturates $C = dq_n^2/h \le dq_n^2$ in $C \le K_\varepsilon \operatorname{rad}(ABC)^{1+\varepsilon}$ and yields no positive-exponent lower bound on $\operatorname{rad}(D_n + 4)$. Completely sound.

### 2.3 Adverse controls and evidence labels (§5–§6)

- **Unconditional varying-root sieve controls (`02` and `002`):**
  - Independently computed all 10 exact cycle margins for $\theta_i \in \{1/4, 3/4\}$ and $\{1/13, 3/13, 9/13\}$: every $\{-2\alpha\theta_i\}$ misses the closed forbidden sets and $\{0, 1\}$ with minimum margin $0.032031$ ($d = 5, p = 3, i = 1$) and $0.039001$ ($d = 2, p = 3, i = 2$).
  - Checked the progression $P \equiv r \pmod B$ ($18 \mid B$, $3^{V+1} \mid B$): congruence modulo $3^{V+1}$ ensures $A_i P + A_i P' + 2w_i + 2t \equiv 2(A_i r + w_i + t) \pmod{3^{i+V+1}}$, preventing $3$-adic cancellation and yielding exact valuation $v_{i,t}$ so $3^{m - i - v_{i,t}} \mid (P - P')$ and $O_{i,v}(1)$ preimages per value $y$ in the anchor interval.
  - Checked the irrational-rotation block argument ($\gamma = 2\alpha B/F \notin \mathbb{Q}$, fixed $H$ for an $\ell/4$-net, shrinking $P/q$-window for linear error $< \ell/8$ and taking large $q$ for quadratic error $< \ell/8$): quantifier order is non-circular and yields $\gg q$ candidates.
  - Checked the square-divisor sieve: $\sum_{s \ge q^\eta} 2\lfloor Cq / s^2 \rfloor = O_C(q^{1-\eta}) = o(q)$ removes $o(q)$ candidates across all finitely many tested $(i, t, c)$ at a fixed stage, leaving $\gg q$ survivors (excluding the genuine anchor).
  - Checked the diagonalization ($k \ge 3, L = k, F = 280k!, |t|, |c| \le k, \eta = 1/k, m \ge k^2, |P/q - \alpha| < 1/k, |u_i^* - \theta_i| < 1/1000$): $|y| \asymp_{t,c} Q_i$ uniformly across the window, $[y]_T \le (\prod_{p\in T} p) S(y)^2$ holds prime by prime, and both C0 fixed-prime/size limits and C1 radical-exponent-one limits hold unconditionally (no $abc$, no Subspace Theorem), while honestly noting $R \ne dq^2$ and that the sieve does not control common moving primes across distinct values.
- **Complementary rational-rescaling control $\beta = (s/3^v)\sqrt{d}$:**
  - Verified the topological proof that the accumulation set $E$ of $\{3^k \alpha\}$ on $\mathbb{R}/\mathbb{Z}$ is infinite (finite $E$ is permuted by $\times 3$, forcing eventual $d_{k+1} = 3 d_k < \varepsilon \implies d_K = 0 \implies \alpha \in \mathbb{Q}$).
  - Verified the $\delta$-net for $\{sz\}$ with $s = 3^v + j F \in (3^v, (1+\delta)3^v)$ in both cases ($z$ irrational via Kronecker; $z = a/D$ rational with $D > F/\delta \implies D' = D/\gcd(D, F) \ge D/F > 1/\delta$).
  - Verified the exact congruence $N_i - (d Q_i^2 - (P_i^*)^2) = d \cdot 3^{2(k+i)}(s^2 - 3^{2v}) = (F Q_i) \cdot d \cdot 3^{k+i-v} \cdot ((s^2 - 3^{2v})/F)$, which holds as an exact integer multiple of $F Q_i$ once $k \ge v$ **even when $3 \mid F$**.
  - Verified that on each fixed rescaling, $ds^2$ is a fixed nonsquare at scale $3^{k+i}$, so §3's moving-prime gcd bound and quadratic splitting away from $3ds$ hold unconditionally (with §3's Subspace Theorem external input) and §4's conditional radical bounds hold under $abc$, while the coefficient changes across diagonal stages.
- **Labels and `OB-02`:**
  - Evidence boundaries (`External input` for Evertse 2011 / Schlickewei 1977; `Conditional` for rational $abc$; `Finite certificate` for bounded computations; `Open` for cofinal `1` in $\sqrt{2}, \sqrt{5}$) are strictly separated throughout.
  - Genuine window raw-band misses (`5@297:12/13`, `5@328:13/14`, `2@669:17/17`) were independently verified to have hits only at the terminal indices (`309` and `341`, both in $[4/81, 1/2]$).
  - `docs/benchmarks/occurrence-benchmarks.toml` is untouched and `OB-02` remains **Open**.

---

## 3. Independent Exact Verifier & AST Audit

Executed locally on Windows (CPython `3.13.13`, never WSL) against `scripts/phase59_w2_ex_ternary_a1c2_astra.py` (`12,340` bytes):

- **Script SHA-256:** `004aee1a2b8bf34f98a2a6ca877766c4b57d2bb9f939da48acb6fff693a96b7a` (exact match to §6).
- **Run 1 (`python -I -B scripts/phase59_w2_ex_ternary_a1c2_astra.py`):**
  - Exit code: `0`
  - Stderr: `0` bytes (empty)
  - Stdout: `1,502` bytes, SHA-256 `8b1ca555b7ec957d74221c286fd238caef78cd87450939d128dc1de224f66d6a`
- **Run 2 (`python -I -B -O scripts/phase59_w2_ex_ternary_a1c2_astra.py`):**
  - Exit code: `0`
  - Stderr: `0` bytes (empty)
  - Stdout: `1,502` bytes, SHA-256 `8b1ca555b7ec957d74221c286fd238caef78cd87450939d128dc1de224f66d6a`
- **Byte-identical stdout across `-I -B` and `-I -B -O`:** `True` (and exact match to §6's Hail and Windows digest).
- **Independent AST walk:** parsed `scripts/phase59_w2_ex_ternary_a1c2_astra.py` and verified **0 hits** for `ast.Assert`, `ast.Div` (both `/` and `/=`), `float`/`complex` constants, `Name`, `Attribute`, `alias`, `FunctionDef`, and `arg` references. All 10 embedded negative AST fixtures are rejected as reported, and every numeric count in §6 matches the raw stdout verbatim.
