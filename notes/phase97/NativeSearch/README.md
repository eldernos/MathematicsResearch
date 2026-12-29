# Multi-scale conjugate traces, two-gap discrepancy search, and transcendental barriers

**Paper proof.** For every real quadratic irrational $x$ satisfying $A x^2 + B x + C = 0$ ($A \ge 1$, $B, C \in \mathbb{Z}$, $\Delta = B^2 - 4 A C > 0$ non-square) with a norm-$+1$ unit $\varepsilon_1 = (u_1 + v_1 \sqrt{\Delta}) / 2 > 1$ ($u_1^2 - \Delta v_1^2 = 4$, $u_1 \ge 3$), the single integer Lucas-recurrence base $b_N = A u_k = A(\varepsilon_1^k + \varepsilon_1^{-k})$ collapses all $\lfloor N / 2 \rfloor$ odd-time fractional parts $\{b_N^{2s+1} x\}$ ($0 \le s < \lfloor N / 2 \rfloor$, up to the last odd observation $i \le N - 1$) onto one side of zero with uniform error at most $\frac{1}{2}(2A)^{N-1} |x - \bar{x}| \varepsilon_1^{-k}$. Choosing $k = \Theta_x(N)$ emits **one** candidate of $O_x(N)$ bits in $O(N^2 \log N)$ bit operations without querying digits of $x$, certifying $D_N(x; b_N) \ge D_N^\star(x; b_N) \ge \lfloor N / 2 \rfloor / N - \eta$. Compiled through [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists), this yields **one unconditional stateless binary polynomial-time permutation** of $\mathbb{Z}_{\ge 2}$, with binary polynomial-time inverse at most $2(b - 1)$, achieving limit rate zero across all four discrepancy scans for **every** fixed tolerance $0 < \epsilon < 1/2$, and constant timed description length $C_x^t(N, \epsilon; \lceil c_x N \rceil) = O_x(1)$ under a polynomial clock and linear output cap. When $A = 1$ (every real quadratic algebraic integer, including `BC-01` $\sqrt{2}$ and `BC-04` $\varphi$), the height-capped choice $b_N = \max\{u_k \le 2^N\}$ solves the two-gap surrogate search relation ($2 \le b \le 2^N$, rational extreme statistic $> 3/8$ at precision $p = N(N - 1) + 5$ bits, certifying true $D_N > 1/4$) in deterministic polynomial time for every $N \ge N_0(x)$—explicitly $N \ge 44$ ($\sqrt{2}$) and $N \ge 14$ ($\varphi$) across **all** $2^{-p}$-accurate oracles, and $N \ge 18$ ($\sqrt{2}$) and $N \ge 13$ ($\varphi$) under canonical dyadic floor rounding. Consequently no real quadratic irrational can satisfy a positive-rate binary polynomial-time permutation resistance hypothesis at $\epsilon = 1/4$.

**Paper proof (obstructions and separation).** Three proved barriers bound this mechanism and separate algebraic unit traces from naive convergent denominators and transcendental series controls (`BC-08` $\pi$, `BC-09` $\ln 2$, `BC-16` $e$):

