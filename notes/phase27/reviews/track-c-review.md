# Phase 27 Track C — Independent Cross-Provider Adversarial Mathematical Review

**Review date:** 28 November 2026
**Reviewer:** Independent cross-provider review sub-agent (Gemini 4 Neon)
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff` (read-only audit except for this report; no other file modified; nothing committed; Python executed directly on Windows, no WSL)

**Reviewed artifacts:**
- [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) (515 lines)
- [`scripts/phase27_reciprocal_stoneham.py`](../../../scripts/phase27_reciprocal_stoneham.py) (1,219 lines)

**Cross-checked internal dependencies:**
- [`papers/16-computable-badly-approx-normality/paper.tex`](../../../papers/16-computable-badly-approx-normality/paper.tex) (`GF-46` / `GF-54` Theorems 2.3–2.4 = Theorems 4.1 & 5.1)
- [`notes/phase25/nonlinear-and-badly-approx.md`](../../phase25/nonlinear-and-badly-approx.md), [`notes/phase26/classical-constants-and-nonlinear-boundaries.md`](../../phase26/classical-constants-and-nonlinear-boundaries.md) (Lemma 2.0, Cor. 2.3, Props. 2.5–2.6, Thm. 4.1)
- [`notes/stoneham-powers-products.md`](../../stoneham-powers-products.md), [`NormalityChecker/GeneralMassTransfer.lean`](../../../NormalityChecker/GeneralMassTransfer.lean)
- [`docs/registry/GF.toml`](../../../docs/registry/GF.toml), [`docs/registry/ST.toml`](../../../docs/registry/ST.toml), [`docs/registry/LS.toml`](../../../docs/registry/LS.toml), [`docs/registry/CR.toml`](../../../docs/registry/CR.toml), [`docs/benchmarks/classical-constants.toml`](../../../docs/benchmarks/classical-constants.toml), [`docs/benchmarks/arithmetic-families.toml`](../../../docs/benchmarks/arithmetic-families.toml)

> **Cross-model review is not independent human peer review.** This report is an automated adversarial audit performed by an AI model reviewing proofs and certificate scripts authored by another AI model. It does not substitute for refereeing by independent human mathematicians or a formal MathSciNet/zbMATH literature search. Nothing in this review or in Track C changes any benchmark status in `BC-01`…`BC-50`.

---

## Verdict: **`REPAIR REQUIRED`**

| Severity | Count | Summary |
|---|---:|---|
| **Critical** | **0** | None. Every headline theorem (`C1.2`–`C1.4`, `C2.1`–`C2.4`, `C3.1`–`C3.5`, `C4.1`–`C4.4`, `C5.1`–`C5.3`, `C5.A`, `C5.A'`, `C5.B`, `C5.B'`) is mathematically sound at its core, the script has zero float contamination, and every core algebraic/analytic architecture survives adversarial scrutiny. |
| **Major** | **4** | **`M1`** (Finite certificate `C2.4` falsely claims all convergents of $\alpha(2,3)$ in $[2^{10}, 2^{900}]$ pass exponent $12/5$ iff $K \in \{2,3,4,5\}$: `lo6 = P_6/Q_6` terminates the CF early at 735 bits, silently omitting the passing prefix **$K = 6$ at 739 bits** and 2 other convergents); **`M2`** (Headline line 13 and Summary Table line 32 drop `max(c/d, ...)` from $\mu(R(\alpha(b,c))) \le \max(c/d, 1 + cd/(c-d))$, yielding a false bound $5/2 < 3$ for $1/\alpha(2,3)$ itself); **`M3`** (Two concrete proof gaps in §5.2: Lemma `C5.A'(b)` divides by zero when $\deg \rho = 0$ — hitting the mandatory base case $F = Y - X$ — and Theorem `C5.B`'s "runs verbatim" omits cylinder-depth alignment $|\mathbf{c}| + d \ge |\mathbf{a}_e|$ in Step 3(b) and the root-isolation approximation budget replacing Step 3(c)); **`M4`** (Evidence-label/proof-dependency mismatch in Theorem `C2.1(d)`, which invokes transcendence/Roth despite line 110 claiming Roth is used for `(e)` only, plus missing hypotheses $p \nmid b$ and $N \ge 1$ in Theorem `C3.4(2)`). |
| **Minor** | **4** | **`m1`** (Lean 4 blueprint bugs in §6: missing `1 ≤ K` in `stoneham_prefix_coprime`, missing `b ≠ 0, c ≠ 0` in `stoneham_functional`, `ℕ`-subtraction trap in `h_modEq_sq`, cast issues in `padicValRat_g` / `l1_bound`, minor Mathlib v4 syntax); **`m2`** (Theorem `C3.5` proof edge cases for small $N'$ and $p = 2$ order bound); **`m3`** (Precision slips in Prop. `C2.4(3)` exponent $3^{2J}$ vs $3^{J-1}$, Cor. `C2.3` odd-$e$/even-$e$ LTE split, Thm. `C1.2(3)` implicit $s \ge 1$, §5.2 rationality/Kronecker notes, Prop. `C5.2` $\mathbb{Z}[1/b]$ endpoint remark, Closure Matrix Row 5 header vs $K_b$ column); **`m4`** (Citation year Davenport–Erdős–LeVeque `1964` $\to$ `1963`, provisional priority wording on Prop. `C5.2`, prose count `3 × 410` vs actual `4 × 410` on line 249, and three minor script hardening items). |

All four Major findings have crisp, localized repairs; none threatens the validity of the main results.

---

## 1. Classified Findings

### Critical Findings

**None.**

---

### Major Findings

#### `M1` — Finite Certificate `C2.4` silently truncates at $2^{735}$ and misses passing prefix $K = 6$ inside the claimed window $[2^{10}, 2^{900}]$
- **Locations:** [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) line 124; [`scripts/phase27_reciprocal_stoneham.py`](../../../scripts/phase27_reciprocal_stoneham.py) lines 872–912.
- **Defect:** Both the note (line 124) and the script comment (lines 872–873) assert:
  > *"Among its 136 certified convergents with $2^{10} \le q \le 2^{900}$, the convergents satisfying $|\alpha - p/q| < q^{-12/5}$ are **exactly** the prefixes $K = 2, 3, 4, 5$, with denominators of 13, 32, 88 and 251 bits."*
  
  This is **false** as a statement about the convergents of $\alpha(2, 3)$ in $[2^{10}, 2^{900}]$. In the script (lines 874–892), `lo6` is set to the exact rational prefix $P_6 / Q_6$. Because `lo6` equals $P_6 / Q_6$, its continued fraction `A1 = cf(lo6, 400)` **terminates at length 142** right at $P_6/Q_6$ (denominator $Q_6 = 3^6 \cdot 2^{729}$, **739 bits**). Then `ds = A1[:mm - 1]` (with `mm = 141`) drops the final partial quotient, stopping the convergent list `convs` at maximum denominator bit length **735** (`convs[-1][1] < 2^{735}`). No convergent in $(2^{735}, 2^{900}]$ is ever generated or tested, and the script never asserts `convs[-1][1] > 2**900`.
- **Independent verification (using $K = 7$):** Computing the enclosure with `K7 = 7` certifies 314 partial quotients up to $q$ of 2,195 bits ($> 2^{900}$). Inside $[2^{10}, 2^{900}]$, $\alpha(2, 3)$ has **139** convergents (not 136), and **five** of them satisfy $|\alpha - p/q| < q^{-12/5}$: the prefixes **$K = 2, 3, 4, 5, 6$** with denominators of **13, 32, 88, 251, and 739 bits**. Prefix $K = 6$ lies strictly inside $[2^{10}, 2^{900}]$ and passes the test; the 137th convergent has 738 bits (non-prefix, fails), and the 138th is $P_6/Q_6$ (739 bits, passes).
- **Repair:** Either (a) upgrade the certificate in `scripts/phase27_reciprocal_stoneham.py` to `K7 = 7`, add `check(convs[-1][1] > 2**900, ...)`, and update line 124 to report all 139 convergents in $[2^{10}, 2^{900}]$ with passing prefixes $K = 2, 3, 4, 5, 6$ (13, 32, 88, 251, 739 bits); or (b) keep `K6 = 6`, change the stated interval to $2^{10} \le q \le 2^{735}$, and assert `convs[-1][1] >= 2**734`.

#### `M2` — False simplified irrationality-exponent inequality in Headline and Summary Table
- **Locations:** [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) line 13 (Headline) and line 32 (Summary Table).
- **Defect:** Lines 13 and 32 state:
  $$\mu\bigl(R(\alpha(b,c))\bigr) \le 1 + \frac{cd}{c - d} \qquad (1 \le d < c),$$
  dropping the `$\max(c/d, \dots)$` present in Theorem `C2.1(d)` (line 117). The omitted branch is **strictly larger** whenever $c/d > 1 + cd/(c-d)$ — in particular for **every** $c \ge 3$ when $d = 1$ (including the headline constant $1/\alpha(2,3)$, where $\mu = 3 > 5/2 = 1 + 3/2$), and also for higher degrees such as $(c, d) = (10, 2)$ ($\mu \ge c/d = 5 > 7/2 = 1 + 20/8$).
- **Repair:** Replace `$1 + cd/(c-d)$` by `$\max(c/d,\; 1 + cd/(c-d))$` on lines 13 and 32 to match Theorem `C2.1(d)`.

#### `M3` — Two concrete proof/algorithmic gaps in §5.2 (Lemma `C5.A'` and Theorem `C5.B`)
- **Locations:** [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) lines 385–391 (Lemma `C5.A'`) and lines 398–411 (Theorem `C5.B`).
- **Defect (a) — Division by zero in Lemma `C5.A'(b)` when $\deg \rho = 0$ (line 388):**
  Lemma `C5.A'(b)` assigns `$\kappa = 1/\deg \rho$` where $\rho = \operatorname{Res}_Y(G, G_X) \not\equiv 0$. Whenever $\rho$ is a nonzero constant ($\deg \rho = 0$), `1/\deg \rho = 1/0` is undefined. This is not an obscure corner case: it occurs for **every** linear polynomial $F(X, Y) = Y - (c_1 X + c_0)$ (including $Y - X$, which Theorem `C5.B`'s own proof explicitly uses on line 410 to force transcendence of $x$!), as well as nonlinear algebraic curves such as $Y^3 + Y - X = 0$ ($\rho = -1$).
  - *Repair (a):* Define $\kappa_g = 1 / \max(1, \deg \rho)$. When $\deg \rho = 0$, $|\rho(t)| = |\rho_0| > 0$ gives $|g'(t)| \ge |\rho_0|/C > 0$ everywhere on $[0, 1]$, so $\{|g'| < \delta\}$ is empty for $\delta \le |\rho_0|/C$ and covered by $[0, 1]$ for $|\rho_0|/C < \delta \le 1$, giving valid rational data $k_g = 1$, $C_g = \max(1, C/|\rho_0|)$, $\kappa_g = 1$. Also make two brief details explicit in Lemma `C5.A'`: (i) in `(a)`, positive rational lower bounds on $|a_d|$ and $|\operatorname{Disc}_Y G|$ on $[0, 1]$ are computable by dyadic Lipschitz grid search (terminating because Sturm certifies no zeros on $[0, 1]$), and note the sign of $2 - d$ in $|a_d|/|a_d|^{d-1} = |a_d|^{2-d}$ for $d = 1$ vs $d \ge 2$; (ii) in `(c)`, take $r_g = N + 1$ (covering $N = 0$, e.g. $G = Y - X$) and $\delta_g = 1$ when $\deg_\delta \omega = 0$.
- **Defect (b) — Two non-verbatim algorithmic requirements hidden by *"Steps 2–4 of GF-46 Theorem 2.4 then run verbatim"* in Theorem `C5.B` (lines 404–408):**
  1. *Cylinder-depth alignment in Step 3(b):* When evaluating $\widehat{E}(\mathbf{c})$ on a candidate child cylinder $I_{\mathbf{c}}$, active localized terms $(e, j) \in \mathcal{F}$ with $\varphi_{e, j^2} = \mathbf{1}_{I_{\mathbf{a}_e}} |S_{j^2}|^2$ can have $|\mathbf{a}_e| > |\mathbf{c}|$ (i.e., $I_{\mathbf{a}_e} \subsetneq I_{\mathbf{c}}$). Running `GF-46` Theorem 2.4 Step 3(b) verbatim chooses refinement depth $d$ solely from $\bar{L}_{\mathrm{tot}} (5/8)^{2(dL-1)} < \delta/6$, which can leave $|\mathbf{c}| + d < |\mathbf{a}_e|$. On any sub-cylinder $I_{\mathbf{c}\mathbf{v}} \supsetneq I_{\mathbf{a}_e}$, $\varphi_{e, j^2}$ is **discontinuous** across $\partial I_{\mathbf{a}_e}$ and $f_e$ is not even defined outside $I_{\mathbf{a}_e}$!
  2. *Root-isolation approximation budget (replacing `GF-46` Step 3(c)):* Unlike polynomials $P_e(x_{\mathbf{c}\mathbf{v}}) \in \mathbb{Q}$, the branch value $f_e(x_{\mathbf{c}\mathbf{v}})$ at a rational endpoint $x_{\mathbf{c}\mathbf{v}} \in I_{\mathbf{a}_e} \cap \mathbb{Q}$ is generally an algebraic irrational. Evaluating $e(h_e b_e^n f_e(x_{\mathbf{c}\mathbf{v}}))$ requires an explicit rational error budget (e.g., $\delta/6$, taking the role of `GF-46` Step 3(c)'s truncation of $S$): since $|e(h b^n y) - e(h b^n \tilde{y})| \le 2\pi h b^n |y - \tilde{y}| \le 8 h b^{j^2} |y - \tilde{y}|$, isolate the $k_e$-th real root of the square-free rational polynomial $F_e(x_{\mathbf{c}\mathbf{v}}, Y)$ by Sturm bisection to rational tolerance $\varepsilon_{\mathrm{alg}} < \frac{\delta}{96 \max(1, N_{\mathcal{F}}) h_e b_e^{j^2}}$ so that the root-approximation error in $|S_{j^2}|^2$ summed over $\mathcal{F}$ is $< \delta/6$.
  - *Repair (b):* Replace *"run verbatim"* with the explicit three-line modification of Step 3: (i) enforce $d \ge \max(1,\; \max_{e \le E} |\mathbf{a}_e| - |\mathbf{c}|)$ (or handle each $(e, j) \in \mathcal{F}$ by the exact block-tree split: $0$ if $\mathbf{c}, \mathbf{a}_e$ are incomparable, since $\mu$ is nonatomic; subdivide $I_{\mathbf{c}}$ if $I_{\mathbf{c}} \subseteq I_{\mathbf{a}_e}$; rescale by $w(\mathbf{a}_e)/w(\mathbf{c})$ and subdivide $I_{\mathbf{a}_e}$ if $I_{\mathbf{a}_e} \subsetneq I_{\mathbf{c}}$); and (ii) allocate the Step 3(c) $\delta/6$ budget to Sturm root-isolation of $f_e(x_{\mathbf{c}\mathbf{v}})$ to accuracy $\varepsilon_{\mathrm{alg}} < \frac{\delta}{96 \max(1, N_{\mathcal{F}}) h_e b_e^{j^2}}$.

#### `M4` — Proof/evidence-label mismatch in Theorem `C2.1(d)` and missing hypotheses in Theorem `C3.4(2)`
- **Locations:** [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) lines 110, 115–122 (`C2.1(d)`); lines 9, 241 (`C3.4(2)`).
- **Defect (a) — Theorem `C2.1(d)` (lines 110 & 122):**
  Line 110 labels Theorem `C2.1` as **`External input Roth 1955 for (e) only`**, yet the proof of `(d)` on line 122 states *"using $Q(\alpha) \neq 0$ since $\alpha$ is transcendental"* — invoking part `(e)` (Roth 1955) — and also relies implicitly on $R'(\alpha) \neq 0$ (which again uses transcendence; for $c = 2$, Roth does not even prove transcendence!). Furthermore, the statement of `(d)` does not specify that $R = P/Q$ is nonconstant (with reduced degree $d$).
  - *Repair (a):* State that $R = P/Q \in \mathbb{Q}(X)$ is nonconstant in lowest terms, and make the proof of `(d)` genuinely zero-external-input (preserving line 110's label): for $c = 2, d = 1$, `(d)` reduces to `(c)` (Möbius); for $c \ge 3$ and $1 \le d < c$, elementary Liouville's theorem combined with $\mu(\alpha) = c$ forces $\deg_{\mathbb{Q}}(\alpha) \ge c > d$, immediately implying $Q(\alpha) \ne 0$ and $R(\alpha) \notin \mathbb{Q}$. If $R'(\alpha) = 0$ (which can occur only when $\deg(P'Q - PQ') \le 2d - 2 \ge c$, so $d > c/2$), let $m \in \{2, \dots, d\}$ be the vanishing order of $R(X) - R(\alpha)$ at $\alpha$; then $|R(\alpha) - R(P_K/Q_K)| \asymp \tau_K^m = v_K^{-mc/d + o(1)}$, which yields $\mu(R(\alpha)) \ge mc/d > c/d$ and, since $m \le d$ and $d > c/2$, $mc/d \le c < 1 + cd/(c-d)$ and $1 + c/(mc/d - 1) < 1 + cd/(c-d)$, so Lemma `C2.1` yields the same upper bound without Roth or transcendence!
- **Defect (b) — Theorem `C3.4(2)` (line 241 & line 9):**
  Line 241 asserts without coprimality or index hypotheses: *"and for $1/\alpha(b, p)$ the shifted dense prefix has denominator exactly $p^{N-1}$."* This is **false** at $N = 0$ (where the prefix is $p b^p \in \mathbb{Z}$, denominator $1 \neq p^{-1}$) and **false** whenever $p \mid b$ (where the prefactor $b^p$ cancels powers of $p$ from $p^{N-1}$; e.g., at $b = p = 3, N = 2$, the shifted prefix is an integer, denominator $1 \neq 3$). (The script avoids both by guarding `if n >= 1:` on line 962 and testing only $p \nmid b$.)
  - *Repair (b):* State explicitly **$N \ge 1$ and $p \nmid b$** in Theorem `C3.4(2)` (and `N \ge 1` on line 9).

---

### Minor Findings

1. **`m1` — Lean 4 blueprint edge cases and coercion traps in §6 (`notes` lines 422–459):**
   - `stoneham_prefix_coprime` (line 457) omits `(hK : 1 ≤ K)`: at `K = 0`, `P b c 0 = 0`, so `Nat.Coprime 0 b` is **false** for every `b ≥ 2`.
   - `stoneham_functional` (line 458) omits `(hb : b ≠ 0) (hc : c ≠ 0)` (required for division in `ℚ`/`ℝ`).
   - `h_modEq_sq` (line 435) writes `1 - p ^ (p - 1) * ((n : ℤ) - p).toNat`, where `1`, `p ^ (p - 1)`, and `(...).toNat` are all `ℕ`; in Lean 4 this elaborates as truncated `ℕ`-subtraction (evaluating to `0` for `n > p`) unless explicitly cast to `ℤ`: `(1 : ℤ) - (p : ℤ) ^ (p - 1) * (((n : ℤ) - p).toNat : ℤ)`.
   - `padicValRat_g` (line 442) writes `-n` for `n : ℕ` (needs `-(n : ℤ)`), and `l1_bound` (line 444) should cast `((c : ℚ) - 1) / ((c : ℚ) - 2)` to prevent `ℕ`-division.
   - Minor Mathlib 4 syntax polish: `PowerSeries.coeff r` (no explicit `ℚ` arg in recent Mathlib), `∑ i ∈ ...` (rather than `in`), and `h` is computable by well-founded recursion (does not need `noncomputable`).

2. **`m2` — Small-$N'$ and $p = 2$ polish in the proof of Theorem `C3.5` (`notes` line 259):**
   - The proof applies $|y - S_{N'}| \ge (p^{N'} b^{\kappa_0 N'})^{-\mu'}$ *"for large $N'$*", obtains $N' \le N_1$, and sets $n_0 := \mu' \kappa N_1$. To exclude the finitely many small $N' \le N_{\mathrm{small}}$ (including $N' = 0$, and $N' = 1$ for $1/\alpha$, where the periodic part is degenerate), explicitly set $n_0 := \max\bigl(\mu' \kappa N_1,\; \max_{0 \le N' \le N_{\mathrm{small}}} \lceil -\log_b |y - S_{N'}| \rceil + 1\bigr)$ using irrationality of $y$.
   - For $p = 2$, replace the odd-prime LTE bound $t p^{N'-1-s}$ by Theorem `C3.4(4)`'s $p = 2$ order lower bound $\operatorname{ord}_{2^{M}}(b) \ge 2^{M - s_2}$.

3. **`m3` — Minor mathematical precision details across C1, C2, C5:**
   - **Proposition `C2.4(3)` (`notes` line 176):** States *"the $J$-th power inserts 3-adic denominators of order $3^{2J}$ every $\approx 7.58$ digits."* While $\tau_1^J$ itself has leading 3-adic denominator $3^{2J}$, the actual $J$-th term $24(-24 \tau_1)^J$ cancels $3^{J+1}$ via the factors of $24$, leaving $3$-adic denominator $3^{J-1}$ (consistent with `C3.4`'s $3^{N-1}$).
   - **Corollary `C2.3` (`notes` line 160):** In the LTE argument for $P_K = \ell^e$, split odd $e$ (where $v_2(\ell^e - 1) = v_2(\ell - 1)$ fails immediately for large $K$) from even $e$ (where $v_2(\ell^e - 1) = v_2(\ell^2 - 1) + v_2(e) - 1$, giving $2^{2 \cdot 3^{K-1} - v_2(\ell^2 - 1) + 1} \mid e$). Also note for $1/(1 + b \alpha(b, p))$ on line 166 that $\delta_K \equiv P_K \equiv 1 \pmod{b^{(p-1)p^{K-1}}}$ holds for $K \ge 2$ since $p^K - 1 \ge (p-1)p^{K-1}$.
   - **Theorem `C1.2(3)(b)–(c)` (`notes` lines 68–69):** State `$s \ge 1$` explicitly (inherited from `LS-01` and `GF-11`).
   - **Section 5.2 computability polish (`notes` lines 367, 373, 398, 406):** Note that the entries of $\mathfrak{D}(f)$ are rational for computable $\bar{C}(f)$; note rationalizing $C_f^s \le \max(1, C_f)$ and adding $X_6 = \max(1, \lceil \delta_f^{-1} \rceil)^{\lceil 1/\theta \rceil}$ to $\bar{\xi}_0(f)$ in Theorem `C5.A`; mention Kronecker's algorithm (decidability of irreducibility in $\mathbb{Q}[X, Y]$) in Theorem `C5.B`; and note the Lipschitz constant of $|S_N|^2$ is $4\pi h b^{N-1} \sup|f'| \le 4\pi h b^N \sup|f'|$.
   - **Proposition `C5.2` (`notes` line 359):** In the division-by-$D$ step, add *"modulo the countable null set $\mathbb{Z}[1/b]$"* so that points whose $T_b$-orbit lands on the left endpoint of $I_w$ are explicitly accounted for.
   - **Closure Matrix Row 5 (`notes` line 330):** Row header reads *"Products of algebraically independent normal generators"*, which mismatches Column 5 (`$K_b$`: `✗ GF-08`, since elements of $K_b$ are not normal, and `GF-08` constructs $U, V \in K_b$ with $UV \notin K_b$ via squaring $x = U + V$). Reword to *"Products of algebraically independent elements"* and note sparse-digit perturbation gives algebraic independence of $U, V \in K_b$.

4. **`m4` — Literature precision, prose count slip, and minor script hardening:**
   - **Citation year (`notes` lines 349, 473):** Davenport–Erdős–LeVeque is **1963** (*Michigan Math. J.* **10** (1963), 311–314), not `1964`.
   - **Provisional priority phrasing on Prop. `C5.2` (`notes` line 43):** Closure of disjunctivity under rational affine maps is a classical result (e.g., Hertling 2002; Bugeaud 2012); change *"a new elementary proof"* on line 43 to *"a self-contained elementary proof"* (aligning with line 476's provisional-priority disclaimer).
   - **Prose count undercount (`notes` line 249):** Writes `$3 \times 410$ checks` for `C3.4` shifted prefixes, whereas the script actually runs **`4 × 410`** checks (integrality, mod $p$, exact denominator $p^N$, mod $b^{p-1}$). Section 8's total (`20,509`) correctly counts all `4 × 410`.
   - **Script hardening (`scripts/phase27_reciprocal_stoneham.py`):**
     - Line 822 (`C2.2` recurring primes): `zeros` checks only cycle states (`i + 1 >= start`), not pre-period states, while line 138 of the note asserts the 12 primes *"never divide any $P_K$"*. Our independent check verified zero pre-period hits (`pre_zero_only = []`), so the note is factually correct; adding `all(st[0] != 0 for st in seq)` makes the script directly certify the stronger claim.
     - Line 1101 (`C5.3` algebraic example): `range(dY)` works for the monic sample $G$ ($e_X = 2 < d_Y = 3$), whereas a general polynomial with nonconstant $a_d(X)$ needs `range(dY + 1)`.
     - Line 855 (`C2.3` run bound): checks the weaker integer bound `L <= Mn + Mn.numerator.bit_length()` (explicitly disclosed on note line 158); our independent check verified the exact inequality $L \le M_N + \log_2 M_N$ (`4^(L - Mn) <= Mn^2`) on all 2,512 runs.

---

## 2. Protocol-by-Protocol Verification Record

### 2.1 Script Execution, Count Comparison & Independent AST Float Audit
- **Execution (Windows, Python 3.13, no WSL):** `python -B scripts/phase27_reciprocal_stoneham.py` exited **`0`** in **`4.05 s`** (internal timer `3929 ms`: C1 18 ms, C3 106 ms, C4 156 ms, C2 1520 ms, C5 1987 ms).
- **Verbatim count comparison:** Every group total and `[encl]` count matches Section 8 (`notes` lines 486–496) identically:
  - `C1`: **783** (`0` `[encl]`), `C2`: **4,399** (`453` `[encl]`), `C3`: **20,509** (`410` `[encl]`), `C4`: **9,291** (`21` `[encl]`), `C5`: **5,028** (`0` `[encl]`), `AST`: **8** (`0` `[encl]`).
  - **TOTAL:** **40,018** assertions, of which **884** `[encl]`. Largest counters: `C3.1` (8,547), `C4.2` (8,100), `C3.3` (5,838), `C5.2` (4,124), `C3.2` (3,326). All printed decimal enclosures, orders, prime counts (`154`/`12`), and `[finite]` measurements match the prose verbatim (noting only the minor `3 × 410` vs `4 × 410` prose slip in `m4` and the `C2.4` truncation defect in `M1`).
- **Independent AST + tokenizer float audit:** Parsing `scripts/phase27_reciprocal_stoneham.py` independently with Python's `ast` and `tokenize` modules confirms:
  - **0** `float` or `complex` AST constants; **0** numeric tokens containing `.`, `e`/`E`, or `j`/`J`;
  - **0** calls to `float`, `round`, `complex`, `Decimal`, `eval`, or `exec`;
  - **Only 1** true division (`/`) in the entire file: `Fr(a) / Fr(b)` inside `fq()` (line 37);
  - All 5 `pow()` calls are 3-argument modular `pow(base, exp, mod)`; all 197 `**` operations use nonnegative integer exponents (verified all 26 containing `-` in the exponent expression);
  - Imports limited strictly to `fractions.Fraction`, `math.{gcd, isqrt}`, `pathlib.Path`, `ast`, `sys`, `time`.
  - **AST Audit Verdict: PASS** (zero floating-point contamination).
- **Auxiliary algorithm check:** `sturm_count` (lines 233–257) was tested on polynomials with repeated roots, roots at `lo`, `hi`, both endpoints, and degenerate intervals `[lo, lo]`, passing all edge cases. Deterministic Miller–Rabin threshold `3317044064679887385961981` (first 13 primes, Sorenson–Webster 2017) cleanly covers all certified factors of $P_2, P_3, P_4$ (largest factor $8.92 \times 10^{14} \ll 3.32 \times 10^{24}$).

### 2.2 Deep Adversarial Audit of Theorem `C5.B` (Extension of `GF-54` to Rational & Algebraic Functions)
1. **Pole/ramification avoidance & cylinder localization — SOUND:**
   The construction avoids dynamic pole-skipping completely by placing **every** valid quintuple $e = (F, \mathbf{a}, k, b, h)$ (with $a_d \operatorname{Disc}_Y F \ne 0$ on $\overline{I_{\mathbf{a}}}$, decidable by Sturm sequences) into a single global $L^2$ potential $\Psi = \sum_e \sum_{j \ge J_e} \mathbf{1}_{I_{\mathbf{a}}} |S_{j^2}|^2$. Crucially, the polynomials $F(X, Y) = Y - P(X)$ with $\mathbf{a} = \emptyset$ already force every nonconstant $P(x)$ to be normal, hence irrational, so **$x$ is transcendental over $\mathbb{Q}$**. Therefore $x$ automatically avoids every zero of $a_d \operatorname{Disc}_Y F$ for every irreducible $F \in \mathbb{Q}[X, Y]$ ($\deg_X, \deg_Y \ge 1$). Since the nested selected block cylinders $I_m \ni x$ shrink to $x$, some $\overline{I_{\mathbf{a}}} \ni x$ avoids all poles and branch points of $F$; its corresponding $e$ turns on with $\mathbf{1}_{I_{\mathbf{a}}}(x) = 1$, and because $x$ is irrational it is never a cylinder endpoint, so every finite partial sum $\Psi_T$ is continuous at $x$, giving $\Psi(x) \le 1$.
2. **Multi-valuedness and real-algebraic coefficients — SOUND:**
   Because $a_d \operatorname{Disc}_Y F$ has no zero on the compact connected interval $\overline{I_{\mathbf{a}}}$, no root escapes to $\infty$ and no complex conjugate pair collides on the real axis inside $\overline{I_{\mathbf{a}}}$. Hence the real roots form a constant number $r_{\mathbb{R}}$ of disjoint, globally ordered real-analytic graphs $f_1 < \dots < f_{r_{\mathbb{R}}}$ covering **every** real root of $F(x, Y) = 0$. Any real $y$ algebraic over $\mathbb{Q}(x)$ and not over $\mathbb{Q}$ has an irreducible primitive minimal polynomial $F \in \mathbb{Q}[X, Y]$ with $\deg_X, \deg_Y \ge 1$ (since $x$ is transcendental), and any nonconstant $R \in \overline{\mathbb{Q}}_{\mathbb{R}}(X)$ produces such a $y$.
3. **Resultant, derivative, and component bounds (Lemma `C5.A'`) — SOUND AFTER `M3(a)` REPAIR:**
   - Independent derivation confirms $|G_Y(t, g)| \ge |a_d| \sqrt{|\operatorname{Disc}_Y G|} / (|a_d|^{d-1} (2B)^{\binom{d-1}{2}})$ identically for all $d \ge 1$.
   - Formal-degree Sylvester resultant identity $\operatorname{Res}_Y^{(d, e_H)}(G, H) = a_d(t)^{e_H} \prod_{i=1}^d H(t, y_i)$ holds even where the leading coefficient of $H$ vanishes (verified algebraically and in Python), giving $|\rho(t)| \le C |g'(t)|$ and $R(t, 0) = a_d(t)^{e_H - e_X} \rho(t) \not\equiv 0$, so some $t$-coefficient $\omega_j(\delta)$ has $\omega_j(0) \ne 0$ and Cauchy's root bound yields $\delta_g > 0$.
   - Defect caught: `1 / \deg \rho` divides by zero when $\deg \rho = 0$ (`M3(a)`), hitting $Y - X$ itself.
4. **Interaction with `GF-46` Theorem 2.3 / `GF-54` — SOUND AFTER `M3(b)` REPAIR:**
   - Checked line-by-line against Paper XVI Theorems 4.1 & 5.1: every step of Theorem 4.1 (`GF-46` Thm. 2.3) depends on $P$ solely through admissibility data $\mathfrak{D}(f)$ (Steps 1–5 verified; the five inequalities `(2.5)` are independent of $\kappa_f$, and midpoints $(33/76, 11/304)$ and $(27/68, 43/816)$ with $\eta = 1/4864, 1/4896$ at $\kappa = 1/2$ were independently verified in exact `Fraction` arithmetic).
   - Transport $G(t, Y) = (q_n + q_{n-1} t)^{d_X} F(T_{\mathbf{a}}(t), Y)$ preserves irreducibility, $\deg_t G = d_X \ge 1$, and nonvanishing of $\tilde{a}_d \operatorname{Disc}_Y G$ on $[0, 1]$, and exact self-similarity $\mu|_{I_{\mathbf{a}}} = w(\mathbf{a}) (T_{\mathbf{a}})_* \mu$ reduces $\int \varphi_{e,N} d\mu$ directly to Theorem `C5.A`.
   - Defect caught: `GF-46` Theorem 2.4 Step 3 does **not** run verbatim without cylinder-depth alignment ($|\mathbf{c}| + d \ge |\mathbf{a}_e|$ or $I_{\mathbf{c}} \cap I_{\mathbf{a}_e}$ reduction) and an explicit Sturm root-isolation tolerance budget for $f_e(x_{\mathbf{c}\mathbf{v}})$ (`M3(b)`).

### 2.3 Deep Audit of `C3` (Reciprocal Stoneham Coefficient Theorem)
- Independently re-derived all of `C3.1`–`C3.5` and verified via direct power-series inversion of $A(u)$ (without using the $h_n$ recursion) for $c \in \{2, 3, 4, 5, 6, 7, 11\}$ up to $n = 250$:
  - $c^n g_n \in \mathbb{Z}$, $h_n \equiv (-1)^n \pmod c$, reduced denominator exactly $c^n$ — **CONFIRMED**.
  - Higher congruences for odd primes $p \in \{3, 5, 7, 11\}$: $h_n \equiv (-1)^n \pmod{p^{p-1}}$, $h_n \equiv (-1)^n (1 - p^{p-1}(n - p)_+) \pmod{p^{2p-2}}$ (sharp at $n = p + 1$ mod $p^p$); $p = 2$: $h_n \equiv 1 \pmod 4$ for $n \ge 2$ — **CONFIRMED**.
  - Eventual periods of $h_n \bmod p^k$ (`p=3`: `2,2,6,18`; `p=5`: `2,2,2`; `p=2`: `1,1,2,4,8`): independently verified state recurrence lengths (`deg = 1,1,4,4` / `1,1,1` / `1,3,3,3,7`) so the reported periods are exact for all $n \ge 450$, not merely on $[450, 900]$ — **CONFIRMED**.
  - Analytic bounds: elementary $\ell^1$ proof $\sum |g_n| \le (c-1)/(c-2)$ ($c \ge 3$), natural boundary $|u| = 1$ via Hadamard's gap theorem and $|G| \ge (c-1)/c$, $c = 2$ zero at $u = -1$ and Cauchy bound on $|u| = 1/2$ (`7177/10000`), identity $1/\alpha(2,3) = 24 \sum h_n / 192^n$ (verified to $< 64^{-80}$) — **CONFIRMED**.
  - Gaps caught: missing hypotheses $p \nmid b$ and $N \ge 1$ in `C3.4(2)` (`M4(b)`) and small-$N'$ / $p = 2$ polish in `C3.5` (`m2`).

### 2.4 Deep Audit of `C2` ($1/\alpha(2,3)$ Exponent, Run Bound, Prefix Arithmetic)
- Independently re-derived Lemma `C2.0`, Lemma `C2.1`, Theorem `C2.1`, Theorem `C2.2`, Theorem `C2.3`, Corollary `C2.3`, Proposition `C2.4`, and the Mahler Möbius chain:
  - $\mu(\alpha(b,c)) = c$ ($c \ge 3$), isolated-approximant exponent $(2c-1)/(c-1)$ ($5/2$ for $c = 3$), $\mu(1/\alpha(2,3)) = 3$ — **CONFIRMED**.
  - Explicit base-$b$ run bound $L \le M_N + \log_b M_N$ with $M_N = \max(c^2, \frac{c}{c-1}(N+c+4))$: re-derived line-by-line (including exact $\lfloor b^N y \rfloor \le c b^{N+c} - 1 \implies A \le (b-1) c b^{N+c}$, $2(b-1)\alpha < 1$, and $8(b-1) \le b^4$) and verified in exact form `4^(L - Mn) <= Mn^2` on all 2,512 certified binary runs — **CONFIRMED**.
  - Base-$b'$ exception set in $2 \le b' \le 20$: independently computed the prime-to-6 part of $b'(b'-1)$ for all $2 \le b' \le 20$; the exact bases where it is **not** $1$ or a prime power are indeed $\{11, 14, 15, 20\}$ (prime-to-6 parts $55 = 5\cdot 11$, $91 = 7\cdot 13$, $35 = 5\cdot 7$, $95 = 5\cdot 19$). Constant $1/\log_2(5/2) = 0.75647079\ldots$, $1/\log_2 3 = 0.63092975\ldots$, base-6 zero-run constant $\log(4/3)/\log 6 = 0.160558\ldots$, and $\log_2 192 = 7.58496\ldots$ all match — **CONFIRMED**.
  - Prefix arithmetic & recurring primes: independently verified $P_2, P_3, P_4$ factorizations, orders, $5 \mid P_K \iff 4 \mid K$, $7 \mid P_K \iff 6 \mid K$, and the exact partition `154` infinitely often / `12` never (all $\equiv 1 \pmod 9$, zero pre-period hits) among the 166 primes in $[5, 1000]$ — **CONFIRMED**.
  - Defects caught: `C2.4` early truncation missing $K = 6$ (`M1`), Headline/Table omission of `max(c/d, ...)` (`M2`), `C2.1(d)` Roth/transcendence dependency mismatch (`M4(a)`), and minor precision notes in `C2.3`/`C2.4(3)` (`m3`).

### 2.5 Deep Audit of `C4` ($C_{p,b}$), `C1` (Coefficient Inversion), and `C5.1` ($8 \times 5$ Closure Matrix)
- **`C4` ($C_{p,b}$):** Re-derived $m b^m L_m = A(z^m)$, Fubini/Lambert form $c_r = -\sum_{n \mid r, c \nmid r/n} g_n$, exact congruence $c^r c_r \equiv (-1)^{r+1} \pmod c$ with reduced denominator $c^r$ (verified independently via direct $A^{-1}$ for $c \in \{2,3,4,5,6,7,11\}$, $r \le 120$), and both $p = 2$ tail bounds in `scripts/phase27_reciprocal_stoneham.py` lines 633 & 651 (verified exact). Independently computed all **7** constants $C_{p,b}$ directly from $L_m$ to $< 10^{-38}$ outward-rounded enclosures; all **30 decimal digits** match Table §4.4 verbatim.
- **`C1` (Coefficient-inversion duality):** Re-derived Theorem `C1.2` (verified `GF-13` `GeneralMassTransfer.lean`, `ST-08`, `LS-01`, `GF-11`, `ST-01` compatibility), Proposition `C1.3` ($D_\infty(b/(b-1)^2; b) = 1/(b-1)$), and Proposition `C1.4` (verified all 5 exact rational limits $2/3, 4/7, 11/20, 5/6, 100/111$ by both Niederreiter's formula and brute-force interval discrepancy over all endpoint pairs).
- **`C5.1` ($8 \times 5$ Closure Matrix, Prop. `C5.2`, Prop. `C5.3`):** Audited all 40 cells plus comparison row:
  - **Proposition `C5.2` (disjunctivity under rational affine maps):** All four steps (residue classes via $(w 0^k)^P$, translation by $s$, multiplication by $A \in \mathbb{Z} \setminus \{0\}$, and division by $D \ge 1$ via $T_b$-invariance and Lebesgue nullity of $X_w$) are sound (noting the trivial $\mathbb{Z}[1/b]$ endpoint remark in `m3`).
  - **Proposition `C5.3` (products of algebraically independent normal generators):** Verified $\operatorname{tr.deg}_{\mathbb{Q}} \mathbb{Q}(x, z/x) = \operatorname{tr.deg}_{\mathbb{Q}} \mathbb{Q}(z, x) = 2$ since $z = \sum b^{-k!}$ is Liouville (transcendental) and $x \notin \overline{\mathbb{Q}(z)}$.
  - **Positive $K_b$ affine closure ($r = A/b^k, s \in \mathbb{Z}[1/b]$):** Re-derived both concentration cases (arc vs complement arc on $\mathbb{T}$) and verified wrap-around under $\times A$ still forces $D_N(Az; b) \to 1$.
  - **`Ext` cells (Kaufman 1984; Mosquera–Shmerkin 2018):** Verified $g'' \ne 0$ for $\sqrt{1+t}$ and $1/(1+t)$ on $[0, 1]$, and verified that avoiding any aligned $k$-block $w$ in base $2$ forces the unaligned word $(w 0^r)^k$ ($\gcd(|w|+r, k)=1$) to be globally absent, ensuring non-disjunctivity. Honestly flagged as `External input (quoted and not re-verified)`.

### 2.6 Evidence Labels, Benchmarks, and Lean Blueprint Check
- **Evidence labels:** Generally disciplined (`Paper proof`, `Finite certificate`, `External input`, `Open`), with `[finite]` digit statistics cleanly separated from theorem proofs and cross-model review disclaimer prominently stated on lines 20 and 515. One label mismatch caught and logged in `M4(a)` (`C2.1(d)` invoking Roth via transcendence despite `Roth 1955 for (e) only`).
- **Benchmarks (`BC-01`…`BC-50`):** `git diff docs/benchmarks/classical-constants.toml docs/benchmarks/arithmetic-families.toml` confirms **zero** benchmark changes from Track C; all 50 classical constants are untouched.
- **Lean blueprint (§6, Track H4 Priority #5):** Mathematically faithful to C3/C4/C2, with five concrete edge-case/coercion fixes logged in `m1` that should be applied before handing the specs to Track H4.

---

## 3. Concrete Repair Checklist

1. **Fix `M1` (`C2.4` certificate):** Upgrade `scripts/phase27_reciprocal_stoneham.py` lines 874–912 to `K7 = 7`, assert `convs[-1][1] > 2**900`, and update `notes` line 124 to report all **139** convergents in $[2^{10}, 2^{900}]$ with passing prefixes **$K = 2, 3, 4, 5, 6$** (13, 32, 88, 251, 739 bits) — or narrow the stated window to $[2^{10}, 2^{735}]$.
2. **Fix `M2` (Headline & Table):** Restore `$\max(c/d,\; 1 + cd/(c-d))$` on `notes` lines 13 and 32.
3. **Fix `M3` (Lemma `C5.A'` & Theorem `C5.B`):** Change `$\kappa = 1/\deg \rho$` to `$\kappa = 1/\max(1, \deg \rho)$` with the explicit $\deg \rho = 0$ branch, clarify rational lower-bound computation and $N = 0$ / $\deg_\delta \omega = 0$ cases in Lemma `C5.A'`; add cylinder-depth alignment ($|\mathbf{c}| + d \ge |\mathbf{a}_e|$ or $I_{\mathbf{c}} \cap I_{\mathbf{a}_e}$ split) and the explicit Sturm root-isolation $\delta/6$ error budget in Theorem `C5.B`.
4. **Fix `M4` (`C2.1(d)` & `C3.4(2)`):** Add "nonconstant" and replace transcendence in `C2.1(d)`'s proof with elementary Liouville ($\deg(\alpha) \ge c > d$) plus the $m \le d$ vanishing-order remark so Roth truly enters `(e)` only; add `$p \nmid b$` and `$N \ge 1$` to `C3.4(2)` (and `$N \ge 1$` on line 9).
5. **Apply Minor fixes `m1`–`m4`:** Fix §6 Lean specs (`1 ≤ K`, `b ≠ 0, c ≠ 0`, `ℤ`-casts in `h_modEq_sq` / `padicValRat_g` / `l1_bound`), add small-$N'$ and $p = 2$ remarks to `C3.5`, correct `3^{2J}` $\to$ `3^{J-1}` in `C2.4(3)`, split odd/even $e$ in `C2.3`, fix `Davenport–Erdős–LeVeque (1963)`, reword Row 5 header and line 43 priority phrasing, fix `3 × 410` $\to$ `4 × 410` on line 249, and harden script lines 822 & 1101.

**Cross-model review is not independent human peer review.**

---

## Post-Repair Verification

**Verification date:** 28 November 2026
**Reviewer:** Independent cross-provider review sub-agent (Gemini 4 Neon)
**Reviewed post-repair artifacts:**
- [`notes/phase27/reciprocal-stoneham-and-algebras.md`](../reciprocal-stoneham-and-algebras.md) (569 lines)
- [`scripts/phase27_reciprocal_stoneham.py`](../../../scripts/phase27_reciprocal_stoneham.py) (1,264 lines)

### Post-Repair Verdict: **`ACCEPT`**

| Severity | Remaining | Status |
|---|---:|---|
| **Critical** | **0** | None. |
| **Major** | **0** | All four Major findings (`M1`–`M4`) cleanly and rigorously resolved with zero regressions. |
| **Minor** | **0** | All four Minor findings (`m1`–`m4`) cleanly resolved; both newly added arguments verified sound. |

### 1. Script Execution, Verbatim Count Check & Independent AST Float Audit

- **Windows execution (direct, no WSL):** `python -B scripts/phase27_reciprocal_stoneham.py` exited **`0`** in **`4.29 s`** wall clock (`4157 ms` internal: `C1` 14 ms, `C3` 100 ms, `C4` 158 ms, `C2` 1710 ms, `C5` 2022 ms).
- **Verbatim match with Section 8 (`notes` lines 540–550):**
  - `C1`: **783** (`0` `[encl]`) — `C1.1: 691, C1.2: 80, C1.3: 12`
  - `C2`: **4,628** (`459` `[encl]`) — `C2.1: 699, C2.2: 330, C2.3: 2522, C2.4: 147, C2.5: 195, C2.6: 13, C2.7: 722` (`[encl]`: `6 + 1 + 1 + 139 + 5 + 1 + 1 + 305 = 459`)
  - `C3`: **20,509** (`410` `[encl]`) — `C3.1: 8547, C3.2: 3326, C3.3: 5838, C3.4: 2798`
  - `C4`: **9,291** (`21` `[encl]`) — `C4.1: 90, C4.2: 8100, C4.3: 261, C4.4: 840`
  - `C5`: **5,028** (`0` `[encl]`) — `C5.1: 398, C5.2: 4124, C5.3: 22, C5.4: 482, C5.5: 2`
  - `AST`: **8** (`0` `[encl]`)
  - **TOTAL:** **40,247** assertions, of which **890** `[encl]`. Largest counters: `C3.1` (`8,547`), `C4.2` (`8,100`), `C3.3` (`5,838`), `C5.2` (`4,124`), `C3.2` (`3,326`). Every total, `[encl]` count, and prose sub-count (`25 + 150` on line 129; `12` on line 145; `4 × 410` on line 256; `20 + 305 + 300 + 61 + 36 = 722` on line 257) matches the script output verbatim.
- **Independent AST + tokenizer float audit (`PASS`):**
  - `0` `float`/`complex` AST constants; `0` numeric tokens containing `.`, `e`/`E`, or `j`/`J`;
  - `0` calls to `float`, `round`, `complex`, `Decimal`, `eval`, or `exec`;
  - Exactly `1` true division (`/`) in the file (line 37 inside `fq()`);
  - All `5` `pow()` calls are 3-argument modular exponentiations; all `206` `**` operations (including all `29` containing `-` in the exponent, plus the short-circuited `e2 <= 0 or 2 ** e2.numerator` on line 862) evaluate exclusively at nonnegative integer exponents;
  - Imports strictly limited to `fractions.Fraction`, `math.{gcd, isqrt}`, `pathlib.Path`, `ast`, `sys`, `time`.

### 2. Finding-by-Finding Post-Repair Audit

- **`M1` — RESOLVED (`notes` line 131; `scripts` lines 879–928):** Upgraded to `K7 = 7` (`P_7/Q_7 < \alpha < P_7/Q_7 + 2 \cdot 3^{-8} \cdot 2^{-6561}`), certifying 314 partial quotients up to a 2,195-bit denominator (independently cross-checked against `K = 8`: all 314 partial quotients agree identically). Explicitly asserts `convs[-1][1] > 2**900`, `len(window) == 139` on $[2^{10}, 2^{900}]$, every convergent decided by the enclosure, and passing convergents equal to the exact set of prefixes $K = 2, 3, 4, 5, 6$ at bit lengths `13, 32, 88, 251, 739`.
- **`M2` — RESOLVED (`notes` lines 13, 32, 117):** Restored `$\max(c/d,\; 1 + cd/(c-d))$` consistently across Headline, Summary Table, and Theorem `C2.1(d)`.
- **`M3` — RESOLVED (`notes` lines 386–457):**
  - *Lemma `C5.A'` (lines 400–408):* `(a)` explicitly details the Sturm + dyadic Lipschitz grid search for rational lower bounds $\ell_a, \ell_D > 0$ and handles the sign of $2 - d$ in $|a_d|^{2-d}$ for $d = 1, d = 2, d \ge 3$ (all three cases verified exact). `(b)` defines $\kappa_g = 1/\max(1, \deg \rho)$ and gives the explicit $D = 0$ branch ($k_g = 1, C_g = \max(1, C/|\rho_0|), \kappa_g = 1$, covering $Y - (c_1 X + c_0)$, $Y - X$, and $Y^3 + Y - X$). `(c)` handles constant $\omega_j$ ($\delta_g = 1$) and $N_G = 0$ ($r_g = N_G + 1 \ge 1$).
  - *Theorem `C5.B` (lines 434–457):* Replaces "runs verbatim" with explicit Step 3 modifications: (i) Step 3(b) imposes cylinder-depth alignment $d \ge \max(1,\; \max_{e \le E} |\mathbf{a}_e| - |\mathbf{c}|)$ alongside $\bar{L}_{\mathrm{tot}} (5/8)^{2(dL-1)} < \delta/6$ (with verified Lipschitz bound $16 h_e b_e^{j^2} M_e$), guaranteeing every sub-cylinder $I_{\mathbf{c}\mathbf{v}}$ either lies inside $I_{\mathbf{a}_e}$ or is interior-disjoint from it ($\varphi_{e,j^2} = 0$ $\mu$-a.e.); (ii) Step 3(c) allocates a $\delta/6$ budget to Sturm root-isolation of $f_e(x_{\mathbf{c}\mathbf{v}})$ to tolerance $\varepsilon_{\mathrm{alg}} = \delta / (96 \max(1, N_{\mathcal{F}}) h_e b_e^{j^2})$, verified to move $|S_{j^2}|^2$ by $< 16 h_e b_e^{j^2} \varepsilon_{\mathrm{alg}} = \delta / (6 \max(1, N_{\mathcal{F}}))$; (iii) total error $\delta/2 + \delta/6 + \delta/6 + \delta/6 = \delta$; (iv) Step 4 explicitly establishes continuity of $\Psi_T$ at the irrational point $x \notin \bigcup_{e \le T} \partial I_{\mathbf{a}_e}$.
- **`M4` — RESOLVED (`notes` lines 9, 110, 115–129, 248, 257; `scripts` lines 936–949, 999–1010):**
  - *Theorem `C2.1(d)`:* Adds "nonconstant" and gives a complete 4-step Roth-free proof using only Lemma `C2.0`, Lemma `C2.1`, elementary Liouville ($\deg_{\mathbb{Q}}(\alpha) \ge c > d$), resultant height bounds, and vanishing-order analysis $1 \le m \le d$ (for $m \ge 2$, $2d - 2 \ge c$ forces $mc/d \le c < 1 + cd/(c-d)$ and $1 + cd/(mc-d) < 1 + cd/(c-d)$; independently checked and verified by `25 + 150` exact script assertions). Preserves line 110's label (`Roth 1955 for (e) only`).
  - *Theorem `C3.4(2)`:* Explicitly states **$p \nmid b$ and $N \ge 1$** (and line 9 states $N \ge 1, p \nmid b$) and proves the exact general denominator formula $p^{\max(0,\; N - 1 - p v_p(b))}$ (verified mathematically since $J'_N \equiv (-1)^N \pmod p$ holds unconditionally even when $p \mid b$, and checked on `36` cases in the script).
- **`m1` — RESOLVED (`notes` lines 469–515):** All Lean 4 blueprint bugs fixed: `(hK : 1 ≤ K)` in `stoneham_prefix_coprime`, `(hb : b ≠ 0) (hc : c ≠ 0)` in `stoneham_functional`, explicit `ℤ`/`ℚ` casts in `h_modEq_sq`, `padicValRat_g`, and `l1_bound`, `h` marked computable, and current Mathlib 4 `∑ ... ∈ ...` and implicit-ring `PowerSeries.coeff` syntax applied.
- **`m2` — RESOLVED (`notes` lines 266–271):** Theorem `C3.5` cleanly splits $N' > N_{\mathrm{small}}$ from $0 \le N' \le N_{\mathrm{small}}$ (using irrationality of $y$) and handles $p = 2$ via $\operatorname{ord}_{2^M}(b) \ge 2^{M - s_2}$ with $s_2 = v_2(b^2 - 1)$ (verified to hold for all odd $b$ and all $M \ge 0$).
- **`m3` — RESOLVED (`notes` lines 68–69, 167, 173, 183, 342, 372, 386–396, 417, 439):** Every precision item fixed: `3^{J-1}` in Prop. `C2.4(3)`, odd-$e$/even-$e$ LTE split in Cor. `C2.3` and $K \ge 2$ note for $1/(1+b\alpha(b,p))$, `$s \ge 1$` in Thm. `C1.2(3)(b)–(c)`, rational data / $\max(1, C_f)$ / $X_6$ / Kronecker's algorithm / Lipschitz bound in §5.2, $\mathbb{Z}[1/b]$ endpoint null set in Prop. `C5.2`, and Row 5 header alignment.
- **`m4` — RESOLVED (`notes` lines 43, 256, 362, 365, 526, 530; `scripts` lines 824–828, 859–863, 1144):** Davenport–Erdős–LeVeque corrected to `1963`; Prop. `C5.2` priority wording softened to "self-contained elementary proof" with provisional-priority note; `3 × 410` fixed to `4 × 410`; script hardened to certify pre-period non-divisibility for all 12 never-dividing primes, exact `4^{L - M_N} <= M_N^2` run bound on all 2,512 binary runs, and `range(dY + 1)` in `C5.3`.

### 3. Verification of Two New Mathematical Additions

1. **All bases $b' = 2^x 3^y$ in Corollary `C2.3` (`notes` lines 14, 167) — SOUND:** Since $\gcd(P_K, 6) = 1$ (Lemma `C2.0(a)`), $\gcd(P_K, b'^n) = 1$ for every $b' = 2^x 3^y$ and $n \ge 0$. Hence $P_K \mid (b' - 1) b'^n$ immediately reduces to $P_K \mid (b' - 1)$, which is impossible once $P_K > b'$ (and $P_K \to \infty$). This strictly extends the prime-to-6-part criterion (covering e.g. $b' = 36$, where $b' - 1 = 35 = 5 \cdot 7$ is not a prime power).
2. **Algebraically independent perturbation $U', V' \in K_b$ with $U'V' \notin K_b$ in Closure Matrix Row 5 (`notes` lines 342, 361) — SOUND:** Starting from `GF-08`'s Moser–de Bruijn factors $U, V \in K_b$ ($r \ge 2$, coefficients in $\{0, 1\}$, support $O(\sqrt{X})$, $UV = b^r/(b^r - 1) \notin K_b$), the perturbation $\varepsilon_S = \sum_{k \in S} b^{-k!}$ ($S \subseteq \mathbb{Z}_{\ge 2}$) is strictly injective (gaps $(k+1)! - k! \ge 4$, no $(b-1)^\infty$ carries). Every cross-term $\varepsilon_S, U\varepsilon_{S_2}, V\varepsilon_{S_1}, \varepsilon_{S_1}\varepsilon_{S_2}$ has nonnegative integer coefficients, support count $O(\sqrt{X}\log X) = o(X/\log X)$, and cumulative mass $O(\sqrt{X}\log X) = O(X)$, hence lies in $K_b$ by `GF-13` (and even `GF-01`). Additivity of $K_b$ via `GF-05` gives $U', V' \in K_b$ and $D_N(U'V') - D_N(UV) \to 0$, so $U'V' \notin K_b$. Since $\mathcal{P}(\mathbb{Z}_{\ge 2})$ is uncountable while $\overline{\mathbb{Q}}$ and $\overline{\mathbb{Q}(U')}$ are countable, uncountably many pairs $(S_1, S_2)$ make $U', V'$ algebraically independent over $\mathbb{Q}$.

### 4. Preservation & Scope Checks

- No benchmark in `BC-01`…`BC-50` was altered by Track C.
- All original 182 lines (35,216 bytes) of this review file remain preserved byte-for-byte above this section.

**Cross-model review is not independent human peer review.**
