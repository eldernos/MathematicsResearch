# Phase 91 Package G · Bounded Investigation of Two Unresolved Initialized Logarithm Mechanisms for ln 2

**Verdict: Bounded Stop (Verified Finite Obstructions and Restricted Paper Results; Common-Basis Cost and Surviving Valuations Remain Open).** This investigation tests the two remaining initialized logarithm mechanisms left open after Phase 90 (`History` §D2 and `CrossBase` §F3) for $x = \ln 2$ (`BC-09`). Neither route yields an ordinary-time estimate or a new dimension improvement for $\ln 2$, and neither is universally retired as an impossibility theorem:

1. **G1 (`History` §D2 — Mixed-Quality Minors):** On the **zero-tail** interpolation matrix ($\tau_i = 0$), applying the exact rational unitriangular row transformation $u = \log(1 + t)$ ($\det C = 1$ over $\mathbb{Q}$, with $C_{2, 1} = -1/2$) and diagonal rescaling reduces $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$ to $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$ for a universal integer collinear-jet matrix $\mathbf{U}$ independent of $x \ne 0$, the signs of $e_i$, and the mixed qualities $(\nu_1, \dots, \nu_m)$ (Theorem 2.1; transferring conclusions to the full truncated-log minor requires separately accounting for the omitted Taylor tails $\tau_i$). Four layers (distinct labels, combinatorial matching with the newly isolated constraints $l \ge r$ and $j = 0 \implies (b, l) = (\beta, r)$, algebraic rank of $A$ and simultaneous rank of $A, B$, and signed determinant noncancellation) are strictly separated on finite matrices. Under the corrected mixed-quality score normalization $z = g y_0$ with $y_0^{m+1} = \lambda K \theta^m / (v_0 g)$ ($g = (\prod_i \nu_i)^{1/m}$), the three explicit polynomial families $(U_i - V)^c$, $(U_i - U_{i'})^c$ and product-ideal generators individually retreat outside $S_{\mathrm{low}}(H)$ under explicit intercept conditions (requiring $y_0 > \theta$ on the $V$-axis), and the fixed-$b$ single-coordinate column cap scales as $\Theta(H^2/(w_0 w_1))$ (Theorem 2.2). Crucially, however, in the **actual Phase 88 §3 + History §D2 balanced mixed-quality family**, we have $\theta \nu_{\max} > z > \nu_{\min}$ for large fixed admissible $d$ and large $H$, so the literal unconstrained lowest-$M$ set $S_{\mathrm{low}}(H)$ **fails both rank tests** (missing forced heavy-quality $j = 0$ labels and including light-quality labels with $w \cdot b > H$, which have zero $B$-rows); this does not quantify the replacement cost. Proposition 2.3 supplies an unconditional full-$A$-rank Hermite–Vandermonde family $S_1(H)$ closing $y_0 \le \theta$ in the relaxed test (using the corrected weak inequality $\lambda K / v_0 \le g \theta$), a local shifted order-ideal determinant $\det M_{\mathcal{D}, \Delta} = 1$ at $K = 2$, and a finite mixed-quality simultaneous full-rank certificate at $H = 9$ ($M = 64, N_{\mathrm{col}} = 79$, weight ratio $w_2/w_1 = 2$). On the integer side, the exact necessary incidence conditions $|b| - |\beta| \le s - l \le \sum_i (T_i - 1)(b_i - \beta_i)$ are isolated, while the naïve continuum dilation fails on the persistent region $(1 - \gamma^{-m}) s < (\gamma - 1)|\beta|$. **The asymptotic common-basis replacement cost at separated parameters, full-tail transfer, integer-side matching cost and signed noncancellation remain Open.**
2. **G2 (`CrossBase` §F3 — Varying-Residue Binary/Ternary Overlap):** Across comparable initialized scales $m_1 < m_2$ for the same $x$, the signed Bézout eliminant $\Delta_{2, 3}(m) = r_m P_{2, m} - q_m P_{3, n(m)} = q_m e_{3, n(m)} - r_m e_{2, m}$ obeys the exact coupling law $\Delta_{2, 3}(m_2) = 2^{m_2 - m_1} 3^{n_2 - n_1} \Delta_{2, 3}(m_1) + r_2 C_2(m_1, m_2) - q_2 C_3(n_1, n_2)$, forcing a residue-dependent run ceiling inside any single zero-carry window ($C_2 = C_3 = 0$). Past that single-run endpoint, an unconditional elementary $p$-fold boxcar-convolution proof ($p = 4 k m_k \ge 4$, using exact $2$-adic/$3$-adic Fourier elimination without the $p$-adic Subspace Theorem) on restricted sub-boxes establishes positive Lebesgue measure for simultaneous synchronized binary/ternary zero blocks across any fixed $k$ comparable scales inside $[m_1, 2 m_1]$ with $(1 + \alpha)^k < 2$ and the stated logarithmic gaps, together with **strictly increasing positive Bézout residues** $\frac{1}{4} q_{m_i}^{1 - \alpha} < \Delta_{2, 3}(m_i) < 3^{1 + \alpha} q_{m_i}^{1 - \alpha}$ (Theorem 3.1; here $x$ may vary with the finite configuration $(m_1, \dots, m_k)$, unlike `GF-642`'s single computable irrational at infinitely many ineffectively-spaced stages). A separate finite 4-stage witness at $\alpha = 1/4$ (outside Theorem 3.1's hypotheses) shares the 12-bit binary prefix of $\ln 2$. On the mixed-radix minor side, for the **$K$-copy** integer-label simplex (selection fraction $q_* = \rho / K$, equivalently $M / K$ per centre asymptotically), the exact truncated-Beta identity proves a uniform relaxed loss $1 - (a_{2, *}(q_*) + a_{3, *}(q_*)) \ge 1/(10\sqrt{m})$ for balanced mixing ($p = t = m/2$) and every $0 < q_* \le 1/2$, together with a balanced large-deviation upper bound for $K / \rho \ge m + 2$ (Theorem 3.2(1)–(3)). A cost-free $m = \Omega(d^4)$ inference is **withdrawn** (refuted at $m = d \to \infty$ by $K = w_0 = 2, \rho = \theta = 1/2, v_0 = 8 \cdot 2^{-m}, \nu = 1 + 1/d$); instead, retaining the two right-hand costs of Phase 88 (*), the balanced relaxed separate-valuation test ($*_{\mathrm{mix}}$) fails for **all sufficiently large even $m$** uniformly over $K \ge 2, \rho \in (0, 1), F \ge 1, \nu \in (1, 2]$ (Theorem 3.2(4)). Retaining Phase 90 §4's distinction that $a_{2, *}, a_{3, *}$ are relaxed lower bounds, **actual surviving valuations of a nonzero mixed minor remain Open.**

**Evidence and provenance.** Base commit `6731f25515f7d20b83dcb71b6cef99966954fba5` (`research/phase-91-arithmetic-transformations`, repaired from `6d69c273eab327605db90d81cecd7b3a034e1321` against [`reviews/phase91/G-review.md`](../../../reviews/phase91/G-review.md)). Theorems 2.1, 2.2, 3.1 and 3.2 and Proposition 2.3 are **Paper proofs**; [`verify.py`](verify.py) and [`expected.txt`](expected.txt) supply **Finite certificates** (pure standard-library `int`/`Fraction`, zero floats, zero `assert`). Finite checks certify finite arithmetic facts only. Cross-model review is not independent human peer review. No benchmark status changes: `BC-09` ($\ln 2$) remains **Open** for binary normality, simple normality and positive lower binary transition density (`BC-01` is $\sqrt{2}$, `BC-08` is $\pi$, `BC-48` is the ordinary decimal concatenation of primes). Natural reciprocal primes (`BA-352`), Pell, Stoneham, $4/11$, $\pi/e$ and unmodified `LS-44` remain untouched.

---

## 1. Exact Target and Scope Boundaries (`CC-98` Baseline)

Throughout, unmarked logarithms are natural, $\|t\| = \min_{m \in \mathbb{Z}} |t - m|$, $\{t\} = t - \lfloor t \rfloor$, and $a_+ = \max(a, 0)$. For the genuine initialized constant $x = \ln 2$ (`BC-09`), integer multiplier $D \ge 1$ and shift $v \in \mathbb{Z}_{\ge 0}$, define the nearest numerator, signed error and signed carry by

~~~math
P_v^{(D)} = \lfloor D 2^v x + 1/2 \rfloor, \qquad
e_v^{(D)} = D 2^v x - P_v^{(D)} \in (-1/2, 1/2), \qquad
k_v^{(D)} = P_{v+1}^{(D)} - 2 P_v^{(D)} = 2 e_v^{(D)} - e_{v+1}^{(D)} \in \{-1, 0, 1\}.
~~~

When $D = 1$, we drop the superscript; for irrational $x$, $k_v = b_{v+2} - b_{v+1}$ where $b_k$ is the $k$-th binary fractional digit, and the binary transition set is $\mathcal{H}_{\mathrm{chg}}(x) = \{n \ge 0 : k_n \ne 0\} = \{n \ge 0 : \|2^n x\| > 1/4\}$. Enumerating the positive transitions as $1 \le n_1 < n_2 < \dots$ with ordinary gaps $g_j = n_{j+1} - n_j \ge 1$, every cutoff $N > n_1$ with $J = V_+(N) = \#(\mathcal{H}_{\mathrm{chg}} \cap [1, N))$ has incomplete ordinary wait $r_N = N - n_J \in [1, g_J]$, yielding the exact telescoping and right-endpoint minimization identities of `CC-98` ([Phase 90 §1](../../phase90/Logarithms/README.md#1-operational-criterion-incomplete-wait-inversion-and-scale-ladder-c1)):

~~~math
N = n_1 + \sum_{j=1}^{J-1} g_j + r_N, \qquad
\min_{n_J < N \le n_{J+1}} \frac{V_+(N)}{N} = \frac{J}{n_{J+1}} = \frac{J}{n_1 + \sum_{j=1}^J g_j}.
~~~

Nonzero carries strictly alternate in sign (since $k_v = +1 \implies e_v \in (1/4, 1/2) \implies e_{v+1} \in (-1/2, 0)$ stays negative across zero carries until $k_{v+r} = -1$, and symmetrically), and for every fixed window length $w \ge 1$, all-zero carry windows of length $w$ satisfy the exact identity

~~~math
C_{0^w}(n_1, n_{J+1}) = \#\bigl\{ n_1 \le v < n_{J+1} : (k_v, \dots, k_{v+w-1}) = 0^w \bigr\} = \sum_{j=1}^J (g_j - w)_+.
~~~

**Exact target (positive lower binary transition density of $\ln 2$).** Prove an arithmetic upper bound strictly below $1$ in the limit superior on the fraction of all-zero carry windows of some fixed length $w \ge 1$:

~~~math
\limsup_{N \to \infty} \frac{1}{N} \#\bigl\{ 0 \le v < N : (k_v, \dots, k_{v+w-1}) = 0^w \bigr\} \le \eta < 1.
~~~

By `CC-98`, this is existentially equivalent (allowing constants to vary) to $\sum_{j=1}^J (g_j - w)_+ \le \eta n_{J+1} + O(J)$, to bounded upper ordinary mean gap $\limsup_{J \to \infty} J^{-1} \sum_{j=1}^J g_j < \infty$, to positive lower binary transition density $\liminf_{N \to \infty} V_{\mathrm{chg}}(N)/N > 0$ (which implies $\limsup_{N \to \infty} D_N(\ln 2; 2) < 1$ via `GF-322`), to $\liminf_{N \to \infty} N^{-1} \sum_{v=0}^{N-1} \|2^v \ln 2\| > 0$, and to a positive lower fraction of Taylor residues $N_v / L_v = 2^v H_2(v)$ bounded away from $\mathbb{Z}$ by a fixed $\delta > 0$. Crucially, this target **allows arbitrarily long monochromatic runs** (as binary normality requires).

**Strict separation of inherited scope boundaries:**
- **`GF-648` (exception-free linear onset $\implies$ bounded runs $\implies$ nonnormality):** An exception-free bound $\|D 2^v x\| > 2^{-v/d}$ for all $d \ge 2, D \ge 1$ and $v \ge 20 d(1 + \log_2 D)$ forces bounded runs: at $D = 1$, taking $d = \lfloor v/20 \rfloor$ for any $v \ge 400$ gives $v / d < 21$ and $\|2^v x\| > 2^{-21}$, excluding every constant $21$-bit window and therefore **preventing normality** while forcing positive lower transition density. The Fibonacci Sturmian real $\xi_{\mathrm{Fib}}$ and its Beatty complement $1 - \xi_{\mathrm{Fib}}$ satisfy this linear-onset exclusion with minimal irrational complexity $p(k) = k + 1$, obstructing complexity or normality conclusions from linear-onset exclusions alone.
- **`BA-351` (exception-free superlinear onset $\implies$ permits zero transition density):** Raising the onset slightly to $V_0(d, 1) = 8 d(\log_2 \log_2 d + 2)$ (and an eventual onset $V_0(d, D)$ for each fixed $D \ge 1$) permits the explicit slow-gap expansion $x_{\mathrm{slow}}$ with $\omega(v) = \lfloor \log_2 \log_2(v + 4) \rfloor + 2$, which has $V_{\mathrm{chg}}(N)/N \to 0$ and $\eta = 1$.
- **`GF-632`/`GF-633`/`GF-634` (numerical exception budgets):** Satisfy the all-quality scalar budget $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le C d^2 \log^2(2d)$ above $v \ge 1024 d(1 + \log_2 D)$ while achieving $V_{\mathrm{chg}}(N) \asymp G(N) = (\log N)^{3/2}/\log\log N$ and $D_N \to 1$ (`GF-632`), matching arbitrarily long prefixes of a constructed de Bruijn normal number (`GF-633`), or realizing every stationary word law including $p(k) = 2^k$ alongside $\liminf V_{\mathrm{chg}}(N)/N = 0$ and $\limsup D_N = 1$ (with the limit set of $D_N$ equal to $[0, 1]$, including a subsequence tending to $0$, `GF-634`).

---

## 2. G1 · Mixed-Quality Minors, Zero-Tail Algebraic Rank and Mixed Cutoff Boundaries (`History` §D2)

Consider the zero-tail moving-centre interpolation matrix $M^{\mathrm{exact}}_{\mathcal{R}, \mathcal{C}'}(\varepsilon) = A_{\mathcal{R}, \mathcal{L}}(\varepsilon) B_{\mathcal{L}, \mathcal{C}'}$ of [Phase 88 §2](../../phase88/Interpolation/README.md#2-the-two-estimates-on-the-same-minor) and [Phase 90 §3](../../phase90/Logarithms/README.md#3-attempt-1--signed-integer-parts-true-centers-and-open-history-d2-boundaries-c31), with rows $\mathcal{R}(H) = \{(j, s, \beta) \in \{0, \dots, K - 1\} \times \mathbb{N}_0 \times \mathbb{N}_0^m : v_0 s + (w \cdot \beta)/\theta < H\}$ of size $M = |\mathcal{R}(H)|$, columns $\mathcal{C}(H) = \{(h, \alpha) \in \mathbb{N}_0 \times \mathbb{N}_0^m : w_0 h + w \cdot \alpha \le H\}$ of size $N_{\mathrm{col}} \sim \rho^{-1} M$ ($\rho = K w_0 \theta^m / v_0 < 1$), errors $\varepsilon_i = P_i / q_i - x = -e_i / q_i$, and labels $(b, l) \in \mathcal{L} = \mathbb{N}_0^m \times \mathbb{N}_0$:

~~~math
A_{(j, s, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b \ge \beta} \binom{b}{\beta} j^{|b| - |\beta|} \varepsilon^{b - \beta} [t^s]\bigl((j x + \log(1 + t))^l\bigr),
~~~
~~~math
B_{(b, l), (h, \alpha)} = \mathbf{1}_{b \le \alpha,\, l \ge |\alpha| - |b|} \binom{\alpha}{b} \frac{h^{l - |\alpha| + |b|}}{(l - |\alpha| + |b|)!}.
~~~

### Theorem 2.1 (Rational Unitriangular $u$-Basis Reduction, Universal Diagonal Rescaling and Collinear Jet Ideal)

*For every fixed $(m, K, v_0, w_1, \dots, w_m, \theta, H)$, on the zero-tail matrix $A_{\mathcal{R}, \mathcal{L}}(\varepsilon)$:*

1. **Rational unitriangular row transformation:** *For each fixed $(j, \beta)$ with $w \cdot \beta < \theta H$, the row indices $s$ form the initial segment $0 \le s < s_{\max}(\beta) = \lceil (H - w \cdot \beta/\theta)/v_0 \rceil$. Since $\log(1 + t) = t - t^2/2 + \dots$ has unit-diagonal lower-triangular rational change-of-basis matrix $C_{s, r} = [t^s]((\log(1 + t))^r) \in \mathbb{Q}$ ($0 \le s, r < s_{\max}(\beta)$, $\det C = 1$ over $\mathbb{Q}$, with non-integral entries such as $C_{2, 1} = -1/2$ so $C$ does not preserve the integer lattice), left-multiplying $A_{\mathcal{R}, \mathcal{L}}(\varepsilon)$ by the block-diagonal rational unitriangular matrix $T^{-1} = \bigoplus_{j, \beta} C^{-1}$ yields the exact $u$-basis matrix*

~~~math
\widetilde{A}_{(j, r, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b \ge \beta}\, \mathbf{1}_{l \ge r}\, \binom{b}{\beta} \binom{l}{r} \varepsilon^{b - \beta} x^{l - r} j^{|b| - |\beta| + l - r}.
~~~

2. **Exact extra incidence constraints:** *In $\widetilde{A}$, every nonzero entry obeys both $b \ge \beta$ and $l \ge r$, and every $j = 0$ row satisfies $\widetilde{A}_{(0, r, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b = \beta}\, \mathbf{1}_{l = r}$, forcing the entire $j = 0$ jet simplex $\mathcal{R}_0(H) = \{(\beta, r) : v_0 r + (w \cdot \beta)/\theta < H\}$ into every label set $S$ with $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$.*

3. **Universal diagonal rescaling and ideal equivalence:** *For **every** $x \ne 0$ and **every** $\varepsilon \in (\mathbb{R} \setminus \{0\})^m$ (in particular for $x = \ln 2$ at every sign vector and every mixed-quality tuple $(\nu_1, \dots, \nu_m)$), setting $D_{\mathcal{R}} = \mathrm{diag}(\varepsilon^{-\beta} x^{-r})$ and $D_S = \mathrm{diag}(\varepsilon^b x^l)$ yields*

~~~math
\widetilde{A}_{\mathcal{R}, S}(\varepsilon) = D_{\mathcal{R}}\, \mathbf{U}_{\mathcal{R}, S}\, D_S, \qquad
\mathbf{U}_{(j, r, \beta), (b, l)} = \mathbf{1}_{b \ge \beta}\, \mathbf{1}_{l \ge r}\, \binom{b}{\beta} \binom{l}{r} j^{|b| - |\beta| + l - r} \in \mathbb{Z}_{\ge 0}.
~~~

*Consequently, for every fixed $M$-element set $S \subset \mathbb{N}_0^m \times \mathbb{N}_0$, the three conditions $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$, $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$, and the linear independence of $\{U^b V^l : (b, l) \in S\}$ as a basis of $\mathbb{Q}[U_1, \dots, U_m, V] / \mathcal{J}_H$ are equivalent, where $\mathcal{J}_H = \bigcap_{j=0}^{K-1} \mathfrak{b}_j(H)$ is the collinear-point jet ideal at $q_j = (j, \dots, j) \in \mathbb{Z}^{m+1}$ with $\mathfrak{b}_j(H) = \langle (U_1 - j)^{\beta_1} \cdots (U_m - j)^{\beta_m} (V - j)^r : (w \cdot \beta)/\theta + v_0 r \ge H \rangle$.*

*Proof.* Expanding $(j x + u)^l = \sum_{r=0}^l \binom{l}{r} (j x)^{l - r} u^r$ gives $[t^s]((j x + \log(1 + t))^l) = \sum_{r=0}^s C_{s, r} \binom{l}{r} (j x)^{l - r} \mathbf{1}_{l \ge r}$, so $C^{-1}$ extracts $\binom{l}{r} (j x)^{l - r} \mathbf{1}_{l \ge r}$ exactly. Factoring $\varepsilon^{b - \beta} x^{l - r} = (\varepsilon^{-\beta} x^{-r})(\varepsilon^b x^l)$ gives $\widetilde{A}_{\mathcal{R}, S}(\varepsilon) = D_{\mathcal{R}} \mathbf{U}_{\mathcal{R}, S} D_S$, with $D_{\mathcal{R}}, D_S$ invertible whenever $x \ne 0$ and all $\varepsilon_i \ne 0$. Finally, $\mathbf{U}_{(j, r, \beta), (b, l)} = (\beta! r!)^{-1} \partial_U^\beta \partial_V^r (U^b V^l)\big|_{U_i = V = j}$, so a polynomial $F = \sum_{(b, l) \in S} c_{b, l} U^b V^l$ lies in $\ker \mathbf{U}_{\mathcal{R}, S}$ if and only if $F \in \mathfrak{b}_j(H)$ for every $0 \le j < K$, i.e. $F \in \mathcal{J}_H$. Since the $K$ points $q_j$ are distinct, Chinese Remainder gives $\dim(\mathbb{Q}[U, V] / \mathcal{J}_H) = M = |\mathcal{R}(H)|$. $\square$

**Scope of Theorem 2.1.** For any fixed label set $S$, the zero-tail rank condition $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$ is independent of $x \ne 0$, the signs of $e_i$, and the mixed qualities $(\nu_1, \dots, \nu_m)$ (which enter only through the linear objective score $\sum_i \nu_i w_i b_i + \lambda l$). Because Theorem 2.1 treats the **zero-tail** matrix ($\tau_i = 0$), any transfer to the original truncated-log minor $M_{\mathcal{R}, \mathcal{C}'}$ must separately account for the omitted Taylor tails $\tau_i = G_i - \log(1 + t)$ or justify an exact full-row transformation preserving both the determinant and the required estimates.

### Exact Four-Layer Separation and Column Generating Function

On the column side, summing over $(b, l)$ yields the exact generating function

~~~math
\sum_{(b, l) \in \mathbb{N}_0^m \times \mathbb{N}_0} B_{(b, l), (h, \alpha)} U^b z^l = e^{h z} \prod_{i=1}^m (U_i + z)^{\alpha_i}.
~~~

This imposes two exact column-rank obstructions on any $S$ with $\mathrm{rank}(B_{S, \mathcal{C}(H)}) = M$:
1. **Upward-closed capacity cap:** For any upward-closed subset $\mathcal{U} \subseteq \mathbb{N}_0^m$, $|S_{\mathcal{U}}| = \#\{(b, l) \in S : b \in \mathcal{U}\} \le \#\{(h, \alpha) \in \mathcal{C}(H) : \alpha \in \mathcal{U}\}$. In particular, any label $(b, l)$ with $w \cdot b > H$ has an **identically zero row** in $B_{S, \mathcal{C}(H)}$.
2. **Single-$b$ rank cap:** For any fixed $b$, row $(b, l)$ of $B$ depends on $(h, \alpha)$ through $\mathbf{1}_{\alpha \ge b} \binom{\alpha}{b} \mathbf{1}_{l \ge d} h^{l - d}/(l - d)!$ where $d = |\alpha| - |b|$. Since $\{z^d e^{h z}\}$ are linearly independent for distinct $(h, d)$, the maximum number of $l$'s for a fixed $b$ is bounded by $\#\{(h, d) \in \mathbb{N}_0^2 : w_0 h + w_1 d \le H - w \cdot b\} \sim (H - w \cdot b)^2 / (2 w_0 w_1)$.

All four layers before absolute values are **strictly separated** on finite matrices (certified in [`verify.py`](verify.py)):

| Layer transition | Exact finite separating witness | Verified property |
| --- | --- | --- |
| **1 → 2:** Distinct labels vs combinatorial matching | $H = 6, K = 2, v_0 = 2, w = (1, 1), \theta = 3/4$ ($M = 48$), $\nu = 21/20, \lambda = 347/1000$, with incidence constraints $b \ge \beta, l \ge r$ and $j = 0 \implies (b, l) = (\beta, r)$ | Cheapest 48 labels (even including all 50 labels up to cutoff tie $3497/1000$) have $\max(b_1 + b_2) = 3$, whereas the 5 forced $j = 0$ rows at $|\beta| = 4, r = 0$ (including $\beta = (4, 0)$) require degree $4$, giving `sc_low = 116821/1000 < 120363/1000` (global matching lower bound over $\mathbb{N}_0^2 \times \mathbb{N}_0$) `< 16248/125 = 129984/1000` (exact top-120 Hungarian matching) |
| **2 → 3a:** Combinatorial matching vs algebraic rank of $A$ | (i) Collinear degree collision: $m = 1, K = 3, \beta = 0, r = 0$, $S = \{(0, 0), (1, 0), (0, 1)\}$; (ii) Off-diagonal kernel $(U - V)^3 \in \mathcal{J}_6$ at $m = 1, K = 4, v_0 = 2, w_1 = 1, \theta = 2/5, H = 6$ ($M = 24$) | (i) Perfect incidence matching exists, yet $U - V \in \mathcal{J}$ forces $\mathrm{rank}(\mathbf{U}_{\mathcal{R}, S}) = 2 < 3$; (ii) `lowM == match3 < rankA` with greedy matroid basis selecting 24 independent columns and `skipped = [(3, 0)]` |
| **3a → 3b:** Algebraic rank of $A$ vs simultaneous rank of $A, B$ | $M = 8$ simplex ($K = 2, v_0 = 2, w_0 = 1, w = (2, 3), \theta = 1/2, H = 6$) with 3 labels at $b = (3, 0)$ (where $\mathcal{C}(6)$ has only 1 column with $\alpha \ge (3, 0)$) | $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$, yet $\mathrm{rank}(B_{S, \mathcal{C}}) = 6 < 8$ |
| **3b → 4:** Simultaneous rank of $A, B$ vs signed noncancellation | $2 \times 2$ minor $\mathcal{R} = \{(1, 0, (0, 0)), (1, 1, (0, 0))\}$, $\mathcal{C}' = \{(1, (1, 0)), (1, (0, 1))\}$ at multi-exponent $E = (1, 1)$ | Every pair $S_{l_1, l_2} = \{((0, 1), l_1), ((1, 0), l_2)\}$ ($l_1 \ne l_2$) has $\det \widetilde{A} = \varepsilon_1 \varepsilon_2 (l_2 - l_1) x^{l_1 + l_2 - 1} \ne 0$ and $\det B = -1/(l_1! l_2!) \ne 0$, yet all $30$ pairs with $0 \le l_1 \ne l_2 \le 5$ cancel identically in $C_{\mathcal{R}, \mathcal{C}'}(1, 1) = 0$ (matching $\det \widetilde{M} = e^{2 x}(\varepsilon_1 - \varepsilon_2)$) |

### Theorem 2.2 (Corrected Mixed Score Normalization, Individual Kernel Families and Cutoff Failure in Phase 88 + History §D2)

*Let $S_{\mathrm{low}}(H) \subset \mathbb{N}_0^m \times \mathbb{N}_0$ be the unconstrained lowest-$M$ score set for $\sum_{i=1}^m \nu_i w_i b_i + \lambda l$ (resolving finite-$H$ cutoff ties by a fixed deterministic rule, e.g. lexicographic order on $(b, l)$, so $|S_{\mathrm{low}}(H)| = M$ exactly). Writing $z = \lim_{H \to \infty} \tau_H / H$ for the limiting score cutoff and $g = (\prod_{i=1}^m \nu_i)^{1/m}$, equating leading lattice volumes gives*

~~~math
\frac{z^{m+1}}{\lambda \prod_{i=1}^m \nu_i} = \frac{K \theta^m}{v_0}, \qquad
z = g y_0, \qquad
y_0^{m+1} = \frac{\lambda K \theta^m}{v_0 g} = \frac{\lambda \rho}{g w_0}
~~~

*(recovering the single power of $\nu$ in Phase 88 §4 when $\nu_i \equiv \nu$). Thus $S_{\mathrm{low}}(H)$ has limiting $b_i$-intercept $(z / \nu_i) H / w_i = (g / \nu_i) y_0 H / w_i$ and limiting $l$-intercept $(z / \lambda) H = (g y_0 / \lambda) H = (\theta / y_0)^m (K H / v_0)$. Then:*

1. **Off-diagonal kernel $(U_i - V)^c \in \mathcal{J}_H$:** *Writing $U_i - V = (U_i - j) - (V - j)$ shows $(U_i - V)^c \in \mathcal{J}_H$ whenever $c \ge c_i(H) := \lceil H / \min(w_i / \theta, v_0) \rceil$ (in particular $c \ge \lceil H / v_0 \rceil$ when $w_i / \theta \ge v_0$). For the least admissible exponent $c_i(H)$, the extreme monomials $U_i^{c_i(H)}$ and $V^{c_i(H)}$ have scores $\nu_i w_i c_i(H)$ and $\lambda c_i(H)$, so the limiting maximum score divided by $H$ across the support of $(U_i - V)^{c_i(H)}$ is*

~~~math
\sigma_i := \frac{\max(\nu_i w_i,\, \lambda)}{\min(w_i / \theta,\, v_0)}.
~~~

*Whenever $\sigma_i < z$, the entire support of $(U_i - V)^{c_i(H)}$ lies inside $S_{\mathrm{low}}(H)$ for all sufficiently large $H$ (cutting out a supported relation inside $S_{\mathrm{low}}(H)$, as in the $M = 24$ finite witness). Conversely, whenever $\sigma_i > z$, at least one extreme monomial ($U_i^{c_i(H)}$ or $V^{c_i(H)}$) has score strictly exceeding $z H$, pushing this specific individual relation $(U_i - V)^{c_i(H)}$ outside $S_{\mathrm{low}}(H)$ for all sufficiently large $H$ (leaving $\sigma_i = z$ to finite-$H$ rounding and ties, and excluding that individual supported relation only; with mixed qualities each index $i$ must be compared via its own $\nu_i w_i$).*
2. **Pairwise difference kernel $(U_i - U_{i'})^c \in \mathcal{J}_H$ ($w_i \le w_{i'}$):** *$(U_i - U_{i'})^c \in \mathcal{J}_H$ whenever $c \ge \lceil \theta H / w_i \rceil$. At separated weights $w_{i'} > (z / (\theta \nu_{i'})) w_i$, the top monomial $U_{i'}^c$ lies strictly outside $S_{\mathrm{low}}(H)$ (again excluding that individual supported relation only).*
3. **Product-ideal simplex and exact intercept conditions:** *Every product $\prod_{j=0}^{K-1} (U - j)^{c^{(j)}} (V - j)^{r^{(j)}} \in \mathcal{J}_H$ with $(w \cdot c^{(j)})/(\theta H) + (v_0 r^{(j)})/H \ge 1$ at each centre $j$ has leading exponent $(b, l) = (\sum_j c^{(j)}, \sum_j r^{(j)})$ satisfying $(w \cdot b)/(K \theta H) + (v_0 l)/(K H) \ge 1$; hence the open simplex $\{(b, l) : (w \cdot b)/(K \theta H) + (v_0 l)/(K H) < 1\}$ is a necessary bound on product leading exponents (conversely, at finite $H$, lying outside the continuous simplex does not guarantee splitting into $K$ admissible integer factors—for instance, at $m = 1, K = 2, w_0 = 1, w_1 = 3, \theta = 1/2, v_0 = 6, H = 7$, $U^3$ has $9/7 > 1$ yet every centre tests jets of degree $< 2$, so no pure-$U$ product has degree $< 4$ and no degree-$\le 3$ relation reduces $U^3$, recurring at $H = 6n + 1$ with degree $2n + 1$). In the continuous limit, the low simplex $S_{\mathrm{low}}(H)$ sits strictly inside this product-ideal simplex if and only if **both** $z < K \theta \nu_{\min}$ (on the $b_i$-axes) **and** $z / \lambda < K / v_0$, i.e. $(\theta / y_0)^m < 1 \iff y_0 > \theta \iff \lambda K / (v_0 g) > \theta$ (on the $V$-axis). When $y_0 < \theta$, the low set reaches beyond $K H / v_0$ on the $V$-axis and (when $z < \theta \nu_{\max}$) misses forced $j = 0$ $b$-labels. As a finite example at $m = 1, K = 2, v_0 = 1/2, w_1 = 5, \theta = 1/5, H = 25$, the row cutoff $25 \beta + r/2 < 25$ forces $\beta = 0$ only, so $U(U - 1) \in \mathcal{J}_{25}$ reduces $U^2$ to $U$ modulo $\mathcal{J}_{25}$ (creating a linear dependence inside $S_{\mathrm{low}}(25)$, though not excluding $U^2$ from every basis); as soon as $H > 25$ the first $U$-derivative $\beta = 1$ enters and $U(U - 1) \notin \mathcal{J}_H$, while for growing $H$ the pure-$U$ product generator is $U^{d_H}(U - 1)^{d_H}$ with $d_H = \lceil \theta H / w_1 \rceil$ (establishing an asymptotic rank cost requires a growing-degree family and a count of independent relations).*
4. **Forced-label and column-cap failure of literal $S_{\mathrm{low}}(H)$ in Phase 88 §3 + History §D2:** *Containing all forced $j = 0$ labels $\mathcal{R}_0(H)$ in the limit requires both $z \ge \theta \nu_{\max}$ and $z \ge \lambda / v_0$ (equivalently $y_0 \le K^{1/m} \theta$), whereas staying inside the column cap $w \cdot b \le H$ throughout $S_{\mathrm{low}}(H)$ requires $z \le \nu_{\min}$. In the actual [Phase 88 §3](../../phase88/Interpolation/README.md#3-explicit-parameters-that-work) family with [History §D2](../../phase89/History/README.md#d2--one-minor-at-several-qualities)'s balanced mixed qualities $\nu_i = 1 + (1 \pm 1/20)/d$, put $t = 1/(100 d)$ ($m = 100 t^{-2}\lceil \log_2(1/t) \rceil$, $\rho = 1/2$, $w_0 = (1 - t + t^2)^{-m}$, $\theta = (1 - t + 2 t^2)^2 + t^2$). Then $\nu_{\min} = 1 + 95 t$, $\nu_{\max} = 1 + 105 t$, $g = \sqrt{\nu_{\min}\nu_{\max}} = 1 + 100 t + O(t^2)$, $\theta = 1 - 2 t + O(t^2)$, and $y_0 = (\lambda \rho / (g w_0))^{1/(m+1)} = 1 - t + O(t^2)$ (since $1/(m+1) = O(t^2/\log(1/t))$). Consequently,*

~~~math
\theta \nu_{\max} = 1 + 103 t + O(t^2) \;>\; z = g y_0 = 1 + 99 t + O(t^2) \;>\; \nu_{\min} = 1 + 95 t.
~~~

*Hence for large fixed admissible $d$ and then large $H$, axis labels near the heavy-quality jet intercept $\theta H / w_i$ ($\nu_i = \nu_{\max}$) are missing from $S_{\mathrm{low}}(H)$ (giving $\det \mathbf{U}_{\mathcal{R}(H), S_{\mathrm{low}}(H)} = 0$), while axis labels near the light-quality score intercept $(z / \nu_{\min}) H / w_i$ ($\nu_i = \nu_{\min}$) satisfy $w \cdot b > H$ and have zero rows in $B$ (giving $\mathrm{rank}(B_{S_{\mathrm{low}}(H), \mathcal{C}(H)}) < M$). Thus the literal lowest-$M$ set $S_{\mathrm{low}}(H)$ fails **both** rank tests in this family. This does **not** quantify the asymptotic replacement cost of restoring full simultaneous rank. Likewise, while the fixed-$b$ single-coordinate column cap of $B$ scales as $\Theta(H^2/(w_0 w_1)) \gg \Theta(H)$, this gives no simultaneous rank conclusion across growing collections of $b$.*

*Proof.* The volume ratio of $\{ \sum_i \nu_i w_i b_i + \lambda l \le z H \}$ to $\mathcal{R}(H)$ is $(z^{m+1}/(\lambda \prod_i \nu_i)) / (K \theta^m / v_0)$, giving $z = g y_0$ with $y_0^{m+1} = \lambda K \theta^m / (v_0 g)$ and $g y_0 / \lambda = (K \theta^m / v_0)/y_0^m = (\theta / y_0)^m (K / v_0)$. Claims (1)–(3) follow from expanding the three polynomial families in local coordinates at each $q_j = (j, \dots, j)$ and comparing axis intercepts. Claim (4) follows directly from the $t$-expansions above (supplemented by auxiliary smaller-dimension exact $2(m+1)$-th `Fraction` power checks at $(d, m) = (10, 1000)$ and $(20, 2000)$ in [`verify.py`](verify.py); Phase 88's actual formula gives $m \approx 10^9$ and $4.4 \times 10^9$ at $d = 10, 20$, while the asymptotic proof stands independently). $\square$

### Proposition 2.3 (Full-Rank Counterfamilies, Finite Mixed-Quality Check and Open Integer-Side Matching)

1. **Unconditional full-$A$-rank closure of $y_0 \le \theta$:** *For **every** $m, K, w, v_0, \theta, H$, ordering both $\beta$ and $b$ by decreasing total degree puts $\mathbf{U}_{\mathcal{R}(H), S_1(H)}$ on $S_1(H) = \{(\beta, l) : w \cdot \beta < \theta H,\; 0 \le l < K s_{\max}(\beta)\}$ in **block lower-triangular** form (since nonzero entries satisfy $b \ge \beta \implies |b| \ge |\beta|$) with confluent Hermite–Vandermonde diagonal blocks, giving*

~~~math
\bigl|\det \mathbf{U}_{\mathcal{R}(H), S_1(H)}\bigr| = \prod_{w \cdot \beta < \theta H} \prod_{0 \le j_1 < j_2 < K} (j_2 - j_1)^{s_{\max}(\beta)^2} > 0.
~~~

*Its normalized score converges to $\bar\nu \theta m/(m + 2) + \lambda K / ((m + 2) v_0)$. Under the corrected normalization $y_0^{m+1} = \lambda K \theta^m / (v_0 g)$, the condition $y_0 \le \theta$ is equivalent to the weak inequality $\lambda K / v_0 \le g \theta$ (homogeneous: $\lambda K / v_0 \le \nu \theta$). Subtracting the row offset $\bar\nu \theta m/(m + 2)$ and using $a_* \le m/(m + 2)$ gives a relaxed margin at most $(g \theta - 2)/(m + 2) < 0$ whenever $g \theta < 2$ (in particular when all $1 < \nu_i \le 2$ and $\theta < 1$). Note that the erroneous $g^m$-denominator formula fails here: at $m = 10, \nu = 3/2, \theta = 9/10, K = 40, v_0 = 1, w_0 = 1/100$ (certified in [`verify.py`](verify.py)), $\rho < 1$ and $\lambda K / v_0 < \theta \nu^{10}$ yet $-1 + \lambda K / ((m + 2) v_0) > 0$ even at $a_* = 0$, whereas under the corrected normalization $\lambda K / v_0 > \nu \theta$ so $y_0 > \theta$. $S_1(H)$ establishes full $A$-rank only and does not supply a cheap common $(A, B)$ basis at separated parameters.*
2. **Shifted order-ideal local determinant ($K = 2$):** *For $K = 2$, any downward-closed finite set $\mathcal{D} \subset \mathbb{N}_0^{m+1}$ (in particular $\mathcal{R}_0(H)$) and any shift $\Delta = (\delta, \delta_0) \in \mathbb{N}_0^{m+1}$, the binomial matrix $M_{\mathcal{D}, \Delta}[(\beta, r), (\beta' + \delta, r' + \delta_0)] = \binom{r' + \delta_0}{r} \prod_{i=1}^m \binom{\beta'_i + \delta_i}{\beta_i}$ satisfies $\det M_{\mathcal{D}, \Delta} = 1$.* (*Proof:* multiplication by $U^\delta V^{\delta_0}$ is a unit in $\mathbb{Q}[[U - 1, V - 1]]$, preserving the monomial ideal $\mathfrak{a}_{\mathcal{D}} = \langle (U - 1)^\beta (V - 1)^r : (\beta, r) \notin \mathcal{D} \rangle$, and expanding $U^{\beta'} V^{r'} = (1 + u)^{\beta'} (1 + t)^{r'}$ is unit upper-triangular on $\mathcal{D}$.) *This gives a local determinant rather than a cheap common basis at separated parameters.*
3. **Finite mixed-quality simultaneous full-rank certificate at $H = 9$:** *At $m = 2, K = 4, v_0 = 1, w_0 = 1/2, w = (2, 4), \theta = 1/2, H = 9$ ($\rho = 1/2, M = 64, N_{\mathrm{col}} = 79$, both coordinates active, successive weight ratio $w_2 / w_1 = 2$ — far below History §D2's asymptotic separation requirement), [`verify.py`](verify.py) certifies in exact `Fraction` arithmetic over the dyadic enclosure $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ of true $\lambda = (\ln 2)/2$ that for both $(\nu_1, \nu_2) = (1.095, 1.105)$ and $(1.05, 1.40)$, the literal unconstrained lowest-$64$ set $S_{\mathrm{low}}(9)$ is identical across $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$, strictly separated from the $65$th score ($\max_{S_{\mathrm{low}}} \mathrm{sc}(\cdot; \lambda_{\mathrm{hi}}) < \min_{\notin S_{\mathrm{low}}} \mathrm{sc}(\cdot; \lambda_{\mathrm{lo}})$) with search box $\{2 b_1 + 4 b_2 \le 9,\; 0 \le l < 25\}$ exhausting all of $\mathbb{N}_0^2 \times \mathbb{N}_0$ (since $\tau_{64} < 8 < \min(\nu_1, \nu_2) \cdot 10$ and $\tau_{64} < 25 \lambda_{\mathrm{lo}}$), and achieves simultaneous full rank $\mathrm{rank}(\mathbf{U}_{\mathcal{R}, S_{\mathrm{low}}}) = \mathrm{rank}(B_{S_{\mathrm{low}}, \mathcal{C}}) = 64/64$. This is a finite certificate only and does not imply asymptotic closure at separated parameters.*
4. **Integer-side necessary incidence conditions (matching cost Open):** *In the integer row expansion ([Phase 88 §2](../../phase88/Interpolation/README.md#2-the-two-estimates-on-the-same-minor)), the scalar factor $[t^{s - l}] \prod_{i=1}^m G_i(t)^{b_i - \beta_i}$ ($\operatorname{ord}_{t=0} G_i = 1$, $\deg_t G_i = T_i - 1$) imposes **both** the lower order condition and the upper degree condition*

~~~math
|b| - |\beta| \;\le\; s - l \;\le\; \sum_{i=1}^m (T_i - 1)(b_i - \beta_i)
~~~

*alongside $j' = j$, $b \ge \beta$ and $w_0 l + w \cdot b \le H$ (in particular $s = 0 \implies (b, l) = (\beta, 0)$ and $b = \beta \implies l = s$). A naïve volume-preserving continuum dilation $(b, l) = (\gamma \beta, \gamma^{-m} s)$ ($\gamma > 1$) violates the lower order condition $l + |b| - |\beta| \le s$ whenever $(1 - \gamma^{-m}) s < (\gamma - 1)|\beta|$ (in particular on every $s = 0, \beta \ne 0$ row); for fixed weights this failing region occupies a persistent positive asymptotic fraction of the row simplex as $H \to \infty$, and Phase 90's two-constraint Hall argument does not impose these constraints. Retaining the exact necessary incidence conditions above, the **integer-side matching cost remains Open**.*

**G1 summary.** Fixed-set zero-tail algebraic rank of $A$ is invariant under $(x, \varepsilon, \nu)$ (Theorem 2.1), four finite layers are strictly separated, and literal $S_{\mathrm{low}}(H)$ fails both rank tests in the Phase 88 §3 + History §D2 family (Theorem 2.2(4)). Quantifying the asymptotic replacement cost for a common full-rank basis of $(A, B)$ at separated parameters, transferring to the full truncated-log minor with tails $\tau_i$, bounding the integer-side matching cost under the full constraints, and controlling signed noncancellation all remain **Open**.

---

## 3. G2 · Multi-Scale Varying-Residue Overlap and Balanced Beta-Slice Valuation Bounds (`CrossBase` §F3)

At paired binary and ternary information scales $q_m = 2^m$ and $r_m = 3^{n(m)}$ with $n(m) = \lfloor m \log_3 2 \rfloor$ ($r_m \le q_m < 3 r_m$), define $P_{2, m} = \lfloor q_m x + 1/2 \rfloor$, $e_{2, m} = q_m x - P_{2, m}$, $P_{3, n(m)} = \lfloor r_m x + 1/2 \rfloor$, $e_{3, n(m)} = r_m x - P_{3, n(m)}$, and the signed Bézout eliminant

~~~math
\Delta_{2, 3}(m) = r_m P_{2, m} - q_m P_{3, n(m)} = q_m e_{3, n(m)} - r_m e_{2, m} \in \mathbb{Z}.
~~~

For $x = \ln 2 \in (2/3, 3/4)$ and every $m \ge 2$, $\Delta_{2, 3}(m) \ne 0$ (verified through $m = 120$ in [`verify.py`](verify.py)), giving the exact scale-weighted inequality

~~~math
|e_{3, n(m)}| + \frac{r_m}{q_m} |e_{2, m}| \ge \frac{|\Delta_{2, 3}(m)|}{q_m} \ge \frac{1}{q_m} = 2^{-m},
~~~

where the weight $r_m / q_m \in (1/3, 1]$ necessarily sits on $|e_{2, m}|$ (refuted in the reversed position at the $j = 1$ Bézout anchor $r_7 a - q_{12} c = 1$).

### Exact Multi-Window Coupling Identity and Single-Window Run Cap

Across any two scales $m_1 < m_2$ for the **same** real $x$, substituting $P_{2, m_2} = 2^{m_2 - m_1} P_{2, m_1} + C_2(m_1, m_2)$ and $P_{3, n_2} = 3^{n_2 - n_1} P_{3, n_1} + C_3(n_1, n_2)$ gives the exact multi-window Bézout coupling law

~~~math
\Delta_{2, 3}(m_2) = 2^{m_2 - m_1} 3^{n_2 - n_1} \Delta_{2, 3}(m_1) + r_2 C_2(m_1, m_2) - q_2 C_3(n_1, n_2).
~~~

Inside a **single** simultaneous zero-carry window ($C_2(m_1, m_2) = C_3(n_1, n_2) = 0$) with $\Delta_{2, 3}(m_1) = j \ne 0$, the eliminant grows exponentially as $|\Delta_{2, 3}(m_2)| = 2^{m_2 - m_1} 3^{n_2 - n_1} |j|$. Since $|e_{2, m_2}|, |e_{3, n_2}| < 1/2$ forces $|\Delta_{2, 3}(m_2)| < (q_2 + r_2)/2 \le q_2$, we obtain the exact residue-dependent single-window run ceiling

~~~math
3^{n(m_2) - n(m_1)} |j| < 2^{m_1} \implies m_2 - m_1 < m_1 - \log_2 |j| + \log_2 3,
~~~

shrinking the maximum simultaneous quiet duration by $\log_2 |j|$ bits when $|j|$ grows. Past that single-run endpoint, the coupling law alone does not prevent finite comparable-scale overlap:

### Theorem 3.1 (Unconditional Elementary Multi-Scale Comparable Overlap with Controlled Varying Residues)

*Fix any rational $\alpha \in (0, 1)$ and any integer $k \ge 1$ with $(1 + \alpha)^k < 2$ (in particular, at shrinking quality $\alpha = 1/d$, any $k \le \lfloor (\log 2) d \rfloor - 1$ comparable scales). For all sufficiently large $m_1$, let $m_1 < m_2 < \dots < m_k$ be any $k$ comparable scales inside $[m_1, 2 m_1]$ satisfying*

~~~math
m_{i+1} - (1 + \alpha) m_i \ge 4 \log_2(m_k) + 20 \quad (1 \le i < k), \qquad
2 m_1 - (1 + \alpha) m_k \ge 4 \log_2(m_k) + 20.
~~~

*Set $L_{2, i} = \lfloor \alpha m_i \rfloor$, $L_{3, i} = \lfloor \alpha n(m_i) \rfloor$, $\varepsilon_{2, i} = 2^{-L_{2, i}}$, $\varepsilon_{3, i} = 3^{-L_{3, i}}$, and define the synchronized zero-block sets $B_{m_i}(\alpha) = \{x \in [0, 1) : \{2^{m_i} x\} < \varepsilon_{2, i}\}$ and $T_{m_i}(\alpha) = \{x \in [0, 1) : \{3^{n(m_i)} x\} < \varepsilon_{3, i}\}$ together with the restricted sub-boxes*

~~~math
B'_{m_i}(\alpha) = \left\{x \in [0, 1) : \{2^{m_i} x\} \in \left[0,\, \frac{1}{8}\varepsilon_{2, i}\right)\right\}, \qquad
T'_{m_i}(\alpha) = \left\{x \in [0, 1) : \{3^{n(m_i)} x\} \in \left[\frac{1}{2}\varepsilon_{3, i},\, \varepsilon_{3, i}\right)\right\}.
~~~

*With $p = 4 k m_k \ge 4$, the restricted overlap set $\Omega'(m_1, \dots, m_k; \alpha) = \bigcap_{i=1}^k (B'_{m_i}(\alpha) \cap T'_{m_i}(\alpha)) \subset \Omega(m_1, \dots, m_k; \alpha)$ has strictly positive Lebesgue measure:*

~~~math
\mu\bigl(\Omega(m_1, \dots, m_k; \alpha)\bigr) \ge \mu\bigl(\Omega'(m_1, \dots, m_k; \alpha)\bigr) \ge \frac{1}{2} (4 p)^{-2k} \prod_{i=1}^k 2^{-L_{2, i}} 3^{-L_{3, i}} > 0.
~~~

*Moreover, for all sufficiently large $m_1$, every $x \in \Omega'(m_1, \dots, m_k; \alpha)$ (in particular, uncountably many irrationals for each fixed finite configuration $(m_1, \dots, m_k)$) simultaneously realizes all $k$ synchronized zero blocks with **positive, strictly increasing** Bézout residues*

~~~math
1 \le \frac{1}{4} q_{m_i}^{1 - \alpha} < \Delta_{2, 3}(m_i) < 3^{1 + \alpha} q_{m_i}^{1 - \alpha} < 9 q_{m_i}^{1 - \alpha}, \qquad
\Delta_{2, 3}(m_1) < \Delta_{2, 3}(m_2) < \dots < \Delta_{2, 3}(m_k).
~~~

*Proof.* Because $(1 + \alpha)^k < 2$, the ratio $(1 + \alpha)^{k - 1}$ is strictly below $2 / (1 + \alpha)$, so the two gap conditions grow linearly in $m_1$ and hold for all sufficiently large $m_1$. For any $\varepsilon \in (0, 1/2]$ and integer $p \ge 4$ with $U = p / \varepsilon \in \mathbb{Z}_{\ge 1}$, define the nonnegative $p$-fold boxcar convolution on $\mathbb{R} / \mathbb{Z}$ by

~~~math
g_{\varepsilon, p}(t) = \left(\frac{p}{\varepsilon}\right)^{p - 1} \bigl(\mathbf{1}_{[0, \varepsilon/p)} * \dots * \mathbf{1}_{[0, \varepsilon/p)}\bigr)(t).
~~~

Inductively, $0 \le g_{\varepsilon, p}(t) \le \mathbf{1}_{[0, \varepsilon)}(t)$ everywhere on $\mathbb{R} / \mathbb{Z}$, its zeroth Fourier coefficient is $\hat g_{\varepsilon, p}(0) = \varepsilon / p$, and for $u \in \mathbb{Z} \setminus \{0\}$,

~~~math
|\hat g_{\varepsilon, p}(u)| = \frac{\varepsilon}{p} \left|\frac{\sin(\pi u \varepsilon / p)}{\pi u \varepsilon / p}\right|^p \le \frac{\varepsilon}{p} \min\left(1,\, \left(\frac{U}{\pi |u|}\right)^p\right).
~~~

Since $U = p / \varepsilon \ge 8$ is an integer, summing on $|u| \le U$ gives $\le (2 U + 1) / U = 2 + 1/U < 3$. On $|u| > U$, integral comparison gives $\sum_{u = U + 1}^\infty u^{-p} \le \int_U^\infty t^{-p}\, dt = U^{1 - p}/(p - 1)$, and since $p \ge 4$ satisfies $2/(p - 1) \le 2/3 < (\pi / 3)^p$,

~~~math
\sum_{|u| > U} |\hat g_{\varepsilon, p}(u)| \le \frac{2}{U} \left(\frac{U}{\pi}\right)^p \frac{U^{1 - p}}{p - 1} = \frac{2}{p - 1} \pi^{-p} \le 3^{-p}, \qquad
\|\hat g_{\varepsilon, p}\|_{\ell^1(\mathbb{Z})} < 3 + 3^{-p} < 4.
~~~

Now set $\varepsilon'_{2, i} = \frac{1}{8}\varepsilon_{2, i} = 2^{-(L_{2, i} + 3)}$ and $\varepsilon'_{3, i} = \frac{1}{2}\varepsilon_{3, i} = \frac{1}{2} 3^{-L_{3, i}}$, with exact integer cutoffs $U'_{2, i} = p / \varepsilon'_{2, i} = 8 p \cdot 2^{L_{2, i}}$ and $U'_{3, i} = p / \varepsilon'_{3, i} = 2 p \cdot 3^{L_{3, i}}$. Writing $h_{3, i}(t) = g_{\varepsilon'_{3, i}, p}(t - \frac{1}{2}\varepsilon_{3, i})$ (supported inside $[\frac{1}{2}\varepsilon_{3, i}, \varepsilon_{3, i})$, with $|\hat h_{3, i}(v)| = |\hat g_{\varepsilon'_{3, i}, p}(v)|$ identically), we integrate the pointwise minorant:

~~~math
\mu(\Omega') \ge I' = \int_0^1 \prod_{i=1}^k g_{\varepsilon'_{2, i}, p}(q_{m_i} x)\, h_{3, i}(r_{m_i} x)\, dx
= \sum_{\sum u_i q_{m_i} + \sum v_i r_{m_i} = 0} \prod_{i=1}^k \hat g_{\varepsilon'_{2, i}, p}(u_i)\, \hat h_{3, i}(v_i).
~~~

The main term $(u, v) = (0, 0)$ equals $I'_{\mathrm{main}} = p^{-2k} \prod_{i=1}^k \varepsilon'_{2, i} \varepsilon'_{3, i} = (4 p)^{-2k} \prod_{i=1}^k 2^{-L_{2, i}} 3^{-L_{3, i}} \ge (16 k m_k)^{-2k} 4^{-k m_k}$. For any nonzero tuple $(u, v)$ in the low-frequency box $|u_i| \le U'_{2, i}$, $|v_i| \le U'_{3, i}$ ($1 \le i \le k$), write $A = \sum_{i=1}^k u_i 2^{m_i}$ and $B = \sum_{i=1}^k v_i 3^{n_i}$. By the first gap condition, $\sum_{i \le j} U'_{2, i} 2^{m_i} < 2^{m_{j+1} - 1}$ and $\sum_{i \le j} U'_{3, i} 3^{n_i} < 3^{n_{j+1} - 1}$ for large $m_1$, so $A = 0 \iff u = 0$ and $B = 0 \iff v = 0$; hence $A = -B \ne 0$ whenever $(u, v) \ne (0, 0)$. Since $2^{m_1} \mid A$ and $3^{n_1} \mid B = -A$ with $\gcd(2, 3) = 1$,

~~~math
\frac{1}{3} 2^{2 m_1} < 2^{m_1} 3^{n_1} \le |A| \le \sum_{i=1}^k U'_{2, i} 2^{m_i} \le 64 k m_k 2^{(1 + \alpha) m_k},
~~~

contradicting $2 m_1 - (1 + \alpha) m_k \ge 4 \log_2(m_k) + 20$ for large $m_1$. Thus zero nonzero low-frequency terms exist. Every remaining term has some coordinate exceeding its cutoff, so summing over the $2 k$ coordinates gives

~~~math
|I'_{\mathrm{tail}}| \le 2 k \cdot 4^{2k - 1} \cdot 3^{-p} = \frac{k}{2} \cdot 16^k \cdot 81^{-k m_k} < \frac{1}{2} I'_{\mathrm{main}}
~~~

for large $m_1$, yielding $\mu(\Omega') \ge I'_{\mathrm{main}} - |I'_{\mathrm{tail}}| \ge \frac{1}{2} I'_{\mathrm{main}} > 0$.

Finally, for any $x \in \Omega'$ and large $m_1$ (so $L_{2, i} \ge 2, L_{3, i} \ge 1$), nearest integers equal floors, so $e_{2, m_i} = \{q_{m_i} x\} \in [0, \frac{1}{8} 2^{-L_{2, i}})$ and $e_{3, n_i} = \{r_{m_i} x\} \in [\frac{1}{2} 3^{-L_{3, i}}, 3^{-L_{3, i}})$. Using $L_{3, i} \le \alpha n_i$, $r_{m_i} \le q_{m_i} < 3 r_{m_i}$, and $L_{2, i} > \alpha m_i - 1$, $L_{3, i} > \alpha n_i - 1$:

~~~math
q_{m_i} e_{3, n_i} \ge \frac{1}{2} q_{m_i} 3^{-\alpha n_i} \ge \frac{1}{2} q_{m_i}^{1 - \alpha}, \qquad
0 \le r_{m_i} e_{2, m_i} < \frac{1}{8} q_{m_i} \cdot 2 q_{m_i}^{-\alpha} = \frac{1}{4} q_{m_i}^{1 - \alpha},
~~~

and $q_{m_i} e_{3, n_i} < q_{m_i} \cdot 3 r_{m_i}^{-\alpha} < 3^{1 + \alpha} q_{m_i}^{1 - \alpha} < 9 q_{m_i}^{1 - \alpha}$. Subtracting gives $\frac{1}{4} q_{m_i}^{1 - \alpha} < \Delta_{2, 3}(m_i) < 3^{1 + \alpha} q_{m_i}^{1 - \alpha} < 9 q_{m_i}^{1 - \alpha}$. For large $m_1$, $\frac{1}{4} q_{m_1}^{1 - \alpha} \ge 1$ (excluding the zero cell near $0$) and $(1 - \alpha)(m_{i+1} - m_i) \ge 6$ gives $\Delta_{2, 3}(m_{i+1}) / \Delta_{2, 3}(m_i) > \frac{1}{36} 2^6 > 1$, so $\Delta_{2, 3}(m_1) < \dots < \Delta_{2, 3}(m_k)$. $\square$

**Quantifier scope.** Theorem 3.1 is a finite-configuration positive-measure result: the real $x$ may depend on the chosen finite tuple $(m_1, \dots, m_k)$. By contrast, [`GF-642`](../../phase89/CrossBase/README.md) constructs a **single computable irrational** in every open interval realizing infinitely many (ineffectively spaced) synchronized stages. Theorem 3.1 neither implies `GF-642`'s single-real infinite-stage quantifier nor establishes a universal "no multi-window compatibility loss" statement.

**Separate finite 4-stage witness inside the 12-bit prefix cell of $\ln 2$ (`verify.py`).** Independently of Theorem 3.1 (its end scale $m_4 = 59 > 2 \cdot 15 = 2 m_1$ and $(5/4)^4 = 625/256 > 2$ place it outside Theorem 3.1's hypotheses), [`verify.py`](verify.py) certifies a strictly nested 4-stage synchronized overlap chain at $\alpha = 1/4$ inside the exact 12-bit binary prefix cell $[2839/4096, 355/512)$ of $\ln 2$:

| Stage | Binary $(m, L_2)$ | Ternary $(n, L_3)$ | Scale ratio $m_i / m_{i-1}$ | Signed residue $j_i = r_i a_i - q_i c_i$ |
| --- | --- | --- | --- | --- |
| 1 | $(15, 3)$ | $(9, 2)$ | — | $-332$ |
| 2 | $(24, 6)$ | $(15, 3)$ | $1.600 < 5/3$ | $-76685$ |
| 3 | $(37, 9)$ | $(23, 5)$ | $1.542 < 5/3$ | $+15687634$ |
| 4 | $(59, 14)$ | $(37, 9)$ | $1.595 < 5/3$ | $-5546175608002$ |

The midpoint $x_{\mathrm{wit}}$ of the innermost overlap interval matches the first $12$ bits of $\ln 2$ and realizes all four synchronized binary/ternary zero runs with exact signed residues $j_1, j_2, j_3, j_4$.

### Theorem 3.2 (Exact Beta-Slice Valuation Loss, Cost-Free Counterexample and Cost-Inclusive Failure of the Balanced Relaxed Test)

*In a mixed-radix Phase 88 minor with $p \ge 1$ binary and $t \ge 1$ ternary coordinates ($p + t = m$), consider the **$K$-copy** integer-label set $\mathcal{L}_{\mathrm{int}}(H) = \{(j, b, l) \in \{0, \dots, K - 1\} \times \mathbb{N}_0^m \times \mathbb{N}_0 : w_0 l + w^{(2)} \cdot b^{(2)} + w^{(3)} \cdot b^{(3)} \le H\}$, which has asymptotic size $(K / \rho) M$ so that an $M$-subset has selection fraction $q_* = \rho / K = x_0^m \in (0, 1)$ (equivalently $M / K$ labels per centre $j$ asymptotically; without the $K$ copies an $M$-subset of $\{(b, l)\}$ would have fraction $\rho$). Let $a_{2, *}(q_*)$ and $a_{3, *}(q_*)$ be the exact limiting minimum normalized averages of $U = (w^{(2)} \cdot b^{(2)})/H$ and $V = (w^{(3)} \cdot b^{(3)})/H$ minimized **separately** over $M$-subsets of $\mathcal{L}_{\mathrm{int}}(H)$. (As in [Phase 90 §4](../../phase90/Logarithms/README.md#paired-cross-base-eliminant-and-why-crossbase-f3-remains-open), $a_{2, *}(q_*)$ and $a_{3, *}(q_*)$ are relaxed lower bounds on the surviving minimal valuations of an actual minor after row offsets; upper bounds on $a_{2, *}, a_{3, *}$ do not upper-bound actual surviving valuations.) Then:*

1. **Exact truncated-Beta identity (all $p, t \ge 1$):** *For every $p, t \ge 1$ and $q_* \in (0, 1)$, with $u_{2, *} \in (0, 1)$ the unique root of $\mathbb{P}(\mathrm{Beta}(p, t + 2) \le u_{2, *}) = \sum_{j=p}^{m+1} \binom{m+1}{j} u_{2, *}^j (1 - u_{2, *})^{m+1-j} = q_*$,*

~~~math
a_{2, *}(q_*) = \frac{p}{m + 2} \left(1 - \frac{1}{q_*} \binom{m + 1}{p} u_{2, *}^p (1 - u_{2, *})^{t + 2}\right),
~~~

*and symmetrically with $p \leftrightarrow t$ for $a_{3, *}(q_*)$.*
2. **Uniform $\Omega(1/\sqrt{m})$ balanced relaxed loss ($K \ge 2, \rho < 1$):** *For balanced mixing ($p = t = m/2$, even $m \ge 2$) and **every** $0 < q_* \le 1/2$ (which holds for every multi-centre choice $K \ge 2$ and $\rho < 1$),*

~~~math
a_{2, *}(q_*) + a_{3, *}(q_*) \le 1 - \frac{1}{10\sqrt{m}}.
~~~

3. **Balanced large-deviation upper bound ($p = t = m/2$):** *For **balanced** mixing ($p = t = m/2$, even $m \ge 2$) and $K / \rho \ge m + 2$ (equivalently $(m + 2)^{2/m} x_0^2 \le 1$),*

~~~math
a_{2, *}(q_*) + a_{3, *}(q_*) \le u_{2, *} + u_{3, *} \le 1 - \sqrt{1 - (m + 2)^{2/m} x_0^2}.
~~~

*Balance $p = t = m/2$ is essential: at $m = 4, p = 1, t = 3, q_* = 10^{-12}$, $\mathbb{P}(\mathrm{Beta}(3, 3) \le 10^{-5}) < 10(10^{-5})^3 < q_*$, so $u_{3, *} > 10^{-5}$ alone exceeds $1 - \sqrt{1 - \sqrt{6} \cdot 10^{-6}} < 3 \cdot 10^{-6}$ (certified in [`verify.py`](verify.py)). In the balanced case, at $x_0 = 1 - t_0$ ($t_0 \to 0^+$) under the condition $\log(m + 2) / m = o(t_0)$, this yields the one-sided deficit lower bound $1 - (a_{2, *}(q_*) + a_{3, *}(q_*)) \ge \sqrt{2 t_0}(1 - o(1)) = \Omega(t_0^{1/2})$ (no equality is claimed without a matching reverse bound).*
4. **Cost-free counterexample vs cost-inclusive failure of the balanced relaxed test:**
   - **Cost-free failure (withdrawal of cost-free $m = \Omega(d^4)$):** *Dropping the right-hand costs of [Phase 88 §4 (*)](../../phase88/Interpolation/README.md#4-optimizing-the-weighted-average) permits $v_0 \to 0$ and fails to obstruct even $m = d$. Specifically, for even $m = d \to \infty$, take $K = w_0 = 2$, $\rho = \theta = 1/2$, $v_0 = 8 \cdot 2^{-m}$ and $\nu = 1 + 1/d$ (satisfying $\rho = K w_0 \theta^m / v_0 = 1/2$, allowing arbitrarily separated positive weights, and fixing $q_* = 1/4$). Since $\mathrm{Var}(\mathrm{Beta}(m/2, m/2 + 2)) \sim 1/(4 m) \to 0$, Cauchy–Schwarz on a set of probability $1/4$ gives $a_{2, *}(1/4) = a_{3, *}(1/4) \to 1/2$, while $y_0 = (\lambda \rho / (\nu w_0))^{1/(m+1)} \to 1$, whence*

~~~math
a_{2, *}(1/4) + a_{3, *}(1/4) + \nu y_0 - 1 - \nu \theta \frac{m}{m + 2} \longrightarrow \frac{1}{2} > 0
~~~

   *at $m = d$ (verified by exact rational lower bounds at $m = d = 20, 30$ in [`verify.py`](verify.py)).*
   - **Cost-inclusive failure of balanced relaxed test ($*_{\mathrm{mix}}$):** *By contrast, retaining Phase 88 (*)'s two right-hand costs with homogeneous $\nu \in (1, 2]$, $F \ge 1$, $\lambda = (\log 2)/2$, $y_0 = (\lambda \rho / (\nu w_0))^{1/(m+1)}$ and balanced $p = t = m/2$:*

~~~math
a_{2, *}(q_*) + a_{3, *}(q_*) + \nu y_0 - 1 - \nu \theta \frac{m}{m + 2} > \frac{4 F}{v_0} + \frac{4 K}{(m + 2) w_0},
\tag{$*_{\mathrm{mix}}$}
~~~

   *for **all sufficiently large even $m$**, **no** parameters with $K \ge 2$, $\rho = K w_0 \theta^m / v_0 \in (0, 1)$, $w_0, v_0 > 0$, $\theta \in (0, 1)$, $F \ge 1$ and $\nu \in (1, 2]$ satisfy ($*_{\mathrm{mix}}$) (the same proof applies when $4 F / v_0$ is replaced by `CC-97`'s reduced denominator allowance $\frac{m}{(m+2)v_0}(\frac{8+\log F}{\rho} + 8\lceil\log_2 F\rceil) > \frac{4}{v_0}$).*

*Proof.*
1. The marginal density of $U$ on the $(m + 1)$-simplex is $f_{p, t+2}(s) = \frac{(m+1)!}{(p-1)!(t+1)!} s^{p-1}(1 - s)^{t+1}$ ([Phase 90 §4](../../phase90/Logarithms/README.md#paired-cross-base-eliminant-and-why-crossbase-f3-remains-open)). Differentiating both sides confirms $\int_0^u f_{p, t+2}(s)\, ds = \sum_{j=p}^{m+1} \binom{m+1}{j} u^j (1 - u)^{m+1-j}$ and $\int_0^u s f_{p, t+2}(s)\, ds = \frac{p}{m+2} \int_0^u f_{p+1, t+2}(s)\, ds$. Conditioning $Y \sim \mathrm{Bin}(m + 2, u)$ on one Bernoulli($u$) trial beyond $X \sim \mathrm{Bin}(m + 1, u)$ gives $\mathbb{P}(Y \ge p + 1) = \mathbb{P}(X \ge p) - (1 - u)\mathbb{P}(X = p)$, i.e. $\mathbb{P}(\mathrm{Beta}(p + 1, t + 2) \le u) = \mathbb{P}(\mathrm{Beta}(p, t + 2) \le u) - \binom{m+1}{p} u^p (1 - u)^{t + 2}$. Evaluating at $u = u_{2, *}$ and dividing by $q_*$ proves (1).
2. Because $a_{2, *}(q_*) = \mathbb{E}[U \mid U \le u_{2, *}(q_*)]$ is increasing in $q_*$, it suffices to bound $q_* = 1/2$ for $p = t = m/2 = k \ge 1$. By symmetry $\binom{2k+1}{j} = \binom{2k+1}{2k+1-j}$, the sum over $j \ge k + 1$ equals $2^{2k}$, so adding the $j = k$ term gives $\mathbb{P}(\mathrm{Beta}(k, k + 2) \le 1/2) = \frac{1}{2} + \binom{2k+1}{k} 2^{-(2k+1)} > \frac{1}{2}$ (e.g. $7/8$ at $k = 1$), whence $u_{2, *}(1/2) < 1/2$. If $u_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{2\sqrt{m + 1}}$, then $a_{2, *}(1/2) \le u_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{2\sqrt{3m/2}} < \frac{1}{2} - \frac{1}{20\sqrt{m}}$. Otherwise $u_{2, *}(1/2) \in (\frac{1}{2} - \frac{1}{2\sqrt{m+1}}, \frac{1}{2})$, so $4 u_{2, *}(1 - u_{2, *}) = 1 - (1 - 2 u_{2, *})^2 > 1 - \frac{1}{m + 1}$, whence $(4 u_{2, *}(1 - u_{2, *}))^{m/2} > (1 - \frac{1}{m+1})^{m/2} > e^{-1/2} > 3/5$. By induction on $k \ge 1$, $\binom{2k}{k} 4^{-k} \ge 1/\sqrt{4 k} = 1/\sqrt{2 m}$, so $\binom{2k+1}{k} 2^{-(2k+1)} = \frac{2k+1}{2k+2} \binom{2k}{k} 4^{-k} > \frac{1}{2\sqrt{2 m}}$. Since $1 - u_{2, *} > 1/2$, (1) gives

~~~math
\frac{1}{1/2} \binom{m+1}{m/2} u_{2,*}^{m/2} (1 - u_{2,*})^{m/2 + 2}
= 2 \cdot \frac{\binom{m+1}{m/2}}{2^{m+1}} \cdot 2(1 - u_{2,*})^2 \cdot \bigl(4 u_{2,*}(1 - u_{2,*})\bigr)^{m/2}
> 2 \cdot \frac{1}{2\sqrt{2 m}} \cdot \frac{1}{2} \cdot \frac{3}{5} > \frac{1}{5\sqrt{m}}.
~~~

Substituting into (1) with $\frac{m}{2(m+2)} \ge \frac{1}{4}$ for $m \ge 2$ yields $a_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{20\sqrt{m}}$, and doubling gives $a_{2, *}(q_*) + a_{3, *}(q_*) \le 1 - \frac{1}{10\sqrt{m}}$.
3. For balanced $p = t = m/2$, taking the single term $j = m/2$ gives $\mathbb{P}(\mathrm{Beta}(m/2, m/2 + 2) \le u) \ge \binom{m+1}{m/2} u^{m/2} (1 - u)^{m/2 + 1} \ge \frac{2(1 - u)}{m + 2} (4 u(1 - u))^{m/2} \ge \frac{(4 u(1 - u))^{m/2}}{m + 2}$ for $u \le 1/2$ (since $\binom{m+1}{m/2} \ge 2^{m+1}/(m + 2)$). Setting $4 u(1 - u) = (m + 2)^{2/m} x_0^2 \le 1$ gives $u_{2, *} \le \frac{1}{2}(1 - \sqrt{1 - (m + 2)^{2/m} x_0^2})$, and doubling (using $u_{3, *} = u_{2, *}$ by balance) proves (3).
4. For the cost-free counterexample, $\mathbb{E}[U] = m/(2 m + 4) \to 1/2$ and $\mathrm{Var}(U) = \frac{m(m + 4)}{4(m + 2)^2(m + 3)} \to 0$, so by Cauchy–Schwarz $|\mathbb{E}[U \mid U \le u_{2, *}(1/4)] - \mathbb{E}[U]| \le 2\sqrt{\mathrm{Var}(U)} \to 0$, giving $a_{2, *}(1/4) + a_{3, *}(1/4) \to 1$ and limit $1 + 1 - 1 - 1/2 = 1/2 > 0$.

For ($*_{\mathrm{mix}}$), first reduce to $w_0 \ge K$: if $r = K / w_0 > 1$, scaling $(w_0, v_0) \mapsto (r w_0, r v_0) = (K, r v_0)$ leaves $\rho, K, q_*, \theta, a_{2, *}, a_{3, *}$ unchanged, decreases $4 F / v_0$, decreases $4 K / ((m + 2) w_0)$ by $4(r - 1)/(m + 2)$, and decreases $\nu y_0$ by at most $\nu y_0'(r^{1/(m+1)} - 1) \le 2(r - 1)/(m + 1) \le 4(r - 1)/(m + 2)$ (since $y_0' = (\lambda \rho / (\nu K))^{1/(m+1)} < 1$ and $m \ge 2$), preserving ($*_{\mathrm{mix}}$). With $w_0 \ge K \ge 2$, we have $y_0 < 1$ and $S(q_*) := a_{2, *}(q_*) + a_{3, *}(q_*) < 1$, so the left-hand side of ($*_{\mathrm{mix}}$) is $< \nu \le 2$; hence $4 / v_0 \le 4 F / v_0 < 2$, forcing $v_0 > 2$. Put $Y_0 = y_0^{1 + 1/m} = (\lambda \rho / (\nu w_0))^{1/m}$ and $s_0 = (\lambda \rho / (\nu v_0))^{1/m}$. Then $s_0 < 1$ (since $v_0 > 2$), $Y_0 < (\rho / K)^{1/m} = x_0$ (since $\lambda / \nu < 1 \le w_0 / K$), and $x_0 Y_0 = \theta s_0$ from $\rho = K w_0 \theta^m / v_0$, whence $\theta = x_0 Y_0 / s_0 > x_0 Y_0$ and

~~~math
Y_0 - \theta < Y_0(1 - x_0) < x_0(1 - x_0).
~~~

Using $0 < y_0 - Y_0 \le 1/(e m)$ and $\frac{2 \nu \theta}{m + 2} < \frac{4}{m}$ gives $\mathrm{LHS} < (S(q_*) - 1) + \nu x_0(1 - x_0) + \frac{5}{m}$ (since $2/e + 4 < 5$). Split into two exhaustive cases on $x_0 \in (0, 2^{-1/m}]$:
- If $x_0 \ge 1 - \frac{1}{30\sqrt{m}}$, then Part 2 gives $S(q_*) - 1 \le -\frac{1}{10\sqrt{m}}$ while $\nu x_0(1 - x_0) \le 2(1 - x_0) \le \frac{1}{15\sqrt{m}}$, so $\mathrm{LHS} < -\frac{1}{30\sqrt{m}} + \frac{5}{m} \le 0$ for all $m \ge 22500$.
- If $x_0 < 1 - \frac{1}{30\sqrt{m}}$, then $1 - x_0^2 = (1 - x_0)(1 + x_0) > \frac{1}{30\sqrt{m}}$. Writing $c_m = (m + 2)^{2/m}$, we have $c_m - 1 = O((\log m)/m) = o(m^{-1/2})$, so for all sufficiently large even $m$, $c_m - 1 \le \frac{1}{60\sqrt{m}} < \frac{1}{2}(1 - x_0^2)$, giving $1 - c_m x_0^2 > \frac{1}{2}(1 - x_0^2) > 0$. In particular $K / \rho = x_0^{-m} > m + 2$, so Part 3 gives $S(q_*) - 1 \le -\sqrt{1 - c_m x_0^2} < -\frac{1}{\sqrt{2}}\sqrt{1 - x_0^2}$. Meanwhile, the exact identity

~~~math
9 x^3 - 9 x^2 + x + 1 = 9 x\left(x - \frac{2}{3}\right)^2 + 3\left(x - \frac{1}{2}\right)^2 + \frac{1}{4} > 0 \qquad (x \ge 0)
~~~

implies $9 x_0^2 (1 - x_0) < 1 + x_0$, i.e. $x_0(1 - x_0) < \frac{1}{3}\sqrt{1 - x_0^2}$, so $\nu x_0(1 - x_0) < \frac{2}{3}\sqrt{1 - x_0^2}$. Since $\frac{1}{\sqrt{2}} - \frac{2}{3} > \frac{1}{25}$ (as $2 \cdot 53^2 = 5618 < 5625 = 75^2$), we obtain $\mathrm{LHS} < -\frac{1}{25}\sqrt{1 - x_0^2} + \frac{5}{m} < -\frac{1}{25\sqrt{30}\, m^{1/4}} + \frac{5}{m} < 0$ for all sufficiently large even $m$.

In both cases $\mathrm{LHS} < 0 < \mathrm{RHS}$, contradicting ($*_{\mathrm{mix}}$). $\square$

---

## 4. Mandatory Adversarial Controls and Honest Stop Decision

Every proposed discriminator in G1 and G2 was tested against the full five-family adversarial control suite:

| Control family | Implication tested | Verdict on G1 (`History` §D2) and G2 (`CrossBase` §F3) |
| --- | --- | --- |
| **`GF-632`/`GF-633`/`GF-634`** ([Sparse](../../phase89/Sparse/README.md), [Backgrounds](../../phase89/Sparse/Backgrounds.md)) | Tests whether uniform all-quality scalar exclusion budgets (even with arbitrary $2^{16}$-bit prefixes or universal stationary laws) imply positive lower transition density or $\limsup D_N < 1$ | **Blocks scalar budgets:** $a = 4$-rescaled `GF-632` passes `CC-97`'s mixed-quality tuple test; `GF-634` realizes every stationary law with $\liminf V_{\mathrm{chg}}(N)/N = 0$ and $D_N$ limit set $[0, 1]$ ($\limsup D_N = 1$) |
| **`GF-648`** ([Phase 90 §4](../../phase90/Logarithms/README.md#subword-complexity-and-the-fibonacci-sturmian-all-quality-exclusion)) | Tests whether an exception-free **linear** onset ($v \ge 20 d(1 + \log_2 D)$) forces complexity $p(k) \ge k + 2$ or normality; note it *does* force bounded runs ($v \ge 400 \implies \|2^v x\| > 2^{-21}$, excluding constant $21$-bit runs) and positive transition density, so it actually *prevents* normality and does **not** test positive transition density | Kept strictly separate from `BA-351` and `GF-632`/`634`; verified in [`verify.py`](verify.py) ($400 \le v \le 500$, Beatty complement and $p(k) = k + 1$ on $\xi_{\mathrm{Fib}}$) |
| **`BA-351`** ([Phase 90 §5](../../phase90/Logarithms/README.md#5-superlinear-onset-slow-gap-obstruction-stop-decision-and-open-missing-lemma)) | Tests whether an exception-free **superlinear** onset ($V_0(d, 1) = 8 d(\log_2 \log_2 d + 2)$) without linear onset forces positive lower transition density | **Blocks superlinear onset routes:** $x_{\mathrm{slow}}$ satisfies the superlinear onset while achieving $V_{\mathrm{chg}}(N)/N \to 0$ and $\eta = 1$ (alternating gaps $1$ and $\omega(s_j)$ verified in [`verify.py`](verify.py)) |
| **`GF-642`** ([CrossBase](../../phase89/CrossBase/README.md)) | Tests whether single-scale or widely-spaced binary/ternary overlap is obstructed by grid separation (one computable irrational in each open interval at infinitely many stages) | **Complemented by Theorem 3.1:** Theorem 3.1 gives an elementary positive-measure construction for finite $k$-scale comparable configurations in $[m_1, 2 m_1]$ with strictly increasing positive Bézout residues (allowing $x$ to vary with the configuration) |
| **Rational displacements** $x_\lambda = \ln 2 + \lambda$ ([Phase 86 §3](../../phase86/Logarithm/README.md#3-a-common-displacement-and-the-cost-of-history)) | Tests whether an argument genuinely uses literal initialization $H_q(0) = 0$ and true multiplicative centers $e^{j x} = 2^j$ rather than carries $C_{v, w}$ or Taylor increments alone | **Blocks carry-only/zero-tail rank-only routes:** dyadic shift $\lambda = 7/2^{64}$ preserves all carries $C_{v, w}$ for $w > v \ge 64$ while failing $H_q^{(\lambda)}(0) = 0$ and $e^{x + \lambda} = 2$; Theorem 2.1 proves fixed-set zero-tail algebraic rank of $A$ is invariant under $x \ne 0$ and $\varepsilon \ne 0$ |

### Honest Stop Decision and Open Boundaries

**Bounded stop decision.** We retain the verified finite checks and restricted paper results (Theorems 2.1, 2.2, 3.1, 3.2 and Proposition 2.3) and **record a stop for this investigation** without asserting universal retirement or impossibility of either `History` §D2 or `CrossBase` §F3, and without silently reusing any withdrawn Phase 90 closure claim. No ordinary-time estimate for $\ln 2$ follows, and `BC-09` ($\ln 2$) remains **Open**.

**Explicitly open problems left by this stop:**
1. **`History` §D2 (Common-basis replacement cost, full-tail transfer & integer matching):** Quantifying the asymptotic score cost of replacing the missing heavy-quality $j = 0$ labels and zero-$B$-row light-quality labels of $S_{\mathrm{low}}(H)$ in Phase 88 §3 + History §D2 to obtain a simultaneous full-rank basis of $(A, B)$ at separated weights, transferring from the zero-tail matrix to the full truncated-log minor with tails $\tau_i$, controlling signed multi-$S$ cancellation $\sum_{E(S) = E} \det(\widetilde{A}_{\mathcal{R}, S}) \det(B_{S, \mathcal{C}'})$, and bounding the integer-side matching cost under $|b| - |\beta| \le s - l \le \sum_i (T_i - 1)(b_i - \beta_i)$ all remain **Open**.
2. **`CrossBase` §F3 (Surviving mixed-minor valuations):** While Theorem 3.2 rules out the balanced **relaxed** separate-valuation test ($*_{\mathrm{mix}}$) for all sufficiently large even $m$, bounding the actual **surviving** separate $2$-adic and $3$-adic valuations of a nonzero mixed minor (after row offsets and incidence) remains **Open**.
3. **Ordinary-time carry non-concentration for $\ln 2$ (`BC-09`):** Proving $\limsup_{N \to \infty} N^{-1} \#\{0 \le v < N : (k_v, \dots, k_{v+w-1}) = 0^w\} < 1$ for some fixed $w \ge 1$ — equivalently positive lower binary transition density or ordinary-time non-concentration of initialized Taylor residues $N_v / L_v = 2^v H_2(v)$ (`CC-98`) — remains **Open**.

---

## 5. Exact Verifier and Replay Record

- [Exact rational verifier](verify.py) · [Expected LF stdout](expected.txt) · [`.gitattributes`](.gitattributes).
- [`verify.py`](verify.py) uses only Python standard-library `int` and `fractions.Fraction` (verified via AST audit: zero floating-point literals or `float` references, zero `assert` statements, native LF stdout/stderr via `reconfigure(newline="\n")`).
- Replay commands (identical byte-for-byte LF output in standard and `-O` modes):

~~~sh
python -I -B notes/phase91/Logs/verify.py
python -I -B -O notes/phase91/Logs/verify.py
for neg in incomplete-wait g1-collinear-rank g1-wrong-gnorm g2-reversed-weight g2-beta-no-loss g2-unbalanced-beta control-linear-onset; do
  python -I -B notes/phase91/Logs/verify.py --negative "$neg"
  python -I -B -O notes/phase91/Logs/verify.py --negative "$neg"
done
~~~

| Artifact / Replay Stream | Size (bytes) | SHA-256 Digest |
| --- | --- | --- |
| `notes/phase91/Logs/verify.py` | 51,357 | `07693c9eafadc4d76ea37b4614377cf50d4e22bce4c7a301e9b40614cc9a01f9` |
| `notes/phase91/Logs/expected.txt` (and positive stdout in both `-I -B` and `-I -B -O`) | 534 | `8d78c4444013f7e7a876ed6eaf7dd518f3e68303461bbb10304dab5a6860794c` |
| Empty negative stdout (all 7 modes in both `-I -B` and `-I -B -O`) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

| `--negative` mode | Exit code | Exact stderr diagnostic (both `-I -B` and `-I -B -O`) |
| --- | --- | --- |
| `incomplete-wait` | `1` | `REJECT omitted incomplete wait` |
| `g1-collinear-rank` | `1` | `REJECT collinear degree collision has rank 2 not 3` |
| `g1-wrong-gnorm` | `1` | `REJECT old g^m normalization fails at m=10` |
| `g2-reversed-weight` | `1` | `REJECT reversed Bezout weight fails on j=1 anchor` |
| `g2-beta-no-loss` | `1` | `REJECT Beta slice loses more than 1/(10*sqrt(m))` |
| `g2-unbalanced-beta` | `1` | `REJECT unbalanced Beta(3,3) exceeds balanced bound` |
| `control-linear-onset` | `1` | `REJECT linear onset excludes 21-bit constant runs` |
