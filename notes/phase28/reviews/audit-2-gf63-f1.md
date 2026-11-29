# Deep Audit 2 — GF-63 Sections F1.3–F1.8 (Phase 28, Stage 0.3)

- **Audit target:** GF-63 (`docs/registry/GF.toml`), Sections F1.3–F1.8 (tangent-strip modular-hyperbola counting, Fourier-decay parameter systems, computable caps $M = 11, 7, 4$, transfer-operator certificates/barriers, $k$-block invariance, and rational-function extensions)
- **Reviewed files:**
  - `notes/phase27/constructive-modular-boundaries.md` (§F1.1–F1.8, Reproduction, External inputs ledger, Revision log)
  - `scripts/phase27_constructive_modular.py` (`F1.0`, `F1.A`–`F1.F`, `ast_zero_float_check`)
  - Cross-checked against `papers/16-computable-badly-approx-normality/paper.tex` (GF-46/GF-54 framework), `notes/phase25/nonlinear-and-badly-approx.md` (GF-46), `notes/phase26/constructive-normality-and-reciprocal-spectra.md` (GF-54), `notes/phase27/reciprocal-stoneham-and-algebras.md` (Theorem C5.B), and `notes/phase27/reviews/track-f-review.md`
- **Execution environment:** Direct Windows execution (Python 3, no WSL). Zero existing repository files modified.
- **Verdict:** **`VALIDATED WITH REFINEMENTS`**
- **Findings summary:** **0 Critical**, **0 Major**, **4 Minor**.
- **Review disclaimer:** **Cross-model review is not independent human peer review.**

---

## Executive Summary

A from-scratch reconstruction and independent verification of GF-63 Sections F1.3–F1.8 (plus the supporting Lemma F1.1 / F1.2 certificate infrastructure) confirms that **every main theorem, computable cap ($M = 13, 11, 7, 4$), optimality barrier ($\mathcal{H}^{17/18}(F_{12}) = 0$, $\mathcal{H}^{13/14}(F_{10}) = 0$, $\mathcal{H}^{9/10}(F_7) = 0$, $\mathcal{H}^{7/8}(F_6) = 0$, $\mathcal{H}^{3/4}(F_3) = 0$), multi-block/Hölder invariance theorem, and rational-function extension in F1.3–F1.8 is mathematically sound.** All nine transfer-operator certificates (`C1`, `C2`, `C3`, `C6`, `B1`, `B2`, `B3`, `B5`, `B6`) were independently re-certified from scratch using pure integer $Q$-th root arithmetic (zero transcendental functions and zero floats for `C2`, `C3`, `C6`, `B1`, `B2`, `B3`, `B5`, `B6`) and 80-digit directed-rounding `Decimal` arithmetic (`C1`).

The audit uncovered **0 Critical** and **0 Major** defects, and **4 Minor** refinements missed in the earlier Phase 27 Track F review:

1. **[Minor-1]** A sign mismatch in the intermediate completion display of Lemma F1.3 (`notes/phase27/constructive-modular-boundaries.md`, line 93) writes $|S(u, \nu; q)|$ paired with $\|\alpha - u/q\|$ instead of $|S(u, -\nu; q)|$ (or $|S(u, \nu; q)|$ with $\|\alpha + u/q\|$). As literally typeset, that intermediate inequality fails numerically at $(q, \nu, \alpha, I) = (5, 2, 4/5, [1, 4])$ ($\text{LHS} = 1 + \sqrt{5} \approx 3.2361 > 3.1434 = \text{written RHS}$). The next inequality $\le \max_u |S(u, \pm \nu; q)|(3 + \log q)$ and Lemma F1.3(a)–(b) are completely unaffected.
2. **[Minor-2]** Inside Theorem F1.6(a) (line 180, labeled `Paper proof + Finite certificate`), the closing remark *"Even a hypothetical $\rho = 0$ gives $s^*_{\rm tan} = 4/5 > \dim_H F_4$"* is asserted without an accompanying upper certificate for $(4, 4/5)$ in `scripts/phase27_constructive_modular.py` or a cited published bound (relying only on F1.0's float table `0.788946`). Our independent check confirms that an exact upper certificate for $(4, 4/5)$ succeeds immediately at $K = 256$ ($\lambda_{\rm cert} = 198287/200000 < 1$).
3. **[Minor-3]** Theorem F1.6(b) (line 182) states *"A bound uniform in $u$ is at least $1$ for every $q$ that occurs"*. To avoid conflating $q$ occurring in $F_3$ with all $q \in [R_1, B_0 R_1]$, this should specify *"every integer $q \in [R_1, B_0 R_1]$ on the full modular hyperbola"* (since GF-46 drops $F_M$-membership and $\varphi(q) \ge 1$ for every $q \ge 2$).
4. **[Minor-4]** Four minor exposition/script-label polish items: (i) explicit verification of $4\alpha + 2\beta > 1$ down to $s > 4/5$ and $s > 3/4$ in the threshold proof of Theorem F1.4; (ii) clarifying piecewise-$0$ evaluation off $I_{\mathbf a_e}$ and block-length notation $|\mathbf a_e| - |\mathbf c|$ in Proposition F1.8(B); (iii) noting Wall's theorem is unnecessary even for rational affine maps in F1.5(3); and (iv) updating a dated printout label (`linear elem 9/10, linear Weil 5/6`) in `f1a_thresholds()` (lines 221–222 of `scripts/phase27_constructive_modular.py`).

---

## 1. Script Execution, Verbatim Counts, and Independent AST Audit

Executed directly on Windows (no WSL):
```powershell
python -B scripts/phase27_constructive_modular.py
```
- **Exit code:** `0` (`19.2s` internal timer on this host).
- **Verbatim assertion counts vs. `notes/phase27/constructive-modular-boundaries.md` (lines 417–429):**

| Section | Script `[exact]` | Note `[exact]` | Script `[encl]` | Note `[encl]` | Match |
|---|---:|---:|---:|---:|---|
| `AST` | 1 | 1 | 0 | 0 | Exact |
| `F1.A` | 6,202 | 6,202 | 0 | 0 | Exact |
| `F1.B` | 0 | 0 | 18 | 18 | Exact |
| `F1.C` | 22,128 | 22,128 | 2,569 | 2,569 | Exact |
| `F1.D` | 32 | 32 | 0 | 0 | Exact |
| `F1.E` | 960 | 960 | 0 | 0 | Exact |
| `F1.F` | 18,411 | 18,411 | 0 | 0 | Exact |
| `F2` | 3,475 | 3,475 | 0 | 0 | Exact |
| `F3` | 866 | 866 | 0 | 0 | Exact |
| `F4` | 304 | 304 | 0 | 0 | Exact |
| **Total** | **52,379** | **52,379** | **2,587** | **2,587** | **Exact (`54,966` total)** |

- **Independent AST audit:** Walked `ast.parse` on `scripts/phase27_constructive_modular.py` independently of the script's built-in check. Confirmed **5** `_float_*` functions (`_float_cheb_eig`, `_float_dimH`, `_float_mc_xside`, `_float_Ein`, `_float_beta_sieve`), **70** exact-zone top-level functions, **107** `EX`/`EN` call sites (**0** inside `_float_*`), and **0** violations (no float/complex literals or calls, no `math.*` except `math.gcd`, no true division `/` outside `qdiv`). All numerical outputs in `F1.0`, `F1.A`–`F1.F` match the note verbatim.

---

## 2. Line-by-Line Mathematical Reconstruction

### 2.1 Lemma F1.3(a)–(c): Slanted-Strip and Horizontal-Strip Modular-Hyperbola Counting

Reconstructed from scratch (`constructive-modular-boundaries.md`, lines 78–96):

1. **Majorant and Poisson summation (lines 90–91):**
   - With $\operatorname{sinc}(t) = \sin(\pi t)/(\pi t)$ ($\operatorname{sinc}(0) = 1$) and $\varphi(x) = \frac{\pi^2}{8}\operatorname{sinc}^2(\frac{x - 1/2}{2})$, we have $\varphi \ge 0$, and on $x \in [0, 1]$, $u = \frac{x - 1/2}{2} \in [-1/4, 1/4]$ gives $\operatorname{sinc}^2(u) \ge \operatorname{sinc}^2(1/4) = 8/\pi^2$, so $\varphi \ge 1$ on $[0, 1]$.
   - Substituting $u = (x - 1/2)/2$ gives $\hat\varphi(\xi) = \frac{\pi^2}{4} e(-\xi/2)\max(0, 1 - 2|\xi|)$, compactly supported in $|\xi| \le 1/2$ with $|\hat\varphi(\xi)| \le \pi^2/4$. Since $\varphi(x) = O((1+|x|)^{-2}) \in L^1(\mathbb{R})$ and $\hat\varphi$ is continuous and compactly supported, Poisson summation over $q' = -\bar p + nq$ ($n \in \mathbb{Z}$) is unconditionally justified for every $H > 0$, yielding
     $$\sum_{q' \equiv -\bar p \pmod q} \varphi\!\left(\frac{q' - X - mp}{H}\right) = \frac{H}{q} \sum_{|\nu| \le q/(2H)} \hat\varphi\!\left(\frac{\nu H}{q}\right) e\!\left(\frac{-\nu(\bar p + X + mp)}{q}\right).$$
   - Because the sum runs over **all** $q' \in \mathbb{Z}$ (not mod $q$), there is **no wrap-around** issue in $q'$ even when $H \ge q$. When $H > q/2$, only $\nu = 0$ survives, giving the pure main term $\le \frac{\pi^2}{4}\frac{LH}{q}$ with zero error.
   - Because $I$ is an integer interval of cardinality $L \le q$, all elements of $I$ are distinct modulo $q$, so no wrap-around occurs in $p$ either.

