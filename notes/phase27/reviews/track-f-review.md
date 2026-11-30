# Adversarial Mathematical Review — Phase 27, Track F

- **Reviewed files:**
  - `notes/phase27/constructive-modular-boundaries.md`
  - `scripts/phase27_constructive_modular.py`
- **Review mode:** Independent cross-provider adversarial mathematical review (direct Windows execution, independent from-scratch re-certification and AST/runtime audit, primary-source check of arXiv:1412.4115v1).
- **Disclaimer:** **Cross-model review is not independent human peer review.**
- **Verdict:** **`REPAIR REQUIRED`**
- **Findings summary:** **2 Critical**, **2 Major**, **8 Minor**.

---

## Executive Summary

Track F contains genuine, substantial mathematical advances whose core breakthroughs survive ruthless scrutiny:

1. **Verified headline breakthroughs (sound):**
   - **F1.1–F1.2 ($M = 13$ elementary rectangle cap):** The second-order Chebyshev grid certificate (Lemma F1.1) and exact directed-rounding enclosure for $\Sigma(13, 10848, 340009/360000) > 1$ (Certificate C1) are completely rigorous and were independently re-certified from scratch using 60-digit directed-rounding `Decimal` arithmetic. The supermultiplicativity argument for upper certificates ($\Sigma(M, L, s) \le \lambda^L$ without requiring monotonicity of $h$) is exact.
   - **F1.3 (Slanted-strip modular-hyperbola lemma):** Re-derived line by line. The Fejér/$\operatorname{sinc}^2$ Poisson summation absorbs arbitrary real slopes $m \in \mathbb{R}$ directly into the linear phase $\alpha = -\nu m / q$ of the incomplete Kloosterman sum without wraparound, slope quantization, or extra $\gcd$/slope factors. Independently stress-tested against exact brute-force counts on 672 adversarial strips across 21 moduli ($2 \le q \le 1260$, $|m| \gg q$, rational slopes sharing factors with $q$, $L = q$, $H \in [10^{-3}, 10q]$): zero failures (max ratio $0.2861$ to the Weil majorant, $0.0710$ to the elementary majorant).
   - **F1.4–F1.6 (General-degree $r \ge 2$ polynomial normality caps $M = 11$ elementary and $M = 7$ Weil–Estermann, plus polynomial barriers $M \le 12, 10, 6$):** Re-derived from scratch. The curvature bound $|F_q''| \le S_2/q$, window optimization $L' = \lceil q^{(2+\rho)/3}\rceil \le q$ (eliminating $X_4$), $\tau^2 = 2^\omega * \tau$ divisor-square bound, LP threshold $(4-\rho)/(5-2\rho)$ ($13/14$ elementary, $7/8$ Weil–Estermann), and certificates C2, C3, B1, B2, B5 are **mathematically sound**. GF-54's $M \le 7$ rectangle barrier is genuinely broken for polynomial normality.
   - **F4.1–F4.2 (LLM 2016 shape transposition & $C_1(3)^3$ exclusion):** Directly verified against `arXiv:1412.4115v1` §1 & Theorem 2: $E_q(t) = \sum t^k/(q;q)_k = \prod (1 - q^k t)^{-1}$, so $E_{1/d}(1/d) = P_d$, Theorem 2 bounds $|P_d - d^s/N| \asymp |E_d - N/d^s|$ (runs of $E_d$, not $P_d$), and GF-55 §10 Q3 is genuinely corrected. The $C_1(3)^3$ exclusion $1 \le v \le 9.715 \times 10^{36}$ ($M = 48229$, gap $67$, $e_M = 7$) is independently verified in exact integer arithmetic.
   - **F3.1 remainder diagnosis:** Confirmed that the classical Rosser–Iwaniec $\beta$-sieve has a linear remainder $\sum_{d < D} |r_d|$ already controlled unconditionally at level $X^{1/2}$ by GF-43; no bilinear remainder input is missing.

