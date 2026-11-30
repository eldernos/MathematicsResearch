# Independent Adversarial Cross-Provider Review: Phase 28 Track C

- **Target note:** [notes/phase28/reciprocal-stoneham-periodicity.md](../reciprocal-stoneham-periodicity.md)
- **Target script:** [scripts/phase28_reciprocal_stoneham.py](../../../scripts/phase28_reciprocal_stoneham.py)
- **Branch / worktree:** `research/phase-28-structural-exploitation`
- **Verdict:** **ACCEPT** (**0 Critical, 0 Major, 5 Minor**)

> **Evidence disclaimer:** Cross-model review is not independent human peer review. Finite computations in the audited script and in this review's independent stress tests have finite scope and do not constitute asymptotic proof.

---

## 1. Script Execution, Zero-Float Hygiene, and Verbatim Output Audit

Executed directly on Windows (no WSL) with `python -B scripts/phase28_reciprocal_stoneham.py`:

- **Exit code:** `0` (`stderr = ""`).
- **Runtime:** `5.157 s` (timed via `subprocess.run` on Windows).
- **Exact assertion counts:** `24,266` total (`local=10963`, `CRT=262`, `moving=10317`, `value=7`, `Pade=1708`, `runs=794`, `functions=215`), matching lines 345–346 of the note verbatim.
- **Independent AST and tokenizer audit:**
  - `0` `ast.Div` nodes and `0` augmented true-division nodes.
  - `0` `float` or `complex` `ast.Constant` literals.
  - `0` non-integer numeric tokens across the full `tokenize.tokenize` stream.
  - Only exact imports (`ast`, `io`, `math`, `re`, `tokenize`, `collections.Counter`, `fractions.Fraction`, `pathlib.Path`), with `math` restricted to `math.gcd` and `math.lcm`.
  - Every `**` exponent inspected across all 71 `ast.BinOp(Pow)` sites is a provably non-negative integer (hence no silent `float` coercion from negative integer exponents), and every `pow(..., -1, modulus)` call is three-argument modular inversion.
- **Verbatim output match:** Every quoted line in the note (lines 207–208, 214, 222–223, 294, 328, 338–346) matches script `stdout` character-for-character (the Reproduction block excerpts 10 representative lines from the 31 `stdout` lines, omitting the intermediate `Local c=5,6,7,9,10,15` and `CRT c=4,9,10,12,15,18` summaries).

---

## 2. Section-by-Section Adversarial Mathematical Audit

### Section C1 — Lifted Root, Exact Eventual Period, Onset, and Lean 4 Blueprint

