# Phase 60 Wave II · R2-Ex-TernaryCD-Neon Cross-Provider Skeptical Review

- **Reviewer lane:** `R2-Ex-TernaryCD-Neon` (cross-provider skeptical audit; Gemini 4 Neon, high reasoning effort)
- **Audited files (read-only):**
  - `notes/phase60/w2-ex-ternary-cd-sol.md` (21,323 bytes, pure LF, SHA-256 `78a92383974a063a528e56e19419b5ddf812741549af1f6a0681af5099445abd`)
  - `scripts/phase60_w2_ex_ternary_cd_sol.py` (15,143 bytes, pure LF, SHA-256 `e88e2a5d1bab9e16c6a78e5511b7517d0743b6d895ed3dc55795ff226844d020`)
- **Base repository state checked:** HEAD `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` (descending from verified Phase 59 mathematics at `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`); all 9 relative links in the note resolve to existing workspace files.
- **Peer-review disclaimer:** **Cross-provider AI review is not independent human peer review.**
- **Verdict:** **`Accept with minor fixes`** (0 Critical, 0 Major, 2 Minor, 5 Nit).

---

## 0. Executive Verdict & Finding Summary

All core mathematical proofs in `notes/phase60/w2-ex-ternary-cd-sol.md` (§§1–4) are **mathematically sound and independently verified**, and `scripts/phase60_w2_ex_ternary_cd_sol.py` passes independent replay in both normal and `-O` modes with exact SHA-256 parity and a clean independent AST audit. In particular:

1. The three-variable lift nonvanishing theorem (§2) genuinely eliminates **every** exceptional surface $H(X_n, Q, w) = 0$ on compact proportional-gap subintervals $\theta_n = (n-m)/n \in [\varepsilon, 1-\varepsilon] \subset (0, 1)$, including all rational $\theta$ and weight ties, via an airtight common-coordinate filtration comparison and Galois-conjugation derivation argument.
2. The uniform $3^{o(n)}$ two-cut gcd bound (§3) rigorously covers all four norm combinations $(F_m, F_n)$, $(D_m, D_n)$, $(F_m, D_n)$, and $(D_m, F_n)$, as well as the exact same-cut dichotomy ($\gcd(F_n, D_n) = F_n$ on carry $0$, $= g_n = 3^{o(n)}$ on carry $1$, exact from $n = 0$).
3. The carry-transducer argument (§4) genuinely rules out simultaneous eventual omission of **every** shared trit $d \in \{0, 1, 2\}$ in $(x, 2x)$ for every irrational $x$ (adding $d = 0, 2$ to Phase 56's $d = 1$ result), and gives the exact two-run $o(n)$ jointly digit-free window bound for algebraic irrational $x$ under Evertse's prime-power approximation theorem (`External input`).
4. The `{02, 002}` irrational symbolic control (§4) is genuinely irrational for non-eventually-periodic block choices, covers every cut $n \ge 0$ in its four refined intervals, strictly avoids the entire $>30.352\%$ continuum target $A \cup W_{\mathrm{even}} \cup N$ for all $Q \ge 3^{12}$, and caps consecutive odd-wide runs at length $\le 2$.

No Critical or Major defects were found. Two Minor expository/evidence-label fixes (requiring no mathematical or verifier changes) and five Nits are catalogued below.

| ID | Severity | Location | Summary |
| :--- | :--- | :--- | :--- |
| **M1** | **Minor** | `w2-ex-ternary-cd-sol.md` L5 | Abstract para 2 opens with `**Paper proof.**`, but its third sentence asserts the $o(n)$ jointly digit-free window bound using restricted-denominator approximation (`External input`, properly separated in §4 L84). Tag the `External input` dependency explicitly in L5. |
| **M2** | **Minor** | `w2-ex-ternary-cd-sol.md` L82 | L82 states *"The affine branch at phase $1$ uses the left limit,"* omitting that phase $1/2$ in the $d = 0$ case **also** uses the left limit (of the carry-$0$ cell $(1, 2, 0)$ just below $1/2$; at exact $u = 1/2$, $c = 1$ and $(a, b) = (1, 0)$ belongs to the $d = 2$ right-limit loop). |
| **N1** | **Nit** | `w2-ex-ternary-cd-sol.md` L37, L73 | Minor expository polish in §§2–3: note $\deg H \ge 1 \implies 1, Y \in R_k$; index $\theta_{m,n}$ before extracting strictly increasing $n$; note $k \ge 2 \implies L_k \ge 2$ so any bounded-$\|\mathbf{z}_{\mathrm{prim}}\|_\infty$ subsequence trivially lies in finitely many proper hyperplanes. |
| **N2** | **Nit** | `w2-ex-ternary-cd-sol.md` L5, L111 | Full-alphabet recurrence of $\varphi$ is clearly kept `Open` with zero benchmark changes; explicitly citing `EOP-13`, `EOP-14`, and noting `OB-02` remains `Open` would tighten benchmark traceability. |
| **N3** | **Nit** | `phase60_w2_ex_ternary_cd_sol.py` L317–325; note L115 | `check_lift_algebra()` verifies codimension $4k$ on the homogeneous top forms `(norm_s, shift_s)` and `(norm_p, shift_p)` for $2 \le k \le 8$, relying on §3's (valid) descending-degree lift for the $c = 1$ inhomogeneous cross-norm spans. Independent replay confirmed exact codimension $4k$ on both $c = 1$ inhomogeneous cross-norm spans ($2 \le k \le 7$); note L115's *"both degree filtrations"* is clearer as *"both homogeneous top-form ideal filtrations"*. |
| **N4** | **Nit** | `phase60_w2_ex_ternary_cd_sol.py` L16–17, L25–32 | `SQRT5` relies on `isqrt(5 * 10**24)` without an explicit `check(ROOT**2 < 5*SCALE**2 < (ROOT+1)**2)` (strict inequality holds since $v_5(5\cdot 10^{24}) = 25$ is odd), and `audit()` does not check `ast.Pow` for negative exponents or whitelist imports (independent AST audit confirmed zero negative powers and only approved stdlib imports). |
| **N5** | **Nit** | `w2-ex-ternary-cd-sol.md` L97 | Clarify that an initial `002` block starting at cut $n = 0$ produces a single initial wide hit in $I/9$ before $I/3$, while every subsequent `002` block produces the pair `(2+I/9)/3 -> I/9` separated from the next pair by `I/3` (so consecutive odd-wide runs have length $\le 2$ everywhere). |

---

## 1. Audit Target 1 — Same-Cut Dichotomy, 3-Variable Lift Nonvanishing, and Uniform Two-Cut GCD Bound (§§1–3)

### 1.1 Section 1: Same-Cut Paired-Norm Dichotomy & Adjacent Coprimality — **PASS**

- **Exact identities (all $n \ge 0$):** With $Q_n = 3^n$, $P_n = \lfloor Q_n \varphi \rfloor$, $S_n = \lfloor Q_n \sqrt{5} \rfloor$, $u_n = \{Q_n \varphi\} \in (0, 1)$, and $c_n = \lfloor 2 u_n \rfloor \in \{0, 1\}$, we independently verified:
  - $S_n = 2P_n - Q_n + c_n$ and $v_n = \{Q_n \sqrt{5}\} = 2u_n - c_n$.
  - $F_n = Q_n^2 + P_n Q_n - P_n^2 = \sqrt{5} Q_n u_n - u_n^2 > 0$ for all $n \ge 0$ (including $n = 0$: $Q_0=1, P_0=1, S_0=2, c_0=1, F_0=1, D_0=1, M_0=3$).
  - $D_n = 5Q_n^2 - S_n^2 = 4 F_n - c_n(4P_n - 2Q_n + c_n)$, so $D_n = 4F_n$ when $c_n = 0$ and $D_n = 4F_n - M_n$ when $c_n = 1$, where $M_n = 4P_n - 2Q_n + 1 > 0$ is odd.
  - $16 F_n + (M_n - 1)^2 = 20 Q_n^2 \implies 16 F_n + M_n(M_n - 2) = 20 Q_n^2 - 1$. Oddness of $M_n$ gives exact equality $g_n := \gcd(F_n, M_n) = \gcd(M_n, 20Q_n^2 - 1)$ for every $n \ge 0$.
  - Coprimality to $30$: $20Q_n^2 - 1$ is odd, $\equiv -1 \pmod 5$, and $\equiv -1 \pmod 3$ for $n \ge 1$ while $20Q_0^2 - 1 = 19 \equiv 1 \pmod 3$ at $n = 0$. Thus $\gcd(g_n, 30) = 1$ for all $n \ge 0$.
  - On $M = 0$, $F((2Y-1)/4, Y) = (20Y^2 - 1)/16 \not\equiv 0$, and $M$ is linear (irreducible), so $(F, M)$ and $(M, 20Y^2 - 1)$ are fixed coprime pairs in $\mathbb{Q}[X, Y]$. Phase 59 §3 (audited valid by Track D §1) immediately gives $g_n = 3^{o(n)}$ regardless of carry, hence the exact same-cut dichotomy:
    $$\gcd(F_n, D_n) = \begin{cases} F_n = 3^{n + o(n)} & \text{if } c_n = 0, \\ g_n = 3^{o(n)} & \text{if } c_n = 1, \end{cases}$$
    where $F_n = \sqrt{5} Q_n u_n - u_n^2 = 3^{n + o(n)}$ uses $0 < u_n < 1$ and $u_n > Q_n^{-\delta}$ eventually for every $\delta > 0$ (from Evertse's prime-power restricted-denominator bound, `External input`).
- **Block transport & adjacent $2\,0^*\,2$ coprimality:** For a length-$h$ block of value $a$ ($B = 3^h$), $M_{n+h} = B M_n + (4a + 1 - B)$ and $20 Q_{n+h}^2 - 1 = B^2(20 Q_n^2 - 1) + (B^2 - 1)$, giving $\gcd(g_n, g_{n+h}) \mid \gcd(4a + 1 - B, B^2 - 1)$. Under $1$-omission, $c_n = 1 \iff$ the next trit is $2$; between adjacent carry-one cuts, $a = 2b$ and $B = 3b$ with $b = 3^{h-1}$, so a common divisor $d$ divides $5b + 1$ and $9b^2 - 1$, hence divides $25(9b^2 - 1) = 9(5b)^2 - 25 \equiv -16 \pmod d$; oddness forces $d = 1$.

### 1.2 Section 2: Exceptional-Surface Elimination on the 3-Variable Lift — **PASS**

We checked every step of the proof that for $\alpha \in \{\varphi, \sqrt{5}\}$, $X_j = \lfloor 3^j \alpha \rfloor$, $Q = 3^n$, $A = 3^{n-m}$, $w = X_n - A X_m$, and $\theta_n = (n-m)/n$ restricted to a compact subinterval $[\varepsilon, 1-\varepsilon] \subset (0, 1)$, every nonzero $H \in \mathbb{Q}[X, Y, W]$ has only finitely many zeros at $(X_n, Q, w)$:

1. **Compactness & minimal evaluation rank:** Since $\theta_n \in [\varepsilon, 1-\varepsilon] \subset (0, 1)$ forces $1 \le m \le n - 1$, each $n$ admits finitely many $m$, so infinitely many zero pairs have $n \to \infty$. Passing to a subsequence with strictly increasing $n$ and $\theta_n \to \theta \in [\varepsilon, 1-\varepsilon]$, and fixing $k \ge \deg H$ ($\deg H \ge 1$ since a nonzero constant has no zeros), choose an infinite subsequence $S^*$ minimizing $N = \dim_{\mathbb{Q}}(R_k / K)$ where $K = K(S^*) \subset R_k$ is the common vanishing subspace. Since $H \in K \setminus \{0\}$ and $1, Y$ remain linearly independent at unbounded $Q = 3^n$, we have $K \ne \{0\}$ and $N = \dim(R_k / K) \ge 2$.
2. **Adapted bases and common coordinates:**
   - At $\infty$: $(E, Y, W)$ with $E = X - \alpha Y \in (-1, 0)$, $|Y|_\infty = Q$, $0 \le W = w < A = Q^{\theta_n}$, giving $|E^a Y^b W^c|_\infty \le Q^{b + \theta_n c} = Q^{b + \theta c + c(\theta_n - \theta)}$ (weights $0, 1, \theta$).
   - At $3$: $(U, Y, W)$ with $U = X - W = A X_m$, $|U|_3 \le A^{-1} = Q^{-\theta_n}$, $|Y|_3 = Q^{-1}$, $|W|_3 \le 1$, giving $|U^p Y^q W^r|_3 \le Q^{-(\theta_n p + q)} = Q^{-(\theta p + q) - p(\theta_n - \theta)}$ (weights $\theta, 1, 0$).
   - Common coordinates over $\mathbb{Q}(\sqrt{5})$: $E = X - \alpha Y$, $Y = Y$, $V = X - W - \alpha Y = E - W = U - \alpha Y$, assigning $E^a Y^b V^c$ weight $b + \theta c$.
   - **Independent verification of filtration equality (for ALL $\theta \in (0, 1)$, rational or irrational):**
     - Since $V = E - W$ and $W = E - V$, expanding $E^a Y^b V^c = \sum_{j=0}^c \binom{c}{j}(-1)^j E^{a+c-j} Y^b W^j$ has unique maximum-$\infty$-weight term $(-1)^c E^a Y^b W^c$ (using $\theta > 0$), and the inverse expansion $E^a Y^b W^c = E^a Y^b(E-V)^c$ never increases weight. Hence $F^\infty_{\le \lambda} = R_{\le \lambda}$ identically for every $\lambda \in \mathbb{R}$.
     - Since $E = W + U - \alpha Y$, $V = U - \alpha Y$ and conversely $U = V + \alpha Y$, $W = E - V$, expanding $E^a Y^b V^c = (W + U - \alpha Y)^a Y^b (U - \alpha Y)^c$ has unique minimum-$3$-weight term $U^c Y^b W^a$ of weight $b + \theta c$ (using BOTH $0 < \theta$ and $\theta < 1$), and $U^p Y^q W^r = (V + \alpha Y)^p Y^q (E - V)^r$ never decreases weight below $\theta p + q$. Hence $F^{(3)}_{> \lambda} = R_{> \lambda}$ identically for every $\lambda \in \mathbb{R}$.
     - By flat base change $\mathbb{Q} \hookrightarrow \mathbb{Q}(\sqrt{5})$, the ascending pivot weights of $K$ in the rational $(U, Y, W)$-basis coincide with those of $K_{\mathbb{Q}(\sqrt{5})}$ in $(E, Y, V)$.
3. **Nonnegativity $\Delta \ge 0$ and grading criterion (handling all weight ties):**
   - For any weight cut $\lambda$, the number of descending $\infty$-pivots of weight $> \lambda$ is $\dim K - \dim(K \cap R_{\le \lambda})$, independent of tie-breaking, and the number of ascending $3$-pivots of weight $> \lambda$ is $\dim(K \cap R_{> \lambda})$, independent of tie-breaking.
   - Because $R_{\le \lambda} \cap R_{> \lambda} = \{0\}$, Abel summation across consecutive distinct weight grades $\lambda_0 < \lambda_1 < \dots < \lambda_s$ yields
     $$\Delta = S_\infty(K) - S_3(K) = \sum_{r=0}^{s-1} (\lambda_{r+1} - \lambda_r)\bigl(\dim K - \dim(K \cap R_{\le \lambda_r}) - \dim(K \cap R_{> \lambda_r})\bigr) \ge 0,$$
     with equality $\Delta = 0$ if and only if $K_{\mathbb{Q}(\sqrt{5})} = (K_{\mathbb{Q}(\sqrt{5})} \cap R_{\le \lambda_r}) \oplus (K_{\mathbb{Q}(\sqrt{5})} \cap R_{> \lambda_r})$ for every $r$, which holds if and only if $K_{\mathbb{Q}(\sqrt{5})}$ splits into its weight grades $K_{\mathbb{Q}(\sqrt{5})} = \bigoplus_i (K_{\mathbb{Q}(\sqrt{5})} \cap G_{\lambda_i})$.
4. **Strictness $\Delta > 0$ via Galois conjugation:**
   - Let $\sigma \in \operatorname{Gal}(\mathbb{Q}(\sqrt{5})/\mathbb{Q})$ send $\alpha \mapsto \alpha'$ with $\gamma = \alpha' - \alpha \ne 0$ ($-\sqrt{5}$ for $\varphi$, $-2\sqrt{5}$ for $\sqrt{5}$). Since $K$ is defined over $\mathbb{Q}$ in $(X, Y, W)$, and $X = E + \alpha Y$, $W = E - V$, applying $\sigma$ to the coefficients in $(E, Y, V)$ sends $P(E + \alpha Y, Y, E - V)$ to $P(E + \alpha' Y, Y, E - V) = P((E+\gamma Y) + \alpha Y, Y, (E+\gamma Y) - (V+\gamma Y))$. Hence $K_{\mathbb{Q}(\sqrt{5})}^\sigma = T_\gamma(K_{\mathbb{Q}(\sqrt{5})})$ where $T_\gamma(f)(E, Y, V) = f(E+\gamma Y, Y, V+\gamma Y)$ preserves total degree $\le k$.
   - If $K' := K_{\mathbb{Q}(\sqrt{5})}$ were weight-graded, then $(K')^\sigma = T_\gamma(K')$ would also be weight-graded. Because $1 - \theta > 0$, $T_\gamma$ acts on each weight grade $G_\lambda$ as $T_\gamma(f) \in f + R_{> \lambda}$. Extracting the weight-$\lambda$ homogeneous component of $T_\gamma(f) \in (K')^\sigma$ gives $f \in (K')^\sigma \cap G_\lambda$, so $K' \subseteq (K')^\sigma$, and equal dimensions force $T_\gamma(K') = K'$.
   - Iterating $T_\gamma^m = T_{m\gamma}$ for $m = 0, \dots, k$ (distinct scalars since $\gamma \ne 0$) and applying Vandermonde interpolation to the polynomial Taylor expansion $T_t = \sum_{r=0}^k \frac{t^r}{r!}(Y(\partial_E + \partial_V))^r$ yields invariance of $K'$ under $Y(\partial_E + \partial_V)$.
   - On $G_\lambda$, $Y\partial_E$ raises weight by $1$ and $Y\partial_V$ raises weight by $1 - \theta$; since $\theta \in (0, 1)$, $1 \ne 1 - \theta$, so gradedness forces invariance of $K'$ under $Y\partial_E$ and $Y\partial_V$ **separately** (both preserving total degree $\le k$).
   - Picking a nonzero term $p_{a,c}(Y) E^a V^c$ of a nonzero $f \in K'$ with maximal $a + c$, applying $(Y\partial_E)^a(Y\partial_V)^c = Y^{a+c}\partial_E^a\partial_V^c$ produces the nonzero univariate polynomial $a!\,c!\,Y^{a+c}p_{a,c}(Y) \in K' \cap \mathbb{Q}(\sqrt{5})[Y]$, impossible because every element of $K'$ vanishes at infinitely many distinct $Q = 3^n$. Hence $\Delta > 0$.
   - **Independent computational spot-check:** Using exact arithmetic in $\mathbb{Q}(\sqrt{5})$, we verified $S_\infty(K) = S_{\text{common,desc}}(K)$, $S_3(K) = S_{\text{common,asc}}(K)$, and $\Delta > 0$ on surfaces including $W=0$, $X-W=0$, $(13W+1)^2-Y=0$, $5Y^2-X^2=0$, $W(2X-W)=0$, and the degree-3 ideal $(N, G)$ at rational slopes $\theta = 1/2, 1/3$, while verifying $\Delta = 0$ ($\dim K = 5$, $S_\infty = S_3 = 5/2$) for the full vanishing space of the rational resonant control $\alpha = 14/13$ at $n = 6r, m = 3r, \theta = 1/2$ (explaining sharply why $\gamma \ne 0$ is necessary).
5. **Subspace Theorem closure:**
   - Choosing an integer polynomial basis $B_1, \dots, B_N$ of $R_k / K$ with $B_1 = 1$ yields primitive $\mathbf{z} \in \mathbb{Z}^N$ with $Q \ll \|\mathbf{z}\|_\infty \ll_k Q^k$ (so $\|\mathbf{z}\|_\infty \to \infty$).
   - Deleting the descending $\infty$-pivots leaves $N$ complementary $(E, Y, W)$-monomials forming a basis of $(R_k/K)\otimes\mathbb{Q}(\sqrt{5})$; expressing them in $\{B_l\}$ mod $K_{\mathbb{Q}(\sqrt{5})}$ gives $N$ independent algebraic linear forms $L_{j, \infty}$ evaluating on $S^*$ to the complementary monomials themselves, with product $\le Q^{W_{\mathrm{all}} - S_\infty(K) + O_k(|\theta_n - \theta|)}$.
   - Deleting the ascending $3$-pivots similarly gives $N$ independent rational linear forms $L_{j, 3}$ evaluating on $S^*$ to the complementary $(U, Y, W)$-monomials, with product $\le Q^{-(W_{\mathrm{all}} - S_3(K)) + O_k(|\theta_n - \theta|)}$.
   - Since $W_{\mathrm{all}, \infty} = W_{\mathrm{all}, 3} = (1+\theta)\binom{k+3}{4}$ by $(a,b,c) \mapsto (c,b,a)$, the combined product is $\le Q^{-\Delta + O_k(|\theta_n - \theta|)} \ll \|\mathbf{z}\|_\infty^{-\Delta/(2k)}$ eventually along $S^*$. Schlickewei's $p$-adic Subspace Theorem (Evertse 2011, Thm 1.1, eq. (1.1), `External input`) gives a new rational relation on an infinite subsequence, contradicting minimality of $N$.
- **Boundary sharpness verified:** $\theta_n \to 1$ admits $3^m(X-W) - X_m Y = 0$ (fixed $m$); $\theta_n \to 0$ admits $W - w_0 = 0$ (fixed $n - m$); rational $\alpha = 14/13$ at $n=6r, m=3r$ gives $3^{3r} \equiv 1 \pmod{13} \implies 13w + 1 = A \implies (13W+1)^2 - Y = 0$ at $\theta_n = 1/2$ with fractional word $\overline{002}$. All three checks verified exact.

### 1.3 Section 3: Uniform Two-Cut GCD Bound Across All Four Norm Combinations — **PASS**

We checked all four combinations and every exponent:

- **Same norms:**
  - $(F_m, F_n)$ ($\varphi$ lift): $N = Y^2 + XY - X^2$, $G = W(2X - Y - W)$, $N + G = A^2 F_m$; $\gcd(F_m, F_n) \mid N, G$.
  - $(D_m, D_n)$ ($\sqrt{5}$ lift): $N = 5Y^2 - X^2$, $G = W(2X - W)$, $N + G = A^2 D_m$; $\gcd(D_m, D_n) \mid N, G$.
- **Cross norms (fixing $c = c_n \in \{0, 1\}$ by pigeonhole):**
  - $(F_m, D_n)$ ($\varphi$ lift): $J = 4N - c(4X - 2Y + c)$, $a = 4$; $J(P_n, Q, w) = D_n$ and $(4(N+G) - J)(P_n, Q, w) = 4A^2 F_m - D_n$, both divisible by $\gcd(F_m, D_n)$. Top degree-2 forms are $4N, 4G$.
  - $(D_m, F_n)$ ($\sqrt{5}$ lift): $J = 5Y^2 - (X - c)^2$, $a = 1$; since $S_n - c_n = 2P_n - Q$, $J(S_n, Q, w) = 4F_n$ and $((N+G) - J)(S_n, Q, w) = A^2 D_m - 4F_n$, both divisible by $\gcd(D_m, F_n)$. Top degree-2 forms are $N, G$.
- **Codimension $4k$ and inhomogeneous lift:** In both lifts $N, G$ are coprime homogeneous quadratics (every linear factor of $G$ involves $W$; $N$ is independent of $W$), forming a regular sequence with Koszul resolution $0 \to S(-4) \to S(-2)^2 \to I \to 0$, giving exact codimension $\binom{k+3}{3} - 2\binom{k+1}{3} + \binom{k-1}{3} = 4k$ for every $k \ge 2$. Lifting a homogeneous basis of $I_d$ ($2 \le d \le k$) via identical degree-$(d-2)$ multipliers of $(J, a(N+G)-J)$ yields linearly independent polynomials by descending top degree, so $L_k = \dim V_k \ge \binom{k+3}{3} - 4k$ (and we independently verified exact codimension $4k$ on both $c = 1$ inhomogeneous cross-norm spans for $2 \le k \le 7$).
- **Linear-form product, error exponent, and primitive content scaling:**
  - Descending $\infty$-pivots of $V_k$ at limit slope $\theta$ give $|P_{i, \infty}|_\infty \ll Q^{b_i + \theta c_i + k|\theta_n - \theta|}$, with $\sum (b_i + \theta c_i) \le W_{\mathrm{all}} = (1+\theta)\binom{k+3}{4}$.
  - Ascending $3$-pivots of $V_k$ (with cleared fixed denominators) give $|P_{i, 3}|_3 \le Q^{-(\theta p_i + q_i) + k|\theta_n - \theta|}$. At most $4k$ pivots are missing, each with weight $\theta p + q \le p + q \le k$, so $\sum(\theta p_i + q_i) \ge W_{\mathrm{all}} - 4k^2$.
  - Exact combined product: $O_k(Q^{4k^2 + 2 k L_k |\theta_n - \theta|})$.
  - Nonvanishing of $\mathbf{z}$ eventually follows from §2. Dividing by integer content $g = 3^{v_3(g)} g'$ scales the combined product by $(g')^{-L_k} \le Q^{-\eta L_k}$ under the contradiction hypothesis $d'_{m, n} \ge Q^\eta$. Choosing fixed $k \ge 2$ with $\eta L_k > 4k^2$ (possible since $L_k \sim k^3/6$ while $4k^2 = O(k^2)$) and passing to a subsequence with $\theta_n \to \theta \in [\varepsilon, 1-\varepsilon]$ yields power-small product in $\|\mathbf{z}_{\mathrm{prim}}\|_\infty \ll_k Q^k$, producing a nonzero polynomial in $V_k$ vanishing on infinitely many proportional lifted points (including any bounded-$\|\mathbf{z}_{\mathrm{prim}}\|_\infty$ case since $L_k \ge 2$), contradicting §2.
  - The $3$-part of the gcd divides the $3$-part of the terminal norm ($F_n$ or $D_n$), whose bivariate polynomial is not divisible by $Y$, so Phase 59 §2 gives $3^{v_3} = 3^{o(n)}$ uniformly in $m$.
  - Compactness of $[\varepsilon, 1-\varepsilon]$ makes the contradiction argument genuinely **uniform** over all $\varepsilon n \le n - m \le (1-\varepsilon)n$.

---

## 2. Audit Target 2 — Simultaneous Omission Impossibility & $o(n)$ Jointly Digit-Free Windows (§4, L75–88)

### 2.1 Carry Transducer & Perpetual Omission Impossibility — **PASS (with Minor M2)**

- **Exact 6-edge graph:** For every real $x$ (positive or negative) with $p_n = \lfloor 3^n x \rfloor$, $q_n = \lfloor 3^n (2x) \rfloor$, $c_n = q_n - 2p_n = \lfloor 2\{3^n x\} \rfloor \in \{0, 1\}$, and trits $a = p_{n+1} - 3p_n$, $b = q_{n+1} - 3q_n \in \{0, 1, 2\}$, the exact identity $b = 2a + c' - 3c$ admits precisely six transitions:
  - $0 \to 0$: $(0, 0), (1, 2)$; $\quad 0 \to 1$: $(0, 1)$;
  - $1 \to 1$: $(1, 0), (2, 2)$; $\quad 1 \to 0$: $(2, 1)$.
- **Case-by-case deletion of common digit $d \in \{0, 1, 2\}$:**
  - **$d = 1$** (Phase 56): leaves only self-loops $0 \to 0$ with $(0, 0)$ and $1 \to 1$ with $(2, 2)$; zero bridges. Finite window reads $0^L$ or $2^L$ in $x$.
  - **$d = 0$** (new): leaves self-loops $0 \to 0$ with $(1, 2)$ and $1 \to 1$ with $(2, 2)$, plus single bridge $1 \to 0$ with $(2, 1)$. No return bridge $0 \to 1$. Since the bridge's $x$-trit $2$ matches the $c = 1$ loop's $x$-trit $2$, every finite window reads $2^r 1^{L-r}$ ($0 \le r \le L$) in $x$.
  - **$d = 2$** (new): leaves self-loops $0 \to 0$ with $(0, 0)$ and $1 \to 1$ with $(1, 0)$, plus single bridge $0 \to 1$ with $(0, 1)$. No return bridge $1 \to 0$. Since the bridge's $x$-trit $0$ matches the $c = 0$ loop's $x$-trit $0$, every finite window reads $0^r 1^{L-r}$ ($0 \le r \le L$) in $x$.
- **Boundary / finite-prefix check:** Any perpetual joint-omission suffix starting after an arbitrary finite prefix $N_0$ crosses the bridge at most once and therefore enters a constant $x$-tail ($\overline{0}, \overline{1},$ or $\overline{2}$), impossible for irrational $x$ (which never has an eventually constant ternary expansion). For $x = \varphi$, $2\varphi = 1 + \sqrt{5}$ shares all fractional trits with $\sqrt{5}$.
- **Minor Finding M2 (L82):** Line 82 states *"The loop phases in the closed cells are exactly the endpoints $0, 1$ for $1$, $1/2, 1$ for $0$, and $0, 1/2$ for $2$. The affine branch at phase $1$ uses the left limit."* In fact, **phase $1/2$ in the $d = 0$ case also uses the left limit** (the open carry-$0$ cell approaching $1/2^-$ has $(a, b, c) = (1, 2, 0)$ and affine map $3u - 1 \to 1/2^-$, whereas exact $u = 1/2$ has $c = 1$ and $(a, b) = (1, 0)$, which is the $d = 2$ right-limit loop). The verifier (`scripts/phase60_w2_ex_ternary_cd_sol.py`, L209) checks both left and right cell endpoints accurately.

### 2.2 $o(n)$ Jointly Digit-Free Windows — **PASS**

- Let a constant $a$-run ($a \in \{0, 1, 2\}$) of length $L$ in $x$ begin just after cut $n$, so $u_n = \frac{a}{2}(1 - 3^{-L}) + 3^{-L} u_{n+L}$ with $u_{n+L} \in (0, 1)$. Checking all three cases:
  - $a = 0$: $|u_n - 0| < 3^{-L}$;
  - $a = 1$: $|u_n - 1/2| < \frac{1}{2} 3^{-L} < 3^{-L}$;
  - $a = 2$: $|u_n - 1| < 3^{-L}$.
- Multiplying by $2$ gives $|3^n(2x) - (2p_n + a)| = 2|u_n - a/2| < 2 \cdot 3^{-L} < 3^{1 - L}$.
- For algebraic irrational $x$, $2x$ is algebraic irrational, so Evertse's prime-power denominator bound (`External input`, properly labeled in L84) forces $L < \varepsilon n$ for all $n \ge N_0(x, \varepsilon)$.
- For a two-run joint-omission window of total length $W = L_1 + L_2$ starting after cut $n \ge N_0(x, \varepsilon)$, the first run has $L_1 < \varepsilon n$, so the second starts at $n' = n + L_1 \in [N_0, (1+\varepsilon)n)$ and satisfies $L_2 < \varepsilon n' < \varepsilon(1+\varepsilon)n$, yielding $W < (2\varepsilon + \varepsilon^2)n$, i.e. $W = o(n)$. All consequences for $\lceil \delta n \rceil$-windows and single-expansion eventual omission follow directly.

### 2.3 Hail Partition & Period-11 Witness (L88) — **PASS**

- Rebuilding Hail's forward-closed phase partition yields 2,334 open rational cells with 2, 7, 11 live cells for joint omission of $1, 0, 2$, and zero non-loop cycles.
- Independently verified `22144/88573` ($= 44288/(3^{11}-1)$): exact period 11 under $u \mapsto \{3u\}$, strictly interior to its partition cells, reads `02020202022` in $\varphi$ and `11111111121` in $\sqrt{5}$, and avoids Hail's fractional-phase $\varphi$ and wide companion bands (while L88 accurately contrasts Hail's fractional-phase band test against Track C's raw square-residue band test).

---

## 3. Audit Target 3 — Irrational Symbolic Control Avoiding the $>30.352\%$ Forcing Target (§4, L90–98) — **PASS**

We independently verified every claim of the symbolic control:

1. **Irrationality:** $\{02, 002\}$ is a comma code (every `2` terminates a block), so any suffix after a `2` factors uniquely into blocks. An eventually periodic ternary expansion $w \in \{02, 002\}^{\mathbb{N}}$ cannot end in $\overline{2}$ (every `2` precedes `0`) and therefore corresponds to an eventually periodic block sequence. Consequently, every non-eventually-periodic choice of blocks from $\{02, 002\}$ yields a strictly irrational real phase $u_0 \in (0, 1)$.
2. **Exhaustive coverage of all cuts $n \ge 0$:** Lexicographic extrema over $\{02, 002\}^{\mathbb{N}}$ are $\operatorname{val}(\overline{002}) = 1/13$ and $\operatorname{val}(\overline{02}) = 1/4$, so every `2`-starting phase lies in $I = (2 + [1/13, 1/4])/3 = [9/13, 3/4]$. Enumerating every position inside `02` and `002` shows that **every cut $n \ge 0$** lands in one of the four refined intervals:
   - $J_1 = I/3 = [3/13, 1/4]$ (start of `02`, or second `0` of `002`),
   - $J_2 = I/9 = [1/13, 1/12]$ (start of `002`),
   - $J_3 = (2 + I/3)/3 = [29/39, 3/4]$ (`2` followed by `02`),
   - $J_4 = (2 + I/9)/3 = [9/13, 25/36]$ (`2` followed by `002`).
3. **Exact raw-formula avoidance for all $Q \ge 3^{12}$:** On each $J_i$, $2J_i$ is strictly bounded away from $1$ ($c = 0$ on $J_1, J_2$; $c = 1$ on $J_3, J_4$), and the interval enclosure $x = \lambda_- \mathrm{lo} - 3^{-12} < \lambda t - t^2/Q < \lambda_+ \mathrm{hi} = y$ stays strictly inside a single branch $(j - 1, j)$ with zero wrapping. Independent rational check reproduces all four enclosures:
   - $J_1$: $c = 0$, $r_Q \in [0.44098, 0.48399]$ (misses $A$), $t_Q \in [0.76393, 0.93594]$ (misses $N, W$);
   - $J_2$: $c = 0$, $r_Q \in [0.81366, 0.82800]$ (misses $A$), $j_t = 1$, $j_t - c = 1$ (odd), $t_Q \in [0.25464, 0.31198] \subset W \setminus N$;
   - $J_3$: $c = 1$, $r_Q \in [0.32295, 0.33729]$ (misses $A$), $t_Q \in [0.76393, 0.82127]$ (misses $N, W$);
   - $J_4$: $c = 1$, $r_Q \in [0.44717, 0.45196]$ (misses $A$), $j_t = 2$, $j_t - c = 1$ (odd), $t_Q \in [0.26083, 0.27995] \subset W \setminus N$.
   Every interval misses $A$, $N$, and $W_{\mathrm{even}}$ with strict positive margin uniformly for all $Q \ge 3^{12}$ (matching $\mathcal{H}_n$'s full domain $n \ge 12$).
4. **Short odd-wide runs:** The only wide-hit intervals are $J_4$ and $J_2$, and the unique trajectory through them is $J_1 \text{ (false)} \to J_4 \text{ (odd)} \to J_2 \text{ (odd)} \to J_1 \text{ (false)}$ (corresponding to edge $2 \to 1$ of Track C's odd-wide graph, immediately exiting $W$ at $J_1$). Thus consecutive odd-wide runs have length **at most 2** (see Nit N5 for the length-1 initial case when $n = 0$ begins in `002`).
5. **Phase-length lower bound:** Verified `inner(bands, slope)` in `check_band_control()` yields strict inner preimages of $A \cup W_{\mathrm{even}} \cup N$ valid uniformly for $Q \ge 3^{12}$, whose merged Lebesgue measure strictly exceeds `303520/1000000` ($30.352\%$), matching Track C §1.
6. **Rational $14/13$ fixed-pair gcd control (L99):** Independently verified $13P = 14Q - r$ with $r \in \{1, 3, 9\}$, $13M = 30Q + 13 - 4r$, $\gcd(g, 900) = 1$ for all $n \ge 0$, and $g \mid 900(20Q^2 - 1) \equiv 20(4r - 13)^2 - 900 \in \{720, -880, 9680\}$ (all nonzero, prime-to-30 parts $\{1, 11, 121\}$).

---

## 4. Audit Target 4 — Independent Replay & AST Audit — **PASS**

### 4.1 Independent Replay Receipt (Windows x86-64)

Executed both commands from the repository root:

```text
python -I -B scripts/phase60_w2_ex_ternary_cd_sol.py
python -I -B -O scripts/phase60_w2_ex_ternary_cd_sol.py
```

| Check | Normal (`-I -B`) | Optimized (`-I -B -O`) | Expected (`w2-ex-ternary-cd-sol.md` L122–123) | Match |
| :--- | :--- | :--- | :--- | :--- |
| Exit code | `0` | `0` | `0` | Exact |
| Stderr bytes | `0` | `0` | `0` | Exact |
| Script bytes / LF | `15,143` / pure LF | `15,143` / pure LF | `15,143` | Exact |
| Script SHA-256 | `e88e2a5d1bab9e16c6a78e5511b7517d0743b6d895ed3dc55795ff226844d020` | identical | `e88e2a5d1bab9e16c6a78e5511b7517d0743b6d895ed3dc55795ff226844d020` | Exact |
| Stdout bytes / LF | `590` / pure LF | `590` / pure LF | `590` / pure LF | Exact |
| Stdout SHA-256 | `8ef6e645fef493dba0ccd753ff2bfcde2b293105c73a00ca7bbc94c6c2e2f2c5` | identical | `8ef6e645fef493dba0ccd753ff2bfcde2b293105c73a00ca7bbc94c6c2e2f2c5` | Exact |
| Mode parity | Byte-identical stdout (`True`) | — | Byte-identical | Exact |

Independent numerical cross-checks also confirmed:
- Cuts `0..256` reproduce Track C's exact counts (`A=34`, even wide `49`, odd wide `40`, `N=0`);
- The `16,512` proportional pairs in `1 <= m < n <= 256` ($1/4 \le (n-m)/n \le 3/4$) have exactly `1` zero block for $\varphi$ at $(4, 6)$ and `2` for $\sqrt{5}$ at $(2, 3), (6, 8)$, matching stdout;
- The `1,045` weighted monomial checks equal $5 \times \sum_{k=1}^6 \binom{k+3}{3} = 5 \times 209 = 1,045$ and include tie-producing rational slopes $\theta \in \{1/3, 1/2, 2/3\}$.

### 4.2 Independent AST Audit

An independent `ast.walk(ast.parse(...))` over `scripts/phase60_w2_ex_ternary_cd_sol.py` confirmed:
- **Zero** `ast.Div` (including augmented `/=`) and **zero** `ast.Assert` nodes.
- **Zero** `float` or `complex` literals, names, or attributes.
- **Zero** `eval`, `exec`, `compile`, `__import__`, `round`, `pow`, or floating-point `math.*` calls (`getattr` appears only at L31 inside `audit()`).
- All 22 `ast.Pow` (`**`) operations have strictly nonnegative integer exponents (`12`, `2`, `n >= 0`, `n-m >= 1`, `3*r >= 3`, `6`, `i >= 0`, `c >= 0`), guaranteeing pure exact `int`/`Fraction` arithmetic throughout.
- **Approved stdlib imports only:** `ast`, `bisect.bisect_left`, `collections.{Counter, deque}`, `fractions.Fraction`, `math.{comb, gcd, isqrt}`, `pathlib.Path`, `sys`.

---

## 5. Audit Target 5 — Evidence-Label Discipline & Benchmark Separation — **PASS (with Minor M1)**

- **Strict separation across the body:**
  - `External input` (Schlickewei's $p$-adic Subspace Theorem & Evertse's prime-power approximation example, checked in Evertse May 2011 §1) is explicitly isolated in §1 L9 and cleanly separated from ordinary rational `abc` (*"The floor-gcd theorem and the lift are independent of rational $abc$"*).
  - `Paper proof with External input` is properly used in L3, L11, L35, L63, and L84.
  - Pure `Paper proof` is properly used for block-transport/adjacent coprimality (L31) and the carry-transducer simultaneous omission impossibility (L77).
  - `Paper proof with finite rational comparisons` is properly used for the symbolic control (L90), with explicit scope noting it is a phase-dynamics/parity relaxation rather than a genuine fixed-root floor orbit (L97).
  - `Finite certificate` is properly confined to the Hail partition/witness (L88) and the Verification receipt (L115), explicitly noting *"The asymptotic claims use the paper arguments above."*
  - `Conditional` is properly used for the $>30.352\%$ cofinal target $\mathcal{H}_n$ implying full-alphabet recurrence (L101).
  - `Open` is properly preserved for single-expansion avoidance not forcing $Q^\delta$-size gcds (L99), cofinal entry into $\mathcal{H}_n$ (L111), and full-alphabet ternary recurrence of $\varphi$ (L5, L111); no benchmark status changes are made or claimed, and `OB-02` remains `Open` (see Nit N2).
  - The verification receipt (L125) explicitly states *"Cross-provider review is not independent human peer review."*
- **Minor Finding M1 (L5):** In Abstract paragraph 2 (L5), the leading label `**Paper proof.**` covers three sentences, the third of which deduces the $o(n)$ bound on simultaneous $d$-free windows *"with restricted-denominator approximation."* Although the text names restricted-denominator approximation, the leading evidence label should explicitly flag the `External input` dependency (e.g. `**Paper proof** (with **External input** for the final $o(n)$ bound).`, matching L3, L84, and Track C L3).

---

## 6. Recommended Minimal Fixes Before Acceptance

1. **(M1 — `notes/phase60/w2-ex-ternary-cd-sol.md`, L5):** Tag the final $o(n)$ window sentence in Abstract paragraph 2 explicitly as using `External input` (e.g., split or adjust the lead tag to `**Paper proof (with External input for the $o(n)$ window bound).**`).
2. **(M2 — `notes/phase60/w2-ex-ternary-cd-sol.md`, L82):** Clarify that both phase $1$ (for $d = 1, 0$) and phase $1/2$ in the $d = 0$ case use the left limit of their respective open cells.
3. *(Optional Nits N1–N5):* Mention `OB-02` / `EOP-13` / `EOP-14` remaining `Open`, add brief $k \ge 2 \implies L_k \ge 2$ and $\deg H \ge 1$ notes in §§2–3, clarify *"both homogeneous top-form ideal filtrations"* in L115, and note the initial cut-$0$ case in L97. None of these require changing `scripts/phase60_w2_ex_ternary_cd_sol.py`.