2. **Completion, shifted grid, and Kloosterman/divisor summation (lines 92–94):**
   - Completing $\sum_{p \in I}^* e(-\nu\bar p/q + \alpha p)$ ($\alpha = -\nu m/q$) via orthogonality mod $q$ gives
     $$\sum_{p \in I}^* e\!\left(\frac{-\nu\bar p}{q} + \alpha p\right) = \frac{1}{q}\sum_{u \bmod q} S(u, -\nu; q)\sum_{p \in I} e\!\left(\left(\alpha - \frac{u}{q}\right)p\right) = \frac{1}{q}\sum_{u \bmod q} S(u, \nu; q)\sum_{p \in I} e\!\left(\left(\alpha + \frac{u}{q}\right)p\right).$$
     *(See **Minor-1** below regarding the sign mismatch in line 93's intermediate display.)*
   - For the geometric sum, $|\sum_{p \in I} e(\theta p)| \le \min(L, \frac{1}{2\|\theta\|})$ by Jordan's inequality $\sin(\pi \|\theta\|) \ge 2\|\theta\|$. Writing $\alpha = (a + \eta)/q$ with $\eta \in [0, 1/2]$ and bounding the two closest residues ($j = 0, -1$) by $L$, pairing $j \ge 1$ with $-(j+1)$ uses convexity of $\frac{1}{j+\eta} + \frac{1}{j+1-\eta} \le \frac{1}{j} + \frac{1}{j+1}$ on $[0, 1/2]$ to give
     $$\frac{1}{q}\sum_{u \bmod q} \min\!\left(L, \frac{1}{2\|\alpha - u/q\|}\right) \le \frac{2L}{q} + \left(H_{\lfloor q/2 \rfloor} - \frac{1}{2}\right) \le 2 + \log q < 3 + \log q$$
     for every integer $q \ge 2$, every $1 \le L \le q$, and every $\alpha \in \mathbb{R}$.
   - **Edge case $q \mid \nu$ (occurs whenever $H < 1/2$, so $V = q/(2H) \ge q$):** When $q \mid \nu$, $\gcd(\nu, q) = q$, and $|S(u, 0; q)| = |c_q(u)| \le \gcd(u, q) \le q$ satisfies both $2\tau(q)q^{1/4}q^{3/4} = 2\tau(q)q$ and $\tau(q)q^{1/2}q^{1/2} = \tau(q)q$. In the $\nu$-sum, $\sum_{0 < |\nu| \le V} \gcd(\nu, q)^\gamma \le 2\sum_{d \mid q} d^\gamma \lfloor V/d \rfloor \le 2V \sum_{d \mid q} d^{\gamma - 1} \le 2V\tau(q)$ holds for both $\gamma \in \{1/4, 1/2\}$ and all $V > 0$, including $d = q$.
   - Multiplying factors: $\frac{H}{q} \cdot \frac{\pi^2}{4} \cdot (3 + \log q) \cdot (2V\tau(q)) = \frac{\pi^2}{4}\tau(q)(3 + \log q)$ (since $2VH/q = 1$), times $2\tau(q)q^{3/4}$ (elementary (2.1)) gives $\frac{\pi^2}{2}\tau(q)^2 q^{3/4}(3+\log q)$ in (a), and times $\tau(q)q^{1/2}$ (Estermann) gives $\frac{\pi^2}{4}\tau(q)^2 q^{1/2}(3+\log q)$ in (b). Exact match!

3. **Horizontal-strip bijection Lemma F1.3(c) and edge cases:**
   - When $m = 0$, $p \mapsto -\bar p \pmod q$ is a bijection (involution) of $(\mathbb{Z}/q\mathbb{Z})^\times$, regardless of whether $q \mid p^2 \pm 1$ (fixed points $p^2 \equiv -1 \pmod q$ or involutive pairs $p^2 \equiv 1 \pmod q$ preserve bijectivity).
   - Each integer $q' \in [X, X+H]$ coprime to $q$ uniquely determines $p \bmod q$, hence at most one $p \in I$ (as $|I| = L \le q$) and exactly one $p \in [1, q-1]$, even when $H \ge q$ (different $q' \in [X, X+H]$ congruent mod $q$ yield distinct pairs $(p, q')$).
   - Boundary rounding: $\#(\mathbb{Z} \cap [X, X+H]) = \lfloor X+H \rfloor - \lceil X \rceil + 1 \le \lfloor \lceil X \rceil + H \rfloor - \lceil X \rceil + 1 = \lfloor H \rfloor + 1$ for all $X \in \mathbb{R}, H \ge 0$.
   - **Determinant sign & block-length parity:** Every certified block length $L \in \{10848, 220, 84, 90\}$ is explicitly asserted even (`EX(L % 2 == 0)`), so every block word $\mathbf{a} = \mathbf{u}_1 \cdots \mathbf{u}_m$ has even length $mL \ge 2$, $\det M_{\mathbf{a}} = (-1)^{mL} = +1$, $T_{\mathbf{a}}$ is strictly increasing, $p_{n-1} q_n - p_n q_{n-1} = +1 \implies p(\mathbf{a})q'(\mathbf{a}) \equiv -1 \pmod{q(\mathbf{a})}$, $1 \le p(\mathbf{a}), q'(\mathbf{a}) \le q(\mathbf{a}) - 1$, and $(p(\mathbf{a}), q(\mathbf{a}))$ uniquely determines $\mathbf{a}$ (unique even-length regular CF of a rational in $(0, 1)$).

4. **Independent adversarial verification:**
   - Verified elementary (2.1) and Estermann $|S(u, v; q)| \le \tau(q)\gcd(u,v,q)^{1/2}q^{1/2}$ directly over all $(u, v) \in (\mathbb{Z}/q\mathbb{Z})^2$ for 16 moduli including prime powers $2^k$ ($k \le 5$), $3^k$ ($k \le 3$), $5^2$, and composites up to $36$: 0 failures (max ratio $0.2611$ elem, $0.8493$ Weil).
   - Verified shifted-grid bound $\le 3 + \log q$ across 12 moduli, 5 lengths up to $L = q$, and 20 shifts each: 0 failures (max excess over $2 + \log q$ was $-\ln 2$).
   - Stress-tested Lemma F1.3(a)–(b) on **483** adversarial slanted strips across 21 moduli ($2 \le q \le 1009$, including $q \mid p^2 + 1$ moduli $5, 13, 17, 25, 65$, $q \mid p^2 - 1$ moduli $8, 12, 24, 120$, $L = q$, $H \in [10^{-6}, 6q]$, $H = q/2 \pm 10^{-3}$, $|m| \sim 10^6$): **0 failures** (max ratio $0.3242$ Weil, $0.1062$ elementary).
   - Stress-tested Lemma F1.3(c) on **2,625** adversarial horizontal strips (including $H > q$, $H = 10^{-6}$, $X \in \mathbb{Z}$, $X = \pm 10^{-6}$, $L = q$ and $I = [1, q-1]$): **0 failures**.

---

### 2.2 Theorem F1.4, System $(2.5^{\rm tan})$, and Theorem F1.5 (Caps $M = 11, 7, 4$)

Reconstructed every step of Steps 4′–5′ (`constructive-modular-boundaries.md`, lines 98–166) against GF-46 Theorem 2.3 (`papers/16-computable-badly-approx-normality/paper.tex`, lines 423–578):

1. **Curvature bound $|F_q''(x)| \le S_2 / q$ (lines 102–103):**
   Differentiating $F_q(x) = y_{\mathbf{b}}^{-1}(\sqrt{\xi P'(x/q)/u'} - q)$ twice on each component of $\{\xi P'(t) \ge \delta |\xi|\}$ gives
   $$F_q''(x) = \frac{1}{y_{\mathbf{b}}\sqrt{u'}\,q^2}\left(\frac{\xi P'''(x/q)}{2\sqrt{\xi P'(x/q)}} - \frac{(\xi P''(x/q))^2}{4(\xi P'(x/q))^{3/2}}\right).$$
   Using $y_{\mathbf{b}}^{-1} \le M+1$, $(u')^{-1/2} \le 4 B_0 R_1 / \sqrt{\delta |\xi|}$, $\xi P' \ge \delta |\xi|$, $R_1 \le q$, and $\delta = |\xi|^{-\theta} \le 1$ (since $|\xi| \ge 16, \theta > 0$ for $r \ge 2$):
   $$|F_q''(x)| \le \frac{(M+1)B_0}{q}\left(2 L_P^{(3)}\delta^{-1} + L_P^2 \delta^{-2}\right) \le \frac{4(M+1)B_0(L_P^{(3)} + L_P^2)\delta^{-2}}{q} = \frac{S_2}{q}.$$
   Taylor's theorem at window start $p_j$ gives $|F_q(p) - (F_q(p_j) + F_q'(p_j)(p - p_j))| \le \frac{1}{2} S_2 L'^2 / q$ on both upper and lower boundaries of $F_q(p) - W_0 \le q' \le F_q(p)$, so the enclosing slanted strip has exact height $W_0 + \frac{1}{2}S_2 L'^2/q + \frac{1}{2}S_2 L'^2/q = W_0 + S_2 L'^2/q$ (no factor-of-2 loss).

2. **Windowing and elimination of $X_4$ (lines 104–106, 122):**
   - For every integer $q \ge 2$ (guaranteed since $q = q(\mathbf{a}) \ge 2$ for even-length $\mathbf{a}$, and $R_1 = |\xi|^\alpha > 1$) and $\rho \in [0, 1)$, $(2+\rho)/3 < 1 \implies L' = \lceil q^{(2+\rho)/3} \rceil \le q$ automatically, with no dependence on $S_2$; hence GF-46's $X_4$ is genuinely unnecessary.
   - Clipping windows to the $\le r$ components gives $J \le \sum_{i=1}^c \lceil n_i / L' \rceil \le q/L' + r \le (r+1) q^{(1-\rho)/3}$ windows (since $q^{(1-\rho)/3} \ge 1$ and $q/L' \le q^{(1-\rho)/3}$), each of length $L_j \le L' \le q$. Using $J L'/q \le 1 + r L'/q \le r + 1$ and $L'^2/q \le 4 q^{(1+2\rho)/3}$ recovers line 105 verbatim.

3. **Divisor-square sum and fourth-power logarithm absorption (lines 112–121):**
   - Verified $\tau^2 = 2^\omega * \tau$ identically (on $p^k$: $(k+1) + 2\sum_{m=1}^k m = (k+1)^2$) and $2^\omega \le \tau \implies \tau^2 \le \tau_4$; induction on $\sum_{n \le X} \tau_k(n) \le X(1 + \log X)^{k-1}$ gives $\sum_{q \le X} \tau(q)^2 \le X(1 + \log X)^3$ for all $X \ge 1$ (independently checked for $1 \le X \le 3000$).
   - Since $e^3 < 27$, $(1 + \log(B_0 R_1))^3(3 + \log q) \le \log(27 B_0 R_1)^4$ for $q \le B_0 R_1$.
   - Summing over $q \in [R_1, B_0 R_1]$ (at most $B_0 R_1$ integers, using $q^{(1+2\rho)/3} \le B_0 R_1^{(1+2\rho)/3}$), doubling for $\mathcal{W}_1^\pm$, and multiplying by $R_1^{-2s} T^{1-s} \le 2\bar M_P R_1^{-2s} |\xi|^{(1-2\alpha)(1-s)}$ cancels $2\alpha s$ identically in both exponents:
     - $W_0$-term exponent: $2\alpha + 2\beta + \frac{3}{2}\theta - s = -m_A$; constant $< K_A^{(0)}(P)$ since $\pi^2/2 < 64$.
     - $S_2$-term exponent: $1 - s - \frac{2(1-\rho)}{3}\alpha + 2\theta = -m_B^{\rm tan}$.
     - $\log^4$-term: $0 < m_B^{\rm tan} < 1/3 < 8$, so $\varepsilon = m_B^{\rm tan}/8$ yields $\log(27 B_0 |\xi|) \le \frac{8}{m_B^{\rm tan}}(27 B_0)^{m_B^{\rm tan}/8} |\xi|^{m_B^{\rm tan}/8} \le \frac{216 B_0}{m_B^{\rm tan}} |\xi|^{m_B^{\rm tan}/8}$, hence $\log(27 B_0 R_1)^4 \le (216 B_0 / m_B^{\rm tan})^4 |\xi|^{m_B^{\rm tan}/2}$ and total exponent $-m_B^{\rm tan}/2 - 2\theta < -m_B^{\rm tan}/2 \le -2\eta$.
     - With $\pi^2 < 10$ and $c_K \le \pi^2/2 < 5$, $K_B^{(0)}(P) = 2(r+1)B_0^2(10 S_3 + 5(216 B_0 / m_B^{\rm tan})^4) \in \mathbb{Q}_{>0}$ is exact.

4. **Degree-1 bijection bookkeeping ($r = 1$, lines 108–110, 124):**
   - $F_q$ is constant, so Lemma F1.3(c) gives $\le \lfloor W_0 \rfloor + 1 \le W_0 + 1$ per $q$. Summing over $q \in [R_1, B_0 R_1]$ and doubling gives $N(\Delta) \le 2 B_0 R_1^{1-2s}(W_0 + 1)$.
   - The $+1$ term times $T^{1-s}$ gives $\le 2\bar M_P \cdot (2 B_0) |\xi|^{1 - s - \alpha} = 2\bar M_P K_B^{(0)} |\xi|^{-m_B^{\rm lin}}$ with $m_B^{\rm lin} = \alpha - (1-s)$, $K_B^{(0)} = 2 B_0$, and **no logarithm**, so $\eta_1 = \min\{m_{\rm lin}, m_A/2, m_B^{\rm lin}/2\}$.
   - Small $|\xi| < \bar\xi_0(P)$ is covered unconditionally by GF-46 Step 5's trivial bound $1 \le (1 + \bar\xi_0(P))(1 + |\xi|)^{-\eta}$ (valid for all $\eta \in (0, 1)$).

5. **Exact parameter verification across ALL degrees $r \ge 2$ and $r = 1$:**

| Cert | $(M, s, \rho)$ | $(\alpha, \beta, \theta)$ | Exact margins $(m_{\rm lin}, m_A, m_B)$ | $\gamma_1, \gamma_2, \gamma_3, \gamma_5$ | $\eta(r=2)$ | All $r \ge 2$ behavior | Degree-1 bijection ($\theta = 0$) |
|---|---|---|---|---|---|---|---|
| **C2** | $(11, 93/100, 3/4)$ | $(17/40, 31/800, 1/5000)$ | $(1/200,\; 11/5000,\; 13/30000)$ | $\frac{723}{10000}, \frac{311}{400}, \frac{4249}{5000}, \frac{29}{400}$ (all $>0$) | $13/120000$ | $\eta(r) = \frac{93}{500000(r-1)} \in (0, 1)\ \forall r \ge 3$ | $m_A = 1/400,\; m_B^{\rm lin} = 71/200,\; \eta_1 = 1/800$ |
| **C3** | $(7, 22/25, 1/2)$ | $(37/100, 27/400, 1/1000)$ | $(1/100,\; 7/2000,\; 1/750)$ | $\frac{31}{250}, \frac{123}{200}, \frac{739}{1000}, \frac{1}{8}$ (all $>0$) | $1/3000$ | $\eta(r) = \frac{11}{12500(r-1)} \in (0, 1)\ \forall r \ge 4$ | $m_A = 1/200,\; m_B^{\rm lin} = 1/4,\; \eta_1 = 1/400$ |
| **C6** | $(4, 39/50, 0)$ | $(13/50, 1/8, 0)$ | $(1/50,\; 1/100,\; 1/25)$ | $\gamma_1 = \gamma_5 = 23/100$ (also $4\alpha+2\beta-1 = 29/100$) | N/A ($r=1$) | N/A ($39/50 < 4/5$) | $\eta_1 = 1/200$ |

- The five inequalities of $(2.5^{\rm tan})$ do **not** depend on $r \ge 2$, and for every integer $r \ge 2$, $\frac{s\theta}{r-1} \in \mathbb{Q} \cap (0, 1)$ is strictly positive (independently verified up to $r = 10^6$). Because each enumerated polynomial $P_e$ has a fixed degree $r_e$ and receives its own finite rational $\bar K_e = 1 + 2\bar C(P_e)(1 + \frac{3}{2\eta_e})^2$ and $J_e = \lfloor 2^{e+3}\bar K_e \rfloor + 1$, the decay $\eta(r) \to 0$ as $r \to \infty$ causes no blow-up or non-convergence in GF-46 Theorem 2.4.
- Degree-1 test triples in both C2 ($M=11$) and C3 ($M=7$) constructions genuinely satisfy the $r=1$ bijection system with the **same** $(\alpha, \beta)$ and $\theta = 0$ (as well as the affine-transport case in F1.8(B)).

---

### 2.3 Independent Re-Certification of Transfer-Operator Certificates, Barriers (F1.6), and $k$-Block Invariance (F1.7)

1. **Lemma F1.1 and directed-rounding primitives:**
   - Verified Markov's bounds $|T_k'| \le k^2$, $|T_k''| \le k^2(k^2-1)/3$, chain-rule $g_a''(x) = 2s(2s+1)y^{2s+2}h(y) + (4s+2)y^{2s+3}h'(y) + y^{2s+4}h''(y)$, and $|g_a''| \le a^{-3}(6H_0 + 6H_1 + H_2)$ for $1/2 \le s < 1$ (explicitly asserted in `certify()`).
   - Verified that `hmin = min(hgrid) - H1/(2K) > 0` and `hmax = max(hgrid) + H1/(2K)` rigorously bracket $h$ on $[0, 1]$ without requiring monotonicity of $h$, and that supermultiplicativity $\Sigma(M, mL, s) \ge \Sigma(M, L, s)^m$ turns $\Sigma(M, L, s) \le \lambda^L h(1)/\texttt{hmin}$ into $\Sigma(M, L, s) \le \lambda^L < 1$ for every $L \ge 1$ and $\mathcal{H}^s(F_M) = 0$.
   - Audited `atanh_inv`, `ln2_bounds`, `exp_neg` (including its `2 * r <= ONE * n` tail guard), `powtable`, `cheb_int`, and `certify` line by line: every floor (`//`) and ceiling (`cdiv`) rounds strictly conservatively in the certified direction.

2. **Independent from-scratch re-certification (completely bypassing `atanh_inv` / `exp_neg`):**
   For `C2`, `C3`, `C6`, `B1`, `B2`, `B3`, `B5`, `B6`, we bracketed $(K/n)^{2s} = (K/n)^{P/Q}$ directly by **pure integer $Q$-th root inequalities** $\mathrm{lo}^Q n^P \le 2^{96Q} K^P \le \mathrm{hi}^Q n^P$ (zero transcendental functions, zero floats) and evaluated Chebyshev polynomials in exact `Fraction` arithmetic; for `C1` ($Q = 180000$), we used independent 80-digit directed-rounding `Decimal` (`ROUND_FLOOR`/`ROUND_CEILING` with $\pm 10^{-65}$ padding). Every certificate passed with identical minimal even $L$:

| Cert | $(M, s)$ | $K$ | $\lambda_{\rm cert}$ | Independent Method | Indep. $\min f$ | Indep. $C_2/(8K^2)$ | Certified Result |
|---|---|---:|---|---|---:|---:|---|
| **C1** | $(13, 340009/360000)$ | 512 | $5000317/5000000$ | 80-digit `Decimal` | `0.0000319` | `0.0000085` | $\Sigma(13, 10848, s) > 1$ (`12085` digits) |
| **C2** | $(11, 93/100)$ | 256 | $2507777/2500000$ | Pure integer $50$th root | `0.0015744` | `0.0000336` | $\Sigma(11, 220, 93/100) > 1$ (`230` digits) |
| **C3** | $(7, 22/25)$ | 256 | $10080301/10000000$ | Pure integer $25$th root | `0.0041393` | `0.0000322` | $\Sigma(7, 84, 22/25) > 1$ (`71` digits) |
| **C6** | $(4, 39/50)$ | 256 | $5035301/5000000$ | Pure integer $25$th root | `0.0037994` | `0.0000296` | $\Sigma(4, 90, 39/50) > 1$ (`55` digits) |
| **B1** | $(10, 13/14)$ | 256 | $498667/500000$ | Pure integer $7$th root | `0.0013442` | `0.0000336` | $\mathcal{H}^{13/14}(F_{10}) = 0$ |
| **B2** | $(6, 7/8)$ | 256 | $31053/31250$ | Pure integer $4$th root | `0.0032258` | `0.0000321` | $\mathcal{H}^{7/8}(F_6) = 0$ |
| **B3** | $(7, 9/10)$ | 256 | $990313/1000000$ | Pure integer $5$th root | `0.0049001` | `0.0000328` | $\mathcal{H}^{9/10}(F_7) = 0$ |
| **B5** | $(12, 17/18)$ | 256 | $248783/250000$ | Pure integer $9$th root | `0.0024403` | `0.0000341` | $\mathcal{H}^{17/18}(F_{12}) = 0$ |
| **B6** | $(3, 3/4)$ | 256 | $969123/1000000$ | Pure integer $2$nd root | `0.0165993` | `0.0000289` | $\mathcal{H}^{3/4}(F_3) = 0$ |

3. **Theorem F1.6 (barriers and completion limit) and Theorem F1.7 ($k$-block / Hölder-$2m$ invariance):**
   - For F1.6(a): $s^*_{\rm tan}(\rho) = \frac{4-\rho}{5-2\rho}$ has derivative $\frac{3}{(5-2\rho)^2} > 0$; Parseval's identity $\sum_{u \bmod q} |S(u, \nu; q)|^2 = q(q-1)$ for prime $q \nmid \nu$ shows $\max_{u \not\equiv 0} |S(u, \nu; q)| \ge \sqrt{q - 1/(q-1)}$, confirming $\rho = 1/2$ is the sharp limit of per-$q$ termwise completion bounds on short slanted strips. *(See **Minor-2** and **Minor-3** below.)*
   - For F1.7: Re-derived from scratch. Because each $\mathcal{W}(R_i)$ is prefix-free, the concatenated even-length word $\mathbf{a} = \mathbf{a}_1 \cdots \mathbf{a}_{k-1}$ uniquely recovers $(\mathbf{a}_1, \dots, \mathbf{a}_{k-1})$, so $(p(\mathbf{a}), q(\mathbf{a})) \mapsto (\mathbf{a}_1, \dots, \mathbf{a}_{k-1})$ is injective with zero multiplicity. Induction on $q(\mathbf{u})q(\mathbf{v}) \le q(\mathbf{u}\mathbf{v}) \le 2q(\mathbf{u})q(\mathbf{v})$ yields $q(\mathbf{a}) \in [\prod R_i, 2^{k-2} B_0^{k-1} \prod R_i]$. Applying Hölder-$(2m, \frac{2m}{2m-1})$ to $S_{\mathbf{b}}$, using $\|g_{\mathbf{b}}\|_\infty \le w(\mathbf{b})$ and Gallagher–Fejér, yields $S_{\mathbf{b}} \ll (C_F N(\Delta) T^{1-s}/\Delta)^{1/(2m)} w(\mathbf{b})^{1 - 1/(2m)}$; applying Hölder-$(\frac{2m}{2m-1}, 2m)$ over $\mathbf{b} \in \mathcal{W}_2$ with $|\mathcal{W}_2| \le 2 B_0^2 \Delta$ cancels $\Delta$ identically, leaving $(2 B_0^2 C_F N(\Delta) T^{1-s})^{1/(2m)}$. Exact invariance holds across all three geometries.

---

### 2.4 Proposition F1.8(A)–(B): Pole-Free and General Rational Functions $R = P/Q$

Reconstructed every step (`constructive-modular-boundaries.md`, lines 204–249) and checked all edge cases:

1. **Proposition F1.8(A) (pole-free $R = P/Q$ on $[0, 1]$):**
   - **Sturm verification on non-squarefree $Q$:** Verified that `sturm_roots_open()` in `scripts/phase27_constructive_modular.py` remains exact even when $Q$ has repeated roots: every polynomial in the Sturm sequence shares the common factor $h = \gcd(Q, Q')$, and since $Q(\mathrm{lo}), Q(\mathrm{hi}) \ne 0 \implies h(\mathrm{lo}), h(\mathrm{hi}) \ne 0$, multiplying all entries by $h(x)$ preserves $V(\mathrm{lo}) - V(\mathrm{hi})$ identically (independently verified on $(2X-1)^2$ and $(X^2+X+1)^2$).
   - **Adaptive bisection $c_Q > 0$ and derivative majorants:** $N_1 = P'Q - PQ'$, $N_2 = N_1' Q - 2 N_1 Q'$, $N_3 = N_2' Q - 3 N_2 Q'$ give exact identities $R' = N_1/Q^2$, $R'' = N_2/Q^3$, $R''' = N_3/Q^4$, yielding $\xi$-independent rational bounds $M_R, L_R, L_R^{(3)}$.
   - **Non-affine Möbius functions $R(x) = (ax+b)/(cx+d)$ ($c \ne 0, ad - bc \ne 0$, pole $-d/c \notin [0, 1]$):** Here $N = ad - bc$ is a nonzero constant ($\deg N = 0$), while $N_2 = -2c(ad-bc) \ne 0$ and $N_3 = 6c^2(ad-bc) \ne 0$, so $R'' \ne 0$ everywhere and $L_R, L_R^{(3)} > 0$. Step 1 handles $\deg N = 0$ cleanly: $|R'| \ge |n_0|/\|Q\|^2$ on $[0, 1]$, and adding $X_6 = \max(1, \lceil \|Q\|^2 / |n_0| \rceil)^{\lceil 1/\theta \rceil}$ ensures $\delta = |\xi|^{-\theta} \le |n_0|/\|Q\|^2 \le |R'(t)|$ everywhere for $|\xi| \ge \bar\xi_0(R)$ (zero excision, $A_1(R) = 0$), while still preserving $\delta = |\xi|^{-\theta} < 1$ so $\delta^{-1} \le \delta^{-2}$ in $|F_q''| \le S_2/q$ and $X_1, X_3, W_0$ remain unchanged. Meanwhile $\max(1, \deg N) = 1$ avoids division by zero in $\eta_R$.
   - **Component count $r_R = \max(\deg N, 2\deg Q) + 1$:** On $[0, 1]$, $Q^2 > 0$, so $\{\xi R' \ge \delta |\xi|\}$ is bounded by roots of $N \mp \delta Q^2$, which is not identically zero (since $R$ is non-affine, $R' \not\equiv \pm \delta$) and has degree $\le D_R = \max(\deg N, 2\deg Q)$, giving at most $D_R + 1 = r_R$ connected components.

2. **Proposition F1.8(B) (general nonconstant $R \in \mathbb{Q}(X)$, including poles in $F_M$):**
   - **Automatic lowest-terms preservation under transport:** For $R_e = P_e / Q_e$ in lowest terms, $D = \max(\deg P_e, \deg Q_e)$, and $\tilde P(t) = (q_n + q_{n-1} t)^D P_e(T_{\mathbf a_e}(t))$, $\tilde Q(t) = (q_n + q_{n-1} t)^D Q_e(T_{\mathbf a_e}(t))$: any root $t_0 \in \mathbb{C}$ with $q_n + q_{n-1} t_0 \ne 0$ maps via $T_{\mathbf a_e}$ to a common root of $P_e, Q_e$ (impossible), while at $t_0 = -q_n / q_{n-1}$ we have $p_n + p_{n-1} t_0 = -1/q_{n-1} \ne 0$ and at least one of $P_e, Q_e$ has degree $D$, so $\tilde P, \tilde Q$ cannot both vanish. Hence $\tilde P/\tilde Q$ is automatically in lowest terms, and $\tilde Q$ is zero-free on $[0, 1]$ since $q_n + q_{n-1} t \ge 1$ on $[0, 1]$.
   - **Affine transport collapse edge case:** A non-affine Möbius map can become affine after cylinder transport (e.g., $R_e(X) = (7X-3)/(1-2X)$ with pole $1/2 \notin \overline{I_{(2,3)}} = [3/7, 4/9]$ transports via $T_{(2,3)}(t) = (3+t)/(7+2t)$ to $R_e(T_{(2,3)}(t)) = t$, independently verified). Because $(\tilde P, \tilde Q)$ is coprime, $\tilde Q$ is constant whenever $R_e \circ T_{\mathbf a_e}$ is affine; line 231 explicitly routes this case to F1.4 ($r = 1$), which holds for C2 and C3 with the same $(\alpha, \beta)$ and $\theta = 0$.
   - **Step 3 cylinder alignment, Lipschitz transfer, and budgets:** For $\overline{I_{\mathbf a_e}}$, $|T_{\mathbf a_e}'(t)| = (q_n + q_{n-1} t)^{-2} \ge (q_n + q_{n-1})^{-2}$ gives $|R_e'(x)| \le M_{R_e \circ T_{\mathbf a_e}}(q_n + q_{n-1})^2 = M_e$. Depth $d \ge \max(1, \max_{e \le E} |\mathbf a_e| - |\mathbf c|)$ forces every sub-cylinder $\mathbf c\mathbf v$ either to extend $\mathbf a_e$ (so $\overline{I_{\mathbf c\mathbf v}} \subseteq \overline{I_{\mathbf a_e}}$, pole-free, exact rational $R_e(x_{\mathbf c\mathbf v})$, finite Lipschitz $\bar L_{e,j} = 16 h_e b_e^{j^2} M_e$) or to be incomparable (disjoint interiors, $\varphi_{e,j^2} = 0$ $\mu$-a.e., exact value $0$). All four rational error budgets sum to $< \delta/2 + \delta/6 + \delta/6 + \delta/6 = \delta$.
   - **Step 4 two-stage limit:** Each $\varphi_{e, j^2}$ (defined as $0$ off $I_{\mathbf a_e}$) is continuous everywhere except possibly at the rational endpoints $\partial I_{\mathbf a_e}$. Since the selected $x \in F_M$ is irrational, $\Psi_T$ is continuous at $x$, giving $\Psi_T(x) \le 1$ for all $T$ and $\Psi(x) \le 1$. Stage 1 (polynomials with $\mathbf a_e = \emptyset$) proves every nonconstant $P(x)$ is normal, forcing $x$ to be transcendental; Stage 2 uses $Q(x) \ne 0$ to find a selected cylinder $I_{\mathbf a} \ni x$ with $\overline{I_{\mathbf a}}$ pole-free, so $(R, \mathbf a, b, h)$ is enumerated and Weyl's criterion gives absolute normality of $R(x)$. Scope correctly excludes the degree-1 cap $M = 4$ ($39/50 < 4/5$).

---

## 3. Detailed Findings

### Critical Findings
None (**0**).

### Major Findings
None (**0**).

### Minor Findings

#### [Minor-1] Sign mismatch in the intermediate completion inequality of Lemma F1.3
- **Location:** `notes/phase27/constructive-modular-boundaries.md`, §F1.3, line 93.
- **Defect:** Line 93 displays
  $$\Big\lvert\sum_{p\in I}^{*}e\Big(\frac{-\nu\bar p}{q}+\alpha p\Big)\Big\rvert\le\frac1q\sum_{u\bmod q}\lvert S(u,\nu;q)\rvert\min\Big(L,\frac1{2\lVert\alpha-u/q\rVert}\Big).$$
  Exact discrete Fourier completion mod $q$ gives $S(u, -\nu; q)$ paired with $\alpha - u/q$, or equivalently $S(-u, -\nu; q) = S(u, \nu; q)$ paired with $\alpha + u/q$. Because $|S(u, -\nu; q)| \ne |S(u, \nu; q)|$ in general, the intermediate inequality as literally written **fails numerically** at $(q, \nu, \alpha, I) = (5, 2, 4/5, [1, 4])$:
  - $\text{LHS} = |S(4, -2; 5)| = 1 + \sqrt{5} \approx 3.236068$,
  - $\text{written RHS} = \frac{1}{5}\sum_{u \bmod 5} |S(u, 2; 5)|\min(4, \frac{1}{2\|4/5 - u/5\|}) \approx 3.143363 < \text{LHS}$,
  - $\text{corrected RHS (with } S(u, -\nu; q) \text{)} \approx 4.802380 \ge \text{LHS}$.
- **Impact:** Does **not** affect the next step $\le \max_u |S(u, -\nu; q)|(3 + \log q)$ or Lemma F1.3(a)–(b), since $\max_u |S(u, -\nu; q)| = \max_u |S(u, \nu; q)|$ and the shifted-grid sum is bounded by $3 + \log q$ uniformly in $\alpha$.
- **Suggested refinement:** Replace $|S(u, \nu; q)|$ by $|S(u, -\nu; q)|$ (or replace $\|\alpha - u/q\|$ by $\|\alpha + u/q\|$) in line 93.

#### [Minor-2] Uncertified auxiliary bound $4/5 > \dim_H F_4$ inside Theorem F1.6(a)
- **Location:** `notes/phase27/constructive-modular-boundaries.md`, §F1.6, line 180.
- **Defect:** Inside Theorem F1.6 (labeled `Paper proof + Finite certificate`), the closing sentence of part (a) asserts *"Even a hypothetical $\rho = 0$ gives $s^*_{\rm tan} = 4/5 > \dim_H F_4$."* However, `scripts/phase27_constructive_modular.py` certifies only `B1`, `B2`, `B3`, `B5`, `B6` — there is **no** exact upper transfer-operator certificate for $(M, s) = (4, 4/5)$ (nor any cited published rigorous upper bound on $\dim_H F_4$). Only the descriptive float table in F1.0 (`0.788946`, explicitly labeled `[finite]` and *"proves nothing"*) supports $\dim_H F_4 < 4/5$.
- **Impact:** Auxiliary remark only; does not affect any certified cap ($13, 11, 7, 4$), any barrier in the table (`B1`–`B3`, `B5`, `B6`), or C6's exact rational comparison $39/50 < 4/5$ (line 152).
- **Suggested refinement:** Either add a 1-line upper certificate `("B7", 4, Fr(4, 5), 256, False, ...)` to `CERTS` in `scripts/phase27_constructive_modular.py` — our independent test confirmed it passes immediately with $\lambda_{\rm cert} = 198287/200000 < 1$, $\min f \approx 0.004527 \ge C_2/(8K^2) \approx 0.000030$, certifying $\mathcal{H}^{4/5}(F_4) = 0$ — or move the comparison outside Theorem F1.6 as a float remark.

#### [Minor-3] Imprecise phrasing of *"for every $q$ that occurs"* in Theorem F1.6(b)
- **Location:** `notes/phase27/constructive-modular-boundaries.md`, §F1.6, line 182.
- **Defect:** Line 182 writes: *"A bound uniform in $u$ is at least $1$ for every $q$ that occurs, because some window contains a point. So the bijection count $W_0 + 1$, with exponent $\rho = 0$, cannot be improved within the architecture."* If *"every $q$ that occurs"* is read as denominators $q(\mathbf{a})$ actually occurring in $F_3$, the note does not prove that $\asymp R_1$ distinct integers in $[R_1, B_0 R_1]$ occur in $F_3$ (indeed $|\mathcal{W}(R_1)|/(B_0 R_1)$ only yields $\gg R_1^{2s-1}$). What actually forces the sum over $q$ to be $\ge c R_1$ (exponent $\rho = 0$) is that GF-46 Step 4 drops membership in $F_M$ and sums a per-$q$ bound over **all** integers $q \in [R_1, B_0 R_1]$ on the full modular hyperbola (where $\varphi(q) \ge 1$ for every $q \ge 2$).
- **Suggested refinement:** Reword to *"for every integer $q \in [R_1, B_0 R_1]$ on the full modular hyperbola (as the architecture drops the $F_M$-restriction and $\varphi(q) \ge 1$)"*.

#### [Minor-4] Minor exposition and script-label details
- **Locations:** `notes/phase27/constructive-modular-boundaries.md` (lines 126–131, 164, 230, 234) and `scripts/phase27_constructive_modular.py` (lines 221–222).
- **Items:**
  1. *Theorem F1.4 threshold proof (line 131):* Explicitly note that $4\alpha + 2\beta > 1$ remains satisfied at the midpoint $\beta = (1 + 2s - 6\alpha)/8$ down to $s > 4/5$ (tangent: $4\alpha + 2\beta = (1 + 2s + 10\alpha)/4 > (7s - 3/2)/4 > 1.025 > 1$) and $s > 3/4$ (bijection: $\alpha = 1/4$, $4\alpha + 2\beta > 5/4 > 1$; and $4\alpha + 2\beta > 1$ is unused at $r = 1$ since $\Delta' = 0$).
  2. *Proposition F1.8(B) Step 3–4 (lines 230, 234):* State that $\varphi_{e,N}(x)$ is defined piecewise as $0$ for $x \notin I_{\mathbf a_e}$ (so poles outside $I_{\mathbf a_e}$ do not create $0 \cdot \text{undefined}$ in Step 4), and clarify that $|\mathbf a_e|$ and $|\mathbf c|$ in $d \ge \max(1, \max_{e \le E} |\mathbf a_e| - |\mathbf c|)$ denote lengths **in blocks** (matching Track C Theorem C5.B).
  3. *Theorem F1.5(3) proof (line 164):* Wall's theorem is invoked only for the bonus remark about $ax + c$ (not for F1.5(3)'s stated conclusion that $x$ is absolutely normal), and is not even needed if one enumerates all degree-1 polynomials $(aX + c, b, h)$ under F1.4 ($r = 1$).
  4. *Script printout (`scripts/phase27_constructive_modular.py`, lines 221–222):* The summary print line in `f1a_thresholds()` still prints `linear elem 9/10, linear Weil 5/6 = 0.833333` without listing the bijection threshold `3/4 = 0.750000` (which is printed on line 194 and certified on lines 197, 603, 608).

---

## 4. Section-by-Section Audit Summary

| Section | Core Claims Audited | Independent Verification | Findings |
|---|---|---|---|
| **F1.1–F1.2** | 2nd-order Chebyshev grid lemma; directed-rounding primitives; $\Sigma(13, 10848, 340009/360000) > 1$ | Re-derived Lemma F1.1; re-certified `C1` in 80-digit directed-rounding `Decimal` | None |
| **F1.3** | Slanted-strip modular-hyperbola bounds (a)–(b) and horizontal-strip bijection (c) | Re-derived Poisson/sinc²/completion; 483 slanted + 2,625 horizontal stress tests; Kloosterman direct checks | **Minor-1** |
| **F1.4** | Curvature $|F_q''| \le S_2/q$, $L' = \lceil q^{(2+\rho)/3}\rceil \le q$, $\tau^2 = 2^\omega * \tau$, $\log^4$ absorption, $(2.5^{\rm tan})$, $r = 1$ bijection | Re-derived every constant & exponent; verified all margins across $r \in \{1, 2, \dots, 10^6\}$ | **Minor-4(1)** |
| **F1.5** | Computable caps $M = 11$ (no input), $M = 7$ (Weil–Estermann), $M = 4$ (degree 1, no input) | Pure integer $Q$-th root re-certification of `C2`, `C3`, `C6`; verified $r=1$ bijection on C2/C3 | **Minor-4(3)** |
| **F1.6** | Optimal barriers $M \le 12, 10, 7, 6, 3$; completion limit $\rho = 1/2$; horizontal-strip optimality | Pure integer $Q$-th root re-certification of `B1`, `B2`, `B3`, `B5`, `B6` (plus extra check on $(4, 4/5)$) | **Minor-2**, **Minor-3** |
| **F1.7** | Multi-block and Hölder-$2m$ invariance in class $\mathfrak{S}(k, m)$ | Re-derived prefix-free uniqueness, $2^{k-2} B_0^{k-1}$ range, and exact $\Delta$-cancellation | None |
| **F1.8** | Pole-free (A) and general (B) rational functions $R = P/Q \in \mathbb{Q}(X)$ at caps $11$ and $7$ | Verified Sturm on non-squarefree $Q$, $\deg N = 0$ / $X_6$ Möbius case, affine transport collapse, alignment, 2-stage Step 4 | **Minor-4(2)** |
| **Script** | `scripts/phase27_constructive_modular.py` (`F1.0`, `F1.A`–`F1.F`, AST check) | Windows run exit 0 (`54,966` assertions match verbatim); independent AST audit (`0` violations) | **Minor-4(4)** |

---

## 5. Verdict

**Verdict: `VALIDATED WITH REFINEMENTS`.**

GF-63 Sections F1.3–F1.8 are mathematically sound: the slanted-strip modular-hyperbola lemma, tangent-strip Fourier decay (breaking GF-54's $M \le 7$ rectangle barrier down to $M = 11$ elementary and $M = 7$ Weil–Estermann for all nonconstant polynomials and rational functions), the zero-Kloosterman degree-1 bijection cap $M = 4$ ($q\|qx\| > 1/6$, zero external inputs), the exact transfer-operator certificates and barriers, and the $k$-block/Hölder invariance theorem all survive from-scratch reconstruction and independent exact verification with **0 Critical** and **0 Major** findings. Applying the **4 Minor** refinements above (fixing the line 93 sign typo, certifying or re-labeling $4/5 > \dim_H F_4$ in Theorem F1.6(a), sharpening line 182's phrasing, and cleaning up the four small exposition/printout items) will bring the manuscript text to full polish.

**Disclaimer:** Cross-model review is not independent human peer review.