- **Hensel lift & ring factorization (lines 11–41):** Verified. Weights $w_j = e(d_j - j)$ strictly increase with $w_{j+1} - w_j = e(c^j - 1) > 0$. Since $A_t(u) \equiv 1 + u \pmod p$ and $A_t'(u) \equiv 1 \pmod p$, Hensel lifting modulo $p^i \to p^{i+1}$ is unique and compatible across $t$, producing a unit root $r_t \equiv -1 \pmod p$ and $\lambda = r_t^{-1}$. Division by monic $u - r_t$ over the non-domain $R = \mathbb{Z}/p^t\mathbb{Z}$ gives $A_t = (1 - \lambda u) B$ with $\deg B = D_t - 1$ (valid because the leading coefficient $-\lambda$ of $1 - \lambda u$ is a unit), $B(0) = 1$, and exact descending-induction formula $[u^i] B = -\sum_{d_j > i} a_j r_t^{d_j - i} \equiv 0 \pmod{p^s}$ for $i \ge 1$. Nilpotence of $1 - B$ modulo $p^t$ yields $C = \sum_{i=0}^{\lfloor (t-1)/s \rfloor} (1 - B)^i = B^{-1} \in R[u]$, unit $K = C(r_t) \equiv 1 \pmod p$, exact geometric tail $h_n = K \lambda^n$ for all $n \ge D = \deg C$, failure at $D - 1$ when $D > 0$ (via $[u^{D-1}]((C - K)/(1 - \lambda u)) = -([u^D] C)/\lambda \ne 0$), minimal eventual period $\operatorname{ord}_R(\lambda)$, and minimal onset $N_h = \deg C$.
- **Onset bounds (lines 43–48):** Verified. Both $\lfloor (t-1)/s \rfloor (D_t - 1)$ and $\lfloor ck/(c-1) \rfloor$ hold rigorously via $c(d_j - j) - (c-1)(d_j - 1) = (d_j - 1) - c(j-1) \ge 0$ (equality iff $j = 2$), giving $N_h = c \lfloor k/(c-1) \rfloor$ when $D_t \le c + 1$ and $N_h = 2(t-1)$ for all $t \ge 1$ at $c = 2$.
  - *Constructive remark (non-defect):* Because $d_j - j = \sum_{i=0}^{j-1}(c^i - 1)$ is always divisible by $c - 1$ and $(c-1)(d_j - 1) < c(d_j - j)$ strictly for all $j \ge 3$, every surviving monomial tuple satisfies $\sum(d_{j_\ell} - j_\ell) \le (c-1)\lfloor k/(c-1) \rfloor$, so the exact identity $N_h = c \lfloor k/(c-1) \rfloor = c \lfloor (t-1)/s \rfloor$ in fact holds unconditionally for **all** $c \ge 2$, $p \mid c$, and $t \ge 1$ (confirmed computationally beyond $w_3$ for $c = 3, 4, 5$). The note's weaker general upper bound $N_h \le \lfloor ck/(c-1) \rfloor$ is completely valid.
- **Root valuation, 2-adic LTE edge cases, and composite CRT formula (lines 50–71):** Verified under adversarial edge-case testing.
  - $A_t(x) - A_t(y) = (x - y) E(x, y)$ with $E \equiv 1 \pmod p$ gives $v_p(r_t + 1) = s = e(c-1)$ for $t > s$ (even at $c = 2$, where $s = 1$).
  - For $c = 2$, $A(2) = 1 + 1 + 2 + 16 + 2^{11} + \dots \equiv 4 \pmod{16}$, so $v_2(r_t - 1) = 2$ for $t > 2$, and LTE on $r_t$ ($a = 2 \ge 2$) yields $T_2(2, t) = 2^{(t-2)_+}$.
  - For **even $c \ge 4$ at $p = 2$** ($e_2 \ge 1$, $s = e_2(c-1) \ge 3$): $v_2(r_t + 1) = s \ge 3$ forces $r_t = -1 + 2^s u$ ($u$ odd), hence $v_2(r_t - 1) = 1$ and $v_2(r_t^2 - 1) = s + 1 \ge 4 \ge 2$. For $t = 1$, $T_c(2, 1) = 1$; for $t \ge 2$, $r_t \equiv -1 \pmod 4$ forces even order, and LTE on $r_t^2$ yields $T_c(2, t) = 2^{1 + (t - s - 1)_+}$. Crucially, at local precision $u = e_2 t$ for modulo $c^t$:
    - When $e_2 = 1, t = 1$ ($c \equiv 2 \pmod 4$, e.g. $c = 6, 10, 14$), $T_c(2, 1) = 1$, but $c \ge 6$ must have an odd prime factor $p \mid c$ supplying $2^1$ to the $\mathrm{lcm}$;
    - When $e_2 t \ge 2$, $1 + (e_2(t - c + 1) - 1)_+ = \max(1, e_2(t - c + 1))$, which matches the $2$-adic part of $\mathrm{lcm}(2, c^{(t - c + 1)_+})$ for **every** even $c \ge 4$ and **every** $t \ge 1$!
  - Precision $\max(t, s + 2, 3)$ is strictly greater than $s$ (odd $p$), $2$ ($c = 2$), and $s + 1$ (even $c \ge 4$).
  - **Independent brute-force stress test:** Verified minimal period and minimal onset directly from recurrence tails (without using `finite_model`) for all local pairs $(c, p, t)$ with $c \in \{2, 3, 4, 5, 6, 8, 9, 10, 12\}$ and composite $c^t$ across $c \in \{3, 4, 5, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24\}$ including $t \in \{1, 2, 3, c-1, c, c+1\}$. Zero discrepancies.