1. *Parity and Cauchy-integral barrier at $1/2$:* For any nonconstant integer symmetric Laurent polynomial $f(z) = f(z^{-1})$, every even power satisfies $[z^0](f(z)^{2s}) = (2\pi)^{-1} \int_0^{2\pi} f(e^{\mathrm{i}\theta})^{2s}\,d\theta \ge 1$, leaving at least $\lceil N / 2 \rceil$ even coordinates on $\{A^{2s} [z^0](f(z)^{2s}) x\}$ and capping the rank-one unit-collapse guarantee at $1/2$. Norm-$-1$ odd-index traces ($b = \varepsilon_0^{2k+1} - \varepsilon_0^{-(2k+1)}$) instead split $i \equiv 1 \pmod 4$ and $i \equiv 3 \pmod 4$ across opposite sides of zero, keeping extreme discrepancy near $1/2$ while halving star discrepancy toward $1/4$.
2. *Single-quality explosion at the last observation:* Elementary all-denominator bounds—$\|q \sqrt{2}\|, \|q \varphi\| > (4q)^{-1}$ ([GF-698](../../phase96/NativeSources/README.md)), $\|q \ln 2\| > 2^{-45} q^{-21}$ ([GF-693](../../phase95/Periods/README.md#two-effective-arithmetic-inputs)), and a self-contained Hermite–Padé Wronskian bound $A_n B_{n+1} - A_{n+1} B_n = (-1)^{n-1} \cdot 2 \implies \|q e\| > \bigl(192(\ell(q) + 2)(\ell(q) + 3) q\bigr)^{-1} > 2^{-12} q^{-2}$—force $b^{N-2} \|b x\| > 1/2$ for **every** integer $b \ge 2$ once $N \ge 5$ ($\sqrt{2}, \varphi$), $N \ge 15$ ($e$), or $N \ge 69$ ($\ln 2$).
3. *Local-head barrier:* Native series bases ($b = n!$ for $e$, $b = 2^m$ or $3^m$ for $\ln 2$, $b = 5^m$ or $239^m$ for $\pi$) leave uncancelled rational heads with fresh prime denominators between $i = 1$ and $i = N - 1$, whereas Galois trace pairing absorbs every intermediate quadratic unit power into $\mathbb{Z}$.

**Finite certificate.** [verify.py](verify.py) replays the exact two-gap verifier and dual independent rational enclosures across `BC-01`, `BC-04`, `BC-08`, `BC-09`, and `BC-16` ([expected.txt](expected.txt)). At $N = 48$ ($p = 2,261$ bits, ceiling $2^{48}$), **all** $37$ naive Pell denominators of $\sqrt{2}$, **all** $68$ Fibonacci denominators of $\varphi$, **all** $52$ Machin/convergent candidates of $\pi$, **all** $114$ BBP/ternary/convergent candidates of $\ln 2$, **all** $45$ factorial/Padé/convergent candidates of $e$, and **all** $2,047 \times 5 = 10,235$ consecutive blind bases $2 \le b \le 2,048$ produce **zero** two-gap hits, while the single norm-$+1$ trace candidate succeeds on trial one for both $\sqrt{2}$ ($b_{48} = 60,245,508,192,802$) and $\varphi$ ($b_{48} = 162,614,600,673,847$) and fails on every other constant.

**Open and unchanged.** Unconditional binary polynomial-time defeat for $\pi, \ln 2, e$ (and above tolerance $1/2$ on $\sqrt{2}, \varphi$) remains **Open**. **Zero fixed-base normality verdicts and zero benchmark status changes** follow for `BC-01`, `BC-04`, `BC-08`, `BC-09`, or `BC-16` (or any entry of `BC-01`…`BC-50`, `BF`, `EOP`, `OB`). All paused classical walls remain paused.

---

## 1. Contract, predicates, and dependencies

Represent the circle by $[0, 1)$ with terminating expansions at integer endpoints. At integer base $b \ge 2$ and horizon $N \ge 1$, observe $y_i = \{b^i x\}$ for $0 \le i < N$, including the shared initial sample $y_0 = \{x\}$. Star discrepancy $D_N^\star(x; b)$ is the supremum of $|\#\{0 \le i < N : y_i \in [0, u)\} / N - u|$ over $0 < u \le 1$; extreme discrepancy $D_N(x; b)$ takes the supremum over all half-open $[v, u) \subseteq [0, 1)$ (equivalently positive excess over circular arcs by complementation). Failure at fixed $0 < \epsilon < 1$ means strict excess $> \epsilon$; equality passes. Instantaneous failure tests length $N$, persistent-range failure tests some $M \ge N$ at the same base. Write $\ell(n) = 1 + \lfloor \log_2 n \rfloor$ for positive integers, $F$ for the least numerical failing base, $J$ for the first failing trial in an injective base order, and $C_x^t(N, \epsilon; B)$ for minimum program length on the [GF-696](../../phase96/Resources/README.md) plain reference machine under clock $t(N)$ and output bit cap $B(N)$.

| Dependency | Exact role in this package |
|---|---|
| [GF-684](../../phase95/Index/README.md) & [GF-686 §§6–7](../../phase95/Order/Effective/README.md) | Metric rate $I(\epsilon) = \inf_{0 < p < 1 - \epsilon} D_{\mathrm{KL}}(p + \epsilon \Vert p)$, circular stability of extreme discrepancy, and the $N = 16, b = 2^{32}$ precision control |
| [GF-693 G2](../../phase95/Periods/README.md#g2-a-bounded-implementation-on-unchanged-constants) | Elementary all-denominator bound $\|q \ln 2\| > 2^{-45} q^{-21}$ ($q \ge 1$) and charged rejected-candidate accounting |
| [GF-694](../../phase96/Description/README.md) & [GF-696](../../phase96/Resources/README.md) | Plain description machine $U(p, N)$, short-horizon star identity $\sup_{b \ge 2} D_2^\star(x; b) = \max(\{x\}, 1 - \{x\})$, and polynomial simulation overhead |
| [GF-697 §4, §6](../../phase96/BinarySearch/README.md) | Stateless binary polynomial-time list-to-permutation compiler ($s_u = 2u \cdot 2^{\lceil \sqrt{N} \rceil}$, inverse $\le 2(b - 1)$) and quadratic precision budget |
| [GF-698](../../phase96/NativeSources/README.md) | Five native/independent source formulas, shared primitive-recursive $O(\log N)$ star order, coarse residue filter, and single-convergent obstruction $b^d |x - a/q| \ge q/4$ |

---

## 2. Multi-scale conjugate traces on real quadratic irrationals

### 2.1 Exact trace decomposition through the last observation

Let $x \in \mathbb{R} \setminus \mathbb{Q}$ satisfy $A x^2 + B x + C = 0$ with $A \ge 1$, $B, C \in \mathbb{Z}$, and non-square discriminant $\Delta = B^2 - 4 A C > 0$. Write $\bar{x} = (-B - A x) / A$ for its Galois conjugate in $K = \mathbb{Q}(\sqrt{\Delta})$, so $|x - \bar{x}| = \sqrt{\Delta} / A > 0$. Because $(A x)^2 + B(A x) + A C = 0$ is monic over $\mathbb{Z}$, $A x$ lies in the ring of algebraic integers $\mathcal{O}_K$. Let $(u_1, v_1) \in \mathbb{Z}_{\ge 3} \times \mathbb{Z}_{\ge 1}$ be any solution to the Pell equation $u_1^2 - \Delta v_1^2 = 4$ (which always exists for non-square $\Delta > 0$), and put $\varepsilon_1 = (u_1 + v_1 \sqrt{\Delta}) / 2 > 1$. Then $\varepsilon_1 \in \mathcal{O}_K^\times$ has norm $\varepsilon_1 \bar{\varepsilon}_1 = +1$, so $\bar{\varepsilon}_1 = \varepsilon_1^{-1} \in (0, 1)$, and the integer traces $u_k = \varepsilon_1^k + \varepsilon_1^{-k} \in \mathbb{Z}_{\ge 3}$ ($k \ge 1$) obey the binary-computable Lucas recurrence

~~~math
u_0 = 2, \qquad u_{k+1} = u_1 u_k - u_{k-1}, \qquad
(u_{2m}, u_{2m+1}) = (u_m^2 - 2,\ u_m u_{m+1} - u_1).
~~~

For any integer $k \ge 1$, set $b = A u_k = A(\varepsilon_1^k + \varepsilon_1^{-k}) \in \mathbb{Z}_{\ge 3}$. For every $i \ge 1$ and every $t \ge 1$, $\varepsilon_1^{k t} (A x) \in \mathcal{O}_K$ has rational integer trace, so

~~~math
M_{i, t} = A^{i-1} \bigl(\varepsilon_1^{k t} (A x) + \varepsilon_1^{-k t} (A \bar{x})\bigr)
= A^i (\varepsilon_1^{k t} x + \varepsilon_1^{-k t} \bar{x}) \in \mathbb{Z}.
~~~

Pairing $r$ with $i - r$ in the binomial expansion $b^i x = A^i \sum_{r=0}^i \binom{i}{r} \varepsilon_1^{k(i - 2r)} x$ yields

~~~math
A^i \binom{i}{r} (\varepsilon_1^{k t} + \varepsilon_1^{-k t}) x
= \binom{i}{r} M_{i, t} + A^i \binom{i}{r} (x - \bar{x}) \varepsilon_1^{-k t}
\qquad (t = i - 2r \ge 1).
~~~

Summing over $0 \le r < i / 2$ proves an exact arithmetic dichotomy across all $1 \le i \le N - 1$:

* **Odd observations $i = 2s + 1 \le N - 1$:** There is no $t = 0$ term. With $M_{2s+1} = \sum_{r=0}^s \binom{2s+1}{r} M_{2s+1, 2s+1-2r} \in \mathbb{Z}$,

~~~math
b^{2s+1} x = M_{2s+1} + \delta_{2s+1}, \qquad
\delta_{2s+1} = A^{2s+1} (x - \bar{x}) \sum_{r=0}^s \binom{2s+1}{r} \varepsilon_1^{-k(2s+1-2r)}.
~~~

Every summand in $\delta_{2s+1}$ is nonzero and shares the exact sign of $x - \bar{x}$. Since $\varepsilon_1^{-k(2s+1-2r)} \le \varepsilon_1^{-k}$ and $\sum_{r=0}^s \binom{2s+1}{r} = 2^{2s} = \frac{1}{2} \cdot 2^i$,

~~~math
0 < |\delta_i| \le \frac{1}{2} (2A)^i |x - \bar{x}| \varepsilon_1^{-k}
\le \frac{1}{2} (2A)^{N-1} |x - \bar{x}| \varepsilon_1^{-k}
\qquad (i \text{ odd},\ 1 \le i \le N - 1).
~~~

The upper envelope is attained at the **last** odd observation ($N - 1$ for even $N$, $N - 2$ for odd $N$).

* **Even observations $i = 2s \le N - 1$ ($s \ge 1$):** The middle index $r = s$ leaves $\binom{2s}{s} A^{2s} x$:

~~~math
b^{2s} x = M_{2s} + \binom{2s}{s} A^{2s} x + \delta_{2s}, \qquad
M_{2s} \in \mathbb{Z}, \qquad
|\delta_{2s}| < \frac{1}{2} (2A)^{2s} |x - \bar{x}| \varepsilon_1^{-2k}.
~~~

### 2.2 Unconditional polynomial-time defeat below tolerance $1/2$

**Theorem 1 (Paper proof).** *Let $x$ be any real quadratic irrational with data $(A, B, C, u_1)$ as above.*

1. *At horizon $N \ge 3$ and guard $0 < \eta < 1/2$, let $k \ge 1$ be the least integer with $(u_1 - 1)^k \ge \lceil \Delta (2A)^{N-1} / (2\eta) \rceil$ (computed by integer arithmetic alone; note $\varepsilon_1 > u_1 - 1 \ge 2$ and $|x - \bar{x}| = \sqrt{\Delta}/A < \Delta$). Then the single base $b_N = A u_k$ satisfies $0 < |\delta_i| < \eta$ for all $\lfloor N / 2 \rfloor$ odd indices $1 \le i < N$. If $x > \bar{x}$, all odd samples satisfy $\{b_N^i x\} \in (0, \eta)$, giving excess on $[0, \eta)$; if $x < \bar{x}$, all odd samples satisfy $\{b_N^i x\} \in (1 - \eta, 1)$, giving deficit on $[0, 1 - \eta)$:*

~~~math
D_N(x; b_N) \ge D_N^\star(x; b_N) \ge \frac{\lfloor N / 2 \rfloor}{N} - \eta
\ge \frac{1}{2} - \frac{1}{2N} - \eta.
~~~

2. *Taking $\eta = 1 / (4N)$ emits **one** candidate of bit length $\ell(b_N) = N \log_2(2A) + O_x(\log N)$ in $O(N^2 \log N)$ bit operations via the binary Lucas ladder, with zero rejected candidates and zero oracle queries to $x$. Feeding $N \mapsto [b_N]$ into [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) constructs one stateless binary polynomial-time permutation $\pi$ of $\mathbb{Z}_{\ge 2}$, with binary polynomial-time inverse $\pi^{-1}(b) \le 2(b - 1)$, such that for every fixed $0 < \epsilon < 1/2$ and all four scans,*

~~~math
J_\pi(N, \epsilon) \le 2 N \cdot 2^{\lceil \sqrt{N} \rceil} \quad (N \ge N_0(x, \epsilon)),
\qquad
\lim_{N \to \infty} \frac{\ln J_\pi(N, \epsilon)}{N} = 0 < I(\epsilon).
~~~

3. *On the plain description machine with linear-time literal and fixed-program simulation header, one fixed program computes $b_N$ from binary $N$ in $t(N) = O_x(N^2 \log N)$ bit steps under linear output cap $B(N) = \lceil c_x N \rceil$ ($c_x > \log_2(2A)$), giving $C_x^t(N, \epsilon; B) = O_x(1)$ for all $0 < \epsilon < 1/2$ and all four scans.*

### 2.3 Solving the height-capped $2^N$ two-gap search relation when $A = 1$

For $2 \le b \le 2^N$ and $0 \le i \le N - 1$, an approximation $\hat{x}$ with $|\hat{x} - x| \le 2^{-p}$ at precision $p = N(N - 1) + 5$ moves each sample $b^i x$ on the circle by at most $2^{N(N-1) - p} = 1/32$, changing extreme discrepancy by at most $1/16$ ([GF-686 §6](../../phase95/Order/Effective/README.md#6-two-different-diagonal-arguments)). For sorted rational samples $\hat{y}_1 \le \cdots \le \hat{y}_N$ in $[0, 1)$, the exact rational extreme statistic

~~~math
\widehat{D}_N(\hat{x}; b)
= \max_{1 \le k \le N}\left(\frac{k}{N} - \hat{y}_k\right)
+ \max_{1 \le k \le N}\left(\hat{y}_k - \frac{k - 1}{N}\right)
~~~

automatically picks the last rank in the first maximum and first rank in the second at ties. Testing $\widehat{D}_N(\hat{x}; b) > 3/8$ accepts every true $D_N(x; b) > 1/2$ (since $1/2 - 1/16 = 7/16 > 3/8$) and certifies true $D_N(x; b) > 3/8 - 1/16 = 5/16 > 1/4$.

**Theorem 2 (Paper proof + finite bridge).** *Let $x$ be any real quadratic algebraic integer ($A = 1$), with norm-$+1$ unit $\varepsilon_1 > 1$ and trace sequence $u_k = \varepsilon_1^k + \varepsilon_1^{-k}$. At horizon $N$ with $2^N \ge u_1$, set $b_N = \max\{u_k : u_k \le 2^N\}$.*

1. *Since $u_{k+1} \ge 2^N + 1$ and $\varepsilon_1^{-(k+1)} < 1$, we have $\varepsilon_1^{k+1} > 2^N$, hence $\varepsilon_1^k > 2^N / \varepsilon_1$ with no additive loss. For every odd index $1 \le i \le N - 1$,*

~~~math
0 < |\delta_i| \le 2^{i-1} |x - \bar{x}| \varepsilon_1^{-k}
< 2^{i - 1 - N} \varepsilon_1 \sqrt{\Delta}.
~~~

2. *Pick fixed integer $r_0 \ge 1$ with $2^{-r_0 - 1} \varepsilon_1 \sqrt{\Delta} \le 1/32$. All at least $\lfloor (N - r_0 + 1) / 2 \rfloor \ge (N - r_0) / 2$ odd indices $1 \le i \le N - r_0$ satisfy $|\delta_i| < 1/32$, yielding $D_N(x; b_N) \ge D_N^\star(x; b_N) \ge 1/2 - r_0 / (2N) - 1/32 > 7/16$ for all $N > 16 r_0$. Consequently $\widehat{D}_N(\hat{x}; b_N) \ge D_N(x; b_N) - 1/16 > 3/8$ holds for **every** $2^{-p}$-accurate oracle $\hat{x}$.*
3. *Explicit effective constants for `BC-01` and `BC-04`:*
   * *For `BC-01` ($\sqrt{2}$): $(u_1, \Delta) = (6, 8)$, $\varepsilon_1 = 3 + 2\sqrt{2}$, $\varepsilon_1 \sqrt{8} = 8 + 6\sqrt{2} < 17$. Truncating at $i \le N - 8$ gives $0 < \delta_i < 17 / 512$ on at least $(N - 8)/2$ odd indices, proving $D_N(\sqrt{2}; b_N) \ge 1/2 - 4/N - 17/512 > 7/16$ for all $N \ge 137$ ($4/N < 15/512$). Exact outward interval verification in [verify.py](verify.py) across $4 \le N \le 136$ establishes oracle-independent $D_N(\sqrt{2}; b_N) > 7/16$ for **every $N \ge 44$**, and direct two-gap acceptance $\widehat{D}_N(\hat{x}_p; b_N) > 3/8$ under canonical dyadic floor rounding for **every $N \ge 18$** (with exact small-horizon exceptions $N \in \{6, 7, 10, 14, 15, 17\}$ for $N \ge 4$).*
   * *For `BC-04` ($\varphi$): $(u_1, \Delta) = (3, 5)$, $\varepsilon_1 = (3 + \sqrt{5})/2$, $\varepsilon_1 \sqrt{5} = (5 + 3\sqrt{5})/2 < 6$. Truncating at $i \le N - 7$ gives $0 < \delta_i < 3/128$ on at least $(N - 7)/2$ odd indices, proving $D_N(\varphi; b_N) \ge 1/2 - 7/(2N) - 3/128 > 7/16$ for all $N \ge 90$ ($7/(2N) < 5/128$). Exact outward interval verification across $4 \le N \le 89$ establishes oracle-independent $D_N(\varphi; b_N) > 7/16$ for **every $N \ge 14$**, and canonical dyadic-floor acceptance $\widehat{D}_N(\hat{x}_p; b_N) > 3/8$ for **every $N \ge 13$** (exceptions $N \in \{6, 8, 11, 12\}$ for $N \ge 4$).*

### 2.4 Norm-$-1$ traces, wrap around zero, and star-versus-extreme splitting

When the fundamental unit $\varepsilon_0 > 1$ has norm $-1$ ($\bar{\varepsilon}_0 = -\varepsilon_0^{-1}$, as for $1 + \sqrt{2}$ and $\varphi$), an **odd** power $\beta = \varepsilon_0^{2k+1}$ also has $\bar{\beta} = -\beta^{-1}$ and rational integer trace $b = \beta + \bar{\beta} = \beta - \beta^{-1} \in \mathbb{Z}$ ($2 P_{2k+1}$ for $\sqrt{2}$, $L_{2k+1}$ for $\varphi$). Expanding $b^{2s+1} x = (\beta - \beta^{-1})^{2s+1} x$ with $A = 1$ gives

~~~math
b^{2s+1} x = \sum_{r=0}^s (-1)^r \binom{2s+1}{r} \mathrm{Tr}(\beta^{2s+1-2r} x)
- (x - \bar{x}) \sum_{r=0}^s (-1)^r \binom{2s+1}{r} \beta^{-(2s+1-2r)}.
~~~

The dominant error term at $r = s$ equals $(-1)^s \binom{2s+1}{s} (x - \bar{x}) \beta^{-1}$, alternating in sign with $s$:

* For $i \equiv 1 \pmod 4$ ($s$ even) and $x > \bar{x}$, $\delta_i < 0$, placing $\{b^i x\} = 1 + \delta_i$ just **below $1$**.
* For $i \equiv 3 \pmod 4$ ($s$ odd) and $x > \bar{x}$, $\delta_i > 0$, placing $\{b^i x\} = \delta_i$ just **above $0$**.

Because roughly $N / 4$ observations fall near $1^-$ and $N / 4$ fall near $0^+$, circular arcs wrapping across zero unite both clusters so $D_N(x; b)$ stays near $1/2$, whereas initial intervals $[0, u)$ cannot unite $0^+$ and $1^-$ without paying interval length near $1$, dropping $D_N^\star(x; b)$ toward $1/4$. At $N = 16$, $b = L_{23} = 64,079 \le 2^{16}$ on `BC-04` ($\varphi$) realizes this split strictly inside the $2^N$ window: $D_{16}(\varphi; 64079) \in [0.406447, 0.406448] > 3/8 > 1/4$, while $D_{16}^\star(\varphi; 64079) \in [0.219852, 0.219853] < 1/4$.

---

## 3. Proved barriers and algebraic-versus-transcendental separation

### 3.1 Parity and Cauchy-integral barrier at $1/2$

Let $f(z) = \sum_{j=-d}^d c_j z^j$ ($c_{-j} = c_j \in \mathbb{Z}$, not constant) be any symmetric Laurent polynomial, so $b = A f(\varepsilon_1^k) \in \mathbb{Z}$ for every norm-$+1$ unit power. In $b^i x = A^i f(\varepsilon_1^k)^i x$, the non-collapsing part modulo $1$ is governed by $A_{i, 0} = [z^0](f(z)^i)$. On $z = e^{\mathrm{i}\theta}$, $P(\theta) = f(e^{\mathrm{i}\theta}) = c_0 + 2 \sum_{j=1}^d c_j \cos(j\theta)$ is real-valued and nonconstant, so for **every even** $i = 2s \ge 0$,

~~~math
A_{2s, 0} = \frac{1}{2\pi} \int_0^{2\pi} P(\theta)^{2s}\,d\theta \ge 1
~~~

(since $A_{2s, 0} \in \mathbb{Z}$ and $P(\theta)^{2s} > 0$ almost everywhere). At most the $\lfloor N / 2 \rfloor$ odd powers in $\{0, \dots, N - 1\}$ can ever have $A_{i, 0} = 0$. Even for norm-$-1$ invariant polynomials $g(-z^{-1}) = g(z)$, on $z = \mathrm{i} e^{\mathrm{i}\theta}$ the maximum-modulus saddle points occur in conjugate pairs $M e^{\pm \mathrm{i}\phi}$, and $\cos(i\phi) = \cos((i+1)\phi) = 0$ is impossible (subtracting $i\phi \equiv (i+1)\phi \equiv \pi / 2 \pmod \pi$ gives $\phi \equiv 0 \pmod \pi$, contradicting $\cos(i\phi) = 0$), so asymptotic zero density cannot exceed $1/2$. When the $\lceil N / 2 \rceil$ even residuals $\{A^{2s} A_{2s, 0} x\}$ equidistribute, the limiting measure $\mu = \frac{1}{2}\delta_0 + \frac{1}{2}\mathrm{Leb}$ has exact discrepancy $\sup_{0 < u < 1}(\frac{1}{2} + \frac{u}{2} - u) = 1/2$. Surpassing a fixed $\epsilon > 1/2$ cannot come from rank-one unit trace collapse alone.

### 3.2 Single-quality explosion at $\{b^{N-1} x\}$ and Hermite–Padé Wronskian for $e$

Why cannot a single rational approximant $p / q$ (via $b = q$ or $b = m q$) certify large horizons? At $i = N - 1$, $b^{N-1} x \equiv b^{N-2}(b x - m p) \pmod 1$ amplifies $\|b x\|$ by $b^{N-2}$.

* **Quadratic irrationals (`BC-01`, `BC-04`):** By [GF-698](../../phase96/NativeSources/README.md#which-bases-can-a-fraction-select), $\|q x\| > 1 / (4q)$ for all $q \ge 1$. Hence for **every** $b \ge 2$ and $N \ge 5$, $b^{N-2} \|b x\| > b^{N-3} / 4 \ge 1/2$. Even on $\sqrt{2}$ and $\varphi$ themselves, naive convergent denominators $Q_m = (\alpha^m - \bar{\alpha}^m)/(2\sqrt{2})$ and $F_m = (\varphi^m - \bar{\varphi}^m)/\sqrt{5}$ divide $b^i x$ by $2^{\lfloor (3i-1)/2 \rfloor}$ and $5^{\lfloor i/2 \rfloor}$ instead of staying in $\mathcal{O}_K$; at $N = 48$ all $37$ Pell denominators $\le 2^{48}$ and all $68$ Fibonacci denominators $\le 2^{48}$ miss $> 3/8$.
* **Logarithm control (`BC-09` $\ln 2$):** By [GF-693](../../phase95/Periods/README.md#two-effective-arithmetic-inputs), $\|q \ln 2\| > 2^{-45} q^{-21}$ for all $q \ge 1$. Hence for every $b \ge 2$ and $N \ge 69$, $b^{N-2} \|b \ln 2\| > 2^{-45} b^{N-23} \ge 2 > 1/2$.
* **Exponential control (`BC-16` $e$, self-contained Paper proof):** Recall from [GF-698](../../phase96/NativeSources/README.md#bc-16--e) the Hermite–Padé integral $I_n = \int_0^1 e^s s^n(1-s)^n / n!\,ds = A_n e - B_n \in (0,\ 3 / (4^n n!))$ with $A_n, B_n \in \mathbb{Z}$, $(A_0, B_0) = (1, 1)$, and $(A_1, B_1) = (-1, -3)$. Differentiating $s^{n+1}(1-s)^{n+1}$ twice and substituting $(1 - 2s)^2 = 1 - 4s(1-s)$ gives

~~~math
\bigl(s^{n+1}(1-s)^{n+1}\bigr)''
= (n+1)n\, s^{n-1}(1-s)^{n-1} - (n+1)(4n+2)\, s^n(1-s)^n.
~~~

Integrating twice by parts against $e^s$ on $[0, 1]$ (both boundary derivatives vanish for $n \ge 1$) and dividing by $(n+1)!$ yields $I_{n+1} = I_{n-1} - (4n+2) I_n$. Because $e$ is irrational (already from $0 < |A_n e - B_n| \to 0$), both $(A_n)$ and $(B_n)$ obey $X_{n+1} = -(4n+2) X_n + X_{n-1}$, so the Wronskian satisfies

~~~math
A_n B_{n+1} - A_{n+1} B_n = -(A_{n-1} B_n - A_n B_{n-1}) = (-1)^{n-1} \cdot 2
\qquad (n \ge 1).
~~~

In addition $|A_{r+1}| \le (4r+2)|A_r| + |A_{r-1}| \le 4^{r+1}(r+1)!$ by induction from $|A_0| = |A_1| = 1$. Given any integers $q \ge 1$ and $p \in \mathbb{Z}$, nonvanishing of the Wronskian forces $A_r p - B_r q \ne 0$ for some $r \in \{n, n+1\}$. Let $n \ge 1$ be least with $4^n n! \ge 6q$. Then $q \cdot 3 / (4^r r!) \le 1/2$ for both $r \in \{n, n+1\}$, so

~~~math
1 \le |A_r p - B_r q| \le |A_r|\,|q e - p| + \frac{1}{2}
\implies \|q e\| \ge \frac{1}{2 |A_{n+1}|}.
~~~

For $q = 1$ ($n = 1$), $|A_2| = 7$, giving $\|e\| > 1/14$. For $q \ge 2$, minimality gives $4^{n-1}(n-1)! < 6q$, so $n - 1 \le \ell(q)$ and $|A_{n+1}| \le 16 n(n+1) \cdot 4^{n-1}(n-1)! < 96(\ell(q) + 2)(\ell(q) + 3) q$. Since $(\ell(q) + 2)(\ell(q) + 3) \le 16 q$ for all $q \ge 1$,

~~~math
\|q e\| > \frac{1}{192 (\ell(q) + 2)(\ell(q) + 3) q} > 2^{-12} q^{-2}
\qquad (q \ge 1).
~~~

Consequently $b^{N-2} \|b e\| > 2^{-12} b^{N-4} > 1/2$ for **every** $b \ge 2$ once $N \ge 15$.

### 3.3 Local-head barrier on native transcendental series

Attempting to mimic unit-power shifting via series denominators fails at $2 \le i \le N - 1$:

* **Factorial bases $b = n!$ on `BC-16` ($e$):** At $i = 1$, $n! e = a_n + 1/(n+1) + O(n^{-2})$ concentrates near zero. At $i \ge 2$, $(n!)^i e \equiv \sum_{k=n+1}^{M_i} (n!)^i / k! + O(1/M_i) \pmod 1$ with $k! \le (n!)^i$; by Bertrand's postulate there exists a prime $p \in (n, 2n)$ dividing $(2n - 1)!$ with $\gcd(p, n!) = 1$, preventing the intermediate head from collapsing into $\mathbb{Z}$.
* **Dyadic/ternary bases $b = 2^m, 3^m$ on `BC-09` ($\ln 2$) and Machin bases $b = 5^m, 239^m$ on `BC-08` ($\pi$):** At observation $i$, $2^{i m} \ln 2 \equiv \sum_{k=1}^{i m} (2^{i m - k} \bmod k) / k + O((i m)^{-1}) \pmod 1$ (and analogously for odd denominators $2r + 1 \le i m$ in $3^{2r+1}$, $5^{2r+1}$, $239^{2r+1}$). Clearing denominators up to $m$ via $\mathrm{lcm}(1, \dots, m) = \exp((1 + o(1)) m)$ blows up the $i = 1$ remainder before $i = 2$ is even reached, and still leaves primes in $(m, (N-1)m]$ uncancelled at $i = N - 1$.

---

## 4. Dual enclosures, bit-cost accounting, and finite certificates

### 4.1 Ten independent rational enclosures and full cost ledger

Every certificate in [verify.py](verify.py) intersects two genuinely independent rational brackets of width at most $2^{-t}$ ($t = 2,320$ for the master reference, plus local $t = p + 1$ checks):

* **`BC-01` ($\sqrt{2}$) & `BC-04` ($\varphi$):** Pell $(a, b) \mapsto (a + 2b, a + b)$ and Fibonacci $(a, b) \mapsto (a + b, a)$ alternating-determinant ratios versus `isqrt` brackets on denominator $2^t$ ($2^{t+1}$ for $\varphi$).
* **`BC-08` ($\pi$):** Machin $16\arctan(1/5) - 4\arctan(1/239)$ at even step $k$ versus Euler $4(\arctan(1/2) + \arctan(1/3))$ at even step $k$, each rounded outwards on integer mesh $M = 2^{t + g(t)}$ with $g(t) = \ell(8(t + 8)) + 4$ once the alternating tail is at most $2^{-(t+2)}$. Because $2^{g(t)} \ge 128(t + 8)$ and at most $2(t + 8)$ terms are rounded, rounding adds below $\frac{1}{32} 2^{-t}$ for **every** $t \ge 1$.
* **`BC-09` ($\ln 2$):** Odd-power series $\sum_{k=0}^{n-1} 2 / ((2k+1) 3^{2k+1})$ with positive geometric tail $\le 9 / (4(2n+1)3^{2n-1})$ versus $\sum_{k=1}^n 1 / (k 2^k)$ with tail $\le 1 / ((n+1)2^n)$, both rounded outwards on mesh $M = 2^{t + g(t)}$.
* **`BC-16` ($e$):** Factorial partial sums $(a, b) \mapsto (n a + 1, n b)$ with tail $2 / ((n+1) b)$ versus the Hermite–Padé recurrence $X_{r+1} = -(4r+2) X_r + X_{r-1}$ stopping at $4^n n! |A_n| \ge 3 \cdot 2^t$ ($149$ steps at $t = 2,320$, audited against the closed binomial sum and Wronskian $(-1)^{r-1}\cdot 2$).

| Cost component | Blind two-gap scan ($2 \le b \le 2^N$) | `GF-698` guided star search (stage $j = \lceil \log_2 N \rceil$) | Quadratic norm-$+1$ trace solver (`BC-01`, `BC-04`) |
|---|---|---|---|
| Candidate generation & rejected bases | Up to $2^N - 1$ candidates; $F - 2$ rejections before first hit | Up to $\sum_{h \le h_*} O(1 + 2^h / j)$ lifts; $\exp(\Theta(N))$ worst-case scans | **`1` candidate, `0` rejections** ($O(\log N)$ Lucas steps) |
| Computation of $x$ during generation | $p + 1 = N(N - 1) + 6$ bits before scanning | $2P + 8 = \Theta(h N)$ bits per visited block | **`0` bits** (pure integer recurrence on $(A, u_1)$) |
| Verification precision at $\{b^{N-1} x\}$ | $p = N(N - 1) + 5$ bits (circular error $\le 1/32$) | $P = h d + g$ bits (sample error $\le 2^{-g}$) | $p = N(N - 1) + 5$ bits if self-checked ($0$ bits if emitted directly) |
| Emitted output height $\ell(b)$ | $\le N + 1$ bits | $\le h_* + 1$ bits (doubly exponential ceiling; $\Theta(N)$ empirically) | $\le N$ bits for $A = 1$ ($\le N\log_2(2A) + O(\log N)$ generally) |
| Exact membership & prefix ranking | Prefix scan $\Omega(J)$ if scheduled naively | $O(k^3(l + \ell(k+1)))$ through slot $k$ ($6(b-1)$ inverse bound) | `GF-697` §4 local window $s_u \le 4j$ forward / $2t$ inverse: $\mathrm{poly}(\ell(j))$ bit time |

### 4.2 Two-gap verifier and censored comparisons at $N = 8$ and $N = 10$

Across $2 \le b \le 2^N$ at $p = N(N - 1) + 5$ bits, let `acc38` count bases with $\widehat{D}_N > 3/8$ (every one certified true $D_N > 1/4$), `undec12AtP` count accepted bases with $7/16 < \widehat{D}_N \le 9/16$ (where $[\widehat{D}_N - 1/16, \widehat{D}_N + 1/16]$ straddles $1/2$, so $> 1/2$ is undecided at $p$-bit circular stability alone), and `margin14AtP` count rejected bases ($\widehat{D}_N \le 3/8$) with $\widehat{D}_N > 3/16$ (either straddling $1/4$ on $(3/16, 5/16]$ or inside the conservative rejection margin $(5/16, 3/8]$). Direct $2,320$-bit outward rational enclosures resolve both $D_N$ and $D_N^\star$ at the first accepted base `firstB` (values in parts per million, outward rounded):

| $N$ | Source | $p$ | Scanned | `acc38` | `undec12AtP` | `margin14AtP` | `firstB` (bits / coord steps) | Certified $D_N$ (PPM) | Certified $D_N^\star$ (PPM) | Direct status ($1/4, 1/2$) |
|---:|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| 8 | `BC-01` $\sqrt{2}$ | 61 | 255 | 145 | 69 | 110 | 4 (3 b / 24) | `507,359..507,360` | `343,145..343,146` | `E:>1/2, S:>1/4 (<=1/2)` |
| 8 | `BC-04` $\varphi$ | 61 | 255 | 136 | 67 | 119 | 3 (2 b / 16) | `484,860..484,861` | `296,777..296,778` | `E:>1/4 (<=1/2), S:>1/4` |
| 8 | `BC-08` $\pi$ | 61 | 255 | 145 | 70 | 110 | 2 (2 b / 8) | `528,744..528,745` | `466,814..466,815` | `E:>1/2, S:>1/4 (<=1/2)` |
| 8 | `BC-09` $\ln 2$ | 61 | 255 | 141 | 73 | 114 | 5 (3 b / 32) | `391,792..391,793` | `306,852..306,853` | `E:>1/4 (<=1/2), S:>1/4` |
| 8 | `BC-16` $e$ | 61 | 255 | 141 | 77 | 114 | 2 (2 b / 8) | `483,263..483,264` | `468,281..468,282` | `E:>1/4 (<=1/2), S:>1/4` |
| 10 | `BC-01` $\sqrt{2}$ | 95 | 1,023 | 438 | 207 | 584 | 4 (3 b / 30) | `457,359..457,360` | `243,145..243,146` | `E:>1/4 (<=1/2), S:<=1/4` |
| 10 | `BC-04` $\varphi$ | 95 | 1,023 | 397 | 154 | 626 | 3 (2 b / 20) | `425,777..425,778` | `346,777..346,778` | `E:>1/4 (<=1/2), S:>1/4` |
| 10 | `BC-08` $\pi$ | 95 | 1,023 | 408 | 163 | 614 | 2 (2 b / 10) | `495,559..495,560` | `433,629..433,630` | `E:>1/4 (<=1/2), S:>1/4` |
| 10 | `BC-09` $\ln 2$ | 95 | 1,023 | 440 | 159 | 583 | 5 (3 b / 40) | `391,792..391,793` | `306,852..306,853` | `E:>1/4 (<=1/2), S:>1/4` |
| 10 | `BC-16` $e$ | 95 | 1,023 | 433 | 171 | 589 | 2 (2 b / 10) | `533,263..533,264` | `518,281..518,282` | `E:>1/2, S:>1/2` |

At $N = 8$, [verify.py](verify.py) additionally cross-checks every single base $2 \le b \le 256$ across all five sources (`1,275` orbits) against both `Fraction` modulo-$1$ evaluation and direct outward intervals, confirming zero missed true $> 1/2$ failures and zero accepted bases with true $D_8 \le 1/4$. Notice at $N = 10, b = 4$ on `BC-01` that extreme discrepancy exceeds $1/4$ (`0.457359`) while star discrepancy already falls below $1/4$ (`0.243146`).

### 4.3 Source-derived separation at $N = 16$ and $N = 48$

At $N = 16$ ($p = 245$) small denominators still sporadically exceed $3/8$, whereas by $N = 48$ ($p = 2,261$, ceiling $2^{48}$) single-scale approximations and blind scans collapse completely while the norm-$+1$ conjugate-trace family hits on candidate one:

| $N$ | Source | Candidate family ($\le 2^N$) | Tested | Hits $> 3/8$ | Selected $b$ (step $k$ / bits) | Max or hit $\widehat{D}_N$ (PPM) | Certified $D_N$ (PPM) | Certified $D_N^\star$ (PPM) |
|---:|---|---|---:|---:|---|---:|---:|---:|
| 16 | `BC-01` $\sqrt{2}$ | Norm-$+1$ trace $u_k$ | 1 | 1 | `39,202` ($k = 6$ / 16 b) | `399,116` | `399,116..399,117` | `341,666..341,667` |
| 16 | `BC-01` $\sqrt{2}$ | Naive CF denominators $Q_m$ | 12 | 2 | `985` (10 b) | `384,072` | `384,072..384,073` | `343,018..343,019` |
| 16 | `BC-04` $\varphi$ | Norm-$+1$ trace $L_{2k}$ | 1 | 1 | `39,603` ($k = 11$ / 16 b) | `465,667` | `465,667..465,668` | `465,611..465,612` |
| 16 | `BC-04` $\varphi$ | Naive CF denominators $F_m$ | 22 | 1 | `34` (6 b) | `439,510` | `439,510..439,511` | `437,245..437,246` |
| 16 | `BC-08` $\pi$ | CF dens + Machin $5^m, 239^m$ | 13 | 1 | `106` (7 b) | `415,153` | `415,153..415,154` | `378,036..378,037` |
| 16 | `BC-09` $\ln 2$ | CF dens + series $2^m, 3^m$ | 38 | 2 | `256` (9 b) | `405,623` | `405,623..405,624` | `358,549..358,550` |
| 16 | `BC-16` $e$ | CF dens + $n!$ + Padé $|A_n|$ | 19 | 1 | `39` (6 b) | `409,476` | `409,476..409,477` | `215,315..215,316` |
| 48 | `BC-01` $\sqrt{2}$ | **Norm-$+1$ trace $u_k$** | **1** | **1** | **`60,245,508,192,802`** ($k = 18$ / 46 b) | **`461,480`** | **`461,480..461,481`** | **`424,864..424,865`** |
| 48 | `BC-01` $\sqrt{2}$ | Naive CF denominators $Q_m$ | 37 | 0 | `NONE` | `<= 271,064` | — | — |
| 48 | `BC-01` $\sqrt{2}$ | Blind prefix $2 \le b \le 2,048$ | 2,047 | 0 | `NONE` | `<= 351,366` | — | — |
| 48 | `BC-04` $\varphi$ | **Norm-$+1$ trace $L_{2k}$** | **1** | **1** | **`162,614,600,673,847`** ($k = 34$ / 48 b) | **`458,667`** | **`458,667..458,668`** | **`444,231..444,232`** |
| 48 | `BC-04` $\varphi$ | Naive CF denominators $F_m$ | 68 | 0 | `NONE` | `<= 270,284` | — | — |
| 48 | `BC-04` $\varphi$ | Blind prefix $2 \le b \le 2,048$ | 2,047 | 0 | `NONE` | `<= 334,836` | — | — |
| 48 | `BC-08` $\pi$ | CF dens + Machin $5^m, 239^m$ | 52 | 0 | `NONE` | `<= 306,912` | — | — |
| 48 | `BC-08` $\pi$ | Blind prefix $2 \le b \le 2,048$ | 2,047 | 0 | `NONE` | `<= 332,582` | — | — |
| 48 | `BC-09` $\ln 2$ | CF dens + series $2^m, 3^m$ | 114 | 0 | `NONE` | `<= 323,485` | — | — |
| 48 | `BC-09` $\ln 2$ | Blind prefix $2 \le b \le 2,048$ | 2,047 | 0 | `NONE` | `<= 328,706` | — | — |
| 48 | `BC-16` $e$ | CF dens + $n!$ + Padé $|A_n|$ | 45 | 0 | `NONE` | `<= 251,596` | — | — |
| 48 | `BC-16` $e$ | Blind prefix $2 \le b \le 2,048$ | 2,047 | 0 | `NONE` | `<= 368,279` | — | — |

Cross-testing the two $N = 48$ algebraic bases across all five sources confirms field specificity (`BC-01` vs. `BC-04`) and exhibits **both** directions of `UNDEC14` resolution when $\widehat{D}_{48}$ falls inside $(3/16, 5/16]$:

| Trace base at $N = 48$ | `BC-01` $\sqrt{2}$ | `BC-04` $\varphi$ | `BC-08` $\pi$ | `BC-09` $\ln 2$ | `BC-16` $e$ |
|---|---|---|---|---|---|
| $b_{48}(\sqrt{2}) = 60,245,508,192,802$ | **`461,480` (`PASS`, `>1/4`)** | `179,978` (`<=1/4`) | `167,138` (`<=1/4`) | `115,722` (`<=1/4`) | `196,712` (`UNDEC14 -> <=1/4`) |
| $b_{48}(\varphi) = 162,614,600,673,847$ | `155,159` (`<=1/4`) | **`458,667` (`PASS`, `>1/4`)** | `253,191` (`UNDEC14 -> >1/4`) | `167,044` (`<=1/4`) | `151,831` (`<=1/4`) |

---

## 5. Shared-family uniformity, prefix scale, controls, and scope

### 5.1 Uniformity beyond a finite hard-coded index and quadratic prefix scale

Does a shared permutation for a finite family use uniform arithmetic structure beyond a finite lookup table?

* **Quadratic algebraic family (`BC-01`, `BC-04`):** Because the trace growth ratio $\varepsilon_1$ exceeds $2$ ($5.828$ for $\sqrt{2}$, $2.618$ for $\varphi$), $b_N = \max\{u_k \le 2^N\}$ naturally repeats across adjacent horizons (for example $b_8(\sqrt{2}) = b_9(\sqrt{2}) = b_{10}(\sqrt{2}) = 198$; across $3 \le N \le 24$ the joint generator emits $44$ requests containing $25$ distinct bases and $19$ multi-horizon collisions). [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) deduplicates first active occurrences locally within window $s_u \le 4j$ without scanning $1, \dots, j$, verified in [verify.py](verify.py) across $2,048$ positions and all $44$ deadlines. If one instead freezes the generator at a hard-coded cutoff $N_{\max} = 12$ ($b_{12}(\sqrt{2}) = 1,154$), then by $N = 24$ the amplified conjugate error $2^{23} \varepsilon_1^{-4}$ exceeds $1$ and $\widehat{D}_{24}(\sqrt{2}; 1154)$ drops to `0.168837 < 3/8` (`FAIL`), whereas the live recurrence step $b_{24}(\sqrt{2}) = 7,761,798$ achieves `0.431546 > 3/8` (`PASS`). Thus infinite-horizon defeat uses unbounded recurrence depth $k(N) \to \infty$ under the linear output cap $B(N) = N + 1$.
* **Relation to quadratic prefix information:** Certifying $\{b^{N-1} x\}$ for bases near $2^{\lambda N}$ probes binary digits of $x$ around position $(N - 1) \log_2 b = \Theta(N^2)$ (precisely why the §C2 verifier requires $p = N(N - 1) + 5 = \Theta(N^2)$ bits and why a black-box observer seeing only $o(N^2)$ raw prefix bits of a Lebesgue-typical real cannot predict high-base orbits). An explicit quadratic equation $A x^2 + B x + C = 0$ compresses all $\Theta(N^2)$ relevant bits into $O_x(1)$ bits of algebraic side information. On `BC-08`, `BC-09`, and `BC-16`, no analogous finite-rank trace annihilation occurs; once native convergent and series candidates die out (as verified at $N = 48$), general constructive search reduces to exponential enumeration without an unproved witness solver, so we stop here.

### 5.2 Mandatory edge and negative controls

[verify.py](verify.py) enforces all eight mandatory controls via explicit `ValueError` rejections (active under `-O`, zero `assert` statements, zero floating-point or `/` operations):

1. **Wrap around zero:** Algebraic norm-$-1$ wrap on `BC-04` ($N = 16, b = L_{23} = 64,079 \le 2^{16}$, splitting $i \equiv 1 \pmod 4$ into $(9/10, 1)$ and $i \equiv 3 \pmod 4$ into $(0, 1/4)$), plus interval wrap `[1 - 2^{-24}, 1 + 2^{-24}]` at $b = 2, N = 4$ raising `ValueError("CENSORED star wrap")` for non-wrapping star while circular-stability extreme certifies $D_4 > 3/4$.
2. **Marginal rounding near $3/8$:** Both tied `(0, 0, 0, 2/8, 3/8, 4/8, 5/8, 6/8)` and strictly increasing `(0, 1/16, 1/8, 1/2, 5/8, 3/4, 7/8, 15/16)` configurations with exact $\widehat{D}_8 = 3/8$ are rejected; $+2^{-40}$ shift passes (`3/8 + 2^{-40} > 3/8`), $-2^{-40}$ shift rejects, and relaxing `>` to `>=` raises `ValueError("accepted marginal tie")`.
3. **Distinct star vs. extreme behavior:** Certified on `BC-04` ($N = 16, b = 64,079$: $D_{16} > 2/5 > 3/8$ vs. $D_{16}^\star < 11/50 < 1/4$), `BC-01` ($N = 10, b = 4$: $D_{10} > 1/4$ vs. $D_{10}^\star \le 1/4$), and `BC-16` ($N = 16, b = 39$: $D_{16} > 2/5$ vs. $D_{16}^\star < 1/4$).
4. **No-hit horizons:** Unconditional empty instantaneous-star witness set at $N = 2, \epsilon = 3/4$ on `BC-01` and `BC-04` ($\sup_{b \ge 2} D_2^\star = \max(\{x\}, 1 - \{x\}) < 3/4$), plus `0` hits across all $316$ non-trace native candidates $\le 2^{48}$ and $10,235$ blind bases $2 \le b \le 2,048$ at $N = 48$.
5. **Duplicate and collision schedules:** Natural triple collision $b_8 = b_9 = b_{10} = 198$ on `BC-01`, dense `4j`-window target `(3, 5, 7, 9, 11, 13)` at $j = 7$, least-unused repair `[198, 198, 198, 1154, 1154] -> [198, 2, 3, 1154, 4]`, and explicit `ValueError("duplicate base")` and `ValueError("deadline")` rejections.
6. **Phase 95 precision regression ($N = 16, b = 2^{32}$):** Verifies old $p_{\mathrm{old}} = 2N + 5 = 37$ bits permits $\delta = 2^{-481} \le 2^{-37}$ with exact half-turn $b^{15} \delta = 1/2$ at the last observation $i = 15$, whereas $p = 2N(N - 1) + 5 = 485$ bits bounds sample movement by $1/32$ and extreme shift by $1/16$.
7. **Insufficient precision rejection:** Rejects $p = 37$ and $p = 484$ ($1$-bit loss) at $N = 16, b = 2^{32}$, $p = 244$ ($1$-bit loss) at $N = 16, b = 2^{16}$, and wide intervals $b^{N-1}(\text{hi} - \text{lo}) \ge 1/2$ with `ValueError("insufficient precision")`.
8. **Wrong-source rejection:** Rejects reversed brackets (`ValueError("width")`), cyclic source swaps (`ValueError("source mismatch")`), and cross-source trace applications at $N = 48$.

### 5.3 Replay and benchmark neutrality

Copy [verify.py](verify.py) alone into a fresh empty scratch directory (plus [expected.txt](expected.txt) for `--check` runs) and execute:

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

On CPython 3.13.13 all four isolated runs exited `0` with empty `stderr` and identical `4,160` LF bytes, SHA-256 `b01d80c0816181ad5d7c40a9c46f6c4e13bdda4fbd6ce260fc1ae4dd802b2c77`. Deliberate scratch mutations (flipping a transcript byte, weakening $p = N(N - 1) + 5$ by one bit, relaxing $> 3/8$ to $\ge 3/8$, shrinking the `4j` scheduler window to `2j`, or swapping quadratic trace multipliers) all exited nonzero with `ValueError` in both modes.

Choosing a moving radix $b_N$ from $N$ and $x$'s defining quadratic equation says nothing about digit frequencies in any fixed base $b \ge 2$. **Zero fixed-base normality verdicts and zero benchmark status changes** follow for `BC-01`, `BC-04`, `BC-08`, `BC-09`, or `BC-16` (or any entry of `BC-01`…`BC-50`, `BF`, `EOP`, `OB`). Paused tracks—$\ln 2$ determinants, natural reciprocal primes, continuing primes, Stoneham, $4/11$, initialized Pell digit recurrences, $\pi / e$, and positive-rank elliptic periods—remain paused. Finite checks verify only their stated finite inputs. Cross-model review is not independent human peer review.
