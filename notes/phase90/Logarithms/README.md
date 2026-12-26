# Signed centers, carry concentration and the ordinary-time obstruction for ln 2

**Paper proof and finite certificate.** Both Phase 90 attempts on the actual natural logarithm $x = \ln 2$ — retaining signed carries and true multiplicative centers $e^{j \ln 2} = 2^j$ before the determinant triangle inequality, and attacking short-word carry concentration, subword complexity and paired cross-base eliminants — collapse back to the logarithmic-time scalar exception barrier under adversarial controls. We prove five unconditional quantitative obstructions closing the remaining Phase 88 and Phase 89 loopholes, exhibit a Sturmian real with $p(k) = k + 1$ that has **zero** quality-$d$ exceptions above linear onset $20 d(1 + \log_2 D)$ for all $d \ge 2$ and $D \ge 1$, and isolate the exact missing ordinary-time lemma so this line is cleanly closed for the next planning cycle.

Execution base `f519356f63835d3eddab59d200c8699a36070ed0` (tree `73417f251a19b666e83309ada015ba1aa0049dfa`), descending from dispatch `ab432f5417bc4a3bdcd9e9bd69131ad7add4cfb5` ([Section C](../../../docs/phase90-dispatch.md#c--one-focused-attempt-on-the-original-logarithm-and-angle-problem)). Inputs and baselines are Phase 86 [initialized heads](../../phase86/Logarithm/README.md), Phase 87 [fixed-level visits](../../phase87/Visits/Frequency.md), Phase 88 [common fibres](../../phase88/Radices/SharedFibre.md), [full basis spread](../../phase88/Interpolation/Spread.md), [row-mean obstruction](../../phase88/Interpolation/README.md), [run packing](../../phase88/Interpolation/Packing.md) and [prior-art attributions](../../phase88/PriorArt/README.md), and Phase 89 [mixed-quality history](../../phase89/History/README.md), [all-quality sparse orbit](../../phase89/Sparse/README.md), [periodic backgrounds](../../phase89/Sparse/Backgrounds.md), [actual-constant tests](../../phase89/Applications/README.md), [explicit deadlines](../../phase89/Applications/Deadlines.md), [cross-base blocks](../../phase89/CrossBase/README.md) and [analytic carry rules](../../phase89/Analytic/README.md). Finite checks establish finite arithmetic identities only. Cross-model review is not independent human peer review. No benchmark status changes; binary normality, simple normality and positive lower transition density of $\ln 2$ (`BC-05`) remain **Open**.

---

## 1. Operational criterion, incomplete-wait inversion and scale ladder (C1)

Throughout, unmarked logarithms are natural, $\|t\| = \min_{m \in \mathbb{Z}} |t - m|$ denotes distance to the nearest integer, $\{t\} = t - \lfloor t \rfloor$, and $a_+ = \max(a, 0)$. For an irrational real $x$ with binary fractional digits $b_k = \lfloor 2^k x \rfloor - 2\lfloor 2^{k-1} x \rfloor \in \{0, 1\}$ ($k \ge 1$), no dyadic endpoint tie occurs. At multiplier $D \in \mathbb{Z}_{\ge 1}$ and shift $v \in \mathbb{Z}_{\ge 0}$, define the nearest integer, signed remainder and signed carry by

~~~math
P_v^{(D)} = \lfloor D 2^v x + 1/2 \rfloor, \qquad
e_v^{(D)} = D 2^v x - P_v^{(D)} \in (-1/2, 1/2), \qquad
k_v^{(D)} = P_{v+1}^{(D)} - 2 P_v^{(D)} = 2 e_v^{(D)} - e_{v+1}^{(D)} \in \{-1, 0, 1\}.
~~~

When $D = 1$ we drop the superscript. Since $P_v = \lfloor 2^v x \rfloor + b_{v+1}$ and $\lfloor 2^{v+1} x \rfloor = 2\lfloor 2^v x \rfloor + b_{v+1}$, the unit-multiplier carry satisfies the exact digit-difference identity

~~~math
k_v = P_{v+1} - 2 P_v = b_{v+2} - b_{v+1} \in \{-1, 0, 1\}.
~~~

We separate two canonical binary hit events on shifts $n \in \mathbb{Z}_{\ge 0}$:

1. **Binary transition event** $\mathcal{H}_{\mathrm{chg}} = \{ n \ge 0 : b_{n+1} \ne b_{n+2} \} = \{ n \ge 0 : \{2^n x\} \in (1/4, 3/4) \} = \{ n \ge 0 : \|2^n x\| > 1/4 \} = \{ n \ge 0 : k_n \ne 0 \}$. A miss interval $[p, t]$ of $\mathcal{H}_{\mathrm{chg}}$ is a single monochromatic run $b_{p+1} = \dots = b_{t+2}$ at step $u = 1$ and multiplier $D = 1$, giving $|x - P_p / 2^p| < 2^{-t-2}$ and zero carries $k_v = 0$ for $p \le v \le t$. Counting adjacent changes wholly inside the first $N$ fractional digits inspects $0 \le n \le N - 2$.
2. **Depth-3 Thue–Morse interior event** $\mathcal{H}_{257} = \{ n \ge 0 : \{2^n x\} \in [106/257, 151/257] \} = \{ n \ge 0 : \|2^n x\| \ge 106/257 \}$ ([Frequency §2](../../phase87/Visits/Frequency.md#2-exact-averages-and-the-initialized-approximation-problem), [Spread](../../phase88/Interpolation/Spread.md#quantitative-consequence)). Because $1/4 < 106/257 < 1/2$, we have $\mathcal{H}_{257} \subsetneq \mathcal{H}_{\mathrm{chg}}$, and every $n \in \mathcal{H}_{257}$ simultaneously forces $\|3 \cdot 2^n x\| = 3\|2^n x\| - 1 \ge 61/257$. The inclusion is strict: the rational $x = 1/3 = 0.\overline{01}_2$ has transition density $1$ ($\{2^n / 3\} \in \{1/3, 2/3\} \subset [1/4, 3/4)$ for all $n \ge 0$) and zero visits to $[106/257, 151/257]$ ($1/3 < 106/257$). Under the folded doubling reduction ([Frequency §2, (2)–(2a)](../../phase87/Visits/Frequency.md#2-exact-averages-and-the-initialized-approximation-problem)), a miss interval of $\mathcal{H}_{257}$ decomposes into at most $2(3 + 1) = 8$ runs across dyadic steps $u \in \{1, 2, 4, 8\}$ sharing the common multiplier $D = 2(2^{16} - 1) = 131070$. Neither positive transition density nor positive $\mathcal{H}_{257}$ visit density implies binary normality or even simple normality: periodic orbits such as $(01101)^\infty$ ($13/31 \in [106/257, 151/257]$) and biased Bernoulli shifts achieve positive hit density in both sets while failing normality.

### Exact telescoping and incomplete-wait inversion

**Paper proof.** Let $\mathcal{H} \subset \mathbb{Z}_{\ge 0}$ be any infinite hit set, enumerate its positive elements as $1 \le n_1 < n_2 < \dots$, and define ordinary gaps $g_j = n_{j+1} - n_j \ge 1$ and logarithmic lengths $\ell_j = \log(1 + g_j / n_j) = \log(n_{j+1} / n_j) > 0$. Write $V(N) = \#(\mathcal{H} \cap [0, N))$ and $V_+(N) = \#(\mathcal{H} \cap [1, N))$, so $V(N) - V_+(N) \in \{0, 1\}$. For every integer cutoff $N > n_1$, let $J = V_+(N) \ge 1$; then $n_J < N \le n_{J+1}$. Define the **incomplete ordinary wait** $r_N = N - n_J \in [1, g_J]$ and the **incomplete logarithmic wait** $\rho_N = \log(N / n_J) = \log(1 + r_N / n_J) \in (0, \ell_J]$. Telescoping gives the four exact identities

~~~math
\sum_{j=1}^J g_j = n_{J+1} - n_1, \qquad
N = n_1 + \sum_{j=1}^{J-1} g_j + r_N,
~~~
~~~math
\sum_{j=1}^J \ell_j = \log\frac{n_{J+1}}{n_1}, \qquad
\log\frac{N}{n_1} = \sum_{j=1}^{J-1} \ell_j + \rho_N.
~~~

Across the inter-hit window $N \in (n_J, n_{J+1}]$, the numerator $V_+(N) = J$ is constant while $r_N$ grows from $1$ to $g_J$, so $V_+(N)/N$ achieves its strict minimum on $(n_J, n_{J+1}]$ at the right endpoint $N = n_{J+1}$ (where $r_{n_{J+1}} = g_J$):

~~~math
\min_{n_J < N \le n_{J+1}} \frac{V_+(N)}{N} = \frac{J}{n_{J+1}} = \frac{J}{n_1 + \sum_{j=1}^J g_j}.
~~~

Consequently, controlling completed gaps without the incomplete wait $r_N$ cannot lower-bound $V(N)/N$ at general $N$, and taking $N \to \infty$ gives the exact dualities:

1. **Positive lower ordinary density:** $\liminf_{N \to \infty} V(N)/N = \bigl(\limsup_{J \to \infty} J^{-1} \sum_{j=1}^J g_j\bigr)^{-1}$ (interpreting $\infty^{-1} = 0$). In particular, bounded upper ordinary mean gap is necessary and sufficient for positive lower hit density ([GF-322](../../phase44/w1-classical-intrinsic-sol.md) links positive lower binary transition density to $\limsup_{N \to \infty} D_N(x; 2) < 1$ and $\liminf_{N \to \infty} N^{-1} \sum_{n=0}^{N-1} \|2^n x\| > 0$).
2. **Sufficient C1 excess-gap target:** Suppose there exist fixed $L \ge 1$, $0 \le \eta < 1$, and $C_1, C_0 \ge 0$ such that for all $J \ge 1$,

~~~math
\sum_{j=1}^J (g_j - L)_+ \le \eta\, n_{J+1} + C_1 J + C_0.
~~~

Since $g_j \le L + (g_j - L)_+$, summing over $1 \le j \le J$ yields $n_{J+1} - n_1 \le \eta\, n_{J+1} + (L + C_1) J + C_0$, hence $(1 - \eta) n_{J+1} \le (L + C_1) J + n_1 + C_0$. For any cutoff $N > n_1$ with $J = V_+(N)$, including the incomplete wait via $N = n_J + r_N \le n_{J+1}$ gives

~~~math
V(N) \ge V_+(N) \ge \frac{1 - \eta}{L + C_1}\, N - \frac{n_1 + C_0}{L + C_1}, \qquad
\liminf_{N \to \infty} \frac{V(N)}{N} \ge \frac{1 - \eta}{L + C_1} > 0.
~~~

3. **Polynomial growth versus logarithmic mean tending to zero:** For $A \ge 1$, $n_{J+1} \ll J^A$ holds if and only if $\sum_{j=1}^J \ell_j \le A \log J + O(1)$, which inverts via $N \le n_{J+1}$ to $V(N) \gg N^{1/A}$. By contrast, $J^{-1} \sum_{j=1}^J \ell_j \to 0$ is equivalent only to $V(N) / \log N \to \infty$ and does **not** bound the ordinary mean gap: along $n_j = \exp\bigl(c (j \log(j + 2))^{2/3}\bigr)$, every individual logarithmic length satisfies $\ell_j \asymp j^{-1/3}(\log j)^{2/3} \to 0$ and $g_j / n_j \to 0$, yet $g_j \asymp n_j j^{-1/3}(\log j)^{2/3}$ grows superpolynomially, $\sum_{j=1}^J (g_j - L)_+ = (1 - o(1)) n_{J+1}$ ($\eta = 1$), and $V(N) \asymp G(N) = (\log N)^{3/2}/\log\log N = o(N)$.

### Quantitative scale comparison (keeping Phase 88 and Phase 89 strictly distinct)

| Regime and scope for $x = \ln 2$ | Proved gap or occupancy inequality | Resulting prefix count $V(N)$ and discrepancy deficit $N(1 - D_N)$ | Onset and status |
| --- | --- | --- | --- |
| **Phase 89 explicit deadlines** (`CC-94`, `CC-95`, [Applications](../../phase89/Applications/README.md), [Deadlines](../../phase89/Applications/Deadlines.md)) | Change in $[s + 1, 20(s + 3) + 5]$ for every $s \ge 40$, so $\ell_j \le \log 20 + O(1/n_j)$ on $\mathcal{H}_{\mathrm{chg}}$ | $V_{\mathrm{chg}}(N) = \Omega(\log N)$; $N(1 - D_N) \ge A_{40} + \Omega((\log N)^2)$ for all $N \ge 40$ | **Effective numerical onset** ($N \ge 40$, Paper proof + Finite certificate) |
| **Phase 88 asymptotic full-spread & common-fibre** (`CC-90`–`CC-92`, [SharedFibre](../../phase88/Radices/SharedFibre.md), [Spread](../../phase88/Interpolation/Spread.md)) | $\sum_{j \le J} (\ell_j - 17/d)_+ \ll d^2 (\log d)^2$ at cutoff $\log U_d = O(d \log d)$ | $V_{257}(N) \gg G(N)$ on $[\lceil\sqrt{N}\rceil, N)$, $V_{\mathrm{chg}}(N) \gg G(N)$ in every base $b \ge 2$; $N(1 - D_N) \gg G(N)\log N$ | **Ineffective asymptotic onset** (Paper proof; matched up to constants by `GF-632`) |
| **Weaker discriminating target** (strictly escaping `GF-632`/`633`/`634`) | $\sum_{j \le J} (\ell_j - 17/d)_+ = o(d^2 (\log d)^2)$ with $\log U_d = o(d^2 (\log d)^2)$, or $g_j = o(n_j \log\log n_j / \sqrt{\log n_j})$ | $V(N) / G(N) \to \infty$ | **Open** (unreached by C3 Attempts 1 and 2) |
| **Polynomial growth** | $\sum_{j \le J} \ell_j \le A \log J + O(1)$, i.e. $n_{J+1} \ll J^A$ ($A \ge 1$) | $V(N) \gg N^{1/A}$ | **Open** |
| **C1 positive lower density** | $\sum_{j \le J} (g_j - L)_+ \le \eta\, n_{J+1} + O(J)$ ($0 \le \eta < 1$) | $V(N) \ge c N - O(1)$, so $\limsup D_N(\ln 2; 2) < 1$ ([GF-322](../../phase44/w1-classical-intrinsic-sol.md)) | **Open** |

Earlier source credits for the Phase 87–88 rate and mechanism are preserved in full: OpenAI ([§§2–4](https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026)), Liu, Jiang and Zhang ([arXiv:2610.10192v3](https://arxiv.org/pdf/2610.10192v3), moving centres), Yu ([Hexagon 2612.00356v3](https://hexagonmath.org/pdf/2612.00356v3), common-base divisibility), Krisman ([Hexagon 2612.00426v1](https://hexagonmath.org/pdf/2612.00426v1) and [2612.00577v1](https://hexagonmath.org/pdf/2612.00577v1), twisted rational-log integer vectors and qualitative superlogarithmic changes), and Darling ([Hexagon 2612.03143v1](https://hexagonmath.org/pdf/2612.03143v1) and [2612.05088v1](https://hexagonmath.org/pdf/2612.05088v1), basis-exchange weight-ratio replacement and uniform all-base change rate for $\pi$), as audited in [PriorArt](../../phase88/PriorArt/README.md).

---

## 2. Early rejection of bad routes and first failing relations (C2)

**Paper proof.** Before testing signed formulas, we record the exact invariants satisfied by the three adversarial control families and exhibit the **first exact relation that fails** on each. Any proposed argument that relies only on relations surviving one of these controls is rejected without further computation.

| Adversarial control family | Relations and hypotheses satisfied | Exact first relation that FAILS relative to actual $\ln 2$ |
| --- | --- | --- |
| **(a) Periodic-background orbits** (`GF-633`, `GF-634`, [Backgrounds](../../phase89/Sparse/Backgrounds.md)) | Uniform all-quality exclusion $\|D 2^v x\| \le 2^{-v/d} \Rightarrow \log v \le 2^{27} d^2 \log^2(2d)$ for all $d \ge 2, D \ge 1, v \ge 1024 d(1 + \log_2 D)$ (and $4^{-a}$-rescaled caps beating literal Phase 88); exact nearest-integer carry recurrence $P_{v+1} - 2 P_v = 2 e_v - e_{v+1}$; arbitrarily long normal prefix (`GF-633`) or every stationary word law including $p(k) = 2^k$ (`GF-634`), while $\liminf V_{\mathrm{chg}}(N)/N = 0$ and $\limsup D_N = 1$ | **(i) Post-prefix Taylor enclosure:** at the first cut $s$ beyond any matched $\ln 2$ prefix, $x - H_2(s) \notin (F_2(s), 2 F_2(s))$ where $H_2(s) = \sum_{i=1}^s (i 2^i)^{-1}$ and $F_2(s) = ((s+1)2^{s+1})^{-1}$. **(ii) True-centre identity:** with $z_j = j x + \log(1+t)$, $\exp(z_1)\big|_{t=0} = e^x \ne 2 = y_1$ at $j = 1$ (equivalently, keeping $z_1 = \ln 2 + \log(1+t)$ makes $\tilde{\epsilon}_{1,i} = P_i/q_i - \ln 2 \to x - \ln 2 \ne 0$ fail $q_i^{-\nu}$ decay) |
| **(b) Fixed all-quality sparse orbit** (`GF-632`, [Sparse](../../phase89/Sparse/README.md), [History](../../phase89/History/README.md)) | Same all-quality scalar exclusion, logarithmic mass $\sum_{v \in \mathcal{E}_d(D)} 1/v \asymp_D d^2 \log^2 d$, $R_d$-separated witness chains of length $\asymp d^2 \log d$, `CC-97` mixed-quality tuple exclusion $\nu_i = 1 + (20 \pm 1)/(20 d)$ (at fixed rescaling $a = 4$), and same-onset balanced-prefix overwrites, while `11` never occurs and $V_{\mathrm{chg}}(N) \asymp V_{257}(N) \asymp G(N)$ | **(i) Exponential centre:** $e^{x^{\mathrm{sp}}} \ne 2$ at $j = 1$. **(ii) Positive Padé linear form:** in $U_n = L_n \int_1^2 ((t-1)(2-t)/t)^n dt/t = A_n \ln 2 + C_n \in (0, (3/5)^n)$, evaluation at $x^{\mathrm{sp}}$ gives $A_n x^{\mathrm{sp}} + C_n = U_n + A_n(x^{\mathrm{sp}} - \ln 2)$, which diverges exponentially in $n$ (and is $< -261$ already at $n = 3$, where $U_3 = 378 \ln 2 - 262 > 0$) |
| **(c) Rationally displaced histories** $x_\lambda = \ln 2 + \lambda$, $\lambda \in \mathbb{Q} \setminus \{0\}$ ([Phase 86 §3](../../phase86/Logarithm/README.md#3-a-common-displacement-and-the-cost-of-history), [Frequency §6](../../phase87/Visits/Frequency.md#6-two-arithmetic-controls-on-the-actual-sequence), [History §D2](../../phase89/History/README.md#d2--signed-recurrence-and-displacement)) | Exact Taylor step increments $H_q^{(\lambda)}(s') - H_q^{(\lambda)}(s) = H_q(s') - H_q(s)$, exact positive remainder bounds $x_\lambda - H_q^{(\lambda)}(s) = \rho_q(s) \in (F_q(s), c_q F_q(s))$, exact cross-grid head differences $H_2^{(\lambda)} - H_3^{(\lambda)} = H_2 - H_3$, ordinary irrationality exponent $\mu(x_\lambda) = \mu(\ln 2)$, reduced denominators and native valuations through $C M$ (permitting any prescribed sparse binary prefix of length $L \le (1 - \varepsilon)M/\log 2$); for dyadic $\lambda = k/2^m$, exact invariance of $e_v$ and $C_{v,w}$ for $w > v \ge m$ | **(i) Literal initialization:** $H_q^{(\lambda)}(0) = \lambda \ne 0$ at $s = 0$. **(ii) Unshifted multiplicative centre:** $\exp(j(x + \lambda))\big|_{j=1} = 2 e^\lambda \ne 2$ at $j = 1$, so $2^{j h}(1+t)^h (j(x+\lambda) + \log(1+t))^{|\alpha|-|b|} = e^{-j \lambda h} e^{h \tilde{z}_j} \tilde{z}_j^{|\alpha|-|b|}$ acquires a $(j, h)$-dependent factor $e^{-j \lambda h}$ and fails to collapse to a one-variable function $f_b(\tilde{z}_j)$ across $0 \le j < K$ |

This ledger immediately eliminates five insufficient routes:

1. **Scalar upper budgets alone** at any homogeneous or mixed family of approximation qualities: satisfied verbatim by `GF-632`, `GF-633` and `GF-634`.
2. **Finite balanced-prefix certificates** combined with all-quality scalar bounds: satisfied by `GF-633` at the exact same onset $1024 d(1 + \log_2 D)$ and constant $2^{27}$.
3. **Ordinary irrationality exponent alone:** refuted by the Kempner Mahler value $\kappa = \sum_{j \ge 0} 2^{-2^j}$, which has optimal exponent $\mu(\kappa) = 2$ and $\|q \kappa\| \ge 1/(8q)$ via bounded partial quotients of $2\kappa$ ([Frequency §1](../../phase87/Visits/Frequency.md#1-sharpness-control-for-an-ordinary-measure), [Analytic §2](../../phase89/Analytic/README.md#a-fixed-sparse-solution-and-exact-factor-complexity)) while having only $\Theta(\log N)$ ones, changes and $\mathcal{H}_{257}$ visits and $D_N(\kappa; 2) \to 1$ — strictly slower than Marcovecchio's $\mu(\ln 2) < 3.57455391$ ([Analytic Literature](../../phase89/Analytic/Literature.md)).
4. **The reduced `CC-97` mixed-quality minor:** lowering the Taylor clearing allowance from $4 F / v_0$ to $O((1 + \log F)/v_0)$ at $\rho = 1/2$ still leaves an $\Omega(1/v_0)$ positive cost on the right-hand side of `GF-625` ([Interpolation §4, (*)](../../phase88/Interpolation/README.md#4-optimizing-the-weighted-average)), retaining $v_0 \gg \min(m, d^2)$ and the dimension floor $m = \Omega(d^2 \log d)$, while rescaled `GF-632` already excludes the mixed tuple ([History §D2](../../phase89/History/README.md#a-sparse-control-for-the-resulting-numerical-tests)).
5. **Linear subtractions of signed endpoint errors:** at a single shift $v$, subtracting the binary and odd-atanh head errors $E_{q,v}(s) = D 2^v H_q(s) - P_v = e_v - D 2^v \rho_q(s)$ gives $E_{2,v}(s_2) - E_{3,v}(s_3) = D 2^v(H_2(s_2) - H_3(s_3))$, cancelling **both** $P_v$ and $e_v$; across two shifts $v < w = v + h$, $2^h E_{q,v}(s) - E_{q,w}(s') + D 2^w(H_q(s') - H_q(s)) = 2^h e_v - e_w = C_{v,w} = P_w - 2^h P_v$, whose magnitude on nonoverlapping runs is trivially $\ge 2D$ (attaining $C_{v,2v} = 1$ at $D = 1$ on $\kappa$, [Frequency (15)](../../phase87/Visits/Frequency.md#the-two-initialized-numerators-and-adjacent-determinants)).

---

## 3. Attempt 1 — Signed integer parts, true centers and pre-triangle obstructions (C3.1)

**Paper proof.** Fix $D \ge 1$ and shifts $v_1 < v_2 < \dots < v_m$ with $q_i = D 2^{v_i}$, $P_i = P_{v_i}^{(D)}$ and $e_i = e_{v_i}^{(D)} = q_i x - P_i$. Consecutive approximants are linked by the exact signed carries

~~~math
C_{i-1, i} = P_i - 2^{v_i - v_{i-1}} P_{i-1} = 2^{v_i - v_{i-1}} e_{i-1} - e_i, \qquad
\frac{P_i}{q_i} = \frac{P_1}{q_1} + \frac{C_{1, i}}{q_i}, \qquad
C_{1, i} = \sum_{r=1}^{i-1} 2^{v_i - v_{r+1}} C_{r, r+1} = 2^{v_i - v_1} e_1 - e_i.
~~~

### Why integer subtractions do not eliminate x when true centers are present

In the moving-centre interpolation matrix ([Frequency (9)](../../phase87/Visits/Frequency.md#matrix), [Interpolation §2](../../phase88/Interpolation/README.md#2-the-two-estimates-on-the-same-minor)) with true centers $y_j = 2^j = e^{j \ln 2}$ ($0 \le j < K$) and $c_{ji} = j P_i / q_i$,

~~~math
M_{(j, s, \beta), (h, \alpha)} = [t^s u^\beta]\, 2^{j h} (1 + t)^h \prod_{i=1}^m \left(j \frac{P_i}{q_i} + G_i(t) + u_i\right)^{\alpha_i},
~~~

apply the unimodular coordinate translation $Z_1 = X_1$, $Z_i = X_i - X_1$ ($2 \le i \le m$). Then

~~~math
Z_i = j \frac{C_{1, i}}{q_i} + \bigl(G_i(t) - G_1(t)\bigr) + (u_i - u_1) \qquad (2 \le i \le m)
~~~

depends **only** on the shift-invariant carries $C_{1, i}$ and has eliminated $P_1$. However, $Z_1 = j P_1 / q_1 + G_1(t) + u_1$ remains coupled to the fixed multiplicative coordinate $Y = 2^j(1 + t)$. Whenever a minor is non-degenerate in the off-diagonal $\alpha > \beta$ coordinates (whereas rectangular $\alpha = \beta$ Hermite blocks have upper-triangular determinant $\prod_\beta \det(2^{jh}\binom{h}{s})$ independent of $P_i/q_i$, [Frequency §8](../../phase87/Visits/Frequency.md#8-finite-certificate)), clearing denominators produces a **nonlinear** polynomial in $P_1$ against powers of $2^j$.

Explicitly, on the $4 \times 4$ minor $M_4$ with centres $j \in \{0, 1\}$, $t$-orders $s \in \{0, 1\}$, $\beta = (0, 0)$ and ordered columns $(1, X_1, Y, Y X_2)$ (truncation order $T_i \ge 2$, so $\tau_i$ does not enter), the four rows $(1, 0, 1, 0)$, $(0, 1, 1, 1)$, $(1, P_1/q_1, y_1, y_1 P_2/q_2)$ and $(0, 1, y_1, y_1(P_2/q_2 + 1))$ evaluate by direct cofactor expansion to

~~~math
\Delta_4 = \det M_4 = (y_1 - 1)^2 - y_1 \frac{P_1}{q_1} \frac{P_2}{q_2}.
~~~

At $y_1 = 2$ ($x = \ln 2$), clearing $q_1 q_2 = D^2 2^{v_1 + v_2}$ and substituting $P_2 = 2^{v_2 - v_1} P_1 + C_{1, 2}$ gives the exact integer identity

~~~math
q_1 q_2 \Delta_4 = q_1 q_2 - 2 P_1 P_2 = D^2 2^{v_1 + v_2} - 2^{v_2 - v_1 + 1} P_1^2 - 2 P_1 C_{1, 2} \in \mathbb{Z} \setminus \{0\}
~~~

(for example, at $D = 1, v_1 = 9, v_2 = 21$ on $\ln 2$, $P_9 = 355, P_{21} = 1453635, C_{9,21} = -445$ and $q_1 q_2 \Delta_4 = 41660974 > 0$). Because $P_1^2$ appears quadratically against $2^{v_1 + v_2}$ from $y_1 = 2$, no integer row or column subtraction can eliminate $P_1 / q_1 \approx \ln 2$. The same mechanism discriminates $\ln 3$ (where $y_1 = 3$ gives $(3 - 1)^2 - 3(P_1/q_1)(P_2/q_2) > 0$, whereas using $y_1 = 2$ flips the sign negative since $1 - 2(\ln 3)^2 < 0$) and $\pi$ (where $y_j = e^{2\pi i j} = 1$ lies on a single repeated fibre so pure-$Y$ Vandermonde blocks vanish identically and separation comes entirely from the additive coordinates $2 i j P_i / q_i$, [SharedFibre](../../phase88/Radices/SharedFibre.md)).

### ECT positivity and exact Cauchy–Binet monomial factorization before the triangle inequality

On the unperturbed analytic locus $\varepsilon_i = P_i / q_i - x = -e_i / q_i = 0$ and $\tau_i = 0$, the column functions reduce to $e^{h z} z^r$ at $z_j = j x + \log(1 + t)$. Ordered lexicographically by $(h, r)$ with $0 \le h \le H_0$ and $0 \le r \le R_h$ ($N = \sum_{h=0}^{H_0} (R_h + 1)$), the family $\{ e^{h z} z^r \}$ is an **Extended Complete Tchebycheff (ECT) system** on $\mathbb{R}$ (Mahler 1932; Karlin 1968):

- **Sign-variation and real-zero cap:** Every nonzero real combination $\sum_{h=0}^{H_0} e^{h z} \sum_{r=0}^{R_h} c_{h, r} z^r$ has at most $N - 1$ real zeros counted with multiplicity. Indeed, for $H_0 = 0$ the degree is at most $R_0 = N - 1$; inductively, differentiating $R_0 + 1$ times lowers total real zero multiplicity by at most $R_0 + 1$ by Rolle's theorem, annihilates $\sum_{r \le R_0} c_{0, r} z^r$, and after dividing by $e^z > 0$ leaves an exponential polynomial of total size $N - (R_0 + 1)$.
- **Confluent Wronskian positivity:** At $y_1 = e^z$ ($z > 0$), the unperturbed $4 \times 4$ ECT determinant has strictly positive Taylor series

~~~math
\Delta_4^{(0)}(z) = (e^z - 1)^2 - z^2 e^z = 2 e^z \sum_{k=2}^\infty \frac{z^{2k}}{(2k)!} > 0,
~~~

exhibiting exact $O(z^4)$ coalescence cancellation of the $z^0, z^1, z^2, z^3$ terms at $e^z = 2$ ($\Delta_4^{(0)}(\ln 2) = 1 - 2(\ln 2)^2 \in (0.039, 0.040)$), and likewise $\Delta_6^{(0)}(\ln 2) > 0$ across centres $(1, 2, 4)$.

Now retain all signs **before** taking any triangle inequality in a general $M \times M$ minor $\Delta = \det M_{\mathcal{R}, \mathcal{C}}$. Separate the main $\tau_i = 0$ kernel $M^{\mathrm{exact}}(\varepsilon)$ ($\varepsilon_i = P_i / q_i - x = -e_i / q_i$, noting $\tau_i(t) = G_i(t) - \log(1 + t) = \sum_{k \ge T_i} (-1)^k t^k / k$ has arbitrarily small weight $\le 1/F$). Using $\binom{\alpha_i}{\beta_i}\binom{\alpha_i - \beta_i}{b_i - \beta_i} = \binom{\alpha_i}{b_i}\binom{b_i}{\beta_i}$ and $2^{j h}(1 + t)^h = e^{h z_j(t)}$ for $x = \ln 2$, we obtain the exact matrix factorization $M^{\mathrm{exact}}_{\mathcal{R}, \mathcal{C}}(\varepsilon) = A_{\mathcal{R}, \mathcal{L}}(\varepsilon) B_{\mathcal{L}, \mathcal{C}}$ over labels $\mathcal{L} = \mathbb{N}_0^m \times \mathbb{N}_0$:

~~~math
B_{(b, l), (h, \alpha)} = \binom{\alpha}{b} \frac{h^{l - |\alpha| + |b|}}{(l - |\alpha| + |b|)!}\, \mathbf{1}_{b \le \alpha,\, l \ge |\alpha| - |b|} \ge 0,
~~~
~~~math
A_{(j, s, \beta), (b, l)}(\varepsilon) = \left(\prod_{i=1}^m \varepsilon_i^{-\beta_i}\right) \cdot \widehat{A}_{(j, s, \beta), (b, l)} \cdot \left(\prod_{i=1}^m \varepsilon_i^{b_i}\right), \qquad
\widehat{A}_{(j, s, \beta), (b, l)} = \binom{b}{\beta} j^{|b| - |\beta|} [t^s]\bigl(z_j(t)^l\bigr)\, \mathbf{1}_{b \ge \beta}.
~~~

Notice that $B$ is a **nonnegative combinatorial matrix** independent of $x$ and $P_i/q_i$, while $\widehat{A}$ depends **only on $x = \ln 2$ and the index sets** — completely independent of the magnitudes or signs of $(e_1, \dots, e_m)$. Because $\prod_i \varepsilon_i^{-\beta_i}$ depends only on the row $\rho \in \mathcal{R}$ and $\prod_i \varepsilon_i^{b_i}$ depends only on the label $\lambda \in S$, Cauchy–Binet yields the exact pre-triangle monomial expansion

~~~math
\Delta^{\mathrm{exact}}(\varepsilon_1, \dots, \varepsilon_m) = \sum_{E \in \mathbb{N}_0^m} C_{\mathcal{R}, \mathcal{C}}(E) \prod_{i=1}^m \varepsilon_i^{E_i}, \qquad
C_{\mathcal{R}, \mathcal{C}}(E) = \sum_{|S| = M,\, E(S) = E} \det\bigl(\widehat{A}_{\mathcal{R}, S}\bigr) \det\bigl(B_{S, \mathcal{C}}\bigr),
~~~

where $E_i(S) = \sum_{(b, l) \in S} b_i - \sum_{(j, s, \beta) \in \mathcal{R}} \beta_i \in \mathbb{Z}_{\ge 0}$ whenever $\det \widehat{A}_{\mathcal{R}, S} \ne 0$.

### Mandatory adversarial controls on Attempt 1

1. **Control (i) — Shifted initial phase ($x + k/2^m$ and periodic-background continuations):**
   - Under a coarse dyadic phase shift $x \mapsto x + 1/2$ ($m = 1$) with centres held at $y_j = 2^j$, $P_i/q_i$ approximates $\ln 2 + 1/2$ while $y_1 = 2 \ne 2 e^{1/2}$; on $\Delta_4$ ($v_1 = 9, v_2 = 21$), the determinant flips from $+0.0387998\dots > 0$ to $-1.8477068\dots < -9/5$, destroying both ECT positivity and the $O(z^4)$ cancellation.
   - Under a fine dyadic shift $x + k/2^m$ or a `GF-633`/`GF-634` periodic-background sparse continuation $\tilde{x}$ agreeing with $\ln 2$ on its first $m$ fractional bits ($|\tilde{x} - \ln 2| \le 2^{-m}$): for **every** tuple $(v_1, \dots, v_r)$ well inside the matched prefix ($2^{v_r - m}$ smaller than the rounding margins of $\ln 2$), the nearest integers satisfy $\tilde{P}_{v_i} = P_{v_i}(\ln 2)$ identically, so the **entire matrix $M_{\mathcal{R}, \mathcal{C}}$ and its exact signed determinant are byte-for-byte identical** on $\ln 2$ and on the sparse continuation $\tilde{x}$ (verified in [`checker.py`](checker.py) for $m = 48$ on the $6 \times 6$ minor at $v = (9, 21, 35)$). For shifts past the seam ($v_i \ge m$), the carries $C_{v_i, v_{i+1}}(x + k/2^m) = C_{v_i, v_{i+1}}(x)$ remain literally invariant, while $\tilde{P}_{v_i}/q_{v_i} - \ln 2 = (\tilde{x} - \ln 2) - \tilde{e}_{v_i}/q_{v_i}$ freezes at magnitude $\Theta(2^{-m})$, causing the analytic bound on $\tilde{x}$ to blow up rather than yield any constraint on $\ln 2$'s post-$m$ ordinary gaps.
2. **Control (ii) — Sign reset ($e_i \mapsto \sigma_i e_i$, $\sigma \in \{-1, +1\}^m$):**
   - In the exact monomial expansion $\Delta^{\mathrm{exact}}(\varepsilon) = \sum_{E \in \mathbb{N}_0^m} C_{\mathcal{R}, \mathcal{C}}(E) \varepsilon^E$, replacing $\varepsilon_i$ by $\sigma_i \varepsilon_i$ ($\sigma_i \in \{-1, +1\}$) multiplies each $E$-term by $\prod_{i=1}^m \sigma_i^{E_i} \in \{-1, +1\}$, leaving every single multi-exponent magnitude $|C_{\mathcal{R}, \mathcal{C}}(E) \varepsilon^E|$ **strictly invariant**.
   - Averaging over all $2^m$ sign resets gives the exact Hadamard parity identity

~~~math
\frac{1}{2^m} \sum_{\sigma \in \{-1, +1\}^m} \bigl|\Delta^{\mathrm{exact}}(\sigma_1 \varepsilon_1, \dots, \sigma_m \varepsilon_m)\bigr|^2
= \sum_{\pi \in \{0, 1\}^m} \left| \sum_{E \equiv \pi \pmod 2} C_{\mathcal{R}, \mathcal{C}}(E) \prod_{i=1}^m \varepsilon_i^{E_i} \right|^2.
~~~

   - Moreover, under geometric separation $|\varepsilon_1| \gg |\varepsilon_2| \gg \dots \gg |\varepsilon_m|$, the lowest-cost nonzero multi-exponent $E^*$ dominates higher orders uniformly across **all** $2^m$ sign resets (verified on the $6 \times 6$ minor at $\varepsilon = (2^{-11}, 2^{-24}, 2^{-38})$, where $\max_\sigma |\Delta(\sigma \circ \varepsilon) - \Delta(0)| / \min_\sigma |\Delta(\sigma \circ \varepsilon) - \Delta(0)| < 1.001$). Remember also the quantifier direction of the exclusion proof: the integer side supplies a **lower** bound on $|\Delta|$ and the analytic side requires an **upper** bound on $|\Delta|$. ECT positivity prevents cancellation on the analytic side (showing the triangle-inequality upper bound is sharp up to sign), while sign resets prove that actual error signs cannot systematically cancel the lowest nonzero weight $E^*$.

### Closing both Phase 89 History §D2 loopholes quantitatively

Phase 89 ([History §D2](../../phase89/History/README.md#d2--a-smaller-denominator-cost)) identified two remaining mechanisms by which an actual minor might beat the relaxed `GF-625` dimension floor $m = \Omega(d^2 \log d)$: (A) enforcing **row-dependent label admissibility** $b(\rho) \ge \beta(\rho)$ and $w \cdot b(\rho) \le H$ (plus column annihilation before the triangle inequality), or (B) extracting **extra integer divisibility** from the actual numerator powers $\prod_i P_i^{\alpha_i - b_i}$ and $2^{j h}$. Both close in the negative:

**Theorem 3.1 (Radial Coupling Obstruction for Row-Label Incidence and Pre-Triangle Column Cancellation).** *Let $\nu = 1 + 1/d \in (1, 2]$, $\lambda = (\log 2)/2$, $\rho = K w_0 \theta^m / v_0 \in (0, 1)$, and let $b_{\mathrm{inc}}$ denote the limiting minimum normalized analytic score $(M H)^{-1} \sum_{\rho \in \mathcal{R}} (\nu\, w \cdot b(\rho) + \lambda\, l(\rho))$ over all injective assignments $\rho = (j, s, \beta) \mapsto (b(\rho), l(\rho))$ satisfying both coordinatewise dominance $b_i(\rho) \ge \beta_i(\rho)$ ($1 \le i \le m$) and $w \cdot b(\rho) \le H$. Write $y_0 = (\lambda \rho / (\nu w_0))^{1/(m+1)}$ and $b_* = \nu y_0 (m + 1)/(m + 2)$. Then:*

1. *For every scalar $\gamma \in [1, 1/\theta]$, the linear simplex map $(y, z) = \bigl(\gamma x,\, K (v_0 \gamma^m)^{-1} s_1\bigr)$ pushes the uniform row measure on $\{ |x|_1 / \theta + s_1 \le 1 \}$ into $\{ |y|_1 \le 1 \} \times \mathbb{R}_{\ge 0}$ with coordinatewise dominance $y_i = \gamma x_i \ge x_i$ and density at most the lattice capacity $(m + 1)! v_0 / (K \theta^m)$, proving*

~~~math
b_* \le b_{\mathrm{inc}} \le \min_{1 \le \gamma \le 1/\theta} \left( \nu \theta \frac{m}{m + 2}\, \gamma + \frac{\lambda K}{(m + 2) v_0}\, \gamma^{-m} \right).
~~~

2. *The unconstrained minimizer is $\gamma_* = (\lambda K / (\nu \theta v_0))^{1/(m+1)} = y_0 / \theta$, giving three exhaustive regimes:*
   - *If $\theta \le y_0 \le 1$, then $\gamma_* \in [1, 1/\theta]$ is feasible and **$b_{\mathrm{inc}} = b_*$ identically** (zero asymptotic incidence gain).*
   - *If $y_0 < \theta$, setting $\gamma = 1$ ($b = \beta$) gives $\lambda K / v_0 < \nu \theta$ and $b_{\mathrm{inc}} < \nu \bar{\beta} + \nu \theta / (m + 2)$, whence $a_* + b_{\mathrm{inc}} - 1 - \nu \bar{\beta} < (\nu \theta - 2)/(m + 2) < 0$ (strictly negative net margin).*
   - *If $y_0 > 1$, every $M$-column minor in $\{ w_0 h + w \cdot \alpha \le H \}$ has minimum average $Y$-degree $\bar{h} \ge \bar{h}_{\min} = \rho / (2(m + 1) w_0)$, so at $\gamma = 1/\theta$ the excess $\lambda \rho / ((m + 2) w_0)$ in $b_{\mathrm{inc}}$ is strictly outweighed by the Cauchy cost $C_x K \bar{h}_{\min} \ge 2(1 + \ln 2) K \rho / ((m + 1) w_0)$.*
3. *Even if an auxiliary column combination annihilates all $N_{\mathrm{col}} - M = (\rho^{-1} - 1) M$ lowest $(b, l)$ functionals before the triangle inequality with zero coefficient-height penalty (replacing $y_0$ by $\widetilde{y}_0 = (\lambda / (\nu w_0))^{1/(m+1)}$), the product $x_0 \widetilde{Y}_0 = \theta (\lambda / (\nu v_0))^{1/m} \le \theta \exp(-(\log(2 v_0))/m)$ combined with `CC-97`'s Taylor clearing cost $\Omega((1 + \log F)/v_0)$ still forces $v_0 \gg \min(m, d^2)$ and $m = \Omega(d^2 \log d)$.*

**Proposition 3.2 (Coprime Odd-Numerator GCD Split on the Integer Side).** *In the cleared integer expansion of $\Delta$, each surviving $M$-label set $S$ carries the scalar-times-numerator factor $\prod_{i=1}^m q_i^{\sum_S b_i - \sum_{\mathcal{R}} \beta_i} P_i^{A_i - \sum_S b_i}$ (where $A_i = \sum_{\mathcal{C}} \alpha_i$) together with $2^{\sum_{r=1}^M j_{(r)} h_{(r)}}$. By rearrangement, $(MH)^{-1} (\log 2) \sum_r j_{(r)} h_{(r)} \le (\log 2) K \bar{h}$ merely reduces $C_x = 4(1 + \ln 2)$ by at most $\log 2$, which does not alter the $C_x \to 0$ obstruction. At every maximal binary run start ($D = 1$), $P_i$ is odd ($\gcd(P_i, 2^{v_i}) = 1$; for general $D$, $\gcd(P_i, q_i) \le D$), so the greatest common divisor across all surviving label sets $S$ splits into separate minima:*

~~~math
\gcd_S \Bigl( 2^{v_i(\sum_S b_i - \sum_{\mathcal{R}} \beta_i)} P_i^{A_i - \sum_S b_i} \Bigr)
\ \Big|\ 2^{v_i(\min_S \sum_S b_i - \sum_{\mathcal{R}} \beta_i)} \cdot P_i^{A_i - \max_S \sum_S b_i}.
~~~

*Because $G_i(0) = 0$ imposes only $|b| - |\beta| \le s$ and all but $O\bigl((m + 1) v_0 / w_*\bigr) M = O(t_0^{10}) M$ rows satisfy $s \ge H / w_* \ge |\alpha|$, setting $b = \alpha$ on those rows makes $A_i - \max_S \sum_S b_i = O(t_0^{10}) M H / w_i$, adding at most $O(t_0^{10})$ to $(MH)^{-1}\log|\Delta|$.*

---

## 4. Attempt 2 — Carry concentration, subword complexity and cross-base check (C3.2)

### Initialized short-word carry concentration equals the C1 excess-gap functional

**Paper proof.** Consider the nearest-integer carry sequence $k_v^{(D)} = P_{v+1}^{(D)} - 2 P_v^{(D)} \in \{-1, 0, 1\}$ for any fixed multiplier $D \ge 1$ and irrational $x$.

- **Universal carry sign-alternation law:** Whenever $k_v^{(D)} = +1$, we have $e_v^{(D)} \in (1/4, 1/2)$, so $e_{v+1}^{(D)} = 2 e_v^{(D)} - 1 \in (-1/2, 0)$ is strictly negative; each subsequent zero carry $k_u^{(D)} = 0$ doubles the error ($e_{u+1}^{(D)} = 2 e_u^{(D)} < 0$) and preserves negativity until $e_{v+r}^{(D)} \in (-1/2, -1/4)$, forcing the next nonzero carry to be $k_{v+r}^{(D)} = -1$ (and symmetrically $-1$ forces $e_{v+1}^{(D)} \in (0, 1/2)$ and next nonzero carry $+1$). Consequently, for **every** $D \ge 1$ and irrational $x$, nonzero carries strictly alternate in sign, $|\sum_{v=u}^{w-1} k_v^{(D)}| \le 1$ on every interval, and at most $1 + \sum_{r=1}^w 2\binom{w}{r} = 2^{w+1} - 1$ words in $\{-1, 0, 1\}^w$ are admissible.
- **Exact identity with C1:** At $D = 1$, consecutive nonzero carries occur at the transition hits $n_1 < n_2 < \dots$ of $\mathcal{H}_{\mathrm{chg}}$, with $k_v = 0$ on $(n_j, n_{j+1})$. A length-$w$ window $[v, v + w - 1]$ starting in $[n_j, n_{j+1})$ equals $0^w$ if and only if $n_j + 1 \le v \le n_{j+1} - w$, giving $(g_j - w)_+$ starts. Summing over $1 \le j \le J$ gives the exact identity, for every $w \ge 1$:

~~~math
C_{0^w}(n_1, n_{J+1}) = \#\bigl\{ n_1 \le v < n_{J+1} : (k_v, \dots, k_{v+w-1}) = 0^w \bigr\} = \sum_{j=1}^J (g_j - w)_+.
~~~

- **Why the initialized Taylor state collapses under denominator growth:** For $x = \ln 2$ at cut $s = v + w + 2$, writing $L_v = \mathrm{lcm}(1, \dots, v)$ and $N_v = L_v \sum_{i=1}^v 2^{v-i}/i \in \mathbb{Z}$, the event $(k_v, \dots, k_{v+w-1}) = 0^w$ places $N_v \bmod L_v$ in a residue arc of width $2^{-w-1} L_v + O(L_v / v)$ around $0 \pmod{L_v}$ under the recurrence $N_{v+1}/L_{v+1} \equiv 2 N_v / L_v + 1/(v + 1) \pmod 1$. Because $\log L_v = v + o(v)$ by the prime number theorem while $2^v = \exp((\log 2) v)$, the stretching ratio of the initial datum $N_0 = 0$ to the ambient denominator modulus decays exponentially:

~~~math
\frac{2^v}{L_v} = \exp\bigl((\log 2 - 1 + o(1)) v\bigr) \longrightarrow 0.
~~~

Fresh primes $p \le v$ expand $\mathbb{Z}/L_v\mathbb{Z}$ faster than doubling stretches initialization. Explicitly, Phase 86's common rational shift $\lambda = m / B$ ($B = \prod_{M/K_0 < p \le M} p$, $\log B = M + o(M)$, [Phase 86 §3](../../phase86/Logarithm/README.md#exact-observational-threshold-with-both-histories)) preserves every reduced denominator and native 2-adic valuation through $\lfloor C M \rfloor$ while steering $C_{0^w}(0, L; \ln 2 + \lambda) = L - w$ ($\eta = 1$) across any length $L \le (1 - \varepsilon) M / \log 2$. Eliminating the $L_v$ primes across scales returns directly to `CC-97`'s Taylor clearing multiplier and scalar exception cover.

### Subword complexity and the Sturmian all-quality obstruction

Let $p(k; x)$ count distinct length-$k$ binary factors across the infinite expansion of $x$. First, subword complexity and transition density are **logically independent in both directions**:

- **Maximal complexity with zero lower transition density:** `GF-634` ([Backgrounds](../../phase89/Sparse/Backgrounds.md)) satisfies $p(k; x^{\mathrm{osc}}) = 2^k$ for **every** $k \ge 1$ alongside the uniform all-quality exclusion, yet collapses along zero-epoch endpoints $N_s = 2^{a_{s+1}}$ to $V_{\mathrm{chg}}(N_s) \asymp G(N_s)$ ($\liminf_{N \to \infty} V_{\mathrm{chg}}(N)/N = 0$, $\limsup_{N \to \infty} D_N = 1$). Thus even proving $p(k; \ln 2) = 2^k$ could never by itself imply C1.
- **Minimal irrational complexity with positive densities and zero post-onset exceptions:** Published complexity lower bounds for transcendental constants require either large argument denominator ($\log(1 + s/t)$ with $t$ large relative to $s$, Bugeaud–Kim 2017/2026; Fischler–Rivoal 2018, excluding $1/2$ for $\ln 2$) or ordinary exponent $\mu(x) = 2$ (Adamczewski 2010 for $e$, [Analytic Literature](../../phase89/Analytic/Literature.md)). One might hope that Phase 88's common-multiplier (or shared-numerator / bounded-cofactor) rational approximants $P / (D 2^v)$ force $p(k; \ln 2) / k \to \infty$. The following theorem refutes any such deduction from the $v \ge C d(1 + \log_2 D)$ regime.

**Theorem 4.1 (Fibonacci Sturmian All-Quality Obstruction).** *Let $\xi_{\mathrm{Fib}} = \sum_{n=1}^\infty 2^{-\lfloor n \varphi \rfloor}$ ($\varphi = (1 + \sqrt{5})/2$), whose binary digit word $\mathbf{w}_{\mathrm{Fib}}$ is the fixed point of $0 \mapsto 01, 1 \mapsto 0$. Then $\mathbf{w}_{\mathrm{Fib}}$ has minimal irrational factor complexity $p(k; \xi_{\mathrm{Fib}}) = k + 1$ for every $k \ge 1$, ordinary irrationality exponent $\mu(\xi_{\mathrm{Fib}}) = (3 + \sqrt{5})/2 < 3.57455$, positive transition density and positive $\mathcal{H}_{257}$ visit density, and yet for **every** integer $d \ge 2$, **every** integer $D \ge 1$, and **every** shift $v \ge 20 d (1 + \log_2 D)$,*

~~~math
\bigl\| D 2^v \xi_{\mathrm{Fib}} \bigr\| > 2^{-v/d}.
~~~

*Proof.* Suppose $\|D 2^v \xi_{\mathrm{Fib}}\| \le 2^{-v/d}$ for some $d \ge 2$, $D \ge 1$ and $v \ge 20 d(1 + \log_2 D)$. Put $y = \{2^v \xi_{\mathrm{Fib}}\}$ and $L = \lfloor v / d \rfloor$, so $|y - m / D| \le 2^{-L}$ for an integer $0 \le m \le D$. If the binary expansions of $y$ and $m / D$ first differed at bit $s + 1 \le L - 3$, straddling the dyadic midpoint $(2A + 1)/2^{s+1}$ within $2^{-L}$ would force bits $s + 2, \dots, L$ of $y$ to be either `000...` or `11...` of length $L - s - 1 \ge 3$ (or $\ge 2$ ones), impossible since $\mathbf{w}_{\mathrm{Fib}}$ avoids both `000` and `11`. Thus the first $L - 3$ bits of $y$ and $m / D$ agree identically.

Write $D = 2^a D_0$ with $D_0$ odd and $\ell = \lceil \log_2 D \rceil + 1 \ge 1$, so $a < \ell$ and $D_0 \le D < 2^\ell$. For offsets $t \ge a$, $\{2^t (m / D)\} = r_t / D_0$ with $r_t \in \{0, \dots, D_0 - 1\}$. Since $v \ge 20 d(1 + \log_2 D)$ and $\ell \le \log_2 D + 2$ (with $d \ge 2$), we have $L \ge 20(1 + \log_2 D) \ge 9\ell + 10$, hence $L - 3 \ge a + 8\ell + 4$. All $2\ell + 2$ words of length $2\ell$ starting at offsets $t \in \{a, a + 1, \dots, a + 2\ell + 1\}$ in $m / D$ therefore lie inside the $(L - 3)$-bit matched prefix of $y$, so they are factors of $\mathbf{w}_{\mathrm{Fib}}$. Since $p(2\ell; \mathbf{w}_{\mathrm{Fib}}) = 2\ell + 1$, by pigeonhole two offsets $a \le t_1 < t_2 \le a + 2\ell + 1$ share the exact same $2\ell$-bit prefix, placing $r_{t_1}/D_0$ and $r_{t_2}/D_0$ in one half-open cylinder of width $2^{-2\ell}$. Hence $|r_{t_1} - r_{t_2}| / D_0 < 2^{-2\ell} < 2^{-\ell} < 1 / D_0$, forcing $r_{t_1} = r_{t_2}$. Thus $m / D$ is purely periodic from offset $a$ with period $q = t_2 - t_1 \le 2\ell + 1$. Because $a + 4 q \le a + 8\ell + 4 \le L - 3$, $y$ contains a fourth power $U^4$ of length $4 q \ge 4$, contradicting fourth-power-freeness of $\mathbf{w}_{\mathrm{Fib}}$ (Karhumäki 1983; Mignosi–Pirillo 1992, critical exponent $2 + \varphi < 4$). $\square$

Theorem 4.1 shows why **no** common-multiplier, shared-numerator ($C_{v,w} = 0$, already capped at $w \le 20 v + 65$ on $\ln 2$ by `CC-95`), or varying-cofactor exclusion in $v \ge C d(1 + \log_2 D)$ can even establish $p(k) \ge k + 2$: Sturmian approximations $P_\ell / (2^{F_\ell} - 1)$ sit at preperiod $v = 0$ ($\delta = 1$, zero $2^v$ factor). Furthermore, for overlap-free linear-complexity words such as the Thue–Morse word ($p(k) \le 10 k / 3$, overlap-free so periodic matches $U V^{1 + k/q}$ obey $k \le q$), the resulting fraction $P / Q$ with $Q = (2^q - 1) 2^u$ and odd cofactor $D = 2^q - 1$ has $\delta = (\log_2 D)/(\log_2 Q) = q / (u + q)$ and $|x - P / Q| \asymp 2^{-(u + q + k)} \ge Q^{-(1 + \delta)}$, losing $100\%$ of its repetition exponent to column-cofactor clearing when $D$ carries no 2-adic valuation (unlike Adamczewski–Bugeaud's 3-variable Subspace Theorem form $2^{u+q} x - 2^u x - P$ for algebraic $x$).

### Cross-base check against GF-642 and the mixed-simplex valuation deficit

At paired binary and ternary information scales $q = 2^m$ and $r = 3^{n(m)}$ with $n(m) = \lfloor m \log_3 2 \rfloor$ ($r \le q < 3 r$, [CrossBase](../../phase89/CrossBase/README.md)), form the initialized simultaneous eliminant

~~~math
\Delta_{2, 3}(m) = 3^{n(m)} P_{2, m} - 2^m P_{3, n(m)} = 2^m e_{3, n(m)} - 3^{n(m)} e_{2, m} \in \mathbb{Z}.
~~~

For $x = \ln 2$ and every $m \ge 2$ ($n(m) \ge 1$), neither $P_{2, m} / 2^m \in (1/2, 7/8)$ nor $P_{3, n(m)} / 3^{n(m)} \in [2/3, 7/9]$ is integral, so $\gcd(2^m, 3^{n(m)}) = 1$ forces $\Delta_{2, 3}(m) \ne 0$, hence $|\Delta_{2, 3}(m)| \ge 1$ and $|e_{2, m}| + (3^{n(m)}/2^m)|e_{3, n(m)}| \ge 2^{-m}$. As established by `GF-642` ([CrossBase §§F1–F2](../../phase89/CrossBase/README.md#f1-signed-grid-separation)), $|\Delta_{2, 3}(m)| \ge 1$ excludes synchronized runs exceeding $(1 + \eta) m$ and $(1 + \eta) n(m)$ simultaneously, but is completely compatible with synchronized zero blocks of lengths $\lfloor \alpha m \rfloor$ and $\lfloor \alpha n(m) \rfloor$ for every $\alpha \in (0, 1)$ (where $|\Delta_{2, 3}(m)| = 1$ is attained!).

Moreover, we close the open mixed-simplex question of [CrossBase §F3](../../phase89/CrossBase/README.md#mixed-tuple-obstruction) ("The first missing estimate in this approach is a uniform lower bound on the *separate* minimal valuations of a nonzero mixed minor"):

**Proposition 4.2 (Mixed Binary/Ternary Simplex Valuation Deficit).** *In a mixed Phase 88 simplex minor with $m_2$ binary and $m_3$ ternary coordinates ($m_2 + m_3 = m$, $m_2 / m \to \alpha \in (0, 1)$), the normalized count of integer labels $(j, b^{(2)}, b^{(3)}, l)$ in $\{ w_0 l + w_2 \cdot b^{(2)} + w_3 \cdot b^{(3)} \le H \}$ having binary weight $w_2 \cdot b^{(2)} \le u_2 H$ tends to $(K / \rho)\binom{m + 1}{m_2} u_2^{m_2} (1 - u_2)^{m_3 + 1}$. Selecting the $M$ labels of smallest binary weight (and separately the $M$ labels of smallest ternary weight) bounds the sum of the separate minimal 2-adic and 3-adic normalized valuation scores for every $K \ge 1$ and $\rho \in (0, 1)$ by*

~~~math
a_{2, *} + a_{3, *} \le \left(\frac{\rho}{K \binom{m+1}{m_2}}\right)^{1/m_2} + \left(\frac{\rho}{K \binom{m+1}{m_3}}\right)^{1/m_3} + o(1)
\le \alpha (1 - \alpha)^{(1 - \alpha)/\alpha} + (1 - \alpha) \alpha^{\alpha/(1 - \alpha)} + o(1) < 1
~~~

*as $m \to \infty$ (evaluating to $1/4 + 1/4 = 1/2$ at $\alpha = 1/2$, and $\le 1/(4 C^2) + 1/(4 C^2) < 1/2$ for $K = \lfloor C^m \rfloor$), losing a fixed $O(1)$ determinant margin at $\nu = 1 + 1/d \to 1$.*

---

## 5. Stop decision, logarithmic-vs-ordinary time gap and exact missing lemma

### Why determinant exclusions at relative quality thresholds cannot bound ordinary time

**Paper proof (Slow-Gap Obstruction).** Even if the interpolation dimension floor $m = \Omega(d^2 \log d)$ were completely bypassed down to **$m = 1$ with linear-in-$d$ onset** — i.e., even if $\|D 2^v x\| > 2^{-v/d}$ held for **every** $v \ge V_0(d, D)$ with $V_0(d, 1) = 8 d (\log_2\log_2 d + 2)$ — positive lower transition density and C1's target $\eta < 1$ still do not follow.

Indeed, let $\omega : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ be any unbounded slowly growing function with $\omega(v) = o(v)$, such as $\omega(v) = \lfloor \log_2\log_2(v + 4) \rfloor + 2$, and concatenate binary runs `1` followed by $\omega(n_j)$ zeros ($g_j = \omega(n_j) + 1 \to \infty$). At every shift $v$, at most $\omega(v) + 1$ consecutive equal bits follow, so $\|2^v x\| \ge 2^{-\omega(v) - 3}$. An exception $\|2^v x\| \le 2^{-v/d}$ requires $v / d \le \omega(v) + 3$, which is **empty** for all $v \ge 8 d (\log_2\log_2 d + 2)$. Yet for every fixed $L \ge 1$, $(g_j - L)_+ = g_j - L$ for all sufficiently large $j$, so

~~~math
\sum_{j=1}^J (g_j - L)_+ = (1 - o(1))\, n_{J+1} \qquad (\eta = 1), \qquad
\frac{V_{\mathrm{chg}}(N)}{N} \asymp \frac{1}{\omega(N)} \longrightarrow 0.
~~~

The structural reason is exact: every single- or multi-point determinant built from $(q_v, P_v)$ normalizes $\log|\Delta|$ by $\log q_v = v \log 2$ and detects only the **relative exponent** $\nu_v - 1 = (-\log_2 |e_v|) / v$. Bounding ordinary gap length at a fixed cap $L$ requires excluding $|e_v| \le 2^{-L-2}$ — a **shrinking relative quality** $\nu_v - 1 = (L + 2)/v \asymp 1/v$ ($d \asymp v$) — on at least $(1 - \eta) N$ ordinary shifts $0 \le v < N$, where the $O(1/v_0)$ Taylor denominator clearing cost and simplex boundary losses overwhelm $d^{-2} \asymp v^{-2}$.

### Stop decision and exact missing lemma

**Stop decision.** Both C3 attempts rederive the scalar / logarithmic-time boundary under the mandatory controls. In accordance with the [Phase 90 dispatch](../../../docs/phase90-dispatch.md#c--one-focused-attempt-on-the-original-logarithm-and-angle-problem), **close this line for the present cycle** without launching further arbitrary-prefix counterexamples. Retain Phase 88's asymptotic `CC-90`–`CC-92` bounds ($\Omega(G(N))$ changes and $\mathcal{H}_{257}$ visits, $\Omega(G(N)\log N)$ discrepancy deficit) and Phase 89's effective `CC-94`–`CC-95` deadlines (all-cutoff envelope from bit 40) as strictly distinct baselines. Any future reopening of the positive-density question for $\ln 2$ must supply an independent proof of the following missing lemma (or, for the weaker goal of escaping `GF-632`/`633`/`634`, an $o(d^2 \log^2 d)$ logarithmic occupancy bound with $\log U_d = o(d^2 \log^2 d)$):

> **Exact Missing Lemma (Ordinary-Time Non-Concentration of Initialized Logarithm Carries).** *There exist fixed constants $L \in \mathbb{Z}_{\ge 1}$, $\eta \in [0, 1)$, $C_0 \ge 0$, and an onset $N_0 \in \mathbb{Z}_{\ge 1}$ such that for $x = \ln 2$ and $k_v = \lfloor 2^{v+1} x + 1/2 \rfloor - 2\lfloor 2^v x + 1/2 \rfloor$, every integer $N \ge N_0$ satisfies*
>
> ~~~math
> \#\bigl\{ 0 \le v < N : (k_v, k_{v+1}, \dots, k_{v+L-1}) = 0^L \bigr\} \le \eta N + C_0
> ~~~
>
> *(equivalently, $\sum_{j=1}^J (g_j - L)_+ \le \eta\, n_{J+1} + O(J)$ on $\mathcal{H}_{\mathrm{chg}}$, or $\liminf_{N \to \infty} N^{-1} \sum_{v=0}^{N-1} \|2^v \ln 2\| > 0$, or in initialized Taylor residues $N_v = L_v \sum_{i=1}^v 2^{v-i}/i$ with $L_v = \mathrm{lcm}(1, \dots, v)$, at least $(1 - \eta) N - C_0$ indices $0 \le v < N$ satisfy $\min(N_v \bmod L_v,\, L_v - (N_v \bmod L_v)) \ge 2^{-L-2} L_v$).*

---

## 6. Executable checks and replay

- [Exact rational checker](checker.py) · [Expected LF stdout](expected.txt) · [Hail replay record](Replay.md).
- [`checker.py`](checker.py) uses only exact integer and `fractions.Fraction` arithmetic (Bareiss fraction-free determinants and integer-cost Hungarian matching), with **no** floating-point operations, **no** `assert` statements (all checks remain active under `-O`), and **no** external packages.
- Positive runs in `python3 -I -B` and `python3 -I -B -O` verify dual independent enclosures of $\ln 2$, C1 incomplete-wait inversion and right-endpoint density minima, C2 periodic-background flip invariance, post-prefix Taylor failure, dyadic displacement invariance and exact Padé Laurent forms $U_1, \dots, U_6$, C3.1 $4 \times 4$ and $6 \times 6$ ECT minors (including $\ln 3$ center discrimination and $\pi$ repeated-fibre collision), 48-bit prefix-matched minor coincidence, Hadamard sign-reset identities and bipartite row-label incidence matchings in both $y_0 < \theta$ and $\theta \le y_0 \le 1$ regimes, C3.2 universal carry sign-alternation across $D \in \{1, 3, 5, 131070\}$, exact $C_{0^w} = \sum (g_j - w)_+$ equality, 1,580 Fibonacci Sturmian all-quality pairs, cross-base $\Delta_{2, 3}(m) \ne 0$ for $2 \le m \le 80$ alongside `GF-642`'s $|\Delta_{2, 3}| = 1$ synchronized witness, and the slow-gap linear-onset obstruction.
- Four deliberate corrupt-certificate negative controls (`--negative incomplete-wait`, `shifted-center`, `sign-reset`, `sturmian-onset`) verify exit status `1`, empty `stdout`, and deterministic `REJECT ...` diagnostics on `stderr` in both standard and `-O` modes.