- **Lean 4 blueprint (lines 72–104):** Checked against [NormalityChecker/ExpansionArchitecture.lean](../../../NormalityChecker/ExpansionArchitecture.lean). All cited symbols (`stonehamLag`, `stonehamLag_succ`, `recipCoeff`, `recipCoeff_succ`, `recipCoeff_modEq`, `lambertCoeffInt`) exist with matching signatures; the cutoff $d_j - j \ge j - 1$ for $j \ge 1$, the factor $B = -C(r) \cdot Q$ from division by monic $X - C(r)$, and the finite-ring nilpotence strategy require no domain hypothesis and no $p$-adic completions.

### Section C2 — Lambert Transfer, Exact Onset, Residue Orbits, and Moving Precision

- **Valuation identity $v_p(H_r + h_r) = e(r - r/q_0)$ (lines 107–119):** Verified. All $h_n$ are $p$-adic units and the exponents $r - r/q$ strictly increase with $q$, so the least admissible divisor $q_0 > 1$ with $c \nmid q_0$ determines the unique minimum valuation (and $H_r = -h_r$ as integers if none exists, e.g. $r = p^a$ for prime $c = p$, or $r = 2^a$ for $c = 2$).
- **Exact onset $N_H = 2k + 1$ ($c \ge 3$) and $N_H = 2t - 1$ modulo $c^t$ (line 123):** Verified for **both odd and even $c \ge 3$**! Because $c \ge 3 > 2$, $c \nmid 2$ holds even when $c$ is even ($c = 4, 6, 8, 10, 12, \dots$). Thus for $k = \lfloor (t-1)/e \rfloor \ge 1$, $q_0 = 2$ is admissible at $r = 2k$ with valuation $ek < t$, while $N_h \le \lfloor ck/(c-1) \rfloor \le \lfloor 3k/2 \rfloor < 2k$, so $h_{2k}$ already lies on the geometric tail while $H_{2k}$ deviates. For $r \ge 2k + 1$, $\lceil r/2 \rceil \ge k + 1$ forces $e(r - n) \ge t$ for every proper divisor $n < r$. For $k = 0$, both transient and correction vanish from $r = 1$. Modulo $c^t$, every prime $p \mid c$ has $k_p = \lfloor (e_p t - 1)/e_p \rfloor = t - 1$, giving $N_H = 2t - 1$ for all $c \ge 3$ and $t \ge 1$.
- **Exact onset for $c = 2$ (line 125):** Verified. Admissible $q_0 \ge 3$ is odd. For $k = t - 1 \ge 2$, maximizing $r = q_0 m$ subject to $(q_0 - 1) m \le k$ yields $3 \lfloor k/2 \rfloor$ (for odd $q_0 \ge 5$, $q_0 m \le k + \lfloor k/4 \rfloor < 3 \lfloor k/2 \rfloor$ for all $k \ge 6$, and direct inspection confirms $k \in \{2, 3, 4, 5\}$). Comparing with $N_h - 1 = 2k - 1$ gives $N_H = 2k$ for $k = 1$ and $k \ge 3$, $N_H = 1$ at $t = 1$, and exact cancellation modulo $8$ at $t = 3$ ($H_3 = 7 \equiv -1 \equiv -K \lambda^3 \pmod 8$, while $H_2 = -1 \not\equiv 3 = -K \lambda^2 \pmod 8$), giving the exceptional onset $N_H = 3$.
- **Subgroup orbits, CRT compatibility, and moving precision (lines 127–135):** Verified. Crucially, for even $c \ge 4$ at $p = 2$, the orbit subgroup $\langle \lambda \rangle$ is correctly identified as the union of classes $1$ and $\lambda$ modulo $2^{\min(t, s+1)}$ (not $\pm 1$, since $\lambda \equiv -1 + 2^s \not\equiv -1 \pmod{2^{s+1}}$). Generalized CRT phase compatibility $a_i \equiv a_j \pmod{\gcd(T_i, T_j)}$, limiting frequency $1/\mathrm{lcm}_i T_i$, $< 1$ window discrepancy on pure-cycle windows, and moving-precision thresholds $t(r) \le 1 + e \lfloor (c-1)r/c \rfloor$ (for $h_r$) and $t(r) \le 1 + e \lfloor (r-1)/2 \rfloor$ (for $H_r$) are all sound. (See **Minor 5** regarding floor grouping in the script.)