2. **Blocking defects requiring repair (`REPAIR REQUIRED`):**
   - **C1 (F1.8 — Rational functions $R = P/Q$):** Extending Theorems F1.2 and F1.5 to rational functions fails in GF-46 Theorem 2.4 Step 3 (global Lipschitz discretization breaks whenever $Q$ has a pole in $[0, 1]$, e.g., $\phi^{-1} \in F_M$ for $R(X) = 1/(X^2 + X - 1)$, where $M_R = \infty$ and $|S_{j^2}(x; R)|^2$ is discontinuous) and leaves Step 4 continuity unjustified; the Fourier-decay proof also omits the blow-up of $M_R = \sup_{[0,1]\setminus\widetilde B}|R'|$ in Steps 2–4, and the statement overbroadly includes F1.5(3)–(4).
   - **C2 (F1.6 / Headline — False degree-1 barrier $M \le 4$):** For degree $r = 1$ ($F_q$ constant, $m = 0$, $I = [1, q-1]$), $p \mapsto -\bar p \pmod q$ is a bijection on $(\mathbb{Z}/q\mathbb{Z})^\times$, so the exact horizontal-strip count is trivially $\le \lfloor W_0 \rfloor + 1$ with **zero Kloosterman sums ($\rho = 0$) and zero external inputs** (even Lemma F1.3's own Fourier proof yields only a complete Ramanujan sum $S(0, -\nu; q)$ bounded by $\gcd(\nu, q)$). Thus the degree-1 horizontal-strip threshold is $3/4$ unconditionally — **not** $9/10$ or $5/6$ — and we constructively certify $\Sigma(4, 90, 39/50) > 1$ with strict $r=1, \rho=0$ parameters, refuting Theorem F1.6's claim that absolute-normality caps $M \le 4$ are out of reach of completion-based horizontal/tangent-strip arguments!
   - **M1 (F2.1):** Theorem F2.1 omits the positivity hypothesis $3^{l_1} > 3^{a+2} Y$ (and $A > 0$ for $Y = y_0$); without it, valid inputs such as $y_0 = 5/2, l_1 = 2 \ge a+1$ yield a negative distance bound $-1/2 < 0$, making the deduction $\nu_N(1/x; 3) \not\to \delta_{1/2}$ vacuous.
   - **M2 (F3.1):** The defining system of the $\beta$-sieve in item 4 states only "$F, f \to 1$", omitting the boundary condition $F(s) - f(s) = o(s^{-2\kappa})$ (or $O(e^{-s})$). Without it, $\Psi = F - f$ does **not** decay exponentially and $\beta$ is not uniquely determined (verified numerically at $\kappa = 1, \beta = 2.5$, where $F, f \to 1$ with $s^2\Psi(s) \to C \approx 2.4 \ne 0$).

---

## 1. Script Execution, Verbatim Count Check, and Independent AST/Float Audit

### 1.1 Execution and verbatim comparison
Executed directly on Windows (no WSL):
```powershell
python -B scripts/phase27_constructive_modular.py
```
- **Exit code:** `0`
- **Runtime:** `7.5 s` internal timer (`7.70 s` wall-clock; note reports "about 6.5 s").
- **Section assertion counts (verbatim comparison):**

| Section | Script `[exact]` | Note `[exact]` | Script `[encl]` | Note `[encl]` | Match |
|---|---:|---:|---:|---:|---|
| F1.A | 6 202 | 6 202 | 0 | 0 | Exact |
| F1.B | 0 | 0 | 18 | 18 | Exact |
| F1.C | 24 694 | 24 694 | 2 826 | 2 826 | Exact |
| F1.D | 33 | 33 | 0 | 0 | Exact |
| F1.E | 720 | 720 | 0 | 0 | Exact |
| F2 | 2 021 | 2 021 | 0 | 0 | Exact |
| F3 | 839 | 839 | 0 | 0 | Exact |
| F4 | 304 | 304 | 0 | 0 | Exact |
| AST | 1 | 1 | 0 | 0 | Exact |
| **Total** | **34 814** | **34 814** | **2 844** | **2 844** | **Exact** |

- **Verbatim mismatch found (Minor-1):** `notes/phase27/constructive-modular-boundaries.md` line 344 states *"checks the **41** functions outside the `_float_` zone, which contain all **66** `EX`/`EN` call sites."* The actual script output prints:
  `42 exact-zone functions scanned, 68 EX/EN call sites: no float literal, float(), math.* (except gcd) or '/' outside qdiv`.
- All other printed numerical quantities across F1.C, F1.D, F1.E, F2, F3, and F4 match the prose and tables in `notes/phase27/constructive-modular-boundaries.md` verbatim (up to noted truncation/rounding such as `0.3591` vs `0.359`, `1.5060157` vs `1.50602`).

### 1.2 Independent AST and runtime float-quarantine audit
An independent Python AST walk of `scripts/phase27_constructive_modular.py` verified:
- **46** top-level functions: **4** `_float_*` functions (`_float_cheb_eig`, `_float_mc_xside`, `_float_Ein`, `_float_beta_sieve`) and **42** exact-zone functions.
- **68** `EX`/`EN` call sites, **0** inside `_float_*` functions.
- **0** float literals, **0** complex literals, **0** `float()`/`complex()` calls, **0** `math.*` attributes other than `math.gcd`, and **0** true divisions `/` outside `qdiv` anywhere in the 42 exact-zone functions or module-level code.
- All **55** `**` power expressions in exact-zone code were inspected individually; every exponent is a nonnegative integer (and every 2-argument/3-argument `pow()` call returns an exact `int`).
- **Float quarantine verified:**
  - `_float_cheb_eig` returns integer Chebyshev coefficients `Cs` and integer rational `(lnum, lden)` (plus a formatted string `lamf` used only in `[finite]` printouts); `certify` operates purely in exact `int`/`Fraction`/directed-rounding fixed-point arithmetic on `Cs` and `Fr(lnum, lden)`.
  - `_float_mc_xside` is called only in `f2_heuristic` and printed as `[heuristic]`.
  - `_float_beta_sieve` (and `_float_Ein`) is called only in `f3_euler_theta` for `[finite]` float printouts; its outputs enter no `EX`/`EN` assertion.
  - `time.time()` is used only for timing printouts.
- **Directed-rounding primitives (`atanh_inv`, `ln2_bounds`, `exp_neg`, `powtable`, `cheb_int`, `certify`):** Verified line by line. Every rounding direction (`//` vs `cdiv`) is conservative in the required direction (see Minor-8 for an edge-case guard in `exp_neg` and `certify`).

### 1.3 Independent from-scratch re-certification of C1–C5 and B1–B5
All 10 transfer-operator certificates (`C1`–`C5`, `B1`–`B5`) were independently re-certified from scratch using 60-digit `Decimal` arithmetic with `ROUND_FLOOR`/`ROUND_CEILING` (and conservative $\pm 10^{-55}$ padding on `ln`/`exp`, completely independent of `atanh_inv`/`exp_neg`) and exact `Fraction` Chebyshev evaluation. Every single grid inequality, positivity check, and minimal even $L$ matched:

| Cert | $(M, s)$ | $K$ | $\lambda_{\rm cert}$ | Indep. $\min f$ | Indep. $C_2/(8K^2)$ | Indep. $L$ (digits of $M^L$) | Status |
|---|---|---:|---|---:|---:|---|---|
| C1 | $(13, 340009/360000)$ | 512 | $5000317/5000000$ | `0.0000319` | `0.0000085` | `10848` (`12085` digits) | **Verified** |
| C2 | $(11, 93/100)$ | 256 | $2507777/2500000$ | `0.0015744` | `0.0000336` | `220` (`230` digits) | **Verified** |
| C3 | $(7, 22/25)$ | 256 | $10080301/10000000$ | `0.0041393` | `0.0000322` | `84` (`71` digits) | **Verified** |
| C4 | $(8, 451/500)$ | 256 | $78307/78125$ | `0.0011875` | `0.0000328` | `292` (`264` digits) | **Verified** |
| C5 | $(5, 167/200)$ | 256 | $2503789/2500000$ | `0.0007921` | `0.0000310` | `430` (`301` digits) | **Verified** |
| B1 | $(10, 13/14)$ | 256 | $498667/500000$ | `0.0013442` | `0.0000336` | upper ($\lambda < 1$) | **Verified** |
| B2 | $(6, 7/8)$ | 256 | $31053/31250$ | `0.0032258` | `0.0000321` | upper ($\lambda < 1$) | **Verified** |
| B3 | $(7, 9/10)$ | 256 | $990313/1000000$ | `0.0049001` | `0.0000328` | upper ($\lambda < 1$) | **Verified** |
| B4 | $(4, 5/6)$ | 256 | $483317/500000$ | `0.0171084` | `0.0000310` | upper ($\lambda < 1$) | **Verified** |
| B5 | $(12, 17/18)$ | 256 | $248783/250000$ | `0.0024403` | `0.0000341` | upper ($\lambda < 1$) | **Verified** |

---

## 2. Detailed Findings

### Critical Findings

#### [CRITICAL-1] F1.8 — Computable selection (GF-46 Theorem 2.4 Steps 3–4) fails for rational functions $R = P/Q$ with poles in $[0, 1]$; Fourier-decay proof also omits $M_R$ blow-up and misstates scope over F1.5(3)–(4)

- **Location:** `notes/phase27/constructive-modular-boundaries.md`, §F1.8 (lines 173–181).
- **Claim under audit:** *"Proposition F1.8. Theorems F1.2, F1.4 and F1.5 hold with 'every nonconstant $R \in \mathbb{Q}(X)$' in place of 'every nonconstant $P \in \mathbb{Q}[X]$', with the same thresholds and caps. The construction must also excise poles in addition to critical points."*
- **Mathematical defects:**
  1. **Failure of rational computability of $\mathbb{E}[\Psi \mid I_{\mathbf a}]$ (GF-46 Theorem 2.4 Step 3(2)):** The selection Turing machine of Theorems F1.2 and F1.5 (inherited from GF-46 Theorem 2.4 Step 3) approximates $\mathbb{E}[\Psi \mid I_{\mathbf a}]$ to rational tolerance $\delta$ by truncating to a finite index set $\mathcal F$ and refining $I_{\mathbf a}$ into sub-cylinders using the global Lipschitz majorant $\bar L_{e,j} = 16 h_e b_e^{j^2} M_{P_e}$ of $|S_{j^2}(x; e)|^2$ on $[0, 1]$, then evaluating at rational endpoints $x_{\mathbf a \mathbf v}$. If $R = P/Q \in \mathbb{Q}(X)$ has a real pole inside $[0, 1]$ — including algebraic poles lying inside $F_M$ itself, such as $R(X) = \frac{1}{X^2 + X - 1}$ with pole $\phi^{-1} = [0; 1, 1, \dots] \in F_M$ for every $M \ge 2$, or rational poles such as $R(X) = \frac{1}{2X - 1}$ at cylinder endpoints — then on every cylinder $I_{\mathbf a}$ containing the pole (certainly $I_0 = [0, 1]$ at $m = 0$, and every cylinder covering $\phi^{-1}$):
     - $M_R = \sup_{I_{\mathbf a}} |R'| = \infty$, so no global Lipschitz constant exists;
     - $|S_{j^2}(x; R)|^2$ is discontinuous at the pole (oscillating infinitely often between $0$ and $1$), so no uniform sub-cylinder refinement depth $d$ achieves discretization error $< \delta/6$ on sub-cylinders meeting the pole;
     - endpoint evaluation $R(x_{\mathbf a \mathbf v})$ divides by zero when $Q(x_{\mathbf a \mathbf v}) = 0$.
     Proposition F1.8 addresses only the Fourier-decay step and never modifies GF-46 Theorem 2.4 Step 3.
  2. **Unjustified continuity in GF-46 Theorem 2.4 Step 4:** Step 4 deduces $\Psi_T(x) \le 1$ from $\frac{1}{\mu(I_m)} \int_{I_m} \Psi_T\,d\mu < 1$ via global continuity of $\Psi_T$ on $[0, 1]$. For rational functions with poles in $F_M$, $\Psi_T$ is **not** continuous on $[0, 1]$. Recovering $\Psi_T(x) \le 1$ requires an explicit two-stage deduction: first apply Step 4 to the polynomial-only sub-sum $\Psi_T^{\rm poly}$ (which is continuous on $[0, 1]$) to prove every nonconstant $P(x)$ is normal, hence $x$ is transcendental, hence $Q_e(x) \ne 0$ for all $e \le T$; *only then* is $\Psi_T$ continuous on an open neighborhood of $x$, allowing the passage to the limit $m \to \infty$.
  3. **Omitted $M_R$ blow-up in the Fourier-decay proof (Steps 2–4):** Line 179 states that $|R'| \ge c|\xi|^{-c'\theta'}$ and $|R''|, |R'''| \le C|\xi|^{c''\theta'}$ *"replace $\delta$, $L_P$ and $L_P^{(3)}$ in Steps 1–5′"*. Near a pole of $Q$, the upper bound $M_R = \sup_{[0,1]\setminus\widetilde B}|R'|$ **also** blows up as $O(|\xi|^{2(\deg Q)\theta'})$. This enters $E_{\rm lin}$ (Step 2), $U$ and $T^{1-s}$ (Step 3), and $W_0$ (Step 4). While still absorbable as $O(\theta')$ by choosing $\theta'$ sufficiently small (depending on $\deg P, \deg Q$), omitting $M_R$ leaves the proof of F1.4 for $R \in \mathbb{Q}(X)$ incomplete.
  4. **Overbroad scope over Theorem F1.5:** Proposition F1.8 states that *"Theorems F1.2, F1.4 and F1.5 hold with 'every nonconstant $R \in \mathbb{Q}(X)$'"*, without restricting to F1.5(1)–(2) and the $r \ge 2$ regime of F1.4. Parts F1.5(3)–(4) are degree-1 horizontal-strip caps; non-affine Möbius functions $R(x) = (ax+b)/(cx+d)$ ($c \ne 0$) have $R'' \ne 0$ and cannot use the horizontal-strip threshold.
- **Required repair:**
  1. Explicitly modify GF-46 Theorem 2.4 Step 3 for rational $R_e = P_e/Q_e$: using $|S_{j^2}(y; e)|^2 \le 1$ everywhere and the Frostman bound $\mu(B_\varepsilon(\text{poles})) \le (\sum_{e \le E} \deg Q_e) C_F (2\varepsilon)^s$, choose an explicit rational $\varepsilon > 0$ so that the combined pole-neighborhood contribution to $\mathbb{E}[\Psi_{\mathcal F} \mid I_{\mathbf a}]$ is $< \delta/12$; discard sub-cylinders meeting those rational isolating intervals (whose endpoints are computed by Sturm/root-isolation to rational precision $\varepsilon/2$); on the remaining sub-cylinders, $|Q_e(y)| \ge |q_{e,\rm lead}| (\varepsilon/2)^{\deg Q_e}$ gives a computable rational Lipschitz bound for $|S_{j^2}(y; e)|^2$ (adjusting the sub-budgets to sum to $\delta$).
  2. State the two-stage Step 4 argument (polynomials first $\implies$ transcendence $\implies Q_e(x) \ne 0 \implies$ local continuity of $\Psi_T$ at $x$).
  3. Include $M_R \le C_1 |\xi|^{2(\deg Q)\theta'}$ (alongside $L_R \le C_2 |\xi|^{3(\deg Q)\theta'}$, $L_R^{(3)} \le C_3 |\xi|^{4(\deg Q)\theta'}$, $\delta = c_0 |\xi|^{-(\deg N)\theta'}$ from the product formula, which needs no Sturm/root-separation bounds in Step 1) in Steps 2–5′ and track the explicit dependence of $\theta'$ and $\eta$ on $(\deg P, \deg Q)$.
  4. Restrict Proposition F1.8's scope explicitly to F1.2, F1.4 ($r \ge 2$), and F1.5(1)–(2).

---

#### [CRITICAL-2] F1.6 / Headline / F1.4–F1.5 ($r = 1$) — False optimality barrier for degree-1 absolute normality (`M ≤ 4`); horizontal strips on $[1, q-1]$ need zero Kloosterman sums ($\rho = 0$) and reach $M = 4$ with zero external inputs

- **Location:** `notes/phase27/constructive-modular-boundaries.md`, Headline item 2 (line 6), §F1.4 Step 4′ ($r = 1$, line 104), §F1.5(3)–(4) (lines 136–137), and **Theorem F1.6** (lines 143–154).
- **Claim under audit:**
  - Line 6: *"For absolute normality of $x$ alone (degree one), the horizontal strip gives threshold $(3-\rho)/(2(2-\rho))$. That yields cap **$5$** under Weil–Estermann and cap **$8$** with no external input. Exact barrier certificates show that each new cap is optimal for its counting regime."*
  - Line 153 (Theorem F1.6): *"Each cap in F1.2 and F1.5 is optimal for its regime. In the tangent-strip family every input with $\rho \ge 1/2$ has $s^*_{\rm tan} \ge 7/8$ and $s^*_{\rm lin} \ge 5/6$, because the thresholds increase with $\rho$. Since complete Kloosterman sums of size $\asymp q^{1/2}$ occur, $\rho = 1/2$ is the limit of any count obtained by completion. So polynomial caps $M \le 6$ and **absolute-normality caps $M \le 4$ are out of reach of every completion-based tangent-strip argument**. ... **For degree one, $M = 4$ would need $\rho < 0.27$.**"*
- **Mathematical refutation:**
  For degree $r = 1$ (including $X - S$), $F_q$ is constant ($m = 0$) and $p$ ranges over the **complete** interval $I = [1, q - 1]$ ($L = q - 1$).
  1. **Direct bijection bound ($\rho = 0$, zero external inputs):** Since $p \mapsto -\bar p \pmod q$ is a bijection on $(\mathbb{Z}/q\mathbb{Z})^\times$, each integer $q' \in [F_q - W_0, F_q]$ with $\gcd(q', q) = 1$ corresponds to **at most one** $p \in [1, q - 1]$ with $pq' \equiv -1 \pmod q$. Hence the exact fixed-$q$ count in Step 4′ ($r = 1$) is simply
     $$N = \#\{q' \in [F_q - W_0, F_q] : \gcd(q', q) = 1\} \le \lfloor W_0 \rfloor + 1 \le W_0 + 1,$$
     with **no** Kloosterman sums, **no** $\tau(q)$, **no** $\log q$, and exponent $\rho = 0$!
  2. **Even inside Lemma F1.3's own Fourier-completion proof:** When $m = 0$ and $I = [1, q - 1]$, the inner sum in line 89 is
     $$\sum_{\substack{p \in [1, q - 1] \\ \gcd(p, q) = 1}} e\!\left(\frac{-\nu \bar p}{q}\right) = S(0, -\nu; q),$$
     which is **already complete** — it is a **Ramanujan sum** satisfying $|S(0, -\nu; q)| \le \gcd(\nu, q)$, requiring no $u$-completion and producing **no** non-degenerate Kloosterman sum $S(u, \nu; q)$ of size $q^{1/2}$! Summing over $0 < |\nu| \le q/(2H)$ gives error $\le \frac{\pi^2}{4}\tau(q)$ (exponent $\rho = 0$, zero external inputs). Applying Lemma F1.3 as a black box with $q^{3/4}$ or $q^{1/2}$ artificially inflates an elementary $O(1)$ count to $q^{3/4}$ or $q^{1/2}$.
  3. **Constructive certification of $M = 4$ with zero external inputs:** With $N \le W_0 + 1$, summing over $q \in [R_1, B_0 R_1]$ and multiplying by $R_1^{-2s} T^{1-s}$ gives exponent $1 - s - \alpha$ for the $+1$ term ($\rho = 0$), yielding the unconditional degree-1 threshold
     $$s^*_{\rm lin}(0) = \frac{3}{4} < \dim_H F_4 \approx 0.78895.$$
     Using the repository's own exact certificate engine (`certify`) at $M = 4$, $s = 39/50 = 0.78 > 3/4$, $K = 256$, $\lambda_{\rm cert} = 5035301/5000000$, we verified:
     - $\min f = 0.0037994 \ge C_2/(8K^2) = 0.0000296$, certifying $\Sigma(4, 90, 39/50) > 1$ ($4^{90}$ has only $55$ decimal digits!);
     - $(\alpha, \beta, \theta) = (13/50, 1/8, 0)$ satisfies every strict inequality of the $r = 1, \rho = 0$ system (`lin = 1/50`, `A = 1/100`, `B = 1/25`, `g1 = g5 = 23/100`, $\eta_1 = 1/200$).
     Therefore computable badly approximable absolutely normal numbers (and all-prime series $Z$ as in F1.5(3)) reach **$M = 4$ ($q\|qx\| > 1/6$) with ZERO external inputs** — refuting Theorem F1.6's barrier $M \le 4$ and superseding both $M = 8$ (F1.5(3)) and $M = 5$ (F1.5(4))!
- **Scope note:** This defect does **not** affect the general-degree ($r \ge 2$) polynomial-normality results: for $r \ge 2$, the tangent strips are genuinely slanted ($m = F_q'(p_j) \ne 0$) and short ($L' \ll q$), so general Kloosterman sums $S(u, \nu; q)$ with $u \ne 0$ genuinely occur, and the polynomial caps $M = 13$ (rectangle), $M = 11$ (tangent elementary), $M = 7$ (tangent Weil–Estermann) and their barriers $M \le 12, 10, 6$ are **completely valid**.
- **Required repair:** Replace Step 4′ ($r = 1$) by the elementary bijection count $N \le W_0 + 1$ ($\rho = 0$, threshold $3/4$), upgrade the degree-1 computable cap in F1.5 to **$M = 4$ ($q\|qx\| > 1/6$, zero external inputs)** with an exact certificate at $s = 39/50$ (replacing C4, C5, B3-as-linear-barrier, and B4), and replace the false $M \le 4$ barrier in Theorem F1.6 by the true horizontal-strip barrier **$M \le 3$** ($\mathcal{H}^{3/4}(F_3) = 0$, since $\dim_H F_3 \approx 0.7057 < 3/4$). Also update Theorem F1.7's $r=1$ horizontal-strip remark accordingly (stating clearly that for $r = 1$ the horizontal-strip threshold is $3/4$, independent of Kloosterman bounds).

---

### Major Findings

#### [MAJOR-1] F2.1 — Missing positivity hypothesis $3^{l_1} > 3^{a+2} Y$ renders Theorem F2.1's non-convergence corollary vacuous for small $l_1$

- **Location:** `notes/phase27/constructive-modular-boundaries.md`, Headline item 3 (line 7) and Theorem F2.1 (lines 199–203).
- **Mathematical defect:** Theorem F2.1 assumes $y_0 = A/(2 \cdot 3^a)$ ($A$ odd, $3 \nmid A$), $l_1 \ge a + 1$, $P_1 l_1 \mid l_2$, $l_{k-1} \mid l_k$ with $l_k > l_{k-1}$, $P_{y_{k-1}} \mid l_k$, and $\vartheta < \varrho_1$, and concludes:
  > *"Then the set $\{n : \|3^n y - \frac{1}{2}\| \ge 3^{-a-1} - 3 Y 3^{-l_1}\}$ has lower density at least $(\varrho_1 - \vartheta)/(2 l_1)$. In particular $\nu_N(1/x; 3) \not\to \delta_{1/2}$ for $x = 1/y$."*
  However, the stated hypothesis $l_1 \ge a + 1$ does **not** guarantee $3^{-a-1} - 3 Y 3^{-l_1} > 0$!
  - **Concrete counterexample to the deduction:** Take $y_0 = 5/2$ ($A = 5, a = 0$), $G_k = \Phi_6/\Phi_3$ ($P_1 = 3, Y = y_0 = 5/2$), and $l_k = 2 \cdot 6^{k-1}$ ($l_1 = 2 \ge a + 1 = 1$, $P_1 l_1 = 6 \mid 12 = l_2$, $P_{y_{k-1}} \mid 3 l_{k-1} \mid l_k$, $\vartheta \le 6/25 < 2/3 = \varrho_1$). Every hypothesis of Theorem F2.1 holds, yet
    $$3^{-a-1} - 3 Y 3^{-l_1} = \frac{1}{3} - 3 \cdot \frac{5}{2} \cdot 3^{-2} = -\frac{1}{2} < 0.$$
    Thus the displayed inequality is vacuous ($\|3^n y - \frac{1}{2}\| \ge -\frac{1}{2}$ holds for every $n \in \mathbb{N}$) and does **not** imply $\nu_N(1/x; 3) \not\to \delta_{1/2}$.
  - Additionally, $A > 0$ is omitted from the theorem statement even though the specialization asserts $Y = y_0$ (which requires $y_0 > 0$) and Step (ii) writes $|E| \le y_0 3^{-l_1}$ instead of $|y_0| 3^{-l_1}$.
  - Finally, Step (i) invokes the exact band identity for $m \ge a$ at every stage $k \ge 1$ without recording why the base-3 preperiod of $y_{k-1}$ remains $\le a$ (it does, because $\Phi_d(0) = 1$ implies numerator and denominator of $G_k(3^{-l_k})$ are coprime to $3$, so $v_3(\operatorname{den}(y_k)) = a$ for all $k$, and every survivor has $n \bmod l_k \ge n \bmod l_1 = l_1 - 1 \ge a$).
- **Required repair:** Add $A > 0$ (or replace $y_0$ by $|y_0|$) and the explicit hypothesis $3^{l_1} > 3^{a+2} Y$ (equivalently $3^{-a-1} - 3Y 3^{-l_1} > 0$) to Theorem F2.1 and to Headline item 3, and add one sentence in Step (i) noting $v_3(\operatorname{den}(y_k)) = a$ and $n \bmod l_k \ge l_1 - 1 \ge a$. (Note: for the concrete certified schedule $y_0 = 5/2, l_1 = 8$, $3^8 = 6561 > 22.5$, so all certified instances in F2.1–F2.2 are unaffected.)

---

#### [MAJOR-2] F3.1 — Defining system omits the $F(s) - f(s) = o(s^{-2\kappa})$ / $O(e^{-s})$ boundary condition, making Lemma F3.1's proof invalid as stated

- **Location:** `notes/phase27/constructive-modular-boundaries.md`, §F3.1 item 4 (line 269) and Lemma F3.1 (lines 272–278).
- **Mathematical defect:** Item 4 writes the defining system of $(F, f)$ with the sole asymptotic boundary condition "$F, f \to 1$". Lemma F3.1 then asserts *"Paper proof, given the system in item 4"* and claims in its proof (line 278): *"As $s \to \infty$, $s p(s) \to 1$, $\Phi \to 2$, and **$\Psi$ decays exponentially** while $q$ grows polynomially, so the two constants are $2$ and $0$."*
  - **Why this fails:** The stated DDE with only $F, f \to 1$ does **not** force $\Psi = F - f$ to decay exponentially and does **not** determine $\beta = \beta_\kappa$! For **every** $\beta \ge 1$, integrating $(s^\kappa f)' = \kappa s^{\kappa - 1} F(s-1)$ and $(s^\kappa F)' = \kappa s^{\kappa - 1} f(s-1)$ forward from $F(s) = A s^{-\kappa}$ ($s \le \beta+1$), $f(s) = 0$ ($s \le \beta$) yields $\Phi(s) \to 2$ (fixing $A = A(\beta)$ via $\langle \Phi, p \rangle(\beta+1) = 2$) and $\Psi(s) \sim C s^{-2\kappa} \to 0$ with $C = \langle \Psi, q \rangle(\beta+1) \ne 0$, which still satisfies $F(s) \to 1$ and $f(s) \to 1$!
  - **Constructive numerical check:** At $\kappa = 1$ with the **wrong** parameter $\beta = 2.5 \ne \beta_1 = 2$ (and $A \approx 4.649232$), direct forward integration of the item 4 system gives:
    - $s = 5$: $F = 1.08691$, $f = 0.91315$, $s^2 \Psi(s) = 4.344$;
    - $s = 10$: $F = 1.01466$, $f = 0.98534$, $s^2 \Psi(s) = 2.931$;
    - $s = 15$: $F = 1.00598$, $f = 0.99402$, $s^2 \Psi(s) = 2.691$;
    - $s = 20$: $F = 1.00323$, $f = 0.99677$, $s^2 \Psi(s) = 2.587 \to C \approx 2.4 \ne 0$.
    So $F, f \to 1$ holds at $\beta = 2.5$ with $\langle \Psi, q \rangle \ne 0$!
  - What actually singles out $\beta = \beta_\kappa$ in Iwaniec (1980) / *Opera de Cribro* Ch. 11 & 14 is the stronger asymptotic condition $F(s) = 1 + O(e^{-s})$, $f(s) = 1 + O(e^{-s})$ (or equivalently $\Psi(s) = o(s^{-2\kappa})$), which forces $s q_\kappa(s) \Psi(s) \sim s^{2\kappa} \Psi(s) \to 0$ and hence $\langle \Psi, q_\kappa \rangle = 0$.
  - Minor accompanying detail: in deriving $(s q_\kappa)' = \kappa q_\kappa(s) + \kappa q_\kappa(s+1)$ via integration by parts of $\int_0^\infty e^{-sx} x^{-2\kappa} e^{\kappa \mathrm{Ein}(x)} dx$, the boundary term at $x = 0$ vanishes for $\kappa < 0$ (not all $\kappa < 1/2$), so analytic continuation starts from $\operatorname{Re}(\kappa) < 0$.
- **Required repair:** Strengthen the asymptotic condition in item 4 (and Lemma F3.1's hypothesis) from "$F, f \to 1$" to "$F(s) = 1 + O(e^{-s})$ and $f(s) = 1 + O(e^{-s})$" (or "$F, f \to 1$ with $F(s) - f(s) = o(s^{-2\kappa})$"), and note analytic continuation from $\kappa < 0$. (The adjoint equations, the $\kappa = 1, 1/2$ identities, and the numerical $\kappa = 3/4$ values remain valid once this hypothesis is stated.)

---

### Minor Findings

1. **[Minor-1] Verbatim AST count mismatch in reproduction section (`constructive-modular-boundaries.md` line 344):** The prose states *"checks the **41** functions outside the `_float_` zone, which contain all **66** `EX`/`EN` call sites"*, whereas the script outputs (and independent AST inspection confirms) **`42` exact-zone functions** and **`68` `EX`/`EN` call sites**. Update `41` $\to$ `42` and `66` $\to$ `68`.
2. **[Minor-2] $\dim_H F_{14}$ prose vs. table inconsistency (`constructive-modular-boundaries.md` lines 42 & 46):** Line 42 writes *"The brief quoted $\dim_H F_{13} \approx 0.9498$. That value is $\dim_H F_{14}$"*, whereas the table on line 46 gives $\dim_H F_{14} = 0.94889$ (which differs from $0.9498$ by $\approx 0.0009$; $0.94889$ is the accurate value). Also note that this dimension table is not printed by `scripts/phase27_constructive_modular.py`.
3. **[Minor-3] Exposition gaps in Lemma F1.3 and Theorem F1.4 (lines 86–106):**
   - Lemma F1.3 uses normalized $\operatorname{sinc}(t) = \frac{\sin(\pi t)}{\pi t}$ without explicitly defining it (needed for $\operatorname{sinc}^2(1/4) = 8/\pi^2$).
   - Step 4′ line 98 says *"Fix $q \in [R_1, B_0 R_1]$ and one of the at most $r$ components"*, whereas lines 100–101 tile **all** $\le r$ components simultaneously with at most $q/L' + r$ windows total to obtain the total fixed-$q$ count. Reword line 98 to fix $q$ and consider all $\le r$ components together.
   - Step 4′ line 99 uses $\delta^{-1} \le \delta^{-2}$ in bounding $|F_q''| \le S_2/q$, which requires $\delta = |\xi|^{-\theta} \le 1$ (true for $r \ge 2$ and $|\xi| \ge 16$; worth stating explicitly).
   - Step 5′ line 106 writes *"Logarithms are absorbed by $\log x \le x^\varepsilon/\varepsilon$ exactly as in GF-46"*, without noting that $\tau(q)^2(3+\log q)$ produces a **4th** power of $\log$ (requiring $\varepsilon = m_B^{\rm tan}/8$ instead of $m_B/2$) and without writing out the explicit rational constant $K_B^{(0)}(P)$ in Step 5′.
4. **[Minor-4] Missing factor $2^{k-2}$ in Theorem F1.7 denominator upper bound (line 167):** Line 167 asserts that the concatenated cylinder $\mathbf a_1 \cdots \mathbf a_{k-1}$ has denominator in $[\prod R_i, B_0^{k-1} \prod R_i]$. Since $q(\mathbf u \mathbf v) = q(\mathbf u) q(\mathbf v) + q'(\mathbf u) p(\mathbf v) \le 2 q(\mathbf u) q(\mathbf v)$, the upper endpoint is $2^{k-2} B_0^{k-1} \prod R_i$. (Constant for fixed $k$; does not change any threshold.)
5. **[Minor-5] Imprecise $T_j$ value set for $\Phi_{15}/\Phi_{30}$ in F2.3 (line 243):** Line 243 writes *"with $S_j \in \{1, -1, 3\}$ and $T_j \in \{\pm 1, \pm 3, \pm 5, \pm 7\}$"*. Exact computation over the full period $30$ gives the attained set `set(T15) = {-7, -5, -1, 1, 3, 5}` ($-3$ and $+7$ never occur). Also, `scripts/phase27_constructive_modular.py` checks `set(S15)` (line 733) but does not verify `T15`.
6. **[Minor-6] F3.1 notation reuse, tautological assertions, and `_float_beta_sieve` implementation issues:**
   - Lemma F3.1 defines $\Psi(t) = t^{-\kappa}(1 - I(t))$ and $\Phi(t) = t^{-\kappa}(1 + I(t))$ (normalized by $1/A$) in lines 275–276, then reuses $\Phi = F + f$, $\Psi = F - f$ (unnormalized, carrying $A$) in lines 278 and 280.
   - In `scripts/phase27_constructive_modular.py` lines 1022–1031, `EX(Fr(1, 2) * (1 + 1) == 1)` and `lhs = (Fr(2), Fr(-2)); rhs = (Fr(2), Fr(-2)); EX(lhs == rhs)` (and `(1, -1) == (1, -1)`) are tautological literal equalities rather than computed verifications of the integrals (the integrals themselves were verified by hand in this review and are exact).
   - In `_float_beta_sieve(kn, kd)`: (a) line 924 hard-codes `2 * math.expm1(k * _float_Ein(x)) / x`, which corresponds to $u^{1-4\kappa} = u^{-2}$ **only** at $\kappa = 3/4$ (silent wrong integrand for any other $\kappa \in (1/2, 1)$); (b) lines 954–955 comment `# Richardson-corrected trapezoid` while literally subtracting `0.0` (uncorrected trapezoid rule), producing $\sim 9 \times 10^{-7}$ error in $\beta_{3/4}$ (`1.3981124` vs. our high-resolution value `1.398111529`) and $\sim 5 \times 10^{-7}$ error in $A_{3/4}$ (`2.2020143` vs. `2.202013838`).
7. **[Minor-7] Overbroad phrasing in F3.2 representation inertness (line 292):** Stating *"whose coefficients are fixed finite linear combinations of values $r_3(n')$ ... This covers class numbers via Gauss–Hurwitz"* is inaccurate for $\mathcal H(q)$ and $\mathcal H_4(q)$ individually: for $n \equiv 7 \pmod 8$, $H(n) > 0$ cannot be expressed as a linear combination of $r_3(n')$ (since $r_3(4^a n) = 0$). It applies to the already-recombined identity $r_3(n) = 12(H(4n) - 2H(n))$, in which the $n \equiv 7 \pmod 8$ terms cancel.
8. **[Minor-8] Minor script hardening (`scripts/phase27_constructive_modular.py`):**
   - `certify()` relies on Lemma F1.1's hypothesis $1/2 \le s < 1$ without asserting `EX(Fr(1, 2) <= s < 1)` (all 10 entries in `CERTS` satisfy it).
   - `exp_neg()` assumes the reduced argument satisfies $r / 2^P \le (m + 1)/2$ upon breaking at `term < 4`; true with wide margin for all arguments used here, but asserting `r < ONE * n` before breaking makes `exp_neg` unconditionally self-checking for arbitrary inputs.
   - `ast_zero_float_check()` does not inspect `ast.Pow` or 2-arg `pow()` for negative exponents or `complex` literals (our independent audit confirmed none occur).

---

## 3. Section-by-Section Audit Verification Table

| Section | Core Mathematical Claim | Audit Result | Issues |
|---|---|---|---|
| **F1.0–F1.2** | $\dim_H F_{13} \approx 0.944534$; 2nd-order grid cert; $\Sigma(13, 10848, 340009/360000) > 1$; optimal elementary rectangle cap $M = 13$ | **PASS** (independently re-certified) | Minor-2, Minor-8 |
| **F1.3** | Slanted-strip modular-hyperbola lemma (arbitrary slope $m \in \mathbb{R}$, $L \le q$) | **PASS** (re-derived & stress-tested on 672 strips) | Minor-3 |
| **F1.4–F1.5 ($r \ge 2$)** | Tangent-strip Fourier decay, threshold $(4-\rho)/(5-2\rho)$, polynomial caps $M = 11$ (elementary) & $M = 7$ (Weil–Estermann) | **PASS** (independently re-certified; genuinely breaks GF-54 $M \le 7$ barrier) | Minor-3 |
| **F1.4–F1.6 ($r = 1$)** | Degree-1 horizontal strip caps $M = 8, 5$ and barrier $M \le 4$ | **FAIL** (barrier $M \le 4$ refuted; trivial $\rho = 0$ count gives $s > 3/4$ and certified $M = 4$ with zero external inputs) | **CRITICAL-2** |
| **F1.6 ($r \ge 2$)** | Polynomial barriers $M \le 12, 10, 6$ and completion limit $\rho = 1/2$ for slanted strips | **PASS** (independently re-certified) | — |
| **F1.7** | Multi-block / Hölder-moment invariance $\mathfrak S(k, m)$ | **PASS** (core algebra exact; $r=1$ caveat tied to C2) | Minor-4 |
| **F1.8** | Extension of F1.2, F1.4, F1.5 to rational functions $R = P/Q \in \mathbb{Q}(X)$ | **FAIL** (GF-46 Thm 2.4 Step 3 breaks at poles in $[0, 1]$; Step 4 continuity & $M_R$ blow-up omitted; F1.5(3)–(4) scope error) | **CRITICAL-1** |
| **F2.0** | $\delta_{1/2} \in \mathcal R_3 \iff \exists$ irrational $z \in M_3$ with $C_n$ odd density 1 and $2/z \in M_3$ | **PASS** | — |
| **F2.1** | Isometric defect barrier ($\ge 16/(75 l_1)$ density for $\Phi_6/\Phi_3$) | **NEEDS HYPOTHESIS FIX** (missing $3^{l_1} > 3^{a+2} Y$ and $A > 0$) | **MAJOR-1** |
| **F2.2–F2.3** | Exact $x$-side identity, exact $k \le 5$ data, `[heuristic]` MC reversal, 798-factor classification (30 isometric, 18 signed-power-of-3) | **PASS** | Minor-5 |
| **F3.1** | No bilinear remainder missing for `BC-29`; adjoint characterization of $(\beta_\kappa, A_\kappa)$; honest `Conditional` on (H1), (H2′) | **NEEDS HYPOTHESIS FIX** (missing $F-f = o(s^{-2\kappa})$ / $O(e^{-s})$ boundary condition in item 4 / Lemma F3.1) | **MAJOR-2**, Minor-6 |
| **F3.2** | Gauss–Hurwitz $r_3(n) = 12(H(4n)-2H(n))$ verified $n \le 400$; representation inertness | **PASS** (minor phrasing tightening) | Minor-7 |
| **F4.1** | LLM 2016 shape transposition ($E_{1/d}(1/d) = P_d$, corrects GF-55 §10 Q3) | **PASS** (verified verbatim against `arXiv:1412.4115v1`) | — |
| **F4.2** | $C_1(3)^3 \ne u/v$ for $1 \le v \le 9.715 \times 10^{36}$ ($M = 48229$, gap 67, $e_M = 7$) | **PASS** (independently verified in exact integer arithmetic) | — |

---

## 4. Evidence Labels & Benchmark Discipline Audit

- **Evidence labels:** Properly separated across `Paper proof`, `Finite certificate`, `External input`, `Conditional`, `Open`, and isolated `[finite]` / `[heuristic]` measurements. In particular:
  - F2.2's Monte Carlo reversal is strictly labeled `[heuristic]` and never used in any theorem.
  - F3.1's $\beta$-sieve improvement for `BC-29` is honestly kept `Conditional` on (H1) (primary source not re-read) and (H2′) (rigorous enclosure of $A_{3/4}$).
  - F4.2's $C_1(3)^3$ exclusion is strictly labeled a finite statement; irrationality remains `Open`.
  - The disclaimer *"Cross-model review is not independent human peer review"* appears explicitly in the note.
- **Benchmark discipline (`BC-01`…`BC-50`):** Inspected `git diff docs/benchmarks/` and `docs/benchmarks/classical-constants.toml` (`BC-29`, `BC-32`, `BC-35`). Track F made **zero** changes to `BC-01`…`BC-50`, `docs/benchmarks/arithmetic-families.toml`, or any registry file. All benchmark statuses remain unchanged.

---

## 5. Verdict and Repair Checklist

**Verdict: `REPAIR REQUIRED`.**

To earn `ACCEPT`, address:
1. **[CRITICAL-1]** Repair Proposition F1.8: add explicit Frostman pole-excision quadrature to GF-46 Theorem 2.4 Step 3, state the two-stage transcendence $\implies$ local-continuity argument in Step 4, include the $M_R \ll |\xi|^{2(\deg Q)\theta'}$ blow-up in Steps 2–5′, and restrict the proposition's scope to F1.2, F1.4 ($r \ge 2$), and F1.5(1)–(2).
2. **[CRITICAL-2]** Repair F1.4 ($r = 1$), F1.5(3)–(4), F1.6, and Headline item 2: replace the black-box Lemma F1.3 call at $r = 1$ with the elementary bijection count $N \le W_0 + 1$ ($\rho = 0$, threshold $3/4$, zero external inputs), upgrade the computable degree-1 absolute-normality cap to **$M = 4$** (e.g., $\Sigma(4, 90, 39/50) > 1$, $q\|qx\| > 1/6$, zero external inputs), and correct the Theorem F1.6 degree-1 barrier from $M \le 4$ to **$M \le 3$** ($\mathcal{H}^{3/4}(F_3) = 0$).
3. **[MAJOR-1]** Add $3^{l_1} > 3^{a+2} Y$ (and $A > 0$ for $Y = y_0$) to Theorem F2.1 and Headline item 3, and briefly justify $v_3(\operatorname{den}(y_k)) = a$ in Step (i).
4. **[MAJOR-2]** Add the missing boundary condition $F(s), f(s) = 1 + O(e^{-s})$ (or $F(s) - f(s) = o(s^{-2\kappa})$) to F3.1 item 4 and Lemma F3.1 (and note analytic continuation from $\kappa < 0$).
5. **[Minor-1 through Minor-8]** Fix the `41`/`66` $\to$ `42`/`68` AST count mismatch, the $\dim_H F_{14}$ prose figure, F1.3–F1.4/F1.7/F2.3/F3.2 wording details, and the minor script cleanups in `scripts/phase27_constructive_modular.py`.

---

## Post-Repair Verification

- **Post-repair verdict:** **`ACCEPT`** (**0 Critical**, **0 Major**, **0 Minor** remaining; zero regressions).
- **Disclaimer:** **Cross-model review is not independent human peer review.**
- **Verified files:**
  - `notes/phase27/constructive-modular-boundaries.md`
  - `scripts/phase27_constructive_modular.py`

### 1. Direct Windows Execution, Verbatim Count Check, and Independent Audits

Executed directly on Windows (no WSL):
```powershell
python -B scripts/phase27_constructive_modular.py
```
- **Exit code:** `0`
- **Runtime:** `9.3 s` internal timer (`9.41 s` wall-clock; matches the note's reported `9.0`–`9.5 s`).
- **Verbatim per-section assertion counts:**

| Section | Script `[exact]` | Note `[exact]` | Script `[encl]` | Note `[encl]` | Match |
|---|---:|---:|---:|---:|---|
| AST | 1 | 1 | 0 | 0 | Exact |
| F1.A | 6 202 | 6 202 | 0 | 0 | Exact |
| F1.B | 0 | 0 | 18 | 18 | Exact |
| F1.C | 22 128 | 22 128 | 2 569 | 2 569 | Exact |
| F1.D | 32 | 32 | 0 | 0 | Exact |
| F1.E | 960 | 960 | 0 | 0 | Exact |
| F1.F | 18 411 | 18 411 | 0 | 0 | Exact |
| F2 | 3 475 | 3 475 | 0 | 0 | Exact |
| F3 | 866 | 866 | 0 | 0 | Exact |
| F4 | 304 | 304 | 0 | 0 | Exact |
| **Total** | **52 379** | **52 379** | **2 587** | **2 587** | **Exact (`54 966` total)** |

- **Independent AST & float-quarantine audit:** Verified **75** top-level functions (`5` `_float_*` functions: `_float_cheb_eig`, `_float_dimH`, `_float_mc_xside`, `_float_Ein`, `_float_beta_sieve`; **`70`** exact-zone functions), **`107`** `EX`/`EN` call sites (`0` inside `_float_*`), and **`81`** power expressions (`**` and `pow`), with **0** violations (no float/complex literals, no `float()`/`complex()` calls, no `math.*` except `math.gcd`, no `/` outside `qdiv`, no negative or non-integer literal exponents, and every 3-argument `pow` modular). Matches the script output and note prose verbatim.
- **Independent 60-digit directed-rounding `Decimal` re-certification of new certificates (`C6`, `B6`):**

| Cert | $(M, s)$ | $K$ | $\lambda_{\rm cert}$ | Indep. $\min f$ | Indep. $C_2/(8K^2)$ | Indep. Result | Status |
|---|---|---:|---|---:|---:|---|---|
| **C6** | $(4, 39/50)$ | 256 | $5035301/5000000$ | `0.0037994` | `0.0000296` | $\Sigma(4, 90, 39/50) > 1$ (`55` digits of $4^{90}$) | **Verified** |
| **B6** | $(3, 3/4)$ | 256 | $969123/1000000$ | `0.0165993` | `0.0000289` | $\Sigma(3, L, 3/4) \le \lambda^L < 1\ \forall L$; $\mathcal H^{3/4}(F_3) = 0$ | **Verified** |

### 2. Finding-by-Finding Resolution Audit

- **[CRITICAL-2] RESOLVED:**
  - **Lemma F1.3(c)** rigorously proves the horizontal-strip ($m = 0$) bijection bound $N \le \lfloor H \rfloor + 1$ via $p \mapsto -\bar p \pmod q$ on $(\mathbb Z/q\mathbb Z)^\times$ ($\rho = 0$, zero Kloosterman sums, zero external inputs), with exact equality for $I = [1, q-1]$; verified in `F1.E` on 120 horizontal and 120 complete strips.
  - **F1.4 Step 4′–5′ ($r = 1$)** yields $N(\Delta) \le 2 B_0 R_1^{1-2s}(W_0 + 1)$, log-free $m_B^{\rm lin} = \alpha - (1-s)$, $\eta_1 = \min\{m_{\rm lin}, m_A/2, m_B^{\rm lin}/2\}$, and threshold $s > 3/4$ with zero external inputs.
  - **F1.5(3) & Certificate C6** certify $\Sigma(4, 90, 39/50) > 1$ with exact parameters $(13/50, 1/8, 0)$ (margins $m_{\rm lin} = 1/50$, $m_A = 1/100$, $m_B^{\rm lin} = 1/25$, $\gamma_1 = \gamma_5 = 23/100$, $\eta_1 = 1/200$), giving computable absolutely normal $x \in F_4$ with $q\|qx\| > 1/6$ (and $Z$ inheriting $q\|qZ\| > 1/6$) with zero external inputs. Withdrawn certificates `C4`, `C5`, `B4` are cleanly removed.
  - **Theorem F1.6 & Barrier B6** certify $\mathcal H^{3/4}(F_3) = 0$, proving $M = 4$ is optimal for the two-block horizontal-strip architecture, and cleanly separate the degree-1 horizontal-strip barrier ($M \le 3$) from the general-degree ($r \ge 2$) tangent-strip polynomial caps $M = 11$ (barrier $M \le 10$, `B1`) and $M = 7$ (barrier $M \le 6$, `B2`, completion limit $\rho = 1/2$). Theorem F1.7's $r = 1$ statement is updated consistently.
- **[CRITICAL-1] RESOLVED:**
  - **Proposition F1.8(A)** treats nonconstant, non-affine rational functions $R = P/Q \in \mathbb Q(X)$ that are pole-free on $[0, 1]$ using Sturm verification, adaptive-bisection rational lower bound $|Q| \ge c_Q > 0$, $\xi$-independent rational constants $M_R, L_R, L_R^{(3)}$, critical-point excision (including $\deg N = 0$ with explicit threshold $X_6$), component bound $r_R = \max(\deg N, 2\deg Q) + 1$, and affine fallback to F1.4 ($r = 1$).
  - **Proposition F1.8(B)** handles general nonconstant $R \in \mathbb Q(X)$ (including poles in $[0, 1] \cap F_M$) by cylinder-localized test functions $\varphi_{e,N} = \mathbf 1_{I_{\mathbf a_e}} |S_N(\cdot; e)|^2$ on Sturm-certified pole-free block cylinders $\overline{I_{\mathbf a_e}}$ (aligned with Track C's Theorem C5.B architecture), exact self-similarity transport to pole-free $R_e \circ T_{\mathbf a_e}$ on $[0, 1]$ (with affine transport covered by the verified $r = 1$ bijection margins for C2/C3), explicit Step 3 depth alignment $d \ge \max(1, \max_{e \le E} |\mathbf a_e| - |\mathbf c|)$ guaranteeing nested-or-interior-disjoint sub-cylinders with finite Lipschitz constant $M_e = M_{R_e \circ T_{\mathbf a_e}}(q_n + q_{n-1})^2$, and the two-stage Step 4 limit (polynomials $\implies$ transcendence $\implies Q(x) \ne 0 \implies$ pole-free cylinder containing $x$).
  - **Scope:** Explicitly restricted to caps $M = 11$ (no input) and $M = 7$ (Weil–Estermann), explicitly excluding the degree-1 cap $M = 4$ ($39/50 < 4/5 = s^*_{\rm tan}(0)$).
  - **New script section `F1.F` (`18,411` exact checks):** Verified 4,251 Sturm pole tests (transported vs. direct), 359 pole-free length-2 cylinders (constants, transport derivative identity, derivative majorants, Lipschitz transfer at 9 rational points each), 4,096 alignment pairs, and 2 pole-free examples including the non-affine Möbius map $(2X+1)/(X+3)$.
- **[MAJOR-1] RESOLVED:**
  - **Theorem F2.1** (and Headline item 3) now explicitly include $A > 0$, equal-degree coprime-leading-coefficient factor conditions, and the positivity hypothesis $3^{l_1} > 3^{a+2} Y$ ($c_* = 3^{-a-1} - 3Y 3^{-l_1} > 0$), prove non-convergence via the portmanteau theorem on the closed set $\{t : \|t - 1/2\| \ge c_*\}$, and justify $v_3(\operatorname{den} y_k) = a$ and $n \bmod l_k \ge l_1 - 1 \ge a$ in Step (i).
  - Verified in `F2` on both $y_0 = 5/2$ ($a = 0$) and a second instance $y_0 = 7/18$ ($a = 2$), 160 positivity equivalences, and the review's vacuous counterexample ($c_* = -1/2$).
- **[MAJOR-2] RESOLVED:**
  - **§F3.1 item 4 & Lemma F3.1** now state the exponential decay boundary condition $F(s), f(s) = 1 + O(e^{-s})$ (explicitly noting Lemma F3.1 uses $F - f = o(s^{-2\kappa})$), start analytic continuation of $q_\kappa$ from $\kappa < 0$ (where the integration-by-parts boundary term at $x = 0$ vanishes), and replace the tautological assertions with genuine symbolic checks (polynomial adjoint equations, formal $(1, \ln\beta, \ln(\beta-1))$ defect $A(\beta - 2)$ for $\kappa = 1$, and exact $\mathbb Q(\sqrt 2)[\ln(1+\sqrt 2)]$ evaluation for $\kappa = 1/2, \beta = 1$).
  - `BC-29` remains strictly **`Conditional`** on `(H1)` and `(H2′)`, with zero edits to `BC-29` or `BC-35` in `docs/benchmarks/classical-constants.toml`.
- **[Minor-1 through Minor-8] ALL RESOLVED:**
  - **Minor-1:** Note AST counts (`70` exact-zone functions, `107` `EX`/`EN` sites, `81` power expressions) match script output verbatim.
  - **Minor-2:** $\dim_H F_{14}$ prose corrected; all 12 Hausdorff dimensions printed verbatim by new `_float_dimH` / `f10_dimensions()` (`[finite]`).
  - **Minor-3:** Normalized $\operatorname{sinc}$ defined; Step 4′ treats all $\le r$ components jointly and states $\delta \le 1$; Step 5′ absorbs $\log^4$ via $\varepsilon = m_B^{\rm tan}/8$ with explicit rational $K_B^{(0)}(P)$.
  - **Minor-4:** Missing $2^{k-2}$ denominator upper-bound factor added in Theorem F1.7.
  - **Minor-5:** Attained set $T_j \in \{-7, -5, -1, 1, 3, 5\}$ (period $15$) for $\Phi_{15}/\Phi_{30}$ corrected in note and verified in script `F2`.
  - **Minor-6:** Normalized $\Psi_0, \Phi_0$ cleanly separated from unnormalized $\Psi, \Phi$; tautologies replaced by symbolic checks; `_float_beta_sieve` uses general-$\kappa$ substitution $x = u^{1/(2(1-\kappa))}$ and real Richardson extrapolation, matching high-resolution reference values ($\beta_{3/4} = 1.3981115$, $A_{3/4} = 2.2020138$).
  - **Minor-7:** F3.2 representation inertness restricted to the recombined Gauss–Hurwitz identity, excluding $\mathcal H$ and $\mathcal H_4$ separately; 50 cancellations at $n \equiv 7 \pmod 8$ ($n \le 400$) checked in script.
  - **Minor-8:** `certify()` asserts `Fr(1, 2) <= s < 1`, `exp_neg()` enforces `2 * r <= ONE * n` before series truncation, and `ast_zero_float_check()` audits `complex` literals/calls and `**`/`pow` exponents.

### 3. Final Post-Repair Verdict

**Verdict: `ACCEPT`.** All 2 Critical, 2 Major, and 8 Minor findings from the initial review are cleanly and rigorously resolved, every exact and directed-rounding certificate reproduces on Windows with exit code `0`, and all evidence labels and benchmark boundaries remain strictly intact. *(Reminder: cross-model review is not independent human peer review.)*
