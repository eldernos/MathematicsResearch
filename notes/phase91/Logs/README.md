# Phase 91 Package G · Bounded Investigation of Two Unresolved Initialized Logarithm Mechanisms for ln 2

**Verdict: Sharp Obstruction (Stop Rule Triggered for Both Routes).** Both remaining initialized logarithm routes left open after Phase 90 (`History` §D2 and `CrossBase` §F3) fail to beat `GF-625`'s $m = \Omega(d^2 \log d)$ dimension cost or establish ordinary-time carry non-concentration for $x = \ln 2$ (`BC-09`). Specifically:

1. **G1 (`History` §D2 — Mixed-Quality Minors):** Applying the exact unimodular row transformation $u = \log(1 + t)$ and diagonal rescaling to the zero-tail interpolation matrix reduces $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$ to $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$ for a universal integer collinear-jet matrix $\mathbf{U}$ completely independent of $x \ne 0$, the signs of $e_i$, and the mixed qualities $(\nu_1, \dots, \nu_m)$ (Theorem 2.1). Although four distinct layers (distinct labels, combinatorial matching with the newly isolated constraints $l \ge r$ and $j = 0 \implies (b, l) = (\beta, r)$, algebraic rank of $A$ and simultaneous rank of $A, B$, and signed determinant noncancellation) are strictly separated on finite matrices and three explicit finite kernel obstructions exist in $\mathcal{J}_H$, **all three obstructions retreat strictly outside the `GF-625` score simplex $S_{\mathrm{low}}(H)$ at separated interpolation parameters** ($w_m > R w_{m-1} > \dots > R w_1 > R^2 \max(w_0, v_0)$, $\theta > 1/16$, $v_0 \gg \min(m, d^2)$), while the column-side single-$b$ rank cap grows as $\Theta(H^2/(w_0 w_1)) \gg \Theta(H)$ (Theorem 2.2). Explicit full-rank counterfamilies close $y_0 \le \theta$ unconditionally (confluent Hermite–Vandermonde), establish $\det = 1$ for shifted order ideals at $K = 2$, and certify zero algebraic-rank gap (`skipA = 0`, `rankB = M`) on $S_{\mathrm{low}}(H)$ under mixed qualities $\nu_1 \ne \nu_2$ (Proposition 2.3). Retaining row-label incidence and single-$S$ algebraic rank before absolute values therefore still collapses to `GF-625`'s $m = \Omega(d^2 \log d)$ floor.
2. **G2 (`CrossBase` §F3 — Varying-Residue Binary/Ternary Overlap):** Across comparable initialized scales $m_1 < m_2$ for the same $x$, the signed Bézout eliminant $\Delta_{2, 3}(m) = r_m P_{2, m} - q_m P_{3, n(m)} = q_m e_{3, n(m)} - r_m e_{2, m}$ obeys the exact coupling law $\Delta_{2, 3}(m_2) = 2^{m_2 - m_1} 3^{n_2 - n_1} \Delta_{2, 3}(m_1) + r_2 C_2(m_1, m_2) - q_2 C_3(n_1, n_2)$, forcing a residue-dependent run ceiling inside any single zero-carry window ($C_2 = C_3 = 0$). Past that single-run endpoint, however, **no multi-window compatibility loss occurs across comparable scales**: an unconditional elementary $p$-fold boxcar-convolution proof (using exact $2$-adic/$3$-adic Fourier elimination, without the $p$-adic Subspace Theorem) establishes positive Lebesgue measure for simultaneous synchronized binary/ternary zero blocks across any $k$ comparable scales inside $[m_1, 2 m_1]$ whenever $(1 + \alpha)^k < 2$ — packing $k = \Theta(d)$ comparable windows at shrinking quality $\alpha = 1/d$ (Theorem 3.1, strictly strengthening `GF-642`'s isolated ineffectively-spaced blocks and corroborated by an explicit 4-stage comparable chain inside the 12-bit prefix cell of $\ln 2$). On the mixed-radix minor side, the exact Beta-slice truncated-mean identity proves that separating the minimal $2$-adic and $3$-adic valuations on a balanced mixed minor ($p = t = m/2$) incurs a uniform loss $1 - (a_{2, *}(q_*) + a_{3, *}(q_*)) \ge 1/(10\sqrt{m})$ for **every** $0 < q_* \le 1/2$ (hence every genuine multi-center minor $K \ge 2, \rho < 1$), regressing `GF-625`'s dimension cost from $m = \Omega(d^2 \log d)$ to $m = \Omega(d^4)$ (Theorem 3.2).

**Evidence and provenance.** Base commit `9ef42be62143a77929881658b37caf911b374bc2` (`research/phase-91-arithmetic-transformations`). Theorems 2.1, 2.2, 3.1 and 3.2 and Proposition 2.3 are **Paper proofs**; [`verify.py`](verify.py) and [`expected.txt`](expected.txt) supply **Finite certificates** (pure standard-library `int`/`Fraction`, zero floats, zero `assert`). Finite checks certify finite arithmetic facts only. Cross-model review is not independent human peer review. No benchmark status changes: `BC-09` ($\ln 2$) remains **Open** for binary normality, simple normality and positive lower binary transition density (`BC-01` is $\sqrt{2}$, `BC-08` is $\pi$, `BC-48` is the ordinary decimal concatenation of primes). Natural reciprocal primes (`BA-352`), Pell, Stoneham, $4/11$, $\pi/e$ and unmodified `LS-44` remain untouched.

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
- **`GF-632`/`GF-633`/`GF-634` (numerical exception budgets):** Satisfy the all-quality scalar budget $\|D 2^v x\| \le 2^{-v/d} \implies \log v \le C d^2 \log^2(2d)$ above $v \ge 1024 d(1 + \log_2 D)$ while achieving $V_{\mathrm{chg}}(N) \asymp G(N) = (\log N)^{3/2}/\log\log N$ (`GF-632`), matching arbitrarily long prefixes of a normal number (`GF-633`), or realizing every stationary word law including $p(k) = 2^k$ alongside $\liminf V_{\mathrm{chg}}(N)/N = 0$ and $D_N \to 1$ (`GF-634`).

---

## 2. G1 · Mixed-Quality Minors, Algebraic Rank and Collapse to `GF-625` (`History` §D2)

Consider the zero-tail moving-centre interpolation matrix $M^{\mathrm{exact}}_{\mathcal{R}, \mathcal{C}'}(\varepsilon) = A_{\mathcal{R}, \mathcal{L}}(\varepsilon) B_{\mathcal{L}, \mathcal{C}'}$ of [Phase 88 §2](../../phase88/Interpolation/README.md#2-the-two-estimates-on-the-same-minor) and [Phase 90 §3](../../phase90/Logarithms/README.md#3-attempt-1--signed-integer-parts-true-centers-and-open-history-d2-boundaries-c31), with rows $\mathcal{R}(H) = \{(j, s, \beta) \in \{0, \dots, K - 1\} \times \mathbb{N}_0 \times \mathbb{N}_0^m : v_0 s + (w \cdot \beta)/\theta < H\}$ of size $M = |\mathcal{R}(H)|$, columns $\mathcal{C}(H) = \{(h, \alpha) \in \mathbb{N}_0 \times \mathbb{N}_0^m : w_0 h + w \cdot \alpha \le H\}$ of size $N_{\mathrm{col}} \sim \rho^{-1} M$ ($\rho = K w_0 \theta^m / v_0 < 1$), errors $\varepsilon_i = P_i / q_i - x = -e_i / q_i$, and labels $(b, l) \in \mathcal{L} = \mathbb{N}_0^m \times \mathbb{N}_0$:

~~~math
A_{(j, s, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b \ge \beta} \binom{b}{\beta} j^{|b| - |\beta|} \varepsilon^{b - \beta} [t^s]\bigl((j x + \log(1 + t))^l\bigr),
~~~
~~~math
B_{(b, l), (h, \alpha)} = \mathbf{1}_{b \le \alpha,\, l \ge |\alpha| - |b|} \binom{\alpha}{b} \frac{h^{l - |\alpha| + |b|}}{(l - |\alpha| + |b|)!}.
~~~

### Theorem 2.1 (Unimodular $u$-Basis Reduction, Universal Diagonal Rescaling and Collinear Jet Ideal)

*For every fixed $(m, K, v_0, w_1, \dots, w_m, \theta, H)$:*

1. **Unimodular row transformation:** *For each fixed $(j, \beta)$ with $w \cdot \beta < \theta H$, the row indices $s$ form the initial segment $0 \le s < s_{\max}(\beta) = \lceil (H - w \cdot \beta/\theta)/v_0 \rceil$. Since $\log(1 + t) = t - t^2/2 + \dots$ has unit-diagonal lower-triangular change-of-basis matrix $C_{s, r} = [t^s]((\log(1 + t))^r)$ ($0 \le s, r < s_{\max}(\beta)$, $\det C = 1$), left-multiplying $A_{\mathcal{R}, \mathcal{L}}(\varepsilon)$ by the block-diagonal unimodular matrix $T^{-1} = \bigoplus_{j, \beta} C^{-1}$ yields the exact $u$-basis matrix*

~~~math
\widetilde{A}_{(j, r, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b \ge \beta}\, \mathbf{1}_{l \ge r}\, \binom{b}{\beta} \binom{l}{r} \varepsilon^{b - \beta} x^{l - r} j^{|b| - |\beta| + l - r}.
~~~

2. **Exact extra incidence constraints:** *In $\widetilde{A}$, every nonzero entry obeys both $b \ge \beta$ and $l \ge r$, and every $j = 0$ row satisfies $\widetilde{A}_{(0, r, \beta), (b, l)}(\varepsilon) = \mathbf{1}_{b = \beta}\, \mathbf{1}_{l = r}$, forcing the entire $j = 0$ jet simplex $\mathcal{R}_0(H) = \{(\beta, r) : v_0 r + (w \cdot \beta)/\theta < H\}$ into every label set $S$ with $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$.*

3. **Universal diagonal rescaling and ideal equivalence:** *For **every** $x \ne 0$ and **every** $\varepsilon \in (\mathbb{R} \setminus \{0\})^m$ (in particular for $x = \ln 2$ at every sign vector and every mixed-quality tuple $(\nu_1, \dots, \nu_m)$), setting $D_{\mathcal{R}} = \mathrm{diag}(\varepsilon^{-\beta} x^{-r})$ and $D_S = \mathrm{diag}(\varepsilon^b x^l)$ yields*

~~~math
\widetilde{A}_{\mathcal{R}, S}(\varepsilon) = D_{\mathcal{R}}\, \mathbf{U}_{\mathcal{R}, S}\, D_S, \qquad
\mathbf{U}_{(j, r, \beta), (b, l)} = \mathbf{1}_{b \ge \beta}\, \mathbf{1}_{l \ge r}\, \binom{b}{\beta} \binom{l}{r} j^{|b| - |\beta| + l - r} \in \mathbb{Z}_{\ge 0}.
~~~

*Consequently, for every $M$-element set $S \subset \mathbb{N}_0^m \times \mathbb{N}_0$, the three conditions $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$, $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$, and the linear independence of $\{U^b V^l : (b, l) \in S\}$ as a basis of $\mathbb{Q}[U_1, \dots, U_m, V] / \mathcal{J}_H$ are equivalent, where $\mathcal{J}_H = \bigcap_{j=0}^{K-1} \mathfrak{b}_j(H)$ is the collinear-point jet ideal at $q_j = (j, \dots, j) \in \mathbb{Z}^{m+1}$ with $\mathfrak{b}_j(H) = \langle (U_1 - j)^{\beta_1} \cdots (U_m - j)^{\beta_m} (V - j)^r : (w \cdot \beta)/\theta + v_0 r \ge H \rangle$.*

*Proof.* Expanding $(j x + u)^l = \sum_{r=0}^l \binom{l}{r} (j x)^{l - r} u^r$ gives $[t^s]((j x + \log(1 + t))^l) = \sum_{r=0}^s C_{s, r} \binom{l}{r} (j x)^{l - r} \mathbf{1}_{l \ge r}$, so $C^{-1}$ extracts $\binom{l}{r} (j x)^{l - r} \mathbf{1}_{l \ge r}$ exactly. Factoring $\varepsilon^{b - \beta} x^{l - r} = (\varepsilon^{-\beta} x^{-r})(\varepsilon^b x^l)$ gives $\widetilde{A}_{\mathcal{R}, S}(\varepsilon) = D_{\mathcal{R}} \mathbf{U}_{\mathcal{R}, S} D_S$, with $D_{\mathcal{R}}, D_S$ invertible whenever $x \ne 0$ and all $\varepsilon_i \ne 0$. Finally, $\mathbf{U}_{(j, r, \beta), (b, l)} = (\beta! r!)^{-1} \partial_U^\beta \partial_V^r (U^b V^l)\big|_{U_i = V = j}$, so a polynomial $F = \sum_{(b, l) \in S} c_{b, l} U^b V^l$ lies in $\ker \mathbf{U}_{\mathcal{R}, S}$ if and only if $F \in \mathfrak{b}_j(H)$ for every $0 \le j < K$, i.e. $F \in \mathcal{J}_H$. Since the $K$ points $q_j$ are distinct, Chinese Remainder gives $\dim(\mathbb{Q}[U, V] / \mathcal{J}_H) = M = |\mathcal{R}(H)|$. $\square$

**Immediate scope consequence of Theorem 2.1.** The algebraic rank condition $\det A_{\mathcal{R}, S}(\varepsilon) \ne 0$ is **100% blind** to the constant $x = \ln 2$, to the signs of the initialized errors $e_i$, and to the mixed approximation qualities $(\nu_1, \dots, \nu_m)$ (which enter only through the linear objective score $\sum_i \nu_i w_i b_i + \lambda l$, never through the rank constraint $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$).

### Exact Four-Layer Separation and Column Generating Function

On the column side, summing over $(b, l)$ yields the exact generating function

~~~math
\sum_{(b, l) \in \mathbb{N}_0^m \times \mathbb{N}_0} B_{(b, l), (h, \alpha)} U^b z^l = e^{h z} \prod_{i=1}^m (U_i + z)^{\alpha_i}.
~~~

This imposes two exact column-rank obstructions on any $S$ with $\mathrm{rank}(B_{S, \mathcal{C}(H)}) = M$:
1. **Upward-closed capacity cap:** For any upward-closed subset $\mathcal{U} \subseteq \mathbb{N}_0^m$, $|S_{\mathcal{U}}| = \#\{(b, l) \in S : b \in \mathcal{U}\} \le \#\{(h, \alpha) \in \mathcal{C}(H) : \alpha \in \mathcal{U}\}$.
2. **Single-$b$ rank cap:** For any fixed $b$, row $(b, l)$ of $B$ depends on $(h, \alpha)$ through $\mathbf{1}_{\alpha \ge b} \binom{\alpha}{b} \mathbf{1}_{l \ge d} h^{l - d}/(l - d)!$ where $d = |\alpha| - |b|$. Since $\{z^d e^{h z}\}$ are linearly independent for distinct $(h, d)$, the maximum number of $l$'s for a fixed $b$ is bounded by $\#\{(h, d) \in \mathbb{N}_0^2 : w_0 h + w_1 d \le H - w \cdot b\} \sim (H - w \cdot b)^2 / (2 w_0 w_1)$.

All four layers before absolute values are **strictly separated** on finite matrices (certified in [`verify.py`](verify.py)):

| Layer transition | Exact finite separating witness | Verified property |
| --- | --- | --- |
| **1 → 2:** Distinct labels vs combinatorial matching | $H = 6, K = 2, v_0 = 2, w = (1, 1), \theta = 3/4$ ($y_0 < \theta$), plus new exact constraints $l \ge r$ and $j = 0 \implies (b, l) = (\beta, r)$ | Exact matching cost strictly exceeds distinct-label score (`GF-625`) |
| **2 → 3a:** Combinatorial matching vs algebraic rank of $A$ | (i) Collinear degree collision: $m = 1, K = 3, \beta = 0, r = 0$, $S = \{(0, 0), (1, 0), (0, 1)\}$; (ii) Off-diagonal kernel $(U - V)^3 \in \mathcal{J}_6$ at $m = 1, K = 4, v_0 = 2, w_1 = 1, \theta = 2/5, H = 6$ ($M = 24$) | (i) Perfect incidence matching exists, yet $U - V \in \mathcal{J}$ forces $\mathrm{rank}(\mathbf{U}_{\mathcal{R}, S}) = 2 < 3$; (ii) `lowM == match3 < rankA` with `skipped = [(3, 0)]` |
| **3a → 3b:** Algebraic rank of $A$ vs simultaneous rank of $A, B$ | $M = 8$ simplex ($K = 2, v_0 = 2, w_0 = 1, w = (2, 3), \theta = 1/2, H = 6$) with 3 labels at $b = (3, 0)$ (where $\mathcal{C}(6)$ has only 1 column with $\alpha \ge (3, 0)$) | $\det \mathbf{U}_{\mathcal{R}, S} \ne 0$, yet $\mathrm{rank}(B_{S, \mathcal{C}}) = 6 < 8$ |
| **3b → 4:** Simultaneous rank of $A, B$ vs signed noncancellation | $2 \times 2$ minor $\mathcal{R} = \{(1, 0, (0, 0)), (1, 1, (0, 0))\}$, $\mathcal{C}' = \{(1, (1, 0)), (1, (0, 1))\}$ at multi-exponent $E = (1, 1)$ | Every pair $S_{l_1, l_2} = \{((0, 1), l_1), ((1, 0), l_2)\}$ ($l_1 \ne l_2$) has $\det \widetilde{A} = \varepsilon_1 \varepsilon_2 (l_2 - l_1) x^{l_1 + l_2 - 1} \ne 0$ and $\det B = -1/(l_1! l_2!) \ne 0$, yet all $30$ pairs with $0 \le l_1 \ne l_2 \le 5$ cancel identically in $C_{\mathcal{R}, \mathcal{C}'}(1, 1) = 0$ (matching $\det \widetilde{M} = e^{2 x}(\varepsilon_1 - \varepsilon_2)$) |

### Theorem 2.2 (Three Explicit Kernel Obstructions and Their Asymptotic Retreat in `GF-625`)

*Let $S_{\mathrm{low}}(H) = \{(b, l) \in \mathbb{N}_0^m \times \mathbb{N}_0 : \sum_{i=1}^m \nu_i w_i b_i + \lambda l \le \tau_H\}$ be the unconstrained lowest-$M$ score simplex of `GF-625` (with $\tau_H \sim g y_0 H$, $g = (\prod_i \nu_i)^{1/m}$, $y_0 = (\lambda K \theta^m / (v_0 g^m))^{1/(m+1)}$).*

1. **Off-diagonal kernel $(U_i - V)^c \in \mathcal{J}_H$:** *Writing $U_i - V = (U_i - j) - (V - j)$ shows $(U_i - V)^c \in \mathcal{J}_H$ whenever $c \ge \lceil H / v_0 \rceil$ (since $w_i/\theta > v_0$). When $w_1 < y_0 v_0$ (e.g. $m = 1, K = 12, v_0 = 3, w_1 = 1, \theta = 1/4$), this cuts out a positive asymptotic fraction of $S_{\mathrm{low}}(H)$ and produces a strictly positive asymptotic rank gap over $b_*$. At the Phase 88 / `GF-625` interpolation weights $w_1 > R \max(w_0, v_0) \gg v_0 > y_0 v_0$, every monomial in $S_{\mathrm{low}}(H)$ has $|b| \le y_0 H / w_1 \ll H / v_0$, pushing $(U_i - V)^c$ strictly outside $S_{\mathrm{low}}(H)$.*
2. **Pairwise difference kernel $(U_i - U_{i'})^c \in \mathcal{J}_H$ ($i < i'$):** *$(U_i - U_{i'})^c \in \mathcal{J}_H$ whenever $c \ge \lceil \theta H / w_i \rceil$ (killing symmetric box dilations when $w_i = w_{i'}$). At separated weights $w_{i'} > R w_i$, the top monomial $U_{i'}^c$ has weight $w_{i'} c \ge R \theta H \gg y_0 H$, pushing $(U_i - U_{i'})^c$ strictly outside $S_{\mathrm{low}}(H)$.*
3. **Product-ideal kernel $\prod_{j=0}^{K-1} (U - j)^{c^{(j)}} (V - j)^{r^{(j)}} \in \mathcal{J}_H$:** *Products of generators across all $K$ points annihilate monomials outside the simplex $(w \cdot b)/(K \theta H) + (v_0 l)/(K H) < 1$. When $y_0 > K \theta$ (e.g. $m = 1, K = 2, v_0 = 1/2, w_1 = 5, \theta = 1/5$), $U(U - 1) \in \mathcal{J}_H$ caps $b \le 1$ and creates a positive asymptotic rank gap over $b_*$. Throughout the `GF-625` regime ($\theta > 1/16$, $v_0 \gg \min(m, d^2) \to \infty$, $g \ge 1$, $\lambda = (\log 2)/2 < 0.35$), we have $\lambda / (g^m v_0) < \theta \le K^{1/m} \theta \le K \theta$, which simultaneously gives $y_0 < K^{1/m} \theta \le K \theta$ and $(\theta / y_0)^m K > 1$: thus $\mathcal{R}_0(H) \subset S_{\mathrm{low}}(H)$ (all forced $j = 0$ labels already lie inside $S_{\mathrm{low}}(H)$) AND the entire `GF-625` score simplex $S_{\mathrm{low}}(H)$ sits strictly inside $\{ (w \cdot b)/(K \theta H) + (v_0 l)/(K H) < 1 \}$.*
4. **Nonbinding column cap:** *For fixed $(m, w_0, w_1, \dots, w_m)$ as $H \to \infty$, the single-$b$ rank cap of $B$ scales as $\Theta(H^2 / (w_0 w_1)) \gg \Theta(H) = L_{S_{\mathrm{low}}}(b)$.*

*Proof.* Claims (1)–(3) follow directly from expanding $(U_i - V)^c = ((U_i - j) - (V - j))^c$, $(U_i - U_{i'})^c = ((U_i - j) - (U_{i'} - j))^c$, and $\prod_{j=0}^{K-1} (U - j)^{c^{(j)}} (V - j)^{r^{(j)}}$ in local coordinates at each $q_j = (j, \dots, j)$ and comparing intercepts with $S_{\mathrm{low}}(H)$: the $b_i$-intercept of $S_{\mathrm{low}}(H)$ is $(g/\nu_i) y_0 H / w_i$ (for homogeneous $\nu$, $y_0 H / w_i < K \theta H / w_i$), and the $l$-intercept is $(g y_0 / \lambda) H = (\theta / y_0)^m (K H / v_0)$ which satisfies $H / v_0 < (\theta / y_0)^m (K H / v_0) < K H / v_0$ whenever $\theta < y_0 < K^{1/m} \theta$. Claim (4) follows immediately from the $H$-scaling of the $(h, d)$ count $w_0 h + w_1 d \le H - w \cdot b$. $\square$

### Proposition 2.3 (Full-Rank Counterfamilies and Integer-Side Incidence Collapse)

1. **Unconditional full-rank closure of $y_0 \le \theta$:** *For **every** $m, K, w, v_0, \theta, H$, the label set $S_1(H) = \{(\beta, l) : w \cdot \beta < \theta H,\; 0 \le l < K s_{\max}(\beta)\}$ has block upper-triangular $\mathbf{U}_{\mathcal{R}(H), S_1(H)}$ (ordering $\beta$ by decreasing $|\beta|$) with confluent Hermite–Vandermonde diagonal blocks, giving the exact nonzero determinant*

~~~math
\bigl|\det \mathbf{U}_{\mathcal{R}(H), S_1(H)}\bigr| = \prod_{w \cdot \beta < \theta H} \prod_{0 \le j_1 < j_2 < K} (j_2 - j_1)^{s_{\max}(\beta)^2} > 0
~~~

*and normalized score converging to $\bar\nu \theta m/(m + 2) + \lambda K / ((m + 2) v_0)$, which for $y_0 \le \theta$ still produces the strictly negative `GF-625` margin $< (\nu \theta - 2)/(m + 2) < 0$.*
2. **Shifted order-ideal theorem ($K = 2$):** *For $K = 2$ and any downward-closed finite set $\mathcal{D} \subset \mathbb{N}_0^{m+1}$ (in particular $\mathcal{R}_0(H)$) and any shift $\Delta = (\delta, \delta_0) \in \mathbb{N}_0^{m+1}$, the binomial matrix $M_{\mathcal{D}, \Delta}[(\beta, r), (\beta' + \delta, r' + \delta_0)] = \binom{r' + \delta_0}{r} \prod_{i=1}^m \binom{\beta'_i + \delta_i}{\beta_i}$ satisfies $\det M_{\mathcal{D}, \Delta} = 1$.* (*Proof:* multiplication by $U^\delta V^{\delta_0}$ is a unit in $\mathbb{Q}[[U - 1, V - 1]]$, preserving the monomial ideal $\mathfrak{a}_{\mathcal{D}} = \langle (U - 1)^\beta (V - 1)^r : (\beta, r) \notin \mathcal{D} \rangle$, and expanding $U^{\beta'} V^{r'} = (1 + u)^{\beta'} (1 + t)^{r'}$ is unit upper-triangular on $\mathcal{D}$.)
3. **Mixed-quality simultaneous full-rank collapse on $S_{\mathrm{low}}(H)$:** *In the separated-weight regime $\theta < y_0 < K^{1/m} \theta$ with both coordinates active ($m = 2, K = 4, v_0 = 1, w_0 = 1/2, w = (2, 4), \theta = 1/2, H = 9, \rho = 1/2, M = 64, N_{\mathrm{col}} = 79$), [`verify.py`](verify.py) certifies in exact `Fraction` arithmetic that for both `CC-97`-style qualities $(\nu_1, \nu_2) = (1.095, 1.105)$ and strongly asymmetric qualities $(1.05, 1.40)$, the literal unconstrained lowest-$M$ score set $S_{\mathrm{low}}(9)$ achieves simultaneous full rank $\mathrm{rank}(\mathbf{U}_{\mathcal{R}, S_{\mathrm{low}}}) = \mathrm{rank}(B_{S_{\mathrm{low}}, \mathcal{C}}) = 64/64$ with **zero** score gap over `GF-625`.*
4. **Integer-side incidence ($l + |b| - |\beta| \le s$):** *In the integer row expansion ([Phase 88 §2](../../phase88/Interpolation/README.md#2-the-two-estimates-on-the-same-minor)), $G_i(0) = 0$ imposes the extra integer-side incidence constraint $l + |b| - |\beta| \le s$ alongside $j' = j$, $b \ge \beta$, and $w_0 l + w \cdot b \le H$. Because $v_0 / w_0 = K \theta^m / \rho = (\theta / x_0)^m < 1$ whenever $x_0 = (\rho / K)^{1/m} > \theta$, the volume-preserving dilation $(b, l) = (\gamma \beta, \gamma^{-m} s)$ at $\gamma = x_0 / \theta \in (1, 1/\theta)$ satisfies $b \ge \beta$, $l \le s$, and $w_0 l + w \cdot b \le H$ (with the $O(v_0 / w_1) = O(1/R)$ fraction of tiny-$s$ rows where $|b| - |\beta|$ meets $s$ incurring negligible cost as $w_1 > R v_0$), achieving normalized integer score $\frac{m}{m + 2} x_0 \le \min(x_0, \frac{m}{m + 2})$ — still below `GF-625`'s relaxed upper bound.*

**G1 conclusion.** Retaining coordinatewise row-label incidence ($b \ge \beta, l \ge r, j=0 \implies (b, l) = (\beta, r)$ on the analytic side; $l + |b| - |\beta| \le s$ on the integer side) and full algebraic rank of both $A$ and $B$ fails to escape `GF-625`'s $m = \Omega(d^2 \log d)$ dimension cost (and leaves `CC-97`'s mixed-quality tuple test satisfied by $a = 4$-rescaled `GF-632`).

---

## 3. G2 · Multi-Scale Varying-Residue Overlap and Beta-Slice Valuation Regression (`CrossBase` §F3)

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

shrinking the maximum simultaneous quiet duration by $\log_2 |j|$ bits when $|j|$ grows (matching `GF-642`'s quality $\alpha$ when $|j| \asymp q_1^{1 - \alpha}$). However, once a single nonzero carry occurs past that run endpoint, multi-window compatibility imposes **no** obstruction across comparable scales:

### Theorem 3.1 (Unconditional Elementary Multi-Scale Comparable Overlap Family)

*Fix any rational $\alpha \in (0, 1)$ and any integer $k \ge 1$ with $(1 + \alpha)^k < 2$ (in particular, at shrinking quality $\alpha = 1/d$, any $k \le \lfloor (\log 2) d \rfloor - 1$ comparable scales). For all sufficiently large $m_1$, let $m_1 < m_2 < \dots < m_k$ be any $k$ comparable scales inside $[m_1, 2 m_1]$ satisfying*

~~~math
m_{i+1} - (1 + \alpha) m_i \ge 4 \log_2(m_k) + 20 \quad (1 \le i < k), \qquad
2 m_1 - (1 + \alpha) m_k \ge 4 \log_2(m_k) + 20.
~~~

*Let $B_m(\alpha) = \{x \in [0, 1) : \{2^m x\} < 2^{-\lfloor \alpha m \rfloor}\}$ and $T_m(\alpha) = \{x \in [0, 1) : \{3^{n(m)} x\} < 3^{-\lfloor \alpha n(m) \rfloor}\}$. With $p = 4 k m_k$, $L_{2, i} = \lfloor \alpha m_i \rfloor$ and $L_{3, i} = \lfloor \alpha n(m_i) \rfloor$, the multi-scale synchronized overlap set $\Omega(m_1, \dots, m_k; \alpha) = \bigcap_{i=1}^k (B_{m_i}(\alpha) \cap T_{m_i}(\alpha))$ has strictly positive Lebesgue measure:*

~~~math
\mu\bigl(\Omega(m_1, \dots, m_k; \alpha)\bigr) \ge \frac{1}{2} p^{-2k} \prod_{i=1}^k 2^{-L_{2, i}} 3^{-L_{3, i}} > 0.
~~~

*Consequently, uncountably many irrationals $x \in (0, 1)$ simultaneously realize all $k$ synchronized binary/ternary zero blocks at comparable scales inside $[m_1, 2 m_1]$ with varying small Bézout residues $1 \le |\Delta_{2, 3}(m_i)| \le q_{m_i}^{1 - \alpha}$.*

*Proof.* Because $(1 + \alpha)^k < 2$, the ratio $(1 + \alpha)^{k - 1}$ is strictly below $2 / (1 + \alpha)$, so the two gap conditions grow linearly in $m_1$ and hold for all sufficiently large $m_1$. For any $\varepsilon \in (0, 1)$ and integer $p \ge 2$, define the nonnegative $p$-fold boxcar convolution on $\mathbb{R} / \mathbb{Z}$ by

~~~math
g_{\varepsilon, p}(t) = \left(\frac{p}{\varepsilon}\right)^{p - 1} \bigl(\mathbf{1}_{[0, \varepsilon/p)} * \dots * \mathbf{1}_{[0, \varepsilon/p)}\bigr)(t).
~~~

Inductively, $0 \le g_{\varepsilon, p}(t) \le \mathbf{1}_{[0, \varepsilon)}(t)$ everywhere on $\mathbb{R} / \mathbb{Z}$, its zeroth Fourier coefficient is $\hat g_{\varepsilon, p}(0) = \varepsilon / p$, and for $u \in \mathbb{Z} \setminus \{0\}$,

~~~math
|\hat g_{\varepsilon, p}(u)| = \frac{\varepsilon}{p} \left|\frac{\sin(\pi u \varepsilon / p)}{\pi u \varepsilon / p}\right|^p \le \frac{\varepsilon}{p} \min\left(1,\, \left(\frac{p}{\pi |u| \varepsilon}\right)^p\right).
~~~

At cutoff $U(\varepsilon) = \lceil p / \varepsilon \rceil$, summing on $|u| \le U(\varepsilon)$ gives $\le (2 U(\varepsilon) + 1) \varepsilon / p \le 3$, while on $|u| > U(\varepsilon)$ we have $p / (\pi |u| \varepsilon) \le 1/\pi < 1/3$, giving

~~~math
\sum_{|u| > U(\varepsilon)} |\hat g_{\varepsilon, p}(u)| \le \frac{2 \varepsilon}{p} \cdot \frac{U(\varepsilon)}{p - 1} \cdot \pi^{-p} \le 3^{-p}, \qquad
\|\hat g_{\varepsilon, p}\|_{\ell^1(\mathbb{Z})} \le 3 + 3^{-p} < 4.
~~~

Set $\varepsilon_{2, i} = 2^{-L_{2, i}}$, $\varepsilon_{3, i} = 3^{-L_{3, i}}$, $U_{2, i} = \lceil p / \varepsilon_{2, i} \rceil$, $U_{3, i} = \lceil p / \varepsilon_{3, i} \rceil$, and integrate the pointwise minorant:

~~~math
\mu\bigl(\Omega(m_1, \dots, m_k; \alpha)\bigr) \ge I = \int_0^1 \prod_{i=1}^k g_{\varepsilon_{2, i}, p}(q_{m_i} x)\, g_{\varepsilon_{3, i}, p}(r_{m_i} x)\, dx
= \sum_{\sum u_i q_{m_i} + \sum v_i r_{m_i} = 0} \prod_{i=1}^k \hat g_{\varepsilon_{2, i}, p}(u_i)\, \hat g_{\varepsilon_{3, i}, p}(v_i).
~~~

The main term $(u, v) = (0, 0)$ equals $I_{\mathrm{main}} = p^{-2k} \prod_{i=1}^k 2^{-L_{2, i}} 3^{-L_{3, i}} \ge (4 k m_k)^{-2k} 4^{-k m_k}$. For any nonzero tuple $(u, v)$ in the low-frequency box $|u_i| \le U_{2, i}$, $|v_i| \le U_{3, i}$ ($1 \le i \le k$), write $A = \sum_{i=1}^k u_i 2^{m_i}$ and $B = \sum_{i=1}^k v_i 3^{n_i}$. By the first gap condition, $\sum_{i \le j} U_{2, i} 2^{m_i} < 2^{m_{j+1} - 1}$ and $\sum_{i \le j} U_{3, i} 3^{n_i} < 3^{n_{j+1} - 1}$, so $A = 0 \iff u = 0$ and $B = 0 \iff v = 0$; hence $A = -B \ne 0$ whenever $(u, v) \ne (0, 0)$. Since $2^{m_1} \mid A$ and $3^{n_1} \mid B = -A$ with $\gcd(2, 3) = 1$, we obtain

~~~math
\frac{1}{3} 2^{2 m_1} < 2^{m_1} 3^{n_1} \le |A| \le \sum_{i=1}^k U_{2, i} 2^{m_i} \le 16 k m_k 2^{(1 + \alpha) m_k},
~~~

contradicting $2 m_1 - (1 + \alpha) m_k \ge 4 \log_2(m_k) + 20$. Thus **zero** nonzero low-frequency terms exist. Finally, every remaining term has some coordinate exceeding its cutoff, so summing over the $2 k$ coordinates gives

~~~math
|I_{\mathrm{tail}}| \le 2 k \cdot 4^{2k - 1} \cdot 3^{-p} = 2 k \cdot 16^k \cdot 81^{-k m_k} < \frac{1}{2} I_{\mathrm{main}}
~~~

for large $m_1$, yielding $\mu(\Omega) \ge I_{\mathrm{main}} - |I_{\mathrm{tail}}| \ge \frac{1}{2} I_{\mathrm{main}} > 0$. $\square$

**Explicit comparable chain inside the 12-bit prefix cell of $\ln 2$ (`verify.py`).** Complementing Theorem 3.1, [`verify.py`](verify.py) certifies a strictly nested 4-stage synchronized overlap chain at $\alpha = 1/4$ (density threshold $(1 + \alpha)/(1 - \alpha) = 5/3$) inside the exact 12-bit binary prefix cell $[2839/4096, 355/512)$ of $\ln 2$:

| Stage | Binary $(m, L_2)$ | Ternary $(n, L_3)$ | Scale ratio $m_i / m_{i-1}$ | Signed residue $j_i = r_i a_i - q_i c_i$ |
| --- | --- | --- | --- | --- |
| 1 | $(15, 3)$ | $(9, 2)$ | — | $-332$ |
| 2 | $(24, 6)$ | $(15, 3)$ | $1.600 < 5/3$ | $-76685$ |
| 3 | $(37, 9)$ | $(23, 5)$ | $1.542 < 5/3$ | $+15687634$ |
| 4 | $(59, 14)$ | $(37, 9)$ | $1.595 < 5/3$ | $-5546175608002$ |

The midpoint $x_{\mathrm{wit}}$ of the innermost overlap interval matches the first $12$ bits of $\ln 2$ and realizes all four synchronized binary/ternary zero runs with exact signed residues $j_1, j_2, j_3, j_4$.

### Theorem 3.2 (Exact Beta-Slice Valuation Loss and Mixed-Radix `GF-625` Regression)

*In a mixed-radix Phase 88 minor with $p \ge 1$ binary and $t \ge 1$ ternary coordinates ($p + t = m$) and integer-label selection fraction $q_* = \rho / K = x_0^m \in (0, 1)$, let $a_{2, *}(q_*)$ and $a_{3, *}(q_*)$ be the exact limiting minimum normalized averages of $U = (w^{(2)} \cdot b^{(2)})/H$ and $V = (w^{(3)} \cdot b^{(3)})/H$ over $M$-subsets of $\{w_0 l + w^{(2)} \cdot b^{(2)} + w^{(3)} \cdot b^{(3)} \le H\}$. Then:*

1. **Exact truncated-Beta identity:** *For every $p, t \ge 1$ and $q_* \in (0, 1)$, with $u_{2, *} \in (0, 1)$ the unique root of $\mathbb{P}(\mathrm{Beta}(p, t + 2) \le u_{2, *}) = \sum_{j=p}^{m+1} \binom{m+1}{j} u_{2, *}^j (1 - u_{2, *})^{m+1-j} = q_*$,*

~~~math
a_{2, *}(q_*) = \frac{p}{m + 2} \left(1 - \frac{1}{q_*} \binom{m + 1}{p} u_{2, *}^p (1 - u_{2, *})^{t + 2}\right),
~~~

*and symmetrically with $p \leftrightarrow t$ for $a_{3, *}(q_*)$.*
2. **Uniform $\Omega(1/\sqrt{m})$ loss for every multi-center minor ($K \ge 2, \rho < 1$):** *For balanced mixing ($p = t = m/2$, even $m \ge 2$) and **every** $0 < q_* \le 1/2$ (which holds for every genuine multi-center choice $K \ge 2$ and $\rho < 1$, since $q_* = \rho / K < 1/2$),*

~~~math
a_{2, *}(q_*) + a_{3, *}(q_*) \le 1 - \frac{1}{10\sqrt{m}}.
~~~

3. **Exponential-$K$ large-deviation collapse:** *Whenever $K / \rho \ge m + 2$ (in particular throughout Phase 88 where $K = \lfloor C^m \rfloor$),*

~~~math
a_{2, *}(q_*) + a_{3, *}(q_*) \le u_{2, *} + u_{3, *} \le 1 - \sqrt{1 - (m + 2)^{2/m} x_0^2}.
~~~

*At $x_0 = 1 - t_0$ ($t_0 = 1/(100 d)$), the valuation deficit jumps from one-radix $1 - a_* = O(d^{-1})$ to $\sqrt{2 t_0} + o(t_0^{1/2}) = \Omega(d^{-1/2})$. Even at fixed $q_* \le 1/2$ and after dropping both denominator and Cauchy costs in `GF-625`'s test (*), the uniform $1/(10\sqrt{m})$ loss against the $O(d^{-2})$ score headroom forces **$m = \Omega(d^4)$** — a strict quadratic regression compared to one-radix `GF-625` ($m = \Omega(d^2 \log d)$).*

*Proof.*
1. The marginal density of $U$ on the $(m + 1)$-simplex is $f_{p, t+2}(s) = \frac{(m+1)!}{(p-1)!(t+1)!} s^{p-1}(1 - s)^{t+1}$ ([Phase 90 §4](../../phase90/Logarithms/README.md#paired-cross-base-eliminant-and-why-crossbase-f3-remains-open)). Differentiating both sides confirms $\int_0^u f_{p, t+2}(s)\, ds = \sum_{j=p}^{m+1} \binom{m+1}{j} u^j (1 - u)^{m+1-j}$ and $\int_0^u s f_{p, t+2}(s)\, ds = \frac{p}{m+2} \int_0^u f_{p+1, t+2}(s)\, ds$. Conditioning $Y \sim \mathrm{Bin}(m + 2, u)$ on one Bernoulli($u$) trial beyond $X \sim \mathrm{Bin}(m + 1, u)$ gives $\mathbb{P}(Y \ge p + 1) = \mathbb{P}(X \ge p) - (1 - u)\mathbb{P}(X = p)$, i.e. $\mathbb{P}(\mathrm{Beta}(p + 1, t + 2) \le u) = \mathbb{P}(\mathrm{Beta}(p, t + 2) \le u) - \binom{m+1}{p} u^p (1 - u)^{t + 2}$. Evaluating at $u = u_{2, *}$ and dividing by $q_*$ proves (1).
2. Because $a_{2, *}(q_*) = \mathbb{E}[U \mid U \le u_{2, *}(q_*)]$ is increasing in $q_*$, it suffices to bound $q_* = 1/2$ for $p = t = m/2 = k \ge 1$. At $u = 1/2$, $\mathbb{P}(\mathrm{Beta}(k, k + 2) \le 1/2) = \frac{1}{2} + \frac{1}{2}\binom{2k+1}{k} 2^{-(2k+1)} > \frac{1}{2}$, so $u_{2, *}(1/2) < 1/2$. If $u_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{2\sqrt{m + 1}}$, then $a_{2, *}(1/2) \le u_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{2\sqrt{3m/2}} < \frac{1}{2} - \frac{1}{20\sqrt{m}}$. Otherwise $u_{2, *}(1/2) \in (\frac{1}{2} - \frac{1}{2\sqrt{m+1}}, \frac{1}{2})$, so $4 u_{2, *}(1 - u_{2, *}) = 1 - (1 - 2 u_{2, *})^2 > 1 - \frac{1}{m + 1}$, whence $(4 u_{2, *}(1 - u_{2, *}))^{m/2} > (1 - \frac{1}{m+1})^{m/2} > e^{-1/2} > 3/5$ (using $\log(1 + 1/m) < 1/m$). By induction on $k \ge 1$, $\binom{2k}{k} 4^{-k} \ge 1/\sqrt{4 k} = 1/\sqrt{2 m}$, so $\binom{2k+1}{k} 2^{-(2k+1)} = \frac{2k+1}{2k+2} \binom{2k}{k} 4^{-k} > \frac{1}{2\sqrt{2 m}}$. Since $1 - u_{2, *} > 1/2$, (1) gives

~~~math
\frac{1}{1/2} \binom{m+1}{m/2} u_{2,*}^{m/2} (1 - u_{2,*})^{m/2 + 2}
= 2 \cdot \frac{\binom{m+1}{m/2}}{2^{m+1}} \cdot 2(1 - u_{2,*})^2 \cdot \bigl(4 u_{2,*}(1 - u_{2,*})\bigr)^{m/2}
> 2 \cdot \frac{1}{2\sqrt{2 m}} \cdot \frac{1}{2} \cdot \frac{3}{5} > \frac{1}{5\sqrt{m}}.
~~~

Substituting into (1) with $\frac{m}{2(m+2)} \ge \frac{1}{4}$ for $m \ge 2$ yields $a_{2, *}(1/2) \le \frac{1}{2} - \frac{1}{20\sqrt{m}}$, and doubling gives $a_{2, *}(q_*) + a_{3, *}(q_*) \le 1 - \frac{1}{10\sqrt{m}}$.
3. Taking the single term $j = m/2$ in the binomial tail gives $\mathbb{P}(\mathrm{Beta}(m/2, m/2 + 2) \le u) \ge \binom{m+1}{m/2} u^{m/2} (1 - u)^{m/2 + 1} \ge \frac{2(1 - u)}{m + 2} (4 u(1 - u))^{m/2} \ge \frac{(4 u(1 - u))^{m/2}}{m + 2}$ for $u \le 1/2$ (using $\binom{m+1}{m/2} \ge 2^{m+1}/(m + 2)$). Setting $4 u(1 - u) = (m + 2)^{2/m} x_0^2 \le 1$ gives $u_{2, *} \le \frac{1}{2}(1 - \sqrt{1 - (m + 2)^{2/m} x_0^2})$, and doubling proves (3). $\square$

---

## 4. Mandatory Adversarial Controls and Honest Stop Decision

Every proposed discriminator in G1 and G2 was tested against the full five-family adversarial control suite:

| Control family | Implication tested | Verdict on G1 (`History` §D2) and G2 (`CrossBase` §F3) |
| --- | --- | --- |
| **`GF-632`/`GF-633`/`GF-634`** ([Sparse](../../phase89/Sparse/README.md), [Backgrounds](../../phase89/Sparse/Backgrounds.md)) | Tests whether uniform all-quality scalar exclusion budgets (even with arbitrary $2^{16}$-bit prefixes or universal stationary laws) imply positive lower transition density or $D_N < 1$ | **Blocks both:** $a = 4$-rescaled `GF-632` passes `CC-97`'s mixed-quality tuple test; G1's rank-and-incidence collapse leaves the scalar budget order $O(d^2 \log^2 d)$ unchanged |
| **`GF-648`** ([Phase 90 §4](../../phase90/Logarithms/README.md#subword-complexity-and-the-fibonacci-sturmian-all-quality-exclusion)) | Tests whether an exception-free **linear** onset ($v \ge 20 d(1 + \log_2 D)$) forces complexity $p(k) \ge k + 2$ or normality; note it *does* force bounded runs ($v \ge 400 \implies \|2^v x\| > 2^{-21}$, excluding constant $21$-bit runs) and positive transition density, so it actually *prevents* normality and does **not** test positive transition density | Kept strictly separate from `BA-351` and `GF-632`/`634`; verified in [`verify.py`](verify.py) ($400 \le v \le 500$, Beatty complement and $p(k) = k + 1$ on $\xi_{\mathrm{Fib}}$) |
| **`BA-351`** ([Phase 90 §5](../../phase90/Logarithms/README.md#5-superlinear-onset-slow-gap-obstruction-stop-decision-and-open-missing-lemma)) | Tests whether an exception-free **superlinear** onset ($V_0(d, 1) = 8 d(\log_2 \log_2 d + 2)$) without linear onset forces positive lower transition density | **Blocks superlinear onset routes:** $x_{\mathrm{slow}}$ satisfies the superlinear onset while achieving $V_{\mathrm{chg}}(N)/N \to 0$ and $\eta = 1$ (alternating gaps $1$ and $\omega(s_j)$ verified in [`verify.py`](verify.py)) |
| **`GF-642`** ([CrossBase](../../phase89/CrossBase/README.md)) | Tests whether single-scale or widely-spaced binary/ternary overlap is obstructed by grid separation | **Extended by Theorem 3.1:** G2 goes beyond `GF-642`'s isolated ineffectively-spaced blocks to pack $k = \Theta(d)$ comparable synchronized windows inside $[m_1, 2 m_1]$ unconditionally |
| **Rational displacements** $x_\lambda = \ln 2 + \lambda$ ([Phase 86 §3](../../phase86/Logarithm/README.md#3-a-common-displacement-and-the-cost-of-history)) | Tests whether an argument genuinely uses literal initialization $H_q(0) = 0$ and true multiplicative centers $e^{j x} = 2^j$ rather than carries $C_{v, w}$ or Taylor increments alone | **Blocks carry-only/rank-only routes:** dyadic shift $\lambda = 7/2^{64}$ preserves all carries $C_{v, w}$ for $w > v \ge 64$ while failing $H_q^{(\lambda)}(0) = 0$ and $e^{x + \lambda} = 2$; Theorem 2.1 proves algebraic rank of $A$ is completely invariant under $x \ne 0$ and $\varepsilon \ne 0$ |

### Honest Stop Decision and Smallest Open Implication

**Stop decision.** In strict accordance with the Phase 91 §G stop rule, **both unresolved Phase 90 sub-routes are formally retired as scalar/rank-level mechanisms**:
1. **Retired (`History` §D2 incidence & single-$S$ algebraic rank):** Because $\widetilde{A}_{\mathcal{R}, S}(\varepsilon) = D_{\mathcal{R}} \mathbf{U}_{\mathcal{R}, S} D_S$ is invariant under $(x, \varepsilon, \nu)$ and all three kernel obstructions retreat outside $S_{\mathrm{low}}(H)$ at separated interpolation parameters, no estimate relying on row-label incidence matching or single-$S$ algebraic rank of $A$ and $B$ can escape `GF-625`'s $m = \Omega(d^2 \log d)$ dimension cost.
2. **Retired (`CrossBase` §F3 comparable-window Bézout & Beta-slice separate valuations):** Multi-window Bézout coupling permits $\Theta(d)$ comparable synchronized windows in $[m_1, 2 m_1]$ with positive Lebesgue measure, and separating $2$-adic and $3$-adic minimal valuations on balanced mixed minors regresses the `GF-625` dimension bound from $\Omega(d^2 \log d)$ to $\Omega(d^4)$.

**Smallest remaining open implication for $\ln 2$ (`BC-09`):** Any future improvement past `CC-90`–`CC-92` (scale $G(N)$) toward positive lower binary transition density of $\ln 2$ must supply an arithmetic mechanism outside scalar/rank budgets and separate-prime valuations — specifically either:
- **(a) Signed multi-$S$ cancellation / true numerator-content lower bound** controlling $\sum_{E(S) = E} \det(\widetilde{A}_{\mathcal{R}, S}) \det(B_{S, \mathcal{C}'})$ or bounding the actual multi-coordinate integer content of a minor without separating primes across disjoint $S$, or
- **(b) Direct ordinary-time non-concentration of initialized Taylor residues** $N_v / L_v = 2^v H_2(v)$ away from $\mathbb{Z}$ on a positive lower fraction of shifts $0 \le v < N$ (`CC-98`).

---

## 5. Exact Verifier and Replay Record

- [Exact rational verifier](verify.py) · [Expected LF stdout](expected.txt) · [`.gitattributes`](.gitattributes).
- [`verify.py`](verify.py) uses only Python standard-library `int` and `fractions.Fraction` (verified via AST audit: zero floating-point literals or `float` calls, zero `assert` statements, native LF stdout/stderr via `reconfigure(newline="\n")`).
- Replay commands (identical byte-for-byte output in standard and `-O` modes):

~~~sh
python -I -B notes/phase91/Logs/verify.py
python -I -B -O notes/phase91/Logs/verify.py
for neg in incomplete-wait g1-collinear-rank g2-reversed-weight g2-beta-no-loss control-linear-onset; do
  python -I -B notes/phase91/Logs/verify.py --negative "$neg"
  python -I -B -O notes/phase91/Logs/verify.py --negative "$neg"
done
~~~

| Artifact / Replay Stream | Size (bytes) | SHA-256 Digest |
| --- | --- | --- |
| `notes/phase91/Logs/verify.py` | 40,824 | `b99b75a550106a2f7bde93526a5d65a5553c10cadd82ec827da55f7e0c81c2ed` |
| `notes/phase91/Logs/expected.txt` (and positive stdout in both `-I -B` and `-I -B -O`) | 462 | `aad80b976a308b5d348f5942f84f8445d85ed09e74d703c209fcfffe745b4e3f` |
| Empty negative stdout (all 5 modes in both `-I -B` and `-I -B -O`) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

| `--negative` mode | Exit code | Exact stderr diagnostic (both `-I -B` and `-I -B -O`) |
| --- | --- | --- |
| `incomplete-wait` | `1` | `REJECT omitted incomplete wait` |
| `g1-collinear-rank` | `1` | `REJECT collinear degree collision has rank 2 not 3` |
| `g2-reversed-weight` | `1` | `REJECT reversed Bezout weight fails on j=1 anchor` |
| `g2-beta-no-loss` | `1` | `REJECT Beta slice loses more than 1/(10*sqrt(m))` |
| `control-linear-onset` | `1` | `REJECT linear onset excludes 21-bit constant runs` |