### Section C3 — Natural Boundary $|z| = 1$, Impossibility Results, and 116-Digit Exclusion

- **Analytic identities & Mahler input (lines 139–165):** Verified. On $|z| < 1$, $|A(z) - 1| \le |z|/(c-1) < 1$ holds for all $c \ge 2$ (including $c = b = 2$, extending Phase 27 Theorem C4.2), ensuring holomorphy of $G$ on the open unit disc and absolute Fubini rearrangement for $L(z)$. The identities $A(z_0^m) = 1 + b^m \alpha(b^m, c)$, $G(z_0^{cm}) = 1/(c b^{cm} \alpha(b^m, c))$, $C_{c,b} = L(z_0)$, and the Riccati law $G(u) = c G(u^c)/(c G(u^c) + u)$ are exact. External transcendence via Coons Appendix A Corollary A.3 is properly labeled **External input**.
- **Natural boundary $|z| = 1$ (lines 167–189):** Verified with no cancellation gap.
  - *$c \ge 3$:* Using $(1 - \rho)\rho^m / |1 - \rho^m \xi^m| \le \rho^m / (1 + \rho + \dots + \rho^{m-1}) < 1/m$ and $\sum_{n \ge 1} |g_n| \le 1/(c - 2)$, dominated convergence rigorously gives $R_q = \lim_{\rho \uparrow 1}(1 - \rho) L(\rho \xi) = -\sum_{q \mid n} b_n$ with $b_n = g_n/n - \mathbf{1}_{c \mid n} g_{n/c}/n$. Since $\tau(n) \le n$, $\sum \tau(n)|b_n| \le 2/(c - 2) < \infty$, justifying Möbius inversion $b_q = -\sum_{j \ge 1} \mu(j) R_{qj}$. For $q \equiv 1 \pmod c$, $b_q = g_q/q \ne 0$, forcing $R_q \ne 0$ for infinitely many $q$. Inclusion–exclusion gives $\delta \varphi(q) + O(2^{\omega(q)})$ primitive $q$-th roots per arc of length $\delta$, and $\varphi(q)/2^{\omega(q)} = \prod_{p^a \parallel q} p^{a-1}(p-1)/2 \to \infty$, proving density of singularities on $|z| = 1$.
  - *$c = 2$:* With $a_n = (-1)^n g_n$, all $d_j = 2^j - 1$ are odd, giving renewal coefficients $0 < a_n \le 1$, $(1 - \rho) \sum a_n \rho^n \to 0$ (since $\sum 2^{-j} d_j = \infty$), and the positive-numerator representation $-L(-z) = \sum_{n \ge 1} a_n z^n / (1 - z^{2n})$. At any primitive root $\xi$ of **odd** order $q$, $q \nmid n \implies q \nmid 2n$, so $|1 - \rho^{2n} \xi^{2n}|$ stays uniformly bounded away from $0$ on $q \nmid n$ (eliminating the $q \nmid n$ sum after multiplying by $1 - \rho$), while every $q \mid n$ term is strictly positive real with the $n = q$ term alone contributing $a_q/(2q) > 0$. This proves a dense set of singularities on $|z| = 1$ with zero cancellation risk.
  - Algebraic transcendence over $\mathbb{C}(z)$ and radius $1/c$ for $L(cx)$ follow cleanly via the analytic implicit function theorem.
- **Irrationality barriers & Mahler impossibility (lines 190–200):** Verified.
  - $p$-adic non-convergence: for $p \mid b$, $p \nmid c$, one indeed has $p^{v_p(M)} \ge p^{c-1} > c$ in **every** case (checked at the tight boundaries $c = 2, p \ge 3$ and $c = 3, p \ge 2$), forcing $v_p(H_r) - r v_p(M) \to -\infty$.
  - Scaled tails $E_n$: $H_{n+1} = M E_n - E_{n+1}$ gives exact $\limsup |E_n|^{1/n} = c > 1$.
  - Normalized $k$-Mahler impossibility for $F(x) = L(cx)$: residue-class splitting modulo $k^j$ validly shifts any linear equation to earliest index $0$, and meromorphic continuation across $|x| = 1/c < (1/c)^{1/k}$ via the analytic implicit function theorem on the squarefree factor over $\mathcal{M}(\{|x| < (1/c)^{1/k}\})$ validly refutes both linear and algebraic $k$-Mahler equations for $F(x)$, while explicitly and honestly leaving unscaled $L(z)$ open.
  - Rational-value counterexample $H'_r = H_r + c^r d_r$: $0 < C_{c,b} < 1$ holds for all $b, c \ge 2$ (even $b = c = 2$, where $\sum_{2 \nmid m} 2^{-m} = 2/3 < 1$). See **Minor 4** for a slight wording precision on the growth constant and $c = 2, t = 3$ minimal onset.
- **116-digit denominator exclusion, radial limits, and Padé checks (lines 202–226):**
  - Tail bound $|C_{3,2} - S_N| \le 1/(3 \cdot 4^N)$ follows rigorously from the kernel-verified `abs_lambertCoeff_le` ($|c_r| \le 1$ at $c = 3$).
  - `interval_rational(lo, hi)` is proved exact for any positive rational interval $[lo, hi]$, and was independently cross-verified via direct continued-fraction expansions of `lo` and `hi` (`common = 221`, minimum reduced denominator has exactly `116` decimal digits: `29787993949314621104959098188922677805948995463094208369038860207461225404092861326751481761798742861668624068156189`).
  - Independent positive grouped-series enclosure (`group_lo`, `group_hi`) is rigorously justified ($3/2$ geometric tail factor for $A(4^{-m})$ and $1/(6 \cdot 4^{100})$ outer tail) and agrees with the Lambert enclosure to 40 decimal digits.
  - Radial-limit tail bound $\frac{4}{3(n+1)}(1 - \sum_{r=1}^n |g_r|)$ is rigorous; shifted Hankel divisibility $p^{t(m-1)} \mid \det(H_{s_0 + i + j})$, infinite Hankel rank, and exact Padé linear-system checks (`j = 1` singular because $H_0 = 0$; `j = 2..16` nonsingular) are all verified.

### Section C4 — Improved Run Bound $N/2 + O((\log N)^2)$ for $1/\alpha(2, 3)$

Audited step by step with maximum scrutiny. **The core theorem and proof are completely sound and remarkably clean.**

- **Mechanism for beating $\mu = 3$ and GF-61's $(3/2) N$:** GF-61 bounded runs at $N \in [2 \cdot 3^k - 5, 6 \cdot 3^k - 6]$ solely by prefix separation at $k + 1$, incurring denominator $Q_{k+1} \approx 2^{3m}$ which is $2^{(3/2) N}$ at the left edge $N \approx 2m$. C4 retains the $(k+1)$-th Stoneham term explicitly inside $Q_k \alpha = P_k + \frac{1}{3 \cdot 2^{2m}} + E$ ($m = 3^k$, $0 < E < \frac{2}{9} 2^{-8m}$). Clearing $3^v Q_k \alpha$ against $d = a - 2^N y_j$ ($y_j = y/3^j$, $v = (j-k)_+$, $j' = \min(j, k) + 1$) produces the **exact algebraic identity**:
  $$3^v(P_k + E) d = I + 2^{s-5} y_{j'} + 3^v a E, \qquad I = 3^v a P_k - 3^{k+v-j} 2^{N+m} \in \mathbb{Z}, \qquad s = N + 5 - 2m.$$
  Every exponent and integer integrality check ($v \ge 0$, $k + v - j = (k - j)_+ \ge 0$, $j' = j + 1 - v \ge 1$) was independently derived and verified. Because the reduction costs factor $Q_k \approx 2^m$ while dropping $N$ to $s \approx N - 2m$, the exponent satisfies $m + \frac{1}{2}(N - 2m) = \frac{1}{2} N$ across the bulk of the shell, meeting prefix separation at $k + 1$ ($3m = N/2 + (\Delta + 5)/2$) right where the perturbation $2^{N - 8m} = 2^{-s/2 - (3/2)\Delta + O(J)}$ hits $2^{-s/2}$.
- **Inequality-by-inequality verification:**
  - Prefix separation (lines 240–247): $1 < y < 24$, $0 < \tau_k < 2/(3^{k+1} 2^{3^{k+1}})$, $3^j P_k |2^N y_j - 2^N Q_k/(3^j P_k)| = 2^N Q_k \tau_k / \alpha < 16 \cdot 2^{N - 2 \cdot 3^k} \le 1/2$ for $N \le 2 \cdot 3^k - 5$, yielding $\delta_j(N) > 2^{-3^k - 2(j+k) - 1}$. Exact.
  - Reduction bounds (lines 251–264): $4(s+1) \le 3(N+1)$ holds for all $N \ge 32$ since $3(N+1) - 4(s+1) = 6m - s - 16 \ge 2m - 15 \ge 3$; $\|2^{s-5} y_{j'}\| \ge 2^{-5} \delta_{j'}(s)$ holds via $\|32x\| \le 32\|x\|$; $3^v(P_k + E) < 3^{\max(j,k)} 2^m \le 2^{m + 2J}$; $|a| < 25 \cdot 2^N$ and $\frac{50}{9} < 8 = 2^3$ give $3^v |a| E < 2^{3 + 2J + N - 8m}$. Exact.
  - Uniform induction (lines 266–278): $J = 1 + \max\{k \ge 0 : 2 \cdot 3^k \le N_* + 5\}$ is fixed independently of $(N, j)$ for fixed $N_* \ge 32$; base case $0 \le N < 32$ via $k = 3$ gives $34 + 2j \le 40(J+1) \le N/2 + F(N)$; induction step satisfies $0 \le s < N$, $0 \le j' \le J$, $\ell(s) \le \ell(N) - 1$, $F(N) - F(s) \ge 40(J+1)$, and both branches ($\Delta \le F(s) + 4J + 10$ via prefix $k+1$, and $\Delta > F(s) + 4J + 10$ via $(3/2)\Delta > F(s) + 2J + 4$ and $m + s/2 = (N+5)/2$) close with generous margin. Independently stress-tested exhaustively across all $0 \le N \le N_* \le 10,000$.
  - Base-2 run deduction, transition count, and discrepancy gap (lines 279–285): In base $2$, both $0$-runs and $1$-runs of length $L$ after $N$ satisfy $\delta_0(N) = \|2^N y\| \le 2^{-L}$ with zero missing carry factor; $t_{i+1} \le (3/2) t_i + O((\log(t_i + 2))^2)$ yields $\chi_N(y; 2) \ge (1/\log_2(3/2) - o(1))\log_2 N$; circular distance $\|2x - x\| = \min(x, 1-x) \ge 1/4$ on $[1/4, 3/4)$ plus circular-complement symmetry rigorously yields $1 - D_N(y; 2) \gg (\log N)/N$.
  - See **Minor 1** (dense-prefix scaled numerator residue mod 3 on line 289) and **Minor 3** (two minor phrasing shorthands on lines 240 and 279).

### Section C5 — ST-11 Rational-Function Valuation, Cofactor Obstruction, and Run Bound

- **Protected-prime valuation formula (lines 301–309):** Verified. For $p \mid bc$, $\gcd(U_K, bc) = 1$ and $v_p(V_K) \to \infty$ give $v_p(P^h(U_K, V_K)) = (d - a) v_p(V_K) + v_p(p_a)$ and $v_p(Q^h(U_K, V_K)) = (d - d_Q) v_p(V_K) + v_p(q_{d_Q})$ for all large $K$, yielding
  $$v_p(v_K) = \max\big(0, (a - d_Q) v_p(V_K) + v_p(q_{d_Q}) - v_p(p_a)\big)$$
  for all three regimes $a < d_Q$, $a = d_Q$, $a > d_Q$ (independently tested on non-monic rational functions with nontrivial $v_p(p_a), v_p(q_{d_Q})$ and $\gcd(b, c) > 1$).
- **Prime-to-$bc$ cofactor $\asymp V_K^{d_Q}$ (line 311):** Verified. $|Q^h(U_K, V_K)| \asymp V_K^d$ (using $Q(\alpha) \ne 0$), its $bc$-part has size $\asymp V_K^{d - d_Q}$, and homogenized Bézout identities in both affine charts $Y = 1$ and $X = 1$ bound $\gcd(P^h(U_K, V_K), Q^h(U_K, V_K))$ by a fixed nonzero integer $M_1 M_2$.
- **Restricted-denominator run bound $L \le \frac{cd}{c-d} N + O(\log(N + 2))$ for $d < c$, $d_Q \ge 1$ (lines 313–320):** Verified. Every prime of $B$ divides $bc$, so $(B-1)B^N$ has prime-to-$bc$ part $\le B-1$, which is eventually strictly smaller than the prime-to-$bc$ cofactor $\asymp V_K^{d_Q}$ of $v_K$, forcing $w \ne R(U_K/V_K)$. The threshold $(c-d)c^K \log b - (d-1)K \log c \ge N \log B + C$, Lipschitz + Stoneham tail bound, rational separation, and minimality of $K$ all check out exactly.
- **ST-11 obstruction & finite certificate (lines 321–331):** Accurate and properly scoped against `ST-11` in `docs/registry/ST.toml`. See **Minor 2** regarding external-input attribution for transcendence of $\alpha$ on lines 301 and 323.

---

## 3. Classified Findings

### Critical Findings
None.

### Major Findings
None.

### Minor Findings

1. **[Minor — C4, line 289] Missing unit factor $8 \equiv -1 \pmod 3$ in dense-prefix scaled numerator residue:**
   Line 289 states *"shifting the prefix through degree $n \ge 1$ by $2^{6n}$ leaves exact reduced denominator $3^{n-1}$, since the scaled integer numerator before cancellation is $h_n \equiv (-1)^n \pmod 3$."* Because $2^{6n} \cdot 24 \sum_{r=0}^n h_r / 192^r = 8 (\sum_{r=0}^n h_r 192^{n-r}) / 3^{n-1}$, the scaled integer numerator is $8 J'_n \equiv 8 h_n \equiv (-1)^{n+1} \pmod 3$ rather than $h_n \equiv (-1)^n \pmod 3$ (the factor $8$ is a unit mod $3$, so the reduced denominator $3^{n-1}$ and every subsequent statement are unaffected).
2. **[Minor — C5, lines 301 and 323] Implicit External-input dependency for transcendence of $\alpha$:**
   Lines 301 (*"By transcendence $Q(\alpha) \ne 0$"*) and 323 (*"using transcendence forces a polynomial identity"*) appear under `**Paper proof.**` headings without noting that transcendence of $\alpha(b, c)$ for arbitrary degree $d \ge c$ comes from the **External input** in C3 (Coons / Mahler, or Roth for $c \ge 3$). For the restricted-denominator run bound $d < c$ (lines 313–320), elementary Liouville already gives $Q(\alpha) \ne 0$ without transcendence. Adding a brief parenthetical reference to C3's external input would keep evidence attribution completely transparent.
3. **[Minor — C4, lines 240 and 279] Two small wording/boundary shorthands:**
   - Line 240: *"since the denominator retains the odd factor $P_k$"* is shorthand for *"retains the factor $P_k > 1$ coprime to $6$"* (since $Q_k = 3^k 2^{3^k}$ carries powers of both $2$ and $3$, though $\gcd(P_k, 6) = 1$ and $P_k > 1$ for $k \ge 2$ were already established two sentences earlier).
   - Line 279: *"Taking $N_* = N$ and $j = 0$"* should strictly read $N_* = \max(N, 32)$ to cover $1 \le N < 32$ under the $N_* \ge 32$ hypothesis of line 268.
4. **[Minor — C3, line 200] Prefactor wording in the rational-value counterexample:**
   Line 200 writes of $H'_r = H_r + c^r d_r$: *"The modification obeys the same exponential coefficient growth bound from above."* Strictly it preserves the exponential growth rate $O(c^r)$ (or $O(r 2^r)$ at $c = 2$), i.e., $\limsup |H'_r|^{1/r} \le c$, with a larger constant prefactor ($B - 1 + \frac{1}{c-2}$ instead of $\frac{1}{c-2}$). Also, at $c = 2, t = 3$, the geometric tail still holds from $r = N_H = 3$ onward as stated, though modifying $H_2$ by $4 d_2$ could shift the *minimal* onset earlier if $d_2$ is odd (for $c \ge 3$ and all $t \ge 1$, even the minimal onset $2t - 1$ is strictly preserved).
5. **[Minor — Script lines 284, 289 vs Note line 135; Reproduction block lines 337–347]:**
   In `scripts/phase28_reciprocal_stoneham.py`, line 289 evaluates `1 + valuation(c, p) * (r - 1) // 2` ($= 1 + \lfloor e(r-1)/2 \rfloor$) rather than the note's $1 + e \lfloor (r-1)/2 \rfloor$ (and similarly line 284 uses `1 + (r * e * (c - 1)) // c`). When $e \ge 2$ and $r$ is even, the script checks a strictly *higher* precision $t$ that still satisfies $N_H(c, p, t) \le r$ (verified by assertion on line 293). Separately, the Reproduction block excerpts 10 of the 31 `stdout` lines (every reproduced line matches verbatim); noting that it is an excerpt would eliminate any ambiguity for readers diffing `stdout`.

---

## 4. Verdict

**ACCEPT.** All main theorems and proofs across Sections C1–C5 (including the exact local/CRT periods and onsets for odd/even/composite $c$, the $c = 2$ and $c \ge 3$ natural-boundary proofs, the 116-digit denominator exclusion for $C_{3,2}$, the sharpened $N/2 + O((\log N)^2)$ binary run bound for $1/\alpha(2, 3)$, and the ST-11 rational-function valuation and cofactor obstruction) are mathematically sound and rigorously supported by the zero-float exact verification script (`24,266` checks, exit code `0`). Only five non-blocking minor wording/attribution items are recorded above for optional polish. Cross-model review is not independent human peer review.
